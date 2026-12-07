"""Read-only arXiv discovery; prints exact API title/abstract records for review."""
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

queries = {
    'model': '(cat:cs.CL OR cat:cs.LG) AND (ti:"language model" OR abs:"language model" OR ti:transformer OR ti:MoE OR ti:"foundation model" OR ti:pretraining OR ti:"reinforcement learning")',
    'agent': '(cat:cs.AI OR cat:cs.IR OR cat:cs.MA) AND (ti:agent OR abs:"language model" OR ti:reasoning OR ti:memory OR ti:retrieval OR ti:planning)',
    'multimodal': '(cat:cs.CV OR cat:cs.RO) AND (ti:"foundation model" OR ti:multimodal OR ti:"world model" OR ti:"vision language" OR ti:"vision-language" OR ti:diffusion OR ti:VLA OR ti:"video generation")',
    'systems': '(cat:cs.DC OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF) AND (abs:"language model" OR abs:GPU OR abs:transformer OR abs:"model training" OR abs:MoE OR abs:inference)',
}
key = sys.argv[1]
query = 'submittedDate:[202607201800 TO 202607211800] AND (' + queries[key] + ')'
url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': query, 'start': 0, 'max_results': 300, 'sortBy': 'submittedDate', 'sortOrder': 'ascending'})
data = urllib.request.urlopen(url, timeout=45).read()
root = ET.fromstring(data)
n = {'a': 'http://www.w3.org/2005/Atom', 'o': 'http://a9.com/-/spec/opensearch/1.1/', 'x': 'http://arxiv.org/schemas/atom'}
entries = root.findall('a:entry', n)
print('# arXiv discovery — ' + key)
print('\nURL: ' + url)
print('\nTotal: ' + root.findtext('o:totalResults', namespaces=n) + '; received: ' + str(len(entries)) + '; start: 0; max_results: 300. Submitted-date discovery only, NOT public-date evidence. Exact API current title/abstract retained below; revisions require v1 identity checks when adopted.\n')
for item in entries:
    def field(name):
        return ' '.join((item.findtext('a:' + name, default='', namespaces=n)).split())
    print('## ' + field('id'))
    print('\nTitle: ' + field('title'))
    print('\nSubmitted: ' + field('published') + '; Updated: ' + field('updated'))
    print('\nCategories: ' + ', '.join(c.attrib['term'] for c in item.findall('a:category', n)))
    print('\nAbstract: ' + field('summary') + '\n')
