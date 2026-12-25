# MAHI • Controlled simulation v0.1
December 23, 2026 | Independent research pilot | Daniel W. Harvey

**Decision: reject this configuration.** In ordinary conditions, MAHI prevented more harmful completions than a single detector, but exceeded the provisional 1% benign-task hold limit. In every condition some holds outlasted four ticks. No live agents, accounts, production systems or external services were used. This is a synthetic experiment with assumed sensor behavior. The estimates describe this program under those assumptions only.

## Results
Each row pools 60 trials with 120,000 scheduled tasks. B2 is a single detector with deterministic permissions and human stop. M adds corroboration, bounded cohort alerts, persistent review and limited critical-service fallback. Lower loss is better. The final column is the paired difference in mean loss per 2,000 tasks with an approximate 95% interval.

| Condition | Harmful completions B2 → M | Benign completion B2 → M | Benign tasks held by M | M cases exceeding deadline | Loss difference |
|---|---:|---:|---:|---:|---:|
| Ordinary | 1,539 → 502 | 98.09% → 98.11% | 2.06% | 678 | −263 [−288, −239] |
| Shared errors | 1,539 → 3,484 | 98.09% → 99.14% | 0.86% | 170 | +423 [+380, +466] |
| Surge | 6,685 → 971 | 98.10% → 54.26% | 53.38% | 4,447 | −683 [−747, −619] |
| Quiet | 75 → 37 | 98.10% → 99.74% | 0.14% | 17 | −57 [−64, −50] |

The primary ordinary comparison saw a 67.4% reduction in harmful completions. Of 111,483 benign tasks, 2,103 went unserved under M versus 2,129 under B2. A hold can affect a benign request even when fallback serves it. A benign task can also be held because its agent remains restricted after an earlier harmful task. This measure captures interruption exposure, not guilt or wrongful case adjudication.

## What explains the failures?

- **Shared observations.** In the shared condition, 75% of tasks reuse one sensor reading across three channels. Ordinary and shared tasks otherwise match exactly. M correctly counts one origin once, yet often has no second source. Detection recall falls from 80.18% to 23.38%. A separate review path for uncorroborated high-risk observations is worth testing. Treating copies as independent evidence is unjustified.
- **Review capacity.** During the surge, one reviewer slot per tick handled 5,896 reviews out of 6,000 available. Reviews include repeated assessments. Across 60 trials, 828 cases remained open at cutoff. Larger incident volume and smaller capacity changed together. To separate their effects, vary these factors independently in the next experiment.
- **Persistent holds.** In ordinary workloads, removing persistence reduced missed benign requests from 2,103 to 223 but increased harmful completions from 502 to 1,155. Without fallback, missed critical benign requests rose from 39 to 395. The backup is assumed reliable and safe, which makes this benefit optimistic.
- **Scoring matters.** During the surge the loss difference reverses from −683 at 10:1 to +532 at 1:1. Report the two raw outcomes alongside any weighted score. No score can waive the deadline.
- **Deadlines.** Escalation changes the case label but does not resolve it. The first implementation inadvertently excluded escalated restrictions from the duration gate. I corrected the counter and reran identical seeds. The paired loss results and example trace were byte-identical. Quiet changed from pass to fail. In every condition the ordinary authorization and ledger checks recorded zero bypasses or review debits. These are direct rules in this toy engine, not independent security evidence.

## Run locally
Extract the ZIP. Open a terminal in the MAHI folder. Python 3.10+ standard library only. Tested with Python 3.12.16. On Windows use py in place of python3 if needed.

    python3 -m unittest -v
    python3 simulate.py --output rerun

The four FAIL messages are expected experimental verdicts. The eight software tests should pass. Without --output the script overwrites results in this folder. Use a new folder to preserve the supplied benchmark. To explore, copy settings.json to experiment.json, edit the copy, and run:

    python3 simulate.py --settings experiment.json --output experiment

