"""Extract page-addressable text from a saved exact PDF using pypdf."""
from pathlib import Path
import sys
from pypdf import PdfReader

for filename in sys.argv[1:]:
    path = Path(filename)
    reader = PdfReader(path)
    text = '\n\n'.join('## PDF page %d\n%s' % (i, page.extract_text()) for i, page in enumerate(reader.pages, 1))
    path.with_suffix('.txt').write_text(text)
    print(path.with_suffix('.txt'), len(reader.pages))
