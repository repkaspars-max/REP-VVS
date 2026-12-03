#!/usr/bin/env python3
"""Inject a noindex robots meta tag into published HTML.

Used only as the build command on the Render test site so the preview
is not indexed. The live site build command remains `echo ok` and does
not run this script.
"""
from pathlib import Path

META = '<meta name="robots" content="noindex, nofollow">'
count = 0
for path in Path("public").rglob("*.html"):
    text = path.read_text(encoding="utf-8")
    if 'name="robots"' in text:
        continue
    if "<head>" not in text:
        continue
    path.write_text(text.replace("<head>", "<head>\n  " + META, 1), encoding="utf-8")
    count += 1
print(f"ok: injected noindex into {count} html files")
