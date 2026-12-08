#!/usr/bin/env python3
"""Verify deterministic V10 HTML and SHA-256 contract; refresh release when needed."""
import argparse,hashlib,json,re,sys
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def expected_html():
    template=(BASE/"templates/jiyu_v10_workbench.html").read_text(encoding="utf-8")
    data=json.loads((BASE/"corpus_evals/v10_sample_data.json").read_text(encoding="utf-8"))
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</script>","<\\/script>")
    html,count=re.subn(r'<script id="appData" type="application/json">.*?</script>',lambda _:f'<script id="appData" type="application/json">{payload}</script>',template,count=1,flags=re.S)
    if count!=1: raise RuntimeError("Missing appData template anchor")
    return html.encode("utf-8")
def refresh():
    sys.path.insert(0,str(BASE/"scripts"))
    from build_jiyu_v10_html import build
    build(BASE/"templates/jiyu_v10_workbench.html",BASE/"corpus_evals/v10_sample_data.json",BASE/"docs/index.html")
    manifest=json.loads((BASE/"skills/jiyu-knowledge-workbench/OFFLINE-MANIFEST.json").read_text(encoding="utf-8"))
    entries=[]
    for path,digest in manifest["assets"].items():
        if not (path.startswith(("kernel/","schemas/","templates/","scripts/","corpus_evals/","archives/")) or path=="requirements.txt"): continue
        p=BASE/path
        if not p.exists() or sha(p)!=digest: raise RuntimeError("Skill/root SHA mismatch: "+path)
        status="test_fixture" if "fixtures/" in path else ("demo" if path.endswith("v10_sample_data.json") else ("legacy" if "legacy" in path else "active"))
        entries.append({"path":path,"sha256":digest,"status":status})
    out={"name":"jiyu-knowledge-studio","version":"10.0.1","baseline":"V10.0","workbench_url":"https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/","assets":entries}
    (BASE/"KB-MANIFEST.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def check():
    if (BASE/"docs/index.html").read_bytes()!=expected_html(): raise RuntimeError("docs/index.html differs from template + demo data")
    m=json.loads((BASE/"KB-MANIFEST.json").read_text(encoding="utf-8"))
    for item in m["assets"]:
        p=BASE/item["path"]
        if not p.exists() or sha(p)!=item["sha256"]: raise RuntimeError("KB SHA mismatch: "+item["path"])
    print(json.dumps({"status":"PASS","version":m["version"],"manifest_assets":len(m["assets"]),"docs_bytes":(BASE/"docs/index.html").stat().st_size},ensure_ascii=False,indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument("--check",action="store_true");g.add_argument("--refresh",action="store_true");a=p.parse_args()
    try: refresh() if a.refresh else check()
    except Exception as e: print("RELEASE_BLOCKED:",e,file=sys.stderr);sys.exit(1)
