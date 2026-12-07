#!/usr/bin/env python3
"""Compile a jiyu_data.json payload into a self-contained offline 技域 V8.0 HTML workbench."""
import json, re, sys
from pathlib import Path

def build(template_html: str, data_json: str, out_html: str):
    tpl = Path(template_html).read_text(encoding="utf-8")
    payload = json.loads(Path(data_json).read_text(encoding="utf-8"))
    serialized = json.dumps(payload, ensure_ascii=False).replace("</script>", "<\\/script>")
    out = re.sub(
        r'<script id="appData" type="application/json">.*?</script>',
        lambda _: f'<script id="appData" type="application/json">{serialized}</script>',
        tpl,
        count=1,
        flags=re.S,
    )
    Path(out_html).write_text(out, encoding="utf-8")
    print(f"BUILT: {out_html} ({Path(out_html).stat().st_size} bytes)")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python3 build_jiyu_v8_html.py <v8_template.html> <data.json> <output.html>")
        sys.exit(2)
    build(sys.argv[1], sys.argv[2], sys.argv[3])
