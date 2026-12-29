# OND-053 • The economics of useful examinations

**A public-service examination could pay everyone and still be a poor use of a master's hour.** In the ordinary simulation, 115 of 128 operators covered expenses from accepted work. At twelve periods the examination returned 3.63 net units per requirement. Direct expert work returned 3.93. The distinction matters for the [proposed Combine pilot](PILOT.md).

Private synthetic research, December 29, 2026. The author's brief 5eec33e8-85d5-48bf-8d51-a7b6df2dbed1 supplied the architectures, questions and [Paper VI passage](../Paper-VI/THE-USEFUL-EXAMINATION.md). Codex selected the numerical mechanisms and [screening rules](protocol.md). All scores, prices, performance, acceptance and hours below are simulated.

## The institutional incentive

In [OND-052](../OND-052/README.md), ten identical transitions with portable recognition changed participant welfare by +17.18, receiver welfare by −3.65 and beneficiary welfare by +15.71, totaling +29.23 before rounding. The party able to waive the examination lost money. Here the beneficiary pays for verified output. Willingness to pay is assumed. A real pilot needs evidence that a beneficiary would commission the work independently.

## Five products, four monetary terms

Each policy sees the same 128 economies of 24 cases in each setting. Each case has two candidate-hours available. Master capacity is 24 hours per economy, six under scarcity. Cases enter in fixed order. At most one accepted delivery earns value 6. A synthetic independent gate accepts 99% of correct outputs and no incorrect ones. Uncorrected attempts can cause damage before review. The intolerant setting requires additional oversight and assumes complete containment. Initial failure can therefore coexist with eventual acceptance.

|Ordinary public-service A9, per requirement|Amount|Treatment|
|---|---:|---|
|Accepted production|5.391|89.84% completed|
|Capability evidence|0.230|Brier loss on locked unfamiliar outcome, lower is better|
|Institutional confidence|0.115|Value of acting on that evidence once|
|Development|0.896|Additional independent production over twelve separate tasks|
|Reusable knowledge|0.937|Avoided instruction costs on distinct future demand|
|Total cost including harm|3.705|Deduct once|

Evidence quality is diagnostic. Only the decision it informs earns value. The decision earns 1 for correct authorization and loses 1.5 for incorrect authorization above a .60 threshold. The evidence probe uses pre-learning capability to isolate prediction. Development compares later unaided outcomes against matched no-learning draws at .65 per additional success. The master's small improvement proxy is reported separately without monetizing it. Each accepted artifact has .24 adoption probability per period with .36 net instruction saving per use. No credit for publication, introductions or hypothetical beneficiaries.

[Incremental balances](contrasts.csv) use the highest mean other implementable policy in the same setting at each horizon. For ordinary A9 versus expert delivery at twelve periods, production fell .512, information added .115, development .896 and reuse .937. Additional cost was 1.731, leaving **−.296**. The reuse probability needed for parity at those observed returns is roughly 31.6%, compared with 24% assumed.

|Ordinary arrangement|Accepted %|Today|4 periods|12 periods|
|---|---:|---:|---:|---:|
|A0 Immediate assignment|52.4|−.82|−.79|−.74|
|A1 Standardized|42.1|−.62|−.44|−.33|
|A2 Repeated local|42.5|−1.10|−.90|−.77|
|A3 Historical|38.1|−.28|−.20|−.20|
|A4 Simulation followed by assignment|40.6|−1.21|−.91|−.54|
|A5 Supervised live work|89.8|2.04|2.45|3.05|
|A6 Independent parallel attempts|75.7|.24|.54|.88|
|A7 Progressive|64.8|.50|.94|1.54|
|A8 Master acceptance|96.3|1.50|2.05|2.91|
|A9 Public service with reuse|89.8|1.69|2.41|3.63|
|A10 Adaptive|82.8|1.67|2.00|2.47|
|A11 Direct expert|98.4|3.93|3.93|3.93|
|A12 Hindsight allocation|varies|4.28|4.53|5.02|

A12 picks an offered action per case or abstains with hindsight, using a multiple-choice capacity calculation under scarcity. It cannot reorder the prior staffing decisions inside each offered policy. Its bound applies only to this menu. [Oracle results](oracleMeans.csv) and [policy results](combineMeans.csv) are separate.

Direct expert work led at twelve periods in ordinary, narrow and fast-expert settings. Under scarce masters adaptive assignment led at 1.84 versus .87 for experts. Under perfect containment A9 led 3.91 to 3.80. The ten-minute expert earned 5.20 versus 3.63 for A9. Even holding output fixed, increasing supervision from .55 hours to two adds 2.90 real units before capacity rationing. The narrow setting deliberately disconnects task fit from general ability. In a stress test multiplying the one consequential future decision's stakes by 50, standardized examination earned 5.39 versus −.21 for A9. This is a sensitivity, not an observed market frequency.

