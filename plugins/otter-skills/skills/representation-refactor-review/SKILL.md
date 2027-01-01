---
name: representation-refactor-review
description: Use when reviewing how code represents knowledge, assessing modularity and information hiding, comparing design-pattern alternatives, identifying evidence-backed refactoring opportunities, applying the Eight Virtues, SPOT, ZOM, or the improvement test, or evaluating data, class, and module boundaries. Do not use for bug/security-only review, test-first implementation, delivery slicing, or focused identifier naming.
---

# Representation refactor review

Review code's knowledge representation and responsibility boundaries. Produce a short, prioritized
set of evidence-backed design concerns and a justified target design with small refactoring steps for each. The skill owns the
interpretation and judgment; repository tools provide observations only.

## Boundaries

Use this skill for broad craft review, refactoring readiness, cumulative change review, data
clusters, data classes, class and module boundaries, information hiding, design-pattern alternatives,
SPOT, ZOM, the Eight Virtues, or the improvement test.

Hand off the primary task to the specialist workflow for correctness/security-only review,
test-first implementation, legacy characterization, delivery slicing, or focused identifier
naming. A broad review may still mention evidence from those areas.

## Work at two design levels together

Maintain a revisable view of the larger target design alongside the next safe improvement.
At the larger level, model the affected concepts, invariants, responsibilities, boundaries,
and interactions; consider a globally simpler and more coherent shape for the required behavior.
Compare the complete incumbent with concrete alternatives, including established solutions to
the observed design forces. Familiar local structure and low migration cost do not establish
the best target.

At the incremental level, choose small, behavior-preserving, tested steps that improve the
existing system and advance or investigate that target. Explain how each step relates to the
larger design; a useful local repair may solve a defect without resolving its architectural cause.
Implementation feedback should refine the target as well as the next step. Neither view replaces
the other: brownfield safety does not require architectural inertia, and a target architecture
does not authorize a rewrite or speculative extension points.

Scale this reasoning to the task. Reuse an established target when appropriate; a local change
does not require a new whole-system study. Keep uninvestigated architectural hypotheses explicit
and retain the bounded evidence workflow below.

## First repository evidence

Discover the Otter-KR MCP tools when starting a repository review or refactoring assessment.
When connected and able to cover the target, call its matching typed review-packet tool as the
first repository-evidence query. Use the compatibility `research` tool if the typed tool is
missing. Read the [Otter-KR guide](references/provider-otter-kr.md) to choose the packet and its bounds.
If Otter-KR is unavailable or has a coverage gap, use another capable provider or bounded source,
test, and Git inspection for the missing evidence.

## Progressive loading

Load only what the request needs:

| Need | Read |
| --- | --- |
| Virtue definitions or the improvement test | [`references/virtues.md`](references/virtues.md) |
| Connecting an observed smell to its error risks, virtues, and conditional remedies | [`references/smell-catalog.md`](references/smell-catalog.md) |
| Choosing a named refactoring, checking its tradeoffs, or explaining a sequence's virtue effects | Relevant entries in [`references/refactoring-catalog.md`](references/refactoring-catalog.md) |
| Data clusters, value objects, class extraction, or class splitting | [`references/class-boundaries.md`](references/class-boundaries.md) |
| Module boundaries, hidden decisions, interface leaks, or change propagation | [`references/modularity.md`](references/modularity.md) |
| Exploring alternatives after identifying a representation, modularity, structure, coupling, or cohesion issue | [`references/pattern-evaluation.md`](references/pattern-evaluation.md) |
| Selecting or comparing providers, or resolving a capability gap | [`references/evidence-providers.md`](references/evidence-providers.md) |
| Explicitly evaluating or substituting providers | [`references/evaluation-cases.md`](references/evaluation-cases.md) |

