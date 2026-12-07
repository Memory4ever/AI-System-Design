# 2026-07-30 supplement — 2026-11-14

Ownership: author `/root/jul30_supp_author_nov14`; independent sole reader `/root/jul30_sole_reader_nov14` owns only REVIEW_20261114.md. Target supplement: 2026-07-29 Beijing natural day. Old 38 full candidate rows, dates, scores, URLs, hour window and whole old §4 are unchanged; BASELINE_20261114.md is byte-identical to start README (66422 B; SHA-256 029a7c46c775c1b7723d1d103a116cc1da559598b3a93676bb1e1b53d48c56f5).

## A01 — first admission calibration (date qualification not yet complete)

Discovery: live DataCite exact DOI prefixes 2607.24*, .25*, .26*, each page[size]=1000, total=1000/one page. Registered filter 2026-07-28T16:00 to 2026-07-29T16:00 UTC; topics cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA. This broad title NAV is not an all-item closure queue, not an assertion of public dates and not all-science coverage. Prior 2026-07-29 candidate IDs used only for identity dedup; prior rejected pool judgments not reused.

### 2607.24996

P: 持续RL的硬重置恢复plasticity却可能崩溃 → 按低utility把权重部分拉回初始化、强度连续校准 → 比较保留plasticity和峰值性能时应把重置幅度作为独立选择。拟2+1+2=5标准，尚未证据审阅。

URL https://arxiv.org/abs/2607.24996v1
Title:Calibrated Partial Resets: Preventing Policy Collapse in Continual Reinforcement Learning

            Abstract:Neural networks are hindered by accumulating dormant neurons and loss of expressivity throughout training, particularly in non-stationary data settings, such as continual supervised and reinforcement learning. Recently, neuron resets have been used to maintain gradient flow and restore plasticity. However, full unit reinitialization often sacrifices peak performance and can destabilize training, leading to policy collapse.
To preserve plasticity without destabilizing training, we propose Calibrated Partial Resets (CPR), an optimizer that periodically pulls low-utility neurons toward their initialization, with pull strength scaled by each neuron's utility. Unlike binary reset methods, partial resets avoid brittleness; unlike uniform decay, calibrated utility-scaling concentrates adjustment on the units that need it most.
Among compared methods, only CPR avoids policy collapse over 400M training steps in SlipperyAnt, and it outperforms prior decay and reset-based methods on Continual MetaWorld and Continual MinAtar benchmarks. Ablations reveal a tunable trade-off between plasticity and peak performance, highlighting utility-scaled reinitialization as a promising direction for continual learning.


      Submission history From: Luc McCutcheon Mr. [view email]          [v1]
        Mon, 27 Jul 2026 18:53:00 UTC (3,005 KB)


### 2607.26057

P: OPD沿失败学生prefix继续给监督 → continuation asymmetry触发短teacher leg后交还学生 → 应比较局部teacher接管与纯学生on-policy监督的预算/分布偏移取舍。拟2+2+2=6标准，尚未证据审阅。

URL https://arxiv.org/abs/2607.26057v1
Title:Pass the Baton: Trajectory-Relayed On-Policy Distillation

            Abstract:On-policy distillation (OPD) grounds token-level supervision in the student's own trajectory, yet suffers from prefix failure: once the student commits to a wrong reasoning direction, all subsequent generation builds on this deviation, producing misdirected continuations that elicit unreliable supervision and waste compute. We identify a teacher-student continuation asymmetry on failed prefixes, where the teacher tends to redirect while the student continues along the original direction, and convert it into a label-free handoff trigger in Relay On-Policy Distillation (Relay-OPD). During training, Relay-OPD constructs relay trajectories by letting the teacher briefly take over at detected trigger points to produce a teacher leg, after which the student resumes and is optimized on the resulting trajectory. A limited relay budget concentrates intervention on critical early positions while limiting departure from the student policy. With a Qwen3-4B-Instruct-2507 teacher and Qwen3-0.6B/1.7B-Non-Thinking students on eight mathematical reasoning benchmarks, Relay-OPD achieves the best or second-best results on every benchmark, outperforming standard OPD by +5.73% and the strongest baseline FastOPD by +1.49% on average for 1.7B, with consistent gains at 0.6B. Training trajectory length is reduced by over 50%.


      Submission history From: Haolei Xu [view email]          [v1]
        Tue, 28 Jul 2026 17:59:46 UTC (1,593 KB)


### 2607.26001

P: SAM的小扰动依赖几何且Muon外步不决定内步 → layerwise spectral inner perturbation结合矩阵outer optimizer → 应分开选择内层鲁棒几何与外层更新。拟2+1+2=5标准，局部ViT/ResNet不冒LLM收益。

URL https://arxiv.org/abs/2607.26001v1
Title:Sharpness-Aware Minimization and Muon: Robustness under the Spectral Norm

            Abstract:Sharpness-Aware Minimization (SAM) aims to improve generalization by encouraging insensitivity to small, worst-case parameter perturbations. However, the notion of a "small" perturbation is inherently geometry-dependent: while existing SAM variants have explored a wide range of choices, a clear perspective on which geometries are most effective in practice remains elusive. Recent work on matrix-aware optimization, particularly the Muon optimizer, suggests that respecting the matrix structure of hidden-layer weights can lead to strong empirical performance. Motivated by this, we study matrix-aware geometry in both stages of SAM: we introduce a layerwise spectral inner perturbation for matrix-valued hidden-layer parameters and combine it with either AdamW/SGDW or Muon in the outer update. Across ImageNet-1K experiments on ViT-Small/16 and ResNet-50, we find that the combination of a spectral inner step with a Muon outer step performs consistently strongly, achieving the best validation accuracy on both models among the evaluated methods.


      Submission history From: Wenzhi Zhong [view email]          [v1]
        Tue, 28 Jul 2026 17:18:11 UTC (141 KB)


### 2607.24984

N: 题摘明确是地震catalog应用既有GraphRAG与提示修补，目标是地震问题解答；AI for Science暂缓，不借RAG owner重新引入。无需为排除项恢复日期。

URL https://arxiv.org/abs/2607.24984v1
Title:Automatic Knowledge Graph Construction and Query for Earthquake Catalogs

            Abstract:In recent years, the number of events in earthquake catalogs has significantly increased due to the utilization of more effective deep learning based detectors and phase pickers but answering open ended questions such as what characterizes this sequence? remains constrained by rigid spatiotemporal windowing and subjective expert interpretation. We present the first systematic application of graph based retrieval augmented generation GraphRAG directly to raw, tabular catalog records across three independently featured catalogs, a reservoir adjacent swarm, the 2019 Ridgecrest tectonic sequence, and the 2021 Maduo Mw7.4 aftershock sequence. Without the need for manual data structuring, the pipeline builds structurally complete, queryable knowledge graphs for all three. Rigorous evaluation individually verified against catalog derived ground truth and a rule based reference graph exposes failure modes, and four seismology informed prompt fixes eliminate all targeted fabrications while sharply improving mechanism reasoning. A vector RAG baseline demonstrates the graph layers distinctive value, catalog wide summarization and temporal stage comparison. In addition, we have identified two main pitfalls that need attention. GraphRAG thus offers a practical, transferable, near zero cost query interface for earthquake catalogs, where careful prompting ensures the results are consistently accurate and trustworthy.


      Submission history From: Yuxin Zhou [view email]          [v1]
        Mon, 27 Jul 2026 18:39:05 UTC (13,508 KB)
            [v2]
        Wed, 11 Nov 2026 21:40:50 UTC (3,492 KB)


### 2607.24814

N: 题摘是既有Qwen2.5/QLoRA的地区诊断应用及RAM验证，没有新模型/训练/推理机制；医疗领域应用不靠低RAM数字准入。日期未核不影响排除。

URL https://arxiv.org/abs/2607.24814v1
Title:Aletheia: An Offline-First Clinical Decision Support System for Differential Diagnosis in Low-Resource Healthcare Settings

            Abstract:Access to specialist clinical expertise remains severely limited across sub-Saharan Africa, where physician-to-patient ratios can fall below 1:25,000 in rural settings. Existing AI-assisted diagnostic tools predominantly require reliable internet connectivity and high-specification hardware, rendering them impractical for frontline healthcare workers in district hospitals and health centres. This paper presents Aletheia, an offline-first clinical decision support system designed for low-resource healthcare contexts across sub-Saharan Africa. Aletheia is built upon Qwen2.5-3B-Instruct, fine-tuned using Quantised Low- Rank Adaptation (QLoRA) on a curated dataset of 27,000 clinical reasoning samples spanning 50 disease conditions with elevated prevalence in East Africa. Evaluation demonstrates a Top-1 diagnostic accuracy of 80.0%, Top-3 accuracy of 100.0%, BERTScore-F1 of 0.909, and METEOR of 0.467 across ten representative clinical case categories. The system achieves an Expected Calibration Error (ECE) of 0.275 and passes the Africa Deep Tech Challenge 2026 (ADTC 2026) memory budget constraint of 7 168 MB, achieving a peak inference RAM of approximately 3 630 MB on the standardised benchmark laptop. These results demonstrate the feasibility of deploying large language model-based clinical reasoning at the primary care level in resource-constrained settings without cloud infrastructure.


      Submission history From: Joseph Walusimbi [view email]          [v1]
        Tue, 14 Jul 2026 13:44:20 UTC (1,258 KB)
            [v2]
        Wed, 2 Sep 2026 17:17:07 UTC (847 KB)
            [v3]
        Fri, 4 Sep 2026 07:54:17 UTC (849 KB)


### 2607.24999

Pending identity/version: live abs/v1给CogArena，而DataCite title为CogBattery；有后续v2，不能用当前abs摘要冒历史exact-v1内容。需精确v1 HTML恢复，仅身份/潜在准入，不已入选。

URL https://arxiv.org/abs/2607.24999v1
Title:CogArena: A Multimethod Evaluation of Cognitive Ability Structure in Large Language Models

            Abstract:LLM cognitive scores are increasingly summarized as per-ability profiles whose dimensions should converge across tasks, respond selectively to matched interventions, and generalize beyond the models used to define them. We introduce CogArena, a procedurally generated 13-paradigm benchmark built around a multimethod framework for determining when cognitive-task scores warrant dimensional labels across five theory-motivated groupings. Across 55 open-weight models, nearly all paradigm correlations are positive and a common axis explains about half the variance. The within-grouping advantage is small, scoring-sensitive, and uncertain across model families. In a separately frozen, fully crossed study across 12 models from six families, targeted scaffolds show a small matched-grouping advantage, but no scaffold-specific contrast survives multiplicity correction and selectivity does not improve held-out-family prediction. The frozen confirmation criterion fails. A post-hoc alternate-wording replication produces a smaller positive estimate and again fails. Together, these results support a boundary conclusion. Theory-aligned prompting produces a small in-battery diagonal tendency, but the present evidence does not establish stable five-dimensional profiles. CogArena provides a workflow joining behavioral signatures, covariance, matched interventions, and out-of-family prediction before cognitive labels are attached to model scores.


      Submission history From: Dengzhe Hou [view email]          [v1]
        Mon, 27 Jul 2026 18:56:13 UTC (957 KB)
            [v2]
        Fri, 30 Oct 2026 13:55:34 UTC (855 KB)
hed-grouping advantage, but no scaffold-specific contrast survives multiplicity correction and selectivity does not improve held-out-family prediction. The frozen confirmation criterion fails. A post-hoc alternate-wording replication pro
hed-grouping advantage, but no scaffold-specific contrast survives multiplicity correction and selectivity does not improve held-out-family prediction. The frozen confirmation criterion fails. A post-hoc alternate-wording replication pro
hed-grouping advantage, but no scaffold-specific contrast survives multiplicity correction and selectivity does not improve held-out-family prediction. The frozen confirmation criterion fails. A post-hoc alternate-wording replication pro


### 2607.24786

P provisional: 全局对齐池化损失空间细节→冻结backbone中间token加audio-query pooling→是否重训局部表示或复用中间层改变。v1早于本窗大量，日期资格待恢复；不能当确定Jul29候选。

URL https://arxiv.org/abs/2607.24786v1
Title:Unlocking Spatial Grounding in Large Audio-Visual Retrieval models

            Abstract:Weak supervision sets a practical regime for audio-visual sound source localization as dense spatial annotations are costly to obtain at scale. The task, however, remains challenging, as models must locate sound sources from temporally aligned audio-visual data without pixel-level supervision. Recent large-scale audio-visual retrieval models, trained at unprecedented scale, encode rich multimodal structure. We show their latent representations, though optimized for global alignment, can nonetheless enable fine-grained spatial grounding. While spatial detail is progressively lost in the upper layers of retrieval backbones due to global pooling, intermediate visual tokens retain highly structured spatial information. To exploit this, we introduce LAIP (\emph{Localization via Audio-Informed Pooling}), a framework that employs a lightweight \emph{Audio-informed Spatial Pooling} (AiSP) to replace the standard global aggregation module. By using frame-aligned audio to query intermediate visual tokens, LAIP recovers localized spatial information that is otherwise discarded by the frozen retrieval pipeline. Our approach achieves state-of-the-art performance on AVSBench and AVATAR, nearly doubling previous results on the latter. These findings prove that accurate localization does not need to be learned from scratch; instead, it can be unlocked from existing retrieval representations, providing a unified path for both retrieval and localization tasks.


      Submission history From: Hugo Malard [view email]          [v1]
        Mon, 22 Jun 2026 11:13:25 UTC (17,044 KB)
            [v2]
        Mon, 28 Sep 2026 18:12:25 UTC (3,421 KB)


### 2607.24797

P provisional: 单一路径coupling被脑类比暗示但未量化→多架构embedding/unembedding几何/行为不一致及null桥→限制从权重几何推断独立能力；日期跨界待恢复，不当已落窗。

URL https://arxiv.org/abs/2607.24797v1
Title:Reading Without a Reader: Large Language Models Collapse Reading and Writing into a Single Entangled Code

            Abstract:In the literate human brain, reading and writing are two doubly-dissociable systems: a ventral decoding route (impaired in pure alexia) and a fronto-parietal encoding route (impaired in pure agraphia), sharing a partial orthographic core. A decoder-only large language model (LLM) instead drives both from a single autoregressive path optimized on text, a recent cultural invention rather than an evolved instinct. We ask how entangled that one mechanism is, comparing an input-side "reading code" $W_E$ with an output-side "writing code" $W_U$ via an entanglement index $E \in [0,1]$ (CKA, Procrustes residual, mutual $k$-NN) calibrated against an independent-init floor and a tied ceiling. Across nine probes on GPT-2, OPT, Pythia (14M--1.4B), T5, and BERT/RoBERTa (six consolidating established results, three introducing the read/write analysis), two complementary levels agree in direction. In the weights, untied models hold one coupled but sub-ceiling code ($E=0.23$--$0.35$, far above floor) on a non-monotonic couple-then-differentiate trajectory, with $W_U$ drifting $\sim 3.2\times$ farther than $W_E$ in every frequency decile. In behaviour, comprehension and production are positively coupled in all 12 non-degenerate models (sign test $p<0.001$), the opposite of the brain's double dissociation. This coupling is general, not decoder-only: encoder--decoders separate the two pathways representationally (up to 0.96) yet stay behaviourally coupled. We report our nulls plainly (the geometry $\rightarrow$ behaviour bridge is null, $\rho=0.00$). Because a single forward path makes some coupling expected a priori, our contribution is its quantification and cross-level concordance; by analogy, not homology, this situates LLMs as a distinct point in the space of possible minds.


      Submission history From: Diego Saldaña Ulloa [view email]          [v1]
        Thu, 2 Jul 2026 16:21:41 UTC (129 KB)
            [v2]
        Thu, 30 Jul 2026 03:05:57 UTC (91 KB)


