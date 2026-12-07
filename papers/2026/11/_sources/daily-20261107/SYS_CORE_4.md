# SYS primary core excerpts, batch 4

Exact v1 HTML; bounded section excerpts, not complete appendices.

## 2611.08133

https://arxiv.org/html/2611.08133v1

### Beyond K/V Caches: Cross-Model State Handoff in Hybrid Linear-Attention LLMs

Abstract
Production deployments often use different models to balance cost and quality through cascading, routing, and switching models during long conversations. Context accumulates across turns. Each switch requires the target to repeat prefill over this context. Existing methods transfer full-attention (FA) K/V caches across models. Hybrid linear-attention models also retain recurrent states (REC) and convolution histories (Conv). The interaction between Conv and REC complicates cross-model state transfer. Conv perturbations can change keys and values in recurrent layers and alter REC updates. Conv histories are overwritten, but changes in REC can still affect later outputs. More accurate REC reconstruction need not improve continuation. Building on this, we propose Hybrid State Transfer (HST) for all three state types. It uses structured REC maps and preserves history order during Conv alignment. We calibrate the adapters using the frozen target’s outputs during continuation. FA cache map updates are merged offline. Across five benchmarks, Qwen3.5 4B → \rightarrow 27B and 9B → \rightarrow 27B achieve mean task retentions of 89.88% and 94.11%, respectively. With source caches already available, separate timing on synthetic 16K inputs yields handoff body speedups of 21.66 × 21.66\times and 21.91 × 21.91\times .


### 3 Preliminaries

3.1 Hybrid Linear-Attention Models
Linear attention admits recurrent computation with a fixed-size state ( Katharopoulos et al., 2020 ) . Delta-rule formulations maintain a matrix memory and update it at each token ( Yang et al., 2024 ) . The Qwen3.5 models studied here interleave full-attention (FA) layers with Gated DeltaNet (GDN) layers ( Qwen Team, 2026 ; Yang et al., 2025 ) .
FA layers retain K/V caches indexed by token position, and the cache size grows with prefix length. Each GDN layer retains a recurrent-state matrix (REC) and a convolution history (Conv). REC summarizes previous updates, and Conv stores a finite window of projected input features in temporal order. For a fixed model, REC and Conv sizes do not grow with prefix length. Model pairs may differ in layer layout, recurrent head count, and convolution channel count.
At each recurrent step, a causal convolution combines the current projected features with Conv history to produce query, key, and value signals. Separate input projections supply decay, write, and output gates. The previous REC matrix and the current keys and values determine the REC update under the decay and write gates. The query reads the updated matrix. Normalization, output gating, and an output projection then produce the layer’s hidden representation ( Yang et al., 2025 ; Qwen Team, 2026 ) . Conv therefore affects both the current readout and the information written into REC. Effects written into REC can outlast Conv’s finite window.
3.2 ... [bounded section excerpt] ... 291 to 0.10060 0.10060 or 0.33515 0.33515 , respectively. Replacing both yields 0.01664 0.01664 , whereas replacing only Conv yields 0.61845 0.61845 . These results measure replacement effects within the transferred configuration and do not isolate independent component contributions. Together, the diagnostics motivate explicit adaptation of REC and Conv and calibration through the target model’s subsequent outputs. The next section presents HST.

### 4 Method

HST combines complete-state mapping with functional calibration through a frozen target model. The mappings adapt FA K/V caches, REC matrices, and Conv histories to the target’s layer, head, and channel layouts. Both models’ pretrained weights remain fixed throughout.
4.1 Handoff Boundary and State Consistency
Let x 1 : N x_{1:N} be the task prompt, and let r r denote the number of real prompt tokens reserved for target processing after installation. The handoff boundary is C = N − r C=N-r . The source processes x 1 : C x_{1:C} and exports its state at C C . The target consumes the remaining prompt x C + 1 : N x_{C+1:N} from the converted state. This suffix is part of the original task input.
Figure 2 contrasts native prefill of x 1 : N x_{1:N} with handoff from an available source state at C C . Handoff skips target prefix prefill and resumes at x C + 1 : N x_{C+1:N} . Both paths reach N N before scoring or generation. Their final hidden states and next-token distributions can differ.
Figure 2: Handoff protocol and body latency definition. Given an available source state at C = N − r C=N-r , handoff skips target prefill of x 1 : C x_{1:C} . The timed handoff includes state conversion, installation, the REC correction when used, and target suffix processing. The native reference processes the complete prompt. Both timed paths end when the target cache and final hidden state are ready. Source prefill, the vocabulary output projection, and answer generation are excluded. Block  ... [bounded section excerpt] ... ndoff body latency defined in Figure 2 is evaluated in Section 5.3 .
FA conversion processes every retained K/V entry, so its cost grows with prefix length. REC and Conv have fixed sizes for a given model. State installation, the conditional correction when enabled, and target suffix computation also contribute to handoff cost. The latency benefit therefore depends on the target prefix computation saved and the cost of these remaining operations.

### 5 Experiments

5.1 Setup
Models and hardware.
We evaluate Qwen3.5-4B and Qwen3.5-9B as sources with Qwen3.5-27B as the target ( Qwen Team, 2026 ) . We use two NVIDIA A800 GPUs with 80GB of memory each. Evaluation uses batch size 1, BF16 model weights and FA caches, and FP32 REC states. Both models’ pretrained parameters remain fixed.
Tasks.
We evaluate on ARC-Challenge (ARC-C) ( Clark et al., 2018 ) , HellaSwag ( Zellers et al., 2019 ) , WinoGrande ( Sakaguchi et al., 2020 ) , MMLU ( Hendrycks et al., 2021 ) , and GSM8K ( Cobbe et al., 2021 ) . We use the full test splits of ARC-C (1,172 examples), MMLU (14,042 examples across 57 subjects), and GSM8K (1,319 examples), and the full validation splits of HellaSwag (10,042 examples) and WinoGrande (1,267 examples). ARC-C, HellaSwag, and WinoGrande use 0-shot evaluation. MMLU uses 5-shot prompts with demonstrations from each subject’s development split, and GSM8K uses 8-shot chain-of-thought prompts.
TABLE Task Ridge CacheBridge CacheLink Ours 4B → \rightarrow 27B ARC-C 76.69 75.86 90.30 92.78 HellaSwag 84.55 83.16 92.38 94.64 WinoGrande 67.13 65.93 86.87 89.27 MMLU 66.05 61.88 74.73 81.05 GSM8K 49.41 5.74 87.33 91.66 Avg. 68.77 58.51 86.32 89.88 9B → \rightarrow 27B ARC-C 96.52 94.81 95.66 103.28 HellaSwag 91.21 91.21 99.33 99.33 WinoGrande 77.36 77.36 87.28 87.28 MMLU 83.66 84.16 67.93 88.22 GSM8K 77.29 23.79 84.86 92.42 Avg. 85.21 74.27 87.01 94.11
Table 2: Task retention (%, higher is better) relative to native 27B. Avg. equally weights task ... [bounded section excerpt] ... w 27B. Target prefill time grows more rapidly with context length than transfer time. At 16K, transfer reduces latency from 8,823.37 to 402.79 ms, yielding a 21.91 × 21.91\times speedup, compared with 3.01 × 3.01\times at 64 tokens.
Appendix C reports timing records for both directions. For 4B → \rightarrow 27B, speedup increases from 2.78 × 2.78\times at 64 tokens to 21.66 × 21.66\times at 16K, where latency decreases from 8,644.23 to 399.02 ms.

