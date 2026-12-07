"""Bounded source recovery for this Daily; raw responses are never review claims."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import URLError, HTTPError

ROOT = Path(__file__).resolve().parent


def fetch(name, url, params=None, body=None, headers=None):
    raw_path = ROOT / (name + '.raw')
    if raw_path.exists():
        return raw_path.read_bytes()
    meta = {'url': url, 'params': params, 'body': body,
            'headers': headers, 'checked_at': datetime.now(timezone.utc).isoformat()}
    if params:
        url += ('&' if '?' in url else '?') + urlencode(params)
    request_headers = {'User-Agent': 'AI-System-Design-Research/1.0'}
    request_headers.update(headers or {})
    if body is not None:
        request_headers['Content-Type'] = 'application/json'
    try:
        request = Request(url, data=json.dumps(body).encode() if body is not None else None,
                          headers=request_headers)
        try:
            response = urlopen(request, timeout=90)
        except HTTPError as error:
            response = error
        data = response.read()
        raw_path.write_bytes(data)
        meta.update(status=response.status, final_url=response.url,
                    bytes=len(data), content_type=response.headers.get('content-type'))
    except (URLError, TimeoutError) as error:
        meta['error'] = str(error)
        data = b''
    (ROOT / (name + '.request.json')).write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    print(name, meta.get('status'), meta.get('bytes'), meta.get('error', ''), flush=True)
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('name')
    parser.add_argument('url')
    parser.add_argument('--params', default='null')
    parser.add_argument('--body', default='null')
    parser.add_argument('--headers', default='null')
    args = parser.parse_args()
    fetch(args.name, args.url, json.loads(args.params), json.loads(args.body), json.loads(args.headers))
