# OND-051 • The economics of finding a keeper

**The original assignment missed one feasible match. The rules excluded 412 tasks.** Replaying OND-050 seed 50005 reproduced all 384 workers' slot and service counts. Of 841 slots and 556 outstanding tasks the original policy placed 143. Maximum matching placed 144. Keeping time and skills fixed while permitting every institution to share workers made all 556 structurally matchable. This is an upper bound before checking authority, consent and costs.

Author brief c957b502-f8a9-4e71-af4d-e6916fdb1a7a, December 29, 2026. Codex designed the new synthetic gates, costs and screens. Correction to the earlier chat summary of OND-050. Five screens passed (H2, H3, H5, H6, H7). The archived verdicts stand.

## Where capacity disappeared

|Historical constraints|Maximum|
|---|---:|
|Time alone, skill alone, or both|556|
|Affiliation alone|477|
|Affiliation and skill|402|
|Affiliation and time|228|
|All three|144|

380 tasks have no eligible slot. Another 60 compete for just 28 neighboring slots. The 440-task set in witness.csv has a shortfall of 412. Cover every edge with those 28 slots and the 116 tasks outside the set. This proves the 144 upper bound, attained by the saved assignment. Ordinal task IDs distinguish otherwise exchangeable units inside each original institution, duty and generation. A slot is one unit of capacity. No exact historical appointment times exist.

[All 1,024 gate combinations](subsets.csv) use the first overlay. Bits from least significant follow [the order table](orders.csv). Every maximum was checked against an equal-sized vertex cover. Averaging marginal losses across all 10! orders assigns 329.1 to affiliation, 84.9 to timing and 31.0 to capability. The other seven gates together account for 75.1. This decomposition concerns the new 36-match graph. These added constraints were unobserved in OND-050. Removing affiliation alone there raises 36 to 546. A policy would still need legitimate recognition.

## Policy comparisons

Sixteen paired overlays share the same historical people, competencies, times and duties. New candidate-task draws are shared across a worker's slots. Geography, consent, freshness and verification pass at .78, .84, .80 and .83. Authority uses .76 or .92 under reciprocal recognition. Discovery uses .43 outside and .72 inside the institution for the limited control. The bilateral threshold is .92. These assumptions make separate institutions highly substitutable once recognition is available.

|Arm|Mean assigned|Mean successful|Net units|
|---|---:|---:|---:|
|A0 Historical placement with simulated performance|143|136.9|460|
|A1 Worker directory|34.9|33.4|107|
|A2 Task registry|35.9|34.4|110|
|A3 Bilateral|39.6|37.9|118|
|A4 Portable records|246.3|234.4|733|
|A5 Reciprocal authorization|555.1|527.7|1,752|
|A6 Adjacent generation reservation|101.9|97.3|288|
|A7 Apprenticeship|50.3|45.6|112|
|A8 Finance pool|51.1|48.9|152|
|A9 Selective introductions|41.6|39.8|114|
|A10 Federation|553.3|526.4|1,444|
|A11 Complete current visibility|42.7|40.9|137|
|A12 Hindsight schedule with known performance|105.4|105.4|334|
|Permanent originators|556|556|1,512|

A0 bypasses new gates. Compare visibility against limited arm 13 (31.9), never A0. A11 and A12 optimize within existing affiliation and per-task budgets. Neither has the powers of A5. A12 knows individual performance and can shift one generation. Crisis is a separate stress after placement. Permanent staff are assumed fully reliable at 6 per originating institution plus .9 per duty including opportunity cost. The comparison values each successful task at 5. The choice reverses if avoiding failures is worth sufficiently more.

### Eight screens

[Block margins](tests.csv) use two groups of eight overlays on the same graph. No inference about other populations.

