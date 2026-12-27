# Daily Research — 2023-05-28

**规范：** V3
**窗口：** 2023-05-27 ～ 2023-05-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:38:00+08:00

## 1. 结论

北京 05-27 没有新的常规 arXiv 章节公告；三次实际回放显示的都是 05-26 旧榜。当窗 Google Research Atom 两个事件归窗，但都是先前机制或 artifact 的介绍：图表转表/推理和四足机器人运动基准。本窗作者筛选候选 0，标准/深入审阅 0，无 Books 写入或 PRE。机构不可裁日期的目录保留为来源限制。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 05-25 Democratic inputs 与 05-31 Process supervision 之间未列本窗条目 | 已检查 | 只限仍可见的官方发稿目录 |
| SRC-ANTHROPIC | [05-27 04:38:26 UTC 的同期 Research 目录实际回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)，可见最近 Circuits Updates 和 Interpretability Dreams 均 05-24 | 已检查 | 限该时点的研究目录；无日终全站索引 |
| SRC-GOOGLE-AI | [Google Research 精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-26T16%3A00%3A00Z&published-max=2023-05-27T16%3A00%3A00Z&max-results=50) 两条均读核心正文；发布时间与原件比较在[侧车](../_sources/daily-20230528/DISCOVERY.md#google-同期作品发布时间与排除) | 受阻 | Blog 已筛；同期 Publications 年份粒度不能裁当天，DeepMind 研究列表缺日级全量 |
| SRC-META-AI | [Newsroom 日期接口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-26T00:00:00&before=2023-05-28T23:59:59&per_page=100&_fields=link,date,date_gmt,title)无返回项 | 受阻 | 新闻分支不替代同期 FAIR 论文目录 |
| SRC-QWEN | [已知通义产品亮相](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11，[公开仓](https://github.com/QwenLM/Qwen)建立于 8 月 | 受阻 | 不能据两端事件裁出 05-27 机构技术档案 |
| SRC-DEEPSEEK | [公开 Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)的 10 月建仓不是本窗技术档案 | 受阻 | 缺日级历史目录 |
| SRC-MOONSHOT | [作者组织历程](https://www.moonshot.cn/)给出春季成立和十月产品亮相 | 受阻 | 缺本窗机构发稿/模型技术原件 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停所有该源入口 | 受阻 | 只待用户解除暂停 |
| SRC-ZAI | [现站 Research](https://www.zhipuai.cn/zh/research)非可裁历史目录；[ChatGLM-6B 主分支日期页](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-26&until=2023-05-28)实读两个合并均为北京 05-28，目标日无返回项 | 受阻 | 仅固定单仓分支可查，不替机构同期发布目录 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客按 US/CN 共四切片，11/0/0/0 均到终页；`PublishDate` 北京 05-27 为 0 | 已检查 | 限当前年筛可枚举项，不等同期完整收录或作者首公开日期 |
| SRC-BAIDU-ERNIE | [ERNIE 默认分支本窗提交](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-26T16:00:00Z&until=2023-05-27T15:59:59Z&per_page=100)返回 403，五月内测不是具日发布档 | 受阻 | 缺真实日级技术档案；限流不等零命中 |
| SRC-XIAOMI-MIMO | [MiMo 官方技术入口](https://mimo.xiaomi.com/)的公开模型线始于 2025 年 | 不适用 | 限 MiMo 来源 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)与[作者披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)给出现行技术入口和月级里程碑 | 受阻 | 还缺本日作者技术原件或可裁时间的研究目录 |
| SRC-ARXIV | [三份真实捕获的 New/Cross/Replace、历史日程与注册旁证](../_sources/daily-20230528/DISCOVERY.md#arxiv-公告证据) | 已检查 | 无本窗常规公告；不筛旧 05-26 宽榜或断言没有非常规发布 |

未见对本窗实际触发按需来源的证据；同作品的代码和作者预印本只为日期及增量定位，不扫描每周来源组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无已确认当窗增量；[两篇原博客的具名排除依据](../_sources/daily-20230528/DISCOVERY.md#google-同期作品发布时间与排除)。

## 4. 证据与知识整合

图表推理博客的 MatCha/DePlot 保留「视觉解析 / 语言推理」边界，但公布的机制分别在以前论文，模型卡/权重与代码在 05-27 前已有迹。Barkour 博客说明单个多技能低级策略没有胜过一切专用切换，属于此前 Barkour 论文的同一赛道、对照和恢复实验。没有把博客再发布作为新的技术证据，不新写 Books。

## 5. 缺口与下一步

**本窗终态保留项：** 不用于正面证据、Books 或无遗漏断言，亦不计候选。各源按 §2 以有可核日期的 05-27 官方研究档案、具名确版技术正文，或可确定本窗新增实质机制/运行约束的原始 artifact 日志定点重开；混元仅待用户解除暂停。

## 6. 复核

复核者：05-11～05-20 切片作者（非本日作者）
结论：通过

[非作者独立复核](../_sources/daily-20230528/SECOND_REVIEW.md)独立解析三份与本窗回放 SHA-256 一致的缓存原响应（复核直连遇 TLS），核对实际 dateline 和有序 ID、两条 Atom 的时间和确版边界、其他抽查来源，以及无候选、无 Books 写入处置。V3 结构与一致性校验通过，不替代语义复核。
