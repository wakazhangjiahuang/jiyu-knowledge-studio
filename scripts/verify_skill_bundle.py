#!/usr/bin/env python3
"""Verify V10.0.1 Skill offline assets and online GitHub manifest access."""
import hashlib,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills"/"jiyu-knowledge-workbench"
manifest=json.loads((SKILL/"OFFLINE-MANIFEST.json").read_text(encoding="utf-8"))
if manifest.get("name")!="jiyu-knowledge-workbench" or manifest.get("version")!="10.0.1":
    raise SystemExit("FAIL: Skill package identity/version mismatch")
for rel,expected in manifest.get("assets",{}).items():
    path=SKILL/rel
    if not path.is_file():
        raise SystemExit(f"FAIL: missing Skill asset: {rel}")
    actual=hashlib.sha256(path.read_bytes()).hexdigest()
    if actual!=expected:
        raise SystemExit(f"FAIL: Skill asset SHA-256 mismatch: {rel}")
for rel in ("SKILL.md","START_PROMPT.txt","README.md"):
    body=(SKILL/rel).read_text(encoding="utf-8")
    if re.search(r"V8|sp01|archives/v8|corpus_evals/legacy",body,re.I):
        raise SystemExit(f"FAIL: obsolete execution reference remains in {rel}")
reader=SKILL/"scripts"/"read_kb.py"
for mode in ("--offline","--online"):
    result=subprocess.run([sys.executable,str(reader),"kernel/00_v10_engineering_baseline.md",mode],
                           capture_output=True,text=True,timeout=90)
    if result.returncode!=0:
        raise SystemExit(f"FAIL: Skill {mode} knowledge read: {result.stderr or result.stdout}")
    if "V10.0" not in result.stdout:
        raise SystemExit(f"FAIL: Skill {mode} returned unexpected baseline content")
print(f"PASS: {len(manifest['assets'])} Skill assets SHA-256 verified")
print("PASS: offline Skill knowledge read")
print("PASS: online GitHub Raw manifest and knowledge read")
