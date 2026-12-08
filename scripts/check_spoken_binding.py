#!/usr/bin/env python3
"""Gate 2: exactly ten non-empty fields, resolvable unit refs, funnel and wave metadata."""
import json,re,sys
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
REQUIRED=[f"f{i:02d}" for i in range(1,11)]
WAVES=("A","B1","A2","B2","S")
def resolve_ref(ref,key,valid):
    if key=="f09" and ref=="CTA-01": return []
    if ref in valid: return [ref]
    m=re.fullmatch(r"([A-Za-z0-9-]+-)(\d+)\.\.(?:([A-Za-z0-9-]+-))?(\d+)",ref)
    if m:
        p1,first,p2,last=m.groups(); prefix=p2 or p1
        if prefix!=p1 or len(first)!=len(last): raise ValueError(f"Field {key} has invalid unit_id range: {ref}")
        a,b=int(first),int(last)
        if b<a or b-a>99: raise ValueError(f"Field {key} has invalid unit_id range: {ref}")
        ids=[f"{p1}{n:0{len(first)}d}" for n in range(a,b+1)]
        missing=[x for x in ids if x not in valid]
        if missing: raise ValueError(f"Field {key} has dangling unit_id refs: {missing}")
        return ids
    raise ValueError(f"Field {key} has unresolved unit_id ref: {ref}")
def evaluate(spoken_path,ir_path=None):
    card=json.loads(Path(spoken_path).read_text(encoding="utf-8")); errors=[]
    try:
        import jsonschema
        schema=json.loads((BASE/"schemas/spoken_10fields.schema.json").read_text(encoding="utf-8"))
        errors.extend("Schema: "+e.message for e in jsonschema.Draft202012Validator(schema).iter_errors(card))
    except ImportError: errors.append("jsonschema is required; install requirements.txt (no silent fallback).")
    fields=card.get("fields",[]); keys=[f.get("key") for f in fields if isinstance(f,dict)]
    if len(fields)!=10: errors.append(f"Expected exactly 10 fields, got {len(fields)}.")
    if keys!=REQUIRED: errors.append(f"Field keys must be unique and ordered f01–f10; got {keys}.")
    by={f.get("key"):f for f in fields if isinstance(f,dict)}
    for key in REQUIRED:
        row=by.get(key)
        if not row: errors.append(f"Missing required field: {key}");continue
        if not isinstance(row.get("text"),str) or not row["text"].strip(): errors.append(f"Empty text in field: {key}")
        if not isinstance(row.get("ref"),str) or not row["ref"].strip(): errors.append(f"Missing source binding in field: {key}")
    tier=card.get("funnelTier")
    if type(tier) is not int or tier not in (0,1,2,3): errors.append(f"Invalid funnelTier: {tier}; must be integer 0..3.")
    wave=card.get("wavePoint")
    if wave not in WAVES: errors.append(f"Invalid wavePoint: {wave}; allowed A/B1/A2/B2/S.")
    if ir_path:
        ir=json.loads(Path(ir_path).read_text(encoding="utf-8")); valid={u.get("unit_id") for u in ir.get("units",[])}
        for key in REQUIRED:
            row=by.get(key)
            if row:
                try: resolve_ref(str(row.get("ref","")),key,valid)
                except ValueError as e: errors.append(str(e))
    return {"status":"PASS" if not errors else "FAIL","field_count":len(fields),"wavePoint":wave,"errors":errors}
if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: python3 check_spoken_binding.py <spoken_card.json> [knowledge_ir.json]");sys.exit(2)
    res=evaluate(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None);print(json.dumps(res,ensure_ascii=False,indent=2));sys.exit(0 if res["status"]=="PASS" else 1)
