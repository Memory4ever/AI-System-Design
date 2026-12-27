# Daily Research — 2023-05-15

**规范：** V3
**窗口：** 2023-05-14 ～ 2023-05-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:56:28+08:00

## 1. 结论

当窗确认一项维护文档变更：ChatGLM-6B-INT4-QE 的 GitHub README 同步更早已见于 04-11 版 Hugging Face 作者卡的停维状态与普通 INT4 替代入口。独立复核确认它不是当日新停维或兼容变更，关闭该候选提议。北京周日实际 arXiv 快照仍是周五旧榜；本窗无新候选，不写 Books，不从检索结果推出无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 条按 `pubDate` 换算北京 05-14 无条目；补检只见社区用户讨论旧 ReAct、文本转 SQL 等，非官方首次公开研究。 | 已检查 | RSS 不覆盖全部产品与合作公告；未凭社区帖子记录模型/接口变化。 |
| SRC-ANTHROPIC | [Alignment Science](https://alignment.anthropic.com/) 无五月范围；[同期前邻 100K](https://www.anthropic.com/news/100k-context-windows) 标 May 11，现有官方发布检索未恢复 Beijing 05-14 原件。 | 受阻 | 需要 News/Research 的本窗历史目录或可归属日的作者原文。 |
| SRC-GOOGLE-AI | [Research Blog Atom 当窗](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-13T16:00:00Z&published-max=2023-05-14T16:00:00Z&max-results=50) 零 `entry`、无续页；博客入口已查。 | 受阻 | [同期 Publications](https://research.google/pubs/) 和 [DeepMind Research](https://deepmind.google/research/) 没有恢复到本日可裁目录。 |
| SRC-META-AI | [旧 Research 首页同期捕获](https://web.archive.org/web/20230514004706id_/https://ai.facebook.com/research/) 重试 HTTP 200，解压读到 6 项 Curated publications，含 LLaMA、NLLB 等，不是时间序列表。 | 受阻 | 本日只恢复该时点的精选，需日期索引或同期具名论文、发布原文定点补开。 |
| SRC-QWEN | [04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 证明已有公开产品，8 月建开源仓不能否定 5 月来源。 | 受阻 | 未获得本日模型训练、推理或技报的精确原件。 |
| SRC-DEEPSEEK | [官方研究组织](https://api.github.com/orgs/deepseek-ai) 2023-10-18 创建，所列公开研究入口晚于本窗。 | 不适用 | 无。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 当前可见目录不能回到本窗；限定日期和长上下文/Agent 的定点检索无具名同期原件。 | 受阻 | Moonshot 组织先于该日，不能把今平台目录的起点替代历史。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不通过替代路径恢复。 | 受阻 | 只有用户解除暂停才定点补检。 |
| SRC-ZAI | [ChatGLM-6B PR #1015](https://github.com/zai-org/ChatGLM-6B/pull/1015) 原件窗口内；与 [作者卡 04-11 确版](https://huggingface.co/zai-org/chatglm-6b-int4-qe/commit/3946e1ba23fd9663e6bc7415b2f07f8122823a46) 对照确认为状态文档同步，不入选。 | 受阻 | 已复核 PR 与模型维护状态；不是同期研究论文目录完整恢复。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客分别按 US/CN 得 `11/0/0/0`，无续页；按 `PublishDate` 本日无条目。 | 已检查 | 限现存年档，不等同期历史全集。 |
| SRC-BAIDU-ERNIE | [官方仓本 UTC 窗提交 API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-13T16:00:00Z&until=2023-05-14T15:59:59Z&per_page=100) 此次取得空数组；无当窗具名发布。 | 受阻 | 默认分支提交不代表全站或所有公开版本；待同期技术公告。 |
| SRC-XIAOMI-MIMO | [XiaomiMiMo 官方组织](https://api.github.com/orgs/XiaomiMiMo) 创建于 2025-04-19，所列模型/技术报告不适用。 | 不适用 | 无。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog) 当日与文本/多模态模型的定点查询未恢复 2023-05-14 技术正文。 | 受阻 | 同期原页、技术发布记录或有日期的完整索引。 |
| SRC-ARXIV | [当窗 01:21:56 UTC 原始快照](https://web.archive.org/web/20230514012156id_/https://arxiv.org/list/cs/new) 重试 HTTP 200；New/Cross/Replace 实际仍标 `Fri, 12 May 23`。核对[常规日程](https://info.arxiv.org/help/availability.html)及[当窗 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-13T16%3A00%3A00Z+TO+2023-05-14T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)一页零条。 | 已检查 | 只是本窗常规公告和同期快照；不从零登记或单次快照断言没有任何特殊公告。 |

日级端点与实际错误见[来源记录](../_sources/daily-20230515/SOURCES.md)。本窗未见有据可查的注册表按需触发；不查 Weekly 来源。

## 3. 候选与判断

无通过准入的新增家族。[INT4-QE 文档同步](../_sources/daily-20230515/SOURCES.md#chatglm-6b-int4-qe状态早于本窗) 已通过独立排除复核，不将旧状态写成本窗新约束。论坛引用不是 OpenAI 原始发布，不列候选或更改此前的 ReAct 归属；受阻部分不计零命中。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

目前未分配 Books 写入。INT4-QE 与 INT4 是不同产物条目；停维声明、能否下载与兼容验证是不同维度，不能从一行文档判断普通 INT4、量化整类或已部署 runtime 的状态。

## 5. 缺口与下一步

- 本窗终态保留：§2 目录缺口及 QE 确切首次公众可见时点不用于正面证据、Books 或无遗漏断言。出现可裁的官方档案、本窗具名版本，或同日新的支持期、兼容性或实际访问变更时定点重开；不将 05-15 checkpoint 更改掺进本窗。Hunyuan 按用户要求暂停。

## 6. 复核

复核者：主协调
结论：通过

[整日独立复核](../_sources/daily-20230515/FINAL_INDEPENDENT.md)核对了实际原榜回放、限域目录、INT4-QE 排除和无 Books 写入的处置；保留 §5 外部限制。