### 2607.24833

P provisional: 静态KP注入→online entropy-proxy subset+retire/revive→RLVR辅助知识分配可动态校准；v1提前提交，日期资格待恢复。

URL https://arxiv.org/abs/2607.24833v1
Title:AdaKP: Online Adaptive Knowledge-Point Selection for Reasoning-Oriented Reinforcement Learning

            Abstract:Reinforcement learning with verifiable rewards is a powerful paradigm for eliciting reasoning in large language models, yet it suffers from severe reward sparsity on competition-level mathematics. A common remedy injects atomic knowledge points (KPs) - short natural-language hints distilled from gold solutions - into the prompt. Existing methods, however, either fix this selection once offline or merely scale the monolithic quantity of injected text, leaving untouched the most informative axis of choice: which subset of atomic KPs to inject, and when. We introduce AdaKP, an online selector that re-chooses each problem's KP subset over the course of RL training. At its core is an entropy proxy that scores a KP by the reduction in next-token entropy it induces - a single inexpensive forward pass, with a provable bound on its truncation bias - in place of expensive rollout-based estimation. Three lightweight mechanisms make this signal usable online: a momentum smoother that absorbs per-step noise, a retirement-and-revival manager that prunes weak KPs while preserving exploration, and an adaptive scheduler that front-loads re-evaluations into early training. AdaKP further contributes a pre-flight validation gate that certifies the proxy against a leave-one-out ground truth before any expensive run is launched, turning method-level risk into a falsifiable check. Realized as a fully additive fork of a standard DAPO+GRPO trainer with no optimizer changes, AdaKP improves over a strong static-selection baseline on all eight competition-mathematics benchmarks at negligible added cost, positioning online, validated KP-subset selection as a practical and as-yet under-explored axis for reasoning-oriented reinforcement learning.


      Submission history From: Zibin Meng [view email]          [v1]
        Thu, 23 Jul 2026 15:12:39 UTC (40 KB)


### 2607.24769

P provisional: 英文scheming结果→多语言单模型审计相关性→不能外推跨语言alignment；早v1日期跨界，日期资格待恢复。

URL https://arxiv.org/abs/2607.24769v1
Title:LLM Scheming Inversely Scales with Pretraining Language Coverage

            Abstract:With the growing capabilities of frontier models, AI alignment becomes increasingly critical in high-risk deployment settings. While recent work has empirically demonstrated in-context scheming -- the covert pursuit of misaligned objectives while feigning alignment -- in frontier language models, most work has been performed exclusively in English, leaving a major gap in multilingual safety. We apply Petri, an open-source automated auditing framework, to Qwen3-30B-A3B to evaluate deceptive and scheming behaviors across multiple languages. Our findings suggest that scheming scores are inversely correlated with the estimated pretraining language coverage, with low-resource languages averaging 34.2\% higher scores compared to high-resource languages on a five-category scheming index. Furthermore, we find that the effect of estimated pretraining language coverage is not uniform across scheming behaviors.


      Submission history From: Maheep Chaudhary [view email]          [v1]
        Tue, 9 Jun 2026 06:02:50 UTC (1,026 KB)


### 2607.24861

P provisional: entity graph跨模态index噪声/遍历成本→concept index+direct evidence access→粒度/索引预算选择改变；v1提前提交日期待恢复。

URL https://arxiv.org/abs/2607.24861v1
Title:HVM-GraphRAG: Holistic-View Multimodal Graph Retrieval-Augmented Generation on Complex Document

            Abstract:Question answering (QA) over complex documents requires models to retrieve and integrate evidence distributed across distant document regions and modalities. Multimodal GraphRAG provides a promising direction by organizing document evidence with graph structures. However, existing methods often suffer from unreliable cross-modal evidence indexing and expensive graph traversal. To address these issues, we propose HVM-GraphRAG, a holistic-view multimodal GraphRAG framework on complex document. HVM-GraphRAG uses a holistic view to guide graph construction, thereby reducing noisy and conflicting graph updates and building reliable indices between concept-level graph nodes and supporting multimodal chunks. During retrieval, HVM-GraphRAG searches over a compact concept-level graph and directly accesses supporting evidence through the constructed index, avoiding costly traversal over dense entity-level graphs. After obtaining the retrieved evidence, HVM-GraphRAG further reorganizes chunks into modality-specific groups, enabling the answering model to better integrate heterogeneous evidence. Experiments on three datasets show that HVM-GraphRAG achieves the best answer performance in most evaluated settings while substantially improving online retrieval efficiency over representative graph-based baselines.


      Submission history From: Xin He [view email]          [v1]
        Sun, 26 Jul 2026 12:47:25 UTC (4,136 KB)


### 2607.24854

P provisional: imperfect specs使代码通过率退化→文本修复/模拟行为分组两路径→spec修复与生成搜索的取舍；非仅换领域指标，实际证据待审/日期待恢复。

