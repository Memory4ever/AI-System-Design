# Daily Research — 2024-01-19

**规范：** V3
**窗口：** 2024-01-18 ～ 2024-01-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T21:15:24+08:00

## 1. 结论

官方 CS 保存榜的 642 个唯一条目是本窗原始列表，不等同逐篇全文审阅。35 个材料家族已通过独立复核（15 项深入、20 项标准）。异步 Local-SGD 的参数提交、动量刷新与本地步数分账，不把模拟用时当作真实集群墙钟；MORE 保留等价答案误判，CodeComplex 保留增广在两个固定测试集上表现方向相反的局部对照。Books 整合 3 项、已有覆盖 7 项、仅报告 25 项；Ch24、Ch27、Ch36 的实际改动均已独立写后复核。

## 2. 来源覆盖

仅查北京 01-18，即 UTC `[2024-01-17T16:00:00Z, 2024-01-18T16:00:00Z)`；[发现及原档](../_sources/daily-20240119/DISCOVERY.md)保留精确句柄和筛选理由。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)实际解析 1,441 条，窗内 0。 | 已检查 | RSS 结算该目录，不代表仓库和目录外全覆盖。 |
| SRC-ANTHROPIC | [01-19 Research 回放](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 32 条，头 01-14/次 12-07、末 2021-12-01，无下一页；安全内容仅核日界，不提取操作。 | 已检查 | 所保存可见目录内无本窗候选。 |
| SRC-GOOGLE-AI | [1 月博客](https://research.google/blog/2024/01/)七条、唯一 01-18 为 ASPIRE，定点对读先行稿；[DeepMind 6](https://deepmind.google/research/publications/page/6/)/[7](https://deepmind.google/research/publications/page/7/)夹窗无 01-18 标签，关联 N250 与 R493；AlphaGeometry 在线首发非刊期。 | 受阻 | [Google Publications 01-18 回放](https://web.archive.org/web/20240118124302id_/https://research.google/pubs/)仅筛选壳；博客和 DeepMind 截面不能补成完整 Google Publications。 |
| SRC-META-AI | [FAIR Publications 第 20 页](https://ai.meta.com/results/?page=20&content_types%5B0%5D=publication)24 个独立卡片，唯一两个 01-18 是 PyMoosh 光学数值工具和纳米光子学反设计指南，后一条为领域研究，均无本项目机制。 | 已检查 | 结算公开刊物目录的有界日期段，不宣称全站。 |
| SRC-QWEN | [01-30 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)五项，无本窗文章；[Qwen-VL 项目日志](https://github.com/QwenLM/Qwen-VL/blob/master/README.md)确认 01-18 VL-Max 开放体验；Qwen/Qwen-VL 默认分支按日 API 均 200 空数组。 | 已检查 | 开放体验是发布事实，不是当窗技术差额或可比竞争评测，不立候选；[01-25 系统介绍](https://qwenlm.github.io/blog/qwen-vl/)不倒填。历史 Space 元数据受限。 |
| SRC-DEEPSEEK | [01-13 官网](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)仅壳，[现站](https://www.deepseek.com/)与 [API changelog](https://api-docs.deepseek.com/updates/)不还原同期 Research 切片；LLM/MoE 默认分支按日 API 均 200 空数组。 | 受阻 | 复原 Jan18 作者目录、其它确切项目发布原件。 |
| SRC-MOONSHOT | [现行 Kimi Blog](https://platform.kimi.com/blog)和[目前最近历史可用快照索引](https://web.archive.org/web/20260330170939id_/https://platform.kimi.com/blog)所指回放、[机构仓目录](https://github.com/MoonshotAI)均非同期。 | 受阻 | 缺同期长上下文、训练或 Agent 技术目录，现站不能作日级负证。 |
| SRC-TENCENT-HUNYUAN | 用户暂停此必查源，本次未访问。 | 受阻 | 不自动恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)及可得最近回放 2026-06，未还原同期出版目录；ChatGLM3 默认分支同日 API 200 空数组。 | 受阻 | 不能把 DevDay 的后发副本当成本窗新公开接口；缺同期技术目录。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)，存档 API 的 US type 1 三页 47 个，最早 01-18T16:00Z 恰好是窗口右端，排除；type 2 两 locale 各 2 项更晚，CN type 1 空。 | 受阻 | 目录报告 52 而只取得 47，近同期历史目录未取得；不拿空响应/首屏当完备。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和[最近可得 2025-06 回放](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)不覆盖同期；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)默认分支按日 API 200 空数组。 | 受阻 | 不用后来目录或单一默认分支追认本窗零发布。 |
| SRC-XIAOMI-MIMO | [首个开源 MiMo 推理模型发行人记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)定于 2025-04。 | 不适用 | 仅限注册的 MiMo 研究路径。 |
| SRC-MINIMAX | [英语 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[团队项目目录](https://github.com/orgs/MiniMax-AI/repositories)与 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)的可见内容均未恢复同期；最近英文站旁证为 2026-06。 | 受阻 | 历史研究目录缺失，既有 abab6 署名转载日期不计新发布。 |
| SRC-ARXIV | [01-18 官榜 05:03:38Z 原件](https://web.archive.org/web/20240118050338id_/https://arxiv.org/list/cs/new)三栏 356/52/234、连续 642 个唯一 ID，末 `2401.08556`，无下一页。主题浏览、定点版本对读与具名筛选已结算，见[发现记录](../_sources/daily-20240119/DISCOVERY.md)。 | 已检查 | 只结算保存原榜与有触发的原件；MCMI 精确评价的跨站时间缺口另列 §5。 |
| SRC-OPENREVIEW | [GET Workshop 作者稿](https://openreview.net/pdf?id=f9eVDYrKXI)定点证旧；[CodeComplex 匿名稿回放](https://web.archive.org/web/20240411171905id_/https://openreview.net/pdf?id=8tGu1pNUnN)已用于区分旧数据、旧 Python 读数与 arXiv v1 新 Java 矩阵；[MCMI 论坛](https://web.archive.org/web/20240416082341id_/https://openreview.net/forum?id=yV6wwEbtkR)和后截面 PDF 亦取得。 | 受阻 | GET、CodeComplex 的本次判题已结算。现行论坛/API 验证受限，MCMI 仍缺能给 T1–2 定日的公开附件修订史，隔离见 §5。 |
| 表外：[DeepSpeed FastGen 作者发布](https://www.deepspeed.ai/2023/11/05/deepspeed-fastgen.html) | 定点对读早稿，旧文已披露原调度主体，只留原榜 v1 新增微基准。 | 已检查 | 不重计 2023 发布，不扫 DeepSpeed 全仓。 |
| 表外：[DiffClone 作者挑战页](https://sites.google.com/view/iitkgp-nips23toto/home) | 取实际挑战稿，对读 T1–3 已有同一仿真与实体比较。 | 已检查 | 不依 PDF 内部日期声称外站实际发布时间。 |
| 表外：[GH Archive](https://www.gharchive.org/) | 只读 MCMI 的 2023-09-28 20Z `PushEvent` 与 CodeComplex-Data 的 2023-12-21 07Z `PublicEvent` 两个小时的具名事件；再核固定 Git 提交和历史论坛。 | 已检查 | 证预窗工件，不把 Git 提交时钟或 Note 日期当论文各表的公开时点。 |

## 3. 候选与判断

本节包括独立首批、GET 与 HuixiangDou 的当窗增量、[A 批](../_sources/daily-20240119/INDEPENDENT_EVIDENCE_BATCH_A.md)十项、[B 批](../_sources/daily-20240119/INDEPENDENT_EVIDENCE_BATCH_B.md)十二项和末轮五项；不计代表排除或外部保留项。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SiT v1](https://arxiv.org/pdf/2401.08740v1) | 2024-01-18 | 固定 DiT 主干拆路径、速度/score 目标与反向数值采样。2+2+3=7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向) |
| [Fixed Point Diffusion Models v1](https://arxiv.org/pdf/2401.08741v1) | 2024-01-18 | 步内隐式求解和跨步初值复用，并重分外步/内迭代的计算预算。2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#commitment-policy-可以从未来稳定轨迹学习)的去噪步间 warm start，见 §4。 |
| [Diffusion-ReTrac v1](https://arxiv.org/pdf/2401.09031v1) | 2024-01-18 | 降低扩散时刻引发的范数支配，改变梯度归因代理的量尺。2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)的双侧梯度量尺段，独立 POST 通过。 |
| [VideoCrafter2 v1](https://arxiv.org/pdf/2401.09047v1) | 2024-01-18 | 比较同一空间适配配方在不同底座训练史下的画质与运动反侧。2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#latent-reuse-受-subspace-shift-约束)的底座训练史段，独立 POST 通过。 |
| [InternEvo v1](https://arxiv.org/pdf/2401.09149v1) | 2024-01-18 | 规划时联合切分/冗余与执行时的 overlap、内存工作区。2+3+2=7 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 HSDP](../../../../books/part-04-training-system/39-zero.md#混合分片与梯度累积的两个同步域)的拓扑分片与跨组复制；同计划 overlap 对照仅报告。 |
| [Fwd-Prompt v1](https://arxiv.org/pdf/2401.09181v1) | 2024-01-18 | 分账限制旧任务梯度冲突与利用预训练梯度空间，分别评价遗忘和前向迁移。2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#trainable-subspace-也是-continual-sft-的评估变量) |
| [GET，arXiv v1 相对 NeurIPS 2023 稿](https://arxiv.org/pdf/2401.08639v1) | 2024-01-18 | 重要修订，只处理 §4 额外教师样本对的质量/成本工作点，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [HuixiangDou v1 的拒答评价](https://arxiv.org/pdf/2401.08772v1) | 2024-01-18 | 分开相关性识别、误拒与打分模板偏移；01-14 工件的实现不是当窗新增。1+2+2=5 | 标准完成 | 仅报告：技术群的本地标注对照没有建立可移植的拒答默认、阈值或话题泛化。 |
| [FastGen arXiv v1 的微基准差分](https://arxiv.org/pdf/2401.08671v1) | 2024-01-18 | 重要修订：相对 2023 作者发布新增按每次 forward 的 token 预算量测；不重复评分。 | 深入完成 | 仅报告：单次 forward 控制不能给线上请求批调度定最优。 |
| [GKD v3 相对 v2](https://arxiv.org/pdf/2306.13649v3) | 2024-01-18 | 重要修订：增补同尺寸异 checkpoint 的蒸馏对照和采样开销；不重复评分。 | 深入完成 | 仅报告：新增工作点不改变师生监督身份与训练费的分账。 |
| [FIKIT v3 相对 v2](https://arxiv.org/pdf/2311.10359v3) | 2024-01-18 | 重要修订：增补单服务 profiling 与可共享稳态的不同费用；不重复评分。 | 深入完成 | 仅报告：可辨别成本阶段，但不是存在竞争时的保证或新调度机制。 |
| [LQ-LoRA v2 相对 v1](https://arxiv.org/pdf/2311.12023v2) | 2024-01-18 | 重要修订：增补同量化成品的下游评估，显示任务退化分化；不重复评分。 | 深入完成 | 仅报告：该成品反证不改变按目标任务验收和按实际后端测量的合同。 |
| [DiarizationLM v2 相对 v1](https://arxiv.org/pdf/2401.03506v2) | 2024-01-18 | 重要修订：增加把参考说话者标签映到实际 ASR 词的训练对照；不重复评分。 | 深入完成 | 仅报告：电话语音标签协议的局部对照，不能推广为转录或身份提高。 |
| [SummaryMixing v2 相对 v1](https://arxiv.org/pdf/2307.07421v2) | 2024-01-18 | 重要修订：增补 ASR、语义和词触发任务，不重计序列均值混合本身；不重复评分。 | 深入完成 | 仅报告：无新增流式可见性约束，不从整句均值推因果执行。 |
| [ReFT v1](https://arxiv.org/pdf/2401.08967v1) | 2024-01-18 | 分开监督启动、在线采样成本与最终答案奖励的有效域。2+2+3=7 | 深入完成 | 已有覆盖：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md#ppo-没有解决-reward-correctness)已有奖励资格与优化器分责。 |
| [COCO Instruction Finetuning v1](https://arxiv.org/pdf/2401.08968v1) | 2024-01-18 | 对照前轮固定短答约束对后轮原视觉任务的影响。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多轮历史与请求受理资格纳入输入身份)已有多轮历史作为输入身份的测量约束。 |
| [ASR Guided Attention v1](https://arxiv.org/pdf/2401.08835v1) | 2024-01-18 | 对比上下文短语对齐监督，并分别测列表内外误差。2+1+2=5 | 标准完成 | 仅报告：限定该 ASR 条件列表与对齐比较，无长期通用默认。 |
| [Synergy v1](https://arxiv.org/pdf/2401.08637v1) | 2024-01-18 | 在小型 MCU 间拆图执行并把链路纳入运行计划。2+2+2=6 | 标准完成 | 仅报告：实物结果限 tiny MCU 配置，不推通用 LLM 放置或服务保证。 |
| [异步 Local-SGD v1](https://arxiv.org/pdf/2401.09135v1) | 2024-01-18 | 分开参数提交与动量刷新，按相对速度调整 worker 本地步数。2+2+3=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#arrival-bias-与-stale-direction-是两种独立误差)的参数提交与动量刷新段，独立 POST 通过。 |
| [SpecGen v1](https://arxiv.org/pdf/2401.08807v1) | 2024-01-18 | 验证器反馈与独立候选规范筛选。2+2+2=6 | 标准完成 | 仅报告：小程序的局部验证对照不改变规范声明的真值要求。 |
| [DPR v1](https://arxiv.org/pdf/2401.09038v1) | 2024-01-18 | 分开预训练几何辅助、部署视觉与可选本体观测。2+2+2=6 | 标准完成 | 仅报告：Ch26 已分训练辅助与部署观测，不把所测 RGB 条件外推到任意动作。 |
| [ALDM v1](https://arxiv.org/pdf/2401.08815v1) | 2024-01-18 | 比较像素布局监督和训练多步展开。2+1+2=5 | 标准完成 | 仅报告：所测布局一致性与图像质量的取舍不改条件分工。 |
| [Apollo v1](https://arxiv.org/pdf/2401.09192v1) | 2024-01-18 | 浅网优先训练时给部分深层训练机会，随后插值延深。2+1+2=5 | 标准完成 | 仅报告：固定训练族的深度课程对照不足以给普遍算力或墙钟默认。 |
| [T-Foley v1](https://arxiv.org/pdf/2401.09294v1) | 2024-01-18 | 普通配音将类别与分块事件时序分开。2+1+2=5 | 标准完成 | 仅报告：细粒度时间条件与质量、费用之间没有统一默认。 |
| [SceneVerse v1](https://arxiv.org/pdf/2401.09340v1) | 2024-01-18 | 结合场景图生成描述与人工指代，区分未见场景与未见文本。2+2+2=6 | 标准完成 | 仅报告：工作点和严格留出反例不改变 grounding 的观测边界。 |
| [CnC v1](https://arxiv.org/pdf/2401.09048v1) | 2024-01-18 | 将局部深度与全局外观的条件路由分开核冲突。2+1+2=5 | 标准完成 | 仅报告：局部条件干扰不建立新的通用优先级或几何真值。 |
| [Semantic Video Composition v1](https://arxiv.org/pdf/2401.09195v1) | 2024-01-18 | 将可编辑性与跨帧连续性分开测量。2+1+2=5 | 标准完成 | 仅报告：时间代理改善伴语义反退，不能建立视频合成默认。 |
| [Relational Reasoning v1](https://arxiv.org/pdf/2401.09042v1) | 2024-01-18 | 分开关系表示、实体规模与组合外推的评价条件。2+1+2=5 | 标准完成 | 仅报告：有限合成关系任务不改一般推理声明及其验收。 |
| [Code Simulation v1](https://arxiv.org/pdf/2401.09074v1) | 2024-01-18 | 对照确定执行与模型在依赖顺序变化时的模拟读出。2+1+2=5 | 标准完成 | 仅报告：短程序局部反例不改变确定执行作为参照的约束。 |
| [G-Safe v1](https://arxiv.org/pdf/2401.09290v1) | 2024-01-18 | 受测 GPU 共享配置下分基线汇报防御开销。2+2+2=6 | 深入完成 | 仅报告：聚合开销不扩大配置适用性或隔离保证。 |
| [SAiD v1](https://arxiv.org/pdf/2401.08655v1) | 2024-01-18 | 对比通用可编辑动画的对齐条件与多样性反侧。2+1+2=5 | 标准完成 | 仅报告：受测语料和通用 rig 的对齐、平滑和变化取舍。 |
| [NODI v1](https://arxiv.org/pdf/2401.08689v1) | 2024-01-18 | 固定图像编码器比较学得噪声分数与解析 stable point，分近远分布。2+1+2=5 | 标准完成 | 仅报告：有限图像 OOD 的评价反例，不改通用上线阈值。 |
| [TextureDreamer v1](https://arxiv.org/pdf/2401.09416v1) | 2024-01-18 | 比较少视图物体材质迁移的图像相似与目标几何一致。2+1+2=5 | 标准完成 | 仅报告：目标网格已给定，局部对照不改变几何条件分工。 |
| [MORE v1](https://arxiv.org/pdf/2401.09395v1) | 2024-01-18 | 人标揭示数学判分器把代数等价答案错判；区别根题和衍生题。2+1+2=5 | 标准完成 | 仅报告：一份局部 scorer 反例，不改 Ch66 的独立校验分工。 |
| [CodeComplex v1 的 Java 跨域评价](https://arxiv.org/pdf/2401.08719v1) | 2024-01-18 | 重要修订：新 Java 矩阵显示同一训练变动可令两个固定测试集的结果方向相反；不重复评分。 | 深入完成 | 仅报告：是泛化反证，不给增广、域重合或标签口径定因果。 |

## 4. 证据与知识整合

### [SiT v1](https://arxiv.org/pdf/2401.08740v1)

§2 定义插值路径、预测速度/score 和反向 ODE/SDE 分工；§3 与 T4–8 是固定 DiT-B、400K、ImageNet 256、报告的 250 NFE 对照，ODE 用 Heun、SDE 用 Euler–Maruyama。只改变速度目标下的路径时，T6 的 VP/Linear/GVP FID 为 39.8/34.8/34.6；T8 GVP 速度在 `β_t` 下为 32.9，Linear 速度在 `sin²(πt)` 下为 33.3，`Linear + score + β_t` 反到 41.0，系数优劣依赖训练目标与路径。T1 的等规模 400K SiT-XL 17.2 对 DiT-XL 19.5，不与 7M/CFG=1.5 的 2.06 对 2.27 混报。后组 SDE recall .59 对 ODE .60，也非全指标单调改善。NFE、CFG 额外分支、全训练和解码墙钟不同；未复现，不能授权端到端加速或跨域 FID 优势。Ch24 已先把概率路径、训练回归对象与积分器拆开，此报告只补一份配平经验边界，不提书稿扩写。

### [Fixed Point Diffusion Models v1](https://arxiv.org/pdf/2401.08741v1)

§3.2–3.4：显式前后层之间是可多次迭代的同权重块；相邻 timestep 的上次隐式解可作初值，不缓存最终图像，也不跳过本次求解。训练用近似固定点后再对末步回传的 JFB，非完整隐式梯度。§4.2、T1、Fig4 固定近似块预算看外步/内迭代重分配；同 280 块下少迭代、多外步可优于 DiT，而靠近每步 26 次的对照略差。Fig6 显示复用主要帮助内迭代少/低噪段，内迭代多几乎无益，最噪时刻不总改善；相邻末次迭代差是收敛代理，图中 FID 支持样本仅 1,000。块计数口径含前后层，不直接等 GPU 端到端时延、训练省费或求解器普遍有效。Ch24“相邻去噪状态还可复用迭代求解器的初值”现有段已写前步解只供初始化、本步继续求解、失败回退和块预算不等墙时；本窗补实证边界，不改书。

### [Diffusion-ReTrac v1](https://arxiv.org/pdf/2401.09031v1)

5 分按标准审阅，仅因长期知识差额加深必要部分：§4.1–5.2（方法与偏置分析）、Eqs.7–9 和 §6 的两项相关实验。TracIn 用于扩散时，训练侧随机时刻和测试侧多时刻梯度都可因范数支配改变代理；稀疏抽取时刻只降计算预算，不能自行消偏。Eq.9 分别归一训练侧梯度和测试侧每个时刻、噪声样本的梯度再聚合，不是事后归一总分。§6 Fig.4 的 CIFAR 飞机与 200 张 MNIST 零字符混合实验用类别归属作代理；同节 T1 才是 16 个查询各自 top-k 的并集占比，例如 ArtBench-2 top10 从 .293 升到 .812。去重率高不等因果更准，类别命中也不等单图来自某训练样本。保 checkpoint、子时刻和噪声样本/梯度成本，未验证真实删除重训、身份或私有数据。Ch27 已写的 `SF-2024-ARXIV-2401-09031` 段只补两侧量尺：在该次梯度贡献中，训练侧用该训练事件抽到的时刻。不是给样本跨 checkpoint 固定时刻。独立 POST 通过。

### [VideoCrafter2 v1](https://arxiv.org/pdf/2401.09047v1)

用确版 PDF §3.1–3.2、§4.1/4.3 T3–4。相同初始化和训练数据的 full 与 temporal-only 对照由 SD 初始化，WebVid-10M 配 LAION-COCO；再用 JDB 静图干预空间/时间层。同一 spatial LoRA 配方分别训练在两个底座上，并非互换已训练权重：T3 的 temporal-only 底座有更高技术画质分（72.74 对 full 的 59.60），而 T4 的 full 底座获 87% 的动作偏好；不同量尺不合并。“先全训，再静图微调空间”是作者在该设置的取舍；full 底座的空间直调对空间+时间直调也不是各指标同向，另一次动作偏好为 67%。§4.1 给 512×320 的联合训练与 512×512 静图扰动设置，前者 32 A100、270K 步、batch128，LoRA 扰动 8 A100、30K 步、batch256，不解释为系统省时保证。静图来源、DOVER、人评人口和外部模型训练未知均限外推；不说已物理解耦或普遍运动保持。作者的 01-18 项目/报告与 01-26 checkpoint 分开。Ch24 已写的 `SF-2024-ARXIV-2401-09047` 段只补训练史改变同配方的可用范围，独立 POST 通过。

### [InternEvo v1](https://arxiv.org/pdf/2401.09149v1)

§3.1–3.2/Fig3–4 同时计算参数、梯度、optimizer state 和长度分段带来的显存/collective 预算；允许组内分片、组间有意冗余，减少部分跨节点大流量而增加驻留。§4.3–4.4 把下一层参数提前准备与 backward 的模块粒度 all-gather/reduce-scatter 分开，通信池双缓冲与提前整理空闲小块不是免费的 overlap。§5.1–5.4 为 16×8 个 80GB Ampere、节点 NVLink/NVSwitch、跨节点 4 路 HDR；§5.3.2–3 在相同 parallel plan 的 13B 对照中，开启 selective overlap 的 TGS 增幅随长度从 0.9% 到 75.2%；个别 OOM 同时受通信池可用性影响，不能归单开关。在 30B/65B 4K，自动找到的策略与 Megatron-LM 一致并可并列；基线选择为作者手设最快不 OOM，max-length 工作点另调微批。MFU、TGS、容量、搜索成本和同质量收敛分别算。Ch39 HSDP 已承担组内分片、跨组对应 shard 复制与必要同步，不在 Ch36 重写；选择性 overlap 只保上述同计划、长度与工作区约束下的报告对照。

### [Fwd-Prompt v1](https://arxiv.org/pdf/2401.09181v1)

§4.2–4.4 分离可复用 prompt pool、用既有任务核心空间的正交剩余减冲突、利用预训练空间保留可迁移方向；不是把所有参数或全部训练样本锁住。§5.1 的前向度量是到该任务后相对于直接指令微调的差值，另计旧任务的最优历史退化；T1 的 A4 是固定四任务链和预训练任务上的汇总，含 CIDEr 与 VQA 准确率，不当成同量纲的统一百分点。T2 完整 77.14，去 pool 63.59、去 projection 74.82、分离 pools 74.71，说明机制组合而非单独投影决定全部表现。T3 660 分钟慢于 SeqIT 502、快于 EProj 972；约 48.5M 可训练参数和不保留旧样本不消除梯度/SVD、pool 和模型训练费用。普通 InstructBLIP 固定任务顺序的局部证据，不推跨任务正迁移或无遗忘。Ch29 的 Continual SFT 已要求固定更新空间/顺序并分验获取和保持；这个局部比较不支持更换通用默认。

### [GET，arXiv v1 相对 NeurIPS 2023 稿](https://arxiv.org/pdf/2401.08639v1)

[2023 年会刊全文](https://papers.neurips.cc/paper_files/paper/2023/file/82f05a105c928c10706213952bf0c8b7-Paper-Conference.pdf)已具固定点学生、确定性教师采样的配对训练、同名模型和 T3–5。对读本窗公告 v1 后只采用 §4 新段「Scaling Training Data」：conditional CIFAR-10 的 GET-Base 用 2M 教师配对，5.66 FID/9.63 IS，对照同名 T3 项 6.25/9.40。按文中 35 次教师 NFE/样本，生成 2M 数据约 70M teacher NFE，既有 1M 为 35M；不与训练轮次/内存预算、学生里隐式求解或单步外层混账。PD/CD 对照配方和 teacher 不同，§6 的确定性、单值配对前提不变；不推净加速或成本普遍下降。Ch24 的蒸馏段已明确教师产样、学生完整轨迹和独立采样计费，不因 CIFAR-10 单工作点另立长期机制。

### [HuixiangDou v1 的拒答评价](https://arxiv.org/pdf/2401.08772v1)

[01-14 有时区的预发布记录](https://github.com/InternLM/HuixiangDou/releases/tag/v0.1.0rc1)与[当时固定的 README](https://github.com/InternLM/HuixiangDou/blob/2655530/README.md)已有拒绝/回答分离和 text2vec 示例。只采用 01-18 纸面新增的 §3.2/T1 和 §3.3：数百个由人工判领域相关的群内容，两种 embedding 在原作者的拒答判断上分别是 precision/recall .99/.92 和 .95/.81；另一个加打分示例的试验中，所报告 7,753 项分数全升，并非无关输入变低、相关输入变高的双侧分离。原文不给可复算逐类分母，也不保证打分人口与前组同切分；不推误触率、跨群沉默率或通用检索增益。门前判触发、不答、误拒和回答质量要分别度量；标注、检索、embedding、人工处理和消费模型均计费。这是已知群组设计的一份实证反侧，不为新阈值或 route 申请改书。未访问用户真实话语、未运行工具。

### [FastGen arXiv v1 的微基准差分](https://arxiv.org/pdf/2401.08671v1)

[2023 作者原文](https://www.deepspeed.ai/2023/11/05/deepspeed-fastgen.html)已披露 SplitFuse 和双 SLO 口径。只取 §3.1 Fig.1–2 的单次 forward 对照：按 token 数和组成观察内存带宽受限区与吞吐饱和区，而不是在真实到达流上验证均分批的最优调度。§3.1.3 的凹性比较要共享测量曲线和自变量条件，实际步长、驻留 KV、队列、TTFT 和 TPOT 都可能改变结论。只报新增微基准，不把旧方法或旧基线倍率重计；不改请求级调度规则。

### [GKD v3 相对 v2](https://arxiv.org/pdf/2306.13649v3)

[v2](https://arxiv.org/pdf/2306.13649v2)已有学生生成前缀供教师评分和不同尺寸蒸馏。v3 A.1 Fig.A.11 新增同架构同尺寸、不同 checkpoint 的 GSM8K calculator 条件：教师曾在该任务 SFT（20.5），学生起点未直接训练该任务（14.4）。A.2 学生采样对固定序列的约 1.8/2/2.2 倍开销对应另一组师生尺寸比，不是 A.11 同尺寸试验的费用。这是训练监督与成本的新工作点，不证明同 checkpoint 自产真值、不改变蒸馏分责，也不推出部署推理省钱。

### [FIKIT v3 相对 v2](https://arxiv.org/pdf/2311.10359v3)

[v2](https://arxiv.org/pdf/2311.10359v2)已有调度和混跑比较。v3 §4.3–4.4 Fig.14–15 才加入单服务基线：七个模型/框架组合各 1,000 次推理，预量测后进入可共享稳态的 JCT 开销为 0.09%–4.93%，执行 profiling 时为 34.52%–71.78%，均比较 NVIDIA 默认环境。无实际竞争的两阶段对照不证明混跑隔离、尾延迟或恒定低开销；变更输入和工具链后重测也要计费。只报告阶段成本，不改调度机制。

### [LQ-LoRA v2 相对 v1](https://arxiv.org/pdf/2311.12023v2)

[v1](https://arxiv.org/pdf/2311.12023v1)已有低秩、Fisher 量化和分配方法。v2 §4.2/T3 固定名义 2.75 bit、rank 64 的成品，T4 才加下游任务：70B 有效 2.85 bit，GSM8K 从 16-bit 的 53.7 到 45.6，而六任务均值为 67.7 对 65.3；7B 的 MMLU 39.0 到 39.3、GSM8K 14.9 到 7.4。不能用平均或困惑度替目标任务，也不由平均权重位数推运行峰值和吞吐。校准、Fisher、SVD、低秩增量与实际后端费用分账；仅报告同成品的分项反证。

### [DiarizationLM v2 相对 v1](https://arxiv.org/pdf/2401.03506v2)

[v1](https://arxiv.org/pdf/2401.03506v1)已有保持原词并转移说话者标签的 TPST，以及把系统标签投到参考词的 deg2ref。v2 §3.5.1 新增把参考标签投到实际 ASR 词的 hyp2ora 和 mixed 训练。T1 同源双人电话 Fisher/Callhome 的 WDER 从 deg2ref 3.94/5.33 到 hyp2ora 2.37/4.25；T2 的 WER=0 是另用人工原词，不是改善 ASR 文本。词对齐、标签来源、二次转移与 LLM 费用要保留；只报告这组标签合同，不主张身份核验或跨域提升。

### [SummaryMixing v2 相对 v1](https://arxiv.org/pdf/2307.07421v2)

[v1](https://arxiv.org/pdf/2307.07421v1)已有序列均值与局部分支及 CommonVoice；v2 §3.3/T2 增补 AISHELL-1、Ted-Lium 2、SLURP 与词触发。无外部 LM 的 90–100M 组中，AISHELL-1 WER 两法均 5.7，Ted-Lium 2 为 7.8 对 7.9，SLURP-F1 .773 对 .771；lite 的部分 WER 反退。WER、F1 和触发准确率按消费者分账，整句均值没有证明流式因果可见性，复杂度也不是完整推理费用；仅报告新评测。

### [ReFT v1](https://arxiv.org/pdf/2401.08967v1)

§3.1 用 CoT SFT 启动后在线 PPO，同题源不代表同 token、采样与反传预算。§4.4 T2–3 比较普通数值和多选格式：MathQA 数值版的 Galactica 41.1→44.9、CodeLlama 36.3→41.0，不能把多选标签当同等有效的中间步骤奖励。§5 T6 的 GSM8K 72.7、去部分奖励 70.9、去 KL 后崩溃只限受测配置；T4 的 100 样本投票或重排另计推理成本。Ch32 已分开奖励规格、优化器与产品验收；这里保一个奖励资格反例，不认证内部推理步骤。

### [COCO Instruction Finetuning v1](https://arxiv.org/pdf/2401.08968v1)

§3 用 COCO 图像配多个指令来源，不是只用 COCO 原标注；§4 的额外首轮固定要求一个词回答图像中心颜色，次轮回到同图原任务。T3 同 LLaVA-1.5-13B 基座，MM-Vet 基线单轮到两轮为 36.0→29.2，本法 35.4→37.5，但本法 spatial 分项仍 29.1→25.4。数据制备、指令重复和两轮消费都计费。只支持该首轮约束会改变测量；Ch66 已要求绑定历史与机会集，不能推出任意多轮视觉对话能力。

### [ASR Guided Attention v1](https://arxiv.org/pdf/2401.08835v1)

§2–3 给 contextual Transducer 加短语注意对齐，CE 约束较硬的对齐，CTC 容许多条音频帧路径。§4 T2/Fig.2 分别报 LibriSpeech test-clean/test-other 的列表外 U-WER 和列表内 B-WER；空表时 CTC 不胜 contextual adapter，各 distractor 数也不能共用单一排序。无新增线上参数不消除训练对齐、列表制备维护与搜索开销。只报告受测列表合同，不给其他口音、词表和线上负载设默认。

### [Synergy v1](https://arxiv.org/pdf/2401.08637v1)

§5/§7 比较 tiny MCU 的子图分配和运行时拼接，规划把算力和链路同时计入：只有减少的设备计算足以抵消设备间中间结果传输时，拆图才有机会改善时延。证据限作者实物型号、网络、模型与拆图配置；需同时计通信、等待和各设备内存，不把该小型模型的平均结果外推至 LLM、任意异构应用或 SLO。只留作 MCU 案例，不写 Ch56。

### [异步 Local-SGD v1](https://arxiv.org/pdf/2401.09135v1)

§5 Alg.3 的 DN 在每次接纳到达的伪梯度后都更新全局参数，但只在每 N 次服务器更新时刷新动量；间隔内积累伪梯度并保留旧动量。与只在缓冲满后才提交参数的比较分开。DyLU 的 Eq.6 根据设备相对速度调本地更新**步数**，不调学习率；Alg.4 分别设置两者。§6 的高斯混合分类 toy 只展示优化差异；§7 C4 实验 T3 的 150M 最终困惑度是同步 DiLoCo 17.23、朴素异步 18.08、DN+DyLU 17.26，不能说组合胜同步，亦不能把组合的差额全归 DN。§3.2 的确定性模拟用时基于真实设备统计，不是实际异构集群墙钟，不覆盖真实拥塞或恢复。Ch36 已写的 `SF-2024-ARXIV-2401-09135` 段只补参数提交与动量刷新时钟，恢复元数据是工程要求，不扩写 DyLU 配方或方向校正。独立 POST 通过。

### [SpecGen v1](https://arxiv.org/pdf/2401.08807v1)

§3.2–3.3 将 verifier 的反馈用于规范生成，再另选候选。§5.1 T2 的 120 个小程序中，每例固定十次尝试，四示例加对话通过 72 个，再加选择通过 100 个，嵌套循环为 13/21；另外 T6 的 15 例专家质量评分不能代替全样本语义验收。重生成、验证、人工审规格都计费；通过只对已写明的前置条件和 verifier 有效，不证明规格完备或程序安全，不采用漏洞探索。

### [DPR v1](https://arxiv.org/pdf/2401.09038v1)

ScanNet RGB-D 用于预训练几何辅助，所测策略部署时视觉输入可仅 RGB，本体状态另作变量。§IV TII 固定示范划分和超参并按定期验证选最优 checkpoint；TIV 六个 ManiSkill2 任务的 DPR 从 64.0 到 73.2 是加入本体输入的对照，不是 RGB-only 能力全面提升。少量受控实物试验不证明任意动作可舍弃深度，更不授安全执行；昂贵辅助预训练、策略训练与真实回归都计费。Ch26 已分别约束训练辅助与部署可用观测，只报告这组结果。

### [ALDM v1](https://arxiv.org/pdf/2401.08815v1)

§3.1–3.2 对普通图像合成分开布局分割监督与训练展开。§4.1 T1 的 Cityscapes T2I-Adapter mIoU 从 37.1 到 46.6、50.1，ADE20K 部分 FID 和 mIoU 却方向不同；T2 的文字编辑遵循与布局忠实也不是同一个指标。训练递推、分割模型、生成与代理评价都计费；固定 25 步不是免采样成本。只保布局条件选型对照，不推任意语义域。

### [Apollo v1](https://arxiv.org/pdf/2401.09192v1)

§3 浅深度优先训练时抽样较深子网以给共享深层训练信号，之后以深度插值换阶段。§4 Fig.7 的采样与不采样对照，在所测 BERT-Base 近损失点，作者给出约 41.6% FLOPs 差额；T4 的墙钟另计，各下游分项也不保证不降。要保训练数据、最终深度、阶段切换及全阶段费用，不能把少算 FLOPs 当系统净快或通用课程。

### [T-Foley v1](https://arxiv.org/pdf/2401.09294v1)

§2–3 将声音类别和分块事件时刻分别作为普通视频配音条件。T2 的 23 人混合提示评价中，BFiLM 的 temporal fidelity 为 4.41，普通 FiLM 4.11、TFiLM 4.00；这是人评读数，不是严格逐事件的真实音视频验收。Fig.3 的块细化加推断负担，FAD-P 并非单调改善。固定类别、条件制备与采样后再比较，不涉及声纹、声音克隆或身份。

### [SceneVerse v1](https://arxiv.org/pdf/2401.09340v1)

§3–4 用对象与场景图生成描述并配人工指代，不能把同场景多条生成文本看成独立样本。§5.2/T3 的严格未见场景中 Nr3D 为 32.4，低于 3D-VisTA 的 35.2；加入目标场景、只对描述做 zero-shot 的 41.9 是另一组，不能证明未见场景通吃。保 GT proposals、场景支持和文本制备成本；这些是室内 grounding 结果，不认证真实状态或行动。

### [CnC v1](https://arxiv.org/pdf/2401.09048v1)

§3.2–3.4 将局部深度与全局外观分路。Fig.7 固定深度看全局和局部提示冲突造成的区域干扰；T1 的组合不全同配，不能用另一行填补缺测。条件、训练与完整采样均影响比较，不从生成外观推出米制度量或通用条件优先级。只报告普通生成的局部条件分工。

### [Semantic Video Composition v1](https://arxiv.org/pdf/2401.09195v1)

§3.2–3.3 将反演的可还原/可编辑权衡与帧间连续分开。T1 相对 TF-ICON 的 Temporal Loss 为 7.51 对 127.30，而 Semantic Loss 73.91 对 57.34 反退；§4.4 Fig.5 的级联示例不是配平逐组件消融。反演、逐帧推理和最终视频评价均计费。只报告普通合成的语义与时序权衡，不采用仿冒或隐私应用。

### [Relational Reasoning v1](https://arxiv.org/pdf/2401.09042v1)

§3.2/§4–5 固定合成关系程序，改变语言或真值矩阵输入以及 10/20 实体的 IID/OOD 条件。矩阵有上下文截断，小 DLM 接受 few-shot 训练而非只靠提示，不能将各组差全归推理机制。局部关系较稳也不证明长组合或递归稳定；只报告在该受控输入身份和预算下的比较。

### [Code Simulation v1](https://arxiv.org/pdf/2401.09074v1)

§3–4 Figs.2–4、11 用确定 Python 执行为参照，分开短直线程序、依赖顺序、冗余和固定指令组合。CoSm 改善部分任务，附录仍有反例；每格 3×30 的规模和提示开销不支撑普遍算法模拟或可执行性保证。只用这些普通程序作评价，不做漏洞探索或测试未知目标。

### [G-Safe v1](https://arxiv.org/pdf/2401.09290v1)

§5–6 仅取防御聚合量测：Fig.7 在受测普通 GPU 混跑中平均较 MPS 增 4.84%，Fig.9(a) 受测 Caffe 训练负载较无保护原生 CUDA 增 4.5%–10%。两组基线不同，不能合成；受支持配置的成本不是其他框架、版本或硬件的隔离覆盖或安全保证。保留默认隔离，适用性未证时不替代独占运行。本报告不记录实现操作。

### [SAiD v1](https://arxiv.org/pdf/2401.08655v1)

§3–4 在通用可编辑动画参数上把语音对齐与运动平滑分开；§5 T2 去掉对齐偏置后，AV confidence 5.575→1.646、FD 6.791→64.060，而 multimodality 3.817→6.951，说明量尺不同向。平方误差版的 FD 和 WInD 也比完整配置略好，不能只看一个读数。限 BlendVOCA 所测语料、rig、训练和采样，费用包含语音编码、全生成与动画评价。不采用身份迁移或仿冒，只报告对齐与多样性的局部消融。

### [NODI v1](https://arxiv.org/pdf/2401.08689v1)

§3–4 以学得扩散噪声分数与解析 stable point 对照图像 OOD，区分近/远组。T1 的 DeiT-B 远组 AUROC 90.81/90.82 几乎相同，而 ResNet50 的学习版低于自身解析对照；不是所有 ViT 切片都相同。跨编码器的半径设置不同，Fig.2 固定半径的训练损失也不能单独把差全归维数。训练、解析比较及阈值校准分账；这些聚合指标不指定部署阈值、误报保证或安全覆盖。

### [TextureDreamer v1](https://arxiv.org/pdf/2401.09416v1)

§3.2/§4 在给定目标网格上以少量视图迁移普通物体材质；实验为四类对象、32 组图像和每类三种目标网格。T3 去 ControlNet 的 CLIP .8394 反高于完整法 .8296，但 Fig.10 的反侧是更像参考纹理仍可能忽略目标形状。不能把 T1 的主观比较当作同一个消融，也不能用图像相似认证三维真值。观察方向、掩码、给定网格、优化和渲染都计费；缺视角、光照烘焙与少见图案仍有失败。仅普通物体材质，不推开放式三维生成或身份重建。

### [MORE v1](https://arxiv.org/pdf/2401.09395v1)

§4.4/T1 只用 5 道 GSM8K 根题，经 44 类改写保留 216 道衍生题，根题下的样本并非独立，部分改写也改变任务。§5.1 用人类标注核 GPT-4 判分，例中把 `X×8(Y−2)=72` 错判为不等价于 `X(Y−2)=9`；在该批记录的 88.76% 一致率不能外推为其他题库、判分器或模型的表现。只采等价答案误判这一评估反例，不报通用数学能力或名次；保留确定的等价检查和争议的人审裁决，题目制备、答案标注与复核均计费。仅报告。

### [CodeComplex v1 的 Java 跨域评价](https://arxiv.org/pdf/2401.08719v1)

[旧匿名稿](https://web.archive.org/web/20240411171905id_/https://openreview.net/pdf?id=8tGu1pNUnN)已有各 4,900 条 Java/Python、随机与按题划分及代码增广。v1 Fig.1 的 `CCmp+` 是增广，不是补题面。新增只取 §3/T3 的 Java 跨域矩阵：PLBART 分别用 CoRCoD、CCmp、CCmp+ 训练，固定测试 CoRCoD 为 78.0/72.0/61.3，固定测试 CCmp 为 44.1/61.2/77.9。同一训练变动的方向随测试集反转；不能据此把差异归因于域重合、标签口径或某一增广操作，也不证明真实运行复杂度。Python T4 的部分读数（如 PLBART 55.4 和 74.4）已见旧稿 T2，不把整张 Python 表写成新增。只报跨域泛化反证；版本、训练与测试身份、按题隔离及增广费用仍须分账。

## 5. 缺口与下一步

- **已结算**：首批、[A 批](../_sources/daily-20240119/INDEPENDENT_EVIDENCE_BATCH_A.md)、[B 批](../_sources/daily-20240119/INDEPENDENT_EVIDENCE_BATCH_B.md)与[末轮判题](../_sources/daily-20240119/FINAL_HANDOFF.md#具名末轮判题)均已与 §3–4 对齐，没有剩余的已知可执行审阅。[发现记录](../_sources/daily-20240119/DISCOVERY.md#其余定点修订与实际覆盖)保留具名排除与版本勘误；Qwen-VL-Max 仅留来源事实。
- **Books 已结算**：FPDM 与 InternEvo 已有覆盖。Ch24、Ch27 与 Ch36 的实际段落见 §3–4；独立复核者已逐字核新增段和直接两邻，三处 POST 均通过。两份作者拟稿仅存[Ch24/Ch27 写前范围](../_sources/daily-20240119/BOOKS_PRE_PROPOSAL.md)与[Ch36 写前范围](../_sources/daily-20240119/BOOKS_PRE_CH36.md)，不是日级复核回执。
- **本窗终态保留项**：§2 的 Google Publications、DeepSeek、Kimi、智谱、Seed、ERNIE 与 MiniMax 缺同期目录或必要端点；仅在取得实际覆盖北京时间 01-18 的官方列表/同期回放，或具名、有日期的作者原件时定点重开对应行。Qwen-VL Space 与 AboutMe 只有得到带公开时点的载荷版本才重开对应工件。[MCMI](../_sources/daily-20240119/FINAL_HANDOFF.md#具名末轮判题)早公开实现和后截面 PDF 已证，仅隔离缺版本公开时点的 T1–2 评价差额；带公开时点的前版 PDF 或原始公开修订记录到达后才重开，不作正面计数。以上保留项不支持正面证据、Books 或无遗漏断言；混元保持暂停。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复算北京时间 01-18 原榜：356 New、52 Cross、234 Replace。核对来源实际停止点、[首批准入](../_sources/daily-20240119/INDEPENDENT_FIRST.md)、分批有效回执及末轮五项的精确版方法和对照；仅对普通排除按主题和理由抽核，不把 642 条作逐篇证据通过。CodeComplex 表 3 的两行是不同测试集、列是训练集，只收 Java 跨域对照，不重报旧数据与部分已见 Python 结果；MORE 的五道母题与 216 道派生题不等于 216 个独立样本。实读三处 Books 改动及前后正文，确认底座训练史、双侧梯度量尺、异步参数与动量时钟各归其 owner。MCMI、档案及其他缺口按 §5 隔离，不支撑完整覆盖。V3 格式检查独立于此处语义结论。
