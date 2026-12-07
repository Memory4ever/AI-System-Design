# Daily Research — 2024-11-26

**规范：** V3
**窗口：** 2024-11-25 ～ 2024-11-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:24:34+08:00

## 1. 结论

这一天最值得保留的是几处**把同一预算拆成可独立调度的对象**的实例。跨地域训练中，多份数据并行副本共享 WAN 时，错开真正阻塞流水的传输可以缩短迭代；剩余空泡能否给其他负载使用，还取决于预驻留、就绪条件和交还 GPU 的时限。长视频同时暴露了两个不同问题：CoordTok 改变训练时怎样重建、怎样表示视频；DyCoke 改变推理时每步读哪些视觉 KV。更少的 latent token 或 active KV 都不等于无损、更少总驻留或更低服务延迟。XGrammar 的新论文证据表明，语法解析可以通过预计算、可回退状态和与 GPU 重叠减少开销；这不是该项目的首次公开，也不扩大语法正确性的含义。

arXiv 捕获页的 574 条是未按本项目范围收窄的三类条目，不是 574 篇新研究；下节给出实际主题筛选与排除。29 个去重候选家族（包含 2 项重要修订或纠错）均完成证据审阅；Ch38、Ch51 各新增一处范围有限的论证，其余为已有覆盖或仅报告。同期官方新闻档将 Anthropic MCP 公告标为北京 11-25；它公布接入方式，未给可单独复用的新评价或规范差额。npm `1.0.0` 同窗发布，相对于 `0.7.0` 未改变对外行为；不借用包或新闻日期证明规范仓库公开。RE-Bench、Tülu 3、AttriBoT 的早期同核正文不重复计入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)；[官方 News RSS](https://openai.com/news/rss.xml) 扫原始 `pubDate`，11-21 红队技术说明至 12-04 第一条之间无相邻本窗技术条目。 | 已检查 | 无。 |
| SRC-ANTHROPIC | [官方 News／Research](https://www.anthropic.com/news?subjects=alignment)、[MCP 发布页](https://www.anthropic.com/news/model-context-protocol) 及[同期 News 快照](https://web.archive.org/web/20241129235416id_/https://www.anthropic.com/news)的同 slug `publishedOn=2024-11-25T15:50:00.000Z`，官方公告日期为北京 11-25。 | 已检查 | 官方标注不是精确上线或规范仓、SDK 可用时刻，同系列事件分开核。 |
| SRC-GOOGLE-AI | [DeepMind 2024 年秋冬出版物页](https://deepmind.google/research/publications/page/3/)、[Blog 历史段](https://deepmind.google/blog/page/8/)及 [Google Research Publications](https://research.google/pubs/)日期/主题补检；Google 团队的 context-aware multimodal pretraining 与 arXiv 同家族合并。 | 已检查 | 依指令不处理单独暂停的 `FDruZlKWUb`，不追溯题名、镜像或转载；其余 Google 入口照常。 |
| SRC-META-AI | [Research 历史结果第 11 页](https://ai.meta.com/global_search/?page=11) 与[第 12 页](https://ai.meta.com/global_search/?page=12) 越过 12-09/11-20 边界；[Blog 2024 年秋冬段](https://ai.meta.com/blog/?page=12) 查 foundation model / FAIR 系统；不开启 AI for Science。 | 已检查 | 无当窗范围内技术事件线索；官方目录不是全球首次公开凭据。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 按 GMT+8 的 11-15 1M context、11-28 QwQ 前后夹定。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官方 API News](https://api-docs.deepseek.com/news/news1120/) 的 R1-Lite 及 2024 年尾相邻节点；官方域／[DeepSeek GitHub](https://github.com/deepseek-ai) 11-24～11-26 模型、训练、推理入口补查。 | 已检查 | 第三方 leaderboard 上榜与社区 issue 不是新官方发布。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[官方变更记录](https://platform.kimi.com/blog/posts/changelog) 2024-11-04 Context Caching 至 12-02，以及 [MoonshotAI](https://github.com/MoonshotAI) 相关发布线索。 | 已检查 | 无当窗新增研究事件。 |
| SRC-TENCENT-HUNYUAN | 合同列有来源；按授权暂停，不访问整源、同一材料的不可分合编或替代入口。 | 受阻 | 用户暂停，不以本报告主张该源“零命中”。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[公开说明](https://docs.z.ai/release-notes/new-released) 和 [GLM-4-Voice 官方仓库](https://github.com/zai-org/GLM-4-Voice) 对 11 月相邻技术事件定点；当前目录未显示本窗技术命中。 | 已检查 | 仅主线的官方公开档案与定点检索，不主张旧产品公告穷尽。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)及 Research/Blog 的官方 2024 年目录接口：论文 19 条第一页越过 11 月，博客 2 条且下一页为空。DiG 目录为北京时间 11-26，原论文早已公开。 | 已检查 | 无当窗新技术命中；接口 `total` 不是本窗口或实际返回条目数。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 和 [千帆历史日期原件](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/Dlfmc9dxj/page-data.json) 2024 年 11 月段、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 主题补检。11-25 一条记录是三个既有模型新增 SDK 入口。 | 已检查 | 11-25 SDK 通道不改此前模型及架构，具体排除见原始记录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与[官方 2025 Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 为 MiMo 首次开放模型在 2025-04。 | 不适用 | 所指 MiMo 来源当时未出现；不是判断小米所有 2024 技术。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文研究博客](https://www.minimaxi.com/blog)、[官方 Agent tech archive](https://agent.minimax.io/docs/techblog) 和 MiniMax/Hailuo 原始发布线索按 11-24～11-26 定点；11-25 服务条款只作排除。 | 已检查 | 可回查入口无本窗新技术材料；2024 旧 Hailuo 产品档案不全。 |
| SRC-ARXIV | [当期官方 cs/new 原始归档](https://web.archive.org/web/20241125023439id_/https://arxiv.org/list/cs/new)：Monday 25 November 2024，320 New、44 Cross-list、210 Replacement 三段全到；按清单主题/类别交叉查找后只读相关题摘与修订，查重见[来源及筛选记录](../_sources/daily-20241126/SOURCES.md)。 | 已检查 | 排除暂停来源及不可分材料；未把 Category 全表宣称为逐篇覆盖或全球召回。 |
| SRC-OPENREVIEW | 按需以具名论文查 [官方公开记录](https://api2.openreview.net/notes/search)，仅核 `odate`、`everyone` 与正文同核；AttriBoT、ADOPT 及相邻命中见原始记录。 | 已检查 | 不扫会议或每周组；已暂停的 `FDruZlKWUb` 未检索。 |
| 表外：[MCP / npm](https://registry.npmjs.org/@modelcontextprotocol%2fsdk) | 只核公告触发的历史协议版本及 `0.7.0`／`1.0.0` 正式包，不扫描协议现代版本发布。 | 已检查 | npm 证明 artifact 公开，不证明独立公告或 spec 仓库的落窗。 |
| 表外：[MLC / XGrammar](https://pypi.org/pypi/xgrammar/json) | 按论文线索定点核原始软件上架、官方 repo 及 v1 首份当窗测量对照，不回填现代实现。 | 已检查 | 无。 |
| 表外：[METR](https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/) | 只在 arXiv 对应家族上定点核首公开，不扫描每周来源组；11-22 同核正文在窗前。 | 已检查 | 无。 |
| 表外：[Ai2](https://allenai.org/blog/tulu-3-technical) | 只在 arXiv 对应家族上定点核首公开，不扫描每周来源组；11-21 同核正文在窗前。 | 已检查 | 无。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Improving training time and GPU utilization in geo-distributed language model training](https://arxiv.org/html/2411.14458v1) | 2024-11-25 | DP 副本按时隙共享 WAN；剩余训练空泡容纳受约束的独立 prefill；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [跨地域 Pipeline 的瓶颈](../../../../books/part-04-training-system/38-pipeline-parallel.md#跨地域-pipeline-的瓶颈可以在路径也可以在依赖时序)。 |
| [LLaSA: Large Language and Structured Data Assistant](https://arxiv.org/html/2411.14460v1) | 2024-11-25 | 统一超图先于 LLM 学表结构与图边，再交 soft tokens 与原输入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限结构 grounding 分支，不证明统一表示保查询语义。 |
| [Why you don't overfit, and don't need Bayes if you only train for one epoch](https://arxiv.org/html/2411.14478v1) | 2024-11-25 | 单次独立数据梯度目标与经验分布重复回放目标不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理论目标同一而非一轮训练通用不泛化，不能改作训练处方。 |
| [Ranking Unraveled: Recipes for LLM Rankings in Head-to-Head AI Combat](https://arxiv.org/html/2411.14483v1) | 2024-11-25 | 把人评配对图是否稠密、参数敏感度与排序预测准确性拆开，检验聚合器选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两种配对样本所支持的聚合协议对照。 |
| [Robust Planning with Compound LLM Architectures: An LLM-Modulo Approach](https://arxiv.org/html/2411.14484v1) | 2024-11-25 | 已有 LLM-Modulo 提案经实际四类计划实验分开检验 sound verifier 和 repair 的作用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)。 |
| [FuseGPT: Learnable Layers Fusion of Generative Pre-trained Transformers](https://arxiv.org/html/2411.14507v1) | 2024-11-25 | 结构剪层后把移除层参数低秩重加权并融入邻层，给固定深度硬删提供替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受模型、删层位置与恢复预算影响。 |
| [The Double-Ellipsoid Geometry of CLIP](https://arxiv.org/html/2411.14517v1) | 2024-11-25 | 用模态分离几何解释对比学习 false negatives 的相似度平滑，并提出 conformity 近似；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不能从几何与相关性核准主动压 modality gap 或预测校准。 |
| [Towards Knowledge Checking in Retrieval-augmented Generation: A Representation Perspective](https://arxiv.org/html/2411.14572v1) | 2024-11-25 | 将模型内部已知、文档有用与冲突拆开，用 hidden-state probe 执行证据过滤；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。 |
| [Whats in a Video: Factorized Autoregressive Decoding for Online Dense Video Captioning](https://arxiv.org/html/2411.14688v1) | 2024-11-25 | 有界段按历史视觉状态产独立字幕，拆开因果上下文与全文解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在线密集字幕的段落因子化工作点，不改通用视频 codec。 |
| [Evaluating and Advancing Multimodal Large Language Models in Ability Lens](https://arxiv.org/html/2411.14725v1) | 2024-11-25 | 按感知子能力跟踪训练曲线与分项差异，检验不能由单一终局榜单替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：当前分组和合并实验不能确立通用最优早期 checkpoint。 |
| [FLARE: FP-Less PTQ and Low-ENOB ADC Based AMS-PiM for Error-Resilient, Fast, and Efficient Transformer Acceleration](https://arxiv.org/html/2411.14733v1) | 2024-11-25 | 让 encoder PTQ 表示、整型非线性及低分辨率 ADC 共同设计，暴露只改 GEMV 无法消掉量化边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限模拟与编码器实践，不能外推真正 LLM 服务。 |
| [Efficient Long Video Tokenization via Coordinated-based Patch Reconstruction](https://arxiv.org/html/2411.14762v1) | 2024-11-25 | 长视频因子化三平面表示与按坐标抽样重建解耦全视频编码和解码监督成本；2 + 2 + 3 = 7 | 深入完成 | 仅报告：特定三平面 codec 的实证取舍留作现有知识的有限实例。 |
| [Continual SFT Matches Multimodal RLHF with Negative Supervision](https://arxiv.org/html/2411.14797v1) | 2024-11-25 | 把 rejected 输出的错误转成可监督校正样本，检验资源受限时 SFT 能否替代部分偏好阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：加入转换监督不是 DPO／PPO 数学等价或普遍替代。 |
| [High-Resolution Image Synthesis via Next-Token Prediction](https://arxiv.org/html/2411.14808v1) | 2024-11-25 | 下一 token 隐空间生成仍可用 flow 建模连续值；连续分辨率位置表示检验不同尺度训练可共存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合方法及单作者协议，非 AR 全面胜于扩散。 |
| [BIP3D: Bridging 2D Images and 3D Perception for Embodied Intelligence](https://arxiv.org/html/2411.14869v1) | 2024-11-25 | 用 2D foundation features 读语义、相机与几何位置编码绑定 3D 消费；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线 3D grounding 与检测，不构成闭环控制或安全证据。 |
| [Prioritize Denoising Steps on Diffusion Model Preference Alignment via Explicit Denoised Distribution Estimation](https://arxiv.org/html/2411.14871v1) | 2024-11-25 | 用中途噪声状态估计终端分布把稀疏终点监督分配给去噪步；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中段优先依赖估计与日程，不能当所有 sampler 的固定预算策略。 |
| [ReVisionLLM: Recursive Vision-Language Model for Temporal Grounding in Hour-Long Videos](https://arxiv.org/html/2411.14901v1) | 2024-11-25 | 以粗到细重新读取替代一次均匀采样定位长视频事件，显式检查错误粗路由的代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长视频 grounding 消费者的对照，不是通用 streaming 机制。 |
| [Large Multi-modal Models Can Interpret Features in Large Multi-modal Models](https://arxiv.org/html/2411.14982v1) | 2024-11-25 | 把视觉 SAE 解释从激活样例的命名推到对模型定点干预，以及有限替代校验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：解释需要独立证据，局部 steering 不授因果唯一性。 |
| [ScribeAgent: Towards Specialized Web Agents Using Production-Scale Workflow Data](https://arxiv.org/html/2411.15004v1) | 2024-11-25 | 对工作流动作数据、HTML 上下文和微调预算分别消融，支持专用模型与纯通用 prompting 的替代选择；2 + 2 + 2 = 6 | 深入完成 | 仅报告：修订中的归因与版本边界见 §4，不采用旧头条提升。 |
| [DyCoke: Dynamic Compression of Tokens for Fast Video Large Language Models](https://arxiv.org/html/2411.15024v1) | 2024-11-25 | 两阶段压缩分开输入去冗余和步间可撤回的 active KV 选择；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Prefill key 与 Decode query](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#multimodal-kv-选择必须区分-prefill-key-统计与-decode-query-需求)。 |
| [OminiControl: Minimal and Universal Control for Diffusion Transformer](https://arxiv.org/html/2411.15098v1) | 2024-11-25 | 复用 VAE 与 DiT 层让条件图像也成为可互读 token，而非新增一套分支网络；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低新增参不等同低训练或 attention 代价。 |
| [Context-Aware Multimodal Pretraining](https://arxiv.org/html/2411.15099v1) | 2024-11-25 | 把 test-time 近邻带来的视觉上下文提前放进对比式训练损失，以保 zero-shot 的同时提升少量示例可读性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限匹配任务和 WebLI 训练，不能改写所有预训练数据与损失。 |
| [XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/html/2411.15100v1) | 2024-11-25 | 论文新增可复查的比较：PDA 局部静态 mask、动态存续栈与 GPU 重叠的可测成本；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SGLANG` [约束执行开销](../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销)。 |
| [Efficient Pruning of Text-to-Image Models: Insights from Pruning Stable Diffusion](https://arxiv.org/html/2411.15113v1) | 2024-11-25 | 在同个 T2I backbone 分修剪文本 encoder 与图像生成器，显式出现 CLIP/FID 分岔和质量崖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：SD2 的单系统权重稀疏不等部署加速。 |
| [VideoRepair: Improving Text-to-Video Generation via Misalignment Evaluation and Localized Refinement](https://arxiv.org/html/2411.15115v1) | 2024-11-25 | 保留区先锁定、失配区才局部重采样，以风险和代价约束全量重生；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 T2V 对齐对照，mask 不担保未编辑区域保持。 |
| [WildLMa: Long Horizon Loco-Manipulation in the Wild](https://arxiv.org/html/2411.15131v1) | 2024-11-25 | 在固定低层控制器与技能接口上把开放语言计划和未见物体技能泛化分验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。 |
| [DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving](https://arxiv.org/html/2411.15139v1) | 2024-11-25 | 给动作扩散显式多模态轨迹先验，缩短去噪路径并分开对照锚点与 decoder；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定 NAVSIM／作者硬件及代理指标，不推真实驾驶安全。 |
| [NonGEMM Bench: Understanding the Performance Horizon of the Latest ML Workloads with NonGEMM Workloads — v3](https://arxiv.org/html/2404.11788v3) | 2024-11-25 | 重要修订：新增 ONNX Runtime CUDA 与 PyTorch eager 的部署路径对照，显示非 GEMM 占比随工具链变化；不重复评分 | 深入完成 | 仅报告：不把实验算子分布写成跨硬件常数。 |
| [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI — v4](https://arxiv.org/html/2411.04872v4) | 2024-11-25 | 重要修订（纠错）：复核缺条件样本计数和示例规格变化；不重复评分 | 深入完成 | 仅报告：修订旧样本证据，不重写整体 benchmark。 |

## 4. 证据与知识整合

### [Improving training time and GPU utilization in geo-distributed language model training](https://arxiv.org/html/2411.14458v1)

v1 §4.2–4.4/Fig.6：把跨机房 PP 的多个 DP 副本归入 DP-cell。先按活跃 activation/gradient 检查 stage 峰值显存，再在后续跨 WAN 传输可连续取得带宽且不与同 cell 传输冲突时安排计算；保持前后向依赖并优先释放已重算微批。相对同时均分固定带宽，关键传输可更早到达。不是改变优化器同步语义，也不是把 TP 搬上 WAN。§5.1/Fig.7 的 BubbleTea 是另一层：同 DC 预驻留少量推理层，结合训练计划和 GPU 信号，仅在预估能按时交还的空泡跑 prefill，无槽就通知原 inference controller；decode 与 KV 传输仍要付费。

§6.1–6.6 区分测层：12 张 A100 80 GB、PyTorch、GPT-A/B、3 DP×4 PP、无实测跨站 TP，微批 4/16。上限 17× 混有多 TCP 等变化；让各基线也用多 TCP 后，迭代上限约 1.82×（GPipe）、1.72×（Megatron）、1.52×（Varuna）。Fig.12 训练时段的示例占用从约 45% 到 94%，不是任意请求尾延迟或长期并置保证；Fig.10–11、13 的扩展或 PP 延迟数据是模拟。未披露的完整精度、在线 SLO 和并发分布不能以数字补上，也未复现。Ch38 将同链路多副本错峰和有界 prefill 作为光路分配、增加在途微批之外的受限路径；保留单训练运行／静态分配回退，不跟随本章把 Inference SLO 改给训练调度器。

### [LLaSA: Large Language and Structured Data Assistant](https://arxiv.org/html/2411.14460v1)

v1 §§3–4/Tables 1–3：表格单元作为节点、行列为超边；图的实体和关系映到同接口。超图 encoder 用预测与对比目标预训练，G-Former 用可学习查询压成 soft tokens，仍和原序列化输入拼接给不同 LM。固定 200k 步 checkpoint 比较冻结 LM 下的预训练路线，以及有无 GNN、G-Former、LoRA；held-in、held-out 和不同基座并非同一种对照。不能由拼接收益认定压缩超图表示本身足够保留查询连接，额外图制备和 context 费用仍存在。

### [Why you don't overfit, and don't need Bayes if you only train for one epoch](https://arxiv.org/html/2411.14478v1)

v1 §2 对比有限训练集重复采样与数据生成过程持续提供独立新样本。在后一理想化设置中，对当前参数而言，新样本的期望梯度对应真实生成过程损失；Bayesian model average 在预测风险上的目标相同，不意味着有限样本后参数、不确定度或逐例概率估计相同。§3 保留小数据和条件化不确定性的重要性。本文是形式推理，无大型模型的独立部署校准对照；一轮不修复去重不全、分布偏移、样本不独立或优化还没收敛。

### [Ranking Unraveled: Recipes for LLM Rankings in Head-to-Head AI Combat](https://arxiv.org/html/2411.14483v1)

v1 §3–5/Tables 1–4 用 Arena 和较受控的 SLAM 配对数据比较 Elo、Bradley–Terry、Glicko、Markov；检查多数关系的三元传递、胜负预测与超参数敏感度。表 2 的 Glicko 两组 F1 均 0.88，BT 是 0.87/0.82，但表 1 的传递性指标排序不同；文中按数据结构给的建议不是普适最佳选择。配对覆盖稀疏、新模型曝光不足、时间顺序与评分者偏好不可从 benchmark 名次抹去；建议同时报配对覆盖和结果不确定性，不采用跨 population 固定聚合器。

### [Robust Planning with Compound LLM Architectures: An LLM-Modulo Approach](https://arxiv.org/html/2411.14484v1)

v1 §3–5/Tables 1–2 把前期 LLM-Modulo position paper 实例化为问题规格、可判定 critics 和把失败反馈给模型的控制器。四类行程、会议与日历任务和 direct prompting 的比较，支持“产生合法候选的比例能随验证／修复提高”。§7 限 10 轮，修改策略消融只用 GPT-4o-mini；有限轮次提高不了验证器完备性。只有硬规格真实且检查覆盖它时，放行才有该范围内的 soundness，不能保证一定找到答案或真实世界可执行。Ch79 的前置条件、独立成功证据与预算字段，以及外部检查决定提交，已承载该分工。

### [FuseGPT: Learnable Layers Fusion of Generative Pre-trained Transformers](https://arxiv.org/html/2411.14507v1)

v1 §III–IV 以删除后更后部表示的变化估计层影响，用邻层更新承受被删块权重，按低秩形式拟合权重系数并在推理前折叠参数。作者用单张 H800 80 GB、PyTorch/Transformers、WikiText-2 校准／恢复，并对比直接剪层和其他压缩项的困惑度与 zero-shot。吸收权重仍需数据、拟合和重新导出，且不等价于保留层的逐步非线性；性能评估是模型任务结果，不是相同吞吐预算的服务基准。

### [The Double-Ellipsoid Geometry of CLIP](https://arxiv.org/html/2411.14517v1)

v1 §§4–6/Figs.3–10 说明原始未 L2 归一化的图文 embedding 各自分布有偏移中心与不同尺度；用到同模态代表样本的平均 cosine 作为 conformity，均值向量的 cosine 可作近似。作者将常见概念的假负例与相似度平滑联系起来，给出高维随机特征和观察上的解释。几何分析不等于外部真值不确定性或可干预因果证明；不同数据与归一化约定不能移用拟合，尤其不推出把两个中心强行合起来更好。

### [Towards Knowledge Checking in Retrieval-augmented Generation: A Representation Perspective](https://arxiv.org/html/2411.14572v1)

v1 §§3.2–3.5/4、Tables 1–2：分开“模型是否已知”“在未判已知时外部文本是否有帮助”“在已知时其是否有帮助／冲突”；用 PCA／对比表征 probe 查隐藏状态，再在 NQ/PopQA 做无检索、无过滤和过滤对照。由较低的 perplexity/概率基线 AUC 到 probe 改善，不证明它认证事实，尤其模型参数知与真相可以冲突。训练 probe 的标签构造、边界和新域漂移需另验。Ch76 已把 hidden-state 诊断与数据标签条件、来源冲突仲裁、最终选择分账。

### [Whats in a Video: Factorized Autoregressive Decoding for Online Dense Video Captioning](https://arxiv.org/html/2411.14688v1)

v1 §3/Fig.3 用因果时间 transformer 维护分段视觉记忆，当前每段复用局部文本 decoder 产生时间边界/字幕，或不产出；不是无历史的逐段独立，也不读未来帧。§4 T1–5 在 ViTT／YouCook2／ActivityNet 对照全局单解码和分段，并报受测 18–20% GFLOPs 节约。离线指标受标注稀疏、分段数量与预训练/ASR 输入不同影响，不证明真流实时延迟、准确覆盖所有事件或任意长度总成本严格线性。

### [Evaluating and Advancing Multimodal Large Language Models in Ability Lens](https://arxiv.org/html/2411.14725v1)

v1 §3/Fig.3 与 §4/Tables 3–4 把 11 个既有来源重组为六类视觉能力并把 subtask 波动单列，对 14 个 MLLM 作离线评价，再沿训练保存点看不同能力的先升后降。能力挑点合并是有限实验分支；分桶、样本复用、相关任务及合并候选调参仍会影响结果，整套名称不能替代独立集验证或证明分项冲突因果。采用“保分项时间曲线而不是只报最后总体分”的局部经验。

### [FLARE: FP-Less PTQ and Low-ENOB ADC Based AMS-PiM for Error-Resilient, Fast, and Efficient Transformer Acceleration](https://arxiv.org/html/2411.14733v1)

精确 v1 §§3–5 披露 MRAM-SRAM 混合计算、dequantization-free PTQ、融合近似 softmax/重定标及 BitSift-GEMV。降低有效 ADC 位数是 PVT/能耗/精度共设计，不是任意模型换低位宽即可；非线性与量化比例仍必须在相容表示内执行。作者用 hardware characterization/评估器和 encoder 负载给出边界；不复现面积/能耗，不从图中推 LLM decode SLO。v1 摘要出现 RAP 名称而正文为 FLARE；仅采用正文可复核设计，不将其记为不同架构。

### [Efficient Long Video Tokenization via Coordinated-based Patch Reconstruction](https://arxiv.org/html/2411.14762v1)

v1 §2/Fig.2 把一个整体视频编码成 `xy/yt/xt` 三个潜平面，对采样坐标双线性读取并融合，decoder 只重建对应 patches；后续细调还会按帧用像素和感知损失。不是整个视频只处理被采样的像素，不是任意随机访问都无状态，也不是在线 causal codec。§3.2–3.4/UCF-101 的 128 帧×128² 对照用 1,280 tokens 和较高 token 数的 codec 比较 rFVD，T4 在同 3.125% 抽样比例、单 RTX 4090 24 GB 下随机 patch 的 rFVD 238、随机帧 479；两种 max batch 都为 13。Fig.8 与更高视频动态相关的退化是对三平面内容／运动分解的直接反证，不能外推到未测场景、分辨率和有监督在线视频。T3 的单卡生成对比还改变采样器与步数，不拿它单独估计 codec 加速。Ch23 已将整体 clip 编码、解码、下游 consumer 质量和存储成本分账；仅在日报保这个几何因子化工作点与反侧，不引入通用 codec 推荐。

### [Continual SFT Matches Multimodal RLHF with Negative Supervision](https://arxiv.org/html/2411.14797v1)

v1 §3.2–3.3 融合原 chosen 的 SFT 和把 rejected 输出转成视觉错误说明／校正后的 SFT；不是直接把错误答案作为正 label。Fig.2 与 §4/Tables 1–4 固定若干基座与数据来源比较继续 SFT、GT-DPO 等；Table 4 更大基座有分项不如 DPO。额外校正样本的质量、教师生成开销、算力和 offline 对齐覆盖仍计费。证据支持一种替代路线，不支持“DPO/PPO 的全部收益只来自负监督”或所有实现的模型驻留计数。

### [High-Resolution Image Synthesis via Next-Token Prediction](https://arxiv.org/html/2411.14808v1)

v1 §§2–3 将连续视觉 tokens 逐步建模，用 flow matching 定义单个 latent token 的条件生成，以 VoPE 与变分辨率样本组织处理不同空间尺寸，另有反馈选数据。GenEval/T2I-CompBench++ 和人评比较是成套配置；§7 的 feedback 对照不是全/等数据的 factorization 因果分离。序列级 AR 与每个 token 内的连续生成不冲突；是否值得替代整图扩散仍要算逐 token 串行、分辨率与全生成成本。

### [BIP3D: Bridging 2D Images and 3D Perception for Embodied Intelligence](https://arxiv.org/html/2411.14869v1)

v1 §3.1–3.4 组合 2D 预训练语义 features、空间位置 enhancer、相机内参标准化与多 view 查询；3D 输出仍依赖正确的观测几何和投影条件。§4 T2–3 与 §4.4/附录 A 对照 EmbodiedScan detection 与 grounding、含不同几何组件的版本。空间精度分依赖摄像机身份、数据分布和测试设置；单数据集 AP 与集成项不证明普适几何真值，间接感知收益不等可执行物理策略。

### [Prioritize Denoising Steps on Diffusion Model Preference Alignment via Explicit Denoised Distribution Estimation](https://arxiv.org/html/2411.14871v1)

v1 §§3.2–3.4 给从早期状态到当前 step 的逐步估计与从该 step 到终端的单次估计，用系数分析中段偏好优化；§4/Fig.3/Tables 2–3 在 SD1.5/SDXL 的评价中比较窗口与终端偏好。少量重点步可接近全步骤，但估计误差、latent 噪声日程和 reward/偏好指标同时决定结果。训练对齐的 credit 选择不等推理时可在所有采样器中删掉其他 steps。

### [ReVisionLLM: Recursive Vision-Language Model for Temporal Grounding in Hour-Long Videos](https://arxiv.org/html/2411.14901v1)

v1 §§3–5/Tables 1–4 在固定视频定位任务中比较长视频均匀处理与 coarse-to-fine 的分段读取；先找候选片段再增加局部密度，置信逻辑和短到长训练使细化并不适用于任意未训练 model。MAD、VidChapters-7M、层级／输入分帧消融支持有界计算下的局部定位，错误粗候选会漏后续真实事件，增长的每层读回和调用不能从片段上限抹掉。不是视频可永久无损丢帧的依据。

### [Large Multi-modal Models Can Interpret Features in Large Multi-modal Models](https://arxiv.org/html/2411.14982v1)

v1 §§2–4：对冻结 LLaVA-NeXT 的激活训练 SAE，按视觉 patch 活跃度构造供另一模型读的样例，再以 GroundingDINO/SAM 产 mask 或辅以人评，并观察选中特征干预对输出的影响。T1 的 IoU/CLIP 用 top-5 激活图，不是总体解释忠实度；T2 的模型与人评样本协议不同。解释词、检测器和激活选样都可能自带偏差，局部干预不是一般因果定位或幻觉消除证明。

### [ScribeAgent: Towards Specialized Web Agents Using Production-Scale Workflow Data](https://arxiv.org/html/2411.15004v1)

v1 §§3.2/4、Tables 1–3/7–8：把开放 LM 微调为 HTML 条件的下一步工作流动作生成器；在专有分布中比较数据量和输入长度，再在 Mind2Web 和 WebArena 判断直接生成和组合 agent。离线 exact match 不等全任务完成；WebArena 的数字还依赖外围 GPT-4o 控制器。现行 [v2 §§4.3、T7–8](https://arxiv.org/html/2411.15004v2#S4.SS3) 加入更强的 AgentOccam 对照、将摘要所报相对提升从 14.1% 改为 7.3%，也不再称所有五类均胜。因此仅保专用数据训练在该 setup 中的有效性与数据/控制器分工；不采用旧倍率、通用安全或已复现结论。v2 是窗外后续事件。

### [DyCoke: Dynamic Compression of Tokens for Fast Video Large Language Models](https://arxiv.org/html/2411.15024v1)

v1 §3.2/Figs.2–3：prefill 先按帧组的相似度合并视觉 tokens；输出过程观察到重心会从先前帧移开，因此在指定层为当前转移选 active KV。退出活动集合的条目放入 DP cache，下一步可重新纳入；省的是每步参与 attention 的读取，不等价于永久丢弃未选 KV 或证明它们不占内存。T3 LLaVA-OneVision-7B 单 A6000 上 MVBench 是单输出 token；T4 VideoDC 是 32 帧、多 token，T5 的非动态／随机消融和不同保留率下的弱项不保证等质量。裁剪打分、索引、辅助缓存和重读都要计费；部署的批量、并发、精度配置与 SLO 未由这两表确定。Ch45 已明确 prefill key proxy 与 decode query 的差异、两阶段剪除的独立计量，以及另一路的可回读历史；本文保 DP cache 的实现区别和针对 v1 的实证，不重复增章。

### [OminiControl: Minimal and Universal Control for Diffusion Transformer](https://arxiv.org/html/2411.15098v1)

v1 §3.2–3.5/§4/Tables 1–3：条件图像走现有 VAE，编码成与噪声 latent 并列的 tokens，以多模态 attention 与位置／强度条件交互，LoRA 只承担适配。与简单逐位置相加对照对非对齐条件尤其有用。12B FLUX.1 的 14.5M trainable parameters 不等整套参与参数、attention 成本或训练过程不变；原表另列计入 encoder 的口径，空间条件与主体一致性不同数据／步数，两张 80 GB H100、有效 batch 8。条件质量或生成配对偏差仍影响结果，不能从论文推出无损控制。

### [Context-Aware Multimodal Pretraining](https://arxiv.org/html/2411.15099v1)

v1 §3.2/Eqs.6–8 在 SigLIP/CLIP 的训练中增加由当前视觉样本集向 key/value buffer 求上下文的训练目标，测试侧改用少样本度量适配而非优化 backbone。§4/Tables 1–4 及 Fig.1 对 ViT 与 WebLI 规模和 21 个分类任务比较 zero-shot、16/32-shot 与缓冲区消融；ViT-S/16、1.5B 样本的对照最接近原问题。去梯度或使用 stale buffer 不是等价替代；可复用的是把下游预期读法纳入预训练，不承诺所有情境“无代价保零样本”。没有数据项级独立审验或自建模结果。

### [XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/html/2411.15100v1)

v1 §§3.1–3.5/Figs.4–8。局部规则内就能决定的 token 从 PDA 栈顶结点取预计算 accept/reject；跨越规则、需要看外层栈的剩余 token 才在线处理，context expansion 缩小后者。持久树共享栈祖先但每个请求保活动路径，并能回退到前一状态；CPU 的本步 mask 计算可与本步 GPU 模型前向重叠，最终仍在采样前合并。结尾把 `context-independent` 用在“减少动态数”处有文字冲突，以 §3.1–3.2 与相应图示为准。早期仓库与 PyPI artifact 已有，本文只采用当窗公开的论文实证，不把实现记作首发。

§4.1 在 Ryzen 9 7950X／RTX 4090、Llama-3.1-8B-Instruct、JSON-mode-eval、llama.cpp b3998/Outlines 作 mask 对照，JSON CFG 的 >100× 不是 schema 端到端倍率。§4.2 EPYC 7R13/H100 有 grammar cache，Table 1 batch 1/16 的 JSON schema TPOT 无/有约束为 6.2/6.3 和 9.0/9.2 ms；CFG 6.3/6.3 和 9.0/9.1 ms。Fig.10 对比其他整引擎，有 batch=32 因 600s API 超时未报；精度、部署请求形状与并发分布未由这些对照闭合。Ch51 只补运行时静态／动态职责、同步提交和回退，没写 SGLang 当前实现或语义保证。

### [Efficient Pruning of Text-to-Image Models: Insights from Pruning Stable Diffusion](https://arxiv.org/html/2411.15113v1)

v1 §3–4 比较同一 Stable Diffusion 2 的 text encoder 与 U-Net 剪枝，控制不同 sparsity 后分别看 FID、CLIP 和样例。只剪文本可更明显伤 prompt 相关分，只剪生成器更容易伤 FID；高比例有崩溃，且低比例各种指标并非同向。38.5% 是若干组件的权重稀疏组合，不是部署显存或端到端加速；原文不能建立模型通用的重要性分布或不需稀疏 kernel。

### [VideoRepair: Improving Text-to-Video Generation via Misalignment Evaluation and Localized Refinement](https://arxiv.org/html/2411.15115v1)

v1 §3.1–3.4 把 prompt 失配判定、保留对象提议与跨帧区域分解交给独立子步骤，再在可编辑 latent 区域重采样和重新提示，不在所有像素域全量重生成。§4/T1–3 与附录 D 对照 VideoCrafter2/T2V-Turbo、EvalCrafter/T2V-CompBench、候选数和局部步骤。计数、颜色和动作评价不是同一检查，VLM/分割漏检会固化错区，旧区域 latent 保留也不保证像素不变；反馈、分割、额外采样及候选排序全付费。

### [WildLMa: Long Horizon Loco-Manipulation in the Wild](https://arxiv.org/html/2411.15131v1)

v1 的 Teleoperation / Skill / Planner 与 Results 用固定低层控制器支持整身操作，会话式语言 planner 只组合已注册技能；以 CLIP 语言条件及示范数据比较未见物体的技能适用性。真实测试结果有失败任务，尤其规划选择与底层执行成功是不同随机事件。有限桌面／场地测试不能批准更广的动作或自主安全；Ch26 已分别留低层反馈 owner、任务/技能接口及物理执行 gate，因此无需重复框架小节。

### [DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving](https://arxiv.org/html/2411.15139v1)

v1 §§3.2–3.4/4.3–4.5，NAVSIM navtest 同 ResNet-34 感知对照，vanilla DDIM 20 步、anchor 截断同 U-Net 2 步、再换 cascade decoder，是三组不同变化。T2 PDMS 为 84.6/85.7/88.1；7/27/45 FPS 对应作者整体系统对照，而原单模态 MLP 仍 60 FPS；不把全部改善归为“两步”。模式多样性是代理指标，未提供任意路况的实车安全 / 相同比例收益；更好的 PDMS 不能批准动作提交或量产控制预算。

### [NonGEMM Bench: Understanding the Performance Horizon of the Latest ML Workloads with NonGEMM Workloads — v3](https://arxiv.org/html/2404.11788v3)

替换段配合版本史确认 [v2](https://arxiv.org/html/2404.11788v2)→v3，保留的新证据是 §4.2/Figs.7–8 的 ONNX Runtime CUDA 与 eager 派发对照：v2 已涉及 A100、4090、4060m 等硬件，v3 不是首次增加这些平台。v3 用 GPT2-XL/Llama2-7B 等比较 ORT 中 memory operators 与 eager 中非 GEMM 重占用项，说明工具链也重分配瓶颈；算子类别占比不是绝对延迟或跨模型通用值。§3 的独立 microbench 不能替代真实请求的端到端和尾部测量；部署精度、并发/SLO 不由这节结果闭合。不采未充分拆分的能耗或公式推断。

### [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI — v4](https://arxiv.org/html/2411.04872v4)

替换段与版本史确认为 [v3](https://arxiv.org/html/2411.04872v3)→v4。§2.3 二次复核中缺少假设的样本从 5/35 改为 6/35，附录 A 的受影响样题含更正与计算限时所需的输出精度说明。仅修正当时发布的复核计数和规则：复核子集不是全量，答案可自动比对不等于形式证明正确，少数题还可以低代价猜中。没有新验证表明整体排名或能力结论改变；不得向其他版本传播这个计数。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 用户暂停：腾讯混元整源与不可拆合编、`FDruZlKWUb` 不检索、不用于候选、Books 或无遗漏保证。只在用户恢复授权后，针对本日窗口重开该来源或单项。AI for Science 暂不纳入。

日期补证：[同期原站 News 两份快照](../_sources/daily-20241126/SOURCES.md#mcp包与公告是两种事件)恢复公告日期字段，关闭此前只见现行午夜值的缺口。公开可见事件与官方标注仍分别记；公告、包与可核规范的事件关系，不增加候选或挪动论文归属。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

用当期原始公告逐项核对 29 个家族的唯一性、所属版块和日期（27 条 New、两条 Replacement），逐项复查贡献、证据位置、外推边界和 Books 处置。查重抽检 RE-Bench、Tülu 3、AttriBoT、Tra-MoE 和早期 XGrammar 软件；重点回查 FrontierMath、NonGEMM、ScribeAgent 的实质纠错或版差，收窄 NonGEMM 表述到实际验证的工具链对照，不给替换事件重复打分。排除项分别抽检垂域 Agent、综述、单榜单、受限 runtime 及主线安全和修订信号；未重读与主线无关的宽列表。公告日期补证由 11-30 日报的独立智能体解析两个历史快照，核同对象 slug、日期及相邻 AWS/Styles 条目；不以 npm 版本代公告。Ch38 与 Ch51 写后由非书稿作者分别核对原文、实际段落和邻接。V3 报告校验、空白和变更范围检查通过；不是外部保留项已经核实的声明。
