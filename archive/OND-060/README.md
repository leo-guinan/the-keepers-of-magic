# OND-060 · The economics of the counterfactual

**A plan can establish what a method would cost. Whether anyone would finish it is a separate question.** In two simulated cases the investigators had each done three of 22 steps, estimated 13 mornings, then changed goals and spent six mornings for 17 units of output. One would have stopped after five more mornings. The other would have worked 19. Signed savings were −1 and +13. Both gained 16 units after accounting for output.

See [twins](twins.csv) rows keyed 10581 and 12596. Their preference scores, assignment labels, blocks and measurement prices differ. Even fixing those, both stopping and completion have positive probability under the same C3 state. Changing the unobserved branch draw leaves treated effort and output unchanged. Individual savings therefore cannot be recovered exactly from this history under this model. Randomization can still estimate average effects.

Private synthetic study, December 29 2026 UTC. User brief 706eca0d-57c8-4e99-8f60-a403edf7443b supplied questions, architectures and [fiction](../Paper-VI/THE-EMPTY-PAGE.md). Codex designed the distributions, prices and analysis. [Paper VI bridge and interview proposal](../Paper-VI/COUNTERFACTUAL.md). No human behavior or realized savings measured.

## B · What Gitwood should preserve first

[Eight separate predictors](signalsMeans.csv) averaged absolute errors of 8.86 mornings for interest alone (population mean), 7.90 for stated intent, 7.57 for a selected plan, 8.29 for allocation, 7.71 for intent plus commitment stage, 7.58 for execution history plus plan, 6.23 for executable remaining steps and 7.58 for an independent match. Regression predictors use historical least squares. These are information ablations on all cases, including hypothetical plans elicited at early stages. They do not identify the effect of purchasing equipment. Stage also conveys progress.

[Mean remaining expense](stages.csv) moved from 15.21 at interest through 17.78, 18.51, 18.87 and 17.85 to 7.11 after seventeen steps. Corresponding savings peaked at 14.04 with one sunk step and fell to 2.22 after seventeen. Recording increased baseline effort by 2.71 at interest and just .016 after seventeen, because the model adds 13 percentage points to starting probability before clipping. All main estimates condition on recording. The measurement process can create some of the work it later claims to save.

[Proposed record](counterfactual.json) separates intention, execution and inference. Preserve only volunteered fields for an agreed purpose. Bind the prior version before access, append subsequent revisions, permit deletion, and leave unobserved reallocation unknown. A hash checks content integrity. Local clock readings do not prove independent custody. No Gitwood deployment or payment. The simulated reallocation column is potential released capacity valued at one per morning.

## A · Mean absolute error in signed mornings saved

|Evidence|Substitution|Redirection|Transformation|
|---|---:|---:|---:|
|A0 zero|18.96|11.42|8.40|
|A1 contributor|5.80|11.10|13.72|
|A2 recipient|5.86|10.77|13.14|
|A3 prior intent|4.02|8.77|11.20|
|A4 frozen plan|.91|7.16|10.64|
|A5 history|3.50|7.96|8.31|
|A6 matched|3.02|9.45|10.26|
|A7 delayed donor|1.89|9.18|10.44|
|A8 replay|.91|7.16|10.64|
|A9 forecast|2.51|7.71|8.06|
|A10 combined|2.44|7.71|8.13|
|A11 privileged|0|0|0|

[Protocol](protocol.md), [block tests](tests.csv), [costs and biases](armsMeans.csv). H1–H4 cleared both halves. Plan improvement over retrospective estimation averaged 3.69, commitment added .18, replay improved C1 by 4.95 and combined error rose 5.70 from C1 to C3. Replay added **zero** accuracy over counting deterministic unit steps. Retrospective bias and higher C3 branching are imposed. A9 slightly beat A10 in C3. A10 intervals covered 89–91% overall within each cell but included zero in roughly 8%, 85% and 100% across the levels. Abstain from directional claims there. These are marginal savings intervals, with no guarantee for selected recipients or welfare.

