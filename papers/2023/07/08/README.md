# Daily Research — 2023-07-08

**规范：** V3
**窗口：** 2023-07-07 ～ 2023-07-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T16:43:00+08:00

## 1. 结论

实际回放确立 07-07 新公告，而非按 arXiv 提交日归档。19 个家族（16 项新稿、3 项实质修订）已独立验收；两处 Books 整合已写后通过：Ch44 的历史 KV 跳层条件，以及 Ch22 的跨文档读取竞争。九对确版中采用的三项分别补充分区可达约束、语音分段的累计滞后与专家裁剪后的输出长度诊断。14 行来源已独立回读，外部档案缺口按 §5 隔离，不作为全量覆盖证明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)共 1,481 条，按原 RSS 日期折北京时间仅 1 条；[Viable](https://openai.com/index/viable/)是采用案例。 | 已检查 | 旧 Research 在本窗无可用精确回放，不由 RSS 承诺全历史站。 |
| SRC-ANTHROPIC | 同期 News、Research 精确 CDX 查询无 200 历史回放；[Claude 2](https://www.anthropic.com/news/claude-2)明示 07-11。 | 受阻 | 后续明确日期不排除本窗的其他研究；待同期归档或具名作者原件。 |
| SRC-GOOGLE-AI | [Google July 博客](https://research.google/blog/2023/07/)的 [CodeVQA](https://research.google/blog/modular-visual-question-answering-via-code-generation/) 与六月 [v1](https://arxiv.org/abs/2306.05392v1) 同机制；[同期 Publications 壳](https://web.archive.org/web/20230706195727id_/https://research.google/pubs/)恢复其 15,017 卡 JSON，仅有年份字段。 | 受阻 | 只对日级窗口保留缺口：需可定日的官方索引或具名原件。旧 DeepMind Publications 精确键也未得本窗回放。 |
| SRC-META-AI | [旧 FAIR 根的 8 份回放](../_sources/daily-20230708/DISCOVERY.md#机构原件)，五份实际可读根链一致、三份为壳；三条相关家族有更早正文。[CM3Leon](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/)为 07-14。 | 受阻 | 只关闭首页可见范围；缺可定日的同期 Publications 或具名原件。 |
| SRC-QWEN | [作者仓当窗过滤](../_sources/daily-20230708/DISCOVERY.md#机构原件)为空；官方 Qwen 旧入口无回放。DocOwl 是另一作者项目，单列家族。 | 受阻 | 待同期 Qwen 具日入口或具名原件。 |
| SRC-DEEPSEEK | 官方站旧根无回放；[DeepSeek-Coder 作者仓当窗](../_sources/daily-20230708/DISCOVERY.md#机构原件)为空。 | 受阻 | 待同期技术目录或具名原件。 |
| SRC-MOONSHOT | 平台博客精确键无本窗回放；[Kimi-K2 作者仓当窗](../_sources/daily-20230708/DISCOVERY.md#机构原件)为空。 | 受阻 | 待已定日的同期研究目录、作者公告或技术工件。 |
| SRC-TENCENT-HUNYUAN | 按用户授权暂停，不启用替代。 | 受阻 | 只有解除暂停后才定点重开。 |
| SRC-ZAI | Research 旧键无回放；[作者仓定窗](../_sources/daily-20230708/DISCOVERY.md#机构原件)两条改 web demo 和教程，无独立技术 release 证据。 | 受阻 | 缺历史 Research 或具日技术公告；不拿提交时间认领公开日。 |
| SRC-BYTEDANCE-SEED | [英文接口](../_sources/daily-20230708/DISCOVERY.md#机构原件)读 2023 论文 11 条和博客 0 条，均无下一页；论文目录日期包夹 06-13、08-28。 | 受阻 | 当前回填不能代旧目录；待当窗可核旧版或具名首公开原件。 |
| SRC-BAIDU-ERNIE | 旧博客同窗无回放；[作者仓两分支和 releases](../_sources/daily-20230708/DISCOVERY.md#机构原件)读至停止点，无当窗技术版本。 | 受阻 | 缺同期技术公告或有日期的原件。 |
| SRC-XIAOMI-MIMO | [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将首代开放推理模型列于 2025-04。 | 不适用 | 只限 MiMo 模型线。 |
| SRC-MINIMAX | 英文官方博客精确键无本窗 200 回放；[MiniMax-01 作者仓当窗](../_sources/daily-20230708/DISCOVERY.md#机构原件)为空。 | 受阻 | 缺同期带公开日的技术原件或历史目录。 |
| SRC-ARXIV | [同期回放](../_sources/daily-20230708/DISCOVERY.md#公告原件)确立 260 New、36 Cross、188 Replace；[独立停点](../_sources/daily-20230708/DAY_REVIEW.md#九对-replace-与主题停止)回读主题范围、16 项新稿、9 对确版（3 采用、6 排除）及题名排除样本。 | 已检查 | 只验收登记主题切片；专类精确回放缺失不等于零篇，484 条原榜不是逐篇审阅量。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [mPLUG-DocOwl v1](https://arxiv.org/html/2307.02499v1#S3) | 2023-07-07 | 模块化文档指令适配分开训练连接层与 LoRA，再按阶段切换数据人口。2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同训练、评价与数据下的 OCR-free 支持有边界 |
| [SkipDecode v1](https://arxiv.org/html/2307.02628v1#S2) | 2023-07-07 | 同批同位置采用相同跳层决策，并按位置收窄后续 token 的计算层集合，使所需历史 KV 已存在。3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-DECODE` [Ch44「Depth 与 Session 都可以成为 Decode State」](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) |
| [Chiplet Cloud v1](https://arxiv.org/pdf/2307.02666v1#page=7) | 2023-07-07 | 将权重长期保存在片上 SRAM，以跨芯粒连接和映射开销换掉外部权重带宽；模拟对照将最低成本与最低延迟分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 ASIC 的建模/成本假设，不能替代生产测量 |
| [Focused Transformer v1](https://arxiv.org/html/2307.03170v1#S3) | 2023-07-07 | 对记忆读取层混入其他文档的 KV，再用相同 attention 读本地和远端，改变干扰压力的训练分布。3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22「历史容量、读取竞争与任务利用」](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) |
| [Lost in the Middle v1](https://arxiv.org/html/2307.03172v1#S3) | 2023-07-07 | 固定证据信息，只改位置/干扰量，分开最大窗口、检索召回和回答实际使用。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75「为什么全塞进去会失败」](../../../../books/part-07-agent/75-context.md#为什么全塞进去会失败)的证据位置与排序边界 |
| [RecallM v1](https://arxiv.org/html/2307.02738v1) | 2023-07-07 | 把时间条件作用在知识边的检索可见性，而非让一次更新抹掉所有历史。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch77 已区分多版本历史与选择，有限对照不确立这种图存储更优 |
| [PRD v1](https://arxiv.org/html/2307.02762v1#S3) | 2023-07-07 | 分开聚合多个评委的偏好与让评委交互后达成共识，并比较两种组织方式。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 评委协议不由局部一致性改写 |
| [VerifAI v1](https://arxiv.org/html/2307.02796v1) | 2023-07-07 | 把取证召回与对证据的支持、反驳、不相关判断分开评测，揭示已知相关表与实际检回表的结果可反转。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已界定检索和核验分责；有限实验不支持验证保证 |
| [Extracting Multi-valued Relations v1](https://arxiv.org/html/2307.03122v1) | 2023-07-07 | 将从预训练模型读到首个正确对象与能否恢复多个正确对象分开，测候选质量和选择误差。2 + 1 + 2 = 5 | 标准完成 | 仅报告：用于约束 Ch5 的知识读取解释，不替代通用事实存储或标注 |
| [Dense Retrieval Adaptation using Target Domain Description v1](https://arxiv.org/html/2307.02740v1#S4.T5) | 2023-07-07 | 未取得目标训练语料时，按描述生成种子去找真实文档，再分别制备问句和相关性伪标签。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 的语料、检索及回答验收仍分开，无事实或访问授权 |
| [Critical Look at Foundation Models for Dense Recognition v1](https://arxiv.org/pdf/2307.02862v1#page=4) | 2023-07-07 | 在分割读出中分别拿掉原生成骨干组件，揭示读出结构、所用特征和训练预算混淆。2 + 1 + 2 = 5 | 标准完成 | 仅报告：弱对照指明该怎样分验，不证已有 Ch23 的任一读取方案更优 |
| [Pruning vs Quantization v1](https://arxiv.org/html/2307.02973v1#S5.T1) | 2023-07-07 | 用相同比特预算和 epoch 比剪枝与量化，同时保留高压缩设置的反例。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 既分开表示和实际执行，理论存储比较不产生新的 kernel 结论 |
| [Style Over Substance v1](https://arxiv.org/html/2307.03025v1#S4) | 2023-07-07 | 有意改变回答的事实、语言与长度，检查多维评审是否消掉其中一部分偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已覆盖偏差及独立评价，新增小样本不授一般裁判准确性 |
| [Retrieval Data Importance Learning v1](https://arxiv.org/html/2307.03027v1#S3.SS2) | 2023-07-07 | 以目标验证读出估计来源子集的效用，再校正检索来源而不更新生成模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能从特定验证任务的效用权重批准事实性或改所有知识库 |
| [Distilling Large Vision-Language Model with OOD Generalizability v1](https://arxiv.org/html/2307.03135v1#S4) | 2023-07-07 | 将拟合教师特征距离、对齐批内图像关系与类别读出分开，检验低特征误差是否足够。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已要求蒸馏后由真实读出检查，不从分类切片推出跨模态泛化 |
| [VideoGLUE v1](https://arxiv.org/html/2307.03166v1#S5.SS2) | 2023-07-07 | 明确适配读出策略改变基础模型相对次序，不能凭冻结的一个读出来选所有任务。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 与 Ch66 已分输入身份、适配和任务评价，不采用一个综合分替代验收 |
| [Function-specific Serverless Scheduling v2](https://arxiv.org/html/2205.10176v2#S5.SS1) | 2023-07-07 | 重要修订：新增两区控制器验证，分开数据源可达硬约束和近端调度偏好；不重复评分 | 深入完成 | 仅报告：实验只证通用函数 placement 行为，不证明模型在线服务 SLO 或隔离 |
| [Streaming Multilingual Speech Model v2](https://arxiv.org/html/2211.02499v2#S3.SS3) | 2023-07-07 | 重要修订：在已存在的分段语音模型上补累计滞后与质量配对；不重复评分 | 深入完成 | 仅报告：Ch24 已区分模型推进与可见提交，新增离线指标非在线墙钟 |
| [Memory-efficient NLLB-200 v2](https://arxiv.org/html/2212.09811v2#A1) | 2023-07-07 | 重要修订：更新同目标专家裁剪后的输出长度分组统计，区分选择阈值与生成行为；不重复评分 | 深入完成 | 仅报告：Ch21 与推理容量章节保留固定剪枝和运行时路由之分，未证明 EOS 专家 |

## 4. 证据与知识整合

### [mPLUG-DocOwl v1](https://arxiv.org/html/2307.02499v1#S3)

New #8，[项目作者发布记录](https://github.com/X-PLUG/mPLUG-DocOwl#news)同日列技术报告和评价集；合一论证不把同源公告当另一个论文。§3.3 两阶段保持基座权重冻结，第一阶段同时训练视觉 abstractor 和语言模型 LoRA，第二阶段冻结前者、只训练 LoRA 并引入通用数据。§4.1 Figure 3 的 LLMDoc 是五类共 100 样本，作者人评 37 个 A，仍有 C/D；表 1 的 DocVQA 62.2 低于 Pix2Struct base 72.1，不能把表上差异全归两阶段或据 OCR-free 承诺视觉读字可靠性。仅报告训练数据和适配权重的分法。

### [SkipDecode v1](https://arxiv.org/html/2307.02628v1#S2)

New #44。§2–3 的 KV 约束可写成：当前 token 实际运行的层，历史可见 token 必须已物化同层 KV；因此作者让较晚位置跳过更多低/中层并保留上层，不是把历史末层的 KV 拿来给低层。批内相同位置用相同路径，不自动适用于不同进度的动态合批。表 4 OPT-1.3B 的 CNN-DM 对照，基线 24 层，`target 2×` 实际平均 15.6 层且 Rouge-L 29.5→28.9，`target 3×` 平均 8.9 层且 23.3；这些是目标与实际层数、质量，不把标题数字认作实测 wall clock、精度保持或 SLO。§5 的任务适配、状态充分和质量回归需另验；没有全深模型逐步验收，非 exact speculation。

### [Chiplet Cloud v1](https://arxiv.org/pdf/2307.02666v1#page=7)

New #60。§4–5/图 7 将物理可行设计、能耗和成本估计与软件分片及推理模拟分开；图 10 的 GPT-3 型多头配置和 PaLM 多查询模型当 batch/上下文变大时容量曲线不同，也不能跨模型归因到唯一设计。§5 的最低延迟偏小批，成本目标选较大批，但 KV 占用增加芯粒、传输以及造片支出。只采“减少权重带宽后 KV 与片间成本仍能改变最佳工作点”，不采 GPU 实测排名或以拟制价格批准某生产拓扑。

### [Focused Transformer v1](https://arxiv.org/html/2307.03170v1#S3)

New #252。§3 与附录 B 将同文档前块和跨文档前块作为所选 memory attention 层的正/负读口；竞争发生在 attention 中，不是对每个 KV 额外人工打相关标签。通用 FoT §3/B.2 先用 FAISS 精确内积 Top-k，再与本地 KV 一起读；§4.1 LongLLaMA 实验和公开仓则都对 memory 做密集读取。§4.4 表 2，同是 3B、1B token、4K 微调，TREC 57.2→60.9，WebQS 18.7→21.0；FoT 的 WebQS 在 8K 为 20.7，并未比自己在 4K 更高。图 1 来自另一 3B、8K 微调配置，合成单键 100K 94.5%、256K 73%，不是多文档推理、无限记忆或实际显存保证。额外 KV 状态、实际查找与读取延迟必须分别计价。

### [Lost in the Middle v1](https://arxiv.org/html/2307.03172v1#S3)

New #254。§3.1 控制 NaturalQuestions-Open 的唯一目标段位置，保持原候选内容，增删干扰再单验长度；图 5 的 GPT-3.5-Turbo 20 篇工作点中位位置降至 52.9%，附录 D 的闭卷 56.1%，不是所有模型或位置都退。§5.2 把问题置于两端会改善合成读 key，对真实多文档问答只略改趋势；§6 的召回提升与 reader 饱和也须分报。Ch75 已明确位置效应不能推为固定排序口诀；无需在 Ch22 或 Ch75 重写同一知识。

### [RecallM v1](https://arxiv.org/html/2307.02738v1)

New #90。§III 按关系强度和更新时序选图邻居，知识窗口限制哪条边能进入提示，不意味着删除全局旧事实或从更新顺序判断事实真伪。§IV–V 表 I 在 DuoRC/ParaphraseRC 的 6,725 个问答中，图、向量库和混合方案准确率为 48.13%、55.71%、52.68%；68.26% 是完美选择器的事后上限，不是已实现表现。分词标注前端还会漏代词指代。长期读写、索引和最终选择都付费；仅保结构化时间读取与通用检索条件不同，不由这组数改写 Ch77 的版本和证据边界。

### [PRD v1](https://arxiv.org/html/2307.02762v1#S3)

New #103。§2 的 PR 汇聚独立成对评价，PD 则让两位评委互见意见；二者改变的不是同一个变量。§3 Table 6 的 Vicuna80 特定两模型回答对照中，单 GPT-4 为 .3500、GPT-4/Claude 讨论 .3675、等权汇聚 .4375、加权汇聚 .4625；Table 5 LFQA 的讨论结果随先发顺序变化，GPT-4/温度变体可不增益。协议限定于这些模型与人评投票，且存在额外评委调用和更长输入；互相同意既不证明事实正确，也不证明整体排名要比单评委更稳定。

### [VerifAI v1](https://arxiv.org/html/2307.02796v1)

New #121。§§3–4 在可关联到参考表或原 tuple 的任务上分别测证据检索与核验，Table 1 的 tuple→text 召回为 .58、claim→table 为 .88。Table 2 中，给相关表时 ChatGPT/PASTA 为 .75/.89，给实际检回表时为 .91/.72；评价把「不相关」作为第三类，PASTA 的二分类否也按特定规则计对，不能当同人口的净准确率提升。没有实际重排消融，且获得更好的不相关检测不等于修复回答事实。与 Ch76 分开验召回、充分性和回答核验一致，不新写一条「可验证生成」承诺。

### [Extracting Multi-valued Relations v1](https://arxiv.org/html/2307.03122v1)

New #239。§§3–5 先经 masked LM 和关系提示得到候选，再按每类关系的验证阈值选集合；训练/验证/测试按关系分别取 100/50/50 个主体。Table 2 对同一关系比较精度@1 和候选列表可达 F1，两个最好的提示不一定相同。Table 3 在 7 个关系上的最高平均 F1 49.5%，不同关系、候选表示约束和提示会制约分数；平均精度与平均召回不能重新合成报告 F1。只采用“读出一个”和“恢复集合”不同的反例，不以探针估计网络完整知识，涉及实体真实属性仍需独立原始证据。

### [Dense Retrieval Adaptation using Target Domain Description v1](https://arxiv.org/html/2307.02740v1#S4.T5)

New #91。§3 Algorithm 1 从任务描述拆出属性，生成种子作为查询来迭代召回已有真实文档，随后生成问句并用教师模型给伪相关标签；不是凭描述凭空重建目标库，也不是把生成的种子当上线证据。Table 5 的 FiQA，完整 .344 nDCG@10/.684 R@100，去伪标签 .336/.671，去生成种子 .310/.660；非迭代的 .343/.638 在两个指标不同。需要大型可读语料、召回、重排、生成和适配，未测试目标回答正确性或新域语料可得性。

### [Critical Look at Foundation Models for Dense Recognition v1](https://arxiv.org/pdf/2307.02862v1#page=4)

New #148。§3 分开看 CLIP 中间特征、扩散注意图和作为下游分割输入的中间表征；图 3–4 的可视化不是泛化指标。Table 1 的 COCO 训练路线中，完整 ODISE 在 A-150 报 29.9，去 implicit captioner 为 28.3，再去 U-Net 特征为 27.2；三项消融只训 66,999、81,999 和 48,999 步，各不等完整 92,188 步（16 A100）。另换 SAN 结构为 32.1，不能当只切一模块的因果；只能说明选择视觉读口需要同训练预算和实际分割对照，不把热图当真实区域标签。

### [Pruning vs Quantization v1](https://arxiv.org/html/2307.02973v1#S5.T1)

New #191。§§3–5 先比较给定分布的重构 SNR，再比较相同名义大小、相同微调 epochs 的量化感知训练与幅值剪枝。Table 1 的 ImageNet ViT 在 4-bit 名义等容量时为 80.4/72.4，ResNet-50 在 2-bit 则为 72.3/74.3；不能拿一个模型断言剪枝或量化总优。剪枝实际索引、量化 scale、可用精度和稀疏 kernel 都会改变存量及运行成本，等标称位数不等等吞吐、等时间或等 HBM。

### [Style Over Substance v1](https://arxiv.org/html/2307.03025v1#S4)

New #205。§2 将 40 个筛后的问题各制备 12 个回答条件，人工检查修改后有 5,280 个含换序的配对实例，并非 5,280 个独立问题。§§3–4 分开考察位置、长度、事实与措辞；Table 3 按 Accuracy 单列后 GPT-4 对正确和多项重大事实错误的 Elo 为 1200/794，而众包为 1056/1030。众包的准确性 Elo 仍偏向长答案：短且正确为 963，低于有多项重大事实错误的长答案的 1030。不能将不同评分协议 Elo 横减当绝对准确率、或把众包实验替专家验证。生成对照、事实核查和多路裁判都算成本。

### [Retrieval Data Importance Learning v1](https://arxiv.org/html/2307.03027v1#S3.SS2)

New #206。§2 优化检索子集的验证效用，用数据入选权重松弛，再剪源或调权；可加效用和有限裁断的估计思路不能直接当每个黑盒生成调用都免费。WikiFact 的 GPT-JT 6B 单一版本，Table 1b 与附录 Table 5 一致列 .333/.380/.392（原检索、重权、剪除），与 §3.2 段中百分数有不一致，只采用两表同口径，不解释成另一个关注点。用固定任务的验证数据和域分组，不能给检索证据或其它任务真实性盖章，也未算成通用线上延迟下降。

### [Distilling Large Vision-Language Model with OOD Generalizability v1](https://arxiv.org/html/2307.03135v1#S4)

New #245。§4 把教师视觉向量误差、批内视觉关系的对比监督和文字读出分开。在 ResNet18 学生、CLIP ViT-L/14 教师下，Table 2 的 Food101 只拟合特征 MSE .24，分类加图像对比的误差 1.29；Table 1 对应的 OOD 零样本却为 17.0 与 30.5。比较同时改损失，不能把高 MSE 当作改善原因，也不把 teacher 数据的人口叫未见。教师编码、样本、标签和下游评测要同计，只说明低特征误差不足以替代真正消费任务。

### [VideoGLUE v1](https://arxiv.org/html/2307.03166v1#S5.SS2)

New #250。§§4–5 并列末层冻结读出、多层池化、训练低秩适配器与全量适配。Table 5 的多层池化中 CoCa 与 CLIP 的 Charades 为 19.6/41.5，而 Table 6 的低秩适配列为 45.8/44.2；AVA 同一低秩口径为 26.6/24.5。这不是更换示例一个分数就能给骨干总体排序。计算预算不同，论文的可训练 FLOPs 不包括对应的全部后训练、推理或目标工作量，不能用综合分代替任务切片。

### [Function-specific Serverless Scheduling v2](https://arxiv.org/html/2205.10176v2#S5.SS1)

Replace #324。对 [v1](https://arxiv.org/pdf/2205.10176v1#page=6) 不重收标签调度或 124.38 MB 数据本地性实验。v2 §5.1/Figures 7–8 实测一个双区 OpenWhisk：若服务只在边缘网络可达，云工作者即使容量空闲也不合格。原调度在该实验错误放置后重复使用同一仍可分配的节点；改为可达性硬门与停止策略后，该轮调用可完成。可跨区读的 DB 则可把本地设为偏好、仍允许回退。特征分析为 mock，样本数未披露；§5.4 另一工作负载有至多 60% 超时/错误且被排除，不可用成功样本签可用性、隔离或 LLM 延迟。控制器同步拓扑和校验的成本不免费。

### [Streaming Multilingual Speech Model v2](https://arxiv.org/html/2211.02499v2#S3.SS3)

Replace #350，只采 [v1](https://arxiv.org/pdf/2211.02499v1) 未有的 §3.3 Table 5，同时对读 §3.1 Table 2。CoVoST2 的 SM² 211M 模型在 0.32/1/30 秒分块条件下，AL 分别为 1443/1870/5766 ms；平均语音约 5.7 秒，最后一列实质离线。相应德→英 BLEU 32.3/34.0/36.4。同一容量不保证共享训练权重，增加看见的语音会增加可用信息但延后翻译；分块长度、AL 和服务端耗时不是同一个量，硬件墙钟及并发未由这表披露。不从弱监督结果推断文本或语音任务全都得益。

### [Memory-efficient NLLB-200 v2](https://arxiv.org/html/2212.09811v2#A1)

Replace #362。[v1 第 7 页](https://arxiv.org/pdf/2212.09811v1#page=7)已有 80% 裁剪、重复串造成评价差，以及全局阈值与逐层裁剪的 spBLEU 降幅 1.75/0.53；不当作新效果。v2 附录 A/Table 6 新给 30 种语言验证人群内按语言资源分层的输出长度比例，并报告同为约 80% 剪枝时，对完整模型的长度比例偏移，全局阈值约 +0.16、逐层约 +0.04。只取新分组诊断。完整模型、语言对和固定预算是前提，低 spBLEU 不能单独区分内容偏差和重复；EOS 专门专家尚属假设，不证明 GPU 负载平衡、动态 offload 或可把未知请求只载入少数专家。

## 5. 缺口与下一步

本窗无尚可执行的待办。#205 的长度偏差方向已更正并独立读回，主题停点与 14 行来源处置见[日级独立复核](../_sources/daily-20230708/DAY_REVIEW.md)。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** 暂停的腾讯来源仅在解除暂停后重开。其余旧目录与当前回填的日级缺口，只在取得 §2 所列可定日的目录、实际发布或具名原始材料后定点重开。现有访问和停止依据见 [机构原件](../_sources/daily-20230708/DISCOVERY.md#机构原件)。

## 6. 复核

复核者：Dalton（非作者）
结论：通过

[首批独立复核](../_sources/daily-20230708/INDEPENDENT_REVIEW.md)和[日级独立复核](../_sources/daily-20230708/DAY_REVIEW.md)覆盖 19 项候选、9 对确版、主题停止和 14 行来源；Ch44、Ch22 的实际 Books POST 通过。最终仅[重新读回 #205 修正句](../_sources/daily-20230708/DAY_REVIEW.md#最终只读回-205)，确认众包 Accuracy Elo 偏向长答案，短且正确 963 低于长且有多项重大事实错误 1030。保留项不计作覆盖通过。