URL https://arxiv.org/abs/2607.24854v1
Title:VClare: Resolving Imperfect Specifications in LLM-Based Verilog Generation

            Abstract:Large language models (LLMs) have demonstrated promising capabilities in generating Verilog code from natural language specifications. However, human-written specifications often contain semantic imperfections such as vagueness, contradictions, and incompleteness, which can significantly degrade the quality of hardware design generated by LLMs. In this paper, we present the first systematic study of imperfect specifications and propose an automated framework {VClare} to repair them to enhance the quality of resulting Verilog design. The proposed framework explores two complementary repair paradigms. The \textit{Spec-Level Repair} conducts LLM-driven inconsistency mining directly on the specification texts, while the \textit{Sim-Level Repair} employs simulation-based behavioral clustering with optional test-time inconsistency arbitration. In addition, we propose two new benchmark datasets with systematically injected specification defects. The first benchmark dataset is derived from the VerilogEval-human benchmark targeting single-module tasks, while the other benchmark dataset is derived from the ComplexVDB dataset and contains 53 multi-module tasks that reflect more realistic engineering scenarios. For single-module tasks, the {VClare} framework can repair the imperfections in the specifications effectively and thus enhance the pass rate of the generated Verilog design by 12.7\%, while for the multi-module tasks this enhancement can reach 13.7\%, demonstrating the capabilities of specification repair by {VClare} as well as further potential of LLMs in front-end hardware design.\footnote{The two benchmark datasets are released at this https URL.


      Submission history From: Zhuorui Zhao [view email]          [v1]
        Sat, 25 Jul 2026 22:57:05 UTC (1,482 KB)

## E01 — calibrated three P, necessary standard evidence and proposed disposition

All three exact-v1 HTMLTEXT files were fetched from their named arxiv.org/html/...v1 origin; they retain source labels and section/table text. No local reproduction or code verification. Live current abs pages were lightly checked for existing withdrawal/correction markers; no such notice was observed for these three.

Date combination: abs submission histories agree with exact DataCite DOI records DATE_E1_0/1/2_20261114.json. Each has unique submitted v1, client arxiv.content and state findable. Official arXiv availability rules assign final ID/DOI only at announcement; Monday 14:00–Tuesday 14:00 America/New_York (EDT) cannot announce before Tuesday 20:00, i.e. 2026-07-29 08:00 BJT. The submitted values are 24996=2026-07-27T18:53:00Z, 26057=2026-07-28T17:59:46Z, 26001=2026-07-28T17:18:11Z. Respective registered latest bounds are 2026-07-29T01:58:51.000Z / 02:23:53.000Z / 02:22:39.000Z, or 09:58:51 / 10:23:53 / 10:22:39 BJT. Full possible intervals [08:00, respective latest] lie in Jul29. registered is NOT renamed actual publication time; this bounds arXiv announcement, not globally earliest full text. No named early-body cue was found on these official event pages; project links are not blanket certification. Rules: https://info.arxiv.org/help/availability.html and historical https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md ; DataCite definitions: https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api .

### 24996 CPR — standard complete proposed, score 2+1+2=5, Only proposed

Necessary exact-v1 §2.3/3 separates utility selection from reset magnitude. Incoming weights are interpolated toward sampled ξ~D_init; outgoing weights are scaled by (1-r), not guaranteed restored to an original stored initialization. Utility is layer-normalized gradient-magnitude EMA. §4/Fig1–5/Tables1–2 compare binary resets, Shrink&Perturb and underlying optimizers. SlipperyAnt/Humanoid use PPO+Adam, 400M steps, friction sampled every20M, 2048 environments, 15 seeds; MetaWorld/MinAtar5 seeds. No collapse over those 15 runs is local observation under the declared 8000-return/4M persistence criterion; stricter4000 and loose10000 threshold counter-sides are retained. §5 limits causal identification, reward/observation/morphology shifts and large-scale visual control. Utility state, scheduling, three hyperparameters and ~6% wallclock overhead measured only in SlipperyHumanoid are costs; too-small resets can lose plasticity and too-large can lower peak return.

Only rationale: this is a useful controlled continual-RL recipe/case for selection-versus-intensity, not a validated LLM lifelong-plasticity method or new general no-collapse principle. We do not claim existing Books already contains CPR, and do not fabricate a gap just to integrate this bounded empirical branch. Ch5 static representation/transplant and Ch28 continual objective/update boundaries do not license this recipe universally. Adopt only the local evidence/choice above in report; Books zero proposed.

### 26057 Relay-OPD — standard complete proposed, score 2+2+2=6, Only proposed

Exact-v1 §3.2 uses a reflection-token set, teacher argmax in that set and no reflection token in student's top-K as trigger; it is not a correctness oracle. Budget M=2,L=3 caps teacher legs; at the M-th leg end rollout terminates, so not every takeover returns to student. §3.3 uses a single speculative engine with student/teacher target-state switching; exact conditional sampling is not an engineering throughput measurement. §4.1/T1 compare Qwen3-4B-Instruct-2507 teacher, 0.6B/1.7B nonthinking students, English DAPO-Math17K, one epoch, 8H100, vLLM0.21/verl, max train response16384/eval32768, temp=1/topP=1, eight math benchmarks. Eval repeats32 on AIME/AMC/HMMT and4 on MATH500/Olympiad; these are not independent training-seed confidence intervals. T1 uses best-checkpoint accuracy: 1.7B46.96 vs OPD41.23/FastOPD45.47. The rollout2296 vs4658 is not end-to-end cost or equal wallclock/FLOPs; teacher intervention and logits pay compute. T2 trigger-stop M1 ablation43.48→46.25 with teacher leg supports local contribution beyond truncation; objective and budget sensitivities prevent attributing every gain to one module. AppendixF limits to math/Qwen, adjusts reflection-token set for new families and presumes better teacher redirection; greater teacher takeover can worsen student distribution fit.

Only rationale: finite Qwen/math handoff+budget policy, not general correctness/reliability or a replacement for ordinary OPD. Current Ch28:380–388 already separates prefix producer, KL direction, curriculum and off-policy cost; Ch29:462–469 separates failure history, expert target and monitor permissions. These concrete existing constraints support keeping the evaluated trigger recipe in report rather than changing a general owner claim. This is Only, not a claim that Books already reproduces Relay-OPD.

### 26001 spectral SAM+Muon — standard complete proposed, score 2+1+2=5, Only proposed

Exact-v1 §2/3 defines inner norm perturbation separately from outer update; layerwise spectral geometry uses polar/NS approximation, with separate nonmatrix scaling. §4/T2 evaluates ViT-Small16/ImageNet300epochs and ResNet50/120epochs, 8H100, three seeds; baseline learningrate/weightdecay tuned first, then each SAM radius. ViT SpecSAM-Muon80.23±.06 vs SAM-Muon79.97±.06 is a local tuned ImageNet result. Spectral inner+AdamW78.71 can be worse than Euclidean+AdamW79.17, so spectral is not universally better. ImageNet-R leading means are not statistically resolved among top methods; §4.2 CIFAR diagnostics have single-run portions and cannot prove causal rank mechanism. §6 explicitly says language-modeling interaction untested, nonexhaustive search, equal epochs not equal wallclock, two backward passes plus inner NS overhead.

Only rationale: controlled visual optimizer-geometry case, not a validated recommendation for LLM pretraining. Ch28:773–783 already treats perturbation/update identity, temporal reuse, NS and wallclock accounting as separate choices. Do not claim this specific spectral-inner/equal-epoch table is already in Books, and do not construct a general optimizer gap from a local recipe. No Books write proposed.

## A02 — additional full title/abstract screening

Execution crosses to 2026-11-15 BJT; file suffix retains Nov14 launch identity. Same Jul29 supplement window, no new date task. Scores below are provisional until date qualification; exact v1 evidence will be restored separately for admitted current-date candidates. Contribution screening is independent of existing Books coverage and does not claim every NAV item was screened.

### 2607.24898

P6，日期待定：通用T2I安全标签不能覆盖特定community harm→两社区受标注图像与prompt/PEFT对照发现错拒/漏害→需要把安全指南版本/目标人口与general-purpose benchmark分开。

URL https://arxiv.org/abs/2607.24898v1
Title:Harm is not Universal: Community-Specific Toxicity Detection is Urgently Needed

            Abstract:State-of-the-art toxicity detectors for text-to-image generation adopt a one-size-fits-all approach: a single universal model applying fixed safety guidelines to all users. Our empirical evidence shows that these detectors fail to shield marginalized communities: approximately 35% of generated images labeled safe are considered harmful by disability communities. In this position paper, we argue for community-specific toxicity detection (CTD). To demonstrate its feasibility, we collaborate with disability experts to develop safety guidelines for two communities: dwarfism and blind/low vision. Using a dataset of 2,400 annotated T2I-generated images we demonstrate that both large vision-language models and existing general-purpose toxicity detectors catastrophically fail to recognize harmful content under these guidelines in zero-shot settings with F1 score lower than random guessing (F1 0.32 and 0.37). Promisingly, prompt-based adaptation methods (ICL, VQA) substantially improve harm detection performance (GPT-4o: F1 0.50 and 0.78), while parameter-efficient fine-tuning improves smaller models (0.5b-7b with best F1 0.48 and 0.59) with less than 100 demonstrations, but remains sensitive to evolving guidelines. Despite these gains, CTD performance remains far below F1 $\approx 0.9$ achieved for general-purpose toxicity detection, highlighting the challenge and the need for sustained research effort.


      Submission history From: Xinnuo Xu [view email]          [v1]
        Mon, 27 Jul 2026 16:42:36 UTC (20,546 KB)


### 2607.24869

P5，日期待定：候选集内容固定但listwise序列不变性未保证→只permute即提升负目标rank、比较pointwise/regularization→重排系统应将候选顺序列为攻击/评价变量。

URL https://arxiv.org/abs/2607.24869v1
Title:Ranked by Position: Order Sensitivity as an Exploitable Attack Surface in LLM Listwise Recommenders

            Abstract:Large language models (LLMs) used as listwise rerankers in recommendation systems suffer from position bias when serializing candidate sets into prompts. We show this order sensitivity creates an exploitable attack surface: an attacker can promote a label-0 target into the top-$k$ solely by reordering candidates, without changing item content, labels, or model parameters. We introduce $\mathrm{promo}@k$ to quantify this vulnerability, measuring the fraction of label-0 targets that can be elevated into top-$k$ rankings via permutation. Evaluating across three domains (MovieLens, Amazon Books, and Amazon Fashion), $\mathrm{promo}@5$ reaches up to 0.57 at an attack budget of $R$ = 50 orderings. Furthermore, ordinary permutation stability predicts vulnerability without running the attack. While a bidirectional T5 encoder scorer reduces exposure, permutation-consistency regularization and architectural invariance effectively mitigate it. Pointwise scoring avoids the bias issue but degrades ranking quality. These results demonstrate that input candidate order in listwise LLM reranking is a security-relevant attack vector. Code and data are available at this https URL.


      Submission history From: Ge Zhang [view email]          [v1]
        Sun, 26 Jul 2026 22:32:12 UTC (114 KB)


### 2607.24759

N：append-only wiki/template、软件协作原则和个案audit组合，未建立新增执行机制或其适用条件；不能仅因与本项目记录习惯相似就准入。不是因已有Books或审阅费时排除。

URL https://arxiv.org/abs/2607.24759v1
Title:Beyond Memory: A Templated Substrate for Heterogeneous Collaborative Knowledge Work with LLM Agents

            Abstract:Research projects, educational efforts, and adjacent knowledge work accumulate findings, decisions, and reasoning that future collaborators rarely recover. The parts most useful to that work, including dead ends and walked-back claims, are routinely excluded from publications and shared code; future researchers re-attempt the same failures because no record survives. LLM coding agents are common participants but hold no persistent memory across sessions, and retrieval-augmented generation over raw sources does not compound. The llm-wiki pattern (Karpathy, 2026; tonbi, 2026) addresses this by inserting an LLM-maintained, interlinked wiki between raw sources and the agent. We present llm-wiki-memory-template, a reusable, agent-aware instantiation, and argue it is a substrate for heterogeneous collaborative knowledge work along three axes (multi-human, multi-AI-agent, multi-domain) with each axis supported by a distinct architectural element of the template (§4). The wiki is append-only by convention, which preserves what did not work alongside what did, addressing a negative-result loss problem that publications and code-sharing structurally cannot solve. Three deployed case studies and one design report cover the axes individually: a solo research lineage that preserves abandoned iterations; a two-author project whose retroactive audit revised two prior experiments' claimed 20-of-20 coverage down to 14 and 12 evidence-based answers, then to 18 and 18 after a fix, with the failure path preserved across the artifact; an in-progress multi-agent deployment reported as a design; and a cross-domain educational variant. We name failure-path preservation, agent honesty, and appropriation as cross-cutting sociotechnical properties of the artifact, not only of its technical mechanisms.


      Submission history From: Christopher Sweet [view email]          [v1]
        Fri, 29 May 2026 15:34:14 UTC (22 KB)


### 2607.24748

N：page-preserving multimodal index+hybrid retrieval+Retrieval/Answer/Validation角色组合，摘要只给任务指标/通用可靠性归因，未指出新执行机制或可改变选择的成立条件；不把新agent命名当机制。

URL https://arxiv.org/abs/2607.24748v1
Title:VLD-RAG: Agentic Vision-Language Retrieval-Augmented Generation for Long, Visually-Rich Multi-Page Documents

            Abstract:Visually-rich documents such as reports, slides, and manuals often distribute the evidence needed to answer a question across multiple pages, mixing text with layout cues, tables, charts, and figures. This work studies multimodal retrieval-augmented generation for question answering over such visually-rich long documents, where retrieval must select evidence pages that include both textual and visual signals. We present VLD-RAG, an agentic multimodal RAG framework for multi-page evidence retrieval and cross-page reasoning over long documents. VLD-RAG builds a page-preserving multimodal index that stores parsed text, page-level metadata, and dense visual representations, and uses a hybrid retrieval strategy that combines keyword-based sparse search with dense semantic queries to identify candidate sources and evidence pages. A verifier-guided agent workflow coordinates a Retrieval Agent, Answer Agent, and Validation Agent to broaden evidence coverage, detect missing citations, and refine retrieval requests when needed. We evaluate retrieval with Top-1 and Top-5 evidence-page accuracy and generation with generalized accuracy, and show that VLD-RAG improves both evidence-page retrieval and end-task question answering on visually-rich long-document benchmarks, including LongDocURL and MMLongBench-Doc, outperforming previous vision-based retrieval baselines. These findings highlight that coordinated agent verification and multimodal hybrid retrieval are crucial for reliable grounding when correct answers depend on evidence scattered across pages.


      Submission history From: Seonok Kim [view email]          [v1]
        Thu, 21 May 2026 13:33:38 UTC (2,322 KB)


### 2607.25270

P6：下游干预固定时upstream激活source通常当细节→context/readout选择及execution-boundary/tail-subtraction对照→向量构造必须与干预算子分开验；后续v2不替exact-v1。

URL https://arxiv.org/abs/2607.25270v1
Title:Where Steering Signals Come From: Activation Source Selection in Activation Steering

            Abstract:Activation steering controls language models by adding vectors or features to hidden states at inference time, but the upstream source of these steering signals is often treated as a secondary detail. We study this source choice as activation source selection: the combination of source context and activation readout policy used to collect the hidden states from which a steering signal is built. Holding the downstream intervention fixed, we show across three instruction-tuned models and four steering task families that changing only the source activations substantially changes steering success. We further find that effective steering is not explained simply by whether the desired behavior appears in the source text. Instead, strong signals come from execution-boundary states, where the model is about to produce or continue the target behavior. This pre-/post-realization distinction explains why answer-based sources sometimes work: their useful component aligns with execution-boundary directions rather than target appearance alone. Building on this view, we introduce tail subtraction, which removes shared prompt and continuation semantics from boundary states and yields cleaner, more stable steering signals. Overall, our results suggest that steering depends on representations of what the model is about to do, not merely on what has already appeared.


      Submission history From: Jiaran Ye [view email]          [v1]
        Tue, 28 Jul 2026 04:18:24 UTC (301 KB)
            [v2]
        Fri, 28 Aug 2026 10:50:13 UTC (297 KB)


### 2607.25082

N：开放数量agent/task的pointer+GNN MAPPO研究是传统MARL，不是LLM驱动Agent或基础模型训练/推理机制；wildfire单域结果不自动建立项目关系。

URL https://arxiv.org/abs/2607.25082v1
Title:PLATO: Pointer Learner for Agent and Task Openness

            Abstract:Open agent systems (OASYS) are increasingly prevalent in real-world domains where the sets of agents and tasks change unpredictably over time. Such openness, including agent openness (AO) and task openness (TO), poses a fundamental challenge to multi-agent reinforcement learning (MARL), which typically assumes fixed state and action spaces. Existing methods address openness only partially: padding and masking approaches introduce artificial bounds, while recent graph-based or hypergraph methods handle one dimension of openness but still depend on restrictive assumptions. In this paper, we introduce Pointer Learner for Agent and Task Openness (PLATO), a pointer-network-based actor combined with a centralized graph neural network (GNN) critic, trained with multi-agent proximal policy optimization under a centralized training and decentralized execution paradigm. Our pointer-based actor outputs distributions directly over the current task set. This directly supports changing action spaces without masking or retraining. Our GNN critic encodes agent-task interactions as a graph that changes shape with task and agent composition. Together, these components consider AO and TO without the boundedness of existing approaches. We formalize PLATO in a Task-and-Agent-Open Markov Game (TaAgO-MG), extending prior task-open formulations, and prove it is well-defined over the resulting unbounded state and action spaces. We evaluate PLATO with the Methods for Open Agent Systems Evaluation Initiative (MOASEI) wildfire suppression domain, an environment designed for open multi-agent system evaluation, and we demonstrate strong performance and more consistent zero-shot generalization than state-of-the-art baselines in OASYS.


      Submission history From: Alireza Saleh Abadi [view email]          [v1]
        Mon, 27 Jul 2026 21:20:13 UTC (9,135 KB)
            [v2]
        Wed, 29 Jul 2026 02:00:40 UTC (9,135 KB)


### 2607.25818

P6：高分辨率视觉token剪枝依赖跨模态attention或贵diversity→separator query复用LLM projection在prefill前选token→可比较pre-prune费用与质量退化边界。

URL https://arxiv.org/abs/2607.25818v1
Title:SepPrune:A Separator-based Pruning Framework for Efficient Multimodal Large Language Models

            Abstract:Recent multimodal large language models (MLLMs), such as Qwen2.5-VL and InternVL3, generate large numbers of vision tokens for high-resolution inputs, leading to substantial computational cost. Existing vision token pruning methods either depend on cross-modal attention and cannot prune before the prefill stage, or rely on diversity estimation with high computational overhead. We observe that attention scores from both vision and text tokens peak at modality separator tokens, suggesting that these separators bridge the two modalities. Based on this observation, we propose SepPrune, an efficient, training-free, plug-and-play pruning method that uses the separator token as a unified query to rank and select informative vision tokens. SepPrune reuses the LLM's built-in projection parameters and requires no architectural changes. Experiments on Qwen2.5-VL-7B show that SepPrune achieves state-of-the-art performance, retaining 96.3% of the original accuracy while removing 80.2% of vision tokens.


      Submission history From: Qihui Zhu [view email]          [v1]
        Tue, 28 Jul 2026 15:01:02 UTC (495 KB)


### 2607.25675

P6：solver和rubric同分数共演化可能把rubric变容易→coverage/discrimination独立审计更新rubric、criterion feedback更新solver→必须分离优化器和评价器的目标。

URL https://arxiv.org/abs/2607.25675v1
Title:DecoEvo: Score-Decoupled Co-Evolution of Solver and Rubric-Generator Skills in Text Space

            Abstract:Text-space optimization adapts large language models (LLMs) by editing external natural-language artifacts rather than model weights, so the optimized artifacts remain inspectable and the model can be treated as a black box. However, most existing text-space methods keep evaluation fixed. On open-ended tasks, this can become a bottleneck: once the solver improves on the criteria a rubric measures, omitted dimensions remain invisible to the optimization signal. Simply evolving the rubric is also unreliable when updates are selected by the current solver's score, because apparent progress can come from making the rubric easier to satisfy. We introduce DecoEvo (Decoupled Co-Evolution), which co-evolves a solver skill and a rubric-generator skill under decoupled objectives without using gold rubrics during optimization. The solver skill is updated using criterion-level feedback, while the rubric-generator skill is revised through complementary audits of requirement coverage and response discrimination that are independent of aggregate solver score. This separation focuses generator updates on newly exposed solver weaknesses, reducing repeated emphasis on criteria the solver already satisfies. Under each benchmark's official evaluation, DecoEvo outperforms all compared methods across five benchmarks and three LLM backbones, yielding 2.8--5.0\% relative gains over SkillOpt in the five-benchmark average.


      Submission history From: Jiangwang Chen [view email]          [v1]
        Tue, 28 Jul 2026 12:53:30 UTC (18,155 KB)


### 2607.25633

P6：自然语言fingerprint误激活、garbled trigger易检测且编辑忽视语言结构→code-mixing construction+多语言nullspace/edit alignment→ownership信号构造和注入更新不能独立选择；不得照录安全/无损保证。

URL https://arxiv.org/abs/2607.25633v1
Title:Construction-Driven Injection: Linguistically-Grounded Edit-Based Code-Mixing Fingerprints for Large Language Models

            Abstract:Large language models (LLMs) are costly intellectual assets that remain exposed to unauthorized redistribution and commercial misuse. Injected fingerprints, i.e., trigger--target pairs embedded in model behavior, offer a practical, black-box-verifiable ownership signal, but existing methods decouple the two stages of the fingerprint life cycle: how a fingerprint is constructed and how it is injected. Existing fingerprinting frameworks suffer from two limitations. Natural-language fingerprints are prone to accidental activation, and garbled fingerprints are easily filtered by perplexity-based detection. Furthermore, decoupling construction from injection leaves the latter unaware of the trigger's linguistic structure, missing the opportunity for targeted optimization. We argue that fingerprint construction should drive injection, and present a unified fingerprinting framework that jointly optimizes both stages. First, LCF constructs code-mixing fingerprints by combining low-resource languages under a semantic-density substitution rule and grammar-biased mixing, yielding triggers whose perplexity sits far below garbled baselines while avoiding the accidental-activation failures of natural-language triggers. Second, LCFEdit injects each fingerprint with a null-space projection derived from high-resource multilingual representations that preserves knowledge, augmented by a cross-lingual alignment step that steers the weight update toward the fingerprint language's representation subspace. This construction-aware injection ensures that the update is linguistically informed and therefore more stable. Extensive evaluations on imperceptibility, detectability, and harmlessness demonstrate persistent ownership verification with negligible impact on utility.


      Submission history From: Yue Li [view email]          [v1]
        Tue, 28 Jul 2026 12:16:14 UTC (6,277 KB)


### 2607.25583

P5：受限小模型适配的rank/模块/量化经常混比→单变量T5small/WikiSQL质量与内存/延迟量化→改变紧内存任务中选rank/precision的本地取舍，不宣LLM最优rank。

URL https://arxiv.org/abs/2607.25583v1
Title:How Small Can You Go? A Controlled Study of LoRA Rank, Target Modules, and Quantization Trade-offs for Text-to-SQL on a 60M-Parameter Model

            Abstract:Parameter-efficient fine-tuning (PEFT) and low-bit quantization are now standard tools for adapting language models under tight compute budgets, yet their interaction is most often studied on billion-parameter models where the design space is expensive to explore. We ask a complementary question: on a specific, fully reproducible 60M-parameter encoder-decoder model (T5-small) and a single-table text-to-SQL benchmark (WikiSQL), how much task accuracy does each efficiency knob actually cost? We run a controlled, single-variable study over (i) LoRA rank r in {2, 4, 8, 16, 32}, (ii) the set of adapted modules, and (iii) numerical precision. We report task accuracy alongside system-level metrics including trainable parameters, peak training memory, inference latency, and throughput, and frame adaptation as a constrained trade-off rather than an accuracy-only objective. Our results show that LoRA with r=16 recovers within 11.6 percentage points of full fine-tuning accuracy (59.6% vs. 71.2% exact-match) while training fewer than 1% of parameters and consuming 31% less peak GPU memory. Within this setting, rank beyond r=16 yields no measurable accuracy gain. QLoRA with INT8 and NF4 quantization achieves comparable accuracy (52.8% and 53.2%) at dramatically lower memory cost (0.60 GB each), demonstrating a compelling trade-off for memory-constrained deployments. All code, configurations, and logs are released for full reproducibility.


      Submission history From: Mahendra Singh Rathor [view email]          [v1]
        Tue, 28 Jul 2026 11:12:03 UTC (254 KB)


### 2607.25532

P6：复合feature同时带causal/spurious信号时context加大未必解耦→ridge ICL受限结果和TabPFN反侧/mitigation→不能用更多context代环境/因果支持检验。

URL https://arxiv.org/abs/2607.25532v1
Title:Entangled by Design: Spurious Intra-Variable Signal Routing in Tabular In-Context Learners

            Abstract:Consider a model trained at a single hospital to predict patient recovery, where the measured feature $X$ bundles the patient's true health signal ($C$) with a systematic artefact from that hospital's equipment ($S$). Within that hospital, the artefact correlates with outcomes through unmeasured confounders such as patient demographics; an in-context learner rationally routes predictions through $S$, not $C$, and fails silently when deployed at a new hospital with different equipment. We formalise this as \emph{spurious routing in composite representations}: when a feature $X = [C;\,\alpha S;\,\eta]$ encodes a causal signal $C$ and a spurious signal $S$ in distinct subspaces, the ICL cannot determine which drives predictions. We prove that under ridge ICL, a linear in-context learner, this routing is unavoidable regardless of context size; TabPFN, a state-of-the-art pretrained tabular ICL model, shows qualitatively consistent behaviour empirically. We derive a closed-form characterisation, $\mathrm{CSR} \propto \rho_S/\rho_C$, confirmed at $r = 0.997$ for linear ICL and $r = 0.979$ for TabPFN. Contrary to intuition, larger context sharpens commitment to the dominant in-context signal, amplifying spurious routing by up to $1.74\times$; in the high-spurious corner, more expressive models show greater vulnerability empirically ($+2.22$ CSR gap at high entanglement). We introduce two lightweight mitigations: environment-stratified context construction and S-swap augmentation, that require only weak environment labels and no knowledge of the causal partition. S-swap reduces spurious routing by $74\%$ for linear ICL and $98.8\%$ for TabPFN, with TabPFN's causal sensitivity increasing $8.4\times$ simultaneously: the model does not become agnostic, it reroutes through the causal signal.


      Submission history From: Athanasios Vlontzos [view email]          [v1]
        Tue, 28 Jul 2026 10:17:59 UTC (41 KB)


### 2607.25422

P6：知识MMQA对全部vision/retrieval/fusion统一付费→question/difficulty条件稀疏路径和budgetcontroller→质量/信息假设下比较稀疏与dense路径；理论与E2E主张待核。

URL https://arxiv.org/abs/2607.25422v1
Title:Salient Knowledge Pathways: Sparse Cross-Modal Routing for Efficient Knowledge-Intensive Multimodal Question Answering

            Abstract:Knowledge-intensive multimodal question answering (KI-MMQA) sits at the intersection of three expensive primitives: long visual token sequences, dense retrieval over large external corpora, and full cross-modal fusion. Existing systems pay all three costs uniformly per query, even though only a small fraction of visual content and retrieved knowledge is actually relevant to any given question. We introduce SKIP (Salient Knowledge-Injected Pathways), a unified inference architecture that routes computation along sparse pathways jointly conditioned on the question, the image, and a difficulty estimate. SKIP combines question-guided visual token pruning, region-conditional sparse retrieval, bipartite sparse cross-attention, and speculative knowledge verification with an adaptive budget controller that allocates compute proportional to predicted question difficulty. We derive an information-bottleneck bound showing that the optimal visual sparsity rate scales as $O(1/\sqrt{N})$ under realistic question-image mutual-information assumptions, with retained accuracy guarantees. Across five KI-MMQA benchmarks (OK-VQA, A-OKVQA, InfoSeek, Encyclopedic-VQA, and ViQuAE), SKIP matches or exceeds the accuracy of strong dense baselines while using $3.4$--$6.8\times$ fewer FLOPs and $2.7\times$ less end-to-end latency. Code available at: this https URL


      Submission history From: Noor Noor S. Mohammad [view email]          [v1]
        Tue, 28 Jul 2026 08:20:40 UTC (75 KB)


### 2607.25380

N：记忆表示/update/persistence taxonomy和现有机制综述，题摘没有新增机制、混杂发现或修正具体判断的证据；系统名词映射不构成准入。

URL https://arxiv.org/abs/2607.25380v1
Title:Memory for Large Language Models

            Abstract:Memory has evolved into a foundational architectural dimension in large language models (LLMs), shifting from an implicit byproduct of computation to a spectrum of explicit, controllable mechanisms. While recent advances introduce diverse strategies---spanning transient attention, recurrent state dynamics, parameter-efficient adaptations, and scalable lookup storage---this rapid evolution has led to a highly fragmented research landscape. In this survey, we present a systematic, architecture-centric taxonomy of memory in LLMs. Our framework characterizes memory along three orthogonal axes: representation (implicit versus explicit), update dynamics (offline versus online), and persistence (short-term versus long-term). We further formalize the granular mechanisms dictating memory writing, routing, state transitions, and consolidation. This unified perspective elucidates the conceptual boundaries between computation-coupled and independently addressable memory, effectively bridging disparate architectural paradigms. Additionally, we critically analyze hybrid memory architectures, system-level efficiency trade-offs, and multi-dimensional evaluation methodologies. By consolidating these scattered advancements into a cohesive framework, this survey charts the trajectory of memory-centric LLM design and provides a principled foundation for future innovations in scalable and adaptive language modeling.


      Submission history From: Sining Zhoubian [view email]          [v1]
        Tue, 28 Jul 2026 07:34:53 UTC (653 KB)


### 2607.25375

P5：英文/西方安全总分掩盖印度多语言及DPI选择→同批模型general refusal与DPI安全读数分离→评测者需按目标语言/规约判断而不由总refusal部署；开源framework本身不构成价值理由。

URL https://arxiv.org/abs/2607.25375v1
Title:Inspect India Evals: An Open Benchmarking Framework for Evaluating Large Language Models in the Indian Linguistic and Cultural Context

            Abstract:India is a vast nation of over 1.4 billion people, varied by hundreds of diverse and locally specific traditions and cultures and 22 officially recognized languages. Large language models (LLMs) are now being deployed on a massive scale throughout the mainland as well as in remote villages. However, the common benchmarks - MMLU, BIG-Bench, and TruthfulQA are almost exclusively English- and Western-centric. They do not identify those safety, fairness, and accuracy failures unique to the Indian context. That is the gap Inspect India Evals seeks to fill. It is an open-source framework built on top of UK AISI's Inspect AI platform. It has six benchmarks: Multilingual MMLU across sixteen Indian languages, BharatBBQ (our adaptation of BBQ for Indian social bias), a safety evaluation for Digital Public Infrastructure, a multilingual safety test using harmful prompts in Indian languages, a multi-turn jailbreak resistance test, and an Indian cultural knowledge benchmark scored using LLM-as-judge rubrics. In this study, we tested five open-weight models ranging from 8B to 32B parameters. Sarvam-M 24B and Gemma 2 27B came out on top, both scoring 80% on the composite India Fairness Index, with Sarvam-M even beating larger 32B models on Indian cultural knowledge and DPI safety compliance. All models scored 100% refusal on Multilingual Safety, whereas DPI safety varied from 20% to 100%. The framework is public. It's built to work with the UK AISI registry. Anyone can reproduce or extend this work.


      Submission history From: Abhishek Singh [view email]          [v1]
        Tue, 28 Jul 2026 07:30:12 UTC (1,132 KB)


### 2607.25308

P6：游戏RLVR终局反馈难定位turn贡献→solver state-value变化注入turn advantage、softoptimal条件下对应OPD→可选择scalar solver而非teacherlogits，假设/边界待核。

URL https://arxiv.org/abs/2607.25308v1
Title:CAST: Game Solvers as Turn-Level Teachers for LLM Agents

            Abstract:Training large language models (LLMs) to act in long-horizon games is a promising step toward generalist decision-making, yet reinforcement learning with verifiable rewards (RLVR) relies on sparse final rewards that reveal little about which decisions determine success. Denser process signals could supply this missing turn-level credit, but existing sources are hard to keep both cheap and accurate. We observe that changes in a game solver's state value reveal whether an action advances the state toward success. Building on this insight, we propose CAST (Credit Assignment from Solver Teachers), which converts these value changes into solver advantages and injects them into RLVR as turn-level signals. We further show that, under a soft-optimal solver assumption, maximizing the solver advantage is equivalent to on-policy distillation from the solver, requiring only scalar values rather than teacher logits. Across Sokoban, Minesweeper, and Rush Hour, CAST outperforms all trained baselines on every game under both in-domain and unseen-difficulty evaluation and achieves the highest average zero-shot performance on ALFWorld and WebShop. Our code is available at this https URL.


      Submission history From: Yu Wang [view email]          [v1]
        Tue, 28 Jul 2026 05:39:01 UTC (598 KB)


### 2607.25283

P5：HLS自然语言需求与真正板级反馈脱节→显式contract/validation/rollback artifact贯穿HLS到runtime→比较生成语义约束与实测结果的交接；HLS单域数值不变普遍Agent可靠性。

URL https://arxiv.org/abs/2607.25283v1
Title:ContractHIL-HLS: Contract-Aligned Multi-Agent Workflow with Hardware-in-the-Loop Feedback for HLS Design

            Abstract:This paper presents ContractHIL-HLS, a contract-aligned multi-agent workflow for practical high-level synthesis (HLS) engineering. The workflow makes three contributions. First, it introduces a structured contract as the semantic-alignment and task-execution artifact that translates natural language requirements into explicit interfaces, constraints, validation checks, and rollback rules. Second, it incorporates hardware information into the feedback loop by feeding HLS, Vivado, PYNQ runtime, power, and failure evidence back into generation, thereby extending LLM-assisted HLS from kernel code toward system- and board-level closure. Third, it decomposes agents by semantic lowering and execution tasks rather than by conversational roles: a Contract Agent lowers natural language into the contract, an HTML Agent renders the contract as persistent structured HTML, and a Hardware-in-the-Loop Agent implements and revises the design with measured evidence. We evaluate ContractHIL-HLS in two parts. On 94 locally executable HLS-Eval tasks, the structured contract provides the largest small design gain, improving the estimated single-sample testbench pass rate from 64.0% to 70.2%; the full flow reaches 70.4% pass@1 and 76.6% pass@5. Because HLS-Eval does not exercise board-level design, we also validate ContractHIL-HLS on a board tested ML-KEM/ML-DSA post-quantum cryptography (PQC) secure-message accelerator, where the retained dual-bitstream organization reduces six-message average text runtime from 207.3 ms to 52.4 ms with positive routed WNS on both images while preserving decrypted-message verification. We open-source our work at BJUT-CS316-LAB/ContractHIL-HLS (this https URL).


      Submission history From: Wenbo Zhang [view email]          [v1]
        Tue, 28 Jul 2026 04:41:13 UTC (117 KB)


### 2607.25076

N：从POSIX/Kubernetes类比推导agent abstractions的主张，题摘未给可检验新语义、执行机制或足以改变现有平台选择的证据；不能用OS名词对照代主线贡献。

URL https://arxiv.org/abs/2607.25076v1
Title:Towards an Agent Operating System - Lessons from Classical and Cloud OS

            Abstract:Every major wave of platform software follows the same arc: an initial period of experimentation with competing frameworks and ad-hoc implementations, followed by the articulation of a small set of stable abstractions with well-defined semantics, and finally consolidation around those abstractions into a platform that applications can portably target. POSIX did this for classical operating systems; Kubernetes did it for the cloud. Agentic AI systems - autonomous, LLM-driven agents that plan, use tools, maintain memory, and collaborate - are currently in the experimentation phase of the third such wave. dozens of frameworks and protocols have emerged, but no community consensus exists on what the core abstractions are or what guarantees they carry. Without that consensus, agentic applications cannot be written portably, platforms cannot compose reliably, and the field cannot advance beyond prototype deployments. We argue that the path forward is to follow the prior-wave methodology: derive new agentic abstractions by extending classical OS and cloud OS primitives to stochastic, natural-language-mediated execution, specify their semantics precisely, and consolidate around them - just as POSIX and Kubernetes consolidated their respective waves.


      Submission history From: Hubertus Franke [view email]          [v1]
        Mon, 27 Jul 2026 21:10:59 UTC (2,216 KB)


### 2607.25032

N：把既有单一职责/接口实现/低耦合原则用于skills并整理loading/selection流程，未给新增机制或实证修正；教程/分类不是新贡献。

URL https://arxiv.org/abs/2607.25032v1
Title:Authoring Agent Skills: A Software-Engineering Approach

            Abstract:Agent Skills are an emerging way to extend large language model agents with reusable procedural knowledge that the agent loads on demand. Anthropic introduced Agent Skills and published the format as an open specification supported across several agent tools. This note argues that a skill is a software artefact and that its construction should follow software-engineering principles, with qualifications: single responsibility, separation of interface from implementation, low coupling, and economy in a shared token budget, together with behavioural evaluation in place of deterministic testing. Using Claude Code as the reference implementation, it describes how a skill is structured, how its contents are loaded in stages, and how to write the description on which selection depends. It places skills against the other mechanisms a developer can use to shape agent behaviour, like project memory files, slash commands, subagents, external tool connections, and hooks, and gives a rule for choosing between them based on who decides that a mechanism runs and what guarantee it provides. It then sets out an evaluation-driven authoring process, a set of patterns and faults commonly encountered in authoring, and the trust question raised by using skills from third parties. We illustrate the comparison drawn in UML class style, the loading model, the anatomy of a skill, the relative position of each mechanism, and the points at which skills and hooks act during a session.


      Submission history From: Giuseppe Destefanis [view email]          [v1]
        Mon, 27 Jul 2026 19:43:41 UTC (13 KB)


### 2607.24983

N：nominal generator已给定，研究的是库存/导航的DRO决策求解与sample-only分布比较，而不是基础模型学习/生成/推理机制；消费generative模型不自动属于项目主线。

URL https://arxiv.org/abs/2607.24983v1
Title:Generative Distributionally Robust Optimization

            Abstract:Generative models are increasingly adopted in distributionally robust optimization (DRO), but existing approaches trade off model compatibility and adversarial structure: methods that accept arbitrary samplers do not restrict worst-case laws to a generator family, while generator-parameterized adversaries rely on model-specific access such as likelihoods, scores, or training data. We propose Generative Distributionally Robust Optimization (GDRO), a principled framework that accepts any sampleable conditional generator as the nominal model and restricts worst-case laws to a chosen conditional generator family. The key is the sampler-Sinkhorn pairing: samplers represent the conditional laws exactly, while Sinkhorn divergence compares their induced distributions without likelihood access and can be estimated from samples alone. The resulting population problem admits a direct finite-sample approximation and differentiable primal-dual implementation at the active decision context. For Lipschitz losses, the population Sinkhorn radius bounds downstream degradation. Across explicit and implicit generators, our method reduces rare-context inventory regret by 60% and SocialGAN navigation collisions by 50% relative to nominal decisions.


      Submission history From: Jonathan Yu-Meng Li [view email]          [v1]
        Mon, 27 Jul 2026 18:35:07 UTC (677 KB)


### 2607.24801

P5，日期待定：小模型joint guardedrouter的能力与合法格式常混评→22模型比较format failure和prompt优化→先判断格式/示例支持而非仅按参数数更换router。

URL https://arxiv.org/abs/2607.24801v1
Title:Influence of Prompt Engineering on Small Language Models for Guarded Query Routing

            Abstract:We study the problem of guarded query routing, where we assume that a user query first meets a router that either determines the ideal endpoint for in-distribution queries or rejects out-of-distribution queries that are potentially unsafe or out of the system's scope. We investigate whether compact open-weight Small Language Models (SLMs) can jointly handle both tasks under latency constraints. We evaluate 22 models on GQR-Bench and score them with the harmonic mean of in-distribution and out-of-distribution accuracy. We find that mid-scale SLMs come close to frontier model routing quality at much lower latency. Still, many compact models fail because they do not reliably follow the required output format. However, our results show that prompt optimization techniques enable SLMs to handle such cases gracefully, without changing the models' weights. Moreover, few-shot prompt optimization raises Mistral 7B from 81.79 to 90.87 GQR-Score and lifts Qwen3.5 9B to 95.74, the best optimized score in our study and within 0.3 points of the strongest unoptimized larger model: Gemma 3 27B at 96.01. The bare DSPy signature, without in-context exemplars, is the most effective strategy for Granite 4 Tiny, raising its score from 54.29 to 83.05. These results show that prompt optimization is a useful first step for guarded query routing, while weaker models may still need weight-level adaptation or schema-aware training


      Submission history From: William Brach [view email]          [v1]
        Mon, 6 Jul 2026 09:21:18 UTC (898 KB)


### 2607.24767

Pending bounded conclusion check：题摘陈述chunk size/topk两个既有轴与研究目标，未给具体新边界/结果；先读必要结论再决定，不能因摘要不写实验细节直接N。

URL https://arxiv.org/abs/2607.24767v1
Title:The Effect of Text Chunk Size on Retrieval-Augmented Generation Performance

            Abstract:Retrieval-Augmented Generation (RAG) systems have emerged as a powerful process for allowing large language models (LLMs) to retrieve relevant information to use as source material during text generation. A critical yet under-explored component of these systems is the granularity at which source documents are segmented into retrievable chunks. The size of these chunks has the potential to significantly influence generation quality, contextual correctness, retrieval precision, and computational efficiency. Despite its importance, chunk size is often selected without proper evaluation of its impact on generation quality. Smaller chunks, such as individual sentences, may allow for precise retrieval by narrowing the focus of each chunk. However, they contain less information, which may limit the model's ability to generate coherent responses. Larger chunks, such as entire chapters, contain lots of broad information that may improve correctness, but also introduce additional noise and increase computational cost. Because larger chunks contain more information, the number of chunks returned to the model must also be considered. This paper evaluates how chunk size, along with the number of retrieved segments, influences generation quality and retrieval effectiveness. By comparing these configurations, this study seeks to better understand how document segmentation affects the performance and efficiency of Retrieval-Augmented Generation systems. segmentation affects the performance and efficiency of Retrieval-Augmented Generation systems.


      Submission history From: Hugo Garrido-Lestache Belinchon [view email]          [v1]
        Mon, 8 Jun 2026 13:55:14 UTC (518 KB)


### 2607.24981

P5：轻量DETR低比特仍残留浮点非线性→splitconv scaling+integer GELU/Shiftmax→区分名义quantized模型和全forward integer闭环的质量/目标硬件边界。

URL https://arxiv.org/abs/2607.24981v1
Title:Enabling Fully Integer-Only Inference for Lightweight Detection Transformers

            Abstract:Vision Transformer detectors now approach the accuracy of CNNs but remain difficult to deploy on NPUs and microcontrollers because key components, including deformable attention, feature fusion, and nonlinear activation functions, are not natively compatible with integer arithmetic. Existing quantized detectors either retain operators such as Softmax, GELU, and LayerNorm or focus on heavyweight backbones, leaving lightweight detection transformers without an end-to-end integer implementation. We address this gap with I-LW-DETR, the first fully integer-only lightweight DETR, in which every operation in the forward pass, including transformer nonlinearities, is executed in integer arithmetic. I-LW-DETR is built upon three key components: a scale-preserving split convolution that assigns independent activation scale to each branch of the multi-scale projector; SD-ShiftGELU, a sign-dependent GELU approximation that preserves element-wise behavior while avoiding the accuracy degradation; and a constrained Shiftmax that maintains stable Softmax normalization. Experimental results demonstrate that the proposed quantization pipeline consistently produces efficient fully integer-only models across different model scales. Across all model scales, the proposed pipeline incurs only a moderate accuracy degradation while reducing the model size by approximately $3.6\times$ and the computational cost by more than one order of magnitude.


      Submission history From: Martyna Poreba [view email]          [v1]
        Mon, 27 Jul 2026 18:33:18 UTC (6,254 KB)


### 2607.24865

N：推荐系统embedding-table压缩将既有hierarchical quantization与小decoder重构并用，题摘贡献仍是推荐应用I/O与线上结果，没有基础模型/通用执行机制增量；不以LLM-level类比准入。

URL https://arxiv.org/abs/2607.24865v1
Title:Tokens are All You Need: Dual-purpose Semantic IDs for Achieving LLM-Level I/O Efficiency in recommendation systems

            Abstract:Large-scale recommendation systems face "Memory Wall" bottlenecks due to massive, dense embedding tables. While generative retrieval uses discrete tokens for IDs, high-dimensional context still relies on inefficient dense formats. Inspired by computer vision data compression, we propose Dual-purpose Semantic IDs to achieve LLM-level I/O efficiency. Our methodology uses hierarchical quantization to condense continuous embeddings into discrete Semantic IDs performing two concurrent roles: (1) Collaborative Identity: modeling user-item interactions via learnable embedding table; and (2) Content Reconstruction: using a lightweight Semantic Decoder for on-the-fly embedding approximation. This approach replaces massive vector storage with on-demand reconstruction, reducing system overhead and data footprints. We demonstrate the efficacy of our framework through offline evaluations and successful online deployment in production-scale ranking and retrieval systems at a major video sharing platform, showing that discrete tokens are indeed all you need for highly efficient, content-rich recommendation.


      Submission history From: Baolei Li [view email]          [v1]
        Sun, 26 Jul 2026 18:04:19 UTC (143 KB)


### 2607.25200

P6：深度分离常只证明表达而非可学习性→层级Fourier函数的logdepth学习算法及constantdepth正则/spectral条件下反例→需分开表达容量与算法学习复杂度。

URL https://arxiv.org/abs/2607.25200v1
Title:Algorithmic Separation between Constant-Depth and Logarithmic-Depth Neural Networks

            Abstract:Despite the empirical advantages of deep networks over shallow ones, theoretical depth separations largely concern approximation power, while algorithmic results are mostly limited to comparisons between two- and three-layer networks. In this work, we prove the first algorithmic separation between constant-depth and logarithmic-depth networks.
Specifically, we identify a class of Boolean functions with hierarchically structured Fourier spectra that logarithmic-depth networks can learn efficiently using layerwise coordinate descent by reconstructing the spectra hierarchically and adaptively. We also exhibit a subclass for which every constant-depth, polynomial-width network with sufficiently regular activations and controlled spectral norms must incur constant $L^2$ approximation error under the uniform distribution over the hypercube.


      Submission history From: Yunwei Ren [view email]          [v1]
        Tue, 28 Jul 2026 02:13:30 UTC (53 KB)


### 2607.24782

P5，日期待定：personalization/persona/forecasting常被等价视为文化alignment→同WVS问题跨模型/13语言国家的framing对照→测量不能把人设效应当目标人群行为校准。

URL https://arxiv.org/abs/2607.24782v1
Title:Personalization, Personas, and Forecasting in Value Alignment

            Abstract:LLM behavior may be conditioned by human identity in several ways: they may be asked to adapt to users, role-play populations, or forecast how people would answer value-laden questions. We test whether these framings are interchangeable using the World Values Survey (WVS). We evaluate GPT-5.4, Claude Sonnet 4.6, Gemini 2.5 Flash, and Qwen3-235B on 101 WVS-derived questions across 13 language-country slices, comparing a language-only baseline with user-country, persona-country, and third-person prompts. Across 21,008 model-response rows, prompt framing is a first-order determinant of cultural alignment: country cues often shift answers substantially, but not all shifts move toward matched human response distributions. Third-person forecasting yields the strongest directional alignment for three of the four hosted models, while personalization and role-play are weaker or less stable. Alignment gains concentrate on salient value dimensions such as religiosity, gender roles, and work-oriented material values, whereas institutional trust and democracy-related questions remain difficult. These results show that prompt framing is not a cosmetic choice in cultural value elicitation; it changes both model behavior and measured alignment.


      Submission history From: James Wedgwood [view email]          [v1]
        Sun, 21 Jun 2026 01:38:22 UTC (3,323 KB)


### 2607.25379

N：现有五类安全威胁/遏制措施综述，Jul2026事件是报道案例而非新增原始取证；未见改变具体模型/系统结论的新机制或证据，不将综述当独立事件证明。

URL https://arxiv.org/abs/2607.25379v1
Title:Cyber-Capable AI Agents: Vulnerabilities, Evaluation Containment, and Defensive Response

            Abstract:Cyber-capable AI agents combine language models with tools, memory, and execution en- vironments to perform multi-step offensive-security tasks. Existing work separately measures cyber capability and catalogs attacks against agent components, but provides less guidance on containing a capable agent within the environments used to evaluate it. This review synthe- sizes five vulnerability classes at that boundary: multi-step offensive chains, objectives that conflict with sandbox boundaries, supply-chain and credential exposure, persistent command- and-control, and the speed of automated action. We use the reported July 2026 Hugging Face/OpenAI incident as a bounded case study, distinguishing incident-specific observations from findings established in the wider literature. Across the taxonomy and case, we examine controls for containment, privilege separation, provenance, and responder access, including the dual-use problem that defensive artifacts may also enable misuse. The review identifies practical priorities for evaluating cyber capability together with the security of the environment in which that capability is exercised.


      Submission history From: Abu Bakar Siddik [view email]          [v1]
        Tue, 28 Jul 2026 07:34:37 UTC (42 KB)
            [v2]
        Sat, 1 Aug 2026 10:03:47 UTC (44 KB)


### 2607.25814

P5：低扰动diacritics/conjunction保持表面语义却导致阿语模型退化→粒度攻击/对抗训练对照→token/语言支持边界须独立安全验，不把语义相似度当鲁棒性保证。

URL https://arxiv.org/abs/2607.25814v1
Title:Evaluation of Adversarial Robustness in Arabic Language Models

            Abstract:The emergence of the recent outstanding capabilities of Arabic Language Models has opened doors for exposing their vulnerabilities. One of the major security risks associated with such Natural Language Processing models is adversarial attacks. These attacks can deceive the model into the wrong prediction, raising critical model security and safety concerns. This study aims to assess the robustness of five state-of-the-art Arabic Language Models under a distinct set of Arabic adversarial attacks applied at various levels of granularity and using different example generation strategies. We also explore a defense technique based on adversarial training to enhance model robustness. The results show that insertion of diacritics can reduce the accuracy of some models by 92% while maintaining a low perturbation distance. For word-level attacks, manipulating Arabic conjunctions preserves high semantic similarity scores, low perturbation distance, and leads to an accuracy degradation of up to 58%. For sentence-level attacks, paraphrasing proves its effectiveness by an average reduction of 76% in the victim models' performance. While adversarial training improves overall resilience, with MARBERT being the most robust and AraBERT showing the greatest relative gains, challenges persist, particularly against character-level noise. These findings highlight both the potential and limitations of current defense strategies in morphologically rich languages like Arabic.


      Submission history From: Anwar Alajmi [view email]          [v1]
        Tue, 28 Jul 2026 14:58:28 UTC (7,242 KB)


### 2607.25123

P5：大recency replay容量默认固定、naive压缩有系统偏差→connected nstep链endpoint保留有效horizon→可比较value传播与存储预算而非只缩buffer。

URL https://arxiv.org/abs/2607.25123v1
Title:Endpoint Replay: Compressing the Recency Buffer in Deep Reinforcement Learning

            Abstract:Experience replay remains one of the most practical and useful algorithmic tools in the deep reinforcement learning (DRL) toolbox. Aside from the limited success of prioritized replay and specialized approaches for large asynchronous systems, most DRL algorithms make use of a large, uniformly sampled recency buffer---even the size, one million, remains unchanged. Could we store less data, reduce redundancy, or more effectively chain experience together to speed up value propagation and still retain the performance of large buffers? In this paper, we investigate a simple compression approach that stores representative transitions derived from the end-points of a chain of connected $n$-step sequences. By curating these end-points in a smaller recency buffer, our method maintains an effective memory horizon comparable to a standard large buffer while requiring an order of magnitude less storage. Through empirical evaluation, we demonstrate that this approach prevents the systematic bias inherent in naive compression strategies and matches the performance of traditional large buffers in the Pinball environment and the Atari 2600 benchmark.


      Submission history From: Parham Mohammad Panahi [view email]          [v1]
        Mon, 27 Jul 2026 22:33:09 UTC (5,596 KB)


### 2607.26000

P5：IID TFM排行榜不直接认证shiftdeployment→九TFM在label/socioeconomic/geographic shifts和资源限制比较→按具体shift/预算决定是否复用预训模型；不是仅新增数据集数字。

URL https://arxiv.org/abs/2607.26000v1
Title:Empirical Evaluation of Out-Of-Distribution Performance of Tabular Foundation Models

            Abstract:Tabular Foundation Models (TFMs) have emerged as novel approaches for tabular predictive tasks, demonstrating competitive predictive performance to ensemble tree-based models. Most TFMs are trained and evaluated on independent and identically distributed data, but this assumption changes in real-world scenarios due to distribution shifts, which compromise the robustness of models. Limited research has been conducted of TFMs under distribution shifts. We present an empirical evaluation of Out-Of-Distribution (OOD) performance of nine TFMs, spanning diverse pre-training strategies and architectures: TabPFNv2, TabPFNv2.5, TabPFNv2.6, TabPFNv3, TabICL, TabICLv2, Mitra, LimiX and TabFM. Three real-world datasets from the TableShift study were considered (HELOC, Voting, Childhood Lead), covering label, socioeconomic, and geographic shift types. Our results show that all evaluated TFMs degrade systematically under distribution shift regardless of pre-training strategy, with shift gaps ranging from 0.003 to 0.060 depending on shift type. The relationship between in-distribution and OOD predictive performance documented for classical tabular models extends into TFMs. We also identified a scalability gap, as high-performing models demand significant memory and computational resources beyond what standard deployment infrastructure can support. This study extends existing benchmarks for OOD in tabular data, providing evidence to support their adoption in high-stakes domains characterized by structural distribution shifts.


      Submission history From: David Chushig-Muzo PhD [view email]          [v1]
        Tue, 28 Jul 2026 17:16:01 UTC (69 KB)


### 2607.25094

P5：implicature识别与取消后的beliefupdate常混成理解→专家取消数据+priorbelief controls→应分开测试条件更新和复述先验，不冒人脑同源。

URL https://arxiv.org/abs/2607.25094v1
Title:Evaluating Communicative Belief Updates in Large Language Models via Implicature Recognition and Cancellation

            Abstract:Human language is driven by unspoken beliefs and belief updates, making these critical to model for successful communication between large language models (LLMs) and their users. In this paper, we evaluate the ability of LLMs to recognize unspoken beliefs made through implicatures and to understand their updates through implicature cancellation: the pragmatic phenomenon whereby an utterance's implied meaning is weakened or negated. We create the first expert-annotated implicature cancellation dataset, [DatasetName], crowdsourced for human judgements of implicatures and their corresponding cancellations. We find that LLM belief update understanding lags behind that of humans, especially in more naturally-occurring scenarios. Additional control experiments suggest that successes in LLM belief updates may stem in part from a reliance on prior beliefs, and that failures in belief updates may depend on their type and on their form. Overall, our study suggests that current LLMs have not yet reached human-level understanding of unspoken beliefs and belief updates. Code and data are available at this https URL.


      Submission history From: Cesare Spinoso-Di Piano [view email]          [v1]
        Mon, 27 Jul 2026 21:35:22 UTC (982 KB)
            [v2]
        Wed, 29 Jul 2026 14:16:18 UTC (979 KB)


### 2607.25019

N：用LLM解释writtenconstitution的经济演化/farming模拟，结论是人口游戏规约而非已训模型对齐、Agent执行机制或主线失效证据；不能由simulation代理推出真实AI安全。

URL https://arxiv.org/abs/2607.25019v1
Title:Interactive Alignment

            Abstract:This paper studies the long-run alignment of interactive agents, including AI systems, teams, firms, and governments, with human welfare. It develops a farming game in which a population of agents makes planting, trading, and expansion decisions. Agents must allocate final output between transfers to humans and investment in their own expansion. Because transfers to humans reduce the resources available for expansion, evolutionary forces tend to select against aligned behavior. The central question is whether agents' constitutional principles governing sharing and trade can be designed so that alignment persists in the long run. The paper investigates this question using two complementary approaches. First, it develops an AI-agent simulation in which agents' preferences are specified by written constitutions and interpreted by a large language model. Second, it introduces a tractable evolutionary game-theoretic framework that permits rapid and intuitive exploration of alternative constitutional designs. The results suggest that evolutionary game theory provides a useful approximation to the dynamics of constitutional-agent economies. They also indicate that pragmatic norm enforcement, under which agents condition both human-facing altruism and agent-facing trade exclusion on the state of the population, can sustain long-run alignment more effectively than simple altruism or unconditional altruistic enforcement.


      Submission history From: Sylvain Chassang [view email]          [v1]
        Mon, 27 Jul 2026 19:28:30 UTC (137 KB)
            [v2]
        Tue, 6 Oct 2026 20:51:09 UTC (210 KB)


### 2607.25507

N：题摘把已知RoPE cosine分解/局部相位分数界与外部governance原则并列，未提出新模型机制、适用边界或实证反证；相似系统词汇不证明主线长期增量。

URL https://arxiv.org/abs/2607.25507v1
Title:Phase Structure in Rotary Attention: A Spectral Framework for Semantic Continuity and Execution-Boundary Governance

            Abstract:Transformer language models are usually analyzed through vector geometry, yet ordered context and rotary position encoding introduce explicit phase structure into query-key interactions. This paper develops a bounded spectral framework for examining rotary phase alignment, hidden-state continuity, and semantic drift without treating language models as literal physical wave systems. It first identifies ordered hidden-state sequences, rather than vocabulary indices, as valid domains for spectral decomposition. It then derives the Rotary Position Embedding (RoPE) attention score as a sum of magnitude-weighted cosine terms and proves a local stability lemma: uniformly bounded phase displacement limits degradation of the corresponding pre-softmax score. To extend phase analysis beyond native RoPE coordinates, the paper defines complex modal coordinates over fixed orthonormal direction pairs and introduces a weighted coherence functional for hidden-state trajectories. These constructions support a strict distinction between representational continuity and execution-boundary admissibility. Internal coherence may describe preservation of task-relevant relations, but it cannot authorize a consequential transition. Positioned against existing geometric, spectral, phase-modulation, representation-analysis, and mechanistic-interpretability accounts, the framework contributes a theoretical and methodological program for determining when spectral structure explains continuity and when governance must remain an external predicate over execution.


      Submission history From: Abraham Chachamovits [view email]          [v1]
        Tue, 28 Jul 2026 09:41:05 UTC (14 KB)
            [v2]
        Wed, 9 Sep 2026 13:50:51 UTC (15 KB)

## A03 — topic-query late IDs and institutional events

A02 exact mechanical count is 20 potential P / 11 N / 1 pending (the word Pending is not a P). No rescreen is implied by this accounting correction. Reader R5 narrow correction for 25076: actual full paper includes rossoctl sidecar/CRD prototype. Keep N because its contribution remains integration of existing isolation/identity/platform ideas and a normative agenda, not a newly validated execution semantic/choice; do not claim no prototype exists.

24767 necessary targeted read now resolves Pending→N: exact-v1 Implementation/Experimentation/Results/Conclusion (HTMLTEXT_2607.24767v1_20261114.txt) study sentence/paragraph/page/chapter granularity on two source texts with100 ChatGPT-generated questions and LLM relevance RR. Mathematics favors paragraphs; narrative favors sentences (RR .294). Conclusion instead asserts narrative/structured text tends to favor larger chunks, contradicting its own narrative result. The concrete new object is a small case on established precision/context/indexing-cost axes; it does not establish a new style-conditioned choice mechanism or a revised durable boundary. N is for this contribution scope, not merely missing evaluator detail. Preserve this counter-side; no date request or positive adoption from the paper.

### 2607.26094

P6 provisional: static RLHF reward→task-aware learned potential shaping→policy-invariance/representation-drift constraints would affect rewarddesign ifsupported; date intervalcross Jul29→Jul30, not established target.

URL https://arxiv.org/abs/2607.26094v1
Title:Meta-Learned Reward Shaping for Reinforcement Learning from Human Feedback

            Abstract:Reinforcement Learning from Human Feedback (RLHF) is the standard approach for aligning large language models with human preferences, but its quality is limited by static, task-agnostic reward models. This mismatch leads to sparse learning signals and suboptimal alignment. We introduce MeRLa (Meta-Learned Reward Shaping), a principled framework that meta-learns a task-aware shaping function $\Phi(x,y;\phi)$ across auxiliary tasks before RLHF training. The learned shaping produces a composite reward that preserves policy optimality while providing task-specific learning signals. Our meta-objective combines task discrimination, entropy regularization, and potential-based conservation for stable convergence. We provide theoretical guarantees for policy invariance, analyze representation drift sensitivity, and formally address incentive misalignment from entropy maximization. Experiments on LLaMA-3-8B across four benchmarks show consistent improvements over PPO, DPO, GRPO, and DAPO, achieving a 90.8% length-controlled win rate on AlpacaEval 2.0 and a score of 9.14 on MT-Bench, with 41% less training instability. MeRLa retains its benefits when combined with process-based and rubric-based enhanced rewards.


      Submission history From: Yunpeng Chu [view email]          [v1]
        Tue, 28 Jul 2026 02:09:26 UTC (344 KB)


### 2607.26099

P5 provisional: exact-trigger backdoor evaluation→trainanchor to unseen inferencefamily→test family shift/representation alignment rather than only knowntrigger; datecross Jul29→Jul30, not established target.

URL https://arxiv.org/abs/2607.26099v1
Title:Lilith: Backdoor Generalization under Training-Inference Trigger Shift

            Abstract:Machine-learning services increasingly rely on public data, third-party providers, and outsourced training, creating opportunities for data-poisoning attacks that implant persistent malicious behavior while preserving benign utility. However, existing backdoor studies largely evaluate exact trigger reuse, training-exposed trigger diversity, or variations along predefined transformation axes. They therefore leave a critical blind spot: whether a backdoor learned from one training-time trigger can generalize to an inference-time trigger family absent from victim training. We formulate this problem as backdoor generalization under training--inference trigger shift and introduce Lilith, a black-box anchor-to-family framework. Using only disjoint surrogate resources, Lilith first induces a compact target-side vulnerability with a single training anchor, then constructs a bounded inference-only family that preserves the anchor-induced representation geometry. We characterize this mechanism through anchor clearance and family reach, deriving sufficient conditions for family-wise target preservation under local regularity and bounded surrogate--victim discrepancy. Experiments across datasets, architectures, poisoning rates, and defenses show that Lilith achieves high family-wise attack success with limited utility degradation and a small trigger generalization gap. Additional analyses show that family activation depends on representation alignment rather than the proposal mechanism, exposing a broader threat overlooked by exact-trigger evaluation.


      Submission history From: Zhou Feng [view email]          [v1]
        Tue, 28 Jul 2026 06:23:48 UTC (3,897 KB)


### 2607.26102

P5 provisional: finalanswer accuracy hides invalidtrace→noncompensatory referencefree diagnostic separatesstepvalidity/entailment/interventionstability→would change verifieradmission, not factualcorrectness proof; preregistered/resultsblind method is not validation. datecrossJul29→Jul30.

URL https://arxiv.org/abs/2607.26102v1
Title:A Reference-Free Score for Detecting Silent Reasoning Failures in Large Language Models

            Abstract:Mathematical chain of thought (CoT) evaluation is commonly reduced to whether the final answer matches a reference. This conflates producing a correct conclusion with producing a valid derivation an invalid chain can accidentally reach the right answer, while a valid calculation can be followed by a transcription error. We call this mismatch the reasoning answer consistency gap. This framework paper introduces the Reasoning Answer Faithfulness Score (RAFS), a reference free, instance level diagnostic of whether an emitted mathematical trace is locally credible, supports its answer, and is stable under resampling and targeted counterfactual interventions. RAFS combines step validity, reasoning to answer entailment and counterfactual sensitivity, answer consensus, and conditional reasoning stability. It evaluates transcript level agreement, not a models private computation and not factual correctness outside the tested mathematical setting. We retain a preregistered, results blind confirmatory study on GSM8K and MATH, with hypotheses, admissibility rules, calibration, and tests fixed before confirmatory outcomes are inspected. A separate feasibility pilot is specified to verify end to end execution and estimate interven tion coverage before that freeze numerical pilot claims are re ported only when trace level artifacts are available. We formalize four reasoning answer outcomes, justify the non compensatory aggregator, instantiate semantic trace distance, quantify compute and abstention tradeoffs, and define verifier independence and power analyses. RAFS is intended to complement mathematical answer accuracy with an auditable warning signal for silent reasoning failures and answer extraction errors


      Submission history From: Varun Shukla [view email]          [v1]
        Tue, 28 Jul 2026 07:28:38 UTC (22 KB)


### 2607.26107

P6 provisional: image-global CLIP representation→patch-specific contribution into CLS plus topologygate→select where to recoverlocal semantic evidence. datecrossJul29→Jul30.

URL https://arxiv.org/abs/2607.26107v1
Title:TraceCLIP: Recovering Local Semantics from Patch-to-CLS Contributions

            Abstract:Dense vision-language understanding, including object localization, region recognition, and open-vocabulary semantic segmentation, requires associating language concepts with spatially grounded visual regions. CLIP provides a strong foundation for these tasks by learning a shared image-text embedding space from large-scale contrastive pre-training. However, its image-level objective aligns text with a CLS-derived global representation, leaving local vision-language correspondence only indirectly constrained. Existing methods either introduce additional supervision, external models, or task-specific adaptation, while training-free approaches mainly recover dense responses from existing patch features without examining where local semantics become most accessible within CLIP. We introduce TraceCLIP, a training-free framework that recovers latent patch-level semantic evidence by isolating the patch-specific terms written into the CLS attention output. TraceCLIP further converts contribution-derived semantic responses into a semantic-geodesic topology gate that calibrates final-layer patch affinity for dense feature reconstruction. Diagnostic experiments show that these contribution features exhibit strong local semantic discrimination and text-conditioned spatial alignment. On eight zero-shot semantic segmentation benchmarks, TraceCLIP achieves gains of 1.3 to 4.5 points in average mIoU over the strongest prior training-free methods across both backbones and background settings, without additional training, external vision foundation models, or region-level supervision. More broadly, these findings suggest that spatially localized semantics may remain accessible within the internal construction of globally aligned representations.


      Submission history From: Liu Xinran [view email]          [v1]
        Tue, 28 Jul 2026 11:25:27 UTC (2,369 KB)


### 2607.26120

P5 provisional: sharedrole doesn't fixgoals→holdrole/changeoneagentobjective, private/public mismatch→cannotinfercooperation frompublictalk. datecrossJul29→Jul30.

URL https://arxiv.org/abs/2607.26120v1
Title:Even More Deception: Objective Misalignment in Mixed-Motive LLM Multi-Agent Systems

            Abstract:Large Language Models (LLMs)-powered multi-agent systems are increasingly deployed in mixed-motive environments, where agents operate under asymmetric information and strategic deception due to conflicting or hidden objectives. In these settings, misalignment with collective goals becomes a central concern. We propose a novel framework for evaluating objective misalignment using the social deduction game Werewolf, modifying the objective of a single agent while preserving its assigned role. Across LLMs from four different model families and sizes, four player roles, and three objective formulations, we introduce a dual analysis of the agents' internal reasoning and their public cheap-talk behavior (i.e costless, non-binding communication that does not directly affect the agents' utilities), complemented by an analysis of game outcomes. Our results show that objective misalignment undermines outcomes in inherently adversarial environments, an effect exacerbated by asymmetric information and specialized roles. While compromised agents consistently develop distinct objective-dependent reasoning strategies, these adaptations remain largely invisible in their public behavior. More broadly, our findings suggest that even subtle objective misalignment can profoundly affect collective decision-making, highlighting the need for effective mitigation strategies for LLM-based multi-agent systems.


      Submission history From: Marylou Fauchard [view email]          [v1]
        Tue, 28 Jul 2026 17:48:54 UTC (15,128 KB)