Do not read every reference by default. Read `virtues.md` before writing findings; read one
provider guide only when the review needs it; read `class-boundaries.md` only when a type or
class-boundary recommendation is plausible. When using Otter-KR for a routine review, its provider guide
is sufficient; do not also load the general provider guide unless comparing providers or resolving
a capability gap. When no provider is connected, use the fallback in this skill without loading the
Otter-KR guide. Read `modularity.md` for a module-boundary recommendation and
`pattern-evaluation.md` when researching or comparing patterns. Read evaluation cases only for
an explicit skill/provider evaluation or substitution.

## Bounded review workflow

1. Establish Working: inspect project instructions, the requested scope or diff metadata, and
   project configuration needed to identify verification commands. State verification limits.
2. Choose a seed using only the request, changed or named paths, project metadata, and file names.
   When a capable provider is connected, request one bounded review packet before reading source
   content or investigating tests and callers. Until that packet returns, do not inventory
   repository contents, inspect dependencies or symbol relationships, search source or tests, or
   query Git history. For an unscoped request, use file names only to choose a bounded seed; do not
   run a whole-repository packet unless the user explicitly requests a whole-repository review.
3. Follow the packet's evidence links. Preserve its revision, bounds, warnings, truncation, and
   locations. Read only cited source spans, definitions, callers, or tests needed to interpret a
   live question. Do not precompute or duplicate the provider's inventories, counts, dependencies,
   lifecycle traces, or history observations.
4. Stop enumerating when every proposed finding has a source location, sufficient corroboration,
   and no unresolved material question. If the packet raises a specific question, use at most two
   focused follow-ups; never repeat overlapping research merely to gather more context.
5. Read the selected code for the audience and identify where intent had to be reconstructed.
6. Observe representation and modularity pressure: repeated knowledge, traveling values, primitive clusters,
   competing dialects, growing decisions, scattered ownership, dead representations, or function
   contracts that make callers infer meaning from types or result shapes. Establish structural,
   coupling, or cohesion concerns through the affected responsibilities and interactions.
7. Separate observation, inference, and action. Provider output is evidence, never a diagnosis.
   Explain the error invitation: which misunderstanding, incomplete update, invalid operation,
   or inconsistent assumption the representation makes easier. Connect it to specific virtues;
   distinguish a future maintenance risk from a demonstrated current failure. When a smell helps
   identify remedies, consult the relevant catalog entry and compare its conditional candidates.
8. Form or revisit the larger target design from the observed forces. Map the incumbent mechanisms
   for the affected responsibilities to concrete alternatives, considering relevant patterns and
   how they work together. Compare complete designs across Working and the peer virtues. Choose
   a target and the next small working steps; explain how they improve the incumbent and test or
   advance that target. Revisit both levels as evidence changes.
   Leave a concern out if no concrete improvement is justified.
9. For each proposed or implemented step, connect the mechanism removed or protected to its
   expected virtue gain, any evidenced peer loss, and behavioral protection. Reassess the actual
   resulting design after an implemented step. A smell label or completed named refactoring
   alone does not establish improvement; use the catalogs as choices rather than a checklist.

## Evidence-provider contract

Provider access is optional. Match each follow-up to the evidence needed.

A provider rejection may receive one corrected request when the error identifies a missing bound
or invalid path shape. Use the fallback if the corrected request cannot supply relevant evidence.

Otter-KR owns deterministic observations and provenance. This skill owns scope judgment, semantic
interpretation, virtue assessment, refactoring choice, the improvement test, and behavioral
verification. Do not manually redo provider-owned research before or alongside the packet.

Use another provider for questions outside Otter-KR's coverage.
Record unavailable dimensions and uncertainty. Co-change is not semantic coupling; duplication is
not proof of shared knowledge; a cluster or lifecycle is not proof that a class should be extracted.

## Representation questions

Use these as questions, not automatic prescriptions:

