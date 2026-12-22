import argparse
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


LEDGER = Path(__file__).resolve().parents[1] / "skillsets/agent-runtime/shared/typed-decisions/scripts/decision-ledger.py"


class JevReviewLedgerReportTest(unittest.TestCase):
    def run_ledger(self, env, *args):
        return subprocess.run([sys.executable, str(LEDGER), *args], env=env, capture_output=True, text=True)

    def test_hash_review_refs_remain_distinct_in_report(self):
        with tempfile.TemporaryDirectory() as directory:
            env = {**os.environ, "DECISION_LEDGER": str(Path(directory) / "decisions.jsonl")}
            common = ["record", "--source", "system-one", "--tier", "high", "--measurement", "synthetic", "--latency-ms", "1", "--batch", "1"]
            for ref in ("repo#1@a", "repo#2@b"):
                result = self.run_ledger(env, *common, "--point", "p", "--answer", "yes", "--agreement", "agreed", "--ref", f"jev-hermes:{ref}:c01")
                self.assertEqual(result.returncode, 0, result.stderr)
            report = self.run_ledger(env, "review-report", "--days", "30")
            self.assertIn("Jev Hermes reviews: 2", report.stdout)

    def test_resolve_review_ref_does_not_prefix_match_colon_suffix(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / "decisions.jsonl"
            env = {**os.environ, "DECISION_LEDGER": str(ledger)}
            common = ["record", "--source", "system-one", "--tier", "high", "--measurement", "synthetic", "--latency-ms", "1", "--batch", "1"]
            for ref, point in (("pr-17:c01 #f1_F1", "base-finding"), ("pr-17:x:c01 #f1_F1", "other-finding")):
                result = self.run_ledger(env, *common, "--point", point, "--answer", "yes", "--agreement", "agreed", "--ref", f"jev-hermes:{ref}")
                self.assertEqual(result.returncode, 0, result.stderr)
            result = self.run_ledger(env, "resolve-review", "--ref", "pr-17", "--outcome", "held", "--evidence", "synthetic")
            self.assertEqual(result.returncode, 0, result.stderr)
            events = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()]
            outcome_ids = [event["id"] for event in events if event["type"] == "outcome"]
            decision_ids = [event["id"] for event in events if event["type"] == "decision"]
            self.assertEqual(outcome_ids, decision_ids[:1])

    def test_refs_written_by_jev_report_and_resolve_per_review(self):
        spec = importlib.util.spec_from_file_location("jev", LEDGER.with_name("jev.py"))
        jev = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(jev)
        question = {"type": "noul", "question": "synthetic"}
        for qids in (("f1_F1",), ("f1_F1", "f1_F2")):
            with self.subTest(questions=len(qids)), tempfile.TemporaryDirectory() as directory:
                ledger = Path(directory) / "decisions.jsonl"
                with mock.patch.dict(os.environ, {"DECISION_LEDGER": str(ledger)}):
                    for review in ("repo#1@a", "repo#1@a-r1"):
                        args = argparse.Namespace(point="synthetic-point", ref=f"jev-hermes:{review}:c01",
                                                  peer_answer=[(qid, "yes") for qid in qids])
                        answers = {qid: {"answer": "yes", "p_yes": 0.9, "tier": "high"} for qid in qids}
                        jev.record(args, {qid: question for qid in qids}, "synthetic", answers, 1, None, None)
                        for written in answers.values():
                            self.assertNotIn("refused", written["ledger"])
                    report = self.run_ledger(None, "review-report", "--days", "30")
                    result = self.run_ledger(None, "resolve-review", "--ref", "repo#1@a",
                                             "--outcome", "held", "--evidence", "synthetic")
                self.assertIn("Jev Hermes reviews: 2", report.stdout)
                self.assertIn(f"resolved {len(qids)} Jev decision(s)", result.stdout, result.stderr)
                events = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()]
                resolved = {event["id"] for event in events if event["type"] == "outcome"}
                named = {event["id"] for event in events if event["type"] == "decision" and event["ref"].startswith("jev-hermes:repo#1@a:")}
                self.assertEqual(resolved, named)

    def test_review_report_and_outcome_resolution(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / "decisions.jsonl"
            env = {**os.environ, "DECISION_LEDGER": str(ledger)}
            common = ["record", "--source", "system-one", "--tier", "high", "--measurement", "synthetic peer comparison",
                      "--latency-ms", "100", "--tokens", "25", "--spend-usd", "0.001", "--batch", "2"]
            for suffix, answer, agreement in (("fF1_j1", "named-defect", "agreed"), ("fF2_j1", "delta", "disagreed")):
                recorded = self.run_ledger(env, *common, "--point", "hermes-finding-kind", "--answer", answer,
                                           "--agreement", agreement, "--ref", f"jev-hermes:pr-17@abc:c01 #{suffix}")
                self.assertEqual(recorded.returncode, 0, recorded.stderr)
            report = self.run_ledger(env, "review-report", "--days", "30")
            self.assertEqual(report.returncode, 0, report.stderr)
            self.assertIn("agreement rate: 1/2 (50.0%)", report.stdout)
            self.assertIn("tokens per review: 25 average", report.stdout)
            self.assertIn("USD per review: 0.001000 average", report.stdout)
            self.assertIn("latency p50/p95: 100/100 ms", report.stdout)
            resolved = self.run_ledger(env, "resolve-review", "--ref", "pr-17@abc", "--finding", "F1",
                                       "--outcome", "held", "--evidence", "synthetic finding accepted")
            self.assertEqual(resolved.returncode, 0, resolved.stderr)
            resolved = self.run_ledger(env, "resolve-review", "--ref", "pr-17@abc", "--finding", "F2",
                                       "--outcome", "overturned", "--evidence", "synthetic finding rejected")
            self.assertEqual(resolved.returncode, 0, resolved.stderr)
            events = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()]
            outcomes = [event for event in events if event["type"] == "outcome"]
            self.assertEqual(len(outcomes), 2)
            self.assertEqual([event["outcome"] for event in outcomes], ["held", "overturned"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
