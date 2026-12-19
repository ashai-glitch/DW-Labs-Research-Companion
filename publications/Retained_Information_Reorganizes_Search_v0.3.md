# Retained Information Reorganizes Search

## A preliminary experimental study of relevance-gated memory in a DPLL-based solver

**Anthony Stephano Hart (ASH)**  
**DW Labs LLC**  
*Human Direction. Intelligence Capabilities.*

**Version:** 0.3 — public research preprint  
**Date:** 19 December 2026  
**Status:** Preliminary, not peer reviewed

Anthony Stephano Hart (ASH)

DW Labs LLC

Human Direction. Intelligence Capabilities.

Public research preprint v0.3 · 19 December 2026


## Abstract

Can retained information reorganize a search process rather than merely retrieve a previously stored answer? This study examines that question in a controlled, synthetic 3-SAT setting. A baseline DPLL-style solver is compared with variants that retain and reuse branch-ordering information across related formulas. Retained information is permitted to order candidate branches; it does not assign variables, expose the planted satisfying assignment, or bypass clause checking. A relevance gate is evaluated as a safeguard against carrying information into workloads where it may be stale or unhelpful.

Three recoverable experimental records are considered. Pilot 008 used disjoint calibration and held-out seed sets across persistent-template, independent-random, and structure-shift workloads. A 50% agreement gate was selected on calibration data and achieved a descriptive equal-weight geometric mean of 0.874× baseline median runtime across the three held-out condition medians; it remained 1.065× baseline on independent-random inputs. Pilot 010 was a reduced-sample scale diagnostic (100 formulas) and Pilot 011 was a larger-count continuation (550 formulas), neither an exact reproduction of the unrecovered Pilot 009 implementation. Pilot 011 reported median per-formula runtime ratios for retained-always of 0.756×, 0.661×, 0.368×, and 0.768× at 36, 50, 75, and 100 variables, respectively; corresponding detector-50 ratios were 0.752×, 0.681×, 0.362×, and 0.723×.

The results are preliminary evidence that retained branch-ordering information can alter search behavior on selected generated workloads. They do not establish general solver acceleration, production savings, a stable scaling law, or any result about P versus NP. Independent replication, stronger solver baselines, non-planted and industrial workloads, and full uncertainty analysis remain necessary.


## 1. Research question and scope

The central question is whether information retained from prior search episodes can reorganize the order in which a solver explores its next search space. The distinction is important: conventional retrieval returns stored content, whereas the mechanism investigated here uses retained information to influence the order of candidate branches in a subsequent search.

This paper reports a bounded computational investigation of that idea. The experimental implementation uses a DPLL-style solver on generated satisfiable 3-SAT instances. The study is not a claim that the underlying approach applies to every search problem, nor that it improves state-of-the-art SAT solving. The research question is operationalized as a comparison of paired solver runtimes and search-work counters under controlled workload conditions.


## 2. Method

The baseline is a DPLL-style solver without cross-instance retained branch-ordering information. The retained-memory variant carries information between formulas and uses it to order candidate branches. The relevance-gated variant consults retained information only when a simple agreement-based relevance score meets a fixed threshold. The retained information does not force variable assignments. The planted satisfying assignment is used only by the generator to ensure satisfiable instances and is not passed to the solver. Returned assignments are checked against every clause.

The workload families include persistent-template sequences, independent-random sequences, and a mid-sequence structure-shift condition. The persistent-template condition is intended to provide repeated structure that may make prior branch-ordering information useful. The independent-random condition tests whether retained information becomes unhelpful when successive instances lack the same structure. The structure-shift condition tests behavior after a change in the generated pattern.

Pilot 008 used 36-variable, 160-clause formulas. Calibration comprised 90 formulas per condition (270 total); held-out evaluation comprised 250 formulas per condition (750 total). Calibration and held-out sets used disjoint seed ranges. The threshold-selection rule was fixed before held-out evaluation: select the threshold minimizing the equal-weight geometric mean of the three condition-specific median runtime ratios. Method order was shuffled per formula, and each method maintained independent memory. The 50% threshold was selected using calibration data.

Pilot 010 and Pilot 011 examined four scale points: 36/160, 50/222, 75/333, and 100/444 variables/clauses. Pilot 010 used 25 formulas per size (100 total), with five seeds and five formulas per seed. Pilot 011 used 200, 200, 100, and 50 formulas at the four respective sizes (550 total). Both used the recovered Pilot 007 solver core and Pilot 008 execution approach. The original Pilot 009 executable, exact generator, and raw results were not recovered; therefore Pilot 010 and Pilot 011 are continuations on the recoverable implementation, not exact reproductions of Pilot 009.


