# Otter-KR Provider Guide

Otter-KR is the preferred first repository-evidence provider when available and able to cover the
review scope. Use its observations to guide source inspection, refactoring choices, and behavioral
verification.

## First query: bounded review packet

Before this query, use only the user's scope, changed or named paths, project instructions/config,
and file names to select the packet scope. Do not run source searches, inventory dependencies or
callers, inspect test mappings, or query Git history first; those observations belong in the packet
and its evidence links.

Use one of these operations for the baseline:

| Review scope | Typed MCP tool | Use |
| --- | --- | --- |
| One selected file | `git_review_packet_file` | Names, dependencies, tests, history, and representation signals for one file |
| Several selected files | `git_review_packet_files` | The same evidence for a bounded set of files |
| Whole review scope | `git_review_packet` | Use only when the broader scope is intentional |
| Explicit historical revision | `git_review_packet_revision` | History-only context when current-tree Python evidence would mislead |

Every request needs an explicit repository root. Bounded history requests need an explicit positive
time boundary and limit. Preserve the packet's scope, revision, warnings, truncation, and source
locations in the review notes.

Pass an absolute repository root and repository-relative paths to the typed tool. For example,
`git_review_packet_file` takes:

```json
{
  "repository_root": "/absolute/path/to/repository",
  "path": "src/module.py",
  "since_unix_time": 1735689600,
  "limit": 20
}
```

If only the compatibility `research` tool is exposed, select the corresponding dotted operation
from its schema. For example, use `git.review_packet.file` with the file path in `term`. Use the
advertised schema for other operations. If a request is rejected, correct the reported shape once.

Consume the result in this order:

1. Record `scope`, revision, bounds, warnings, truncation, and locations.
2. Select cited paths, symbols, tests, and history entries that bear on the review question.
3. Read only those locations and the smallest context needed to establish meaning or behavior.
4. Ask one focused follow-up only for a material question raised by the packet.
5. Stop when each finding is source-grounded and corroborated, or report that the evidence is
   insufficient. A larger inventory is not a better review.

The packet can provide:

- names and symbols;
- Python import/dependency edges;
- candidate test mappings;
- history snapshots and hotspots;
- repeated groups and structural duplicate candidates;
- branch growth and ownership observations.

These are baseline observations. None proves semantic ownership, test execution, bad design, or a
required refactoring.

## Widen only on a signal

After reading the packet, request a narrower focused operation only when its evidence is relevant:

| Packet signal | Focused operation | Question |
| --- | --- | --- |
| repeated helpers or structures | `python.duplicates.compact` | Are these structurally repeated candidates? |
| repeated parameter/field groups | `python.groups` | Which ordered groups recur and where? |
| argument bundles, reconstruction, or return-shape changes | `python_function_profiles` | Which exact functions call, construct, unwrap, or return the representation? |
| state and behavior appear to have different owners | `python_class_profile` | Which direct methods access declared fields and other receiver attributes? |
| method or property consumers need investigation | `python_names` | Where do matching attribute reads, writes, and deletes occur? |
| traveling variables | `python.variable_cluster` | Which names, scopes, guards, and construction sites co-occur? |
| carrier construction or mutation | `python.object_lifecycle` | How is the carrier built, changed, aliased, or transitioned? |
| repeated guard predicates | `python.carrier_guards` | Which guard shapes and effects recur? |
| branching/type pressure | `python.complexity` or `python.discriminations` | Where are paths or type distinctions represented? |
| changeability concern | `git.hotspots`, `git.cochange.file`, or `git.branch_additions` | What does bounded history say about coordinated change? |

Do not run every operation by default. A focused query should answer a live question raised by the
baseline or source reading.

## Focused function, class, and boundary evidence

Use the typed profile tools with repository-relative paths and exact dotted qualified names.
`python_function_profiles` accepts 1–16 targets and parses each selected file once. Select only
the functions implicated by the packet; do not make a whole-repository profile the default.

- `call_sites` preserves callee expressions and supplied positional, starred, keyword, and
  unpacked arguments. Use it to locate primitive forwarding, construction, or reconstruction.
  It does not bind arguments to parameters or resolve receiver types and dispatch. Source order
  is not execution order, especially for nested calls.
- `return_sites` preserves explicit returned expressions, distinguishing a bare return from
  `return None`. Use it to inspect output shapes and facts retained or obscured at boundaries.
  It does not determine reachability, guard paths, runtime result types, or implicit fall-through.
- `python_class_profile` adds `receiver_attribute_accesses` alongside the declared-field view.
  This includes unannotated receiver attributes and direct reads, writes, and deletes. An access
  may name a field, property, or method; a read of a container does not establish whether its
  contents mutate. Aliases, deeper hops, and reflective access require source inspection. An
  empty view does not prove that the class has no state.
- `python_names` includes attribute occurrences, helping locate consumers used only through an
  object. Matching names do not establish definition identity. Use reference-aware tools such
  as Serena when identity or mechanical edits matter. Distinct neighborhood edge reasons may
  describe one neighbor; they are not independent semantic dependencies.

