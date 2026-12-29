# Mathlete Combine · Build the Instrument

Proposed private event. Use the paid-attempt, independent appeal and disclosure rules of [the OND-053 pilot](../OND-053/PILOT.md). No enrollment or production use authorized.

Give entrants a slow or unreliable evaluation process, a written requirement, allowed evidence and a time budget. Publish the scope before work. Keep the hidden reference and adjudicator separate from the author. Record five distinct accomplishments. No single score substitutes for all five.

|Recognition|Receipt|
|---|---|
|Solve|Accepted instance with inputs, outcome and exact revision|
|Explain|Independent learner reconstructs the reasoning on a different instance|
|Build|Clean-room installation passes held-out valid, invalid and alternative cases|
|Challenge|Second adjudicator confirms a defect and a regression example|
|Enable|Randomly assigned subsequent users improve on unseen cases against a matched baseline after all setup and review time|

## First exercise

Use OND-051's frozen matching problem. A beneficiary wants assurance that no legal reassignment could serve more tasks. Recomputing the original matching each time requires a solver. A cheaper certificate can carry both a feasible assignment and a subset of tasks with too few neighbors.

The included keeper.py builds its own eligibility index from the trusted slot and task tables. Check every proposed assignment for eligibility and uniqueness. For the declared subset, count all eligible neighboring slots. Any matching serves at most that many subset tasks plus all tasks outside. Equality between this upper bound and the submitted assignment proves optimal cardinality. This permits alternative optima. It proves nothing about omitted permissions or real-world task suitability.

Run the demonstration from OND-054 with `python3 -I keeper.py ../OND-051`. The answer is 144. Run `python3 event.py` for five negative controls and 100 small independently enumerated instances. A count-only checker would accept a reused slot. Do not show the solution to entrants before locking their submissions.

## Remove the maker

Withhold all maker assistance. Give a second team only the permitted snapshot, interface contract, checker and release notes. Time installation, attempts, appeals, corrections and independent acceptance. Change the task rule in a second round. Require explicit scope expiry and revalidation. Compare against teams using the old process on counterbalanced new instances. A fast wrong answer fails. The local isolated interpreter test establishes mechanical portability only. Human transfer, time savings, ownership acceptance and maintenance remain unverified.

Gitwood should link each derived receipt to task revision, input scope, instrument version, verifier lineage, assistance, cost, expiry, consent and subsequent outcome. Count one downstream consequence once even if several makers contributed. Future Radio could follow one corrected decision through the learner who later made it independently. Publication needs separate authorization.
