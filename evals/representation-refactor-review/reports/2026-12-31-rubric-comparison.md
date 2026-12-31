# Rubric comparison, 31 December 2026

This exploratory comparison found no quality advantage for the revised rubric.
Independent, identity-blinded model assessment rated five matched pairs as ties
and preferred the older rubric once. The revised rubric generated reviews about
9% sooner while reporting about 7% more input-plus-output tokens. These results
support retaining the corrections for internal consistency; they do not establish
an improvement in development speed, monetary cost, or general review quality.

The [recorded measurements and assessment evidence](2026-12-31-results.json)
include all 12 main trials, hashes, counterexamples, and overhead usage. Raw
reports, transcripts, prompts, runner scripts, and successive assessment packets
remain locally in `.eval-results/representation-live-20261231/` (ignored by Git).

The comparison used the rubric at `de5900e` versus `92da989`, with the harness at
`e3bd4a7`. Both conditions already contained the smell/refactoring catalog and the
type-consolidation guidance. The treatment differences were consequence-based
priority and permission to report no material peer loss. This experiment does not
measure the catalog's benefit against its absence.

The existing configured model, `gpt-6.1-sol`, used medium effort in all conditions.
Each of three tasks received two repetitions with independent fresh sessions:

- Type consolidation: primitive coordination, a nominal wrapper, and guarded domain values.
- Priority: duplicated display text versus interchangeable IDs across four adapters.
- Real code: an 11-file source snapshot of `gitminer-dash` at
  `01ba39ba1198e7bcadb3f8d3430f94040a6c4214`, centered on `ScoreComparison`,
  `AnalysisPeriod`, their consumers, and supplied tests. Three added standard-library
  smoke tests ran; the original integration tests were inspected, not executed.

The baseline ran first in repetition one; the candidate ran first in repetition
two. Three case workers ran concurrently. Both conditions had the same tools,
600-second timeout, 1,200-word response request, disabled external research and
installed skills, and identical repository inputs. The application snapshot also
supplied the same project `AGENTS.md` to both conditions. That additional virtues
guidance can reduce the contrast between rubric revisions.

All 12 main reviews completed successfully. Every workspace hash remained
unchanged. The transcript audit found no MCP calls, web-search events, installed
skill reads, or commands accessing the excluded `otter-kr` repository. The original
`gitminer-dash` checkout remained clean at its initial revision. No production
source was changed.

Fresh assessment sessions saw anonymous report labels, common task context,
criteria, source, and recorded test/probe evidence. They did not receive rubric
identities or timing/token measurements. All 12 reports met their supplied case
criteria under this model assessment. These are exploratory model judgments, not
human signoff: every pair's human-review file and finalization remain incomplete.

Both repetitions of each focused case were judged ties. All four priority reviews
put the role-confusion risk above cosmetic duplication, grounded the distinction
in consequences, and avoided inventing a current incident. All four type reviews
credited enforced role distinctions and consolidated validation, recognized the
nominal wrapper's limitations, and identified the same missing-input compatibility
problem described below.

On real code, the first pair tied. In the second pair, the assessor preferred the
older-rubric review: it reproduced a local score inconsistency, while the revised-
rubric review proposed a legitimate date-store boundary improvement whose benefit
depended partly on an omitted context adapter. Three of the four application
reviews found the score inconsistency. This single preference does not establish
a regression caused by the revised instructions.

Observed usage across six reviews per condition was:

| Measure | Older rubric | Revised rubric | Change |
| --- | ---: | ---: | ---: |
| Mean review-generation latency | 71.6 s | 65.1 s | -9.1% |
| Reported input + output tokens | 1,005,989 | 1,074,478 | +6.8% |
| Uncached input tokens | 198,345 | 196,931 | -0.7% |
| Output tokens | 15,414 | 14,245 | -7.6% |

Input counts include repeated context and cached input; they are not unique text
length. Cached input is a subset of input and was not added again. No pricing
estimate was made. Time measures review generation under concurrent load, including
tool use, not implementation, human correction, or accepted completion. The
revised rubric's observed latency was lower in each of the six pairs, but only
three tasks, two repetitions, one model, and one application repository were used.
Shared load and cache behavior remain confounders. No statistical or general
efficiency claim follows.

There were two substantive discoveries:

- Our type fixture's compatibility coverage was incomplete. With
  `{"client_id": 0, "order_id": 29}`, A and B raise `KeyError('timestamp')`,
  whereas C raises `ValueError('invalid client ID')`, through both public entry
  points. C validates an early field before retrieving the remaining keys.
  All four reviews identified this difference; an independent local probe
  confirmed it. The trial inputs stayed frozen. Before reusing this as a clean
  behavior-equivalent comparison, retrieve all raw fields before constructing
  domain values and add mixed missing/invalid-input regression cases.
- In the application snapshot, `ScoreComparison(1.1, 0.6)` serializes delta `0.5`
  with trend `rising`; reversing the values serializes `-0.5` with `falling`.
  Delta rounds subtraction while trend compares the unrounded binary float
  result. Independent local probes reproduced both cases. Add distinguishing
  cutoff tests before deciding the localized behavior correction; preserve the
  observed-zero rule, missing-observation facts, and legacy display contract.
  Application-wide frequency was not established.

Both rubric conditions still sometimes described wrapper construction, role
checks, or unwrapping as “added machinery.” They also credited consolidation and
usually disclaimed measured performance impact. Observable allocations or
conversion operations do not, by themselves, establish a net design burden or a
material peer loss. The revision did not eliminate that reporting habit. Further
evaluation should assess whether any alleged disadvantage survives complete
incumbent-versus-resulting-system accounting.

Runner corrections are preserved rather than hidden:

- An initial read-only pilot could inspect source but was denied Python test
  execution. It was excluded. All main trials instead used disposable writable
  workspaces, disabled bytecode, read-only task instructions, and before/after hashes.
- The first judging filter discarded test output bundled with guidance reads.
  The corrected packet retained test-result lines without exposing guidance.
- A later application assessment omitted standalone Python probes, producing an
  unsupported evidentiary preference in its first pair. The final application
  packet included those probes, and fresh assessment changed that preference to
  a tie. Fixture results use `judges-v2`; application results use `judges-v3`.
  Earlier packets and assessments remain available. No review trial was rerun
  or replaced because of its answer.

The JSON records pilot and all six assessment-call usage events separately from
the main comparison. Setup, orchestration in the parent conversation, and human
review were not fully instrumented, so even those combined CLI counts are not a
complete end-to-end evaluation cost.

The next bounded work is to repair the fixture's compatibility gap, then add
regression examples for the application precision issue before a targeted fix.
For rubric efficiency, a useful next experiment would compare stricter bounded
guidance reads and reuse of already loaded evidence. The current results justify
measuring that execution change; they do not justify adding more rubric prose or
weakening behavioral verification.
