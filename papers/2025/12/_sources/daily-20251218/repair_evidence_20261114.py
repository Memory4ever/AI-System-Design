"""Preserve named versioned primary pages and readable text, without retry loops."""
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
import json
import sys

ROOT = Path(__file__).parent


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in ("p", "h1", "h2", "h3", "h4", "tr", "li", "figcaption"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


pdf_mode = "--pdf" in sys.argv
for identity in [arg for arg in sys.argv[1:] if arg != "--pdf"]:
    url = "https://arxiv.org/" + ("pdf/" if pdf_mode else "html/") + identity + "v1"
    base = ROOT / ("REPAIR_BODY_" + identity + "v1_20261114")
    started = datetime.now(timezone.utc).isoformat()
    if Path(str(base) + (".pdf" if pdf_mode else ".html")).exists():
        print(identity, "preserved cached original", flush=True)
        continue
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as response:
            raw = response.read()
            status = response.status
        Path(str(base) + (".pdf" if pdf_mode else ".html")).write_bytes(raw)
        if pdf_mode:
            from pypdf import PdfReader
            from io import BytesIO
            reader = PdfReader(BytesIO(raw))
            readable = "\n".join("\nPAGE " + str(n + 1) + "\n" + page.extract_text() for n, page in enumerate(reader.pages))
            readable = readable.encode("utf-16", errors="surrogatepass").decode("utf-16", errors="replace")
        else:
            parser = Text()
            parser.feed(raw.decode("utf-8", errors="replace"))
            readable = "\n".join(" ".join(line.split()) for line in "".join(parser.parts).splitlines() if line.strip())
        Path(str(base) + (".pdf.txt" if pdf_mode else ".txt")).write_text(readable + "\n")
        result = {"url": url, "started": started, "status": status, "bytes": len(raw), "lines": len(readable.splitlines())}
    except Exception as exc:
        result = {"url": url, "started": started, "error": str(exc)}
    Path(str(base) + (".pdf.request.json" if pdf_mode else ".request.json")).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)
