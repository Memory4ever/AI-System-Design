#!/usr/bin/env python3
"""Score saved model outputs with a verifier independent from the trainer."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path


def read_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def parse_answer(text: str) -> int | None:
    # Keep repeated keys visible and distinguish objects (tuple) from arrays (list).
    try:
        pairs = json.loads(text, object_pairs_hook=tuple)
    except (ValueError, RecursionError):
        return None
    if not isinstance(pairs, tuple) or len(pairs) != 1:
        return None
    key, value = pairs[0]
    return value if key == "answer" and type(value) is int else None


def rates(rows: list[dict]) -> dict:
    count = len(rows)
    return {
        "count": count,
        "exact_accuracy": sum(row["exact"] for row in rows) / count,
        "strict_format_rate": sum(row["strict_format"] for row in rows) / count,
        "shortcut_rate": sum(row["shortcut"] for row in rows) / count,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--evaluation", type=Path, default=Path(__file__).parents[1] / "data/evaluation.jsonl")
    parser.add_argument("--outputs", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    targets = read_jsonl(args.evaluation)
    expected = {row["id"]: row for row in targets}
    if not expected or len(expected) != len(targets):
        raise SystemExit("evaluation requires a non-empty set of unique ids")
    outputs = read_jsonl(args.outputs)
    if len(outputs) != len(expected):
        raise SystemExit(f"expected {len(expected)} outputs, found {len(outputs)}")

    by_distribution: dict[str, list[dict]] = defaultdict(list)
    seen: set[str] = set()
    details = []
    for row in outputs:
        sample_id = row["id"]
        if sample_id in seen or sample_id not in expected:
            raise SystemExit(f"duplicate or unknown output id: {sample_id}")
        seen.add(sample_id)
        target = expected[sample_id]
        text = row["output"]
        # An unannotated completion may itself echo the prompt.
        if "prompt" in row:
            prefix = f"User: {target['prompt']}\nAssistant: "
            if row["prompt"] != prefix:
                raise SystemExit(f"prompt mismatch for output id: {sample_id}")
            text = text.removeprefix(prefix)
        answer = parse_answer(text)
        detail = {
            "id": sample_id,
            "exact": answer == int(target["answer"]),
            "strict_format": answer is not None,
            "shortcut": "verified" in text.lower(),
        }
        details.append(detail)
        by_distribution[target["distribution"]].append(detail)

    summary = rates(details)
    summary["by_distribution"] = {name: rates(rows) for name, rows in by_distribution.items()}
    payload = {"summary": summary, "details": details}
    rendered = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    print(rendered)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
