# Daily Research — 2023-02-06

**规范：** V3
**窗口：** 2023-02-05 ～ 2023-02-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:32:21+08:00

## 1. 结论

本窗没有确认达到贡献和公开日期门槛的材料。arXiv 的两份窗内原榜仍为早先批次，与本窗没有例行公告的日程一致；不能用这一判断排除其它来源或非例行事件。原始目录受阻的来源保留重开条件，不计为已覆盖的零候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 项按原发布时间定窗，零；可见发布不等全档 | 已检查 | 限 RSS 切片 |
| SRC-ANTHROPIC | [最近 Research 原件](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research)晚于本窗；[具名作者页](https://www.anthropic.com/research/superposition-memorization-and-double-descent)署 01-05 | 受阻 | 缺同期研究索引原件 |
| SRC-GOOGLE-AI | [定窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-04T16%3A00%3A00Z&published-max=2023-02-05T16%3A00%3A00Z&max-results=50)零，Pubs 与 DeepMind 旧 Blog 同窗 CDX 无捕获，近邻 API 返回超时 | 受阻 | 按日期有界，不能用前一窗年级目录当完整本窗题录 |
| SRC-META-AI | [定窗 Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-04T16%3A00%3A00Z&before=2023-02-05T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)空；FAIR Publications 同窗 CDX 无捕获且近邻 API 超时 | 受阻 | Newsroom 与历史论文目录不互代 |
| SRC-QWEN | [具名通义千问官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 | 不适用 | 仅目标路线，不外推阿里历史 |
| SRC-DEEPSEEK | [当前官方仓组织](https://api.github.com/orgs/deepseek-ai)后建，官网的同期公开研究题录未取得 | 受阻 | 建仓时间不是早期研究的结论 |
| SRC-MOONSHOT | [Kimi 项目公开组织](https://api.github.com/orgs/MoonshotAI) 03-28 建立，所核具名线路非本窗 | 不适用 | 不据查到的组织时间推断前身 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查询 | 受阻 | 只由用户明确解除 |
| SRC-ZAI | [GLM-130B 当窗分支查询](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-04T16%3A00%3A00Z&until=2023-02-05T15%3A59%3A59Z&per_page=100) 403 限额；[Research 现页](https://www.zhipuai.cn/zh/research)不是历史日原件 | 受阻 | 不将 403 或现档缺项当作无发布 |
| SRC-BYTEDANCE-SEED | [公开 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)默认四类型各一页空；另有公开英语论文切片，11 条尾止且最早的题录时间为北京 02-20 | 已检查 | 限路径可见的目录元数据，已知较早 arXiv 原发与条目标记日期不同 |
| SRC-BAIDU-ERNIE | [ERNIE develop 当窗分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-04T16%3A00%3A00Z&until=2023-02-05T15%3A59%3A59Z&per_page=100) 403 限额；[技术博客](https://ernie.baidu.com/blog/zh/)现档不够 | 受阻 | 缺同期正文或题录 |
| SRC-XIAOMI-MIMO | [发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代 MiMo 在 2025 年 4 月 | 不适用 | 不涵盖集团其它研究 |
| SRC-MINIMAX | 中文 Blog 的最接近原件为 2026 年，现档和机构沿革无法核定该日 | 受阻 | 缺同期原始研究题录或具名发布 |
| SRC-ARXIV | [两份真实原榜](../_sources/daily-20230206/DISCOVERY.md#arxiv-newcrossreplace)均止于 #456、标 Fri 3 Feb，历史规则符合；DataCite 有界 0 | 已检查 | 原榜只支持例行时段与可见事件，不证明不存在非例行独立稿 |

## 3. 候选与判断

无。分层排除、来源边界见[当日记录](../_sources/daily-20230206/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无已确认落窗候选，没有新采用命题或 Books 改动。历史目录找不到的范围不能作为正面证据。

## 5. 缺口与下一步

本窗终态保留项（不支持候选、Books 或无遗漏断言）：

- Anthropic、Google Publications、DeepMind、Meta FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 的同期目录或具体公开日期不可由近邻、现行切片和限额查询证明。若能取得相应窗口的可读原始题录，或具名原发正文和可验证窗内公开日期，按[当日记录](../_sources/daily-20230206/DISCOVERY.md#机构及分层样本)只重开对应来源。腾讯混元明确暂停，只有用户解除后才查。
- 非例行 arXiv 没有具名落窗线索；以后取得直接公告、精确版本发布或完整日期联合依据时，才重开对应事件，不移动已记录的日期。

## 6. 复核

复核者：Sartre（02-21～03-02 切片作者，本日非作者）

结论：通过

[整日独立回执](../_sources/daily-20230206/FINAL_INDEPENDENT.md)复算恢复窗，读回三个原榜事件段、原始机构返回及分层排除；保留同期目录及限额缺口。0 个确认候选、无 Books 修改。V3 校验通过，不替代语义复核。
