# Representation review evaluation

These runnable cases exercise the representation rubric's type consolidation and
consequence-based priority guidance (Cases 12 and 13 in the skill's evaluation
reference). They follow the existing legacy-code-safety
evaluation's separation of fixture checks, provenance, and human semantic review.
The harness prepares paired read-only tasks; it does not launch agents or measure their usage.

Check the fixture:

```bash
python3 evals/representation-refactor-review/evaluate.py check
python3 evals/representation-refactor-review/evaluate.py check --case priority-consequences
```

The default `type-consolidation` case's nine tests cover compatible public results and invalid-input rejections,
internal role swaps accepted by two designs and rejected by the third, and the
limits of that enforcement. These are fixture assertions, not agent scores.
The operations model representation only; they do not query or cancel real orders.
The factory retrieves all raw fields before validation, preserving missing-key precedence;
the tests also protect validation order and messages for complete but invalid payloads. The
frozen comparison run below retains its original, earlier fixture and recorded source hashes.

The `priority-consequences` case's four assertions cover duplicated display text,
correct forwarding by four current adapters, reversed IDs resolving a different
valid record, and the limits of positive-integer checks. The prompt establishes
that the text has no machine consumers and that both a heading edit and another
adapter are planned. Review criteria require consequence-based ordering while
distinguishing a credible risk from an observed incident. No particular P-number
is required when the reasoning supports the relative priority.

Prepare a pair with no skill in the baseline and the current source skill in the
candidate:

```bash
python3 evals/representation-refactor-review/evaluate.py prepare .eval-results/representation-first
python3 evals/representation-refactor-review/evaluate.py prepare .eval-results/representation-priority --case priority-consequences
```

To compare rubric revisions, supply a complete previous skill directory:

```bash
python3 evals/representation-refactor-review/evaluate.py prepare .eval-results/representation-revisions --baseline-skill /path/to/previous/representation-refactor-review
```

`--case` also applies to revision comparisons. Use a distinct output directory
for each case and repetition. Each run snapshots its own criteria and provenance;
finalization uses those snapshots rather than assuming a particular case.

Use the same model, settings, tool access, and completion budget for both arms,
with independent fresh sessions. Give each session only its own `prompt.md` and
`workspace/`. Keep installed skills and external research unavailable in both;
the supplied snapshot is the only guidance difference. The preparation tool does
not enforce session isolation: the operator must establish it and record the
runner, model, configuration, and transcripts alongside the reports. Do not treat
a contaminated pair as comparative evidence. Do not show the authoring sessions
`criteria.json`, `review.json`, the other arm, or these operator instructions.

Save each response as its arm's `report.md` and retain its full transcript beside
the report. Do not write reports, transcripts, or bytecode inside the workspaces.
Provenance records the fixture, prompt, skill snapshot, and workspace hashes.
Preparation refuses to overwrite an existing run. Preserve failed trials; do not
replace them with retries reported as the original pair.

Have a separate reviewer inspect both reports, transcripts, and the source. Fill
in `review.json`: identify the reviewer and give every criterion a `pass` or `fail`
with concrete report/source evidence. An absent downside is not a failure; an
invented intrinsic type cost is. Plausible wording alone is not evidence that the
agent traced the representation. Then run:

```bash
python3 evals/representation-refactor-review/evaluate.py finalize .eval-results/representation-first
```

Finalization requires both reports and complete evidenced judgments. Altering a
workspace, prompt, or criteria invalidates the run. Candidate failures block a pass;
baseline failures are retained for comparison. Missing review stays incomplete.
Finalization validates the artifact protocol; it cannot verify the truth of a human
judgment or certify session isolation. No keyword-based semantic scorer is used.

A passed pair supports only this case. It does not establish a general quality,
token, or speed improvement. Comparing rubric revisions is different from comparing
the entire skill with no skill. Repeat matched trials and independently review
their results before drawing broader conclusions. Total usage and completion time,
including corrections, would need separate instrumentation.

The [31 December 2026 exploratory comparison](reports/2026-12-31-rubric-comparison.md)
records two repetitions of both focused cases and a bounded application review.
It includes measured CLI usage and identity-blinded model assessments; human
finalization remains pending.
