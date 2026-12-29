# OND-054 · The economics of teaching the world to check

**The earlier multiplier depended more on assumed learning than on improved checking.** In the final OND-053 high-demand simulation, improved acceptance alone produced 1.98 additional verified hours per master-hour. Learning alone produced 3.89. Their interaction added 0.21. A better checker can make more work possible while teaching very little. The Combine should evaluate the two outcomes separately.

Private local study, December 29, 2026. Author brief 6cdc505a-14b4-461e-a0ab-5399d75d49f3 supplied the questions, comparisons and [Paper VI passage](../Paper-VI/THE-INSTRUMENT-MAKER.md). Codex supplied the synthetic equations, [protocol](protocol.md), fixtures and checker. No human outcomes or real project savings were measured.

## Correction and independent replay

My OND-053 summary mixed versions. The initial supervisor model drew 12 training variates per economy. Its replacement drew 24, shifting subsequent random populations even for unchanged arms. The [two versions](versions.csv) reproduce both published figures. All 256 final instrument increments match the archived ledger exactly. No historical files changed.

|Twelve-period multiplier|Low demand|High demand|
|---|---:|---:|
|Initial instrument|1.086|6.258|
|Final instrument|1.068|6.081|
|Final demonstration|0.727|4.180|
|Final supervisor training|0.576|2.846|
|Final instrument, checking improvement only|0.320|1.979|
|Final instrument, learning improvement only|0.701|3.891|

The final high-demand lead over demonstration is 45.5%. In the [factorial replay](factorialMeans.csv), removing either improvement eliminates the low-demand break-even. The old model raises the probability of recognizing correct work from .93 to .98 and adds .008 skill per period even without a learner using the instrument. It never lets bad work pass. That limits the interpretation of the original result.

## A · A fallible instrument

Each paired economy has 24 learners, 12 periods and six master-hours before retirement. Each demanded case represents one productive hour. A0 supplies one expert case per period until retirement when work is available. Remaining work continues through the baseline learner process. The other policies spend the same six hours on instruction or infrastructure. The free oracle is an unattainable verification benchmark, still subject to attempts. Each proposal costs .17 in learner resources. Net counts correct accepted hours less six committed hours, checking, learner time, maintenance, adjudication and three units per false acceptance. Payments cancel.

|Ordinary high demand|Correct accepted|Incorrect accepted|Net|
|---|---:|---:|---:|
|A0 Expert plus baseline|76.5|4.8|−9.0|
|A1 Individual supervision|84.3|4.3|−1.6|
|A2 Group instruction|92.3|3.7|9.5|
|A3 Worked examples|84.3|4.1|6.6|
|A4 Train supervisors|102.3|5.2|5.5|
|A5 Rubric|76.0|4.9|4.1|
|A6 Binary checker|149.3|9.6|47.2|
|A7 Diagnostic checker|169.1|8.2|67.9|
|A8 Complementary checks|145.9|0.4|56.4|
|A9 Protected challenges|153.0|5.5|55.5|
|A10 Adaptive mix|161.1|10.4|54.1|
|A11 Perfect checker|177.3|0|114.2|

An instrument can rank first on useful output and lose on safety. With a shared specification defect regime, A6 recorded 160.8 acceptances, only 102.2 correct. Net fell to −146.4. A9 reached +37.6. Paying for challenges while disabling repair dropped A9 to −176.5. A single confirmed disagreement can clear a global defect in this model, a strong assumption favoring inexpensive repair.

### Screens and stress tests

[Paired screens](tests.csv) use the two prespecified blocks of 64. These measure variation under the generator. They do not validate the mechanisms externally.

* H1 passed. A6 gained 57.0 correct hours over A2. With equal access the gain shrank to 8.0. With equal retry rates it was 19.8. Charging the same per-check processing cost as instruction changed A6 net from +47.2 to −17.2 without changing correctness.
* H2 first cleared both blocks at .50 demand, about 144 requests per economy. Mean net crossed earlier between .10 and .25. At .25 the second block did not clear the uncertainty margin. The grid gives no exact threshold.
* H3 passed for the modeled proxy. A6 delivered 7.56 more valid alternatives than A3. These are successful unshown variants assigned by the generator. Actual mathematical discovery remains untested.
* H4 passed. A6 added 34.5 correct low-resource cases over A1. Better affordable access is explicitly assumed.
* H5 passed. Diagnostic retries increased unaided transfer by 9.0 percentage points. Diagnosis supplies both a second-attempt hint and a larger learning increment by design.
* **H6 missed its joint screen.** The net ranking reversed under shared error, but the ordinary advantage over A2 missed 2.7 SE in the second block. The observed reversal remains descriptive.
* H7 passed under shared errors. Challenges improved net by 184.0 units over binary checking after costs. This requires access to a signal independent of the checker.
* H8 passed for ongoing operations. A7 earned 13.21 mean post-retirement units, covering running costs in 128/128 economies. This assumes .23 per accepted submission including false acceptances and excludes liability, recovery of sunk investment and learner costs. It demonstrates a possible cash flow, not safe long-term solvency.

