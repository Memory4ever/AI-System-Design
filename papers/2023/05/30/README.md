# Daily Research — 2023-05-30

**规范：** V3
**窗口：** 2023-05-29 ～ 2023-05-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T13:47:45+08:00

## 1. 结论

两份实存官方公告同列 759 个 ID。[整日独立验收](../_sources/daily-20230530/FINAL_INDEPENDENT.md)通过，40 项均与证据段配对：29 项 v1、11 项重要修订。另有两项同家族排重，21 对 Replace 中 10 对不重计。Ch78 的工具制作与调用分工已实写并通过独立 POST。图文重排与生成是不同读口，少存适配参数也不等于全链便宜。机构同期档缺口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 项按时区筛为当窗零；实读 [05-28 18:25:30Z](https://web.archive.org/web/20230528182530id_/https://openai.com/research/) 与 [05-29 05:21:26Z](https://web.archive.org/web/20230529052126id_/https://openai.com/research/) 同内容 Research 原页，最新可见 05-09 | 已检查 | 仅该 feed 和两次 Research 实体的可见页 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 精确 URL 的原窗 CDX 无 200 行 | 受阻 | 未取得同期实际研究目录；不是零发布 |
| SRC-GOOGLE-AI | [当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-28T16%3A00%3A00Z&published-max=2023-05-29T16%3A00%3A00Z&max-results=50) 0 条；Google Publications、旧 DeepMind Blog 目录精确 CDX 无 200 行 | 受阻 | Atom 只证此博客数据面，不能覆盖两机构全部研究目录 |
| SRC-META-AI | Newsroom 的 Spark 为 `2023-05-30T12:41:22Z`，窗外；[05-28 20:32:55Z](https://web.archive.org/web/20230528203255id_/https://research.facebook.com/) 和 [05-29 05:09:58Z](https://web.archive.org/web/20230529050958id_/https://research.facebook.com/) 实读同六条论文首页入口、三条消息，最晚消息 05-17；#43 另有原榜论文。 | 受阻 | [指定 Publications、Blog 和旧 FAIR 目录缺档](../_sources/daily-20230530/RECOVERY_AUTHOR.md#原实体和停点)，首页不代日级出版 |
| SRC-QWEN | [Qwen 官方博客](https://qwenlm.github.io/)同窗精确 CDX 无 200 行 | 受阻 | 缺当窗原件，不反推项目所有渠道的开始时间 |
| SRC-DEEPSEEK | [官方 DeepSeek 入口](https://www.deepseek.com/)同窗精确 CDX 无 200 行 | 受阻 | 缺当窗研究原件 |
| SRC-MOONSHOT | [Kimi 技术博客](https://platform.kimi.com/blog)同窗精确 CDX 无 200 行 | 受阻 | 缺当窗研究原件 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，不查询 | 受阻 | 仅在用户明确解除暂停后恢复 |
| SRC-ZAI | [ChatGLM-6B 主分支日期页](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-28&until=2023-05-30) 200，两项带原时区的邻日提交均为北京 05-28；[同窗 GitHub API](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-05-28T16%3A00%3A00Z&until=2023-05-29T15%3A59%3A59Z&per_page=100) 200 `[]` | 受阻 | 可关闭该分支本窗针对此来源的提交子查询，尚无机构研究目录 |
| SRC-BYTEDANCE-SEED | [2023 年论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文 US/CN 和博客 US/CN 返回 11/0/0/0，四组终页；`PublishDate` 精确选 05-29 各 0 条 | 已检查 | 当代可见的 2023 年档，不作全历史断言 |
| SRC-BAIDU-ERNIE | [ERNIE develop 日期页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-28&until=2023-05-30) 200 `commitGroups=[]`；[同窗 GitHub API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-05-28T16%3A00%3A00Z&until=2023-05-29T15%3A59%3A59Z&per_page=100) 200 `[]` | 受阻 | 可关闭该分支本窗子查询，不替机构技术博客/研究目录 |
| SRC-XIAOMI-MIMO | [MiMo 官方线](https://mimo.xiaomi.com/)可见该模型线从 2025 开始 | 不适用 | 只限该模型线，不及其他小米研究 |
| SRC-MINIMAX | [MiniMax Research Blog](https://www.minimax.io/blog)同窗精确 CDX 无 200 行 | 受阻 | 缺同期模型/系统研究技术原件 |
| SRC-ARXIV | [`announced Mon, 29 May 23` 双原档](../_sources/daily-20230530/DISCOVERY.md#arxiv-原始公告)同序 759 ID，New 421/Cross 50/Replace 288；DataCite 4 页 923 唯一注册项、471 个 ID 与原榜相交。按 CL/LG/AI、DC/AR/PL/OS/PF、CV/RO、IR/MA 的主线主题做过[定点补检](../_sources/daily-20230530/RECOVERY_AUTHOR.md)，原候选、追加七项及 21 个具名 Replace 均已独核 | 已检查 | 仅实际 CS 公告与约定主题，不把全类变全文队列、登记不替公告；[独立来源停点](../_sources/daily-20230530/RECOVERY_INDEPENDENT.md) |
| 表外：[MegEngine InferLLM](https://github.com/MegEngine/InferLLM) | [PR #22](https://github.com/MegEngine/InferLLM/pull/22)当窗合并，读了原父子版本；限定 GCC SIMD 拼接编译路径，保相同 lane 次序、转换和累加 | 已检查 | 单 PR，经独核仅作兼容性来源事件；未运行构建矩阵或测速度 |

## 3. 候选与判断

[独立准入](../_sources/daily-20230530/ADMISSION_INDEPENDENT.md)与[原八对](../_sources/daily-20230530/REVISIONS_INDEPENDENT.md)、[补核八对](../_sources/daily-20230530/REVISIONS_C_INDEPENDENT.md)、[尾五对](../_sources/daily-20230530/REVISIONS_TAIL_INDEPENDENT.md)按各自范围使用。下表区分当窗 v1 与不重计分的具名重要修订。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [B2T Connection v2](https://arxiv.org/pdf/2206.00330v2) | 2023-05-29 | 重要修订：由旧版至多对称 50+50 层的深度扫描增加到新的 100+100 层专门配方及对照；不重复评分 | 深入完成 | 仅报告：单一翻译设置的训练深度与正则配合，不新增普适 block 结构判断 |
| [Nonparametric Masked Language Modeling v2](https://arxiv.org/pdf/2212.01349v2) | 2023-05-29 | 重要修订：新增同设备上有、无检索的质量与查询吞吐反侧；不重复评分 | 深入完成 | 仅报告：编码器蒙版预测的实例，非生成式服务设计新主张 |
| [Self-Instruct v2](https://arxiv.org/pdf/2212.10560v2) | 2023-05-29 | 重要修订：追加评价人口分开的数据规模试验，以及保留指令和输入只重产输出的质量对照；不重复评分 | 深入完成 | 仅报告：限 GPT3、具名测试与当时的教师；不把某一规模作配方 |
| [ZeroQuant-V2 v3](https://arxiv.org/pdf/2303.08302v3) | 2023-05-29 | 重要修订：在原 PTQ 研究后新增对已量化权重残差的低秩补偿及反侧；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 修正预算](../../../../books/part-05-inference-system/49-tensorrt-llm.md#修正预算要同时绑定-rank位宽与校准顺序)明确区分量化后再拟合、联合构建和因子位宽；本次仅保留有限 PPL |
| [Abstractors v2](https://arxiv.org/pdf/2304.00195v2) | 2023-05-29 | 重要修订：新分开测留出对象的加性噪声和随机线性变换，保强扰动双反例；不重复评分 | 深入完成 | 仅报告：合成排序实验，不能推出跨对象语义或生产鲁棒性 |
| [Large Language Models as Tool Makers](https://arxiv.org/pdf/2305.17126v1) | 2023-05-29 | 制备、验收与在线使用分离；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新)已实写并通过[独立 POST](../_sources/daily-20230530/LATM_POST_INDEPENDENT.md)。 |
| [AlignScore](https://arxiv.org/pdf/2305.16739v1) | 2023-05-29 | 多监督信号合训独立文本对齐模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已分来源支持与事实，AUC 不给新门限。 |
| [Backpack Language Models](https://arxiv.org/pdf/2305.16765v1) | 2023-05-29 | 固定词义向量与上下文加权分离，提供局部干预读口；3 + 2 + 2 = 7 | 深入完成 | 仅报告：改的是输出读出而非 Ch12 输入接口，所测配置不足以改 Ch18，见[独立判断](../_sources/daily-20230530/BATCH_A_INDEPENDENT.md)。 |
| [A Closer Look at In-Context Learning under Distribution Shifts](https://arxiv.org/pdf/2305.16704v1) | 2023-05-29 | 同样出现 ICL 的模型在轻、重位移下退化不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成回归不改 Ch4 对现实数据的分布判断。 |
| [Randomized Positional Encodings Boost Length Generalization of Transformers](https://arxiv.org/pdf/2305.16843v1) | 2023-05-29 | 有序坐标子集改变训练间距，不增加实际内容；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#多轴与结构坐标需要显式身份)已有随机间距与推理支持的分验；不重写。 |
| [DPOK: Reinforcement Learning for Fine-tuning Text-to-Image Diffusion Models](https://arxiv.org/pdf/2305.16381v1) | 2023-05-29 | 在线采当前去噪轨迹做带 KL 的策略更新；3 + 2 + 2 = 7 | 深入完成 | 仅报告：所测奖励与 LoRA 配方不改 Ch24 对全生成成本和质量的判据。 |
| [A Mechanism for Sample-Efficient In-Context Learning for Sparse Retrieval Tasks](https://arxiv.org/pdf/2305.17040v1) | 2023-05-29 | 分隔、稀疏假设与读出分别构造；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch4 已分形式可构造和实际训练行为。 |
| [Few-shot Fine-tuning vs. In-context Learning](https://arxiv.org/pdf/2305.16938v1) | 2023-05-29 | 同架构、尺度和样例数复核两途径真实域外差额；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch29 不因有限分类指标选择默认适配路径。 |
| [On the Tool Manipulation Capability of Open-source Large Language Models](https://arxiv.org/pdf/2305.16504v1) | 2023-05-29 | 生成数据、演示检索与格式约束抑制不同工具调用失败；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#tool-name-的选择时点与合法性是两件事)已分选择、参数合同与执行门，普通接口实证仅报告。 |
| [MixCE](https://arxiv.org/pdf/2305.16958v1) | 2023-05-29 | 正反 CE 混合改变质量与覆盖的训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28 不以有限数据分布代理指定目标权重或解码。 |
| [AdaPlanner](https://arxiv.org/pdf/2305.16653v1) | 2023-05-29 | 区分计划内修正、越界重规划和历史成功示例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79 计划与真实反馈分工不因普通模拟器原型替换。 |
| [Learning and Leveraging Verifiers](https://arxiv.org/pdf/2305.17077v1) | 2023-05-29 | 独立预测动作适用性，改变同候选预算下的非法中间态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实)已明确学习验证只裁候选、不提交事实。 |
| [Segmented Recurrent Transformer](https://arxiv.org/pdf/2305.16340v1) | 2023-05-29 | 段内保显式读，跨段递推 KV 乘积摘要；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#在固定状态与完整历史之间选择保存粒度)已分固定状态与全历史，有限摘要比对不改默认选型。 |
| [Scan and Snap](https://arxiv.org/pdf/2305.16380v1) | 2023-05-29 | 分开读出与注意学习速度，观测渐进选择和较晚冻结；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch4 的受限动态诊断不推广为深层模型规律。 |
| [Are Diffusion Models Vision-and-Language Reasoners?](https://arxiv.org/pdf/2305.16397v1) | 2023-05-29 | 用去噪误差作为匹配读口，按反例、采样预算评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的匹配与任务效用分离仍适用，未证通用视觉推理或等费优势。 |
| [Bridging the Domain Gaps in Context Representations for k-Nearest Neighbor Machine Translation](https://arxiv.org/pdf/2305.16599v1) | 2023-05-29 | 保运行查询，离线修正库键并保来源表示约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 的表示/索引身份不变成 kNN 翻译的默认迁移策略。 |
| [Generalizing Adam To Manifolds](https://arxiv.org/pdf/2305.16901v1) | 2023-05-29 | 在公共切空间表示中积累 Adam 统计，再以回缩维持约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28 已分正交可行性和数值/成本验收，不能由 epoch 曲线改默认优化器。 |
| [Accelerating Diffusion Models for Inverse Problems through Shortcut Sampling](https://arxiv.org/pdf/2305.16965v1) | 2023-05-29 | 先由观测取中间态，再回投影保持测量一致，区别于机械减步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限 Ch24 已有的恢复接口权衡，不推不同算子与语料或墙钟优势。 |
| [Zero-shot Visual Question Answering with Language Model Feedback](https://arxiv.org/pdf/2305.17006v1) | 2023-05-29 | 由下游预测器选训练描述并提供奖励，重塑可回答信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的读口与真实视觉证据分开，不能由答题分数为描述签真值。 |
| [On the Computational Power of Decoder-Only Transformer Language Models](https://arxiv.org/pdf/2305.17026v1) | 2023-05-29 | 固定宽度形式构造与可增长序列分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch18 不将理论构造当有限上下文、精度或可训练性承诺。 |
| [Prompt Evolution for Generative AI: A Classifier-Guided Approach](https://arxiv.org/pdf/2305.16347v1) | 2023-05-29 | 等样本数用分类反馈择后续候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 不从同搜索量尺推独立人类偏好或全部费用。 |
| [Neural Architecture Search for Parameter-Efficient Fine-tuning](https://arxiv.org/pdf/2305.16597v1) | 2023-05-29 | 同可训练参数比较结构化、非结构化适配的可选空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29 不将一个 GLUE dev 切片转成新默认适配器或硬件结论。 |
| [Pre-trained Language Models Can be Fully Zero-Shot Learners v2](https://arxiv.org/pdf/2212.06950v2) | 2023-05-29 | 重要修订：增加标签邻域读出的真实多选题对照；不重复评分 | 深入完成 | 仅报告：不同底座和提示预算，非一般常识推理保证。 |
| [Rarely a problem? v2](https://arxiv.org/pdf/2212.08700v2) | 2023-05-29 | 重要修订：加入并计入句末标点，对规模排序提供口径反例；不重复评分 | 深入完成 | 仅报告：受测候选词与概率统计，不建跨任务尺度律。 |
| [VAWI v2](https://arxiv.org/pdf/2212.07937v2) | 2023-05-29 | 重要修订：补冻结与更新视觉文本编码器的方案比较；不重复评分 | 深入完成 | 仅报告：在受测纯文本下游任务保初始化和训练条件，不外推在线成本。 |
| [VGAMT v2](https://arxiv.org/pdf/2212.10140v2) | 2023-05-29 | 重要修订：把对比消歧任务从判别候选扩到实际生成；不重复评分 | 深入完成 | 仅报告：保生成端反例，不推任意翻译借图消歧。 |
| [DA-Fusion v2](https://arxiv.org/pdf/2302.07944v2) | 2023-05-29 | 重要修订：生成器类别知识不同的隔离对照改变增广结论；不重复评分 | 深入完成 | 仅报告：原型的普通视觉污染核对，不另立数据规则或其他用途。 |
| [On Calibrating Diffusion Probabilistic Models v2](https://arxiv.org/pdf/2302.10688v2) | 2023-05-29 | 重要修订：明示条件统计覆盖与 likelihood/FID 分离；不重复评分 | 深入完成 | 仅报告：受测无条件对照不能签条件化校准。 |
| [Emergent Agentic Transformer from Chain of Hindsight Experience](https://arxiv.org/pdf/2305.16554v1) | 2023-05-29 | 训练与推理用多条普通轨迹作历史支持，不等在线更新权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测普通模拟，不改变可信工具权限、在线预算或安全约束。 |
| [LANISTR](https://arxiv.org/pdf/2305.16556v1) | 2023-05-29 | 保留原生表格编码并训练缺模态下的融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限公开电商数据，不把转文本、预训及融合的共变变成普遍选型。 |
| [Beyond Chain-of-Thought, Effective Graph-of-Thought Reasoning in Large Language Models](https://arxiv.org/pdf/2305.16582v1) | 2023-05-29 | 增加图编码器和门控融合，并与随机图作有限对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图表示与模型内部推理不同，跨表参数口径不齐。 |
| [Parameter-Efficient Fine-Tuning without Introducing New Latency](https://arxiv.org/pdf/2305.16742v1) | 2023-05-29 | 共享稀疏 mask 与导出权重的适配各自改变预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：存储、更新和实际推理时间分验，不由导出形式批准线上性能。 |
| [Negative-prompt Inversion](https://arxiv.org/pdf/2305.16807v1) | 2023-05-29 | 以无逐图优化的逆过程换墙钟，但重建质量也变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通图像复原限原分辨率、步数及质量阈值。 |
| [TranSFormer](https://arxiv.org/pdf/2305.16982v1) | 2023-05-29 | 同输出保子词，增加较窄字符输入通路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限翻译对照，参数、算量和输入粒度共同变化。 |
| [Inverse Dynamics Pretraining Learns Good Representations for Multitask Imitation](https://arxiv.org/pdf/2305.16985v1) | 2023-05-29 | 从前后观察回归动作，比较低数据下的表示迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只限普通模拟和后续演示，不能代物理环境验收。 |

## 4. 证据与知识整合

### [B2T Connection v2](https://arxiv.org/pdf/2206.00330v2)

原榜 Replace #511。v1 App.C 的 100 是编码器与解码器**总层数**（50+50），该旧网格在 18+18 后未改善，并已报告较深组合的验证过拟合。v2 §6.1/Table 2 和 App.C.1–2 才新增 100+100：WMT 英德 `newstest2010–2016` 平均 BLEU B2T 28.00、Pre-LN 27.29，Post-LN 未训练成功。相对旧浅配方改变 dropout、初始化、裁剪及更新数，不能把新深度结果全归残差结构。App.C.2 的减 batch 伴 DeepNet 发散只是作者的具名配置，非 DeepNet 普遍不可训。保该反例及训练算力与调参费用，不从 BLEU 推扩大 decoder-only 或推理收益。

### [Nonparametric Masked Language Modeling v2](https://arxiv.org/pdf/2212.01349v2)

原榜 Replace #587。v1 §§3/5/6 已有非参数读出及下游质量；v2 Table 4/Limitations 新增查询计时。Subj、15M 语料、单 Quadro GP100 上，同标称参数量的 RoBERTa 不搜库准确率 67.6、36.36 查询/s；FAISS NPM 75.5、7.63 查询/s，不能只报质量提升。NQ 的 810M 条件切换到稀疏索引和精确内积，大 OPT 对照的规模和检索管线都不同；不与 Subj 合并或解读为检索质效的纯因果。索引构建/驻留、搜索参数、batch/并发完整口径未由该表交代，且主研究是零样本预测，未测自回归 serving、尾延迟与同质量吞吐。

### [Self-Instruct v2](https://arxiv.org/pdf/2212.10560v2)

原榜 Replace #608。v1 §§4–6 已有合成管线及跨任务、252 条用户导向指令的实验，未有 v2 §4.5/Fig.7 这两个子试验：从同一生成集取不同指令数继续训练 GPT3，252 条人评所见增益约到 16K 变平，而 SUPERNI 的增益在几百条附近已趋平；固定指令和输入、改用 InstructGPT003 重产输出后再训，论文在前一评价人口记录较好的结果。这区分扩展任务集和改写监督，不是固定有效 token/训练步数的单因素因果，也不把不同评价量尺混报。生成、教师输出、人评与训练都计费；单任务混合、教师及评分规约不是普遍规模处方。

### [ZeroQuant-V2 v3](https://arxiv.org/pdf/2303.08302v3)

原榜 Replace #660。v2 §§4–6 已比较组粒度、位宽及既有 PTQ，不含 LoRC。v3 §5/Table 7–9 追加对 `W−Ŵ` 拟合截断 SVD、保留量化主体加低秩残差，而非适配下游任务的 LoRA。GPTQ W3A16、逐行组量化的 BLOOM-176B 在该 PPL 口径从 49.46 到 11.30；原已采用 256 分组时为 11.13 到 11.08，优势不能脱离未补偿产物的粒度。Table 7 同样有微弱逆向切片（OPT-13B 分组 W4A16 11.28→11.29）；Table 8 的 FP16/INT8 因子接近限部分 W4A16 OPT。SVD/因子位宽、额外存储与运行路径本身要付费，原文未实测完整低位服务，不能宣称净节省或 TensorRT-LLM 原生能力。Ch49 现有窄节已把独立 PTQ 后补偿作为和联合构建不同的保留分支，并对 rank/实际字节/双路径计费，不需加段。

### [Abstractors v2](https://arxiv.org/pdf/2304.00195v2)

原榜 Replace #666。v1 §4.4 已讨论符号传递的抗噪，后文也有合成排序和预训练，不能重算为 v2 创新。v2 §4.2/4.4、PDF Fig.2e/f 在 3,000 条未扰动排序训练序列后，仅对留出输入分别加高斯噪声、施加共享随机线性变换，每个强度 5 次；保同结构改回普通 cross-attention 的消融和普通 Transformer。两图中关系读出曲线下降较晚，但强扰动下三者近零；该训练对象、分布变换和置信带不能换成现实域移或任意变换不变性，作者的内积解释也不承担这个保证。保规定输入、扰动回归及训练/比较费用；暂无跨任务足够强的设计修正需要 Books 改动。

### [Large Language Models as Tool Makers](https://arxiv.org/pdf/2305.17126v1)

New #418，v1 §§3–4/Tables 2–4。Word Sorting 中同一便宜模型的 CoT／消费已制备工具为 59.2／98.3；同一工具交 GPT-4 消费为 99.1。§4.4 的 94%±2% 是已知六类的工具辨别，95%±4% 是能否识别需制作的样本，两者都非端到端正确率或真实流量命中。Table 2 的 `O(nc+C)` 是调用近似，制作重试、独立测试、路由、执行与回退须真计费。只核无副作用普通任务，未执行原代码。[Ch78 实际 POST](../_sources/daily-20230530/LATM_POST_INDEPENDENT.md)确认单段及相邻权限约束。

### [AlignScore](https://arxiv.org/pdf/2305.16739v1)

New #216，v1 §§3–4/Tables 1–4、Fig.5。合训多类文本对齐监督；长源文本分块与声明逐句配对，局部高匹配不保证全篇无矛盾。SummaC 的 base/large 平均 AUC-ROC 为 87.4／88.6，XSumFaith 列却为 79.4／75.8。TRUE、SummaC 和人评相关是不同人口与读数，不能当跨域真值或固定放行门槛。

### [Backpack Language Models](https://arxiv.org/pdf/2305.16765v1)

New #232，v1 §§2–6/Tables 2、4。词形的多份向量不由当前句子改写，非负上下文系数让其进入输出词分布，不只是输入多查几行。Small Backpack 170M（上下文 Transformer 124M）与 124M Transformer 同 100k 步、500K token batch，OpenWebText PPL 20.1／20.2，BLiMP 76.3／81.9。词法相似、局部重权干预和整体语言建模不能互证，更不证明唯一词义、无副作用编辑或同参数同算力。

### [A Closer Look at In-Context Learning under Distribution Shifts](https://arxiv.org/pdf/2305.16704v1)

New #203，v1 §§3–4/Figs.1–2。合成 10 维线性回归，set-MLP 与 Transformer 域内都随示例改善，后者较接近 OLS；无噪声 Fig.1 将 `μ=0`、`2·1`、`4·1` 分开，强位移下两模型均退。记录噪声、任务系数和学习器，不能从低误差反推实际内部算法或自然语言 OOD。

### [Randomized Positional Encodings Boost Length Generalization of Transformers](https://arxiv.org/pdf/2305.16843v1)

New #273，v1 §§3–5/Table 1、Fig.2、App.B。固定实际 token 数，从更长整数位置表无放回抽取并排序，推理回常规顺序坐标。训练上限 40、测试到 500、抽样跨度上限 2048；Table 1 Missing Duplicate 原相对／随机相对为 54.0／100.0，是按 10 seed、3 学习率择优后的测试长度均值。Parity Check 多数格仍近随机，单任务 Fig.2 不签净训练加速和自然文本有效窗；也不继承 Ch13 连续坐标方案的 KV 推断。

### [DPOK: Reinforcement Learning for Fine-tuning Text-to-Image Diffusion Models](https://arxiv.org/pdf/2305.16381v1)

New #44，v1 §§3–5/Algorithms 1–2/Figs.3–4/Table 1。固定 Stable Diffusion v1.5 底座、UNet LoRA，从当前模型采逆向轨迹，以终图评分及相对基座的逐步 KL 更新，区别于固定样本重权监督。Fig.3 两种代理各取每模型 50 样本，Fig.4 的 KL 消融限单 prompt。ImageReward 来自人类评价训练，但不等本比较独立人评；参考模型调用、完整 rollout、打分与训练都付费，不作语言 DPO 或全域质量保证。

### [A Mechanism for Sample-Efficient In-Context Learning for Sparse Retrieval Tasks](https://arxiv.org/pdf/2305.17040v1)

New #382，v1 §§3–6/Theorems 1–4、Figs.2–3。分隔候选与稀疏特征搜索分开，分隔头数随候选分隔符对增长，样本保证还以正确分隔的可识别性为条件。Fig.3 是一稀疏 token 化回归、高斯或 Rademacher 输入的注意轨迹与损失，不证明真实 LM 运行同一算法，不能换算部署或训练预算。

### [Few-shot Fine-tuning vs. In-context Learning](https://arxiv.org/pdf/2305.16938v1)

New #322，v1 §§3–5/Fig.2、Tables 1–2。OPT 同尺寸、16 示例、10 个种子，微调用域内验证选 checkpoint，ICL 用指定模板；MNLI 的 30B 同格域外平均差 0.00 而 RTE 同格非零，Pythia 另有配置依赖。同样本数不等 FT 选型成本、ICL 每请求成本或同上下文预算；只修正有限分类任务里先验的强弱排序。

### [On the Tool Manipulation Capability of Open-source Large Language Models](https://arxiv.org/pdf/2305.16504v1)

New #101，v1 §§3–6/Tables 4、6。仅核普通只读天气任务的接口参数与结果：作者的 LLaMA-30B 零样本 39.0、加入组合增强后 100.0；增强中的检索、提示、监督或解码约束不是单独变量，且作者测试任务总体不均匀。参数键值可解析与请求语义正确另验，预制示例、人工维护和每请求检索均计费，未测试外部服务或有副作用路径。

### [MixCE](https://arxiv.org/pdf/2305.16958v1)

New #336，v1 §§3–5/Tables 1–3。用同一目标权重混合正反 CE，真实语言数据的反向项需要代理，合成实验才可用已知分布。Table 2 的 unbiased sampling 下 WikiText Small 的 MLE／MixCE PPL 26.98／35.04、MAUVE 0.67／0.93，说明选择量尺会翻转结论；Table 3 单列调过的 top-p。自动一致性、分布质量与多样性不是独立人评，不能将采样超参变化算成训练目标净收益。

### [AdaPlanner](https://arxiv.org/pdf/2305.16653v1)

New #178，v1 §§3–5/Table 2 与反馈消融。普通 ALFWorld 里分计划内处理、超出预期的重规划、重用成功轨迹。Table 2 的 GPT-3.5 ReAct 与 AdaPlanner 在 134 个任务成功率为 47.76／80.60，但示例、提示与反馈策略不齐，不能把总差归某个门。保留反馈追加调用、外部状态及未见任务，另设预算、重试和可信终验；未复现或讨论真实外部行动。

### [Learning and Leveraging Verifiers](https://arxiv.org/pdf/2305.17077v1)

New #399，v1 §§2–4/Table 1、Fig.2。普通 200 例 Blocksworld、每例至多 25 个尝试，单生成器／加验证器达到目标率 0.375／0.655，出现坏转移率 0.525／0.05。坏转移压下不等所有剩余样本已成功；须分未提出合格计划、误剪、温度、预算及验证费用。验证模型从局部状态提候选判断，不提交环境事实。用 Table 1／正文一致的数据，不并用其他 verifier 设置。

### [Segmented Recurrent Transformer](https://arxiv.org/pdf/2305.16340v1)

New #13，v1 §§4–5/Figs.1–4/Tables 1–2。局部段注意力与泄漏/阈值累积的 K/V 乘积摘要共同供 decoder 读取；不保完整历史 token 地址。CNN/DailyMail T5 的 ROUGE1 由 segmented 33.31 到 SRformer 39.39，仍低于 full baseline 41.60。Table 1 是给定形状的运算和状态规模算式，不是端到端墙钟；保持训练、串行段更新和细部摘要质量分别验收。

### [Scan and Snap](https://arxiv.org/pdf/2305.16380v1)

New #43，v1 §§3–7/Theorems 1、4/Figs.4–7。无位置编码、长序列极限、读出层较快条件下，关注对象可经历渐进竞争，再出现近冻结；Syn-Small 中相对学习率设置改变残留 token 组合。WikiText 图只是受测模型首层注意随训练变稀、近冻结的观察，不授真实模型同一解析动力学，也不能把 attention 冻结当停止训练信号。

### [Are Diffusion Models Vision-and-Language Reasoners?](https://arxiv.org/pdf/2305.16397v1)

New #48，v1 §§3–5/Tables 1–2。以带词条件的去噪误差给配对评分，不生成图像作为匹配结果；主零样本表每对采 250 组噪声／时刻，微调分项表只取 10 组，不能拼成同费提升。作者给 Winoground Text／CLEVR 的受测优势，但 Flickr/COCO 的词序切片反退；匹配准确、有额外去噪成本、实际画质和一般视觉推理是四份判断。

### 两项同家族排重

PandaGPT #25：本窗 [v1 §§3–5](https://arxiv.org/pdf/2305.16355v1)确认 frozen ImageBind／Vicuna、投影加 LoRA、仅图文监督；实际更早的[作者项目实体 05-24 01:02:42Z](https://web.archive.org/web/20230524010242id_/https://panda-gpt.github.io/)已有这条接入与多模态演示。v1 补设置和限制（每个非文本输入为单 embedding 等），未读到可归因的同报告对照，不作本窗新机制。CombLM #288：当窗 [v1](https://arxiv.org/pdf/2305.16876v1)和较早同作者 [2205.12213v2](https://arxiv.org/pdf/2205.12213v2)均 14 页，概率融合及同词表/概率访问要求、三域 PPL 和 WMT21 BLEURT 表一致；主要是版号、排版及叙述位置不同。只排当窗新候选，不改两者历史公开事件日期或前稿日报。

### [Bridging the Domain Gaps in Context Representations for k-Nearest Neighbor Machine Translation](https://arxiv.org/pdf/2305.16599v1)

New #147，v1 §§2–4, Tables 1、2、4。旧翻译模型仍在线查询；离线训练修正器要另微调域内模型，构造与旧模型逐位配对的近邻监督，再重建库键。News→IT 的测试 BLEU 45.99／46.57，COMET 0.524／0.526；Table 4 的近邻准确率另按候选数报告，不能互换质量量尺。无在线修正器不等无需域内模型、重建/存储免费或对未见域免回归。

### [Generalizing Adam To Manifolds](https://arxiv.org/pdf/2305.16901v1)

New #305，v1 §§3–5/Figs.1–4。先把约束矩阵的更新表示到共同坐标系，供 Adam 的一、二阶统计消费，再映回并回缩；不是先在任意欧氏参数上跑 Adam 再投影的一句改名。Figs.1/3 区分无约束与 Stiefel，用不同子实验的 batch/位置设置；Figs.2/4 是相同约束下三优化器的训练 loss 随 epoch 曲线，无等硬件完整墙钟证明。矩阵分解/回缩、数值余差和真实目标质量分别查。

### [Accelerating Diffusion Models for Inverse Problems through Shortcut Sampling](https://arxiv.org/pdf/2305.16965v1)

New #340，v1 §§3–4/Table 1、Fig.6。由退化观测反演到中间状态，恢复后续再回投影并在若干时刻注入历史注意；测量相容不等找回缺失的真像。作者 30 NFE 包括反演与生成：受测 CelebA 4× 超分的 DDRM-30／SSD-30 FID 46.72／36.77，但 100 NFE DDNM 的 FID 35.13 更低。NFE 不含全部非网络工作，PSNR、FID、LPIPS 不可相折；本次不推净墙钟、医学、身份或其他恢复任务。

### [Zero-shot Visual Question Answering with Language Model Feedback](https://arxiv.org/pdf/2305.17006v1)

New #362，v1 §§3–4/Fig.2/Table 2。先由预测器帮助选有用描述，后用其回答反馈训练 caption 模型；“zero shot”指目标 VQA 评价协议，不等训练阶段无图文监督或无其他答案信息。FLAN-T5-XXL 的 BLIP 描述／适配加 RL 在 OK-VQA 38.48／39.72、A-OKVQA 35.06／37.09；base 的 OK-VQA 20.42／19.72 反退。生成文字对答题有用不代表视觉陈述真实；候选描述、预测器与评分都计费。

### [On the Computational Power of Decoder-Only Transformer Language Models](https://arxiv.org/pdf/2305.17026v1)

New #377，v1 §§3–7。指定 decoder 和位置编码下，固定模型维度可预留状态、位置与停机标记的坐标，运行则要增长序列；作者给 `d=2*d_embed+3` 的构造，与讨论中的可压缩性条件不是可直接用于真实 embedding 的统一下界。这里没比较训练、有限请求上下文或计算精度限制，不推真实模型已实现构造或可训练到它。

### [Prompt Evolution for Generative AI: A Classifier-Guided Approach](https://arxiv.org/pdf/2305.16347v1)

New #19，v1 §§III、V-A/Figs.2–3。同一生成器、等实际出图样本数比较引导搜索和 brute force；Fig.2 的代理 hypervolume 约在第 6 代出现优势。分类器参与选择且定义判优量尺，独立人评没有由此完成；分类调用、代间反馈和组织批次另计，不等同生成预算下的总耗时或语义质量优胜。

### [Neural Architecture Search for Parameter-Efficient Fine-tuning](https://arxiv.org/pdf/2305.16597v1)

New #145，v1 §§2–4/Tables 1–2。按块或按元素去除部分可训练位置，在 RoBERTa-large 同 25k 可训练参数的 GLUE dev 协议，S/U-BitFit 平均 74.3／84.6；Table 2 扫多档预算，不能从 25k 切片推所有模型和结构化方案。搜索、重训、存储的索引字节与算子实现都计费；参数计数不等推理 SLO 或同费用。

### [Pre-trained Language Models Can be Fully Zero-Shot Learners v2](https://arxiv.org/pdf/2212.06950v2)

Replace #590：[v1](https://arxiv.org/pdf/2212.06950v1)已有 NPPrompt 词向量邻域打分和 GLUE 切片；v2 §5.8/Table 7 新增 CommonsenseQA 多选，同一应答位置的候选标签读出扩到新任务。CQA dev 的 RoBERTa-large 34.2，GPT-J 直接／CoT 少样本为 20.9／36.6，底座和提示不同，也不是所有比较都领先。只认可用人口的对照增加，原邻域机制不重计，不认证通用常识推理或等算力替代。

### [Rarely a problem? v2](https://arxiv.org/pdf/2212.08700v2)

Replace #597：[v1](https://arxiv.org/pdf/2212.08700v1)已有量词候选的词位 surprisal 与所测大小趋势；v2 §3/Fig.2 新增目标词后句号、把句号 surprisal 加入评价。整体多见大模型弱，但最大 GPT-3/InstructGPT 相对各自次大略回升，OPT 的 2.7B→6.7B→13B 也非单调。词和句末共计不等原词口径，局部回升不证明 U 型或量词通则。

### [VAWI v2](https://arxiv.org/pdf/2212.07937v2)

Replace #593。[v1](https://arxiv.org/pdf/2212.07937v1)已有稀有视觉词、核心路径及部分时延比较；v2 App.F/Table 9 新列同 CLIP-base 起点下冻结／更新视觉文本 encoder，SST-2 为 73.3／75.1、QNLI 74.5／76.9，另有 QQP/STS-B。两种训练自由度与状态费用不同；不由这几项比较签冻结或更新通用优先，也不把旧延迟表作本项重测。

### [VGAMT v2](https://arxiv.org/pdf/2212.10140v2)

Replace #605。[v1](https://arxiv.org/pdf/2212.10140v1)已有 VMLM 与看图选候选译文，v2 App.F/Table 9 对同套歧义数据新增生成译文测试。英→捷克 text-only／VGAMT BLEU 20.8±0.9／18.3±1.3，COMET .525±.024／.491±.022，三次运行有波动。对比重排比分和生成质量不能互代，保留生成反侧、配对数据与训练/执行费用。

### [DA-Fusion v2](https://arxiv.org/pdf/2302.07944v2)

Replace #639。[v1](https://arxiv.org/pdf/2302.07944v1)已用扩散图像增广；v2 Figs.6–7 定点比较生成器的待测类别知识按不同强度隔离时的分类结果。较弱隔离呈更高增益，不能归为增广不依赖已有类别信息；八次试验的 68% 区间和跨集合归一图不等原始准确率差。只采普通视觉数据污染这一反侧，不采用筛查规避或其他应用。

### [On Calibrating Diffusion Probabilistic Models v2](https://arxiv.org/pdf/2302.10688v2)

Replace #646。[v1](https://arxiv.org/pdf/2302.10688v1)已给主公式及 CIFAR-10 Table 1；v2 Discussion 才明确条件空间扩大使为每个条件离线统计难覆盖，且似然代理不能保证 FID。低评估预算的三阶 nominal 10 行早有 FID 23.96→53.50 的反退，不冒作 v2 新实验。只把新披露作为条件化采用边界，不签已实现条件校准或所有采样比的收益。

FROMAGe #623 不重计：v1/v2 已有 B.1 VIST／VisDial 的冻结起点反侧和 B.5 五种 OPT 大小，新增叙述和示例未改训练与部署选择。其余同版排重见[原八对](../_sources/daily-20230530/REVISIONS_INDEPENDENT.md)和[作者八对独核](../_sources/daily-20230530/REVISIONS_C_INDEPENDENT.md)。

### [Emergent Agentic Transformer from Chain of Hindsight Experience](https://arxiv.org/pdf/2305.16554v1)

New #118，v1 §§3–4/Figs.1、3。普通模拟训练用按回报排序并重标的历史，动作损失只在最后轨迹；推理消费之前轨迹作上下文，不更新权重。D4RL/ExoRL 受测对照与额外尝试次数有关，不以较多 rollouts 的结果替等预算或任意执行能力。

### [LANISTR](https://arxiv.org/pdf/2305.16556v1)

New #120，v1 §§3–5/Table 2。以原生表格编码支撑混合模态及缺输入训练；只核非医疗 Amazon Beauty/Fashion，原生表格为 67.84／68.08，Tab2Txt 58.86／46.68，无预训 63.22／64.68，均有运行波动。预训数据、模态可用性和融合一同影响读数，不推真实用户数据或任意缺模态鲁棒。

### [Beyond Chain-of-Thought, Effective Graph-of-Thought Reasoning in Large Language Models](https://arxiv.org/pdf/2305.16582v1)

New #135，v1 §§3–5/Tables 3–4。把图 encoder 读出的状态经门控接回普通解码路径，不等图里是实际推理。ScienceQA 消融 **Table 4 均标 233M**：GoT 91.54、随机连接 90.85、加宽 Multimodal-CoT 88.54；主 **Table 3 的 Base 标 223M**，本文保留原表差异，不跨表声称严格配平。题集与图构建、编码、阶段训练费用另计。

### [Parameter-Efficient Fine-Tuning without Introducing New Latency](https://arxiv.org/pdf/2305.16742v1)

New #219，v1 §§3–4/Tables 1–4。PaFi 的共享稀疏位置与 HiWi 对权重的适配、导出是两条不同机制。WMT En–Ro 的 HiWi bias/weight 同训 4.7%，适配存储比例 0.02%／4.7%，BLEU 28.0／36.9；不把训练状态、导出空间和调用时间合并，也不把可物化等同线上已测延迟。

### [Negative-prompt Inversion](https://arxiv.org/pdf/2305.16807v1)

New #251，v1 §§3–4/Table 1。固定受测 512 图像、50 步的普通复原比较，null-text／本法耗时 129.768／4.627 秒，同时 PSNR 26.11／23.38、LPIPS 0.0745／0.1603。主要变化是避免每图优化；速度不能写成相同质量的收益，也不延伸到绕过约束或身份处理。

### [TranSFormer](https://arxiv.org/pdf/2305.16982v1)

New #351，v1 §§3–5/Tables 1、8。较窄字符流给子词主路补局部信息，两者仍用子词输出。受测 En–De base 单路/双路 BLEU 27.40／28.56，FLOPs 1.1G／1.4G；括号内分数是另一个分词评分口径。分开输入粒度、换参和建模费用，不推实际吞吐或任意语言。

### [Inverse Dynamics Pretraining Learns Good Representations for Multitask Imitation](https://arxiv.org/pdf/2305.16985v1)

New #352，v1 §§4–5/Fig.3。普通模拟中用相邻观测回归动作，和模仿 BC、正向与静态目标对比后续少量演示的迁移；图按任务、上下文与 seed 聚合，两侧改变的前训或微调样本量不同。环境覆盖、数据大小和动作监督是共同条件，不能以平均成功代实体动作验收。

## 5. 缺口与下一步

- **本窗终态保留项：** Anthropic、DeepMind/Google Publications、FAIR、Qwen、DeepSeek、Kimi、MiniMax 的缺档依 §2/补检的实际查询；GLM 和 ERNIE 主分支空窗不消除机构缺口。取得目标北京时间自然日可见目录原实体、当日具名原始发布或可定日同版记录才定点重开。Hunyuan 须用户解除暂停。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非日报及 Ch78 段落作者）

结论：通过

[整日独立验收回执](../_sources/daily-20230530/FINAL_INDEPENDENT.md)核双榜、40/40 候选与证据配对、实际来源范围、21 对具名更版和代表性排除。[Ch78 真实写后回执](../_sources/daily-20230530/LATM_POST_INDEPENDENT.md)确认 LATM 段及相邻职责边界；未见其他待执行书稿动作。各分项独立回执按原核查范围保留。

结构校验：`python3 -B scripts/validate_research.py --report papers/2023/05/30/README.md` 通过（1 份 V3 报告）。