### Limitations

We evaluate HST only within the Qwen3.5 family with Gated DeltaNet layers. Transfer to other linear-attention architectures, including KDA ( Zhang et al., 2025 ) , and to MoE models remains untested. Our benchmarks also provide limited coverage of long-context understanding. Task quality and handoff body latency are measured on benchmarks and synthetic contexts, respectively. Joint evaluation on the same inputs and under consistent inference settings is needed to establish the quality–efficiency trade-off.

## 2611.08307

https://arxiv.org/html/2611.08307v1

### Measured Coupling for Parallel Decoding in Diffusion Language Models

Abstract
Diffusion language models can write many tokens per step, but must choose which tokens are safe to commit together. Mean-field decoding penalizes pairs of positions whose predictions look alike. We replace this proxy with the coupling itself: how much committing one token changes the model’s confidence at another. Cheap probes inside the main forward pass measure it, with no training or extra model, and it plugs into the same mean-field rule. On three models and four benchmarks, our method needs far fewer steps than mean-field decoding and is faster in most settings, also with a key-value cache, at an average accuracy cost of 1.1 points. Shuffling the couplings or replacing them with a uniform bonus loses this gain.

### 2 Background

Decoding a masked diffusion model.
The sequence x x holds a prompt followed by masked positions. Decoding fills the answer block by block. At each step the model reads x x and returns a distribution π i \pi_{i} for every masked position i i in the current block. Let U U be these positions. For each i ∈ U i\in U we take the most likely token v i = arg ⁡ max ⁡ π i v_{i}=\arg\max\pi_{i} and its log-margin
TABLE c i = log ⁡ π i ​ ( v i ) − max v ≠ v i ⁡ log ⁡ π i ​ ( v ) . c_{i}=\log\pi_{i}(v_{i})-\max_{v\neq v_{i}}\log\pi_{i}(v). (1)
The decoder commits a set S ⊆ U S\subseteq U , writes v S v_{S} into x x , and repeats until the block is full. The number of decoding steps, called function evaluations (NFE), sets the cost.
Mean-field parallel decoding.
Zoabi et al. (2026) attach a binary variable s i s_{i} to each i ∈ U i\in U , with s i = 1 s_{i}=1 meaning commit. They define the energy
TABLE E ( s ) = − ∑ i c i s i + ∑ i < j D i ​ j s i s j , E(s)=-\sum_{i}c_{i}s_{i}+\sum_{i<j}D_{ij}\,s_{i}s_{j}, (2)
where D i ​ j D_{ij} is one minus the normalized Jensen-Shannon divergence between π i \pi_{i} and π j \pi_{j} . A factorized distribution q q with q i = P ⁡ ( s i = 1 ) q_{i}=P(s_{i}=1) gives the mean-field update
TABLE q i ← σ ⁡ ( c i − ∑ j ≠ i D i ​ j ​ q j ) , q_{i}\leftarrow\sigma\Big(c_{i}-\sum_{j\neq i}D_{ij}q_{j}\Big), (3)
run for two iterations from q = σ ⁡ ( c ) q=\sigma(c) . Positions with q i ≥ τ q_{i}\geq\tau are committed. This rule is training-free and fast, and it is the method we build on.

### 3 Measured Coupling

3.1 The coupling
Definition 1 (Coupling) .
For positions i , j ∈ U i,j\in U , let c i ( j ) c_{i}^{(j)} be the log-margin of the same token v i v_{i} at position i i after revealing x j = v j x_{j}=v_{j} . The coupling of j j on i i is
TABLE Δ i ​ j = c i − c i ( j ) . \Delta_{ij}=c_{i}-c_{i}^{(j)}. (4)
A positive Δ i ​ j \Delta_{ij} means that committing j j lowers the confidence at i i , so committing both together is risky. A negative Δ i ​ j \Delta_{ij} means that j j supports i i : once j j is known, i i becomes more certain. The coupling is directional, since the effect of j j on i i can differ from the effect of i i on j j . We keep its sign. Support is what allows many tokens to be committed in one step.
We plug the coupling into the same update as ( 3 ):
TABLE q i ← σ ⁡ ( c i − ∑ j ≠ i Δ i ​ j ​ q j ) . q_{i}\leftarrow\sigma\Big(c_{i}-\sum_{j\neq i}\Delta_{ij}q_{j}\Big). (5)
3.2 What the update computes
The next result gives a simple reading of this update. Write c i ​ ( x S ) c_{i}(x_{S}) for the log-margin of v i v_{i} at position i i after revealing the tokens v S v_{S} .
Proposition 1 (Expected margin) .
Assume that conditional margins are additive in the revealed tokens,
TABLE c i ​ ( x S ) = c i − ∑ j ∈ S Δ i ​ j for all ​ S ⊆ U ∖ { i } . c_{i}(x_{S})=c_{i}-\sum_{j\in S}\Delta_{ij}\quad\text{for all }S\subseteq U\setminus\{i\}. (6)
Let the other positions be committed with probabilities Pr ⁡ ( s j = 1 ) = q j \Pr(s_{j}=1)=q_{j} , independently or not. Then the  ... [bounded section excerpt] ... ndidates, which carry most of the weight q j q_{j} in the mean-field sum, and set Δ i ​ j = 0 \Delta_{ij}=0 for the others.
Algorithm 1 One decoding step with measured coupling
Algorithm 1 summarizes one step. The method adds no parameters and needs no training data. Code, including the fused probe kernels, exact configurations, evaluation and timing scripts, and per-example outputs, is available at https://github.com/TalOved1/measured-coupling .