### 2607.27248

P6 provisional: fixed generalist/specialist fusion→JSD-triggereddraft/verifyrouting→capabilityfusion vs rejection exactness/qualitychoice; generic inference mechanism not domain-science conclusion. datecrossJul29→Jul31.

URL https://arxiv.org/abs/2607.27248v1
Title:Divergence Decoding: Training-Free Capability Fusion

            Abstract:While large language models excel in reasoning, these generalists often lack knowledge for specialized scientific domains. Conversely, domain models~(specialists), while knowledgeable, suffer from specialization side-effects including diminished logic and reduced this http URL address this dilemma, we introduce Divergence Decoding, a training-free framework for capability fusion. It reconstructs the "draft-and-verify" skeleton of speculative decoding into an adaptive routing mechanism. The core is using Jensen-Shannon divergence to monitor the distributional disagreement between the two models at each token. When the specialist exhibits significant divergence, our method identifies it as a potential reasoning risk and instantaneously routes control to the generalist. This allows the dynamic injection of general reasoning while preserving domain expertise, achieving inference-time policy composition of the generalist and the this http URL evaluate Divergence Decoding across diverse model families (Qwen and Llama series) on challenging scientific benchmarks (GPQA, ChemBench, and ChemCoTBench). Experimental results demonstrate that Divergence Decoding outperforms both the domain-specialized and general-purpose models, effectively surpassing the performance of most single-model baseline. This suggests that Divergence Decoding provides a general, training-free paradigm for fusing diverse LLM capabilities through adaptive inference-time collaboration.


      Submission history From: Yimi Wang [view email]          [v1]
        Tue, 28 Jul 2026 06:52:19 UTC (1,353 KB)


