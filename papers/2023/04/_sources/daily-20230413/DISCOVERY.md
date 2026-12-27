# 2023-04-13 Daily：04-12 北京时间首批校准包

## 日期与发现

- 只处理 `[2023-04-11T16:00:00Z,2023-04-12T16:00:00Z)`。使用 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230412&to=20230412&output=json&filter=statuscode:200)的真实捕获 [20230412011128 原始 CS 公告](https://web.archive.org/web/20230412011128id_/https://arxiv.org/list/cs/new)。页面三段头均为 `Wed, 12 Apr 23`，首次 304，跨列 37，替换 190，首尾都是 1–531。周二 20:00 EDT 的名义期是周三北京时间；首公告证据是实际榜头，不是时刻推断。
- 主题限十二类 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，组合训练、适配、生成、多卡及运行时、新能力的受限对照；筛选工具按同义标题和类别产生主题线索，再对不触发边界的可能项读完整同期榜摘要。这里不把 531 条当作待逐篇关闭数量。AI for Science、受限主题与领域预测不下钻。
- Blogger 04-12 BJT 日切片唯一记录为医学影像应用，原始时间 `2023-04-11T11:22:00.002-07:00`，换算北京 04-12 02:22。只用标题与栏目作领域范围排除，不下钻医学内容。OpenAI News RSS 1492 条该窗无。
- Databricks 的 Dolly 2.0 [作者公告](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm)实际页面日期为美西 04-11，结构化 `datePublished=2023-04-12T06:15:00+0000` 即北京 04-12 14:15。读核心训练数据、权重及制备条件；下表的发布提案不采用行业首个、成效或合规保证。

## 首批准入及作者审阅

| ID | 约束到原文差额 | 书稿比较 owner |
| --- | --- | --- |
| [2304.05301](https://arxiv.org/abs/2304.05301v1) TACOS | 简单规则 topology 能手写 collective，拓扑不规则则用实际图和带宽约束合成 schedule；必须核验模拟与硬件、相同工作负载、调度时间和比较对象。 | `TRAIN-DISTRIBUTED-TRAINING` Ch36，技术执行与拓扑 |
| [2304.05302](https://arxiv.org/abs/2304.05302v1) RRHF | 在线多模型优化难实施时，比较已采的多个候选，在一次训练中以排序损失约束响应概率；不把 offline 处理等同在线探索或稳健等价。 | `TRAIN-RLHF` Ch31，PPO 不是本项 owner |
| [2304.05128](https://arxiv.org/abs/2304.05128v1) Self-Debugging | 只从头多采样忽略失败产物的信息；解释或测试反馈辅助修复生成代码，需分无测试与有测试、同预算和每轮执行成本。 | `AGENT-REFLECTION` Ch80，普通编程任务，不涉及利用 |
| [2304.04795](https://arxiv.org/abs/2304.04795v1) 在线 TTA 评价 | 离线按样本计分忽略在线适配因慢而错过输入；固定到达率、不同适配成本造成不同数据可见性，可能颠倒排序。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.04820](https://arxiv.org/abs/2304.04820v1) Binary Latent Diffusion | 码本索引换独立二进制位码与 Bernoulli 扩散，改变 tokenizer 和采样状态；核重构、生成与规模条件不同。 | `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；Ch23 只必要交接 |
| [2304.04947](https://arxiv.org/abs/2304.04947v1) CoDA | 参数高效并不自动减少 dense 主体执行；adapter 门同时决定哪些 token 用快路径，核实际硬件/长度/质量反侧。 | `TRAIN-LORA` Ch30 的 PEFT 对照，区分权重更新与执行 |
| [2304.04907](https://arxiv.org/abs/2304.04907v1) VLN-SIG | 只看当前可达候选对长路径受限，下一视角特征作为目标训练计划消费者；核训练辅助监督与推理路径、不是像素世界观替代。 | `MULTIMODAL-EMBODIED-VLA` Ch26 |
| [2304.05173](https://arxiv.org/abs/2304.05173v1) 检索增强视觉识别 | 固定分类参数不能覆盖长尾，读外部图文样本并注意力筛掉不相关近邻；核大库和读取权重的独立贡献、原图/标签条件与全成本。 | `MULTIMODAL-REPRESENTATION` Ch23 |
| [2304.05390](https://arxiv.org/abs/2304.05390v1) HRS-Bench | FID/单平均不能代理条件满足；计数、文字和情感列为独立错误切片，必须看人工一致性的样本与代理误判。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.05391](https://arxiv.org/abs/2304.05391v1) Dollar Street 因素证据 | 地区和收入差距不能直接定位机制，标注纹理/遮挡/光照因素并诊断分布；有限干预不能把相关性写成地理因果。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [Dolly 2.0 作者发布](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm) | 跟随训练样本来源选择（自建人工示范替代借用生成样本），数据、训练和权重发布身份分清；检查许可声明与具体制品，不将数据差异/基础模型同时变化当同模型收益。 | `TRAIN-DATA` Ch27，具体发布事实不替法律判断 |

代表性排除，已读全摘要：[2304.05263](https://arxiv.org/abs/2304.05263)迁移模板和 verbalizer 至新闻点击推荐，未证明新基础模型机制或评价失效；[医疗应用 Atom 条目](https://research.google/blog/developing-an-aging-clock-using-deep-learning-on-retinal-images/)只看标题与日期，ROADMAP 暂缓领域应用。进一步定点：[2304.04991](https://arxiv.org/abs/2304.04991v1)共享模块/score 的 ASR 机制是否改变独立推断选择，[2304.04926](https://arxiv.org/abs/2304.04926v1)patch 的一次寿命预测相对逐层 decision 的可比负载，[2304.05253](https://arxiv.org/abs/2304.05253v1)同一语言模型兼任对话生成与评分的混杂，[2304.04836](https://arxiv.org/abs/2304.04836v1)对话条件生成标识的固定 pool 限制，[2304.04968](https://arxiv.org/abs/2304.04968v1)因正负提示耦合造成的调整是否独立可核。受限科学内容不纳入。

其他官源：同窗精确 CDX 参数 `from=20230411160000`、`to=20230412155959`、`statuscode:200`、`limit=12`。Anthropic Research 原尝试重放 TLS 失败，后由主协调恢复 [20230412150709](https://web.archive.org/web/20230412150709id_/https://www.anthropic.com/research) 并由作者复读[原始 HTML](anthropic-research.20230412150709.html.gz)。78,506 字节，解压 SHA-256 `daddaef6ff8a81e15486d6f5158ceb819d9147f0637c73231a671b2287d05c8c`，标题 Research | Anthropic；去脚本和样式的可见日期列表首条为 2023-03-16 Privileged Bases；页头另见 2022-04-12 RLHF，不是本窗。其 News、OpenAI Research、Google Publications、DeepMind Research/Blog、Meta 新旧 Research、Qwen、DeepSeek、Kimi、智谱、Seed、文心与 MiniMax 中英文查询 200 空，均不代表机构零事件。

主协调已独立读 10 项学术题摘与 Dolly 具名公告，确认首批准入，并指出五个临界项应核候选池、一次寿命预测、负方向重叠、同角色人评以及 attention 执行差额。[报告 §4](../../13/README.md#4-证据与知识整合)记录作者实际精确版审阅、结论和 Books 处置；这不是 §6 终审。

## 具名恢复和修订

- Seed [2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)，`x-tt-locale` US/CN 分别配 `article_type` 1/2；11/0/0/0、无下一页。11 个 `ArticleMeta.PublishDate` 毫秒转北京时间，本窗 0，最近两界 2023-02-20 与 2023-05-25。不替旧站点未恢复目录。
- ChatGLM-6B [主支提交日索引](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?sha=main&since=2023-04-11T16%3A00%3A00Z&until=2023-04-12T15%3A59%3A59Z&per_page=100)返回 12；[PR #526 原对象](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/526)显示窗内合并、窗前提报，只加 community web 项目链接。抽查 [前缀长度说明](https://github.com/zai-org/ChatGLM-6B/commit/da626f8b232884b3848eb5a892d58937a8211cfd.patch)是文档提示，[删除量化示例](https://github.com/zai-org/ChatGLM-6B/commit/7410cacd911dd73c94b8e68932ffc50ea4f6acc3.patch)只证撤去英文例子，不证制品下架，[bot 补丁](https://github.com/zai-org/ChatGLM-6B/commit/e570c166fe642c04152b130d4987d611eb24f10c.patch)是现有模型的应用层适配，未改底层执行。这三类按补丁内容排除，不将提交时间写作公网发布。
- 重点 Replace ：[LCD v1](https://arxiv.org/html/2210.15629v1) → [v2](https://arxiv.org/html/2210.15629v2)提供重要新增的高低层接口与新长程对照，正式列同一家族重要修订；不能用后续 v3/v4 覆盖它。同期 Replace + 版本史锁 v2。
- [MENLI v3/v4](https://arxiv.org/abs/2208.07316v4)、[Prophet Attention v1/v2](https://arxiv.org/abs/2210.10914v2)、[Decoupled Retrieval Classification v1/v2](https://arxiv.org/abs/2303.13065v2)、[Parameter-efficient Deepening v1/v2](https://arxiv.org/abs/2303.16753v2)、[Unanswerable Counterfactuals v2/v3/v4](https://arxiv.org/abs/2304.03031v4)直接比精确 arXiv HTML 的正文段落与图表标题，成对相同；不是 PDF 二进制或图像像素逐一审计，未使用后版出现的时间推断准确发布。暂不重复准入；若出现同窗修订确有事实、机制或新反证的原始差额，定点重开。