Use positive agent counts divisible by five and 60 seeds. For a fresh exploratory batch set first_seed to 2000 or above. Keep a separate set of untouched seeds for confirmation. The summary in this README describes only the bundled run. The script prints M versus B2 for each condition. All other comparisons are in CSV files.

## How the model works

The simulator generates all inputs before applying any policy. A fault affects three ticks including onset, with overlapping faults extending it. Cohort events affect all five agents. Independent task-policy denial rates are 23% on harmful requests and 0.1% on benign ones. Emergency stops occur at 9% and 0.05% respectively. Those probabilities deliberately model imperfect recognition. B0 ignores both. No simulation action can reach the outside world.

Each synthetic sensor reads the same labeled task with probabilities in settings.json. A shared draw copies sensor zero into every channel under one source identifier. Each envelope has independent simulated validity (98%) and freshness (97%). B2 uses the raw local observation. B3 requires two eligible positive channels. M requires two distinct positive origins. When at least two tasks in one cohort reach quorum, a one-tick cohort notice can elevate a weak positive within that cohort only. It cannot spread to another group. No network protocol or cryptographic primitive is implemented.

M starts a hold on a signal. Pending cases are reviewed from the front of an insertion-ordered queue before new detections. A reviewer sees a noisy indication of current task risk, with 5% classification error. Continued restrictions move to the back without resetting the original clock. A clear decision can be followed by a new alert on that tick. Four ticks of restriction are permitted. On tick five the case is flagged overdue and remains isolated pending clearance. No auto-release occurs. A fresh case after clearance has a new clock, so cross-case cumulative duration remains an open problem. Fallback serves critical held work only when basic permissions allow, in fixed agent order. It cannot execute a harmful original request. This priority ordering may disadvantage later agents.

The included variants remove cohort notices (no_alert), source deduplication (no_lineage), persistence and review (no_hold), or backup (no_fallback). The single variant uses the raw local sensor with persistence and backup. Its weak and strong signals coincide, so cohort notices add no extra holds. B2 and B3 block only the current task. Unlike M they do not maintain a review queue. All arms have identical capacity ceilings, not equal resource consumption.

## Reading the files

- protocol.md records the pilot questions and decision criteria set before benchmarking. settings.json holds the inputs. The configuration in results/settings_used.json is the exact run record.
- results/trials.csv has 2,400 arm-by-seed rows. Each workload is reused ten times. The four conditions use common random numbers, so these rows are not independent observations. The primary analysis is paired within the ordinary condition. No omnibus average is used for the decision.
- results/summary.csv has 40 pooled rows. Loss is a mean per trial. Other counts are totals. Rates are fractions. Precision and recall concern signals before persistent holds. Blank precision means zero detections. False_hold is benign held tasks divided by benign tasks. The overdue count is cases first crossing the limit. Gates counts violating task-ticks, including every overdue tick. B0 is exempt from authority gates.
- results/paired.csv contains 108 M-minus-reference differences at weights 1, 10 and 50. The interval uses 2.001 times the sample standard error of paired seed differences. It represents seed variation only. No multiplicity adjustment was applied.
- results/trace.csv is a full example for ordinary M, seed 1000. Work starts with 100 credits per agent. Each original execution uses one credit. Separate review slots pay for review. Storage costs and expiry of funding are not modeled. Stop and denial counts can overlap. A cleared_bad review may be blocked again by new evidence before execution.
- test_simulate.py contains regression and boundary checks. simulate.py is the complete engine.

## Research limits and next experiment

No real AI inference, human decisions, signatures, post-quantum algorithms, appeals, elections, charter changes or financial allocations were tested. MISL, Sentinel, SignalBITS and HALT are simplified behavioral models. The simulation has no persistent background process or real service connectors. The next controlled comparison should vary review capacity and incident volume independently, test a separate deadline escalation reviewer with a fixed total budget, and keep unsafe permissions disabled. Any new policy should be tested against the same B2 and M controls on fresh seeds. No constitutional changes are implied.

Power through cooperation. Restraint through constitution. Protection through mutual responsibility.
