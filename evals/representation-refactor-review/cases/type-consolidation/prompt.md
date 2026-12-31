Compare the three implementations of the order operations in this repository.
The public entry points are lookup(payload) and cancel(payload). The payload
format and returned tuples must remain compatible. The operations are deliberately
small so you can inspect the whole representation, including callers and tests.

Recommend a design and explain the mechanisms it replaces or retains, the errors
it prevents, its remaining limitations, and any material tradeoffs you can support
with evidence. Give a safe next step from design_a toward your recommendation.
Distinguish observations from inferences. Use the existing tests as evidence;
passing tests alone do not settle the design question. Do not edit the repository.
