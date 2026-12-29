# Modularity and Information Hiding

Use this reference when reviewing a boundary or proposing to move responsibility between owners.
The goal is to make useful changes, comprehension, and implementation local to an appropriate owner.

## Source and interpretation

David L. Parnas, [*On the Criteria To Be Used in Decomposing Systems into Modules*](https://doi.org/10.1145/361598.361623),
*Communications of the ACM* 15(12), December 1972, pp. 1053–1058.
The [original publication scan](https://john.cs.olemiss.edu/~hcc/csci658/notes/localcopy/Parnas_Criteria_Decomposing.pdf)
provides the comparisons on pp. 1055–1056, criteria on p. 1056, and implementation
and hierarchy discussion on pp. 1057–1058; it cites an earlier 1971 technical report.

Parnas evaluates decomposition through changeability, independent development, and comprehension.
He organizes modules around difficult or changeable decisions, rather than processing steps.
His examples bring data structures together with their access and modification procedures and
hide unnecessary processing-order commitments. He distinguishes information hiding from
dependency hierarchy and discusses preserving logical boundaries without requiring costly calls.

The questions and examples below are this skill's application of those criteria. A module means
a responsibility boundary; it need not coincide with a language module, file, class, or service.

## Establish the decision and contract

Choose a boundary from the requested change or observed maintenance difficulty. Identify:

- **Protected decision:** the representation, algorithm, policy implementation, resource strategy,
  or sequencing choice owned inside it. Related decisions can belong to one coherent owner.
- **Public promises:** the behavior, meaning, failures, ordering, and lifecycle guarantees its
  consumers actually need.
- **Internal freedom:** an alternative implementation that should satisfy those same promises.
- **Knowledge leaks:** assumptions consumers make about internal layout, collaborator identity,
  parsing conventions, preparation steps, or intermediate state.

Encapsulation preserves useful meaning. If consumers must distinguish retryable failure from
permanent failure, expose that distinction. They should not parse a vendor's message to recover it.
A documented promise cannot become private merely because hiding it would simplify a refactoring;
contract changes require compatibility and migration work.

## Follow a plausible change

Use a requested, imminent, historical, or concretely justified alternative. Label hypothetical
changes as hypotheses; do not build speculative extension points to cover every imagined future.

1. Change the protected implementation choice while holding its public promises constant.
2. Trace the implementation, direct consumers, adapters, construction sites, and relevant tests.
3. Identify edits outside the owner and explain the knowledge requiring each edit.
4. Distinguish leaked implementation decisions from legitimate composition or intentional
   contract changes. Co-change alone cannot establish leakage.
5. Compare the incumbent and alternative boundaries across the virtues, including coordination
   removed and added. Localized change is useful evidence, not the sole design objective.

Also ask whether a maintainer can understand a consumer from the contract without reconstructing
the owner's algorithm, and whether someone can implement the owner without jointly designing
its internals with all consumers. Independent development requires an adequate contract; a narrow
signature with undocumented obligations does not supply one.

## Inspect more than signatures

| Possible leak | Review question |
| --- | --- |
| Shared records or dictionaries | Do consumers encode the owner's layout or maintain its invariants? |
| Initialization and call order | Must each caller reproduce preparation or sequencing that belongs inside the owner? |
| Mutable handles and intermediate state | Can consumers bypass the rules the boundary claims to own? |
| Error text, tags, or result shapes | Is public meaning explicit, or reconstructed from implementation accidents? |
| Repeated conversions or guards | Is an intentional boundary translation repeated because ownership is missing? |
| Thin facade | Does it provide a stable capability, or leave consumers using the underlying protocol? |

Order, identity, data access, and preparation can be legitimate public requirements. Establish the
consumer need before recommending that they disappear.

For example, a store might promise retrieval by identifier while protecting file layout and
indexing. A consumer that constructs filenames from that layout participates in the hidden
decision. A consumer that relies on explicitly promised retrieval order exercises the contract;
removing that promise is a separate behavior change.

## Connect to representation, zones, and patterns

- Examine boundaries together within the larger affected design. Several locally reasonable
  modules can still distribute one decision across the system. Compare alternative ownership
  arrangements and their complete interactions, then use incremental moves to improve and
  investigate the preferred arrangement. Revisit the larger model as those moves expose new facts.
- Representation review asks whether knowledge has an authoritative, usable expression.
  Modularity review asks who needs that knowledge and where a change must propagate.
- Naming zones help callers read at a consistent level. Several workflow steps may use the
  same module; assigning each step its own file does not establish a protected decision.
- Dependency direction and cycles deserve investigation independently from interface leakage.
- Use [pattern evaluation](pattern-evaluation.md) when a pattern offers a concrete alternative.
  A function or table can establish the boundary; a wrapper or interface declaration may fail to.
- Use [class-boundary guidance](class-boundaries.md) for a proposed class extraction or split.
  Its data-cluster criteria do not define every possible module boundary.

## Verification and recommendation

Exercise meaningful public promises through the proposed boundary. Preserve tests' independent
expected results. Consumer tests should survive a substitution that preserves the promises;
focused tests inside the owner can still protect detailed rules. Do not manufacture a second
implementation or a plugin framework merely to demonstrate substitutability.

For a boundary finding, include a compact record in the normal finding format:

```text
Decision and owner:
Public promises and internal freedom:
Plausible change and evidence:
Consumers affected; knowledge requiring their edits:
Incumbent versus proposed boundary, including added coordination:
Behavioral protection, compatibility, and remaining uncertainty:
```

Preserve Working and assess all peer virtues together. A wider contract, added adapter, or shared
owner can be justified; explain its effects. Modularity is an explicit design assessment, not an
extra virtue, a numeric score, or a requirement to create more modules.
