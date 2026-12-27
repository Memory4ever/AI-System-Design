# 2023-05-19 Daily 首批作者核对（北京时间 2023-05-18）

## 日期与限域

- [当窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230518010000&to=20230518155959&filter=statuscode:200&fl=timestamp,original&limit=10) 后实取 [02:13:49 UTC replay](https://web.archive.org/web/20230518021349id_/https://arxiv.org/list/cs/new) HTTP 200 正文，原榜三栏均标 `Thu, 18 May 23`；New 341、Cross 55、Replace 190，至 item586。只按文本模型、训练与推理、Agent、检索和多模态筛主题。摘要未看作系统实验；不阅读带来禁止能力的材料。
- [当窗 DataCite 原查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-17T16%3A00%3A00Z+TO+2023-05-18T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 765 登记、3 页，缓存 `2026-12-25T09:18:48.527042+08:00`，只作登记发现，不代表公告或 Replace 覆盖。
- [Google Research Atom 本窗](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-17T16:00:00Z&published-max=2023-05-18T16:00:00Z&max-results=50) 零条；不能代替 Google Pubs 或 DeepMind。OpenAI News 的唯一命中是 [ChatGPT iOS app](https://openai.com/index/introducing-the-chatgpt-app-for-ios/) `2023-05-18T07:00:00Z`；正读官方公告，已有 Whisper 语音输入接入及历史同步是产品功能，未披露新的模型、协议、调度机制或可比效果，排除。
- [Meta Newsroom](https://about.fb.com/news/2023/05/metas-infrastructure-for-ai/) 原始页 `article:published_time/datePublished=2023-05-18T16:00:00Z` 在本窗开区间上界，进入次日报告。[MTIA 官方 WP 对象](https://engineering.fb.com/wp-json/wp/v2/posts/20327?_fields=link,date,date_gmt,title) 给 `2023-05-18T18:39:30Z`，也不入本窗。只裁这两个端点，不把时间外推给其他 Meta 文章。原始 PaLM 2 按 [Google 发布](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/)和[同期原 PDF](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf)已在报告 05-12 的 BJT 05-11 窗；本榜 [2305.10403v1](https://arxiv.org/abs/2305.10403v1)只作为后来同期机制对照和去重，不当新家族。DoReMi 是独立编号 2305.10429。
- [Google 官网 5 月目录](https://research.google/blog/2023/05/) 显示两条源站日历为 May 18；只定点核这两条 Atom 归属：[Sparse video tubes](https://research.google/blog/sparse-video-tubes-for-joint-video-and-image-vision-transformers/) `2023-05-18T14:08:00.001-07:00`、[PAIR](https://research.google/blog/responsible-ai-at-google-research-pair/) `2023-05-18T10:12:00.006-07:00`，分别为 05-19 05:08 和 01:12 BJT。两条均不属于本窗，不据此判断其独立技术贡献。日期限定检索以 Google/DeepMind 的模型研究、Anthropic 模型/研究、Alibaba/Qwen 模型发布和 ERNIE 官方模型为域；除上述 Google 界外具名命中，未找到足以裁日的本窗机构原件。没有把辅助检索当逐站完成。
- [PaddlePaddle/ERNIE 默认分支精确时段](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-17T16:00:00Z&until=2023-05-18T15:59:59Z&per_page=100) 实返 HTTP 403 `API rate limit exceeded`，无分页或提交正文可读，不能记零。同期可访问的默认分支记录或明确进入本窗的官方博客是恢复条件。

## 首批准入校准请求

下列原榜 New 确版均已正读当篇完整标题、摘要。分项和 owner 是作者提案，待测量条件核实及独立校准；未批准动 Books。

| 确版 | 设计增量及待核边界 | 拟分与归属 |
| --- | --- | --- |
| [SpecInfer](https://arxiv.org/abs/2305.09781v1) | 把候选续写表示为共享前缀的 token tree，让目标模型一次并行验证多候选路径；候选覆盖、树预算和参与验证的资源不是同一指标。须核清精确输出等价条件和原实测对照。 | 3+3+2=8，`INFER-SPECULATIVE-DECODING` Ch48。已有正文有树形验证机制，先核实际重叠，不因首发表加书。 |
| [DoReMi](https://arxiv.org/abs/2305.10429v1) | 均匀抽域的小代理用相对参考的每域 token 归一超额损失更新域权，冻结轨迹平均后给大模型重采样；280M 至 8B 的步数对照不是总 compute，也不是数据删除保证。 | 2+3+2=7，`TRAIN-DATA`；近邻比例策略不等同跨规模权重迁移。 |
| [In-Context Learning: Task Recognition or Task Learning?](https://arxiv.org/abs/2305.09731v1) | 用任意标签映射等控制条件，隔离识别旧任务与从例子中学到映射；不同模型能力曲线不等于换域适配结果，也不与先前 Symbol Tuning 混为一事。 | 2+2+2=6，`AGENT-PROMPT`。 |
| [Accelerating Greedy Decoding for NMT via Parallel Decoding](https://arxiv.org/abs/2305.10427v1) | 用普通 Jacobi / Gauss–Seidel 迭代尝试把部分串行 greedy 位置并行化，需比较等质量墙钟、并行计算量及收敛条件；仅看翻译推理。 | 2+2+2=6，`INFER-DECODE`。 |
| [Reprompting](https://arxiv.org/abs/2305.09993v1) | 多次构造和优化 CoT 提示并用示例约束搜索，把提示设计变成有成本的优化；核搜索与评估划分以及每次求解的调用量。 | 2+1+2=5，`AGENT-PROMPT`。 |
| [CooK: Collaborating with Knowledge Cards](https://arxiv.org/abs/2305.09955v1) | 独立主题模型生成多张知识卡，再用外部检索和筛选供主模型生成；把知识模块选择与生成拆开，知识卡不是来源证据。 | 2+2+2=6，`AGENT-RAG`。 |
| [POPE](https://arxiv.org/abs/2305.10355v1) | 将对象幻觉改写为 yes/no 轮询，并改变负样本构造以显露偏置；只测试此评估定义下的对象，不外推视觉真实性。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`。 |
| [MemoryBank](https://arxiv.org/abs/2305.10250v1) | 将外部记录按时间与重要性做回忆/衰减；只看普通持久记忆机制与实际对照，不把模拟互动推广到可靠性或健康建议。 | 2+2+2=6，`AGENT-MEMORY`。 |
| [Probing the Role of Positional Information in Vision-Language Models](https://arxiv.org/abs/2305.10046v1) | 分开定位信号能否从 LXMERT 的表示读出，以及它是否真的影响图文匹配；不能泛称全局缺失定位信息。 | 2+2+2=6，`MULTIMODAL-REPRESENTATION`。 |
| [Improving Language Model Negotiation with Self-Play and In-Context Learning](https://arxiv.org/abs/2305.10142v1) | 只看作者的玩具议价任务中自博弈与评论反馈的角色分工；区分成交、报价与退出，不外推真实作业或自主权限。 | 2+1+2=5，`AGENT-REFLECTION`，待条件核齐。 |

[M3KE v1](https://arxiv.org/pdf/2305.10263v1) §3–4、表 1/3 按 71 个任务（20,477 题）对不同科类、教育层级作覆盖，实际仍主要四选一准确率、换题库和分科；未提供重复或训练暴露干预来解释增量，非同条件的榜单不能决定换评价协议。相对已出现的分难度分学科测验，确认仅数据覆盖增量而非方法判断，排除。iOS 公告与后来 arXiv 收录的 PaLM 2 为本窗有原件的代表性排除。Meta 两篇公告属下一窗，不是技术范围排除。

补充 Cross #363 [Utility Theory of Synthetic Data Generation v1](https://arxiv.org/pdf/2305.10015v1)：正读确版题摘及定理 1/3/4、§7.2 图 8；现有训练路线以合成数据筛配方时，特征保真、最终风险和候选排序不是同一个验收对象。独立[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.10015)为 `arxiv.content/findable`，`registered=2023-05-18T01:01:17Z`，v1 提交 `2023-05-17T07:49:16Z`，普通最早公告界次日 `00:00:00Z`，整个公告区间归 05-18 北京且原榜本窗直证。拟 2+2+2=6、`TRAIN-DATA`，只取受限排序与真实留出边界，不写第二段 Books；请独立校准。

## 重点版本比较

- **#514 RPTQ** [v3](https://arxiv.org/pdf/2304.01089v3) → [v4](https://arxiv.org/pdf/2304.01089v4)，17/18 页。旧稿已经有 activation 聚类与离线重排，以及 OPT 低比特和不同负载表；v4 §5 表 3 新增 OPT-175B，附录 A.6 表 6 新分权重、K/V 与动态激活，直接影响长序列/高批次下哪类内存先优化。按重要修订深审，不给旧机制重新评分。作者设置 8×A6000；原文没有证明这些内存表是端到端低位 kernel latency、也不能把越过系统容量的表项声称为板上实测部署。文字报告的内存与困惑度分别看，不能凭比特和单点 SLO 做部署结论。
- **#540 Selfmem** [v1](https://arxiv.org/pdf/2305.02437v1) → [v2](https://arxiv.org/pdf/2305.02437v2)，16/18 页。旧稿已有候选自生成、选择、微调小模型；v2 §3–4 增固定 XGLM 1.7B/4.5B/7.5B 的 ICL 路径与 JRC-Acquis 表 4，实际增加不改生成器权重的可行性证据，selector 训练与候选生成仍有成本。按重要修订深审；仅作有限任务与译向的条件历史证据，不把自生示例作独立来源。
- **#417 Neighborhood Attention Transformer** [v4](https://arxiv.org/pdf/2204.07143v4) → [v5](https://arxiv.org/pdf/2204.07143v5)，17/17 页。补 Longformer/视觉对照关系、复杂度表达和图注/版式；实际核心是已发布的邻域注意力、NATTEN 和 Swin 同架构比较。小视觉模型的已有机制未引入目标部署/基础模型的新比较，排除重要修订。
- **#586 SatLM** [v1](https://arxiv.org/pdf/2305.09656v1) → [v2](https://arxiv.org/pdf/2305.09656v2)，29/29 页。定点比较核心控制与表 3–6：只重排表 3、说明段和添加代码入口，规划/执行错误比值及 solver / prompt 对照保留；未核出新求解设计或普通算例评价因此改变，不重列 05-18 报告中的 v1。

## DoReMi Ch27 PRE

`TRAIN-DATA` [独立 PRE](DOREMI_PRE_INDEPENDENT.md)有条件通过，主协调随后授权唯一实际写入。现段落在 [Ch27「Data Mixture 应先被当作交互实验，而不是比例预测」](../../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测)的代理响应面及原来源标记后、语言预算 proxy 段前；唯一标记 `SF-2023-ARXIV-2305-10429`。实际采用按每域 token 数归一相对参考的超额损失、代理均匀抽域并用变化权重加权、均值冻结后目标模型固定比例重采样，不是对参考 loss 作比或用代理重采样替代加权。[实际独立 POST](DOREMI_POST_INDEPENDENT.md)通过，单段已关闭，未代签整日。

## 恢复点

十三项确版（含两个重要修订与一个 Cross 补充）的实际正文、句证及 Books 处置已落，DoReMi Ch27 实际 POST 和[整日非作者复核](FINAL_INDEPENDENT.md)均通过。Reprompting 的 Penguins 例外已在日报按 v1 脚注 3 修正；其余机构限域、缺口和外部恢复点见日正文。
