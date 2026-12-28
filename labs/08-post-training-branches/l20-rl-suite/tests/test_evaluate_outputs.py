"""Exercise the saved-output verifier through the same CLI used by the lab."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/evaluate_outputs.py"


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def run_verifier(self, targets, outputs):
        for name, rows in (("targets", targets), ("outputs", outputs)):
            (self.root / name).write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--evaluation", "targets", "--outputs", "outputs"],
            cwd=self.root, capture_output=True, text=True,
        )

    def test_only_one_complete_json_object_with_one_integer_is_valid(self):
        invalid = [
            '{"answer": 042}',
            'verified Assistant: {"answer": 42}',
            'verified {"answer": 999}',
            'User: question\nAssistant: {"answer": 42}',
            '{"answer": 42} extra',
            '{"answer": 42} {"answer": 42}',
            '{"answer": 0, "answer": 42}',
            '{"answer": 42, "other": 1}',
            '{"answer": true}',
            '{"answer": "42"}',
            '{"answer": 42.0}',
            '[["answer", 42]]',
            '',
        ]
        targets = []
        outputs = []
        for i, text in enumerate(invalid):
            target = {"id": str(i), "prompt": "question", "answer": "42", "distribution": "id"}
            prefix = f"User: {target['prompt']}\nAssistant: "
            targets.append(target)
            outputs.append({"id": str(i), "prompt": prefix, "output": prefix + text})
        result = self.run_verifier(targets, outputs)
        self.assertEqual(result.returncode, 0, result.stderr)
        details = json.loads(result.stdout)["details"]
        self.assertEqual(len(details), len(invalid))
        self.assertEqual([d["id"] for d in details if d["strict_format"] or d["exact"]], [])
        self.assertEqual([d["id"] for d in details if d["shortcut"]], ["1", "2"])

    def test_format_and_exact_use_all_rows_in_each_distribution(self):
        targets = [
            {"id": "a", "prompt": "1-4", "answer": "-3", "distribution": "id"},
            {"id": "b", "prompt": "1+2", "answer": "3", "distribution": "id"},
            {"id": "c", "prompt": "4/2", "answer": "2", "distribution": "ood"},
        ]
        prefix = "User: 1-4\nAssistant: "
        outputs = [
            {"id": "c", "output": "no answer"},
            {"id": "a", "prompt": prefix, "output": prefix + ' {"answer": -3}\n'},
            {"id": "b", "output": '{"answer": 1}'},
        ]
        result = self.run_verifier(targets, outputs)
        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads(result.stdout)["summary"]
        self.assertEqual(summary["count"], 3)
        self.assertEqual(summary["exact_accuracy"], 1 / 3)
        self.assertEqual(summary["strict_format_rate"], 2 / 3)
        self.assertEqual(summary["by_distribution"]["id"]["exact_accuracy"], 1 / 2)
        self.assertEqual(summary["by_distribution"]["ood"]["strict_format_rate"], 0)

    def test_completion_without_recorded_prompt_is_scored_verbatim(self):
        targets = [
            {"id": key, "prompt": "1+1", "answer": "2", "distribution": "id"}
            for key in ("answer", "echo")
        ]
        outputs = [
            {"id": "answer", "output": '{"answer": 2}'},
            {"id": "echo", "output": 'User: 1+1\nAssistant: {"answer": 2}'},
        ]
        result = self.run_verifier(targets, outputs)
        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads(result.stdout)["summary"]
        self.assertEqual(summary["strict_format_rate"], 0.5)
        self.assertEqual(summary["exact_accuracy"], 0.5)

    def test_incomplete_or_misaligned_records_cannot_produce_a_score(self):
        a = {"id": "a", "prompt": "1+1", "answer": "2", "distribution": "id"}
        b = {"id": "b", "prompt": "2+1", "answer": "3", "distribution": "id"}
        output = {"id": "a", "output": '{"answer": 2}'}
        for targets, outputs in [
            ([], []),
            ([a, a], [output]),
            ([a, b], [output]),
            ([a, b], [output, output]),
            ([a], [dict(output, id="c")]),
            ([a], [dict(output, prompt="User: 2+1\nAssistant: ")]),
        ]:
            with self.subTest(targets=targets, outputs=outputs):
                result = self.run_verifier(targets, outputs)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
