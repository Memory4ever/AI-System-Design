"""Read this record's ZIP directory or a named small member without downloading it all."""
import datetime
import io
import json
from pathlib import Path
import re
import sys
import urllib.request
import zipfile

root = Path(__file__).resolve().parent
record = json.loads((root / "repair-23893-zenodo-api.raw").read_text())
entry = record["files"][0]


class RemoteZip(io.RawIOBase):
    def __init__(self):
        self.position = 0
        self.size = entry["size"]
        self.fetched = 0

    def tell(self):
        return self.position

    def seekable(self):
        return True

    def seek(self, offset, whence=0):
        self.position = offset + (self.position if whence == 1 else self.size if whence == 2 else 0)
        if not 0 <= self.position <= self.size:
            raise ValueError("Out of archive bounds")
        return self.position

    def read(self, size=-1):
        size = self.size - self.position if size < 0 else min(size, self.size - self.position)
        if not size:
            return b""
        if size > 12_000_000 or self.fetched + size > 14_000_000:
            raise ValueError("Bounded directory/member budget exceeded")
        start, end = self.position, self.position + size - 1
        name = f"repair-23893-zip-range-{start}-{end}"
        raw_path = root / (name + ".raw")
        if raw_path.exists():
            raw = raw_path.read_bytes()
        else:
            url = entry["links"]["self"]
            headers = {"User-Agent": "DailyResearch/1.0", "Range": f"bytes={start}-{end}"}
            meta = {"url": url, "headers": headers, "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=55) as response:
                    meta.update(status=response.status, content_range=response.headers.get("Content-Range"), final_url=response.url)
                    if response.status != 206:
                        raise ValueError("Server did not honor Range; no full archive read")
                    raw = response.read(size + 1)
                    if len(raw) != size:
                        raise ValueError("Unexpected range length")
                    raw_path.write_bytes(raw)
                    meta["bytes"] = len(raw)
            except Exception as exc:
                meta["error"] = str(exc)
                raise
            finally:
                (root / (name + ".request.json")).write_text(json.dumps(meta, indent=2))
        self.position += len(raw)
        self.fetched += len(raw)
        return raw


remote = RemoteZip()
with zipfile.ZipFile(remote) as archive:
    infos = archive.infolist()
    if len(sys.argv) == 1:
        interesting = [x for x in infos if re.search(r"readme|output_|[.]pdf$|[.]md$|[.]docx?$", x.filename, re.I)]
        print(json.dumps({"entries": len(infos), "matching": len(interesting), "files": [{"name": x.filename, "size": x.file_size, "compressed": x.compress_size} for x in interesting[:80]], "range_bytes": remote.fetched}, ensure_ascii=False, indent=2))
    else:
        item = archive.getinfo(sys.argv[1])
        if item.file_size > 500_000:
            raise ValueError("Named member too large for bounded text inspection")
        data = archive.read(item)
        print("MEMBER", item.filename, "BYTES", len(data))
        print(data.decode("utf-8", errors="replace"))
        print("RANGE_BYTES", remote.fetched)
