# Daily Research — 2025-03-10

**规范：** V3

**窗口：** 2025-03-09 ～ 2025-03-09

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T12:35:41+08:00

## 1. 结论

北京时间 03-09 无常规 arXiv 公告批次：夏令时切换后的美东周日晚间批次落在北京次日 08:00。本窗确认并审完 1 个家族、1 项独立仓库发布：AIBrix v0.2.1 让路由和扩缩容按整组分布式副本计量，而非按 worker Pod。Ch53 已覆盖同一设计约束，无需改书。独立日级复核已通过实际核查范围；§5 保留的外部缺口不算无命中。未改 Books 或 State。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史 Research Index 原页](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)的 03-10 CoT monitoring 紧邻 02-27 GPT-4.5 系统卡；临时聊天事故首条事件 UTC 17:28，已是北京次日 | 已检查 | 无该研究列表的本窗条目 |
| SRC-ANTHROPIC | [03-10 Research](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research)与 [03-11 News](https://web.archive.org/web/20250311095258id_/https://www.anthropic.com/news)的官方归档；各自可见最新研究 02-25、新闻 03-06 | 已检查 | 限当期公开索引可见片段 |
| SRC-GOOGLE-AI | [DeepMind 论文第 3 页](https://deepmind.google/research/publications/page/3/) 03-05/03-10 相邻；[Google Research 月度博客](https://research.google/blog/2025/03/)无本窗条目 | 受阻 | 已恢复 [03-12 Publications](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/) 但无日级首发顺序；仅前两个片段有边界 |
| SRC-META-AI | [03-10 Blog 归档](https://web.archive.org/web/20250310012525id_/https://ai.meta.com/blog/)所见首批到 03-06；ZeroSumEval 图题/仓库差分定点排除 | 受阻 | Blog 片段可查，FAIR Research 历史目录未覆盖本窗；不把图题/提交当发布 |
| SRC-QWEN | [官方 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)倒序相邻 QwQ-32B 03-06、Qwen2.5-VL-32B 03-24 | 已检查 | 该博客切片无本窗条目 |
| SRC-DEEPSEEK | [官方 API 日志](https://api-docs.deepseek.com/updates/)相邻 R1 01-20、V3-0324 03-24；AIBrix 属第三方托管组件 release | 已检查 | 不把支持既有权重重算为 DeepSeek 模型首发 |
| SRC-MOONSHOT | [Kimi 官方博客](https://platform.kimi.com/blog)相邻 03-03 Muon 与 04-07 价格通知；[发布日志](https://platform.kimi.com/blog/posts/changelog)与组织入口补查 | 已检查 | 限官方目录与已核补查范围 |
| SRC-TENCENT-HUNYUAN | 沿用明确停查，不请求 | 受阻 | 仅用户明确恢复才重开 |
| SRC-ZAI | Research、发布说明与旧主页；AutoGLM Rumination 里程碑字段只到月 | 受阻 | 旧主页仅启动壳，缺当期主题索引或具名发布；官仓辅助查询 403 |
| SRC-BYTEDANCE-SEED | [当期 Research 原页](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)相关条目内联日期由 03-03 Babel Tower 跳到 03-10 Seedream；COMET release 标 03-10，AIBrix 独立发布另列 | 已检查 | 限该主题片段与具名仓库事件；Seedream 页面渲染与稿卡日期分开 |
| SRC-BAIDU-ERNIE | 旧技术博客重定向新版；ERNIE 官仓 Releases 及 4.5/X1 的 03-16 供稿原件 | 受阻 | 缺本窗技术博客历史切片 |
| SRC-XIAOMI-MIMO | [小米官方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首个 MiMo 推理模型于 2025-04 公开 | 不适用 | 本窗该发布线尚未开始 |
| SRC-MINIMAX | 中英研究入口、Agent 技术博客重定向、[03-07 中文 News 归档](https://web.archive.org/web/20250307185309id_/https://www.minimaxi.com/news) | 受阻 | 03-07 归档早于本窗，缺能界定本窗的模型与 Agent 历史切片 |
| SRC-ARXIV | [历史排程、原榜页头及精确 UTC 登记](../_sources/daily-20250310/DISCOVERY.md#arxiv公告时钟与代表例)：本窗无常规批次，窗内归档仍显示 03-07，登记响应 0；Vision-R1 不归本窗 | 已检查 | 不以登记补检断言无任何异步事件 |
| 表外：[AIBrix](https://github.com/vllm-project/aibrix/releases/tag/v0.2.1) | 具名 v0.2.1 官方时钟、v0.2.0→v0.2.1 发行差分、作者多节点部署正文 | 已检查 | 限公开实现/配置；无运行复现 |
| 表外：[OpenManus-RL](https://github.com/OpenManus/OpenManus-RL#-news) | 具名 SFT 数据包，作者 README 03-09 与所链接数据仓记录有日界差异 | 已检查 | 代表排除：轨迹整合，非 RL 或新数据设计证据；不裁定全球首发 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AIBrix v0.2.1](https://github.com/vllm-project/aibrix/releases/tag/v0.2.1) | 2025-03-09 | 将 Ray 集群纳入路由发现与扩缩容，整组是一个推理副本，worker 不进入可路由、可计数端点；2 + 2 + 2 = 6，具名接口变化定点深入 | 深入完成 | 已有覆盖：`INFER-KSERVE-TOPOLOGY` [Ch53 多节点分布式 Replica](../../../../books/part-05-inference-system/53-kserve-llm.md#多节点分布式-replica)与「一个控制面小例子」；usage 差分仅报告 |

## 4. 证据与知识整合

### [AIBrix v0.2.1](https://github.com/vllm-project/aibrix/releases/tag/v0.2.1)

[发布 API](https://api.github.com/repos/vllm-project/aibrix/releases/tags/v0.2.1)的 `published_at` 为 `2025-03-09T13:25:02Z`。与 v0.2.0 的[发行差分](https://api.github.com/repos/vllm-project/aibrix/compare/v0.2.0...v0.2.1)相比，ModelRouter 增加对 `RayClusterFleet` 的 add/delete 监听，用其模型标签生成/删除 `HTTPRoute`；gateway pod cache 排除 Ray worker，PodAutoscaler 对该 kind 只选 head 计算 ready 与抓取指标。运行引擎仍由 Ray/vLLM 跨 rank 执行。只数 head 是可路由、可度量副本的代理，不证明所有 worker 已就绪；现有 Ch53 已分清这一身份及 group readiness，不扩写。

[发布团队部署正文](https://aibrix.github.io/posts/2025-03-10-deepseek-r1/#cluster-configuration)是同实体实施旁证，不作为发行日证据。正文称 DeepSeek-R1 671B 需要 16×80GB GPU；列出的**作者测试配置**却是两台实例，各 8 张 NVIDIA H20-SXM5 96GB GPU，共 16×96GB，使用定制 vLLM 0.7.3 镜像与 Ray 2.40。前一数字是作者的容量说明，不是实测规格或独立验证的最低容量；本例不支持配平吞吐、P99 或跨云保证。

同版 [PR #788](https://github.com/vllm-project/aibrix/pull/788)的入口差分把流式 `include_usage` 从一律强制调整为该代码路径中只有 `user.Tpm != 0` 时强制；此分支缺少所需字段直接返回错误。请求 flag 不等于实际产生终态计量，不能据此证明中断流、租户账单或异构 GPU 路径正确性。该兼容修订只保历史对照，不新增 Ch62 机制。精确文件与日期边界见[发现记录](../_sources/daily-20250310/DISCOVERY.md#aibrix-精确版本限定)。

## 5. 缺口与下一步

- **终态保留项**：Google Research 出版索引、Meta/FAIR Research、智谱、文心、MiniMax 的本窗历史目录缺口，以及 ZeroSumEval 是否有带公开日期的正式基准版本。现有图题和仓库差分不足以确认新发布，不新增候选。上述保留项**不用于正面证据、Books 或无遗漏断言**。
- **重开条件**：取得当期官方主题索引、具名早期正文或可审计的正式公开记录后，由主协调 Codex 依据[发现记录](../_sources/daily-20250310/DISCOVERY.md#每日机构补查停点)和[独立终验](../_sources/daily-20250310/INDEPENDENT.md#更正来源与整日结论)仅重开受影响的来源或实体。GitHub 限流不重试、不绕过；混元仅在用户明确恢复授权时重开。

## 6. 复核

复核者：主协调 Codex（本日非作者）

结论：通过

[独立终验](../_sources/daily-20250310/INDEPENDENT.md#更正来源与整日结论)核查了 arXiv 日期边界、机构来源的实际覆盖与外部保留项、AIBrix 发行差分及修正后的测试配置，并确认 Ch53 已有覆盖、无需写入。代表排除核了 Vision-R1、OpenManus-RL、ZeroSumEval 三项；其中 ZeroSumEval PR #64 独立核到窗内合并及单文件可视化范围，未证正式发布；随后 GitHub 限流，PR #65 的目录和版面差分仅为作者所读，未独立重读。未逐项复核非目标条目，未进行技术复现。
