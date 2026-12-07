"""Read saved official arXiv navigation, abstract, or article HTML (no writes)."""
import html
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).parent


def plain(value):
    value = re.sub(r"<(script|style)\b.*?</\1>", "", value, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", value))


for name in sys.argv[1:]:
    name, _, section = name.partition("@")
    source = (BASE / name).read_text()
    print("\nFILE", name)
    if section:
        anchor = re.search(rf'<section\b[^>]*id="{re.escape(section)}"', source)
        if not anchor:
            print("MISSING SECTION", section)
            continue
        source = source[anchor.start():]
        next_section = re.search(r'<section\b[^>]*id="(?:S[0-9]+|bib|ltx_bibliography)"', source[1:])
        if next_section:
            source = source[:next_section.start()+1]
    if name.startswith("abs-"):
        for tag, cls in [("h1", "title"), ("blockquote", "abstract")]:
            match = re.search(rf"<{tag}[^>]*class=[\"'][^\"']*{cls}[^\"']*[\"'][^>]*>(.*?)</{tag}>", source, re.S)
            print(" ".join(plain(match[1]).split()) if match else "MISSING " + cls)
        for match in re.findall(r'<div class="submission-history">(.*?)</div>', source, re.S):
            print(" ".join(plain(match).split()))
    else:
        print(" ".join(plain(source).split()))
