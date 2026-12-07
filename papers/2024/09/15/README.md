# Daily Research — 2024-09-15

**规范：** V3
**窗口：** 2024-09-14 ～ 2024-09-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:08:36+08:00

## 1. 结论

北京时间 09-14 无 arXiv 常规公告。当天与相邻的五个完整榜面仍是周五的 332 New、65 Cross、222 Replacement，按日登记补检为零，尾段没有新列表需要重筛。

本窗筛出 2 个材料家族，均通过深入审阅和独立验收。CogVideoX 的 I2V 转换把输入通道和位置表纳入 checkpoint 契约，RIFE 的当期修补仍存在裁切和空列表反例。RAGFlow v0.11.0 可以分别选择元数据数据库和对象存储，检索索引及状态迁移仍要单独验证。两家族均未改 Books。历史目录的具体限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 的 09-12 o1 至 09-16 安全公告与 [API 变更](https://developers.openai.com/api/docs/changelog)。 | 已检查 | 当窗较低 tier 的论坛回应只谈未来扩展。 |
| SRC-ANTHROPIC | [09-15 News 归档](https://web.archive.org/web/20240915065440id_/https://www.anthropic.com/news)及 [开发者日志](https://platform.claude.com/docs/en/release-notes/overview) 的 09-10 至 10-03 邻接。 | 已检查 | 实际当期切片无新增。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 09-07 至 09-19、[Research 2024](https://research.google/pubs/?category=2024) 与 Gemini 日志。 | 受阻 | Google Research 缺当日可回放目录，已停止的 OpenReview 身份继续保留。DataGemma 带时原发布为 09-12。 |
| SRC-META-AI | [AI Blog p10–11](https://ai.meta.com/blog/?page=10) 08-29 至 09-18 与 [9 月工程档](https://engineering.fb.com/2024/09/)。 | 受阻 | FAIR 原历史日切片缺失，未用空 Publications 页面代替。 |
| SRC-QWEN | [p6](https://qwenlm.github.io/page/6/)08-29 Qwen2-VL 至 09-19 Qwen2.5、Qwen2-VL 主仓日期及 72B 史。 | 已检查 | #188 仅 09-13 发生，72B 首工件更晚。 |
| SRC-DEEPSEEK | [API](https://api-docs.deepseek.com/updates/)09-05 V2.5 前后，V2/Coder V2 主分支当窗和 V2.5 工件史。 | 已检查 | 该切片未有实际当日变更。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)08-28 至 09-30、官方 Blog 09-02 至次年 02、官方 Mooncake 主线限日。 | 已检查 | 该切片未有实际当日变更。 |
| SRC-TENCENT-HUNYUAN | 按用户指示停止全源及已知同身份。 | 受阻 | 仅按用户明确恢复范围重开当日。 |
| SRC-ZAI | [Research p2](https://www.zhipuai.cn/zh/research?page=2)至 2025-12-07、GLM-4/CogVideo 历史仓及当期 PR 差分。 | 受阻 | 当日 Research 原目录仍未恢复。CogVideo 三条公开事件已逐据处置。 |
| SRC-BYTEDANCE-SEED | 2024 [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)0/20/40/60 实见 19/18/10/0，Blog 首 2 条后空；Seed-Music 具名查 v1。 | 受阻 | 论文 47/52、博客 2/31，历史日期切片不完整。Seed-Music 09-17 原榜已定位。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)和历史 CDX、release/v1.5 限日。 | 受阻 | 缺当期官方技术档。 |
| SRC-XIAOMI-MIMO | [官方项目初始界](https://github.com/XiaomiMiMo/MiMo/commits/main/?until=2025-04-30) 及技术报告的 2025 年首段。 | 不适用 | 当时尚无此注册系列。 |
| SRC-MINIMAX | 官方中英新闻 API p9/p10 与当期项目入口。 | 受阻 | 中英目录最早可见 2024-10-23/2025-02-10，缺目标日史料。 |
| SRC-ARXIV | [09-14 原榜回放](https://web.archive.org/web/20240914001229id_/https://arxiv.org/list/cs/new)、周六至周一完整榜面、[毫秒上界登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-13T16%3A00%3A00Z%20TO%202024-09-14T15%3A59%3A59.999Z%5D&page%5Bsize%5D=12&sort=name)和定点音频旁证。 | 已检查 | 无当窗新批。 |
| 表外：[RAGFlow](https://github.com/infiniflow/ragflow/releases/tag/v0.11.0) | 由限定日期的检索系统发布信号触发，查 exact tag 及 metadata/object storage 本次范围。 | 已检查 | 仅证运行路径的静态选择，没有厂商迁移承诺或重现。 |

原始查询、实际停止位置及出处见[发现记录](../_sources/daily-20240915/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX I2V 转换、插帧与 SAT LoRA 合入](https://github.com/zai-org/CogVideo/pull/287) | 2024-09-14 | 训练条件与 I2V 转换权重结构共同变化，另有独立插帧反例及已公开 adapter 进入主干。重要修订，不重复评分 | 深入完成 | 仅报告 精确版本的转换、几何与导出兼容性。 |
| [RAGFlow v0.11.0](https://github.com/infiniflow/ragflow/releases/tag/v0.11.0) | 2024-09-14 | 稳定版确认元数据 SQL 与对象文件分别选择后端，检索索引仍按独立状态核。2 + 2 + 1 = 5 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76 索引发布与原件](../../../../books/part-07-agent/76-rag.md#解析结果只有经过发布才成为可消费的索引版本)。 |

## 4. 证据与知识整合

### [CogVideoX I2V 转换、插帧与 SAT LoRA 合入](https://github.com/zai-org/CogVideo/pull/287)

**I2V 公开实现。** [同家族早期报告](../09/README.md#cogvideox-转换与帧插值兼容性)已处置 T2V 转换与初始 RIFE padding，本次仅查实际差额。#287 当天 18:41:09 BJT 打开，18:41:29 合入。[精确五个提交](https://github.com/zai-org/CogVideo/pull/287.patch)中，09-13 authored 的 b8001a7 尝试给首帧加噪后独立 VAE 编码，沿时间轴广播或仅保首位置并用零填其他位置，另有将条件置零的训练分支。结果从训练 batch 进入 denoiser 的 concat 条件。同 PR 的 [300fc75](https://github.com/zai-org/CogVideo/commit/300fc75c4992b00b03369a1d71974cdd69d26d84.patch)和 [19e6d24](https://github.com/zai-org/CogVideo/commit/19e6d2448e967f2175146274ee061afad18f493c.patch)分别给转换器与训练配置。I2V 构造需要 32 输入通道及 learned positional embeddings，位置表键进入显式重映射并 strict load。普通分支仍为 16 通道。CLI 分开图像、视频和文本条件，示例默认移到 CUDA，改变了对显存和 Diffusers 类可用性的要求。当天的 PR 支持实现与接口可见，权重交付或跨版本能运行需另验。训练命令构建、画质、模型运行和真实设备余量未测。

**RIFE 几何反例。** [#286](https://github.com/zai-org/CogVideo/pull/286) 12:03:32 BJT 打开，12:06:47 合入。[精确补丁](https://github.com/zai-org/CogVideo/commit/5f7f2e424aa6395f759efc5227d06a33331f56a9.patch)让 pad 函数返回补边几何，并切换到 OpenCV 读取路径。旧右/下补边在前一版本已存在。本次近重复分支错误地用 bottom/right 作为 NCHW 高宽切片起点，再把帧 pad、resize 到原画幅。例如宽 54 补到 64 后从列 10 起裁，会丢左侧 10 个有效列并保留右侧补边。一般分支仍只 resize 到原形状。exp=0 时可产生空插帧列表，却在合并原帧前访问首项。这个静态反例只证明形状回到目标大小不能签发像素几何已恢复。没有端到端视频测试。

**兼容性主干事件。** [#268](https://github.com/zai-org/CogVideo/pull/268) 09-11 首开，09-14 23:38:44 BJT 合入。合并版[导出器](https://github.com/zai-org/CogVideo/blob/36de7059783ffd5304993962953da51242997444/tools/export_sat_lora_weight.py)把 SAT Q/K/V/output A/B 因子键转成 Diffusers 理解的键，并校验总数必须为 240。[加载示例](https://github.com/zai-org/CogVideo/blob/36de7059783ffd5304993962953da51242997444/tools/load_cogvideox_lora.py)又固定融合尺度为 1/128。入主干证明出现了受限转换入口，240 键和固定示例均不能认证任意 rank、层数或数值等价。#288 发生于次日 BJT，重复合并本日所见两段。长期的结构、参数与序列化身份约束已经在 [Ch35 Checkpoint 转换与发布](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布)，本日保持版本记录。

### [RAGFlow v0.11.0](https://github.com/infiniflow/ragflow/releases/tag/v0.11.0)

[官方 REST](https://api.github.com/repos/infiniflow/ragflow/releases/tags/v0.11.0)发布字段 09-14T11:05:20Z。新能力按两个更早的主干实现验收，标签发布是本窗独立可部署配置事件。[#2357](https://github.com/infiniflow/ragflow/pull/2357)和 [tag 的 api/settings.py](https://github.com/infiniflow/ragflow/blob/v0.11.0/api/settings.py#L167-L168)显示元数据从环境变量 `DB_TYPE` 选池化 MySQL 或 PostgreSQL，默认 MySQL，字段及池/迁移适配由 [db_models.py](https://github.com/infiniflow/ragflow/blob/v0.11.0/api/db/db_models.py)对应分派。[#2278](https://github.com/infiniflow/ragflow/pull/2278)和 [storage_factory.py](https://github.com/infiniflow/ragflow/blob/v0.11.0/rag/utils/storage_factory.py)显示对象操作通过单独工厂，支持 MinIO、S3 和 Azure Blob，Azure Blob 分 SAS 与服务主体两条认证路径。索引配置仍从 [rag/settings.py](https://github.com/infiniflow/ragflow/blob/v0.11.0/rag/settings.py)独立读取。标签内 PostgreSQL lock 上下文的接收对象和连接池类型存在静态差别，现有证据不足以确认所有并发注册路径等价。

两个选择入口没有承诺现有 MySQL 业务数据迁移、对象拷贝、关联原子性、检索重建或恢复。标签也新增了 [benchmark 入口](https://github.com/infiniflow/ragflow/pull/2387)，按数据集给出 retrieval metrics 的路径并非模型排名证据。本次只采用版本中 SQL 元数据、对象和索引独立配置的事实。Ch76 的 Offline Ingestion 与索引发布已规定文档原件、版本化元数据和派生索引的边界，无需新增章节。

## 5. 缺口与下一步

- **本窗终态保留项**，各见 §2 与[实际停点](../_sources/daily-20240915/DISCOVERY.md)。Google Research、FAIR、Z.ai、Seed、ERNIE 与 MiniMax 需当日可回读的原始目录或精确具名原件。原件到达时按 §2 对应来源定点重开；混元和已停 OpenReview 保持用户停止范围。这些保留项不用于正面证据、Books 或无遗漏断言。
- 窗外定位：[Seed-Music 09-17 cs.SD New #2](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2)支持交给 09-18 日报。其 09-13T22:06:18Z 是提交而非公开。同样，CogVideo I2V 权重首发及 #288 不从本日训练/转换 diff 倒推。

## 6. 复核

复核者：Codex 主会话（非作者）。

结论：通过

独立核查五份相同的完整周五榜面、下一次榜面变化、窗口登记 0／相邻前窗 824 和 Seed-Music 真实归属。两项候选全部核对：分别读 CogVideo #286／#287／#268 公共工件时刻、实际合并的 RIFE 路径、I2V 转换通道和位置键、adapter 导出条件，以及 RAGFlow published_at、标签内字段、连接池、锁、对象工厂和检索配置；澄清 `DB_TYPE` 和 Azure 两种认证分支。复核 Ch35 checkpoint 身份与 Ch76 原件／派生索引边界，已有正文覆盖。

按源抽核 OpenAI tier 后续回应、Anthropic 当期目录、DataGemma 早日正件、Qwen #188、Seed-Music 窗外和 #288 合并簇；旧批 619 条无重复研究，未逐项回读。§5 定点隔离历史原件缺口。V3、实际相对引用和 Git diff（工作树及 index）空白检查均通过。
