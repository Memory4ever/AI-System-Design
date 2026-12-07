"""Fetch a named original once, keeping response status and raw source."""
import datetime as dt
import json
from pathlib import Path
import sys
import urllib.error
import urllib.request

root = Path(__file__).resolve().parent
mode, *ids = sys.argv[1:]
for ident in ids:
    url = f'https://arxiv.org/{mode}/2512.{ident}v1'
    suffix = 'pdf' if mode == 'pdf' else 'html'
    path = root / f'{mode.upper()}_2512.{ident}v1_20261114.{suffix}'
    if path.exists():
        print(ident, 'cached', path.stat().st_size, flush=True)
        continue
    try:
        with urllib.request.urlopen(url, timeout=45) as response:
            raw = response.read()
            status = response.status
        path.write_bytes(raw)
        record = dict(url=url, status=status, size=len(raw), checked_at=dt.datetime.now(dt.timezone.utc).isoformat())
    except Exception as error:
        record = dict(url=url, error=str(error), checked_at=dt.datetime.now(dt.timezone.utc).isoformat())
    path.with_suffix('.request.json').write_text(json.dumps(record, indent=2) + '\n')
    print(ident, record, flush=True)
