#!/usr/bin/env python3
"""Deterministic Gate 3: Scan raw bytes of public HTML for private paths, secrets or meta-slogan bleed."""
import json, re, sys
from pathlib import Path

FORBIDDEN_PATTERNS = [
    (r"/working_dir/", "internal_sandbox_path"),
    (r"/Users/[A-Za-z0-9_.-]+/", "local_mac_path"),
    (r"ghp_[A-Za-z0-9]{20,}", "github_token"),
    (r"sk-[A-Za-z0-9]{20,}", "api_key"),
    (r"看得明、理解到、学得会、做得到", "internal_meta_slogan_bleed"),
]

def scan(html_path: str) -> dict:
    raw = Path(html_path).read_text(encoding="utf-8", errors="replace")
    hits = []
    for pat, label in FORBIDDEN_PATTERNS:
        if re.search(pat, raw):
            hits.append(label)
    return {"status": "PASS" if not hits else "FAIL", "size_bytes": Path(html_path).stat().st_size, "hits": hits}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 check_public_bytes.py <output.html>")
        sys.exit(2)
    res = scan(sys.argv[1])
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["status"] == "PASS" else 1)
