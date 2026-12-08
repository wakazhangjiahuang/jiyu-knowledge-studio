#!/usr/bin/env python3
"""Exercise the V10 MCP server in local and GitHub-online modes."""
import json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REQUESTS=[
 {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25"}},
 {"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}},
 {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_v10_contract","arguments":{"confirm":True}}},
 {"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"search_assets","arguments":{"query":"V10"}}},
 {"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"get_asset","arguments":{"asset_id":"JIYU-V10"}}}
]
def run(mode):
    cmd=[sys.executable,str(ROOT/"mcp"/"server.py")]+(["--online"] if mode=="online" else [])
    payload="".join(json.dumps(x,ensure_ascii=False)+"\n" for x in REQUESTS)
    p=subprocess.run(cmd,input=payload,capture_output=True,text=True,timeout=90)
    if p.returncode:
        raise SystemExit(f"FAIL: MCP {mode} startup/transport: {p.stderr or p.stdout}")
    rows=[json.loads(line) for line in p.stdout.splitlines() if line.strip()]
    by_id={x.get("id"):x for x in rows}
    if set(by_id)!={1,2,3,4,5}:
        raise SystemExit(f"FAIL: MCP {mode} missing JSON-RPC responses: {sorted(by_id)}")
    if by_id[1].get("result",{}).get("serverInfo",{}).get("version")!="10.0.1":
        raise SystemExit(f"FAIL: MCP {mode} version mismatch")
    tools=by_id[2].get("result",{}).get("tools",[])
    names=[x.get("name") for x in tools]
    if names!=["search_assets","get_asset","get_v10_contract"]:
        raise SystemExit(f"FAIL: MCP {mode} exposed unexpected tools: {names}")
    contract=by_id[3].get("result",{}).get("structuredContent",{})
    if contract.get("version")!="10.0.1" or contract.get("baseline")!="V10.0":
        raise SystemExit(f"FAIL: MCP {mode} contract mismatch")
    assets=by_id[4].get("result",{}).get("structuredContent",{}).get("assets",[])
    if not assets or any(x.get("status")!="active" for x in assets):
        raise SystemExit(f"FAIL: MCP {mode} search returned non-active/empty assets")
    asset=by_id[5].get("result",{}).get("structuredContent",{})
    if asset.get("asset",{}).get("id")!="JIYU-V10" or not asset.get("url","").startswith("https://"):
        raise SystemExit(f"FAIL: MCP {mode} get_asset link mismatch")
    print(f"PASS: MCP {mode} initialize, tools/list, contract, search_assets, get_asset")
run("offline")
run("online")
