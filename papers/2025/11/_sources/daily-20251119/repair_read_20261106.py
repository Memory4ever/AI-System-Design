import json
import re
import sys
from datetime import datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
NY = ZoneInfo('America/New_York')
BJT = ZoneInfo('Asia/Shanghai')


def earliest(value):
    submitted = datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(NY)
    for offset in range(10):
        day = submitted.date() + timedelta(days=offset)
        if day.weekday() in (4, 5):
            continue
        cutoff_day = day - timedelta(days=2) if day.weekday() == 6 else day
        cutoff = datetime.combine(cutoff_day, time(14), NY)
        if submitted <= cutoff:
            return datetime.combine(day, time(20), NY).astimezone(BJT)


def records():
    found = {}
    for path in sorted(ROOT.glob('REPAIR_joint-*.json')):
        if '.receipt.' in path.name:
            continue
        for obj in json.loads(path.read_text()).get('data', []):
            found[obj['id']] = (obj, path.name)
    return found


mode = sys.argv[1]
if mode in ('titles', 'ab'):
    data = records()
    selected = set(sys.argv[2:])
    for doi, (obj, source) in sorted(data.items()):
        aid = doi.rsplit('.', 1)[-1]
        a = obj['attributes']
        identity = doi.split('arxiv.')[-1]
        if selected and identity not in selected:
            continue
        print(identity, a['titles'][0]['title'], '|', source)
        if mode == 'ab':
            for desc in a.get('descriptions', []):
                if desc.get('descriptionType') == 'Abstract':
                    print(desc['description'])
            print('DATES', a.get('dates'), 'registered', a.get('registered'))
elif mode == 'dates':
    for path in sorted(ROOT.glob('*datacite*.json')):
        if '.receipt.' in path.name or 'definition' in path.name:
            continue
        data = json.loads(path.read_text()).get('data')
        if not isinstance(data, dict):
            continue
        a = data['attributes']
        v1 = [d for d in a['dates'] if d.get('dateInformation') == 'v1' and d['dateType'] == 'Submitted']
        lower = earliest(v1[0]['date']) if len(v1) == 1 else None
        upper = datetime.fromisoformat(a['registered'].replace('Z', '+00:00')).astimezone(BJT) if a.get('registered') else None
        client = data['relationships']['client']['data']['id']
        print(data['id'].split('arxiv.')[-1], a['titles'][0]['title'], '|', v1, '|', lower, '|', upper, '|', client, a['state'], '|', path.name)
elif mode == 'google':
    from bs4 import BeautifulSoup
    for path in sorted(ROOT.glob('REPAIR_google-pubs-p*.html')):
        soup = BeautifulSoup(path.read_text(), 'html.parser')
        print('PAGE', path.name)
        for card in soup.select('.row-card'):
            title = card.select_one('.row-card__title')
            print(title.get_text(' ', strip=True) if title else card.get_text(' ', strip=True)[:160])
            if len(sys.argv) > 2 and sys.argv[2] == 'ab':
                print(card.get_text(' ', strip=True))
        if not soup.select('.row-card'):
            for node in soup.select('[data-hot-swap]'):
                if node.get('data-hot-swap') != 'pagination':
                    print(node.get_text(' ', strip=True)[:22000])
        print('PAGINATION', [(a.get('data-page'), a.get('aria-disabled')) for a in soup.select('nav.pagination a')])
        print('SCRIPTS', [a.get('src') for a in soup.select('script[src]')])
elif mode == 'hunyuan':
    obj = json.loads((ROOT / 'REPAIR_hunyuan-zh-all.json').read_text())
    print('code', obj['code'], 'total', obj['data']['totalNum'])
    for item in obj['data']['list']:
        print({k: v for k, v in item.items() if k in ('id', 'lang', 'title', 'publicAt', 'publishedAt', 'displayPublishTime')})
elif mode == 'official':
    from bs4 import BeautifulSoup
    known = {doi.split('arxiv.')[-1] for doi in records()}
    shown = set()
    for path in sorted(ROOT.glob('REPAIR_official-*.html')):
        soup = BeautifulSoup(path.read_text(), 'html.parser')
        ids = []
        print('LIST', path.name, soup.select_one('.paging').get_text(' ', strip=True) if soup.select_one('.paging') else 'no paging')
        for dt in soup.select('dt'):
            link = dt.select_one('a[title="Abstract"]')
            if not link:
                continue
            aid = link.get('href', '').split('/')[-1]
            ids.append(aid)
            if not ('2511.11572' <= aid <= '2511.13720') or aid in known or aid in shown:
                continue
            dd = dt.find_next_sibling('dd')
            title = dd.select_one('.list-title')
            if title:
                shown.add(aid)
                print(aid, title.get_text(' ', strip=True).removeprefix('Title:').strip())
        print('READ-BOUND', min(ids) if ids else None, max(ids) if ids else None, 'page count', len(ids))
elif mode in ('html', 'html-text'):
    from bs4 import BeautifulSoup
    aid = sys.argv[2]
    path = ROOT / f'REPAIR_{aid}v1.html'
    soup = BeautifulSoup(path.read_text(), 'html.parser')
    if len(sys.argv) == 3:
        for sec in soup.select('section'):
            head = sec.find(re.compile('^h[1-6]$'), recursive=False)
            if head:
                print(sec.get('id'), head.get_text(' ', strip=True))
    else:
        for sid in sys.argv[3:]:
            sec = soup.find(id=sid)
            print('SECTION', sid)
            if sec and mode == 'html-text':
                sec = BeautifulSoup(str(sec), 'html.parser')
                excluded = sec.select('figure, table, pre')
                print('OMITTED-BLOCKS', [node.get('id') for node in excluded])
                for node in excluded:
                    if node.parent is not None:
                        node.decompose()
            print(sec.get_text(' ', strip=True) if sec else 'MISSING')
