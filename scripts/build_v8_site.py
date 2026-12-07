#!/usr/bin/env python3
"""Build the V8 offline workbench and publishable, searchable knowledge archive."""
import argparse
import hashlib
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import quote
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from build_jiyu_v8_html import build as compile_workbench

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_TOOL = ROOT / 'tools/jiyu-archive/scripts/workbench.py'
CAPTURE = 'assets/v8-release/v8_0.html'
BASELINE = 'corpus_evals/ss27_spoken_gold.json'
SKILL = ROOT / 'skills/jiyu-knowledge-studio-v8'
SKILL_ZIP = 'assets/v8-release/jiyu-v8-skill-connected.zip'
RAW = 'https://raw.githubusercontent.com/wakazhangjiahuang/jiyu-knowledge-studio/main'
SITE = 'https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/'
PUBLIC_FILES = ('README.md','DEPLOY_GUIDE.md','knowledge.json')
PUBLIC_DIRS = ('assets','archives','kernel','schemas','templates','corpus_evals')


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def tree_files(directory):
    return sorted(file for file in directory.rglob('*') if file.is_file() and '__pycache__' not in file.parts and not file.name.startswith('.'))


def package_skill():
    for directory in ('scripts', 'schemas', 'templates', 'corpus_evals'):
        for file in sorted((ROOT / directory).iterdir()):
            if file.name in ('build_v8_site.py','build-registry.mjs','__pycache__') or not file.is_file():
                continue
            shutil.copy2(file, SKILL / directory / file.name)
    (SKILL / 'archives').mkdir(exist_ok=True)
    shutil.copy2(ROOT / 'archives/asset-index.json', SKILL / 'archives/asset-index.json')
    write_json(SKILL / 'OFFLINE-MANIFEST.json', {'version':1,'assets':{
        f.relative_to(SKILL).as_posix():sha(f) for f in tree_files(SKILL) if f.name != 'OFFLINE-MANIFEST.json'}})
    with ZipFile(ROOT / SKILL_ZIP, 'w', compression=ZIP_DEFLATED) as archive:
        for file in tree_files(SKILL):
            info = ZipInfo(SKILL.name + '/' + file.relative_to(SKILL).as_posix(), (2026,12,7,0,0,0))
            archive.writestr(info, file.read_bytes(), compress_type=ZIP_DEFLATED)


def compile_default(temporary):
    original = (ROOT / CAPTURE).read_text(encoding='utf-8')
    marker = re.search(r'<script id="appData" type="application/json">(.*?)</script>',original,re.S)
    data = json.loads(marker[1])
    ss27 = read(ROOT / BASELINE)
    ss27.update(tab='SS27 婴童纺织调色板',badge='既有金标 · 一手原件待核',
                source='来源：随 V8 仓库包提交的既有口播与 IR。原逐字稿与趋势原件待核｜运营波浪示意·非流量预测')
    data['spokenCards'] = [ss27 if card['id'] == ss27['id'] else card for card in data['spokenCards']]
    data['handoff'] = {ss27['id']:{'base_sha256':sha(ROOT / BASELINE)}}
    payload = temporary / 'jiyu-data.json'
    write_json(payload,data)
    html = temporary / 'v8.html'
    compile_workbench(ROOT / 'templates/jiyu_v8_workbench.html', payload, html)
    return html


def manifest():
    paths = [ROOT / name for name in (*PUBLIC_FILES,'.github/workflows/deploy-pages.yml','docs/index.html','index.html','workbench.config.json')]
    for directory in (*PUBLIC_DIRS,'scripts','mcp','skills'):
        paths += tree_files(ROOT / directory)
    entries = []
    for file in sorted(set(paths)):
        path = file.relative_to(ROOT).as_posix()
        entries.append({'path': path,'sha256':sha(file),'raw_url':RAW + '/' + quote(path)})
    return {'name':'jiyu-knowledge-studio','version':'8.0.0','repo_url':'https://github.com/wakazhangjiahuang/jiyu-knowledge-studio',
            'pages_url':SITE,'raw_base':RAW,'asset_count':len(entries),'assets':entries}


def assemble(output, refresh):
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='jiyu-v8-') as temp:
        temporary = Path(temp)
        html = compile_default(temporary)
        if refresh:
            shutil.copyfile(html, ROOT / 'docs/index.html')
            package_skill()
            write_json(ROOT / 'KB-MANIFEST.json', manifest())
        elif html.read_bytes() != (ROOT / 'docs/index.html').read_bytes() or manifest() != read(ROOT / 'KB-MANIFEST.json'):
            raise ValueError('生成文件或公开清单已过期。运行 python3 scripts/build_v8_site.py --refresh。')
        subprocess.run([sys.executable, str(ROOT / 'scripts/check_public_bytes.py'), str(html)],check=True)
        site = temporary / 'archive-site'
        release = site / 'assets/v8-release'
        release.mkdir(parents=True)
        shutil.copyfile(ROOT / 'assets/v8-release/architecture-v8.webp',release / 'architecture-v8.webp')
        subprocess.run([sys.executable,str(ARCHIVE_TOOL),'validate',str(ROOT / 'knowledge.json')],check=True)
        subprocess.run([sys.executable,str(ARCHIVE_TOOL),'build',str(ROOT / 'knowledge.json'),'--output',str(site)],check=True)
        for name in ('assets','domains','registries','workbench'):
            shutil.copytree(site / name, output / name, dirs_exist_ok=True)
        (output / 'workbench/index.html').replace(output / 'workbench/library.html')
        shutil.copyfile(html, output / 'index.html')
        shutil.copyfile(html, output / 'workbench/index.html')
        for name in PUBLIC_DIRS:
            shutil.copytree(ROOT / name, output / name, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        for name in (*PUBLIC_FILES,'.nojekyll','KB-MANIFEST.json','workbench.config.json'):
            shutil.copyfile(ROOT / name, output / name)
        (output / 'mcp').mkdir(exist_ok=True)
        shutil.copyfile(ROOT / 'mcp/README.md', output / 'mcp/README.md')
        print(f'SITE: {output} | {read(output / "registries/index.json")["revision"]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='_site', type=Path)
    parser.add_argument('--refresh', action='store_true')
    args = parser.parse_args()
    try:
        assemble(args.output.resolve(),args.refresh)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'发布构建失败：{error}\n')


if __name__ == '__main__':
    main()