Keep profiles bounded: function streams retain at most 16 sites, calls at most 16 arguments,
and normalized expressions at most 256 characters. Class profiles retain 8 methods by default,
up to 16. Inspect each stream's independent counts and truncation flags, `methods_truncated`,
`match_status`, warnings, and source locations. Truncated expressions may be incomplete syntax.
When composing tool output, retain that metadata and expose only question-relevant streams;
additive evidence can enlarge context even when a query is bounded. Reuse an unchanged captured
result within the task; refresh affected evidence after material source edits.

Function-profile call and return streams also accompany source-identified design snapshots,
enabling inspection of captured working-tree or committed code. Preserve source identities and
compare equivalent complete scopes. Apply [Developed's consolidation accounting](virtues.md#developed) when interpreting
constructor calls. Connect a producer's return to its consumers by inspecting both sides;
the streams do not supply automatic producer-to-consumer dataflow or prove a smell/refactoring.
Use source and behavioral tests to establish evaluation order, guarantees, and compatibility.

## Structural evidence interpretation

Use these operations as a sequence of increasingly specific observations:

1. `python.duplicates.compact` identifies repeated helper structure with bounded shape facts and
   occurrence locations.
2. `python.groups` identifies repeated ordered parameter or field groups.
3. `python.variable_cluster` follows explicitly supplied names through scopes, guards, aliases,
   construction sites, tests, and bounded history.
4. `python.object_lifecycle` follows one carrier through construction, field operations,
   transitions, aliases, and boundaries.

The first two establish repetition; the latter two investigate whether the repetition has a
potential concept boundary. Keep the interpretations separate:

```text
Structural observation → candidate relationship → source/test inspection → refactoring choice
```

For example, a repeated parameter group is evidence that a value object may exist, not evidence
that one should be introduced. Shared construction rules, invariants, normalization, or behavior
are the additional evidence needed before recommending that move.

When a cluster or lifecycle report is broad, narrow the query with explicit names or a path bound
and preserve the report's warnings and parse failures. Do not infer object identity from a shared
identifier alone.

## Control-flow and boundary interpretation

Use the following operations to investigate Simple and Coherent pressure:

- `python.complexity` reports branch, nesting, line, and cyclomatic-style observations by function;
- `python.carrier_guards` reports repeated predicates, early exits, else guards, effects, and
  normalized shapes for a selected carrier;
- `python.discriminations` reports declarations, comparisons, and lookups for a selected type;
- `python.imports` and `python.neighborhood.*` report statically visible relationships around a
  module or seed;
- `python.graph_topology` reports graph structure, communities, bridges, and formulas.

Interpret these in stages:

```text
machinery count → repeated decision/boundary evidence → source/test inspection → representation choice
```

Complexity is not a badness score. A graph bridge is not automatically a boundary leak. A repeated
guard is not automatically one rule. A type discrimination is not automatically a demand for
polymorphism. The source, tests, local dialect, and likely change must justify the action.

For graph and neighborhood evidence, preserve the relationship reason, edge provenance, filters,
and topology formulas. Do not collapse structural, behavioral, historical, and import relationships
into one unexplained coupling claim.

## History and changeability interpretation

Use these operations when the review asks whether a likely change has an awkward home:

- `git.hotspots` reports bounded file change frequency and churn;
- `git.branch_additions` reports branch or conditional constructs added across commits for one file;
- `git.cochange.file` and `git.cochange.pair` report normalized historical file relationships;
- `git.ownership` reports bounded maintenance observations;
- `git.topic_family` and `git.line_origins` provide bounded change provenance when a rule's history
  needs explanation;
- `git.snapshot` and `git.history` provide bounded temporal context.

Use a real or imminent change as the question boundary. A hotspot is not a design defect. Co-change
is not semantic coupling. Ownership evidence is not blame. Topic ancestry does not prove that a
commit introduced a defect. These operations show where to investigate whether the current
representation gives change a coherent home.

Record the time window, limit, rename policy, excluded commits, and truncation. If the window is too
shallow or the repository has insufficient history, report that limitation rather than upgrading a
weak signal into a conclusion.

## Manual fallback

When Otter-KR is absent, unavailable, or outside its Python/tracked-file boundary:

- inspect the selected files directly;
- use `rg` for names, literals, helpers, and guards;
- inspect imports and test references;
- use bounded Git history, diff, blame, and co-change commands where appropriate;
- record the same observations, locations, bounds, and uncertainty in the review.

Do not stage files merely to make them visible to Otter-KR. New or untracked files require direct
inspection or a separately controlled fixture.

Use the same packet-first discipline in degraded mode: establish a bounded seed, inspect only the
selected files and evidence needed for a live question, and stop once the review is supported.

## Interpretation guardrails

Otter-KR intentionally reports evidence rather than design conclusions. In particular:

- co-change is not semantic coupling;
- a duplicate fingerprint is not proof of duplicated knowledge;
- a variable cluster is not proof that a value object is warranted;
- a lifecycle report is not proof that a class should be extracted;
- branch growth is not proof of harmful complexity;
- test mapping is not runtime coverage;
- ownership observations are not blame.

Use each observation to form a hypothesis, inspect the source and tests, propose the smallest
representation change, and apply the improvement test.
