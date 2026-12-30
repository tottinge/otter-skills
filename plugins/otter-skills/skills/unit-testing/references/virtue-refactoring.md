# Refactoring and affordable feedback

Refactor toward named virtues while green. Working is non-negotiable; Unique, Simple, Clear, Easy,
Developed, Brief, and Coherent are peers. Do not pursue fewer lines at the expense of behavior or
an understandable representation.

Use the [canonical virtue definitions and error mechanisms](../../representation-refactor-review/references/virtues.md)
to explain why a proposed improvement matters. A peer deficit can invite mistakes without
demonstrating a current bug. When choosing a structural move, consult the relevant
[smell entry](../../representation-refactor-review/references/smell-catalog.md) and its conditional
[refactoring candidates](../../representation-refactor-review/references/refactoring-catalog.md).
For each step name the error opportunity reduced, expected virtue gain, possible peer loss,
and behavioral evidence; assess the actual result while green. Catalog consultation need not
turn a routine local refactoring into a broad review.

The virtues assess the state of the system's internal design after each change, including affected
existing code and callers. Minimal Green is an implementation step; a small diff does not establish
a good stopping design. During Refactor, assess the resulting system against its prior state and
address creeping complication from added conditionals, nested loops, and distributed semantics.
Choose the more virtuous target design by evaluating the virtues together. Reach it through small
diffs, each leaving the system working and tested, and assess each intermediate design across the
peer virtues. A large cumulative diff is acceptable when it leads to the better overall design.

Keep the larger design and the next green refactoring in view together. Use or refine a model of
the affected concepts, responsibilities, invariants, and boundaries; consider whether a globally
simpler and more coherent structure would replace the incumbent machinery. Connect the next
small step to that target and use its feedback to revise the model. A local repair can be useful
without settling the architectural question. Routine green refactoring need not trigger a broad
study; use `representation-refactor-review` when the larger design requires investigation.

During Refactor, map the incumbent mechanisms for a responsibility to their replacement. Account
for the parameters, flags, adapters, forwarding, and decisions gathered or eliminated by a new
owner before treating its construction calls or attribute accesses as added complication. Compare
the complete mechanisms serving the same behavior; a wrapper retaining the old machinery is a
different result from replacing it with one developed concept.

Credit types for consolidated knowledge and prevented errors. Declarations and constructors are
not inherent costs; any claimed burden needs a concrete new obligation. Tests check behavior and
boundaries alongside these structural guarantees.

- **Unique / SPOT:** keep each fact or algorithm in one authoritative home; distinguish shared
  knowledge from coincidentally similar code before consolidating it.
- **Simple:** pursue the fewest operators, operands, and execution paths overall for the required
  behavior, including machinery outside the diff.
- **Clear:** make intent agree for multiple readers, independently of line count.
- **Easy:** make the likely next change local and understandable.
- **Developed:** give meaningful concepts and rules an owner instead of repeatedly assembling
  them through primitives, flags, loops, and conditionals.
- **Coherent:** align vocabulary and structure with the surrounding system.
- **Brief:** remove excess that adds no value, balanced against the other virtues.

After a green change, ask what was difficult: repeated searching, reconstructed intent, scattered
rules, hidden dependencies, or awkward setup. Give that knowledge a useful name, gather one rule
under one owner, make a dependency explicit, or preserve a surprising contract with a test. Assess
the maintenance work removed or introduced; do not manufacture cleanup.

Keep the coding suite fast enough to run after nearly every edit. Segregate slow tests and replace
slow broad tests of pure logic with microtests where that improves the boundary. Flaky tests destroy
trust; fix over-specification, shared state, time, services, or order dependence rather than
normalizing reruns.
