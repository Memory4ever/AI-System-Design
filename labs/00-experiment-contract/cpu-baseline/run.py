"""Lab 00 correctness baseline. No dependencies, deadline, or fault injection."""
import argparse
import hashlib
import json
import platform
import random
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def integer_sum(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--revision", default="not-recorded")
    args = parser.parse_args()
    fixture = (HERE / "fixture.json").read_bytes()
    rows = json.loads(fixture)
    ids = [row["id"] for row in rows]
    if not ids or len(ids) != len(set(ids)):
        parser.error("expected a nonempty fixture with unique request IDs")
    results = []
    for case in rows:
        for variant in ("fixed", "shuffled"):
            values = case["input"].copy()
            if variant == "shuffled":
                random.Random(f"{args.seed}:{case['id']}").shuffle(values)
            start = time.perf_counter_ns()
            observed = integer_sum(values)
            elapsed = time.perf_counter_ns() - start
            results.append({
                "id": case["id"], "variant": variant, "input": values,
                "expected": case["expected"], "actual": observed,
                "status": "correct" if observed == case["expected"] else "wrong",
                "elapsed_ns": elapsed,
            })
    counts = {}
    for variant in ("fixed", "shuffled"):
        counts[variant] = {
            "expected": len(ids),
            "correct": sum(row["variant"] == variant and row["status"] == "correct"
                           for row in results),
        }
    print(json.dumps({
        "run_id": str(uuid.uuid4()),
        "time_utc": datetime.now(timezone.utc).isoformat(),
        "base_git_revision": args.revision,
        "runner_sha256": sha256(Path(__file__).read_bytes()),
        "fixture_sha256": sha256(fixture),
        "runtime": {"python": platform.python_version(),
                    "system": platform.system(), "release": platform.release(),
                    "arch": platform.machine()},
        "seed": args.seed, "warmup": "none", "deadline_ms": None,
        "parameters": vars(args), "summary": counts, "results": results,
    }, indent=2))
    return 0 if all(c["correct"] == c["expected"] for c in counts.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
