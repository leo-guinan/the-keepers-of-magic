# OND-058 · The economics of an unanswered question

**A registry can look responsive because the questions it misses never enter its timing statistics.** Among 2,206 feasible questions, dependency alerts detected 1,501 almost immediately. The other 705 were never detected while useful. Counting time spent unnoticed until detection, expiry or study end raised average waiting from .003 periods among detected cases to 4.10 across all feasible cases. Periodic review averaged 1.45 by the latter measure.

Private synthetic study, December 29, 2026. Author brief 776f324d-aee0-4545-b273-3c594c65192b supplied the questions, comparison families and [Paper VI scene](../Paper-VI/A-HUNDRED-TOMORROWS.md). Codex supplied the numerical mechanisms and [prospective tests](protocol.md). The Langlands example motivates the design. No mathematical claims or external archives were independently evaluated.

## B · The answer that arrived before the question

Three independent arrival streams generated 6,144 cases across four institutions. In 2,168 cases the observation and explanatory technique were both present by the time the question was asked. All six policies face the same expiry, access permissions, observation quality and replication opportunity. The fresh route can collect substitute evidence before the historical observation arrives. The archive route must wait for the actual record.

|Policy|Timely success overall|Both inputs already present|Cost per question|Net overall|
|---|---:|---:|---:|---:|
|Collect new evidence|47.3%|64.4%|1.77|1.06|
|One archive lookup|26.5%|59.1%|1.01|0.57|
|Sequential archive search|25.8%|42.4%|1.05|0.50|
|Federated index|53.5%|71.6%|1.36|1.85|
|Index, then collect if missing|66.5%|85.4%|2.05|1.94|
|Both in parallel|69.6%|87.1%|3.08|1.09|

When all three appeared simultaneously at separate institutions, the corresponding timely rates were 58.3%, 51.9%, 31.4%, 64.5%, 81.9% and 85.1%. Index-first had the highest average net in this stress as well. The net lead over index alone in the primary study was only .09. Parallel investigation gained 3.1 percentage points at 1.03 additional units per case. Each timely answer would have to be worth about 33 units for that trade to break even at these rates. The model uses six.

The index improves both technique discovery and record matching. It cannot override permissions. Remote techniques take one period to locate with indexing, four otherwise. Fresh acquisition costs 2.1, takes three periods and can fail. The hybrid waits two periods after locating the technique before commissioning fallback. Indexing costs .45 per case. Lookup includes elapsed search, and unused or failed work is charged. The one-lookup arm considers only observations already present at formulation. [Arrival orders](streamOrders.csv) use O for observation, Q for question and K for technique. Ties are separate. [Panel results](panels.csv) are paired, descriptive comparisons.

## A · The eight clocks

The [timeline](timeline.csv) keeps observation, formulation, recognition, feasibility, rediscovery, activation, resolution and consequential application separately for all 73,728 policy-question histories. A blank is unobserved or unavailable. Compare feasibility against the competing terminal events before counting a feasible opportunity. A future feasibility date after obsolescence is only a potential date. Resolution requires a period after activation and application requires one more. Lags use simulated periods.

**A snapshot at period 16.** After review and before new commitments across 128 histories, the periodic registry had 594 feasible pending questions. Of those, 338 had yet to be noticed. The hybrid registry had 441 pending and 160 unnoticed. Those 160 had been feasible for 1.11 periods on average. A full audit of its remaining live population would cost 167.75 units at .042 per review, about 1.05 per hidden case with perfect identification. This is a modeled audit price, excluding investigation. It says nothing about the number of answerable questions in a real archive. See [snapshot](snapshot.csv).

|Policy|Feasible|Resolved|Applied|Net|
|---|---:|---:|---:|---:|
|A0 Discard, allow independent rediscovery|17.23|8.00|7.46|6.07|
|A1 Preserve and review everything|17.23|16.33|15.74|78.15|
|A2 Expire at ten periods|17.23|5.84|5.60|21.70|
|A3 Reputation priority|17.23|10.01|9.61|46.02|
|A4 Conditional commitments|20.89|19.02|18.40|117.72|
|A5 Review every four periods|17.23|15.52|15.09|95.56|
|A6 Dependency alerts|17.23|11.20|10.79|60.76|
|A7 Capability matching|17.23|12.32|11.77|69.58|
|A8 Complementary questions|25.84|22.94|22.22|143.97|
|A9 Assigned stewardship|17.23|16.13|15.52|87.80|
|A10 Dormancy, alerts and periodic review|17.23|15.98|15.42|97.67|
|A11 Retrospective scheduling oracle|17.23|15.98|15.98|109.49|