* H1 failed. Bilateral visibility gained 7.6 against a target of 20.
* H2 failed. Portable proof refreshed evidence and opened limited partner access. Failure share rose about 0.76 percentage points. Identical underlying qualified failure probabilities make this weak evidence of actual harm.
* H3 passed. Flexible scheduling added 62.3 matches.
* H4 failed. Arm 14 reached 556 but individual improvements overlapped heavily. A5 alone nearly saturated demand.
* H5 failed. Training required another free slot from the same person and offered .72 joint success versus .95 qualified. Net fell 5.81. The heuristic drops infeasible trainees without rematching.
* H6 passed against bilateral. Arm 15 improved independent and correlated outcomes, but adding pooled finance to A5 slightly reduced mean successes. No evidence of an incremental pooling benefit here. A common shock disables an institution's tasks with probability .12.
* H7 passed. Federation net was 1,444 after displacement of 1.25 per working or teaching slot. Permanent provision still beat it.
* H8 passed for A10 at a single .8 success fee. Mean operating surplus 57.63, recipient surplus 1,253.93. A9 lost .90. No renewal revenue was credited. Long-run solvency remains open.

Wages of 1 or 2 face 278 budgets each of 1 and 2. Pooled arms keep the 834 ceiling and trim expensive matches after assignment. Registry costs range from 0 to 26, verification .14 or .30, matching .04, coordination .09, introductions .05 or .18, delay or advance .40, instruction 1.10. Transfers cancel in net. Common wage offers are paired. equalRecipient reprices realized labor at 1.5 per match holding behavior fixed. This equalizes unit prices only. Historical and permanent controls have different resource arrangements. Initial outputs retained under initial/ are superseded by enforcing the same consent gate for A9 and adding future performance to A12.

## B • Almost qualified

[Activation ledger](activation.csv) prices every one of the original 413 unfilled duties against the remaining 698 slots. Hold geography and consent fixed. Require a service warrant within the .93 eligible pool, permit one generation of movement, and purchase each missing condition at its stated price. The half-hour module here fits inside a reserved slot. This differs from A7. Training success and performance are combined probabilities. IDs are zero-based.

The minimum incremental package averaged .352 units excluding base compensation. Only 152 distinct slots appeared in these independent minima. No minimum needed a lesson under broad access. Under local-only access, training opened a possibility on 58 additional duties before rivalry. This is where the Combine could test a short lesson followed by an unfamiliar repair.

For a joint plan, minimize wage plus activation excluding duplicate wage top-ups plus five times failure probability. Outside recruitment costs 3.75 including risk, postponement 4.50 and abandonment 5. All 413 had distinct internal assignments cheaper in aggregate than using the recruitment fallback. 389 passed the simulated check. This expansion assumes movable funding, purchasable credentials after assessment and available mentors. It is outside the fixed institutional comparison. Individual intervention costs cannot simply be summed as a feasible plan.

## C • The waiting room

384 new synthetic waiting spells last one to seven periods, unknown at commitment. Tasks take one to four periods. Urgency probability is .42 and backup availability .62. The 12-period horizon charges 1.10 per unfinished unit handed off, .45 per transfer and 1.5 per late period in addition to lost next-job time. [All eleven policies](waitingMeans.csv) include seven single activities in user order and four scheduling variants.

|Policy|Mean late periods|Wasted partial work|Next engagement|Total|
|---|---:|---:|---:|---:|
|Creative production|0|0|8.66|12.72|
|Apprenticeship|0|0|10.52|11.34|
|Finish every stewardship commitment|.98|0|6.49|11.15|
|Interrupt mixed work|0|.58|9.31|13.36|
|Transfer mixed work when possible|0|.25|9.31|13.68|
|Require backup for longer duties|0|0|9.45|13.50|

Protecting the start date still left lower next-job production than apprenticeship. The model assigns skill returns and assumes a backup can finish accepted work. It does not model a second queue at the backup institution. This is gross production with handoff costs, without sponsor income, individual distress or evidence of field effectiveness.

## Replay and use

Run sh replay.sh with the local NumPy and SciPy environment. See protocol.md, freeze and evidence.sha256. The scripts preserve separate task, slot and outcome ledgers. No measured human time, energy, outside displacement, private profile data or real promises enter these simulations. See [Studio proposal](STUDIO.md) and [author's story](../Paper-VI/THE-KEEPER.md). No appointment, publication or submission.
