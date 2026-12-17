"""Stop only this test's own child runner after two fsync'd result rows."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import select
import signal
import subprocess
import sys
import uuid

FIXTURE = Path(__file__).resolve().parent.parent / "fixture.json"
SCRIPT = Path(__file__).resolve()
STOP_AFTER = 2


def worker(path, run_id, pause):
    with path.open("x", encoding="utf-8") as log:
        for count, case in enumerate(json.loads(FIXTURE.read_bytes()), 1):
            row = {"run_id": run_id, "id": case["id"], "actual": sum(case["input"])}
            log.write(json.dumps(row) + "\n")
            log.flush()
            os.fsync(log.fileno())
            if pause and count == STOP_AFTER:
                print("PAUSED_AFTER_CHECKPOINT", flush=True)
                while True:
                    signal.pause()


def analyze(path, run_id, expected):
    observed = {}
    for line in path.read_text().splitlines():
        row = json.loads(line)
        key = row["id"]
        if row["run_id"] != run_id or key not in expected or key in observed:
            raise ValueError(f"invalid or duplicate result ID: {key}")
        observed[key] = row["actual"]
    return {
        "expected": len(expected),
        "correct": sum(observed[key] == expected[key] for key in observed),
        "no_result_ids": [key for key in expected if key not in observed],
        "observed_ids": list(observed),
    }


def exercise(out):
    fixture = FIXTURE.read_bytes()
    cases = json.loads(fixture)
    expected = {x["id"]: x["expected"] for x in cases}
    if len(expected) != len(cases) or len(expected) <= STOP_AFTER:
        raise ValueError("invalid fixture for this interruption point")
    out.mkdir()
    interrupted_id, rerun_id = str(uuid.uuid4()), str(uuid.uuid4())
    first, second = out / "interrupted.jsonl", out / "rerun.jsonl"
    command = [sys.executable, "-I", str(SCRIPT), "--worker"]
    with subprocess.Popen([*command, str(first), interrupted_id, "--pause"],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE) as child:
        try:
            ready, _, _ = select.select([child.stdout], [], [], 5)
            if not ready or child.stdout.readline().strip() != b"PAUSED_AFTER_CHECKPOINT":
                raise RuntimeError("runner did not reach the declared checkpoint")
            child.terminate()
            child.communicate(timeout=5)
        finally:
            if child.poll() is None:
                child.kill()
                child.communicate(timeout=5)
    if child.returncode != -signal.SIGTERM:
        raise RuntimeError(f"unexpected interruption status: {child.returncode}")
    before = first.read_bytes()
    partial = analyze(first, interrupted_id, expected)
    full = subprocess.run([*command, str(second), rerun_id], check=True, timeout=5)
    rerun = analyze(second, rerun_id, expected)
    if before != first.read_bytes():
        raise RuntimeError("rerun modified the original evidence")
    expected_ids = list(expected)
    assert partial == {"expected": 4, "correct": 2, "observed_ids": expected_ids[:2],
                       "no_result_ids": expected_ids[2:]}
    assert rerun == {"expected": 4, "correct": 4, "observed_ids": expected_ids,
                     "no_result_ids": []}
    summary = {"fixture_sha256": hashlib.sha256(fixture).hexdigest(),
               "stop_after_rows": STOP_AFTER,
               "interrupted": dict(partial, run_id=interrupted_id,
                                   returncode=child.returncode, status="interrupted",
                                   raw_sha256=hashlib.sha256(before).hexdigest()),
               "rerun": dict(rerun, run_id=rerun_id, returncode=full.returncode,
                             status="completed"),
               "first_evidence_unchanged": True}
    with (out / "summary.json").open("x") as f:
        json.dump(summary, f, indent=2)
        f.write("\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("path", type=Path)
    p.add_argument("run_id", nargs="?")
    p.add_argument("--worker", action="store_true")
    p.add_argument("--pause", action="store_true")
    args = p.parse_args()
    if args.worker:
        worker(args.path, args.run_id, args.pause)
    else:
        exercise(args.path)
