"""Lab 00 synthetic result-stream replay. No real latency or timeout measurements."""
import hashlib
import json
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
DEADLINE = 70
SIMULATED_MS = {"r1": 40, "r2": 45, "r3": 50, "r4": 65}
TARGET = "r4"


def assess(expected, observed):
    by_id = {}
    for row in observed:
        key = row["id"]
        if key not in expected or key in by_id:
            raise ValueError(f"unexpected or duplicate result ID: {key}")
        by_id[key] = row
    audited = []
    for key, reference in expected.items():
        row = by_id.get(key)
        if row is None:
            status = "missing"
        elif row["event"] == "timeout":
            status = "timeout"
        elif row["event"] != "response":
            raise ValueError(f"unknown event for {key}")
        elif row["actual"] != reference:
            status = "wrong"
        else:
            status = "on_time_correct" if row["simulated_ms"] <= DEADLINE else "late_correct"
        audited.append({"id": key, "expected": reference, "status": status, "observed": row})
    counts = Counter(row["status"] for row in audited)
    successful = [row["simulated_ms"] for row in observed
                  if row["event"] == "response" and row["actual"] == expected[row["id"]]]
    return {"denominator": len(expected), "on_time_correct": counts["on_time_correct"],
            "status_counts": dict(counts),
            "mean_correct_response_simulated_ms": mean(successful) if successful else None,
            "observed_rows": observed, "audited_rows": audited}


def main():
    fixture = (ROOT / "fixture.json").read_bytes()
    cases = json.loads(fixture)
    expected = {r["id"]: r["expected"] for r in cases}
    if len(expected) != len(cases) or set(expected) != set(SIMULATED_MS):
        raise ValueError("fixture IDs do not match the predeclared replay")
    saved_run = json.loads((ROOT / "evidence-2026-12-09/run-01.json").read_bytes())
    digest = hashlib.sha256(fixture).hexdigest()
    if saved_run["fixture_sha256"] != digest:
        raise ValueError("CPU evidence does not match fixture revision")
    normal = [{"id": r["id"], "event": "response", "actual": r["actual"],
               "simulated_ms": SIMULATED_MS[r["id"]]}
              for r in saved_run["results"] if r["variant"] == "fixed"]
    others = [r for r in normal if r["id"] != TARGET]
    arms = {
        "normal": assess(expected, normal),
        "timeout": assess(expected, others + [{"id": TARGET, "event": "timeout",
                                               "actual": None, "simulated_ms": None}]),
        "missing": assess(expected, others),
    }
    print(json.dumps({"kind": "synthetic_result_replay", "deadline_ms": DEADLINE,
                      "fixture_sha256": digest, "source_cpu_run_id": saved_run["run_id"],
                      "predeclared_fault_target": TARGET, "arms": arms}, indent=2))


if __name__ == "__main__":
    main()
