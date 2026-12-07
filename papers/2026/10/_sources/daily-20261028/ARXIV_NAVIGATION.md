# Oct27 官方日目录主题导航（原始宽导航，不是逐项筛选队列）

读取路径为每个注册分类 `/pastweek?show=2000`，只提取Tue,27Oct2026标题段；当前`/new`已经滚动至Oct28，因此不使用其作为本日材料。以下输出是宽目录中的相关术语导航，不是候选清单；未列者也不据此授语义排除。下方cs.LG单次超时是原快照，后到MODEL_REVIEW已记录Oct27段426条恢复；所列其余分类Oct27段均显示全部条目。恢复列表与27个具名Agent日证独核不是12类全量主题初筛，类别间先去重，完整题摘决定具体贡献，不从关键词直接评分。

本日实际主题为foundation/language/Transformer/MoE/训练优化；LLM runtime、KV、scheduling、accelerator/kernel；multimodal生成、worldmodel与VLA；Agent、RAG、memory与tool协作。原查询串/regex没有完整保存，不补造它们；可复查入口为上述pastweek目标日段和各切片保存的具名标题/完整题摘。Model32、MULTI78与Agent27各自执行具体贡献准入/排除，跨片去重移交不重计；本轮只恢复有效层并对原误冻结12完整AB/决定facts校准为6N/6潜，后者仍按日期/必要/owner缺层继续。988仅初始跨类宽导航，未读者不称已语义排除、不是新增988关闭或全文配额；实际处置与未完位置按各文件末端/唯一REVIEW，主题发现收口与全日验收仍须按真实范围复核。

