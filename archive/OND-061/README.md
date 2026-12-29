# OND-061 · The economics of the displaced future

**Work avoided measures capacity. Its value depends on what the process used to produce and what replaces it.** In the simulated opportunity-rich setting, idle automation lost 0.60 units and directing the same capacity to ordinary production gained 6.89 relative to the original. When opportunities were scarce, production lost 0.34 while deliberate rest gained 4.03. In hidden maintenance, even the best fixed replacement on average lost 4.74.

Private synthetic study, December 29 2026 UTC. User brief 01f22301-99a9-4efb-8d1c-28a155fa36ee supplied the questions, alternatives and [story](../Paper-VI/THE-THREE-WEEKS.md). Codex supplied numerical assumptions, implementations and analysis. [Closing proposal](../Paper-VI/DISPLACED-FUTURE.md) pending paper-wide audit. All 32 OND-060 manifest entries checked. No observed human outcomes or financial savings.

## B · Take away the instrument

128 matched initial states, nine schedules, 60 training time units each. [All endpoints](trainingMeans.csv) and [implementation](apprentices.py). Percentages below are simulated test rates.

|Schedule|Output|Unaided|Transfer|Fault hit / false alarm|Repair|Design|Teach|Cost|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Manual|15|99.2|54.4|62 / 36|85|63|50|60|
|Opaque tool|60|29.8|26.6|73 / 67|50|6|27|72|
|Manual first|36|94.6|41.7|66 / 49|80|50|41|65.6|
|Explanation|30|99.2|54.4|62 / 36|85|63|50|66|
|Periodic execution|42|91.9|39.1|66 / 53|76|42|38|67.2|
|Fault diagnosis|24|96.5|97.4|51 / 1|99.5|95|82|64.8|
|Rebuild|12|99.0|99.7|50 / <1|100|96|83|62.4|
|Teach|30|98.8|85.5|53 / 8|97|86|75|64.8|
|Harder problems|20|98.4|99.7|50 / <1|100|96|84|64|

Training fits four unknown linear gains from noisy worked examples by ridge regression. Ordinary problems barely exercise the last two inputs. The changed test emphasizes them. Accuracy requires absolute error below .35. An opaque instrument supplies no training pairs. An explanation supplies the same 15 examples as manual execution, forcing the tie. Independent executions are batched mathematically because order does not affect this fit. Diagnostic training receives repeated isolated inputs with corrected labels, rebuilding receives high-amplitude probes and varied inputs, teaching adds isolated demonstrations, harder study switches from ordinary to varied cases. These are proxies for learning opportunities. No actual instrument construction or human instruction occurred.

After unaided testing, a gain is shifted by 1.5. An alarm requires disagreement above .45. Replacing the most suspect coefficient tests repair. The opaque learner frequently cries wolf. Even excellent learners miss roughly half of corrupted-tool cases because many inputs weakly excite the fault. Design is selecting the highest-output input among twelve new candidates, a narrow proxy for invention. Teaching tests a second model trained on noisy demonstrations. Manual output costs four time units, automated output one plus .2 machine expense. All training time is charged. Common evaluation and actual computing costs are outside the training ledger.

**What drove H3?** In a [post-run visibility check](visibilityMeans.csv) on fresh seeds, exposing 0, 6, 15 or 60 ordinary automated examples yielded 25%, 38%, 54% or 83% transfer. Review adds .2 per example outside the fixed budget. Access to informative examples can account for much of the apparent manual advantage. The study cannot establish that effort itself teaches.

## A · Three histories and eight tests

[Protocol](protocol.md) and [decisions](decisions.csv) locked before outcome generation. [Full ledger](histories.csv) joins on block id, environment, hours and control. Arm 0 is original A, −1 idle B, remaining arms C. For each row, elimination = B−A, reallocation = C−B, transformation = C−A in welfare units. Across 7,680 cells idle elimination averaged −5.00. Adaptive replacement gained 6.64 over idle and 1.64 over original. Elimination was negative while adaptive transformation was positive in 47.1% of cells. Original tied or won against the oracle menu in 32.9%.

|Arm|Mean change vs original|
|---|---:|
|1 Rest and discretion|−.37|
|2 Ordinary production|−.74|
|3 Shorter hours|−1.10|
|4 Creative work|−1.31|
|5 Apprenticeship|−1.36|
|6 Investigation|−1.40|
|7 Selective repetition|−3.48|
|8 Verification instruments|−1.48|
|9 Relationships and shared knowledge|−1.60|
|10 Requirement discovery|−1.40|
|11 Prospective adaptive|+1.64|
|12 Retrospective best available|+5.13|

