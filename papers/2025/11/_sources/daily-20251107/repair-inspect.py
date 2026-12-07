import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).parent
records = {}
for path in BASE.glob('repair-discover-*.raw'):
    for item in json.loads(path.read_text())['data']:
        records[item['id'].split('.')[-1]] = item
for path in BASE.glob('repair-doi-*.raw'):
    data = json.loads(path.read_text()).get('data')
    if data and data['id'].startswith('10.48550/arxiv.2511.'):
        records[data['id'].split('.')[-1]] = data

def bound(item):
    a = item['attributes']
    versions = [x for x in a['dates'] if x['dateType'] == 'Submitted' and x.get('dateInformation') == 'v1']
    if len(versions) != 1:
        return {'result': 'unique-v1 missing/conflict'}
    submission = versions[0]['date']
    local = datetime.fromisoformat(submission.replace('Z', '+00:00')).astimezone(ZoneInfo('America/New_York'))
    cutoff = local.replace(hour=14, minute=0, second=0, microsecond=0)
    if local > cutoff:
        cutoff += timedelta(days=1)
    while cutoff.weekday() >= 5:
        cutoff += timedelta(days=1)
    announce = cutoff.replace(hour=20)
    if cutoff.weekday() == 4:
        announce += timedelta(days=2)
    lower = announce.astimezone(ZoneInfo('Asia/Shanghai'))
    registered = a.get('registered')
    upper = datetime.fromisoformat(registered.replace('Z', '+00:00')).astimezone(ZoneInfo('Asia/Shanghai')) if registered else None
    client = item['relationships']['client']['data']['id']
    valid = client == 'arxiv.content' and a['state'] == 'findable' and upper and lower <= upper and lower.date() == upper.date()
    return {'submitted_v1': submission, 'lower_bjt': lower.isoformat(), 'registered': registered, 'upper_bjt': upper.isoformat() if upper else None, 'client': client, 'state': a['state'], 'result': str(lower.date()) if valid else 'unresolved'}

if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'titles':
        for identity, item in sorted(records.items()):
            print('2511.' + identity, item['attributes']['titles'][0]['title'])
    elif sys.argv[1] == 'known':
        names = ['FIRST_CALIBRATION.md', 'SECOND_CALIBRATION.md', 'TAIL_NECESSARY_NOTES.md', 'SUP_FIRST_20261013.md']
        ids = set()
        for name in names:
            text = (BASE / name).read_text()
            ids.update(re.findall(r'2511\.(\d{5})', text))
            ids.update(re.findall(r'(?<!\d)\.(\d{5})(?:v\d+|\b)', text))
        for identity in sorted(ids):
            item = records.get(identity)
            print('2511.' + identity, json.dumps(bound(item), ensure_ascii=False) if item else 'MISSING')
    elif sys.argv[1] == 'three':
        for identity in ['03710', '03527', '03092']:
            print(identity, json.dumps(bound(records[identity]), ensure_ascii=False))
    elif sys.argv[1] == 'abstracts':
        for identity in sys.argv[2:]:
            item = records[identity]
            a = item['attributes']
            print('\n### 2511.' + identity + ' ' + a['titles'][0]['title'])
            print('version', a.get('version'), 'dates', json.dumps(a['dates']))
            for description in a.get('descriptions', []):
                print(description['description'])
    elif sys.argv[1] == 'projection':
        projection = {identity: {'doi': item['id'], 'title': item['attributes']['titles'][0]['title'], **bound(item)} for identity, item in sorted(records.items())}
        (BASE / 'repair-date-projection.json').write_text(json.dumps(projection, ensure_ascii=False, indent=2))
        print('projection', len(projection))
