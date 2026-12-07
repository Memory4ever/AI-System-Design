"""Extract a saved exact-version PDF; no visual-review claim."""
from pathlib import Path
import sys
from pypdf import PdfReader

source = Path(sys.argv[1])
reader = PdfReader(source)
target = source.with_suffix('.txt')
if target.exists():
    raise SystemExit('Refusing to overwrite an existing extraction')
target.write_text('\n\n'.join('PAGE ' + str(index + 1) + '\n' + page.extract_text()
                            for index, page in enumerate(reader.pages)))
print(target, len(reader.pages), 'pages; text only')