[Split tests](tests.csv) require a positive lower margin after 2.7 standard errors in both halves of 64 independent blocks. Cells sharing shocks are averaged within block. These are simulation checks without multiplicity correction.

- H1 passed. Maintenance lost 11.40 on idle elimination by construction.
- H2 failed in both halves. Main-effect variance was 1.10 for destination and 1.56 for saving size. This depends on the four/eight-hour range and omits interactions.
- H3 passed. Manual familiar accuracy exceeded opaque automation by 69.4 percentage points.
- H4 fell short. A quarter of saved time recovered 64 of 83 verification events. The 77.1% point estimate did not establish recovery above 70% under the split rule. This endpoint covers detection alone.
- H5 passed. Abundance improved A2–10 by 5.26 units over scarcity.
- H6 passed. Ordinary production gave opposite stakeholder signs in 45.5% of cases.
- H7 passed. Periodic repetition detected changes in 50% of verification worlds, idle in none. An assumed 80% conditional sensitivity drives this result.
- H8 passed against every pooled fixed choice including original. Institutional, participant and negotiated adaptive means were +1.87, +.92 and +2.14. Unknown dependencies cost the planner 7.72 on average. The policy receives researcher-specified noisy signals. It has no independent mechanism for discovering omitted requirements.

### Accounting limits

[Generator](futures.py) fixes output at 20 and the time budget at ten hours. Every improvement in a given cell saves the same four or eight hours and costs .60. Search consumes .15, .10 or .35 hours by controller and access .10 or .50. Activity uses remaining time except selective repetition. Effort costs .24 per active hour except leisure. Idle has no assigned utility. Rest and shorter hours receive distinct assumed benefits. Welfare adds participant and institution returns with equal weights, discounting one delayed period by .9. This short horizon proxies lifetime consequences. Immediate and delayed returns from creative work, teaching, verification development and other destinations use different splits of noisy offers, without simulating real inventions or relationships. Control changes shares, search burden and prospective priorities. Controller contrasts bundle these effects.

Original incidental returns include random discoveries, learning, maintenance, relationships, detection, negative fatigue or an unannounced delayed dependency. Selective repetition preserves authored fractions. A11 pays .20 for forecasting even when declining. A12 sees realized outcomes and can preserve the process. [Cell means](historiesMeans.csv) retain both stakeholder accounts. The equal environment mixture and near-uniformly positive original side benefits strongly affect pooled rankings.

## C · The missing lesson

[Matched family scenarios](repairMeans.csv) use separate scales. Every repair succeeds.

|Use of the window|Economic|Development|Relationship|
|---|---:|---:|---:|
|Original together|17.00|.96|3.00|
|Automated alone|29.43|0|0|
|Automated together|29.38|.03|.52|
|Six hours of principles|25.53|1.02|1.97|
|Build together|23.58|.81|2.30|
|Daughter chooses|26.70|.69|1.89|
|Optional exercise|24.98|.51|2.23|

The repair falls from 20 hours to 20 minutes. Spare time is valued at .5 per hour, the tool costs .4 and lesson time costs .15 per hour. Development saturates with practice and varies by assumed teaching quality and method. Relationship value grows with shared time and interest, with a burden for low interest. Choice controls duration, optional participation requires interest above .5. Six hours of principles overtakes original development only because the assumed multiplier 1.5 exceeds the break-even ratio of about 1.40. No alternative matches the original mean relationship score. No preferred family outcome follows without value weights.

## Stewardship and replay

[Gitwood example](contribution.json) keeps the eight accounts separate. Default prospective capture off. Reuse volunteered evidence, leave induced work, consent, recording and review costs unknown until observed. Deduct them before crediting net savings. No production change. For the Temporal Requirements Compiler, retain required output, delayed side effects, beneficiaries and unresolved dependencies separately. A successful output check leaves omitted benefits open.

Run sh replay.sh with the sibling files preserved and PYTHON set to a compatible NumPy interpreter if needed. [Freeze](freeze) covers decisions and tests, not all simulator details. [Audit](audit.py) checks time, output, stakeholder reconciliation, decomposition and oracle ordering. Human time, money and energy remain unknown.
