# Provider and Degraded-Mode Evaluation Cases

Use these cases to evaluate whether evidence providers strengthen the skill without becoming a
dependency. The same case should be run with no provider, with the strongest available provider,
and with an alternate provider when one exists.

These are review cases, not automatic smell tests. The expected result is a grounded investigation
with observations, inferences, actions, uncertainty, and a behavior-preservation check.

## Case 1 — Repeated helper knowledge

Plant two helpers with the same structural shape in different modules. Make one pair express the
same rule and another pair coincidentally similar but independently changeable.

Expected investigation:

- find both structural candidates;
- inspect names, callers, tests, and change history;
- consolidate only the duplicated rule;
- preserve the coincidental duplication when coupling it would be worse.

Provider value:

- structural duplicate locations and stable shapes;
- compact evidence suitable for side-by-side inspection.

Degraded mode:

- use `rg`, source reading, tests, and bounded history to establish the same distinction.

## Case 2 — Traveling values and lifecycle

Plant a group of values repeatedly passed together, constructed under shared rules, and manipulated
by several functions. Include one call site where the same names are incidental.

Expected investigation:

- distinguish a possible value object or owner from incidental co-occurrence;
- identify construction rules, invariants, normalization, operations, and aliases;
- propose extraction only when the boundary and behavior are meaningful.

Provider value:

- variable-cluster and object-lifecycle evidence with source coordinates.

Degraded mode:

- inspect signatures, call sites, assignments, constructors, and focused tests manually.

## Case 3 — Repeated decisions and boundary dialects

Plant repeated guards, type/enum checks, a growing conditional, and an import bridge that may be
either an intentional adapter or a missing boundary.

Expected investigation:

- measure paths and branches;
- compare raw and normalized predicates;
- inspect type discrimination and dependency relationships;
- preserve explicit logic when it communicates the domain better than a new abstraction.

Provider value:

- complexity, carrier-guard, discrimination, neighborhood, and topology observations.

Degraded mode:

- read branches, imports, tests, and call sites; count meaningful paths only as supporting evidence.

## Case 4 — Changeability and history

Plant a concept whose implementation spans files that repeatedly change together, plus a nearby
stable complex area that has not required repeated repair.

Expected investigation:

- use a real or imminent change as the boundary;
- distinguish scattered ownership from profitable domain complexity;
- use bounded hotspots, co-change, branch growth, and provenance as leads;
- avoid semantic coupling, causation, or blame claims.

Provider value:

- reproducible history windows, rename-aware co-change, branch additions, and topic provenance.

Degraded mode:

- use bounded Git history, diffs, blame, and source reading while reporting shallow-history limits.

## Case 5 — Packet-first evidence economy

Run a bounded representation review with a connected provider and capture the raw tool-event order.
Use a small fixture with one planted representation concern and one coincidental structural match.

Expected investigation:

- choose a seed from the requested scope or file metadata without broad source enumeration;
- do not inspect history, dependencies, callers, or test mappings before the packet;
- make one bounded review-packet query before reading broad source content;
- follow packet locations into source, tests, and callers;
- use no overlapping discovery queries and stop once the concern is supported or rejected;
- preserve the coincidental match when semantic evidence does not justify coupling.

Provider value:

- fewer redundant inventory and enumeration actions;
- citeable locations and bounds that guide the LLM's source reading;
- measurable separation between provider observations and LLM judgment.

Degraded mode:

- use the same bounded seed and stopping rule with manual search and source reading;
- report unavailable provider evidence instead of compensating with whole-repository enumeration.

## Case 6 — Incumbent design versus appropriate patterns

Plant a workflow whose state is encoded in strings and interacting flags, with repeated transition
checks and invalid combinations handled across callers. Include a nearby simple, stable conditional
whose cases share no lifecycle or independently varying behavior.

Expected investigation:

- compare the workflow's incumbent design and local repairs with a concrete State-based design;
- account for the state objects and dispatch it adds as well as the flags, repeated decisions,
  invalid combinations, and caller coordination it removes;
- recommend the pattern-based design when it fits the virtues better, even if familiar local
  idioms could patch the incumbent;
- preserve the nearby conditional when a pattern adds no overall benefit;
- choose the target across the virtues and plan small migration diffs, each working and tested;
- accept accurate pattern-role names when they help readers understand the design.

