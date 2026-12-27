# 2023-04-28：04-27 BJT 原件与首批交接

当窗 UTC [2023-04-26T16:00Z, 2023-04-27T16:00Z)。检查开始 2026-12-25T09:46+08:00。

- [精确 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230427000000&to=20230427155959&filter=statuscode%3A200&output=json) 66 条；03:04、04:41、13:24 重放 TLS 失败，[10:31:33Z](https://web.archive.org/web/20230427103133id_/https://arxiv.org/list/cs/new) 200、953653 bytes，Thu, 27 Apr 23，1–507 到底（New 291、Cross 29、Replace 187）。12 类的模型/推理/系统、多模态/动作、检索/规划主题下进行题摘筛选；不能把全部 507 写成相关或已审。
- [本窗 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-26T16%3A00%3A00Z%20TO%202023-04-27T16%3A00%3A00Z%5D&page%5Bsize%5D=300)三页 692 个跨领域记录用于线索与确版交叉。各下表 exact DOI 逐个核了 `arxiv.content`/`findable` 并复算，除 ACT 组合界跨日（最早 04-25T00:00Z，登记 04-27T01:07:35Z）外均落 04-27；ACT 的 arXiv 事件依实际 New，并不是下结论首公开，还需确认作者项目确版本。

| 提请初批校准：已读 exact v1 完整摘要 | 拟核增量与 owner |
| --- | --- |
| [ACT/ALOHA](https://arxiv.org/abs/2304.13705v1) | 原为候选线索；作者早期正文已恢复，同机制、同关键结果，移出当窗正面候选。日期和两份真实原件比对见下。 |
| [A Control-Centric Benchmark for Video Prediction](https://arxiv.org/abs/2304.13723v1) | 3+2+3=8，`MULTIMODAL-WORLD-MODELS`。视觉模型画质与真实控制得分不是同一指标；固定规划 consumer、同任务比较不同预测或集成，需核 proxy 不相关的范围与仿真条件。 |
| [Generative Relevance Feedback](https://arxiv.org/abs/2304.13157v1) | 2+2+2=6，`AGENT-RAG`。传统 PRF 依初检文档，异域先验低时用尚未检索到的长文本作扩展条件，不把生成片段作为证据；核相同 BM25/语料/新增 token 与已知污染边界。 |
| [Objectives Matter](https://arxiv.org/abs/2304.13089v1) | 2+2+3=7，`WORLDVIEW-REPRESENTATION`。相同 ViT 架构所学目标影响全局线性探针和空间精度，两个方向可能翻转；核训练预算、层匹配和全量微调后差距。不是断言 SSL 全部按损失名分组。 |
| [SCM: Self-Controlled Memory](https://arxiv.org/abs/2304.13343v1) | 2+2+2=6，`AGENT-MEMORY`。把长输入的外部归档、近程记忆和激活/选择分责；只能对有限任务、给定检索及基座比较公开的收益，不采用所谓无限有效上下文。 |

代表排除：Tensor Decomposition 2304.13539、LLMs in Practice 2304.13712 标题明确是 review/survey，不把既有机制再评分；04-27 01 页 Google [Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-26T16%3A00%3A00Z&published-max=2023-04-27T16%3A00%3A00Z&max-results=50)唯一条为医用成像域，原 `2023-04-26T13:32:00.002-07:00` → BJT 04-27 04:32；按范围不深入技术详情。2304.13301（Text-to-SQL 案例选取）和 2304.13427（免训空间控制）完整题摘已读，待精确发行/近邻机制筛查；Replacements 中 LMQL 及真实部分可观测 World Model、前次 LLM-Brain 修订须定点比确版，不因重复 ID 撤销新证据机会。

## ACT 的历史正文去重

不是由软件首提交或外链存在反推论文首公开。作者 [03-23 17:11:07Z 项目页](https://web.archive.org/web/20230323171107id_/https://tonyzhaozh.github.io/aloha/)确有本题摘要、ACT 及 PDF 链接；另实际读 [04-06](https://web.archive.org/web/20230406072135id_/https://tonyzhaozh.github.io/aloha/)、[04-19](https://web.archive.org/web/20230419104102id_/https://tonyzhaozh.github.io/aloha/) 和 [当窗 12:34:15Z](https://web.archive.org/web/20230427123415id_/https://tonyzhaozh.github.io/aloha/) 三份，后者改链至 arXiv。随之恢复 PDF：[03-27 00:12:39Z](https://web.archive.org/web/20230327001239id_/https://tonyzhaozh.github.io/aloha/aloha.pdf) 17 页已有 CVAE、action chunk 和时序重叠融合，主表有原两仿真及实机对照；[03-27 17:17:24Z 第二实体](https://web.archive.org/web/20230327171724id_/https://tonyzhaozh.github.io/aloha/aloha.pdf) 18 页也已含六个实机任务（包括 Table II 穿鞋 92% 终态与其 BeT 对照），实际重放 200/15764826 bytes，SHA-256 `f949023fa5b525f8158b030f415302e892694726fba9a28a1c56f7a5ee104d0e`。它和作者当前保留旧链接同 SHA；与 arXiv v1 核方法、主要任务/结果一致，没有把第一实体缺的任务误当 04-27 新增。`/tmp/asd-0427-aloha-old-paper-b-full.pdf` 可供独复。最早全文为上述可证上界，不声称全球首次公开；本窗 arXiv 收录不再评分或整合。

## 补充候选、修订与代表排除

- [CBR-ApSQL v1](https://arxiv.org/html/2304.13301v1#S4.SS4) 当窗 New、[单 DOI](https://api.datacite.org/dois/10.48550/arxiv.2304.13301) `arxiv.content`/`findable`、登记 `00:58:12Z`、组合工具下界 `00:00Z`。读完整题摘与 Fig. 2，拟 2+2+2=6、`AGENT-RAG`；跨数据库示例的词面同义不是查询结构或 schema 可迁移的证据，比较案例检索、无该检索的随机样例及保全 schema 的对照；三组 Spider 及变体并非真实数据库的执行权限或开放问答泛化。与此前 DIN-SQL 的任务分解分开；只采用良性已授权表格查询任务。
- [Training-Free Location-Aware Text-to-Image v1](https://arxiv.org/html/2304.13427v1#S3) 当窗 New、[单 DOI](https://api.datacite.org/dois/10.48550/arxiv.2304.13427) `arxiv.content`/`findable`、登记 `01:01:10Z` 落同日。读完整题摘与 Fig. 2：将显式对象布局作为既有扩散模型的逐步空间条件，而非重训整个基础模型，另用目标检测代理衡量期望对象是否落在指定区。拟 2+1+2=5、`MULTIMODAL-GENERATIVE-PARADIGMS`；需核位置、数量与图质是否由同一对照分开测，不从检测器同意推出场景真实性或任意语言关系。
- [HiQ exact v1](https://arxiv.org/html/2304.13302v1) 全题摘核初步系统意义但不因 Oracle 作者仓再次收录；目前展示的是通用 Python trace/配置，不自动构成新模型 serving 分析或时延隔离结论。若实际有同负载、同采样层级下的开销与瓶颈解释改变，再定点核当窗论文明示差额和早期开源关系。
- LMQL [v1](https://arxiv.org/html/2212.06094v1) → [v2](https://arxiv.org/html/2212.06094v2#S6)，当窗 Replacements（原提交 04-26 15:11:38Z）。新增 GPT-3.5 `text-davinci-003` 的有限 API 对照：Odd One Out 两路 42.86%，Date Understanding 标准 85.29% 对 LMQL 86.10%；另报功能 LOC（不含样例、空行与注释）和更新的交互对照，因此不能把语言表达简洁、远程 API 的有限集成和本地 logits/mask 解码视作同测量。新增实验拟重要修订、不重复评分；现 `INFER-SGLANG` 可承载执行端约束，对 API 留仅报告边界，不授任意代价缩减或工具权限。
- [Predictive World Models from Real-World Partial Observations v1](https://arxiv.org/html/2301.04783v1) → [v2](https://arxiv.org/html/2301.04783v2)，当窗 Replacements（原提交 04-26 02:20:02Z）。核心的时序观测叠加与补状态路径未换；Fig. 12 新说明把观测叠加、预测道路语义与整合结果分列，未见与该说明同步新增的动态闭环或公平评价。代表排除，不把输出补全的图示提升为 action-conditioned 新证据。
- [LLM as a Robotic Brain，2304.09349](https://arxiv.org/abs/2304.09349) 的 v2 当窗 Replacements；官方现行作者撤回标记与同家族后续综合列表互证。不入表、不评分、不保留为方法证据或 Books。

## 机构复查原件

- OpenAI [News RSS](https://openai.com/news/rss.xml) 1492 条当窗 0，[Research 04:02:28Z](https://web.archive.org/web/20230427040228id_/https://openai.com/research)原页实际 200，首面 20 个正文链接，最新 03-17。Anthropic [Research 05:20:17Z](https://web.archive.org/web/20230427052017id_/https://www.anthropic.com/research)原页实际 200，除旧精选最新 03-16，16 个独立正文链接；不把晨间快照当闭窗档。原页 `/tmp/asd-0427-openai-040228.html`、`/tmp/asd-0427-anthropic-052017.html`。其他九个机构 exact CDX 键复尝 200/空，`from=20230426160000` 到 `to=20230427155959`、只筛日档 200、`limit=5`，不作为全站覆盖。
- Google Atom 本窗唯一条为医用成像，按范围不深入。另厂商 [DeepMind ICLR 预告](https://deepmind.google/blog/deepminds-latest-research-at-iclr-2023/)现页日期标 04-27、结构字段 `2023-04-27T00:00:00+00:00`，只留该口径不补造全站发布时间。原文指向 05-01～05-05 会程与既有研究组合，不当成本窗整批论文或制品新发布；只需追有具体首发信号的项目。
- [ChatGLM 主支 REST](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-26T16%3A00%3A00Z&until=2023-04-27T15%3A59%3A59Z&per_page=100)重试实得三条。实际补丁 [`2a9119b`](https://github.com/zai-org/ChatGLM-6B/commit/2a9119bc96cf038a5a146c76370a2e7c1d5eabef.patch)将示例脚本 `PRE_SEQ_LEN` 8 改 128；[`3956b8b`](https://github.com/zai-org/ChatGLM-6B/commit/3956b8b3269ed76237706fd324134ec455c265b5.patch)只补多轮训练数据 `history_column` 和截断说明；合并 `d2fcbc7` 只变 README/PROJECT。精调配置和数据口径都有真实表面变化，但未发布与此配置绑定的新权重、受控回归或新执行机制；不把脚本默认值当已验训练质量。ERNIE develop REST 实得 200/空，不能代机构全集；混元未查。

- DeepMind 预告的 Algorithm Distillation 段和[确版 arXiv v1](https://arxiv.org/abs/2210.14215v1)都描述序列模型蒸馏训练历史的既有工作；[同一 DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2210.14215)登记者 `arxiv.content`、状态 `findable`、`registered=2022-10-26T01:08:02Z`，只作明确窗外的上界，不当实际发布时刻。预告链接的 [OpenReview 条目](https://openreview.net/forum?id=hy0a5MMPUv)重新请求返回浏览器验证页，不以该响应作为正文或日期证据。另按[官方 ICLR 会期](https://iclr.cc/Conferences/2023)区分 05-01 至 05-05 的会议。未逐项扫 23 篇或所有制品，不把预告当发布。
- Seed [官方 2023 目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取四个组合：`x-tt-locale: US/CN`，`article_type=1/2`。论文 11/0、博客 0/0，全为 HTTP 200 且 `has_more=false`；非空原 `ArticleMeta.PublishDate` 转 BJT 裁 04-27 为零。MiMo 见[小米 2025 Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)，2025-04 才首代公开。

**续跑：**[非作者准入](ADMISSION_INDEPENDENT.md)已核六个 exact v1、LMQL 精确修订及具名排除。确版 HTML 原件见 `/tmp/asd-0428exact/`。Books 实质段另交 PRE，未写；日报待独立复核。
