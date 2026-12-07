"""Read chosen top-level evidence sections; do not walk unrelated attachments."""
import pathlib
import re
import sys
from arxiv_navigation import plain

path = pathlib.Path(__file__).parent / (sys.argv[1] + '.raw')
text = path.read_text()
chunks = re.split(r'(<h2\b.*?</h2>)', text, flags=re.S)
for index in range(1, len(chunks), 2):
    title = plain(chunks[index])
    if any(re.search(pattern, title, re.I) for pattern in sys.argv[2:]):
        print('\nSECTION:', title, '\n', plain(chunks[index+1]))