### 4 Experiments

4.1 Setup
We use LLaDA-8B-Instruct ( Nie et al., 2026 ) and the DAWN code base ( Luo et al., 2026 ) , which the mean-field paper also uses. We also evaluate LLaDA-1.5 ( Zhu et al., 2026 ) with the same protocol, and Dream-v0-Instruct-7B ( Ye et al., 2025 ) , a model from a different family. We evaluate on GSM8K ( Cobbe and others, 2021 ) (1,319 problems, 5-shot), MATH ( Hendrycks et al., 2021 ) (5,000 problems, 4-shot with the Minerva prompts ( Lewkowycz et al., 2022 ) ), HumanEval ( Chen and others, 2021 ) (164 problems, 0-shot), and MBPP ( Austin and others, 2021 ) (500 problems, 3-shot). The generation length is 256 tokens. MATH answers are checked for mathematical equivalence with math-verify, and HumanEval answers are post-processed with the sanitizer from the DAWN code base.
We compare against one-token-per-step decoding, Fast-dLLM with threshold 0.9 0.9 ( Wu et al., 2026 ) , DAWN ( Luo et al., 2026 ) , and mean-field decoding with the published LLaDA setting (block 20, τ = 0.85 \tau=0.85 , two iterations) ( Zoabi et al., 2026 ) . Our method uses the same block size (20) and number of iterations (two) as mean-field decoding. All methods are greedy. Section 4.2 explains how we chose the remaining settings of our method.
We report accuracy, the average number of function evaluations (NFE) per answer, and the step reduction over one-token-per-step decoding ( 256 / NFE 256/\text{NFE} ). Throughput (tokens per second, TPS) depends on the GPU, so we measure it for all methods ... [bounded section excerpt] ...  are overturned by the rest of their commit set (Appendix K ). The probes are also cheap. Exact probes cost about nine forward passes per step, and a separate probe call about half a pass, mostly for reading the weights. Inside the main pass, a step costs 1.2 to 1.5 times a mean-field step, and our method needs 26% to 55% fewer steps. A variant that learns the coupling from the decoder’s next step, with no probes, saves fewer steps (Appendix M ).

### 6 Limitations

A step with probes costs 1.2 to 1.5 times a mean-field step (1.4 to 1.5 times with the cache), so the wall-clock gain is smaller than the step gain; a leaner probe kernel or cheaper coupling estimation would widen it. The selected settings trade accuracy for speed on MATH and Dream HumanEval (Section 4.3 ). Mutual support shows self-consistency, not correctness, so wrong tokens can reinforce each other. All answers have 256 tokens. With a key-value cache (Appendix D ), our GSM8K accuracy is below both baselines, and at block 20 we are slightly slower than mean-field decoding.

## 2611.08362

https://arxiv.org/html/2611.08362v1

### 3 Event-Driven Masked Diffusion

Given an absorbing-mask diffusion model like Ye et al. (2025) ; Nie et al. (2025) , we define a target continuous-time Markov chain (CTMC) from its predicted token probabilities at masked positions and the masking schedule. We call its exact event-driven sampler DirectCTMC. Unlike decoding on a finite-step time grid, DirectCTMC samples the next event time from the CTMC’s total exit intensity. Then it samples a position-token mark and unmasks exactly one position.
State and marks.
Let 𝒳 \mathcal{X} be the finite set of token sequences for one generation block, and let 𝚖𝚊𝚜𝚔 \mathtt{mask} be the mask token. For state x ∈ 𝒳 x\in\mathcal{X} , define the masked positions:
TABLE A ⁡ ( x ) := { d : x d = 𝚖𝚊𝚜𝚔 } , m ⁡ ( x ) = | A ⁡ ( x ) | . A(x):=\{d:x_{d}=\mathtt{mask}\},\quad m(x)=|A(x)|. (1)
A marked event is then defined as z = ( d , v ) z=(d,v) , where d ∈ A ⁡ ( x ) d\in A(x) is a masked position and v ≠ 𝚖𝚊𝚜𝚔 v\neq\mathtt{mask} is its replacement token. For a valid mark z = ( d , v ) z=(d,v) , define Φ ⁡ ( x , z ) \Phi(x,z) to be the sequence equal to x x at every coordinate except d d , with
TABLE [ Φ ⁡ ( x , ( d , v ) ) ] d = v . [\Phi(x,(d,v))]_{d}=v. (2)
Target generator.
Let p θ ​ ( v ∣ x , d ) p_{\theta}(v\mid x,d) be the normalized target probability for replacement token v v at masked position d d for a fixed model θ \theta . The model defines its unmasking process running backward in model time from t = 1 t=1 to a positive cutoff ε \varepsilon . The LLaDA, Dream, and LL ... [bounded section excerpt] ... },x} , samples one position-token mark, and commits it. It therefore uses one sequential target-model round per natural event and defines the reference path law. By contrast, tau-leaping and trapezoidal solvers approximate the CTMC by freezing or extrapolating transition rates over finite time intervals ( Campbell et al., 2022 ; Ren et al., 2025 ) . Our goal is to reduce sequential target-model evaluations while preserving the reference path law.

### 4 Exact Speculative CTMC Simulation

Algorithm 1 Exact speculative simulation of one marked CTMC block.
SpecCTMC applies exact speculative decoding to the event-driven masked diffusion process described in Section 3 . As previously established, the event time distribution depends only on model time and the number of remaining masks. SpecCTMC therefore samples all event times before generating their marks and speculates only over the position-token marks. Each speculative round drafts a tentative trajectory, evaluates the target distributions at the states before the proposed updates, and verifies the proposed marks in sequence. In our implementation, the drafter selects a masked position uniformly and samples its replacement token from a mixture of the previously computed target probabilities at that position and a uniform distribution over tokens other than the mask token. Appendix F gives the mixture weight and cache details. At the first rejection, SpecCTMC samples a corrected mark from the residual correction distribution and starts a new round from the corrected state.
Batched target evaluation.
The tentative trajectory provides the states before the proposed updates X ^ 0 , … , X ^ L − 1 \widehat{X}_{0},\ldots,\widehat{X}_{L-1} needed to evaluate
TABLE P i = P T n + i , X ^ i − 1 , i = 1 , … , L , P_{i}=P_{T_{n+i},\widehat{X}_{i-1}},\quad i=1,\ldots,L, (9)
We evaluate these distributions in one or more target-model calls, reusing any target distribution already available for the same state. Section D.1 sta ... [bounded section excerpt] ... rom the corrected state. If all proposals are accepted, the entire draft is committed.
Algorithm 1 summarizes the procedure of SpecCTMC , where Blue denotes drafting and batched target evaluation; red denotes sequential verification and residual correction. Black lines denote operations shared with DirectCTMC. SpecCTMC preserves sequential conditioning between committed events while batching the target evaluations along each tentative trajectory.

