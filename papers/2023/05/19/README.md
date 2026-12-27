# Daily Research — 2023-05-19

**规范：** V3
**窗口：** 2023-05-18 ～ 2023-05-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:01:40+08:00

## 1. 结论

SpecInfer 用候选树共享前缀，在一次目标模型前向中验证多条路径；减少前向轮数不等节省所有设备资源。DoReMi 用小代理的相对域损失选固定混料，再在大模型上独立验证；所测 Pile 的步数收益不能代替净算力判断。POPE 将对象真实性拆成可配平的轮询，负例构造会改变答案偏置和相对难度。

本窗 13 个家族均经独立验收，4 项深入（含两项重要修订）、9 项标准。DoReMi 单段已写入 Ch27 并通过独立 POST。RPTQ 的 OPT-175B 分账和 Selfmem 的冻结模型对照均为重要修订，不算家族首次公开；合成数据效用仅支持所测选型边界。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 条按原时区筛，唯一 [iOS 发布](https://openai.com/index/introducing-the-chatgpt-app-for-ios/) 当窗。 | 已检查 | 只是现可读官方 News 范围；原文未给新的 AI 系统机制。 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research) 不能单独裁出 05-18 BJT 的历史目录；已知 100K 公布早于本窗。 | 受阻 | 可裁日期的同期目录或具名模型/Agent 变更正文。 |
| SRC-GOOGLE-AI | [Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-17T16:00:00Z&published-max=2023-05-18T16:00:00Z&max-results=50) 零条；[官网月档](https://research.google/blog/2023/05/) 标 May 18 的 Sparse Video Tubes、PAIR 经 Atom 原字段定到次日 BJT。arXiv 同日 DoReMi 是独立稿，PaLM 2 为前窗已公开。 | 受阻 | Atom 已处理，Pubs / DeepMind 同期目录仍缺。 |
| SRC-META-AI | [Newsroom](https://about.fb.com/news/2023/05/metas-infrastructure-for-ai/) 与 [MTIA 作者原稿日期](https://engineering.fb.com/wp-json/wp/v2/posts/20327?_fields=link,date,date_gmt,title) 分别 16:00:00Z、18:39:30Z，均已越过 05-18 BJT 窗口。 | 受阻 | 两具名事件已裁出日界，不能当本窗全机构零命中。 |
| SRC-QWEN | [04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 早于本窗；不能代替 05-18 的模型、训练、推理版本史。 | 受阻 | 本窗日期可核的原生材料或旧目录。 |
| SRC-DEEPSEEK | [官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai) 的创建字段只界定托管入口，不排除当时其他渠道的模型或技术公开。 | 受阻 | 05-18 BJT 的同期模型、训练、推理目录未恢复。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 不能用其现目录裁本窗。 | 受阻 | 同期原始长上下文/Agent 技术材料。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未启用备选。 | 受阻 | 仅用户重新授权恢复。 |
| SRC-ZAI | [ChatGLM 官方更新](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 的 VisualGLM-6B 公布属上个北京时间自然日。 | 受阻 | 具名发布去重不等于同期 Research 目录已查清。 |
| SRC-BYTEDANCE-SEED | [年度官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客 × US/CN 四响应 11/0/0/0；均无续页，按毫秒 PublishDate 转北京时间，本窗无条。 | 已检查 | 只对当前可见年度接口成立。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/) 现入口不能裁定 05-18 同期范围；[默认分支精确时段](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-17T16:00:00Z&until=2023-05-18T15:59:59Z&per_page=100) 实返 HTTP 403 限流。 | 受阻 | 无提交可读，不是空列表；需本窗官方博客或可读的版本时间记录。 |
| SRC-XIAOMI-MIMO | [小米 2025Q1 原披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)的[港交所同稿](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记载首个开源推理模型 Xiaomi MiMo 于 2025-04 推出，晚于本窗。 | 不适用 | 只判断 MiMo 产品线，不推小米全部研究。 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog) 现入口不能恢复本窗历史正文。 | 受阻 | 可核日期的具名技术发布或同期索引。 |
| SRC-ARXIV | [合并官方原榜](https://web.archive.org/web/20230518021349id_/https://arxiv.org/list/cs/new) 三栏日期 `Thu, 18 May 23`，341/55/190 到 #586；按模型、训练、推理、工具、检索与多模态筛，[重点 Replace](../_sources/daily-20230519/AUTHOR.md#重点版本比较)已与旧版对比。[DataCite](../_sources/daily-20230519/AUTHOR.md#日期与限域) 登记 765/3 页，仅辅助发现和身份。 | 已检查 | 不把 586 条算为主题命中或全球首发；只对约定主题及档案停止位置成立。 |

## 3. 候选与判断

[PaLM 2 的 arXiv v1](https://arxiv.org/abs/2305.10403v1) 与已公开[官方原技术报告](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf)同家族；归属先前 05-11 BJT，和本窗 DoReMi 不混。iOS 官方稿为旧 Whisper 输入接入及产品同步等，没有可核的新模型或系统机制；M3KE 的对照查看同窗侧车。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SpecInfer: Accelerating Generative LLM Serving with Speculative Inference and Token Tree Verification](https://arxiv.org/abs/2305.09781v1) | 2023-05-18 | 前缀树按祖先关系并行验证候选并提交目标路径；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 树、mask 与提交](../../../../books/part-05-inference-system/48-speculative-decoding.md#动态候选树必须编译为-accelerator-safe-commit-plan)。 |
| [DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](https://arxiv.org/abs/2305.10429v1) | 2023-05-18 | 从小代理的相对超额域损失学权重，冻结均值后给大模型重采样；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 配比实验](../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测)，[独立 POST](../_sources/daily-20230519/DOREMI_POST_INDEPENDENT.md)通过。 |
| [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](https://arxiv.org/abs/2305.09731v1) | 2023-05-18 | 分开任务识别和读例子学映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标签设置、模型族与任务难度条件明确，不泛化到所有 ICL。 |
| [Accelerating Transformer Inference for Translation via Parallel Decoding](https://arxiv.org/abs/2305.10427v1) | 2023-05-18 | 通过并行迭代重算 greedy 解的多个位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：译文保持和并行代价限已测模型；不支持任意采样或 LLM 服务延迟。 |
| [Reprompting: Automated Chain-of-Thought Prompt Inference Through Gibbs Sampling](https://arxiv.org/abs/2305.09993v1) | 2023-05-18 | 在训练样例集合迭代选择 CoT 提示，分离离线搜索与测试；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不能忽略迭代和筛选开销。 |
| [COOK: Empowering General-Purpose Language Models with Modular and Collaborative Knowledge](https://arxiv.org/abs/2305.09955v1) | 2023-05-18 | 先检索主题知识模块，再选择生成的卡片交给主模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模块分工有对照，伪生成卡不作独立事实来源。 |
| [Evaluating Object Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2305.10355v1) | 2023-05-18 | POPE 对象存在轮询及多种负例暴露偏置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控对象存在判定不足以覆盖自由生成真实性。 |
| [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250v1) | 2023-05-18 | 时间与强化因子驱动外部记忆检索及留存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有可测受控对话结果，衰减机制单独收益未识别。 |
| [Probing the Role of Positional Information in Vision-Language Models](https://arxiv.org/abs/2305.10046v1) | 2023-05-18 | 定位可解码性和位置词是否影响匹配须分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LXMERT 明示位置通道与受控难负例，非 CLIP 普遍结论。 |
| [Improving Language Model Negotiation with Self-Play and In-Context Learning from AI Feedback](https://arxiv.org/abs/2305.10142v1) | 2023-05-18 | 玩具议价中以点评影响后续条件，拆看报价和失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟反馈不认证现实成交、公平性或自主权限。 |
| [RPTQ: Reorder-based Post-training Quantization for Large Language Models](https://arxiv.org/abs/2304.01089v4) | 2023-05-18 | 重要修订：OPT-175B 与三类显存占比证据，修正只看权重的收益推断；不重复评分。 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 联合 HBM 预算](../../../../books/part-05-inference-system/54-gpu-memory.md#weights-与-kv-的联合-hbm-预算可提交的运行时精度页)，新增历史例证而非规则。 |
| [Lift Yourself Up: Retrieval-augmented Text Generation with Self Memory](https://arxiv.org/abs/2305.02437v2) | 2023-05-18 | 重要修订：增加固定 XGLM few-shot 使用自生成候选的结果；不重复评分。 | 深入完成 | 仅报告：有限译向，选择器仍训练；不将模型生成文本当作外部事实。 |
| [Utility Theory of Synthetic Data Generation](https://arxiv.org/abs/2305.10015v1) | 2023-05-18 | 分开验证特征保真、学习任务效用与模型选择排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：排序结论有模型族、条件标签估计与源分布约束，不能替代真实留出。 |

## 4. 证据与知识整合

### [SpecInfer: Accelerating Generative LLM Serving with Speculative Inference and Token Tree Verification](https://arxiv.org/abs/2305.09781v1)

v1 §4、算法 2、图 3：候选 token 只读同祖先的前缀和正确位置；目标输出沿树匹配，停止时使用目标结果，不能提交旁支 KV。在 §6.1/图 4，AWS g4dn.12xlarge 的四张 T4 16GB 以 FP32、流水并行服务 LLaMA-7B，SSM 另有设备资源。五类 prompts（各至多千条）的平均延迟比约 1.9–2.7×，原文报告同输出序列；不推广为任意采样处理链、并发、尾延时、SLO 或等设备总成本。Ch48 已用实例讲祖先 mask、逻辑位置、对应的 logits 行及接受路径的 KV commit。

### [DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](https://arxiv.org/abs/2305.10429v1)

v1 §2 算法 1：参考与代理同尺寸。代理 minibatch 均匀抽域，按每域 token 数归一相对参考的超额损失以迭代更新域权，再用新域权加权代理损失。冻结轨迹平均域权之后，8B 标准训练按固定域比例重采样，而不是继承代理的在线损失加权。§3–4 图 3/6、表 3：固定 Pile 实验五项 one-shot exact-match 达原 200K 主训练基线约需 75K 步；参考加代理估算为完整 8B 主训练 FLOPs 的 8%，不是所测端到端墙钟。70M 到 280M 有益，1B 代理不继续改善；GLaM 要区分首轮与迭代轮、与下游调过的比例另比。Ch27 单段已实际写入并通过[写后核验](../_sources/daily-20230519/DOREMI_POST_INDEPENDENT.md)，保留各域留出、目标尺度回归与搜索成本。

### [What In-Context Learning “Learns” In-Context: Disentangling Task Recognition and Task Learning](https://arxiv.org/abs/2305.09731v1)

v1 §2–4 图 2–4：GOLD 有真实标签，RANDOM 打乱标签信息，ABSTRACT 保留一致映射但去掉有意义类名，用三类抽象符号和 16 个任务分组对照。模型族和任务难度改变结果，不能将 RANDOM 等价为绝无语义任务线索或把差值按机制直接相加。此文是测量归因，不是同批 Symbol Tuning 的 SFT 方法。

### [Accelerating Transformer Inference for Translation via Parallel Decoding](https://arxiv.org/abs/2305.10427v1)

v1 §3–4 表 1–3：纯 Jacobi 与混合块策略并行提出部分位置并迭代至输出稳定；保持目标 greedy 口径而非引入采样质量近似。Opus CPU 与 mBART50 610M GPU 分测；mBART 跨语言部分有 1.05–1.07× 轮数改进却只 1.01–1.05× 墙钟，不能拿迭代数或并行资源加倍推任意硬件净收益。

### [Reprompting: Automated Chain-of-Thought Prompt Inference Through Gibbs Sampling](https://arxiv.org/abs/2305.09993v1)

v1 §3、脚注 3 与表 1–2：通常从未纳入 BBH 的 BIG-Bench 样例抽 20 条用于搜索；Penguins in a Table 只有 3 条非 BBH 样例，作者另外从 BBH 随机抽 17 条转入训练，不能把这 17 条当未接触题目。Gibbs 与 greedy 搜索的上限分别是 20,000 和 10 iterations，不是两者的实际模型调用次数。离线挑出的推理示例用于测试，表 2 的跨模型迁移不总成功；测试时无需重搜索，不抹去离线模型调用成本。

### [COOK: Empowering General-Purpose Language Models with Modular and Collaborative Knowledge](https://arxiv.org/abs/2305.09955v1)

v1 §3–4 表 1/4：以不同 topic 的小专家或作者所用生成模型产生候选知识卡，再按关联筛选进同一主模型上下文。原 MMLU 有局部受益，Wikipedia-only 对照另用不同协议；模型预算、检索与卡片空间不完全同配。自动生成卡片是中间候选，不具备原文引用的证据权限。

### [Evaluating Object Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2305.10355v1)

v1 §3–4 表 2/4/5：caption CHAIR 对提示敏感，POPE 在 MSCOCO 验证图像上用已标存在与随机、常见、共现难负例轮询；始终答 yes 可有高 recall 且准确率仅半。需并看 precision、F1 与 yes 比例；没有标注对象真值覆盖或自由生成的全句事实保证。

### [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250v1)

v1 §2、表 2：在外部历史上用经历时间及再次被取回强化的权重，再把所选记录作为模型上下文。英中模拟对话分别测 retrieval accuracy、correctness、coherence；用同骨架改变底座时两指标可反向，未直接对照掉时间衰减的同版本系统，故不归因于曲线本身，亦不能证明删除或长期保存策略正确。

### [Probing the Role of Positional Information in Vision-Language Models](https://arxiv.org/abs/2305.10046v1)

v1 §3–5 表 3/4：特定 LXMERT 位置通道经探针仍能高准确读出，简单随机负例的图文匹配也高；换只改位置反义词的负例后，并不显示模型充分利用位置关系。额外训练和估计深度并非与原信息量完全同配，不能推出所有 VLM 都缺或已有空间接地。

### [Improving Language Model Negotiation with Self-Play and In-Context Learning from AI Feedback](https://arxiv.org/abs/2305.10142v1)

v1 §3–5 表 1及多轮成交分析：固定买方，比较同一卖方在不同反馈后的多轮对话，和预先写好的随机人工意见不是同适配预算；有的弱模型不遵守玩具规则。得价提升与拒绝风险须分账，不能把小样本、有限对象的对话评价当作实际代理商业成功或新增能力权限。

### [RPTQ: Reorder-based Post-training Quantization for Large Language Models](https://arxiv.org/abs/2304.01089v4)

原榜 #514，v4 表 3 新列 OPT-175B。同批 1、2048 tokens 的给定内存账，FP16 行 335.4GB，W3A3KV 63.2GB；批 64、8192 tokens 分别 2750.1GB / 593.7GB，不是所有组合都能装进作者实验机器。[v3](https://arxiv.org/pdf/2304.01089v3) 尚无此模型的同表预算与 v4 附录 A.6/表 6 的权重/KV/动态项占比。低位值仍有表示支持和转换成本，内存表不证明 int3 硬件实际低延迟。Ch54 已要求权重和请求 KV 共同入 HBM 预算，且先验配置不等已提交运行状态，不另写相同原则。

### [Lift Yourself Up: Retrieval-augmented Text Generation with Self Memory](https://arxiv.org/abs/2305.02437v2)

原榜 #540。与 [v1](https://arxiv.org/pdf/2305.02437v1) 已有的自候选与微调解释相比，v2 §3–4 表 4 新增固定 XGLM 的 in-context 选择：JRC-Acquis En→De 在 1.7B kNN/Self BLEU 37.87/40.94，7.5B 47.82/48.32，个别规模增益很小。候选池、选例模型训练、重复生成均不能并入「冻结」豁免；检索生成物不具独立出典，不能改写 Ch76 的证据权责或当作净成本改进。

### [Utility Theory of Synthetic Data Generation](https://arxiv.org/abs/2305.10015v1)

原榜 Cross #363。v1 定理 1/3/4 分别处理风险差、特定回归设定与候选模型比较；排序一致性要求条件响应估计一致，且真实模型族之间的风险差足以抵住特征分布偏差。§7.2 图 8 在 10,000 张真实留出图、30 次重复中，两种较弱模型的合成训练显著退步，与合成标签器同规格的模型落差较小；模型族同标签器是重要条件，不是合成图像质量可以忽略。用合成数据先筛候选仍需在真实人口重排，不由此给 LLM 的排序、能力或隐私作保证。

## 5. 缺口与下一步

- 本窗终态保留：§2 中包括 DeepSeek 在内的同期独立组织目录缺失，只在取得实际当窗原始索引或具名可定日的研究、技术博客或精确版本公告时定点重开。不用于正面证据、Books 或无遗漏判断。Hunyuan 仅经用户重新授权恢复。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230519/FINAL_INDEPENDENT.md)核对原榜与各当窗原件、13 个家族、重要版本与代表性排除。Reprompting 的 Penguins 训练拆分例外和迭代上限已按实际原文同步。DoReMi 独立 [PRE](../_sources/daily-20230519/DOREMI_PRE_INDEPENDENT.md)及[实际 POST](../_sources/daily-20230519/DOREMI_POST_INDEPENDENT.md)均通过。V3 格式与一致性校验通过，不代语义验收。
