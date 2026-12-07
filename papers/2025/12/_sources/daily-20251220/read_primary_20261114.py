"""Save official HTML and expose only requested evidence sections."""
import argparse
import datetime as dt
import json
import pathlib
import urllib.request

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("identifier")
parser.add_argument("--sections", default="")
args = parser.parse_args()
identifier = args.identifier
target = ROOT / ("HTML_" + identifier + "_20261114.json")
if target.exists():
    record = json.loads(target.read_text())
else:
    url = "https://arxiv.org/html/" + identifier
    request = urllib.request.Request(url, headers={"User-Agent": "AI-System-Design-evidence/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        record = {"url": url, "checked": dt.datetime.now(dt.timezone.utc).isoformat(), "status": response.status, "raw": response.read().decode()}
    target.write_text(json.dumps(record, ensure_ascii=False) + "\n")
soup = BeautifulSoup(record["raw"], "html.parser")
for diagram in soup.select("svg"):
    diagram.replace_with(" [diagram; consult original] ")
for math in soup.select("math"):
    value = math.get("alttext") or math.get_text(" ", strip=True)
    if "\\pgf" in value or "\\lxSVG" in value:
        value = "[diagram; consult original]"
    math.replace_with(" " + value + " ")
if not args.sections:
    title = soup.select_one("h1.ltx_title")
    print("TITLE", title.get_text(" ", strip=True) if title else "not found")
    abstract = soup.select_one(".ltx_abstract")
    print("ABSTRACT", abstract.get_text(" ", strip=True) if abstract else "not found")
    for heading in soup.select("h2, h3, h4"):
        parent = heading.find_parent(["section", "figure"])
        print(parent.get("id", "") if parent else "", heading.get_text(" ", strip=True))
else:
    output = []
    for section in args.sections.split(","):
        element = soup.find(id=section)
        if not element:
            raise ValueError("Missing section " + section)
        text = element.get_text(" ", strip=True)
        output.append("## " + section + "\n" + text)
    text = "\n\n".join(output) + "\n"
    name = "READ_" + identifier + "_" + args.sections.replace(",", "-") + "_20261114.txt"
    (ROOT / name).write_text(text)
    print(text)
