#!/usr/bin/env python3
"""Run all deterministic regression checks on gold samples & V8 template."""
import subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
checks = [
    ["python3", str(BASE / "scripts/qa_coverage.py"), str(BASE / "corpus_evals/ss27_ir_gold.json")],
    ["python3", str(BASE / "scripts/check_spoken_binding.py"), str(BASE / "corpus_evals/ss27_spoken_gold.json"), str(BASE / "corpus_evals/ss27_ir_gold.json")],
    ["python3", str(BASE / "scripts/check_public_bytes.py"), str(BASE / "templates/jiyu_v8_workbench.html")],
]
for cmd in checks:
    print("RUN:", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        print("FAIL:", r.stderr)
        sys.exit(r.returncode)
print("ALL REGRESSION GATES PASSED!")
