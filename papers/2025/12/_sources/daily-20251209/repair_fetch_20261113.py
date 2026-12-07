"""Save named primary evidence; rendering text is not a review assertion."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import time
from urllib.request import Request, urlopen
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("ids", nargs="+")
parser.add_argument("--kind", choices=("html", "abs"), default="html")
args = parser.parse_args()
for identity in args.ids:
    url = f"https://arxiv.org/{args.kind}/{identity}v1"
    target = HERE / f"repair-{args.kind}-{identity}v1-20261113.html"
    try:
        if not target.exists():
            with urlopen(Request(url, headers={"User-Agent": "AI-System-Design bounded primary research"}), timeout=45) as response:
                raw = response.read()
                status = response.status
            target.write_bytes(raw)
            (target.with_suffix(".request.json")).write_text(json.dumps({"url": url, "status": status, "fetched_at": datetime.now().astimezone().isoformat()}, indent=2) + "\n")
            time.sleep(1)
        soup = BeautifulSoup(target.read_bytes(), "html.parser")
        if args.kind == "abs":
            title = soup.select_one("h1.title")
            abstract = soup.select_one("blockquote.abstract")
            history = soup.select_one("div.submission-history")
            meta = soup.select_one(".metatable")
            print("IDENTITY", identity, flush=True)
            for tag in (title, abstract, meta, history):
                if tag:
                    print(tag.get_text(" ", strip=True), flush=True)
            print("LINKS", [(a.get_text(" ", strip=True), a.get("href")) for a in soup.select("blockquote.abstract a, table.metatable a")], flush=True)
            continue
        for tag in soup(["script", "style", "nav", "header", "footer"]):
            tag.decompose()
        article = soup.find("article") or soup
        lines = []
        for tag in article.select(".ltx_para, .ltx_title, .ltx_caption, .ltx_table, .ltx_equation, .ltx_theorem"):
            if tag.find_parent(class_="ltx_table") or tag.find_parent(class_="ltx_equation"):
                continue
            text = " ".join(tag.stripped_strings)
            if text:
                lines.append(f"[{tag.get('id') or (tag.parent.get('id') if tag.parent else '')}] {text}")
        target.with_suffix(".txt").write_text("\n".join(lines) + "\n")
        print("SAVED", identity, target.name, len(lines), "text blocks", flush=True)
        print("\n".join(" ".join(tag.stripped_strings) for tag in article.select("h2,h3,h4")))
    except Exception as error:
        print("FETCH_ERROR", identity, repr(error), flush=True)
