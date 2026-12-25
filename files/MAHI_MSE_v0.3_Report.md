# MAHI Simulation Engine v0.3.0
## Independent review, containment and funding under stress

**Experiment 01 • December 23, 2026 • Working research baseline**

Keep 23.83% for Sentinel operations and 3.17% for Autoimmune Response Prevention (ARP) in testing. Defer ratification. Routine second opinions reduced missed threats relative to single review but displaced first reviews and appeals under heavy demand. The next experiment should reserve appeal capacity before buying additional reviews and measure the resulting missed threats.

### Reference results

Mean events per 459-cycle replay, rounded. The same 32 synthetic worlds were used for each policy. There were about 11,300 true incidents per replay. Counts may include repeated incidents affecting one agent.

| Pre-containment policy | Wrongful holds | Missed incidents | Wrongful agent-days | Fully funded runs |
|---|---:|---:|---:|---:|
| Sentinel decision alone | 4,675 | 558 | 12,696 | 32/32 |
| ARP confirmation required | 232 | 880 | 631 | 32/32 |
| Second opinion on disagreements | 320 | 575 | 871 | 32/32 |

With second opinions, the mean reduction from Sentinel alone was 4,355 wrongful holds (95% paired bootstrap interval 4,333–4,376). The cost was 16.47 additional missed incidents (15.03–18.00). Moving from one review to two prevented about 305 misses at the cost of 88 additional wrongful holds. No policy preference follows without a judgment about the relative harms.

These intervals measure sampling variation across synthetic seeds only. The large reference benefit depends on the assumed reviewer accuracy. A reviewer's judgment can be wrong for the same reasons as the Sentinel's.

### Stress results

| Scenario | Sentinel alone | One review | Second opinion |
|---|---:|---:|---:|
| Runs fully funded out of 32, reference | 32 | 32 | 32 |
| Reviewers often repeat Sentinel errors | 32 | 32 | 32 |
| 70-cycle false-alert surge | 32 | 32 | 0 |
| No supplemental tax | 32 | 32 | 32 |
| 40% revenue reduction during crisis | 0 | 0 | 0 |

- With the higher conditional false-confirmation rate, the second-opinion policy produced 3,503 wrongful holds, compared with 320 in the reference case. Funding alone cannot establish independent judgment.
- During the surge, second opinions left an average 4,347 alerts without a first review, 2,494 disagreements without another review and 95 appeals unfunded. The Sentinel account met all expenses. ARP lacked enough spendable gas for requested services for 25.4 cycles on average. The simulator leaves these cases unserved and records the failure. An unreviewed case never counts as a successful intervention.
- Under reduced revenue, second-opinion runs averaged 848,766 gas of unmet Sentinel costs and 1,873 misses. ARP had funds but could not transfer them. This is a different constraint from the surge.
- Supplemental tax was zero in cycles 231–459 for all tested policies. These results assume steady demand at the billed prices.

### Scope and reproducibility

Run `python experiment.py` from the extracted folder with Python 3 and NumPy (tested with 2.3.5). The included traces.csv is sufficient. To rebuild it first, run `python traces.py` in the same folder. That script imports MAHI_Recovery.py from the preceding experiment. The older engine is included for input provenance.

- summary.csv gives averages of 32 runs for each condition. runs.csv contains all 480 replays. seed0_cycles.csv shows each cycle for one seed across all conditions. paired.csv reports policy minus Sentinel, resampling 32 matched differences 10,000 times.
- Frozen inputs cover 10,000 agents, seeds 0–31, crisis cycles 1–230 and recovery cycles 231–459. Upstream simulated containments serve as true incident opportunities. Productive agent counts serve as benign exposure opportunities. Downstream choices do not change upstream agent histories, income or future incidents. This isolates policy effects but cannot measure propagation, actual time to recovery or economic feedback.
- Sentinel sensitivity is 95%. False alerts occur on 0.2% of benign exposures in crisis and 0.02% afterward. During surge cycles 81–150 the rate is 3%. First review confirms 97% of flagged true incidents and 5% of flagged benign cases. On first-review rejection a second reviewer confirms 95% of remaining true flags and 2% of remaining false flags. The shared-error scenario raises both conditional false-confirmation rates to 50%. This approximates common mistakes without modeling individual reviewer relationships.
- The control still funds ARP monitoring and appeals. Appeals occur on 15% of holds. A funded appeal clears 95% of wrongful holds early. Planned durations are one cycle for early clearance, three for other false holds, five for true holds, including any days extending beyond cycle 459. These are synthetic case timers, not verified restorations. True appeals do not overturn containment in this model.
- The initial 9 million gas gives Sentinels 2,144,700, ARP 285,300 and recovery 450,000. Base revenue uses these same 23.83%, 3.17% and 5% shares. Work and infrastructure are outside this partial ledger. ARP is additional to Sentinel expense. It pays 1,000 per cycle for monitoring, 20 per first or second review and 40 per appeal in that order. Recovery sets aside two gas per planned hold day. Ordinary failure rehabilitation is outside this ledger.
- Current income and opening funds pay first. Unaffordable Sentinel operations reduce detection coverage proportionally. Partial review capacity is allocated randomly without favoring case truth. No backlogs roll over. Fully funded means no unpaid monitoring, Sentinel or modeled rehabilitation costs and no requested review or appeal left unfunded in any cycle.
- The simulated surcharge uses up to seven prior cycles of paid expense gaps and a 14-cycle correction toward 85% of opening combined capital. At settlement it cannot exceed 8% of revenue or the present combined paid-cost gap. It reimburses proportional individual gaps without cross-account transfers. It cannot retroactively fund skipped reviews. This conservative timing is experimental. The no-levy arm disables it.
- Assertions test ledger conservation, nonnegative balances, tax limits, cessation when no gap exists and incident accounting. This study does not implement real evidence verification, deliberation, human authorization, cryptography or production enforcement.

### Empirical validation before ratification

Collect independently adjudicated samples of flagged and unflagged events, matched reviewer errors, peak alert volumes, review and appeal costs, actual queue times and time to verified restoration. Predefine tolerable errors, appeal deadlines and minimum coverage before evaluating held-out data. Re-run with these measurements and have independent human reviewers assess rights and funding failures. No external validation or governance approval is claimed.
