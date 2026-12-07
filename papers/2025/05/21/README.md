# Daily Research — 2025-05-21

**规范：** V3
**窗口：** 2025-05-20 ～ 2025-05-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:59:00+08:00

## 1. 结论

- **移出关键路径，不等于成本消失。** ZenFlow 将同层参数分成 GPU 即更与 CPU 跨步更新，减少全模型等待，却付出延迟梯度、缓冲区与更新版本成本。Arrow 和 HydraInfer 分别改变 P/D 角色调配与 E/P/D 部署，压力来自请求长度、视觉阶段与 SLO 的错配；llm-d 的首发则将 endpoint 选择和实际执行拆成 Kubernetes 可组合的边界。三者没有可直接相加或互相替代的吞吐数字。
- **提高接受率与保持目标分布是两件事。** Traversal Verification 在有效随机草稿树上改变先验收的顺序；成立依赖实际 proposal 律、拒绝残差及提交身份，不是对手工候选树的通用定理。HeteroSpec/FLASH 改 draft 的用量，AASD 允许近似验收，不能把三类结果都称无损。
- **报告保留收益及反侧。** 底层 FP4 attention kernel、低比特训练收敛和端到端服务须分别验证；对齐与 Agent 防护是条件证据，不是已通过部署安全门。审阅 52 个当窗材料家族，6 项深入、46 项标准；2 处 Books 实际写入、5 项已有覆盖，其余只留精确报告边界。对 5–6 分的研究不因涉及安全或已有章节就升档；llm-d 按首发的实际接口与交付边界专项审阅。未运行论文代码或复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) / [API Changelog](https://developers.openai.com/api/docs/changelog) May 2025 段核至 5/15 条目，Codex 5/16，Responses 工具新增正文 5/21；日期级 5/20 changelog 有两条合约线索 | 受阻 | 两项部署或公告的 BJT 日期尚不确定，见 §5 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 及限定 May 19–21 的研究/发布检索；核 [Claude 4](https://www.anthropic.com/news/claude-4) 5/22、[circuit tracing](https://www.anthropic.com/research/open-source-circuit-tracing) 5/29 的原件作为边界 | 已检查 | 未发现可核窗内同题技术事件；历史站点和索引非无遗漏保证 |
| SRC-GOOGLE-AI | [DeepMind 2025-05 条带](https://deepmind.google/blog/page/7/)、[Research 月档](https://research.google/blog/2025/05/) May 23→May 1、[I/O 官网](https://blog.google/innovation-and-ai/technology/ai/io-2025-keynote/)及具名子公告；自报当地日期和机器时间分开 | 已检查 | 具名 Google/OpenReview 原件按用户停止（见 §5）；其余不扩大搜索 |
| SRC-META-AI | [FAIR 入口](https://ai.meta.com/research/) 与日期/主题限定索引检索；具名 [UMA](https://ai.meta.com/research/publications/uma-a-family-of-universal-models-for-atoms/) 5/14，且科学范围外 | 已检查 | 旧页面不提供逐日完整目录，当前可见原件未定位窗内主线事件 |
| SRC-QWEN | [作者 Blog 第 2 页](https://qwenlm.github.io/blog/page/2/) 日期顺序在 6/5 Embedding 与 4/29 Qwen3 间即越过目标日；6 月的 TTS 日志不是目标日首发 | 已检查 | 无具名窗内事件 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/) May 28 R1-0528 向前读至 3 月 V3 条目；官方网站同题定点检索 | 已检查 | 无具名窗内事件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 日期从 07-11 到 05-06、04-07；[MoonshotAI](https://github.com/MoonshotAI) 的 MoBA/Kimi-Researcher 精确作者入口核主题、日期 | 已检查 | 目录历史仅可见条目；未找到窗内新发布 |
| SRC-TENCENT-HUNYUAN | 用户明确停止该固定源及替代入口，本轮未查 | 受阻 | 范围保留，不记零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 当前列表与 [官方历史](https://z.ai/company) 2025 条带、GLM/Agent 定点检索 | 已检查 | 历史目录非完整按日索引，未找到目标日的具名原件 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) / [论文目录](https://seed.bytedance.com/en/public_papers) 与按月专题检索；Seed-Coder 作者日期 05-19；Frontier blog 条带在 05-28 与 04-17 越界 | 已检查 | 不将已知窗外发布或目录收录重列 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/) / [作者库](https://github.com/PaddlePaddle/ERNIE) 追 ERNIE MoE/架构披露至 [4.5 开源说明](https://ernie.baidu.com/blog/posts/ernie4.5/) | 已检查 | 当前博客和作者库历史回溯非逐日公告；未找出窗内同题原件 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) / [MiMo 作者库](https://github.com/XiaomiMiMo/MiMo) 报告和 04-26 至 05-30 项目边界 | 已检查 | 后续 5/30 扩 SFT 和 rollout 不是本窗 |
| SRC-MINIMAX | [研究/Blog](https://www.minimax.io/blog) 确认到可见历史条带及同题定点检索；不扫音视频应用产品 | 已检查 | 未发现具名窗内研究原件；索引局限 |
| SRC-ARXIV | 12 分类专题入口、DOI 发现组和逐件精确版本核验见 [原始检查记录](../_sources/daily-20250521/SOURCES.md)；官方 API 返回 rate limit，官方月目录按 ID 切片补标题 | 受阻 | 11556、11528、11574 的实际公开日跨界；目录不证明不存在延期、撤回或旧材料的窗内修订 |
| SRC-LLM-D | 触发：05-20 开源项目宣告；[官方项目 Blog](https://llm-d.ai/blog/llm-d-announce)、[Red Hat 技术原件](https://developers.redhat.com/articles/2025/05/20/llm-d-kubernetes-native-distributed-inferencing)、[启动时仓库](https://github.com/llm-d/llm-d/tree/fa6955c50d7a7072c0fda6d1cac5ad57cfc75639) 及 [同行发布](https://www.redhat.com/en/about/press-releases/red-hat-launches-llm-d-community-powering-distributed-gen-ai-inference-scale) | 已检查 | 主支现行特性不填入初版；旧提交时间不视作当时可公开访问 |
| SRC-GATEWAY-INFERENCE | 触发：llm-d 首发引用该 runtime 合约，定位 [v0.3.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.3.0) 4/2 UTC、[v0.4.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.4.0) 6/23 UTC，核 EPP/InferencePool 角色，不将两项目发版合并 | 已检查 | 未另证平台在当窗有独立重大 release |
| 补检：[DataCite](https://api.datacite.org/) | 三个专题查询各 1 页返回 158/72/42 元数据提示（重叠、非唯一窗内计数），结合 arXiv 版本、页面和当时官方日程；公开日组合按 [日期原字段](../_sources/daily-20250521/SOURCES.md#arxiv-公开日期组合原字段) | 已检查 | 注册是时间上界而不是发布时钟；对跨日不截取目标日 |

仅真正被同日首发触发的按需来源进入表；未扫每周/会议广目录。数值未给出的 precision、在线请求 SLO、真实并发、seed/重复等记作 **Not Disclosed** 或对离线实验不适用，不用缺失字段拼不同评价口径。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SageAttention3: Microscaling FP4 Attention for Inference and An Exploration of 8-Bit Training](https://arxiv.org/html/2505.11594v1) | 2025-05-20 | 缩小 FP4 推理误差与 8-bit 训练失效区间，分别验收两条路径；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：推理 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#概率与-kv-低比特消费必须保持同一套单位)；训练 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区) |
| [ZenFlow: Enabling Stall-Free Offloading Training via Asynchronous Updates](https://arxiv.org/html/2505.12242v1) | 2025-05-20 | 把同层参数拆成 GPU 即更和 CPU 延迟累积的两种更新节奏；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-ZERO` [Ch39 Offload](../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级) |
| [HydraInfer: Hybrid Disaggregated Scheduling for Multimodal Large Language Model Serving](https://arxiv.org/html/2505.12658v1) | 2025-05-20 | 比较多模态 E/P/D 三阶段拆分、Partial 共驻与缓存迁移的 SLO 边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 共驻与分离](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [Arrow: Adaptive Scheduling Mechanisms for Disaggregated LLM Inference Architecture](https://arxiv.org/html/2505.11916v1) | 2025-05-20 | 用可排空的实例池角色切换响应长短请求比例漂移；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 阶段专用硬件与可改派余量](../../../../books/part-05-inference-system/55-pd-disaggregation.md#阶段专用硬件与可改派余量) |
| [Occult: Optimizing Collaborative Communication across Experts for Accelerated Parallel MoE Training and Inference](https://arxiv.org/html/2505.13345v1) | 2025-05-20 | 把同 token 的 expert 共址、通信去复用与近似剪枝分开验收；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Traversal Verification for Speculative Tree Decoding](https://arxiv.org/html/2505.12398v1) | 2025-05-20 | 从叶端验证草稿序列，并用条件残差恢复目标分布；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 分布契约](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) |
| [A3 : an Analytical Low-Rank Approximation Framework for Attention](https://arxiv.org/html/2505.12942v1) | 2025-05-20 | 以 QK、OV、MLP 功能误差压缩内部维度，而非把每个 Linear 拆成两个；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩校准与结构支持的有限实现证据 |
| [Optimizing Anytime Reasoning via Budget Relative Policy Optimization](https://arxiv.org/html/2505.13438v1) | 2025-05-20 | 用多预算截断与总结评分替代单个固定预算终点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预算先验与增算监督仍需可比计算验收 |
| [Efficient RL Training for Reasoning Models via Length-Aware Optimization](https://arxiv.org/html/2505.12284v1) | 2025-05-20 | 检验过早长度奖励在 RL 探索中的短答塌缩；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务和配方依赖的训练反例 |
| [LLM-based Query Expansion Fails for Unfamiliar and Ambiguous Queries](https://arxiv.org/html/2505.12694v1) | 2025-05-20 | 受控检索实验拆开模型知识不足和歧义被过早收窄；3 + 1 + 2 = 6 | 标准完成 | 仅报告：按查询和检索器分层，不改写为通用 RAG 规则 |
| [Reinforcement Learning Finetunes Small Subnetworks in Large Language Models](https://arxiv.org/html/2505.11711v1) | 2025-05-20 | 观察 RL 后参数位移稀疏但矩阵更新秩可高，反驳稀疏等于低秩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：事后子网不是在线预知的训练节省 |
| [HeteroSpec: Leveraging Contextual Heterogeneity for Efficient Speculative Decoding](https://arxiv.org/html/2505.13254v1) | 2025-05-20 | 用草稿 path entropy 区分扩树与剪枝，不以均一树预算验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：EAGLE-3 特定树构建与计算图工程 |
| [FlashBias: Fast Computation of Attention with Bias](https://arxiv.org/html/2505.12044v1) | 2025-05-20 | 把结构化 attention bias 因式分解后吸收进 Q/K 点积；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低秩支持与算子布局的特定分支 |
| [OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning](https://arxiv.org/html/2505.11917v1) | 2025-05-20 | 同一 VLA 依闭环观测自选何时推理、何时继续行动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限操作任务的模式切换案例 |
| [Video-GPT via Next Clip Diffusion](https://arxiv.org/html/2505.12489v1) | 2025-05-20 | 技术报告补充 next-clip 去噪训练和对未来预测的可比证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成质量与状态转移不同 |
| [FLASH: Latent-Aware Semi-Autoregressive Speculative Decoding for Multimodal Tasks](https://arxiv.org/html/2505.12728v1) | 2025-05-20 | 在多模态 draft 保留压缩视觉信息，半 AR 一轮起草多个 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：draft 支持不改 target 验证权限 |
| [Unpacking Positional Encoding in Transformers: A Spectral Analysis of Content-Position Coupling](https://arxiv.org/html/2505.13027v1) | 2025-05-20 | 用相对位置 Toeplitz 结构解释内容–位置耦合与优化稳定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限数学/合成任务证据 |
| [Thinking Short and Right Over Thinking Long: Serving LLM Reasoning Efficiently and Accurately](https://arxiv.org/html/2505.13326v1) | 2025-05-20 | 对并行思维轨迹提前停止并用 PRM 剪枝，释放队列与 KV 容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：token 与外部评分需共同计价 |
| [Demystifying and Enhancing the Efficiency of Large Language Model Based Search Agents](https://arxiv.org/html/2505.12065v1) | 2025-05-20 | 把检索过粗造成回合膨胀与阻塞检索造成 KV 失效放在同一端到端账里；2 + 2 + 2 = 6 | 标准完成 | 仅报告：以具体 agent/RAG 工作负载刻画联合阈值 |
| [LightRetriever: A LLM-based Hybrid Retrieval Architecture with 1000x Faster Query Inference](https://arxiv.org/html/2505.12260v1) | 2025-05-20 | 保有复杂离线文档编码，把在线 query 编码蒸馏为查表；2 + 2 + 2 = 6 | 标准完成 | 仅报告：查询编码是局部延迟，不是完整检索 |
| [Reinforcing Multi-Turn Reasoning in LLM Agents via Turn-Level Credit Assignment](https://arxiv.org/html/2505.11821v1) | 2025-05-20 | 将搜索工具回合的奖励和最终答对的 credit 拆分估计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两回合可测，不替完整 Agent RL |
| [Beyond Frameworks: Unpacking Collaboration Strategies in Multi-Agent Systems](https://arxiv.org/html/2505.12467v1) | 2025-05-20 | 协作策略按治理、参与、顺序和可见上下文单独比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：结论依赖任务信息分布，并非单一中央集权模式 |
| [Faster Video Diffusion with Trainable Sparse Attention](https://arxiv.org/html/2505.13389v1) | 2025-05-20 | 让粗粒度数据选块直接服务细粒度硬件稀疏训练和推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频 DiT 的工作量和质量界 |
| [AdaptThink: Reasoning Models Can Learn When to Think](https://arxiv.org/html/2505.13417v1) | 2025-05-20 | 受准确约束地选择 Think/NoThinking，避免每题都消耗长预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数学验证环境的 mode policy |
| [CPGD: Toward Stable Rule-based Reinforcement Learning for Language Models](https://arxiv.org/html/2505.12504v1) | 2025-05-20 | 将 log-ratio clipping 与相对采样旧策略的前向 KL 漂移罚项组合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限组合，不等于固定参考模型 KL |
| [Few-Step Diffusion via Score identity Distillation](https://arxiv.org/html/2505.12674v1) | 2025-05-20 | 用各生成步的输出混合匹配数据，复用一套 few-step 蒸馏网络；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定图像规模与条件对齐的蒸馏对照 |
| [Swin DiT: Diffusion Transformer using Pseudo Shifted Windows](https://arxiv.org/html/2505.13219v1) | 2025-05-20 | 测试从全局注意力转到局部窗口加高频桥接的 DiT 层设计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定视觉训练设置，不外推普遍局部化 |
| [STAR: Stage-Wise Attention-Guided Token Reduction for Efficient Large Vision-Language Models Inference](https://arxiv.org/html/2505.12359v1) | 2025-05-20 | 区分视觉重复剪裁与任务相关剪裁，配置两个 token 减量位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：VLM 任务和高裁剪率限定 |
| [Communication-Efficient Hybrid Language Model via Uncertainty-Aware Opportunistic and Compressed Transmission](https://arxiv.org/html/2505.11788v1) | 2025-05-20 | 端云协同下在上行带宽、跳过验证与近似失真之间取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真通信假设，不作无损 speculative decoding |
| [Bootstrapping Diffusion: Diffusion Model Training Leveraging Partial and Corrupted Data](https://arxiv.org/html/2505.11825v1) | 2025-05-20 | 把不完整 diffusion 数据视作多个训练视图，再学习缺失的 residual score；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论相关性假设与小规模对照 |
| [Are vision language models robust to uncertain inputs?](https://arxiv.org/html/2505.11804v1) | 2025-05-20 | 用拒答控制按分布分层检查 VLM 的感知不确定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：caption 多样性是代理，不批准自动拒答 |
| [PeerGuard: Defending Multi-Agent Systems Against Backdoor Attacks Through Mutual Reasoning](https://arxiv.org/html/2505.11642v1) | 2025-05-20 | 对多代理互检的检测收益与 clean false positive 同时评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限二代理防护验证，不发安全保证 |
| [SafeVid: Toward Safety Aligned Video Large Multimodal Models](https://arxiv.org/html/2505.11926v1) | 2025-05-20 | 把视频时序描述作为偏好对齐桥梁，并检查安全与一般能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防护实验不能代理内容覆盖或真实部署 |
| [UFO-RL: Uncertainty-Focused Optimization for Efficient Reinforcement Learning Data Selection](https://arxiv.org/html/2505.12457v1) | 2025-05-20 | 用单次置信度做代理挑选中等难度 RL 样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：置信度不等在线成功率或公平难度 |
| [Trust, But Verify: A Self-Verification Approach to Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2505.13445v1) | 2025-05-20 | 用 on-policy 作答和自校验的可核奖励联合训练验证能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在线校验 compute 与产出需要分开 |
| [Not All Thoughts are Generated Equal: Efficient LLM Reasoning via Multi-Turn Reinforcement Learning](https://arxiv.org/html/2505.11827v1) | 2025-05-20 | 以片段边际效用决定长/短推理器的分工，而非统一压缩 CoT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双模型代价不由省 token 自动抵消 |
| [AdaCoT: Pareto-Optimal Adaptive Chain-of-Thought Triggering via Reinforcement Learning](https://arxiv.org/html/2505.11896v1) | 2025-05-20 | 用可切换推理模式与 selective loss masking 避免训练退化到单一模式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部模型/流量结果非通用 Pareto 证书 |
| [Critique-Guided Distillation: Improving Supervised Fine-tuning via Better Distillation](https://arxiv.org/html/2505.11628v1) | 2025-05-20 | 学习有条件地从初稿与教师批评修订，而非模仿成品；2 + 1 + 2 = 5 | 标准完成 | 仅报告：批评的证据价值与执行成本分账 |
| [Alignment-Augmented Speculative Decoding with Alignment Sampling and Conditional Verification](https://arxiv.org/html/2505.13204v1) | 2025-05-20 | 将 prefill 词分布引导的草稿与近似条件验收拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：允许改输出的近似分支，不与 exact 合并 |
| [DisCO: Reinforcing Large Reasoning Models with Discriminative Constrained Optimization](https://arxiv.org/html/2505.12366v1) | 2025-05-20 | 从二元奖励的难度偏置推导分组替代目标及 explicit KL 控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观测概率和实际 rollout 支持有限 |
| [Think Before You Attribute: Improving the Performance of LLMs Attribution Systems](https://arxiv.org/html/2505.12621v1) | 2025-05-20 | 先判一句能否由独立/多引文归因，再选择细粒度检索动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：句级引用可检验，不等事实正确 |
| [Dense Communication between Language Models](https://arxiv.org/html/2505.12741v1) | 2025-05-20 | 将模型间文本接口换成可学习的 dense 隐表示边；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练代价不等可以跨私有/异构模型无损互联 |
| [Incentivizing Multimodal Reasoning in Large Models for Direct Robot Manipulation](https://arxiv.org/html/2505.12744v1) | 2025-05-20 | 用易由文本表达的空间轴姿态代替一部分动作 head 的目标接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限指定目标与实机控制证据 |
| [SpatialCrafter: Unleashing the Imagination of Video Diffusion Models for Scene Reconstruction from Limited Observations](https://arxiv.org/html/2505.11992v1) | 2025-05-20 | 用带几何条件的生成补多视图，再与原始观测共同重建；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可见证据与生成猜测须分标 |
| [Fast RoPE Attention: Combining the Polynomial Method and Fast Fourier Transform](https://arxiv.org/html/2505.11892v1) | 2025-05-20 | 在有界条目条件下把 RoPE attention 的近似化为多项式与 FFT；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理论复杂度边界，无硬件基准替代 |
| [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/html/2505.11831v1) | 2025-05-20 | 公开报告补齐 ARC-AGI-2 的 human calibration 与困难度分层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评估协议的限定补证，不重算 benchmark 首发 |
| [DreamGen: Unlocking Generalization in Robot Learning through Neural Trajectories](https://arxiv.org/html/2505.12705v1) | 2025-05-20 | 用视频合成、逆动力学或 latent action 分别产生策略训练信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成资料能扩行为但不是动作/物理真值 |
| [FreeKV: Boosting KV Cache Retrieval for Efficient LLM Inference](https://arxiv.org/html/2505.13109v1) | 2025-05-20 | 提前一轮检索 KV，并在当前 query 做小范围修正与双缓冲补回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：近似稀疏 KV 的质量/传输共同预算 |
| [HybridServe: Efficient Serving of Large AI Models with Confidence-Based Cascade Routing](https://arxiv.org/html/2505.12566v1) | 2025-05-20 | 把模型级置信门限、pipeline capacity 和 replica energy 联合选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限分类模型实测非生成式 LLM 证明 |
| [MXDOTP: A RISC-V ISA Extension for Enabling Microscaling (MX) Floating-Point Dot Products](https://arxiv.org/html/2505.13159v1) | 2025-05-20 | 把 MXFP8 数据与共享尺度的供数作为 ISA datapath 同一合同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：架构/核级原型，不是可采购推理硬件 |
| [Safe Delta: Consistently Preserving Safety when Fine-Tuning LLMs on Diverse Datasets](https://arxiv.org/html/2505.12038v1) | 2025-05-20 | 把微调 delta 的安全损伤筛选与残差补偿作为发布前防护；2 + 2 + 2 = 6 | 标准完成 | 仅报告：后处理防护及过拒绝压力，不批准可上线 |
| [llm-d: Kubernetes-native distributed inferencing](https://developers.redhat.com/articles/2025/05/20/llm-d-kubernetes-native-distributed-inferencing) | 2025-05-20 | 把推理 endpoint 选择、worker 运行与 KV connector 切成可替换合约；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KSERVE-TOPOLOGY` [Ch53](../../../../books/part-05-inference-system/53-kserve-llm.md) |

## 4. 证据与知识整合

### [SageAttention3: Microscaling FP4 Attention for Inference and An Exploration of 8-Bit Training](https://arxiv.org/html/2505.11594v1)

精确 v1，§3.1–3.3、§4、§5，图4–8、表1/3/4。NVFP4 为 Q/K/V 及 P 安排块缩放，P 的第二层尺度避免直接把尺度写入 E4M3 时的范围损失；INT8 SageBwd 是另一条分支，七个矩阵乘积中保留 dO·Vᵀ 高精度以减轻 dQ/dK 误差。RTX5090、head_dim 64/128 的 kernel 与 FlashAttention2 的对照不是整机基准；CogVideoX 整视频和 RTX4090 的 Qwen/Llama 微调是两组实验，受测预训练损失收敛落后。Ch49 已解释推理 QK–softmax–PV 精度链、P block scale 下溢与补偿；Ch28 已解释反向 dP 抵消后的微小信号为何对 dQ/dK 敏感。两条证据不相互代保，也不泛化到任意低比特训练。

### [ZenFlow: Enabling Stall-Free Offloading Training via Asynchronous Updates](https://arxiv.org/html/2505.12242v1)

精确 v1，§3.1–3.4、§5.1–5.5，图11/13–15。ZeRO-Offload 所有参数等待同轮 CPU，ZenFlow 用跨分片通道梯度平方和近似排名并缓存重要通道，GPU 及时更新入选项，CPU 侧剩余梯度累积多步并与 GPU 跨步双缓冲重叠。4×A100/H100 NVLink、OPT/Qwen/Llama 微调，默认 S=4；对照含 ZeRO-2 offload、StrongHold、ZenFlow*。OPT-350M 早期和 S=16 有质量反侧；不是同步 AdamW 等价，selection、stale gradient、buffer/版本与总训练时间一起验。Ch39 已写入同层两种更新周期与恢复边界。

### [HydraInfer: Hybrid Disaggregated Scheduling for Multimodal Large Language Model Serving](https://arxiv.org/html/2505.12658v1)

精确 v1，§2.3、§3–4.5、§5.1–5.6，图10–14、表3。Encode、Prefill、Decode 的资源和批粒度不同。作者对 ED-P / EP-D / E-P-D 及节点配比做测试，迁移先通知目标并由目标按容量 pull 图像/KV 状态。8×H800 NVLink，LLaVA-1.5/NeXT-7B、Qwen2-VL-7B，与 vLLM v0/v1 等对照。单请求须同时满足 TTFT 门槛及至少九成输出 token 间隔低于 TPOT 门槛；goodput 另取总体至少九成请求达标时的最大到达率。不同模型和数据集各用披露门槛，LLaVA-NeXT-7B 在 MME 略逊 vLLM-v1；不能把混合配置的收益都归给迁移协议。Ch55 已承载 E/P/D 分相、partial 共驻、batch/profile 与接管预算，即时迁移保留为报告级实例。

### [Arrow: Adaptive Scheduling Mechanisms for Disaggregated LLM Inference Architecture](https://arxiv.org/html/2505.11916v1)

精确 v1，§5.2–5.5、§7.1–7.3、§8。P→D/D→P 迁移池允许旧角色工作排空的同时把空闲实例容量让给新角色，并用队列、显存、TTFT/TPOT 指标判断 flip。8×H800、Llama-3.1-8B，在 Azure Code/BurstGPT/Mooncake 切片上按比例重定到达，SLO 设定依 workload；同测试的固定池、仅最小负载与 RR 对照说明动态调度有条件有效。DistServe 在长输入有 OOM，不能把最大比值单归切换成本。Ch55 的「阶段专用硬件与可改派余量」已说明因负载漂移改派、旧工作排空、warm-up 与 KV 状态责任；Arrow 的双向迁移池是具体软件执行，不同于 SPAD 的硬件可改派，也不证明跨集群收益。

### [Occult: Optimizing Collaborative Communication across Experts for Accelerated Parallel MoE Training and Inference](https://arxiv.org/html/2505.13345v1)

精确 v1，§2.2–2.4、§3.1–3.3、§4，图7–12。BRIM 按目的 GPU 发送单份 token 再在本地展开 expert，精确路径不改 top-k；离线共激活驱动布局，设备上限剪枝会替代原 expert 并需要微调。单节点 PCIe A6000、BF16/FP32 聚合，OLMoE/Qwen/DeepSeek MoE 与 Tutel/MegaBlocks；图7 单设备丢掉协作模式，图9 有 MegaBlocks 更快的模型，通用 serving 框架非等价 kernel 对照。Ch36 已有 destination union、共激活合置和梯度职责；近似收入独立的质量和调参账，不扩大到跨机或同训练收敛。

### [Traversal Verification for Speculative Tree Decoding](https://arxiv.org/html/2505.12398v1)

精确 v1，§2.2、§3、附录 A 的引理 A.1–A.2、§4，表2–4。对有效随机 proposal tree，叶端接受意味着接受其完整前缀；拒绝叶子后删去并校正父节点的接受概率、目标正部残差与实际剩余 proposal，才可检查其它路径或从残差补 token。原文定理的分布命题绑定实际抽样过程，不可扩给固定、剪枝/相关候选树；最优期望接受长度仅单链。单 A6000、两个 Llama 模型对、三次运行、链/树与温度对照只支持所测条件，检查点目录未做 runtime exactness 验收。Ch48 已落笔此分支。

### [A3 : an Analytical Low-Rank Approximation Framework for Attention](https://arxiv.org/html/2505.12942v1)

精确 v1，§3.1–3.4、§4，表1–2、图3–4。MHA-NoPE 的特定目标有解析解；GQA 要共享处理 K/V，RoPE 采用 CUR/保留子维的受限近似，不能照搬同一个最优定理。WikiText-2 的 70B、10% 压缩为 4.69 vs 7.87 PPL，不等 accuracy 或 KV-serving。A100 40GB/13B、batch 2、序列 2,048 的 prefill profiling 对比 SVD-LLM，Eager/SDPA backend 单独，未证多并发 decode。

### [Optimizing Anytime Reasoning via Budget Relative Policy Optimization](https://arxiv.org/html/2505.13438v1)

精确 v1，§2.1–2.3、§3.1–3.2，图2–4。对同一 thinking 前缀在多个 budget 上训练 summary，用早预算得分作沿前缀的方差控制；两策略拆分优化，评价显示小预算受先验倾斜。R1-Distill 数学任务及固定预算 GRPO 的作者对照并不等增算无代价，summary rollouts、采样及验证开销另计；理想 summary 的最优性并非实际策略保证。

### [Efficient RL Training for Reasoning Models via Length-Aware Optimization](https://arxiv.org/html/2505.12284v1)

精确 v1，§3.2–3.3、§4–5，表1/2、图3–6。Short-RL 把正确率与长度容忍度编入长度奖励选择，分开控制能否解题和缩短。Logic-RL、DeepScaleR 等对标准 RL/Kimi/CosFn 的训练曲线与组件消融显示，一些直接压长的设置会塌到极短，DeepScaleR 的 Kimi/CosFn 对照任务分数降为 0；各数据和系数并不通用，训练步平均长度不是线上尾时延。

### [LLM-based Query Expansion Fails for Unfamiliar and Ambiguous Queries](https://arxiv.org/html/2505.12694v1)

精确 v1，§3–4，表1–4、图1–2。MS MARCO/BioASQ 与 AmbigDocs、TREC Web 等，BM25/Contriever/E5 加扩写和不扩写对照。模型缺知识时收益更小；强 dense 基线多有反退；高歧义的 Recall@100 改善趋小而 nDCG@10 未一概同向。知识用答题代理分层，不是可线上直接观测的 oracle；保留覆盖多解释与无扩写路由对照。

### [Reinforcement Learning Finetunes Small Subnetworks in Large Language Models](https://arxiv.org/html/2505.11711v1)

精确 v1，§3–5、§7，表1–3。精确阈值下比较多个 RL/SFT checkpoint；DPO 与 PRIME 独立重训已识别的 mask 用同数据/超参数，有限任务能匹配全量。子网由全量训练事后抽取，算法、数值阈值与基模相关；不证明事前可找、错误可用 LoRA 解释、换模型仍成立或端到端少算。

### [HeteroSpec: Leveraging Contextual Heterogeneity for Efficient Speculative Decoding](https://arxiv.org/html/2505.13254v1)

精确 v1，§4.2–4.3、§5.1–5.2，表1–2。离线 entropy bins 引导容易上下文扩展、路口候选剪枝与动态验证图；对多个目标与任务报告调用量、verify tokens 与接受长度。单独 Top-N 减少验证 token 却略降速度，说明减少 token 不等于总加速；分桶、图优化、实际 proposal 与 verifier 的分布契约不能混同。

### [FlashBias: Fast Computation of Attention with Bias](https://arxiv.org/html/2505.12044v1)

精确 v1，§3.2、§4.1–4.2，表1/3、图3。ALiBi 有 rank-2 等价表示，参数 bias 可做 SVD，动态 bias 的 neural 近似则需另验质量。8 层 Transformer 与 GPT-2 式 1.5B 的受限算子对照，把带 bias wrapper、FlexAttention 和无 bias 的参考线分开；扩展 head 宽度、分解开销及任意高秩 bias 不是免费的。

### [OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning](https://arxiv.org/html/2505.11917v1)

精确 v1，§3.1、§4.1–4.2、§6，表1。用同一模型输出 reasoning 或 action chunks，后续动作依最近推理；单臂 Franka 等长程操作，和同数据微调 π0、Gemini 高层双系统对照，每任务 20 次。长程与恢复信号在局部成立，不等硬实时、闭环安全、机械故障识别或任意机器人泛化。

### [Video-GPT via Next Clip Diffusion](https://arxiv.org/html/2505.12489v1)

精确 v1，§3.1–3.4、§4.1–4.3、附录 C。05-16 作者库已发布模型/代码，不重算核心首发；本窗只记录精确 v1 的协议和评估披露。以 clean historical clips 条件化当前 noisy clip，Panda-70M 预训、Physics-IQ 短观察到未来帧预测及历史/长序列对照；图像预测与后续真机 action-conditioned dynamics、物理守恒或可控因果并不等价。

### [FLASH: Latent-Aware Semi-Autoregressive Speculative Decoding for Multimodal Tasks](https://arxiv.org/html/2505.12728v1)

精确 v1，§3.2–3.3、§4–5，表1/2。LLaVA-1.5/Qwen2.5-VL，单 A6000、batch1、候选长 4、温度 0/1，视频 caption 与视觉指令场景的 text-only、保视觉、VisComp/SemiAR 对照。视觉信息压缩在多帧与单图收益不同；有训练成本、同输入 target 校验与真实多并发开销，不把接受率作质量或分布证书。

### [Unpacking Positional Encoding in Transformers: A Spectral Analysis of Content-Position Coupling](https://arxiv.org/html/2505.13027v1)

精确 v1，§3.1–3.3、§4–5、§6。谱收缩推导依特定 attention logits 结构和假设，比较位置敏感和计数任务的收敛及 early-head 集中，MLA 改耦合验证现象可移动。两类合成任务不能批准长上下文泛化，也不能以谱界替代训练/真实质量测量。

### [Thinking Short and Right Over Thinking Long: Serving LLM Reasoning Efficiently and Accurately](https://arxiv.org/html/2505.13326v1)

精确 v1，§4、§5.1–5.4、§6，图5–7。SART 的 PRM 在部分轨迹估分后丢弱分支，先完成的分支不必最短。8×H100，14B/70B R1 Distill，Qwen2.5-Math-PRM-7B，GPQA/GAOKAO 与单路、self-consistency、Rebase 对照；负载、并行分支和准确度匹配影响最大倍率，FCFS 与 PRM 计算限制不可省略。

### [Demystifying and Enhancing the Efficiency of Large Language Model Based Search Agents](https://arxiv.org/html/2505.12065v1)

精确 v1，§2.2、§3.2–3.3、§4.1–4.3，图1/2/4/5、表1。Search-R1 Qwen-7B/14B、Wikipedia HNSW，精确/ANN、带前缀 cache 的 vLLM 与作者 priority/non-stall。粗检索可增加检索回合，调度与 cache 驻留会改变暂停费用；近似 Recall、答案 EM、有限在线/离线 throughput 与 pending ratio 分开。不存在任意语料的统一检索阈值，平均 latency 不是线上 tail SLO。

### [LightRetriever: A LLM-based Hybrid Retrieval Architecture with 1000x Faster Query Inference](https://arxiv.org/html/2505.12260v1)

精确 v1，§2.2–2.3、§3.1–3.2，表1/2。用非对称 dense/sparse teacher 约束查询表示，训练后预计算固定词表的 token 向量，查询到来时查表并聚合；不是把热门请求的结果事先缓存。65,536 MS MARCO 查询、单 H800 的 Mistral-7B 比较不含完整 ANN 服务，CPU/GPU 对照不对称。BEIR/CMTEB nDCG 有局部质量下降，须分别核表大小、重建、分词覆盖和未见词组合的泛化。

### [Reinforcing Multi-Turn Reasoning in LLM Agents via Turn-Level Credit Assignment](https://arxiv.org/html/2505.11821v1)

精确 v1，§3.2、§4.2、§5，图2、表2。相同 task 中观察 trajectory-level outcome/mixed rewards 与 MT-GRPO 的 turn-level 累积回报，搜索返回与最终输出各计。两回合 search task 的 tool success 与 Exact Match 有所改进，不可推长链状态、任意工具协议或外部副作用安全。

### [Beyond Frameworks: Unpacking Collaboration Strategies in Multi-Agent Systems](https://arxiv.org/html/2505.12467v1)

精确 v1，§3–4，表1–4、图3。在两种分布证据/汇总任务中用全信息单代理、多数票及多种协作作为比较，分别报 token 和准确率。引导式治理与缩短上下文在该设置常较优，结果长度、信息分割与模型不能外推。只采用协作评价设计，不纳入其中临床任务路线。

### [Faster Video Diffusion with Trainable Sparse Attention](https://arxiv.org/html/2505.13389v1)

精确 v1，§2.2–2.4、§3、§6，表1/2、图2/4。VSA 将视频 latent 分成立方块，粗 stage 选高权重块，细 stage 只在有块布局的 token 上计算。410M/16,384 tokens 预训练比较 full attention 时 87.5% 稀疏有相似 loss；小到 1.4B 的系列与 Wan 的 adaptation/生成质量属于不同实验，kernel 速度、训练 FLOPs、生成时间不能互相代入，短序列及 K/shape 要另验。

### [AdaptThink: Reasoning Models Can Learn When to Think](https://arxiv.org/html/2505.13417v1)

精确 v1，§3–5，表1/2、图4。以约束目标鼓励 NoThinking，并让两个 mode 都被采到以避免早期塌缩。DeepScaleR 训练配三套数学集，1.5B/7B R1-Distill 及 prompt/GRPO 对照，δ 改变准确和短答比例，不推出任意用户流量无需思考。

### [CPGD: Toward Stable Rule-based Reinforcement Learning for Language Models](https://arxiv.org/html/2505.12504v1)

精确 v1，§4.1 式6–7、§5，图1、表1/2。罚项是采样旧策略到当前策略的前向 KL，用于约束批内更新，与独立固定 reference 模型的 KL 不同；§5.1 的 QwenVL2.5-7B 多模态数学实验明确未用后者。表2 的局部消融中只加 log-ratio clipping 优于只加 drift，不能推广到所有稳定性条件或其他模型的训练成本。

### [Few-Step Diffusion via Score identity Distillation](https://arxiv.org/html/2505.12674v1)

精确 v1，§3.1、§4.1–4.3，图2、表1/2。SD1.5/SDXL 分开看，无实图 SiD-LSG 与引入实图及对抗损失、改 guidance 的变体不可互换。COCO 提示下 FID 继续下降而 CLIP 可过峰回落，不能只凭单指标批准多样性/对齐；表中部分 A100 时间是估计，不是同栈服务实测。

### [Swin DiT: Diffusion Transformer using Pseudo Shifted Windows](https://arxiv.org/html/2505.13219v1)

精确 v1，§3.1–3.3、§4，表2/4–7。局部窗口缩算力，高频桥接、通道分配保部分跨窗语义；256×256 ImageNet 对 DiT/U-DiT 有层/显式配置消融。宏架构、训练预算和 FLOPs 仍需匹配，不拿 FID 改善当高分辨率任意 prompt 或 serving 吞吐。

### [STAR: Stage-Wise Attention-Guided Token Reduction for Efficient Large Vision-Language Models Inference](https://arxiv.org/html/2505.12359v1)

精确 v1，§3–4、§5.1–5.2，表1–3。视觉自注意力在编码端剔重复，跨模态注意力保任务相关。LLaVA-1.5/NeXT 的同模型单阶段和两阶段对照，高裁剪率单点精度反退明显；效率和不同模型视觉细节、动态 batch、尾时延要独立测。

### [Communication-Efficient Hybrid Language Model via Uncertainty-Aware Opportunistic and Compressed Transmission](https://arxiv.org/html/2505.11788v1)

精确 v1，§II、§III-B、§IV-A/B、§V，图9、表I–II。只在高不确定时传近似分布，skip/query 直接改变目标验证语义；Rayleigh 信道、10dB 的时延表固定端侧计算时间，token 吞吐受设定主导。更激进阈值会少验证被拒候选，不能把近似正确率与完整 target law、真实网络尾延迟混同。

### [Bootstrapping Diffusion: Diffusion Model Training Leveraging Partial and Corrupted Data](https://arxiv.org/html/2505.11825v1)

精确 v1，§3.3、§4、§5.3–5.5、§6。各 view 先拟合边缘，再用完整样本估剩余 score；误差界要求合适的残差正则与未捕获关联有限。AFHQv2-Cat/SD v2 VAE latent 的 256×256 示例仅支撑受控制图像视图，未证明任意数据污染可逆或视频规模能力。

### [Are vision language models robust to uncertain inputs?](https://arxiv.org/html/2505.11804v1)

精确 v1，§3.2、§4.1–4.2、§6，图5–6。对自然图像的损坏/歧义，允许拒答常改善给出预测时的准确度，caption diversity 随部分歧义增长；领域外专业图像上代理和拒答可失效。覆盖率与条件 accuracy 分开，非校准置信分数，未采用科学应用路线。

### [PeerGuard: Defending Multi-Agent Systems Against Backdoor Attacks Through Mutual Reasoning](https://arxiv.org/html/2505.11642v1)

精确 v1，§III-C/D、§IV-B、§V，表V–VI（防御边界）。PeerGuard 让观察者评估另一个代理输出的一致性；GPT-4o/Llama3 的 MMLU/CSQA/ARC 二代理试验记录 TPR 和 FPR，观察者可靠性、任务/模型/代理数均是条件。不传播攻击样本、构造或运行步骤；互检不能代替独立权限与结果校验。

### [SafeVid: Toward Safety Aligned Video Large Multimodal Models](https://arxiv.org/html/2505.11926v1)

精确 v1，§3.1–3.3、§4，表2–3、图3–4。从视频转述到文本安全判断建立偏好，DPO 后对 LLaVA 系列在 base/challenge、OOD 及 MMBench-Video 上分别核拒答与效用。转述遗漏和 evaluator 共偏差未被排净，安全率不是所有动态视觉场景的安全保证；不复述有害输入。

### [UFO-RL: Uncertainty-Focused Optimization for Efficient Reinforcement Learning Data Selection](https://arxiv.org/html/2505.12457v1)

精确 v1，§3–5，表5/6。单次 average log-softmax 与多 rollout 命中率的对照，区分高/低/中置信、随机与全量；GSM8K、DAPO-MATH-17K 的匹配结果与单 A100 训练时间支持局部节省。小模型先验、筛选费用和数据分布会移动最优区间。

### [Trust, But Verify: A Self-Verification Approach to Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2505.13445v1)

精确 v1，§4–5，表1。RISE 先用当前模型采样作答，再对自身解做验证轨迹，正确性 verifier 为两支给奖励；Qwen2.5 1.5/3/7B、MATH-Hard，与无验证目标的 Zero-RL/SFT 对照。重采样验证开销和数学任务之外的可靠性仍欠独立证据。

### [Not All Thoughts are Generated Equal: Efficient LLM Reasoning via Multi-Turn Reinforcement Learning](https://arxiv.org/html/2505.11827v1)

精确 v1，§3–5、§7，表2/3。用 rollout 估片段贡献，长/短模型通过冷启动数据和交替训练分工；Qwen2.5-7B/Llama3.1-8B 与蒸馏基线在数学/GPQA 比较准确和 token。MC 计价、两套参数驻留和跨模型状态移交没有被输出 token 数覆盖。

### [AdaCoT: Pareto-Optimal Adaptive Chain-of-Thought Triggering via Reinforcement Learning](https://arxiv.org/html/2505.11896v1)

精确 v1，§2–4，图1、表1/2。PPO 的多阶段训练保可触发边界，不将不需要 CoT 的奖励梯度全部流过触发决策；内部 15B/150B、15 benchmark 与 1,000 日常测试分开。生产流量是作者测试集，不公开完整分布、GPU/SLO 或外部复现。

### [Critique-Guided Distillation: Improving Supervised Fine-tuning via Better Distillation](https://arxiv.org/html/2505.11628v1)

精确 v1，§3、§4.2–4.4、Limitations，表1–4。Llama3.1-8B，WebInstruct/MetaMathQA，和 distilled SFT/CFT 的匹配样本/学习率实验，格式漂移与部分 QA 改善但各任务不一致。教师合成及推理两个阶段额外计费，熵解释不证明学生获得因果理解。

### [Alignment-Augmented Speculative Decoding with Alignment Sampling and Conditional Verification](https://arxiv.org/html/2505.13204v1)

精确 v1，§3.2–3.3、§4.1–4.4，表1–4。从已见上下文候选对齐草稿，阈值可接受不完全一致的 token；Llama3.1/Qwen2.5 与 AR/检索 draft 的质量和 TPS 两账。这是改策略而非目标分布等价，只在业务接受近似且任务质量匹配时比较。

### [DisCO: Reinforcing Large Reasoning Models with Discriminative Constrained Optimization](https://arxiv.org/html/2505.12366v1)

精确 v1，§4–5、§6.1–6.2，图1–3。DisCO 对正确/错误组分别评分并限制 KL，不用同样的 clipping surrogate；R1-Distill 1.5B/7B 数学 benchmark、GRPO/DAPO 及同条件消融。‘消除偏置’是二元奖励/有正负组假设内的命题，不能扩给通用 reward 或全错/all-correct 组。

### [Think Before You Attribute: Improving the Performance of LLMs Attribution Systems](https://arxiv.org/html/2505.12621v1)

精确 v1，§3.3–3.4、§4，表4/5。清洗 HAGRID 与噪声数据的表现分离，30 组 splits 的 RF 与两种归因方式对照支持分类门槛有用。多引用类别仍弱；不用有链接替 entailment、跨句因果或实时节省。

### [Dense Communication between Language Models](https://arxiv.org/html/2505.12741v1)

精确 v1，§3.2–3.3、§5，表1–4。移除模块常规 token化交接，训练 seq2seq 边连预训练顶点；与同尺度整模型、LoRA 的性能对照和再训练数据条件要分别读，已有顶点训练是沉没成本不可抹去。表示坐标、对齐、可审计性及跨模型泛化另验。

### [Incentivizing Multimodal Reasoning in Large Models for Direct Robot Manipulation](https://arxiv.org/html/2505.12744v1)

精确 v1，§3.2–3.4、§4.2/4.4，表1/4。把物体与夹具姿态转换为可读轴，通过 SFT 和仿真 RL 输出下一目标，外部控制器仍执行。SIMPLER 及 UR5/RealSense 三类任务的对照同时受观测提取、数据和控制器影响，不是全端到端直接运动或安全证明。

### [SpatialCrafter: Unleashing the Imagination of Video Diffusion Models for Scene Reconstruction from Limited Observations](https://arxiv.org/html/2505.11992v1)

精确 v1，§3–4，表1–3。相机编码和 epipolar 约束引导视频，深度/特征用于 3D Gaussian primitives；Re10K 与 DL3DV/Tanks-and-Temples 稀疏视图对照及消融支持有限重建改善。生成的遮挡区域不是实测几何，不将 PSNR/感知效果当真实状态保证。

### [Fast RoPE Attention: Combining the Polynomial Method and Fast Fourier Transform](https://arxiv.org/html/2505.11892v1)

精确 v1，§3.2–3.5、§4、附录 B/C。RoPE 增加位置结构，近似指数后可利用可分/Toeplitz 结构绕开显式 N²；近线性只在输入界与精度假设内，SETH 是下界前提而不是实际 kernel 数值。未给生产 GPU 常数、显存/参数和 decoder 测量。

### [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/html/2505.11831v1)

精确 v1，§4–6，图2–5、表1。3 月已有 challenge；这里是 v1 公开的人类协议与模型表实验，而非新一轮榜单。任务要求独立人类通过和控制分布，采用 pass@2；Semi-Private 的模型结果不外推通用人类水平，预算、尝试数与受控数据集需对齐。

### [DreamGen: Unlocking Generalization in Robot Learning through Neural Trajectories](https://arxiv.org/html/2505.12705v1)

精确 v1，§2.3–2.4、§3–4、§7，表1/2、图4–6。RoboCasa 和实物 GR1 限定测试把 ground-truth 数据量、neural trajectories 和 latent/IDM 标签分开看。视觉生成能力与下游成功率相关不证明因果，也不能免除标签/执行器变化与实机安全验收。

### [FreeKV: Boosting KV Cache Retrieval for Efficient LLM Inference](https://arxiv.org/html/2505.13109v1)

精确 v1，§3.2–3.3、§4.2、§5.1–5.3，表2–3、图7–8。利用相邻 query 的选择持续性，从 CPU 连续/分组布局预取，再按 head 低成本修正；与 live/full、丢弃型和既有检索型 cache 的长文本/生成比较。修正是近似，长任务与有些配置的质量界另算；不从局部检索倍数推全 serving。

### [HybridServe: Efficient Serving of Large AI Models with Confidence-Based Cascade Routing](https://arxiv.org/html/2505.12566v1)

精确 v1，§III–IV、§VI-A/B/C，表I/III–V。小到大模型 cascade 用有监督估置信，planner 给瓶颈实例增副本，使总体 accuracy 与 energy 达平衡。主要看 BERT/GLUE 等分类与单请求能耗，置信选择错误、域偏移、级联尾延迟均仍属代价，不将分类约束直接搬到开放式生成。

### [MXDOTP: A RISC-V ISA Extension for Enabling Microscaling (MX) Floating-Point Dot Products](https://arxiv.org/html/2505.13159v1)

精确 v1，§III-A/B、§IV-A/B/D，图2–4、表I–III。Snitch 的 SSR 独立输送尺度和两向量，省掉 software FP32 cast/scale；12nm、0.8V/1GHz 的小矩阵核对照不等实测 LLM；基线 L1 有不 fit 边界，面积/利用率/精度与阵列扩展需另证。

### [Safe Delta: Consistently Preserving Safety when Fine-Tuning LLMs on Diverse Datasets](https://arxiv.org/html/2505.12038v1)

精确 v1，§4.2–4.4、§5.1–5.7、§7，表2/3/5。对已有对齐模型用校准数据估计分层损伤，筛选 delta 并补偿剩余影响；Llama2-7B-Chat 等与数据/权重防护对比，安全、效用、误拒绝分开。目标数据、评估器和额外预计算改变有效范围，不提供令防护失效的训练细节。

### [llm-d: Kubernetes-native distributed inferencing](https://developers.redhat.com/articles/2025/05/20/llm-d-kubernetes-native-distributed-inferencing)

首发技术说明的 Architecture/Fig.7、Table 1/Fig.8 与[冻结 README 的 Key features](https://github.com/llm-d/llm-d/blob/fa6955c50d7a7072c0fda6d1cac5ad57cfc75639/README.md)。本次开启的是 llm-d 公开可接入的部署组合，并未发明 Gateway API 的 EPP：EPP 消费 prefix/负载/阶段信号选实例，vLLM 运行 prefill/decode，KV Connector 承载状态接口，Kubernetes 管资源与部署；该快照逐项将 NIXL 路径与后续互连、共享 cache 和 autoscaling 计划分开。两台 8×H100、Scout FP8/Llama-3.1-70B FP16、TP2、ISL 8–20K/OSL 100，mean TTFT 与 P95 TTFT≤2s 的 QPS 不互换。Ch53 已承载 deployment/controller、InferencePool/EPP 与 worker handoff 的边界，本次保历史发布证据，不把同接口的 prefix offload 与 P/D transfer 当同一收益。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得相应材料或授权后定点重开。

- **本窗公开日期保留项。** [Hidden Profile 2505.11556v1](https://arxiv.org/abs/2505.11556v1)、[LaDi-WM 2505.11528v1](https://arxiv.org/abs/2505.11528v1)、[InfiJanice 2505.11574v1](https://arxiv.org/abs/2505.11574v1) 的 arXiv 日程下界与同 DOI 登记上界跨到本窗。题摘各有可核贡献线索（协作信息不对称、预测 latent 和量化后的数学退化），但未确认本窗首公开。只在取得直接官方公告批次或带 BJT 可确定日期的同核作者正文时重开，详情见 [来源与日期](../_sources/daily-20250521/SOURCES.md)。不入表，不支持证据、书稿或无遗漏声明。
- **OpenAI 历史发布日期冲突。** [API Changelog](https://developers.openai.com/api/docs/changelog) 标 May 20 的远端 MCP/Code Interpreter、非微调模型的 strict+parallel schema 是两项独立线索。远端工具 [原公告](https://openai.com/index/new-tools-and-features-in-the-responses-api/) 标 May 21；[官方员工公告](https://community.openai.com/t/1266973.json) 的主题时间 `2025-05-21T16:29:40.843Z`、首帖 `2025-05-21T16:29:40.916Z` 均为北京 05-22，只能证明帖子的时间。SDK v1.80.0 release `2025-05-21T16:40:09Z` 也不是部署时钟。strict+parallel 原 changelog 没有公开时区；只在取得可界定本窗的官方变更/公告记录后重开各自事件，不用现行 docs 证明历史生效日期。
- **按用户停止。** 腾讯混元和指定 Google/OpenReview 原件没有查询、读取或找替代，不补正文、不外推，也不声称已覆盖；没有自动重开。
- **窗外，仅留路由。** 具名 Google I/O 技术条目落北京 05-21，后到当日再定点 disposition；Seed-Coder 作者 05-19、MAGI-1 项目 04-21 的核心发布并非本窗。旧发布与可能新增技术报告必须分事件；不借其他日报重扫为本窗背书。

## 6. 复核

复核者：`/root/audit_20250521`（独立于日报作者与 Books 编辑）

结论：通过

核对 52 个家族的准入、窗口、证据、评分及 Books 处置（6 深入、46 标准；2 整合、5 已有覆盖、45 仅报告），回查 51 个候选的官方 arXiv 版本记录、15 条具名排除或保留线索及 55 条 DOI 原字段。对高风险断言定点复读精确 v1；其余排除按主题和理由抽核，未遍历宽入口、全部附件或复现实验。MAGI-1 回看早期作者 PDF 去重；校正训练/推理 owner、LightRetriever 的 token 查表、OpenAI 日期与发布范围、CPGD 旧策略、HydraInfer 两层分母及 MME 反例。Ch39 和 Ch48 实际写入及周边论证已读回，Ch48 补齐归一化与父路径接受修正；用户停查范围未访问。初步准入检查见 [来源记录](../_sources/daily-20250521/SOURCES.md#首批准入校准)；V3 结构校验与独立语义判断分开执行。
