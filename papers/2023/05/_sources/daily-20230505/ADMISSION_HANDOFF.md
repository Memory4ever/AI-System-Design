# 2023-05-05：05-04 来源窗作者停点

北京时间源窗为 05-04，UTC 半开 `[2023-05-03T16:00:00Z,2023-05-04T16:00:00Z)`。状态：仅首批筛选，不是报告完成。

- [实际 03:35:07Z arXiv 公告](https://web.archive.org/web/20230504033507id_/https://arxiv.org/list/cs/new)三段都是 Thu 4 May，274 New、44 Cross、178 Replace，共 496；原件 `/tmp/asd-may01-10/cs-20230504033507.html`。按约定 12 分类及模型、评测、推理/训练系统、多模态/生成、Agent/RAG 筛；[DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-03T16%3A00%3A00Z%20TO%202023-05-04T16%3A00%3A00Z%5D&page%5Bsize%5D=150)五页 670 条跨领域记录、55 主题线索，不以登记元数据代历史公告题摘。
- [Google 作者博文](https://research.google/blog/indoorsim-to-outdoorreal-learning-to-navigate-outdoors-without-any-outdoor-experience/)的 [当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-03T16%3A00%3A00Z&published-max=2023-05-04T16%3A00%3A00Z&max-results=50)唯一文章 time `2023-05-03T10:22:00-07:00`，为 05-04 01:22 BJT。正文链接 [IndoorSim-to-OutdoorReal v1](https://arxiv.org/abs/2305.01098v1)，实见 [前一日官方榜单](https://web.archive.org/web/20230503045112id_/https://arxiv.org/list/cs/new) New 的 2305.01098 同题同核心摘要。博客详释已有 Context-Maps 和室内到室外实验，本窗不重复计首发；相关论文在真实 05-03 源窗定点核过，未搬日期。Google Publications 的 HTML 和载荷恢复见下。
- [Anthropic 05-04 官方索引](https://www.anthropic.com/research/distributed-representations-composition-superposition)和[作者原始笔记](https://transformer-circuits.pub/2023/superposition-composition/index.html)均写 05-04。原始公开长期观点，非 [2022 Toy Models](https://transformer-circuits.pub/2022/toy_model/index.html)再发。作者对照正交可组合属性与超位置压缩、指出共现稀疏决定两者能否共存；是新的概念澄清而非新实验。拟 WORLDVIEW-REPRESENTATION，2+1+2=5，须对照 Ch5 已有论证，可能仅报告/已有覆盖，不能写成普适容量定理。
- 机构精确地址 CDX 均有回包，除了 Google Pubs 单一地址，其余 OpenAI Research、Anthropic Research、旧 DeepMind Publications、旧 FAIR、Qwen、DeepSeek、Kimi、智谱、ERNIE、MiniMax 无捕获。OpenAI News 1492 条 RSS 按 BJT 此日 0；ChatGLM 368/ERNIE legacy 512 可达提交此日均 0。不能推出机构全部资料为零。Hunyuan 不访问。

## 已读当期完整题摘的具名校准提议

- [PCP 01711](https://arxiv.org/abs/2305.01711v1)：普通继续预训在句对和 prompt FT 可退步；预训时联入任务模板，查同数据与暴露次数；2+2+2=6，TRAIN-PRETRAINING。
- [KB-BINDER 01750](https://arxiv.org/abs/2305.01750v1)：先生成逻辑结构，后用知识库词项绑定可执行式；查 schema、语言或实体匹配与语义正确分责；2+2+2=6，AGENT-RAG。
- [TIP 01795](https://arxiv.org/abs/2305.01795v1)：双向文本／图像桥连接步骤，查一致性和参考计划人评；2+1+2=5，AGENT-PLANNING，仅普通任务，无实际动作可靠性。
- [NeuroShard 01868](https://arxiv.org/abs/2305.01868v1)：一次训练的估价器给 embedding 列分片搜索，作者公布成本和端到端吞吐，查实测域、代价及规模；2+2+2=6，TRAIN-DISTRIBUTED-TRAINING。
- [SCOTT 01879](https://arxiv.org/abs/2305.01879v1)：对照回答条件形成教师 rationale，再用学生的反事实监督测试是否消费理由；2+2+2=6，TRAIN-SFT，不能证明内部因果忠实。
- [CLAIF 01918](https://arxiv.org/abs/2305.01918v1)：文本对训练由硬正负改细粒度评分，查同样本量与混合人标的差异、错误反馈；2+1+2=5，AGENT-RAG。
- [DiffFacto 01921](https://arxiv.org/abs/2305.01921v1)：部件风格和相对构型分配不同可控变量，以交叉扩散保持部件一致；2+2+2=6，MULTIMODAL-GENERATIVE-PARADIGMS。
- [TempoSum 01951](https://arxiv.org/abs/2305.01951v1)：跨时间窗口核事实过时，基线忠实度改进在未来时段不可靠；3+2+2=7，PLATFORM-EVALUATION-SYSTEM，不能从时间分布直接认泄漏。
- [LRL 02156](https://arxiv.org/abs/2305.02156v1)：从独立打分到生成候选 ID 排序，查同召回集/预算、排序合法性；2+2+2=6，AGENT-RAG。
- [High-Impact Concepts 02160](https://arxiv.org/abs/2305.02160v1)：优化普通文本模型的可解释概念干预影响，验证概念选择与预测支持的差别，非通用解释；2+2+2=6，WORLDVIEW-REPRESENTATION。
- [SMoE 02176](https://arxiv.org/abs/2305.02176v1)：不同 expert 容量与 token 选择，查活跃 FLOPs、总参数及语言分布；2+2+2=6，MODEL-MOE。
- [Label-description 02239](https://arxiv.org/abs/2305.02239v1)：监督只描述 label 不给真实目标语料，改变类别定义和 input 泄漏讨论；2+2+2=6，TRAIN-SFT。
- [Low-data VLM 02297](https://arxiv.org/abs/2305.02297v1)：少标注时自标签依赖同域无标签池；须比较同预算、四任务的边界与噪声；2+2+2=6，MULTIMODAL-REPRESENTATION。
- [Distilling Step-by-Step 02301](https://arxiv.org/abs/2305.02301v1)：把教师文字理由变多任务监督，查同标签的去理由、教师前向预算、770M 与 540B 只有特定任务可比；3+2+2=7，TRAIN-SFT。
- [CodeGen2 02309](https://arxiv.org/abs/2305.02309v1)：普通代码与文字的模型训练，比较 prefix、填充和预训练混比；3+2+2=7，TRAIN-PRETRAINING。排查更早模型/作者正文，仅读正常程序合成，不扩张到漏洞或攻击。
- [Synthetic Documents 02320](https://arxiv.org/abs/2305.02320v1)：固定交叉编码器比较人写/生成训练文档，在 zero-shot 与监督设置方向不同；2+2+2=6，AGENT-RAG，检查事实性和数据不等价。

已读近线：[01855](https://arxiv.org/abs/2305.01855v1)仅限 COCO 图文扩样须短查过滤、数据量消融；[01864](https://arxiv.org/abs/2305.01864v1)音频文本须查同配对和损失对照；[01886](https://arxiv.org/abs/2305.01886v1)静态 GPU 性能预测须核论文早期博士论文原件和可迁移失效，不能以学位材料题合直接准入；[01954](https://arxiv.org/abs/2305.01954v1)时间重排只测情感领域，未见依赖时序逻辑的直接证据；[02105](https://arxiv.org/abs/2305.02105v1)值得核 NULL 错分对照是否超出任务定制；[02265](https://arxiv.org/abs/2305.02265v1)核切片逻辑与普通重排差异；[02279](https://arxiv.org/abs/2305.02279v1)是普通模型层继承，不是生物研究，但须核选择和预算归因；[02317](https://arxiv.org/abs/2305.02317v1)限普通图文补空，待核人评和幻觉反侧。已知范围外或不应阅读的条目不下探。

## 补证

- [Google Pubs 20230503190712](https://web.archive.org/web/20230503190712id_/https://research.google/pubs/)实体为旧 Angular 模板，但内嵌 `publicationsJsonPath`。实读[当窗主脚本 17:58:44Z](https://web.archive.org/web/20230503175844id_/https://research.google/js/main_min_js.js)中 `PublicationsService.init/processData`，确认这里 GET 该路径然后解析 `publications` 数组。[精确载荷 CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fresearch.google%2Fstatic%2Fdata%2Fpublications-f5a16c70a12efcb4fe21934d9791631f58d6603a2f6e8441a06861fddf3cf601.json&from=20230503160000&to=20230504155959&matchType=exact&output=json)唯一当窗 [05-03T19:06:45Z JSON 原件](https://web.archive.org/web/20230503190645id_/https://research.google/static/data/publications-f5a16c70a12efcb4fe21934d9791631f58d6603a2f6e8441a06861fddf3cf601.json)实际 200、Memento 同时刻；JSON 本体共 15,081 条。先只检查结构与年份：178 条 2023 中 176 条标 `is_google`，字段无发布时间，BibTeX 也无 month；整库不扩为逐项题摘审阅。05-01 18:50:06Z 捕获同 URL 的 CDX 载荷摘要同为 `K4PKRUQTS3UDVNZWEYV3LBCWQB3WOLAT`，故两捕获未显示目录差异，并非窗口全天无发布。精确路径 live 404；后续仅用真实日粒度日志、定日具名原文或历史可靠同源时间来归属。原件副本 `/tmp/asd-may01-10/0504/google-publications-replay.json.gz`。
- [Ch5 分布式表示与 Superposition](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#分布式表示与-superposition)已有 (1,0)、(0,1)、对角第三方向同表示碰撞的例子；是否能在稀疏支持下多写 feature、共同激活会不会串扰都已分开，另有读出资格。Olah 的色/形玩具码澄清没有跨模型证据，不建议补 Books。拟采用处置为已有覆盖，待独立准入和证据；也可由复核按概念澄清的实际增量关闭。
- 同期 arXiv 公告主题自动线索 New/Cross/Replace 为 50/2/20，只缩池不作采纳。精确 CDX 最近恢复 UTC 00:00–15:59:59 为一项，即已读取的 03:35:07。

从这个停点恢复：核 Meta 旧目录与候选更早版本，再按实际校准推进精确 v1；Replace 优先扫 Computation vs. Communication、DiffFit、Search-in-the-Chain、Uni-Modal Feature 等改变贡献判断的版本关系。不继承本表为审阅或 Books 完成。
