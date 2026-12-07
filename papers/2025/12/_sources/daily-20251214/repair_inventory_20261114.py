"""Render saved metadata for inspectable date and title-only evidence."""
from collections import Counter
from datetime import datetime
from html.parser import HTMLParser
import json
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
BJT = ZoneInfo("Asia/Shanghai")


class Titles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = None
        self.items = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and "row-card__heading" in attrs.get("class", "").split():
            self.active = [attrs.get("href"), []]

    def handle_data(self, data):
        if self.active is not None:
            self.active[1].append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.active is not None:
            self.items.append((self.active[0], " ".join(" ".join(self.active[1]).split())))
            self.active = None


def day(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(BJT).date().isoformat()


rows = json.loads((HERE / "repair-date-envelopes-20261114.json").read_text())
lines = ["# 2025-12-14 固定100身份日期原件", "", "全部原件的 DOI/id、arxiv.content、findable、唯一 Submitted/v1 和 registered 已核；历史规则原件及语义见 canonical §2–3 / sole R2–3。以下上下界保留 UTC 原精度；不是把任一字段改名为实际发布时间。仅单日整界授对应 arXiv 公告日；跨日不截取，全球早稿另分责。", "", "| 身份 / 原件 | Submitted/v1 | 最早公告下界 UTC | registered 上界 UTC | 本轮公告事件分流 |", "| --- | --- | --- | --- | --- |"]
for row in rows:
    identity = row["id"]
    e = row["envelope"]
    if e["status"] == "bounded":
        verdict = e["bounded_bjt_date"] + " BJT，窗外"
    elif day(e["earliest_announcement_utc"]) > "2025-12-13":
        verdict = "跨日但整界窗后；不授单日"
    else:
        verdict = "跨目标日，必要日期保留"
    lines.append(f"| [{identity}](repair-doi-{identity}-20261114.raw) | {e['source_fields']['submitted_v1']} | {e['earliest_announcement_utc']} | {e['registered_upper_utc']} | {verdict} |")
(HERE / "REPAIR_DATES_20261114.md").write_text("\n".join(lines) + "\n")
titles = []
for page in range(1, 4):
    raw = HERE / f"repair-googlepubs-language-model-p{page}-20261114.raw"
    parser = Titles()
    parser.feed(raw.read_text())
    print("googlepubs", page, len(parser.items), parser.items[0] if parser.items else None, parser.items[-1] if parser.items else None)
    titles.extend({"page": page, "url": url, "title": title} for url, title in parser.items)
(HERE / "repair-googlepubs-language-model-titles-20261114.json").write_text(json.dumps(titles, ensure_ascii=False, indent=2) + "\n")
print("date verdicts", Counter(row["envelope"]["bounded_bjt_date"] for row in rows))