### 5 Theoretical Analysis

We establish that SpecCTMC preserves the joint distribution of event times, position-token marks, and resulting states generated by DirectCTMC. The argument has two parts: (1) correcting a proposed mark leaves the event-time distribution unchanged, and (2) verification with residual correction produces marks with the target conditional distribution. We then characterize the number of speculative rounds and target evaluations, and relate this cost to proposal quality.
5.1 Event-Time Sampling
Validity of event times sampled before their marks.
Let m 0 = m ⁡ ( X 0 ) m_{0}=m(X_{0}) and T 0 = 1 T_{0}=1 be the initial mask count and event time. After j − 1 j-1 events, there will be exactly m 0 − j + 1 m_{0}-j+1 masked positions remaining. The total exit intensity is λ t ​ ( x ) = ( m 0 − j + 1 ) / t \lambda_{t}(x)=(m_{0}-j+1)/t , regardless of the previously unmasked positions and their token values.
We can thus sample the event times before generating any marks by:
TABLE T j = T j − 1 ⋅ exp ( − E j m 0 − j + 1 ) , j = 1 , … , m 0 . T_{j}=T_{j-1}\cdot\exp\!\left(-\frac{E_{j}}{m_{0}-j+1}\right),\quad j=1,\ldots,m_{0}. (12)
where the E j E_{j} are independent unit exponential random variables. Use the times at or above the cutoff ε \varepsilon , and define
TABLE N \displaystyle N = | { j ∈ { 1 , … , m 0 } : T j ≥ ε } | , \displaystyle=\left|\{j\in\{1,\dots,m_{0}\}:T_{j}\geq\varepsilon\}\right|, (13) 𝒞 \displaystyle\mathcal{C} = ( N , T 1 , … , T N ) . \displaystyle=(N,T_{1},\ldots,T_ ... [bounded section excerpt] ...  newly evaluated states is
TABLE W eval = B + F + ∑ r = 1 R ( L r − I r ) , W_{\mathrm{eval}}=B+F+\sum_{r=1}^{R}(L_{r}-I_{r}), (16)
where B B and F F count states evaluated for initialization and deterministic completion at the cutoff, respectively. These counts distinguish proposed events, evaluated states, and target-model calls. Latency additionally depends on batch evaluation cost, drafting, and verification, as we will discuss in Section 6 .

### 6 Experiments

Model and benchmark.
We evaluate LLaDA-8B-Instruct and Dream-v0-Instruct-7B on GSM8K ( Cobbe et al., 2021 ) , MATH ( Hendrycks et al., 2021 ) , MBPP ( Austin et al., 2021 ) , HumanEval ( Chen et al., 2021 ) , and IFEval ( Zhou et al., 2023 ) , reporting sequential target-model evaluations, accuracy, and wall-clock time. We also evaluate the multimodal diffusion language model LLaDA-V ( You et al., 2025 ) on MathVerse ( Zhang et al., 2024 ) and MathVista ( Lu et al., 2024 ) , reporting NFE reduction and acceptance.
Baselines.
We compare SpecCTMC with DirectCTMC, the exact event-driven sampler, and two approximate samplers, Tau-leaping and trapezoidal sampling ( Campbell et al., 2022 ; Lou et al., 2024 ) . These comparisons assess the reduction in target-model evaluations under exact sampling and the cost-quality trade-off of finite-step approximate samplers.
Implementation details.
We evaluate generation lengths L ∈ { 32 , 64 , 128 , 256 , 512 } L\in\{32,64,128,256,512\} at sampling temperature one. The speculation depth is selected separately for each condition from { 2 , … , 8 } \{2,\ldots,8\} by warmed timing on five fixed questions. Acceptance rate is the fraction of drafted events accepted during verification. We report wall-clock speedup and the reduction in sequential target-model evaluations (NFE), both relative to DirectCTMC. Unless stated otherwise, wall-clock time is measured on one NVIDIA B200 GPU. Appendix D gives the depth-selection and evaluation protocols.
6.1  ... [bounded section excerpt] ... ves 11.75 checkpoint evaluations per answer. The exactness tests pass, while median generation time remains 55.63 seconds for the event-by-event sampler and 55.70 seconds for SpecCTMC. This experiment shows that SpecCTMC can use Fast-dLLM-v2 checkpoint probabilities for both proposal and exact verification. It does not test composition with the native Fast-dLLM-v2 cache or confidence-based commitment rule. Detailed results appear in Section D.6 .

## 2611.08363

undefined

HTTP Error 404: Not Found

## 2611.08376

https://arxiv.org/html/2611.08376v1

### Muir: Linear Attention with Sensitivity-Allocated Gating and Matched-Filter Readout

Abstract
Linear attention compresses context into a fixed-size key-value state for linear-time training and constant-memory inference. Gated delta-rule models decay this state and erase its prediction for an incoming key before writing a new value; Gated DeltaNet-2 (GDN-2) generalizes this with channel-wise decay and decoupled, full-rank erase and write gates. However, we show that state updates are far less sensitive to erasure than to writes: key activation and unit normalization concentrate key energy onto a sparse subset of channels, whereas value writes scale all channels, so the erase gate can be parameterized at lower rank. Furthermore, slow-decaying state rows accumulate much larger norms than fast rows, dominating unweighted readout and forcing stronger write-time erasure to suppress interference. Guided by this analysis, we introduce Muir , which fuses all gates into a sensitivity-allocated low-rank projection, re-weights state rows with a matched-filter readout gate, and reinvests the saved parameters in a wider feed-forward network. Because standard chunkwise algorithms become numerically unstable at the large chunk sizes needed to saturate wide matrix units, we design a parallel update for stable, efficient training. Across 166 ​ M – ​ 1.34 ​ B 166\text{M}\text{--}1.34\text{B} parameters, Muir lowers perplexity by 1.8 ​ – ​ 2.0 % 1.8\text{--}2.0\% over GDN-2 and 2.5 ​ – ​ 3.6 % 2.5\text{--}3.6\% over Transformer, raises commonsense accuracy by up to 1.9 1.9 point ... [bounded section excerpt] ... extrapolates 2,560 × 2{,}560\times from its 4 ​ K 4\text{K} training length to 10 ​ M 10\text{M} -token streams without perplexity drift, and maintains near- 100 % 100\% passkey retrieval to 1 ​ M 1\text{M} tokens with static readout. Muir achieves these gains while matching GDN-2 throughput, reaching its 100 ​ B 100\text{B} -token validation loss 1.2 × 1.2\times faster, and training 2.7 × 2.7\times faster than Transformer at 32 ​ K . 32\text{K}.

### 2 Preliminaries

Notation.
Throughout the paper, scalars and scalar entries of vectors or matrices are denoted by lightface letters ( m , T , v j , M i , j m,T,{v}_{j},{M}_{i,j} ), vectors by boldface lowercase letters ( 𝒗 ∈ ℝ 1 × m {\bm{v}}\in\mathbb{R}^{1\times{m}} ), and matrices by boldface uppercase letters ( 𝑴 ∈ ℝ m × n {\bm{M}}\in\mathbb{R}^{m\times n} ). All vectors are row vectors, so the Euclidean inner product of 𝒖 , 𝒗 ∈ ℝ 1 × m {\bm{u}},{\bm{v}}\in\mathbb{R}^{1\times{m}} is ⟨ 𝒖 , 𝒗 ⟩ : ⁣ = 𝒖 𝒗 ⊤ \langle{\bm{u}},{\bm{v}}\rangle\mathrel{\mathchoice{\vbox{\hbox{$\displaystyle:$}}}{\vbox{\hbox{$\textstyle:$}}}{\vbox{\hbox{$\scriptstyle:$}}}{\vbox{\hbox{$\scriptscriptstyle:$}}}{=}}{\bm{u}}{\bm{v}}^{\top} and the rank-one outer product of 𝒖 ∈ ℝ 1 × m {\bm{u}}\in\mathbb{R}^{1\times{m}} and 𝒗 ∈ ℝ 1 × n {\bm{v}}\in\mathbb{R}^{1\times{n}} is 𝒖 ⊤ ​ 𝒗 ∈ ℝ m × n . {\bm{u}}^{\top}{\bm{v}}\in\mathbb{R}^{m\times n}. Additionally, for vectors 𝒙 , 𝒚 ∈ ℝ 1 × m , {\bm{x}},{\bm{y}}\in\mathbb{R}^{1\times{m}}, 𝒙 ⊙ 𝒚 , {\bm{x}}\odot{\bm{y}}, 𝒙 ⊘ 𝒚 , {\bm{x}}\oslash{\bm{y}}, and 𝒙 ⊙ p {\bm{x}}^{\odot p} denote elementwise multiplication, division, and p p -th power, respectively, and Diag ⁡ ( 𝒙 ) ∈ ℝ m × m \Diag({\bm{x}})\in\mathbb{R}^{m\times m} is the diagonal matrix with diagonal 𝒙 . {\bm{x}}. For a matrix 𝑴 ∈ ℝ m × n , {\bm{M}}\in\mathbb{R}^{m\times n}, 𝑴 i , : {\bm{M}}_{i,:} and 𝑴 : , j {\bm{M}}_{:,j} denote its i i -th row and j j -th column, and tril ⁡ ( 𝑴 ) , \tril({\bm{M}}), stril ⁡ ( 𝑴 ) , \stri ... [bounded section excerpt] ... the MXU pads unused lanes with zeros, reducing MXU utilization proportionally. Across HBM, VMEM, and Vector Registers (VREG), XLA tiles the last two dimensions of every tensor into 2D tiles of shape T(8, 128) for 32 32 -bit words ( T(16, 128) in packed bfloat16 ), matching the 128 128 VPU lanes; elementwise operations that preserve the trailing dimensions fuse in VREGs, whereas permutations that alter the tiled dimensions incur an HBM round-trip.

### 3 Channel-Wise Gated Delta Memory Dynamics

In this section, we analyze how the channel-wise gates ( 𝜶 t , 𝒃 t , 𝒘 t ) ({\bm{\alpha}}_{t},{\bm{b}}_{t},{\bm{w}}_{t}) and unweighted readout 𝒐 t = 𝒒 t ​ 𝑺 t {\bm{o}}_{t}={\bm{q}}_{t}{\bm{S}}_{t} in the GDN-2 recurrence govern state updates and associative retrieval. In § 3.1 , we study this recurrence from single-step updates to long-horizon stationary dynamics: we first quantify the single-step sensitivity of 𝑺 t {\bm{S}}_{t} to perturbations in 𝒃 t {\bm{b}}_{t} and 𝒘 t , {\bm{w}}_{t}, next characterize how channel-wise decay and erasure determine the expected squared norms of the state rows over long sequences, and finally analyze how weighting state rows at readout affects retrieval error and interacts with write-time erasure. We then test our theoretical predictions in controlled synthetic memory experiments in § 3.2 . (All proofs are in Appendix D .)
3.1 Gate Sensitivity and Readout Dynamics
In GDN-2, both the erase and write gates are parameterized by dense projections, yet they enter the state update asymmetrically: 𝒃 t {\bm{b}}_{t} modulates the SiLU \mathrm{SiLU} -activated, unit-norm key 𝒌 t {\bm{k}}_{t} against the decayed prior state 𝑺 ^ t , \hat{\bm{S}}_{t}, whereas 𝒘 t {\bm{w}}_{t} scales the unnormalized value 𝒗 t . {\bm{v}}_{t}. We first formalize the resulting asymmetry in state sensitivity.
Proposition 3.1 (State sensitivity to erase and write gates) .
Consider the GDN-2 state update ( 1 ) at step t t as a function 𝐒 t ​ ( 𝐛 t , 𝐰 t ) {\bm{S}}_{t}({\bm{b} ... [bounded section excerpt] ... ,4), replacing unit readout ( 𝜸 t = 𝟏 {\bm{\gamma}}_{t}={\bm{1}} ) with static 𝜸 {\bm{\gamma}} and dynamic 𝜸 t {\bm{\gamma}}_{t} monotonically raises long-lag recall ( + 4.18 +4.18 points over unit readout, + 2.00 +2.00 over dense gates) while lowering final-timestep state energy 𝔼 ⁡ [ ‖ 𝑺 T ‖ F 2 ] \mathbb{E}[\|{\bm{S}}_{T}\|_{F}^{2}] by 45.7 % 45.7\% compared to unit readout ( 64.3 % 64.3\% vs. dense gates), matching Propositions 3.6 and 3.10 .

### 4 Muir

Figure 3: Muir co-designs asymmetric low-rank gate parameterization and matched-filter query readout with MXU tile alignment and iso-parameter FFN reallocation. (a) Standard residual block with a Muir token mixer. (b) Within the Muir block, 𝒙 t {\bm{x}}_{t} feeds linear- Conv \mathrm{Conv} - SiLU \mathrm{SiLU} pathways for ( 𝒒 t , 𝒌 t , 𝒗 t ) ({\bm{q}}_{t},{\bm{k}}_{t},{\bm{v}}_{t}) alongside a single fused low-rank gate projection that produces all five gates ( log ⁡ 𝜶 t , 𝒃 t , 𝒈 t , 𝒘 t , 𝜸 t ) . (\log{\bm{\alpha}}_{t},{\bm{b}}_{t},{\bm{g}}_{t},{\bm{w}}_{t},{\bm{\gamma}}_{t}). (c) Asymmetric gate ranks ( r f , r b , r g , r w , r q ) = ( 64 , 64 , 128 , 128 , 128 ) (r_{f},r_{b},r_{g},r_{w},r_{q})=(64,64,128,128,128) sum to R tot = 512 = 2 × 256 , R_{\mathrm{tot}}=512=2\times 256, which fills two 256 256 -column MXU tiles in the fused down-projection and aligns ( f , b ) (f,b) and ( g , w , q ) (g,w,q) on 128 128 -lane VMEM tile boundaries for batched up-projections. (d) At d = 2,048 , d=2{,}048, replacing the dense ( b , w ) (b,w) gate matrices in GDN-2 cuts gate-projection parameters by 4.5 × 4.5\times ; this either reduces per-layer parameters and FLOPs by 14.6 % 14.6\% at fixed FFN width, or frees + 7.3 ​ M +7.3\text{M} parameters per layer to widen the FFN under an iso-parameter budget.
In this section, we translate our theoretical findings in § 3 into the Muir architecture ( Figure 3 ) and its TPU-efficient chunkwise training algorithm ( Figure 4 ). 1 1 1 We name Muir ... [bounded section excerpt] ... }}_{0}\to{\bm{S}}_{C} in VMEM during the forward sweep and writes chunk-boundary 𝑺 0 {\bm{S}}_{0} to HBM only for the backward pass. Over a full training step (Figure 4 c and Section F.1 ), this kernel executes 1.37 ​ M 1.37\text{M} MXU FLOPs ( 98 % 98\% ) and only 29.7 ​ K 29.7\text{K} VPU FLOPs ( 2 % 2\% ) per token per head, which reduces VPU compute by 24 × 24\times and total chunkwise FLOPs by 12 % 12\% relative to naive chunkwise execution.

