# Question angles by project type

These are angles to probe, not finished questions. Always turn an angle into a question that names a concrete file, function, number or claim from the student's project. Skip angles that don't apply.

## Contents
- All projects
- Web / backend / full-stack
- Mobile apps
- AI: search, games, CSP, optimization
- Computer vision / image processing
- Data analysis / machine learning
- Graduation-level additions
- Group projects

---

## All projects
- Problem statement vs. what was actually built; features claimed but not implemented.
- The single most important function: what it does, inputs, outputs, failure cases.
- Why this tech stack / library; what they would lose by removing it.
- How they verified it works (tests, manual cases, metrics).
- A hard-coded value, magic number or TODO left in the code.
- Biggest bug they hit and how they found it.
- What part was hardest and what they would redesign.

## Web / backend / full-stack
- Request lifecycle: trace one user action from button click to database and back.
- Authentication and sessions: how passwords are stored, how sessions expire, what stops session theft.
- Authorization: can a student call an admin endpoint by hand?
- Concurrency: two requests for the last seat / same record at the same time; transactions, locks, isolation level.
- Database design: why these tables, normalization, indexes on the hot queries, foreign keys and cascades.
- Validation: what happens with malformed input, very long strings, SQL/script injection.
- API design: status codes, error format, pagination.
- Frontend state: where state lives, what happens on refresh, loading and error states.
- Deployment: environment variables, secrets, Docker, what changes in production.

## Mobile apps
- App lifecycle: what happens when the app is killed or the phone restarts (notifications, background tasks).
- Local storage: schema, migrations between versions, data loss risk.
- Permissions and battery optimization differences across vendors.
- Offline behavior and sync conflicts.
- State management choice and why.
- Release: signing keys, versioning, how updates are delivered.

## AI: search, games, CSP, optimization
- State representation: what a state is, how big the state space is.
- Algorithm choice and alternatives (BFS/DFS/UCS/A*/greedy; minimax vs alpha-beta; backtracking vs local search).
- Heuristic: definition, admissibility, consistency; proof or counterexample.
- Complexity in time and memory; where it blows up in practice.
- Trace the first few expansions on the example in the report.
- Deadlock / dead-state detection (e.g. Sokoban box in a corner).
- Evaluation: how many test instances, what metrics, are comparisons fair (same limits, same machine)? Are timings measured with enough resolution (many `0.0000 s` rows mean the clock is too coarse)?
- Implementation details that trip students: tie-breaking in priority queues, when the goal test happens (on generation vs. on expansion), duplicate states in the frontier.
- For adversarial games: evaluation function design, depth limit, move ordering, pruning gains measured.
- For CSP/SAT: variable/value ordering heuristics, propagation, encoding size.

## Computer vision / image processing
- Pipeline step by step; why each step (color space, threshold, morphology, contours).
- Where each threshold/parameter comes from; sensitivity if it changes by 10%.
- Failure conditions: lighting, night, rain, motion blur, occlusion, scale, similar colors in background.
- False positives vs false negatives; which is worse for this application.
- Tracking: how detections are linked across frames, what happens when an object disappears briefly.
- Evaluation: ground truth, metrics (precision/recall/IoU), how many frames/videos.
- Classical vs deep learning: why this choice, what the trade-off is.
- Runtime: frames per second, could it run in real time? Does the pipeline need future frames (two passes, whole-video voting), which rules out live use?
- Thresholds expressed in pixels or frames: what breaks at another resolution or frame rate?
- Spatial filters (e.g. "signs only appear on the right/top of the frame"): which real objects get dropped?
- Output files: is the video writer always released (try/finally)? Do the submitted output videos actually open?

## Data analysis / machine learning
- Data source, collection date, licensing, sampling bias, representativeness.
- Cleaning decisions: rows dropped and why, outlier rules, missing value handling; effect on results.
- Leakage: preprocessing fitted on the full data before the split, features that leak the target.
- Train/test split, cross-validation, random seed; are reported numbers on the test set?
- Metric choice and baseline; is the improvement meaningful?
- Statistical tests: assumptions checked (normality, equal variance, independence), p-value interpretation, multiple comparisons.
- Correlation vs causation in the conclusions.
- Regression: coefficient interpretation, multicollinearity (VIF), residual diagnostics, log transforms.
- Does the dashboard/report number match the notebook output?
- Large samples: with thousands of rows, normality and significance tests reject almost anything. Does the student read effect size, skewness and Q–Q shape, or only the p-value?
- Which assumption actually matters: OLS assumes normally distributed residuals, not a normal target. Students often confuse the two.
- CV score vs. test score gap: why they differ (a few extreme points can dominate RMSE), and whether the model was chosen before looking at the test set.
- Predicting the raw target vs. a log target: interpretability vs. sensitivity to outliers.

## Graduation-level additions
- Research question and why it is open or useful.
- Related work: 2–3 closest systems or papers and the concrete difference.
- Novelty: what is new versus engineering assembly of existing parts.
- Evaluation design: baselines, ablation, user study, threats to validity.
- Limitations stated honestly and future work.
- Whether the conclusion follows from the evidence.

## Group projects
- The member's own part in depth (most questions).
- Interfaces between parts: how their module talks to others, who decided the contract.
- One question on another member's part: committees check whole-system understanding.
- How work and code review were organized; how conflicts were merged.
- "If your teammate's part failed tomorrow, could you fix it?"
