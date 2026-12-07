# Daily Research — 2025-02-06

**规范：** V3
**窗口：** 2025-02-05 ～ 2025-02-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:37:29+08:00

## 1. 结论

本窗最值得保留的不是把“并行”再加一层，而是明确**哪些状态可以近似或临时复制，哪些状态仍拥有更新与提交权**。Hecate 保持 MoE 权重和优化器的持久归属，只按本轮负载短暂物化专家副本；EasySpec 并行的是同一 token 的草稿 Attention 层，target 仍按原规则验证，接受过的草稿 token 也不能让对应近似 KV 入账。两点分别写入 Ch36、Ch48，已核实际文本。

从同期 arXiv 全 cs 的 535 条 New/Cross 公告中做约定主题筛查、去重及首公开核对，最终入选并审阅 **22 个家族**（7 项深入、15 项标准），不是把 535 条都当作候选或逐篇审核。多模态输入还呈现三条不同费用路径：不搬动大的视觉 KV、部分修订后跨请求复用视觉 KV，以及机器人相邻帧按动作需求重算。它们分别依赖数据形状、误差预算和环境反馈，不是同一种“KV 加速”。无本次复现实验、生产 SLO 或泛化安全结论。独立复核通过；不可恢复的来源范围见 §5。

## 2. 来源覆盖