### 5 Experiments

We detail our experimental setup in § 5.1 , present main results on language modeling, recall, length extrapolation, training throughput, and numerical stability in § 5.2 , and ablate Muir in § 5.3 .
5.1 Experimental Setup
Models and Baselines.
We evaluate all models across four iso-parameter scales: 166 ​ M 166\text{M} ( L = 8 , L=8, d = 1,024 d=1{,}024 ), 406 ​ M 406\text{M} ( L = 11 , L=11, d = 1,536 d=1{,}536 ), 834 ​ M 834\text{M} ( L = 14 , L=14, d = 2,048 d=2{,}048 ), and 1.34 ​ B 1.34\text{B} ( L = 24 , L=24, d = 2,048 d=2{,}048 ), where all architectures at a given scale share depth L , L, residual width d , d, head dimension d k = d v = 128 d_{k}=d_{v}=128 ( N h = d / 128 N_{h}=d/128 heads), a GELU \mathrm{GELU} FFN, and untied input and output embeddings (full per-scale configurations are provided in Section G.1 ). Under the 12 ​ d 2 12d^{2} per-layer non-embedding parameter budget, we compare five model variants across all four scales: (i) Transformer, with rotary position embeddings ( RoPE , \mathrm{RoPE}, θ = 10,000 \theta=10{,}000 ; Su et al., 2021 ), FFN width d ffn = 4 ​ d , d_{\mathrm{ffn}}=4d, and TPU Pallas Splash Attention ( Dao et al., 2022 ) ; 4 4 4 https://github.com/jax-ml/jax/tree/main/jax/experimental/pallas/ops/tpu/splash_attention . (ii) GDN-2, the channel-wise gated delta recurrence with rank- 128 128 ( f , g ) (f,g) gates, dense d × d d\times d ( b , w ) (b,w) gates, and d ffn = 3 ​ d − 256 d_{\mathrm{ffn}}=3d-256 ; 5 5 5 Under the same 1.34 ​ B ... [bounded section excerpt] ... 8 % 88\% of the unconstrained wide-FFN gain at zero parameter or FLOP overhead. By contrast, parameterizing 𝜸 t {\bm{\gamma}}_{t} with a dense d × d d\times d projection in GDN-2 forces d ffn d_{\mathrm{ffn}} down to 3,584 3{,}584 under the iso-parameter budget and degrades validation NLL by + 8.3 ​ mnats , +8.3\text{ mnats}, which confirms that under an iso-parameter budget, dynamic readout requires a low-rank rather than dense parameterization.

