"""Read explicit heading blocks for a scoped claim, retaining complete selected blocks."""
import pathlib
import re
import sys
from arxiv_navigation import plain

path = pathlib.Path(__file__).parent / (sys.argv[1] + '.raw')
source = re.sub(r'<annotation\b.*?</annotation>', '', path.read_text(), flags=re.S)
chunks = re.split(r'(<h[234]\b.*?</h[234]>)', source, flags=re.S)
for index in range(1, len(chunks), 2):
    title = plain(chunks[index])
    if any(re.search(pattern, title, re.I) for pattern in sys.argv[2:]):
        print('\nBLOCK:', title, '\n', plain(chunks[index+1]))
