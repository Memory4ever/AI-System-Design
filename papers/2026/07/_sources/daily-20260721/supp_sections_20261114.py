"""Print bounded exact-version section excerpts for manual necessary-evidence review."""
import base64
import gzip
import html
import json
import pathlib
import re
import sys

data = json.loads(pathlib.Path(sys.argv[1]).read_text())
raw = gzip.decompress(base64.b64decode(data['body_gzip_base64'])).decode()
headings = list(re.finditer(r'<h([1-4])\b[^>]*>(.*?)</h\1>', raw, re.S))
pattern = re.compile(sys.argv[2], re.I) if len(sys.argv) > 2 else None
limit = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
for index, match in enumerate(headings):
    title = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', match[2]))).strip()
    if pattern is None:
        print(index, title)
        continue
    if not pattern.search(title):
        continue
    end = headings[index + 1].start() if index + 1 < len(headings) else len(raw)
    body = raw[match.end():end]
    body = re.sub(r'<annotation\b.*?</annotation>', '', body, flags=re.S)
    body = re.sub(r'<(?:script|style)\b.*?</(?:script|style)>', '', body, flags=re.S)
    text = html.unescape(re.sub('<[^>]+>', ' ', body))
    text = re.sub(r'\s+', ' ', text).strip()
    print('\n##', index, title, '\n', text[:limit])
    if len(text) > limit:
        print('[Excerpt clipped; section total characters:', len(text), ']')