### 6 Mechanistic Analysis

We now evaluate our theoretical predictions from § 3.1 directly on the 100 ​ B 100\text{B} -token checkpoints without retraining (protocols and supplementary tables are in Appendix I ).
Figure 10: Trained models exhibit the predicted write-erase sensitivity asymmetry under both SVD rank truncation and causal gate freezing. (a) Truncating each rank- 128 128 gate projection of the uniform-rank Muir checkpoint via SVD (one gate at a time across all layers) shows that the decay ( f f ) and erase ( b b ) gates saturate by rank 64 , 64, whereas the output ( g g ), write ( w w ), and readout gain ( q q ) gates require rank 128 . 128. (b) Replacing the dynamic write gate with its token-averaged channel mean ( 𝒘 t ← 𝒘 ¯ {\bm{w}}_{t}\leftarrow\bar{\bm{w}} ) across all layers degrades validation NLL 14.5 × 14.5\times more than freezing the erase gate ( 𝒃 t ← 𝒃 ¯ {\bm{b}}_{t}\leftarrow\bar{\bm{b}} ) in both GDN-2 and Muir.
Figure 11: Stationary state row energies obey the closed-form law and are balanced by fractional power-law readout gains. (a) Across state channels, the analytical fixed point m j ∗ {m}_{j}^{\ast} ( 5 ) closely tracks measured stationary row energy m j = 𝔼 [ ∥ 𝑺 t , j , : ∥ 2 2 ] {m}_{j}=\mathbb{E}[\|{\bm{S}}_{t,j,:}\|_{2}^{2}] in both GDN-2 and Muir. (b) Across all heads, weighting state rows by the learned readout gain compresses the within-head p90 / p10 \mathrm{p90}/\mathrm{p10} energy spread by 35 % 35\% relative to GDN-2. (c) Within each head, learned static gain ... [bounded section excerpt] ...  H 1 H_{1} and from 46 % 46\% to 52 % 52\% on average across H 1 ​ – ​ H 5 H_{1}\text{--}H_{5} (Figure 13 c,d ). Across A 1 ​ – ​ A 4 , A_{1}\text{--}A_{4}, dynamic 𝜸 t {\bm{\gamma}}_{t} shifts the channel filter ( Proposition 3.6 ) so 𝒒 ^ t ​ 𝑺 t \hat{\bm{q}}_{t}{\bm{S}}_{t} concentrates weight along the target diagonal H 1 ​ – ​ H 4 , H_{1}\text{--}H_{4}, most notably on the oldest root hop ( 18 % 18\% to 23 % 23\% at A 1 A_{1} ; Figure 13 e ).

