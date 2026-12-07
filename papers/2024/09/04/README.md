# Daily Research — 2024-09-04

**规范：** V3
**窗口：** 2024-09-03 ～ 2024-09-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:52:54+08:00

## 1. 结论

Gemini 1.5 Flash 的受控生成扩展到 Vertex AI。09-03 的厂商原文与平台发布日志都支持这项渠道兼容变化。此前 Gemini API 与 AI Studio 的同族上线已经记在 09-01 日报，此处只审新增渠道与支持边界。语法约束、业务验证和工具授权的分工已由现有 Books 承载。

当窗保留一个家族的一次独立发布事件，证据及 Books 判断已通过复核。arXiv 当地 Labor Day 跳过一批公告，合并后的公告在北京时间 09-04。部分机构历史日级目录与 Kimi 搜索上线原文仍有外部保留，详见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 当前精选及 [API changelog](https://developers.openai.com/api/docs/changelog) 2024 年 08-29 Assistants File Search→09-12 o1。 | 受阻 | API 可见连续段未见当窗条。09-04 News 历史回放返回 429，已停。精选无法补齐研究日历。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [09-03 Salesforce](https://www.anthropic.com/news/salesforce-partnership) 原文，前后的 08-27 Artifacts、09-04 Enterprise 只定位日期。Salesforce 正文说明 Summer ’24 已接入 Claude 3/Bedrock，属于现有集成的合作披露。 | 受阻 | 09-05 News 历史回放本轮返回 429，已停。具名当窗项已关闭，Research 历史全量未确认。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 选编日期跨 08-21→09-07。[Google Research 年筛](https://research.google/pubs/?category=2024) 有 730 条、49 页，卡片缺公开日口径。[09-03 技术原文](https://developers.googleblog.com/en/mastering-controlled-generation-with-gemini-15-schema-adherence/) 和 Vertex 发布日志证实一项渠道扩展。 | 受阻 | 正向发布材料可读。Google Research 年度条目和 DeepMind 选编无法替代当窗研究记录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 当前精选；[AI Blog p10](https://ai.meta.com/blog/?page=10) 跨 08-28 Infosys、08-29 下载量→09-18 Together。 | 受阻 | Blog 实读段无当窗条。原研究页只呈精选，完整研究发表日级段待恢复。 |
| SRC-QWEN | [官方博客 p6](https://qwenlm.github.io/page/6/) 跨 08-29 Qwen2-VL→09-19 Qwen2.5。当窗无博客行。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 和 [API 更新](https://api-docs.deepseek.com/updates/) 历史段 08-02 磁盘缓存→09-05 V2.5。没有 09-03 记录。 | 已检查 | 无。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 跨 08-07 缓存降价→09-02 Unreal5→2025-02-17 Kimi Latest。[MoonshotAI](https://github.com/MoonshotAI) 现代项目索引。[2024 年 9 月更新](https://platform.moonshot.cn/docs/changelog) 列上线联网搜索，日期只到月。 | 受阻 | 对应一方发布入口遇到环境验证。只保留精确上线日及当时接口原件的待核范围。 |
| SRC-TENCENT-HUNYUAN | 按用户全源停止，已识别同身份也未请求。 | 受阻 | 用户明确恢复且原入口可读后才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 精选、[日期 News p3](https://www.zhipuai.cn/zh/news?page=3) 可见 08-19 合作→09-10 同批及 09-12 后续；[发布说明](https://docs.z.ai/release-notes/new-released) 最早可见 2025-09-30，[GitHub](https://github.com/zai-org) 现代索引。 | 受阻 | 新闻可见段无 09-03 条。2024 Research 当日目录或等效版本历史未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[组织](https://github.com/ByteDance-Seed)。2024 英文论文 UI 年筛 47/52，唯 09-03 显示项 `2409.01960v1` 为天体测量。Blog 2024 仅可见 10-11、12-12。 | 受阻 | 还有 5 个计数字段对应的论文行未返回。Blog 总数字段也不等可见正文数。 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/) 现代条目和 [Releases](https://github.com/PaddlePaddle/ERNIE/releases) 无 release 工件。百度智能云本日两项分别为 H5 活体检测认证、县域交通落地，均无 ERNIE 机制增量。 | 受阻 | 2024 年 ERNIE 技术博客的当日日期段未恢复。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://mimo.xiaomi.com/) 与 [首代作者仓库](https://github.com/XiaomiMiMo/MiMo) 定位首代公开 MiMo-7B 资料在 2025 年。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)、[Agent blog](https://agent.minimax.io/docs/techblog)；已核 [Video-01](https://www.minimax.io/news/video-01) 08-31 作者原告，不以 09-03 媒体跟报重列。 | 受阻 | 注册目录已换代，实际显示段没有覆盖 2024-09-03。没有更晚同族的重要修订原件。 |
| SRC-ARXIV | [2024 原节日公告](https://blog.arxiv.org/2024/08/29/attention-authors-temporary-changes-to-announcement-schedule-due-to-labor-day-holiday/) 明确 09-02 ET 无公告。09-03 20:00 ET 合并批为 09-04 BJT，已读回[相邻实际原榜](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new)及精确身份、注册对照。 | 已检查 | 目标日分类回放定位返回 503，提交查询返回 403。官方调整、相邻榜单与登记对照支持本窗无常规公告。 |
| SRC-OPENREVIEW | 本窗没有候选需要额外会议或评审材料。既有停止身份未访问。 | 未触发 | 无本窗新请求。 |

未触发其他按需来源。定点表外 Luma 原作者公告的实际 BJT 日期在窗外，已记录于 §5。[完整来源记录](../_sources/daily-20240904/SOURCE_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemini 1.5 Flash 在 Vertex AI 支持受控生成](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 2024-09-03 | 同一 Flash schema 能力的重要修订事件，新增 Vertex AI 请求配置渠道，改变该渠道迁移兼容条件。沿用已有家族，不重复评分。 | 深入完成 | 已有覆盖 `AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema) |

## 4. 证据与知识整合

### [Gemini 1.5 Flash 在 Vertex AI 支持受控生成](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)

[08-31 Gemini API / AI Studio 原事件](../01/README.md#4-证据与知识整合)证明 Flash 在开发者 API 及 AI Studio 可接受模型配置里的 JSON schema。Vertex AI 发布说明另在 09-03 记载 `gemini-1.5-flash` 可使用 controlled generation。同日 [Gemini 与 DeepMind 作者详解](https://developers.googleblog.com/en/mastering-controlled-generation-with-gemini-15-schema-adherence/) 的 `datePublished` 为 2024-09-03，示例用 Vertex SDK 的 `response_mime_type` 契约和 `response_schema` 声明数组、对象、必填字段及枚举类型，并给出一次实际调用示例。示例明确使用 `gemini-1.5-pro-001`，因此支持接口用法，Flash 可用性仍以独立发布日志为准。对于原来只在其他渠道可用的 Flash 请求，可以在 Vertex 的指定版本里声明同类输出结构。Vertex 后到 GA 是 09-24 版本角色，不能提前附给 09-03。

作者将 schema 说明为基于 OpenAPI 3.0 的定义，并交代 Flash 与原有 Pro 支持。这个兼容变化没有给出完整的可用 schema 子集、安全效果或语义准确率。`text/x.enum` 早在 Vertex 08-26 已列为纯文本枚举通道；09-03 示例的 schema enum 字段不能把该通道重记为当日首发。作者另说明 Gemini 1.5 使用函数调用 `ANY` 时自动启用受控生成，04-09 已公开函数输出模式，09-03 没有给出该自动约束分支的初次上线日。此条用作产品语义说明，不纳入独立新增事件。[04-09 既有模式](https://developers.googleblog.com/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)

作者提及低延迟，但未披露测量条件、样本、对照、p95 或模型内代价。示例资料仅证明作者展示的接口行为。厂商引用的[受约束解码论文](https://arxiv.org/abs/2407.08103v1)早在 7 月出现，不能仅据引用把通用语法族、tokenization 处理或复杂度结果赋给此模型的 Vertex 实现。`AGENT-PROMPT` [Ch74 §Instruction、Example 与 Schema](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema)已解释约束生成缩小输出空间，并要求在模型外解析、schema 验证、语义和业务验证。迁移的渠道信息保留于日报，章节无需改写。

## 5. 缺口与下一步

以下为本窗终态保留项。它们不支持正面证据、Books、无遗漏断言或性能与安全结论。

- **机构历史日级目录。** OpenAI 和 Anthropic 新闻回放各遇 429，停止。Google Research 年筛无日级公开口径，Meta、智谱、ERNIE、MiniMax 所见研究入口为精选、后到列表或缺历史工件。Seed 年筛论文返回 47 行、总数字段 52，博客只返回 2 条 2024 日期。若取得对应来源 2024-09-03 官方日期段、官方一期存档或具名原始工件，只重开 §2 对应行和 [来源细目](../_sources/daily-20240904/SOURCE_NOTES.md#机构来源核查细目)。已读可见材料据实际范围处置。
- **Kimi 平台 `$web_search`。** [官方月度条](https://platform.moonshot.cn/docs/changelog)给 2024 年 9 月，指向的 [一方历史介绍](https://mp.weixin.qq.com/s/BWVAAvqnGum3iIg93pJhuA)返回网站环境验证后已停止，旧手册现在跳新文档。后到当期媒体提到 09-12 厂商短信只作旁证，未据此断言哪天向用户首次公开。需要原发布日期及当时可核的接口文档或一方可用公告，只重开此上线事件，保留本日报日期筛选。
- **用户停止。** 腾讯混元全源、同身份和已有 OpenReview 停止身份均无请求。仅在用户明确恢复且原入口可读时定点重开。

窗外线索不影响本窗：[Luma Dream Machine 1.6 Camera Motion](https://x.com/LumaLabsAI/status/1831027696870269188) 原站 `2024-09-03T17:53:16Z` 是北京时间 09-04 01:53:16，可由 09-05 日报按自身窗口判断其文生和图生视频摄像头输入的价值。

## 6. 复核

复核者：`/root`（非作者）

结论：通过

核对 14 个登记日源的入口和停点及 OpenReview 停止范围。直接读取节日公告原件，检查相邻 `cs/new` 的 947 / 153 / 580 三栏及当窗/相邻 DOI 正控。对唯一候选核对 Gemini API、Vertex 09-03、09-24 GA、08-26 enum、作者示例所用的 Pro 型号及 Ch74 现有论证。核对主要原件响应的 SHA-256。

分层复查 7 个排除或窗外样本，分别为 Anthropic Salesforce、Seed 的 `2409.01960v1`、千帆交通落地与 H5 认证、MiniMax Video-01 跟报、Luma Camera Motion 及 Kimi 文件前端。未扩大到全年目录或已停止身份。外部原件缺失点已隔离在 §5，本窗无剩余可执行事项。V3、Markdown 内链及工作区与暂存区 `git diff --check` 通过。
