#!/usr/bin/env python3
"""Build a clean V10.0.1 ChatGPT Skill ZIP from the verified GitHub source."""
import hashlib,json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills"/"jiyu-knowledge-workbench"
OUT=ROOT/"dist"/"jiyu-knowledge-workbench-v10.0.1.zip"
manifest=json.loads((SKILL/"OFFLINE-MANIFEST.json").read_text(encoding="utf-8"))
if manifest.get("version")!="10.0.1":
    raise SystemExit("FAIL: expected Skill version 10.0.1")
for rel,expected in manifest.get("assets",{}).items():
    path=SKILL/rel
    if not path.is_file():
        raise SystemExit(f"FAIL: missing package asset: {rel}")
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise SystemExit(f"FAIL: SHA-256 mismatch: {rel}")
files=[]
for path in sorted(SKILL.rglob("*")):
    if not path.is_file():
        continue
    rel=path.relative_to(SKILL)
    if "__pycache__" in rel.parts or path.suffix==".pyc" or path.name==".DS_Store":
        continue
    if any(part.casefold() in {"v8","legacy"} for part in rel.parts):
        raise SystemExit(f"FAIL: obsolete path in Skill ZIP: {rel}")
    if path.suffix.lower() in {".md",".txt",".json",".py",".yaml",".yml"}:
        text=path.read_text(encoding="utf-8")
        if any(token in text for token in ("archives/v8","corpus_evals/legacy","legacy_sp01","validate_spoken_handoff")):
            raise SystemExit(f"FAIL: obsolete reference in Skill ZIP: {rel}")
    files.append((path,rel.as_posix()))
OUT.parent.mkdir(parents=True,exist_ok=True)
with ZipFile(OUT,"w",ZIP_DEFLATED) as z:
    for path,rel in files:
        z.write(path,arcname=rel)
digest=hashlib.sha256(OUT.read_bytes()).hexdigest()
print(f"PASS: packaged {len(files)} files")
print(f"ZIP: {OUT.relative_to(ROOT)}")
print(f"SHA256: {digest}")
