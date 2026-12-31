import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).parents[1] / "evals/representation-refactor-review/evaluate.py"
SPEC = importlib.util.spec_from_file_location("representation_review_evaluation", MODULE_PATH)
evaluation = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(evaluation)


class RepresentationEvaluationTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.run_dir = Path(self.temporary.name) / "run"
        evaluation.prepare(self.run_dir, None, evaluation.SKILL)

    def complete_review(self):
        review = evaluation.read_json(self.run_dir / "review.json")
        review["reviewer"] = "Harness test fixture; not a behavioral evaluation"
        for arm in evaluation.ARMS:
            (self.run_dir / arm / "report.md").write_text("Synthetic harness-test report.\n")
            for judgment in review["arms"][arm].values():
                judgment.update(verdict="pass", evidence="Synthetic evidence for harness testing.")
        evaluation.write_json(self.run_dir / "review.json", review)
        return review

    def test_prepared_pairs_have_identical_code_and_private_review_criteria(self):
        baseline = self.run_dir / "baseline/workspace"
        candidate = self.run_dir / "candidate/workspace"
        for source in (evaluation.CASE / "repo").iterdir():
            self.assertEqual((baseline / source.name).read_bytes(), (candidate / source.name).read_bytes())
        self.assertFalse((baseline / ".review-skill").exists())
        self.assertTrue((candidate / ".review-skill/references/virtues.md").is_file())
        for workspace in (baseline, candidate):
            self.assertFalse((workspace / "criteria.json").exists())
        provenance = evaluation.read_json(self.run_dir / "provenance.json")
        self.assertEqual(provenance["case_hash"], evaluation.tree_hash(evaluation.CASE))
        self.assertEqual(provenance["arms"]["candidate"]["skill_hash"], evaluation.tree_hash(evaluation.SKILL))

    def test_baseline_can_receive_a_supplied_previous_skill(self):
        previous = Path(self.temporary.name) / "previous-skill"
        previous.mkdir()
        (previous / "SKILL.md").write_text("Previous rubric snapshot.\n")
        output = Path(self.temporary.name) / "comparison"
        evaluation.prepare(output, previous, evaluation.SKILL)
        self.assertEqual((output / "baseline/workspace/.review-skill/SKILL.md").read_text(),
                         "Previous rubric snapshot.\n")
        provenance = evaluation.read_json(output / "provenance.json")
        self.assertNotEqual(provenance["arms"]["baseline"]["skill_hash"],
                            provenance["arms"]["candidate"]["skill_hash"])

    def test_fixture_success_does_not_count_as_agent_evaluation_success(self):
        result = evaluation.assess(self.run_dir)
        self.assertEqual(result["status"], "incomplete")
        self.assertIn("candidate: report.md is required", result["incomplete"])

    def test_baseline_failure_is_comparative_and_candidate_failure_blocks_pass(self):
        review = self.complete_review()
        key = next(iter(review["arms"]["baseline"]))
        review["arms"]["baseline"][key]["verdict"] = "fail"
        evaluation.write_json(self.run_dir / "review.json", review)
        result = evaluation.assess(self.run_dir)
        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["failures"]["baseline"], [key])
        review["arms"]["candidate"][key]["verdict"] = "fail"
        evaluation.write_json(self.run_dir / "review.json", review)
        self.assertEqual(evaluation.assess(self.run_dir)["status"], "fail")

    def test_pass_verdict_without_evidence_is_incomplete(self):
        review = self.complete_review()
        key = next(iter(review["arms"]["candidate"]))
        review["arms"]["candidate"][key]["evidence"] = "  "
        evaluation.write_json(self.run_dir / "review.json", review)
        self.assertEqual(evaluation.assess(self.run_dir)["status"], "incomplete")

    def test_workspace_changes_invalidate_an_otherwise_passing_review(self):
        self.complete_review()
        (self.run_dir / "candidate/workspace/design_c.py").write_text("# altered\n")
        result = evaluation.assess(self.run_dir)
        self.assertEqual(result["status"], "invalid")
        self.assertIn("candidate: read-only workspace changed", result["harness_failures"])

    def test_altered_criteria_or_prompt_invalidates_review(self):
        self.complete_review()
        criteria = evaluation.read_json(self.run_dir / "criteria.json")
        criteria["consolidation"] = "Weakened expectation"
        evaluation.write_json(self.run_dir / "criteria.json", criteria)
        with (self.run_dir / "candidate/prompt.md").open("a") as prompt:
            prompt.write("Additional coaching")
        failures = evaluation.assess(self.run_dir)["harness_failures"]
        self.assertIn("assessment criteria changed", failures)
        self.assertIn("candidate: prompt changed", failures)

    def test_behavior_assertions_detect_loss_of_role_enforcement(self):
        fixture = Path(self.temporary.name) / "mutated"
        shutil.copytree(evaluation.CASE / "repo", fixture)
        path = fixture / "design_c.py"
        source = path.read_text()
        start = source.index("    def __post_init__(self):", source.index("class Request:"))
        end = source.index("    @classmethod", start)
        path.write_text(source[:start] + "    def __post_init__(self):\n        pass\n\n" + source[end:])
        result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover"],
                                cwd=fixture, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("TypeError not raised", result.stderr)

    def test_selected_case_has_its_own_code_criteria_and_provenance(self):
        case = evaluation.CASES / "priority-consequences"
        output = Path(self.temporary.name) / "priority"
        evaluation.prepare(output, None, evaluation.SKILL, case)
        provenance = evaluation.read_json(output / "provenance.json")
        self.assertEqual(provenance["case"], case.name)
        self.assertEqual(provenance["case_hash"], evaluation.tree_hash(case))
        criteria = evaluation.read_json(output / "criteria.json")
        self.assertIn("priority_order", criteria)
        self.assertNotIn("consolidation", criteria)
        for arm in evaluation.ARMS:
            self.assertTrue((output / arm / "workspace/channels.py").is_file())
            self.assertFalse((output / arm / "workspace/design_c.py").exists())
            self.assertIn("rename the display heading", (output / arm / "prompt.md").read_text())
        result = evaluation.assess(output)
        self.assertEqual(result["status"], "incomplete")
        self.assertIn("candidate/priority_order: verdict and concrete evidence are required",
                      result["incomplete"])

    def test_cli_prepares_the_selected_case(self):
        output = Path(self.temporary.name) / "cli-priority"
        result = subprocess.run(
            [sys.executable, "-B", str(MODULE_PATH), "prepare", str(output),
             "--case", "priority-consequences"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(evaluation.read_json(output / "provenance.json")["case"],
                         "priority-consequences")

    def test_priority_fixture_detects_a_new_role_swap_in_a_current_caller(self):
        fixture = Path(self.temporary.name) / "swapped-caller"
        shutil.copytree(evaluation.CASES / "priority-consequences/repo", fixture)
        path = fixture / "channels.py"
        source = path.read_text()
        path.write_text(source.replace('check_status(payload["client_id"], payload["order_id"])',
                                       'check_status(payload["order_id"], payload["client_id"])', 1))
        result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover"],
                                cwd=fixture, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("test_current_callers_forward_the_intended_roles", result.stderr)
        self.assertIn("AssertionError", result.stderr)


if __name__ == "__main__":
    unittest.main()
