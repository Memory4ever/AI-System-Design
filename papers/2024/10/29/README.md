# Daily Research — 2024-10-29

**规范：** V3
**窗口：** 2024-10-28 ～ 2024-10-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:57:59+08:00

## 1. 结论

- BitPipe 用两条相反 V 形排程减少同步流水空档，阶段对应的梯度仍要在同一轮归并。Ch38 补入权重副本、跨节点通信与迭代边界。
- COAT 和 TesseraQ 改变不同的数值对象。前者分别压缩 Adam 状态及训练中的保存激活，后者离线拟合权重量化，按块逐步固定 rounding。Read-ME 改模型路由后获可预测的专家访问，不代表原模型缓存自然命中。
- 视频生成复用相邻去噪计算和视频理解保留时间证据是两个设计问题。FasterCache 单独估计 CFG 差值，VideoWebArena 观察到教程不总能转成执行成绩，实验各依原模型和帧预算。

原榜有 641 个位置（314 New、66 Cross、261 Replacement）。收录 69 个材料家族，New 49、Cross 5、既有 arXiv 的重要修订 13、独立项目事件 2。已深入审阅 38 项、标准审阅 31 项。Books 实际整合 1 项、已有具体覆盖 2 项、66 项仅报告。非作者独立复核已通过，外部保留项及定点重开条件见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)及 [PyPI](https://pypi.org/pypi/openai/json)，域内日期段 10-23→10-29 和上传历史。 | 受阻 | 可读段未见技术交付，完整当期研究目录未恢复。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[新闻](https://www.anthropic.com/news)、[API 日志](https://platform.claude.com/docs/en/release-notes/overview)和 [SDK](https://pypi.org/pypi/anthropic/json)的目标日切片。 | 受阻 | 已知 10-22 发布与后到桌面交付分开，旧日历不全。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex 10-28](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_28_2024)。 | 受阻 | Vertex 有实际说明，缺时区和同期可读发布物，历史研究目录仍缺。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR Blog p10](https://ai.meta.com/blog/?page=10)、[工程月档](https://engineering.fb.com/2024/10/)及 Models/Stack 两代 wheel 静态差分。 | 受阻 | 精确项目已核，完整 Publications 旧日档及先前停止的权重历史保留。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/)、Qwen2-VL 公开事件和 [72B 旧工件](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)。 | 受阻 | #490 只变两依赖 pin，完整旧工程日档未恢复。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[历史 API](https://api-docs.deepseek.com/updates/)、[V2 主线日片](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-10-27&until=2024-10-29)、V2.5 与 Janus 具名身份。 | 受阻 | 所查渠道没有新的模型或 API 角色，当期研究日档缺。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04、[作者仓](https://github.com/MoonshotAI)。 | 已检查 | 可见夹界内无已证新公告。 |
| SRC-TENCENT-HUNYUAN | 用户要求保持整源及已识别同身份停止。 | 受阻 | 用户明确解除后定点重开。 |
| SRC-ZAI | [Research p1](https://www.zhipuai.cn/zh/research)／p2、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布日志](https://docs.z.ai/release-notes/new-released)，CogVideo/GLM-4/Voice 的具名 PR 与主线。 | 受阻 | #32 合入与撤销均证，旧 Research 完整日档缺。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)及 [2024 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 0/20/40/60。 | 受阻 | 论文实得 47/52、博文 2/31，按实际停页保留缺口。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[仓库发布](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆模型历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 10-28。 | 受阻 | Character-Fiction 面向特定场景，缺结构、训练及对照，当期日档未得。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)、[作者仓](https://github.com/XiaomiMiMo)及 [首批稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该研究系列启动在本窗后。 |
| SRC-MINIMAX | [英文技术](https://www.minimax.io/blog)、[中文技术](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)与双语 News 数据页 8/9/10。 | 受阻 | 两路 6/5/0，历史技术档不全。 |
| SRC-ARXIV | [Monday 原榜](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new)为 314 New、66 Cross、261 Replacement，15:49:28Z 同字节。按指定主题、官方位置与 exact v1/vN 审阅，另用 DOI/OAI 对照。 | 已检查 | 重要更正、撤回和主题停点见论文侧记。 |
| 补检：[DataCite 与 OAI](https://api.datacite.org/dois?client-id=arxiv.content) | 755/0 原登记页，指定类别 299 与原榜互核。官方 OAI cs 单日 1,037 实体，无续页。 | 已检查 | 注册、元数据更新和正式公告分别判断。 |

[来源原件与停止点](../_sources/daily-20241029/SOURCE_NOTES.md) · [精确论文身份与筛选](../_sources/daily-20241029/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mixture of Parrots: Experts improve memorization more than reasoning](https://arxiv.org/html/2410.19034v1) | 2024-10-28 | 增加专家容量时更先改善记忆型任务；固定活跃宽度时，推理不随总参数同比改善。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 受限的总量／活跃容量反证，与已有 MoE 容量分账共存 |
| [Infogent: An Agent-Based Framework for Web Information Aggregation](https://arxiv.org/html/2410.19054v1) | 2024-10-28 | 分开规划普通检索、抽取出处和聚合，比较直接检索与视觉导航的额外损失。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 两个既定接口下的检索归因 |
| [Newton Losses: Using Curvature Information for Learning with Differentiable Algorithms](https://arxiv.org/html/2410.19055v1) | 2024-10-28 | 让可微规划输出用局部曲率修正训练监督。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限可微算法及局部曲率条件 |
| [ReasonAgain: Using Extractable Symbolic Programs to Evaluate Mathematical Reasoning](https://arxiv.org/html/2410.19056v1) | 2024-10-28 | 用同一可检查数学程序重新采样题目，拆解题目熟悉性和规则迁移。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 对照由可检查题形决定 |
| [BIFRÖST: 3D-Aware Image compositing with Language Instructions](https://arxiv.org/html/2410.19079v1) | 2024-10-28 | 让相对深度和放置框共同条件化普通图像合成。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 特定目标融合与输入依赖 |
| [VideoWebArena: Evaluating Long Context Multimodal Agents with Video Understanding Web Tasks](https://arxiv.org/html/2410.19100v1) | 2024-10-28 | 教程事实保留和把教程技能迁到普通网页是不同量。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 教程帮助的受限反证 |
| [TesseraQ: Ultra Low-Bit LLM Post-Training Quantization with Block Reconstruction](https://arxiv.org/html/2410.19103v1) | 2024-10-28 | 逐步硬化块内的逐权重 rounding 并保未确定变量联合拟合。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 具体 PTQ 重构与校准开销 |
| [RSA-Control: A Pragmatics-Grounded Lightweight Controllable Text Generation Framework](https://arxiv.org/html/2410.19109v1) | 2024-10-28 | 让输出控制强度响应当前上下文而不是全程固定加权。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 有限普通生成的推理控制 |
| [MoGe: Unlocking Accurate Monocular Geometry Estimation for Open-Domain Images with Optimal Training Supervision](https://arxiv.org/html/2410.19115v1) | 2024-10-28 | 将单图形状和绝对尺度／原点分开监督。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限估计协议及数据分布 |
| [Read-ME: Refactorizing LLMs as Router-Decoupled Mixture of Experts with System Co-Design](https://arxiv.org/html/2410.19123v1) | 2024-10-28 | 把每层动态 MoE 路由改成首部一次决定的跨层专家索引。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 新的局部模型布局和受限服务实现 |
| [Hybrid Preferences: Learning to Route Instances for Human vs. AI Feedback](https://arxiv.org/pdf/2410.19133v1) | 2024-10-28 | 给人标与模型标分配同预算的偏好样本，追踪下游奖励模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 人标配置的受限比较 |
| [AlignCap: Aligning Speech Emotion Captioning to Human Preferences](https://arxiv.org/html/2410.19134v1) | 2024-10-28 | 情绪描述中分别评声音内容和偏好排序的损失。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 限定语音与评分人口 |
| [PDL: A Declarative Prompt Programming Language](https://arxiv.org/html/2410.19135v1) | 2024-10-28 | 让提示、程序状态和可视化 trace 共用显式声明式结构。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 一种提示程序表示及 trace 界面 |
| [Initialization Matters: On the Benign Overfitting of Two-Layer ReLU CNN with Fully Trainable Layers](https://arxiv.org/html/2410.19139v1) | 2024-10-28 | 两层都训练时，输出层初始化改变特征增长与噪声学习相对顺序。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 受限网络的训练动态反证 |
| [Structured Diffusion Models with Mixture of Gaussians as Prior Distribution](https://arxiv.org/html/2410.19149v1) | 2024-10-28 | 以混合先验分开不同模式的扩散参考路径。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 明确训练分布的生成对照 |
| [MAP: Multi-Human-Value Alignment Palette](https://arxiv.org/html/2410.19198v1) | 2024-10-28 | 多属性偏好用可行边界和原始对偶把奖励权重与用户约束区分。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 特定属性评价和约束优化 |
| [No Free Lunch: Fundamental Limits of Learning Non-Hallucinating Generative Models](https://arxiv.org/html/2410.19217v1) | 2024-10-28 | 仅有真训练样本时仍可无法识别所有有效生成支持。3 + 2 + 3 = 8 | 深入完成 | 仅报告 · 形式学习假设下的反证 |
| [Learning Diffusion Policies from Demonstrations For Compliant Contact-rich Manipulation](https://arxiv.org/html/2410.19235v1) | 2024-10-28 | 让操作策略同时预测位姿和接触刚度以追踪接触力。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 限定常规接触任务 |
| [Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning](https://arxiv.org/html/2410.19258v1) | 2024-10-28 | 按注意头角色重新分配保留的 KV token 数。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任)，保头粒度、配额和实际驻留边界 |
| [Ripple: Accelerating LLM Inference on Smartphones with Correlation-Aware Neuron Management](https://arxiv.org/html/2410.19274v1) | 2024-10-28 | 用共激活邻近存储和缓存降低手机从闪存按需读取的随机开销。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 特定端侧存储和稀疏条件 |
| [Fictitious Synthetic Data Can Improve LLM Factuality via Prerequisite Learning](https://arxiv.org/html/2410.19290v1) | 2024-10-28 | 先学监督样本先决知识，再将后训练内容和任务技能拆开。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 训练信息来源的局部反证 |
| [Flow Generator Matching](https://arxiv.org/html/2410.19310v1) | 2024-10-28 | 用流模型蒸馏的一步生成器分开训练轨迹目标和最终质量。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 受限生成器蒸馏分支 |
| [COAT: Compressing Optimizer states and Activation for Memory-Efficient FP8 Training](https://arxiv.org/html/2410.19313v1) | 2024-10-28 | 优化器状态动态范围与被保存激活的分组维度需分别量化。3 + 2 + 3 = 8 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#optimizer-state-的量化误差会沿时间累积)，本次仅有原型对照 |
| [FairMT-Bench: Benchmarking Fairness for Multi-turn Dialogue in Conversational LLMs](https://arxiv.org/html/2410.19317v1) | 2024-10-28 | 把跨回合公平诊断分成语境、交互和指令取舍。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 现有 Ch66 的评价人口条件下的样本结构 |
| [Two are better than one: Context window extension with multi-grained self-injection](https://arxiv.org/html/2410.19318v1) | 2024-10-28 | 沿自注入层级传回生成的上下文摘要，避免仅加窗长。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 限定摘要型上下文配置 |
| [Simpler Diffusion (SiD2): 1.5 FID on ImageNet512 with pixel-space diffusion](https://arxiv.org/html/2410.19324v1) | 2024-10-28 | 在像素扩散下选择 patch 分解、通道和 token 的预算而不是先改 latent。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 给定图像任务和模型算力的对照 |
| [AgentSense: Benchmarking Social Intelligence of Language Agents through Interactive Scenarios](https://arxiv.org/html/2410.19346v1) | 2024-10-28 | 将互动任务的公开目标、隐含推理和多回合目标分别评估。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定脚本社会互动的测量 |
| [pEBR: A Probabilistic Approach to Embedding Based Retrieval](https://arxiv.org/html/2410.19349v1) | 2024-10-28 | 在嵌入检索中用不同 query 条件分位数决定阈值。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 给定嵌入及索引人口的工作点 |
| [FasterCache: Training-Free Video Diffusion Model Acceleration with High Quality](https://arxiv.org/html/2410.19355v1) | 2024-10-28 | 视频扩散跨时间复用特征，并单独对近似 CFG 差值做频率安排。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 有限采样日程和视频模型的计算折衷 |
| [BitPipe: Bidirectional Interleaved Pipeline Parallelism for Accelerating Large Models Training](https://arxiv.org/html/2410.19367v1) | 2024-10-28 | 同步迭代中用两套互为反向的 V 形虚拟 stage 排程分摊空档。3 + 2 + 3 = 8 | 深入完成 | 整合 `TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages) |
| [An Auditing Test To Detect Behavioral Shift in Language Models](https://arxiv.org/html/2410.19406v1) | 2024-10-28 | 部署前后行为分布以重复采样和可控误报检验，配容忍阈值。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 受限行为检测阈值及固定测试流 |
| [ShifCon: Enhancing Non-Dominant Language Capabilities with a Shift-based Contrastive Framework](https://arxiv.org/html/2410.19453v1) | 2024-10-28 | 只在内部语言子空间较接近时迁移，并恢复目标语言输出表示。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限语种的训练表征选点 |
| [Computational Bottlenecks of Training Small-scale Large Language Models](https://arxiv.org/html/2410.19456v1) | 2024-10-28 | 小模型短序列训练中分开算力、显存与多 GPU 通信瓶颈的实际位置。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 受配置和训练人口限制的实测 |
| [EDGE: Enhanced Grounded GUI Understanding with Enriched Multi-Granularity Synthetic Data](https://arxiv.org/html/2410.19461v1) | 2024-10-28 | 把 GUI 数据的同屏多粒度标注对照与动作执行区分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只采 benign 屏幕感知指标 |
| [Graph Linearization Methods for Reasoning on Graphs with Large Language Models](https://arxiv.org/html/2410.19494v1) | 2024-10-28 | 图序列化保哪种邻接会改变可供 Transformer 消费的信息。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受控图编码的输入几何 |
| [SWITCH: Studying with Teacher for Knowledge Distillation of Large Language Models](https://arxiv.org/html/2410.19503v1) | 2024-10-28 | 教师对学生生成段的不同意见只用于选定的轨迹点。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 限定的数据蒸馏和教师开销 |
| [Bongard in Wonderland: Visual Puzzles that Still Make AI Go Mad?](https://arxiv.org/html/2410.19546v1) | 2024-10-28 | 给识别视觉概念与由该概念判新样例分别计错。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 配对视觉概念诊断 |
| [Connecting Joint-Embedding Predictive Architecture with Contrastive Self-supervised Learning](https://arxiv.org/html/2410.19560v1) | 2024-10-28 | JEPA 训练中把预测一致性与防止特征秩塌缩分成不同项。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 受限视觉预训练的非塌缩证据 |
| [A distributional simplicity bias in the learning dynamics of transformers](https://arxiv.org/html/2410.19637v1) | 2024-10-28 | 对相同文本的不同阶交互构造可控训练副本，校验模型何时继续学高阶。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 分布级而非任务表征的诊断 |
| [APRICOT: Active Preference Learning and Constraint-Aware Task Planning with LLMs](https://arxiv.org/html/2410.19656v1) | 2024-10-28 | 先主动询问偏好以减少未知项，再独立验证可达作业条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定场景的规划验证 |
| [DiffGS: Functional Gaussian Splatting Diffusion](https://arxiv.org/html/2410.19657v1) | 2024-10-28 | 将 Gaussian splat 从离散点集改为可生成、可重新采样的连续函数。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限资产人口与表示开销 |
| [Learning the Regularization Strength for Deep Fine-Tuning via a Data-Emphasized Variational Objective](https://arxiv.org/html/2410.19675v1) | 2024-10-28 | 用数据加权的变分目标在训练时选择先验强度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 给定预训练骨干的参数选择证据 |
| [MILES: Making Imitation Learning Easy with Self-Supervision](https://arxiv.org/html/2410.19693v1) | 2024-10-28 | 单示范后只在已验证可接回示范的扰动路径增加数据。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定机械台架的行为克隆 |
| [Less is More: Extreme Gradient Boost Rank-1 Adaption for Efficient Finetuning of LLMs](https://arxiv.org/html/2410.19694v1) | 2024-10-28 | Rank-1 LoRA 基学习器逐轮合回权重，再用后续差额接续。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 分阶段适配组合的有限成本对照 |
| [TimeSuite: Improving MLLMs for Long Video Understanding via Grounded Tuning](https://arxiv.org/html/2410.19702v1) | 2024-10-28 | 把视觉 token 压缩、时间坐标和带区间证据的 caption 训练分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限视频与帧预算 |
| [2D-DPO: Scaling Direct Preference Optimization with 2-Dimensional Supervision](https://arxiv.org/html/2410.19720v1) | 2024-10-28 | 段级监督和多项偏好互为两轴，token 学习只继承给定一段的信号。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 给定标注方式及学习目标的对照 |
| [Counting Ability of Large Language Models and Impact of Tokenization](https://arxiv.org/html/2410.19730v1) | 2024-10-28 | 字符是否在同一 token 中会改变计数任务的输入状态。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限 tokenization 干预 |
| [Rethinking Visual Dependency in Long-Context Reasoning for Large Vision-Language Models](https://arxiv.org/html/2410.19732v1) | 2024-10-28 | 固定总上下文后按内容剥离测试视觉提供的额外信息。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 固定问题和图文分布测试 |
| [Model merging with SVD to tie the Knots](https://arxiv.org/html/2410.19735v1) | 2024-10-28 | 合并 LoRA 时先用共同 SVD 子空间对齐任务表示。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定 LoRA 身份与数据的合并 |
| [MMAU: A Massive Multi-Task Audio Understanding and Reasoning Benchmark](https://arxiv.org/html/2410.19168v1) | 2024-10-28 | 语音、音乐和环境声音的推理任务用不同人口保存。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受控音频能力和题库角色 |
| [Fully First-Order Methods for Decentralized Bilevel Optimization](https://arxiv.org/html/2410.19319v1) | 2024-10-28 | 用完全一阶的局部量估计双层超梯度，再做去中心跟踪。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定双层理论与原型 |
| [Learned Reference-based Diffusion Sampling for multi-modal distributions](https://arxiv.org/html/2410.19449v1) | 2024-10-28 | 用学习的混合参考为稀有模式提供更合适的采样起点。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限多峰采样与初次参考成本 |
| [Take Caution in Using LLMs as Human Surrogates: Scylla Ex Machina](https://arxiv.org/html/2410.19599v1) | 2024-10-28 | 用同一人为设定的游戏分布反证把模型当作人类替身。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 具名模型、人群与卷入协议的评估 |
| [Improving Stochastic Cubic Newton with Momentum](https://arxiv.org/html/2410.19644v1) | 2024-10-28 | 用动量减缓三次正则二阶方法的小批量方差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 给定收敛条件及样本预算 |
| [Investigating Hallucinations in Pruned Large Language Models for Abstractive Summarization · 3 版](https://arxiv.org/html/2311.09335v3) | 2024-10-28 | 扩大人工摘要评估人口后仍需分别看不同底座的结论。重要修订，不重复评分 | 深入完成 | 仅报告 · 仅采用本版扩大／重做的人评 |
| [DiffuserLite: Towards Real-time Diffusion Planning · 5 版](https://arxiv.org/html/2401.15443v5) | 2024-10-28 | 为多层规划补路径组件和开销边界。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版新增条件和层级对照 |
| [Diffusion-Based Neural Network Weights Generation · 2 版](https://arxiv.org/html/2402.18153v2) | 2024-10-28 | 权重生成从单模型方法扩到数据集条件与任务级适配。重要修订，不重复评分 | 深入完成 | 仅报告 · 特定任务的生成式初始化 |
| [Videoshop: Localized Semantic Video Editing with Noise-Extrapolated Diffusion Inversion · 3 版](https://arxiv.org/html/2403.14617v3) | 2024-10-28 | 补 AnimateLCM 上的视频局部编辑适配观察。重要修订，不重复评分 | 深入完成 | 仅报告 · 限新增迁移，不泛化编辑模型 |
| [Language Models Need Inductive Biases to Count Inductively · 2 版](https://arxiv.org/html/2405.20131v2) | 2024-10-28 | 计数中的序位辅助和未见词表约束分别诊断。重要修订，不重复评分 | 深入完成 | 仅报告 · 新增合成诊断及有限表达条件 |
| [Transformers need glasses! Information over-squashing in language tasks · 2 版](https://arxiv.org/html/2406.04267v2) | 2024-10-28 | 补位置编码和提示形式如何改变 oversquashing 观测。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版新增有界替代解释 |
| [Sparse Diffusion Policy: A Sparse, Reusable, and Flexible Policy for Robot Learning · 2 版](https://arxiv.org/html/2407.01531v2) | 2024-10-28 | 补稀疏扩散路由在 Adroit 和同表窄基线的对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 限定新增测试人口 |
| [Human-like Episodic Memory for Infinite Context LLMs · 2 版](https://arxiv.org/html/2407.09450v2) | 2024-10-28 | 在事件式 KV 检索补跨基座运行与显存分账。重要修订，不重复评分 | 深入完成 | 仅报告 · 同机制新增运行和复用证据 |
| [Benchmarking and Building Zero-Shot Hindi Retrieval Model with Hindi-BEIR and NLLB-E5 · 2 版](https://arxiv.org/html/2409.05401v2) | 2024-10-28 | 把 LoRA 的作用从多种训练数据同时变化中拆出。重要修订，不重复评分 | 深入完成 | 仅报告 · 只采同配方的负向／异质证据 |
| [Representational Analysis of Binding in Language Models · 3 版](https://arxiv.org/html/2409.05448v3) | 2024-10-28 | 补绝对位置与相对次序的区分检验。重要修订，不重复评分 | 深入完成 | 仅报告 · 不采用撤回版，保新对照 |
| [One-shot World Models Using a Transformer Trained on a Synthetic Prior · 2 版](https://arxiv.org/html/2409.14084v2) | 2024-10-28 | 给一次估计世界模型补 reward 分布和先验搜索限制。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版仅新增的模型偏差分析 |
| [On Designing Effective RL Reward at Training Time for LLM Reasoning · 2 版](https://arxiv.org/html/2410.15115v2) | 2024-10-28 | 在训练期奖励与搜索之外补 PPO 样本批量的独立尺度。重要修订，不重复评分 | 深入完成 | 仅报告 · 本版新 batch 因子及受控数学 |
| [Beyond Conformal Predictors: Adaptive Conformal Inference with Confidence Predictors · 3 版](https://arxiv.org/html/2409.15548v3) | 2024-10-28 | 非交换条件下明确预测集的大小／误差差额与可稳健覆盖的前提。重要修订，不重复评分 | 深入完成 | 仅报告 · 新限制和实验证据，范围为方法比较 |
| [Llama Stack 0.0.47：本地评测原型进入官方 wheel](https://pypi.org/pypi/llama-stack/0.0.47/json) | 2024-10-28 | 使先前仅合流的评测 provider 可随包安装，训练与数据 ID 接口亦逐项对读。重要修订，不重复评分 | 深入完成 | 仅报告 · 特定发行产物和运行契约 |
| [GLM-4-Voice：合入强制量化后恢复普通设备放置](https://github.com/zai-org/GLM-4-Voice/commit/e4fb10a6fb053b2da73ec04a4902bb081598aa74.patch) | 2024-10-28 | 实际短暂合入固定 GPU 和 NF4 后将相关加载恢复，界定主线兼容状态。重要修订，不重复评分 | 深入完成 | 仅报告 · 具名实现的撤销及适配边界 |

## 4. 证据与知识整合

### [Mixture of Parrots: Experts improve memorization more than reasoning](https://arxiv.org/html/2410.19034v1)

原榜 [New #19](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item19)。§§3.2–3.3/§4 Fig.4–5 比最短路径、封闭检索，分别改变活跃隐藏宽度与专家数；§5 比相近训练预算的模型。合成图与电话簿区分训练命中和未见泛化，不由专家数量推任意推理收益。

### [Infogent: An Agent-Based Framework for Web Information Aggregation](https://arxiv.org/html/2410.19054v1)

原榜 [New #20](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item20)。§§4.1–4.3/Fig.1 将搜索决策、抽取结果和已有证据合并分责。§§5.1–5.2/Tables2–5 的 FRAMES API 与良性 AssistantBench 视觉条件不是同一任务；各自核返回证据、人类遗漏与交互预算。

### [Newton Losses: Using Curvature Information for Learning with Differentiable Algorithms](https://arxiv.org/html/2410.19055v1)

原榜 [New #21](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item21)。§§3.2–3.3 在可微软排序、软最短路的输出空间作带阻尼 Newton 目标更新，其余网络仍用梯度。§§4.1–4.4 分排名、路径、消融与开销；近似曲率、求解和规模影响净收益。

### [ReasonAgain: Using Extractable Symbolic Programs to Evaluate Mathematical Reasoning](https://arxiv.org/html/2410.19056v1)

原榜 [New #22](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item22)。Fig.1 提取并验证可执行程序，改变输入输出保持关系。§§3.1–3.3/Table1 分 GSM8K、MATH 及人工对照，程序有误或题目生成差异也会影响分数。只采用受控题诊断。

### [BIFRÖST: 3D-Aware Image compositing with Language Instructions](https://arxiv.org/html/2410.19079v1)

原榜 [New #29](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item29)。§§3.1–3.3/Figs.2–6 分离 2.5D 空间位置估计、深度与遮挡以及缺图合成，视频监督在 AnyDoor 已使用。合成对象空间和作者视觉比较只能说明场景范围，不能推精确三维几何。

### [VideoWebArena: Evaluating Long Context Multimodal Agents with Video Understanding Web Tasks](https://arxiv.org/html/2410.19100v1)

原榜 [New #35](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item35)。§§3.1–3.5 按文字与图像教程形成配对题，后续实验分别测 WebArena、VisualWebArena 的良性任务。出现有教程反而退化的配置；保持视频长度、任务与验证人口，未认证实际网页执行。

### [TesseraQ: Ultra Low-Bit LLM Post-Training Quantization with Block Reconstruction](https://arxiv.org/html/2410.19103v1)

原榜 [New #37](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item37)。§3.2/Alg.1 在协同拟合块输出时固定更确定的 rounding，余下保持软判并重新拟合；前置变换和 §3.3 的 scale tuning 单列。§4/Tables1–4 区分 W2A16、低激活精度与 Llama-3.2 小模型评测，实际 GPU 路径的时延另见 §4.5/Table8，不从 perplexity 推通用速度。

### [RSA-Control: A Pragmatics-Grounded Lightweight Controllable Text Generation Framework](https://arxiv.org/html/2410.19109v1)

原榜 [New #39](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item39)。§§3.1–3.3 用虚拟听者比较目标属性和干扰属性，单独调说话者理性参数。§4 分普通可读性和防护性指标、计算额外概率及模型范围；代理改善不能代内容一致和真实偏好。

### [MoGe: Unlocking Accurate Monocular Geometry Estimation for Open-Domain Images with Optimal Training Supervision](https://arxiv.org/html/2410.19115v1)

原榜 [New #42](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item42)。§§3.1–3.3 以仿射不变 point map 消除训练集合尺度、深度原点差，局部/整体约束分别设计；§4 分 point map、depth、FoV 和不同训练混合。局部比例约束不代表透明物、遮挡或绝对距离恢复。

### [Read-ME: Refactorizing LLMs as Router-Decoupled Mixture of Experts with System Co-Design](https://arxiv.org/html/2410.19123v1)

原榜 [New #46](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item46)。§§2.3/4.1–4.2 把预路由、专家对齐、首层首次读与后续搬运重叠独立对照。§5 仅作者改造的模型和冷近邻实验，不声称给任意 MoE 无改权适配、全命中或线上 SLO。

### [Hybrid Preferences: Learning to Route Instances for Human vs. AI Feedback](https://arxiv.org/pdf/2410.19133v1)

原榜 [New #49](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item49)。精确 v1 PDF §§2.1–2.3/Fig.1 和 §§4.1–4.3。用 paired MultiPref 学组合表现预测器，在既定人标总量选择例子后测 reward 模型；作者再用三个数据集模拟选择。人群、标签成本和评价目标决定比较，选择器分数不是每个实例真值。

### [AlignCap: Aligning Speech Emotion Captioning to Human Preferences](https://arxiv.org/html/2410.19134v1)

原榜 [New #50](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item50)。§§3.1–3.2/Fig.4 分离语音/文本表示蒸馏和候选描述偏好，对所用语音 caption 语料与评分器比较。听到与模型描述有重合并不是识别所有个体情绪。

### [PDL: A Declarative Prompt Programming Language](https://arxiv.org/html/2410.19135v1)

原榜 [New #51](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item51)。§§3–5 将 provider 原提示、block 数据和值读出分开，在普通 RAG/互动例核可见步骤；语言表达方式不提供程序安全、工具权限和供应商等价。

### [Initialization Matters: On the Benign Overfitting of Two-Layer ReLU CNN with Fully Trainable Layers](https://arxiv.org/html/2410.19139v1)

原榜 [New #53](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item53)。§§3–4.3/Fig.2 给定两层 ReLU CNN、合成信号与噪声模型，比较固定／真实训练输出权重的大、小尺度。压低非凸误差的阈值依模型和初始化，不能外推深 Transformer。

### [Structured Diffusion Models with Mixture of Gaussians as Prior Distribution](https://arxiv.org/html/2410.19149v1)

原榜 [New #57](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item57)。§§4.1–4.2 改终端参考，模式分配和去噪学习各有责任。Tables1–3 合成多峰、真实应用与小图像评估分开，模式初估不准会改变结果，保标准高斯基线。

### [MAP: Multi-Human-Value Alignment Palette](https://arxiv.org/html/2410.19198v1)

原榜 [New #81](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item81)。理论写明给定 reward、KL 约束和可行条件，再比较不同目标下的 Pareto 操作点。观测人群和奖励器漂移会改可行域，不以合成评价代表真实个体价值。

### [No Free Lunch: Fundamental Limits of Learning Non-Hallucinating Generative Models](https://arxiv.org/html/2410.19217v1)

原榜 [New #92](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item92)。作者定义可行事实小集合、任务条件及概率事件，证明两假设亦可不可学，再用有限 VC 事实类给出正向条件。概率错误定义与 LLM 开放事实不同，既不证明人群幻觉率也无通用“不可消除”断言。

### [Learning Diffusion Policies from Demonstrations For Compliant Contact-rich Manipulation](https://arxiv.org/html/2410.19235v1)

原榜 [New #102](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item102)。方法/受控台架在同样普通物件和接触任务比较 pose-only 与可变柔顺。扩散输出、力反馈和低层执行条件分开，未认证真实环境安全或任意工件。

### [Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning](https://arxiv.org/html/2410.19258v1)

原榜 [New #115](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item115)。§3.2/Eq.4 基础保留与跨层浮动份额分开，按检索和推理头校准优先级，GQA 实际共享对象另核。§4 的 LongBench/受控检索测量不授稳定所有上下文，物理字节和尾延迟需实测。

### [Ripple: Accelerating LLM Inference on Smartphones with Correlation-Aware Neuron Management](https://arxiv.org/html/2410.19274v1)

原榜 [New #119](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item119)。§§4–5 把校准邻接、在线合并读及段缓存分开，额外读入非活跃权重与更少小 I/O 是折衷。受测 UFS 手机、ReLU 稀疏和具名模型限定范围，容量比不等整机功耗或一般吞吐。

### [Fictitious Synthetic Data Can Improve LLM Factuality via Prerequisite Learning](https://arxiv.org/html/2410.19290v1)

原榜 [New #125](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item125)。§§3.2–3.3 先训练知识 LoRA，再冻结它训练技能 LoRA，推理卸下知识 LoRA。方法与消融分长文本主方法的虚构训练材料和普通 SFT 虚构数据对照，比较短问答和长输出，不把模型自产断言当事实。新知识加阶段、token 和评估来源须共同计，推断只限原配方。

### [Flow Generator Matching](https://arxiv.org/html/2410.19310v1)

原榜 [New #135](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item135)。方法给定预训练 flow teacher，通过辅助流与一步学生分布互动；CIFAR10 非条件、SD3 类文图及评价口径独立。少 NFE 不保逐轨迹复制、时延或 FID 普遍改善。

### [COAT: Compressing Optimizer states and Activation for Memory-Efficient FP8 Training](https://arxiv.org/html/2410.19313v1)

原榜 [New #136](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item136)。§4.2/Figs.2–3 先为 Adam 状态按组扩动态范围，§§5.1–5.2/Fig.4 将逐 token 行与按组保存 activation 的精度流分开。后续 Llama 配置的训练有效性、峰值和速度各看；反量化、kernel 和状态完整性单独计。

### [FairMT-Bench: Benchmarking Fairness for Multi-turn Dialogue in Conversational LLMs](https://arxiv.org/html/2410.19317v1)

原榜 [New #139](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item139)。方法分这些阶段及各两任务，作者既有人口和合成扩展同时影响结果；在较难筛选子集上的错误率不能推总体或单回合结果。只采防护性聚合条件。

### [Two are better than one: Context window extension with multi-grained self-injection](https://arxiv.org/html/2410.19318v1)

原榜 [New #140](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item140)。按所用原文本、摘要粒度与模型配置比较外推。摘要和递归消费会丢证据、产生额外上下文更新，不以窗口上限或单 benchmark 代实际依赖。

### [Simpler Diffusion (SiD2): 1.5 FID on ImageNet512 with pixel-space diffusion](https://arxiv.org/html/2410.19324v1)

原榜 [New #142](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item142)。§2.2/Fig.8 比近同计算量下加宽和加 token，512 ImageNet 的增强、目标和采样控制一并变化；分 FID 构成、分辨率和训练步，不能推出所有场景不用 codec。

### [AgentSense: Benchmarking Social Intelligence of Language Agents through Interactive Scenarios](https://arxiv.org/html/2410.19346v1)

原榜 [New #148](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item148)。以 1,225 组受控脚本搭角色，对目标完成与隐含理解分别评分，场景人的目标差异可造成相关。以任务人口和裁判条件界定，模型自演并非真实人类行为。

### [pEBR: A Probabilistic Approach to Embedding Based Retrieval](https://arxiv.org/html/2410.19349v1)

原榜 [New #149](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item149)。方法学习查询相关分布并求 CDF 阈值，与固定 top-k 比较 precision/recall。受原 item 语料、ANN 候选、head/tail 人口及校准分布变化；实际 latency 与筛回量另测。

### [FasterCache: Training-Free Video Diffusion Model Acceleration with High Quality](https://arxiv.org/html/2410.19355v1)

原榜 [New #152](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item152)。§2.4/Eq.5 用最近两次实算差分预测后续特征，CFG 另估条件／无条件的高低频差；对比 §3 供不同画质、帧序和耗时指标。缓存误差可累积，显存和再计算需分别验证。

### [BitPipe: Bidirectional Interleaved Pipeline Parallelism for Accelerating Large Models Training](https://arxiv.org/html/2410.19367v1)

原榜 [New #159](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item159)。Fig.3/Table2 的两个反向 V 形映射合计两份逻辑模型副本、每设备负责两个 stage chunks，阶段就绪后发对应 all-reduce 并保同一 optimizer 迭代的同步提交。Fig.6 网络划分与 Tables3–4 等作者设备、微批布局条件显式；理论空闲率与实际 step 别混。

### [An Auditing Test To Detect Behavioral Shift in Language Models](https://arxiv.org/html/2410.19406v1)

原榜 [New #176](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item176)。作者测试明确给定生成事件分数，评估普通翻译和防护性输出漂移。控制的是所设假设、分数阈值与测试程序误报，不能证明所有能力不变，也不外推到未观测的部署人口。

### [ShifCon: Enhancing Non-Dominant Language Capabilities with a Shift-based Contrastive Framework](https://arxiv.org/html/2410.19453v1)

原榜 [New #195](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item195)。方法选内部层范围，区分 shift-back 和多语对比学习，消融有限语言与骨干。高频语言引导可能迁移无关偏差，质量按模型、目标语言和任务分读。

### [Computational Bottlenecks of Training Small-scale Large Language Models](https://arxiv.org/html/2410.19456v1)

原榜 [New #197](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item197)。§§3–4 对近 1K 上下文、模型/设备、扩卡和计时范围做配置切片，正文 1028/1024 字段不一致，不从提速外推同收敛或当前硬件价格。工程结论以受测 1K 左右目标为限。

### [EDGE: Enhanced Grounded GUI Understanding with Enriched Multi-Granularity Synthetic Data](https://arxiv.org/html/2410.19461v1)

原榜 [New #200](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item200)。方法对普通屏幕目标作多尺度 grounding 数据，结果分固定 benchmark，以及未见设备迁移；不采用部署、越权或外部动作说明，局部定位不证多轮任务可靠。

### [Graph Linearization Methods for Reasoning on Graphs with Large Language Models](https://arxiv.org/html/2410.19494v1)

原榜 [New #214](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item214)。显式把节点重标、中心性或退化度用于排序，和随机构造在合成图推理比较。图长度和描述 token 预算影响对照，不授排序读法等同一般图算法。

### [SWITCH: Studying with Teacher for Knowledge Distillation of Large Language Models](https://arxiv.org/html/2410.19503v1)

原榜 [New #219](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item219)。方法依据 teacher/student 概率不一致决定在哪些位置改用教师建议，再以同型号、不同生成长度的任务实验比较。判断本身已要访问教师，需核原分布和时间以及学生后续误差。

### [Bongard in Wonderland: Visual Puzzles that Still Make AI Go Mad?](https://arxiv.org/html/2410.19546v1)

原榜 [New #234](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item234)。沿既定 Bongard 的学习例、简单轮廓与换条件任务分压力。明确提示后仍可能失误，视觉模型分类输出不等成功掌握抽象规则，受图案采样限定。

### [Connecting Joint-Embedding Predictive Architecture with Contrastive Self-supervised Learning](https://arxiv.org/html/2410.19560v1)

原榜 [New #243](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item243)。C-JEPA 加 view invariance、variance/covariance，分别核模型/线性探针、冻结或微调表现，理论简化设定不覆盖所有随机需求。固定或 EMA 目标已是不同优化选择，结果限对照数据。

### [A distributional simplicity bias in the learning dynamics of transformers](https://arxiv.org/html/2410.19637v1)

原榜 [New #268](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item268)。方法用跟原语料匹配指定阶相关的 clone，随训练读取误差先后与数据交互扰动。不能从这些相关阶数直接推出人类语义、各模型同次序或简单度唯一。

### [APRICOT: Active Preference Learning and Constraint-Aware Task Planning with LLMs](https://arxiv.org/html/2410.19656v1)

原榜 [New #276](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item276)。§§4.1–4.3 分贝叶斯询问、几何约束与执行状态；§5 只取普通整理任务的有限可行性和提问成本。语义推测不是授权或物理安全保证。

### [DiffGS: Functional Gaussian Splatting Diffusion](https://arxiv.org/html/2410.19657v1)

原榜 [New #277](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item277)。§§3.2–3.4 把位置概率、形状和颜色的函数进入 latent diffusion，再按八叉树和优化抽取参数；§4/ShapeNet 只测相应条件和渲染质量，不代物理几何。

### [Learning the Regularization Strength for Deep Fine-Tuning via a Data-Emphasized Variational Objective](https://arxiv.org/html/2410.19675v1)

原榜 [New #283](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item283)。§§3.2–3.4 比 ELBO 与 data-emphasized ELBO，将假设、先验和网格费用分开。§4/Tables2–5 的图像迁移仅给特定模型的质量和 wall time，对其他先验和人口不保证。

### [MILES: Making Imitation Learning Easy with Self-Supervision](https://arxiv.org/html/2410.19693v1)

原榜 [New #291](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item291)。§3.2–3.4 的逆回到示范与收集时验证分别约束训练，§4/T1–2 每种方法 20 次试验覆盖日常台架。合法状态范围和试错时间都有边界，不是自动新任务安全。

### [Less is More: Extreme Gradient Boost Rank-1 Adaption for Efficient Finetuning of LLMs](https://arxiv.org/html/2410.19694v1)

原榜 [New #292](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item292)。§§3.2–3.5 分逐轮训练的现用参数、已合并状态和目标收敛推导，§4 比给定训练规模与少参数工作点。多个 learner 的累加次数与总预算必须支付，不等 rank-1 全局功能。

### [TimeSuite: Improving MLLMs for Long Video Understanding via Grounded Tuning](https://arxiv.org/html/2410.19702v1)

原榜 [New #296](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item296)。§§3.1–3.3/Figs.2–3 对 token shuffling、TAPE 和 TimePro 时间定位训练分别说明，§4 将定位和长视频问答分项。合成数据、帧采样和提示共同影响分数，时间输出要按实际片段验证。

### [2D-DPO: Scaling Direct Preference Optimization with 2-Dimensional Supervision](https://arxiv.org/html/2410.19720v1)

原榜 [New #306](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item306)。§§3.1–3.2/Fig.2 区分段标注、criterion 及优势加权，§4/Tables1–2 比 1D 反馈和超参。标签由模型和规则获得，不能说每 token 有独立人工偏好或通用质量提升。

### [Counting Ability of Large Language Models and Impact of Tokenization](https://arxiv.org/html/2410.19730v1)

原榜 [New #311](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item311)。§§4.1–5/Table1–3 操作字符串格式并比多模型，区分给定表征下的构造能力与抽样错误。不以受控字符串、温度和提示推通用数学结论。

### [Rethinking Visual Dependency in Long-Context Reasoning for Large Vision-Language Models](https://arxiv.org/html/2410.19732v1)

原榜 [New #312](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item312)。§§4.2–4.5/Figs.1–5 分类视觉必要程度、文本长度、注意代理和 token pruning 对照。精度变化依具体图文对抗及分配预算，注意比例不是视觉证据真值。

### [Model merging with SVD to tie the Knots](https://arxiv.org/html/2410.19735v1)

原榜 [New #314](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item314)。§§3–5/Fig.2 从任务差量的共享坐标解释合并相消，§5.4 分 task composition、vision/NLP 与单项风险。校准和维度截断另计，原作者小规模成绩不等通用可组合。

### [MMAU: A Massive Multi-Task Audio Understanding and Reasoning Benchmark](https://arxiv.org/html/2410.19168v1)

原榜 [Cross #335](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item335)。§§3.1–3.3 以配对语料、技能类型和人工审计区分一阶感知和推理，§5/Table3 只证指定模型与 test subset；文本线索、话题和评分器误差独立。

### [Fully First-Order Methods for Decentralized Bilevel Optimization](https://arxiv.org/html/2410.19319v1)

原榜 [Cross #342](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item342)。§§2–4 的近似和梯度 tracking 依光滑及内层强凸等特定前提，§5 用有限回归检查误差。样本复杂度的节点因子不直接给实际大模型通信或墙钟。

### [Learned Reference-based Diffusion Sampling for multi-modal distributions](https://arxiv.org/html/2410.19449v1)

原榜 [Cross #356](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item356)。§§2–3 比高斯、GMM 和 EBM 参考下的模式权重，值高区域样本是额外先验。给对目标密度及反向近似计算的成本，合成环或多峰结果不证通用扩散生成部署。

### [Take Caution in Using LLMs as Human Surrogates: Scylla Ex Machina](https://arxiv.org/html/2410.19599v1)

原榜 [Cross #370](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item370)。Figs.1–4 比较角色语言、few-shot、检索和微调，对照人群分布并保不同时间的方差。在固定实验中的一致并不等人类普遍行为或伦理结论。

### [Improving Stochastic Cubic Newton with Momentum](https://arxiv.org/html/2410.19644v1)

原榜 [Cross #373](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item373)。§§2.2–3.3 区分梯度与 Hessian 等采样噪声，凸与非凸结论绑定平滑和噪声条件。Fig.1/2 小实验与二阶估计费用共计，非大模型系统吞吐。

### [Investigating Hallucinations in Pruned Large Language Models for Abstractive Summarization · 3 版](https://arxiv.org/html/2311.09335v3)

原榜 [Replacement #411](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item411)。对读[前版](https://arxiv.org/html/2311.09335v2)与本次精确版本。v2 已有 Table6 人评、Table7 相关和 Table8 错例。v3 §§3.7/4.4/Table6 将每组局部比较的人工判断数从 50 增到 100，v3 中受测 Llama-2 7B 的原摘要在语义对齐项较常被选择，而 SparseGPT 的幻觉标记更少，Mistral 7B 的差距较小。Pearson 和错例只作背景。样本、人评和剪枝率限制跨模型推断。

### [DiffuserLite: Towards Real-time Diffusion Planning · 5 版](https://arxiv.org/html/2401.15443v5)

原榜 [Replacement #425](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item425)。对读[前版](https://arxiv.org/html/2401.15443v4)与本次精确版本。v4 已有递进时域规划。v5 Tables 5–6 列作为条件模块的反馈对照与 2/3/4 层级，另报不同模型大小、采样步和固定任务的费用。只采用常规模拟／台架规划，不把训练调用率当真实控制稳定性。

### [Diffusion-Based Neural Network Weights Generation · 2 版](https://arxiv.org/html/2402.18153v2)

原榜 [Replacement #440](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item440)。对读[前版](https://arxiv.org/html/2402.18153v1)与本次精确版本。v2 Figs.1、8 与 §§3.4–3.5，把数据集编码和权重 latent 按给定参数模板生成。Tables1–2、5–7 区分类头、全量、LoRA 等角色，评估与参数搜索代价不可混算；有限架构下不能推出通用权重组合。

### [Videoshop: Localized Semantic Video Editing with Noise-Extrapolated Diffusion Inversion · 3 版](https://arxiv.org/html/2403.14617v3)

原榜 [Replacement #447](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item447)。对读[前版](https://arxiv.org/html/2403.14617v2)与本次精确版本。v2 已有 MagicBrush 和 expert 两表，v3 §4.2/Fig.7 另给 AnimateLCM 等具体模型的迁移及延长视频的递归条件。仅采用新增的具名视觉对照，旧基准不重计。条件保持、帧数和成本需要独立验证。

### [Language Models Need Inductive Biases to Count Inductively · 2 版](https://arxiv.org/html/2405.20131v2)

原榜 [Replacement #475](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item475)。对读[前版](https://arxiv.org/html/2405.20131v1)与本次精确版本。v1 已有基本计数任务。v2 §3–5、Appendices A/C 对比 helper token、移位开头及 RNN/SSM 诊断，给定合成数据中的 helper 也可能泄露固定的 shifted-start 关系，学习结果受编码和输出 token 曝光，不能从代理推任意模型的计数算法。

### [Transformers need glasses! Information over-squashing in language tasks · 2 版](https://arxiv.org/html/2406.04267v2)

原榜 [Replacement #479](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item479)。对读[前版](https://arxiv.org/html/2406.04267v1)与本次精确版本。v2 Figs.3–4、Appendices C.4–C.6 的同一计数任务拆提示、位置编码、局部窗口和模型人口。旧抽象结论保假设，集中回答不能代模型内部唯一原因或所有长上下文现象。

### [Sparse Diffusion Policy: A Sparse, Reusable, and Flexible Policy for Robot Learning · 2 版](https://arxiv.org/html/2407.01531v2)

原榜 [Replacement #496](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item496)。对读[前版](https://arxiv.org/html/2407.01531v1)与本次精确版本。v1 已有实体台架、MI loss 消融、咖啡迁移和 DexArt 一组。v2 Table2 另列三个 Adroit 任务及 TT w/1Layer 对照，训练检查点选择与随机种子不同。保不同环境的数据、激活专家和原任务回归，旧表中已有信息不重计。

### [Human-like Episodic Memory for Infinite Context LLMs · 2 版](https://arxiv.org/html/2407.09450v2)

原榜 [Replacement #504](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item504)。对读[前版](https://arxiv.org/html/2407.09450v1)与本次精确版本。v1 已有 surprise segmentation 与 InfLLM。v2 Appendix A/Tables6–7 的 Phi 对照、Appendix C/Tables10–11 中 Mistral 的 512-token chunk 时间和状态内存表加进同预算边界；延迟受检索实现和数据，不能把人类切分同模型分组相关当因果。

### [Benchmarking and Building Zero-Shot Hindi Retrieval Model with Hindi-BEIR and NLLB-E5 · 2 版](https://arxiv.org/html/2409.05401v2)

原榜 [Replacement #525](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item525)。对读[前版](https://arxiv.org/html/2409.05401v1)与本次精确版本。同作者先期 Hindi-BEIR 给数据，v1 已有 NLLB→E5 和投影改造。v2 Appendix A.5/Table5 使用相同 NLLB-1.3B(dist) 与 ST 比较有无 E5-side LoRA，平均 NDCG@10 48.84→48.34，若干翻译任务升而其它下降。保相同 recipe、检索人口与子任务，非新模型或新 benchmark。

### [Representational Analysis of Binding in Language Models · 3 版](https://arxiv.org/html/2409.05448v3)

原榜 [Replacement #526](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item526)。对读[前版](https://arxiv.org/html/2409.05448v1)与本次精确版本。精确 v2 为已撤回版，不能作正证。对照仍可读 v1 和 v3，原版已有 PCA 的受控干预。v3 §§4.5/4.7/Figs.7–10 给填空、有无相关身份以及不平衡实体–属性对照。只采用指定模型和任务表示，读出不是任意绑定真值。

### [One-shot World Models Using a Transformer Trained on a Synthetic Prior · 2 版](https://arxiv.org/html/2409.14084v2)

原榜 [Replacement #532](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item532)。对读[前版](https://arxiv.org/html/2409.14084v1)与本次精确版本。v1 已有合成先验及固定 transformer 目标。v2 §4.4/Fig.4/Appendix E/F 分 GridWorld、CartPole、Pendulum 的回报偏差，另给贝叶斯选择原参数。有限模拟不证后验单次准确、未见动力学或真实控制。

### [On Designing Effective RL Reward at Training Time for LLM Reasoning · 2 版](https://arxiv.org/html/2410.15115v2)

原榜 [Replacement #574](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item574)。对读[前版](https://arxiv.org/html/2410.15115v1)与本次精确版本。v1 已有训练 reward 对照，v2 Appendix B/Tables5–6 以指定 Qwen2-MATH 成功奖励改变问题数和每题采样数。数据和 Base、优化步数各自说明，不把 rollout 候选数当独立 reward 效果。

### [Beyond Conformal Predictors: Adaptive Conformal Inference with Confidence Predictors · 3 版](https://arxiv.org/html/2409.15548v3)

原榜 [Replacement #633](https://web.archive.org/web/20241028021245id_/https://arxiv.org/list/cs/new#item633)。对读[前版](https://arxiv.org/html/2409.15548v2)与本次精确版本。v3 §§6.1–6.2/§7 区分仅追 coverage 与集形非嵌套、做合成分类和 USPS 分布偏移对照。保原已有自适应设置，不声称每样本或漂移任意条件均有覆盖。

### [Llama Stack 0.0.47：本地评测原型进入官方 wheel](https://pypi.org/pypi/llama-stack/0.0.47/json)

上游 [Models 0.0.47](https://pypi.org/pypi/llama-models/0.0.47/json) wheel 10-28T05:30:55.662460Z，Stack 05:31:00.847978Z。0.0.46→0.0.47 的精确 stack wheel 新含 meta_reference/eval；实际实现整批取数、逐行生成并评分，至等待结束才把 job 存进进程内字典，取消未实现，agent candidate 当时未支持。后训练 API 改以 dataset ID 定位，不由签名变更推运行保证。Fireworks 和 Together 的已合流普通 completion adapter 也进入包，不能重复计上一期主线。Models 仅修示例导入。技术意义限发包与工作流责任，未运行评测端点、外部输入或产品吞吐。

### [GLM-4-Voice：合入强制量化后恢复普通设备放置](https://github.com/zai-org/GLM-4-Voice/commit/e4fb10a6fb053b2da73ec04a4902bb081598aa74.patch)

先期社区提案见 [10-28](../28/README.md)。本窗 [原 #32](https://github.com/zai-org/GLM-4-Voice/pull/32) 同段合入与同主线撤销均有原公开事件（09:32:33Z 与 11:31:17Z）。精确逆改去除自动 4-bit 配置、固定 GPU 0 和新增依赖，恢复按传入设备走常规加载。未观察撤销动机的原作者技术说明，不能称所有设备出现具体故障或后来有条件 CLI 在本窗已支持。保公开主线状态和回滚影响，不外推音质、显存或运行。

## 5. 缺口与下一步

**本窗终态保留项。** §2 所列机构历史日档、Vertex 具名日标、混元整源及已知停止身份均不用于正面证据、Books 或无遗漏断言。取得有据时区的同期原发布、可核完整的官方窗口目录或解除对应停止后，仅定点重开具体材料和日期。

- Vertex 的控制台微调入口和 notebook 更新各有说明。后者明确单机多 GPU LoRA 容器与输入遮罩。公开日期只有厂商日标。目标窗需具时的对应公开日志或可证日期的同期 notebook 版本。Whisper 两权重的渠道变化与原始技术发布分别核，现有日标不够确认两种角色的北京时间窗口。
- 窗外线索仅按真实角色归档。维护版语音 CLI 的[公开 PR #46](https://github.com/zai-org/GLM-4-Voice/pull/46) 10-28T16:01:37Z 打开，切到下一个北京时间日，独立事件见 [10-30](../30/README.md)。Seed AutoKaggle 的正式原稿 10-29 公告独立处理。

## 6. 复核

首批十项准入及分层排除由 /root/weekly_projects 非作者校准。Ch38 BitPipe 以 v1 Fig.3、Fig.5–6、Table 2 及 Appendix C 锁定同轮配对，先以实际相邻正文和唯一 owner 确认 PRE，写入后独立复核实际差分。工作树从 SHA256 5e2a2405fb0d… 到 e5e3b62ec4a0…，只加一段及分隔空行，前段交错时序与后段 DualPipe 保持，原索引对象 a39a9070bad9… 不变。/root/weekly_org 亦核对实际写后内容及空白。

复核者：`/root/weekly_org`（非作者）
结论：通过

- 复算两份同期原榜的字节和 314 New／66 Cross／261 Replacement，并核实 299 个指定类 DOI 与原榜的交集及 1,037 个 OAI 元数据实体。回读 14 个固定源和定点补检的实际停点，验证 Meta 两代 wheel、GLM-4-Voice 的公共主线合入／撤销及后到 PR、Qwen #490 的公开日期和仅改依赖的差分。Vertex 实质变化的日期仍按 §5 保留。
- 核对 §3–4 的 69 对材料、日期角色、精确版本、贡献边界及 Books 决定。复查 R411 实际扩大的人评、R447 的新迁移对照、R496 的新 3D 基线／任务、R525 的匹配 LoRA 反例和 R526 的撤回断点。R412、R524、R555、R590、R605 的旧新版复核无新可采贡献。另按主题抽检 N1、N3、N12、N18、N29、N91、N129，核 R456／R541／R559 的勘误或撤回，以及 N40、N63、N97、N100、N118、N122、N205、N261、R430、R431 的范围与安全条件。未把普通排除抽检当成全榜逐篇查阅。
- Ch45、Ch28 的两项已有覆盖与实际论点匹配。Ch38 写后复核只涉及实际新段，相邻内容、例程和已暂存对象一致。V3、正本及侧记的本地链接与锚点、296 项测试、工作树及 Git index 空白检查通过。
