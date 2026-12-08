#!/usr/bin/env python3
"""Gate 3: scan final public HTML bytes for secrets, private paths and restricted content."""
import json,re,sys
from pathlib import Path
PATTERNS=[
 (r"ghp_[A-Za-z0-9]{20,}","GitHub classic token"),
 (r"github_pat_[A-Za-z0-9_]{20,}","GitHub fine-grained token"),
 (r"sk-[A-Za-z0-9_-]{20,}","API secret-like token"),
 (r"AIza[0-9A-Za-z_-]{30,}","Google API key"),
 (r"xox[baprs]-[A-Za-z0-9-]{10,}","Slack token"),
 (r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----","private key"),
 (r"(?i)(?:/Users/[^/]+/|/home/[^/]+/|[A-Z]:\\\\Users\\\\[^\\\\]+\\\\)","private local path"),
]
def scan(path):
    data=Path(path).read_bytes()
    try: text=data.decode("utf-8")
    except UnicodeDecodeError: return {"status":"FAIL","size_bytes":len(data),"hits":["HTML is not valid UTF-8"]}
    hits=[label for pattern,label in PATTERNS if re.search(pattern,text)]
    return {"status":"PASS" if not hits else "FAIL","size_bytes":len(data),"hits":hits}
if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: python3 check_public_bytes.py <public.html>");sys.exit(2)
    res=scan(sys.argv[1]);print(json.dumps(res,ensure_ascii=False,indent=2));sys.exit(0 if res["status"]=="PASS" else 1)
