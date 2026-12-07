"""Read an exact downloaded arXiv HTML section without crossing its boundary."""
import html
import re
import sys
from pathlib import Path

source = Path(sys.argv[1]).read_text()
for section_id in sys.argv[2:]:
    start = re.search(r'<section\b[^>]*\bid="' + re.escape(section_id) + r'"[^>]*>', source)
    if start is None:
        raise SystemExit(f"Missing section {section_id}")
    depth = 1
    stop = None
    for token in re.finditer(r'<section\b[^>]*>|</section\s*>', source[start.end():]):
        depth += -1 if token.group().startswith('</') else 1
        if depth == 0:
            stop = start.end() + token.end()
            break
    if stop is None:
        raise SystemExit(f"Unclosed section {section_id}")
    section = source[start.start():stop]
    math_values = []

    def protect_math(match):
        math_values.append(html.unescape(match[1]))
        return f"MATHPLACEHOLDER{len(math_values) - 1}END"

    section = re.sub(r'<math\b[^>]*alttext="([^"]*)"[^>]*>.*?</math>',
                     protect_math, section, flags=re.S)
    section = re.sub(r'</(?:p|h[1-6]|figcaption|table)>', '\n', section)
    section = html.unescape(re.sub(r'<[^>]+>', ' ', section))
    section = re.sub(r'MATHPLACEHOLDER(\d+)END',
                     lambda match: math_values[int(match[1])], section)
    print(f"\n[{section_id}]")
    for line in section.splitlines():
        line = ' '.join(line.split())
        if line:
            print(line)