```text
COVERAGE cs.CL 232 ['Wed, 28 Oct 2026 (showing 108 of 108 entries )', 'Tue, 27 Oct 2026 (showing 232 of 232 entries )', 'Mon, 26 Oct 2026 (showing 106 of 106 entries )', 'Fri, 23 Oct 2026 (showing 117 of 117 entries )', 'Thu, 22 Oct 2026 (showing 137 of 137 entries )']
COVERAGE cs.LG 0 ['The read operation timed out']
COVERAGE cs.DC 42 ['Wed, 28 Oct 2026 (showing 14 of 14 entries )', 'Tue, 27 Oct 2026 (showing 42 of 42 entries )', 'Mon, 26 Oct 2026 (showing 21 of 21 entries )', 'Fri, 23 Oct 2026 (showing 12 of 12 entries )', 'Thu, 22 Oct 2026 (showing 19 of 19 entries )']
COVERAGE cs.AI 433 ['Wed, 28 Oct 2026 (showing 254 of 254 entries )', 'Tue, 27 Oct 2026 (showing 433 of 433 entries )', 'Mon, 26 Oct 2026 (showing 189 of 189 entries )', 'Fri, 23 Oct 2026 (showing 229 of 229 entries )', 'Thu, 22 Oct 2026 (showing 211 of 211 entries )']
COVERAGE cs.CV 290 ['Wed, 28 Oct 2026 (showing 156 of 156 entries )', 'Tue, 27 Oct 2026 (showing 290 of 290 entries )', 'Mon, 26 Oct 2026 (showing 133 of 133 entries )', 'Fri, 23 Oct 2026 (showing 114 of 114 entries )', 'Thu, 22 Oct 2026 (showing 138 of 138 entries )']
COVERAGE cs.RO 138 ['Wed, 28 Oct 2026 (showing 85 of 85 entries )', 'Tue, 27 Oct 2026 (showing 138 of 138 entries )', 'Mon, 26 Oct 2026 (showing 64 of 64 entries )', 'Fri, 23 Oct 2026 (showing 69 of 69 entries )', 'Thu, 22 Oct 2026 (showing 78 of 78 entries )']
COVERAGE cs.AR 23 ['Wed, 28 Oct 2026 (showing 10 of 10 entries )', 'Tue, 27 Oct 2026 (showing 23 of 23 entries )', 'Mon, 26 Oct 2026 (showing 7 of 7 entries )', 'Fri, 23 Oct 2026 (showing 6 of 6 entries )', 'Thu, 22 Oct 2026 (showing 9 of 9 entries )']
COVERAGE cs.PL 7 ['Wed, 28 Oct 2026 (showing 10 of 10 entries )', 'Tue, 27 Oct 2026 (showing 7 of 7 entries )', 'Mon, 26 Oct 2026 (showing 4 of 4 entries )', 'Fri, 23 Oct 2026 (showing 5 of 5 entries )', 'Thu, 22 Oct 2026 (showing 3 of 3 entries )']
COVERAGE cs.OS 2 ['Wed, 28 Oct 2026 (showing 4 of 4 entries )', 'Tue, 27 Oct 2026 (showing 2 of 2 entries )', 'Mon, 26 Oct 2026', 'Fri, 23 Oct 2026 (showing 3 of 3 entries )', 'Thu, 22 Oct 2026']
COVERAGE cs.PF 10 ['Wed, 28 Oct 2026 (showing 7 of 7 entries )', 'Tue, 27 Oct 2026 (showing 10 of 10 entries )', 'Mon, 26 Oct 2026 (showing 3 of 3 entries )', 'Fri, 23 Oct 2026 (showing 2 of 2 entries )', 'Thu, 22 Oct 2026 (showing 3 of 3 entries )']
COVERAGE cs.IR 47 ['Wed, 28 Oct 2026 (showing 37 of 37 entries )', 'Tue, 27 Oct 2026 (showing 47 of 47 entries )', 'Mon, 26 Oct 2026 (showing 17 of 17 entries )', 'Fri, 23 Oct 2026 (showing 27 of 27 entries )', 'Thu, 22 Oct 2026 (showing 25 of 25 entries )']
COVERAGE cs.MA 33 ['Wed, 28 Oct 2026 (showing 27 of 27 entries )', 'Tue, 27 Oct 2026 (showing 33 of 33 entries )', 'Mon, 26 Oct 2026 (showing 14 of 14 entries )', 'Fri, 23 Oct 2026 (showing 19 of 19 entries )', 'Thu, 22 Oct 2026 (showing 16 of 16 entries )']
UNIQUE 988
2610.35846 | Preserve to Expand: Source-Aware Adaptation and Model Merging for Multilingual LLM-Based ASR
2610.35804 | Learning When to Commit: Schedule Distillation for Fast Diffusion Language Models
2610.35793 | Quantifying Claim Smoothing by LLM Research Agents
2610.35698 | From Self-Confidence to Statistical Accuracy: Scaling Human-in-the-Loop Evaluation with Direct and LLM-Assisted Auditing
2610.35685 | Adapting LLM-SC to Living Sacred Heritage: Domain-Specific Extraction, Semantic Networks and Human Evaluation on Pashupatinath Temple Reviews
2610.35616 | Hierarchical Skill Evolution for Coding Agent
2610.35556 | LoopFold: Parallelizing Recurrent Depth in Looped Transformers
2610.35544 | StateLoop: Persistent State for Looped Transformers
2610.35533 | An Algorithmic Account of Few-Shot Concept Induction in Language Models
2610.35423 | INVAR-Agri: Detecting Discrepancies in Multilingual Operator Manuals of Agricultural Implements with a Fine-Tuned LLM
2610.35328 | Constrained Decoding: Harmful or Beneficial? Revisiting Its Impact on LLM Performance
2610.35295 | Did the Model Use That? Counterfactual Training Boosts Self-Attribution in Language Models
2610.35254 | Style over Substance? Linguistic Bias in LLM-based Peer Review Copy title
2610.35201 | DTCA: Denoising Token Credit Assignment for Reinforcement Learning in Diffusion Language Models
2610.35179 | High Scores, Hidden Failures: Evaluating Codebook-Based LLM Content Analysis
2610.35168 | Do Language Models Understand Igbo Culture? Beyond Multiple Choice
2610.35142 | CalibraRL: Confidence-Calibrated Reinforcement Learning for Mitigating Hallucinations in RAG
2610.35082 | CoSA: The Conflict of Skills Attack in Real-World LLM Agent Ecosystems
2610.35054 | From Questions to Queries to Insights: A Schema-Grounded Agentic Workflow for Natural-Language Crash Data Analysis
2610.35042 | SimPOTrans: Self-Adaptation for Offline-to-Simultaneous Speech Translation via Reinforcement Learning
2610.34987 | AskGLP1: A Knowledge Graph LLM Agent for Exploring GLP-1 Experience from Online Patient Narratives
2610.34971 | SVD-Attention: Efficiently Analyzing Attention Blocks in Transformers
2610.34887 | NumTrace: Auditing the Number Provenance of Financial Analyst Agents
2610.34872 | Adaptive Retrieval, Selective Answers: Evaluating Conformal Factuality in Agentic RAG
2610.34860 | Semantic Atoms for Scalable Text Analysis in Data Analytics in the Era of LLM-Based Agents
2610.34809 | Position Matters More Than Channel: Talking a Language Model Out of a Correct Answer
2610.34791 | Text Is the Bottleneck: A Small-Scale Replication of LLM Game Playing in Riichi Mahjong
2610.34790 | BehaviorMem: Building and Evaluating User Memory from Real-World E-Commerce Behavior Streams
2610.34768 | DynEdit: Dynamic Entropy-Guided Sequential Editing for Large Language Models
2610.34735 | iPrefBench: A User-Centric Benchmark for Personalized Mobile Use Agents
2610.34591 | Does the Outfit Change the Price? Context Halo in Vision-Language Model Valuation of an Identical Low-Cost Necklace
2610.34585 | Large Language Models: A Plain-Language Overview for Engineers
2610.34507 | The Price of Scale in Proactive Memory Recall
2610.34350 | Beyond the Opening: Tracing the First Token's Persistent Influence on Reasoning Length
2610.34294 | Factual Yet One-Sided: Stance Poisoning and Evidence Balancing in Retrieval-Augmented Generation
2610.34281 | Transformer to GPT-5: Advancements, Limitations, and Future Directions in Large Language Model Design
2610.34278 | A Russian, a Brazilian, and a German Walk into a Bar, Ask the Same Question-- And Get Three Different Answers: Profiling LLM Perspective Diversity on Contested Topics
2610.34238 | $Δτ$-Bench: Pushing Agents Toward a Moving Capability
2610.34180 | Write What Matters: Disentangling Token Selection from Slot Allocation in Recurrent Memory
2610.34103 | T2D: Target-to-Draft Model Pruning & Adaptation for Efficient Speculative Decoding
2610.34080 | The LALA Benchmark: Evaluating Literary and Linguistic Analysis in LLMs
2610.34074 | Identically Trained Language Models Break on Different Jailbreaks
2610.34073 | Memory Tax: Dissecting the Net Value of Agent Memory
2610.34012 | Reversible Pseudonymisation of Documents Sent to External LLMs: an Open Bilingual Benchmark and an Engine
2610.33962 | Beyond Belief: Evaluating and Mitigating LLM Susceptibility to Misinformation
2610.33950 | What Makes a Question Curious? Measuring Model Curiosity in Human-LLM Interactions
2610.33899 | When Personas Become Harmful: Guiding LLMs with Global Citizenship Values Alignment
2610.33776 | TriageRAG: Failure-Aware Self-Training for Adapting Retrieval-Augmented Language Models to Specialized Domains
2610.33766 | StateWise: Teaching Language Models to Track and Obey Evolving Constraints in Multi-Turn Dialogue
2610.33741 | Beyond Prompts: A Systematic Study of LLM-Based Machine Translation Evaluators
2610.33697 | Gender Associations in LLM-Mediated ADHD Self-Diagnosis
2610.33568 | Trajectory2Gym: Decision-Grounded Compositional Interaction Synthesis for Tool-Use Agents
2610.33542 | SEDATE: Do Large Language Models Share an Aggression Circuit Across Languages?
2610.33517 | One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models
2610.33493 | Small Edits, Shifting Decisions: Benchmarking LLM Accuracy and Reliability on French Input Variants
2610.33488 | Incremental Predictive Value of LLM Tutoring Interactions for Student Performance
2610.33442 | Adaptive Transfer of Representational Signatures for LLM Reliability Detection
2610.33441 | Quantifying Meaning with SCAPE-T: Semantic Complexity from Encoder-Only Transformer Attention
2610.33433 | Examining form-based linguistic productivity in people and large language models
2610.33371 | How Does Post-Training Shape LLM Value Preferences?
2610.33366 | Distill, Debate, Discover: Grounding Multi-Agent Research Ideation in Graph-Distilled Insights
2610.33279 | Multi-Agent Retrieval-Augmented Causality Assessment (MARCA) of Individual Case Safety Reports in Pharmacovigilance
2610.33274 | FlexA-Mem: Budget-Adaptive Agentic Memory for LLM Agents
2610.33237 | Each Insufficient in Its Own Way: Calibrating Language Models Across Varying Evidence States
2610.33201 | Position, Role or Label? A Controlled Study of Instruction Conflicts in LLM Agents
2610.33038 | EviGround-CT: Sentence-to-Volume Grounding for Verifying LLM-Generated Chest CT Reports
2610.33036 | A Benchmark for Controllable Speaking-Style Captioning in Audio-Language Models
2610.33027 | Conceptizer: Next-Token Prediction Is Not All You Need
2610.33020 | Mine or Yours? Mind-Bridged Language Models Take Each Other's Memories as Their Own
2610.33017 | AdaptTok-Indic: Script-Aware Adaptive Tokenization for Indic Languages
2610.33016 | Merge-Based Vocabulary Extension Stalls at the Pre-Tokenizer: An English-Preserving Repair for Nepali, Tested in Continued Pretraining
2610.33015 | SLICE-Mem: Salience-Gated Lightweight Information Curation for Efficient LLM Agent Memory
2610.33014 | The Social World Model Evaluation Gap
2610.33012 | Recursive Semantic Divergence for LLM Agent Consistency
2610.33008 | TraceQuery: learning what to recompute from full-denoising trajectory in diffusion language models
2610.33007 | Knowledge-Guided LLM for Intent-Driven Service Orchestration in Integrated Terrestrial and Non-Terrestrial 6G Networks
2610.35715 | Quantitative Generalization Bounds for Multi-Layer Transformers: A Few Long Strings can Beat Many Short Ones
2610.35697 | MiRL: Error-Targeted Reinforcement Learning for Correcting Terminal Agent Misbehaviors
2610.35586 | Linear Probes Transfer from Base to Distilled Language Models despite Rotation
2610.35518 | S3AC: Stabilized, Selective, and Scalable Actor-Critic for LLM Reasoning
2610.35434 | Skill$^{\infty}$: Recursive Self-Improvement for Agent Skill Optimization
2610.35323 | CRIM: Composable and Reusable Item Memory for Efficient Personalized Retrieval
2610.35244 | Beyond Vision-Language Models: Visual-Semantic Affect Graphs for Emotion Recognition in Artworks
2610.35059 | Reinforcement Learning Done Right for Explicit Confidence Targets
2610.34993 | Reason or Recite: Complementary Specialists with an LLM Judge for Traffic Anomaly Reasoning
2610.34871 | DocTalk: Enhancing Medical Knowledge Retrieval via Fine-tuned Large Language Models with Chain-of-Thought Reasoning for Robust Clinical Decision Support
2610.34862 | Priority-Preserving Advantage Aggregation for Multi-Reward Policy Optimization
2610.34673 | Agent Memory as Recommendation: Recommender-System Design for Long-Term Memory of LLM Agents
2610.34639 | Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models
2610.34492 | Wave Is All You Need: A Quantum Language Model Based on Fully Connected Quantum Boltzmann Machine
2610.34491 | What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents
2610.34391 | A Domain-Aware Pipeline for Structured Extraction and Retrieval-Augmented Question Answering over arXiv Superconductivity Literature
2610.34384 | AndroidFlux: Evaluating and Reward Modeling Failure Recovery Capabilities in Mobile Use Multimodal Agents
2610.34297 | Automated, auditable dating of the Babylonian Astronomical Diaries with language models and astronomical tools
2610.34210 | MIS-VQA: An Annotation-Driven Surgical Vision-Language Dataset for Complex Surgical Understanding
2610.34167 | Task Success Is Not Enough: Side-effect-Aware Evaluation of Tool-Using Language Model Agents
2610.34149 | Humans in Space: Can MLLMs Construct Human-Centric Spatial Understanding via Active Exocentric Exploration?
2610.34107 | Can LLMs Trust Appropriately? Evaluating Calibrated Reliance on Imperfect Partners
2610.33958 | How Do Small Coding Agents Use Code Graphs and Embeddings?
2610.33956 | Continual Learning Exam: Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents
2610.33949 | Why Does Structured Output Fail? An Empirical Study of Prompt-Enforced Pydantic Schemas Across Nine LLMs
2610.33904 | Counterfactual Test-Time Augmentation for Shortcut Removal in Language Models
2610.33882 | Intervention-Certified Amplification: A Validity Gate for $σ$-Weighted Post-Training
2610.33841 | Grounding on Request: Learning Modality Control in Vision-Language Models
2610.33798 | Whispers from the Neighbors: Rethinking Caption Consensus as Inference-Time Evidence for Vision-Language Retrieval
2610.33775 | The Hitchhiker's Guide to System 1 Models: Fast Decision-Making Beyond LLMS
2610.33691 | PathKGen: Pathology Knowledge Assisted MLLM for Explainable Histopathology
2610.33651 | Jointly Modeling Preferences and Imperfect Decision-Making in Large Language Models
2610.33528 | SkillShift-Bench: Benchmarking Skill Learning under Environment Evolution for Web Agents
2610.33503 | Novel or Not? PatEx-Gym: Agentic Prior-Art Search for Novelty Assessment in Patent Examination
2610.33203 | Of Chains and Gains: What Reinforcement Learning changes on Reasoning-based Image Quality Assessment
2610.33180 | Propensities Please: Exposing Alignment-Faking LLMs using Synthetic Document Finetuning
2610.33134 | LLMs Can Tackle High Energy Theoretical Physics, yet Gaps Remain: Part I, Quantum Field Theory
2610.33129 | Speculative Forking: Turning Idle Wait into Parallel Exploration for Repository Environment Setup
2610.33103 | Prospect Theory in Large Language Models: A Meta-Analysis of Loss Aversion, Diminishing Sensitivity, and Probability Weighting
2610.33029 | Lessons from Luck: Do LLM-Written Lessons Carry Chance into an Agent's Next Decision?
2610.33025 | Can Language Models Learn While They Think? Testing Gradient Adaptation Across Architectures
2610.33021 | Veracity labels flip the emotional tone of language models but leave racial disparities intact
2610.33013 | UMAS: System-Level Uncertainty Quantification for Multi-Agent LLM Systems
2610.33011 | When Agents Collude: Weak-to-Strong On-Policy Distillation for Mitigating Strategic Deception in Multi-Agent Systems
2610.32993 | TIAgent: From Natural Language to Grounded Agentic Workflows for Computational Pathology
2610.32986 | LLM-as-a-Judge Version Shift: The Instrument Changed, Not the Standard
2610.21073 | Skip the Compressor: Coding Agents Fix More Issues When They Pick Whole Files
2610.35529 | WorldPager: Zero-Stall Tiered Memory for Long-Horizon World Models on a Single Consumer GPU
2610.35509 | Governing Enterprise AI Traffic at Scale: Design and Operation of a Policy-Driven, Multi-Vendor LLM Gateway on Envoy
2610.35230 | Context Is Not Free: Carbon-Aware LLM Routing for Multi-Turn LLM Web Services across Geo-Distributed Data Centers
2610.34907 | When and Why to Use TMA: A Workload-Grounded Characterization of Tensor Memory Acceleration on NVIDIA Hopper GPUs
2610.34594 | NovaFabric: A Black-Box Recorder for AI Agents with Sealed, Replayable, Diffable and Auditable Runs
2610.34436 | Prefix Keys and Values Matter Late: RIPE Caching for Self-Speculative Decoding in Looped Language Models
2610.33647 | Speeding up Log-Sum-Exp: Kernel Fusion at the Memory Wall, Integer Arithmetic at the Compute Wall
2610.33501 | DualPace: Decoupled Scheduling and Cooperative GPU--CPU Decoding for LLM Serving
2610.33475 | LLMs in Cloud: A Discussion on Architecture, Orchestration, and Inference
2610.33275 | LooseLeaf: Enabling Serverless GPUs for Computational Notebooks
2610.35767 | Free to Look, Free to Reason: Simple LLM Harnesses Outdiagnose Hand-Crafted Root Cause Analysis Agents
2610.34440 | Speculative Decoding for Mixture-of-Experts Models: Expert Bytes, Kernel Bandwidth and the Best Draft Length
2610.34427 | ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers
2610.34422 | From GPU to TPU with Coding Agents: What Works, What Fails, and What It Costs?
2610.33719 | ZipFusion: Fusing Lossless KV Decompression with Attention for Efficient LLM Decoding
2610.33404 | COPE: Composable Performance Emulation for Mixture-of-Experts Offloading Policies
2610.33318 | A Deterministic Security Runtime for LLM Agents on MPI and Batch-Scheduled HPC Systems: Consensus-Governed, Hardware-Rooted Supervision of Every Rank
2610.35847 | Patient-specific rubric-based evaluation of large language models across longitudinal cancer care
2610.35773 | A Unified Arena for LLM Agents across Diverse Eurogame
2610.35690 | EvoRouter: Cost-Efficient Multi-Agent Routing via Insight-Guided On-Policy Distillation
2610.35607 | VaLoP: Value Gradient Lookahead and Pullback for Reward-Guided Diffusion
2610.35595 | Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean
2610.35593 | SAP-ViT: A Self-Attributing Patch Vision Transformer for Medical Image Classification
2610.35579 | Infinity Machine: a self-improving AI agent for research
2610.35530 | CANS: Capability-Preserving Neuron Steering for Large Language Models
2610.35453 | Beyond Federated Learning: Decentralized Agentic Systems for Self-Evolving Clinical Intelligence
2610.35439 | Omni-InteractScope: Benchmarking Proactive and Agentic Interaction in Continuous Omnimodal Streams
2610.35425 | From Denoising Dynamics to Endpoint Uncertainty in Diffusion Language Models
2610.35398 | Belief-Conditioned Multi-Agent Actor Critic for Decentralized LLM Collaboration
2610.35298 | LLM-Enhanced Heterogeneous Graph Learning with Business Semantics for Financial Fraud Detection
2610.35293 | AgenticCity-Bench: Longitudinal Multimodal Observations of Urban Dynamics with Agentic Reasoning
2610.35288 | Proof-of-Agentness: Towards Verifying Agents on the Web
2610.35267 | Before Blaming the LLM, Diagnose the Workflow: A Role-Level Difficulty Profile for Translating Natural Language into Ontology-Grounded Statements
2610.35218 | MuSID-KD: Multigranularity Knowledge Distillation for Generative Recommendation with Semantic IDs
2610.35208 | Same Story, Different Lens: A Multi-Agent System for Cross-Outlet News Framing Analysis
2610.35160 | AutoEnergyDesign: An LLM-Driven Agent for Automatic Energy System Design Optimization
2610.35150 | LongSearchEval: Evaluating Long-Horizon Web Search Capabilities of Large Language Models via a Trajectory-Aware Agent Framework with Failure-Node Localization
2610.35138 | Co-Design Bench: Multimodal Collaborative Coding Evaluation for Agentic Models
2610.35069 | Beyond Single-Attribute Auditing: A Configurable Multi-Attribute Benchmark for Intersectional Fairness in LLMs
2610.35031 | PatentAgentBench: Benchmarking LLM Agents with Professional Patent Task Suites
2610.35013 | Multiscale Policy Optimization for Long-Horizon LLM Agents
2610.34994 | Why Are LLMs Confidently Wrong? Correcting Overconfident Errors via Causal Head Intervention
2610.34961 | C-SafeGen: Certified Safe LLM Generation with Claim-Based Streaming Guardrails
2610.34878 | ClinVerse: A Realistic Multi-Agent Diagnostic Environment for Training and Evaluating Medical Agents
2610.34866 | UniGFM-RAG: Unify Graph Foundation Models and Large Language Models for End-to-End Retrieval and Reasoning
2610.34837 | Beyond Behaviour: A Stimulus-Response Safety Evaluation of Vision-Language-Action Models
2610.34836 | Collective Emergent Alignment: Measuring and Amplifying Interaction-Induced Reasoning Alignment in Multi-Agent LLMs
2610.34826 | TrustJev: Separating Policy Authority from Untrusted Evidence in LLM-Based Decisions
2610.34799 | Centralized Critics for N-Agent Ad Hoc Teamwork
2610.34777 | Scope-Gap Injection: Exploiting Evaluator Channel Blind Spots in the OpenClaw Agent Security Competition
2610.34767 | The Right Fact, the Wrong Decision: SciValidityBench for Scientific Agent Memory
2610.34722 | CEPO: A General Framework for Improving Prompt Optimization in Multi-Agent Systems
2610.34721 | Prefetch-Steered Routing: Deterministic Cache-Aware Expert Selection for Offloaded Mixture-of-Experts Decoding
2610.34714 | SearchHorizonBench: A Benchmark for Search Value in AI Agents
2610.34701 | Movable-Element Multi-Functional RIS-Assisted Hybrid RSMA-NOMA: A Constrained Hybrid Reinforcement Learning Approach
2610.34683 | Topic-Level Fairness in Retrieval-Augmented Generation
2610.34677 | Curriculum-Guided Acquisition of Hierarchical Task Knowledge from LLM-Generated Experience
2610.34644 | SlowLab: Benchmarking Autonomous AI Agents on a Year of Experiments They Cannot Undo
2610.34640 | InferPriv: Evaluating Inferential Privacy Leakage in LLM Assistants
2610.34582 | HobbyLM: A Sparse Mixture-of-Experts Model Family on a Hobby Budget
2610.34577 | Rethinking Verification in Agent Harnesses
2610.34569 | Agentic AI Orchestration Framework for Spatial Intelligence: Supply Chain Deployment
2610.34553 | How Much Information Can We Fit inside a Transformer?
2610.34500 | CaliMem: Search-Efficient Data Agent via Calibrated Memory
2610.34425 | CTXAgent - Self-Controlled Context Management of LLM Agents
2610.34298 | Matched Capabilities, Different Behaviors: A Controlled Study of MCP and CLI Interfaces for Language Agents
2610.34260 | MultiEvoSkill: Structure-Aware Multi-Agent Skill Evolution for Generalizable Skill Artifacts
2610.34251 | Variational Cognitive Memory Abstraction for Long-Horizon Vision-Language-Action Models
2610.34203 | MatOS: An Agent Operating System for Materials Research
2610.34185 | R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents
2610.33929 | WebViSE: Scaling Visual Design Intelligence from the Open Web for LLM Website Generation
2610.33907 | OS-Wizard: Scaling Computer-Using Agents to Specialized Software via Knowledge-Guided Exploration
2610.33861 | ReGE: Stronger Agents through Experience Synthesis
2610.33845 | Build, Don't Play: Self-Improving LLM Research Agents Develop a Hearthstone Battlegrounds AI That Rivals Top Players
2610.33801 | Are We Done with UMLS Injection into Language Models for Medical Question Answering?
2610.33788 | Unlocking the Specialization Capability of PPG Foundation Models for Wearable Signals through Structured Pruning and Adaptive Fine-Tuning
2610.33767 | Local Entropy Fluctuations for Black-Box LLM-Generated Text Detection
2610.33764 | All the Facts, Still the Wrong Answer: Integration Gaps in Vision-Language Models
2610.33726 | Human-Feedback-Guided Multi-Agent Inverse Reinforcement Learning for Interactive Driving Behavior Modeling
2610.33702 | Seeing the Options: Typed Decisions over Visual Candidates with Reusable Option Memory
2610.33690 | PACE: Research Proving Agent for Adaptive Conjecture Exploration
2610.33684 | More: Mode-Optimized Reasoning with Self-Adaptive Effort for Self-Evolving Agents
2610.33667 | SWE-Ladder: Learning to Localize, Reproduce, and Patch via Progressive Privileged Self-Distillation
2610.33658 | Power-of-Two Leaky Integrate-and-Fire Neurons for Event-Driven Vision-Language-Action Inference
2610.33650 | TAD: Distilling Vision-Language-Action Policies from Teacher Trajectories Alone
2610.33625 | RAQ-MLA: Role-Aware Quantization for Multi-Head Latent Attention Caches
2610.33617 | When Generated Information Returns: Error Persistence in LLM-Mediated Information Ecosystems
2610.33605 | Data Governance for Generative and Agentic AI : Technology, Law, Economics, and Security
2610.33592 | Auditing evaluation artifacts and data leakage in large language model systems for rare disease diagnosis
2610.33544 | Learning When to Collaborate: Selective Multi-Agent Medical Reasoning via Uncertainty-Aware Routing
2610.33539 | CoEvolve: Counterfactual-Guided Co-Evolution of Memory and Collaboration in Multi-Agent Systems
2610.33536 | FraudSociety: A Generative Agent-Based Society for the Financial-Fraud Economy
2610.33465 | LegoSR: A Unified Framework for Self-improving Agent-Guided Scientific Discovery
2610.33451 | A Comprehensive Framework for All Stages of Large-Model Training: From Data and Tokenization, through Pretraining, to Post-Training Alignment
2610.33432 | ConMem: Counterfactual Multi-Scenario Probing for Resolving LLM Memory Misalignment
2610.33405 | Data Optimization for LLMs: A Survey
2610.33391 | How To Build A Modern Diffusion Language Model
2610.33375 | AgentOrch: How Close Can Global Orchestration Come to Step-by-Step Interaction?
2610.33282 | Estimation of Propagated Risk in LLM-based Multi-Agent Systems
2610.33277 | GEMS-RAG: Graph-grounded Engineering Multimodal Standards Retrieval-Augmented Generation
2610.33267 | Scoped Semantic Invariance as a Foundation for LLM Reliability
2610.33245 | AdaPRA: Process Reward Agents with Adaptive Rubrics for Data Science
2610.33233 | Distilling Expert Judgment at Scale
2610.33205 | Scaling Qualitative Analysis with Large Language Models: Development and Validation of the Smart Coder Framework for Human-LLM Collaborative Coding
2610.33178 | AOS-Bench: Can LLM Agents Manage Dynamic Workloads?
2610.35832 | Profiling a Frontier Agent with EBench: From Direct Control to Harness with Policy
2610.35829 | Reva: Real-Time Vulnerability Detection through Contextual Probing of Large Language Models
2610.35817 | Pretraining Knows What, Simulation Teaches How: Compositional Generalization in a Sim-Trained Robot Agent
2610.35757 | EEGaze: Multimodal Attention Prediction in Visual Search via EEG-Based Saliency Refinement
2610.35733 | Multi-Objective Reinforcement Learning Using Routed Ensembles and Trajectory Attribution
2610.35656 | Provably Efficient Q-learning for Robust Reinforcement Learning
2610.35636 | Adapt for Planning, Not just Prediction: Optimistic Test-Time World Model Adaptation
2610.35596 | KAPPA: Checking the Proofs in Statistics Papers with Lean 4 and Language Model Agents
2610.35541 | The Agent in the Middle: How AI-Mediated Access Reshapes Web Vulnerability Exploitation
2610.35523 | Ranking Function Generation with LLMs for Termination
2610.35522 | Generative Structure from Motion with Native 3D Diffusion
2610.35496 | The Hidden Costs of Forgetting: A Study of Trajectory Deletion in Software Engineering Agents
2610.35391 | Autonomous Structural Discovery Of Bioprocess Dynamics And Kinetics Via LLM-Driven Agents
2610.35375 | ACSAN: All-Convolutional Self-Attention Network Integrating Convolutional Operations with Vision Transformer
2610.35368 | Shared-Factor-Conditioned Diffusion for Low-Rank Tensor Recovery
2610.35349 | MarkovSim: an LLM Agent Harness with Bounded Context for Long-Horizon Computational Simulation
2610.35333 | RepoTrace: Improving Requirement Tracing in Multi-Round Agent Interactions
2610.35282 | Satellite Intelligence: Distributed Training, Collaborative Inference,and LLM Adaptation in LEO Constellation
2610.35229 | Joint Latent Reasoning and Observation for Agentic Video Understanding
2610.35215 | SkillLifeBench: Benchmarking Security Across the Lifecycle of Agent Skills
2610.35188 | V$^3$AST-Bench: Verifiable, Valid, and Versatile Safety Evaluation for Coding Agents
2610.34965 | The Target Agent Is Its Own Best Critic but a Poor Proposer: Self-Improved Red Teaming
2610.34959 | GUIFlow: Temporal Redundancy-Aware Incremental Inference for GUI Agents
2610.34945 | Relational Composition as Parallel Transport: What Per-Entity Frames Force in Attention
2610.34938 | How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation
2610.34890 | AIPC: Evidence-Guided Agent Workflows for PyTorch Project Deployment
2610.34833 | Streaming Recurrent Memory
2610.34824 | SPARTA: A Sparse Ternary LLM Accelerator with Adaptive Attention and Unified Datapath for Long-Context Edge Inference
2610.34817 | Silent and Costly: Characterizing and Detecting Prompt-Caching Mis-Integration in LLM Agents
2610.34782 | ToDoPro: Faster and Better Reference-Based Generation: Early Token Reduction via Downsampled Self-Probing
2610.34763 | The Physical Cost of Context: Quality-Constrained Resource Accounting for Coding Agents
2610.34748 | Babysitting AI Agents: A User-Centered Taxonomy and Study of Agentic Delegation Failures
2610.34745 | SceneAgent: An Agentic Pipeline from 3D and 4D Captures to Simulation Environments
2610.34717 | VLA-HWBench: Where the Time Goes When VLA Models Run on Edge Hardware
2610.34688 | From Speech Tokens to Stolen Voices: Attacker-Chosen-Text Speaker Impersonation via Representation Inversion
2610.34663 | Video World Models Need Predictable Latents
2610.34654 | Thinking-in-Bets at Test Time Reduces Sycophantic Revisions in LLM Agents
2610.34649 | RobotAgentBench: Towards Open-world Robot Autonomy
2610.34638 | Intrinsic Goals for Autonomous Agents: Hierarchical Exploration Captures Future Volitional Action in Drosophila
2610.34634 | AgentProofBench: Benchmarking Reusable Verifiers for Web Agents
2610.34633 | CodeMeepo: A Multi-Agent Workflow for Repository-Level Code Migration and Optimization
2610.34609 | Audio-R1: Audio Reasoning through Reinforcement Learning on Self-Supervised Tasks
2610.34563 | Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks
2610.34561 | GRASP: Group-Adaptive Hybrid RL-SFT Post-Training for Medical VQA without Reasoning Annotations
2610.34542 | LLM WikiLeaks: Uncovering URL-Based Capability Extension and Security Circumvention in Agentic Message Boards
2610.34535 | SentryBench: A Cost-Sensitive Benchmark for Adversarial Robustness of Tool-Using LLM Agents in Public-Safety Deployments
2610.34529 | Acute Stroke Classification Using Asymmetric Data Standardization and Orthogonal-Focal Loss Optimized CNN-ViT Cross-Attention Fusion: A Multicenter External Validation Study
2610.34520 | Conviction Without Evidence: Verdict Stability Is Independent of Visual Grounding in Medical Vision--Language Models
2610.34519 | TRIAGE: Efficient Vision-Language-Action Inference Needs Both Reuse and Pruning
2610.34450 | EvolveMAS: A Unified Self-Evolution Framework for Decentralized Multi-Agent Systems
2610.34418 | MulFCoder: Framework-conditioned Multi-agent for MLLM-based Multi-framework Front-end Code Generation
2610.34415 | Spatial Audio Generation and Editing with Executable Plans and Self-Distilling Transfusion
2610.34413 | In-Context Adapter Generation for Compositional Generalization in Large Audio Language Models
2610.34409 | Dynamic Multi-Step Decoding for Time-Series Foundation Models
2610.34386 | ParetoRSI-Gym: Can AI Agents Improve Language Models Across Multiple Domains?
2610.34385 | Outcome-Aware Agents: When Does Causal Structure Help a Forward Model Foresee the Consequences of Actions?
2610.34365 | SEEK: Skill Extraction with Evolving Knowledge against Frontier Science Agents
2610.34329 | SHIFT-JEV: Certified Abstention and Gain-Gated Continual Adaptation for LLM-Based Decision Models under Distribution Shift
2610.34317 | Developer Task Delegation to LLMs and the Trust Factor: A Mixed Methods Study
2610.34290 | Repairing Broken Access Control in Web Applications with LLMs: An Empirical Benchmark Study
2610.34272 | DoubleFree:Exploiting Exploration History for Rollout-Free Multi-Task LLMs Training
2610.34253 | NameTrap: Steering AI Coding Agents Toward Security Vulnerabilities via Variable Names
2610.34208 | CORMA: Constraint-Routed Decision Mamba for Generalizable Multi-Constraint Offline Safe Reinforcement Learning
2610.34199 | SRA: Selective Residual Adaptation for LLM Reasoning Enhancement
2610.34043 | Holding a Steady Course: Knowledge Evolution from Expertise and Lessons for Continual Agent Learning
2610.34018 | BriLLM-MetaPred: A Representation-Prediction Unity Language Model with Adaptive Self-Measurement
2610.34005 | Steering the Teacher: Improving On-Policy Self-Distillation for Thinking Models
2610.33964 | QECGBERT: A Scalable ECG Foundation Model Based on Self-Supervised Language Learning via VQ-VAE Waveform Tokenization
2610.33876 | FlashScript: Compiling Recurring Agent Workflows into Reusable Neuro-Symbolic Programs
2610.33832 | EEGBiFormer: Real-Time EEG Attention Classification via Hybrid CNN-Transformer with EEG-Informed Auditory Protocol Validation
2610.33824 | Adapting DNNs to Embrace Voltage Scaling Induced Errors via Accumulation-Aware Quantization
2610.33816 | Memory or a Clock? Auditing a Memory Advantage in XLand-MiniGrid with Seeds, Maps and Evaluation Noise Apart
2610.33802 | ProMo3D: Probing Motion Cues in Frozen 3D Foundation Models
2610.33746 | ProtAgent: Post-Training Compact Protein Tool Agents with Interaction-Level Credit Assignment
2610.33740 | A Distribution-Matching Perspective on LLM Training Algorithms
2610.33728 | Strategic Calibration in LLM Multi-Agent Systems: Audited Pivot Scoring for Truthful Elicitation
2610.33671 | Extraction meets Distillation - cryptanalytic techniques to recover parameters from a Deep Neural Network
2610.33636 | Build or Adopt? Custom-Built vs. General-Purpose LLM Agent Harnesses for Automotive GUI Testing
2610.33633 | ProbeID: Verifying MCP Tool Identity for LLM Agents under Registry Drift
2610.33565 | WorldFailBench: Do World Models Understand Policy Failures?
2610.33509 | Can Agentic Code Review Catch Vulnerabilities Before They Are Merged?
2610.33352 | From Hype to ROI: An Economic Model for LLM Adoption in Information Systems and Security Operations
2610.33312 | Responsibility Boundaries for Agentic Systems: A Comparative Evaluation of Probabilistic Agentic Programming
2610.33311 | When Does Pre-Trained Capacity Help Causal Learning? From Scalar Prediction to Counterfactual Post-Training
2610.33265 | Image Clustering with Vision-Language Model Embeddings
2610.33253 | Operationalizing Governed Agentic Workflows in Regulated Finance: A Customer Zero Case Study using Zafin AIOS
2610.33197 | Cross-Platform Application Migration to HarmonyOS: An Agentic Pipeline with Artifact-Derived Verification
2610.33099 | EGGPlacer: Energy-Guided Generative Chip Placement with Diffusion Models
2610.33088 | AnalogPortBench: Benchmarking LLMs on Analog Circuit Porting
2610.33078 | Evaluating Visual Language Models on Visual Grounding for Visually Impaired People
2610.33074 | AGQ: Action-Guided Ultra-Low-Bit Quantization for Vision-Language-Action Models
2610.33065 | ProtoEEG: Structured Prototype Alignment for EEG Visual Decoding
2610.33062 | Oddin: Latent Visual Reasoning in Unified Multimodal Models via Self-Distillation from Image Generation
2610.33059 | MOSAIC: Towards a Universal Latent Space for Computational Pathology Foundation Models
2610.33058 | KDHNet: A Knowledge-Driven Hybrid Network for Limited-Calibration SSVEP Decoding
2610.33056 | Aerial-R1: Reinforcing Aerial Reasoning and Segmentation in MLLMs
2610.33055 | GMoE-FTI: A Universal Facial Template Inversion Method Adopting Genuine Mixture-of-Experts Mechanism
2610.33009 | RADAgent: Automating RADseq Pipelines with Private Open-Source LLMs
2610.32988 | LLM-Augmented Agent-Based Simulation of Cyber Social Agents
2610.32951 | Where Rounding Happens Matters: Rounding-Location Alignment Stabilizes LLM Reinforcement Learning
2609.23056 | Bridging Static and Agentic RAG for Taiwanese Historical Question Answering
2610.35864 | VibeVideoBench: Evaluating Multimodal Agents on Code-Driven Video Generation
2610.35823 | Back to Basics: A Skill-Centric Approach to Generalist Web Agents
2610.35756 | VidEdit3D: Flexible 3D Gaussian Editing with Video Diffusion
2610.35724 | MatAnyone-E: Sparse Memory Propagation for Efficient High-Resolution Video Matting
2610.35491 | S$^2$-RL: Sample-Set Dual Reinforcement Learning for Generative Semantic Segmentation Dataset Distillation
2610.35489 | TP-JSCC: Efficient Token Pruning and Joint Source-Channel Coding for LVLMs-based 3D-VQA in Cloud-Edge Collaboration
2610.35450 | OBB-PBD: Extending Parallel Box Decoding to Oriented Bounding Boxes for Referring Expression Grounding in Aerial Imagery
2610.35414 | Unveil the Mask: Jointly-Optimized Diffusion Masked Pretraining for Appearance-Agnostic Operator Verification
2610.35312 | OVM-Occ: Open-Vocabulary Monocular Occupancy Prediction via Geometry-Aware Vision-Language Distillation
2610.35219 | Multi-Agent Relay Thinking
2610.35132 | Domain-Adapted Latent Diffusion Models for CT-to-PET Image Translation
2610.35066 | MemVLN: Streaming Episodic Memory for Vision-Language Navigation
2610.35053 | LOCUS: Locate Once, Check Until Settled. Draft-and-Verify Visual Grounding with a Box Head and Coordinate-Token Verification
2610.35044 | DriveUniTok: A Unified Multimodal Tokenizer for Driving World-Action Models
2610.35005 | Shifted Window Temporal Transformer for YOLO-Guided Phase Recognition in Laparoscopic Cholecystectomy Surgery
2610.35001 | More Memory, Better Videos? A Controlled Study of Visual Memory in Long-Video Generation
2610.34884 | MedAdaptAgent: An Automatic Harness for Adapting Medical Imaging Models to New Sites
2610.34879 | LayoutMamba: Efficient Document Layout Analysis with Hybrid Mamba-Transformer Networks
2610.34795 | Towards Spatio-Temporal Intelligence Systems in Urban Space: A Twin-Agent Perspective
2610.34689 | RSKD: Grounding Semantic Consistency in Driving VLMs via Distillation
2610.34685 | Good Rankings, Poor Choices? Rethinking Language-Only Vision-Language Model Selection
2610.34662 | StreamVibe: Proactive Video Agents for Evolving User Intent
2610.34610 | Do Words Matter? What Text Contributes to Few and Full-Shot Vision-Language Anomaly Detection
2610.34599 | An Agentic AI Workflow for Liver Lesion Segmentation and Structured Radiology Reporting
2610.34564 | FlockWorld: Toward Population-Scale Multi-Agent Video World Models through Artificial Life Simulation
2610.34545 | VTC-AUDIT: An Interventional Reliability Audit for Visual-Token Compression under Paired Image Shifts
2610.34303 | EditDistill: Is It Possible to Guide Video Editing with Image Editing?
2610.34233 | BoundedGS: Memory-Efficient High-Resolution Training for 3D Gaussian Splatting
2610.34218 | From Presence Labels to Bounding Boxes: Can Multimodal Large Language Models Scale Surgical Instrument Localization?
2610.34191 | Timing Matters Twice: When to Query and When to Skip in Flow-Matching On-Policy Distillation
2610.34163 | Reinforcement Learning for Adaptive Crowd Flow Control Using Dynamic Barriers
2610.34130 | StickFigure: Enabling Pose-Only IoT Cameras for Privacy-Preserving Edge Vision
2610.34092 | Learning the Autoregressive: Direct Score-Difference Estimation with Amortized Future Credit for Video Distillation
2610.34028 | Explaining Navigation Decisions: Stage-Aware Visual Attribution for Vision-Language Navigation
2610.33988 | Hybrid Mamba-Transformer Network for Single-Shot 3D Reconstruction from Fringe Patterns
2610.33965 | Accuracy Is Not Enough: An Efficiency- and Statistics-Aware Benchmark of ResNet50 and Vision Transformer for Explainable Multi-Class Gastrointestinal Diseases Classification
2610.33894 | WMEval: Evaluating Interactive World Models Grounded on Physical Simulations
2610.33857 | TrackTok: Object-Centric Video Tokenization with Semantically Persistent Tokens
2610.33755 | Computer Vision Navigation for an Autonomous Vehicle Model Using Reinforcement Learning
2610.33688 | Rescuing Your Pruning: Rethinking Visual Token Pruning and Post-Training Recovery in MLLMs
2610.33589 | Mix Forcing: Causal Pre-Training via Mixture Attention for Interactive World Models
2610.33566 | Distilling Dense Trajectory Teachers For Large-Motion Video World Models
2610.33564 | What Remains OOD? OODConceptBench for Open-World Concept Recognition in Vision-Language Models
2610.33554 | End-to-end prostate lesion segmentation and detection from undersampled diffusion-weighted MRI
2610.33551 | Cross-Scale Sparse Attention for Referring Segmentation in Remote Sensing
2610.33540 | Patch-Derived or Register Tokens? Comparing Variable-Length Image Tokenizers
2610.33520 | Promise and Limits of Cross-Architecture Knowledge Distillation for Lightweight Medical Vision Transformers (LiteMed-ViT)
2610.33416 | How Robust Are CNNs and Vision Transformers for Alzheimer's MRI Classification Across Datasets?
2610.33398 | Rethinking Microscopy Generation: Co-Designed Diffusion for Biologically Interpretable Single-Cell Synthesis
2610.33396 | Fast Instinct, Slow Reason: A Dual-Speed Agentic Framework for Self-Configuring Multi-Object Tracking in Satellite Video
2610.33356 | Tight Learned Event-Inertial Odometry (TLEIO): a Transformer-Based Architecture for End-to-End Motion from Event Streams
2610.33353 | Detecting Temporal Concepts in Video Transformers via a No-False-Positives Test
2610.33340 | Compression of Vision Foundation Models for Retinal OCT via Growing-Neural-Gas Codebooks and Graph-Guided Masked Image Modeling
2610.33223 | The Locality Trade-off in Masked Patch Self-Distillation
2610.33194 | Support-guided OOD Removal with Diffusion
2610.33169 | World-in-Context: Interactive Video World Modeling with In-Context Conditioning
2610.33158 | Gaussian Episodic Memory for Long-Term Spatiotemporal Reasoning
2610.33054 | Saga: an in silico ontology for a multimodal patient world model
2610.33044 | EKT-Router: Expert-Evidence Alignment for Embodied Vision-Language Models
2610.33039 | Nemotron 3.5 Bolt 74B-A9B 24GB: A Hybrid Vision-Language Model for Local AI
2610.33019 | Intuition with Evidence: Adaptive Dual Memory for Multimodal Agents
2610.35842 | MedVTok: A General-Purpose Medical Visual Tokenizer
2610.35706 | Triage: Skip, Skim, or Refine Attention Tiles in Video Diffusion Transformers
2610.35448 | Model-Aware Generation of Safety-Critical Scenes for Robust End-to-End Driving via Distilled Planner Surrogates
2610.34904 | Accuracy and efficiency of compact foundation models for surface-water mapping during floods
2610.34108 | RoboDuo: Attempt, Check and Atomic Recovery through Code for Vision-Language-Action Models
2610.33966 | InteractiveWorld: A Verifiable Human-Centric Environment for Building Better Interactive MLLM Assistants
2610.33685 | EXE: Egocentric Cross-Embodiment Pretraining via Factorized Latent Actions for VLA Models
2610.33487 | ReSight: Task-Driven Self-Improving Memory for Embodied Agents
2610.33377 | AdShot: Benchmarking Multimodal Large Language Models for Video Advertisement Clipping
2610.33215 | Vision Token Pruning via Query-Vision Interaction Decomposition
2610.33149 | WebUniverse: Scaling Verified Training Data for Agentic Web Development
2610.35686 | FISRF: Flexible Instructional Scaffolding Reflection Framework for Robotics Task Planning with Large Language Model
2610.35626 | Robot-Aligned 3D Gaussian Splatting for Precise Reaching with Wrist-Camera VLA Policies
2610.35615 | Context-Aware Generation and Modulation of Expressive Motion Behavior using Multimodal Foundation Models
2610.35494 | Enhancing Deep Reinforcement Learning for Robotic Motion Planning via Task Decomposition
2610.35385 | EmbodiedLab: Benchmarking Embodied Agents That Act to Know
2610.35051 | VISTA: Active Exploration for Self-Improvement in Embodied Agents
2610.35010 | JevVLA: Jev-Inspired Energy-Based Adaptation for Vision-Language-Action Policies
2610.34650 | Dream to Assist: Intent-Conditioned World Models for Shared Vehicle Control
2610.34593 | What Does World Modeling Actually Improve in Robot Action Learning?
2610.34466 | IntNet: A Communication-Driven Multi-Agent Reinforcement Learning Framework for Cooperative Autonomous Driving
2610.34370 | ThinkLocoManip: A Whole-Body Control Agentic Harness for Legged Loco-Manipulation
2610.34356 | RynnVLA-Latent: Scaling Robotic Manipulation Foundation Models with 3D-Grounded Latent Actions
2610.34186 | HuGe: Scaling Humanoid Generalist Vision-Language-Action Models with Egocentric Experience
2610.34059 | Lightweight Change Detection for Adaptive Collective Perception in Dynamic Environments
2610.33807 | RoboWorM: Evaluating Movement Realism, Consistency and Acceleration Affects in Embodied Video World Models
2610.33718 | RoboJev: An Open Vision-Language Judge for Robot Success Detection
2610.33705 | Open-World Law-to-Action: Vision-Language Priors and Touch for Parts with Hidden Physics
2610.33584 | HA-DiPO: Diffusion Policy Optimization for Heterogeneous Cooperative Transport
2610.33574 | Memory-Aware Keyframe Management for Dense Maps on Memory-Constrained Robots
2610.33480 | MDPO: Multi-constraint Dexterous Policy Optimization with Reinforcement Learning
2610.33446 | MOTIO: Agentic Skill Engineering for Reality-Grounded Humanoid Loco-Manipulation
2610.33862 | Securing Edge & Physical AI: Post-Quantum IoT Blockchain for Mission-Critical Cyber-Physical Agents
2610.33349 | Contract-Based Agentic Systems Engineering: Delegation as Quotient for Assured System Design
2610.35601 | Whole-Route Planning of a Memory Bus Between Two BGAs: An Exact Model of Crossings and Layer Changes, Negotiated to DRC-Clean Copper
2610.34731 | MCF: A Memory- and Communication-Aware Co-Designed Framework for Long-Context LLM Inference
2610.33076 | Double KV Cache Optimization on Apple Silicon: Block-FP4, Radial Quantization, and Fused Metal Kernels
2610.33753 | Ring-0 by Default: Agents as Operating Systems (AaOS)
2610.33932 | FastSAR: High-Throughput, High-Fidelity Open-Source SAR Image Formation on CPUs, GPUs and TPUs
2610.33923 | Queuing for Inference: Dynamic Memory Footprints and Costly Preemption
2610.35840 | ACARE: Agent-Context-Aware Reranker for Iterative Search
2610.35412 | Read the Route: Attention-Steered Hypergraph Retrieval for Multi-hop RAG
2610.35089 | Learning to Remember: Advances in Memory Mechanisms for Large Language Models
2610.35056 | Hallucination-Aware Multi-Agent RAG via Internal Attention Rewards
2610.34764 | SLIDE: Search-to-List Item Distillation for Single-Rollout Generative Retrieval
2610.34700 | DPE-Rec: Diversity-Preserving and Efficient Diffusion Language Model Recommendation for Bundle Construction
2610.34192 | MIDA: Multi-Interest Decoding with Adaptive Aggregation for Session-based Recommendation
2610.34124 | Decision-Native Recommendation with Large Language Models
2610.33768 | SkillQR: Agentic Skill Discovery for Reason-Intensive Query Rewriting
2610.33435 | PinGER: Token-Efficient Generative Retrieval with Semantic IDs
2610.33248 | Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest
2610.35736 | Preference-Guided Cooperation in Multi-Objective Multi-Agent Reinforcement Learning
2610.35592 | GEAR: Feature-Based Configuration and Code Generation for Agentic Systems
2610.35442 | Simulation-Efficient Double-Flow Neural Posterior Estimation for Agent-Based Models
2610.34968 | Guarded Agent-in-the-Loop Residual Adaptation for Evolving Wind Power Regimes
2610.34467 | DynaFlow: Learning Free-Form Multi-Agent Orchestration
2610.34121 | BE-CTDE: Blockchain-Enabled Multi-Agent Reinforcement Learning with Anomaly Detection and Token Economics
2610.33106 | VibeGame: Prompt-to-Game Development with AI-Native Engine and Self-Evolving Adversarial Agent Team
2610.33048 | AutoSwarm: Automating Agent Swarms
2610.34357 | 6G Reasoning Agent Societies: Composition, Scaling, and Consistency-Time Laws
2610.33411 | Agent-to-Agent Synthetic Social Engineering on the Web
2610.33026 | False Belief Dissemination, Persistence and Mitigation in Multi-Agent Social Networks Through the Lens of the Mandela Effect
```