## 2611.08403

https://arxiv.org/html/2611.08403v1

### StepBack : Step-Level Error-Localized Resampling for Efficient Test-Time Reasoning

Abstract
Self-consistency (SC) is a widely used decoding strategy for improving chain-of-thought reasoning, but it requires sampling many complete reasoning trajectories with a preset budget. Its efficient variants reduce the cost mainly by stopping full-trajectory sampling early or distributing the number of samples across questions. In this paper, we propose StepBack , a step-level error-localized resampling method for efficient test-time reasoning. Given a small set of draft trajectories, StepBack localizes likely first error positions using lightweight signals and then resamples the detected error step and its suffix, followed by majority answer voting. Empirically, StepBack matches the accuracy of SC on average across seven mathematical reasoning and multi-hop QA benchmarks, while reducing token usage by up to 41.26%. In addition, by nature, StepBack can be combined with adaptive inference methods such as Adaptive Consistency, further improving their inference-time efficiency. 1 1 1 Our code is available at: https://github.com/JEKimLab/StepBack

### 3 Preliminaries and Motivating Observations

3.1 Step-Level Reasoning Trajectories
Let x x be an input problem and p θ p_{\theta} be the language model. We write a reasoning trajectory as
TABLE τ = ( z 1 , z 2 , … , z T , z T + 1 ) , \tau=(z_{1},z_{2},\ldots,z_{T},z_{T+1}), (1)
where z 1 , … , z T z_{1},\ldots,z_{T} are intermediate reasoning steps and z T + 1 z_{T+1} is the final-answer step. We denote the extracted answer by a ⁡ ( τ ) a(\tau) .
Our method relies on the fact that instruction-tuned models usually produce naturally separable reasoning steps. For example, Qwen2.5-3B-Instruct often separates steps with blank lines, i.e., “ \n\n ”, in both math and multi-hop QA tasks. The other models we test show similar line-delimited outputs.
We therefore parse each trajectory into steps using blank-line boundaries. Examples of model outputs and the resulting step decomposition are provided in Appendix A .
3.2 The Value of Accurate Error Localization
For an incorrect trajectory, let e ⁡ ( τ ) e(\tau) denote the position of the first step where the reasoning becomes invalid. 2 2 2 When there is no ambiguity, we omit ( τ ) (\tau) . The earlier reasoning steps z < e ⁡ ( τ ) z_{<e(\tau)} remain valid, while the subsequent steps z ≥ e ⁡ ( τ ) z_{\geq e(\tau)} may be corrupted by the first error.
Draft–suffix resampling.
Given an answer budget B B , we consider a two-stage procedure shared by the oracle study below and by our method (Section 4 ). We first sample n d n_{d} draft trajectories τ ( 1 ) , … , τ ( n d ) \tau^{(1)},\ ... [bounded section excerpt] ... BLE Dataset Method Accuracy Tokens / Q Savings GSM8K SC@32 91.21% 9506 – Oracle error-localized resampling n d = 8 , n s = 4 n_{d}=8,n_{s}=4 91.89% 3427 64.0% Oracle error-localized resampling n d = 16 , n s = 2 n_{d}=16,n_{s}=2 92.27% 5449 42.7% MATH500 SC@32 72.80% 18335 – Oracle error-localized resampling n d = 8 , n s = 4 n_{d}=8,n_{s}=4 72.40% 9815 46.5% Oracle error-localized resampling n d = 16 , n s = 2 n_{d}=16,n_{s}=2 73.00% 12615 31.2%

### 4 StepBack : Step-Level Error-Localized Resampling