[Plans](prior.csv) precede evaluation under [lock](lock). Each cohort has 4,608 pairs in 128 blocks. Within pairs a random label receives early access, its identical twin waits through the horizon. Shared baseline paths 0–5 denote never starting, completing independently, abandoning, shortcut, costly error and another goal. Reading and revision consume actual effort. Net equals signed savings plus changed output less forfeited incidental output. The delayed twin stays evaluation-only in trial. A6 uses independent controls with reduced starting propensity. A7 simulates the delayed marginal directly with identical covariates and independent shocks. A [supplemental randomized history comparison](randomizedMeans.csv) actually selects the delayed label in each independent history pair matched only by design cell and block. Errors rise to 5.62, 10.41 and 10.51. Random assignment alone cannot confer exact matching.

A10 weights the historical forecast .8 and each external comparison .1. Calibration uses separate absolute residuals by level. [Code](experiment.py) separates forecast inputs from scoring within one process. A11 is only a scoring reference. Prices multiply incremental evidence costs by one or six, with plan recording .45, forecasting .90, matching 2 and delay 3 including waiting. Combined costs 6.5 including integration. Arm comparisons price alternative evidence bundles on common recorded behavior, so their welfare columns exclude any additional change from switching recording regimes.

## Who can afford evidence?

H5 padding eight mornings at a 30% tariff earned 1.84 after .50 fabrication expense. H6 checking 80% with 90% sensitivity and a three-unit sanction made padding unprofitable. Avoided false transfers less inspection and investigation gained the payer .94 at low prices and lost 2.80 at high prices. [Checks](checksMeans.csv) assume no false accusations. Sanctions are excluded from payer gains.

H8 passed only for [plan pricing](planMeans.csv) in C1 at both prices. Deduct the class calibration 91st percentile of overstatement, charge half the positive remainder, remit 40% to the contributor and spend .30 plus measurement costs. Cheap C1 averaged 3.93 royalty, 6.76 recipient surplus, 5.15 fund margin and 15.84 collective surplus. Even there 2.34% of cases paid despite nonpositive savings. [Combined pricing](combinedMeans.csv) uses the lower interval endpoint and lost money in every cell. Solvency here means positive average margin under honest reporting, excluding original creation costs, default and liquidity risk. The separate padding stress test precludes treating this as an incentive-compatible tariff.

## C · What else would have happened?

H7 incidental output disappeared in roughly 11% of core pairs under the assumed 16% chance after seven mornings. In a separate 16,384 cases per environment, each repeated probe costs one morning. Detection avoids ten units of damage, a discovery earns two and an invention adds thirty. Below are gains relative to blind inheritance.

|Repeat policy|Sterile|Seventh decisive|Sparse|Changing|
|---|---:|---:|---:|---:|
|None|0|0|0|0|
|All|−17|15|−10.63|9.83|
|Random 2/17|−2.02|1.73|−1.21|1.20|
|Changed conditions|−.68|.59|−.43|18.24|
|Incomplete explanations|−2.55|2.16|2.54|5.75|
|Two protected probes|−2|1.79|.81|6.20|

[Discovery, invention, time and verification](lostMeans.csv). The seventh result is arithmetic by design. Full repetition pays there if expected discovery output exceeds seventeen. Gaps predict discoveries and only changed probes can contain errors. The protected budget ranks noisy gap and change signals. Signals are free and perfect about their respective flags. These unequal budgets compare policies, without isolating targeting from expenditure. A real pilot should record foregone teaching and exploration alongside saved time before choosing a replication rate.

## Reproduction

Run sh replay.sh in this directory on a copy with the sibling files preserved. Set PYTHON to a NumPy environment if needed. The script regenerates tables and checks hashes. [Freeze](freeze) predates execution and fixes tests, not implementation details. Halves are simulation robustness checks without familywise correction. Actual human time, energy and money unknown.
