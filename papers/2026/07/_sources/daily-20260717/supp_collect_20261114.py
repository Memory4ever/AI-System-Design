"""Bounded raw-source capture for the authorized 2026-07-17 supplement only."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import gzip
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent

def capture(pair):
    label, url = pair
    stamp = datetime.now().astimezone().isoformat()
    target = ROOT / ('SUP_RAW_' + label + '_20261114.json')
    if target.exists():
        print(label, 'exists; not overwritten', flush=True)
        return
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0 AI-System-Design bounded historical research'})
        with urlopen(req, timeout=25) as response:
            body = response.read()
            if body[:2] == b'\x1f\x8b':
                body = gzip.decompress(body)
            raw = {'url': url, 'checked_at': stamp, 'status': response.status,
                   'headers': dict(response.headers), 'text': body.decode('utf-8', errors='replace')}
    except Exception as exc:
        raw = {'url': url, 'checked_at': stamp, 'error': str(exc)}
    target.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + '\n')
    print(label, raw.get('status', raw.get('error')), len(raw.get('text', '')), flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('requests', nargs='+', help='LABEL=URL')
    args = parser.parse_args()
    pairs = [item.split('=', 1) for item in args.requests]
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(capture, pairs))
