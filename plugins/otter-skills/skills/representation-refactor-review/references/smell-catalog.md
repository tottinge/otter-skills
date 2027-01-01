# Code smells, error invitations, and refactoring choices

This catalog connects observable symptoms to possible maintenance failures, the
[Eight Code Virtues](virtues.md), and conditional moves in the
[refactoring catalog](refactoring-catalog.md). Search by smell name, alias, or `Snn` identifier;
follow only the entries relevant to the affected design.

## Scope and provenance

Researched 2026-12-30. Coverage includes all 23 smells in the
[Refactoring.Guru index](https://refactoring.guru/refactoring/smells), with current aliases;
the additional Mysterious Name, Global Data, Mutable Data, and Loops headings from
[Beck and Fowler's second-edition chapter](https://www.oreilly.com/library/view/refactoring-improving-the/9780134757681/ch03.xhtml);
and five additional smell names from Industrial Logic. Further entries make recurring
local review concerns searchable. This is a bounded working catalog, not a claim that the
literature has a closed or exhaustive list of smells.

Nested-navigation connections were researched 2027-01-01. Marc Eaddy's
[Code Health: Obsessed With Primitives?](https://testing.googleblog.com/2017/11/obsessed-with-primitives.html)
explicitly covers nested pairs and meaningful collection indices/keys; Martin Ueding's
[Primitive Obsession](https://martin-ueding.de/posts/primitive-obsession/) discusses Python
dictionary schemas, string-key knowledge, and typo risks. S40–S42 are local searchable
headings for these overlapping concerns, not newly attributed names from those authors.

Joshua Kerievsky / Industrial Logic's
[Smells to Refactorings Cheatsheet](https://www.industriallogic.com/blog/smells-to-refactorings-cheatsheet/)
and [2005 PDF](https://www.industriallogic.com/img/blog/2005/09/smellstorefactorings.pdf)
provide the precedent for a many-to-many map. Fowler's
[current catalog](https://refactoring.com/catalog/) supplies modern names and aliases;
Refactoring.Guru's individual pages supply additional candidate treatments. These sources
support vocabulary and candidate relationships, not our virtue classifications. Symptoms,
error mechanisms, fit conditions, tradeoffs, and local extensions below are this project's
synthesis. We do not reproduce the PDF's table, descriptions, examples, or page references.
Candidate lists combine published suggestions and our design judgment; they are not represented
as exact transcriptions of any source's recommendations.

Following [Fowler's account of smells](https://martinfowler.com/bliki/CodeSmell.html), a symptom
starts an investigation. It does not establish a defect, severity, or mandatory transformation.
The risk statements below describe plausible failure mechanisms, not measured likelihoods.
Working is a constraint on every entry; a smell alone does not demonstrate its violation.

## Use the connections at every step

Follow the [bounded review workflow](../SKILL.md#bounded-review-workflow) and
[virtue-to-refactoring guidance](virtues.md#from-virtues-to-refactoring-review--change).
Use the entries below to connect the observed error invitation to conditional candidates;
follow [pattern evaluation](pattern-evaluation.md) for a substantial design alternative.

Use this compact record when implementing or explaining a sequence:

```text
Observation and location / smell ID:
Error invitation and evidence (or uncertainty):
Virtues under pressure:
Target and alternative considered:
Next refactoring ID / mechanism removed or protected:
Expected virtue gain / possible loss:
Behavioral protection and result:
Observed gain, remaining risk, and next decision:
```

Preserve results, ordering, effects, exceptions, identity, and supported interfaces as applicable.
Specific checks below supplement that rule. A found bug needs a separate behavioral change;
new input rejection, a silent default, or a new failure protocol is not automatically refactoring.
Independent expected answers must survive consolidation of production rules.

## Smell index

| Area | Entries |
| --- | --- |
| Repetition, size, primitives | [S01](#s01) duplication; [S02](#s02) long function; [S03](#s03) large class; [S04](#s04) primitive obsession; [S05](#s05) long parameters; [S06](#s06) data clumps |
| Variation and inheritance | [S07](#s07) repeated switches; [S08](#s08) temporary field; [S09](#s09) refused bequest; [S10](#s10) alternative interfaces |
| Change propagation | [S11](#s11) divergent change; [S12](#s12) shotgun surgery; [S13](#s13) parallel hierarchies |
| Unhelpful representation | [S14](#s14) deodorant comments; [S15](#s15) lazy element; [S16](#s16) data class; [S17](#s17) dead code; [S18](#s18) speculative generality |
| Dependencies | [S19](#s19) feature envy; [S20](#s20) intimacy / insider trading; [S21](#s21) message chains; [S22](#s22) middle man; [S23](#s23) incomplete library |
| Additional second-edition headings | [S24](#s24) mysterious name; [S25](#s25) global data; [S26](#s26) mutable data; [S27](#s27) loops |
| Additional Industrial Logic headings | [S28](#s28) combinatorial explosion; [S29](#s29) conditional complexity; [S30](#s30) indecent exposure; [S31](#s31) oddball solution; [S32](#s32) solution sprawl |
| Local entries for established concerns | [S33](#s33) flag arguments; [S34](#s34) repeated special cases; [S35](#s35) magic literals; [S36](#s36) maintained derived data; [S37](#s37) query with effects; [S38](#s38) hidden call ordering; [S39](#s39) disguising and unmasking; [S40](#s40) nested navigators / implicit schema; [S41](#s41) positional records; [S42](#s42) stringly typed records |

## Symptoms and conditional remedies

<a id="s01"></a>
### S01: Duplicated code / knowledge

- **Observe:** one policy is calculated, validated, or enumerated in multiple independently edited places. Similar text is only a lead.
- **Error invitation → virtues:** an incomplete parallel update produces divergent behavior (**Unique**, **Easy**, **Coherent**).
- **Candidates:** [R01](refactoring-catalog.md#r01) gathers a shared calculation; [R18](refactoring-catalog.md#r18) moves it to its owner; [R38](refactoring-catalog.md#r38) expresses legitimate value variation; [R22](refactoring-catalog.md#r22) gathers common branch fragments; [R47](refactoring-catalog.md#r47) unifies equivalent algorithms. [G04](refactoring-catalog.md#g04) fits a genuinely shared algorithm skeleton.
- **Fit / protection:** prove shared meaning before merging. Independent policies and independent test oracles should remain independent. Check distinguishing cases, not just identical examples.
- **Vocabulary / candidates:** [Duplicate Code](https://refactoring.guru/smells/duplicate-code).

<a id="s02"></a>
### S02: Long function / Long method

- **Observe:** several intentions, live temporaries, effects, or decisions must be reconstructed in one body; length helps locate it.
- **Error invitation → virtues:** a maintainer misses a dependency or changes the wrong phase (**Clear**, **Simple**, **Easy**).
- **Candidates:** [R01](refactoring-catalog.md#r01) names coherent work; [R23](refactoring-catalog.md#r23) separates phases; [R29](refactoring-catalog.md#r29) can release extraction-blocking temporaries; [R43](refactoring-catalog.md#r43) can give a complex operation meaningful ownership; [K10](refactoring-catalog.md#k10) aligns abstraction levels.
- **Fit / protection:** a long cohesive algorithm can be appropriate. Extraction alone does not lower total path count. Preserve effect order and variable lifetime; avoid a forest of forwarding fragments.
- **Vocabulary / candidates:** [Long Method](https://refactoring.guru/smells/long-method).

<a id="s03"></a>
### S03: Large class

- **Observe:** responsibilities and field/method clusters have distinct reasons to change.
- **Error invitation → virtues:** an edit for one responsibility disturbs unrelated invariants (**Easy**, **Developed**, **Clear**).
- **Candidates:** [R14](refactoring-catalog.md#r14) extracts a concept; [R18](refactoring-catalog.md#r18)/[R19](refactoring-catalog.md#r19) move its behavior/data; [G03](refactoring-catalog.md#g03) narrows a client role without pretending to split implementation.
- **Fit / protection:** size alone is insufficient. Apply [class-boundary evidence](class-boundaries.md); test cross-cluster interactions and ownership after the move. Splitting one coherent invariant can create shotgun surgery.
- **Vocabulary / candidates:** [Large Class](https://refactoring.guru/smells/large-class).

<a id="s04"></a>
### S04: Primitive obsession

- **Observe:** identifiers, units, states, ranges, or structured records are interpreted through interchangeable primitives. Includes nested primitive structures ([S40](#s40)), positional records ([S41](#s41)), and unchecked fixed-field dictionaries/hashes ([S42](#s42)); these can create a knowledge burden on their first use.
- **Error invitation → virtues:** swapped IDs, mixed units, invalid combinations, or bypassed validation remain representable (**Developed**, **Clear**, **Unique**).
- **Candidates:** [R13](refactoring-catalog.md#r13) distinguishes a domain value; [R09](refactoring-catalog.md#r09) names structured fields; [R11](refactoring-catalog.md#r11) groups a real concept; [K03](refactoring-catalog.md#k03) owns evidenced state transitions.
- **Fit / protection:** verify the type distinction is enforced, construction owns relevant rules, and conversions preserve accepted inputs and formats. An alias or bag of primitive fields may leave swaps possible. See the `check_status` example in [Developed](virtues.md#6-developed--as-opposed-to-primitive).
- **Vocabulary / candidates:** [Primitive Obsession](https://refactoring.guru/smells/primitive-obsession).
- **Further reading:** Marc Eaddy's [Code Health: Obsessed With Primitives?](https://testing.googleblog.com/2017/11/obsessed-with-primitives.html) covers nested pairs and meaningful indices/keys; Martin Ueding's [Primitive Obsession](https://martin-ueding.de/posts/primitive-obsession/) covers Python dictionary contents consumers must know.

<a id="s05"></a>
### S05: Long parameter list

- **Observe:** callers coordinate many positional values, reconstruct a common group, or supply values the receiver can safely derive.
- **Error invitation → virtues:** wrong argument positions, inconsistent snapshots, or forgotten companion values (**Developed**, **Clear**, **Easy**).
- **Candidates:** [R11](refactoring-catalog.md#r11) groups related inputs; [R12](refactoring-catalog.md#r12) passes a suitable existing value; [R39](refactoring-catalog.md#r39) removes a safely derivable argument; [R36](refactoring-catalog.md#r36) separates operation selectors; [R05](refactoring-catalog.md#r05) removes obsolete parameters.
- **Fit / protection:** explicit dependencies can justify many parameters. A context object that exposes everything widens coupling. Check every caller and ensure queries do not introduce new timing or effects.
- **Vocabulary / candidates:** [Long Parameter List](https://refactoring.guru/smells/long-parameter-list).

<a id="s06"></a>
### S06: Data clumps

- **Observe:** values travel and are validated or manipulated together across declarations and calls.
- **Error invitation → virtues:** callers assemble mismatched parts or enforce their shared invariant differently (**Developed**, **Unique**, **Easy**).
- **Candidates:** [R11](refactoring-catalog.md#r11) captures a parameter concept; [R14](refactoring-catalog.md#r14) captures fields and operations; [R12](refactoring-catalog.md#r12) preserves an already coherent value.
- **Fit / protection:** establish shared meaning and rules. Mere adjacency does not justify a type. Check construction, units, equality, and whether passing the whole object grants inappropriate access.
- **Vocabulary / candidates:** [Data Clumps](https://refactoring.guru/smells/data-clumps).

<a id="s07"></a>
### S07: Repeated switches / Switch statements

- **Observe:** the same category selection recurs across operations, and a new category requires coordinated case edits.
- **Error invitation → virtues:** one dispatcher omits or misinterprets a new case (**Unique**, **Developed**, **Easy**).
- **Candidates:** [R34](refactoring-catalog.md#r34) moves variation to owners; [R55](refactoring-catalog.md#r55) establishes appropriate variants; [K02](refactoring-catalog.md#k02) handles interchangeable policies; [K05](refactoring-catalog.md#k05) owns dispatched requests. A local lookup table may be enough; see [S29](#s29).
- **Fit / protection:** a single exhaustive match over a closed type can be clearer and safer. Test every variant, selection, and default; preserve failure behavior for unknown cases.
- **Vocabulary / candidates:** [Switch Statements](https://refactoring.guru/smells/switch-statements); Repeated Switches is the second-edition heading.

<a id="s08"></a>
### S08: Temporary field

- **Observe:** an object's fields are meaningful only during a particular operation or phase.
- **Error invitation → virtues:** later work reads stale, absent, or half-initialized state (**Developed**, **Clear**, **Simple**).
- **Candidates:** [R14](refactoring-catalog.md#r14) or [R43](refactoring-catalog.md#r43) owns per-operation state; [R23](refactoring-catalog.md#r23) makes phase products explicit; [R35](refactoring-catalog.md#r35) fits a real, defined special case.
- **Fit / protection:** legitimate optional domain data is different from scratch state. Test reuse, interrupted execution, and concurrent calls where supported; never turn missing required initialization into a silent default.
- **Vocabulary / candidates:** [Temporary Field](https://refactoring.guru/smells/temporary-field).

<a id="s09"></a>
### S09: Refused bequest

- **Observe:** a subtype disables or rejects promises its base advertises.
- **Error invitation → virtues:** clients relying on the base contract fail for that subtype (**Developed**, **Coherent**, potentially **Working** when the contract is actually broken).
- **Candidates:** [R57](refactoring-catalog.md#r57) replaces inappropriate superclass reuse with delegation; [R59](refactoring-catalog.md#r59) extracts the actual shared role; [R64](refactoring-catalog.md#r64)/[R65](refactoring-catalog.md#r65) move specialized behavior/data downward.
- **Fit / protection:** unused inherited implementation alone is weak evidence. Test substitutability through supported base promises and check clients before changing public type relationships.
- **Vocabulary / candidates:** [Refused Bequest](https://refactoring.guru/smells/refused-bequest).

<a id="s10"></a>
### S10: Alternative classes with different interfaces

- **Observe:** implementations of the same role expose incompatible names, signatures, or conventions.
- **Error invitation → virtues:** each caller translates the role differently, missing a conversion or failure case (**Coherent**, **Unique**, **Easy**).
- **Candidates:** [R05](refactoring-catalog.md#r05) aligns declarations; [R18](refactoring-catalog.md#r18) moves misplaced work; [K01](refactoring-catalog.md#k01) adapts an external interface; [G03](refactoring-catalog.md#g03) expresses a meaningful common promise.
- **Fit / protection:** similar names do not prove equivalent semantics. Contract tests must distinguish units, errors, lifecycle, and effects; do not erase necessary differences between services.
- **Vocabulary / candidates:** [Alternative Classes with Different Interfaces](https://refactoring.guru/smells/alternative-classes-with-different-interfaces).

<a id="s11"></a>
### S11: Divergent change

- **Observe:** one module changes for several unrelated reasons, such as storage format and pricing rules.
- **Error invitation → virtues:** a change to one decision disturbs another decision sharing its representation (**Easy**, **Coherent**, **Developed**).
- **Candidates:** [R23](refactoring-catalog.md#r23) separates phases; [R14](refactoring-catalog.md#r14) separates owners; [R18](refactoring-catalog.md#r18)/[R19](refactoring-catalog.md#r19) move responsibilities to their appropriate boundaries.
- **Fit / protection:** distinguish unrelated reasons from one rule requiring several local edits. Check which invariants cross the proposed split; separation that scatters one rule can create [S12](#s12).
- **Vocabulary / candidates:** [Divergent Change](https://refactoring.guru/smells/divergent-change).

<a id="s12"></a>
### S12: Shotgun surgery

- **Observe:** one conceptual change repeatedly requires small edits across many owners.
- **Error invitation → virtues:** a required edit is overlooked and the feature behaves inconsistently (**Easy**, **Unique**, **Coherent**).
- **Candidates:** [R18](refactoring-catalog.md#r18)/[R19](refactoring-catalog.md#r19) gather a responsibility; [R16](refactoring-catalog.md#r16) or [R17](refactoring-catalog.md#r17) consolidates related operations; [R15](refactoring-catalog.md#r15) removes emptied shells.
- **Fit / protection:** multiple deployment or boundary updates can be real requirements. Establish the shared decision rather than relying on co-change alone; exercise affected consumers and compatibility.
- **Vocabulary / candidates:** [Shotgun Surgery](https://refactoring.guru/smells/shotgun-surgery).

<a id="s13"></a>
### S13: Parallel inheritance hierarchies

- **Observe:** adding a variant to one hierarchy obliges an aligned variant in another.
- **Error invitation → virtues:** a missing or mismatched partner leaves incomplete behavior (**Easy**, **Unique**, **Developed**).
- **Candidates:** [R18](refactoring-catalog.md#r18)/[R19](refactoring-catalog.md#r19) gather one variation; [R56](refactoring-catalog.md#r56) delegates an independent role; [R60](refactoring-catalog.md#r60) removes redundant hierarchy levels.
- **Fit / protection:** independently varying dimensions may deserve separate composition. Check meaningful combinations and construction; merging hierarchies can create a cross-product of subclasses.
- **Vocabulary / candidates:** [Parallel Inheritance Hierarchies](https://refactoring.guru/smells/parallel-inheritance-hierarchies).

<a id="s14"></a>
### S14: Comments as deodorant

- **Observe:** comments translate puzzling mechanics, describe a hidden rule, or disagree with executable code.
- **Error invitation → virtues:** maintainers trust a stale explanation or overlook an unenforced precondition (**Clear**, **Unique**, **Developed**).
- **Candidates:** [R03](refactoring-catalog.md#r03) names an expression; [R01](refactoring-catalog.md#r01)/[R05](refactoring-catalog.md#r05) makes intent executable vocabulary; [R49](refactoring-catalog.md#r49) documents an existing internal invariant where assertion behavior is suitable.
- **Fit / protection:** preserve rationale, constraints, citations, and algorithm guidance. Improve representation before deleting explanation. Introducing a new externally visible failure is separate behavior work.
- **Vocabulary / candidates:** [Comments](https://refactoring.guru/smells/comments).

<a id="s15"></a>
### S15: Lazy element / Lazy class / Freeloader

- **Observe:** a function, class, or hierarchy level adds navigation without a meaningful role.
- **Error invitation → virtues:** maintainers edit the wrong layer or misunderstand a distinction that does not exist (**Simple**, **Brief**, **Clear**).
- **Candidates:** [R02](refactoring-catalog.md#r02), [R15](refactoring-catalog.md#r15), or [R60](refactoring-catalog.md#r60) removes a needless boundary; [R44](refactoring-catalog.md#r44) simplifies a command without useful ownership.
- **Fit / protection:** tiny types can enforce essential ID distinctions; small facades can protect important decisions. Count the role removed, not methods. Preserve public access, identity, and lifecycle.
- **Vocabulary / candidates:** [Lazy Class](https://refactoring.guru/smells/lazy-class); Freeloader appears in the Industrial Logic guide, Lazy Element in the second edition.

<a id="s16"></a>
### S16: Data class

- **Observe:** clients repeatedly manipulate a record's internals and reconstruct rules its owner could protect.
- **Error invitation → virtues:** a client bypasses an invariant or independently implements it incorrectly (**Developed**, **Unique**, **Easy**).
- **Candidates:** [R09](refactoring-catalog.md#r09)/[R10](refactoring-catalog.md#r10) controls access; [R18](refactoring-catalog.md#r18) gathers rule-bearing operations; [R41](refactoring-catalog.md#r41) removes inappropriate mutation.
- **Fit / protection:** immutable records, DTOs, and functional designs with an authoritative module can be sound. Do not invent methods just to fill a class. Test mutation routes and retained serialization promises.
- **Vocabulary / candidates:** [Data Class](https://refactoring.guru/smells/data-class).

<a id="s17"></a>
### S17: Dead code

- **Observe:** obsolete branches, members, or parameters have no supported use.
- **Error invitation → virtues:** a maintainer repairs an inactive policy or assumes a removed capability still exists (**Brief**, **Clear**, **Coherent**).
- **Candidates:** [R50](refactoring-catalog.md#r50) removes proven dead code; [R05](refactoring-catalog.md#r05) removes obsolete arguments; [R58](refactoring-catalog.md#r58) removes a needless variant.
- **Fit / protection:** search absence is insufficient for reflection, plugins, scripts, serialization, or external clients. Preserve required effects in seemingly unused expressions; confirm supported entry points before removal.
- **Vocabulary / candidates:** [Dead Code](https://refactoring.guru/smells/dead-code).

<a id="s18"></a>
### S18: Speculative generality

- **Observe:** hooks, modes, abstractions, or parameters serve imagined rather than supported use cases.
- **Error invitation → virtues:** unused choices multiply interactions or mislead the next maintainer about required behavior (**Simple**, **Easy**, **Brief**).
- **Candidates:** [R15](refactoring-catalog.md#r15)/[R60](refactoring-catalog.md#r60) collapses unused generality; [R05](refactoring-catalog.md#r05) simplifies signatures; [R50](refactoring-catalog.md#r50) removes unused facilities.
- **Fit / protection:** published extension contracts and actual framework users count as supported uses. Verify them before removal; tests that exercise an invented feature alone do not establish demand.
- **Vocabulary / candidates:** [Speculative Generality](https://refactoring.guru/smells/speculative-generality).

<a id="s19"></a>
### S19: Feature envy

- **Observe:** behavior extracts another owner's details to implement a rule about that owner's concept.
- **Error invitation → virtues:** the rule lags behind the representation it interprets or is copied into further consumers (**Easy**, **Developed**, **Unique**).
- **Candidates:** [R01](refactoring-catalog.md#r01) isolates the rule; [R18](refactoring-catalog.md#r18) moves it to an appropriate owner; [R16](refactoring-catalog.md#r16) gathers operations around shared data when justified.
- **Fit / protection:** external algorithms, reporting, Strategy, and Visitor can deliberately separate behavior. Count hidden knowledge and change obligations, not getter calls; avoid importing client-specific policy into a domain value.
- **Vocabulary / candidates:** [Feature Envy](https://refactoring.guru/smells/feature-envy).

<a id="s20"></a>
### S20: Inappropriate intimacy / Insider trading

- **Observe:** modules coordinate through private representation, internal sequencing, or mutual back-door access. These related headings are grouped here, not asserted to be exact synonyms.
- **Error invitation → virtues:** an internal change breaks an undocumented consumer assumption (**Easy**, **Coherent**, **Developed**).
- **Candidates:** [R18](refactoring-catalog.md#r18)/[R19](refactoring-catalog.md#r19) relocates ownership; [R14](refactoring-catalog.md#r14) owns a shared decision; [R45](refactoring-catalog.md#r45) hides navigation; [R57](refactoring-catalog.md#r57) removes inappropriate inherited access.
- **Fit / protection:** trace the decision that must become private using [modularity](modularity.md). Adding getters without reducing consumer knowledge does not solve leakage. Test public promises and affected lifecycle interactions.
- **Vocabulary / candidates:** [Inappropriate Intimacy](https://refactoring.guru/smells/inappropriate-intimacy); Insider Trading is a second-edition heading.

<a id="s21"></a>
### S21: Message chains

- **Observe:** a consumer navigates several objects' internal relationships to get its work done.
- **Error invitation → virtues:** a representation change or absent intermediate object breaks clients that should not know the route (**Easy**, **Clear**, **Developed**).
- **Candidates:** [R45](refactoring-catalog.md#r45) offers a meaningful boundary operation; [R01](refactoring-catalog.md#r01) plus [R18](refactoring-catalog.md#r18) moves the actual work toward an owner.
- **Fit / protection:** fluent builders and pipelines may express one coherent public protocol. Do not count dots. Check missing relationships, retrieval timing, and whether forwarding merely creates [S22](#s22).
- **Vocabulary / candidates:** [Message Chains](https://refactoring.guru/smells/message-chains).
- **Related:** [S40](#s40) applies this navigation-dependency reasoning to nested dictionary, hash, and array access. This extension concerns consumer knowledge, not the number of dots or brackets.

<a id="s22"></a>
### S22: Middle man

- **Observe:** forwarding adds no contract, policy, translation, or protected decision.
- **Error invitation → virtues:** extra plumbing masks where behavior lives and creates more places to misroute calls (**Brief**, **Simple**, **Clear**).
- **Candidates:** [R46](refactoring-catalog.md#r46) exposes an appropriate collaborator; [R02](refactoring-catalog.md#r02)/[R15](refactoring-catalog.md#r15) removes valueless indirection.
- **Fit / protection:** facades, proxies, decorators, and adapters can earn their role. Check the dependencies clients acquire and the effects or guarantees removed with the forwarding layer.
- **Vocabulary / candidates:** [Middle Man](https://refactoring.guru/smells/middle-man).

<a id="s23"></a>
### S23: Incomplete library class

- **Observe:** a needed operation belongs conceptually with a library value but the library cannot be changed.
- **Error invitation → virtues:** callers reimplement the missing operation with inconsistent edge behavior (**Unique**, **Coherent**, **Easy**).
- **Candidates:** [G01](refactoring-catalog.md#g01) provides one local operation; [G02](refactoring-catalog.md#g02) provides a coherent extension; [K01](refactoring-catalog.md#k01) translates a different library interface.
- **Fit / protection:** a missing convenience alone is no design failure. Check library contracts, version boundaries, equality, and exceptions; avoid a parallel replacement library for one operation.
- **Vocabulary / candidates:** [Incomplete Library Class](https://refactoring.guru/smells/incomplete-library-class).

<a id="s24"></a>
### S24: Mysterious name

- **Observe:** names conceal or misstate purpose, units, effects, role, or failure behavior for the intended audience.
- **Error invitation → virtues:** a plausible interpretation leads to the wrong call or edit (**Clear**, **Coherent**).
- **Candidates:** [R05](refactoring-catalog.md#r05), [R06](refactoring-catalog.md#r06), or [R07](refactoring-catalog.md#r07) renames the appropriate element; [R03](refactoring-catalog.md#r03) exposes a hidden concept. Use the `code-object-naming` skill for a focused pass.
- **Fit / protection:** difficulty naming may reveal mixed responsibilities. Account for external names, reflection, stored fields, and supported named arguments; a rename can cross a behavior boundary.
- **Vocabulary:** [second-edition chapter](https://www.oreilly.com/library/view/refactoring-improving-the/9780134757681/ch03.xhtml); candidates use Fowler's rename catalog entries.

<a id="s25"></a>
### S25: Global data

- **Observe:** mutable data is reachable and writable from unrelated parts of the system, including singleton-held state.
- **Error invitation → virtues:** a distant write silently changes another operation's assumptions or makes behavior order-dependent (**Developed**, **Easy**, **Clear**).
- **Candidates:** [R08](refactoring-catalog.md#r08) controls access; [R19](refactoring-catalog.md#r19) narrows ownership; [R40](refactoring-catalog.md#r40) exposes a hidden input; [K12](refactoring-catalog.md#k12) removes an unnecessary singleton constraint.
- **Fit / protection:** immutable shared constants differ from writable globals. An accessor around a leaked mutable object is insufficient. Exercise independent instances, reset behavior, and order dependence.
- **Vocabulary:** second-edition chapter; candidates: [Encapsulate Variable](https://refactoring.com/catalog/encapsulateVariable.html) and the Industrial Logic guide's Inline Singleton move.

<a id="s26"></a>
### S26: Mutable data

- **Observe:** shared state changes through aliases, reused variables, setters, or effects hidden in queries.
- **Error invitation → virtues:** stale reads, unintended alias changes, or misunderstood state transitions (**Simple**, **Developed**, **Clear**).
- **Candidates:** [R26](refactoring-catalog.md#r26) separates variable roles; [R27](refactoring-catalog.md#r27) returns changed values; [R30](refactoring-catalog.md#r30) separates effects; [R41](refactoring-catalog.md#r41) closes mutation routes; [R53](refactoring-catalog.md#r53) uses value semantics when appropriate.
- **Fit / protection:** controlled mutation may be the simplest correct model. Check identity, aliasing, ownership, and supported concurrent use; immutable copies can change observable identity or cost.
- **Vocabulary:** second-edition chapter; candidates: [Split Variable](https://refactoring.com/catalog/splitVariable.html), [Separate Query from Modifier](https://refactoring.com/catalog/separateQueryFromModifier.html), and linked catalog entries.

<a id="s27"></a>
### S27: Loops obscuring intent

- **Observe:** iteration plumbing obscures selection/transformation, or several unrelated accumulations share one loop.
- **Error invitation → virtues:** accumulator reuse, missed filtering, or unintended coupling between calculations (**Clear**, **Brief**, sometimes **Simple**).
- **Candidates:** [R25](refactoring-catalog.md#r25) expresses a recognizable pipeline; [R24](refactoring-catalog.md#r24) separates independent work; [R01](refactoring-catalog.md#r01) names a traversal's purpose.
- **Fit / protection:** loops are often the clearest form. Preserve early exit, effect order, eagerness, exception timing, and performance constraints. More traversals do not automatically improve Simple.
- **Vocabulary:** second-edition chapter; candidates: [Replace Loop with Pipeline](https://refactoring.com/catalog/replaceLoopWithPipeline.html).

<a id="s28"></a>
### S28: Combinatorial explosion

- **Observe:** implementations enumerate many combinations of otherwise independent dimensions.
- **Error invitation → virtues:** a new combination is omitted or differs accidentally (**Simple**, **Unique**, **Developed**).
- **Candidates:** [K06](refactoring-catalog.md#k06) fits a real expression language; composition through [K02](refactoring-catalog.md#k02)/[K04](refactoring-catalog.md#k04) is a local alternative when dimensions are independent.
- **Fit / protection:** verify which combinations are valid and how they interact. Do not invent a language to avoid a small finite table. Challenge invalid combinations and precedence.
- **Vocabulary / published candidate:** Industrial Logic guide (Combinatorial Explosion → Replace Implicit Language with Interpreter); composition alternatives are local synthesis.

<a id="s29"></a>
### S29: Conditional complexity

- **Observe:** nested or interdependent decisions make conditions, transitions, or normal flow hard to establish.
- **Error invitation → virtues:** a missed branch or invalid interaction gets the wrong action (**Simple**, **Clear**, **Developed**).
- **Candidates:** [R31](refactoring-catalog.md#r31)/[R32](refactoring-catalog.md#r32) names or combines conditions; [R33](refactoring-catalog.md#r33) isolates exceptional paths; [K02](refactoring-catalog.md#k02), [K03](refactoring-catalog.md#k03), or [K05](refactoring-catalog.md#k05) fits policy, state, or request variation respectively. A lookup table is a local alternative for a pure finite mapping.
- **Fit / protection:** decision order and short-circuit effects may be behavior. Preserve overlaps, fall-through, defaults, and exceptions; a table or hierarchy that retains the old decision machinery may add complexity.
- **Vocabulary:** Industrial Logic guide; elementary candidates also appear in Fowler's catalog. Lookup-table alternative is local synthesis.

<a id="s30"></a>
### S30: Indecent exposure

- **Observe:** clients can name or construct implementation participants they need not know.
- **Error invitation → virtues:** callers depend on construction details or bypass intended invariants (**Easy**, **Developed**, **Coherent**).
- **Candidates:** [K09](refactoring-catalog.md#k09) hides implementation classes behind construction promises; [R08](refactoring-catalog.md#r08)/[R10](refactoring-catalog.md#r10) restricts representation access as a local complementary move.
- **Fit / protection:** establish the protected decision with [modularity](modularity.md). Respect supported extension points, serialization, and external construction contracts.
- **Vocabulary / published candidate:** Industrial Logic guide (Indecent Exposure → Encapsulate Classes with Factory); access-control alternatives are local synthesis.

<a id="s31"></a>
### S31: Oddball solution

- **Observe:** the same problem has a locally different protocol or representation without an explained domain difference.
- **Error invitation → virtues:** a maintainer applies the usual rule where the exception behaves differently (**Coherent**, **Clear**, sometimes **Unique**).
- **Candidates:** [K01](refactoring-catalog.md#k01) aligns an interface; [R47](refactoring-catalog.md#r47) substitutes an equivalent algorithm; [R18](refactoring-catalog.md#r18) shares an authoritative operation where appropriate.
- **Fit / protection:** the unusual solution may be better. Compare both designs; retain purposeful boundaries and distinct requirements. Check semantic equivalence before standardizing.
- **Vocabulary / published candidate:** Industrial Logic guide (Oddball Solution → Unify Interfaces with Adapter); other candidates are local synthesis.

<a id="s32"></a>
### S32: Solution sprawl

- **Observe:** one responsibility is hard to discover because its data, creation rules, and actions are scattered.
- **Error invitation → virtues:** a change omits a hidden participant or duplicates an undiscovered rule (**Easy**, **Unique**, **Developed**).
- **Candidates:** [K08](refactoring-catalog.md#k08) gathers construction knowledge; [R18](refactoring-catalog.md#r18)/[R19](refactoring-catalog.md#r19) gathers other responsibility fragments; [R16](refactoring-catalog.md#r16) provides a coherent owner.
- **Fit / protection:** distribution across real boundaries is legitimate. Trace a responsibility end to end; test construction failures, lifecycle, and consumer promises after gathering it.
- **Vocabulary / candidates:** Industrial Logic guide; links to Shotgun Surgery without treating the symptoms as identical.

## Local entries for established concerns

The following searchable headings are local additions, not extra headings attributed to the
Industrial Logic PDF or Beck/Fowler's smell chapter. Their linked techniques supply established
refactoring vocabulary.

<a id="s33"></a>
### S33: Flag argument / Boolean soup

- **Observe:** callers pass selectors such as `run(true, false)`, or flags encode states whose combinations are partly invalid.
- **Error invitation → virtues:** a caller chooses the wrong operation or constructs an impossible state (**Clear**, **Developed**, **Simple**).
- **Candidates:** [R36](refactoring-catalog.md#r36) gives distinct operations names; [R13](refactoring-catalog.md#r13) models a real choice; [K03](refactoring-catalog.md#k03) owns lifecycle states.
- **Fit / protection:** Boolean domain facts are legitimate. An enum clarifies a selector without necessarily removing dispatch. Check all supported combinations and transition behavior.
- **Technique source:** [Remove Flag Argument](https://refactoring.com/catalog/removeFlagArgument.html).

<a id="s34"></a>
### S34: Repeated null / special-case handling

- **Observe:** callers independently interpret the same absent, unknown, or exceptional domain case.
- **Error invitation → virtues:** one site forgets the case or invents a different fallback (**Unique**, **Developed**, **Simple**).
- **Candidates:** [R35](refactoring-catalog.md#r35) owns a defined special case; [R13](refactoring-catalog.md#r13) makes meaningful variants explicit; [R18](refactoring-catalog.md#r18) gathers one fallback policy.
- **Fit / protection:** absence can legitimately mean different things in different contexts. A null object must preserve the existing failure/default contract, not turn missing required data into success.
- **Technique source:** [Introduce Special Case](https://refactoring.com/catalog/introduceSpecialCase.html).

<a id="s35"></a>
### S35: Magic literal / Undeclared policy

- **Observe:** a number or string carries a domain decision that readers or multiple callers must reconstruct.
- **Error invitation → virtues:** the wrong occurrence is edited, or a unit or boundary is misread (**Clear**, **Unique**, **Developed**).
- **Candidates:** [R48](refactoring-catalog.md#r48) names one meaningful literal; [R13](refactoring-catalog.md#r13) gives richer units or rules a home; [R18](refactoring-catalog.md#r18) gathers actual policy.
- **Fit / protection:** equal literals can be independent facts. A constant name alone does not enforce a rule. Check units, inclusive limits, serialized values, and independently calculated expected results.
- **Technique source:** [Replace Magic Literal](https://refactoring.com/catalog/replaceMagicLiteral.html).
- **Related:** [S41](#s41) covers positions standing for named fields; [S40](#s40) covers unexplained member selection inside a navigation path. A named index constant alone does not declare or enforce the record schema or selection contract.

<a id="s36"></a>
### S36: Independently maintained derived data

- **Observe:** a stored value must be updated whenever its source changes, through several mutation paths.
- **Error invitation → virtues:** one missed update leaves stale answers (**Unique**, **Simple**, **Easy**).
- **Candidates:** [R28](refactoring-catalog.md#r28) derives the answer; [R08](refactoring-catalog.md#r08) controls source mutations; [R17](refactoring-catalog.md#r17) computes a deliberate immutable projection.
- **Fit / protection:** historical snapshots and justified caches have different contracts. Check observation time, precision, performance, and every write path; replacing a snapshot with live calculation can change behavior.
- **Technique source:** [Replace Derived Variable with Query](https://refactoring.com/catalog/replaceDerivedVariableWithQuery.html).

<a id="s37"></a>
### S37: Query with hidden effects

- **Observe:** retrieving an answer also changes state or sends an external action that callers cannot infer.
- **Error invitation → virtues:** a repeated read, retry, or diagnostic call repeats an unintended action (**Clear**, **Coherent**, **Developed**).
- **Candidates:** [R30](refactoring-catalog.md#r30) separates the promises; [R05](refactoring-catalog.md#r05) makes retained effects explicit; [R27](refactoring-catalog.md#r27) can expose a changed value.
- **Fit / protection:** an atomic read-and-update may be the intended contract. Splitting it can introduce races. Preserve atomicity, exactly when actions occur, and supported failure behavior.
- **Technique source:** [Separate Query from Modifier](https://refactoring.com/catalog/separateQueryFromModifier.html).

<a id="s38"></a>
### S38: Hidden call ordering / Temporal coupling

- **Observe:** clients must remember an undocumented sequence such as initialize, configure, then execute.
- **Error invitation → virtues:** a call is skipped, repeated, or made before its preconditions hold (**Developed**, **Clear**, **Easy**).
- **Candidates:** [R42](refactoring-catalog.md#r42) constructs a ready value; [R23](refactoring-catalog.md#r23) passes explicit phase products; [K03](refactoring-catalog.md#k03) owns a required lifecycle; [R43](refactoring-catalog.md#r43) owns operation-local setup.
- **Fit / protection:** protocols and resource lifetimes sometimes require sequencing. Make valid transitions enforceable; verify failures, cleanup, reuse, and concurrency where supported. Combining calls must preserve when effects happen.
- **Technique sources:** [Split Phase](https://refactoring.com/catalog/splitPhase.html) and [Replace Constructor with Factory Function](https://refactoring.com/catalog/replaceConstructorWithFactoryFunction.html); this mapping is local synthesis.

<a id="s39"></a>
### S39: Disguising and Unmasking

- **Observe:** a producer knows a value's meaning, structure, or guarantees, obscures them at a boundary, and forces a consumer to reconstruct them through parsing, type inspection, repeated retrieval, or revalidation. Examples include formatting a numeric fact as citation text and later parsing it, or joining evidence records for display and later splitting them for processing.
- **Error invitation → virtues:** recovery rules diverge, distinctions disappear, or reconstruction silently supplies an incorrect default. Callers must remember knowledge the producer already possessed (**Developed**, **Unique**, **Simple**, **Clear**, **Coherent**).
- **Candidates:** [R13](refactoring-catalog.md#r13) preserves meaningful domain values; [R09](refactoring-catalog.md#r09) carries named structure; [R12](refactoring-catalog.md#r12) passes an existing whole value instead of a fragment requiring reconstruction; [R23](refactoring-catalog.md#r23) passes an explicit phase product. Use one collection shape for zero, one, or many ordinary results.
- **Fit / protection:** necessary serialization at a real storage or transport boundary alone does not establish this smell. Preserve consumer-relevant distinctions through that boundary, decode once, and format for display at the delivery edge. External inputs still need validation; validity tied to mutable state may require a fresh check. Preserve supported formats, empty/error meanings, ordering, and freshness. Verify end-to-end values, including delimiter-bearing text, rather than only testing encode/decode helpers in isolation.
- **Source:** Tim Ottinger, [Disguising and Unmasking Antipattern](https://agileotter.dev/posts/2026-11-14-disguising-and-unmasking-antipattern.html). Related to [S04](#s04), but specifically concerns knowledge obscured by a producer and recovered downstream.

<a id="s40"></a>
### S40: Nested navigators / Implicit schema

- **Observe:** expressions such as `first["data"]["files"][0]` or `x[1][3]["doggie"][0]` require readers to reconstruct intermediate shapes, valid keys, element meanings, or selection rules from producers and other uses. Unnamed intermediate structures compound that burden. Review the implicit contract even on the first occurrence; neither brevity nor lack of repetition establishes acceptability. Depth prompts investigation, not a numeric cutoff. Attribute chains, XPath, and similar path expressions can impose the same burden.
- **Error invitation → virtues:** misspelled or differently capitalized field keys fail at runtime in an unchecked dictionary; positional fields can be silently confused; unexplained selections rely on nonemptiness and ordering assumptions. Readers and agents can make plausible but incorrect edits because the schema and meaning live outside the expression (**Developed**, **Clear**). Repeated consumer knowledge also threatens **Unique** and **Easy** when layout or selection rules change. A short expression does not establish **Brief** or **Simple** across the affected design.
- **Distinguish:** a position may stand for a field (`record[0]` means customer ID), or select a member (`files[0]` chooses the first file). The former calls for named structure; the latter needs an explicit reason why order makes that member appropriate. Use positions to express order, names to express roles, and make any rule turning order into a role explicit. Do not invent a meaning such as “primary” unless the program establishes it.
- **Candidates:** [R09](refactoring-catalog.md#r09) declares named structure; [G05](refactoring-catalog.md#g05) replaces positional records; [R13](refactoring-catalog.md#r13) develops concepts and their rules; [R01](refactoring-catalog.md#r01)/[R18](refactoring-catalog.md#r18) gives a selection rule an explicit home; [R45](refactoring-catalog.md#r45) protects a route behind a meaningful contract. A checked structural schema can catch field-name mistakes without requiring a new runtime class. Decode and validate external structures at their owning boundary, and expose the concepts consumers need. Naming intermediate values can reveal concepts, but replacing brackets with dots, introducing constants for every index, or wrapping the same route without supplying a contract may leave the knowledge burden intact.
- **Fit / protection:** ordinary sequences, mathematical coordinates, declared record schemas, and localized navigation of a documented transport format can be appropriate when shapes, ordering, and selection meanings are explicit to the intended audience. Ask whether a maintainer can use the value correctly from its contract without tracing its assembly. Accept the navigation when that contract makes its cost reasonable; do not require a class per level or flag every nested lookup. Static checking does not validate external input. Preserve supported keys and formats, field meanings, ordering, empty/missing cases, and failure behavior; replacing an exception with a silent default is a behavioral change.
- **Language pressure:** capable built-in collections make it inexpensive to assemble and transform useful structures while leaving their schema implicit. Python dictionaries/lists/tuples and Ruby hashes/arrays make this especially tempting: convenience for the author can defer semantic work to every maintainer, human or agent. This is a design explanation, not evidence that these languages have the highest prevalence; the Google example uses C++ containers. Develop the representation when domain meaning outgrows the collection contract, while retaining useful collection operations.
- **Source / relationship:** local synthesis from Tim Ottinger's examples, supported by Eaddy's [nested-pair and magic-index examples](https://testing.googleblog.com/2017/11/obsessed-with-primitives.html) and Ueding's [Python dictionary discussion](https://martin-ueding.de/posts/primitive-obsession/). Extends [S04](#s04) and overlaps [S21](#s21). [S41](#s41) and [S42](#s42) isolate positional and string-field hazards that also occur without nesting; [S35](#s35) covers hidden selection policy. Report one concern when these labels describe the same cause. Apply [S39](#s39) only when a producer obscures knowledge consumers must recover.

<a id="s41"></a>
### S41: Positional records / Meaningful array slots

- **Observe:** a list, tuple, array, or generic pair uses positions to identify fields with distinct roles, such as `record[0]` for customer ID and `record[1]` for account ID. The reader needs a separate position-to-meaning map; nesting compounds this through [S40](#s40).
- **Error invitation → virtues:** swapping same-typed fields can silently change meaning, and inserting a field can invalidate distant consumers (**Developed**, **Clear**, **Easy**). Repeated slot conventions create parallel maintenance obligations (**Unique**).
- **Candidates:** [G05](refactoring-catalog.md#g05) replaces slots with named fields; [R09](refactoring-catalog.md#r09) owns record representation; [R13](refactoring-catalog.md#r13) distinguishes field meanings and owns their rules. Named records improve discovery even when immutable or behavior-light; distinct field types or validation may be needed to prevent same-typed swaps during construction.
- **Fit / protection:** ordinary sequences, mathematical vectors, and locally obvious unpacking can have adequate positional contracts. `files[0]` selects a collection member rather than identifying a record field; investigate its ordering and selection policy under [S35](#s35)/[S40](#s40). Preserve order, arity, external formats, equality, and supported unpacking when migrating a record. Naming an index improves explanation but does not prevent wrong-slot construction or access.
- **Source / relationship:** local heading under [S04](#s04), supported by Eaddy's [nested pairs and meaningful indices](https://testing.googleblog.com/2017/11/obsessed-with-primitives.html) and [Replace Array with Object](https://refactoring.guru/replace-array-with-object). Distinct from [S06](#s06): repetition of traveling values is not required to expose an implicit positional schema.

<a id="s42"></a>
### S42: Stringly typed records / Unchecked field keys

- **Observe:** a dictionary or hash represents a record with a known set of fields, but consumers supply ordinary strings or symbols without a declared, checked field contract. They must discover valid keys, capitalization, required/optional fields, and value types from construction and use sites.
- **Error invitation → virtues:** a misspelled field can fail at runtime, return an unintended missing value, or create a different field during assignment; consumers can disagree about field presence or meaning (**Developed**, **Clear**, **Coherent**). Scattered schema assumptions threaten **Unique** and **Easy**.
- **Candidates:** [R09](refactoring-catalog.md#r09) gives the record named structure and an owner; [R13](refactoring-catalog.md#r13) preserves meaningful values and rules. Use an enforced structural schema or named record where it supplies the needed contract. Validate external data at its boundary; runtime field validation and static checking provide different protections. Constant keys or Ruby symbols alone do not enforce field membership or value types.
- **Fit / protection:** a genuine map with open-ended domain keys is a different concept from a fixed-field record. Documented transport dictionaries and intentionally extensible metadata may remain suitable, especially behind a local decoding boundary. Attribute syntax alone does not establish checking in a dynamic language. Preserve missing-versus-null meanings, accepted keys, extensibility, serialization, and failure behavior; silent defaults can hide misspellings rather than resolve them.
- **Source / relationship:** local heading under [S04](#s04), supported by Ueding's [Primitive Obsession](https://martin-ueding.de/posts/primitive-obsession/) and Refactoring.Guru's [string field-name symptom](https://refactoring.guru/smells/primitive-obsession). [S40](#s40) covers compounded navigation; [S39](#s39) applies when known distinctions are obscured and reconstructed downstream.
