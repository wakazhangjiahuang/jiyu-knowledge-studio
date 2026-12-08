#!/usr/bin/env python3
"""Gate 1: weighted coverage + strict L1/L2/L3 ratio + constrained L3 provenance."""
import json, sys
from pathlib import Path
WEIGHTS={"A":3,"B":2,"C":1}
THRESHOLDS={"general":0.85,"tutorial":0.90,"short_90s":0.85}
RATIO_BOUNDS={"L1":(0.50,0.70),"L2":(0.20,0.35),"L3":(0.10,0.20)}
BASE=Path(__file__).resolve().parents[1]
def evaluate(ir_path):
    ir=json.loads(Path(ir_path).read_text(encoding="utf-8")); errors=[]
    try:
        import jsonschema
        schema=json.loads((BASE/"schemas/knowledge_ir.schema.json").read_text(encoding="utf-8"))
        errors.extend("Schema: "+e.message for e in jsonschema.Draft202012Validator(schema).iter_errors(ir))
    except ImportError:
        errors.append("jsonschema is required; install requirements.txt (no silent fallback).")
    units=ir.get("units",[]); ctype=ir.get("content_type","general")
    ids=[u.get("unit_id") for u in units]
    if len(ids)!=len(set(ids)): errors.append("unit_id values must be unique.")
    id_set=set(ids)
    total_w=sum(WEIGHTS.get(u.get("grade","C"),1) for u in units)
    inc_w=sum(WEIGHTS.get(u.get("grade","C"),1) for u in units if u.get("included"))
    cov=inc_w/total_w if total_w else 0.0
    inc=[u for u in units if u.get("included")]; n=len(inc)
    if not n: errors.append("No included knowledge units.")
    ratios={}
    for layer,(lo,hi) in RATIO_BOUNDS.items():
        ratio=sum(1 for u in inc if u.get("layer")==layer)/n if n else 0.0
        ratios[layer]=round(ratio,4)
        if ratio<lo or ratio>hi: errors.append(f"{layer} ratio {ratio:.2%} outside required {lo:.0%}–{hi:.0%}.")
    min_cov=THRESHOLDS.get(ctype,0.85)
    if cov<min_cov: errors.append(f"weighted_coverage {cov:.2%} < required {min_cov:.0%}.")
    if ctype=="short_90s":
        missed=[u.get("unit_id") for u in units if u.get("grade")=="A" and not u.get("included")]
        if missed: errors.append(f"short_90s missed A-grade units: {missed}")
    for u in inc:
        if u.get("layer")=="L3":
            based=u.get("based_on",[])
            if len(based)<2: errors.append(f"L3 unit {u.get('unit_id')} must cite >=2 based_on unit_ids.")
            if u.get("confidence") not in ("high","medium"): errors.append(f"L3 unit {u.get('unit_id')} requires confidence=high|medium.")
            missing=[x for x in based if x not in id_set or x==u.get("unit_id")]
            if missing: errors.append(f"L3 unit {u.get('unit_id')} has invalid based_on IDs: {missing}.")
    return {"status":"PASS" if not errors else "FAIL","weighted_coverage":round(cov,4),
            "layer_ratios":ratios,"included_units":n,"errors":errors}
if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: python3 qa_coverage.py <knowledge_ir.json>");sys.exit(2)
    res=evaluate(sys.argv[1]);print(json.dumps(res,ensure_ascii=False,indent=2));sys.exit(0 if res["status"]=="PASS" else 1)
