# Daily Research — 2024-09-27

**规范：** V3
**窗口：** 2024-09-26 ～ 2024-09-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:59:06+08:00

## 1. 结论

09-26 两份当期原榜一致，395 New、68 Cross、230 Replacement。证据审阅和独立验收覆盖 23 个家族（8 深入、15 标准）。Meta Llama 3.2、AlphaChip 与 CogVideoX 公开集成各保工件和实现边界。AlignedKV 的完整驻留和按次读取位宽区分已整合 Ch45，独立写后通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml)、[API changelog](https://developers.openai.com/api/docs/changelog) 09-26→10-01。 | 受阻 | Moderation 的 RSS 时间与跨日的早期独立上界处置见 §5；缺研究日级可分页目录。 |
| SRC-ANTHROPIC | [News](https://www.anthropic.com/news)、[API 变更](https://platform.claude.com/docs/en/release-notes/overview)，定点对照旧 Contextual Retrieval。 | 受阻 | 现目录未恢复本日完整研究条。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024) 与 [Gemini 日志](https://ai.google.dev/gemini-api/docs/changelog)。 | 受阻 | AlphaChip 官方案例及权重可定点，机构全日目录欠缺。 |
| SRC-META-AI | [Connect 当期公开](https://about.fb.com/news/2024/09/metas-ai-product-news-connect/)、[Models #150](https://github.com/meta-llama/llama-models/pull/150)、[FAIR](https://ai.meta.com/research/)与 [同月工程档](https://engineering.fb.com/2024/09/)。 | 受阻 | 版本原卡、工件、接口分查。FAIR 旧日清单欠缺。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/)与 [Qwen2-VL AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main) 具名版本。 | 已检查 | 09-25 corrupted checkpoint 修复属邻窗，不能作为本日。 |
| SRC-DEEPSEEK | [API 变更](https://api-docs.deepseek.com/updates/)和 [作者 V2.5 工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)的历史日期。 | 已检查 | 可见时段没有本日独立模型/接口；保夹窗范围。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30 和 [作者组织](https://github.com/MoonshotAI)。 | 受阻 | 早版联网搜索完整首发资料未恢复，不从月份定位本日。 |
| SRC-TENCENT-HUNYUAN | 保持用户停整源与同身份，未发送请求。 | 受阻 | 等明确授权恢复且原入口可读时定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)及 [限日 CogVideo PR](https://github.com/zai-org/CogVideo/pulls?q=is%3Apr+created%3A2024-09-25..2024-09-27)。 | 受阻 | 已核 #362、#364、#365 的日期与精确差分；仅旧研究目录未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[公开索引](https://seed.bytedance.com/en/public_papers)，分别查 2024 两类型 offset 0、20、40。 | 受阻 | 论文结果只有分页壳，博客首段部分，实际止点见旁证。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)及 [作者 Release](https://github.com/PaddlePaddle/ERNIE/releases)查当期。 | 受阻 | 缺原同日研究及正文档。 |
| SRC-XIAOMI-MIMO | [原作者技术报告](https://arxiv.org/abs/2505.07608v1)及官方项目日期。 | 不适用 | 项目首公开 2025。 |
| SRC-MINIMAX | [英文旧新闻](https://www.minimax.io/api/news?page=9&locale=en)、[中文旧新闻](https://www.minimax.io/api/news?page=9&locale=zh)同日邻界。 | 受阻 | 当前最早页仍未及本窗，缺完整日级原件。 |
| SRC-ARXIV | [窗内 08:55Z 回放](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new)、[14:56Z 回放](https://web.archive.org/web/20240926145642id_/https://arxiv.org/list/cs/new)及 DataCite 发布方切片。 | 已检查 | 395 New、68 Cross、230 Replacement 的主线题摘、定点工件与重要修订已处置。 |

[原始覆盖与归属](../_sources/daily-20240927/SOURCE_EVIDENCE.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Llama 3.2：轻量文本与视觉适配的两条路线](https://github.com/meta-llama/llama-models/pull/150) | 2024-09-26 | 同家族文本压缩与跨注意力视觉入口均在原发布工件。3 + 2 + 2 = 7 | 深入完成 | 仅报告：限定公开模型工件和所测用途，现有 Vision Adapter 概念分别承载。 |
| [AlphaChip：从原有图布局策略到具名预训练检查点](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/) | 2024-09-26 | 新增由 20 个旧块起步的公开检查点与部署说明。重要修订，不重复评分 | 深入完成 | 仅报告：给出旧块经验和下一库块的原工件 及作者案例。 |
| [AlignedKV：按误差预算少读存储位面](https://arxiv.org/html/2409.16546v1) | 2024-09-26 | 从保有的完整浮点字节布局有选择地加载精度位面。2 + 2 + 2 = 6 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#位宽分配必须说明误差在哪个坐标中衡量)。 |
| [动态宽度投机：把 beam 的联合检查与候选产生解耦](https://arxiv.org/html/2409.16560v1) | 2024-09-26 | 动态修改草稿宽度而保持所定义目标采样。2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅采用该论文定义的 beam sampling。 |
| [FusionANNS：CPU/GPU/SSD 共同承担索引阶段](https://arxiv.org/html/2409.16576v1) | 2024-09-26 | 向量索引、近似打分和精搜分层消除盲目请求。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测向量库的分层索引与重排，保服务与检索分账。 |
| [FLaRe：先保持任务能力再做普通机器人适配](https://arxiv.org/html/2409.16578v1) | 2024-09-26 | 普通机器人策略分阶段验再训练和适配。2 + 2 + 2 = 6 | 标准完成 | 仅报告：良性导航、操作及固定在役条件。 |
| [INT-FlashAttention：区分整数乘加和在线归一化](https://arxiv.org/html/2409.16997v1) | 2024-09-26 | 两次整数矩阵积和浮点在线归一化按误差预算分离。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md)。 |
| [合成工具数据：把接口正确、上下文和实际评测分离](https://arxiv.org/html/2409.16341v1) | 2024-09-26 | 分别测合成指令、接口参数与下游模型效果。2 + 2 + 1 = 5 | 标准完成 | 仅报告：合成训练和固定评测协议。 |
| [视觉参数适配的排序取决于预算](https://arxiv.org/html/2409.16434v1) | 2024-09-26 | 在相同 ViT 族上分别改低样本预算、主干、池化和调参。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [视觉幻觉区分未看清与已有先验冲突](https://arxiv.org/html/2409.16494v1) | 2024-09-26 | 先把检测出的错误假说区分为 perception 与 cognition，再分别复核。2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [检索训练按任务意图生成查询](https://arxiv.org/html/2409.16570v1) | 2024-09-26 | 同一文档可以生成不同意图的查询，问题形态不足以覆盖检索。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [视频事件评价分开罕见事件与误导问句](https://arxiv.org/html/2409.16597v1) | 2024-09-26 | 用视频内容及时间敏感性拆开模型是否靠图像回答。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [将推荐 embedding 读移到互连侧](https://arxiv.org/html/2409.16633v1) | 2024-09-26 | 把低算量大流量的 embedding 读与上游稠密执行及物理传输分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [自对弈论证要独立检查裁判准确率](https://arxiv.org/html/2409.16636v1) | 2024-09-26 | 分别训练论证者与裁判，再改变裁判身份核证同一故事问答。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [幻觉分布是否可分与单条识别是两件事](https://arxiv.org/html/2409.16658v1) | 2024-09-26 | 用预测熵等统计指标比较两种文本群，并单列逐条诊断。2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [离散布局生成允许再检查已选 token](https://arxiv.org/html/2409.16689v1) | 2024-09-26 | 固定扩散底座用独立分类头提出疑似有错的位置，回到可重采样状态。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [CLIPFit 检查已有参数的局部调节](https://arxiv.org/html/2409.16718v1) | 2024-09-26 | 不增加 prompt 或 adapter，只训练文本 FFN 第二线性层偏置与图像 LayerNorm 参数。2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [PMSS 从矩阵骨架取两侧冻结子空间](https://arxiv.org/html/2409.16722v1) | 2024-09-26 | 用预训练矩阵列、行确定适配空间，只学习两者间的系数。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [多模态指代分配几何提示与视觉读出](https://arxiv.org/html/2409.16723v1) | 2024-09-26 | 把点、框和更一般的视觉提示变成可接入的区域条件。2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [预训练样本质量分数与多样性分开择取](https://arxiv.org/html/2409.16986v1) | 2024-09-26 | 作样本分组后联合质量和覆盖分配，而非在全局只取前分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [多语言剪枝以翻译激活分离语言选择性](https://arxiv.org/html/2409.16911v1) | 2024-09-26 | 通过单语和翻译对照识别对语言转换敏感的中间维度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本次对照及运行边界。 |
| [CogVideoX 接入 xDiT 并行示例](https://github.com/zai-org/CogVideo/pull/362) | 2024-09-26 | 把现成 xFuser 序列和 CFG 并行接到 CogVideoX 推理入口，保模型头数和进程组约束。重要修订，不重复评分 | 深入完成 | 仅报告：限本日差分及所测条件。 |
| [RagVL v2 补视觉 reranking 的召回和资源边界](https://arxiv.org/html/2407.21439v2) | 2024-09-26 | 把原 reranking 对照扩到小规格 InternVL2，并分检索 Recall@20、候选判级和单样本耗时。重要修订，不重复评分 | 深入完成 | 仅报告：限本日差分及所测条件。 |

## 4. 证据与知识整合

### [Llama 3.2：轻量文本与视觉适配的两条路线](https://github.com/meta-llama/llama-models/pull/150)

[原作者 Connect](https://about.fb.com/news/2024/09/metas-ai-product-news-connect/) JSON-LD 为 09-25T17:28:28Z，原 [Models #150](https://github.com/meta-llama/llama-models/pull/150) public created 17:28:13Z，均为 BJT 09-26。同 [精确发布 diff](https://github.com/meta-llama/llama-models/commit/1156e8676f57de65e085abde5b5e6bf79857ae6f.patch) 中 1B/3B 保 GQA、共享嵌入与标称 128K，端侧尺寸、权重格式、不同平台实际延迟分开。Vision 11B/90B 在 Llama 3.1 文本主干插入独立视觉塔与 cross attention 接口，图文输入而只输出文本，tile 条件和支持语种依具体模型；[联合发布方的实现证据](https://huggingface.co/blog/llama32)需匹配框架版本。原模型卡的 benchmark、128K 标称和生产端实测各自验收。

### [AlphaChip：从原有图布局策略到具名预训练检查点](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/)

原布局方法见 2021 Nature。09-26 [正式 Addendum](https://www.nature.com/articles/s41586-024-08032-5)公开，发行卷期另在 10 月；可读页只给导语，细节以 [作者同期原文](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/)和 [公开 checkpoint](https://github.com/google-research/circuit_training#pre-trained-model-checkpoint)为证。20 个较旧 TPU 块预训练，Ariane 的不同初始化例是启发与复用边界，不是新奖励函数。布局比线长/拥塞 proxy 与工艺 signoff、真实功耗频率分开，需后端重新判定。

### [AlignedKV：按误差预算少读存储位面](https://arxiv.org/html/2409.16546v1)

New #96。§§5–7/Figs.4–8 分候选 K 的估算和 V 的近似贡献，再按浮点精度读对齐的位面。保高精度完整物理状态，少读部分字节不等容量消失；记录选择成本、近期和设备特征。受测 V100/Llama2-7B 主计时是 128 输入、最长 8192 输出的 attention 路径，超模型原上下文 4096 是计时条件。Ch45 只补“完整驻留与按次读取”以及误差代价，实盘独立写后通过。

### [动态宽度投机：把 beam 的联合检查与候选产生解耦](https://arxiv.org/html/2409.16560v1)

New #101。§§3.1–3.2/Fig.2/Thms.3.1–3.2 按给定 beam sampling 轨迹产生并联合验收，动态草稿宽度与目标宽度分开。结论依 target beam 采样及提案校正条件，普通 beam search 与实际推理分布另核。

### [FusionANNS：CPU/GPU/SSD 共同承担索引阶段](https://arxiv.org/html/2409.16576v1)

New #109。§4/Figs.6–8 把层级索引、PQ 近似筛选及实际候选读分层，heuristic rerank 调整单查询的读放大。§6 在固定 Recall@10 或变动准确率条件下比较吞吐、时延与设备，负载重叠、PCIe 与缓存驻留不自动迁到 LLM 服务。

### [FLaRe：先保持任务能力再做普通机器人适配](https://arxiv.org/html/2409.16578v1)

New #111。§IV 从多任务旧策略启动，模拟交互的 RL、稳定策略及真实测试分开；§V 中既看已知能力，也分新任务/本体适配。成功要按具体环境和任务判定，无法由模拟本身批准真实运行或任何动作安全。

### [INT-FlashAttention：区分整数乘加和在线归一化](https://arxiv.org/html/2409.16997v1)

New #328。§3.2 Alg.1/Fig.1 的 QK 与 PV 使用 INT8 矩阵积累加为 INT32，在线 softmax 的缩放、max/rowsum 和 rescale 保浮点。Q/K 的 token scale 与 V 量尺按实现区别。Table 1–2 是人造分布的一层相对误差，Fig.2 是受测 kernel，不推出多层生成质量、端到端或其它硬件收益。

### [合成工具数据：把接口正确、上下文和实际评测分离](https://arxiv.org/html/2409.16341v1)

New #16。§§3–5/Tables 1–4 分 instruction 属性、API-call 序列参数与人工/自动核验，§6 比不同过滤数据训练后的 benchmark pass rate。ToolAlpaca 的未见工具是模拟工具；此处评估不授真实执行或工具权限。数据生成器、判断器和任务人口各有成本和偏差。

### [视觉参数适配的排序取决于预算](https://arxiv.org/html/2409.16434v1)

[目标原榜 New #48](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item48)。§§3–5、Fig.1 与 Table 1 在 VTAB‑1K 等协议比较 14 类 PETL 与线性探针，多种充分调参的方法在部分条件效果相近，低样本、跨架构和运行资源另读。不存在仅凭可训参数数量即可批准选择的结论。

### [视觉幻觉区分未看清与已有先验冲突](https://arxiv.org/html/2409.16494v1)

[目标原榜 New #76](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item76)。§3 Fig.2 以图像有无、问题和判断器作为不同输入消融，§4 的作者 VQA/POPE 切片检识别和进一步改正。模型裁判的分类是操作定义，正确性须回真实图像和独立标注。

### [检索训练按任务意图生成查询](https://arxiv.org/html/2409.16570v1)

[目标原榜 New #106](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item106)。§§2.1–2.4 与 Fig.1 定义 query descriptor，生成不同检索目的的正例，§3 对不同任务、基座及 few-shot 监督比较。合成问题质量、候选相似度与独立评测各有误差。

### [视频事件评价分开罕见事件与误导问句](https://arxiv.org/html/2409.16597v1)

[目标原榜 New #119](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item119)。Fig.2 与 Tables 1–2 分非常见事件和误导叙述；Fig.3 通过主动减弱可读时间对照来辅助解码。额外视觉推理成本、人工构造事件和输入顺序变化均不支持普遍时序推理。

### [将推荐 embedding 读移到互连侧](https://arxiv.org/html/2409.16633v1)

[目标原榜 New #141](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item141)。§§III–IV 分 profile、交换机附近的计算与数据布局，§VI 比 PIFS‑Rec 与 Pond/其它系统的设备假设。模块评估及原型和论文模拟分账，DLRM 模块吞吐不能等同真实 LLM 服务。

### [自对弈论证要独立检查裁判准确率](https://arxiv.org/html/2409.16636v1)

[目标原榜 New #143](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item143)。§§2–4/Figs.1、3 靠阅读理解任务区分真值、有限文本裁判、consultancy 与 debate。自我对弈角色用于验证评委准确性，不能用单一评委胜率推出事实可靠、开放式说服或执行能力。

### [幻觉分布是否可分与单条识别是两件事](https://arxiv.org/html/2409.16658v1)

[目标原榜 New #154](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item154)。§§3–4 Fig.1/Table 1 的 KS 比较指总体可区分性。模型大小、文本位置和不忠实数据生成均改变统计；不能把分布显著变成单例真值或开放问答的幻觉概率。

### [离散布局生成允许再检查已选 token](https://arxiv.org/html/2409.16689v1)

[目标原榜 New #172](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item172)。§§3.1–3.3/Figs.2–3 将 token 保留置信与扩散噪声日程分开，§4 在 Rico 等布局人口核质量及重采样预算。分类置信、模板和视觉/排版语义仍须独立验证。

### [CLIPFit 检查已有参数的局部调节](https://arxiv.org/html/2409.16718v1)

[目标原榜 New #189](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item189)。§3.2 与 Fig.2 将文本 encoder 的 FFN 投影（第二线性层）bias 与图像 encoder 的 LayerNorm 分开，§4 的 few-shot、跨数据集和消融读固定 base-CLIP 条件。既有参数更新可能改变原任务，不从少参数推部署成本。

### [PMSS 从矩阵骨架取两侧冻结子空间](https://arxiv.org/html/2409.16722v1)

[目标原榜 New #192](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item192)。§§3–4 Fig.1 与 §5 对读列/行子集、CUR 表达和学习 U。冻结骨架减少自由度也可能漏掉新任务所需方向，预训练权重选择和实际训练费用另验。

### [多模态指代分配几何提示与视觉读出](https://arxiv.org/html/2409.16723v1)

[目标原榜 New #193](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item193)。§§III–IV 分正常 VQA 输入和图形标注的几何编码，§V 对照举例、局部指向和数据范围。低级几何可指对象但无法认证属性或任意图像组合的引用关系。

### [预训练样本质量分数与多样性分开择取](https://arxiv.org/html/2409.16986v1)

[目标原榜 New #325](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item325)。§3 Fig.2、§4 的 Quad 对照把质量分、簇多样性与固定抽样量分开；预训练语料、模型和算力共同限制结果，采样器不是任意分布的因果质量真值。

### [多语言剪枝以翻译激活分离语言选择性](https://arxiv.org/html/2409.16911v1)

[目标原榜 New #290](https://web.archive.org/web/20240926085537id_/https://arxiv.org/list/cs/new#item290)。§4 Figs.2–4 检查单语和翻译提示的重叠，§5–6 再比不同模型与剪枝预算。激活幅度是受测任务代理，语言、方向、参数分布及部署时兼容不由该测量保证。

### [CogVideoX 接入 xDiT 并行示例](https://github.com/zai-org/CogVideo/pull/362)

PR #362 开启 09-26T03:26:59Z、合并 04:52:05Z。[固定补丁](https://github.com/zai-org/CogVideo/pull/362.patch)引现有 xDiT pipeline，区分 DP、CFG、Ulysses、Ring、TP、PipeFusion，示例对 Ulysses 固定检查 head count=30，模型和版本不得共用未经证实的 head 值。出口只特定组执行保存。该 patch 证明运行入口而非新并行算法、实际运行或通用加速。#364/365 同日先提请、次日合并，分别补例程说明和依赖，无新的体系设计。

### [RagVL v2 补视觉 reranking 的召回和资源边界](https://arxiv.org/html/2407.21439v2)

Replacement #577；v1 已有 CLIP 召回→视觉判断→生成及噪声对照。v2 Tables 2–4 用 InternVL2-1B/2B 复核旧流程，Appendix Tables 6–7 分开 Recall@20 和含 20 次候选判别的单样本总路径。测量锁定任务、人群、所选候选和模型，不能外推长期检索准确、答复事实性或每请求固定费用。

## 5. 缺口与下一步

[原始归属与停止点](../_sources/daily-20240927/SOURCE_EVIDENCE.md)。

**本窗终态保留项。** OpenAI、Anthropic、Google Research、FAIR、Kimi、Z.ai、Seed、ERNIE、MiniMax 的旧日目录或具名历史文档只到 §2 的已读边界。已明确停止的 Tencent 条目及同身份、既有 OpenReview 身份须用户明确恢复且原入口可用。具名 [Omni Moderation](https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model/) 的现产品页、版本及官方 API 只标 09-26，RSS 元数据 10:00 GMT 的同站历史时区可靠性有疑，恢复到的官方讨论与快照日期上界均越过本窗。取得当期在 16:00Z 边界两侧能对准的正式公告/在役接入或同版原回放后只重开此项。各保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：/root/weekly_org 与 /root/weekly_projects（非作者）

结论：通过

weekly_org 复核了 Meta #150、AlphaChip、AlignedKV 和 INT-FlashAttention，核对两份当期原榜与日期。AlignedKV 的 Ch45 由 weekly_org 进行独立写前、写后复核，写前 `105a38d6a5ce…`、写后 `78150ef63aec…`，只增一段和空行，原相邻与 index `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763` 保留。

weekly_projects 独立复算 693 个唯一版位及两份相同原榜、前榜日界，核阅剩余 17 个当日 v1 的方法与证据位置、CogVideoX #362 的准确补丁/合入及 RagVL 的前后版本。收窄 FusionANNS 测量章节、合成工具的评测边界和 CLIPFit 实际修改的参数。另复核 #364/365 窗口内首开、下一日合并，#358 在本窗外；Neuron-Level Attribution 的 v4 增加原表可视化，移至排除证据。分层抽检 9 个 New（5 个领域用途、2 个综述、1 个普通代码代理及 1 个操作风险身份），比对旁证所列 11 个 Replacement 的差分范围及原始目录限制，未逐篇重读其余宽榜。原 OpenAI 具名材料和目录缺口按 §5 保留。V3、相对链接、候选表和实际章内容抽验、Git 空白检查通过。