## 3. Results

Pilot 008 held-out median runtime ratios (method runtime divided by paired baseline runtime) were as follows. For persistent-template workloads, retained-always was 0.776× and the selected 50% gate was 0.759×. For independent-random workloads, retained-always was 2.679× and the selected gate was 1.065×. For structure-shift workloads, retained-always was 0.736× and the selected gate was 0.825×. The selected-gate equal-weight geometric mean across the three condition medians was 0.874×. This aggregate is descriptive and is not a statistical significance test. All held-out solver outputs were verified.

Pilot 010 was a reduced-sample diagnostic. Median paired-seed runtime ratios for retained-always at 36, 50, 75, and 100 variables were 1.005×, 0.805×, 0.617×, and 0.669×. Detector-50 ratios were 0.969×, 0.731×, 0.633×, and 0.703×. The report notes that the 100-variable retained condition had a higher median per-seed decision total than baseline (338 versus 529), illustrating that runtime and decision-count behavior did not move uniformly. The small sample is not sufficient to infer a stable scaling law.

Pilot 011 included 550 formulas and 2,200 solver executions. Median per-formula runtime ratios for retained-always were 0.756×, 0.661×, 0.368×, and 0.768× at 36, 50, 75, and 100 variables. Detector-50 ratios were 0.752×, 0.681×, 0.362×, and 0.723×. Detector-70 ratios were 0.998×, 0.935×, 0.972×, and 0.981×. All 2,200 outputs were verified and no decision-cap censoring occurred. These are results for the generated persistent planted-satisfiable workload and recovered implementation, not a general performance guarantee.


## 4. Interpretation

The most consistent interpretation is conditional rather than universal. Retained branch-ordering information was associated with lower median runtime in several persistent-template experiments. Pilot 008 also shows the central risk: retained-always was substantially slower on independent-random inputs, while the selected 50% gate reduced—but did not eliminate—that penalty. The detector therefore appears to be a potentially useful control mechanism, but its present agreement score and thresholds are heuristic and not established as optimal.

The results support further investigation of workload-sensitive memory use. They do not yet show that retained information is intrinsically beneficial across arbitrary search spaces. Nor do they show that the observed runtime differences will transfer to other machines, solver architectures, or practical customer workloads.


## 5. Limitations and threats to validity

The experiments use synthetic planted-satisfiable 3-SAT instances and a simple DPLL-style solver. They do not include industrial SAT instances, difficult unsatisfiable cases, or comparisons against modern CDCL solvers. The generator's planted structure may favor repeated branch-ordering patterns. Pilot 008 includes only five held-out seeds per condition. Pilot 010 is explicitly a reduced diagnostic. Pilot 011 uses larger formula counts but does not reproduce the missing Pilot 009 implementation.

Runtime measurements can be affected by interpreter overhead, CPU scheduling, cache state, thermal conditions, and other local-machine effects. The reports do not provide independent-machine replication, formal confidence intervals, or formal hypothesis tests. Runtime is not a direct measure of energy consumption, financial savings, or production value. The current relevance detector is a simple variable-polarity agreement heuristic; it should not be described as a general semantic relevance detector.


## 6. Conclusions and next experiments

These experiments provide preliminary evidence that retained information can reorganize branch ordering in a DPLL-style search process, with measured benefits on selected generated workloads and a measurable risk when retained information is poorly matched to the current workload. A relevance gate reduced the independent-random penalty in Pilot 008, but did not fully remove it.

The next research stage should be an independently reproducible evaluation with a frozen protocol, a modern CDCL baseline, non-planted SAT instances, hard UNSAT instances, multiple machines, confidence intervals, and solver-work counters. The original Pilot 009 generator, executable, and raw results should be recovered before any direct claim of replication or continuity is made. The detector should be evaluated on a separately preregistered workload family rather than tuned against the existing held-out set.


## Author contribution and attribution

Research direction, core question, and experimental concept: Anthony Stephano Hart (ASH), DW Labs LLC. The study is presented as DW Labs research. Any later technical editing, statistical review, implementation assistance, or independent replication should be separately identified and credited according to the actual contribution. This draft does not assign authorship to an outside collaborator.


## Reproducibility and evidence status

