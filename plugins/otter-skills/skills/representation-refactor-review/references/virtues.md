# The Eight Code Virtues

Tim Ottinger and Jeff Langr's positive vocabulary for code goodness (from *Agile in a Flash*, expanded over years, unified as the Eight Code Virtues). Where code smells name what is *bad*, the virtues name what is *good*—so a reviewer can say precisely what to preserve and what to pursue.

Canonical write-up: [Eight Code Virtues (draft)](https://agileotter.blogspot.com/2026/08/eight-code-virtues-draft.html).

## How the virtues relate

**Working is non-negotiable.** The other seven are peers evaluated **in balance**, not a strict ladder:

> **Working** (prime) · **Unique · Simple · Clear · Easy · Developed · Brief · Coherent** (peers)

Never sacrifice Working for any other virtue. Among the peers, do not automatically rank one above another. Prefer changes that improve **several** virtues at once, usually by finding a better representation of knowledge. When peers pull against each other, use judgment and the improvement test—not a fixed ordering.

The virtues describe **the state of the system's internal design after each change**. Assess
the resulting design against its prior state, including existing code, callers, and representations
affected by the change. A small or locally tidy diff can leave the system less virtuous by adding
branches, nesting, primitive coordination, or distributed semantics. Small implementation steps
support safe progress; their size does not establish design quality. A more virtuous resulting
design has higher value than a smaller total diff. Choose the target by evaluating the virtues
together, then plan small diffs toward it, each leaving the system working and tested. The cumulative
diff may be large; each intermediate state must preserve Working and be assessed across the peer
virtues. Keep the investigation bounded
to the affected design, but include enough context to expose costs displaced outside the diff.

### The improvement test

Any proposed change must answer:

1. Does it preserve **Working**?
2. Given that it works, is the system's resulting internal design **really better** than before when Unique, Simple, Clear, Easy, Developed, Brief, and Coherent are considered **together**, including effects beyond the changed lines?

If not, revert or choose a better design and a safe next step toward it. A smaller diff is not
automatically a remedy. Completing a refactoring that leaves the software worse is not virtuous.

An improvement can strengthen several virtues without weakening another. Report a material peer
loss only with concrete evidence; "none identified" is a valid assessment. The virtues are not a
conserved quantity, and balancing them does not require inventing a disadvantage.

Apply the same test to the incumbent design and concrete alternatives, including appropriate named
design patterns. Existing code and familiar idioms have no presumption of good design. Recommend
a pattern-based alternative when it improves the virtues overall; distinguish the target design
from the small, working, tested steps used to reach it.

### Why these virtues matter: invitations to error

Each virtue reduces opportunities for particular mistakes. A deficit can leave software working
today while making the next misunderstanding, incomplete edit, or invalid operation easier.
Explain that causal connection before prescribing a refactoring. The accounts below are this
project's design reasoning, informed by the virtues and Tim Ottinger's maintenance-risk examples;
they are not measured defect probabilities or claims that every smell is already a bug.

| Virtue    | When it is missing, what mistake becomes easier?                                                                                          | What a better representation protects                                                                                                                      |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Working   | Shipping an incorrect result, broken boundary case, or regression without noticing; adding errors upon errors.                            | Behavioral promises are met, with evidence capable of contradicting the implementation                                                                     |
| Unique    | Updating some restatements of a rule and overlooking others, allowing them to diverge as defects                                          | One authoritative rule and derived uses remove parallel maintenance obligations                                                                            |
| Simple    | Missing a path, interaction, variable state combination, or ordering requirement while tracing complicated machinery                      | Less machinery for the same behavior leaves fewer interactions to reason about and mishandle and fewer state combinations of variables.                    |
| Clear     | Changing code according to a plausible but false interpretation of its meaning                                                            | Names and structure communicate intent to the actual maintenance audience                                                                                  |
| Easy      | Omitting a required edit or disturbing unrelated behavior during a legitimate change                                                      | A known change has a discoverable home and a bounded effect                                                                                                |
| Developed | Swapping same-typed arguments, mixing units or identities, constructing invalid combinations, or bypassing rules, accidental duplications | Domain concepts distinguish meanings and own valid construction and operations                                                                             |
| Brief     | Overlooking the important difference, check, or action amid repeated plumbing and explanation                                             | High signal makes consequential details visible without concealing behavior                                                                                |
| Coherent  | Transferring an assumption learned in one part to another where the same vocabulary or form means something different                     | Concepts and contracts reinforce one another; necessary differences are explicit at boundaries; concepts learned in one place can be leveraged elsewhere.\ |

These are overlapping mechanisms, not eight independent defect buckets. Complexity can undermine
clarity; scattered ownership can undermine Unique and Easy. Name the immediate error invitation
and the affected peers rather than tagging every finding with every virtue. A missing peer virtue
threatens future Working; it does not by itself demonstrate a present correctness failure.

For concrete symptoms and conditional remedies, use the
[smell catalog](smell-catalog.md) and its linked [refactoring catalog](refactoring-catalog.md).

### Evidence, subjectivity, and judgment

Not all virtues are subjective:

| Virtue | Character |
| --- | --- |
| Working, Unique, Simple, Developed, Brief, Coherent | Observable; can be evidenced (with investigation) |
| Clear, Easy | Subjective—relationships (readers; change + people/tools/system) |

**Objective does not mean trivial to score.** Shared knowledge may be non-obvious; evidence can be incomplete; first interpretations can be wrong.

An observation that a virtue is under pressure **does not prescribe the refactoring**. Several fixes may address the same pressure and affect other virtues differently. Separate:

- **Observations** — what the code shows
- **Inferences** — what that may mean (hypotheses)
- **Actions** — the smallest representation change worth trying

---

## 1. Working — *as opposed to incomplete / unproven*

The code has to work. Working is not design taste. We may accept a little duplication for clarity or extra lines for ease—we do **not** trade away Working.

**Error invitation:** unsupported confidence lets wrong results, missing cases, and broken
compatibility pass as successful changes. Evidence must exercise meaningful promises and retain
independent expected results; green tests that reproduce the implementation's mistake offer weak
protection. Tests support Working without proving correctness for every input or environment.

"Working" means more than looking plausible. Compilation yesterday, a single green test long ago, or author confidence is weak assurance.

- Prefer fast, useful automated tests run **before and after** changes.
- Also learn from demos, experiments, monitoring, and real use.
- Without behavioural evidence, "refactoring" becomes wishful rewriting.
- If tests are missing or thin: characterise behaviour, find a seam, or make careful preliminary changes so important behaviour can be observed—especially under agentic change.

**Review implications:** Establish behavioral evidence first. Identify the concrete
regression consequence and distinguish missing evidence from demonstrated failure.
Use the priority indicators in `../SKILL.md`; missing tests alone do not establish
critical severity.

## 2. Unique — *as opposed to duplicated knowledge*

**SPOT (Single Point of Truth):** each piece of knowledge should have **one authoritative representation**. Prefer SPOT over dry "don't repeat text," because the hazard is repeated *truth*, not identical characters.

**Error invitation:** every independently maintained restatement is another place a rule change
must reach. An incomplete parallel edit produces divergent answers for what should be the same
decision. Establishing one owner removes that coordination requirement; a shared helper that
leaves copies of the policy in callers does not. Conversely, unifying independent rules can
make an intentional change to one silently alter another.

- Two identical values may be different facts that happen to match today—merging them would couple independent change.
- Duplication is often non-textual: the same rule as calculation, conditional, comment, config, UI list, and test fixture.
- Example: payment methods as enum + UI list + config strings + validation branches + serialisation maps + fixtures—different text, same knowledge.
- Ask: would these have to change together because they express the same fact or rule? If yes, one authoritative home; derive the rest.
- Distributed semantics can hide duplicated algorithms behind different syntax or local idioms.
  Trace the rule across owners and callers: independently patched copies can diverge into real
  behavioral errors. Consolidating that knowledge can improve Simple, Clear, Unique, and Developed.
- Independent behavioral expectations are evidence about a rule, not a second
  executable policy owner. Keep hand-worked examples and counterexamples independent
  of production calculations and policy tables so tests can disagree with defects.
  Share incidental fixture setup when useful; do not derive the expected answer
  from the implementation being checked.
- Heuristics: version history of co-change; text/dupe detectors (with known limits).

**Review implications:** Trace the parallel maintenance obligation and the consequences of a missed update. Distinguish shared knowledge from coincidentally similar text.

## 3. Simple — *as opposed to complicated*

Simple is a **structural** property: the fewest **operators**, **operands**, and **execution paths**
overall for the required behaviour. Compare designs at the same scope across the affected system,
including existing code and callers, rather than counting only changed lines or a newly extracted body.

**Error invitation:** extra decisions and interacting state make it easier to overlook a path,
misread an ordering constraint, or fix one case while breaking another. Reducing the necessary
machinery reduces those opportunities. Moving branches into helpers may improve Clear without
reducing total complication; compact syntax can still hide many interacting paths.

- Not familiarity, fashion, or "only elementary features." Those may aid Clear or Coherent; Simple is literal machinery count.
- A long procedural familiar solution can still be high in operands/ops/paths.
- Adding another `if` or nested loop may be the smallest patch while increasing overall
  complication. Repeated small patches can accumulate into a substantially worse design.
- Tables can replace long conditional chains (one lookup vs many decision paths).
- Collections replace `item1`/`item2`/`item3` coordination.
- Named state replaces boolean soup and invalid-combination logic.
- Named types replace primitive clusters passed and manipulated together.
- Extracting a function may simplify **local** structure without reducing overall ops/paths—still useful locally; judge overall honestly.
- Compare the structure a pattern introduces with the decisions, coordination, and primitive
  representations it replaces across the affected code. A named pattern can greatly simplify a
  poor incumbent design. Structural reduction informs Simple; the overall decision balances all
  peer virtues, so a gain in Clear, Easy, Developed, or Coherent can justify added structure.
- Account for the incumbent's mechanism before interpreting a count change. Trace how both
  designs handle the same information and responsibility: constructing a coherent owner can replace
  parameter forwarding, flags, dictionaries, partials, lambdas, and a runner's interpretation of
  their combinations. Explain even net syntax deltas; they do not count new responsibilities.
  Gathering that varied coordination under one owner can improve Simple as well as Developed,
  Unique, and Coherent. Credit the mechanism eliminated, trace the resulting responsibilities,
  and distinguish consolidation from a wrapper that leaves the old coordination intact.

**Review implications:** Count operators, operands, paths—make measurable claims about the resulting design and explain the interactions they require. Compare the incumbent and alternative at the same scope; fewer changed lines, fewer classes, or familiar syntax do not establish simplicity.

## 4. Clear — *as opposed to puzzling*

Clear code communicates with its **intended readers**. Maintainers are the real audience. Code is always clear to the author at write time; the virtue is clarity for **non-authors** in that audience—not imaginary beginners who know nothing of language, domain, or system.

**Error invitation:** a misleading name or hidden assumption gives a maintainer a credible but
incorrect model. They may invert a condition, use the wrong unit, or remove a safeguard they
mistake for redundancy. Judge improvement by what the audience can correctly infer, including
side effects, failures, and contract limits—not by whether a name sounds pleasant.

- Clarity is contextual and **subjective to the group**.
- Idioms, domain terms, and local conventions reduce surprise.
- Agents are often good at following local patterns—use that.
- Clarity is more than restating mechanics in comments; better names/representations say *why* and *how it belongs*.

**Review implications:** Name clarity findings as subjective but argue from audience and idioms. Show the plausible false interpretation and what a maintainer might do because of it.

## 5. Easy — *as opposed to difficult to change*

Easy is about **change**, not reading. Understandable code can still make an ordinary change hard.

**Error invitation:** a change requiring scattered edits, elaborate setup, or knowledge of private
decisions invites missed updates and collateral regressions. Trace a concrete likely change:
what must be discovered, coordinated, and checked? Localizing its decision can remove failure
opportunities even when each existing function is individually readable. Easy is relative to
that change and the people, tools, and system doing it.

- Best moment to tend Easy: **just before** a known feature change—refactor so the change fits, then make the change (Beck). That is not speculative futures.
- Speculative extension points for features that never arrive add structure without benefit and may block the real future.
- Tables make "one more case" a row, not surgery on control flow.
- Named/extracted policies and constants give change a home (e.g. limit `3` scattered vs one policy).
- Dead branches and leftover feature flags force reasoning about decisions that no longer exist.
- Co-change history, recurring repair commits, and scatter are evidence of awkward homes/boundaries.

Improvements to Easy often improve Simple, Brief, Unique, Clear, or Coherent at the same time.

**Review implications:** Ask what change is imminent, how often it occurs, and how far its edits propagate. Prefer evidence-backed prep over speculative architecture.

<a id="developed"></a>
## 6. Developed — *as opposed to primitive*

Programs start from language primitives. As understanding grows, the program should grow **concepts of its own**.

Types consolidate knowledge that primitive representations leave implicit: which values belong
together, what they mean, which operations are valid, and where rules belong. A type declaration
is not an inherent cost or burden. Credit the scattered information, duplication, coordination,
and opportunities for misuse it removes. Charge added complexity only when a concrete new
obligation is demonstrated, such as a conversion protocol or lifecycle dependency. Count the
obligation itself; neither the number of types nor their construction establishes one.

**Error invitation:** interchangeable representations admit operations that the domain forbids.
In `check_status(clientId: int, orderId: int, timestamp: int)`, swapping arguments is still
type-correct. Distinct `ClientId`, `OrderId`, and `Instant` types can reject those swaps when
the language and checker enforce their distinction. A mere alias for `int` may not. A parameter
record or named arguments can improve call-site clarity while still allowing wrong primitive
values to enter its fields. A developed representation should remove the actual ambiguity.

Own construction, units, invariants, and permitted operations at appropriate boundaries. A
`Money` value can prevent cross-currency arithmetic; a state model can exclude impossible flag
combinations. These protections require effective validation and encapsulation, not just class
names. Dynamic languages can use distinct wrappers and boundary checks; static types still
need runtime validation for external inputs. Preserve accepted behavior during refactoring;
rejecting previously accepted inputs is a separately justified contract change. Domain types
cannot by themselves prove that an order belongs to a client: that relationship needs its own
enforced rule. Developed includes functions, modules, collections, and tables that own concepts,
as well as use of a type system.

Type safety prevents whole classes of errors by excluding invalid programs or states. That is
a design gain even when no existing test demonstrates a bug: callers no longer need to remember
the distinction or repeatedly test combinations the representation makes impossible. Tests still
check behavior and boundary validation; credit the prevention separately from test coverage.

- Prefer developed concepts that own rules and behavior over repeatedly reconstructing those
  concepts through primitives, flags, loops, and conditionals throughout the system.
- Variables that travel together in args, loops, and branches often hide an undeclared type.
- Functions that only operate on that group are candidate operations of the type.
- Goal is not "classes for classes' sake"—it is representing a concept the program already repeatedly assembles.
- A better type often shortens arg lists, homes operations, speaks domain language, and reduces mishandling—improving Unique, Simple, Clear, Easy, Brief, and Coherent together.
- When a concept keeps reassembling itself, the program is asking for a name.

**Review implications:** Point at the primitive cluster, name the type/home, and identify the rules gathered and errors excluded. Credit the resulting SPOT gain when knowledge is consolidated.

## 7. Brief — *as opposed to chatty / low signal*

Brief means high **signal-to-noise** for the same behaviour and information—not fewest characters, not code golf.

**Error invitation:** repetitive plumbing consumes attention and conceals the one line that
differs or the check that is missing. Removing noise makes those details easier to notice.
Deleting explanatory names, explicit effects, or useful intermediate results can instead hide
the information needed to avoid mistakes. Brevity earns its value through retained signal.

- Cryptic short code fails Clear/Easy and is not a win.
- Denser idioms (filter, comprehension, map) can replace loops/collectors and be *easier* to grasp at a glance.
- Small functions replace repeated explanation; better representations delete whole categories of plumbing.
- Do not discount Brief or confuse it with golf.

**Review implications:** Show what consequential information the noise conceals. Over-terse cleverness is a **clarity** defect. Prefer representation that removes noise without hiding information.

## 8. Coherent — *as opposed to contradictory dialects*

**Coherence** is how far concepts, vocabulary, abstractions, architecture, patterns, and representations **reinforce** one another.

**Error invitation:** maintainers reuse what they learned elsewhere. If the same status, unit,
name, or operation follows conflicting conventions, that useful transfer becomes a trap: a
caller may assume the wrong failure behavior or state meaning. Reinforce shared semantics and
make necessary translations explicit. Separate bounded contexts can legitimately use different
models; forcing them together can introduce rather than remove errors.

- In a coherent system, learning compounds: understanding one part helps elsewhere.
- Names stay consistent; similar relationships use similar forms; new work strengthens the system's language rather than inventing a local dialect.
- Close partner of Developed: enum vs strings vs subclasses vs flag clusters for "the same" concept may be four dialects—or legitimately different models. Compare meanings/boundaries before forcing unity.
- Flags may be unnamed state; primitive groups unnamed concepts; long conditionals knowledge better as table, rules, map, graph, or state machine.
- Coherence is **not** "everything looks the same." One forced pattern can be consistent and still make little sense.
- Before adding abstraction: how does this system already express similar ideas? Extend the language or invent another way to say the same thing?

**Review implications:** Identify the conflicting meaning or convention and the false assumption it invites across consumers. Prefer reinforcing existing good language over novel local styles.

---

## Comments and the virtues

Comments are not executable. They can prime readers for hard algorithms, constraints, workarounds, or rationale the language cannot carry—and they can hide design problems.

Three rules:

1. Comments are for things that **cannot** be expressed in code.
2. Comments that **restate** the code must be deleted.
3. If a comment says what the code could say, **change the code** so the comment is redundant, then delete it.

Moving comment knowledge into names/types/functions improves Unique, Clear, Simple, Developed, Brief, Coherent, and sometimes Easy. Do **not** strip comments from difficult code before improving representation—that leaves the same difficulty with less help. Temporary learning comments can guide refactoring, then go.

---

## From virtues to refactoring (review + change)

1. Treat smells, metrics, awkward changes, and surprising search hits as **reasons to investigate**, not orders.
2. Start from code involved in the **real** change. Search names/terms; find constants, enums, branches, structures, tests; look for traveling values; learn local vocabulary; use history when helpful.
3. Inspect comments (restate? obsolete? promotable to code? indispensable rationale? temporary scaffolding?).
4. Ask whether the concept has **one owner**. Prefer the smallest representation that gives it one.
5. Separate observation / inference / proposed action. State the error invitation, the virtues
   under pressure, and how a candidate removes that opportunity. Consult the
   [smell catalog](smell-catalog.md) for conditional alternatives; a smell name alone is no verdict.
6. Small behaviour-preserving steps; tests green; structural and behavioural steps separately verifiable. At each step, name the virtue gain, possible loss, and behavioral protection. Use `atomic-commit` for commit boundaries. Strengthen safety evidence before broad refactoring.
7. Re-evaluate with the improvement test. If not better overall—revert.

---

## Using the virtues in a review

- Confirm **Working** first; then evaluate the seven peers **together**.
- Tag each finding with the virtue(s) under pressure.
- For objective virtues, make evidence-backed claims (counts, clusters, co-change, competing representations).
- For Clear and Easy, say they are subjective and argue from audience, idioms, and the actual change.
- Prefer findings that point to a **representation** improvement affecting multiple virtues.
- The virtues describe goodness; they complement SOLID and the 4 Rules of Simple Design (see `architecture.md`)—they do not replace them.

## Further reading (selected)

- Ottinger & Langr — How Virtuous Is Your Code? (original seven)
- Ottinger — 7 Code Virtues Explained; Time for an 8th Virtue: Coherence
- Sciamanna & Ottinger — SPOT and Coincidental Duplication
- Ottinger — Simple v. Complicated; Rethinking Readability; Meaningful Names Revisited
- Fowler — Refactoring; Feathers — Working Effectively with Legacy Code
