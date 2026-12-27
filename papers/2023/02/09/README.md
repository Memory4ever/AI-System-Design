# Daily Research — 2023-02-09

**规范：** V3
**窗口：** 2023-02-08 ～ 2023-02-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:57:44+08:00

## 1. 结论

4 个家族的精确 v1 证据与 Books 处置均已完成并经日级独立复核。数据分布的代理拟合、任务专家的真实选择、合成对话下游效用、合成翻译标签的人评相关性，都必须与各自目标任务分开验证。Ch27 固定容量重采样一段已实际写入并经独立写后复核。原公告仍未恢复，登记补证不是 Cross / Replace 或完整历史覆盖；Google 回顾和微软预览不作新机制原证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 条按北京 02-08 原 `pubDate` 过滤无项；[Research 精确路径 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&from=20230207160000&to=20230208155959&output=json)本窗为空，[Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fopenai.com%2Fresearch%2F&timestamp=20230208120000)最近快照 `20230209022533` 已在北京 02-09 | 受阻 | 缺北京 02-08 的历史 Research 目录实物；RSS 结果只限 News 频道 |
| SRC-ANTHROPIC | [Research Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.anthropic.com%2Fresearch&timestamp=20230208120000)最近捕获为 03-09 | 受阻 | 缺同期正式目录或带日的具名原发布 |
| SRC-GOOGLE-AI | [Google Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-07T16%3A00%3A00Z&published-max=2023-02-08T16%3A00%3A00Z&max-results=50)当窗一篇既有成果回顾；[旧 Pubs](https://web.archive.org/web/20230206211302id_/https://research.google/pubs/)与[旧 DeepMind Research](https://web.archive.org/web/20230203233234id_/https://www.deepmind.com/research)最近捕获均早于本窗 | 受阻 | Blog 已处理；缺可按日核验的研究目录，或能确定本窗的原始论文发布 |
| SRC-META-AI | [FAIR 同期首页](https://web.archive.org/web/20230208100028id_/https://research.facebook.com/publications/)只有首屏，分页 Availability 空；[Newsroom 精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-07T16%3A00%3A00Z&before=2023-02-08T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)两项为救灾与 Instagram 产品 | 受阻 | FAIR 缺实际后续分页或可独立定日的本窗原件；卡片标签不证明首发 |
| SRC-QWEN | [通义官方首发记录](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)为 2023-04-11 | 不适用 | 仅此公开项目 |
| SRC-DEEPSEEK | [旧域名近邻](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)仅会话检查，未执行脚本 | 受阻 | 缺可核的早期公开记录或本窗原文，域名不足以定项目日期 |
| SRC-MOONSHOT | [Kimi Blog Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fplatform.kimi.com%2Fblog&timestamp=20230208120000)最近为 2026-03-30 | 受阻 | 缺真实同期目录或官方具名发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 用户明确授权后才重开 |
| SRC-ZAI | [Research Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20230208120000)最近为 2026-06-28 | 受阻 | 缺同期研究目录或官方具名发布 |
| SRC-BYTEDANCE-SEED | [Seed 官方 2023 目录](https://seed.bytedance.com/en/public_papers)美/中地区及论文/博客四个原响应按本日毫秒区间过滤无项，均无续页 | 已检查 | 这是现存官方目录的日期切片，不是历史发布全量 |
| SRC-BAIDU-ERNIE | [官方技术博客 Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20230208120000)最近为 2025-06-30 | 受阻 | 缺本窗技术目录或可核发布日的官方原文 |
| SRC-XIAOMI-MIMO | [小米官方记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首款开源 MiMo 推理模型为 2025 年 4 月 | 不适用 | 仅此公开项目 |
| SRC-MINIMAX | [官方博客 Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fblog&timestamp=20230208120000)最近为 2026-06-01 | 受阻 | 缺本窗原始技术公告或同期题录 |
| SRC-ARXIV | [精确 CDX 与备用路径](../_sources/daily-20230209/DISCOVERY.md)无对应的 `announced Wed, 8 Feb 23`，旧 RSS 与 export 镜像的当日 CDX 也空；[最近实际回放](https://web.archive.org/web/20230209112256id_/https://arxiv.org/list/cs/new)头为 `Thu, 9 Feb 23` | 受阻 | 需目标日原榜或可复核的公告镜像；不拿下一榜回推 |
| 补检：[DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-02-07T16%3A00%3A00Z%20TO%202023-02-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) | 独立恢复同登记方、当窗 660 条记录的完整单页；按相关主题定位并核八个具名 v1 联合日期，四件通过准入 | 已检查 | 660 是登记记录而不是当日逐篇审阅数；不补原公告和跨类/更版覆盖 |
| SRC-OPENREVIEW | [ICLR 持续预训练同题稿](https://openreview.net/pdf?id=m_GDIItaI3o)及当年规则、通知时间定点去重 | 受阻 | 论文内容可核，未找到目标时期的版本公开史，不据此捏造具体首日 |
| 表外：[Berkeley EECS](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2023/EECS-2023-16.html) | 确认 Conversation Regression 同文技术报告只列当地 02-07 | 受阻 | 缺可限定北京时间的版本和公开日边界 |
| 表外：[Microsoft Blog](https://blogs.microsoft.com/blog/2023/02/07/reinventing-search-with-a-new-ai-powered-microsoft-bing-and-edge-your-copilot-for-the-web/) | 原 HTML 与 JSON-LD 给出同一发布时间；Bing/Edge 的有界预览，未披露机制或等条件实验 | 已检查 | 非技术候选，不能据此指定服务所用模型版本 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DSIR v1](https://arxiv.org/html/2302.03169v1) | 2023-02-08 | 在可估计的代理空间匹配分布，区分权重估计与实际固定容量选样；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 固定容量无放回选样](../../../../books/part-04-training-system/27-data.md#从样本数量到-coverage-contractcurriculum-必须同时管理内容能力与环境)，[实际独立写后通过](../_sources/daily-20230209/DSIR_POST_INDEPENDENT.md) |
| [Experts vs Instruction v1](https://arxiv.org/html/2302.03202v1) | 2023-02-08 | 把任务专家的真实路由、oracle 和权重合并分开看；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 合并与动态适配](../../../../books/part-04-training-system/30-lora.md#merge-与动态-adapter-是两种资产策略) |
| [PLACES v1](https://arxiv.org/html/2302.03269v1) | 2023-02-08 | 合成语料的人评与训练后在线交互分开验；2+1+2=5 | 标准完成 | 仅报告：既有合成数据的下游验证原则在社交对话中的受限实例 |
| [Translation Quality v1](https://arxiv.org/html/2302.03491v1) | 2023-02-08 | 合成分数用于学习评价器，独立人工标签仍是验收基准；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Judge 与独立校准](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不能代替统计推断的校准) |

上述日期来自[独立联合约束](../_sources/daily-20230209/DATACITE_INDEPENDENT.md)：同一 v1 在前一 cutoff 之后、后一 cutoff 之前提交，名义最早 02-08 01:00Z，`arxiv.content/findable` 的精确同 DOI 登记给出各项最晚界，整个区间都在北京时间 02-08。不是官方精确公告时刻；具名日期未决项不列候选。

## 4. 证据与知识整合

### [DSIR v1](https://arxiv.org/html/2302.03169v1)

§2/Appendix E 从源池和目标样本的哈希 unigram/bigram 分别估计特征分布，用目标/源的似然比作选样权重，再在固定样本数下加权无放回抽样，不是对分数硬截断或改变训练 loss。目标特征须在源池支持内；近似比值与有限样本不能保证原文本、长尾或质量分布匹配。§3/Fig. 2 的 Pearson 0.89 是该比较组中 n-gram KL 减少量与八组域适配任务平均分的相关，不能作选样验收真值。§4/Tables 1–2 的 25M 是选取样本数，不是 token 数；按实际处理的训练 token 对齐继续预训预算。五 seed 的平均 F1 为随机 82.58、确定性 top-k 83.65、DSIR 83.76，并非各域均赢。随机从未过该人工质量过滤的 Pile 取样，heuristic 和 DSIR 先过滤；top-k 使用判别分数，不是同一组 DSIR 权重的硬截取，不能隔离抽样方式的收益。§5/Table 4 是不同的 51.2M 条、四 epoch BERT 预训，平均 GLUE dev 80.25 随机、79.85 启发式、82.30 DSIR；正式文风只是目标代理，不是广义质量。估分、扫源池与下游回归均计费。按 [独立 PRE](../_sources/daily-20230209/DSIR_PRE_INDEPENDENT.md)，在 Ch27 判别器阈值分支之后、分桶配额前只补固定容量的重采样，不将建议的同分数对照说成已测。

### [Experts vs Instruction v1](https://arxiv.org/html/2302.03202v1)

§3/§7：从同一基座分开训练任务/提示专家；真实 RoE 用目标任务的 32 个无标签样本向专家库检索并投票，不是单请求已知任务，也不是 token 级 MoE。部署选择和用验证数据挑最合适专家的 oracle 不相等，模型增量合并又是另一条分支。T5 3B 与 T0-3B 对照，Table 1 的 11 个未见分类任务均值 53.48（真实 RoE）对 51.43，63.37 是 oracle；Table 3 的 8 个生成任务混合量尺均值 32.61 对 37.98，oracle 51.67。Table 4 合并既有改善也有反退；跨任务不能用最佳专家的事后选择上移总体结论。36 个训练集、专家训练/存储、索引、目标批和合并选参各计费。Ch30 已区分动态适配与权重合并，不另写。

### [PLACES v1](https://arxiv.org/html/2302.03269v1)

§3 使用十个手写种子和按主题写的背景，主要用 OPT-30B 生成 5,592 条双人会话。§4.1/Table 2 的直接人评各来源随机采 200 段，OPT-30B 合成对话的连贯性 4.61、趣味性 4.13，Topical Chat 为 4.39/4.55。§4.2/Table 4 在各训练来源下采样到相同训练实例数，分别微调 distilled BlenderBot 400M，再测与人真实交互；合成训练的模型连贯性 3.68、趣味性 3.30，Topical Chat 训练为 3.71/3.86。作者仅在趣味性看到显著差异，未显著不证明等效。种子、主题背景、合成调用、SFT 和人评均计费；主题遵从和对话看似自然都不能签事实准确性或跨人群适用。不另写通用合成数据验证原则。

### [Translation Quality v1](https://arxiv.org/html/2302.03491v1)

§3–4 用 PaLM 生成保义或改义的句对，再单独调用 PaLM 以离散等级概率的加权均值做合成训练标签，训练 BLEURT 风格 mT5-XL 评价器。模板意图不是真标签，两次调用也不是独立人评。Table 2 与既有 BLEURT 式训练对比，最广合成组的蒙古语 Pearson 0.142→0.156，白俄罗斯语 0.214→0.199，WMT 总体 0.573→0.576；都依赖人评准则，内部每语约 1–2k 句对且各只有一名评分者，五个训练重复不等第二批独立人审。目标语合成数据是否实际入组需分开比较，词面过滤、生成与打分、评价器训练和目标语独立留出均计费；相关系数上升不代表译文质量上升。Ch66 已明确模型评分与独立标注及评价人口的区别。

Google [当窗回顾](https://research.google/blog/google-research-2022-beyond-algorithms-for-efficient-deep-learning/)北京 02-08 03:42 与微软预览北京 02-08 02:45 不是新增技术机制原证，留作来源排除。

## 5. 缺口与下一步

无剩余可执行待办。本窗终态保留项不用于正面证据、Books 或无遗漏断言。具名登记补证只支持四件已核 v1 的公告日期。

- arXiv 主缺口：[精确原榜路由](../_sources/daily-20230209/DISCOVERY.md)只在取得有 02-08 公告头且带相关 New/Cross/Replace 题录区间的同期原榜、原始邮件或等价档案时重开。具名 [APAM v1](https://arxiv.org/abs/2302.03488v1) 有早至北京 02-07 的名义下界，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2302.03488) 实登记为北京 02-08，区间不能缩到本窗；仅在该精确版本取得本窗直接公告或其他日期能够复核的同版原文时重开该项，不预置技术准入。
- OpenAI News RSS 已检查；Research 只在取得北京 02-08 的同期目录实物或可独立定日的具名官方发布时定点重开。相邻日快照不补本窗。
- FAIR 待同日 Publications 实际不同的分页、具名带日原发布或能定位其历史发布的正式索引。Anthropic、Google Publications/DeepMind、Z.ai、ERNIE、MiniMax、Kimi 各待对应的同窗原始目录或可复核到日期的具名原报告。DeepSeek 只在出现可区别域名与研究项目的官方日期边界、或可核具名本窗公开时重开。腾讯混元只在用户明确授权时重开。
- [Conversation Regression](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2023/EECS-2023-16.html) 的 Berkeley 同文仅有当地 02-07，缺同版本有时区的公开记录或能够确定先后的同期目录，不预置首发归属。[Continual Pre-training](https://openreview.net/pdf?id=m_GDIItaI3o) 的 ICLR 同核心存在更早公开线索，不新收；仅在获得当窗确实新增的对照及同内容版本边界时重新判断。不重复请求两件。

## 6. 复核

复核者：本对话主线程协调者（非本日报及 Ch27 段落作者）

结论：通过

非作者主线程的[日级独立终审](../_sources/daily-20230209/FINAL_INDEPENDENT.md)复核了四件确版证据、Books 处置、代表性排除和来源终态；[DataCite 独立日期及准入](../_sources/daily-20230209/DATACITE_INDEPENDENT.md)与 [Ch27 实物独立写后](../_sources/daily-20230209/DSIR_POST_INDEPENDENT.md)分开留存。V3 机械校验不替代语义复核。
