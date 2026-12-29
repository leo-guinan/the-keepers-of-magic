# Mathlete Combine • Beat Your Own Answer

Private pilot. A fixed four-wire network must sort every tuple over {0,1,2,3}. Each ordered wire pair compares the indicated positions, placing the smaller value first. Quality cost is the number of comparisons. The independent verifier enumerates all 256 inputs and compares with sorted output. A score does not certify other input domains.

1. A referee observes attempts and timestamps the start. Save the ordered list through the first pass as JSON with key `attempts`. Each attempt is an array of pairs. Run `python3 /path/to/event.py freeze input.json` in a fresh private directory. The exclusive record stores the verifier digest, first answer and cost.
2. The referee keeps that record and a hidden JSON array of twelve fallback trials fixed before further play. Use a common, independently prepared fallback for each matched cohort. Commit its SHA-256 as `tailHash`.
3. Record a forecast of additional comparisons saved on the completed twelve-trial reference path, including the participant's prefix. Submit `forecast`, `budget` (integer 0–12) and `tailHash` in a separate JSON file using the predict action.
4. Charge .12 per attempted revision including failures. Unspent authorization is returned. Stop at any point, including immediately. Record trials, their timestamps and reasons for stopping. Preserve unsuccessful alternatives.
5. Referee runs the score action with JSON fields `trials`, `tail` (path to the committed fallback) and optional `transferReceipt`. Run without Python optimization flags. Example workflow and overwrite checks are in test_event.py. Local exclusive files and linked digests require independent custody. They do not prevent a person controlling the directory from rewriting history.

Report attempts to correctness and separately measured elapsed time, original and final cost, expenditure, absolute forecast error, structural diversity, transfer evidence and stopping regret. Networks differing only by ordering disjoint operations share a structure. Have an independent reviewer validate reuse or corroboration before awarding transfer credit. Missing evidence stays unknown. Rank net savings separately from evidence quality. Regret compares net savings with the best prefix on the submitted plus fallback path, never an assumed personal future.

## Referee answer and boundary

Four distinct values have 24 possible input orders. Four binary comparisons distinguish at most 16 outcomes. Five comparisons suffice as verified by the example in combine.py. Stopping at five therefore has a defensible proof. In the fixtures improving six to five on one trial earns .88. Stopping immediately at five earns zero with zero regret. Twelve fruitless revisions earn −1.44. This bounds quality improvement only. Teaching or corroborating an answer needs separate evidence of value.
