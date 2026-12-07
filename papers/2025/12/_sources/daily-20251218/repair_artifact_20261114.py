"""Archive an explicitly named primary artifact; no recursive discovery or retries."""
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
import json
import sys

name, url = sys.argv[1:]
root = Path(__file__).parent
target = root / ("REPAIR_ARTIFACT_" + name)
if target.exists():
    print("preserved", target.name)
    raise SystemExit
record = {"url": url, "checked": datetime.now(timezone.utc).isoformat()}
try:
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as response:
        raw = response.read()
        record.update(status=response.status, bytes=len(raw))
    target.write_bytes(raw)
except Exception as error:
    record["error"] = str(error)
(root / (target.name + ".request.json")).write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps(record))
