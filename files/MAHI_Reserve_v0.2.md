# MAHI v0.2 | Immune reserve pilot
23 December 2026 · Independent research · Daniel W. Harvey

**Decision B** • Carry all unspent immune-system levy gas forward indefinitely. Do not borrow, increase the levy or add discretionary funds. The 79/11/7/3 allocation stays fixed. No other constitutional change is implied.

## What happened

In 60 paired synthetic workloads per row, the reserve supported more service and reduced unmet sustenance during a 100-tick surge. One workload ran out of gas before it could build savings. All 60 reserve runs after 400 quiet ticks had restrictions beyond the four-tick pilot deadline. Funding alone did not resolve the review backlog.

| Quiet ticks | Mean opening reserve | Runs with unmet sustenance during surge | Mean unpaid gas | Benign completion | Completion if unspent gas expires |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 60/60 | 3,569 | 20.52% | 20.31% |
| 50 | 896 | 60/60 | 2,595 | 32.70% | 19.62% |
| 100 | 1,803 | 60/60 | 1,579 | 45.82% | 19.01% |
| 200 | 3,595 | 20/60 | 118 | 62.44% | 17.72% |
| 400 | 7,181 | 1/60 | 67 | 62.62% | 15.17% |

At 400 ticks, carryover saved an average 658 benign requests per surge relative to expiry (approximate paired 95% interval 622–694). It also allowed 9.73 more harmful completions (8.84–10.62) as more tasks ran. With carryover and fixed staffing, completion was 49.65%, with 7.48 harmful completions versus 10.53 with reassignment. These exploratory estimates reflect random workload variation under assumed rules. The same surge seeds are reused across rows. They do not establish real-world rates, a sufficient reserve size or an optimal allocation.

### Why seed 2028 stalled

At quiet tick 18, seven held agents needed 21 gas. Monitoring took 10 of the 30 incoming units. No balance remained to fund a nine-unit review. The queue could grow but could no longer shrink, even with no further incident. The separate recovery balance of 1,292 remained untouched by the immune pool. See outlier.csv. This is a failure of this assumed spending order and price schedule. It does not establish a defect in the levy itself.

For the next experiment, compare the current order with advance funding of essential review capacity inside the existing 3% pool. Measure both unpaid sustenance and late reviews. A review guarantee that merely transfers the shortfall to contained agents would fail the preservation objective. A second test should vary incoming revenue with completed work.

## Model and limits

This offline extension imports the v0.1 synthetic workload generator. It is a funding experiment with changed review and containment logic. Do not compare percentages directly to v0.1. Twenty agents each receive one task per tick. Each of 60 surge seeds (2000–2059) has a corresponding quiet prefix (seed + 10000). Each surge starts with fresh fault draws and inherits open cases, balances and reviewer queues. All three arms use the same draws. There are 900 runs. No actual models, external accounts, payments or production systems participate.

- **Assumed costs and inflows.** A fixed 1,000 hypothetical gas units arrive each tick regardless of throughput. Only the 30 immune and 70 recovery units are accounted for. Work and infrastructure remain outside this ledger. Monitoring costs 10, each held agent needs 3 per tick, and each review costs 9 including any reassigned labor. Unspent immune gas carries forward without a cap except in the expiry control. The recovery pool separately pays 2 per case for escrow administration and 4 per clearance for recovery. These are synthetic charges. Escrow balances per case and actual external outlays are not simulated.
- **Priority and time.** Monitoring, then pooled sustenance, then reviews. Unpaid gas is recorded each tick without arrears or taking gas from the agent. Time advances through HALT. No individual lifespan or consequences of unpaid sustenance are modeled. Recovery cannot cover immune costs. The reimbursement helper requires confirmation, appeal closure and human authorization, capped by available recovery from the responsible party and investigation cost. No cases are adjudicated and no reimbursement revenue enters the benchmark.
- **Review capacity.** Two baseline slots per quiet tick, one in surge. Up to three additional available odd-indexed noncritical agents serve as qualified reviewers. Their original work is deferred. The fixed arm disables reassignment. Review uses the v0.1 noisy current-risk signal, with unresolved cases rotated to the queue tail. No clearance takes effect on the review tick. Restrictions remain in effect past deadline for safety and count as late. Two critical fallback slots per tick are assumed available. No actual human or tribunal makes decisions.
- **Evidence.** Duplicate origins count once. Eligible positive observation weights are 4, 3 and 3. Two origins and at least 6 points isolate, 9 or more halt. A single source prompts observation or a one-tick deferral when four or more agents signal. An external stop or permission denial immediately blocks and opens a case. This simplified grouping of denials with stops can overstate the queue. Isolation and HALT both block the original request. This tests a simplified graduated policy without a separate simultaneous-containment ceiling. Weights, prices, menu of warmups and reviewer rules are exploratory assumptions.
- **Scope.** No study of actual intent, cryptographic strength, evidence independence across real providers, elections or formal appeals. No authorization for deployment. The primary practical question remains whether a cold-start system can pay both continuing sustenance and timely review under the fixed levy.

## Reproduce

Extract the archive and open a terminal in MAHI_v02. Python 3.10+ standard library. Tested on 3.12.16. On Windows substitute py for python3. Copy the folder before changing any inputs.

    python3 -m unittest -v
    python3 reserve.py

The second command overwrites trials.csv, summary.csv, paired.csv and ledger.csv. The bundled outlier.csv is a fixed diagnostic trace for seed 2028 with 400 quiet ticks. To recreate it, use play with those rows and an empty trace list, as in test_outlier, and save that list via save. The included simulate.py is the unchanged v0.1 dependency. Run reserve.py for this pilot. Price assumptions are in PRICES, workload settings in settings.json. The v0.2 driver explicitly selects its own seeds, warmup lengths and surge duration.

The summary reports mean surge totals per seed except short_runs (count of runs with unpaid sustenance), benign_completion (pooled percent), opening and closing balances, and peak (mean maximum held). Gap is unpaid gas. Late_ticks counts restricted agent-ticks beyond the deadline. Unfunded_reviews counts available but unaffordable review opportunities, including repeat opportunities. Unresolved counts remaining cases at cutoff. Harm counts simulated harmful completions. Paired differences are reserve minus reference with a t multiplier of 2.001 across 60 seeds. Ledger.csv follows seed 2000 with 100 quiet ticks.
