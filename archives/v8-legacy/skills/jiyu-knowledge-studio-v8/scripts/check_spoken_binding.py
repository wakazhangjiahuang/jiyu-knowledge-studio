#!/usr/bin/env python3
"""Deterministic Gate 2: Validate 10-field Spoken Card completeness, unit_id binding & Funnel/Wave metadata."""
import json, sys
from pathlib import Path

REQUIRED_KEYS = [f"f{i:02d}" for i in range(1, 11)]

def evaluate(spoken_path: str, ir_path: str = None) -> dict:
    card = json.loads(Path(spoken_path).read_text(encoding="utf-8"))
    errors = []
    fields = card.get("fields", [])
    by_key = {f.get("key"): f for f in fields}
    for k in REQUIRED_KEYS:
        if k not in by_key:
            errors.append(f"Missing required field: {k}")
        elif not str(by_key[k].get("text", "")).strip():
            errors.append(f"Empty text in field: {k}")
        elif not str(by_key[k].get("ref", "")).strip():
            errors.append(f"Missing unit_id ref in field: {k}")

    tier = card.get("funnelTier")
    if tier not in (0, 1, 2, 3):
        errors.append(f"Invalid funnelTier: {tier} (must be 0..3)")
    wp = card.get("wavePoint")
    if wp not in ("A", "B1", "A2", "B2"):
        errors.append(f"Invalid wavePoint: {wp} (must be A/B1/A2/B2)")

    if ir_path:
        ir = json.loads(Path(ir_path).read_text(encoding="utf-8"))
        valid_ids = {u["unit_id"] for u in ir.get("units", [])}
        for k in ("f04", "f05", "f06", "f07", "f08"):
            ref = str(by_key.get(k, {}).get("ref", ""))
            if ref and not any(uid in ref for uid in valid_ids) and ".." not in ref:
                errors.append(f"Field {k} ref '{ref}' not matched in Knowledge IR")

    return {"status": "PASS" if not errors else "FAIL", "field_count": len(fields), "errors": errors}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 check_spoken_binding.py <spoken_card.json> [knowledge_ir.json]")
        sys.exit(2)
    res = evaluate(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["status"] == "PASS" else 1)
