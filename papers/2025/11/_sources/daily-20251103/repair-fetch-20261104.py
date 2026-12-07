"""Save bounded, named original HTTP responses for the Nov 2 supplement."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent


def fetch(name, url, body=None, headers=()):
    target = ROOT / ("repair-" + name + ".raw")
    receipt = {"url": url, "at": datetime.now(timezone.utc).isoformat(),
               "method": "POST" if body is not None else "GET", "body": body,
               "headers": list(headers), "file": target.name}
    command = ["curl", "-L", "--max-time", "45", "-sS", "-o", str(target),
               "-w", "%{http_code}", url]
    for header in headers:
        command.extend(["-H", header])
    if body is not None:
        command.extend(["-H", "Content-Type: application/json", "--data", json.dumps(body)])
    result = subprocess.run(command, capture_output=True, text=True)
    receipt.update(status=result.stdout, exit=result.returncode, error=result.stderr)
    if target.exists():
        raw = target.read_bytes()
        receipt.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    (ROOT / ("repair-" + name + ".request.json")).write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt), flush=True)


if __name__ == "__main__":
    fetch(sys.argv[1], sys.argv[2], json.loads(sys.argv[3]) if len(sys.argv) > 3 else None,
          sys.argv[4:])
