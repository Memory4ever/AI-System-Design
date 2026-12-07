"""Read-only bounded source retrieval; writes are applied by the author via apply_patch."""
import concurrent.futures
import datetime
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

class SourceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.links = []
        self.skip = 0
        self.anchor = None
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip += 1
        if tag == "a":
            self.anchor = {"text": "", "href": dict(attrs).get("href")}
    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip = max(0, self.skip - 1)
        if tag == "a" and self.anchor:
            self.links.append(self.anchor)
            self.anchor = None
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())
            if self.anchor is not None:
                self.anchor["text"] += data.strip() + " "

def fetch(pair):
    name, url = pair
    result = {"name": name, "url": url, "checked_at": datetime.datetime.now().astimezone().isoformat()}
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (AI-System-Design research)"})
        with urllib.request.urlopen(request, timeout=35) as response:
            data = response.read().decode("utf-8", "replace")
            result.update(status=response.status, final_url=response.url, bytes=len(data.encode()))
        if "rss.xml" in url:
            feed = ET.fromstring(data)
            result["entries"] = [{k: node.findtext(k) for k in ("title", "link", "pubDate", "description")} for node in feed.findall(".//item")]
        elif "qwen.ai/api/v2/article/retrieval" in url:
            payload = json.loads(data)
            articles = []
            for article in payload.get("data", {}).get("articles", []):
                entry = {k: v for k, v in article.items() if k != "content"}
                content = article.get("content", "")
                entry["content_length"] = len(content)
                entry["body_dates"] = re.findall(r'(?:datePublished|article:published_time)[^\n]{0,100}', content)[:4]
                dates = json.dumps(entry, ensure_ascii=False)
                if "2026-07-15" in dates or "July 15, 2026" in dates:
                    entry["content"] = content
                articles.append(entry)
            result["extraction"] = "Article metadata retained; body retained only for July 15 date signals; full response byte count above."
            result["body"] = json.dumps({"success": payload.get("success"), "articles": articles}, ensure_ascii=False)
        elif "json" in url or data.lstrip().startswith(("{", "[")):
            result["body"] = data
        else:
            if "mimo.xiaomi.com" in url:
                result["source_date_signals"] = re.findall(r'.{0,70}(?:datePublished|published_time|publishDate|date:|date\":).{0,140}', data)[:30]
            parser = SourceParser()
            parser.feed(data)
            result["body"] = " \n".join(parser.parts)
            result["links"] = parser.links
            if "arxiv.org/abs/" in url:
                body = result["body"]
                end = body.find("Full-text links:")
                result["body"] = body[:end] if end >= 0 else body[:24000]
                result["links"] = [item for item in parser.links if item.get("href") and any(mark in item["href"] for mark in ("/html/", "/pdf/", "github.com", "doi.org"))][:30]
                result["extraction"] = "Primary abstract page through full submission history; navigation/footer omitted."
    except Exception as error:
        result["error"] = str(error)
    return result

if __name__ == "__main__":
    jobs = json.loads(sys.argv[1])
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        print(json.dumps(list(pool.map(fetch, jobs)), ensure_ascii=False))
