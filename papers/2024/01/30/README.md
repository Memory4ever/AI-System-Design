# Daily Research — 2024-01-30

**规范：** V3
**窗口：** 2024-01-29 ～ 2024-01-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:30:30+08:00

## 1. 结论

从 01-29 官方公告恢复 471 个原始位置，独立复核收录的 14 个候选。Ch37 加入模型未冻结时的训练与交付布局约束，Ch76 加入固定支持证据后的 reader 干扰对照；两处均完成[写后复核](../_sources/daily-20240130/INDEPENDENT_BOOKS_POST.md)。EAGLE 的实验增量、DeepSeek-Coder 的协议纠错与各自母事件分开。SliceGPT 和 Universal Predictors 的正文证据不代首公开日期。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)解析 1,441 条并转北京时间，01-29 无条目，边界为 01-25/01-31 | 已检查 | 限此官方 RSS |
| SRC-ANTHROPIC | [当窗 Research 档](https://web.archive.org/web/20240129103120id_/https://www.anthropic.com/research)和其后[近邻档](https://web.archive.org/web/20240129230607id_/https://www.anthropic.com/research)，可见文章日期均止于 01-14 | 已检查 | 限同期 Research 可查目录 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2024/01/)及[DeepMind 选编目录](https://deepmind.google/research/publications/page/6/)；本窗 arXiv #235 与机构条目日期跨窗 | 受阻 | 缺 01-26 同核心正文，证据局限见 §5；选编不是全量论文库 |
| SRC-META-AI | [官方 Code Llama 更新](https://ai.meta.com/blog/code-llama-large-language-model-coding/) 与三份当窗固定模型卡；增加 70B artifact 而非同期可采的新机制 | 受阻 | 已处理明确 release；缺日级机构技术档，后版技术稿不回填 |
| SRC-QWEN | [次日 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)最晚两条 01-25、01-23 | 已检查 | 限该公开 Blog 索引 |
| SRC-DEEPSEEK | arXiv Replacement #469；对读 DeepSeek-Coder v1/v2，FIM 起始标记有纠错 | 受阻 | 已核本修订；机构同期目录未恢复 |
| SRC-MOONSHOT | [同期主页](https://web.archive.org/web/20240129143743id_/https://kimi.moonshot.cn/)为前端壳；[官方回顾](https://platform.kimi.com/blog/posts/kimi-latest)将平台注册公测列为 01-31 | 受阻 | 需 01-29 开发者原公告或作者技术稿 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查询 | 受阻 | 只在用户明确恢复后重开 |
| SRC-ZAI | [当时活动的官方纪要](https://www.zhipuai.cn/zh/news/8)确认 01-16 GLM-4 技术开放日；01-29 官网主题补检未见可归窗原件 | 受阻 | 需可定日的 Research/GLM 技术目录或具名稿 |
| SRC-BYTEDANCE-SEED | [官方 2024 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)论文本窗实体为 0，技术博客返回条目也无本窗 | 受阻 | 声明总数与实体不符，不能用于全量覆盖 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)无可回溯至 01-29 的同期索引；官方域补检按日期和模型/训练/推理主题 | 受阻 | 需同期文心技术目录或 01-29 作者原稿 |
| SRC-XIAOMI-MIMO | [公司报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：MiMo 首发 2025-04 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | [发行人公司历史 p.2](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)仅确认 abab6 为 2024-01；[官方 Blog](https://www.minimax.io/blog)及日期主题补检未恢复同期切片 | 受阻 | 带日时标的当窗稿或官方列表才能重开 |
| SRC-ARXIV | [当窗实档](https://web.archive.org/web/20240129050229id_/https://arxiv.org/list/cs/new)，三段到 #471，分类和主题切片、具名修订见[发现记录](../_sources/daily-20240130/DISCOVERY.md#作者收束) | 已检查 | SliceGPT、Universal Predictors 的外部首公开归属不作正证 |
| SRC-OPENREVIEW | 按需定点查看 [SliceGPT forum](https://openreview.net/forum?id=vXxardq6db) 和 [会议稿](https://openreview.net/pdf?id=vXxardq6db) | 受阻 | 可读 PDF 系后来会议稿，forum/API 无法确认同期版首次公开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The Case for Co-Designing Model Architectures with Hardware](https://arxiv.org/html/2401.14489v1) | 2024-01-29 | 从相近参数规模缩到每卡 GEMM 形状、tile 和波次资格的联合选择；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#tp-degree-的约束)，写后通过 |
| [The Power of Noise](https://arxiv.org/html/2401.14887v1) | 2024-01-29 | 区分相关但不支持的文档与随机无关文档，并测位置、数量和 reader 的交互；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)，写后通过 |
| [DeepSeek-Coder v2](https://arxiv.org/html/2401.14196v2) | 2024-01-29 | 重要修订：更正 §3.1.2 的 FIM 起始标记，纠正示例的输入协议；不重复评分 | 深入完成 | 仅报告：特定文档更正，不是新训练机制 |
| [EAGLE v1](https://arxiv.org/html/2401.15077v1) | 2024-01-29 | 与旧机制分开，只收同一特征和不同 token 对齐的受控试验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，不采用有型号冲突的测速 |
| [MResT v1](https://arxiv.org/html/2401.14502v1) | 2024-01-29 | 全球慢观测与本地快观测按不同频率融合，验真实/仿真边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限控制任务，不是通用低延迟保证 |
| [Do Not (Always) Look Right v1](https://arxiv.org/html/2401.14556v1) | 2024-01-29 | 按层选择解开因果 mask，只在已给全输入的标注任务比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是自回归前缀可见性修正 |
| [CAQA v1](https://arxiv.org/html/2401.14640v1) | 2024-01-29 | 用可知图结构控制引文支持的推导级数并对照人工集；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成结构标签不是现实来源权威 |
| [Under the Surface v1](https://arxiv.org/html/2401.14698v1) | 2024-01-29 | 将合成数据自身偏差与训练后的继承、交叉人口反退分开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定模型、数据分布及诊断方法 |
| [MPTQ-ViT v1](https://arxiv.org/html/2401.14895v1) | 2024-01-29 | 按激活分布及敏感度组合量化规则，区分只换表示与全图路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不从分类准确率推吞吐 |
| [ProxyQA v1](https://arxiv.org/html/2401.15042v1) | 2024-01-29 | 用不可见代理问题验长文覆盖，与评审一致性分报；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理覆盖不等篇章质量或事实审计 |
| [Black-Box Access Is Insufficient for Rigorous AI Audits v1](https://arxiv.org/html/2401.14446v1) | 2024-01-29 | 将审计命题与可授权访问面逐项匹配，不用黑盒代签不可见证据；2 + 2 + 2 = 6 | 深入完成 | 仅报告：采用可见性边界，不作攻击或侵入 |
| [CoWorld v3](https://arxiv.org/html/2305.15260v3) | 2024-01-29 | 重要修订：增跨任务/环境多源选择及成本证据；§4 补母事件审阅，本窗不重复评分 | 深入完成 | 仅报告：限定模拟任务、源成本和目标回报 |
| [LLM-R v2](https://arxiv.org/html/2307.07164v2) | 2024-01-29 | 重要修订：增加只检索的对照及去目标标签消融；§4 补母事件审阅，本窗不重复评分 | 深入完成 | 仅报告：示例相关性不是来源或答案事实凭据 |
| [ECoFLaP v2](https://arxiv.org/html/2310.02998v2) | 2024-01-29 | 重要修订：增非模块化 CLIP 及局部评分预算对照；§4 补母事件审阅，本窗不重复评分 | 深入完成 | 仅报告：无相同可执行稀疏 kernel 验证 |

## 4. 证据与知识整合

### [The Case for Co-Designing Model Architectures with Hardware](https://arxiv.org/html/2401.14489v1)

v1 §III/Table II 列出 FLOPs 相近时，hidden/head/TP 与 batch×sequence 如何仍落到不同的单卡 GEMM 形状；§V Fig. 5 的 V100/A100 微基准呈 tile、末波不足和框架换 tile 导致的不连续。§VII-A 的 6 卡训练节点与常见 2/4/8 卡部署提示模型设计不能只满足一种节点；§VII-B 的 SwiGLU 约 8/3 是参数配比起点，不是性能最优约束。作者 §III 主要分析单卡，并未证明通信、PP、SP 整体同时最优；§VII-C Pythia 同时改变层数/头数/hidden，不是只改单一参数的因果对照。精度/受测矩阵身份及具体工作点应绑定各自图表，不能由摘要推线上到达负载、SLO 或等质量。

按[独立写前复核](../_sources/daily-20240130/INDEPENDENT_BOOKS_PRE.md)已在 [TRAIN-TENSOR-PARALLEL「TP Degree 的约束」](../../../../books/part-04-training-system/37-tensor-parallel.md#tp-degree-的约束)末尾插入一段：模型未冻结时用训练/目标部署各自的可行布局筛结构，两端不要求同一个 `p`；不同布局需验权重重分和数值回归，再核实际 per-rank kernel、KV 复制、通信、显存及端到端质量与性能。保留原有固定模型选 TP 路径，不迁移微基准倍率。[独立写后复核](../_sources/daily-20240130/INDEPENDENT_BOOKS_POST.md)已检查实际段落与邻接。

### [The Power of Noise](https://arxiv.org/html/2401.14887v1)

v1 §§4–5，NQ-open、Contriever/FAISS、Llama2/MPT/Falcon/Phi-2；模型为 4-bit、greedy、最多生成 15 tokens，判分是回答包含任一参考答案，不是引用正确或事实支持。Table 1 的 Llama2 gold-only 0.5642，在 far 条件加一份相关但不含答案的文档后为 0.4586；Table 2 的 MPT near 四份无关文档为 0.2930，对 0.2148；同格 Falcon 从 0.4330 到 0.3949。Oracle gold 固定不等于真实检索可以取得 gold；排除了会截断的格子，同篇数不是等长度，不能把收益归给噪声本身、从注意力图推内部因果，或推荐线上注入随机文本。

按[独立写前复核](../_sources/daily-20240130/INDEPENDENT_BOOKS_PRE.md)已在 [AGENT-RAG「先拆开证据交付、实际消费与评价人口」](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)原 oracle 段后插入一段：固定金标支持和 reader 分比相关但无支持与随机无关，并另测位置及实际可见内容。等长配平、引用支持及拒答分报是工程诊断建议，不是作者实验条件；不与 retriever 的训练负例混同。[独立写后复核](../_sources/daily-20240130/INDEPENDENT_BOOKS_POST.md)已检查实际段落与邻接。

### [DeepSeek-Coder v2](https://arxiv.org/html/2401.14196v2)

同 [v1 的作者实审](../27/README.md#deepseek-coder-v1) 按修订而非又一次首次公开。对读 [v1 §3.1.2](https://arxiv.org/html/2401.14196v1#S3.SS1.SSS2) 与 [v2 §3.1.2](https://arxiv.org/html/2401.14196v2#S3.SS1.SSS2)，前者在样本前缀之前误重复 hole 标记，后者改为 start，后续 hole/end 未变，与段落说三个 sentinel 一致。精确版另有 §4.1.3 的基准入口脚注、Table 7 两个数字补百分号；抽取的段落/表格未见变更 FIM 比例或性能值。该更正会影响按论文重建输入协议，不证明训练代码、权重或结果随 v2 改变；无新通用机制，保留版本纠错，不写 Books。

### [EAGLE v1](https://arxiv.org/html/2401.15077v1)

New #280；[标 2023-12-08 的作者页](https://sites.google.com/view/eagle-llm)已有预测特征并输入已抽样 token 的设计。v1 §5.3.2/Fig. 10 新增 Vicuna 7B、MT-Bench 的 feature-only、token-only、未移位组合、移位组合四向对照；主要采用输入架构最接近的两种组合，移位对有一个非精确特征输入的接受率更有利，不能估计任意长预测链漂移。换投影的 feature-only/token-only 不当严格因果控制；单模型不证服务吞吐、量化或分布一致。§5.2 正文的 7B 与同节 Table 4/摘要 13B 冲突，不用其速度值。Ch48 已有特征预测、原采样验证及 acceptance 成本，实验差额只留日报。

### [MResT v1](https://arxiv.org/html/2401.14502v1)

New #42。§§4–5 用相对低频的第三视角和高频局部输入共同产生控制动作，Table 3 分比 5 Hz、20 Hz 单分辨率与多分辨率；MT-Dynamic 成功率 4.2/12.2/73.6，MT-Coarse 则 82/81/82。动态任务是模拟，实际设备的有限插入/拾取在 Table 5–7 分账；不是频率倍增便会提高所有任务成功率。不能把观测频率直接当 VLM 服务时延。

### [Do Not (Always) Look Right v1](https://arxiv.org/html/2401.14556v1)

New #69。§§3–5/Table 2 比 Llama2-7B/Mistral-7B 的全因果、全放开及验证选的按层策略；固定的是序列标注任务，不是后续 token 尚未到达的生成。指标是四数据集的 micro F1，选择后的最佳组不代表跨任务固定取消某层必胜；训练目标和比较的 RoBERTa 参数规模也不可等同。仅支持已具全上下文的任务可以回验读右侧的边界。

### [CAQA v1](https://arxiv.org/html/2401.14640v1)

New #113。§§3–4/Tables 2–6 用知识图路径/分叉等构造不同复杂度和部分支持等标签，按难度分度量；同表 zero-shot 和微调模型的监督预算不同。Table 7 的 ALCE-Manual 另检迁移，合成文本经模型改写且结构可知，不代表所有现实文档在引用正确性和来源权威上同分。分开评价标签质量、推导完整和来源权限，不能把多跳评审分数当真实支撑已经验过。

### [Under the Surface v1](https://arxiv.org/html/2401.14698v1)

New #138。Fig. 4/Table 4 将标签、偏好与生成样本的分布诊断和后续学习分开；Table 8 以相同 RoBERTa 架构分别训练人/模型偏好，在两种验证人口交叉评。个别人工分歧被模型输出压掉的例子和第一阶段分布差异，不单独决定部署偏差；训练后交叉读数也仅限此数据与教师，不推广到普遍合成样本。

### [MPTQ-ViT v1](https://arxiv.org/html/2401.14895v1)

New #211。§§3–4 把非对称 post-GeLU 及 Softmax 长尾用不同量化规则处理，再按敏感度分配精度；ImageNet 校准从 32 张图抽样。Tables 1–2 固定 Softmax/LayerNorm 为浮点，Table 3 才属全模块量化，不直接拼成同一路径。COCO Table 4 只抽 1 张用于校准、报告 AP；不支持任意数据稳定，也没有足以选实际整数执行吞吐的同配置证据。

### [ProxyQA v1](https://arxiv.org/html/2401.15042v1)

New #267。§§3–5 用独立布尔代理题检查生成报告能否支持所需内容，而非比单条参考长文；Table 1 分易/难和 GPT-4/GPT-4-Turbo 两个评审，Table 2 的平均长度也随模型变，不能把覆盖差全归于生成质量。Table 3 以多数与个体不同聚合方式对照人评一致性；评审不能答 ≠ 文中没有依据，答对也不能证明篇章组织、真实性或无多余错误。

### [Black-Box Access Is Insufficient for Rigorous AI Audits v1](https://arxiv.org/html/2401.14446v1)

New #24。§§2、4–5/Fig. 1/Tables 1–2 区分黑盒行为、经过授权的有限/完整内部观察和系统外文档。黑盒评估可确认指定输入分布的输出表现，不能代签训练数据来历、权重因果解释或部署文档。可见内部执行也不能证明现实工作流权限、问责或发布过程。这里是方法和证据权限的对照，不是测出最低访问度或安全覆盖率；仅留防御和审计授权边界。

### [CoWorld v3](https://arxiv.org/html/2305.15260v3)

Replacement #351。v1 §§3.1–3.3 已用源在线世界与目标离线世界做表示对齐，以源 critic 限制目标值高估；目标数据不可用真实交互扩展，来源不是免费或默认同分布。[v2 Tables 1–2](https://arxiv.org/html/2305.15260v2) 已有 DMC/Meta-World，但还没有 v3 的跨源控制。按这一母机制首次评分 2 + 2 + 2 = 6，不改日期。v3 §§4.2–4.5 Table 2 的 6 个 Meta-World 任务、3 seeds，人工 best-source 的平均 4241，多源 4094；Table 5 单任务另报带来源训练的运行成本，不把合计收益当同计算或实机可靠性。新结论只限候选源对回报与预算的影响。

### [LLM-R v2](https://arxiv.org/html/2307.07164v2)

Replacement #369。[v1 §4 / Table 1](https://arxiv.org/html/2307.07164v1) 用有真值标签的奖励模型离线蒸馏到示例检索器，在线不提供真值；第 2 到第 3 轮总均值 66.5→66.4、阅读理解 59→58，不是轮数单调获益。母事件首次评分 2 + 2 + 2 = 6，不改日期。v2 Tables 1–2 新增 E5/SBERT 等只检索基线、去候选真值标签的奖励模型对照，后者 63.8 比全配少 1.9 个聚合点。适用 LLaMA-7B 与原任务汇总、方差只报告随机基线重复，不能当任意 reader 的质量或真实事实检索认可。

### [ECoFLaP v2](https://arxiv.org/html/2310.02998v2)

Replacement #400。[v1 §§3–4 / Table 1](https://arxiv.org/html/2310.02998v1) 先以全模型显著性分逐层稀疏预算，再按层压缩；BLIP-2 在 0.5 稀疏率下分别测问答/说明/检索，不由任务均值推出运行时收益。母事件首次评分 2 + 2 + 2 = 6，不改日期。v2 §4 Table 2 新增 CLIP 0.4 稀疏率的 11 项 zero-shot 分类，有相同局部方法、不同预算分配的分组；例如采用 Wanda 局部预算版本的宏均值 45.3 低于原 Wanda 47.2，不能把“跨层分配”笼统当普遍增益。不据静态非结构稀疏推真实推理速度或显存。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- [EAGLE v1](https://arxiv.org/html/2401.15077v1)：只采用 §5.3.2/Fig. 10 的新增对照；取得含同一四向对照的定版早稿才重开增量日期，取得定版 §5.2 配置或作者更正才重开 7B/13B 的独立速度数字。旧机制保留原归属。
- [SliceGPT v1](https://arxiv.org/html/2401.15024v1)：§3 区分 RMSNorm 连接下的正交换基与随后 PCA 有损截断，Table 1 的 WikiText2 困惑度也不能当等质量。New #256 证本窗 arXiv 公告，但有更早会议同核心正文线索，论坛首版/API 403、当期 CDX 无命中；隔离此项，不纳候选或 Books。只由带可复查公开日期和实际正文的论坛首版、作者稿或同期 release 重开，晚出的接受或会议规则不能证明单篇首公开。
- [Learning Universal Predictors v1](https://arxiv.org/html/2401.14953v1)：New #235 证 01-29 arXiv 公告，机构目录标 01-26 并仅链同一论文。§§3–4/Figs. 2–4 读过：有限 UTM 截断、256 训练/1024 测试有外推反退，宽上界不证普适预测；暂不把这些结果当本窗正面证据或写 Books。只有 01-26 带正文的作者发布、定版快照或能限定机构记录含义的原始版本链才重开归属；不移动当日榜。
- 外部保留：Meta/Seed 需可按当窗复查的研究档或具名原件，DeepSeek/Moonshot 需当窗开发者或作者公告，智谱/文心/MiniMax 需同期定日研究档或原稿。只重开对应 §2 行；不以产品卡、空索引、HTTP 403 或外窗纪要证明无遗漏。
- 混元仅用户明确恢复才重开，不用其它入口替代。

## 6. 复核

复核者：主协调者（非日报作者及本次 Books 写入者）

结论：通过

[日级来源核对](../_sources/daily-20240130/DISCOVERY.md#独立日级范围核对)复算原榜、关键机构及 OpenReview 的实际停止，核全 14 个候选身份、版本与实际证据，并分层抽核排除和重要修订。[十二项证据回执](../_sources/daily-20240130/INDEPENDENT_EVIDENCE.md)保留 EAGLE 的型号局限、Meta 独立发布与未取得的同期论文边界；另两项按[写前](../_sources/daily-20240130/INDEPENDENT_BOOKS_PRE.md)与[实际写后](../_sources/daily-20240130/INDEPENDENT_BOOKS_POST.md)核到了 Ch37/76 正文。没有把历史目录隔离项记为已查全。

机器校验：V3 通过。
