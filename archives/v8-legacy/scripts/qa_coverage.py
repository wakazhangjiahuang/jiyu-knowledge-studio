#!/usr/bin/env python3
"""Deterministic Gate 1: Check A/B/C weighted coverage & L1/L2/L3 ratio bounds."""
import argparse, json, sys
from pathlib import Path

WEIGHTS = {"A": 3, "B": 2, "C": 1}
THRESHOLDS = {"general": 0.85, "tutorial": 0.90, "short_90s": 0.85}

def evaluate(ir_path: str, strict_ratios: bool = False) -> dict:
    ir = json.loads(Path(ir_path).read_text(encoding="utf-8"))
    units = ir.get("units", [])
    ctype = ir.get("content_type", "general")
    total_w = sum(WEIGHTS.get(u.get("grade", "C"), 1) for u in units)
    inc_w = sum(WEIGHTS.get(u.get("grade", "C"), 1) for u in units if u.get("included"))
    cov = (inc_w / total_w) if total_w else 0.0

    inc_units = [u for u in units if u.get("included")]
    n_inc = max(1, len(inc_units))
    l1 = sum(1 for u in inc_units if u.get("layer") == "L1") / n_inc
    l2 = sum(1 for u in inc_units if u.get("layer") == "L2") / n_inc
    l3 = sum(1 for u in inc_units if u.get("layer") == "L3") / n_inc

    errors = []
    min_cov = THRESHOLDS.get(ctype, 0.85)
    if cov < min_cov:
        errors.append(f"weighted_coverage {cov:.2%} < required {min_cov:.0%}")
    if ctype == "short_90s":
        missed_a = [u["unit_id"] for u in units if u.get("grade") == "A" and not u.get("included")]
        if missed_a:
            errors.append(f"short_90s missed A-grade units: {missed_a}")
    if l1 < 0.50:
        errors.append(f"L1 ratio {l1:.2%} < 50% (hollow summary risk)")
    if strict_ratios:
        for name, ratio, low, high in (("L1", l1, .50, .70), ("L2", l2, .20, .35), ("L3", l3, .10, .20)):
            if not low <= ratio <= high:
                errors.append(f"{name} ratio {ratio:.2%} outside {low:.0%}–{high:.0%}")
    for u in inc_units:
        if u.get("layer") == "L3" and len(u.get("based_on", [])) < 2:
            errors.append(f"L3 unit {u.get('unit_id')} must cite >=2 based_on unit_ids")

    return {
        "status": "PASS" if not errors else "FAIL",
        "weighted_coverage": round(cov, 4),
        "layer_ratios": {"L1": round(l1, 3), "L2": round(l2, 3), "L3": round(l3, 3)},
        "errors": errors,
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ir')
    parser.add_argument('--strict-ratios', action='store_true', help='Apply all V8 layer ranges to new material')
    args = parser.parse_args()
    res = evaluate(args.ir, args.strict_ratios)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res['status'] == 'PASS' else 1)
