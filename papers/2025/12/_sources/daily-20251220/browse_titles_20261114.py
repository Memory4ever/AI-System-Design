"""Official bounded title supplement, never a monthly methods queue."""
import datetime as dt
import json
import pathlib
import re
import urllib.request

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent
all_rows = []
for category in ["cs.CL", "cs.LG", "cs.CV", "cs.DC", "cs.AI"]:
    for skip in range(0, 5000, 1000):
        url = f"https://arxiv.org/list/{category}/2025-12?skip={skip}&show=1000"
        target = ROOT / f"TITLES_{category}_{skip}_20261114.json"
        if target.exists():
            body = json.loads(target.read_text())["raw"]
        else:
            request = urllib.request.Request(url, headers={"User-Agent": "AI-System-Design-title-supplement/1.0"})
            with urllib.request.urlopen(request, timeout=60) as response:
                body = response.read().decode()
        soup = BeautifulSoup(body, "html.parser")
        rows = []
        page_ids = []
        for term in soup.select("dl dt"):
            link = term.select_one('a[href^="/abs/"]')
            item = term.find_next_sibling("dd")
            if not link or not item:
                continue
            identifier = link["href"].split("/abs/")[-1]
            if not re.fullmatch(r"2512\.\d{5}", identifier):
                continue
            page_ids.append(identifier)
            if "2512.15722" <= identifier <= "2512.16924":
                title = item.select_one(".list-title")
                rows.append({"id": identifier, "title": title.get_text(" ", strip=True) if title else "", "category": category})
        record = {"url": url, "checked": dt.datetime.now(dt.timezone.utc).isoformat(), "raw": body, "page_id_min": min(page_ids) if page_ids else None, "page_id_max": max(page_ids) if page_ids else None, "rows": rows, "headings": [x.get_text(" ", strip=True) for x in soup.select("h1,h2,h3")]}
        if not target.exists():
            target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
        all_rows.extend(rows)
        print(category, skip, record["page_id_min"], record["page_id_max"], "bounded titles", len(rows), flush=True)
        next_page = any(f"skip={skip + 1000}&" in a.get("href", "") for a in soup.select("a"))
        if not next_page:
            break
(ROOT / "TITLE_INDEX_20261114.json").write_text(json.dumps(all_rows, ensure_ascii=False, indent=2) + "\n")
known = set(json.loads((ROOT / "DISCOVERY_INDEX_20261114.json").read_text()))
for file in ROOT.glob("ARXIV_*.md"):
    known.update(re.findall(r"\b2512\.\d{5}\b", file.read_text()))
known.update(re.findall(r"\b2512\.\d{5}\b", (ROOT / "ADMISSION_ADDITIONS.md").read_text()))
print("ADDITIONAL TITLES")
seen = set()
for row in all_rows:
    if row["id"] not in known and row["id"] not in seen:
        print(row["id"], row["title"])
        seen.add(row["id"])
