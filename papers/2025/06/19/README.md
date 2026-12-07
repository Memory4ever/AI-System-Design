# Daily Research — 2025-06-19

**规范：** V3
**窗口：** 2025-06-18 ～ 2025-06-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T14:54:57+08:00

## 1. 结论

46 个落窗家族进入证据栏；45 项完成相应作者审阅，1 项 S4C 的整体无损结论有具体反例，另行隔离。两项为重要修订、不重评首稿。较明确的增量是：ByteSampler 把「已经出现的字节前缀」与「人为固定的 BPE token 边界」分开；Guide-GRPO 把训练期采样提示与部署所需的无提示目标分开；ALST 与 Déjà Vu 都把算子可做什么与执行资源真正省在哪里分开，前者的最大可训练长度不是训练吞吐，后者的跨帧复用率不是 GPU 吞吐。评估上，单次/多次最终答对、可见过程正确和内部推理不能彼此代签，长序列 PPL 稳也不能代替远端证据召回。

书稿已实际补入 Ch11 的 ByteSampler 与 Ch36 的 ALST 窄机制；两段均通过独立写后对照，日报亦独立验收通过。其余候选的 Books 判断见下文。arXiv 的 867 条是全 CS 公告的未筛选事件行（含既有稿替换），不是最终候选或待逐篇复核队列。

## 2. 来源覆盖

