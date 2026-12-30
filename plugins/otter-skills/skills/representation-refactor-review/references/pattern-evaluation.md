# Evaluate Patterns as Design Alternatives

Start with an observed issue in representation, modularity, structure, coupling, or cohesion.
Identify the affected responsibility, evidence, and design forces before exploring patterns.
Evaluate the incumbent, relevant candidates, and plausible local repairs on the same scope.
The pattern's name, popularity, participant count, or catalog rank cannot decide the outcome.

## Evaluate a design, not a series of isolated substitutions

Model the larger affected design before treating a local repair as the target: concepts,
invariants, ownership, interactions, and expected changes. Explore established solutions across
the relevant design forces rather than restricting consideration to names suggested by the user,
the first catalog hits, or one pattern per symptom. Stop when the strongest plausible alternatives
can be compared and the coverage limits are clear; catalog exhaustion is not a design method.

Develop coherent alternatives that show how their participants work together and what incumbent
machinery they replace. Evaluate each resulting structure independently of the size of the
migration diff. Then plan small verified steps toward the preferred target. Keep the target
revisable: a step can both improve the brownfield system and reveal that a different architecture
would serve it better. Assess target quality, intermediate design quality, and migration risk
explicitly rather than using one as a proxy for the others.

## Optional design-patterns MCP research

Discover the available catalog tools and their live schemas. Use a short description of the
design forces to find candidates; inspect the specific candidate's details for intent,
participants, applicability, and liabilities. In the current design-patterns MCP these capabilities
are `find_patterns`, `search_patterns`, and `get_pattern_details`.

Keep queries about general design forces unless repository disclosure is authorized. Do not send
source, private identifiers, paths, or internal architecture merely to obtain a pattern suggestion.

Verify the returned pattern and category. Broad queries can retrieve unrelated patterns with
high confidence; refine the forces or inspect a relevant candidate when the result misses the
question. A catalog may mix principles, architecture styles, and implementation patterns. Its scores describe retrieval,
not design quality. Generic benefits and complexity labels need examination in the actual design.
Use primary literature when historical claims or exact attribution matter.

Record the candidate's catalog identity/source, relevant intent and liability, and the local
interpretation. Repository locations, callers, and tests must support the proposed application.
The catalog supplies possible designs; repository evidence supplies facts about the incumbent;
the reviewer owns the comparison. Without the MCP, perform the same comparison from established
pattern knowledge and state any material uncertainty. No new provider is a prerequisite.

## Establish what the pattern changes

For each serious candidate, answer:

1. **Forces and fit:** Which observed difficulty does it address? Which assumptions does it need?
2. **Representation:** Which concept, rule, state, or relationship gains an authoritative owner?
   Does it replace the incumbent encoding or add a second interpretation of it?
3. **Modularity:** Which decision becomes private, what remains public, and which consumers still
   need implementation knowledge? Apply the [boundary review](modularity.md).
   Does the grouping make responsibilities more cohesive, and which structural or behavioral
   dependencies are reduced, retained, or introduced?
4. **Axis of change:** Which concrete changes become local, and which require wider edits?
5. **Replacement accounting:** What branches, flags, tables, adapters, preparation, and forwarding
   disappear, remain, or move? What genuinely new machinery is introduced?
6. **Verification:** Which promises must survive, how will tests challenge them, and what small
   working steps can migrate callers?

## Check benefits and displaced costs

For each candidate, examine whether it gathers knowledge under an appropriate owner, reduces
consumer assumptions, and groups responsibilities that belong together. Trace any coupling it
introduces through selection, construction, data access, ordering, failure handling, and lifecycle.
Fewer direct references can still leave participants dependent on shared conventions.

Apply the [Developed guidance](virtues.md#developed) when evaluating type consolidation,
error prevention, and claims of added obligations.

A pattern may improve representation while weakening a boundary, or improve one axis of change
while making another expensive. Compare those consequences against the actual issue and expected
changes. Discover candidates from these forces rather than working through a fixed pattern list.

## Evaluate across the virtues

Use [the virtue definitions](virtues.md); Working remains non-negotiable and the peers remain in
balance. For the incumbent and alternatives, account for:

| Virtue | Evidence to examine |
| --- | --- |
| Working | Preserved behavior, explicit failures, lifecycle guarantees, and compatibility evidence |
| Unique | Rules consolidated or duplicated, including parallel policy tables and caller checks |
| Simple | Total machinery for the same responsibilities, including dispatch and construction as well as mechanisms removed |
| Clear | Whether intended readers understand the roles and interactions without reconstructing hidden conventions |
| Easy | Propagation of a plausible change, including configuration, selection, and tests |
| Developed | Whether the new owner expresses a meaningful concept and enforces its rules |
| Brief | Boilerplate and repeated protocol expression removed or added |
| Coherent | Consistency of vocabulary, boundary rules, and interactions across the affected design |

Do not score virtues or mechanically sum wins. Explain the consequential gains, costs, and
uncertainties, then recommend the better target and small verified migration steps. Retain the
incumbent when the comparison supports it; recommend a substantial redesign when it supports that.
