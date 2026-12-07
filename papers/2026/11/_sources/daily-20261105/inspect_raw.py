import gzip, html, pathlib, re, sys
ROOT = pathlib.Path(__file__).parent
def clean(s):
    s = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', s, flags=re.S)
    return html.unescape(re.sub('<[^>]+>', ' ', s))
for name in sys.argv[1:]:
    data = (ROOT / (name+'.raw')).read_bytes()
    if data[:2] == b'\x1f\x8b': data = gzip.decompress(data)
    s = data.decode('utf-8')
    print('\nSOURCE', name)
    if name.startswith('arxiv-'):
        matches = list(re.finditer(r'<h3>(.*?)</h3>', s))
        for i, m in enumerate(matches):
            if '4 Nov 2026' not in m[1]: continue
            block = s[m.end():matches[i+1].start() if i+1<len(matches) else len(s)]
            print(clean(m[1]))
            for entry in re.findall(r'<dt>(.*?)</dd>', block, re.S):
                ids = re.findall(r'/abs/(\d+\.\d+)', entry)
                title = re.search(r"list-title mathjax.*?</span>(.*?)</div>", entry,re.S)
                if ids and title: print(ids[0], ' '.join(clean(title[1]).split()))
    elif name.startswith('html-'):
        s = re.sub(r'</(?:p|h[1-6]|tr|section)>', '\n', s)
        t = '\n'.join(' '.join(x.split()) for x in clean(s).splitlines() if x.strip())
        (ROOT / (name+'.txt')).write_text(t)
        print('extracted', len(t), 'characters to', name+'.txt')
    elif name.startswith('abs-'):
        for pattern in [r'<h1.*?</h1>', r'<blockquote.*?</blockquote>', r'<td class="tablecell comments".*?</td>', r'<div class="submission-history".*?</div>']:
            m = re.search(pattern, s, re.S)
            if m: print(' '.join(clean(m[0]).split()))
    else:
        t = re.sub(r'\s+', ' ', clean(s))
        print(t[:28000])
