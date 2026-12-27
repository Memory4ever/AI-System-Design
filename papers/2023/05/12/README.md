# Daily Research — 2023-05-12

**规范：** V3
**窗口：** 2023-05-11 ～ 2023-05-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:15:47+08:00

## 1. 结论

PaLM 2 的作者原报告显示，在同一训练算力带，验证 loss 较好的模型不必然在下游任务领先；两者不应共用选型指标。FastServe 则把可估计的首个推理迭代与未知的后续输出分开调度；相对 Orca 的平均请求完成时间差距随受测负载变化，不能外推生产尾时延。

本窗 14 项经独立验收，4 项深入（含 QAMPARI 修订）、10 项标准。PaLM 2 的对应论点 Ch7 已覆盖，FastServe 的 Ch56 单段已独立验后。100K 上下文官网正文与有时间证据的作者发布帖分开处置，不改其日期。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 保留的 1,492 条按 `pubDate` 换算北京时间，本窗无条。 | 已检查 | 不代表历史 Research 所有公告。 |
| SRC-ANTHROPIC | [100K 官网正文](https://www.anthropic.com/news/100k-context-windows) 标 May 11，JSON-LD 午夜字段不作为实际时刻。[官方帖](https://x.com/AnthropicAI/status/1656700154190389248)经平台 oEmbed 核身份，ID 时钟明确是北京时间 05-12 00:37:51，公共帖不在本窗。 | 受阻 | 官网页是否先于本窗结束公开未定；缺精确日期依据和同期研究目录，不裁为零。 |
| SRC-GOOGLE-AI | [当窗 Research Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-10T16:00:00Z&published-max=2023-05-11T16:00:00Z&max-results=50) 零条无续页；另读 [PaLM 2 官方发布](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/)及[原 PDF 当窗完整回放](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf)。 | 受阻 | 不由 Atom 覆盖同期 Google Pubs / DeepMind 全目录。 |
| SRC-META-AI | [Meta Lattice](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/) 读官方的广告统一任务目标和业务评价；日期级技术内容只用于范围判断。 | 受阻 | 未恢复同期 Research 日期索引；不把广告负载指标外推基础模型训练或通用 serving。 |
| SRC-QWEN | [04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 证明本时段已有公开产品。 | 受阻 | 仍缺目标自然日技术公告或同期索引。 |
| SRC-DEEPSEEK | [官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai) 2023-10-18 创建，注册表所列公开研究源晚于本窗。 | 不适用 | 不延伸至其他组织。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 现目录不是本日历史记录。 | 受阻 | 待本窗可定年的长上下文或 Agent 作者材料/存档，尚不裁零。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不检查或走替代入口。 | 受阻 | 恢复须用户授权。 |
| SRC-ZAI | [ChatGLM-6B 更新记录](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 邻近项目里程碑 05-15 及 05-17，无这两项落本窗。 | 受阻 | 项目更新记录不是本窗研究目录；待同期具名发布或可定日存档。 |
| SRC-BYTEDANCE-SEED | [2023 官方年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/技术博客的 US/CN 为 11/0/0/0，各无续页；`PublishDate` 当窗无条。 | 已检查 | 现存年档切片，不是历史全集。 |
| SRC-BAIDU-ERNIE | [官方默认支当窗提交查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-10T16:00:00Z&until=2023-05-11T15:59:59Z&per_page=100) HTTP 200 返回空数组。 | 受阻 | 不覆盖原技术博客及其他分支或发布。 |
| SRC-XIAOMI-MIMO | [官方 GitHub 组织](https://api.github.com/orgs/XiaomiMiMo) 创建 2025-04-19，注册表模型技术源晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog) 为当前入口，未取到本窗正文。 | 受阻 | 需要当日模型技术公告或同期发布目录。 |
| SRC-ARXIV | [同期合并原榜](https://web.archive.org/web/20230511014159id_/https://arxiv.org/list/cs/new) 的 New 313、Cross 29、Replace 178 均标 `Thu, 11 May 23`，至 item520；检索限定模型、训练、推理、Agent、检索与多模态。[登记侧证](../_sources/daily-20230512/AUTHOR.md#当窗原始入口)三页 689 条，仅作身份与发现。[相关 Cross / Replace 核对](../_sources/daily-20230512/AUTHOR.md#cross-与-replace-的当窗核对)保留一个重要修订。 | 已检查 | 只裁所述主题及当窗原榜，非全学科召回；登记不支持 Replace。 |

## 3. 候选与判断

以下为已具本窗日期证据的作者结论，需独立校准。Meta Lattice 的公开证据限该广告体系，不纳入；其余代表性排除见 §5 的定点处置。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PaLM 2 Technical Report](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf) | 2023-05-11 | 等算力下 loss 最优与下游选择分离；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 Loss 曲线不能直接推出具体能力](../../../../books/part-01-worldview/07-scaling-law.md#loss-曲线不能直接推出具体能力)。 |
| [Fast Distributed Inference Serving for Large Language Models](https://arxiv.org/abs/2305.05920v1) | 2023-05-11 | 以估计首轮服务时间选择初始反馈队列；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 抢占与状态恢复](../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)，[独立 POST](../_sources/daily-20230512/FASTSERVE_POST_INDEPENDENT.md)通过。 |
| [Alternating Gradient Descent and Mixture-of-Experts for Integrated Multimodal Perception](https://arxiv.org/abs/2305.06324v1) | 2023-05-11 | 共享感知骨干上把目标的交替与逐步求和分开比较；2 + 2 + 3 = 7 | 深入完成 | 仅报告：同数据同总步数消融限图像训练，不足以将终模型整包优势写作跨模态规律。 |
| [Automatic Evaluation of Attribution by Large Language Models](https://arxiv.org/abs/2305.06311v1) | 2023-05-11 | 独立评价给定证据是否支持、反驳或覆盖不足；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成式检索的有限裁判对照，不将评价器榜单写成准入规则。 |
| [Evaluating Embedding APIs for Information Retrieval](https://arxiv.org/abs/2305.06300v1) | 2023-05-11 | 同 API 跨语言的候选与混合检索路径比较；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 候选与重排](../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline)。 |
| [Unsupervised Dense Retrieval Training with Web Anchors](https://arxiv.org/abs/2305.05834v1) | 2023-05-11 | 锚文本到目标文档作对比信号并筛无效导航词；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同人口小对照的检索监督来源，不能批准所有任务用网页锚替人工相关性。 |
| [Multilingual LLMs are Better Cross-lingual In-context Learners with Alignment](https://arxiv.org/abs/2305.05940v1) | 2023-05-11 | 把检索近邻与跨语标签对齐分开考察；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语种和任务边界有限，不扩大为一般迁移配方。 |
| [MMoT: Mixture-of-Modality-Tokens Transformer for Composed Multimodal Conditional Image Synthesis](https://arxiv.org/abs/2305.05992v1) | 2023-05-11 | 多种局部生成条件进入同一模型但需分验损失与引导；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型对照既有收益又有条件反退。 |
| [XTab: Cross-table Pretraining for Tabular Transformers](https://arxiv.org/abs/2305.06090v1) | 2023-05-11 | 异构表的私有 schema / 读出与共享预训骨干拆分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表格实证，不扩展成语言预训练迁移规律。 |
| [Multi-Prompt with Depth Partitioned Cross-Modal Learning](https://arxiv.org/abs/2305.06221v1) | 2023-05-11 | 多路提示跨深度桥接，更多提示对未见类不单调；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 base-to-new 提示配置的反退。 |
| [Incorporating Structured Representations into Pretrained Vision & Language Models Using Scene Graphs](https://arxiv.org/abs/2305.06343v1) | 2023-05-11 | 显式实体与关系信号用于视觉和文本两侧的受控监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测结构 probe 上的增量不足以替代多模态目标验收。 |
| [ANALOGYKB: Unlocking Analogical Reasoning of Language Models with A Million-scale Knowledge Base](https://arxiv.org/abs/2305.05994v1) | 2023-05-11 | 固定数据规模比较真实关系结构及伪关系的训练效用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定点类比迁移，未建立通用推理或放大配方。 |
| [ChinaOpen: A Dataset for Open-world Multimodal Learning](https://arxiv.org/abs/2305.05880v1) | 2023-05-11 | 同源同量随机采样与自动清洗的 caption 比较，区分可迁移性和规模；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中文视频的目标域证据，不能抽掉站点与评估定义。 |
| [QAMPARI: An Open-domain Question Answering Benchmark for Questions with Many Answers from Multiple Paragraphs](https://arxiv.org/abs/2205.12665v3) | 2023-05-11 | v3 重要修订加入 gold-evidence oracle，分开检索与抽取诊断；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 相关性不等于证据充足](../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context)，保留论文对照，不另设线上性能门槛。 |

## 4. 证据与知识整合

### [PaLM 2 Technical Report](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf)

Google 官方公告的 `2023-05-10T18:02:00Z` 为北京时间次日 02:02，技术 PDF 在同一北京日完整归档，不用后来 arXiv 日期替代。§2.1–2.2 的比较报告四个算力带，各 run 的学习率在末尾完整衰减；在报告的同一 `10^22` FLOPs 带，8.95B 的验证 loss 是 2.400、14.7B 是 2.406，后者的受测下游略优。不能从表 1 token 列反推完整模型生产配方或据各类任务结果拆因。Ch7 已明确把验证分布和目标任务拆开，无需更新。

### [Fast Distributed Inference Serving for Large Language Models](https://arxiv.org/abs/2305.05920v1)

v1 §4 图 5/算法 1 的 skip-join 先以 prompt 长度和硬件 profile 估计包含首 token 的首轮工作，选择能容下这一轮的最高优先级。量子耗尽后结合下一轮估计调整队列；等待门限晋升只用于缓解饥饿，KV 保留和换出仍是独立运行状态成本。§6.1–2/图 9 的 GPT-175B FP16、两机 16×A100 40GB、节点内 NVLink TP / 节点间 Ethernet PP、合成 Zipf 长度及 Gamma 到达下，报告相对重实现 Orca 平均 JCT 从轻载相近到 4.3 倍差距；别的模型和单卡机制比较不能拼成一套端到端数字，不外推硬 SLO、生产 TTFT 或最大等待。Ch56 实际单段只取可估首轮与未知剩余的分工，未把它等同于 Prefill 分块或就绪资格；[独立写后](../_sources/daily-20230512/FASTSERVE_POST_INDEPENDENT.md)已核前后衔接与唯一标记。

### [Alternating Gradient Descent and Mixture-of-Experts for Integrated Multimodal Perception](https://arxiv.org/abs/2305.06324v1)

v1 §3 表 3 的 IMP-S、I21K、250k 总步、base batch 8192，交替对 NCE+softmax 每步合并的 ImageNet-1K linear 为 49.9 对 47.6；交替每个目标只占一半步。表 2 的大模型视频结果和作者 15% TPU 时间估算跨架构、训练数据和任务，不能归给这个消融；同一个最终模型在 ESC-50 的 65.1 低于 AudioCLIP 69.4。

### [Automatic Evaluation of Attribution by Large Language Models](https://arxiv.org/abs/2305.06311v1)

v1 §3–5/表 2：真实 GenSearch 总 F1，零样本 ChatGPT 55.0、Combined 数据微调 FLAN-T5 Large 65.6；反证类别 20.6 对 34.9。用 512 tokens 截长、提示版本和选定域约束比较，不能说明裁判对常识正确性、替换新模型或所有证据冲突都可靠。

### [Evaluating Embedding APIs for Information Retrieval](https://arxiv.org/abs/2305.06300v1)

v1 §4 表 1–2：MIRACL dev 同 Cohere 在 17 语平均 nDCG@10，向量全排 0.512、BM25 top-100 重排 0.542、全排加 BM25 0.579；西语混合 0.349 仍低于重排 0.507。BEIR 不提供 ada2 同模型全排对照；候选召回上限、合并与精排参数应分验，不能把历史 API 标价代入当前端到端 SLO。

### [Unsupervised Dense Retrieval Training with Web Anchors](https://arxiv.org/abs/2305.05834v1)

v1 §3–4/表 3，在相同 400k 文档、400k 对的实验中，BEIR14+MS MARCO nDCG@10（×100）由只按规则筛锚文本的 36.7 到全文方法 37.2，Climate-FEVER 相反 21.2 到 18.3。网页锚是伴随链接产生的弱信号，不是目标任务相关标签。

### [Multilingual LLMs are Better Cross-lingual In-context Learners with Alignment](https://arxiv.org/abs/2305.05940v1)

v1 §3.2–3.3/表 4–5：检索示例与标签对齐分开。MARC 西语任务对齐 macro-F1 0.830 vs random 0.731，中文为 0.335 vs 0.462；共享标签空间在中文达 0.594。模板及任务人口需保持一致，不能外推到任意跨语任务。

### [MMoT: Mixture-of-Modality-Tokens Transformer for Composed Multimodal Conditional Image Synthesis](https://arxiv.org/abs/2305.05992v1)

v1 §3/附录表 3中，COCO-Stuff 256² 加上 guidance 时 Text FID 23.04→17.91，而 Sketch 23.08→23.42；这是固定添加顺序的消融，不能把单一 FID 当作多条件完全服从或无耦合证据。

### [XTab: Cross-table Pretraining for Tabular Transformers](https://arxiv.org/abs/2305.06090v1)

v1 §3/4.2 原文的共享骨干仍与本表 tokenizer/head 配合。84 个能放进 16 GB GPU 的基准任务、各 5 次试验，匹配 FTT 的微调比较支持部分预训练增益，CatBoost 整体更强且另有 20 任务无法纳入。表格迁移不替代目标表适配。

### [Multi-Prompt with Depth Partitioned Cross-Modal Learning](https://arxiv.org/abs/2305.06221v1)

v1 §3/4 的 11 个已见到未见类实验，固定受测 CLIP，提示数超过 4 后作者报告未见类回落；手写提示 ensemble 改善 10/11 个新类结果、已见类均值反而略降。不是视觉深度、手写 prompt 或提示条数的全面析因。

### [Incorporating Structured Representations into Pretrained Vision & Language Models Using Scene Graphs](https://arxiv.org/abs/2305.06343v1)

v1 §4.5/表 4 的 Winoground BLIP Group 15.0，仅加图转文本 15.2，加足图监督与视觉 token 至 21.5；对照的零样本分类从原 49.0 到 48.0。这个增量不能外推所有关系、对象和图文任务，也不能从图标注与评价共享部分来源推出跨域鲁棒。

### [ANALOGYKB: Unlocking Analogical Reasoning of Language Models with A Million-scale Knowledge Base](https://arxiv.org/abs/2305.05994v1)

v1 §4.1 图 4 不是单纯扩大数据池：RoBERTa-Large 在相同样本量下比较真实关系、仅同关系及非类比伪对，按论文的类比识别结果，完整关系覆盖有益；图 5 分开 T5 数据规模与模型规模并单列追加 E-KAR 的设置。结论限类比识别基准和图谱派生数据；没有对任意组合推理或生成情境的证明。

### [ChinaOpen: A Dataset for Open-world Multimodal Learning](https://arxiv.org/abs/2305.05880v1)

v1 §5 表 5 的英中检索模型还变更了分辨率、骨干和训练来源，不能归因单一语言；表 6 方可固定 GIT 与相同样本数对照同站点过滤 vs 随机 Bilibili：人工描述评价下，BLEU4/METEOR/CIDEr 的均值 42.1 vs 33.7；用户标题评价下是 5.0 vs 3.8。两条任务用的目标不同，不等幅合并；不把整套清洗归因单一规则。

### [QAMPARI: An Open-domain Question Answering Benchmark for Questions with Many Answers from Multiple Paragraphs](https://arxiv.org/abs/2205.12665v3)

同期 `Replace #372` 只审 v3 的新证据。§3 扩 200 个测试问题的 gold 列表后各读者 precision 上升但相对排名不变；§4/附录 G 在开发集给同架构读者 gold passages，FiD-MT recall 仍为 47.5，PIG-MT 为 71.5。即使检索证据可用，读者也可能不能提取足量答案；不同 reader 架构不作等预算排名，oracle 输出不能当线上召回。原 v2 已有 alias-aware 的集合评价和证据召回定义，不重领为 v3。Ch76 已区分候选出现、证据充分和实际回答，不再报告同一机制为书稿缺口。

## 5. 缺口与下一步

- 本窗终态保留：Anthropic 100K 官网正文时间字段须有可复核的本窗网页回放、原发布事件或可信字段精度支持才能定点重开；§2 未恢复的机构目录仅在取得带日期的首方目录或具名技术正文后定点重开。不用于正面证据、Books 或无遗漏判断。Hunyuan 仍暂停，仅按用户重新授权恢复。
- 窗外线索：有日期证据的 Anthropic 官方发布和 beta 定价帖属于北京时间 05-12，留给 05-13 日报，不由本窗假定文章全球首发时间。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230512/FINAL_INDEPENDENT.md)核对实际 arXiv 日榜、PaLM 2 的同期作者原报告、14 项的主要证据与 Books 决定、QAMPARI 重要修订及代表性排除。FastServe 的 [PRE](../_sources/daily-20230512/FASTSERVE_PRE_INDEPENDENT.md) 与 Popper 的[实际 POST](../_sources/daily-20230512/FASTSERVE_POST_INDEPENDENT.md)均通过。V3 格式与一致性校验通过，不代语义验收。