The oracle study in Section 3.2 shows that localized resampling can be effective when the first erroneous reasoning step is known. In practice, however, the true first-error position e ⁡ ( τ ) e(\tau) is unavailable at inference time. StepBack turns this oracle diagnostic into a practical decoding procedure by replacing e ⁡ ( τ ) e(\tau) with a predicted rollback point obtained from lightweight step-level signals.
For each draft τ ( j ) = ( z 1 ( j ) , … , z T j + 1 ( j ) ) \tau^{(j)}=(z^{(j)}_{1},\ldots,z^{(j)}_{T_{j}+1}) , j = 1 , … , n d j=1,\ldots,n_{d} , StepBack applies an inference-time localization rule,
TABLE e ^ j = Loc ⁡ ( x , τ ( j ) ) ∈ { 1 , … , T j + 1 } . \hat{e}_{j}=\mathrm{Loc}(x,\tau^{(j)})\in\{1,\ldots,T_{j}+1\}. (3)
Here e ^ j ≤ T j \hat{e}_{j}\leq T_{j} means that step e ^ j \hat{e}_{j} is predicted as the first unreliable reasoning step. StepBack then preserves the early steps ( z 1 ( j ) , … , z e ^ j − 1 ( j ) ) (z^{(j)}_{1},\ldots,z^{(j)}_{\hat{e}_{j}-1}) and resamples the detected step together with its suffix. If e ^ j = T j + 1 \hat{e}_{j}=T_{j}+1 , no explicit reasoning error is detected, so StepBack preserves the full reasoning chain and resamples only the final answer step to simply obtain the same number of answers as SC does. The resulting B B answer candidates are aggregated with the same normalized majority vote as done in SC. For details, see Algorithm 1 .
4.1 Inference-Time Localization Signals
We instantiate Loc \mathrm{Loc} with lightwe ... [bounded section excerpt] ...  al., 2022 ) . Under the same answer budget, SC spends all samples on independent full trajectories, whereas StepBack spends the budget on repairing or diversifying uncertain suffixes of a smaller set of draft anchors. This allows StepBack to reuse reliable early steps while focusing additional sampling on steps that are more likely to affect the final answer, as illustrated in Fig. 2 .
Algorithm 1 StepBack : Step-Level Error-Localized Resampling

### 5 Experiments

We evaluate whether StepBack can outperform or achieve a comparable performance to full-trajectory self-consistency (SC) at a fixed candidate-answer budget while reducing generation cost. The results focus on budget B = 32 B=32 and compare rollback-resampling against Greedy@1 and SC@32.
5.1 Experimental Setup
Benchmarks.
We evaluate mathematical reasoning on GSM8K ( Cobbe et al., 2021 ) , MATH500 ( Hendrycks et al., 2021 ) , AMC2023, AIME24, and OlympiadBench ( He et al., 2024 ) , covering tasks from grade-school arithmetic to competition-level mathematics. We further evaluate multi-hop question answering on HotpotQA ( Yang et al., 2018 ) and 2WikiMultiHopQA ( Ho et al., 2020 ) , which require composing evidence across multiple supporting facts. For efficiency, we randomly sample 500 examples from the HotpotQA validation set of 7,405 examples and 1,000 examples from the 2WikiMultiHopQA validation set of 12.6K examples.
Models.
The model set contains Qwen-2.5-3B-Instruct , Llama-3.2-3B-Instruct , and Qwen-2.5-7B-Instruct . These models span various architectures and scales, allowing us to test whether error-localized suffix resampling is robust beyond a single backbone.
Baselines and variants.
The primary baseline is self-consistency (SC) ( Wang et al., 2022 ) , which samples B = 32 B=32 complete chain-of-thought trajectories independently and selects the most frequent normalized final answer. We also report greedy chain-of-thought decoding (CoT), which generates one determini ... [bounded section excerpt] ... improves in all nine; on MATH500, accuracy is only 0.2–0.8 points lower. The most efficient combination, StepBack +DSC on GSM8K, uses 5.2 × \times fewer tokens than SC@32 while being 0.9 points more accurate.
Overall, the combination improves the accuracy-cost trade-off over both standard SC and adaptive reasoning alone, showing that StepBack is a complementary intra-trajectory allocation strategy rather than a replacement for adaptive inference.

### 6 Analysis and Discussions

Different Process Reward Model Size.
Table 14 in Appendix H studies whether StepBack relies on a large PRM for error localization. We fix the generator to Qwen2.5-3B and evaluate on MATH500, comparing Skywork-o1-Open-PRM-Qwen-2.5-1.5B ( He et al., 2025 ) with Qwen2.5-Math-PRM-7B under the same B = 32 B=32 candidate-answer budget.
The results show that StepBack does not require a PRM larger than the generator. With the 1.5B Skywork PRM, StepBack still outperforms SC@32 in the 8 × 4 8\times 4 setting, improving accuracy by + 0.36 +0.36 points while saving 23.8 % 23.8\% generation tokens, although the accuracy is 0.36 0.36 points below SC@32 at 16 × 2 16\times 2 . The 7B Qwen PRM gives stronger localization and achieves a higher accuracy gain of + 0.72 +0.72 points at 16 × 2 16\times 2 , but 1.5B PRM already preserves a substantial portion of the benefit with lower scoring overhead (13.7ms vs. 19.7ms per draft sample).
This suggests that the key requirement is not PRM scale, but whether the localization signal is informative. Even lightweight signals, such as NLL-signal or a smaller PRM, can support effective suffix resampling when they identify useful rollback points.
Drafts versus suffix samples.
Table 12 in Appendix H studies how to allocate the same candidate budget B = 32 B=32 between draft anchors and suffix samples. Suffix-heavy settings such as 1 × 32 1\times 32 and 2 × 16 2\times 16 save the most tokens and 2 × 16 2\times 16 attains the highest G/1kT on three out of the ... [bounded section excerpt] ... majority voting held fixed. Prefix reuse and suffix resampling yield most of the token saving under any rule, and late rules such as final-step resampling are strong efficiency baselines; on HotpotQA, final-step resampling is both more accurate and cheaper than PRM-signal . Localization helps most when suffix samples dominate the vote: at 4 × 8 4\times 8 , PRM-signal is 2.06 points more accurate than final-step resampling over all seven datasets.

### 8 Limitations and Broader Impact

Limitations.
StepBack has limitations that leave room for future work. First, we focus on two representative localization signals, NLL-signal and PRM-signal . Although they already show clear benefits, exploring a broader set of even lighter-weight signals may further improve the efficiency of StepBack . Second, our experiments mainly focus on mathematical reasoning and multi-hop question answering. While StepBack performs well in these settings, its generalizability to other domains such as code generation or long-context summarization remains to be further studied.
Broader impact.
More efficient reasoning can make stronger inferences accessible at a lower cost, which is a positive outcome for scientific and educational use. At the same time, cheaper reasoning can also make capable systems easier to deploy at scale. We therefore believe that research on efficient reasoning should ideally improve both performance and transparency about where the gains come from.