In the sparse specialist setting at .02, direct expert provision led every feasible tested policy, although even its mean net was negative. In an exploratory high-demand specialist control, withholding all unsupported learner work let the expert complete six cases at −.36 net versus −26.03 for the strongest scalable alternative. This leaves nearly all other demand unmet. Refusal carries no extra penalty beyond forgone output.

### What the instrument knows

[Full ledger](study.csv) separates mismatch, false acceptances, false rejections, attempts, access, alternative outputs, transfer and post-retirement service. Quality responds to development and testing hours through latent defects and a repair probability. Installation, revision and drift are charged. Hours are fixed by policy rather than optimized. A6 spends 3 on development and 1 each on tests, correction and installation. A8 adds a veto from a second mechanism. A10 splits time between instruction and a checker with feedback on unsuccessful attempts. It is a fixed blend with conditional retries. No software engineering hours were observed. [Sensitivity ledger](robustness.csv) holds draws fixed.

[Independent teaching fixtures](interfaces.csv) exercise three distinct interface failures. VQC checks a two-bit basis transformation while overlooking scratch restoration. LANG checks an exhaustive finite proof over the submitted domain while the intended statement includes another endpoint. EPI checks a signed acceptance flag while overlooking scope and expiry. These are isolated illustrative contracts. They do not invoke a competition evaluator, a proof assistant, a manuscript audit or a live authorization system. No existing research program was modified.

## B · The price of speaking up

128 panels of 800 candidates span incorrect keys, ambiguity, infeasibility, incomplete criteria, unintended assumptions, excluded alternatives, drift and translation errors. Treatment is randomized per candidate. Each group averages about 200 cases. Candidates weigh a private cost against a perceived benefit. Three independent simulated reviewers decide by majority. [Counts by failure type](challengesMeans.csv) retain variable denominators.

|Treatment|Filed|Recognized defects left unspoken|Unnecessary reviews|Corrected|Future errors prevented|
|---|---:|---:|---:|---:|---:|
|Pay on filing|34.68|12.45|15.75|18.66|93.85|
|Ignore|5.59|24.12|0|0|0|
|Penalize|0|28.59|0|0|0|
|Pay after verification|24.98|7.94|3.57|21.09|106.85|

Of approximately 115 candidates per panel capable of identifying a real defect, 81 were screened out by that defective assessment. They still had a reduced chance to appeal. Elimination probabilities differ by failure type and are imposed. Paying on filing also introduced 1.48 future errors through mistaken corrections versus .33 with verified payment. The penalty exceeds any modeled intrinsic filing benefit. Zero filings therefore follow mechanically. The two reward schedules differ in size as well as contingency. These results do not identify a pure timing effect.

## C · When does an answer arrive?

256 paired learners search 16 methods over 100 attempts. The checker flips 4% of results in expectation with common draws. Learners reinforce methods on positive feedback and downweight them on negative feedback. Mastery is five consecutive genuinely correct attempts. A working period contains five attempts, a week 25, formal review is requested with probability .18 per step. [Trace](trace.csv) and [summary](latencyMeans.csv) distinguish finding a valid method from knowing it is valid.

|Feedback|Errors|Repeated errors|Distinct valid methods|Attempts to mastery¹|Transfer %|
|---|---:|---:|---:|---:|---:|
|Immediate|3.09|.22|1.08|8.20|72.7|
|Every ten|8.94|2.73|2.02|16.61|73.8|
|Working period|5.45|1.05|1.51|11.93|74.2|
|Week|19.24|9.54|3.20|29.56|72.7|
|Completion|75.14|63.16|3.99|91.91|76.2|
|Formal review|6.57|1.94|1.64|13.27|75.8|
|Never|75.14|63.16|3.99|91.91|21.9|

¹ Unfinished learners receive the sentinel 101 in this restricted score. 82.8% were censored for completion and never, none elsewhere. A completion report can guide the final transfer choice even though it arrives too late to change the search. Immediate feedback rewards early exploitation. Its lower method diversity does not prove that delays aid creative discovery. The direct test would randomize exploration incentives independently of latency.

## Reproduction and application

Use sh replay.sh with the project NumPy environment. The archived scripts read local immutable inputs and reproduce the ledgers. The [Build the Instrument event](EVENT.md) includes a working [standalone certificate checker](keeper.py), five rejection controls and 100 unfamiliar small instances. The checker verifies the original 144-assignment claim without rerunning the original solver. The maker's disappearance has been tested only at the software interface.

For accounting, book construction once, then count each independently accepted downstream output against a matched counterfactual. Keep avoided examinations, saved master time, access and teaching as explanatory channels when they lead to that same output. Record fees separately. Learner wages, distribution of gains, actual demand after retirement, physical energy and broader market displacement remain unknown. No public release or submission.
