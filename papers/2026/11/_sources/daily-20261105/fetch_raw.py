"""Bounded official discovery fetch; raw artifacts only."""
import concurrent.futures, datetime, json, pathlib, sys, urllib.request
ROOT = pathlib.Path(__file__).parent
def fetch(pair):
    name, url = pair
    receipt = {'url': url, 'checked': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 research'})
        with urllib.request.urlopen(req, timeout=40) as r:
            data = r.read(); receipt.update(status=r.status, final_url=r.url, bytes=len(data))
        (ROOT / (name + '.raw')).write_bytes(data)
    except Exception as e:
        receipt['error'] = str(e)
    (ROOT / (name + '.request.json')).write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
    return name, receipt
if __name__ == '__main__':
    pairs = [line.split('|', 1) for line in sys.stdin.read().splitlines() if line]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(fetch, pairs): print(json.dumps(result, ensure_ascii=False))
