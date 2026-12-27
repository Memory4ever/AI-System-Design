# Daily Research — 2023-02-05

**规范：** V3
**窗口：** 2023-02-04 ～ 2023-02-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:30:00+08:00

## 1. 结论

没有确认符合范围与公开日的候选。真实 arXiv 回放的首尾都是前一日的例行公告；这与本窗的纽约时段一致，不是用 DOI 登记零条排除所有公开事件。Google 同期论文目录成功恢复，但它只有出版年；相关论文的原公开事件或尚缺的日期材料分别核对，不从机构目录的收录推首发。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 实查 1,492 条原始发布时间裁窗，0 条；产品社区操作讨论不属 Research | 已检查 | 限可见原发切片 |
| SRC-ANTHROPIC | [最近可读历史原件](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research)，可见条目最早至 02-15；非同期目录 | 受阻 | 不能作为完整 02-04 题录 |
| SRC-GOOGLE-AI | [同期 Publications JSON](https://web.archive.org/web/20230204013458/https://research.google/static/data/publications-dd98916a39a4ebf9a98874b445a9ed5935dc5b608962bec1365b9cbca1efe522.json) 15,015 条、其中 71 条标 2023 年，定点核 6 条主题题录；[DeepMind Blog 同期实体](https://web.archive.org/web/20230204003105/https://www.deepmind.com/blog) 与 Google Blog 日期见[侧记](../_sources/daily-20230205/DISCOVERY.md) | 受阻 | RepSet 日级原件未确认；稀疏论文已有窗外早稿，仅保留可能的重要修订；DeepMind Blog 不代论文目录 |
| SRC-META-AI | [FAIR 同期实体](https://web.archive.org/web/20230204111509/https://research.facebook.com/publications/) 10 张卡最近夹窗 02-01/02-07；Newsroom 有界输入零，均见[原始发现](../_sources/daily-20230205/DISCOVERY.md) | 受阻 | 出版日期与公开日不同，后继页未取回 |
| SRC-QWEN | [通义千问官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 2023-04-11 | 不适用 | 仅此项目，不外推阿里历史 |
| SRC-DEEPSEEK | 现行路线与[官方公开仓](https://api.github.com/orgs/deepseek-ai)后发，不代网站历史题录 | 受阻 | 缺同期可读目录或具名原发 |
| SRC-MOONSHOT | [公开组织](https://api.github.com/orgs/MoonshotAI) 03-28 建立；Kimi 为该后续来源路线 | 不适用 | 只关闭所列项目路线 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问 | 受阻 | 只在用户明确解除后重开 |
| SRC-ZAI | [Research 现档](https://www.zhipuai.cn/zh/research)限现有记录；[同期 GLM-130B 分支](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-03T16%3A00%3A00Z&until=2023-02-04T15%3A59%3A59Z&per_page=100) HTTP 403 限额 | 受阻 | 缺同期研究题录；分支查询不可用，不作零命中 |
| SRC-BYTEDANCE-SEED | [官方年档接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四个文章类型默认请求各一页 `total=0,has_more=false` | 已检查 | 只限当前入口回填，不外推语言/地区或历史研究全部 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)只见后期题录；[当窗仓查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-03T16%3A00%3A00Z&until=2023-02-04T15%3A59%3A59Z&per_page=100)限额 403 | 受阻 | 缺同期题录，不能据不可用接口断无研发行 |
| SRC-XIAOMI-MIMO | [首代项目正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3) 为 2025 年 4 月 | 不适用 | 不外推集团其它 AI 路线 |
| SRC-MINIMAX | [现行中英 Blog](https://www.minimax.io/blog)与[公司披露](https://ir.minimax.io/corporate-information/company-profile)确认机构在窗前已成立，但可读列不是同期研究题录 | 受阻 | 需同期来源，不把现存 GitHub 档的开始当成立或首版 |
| SRC-ARXIV | [四份原回放及历史公告日程](../_sources/daily-20230205/DISCOVERY.md#arxiv-日期边界)，同 456 条有序旧公告，页头 02-03；DataCite 注册补检 0 项 | 已检查 | 考察实际公告时段和同批旧榜，非例行活动需具名证据 |

## 3. 候选与判断

无。已查的实际公告、机构技术候选日期和排除样本见[当日记录](../_sources/daily-20230205/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有落窗候选，因此未形成支持知识采用的新命题，未写 Books。外部目录缺页与日期不确定项不被用作正面证据。

## 5. 缺口与下一步

本窗终态保留项（不支持候选、正面证据、Books 或无遗漏断言）：

- [Activation Sparsity](https://openreview.net/pdf?id=TJ2nxciYCk-) 的核心已有 [2022 年 arXiv v1](https://arxiv.org/abs/2210.06313v1)，不作为本窗首次公开的缺口。只有获取明确落窗且证明改变早稿结论的会议版事件才定点重开。[RepSet](https://www.sciencedirect.com/science/article/pii/S0306457322003508) 的目录年、DOI 创建和正式卷期不能决定最早全文可见日期；仅获正式首公开日及同版原文时重开该项。
- Anthropic、DeepMind、FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 缺同期完整研究题录或分页。恢复时须有相应原题录，或具名官方正文及可确认窗内日期；平台限额与接口空集合不互换。[已用原始入口与边界](../_sources/daily-20230205/DISCOVERY.md#机构入口与分层排除)给出定点停处。腾讯混元保持暂停，必须由用户解除。
- 非例行 arXiv 没有具名落窗线索；如果后来有候选或修订，限补对应的直接日公告、可裁日期的确版原件或有效联合约束，不靠旧榜、提交戳或快照日期归位。

## 6. 复核

复核者：Laplace（本日非作者）

结论：通过

[整日独立回执](../_sources/daily-20230205/FINAL_INDEPENDENT.md)复算原榜和窗口，抽核机构返回及具名排除，确认完成补正；零确认候选、无 Books 修改，外部保留项不计为已覆盖。