The manuscript is based on the recovered DW Labs Pilot 008, Pilot 010, and Pilot 011 reports. The reports identify formula-level JSON/CSV records and integrity manifests in their respective experiment packages. Those underlying artifacts should accompany a future public release after a file-by-file provenance and privacy review. This manuscript does not claim that all original source code, all historical Pilot 009 artifacts, or all original visual assets have been recovered.

Status: public research preprint v0.3, prepared 19 December 2026. It has not been submitted to a journal or peer reviewed. It contains no proprietary implementation details.


## Acknowledgment of unresolved record

The earlier user-provided summary of Pilot 010 included figures that conflict with the recovered Pilot 010 report. This manuscript uses the recovered report's documented protocol and values and does not merge the conflicting figures. The discrepancy remains open for reconciliation against the original raw output. Pilot 009 remains a distinct, unrecovered record and is not silently replaced by Pilot 010 or Pilot 011.

Table 1. Pilot 008 held-out median runtime ratios

Table 2. Pilot 011 median per-formula runtime ratios


## Related work and research positioning

Retained search state is an established concern in SAT solving. Modern CDCL solvers preserve signals such as variable activity, saved phases, and learned clauses across parts of a search. Research on phase selection examines how prior assignments influence later branching decisions and demonstrates that the value of retained signals depends on solver design and backtracking behavior.

Restart research directly addresses whether search information should persist. Work comparing warm and cold restarts reports that preserving all search information can sometimes leave a solver in a disadvantageous trajectory, motivating selective forgetting. Other research predicts initial branching orders with learned models or uses learned guidance for a limited portion of search before returning control to conventional heuristics. These findings make the present question relevant, while also showing that this manuscript must be positioned as a bounded cross-instance branch-ordering study, not as the invention of memory-based SAT heuristics.

The narrower contribution investigated here is the combination of cross-instance retained branch-ordering information with a simple agreement-based relevance gate, evaluated across persistent-template, independent-random, and structure-shift synthetic workloads. Direct comparison with established CDCL mechanisms remains future work.


## References

Shaw, A., & Meel, K. S. (2020). Designing New Phase Selection Heuristics. In Theory and Applications of Satisfiability Testing (SAT 2020), Lecture Notes in Computer Science, 12178, 72–88. https://pmc.ncbi.nlm.nih.gov/articles/PMC7326467/

Zhang, X., Chen, Z., & Cai, S. (2024). Revisiting Restarts of CDCL: Should the Search Information be Preserved? arXiv:2404.16387. https://arxiv.org/abs/2404.16387

Shirokikh, M., Shenbin, I., Alekseev, A., & Nikolenko, S. (2023). Machine Learning for SAT: Restricted Heuristics and New Graph Representations. arXiv:2307.09141. https://arxiv.org/abs/2307.09141

Eriksson, A., Poesia, G., Bresson, R., Johansson, K. H., & Broman, D. (2026). Learning to Rank the Initial Branching Order of SAT Solvers. arXiv:2603.07176. https://arxiv.org/abs/2603.07176

Li, Z., Chen, S., Wu, G., et al. (2025). Instance Assignment Coverage Feature for Operation Control of SAT Solver. International Journal of Computational Intelligence Systems, 18, Article 70. https://doi.org/10.1007/s44196-025-00798-4


## Public release note

This is a preliminary DW Labs research preprint, not a peer-reviewed article or journal acceptance. The public manuscript intentionally excludes proprietary implementation details. The underlying Pilot 008, Pilot 010, and Pilot 011 reports identify formula-level records and execution artifacts, but those files have not yet been deposited with this manuscript. Pilot 009's original executable, generator, and raw results remain unrecovered. The conflicting earlier summary figures for Pilot 010 remain unresolved; this manuscript uses the values in the recovered Pilot 010 report.


| Workload | Retained always | Selected gate 50% | Interpretation |
| --- | --- | --- | --- |
| Persistent template | 0.776× | 0.759× | Both below baseline |
| Independent random | 2.679× | 1.065× | Gate reduces, not removes, penalty |
| Structure shift | 0.736× | 0.825× | Both below baseline |

| Variables | Retained always | Detector 50% | Detector 70% |
| --- | --- | --- | --- |
| 36 | 0.756× | 0.752× | 0.998× |
| 50 | 0.661× | 0.681× | 0.935× |
| 75 | 0.368× | 0.362× | 0.972× |
| 100 | 0.768× | 0.723× | 0.981× |

---

**Copyright © 2026 Anthony Stephano Hart / DW Labs LLC. All rights reserved.**
This is a preliminary research preprint. It has not undergone peer review.