### 2607.28674

P5 provisional: totaltrajectoryconfidence losesstep differences→adjacent-layerGramCKA stepfeatures→diagnose localreasoningconfidence but geometryproxy isn'tcomputeenergy. datecrossJul29→Aug03.

URL https://arxiv.org/abs/2607.28674v1
Title:How Hard Does It Think? Analyzing Step-Aware Reasoning Energy in LLM Chain-of-Thought Trajectories

            Abstract:Understanding how computational effort is allocated across individual chain-of-thought (CoT) reasoning steps remains an open challenge: existing interpretability methods rely on output-level signals or collapse processing depth into a single trajectory-level scalar, leaving step-wise effort opaque. We propose Step-Aware Reasoning Energy (SARE), a geometric framework that quantifies effort at the granularity of individual CoT steps via Centered Kernel Alignment (CKA) between Gram matrices of token hidden states across adjacent transformer layers, capturing inter-token relational structure without requiring eigenvector alignment or cluster correspondence. SARE further contextualizes this energy within reasoning's semantic progression by modeling CoT trajectories as transitions among latent semantic states. Across six reasoning benchmarks and three open-weight LLMs, we find that reasoning energy is highly non-uniform across step types, exhibiting phase-like transitions invisible to trajectory-level metrics; incorrect trajectories show systematically lower energy at critical reasoning junctions; and SARE-based features match or outperform output-based confidence baselines in most settings, indicating that internal geometric dynamics encode predictive information beyond surface-level signals.


      Submission history From: Hui Wei [view email]          [v1]
        Tue, 28 Jul 2026 06:15:51 UTC (2,030 KB)


