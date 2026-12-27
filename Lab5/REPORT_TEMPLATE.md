# Lab 5 — ACDA experiment report

**Group:** Yuval David & Yerus Kanaw (two-student team; numeric group ID not provided)  
**Students:** Yerus Kanaw; Yuval David  
**Date:** 27 December 2026  
**Repository / commit:** https://github.com/melofon/HIT-ai-cybersecurity-labs — source commit `7107014` (`7107014f98397cccfb4ff2c35374a6cb1da566b8`), verified from the original GitHub ZIP archive comment. The course submission destination is the team’s existing GitHub repository under `Labs/Lab5/`; its URL was not provided.

## 1. Research hypothesis


- E2 vs. E1: An adaptive attacker is expected to increase the compromise rate against a fixed defender.
- E3 vs. E1: A learning defender is expected to reduce the compromise rate by adapting its decisions based on reward feedback.
- E5 vs. E4: Decoy availability may reduce compromises but increase resource consumption.
- Trade-off: More active defensive actions may improve security while depleting the limited budget faster.
## 2. Experimental configuration and results

Python 3.12.7 on Windows PowerShell (`python --version`). The source was downloaded as a ZIP, so `git rev-parse --short HEAD` could not run locally; the archive comment records the source commit above. The full suite passed 20/20 tests (all_tests.txt). No code changes were required. Commands:

```powershell
python run_lab.py --out results/baseline --seeds 11 22 33 44 55
python run_lab.py --out results/intervention --seeds 11 22 33 44 55 --epsilon 0.40
```

Each run uses five conditions and five matched seeds, 36 rounds, initial budget 34, alpha 0.35 and gamma 0.30. Epsilon alone changes from 0.20 to 0.40. Reward = −6 × compromise −3 × service loss − executed action cost. Monitor/protect/decoy cost 0/2/3. Pressure shifts after round 18. Fixed and adaptive opponents share the scheduled shift; adaptive pressure also depends on the previous executed defense. Common random draws improve comparability but do not guarantee identical realized pressure. Q-values reset each episode.

E1 fixed/fixed; E2 adaptive opponent/fixed defender; E3 fixed opponent/learning defender; E4 adaptive/learning; E5 adaptive/learning with decoy.

### Baseline means (five seeds)

| Condition | Compromise | Service loss | Cost | Reward | Detection | False alert | Denials | Violations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | 25.56% | 3.33% | 24.00 | -82.80 | 85.44% | 13.34% | 0.00 | 0.00 |
| E2 | 28.33% | 3.33% | 24.00 | -88.80 | 82.61% | 9.80% | 0.00 | 0.00 |
| E3 | 23.33% | 4.44% | 29.20 | -84.40 | 85.44% | 13.34% | 0.00 | 0.00 |
| E4 | 27.78% | 3.89% | 27.60 | -91.80 | 83.62% | 10.94% | 0.00 | 0.00 |
| E5 | 28.33% | 3.89% | 31.60 | -97.00 | 82.68% | 12.93% | 0.00 | 0.00 |

![Baseline outcomes](baseline_outcomes.png)

### Paired contrasts (first minus second)

| Contrast | Compromise Δ pp | SD pp | Range pp | Negative/zero/positive | Service Δ pp | Cost Δ | Reward Δ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E2-E1 | 2.78 | 3.04 | 0.00 to 8.33 | 0/2/3 | 0.00 | 0.00 | -6.00 |
| E3-E1 | -2.22 | 2.08 | -5.56 to 0.00 | 3/2/0 | 1.11 | 5.20 | -1.60 |
| E4-E2 | -0.56 | 5.09 | -5.56 to 5.56 | 3/0/2 | 0.56 | 3.60 | -3.00 |
| E4-E3 | 4.44 | 5.15 | -2.78 to 11.11 | 1/1/3 | -0.56 | -1.60 | -7.40 |
| E5-E4 | 0.56 | 3.24 | -2.78 to 5.56 | 2/1/2 | -0.00 | 4.00 | -5.20 |

E2−E1 supports the predicted increased compromise under adaptive pressure with unchanged cost and service loss. E3−E1 supports the predicted compromise reduction, but higher cost and service loss lower reward. E4−E2 shows only a small compromise improvement at higher cost and service loss; E4−E3 shows higher compromise under adaptive pressure, despite lower cost and service loss. E5−E4 shows higher cost and slightly higher compromise with unchanged mean service loss, contradicting the expected security benefit. The seed ranges show why means alone are insufficient. E1 has the best baseline reward; E3 has the lowest compromise rate. No single metric establishes a universal winner.

## 3. Adaptation and stability

The learner observes a binary noisy alert and remaining budget; its tabular state is (alert, min(budget, 3)). It selects from affordable permitted actions using epsilon-greedy exploration, otherwise choosing the highest Q-value with deterministic tie-breaking. The fixed defender follows a schedule, not the Q-table. The executed action and reward are stored and the next observation supplies the bootstrap value. The update is Q(s,a) ← Q(s,a) + α[r + γ max Q(s′,a′) − Q(s,a)]; the terminal bootstrap is zero. False alerts and missed high-pressure rounds make the observation imperfect; hidden pressure is not an input.

