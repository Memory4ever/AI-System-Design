"""Bounded primary API navigation; no admission or publication-date verdict."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re,json
ROOT=Path(__file__).resolve().parent
ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
already={p.name[8:13] for p in ROOT.glob('SUP_ABS_*v1_20261113.html')}
registered=set()
for raw in ROOT.glob('SUP_RAW_DATACITE_REG*_20261113.json'):
    registered.update(x['id'].split('arxiv.')[-1] for x in json.loads(raw.read_text()).get('data',[]))
for label in ('MODEL','SYSTEM','MULTIMODAL','AGENT'):
    tree=ET.parse(ROOT/f'SUP_RAW_ARXIV_{label}_20261113.xml').getroot()
    entries=tree.findall('a:entry',ns)
    print('\n',label,'total/start/items',*[tree.findtext('o:'+x,namespaces=ns) for x in ('totalResults','startIndex','itemsPerPage')], 'received',len(entries))
    for e in entries:
        url=e.findtext('a:id',namespaces=ns) or ''
        identity=re.search(r'2607\.(\d{5})',url)
        identity=identity.group(1) if identity else url
        if '2607.'+identity in registered and identity not in already:
            print(identity,e.findtext('a:published',namespaces=ns),' '.join((e.findtext('a:title',namespaces=ns) or '').split()))
    if entries: print('first/last',entries[0].findtext('a:published',namespaces=ns),entries[-1].findtext('a:published',namespaces=ns))
