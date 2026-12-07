# Daily Research — 2025-03-12

**规范：** V3
**窗口：** 2025-03-11 ～ 2025-03-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:52:00+08:00

## 1. 结论

本窗 56 个候选家族全部通过必要证据与 Books 判断：8 项已有覆盖、48 项仅报告，无实际 Books 写入。重要修订只审当窗差额，不重计老机制。推理阶段改变分片仍付迁移费用；训练中途改宽度须看检查点与学习率历史；内部信号读出不授因果或执行权限。整日复核已签，另隔离实际无法恢复的历史来源切片。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按北京日期解析；[同期 Research Index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/) 的 03-10 监控论文条目后直接到 02-27 GPT-4.5 card | 已检查 | 同窗 RSS 仅 [New tools for building agents](https://openai.com/index/new-tools-for-building-agents/)；两入口独立核，不作全渠道无遗漏断言 |
| SRC-ANTHROPIC | [Research](https://web.archive.org/web/20250311172133id_/https://www.anthropic.com/research) 60 条、[News](https://web.archive.org/web/20250312105835id_/https://www.anthropic.com/news) 100 条和[旧 Engineering](https://web.archive.org/web/20250315011023id_/https://www.anthropic.com/engineering)三项的窗内/窗后响应分组分别相同；[实取成对回执](../_sources/daily-20250312/INDEPENDENT.md) | 已检查 | 按已载入的历史目录和具名原件；无当窗新增命中，不是全站保证 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)与[技术稿卡](https://deepmind.google/research/publications/157741/)分开核；[Google Research 3 月技术博客](https://research.google/blog/2025/03/)；Pubs [窗前](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)与[窗后](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)各 15 个可见条目 | 已检查 | Gemini Embedding 正文公告在后一窗口；Pubs 窗后 13 个目录差集中三项相关者均已有窗前版本，其余不属本切片主线；不把目录采集时刻当论文发布日期，不覆盖未载入分页 |
| SRC-META-AI | [窗内 Blog](https://web.archive.org/web/20250311090315id_/https://ai.meta.com/blog/)和[窗后 Blog](https://web.archive.org/web/20250314032353id_/https://ai.meta.com/blog/)原始 dated cards 已核；[来源回执](../_sources/daily-20250312/INDEPENDENT.md) | 受阻 | 该 Blog 切片最新由 03-06 到 03-12；不能替代缺失的 FAIR 近窗出版目录 |
| SRC-QWEN | [Qwen Blog p3](https://qwenlm.github.io/blog/page/3/)的 03-24 VL-32B 与 03-06 QwQ-32B 夹窗；[QwQ-32B 官仓历史](https://huggingface.co/Qwen/QwQ-32B/commits/main)核 03-11 两次变更 | 已检查 | 两笔合为同一版本事件；不是权重更新或模型再发布 |
| SRC-DEEPSEEK | [API 变更日志](https://api-docs.deepseek.com/updates/#date-2025-03-24)从 03-24 接 01-20；[开源周索引](https://github.com/deepseek-ai/open-infra-index)七个具名仓库 Releases 和 [组织建仓切片](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A2025-03-10..2025-03-11&per_page=100) | 已检查 | 七仓发布记录在北京窗无命中；不扩到所有提交、issue 或未公开仓 |
| SRC-MOONSHOT | [Kimi 技术博客](https://platform.kimi.com/blog) 04-07／03-03；[MoBA](https://github.com/MoonshotAI/MoBA/commits/master/) 04-03／03-07；[Moonlight](https://github.com/MoonshotAI/Moonlight/commits/master/) 03-28／02-28 | 已检查 | 邻窗博客及具名仓库未见本窗技术变动，不以它们替组织全历史 |
| SRC-TENCENT-HUNYUAN | 沿用用户停查范围；未请求 | 受阻 | 只有用户恢复范围才重开，不作零命中断言 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[窗口 CDX](https://web.archive.org/cdx/search/cdx?url=www.zhipuai.cn%2Fzh%2Fresearch&from=20250301&to=20250331&filter=statuscode%3A200&output=json)、[GLM-4 发布线](https://github.com/zai-org/GLM-4) | 受阻 | 当月 CDX 未列目录快照；具名项目公告含 2025-04-14 等窗外事件，GitHub 公共 API 额度限制未取到 03-11 提交切片；待同期原目录或带日的具名技术原件，不宣称无遗漏 |
| SRC-BYTEDANCE-SEED | [Seedream 2.0 项目页](https://seed.bytedance.com/en/seedream2_0)及[论文、博客与早期官仓切片](../_sources/daily-20250312/INDEPENDENT.md#来源可结与外部边界) | 已检查 | 只以 03-11 项目技术页作本窗事件，03-12 正式发布不回填；单独保留 Flux 仓库同窗 release/commit 接口限流，未作为零事件 |
| SRC-BAIDU-ERNIE | [原博客路径](https://ernie.baidu.com/blog/zh/)、[当月 CDX](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&from=20250301&to=20250331&filter=statuscode%3A200&output=json)、[财报的产品线说明](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)、[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) | 受阻 | 当前页仅晚近动态；当月 CDX 未列存档；财报不足以给 03-11 技术原件，GitHub API 额度限制阻断提交切片。待旧目录或具名发布原文 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 业绩披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)标明首个 MiMo 推理模型在 4 月 | 不适用 | 本窗无该研究线 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[当月 CDX](https://web.archive.org/cdx/search/cdx?url=www.minimax.io%2Fblog&from=20250301&to=20250331&filter=statuscode%3A200&output=json)、[MiniMax-01 原始发布](https://huggingface.co/blog/MiniMax-AI/minimax01) | 受阻 | 当前中英目录未恢复历史段，CDX 未列当月旧 Blog，MiniMax-01 是 01-15，API 额度限制未取到当日提交窗。待同期目录或具体语言/生成工程发布 |
| SRC-ARXIV | [官方 CS 历史原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)，New 1062／Cross 91／Replacement 730；[四主题实际搜索范围](../_sources/daily-20250312/DISCOVERY.md#四主题补查实载边界)与[具名停止点](../_sources/daily-20250312/DISCOVERY.md#末批具名歧义的实际停止点) | 已检查 | 四主题和补词切片、相关 Cross 标题和具名重要修订已处置；不将 1883 个榜位当审阅队列或声称全学科召回 |

## 3. 候选与判断

候选按同一首批校准标准逐步补齐；独立复核的实际范围见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [New tools for building agents](https://openai.com/index/new-tools-for-building-agents/) | 2025-03-11 | 用 item 化响应、跨工具调用和运行轨迹改写单次模型请求的交付接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 三个平面](../../../../books/part-07-agent/84-agent-platform.md#三个平面)拥有运行、执行与观测的独立责任 |
| [Seesaw](https://arxiv.org/abs/2503.06433v1) | 2025-03-11 | 同一资源池可在阶段边界重分片，代价是权重/KV 迁移及相位切换调度；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch56 已处理分时与布局搬移，CPU 满缓冲和固定两套布局是饱和离线负载的具体策略 |
| [Agent models](https://arxiv.org/abs/2503.06580v1) | 2025-03-11 | 训练动作触发及轨迹策略，而非只在外部 prompt 中规定所有调用步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79 的模拟及真实反馈分责不变，保同任务的局部训练取舍 |
| [eMoE](https://arxiv.org/abs/2503.06823v1) | 2025-03-11 | 专家工作集由提示/任务预测并被多个请求复用，改变活跃专家能否驻留的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch54 有损驻留对照，不给原 router 执行或生产延迟保证 |
| [ResMoE](https://arxiv.org/abs/2503.06881v1) | 2025-03-11 | 用共同专家和私有残差近似现成 MoE，按选中的专家恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21 权重残差是一种近似，未在同一设定验证稀疏驻留与服务收益 |
| [Temporal Triplane Transformers as Occupancy World Models](https://arxiv.org/abs/2503.07338v1) | 2025-03-11 | 将语义占据压成三平面，以时间差量作自回归状态，再解码未来占据和自车轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 保留受控开环状态和规划读出，不新增闭环控制主张 |
| [Seedream 2.0 项目技术页](https://seed.bytedance.com/en/seedream2_0) | 2025-03-11 | 项目页相对 03-10 目录摘要具体披露双语与字符字形条件拼接进 DiT、文本位置与图像侧二维位置缩放分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已区分语义与待绘字符；项目展示不足以隔离双编码、位置尺度或训练数据的收益 |
| [QwQ-32B tokenizer 修订](https://huggingface.co/Qwen/QwQ-32B/commit/976055f8c83f394f35dbd3ab09a285a984907bd0) | 2025-03-11 | 重要修订：对齐独立 tokenizer 的附加标记，修复历史回答移除思维段后误删缩进；相对 [03-06 原发布](https://qwenlm.github.io/blog/qwq-32b/)不重复评分 | 深入完成 | 仅报告：Ch11/29 的版本化输入协议与回归要求不变，不外推到全部加载器 |
| [Object-Centric World Model](https://arxiv.org/abs/2503.06170v1) | 2025-03-11 | 以按指令预测的对象 slot 作为行为克隆动作头的条件，不必先生成视频或提供目标图；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation) 已区分可推进状态与下游读出 |
| [MoFE](https://arxiv.org/abs/2503.06491v1) | 2025-03-11 | 合并预训练 FFN 后冻结专家，仍训练 router 和共享主干，改变更新预算而不删除专家函数；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch21/30 的驻留与更新状态分责不变，未验在线扩展 |
| [Beyond Black-Box Benchmarking](https://arxiv.org/abs/2503.06745v1) | 2025-03-11 | 用运行 trace 和人工标注的流程与故障评价诊断器，不用终答正确率评价观察器；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#三个平面) 区分执行与取证；不引入局部诊断器 |
| [Every FLOP Counts / LING v2](https://arxiv.org/abs/2503.05139v2) | 2025-03-11 | 重要修订：64K needle 证据移出预训练小节，改归后训练长上下文讨论；[原稿](https://arxiv.org/abs/2503.05139v1)家族不重复评分 | 深入完成 | 仅报告：Ch28/22 已要求分开训练阶段与真实任务，不能由移位认定后训练使能力提升 |
| [Slice-Level Scheduling v2](https://arxiv.org/abs/2406.13511v2) | 2025-03-11 | 重要修订：补长输出负载对照，将连续批处理的接入边界写开；不重复评分 | 深入完成 | 仅报告：Ch56 需绑定调度、重算与负载，本版本没有连续批处理集成证据 |
| [Mini-batch Coresets v3](https://arxiv.org/abs/2407.19580v3) | 2025-03-11 | 重要修订：添加低秩 MeZO 反侧和总显存随 batch 变化的实测，从更新前筛样的收益中分出选取成本；不重复评分 | 深入完成 | 仅报告：Ch27/29 保留数据选择和实际更新的分责，梯度近似只支持所测适配条件 |
| [A Causal World Model Underlying Next Token Prediction v2](https://arxiv.org/abs/2412.07446v2) | 2025-03-11 | 重要修订：对注意力结构信心做高低相反的 head 剪除，增加对相关性的干预反侧；不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 现有可读出与受控干预原则](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，不移植为通用因果验收 |
| [DistiLLM-2](https://arxiv.org/abs/2503.07067v1) | 2025-03-11 | 用 teacher/student 两种轨迹分别匹配 skew KL 与 skew reverse KL，而非把两种前缀交给同一损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29/28 已区分轨迹 owner、分布匹配方向和取样成本，不采用此特定混合目标为默认 |
| [EasyControl](https://arxiv.org/abs/2503.07027v1) | 2025-03-11 | 从 DiT 去噪分支切出独立条件支路，按条件缓存跨去噪步不变的 K/V；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness) 已区分静态条件与动态分支的读写依赖 |
| [SEAP](https://arxiv.org/abs/2503.07605v1) | 2025-03-11 | 用任务校准样本的激活统计决定 dense 模型可移除的通道或 head，而不是用每 token 的 MoE router 选专家；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch21/54 的专家路由和常驻状态不是此裁剪对象；受限任务标签与离线裁剪代价未支持通用 Serving 选择 |
| [EB-Cache](https://arxiv.org/abs/2503.07120v1) | 2025-03-11 | 用缩放去噪预测与近似缓存共同设计轨迹，并按步选择重用 attention、attention 加 MLP 或重新计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已按轨迹评价 cache 误差，范数筛选和联合调参不够支持更通用的采用规则 |
| [RePO](https://arxiv.org/abs/2503.07426v1) | 2025-03-11 | 对 reference-free、按长度归一的 pair margin 使用 hinge，超过阈值的 pair 不再提供损失梯度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留数据过滤和有限对照；不采未归一梯度极限或训练参数全局最优 |
| [QuantCache](https://arxiv.org/html/2503.06545v1) | 2025-03-11 | 将跨步特征复用、步/层混合精度和步内层跳过接到同一生成运行图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已处理复用/近似叠加；本文阈值印式及组合消融不足以移作通用策略 |
| [Hierarchical Timestep Grouping](https://arxiv.org/html/2503.06930v1) | 2025-03-11 | 相邻去噪步共享 shift、全程共一份缩放后的权重，在组边界切换 bias；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分跨步校准、权重共用和真实低位执行；具体 AdaLN 折叠限所测图与偏置契约 |
| [X2I](https://arxiv.org/html/2503.06134v1) | 2025-03-11 | 把多层理解特征映射到生成条件，并在 DiT 的 attention 输出而非末端输出来传习条件行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分理解 feature 入口和生成读出，保具体实验及失配，不另立通用对齐目标 |
| [V2Flow](https://arxiv.org/html/2503.07493v1) | 2025-03-11 | 先在冻结文本词表向量空间取软组合，再从独立视觉码本离散化，生成模型用新增 ID 输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分连续几何、离散索引和私有像素解码；未隔离软对齐的长期收益 |
| [AR-Diffusion](https://arxiv.org/html/2503.07418v1) | 2025-03-11 | 用单调帧噪声轨迹限制合法组合，分别处理训练采样偏置与推理帧差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已区分训练状态支持和线上更新时序，本文不提供通用步差规则 |
| [PointVLA](https://arxiv.org/html/2503.07511v1) | 2025-03-11 | 根据跳块敏感性在少数动作块注入点云，保大部分既有 action expert 参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已分几何观测、可训练接口和独立执行验收，单场景反例不替安全验证 |
| [CaReVL](https://arxiv.org/pdf/2503.06260v1) | 2025-03-11 | 先将仅看 caption 的弱证据用于筛选，再对未准入 SFT 的样本生成候选并构造 DPO 对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch32/34 已区分代理偏好、训练标签和响应效果，未支持改写真实偏好来源 |
| [ProjectEval](https://arxiv.org/html/2503.07010v1) | 2025-03-11 | 在同项目同时测结构相似度与模拟用户执行，观察两者可对生成流程给出相反排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 从答案评分到可执行证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据) 已要求独立真实执行及限制模型参与验收的权力 |
| [HuixiangDou2](https://arxiv.org/html/2503.06474v1) | 2025-03-11 | 用同域消融分别比较取证形式和验证位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 区分检索充分与答案正确，不由局部 pre-check 对照取消生成后验收 |
| [Eva](https://arxiv.org/html/2503.07437v1) | 2025-03-11 | 每轮比较全局重排与就地局部修补，用预计收益持续时间为迁移定价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch63 已要求将剩余寿命、迁移和资源成本合算，不照搬特定批处理估计器 |
| [UniRAG v3](https://arxiv.org/html/2405.10311v3) | 2025-03-11 | 重要修订：新增两个不同参照的 FID 作为生成依赖诊断，表格限制不复制主张；不重复评分 | 深入完成 | 仅报告：Ch24 的总体质量不证明逐样本未复制，新增距离表无可靠同例核验 |
| [SmartRAG v2](https://arxiv.org/html/2410.18141v2) | 2025-03-11 | 重要修订：扩至两组多跳迁移集，增加既有三类可回答性分析的实测检索比例；不重复评分 | 深入完成 | 仅报告：Ch76 的路由收益需要目的数据与真实检索费用，不让比例替代资格或校准 |
| [What Are They Filtering Out?](https://arxiv.org/html/2503.05721v1) | 2025-03-11 | 同一英语网页样本上分组比较实体提及被移除的比例，揭示总保留率掩盖的偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27 已要求验收删前/删后支持；此对照只量具名实体代理，不替代人群或训练后行为评估 |
| [IDEA Prune](https://arxiv.org/html/2503.05920v1) | 2025-03-11 | 预训练、逐步裁剪与恢复使用同一学习率时钟，检查点较强也不保证获得更好的剪后模型；2 + 3 + 2 = 7 | 深入完成 | 仅报告：`TRAIN-PRETRAINING` Ch28 的 warmstart 已要求联合点位、optimizer 与旧预算，有限结果不设通用剪枝日程 |
| [Localization Heads](https://arxiv.org/html/2503.06287v1) | 2025-03-11 | 在冻结 LVLM 外按频率选择少数固定 head 的 attention 图，做专用视觉定位读出；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 层与 head 读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#层与-head-选择改变的是读出而非原证据)，Ch5 不用可读出证明因果控制 |
| [Alignment for Efficient Tool Calling](https://arxiv.org/html/2503.06708v1) | 2025-03-11 | 把调用偏好训练进动作，或训练可在推理调阈值的显式分数，两者将换场景费用放到不同阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-TOOL-CALLING` Ch78 已在成本和风险下独立判必要性，单工具数据不支持固定触发阈值 |
| [CogGRAG](https://arxiv.org/html/2503.06567v1) | 2025-03-11 | 用跨子问题关系所形成的查询子图扩充相关性过滤的线索，区别于每个问题独立处理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-RAG` Ch76 已区分关系导航、实际证据和答案验收，不用局部图消融证明等预算或可靠拒答 |
| [DynMoE v4](https://arxiv.org/html/2405.14297v4) | 2025-03-11 | 重要修订：同模型组的 DeepSpeed top-2 对照补首 token 与 router/gate/expert 细分费用；不重复评分 | 深入完成 | 仅报告：现有 Ch21 已分激活、实际执行和常驻，不把这条单卡历史对照上升为框架选择 |
| [Perplexity Correlations v2](https://arxiv.org/html/2409.05816v2) | 2025-03-11 | 重要修订：兑现预注册的原始池、重度预筛池的分层边际对照；不重复评分 | 深入完成 | 仅报告：Ch27 的筛选配方已要求同池与真实下游验证；只存 raw/pre-filtered 的历史反侧 |
| [IBQ v2](https://arxiv.org/html/2412.02692v2) | 2025-03-11 | 重要修订：新增不同码本尺度对应的训练费用与零样本重建；不重复评分 | 深入完成 | 仅报告：Ch23 已分别验收利用率、重建和下游费用，未证明需要替换已有量化原则 |
| [AsymRnR v2](https://arxiv.org/html/2412.11706v2) | 2025-03-11 | 重要修订：增加 kNN-KL 解释和多底座视频指标／时延对照；不重复评分 | 深入完成 | 仅报告：Ch24 已分一次求值的压缩与全轨迹质量；本表不能批准无损跳算 |
| [Visual BPE v3](https://arxiv.org/html/2410.02155v3) | 2025-03-11 | 重要修订：同 PT 条件对照冻结视觉嵌入的 SFT，并补 OCR 等分项反侧；不重复评分 | 深入完成 | 仅报告：Ch23 已区分冻结参数、读取和后续消费者验收，保数值边界不改默认适配路线 |
| [Execution Tuning](https://arxiv.org/html/2503.05703v1) | 2025-03-11 | 分对话式历史累积与覆写自足执行状态，验证短长执行的不同质量反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29 已区分监督中的数据生成、实际使用的上下文与执行验收，不能从预测状态推出运行审计可丢 |
| [Refined Policy Distillation](https://arxiv.org/html/2503.05833v1) | 2025-03-11 | 学生采样环境动作，教师在已到访状态提供附加监督，独立保环境奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26；仿真中稀疏奖励可获益，但失败的教师、作用域和在线费用不支持普适动作迁移 |
| [ARMOR v0.1](https://arxiv.org/html/2503.06542v1) | 2025-03-11 | 预测模式 token 切换互斥的文本或视觉输出空间，而不是一律在合并词表分类；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分符号身份和具体消费者；单受测模型的互斥头与原能力反退留报告 |
| [Towards Safe Robot Foundation Models](https://arxiv.org/html/2503.07404v1) | 2025-03-11 | 在已微调的策略与执行之间加独立约束层，同类检查点分测任务成功和越界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 有状态安全提交](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从动作建议到有状态的安全提交)，实机例仅作受控反证 |
| [Denoising Score Distillation](https://arxiv.org/html/2503.07578v1) | 2025-03-11 | 受扰数据上的教师可蒸出单步学生，区分受控模型下的子空间去噪与校准/真实生成；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch24 已分噪声分布、蒸馏和实际质量，低秩 Gaussian 特例不改一般生成机制 |
| [TR-DQ](https://arxiv.org/html/2503.06564v1) | 2025-03-11 | 让扩散不同步段选择成对旋转/置换基，再量化，区分与跨时共享 scale 的做法；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 的量化验收已分表示保持与算子成本；本版结果未使多组权重物化成为默认 |
| [LoRA Learning Dynamics](https://arxiv.org/pdf/2503.06982v1) | 2025-03-11 | 指出矩阵分解中小随机起点的误差与对齐时钟，并给能取得目标谱方向时的特例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch30 已分初始化、优化条件与最终行为，连续理论不审批真实 LLM 配方 |
| [TimeStep Master](https://arxiv.org/html/2503.07416v1) | 2025-03-11 | 改成细时段主适配器与时间／latent 共同选择的粗时段上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 保时钟和条件，Ch30 区分 adapter 身份与执行成本；有限任务不能固定全局组合 |
| [Layer-sensitive Quantization](https://arxiv.org/html/2503.06518v1) | 2025-03-11 | 以误差或峰度优先放额外位，加入选择非敏感层的对照而非只和更少位比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch49 已分层预算、代理和实际 artifact 验收，不由 PPL 宣称较高净吞吐 |
| [FIGLUT](https://arxiv.org/html/2503.06862v1) | 2025-03-11 | 每批浮点 activation 先建共享 LUT，权重码索引，半表和额外解码作可度量取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分压缩布局与实际执行成本，综合对照不改 GPU kernel 选择 |
| [Bit-weight Tensor Processing Engine](https://arxiv.org/html/2503.06342v1) | 2025-03-11 | 把部分积的位权调度放进阵列设计，收益受编码密度和归约形状约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch49 已有位权到真实执行成本；28 nm RTL 和有限层形状不改默认 |
| [MoMug](https://arxiv.org/html/2503.06119v1) | 2025-03-11 | 在共享主干上分出干净动作输入的描述支路与连续动作全段去噪支路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已分预测参数化与采样；人体动作语料的训练配比和尺度反例留报告 |
| [Dr Genré](https://arxiv.org/html/2503.06781v1) | 2025-03-11 | 按任务静态配权，在同一 PPO 路径比较共享目标与条件化目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch31 多目标聚合接口不变；需要保留 factuality 与对话切片不同方向 |
| [Temporal Feature Matters v3](https://arxiv.org/html/2407.19547v3) | 2025-03-11 | 重要修订：时间特征物化的 LDM 显存反例、OpenSora 等新受限对照；不重复评分 | 深入完成 | 仅报告：Ch49 已分去噪时钟、静态校准与执行费用，新增反例不足以许可通用部署策略 |

## 4. 证据与知识整合

### [New tools for building agents](https://openai.com/index/new-tools-for-building-agents/)

首发说明把模型输出、内置工具交互和流式事件纳入 item 化的 Responses API；托管 web/file/computer-use 的产品入口与应用自己定义和执行的函数不是同一权限边界。Agents SDK 相比前一年的实验 Swarm 提供明确 handoff、输入/输出校验和 trace，并非发明 handoff 或证明业务执行已完成。发布时 Chat Completions 继续支持，Assistants 尚未实现功能对齐；computer use 仅研究预览且有开发者使用条件。以当时说明为准，不用现行 API 的行为回填。

把工具调度或结果关联交由一个接口可降低接线成本，仍需要结算模型轮次、工具费用、应用端拒绝/重试、状态保留及审计。首发页面的服务端存储能力不是持久运行保证；权限、原始工具回执和用户目标验收仍不由 trace、自然语言回复或配置的 guardrails 代签。不采用网页任务的跨系统榜单数字来证生产可靠性。Ch84 [三个平面](../../../../books/part-07-agent/84-agent-platform.md#三个平面)和 Ch78 的工具执行准入已区分这些职责；保历史发布，不追加产品手册。

### [Seesaw](https://arxiv.org/abs/2503.06433v1)

[v1 §§3–5](https://arxiv.org/html/2503.06433v1#S4)区分两种成本：固定 TP 的 Prefill activation collective，固定 PP 的 Decode microbatch 反复读取权重。将相同设备分时用作两阶段，切换时从 host 重新加载所需权重 shard，并经共享 CPU 内存换 KV 布局；不改 DP degree。较固定的权重加载费可用一批任务摊销，KV 换入/出更随批内有效历史和 token 数变动。作者让 CPU KV 缓冲满后成组转 Decode，配异步搬运与计算重叠；不是页面缓存零复制，也不是两套设备同时跑。

[§6.1–6.5](https://arxiv.org/html/2503.06433v1#S6)比较 FP16 的 15B/34B/70B GQA、A10/L4/A100 条件与 vLLM 0.5.4 调过 chunk 的离线负载；ShareGPT 2,000 请求和论文摘要 500 请求按吞吐，不给交互队列 p99。Fig. 13 用 70B／八张 A10／输入 3,000 token，输出仅一 token 时固定 PP8 已接近该法，输出拉长后最佳固定布局变化；Fig. 14 更换互联速率是 trace 上修改 AllReduce 耗时的投影，不是实机测试变更互联。不能外推为 TP 永远不利于 Prefill 或交互净提速。成本包括两套 layout 描述、host RAM、搬运、排空和等待。Ch56 [Exclusive Batching](../../../../books/part-05-inference-system/56-inference-scheduling.md#exclusive-batching-的-phase-switch-是-workload-dependent-state)已有同池分时、切换气泡和真实 live layout/KV handoff；CPU 缓冲满才切换留作离线历史对照，不写成普遍阈值。

### [Agent models](https://arxiv.org/abs/2503.06580v1)

[v1 §§3.1–3.3、4.1–4.3 Table 1](https://arxiv.org/html/2503.06580v1#S3)先通过有行动与无行动的配对信号学何时调用；轨迹 SFT 可遮住环境结果，以训练动作及参数，解除遮挡的阶段才学习预测 observation。RL 可先自生成这些观察，再在实验所用的真实检索工具中继续训练。Qwen-7B 与 R1-Distill-Qwen-7B 的 ReAct 是同族 prompt baseline，不是匹配训练预算的反事实；只用后段真实检索的分支比从头就用真实环境的分支少花外部查询，但报告承认会牺牲部分结果，且两个分支的初始 SFT 不完全一样。保 SFT 数据、模拟 rollouts、工具费用、终答评价四笔成本；本地 wiki 搜索的效果不等真实环境下的知识、权限或任务完成。现有 Ch79 已将模拟候选和权威回执分开，留训练时取舍，不设默认切换比例。

### [eMoE](https://arxiv.org/abs/2503.06823v1)

[v1 §§3.2–3.5、5.3–5.7](https://arxiv.org/html/2503.06823v1#S3)按任务类型和近期 prompt 的访问重复性选驻留专家集合；在下一次预测以前用已装入子集服务，敏感层／任务的专家预测优先参与装载。没有「预测错便按原路由无条件加载漏掉的 expert」保证，因此它属于会改变实际可计算专家集合的近似，不是透明 prefetch。对照有全专家驻留、随机、Pre-Gated MoE、MoEInfinity；图中相似性指标是相对完整模型输出，不等所有任务的 ground-truth 正确率。较常调用 predictor 的配置略提高该相似度，也抬高预测费用；推断训练/测试人口在 §5.3 各给 80%/30% 未闭，不能照此确认独立 holdout。保画像、权重搬运、显存及当前请求受干扰费用；Ch54 的工作集放置与真实计算分责不变。

### [ResMoE](https://arxiv.org/abs/2503.06881v1)

[v1 §§4.2–4.3、§5 Tables 3–4](https://arxiv.org/html/2503.06881v1#S4)离线对齐专家的隐藏单元，求共同专家，再分别压缩残差。[Appendix A.9 Algorithm 2](https://arxiv.org/html/2503.06881v1#A1.SS9)以选中的专家集合为输入，不要求每 token 都单独物化恢复权重，也没有按任务临时训练 adapter。等大小、等权重支撑下运输对应置换；近似残差并不因此无损。Mixtral 的 WikiText PPL：原模型 3.87，非结构剪枝残差 5.38，SVD 残差 7.26。Appendix A.7–8 区分稀疏存储和计算：COO 索引可使单 MLP 剪枝后反占更大空间；Table 11 的 WinoGrande、batch 64、两张 A100 实验按普通矩阵存储剪枝残差，不能把该计时和稀疏容量估算拼成同设定收益。Ch21 已区分共享与私有权重，本窗不把事后残差近似等同于训练期的共享专家结构。

### [Temporal Triplane Transformers as Occupancy World Models](https://arxiv.org/abs/2503.07338v1)

[v1 §§3.2–3.3、§4](https://arxiv.org/html/2503.07338v1#S3.SS2)以三平面压缩历史的语义占据；每平面在不同空间尺度读取过去，预测差量后与前一 latent 合并，三平面再共同解码。运动分支读取预测相邻状态/差量与历史运动，作自车轨迹提案；占据预测不是由控制模块执行后读取真实反馈。Table 2 的规划位置误差／碰撞代理与 Table 1 的占据 mIoU 是不同端点，也有相机、LiDAR、3D 占据等输入条件变化，不能横跨口径合成一个精度或安全率。压缩、连续回写、跨平面解码及规划分支的费用都在。Ch25 已区分潜状态、rollout 验收和后置行动消费者；保开环示例，不论证实车控制、安全率或实时能力。

### [Seedream 2.0 项目技术页](https://seed.bytedance.com/en/seedream2_0)

当窗项目页的 Pre-Training 说明把图文数据适配过的双语 encoder、ByT5 字符字形特征组合交给 DiT；文本 token 用 learned position，图像 token 则用二维 Scaling RoPE。区别在条件接口，不是仅换 tokenizer，也不是字符特征已经等于最终像素正确。展示和 Fig. 3 描述系统组合；不同尺寸/中英样例是有限展示，不能由此把各自影响和偏好训练收益单独归因，项目页未给同预算去掉一项的通用对照。要另外运行语义编码、字形编码及尺度变化下的生成/文字核验，不用结果图代替成本。Ch24 [不同条件读口](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)已经明确语义与待绘字符的合同；不拿次日正式报告或当前链接回填本窗，保历史项目对照。

### [QwQ-32B tokenizer 修订](https://huggingface.co/Qwen/QwQ-32B/commit/976055f8c83f394f35dbd3ab09a285a984907bd0)

用 [03-10 基准目录](https://huggingface.co/Qwen/QwQ-32B/tree/2d67d9d78582e8fa1259e5e6f13e44a0dea1aa35)逐键比较当窗两份实际文件。[11e5ea0](https://huggingface.co/Qwen/QwQ-32B/commit/11e5ea096f1ddfdeda760a858bb5a40fab2ead09)在 `tokenizer.json` 的 `added_tokens` 补 151665–151668 的成对 tool response 与 think 标记；相同 ID 和属性此前已在 `tokenizer_config.json` 的 decoder map 里，独立 tokenizer 的 BPE 模型未变。四个条目的 `special` 都为 false，因此不是新加四个 special tokens、扩 embedding 或训练新权重。

另一笔修订只在有条件的历史 assistant 分支（非最后一条且没有工具调用）改序列化：保留最后一个结束思维标记之后的正文，同时把左端裁剪从换行与空格缩到仅换行。因而遇到换行后的代码缩进时，旧模板会去掉空格，新模板可保留；这是模板字符串的可判定差异，未在运行时做全任务复现，不声称所有框架都曾丢标记或该改动使答案更正确。部署仍要绑 tokenizer 两份文件和 template，验历史代码/工具回执所走的路径，并按需重新构建不再相同的输入和缓存。Ch11 的输入协议及 Ch29 的对话序列合同已承载这些规则，仅留这个版本对照。

### [Object-Centric World Model](https://arxiv.org/abs/2503.06170v1)

原榜 New #291。[v1 §§3.1–3.2、4.1–4.6](https://arxiv.org/html/2503.06170v1#S3)先用目标域预训练的 SAVi 把相机历史映射成 (T) 帧、固定 (K) 个 slot 及每 slot (D) 维；语言条件预测后续 slot，行为克隆头用当前与未来 slot 读出动作。预测不是在候选动作干预下估计转移，slot 也不等于经校验的持久实体 ID。Table 1 用 Language-Table 的四积木仿真，同为 0.05 终点距离阈值，见过的任务/积木为 50.0%，三类未见任务为 24.5%、16.0%、26.5%。Table 4 的 10 到 20 个未来步不再提升；0 步和未来步还改变了动作头直接获得的语言输入，不可用差值证明每个控制任务都必须用世界模型。须计 slot 提取、未来预测、读出及动作验证；视频采样基线的数据与读出并非全部相同，本窗不采用泛化速度或实机安全结论。

### [MoFE](https://arxiv.org/abs/2503.06491v1)

原榜 New #463。[v1 §§3.1–3.2、4.1–4.3、Tables 1–2](https://arxiv.org/html/2503.06491v1#S4)借 TinyLlama 组装 Mixtral 式结构，top-2 仍运行专家，冻结的是被移入的 FFN 权重，embedding、Attention 等共享主干及路由仍参与更新。三张 A100 80 GB、MMLU 与 MedMCQA、2/4/8 专家组成下，四专家的可训练参数从全更新 3.38B 到冻结分支约 0.34B，记录时间 19h 到 6h；MedMCQA 0.3648 到 0.3297，而同表 MMLU 方向相反。Table 2 的 LoRA 可训练参数仅 2.3M，却有不同训练时间，故不能用可训练参数数目代替实际预算或任务质量。仍需专家制备、完整权重驻留、路由与上线成本；未做同 SLO 的推理对照，不证明专家越多越有效。

### [Beyond Black-Box Benchmarking](https://arxiv.org/abs/2503.06745v1)

原榜 New #598。[v1 §§4.1–4.4、5 Table 2](https://arxiv.org/html/2503.06745v1#S5)的输入单位是一次 Agent 运行的 trace，人工真值另标流程、失败与故障类型。30 条分解式计算器任务中，21 条终答正确，只有 7 条轨迹无已标问题；这是对照同一次运行的两种评价，不是两个模型的胜率。TAMAS 有未识别的 validator 误拒和初始语法错误，对人工诊断汇总匹配约 60%；有 trace 不等已正确归因，也不证明完整性。需要插桩、保留可关联事件、标注和诊断成本；未给长程、多系统或同服务预算的生产对照。只保留可复核的例子，不提升为通用诊断性能。

### [Every FLOP Counts / LING v2](https://arxiv.org/abs/2503.05139v2)

Replacement #1803。[v1 §3.4.2](https://arxiv.org/html/2503.05139v1#S3.SS4.SSS2)把 Ling-Plus 的 64K needle 图放在 16K/150B-token 的长上下文预训练叙述后，且文字直接连到这一阶段；[v2 同节](https://arxiv.org/html/2503.05139v2#S3.SS4.SSS2)取消这层关联，保留 16K 训练配置，把 64K 描述和图移到[后训练 §4.3.1](https://arxiv.org/html/2503.05139v2#S4.SS3.SSS1)。这改变引用该图支持的训练阶段，不宣称新增实验或证明某个训练阶段单独导致能力跃升；needle 也不是普遍的多文档推理指标。另看 §3.4.4 与 §6.1：新版说受影响数据随机重注入后续批次，§6.1 仍说保存后重试训练步。未获历史实现，不把两种时序当成已经核实的相同细节。相关账分多阶段训练和任务实证；Ch28/22 的适用边界不改，[03-10 归属的原始论文论证](../../03/11/README.md#every-flop-counts--ling)不移动。

### [Slice-Level Scheduling v2](https://arxiv.org/abs/2406.13511v2)

Replacement #1306。[v1 §5.5、§7](https://arxiv.org/html/2406.13511v1#S5)已有固定生成切片的增量重调度、过细会重做 Prefill，以及继续集成连续批的设想。[v2 §V-G](https://arxiv.org/html/2406.13511v2#S5.SS7)新增将长于 512 输出 token 的请求比例提高到 60%、到达率设为 8 的 DeepSpeed-Inference 对照，相比 ILS 报吞吐提升 117%；该情形把 slice 128 调到 256，平均响应时长降低 15.7%。测的是特定原型、负载、两个 slice 点，非任意 SLO、输出分布或 slice 值。在 v2 §VII，留同实例时提议 prefix reuse 或 CPU/GPU KV swap，换实例时提议以 chunked prefill 摊薄重算；没有实现验收这些提案，更不是同一份 KV 随切片免费迁移。本窗只记长输出对照与条件，不重新采用原算法。

### [Mini-batch Coresets v3](https://arxiv.org/abs/2407.19580v3)

Replacement #1332。[v2 §5](https://arxiv.org/html/2407.19580v2#S5)已有 Phi-2/LoRA、每步从 larger batch 选小子集的墙时比较，不能把所有节省写成 v3 发明。[v3 Figs. 2(c)、3(a)／Table 5](https://arxiv.org/html/2407.19580v3#S5)新增显存随 batch 变化的对照及低秩 MeZO 梯度近似：按该表的任务均分，SVD rank 8 的低秩分支 54.6、稀疏 MeZO 56.6。时间包括子集选择；固定 iterations 不等固定已反传样本数或 token，显存也同时受 activation、梯度累积、模型和 optimizer 影响。Fig. 3(a) 图注和相邻正文的比较 iteration 对齐不完全，保实测条件与相对结论，不带孤立倍率。另付梯度近似、聚类、选择和筛样偏差回归；不是全参训练或其他任务的普遍保证。

### [A Causal World Model Underlying Next Token Prediction v2](https://arxiv.org/abs/2412.07446v2)

Replacement #1576。[v1 §4](https://arxiv.org/html/2412.07446v1#S4)已有用 attention 推断结构置信分及合法走棋对照；[v2 §4 Fig. 5](https://arxiv.org/html/2412.07446v2#S4.SSx4)新增黑白棋模型末层 8 个 head、1,000 条合法随机对局前缀的干预，每条前缀按全体 head/序列分数的分位阈值剪除。与反向剪掉高分 head 相比，先移除低分 head 的合法着法准确率曲线总体较高；每条序列实际移除数可变，不能换成同数的已验证随机剪枝。它支持在该模型、规则和任务上的分数诊断，而不是从 causal mask 或 attention map 识别了真实世界因果；仅 10 步的对局前缀中，置信度与合法率的相关趋势也不明显。结构推断、条件独立检验、打分和重跑剪枝都计费，不用该探针批准通用裁剪或解释所有推理。

### [DistiLLM-2](https://arxiv.org/abs/2503.07067v1)

New #782。[v1 §§3.1–3.3，Eq. 2、§5、Appendix D.1](https://arxiv.org/html/2503.07067v1#S3)给 teacher trajectory 用 skew forward KL、student trajectory 用 skew reverse KL，两项各在相应轨迹的 token 条件分布计算；调度两项权重与 skew 参数，不能把学生的整条生成视为固定负例，也不同于用相对 reference 的 DPO 序列偏好。§3.2 的混合生成实验中，用 student token 替代部分纯 teacher 样本不必然改进 forward 支路；D.1 的 GPT-2/Dolly ROUGE-L 在逐更新采样、每 epoch 开始前用此前 student checkpoint 批量采样并在本轮复用、离线三者中分别为 26.37、26.20、26.13，不等于计算预算相等或普遍等价。需付 student sampling、teacher 两边打分、重采样和训练；[Ch28 的轨迹与 KL 分责](../../../../books/part-04-training-system/28-pretraining.md#distillation-要分开-prefix-provenance-与-kl-direction)及 [Ch29](../../../../books/part-04-training-system/29-sft.md#teacherstudent-混合-occupancy-是离线与纯-on-policy-之间的分支)已有约束，保留局部 recipe。

### [EasyControl](https://arxiv.org/abs/2503.07027v1)

New #761。[v1 §§3.1–3.4，Appendix D Algorithm 1](https://arxiv.org/html/2503.07027v1#S3)在 FLUX.1 dev 上让条件 LoRA 独立于 noisy image、文本与时间变化；每次运行只在第一步算条件 K/V，当前步的噪声与文本 query 仍读取它们并继续更新 latent。多条件段描述阻止条件组直接互读，但其印出的式 (10) 放行了条件 query 读动态分支，与式 (8) 和 Algorithm 1 的依赖不同，不据此补写可执行掩码。这不是把原双向 attention 无损加 cache，也没有省掉后续去噪或每层读取。Table 1 同表去缓存行与完整行的双条件时长为 29.9s 与 18.3s，但表注和 §4.1 写 25 步，§4.3.2 对同表写单 A100 20 步，不外推计时；Appendix H 的冲突条件会重叠、高分辨率会失去可控性。独立 adapter 训练、跨步 K/V 驻留及质量回归计入成本。Ch24 已有静态条件支路和条件交互丢失的机制边界。

### [SEAP](https://arxiv.org/abs/2503.07605v1)

New #1059。[v1 §§2.2–2.6、§3 Tables 1–3](https://arxiv.org/html/2503.07605v1#S2)以任务校准语料的激活统计和权重范数给 dense 层打分；MLP 裁通道、attention 汇总到 head，而不是改变已有 MoE 权重的 dispatch。Table 1 的 Llama2-7B 在相同 50% 配置下，FLAP 口径的特定任务裁剪均分 55.73、全局版本 54.71、FLAP 46.82；不是相对 dense 的准确率增益，且所用校准按任务划分。Table 2 实测全局版本而不是任务切换，20% 和 50% 都没有超过 FLAP 的速度。需付分类、收集激活、存放或构造结构化变体及裁剪后通用回归；不能由相同稀疏率推出跨任务 SLO，当任务不明要保留较广的模型路径。

### [EB-Cache](https://arxiv.org/abs/2503.07120v1)

New #810。[v1 §§3、4.1–4.2，Algorithm 1／Table 1](https://arxiv.org/html/2503.07120v1#S4.SS1)先把预测噪声乘校准因子，再从 1,000 次预计算为每步选复用 attention、同时复用 attention 和 MLP 或不复用。这里缓存的是前一可用步的模块产物，不是各步精确相同的条件 K/V；选择比较预测输出范数之差，等范数不等向量误差小。DiT-XL/2、ImageNet 256²、DDPM、CFG 1.5、50 NFE 同组 FID 3.69→3.06，但 IS 从 220.05 到 216.89；250 NFE 同组 FID 同为 2.27 而 sFID 4.62→4.91。不把 FID 单点或校准表摊销外推到其他模型、采样器或部署预算，也不能分离其中噪声缩放和复用两项的因果贡献。[Ch24 的缓存误差与轨迹约束](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)继续判断何时回到全重算。

### [RePO](https://arxiv.org/abs/2503.07426v1)

New #961。[v1 §§3.1–3.4，Eq. (12)、Fig. 4、Table 1 与 App. B](https://arxiv.org/html/2503.07426v1#S3)按各自响应长度取平均 log-prob，以 chosen 减 rejected 得到 margin `M`，最小化 `max(0, gamma - M)`；`gamma` 为目标间隔，`M > gamma` 的该 pair 不再提供梯度，仍需 forward 确定它走哪条分支。SimPO 的 sigmoid **权重**在远离阈值时趋于硬开关；未归一梯度还有外乘 `beta`，`M < gamma` 时它不收敛到有限 RePO 梯度，边界也不是直接等于严格 indicator。单标量有界区间上的 convex envelope 不认证神经网络全局最优。Table 1 的 Mistral-7B AlpacaEval2 长度控制胜率 30.2→30.4，而 Gemma2-9B raw 胜率低于同表 DPO（66.6 对 66.9）；Fig. 4 也随 `gamma` 换优。Ch34 已区分 margin、梯度系数和结果评估，本窗仅保离线候选目标与调参边界，不写默认算法或训练收敛承诺。

### [QuantCache](https://arxiv.org/html/2503.06545v1)

New #496。[§3.2–3.3](https://arxiv.org/html/2503.06545v1#S3.SS2)把跨步特征刷新、权重/激活位宽和同一步的层绕过分开；不是把 KV 或完整 denoising state 当成单一复用对象。式 (5) 用差量和运动变化，式 (6) 指差量越大越频繁刷新；位宽式 (8) 又把大值称高冗余，相邻文字对步距两侧都称用更低位宽。本窗仅采不同旋钮的共同执行，不从这版印式实现方向或推断对当前层全算开销已消失。[§4.1/4.3、Table 3](https://arxiv.org/html/2503.06545v1#S4)为 Open-Sora 1.2、100 步、单 A800-80GB/CUDA 12.1：HLC 4.12×，加 AIGQ 6.33×，再加 SRAP 6.72×；成像评分 59.37 降为 55.64，背景一致性 98.10 降为 96.19。这是累加消融，不是三项独立倍率；校准、驻留、完整刷新与质量回归另计，不支持服务 p95。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)已有复用与其他近似共同传播的取舍，留报告。

### [Hierarchical Timestep Grouping](https://arxiv.org/html/2503.06930v1)

New #700。[§§4.1–4.3/Eq. 5、7–11](https://arxiv.org/html/2503.06930v1#S4)按校准激活把相邻时步分组，每组一个 per-channel shift；聚合全时段尺度后仍只放单份量化权重。保持浮点线性映射时 shift 要在 bias 补回；可在 AdaLN、随后 linear bias 或上一反量化位置折叠，运行到组界仍换一份 bias，不等更新或搬运全部权重。Eq. (7) 的逐步统计为准备阶段用于估计固定值（§4.3/Alg. 2 写明离线计算），不照 §4.2 的 “during inference” 推每个线上样本都重定标。DiT-XL/2、W4A8、100 步 DDPM、256² 的 Table 5 FID 为朴素量化 29.65、仅 shifting 18.90、仅 scaling 7.52、联合 6.73，FP 对照仍为 5.02；偏置切换不等无内核开销。校准人口、固定时网格和可折叠 consumer 是前提。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)已分轨迹时步属性、静态权重与运行验证；当前证据不选固定组数或真实引擎的默认路径。

### [X2I](https://arxiv.org/html/2503.06134v1)

New #265。[§§3.3–3.5](https://arxiv.org/html/2503.06134v1#S3.SS3)从理解模型提取多层 hidden，AlignNet 混合并映射到 FLUX.1 的条件输入；蒸馏对齐的是 attention **输出特征**，不是权重矩阵，也不是把理解判分直接用于出图。基础对齐主要用文字，LightControl 的额外图像参考支路另计。[§4.1/4.6/Table 3](https://arxiv.org/html/2503.06134v1#S4.SS6)的 Qwen2.5-VL 多语言生成切片：单层 MLP 的 PR 95.40%，全层 CNN 99.11%，同时改抽层和聚合；注意力输出较整 block 对齐有效，但不把 PR 当像素、其它模态或旧理解能力无损。作者基础训练为 8 张 A100、24K 步、global batch 6；训练资产、条件驻留/映射、DiT 去噪与另行任务回归均付费。既有 [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)已区分理解主干与生成读口，限为一份适配位置比较。

### [V2Flow](https://arxiv.org/html/2503.07493v1)

New #995。[§§2.2–2.4](https://arxiv.org/html/2503.07493v1#S2.SS2)先对冻结文本 embedding 表产生软权重，得到加权向量，再以最近邻落到独立训练的视觉 codebook。适配 LLaMA2-7B 时先增加视觉 ID，并以码本向量初始化；推理用已扩词表自回归出码，独立 decoder 再分组重建 patches，组内用 rectified flow。不是直接将图片 token 当词义相同的已有文字 token。[Tables 1/3](https://arxiv.org/html/2503.07493v1#S3)的 ImageNet-1K 重建中，512² 时 V2Flow PSNR 23.28 低于 IBQ 23.33、LPIPS 0.22 对 0.23；256² 时该 decoder 加 CFG 的 PSNR 为 22.37，不加为 21.44。码本、序列长度和 decoder 有变，未单独证明软词表对齐就是保真的原因，重建也不是生成对齐/问答准确率。须支付 codec、视觉扩表适配、AR 出码、flow 重建；[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)已分共享几何与各读出，不以这些有限指标改书。

### [AR-Diffusion](https://arxiv.org/html/2503.07418v1)

New #955。[§§3.2–3.4](https://arxiv.org/html/2503.07418v1#S3.SS2)要求按视频顺序帧噪声时刻非降：早帧可先更干净，不同帧并非都要同一步。训练时 FoPP 随机锚定一个帧及其时刻，再用合法计数补两侧；均匀的是条件于锚点的抽样，不等整个组合或其他帧的边际同时均匀。推理另以 AD 调节邻帧的噪声间隔，极小与极大间隔对应同步与顺序优先两端，不能把 FoPP 训练采样器当成在线调度。原 Alg. 1 补两侧时的索引与正文记号不完全一致，不由其印式补代码。在 [Table 3](https://arxiv.org/html/2503.07418v1#S4.SS4) 的 Sky-Timelapse、8 A800、不含 fine-tuning 设置，去 FoPP 使 FID 12.2 → 11.0、FVD 62.8 → 101.0，图像与时间质量是不同端点。训练采样、多帧 latent、完整生成和感知验证均计费，不由该消融批准跨任务固定步差；保为 Ch24 的局部对照。

### [PointVLA](https://arxiv.org/html/2503.07511v1)

New #1007。[§§3.2–3.3、4.1、4.4](https://arxiv.org/html/2503.07511v1#S3.SS2)对 DexVLA 动作网络先做跳块敏感性试验，再仅在若干位置注入点云特征；实训并非零训练或冻结所有东西：新注入块、输出适配层和语言侧 VLM 均有可训练部分。数据来自实体工作区与深度传感，原文双臂 UR5e 传送带上把一个洗涤剂替换为屏幕图片，RGB 基线仍尝试抓取而该例没有；这是特定物体、视角和动作配置的证据，未隔离所有 3D/位置/训练因素，并不认证未知材质、深度缺失、接触或更换机器人时动作安全。需支付采集、坐标/传感时钟、适配、推理与独立控制核验。[Ch26 感知与本体接口](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者)已定义不同观测的证据和消费者身份，保报告不复制部署配方。

### [CaReVL](https://arxiv.org/pdf/2503.06260v1)

New #337。[v1 §§3.2–3.5](https://arxiv.org/pdf/2503.06260v1#page=3)里，仅看 caption 的辅助 LLM 投票要与强 LVLM 一致才保留其判断与解释作 SFT；低信心案例由 SFT 模型重采样，对高票冲突和低票歧义有不同重标规则，再由另一个模型的多维分数构造 DPO 对。弱标、重采样文本与独立人类偏好仍是不同对象。Qwen2-VL-7B 的 [Table 3](https://arxiv.org/pdf/2503.06260v1#page=7)由完整系统到逐项累加删除为 67.8 → 54.9 → 54.3 → 49.8，不能把最后差额称单独去专家的全配置对照。作者还报告推理类别获益有限、含 tie 的评估有退步。需要 caption、投票、低信样本生成、评分和后训练；不能把一致意见解释为真实视觉证据或训练预算净省。现有 Ch32/34 的代理偏好框架不变。

### [ProjectEval](https://arxiv.org/html/2503.07010v1)

New #752。[§§3.3/4.2/5.2、Tables 4–5](https://arxiv.org/html/2503.07010v1#S3.SS3)把模型生成的工程实际装入测试，再分别算生成结构/代码相似度与执行结果。20 个项目、284 个含启动检查的用例；链式失败可能让后续用例不执行。同一模型还为自己生成的解答填写测试参数，不是第二个独立的用户或 oracle。GPT-4o Level 1 级联的代码相似为 36.37、直接为 35.18，而标为 Pass@5 的执行端点分别为 8.52 和 16.06；只按论文端点，不读成 20 个项目的整体通过率。多步骤生成、环境搭建、参数绑定及实际执行全计费，不由结构分或模型事后解释替代验收。正是 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据)已覆盖的区分；本文不另引入自动执行流程或声称代码已复现。

### [HuixiangDou2](https://arxiv.org/html/2503.06474v1)

New #453。[§§6.2–6.3、7](https://arxiv.org/html/2503.06474v1#S6.SS2)的两条路径分别从实体/关系做双层模糊匹配，或生成逻辑表述后组合查证；后者失败时仍可回退。作者改变的是检查取到的上下文是否足够，还是看上下文和最终答案一起检查。在 Qwen2.5-7B-Instruct 的单域 SeedBench QA-1、同为 Logic Form 路径，Table 7 前置与后置分别为 0.75 和 0.72。两种读入的内容并不相同，没有验证“因果 mask 令正确上下文必然产生正确答案”；完美验证器的 0.77 是反事实界口径，不是已部署路由。索引、查询改写、验证、回退和终局评估都计费。现有 [Ch76](../../../../books/part-07-agent/76-rag.md#evidence-access-rightcost-与-sufficiency-是联合检索状态)按取证权和充分性分流；不由该例免掉针对最终答复的核验。

### [Eva](https://arxiv.org/html/2503.07437v1)

New #966。[§§2.3/4.5/6.1–6.5](https://arxiv.org/html/2503.07437v1#S4.SS5)先为同置吞吐和实例定价，后比较全量规划与只迁新任务/已不合算实例上的任务；预计配置存续期内的新增节省要超过迁移差额。实际存续时间未知，作者用事件到达及触发率的近似，不移植成通用最优规则。Table 10 在 AWS EC2 单区域 21 实例类型范围、120 个合成批任务（10 种负载抽样）上，Eva/No-Packing/Stratus 为 $452.40/$536.07/$533.62，约省 15%，但迁移次数 1.23/0/0.02 每 task，不能借另外的仿真 42% 代替，也不认证实时 Serving 或所有集群。应计估计误差、checkpoint、重启、空闲实例和实际完成时间；高迁移延迟时仅全量规划反增成本。[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)已有 placement 重配置收益要覆盖 checkpoint 和恢复费用，所测试估计器不作为默认。

### [UniRAG v3](https://arxiv.org/html/2405.10311v3)

Replacement #1271，只审新增。[v2](https://arxiv.org/html/2405.10311v2)已有以检索到的图文对作为生成条件和直接返回检索项的基线；[v3 §5.4/Table 8](https://arxiv.org/html/2405.10311v3#S5.SS4)另比较同批生成对 ground-truth 与 retrieved 图像参照的 FID。LaVIT 只取一个检索例时，MSCOCO 的两组 retriever 均在 retrieved 参照下距离较大；Fashion200k 的 CLIP-SF 为 36.80 → 37.13，BLIP-FF 却为 36.68 → 36.34，不能采正文的统一方向或显著性措辞。FID 比较的是总体分布，不给逐样本复制率、许可或隐私结论；应另验同例相似、独立来源和真实 prompt 条件。已有 Ch24 将质量和复制风险分开，v3 的局部诊断不改变书中边界。

### [SmartRAG v2](https://arxiv.org/html/2410.18141v2)

Replacement #1447，只审迁移与分层差额。[v1 附录 B.3](https://arxiv.org/html/2410.18141v1#A2.SS3)已有 TriviaQA 上三类可回答性、方向比较和同一 EM/F1，不能重算一遍新策略。[v2 §4.5/Table 6](https://arxiv.org/html/2410.18141v2#S4.SS5)为 Flan-T5-large 增加迁移 2WikiMultiHopQA、MuSiQue：相对 SFT RAG，EM 分别由 23.08 → 23.55 和 3.27 → 4.84；既有 TriviaQA 的三类在阈值 0.5 报 10.59%、42.59%、29.04% 检索率。组由已有/取证后表现区分，不是线上可直接读取的事实标签，高组率不等 calibrated uncertainty，更非端到端净省。检索服务、权限、发起/失败和回答均须纳入评价；[Ch76 路由](../../../../books/part-07-agent/76-rag.md#retrieval-router-选择的是检索系统而不只是文档)保现有证据与代价约束，不追认新算法或生产阈值。

### [What Are They Filtering Out?](https://arxiv.org/html/2503.05721v1)

New #22。[§§4.1–4.2/Tables 2、4](https://arxiv.org/html/2503.05721v1#S4)在 2024-08 Common Crawl 的五份英文样本内，用 NER 和 Wikidata 等链接人物提及，按四组比较词典、毒性分类器和文档相似度共七种过滤。Table 2 的一个词典在 Western men / Western women 提及上移除 2.3% / 4.2%，而 quality_wiki 行为 15.1% / 12.7%，不能把同一偏差方向概括为所有方案。表 4 的毒性是其他策略打出的标记，不是独立真值；Wikipedia 质量筛的残留比例正文和表格分别为 93.5% 与 90.5%，不采精确读数。人物链接/地理分组及句子与整文档的不同过滤单位限定了统计适用面；未训练模型或测输出公平。核过滤代价、误删、分组支持和独立下游回归，[Ch27](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)已有过滤前后分布与支持约束，保本样本反例，不推广成任一词典优劣或采用人口规则。

### [IDEA Prune](https://arxiv.org/html/2503.05920v1)

New #151。[§§2.2–3.2、Alg. 1](https://arxiv.org/html/2503.05920v1#S3)先训练 FFN 较宽的 decoder-only 模型，再把敏感度的滑动统计在 up/gate/down 投影上汇为通道分数，按逐步增大的裁剪目标更新结构化 mask，并给缩小后的网络恢复时间。三相共用一条余弦学习率时钟，切到裁剪、恢复时不重新 warm-up。中间 mask 与最终导出的 FFN 宽度不是同一计算账；不能由训练中置零推出对应步已用较小 GEMM 执行。

[§4.2 Table 1](https://arxiv.org/html/2503.05920v1#S4.SS2)使用 DCLM、扩宽 2.8B 先读 1T、裁剪加恢复再读 1T，目标是同为 1.3B、共读 2T：IDEA／直接训在 OpenWebText PPL `8.88/8.95`、MMLU `46.4/45.7`，ARC-C 则 `39.0/39.4`。不是相同训练 FLOPs；初段从未部署也付费。[§5.1 Table 2](https://arxiv.org/html/2503.05920v1#S5.SS1)在同一中间起点分别续/重启日程，MMLU `46.4/37.0`；已训练到收敛的另一 1T 起点原始质量更高，续程后却为 `38.2`，不能将差全归单一最终 checkpoint 质量。恢复期、mask 选择、旧训练、再调参和导出后部署回归均计费。按 [Ch28 warmstart](../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap)比较结构映射、优化状态与历史费用；这组局部训练对照不设默认剪枝时钟或普遍总成本收益。

### [Localization Heads](https://arxiv.org/html/2503.06287v1)

New #351。[§§4–5](https://arxiv.org/html/2503.06287v1#S4)对文本到图像 patch 的 attention 先筛图像总权重，再按图中连通块的空间熵排序；从 RefCOCO 训练集抽 1,000 个图文样本累计频率，固定少量 head 汇聚为 mask 或 box。分割评估还用 box 提示 SAM，不是三头单独完成从像素到分割。[Table 5](https://arxiv.org/html/2503.06287v1#S6.SS3)中 LLaVA-1.5-13B 的 RefCOCO val 按双指标固定/逐样本 greedy，REC 为 `87.2/67.4`、RES 为 `76.1/63.8`；Fig. 9 仍有序数指代聚焦到两对象。须计离线选择、完整前向、读图及外部消费者费用；无再训练不等零标定，也不支持剪除其余 heads、按三头算量或认定模型生成因果。此限定与 [Ch23 内部读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#层与-head-选择改变的是读出而非原证据)和 Ch5 的证据梯度一致，不改书。

### [Alignment for Efficient Tool Calling](https://arxiv.org/html/2503.06708v1)

New #583。[§§4.2–4.3、5.2/Table 1](https://arxiv.org/html/2503.06708v1#S4.SS2)用多次生成的一致性或有参考答案的正确频率给训练问题估分；隐式 SFT 用阈值造二元动作标签，改偏好要另训模型；显式训练输出分数，阈值留给推理侧，但多出产生和消费分数的开销。Qwen2.5-7B 的算术＋计算器项，隐式/显式 Absolute 路线准确率 `97.6%/97.3%`、调用率 `37.9%/28.8%`，在惩罚权重 0.2 下效用 `90.1/91.5`；同任务的 Llama-3.1-8B 效用 `87.7/86.5`，排序反向。调用率不是账户支出，A800 聚合计时不是在线尾时延，且正确频率需要参考答案，不能解释为部署置信已校准。记录造数、模型重复训练或运行时生成、工具真实可靠性与受保护权限；Ch78 按 tool necessity 和独立授权分账，不用有限单工具阈值替代运维策略。

### [CogGRAG](https://arxiv.org/html/2503.06567v1)

New #509。[§4.2/Eq. 3、§5.5/Fig. 4](https://arxiv.org/html/2503.06567v1#S4.SS2)从子问题提取本地实体和三元组，另抽跨子问题关系组成子图；前者实体先展开 KG 邻边，后者与局部三元组一起作为保留真实候选三元组的相似度条件。生成的查询子图不是知识库已知事实。去全局线索保局部检索的 `-ng` 三个 QA 集上 ROUGE-L 均低于完整组，但关系构建、提示与被保留证据量并未配成等预算。§5.6 说 HotpotQA，Table 5 却标 GRBENCH，CogGRAG 一行三类合计 119.9%，不采降幻觉或拒答准确性。计问题拆分、图邻域展开、匹配、两次模型消费及答案核验；Ch76 的检索结构和证据权威分责已覆盖，不为该实验另立在线规则。

### [DynMoE v4](https://arxiv.org/html/2405.14297v4)

Replacement #1273。本窗实际是 v3→v4；旧 [v3 Table 4](https://arxiv.org/html/2405.14297v3#S4.SS4)就有 Qwen 单卡吞吐 18→23，不采为本日新增。新增 [v4 §4.4/Table 4](https://arxiv.org/html/2405.14297v4#S4.SS4)以 StableLM 同组、单 A100 80 GB 与 16 CPU，5 次试验首样本不计，基线换为 DeepSpeed top-2。吞吐 27→30 token/s、首 token 137→124 ms、router 0.04→0.52 ms/(样本×层)，gate 与 expert passing 分别略降，显存皆 5.98 GB，dense 路径仍 32 token/s。本版实现将全部专家存于 GPU，可变激活不等显存下降，且实际路由、dispatch 都变，不能隔离一个算法的净效果。batch、长度、精度和 SLO 这些未在表齐备，不外推生产。Ch21 已说明稀疏路由须产生可执行形状和真实驻留；保版本对照。

### [Perplexity Correlations v2](https://arxiv.org/html/2409.05816v2)

Replacement #1366。v1 预注册，新增 [v2 §5.2/Fig. 3、App. N](https://arxiv.org/html/2409.05816v2#A14)在 DCLM Core 聚合测试上对比两种起始池。最大 1.4B／28.8B tokens；各法均从 1.64T 池的 10% 随机子样本起步，未确认逐文档相同。raw 比较替整条流程，预筛比较只替末级。raw 有明显增益，预筛无明显额外增益；预筛池只有英文本，不给 Non-EN 同对照。跑的是作者 Pythia 训练、Eleuther evaluator，不把效果和原 DCLM 榜单直接相减。需计先期预筛、代理估计、页面/域级选样与训练评估。Ch27 已要求将池和算子顺序绑定到数据配方，单次条件对照只报告。

### [IBQ v2](https://arxiv.org/html/2412.02692v2)

Replacement #1552。v1 App. B 已有 soft/hard 分离的崩塌对照；本窗只收 [v2 Apps. C/D, Tables 10/11](https://arxiv.org/html/2412.02692v2#A3)。同 8×A6000 下，码本 16,384 时 VQGAN→IBQ，显存 19.8→20 GB、每 epoch 3h21→3h40、利用率 5.3%→96%；262,144 时是 21.2→30.5 GB、4→9 小时、接近 0%→84%。同规模扩大后的费用差不能从小档线性外推，也不是纯更新开销的组件计时。额外预训后的 COCO 重建，大码本 IBQ rFID 6.79、对应 Open-MAGVIT2 6.76；重建和下游理解不能互代。Ch23「码本利用率、参数化与索引变更」已分表示、训练成本及消费者验收，保对照在日报。

### [AsymRnR v2](https://arxiv.org/html/2412.11706v2)

Replacement #1589。v1 已有匹配缓存与非对称缩减／恢复；新增 [v2 §3.1、App. A](https://arxiv.org/html/2412.11706v2#S3.SS1)以 kNN-KL 给经验解释，依赖样本及依赖性假设，平稳本身不保证有效独立样本；它不是注意力输出或整视频质量的无损界。[Table 2](https://arxiv.org/html/2412.11706v2#S4.T2)在各自采样设置下，Mochi-1 fast 的 VBench 0.7911→0.7996，FastVideo fast 0.8225→0.8140、耗时 158.66→128.39 s。不是跨模型同硬件同生成口径的一条净收益，不把基线反侧抹掉；重算、匹配、恢复和轨迹回归须纳预算。Ch24 已分局部求值与轨迹，公式和数据限定只留日报。

### [Visual BPE v3](https://arxiv.org/html/2410.02155v3)

Replacement #1392。同训练主表 v2/v3 未改结果，不为改名重计；实质差额在 [v3 Appendix C.1/C.2](https://arxiv.org/html/2410.02155v3#A3)。同 Llama3.1+VQ+BPE、同冻结文本 PT，SFT 冻结视觉嵌入时 VQAv2 由 57.1 降至 22.5，这比较的是后训练接口，不证明每个 token 都要可训练。在分项表 OCR 仍是 VQ+BPE 87.50 对 VQ 95.00；不以总体提升代替受损任务、不混用不同增量训练预算。Ch23 已把冻权重、读取以及下游验证分开，新增实验只报告。

### [Execution Tuning](https://arxiv.org/html/2503.05703v1)

New #4。[v1 §§2–3，Tables 2/4](https://arxiv.org/html/2503.05703v1#S3)的实际程序 trace 用于监督；compact scratchpad 只记变化但累积，Line-1 让下一步消费自足状态而非攒全部旧文本。短 CruxEval output 的 79.7%（compact）对 73.3%（Line-1），但有限长程序的 Collatz 与 Binary Counter 各是 Line-1 的 8/9 对 compact 的 5/9，Line-n 的 Binary Counter 仅 1/9。有真值选路径的 Dijkstra 不可替代运行时验证，单例的超长链也不说明普遍泛化。计收集 reference trace、训练格式、推理步数和独立执行验证；模型预测 trace 不是原程序真值，也不替审计日志。仅保本对照，不动 Ch29 的监督生产与执行分责。

### [Refined Policy Distillation](https://arxiv.org/html/2503.05833v1)

New #115。[v1 §III-A、§§IV-C–D/Figs. 4–5](https://arxiv.org/html/2503.05833v1#S3)在学生 PPO 实际到达状态用教师 Octo 的动作给附加监督，不执行教师动作代替学生，也不是固定离线回放。ManiSkill2 六个受训任务的稀疏奖励对照以 5 seeds 评估，同稀疏协议下部分 PPO 基线失败；稀疏与 dense 的量不能直接跨组比。真正要求工具的 dense holdout 中教师没有有意义动作，学生也没学到；任务简化后学生才利用泛化教师，不能用它跨过真实任务约束。需计教师请求、环境步、附加优化及任务安全验证；只保受控仿真反侧，不改 Ch26 的示教/实际动作权限。

### [ARMOR v0.1](https://arxiv.org/html/2503.06542v1)

New #495。[v1 §3.2/Fig. 4、Table 1](https://arxiv.org/html/2503.06542v1#S3.SS2)的 `imgbos` 在文本输出头、`imgend` 在视觉输出头，下一轮选择另一个候选域；视觉码由独立 decoder 消费，不能把这组 IDs 当普通文本、真实像素或合法性证明。新增可训练参数约 0.7B；[§6.3/Table 4](https://arxiv.org/html/2503.06542v1#S6.SS3)比较同 20 epochs 时冻结/训练 embedding，作者定义的原理解保持比率为 0.64/0.48。不等分阶段最终整模型、也不把部分参数变化单独归给 gating。制品须让新头、特殊码、嵌入和解码器对应，仍付分阶段训练、多头组织、解码与质量回归；不以较小 logits 支持宣称 E2E 加速或无遗忘。仅报告模态切换例。

### [Towards Safe Robot Foundation Models](https://arxiv.org/html/2503.07404v1)

New #948。[v1 §§II–III/Fig. 2](https://arxiv.org/html/2503.07404v1#S3)在动作提案后使用独立约束层，受限桌面 air-hockey 验证分看轨迹的最大越界与任务成功。在作者同类 Octo 检查点对照中，加层与不加给出不同越界轨迹，更多训练不消除 baseline 越界；不由单场景或图上低违例授跨设备安全。状态可用、物理模型和约束可表述、实时预算、分布改变与失效回退均要独验。不需要为该层再次做动作示教不等线上计算无成本。Ch26 已将策略提案与独立 action admission 分责，此例不另写控制器或动作实现。

### [Denoising Score Distillation](https://arxiv.org/html/2503.07578v1)

New #1041。[v1 §§3–5、Table 1/Theorem 1](https://arxiv.org/html/2503.07578v1#S5)在受扰数据上学教师 score，单步学生蒸馏加入噪声适配。CIFAR-10 同 `σ=0.1`，D-SiD FID 3.98 优于 Ambient-Full 25.55 与 Ambient-Truncated 7.55，却不优于 Ambient-Consistency 3.63；D-SDS >200。同噪声 Proximal FID 只是无干净参考时的选点代理，不等自然评测真值。理论在低秩线性 Gaussian、各向同性噪声、理想 score 与受限生成器全局最优下取得原干净子空间；子空间内保留 `1+σ²` 方差，不是恢复干净分布。所有教师训练、蒸馏、预估噪声与再评价要计费。Ch24 已分噪声模型、采样网格与下游质量，不从此特例推广一般逆问题。

### [TR-DQ](https://arxiv.org/html/2503.06564v1)

New #507。[v1 §3/Eqs. 9–10、§4/Tables 4–5](https://arxiv.org/html/2503.06564v1#S4)按扩散时步选变换，权重与激活成对处理以隔离量化前几何与量化后误差，不能当 HTG 的跨步共享 scale。W4A8 有/无 Time-Rotation 的组件表有质量差；但同 Table 5 的 A100 W8A8 归一时延倍率纯 TR-DQ 1.69×、ViDiTQ 1.74×，更大的 1.91× 来自叠加 Attention Sharing，另有视频质量代价。不推断每步整权重常驻或按步转存的实现：此处未公开足够物化细节。计校准变换、线上激活变换和可能的组资产管理及端到端质量回归；Ch49 已把可表示和可执行两账分开，不将时钟方法当通用默认。

### [LoRA Learning Dynamics](https://arxiv.org/pdf/2503.06982v1)

New #728。[v1 §§2–5，Theorems 3.1/4.1](https://arxiv.org/pdf/2503.06982v1)考虑精确的预训练矩阵分解、相容的奇异方向和连续 gradient flow。记 `ΔY` 为微调目标矩阵相对预训练矩阵的差，`r` 为 LoRA rank，`δ_w` 为预训练两个因子沿相关方向的奇异值比。Thm. 3.1 在 `rank(ΔY)=1`、`δ_w≠1` 和适当的小随机起点下给定时刻的训练损失上界；缩小初始化尺度可收窄该界，却可能拉长对齐阶段，不证明一定存在固定误差地板。§4 的谱初始化针对 `r≥rank(ΔY)>1` 的相容目标谱，Thm. 4.1 的分阶段速率针对逐方向 `δ_w^(i)≠1` 的分支。谱方向若不能从任务目标或可信代理取得，不能直接用理论起点，代理也不自动继承定理。§5.1 以 10×10 目标矩阵、rank-1 差矩阵、LoRA rank 4 和小步 GD 验证，另有 ResNet/CIFAR-10，不是 LLM、任意离散优化器或全局最优的证据，分解成本和多任务验证另计。Ch30 已区分几何起点、训练轨迹、最终行为，保本特例供报告。

### [TimeStep Master](https://arxiv.org/html/2503.07416v1)

New #953。[v1 §3/Eq. 6、Tables 8/11](https://arxiv.org/html/2503.07416v1#S3)将独立训练的窄噪声段 LoRA 作 core，并以时标加当前 latent 确定较粗 context 路由；不是按请求在全轨迹只选一个 adapter。Table 8 同时含改变 rank 和步数的 vanilla 比较，不能把不同训练成本混为单一同预算。Table 11 SD1.5 的 core-4 加 context-1 时 Shape 46.45→46.92 但 Texture 58.06→57.95；context 变更多也非全列同向。增加离线分段训练、路由、adapter 常驻与每步执行费用。Ch24 保噪声时钟和条件分流，Ch30 保 adapter 消费身份；不拿历史实验批准全局最佳组合。

### [Layer-sensitive Quantization](https://arxiv.org/html/2503.06518v1)

New #480。[v1 §§3.2–3.7/Figs. 6/9](https://arxiv.org/html/2503.06518v1#S3)用层输出扰动或权重峰度选要额外位预算的层，对照同 boost 配置/层数但从排除敏感集合后的层抽取，不代表任意随机，也不保证实际 bytes 份额等同。三个 Llama 配置的读数提示约 3-bit 的小模型较明显，已有较高位预算或大模型时额外投资的效果弱，比较仍是 PPL 而非产品任务或服务性能。要计选择代价、分组与 scale 元数据、格式消费与真实后端；Ch49 的校准代理与端到端验收范围已覆盖，留原对照不改默认预算。

### [FIGLUT](https://arxiv.org/html/2503.06862v1)

New #658。[v1 §§III–IV/Table III](https://arxiv.org/html/2503.06862v1#S3)用当前浮点 activation 的局部和建一批复用表，整数权重模式才索引。符号对称减半表项需额外解码，在作者归一的部件表中 LUT 功耗 1.000→0.494，而 MUX+decoder 0.003→0.005，这是部件对照不是整卡功耗降幅。建表、读并行、较宽位数提高表成本、内存输入输出均计费。28 nm/100 MHz 综合及 DRAM 的 CACTI 估算不是实芯，版本内位宽、语料和量化质量必须配齐，不能据跨设备图承诺 GPU 加速。Ch49 现有压缩到执行布局的逻辑未变，只报告专用部件分账。

### [Temporal Feature Matters v3](https://arxiv.org/html/2407.19547v3)

Replacement #1331，早侧 [TFMQ-DM](https://arxiv.org/abs/2311.16503v1)已公开时间块重构，v2 已有直接缓存及按扰动选策略、也已有 arXiv 文字重叠注。保留该标记，不当撤回或第二份独立研究。此次只收新增 [v3 App. C](https://arxiv.org/html/2407.19547v3#S3a) 和 [App. D](https://arxiv.org/html/2407.19547v3#S4a)：在 OpenSora 的 100-step DDIM、CFG 4、8 个校准 prompts 与 10 个评价例内，Table II 上半 W8A8 PTQ4DiT→DS 的 ΔFlow 为 0.440→0.298，但 VQA-Aesthetic 58.94 仍低于全精度 63.40，同表下半 baseline 位宽有不一致，不采那组。App. D 对允许 1～1000 步标的 W4A8 LDM-8，预存特征相对量化 UNet 140.9 MB 另付 20.7 MB。此前 Stable Diffusion 可省 26.65 MB、另一 LDM-Bedrooms 配置反而另付 10.4 MB 的读数已在 v2，不再作新证据。把预存项、可用的时间集合、校准和维护/装载费用共同验收；不以离线预存、局部质量或无在线计算某特征推出所有去噪器节省显存和服务 SLO。仅报告。

### [Bit-weight Tensor Processing Engine](https://arxiv.org/html/2503.06342v1)

New #378。[v1 §§III–V](https://arxiv.org/html/2503.06342v1#S5)将 MAC 内部按位权编码、部分积生成、移位与归约拆成可在阵列重排的循环，OPT3 跳过零部分积；OPT4 在阵列共享编码器，按被乘数 A 的非零编码索引前取乘数 B，而不是每 PE 都重复相同逻辑。用 SMIC 28 nm RTL，INT8 MUL/INT32 ACC 与致密正态测试输入比较；§V-D 的无跨 PE 面积补偿例里，只有一个部分积与四个部分积时单 PE 分别约为并行 MAC 的 2 倍及一半吞吐，不能把三单元等面积组的收益记为该单元收益。共同归约要等慢列；Fig. 11 同面积的 GPT-2 代表 Transformer 层与 MobileNetV3 DW/PW 是层/tile 工作负载，不是完整模型量测；DW 短归约的低利用率说明相同精度并不保证同等收益。还要算 DFF、编码和时钟网络，未测生产模型长度、并发/尾延迟或 GPU；没有流片实测。比较 [Ch49 位权执行与布局](../../../../books/part-05-inference-system/49-tensorrt-llm.md)已把部分积归约的实际开销和目标 shape 当门槛，本例只留给硬件负载判断。

### [MoMug](https://arxiv.org/html/2503.06119v1)

New #260。[v1 §4/Fig. 2、Alg. 1–2，§5/Tables 1/4/5](https://arxiv.org/html/2503.06119v1#S4)将时间步和连续动作帧投影到 LLM hidden width，与文本拼接，经冻结基座、LoRA 和投影接口；描述任务读取干净动作并优化 AR 文本，合成任务对动作加噪、并用帧输出头制备全段去噪，文本监督仍单列。推理的两种循环不共用「终止一次等于提交」的语义。论文叙述有将动作读成离散 token、与 Algorithm 1 连续投影不齐之处，不从文字推定动作经过量化码本或精确 mask。HumanML3D/KIT-ML，作者训练细节分别给单任务和 6:4 双向配比；同 Table 5 的 1B/3B/8B 文生动作 FID 为 0.118/0.263/0.299，不能把不同目标与基座规模归为单因果。Table 4 标注的最优系数亦不可取代逐列对照。LoRA 参数少不免 50 步扩散与任务配比重训；未核部署 precision、并发或 SLO。与 [Ch24 的表示、预测器和提交阶段分责](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)对读，此案例不改 AR/Diffusion 通用原则，不把离线人体运动合成解释为闭环控制。

### [Dr Genré](https://arxiv.org/html/2503.06781v1)

New #619。[v1 §4–5、Tables 3/6 与附录 A](https://arxiv.org/html/2503.06781v1#S4)分别构造指令符合、连贯性和编辑简洁三路标量；规则编辑比例不是语义保持。PPO 中按数据集类别使用手定权重表；作者的 “dynamic” 是任务换权，不是逐输出在线学比例或求 Pareto 前沿。PaLM 2-S、64 TPU v4 的 PPO 设置，附录为 batch 64、最多 3000 步、context 2048、decode 上限 1024。Table 6 ChatRewrite 中固定权重→分任务的 coherence 为 0.8548→0.8669；相对，同一论文 250 条 LongFact 的 F1@13 为 0.82→0.81；两种评价不可相互抵消。自动裁判偏好与独立事实评估不同，Table 7 的热烈措辞案例也不能证明新提成就真的发生。单次配权表、外部反馈与 scorer 生成/训练/rollout 都付成本，没有真实用户评测、任意 Pareto 最优、或可迁移刷新规则。[Ch31 已区分反馈身份、目标向量及标量聚合](../../../../books/part-04-training-system/31-rlhf.md#pluralistic-aggregation-不能把-group-state-压成一个平均-reward)，保留这组反例于报告。

## 5. 缺口与下一步

- 本窗无尚可执行的必要工作；分批与整日签收见 §6。既有候选不改期。
- **本窗终态保留项。** Meta FAIR 缺同期带日期的出版目录；Z.ai Research、ERNIE 旧技术博客、MiniMax 旧中英技术目录分别缺同期官方存档。当前 Blog、具名产品或财报不足以替代。在各自原范围取得同期官方目录、可信历史回放或带日期的一手技术原件时，定点重开对应源。Seed 论文及博客已查，仅保留 `bytedance/flux` 当窗 release/commit API 限流切片；有同窗可读的原切片或具名发布再重开，不回填 03-10 COMET。腾讯混元只在用户恢复授权后重开。均不用于正面证据，不进入 Books，不支撑无遗漏声明，详见[独立签收边界](../_sources/daily-20250312/INDEPENDENT.md#日级独立签收)。
- **窗外不回填。** Gemini Embedding 正文公告落北京时间 03-12，见[日期证据](../_sources/daily-20250312/DISCOVERY.md#补查三项-new-与窗外线索)，不阻塞本窗。

## 6. 复核

复核者：[独立 Codex（非作者，逐批复核与整日签收）](../_sources/daily-20250312/INDEPENDENT.md#日级独立签收)。

结论：通过

独立复核覆盖本窗 56 项的日期、证据和 Books 处置；复核按主题与理由抽检 16 个未纳入的 arXiv 席位，覆盖范围外应用、综述及具名版本/纠错，不能代称全榜逐读。#728 定理条件、#1331 原文锚点、#1366 抽样口径的实际修稿已独立确认，末批 #378 按复核纠正前取对象。核 14 个每日来源及独立记录的终态保留边界。V3 格式和一致性校验通过，不替代本段证据。
