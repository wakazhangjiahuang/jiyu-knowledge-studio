#!/usr/bin/env python3
"""Validate and return an editable spoken-card draft with its V8 source binding."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BASELINE = 'corpus_evals/ss27_spoken_gold.json'
IR = 'corpus_evals/ss27_ir_gold.json'
SCHEMA = 'jiyu-knowledge-studio/spoken-handoff'
MAX_TEXT = 32_000


def load_document(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))


def bindings(ref, item, units):
    if item == 'f09' and ref == 'CTA-01':
        return []
    if ref in units:
        return [ref]
    match = re.fullmatch(r'([A-Za-z0-9-]+-)(\d+)\.\.(\d+)', ref)
    if match:
        prefix, first, last = match.groups()
        if len(first) == len(last) and 0 <= int(last) - int(first) < 100:
            keys = [f'{prefix}{idx:0{len(first)}d}' for idx in range(int(first), int(last) + 1)]
            if all(key in units for key in keys):
                return keys
    raise ValueError(f'{item} 引用了无效的知识单元：{ref}')


def prepare_handoff(payload):
    if not isinstance(payload, dict) or payload.get('schema') != SCHEMA or payload.get('version') != 1:
        raise ValueError('交接文件格式或版本不匹配')
    gold = load_document(BASELINE)
    sha = hashlib.sha256((ROOT / BASELINE).read_bytes()).hexdigest()
    if payload.get('asset_id') != gold['id'] or payload.get('base_sha256') != sha:
        raise ValueError('资产 ID 或原稿版本不同，请重新载入对应档案')
    rows = payload.get('fields')
    if not isinstance(rows, list) or len(rows) != len(gold['fields']):
        raise ValueError('交接必须包含完整十字段')
    units = {row['unit_id'] for row in load_document(IR)['units'] if row['included']}
    result = []
    changed = []
    for row, original in zip(rows, gold['fields']):
        key, ref = original['key'], original['ref']
        if not isinstance(row, dict) or row.get('key') != key or row.get('ref') != ref:
            raise ValueError(f'{key} 的编号或原始证据引用被改动')
        text = row.get('text')
        if not isinstance(text, str) or not text.strip() or len(text) > MAX_TEXT:
            raise ValueError(f'{key} 内容为空或超过 {MAX_TEXT} 字符')
        if text != original['text']:
            changed.append(key)
        result.append({'key': key, 'ref': ref, 'text': text, 'unit_ids': bindings(ref, key, units)})
    return {'schema': SCHEMA, 'version': 1, 'kind': 'skill-result', 'asset_id': gold['id'], 'base_sha256': sha,
            'fields': result, 'changed_fields': changed, 'structure_status': 'PASS', 'semantic_review': 'PENDING',
            'funnelTier': gold['funnelTier'], 'wavePoint': gold['wavePoint']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        if args.input.stat().st_size > 2_000_000:
            raise ValueError('交接文件过大')
        result = prepare_handoff(json.loads(args.input.read_text(encoding='utf-8')))
        data = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
        if args.output:
            args.output.write_text(data, encoding='utf-8')
        else:
            sys.stdout.write(data)
    except (OSError, ValueError) as error:
        parser.exit(1, f'交接失败：{error}\n')


if __name__ == '__main__':
    main()