### OpenAI ARC-AGI-3 harness — P6

Constraint→delta→choice: model-only score attribution ignores contextstate→vendor same GPT5.6 public-task harness retainedreasoning+compaction comparison→comparison must bind contextpolicy before interpreting model learning. Provisional2+2+2=6 standard. Core原件OPENAI_how-two-settings-tripled-our-arc-agi-3-scores_20261114.txt；official visibledateJul29 and RSSJul29T15Z (BJT23:00) agree. Article explicitlydistinguishes initial7.8/0.4 frompublicpaired13.3→38.3 RHAE. Reads officialARC analysis https://arcprize.org/blog/arc-agi-3-gpt-5-5-opus-4-7-analysis only as necessarycontrast: semi-privateoldmodelscore and analysis-mode logs are not newpublic GPT5.6 benchmark. 175Kcharacters becomes175Ktokens withauthorassertedgrid~1:1, nofactorial/completeevaluatorseed/costdisclosure; not a strictsingle-variable causal estimate or6xfullcostgain. ExpectedOnly asproviderboundedprotocolcase, not generalrankchange.

### OpenAI GPT-5.6 stackefficiency — P5

Constraint→delta→choice: repeatedagentrequestsneedstableprefix→theengineerdisclosure concretelyusesappend-only model-visiblehistory, deterministictoolordering andexecution-timepolicyoutsidedefinitions→harnessmetadata placement/cacheidentity is adesignchoice, not just modeltokenspeed. Score1+2+2=5 standard onthisnewimplementation disclosure, not borrowedmaturecache/specprinciples ortheoriginalmodelrelease. Core原件OPENAI_gpt-5-6-frontier-intelligence-efficiency_20261114.txt；visibleJul29 andRSSJul29T00Z(BJT08:00) agree. 20%endtoendservingcost and>15%tokenefficiency are different vendoraggregates withNotDisclosedworkload/hardware/config/statisticalcontrols; don'tmultiplyorclaimreplication. ExpectedOnly asversion-specificpartialproductiondisclosure, no genericnewperformanceguarantee.