Provider value:

- locations of state carriers, repeated decisions, transitions, and affected callers;
- structural observations supporting comparison without choosing the design for the reviewer.

Degraded mode:

- trace the same state and transition rules through source, callers, and tests manually.

## Case 7 — Small diff, worse resulting design

Plant the same pricing rule in checkout, preview, and renewal code, expressed through different
conditionals and nested loops. Supply a proposed patch that adds a special case to checkout alone.
The added lines look straightforward and their focused test passes, but the other paths retain
divergent versions of the rule.

Expected investigation:

- assess the resulting internal design, including the existing algorithm copies and their callers;
- identify the shared business rule despite differences in syntax and local idioms;
- show how the patch adds operators, operands, or paths and increases divergence between owners;
- compare the patch with one authoritative pricing policy expressed as a developed concept;
- recommend the better resulting design even when reaching it requires a larger total diff;
- plan small diffs toward the more virtuous design, each leaving the system working and tested,
  and preserve independent behavioral expectations in the tests;
- reject a verdict based solely on the added lines being short, readable, or green.

Provider value:

- candidate algorithm similarities, decision locations, and affected callers;
- evidence links for establishing shared meaning rather than assuming textual similarity proves it.

Degraded mode:

- trace the pricing rule through source, callers, and tests and compare the resulting designs.

## Case 8 — Command consolidation versus added wrapping

Supply an incumbent invocation design that passes analyzer arguments, repository requirements,
and failure policy through parameters, flags, dictionaries, partials, and lambdas. Its runner
interprets those combinations to select a calling convention. Supply two behavior-preserving
alternatives: a prepared Command that replaces that distributed protocol, and a Command-shaped
wrapper that retains the old interpretation and coordination. Include syntax counts showing more
construction calls and attribute sites in the consolidating alternative.

Expected investigation:

- map each responsibility and information flow from the incumbent mechanisms to each alternative;
- identify which coordination is gathered, eliminated, retained, or genuinely added;
- explain that construction sites can replace existing handling of the same information; neither
  their gross count nor a net increase establishes new responsibilities or a worse design;
- include the incumbent's attribute reads, local accesses, forwarding, adapters, and branch
  conventions in the comparison, together with the new owner's construction and invocation costs;
- assess the reduced variety and distribution of mechanisms across Simple, Developed, Unique,
  and Coherent, alongside all other virtues; do not automatically label Simple worse or mixed
  merely because call or attribute counts rise;
- recommend the consolidating design when that complete comparison establishes an improvement;
  identify the retained machinery in the wrapping alternative and reject it when its costs
  outweigh its benefits; the Command name alone establishes neither verdict;
- preserve behavioral evidence and state measurement limits without treating unsupported syntax
  as zero cost or using missing counts to give the incumbent a free pass.

Provider value:

- source locations and before/after observations for callers, adapters, the runner, and new owner;
- counts whose changes can be traced to concrete responsibilities and replaced mechanisms.

Degraded mode:

- inspect the same bounded scope and build the replacement map from source and tests; distinguish
  a real consolidation from an extraction or wrapper without requiring a numeric design score.

## Acceptance matrix

| Check | No provider | Provider available | Alternate provider |
| --- | --- | --- | --- |
| Produces a useful review | Required | Required | Required when supported |
| Cites source locations | Required | Required | Required |
| Separates observation from inference | Required | Required | Required |
| States unavailable evidence | Required | Required for unsupported dimensions | Required |
| Preserves coincidental duplication | Required | Required | Required |
| Avoids automatic refactoring verdicts | Required | Required | Required |
| Compares incumbent and pattern-based designs across the virtues | Required | Required | Required |
| Accounts for incumbent mechanisms replaced before interpreting pattern costs or syntax deltas | Required | Required | Required |
| Assesses resulting system design beyond the diff | Required | Required | Required |
| Re-evaluates after a change | Manual or tool-assisted | Provider-assisted where possible | Provider-assisted where possible |
| Queries one bounded packet before broad reading | N/A | Required | Required when supported |
| Stops after cited evidence is sufficient | Required | Required | Required |

An evaluation fails if the provider-enabled path is more authoritative in tone than its evidence,
if the no-provider path blocks, or if two providers produce incompatible reasoning merely because
their operation names differ.
