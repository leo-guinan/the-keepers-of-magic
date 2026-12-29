# OND-059C · What does the proof cover?

This isolated exercise uses [OpenStax Contemporary Mathematics, §7.8, Example 7.28](https://openstax.org/books/contemporary-mathematics/pages/7-8-the-addition-rule-for-probability) and its [editorial and reviewer information](https://openstax.org/books/contemporary-mathematics/pages/preface), accessed 2026-12-29 UTC. Source questions are paraphrased. New Lean and Python checks by Codex. The published examples have external review. These translations have mechanical checks only. No outside reviewer or human time trial is implied.

## Obligation graph

|Node|Depends on|Evidence and effect|
|---|---|---|
|D, recover definition|Source|Two events are mutually exclusive exactly when no outcome belongs to both. The domain matters.|
|M, identify misreference|D|A proposed citation to a multiplication rule cannot justify adding event probabilities. Use the addition rule in §7.8. The citation mistake is an injected test defect.|
|A, missing condition|M|Pointwise addition of two indicator values requires disjointness for equality with their maximum. additionWithSideCondition proves this. omittedAssumption exhibits failure at (1,1).|
|F, formal subclaim|D|disjointDie checks all six faces for opposite parity. A complete certificate for that claim.|
|G, correspondence gap|D|restricted is true on a die with face two omitted. This is an intentionally defective formalization of the threshold question. It cannot establish the six-face claim.|
|N, narrow the gap|G|narrow proves only face two can overlap. The unresolved case is now one witness.|
|S, scope restored|N|overlapDie and manuscript refute full disjointness. Lean uses zero-based face indices. Index one denotes face two.|
|C, transfer|D|coins checks equivalence of the head and tail conditions for four tosses. coinWitness gives a common count. Python enumerates the sixteen concrete sequences.|

A kernel certificate can be sound while a conclusion drawn from it is false. The source correspondence review checks domain, predicate and polarity separately. A through S are an instructional graph. Some proofs can bypass a predecessor. No claim of proof minimality is made.

## Fresh search versus reuse

A fresh deterministic investigator tries outcomes until it finds a counterexample or exhausts the domain. review.py checks agreement between arithmetic and explicit-set predicates. Die orders cover every permutation. Coin orders are sixteen cyclic rotations. A successor trusts a previously checked exhaustive parity certificate or checks one supplied witness. The full Lean file is checked again in replay. This experiment counts predicate probes only.

|Question|Fresh mean probes|Successor probes|Gross reduction|
|---|---:|---:|---:|
|Opposite parity on one die|6|0|6|
|Even face below four|3.5|1|2.5|
|Overlapping head and tail conditions|1.5|1|0.5|

The last saving vanishes if locating and checking the handoff costs half a probe-equivalent. If the successor reruns all enumeration from scratch, the claimed scan savings disappear. This is executable work on published examples, not a demonstration of human research savings. The first compile failed because the decision procedure needed unfolded definitions. initial.log is preserved. Only the successful kernel replay without sorryAx is evidence.