- Repeated helpers or facts: is one rule represented in multiple executable homes?
- Repeated parameter or field groups: do values travel together with shared rules or invariants?
- Several methods on one carrier: does a meaningful owner or lifecycle exist?
- Long conditionals, flags, or type checks: is variation better represented as data, policy, or state?
- Imports, bridges, or co-change: is the boundary intentional or is ownership scattered?
- Dead branches or obsolete parameters: is a ghost dialect misleading maintainers?
- Module boundaries: which decision is protected, and which plausible changes still require callers
  to know its representation, preparation, or sequencing rules?
- Nested navigation: must readers reconstruct intermediate shapes, valid keys, positional roles,
  or selection rules? Apply [S40: Nested navigators / Implicit schema](references/smell-catalog.md#s40);
  assess the knowledge burden even for a short expression used only once.

For ZOM, ask what multiplied: values suggest a collection, fields a value object, behavior an
owner, roles a strategy/table, states a state model, rules a policy, and scattered ownership one
authoritative home. Counts and patterns establish pressure; source, tests, and likely change decide.

### Assess modularity explicitly

For a boundary concern, identify the protected decision, public promises, and a plausible change.
Trace which owners and callers would need edits and what knowledge each needs. Assess local
comprehension and independent implementation as well as change propagation. A module can be a
function, class, package, or subsystem; file count and dependency layering do not establish
information hiding. Use [the modularity review](references/modularity.md) to distinguish a useful
contract from leaked implementation knowledge. Keep consumer-relevant meaning explicit while
encapsulating the machinery that produces it.

### Explore alternatives from the observed issue

The incumbent design gets no free pass for being familiar or already implemented. First describe
the observed representation, modularity, structure, coupling, or cohesion issue and the change it
makes difficult. Then consider patterns that address those forces alongside plausible local
repairs. Compare concrete alternatives with the incumbent. Account for complexity, primitive
density, knowledge ownership, clarity, changeability, and coherence across the affected code,
including callers. Local idioms
may be part of the design problem; familiarity alone does not justify preserving them.

Once those forces are established, use an available pattern catalog or design-patterns MCP to
research candidate intent, participants, applicability, and liabilities. Its recommendations and scores are search aids,
not repository evidence or virtue verdicts. Follow [pattern evaluation](references/pattern-evaluation.md)
to compare the decision encapsulated, representation developed, supported axis of change, and
costs displaced to callers. Continue with the same comparison when no catalog is available.

Make the replacement accounting explicit before giving a design verdict: identify the incumbent
parameters, flags, dictionaries, adapters, branches, forwarding, and access conventions serving
the responsibility; show what the proposed owner gathers, eliminates, retains, and genuinely adds.
Use a short before/after map when useful. Counting the pattern's structure without accounting for
the mechanism it replaces is an invalid comparison.

Interpret syntax counts through that map. A new construction call may be an entry point for
information already handled across the incumbent design, rather than a new responsibility.
Even a net increase in call or attribute sites needs explanation: distinguish changed expression
of existing work from added coordination or indirection. Charge genuine new machinery and credit
eliminated machinery and mechanism variety. A class that merely wraps the old protocol has a
different effect from one that replaces it; neither the pattern name nor raw deltas decide.

Credit type consolidation and error prevention; require a concrete new obligation for any claimed
burden. Declarations and constructors are not inherent costs. Apply the
[Developed guidance](references/virtues.md#developed).

Recommend the pattern-based design when it fits the virtues better overall. Explain which existing
decisions, coordination, or primitive representations it replaces and what structure it introduces.
Pattern recognition alone does not establish a benefit. Choose the more virtuous target design,
then plan small diffs toward it,
each leaving the system working and tested. Small steps do not require retaining the incumbent
architecture.

### Preserve knowledge across boundaries

Use [S39: Disguising and Unmasking](references/smell-catalog.md#s39) for the diagnostic,
conditional remedies, and boundary qualifications.

Trace a distinction from the producer that knows it to the consumer that needs it. Flag cases
where the producer drops or disguises that distinction and the consumer has to reconstruct it
from types, payload shape, sentinel values, parsing, or context. For example, if a producer
flattens a structured failure into text and callers parse that text to decide whether to
retry, carry the failure reason explicitly. A change in representation can preserve the
distinction through a named field, tag, or domain type. Details can be omitted when consumers
have no use for them.

- Flag parameters whose type changes the operation or side effect. Show what the caller has to
  know to select the intended action. Separate operations or an explicitly tagged request can
  express the choice. Multiple input forms can share a parameter when its purpose stays stable.
- Flag successful result shapes that vary only by count, such as `None`, a record, or a list of
  records for zero, one, or many matches. Once many is possible, use one collection shape for
  all counts. Give genuinely distinct outcomes explicit meanings, such as tagged variants or
  errors.

Cite where the producer knows the distinction, where it is obscured, and a representative
consumer that recovers it. Show the resulting work, such as parsing, type checks, extra paths,
or repeated interpretation rules. Record the finding for existing contracts and account for
caller compatibility when proposing a change.

## Class and value-object restraint

Do not recommend a class from size, field count, method count, or clumping alone. Introduce a type
when it owns meaningful construction rules, invariants, normalization, behavior, or a design role
supported by the comparison above. Repeatedly traveling values are one source of evidence, not a
prerequisite for every type. Split a class only when there are at least two meaningful clusters with a
small interaction boundary. Read `class-boundaries.md` before reporting such a recommendation.

## Finding format

Read `virtues.md` before assembling findings. Report findings in descending priority, with no empty
priority sections:

```markdown
### [P1–P4] Concrete imperative title
- Location: [file:line]
- Virtues under pressure: ...
- Observation: what the code demonstrates
- Inference: the error opportunity this representation creates, and the supporting evidence or uncertainty
- Action: target design, the incumbent mechanisms it replaces, and the next small refactoring step
- Why necessary: how the step reduces that error opportunity, expected virtue gains, and material peer tradeoffs, if any
```

Every finding needs all six fields. Assign priority from the consequence, reach, and urgency of
the observed issue, not from which virtue names it. P1 covers serious behavioral failure or an
imminent high-impact error opportunity; P2 covers substantial behavioral or maintenance risk;
P3 covers localized maintenance difficulty or lower-risk drift; P4 covers low-impact polish.
State evidence confidence separately; a smell alone establishes neither a defect nor its severity.
Finish with verification gaps and a short verdict.

When findings share a design cause, give one concise overall design argument: the incumbent's
shape, the concrete alternatives and their tradeoffs, the selected target, and how the proposed
steps relate to it. Individual fixes alone do not supply that argument. State what remains
hypothetical and what implementation feedback would cause the target to change.

## Improvement test

Assess the state of the system's internal design after each change, compared with its prior state.
Keep a recommendation only if behavior remains Working and the overall representation improves
across the peer virtues together. Include affected existing code and callers; a simpler diff can
add operators, operands, paths, primitive coordination, or distributed semantics to the system.
Report material tradeoffs in vocabulary, ownership, paths, changeability, indirection, or coupling
when supported by evidence. "None identified" is valid; do not invent a peer loss to fill the report.
Small steps control execution risk; the smallest diff is not a design objective. Do not refactor
for fewer lines or smaller files alone. Prefer the more virtuous resulting design even when the
cumulative diff is large. Plan small diffs toward that target, each leaving the system working
and tested, and assess each resulting intermediate design across the peer virtues.

For an implementation task, preserve or add tests and re-evaluate the same evidence afterward. For
a review-only task, do not edit production code, commit, or push.

## Related workflows

- `legacy-code-safety` owns characterization and dependency-breaking seams.
- `unit-testing` owns test-first behavior and focused test quality.
- `code-object-naming` owns focused identifier diagnosis and renames.
- `story-splitting-for-delivery` owns delivery-slice sequencing.
