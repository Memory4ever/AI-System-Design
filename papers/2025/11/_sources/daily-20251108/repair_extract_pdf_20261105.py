import sys
from pathlib import Path
from pypdf import PdfReader

source = Path(sys.argv[1])
target = source.with_suffix(source.suffix + '.txt')
reader = PdfReader(source)
text = '\n\n'.join(f'[PDF page {i + 1}]\n{page.extract_text()}' for i, page in enumerate(reader.pages))
with target.open('x') as stream:
    stream.write(text)
print(f'{len(reader.pages)} pages, {len(text)} characters: {target.name}')
