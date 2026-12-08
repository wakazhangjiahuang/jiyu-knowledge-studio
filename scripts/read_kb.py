#!/usr/bin/env python3
"""Read public Jiyu V10 assets and verify their SHA-256 manifest before use."""
import argparse,hashlib,json,re,sys
from pathlib import Path,PurePosixPath
from urllib.parse import quote
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
RAW="https://raw.githubusercontent.com/wakazhangjiahuang/jiyu-knowledge-studio/main/"
LOCAL_PREFIXES=("kernel/","schemas/","templates/","scripts/","corpus_evals/","archives/")

def safe_path(path):
    if not isinstance(path,str) or not re.fullmatch(r"[A-Za-z0-9._/-]+",path):
        raise ValueError("资产路径格式无效")
    parts=PurePosixPath(path).parts
    if not parts or parts[0]=="/" or ".." in parts or "\\" in path:
        raise ValueError("资产必须使用相对仓库路径")
    return path

def document(data): return json.loads(data.decode("utf-8"))
def fetch(url):
    with urlopen(url,timeout=20) as response: data=response.read(10_000_001)
    if len(data)>10_000_000: raise ValueError("知识库文件超过 10 MB")
    return data

class KnowledgeBase:
    def __init__(self,online=False):
        self.online=online;self.root=ROOT
        raw=fetch(RAW+"KB-MANIFEST.json") if online else (ROOT/"KB-MANIFEST.json").read_bytes()
        self.manifest=document(raw)
        if self.manifest.get("name")!="jiyu-knowledge-studio" or self.manifest.get("version") not in ("10.0.0","10.0.1"):
            raise ValueError("知识库 ID 或 V10 版本不符")
        self.assets={e["path"]:e for e in self.manifest["assets"]}
    def read(self,path):
        path=safe_path(path);entry=self.assets.get(path)
        if not entry: raise ValueError(f"资产未在公开清单中：{path}")
        data=fetch(RAW+quote(path)) if self.online else (self.root/path).read_bytes()
        actual=hashlib.sha256(data).hexdigest()
        if actual!=entry["sha256"]: raise ValueError(f"资产 SHA-256 不符：{path}")
        return data

def bundled_copy(path):
    path=safe_path(path)
    if not path.startswith(LOCAL_PREFIXES): raise ValueError("离线包没有该类资产")
    manifest=document((ROOT/"OFFLINE-MANIFEST.json").read_bytes())
    expected=manifest.get("assets",{}).get(path)
    if not expected: raise ValueError(f"离线包未包含资产：{path}")
    data=(ROOT/path).read_bytes()
    if hashlib.sha256(data).hexdigest()!=expected: raise ValueError(f"离线资产 SHA-256 不符：{path}")
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("path")
    g=p.add_mutually_exclusive_group(required=True);g.add_argument("--online",action="store_true");g.add_argument("--offline",action="store_true")
    a=p.parse_args()
    try:
        data=bundled_copy(a.path) if a.offline else KnowledgeBase(online=True).read(a.path)
        sys.stdout.buffer.write(data)
    except (OSError,ValueError,KeyError) as e: p.exit(1,f"知识库读取失败：{e}\n")
if __name__=="__main__": main()
