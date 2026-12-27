# Daily Research — 2023-07-10

**规范：** V3
**窗口：** 2023-07-09 ～ 2023-07-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T17:08:00+08:00

## 1. 结论

四份实取的 arXiv 公告未换榜。本窗核得一个工程发布：Ollama 的首个现存预览把本地模型制品获取、Go API 流和 llama.cpp 执行接起来；该版按请求打开并释放模型，不是今天的常驻调度能力。1 个候选完成标准证据审阅与独立复核，仅报告、不改 Books。历史档限制按 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,481 项按日期过完，当窗零项；旧 Research 精确 CDX 正常空。 | 已检查 | 只关闭可见 RSS 与精确历史查询，不宣称旧站完整。 |
| SRC-ANTHROPIC | Research、News 的当窗 CDX 顺序复取均有效空；具名 [Claude 2](https://www.anthropic.com/news/claude-2)官方日期 07-11。 | 受阻 | 缺可读的同期 News/Research 条目或具名原件。 |
| SRC-GOOGLE-AI | [Google Research 7 月博客](https://research.google/blog/2023/07/)07-07 和 07-10 夹窗；[同期出版 JSON](../_sources/daily-20230710/DISCOVERY.md#当窗补取机构原件)15,017 卡、与两天前为同一内容，字段按年。 | 受阻 | 可读档已查，缺可裁到自然日的出版档案或具名原件。 |
| SRC-META-AI | [三份旧 FAIR 根与一份 Meta AI Research](../_sources/daily-20230710/DISCOVERY.md#当窗补取机构原件)均已实读，精选历史论文不计新公开；[CM3Leon](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/)官方 07-14。 | 受阻 | 缺同期可定日的 FAIR 出版目录或作者技术原件。 |
| SRC-QWEN | [官方首页](https://qwenlm.github.io/)当窗 CDX 顺序复取为有效空列表。 | 受阻 | 缺同期目录或具日机构工件。 |
| SRC-DEEPSEEK | [官方旧根](https://www.deepseek.com/)当窗 CDX 顺序复取为有效空列表。 | 受阻 | 缺同期具日研究原件。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)当窗 CDX 顺序复取为有效空列表。 | 受阻 | 缺同期目录或具名同期材料。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停主站与备用入口。 | 受阻 | 仅用户解除后恢复；不作来源覆盖断言。 |
| SRC-ZAI | Research 确键有效空，[ChatGLM2 主支限日切片](../_sources/daily-20230710/DISCOVERY.md#当窗补取机构原件)可见一条窗前联系方式更新，本窗无具名制品。 | 受阻 | 缺同期 GLM 作者制品；不以提交代发布。 |
| SRC-BYTEDANCE-SEED | [当前同年论文及博客目录](../_sources/daily-20230710/DISCOVERY.md#发布与机构边界)英文论文 11 条到页尾，邻近日期 06-13、08-28；博客口径为零。 | 受阻 | 需要同期目录或可定日的具名原件；当前回填不是首发档。 |
| SRC-BAIDU-ERNIE | 中文技术博客确键有效空；[develop 历史网页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-08&until=2023-07-10)无可见提交。 | 受阻 | 只闭已检分支与查询，缺同期具日技术原件。 |
| SRC-XIAOMI-MIMO | [具名模型线披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)把首代 MiMo 开源推理模型列于 2025-04。 | 不适用 | 不外推其他小米 AI 活动。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)当窗 CDX 顺序复取为有效空列表。 | 受阻 | 缺同期可定日技术材料。 |
| SRC-ARXIV | [四份同期回放与同窗登记](../_sources/daily-20230710/DISCOVERY.md#公告与登记)，公告均属 07-07，三组 ID 同序；当窗登记 0。 | 已检查 | 限实际公告，不说明所有工程发布或学科覆盖。 |
| 表外：[Ollama](https://github.com/ollama/ollama) | [预览原发布与确版](https://github.com/ollama/ollama/releases/tag/v0.0.1)，Release 公开日期与路由执行复核。 | 已检查 | 未实机运行，不当作当前功能或平台性能证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ollama v0.0.1](https://github.com/ollama/ollama/releases/tag/v0.0.1) | 2023-07-09 | 将可选择的本地模型与用 HTTP 逐步消费生成结果的执行过程交付，显露 API 生命周期与权重生命周期的区别。2 + 2 + 1 = 5 | 标准完成 | 仅报告：预览版集成，未改变线上运行时的一般设计条件 |

## 4. 证据与知识整合

### [Ollama v0.0.1](https://github.com/ollama/ollama/releases/tag/v0.0.1)

GitHub 原字段 `2023-07-08T17:25:48Z` 属北京 07-09，不按英文网页 UI 的本地日历归档。[确版文档](https://github.com/ollama/ollama/blob/v0.0.1/README.md#api-reference)区分 `/api/pull` 和 `/api/generate`。[生成路由](https://github.com/ollama/ollama/blob/v0.0.1/server/routes.go#L39-L123)可查远程模型目录元数据，但在本地路径或已拉取缓存中加载；下载权重由 [`/api/pull`](https://github.com/ollama/ollama/blob/v0.0.1/server/routes.go#L125-L179)另行负责。它按请求构造 llama.cpp 实例并转入模板，回调写 JSON 行，结束释放。流式响应不保证模型长驻、跨请求状态复用或低 TTFT；每次装载的代价不会被 HTTP 层消除。源码写死一个 GPU layer 不代表实机驻留或吞吐，对现版调度无外推，故仅报告。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- 无剩余可执行的本窗原件查询。OpenAI、Anthropic、Google、Meta 的现存 feed、首页切片或年级档均不能代同期日级目录。需取得当期具日 Research/News/Publications、可确认发生实际变化的同期目录或新的具名作者技术原件，才按 [独立逐项停点](../_sources/daily-20230710/INDEPENDENT_REVIEW.md#机构范围与可恢复边界)定点重开。
- Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE 和 MiniMax 需可裁到本窗的原目录或具时作者发布；单分支历史、当前回填和无存档均不作历史零命中。腾讯为授权保留，仅解除暂停后重开。

## 6. 复核

复核者：Dalton（非作者）
结论：通过

[独立验收](../_sources/daily-20230710/INDEPENDENT_REVIEW.md#最终日级独立复核)核对 14 个来源、四份公告和唯一表外候选，实际读回 Release 公开字段、下载与生成的接口边界、终态保留项。Books 仅报告，无写后项；未以机械校验或历史缺档授予覆盖完整性。
