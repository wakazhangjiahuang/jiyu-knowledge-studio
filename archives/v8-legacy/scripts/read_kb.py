#!/usr/bin/env python3
"""Read requested public V8 assets and verify each manifest checksum."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = 'https://raw.githubusercontent.com/wakazhangjiahuang/jiyu-knowledge-studio/main/'
LOCAL_PREFIXES = ('references/', 'schemas/', 'templates/', 'scripts/', 'corpus_evals/', 'archives/')


def safe_path(path):
    if not isinstance(path, str) or not re.fullmatch(r'[A-Za-z0-9._/-]+', path):
        raise ValueError('资产路径格式无效')
    parts = PurePosixPath(path).parts
    if not parts or parts[0] == '/' or '..' in parts or '\\' in path:
        raise ValueError('资产必须使用相对仓库路径')
    return path


def document(data):
    return json.loads(data.decode('utf-8'))


def fetch(url):
    with urlopen(url, timeout=14) as response:
        data = response.read(10_000_001)
    if len(data) > 10_000_000:
        raise ValueError('知识库文件超过 10 MB')
    return data


class KnowledgeBase:
    def __init__(self, online=False):
        self.online = online
        self.root = ROOT
        raw = fetch(RAW + 'KB-MANIFEST.json') if online else (ROOT / 'KB-MANIFEST.json').read_bytes()
        self.manifest = document(raw)
        if self.manifest.get('name') != 'jiyu-knowledge-studio':
            raise ValueError('知识库 ID 不符')
        self.assets = {entry['path']:entry for entry in self.manifest['assets']}

    def read(self, path):
        path = safe_path(path)
        entry = self.assets.get(path)
        if not entry:
            raise ValueError(f'资产未在公开清单中：{path}')
        data = fetch(RAW + quote(path)) if self.online else (self.root / path).read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        if actual != entry['sha256']:
            raise ValueError(f'资产哈希不符：{path}')
        return data


def bundled_copy(path):
    original = safe_path(path)
    relative = 'references/' + original.split('/', 1)[1] if original.startswith('kernel/') else original
    if not relative.startswith(LOCAL_PREFIXES):
        raise ValueError('离线包没有该类资产')
    entries = document((ROOT / 'OFFLINE-MANIFEST.json').read_bytes())['assets']
    data = (ROOT / relative).read_bytes()
    if hashlib.sha256(data).hexdigest() != entries.get(relative):
        raise ValueError(f'离线资产哈希不符：{relative}')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', help='A path from KB-MANIFEST.json')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--online', action='store_true')
    mode.add_argument('--offline', action='store_true', help='Read and verify the Skill package copy')
    args = parser.parse_args()
    try:
        data = bundled_copy(args.path) if args.offline else KnowledgeBase(args.online).read(args.path)
        sys.stdout.buffer.write(data)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f'知识库读取失败：{error}\n')


if __name__ == '__main__':
    main()
