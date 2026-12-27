# Daily Research — 2023-03-19

**规范：** V3
**窗口：** 2023-03-18 ～ 2023-03-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:40:21+08:00

## 1. 结论

本窗未确认达到贡献及日期门槛的候选。arXiv 名义周末窗口无例行公告，历史实际回放仍显示上一批。Google Vid2Seq 是已公开机制及已有工件的作者解说，不作为新发布。机构题录缺口独立隔离，不视作覆盖通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项按原发布日期裁本窗 0 | 已检查 | 限该 RSS 可读切片 |
| SRC-ANTHROPIC | [Research 近邻](https://web.archive.org/web/20230316032318/https://www.anthropic.com/research)不在窗；[Claude 官方原发](https://www.anthropic.com/news/introducing-claude) 03-14 域界核查 | 受阻 | 缺可读窗内研究目录，不用原发样本代表全档 |
| SRC-GOOGLE-AI | [Atom 定窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-17T16%3A00%3A00Z&published-max=2023-03-18T16%3A00%3A00Z&max-results=50)：Vid2Seq 博文一项，首稿与代码在此前确认；本窗没有确认独立新工件；Pubs/DeepMind 未获同窗题录 | 受阻 | 原 Blog 切片已查；需同期 Pubs 或 DeepMind 正文题录 |
| SRC-META-AI | [Newsroom 精确查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-17T16%3A00%3A00Z&before=2023-03-18T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)返空；[FAIR 最近定位](https://web.archive.org/web/20230316222522/https://research.facebook.com/publications/)窗外且回放失败 | 受阻 | Newsroom 不代 FAIR 研究目录 |
| SRC-QWEN | [通义千问官方公开](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 | 不适用 | 仅目标路线 |
| SRC-DEEPSEEK | [现仓组织](https://api.github.com/orgs/deepseek-ai)后建，缺当窗官网原始研究材料 | 受阻 | 不能以仓日期代官网历史 |
| SRC-MOONSHOT | [Kimi 项目公开组织](https://api.github.com/orgs/MoonshotAI)03-28 建立，晚于本窗 | 不适用 | 不推断作者更早路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停、未查 | 受阻 | 仅用户解除后恢复 |
| SRC-ZAI | [历史 ChatGLM-6B](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-17T16%3A00%3A00Z&until=2023-03-18T15%3A59%3A59.999Z&per_page=100)和 GLM-130B 精确窗各 HTTP 403 限额；现 Research 不等同期记录 | 受阻 | 需有当窗历史原件的具名版本或原公告 |
| SRC-BYTEDANCE-SEED | [公开英语论文目录](https://seed.bytedance.com/en/public_papers)返回 11 条 2023 切片，空窗夹在 02-20 与 05-25 之间 | 已检查 | 仅相关接口现可见标签 |
| SRC-BAIDU-ERNIE | [ERNIE develop 精确窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-03-17T16%3A00%3A00Z&until=2023-03-18T15%3A59%3A59.999Z&per_page=100)实返 403 限额；现技术页非同期 | 受阻 | 需同期版本/正文，不绕限额 |
| SRC-XIAOMI-MIMO | [官方发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)，首代 MiMo 为 2025 年 4 月 | 不适用 | 只限 MiMo |
| SRC-MINIMAX | [当前中文 Blog](https://www.minimaxi.com/blog)及项目沿革只用于入口定位 | 受阻 | 无同期研究题录或确认日期的具名稿 |
| SRC-ARXIV | [实际旧榜](https://web.archive.org/web/20230318190753id_/https://arxiv.org/list/cs/new)仍标 Fri 17 Mar；DataCite 窗内 0、历史日历无例行批 | 已检查 | 不据旧榜、登记或快照消灭非例行机会 |

## 3. 候选与判断

无。逐源检查及分层排除见[发现记录](../_sources/daily-20230319/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无确认落窗候选，不更改 Books。没有把外部缺口或无候选作为新的正面证据。

## 5. 缺口与下一步

本窗终态保留项（不支持候选、正面证据、Books 或无遗漏断言）：

- Anthropic、Google Publications、DeepMind、FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 在[当窗记录](../_sources/daily-20230319/DISCOVERY.md#机构入口)标明缺哪段、实际失败方式。取得同期带日期的原始目录，或带窗内可验证日期与同版正文的具名事件后，只重开相应来源。暂停的 Hunyuan 须用户恢复。
- arXiv 只确立本窗没有例行批；若后来有具名非例行事件和直接日公告、版本归属或有效联合日期证据，才定点重开，不搬移其它日期。

## 6. 复核

复核者：Schrodinger（本日报非作者）

结论：通过

[独立终审记录](../_sources/daily-20230319/FINAL_INDEPENDENT.md)实核本窗、arXiv 周末实际原榜边界、各机构有效切片、影响性排除及终态保留项。无确认候选，未改 Books。V3 结构检查通过，不替代以上独立语义复核。