具体查询、日期边界与代表性排除见[来源与筛选记录](../_sources/daily-20250206/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)目标日模型/Agent 发布查漏，读 [Deep Research](https://openai.com/index/introducing-deep-research/) 02-05 更新 | 已检查 | 具名更新为 Pro 地域扩围，无新增模型机制；不据现站断言无遗漏 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [Claude API 发布史](https://platform.claude.com/docs/en/release-notes/overview#january-31-2025)近窗段，定点核 [02-03 Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)的发布边界 | 已检查 | 防护事件不搬日；未定位本窗新正文，现站不是历史逐日封存 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)和 [Google Research](https://research.google/pubs/)主题补查；[Gemini 2.0 发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)有时区原字段落北京 02-06；入选原文逐项据 arXiv | 已检查 | 开发者页日期级字段非更早证据；指定单一家族依用户暂停，不扩大至其他 Google 材料 |
| SRC-META-AI | [Meta / FAIR](https://ai.meta.com/research/)的开放模型、架构、训练，具名核 [Llama/Shuka 案例](https://ai.meta.com/blog/sarvam-india-audio-language-model-llama/)和 [作者模型元数据](https://huggingface.co/api/models/sarvamai/shuka_v1) | 已检查 | 02-05 回顾不重新定义模型首发，不用该案例推断所有 FAIR 研究覆盖 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/)与 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/)近窗发布定位 | 已检查 | 官博原发布在 1 月下旬；补检的 GitHub 时间窗查询返回 403，不作仓库零更新断言 |
| SRC-DEEPSEEK | [API 官方历史](https://api-docs.deepseek.com/updates/)中 R1 01-20 至 V3 03-24 及 [Janus 项目](https://github.com/deepseek-ai/Janus#news)目标期，核模型和接口 | 已检查 | GitHub 时间窗查询 403；已查发布史未定位本窗新增 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)查 02-17 之前，定点核 [Kimi k1.5](https://github.com/MoonshotAI/Kimi-k1.5)项目的模型发布 | 已检查 | 平台现有归档不覆盖所有当时入口；GitHub 时间窗查询 403，不报零提交 |
| SRC-TENCENT-HUNYUAN | 依用户要求停查整源，不访问、重试或取镜像 | 受阻 | 本窗终态保留；不宣称无事件 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)仅取到 2025-12-09 之后的起始内容；以 [发布史](https://docs.z.ai/release-notes/new-released)与 [里程碑](https://www.zhipuai.cn/en/about)作 GLM/AutoGLM 定点替代 | 受阻 | 目标日 Research 目录未恢复，GitHub 补检 403；不能从已查切片推完整覆盖 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)目标期模型、推理、后训练、Agent；核 CTRL、BFS-Prover、Shot2Story 各正文时间 | 已检查 | CTRL / BFS-Prover 首版 arXiv 分别在 02-07 / 02-06，Shot2Story 更早；目录标签不等收入本窗 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 项目](https://github.com/PaddlePaddle/ERNIE/releases)和 [官方一季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)从比邻发布定点核 4.5/X1 | 已检查 | 4.5/X1 为 3 月发布，目标限题未定位新增；补检仓库接口 403 |
| SRC-XIAOMI-MIMO | [MiMo 官方](https://mimo.xiaomi.com/)与 [作者项目](https://github.com/XiaomiMiMo/MiMo)可见首批项目为 4 月 | 不适用 | 目标窗口该研究入口尚未建立，不外推到其他小米研究 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英](https://www.minimax.io/blog)研究、[Agent 技术博客](https://agent.minimax.io/docs/techblog)及 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15、[Image-01](https://www.minimax.io/news/image-01) 02-28 | 已检查 | 候选期官方发布线未定位新机制；GitHub 附带补检 403 |
| SRC-ARXIV | [同期 cs/recent](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0) Wed, 5 Feb；New/Cross 535 条，编号 891–1425，仅 12 类主题切片及标题补检，读完整相关题摘、核精确 v1 | 受阻 | 本窗 New/Cross 主题发现与候选证据已处理；Replacements 当日目录未恢复，§5 单列 |

未发生需要展开到整批会议、框架 release 或 benchmark suite 的触发。Shot2Story 仅查此家族早稿与既有作者发布，不从 ICLR 清单生成候选。未检查每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hecate: Unlocking Efficient Sparse Model Training via Fully Sharded Sparse Data Parallelism](https://arxiv.org/html/2502.02581v1) | 2025-02-05 | 负载重排可改临时物化而不逐步迁移优化器状态；3+3+2 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) |
| [EasySpec: Layer-Parallel Speculative Decoding for Efficient Multi-GPU Utilization](https://arxiv.org/html/2502.02493v1) | 2025-02-05 | 草稿同组 Attention 层并行，验后单独重算草稿 KV；3+2+2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [LV-XAttn: Distributed Cross-Attention for Long Visual Inputs in Multimodal Large Language Models](https://arxiv.org/html/2502.02406v1) | 2025-02-05 | 大视觉 KV 就地，流动的是文本 Q、局部结果及归一化统计；3+2+2 = 7 | 深入完成 | 仅报告：Q 与 KV 尺寸高度不对称的多模态训练对照 |
| [MPIC: Position-Independent Multimodal Context Caching System for Efficient MLLM Serving](https://arxiv.org/html/2502.01960v1) | 2025-02-05 | 文件级非前缀状态须同时解决上下文有效性和分层载入；2+3+2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) |
| [Can LLMs Maintain Fundamental Abilities under KV Cache Compression?](https://arxiv.org/html/2502.01941v1) | 2025-02-05 | 压缩评价从平均分转到任务/少样本提示依赖分层；2+2+3 = 7 | 深入完成 | 仅报告：所测模型与任务的分项反例，不引入统一配额 |
| [Sparse VideoGen: Accelerating Video Diffusion Transformers with Spatial-Temporal Sparsity](https://arxiv.org/html/2502.01776v1) | 2025-02-05 | 从 head 的时/空模式到可被 GPU 消费的连续布局；3+2+2 = 7 | 深入完成 | 仅报告：限定非停查来源的模型与作者对照，未建立通用 head 语义 |
| [Evaluation of Large Language Models via Coupled Token Generation](https://arxiv.org/html/2502.01754v1) | 2025-02-05 | 改变生成的联合抽样可能保持单项均值，却改变两两胜率的估计对象；3+2+2 = 7 | 深入完成 | 仅报告：固定 Gumbel 耦合的估计协议，不替换生产评价配置 |
| [QLASS: Boosting Language Agent Inference via Q-Guided Stepwise Search](https://arxiv.org/html/2502.02584v1) | 2025-02-05 | 用离线探索树的步级价值训练在线候选评分；2+2+2 = 6 | 标准完成 | 仅报告：终局奖励可取得的交互任务 |
| [Calibrated Multi-Preference Optimization for Aligning Diffusion Models](https://arxiv.org/html/2502.02588v1) | 2025-02-05 | 不可直加的奖励用基线胜率对齐尺度再保留多目标前沿；2+2+2 = 6 | 标准完成 | 仅报告：受参考生成器和奖励代理限制 |
| [Analyzing Similarity Metrics for Data Selection for Language Model Pretraining](https://arxiv.org/html/2502.02494v1) | 2025-02-05 | 训练数据的相似度须以预训练 loss 及固定预算训练验证，不继承检索排序；2+2+2 = 6 | 标准完成 | 仅报告：The Pile 与特定算力预算对照 |
| [Distributional Diffusion Models with Scoring Rules](https://arxiv.org/html/2502.02483v1) | 2025-02-05 | 用分布打分拟合去噪后验，允许更粗的反向跳步；2+2+2 = 6 | 标准完成 | 仅报告：有限扩散实验和训练/步长取舍 |
| [SAISA: Towards Multimodal Large Language Models with Both Training and Inference Efficiency](https://arxiv.org/html/2502.02458v1) | 2025-02-05 | 把视觉信号接到 Attention 输入而不是整条语言残差流；2+2+2 = 6 | 标准完成 | 仅报告：所测视觉编码器、LLM 和监督配方 |
| [Lower Bounds for Chain-of-Thought Reasoning in Hard-Attention Transformers](https://arxiv.org/html/2502.02393v1) | 2025-02-05 | 给固定架构 UHAT 的算法任务 CoT 步数下界；2+1+3 = 6 | 标准完成 | 仅报告：不能把受限最坏情况迁移成商用模型预算 |
| [VLA-Cache: Towards Efficient Vision-Language-Action Model via Adaptive Token Caching in Robotic Manipulation](https://arxiv.org/html/2502.02175v1) | 2025-02-05 | 相邻帧的稳定 patch 可以复用，但动作相关 token 仍需重算；2+2+2 = 6 | 标准完成 | 仅报告：有限台面操作、仿真与控制环条件 |
| [M2R2: Mixture of Multi-Rate Residuals for Efficient Transformer Inference](https://arxiv.org/html/2502.02040v1) | 2025-02-05 | 早退出可训练较快的残差变化路径，而不只从更浅层读取；2+2+2 = 6 | 标准完成 | 仅报告：需训练 adapter，不能替换原模型分布 |
| [CITER: Collaborative Inference for Efficient Large Language Model Decoding with Token-Level Routing](https://arxiv.org/html/2502.01976v1) | 2025-02-05 | token 路由以未来质量与 FLOPs 联合决策，不等标准推测验证；2+2+2 = 6 | 标准完成 | 仅报告：精度–计算代理，不是尾延迟测量 |
| [Token Cleaning: Fine-Grained Data Selection for LLM Supervised Fine-Tuning](https://arxiv.org/html/2502.01968v1) | 2025-02-05 | 用参考更新信号挑 loss token，不等删去输入上下文；2+1+2 = 5 | 标准完成 | 仅报告：评分参考模型和数据依赖 |
| [Agentic Bug Reproduction for Effective Automated Program Repair at Google](https://arxiv.org/html/2502.01821v1) | 2025-02-05 | 用候选回归测试集合为普通缺陷修复排序，测试通过不等修复正确；2+2+2 = 6 | 标准完成 | 仅报告：私有软件质量评估，不研究漏洞复现或攻击流程 |
| [QLESS: A Quantized Approach for Data Valuation and Selection in Large Language Model Fine-Tuning](https://arxiv.org/html/2502.01703v1) | 2025-02-05 | 量化的是作选样索引的梯度投影，而不是模型或训练梯度；2+1+2 = 5 | 标准完成 | 仅报告：成本账的局部存储方案 |
| [Refining Alignment Framework for Diffusion Models with Intermediate-Step Preference Ranking](https://arxiv.org/html/2502.01667v1) | 2025-02-05 | 不把终态偏好原样贴给所有有噪步骤，重新评估中间步；2+1+2 = 5 | 标准完成 | 仅报告：小范围 SD1.5 后训练 |
| [Speculative Ensemble: Fast Large Language Model Ensemble via Speculation](https://arxiv.org/html/2502.01662v1) | 2025-02-05 | verifier 目标可设为明确的 ensemble law，与成员或便宜仲裁不同；2+2+2 = 6 | 标准完成 | 仅报告：受限的同词表和成本假设 |
| [Longer Attention Span: Increasing Transformer Context Length with Sparse Graph Processing Techniques](https://arxiv.org/html/2502.01659v1) | 2025-02-05 | 将已给定的 mask 变成实际边遍历，区分规则与不规则布局执行价；2+2+2 = 6 | 标准完成 | 仅报告：稀疏算子基准，未验模型质量 |

## 4. 证据与知识整合

### [Hecate: Unlocking Efficient Sparse Model Training via Fully Sharded Sparse Data Parallelism](https://arxiv.org/html/2502.02581v1)

首版 §3.1–3.2、Fig.5、§4.2–4.4：以专家为原子将权重和优化器状态分配给唯一持久分片；SparseAllGather 的后态只新增所选权重副本，前向后释放，反向重取，SparseReduceScatter 将梯度送回持久分片。持久层位可低频重分片：跨层的设备总存量相近不要求每层均分。临时位置由历史负载估计、可重叠时长和拓扑约束决定；拿到本轮 router 输出后，仅当收益覆盖附加通信才校准。改变的是执行位置与时点，不是 token 的语义路由。

§5.1–5.3/Fig.11–13 比较静态 EP、FasterMoE、SmartMoE/FlexMoE 等，测试两个集群上的稀疏 GPT/BERT 训练配置（Top-2）；拆出 All-to-All、重排与峰值状态存量。充分显存配置的参数显存还会增加，activation 未计入该存量对照；训练 step 速度不证收敛等价，通信也非免费。Ch36 的动态 spill 保留原有快路径；新增“持久权威 + 预计划短寿副本”及回退静态 EP 的边界。当前页后改名 Themis，不倒用其新数字。

### [EasySpec: Layer-Parallel Speculative Decoding for Efficient Multi-GPU Utilization](https://arxiv.org/html/2502.02493v1)

首版 §3/Alg.2/Fig.3：在同一组 Attention 层里用较早的同一个 hidden state 作输入以解除其中的层依赖，MLP 与残差仍顺序；这种提案只降低草稿费用。理论 target 保真要把**实际 fuzzy 提案分布**放进接受率和拒绝残余修正，不使用未近似的小模型概率。每轮的全部 fuzzy KV（含已接受 token）作废；将本轮已接受 token 和 verifier 额外发出的 bonus token 拼接，用草稿自身的一次 token 并行前向补齐精确草稿状态，和 target cache 分开。

§4.1–4.4/Tables 1–3 把常规 TP 的目标大模型与 TP=1 的小草稿区分，再计起草、校准及验证；受测 Llama/Qwen 与温度 0/0.8 的分组可减少草稿时间，但部分设置草稿接受率下降。接受率不是答案准确率或系统吞吐，也不是任意并发/精度下的同分布检验。Ch48 先介绍传统独立 drafter 与 EAGLE，再引入这一层间并行分支；保留串行 drafter/target-only，并计重算、通信、候选树和接受率。没有复核代码或重做随机分布检验。

### [LV-XAttn: Distributed Cross-Attention for Long Visual Inputs in Multimodal Large Language Models](https://arxiv.org/html/2502.02406v1)

首版 §3.1/Alg.1/Fig.3：不复制大视觉 K/V；文本 Q、局部 attention 输出及行级 softmax 统计沿环移动，每一站用本地 KV 算贡献再重标化合并，算子数学上仍是完整 cross-attention；不是少看视频帧。§3.2 重算 activation 是另一条内存取舍。§4.1–4.4/Tables 3–5 比较同样开启重算的 Ring Attention；batch 1 的 A100 80GB 集群上，mPLUG-Owl3 的整步改善大于 OpenFlamingo，A30 更大的局部加速也未兑现为更大的整步收益。受文本 Q 变长、普通 self-attention 占比及拓扑限制；不同精度、SLO 或并发需另验。训练通信章已有驻留对象和逐行归一化的通用取舍，此处保多模态形状的具体反侧，不再新开章节。

### [MPIC: Position-Independent Multimodal Context Caching System for Efficient MLLM Serving](https://arxiv.org/html/2502.01960v1)

首版 §3.2–3.3 的 prefix 与全复用不是等价基线：单图预计算 cache 遇到图文次序变化会失去原位置/上下文关系。§4–5 将命中态按文件身份与设备层级查找，把载入与未命中计算并行，然后选择受上下文影响较大的 token 重新计算，非前缀 cache 只是可修订的工作状态。§6.1–6.3/Fig.9–10 在 MMDU 与 SparklesEval 做多图多轮测试；MPIC-32 降低 TTFT，但相对 prefix caching 也存在评分损失，不能用摘要的近无损概括每个切片。代理评分不等人评，换图文分布、cache hit、I/O 或多租户须另验。Ch45 已分离精确 prefix identity、位置对齐、上下文依赖修正和全量回退，故不重复写算法名。

### [Can LLMs Maintain Fundamental Abilities under KV Cache Compression?](https://arxiv.org/html/2502.01941v1)

首版 §4.1–4.2/Figs.3、4、7 用相同一组压缩器/保留率扫描 MMLU、CommonsenseQA、GSM8K、HumanEval，另设防御评测轴；比只测检索或汇总均分更容易暴露能力差异。50-shot GSM8K 强依赖完整示范时，块级保留比逐 token 丢弃更稳，但不同任务会换序，不能外推任何“保留率 40% 安全线”。§5 的 ShotKV 按完整 shot 聚合 prefill 分数、另管 decode 预算；长文与文档 QA 对照不代表模型给出相同推理轨迹，不覆盖任意长输出或现网负载。不采用用于绕过安全的内容，也不以防御评测的局部结果给出安全背书。

### [Sparse VideoGen: Accelerating Video Diffusion Transformers with Spatial-Temporal Sparsity](https://arxiv.org/html/2502.01776v1)

首版署名单位为 UC Berkeley、MIT、NVIDIA、清华，不是停查机构的材料。§3–4 区分帧内空间局部和同位置跨帧局部，并让少量查询在线判定每个 head 用何种掩码；改变布局把跨帧等距 stride 变为连续块，才使 Tensor Core 可消费。重排在固定掩码下保持算子语义，不代表掩码截断的结果等于完整 attention。仅取非停查范围的 CogVideoX-v1.5 对照：§5/Tables 1–2 在 H100 80GB / CUDA 12.4 对 FlashAttention-2 基线报告生成时间和 PSNR、SSIM、LPIPS；性能改善同时包含稀疏 kernel、重排和其他算子优化，不能全归给掩码。校准、重排与自适应误分都收费，快速运动/物体的新位置或质量代理失效时保完整 attention；未复现代码或采用其他模型结果。

### [Evaluation of Large Language Models via Coupled Token Generation](https://arxiv.org/html/2502.01754v1)

首版 §2–4、附录 B：令两模型共享每步 token 级 Gumbel 噪声，保持各自边缘分布，改变同一提示两份输出的联合分布。对各自评分的均值差，期望不变，若配对引入正协方差则降方差；证明中的单 token、二元或足够相似条件不可省略。胜率是对两输出的非线性比较，耦合可能改变胜率和三模型排序，即使样本无限也无法拿另一协议替代。§5 的 MMLU 和 Arena prompt + LLM judge 各支持其测量设计，后者不是人类真实偏好，不能宣称配对排名更“真实”；各模型词表、采样配置和输出条件需固定。独立抽样看实际独立产品调用，耦合是另一条成对诊断，不改线上发布评估。

### [QLASS: Boosting Language Agent Inference via Q-Guided Stepwise Search](https://arxiv.org/html/2502.02584v1)

首版 §4.2–4.4 用环境交互探索树和末端反馈构造步级 Q 值，再用 QNet 为策略生成的动作候选计未来回报。§5.1–5.3/Table 5/Fig.4 在 WebShop、ALFWorld 等受控任务比较结局奖励、平均子树奖励和估计 Q；同预算结果支持这份长程指导，而不是证明 Q 能准确预测分布外动作。克隆、探索、标注与每步评分都要付费；不提供现实权限、可信执行或停止保证。

### [Calibrated Multi-Preference Optimization for Aligning Diffusion Models](https://arxiv.org/html/2502.02588v1)

首版 §4.2–4.4 用基准生成器样本的相对胜率校准异量纲 reward，优先从不被支配的多目标边界选对，再拟合奖励差；不是先把三种未经校准的原始数直接求和。§5.1–5.3 用 SDXL、SD3-M、DiffusionDB，并与 DPO、IPO、校准后求和和 model soup 比较，GenEval/T2I-Compbench 给所测的成分增量。训练池需为原提示多次采图并逐代理评价；代理一致与人的偏好、未覆盖目标之间仍有差距。

### [Analyzing Similarity Metrics for Data Selection for Language Model Pretraining](https://arxiv.org/html/2502.02494v1)

首版 §3 将“像”定义为可由邻居推断的预训练 loss（簇内方差）、来源区分度和用同一多样化选样程序的下游训练效果；三者不是一项评价。§4.1–4.5 用 The Pile、1.7B / 200B token 预训练，比较 USE、Gecko、BERT 和小型同域 LM 的 token 均值与输出表征；一些简单表征比检索专用嵌入更适于 loss 分组和后续选样。换语料、PCA 维度或数据预算，聚类表现可以变；关键是 train-loss/预算回归，非否定检索表征或以 loss 代理直接判数据价值。

### [Distributional Diffusion Models with Scoring Rules](https://arxiv.org/html/2502.02483v1)

首版 §3–4 让网络近似条件 clean-data 后验分布，而不是仅按平方误差拟合条件均值；少步跳转可以采到不同可能的 clean state。高斯分析中的严格 proper energy score 需特定权重/指数，降低多样性权重会使方差被低估。§6 对合成分布、图像和机器人轨迹的作者对照支持有限步数质量取舍；采样网络训练及多样性成本还在，不能把减少步数当任意求解器、数据或质量目标下的等价加速。

### [SAISA: Towards Multimodal Large Language Models with Both Training and Inference Efficiency](https://arxiv.org/html/2502.02458v1)

首版 §3–4 先做 LLaVA-1.5 的 NAAViT 对照，再将视觉特征直接对齐各相关层 Attention 输入，用语言 query 读取视觉，不让视觉 token 全程承担语言 residual/FFN 更新。§5 用同类 LLaVA 训练料和视觉 encoder 比较准确率、训练预算及估算推理 FLOPs；FLOPs 不是时延，且删除语言骨干内视觉–视觉 Attention 不等视觉 encoder 本身不需要建模空间关系。对依赖视觉 token 交互的任务应保持独立多模态质量验收。

### [Lower Bounds for Chain-of-Thought Reasoning in Hard-Attention Transformers](https://arxiv.org/html/2502.02393v1)

首版 §2.2–2.3、§3–4 建立固定深度与宽度的 UHAT 计算模型，用输入敏感性约束计算，得到 parity、乘法等任务所需思考 token 的最坏情况界。§4.2 的两层两头二进制乘法实验用显式算法 scratchpad 对比直接学习；推论是不能只靠压短 CoT 就假定这种架构还能做等价计算。§5.3 明确不证明平均情况，也不适用于任意 softmax、增长深度或工具增强模型；不建议用定理直接设部署 token 数。

### [VLA-Cache: Towards Efficient Vision-Language-Action Model via Adaptive Token Caching in Robotic Manipulation](https://arxiv.org/html/2502.02175v1)

首版 §4 将相邻图像的低变化 patch 作复用候选，同时以视觉–任务相关性留出每步重算，按层调节复用。§5/Table 1 的 OpenVLA/LIBERO 比较固定权重与机器，CUDA 推理更短但综合成功率略降且各套方向不同；SIMPLER 和实物只补受测台面环境。视觉没变不等动作条件没变，也不等闭环可不查反馈。相关性/时间失配时保重算，不能以 CUDA 延迟单项证控制安全或频率普遍提升。

### [M2R2: Mixture of Multi-Rate Residuals for Efficient Transformer Inference](https://arxiv.org/html/2502.02040v1)

首版 §2.2–2.5 将低秩快 residual 路径与完整慢路径并置，以训练对齐深层残差；并非只缩短执行层数。§3.1–3.3 区分直接 early exit、自推测和 MoE 专家预取的测试，快路径直接输出不享受 target 验证；从所测 Phi 系列/任务看到的收益需要另付 adapter 训练、双流 mask/cache 与额外算子，不把配置的倍数当所有请求、更非免训练。

### [CITER: Collaborative Inference for Efficient Large Language Model Decoding with Token-Level Routing](https://arxiv.org/html/2502.01976v1)

首版 §2 将每 token 的模型选择看成未来回报和成本的策略，§3/Figs.2–3 以 Qwen2 1.5B/72B 等配置比较按请求和按 token 路由，长程消融说明不能只看当前 token 是否答对。计算成本是每 query 平均 FLOPs；小模型直接提交部分 token，这已改变输出 law，不是 speculative verifier。跨模型状态、router、排队及生成尾延迟未由 FLOPs 曲线验明。

### [Token Cleaning: Fine-Grained Data Selection for LLM Supervised Fine-Tuning](https://arxiv.org/html/2502.01968v1)

首版 §4–6 以 base/参考之间的 token 级训练信号找可屏蔽的 loss 标签，仍保留它们作为后续 token 可见上下文。区分固定参考的一次筛选与滚动更新参考的变体；全标签/选后标签比较支持限定任务里噪声减量可胜过监督数量减少。理论依赖噪声与数据条件，滚动参考可能强化自身偏差；要计参考推理、阈值选择和回归，不把所有低分 token 都当坏标签。

### [Agentic Bug Reproduction for Effective Automated Program Repair at Google](https://arxiv.org/html/2502.01821v1)

首版 §5.2–6/Table 2 对 80 个私有软件缺陷报告区分生成候选、对已知正确修复能反转的 plausible test，及依据候选集合对修复排序。作者实测 plausible 比例由 LIBRO 的 10% 到 28%；通过更多生成测试可能帮助排序，不证明新修复已覆盖真实缺陷、兼容或正确。本报告仅采用一般软件质量、非安全缺陷的回归证据分层与限制；内部样本未公开，不对其逐例定性，也不提取或外推任何漏洞复现、入侵或自动攻击工作流。

### [QLESS: A Quantized Approach for Data Valuation and Selection in Large Language Model Fine-Tuning](https://arxiv.org/html/2502.01703v1)

首版 §3–5 用低秩随机投影后再低比特存放选样梯度，以同一 LESS 选样流程对比完整投影和随机选样；不是把权重或优化器更新量化。MMLU、BBH、TyDiQA 及所测模型部分结果接近 LESS，1-bit 不是全组合最优。存储比不含特征提取、全语料反向、量化校准与微调费用；分辨力下降需回退更精细表示。

### [Refining Alignment Framework for Diffusion Models with Intermediate-Step Preference Ranking](https://arxiv.org/html/2502.01667v1)

首版 §3 说明最终图片的胜负标签转贴到中间带噪状态可能改错梯度方向或相对顺序；TailorPO 使用中间步代理，TailorPO-G 则另用 reward 梯度。§4/表 2–3 对 SD1.5 LoRA、DDIM 20 步、512×512 比较 DDPO/D3PO/SPO，支持所选代理和提示下的取舍；额外步级打分/梯度及 reward 在噪声状态的有效性要计，不以训练所用奖励的提高证明普遍的人评提升。

### [Speculative Ensemble: Fast Large Language Model Ensemble via Speculation](https://arxiv.org/html/2502.01662v1)

首版 §3、附录 A 用给定的组合分布作验证目标，允许组合成员轮换作 proposal；保持的是未加速 ensemble 规则，不是任意成员的采样分布。§4/Tables 2–3 对加权/对比分布的常规 ensemble 和一般 speculation；后者在部分负载可慢于 baseline。相同词表映射及每轮实际分布、验后多模型 KV 与残余抽样仍要明确；代价模型的速度命题不是任意硬件、并发或调度的墙钟保证。

### [Longer Attention Span: Increasing Transformer Context Length with Sparse Graph Processing Techniques](https://arxiv.org/html/2502.01659v1)

首版 §IV–V 将 mask 的非零边作 CSR 邻接或规则模式隐式访问，在这些边上计算而非 dense 后置零。V100、L40、A100 的微基准对 PyTorch SDP 显式 mask，用不同长度、head 维及稀疏程度观察 CSR、COO 与规则模板的交叉点，COO 并不总赢。测的是已给 mask 的执行而非如何选 mask；更长可分配序列也没有给出模型在该长度上的训练、语义、生成吞吐或 SLO。

## 5. 缺口与下一步

无尚可执行的本窗工作。以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言，取得指定材料或授权才定点重开：

- arXiv 当前同期 `cs/recent` 只恢复目标日 New/Cross 数据，目标公告的 Replacements 列表没有在定点 CDX 和邻近日榜恢复。需目标批次日榜或具名论文、旧公告与 exact revision 的第一方组合证据，只重开受影响的具体修订，不能把本次覆盖写成零修订。
- [智谱 Research](https://www.zhipuai.cn/zh/research)目标日的旧目录未恢复，当前站、发布史、里程碑、仓库查询均不补足目录。只有同期原目录或同一天具名原始正文到达才定点复核；各厂仓库统计未用于无事件断言。
- 混元及其关联材料与用户指定单一家族保持停查。只有用户明确解除才重开相应范围；不要求用户提供副本、不寻找镜像，不影响其他 Google 源。

窗外：Gemini 2.0 组合发布有第一方正文元数据落北京 02-06；Seed 的 CTRL、BFS-Prover 的 arXiv v1 分别为 02-07、02-06。Satori 有早于本窗且同核心的作者站存档版本，确切首发日期不从提交时刻回推；Shot2Story 在 2023–2024 已公开。相关日报只按具体的新增证据重开。

## 6. 复核

复核者：`/root`（独立于日报作者 `/root/feb06_author`）。

结论：通过

复核了 14 个每日来源的实际查阅与停止位置、原榜 535 条的范围及 22 个候选的落窗 ID、准入、证据与 Books 处置。抽检官方重发布、较早同稿、与相邻日重合、普通工具封装和非主线应用的代表性排除；未获取的 Replacements 不计为零。去除三处条件未绑定的速度数字，保留对照方向和失败条件；核对混元停查范围及普通软件质量评价与漏洞复现的区别。实际 Ch36/Ch48 改动和上下文由非写入者按精确首版验收，V3 校验通过。
