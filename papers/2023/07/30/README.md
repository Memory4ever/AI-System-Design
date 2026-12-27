# Daily Research — 2023-07-30

**规范：** V3
**窗口：** 2023-07-29 ～ 2023-07-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T21:00:31+08:00

## 1. 结论

本窗确认候选 0，另有 Together 32K 首次公开日未能定界，单列保留而非记作已查无发布。arXiv 窗内所取各组均为 07-28 旧榜；美东周日晚的下一榜在窗外。Google 的 RT-2 原始发文早于本窗，arXiv 提交又不等于本窗公开。机构覆盖边界及具名日期缺口已独立复核；没有采用新的 Books 证据或改书。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 原页](https://web.archive.org/web/20230729130630/https://openai.com/research)实际 20 个选编链接；[官方 RSS](https://openai.com/news/rss.xml)1,481 条按本窗裁切为零。 | 已检查 | 限 RSS 与该时点选编，不代表历史全站。 |
| SRC-ANTHROPIC | Research、News 同窗精确 CDX 均空；实取[旧官方 News 原件](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)，`publishedOn` 邻接 07-26 与 08-08。 | 受阻 | 后建 News 不能代替同期可按日裁切的 Research。 |
| SRC-GOOGLE-AI | [Research 七月月档](https://research.google/blog/2023/07/)9 卡、分页同序；[DeepMind 历史新闻段](https://deepmind.google/blog/page/11/)具名 RT-2，原始发文的 UTC 元数据落在北京 07-28；见侧车的作者稿/公告分离。 | 受阻 | 两家 Publications 同窗精确 CDX 空；需可日裁书目或确日作者事件。AI for Science 与受限方向不扩读。 |
| SRC-META-AI | [FAIR 同窗首份](https://web.archive.org/web/20230728231552/https://research.facebook.com/)及后两份的六卡同序，其中多角色动画是已有作者稿；相关表示学习出版卡的作者稿也早于本窗。 | 受阻 | FAIR Publications 与旧/现 AI Research 的同窗精确 CDX 空；实际选编不代表逐日书目。 |
| SRC-QWEN | 官方 Blog 同窗精确 CDX 空；Qwen 与 Qwen-VL 的 main 日期过滤均为零。 | 受阻 | 仅官方精确键及这两个分支；需同期官方目录或作者具日原件。 |
| SRC-DEEPSEEK | DeepSeek 官方 Research 同窗精确 CDX 空，DeepSeek-Coder main 日期过滤为零。 | 受阻 | 仓库切片不能证明机构历史全集，需当期官方记录。 |
| SRC-MOONSHOT | Kimi 平台 Blog 同窗精确 CDX 空；`.github` main 与作者站 master 日期过滤为零。 | 受阻 | 两个分支不是官方发布目录，需同期技术原件。 |
| SRC-TENCENT-HUNYUAN | 暂停，未查主或备入口。 | 受阻 | 仅获用户授权后恢复。 |
| SRC-ZAI | Research、发布说明同窗精确 CDX 空；ChatGLM、ChatGLM2 main 日期过滤均为零。 | 受阻 | 需同期 Research 原目录或有日期锚的技术发布。 |
| SRC-BYTEDANCE-SEED | 当前英文 2023 论文 API 实取两页 10+1，以北京日期最近为 06-13、08-28；当前中英 Blog API 的年筛均为空。 | 受阻 | 两个历史同窗入口重试 TLS 失败；现行回填索引不代替历史发布。 |
| SRC-BAIDU-ERNIE | ERNIE 中文技术博客同窗 CDX 重试 TLS；作者仓 `main` 与 `develop` 的有界日期过滤都为空。 | 受阻 | 当前官网不是 2023 日档；重开需同期博客、作者技术报告或确日制品。 |
| SRC-XIAOMI-MIMO | [发行人报告第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确首个开放 MiMo 推理模型在 2025-04。 | 不适用 | 只限 MiMo 这条模型线。 |
| SRC-MINIMAX | 英、中、Agent 技术博客同窗 CDX 重试 TLS；MiniMax-01 main 日期过滤为零，[发行人表](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)只有月份级主要事件。 | 受阻 | 缺同期可日裁技术公告；失败、仓空和里程碑间隙都不是发布为零。 |
| SRC-ARXIV | [实际前后榜及 DOI 补检](../_sources/daily-20230730/DISCOVERY.md#同期公告和补检)：86 个索引、三个摘要；窗内代表均为 07-28 旧榜，273/48/169；窗后 07-31 新榜 224/34/152。`arxiv.content` 同窗登记补检为零。 | 已检查 | 限正常公告、实际存档与指定发行方。捕获钟、名义公告和单篇版本字段不可互代。 |
| 表外：[Together AI](https://www.together.ai/blog/llama-2-7b-32k) | 作者文章只给 07-28 日期；实取模型仓两版制品树、卡片差异和本窗最早已查社区讨论。 | 受阻 | 只证相同模型仓在窗内已可见，不证首次向公众开放的北京时间日期；确切恢复条件见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无确定本窗候选；Together 32K 的可能技术发布仅留 §5，不以日期缺失代作已排除贡献。

## 4. 证据与知识整合

行动后判断：旧批 New/Cross/Replace 与窗后换榜都不进本窗贡献队列。RT-2 是相关技术线但其作者发布在窗前；FAIR 精选不按捕获日重算。Together 的确版树差异只涉及模型卡许可标签，不是新权重、配置或运行实现；更早已公开到什么程度仍未确证。报告不采用其模型能力、速度或许可法律结论，也不因这项线索修改 Books。[边界和具名排除](../_sources/daily-20230730/DISCOVERY.md#机构证据和具名判断)可独立回读。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** [Together 32K](https://www.together.ai/blog/llama-2-7b-32k)需要同一公开制品的带时区作者发布记录、可验证的作者发布日志，或能把首次已公开约束到同一北京自然日的原时证据；只重开其发布事件及本窗准入。§2 其余历史目录缺口只在取得对应同期具日原件时重开相关行。暂停源不恢复。

窗外：RT-2 作者原始发文为北京时间 07-28；其 arXiv v1 的公告是另一个事件，见侧车日期上下界。07-31 的新榜也属于窗外，均不改其它日期或继续扩窗。

## 6. 复核

复核者：主协调（非本日作者）
结论：通过

[独立回执](../_sources/daily-20230730/INDEPENDENT_REVIEW.md)实际复算三个捕获组、窗口端点及窗后新榜，分层复看机构目录、分支原始状态及出版/制品留存，并核 RT-2 窗外、Meta 老稿去重和 Together 卡片不属技术新版本。未逐项查窗外旧榜，也不把仍无法恢复的材料当零命中。V3 校验随验收执行。