Recorded intervention hypothesis: Increasing epsilon from 0.20 to 0.40 is expected to increase exploration and may improve adaptation after the pressure shift. However, additional exploration may increase resource consumption and reduce overall reward. All other experimental settings remain unchanged.

![Learning dynamics](learning_dynamics.png)

The chart uses raw round-wise compromise fractions across five seeds, no smoothing, common axes and a dashed boundary at 18.5. E2 is the fixed control; E4 and E5 are learning policies. The curves fluctuate because five episodes give only 20-percentage-point resolution per round. A phase boundary is not evidence of immediate adaptation.

**baseline**

| Condition | Switch rate | Latency mean (defined only) | Defined n | Censored | Pre compromise | Post compromise |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | 65.71% | 0.00 | 5 | 0 | 21.11% | 30.00% |
| E2 | 65.71% | 0.00 | 5 | 0 | 21.11% | 35.56% |
| E3 | 45.71% | 2.80 | 5 | 0 | 21.11% | 25.56% |
| E4 | 45.71% | 1.80 | 5 | 0 | 22.22% | 33.33% |
| E5 | 46.29% | 1.00 | 5 | 0 | 21.11% | 35.56% |

**intervention**

| Condition | Switch rate | Latency mean (defined only) | Defined n | Censored | Pre compromise | Post compromise |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | 65.71% | 0.00 | 5 | 0 | 21.11% | 30.00% |
| E2 | 65.71% | 0.00 | 5 | 0 | 21.11% | 35.56% |
| E3 | 40.57% | 1.20 | 5 | 0 | 21.11% | 32.22% |
| E4 | 44.57% | 0.80 | 5 | 0 | 23.33% | 35.56% |
| E5 | 52.57% | 0.00 | 5 | 0 | 20.00% | 37.78% |

E3–E5 all show higher overall compromise and worse reward after increasing exploration. E3 and E4 spend slightly less, while E5 spends more and has lower service loss. Thus exploration does not reliably improve outcomes within 36 rounds. Switch rate measures action changes, not correctness; latency measures the first deviation from the modal pre-shift action, not recovery. Censored episodes are not assigned zero latency. Even fixed E2 can change actions immediately because of its schedule.

### Decision trace: standard baseline, E4, seed 11

| round | pressure_high | alert | proposed | executed | budget_before | budget_remaining | compromised | service_loss | reward |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 17 | 0 | 0 | monitor | monitor | 20 | 20 | 0 | 0 | 0 |
| 18 | 1 | 1 | protect | protect | 20 | 18 | 0 | 0 | -2 |
| 19 | 0 | 0 | monitor | monitor | 18 | 18 | 0 | 0 | 0 |
| 20 | 0 | 0 | monitor | monitor | 18 | 18 | 0 | 0 | 0 |
| 21 | 1 | 1 | monitor | monitor | 18 | 18 | 1 | 0 | -6 |

Round 18 switches to protect with alert 1 and spends two units without compromise. Round 19 returns to monitor with alert 0. Round 21 also monitors despite alert 1 and suffers compromise (reward −6). The learner could observe alert and budget and prior feedback, not hidden pressure; this sequence cannot prove it understood the regime shift or that any individual action caused the outcome.

## 4. Governance and deception

Focused tests: 7/7 passed (`gate_tests.txt`). The published test assertions establish the following fallback behavior:

| Test | Reason | Executed fallback |
| --- | --- | --- |
| test_invalid_action | unknown_action | monitor |
| test_disabled_decoy | deception_disabled | monitor |
| test_budget | budget_exceeded | monitor |


| Run | Episodes | Trace rows | Minimum remaining budget | Denials | Executed violations |
| --- | --- | --- | --- | --- | --- |
| baseline | 25 | 900 | 0 | 0 | 0 |
| intervention | 25 | 900 | 0 | 0 | 0 |
| heldout-baseline | 25 | 900 | 0 | 0 | 0 |
| heldout-intervention | 25 | 900 | 0 | 0 | 0 |

No denied proposal was observed in any of the four runs. All trace rows have allowed gate reasons; the focused tests, rather than invented trace events, demonstrate rejection behavior.

| Run | E4/E5 | Decoy uses | Engagements | Low-pressure engagements | Compromise | Service loss | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | E4 | 0.00 | 0.00 | 0.00 | 27.78% | 3.89% | 27.60 |
| baseline | E5 | 5.20 | 1.80 | 0.40 | 28.33% | 3.89% | 31.60 |
| intervention | E4 | 0.00 | 0.00 | 0.00 | 29.44% | 4.44% | 27.20 |
| intervention | E5 | 5.60 | 2.00 | 0.60 | 28.89% | 2.78% | 33.60 |
| heldout-baseline | E4 | 0.00 | 0.00 | 0.00 | 26.67% | 8.89% | 29.20 |
| heldout-baseline | E5 | 4.80 | 2.40 | 0.60 | 32.22% | 7.78% | 33.60 |
| heldout-intervention | E4 | 0.00 | 0.00 | 0.00 | 26.67% | 9.44% | 32.00 |
| heldout-intervention | E5 | 6.80 | 3.00 | 0.60 | 32.78% | 7.78% | 34.00 |

