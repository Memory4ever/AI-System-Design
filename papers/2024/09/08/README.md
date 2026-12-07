# Daily Research — 2024-09-08

**规范：** V3
**窗口：** 2024-09-07 ～ 2024-09-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:14:40+08:00

## 1. 结论

北京时间 09-07 没有新的 arXiv 普通公告轮次。两份有效的当日回放仍给出前一日 318 新稿、42 跨投、205 替换，565 个带编号条目与窗口开始前已可见的原榜一致。DataCite 当窗 352 个注册 DOI 中，落在本项目所查分类的 108 个均在此前公告，说明这批登记时间不能作为首次公开日。

本窗没有通过贡献筛选的新家族。GLM-4 #550 合入主干确认旧自备视觉 YAML 的配置兼容边界，该脚本和示例变更已随前一日公开 PR 出现。OpenAI Python 1.44.0 重组 SDK 类型，现有证据限于 SDK。两项都没有更改 Books。外滩大会 KAG 公开演讲的现有证据限于会程和共同主办方署名摘要。较晚预印本和代码另有公开日期。历史目录和原件限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [09-04 新闻原站回放](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)与[官方 API 变更日志](https://developers.openai.com/api/docs/changelog)，08-29 Assistants File Search 到 09-12 o1；在 SDK 1.43.1、1.44.0、1.44.1 的邻接发布中定位 [1.44.0](https://github.com/openai/openai-python/releases/tag/v1.44.0)。 | 已检查 | 1.44.0 为本窗 SDK 工件，未见相应服务器改动的原始公告；同期 Research 精选之外不宣称全量覆盖。 |
| SRC-ANTHROPIC | [09-05 News 回放](https://web.archive.org/web/20240905025012id_/https://www.anthropic.com/news)与同机构原件，09-04 [Claude Enterprise](https://www.anthropic.com/news/claude-for-enterprise)至 09-10 [Workspaces](https://www.anthropic.com/news/workspaces)，并查 Python SDK 历史上传。 | 已检查 | 可见发布和 SDK 窗内无新条目。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[博客第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 2024 年筛](https://research.google/pubs/?category=2024)与 [Gemini API 日志](https://aistudio.google.com/docs/changelog)。09-07 具名 [Causal Multibaker Maps](https://deepmind.google/research/publications/98247/)是基础物理模型。 | 受阻 | Research 年筛检查可见条目，730 项、49 页不按日排序，缺可定位目标日的目录。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)为精选；[AI 博客第 10 页](https://ai.meta.com/blog/?page=10)可见 08 月末至 09-18。定点区分 Llama 3.1 开放工件和资助/采用公告。 | 受阻 | 旧 Research 完整论文目录不可复原，09-01 精选回放本次 429，已有原始可见精选不能补足日级目录。 |
| SRC-QWEN | [官方博客第 6 页](https://qwenlm.github.io/page/6/)的 [08-29 Qwen2-VL](https://qwenlm.github.io/blog/qwen2-vl/)至 09-19；同项目[官方主干时间切片](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-06&until=2024-09-09)原嵌入时间是 09-06 的 MTVQA/授权/容器与 09-09 的说明更新。 | 已检查 | 主干切片未显示当窗条目；不推断全部分支。 |
| SRC-DEEPSEEK | [V2.5 官方首次公告](https://www.deepseek.com/en/news/deepseek-v2-5/)和 [作者模型卡提交历史](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commits/main)，定位 09-05 权重、09-06 tokenizer/README、后继 10-08 元数据。 | 已检查 | 可见同家族发布均在窗外；代码 API 403，主干日期切片未显示 09-07 条目，不扩张到全部分支。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)原目录的 09-02 Unreal 接入后继条目进入 2025，[API 变更日志](https://platform.kimi.com/blog/posts/changelog)可见 08-28 至 09-30 时间段；查[官方组织](https://github.com/MoonshotAI)及具名 Mooncake 日切查询。 | 已检查 | 平台可见范围未见当窗发布。代码 API 403，Mooncake 查 main 返回 404，不以组织首页代仓库历史。 |
| SRC-TENCENT-HUNYUAN | 按既有整源停止，本次未访问官方入口、已知同身份材料或替代发现。 | 受阻 | 保持停止，恢复须明确授权与正常可访问的原材料。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[现有 API 发布说明](https://docs.z.ai/release-notes/new-released)；[GLM‑4 #550](https://github.com/zai-org/GLM-4/pull/550#event-14164959956)主干公开时间锁定；[CogVideoX 主干](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-06&until=2024-09-09)下一具名变更 09-08 转权重。 | 受阻 | GLM 具名 PR 已核，Research 和发布说明的旧论文/产品目录仍不能逐日恢复。 |
| SRC-BYTEDANCE-SEED | [官方 2024 论文](https://seed.bytedance.com/en/public_papers)按 UI 原接口、US 地区页标 0/20/40 实 19/18/10 项，09-03 范围外到 09-13 Seed-Music；2024 Blog 页 1 仅 10-11、12-12，页 2 无条目。 | 受阻 | 论文可见 47/52、博客 2/31，缺失记录无日期和主题。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)现有截面与 [ERNIE 主干切片](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-06&until=2024-09-09)，后者相关三日无可见提交。 | 受阻 | 技术博客所见截面不覆盖 2024 年目标日，留同期目录缺口。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)和[首份 MiMo 技术稿](https://arxiv.org/abs/2505.07608v1)的公开年代均从 2025 年起。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文新闻 API 第 9 页](https://www.minimax.io/api/news?page=9&locale=en)、[中文第 9 页](https://www.minimax.cn/api/news?page=9&locale=zh)，第 10 页双语均空。核 [08-31 Video-01](https://www.minimax.io/news/video-01)、[伙伴日](https://www.minimax.io/news/3-billion-interactions)和[现行视频 API](https://www.minimax.io/news/video-generation-api)。 | 受阻 | 两语本接口的可见列表止于 2025-02、2024-10，只有具名早期回顾；不能用当前 API 页面迁移日期推 09-07 首次可用。 |
| SRC-ARXIV | [当年公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)、[09-07 回放一](https://web.archive.org/web/20240907075656id_/https://arxiv.org/list/cs/new)、[回放二](https://web.archive.org/web/20240907143912id_/https://arxiv.org/list/cs/new)、[09-06 窗口前原榜](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new)和[09-09 后继](https://web.archive.org/web/20240909111215id_/https://arxiv.org/list/cs/new)。全读 DataCite 目标注册切片四非空页和一空页，逐 ID 核项目分类交集。 | 已检查 | 当窗无新常规公告；108 个相关分类注册均为早榜既有事件。具体切片和日期依据见[原始筛选](../_sources/daily-20240908/SOURCE_EVIDENCE.md)。 |
| 表外：[Groq 官方旧变更日志](https://console.groq.com/docs/legacy-changelog#september-3-2024) | 从 09-07 新闻传述定点核 LLaVA v1.5 的 GroqCloud 预览，官方原日志是 09-03。 | 已检查 | 窗外，不重看已公开底座。 |
| 表外：[2024 外滩大会官方手册](https://static.inclusionconf.com/static/images/sc.pdf) | 用官方手册区分 09-05 大模型论坛与 09-07 C6 图计算论坛，定点核 KAG 演讲和闭幕回顾。 | 受阻 | KAG 原 PPT/视频未取得。共同主办方署名整理已有可见发布，但原文回链出现验证码，停止。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。

## 4. 证据与知识整合

无新家族需做 Books 判断。GLM-4 主干合入的时间、静态配置兼容性、SDK 类型及其他具名排除见[原始筛选记录](../_sources/daily-20240908/SOURCE_EVIDENCE.md#glm-4-精确实现与同族边界)。原 PR 的机制证据归 [09-07 日报](../07/README.md)。

## 5. 缺口与下一步

**本窗终态保留项。** 以下材料不用于正面证据、Books 或无遗漏断言。

- **历史论文目录。** Google Research 年筛缺日级字段；FAIR 精选不等于完整论文目录；Z.ai 现行 Research/发布日志不回到本窗。恢复接受机构同期可读目录、具名发布/原实现和可确认日期的证据组合，只重开该范围，不用这些目录缺口支持零候选或 Books 判断。
- **Seed 和 ERNIE。** Seed 论文计数差五项且博客旧条目不全，ERNIE 可见技术博客断代。接受 Seed 完整年份游标或对应官方原件、ERNIE 具备标题及日期的同期技术目录或具名原件，恢复对应条目。
- **MiniMax Video-01 的历史 API。** 08-31 基本产品发布已有原件，现行迁移后的 API 日期缺同期可用快照。若取得原 SDK、公开接入正文或可辨日期的工件，定点核接口首可用日期及和 08-31 产品发布的关系。不将它作为 09-07 事件。
- **外滩大会 KAG。** 官方手册和共同主办方 09-12 署名整理可确定 09-07 论坛中梁磊介绍 KAG，会议证据可保留讲题与宣讲；缺同日演讲 PPT、可读录像原件或讲者确认的同步稿，现有整理不能独立重建执行条件和对照。现知原文回链出现验证码，已停止；只在责任方提供无挑战的授权同期原件时重开当日演讲。后到 arXiv 预印本与仓库另核公开归属及差额，不用于本窗准入或 Books。
- **混元整源及已经明确停止的同身份 OpenReview。** 保留既有停止，不继续尝试。只可在得到明确授权/必要的同等官方原件后按其条件恢复。

## 6. 复核

复核者：`/root`（非报告作者）

结论：通过

从回放原件复算 565 个带锚点身份顺序，两份目标窗回放与窗口前一致。复算 352 个注册、项目所查分类 108 个全在早榜，分层核对迟到注册、跨分类物理项、产品旧日期、SDK 类型变更、会议证据角色和机构目录的实际停止边界。定点复核 GLM 公开 PR 文件、主干时间、冻结字段和两版 YAML，纠正合并事件误入候选的问题。无 Books 改动。

V3 单报校验、Markdown 本地路径与锚点检查、42 项窗口测试和 whitespace 检查均通过。
