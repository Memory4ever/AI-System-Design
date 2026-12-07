"""Recover only the 167 named potential identities; no discovery or full text."""
import concurrent.futures
import datetime as dt
import json
from pathlib import Path
import re
import urllib.request
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
baseline = (ROOT / 'baseline-before-supplement-20261114.md').read_text()
section = baseline.split('**终态保留项：167必要公开日**', 1)[1].split('## 6.', 1)[0]
ids = sorted(set(re.findall(r'`(\d{5})`', section)))
assert len(ids) == 167, len(ids)
NY = ZoneInfo('America/New_York')
BJT = ZoneInfo('Asia/Shanghai')

def earliest(value):
    submitted = dt.datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(NY)
    day = submitted.date()
    while True:
        cutoff = dt.datetime.combine(day, dt.time(14), NY)
        if day.weekday() < 5 and submitted < cutoff:
            announce = day + dt.timedelta(days=2 if day.weekday() == 4 else 0)
            return dt.datetime.combine(announce, dt.time(20), NY)
        day += dt.timedelta(days=1)

def fetch(short):
    ident = '2512.' + short
    url = 'https://api.datacite.org/dois/10.48550/arXiv.' + ident
    path = ROOT / ('DATACITE_' + ident + '_20261114.json')
    try:
        if not path.exists():
            with urllib.request.urlopen(url, timeout=40) as response:
                raw = response.read()
            json.loads(raw)
            path.write_bytes(raw)
        obj = json.loads(path.read_bytes())['data']
        a = obj['attributes']
        v1 = [d['date'] for d in a['dates'] if d.get('dateType') == 'Submitted' and d.get('dateInformation') == 'v1']
        assert a['doi'].lower() == '10.48550/arxiv.' + ident
        assert obj['relationships']['client']['data']['id'] == 'arxiv.content'
        assert a['state'] == 'findable'
        assert len(v1) == 1
        lo = earliest(v1[0]).astimezone(BJT)
        hi = dt.datetime.fromisoformat(a['registered'].replace('Z', '+00:00')).astimezone(BJT)
        status = 'conflict' if lo > hi else ('Dec12' if lo.date() == hi.date() == dt.date(2025, 12, 12) else ('outside-arxiv' if lo.date() > dt.date(2025, 12, 12) or hi.date() < dt.date(2025, 12, 12) else 'cross-day'))
        return dict(id=ident, url=url, title=a['titles'][0]['title'], submitted_v1=v1[0], registered=a['registered'], lower_bjt=lo.isoformat(), upper_bjt=hi.isoformat(), status=status, dates=a['dates'])
    except Exception as error:
        return dict(id=ident, url=url, error=str(error), status='unresolved')

if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(fetch, ids))
    result = dict(checked_at=dt.datetime.now(BJT).isoformat(), scope='167 existing named potential identities only', rows=rows)
    (ROOT / 'DATE_RESULTS_20261114.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    for status in sorted(set(r['status'] for r in rows)):
        print(status, sum(r['status'] == status for r in rows))
    for row in rows:
        if row['status'] in ('Dec12', 'cross-day', 'conflict', 'unresolved'):
            print(row['id'], row['status'], row.get('title', row.get('error')))