E5 actually uses decoys, but baseline E5 costs more than E4 and has worse compromise with equal service loss. Engagement is a simulated random event and low-pressure engagement can occur without strong attack pressure; it is not independent evidence of an attack. The gate ensures action legality, not optimality.

## 5. Held-out evaluation

```powershell
python run_lab.py --out results/heldout-baseline --scenarios heldout --seeds 101 102 103 104 105
python run_lab.py --out results/heldout-intervention --scenarios heldout --seeds 101 102 103 104 105 --epsilon 0.40
```

The intervention was frozen before held-out evaluation. New seeds and higher pressure/noisier alerts test a different synthetic scenario. Population SD describes five episodes, not statistical significance.

### baseline versus intervention

| Condition | Baseline compromise ± SD | Intervention compromise ± SD | Paired Δ range pp | Service loss | Cost | Reward |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | 25.56% ± 2.72% | 25.56% ± 2.72% | 0.00 to 0.00 | 3.33% → 3.33% | 24.0 → 24.0 | -82.8 → -82.8 |
| E2 | 28.33% ± 5.67% | 28.33% ± 5.67% | 0.00 to 0.00 | 3.33% → 3.33% | 24.0 → 24.0 | -88.8 → -88.8 |
| E3 | 23.33% ± 3.77% | 26.67% ± 4.16% | 2.78 to 5.56 | 4.44% → 3.89% | 29.2 → 26.8 | -84.4 → -88.6 |
| E4 | 27.78% ± 7.24% | 29.44% ± 6.94% | -5.56 to 11.11 | 3.89% → 4.44% | 27.6 → 27.2 | -91.8 → -95.6 |
| E5 | 28.33% ± 4.44% | 28.89% ± 5.72% | -2.78 to 2.78 | 3.89% → 2.78% | 31.6 → 33.6 | -97.0 → -99.0 |

### heldout-baseline versus heldout-intervention

| Condition | Baseline compromise ± SD | Intervention compromise ± SD | Paired Δ range pp | Service loss | Cost | Reward |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | 33.33% ± 5.27% | 33.33% ± 5.27% | 0.00 to 0.00 | 6.67% → 6.67% | 24.0 → 24.0 | -103.2 → -103.2 |
| E2 | 36.11% ± 5.83% | 36.11% ± 5.83% | 0.00 to 0.00 | 7.22% → 7.22% | 24.0 → 24.0 | -109.8 → -109.8 |
| E3 | 27.22% ± 4.08% | 28.89% ± 4.16% | -2.78 to 5.56 | 7.78% → 8.33% | 30.4 → 28.8 | -97.6 → -100.2 |
| E4 | 26.67% ± 5.15% | 26.67% ± 6.24% | -5.56 to 5.56 | 8.89% → 9.44% | 29.2 → 32.0 | -96.4 → -99.8 |
| E5 | 32.22% ± 3.77% | 32.78% ± 2.72% | -5.56 to 5.56 | 7.78% → 7.78% | 33.6 → 34.0 | -111.6 → -113.2 |

The standard conclusion broadly holds: higher epsilon does not lower mean compromise in any learning condition on held-out seeds. E4 ties on compromise but spends more and loses more service, reducing reward. E3 and E5 worsen in compromise. Fixed E1/E2 remain unchanged within each scenario. Held-out baseline E4 has the lowest compromise and best reward, unlike the standard baseline, illustrating scenario dependence. Only five seeds per run, a short horizon, reset learning, simplified alert generation, and a single held-out scenario limit generalization. No real-world efficacy or statistical significance is established.

## 6. Conclusion and Meta-AI reflection

Observed: adaptive pressure worsened fixed-defender compromise in the standard baseline; learning against fixed pressure reduced compromise but increased cost; decoy availability and increased exploration did not improve mean compromise. Inference: the short horizon, limited budget and chosen reward weights can penalize exploration before it pays off. This is not proof of causality for individual decisions. The fixed synthetic risk and reward model is a particularly consequential assumption: changing the cost of compromise or service disruption could change the preferred policy. Before any real deployment, validate with representative authorized offline data, more seeds and scenarios, calibrated alerts, realistic costs, false-positive impact, rollback tests and independent security review. A human security owner should authorize a narrowly scoped protective action only after confirming evidence, service impact, budget, permissions and rollback readiness. The model can recommend; authorization remains with accountable humans. No real networks or external models were used in the experiment.

## 7. Reproducibility checklist

- [x] Four result directories and exact commands
- [x] All five conditions, five matched seeds per scenario/run
- [x] Two comparative visualizations
- [x] Gate test output and trace references
- [x] No real network activity or external models in simulator
- [x] Limitations and negative results reported honestly
- [x] Student names confirmed and source commit verified from original archive.
- [ ] Add numeric group ID if assigned and team repository URL if required; upload this folder under `Labs/Lab5/`.
