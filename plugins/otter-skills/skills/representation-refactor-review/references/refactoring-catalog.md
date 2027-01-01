# Refactoring moves, recipes, and virtue effects

Use the [smell catalog](smell-catalog.md) to investigate symptoms and choose conditional
remedies. This companion indexes named moves, including opposing moves: neither extracting
nor inlining is intrinsically better. The same refactoring can solve one problem and create
another. The virtues and error mechanisms below are this project's analysis of the moves,
not classifications attributed to their original authors.

Researched 2026-12-30. `R` entries use the names and aliases in
[Fowler's online catalog](https://refactoring.com/catalog/), covering its second-edition moves.
`K` entries select additional vocabulary from Kerievsky's *Refactoring to Patterns*, as listed
in the [Industrial Logic guide](https://www.industriallogic.com/img/blog/2005/09/smellstorefactorings.pdf).
`G` entries preserve additional first-edition vocabulary linked from Refactoring.Guru.
`E` entries connect delivery and evolution recipes to the refactorings that support them;
their detailed mechanics remain in the owning skill.
This is a working index of moves and decisions, not a reproduction of their published mechanics
or a complete catalog of every historical refactoring. External links lead to the source
descriptions; local explanations and tradeoffs are original synthesis.

## Protect behavior and assess each intermediate state

**Working applies to every row.** Before moving a rule, establish evidence for its existing
contract. Protect observable results, effects and ordering, exceptions, identity, equality,
serialization, lifecycle, concurrency, and supported APIs as relevant. A rename can change a
public protocol; an extraction can change evaluation time; replacing references with values can
change aliasing. Use the `legacy-code-safety` workflow when behavior is not yet observable.

Follow the [virtue-to-refactoring guidance](virtues.md#from-virtues-to-refactoring-review--change)
for choosing and assessing each step. Keep independent test expectations. Added validation or
a different error protocol needs separate behavioral justification.

The **Gain / risk** column names potential peer effects; it is neither a guarantee nor a ranking.
Read `Clear` relative to the audience and `Easy` relative to a concrete change. A smaller body
does not prove a simpler system. Count the incumbent coordination removed as well as added
participants. For pattern moves, also use [pattern evaluation](pattern-evaluation.md).

## Discover moves from virtue pressure

| Pressure and error invitation | Useful starting families |
| --- | --- |
| Unique: parallel edits diverge | [R01](#r01), [R18](#r18), [R20](#r20), [R28](#r28), [R38](#r38), [K08](#k08) |
| Simple: missed paths and interactions | [R15](#r15), [R32](#r32), [R37](#r37), [R47](#r47), [R50](#r50), [R60](#r60) |
| Clear: plausible misinterpretation | [R03](#r03), [R05](#r05), [R06](#r06), [R07](#r07), [R31](#r31), [R36](#r36) |
| Easy: omitted edits and collateral changes | [R14](#r14), [R18](#r18), [R19](#r19), [R23](#r23), [R45](#r45), [K01](#k01) |
| Developed: invalid combinations and operations | [R09](#r09), [R11](#r11), [R13](#r13), [R16](#r16), [R35](#r35), [K03](#k03) |
| Brief: important details disappear in noise | [R02](#r02), [R04](#r04), [R25](#r25), [R46](#r46), [R50](#r50), [R66](#r66) |
| Coherent: assumptions transfer incorrectly | [R05](#r05), [R34](#r34), [R59](#r59), [K01](#k01), [K10](#k10), [G03](#g03) |

These are entry points, not prescriptions. The smell entries provide concrete conditions and
counterevidence. Search an ID across the two catalogs to find its incoming smell relationships;
some catalog moves are included as supporting or inverse steps without a dedicated smell link.

## Fowler vocabulary: functions, data, and ownership

| ID / source name and aliases | Move and fit | Gain / risk to check |
| --- | --- | --- |
| <a id="r01"></a>R01 [Extract Function](https://refactoring.com/catalog/extractFunction.html) (Extract Method) | Give coherent work a callable name; gather shared logic only when meaning agrees. | Clear, Unique, Brief; indirection and primitive forwarding can cost Simple. Preserve captured values and evaluation order. |
| <a id="r02"></a>R02 [Inline Function](https://refactoring.com/catalog/inlineFunction.html) (Inline Method) | Replace calls when the body expresses intent better than a needless boundary. | Simple, Brief; can lose Clear or duplicate knowledge. Preserve argument evaluation and dispatch. |
| <a id="r03"></a>R03 [Extract Variable](https://refactoring.com/catalog/extractVariable.html) (Introduce Explaining Variable) | Name a meaningful subexpression. | Clear; an eager binding can alter effects, timing, or snapshot semantics. A name does not reduce path count. |
| <a id="r04"></a>R04 [Inline Variable](https://refactoring.com/catalog/inlineVariable.html) (Inline Temp) | Remove a binding whose name adds no meaning. | Brief, Clear; repeated evaluation can alter behavior or hide a useful concept. |
| <a id="r05"></a>R05 [Change Function Declaration](https://refactoring.com/catalog/changeFunctionDeclaration.html) (Rename Function/Method, Change Signature, Add/Remove Parameter) | Make the operation and necessary inputs explicit; migrate supported callers. | Clear, Coherent, Easy; public names, parameter positions, defaults, and named calls may be contracts. |
| <a id="r06"></a>R06 [Rename Variable](https://refactoring.com/catalog/renameVariable.html) | Express the value's role for its scope and audience. | Clear, Coherent; shadowing, reflective access, or exported bindings require care. |
| <a id="r07"></a>R07 [Rename Field](https://refactoring.com/catalog/renameField.html) | Align a stored concept with its meaning. | Clear, Coherent; persisted and serialized field names may need compatibility translation. |
| <a id="r08"></a>R08 [Encapsulate Variable](https://refactoring.com/catalog/encapsulateVariable.html) (Encapsulate Field, Self-Encapsulate Field) | Route access through an owner so reads and writes can be understood and controlled. | Developed, Easy; accessors that leak mutable aliases retain the error invitation. |
| <a id="r09"></a>R09 [Encapsulate Record](https://refactoring.com/catalog/encapsulateRecord.html) (Replace Record with Data Class) | Give structured data named access and ownership of its representation. | Developed, Clear, Easy; credit consolidated knowledge and protected distinctions. Identify caller coordination that remains exposed. Preserve formats and missing-field behavior. |
| <a id="r10"></a>R10 [Encapsulate Collection](https://refactoring.com/catalog/encapsulateCollection.html) | Control collection mutations and exposure of internals. | Developed, Unique; check aliasing, iteration order, copying costs, and whether elements still leak mutable state. |
| <a id="r11"></a>R11 [Introduce Parameter Object](https://refactoring.com/catalog/introduceParameterObject.html) | Represent inputs that form an evidenced concept, with a coherent construction boundary. | Developed, Clear, Easy; a miscellaneous context bag hides dependencies, and primitive fields may still accept swapped values. |
| <a id="r12"></a>R12 [Preserve Whole Object](https://refactoring.com/catalog/preserveWholeObject.html) | Pass an existing coherent value instead of repeatedly unpacking related parts. | Brief, Developed; passing a mutable entity can widen coupling or replace snapshot reads with later reads. |
| <a id="r13"></a>R13 [Replace Primitive with Object](https://refactoring.com/catalog/replacePrimitiveWithObject.html) (Replace Data Value with Object, Replace Type Code with Class) | Distinguish domain meanings and give relevant operations and invariants an owner. | Developed, Unique, Clear; enforce distinctions rather than relying on aliases. Preserve conversions, equality, and accepted values. |
| <a id="r14"></a>R14 [Extract Class](https://refactoring.com/catalog/extractClass.html) | Move a meaningful responsibility and its state to a coherent owner. | Developed, Easy, Coherent; splitting a shared invariant adds coordination. Use class-boundary evidence. |
| <a id="r15"></a>R15 [Inline Class](https://refactoring.com/catalog/inlineClass.html) | Absorb a participant that no longer earns its boundary. | Simple, Brief; do not erase a valuable type distinction, lifecycle, or hidden decision. |
| <a id="r16"></a>R16 [Combine Functions into Class](https://refactoring.com/catalog/combineFunctionsIntoClass.html) | Gather operations that share a meaningful data context and role. | Developed, Unique, Brief; broad mutable ownership can introduce temporal coupling. |
| <a id="r17"></a>R17 [Combine Functions into Transform](https://refactoring.com/catalog/combineFunctionsIntoTransform.html) | Compute related derived information in one deliberate transformation. | Unique, Coherent, Brief; distinguish a snapshot from live data and avoid independently mutable derived truth. |
| <a id="r18"></a>R18 [Move Function](https://refactoring.com/catalog/moveFunction.html) (Move Method) | Place behavior with the knowledge and change responsibility it needs. | Easy, Unique, Developed; avoid reversing a useful dependency or importing consumer-specific policy. |
| <a id="r19"></a>R19 [Move Field](https://refactoring.com/catalog/moveField.html) | Place state with the owner of its meaning and lifecycle. | Developed, Easy; check identity, persistence, synchronization, and interactions with existing methods. |
| <a id="r20"></a>R20 [Move Statements into Function](https://refactoring.com/catalog/moveStatementsIntoFunction.html) | Gather work that callers always perform as part of one operation. | Unique, Brief; verify it belongs to every supported caller and preserve ordering. |
| <a id="r21"></a>R21 [Move Statements to Callers](https://refactoring.com/catalog/moveStatementsToCallers.html) | Separate caller-specific work from a common operation. | Coherent, Easy; can create parallel maintenance or permit callers to omit required steps. |
| <a id="r22"></a>R22 [Slide Statements](https://refactoring.com/catalog/slideStatements.html) (Consolidate Duplicate Conditional Fragments) | Bring related work together or remove common work from branches, when dependencies allow. | Clear, Unique, Brief; reordering effects, short-circuit evaluation, or failures changes behavior. |
| <a id="r23"></a>R23 [Split Phase](https://refactoring.com/catalog/splitPhase.html) | Separate distinct stages using an explicit intermediate result. | Clear, Developed, Easy; extra state and sequencing may cost Simple. Preserve timing, validation, and error precedence. |
| <a id="r24"></a>R24 [Split Loop](https://refactoring.com/catalog/splitLoop.html) | Separate independent traversals to expose their different purposes. | Clear, Easy; extra traversals may affect cost, input consumption, or effect order. |
| <a id="r25"></a>R25 [Replace Loop with Pipeline](https://refactoring.com/catalog/replaceLoopWithPipeline.html) | Express selection and transformation through a familiar collection protocol. | Clear, Brief; preserve early exit, laziness, intermediate allocations, and exception timing. |
| <a id="r26"></a>R26 [Split Variable](https://refactoring.com/catalog/splitVariable.html) (Split Temp, Remove Assignments to Parameters) | Give independent roles separate bindings. | Clear, Developed; distinguish legitimate accumulators and preserve aliasing and captured values. |
| <a id="r27"></a>R27 [Return Modified Value](https://refactoring.com/catalog/returnModifiedValue.html) | Make an update explicit in an operation's result. | Clear, Developed; callers must retain the result, and shared identity or atomic update contracts may prevent substitution. |
| <a id="r28"></a>R28 [Replace Derived Variable with Query](https://refactoring.com/catalog/replaceDerivedVariableWithQuery.html) | Calculate from an authoritative source instead of maintaining another mutable answer. | Unique, Simple; preserve snapshot promises, precision, and required performance. |
| <a id="r29"></a>R29 [Replace Temp with Query](https://refactoring.com/catalog/replaceTempWithQuery.html) | Give a safely repeatable calculation a query home, often to support extraction. | Clear, Easy; re-reading mutable sources or repeating expensive/effectful work can be wrong. |
| <a id="r30"></a>R30 [Separate Query from Modifier](https://refactoring.com/catalog/separateQueryFromModifier.html) | Expose answering and changing as distinct promises when they need not be atomic. | Clear, Coherent; splitting an atomic read/update may create races or duplicate effects. |

## Fowler vocabulary: decisions, calls, and error protocols

| ID / source name and aliases | Move and fit | Gain / risk to check |
| --- | --- | --- |
| <a id="r31"></a>R31 [Decompose Conditional](https://refactoring.com/catalog/decomposeConditional.html) | Name the condition and meaningful actions. | Clear; extra calls need not reduce Simple. Preserve short-circuit and evaluation behavior. |
| <a id="r32"></a>R32 [Consolidate Conditional Expression](https://refactoring.com/catalog/consolidateConditionalExpression.html) | Combine conditions that genuinely select the same result. | Simple, Unique; check order, side effects, and cases that look alike but differ. |
| <a id="r33"></a>R33 [Replace Nested Conditional with Guard Clauses](https://refactoring.com/catalog/replaceNestedConditionalWithGuardClauses.html) | Separate exceptional exits from the normal path. | Clear; nesting reduction need not reduce paths. Check cleanup, finalization, and exit order. |
| <a id="r34"></a>R34 [Replace Conditional with Polymorphism](https://refactoring.com/catalog/replaceConditionalWithPolymorphism.html) | Put variant-specific behavior behind a meaningful common promise. | Developed, Unique, Easy; include selection/construction costs and avoid duplicating dispatch elsewhere. |
| <a id="r35"></a>R35 [Introduce Special Case](https://refactoring.com/catalog/introduceSpecialCase.html) (Introduce Null Object) | Own a case with defined behavior that otherwise recurs in callers. | Unique, Developed, Simple; a silent fallback must not replace a required failure. |
| <a id="r36"></a>R36 [Remove Flag Argument](https://refactoring.com/catalog/removeFlagArgument.html) (Replace Parameter with Explicit Methods) | Name different operations instead of making callers encode the choice. | Clear, Developed; keep real Boolean data and preserve all supported selector behavior. |
| <a id="r37"></a>R37 [Replace Control Flag with Break](https://refactoring.com/catalog/replaceControlFlagWithBreak.html) (Remove Control Flag) | Express an exit directly instead of maintaining redundant control state. | Simple, Brief; check nested-loop targets, final processing, and cleanup. |
| <a id="r38"></a>R38 [Parameterize Function](https://refactoring.com/catalog/parameterizeFunction.html) (Parameterize Method) | Share one algorithm whose differences are legitimate input values. | Unique, Brief; selector parameters that hide different responsibilities can recreate flag arguments. |
| <a id="r39"></a>R39 [Replace Parameter with Query](https://refactoring.com/catalog/replaceParameterWithQuery.html) (Replace Parameter with Method) | Derive an input from an already appropriate, stable dependency. | Brief, Unique; can hide coupling, change snapshot time, or add I/O. |
| <a id="r40"></a>R40 [Replace Query with Parameter](https://refactoring.com/catalog/replaceQueryWithParameter.html) | Let callers supply a value when the existing hidden dependency is inappropriate. | Clear, Easy; introduces caller coordination and may expose inconsistent snapshots. |
| <a id="r41"></a>R41 [Remove Setting Method](https://refactoring.com/catalog/removeSettingMethod.html) | Close a mutation route not required by the supported contract. | Developed, Simple; check hydration, serialization, external callers, and remaining aliases. |
| <a id="r42"></a>R42 [Replace Constructor with Factory Function](https://refactoring.com/catalog/replaceConstructorWithFactoryFunction.html) (Replace Constructor with Factory Method) | Name or control creation without exposing a particular constructor. | Clear, Developed; preserve identity, allocation, failure, and lifecycle guarantees. |
| <a id="r43"></a>R43 [Replace Function with Command](https://refactoring.com/catalog/replaceFunctionWithCommand.html) (Replace Method with Method Object) | Give an operation useful owned context, state, or an execution role. | Developed, Easy; count primitive forwarding and coordination removed, and new lifecycle machinery added. |
| <a id="r44"></a>R44 [Replace Command with Function](https://refactoring.com/catalog/replaceCommandWithFunction.html) | Simplify an operation object that adds no useful ownership or lifecycle. | Simple, Brief; do not discard real queuing, retry, identity, or state requirements. |
| <a id="r45"></a>R45 [Hide Delegate](https://refactoring.com/catalog/hideDelegate.html) | Offer a stable operation so a client need not navigate internals. | Easy, Developed; forwarding every member can create a middle man without hiding a decision. |
| <a id="r46"></a>R46 [Remove Middle Man](https://refactoring.com/catalog/removeMiddleMan.html) | Let clients use a suitable collaborator when the forwarding boundary adds no role. | Brief, Simple; exposing implementation dependencies may reduce Easy and Coherent. |
| <a id="r47"></a>R47 [Substitute Algorithm](https://refactoring.com/catalog/substituteAlgorithm.html) | Replace a calculation with a demonstrably equivalent, better-fitting one. | Simple, Clear; challenge boundaries, numeric precision, failures, ordering, and cost. |
| <a id="r48"></a>R48 [Replace Magic Literal](https://refactoring.com/catalog/replaceMagicLiteral.html) (Replace Magic Number with Symbolic Constant) | Name a domain fact or conventional value whose meaning matters. | Clear, Unique; identical literals may be independent facts. Naming alone does not enforce units or policy. |
| <a id="r49"></a>R49 [Introduce Assertion](https://refactoring.com/catalog/introduceAssertion.html) | Expose an already required internal invariant using suitable assertion semantics. | Clear, Developed; assertions may be disabled and are not external-input validation. New observable failures require separate justification. |
| <a id="r50"></a>R50 [Remove Dead Code](https://refactoring.com/catalog/removeDeadCode.html) | Delete code demonstrated to have no supported use. | Brief, Simple, Coherent; inspect dynamic entry points, external clients, configuration, and effects before declaring it dead. |
| <a id="r51"></a>R51 [Replace Error Code with Exception](https://refactoring.com/catalog/replaceErrorCodeWithException.html) | Express a failure through an exception protocol when that protocol is appropriate. | Clear, Developed; changes to public error behavior are separate contract work unless adapters preserve the old promise. |
| <a id="r52"></a>R52 [Replace Exception with Precheck](https://refactoring.com/catalog/replaceExceptionWithPrecheck.html) (Replace Exception with Test) | Handle a predictably detectable condition explicitly. | Clear; a precheck may race with use, duplicate policy, or fail to cover the real exception. Preserve supported failure semantics. |

## Fowler vocabulary: identity and inheritance

| ID / source name and aliases | Move and fit | Gain / risk to check |
| --- | --- | --- |
| <a id="r53"></a>R53 [Change Reference to Value](https://refactoring.com/catalog/changeReferenceToValue.html) | Use value semantics where shared mutable identity is unnecessary. | Simple, Developed; check equality, aliasing, persistence, and copy behavior. |
| <a id="r54"></a>R54 [Change Value to Reference](https://refactoring.com/catalog/changeValueToReference.html) | Give an entity one shared identity when independent copies misrepresent it. | Unique, Developed; shared mutation, lookup, and lifecycle add coordination. |
| <a id="r55"></a>R55 [Replace Type Code with Subclasses](https://refactoring.com/catalog/replaceTypeCodeWithSubclasses.html) (Extract Subclass; catalog also cross-references State/Strategy) | Represent meaningful variant behavior through types when the variation fits. | Developed, Easy; mutable classification or independent dimensions may need delegation instead. |
| <a id="r56"></a>R56 [Replace Subclass with Delegate](https://refactoring.com/catalog/replaceSubclassWithDelegate.html) | Compose a role that should not be fixed by inheritance. | Easy, Developed; construction, identity, and forwarding may add machinery. Preserve subtype-facing contracts where supported. |
| <a id="r57"></a>R57 [Replace Superclass with Delegate](https://refactoring.com/catalog/replaceSuperclassWithDelegate.html) (Replace Inheritance with Delegation) | Reuse behavior without advertising an inappropriate base promise. | Coherent, Developed; external base-typed consumers may require a migration boundary. |
| <a id="r58"></a>R58 [Remove Subclass](https://refactoring.com/catalog/removeSubclass.html) (Replace Subclass with Fields) | Represent a distinction that needs data rather than a separate behavior type. | Simple, Brief; flags that spread dispatch back into callers can undo the gain. |
| <a id="r59"></a>R59 [Extract Superclass](https://refactoring.com/catalog/extractSuperclass.html) | Give genuinely common behavior and promises a shared base. | Unique, Coherent; textual similarity alone does not establish substitutability or shared change. |
| <a id="r60"></a>R60 [Collapse Hierarchy](https://refactoring.com/catalog/collapseHierarchy.html) | Merge levels whose distinctions no longer carry meaning. | Simple, Brief; check public type identity, reflection, construction, and method resolution. |
| <a id="r61"></a>R61 [Pull Up Method](https://refactoring.com/catalog/pullUpMethod.html) | Gather behavior that belongs to every relevant subtype. | Unique, Coherent; preserve dispatch and subtype-specific preconditions. |
| <a id="r62"></a>R62 [Pull Up Field](https://refactoring.com/catalog/pullUpField.html) | Share state with genuinely common meaning across variants. | Unique, Developed; equal field names can conceal different invariants or persistence semantics. |
| <a id="r63"></a>R63 [Pull Up Constructor Body](https://refactoring.com/catalog/pullUpConstructorBody.html) | Gather common initialization under a valid shared construction protocol. | Unique, Brief; initialization order and virtual calls during construction can change behavior. |
| <a id="r64"></a>R64 [Push Down Method](https://refactoring.com/catalog/pushDownMethod.html) | Place specialized behavior only in the variants to which it belongs. | Developed, Coherent; check base callers and avoid duplicating shared policy. |
| <a id="r65"></a>R65 [Push Down Field](https://refactoring.com/catalog/pushDownField.html) | Keep specialized state out of variants that do not need it. | Developed, Clear; preserve serialization, access routes, and shared invariants. |
| <a id="r66"></a>R66 [Replace Inline Code with Function Call](https://refactoring.com/catalog/replaceInlineCodeWithFunctionCall.html) | Use a suitable existing operation instead of reimplementing its contract locally. | Unique, Brief; verify equivalent edge cases, effects, dependency, and failure behavior. |

## Selected Kerievsky vocabulary

The names and selected smell relationships come from the Industrial Logic guide; the fit and
virtue reasoning here are local synthesis. These are pattern-oriented moves, often composed
from smaller extractions, moves, and caller migrations. They are not single atomic rewrites.
Consult the source for the named technique and evaluate the actual design before choosing it.

| ID / name | Move and fit | Gain / risk to check |
| --- | --- | --- |
| <a id="k01"></a>K01 Unify Interfaces with Adapter | Translate genuinely equivalent roles into a usable common contract. | Coherent, Easy; an adapter can conceal semantic mismatches or add forwarding while retaining duplicate policy. |
| <a id="k02"></a>K02 Replace Conditional Logic with Strategy | Own interchangeable policy behavior behind an explicit role. | Developed, Easy, Unique; account for strategy selection, dependencies, and construction as well as branches removed. |
| <a id="k03"></a>K03 Replace State-Altering Conditionals with State | Own lifecycle-dependent behavior and transitions. | Developed, Simple, Coherent; prevent invalid transitions and check history, failure, and restoration behavior. |
| <a id="k04"></a>K04 Move Embellishment to Decorator | Compose optional behavior around a stable base role. | Unique, Developed, Easy; order, identity, effects, and interactions between decorations remain real obligations. |
| <a id="k05"></a>K05 Replace Conditional Dispatcher with Command | Give dispatched requests meaningful executable owners. | Developed, Unique, Easy; selection tables, construction, serialization, and execution context must be accounted for. |
| <a id="k06"></a>K06 Replace Implicit Language with Interpreter | Represent an evidenced compositional language explicitly. | Developed, Coherent; parsing, precedence, validation, and execution machinery may outweigh a small finite solution. |
| <a id="k07"></a>K07 Replace One/Many Distinctions with Composite | Give individual and composite values an appropriate shared behavior. | Simple, Developed, Unique; preserve order and leaf/group semantics rather than forcing false uniformity. |
| <a id="k08"></a>K08 Move Creation Knowledge to Factory | Gather a dispersed construction decision under one owner. | Unique, Easy, Developed; an all-knowing factory can become a new source of coupling or preserve parallel selection rules. |
| <a id="k09"></a>K09 Encapsulate Classes with Factory | Expose creation promises while hiding implementation participants. | Developed, Easy; respect supported direct construction, extension, and lifecycle contracts. |
| <a id="k10"></a>K10 Compose Method | Arrange a method around coherent work at a consistent abstraction level. | Clear, Coherent; helpers that merely relocate mechanics may add navigation without reducing complexity. |
| <a id="k11"></a>K11 Chain Constructors | Route common initialization through a coherent construction path. | Unique, Brief; preserve defaults, validation, side-effect order, and construction guarantees. |
| <a id="k12"></a>K12 Inline Singleton | Remove an unnecessary globally constrained access mechanism. | Simple, Easy, Developed; verify whether uniqueness and shared identity are actually required. Removing the accessor alone does not localize state. |

## Additional first-edition vocabulary

| ID / source name | Move and fit | Gain / risk to check |
| --- | --- | --- |
| <a id="g01"></a>G01 [Introduce Foreign Method](https://refactoring.guru/introduce-foreign-method) | Give a missing library operation one local home without changing the library. | Unique, Coherent; avoid proliferating extensions with conflicting meanings. |
| <a id="g02"></a>G02 [Introduce Local Extension](https://refactoring.guru/introduce-local-extension) | Wrap or extend a library value with a coherent set of missing operations. | Developed, Easy; check delegation, equality, conversions, version assumptions, and inherited promises. |
| <a id="g03"></a>G03 [Extract Interface](https://refactoring.guru/extract-interface) | Express a real client role with its required promises. | Clear, Developed, Easy; a declaration alone does not hide a decision or reduce consumer knowledge. |
| <a id="g04"></a>G04 [Form Template Method](https://refactoring.guru/form-template-method) | Share a genuine algorithm skeleton while keeping appropriate variant steps. | Unique, Coherent; inherited hooks can create ordering constraints or couple independent algorithms. |
| <a id="g05"></a>G05 [Replace Array with Object](https://refactoring.guru/replace-array-with-object) | Replace positional record fields with named structure; addresses [S41](smell-catalog.md#s41) and positional levels within [S40](smell-catalog.md#s40). Related to [R09](#r09); ordinary collections remain collections. | Developed, Clear, Easy; preserve slot meanings, construction order, external formats, equality, and supported unpacking. Named fields alone may still accept swapped same-typed construction values. |

## Delivery and evolution recipes

These recipes sequence delivery and may intentionally extend capability. Refactoring steps
within them preserve existing behavior; admitting a new case is an explicit behavior addition.

<a id="e01"></a>
### E01: Progressive Admission

- **Classification / owner:** delivery pattern with an application recipe, owned by
  `story-splitting-for-delivery`. Use its [canonical recipe and plan format](https://github.com/tottinge/otter-skills/blob/main/plugins/otter-skills/skills/story-splitting-for-delivery/references/progressive-admission.md)
  for mechanics, sequencing, and examples.
- **Use when:** a capability has multiple input shapes, messages, paths, or rules, and admitting
  them together would delay feedback or expose unfinished behavior.
- **Invariant:** shipped admissions keep working; cases not yet admitted receive the established
  rejection. Each slice remains independently demonstrable, testable, and potentially deployable.
- **Recipe shape:** establish the closed end-to-end path for a new capability, admit one useful
  case, demonstrate and test it, refactor while green, then choose the next admission from feedback.
  State both the newly admitted case and the still-rejected remainder after every slice.
- **Virtues / error protection:** **Working** protects admitted behavior and stable rejection;
  **Developed** makes supported cases explicit; **Unique / Coherent** favor one authoritative
  admission policy; **Simple / Easy** benefit from limiting interacting changes and obtaining
  feedback before widening. Each admission still needs design assessment; adding a case does
  not itself simplify the implementation.
- **Supporting refactorings:** [R33](#r33) can clarify an admission guard, [R23](#r23) can separate
  validation from processing, and [R13](#r13) can represent meaningful admitted variants.
  Use [K02](#k02) only when observed interchangeable policies justify Strategy. These are
  conditional choices, not a required implementation checklist.
- **Compatibility / misapplication:** a closed skeleton must not reject previously supported
  traffic. Preserve existing behavior during migration; distinguish migrating an implementation
  from admitting new capability. Component tasks are not admissions, and opening a guard before
  processing works defeats the protection. Reassess after each demonstration and stop or change
  direction when the evidence warrants it.

## Worked sequence: distinguish IDs without changing the query

Suppose `check_status(clientId: int, orderId: int, timestamp: int)` accepts the same primitives
for three different meanings. [S04](smell-catalog.md#s04) identifies an invitation to swapped
arguments; [S05](smell-catalog.md#s05) may also apply, but parameter count alone is no verdict.

1. Establish behavioral examples that distinguish client, order, and time, including deliberately
   different values. **Working:** preserve results, calls, and failures with independent expectations.
2. Use [R13](#r13) to introduce enforced `ClientId`, `OrderId`, and `Instant` distinctions at a
   suitable boundary, initially retaining existing acceptance and conversion behavior.
   **Developed / Clear:** prevent cross-role substitution; check the cost in conversions and noise
   (**Brief / Simple**). Verify that a swapped-role call is rejected by the relevant type checker
   or boundary mechanism, rather than merely trusting the spelling of the types.
3. Use [R05](#r05) to migrate the internal declaration and callers, preserving any supported
   primitive-facing API through a deliberate adapter. **Coherent / Easy:** one internal convention;
   **Unique risk:** temporary adapters must not become competing policy owners. Check compatibility.
4. Consider [R11](#r11) only if a status query is a meaningful concept with shared rules.
   **Developed / Brief:** a coherent query value may help; a bag that simply moves three integers
   leaves the original mistake possible. Retain the distinct argument types if that is the better design.
5. Re-run the behavioral evidence and compare the entire caller path. Do not claim the ID types
   prove ownership of the order by the client, validate all external values, or improve every
   virtue. Those are different rules and need their own evidence and owners.

Each step retains a reason tied to a virtue, a specific error mechanism, a tradeoff, and a
verification obligation. The smell supplies a question; the resulting design supplies the answer.
