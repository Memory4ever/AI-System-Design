"""Measure actual subprocess behavior; all data and injected delays are synthetic."""
import hashlib
import json
import platform
import statistics
import subprocess
import sys
import time
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent.parent / "fixture.json"
DEADLINE_MS = 250
HARD_TIMEOUT_MS = 1200
TARGET = "r4"
WORKER = """
import json, sys, time
case = json.load(sys.stdin)
if case["mode"] == "exit":
    sys.exit(17)
time.sleep({"normal": 0, "late": .45, "timeout": 2.5}[case["mode"]])
print(json.dumps(sum(case["input"])))
"""


def request(case, mode):
    args = [sys.executable, "-I", "-c", WORKER]
    payload = json.dumps({"mode": mode, "input": case["input"]})
    row = dict(request_id=case["id"], mode=mode, expected=case["expected"],
               actual=None, response_ms=None, returncode=None)
    start = time.perf_counter()
    try:
        done = subprocess.run(args, input=payload, capture_output=True, text=True,
                              timeout=HARD_TIMEOUT_MS / 1000, check=False)
    except subprocess.TimeoutExpired:
        row.update(status="timeout", observed_elapsed_ms=(time.perf_counter()-start)*1000)
        return row
    elapsed = (time.perf_counter() - start) * 1000
    row.update(returncode=done.returncode, observed_elapsed_ms=elapsed)
    if done.returncode:
        row["status"] = "process_exit"
        return row
    try:
        value = json.loads(done.stdout)
    except ValueError:
        row["status"] = "invalid_response"
        return row
    row.update(actual=value, response_ms=elapsed)
    if type(value) is not int or value != case["expected"]:
        row["status"] = "wrong"
    else:
        row["status"] = "on_time_correct" if elapsed <= DEADLINE_MS else "late_correct"
    return row


def main():
    source = FIXTURE.read_bytes()
    cases = json.loads(source)
    ids = [row["id"] for row in cases]
    if len(ids) != len(set(ids)) or TARGET not in ids:
        raise ValueError("expected unique fixture IDs and predeclared target")
    arms = {}
    for mode in ("normal", "late", "timeout", "exit"):
        rows = [request(case, mode if case["id"] == TARGET else "normal") for case in cases]
        correct = [row["response_ms"] for row in rows
                   if row["status"] in ("on_time_correct", "late_correct")]
        arms[mode] = {"sent": len(ids), "correct": len(correct),
                      "on_time_correct": sum(r["status"] == "on_time_correct" for r in rows),
                      "mean_correct_response_ms": statistics.mean(correct) if correct else None,
                      "rows": rows}
    print(json.dumps({"runtime": platform.platform(), "python": platform.python_version(),
                      "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      "fixture_sha256": hashlib.sha256(source).hexdigest(), "expected_ids": ids,
                      "deadline_ms": DEADLINE_MS, "hard_timeout_ms": HARD_TIMEOUT_MS,
                      "fault_target": TARGET, "arms": arms}, indent=2))


if __name__ == "__main__":
    main()
