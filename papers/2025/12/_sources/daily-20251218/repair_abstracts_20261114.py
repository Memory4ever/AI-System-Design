"""Retrieve only named exact-v1 event pages; never score or adopt from metadata."""
from pathlib import Path
from urllib.request import Request, urlopen
from datetime import datetime, timezone
import json
import sys

root = Path(__file__).parent
for identity in sys.argv[1:]:
    path = root / ("REPAIR_AB_" + identity + "v1_20261114.html")
    if path.exists() or list(root.glob("RAW_AB_" + identity + "v1_20261015.html")):
        print(identity, "existing exact-v1 original", flush=True)
        continue
    url = "https://arxiv.org/abs/" + identity + "v1"
    result = {"url": url, "checked": datetime.now(timezone.utc).isoformat()}
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=35) as response:
            raw = response.read()
            result.update(status=response.status, bytes=len(raw))
        path.write_bytes(raw)
    except Exception as exc:
        result["error"] = str(exc)
    Path(str(path) + ".request.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)
