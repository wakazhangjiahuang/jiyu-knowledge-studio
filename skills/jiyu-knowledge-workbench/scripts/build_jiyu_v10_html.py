#!/usr/bin/env python3
"""Compile V10 data.json into a single-file offline HTML; Schema, Gate 3 and Gate 4 are mandatory."""
import json,re,sys
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/"scripts"))
from check_public_bytes import scan as gate3_scan
from verify_html_runtime import verify as gate4_verify
SCHEMA=BASE/"schemas/jiyu_data.schema.json"
CHARTS={"slope_dumbbell","ribbon_pipeline","fault_topology","quadrant_matrix","stack_arch","gantt_ramp"}
def validate_payload(payload):
    try: import jsonschema
    except ImportError as exc: raise RuntimeError("jsonschema is mandatory. Install: pip install -r requirements.txt") from exc
    schema=json.loads(SCHEMA.read_text(encoding="utf-8"));jsonschema.Draft202012Validator.check_schema(schema)
    errors=sorted(jsonschema.Draft202012Validator(schema).iter_errors(payload),key=lambda e:list(e.path))
    if errors: raise ValueError("Schema validation failed:\\n"+"\\n".join(f"- {'/'.join(map(str,e.path))}: {e.message}" for e in errors[:30]))
    ids=[x["id"] for x in payload["styles"]]
    if ids!=[f"S{i:02d}" for i in range(1,11)]: raise ValueError("styles must be exactly S01–S10 in canonical order.")
    types=[p["canvasChart"]["type"] for p in payload["atlasPages"]]
    if len(types)!=6 or set(types)!=CHARTS: raise ValueError(f"atlasPages must contain each of six V10 Canvas types exactly once; got {types}")
    for i,card in enumerate(payload["spokenCards"]):
        if [f.get("key") for f in card["fields"]]!=[f"f{x:02d}" for x in range(1,11)]:
            raise ValueError(f"spokenCards[{i}] fields must be ordered f01–f10.")
        if card["wavePoint"] not in ("A","B1","A2","B2","S"): raise ValueError(f"spokenCards[{i}] has unsupported wavePoint.")
    print("SCHEMA_CHECK: PASS (Draft 2020-12; strict V10 invariants)")
def build(template_path,data_path,out_path):
    template=Path(template_path).read_text(encoding="utf-8")
    payload=json.loads(Path(data_path).read_text(encoding="utf-8"));validate_payload(payload)
    if re.search(r'<script[^>]+src=["\']https?://|<link[^>]+href=["\']https?://',template,re.I):
        raise ValueError("V10 offline template must not load remote JS/CSS dependencies.")
    serialized=json.dumps(payload,ensure_ascii=False,separators=(",",":")).replace("</script>","<\\/script>")
    output,count=re.subn(r'<script id="appData" type="application/json">.*?</script>',
        lambda _:f'<script id="appData" type="application/json">{serialized}</script>',template,count=1,flags=re.S)
    if count!=1: raise RuntimeError("Template missing the appData JSON anchor.")
    Path(out_path).parent.mkdir(parents=True,exist_ok=True);Path(out_path).write_text(output,encoding="utf-8")
    print(f"BUILT: {out_path} ({Path(out_path).stat().st_size} bytes)")
    gate3=gate3_scan(out_path);print("GATE3_PUBLIC_BYTES:",gate3["status"],json.dumps(gate3,ensure_ascii=False))
    if gate3["status"]!="PASS": raise SystemExit(1)
    gate4=gate4_verify(out_path);print("GATE4_RUNTIME:",gate4["status"])
    if gate4["status"]!="PASS": raise SystemExit(1)
if __name__=="__main__":
    if len(sys.argv)!=4: print("Usage: python3 scripts/build_jiyu_v10_html.py <template.html> <data.json> <output.html>");sys.exit(2)
    try: build(sys.argv[1],sys.argv[2],sys.argv[3])
    except (OSError,ValueError,RuntimeError) as e: print(f"BUILD_BLOCKED: {e}",file=sys.stderr);sys.exit(1)