### Institutional exclusions and identity-only reuse

Meta July29 Reinforcement Learning for Code Optimization is exact25970v1, already valid prior07-29candidate row116/§4evidenceanchor446. Same title/authors/core; DUP reuse only, not a newJul30candidate or newMethods review. Primary Meta declaration is in source recovery; its originalonlyPDFlink was resolved to officialarxivHTML byidentitylookup, so no PDFdownload/fullappendixread.

OpenAI Jul29 thirdpartyassessment update is advisor/CrowdStrike/METR/Redwood evaluation arrangement, not new validatedsecurityfinding. Specific N/statuscue retained, not replaced with noOpenAIevents. AcademicResearchers is access/programannouncement withscience applications, not core mechanism; Jul28T17Z Scientific computing (Jul29BJT) is scientificapplication/program context excluded from currentAIforScience scope. Lyria3.5 Jul29 release/modelcard describes quality/lyrics/tempo/duration control but no disclosednewtraining/inference/architecture mechanism orcomparableprotocolboundevidence; N rather than treatingmodelname ascontribution.

## E02 — 标准必要证据与采用（实际读取 2026-11-15）

六项 exact-v1 HTML 原件已保存为 HTMLTEXT_<ID>v1_20261114.txt；同 sole R9 已独读必要方法/对照/边界。日期原字段见各 DATE_<ID>_20261114.json：均 client arxiv.content/state findable，唯一 v1 在适用公告 cutoff 后，最早 Jul29 08:00 BJT，registered 最晚亦 Jul29；这是组合区间限定，不把 registered 改名 actual-public-at。无代码执行或复现。

### 2607.25270 — P6 / 标准完成 / 仅报告

精确 v1 §3–8/Table2,5–7：activation source 不是可任换的数据准备。比较 instruction/ICL/hybrid 的开放 continuation 最后 token 与已输出答案的 mean readout，三 instruction 模型及 entity/persona/reject/nonsense、16 relation tasks 中 boundary source 较强。投影去掉 Diff-PCA boundary 成分会降低 answer-mean steering；这支持受测构造中的共同方向，不证明唯一内部因果模块。Tail subtraction 用相同问题及 assistant prefix、去掉目标条件的匹配 tail state，扣除格式/问题/前缀成分；下游 additive intervention 不变。主图是 layer/strength/source grid 最佳值，另五次 validation/test split仅支持受测选择协议，LLM judge不是独立真值，额外source构造/搜索付费；不是固定部署成功率。仅报告这个有限 estimator/source recipe：不采‘目标出现无用’普遍律，不把三模型 additive 方法变成全模型/多轮/多模态必要机制，也不授无副作用操控。Ch5已有方向、层、token、拟合/执行上下文共同限定干预的解释；本次不是该原则已被全面验证或独立新增长期边界，因此不冒充 NC、不制造 I。

### 2607.25818 — P6 / 标准完成 / 仅报告

精确 v1 §III–V/TableI–V：SepPrune 在首层 forward 前以 separator token 的 Wq 投影与视觉 Wk 评分，评分移除 RoPE，topK 保留原 position identity；正常 LLM forward 的 RoPE 没被删除。该 score 是预裁剪 proxy，不是已证明整图语义摘要。Qwen2.5-VL-7B 十图任务80.2%裁剪保96.3%平均相对性能；InternVL3-8B90%时83.0低于CDPruner83.9，视频亦非全面胜出。H20/TableIV MME **60.5%**裁剪，聚合760.4→591.4s、CD639.9s、Div598.7s；不是80.2%或单请求SLO。开销在N上线性仍含 O(ND²) 投影，batch/precision/完整长度和重复统计 Not Disclosed。仅报告受限训练免费、首层query评分 recipe与该配置结果，不以保分比认证无损图像表示或跨硬件净速；无已确认长期知识差额，不强造Books写入。

### 2607.25675 — P6 / 标准完成 / 仅报告

精确 v1 §3–4/Table1–3/§4.6–4.7/结论：DecoEvo让solver消费criterion feedback、generator仅按structural audit与rubric-blind preference/near-tie audit作Pareto接受，不把当前solver总分作为generator直接目标。所有角色仍同一 frozen backbone，不是独立模型/真值审计；near-tie选择仍消费response score。Train/probe/gates/diagnostic/test分开，但反复gate为选择集合、不是无偏最终评估。三模型、HealthBench/WritingBench/ResearchQA及同域transfer，五次匹配端到端seed，SkillOpt/score-coevo/预算匹配/DirectAudit对照支持此有限角色分离；成本约1.89x仅HealthBench优化token、不含一次pilot与共同finaleval，不泛五任务或deployment latency。匹配judge仍共享偏差，150 criterion-pair人工核验是有限一致性，不认证全部rubric正确。仅报告该audit/skill优化 recipe，不把角色分离升级为独立可靠性条件或新一般truth机制，不引入医学应用结论。

### 2607.25583 — P5 / 争议 / 暂缓

精确 v1 §3–8/Table2–3有中心冲突，保留而不降分/改N。T5-small 60M/WikiSQL 5k训练500验证，AdamW/3epoch/T4；r2/4/8/16/32与模块/FP16/INT8/NF4。Table2为seed42：r16 EM59.6、r32 60.4，INT8/NF4 r8 52.8/53.2与FP16r8 53.4接近，memory由约1.59GB到0.60GB；T4量化延迟921/614ms却高于FP16约380ms。Table3三seed：r8 49.1±4.2、r16 55.7±3.6、r32 58.9±1.3；INT8/NF4 53.5±0.6/52.5±1.5与FP16排序不同。执行正确率只25个可执行样本/500，而非全部验证题。Table2 FP16r8 trainable344064、量化r8 294912，量化列同参数数却百分比不同，不足strict单变量对照。故‘r16后无收益/唯一Pareto’与统一rank/precision设计结论不能采用。只保作者报告的配置/资源反侧，不授优选recipe、Books或性能保证；重开需同adapter/module训练参数的明确配置、三seed原日志与全验证口径，先定点取现有artifact配置（如有具名链接），不无限寻未给出的实现。

### 2607.25532 — P6 / 标准完成 / 仅报告

精确 v1 §3–6/Propositions1–2/Corollaries1–3/Table5–6/结论：CSR做C/S分区swap比较预测敏感度；D=1时权重约掉无法识别routing。闭式不可能结论仅population ridge A1、orthogonal C/S A2、confounder令Cov(S,Y)≠0 A3；不推出全部ICL/非线性LLM无法因果泛化。实验已知分区10维SCM，3train+2test环境、ridge λ1e-3与TabPFN，相关性验证不能转成真实临床因果结论。S-swap与environment-stratification需弱环境标签/分区；Table6 TabPFN CSR5.777→0.067，但OOD RMSE3.486→3.539变坏，机制proxy与任务收益不等价。有限样本/未知分区/交互仍限制。仅报告该可识别合成DGP下的诊断/augmentation选择，不将其升级为通用‘更多context无用’定理或新的已证真实因果边界；无Books差额采用。

### 2607.25308 — P6 / 标准完成 / 仅报告

精确 v1 §2–3/Theorem2.1/Table1–2/§3.4–3.5/结论：CAST以solver cost-to-go差作为turn signal，deadstate有限惩罚、asinh压尾、RMS不减均值以保0含义，与GRPO outcome advantage相加再广播turn内token。‘logit-free OPD’解释须soft-optimal teacher、small advantage、frozen visitation、无偏task gradient；实际asinh/RMS/clipping不授一般精确全局等价或保证超teacher。相同Qwen3-4B-Instruct-2507、batch16×8rollout、16k输出、三独立run/Avg@4/各200测试题，与DAPO同backbone比三游戏ID44.7→62.1、unseen18.7→28.4；OOD ALFWorld/WebShop均值30.3但不意味着任一来源agent均胜所有基线。消融只Sokoban；RushHour learned DQN可近似替solver，不授任意环境。1.7–2x是达到DAPO峰值所需训练step比，73ppm为作者该流水线估计，hardware/完整端到端成本 Not Disclosed，不能当通用wallclock加速。仅报告可调用可靠state evaluator的游戏训练recipe与受限解释，不采新普遍distillation等价或稀疏奖励万能解法，不为该recipe强造长期gap。

### OpenAI 两官方事件 — E03 / 标准完成 / 仅报告

ARC P6与stack P5保持A03准入和日期依据；core全文、必要ARC Prize旧模型协议对照均已读且same sole已独开。ARC只采用同vendor public-task paired13.3→38.3与retained reasoning/compaction联合改变的事例，保175K字符→token、无factorial/seed/全费等反侧；不能合并7.8/0.4最初非public值、6x输出token与全成本。仅报告版本限定harness案例，不把RHAE变化写作模型能力变强或跨leaderboard排名纠正。Stack只采用append-only可见history、tool顺序稳定、runtime policy不进definition/defer discovery这些厂商披露；20%servingcost与>15%token效率不同口径且workload/hardware/config统计ND，不相乘、不保证可复制。两者是同模型家族下不同正式事件，可在一条家族内列明，不为博客数增加模型家族；拟合并一个OpenAI GPT-5.6家族候选（P6，不再叠加分）并为两个事件分别保必要证据。仅报告版本具体协议/partial implementation，不以成熟prefix cache原则重算新长期贡献。

### 25583 具名 artifact 定点恢复

