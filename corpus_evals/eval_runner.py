#!/usr/bin/env python3
"""Run V10 positive/synthetic-negative fixtures and end-to-end compilation."""
import json,sys,tempfile
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/"scripts"))
from qa_coverage import evaluate as gate1
from check_spoken_binding import evaluate as gate2
from check_public_bytes import scan as gate3
from build_jiyu_v10_html import build

def assert_ok(label,condition,detail=None):
    print(f"[{'PASS' if condition else 'FAIL'}] {label}")
    if detail is not None: print(json.dumps(detail,ensure_ascii=False,indent=2))
    if not condition: raise SystemExit(1)

qa_ok=gate1(BASE/"corpus_evals/fixtures/qa_pass_fixture.json")
assert_ok("Gate 1 positive 60/30/10 fixture",qa_ok["status"]=="PASS",qa_ok)
qa_bad_ratio=gate1(BASE/"corpus_evals/fixtures/qa_ratio_invalid_fixture.json")
assert_ok("Gate 1 rejects synthetic L2=16.67% fixture",
          qa_bad_ratio["status"]=="FAIL" and any("L2 ratio 16.67%" in e for e in qa_bad_ratio["errors"]),qa_bad_ratio)
sp_ok=gate2(BASE/"corpus_evals/fixtures/spoken_pass_fixture.json",BASE/"corpus_evals/fixtures/qa_pass_fixture.json")
assert_ok("Gate 2 positive ten-field + S point fixture",sp_ok["status"]=="PASS",sp_ok)
sp_bad=gate2(BASE/"corpus_evals/fixtures/spoken_invalid_fixture.json",BASE/"corpus_evals/fixtures/qa_pass_fixture.json")
assert_ok("Gate 2 correctly rejects dangling unit_id",sp_bad["status"]=="FAIL" and any("unit_id ref" in e for e in sp_bad["errors"]),sp_bad)
bad_wave=json.loads((BASE/"corpus_evals/fixtures/spoken_pass_fixture.json").read_text(encoding="utf-8"))
bad_wave["wavePoint"]="Z"
with tempfile.TemporaryDirectory() as tmp:
    bad=Path(tmp)/"bad_wave.json";bad.write_text(json.dumps(bad_wave),encoding="utf-8")
    wave_result=gate2(bad)
    assert_ok("Schema rejects unsupported wave point",wave_result["status"]=="FAIL" and any("Schema:" in e for e in wave_result["errors"]),wave_result)
    secret=Path(tmp)/"secret.html";secret.write_text("<html>ghp_"+"A"*24+"</html>",encoding="utf-8")
    sec=gate3(secret)
    assert_ok("Gate 3 negative secret-token fixture",sec["status"]=="FAIL" and "GitHub classic token" in sec["hits"],sec)
    out=Path(tmp)/"v10_regression.html"
    build(BASE/"templates/jiyu_v10_workbench.html",BASE/"corpus_evals/v10_sample_data.json",out)
    assert_ok("Schema compiler + Gate 3 + Gate 4",out.exists() and out.stat().st_size>100000,{"output_bytes":out.stat().st_size})
print("ALL V10 REGRESSION CHECKS PASSED. Synthetic negative fixtures were rejected as expected.")
