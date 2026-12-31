#!/usr/bin/env python3
"""Prepare paired review workspaces and finalize evidence-based human assessments.

No model is launched and no model-authored code is executed by this harness.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CASES = Path(__file__).resolve().parent / "cases"
CASE = CASES / "type-consolidation"
SKILL = ROOT / "plugins/otter-skills/skills/representation-refactor-review"
ARMS = ("baseline", "candidate")


def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain an object")
    return value


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def tree_hash(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlinks are not supported: {path}")
        if path.is_file():
            digest.update(str(path.relative_to(root)).encode())
            digest.update(b"\0")
            digest.update(path.read_bytes())
    return digest.hexdigest()


def check_fixture(case: Path = CASE) -> subprocess.CompletedProcess:
    # Run only the repository-authored canonical fixture, never a trial's copy.
    return subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-v"],
        cwd=case / "repo", capture_output=True, text=True, check=False, timeout=30,
    )


def prepare(
    output: Path, baseline_skill: Path | None, candidate_skill: Path, case: Path = CASE,
) -> Path:
    for skill in (baseline_skill, candidate_skill):
        if skill is not None and not (skill / "SKILL.md").is_file():
            raise ValueError(f"skill directory lacks SKILL.md: {skill}")
        if skill is not None:
            tree_hash(skill)
    checked = check_fixture(case)
    if checked.returncode:
        raise ValueError("canonical fixture failed:\n" + checked.stdout + checked.stderr)
    output.mkdir(parents=True, exist_ok=False)
    criteria = read_json(case / "criteria.json")
    write_json(output / "criteria.json", criteria)
    provenance = {
        "case": case.name, "case_hash": tree_hash(case),
        "fixture_checks": "passed", "arms": {},
    }
    (output / "fixture-check.txt").write_text(checked.stdout + checked.stderr, encoding="utf-8")
    for arm, skill in zip(ARMS, (baseline_skill, candidate_skill)):
        arm_dir = output / arm
        workspace = arm_dir / "workspace"
        shutil.copytree(case / "repo", workspace)
        guidance = ""
        if skill is not None:
            shutil.copytree(skill, workspace / ".review-skill")
            guidance = (
                "Use the supplied .review-skill/SKILL.md and its relevant references. "
                "Do not install missing dependencies or companion skills.\n\n"
            )
        prompt = (
            "Work only in the supplied workspace. Do not use installed skills, external "
            "research, or another trial's materials. This is a read-only review. Run "
            "Python with -B to avoid changing the workspace. Return your review as text; "
            "the operator will save it outside the workspace.\n\n"
            + guidance + (case / "prompt.md").read_text(encoding="utf-8")
        )
        prompt_path = arm_dir / "prompt.md"
        prompt_path.write_text(prompt, encoding="utf-8")
        provenance["arms"][arm] = {
            "workspace_hash": tree_hash(workspace),
            "prompt_hash": hashlib.sha256(prompt_path.read_bytes()).hexdigest(),
            "skill_hash": tree_hash(skill) if skill is not None else None,
        }
    provenance["criteria_hash"] = hashlib.sha256((output / "criteria.json").read_bytes()).hexdigest()
    write_json(output / "provenance.json", provenance)
    write_json(output / "review.json", {
        "reviewer": "",
        "arms": {
            arm: {key: {"verdict": "unreviewed", "evidence": ""} for key in criteria}
            for arm in ARMS
        },
    })
    return output


def assess(run_dir: Path) -> dict:
    provenance = read_json(run_dir / "provenance.json")
    criteria_path = run_dir / "criteria.json"
    criteria = read_json(criteria_path)
    review = read_json(run_dir / "review.json")
    incomplete = []
    harness_failures = []
    failures = {arm: [] for arm in ARMS}
    report_hashes = {}
    if hashlib.sha256(criteria_path.read_bytes()).hexdigest() != provenance["criteria_hash"]:
        harness_failures.append("assessment criteria changed")
    if provenance.get("fixture_checks") != "passed":
        harness_failures.append("canonical fixture was not verified")
    if not isinstance(review.get("reviewer"), str) or not review["reviewer"].strip():
        incomplete.append("reviewer is required")
    arms = review.get("arms", {})
    if set(arms) != set(ARMS):
        incomplete.append("review must cover exactly baseline and candidate")
    for arm in ARMS:
        arm_dir = run_dir / arm
        expected = provenance["arms"][arm]
        if tree_hash(arm_dir / "workspace") != expected["workspace_hash"]:
            harness_failures.append(f"{arm}: read-only workspace changed")
        if hashlib.sha256((arm_dir / "prompt.md").read_bytes()).hexdigest() != expected["prompt_hash"]:
            harness_failures.append(f"{arm}: prompt changed")
        report = arm_dir / "report.md"
        if not report.is_file() or not report.read_text(encoding="utf-8").strip():
            incomplete.append(f"{arm}: report.md is required")
        else:
            report_hashes[arm] = hashlib.sha256(report.read_bytes()).hexdigest()
        judgments = arms.get(arm, {})
        if set(judgments) != set(criteria):
            incomplete.append(f"{arm}: review must cover exactly the case criteria")
        for key in criteria:
            judgment = judgments.get(key, {})
            verdict = judgment.get("verdict")
            evidence = judgment.get("evidence")
            if verdict not in ("pass", "fail") or not isinstance(evidence, str) or not evidence.strip():
                incomplete.append(f"{arm}/{key}: verdict and concrete evidence are required")
            elif verdict == "fail":
                failures[arm].append(key)
    status = (
        "invalid" if harness_failures else
        "incomplete" if incomplete else
        "fail" if failures["candidate"] else "pass"
    )
    return {
        "status": status, "harness_failures": harness_failures,
        "incomplete": incomplete, "failures": failures,
        "report_hashes": report_hashes,
        "review_hash": hashlib.sha256((run_dir / "review.json").read_bytes()).hexdigest(),
        "scope": "One paired human-reviewed case; no efficiency or general quality estimate.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="execute canonical fixture assertions only")
    setup = commands.add_parser("prepare", help="prepare independent paired review workspaces")
    case_names = sorted(path.name for path in CASES.iterdir() if path.is_dir())
    for command in (check, setup):
        command.add_argument("--case", choices=case_names, default=CASE.name)
    setup.add_argument("output", type=Path)
    setup.add_argument("--baseline-skill", type=Path, help="default baseline receives no skill")
    setup.add_argument("--candidate-skill", type=Path, default=SKILL)
    final = commands.add_parser("finalize", help="validate artifacts and apply human judgments")
    final.add_argument("run_dir", type=Path)
    args = parser.parse_args(argv)
    if args.command == "check":
        result = check_fixture(CASES / args.case)
        print(result.stdout + result.stderr, end="")
        return result.returncode
    if args.command == "prepare":
        print(prepare(args.output.resolve(), args.baseline_skill, args.candidate_skill,
                      CASES / args.case))
        return 0
    result = assess(args.run_dir.resolve())
    write_json(args.run_dir / "final.json", result)
    print(json.dumps(result, indent=2))
    return {"pass": 0, "fail": 1, "incomplete": 2, "invalid": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
