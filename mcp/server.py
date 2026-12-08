#!/usr/bin/env python3
"""Read-only Jiyu V10 MCP server over line-delimited stdio."""
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from read_kb import KnowledgeBase,document
from legacy_sp01_handoff import prepare_handoff
VERSIONS=("2025-11-25","2025-06-18","2025-03-26","2024-11-05")
PAGES="https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/"
ANN={"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True}
def definition(name,description,key,prop):
    return {"name":name,"description":description,"annotations":ANN,"inputSchema":{"type":"object","properties":{key:prop},"required":[key],"additionalProperties":False}}
TOOLS=[
 definition("search_assets","Search the public V10 release and explicitly marked legacy archive index.","query",{"type":"string","maxLength":120}),
 definition("get_asset","Return V10 release metadata or a legacy warning for an archived asset ID.","asset_id",{"type":"string","maxLength":80}),
 definition("get_v10_contract","Return the V10 engineering baseline, schemas, gates and public workbench URL.","confirm",{"type":"boolean"}),
 definition("validate_spoken_handoff","Compatibility-only check for historical sp01 drafts; returns BLOCKED until original evidence and blind review are supplied.","payload",{"type":"object"})
]
def call(kb,name,args):
    if name=="validate_spoken_handoff": return prepare_handoff(args["payload"])
    index=document(kb.read("archives/asset-index.json"))["assets"]
    if name=="search_assets":
        q=args["query"].strip().casefold()
        return {"assets":[x for x in index if q in " ".join(str(x.get(k,"")) for k in ("id","title","source_id","status")).casefold()]}
    if name=="get_v10_contract":
        return {"version":"10.0.1","workbench_url":PAGES,"source_of_truth":"kernel/00_v10_engineering_baseline.md","directories":["kernel/","schemas/","templates/","scripts/","corpus_evals/"],"gates":["Gate 1: qa_coverage.py","Gate 2: check_spoken_binding.py","Gate 3: check_public_bytes.py","Gate 4: verify_html_runtime.py"],"manifest":"KB-MANIFEST.json","note":"V8 archives are excluded from default V10 execution."}
    item=next((x for x in index if x["id"]==args["asset_id"]),None)
    if not item: raise ValueError("Unknown asset ID")
    result={"asset":item,"url":PAGES+item.get("archive","")}
    if item.get("status")=="legacy": result["warning"]="Legacy archive only; source originals/independent review missing."
    return result
def send(v): sys.stdout.write(json.dumps(v,ensure_ascii=False,separators=(",",":"))+"\n");sys.stdout.flush()
def envelope(i,k,v): send({"jsonrpc":"2.0","id":i,k:v})
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--online",action="store_true");a=p.parse_args()
    try: kb=KnowledgeBase(online=a.online)
    except (OSError,ValueError,KeyError) as e: p.exit(1,f"知识库初始化失败：{e}\n")
    for line in sys.stdin.buffer:
        try:
            if len(line)>2_000_000: raise ValueError("request too large")
            msg=json.loads(line)
        except (ValueError,UnicodeError):
            envelope(None,"error",{"code":-32700,"message":"Invalid JSON message"});continue
        if not isinstance(msg,dict) or msg.get("jsonrpc")!="2.0" or not isinstance(msg.get("method"),str):
            envelope(None,"error",{"code":-32600,"message":"Invalid Request"});continue
        if "id" not in msg: continue
        rid,method=msg["id"],msg["method"];params=msg.get("params",{})
        if not isinstance(params,dict): envelope(rid,"error",{"code":-32602,"message":"Invalid params"});continue
        if method=="initialize":
            proposed=params.get("protocolVersion")
            result={"protocolVersion":proposed if proposed in VERSIONS else VERSIONS[0],"capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"jiyu-knowledge-studio","version":"10.0.1"}}
        elif method=="ping": result={}
        elif method=="tools/list": result={"tools":TOOLS}
        elif method=="tools/call":
            tool=next((t for t in TOOLS if t["name"]==params.get("name")),None)
            if not tool: envelope(rid,"error",{"code":-32602,"message":"Unknown tool"});continue
            args=params.get("arguments")
            if not isinstance(args,dict) or set(args)!=set(tool["inputSchema"]["required"]):
                envelope(rid,"error",{"code":-32602,"message":"Invalid tool arguments"});continue
            try:
                answer=call(kb,tool["name"],args)
                result={"content":[{"type":"text","text":json.dumps(answer,ensure_ascii=False)}],"structuredContent":answer}
            except (KeyError,ValueError,TypeError,OSError) as e:
                result={"content":[{"type":"text","text":str(e)}],"isError":True}
        else: envelope(rid,"error",{"code":-32601,"message":"Method not found"});continue
        envelope(rid,"result",result)
if __name__=="__main__": main()
