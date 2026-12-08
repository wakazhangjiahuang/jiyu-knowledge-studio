#!/usr/bin/env python3
"""Compatibility-only validator for historical sp01; never marks it as V10 verified."""
def prepare_handoff(payload):
    errors=[]
    if not isinstance(payload,dict): return {"status":"BLOCKED","errors":["payload must be an object"]}
    if payload.get("asset_id")!="sp01": errors.append("Only legacy asset sp01 is supported.")
    fields=payload.get("fields",[])
    if len(fields)!=10: errors.append(f"Expected 10 fields, received {len(fields)}.")
    for row in fields:
        if not isinstance(row,dict) or not str(row.get("text","")).strip(): errors.append("A field is missing non-empty text.")
    return {"status":"BLOCKED","schema":"jiyu-legacy-sp01-handoff","version":"legacy-compatibility-only","errors":errors,
      "warnings":["sp01 is a historical V8 archive, not a V10 gold fixture.","Original sources and independent semantic review are missing."],
      "next_required":["Attach complete original source materials","Rebuild source_ledger.json and knowledge_ir.json","Run all four V10 gates","Complete independent blind review"]}
