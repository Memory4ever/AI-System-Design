# 2023-11-06 来源发现与首批拟准入

北京时间窗口 `2023-11-05`，对应 UTC `[2023-11-04T16:00:00Z, 2023-11-05T16:00:00Z)`；检查始于 `2026-12-11T11:13:00+08:00`。只收本窗事件；不复用其他日报的候选判断。

## arXiv 公告与主题查漏

- [官方历史日程及 2023 假日清单](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)常规周四 `20:00 EDT` 到周日 `20:00 EST` 没有中间日公告。以 `America/New_York` 换算，两个名义时点为北京 11-03 08:00、11-06 09:00；后一个落在本窗之后，不把美东 Sunday 晚间公告写成北京周日。
- [11-04～11-07 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20231104&to=20231107&output=json&filter=statuscode:200) 内目标 UTC 半开窗得到 92 条记录（捕获，不是论文）。实查[起点附近 11-04 16:14:47Z](https://web.archive.org/web/20231104161447id_/https://arxiv.org/list/cs/new)、[接近窗尾 11-05 15:57:50Z](https://web.archive.org/web/20231105155750id_/https://arxiv.org/list/cs/new)和[窗后 11-06 00:11:46Z](https://web.archive.org/web/20231106001146id_/https://arxiv.org/list/cs/new)三份原榜，均显示 `announced Fri, 3 Nov 23`、605 条，页尾重复分页且存在 `</html>`。这些是旧榜的 New/Cross-list/Replacement，不需要一稿重审两天，也不声称覆盖未公开或独立渠道。
- 项目主题切片：12 分类中 LLM/模型架构与训练推理、GPU/运行时、评估、RAG/Agent、通用视觉生成和机器人。常规榜不另扩池；补检 `November 5, 2023 language model technical release`，及域限定 DeepMind/Google/Meta、中文模型发布日期，主要可推进线索见下表。

## 首批拟入选及代表排除

| 身份 | 暂判 | 事件与有效增量 |
| --- | --- | --- |
| [xAI：Announcing Grok](https://web.archive.org/web/20231105051542id_/https://x.ai/)、[公开发布帖](https://x.com/elonmusk/status/1721027243571380324) | 拟入选：本窗正式公开发布 | X 原始 syndication `created_at=2023-11-05T04:50:44.000Z` 且链接 x.ai；[旧站 05:15:42Z](https://web.archive.org/web/20231105051542id_/https://x.ai/)的实际回放包含评测、训练工程及 Early Access，支持本窗发布证据。仅以具体的晚于作者所称数据收集期的试卷复评、同提示同温度作为有限评测增量，暂拟 `2+1+2=5`；原文没有训练算力可比账本、真实 X 检索实现或实验，不采纳泛化宣称。本候选是可定日的发布事件，不断言同期正文首次在互联网上出现；分开[迁移页面](https://x.ai/news/grok)标签和此前预告。 |
| [ChatGLM3 PR #167：fix openai_api pydantic error](https://github.com/zai-org/ChatGLM3/pull/167)、[差分](https://patch-diff.githubusercontent.com/raw/zai-org/ChatGLM3/pull/167.diff) | 拟入选：兼容纠错提案 | 公共 PR 创建 `2023-11-04T17:06:43Z`（北京 11-05），合并 `2023-11-06T02:21:38Z`（北京 11-06）；本窗只审提案。确版 `c37deb3b` 的作者/提交字段均是北京 11-05 01:06:16，不作上线时间。三个流式 `.json()` 调用去掉 `ensure_ascii=False`，其余帧对象、字段与 `[DONE]` 路径不变。作者链接前代 [ChatGLM2-6B #341](https://github.com/zai-org/ChatGLM2-6B/issues/341) 的同类报错。拟 `2+2+1=5`；不称任意依赖组合、流/非流式路径均已修复。 |
| [DeepSeek-Coder 更新主仓 requirements](https://github.com/deepseek-ai/DeepSeek-Coder/commit/7ea6c3d87f12519d9f92ccf5011eedee3a1c9b7c)、[demo 清单](https://github.com/deepseek-ai/DeepSeek-Coder/commit/4f1e96627421c25d3320af826da2efdd7f5c652c) | 拟入选并关闭/仅报告：局部发布纠错 | 主仓把不可解析的 `transformers>=4..35.0` 改为 `>=4.35.0`；demo 从 `==4.34.0` 改到 `>=4.35.0`。从「解析失败」和「依赖范围声明变化」分开核，没有兼容矩阵或模型变化。两次 GitHub Web Flow 主支时钟与 GH Archive 捕获的公开 PushEvent 分别差 2 秒及 1 秒，均是北京 11-05。拟 `2+1+1=4`，因纠错定点确认，不当新增模型或框架证据。 |
| [01.AI Yi 6B/34B 200K](https://github.com/01-ai/Yi/blob/main/README_CN.md)、[Hugging Face 两个模型公开记录](https://huggingface.co/api/models/01-ai/Yi-34B-200K/commits/main?limit=200) | 日期隔离，等官方带时区原件 | 作者现有 changelog 写 11-05，同规模拉长上下文可核制品增量。但 HF 34B/6B 两仓最早提交分别 `2023-11-06T01:46:54Z` 与 `01:47:32Z`，主制品添加为 `11-06T10:08:17Z` 与 `08:36:01Z`，均北京 11-06。[GitHub #28](https://github.com/01-ai/Yi/pull/28)于北京 11-06 晚合并，不是当日放权重的证据。继续核 ModelScope/同期作者公告，不能用后来版本图、2024 报告或配置上限替代本窗权重有效上下文。 |
| [Anthropic: Bletchley Park 等政策综述](https://www.anthropic.com/news/policy-recap-q4-2023) | 代表性范围/贡献排除 | 页面日期 11-05，读核心政策概述：概括行政令、行业准则与峰会，无新的模型系统评估或运行实验。只记非操作性结论，不复述高风险行动或测试流程。 |
| [ChatGLM3 `96b5fcae`](https://github.com/zai-org/ChatGLM3/commit/96b5fcae582820a79a9e9514d486eaa18895577a) | 代表性制品排除 | 11-05 15:40:42 BJT，英文 README 加代码、工具示例图片，不改执行机制或回归证据。 |

## 机构进度与恢复点

- OpenAI RSS XML 实解析 1,457 条，所有 `pubDate` 按本窗筛为 0；不外推非 RSS。Google Research Blog 读近窗日期 11-03/11-07 以及末页，当前无 11-05 文本；DeepMind 日期/主体线索补查中。混元依用户授权继续暂停。
- Seed [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加 `x-tt-locale: US`：11 条实体、`total=12`、`has_more=false`、`next_page_token=""`。逐条 `PublishDate` epoch 毫秒转 +08:00，得到 `02-20,05-25,06-13,08-28,09-09,10-20,11-18,11-27,11-29,12-04,12-12`，无本窗条；缺 1 条，待核中文 locale 能否补实体，不能据现有 11 条宣称全覆盖。
- DeepSeek-Coder [主干切片](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-04&until=2023-11-06) 本窗 9 条，7 README、2 requirements 更新，需对父/子差分核是否有兼容、许可或评价变化。[智谱主干切片](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-04&until=2023-11-06)本窗两条，英文图片或 `c37deb3b` 定点纠错，未声称 Research 完整。
- 把上述首批交独立校准。先保留两个可定日的事件，隔离 Yi 首公开日期；补 ChatGLM3 Pydantic 依赖矩阵的实证，按 Grok 历史原文核同提示试卷服从、人工阅卷与数据截止的角色边界。所有候选和高信号排除仍需独立复核，作者不签 §6。

## 确版追加与终核指针

- PR #167 页 `2023-11-04T17:06:43Z` 是创建，GH Archive 的 ClickHouse 公开事件切片在 `17:06:44Z` 有 `THUDM/ChatGLM3`、`prnake`、`PullRequestEvent`、#167 `opened`；不是合并。提交差分和 PR 差分完全相同。对读 [Pydantic v1.10.13 `BaseModel.json`](https://github.com/pydantic/pydantic/blob/v1.10.13/pydantic/main.py#L461-L505) 接收一般 JSON dump 参数、[v2.4.2 `BaseModel.json`](https://github.com/pydantic/pydantic/blob/v2.4.2/pydantic/main.py#L975-L1002) 则对非空 `dumps_kwargs` 抛错且旧入口已弃用。删除该参数消除该序列化阻塞路径，不等于完整依赖或流状态兼容；仓库旧 [FastAPI 声明](https://github.com/zai-org/ChatGLM3/blob/c37deb3b410639ca682a45964d5753a997fa7f9c/requirements.txt) 不等于全部 FastAPI 与 Pydantic 联合环境已运行。只做静态端点核查。
- DeepSeek 的 9 个本窗 Git patch 均读差分：7 个 README 主要改标题、链接、宣传文字和 `trained from scratch` 披露，无新增训练/模型、评测条件或结果。2 个依赖文件是上表分开的局部变更；用本地 `pip._vendor.packaging.requirements.Requirement` 分别验证 `>=4..35.0` 抛 `InvalidRequirement`、`>=4.35.0` 和 `==4.34.0` 均可解析，未安装或跑模型。ClickHouse GitHub 公共事件切片 `repo_name in ('deepseek-ai/DeepSeek-Coder','DeepSeek-ai/DeepSeek-Coder')`, UTC 11-02～11-06：`pkuzqh` 的 `refs/heads/main` PushEvent 分别 `11-05 03:47:43Z`、`05:16:57Z`，与主支单提交 `03:47:41Z`、`05:16:56Z` 联合限定本窗；索引没有头 SHA，不将捕获时间冒充 Git 时间。
- Yi [34B ModelScope 元字段](https://www.modelscope.cn/api/v1/models/01ai/Yi-34B-200K) `CreatedTime=1699277578`（北京 11-06 21:32:58），[6B](https://www.modelscope.cn/api/v1/models/01ai/Yi-6B-200K) `1699275936`（11-06 21:05:36）；两仓 `/revisions` 只有后续 master、无历史 tag。与 HF、GitHub 最近原件均落 11-06；当前中英文 changelog 仍说 11-05，无指定时区。保留当窗官方发布可能性但不入候选。恢复需要在北京 11-05 可公开访问的同权重 / 带时区的早期公告，或作者解释原日期口径。后来指认原 34B 权重的 HF `069cd341...` 自身为 2024-02-28 卡同步，确版 `config.json` 的 `max_position_embeddings=200000` 不证明本窗发布和有效 200K。
- Seed `x-tt-locale: CN` 仍只有成功/计数、无 `sub_article_list`；同 query 的 US 人口 11/12 不被空对象判为零。arXiv DataCite 同 UTC 24 小时 `registered` 补检 `total=0` 只约束登记记录，覆盖以真实原榜与时钟为主。
- Grok 原站存档网页在 **The journey to Grok-1** 有所述数据收集期之后发布的一份公开数学试卷人工评价；同 prompt 与 0.1 温度，表为 1-shot，Grok-1 59、Claude 2 55、GPT-4 68（都是该卷百分比分）。未披露复采样、盲评、评分员一致性、所有可比模型训练截止、工具可用性及置信区间；不能作普遍能力、彻底排除污染或显著性证据。工程段提到 Kubernetes/JAX/Rust 与故障响应目标，不给独立成本、失败频率或因果对照；安全部分只保留非操作性证据边界。
