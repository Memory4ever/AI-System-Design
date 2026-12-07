"""Read-only primary-page retrieval; stdout is captured using apply_patch."""
import html
import json
import re
import sys
import urllib.request

dates_only = '--dates' in sys.argv
v1_only = '--v1' in sys.argv
for identity in [item for item in sys.argv[1:] if item not in ('--dates', '--v1')]:
    print('\n# ' + identity)
    for kind, url in [('date', 'https://api.datacite.org/dois/10.48550/arxiv.' + identity), ('abs', 'https://arxiv.org/abs/' + identity), ('v1', 'https://arxiv.org/html/' + identity + 'v1')]:
        if dates_only and kind == 'v1':
            continue
        if v1_only and kind != 'v1':
            continue
        print('\n## ' + kind + ' ' + url)
        try:
            raw = urllib.request.urlopen(url, timeout=45).read().decode()
            if kind == 'date':
                if dates_only:
                    payload = json.loads(raw)['data']
                    print(json.dumps({'id': payload['id'], 'relationships': payload.get('relationships'), 'attributes': {key: payload['attributes'].get(key) for key in ['doi', 'publisher', 'state', 'created', 'registered', 'dates', 'version', 'titles', 'relatedIdentifiers']}}, ensure_ascii=False))
                else:
                    print(raw)
            else:
                raw = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', raw, flags=re.S)
                raw = re.sub(r'<(?:p|h[1-6]|div|tr|section|li)\b[^>]*>', '\n', raw)
                raw = html.unescape(re.sub('<[^>]+>', ' ', raw))
                print('\n'.join(' '.join(line.split()) for line in raw.splitlines() if line.strip()))
        except Exception as exc:
            print('FETCH ERROR: ' + str(exc))
