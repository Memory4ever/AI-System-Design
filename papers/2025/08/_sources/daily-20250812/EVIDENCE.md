# 2025-08-12 Daily 候选证据

这里只写精确候选的必要域及反例，不替代[正式报告](../../12/README.md)的决定，不表示独立审阅。除标明重要修订、硬件兼容和安全约束外，5–6 分只核机制、对照、收益、代价与边界。

### 2508.06001

[KnapFormer 精确 v1](https://arxiv.org/html/2508.06001v1#S3) §§3.1–3.4、§4 Table 1、§5 Limitations，首批准入校准后标准审阅。先以线性投影项和经时延校准的二次 attention 项估算每条序列的负载；按固定大小的 compute bag 容量做贪心落位，再将一条序列连续切分给 bag 内 GPU。先根据元数据决定映射，再以一次可微 all-to-all 迁移 chunk；实际 Ulysses attention 层另付两个 intra-bag 布局换位的 collective。负载代理和 placement 不会修改 DiT 的 attention budget，也没有自动搜索拓扑或全局最优保证。

[§4 Table 1 的可比范围](https://arxiv.org/html/2508.06001v1#S4.SS2)：32×H100、FLUX 12B、FSDP2、逐块 activation checkpointing，用合成的多分辨率/图像视频 token 流跑模型 forward/backward，对比无 balancer 与不同固定 bag；这里的 FBL 排除优化器，HFU 含重算，不是 MFU。混合流上重排与序列切分组合有收益，较均匀的低分辨率流上某些多卡 bag 被通信反噬。表支持这一方向与失效条件，不单独识别 greedy、SP、拓扑各自的净收益，不采摘要倍率，不称长训质量、完整 step、端到端数据吞吐或任意互联已验证。混合 mask 非同质、通信或合适 bag 不成立时保留单卡落位、简单分桶或固定已验 SP。

### 2508.06447

[SlimInfer 精确 v1](https://arxiv.org/html/2508.06447v1#S4) §§4.1–4.3、§5.1–5.4 Tables 1/2/4、Figs.5/7，首批准入校准后标准审阅。前层保完整 prompt，之后在若干 attention 后以近期 query 对块内小单元的 Key 代表打分；未选 prompt hidden states 不再参加随后的计算，保留集传播到后层，生成 token 全保。另对有 CPU 备份的 prompt KV 管物理驻留：新候选与旧活动集高度重叠则沿用旧集，否则异步换入新增 KV，换出未备份旧块，并用后续 FFN/QKV 尝试掩盖复制。KV 可回读不表示被裁 hidden state 无损恢复；评分、打包、CPU 存储、传输及等待仍付费。

[§5 的对照与反例](https://arxiv.org/html/2508.06447v1#S5)：LLaMA-3.1-8B-Instruct/Qwen2.5-7B-Instruct 的 LongBench 质量在 H200 上测，时延在 RTX 4090 24GB；主时延图用 LLaMA 单序列、固定 16 个输出 token、同一段 LongBench 文本的长度截断，以 FlashAttention2 Full KV 及 MInference/FlexPrefill/LazyLLM 作参照。LazyLLM 同裁剪层但其 retention 策略不同，不能把整体差额全归一个组件；Table 4 的同方案 async on/off 才支持该条件下复制重叠的增益。§5.4 固定近似总稀疏度，裁得过早或过晚均可在个别任务掉分；Table 2 为 GPU prompt KV，不是总显存或总存储。短输入、质量/重叠不足时回全量或扩大保留集，不推断逐例无损、持续批处理或尾延迟。

### GLM-4.5V

[08-11 作者仓 News](https://github.com/zai-org/GLM-V/blob/main/README_zh.md)、[固定 BF16 模型卡](https://huggingface.co/zai-org/GLM-4.5V/blob/dcfb7bf54956979f976ac702314add8c02b884fd/README.md) 的 front matter/Introduction/Quick Start 与 [Hub API](https://huggingface.co/api/models/zai-org/GLM-4.5V/commits/main) 核同一 SHA `dcfb7bf54956979f976ac702314add8c02b884fd` 在 2025-08-11 14:55:36 UTC 的文档更新。该时间是提交记录，不冒充实际首个匿名下载时刻。作者记录基座为 GLM-4.5-Air-Base（卡片称 106B/12B active），当天正式交付为 VLM；同一资产可选 thinking 模式。核同 SHA 的 [chat template](https://huggingface.co/zai-org/GLM-4.5V/blob/dcfb7bf54956979f976ac702314add8c02b884fd/chat_template.jinja)，关闭选项改变用户/生成提示的序列化，不选择另一套权重。核到制品接口，没有下载权重、调用模型或测在线服务。

因实际发布改变可选资产和接口，定点核文档与模板的交付合同；没有同资产跨模式可比质量、时延或用量对照，不采作者榜单、训练配方、视觉收益归因或生产部署结论。仅报告，语境归 `MULTIMODAL-REPRESENTATION` Ch23；已有的模式选择概念不因当日落到这一模型而改写。上日上传与之后 arXiv 技术报告分别遵从各自证据，不用于本日机制或独立日期判断。

### 2508.05647

[精确 v1：Query-Aware Graph Neural Networks for Enhanced Retrieval-Augmented Generation](https://arxiv.org/abs/2508.05647v1)。v1 HTML 不可得，读 PDF §3、§5–7。每个 episode 建语义及相邻 chunk 多关系图，经 dense 候选再以 query-guided pooling/score fusion 重排；比基础 dense RAG 的 Recall@5，LPM/TED 复杂度切片与 HotpotQA 方向有收益。图构建、query scorer 和领域监督均付费；自建多跳题与分段/图结构耦合，不能把检索 recall 当端到端生成收益或证明强混合检索基线全面落后。保机制案例，不补写通用生产图栈。

### 2508.05650

[精确 v1：OmniBench-RAG: A Multi-Domain Evaluation Platform for Retrieval-Augmented Generation Tools](https://arxiv.org/abs/2508.05650v1)。[§II-C、§III Table I](https://arxiv.org/html/2508.05650v1#S3) 对 Qwen 同一批域内题比较 RAG 开关。数学准确率从 76.9% 降至 51.3%，效率代理 Transformation 为 1.1181；文化准确率从 51.1% 升至 68.2%，代理为 0.6403。该代理加权汇总响应耗时、GPU 显存与系统内存相对量，1 为比较基线，不是实测服务耗时或单独的加速比。题目由平台与 Wikipedia 等生成，检索语料主要是领域 arXiv 论文，不保证逐题配套；语料匹配对数学切片的解释只是作者假设，不能推断所有域的因果。仅报告这组准确率与开销代理反向的对照。

### 2508.05687

[精确 v1：Risk Analysis Techniques for Governed LLM-based Multi-Agent Systems](https://arxiv.org/abs/2508.05687v1)。v1 §1.4、§3、§4.1–4.3/Fig.7。治理边界限定可控制 Agent 配置和环境；区分级联、沟通与共同失效，以逐级暴露的证据修正部署判断，不把一次仿真授权为生产放行。原文是评估方法/提议，不是干预效果的对照实验，没有真实生产覆盖率保证。仅保解释框架和非操作性防御，不搬整份分类表或任何攻击过程。

### 2508.05748

[精确 v1：WebWatcher: Breaking New Frontiers of Vision-Language Deep Research Agent](https://arxiv.org/abs/2508.05748v1)。v1 §2–3、§4 Table 1/分析。先构造并过滤图文检索轨迹，SFT 后再做 RL；BrowseComp-VL 需要图像与文本共同提供线索。无检索、RAG 和 Agent 的差异为整个数据/工具/模型栈对比，不拆算单工具、SFT 或 RL 的净收益；在线网页与外部检索工具会漂移。有限文本/视觉检索评测案例，不宣称普适定位或成熟开放网络 Agent。

### 2508.05888

[精确 v1：Planning Agents on an Ego-Trip: Leveraging Hybrid Ego-Graph Ensembles for Improved Tool Retrieval in Enterprise Task Planning](https://arxiv.org/abs/2508.05888v1)。v1 §3.2–3.3、§4–6。语义/输入输出关系图从入口候选扩一跳；六类合成企业请求、k=10 比较 CompleteRecall，91.85% 对重排混合检索 89.26%。集合全召回不等选择顺序、调用成功或权限合法，图与任务数据的生成关系和维护成本限制外推。Ch78 已把工具发现的目标写成可组合的集合和角色，而非独立向量相似度。

### 2508.05898

[精确 v1：ETTA: Efficient Test-Time Adaptation for Vision-Language Models through Dynamic Embedding Updates](https://arxiv.org/abs/2508.05898v1)。v1 §3.3、§4.1–4.5。用递推更新原型/上下文代替只记高置信样本的逐件 cache，再由 prompt ensemble 输出混合分数；比较 CLIP 基线、TTA 和有限 cache，做 OOD 与十类 cross-domain 数据集切片。cache 大小有准确率代价，超参按域网格选；递推会折叠单条来源，不能直接证明流式变更的顺序稳健、租户隔离或可撤销。

### 2508.05905

[精确 v1：The Fourth State: Signed-Zero Ternary for Stable LLM Quantization (and More)](https://arxiv.org/abs/2508.05905v1)。v1 §2.2–2.5、§3、§5。固定阈值量化到三种数值，第四码字保留零区间原符号，分析比较 BT、随机舍入和签名零的反馈与出区间概率。理论条件下的相同数值前向，不是实物理码字与所有老 kernel 兼容；无 LLM 可比训练时间、质量或运行数据，不采倍率，也不把作者硬件兼容断言写入部署知识。

### 2508.05909

[精确 v1：Spectrum Projection Score: Aligning Retrieved Summaries with Reader Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2508.05909v1)。v1 §4.2–4.3、§5–6。把候选摘要通过 reader，利用倒数层 token 池化与 由 reader 的嵌入参数或隐藏表示导出的主子空间算匹配分，重采样/重排后才回答；读多 reader、多个 QA 对照和池化/层消融。评分要执行候选 reader 前向，另付生成和排序，分数不是事实支持概率；没有证据授权、通用跨层 OOD 可靠性或在线成本保证。

### 2508.05928

[精确 v1：Mitigating Think-Answer Mismatch in LLM Reasoning Through Noise-Aware Advantage Reweighting](https://arxiv.org/abs/2508.05928v1)。v1 §2.2–2.3、§3.1–3.3、§4 Table 1/RQ3。把正确答案与有效推理分开，按对称标签噪声模型对 group advantage 重加权；同设置实验用 MATH 难题，噪声注入只作受控反证，不等真实 verifier 噪声分布。跨模型表只有星号行保证同设置。需要书稿把噪声假设、组组成和权重扭曲连起来，不把论文假设值变成推荐默认。

### 2508.05954

[精确 v1：Bifrost-1: Bridging Multimodal LLMs and Diffusion Models with Patch-level CLIP Latents](https://arxiv.org/abs/2508.05954v1)。v1 §3.2–3.3、§5.1–5.4。复制 MLLM 的视觉生成分支预测 patch embedding，FLUX Latent ControlNet 消费它；与别的 bridge 在同 ImageNet 256 设置及同训练轮数比较。保理解路径不等融合系统无代价；多一份视觉分支和扩散解码，且不同 AR 解码序列长度会变慢，不由插入桥接推出普遍节训预算或零干扰。

### 2508.05995

[精确 v1：Optimizing Prompt Sequences using Monte Carlo Tree Search for LLM-Based Optimization](https://arxiv.org/abs/2508.05995v1)。v1 §3.1–3.5、§4 Tables。比较基于执行结果的树搜索、贪心替换与拒绝迭代等消融，对象是 100 个网络优化题。模型生成多次、使用更多 token 及执行预算，不能将相对 single-shot 结果归于树策略本身；只支持有可靠可执行目标的局部组合选择，不泛化到企业 Agent。

### 2508.06016

[精确 v1：Crisp Attention: Regularizing Transformers via Structured Sparsity](https://arxiv.org/abs/2508.06016v1)。v1 §3.2–3.4、§4.1–4.5，DistilBERT/SST-2，用相同自定义 attention 的 dense 模式作基线；Table 1 中 dense 为 90.62%，固定 80% 的 uniform_sparse 为 91.23%（+0.61 个百分点），目标 80% 的自适应 aggressive_sparse 为 91.59%（+0.97 个百分点）。Table 2 的 attention 部分 FLOPs 与整层理论 FLOPs 分账，均非实际内核计时。attention entropy 和验证损失支持但不能证明正则化解释；单数据/家族，无线上 kernel 性能、迁移或显著性保证。作为反例保留，不推广最佳稀疏率。

### 2508.06026

[精确 v1：Temporal Self-Rewarding Language Models: Decoupling Chosen-Rejected via Past-Future](https://arxiv.org/abs/2508.06026v1)。v1 Methodology、Experiments Tables 1–2、Limitations。固定早期 rejected，另用更新代筛 chosen；ablation 中 Past 条件贡献更清楚，Future 不是所有指标主因。AlpacaEval/Arena-Hard 使用 GPT-4o 裁判且参照与任务不同；需要已有 self-rewarding 能改善，否则后代并非有效 teacher。保版本化样本信号，不承诺减少整训练成本或对齐效果。

### 2508.06038

[精确 v1：Fourier-VLM: Compressing Vision Tokens in the Frequency Domain for Large Vision-Language Models](https://arxiv.org/abs/2508.06038v1)。v1 §4、§5 Table 1、§6.2。视觉格特征用 2D DCT/低通保留低频块，通过适配训练让 projector/模型消费新表示；LLaVA/Qwen 上按 retained tokens 和任务分表，4090 上估 FLOPs，A100 40GB 测 TTFT 和 KV。高频细节不能无条件丢弃，跨 evaluator protocol 不合并，不把性能看作训练无关或部署净收益。

### 2508.06041

[精确 v1：DP-LLM: Runtime Model Adaptation with Dynamic Layer-wise Precision Assignment](https://arxiv.org/abs/2508.06041v1)。v1 §3–5、§6.1–6.3。依赖可叠加的低比特表示；先由校准集局部误差分位数把目标平均位宽换成阈值，运行时误差代理另建：按层选输入范数回归或随机投影，部分路径的异步估计消费先前残差输出，不等当前输入误差已算完。C4/WikiText2 和解码任务比较的是多模型精度/时延折中；固定有效位宽的 torch.compile selector 开销不和 FP16 TPOT 拼成净加速。Ch49 按[窄 PRE](DP_LLM_PRE_20261123.md)及独立修正实写，已通过 [Hume 独立 POST](REVIEW_HUME.md#dp-llm-ch49-独立-post通过)。

### 2508.06082

[精确 v1：SwiftVideo: A Unified Framework for Few-Step Video Generation through Trajectory-Distribution Alignment](https://arxiv.org/abs/2508.06082v1)。v1 Method/Experiment 与 Ablation。连续时间 consistency 保 ODE 路径，分布对齐和基于偏好的轨迹校正随后补偿；§4 的 Wan2.1-FUN 1.3B、OpenVid-1M、832×480 / 61 帧是训练配置，Table 1 caption 的 FVD 用 64 帧，与 VBench-I2V 另计。蒸馏、判别器、偏好样本再付费用，榜单不能替代质量等效的端到端延迟和全部运动类型；仅支持受测轨迹与分布组合。

### 2508.06084

[精确 v1：AdaptInfer: Adaptive Token Pruning for Vision-Language Model Inference with Dynamical Text Guidance](https://arxiv.org/abs/2508.06084v1)。v1 Method §Observations/Adaptive Token Pruning、Experiments Tables 1/3。文本文本 attention 形成软权重后给视觉 token 打分，按离线观察的变化点安排剪枝；固定预算对比 FastV/ToMe/PDrop/SparseVLM，单 4090 LLaVA-1.5-7B 报每样本平均 CUDA latency，不是完整服务 TTFT。读取中间 attention 的成本和跟 fused attention 的兼容性要实测，平均准确率未证明所有细粒度样本可删。

### 2508.06096

[精确 v1：Bounding Distributional Shifts in World Modeling through Novelty Detection](https://arxiv.org/abs/2508.06096v1)。v1 §III-B/C、§IV-C Tables I–III。VAE 在同训练人群上拟合 latent，MPC/CEM 给预测偏离加重构代价；with/without 对照使用 FleX 五场景终态 Chamfer。加权过大反使目标信号被抹掉；重构误差非校准的支持集界，也不是 physical safety certificate。可交接受限代价反例，不能宣称消除 OOD。

### 2508.06105

[精确 v1：You Don't Need Pre-built Graphs for RAG: Retrieval Augmented Generation with Adaptive Reasoning Structures](https://arxiv.org/abs/2508.06105v1)。v1 Framework 与 Experiments Tables 1/4。LLM 给子问题和依赖，拓扑排程和 context pruning 限制累计材料；HotpotQA/2Wiki/MuSiQue 对照，离线建图成本与在线规划的成本不能混。生成 DAG 只是支持/执行顺序假设，能够拓扑排序不代表内容事实正确。Ch76 已要求依赖、删枝和原文证据共同保留。

### 2508.06111

[精确 v1：SKATE, a Scalable Tournament Eval: Weaker LLMs differentiate between stronger ones using verifiable challenges](https://arxiv.org/abs/2508.06111v1)。[§6 Fig.5](https://arxiv.org/html/2508.06111v1#S6) 把全题池 (a) 与只保留出题者自身 `p(correct) > 0.55` 的题池 (b) 分开。自偏好在改变题池构成后才更明显，Haiku 3.5 在 Fig.5(b) 过滤后无题，不能当成该模型有偏或无偏的一行结果，也不是所有题池的普遍偏差。§4、Figs.6–7 的 TrueSkill 对照仅支持该批代码输出题能区分受测强模型；出题、验题与重赛仍付费，可判分不等题池独立，更不证明跨域能力或安全。

### 2508.06133

[精确 v1：LLM Serving Optimization with Variable Prefill and Decode Lengths](https://arxiv.org/abs/2508.06133v1)。v1 §2–4、§7 Fig.8。Sorted-F 用完成与存储轨迹选 batch，常数比仅对论文精确定义的容量/尺度假设（输出长度已知）成立；推理模拟 LLaMA2-70B/2×A100，用 Vidur 拟合时间和 1600 对话 + 400 摘要混合长度。local swap 与 quantile greedy 有时间/解质量取舍，不能外推 P99 或真实到达。Ch56 已把未来峰值、剩余进度和预留与当下显存分开。

### 2508.06135

[精确 v1：Less is More: Selective Reflection for Compatible and Efficient Knowledge Distillation in Large Language Models](https://arxiv.org/abs/2508.06135v1)。v1 §3、§4 Tables 1–2。用 student 输出与目标差异给样本排序，删较不适配尾部并逐段添加较难样本；Dolly、XSum、IWSLT 与 GSM8K/MBPP 评估，数学/代码的增量更受答案小错影响。学生生成/打分本身要计费，训练样本数和轮数一起变化，不能从训练耗时宣称固定质量、同算力端到端节省。

### 2508.05835

[精确版本：NanoCodec: Towards High-Quality Ultra Fast Speech LLM Inference](https://arxiv.org/abs/2508.05835v1)。v1 §2.1–2.3、§3.1–3.2。固定训练/评价协议下对照 50/25/12.5/6.25 fps、码率和因果性，另外在 Koel-TTS/LibriTTS 检查生成，CER 用固定 ASR，另有 speaker similarity。不把 12.5 fps 等同 12.5 个码字/秒，也不把实验步数压缩直推时钟延迟；因果起帧、生成层与码字数均付费。跨列 eess 主类使用同窗 DOI 和提交上下界定位。

### 2508.06160

[精确版本：Fewer Denoising Steps or Cheaper Per-Step Inference: Towards Compute-Optimal Diffusion Model Deployment](https://arxiv.org/abs/2508.06160v1)。v1 §§2.2–2.5、3.1–3.4。早期低分辨率去噪、后期恢复并选择性缓存模块；SD1.5/PixArt 系比较减少 steps 与减少 per-step FLOPs，COCO 2014 上分别报 FID、CLIP Score、FLOPs/延迟。需要各模型校准分辨率切换与缓存，缓存命中也有内存占用；不同骨干需要不同日程，不许将算量曲线写成普适质量/延迟保证。

### 2508.06206

[精确版本：Affordance-R1: Reinforcement Learning for Generalizable Affordance Reasoning in Multimodal Large Language Model](https://arxiv.org/abs/2508.06206v1)。v1 §4、§5 Tables 3–4。Qwen2.5-VL-7B 输出推理与几何提示，SAM2-Large 接续分割；format、perception 与 recognition 分项，ReasonAff 源自 Instruct-Part，外部 UMD 做 zero-shot。gIoU/cIoU 和 P@50 是定位，不证明抓取/真实机器人闭环，不因通用化评价就改变安全包络。

### 2508.06225

[精确版本：Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution](https://arxiv.org/abs/2508.06225v1)。v1 §§3–5 Tables 3–4。阈值区间的正确率与覆盖率要分开读。[JudgeBench Table 4](https://arxiv.org/html/2508.06225v1#S5) 的 Fuser 未一致胜出；以各自 Self-Confidence 基线比较，DeepSeek-R1-0528 准确率 76.86%→68.57%、ECE 12.07→21.44，GPT-4o 准确率仍是 49.71%、ECE 39.25→44.07。括号差额不是相对加权投票的差额。融合器与投票策略成本和输入不同，不以局部胜负保证全局校准，不移植 TH-Score 或其阈值。Ch66 已将排序、概率校准、放行阈值和成本分开。

### 2508.06249

[精确版本：In-Training Defenses against Emergent Misalignment in Language Models](https://arxiv.org/abs/2508.06249v1)。v1 §§5–7，仅核防御结果/负面条件，不读用以制造失败的操作域。作者使用 Qwen2.5 两种规模，分别比较对安全基线约束和混入安全训练数据等防御。前者在部分偏离基线的良性任务抑制学习、另一良性任务并不明显；后者能保留任务学习却有一致性下降。不能以通算平均、单一安全分数或受控实验签发商用 API 安全；独立验安全、良性效用与连贯性。

### 2508.06259

[精确版本：SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259v1)。v1 Methodology、Experiments Tables 1/2/5。构造交替区域与文本轨迹，深度信息引导监督，再用区域匹配及答案训练；空间、细节、通用 VLM 分测，多基座比较和 Qwen2.5-VL-7B 消融。区域适配、深度估计与监督生成另付成本，视觉和答案分值不能证明推理因果或执行资格。

### 2508.06266

[精确版本：ADPro: a Test-time Adaptive Diffusion Policy for Robot Manipulation via Manifold and Initial Noise Constraints](https://arxiv.org/abs/2508.06266v1)。v1 §§3.3–3.5、4.2–4.5。约束来自手端和目标相对几何，先粗配准生成初始条件，再在有约束的子空间去噪；RLBench 三 seed、CALVIN 与有限真实任务分开，对比 diffusion baseline 并做两个分支消融。依赖可用目标几何/配准，超出传感覆盖或选错目标要回退，不能外推物理安全、长程策略或总环路 SLO。

### 2508.06328

[精确版本：M2IO-R1: An Efficient RL-Enhanced Reasoning Framework for Multimodal Retrieval Augmented Multimodal Generation](https://arxiv.org/abs/2508.06328v1)。v1 §3–4。检索候选和生成文本送到 3B Inserter-R1，比较规则插入、同基座 SFT inserter 和单次模型；MRAMG-Bench、M2RAG、FTII-Bench 使用相关性、顺序、位置等不同指标，同集合切分与 web-only 切分分开解读。多了一阶段、需检索质量和可用图，局部相关性不证明事实一致或纯 RL 因果收益。

### 2508.06361

[精确版本：Beyond Prompt-Induced Lies: Investigating LLM Deception on Benign Prompts](https://arxiv.org/abs/2508.06361v1)。v1 §3、§5。给 14 个模型用同批重述验证方向偏好与回答不一致随难度变化；按定义是两种可观测代理，简单回答不是内部 belief 真值。没有标注的隐藏目标可作为对照，困难下能力下降也产生相似模式；保可审计局限，不将指标命名当已实证自主欺骗。

### 2508.06412

[精确版本：Sample-efficient LLM Optimization with Reset Replay](https://arxiv.org/abs/2508.06412v1)。v1 §§3–5、Fig. 4/5。初始策略产生的样本混入 replay、训练中的周期参数 reset、preference/SFT 联合目标是三个组成，不是重置初始样本，也不能只用经验混合给整套增益归因。Fig. 5 的高复用负例限于所测 DPO 数学设置；Table 3 即使为 8K 样本，reward model／轮次等条件仍不一致。样本效率与更新步数、额外 reset / rollout 成本分开，不推广单一 replay 超参。

### 2508.06434

[精确版本：CLIPin: A Non-contrastive Plug-in to CLIP for Multimodal Semantic Alignment](https://arxiv.org/abs/2508.06434v1)。v1 Method、Experiments Tables 1–3。只用非医学通用 COCO/MUGE 切片比较 CLIP 和 plug-in；在线/目标分支、共享投影及消融，评估冻结表示的线性探测和 OOD 分类。额外双视图计算、共享表示关系不等跨所有分布更强；私有医疗切片不外推，也不改变当前项目领域边界。

### 2508.06467

[精确版本：LLM Unlearning using Gradient Ratio-Based Influence Estimation and Noise Injection](https://arxiv.org/abs/2508.06467v1)。v1 §§3–5，仅看良性 unlearning 方法及 TOFU/retain 对照。用 forget/retain 梯度比定位权重，比较定向更新和额外扰动的保留/遗忘结果；评价仍以访问输出代理观测，缺再学习、跨语言、未测探针或真正删除的证明。Ch72 已明确 unlearning release 的独立多域回归和可逆性门。

### 2508.06471

[精确版本：GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models](https://arxiv.org/abs/2508.06471v1)。v1 §§2.3、3.2、3.5、4.2，只处理关键机制。文章把初学/中训扩上下文与专家 RL、能力合并和通用 RL 分开；Fig.5 的难度课程与 Fig.6 单阶段 64K 对照支持作者内部配置下选择完整上下文训练，而总体榜单混入模型和评测设定。原 07-28 发布不重新计入，亦不以作者同报告中的 agent/safety 叙述给执行权限或生产指标。

### 2508.06482

[精确版本：Post-training for Efficient Communication via Convention Formation](https://arxiv.org/abs/2508.06482v1)。v1 §§3–7。电视脚本共指挖掘与偏好训练；文本指称游戏和 Doc2Dial 的重提任务单独评价，人类趋势参照只验证任务可测，不证明模型具有人式共同意图。裁判与任务要绑定，没验真实多 Agent 工具协议或故障恢复。

### 2508.06492

[精确版本：Effective Training Data Synthesis for Improving MLLM Chart Understanding](https://arxiv.org/abs/2508.06492v1)。v1 §§3.2–3.5、5 Tables 2/消融。后续子图依赖已生成数据，另扩样式、过滤图表后以 GPT-4o 用图/代码/数据生成 QA；不同 MLLM 用一致各自配置比较合成数据并在真实/合成图表切片验。不能将单个 FID 衡量理解、教师判断当事实标注或推广到通用图文预训练；仅纳入图表数据机制，不扩张科学应用范围。

### 2508.06494

[LightSwitch 精确 v1 §3.2](https://arxiv.org/html/2508.06494v1#S3.SS2)、§§4.2–4.4 Tables 1–4、§5。本窗总 CS New #417，经 Hume 具名提名后作者准入 2 + 1 + 2 = 5。固定分批限制跨视图交流，一次全视图注意力太贵；推理在每个去噪步重排数据并重取小批，组内才做多视图注意力，材料估计和重打光两段均执行。跨步潜状态可提供与不同视图交流的机会，不证明所有视图对必直接相见，亦不是对固定分批的受控提速。§4.2 用场景统一尺度与逐图各自尺度分开评价；§4.4 的 Table 4 比完整模型、去材料、单视图的受测 2D 结果，例如 PSNR 26.01、25.27、24.59，并未单独随机化“逐步重分组 vs 固定分组”。§4.3 的约 2 分钟是 8×RTX A6000 的受测 3D 配置，1 卡约 14 分钟；同一组结果不作跨硬件净速或线上保证。新视图另付 3DGS/渲染、两段扩散与重排，§5 不保证物理正确。

Books：`MULTIMODAL-GENERATIVE-PARADIGMS`（[Ch24 相机控制与几何消费者](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#相机控制从条件支持走向几何消费者)）。现有正文分开选择可读视图、生成一致性与几何验收；本作改变的是每步共组范围，但没有隔离其相对固定组的收益，暂仅报告工程案例，不把它写成必然覆盖所有视图或真实几何的常规设计。

### 2404.03353v3

[精确版本：Towards Pareto Optimal Throughput in Small Language Model Serving](https://arxiv.org/abs/2404.03353v3)。精确 v3 Fig.6/7 和 v2 同页必要比较：v2 Figure 6 图内实为 GPU Power Usage/Watts，v3 Figure 6 正确为 GPU Utilization%，Figure 7 承接功率。正文的同卡 A100、OPT 125M/1.3B/2.7B 可复制数量不变；功率、利用率、请求吞吐和 goodput 不相互替代，不作新机制或新跑分。

### 2502.16802v3

[精确版本：Topic Over Source: The Key to Effective Data Mixing for Language Models Pre-training](https://arxiv.org/abs/2502.16802v3)。[v2 §4 Table 2](https://arxiv.org/html/2502.16802v2#S4) 已有 RegMix 和 Temperature 的 domain/topic 同算法配对，其平均数与 v3 Table 1 对应行相同。v3 §§3.2–3.4、4.1 将既有对照扩至 PerfRe/DoReMi，并新增 3.3B/70B tokens 的 RegMix 放大试验，不是首次拆开分组轴和调配算法。1.3B/30B tokens、1024 context 的均值方向不代表各分项同向，例如 Temperature 的常识切片 45.47→44.96。保主题识别/分桶误差与受测范围，不证 topic 通用优越。

### 2506.01096v2

[精确版本：SuperRL: Reinforcement Learning with Supervision to Boost Language Model Reasoning](https://arxiv.org/abs/2506.01096v2)。v2 §3.3、§4.2/4.4 Tables 1/2/5；不重审原 06-03 核心。跨训练/测试 35 个组合中 24 胜、10 负、1 平，LIMO 难样本和 Hitab 表推理显露单一二值 gate 的不足；后者两阶段 SFT+RL 更好。控制在作者数据和底座设置，不能从一次成功就判断无需继续监督。

### 2508.05803

[精确版本：Human-like fleeting memory improves language learning but impairs reading time prediction in transformer language models](https://arxiv.org/abs/2508.05803v1)。v1 §§3–5。同六层 GPT-2 风格架构，只改变远位置的幂律记忆衰减；BabyLM 10M/100M、10 seeds、BLiMP 和阅读时预测。局部语法及验证 loss 改善，surprisal 对阅读时反退，不能把行为拟合当建模代理，无大模型或长上下文系统验证。

### 2508.05899

[精确版本：HOLODECK 2.0: Vision-Language-Guided 3D World Generation with Editing](https://arxiv.org/abs/2508.05899v1)。v1 Scene Generation/Editing 与 Evaluation。对象级制品后求解空间约束，加入实体时重新计算约束；隔离生成模块做 60 对布局比较，另人评和 CLIP 语义。空间相容不等动力学或物理安全，不把可编辑场景归为 action-conditioned world model；未请求混元来源。

### 2508.06009

[精确版本：MathReal: We Keep It Real! A Real Scene Benchmark for Evaluating Math Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2508.06009v1)。v1 Table 1、Experiment Setup、Fig.5。2,000 道题中，1,255 道有同题实拍/干净图配对，745 道仅有实拍；Fig.5 实际比较从 testmini 选出的 175 道配对题，不是随机分配图像干扰，也不是全量 1,255 对的效果。六种输入条件另分原图直接解、原图一步完成识别和解题、原图加模型产出题干（再可加模型图形描述）、原图加人工真值题干（再可加人工图形描述）。这些切片帮助区分文字识别、图形理解和答题，下游判分仍依赖单位与符号规则，不把差距单独归因于推理。

### 2508.06033

[精确版本：InstantEdit: Text-Guided Few-Step Image Editing with Piecewise Rectified Flow](https://arxiv.org/abs/2508.06033v1)。v1 §§4–5。以 SD1.5 蒸馏的 PeRFlow 分段反演并注入，再加独立 prompt guidance 与结构条件；PIE 对照 ReNoise/InfEdit/TurboEdit，区分一致性和指令遵循。额外反演、保存与 ControlNet 仍付费，少步不等全链路净加速。

### 2508.06044

[精确版本：NEP: Autoregressive Image Editing via Next Editing Token Prediction](https://arxiv.org/abs/2508.06044v1)。v1 §§2–3、6。LlamaGen-XL 775M 增位置编码、随机生成顺序；保留非编辑 token，仅局部生成或反复 refinement。MagicBrush/Emu Edit 衡量修改和保持，多轮成本不为零；作者仍依赖用户 mask，不能推广到自动找准编辑区。

### 2508.06047

[精确版本：ArchXBench: A Complex Digital Systems Benchmark Suite for LLM Driven RTL Synthesis](https://arxiv.org/abs/2508.06047v1)。仅核 [v1 §IV 评价协议](https://arxiv.org/html/2508.06047v1#S4)：非 Agent 式提示下按 pass@5 计，至少一个样本须过全部判据。除语法与 testbench 功能仿真外，还查是否符合指定架构；功能正确但以迭代结构替代指定流水线，仍判架构不符。架构符合不等时序收敛、面积达标或流水线吞吐量已验，也不验证形式等效或生产资格；未读无关实现、未运行 RTL。

### 2508.06124

[精确版本：AURA: Affordance-Understanding and Risk-aware Alignment Technique for Large Language Models](https://arxiv.org/abs/2508.06124v1)。v1 Evaluation、Results、Error Analysis/Ablation 的防御结果。平衡/不平衡数据测试逐步评分；连贯性单项不能保证安全，联合才有作者报告的折中。分类错误、覆盖与额外算力限制采用；不记录违规样本、规避细节或泛化放行。

### 2508.06142

[精确版本：SDEval: Safety Dynamic Evaluation for Multimodal Large Language Models](https://arxiv.org/abs/2508.06142v1)。v1 §§4–5 Tables 3–4 防御评估结果。MLLMGuard/VLSBench 及 MMVet/MMBench 报分布变化后的安全/能力指标，需绑定输入族和评分器。结果不能证明一定出现数据泄漏或泛化安全；不描述生成不安全样本的方法、参数或复现步骤。

### 2508.06178

[精确版本：Comparing Knowledge Injection Methods for LLMs in a Low-Resource Regime](https://arxiv.org/abs/2508.06178v1)。v1 §§III–IV Figs.1–3，TiEBe 2023–24 事件、七个控制数据集。比较继续训练、改写扩增和检索注入；文本多样性与更新量共同变化，RAG 控制集表现受召回和提示影响，不是参数遗忘证据或无污染证明。

### 2502.09891v3

[精确版本：ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](https://arxiv.org/abs/2502.09891v3)。仅比较 v2/v3 相关摘要：知识图分层索引核心题摘仍在，作者删除已用于领域 QA 的一句话；无生产评测或正式退出公告，调整证据权限，不推断实际下线，也不重审完整机制。

### llama

[官方发布](https://github.com/ggml-org/llama.cpp/releases/tag/b6134)。精确发布和必要差分见下一节；不能以源码修复声称已在设备构建、通过故障回归或兼容所有制品。

## llama.cpp 精确变更与 Books 意见

| UTC / 原件 | 所见差分与边界 | 单项 Books 意见 |
| --- | --- | --- |
| 09:52:11 [b6124](https://github.com/ggml-org/llama.cpp/releases/tag/b6124) | 只保 KleidiAI 修正的发布事实，不采实现或故障条件。 | 不写 Books。 |
| 10:16:23 [b6128](https://github.com/ggml-org/llama.cpp/releases/tag/b6128) | Release 说明是 debug 日志。 | 代表排除，不评分。 |
| 11:28:32 [b6129](https://github.com/ggml-org/llama.cpp/releases/tag/b6129) / [#15226](https://github.com/ggml-org/llama.cpp/pull/15226/files) | Hume 静态核验最终通配遍历物理 stream；指定 seq 查自身映射，位置过滤仍在，仅在释放点早于该 stream 原搜索起点时前移。 | [Ch45 生命周期](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期)已有分责，仅报告，不推物理释放或并发。 |
| 13:06:52 [b6131](https://github.com/ggml-org/llama.cpp/releases/tag/b6131) / [#15238](https://github.com/ggml-org/llama.cpp/pull/15238/files) | Hume 静态核验 HTTP 未传值沿用配置；合法请求值覆盖本次响应投影，流式兼容路径消费同一有效值。不改变模型生成策略。 | Ch42 版本接口事实，仅报告；未核 UI、其它分支或设备。 |
| 14:42:03 [b6132](https://github.com/ggml-org/llama.cpp/releases/tag/b6132) | 只保原发布记录的 gpt-oss 模板兼容修复，不采实现层。 | 不写 Books。 |
| 15:25:43 [b6134](https://github.com/ggml-org/llama.cpp/releases/tag/b6134) | 只保 CANN 相关更新的发布事实，不采支持条件或设备结果。 | 不写 Books。 |
| 15:30:41 [b6133](https://github.com/ggml-org/llama.cpp/releases/tag/b6133) | 只保 MiniCPM-V 相关制品更新的发布事实，不采转换/加载规则或兼容保证。 | 不写 Books。 |

### llama.cpp 本地原件交接

[Hume 已独立读回下列两份官方邮件补丁与 Release HTML](REVIEW_HUME.md#llamacpp-两份本地补丁有限静态证据通过)，核对 SHA、发布日期与合入锚。先前两处 Files Internal Error 的访问记录不变；此轮未重发、不绕过验证、不回扫其它版本。交接指纹只用于定位已审的两处，不扩到其它 hunk 或设备。

| 发布锚 / 文件 | 可复核指纹与读口 |
| --- | --- |
| b6129 11:28:32Z，Release 指向合入 `228f724d9ce6c56e8cec75bfdabab4dd013def7f` 并列 #15226 及续改描述；本地 `/tmp/daily-20250812/b6129.html` | `/tmp/daily-20250812/pr-15226.patch`，4340 bytes，SHA-256 `d2ebb5315d01a10d773fcda94042088499e20c14cc4b55f1138d4664f09b57bf`。补丁序列为 `162c2e6b…`、`b2b03356…`，二者不是 release commit；只核 `src/llama-kv-cache-unified.cpp` 约 patch L11/L102 的 `seq_rm` 前后 hunk。 |
| b6131 13:06:52Z，Release 指向合入 `53d0a1265826f40c5dbc01d06aeab9e14fcbd69b` 并列 #15238；本地 `/tmp/daily-20250812/b6131.html` | `/tmp/daily-20250812/pr-15238.patch`，4234519 bytes，SHA-256 `f4831b97c617458a33ef65dcb6b73735ac29da7d7d42011a164a50a79ff14391`。序列头 `abd59593…` 非 release commit；只核 `common/chat.cpp` 格式解析及约 patch L63201 的 `tools/server/server.cpp` 有效值与 streaming hunk，不需读生成 UI。 |

两处静态片段按已复核边界仅报告。其它版本只保发布事实，不以作者早期阅读替独立实现审查。若出现具明确影响的后续回归，仅定点核其固定原件，不为本窗重新运行或重扫其它版本。

## 其余 Books 交接

以下是实际对照后的处置，与日报 §3–4 一致，不是后续泛化写入队列。只有 DP-LLM 已整合，且实际 POST 已通过；GLM-4.5V 仍只记当日交付。

| 材料 | 现有主张与位置 | 窄差额、回退和重开条件 |
| --- | --- | --- |
| [KnapFormer](#250806001) | `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)已有有界 pool/SP、校准、样本重排及双向通信。 | 已有覆盖；固定 compute bag 是有限配置案例，不升为新主线。 |
| [SlimInfer](#250806447) | [Ch43 Hybrid Block](../../../../../books/part-05-inference-system/43-prefill.md#hybrid-block让稀疏决策穿过后续算子)已分候选与驻留。 | 仅报告活动块变化决定旧读集复用还是换入换出，不由单 4090 外推。 |
| [Topic Over Source v3](#250216802v3) | [Ch27](../../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测)已有目标、optimizer 和切片对照。 | 仅报告 v3 扩既有双轴条件，不推统一 topic。 |
| [SuperRL v2](#250601096v2) | [Ch33](../../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-不等于每个样本都可学习)已管 verifier 与训练资格。 | 仅报告一次答对不够的受测门控反例，不立监督退出通则。 |
| [Noise-aware Advantage](#250805928) | [Ch33 组内耦合](../../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值)已有共享基线与组内影响。 | 仅报告受控对称翻转反例，不设生产噪声率或权重矫正规则。 |
| [DP-LLM](#250806041) | `INFER-TENSORRT-LLM` [Ch49 多精度视图](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#多精度视图共享存储不共享自动验收资格)。 | 已整合整层选档、离线阈值、父权重驻留及 selector 全费。不把固定有效位宽的增量与 FP16 对照拼账。[Hume 独立 POST 通过](REVIEW_HUME.md#dp-llm-ch49-独立-post通过)。 |
| [World-model Novelty](#250806096) | [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout-只有经过校准才能进入控制)已有动力学 OOD、短 horizon 与状态代理。 | 仅报告重构误差代价及仿真反侧，无新增稳健控制不变量。 |
| [In-Training Defenses](#250806249) | [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md#fine-tuning-safety-repair-需要定位-update-signal而非只看领域标签)已有安全、良性效用与误拒分责。 | 仅报告原台架局部连贯度与安全/效用分离，不取诱因或防护保证。 |
| [Reset Replay](#250806412) | [Ch33 replay](../../../../../books/part-04-training-system/33-grpo.md#replay-是成本与分布的共同选择不是越新越好)已有通用复用成本。 | 仅报告三组成与受测高复用反侧，不由同样本量推等预算净益。 |
