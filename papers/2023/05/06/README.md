# Daily Research — 2023-05-06

**规范：** V3
**窗口：** 2023-05-05 ～ 2023-05-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T13:14:54+08:00

## 1. 结论

四份实际同期实体确认 arXiv 523 条（294 New、53 Cross、176 Replace），不是论文审阅量。20 个论文家族和两项独立项目事件已验收；Shap-E 论文与代码仍是同一项。BranchNorm 只改 Post-Norm 变换支路的训练时序，MSG 则改变模型形状、mask 和优化器交接，不能互作训练加速证据。MPT-7B 的长段续写不代跨长度质量和服务验收；智谱历史裁剪约束为轮次而非 token。[整日独立复核](../_sources/daily-20230506/FINAL_INDEPENDENT.md)通过，Ch17、Ch28 实际写入均已通过 POST；机构同期档缺口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)1492 项，当窗 0；[Research](https://openai.com/research/)精确 CDX 无当窗实体。真实榜的 [Shap-E v1](https://arxiv.org/abs/2305.02463v1)与[当窗项目实体](https://web.archive.org/web/20230505043441id_/https://github.com/openai/shap-e)为同源家族。 | 受阻 | 论文与项目不替 Research 历史目录；仓在窗内有实证，首公开秒数不能从 Git 推出。 |
| SRC-ANTHROPIC | [05-05 08:15:10Z 研究页](https://web.archive.org/web/20230505081510id_/https://www.anthropic.com/research)真实返回当前时间窗的目录；最近可见 Composition & Superposition 标 05-04，其后回到 03-16。 | 已检查 | 限 Research 当时可见实体和相关论文，不宣称全日所有事件。 |
| SRC-GOOGLE-AI | [定日 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-04T16%3A00%3A00Z&published-max=2023-05-05T16%3A00%3A00Z&max-results=50)唯一 MaMMUT 博文为 05-05 05:59 BJT。论文 [2303.16839 v1](https://arxiv.org/abs/2303.16839v1)的精确 DOI + 日程将 arXiv 归属限定于 03-30，博文不是新论文。[同期 Pubs](https://web.archive.org/web/20230504213235id_/https://research.google/pubs/)引用的 JSON [仅晚档可读，且无日字段](../_sources/daily-20230506/TAIL_SCREEN.md#google-publications-定点恢复)；旧 DeepMind Pubs 精确 CDX 空。 | 受阻 | 博客已检；缺官方当窗日级发布记录或具体原文，不能用晚档证明当天覆盖。 |
| SRC-META-AI | [旧 FAIR Publications](https://ai.facebook.com/research/publications/)精确 CDX 无当窗命中；实读 [Meta Research 首页](https://web.archive.org/web/20230505032128id_/https://research.facebook.com/)、[Publications 首屏](https://web.archive.org/web/20230505071605id_/https://research.facebook.com/publications/)和 [Blog 实体](https://web.archive.org/web/20230505071804id_/https://research.facebook.com/blog/)。首页展示 6 篇论文、3 则消息，论文目录首屏 10 条；[实际下一页与主题查询停点](../_sources/daily-20230506/TAIL_SCREEN.md#meta-research-前台切片)。 | 受阻 | 首屏日期不是日级公开证据，缺同期后续分页或可定日的相关技术原件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗精确索引空，[04-11 官方公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)只证项目在此前出现。 | 受阻 | 需要当窗技术发布历史。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)当窗精确 CDX 空。 | 受阻 | 需原目录或 BJT 05-05 可证的具名正文。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)当窗精确 CDX 空。 | 受阻 | 需同期技术归档、模型发布原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只在用户解除暂停后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX 空；ChatGLM 368 个可达提交里当窗 5 个；[#851 实际 PR 事件](https://github.com/zai-org/ChatGLM-6B/pull/851#event-9178053098)合并时间为 05-05 23:23:25 BJT，并读 legacy demo 的相关 diff。 | 受阻 | 可达仓证实有限修订，不覆盖全源研究；上游缺生产影响实证。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客、US/CN 终页 11/0/0/0，`PublishDate` 本窗 0。 | 已检查 | 仅官方可见年筛。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)当窗精确 CDX 零，旧 ERNIE legacy 可达 512 提交按 committer 本窗 0。 | 受阻 | 需模型、架构、工程当日官方发布或历史目录。 |
| SRC-XIAOMI-MIMO | [小米公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 首个开源推理 LLM 始于 2025-04。 | 不适用 | 仅该项目。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)精确历史 CDX 空。 | 受阻 | 缺当期模型发布或技术目录。 |
| SRC-ARXIV | [00:47:57Z 实际 05-05 公告](https://web.archive.org/web/20230505004757id_/https://arxiv.org/list/cs/new)共 523，另三次回放有序 ID 相同；00:04Z 仍是前榜。按规定分类主题生成 57/3/17 三类线索，DataCite 当窗 731 条登记仅作补证。[原始筛选](../_sources/daily-20230506/ADMISSION_HANDOFF.md)与[尾批独核](../_sources/daily-20230506/TAIL_INDEPENDENT.md)分别记录边界和证据。 | 已检查 | 限实际 CS 公告和主题范围，登记量不代覆盖，不称 523 篇逐篇精读。 |
| 表外：[MosaicML / Databricks](https://www.databricks.com/blog/mpt-7b) | MPT-7B 原发布 JSON-LD `2023-05-05T11:57:41+0000`，北京时间 19:57:41；实读[同期 MosaicML 原帖](https://web.archive.org/web/20230505131607id_/https://www.mosaicml.com/blog/mpt-7b)和[当窗机器可读模型卡](https://web.archive.org/web/20230505155338id_/https://huggingface.co/mosaicml/mpt-7b-storywriter)。 | 已检查 | 两份都是同源披露，不作独立复现或全站扫描。 |
| SRC-OPENREVIEW | [ICLR 2023 会期安排](https://www.iclr.cc/Conferences/2023/Dates)中 05-05 有 workshop；按候选身份有限复核，未取得可单独改变同窗归属的具名 OpenReview 公开原件。 | 受阻 | 需带版本与可核公开日期的具名原件；不以会期代归属或声称有全会覆盖。 |

## 3. 候选与判断

首批依[非作者准入回执](../_sources/daily-20230506/ADMISSION_INDEPENDENT.md)保留 14 个论文家族与 2 个项目事件；[尾批独核](../_sources/daily-20230506/TAIL_INDEPENDENT.md)增加五个家族，[BranchNorm 窄 PRE](../_sources/daily-20230506/BRANCHNORM_PRE_INDEPENDENT.md)另增一个。五个旧家族的版本差放 §4，不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Entity Tracking in Language Models](https://arxiv.org/pdf/2305.02363v1) | 2023-05-05 | 把状态更新次数与表面措辞拆开，测实体状态是否仍随操作改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限合成跟踪，模型训练与参数混杂。 |
| [Approximating CKY with Transformers](https://arxiv.org/pdf/2305.02386v1) | 2023-05-05 | 分开句法 F1 与执行结构搜索，核歧义增长下的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限文法和设备，不等动态规划已学会。 |
| [Plan, Eliminate, and Track: Language Models are Good Teachers for Embodied Agents](https://arxiv.org/pdf/2305.02412v1) | 2023-05-05 | 语言模型负责普通模拟中的规划、筛选和进度，低层执行留可训练策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限仿真任务，模块代价与外推安全另验。 |
| [Lift Yourself Up: Retrieval-augmented Text Generation with Self Memory](https://arxiv.org/pdf/2305.02437v1) | 2023-05-05 | 由同一模型生成候选记忆并反复复读，选择器另负责保留；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#写入时保留-lossless-source读取时再构造-derived-memory)已分外部证据和生成派生状态，不将后一层用作独立证明。 |
| [Cheaply Evaluating Inference Efficiency Metrics for Autoregressive Transformer APIs](https://arxiv.org/pdf/2305.02440v1) | 2023-05-05 | API 延迟、同假定系统时间与设备占用分报；3 + 2 + 2 = 7 | 深入完成 | 仅报告：作者的假定尺度及已知配置，不以估计签硬件性能。 |
| [Shap-E: Generating Conditional 3D Implicit Functions](https://arxiv.org/pdf/2305.02463v1) | 2023-05-05 | 生成隐式函数参数后向不同 3D 消费方解码；2 + 2 + 2 = 6 | 深入完成 | 仅报告：同期制品验证可交付接口，不证明物体真值、编码或渲染免费。 |
| [BitGNN: Unleashing the Performance Potential of Binary Graph Neural Networks on GPUs](https://arxiv.org/pdf/2305.02522v1) | 2023-05-05 | 二值网络须配实际位布局与执行，符号值用整字不自动加速；2 + 2 + 2 = 6 | 标准完成 | 仅报告：GPU 图负载与非等 batch 的成本限制。 |
| [Catch Missing Details: Image Reconstruction with Frequency Augmented Variational Autoencoder](https://arxiv.org/pdf/2305.02541v1) | 2023-05-05 | 加入高频补偿区分压缩重建与生成端效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 VAE 和图像损失的取舍。 |
| [FormNetV2: Multimodal Graph Contrastive Learning for Form Document Information Extraction](https://arxiv.org/pdf/2305.02549v1) | 2023-05-05 | 图边的词框连接区域承载视觉证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限表单对照，不能独立识别图边收益或模板迁移。 |
| [Faithful Question Answering with Monte-Carlo Planning](https://arxiv.org/pdf/2305.02556v1) | 2023-05-05 | 有界前看与局部蕴含验证分开，保留树形理由的错证据反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控普通 QA，非实际推理解释或预算不变。 |
| [RetroMAE-2: Duplex Masked Auto-Encoder For Pre-Training Retrieval-Oriented Language Models](https://arxiv.org/pdf/2305.02564v1) | 2023-05-05 | 共享 encoder 同时学习 CLS 和词信号，分开混合索引成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：召回数据和向量存储另验。 |
| [On the Expressivity Role of LayerNorm in Transformers' Attention](https://arxiv.org/pdf/2305.02582v1) | 2023-05-05 | 中心投影允许均匀读，等范数开放单 key 极值；3 + 2 + 2 = 7 | 深入完成 | 仅报告：指定 attention 构造和合成验证，不改实际架构默认归一选项。 |
| [Conformal Nucleus Sampling](https://arxiv.org/pdf/2305.02633v1) | 2023-05-05 | 将累计模型分布质量与参考 token 的样本覆盖分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：交换性、token 和校准人口条件限定，不保证整段生成。 |
| [Learning Language-Specific Layers for Multilingual Machine Translation](https://arxiv.org/pdf/2305.02665v1) | 2023-05-05 | 指定层按源或目标语言读取，分账总参数和每路径活跃参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：翻译试验，未测运行时混语与吞吐。 |
| [MPT-7B 官方发布](https://www.databricks.com/blog/mpt-7b) | 2023-05-05 | 从 1T-token 预训练基座另做长域微调，再公开有限续写演示；3 + 2 + 2 = 7 | 深入完成 | 仅报告：无长篇任务全量质量或服务指标，不增写 Ch22。 |
| [ChatGLM-6B #851 历史裁剪修订](https://github.com/zai-org/ChatGLM-6B/pull/851#event-9178053098) | 2023-05-05 | legacy demo 的渲染和生成消费同一份受限 turn 列表；2 + 1 + 2 = 5 | 深入完成 | 仅报告：限定项目实现，不等 token cap 或生产修复。 |
| [Using Language Models on Low-end Hardware](https://arxiv.org/pdf/2305.02350v1) | 2023-05-05 | 以同编码器的固定特征或全量更新选择显存与任务效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测分类器和调过的 batch，不推生成、端侧或 LoRA。 |
| [BranchNorm: Robustly Scaling Extremely Deep Transformers](https://arxiv.org/pdf/2305.02790v1) | 2023-05-05 | 按步打开 Post-Norm 的变换支路，保留原 carry 与训练后图；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)已实写并通过[独立 POST](../_sources/daily-20230506/BRANCHNORM_POST_INDEPENDENT.md)。 |
| [2x Faster Language Model Pre-training via Masked Structural Growth](https://arxiv.org/pdf/2305.02869v1) | 2023-05-05 | 分开增长瞬间的函数保持、恢复优化状态和逐步启用新增容量；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流)已实写并通过[独立 POST](../_sources/daily-20230506/MSG_POST_INDEPENDENT.md)。 |
| [OctFormer: Octree-based Transformers for 3D Point Clouds](https://arxiv.org/pdf/2305.03045v1) | 2023-05-05 | 固定每个窗口的点数而允许物理边界变化，用膨胀分组改变邻域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：空间窗口与固定形状执行的取舍，不能把单块时间当整网。 |
| [Personalize Segment Anything Model with One Shot](https://arxiv.org/pdf/2305.03048v1) | 2023-05-05 | 冻结 SAM，用一张带标参考对齐对象，再用两标量组合多尺度掩码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通对象分割与尺度歧义，不推身份保持或视频普适结果。 |
| [Controllable Visual-Tactile Synthesis](https://arxiv.org/pdf/2305.03051v1) | 2023-05-05 | 共享草图约束、分支补不同模态的细节，并比较不同损失的敏感性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测图样和触感设备，不增通用三维或触觉接口。 |

## 4. 证据与知识整合

### [Entity Tracking in Language Models](https://arxiv.org/pdf/2305.02363v1)
§§3–5/Figs.2–3、5 分开对象受影响的操作次数、演示与测试的词面重叠和更长操作链。部分模型在低词面重叠仍跟踪到状态，T5 NumOps 分割下长链更容易退步。训练混合、模型大小和指令微调同时变，不把差异归代码、普遍可组合状态或内部算法。

### [Approximating CKY with Transformers](https://arxiv.org/pdf/2305.02386v1)
§§3–5/Table 4：用合成 PCFG 条件熵和标注 span F1 比较普通 Transformer 与含 chart 偏置的方案。歧义增大时模型可给近似答案仍不复刻 CKY 搜索；真实语料 F1 与 RTX A6000 的推理吞吐对照以及随机文法质量为不同问题。实际速度依 batch、语法和当次实现，不能通用替换 DP。

### [Plan, Eliminate, and Track: Language Models are Good Teachers for Embodied Agents](https://arxiv.org/pdf/2305.02412v1)
§§3–4/Table 1 分层比较普通仿真的子任务建议、候选筛选、进度跟踪和低层仿效执行，分别报 seen/unseen 与有/无人提示条件。只是普通模拟器里的完成率差，不把教学建议当保证执行，也不把架构、提示与策略训练的共同变化全部归规划。

### [Lift Yourself Up: Retrieval-augmented Text Generation with Self Memory](https://arxiv.org/pdf/2305.02437v1)
§§3–5/Table 1、Fig.2、后续轮次结果，将自产备选与外部检索分开；同一个翻译生成器供模型自己的输出作 memory 时，结果可好于不加相似 memory。该对照不授自产文本事实资格，候选筛除、复读轮数和额外生成均要计费，也可能积累共同错误。Ch77 已有保留外部原证据、读时产生可替换派生表示的责任划分。

### [Cheaply Evaluating Inference Efficiency Metrics for Autoregressive Transformer APIs](https://arxiv.org/pdf/2305.02440v1)
§§2–4/Figs.1、5–7/Table 1 分三层：实测黑箱 API 端到端、以重复／并发得到的去噪近似，以及指定 GPU 数和 Megatron 等栈的 idealized 估计；设备用量以后的成本分析另列。固定 512-token 输入、不同输出长度和最低试次不能代表队列 SLO；隐藏 API 的真实模型、硬件和调度不能由统一栈排名反推。

### [Shap-E: Generating Conditional 3D Implicit Functions](https://arxiv.org/pdf/2305.02463v1)
§§4–5 对编码后的隐函数参数做条件扩散，同一资产可读为 radiance field 或带色表面；作者再以自己重跑的同数据 Point-E 做比较，几种评估口径不同、图像条件仍有共同失败。同期[官方仓实体](https://web.archive.org/web/20230505043441id_/https://github.com/openai/shap-e)明确为代码及模型发布，有文本／合成视图两条采样示例；另一编码示例依赖 Blender 3.3.1+，负责多视图渲染、点云和潜表示，不把工具依赖误作所有采样前置，也未执行制品。材料仍付编码、渲染与选择费。[本窗原仓、公开事件及精确 DOI](../_sources/daily-20230506/TAIL_SCREEN.md#三项项目日期补证)证同一来源家族，不重复算实现为新机制。

### [BitGNN: Unleashing the Performance Potential of Binary Graph Neural Networks on GPUs](https://arxiv.org/pdf/2305.02522v1)
§§3–4/Tables 1、3–4 用位打包和图稀疏乘法改变真实执行，而以整字存的二值基线不会按位缩容量。GTX 1080、Titan V、RTX 3060 Ti 的 CUDA 11 试验采用十轮，部分归纳 GNN 为避免 OOM 使用各自最大 batch；不把那些端到端比较当严格等 batch 或一般二值 LLM 加速。

### [Catch Missing Details: Image Reconstruction with Frequency Augmented Variational Autoencoder](https://arxiv.org/pdf/2305.02541v1)
§§3–5/Tables 1–2 以频率补偿模块和损失补重建高频，在 CelebA-HQ 对编码或损失选项有消融；ImageNet Table 1 的 VQ/RQ 参考压缩网格、深度并不完全同等。更好的重建 FID/误差不等生成语义独立提高，额外训练和消费端预算另计，不把视觉样例当全质量对照。

### [FormNetV2: Multimodal Graph Contrastive Learning for Form Document Information Extraction](https://arxiv.org/pdf/2305.02549v1)
§§3–4/Figs.2–4/Table 1 文本仍是节点，图边连接词框之间裁视觉区域，联合对比而不是三个独立重建损失。受测实体指标比较会一起改变图拓扑、词框输入、视觉嵌入和模型结构，不把总收益单归某条连接，更不推无模板重叠、无 OCR 代价或跨机构效果。

### [Faithful Question Answering with Monte-Carlo Planning](https://arxiv.org/pdf/2305.02556v1)
§§3–5/Tables 3、7 给普通蕴含任务的有限前看和路径评分；同 T5-large 的 Entailer／FAME 在 EntailmentBankQA 53.1／67.1±0.6，另有独立 50 题人审分开事实、步骤和结论，仍不满分。搜索、目标及评估器不可混作内部真实推理，预算和误选路径保留。

### [RetroMAE-2: Duplex Masked Auto-Encoder For Pre-Training Retrieval-Oriented Language Models](https://arxiv.org/pdf/2305.02564v1)
§§3–4/Tables 1–4 一条目标从 CLS 重建，一条用普通 token 预测词袋，再考察联合表示。MS MARCO 的检索增量与 BEIR 零样本、额外领域适配结果分开；普通词表示要付持久索引、密度和搜索费用，不把更复杂表示写成检索成本不变。

### [On the Expressivity Role of LayerNorm in Transformers' Attention](https://arxiv.org/pdf/2305.02582v1)
§§2–4/Figs.1–2：在作者构造中，去均值使 keys 落到同一超平面，法向 query 可给所有 key 同一个内积；在相同非零范数的不同 key 上，对应方向可以隔离一个极值。投影与缩放的「majority」等合成图只测所用条件；未证明实际具备 affine、残差和 learned 投影的所有层都必须用 LN，也不能从理想几何推全训练稳定或通用优于 RMSNorm。

### [Conformal Nucleus Sampling](https://arxiv.org/pdf/2305.02633v1)
§§2–4/Eq.3、Figs.2–4：保留累计 0.9 的模型质量，不意味着观察的参考词有 90% 被包含；按 held-out 样本并按熵切分来校准候选集。公式的覆盖是所声明校准人口且符合 exchangeability 时的有效性，分箱样本数、场景漂移、逐步生成与序列质量不由它担保。

### [Learning Language-Specific Layers for Multilingual Machine Translation](https://arxiv.org/pdf/2305.02665v1)
§§3–4/Fig.2/Tables 1–2 区分按源、目标语言的分支位置。Separate Decoder 对照总量／活跃量 299M／186M，某个专用层配置是 441M／186M；不能从每次活跃参数相近推相同内存、切换或吞吐。独立比较训练数据、语言路由和翻译质量，当前限原来任务。

### [MPT-7B 官方发布](https://www.databricks.com/blog/mpt-7b)
作者原文和[当窗 StoryWriter 模型卡](https://web.archive.org/web/20230505155338id_/https://huggingface.co/mosaicml/mpt-7b-storywriter)是同一来源，未做独立实测。作者训练配置为基座 6.7B、1T tokens、440 A100-40GB；StoryWriter 另 65k 片段微调，8×A100-80GB、2,500 步。约 68k 提示是一次续写案例，84k 为作者自报最长测试，不能证全长检索或语义保持、更不是服务 SLO。位置许可、训练适配与可观察任务能力不合并。

### [ChatGLM-6B #851 历史裁剪修订](https://github.com/zai-org/ChatGLM-6B/pull/851#event-9178053098)
实际事件 05-05 23:23:25 BJT，精确 [467ce73 diff](https://github.com/zai-org/ChatGLM-6B/commit/467ce73f4cbce8c454f9f403170346fd7ad8f37d)普通 history 的截取在 legacy demo，渲染和生成同读裁后的 turn 列表。只是两消费者同口径的修订，不把 turn 条数当 token 上限，也不证明线上修复、显存或模型能力变化。未复现错误场景。

### [Using Language Models on Low-end Hardware](https://arxiv.org/pdf/2305.02350v1)

v1 §3/Tables 1–2：以固定编码器特征训练普通分类头，另一侧全量微调。同 RoBERTa 的冻结／全调 20NEWS 准确率 85.81／85.59，但 TREC-6 为 78.53／96.67；减小训练状态不是跨任务保质量。显存是受测桌面 GPU 的训练读数，batch 有调，不是固定 batch 归因、端上推理计时或生成模型的 LoRA 对照。

### [BranchNorm: Robustly Scaling Extremely Deep Transformers](https://arxiv.org/pdf/2305.02790v1)

v1 §3.2/Eqs. 7–9、§4/Table 1、§5.1：`LN(x + α_t F(x))` 的 `α_t=min(1,t/T)` 只按训练步缩放变换支路，不能把穿过归一化的路径说成干净恒等；`t≥T` 回普通 Post-Norm。Fig. 3 只对照论文训练初段梯度。WMT17 En–De 50L–50L 的作者重实现 DeepNorm／BranchNorm 分别 29.7／30.7 BLEU，不跨翻译配方推任意深度、现代 decoder-only 或净速度。Keel 的 carry 比例与 ResiDual 的额外累积不是同一控制轴。[Ch17 实际写后回执](../_sources/daily-20230506/BRANCHNORM_POST_INDEPENDENT.md)确认段落、两侧边界与确版证据相符。

### [2x Faster Language Model Pre-training via Masked Structural Growth](https://arxiv.org/pdf/2305.02869v1)

v1 §4–5/Eqs. 18–21、27/Table 3：进入新宽度时，LayerNorm 的均值、方差按 mask 加权并除以 `sum(c)`；否则即使新增坐标全为零，普通 LayerNorm 也会纳入这些坐标并可能改变原输出。新增层以零 mask 走原路径。每次增长用 5,000 步开启，旧参数的 AdamW 移动平均复制，新参数的平均量从零开始；前两次增长另重设学习率。原配方是单 pod 8×A100（附录 B），BERT-base 的固定全尺寸／同日程 Net2Net／同日程 MSG 为 26h10／14h36／14h32；RTE 开发集三次均值为 65.1／66.3／63.1。不能把与固定全尺寸的大墙钟差归给 mask，也不能把瞬间前向等价写成梯度、续训状态或下游质量等价。[Ch28 实际 POST](../_sources/daily-20230506/MSG_POST_INDEPENDENT.md)确认只补增长交接，未混用相邻 RMSNorm 条件，也未重复 GrowTAS/GrowCLIP。

### [OctFormer: Octree-based Transformers for 3D Point Clouds](https://arxiv.org/pdf/2305.03045v1)

v1 §§3.1、4.2/Figs. 1、4：按空间顺序把固定点数打包进组，几何覆盖域可变，膨胀分组扩展邻域；padding、点密度及排序均有作用。RTX 3090、200K 点、96 通道和 6 heads 的单 block 对照超过 17×；250K 点的整网前向另为不同实验，分辨率／可运行基线不同，不借前者替后者。作者 [项目页](https://wang-ps.github.io/octformer)记 SIGGRAPH 2023，日期归属仍以实际 05-05 公告，不以 v1 评论或 Git 提交推首发。

### [Personalize Segment Anything Model with One Shot](https://arxiv.org/pdf/2305.03048v1)

v1 §§3.2–3.3/Tables 1–3：一个带掩码参考得到目标嵌入，冻结 SAM；训练变体学两个标量组合三个候选掩码，也改变语义引导路径，不把两种方案的总分差只归参数量。DAVIS 表分开是否消费视频训练数据；这里只采用普通对象尺度歧义和参考变体的证据，不延伸到人物身份、真实跟踪或任意图像都可从一次参考稳定迁移。

### [Controllable Visual-Tactile Synthesis](https://arxiv.org/pdf/2305.03051v1)

v1 §§4.3、5–6/Table 2：共享草图约束、输出分支补视觉和触感细节。去重建项后视觉 LPIPS 0.070→0.084，触感 0.676→1.035；在各自尺度读损失消融，不能和 Table 1 跨方法效果混算，也不单凭移除一项损失证明共享骨干的净作用。限制所测图样与平面设备及两分支使用成本。

### 更版、早稿与具名排除

[五组确版差](../_sources/daily-20230506/TAIL_SCREEN.md#重点-replace-五组)按[非作者回执](../_sources/daily-20230506/TAIL_INDEPENDENT.md)保留，不重计机制：MiniDisc v2 Tables 4–5 确有因素拆分，未改变旧版候选采样，估计工时不代实测；DataComp v2 的附录与过滤说明不重记 v1 的 79.2% 及固定算力结果；SeqDiffuSeq、DiffFit 未见改变采用条件，KB-BINDER v2 的仓库公开不等新接口或对照。MaMMUT 博文归本窗，论文已归 03-30，不重收。代表性排除为 AutoML-GPT（实际终点非匹配搜索预算）、稀疏 world model（普通仿真回报不证明因果真值）与 Panda（随 checkpoint 的变化不能识别数据比例）；精确引用与其余制品归属在上述回执。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 未恢复的机构档需各官方同期原件、带可核公开日期的具名正文/事件，或限定 URL 的版本化历史目录，再定点重开对应来源。实读目录切片与旧仓可达历史不证全源；混元只在用户解除暂停后重开。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非日报作者）

结论：通过

[整日独立回执](../_sources/daily-20230506/FINAL_INDEPENDENT.md)核过 523 项同期原榜、22 项候选证据、机构范围、五组确版差及代表排除；[Ch17 BranchNorm](../_sources/daily-20230506/BRANCHNORM_POST_INDEPENDENT.md)和 [Ch28 MSG](../_sources/daily-20230506/MSG_POST_INDEPENDENT.md)的实写与相邻内容均通过独立 POST，无待执行的书稿动作。[首批准入](../_sources/daily-20230506/ADMISSION_INDEPENDENT.md)与[尾批独核](../_sources/daily-20230506/TAIL_INDEPENDENT.md)按原核查范围保留。