These are means per 48-question history. A4 changes financing and A8 creates coordination opportunities. A11 optimizes assignment dates on the original feasible set, so A4 and A8 can exceed it. With two slots per period, the oracle maximizes application value less investigation and carrying costs for a registry with complete knowledge. A1 resolves more but sometimes spends scarce slots on answers that never change a decision.

### Tests and boundary conditions

[Paired screens](tests.csv) use two blocks of 64. H1, H3, H4, H5, H7 and H8 passed. H2 and H6 failed.

* H1 preservation with continuous review cost 2.54 per detection versus 6.44 after discarding, including failed attempts. Reconstructing costs .85 per inspection versus .042 from a retained record.
* H2 alerts lost 34.80 net units against periodic review. At complete dependency coverage the direction reversed, 98.01 versus 95.56. With no usable dependency descriptions, pure alerts fell to −17.89 while the hybrid retained 92.83. See [stress tests](stress.csv).
* H3 linking paired questions added 7.30 resolutions per history. A pair must still be active when it meets. The link supplies coordination only. Each question still consumes its own slot.
* H4 allowing new vocabulary added 3.52 resolutions among questions with observations already present at formulation, against freezing the original vocabulary.
* H5 the third of four subthreshold pledges can unlock funding. This yielded 3.23 additional resolutions among questions lacking individual financing. Commitment arrival is assumed. Investigation costs are charged once.
* H6 fixed expiration saved 6.64 carrying units and lost about 64% of applications. Age was a poor substitute for evidence of obsolescence.
* H7 assigning stewardship added .61 resolutions against the same infrastructure with ordinary periodic review. A9 still earned less net than A5. Stewardship changes review frequency and alert handling together.
* H8 the hybrid held 24.64 live inquiries on average and resolved 92.7% of feasible ones. The finite cohort had no closing feasible queue. In an exploratory 128-period overlap stress, repeating a cohort every twelve periods left .83 waiting on average. Every eight periods left 17.06 and every four left 240.98. This stress queues detected work without expiry or abandonment. It tests pressure on capacity, not indefinite sustainability.

The [lag table](latency.csv) distinguishes observed recognition latency, restricted unnoticed time and waiting for a slot. Each question has six gates. Only 68% have usable dependency descriptions in expectation. Costs include setup, holding, monitoring, inspection and 1.5 per activated inquiry. Applications return 4–14 units. Investigator and institution IDs are labels in A. Availability is modeled via gate dates and pooled throughput. The model does not reconstruct individual calendars. Questions can lose relevance, become impossible or be settled externally. Their remaining external benefits are common to comparison arms and excluded.

## C · The research waiting room

The comparison reuses all 384 OND-051 waiting spells and their actual synthetic creative and transferable-stewardship controls. Three workers per history draw from unresolved A5 questions at period 12. The first implementation allowed a resolution after the local checklist cleared even if funding or another external gate was missing. It is preserved in initialC/ and excluded. Enforcing external feasibility reduced recorded resolutions from 120 to three. Removing ineligible actions also changes subsequent random choices.

|Contribution|Attempted|Verified|
|---|---:|---:|
|Reformulation|242|192|
|Dependency|229|178|
|Observation lookup|223|166|
|Experiment design|203|154|
|Rule out an approach|217|150|
|Recruitment|210|157|
|Verification instrument|230|161|
|Resolution|4|3|

A verified intermediate unit removes one outstanding check exactly once. All cases have a final resolution check. A separate random adoption gate determines whether a later user would otherwise repeat the intermediate work. The resulting potential avoided labor averages 1.40 units per worker. It is excluded from production to avoid claiming the same consequence twice. A cleared checklist alone never supplies authority or funding.

Across mean gaps of 4.06 periods, research returned 8.41 modeled units per worker versus 12.72 for independent creation and 13.68 for transferable stewardship. None delayed the next engagement. Even crediting all modeled avoided labor separately would leave research behind. The waiting workers advance a randomly selected eligible check. They do not optimize downstream value. This standalone overlay does not feed back into the registry experiment. [Contribution receipts](contributions.csv) and [worker comparisons](waitingMeans.csv).

## The shelf

The [Gitwood fixture](inquiry.json) permits no owner, incomplete dependencies and unknown resolution criteria. The [routing prototype](queue_review.py) sends both event matches and elapsed review dates to private review. Neither grants authorization. A failed exploratory attempt can precede full feasibility. The [proposed Future Radio format and pilot](THE-UNANSWERED.md) make a return visit part of the editorial design. The instrument story remains fiction.

Run sh replay.sh with the project NumPy and SciPy environment. The initial oracle heuristic is archived in initial/ and replaced by exact assignment over the baseline feasible dates. checks.py validates temporal order, capacity and uniqueness of verified reductions. No real archive inventory, human research productivity, human time, energy or financial returns were measured. No recording, publication, outreach or spending occurred.
