# Daily Research — 2024-10-27

**规范：** V3
**窗口：** 2024-10-26 ～ 2024-10-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:09:05+08:00

## 1. 结论

- Meta Llama Stack 与参考模型的 0.0.46 wheel 在本窗交付 INT4 checkpoint 配置选择、SpinQuant 运行时配套和包内模板。紧接的生成评测 provider 进主线，轮子只含当时已有的评分实现。权重首次发布、客户端安装和主线代码变化分别有自己的版本证据。
- arXiv 在目标日保留周五旧榜。核了 742 个旧榜位的目录角色、目标日首次注册 0、官方 OAI 与跨日补检，没有新增可采用论文。同窗有 1 个重要修订家族，深入 1 项、仅报告 1 项。历史机构目录及 Google 具名日期保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 10-23 sCM → 10-29、[API 更新](https://developers.openai.com/api/docs/changelog) 10-17 → 10-30，[Python 包](https://pypi.org/pypi/openai/json) 1.52.2 与日窗。 | 受阻 | 可读渠道没有本日适用的新发布；缺同日完整 Research 目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 更新](https://platform.claude.com/docs/en/release-notes/overview)、[SDK](https://pypi.org/pypi/anthropic/json)；10-22 Sonnet／0.37.1 与 10-29 后邻。 | 受阻 | 本日没有同代新公告或 SDK；目标日 Research 原目录未得。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/page/4/)、[DeepMind Blog](https://deepmind.google/blog/page/9/)、[2024 Research](https://research.google/pubs/?category=2024)、[Vertex 生成日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 10-22 → 10-29，另定点 [Vertex AI Search](https://cloud.google.com/generative-ai-app-builder/docs/release-notes)。 | 受阻 | 10-25 date-only 的 Search 事实无法锁定北京时间日期；当前公开目录及旧 Gemini 时段有缺。已知 Google/OpenReview 验证 Stop 保持。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[博客 p9](https://ai.meta.com/blog/?page=9)／p10、[10 月工程](https://engineering.fb.com/2024/10/)，具名 [Stack](https://pypi.org/pypi/llama-stack/0.0.46/json)／[Models](https://pypi.org/pypi/llama-models/0.0.46/json) 与 [25..26 主线](https://github.com/ogx-ai/ogx/commits/main/?since=2024-10-25&until=2024-10-26)。 | 受阻 | 实证支持精确包和同族主线，尚缺当期 FAIR Publications。已知受限模型页面不重试。 |
| SRC-QWEN | [博客 p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/) 09-19 → 11-12，定点 [72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)／[AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main) 及 [原 VL 主线](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-10-25&until=2024-10-26)。 | 受阻 | 所查目标窗口无实质项；原历史工程入口缺。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/) 09-05 → 12-10、[Janus 25..26 主线](https://github.com/deepseek-ai/Janus/commits/main/?since=2024-10-25&until=2024-10-26) 与模型历史。 | 受阻 | 所查渠道无本日核心代际或适配。研究原目录不能用当前 API 日志补齐。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog) 09-30 → 11-04 与 [作者组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 可见分段内无本日技术发布。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止整源和已识别同身份；未请求。 | 受阻 | 只在用户解除对应范围后定点重开。 |
| SRC-ZAI | [Research p1](https://www.zhipuai.cn/zh/research)／p2、[News p3](https://www.zhipuai.cn/zh/news?page=3) 09-10 → 10-28、[发布说明](https://docs.z.ai/release-notes/new-released)；CogVideo/GLM-4 10-25..26 主线和 PR 查询。 | 受阻 | 四个日期 PR 查询的打开／关闭计数为零，主线两项也为空；缺当时 Research 原目录。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[Papers](https://seed.bytedance.com/en/public_papers)，[2024 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 0/20/40，论文 19/18/10、博客 2/0/0。 | 受阻 | 只实际见 47/2、声明 52/31，未见本窗条目，未公开历史内容仍缺。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者 releases](https://github.com/PaddlePaddle/ERNIE/releases)、[平台日志](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 与 [历史分支日期截面](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2024-10-25&until=2024-10-26)。 | 受阻 | 截面无本日变动，产品近邻 10 月中旬与 10 月 28/29，缺目标日 Research 原目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[作者组织](https://github.com/XiaomiMiMo) 和 [首批论文](https://arxiv.org/abs/2505.07608v1)核身份。 | 不适用 | 登记的 MiMo 研究家族在这一天尚不存在。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)博客、[作者组织](https://github.com/MiniMax-AI)、[Agent 技术](https://agent.minimax.io/docs/techblog)，双语新闻 p8/9/10 各 6/5/0。 | 受阻 | 中文 10-23 → 10-30，无 10-26 新事件；英文目录最早可见 2025-02-09。缺该日历史技术页。 |
| SRC-ARXIV | [窗口内的原榜回放](https://web.archive.org/web/20241026030150id_/https://arxiv.org/list/cs/new) 是 Friday 25 October 的旧榜，有 411 New、52 Cross、279 Replacement；首登与 OAI 用窗口另核，[详细证据](../_sources/daily-20241027/SOURCE_EVIDENCE.md#arxiv-窗口与日期污染)。 | 已检查 | 原榜是上日、Day26 无首登。晚间 7 个精确更新字段均不产生本日项目候选。 |
| 表外：[Runway Act-One](https://runway.com/research/introducing-act-one) | 由前序具名发布对读 [官方交付日志](https://runwayml.com/changelog)。 | 已检查 | 只有初期用户逐步交付的 date-only 提示，无本窗独立技术证据。 |
| 补检：[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-25T16%3A00%3A00Z+TO+2024-10-26T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name) | `arxiv.content` 注册 0 页结果，按两 UTC 日期、25 日 16–23 小时与 26 日 00/01 小时分检精确 Updated 字段、页 2/3 停。 | 已检查 | 仅日期字段角色，不将旧 DOI 的行政时间当新技术正文。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Llama Stack 与参考模型 0.0.46](https://pypi.org/pypi/llama-stack/0.0.46/json) | 2024-10-26 | 重要修订。已发 wheel 相配的 INT4 checkpoint 加载约定与实际模板，之后具名主线的评测组合实现及补齐 adapter。不重复评分。 | 深入完成 | 仅报告 · 具名组合、包与原型资格，保现有量化、状态与评测原则 |

## 4. 证据与知识整合

### [Meta Llama Stack 与参考模型 0.0.46](https://pypi.org/pypi/llama-stack/0.0.46/json)

[Models](https://pypi.org/pypi/llama-models/0.0.46/json) wheel 10-25T20:11:12.311155Z，[Stack](https://pypi.org/pypi/llama-stack/0.0.46/json) wheel 20:11:15.581393Z，均属北京时间 10-26。两对 `.45→.46` 逐文件静态查验。Models 的 `args.py` 增 `QuantizationScheme` 和独立 `spinquant` 标志；Stack 的 [#326](https://github.com/ogx-ai/ogx/commit/c05fbf14b33289edae5fddd142f4bc3dea1d8b64) 读取模型参数的量化 scheme，在对应 INT4 模型严格加载 checkpoint 后才给满足路径条件的 FFN `w2` 接运行时 Hadamard。包装若先于严格载入会改模块路径，数学变换是否匹配仍由该权重、布局、尺寸和数值共同决定。公开 `.46` code 有该分支，不等每个资产兼容，不使用权限受限的权重核算性能。[#327](https://github.com/ogx-ai/ogx/commit/07f9bf723fdf3ae054af959df7d776f8b1653b97) 和 wheel 都把 11 个 `build.yaml` 交给包内模板解析，区分可枚举模板与供应商服务有效。

`.46` wheel 有具名 meta-reference scoring 实现及测试；[主线 #303](https://github.com/ogx-ai/ogx/commit/abdf7cddf3a61d9bccf2cfba3d0c50862be906b3) 在 20:12:39Z 落地的 `eval` provider 目录不在这个 wheel。它安排取数据、completion/chat 生成与评分，先做数据 schema 检查；在同次调用内等待执行并把结果放入进程内的作业表，取消仍未实现。生产外部输入、持久作业、失败重试和安全隔离均未证明。[Together #324](https://github.com/ogx-ai/ogx/commit/7ec79f3b9d727ed0a3673c97996213737ffaf1af) 与 [Fireworks #329](https://github.com/ogx-ai/ogx/commit/9b85d9a8417d059eb668a0ce4a2df38777c30570) 分别在轮子之后补普通 completion adapter，具体 provider 的流式和非流式处理及已有测试条件各自成立，静态阅读未运行。上一日的 scoring schema、TGI completion 与 session turns 合流已有具名记录，随新轮子分发不重评。这些工程事实不改变 Ch49 量化中的资产/旋转配套条件及 Ch66 独立评价管道的既有机制。完整命令范围与 hash 见[来源侧记](../_sources/daily-20241027/SOURCE_EVIDENCE.md#meta-精确工件与主线)。

## 5. 缺口与下一步

**本窗终态保留项。** 机构日档、具名发布时间歧义和已停源不支持正面证据、Books 或无遗漏结论。精确原件到达后只处理对应事件。

- 目标日历史官方研究目录在 §2 逐源列出。若取得确实覆盖 2024-10-26 的公开原页、按窗口可证的官方目录，或针对现保留项的精确发布记录，才定点恢复。混元整源和已知权限或验证 Stop 不请求，只有明确解除或在用户授权下提供可直接阅读原件才重开对应材料。
- [Vertex AI Search](https://cloud.google.com/generative-ai-app-builder/docs/release-notes) 10-25 的 grounding/readout 及过滤调整只有官方日级。原文中的功能需要精确同日公开工件或在北京时间窗口内的原发布时点才能另评。未将其作本窗候选。[Runway Act-One](https://runway.com/research/introducing-act-one) 原作者文已归 10-23 BJT，逐步开放日志只提供日期；没有另外可采用的算法、接口或定量差额，不因此请求重新扫描。
- 不属于本窗。`.46` 的 sdist（Stack/Models 分别 10-27T18:28:39Z、18:18:09Z）和 `.47` wheel 同落北京时间 10-28，后者还需精确识别工程内容。旧 Friday 论文实际归 10-25 BJT，非本窗新候选。本日报只用它检查窗口。

## 6. 复核

复核者：/root（非作者）
结论：通过

核三份同字节 Friday 原榜和 411/52/279 个旧位置、OAI 本窗与邻界及 DataCite 多页停止。七项窗内行政更新按旧版本、一般数值、历史出版与纯领域题目逐项核对，具名 Google 日标及运行时状态保留限制。对读两个包各自前后 wheel 实体、包时间和五个实际 PR。Models 47→47，新增 scheme 及 spinquant；Stack 259→283，11 个模板文件、6 个评分相关文件，评测 provider 路径未入 wheel，公开合入与本地命令边界确认。检查 Ch49 和 Ch66 的相关既有机制，本日报无 Books 改动。按名单抽查旧发布、目录和平台渠道，范围限本窗与项目主题。V3、3 条本地引用、173 项研究测试及新路径、索引、工作树空白检查通过。