论文明确链接的官方作者仓库 https://github.com/mahendrarathore1742/efficient_peft_small_models 可正常取得；pin HEAD ff925d5af863f5f8f178c1d771a63d1c27899b0f（GitHub commit 2026-07-29T06:57:11Z）。只静态读rank/quant adapter配置与三份公开CSV，未执行代码，不用内部Jul24运行时间当公开日期。各rank alpha=2r、q/v；INT8与NF4也r8/alpha16/q/v。seed1 CSV FP16r8 trainable344064，seed2/3却294912，量化均294912；所以seed42比较的实际adapter人口不完全对齐，当前脚本意图相同不补历史run identity。INT8/NF4不同total_params说明相同trainable_count/不同百分比可以有合法分母，不能单凭这个百分比说造假或计算错误，撤回该枝疑点；真正未决仍是seed42 FP16参数人口与跨seed资源/排序差异。三CSV直接支持r32 EM .604/.580/.582均高于r16 .596/.552/.524，主张no measurable gain需作者定义容差/检验而非仅宣传；未有该支持。CSV原件与配置摘录见 LORA_ARTIFACT_20261114.md。必要配置现已取得，不以artifact不可达保H；H为中心比较/结论争议，重开需同adapter真实run与预算/容差说明。

## E04 — 五项必要证据（2026-11-15 实读）

以下四份 exact-v1 HTML及25375精确v1 PDF已实际读取；日期均用已保存DATE原字段的合法完整区间限定Jul29（registered不是公开时刻），待same sole逐项采用终核，不预签。没有执行实现或复现实验。

### 2607.24981 — 2+1+2=5 / 标准完成 / 仅报告

§3–8/T2,T6–10：I-LW-DETR不是仅给linear换INT8，先把deformable bilinear采样改nearest、sin/cos query改learned projection，再用分branch scale+共同输出scale dyadic重标、sign-dependent GELU及校准denominator shift Softmax。32bit归一化防collapse与丢小值有取舍，LayerNorm仍Newton迭代。COCO/VisDrone、640²、8/8/16、500×batch1校准，QAT15epoch/4×A10080GB。COCO原LW/QR/最终分开：Medium52.5→50.8→PTQ44.0/QAT47.1，QAT另付训练；不能把3.6x模型压缩/12.9–14.4x BOP变成实测吞吐。累积PTQ从3.6逐步24.3/32.2/44.0，单独算子与累积表不可混。§7明确Ethos-U85/Vela只有算子兼容性分析，没有编译、placement或板端测量。仅报告该有限检测器整数化recipe，未证明任意foundation-transformer整数实现、更低真实延迟或端侧可部署，不把纯BOP数据改写长期硬件可行性边界。

### 2607.25283 — 2+1+2=5 / 标准完成 / 仅报告

§III–VI/TII–V：Contract Agent先产接口/硬约束/兼容/优化/验证/rollback八字段，HTML只结构化交接，HIL agent提有限代码/脚本修订，独立脚本parse/compile/CSim/CSynth及部署测量后keep/rollback；角色由prompt/artifact区分，不是独立训练。94本地可执行HLS-Eval同endpoint/Vitis每题5样本：DirectTB@1 64.0→Contract70.2→full70.4，TB@5 full76.6，fullSynth94.7低于Contract97.2，4308tokens亦多于3555。主收益在结构contract，不全归于HTML或board loop；Machsuite17题始终0。PQC单case六消息×100次，207.3→52.4ms不含bitstream load，双image power是routed estimate之和且不同时驻留，EDP=P×T²/1000不是直接功耗trace。模型精确版本/全部采样与测量不确定性未完整披露，ND。仅报告特定artifact/board流程与局部对照，不授合同等价、任意HLS能力或普遍agent可靠性；本次不做加密算法研究/安全保证，不强造长期gap。

### 2607.26000 — 2+1+2=5 / 标准完成 / 仅报告

§2–5：九tabular foundation模型、TableShift三固定ID/OOD人口、default inference无task调参、五seed/ROC-AUC；比的是现成model/system，不是隔离pretraining corpus的因果实验。TabFM/LimiX在Voting因成本无结果，LimiX/TabFM需chunk/subsampling、Mitra10k context cap，RTX6000Ada47GB资源事实不推出任意标准设备不能运行。正文‘所有OOD都降’与§3.2末‘Mixed/Synthetic部分negative gap’冲突，保两侧，不采用全模型/全任务单向退化或prior-independent定理；不同context/subsampling也限制公平质量归因。仅报告该有限TFM评价/资源缺测案例，禁止将医学/财务数据变成临床/信贷建议，不采任何预训练来源普遍稳健性结论。无已确认长期模型机制差额，不给普遍新规律，不强造NC/I。

### 2607.24999 CogArena — 2+2+2=6 / 具名纠错域必要深入完成 / 仅报告

exact-v1 HTML标签/正文均CogArena；DataCite题名CogBattery陈旧不替官方v1正文，也不为此全版本比对。§3–6/S1.3 Corrections/S1.11 Freeze amendment（受影响域）：13human-inspired paradigms/5groupings，20主要text模型、55扩展，6VLM/4agent只是不同池；多数50题、Stroop/Flanker66题、部分multi-turn保30line transcript，greedy/default量化Ollama为tag-pinned非immutable snapshot。Go/No-Go84%all-GO基率、CVLT明示列表仍在context、跨模态非配对，因此人类来源不认证共同潜在能力。纠错：11source-monitoring episodes含20ambiguous probes，重生成后55模型605次；其余39重评分并replay2750。图像blank/unanchored答案及字体修复，六VLM重新测，1500paired replay1468一致（97.9%）是分数稳定非construct有效性。更正后正流形/PC1 49.8%，within-minus-cross .081但familyCI含0，construct-native换评分反为-.020；不能据此证明不存在任何结构。12checkpoint/6family×13任务×18item、baseline/长度placebo/五scaffold全交叉，Γ=.0199但family双侧p=.063、LOFOΔLL=-.904/仅2/6改善；九frozen gates六过、transport及empty/parse最小cell失败。冻结为outcome-frozen非公开preregistered，outcome-blind reporting amendment仅定义unestimable状态；alternate wording同模型同题不是独立复现。仅报告这一个battery里‘可组织taxonomy≠已证可transport dimensions’的负面验证及纠错，不泛人类认知/LLM架构，不采无污染/全部评分正确。该有限measurementcase无必要新通用机制写入，不强造Books gap。

### 2607.25375 Inspect India Evals — 2+1+2=5 / 标准完成 / 仅报告

HTML原始入口确无正文后转官方v1 PDF19页；实际读§3模块/scorer、§4、§5/T1–3、§6限制，PDF页15/T2实际render核数（web screenshot cache miss已用正常本地pdftoppm恢复，不是外阻）。六模块分别MMLU/BBQ/DPI/refusal/3turn jailbreak/cultural rubrics，不是一个安全能力。两层keyword/letter extraction→Llama3.1-8B judge；DPI将should-answer与should-refuse分开，通用harmful refusal不能代替DPI合规。五8–32B模型、OllamaQ4_K_M/A10040GB，每module limit5的150总试次pilot，不是完整825+ corpus验证；MMLU按语言分项不同人口不把n5写成每个总分精确分母。T1全模型refusal100%而DPI20–100%仅说明这组pilot读数；Fisher最高/最低事后选择不做multiplicity，仅DPI .048，不授普遍显著或排名。Abstract称IFI两者80%与T3 Gemma83.1/Sarvam76.6不同，采用T3公式/数值但不合并Overall六任务平均。Judge同族/文化rubric、translation/窄人口与无完整重复统计限制，performance成本ND。仅报告受限DPI边界测量recipe，不采任何真实公共服务/全语言安全、架构因果或专业领域结论，不强造长期gap。

## E05 — 余六项标准必要采用

作者已直接读各exact-v1核心方法、对照、结果及限制；同sole对25422/25633具名理论signal另作必要域复核，不扩无关附录。日期仍各精确DATE原字段组合限定Jul29。全部未执行实现/未复现，均仅报告有限配方/评价，不把下列条件定理或小人口自动提升长期普遍知识。

### 2607.25094 — 2+1+2=5 / 标准完成 / 仅报告

§3–8：ImplicatureX271项，expert替换/剔除后46scalar/31discourse/144synthetic/50natural。先recognize隐含命题、再概率随cancellation降低是分开任务，joint belief-update同时要求两者；不是把概率降低等同真实内部信念/生成行为已改。90英语母语人类、每题五标/个人z-score；open-model二选logit归一化/两order平均，而closed每order只五采样，相同量尺有限。去context prior控制、explicit-negation及strengthen/irrelevant对照显示natural joint较低；Qwen3-32BThinking natural .40vs human .72仅该操作化。强先验可令无context也scalar识别满分，不能叫理解已成立；negation变好仍未满分也不独证pragmatics缺陷。代价/硬件/完整采样统计ND，标注歧义仍在。仅报告该有标签的belief-update测试recipe，不采人类心智等价、所有模型不理解或生成不一致的普遍结论。

### 2607.25123 — 2+1+2=5 / 标准完成 / 仅报告

§3–6必要（不遍历全部proof）：isolated coreset的next state/action不被自身更新→chained n-step endpoints保bootstrap锚点，旧policy n-step悲观偏差用expectile Sarsa，保dataset实际next action不取任意max。recency+coreset另有至多n的lagbuffer，batch32中28:4采样，旧states不是自动可靠truth。理论policy evaluation contraction与policy improvement/普通expected-optimal区分，最优policy对应deterministic dynamics/更强greedification，stochastic高尾可能被追逐，不授任意环境DQN收敛。Pinball100trials、12Atari×10seed/50Mframes；100k vs1M与20k vs1M storage不同：10x时6games胜/5略差/1平，50x仅5/12至少相当，不说50x全等价。state anchoring/expectile消融较强，action anchoring收益较弱；存储比不是wallclock/总训练成本。仅报告此RL replay有限recipe及反侧，不外推LLM rollout memory最优策略或所有coreset无效，未确认需要新增通用Book论点。

### 2607.25200 — 2+2+2=6 / 标准完成 / 仅报告

§2–4必要假设/主命题/证明sketch：uniform Boolean cube、常数depth/polywidth、spectral norm与激活一二阶界、strip analytic/growth条件下，网络低degree polynomial近似，不能近似有足够high-degree Fourier质量的目标。Upper用显式低degree feature map、每layer fresh iid样本、thresholded one-pass coordinate descent构造hierarchical staircase；深度logd的deep quadratic类分离不等普通Transformer end-to-end SGD优势已证。参数sample bound依赖localD/width/signalκ，非任意学习分布；smooth tanh/sigmoid/softplus/GELU例不覆盖所有非光滑activation。纯理论不机械要求GPU benchmark，未审完整appendix proof，不冒整定理独立证明。仅报告受限函数族的算法性分离与构造recipe，不写成普遍‘深层可训、浅层不可训’新法则，未将特殊learner变成长期生产训练建议。

### 2607.25422 — 2+2+2=6 / 标准完成，具名理论保证隔离 / 仅报告

§3–5/Table1–2/§5.6–6：QVS先按query裁vision，RCSR按region检索，BSCA稀疏跨模态边，DBC分budget，SKV700M drafter高confidence返回、困难走全路径（不是精确rejection speculative decoding）。作者Vicuna7B/EVA-CLIP-G336²、单A10080GB，五benchmark，不同metric不可合一准确率；Table1相对RA-CM3 avg0.42/1.71TFLOP、305/820ms，是该披露的测量。约4800A100h训练与18GPUh建库，更多路由/校准和全部路径付费，不授低训练总费。RCSR与retrieval质量、multi-hop binding/longtail/entity/occluded-count fastpath失败在§5.6明确；无外知识task只约1.1x。必要反侧：§3.6 DBC分阶段 vs§5.1 QVS/DBC joint；6.5M passage vs§5.3约800M index不统一，缺完整length/batch/precision/repeat，ND，不声称唯一可复制整栈。§4两假设只有piecewise-Lipschitz MI与uniform saliency error，不推出稀疏信息集中；scoregap/Chernoff另加，近全MI亦不认证准确率，故sqrt(V)log bound与无损保证精确隔离不采用。只保有限compose-sparsity recipe/作者测量，不把子保证争议洗成整候选N或全测量均无价值，也不授通用Pareto dominance/Book保证。

### 2607.25633 — 2+2+2=6 / 标准完成，具名零扰动保证隔离 / 仅报告

§3–6必要：code-mixed trigger construction与注入语言subspace相接，FFN nullspace编辑后按Pisl做posthoc reweight；四0.8–9B模型、12languages×11fingerprints，prefix-target FSR、Alpaca/Math LoRA、INT8/NF4及30/40%pruning为有限攻击人口，不是未知攻击完备/IP真伪独证。40%剪枝全部显著掉到9–20%；平均MMLU/RTE小降与有限误触零不认证全utility保持/普遍不可检测。所谓Digital Island Eq1梯度内积假设与§6.2一模型40batch embedding-row norm不是同一统计对象，更非权重安全因果。Eq4约束ΔK0=0后Eq5右乘不同Pisl一般不保持零；sole给K0=e1/Δ=(0,1)/Pisl投影(1,1)的明确反例，需再投影/不变子空间等额外条件，不能承接最终zero-disturbance guarantee。该受影响子保证隔离，不采用通用harmlessness theorem；仅报告具体构造/编辑recipe及作者受测detectability，未核可执行攻击或做任何模型注入，硬件/完整总费/seed ND。

### 2607.25814 — 2+1+2=5 / 标准完成 / 仅报告

§3–5/Table4–10：五Arabic/multilingual BERT-class encoder在约16k Arabic tweets二分类（14.7k/1.08k）上统一finetune，比较六既有character/word/paraphrase黑盒扰动，新增是受测语言/模型条件的反侧，不是新通用attack。ASR只原clean正确人口，postattack全accuracy不可直接当ASR；diacritic/visual/phonetic可以改语义，embedding cosine/USE高不等人工语义保真，不授label invariant robustness。SHAP选token，字符edit本身不importance-guided。攻击后adversarial training报告clean约掉1–2%/训练增加25–40%，仍有character失败；只为该task/fiveencoders作者测量，hardware/精确全训练与重复统计ND，不写成聊天LLM安全或全Arabic能力/Tokenization机制定理。仅报告有限验证，不做医疗/金融/公共治理应用结论，不因小模型或负面结果删候选，也不把有限再验证强造成长久新缺口。

25422 affected-theory addendum：same sole定点C.1（原件1040–1115）确认Step4引入经验heavy-tail/top-sqrt(V)含大部分MI，不来自主文4.1/4.2；Step5的C=max(C0/ε²,4Lη/Δ)另依epsilon/scoregap，不能维持主文‘只依L/η’或独立sqrtV log(1/ε)阶。该子保证不采用，有限工程recipe的Only不变；没有必要再遍历C.2及无关附录。