## Screens and cash

[Paired results](tests.csv) split each setting into two blocks. H1, H2, H3, H6, H7 and H8 cleared the specified screens. H4 and H5 did not.

* A5 completed 89.8% with Brier loss .230 versus .219 standardized, inside the .02 tolerance. Its later success exceeded simulation by 4.46 percentage points. The model assigns a .115 learning increment to real work and .07 to simulation. H2 therefore measures the consequence of an assumption. The pilot must estimate this difference.
* A5 reduced combined costs including harm by .61 versus immediate assignment. Its prediction advantage missed the ordinary threshold in one block and reversed on narrow tasks. Progressive authorization reduced the modeled help rate by only .81 points, below threshold.
* Reuse saved .63 after preservation alone. A9 paid 1.14 per candidate-hour and 2.20 per master-hour regardless of success. A fee of 4.10 per verified task left mean candidate, master, beneficiary and operator balances of +.14, +.11, +1.16 and +.28. All four were nonnegative in 108 of 128 economies. Mean break-even fee was 3.79.
* The [pricing control](pricing.csv) targets receipts of 3.50 per offered case using independent seed 53999, then separately equalizes realized receipts. Both reduced A9 operator coverage to 90/128, below the 80% screen. Under scarce supervision only 43/128 covered costs at the original fee. Funding depends on prices and available masters.

The ledger charges candidate time, master time at 1.45 plus .55 displaced output, design, verification, scrap, repair, delay, preservation, administration and damage. Transfers cancel exactly against the four accounts. A6 splits two candidate-hours over two draws. A7 uses an eligibility threshold before live work. A10 varies oversight using an evidence gap. These are reduced models. The full demand queue, downstream substitution, capitalization, energy, actual human time and civilization-wide gains remain unknown.

## B • The master's capacity multiplier

[Master ledger](mastersMeans.csv). Each master can produce one verified hour per period. Development diverts one to four hours from twelve. Each new independently verified and demanded task counts as one hour. The numerator subtracts independent work that would already have happened under direct production. A new supervisor gives up a production slot to teach. Neither original master hours nor supervision itself count as newly independent work.

|Use of master time|Hours invested|Multiplier at 15% demand|At 85% demand|
|---|---:|---:|---:|
|Direct production|0|undefined|undefined|
|Demonstration|1|.62|4.16|
|One apprentice|2|.26|1.61|
|Multiple apprentices|3|.37|2.25|
|Reusable instruction|4|.70|4.10|
|Verification instrument|3|1.09|6.26|
|Train another supervisor|4|.58|2.85|

At high demand the supervisor route had created −.07 incremental hours by period four and +11.38 by period twelve. The original four hours were recovered only at the longer horizon. On average 7.30 successors qualified by period twelve. This assumes a qualified leader can teach one more person per period until the cohort is exhausted. The verification instrument improves both skill through feedback and the acceptance rate of correct work. Its large advantage depends on both effects. This measures capacity, excluding trainee pay and infrastructure costs. It does not independently replicate OND-045.

## C • When the examination is wrong

[Challenge ledger](challengesMeans.csv). Each of 128 panels contains 20 assignments of each type, indexed 0–6 in order of requirement, answer, method, instrument, applicability, evidence and feasibility. All share one error model. Conventional scoring has no appeals. A second arm permits challenges and keeps ordinary points. A third gives two additional points per upheld challenge. Two independent reviewers decide, a third breaks disagreement. Review is fallible.

Per 140 assignments, 21.88 defects generated a pool of 34.55 challenges including 18.05 invalid and 14.57 strategically motivated objections. Categories overlap. Review corrected 16.23 defects, missed 5.65 and introduced .11 false corrections. At four units saved per valid correction, six lost per false correction and 35.38 units of candidate, review and repair expense, the mean incremental return was 28.91.

Awarding credit changed scores but produced **zero additional corrections** over appeal alone. Claim behavior was deliberately fixed. The experiment cannot establish whether rewards bring out new insights or encourage gaming. Keep task completion and verified examiner corrections separately visible.

## Reproduction and pilot

Run sh replay.sh with the project NumPy environment. initial/ preserves the first exploratory estimates. The final run matched simulation practice to one hour, revised the unpriced master-learning diagnostic, replaced the preliminary A12 rule with explicit hindsight allocation and allowed successive supervisors to teach concurrently. These are disclosed reruns on the same draws. [Pilot design](PILOT.md), [Gitwood template](profile.json) and [compiler check](compiler.py) are local proposals. The compiler counts independently satisfied pre-existing requirements while deduplicating benefits by consequence ID. The fictional story is preserved verbatim. No enrollment, payment, publication or production use occurred.
