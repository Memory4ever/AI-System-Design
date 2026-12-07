"""Bounded Nov02 original-source retrieval; responses are research artifacts."""
import concurrent.futures
import datetime
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).parent

def fetch(item):
    name, url = item
    record = {'url': url, 'checked_at': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()}
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 Research inspection'})
        with urllib.request.urlopen(request, timeout=40) as response:
            body = response.read()
            record.update(status=response.status, final_url=response.url, bytes=len(body))
        (ROOT / (name + '.raw')).write_bytes(body)
    except Exception as exc:
        record['error'] = str(exc)
    (ROOT / (name + '.request.json')).write_text(json.dumps(record, ensure_ascii=False, indent=2))
    return record | {'name': name}

if __name__ == '__main__':
    if sys.argv[1] == '--abs':
        items = [('abs-' + ident, 'https://arxiv.org/abs/2610.' + ident) for ident in sys.argv[2:]]
    elif sys.argv[1] == '--html':
        items = [(ident + 'v1', 'https://arxiv.org/html/2610.' + ident + 'v1') for ident in sys.argv[2:]]
    else:
        items = json.loads(sys.argv[1])
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for result in pool.map(fetch, items):
            print(json.dumps(result, ensure_ascii=False))