原始入口、实际查询、停止位置与本日续点见 [DISCOVERY](../_sources/daily-20250619/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)日期与模型、训练、推理主题定向查询；读 [06-18 原始公告](https://openai.com/index/emergent-misalignment/)与作者稿，区分晚到 arXiv 登记。 | 已检查 | 一项进入首批；不用当前目录外推全年覆盖。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)限定 Agent、可靠性及推理工程，读 [06-18 原始披露](https://www.anthropic.com/research/confidential-inference-trusted-vms)及作者报告。 | 已检查 | 一项进入首批；无生产部署证据。 |
| SRC-GOOGLE-AI | DeepMind、Google Research 及六月官方发布索引；Google [主公告](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/) 原 `datePublished` 转北京时间为 06-18，[开发者说明](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/)和 [API changelog](https://aistudio.google.com/docs/changelog#06-17-2025)分别列 GA 和 Preview。 | 已检查 | Flash-Lite 预览的默认行为与 GA 的支持状态分开；已明确停止的原件不重开。 |
| SRC-META-AI | [官方历史查询 p5](https://ai.meta.com/global_search/?page=5)在 06-27 与 06-04 原始条目之间跟进 [06-18 Llama/ANZ 案例](https://ai.meta.com/blog/llama-helps-efficiency-anz-bank/)。 | 已检查 | 该项目为既有模型应用案例，不作训练、推理机制的候选。 |
| SRC-QWEN | [官方技术 Blog p2](https://qwenlm.github.io/page/2/)实际见相邻 06-26 Qwen VLo 与 06-05 Qwen3 Embedding；定向查询落窗模型与训练系统事件。 | 已检查 | 未发现这段官方 Blog 有本窗条目，不外推到任意第三方工件。 |
| SRC-DEEPSEEK | Research 模型入口、[API 更新史](https://api-docs.deepseek.com/updates/)从 08-21 V3.1 到 05-28 R1-0528 为相邻项；官方域/组织限推理、训练和模型发布。 | 已检查 | 当期 API 日志没有落窗项；当前透明目录只列更晚模型，不作历史无遗漏证明。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)与 [Kimi Research](https://www.kimi.com/en/blog/)目标间隙；Research 中 06-20 Kimi-Researcher 与 06-17 Kimi-Dev 相邻，组织对具名 Kimi-Dev 定点去重。 | 已检查 | 既有 Kimi-Dev 页面部署与公开权重互动已经落在本窗前，不把其历史可见性争议挪到 06-18。 |
| SRC-TENCENT-HUNYUAN | 明确停查；没有访问或替代恢复。 | 受阻 | 不能声明无新增；按后续授权处理。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)用公开“查看更多”参数读至 [`page=4`](https://www.zhipuai.cn/zh/research?page=4) `hasMore=false`，目录可见尾 2025-12；发布说明/年表与 [GLM-4 组织 README](https://github.com/zai-org/GLM-4)早期模型边界。 | 受阻 | 当前 Research 目录不提供 06-18 历史切片；2024-06-18 GLM-4-9B 和 2025-07-02 GLM-4.1V 不属该日。保留需当期档或具名原件，不以搜索零命中代替覆盖。 |
| SRC-BYTEDANCE-SEED | 官方 Research、论文与新闻的 2025 年下行列表各查到 `page_token=20` 跨过 06-18；论文 06-20→06-16，新闻唯一日期命中为 [06-18 合作新闻](https://seed.bytedance.com/en/blog/bytedance-seed-and-byd-lithium-battery-partner-to-launch-ai-lab-for-battery-r-d)。 | 已检查 | 官方技术/新闻切片已核；唯一具名新闻属暂缓的 AI for Science，排除；不泛化全部仓库变更。 |
| SRC-BAIDU-ERNIE | [中文 Blog p2](https://ernie.baidu.com/blog/zh/page/2/)到尾仅 1/2 反向入口，最后 06-30 开源；[ERNIE 4.5 release](https://github.com/PaddlePaddle/ERNIE/releases/tag/ernie-4.5)亦 06-30，技报原署 06-29。 | 已检查 | 具名 model/toolkit 最接近发布在窗外；现存公开档早端不宣称覆盖全部删改历史。 |
| SRC-XIAOMI-MIMO | [MiMo Paper](https://mimo.xiaomi.com/#paper) 09-19 Audio 与 06-04 VL 之间无新论文条目；[MiMo-VL Releases](https://github.com/XiaomiMiMo/MiMo-VL/releases)未列 release，官方域/组织定向。 | 已检查 | 仅覆盖已检查的目录与相关公开发布，不把无 release 当所有 commit 的可见性证据。 |
| SRC-MINIMAX | 英中 Research、News、[官方组织](https://github.com/MiniMax-AI)、Agent Tech Blog 与 06-16 M1 / 06-18 Hailuo 02 / 06-19 Agent 三个具名原件。 | 受阻 | 本日 Hailuo 技术发布已审；现存动态档不能恢复旧 Agent 技术博客目标日全档，需具名当期原件。 |
| SRC-ARXIV | [完整 06-18 官方公告快照](https://web.archive.org/web/20250618125447id_/https://arxiv.org/list/cs/new)，首尾均 867 行，493 New / 51 Cross / 323 Replacement 都到段尾。按主/交叉分类、主线主题、标题查漏和完整题摘语义筛选，按 ID 去重；只对具名旧稿信号查差额。 | 已检查 | 不代表整个 CS 公告逐项正文审核。详见 [主题、停止点与排除依据](../_sources/daily-20250619/DISCOVERY.md#准入校准与可执行游标)。 |
| SRC-OPENREVIEW | ByteSampler 定点查同名 TokShop 早稿线索（见旁证），论坛验证页未绕过；已明确停止的另一具名原件不访问、不替代恢复。 | 受阻 | 不把搜索时间或投稿时间当作公开日；保留精确停查限制，不扫描整届会议。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LittleBit: Ultra Low-Bit Quantization via Latent Factorization](https://arxiv.org/html/2506.13771v1) | 2025-06-18 | 将每原权重的位预算拆为因子 rank、binary storage 和缩放/残差补偿，而非仅压低 dense weight 位宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 分离表示账与实际 kernel；本文的因子/残差配置给压缩工作点，实际完整工作集和执行收益未闭。 |
| [Sampling from Your Language Model One Byte at a Time](https://arxiv.org/html/2506.14123v1) | 2025-06-18 | 精确聚合有效 BPE 覆盖树的前缀概率，单模型分布变换与真正改变分布的 ensemble 分离；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 分词路径与模型概率](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)，实际写后通过。 |
| [Adaptive Guidance Accelerates Reinforcement Learning of Reasoning Models](https://arxiv.org/html/2506.13923v1) | 2025-06-18 | 触发式提示为全失败组补可验证轨迹，采样上下文与目标无提示策略分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch33 已教导 all-fail 与错配行为概率分工；本篇具名 ratio/clip 的边界是实证例证，不改知识机制。 |
| [MiniMax Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) | 2025-06-18 | 用共享模型在前后噪声阶段消费不同长度的时空 token，阶段间上采样并重新加噪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已说明低网格、噪声交接和跨级共享的取舍；厂商未验证组合在时序轴何时可用。 |
| [Toward understanding and preventing misalignment generalization](https://openai.com/index/emergent-misalignment/) | 2025-06-18 | 内部特征可加作特定训练回归的早期观察，行为回落不等完整恢复；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 能力与行为](../../../../books/part-04-training-system/29-sft.md#evaluation-应分开能力与行为)以独立行为先验收、内诊断只解释；保本实验为报告实例。 |
| [Confidential Inference via Trusted Virtual Machines](https://www.anthropic.com/research/confidential-inference-trusted-vms) | 2025-06-18 | 慢变受证明 loader 承接密文、验权和设备调用，与快变 serving 外壳分责；2 + 3 + 2 = 7 | 深入完成 | 仅报告：Ch72 已声明组件明文所有权；作者未验证调用端或设备通道，loader / keyserver 构想不改变通用信任契约。 |
| [Arctic Long Sequence Training: Scalable And Efficient Training For Multi-Million Token Sequences](https://arxiv.org/html/2506.13996v1) | 2025-06-18 | token-local tiling、sequence/head 视图交换及 CPU activation offload 解决不同峰值瓶颈；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Context Parallel 的 buffer](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)，实际写后通过。 |
| [Déjà Vu: Efficient Video-Language Query Engine with Learning-based Inter-Frame Computation Reuse](https://arxiv.org/html/2506.14107v1) | 2025-06-18 | 近似跨帧复用策略与执行上的层级回收及 active-row compaction 分离；2 + 3 + 2 = 7 | 深入完成 | 仅报告：Ch49 已区分逻辑复用和可执行 shape；此实现的层间回收与四帧工作集是该 video encoder 的权衡，不据此采购通用性能。 |
| [Gemini 2.5: Updates to our family of thinking models — Flash-Lite Preview](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/) | 2025-06-18 | 该新预览端点默认关闭 thinking，可按请求显式设置预算；省略设置的客户端不能照搬 Flash 默认；2 + 2 + 1 = 5 | 标准完成 | 仅报告：可核验的版本/API 行为与迁移差别，未披露新的内部调度机制。 |
| [Less is More: Undertraining Experts Improves Model Upcycling](https://arxiv.org/html/2506.14126v1) | 2025-06-18 | 拟部署独立专家的最优训练时点不等于要合并/上采样成 MoE 的最优输入 checkpoint；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch30 已把独立最优与组合后质量分验；观察到负相关只适用作者受测 merge/upcycling，不写通用早停。 |
| [VideoMAR: Autoregressive Video Generation with Continuous Tokens](https://arxiv.org/html/2506.14168v1) | 2025-06-18 | 一份 causal-frame / bidirectional-patch 政策把已提交帧与当前 masked continuous 细化分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已区分可编辑位置与已提交状态；当前帧局部 loss 的实现及效果仅支持所测生成设计。 |
| [AMPLIFY: Actionless Motion Priors for Robot Learning from Videos](https://arxiv.org/html/2506.14198v1) | 2025-06-18 | 无动作视频学运动前向分布，具 proprioception 与 action labels 的逆模型才给执行 action chunk；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 Action Latent](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-latent-必须证明自己被使用而不是只存在于架构图中)已明确无动作视频先验与动作训练/验证分工。 |
| [Reinforcement Learning with Verifiable Rewards Implicitly Incentivizes Correct Reasoning in Base LLMs](https://arxiv.org/html/2506.14245v1) | 2025-06-18 | 加上可见轨迹 verdict 后，部分测试的 Pass@K 与 CoT-Pass@K 得出不同排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 judge、数学题与固定 K 的排序反例值得保留，不能作为内部推理或新的系统放行证书。 |
| [LongLLaDA: Unlocking Long Context Capabilities in Diffusion LLMs](https://arxiv.org/html/2506.14429v1) | 2025-06-18 | 超训练长窗时 PPL 稳定与信息只在最近段可用共存；外推改变可召回深度而不自动提高所有任务；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已要求在目标距离定位实际任务支持，而非外推位置或长度代理。 |
| [MoTE: Mixture of Ternary Experts for Memory-efficient Large Multimodal Models](https://arxiv.org/html/2506.14435v1) | 2025-06-18 | 密集 FFN 作为共享专家，额外路由专家用 ternary QAT；在同一专家常驻预算下重分路由容量和位宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21 已分驻留预算、活跃分支和混合精度成本；本文 QAT 对照不独立验证较低位执行和整网工作集。 |
| [MobiEdit: Resource-efficient Knowledge Editing for Personalized On-device LLMs](https://arxiv.org/html/2506.13772v1) | 2025-06-18 | 前向预算内的单层模型编辑、停止条件与近似 prefix 重用；2 + 3 + 2 = 7 | 深入完成 | 仅报告：仅用前向的双侧中心有限差分、过时 prefix 与设备配合只验证作者一种参数资产；不替代一般适配或缓存正确性策略。 |
| [Recommendations and Reporting Checklist for Rigorous & Transparent Human Baselines in Model Evaluations](https://arxiv.org/html/2506.13776v1) | 2025-06-18 | 人类对照用人口、作答可见信息、工具/时间及判分可比性解释，不是一个固定常数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人类参照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人类参照与两样本距离只在明确量尺内可比)已绑定人口、指令、格式、工具与估计不确定性。 |
| [Taming Polysemanticity in LLMs: Provable Feature Recovery via Sparse Autoencoders](https://arxiv.org/html/2506.14002v1) | 2025-06-18 | 把有限生成假设下、受信号频率/强度与宽度约束的 feature recovery，与真实模型 SAE 的代理验证分开；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch5 分离表示、标签与干预，简化数学条件与真实 SAE 指标目前不能跨形同构。 |
| [Load Balancing Mixture of Experts with Similarity Preserving Routers](https://arxiv.org/html/2506.14038v1) | 2025-06-18 | 在边缘流量近均衡外约束路由向量的相似性失真，专家利用率与内容冗余成为不同目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21 已区分选择相似性、专家利用与物理副本负载；本文提供逻辑训练对照而非通用 routing 方案。 |
| [Transformers Learn Faster with Semantic Focus](https://arxiv.org/html/2506.14095v1) | 2025-06-18 | 固定连接稀疏与内容依赖的稀疏选择在控制任务上并不等价，后者的增量在学习优先级；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成结构任务的小模型对照不足以修改实际长窗执行选择或普遍表达能力。 |
| [S4C: Speculative Sampling with Syntactic and Semantic Coherence for Efficient Inference of Large Language Models](https://arxiv.org/html/2506.14158v1) | 2025-06-18 | 用验证输出喂下一轮草稿并重用候选分支；接受概率、拒绝后校正和速度分别核验；2 + 2 + 2 = 6 | 争议 | 暂缓：`INFER-SPECULATIVE-DECODING` Ch48 不把 Eq.12 所示重采样当无损，须有同版勘误或可核等价实现。 |
| [Align Your Flow: Scaling Continuous-Time Flow Map Distillation](https://arxiv.org/html/2506.14603v1) | 2025-06-18 | 监督有起终时间的区间 map，把一步端点优化与多步自组合的生成接口分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Any-step Flow Map](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#any-step-flow-map-把步数变成运行时状态)。 |
| [From Bytes to Ideas: Language Modeling with Autoregressive U-Nets](https://arxiv.org/html/2506.14761v1) | 2025-06-18 | 不承诺全数据学分词，用用户定义的下采样位置将字节 causal stream 与更粗算力分层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DCLM 与固定边界的字节分层例证不支持通用匹配或无分段假设，不与 Ch11 本日采样变换混写。 |
| [FormGym: Doing Paperwork with Agents](https://arxiv.org/html/2506.14079v1) | 2025-06-18 | 从有效字段名与值到可行动像素区域是另一权限/失败路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务限定的定位头和分布迁移须另验，工具建议不获得点击或提交权。 |
| [Fragile Preferences: A Deep Dive Into Order Effects in Large Language Models](https://arxiv.org/pdf/2506.14092v1) | 2025-06-18 | 同选项换位置可反转稳定偏好，区分随机平局、温度与选项质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保受控评价反例，不修改实际人事/稽核权限或授予普适纠偏规则。 |
| [DiffusionBlocks: Blockwise Training for Generative Models via Score-Based Diffusion](https://arxiv.org/html/2506.14202v1) | 2025-06-18 | 每段噪声域设本地 denoising 目标，免跨块梯度但要补边界衔接；2 + 3 + 2 = 7 | 深入完成 | 仅报告：保持噪声阶段衔接为受控可替代设计；小分段结果尚不足改变 Ch24 的联合目标或主线训练规则。 |
| [Evaluation Should Not Ignore Variation: On the Impact of Reference Set Choice on Summarization Metrics](https://arxiv.org/html/2506.14335v1) | 2025-06-18 | 固定模型输出后换合理参考也会改变排序，多参考稳定不等一致于人审；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体排名方差受摘要体裁、参考样本和指标约束，不把某指标改成通用验收。 |
| [Zeroth-Order Optimization is Secretly Single-Step Policy Optimization](https://arxiv.org/html/2506.14460v1) | 2025-06-18 | 特定平滑分布使一阶估计器可解释为单步 REINFORCE 的 baseline 特例；2 + 2 + 3 = 7 | 深入完成 | 仅报告：同随机平滑下的参数优化等价值得记录；论文未跨出单步与指定 baseline，不改 Ch28/Ch32 的优化责任。 |
| [Empirically-Calibrated H100 Node Power Models for Reducing Uncertainty in AI Training Energy Estimation](https://arxiv.org/pdf/2506.14551v1) | 2025-06-18 | 把厂商节点额定值与按 workload 校准的功率/电量区分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：功率边界本地校准值非设施、不同机群或采购约束下的保证。 |
| [Massive Supervised Fine-tuning Experiments Reveal How Data, Layer, and Training Factors Shape LLM Alignment Quality](https://arxiv.org/html/2506.14681v1) | 2025-06-18 | 同一数据对不同基座并不带来同一迁移收益，base-PPL 与语义相似分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件相关性不授无需持出评价的数据采购或训练层决定。 |
| [Ring-lite: Scalable Reasoning via C3PO-Stabilized Reinforcement Learning for LLMs](https://arxiv.org/html/2506.14731v1) | 2025-06-18 | 固定 update 保留 token 全局预算而非只控每次 rollout 条数；2 + 3 + 2 = 7 | 深入完成 | 仅报告：Ch33 已分母与 rollout/梯度人口分账；保固定训练 token 的配置证据，权重工件不重复计。 |
| [Cost-Aware Routing for Efficient Text-To-Image Generation](https://arxiv.org/html/2506.14753v1) | 2025-06-18 | prompt 条件的质量代理与候选模型/步数成本共同决定预算分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件代理、一次训练模型池和平均 TFLOP 约束的工作点，不等线上 SLO。 |
| [CDP: Towards Robust Autoregressive Visuomotor Policy Learning via Causal Diffusion](https://arxiv.org/html/2506.14769v1) | 2025-06-18 | 有界动作历史和当前观察在不同 attention 路径消费，去噪时间只进入后一条以保持前者 cache；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限受控退化证据，不用模型动作历史替代独立观察、控制或安全闭环。 |
| [DynaGuide: Steering Diffusion Polices with Active Dynamic Guidance](https://arxiv.org/html/2506.13922v1) | 2025-06-18 | 已训练的动作扩散政策可消费独立 dynamics 的软目标，不必把目标格式灌入原策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：控制实验的软条件互换不认证超分布动力学或真实闭环权限。 |
| [Tensor Manipulation Unit (TMU): Reconfigurable, Near-Memory Tensor Manipulation for High-Throughput AI SoC](https://arxiv.org/html/2506.14364v1) | 2025-06-18 | 将 memory-to-memory 布局搬运变成主计算流水的可调度单元；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证局限已制造的特定边缘 SoC 与图，不推述通用 GPU 或模型池。 |
| [Discrete JEPA: Learning Discrete Token Representations without Reconstruction](https://arxiv.org/html/2506.14373v1) | 2025-06-18 | 可学离散 token 以未来 latent 预测而非像素重构监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成模式保持对照不能把潜在类解释成真实抽象状态或通用规划。 |
| [How Far Can LLMs Improve from Experience? Measuring Test-Time Learning Ability in LLMs with Human Comparison](https://arxiv.org/html/2506.14448v1) | 2025-06-18 | 固定经验下的能力增量和持续吸取自有经验后的趋势不是同一评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保体验更新的退步对照，不外推人类总体能力或权重学习。 |
| [TGDPO: Harnessing Token-Level Reward Guidance for Enhancing Direct Preference Optimization](https://arxiv.org/html/2506.14574v1) | 2025-06-18 | 从偏好隐含奖励形成 token 引导，允许同一整条回答内局部偏差方向不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：序列排名和派生的权重不是单 token 真值或通用训练配方。 |
| [GAF: Gaussian Action Field as a Dynamic World Model for Robotic Manipulation](https://arxiv.org/html/2506.14135v1) | 2025-06-18 | 从共享 4D scene state 读取观测、未来几何及动作提议，后者另经执行目标验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限仿真/正常操作，不因渲染指标好而更换已验动作责任。 |
| [Decoupled Classifier-Free Guidance for Counterfactual Diffusion Models](https://arxiv.org/html/2506.14399v1) | 2025-06-18 | 将目标改变和预期不变因素拆成不同 guidance，受既定因果图和因子独立性授权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定在受控图像编辑，图资质与属性稳定分别核验，不作因果真实性证明。 |
| [Sharp Generalization Bounds for Foundation Models with Asymmetric Randomized Low-Rank Adapters](https://arxiv.org/pdf/2506.14530v1) | 2025-06-18 | 估计单次冻结随机低秩因子实现的高概率泛化界，不用重复试验平均替代；2 + 1 + 3 = 6 | 标准完成 | 仅报告：该界有模型/范数/损失和分布假设，不给无条件最优 rank 选择。 |
| [Reparameterized LLM Training via Orthogonal Equivalence Transformation，v3](https://arxiv.org/html/2506.08001v3) | 2025-06-18 | 新增谱多样性与球面能量的分量观察，且印刷式/解释存在符号不一致；本窗重要修订，不重复评分 | 深入完成 | 仅报告：守恒奇异值不等严格守恒能量；不用存疑公式、因果或泛化外推。 |
| [Chain-of-Thought Reasoning In The Wild Is Not Always Faithful，v4](https://arxiv.org/html/2503.08679v4) | 2025-06-18 | 换了问题对人口并报告新的不一致率与推理模式反侧，不能将新旧比率拼成安全趋势；本窗重要修订，不重复评分 | 深入完成 | 仅报告：评价口径修订，本版还存在一处印刷分母/百分比矛盾；不把判分当模型内在忠实性或安全权限。 |
| [Improving LoRA with Variational Learning](https://arxiv.org/html/2506.14280v1) | 2025-06-18 | 区分给 adapter 训练后验、只用均值，或按同候选预算分配给多参数样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限适配与评价范围、再抽样和聚合成本；不由更低 ECE 推广为通用推理速度。 |
| [Latent Action Diffusion for Cross-Embodiment Manipulation](https://arxiv.org/html/2506.14608v1) | 2025-06-18 | 用成对 retargeting 建立末端动作 latent 对齐，策略共享但每个本体有各自 action decoder；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨本体范围受配对、解码器和环境反馈限制，不能给未见形态动作授权。 |
| [Optimizing Length Compression in Large Reasoning Models](https://arxiv.org/html/2506.14755v1) | 2025-06-18 | 将总体长度压力与外部评估的截点信号分开，后一项只施于终止标记；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保具体奖励位置及准确率反侧，不宣称可认证真正思考结束。 |

## 4. 证据与知识整合

### [LittleBit: Ultra Low-Bit Quantization via Latent Factorization](https://arxiv.org/html/2506.13771v1)

证据取 v1 §3 Eq.1–5、§4 Tables 1–2、§5 Tables 3–4 / Fig.7。v1 提交 05-30，但[本日 New 公告](https://web.archive.org/web/20250618125447id_/https://arxiv.org/list/cs/new#2506.13771)才是 arXiv 本次公开依据。两个低秩因子各自二值化，行/列与 rank 方向分别学习 FP16 scales，另一低秩路径补偿残差。有效 BPW 的分母是原矩阵元素量；并非每一个原权重存入不足一位，也不是无需 QAT 的 checkpoint 替换。论文 QAT 用输出 CE 与中间表示 MSE；因此与稀疏 PTQ 的同 BPW 比较说明产物取舍而不能隔离训练预算。WikiText-2 Llama2-7B 在 0.30 BPW 的 PPL 为 12.00，FP16 为 5.47；在 1 BPW 的 9.08 仍不优于同表 BinaryMoS 的 7.74。选这条方案的前提是内存约束紧到接受质量损失，不是量化越低越好。

Table 3 中 Llama2-13B 的 0.10 BPW 产物为 0.84 GB，Table 4 的 KV 比例是 latent rank 推算；Fig.7 的最高 5.5× 为 A100、batch 1、Llama2-70B 一层 MLP 的主路径 1-bit GEMV 微基准。没有合并残差、KV 生命周期、端到端长度/并发/SLO 的证明；FP16 激活/缩放与额外组合成本需另算。[Ch49 量化表示/Kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel) 已分表示和执行；本日因子 rank/BPW 和缓存的关系仅作为实现取舍例证，不写通用性能结论。

### [Sampling from Your Language Model One Byte at a Time](https://arxiv.org/html/2506.14123v1)

v1 Eq.1–3、§3.1–3.3、§4 / Tables 3、7、8、App.B–C。将 prefix 看成字节事件：可能处于尚未选定 token 的内部，不可先把 prefix 独自编码再固定末端 token。Valid Covering Tree 枚举按所支持 BPE 可以重新编码得到的有效覆盖（Eq.3；不是 Eq.2 的所有底层解码相容路径），逐 byte 剪掉不匹配分支，公共稳定主干可提交；求 prefix 概率时汇总叶子质量，求下一 byte 分布时按各叶蕴含的下一 byte 聚合并条件化。只解决 prompt boundary 时可以先选叶再回原 token 采样，跨模型逐 byte 合成才在每字节付出更新代价。该精确性依赖可正确表达的 tokenizer/前置切分和模型支持约定，不推广到任意分词器；逐 byte 平均多个条件分布是新模型，不承诺等于任何成员或一次选定模型的 sequence mixture。

Table 3 的 +0.72 对比有缓存的 Byte-Pair Correction +2.09，是 OLMo2 语料中 10,000 个 100 字符前缀上的额外模型 token 数，不是生产墙钟；需要 cover/cache 管理，ensemble 多模型都要执行。Table 8 三个小模型、五例提示、greedy 与答案字符串匹配，在 SQuAD 上 ensemble 0.836 不及最佳成员 0.845；其结果可证明有可用组成路径而非普遍提升。App.C 区分 tokenizer 状态与未选分支的 KV 管理；A40/L40S/A100 为该论文实验资源，方法未给生产并发/SLO。[Ch11 跨词表监督](../../../../books/part-02-model/11-tokenizer.md#跨词表监督需要重新定义概率事件)已阐明原分布上的事件映射和受限 BPE 子词表覆盖，[Ch20 Anchored Decoding](../../../../books/part-02-model/20-sampling.md#anchored-decoding-把版权风险编译为序列信息预算)只消费融合结果。`root` 已在 [Ch11 分词路径与模型概率](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事) 写入 valid cover、一次 prompt-boundary 修正和持续 byte composition 的费用区分（`SF-2025-ARXIV-2506-14123`），不在 Ch20 复制机制，实际段落通过独立写后。

### [Adaptive Guidance Accelerates Reinforcement Learning of Reasoning Models](https://arxiv.org/html/2506.13923v1)

v1 §2 Eq.5–6 / Algorithm 1、§3.1–3.2 / Tables 1–2、App.E。先从无提示的旧 policy 取 k 条；若这 k 条都没过 verifier，才用提示上下文再采 k 条，不等于真实成功概率为零。引导轨迹的 ratio 分子用当前无提示策略对同一历史/action 的概率，分母用产生该轨迹的旧有提示策略概率；其他轨迹按其真实采样条件。Eq.6 展示 PPO-style clipping 和组优势，但 App.E 报告典型 clipping 在引导轨迹上会失稳，去掉 ratio clipping 较稳，并另做 ratio reshaping；不能把展示式当所有实测配置或完整无偏 policy 梯度。论文的小步论证也要求无提示成功概率非零、guided advantage 有效。

Qwen2.5-Math-7B 作者数学表的宏平均 greedy 51.03 vs vanilla 49.34，高温 Pass@16 70.15 vs 67.06；AIME24 的 Pass@16 56.67 vs 60.00 反向。32B/8K 宏平均 greedy 56.26 vs 52.87；不能把更高分直接解释为等算力训练加速，提示制备、失败触发追加 rollout、双上下文评分均有成本。其 capability gain 也是相对有限计数及温度口径（初始 16 次、后验 greedy），不是证明模型以前不可能解题。[Ch33 GRPO](../../../../books/part-04-training-system/33-grpo.md) 已处理 all-zero/all-one 信号退化和 POPE 的全败探查/脚手架迁移，以及 [cross-policy rollout reuse](../../../../books/part-04-training-system/33-grpo.md#cross-policy-rollout-reuse共享-experience不共享概率坐标) 的行为、目标 logprob 分开。文中确切 ratio、失稳 clipping 与触发配方仅在报告保留，不重复写入。

### [MiniMax Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02)

证据为 06-18 作者版原文与 [NCR 原图](https://filecdn.minimax.chat/public/40350fe1-29a2-469f-98ec-fc9f0bfeb1ec.jpeg)。以 f×h×w 低时空 token 数运行较早去噪阶段，粗状态上采样并再加噪进入 F×H×W 阶段，联合训练两任务且共享参数；不是单纯缩输入，也不是证明用两组级联独立权重。早段算子输入规模下降不等总 FLOPs/时延按 token 比缩放。厂商的 2.5× 未披露统一 baseline 的训练输出、walltime/设备/精度/batch、阶段步数及质保协议（Not Disclosed）；参数、数据、质量和 clip 档位同时变化，不从产品演示推导机制净增益或物理可靠性。

[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已含 LowDiff 的低/高网格间子网共享与条件交接，以及 Spectral Progressive Diffusion 的扩网格、补噪、状态/timestep 重标与空间证据不能替时间裁减的限制。NCR 的时空网格及联合训练属产品层面有用的例证，但没有比较脱离图库/视频数据变更后的阶段归因与时间质量边界，因此仅报告、不重复写书；重加噪精确分布和时钟切点未闭，不给实现配方。

### [Toward understanding and preventing misalignment generalization](https://openai.com/index/emergent-misalignment/)

源为 06-18 作者公告与 [Persona Features Control Emergent Misalignment 作者 PDF](https://cdn.openai.com/pdf/a130517e-9633-47bc-8397-969807a43a23/emergent_misalignment_paper.pdf) §2–4、Fig.13–15、Discussion/Appendix 的更宽行为回归；后续 arXiv 登记只是同族。局部监督信号能改变训练域之外的行为；作者的对照、特征观察及干预证据支持在其 GPT-4o 实验中，相关 SAE 特征不是仅与行为无关的共变指标。部分条件下特征先于行为采样出现，适合加作 checkpoint audit 的触发信号，不是单指标放行。模型 judge/rubric、固定问题族和特定微调分布都限制可见错误；更宽行为集的结果未完全回到基线，窄回归与原训练域回归可能不同，论文亦有未出现同类 broad effect 的反侧。应分别检查来源数据、域内正确性、域外行为与正常能力，不以一次指标下降替代发布回归。不披露诱导样例或操作方法，也不推断普适安全。

### [Confidential Inference via Trusted Virtual Machines](https://www.anthropic.com/research/confidential-inference-trusted-vms)

06-18 作者原文 `Inference service`、`Trusted environment`，及 [June 2025 作者白皮书](https://www-cdn.anthropic.com/8bdb51c584ff7c2eaa286e44311b0a45b57c3ec4.pdf) 的 accelerator 两种接入模型、组件和信任前提。框架把可频繁独立迭代的推理外壳留在不掌明文的一侧；受证明 loader/虚拟 accelerator 只消费受授权程序，证明由独立的 keyserver 判断并决定是否释放密钥。API 仍需 tokenize 等明文处理，不能把只解释 inference server 的方案标成 end-to-end 用户内容不可见；无设备级完整保护时 CPU TEE 的证明也不延伸到设备通道，仍保留供应商、机房或虚拟化残余。模型权重路径与用户请求路径不可合并。报告为设计构想，无可比 hardware、precision、workload、p95 或部署验证，不能签发实际机密性、防侧信道或性能。

[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#隐私不是一个开关而是明文边界的重新分配) 已明确明文 owner 及受信设备执行边界。更小的 loader 与独立 keyserver 是设计实例，未额外验证 API、跨设备明文和加速器保护，故仅作报告，不改变现有安全契约。

### [Arctic Long Sequence Training: Scalable And Efficient Training For Multi-Million Token Sequences](https://arxiv.org/html/2506.13996v1)

v1 §§2–4、§5 Tables 1–4 / Fig.13、§7；归属 [06-18 New](https://web.archive.org/web/20250618125447id_/https://arxiv.org/list/cs/new#2506.13996)，[Snowflake 作者博客](https://www.snowflake.com/en/blog/engineering/arctic-long-sequence-training-multi-million-token-ai/)是 06-24 同家族之后的解释。非跨 token 的 MLP 及 logits/loss 先在局部按 token tiles 缩工作集，保总损失的有效 token 分母；注意力不能这么切成互不联系子问题，Ulysses 经 all-to-all 在 sequence-shard 和 head-shard 两个视图间切换；CPU offload 另处理跨层 activation checkpoint。GQA 的 KV heads 少于 SP degree 时须复制 KV；Q heads 不整除不能任意升 SP，CPU 内存、互联及设备缓存成为新上限。论文明确大模型有 1.9 TiB/node 主存先到限制而 GPU 未满的情况。

Llama-3.1-8B-Instruct、H100 80 GB、global batch 1、BF16 SP 通信、ZeRO-3 与 offload 等组合下，32 卡达到 15M token 的可执行 step，单次约 7h25m 对照 32K 的 12s（Table 4）；469× 是最大长度比，非速度、同长吞吐或质量比。短 32K 的受控 loss 接近比较是单节点 8 H100 且匹配消费数据（Fig.13），不是 15M 最终部署质量证明。实际写入 [Ch36 Context Parallel buffer](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)（`SF-2025-ARXIV-2506-13996`）：不重复 Ulysses 交换机制，只分开本地工作集、Q/KV head 合法分片/复制、GPU activation 与主存；写后确认同长完整 step 比较与最大可运行长度分开。

### [Déjà Vu: Efficient Video-Language Query Engine with Learning-based Inter-Frame Computation Reuse](https://arxiv.org/html/2506.14107v1)

v1 §§3–6、§7 Fig.10–14、§8；[06-18 New](https://web.archive.org/web/20250618125447id_/https://arxiv.org/list/cs/new#2506.14107) 是本次 arXiv 事件。冻结 ViT，学习按参考帧、层与 token 判断是否近似复用并做修正；跨帧误差会累积，因此先分组训练再以 I/P 引用结构约束 reuse。运行时同层跨帧遍历，只有仍被后续 segment 引用的中间量要跨界保留；其余按层回收。将 active token rows 从同 segment 的不同帧汇集成适合 GPU 的密集 FFN 矩阵，再 scatter 到原位置；这是执行态压紧，不等删除语义信息，也不是文本 decoder KV 一致性证明。

作者 §7 使用 RTX 3090（24GB）、CUDA 12.1、PyTorch 2.1；§7.6 的固定 61% reuse ablation 中分别增加 compaction 后吞吐提高，但与其它实现同 reuse rate 有反退，且 CMC / Eventful 的一些吞吐点是插值而非实测。在线收集四个连续帧/多视频批处理会增加等帧和驻留。结论仅指受测 video embedding 路径；precision、特定工作负载并发、整次视频查询或线上 SLO 未按统一口径给出（Not Disclosed）。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已解释稀疏表示不等 kernel 获益；候选差额是引用生命周期与 sparse→dense gather/scatter 两种独立执行前提，不从嵌入近似授予速度或质量的一般保证。

### [Gemini 2.5: Updates to our family of thinking models — Flash-Lite Preview](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/)

[主发布页](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/) `datePublished=2025-06-17T16:00:00+00:00`，换算北京时间 06-18。[API changelog](https://aistudio.google.com/docs/changelog#06-17-2025)列出 `gemini-2.5-flash-lite-preview-06-17`；开发者版 `Introducing Gemini 2.5 Flash-Lite` 说明该端点保留动态 thinking budget 和工具调用能力，但默认关闭 thinking。它改变的是不传配置时的 API 行为，应用要按 endpoint 显式核预算与质量，不能把 Flash 与 Flash-Lite 当可只改模型名的等价请求。同批 GA 的 Pro/Flash 是既有 06-05/05-20 预览模型转 stable，并非另一套架构，Flash 计价变化另留发布上下文。

[Vertex 原公告](https://cloud.google.com/blog/products/ai-machine-learning/gemini-2-5-flash-lite-flash-pro-ga-vertex-ai)提到成本与速度倾向，但没有足以复算的 workload、设备、精度、长度、并发、SLO 或固定预算比较；不转引宣传倍数作测量。该证据仅限 6 月 Preview 与接口默认值，不用后来的 GA 说明补当时契约。Flash SFT GA 与 Live native-audio Preview 作为同日可用性说明，不从原文未披露处推断后端训练/会话机制。

### [Less is More: Undertraining Experts Improves Model Upcycling](https://arxiv.org/html/2506.14126v1)

v1 §§2.4–2.5、§§3–5 Figs.5–6 / Tables 1–2、§7。在训练时间 sweep 中单任务专家提高但合并性能可退；CLIP ViT-B/32 八项分类与 T5-base 七项任务评估真实的合并后精度，不用会被专家分母变动影响的归一指标。LoRA 合并和从选定 LoRA 初始化、继续训练的 MoErging 是两个不同流程：三 seed 的视觉实验中，提前停的 LoRA MoErging 与网格最优的 87.3% 相当，2048 steps 为 85.1%；全量微调专家早停的无合并平均 64.5% 不及 65.9%。后期困难例损失占比高，优先从已学到变成 merge 后错误，却不等难例应删：删除高 EL2N 尾部反而损合并表现，EL2N 也未给逐例噪声标签或因果鉴定。额外 checkpoint、验证与多阶段训练本身计费；无通用最佳步数，不为独立交付的专家改变目标。与 [Ch30](../../../../books/part-04-training-system/30-lora.md) 既有 merge 后验收互补，窄差额是选择输入 checkpoint 所用的验收对象。

### [VideoMAR: Autoregressive Video Generation with Continuous Tokens](https://arxiv.org/html/2506.14168v1)

v1 §4 Eq.4.1 / Fig.2、§5、App.G–H。训练保留帧 t 之前的完整状态，t 内部分遮罩，后续帧不承载当前损失，只对 t 的遮罩位置施加 token-wise diffusion loss；帧内相互可见、帧间 causal。推理中已经完成的历史可走 temporal KV，当前帧需多次 masked proposal/refinement，不能把帧内双向空间计算当免费或过早冻结。作者同时改 VAE、课程、分辨率、温度，VBench-I2V 与 Cosmos 的训练数据/算力显著不同。§4.3 表 2 在各自阶段固定采样步数比较 temporal KV 有无，支持该实现减少独立视频任务的用时；App.G 两阶段与 Cosmos 模型的配置不匹配，不能归为 cache 单因素或外推部署端到端时延；App.H 承认小数据对复杂大幅运动有限。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已有帧间因果/帧内双向和历史条件缓存的分支；如采用，仅考虑完整历史与「本帧被遮位置」的训练 target 如何对齐，非复制已有结论。

### [AMPLIFY: Actionless Motion Priors for Robot Learning from Videos](https://arxiv.org/html/2506.14198v1)

v1 §2 Fig.2、§3 Tables 3 / 5、App.D / F。用追踪器在视频创建 2D 关键点轨迹，FSQ 把运动压成离散载荷；前向模型条件为图像与任务目标，输出未来运动 token，不输出可执行 motor command。逆模型另读观测、自身状态和预测运动，使用有真实动作标签的机器人轨迹产生 action chunk；训练人口可分别扩大。LIBERO Table 5 的 target subsets 前向训练已经见过其观察，只让 inverse 和 BC 比较模型的动作训练限 LIBERO-90，不能称新任务观察零见、无机器人动作或真实物理已鉴定。去 track 消融在该比较接近零，支持受测分工，但跟踪质量、遮挡、真实接触、目标分布外身体映射和标签代价仍限制闭环；仿真/小实物对照不授工业安全。归 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 行动接口（同章已区分 video 监督、inverse 表示与 action adapter），不另给 Ch25 复制状态理论；窄差额只在数据拆分口径与有无目标动作标签的消融。

### [Reinforcement Learning with Verifiable Rewards Implicitly Incentivizes Correct Reasoning in Base LLMs](https://arxiv.org/html/2506.14245v1)

v1 §3 Eqs.24–27、§4 Fig.2、App.A.3–A.5。对同一候选集合，按最终答案正确的轨迹计 Pass@K，按同时「答案正确、可见推理文本经判分通过」计 CoT-Pass@K，并拆出答对概率和答对条件下的过程 verdict。Qwen2.5-32B-Base / DAPO-Qwen-32B 的五个数学切片由 DeepSeek-R1-0528-Qwen3-8B 对轨迹判断、通过 any/all/majority 三口径对照和定点人工检查；AIME24/25 至 K=1024 的门槛改变能保留 RL 模型相对优势，但 Math-500/AMC23 差距小，Minerva 无改善。同一 judge 多次采样不是独立真值，不写成真实内部推理、所有任务泛化或未见预训练数据证明；全部 rollout、各次 judge 输出与人工检查应入预算。和 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已有可见轨迹评价分工相邻，仅保可复查的 `K` 与联合判定条件。

### [LongLLaDA: Unlocking Long Context Capabilities in Diffusion LLMs](https://arxiv.org/html/2506.14429v1)

v1 §§3–5 Figs.3/7、Tables 1–2、App.B。未经位置调整的 LLaDA 相关变体在超 4K 后仍能在尾部回答 needle，但较远深度检索退步，故稳定预测损失不提供全窗可用性。无需训练的 NTK-based RoPE 调整令可召回深度扩展；不是改变 causal/masked architecture，也不减少必要的扩散 forward 次数。16K RULER 上 LLaDA-8B-Base 的 NIAH 在适配后显著提高，但 λ=31 时 QA 41.0 低于 λ=14 的 54.0；原 8K LongBench 的效果也依任务而异。AR 对照与 Diffusion 的预训练、最大支持范围和评价形式不是同一训练控制，位置解释不证明 diffusion 普遍稳。保独立数据/深度/任务与完整费用，不把 PPL 或可设置的窗口写成可靠远程记忆。[Ch22](../../../../books/part-02-model/22-long-context.md) 候选边界是「局部能力可保持但窗口全域不可靠」的精确反例，不另移交生成 owner。

### [MoTE: Mixture of Ternary Experts for Memory-efficient Large Multimodal Models](https://arxiv.org/html/2506.14435v1)

v1 §3、§4 Table 3、结论：对已训练 dense FFN 的共享专家保留较高精度，把额外的专门化容量分到低精度 routed experts，由稀疏选择消费，不以压缩全部模型作为唯一选择。3B 组 3.4 GB 比的是专家预算，MoTE 的共享专家 INT4、routed ternary 跟基线 3-bit GPTQ 的算法并不相同；五项图像理解平均 61.1 对 56.8 为 4.3 个百分点，不等位宽或仅改变专家数量的因果比较。4.5 GB 切片 MMBench 反退 74.8 vs 75.3。不是全部模型/激活/KV 工作集，也没有充分端侧 kernel、批量、并发/精度组合与总时延（Not Disclosed）；实际 packing、调度、额外专门化训练及质量还需核。[Ch21](../../../../books/part-02-model/21-moe.md) 已分驻留容量与 active FLOPs，可能差额是高精度共享基线与低位 routed 人口的联合选择，仅讨论模型预算。

### [MobiEdit: Resource-efficient Knowledge Editing for Personalized On-device LLMs](https://arxiv.org/html/2506.13772v1)

v1 §§2–3，Figs.4–5、Tables 1–2。约束的是参数编辑不是通常 decode：限制在一个 MLP 层的 value 向量，每个采样方向沿正、负扰动做两次前向查询，以双侧中心有限差分估计梯度，不保存反传激活；提前验收停止、捕获首步 prefix 并在后续近似重用。更新后的 activation 理应不同，作者复核余弦/局部编辑效果，不等精确 cache 一致性。ZsRE、CounterFact 的成功、locality、portability 和编辑 wall time 分开；三款商用 Snapdragon 手机、W8A16/mllm-npu 与对照的 CPU/llm.c、swap、编辑参数面积不同，算法、新运行时与设备贡献未独立分离；其报告仍以千秒计，不能拿单位混杂的平均能耗宣称交互式或生产可用。失配应保原模型、单独持久化编辑版本与前台资源线，不把「无需反向」当免费写权。

### [Recommendations and Reporting Checklist for Rigorous & Transparent Human Baselines in Model Evaluations](https://arxiv.org/html/2506.13776v1)

v1 §3、Table III、App.A/G。作者对 109 个来源的 115 个人类基线判注，而非统计所有相关研究；7 条为常见 model-card 子集。设计/执行项尤其区分人和模型是否看同一题、说明、界面、工具，有无训练或已见题，且明确估计量、抽样不确定性与成本。只有 16/115 标记控制 effort；有 58/115 未报告，不能当「明确不控」，部分表格还用默认插补。不能从仲裁者或参与者被称为“expert”倒推出公平；这是评价协议和记录纪律，不是证明有人类上限，也不直接证明某个模型胜负。

### [Taming Polysemanticity in LLMs: Provable Feature Recovery via Sparse Autoencoders](https://arxiv.org/html/2506.14002v1)

v1 §4、§§5–6 Theorem 6.1 与 App.B/F。Modified BA 在可分解 `X=HV`、随机特征、充分出现且部分系数足够强、足够 SAE 宽度及指定动力学等条件下，给可恢复方向的论证；弱/稀特征和过强 superposition 改变需求。真实数据的 GBA 分组训练另用 Qwen2.5-1.5B 选定层激活、Pile GitHub/Wikipedia、JumpReLU 等，对照 TopK、L1 等；代理指标和示例不是有独立真值的 latent recovery，更不保证所有神经元单语义或证明功能因果。保存层、数据、宽度、激活、训练预算与弱特征漏失，避免定理跨算法照搬。

### [Load Balancing Mixture of Experts with Similarity Preserving Routers](https://arxiv.org/html/2506.14038v1)

v1 §§3.1–3.3、§4 Figs.1–3 与 Table 3。普通辅助均衡处理各专家的边缘频率；SimBal 约束 router 行近似正交，减少打破输入相似性，作者以 activation-based PES 和逐序列覆盖 SEU 观察得分。MoE-M/L 同档与 LBL、无 loss 的较早停对照中，作者验证 loss 到达所需 token 数较低、选定层冗余代理亦较低；大档 SEU 仍略降。逻辑专家均被调用不等物理副本均衡，也不证明 all-to-all、负载变化或落机墙时改善；近似正交约束、scale 参数与额外计算需各自核。

### [Transformers Learn Faster with Semantic Focus](https://arxiv.org/html/2506.14095v1)

v1 §§2–4、Figs.2–3、§Limitations。内容相关的 attention top-k 和与输入无关的局部/固定连接稀疏都删边，但理论限制与 toy task 对照显示前者可保参与预测的关键 token，在所测 SGD 配置使训练收敛/长度外推更易；某些设置全注意力本身没有一般化，且改变学习率会缩小差距。不外推大模型，亦不把减少训练步数当实际训练墙时，top-k 选索引与内存重排有成本。

### [S4C: Speculative Sampling with Syntactic and Semantic Coherence for Efficient Inference of Large Language Models](https://arxiv.org/html/2506.14158v1)

v1 §3.2 Eqs.11–12、§4 Tables 1–2 与 Fig.5。树内考虑候选替代分支，并用已验证 token/特征继续草稿；有限速度比较只能支持该作者设置下的执行取舍，接受长度不是总成本。Eq.11 用本节 q=target、p=draft 的接受比可以成立，但 Eq.12 写的 `norm(max(q_c,p_c))` 未给满足普通接受/拒绝采样所需的正 target-minus-proposal residual，也没有交代它和树内剩余条件概率的等价。即便只看二结果 target=(.8,.2) / draft=(.4,.6)，拒绝事件应用残差时只补第一结果；直接归一逐项 max 仍补第二结果，不能保证 target 边际。此反例是对所写校正式的审查，不证明作者实现真的如此。整体无损主张不采用；只在出现精确勘误、可核的等价推导或授权验证实现后定点重开 Eq.12 与树内条件，不凭 Spec-Bench 或接受率签发。

### [Align Your Flow: Scaling Continuous-Time Flow Map Distillation](https://arxiv.org/html/2506.14603v1)

v1 §§3–4、Table 1/后续 scaling 切片。学习从 `s` 到 `t` 的有限区间 map，恒等边界、局部 flow 与自组合是否一致各是约束；作者通过训练日程拓宽可跨区间，用 NFE/FID/recall 分别报告少步图像工作点。同一步数与同代价并非一回事，改变 teacher、architecture 或区间调度不能默认等质量，长跳误差会复合。[Ch24 对应段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#any-step-flow-map-把步数变成运行时状态)已含精确核心：非相邻时间之间受训练的跃迁、可选择步预算与 schedule 越界的退路；保本文对照为报告证据，不再覆写。

### [From Bytes to Ideas: Language Modeling with Autoregressive U-Nets](https://arxiv.org/html/2506.14761v1)

v1 §§2–4、Table 2、§Limitations 与 App.B。字节为底层输入输出；上层由外部规则选择 pooling 位点、学习语义表示，并在粗层使用较大计算容量，不学边界本身。作者比较同 DCLM 语料和 FLOP 档 BPE/byte baseline，观察随层次扩展的潜力；对应 H100 80GB 的 bytes/s/GPU 不等真实 decode SLO，FSDP 拆成 3–4 层的成本会改变吞吐。英语 DCLM 及 regex 的字母、数字和标点规则让中文 MMLU 退步；去词表不等对任何语言免分段先验。和 Ch11 本日 ByteSampler 的概率变换是不同的训练端选择。

### [FormGym: Doing Paperwork with Agents](https://arxiv.org/html/2506.14079v1)

v1 §§3.5–5、Fig.2、Table 3。主模型确定字段语义与值，FieldFinder 只根据字段描述和空白表图返回输入位置，提交端再验放置与值是否同时正确。作者对同模型有无定位工具作答比较，GPT-4o 在训练过同源格式的 FUNSD 从 2% 至 56%；复杂关系字段和不同形式表格增益较小，数据库任务另有取值/行动限制。GUI 代理时间上限不同，不拿所有到期失败归因于定位。定位训练、接口调用、绑定输入框、值校验和用户授权均另计。

### [Fragile Preferences: A Deep Dive Into Order Effects in Large Language Models](https://arxiv.org/pdf/2506.14092v1)

用 v1 PDF §§2.1–2.3、§4、App.E；PDF 首面署 June 18, 2025，HTML 导出正文出现后期排版日期，首公开由历史 New 与 PDF 身份支持。对颜色或合成简历同一选项换序、重复温度对照，将弱 tie-break 与位置诱发的强偏好反转分开；三选项存在中位偏好，质量分层改变先后优势。温度实验推断的是所测协议下的偏好，不是独立的人类真实效用，质量标签、样本人口、提示及顺序策略都限制推断；评审线上须有人审和规程，不能提高温度即宣称公正。

### [DiffusionBlocks: Blockwise Training for Generative Models via Score-Based Diffusion](https://arxiv.org/html/2506.14202v1)

v1 §§3.1–3.3、§4 Tables 1–5、App.C。相邻噪声产物是后续去噪阶段的输入，不意味着训练梯度跨所有块；按噪声分布的累计概率分段，每块单独优化，推理按噪声等级选块。CIFAR-10/CelebA FID、所测文本 MAUVE 与统一端到端对照只支持这些实验；“B 倍”主要是活跃反传组件变化，未证明全部参数、optimizer、数据、跨设备或 wall time 等比。无 overlap 和过大 overlap 的 FID 都差于中档，块多还会牺牲每次可用容量。对需要跨噪声范围共享表示的任务保留完整训练对照。

### [Evaluation Should Not Ignore Variation: On the Impact of Reference Set Choice on Summarization Metrics](https://arxiv.org/html/2506.14335v1)

v1 §3.2 Fig.5、§4、App.F。固定每个系统的输出和同一次评价使用的参考集合，重采 100 次计算两两 Kendall 排名稳定度。SummEval/GUMSum/DUC2004 单参考下，BLEU/ROUGE 的一些排序协议相当不稳甚至反向；增参考一般提高稳定度，却和人与摘要评价相关不是同一命题，某些多参考档也未保持同一指标优劣。参考采集、不同体裁样本和独立人审同为成本，不以某次单一参考排序规定部署。

### [Zeroth-Order Optimization is Secretly Single-Step Policy Optimization](https://arxiv.org/html/2506.14460v1)

v1 §§3.1–3.3 Thms.3.1–3.3、§4、§5 的普通函数优化与模型适配部分。设噪声分布不随参数变化、一次动作为扰动后参数，平滑目标与该一次 reward 的期望相同；Gaussian 等特定分布及 baseline 配对后给出估计器等价，不是任意启发式随机更新或多步回报等价。作者以历史值减方差并重复利用查询，省新调用不表示历史旧点任意复用仍无偏；保查询次数、旧值漂移、状态和调整成本，效果只在所测平滑条件与模型适配上成立。其他非必要实验不用于本日报。

### [Empirically-Calibrated H100 Node Power Models for Reducing Uncertainty in AI Training Energy Estimation](https://arxiv.org/pdf/2506.14551v1)

v1 PDF Methods/Results 的节点量测和误差对照。BNL 多卡 H100 节点量测与外部测量数据用于不同架构/计算强度的功率估算，将电气容量上限和实测运行负载分开；样本中重负载仍可能在 10.2kW 节点额定值以下。模型的预测误差不是跨硬件的保证，节点电力不包含任意 PUE、集群共享和基础设施余量；系统部署还需本机栈对 power cap、通信、平台利用率和并发做校准。

### [Massive Supervised Fine-tuning Experiments Reveal How Data, Layer, and Training Factors Shape LLM Alignment Quality](https://arxiv.org/html/2506.14681v1)

v1 §§3–4、Figs.3–5、App.C。使用 1000+ 条件下得到的 SFT 模型比较 base、训练数据和持出任务，不把单测固定基座的转移当全体。较低的 base-relative PPL 在许多切片与表现改善相关，有别于主题相似代理；基座不同数据效果变化，部分任务不符合其预测，且中位层权重变化相关性不识别真正起因。计算候选 PPL、配置探索、搜索消耗和独立不遗忘回归不能省略；“will release” 不是工件证据。

### [Ring-lite: Scalable Reasoning via C3PO-Stabilized Reinforcement Learning for LLMs](https://arxiv.org/html/2506.14731v1)

v1 §3.1 Eqs.1–3、§4.3.1 Figs.7/8。rollout 返回的 response 数相同而长度波动，组内优势先照常算；训练端加全局 retained-token budget，从候选挑样本再在反传前做 token 级选择，固定 loss token 分母。作者 Ring-lite 与 Ring-distill-Qwen-7B 对照的方差与奖励/吞吐曲线是配置下的稳定性证据；不能把固定 retained token 当 rollout 总生成量、等样本权重、不改变训练人口或严格固定步时。仅指首次可验证的技术报告；[前日作者卡](https://huggingface.co/inclusionAI/Ring-lite/blob/cd11c536b0b471b7f8a48e41bf7ed1a99cdef340/README.md)的报告仍待发布，[本日作者卡](https://huggingface.co/inclusionAI/Ring-lite/blob/51f3b1666177d3905290af19069655523092e775/README.md)已链接同一 arXiv，权重/数据工件不和论文事件混算。

### [Cost-Aware Routing for Efficient Text-To-Image Generation](https://arxiv.org/html/2506.14753v1)

v1 §3 Eq.3、§5 Tables 1–2、Fig.6。离线取得每个 prompt/候选的质量代理，在线先估质量再扣候选成本，允许换模型或改变同模型步数，落在平均预算的工作点。COCO/DiffusionDB 比固定 SDXL steps 和异构模型 pool，按 TFLOPs/质量代理平均值比较；候选本已很便宜时节省小，精确计数提示有反退，人审偏好取决于具体例子。路由、加载不同模型、候选驻留和尾部排队未被 TFLOP 指标签发，不保证逐 prompt 或任意指标都优。

### [CDP: Towards Robust Autoregressive Visuomotor Policy Learning via Causal Diffusion](https://arxiv.org/html/2506.14769v1)

v1 §§3.1–3.2、§4 Figs.3–4。已生成动作按 chunk 保留，当前 action target 可读历史与本 chunk；时间步 embedding 写到负责视觉交互的支路而不是靠历史动作的 CTA，避免让历史 KV 随扩散步漂移。模拟对照固定视觉 encoder、观测/推理步及示范。Adroit／DexArt／MetaWorld 用三种 seed 按上位 checkpoint 汇总；点云退化来自另一个 Robofactory Lift Barrier 单种 seed、epoch 300 的评估，不能继承前三组的稳定性，也不证明能重建真值。历史误差、重置、未观察危险和 cache 容量/延迟需单验，传感/控制退路必保。

### [DynaGuide: Steering Diffusion Polices with Active Dynamic Guidance](https://arxiv.org/html/2506.13922v1)

v1 §3/Fig.2、§4.1–4.5/Figs.3–4。底座保持冻结，另学图像条件下动作带来的潜在后验观察，用它的目标分数在去噪期间引导候选动作，区别于只在最后 rerank 或重训目标条件策略。CALVIN 的静态目标位置上，接近训练人口的 goal-conditioned 对照接近满分；打乱无关状态/物体位置后相对优势改变，动态目标下所有方法均掉分。小范围真实桌面展示不是硬件可靠性。旁路 dynamics、每步计算及重新校准需另计，预测偏差或安全限制仍由独立控制反馈处理。

### [Tensor Manipulation Unit (TMU): Reconfigurable, Near-Memory Tensor Manipulation for High-Throughput AI SoC](https://arxiv.org/html/2506.14364v1)

v1 架构章的 memory-to-memory 统一地址及双缓冲、output forwarding；系统评价比较同自研 TPU 搭配 ARM CPU 或 TMU，包含 ESPCN/EDSR/YOLO 与 Attention。显式数据变换有专用近存单元时，原来不得不离开算子路径的布局工作可能重叠；小算子倍率和完整图延迟改进分开。所测后者最大 34.6% 为作者特定 Attention 切片，而非任意模型。支持的布局、拷贝正确性、实际缓冲流控、片上资源及外部存储路径均限制，不能用理论 bytes 代替总延迟或泛化到多 GPU。

### [Discrete JEPA: Learning Discrete Token Representations without Reconstruction](https://arxiv.org/html/2506.14373v1)

v1 方法与实验 §§3–4、Figs.3–5/Table 1。用离散语义 token 的预测目标约束 representation，不以逐像素自重建决定保留内容；和 I-JEPA 对照里，Blinking-Ball 初段尚不占优，后段递推误差较稳。合成规则集中、滚动在内部隐空间，不能从 token 可视化称发现因果物体或独立规划，更不说明没有像素和坐标需求。检查 vocabulary/目标、预测时长、跨分布反退和原观测解码；未达时保连续表示与独立任务真值。

### [How Far Can LLMs Improve from Experience? Measuring Test-Time Learning Ability in LLMs with Human Comparison](https://arxiv.org/html/2506.14448v1)

v1 §§3.2–4/Fig.3、Tables 3–4。固定已有经验、同模型是否给自总结策略，与不断接纳新历史的曲线分开；Twenty Questions 的 50 轮模型实验中，不同模型增益衰减或反退，部分 thinking 系列靠 self policy 未改进。人类只有八位、20 轮且真实可见历史/策略及费用与模型不同。预测改善不等发生权重更新，不从少量游戏估总体学习能力，必须保存独立轮次、经验收集/总结成本和无经验基线。

### [TGDPO: Harnessing Token-Level Reward Guidance for Enhancing Direct Preference Optimization](https://arxiv.org/html/2506.14574v1)

v1 §§4.2–4.3 Eqs.20–21、§5 Tables 1–2。保序列选择比较的同时，在相同前缀下依诱导奖励调节 token 对 reference 的偏离；落选序列中某一步亦可被加强。Llama3/3.2 与 Gemma2 小模型各按 UltraFeedback 提示成对抽取，比较 DPO/SimPO 与 ArmoRM/PairRM 切片；输出偏好胜率和 loss 收敛不是一回事。奖励依赖参考、前缀、打分及正则假设，不能把参考偏差视为局部人类语义判分，同等生成与评价费用应另核。

### [GAF: Gaussian Action Field as a Dynamic World Model for Robotic Manipulation](https://arxiv.org/html/2506.14135v1)

v1 §§3.2–3.3、§4 Tables 1–2/Fig.6。共同的 4D Gaussian 状态允许从同一表示渲染当前与未来、读取初始动作；动作仍用图像与动作提议进一步修正。RLBench 九个受控任务中，场景渲染增量用 PSNR/SSIM/LPIPS，执行看任务成功；同时移除几何、观测分支和动作先验的消融不能独立归因，Fig.6 初始动作在接触附近仍可出现不可行的预测。重建、多视图推理和动作修正都付费；保独立传感、动作可行性与控制验收，不从图像质量批准实际部署。

### [Decoupled Classifier-Free Guidance for Counterfactual Diffusion Models](https://arxiv.org/html/2506.14399v1)

v1 §§3–4 Eq.16/Fig.1、App.D.2/表 A.3–4 中的非医疗图像证据。全局 guidance 对所有条件同向增强会带来属性联动；作者按已给出的图把被干预者与其后代划到一组，与应保持的属性走不同权重，推导假设组间给定 latent 的条件独立。CelebA-HQ 分目标 AUROC、非目标漂移和反向编辑的 MAE/LPIPS；加大不变组指导仍可压制目标编辑，最优权重未知。独立审计图和标签、原图保持与算力，并非模型通过生成图像识别真实因果。

### [Sharp Generalization Bounds for Foundation Models with Asymmetric Randomized Low-Rank Adapters](https://arxiv.org/pdf/2506.14530v1)

v1 PDF §§2–3 Theorems 1–2、§5。固定一个随机低秩因子而训练另一半，把一次抽到的因子作为 bound 中的随机性，和多次随机取样平均的 gap 分开。上界有架构、范数、激活/损失与抽样假设，标记的是随机一般化差距随 rank/样本量及置信条件的界，不是直接把该 gap 写成所需训练样本数；下界证明一类构造可达到样本量阶，不授每个任务同样超参数最优。常数、网络条件和有限实证使其不是生产模型 rank 配方。

### [Reparameterized LLM Training via Orthogonal Equivalence Transformation，v3](https://arxiv.org/html/2506.08001v3)

本日 Replacement v3 对照 [v2](https://arxiv.org/html/2506.08001v2) §4；两侧正交保持奇异值和优化主方法早已公开。本次新增 Fig.6/7 对 Llama-60M、POET/AdamW/Muon 的谱形与球面能量观察；小模型同设置的轨迹能提示谱与能量不必同步，且不是泛化原因。v3 PDF p.8 的归一化熵公式字面为正号乘 `sum p log p`，与文中“越大越均匀”方向不一致，不自行猜测画图代码，不能从节点图认证熵的定量结论。对固定/适当独立随机正交操作的分布不变论证不外推数据依赖变换；实际 approximate 正交性也有误差。不修改旧首公开日期或 Books，仅记新实证与两点边界；可接受作者勘误或确版分析后定点恢复。

### [Chain-of-Thought Reasoning In The Wild Is Not Always Faithful，v4](https://arxiv.org/html/2503.08679v4)

本日 Replacement v4 §§2.1–2.2 Fig.2、App.A，对照 [v3](https://arxiv.org/html/2503.08679v3) §2 Fig.2。核心仍是同一对普通比较问题的答案一致性：有成对金标、同抽样条件与偏差阈值时才计算触发。v4 重建为 4,834 对并扩大模型/模式；同为 Sonnet 3.7 1,024 thinking-token 的旧 3.2% 与新 2/4,834（约 0.04%）不能解读成同人口下的行为降幅，作者在 App.A 也明确反查旧问题来源。Gemini 2.5 Pro 本节印出 7 对配 4.9%，与摘要 0.14% 及明确分母 4,834 不符，不照录冲突百分比。更大的 thinking 预算也能改变 Unknown vs 作答人口；显式过程可作为受限监控信号，不承担证明隐状态、真实机制或产品安全。这里保修订的评价身份及反侧，不展示有害案例或诱导方法。

### [Improving LoRA with Variational Learning](https://arxiv.org/html/2506.14280v1)

v1 §§4–5，Tables 2–3、App.A.3。不把不确定性估计视作任意多一份 LoRA：IVON 近似后验可只部署均值，也可在解码时分配候选给后验样本；选择不确定性剪裁时还改变后验分布。GSM8K/CoNaLa 的所测 Qwen-2.5-3B 方案，均值或 AdamW 采 32 个输出，后验组 4 个参数样本×8 个输出，随后做任务指定投票或 MBR；同候选数并不使权重采样/成对评估/实际 wall time 相同。作者还分别测 NLL、ECE 与准确率，语法或 data-flow 指标不认证真实程序行为，不由小模型训练或少量队列承诺通用校准。

### [Latent Action Diffusion for Cross-Embodiment Manipulation](https://arxiv.org/html/2506.14608v1)

v1 §§3–4/Figs.2–3。对手和夹爪的控制量根据已构造的配对进行 retargeting，训练带本体身份的 encoder/decoder，并在中间 latent 学同一条动作策略；这不是直接拷贝 motor 命令或让模型自行发现物理等价。已配对型态的受限抓取/操作对照表明共享可能有正或弱收益，算上配对与动作重建、部署 decoder 校准、接触或饱和失败；已覆盖本体的结果不能批准未知 morphology、未配对迁移或跳过安全控制。

### [Optimizing Length Compression in Large Reasoning Models](https://arxiv.org/html/2506.14755v1)

v1 §§2–3、Fig.3、§4、消融。另一个模型为已有可核答案的可见长轨迹标出压缩前缀，从总长度压力分出一项只对结束标记的奖励。该位置许可只约束模型何时结束文本，不保证早期文本就是内部计算充分证据，也不证明后续检查从不挽救错误。受测数学题与模型给质量—长度取舍，长度显著下降伴准确率下降；提取器、验证、训练/搜索及新题质量回归均须计费，不将节 token 等同完整请求净延迟。

## 5. 缺口与下一步

以下为本窗终态保留项，分别限制日期、证据或覆盖，不支持一般性能、安全或无遗漏的结论。
- 外部保留项：Z.ai 官方 Research 目录不到 2025-06；MiniMax 旧 Agent Tech Blog 当期全档不可见。两项需有可见日期的官方历史切片或新出现的具名发布原件才定点恢复；不作零候选或覆盖无遗漏依据，不影响已核 Hailuo 02。
- 来源侧授权保留：腾讯混元整源及 OpenReview FDruZlKWUb 停查。不访问、不替代、不据缺失作覆盖或 Books 断言；只有用户明确解除对应停查才重开该来源切片或这一单件。
- 另一个独立日期信号：ByteSampler 同名 TokShop 若以后有可核的更早公开完整版，才以该原件定点重开 ByteSampler 首公开判断；当前没有确认更早的证据，不改已核 arXiv 事件。
- 中心主张保留：[S4C](https://arxiv.org/html/2506.14158v1) §3.2 Eq.12 的无偏条件与报告作者的整体无损措辞冲突；只接受确版勘误、可核等价论证或核验过的实际执行作为恢复材料。不支持无损、速度或 Books；正面证据仅是该作者实验里候选树设计。POET 和 CoT v4 的印刷不一致也只在各自精确版限定结论，不转用冲突指标。

## 6. 复核

复核者：audit_20250619（日级独立复核）；root（首批及后批准入）；day_20250619（Ch11／Ch36 非写入者写后）。

结论：通过

独立核对 46 家族的证据位置及处置，包含 arXiv 39 项 New、1 项 Cross、2 项 Replacement 与 4 项机构原始发布。抽检 Batch-Max 比较口径、航空 SQL 的实际语义指标及具名版本排除，并复核 S4C Eq.12 争议隔离；不触碰停查来源。修正 MobiEdit 双侧差分、VideoMAR 同阶段开关对照、CDP 三种子与单种子退化实验，以及停查身份和 ByteSampler 首公开线索的区分。Ch11／Ch36 确认实际改动与边界，未复现作者或产品实验；V3 机器校验另核结构及一致性。
