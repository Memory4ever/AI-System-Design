# Daily Research — 2024-04-19

**规范：** V3
**窗口：** 2024-04-18 ～ 2024-04-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:12:51+08:00

## 1. 结论

Meta 首次发布 Llama 3 的 8B／70B 预训练与指令版，给自托管增加了真实可选的权重和配套模型卡；这不是 7 月技术报告或 405B 的发布。论文侧值得区分三组“看起来等价、实际上不等价”的决策：训练显存不能从静态分片比例直接推出，增加同一提示的采样数不能代替检验提示内容或位置变化，而比较推理库也不能用单一离线时间或算子 FLOPs 代理不同到达流量下的服务表现。

本窗独立验收 33 个家族（1 个机构发布、24 篇首次公告正文、8 项重要修订）。已有相应 Books 原理或证据尚只支持局部结论，无需改书。目录历史覆盖限制和可用证据分开记录。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)过滤 2024 年 4 月的研究标题与 `pubDate`，核到 4 月 14 日与 BJT 4 月 20 日的 Instruction Hierarchy 条目，不入本窗。 | 已检查 | 不把后来迁站 RSS 日期当成旧技术首公开时间。 |
| SRC-ANTHROPIC | [研究入口](https://www.anthropic.com/research)、[新闻研究主题索引](https://www.anthropic.com/news?subjects=alignment)，定点核 4 月 Circuits 线索，[原页](https://www.anthropic.com/research/circuits-updates-april-2024)标 4 月 26 日，不入本窗。 | 已检查 | 现代目录不能证明未保留条目为零。 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 8 页](https://deepmind.google/blog/page/8/)与[第 9 页](https://deepmind.google/blog/page/9/)、[论文第 5 页](https://deepmind.google/research/publications/page/5/)和 [Research Blog](https://research.google/blog/) 的 2024-04 月切片；后者 4 月 17/19 日相邻。Many-Shot 目录线索和 Gboard 4 月 18 日正文各自按 arXiv 事件去重。 | 已检查 | Many-Shot 作者条目日期为 4 月 17 日、仅提供摘要和 arXiv 正文入口；4 月 19 日 Gboard 博客是后来发布，见发现记录。 |
| SRC-META-AI | [Meta 研究入口](https://ai.meta.com/research/)；博客翻页的 4 月切片命中 [模型发布](https://ai.meta.com/blog/meta-llama-3/)与[责任说明](https://ai.meta.com/blog/meta-llama-3-meta-ai-responsibility/)，归同一发布。 | 已检查 | 不用媒体 benchmark 或 7 月技术报告补写 4 月评测。 |
| SRC-QWEN | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 有 4 月 16 日 CodeQwen，[第 7 页](https://qwenlm.github.io/blog/page/7/)回溯到 4 月 25 日，两者均不入本窗。 | 已检查 | 搜索不是全历史召回保证。 |
| SRC-DEEPSEEK | [机构](https://www.deepseek.com/)与[官方仓库](https://github.com/deepseek-ai)按 4 月 18 日技术发布线索定点检查；组织当日创建仓库查询无命中，不以该查询证明当日无 commit。 | 受阻 | 机构现页无本窗可穷尽历史目录。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可恢复的 2024 年目录最早为 5 月 29 日；[官方仓库](https://github.com/MoonshotAI)定点核当日，未找到可确认的研究发布。 | 受阻 | 博客公开页未覆盖 4 月历史切片。 |
| SRC-TENCENT-HUNYUAN | 按本次历史接力授权保持暂停，不打开；无本窗覆盖结论。 | 受阻 | 本授权范围内不恢复，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现版、[账号](https://github.com/zai-org)与[发布说明](https://docs.z.ai/release-notes/new-released)定点检索 4 月 18 日 GLM／多模态／训练，未获窗内原始发布线索。 | 受阻 | 当前技术目录不是当时逐日公告；未恢复历史切片。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和[博客](https://seed.bytedance.com/en/research)按 2024 年筛选分页；论文返回 47/52，博客 2/31，各到 `has_more=false`；当前可见结果无 4 月 16～20 日条目。 | 受阻 | 目录缺回行不能当窗内零发布；见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)可见目录与 [ERNIE 组织项目](https://github.com/PaddlePaddle/ERNIE)按 4 月 18 日架构/训练发布定位，未核到窗内原始材料。 | 受阻 | 未获得完整 2024-04 技术目录。 |
| SRC-XIAOMI-MIMO | [小米季报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与[官方仓库](https://github.com/XiaomiMiMo/MiMo)记录首次 MiMo 推理模型在 2025 年 4 月公开。 | 不适用 | 不以其他小米模型代跑此源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)技术目录，定点辨认相邻 abab 6.5 线索为 4 月 17 日，4 月 18 日未找到新技术原件。 | 受阻 | 当前目录不提供完整 2024 年 4 月切片，不能从转载导出本窗技术结论。 |
| SRC-ARXIV | [当日官方公告的存档](https://web.archive.org/web/20240418013637id_/https://arxiv.org/list/cs/new)，在约定的 12 个分类按机制主题找候选，至 New/Cross/Replacement 三组结束；原宽列表 364/39/273 行，并非逐篇审阅数。 | 已检查 | [发现与精确版本记录](../_sources/daily-20240419/DISCOVERY.md)。 |
| SRC-OPENREVIEW | 本窗未因需要会议原稿或审稿记录触发，历史接力不扩查暂停来源。 | 未触发 | 无。 |

不扫描每周来源；当日没有需要另行扩扫的按需来源，同一研究家族已有可读精确原件时不加扫全站。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing Meta Llama 3](https://ai.meta.com/blog/meta-llama-3/) | 2024-04-18 | 将 8B／70B 的 base/instruct 权重、版本化配置与防护工具分开交付，改变自托管兼容和责任边界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md)、`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md)、`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [Dynamic Self-adaptive Multiscale Distillation](https://arxiv.org/html/2404.10838v1) | 2024-04-18 | 同时蒸馏图文对比关系、特征和样本间相似性，动态调节损失并检验只依赖图像级输入的代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据限交叉检索任务 |
| [From a Lossless Compression Algorithm for Llama2 7B Weights](https://arxiv.org/pdf/2404.10896v1) | 2024-04-18 | 将低熵指数放进变长存储编码、算前还原原位宽，区分压缩和降精度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [BLOOMZMMS](https://arxiv.org/html/2404.10922v1) | 2024-04-18 | 冻结音频和文本模型，分开对齐转录与把语言侧多任务监督迁给语音；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练范围与所用基座配对 |
| [LLMem](https://arxiv.org/html/2404.10933v1) | 2024-04-18 | 把首迭代、chunk 生命周期和分片临时工作集计入微调可行性预测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md) |
| [Shears](https://arxiv.org/html/2404.10934v1) | 2024-04-18 | 冻结非结构化稀疏基座后搜索每层 LoRA 容量，分辨适配质量与稀疏执行；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未建立稀疏存储与 kernel 的实际收益 |
| [Uncertainty-Based Abstention](https://arxiv.org/html/2404.10960v1) | 2024-04-18 | 正确性、不可答与安全使用不同拒答读数，替代单一通用阈值的假设；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) |
| [OVAL-Prompt](https://arxiv.org/html/2404.11000v1) | 2024-04-18 | 将能力标签从物体实例下沉到部件像素区域，并单独核查区域能否交给动作端；2 + 1 + 2 = 5 | 标准完成 | 仅报告：开放词表仍依赖已给任务标签和局部感知条件 |
| [Many-Shot In-Context Learning](https://arxiv.org/html/2404.11018v1) | 2024-04-18 | 大量示例可压过预训练标签先验，但改善不单调，自生成示例与无解题过程的设置各有条件；3 + 2 + 2 = 7 | 深入完成 | 仅报告：固定任务的长提示可行边界，并非通用部署建议 |
| [LLM+A](https://arxiv.org/html/2404.11027v1) | 2024-04-18 | 同一模型下对比直接出计划与先读 affordance/后果条件，分开高层子任务和低层控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟操作观察不能签发真实控制 |
| [On the Empirical Complexity of Reasoning and Planning in LLMs](https://arxiv.org/html/2404.11041v1) | 2024-04-18 | 案例拆开表示完整下一步与搜索计算压力，不把 CoT 书写当成同质推理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部构造和预算，无普遍复杂度保证 |
| [Offset Unlearning](https://arxiv.org/html/2404.11045v1) | 2024-04-18 | 不改基座权重，通过受限输出接口比较推理期行为抑制与参数删除；2 + 2 + 2 = 6 | 深入完成 | 仅报告：黑盒仍要读取兼容输出分数，非参数删除或隐私保证 |
| [LAPTOP-Diff](https://arxiv.org/html/2404.11098v1) | 2024-04-18 | 数据驱动整层裁剪后，用 normalized feature distillation 修正各级监督量级；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 Stable Diffusion U-Net 切片 |
| [Fact](https://arxiv.org/html/2404.11129v1) | 2024-04-18 | 在 teacher 执行验证和 student 文本监督之间加入 trace 简化与可迁移筛选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验不证明 student 的忠实因果解释 |
| [Transferable Visual Prompting](https://arxiv.org/html/2404.11207v1) | 2024-04-18 | 固定模型而迁同一像素侧提示，对比保留通用特征与加入任务条件的代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：跨模型不等同出域与权限通用 |
| [Position Engineering](https://arxiv.org/html/2404.11216v1) | 2024-04-18 | 保持原文字序列，独立改变 prompt 各段的相对位置坐标；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#工程约束) |
| [In-Context Learning State Vector](https://arxiv.org/html/2404.11225v1) | 2024-04-18 | 将多批演示折叠为可注入的 head activation 状态，承担与原文提示不同的兼容约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部效果与 checkpoint 耦合 |
| [AgentKit](https://arxiv.org/html/2404.11483v1) | 2024-04-18 | 首次公开论文为既有依赖 DAG、after-query 改图与外循环组合提供对照和边界证据；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#template-realized-graph-与-trace-不是同一个对象) |
| [Paraphrase and Solve](https://arxiv.org/html/2404.11500v1) | 2024-04-18 | 固定推理轨迹数时把预算从同题面采样改拨给多个释义，观测到题面敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：释义成本及语义漂移尚不能由同预算轨迹数消除 |
| [Coarse-to-Fine Inference Efficiency](https://arxiv.org/html/2404.11502v1) | 2024-04-18 | 将实际请求长度与频率、分段热路径联检，避免离线比较替代 serving 选型；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md) |
| [PackLLM](https://arxiv.org/html/2404.11531v1) | 2024-04-18 | 逐输入以 PPL 选组合权重并在输出域融合，不要求为新成员重训 fuser；2 + 2 + 2 = 6 | 标准完成 | 仅报告：输出对齐、驻留与多个 scorer 使证据不等廉价路由 |
| [FedPFT](https://arxiv.org/html/2404.11536v1) | 2024-04-18 | 分层保留代理模型覆盖面，再用两层次蒸馏减少 proxy 到 full model 的更新失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非 IID 编码器模拟实验不外推大规模客户端执行 |
| [Mixture-of-Attention](https://arxiv.org/html/2404.11565v1) | 2024-04-18 | 固定先验分支分配布局，软路由控制何处混入个性化 attention；2 + 1 + 2 = 5 | 标准完成 | 仅报告：主体与场景仅经验解耦 |
| [Private federated discovery of out-of-vocabulary words for Gboard](https://arxiv.org/html/2404.11607v1) | 2024-04-18 | 对开放词表的端侧贡献，区分逐项本地随机化与只可访问汇总后的发布保证；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Factorized Diffusion](https://arxiv.org/html/2404.11615v1) | 2024-04-18 | 在逐步去噪中按线性图像分解合成不同条件的 noise estimate；2 + 1 + 2 = 5 | 标准完成 | 仅报告：像素域分解适用，不能直接迁给任意 latent 通道 |
| [DreamerV3 v2](https://arxiv.org/html/2301.04104v2) | 2024-04-18 | 重要修订：扩大固定配置 benchmark，补对照与鲁棒性证据；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) |
| [Attention Satisfies v2](https://arxiv.org/html/2309.15098v2) | 2024-04-18 | 重要修订：缩为 10 个数据集，并新增 confidence 互补性和风险分段对照；不重复评分 | 深入完成 | 仅报告：局部白盒诊断不作为事实证书 |
| [ML-Bench v2](https://arxiv.org/html/2311.09835v2) | 2024-04-18 | 重要修订：变更仓库、任务和样本分母，并明确预算下的子集比较；不重复评分 | 深入完成 | 仅报告：历史 comparator 的口径纠正，不改目前 gate |
| [EgoPlan-Bench v2](https://arxiv.org/html/2312.06722v2) | 2024-04-18 | 重要修订：修正评测基线表并与 in/out-of-domain tuning 口径对齐；不重复评分 | 深入完成 | 仅报告：离线下一动作选择不是闭环控制 |
| [On Diversified Preferences v4](https://arxiv.org/html/2312.07401v4) | 2024-04-18 | 重要修订：新增对齐实验证据，分开 RM 准确性、校准与生成策略；不重复评分 | 深入完成 | 仅报告：重排/偏好切片，不能泛化为在线策略安全 |
| [Scaling Down to Scale Up v3](https://arxiv.org/html/2312.14972v3) | 2024-04-18 | 重要修订：增供给侧总延迟与 judge 排名分歧证据，不只比每 token 价格；不重复评分 | 深入完成 | 仅报告：产品场景和历史计价的局部比较 |
| [Retrieval-Augmented Generation: Is Dense Passage Retrieval Retrieving? v2](https://arxiv.org/html/2402.11035v2) | 2024-04-18 | 重要修订：扩大 DPR 前后的表示和编辑反例，分辨知识探针与真实检索结果；不重复评分 | 深入完成 | 仅报告：仅 BERT-DPR 训练设置，不能将局部编辑归因改成普遍 RAG 机制 |
| [AttentionStore v2](https://arxiv.org/html/2403.19708v2) | 2024-04-18 | 重要修订：评测设置的中间激活精度声明由 FP32 改为 FP16；不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#object-store-kv-reuse-需要-layerwise-object-identity) |

## 4. 证据与知识整合

### [Introducing Meta Llama 3](https://ai.meta.com/blog/meta-llama-3/)

4 月公告 `Model architecture`、`Training data` 与[当日模型卡快照](https://github.com/meta-llama/llama3/blob/67a8d004beadbb449ed9786ed01dbc47a5f431fe/MODEL_CARD.md)支持：相对标准的文本 decoder-only Transformer；约 128K 是**词表**，8,192 tokens 是发布配置的序列口径；两个尺寸均用 GQA，预训练序列以 mask 阻止跨文档 attention；作者披露 15T 以上训练 token，后训练公开 SFT、rejection sampling、PPO、DPO 的组合，未给出将增益分解到各组件的严格对照或足以重训的材料与配方。公告明确还有更大型号和报告待发；不把[后续论文](https://arxiv.org/abs/2407.21783)中的配置倒填。作者自动和内部人评并非同一协议，不把榜单作采用品质证据。

本次的系统变化是这两种尺寸的 base 和 instruct 产物可按 [特定许可证](https://github.com/meta-llama/llama3/blob/main/LICENSE)单独交付。同期[责任说明](https://ai.meta.com/blog/meta-llama-3-meta-ai-responsibility/)把权重、Llama Guard 2 额外筛选层、开发者自己的产品约束分开；没有端到端防护或可重训保证。Ch11 已以 tokenizer/id/权重绑定处理兼容，Ch15 `Grouped-Query Attention` 解释 KV 头共享，Ch59 区分产物身份与部署批准，不重复写书。

### [Dynamic Self-adaptive Multiscale Distillation](https://arxiv.org/html/2404.10838v1)

§3 Fig. 1、§4 Tables 1–6 分别检查对比、特征、相似度蒸馏及动态平衡器。作者在 Flickr30k/MSCOCO 检索与固定 teacher/student 下比较去除各损失和归一化的变体，表中 Recall 会随配置变动；仅图像级输入的局部效果不能签发区域级定位、通用对话或部署效率。保留在报告作 encoder 蒸馏的条件证据。

### [From a Lossless Compression Algorithm for Llama2 7B Weights](https://arxiv.org/pdf/2404.10896v1)

§2.1/Table 1 在所选 Llama 2 7B 权重矩阵上按矩阵统计 BF16 biased exponent，把符号与尾数直接携带；与同一预处理权重文件的 gzip/bzip2 比是文件口径。§§3–5 把自定义精度、ANS 解码单元和 token-factory 示例分开，降低尾数精度是另一条有损路径；FPGA 单元读数不等 GPU 全链路，更不覆盖所有权重、码表或负载。Ch54 已承载按指数变长编码、原值解码及元数据/启动开销。

### [BLOOMZMMS](https://arxiv.org/html/2404.10922v1)

§2/Fig. 1 先由冻结输出头上的 CTC 对齐 speech adaptor，再用转录、多任务 synthetic targets 或混合监督训练映射；§4/Tables 1–6 的 T/MI/TMI 不能合并成对所有语言统一的提升。语音识别与翻译/NLI 是不同输出协议，语音任务拓展仍受 MMS 与 BLOOMZ 的能力及合成文本约束，不是跨任意模态的协议。仅报告。

### [LLMem](https://arxiv.org/html/2404.10933v1)

§§4–6/Fig. 2–6 将 CUDA/context 和 chunk 预留、FP16 参数和梯度的复用、首步出现的 Adam 状态、未按 chunk 的输出头、ZeRO-3 聚合与 TP 临时缓冲分开，再用可容纳 batch 和通信启发式选择候选并行法。§7/Fig. 7–8/Tables 2–3 的 Colossal-AI、PyTorch 2.0.1、CUDA 11.7、最多四张 V100 和 Alpaca 指令微调中能筛掉部分 OOM 选择；DNNMem 是作者重实现，且分配器和不均匀 rank 会带来误差。不能当作任意 runtime 的精确峰值或优化器，仍要测首步与稳态；Ch39 已明确区分常驻分片、gather 临时峰值与实测。

### [Shears](https://arxiv.org/html/2404.10934v1)

§3 Fig. 1 的顺序是一次性剪枝冻结 LLM、再训共享的 elastic LoRA、最后选子网。§4 Tables 4–6 的 LLaMA-7B/MPT-7B 匹配目标模块对照显示在受测 50% 非结构化稀疏下 rank search 相比固定 LoRA 更有价值，dense 对照并非同样明显；能力证据是特定算术/常识评测，不是 N:M、真实 sparse storage 或 GPU kernel trace，不能由非零参数量推出延迟。保留报告。

### [Uncertainty-Based Abstention](https://arxiv.org/html/2404.10960v1)

§§3–5、Tables 1–3、Fig. 3 将答错、不可答和安全分三类，统计输出不确定性与对话措辞代理分别建模。不可答任务上的措辞信号不等于模型知道答案，在已答候选上的条件正确率提升也不能不报覆盖率。安全结果限作者的对齐模型和特定数据人口，且使用关键词判定，不能替代真实输出政策或独立审核。重复采样/访问概率也有开销；Ch66 已区分风险、覆盖、评分器与 release threshold，只采用这种解释边界。

### [OVAL-Prompt](https://arxiv.org/html/2404.11000v1)

§§III–V、Fig. 1、Tables I–III 以 RGB-D 物体部件 mask 接开放词表语义，用 VLM-only 和去 reprompt 两个消融检验 grounding；标注 F1 与后续有限抓取试验分开，UMD 测试仍把对象/能力标签列表作为输入，不能把零额外微调等同从未接触待选概念或任意控制成功。仅报告。

### [Many-Shot In-Context Learning](https://arxiv.org/html/2404.11018v1)

§3/Figs. 2–6 的 Gemini 1.5 Pro 任务并不单调：翻译大致随示例增加，XSum 过 50 shots 反退，跨到同类 XLSum 切片走势不同；不能从可用 context 得到更多即更好的调参法。§4/Figs. 7–9 的 Reinforced ICL 先生成并按正确答案筛 rationale，Unsupervised ICL 放同域题但不放这些解题过程，两者不能笼统称无监督训练。§5/Figs. 10–12 的标签翻转和合成线性分类只证明某些先验可被覆盖，不是普遍外推；数量、顺序、标签和 prompt token 预算要分别控制。作者未给服务 TTFT/SLO；生成、筛选与更长 prefill 需独立计价。保留该历史实验，不把结果外推为 Ch75 的通用 context admission 规则。

### [LLM+A](https://arxiv.org/html/2404.11027v1)

§3/Fig. 2 将给定 detector 观察转给计划和动作生成，affordance 与模型预估后果作为附加条件。§4 Tables 1–3 比较无条件提示、ReAct 和受测方法；GPT-4 观察的是 detector 对象框，评估是 Language-Table/CLIPORT 的推、抓、放模拟任务。失败结果不能靠模型自己声明动作可行绕过，未测现实安全包络或开放环境控制。仅报告。

### [On the Empirical Complexity of Reasoning and Planning in LLMs](https://arxiv.org/html/2404.11041v1)

§4 与 Figs. 2–7 分开检查 GSM8K、最大独立集、出行约束与 Game of 24，对比 CoT 轨迹、显式状态和 ToT 搜索。中间状态写全可降低局部预测难度；若局部选择本身难，展开候选才可能有帮助。受测模型、prompt/微调样本和查询预算不同，不能直接归因成通用理论下界或免费换优性能。仅报告。

### [Offset Unlearning](https://arxiv.org/html/2404.11045v1)

§3/Fig. 1、§§4–5/Table 2–3 与限制：不修改目标权重，只在输出分数上施加小模型差量；要求目标允许读取相容的 logits，不能把只有文本或有限 top-k 的商用 API 当作已支持。TOFU 是虚构实体及指定 forget/retain 样本，比较输出抑制与保留任务代理，未核权重删除、调用其他接口的结果或法律意义上的删除。小模型驻留与逐 token 计分不免费；仅保留行为界，不进入 Books。

### [LAPTOP-Diff](https://arxiv.org/html/2404.11098v1)

§3 Algorithm 1 先据校准样本为 U-Net 层打分，再重训补质量；Figs. 3–4 将各级 feature reconstruction 的量纲重新平衡，区别手工丢层。§4 Tables 1–3 比较实际含不同 SDXL/v1.5 checkpoints、任务分辨率及采样设置的作者结果；不能把删层比作等比例全 pipeline 加速或把作者检验扩到 DiT。仅报告。

### [Fact](https://arxiv.org/html/2404.11129v1)

§3 Figs. 2–4 以有期望答案的视觉程序执行轨迹为 teacher，剪无关 AST、合并/桥接生成语言监督，再筛掉依赖程序工具但不宜让纯模型迁移的 trace。§4 Tables 1–5 的 MiniGPT4/OpenFlamingo 与对应指令参照、rationale 加工消融说明有局部 transfer；已知答案约束不是中间证据真值，训练后的模型也不在推理时运行原程序。仅报告。

### [Transferable Visual Prompting](https://arxiv.org/html/2404.11207v1)

§§3–4/Figs. 2–3/Table 1–4 固定已测视觉语言模型，在像素输入侧学共享提示；检查只用普通 visual prompt 时未见模型特征偏移，再对照特征一致性与 CLIP 任务增强。CIFAR 等局部任务的向未参与训练模型迁移，不证明任意分辨率、预处理及目标分布下还能读同一提示，也不等比 LoRA 更准，成本对照绑定附录 C。仅报告。

### [Position Engineering](https://arxiv.org/html/2404.11216v1)

§2.2、§3/Figs. 2–4、Tables 1–4：把不参与实际 attention 的占位解释为位置索引空隙，保持文本和顺序，以训练集网格搜后在测试集比较原连续位置方案；RAG 的 Llama2-13B-chat 和 ICL 受到指令段及数据集条件影响，无指令对照的变化可能很小。不能从相对距离推出某权重一定单调变化，也不保证任意文本 API 能注入位置。Ch13 `工程约束` 已要求 KV/cache 和生成时的 position transform/IDs 一致，因此不能以 token 相同复用一份不同坐标下的 KV，不需新设书稿段落。

### [In-Context Learning State Vector](https://arxiv.org/html/2404.11225v1)

§§3–6/Fig. 1/Table 1 先由 Llama-2-7B/GPT-J-6B 的 attention head 激活提状态向量，再用 inner/momentum 更新或分治合并；比较常规 10-shot、基础 task vector 和优化后的向量。这会改变消费示例的接口，需直接读写所选层的激活，分批提取的成本也未消失。不能把该状态当作文本组的无损或跨 model cache。仅报告。

### [AgentKit](https://arxiv.org/html/2404.11483v1)

Fig. 2 规定节点读依赖输出及经声明的上下文，附录 Alg. 2 拓扑执行当前图，after-query 钩子可影响图或外部状态；这些能力已见于 4 月 10 日的 [PyPI 0.1.0](https://pypi.org/project/agentkit-llm/0.1.0/)，其论文链接仍是占位。本窗增量是论文的组装案例和对照：Crafter 中图在循环中再被调用，单次拓扑不能证明所有外层循环可恢复。Tables 1–2 的 Crafter 三次试验混用多模型，WebShop 只测前 100 个样本，对照不是改变图表示的预算匹配实验。Ch81 已区分模板、实际图、trace 和 durable commit。

### [Paraphrase and Solve](https://arxiv.org/html/2404.11500v1)

§§2–5/Fig. 3/Tables 1–5：相同总推理 sample 数分给多题面，与原题面 self-consistency 竞争；报告局部优势集中在部分原始难题和模型/集，释义调用、挑选及其等义校验并没有因为轨迹数相同被配平。题面变动的重复测量可做鲁棒性信号，不把语义变动或共享数据下的相关轨迹当成独立观测。仅报告。

### [Coarse-to-Fine Inference Efficiency](https://arxiv.org/html/2404.11502v1)

§§3–4：Table 2 是 LLaMA-2 7B/13B 的离线总时间，Fig. 1 是 7B 的 Long2Short 不同到达率下 vLLM/MII 的延迟与吞吐，不能拿离线名次决定 serving 并发。Tables 3–4 和 Fig. 2 又把 prefill/decode 的模块成本与序列长度分开，不用 FLOPs 推导 kernel 或请求级瓶颈。仅适用于作者所选版本、硬件和工作负载；Ch46 已用到达负载和请求生命周期区分离线与在线。

### [PackLLM](https://arxiv.org/html/2404.11531v1)

§3 与 §§4–6/Tables 1–2：用 prompt PPL 定权，先对齐词表再对输出组合；测试包括 C4/S2ORC 与选择题，不是任意在线长生成。相同文本在不同 tokenizer 下 token 事件未必自然等价，有限映射与输入长度敏感性须同质量/推理预算一起核对，多个模型 prefill 和驻留不等省算路由。仅报告。

### [FedPFT](https://arxiv.org/html/2404.11536v1)

§3/Figs. 1–3 代理不删整层而保留各层经压缩的部分神经元，并在联邦微调前/中对齐层和单元；§4 Tables 1–5 使用 BERT/RoBERTa/ViT 与 Dirichlet 标签偏斜客户端模拟，以消融检查两步贡献。命题限有对应权重或 teacher 读口的代理训练，目标对齐不提供隐私或任意规模稳定性。仅报告。

### [Mixture-of-Attention](https://arxiv.org/html/2404.11565v1)

§3/Figs. 2、4、6 的固定 prior 和可训 personal branch 由每位置、每层/步的软路由融合；§4 基于 SD 1.5 的图像对照和相同 seed 下换主体说明局部可控，但两分支都付费，远处小脸和多人退化，主观保持布局不是可证明 disentanglement。仅报告。

### [Private federated discovery of out-of-vocabulary words for Gboard](https://arxiv.org/html/2404.11607v1)

exact-v1 §2 定义两种邻接：改变用户的一项贡献，和改变该用户跨天的全部贡献。§3 的 trie 每轮只报告随机化后的前缀贡献，限制参与与贡献量；Theorems 1–2 把逐项本地保护和只读匿名聚合后的逐项中心保护分开。§4/T1 是在已知词表中检验覆盖，§4.1 是另一组 en-US 生产人口上的 OOV 统计，不可把验证切片参数/覆盖移作另一人口保证；§5 将 user-level 保护与可外部验证的 TEE 列为后续方向。Ch72 已要求以邻接、贡献单位、组合和服务端可见性界定保证；不能以单项隐私替整段输入、同一用户历史或系统部署保证。4 月 19 日博客另属后续发布。

### [Factorized Diffusion](https://arxiv.org/html/2404.11615v1)

§3/Fig. 2 将同一噪声状态的各 prompt 预测按线性分解投影再求和，§4 用 DeepFloyd IF 例示频带、颜色、运动等像素分解，Tables 1–2 与 Fig. 9 区分挑选结果和随机样本。各条件预测都付费，有随机失败；论文明确不把像素算子套到任意 latent。仅报告。

### [DreamerV3 v2](https://arxiv.org/html/2301.04104v2)

精确 v2 `Learning algorithm`、`Results`/Figs. 1、3–6，和 [v1](https://arxiv.org/pdf/2301.04104v1) Fig. 1 局部对照：v2 扩到如 ProcGen 与 DMLab 的单列结果并加固定超参的 PPO 基准，不把原始 Minecraft 故事当再首发。RSSM 以真实 replay 校正可预测状态，actor/critic 在 action-conditioned imagination 学习，部署采 actor 而非每步树搜。鲁棒化与缩放消融限定于已测试域/训练预算；固定超参不是跨域共享同一权重，也不证明任意物理环境。Ch25 `Imagined rollout` 已承载模型训练的消费者与部署路径区别。

### [Attention Satisfies v2](https://arxiv.org/html/2309.15098v2)

与 [v1](https://arxiv.org/html/2309.15098v1) 对照：v2 §5/Table 1 缩为 10 个数据集，Fig. 6、附录 B/E 增加 risk 切片及 confidence/attention 读数比较；探针并不普遍超过置信度，组合可能互补。标签依赖受限事实集合和作者核对，Llama-2 的 attention 关联不是可泛化因果归因，预测分数也无事实核验权限。仅报告。

### [ML-Bench v2](https://arxiv.org/html/2311.09835v2)

[v1](https://arxiv.org/html/2311.09835v1) 的 10,040 样本/130 任务/14 仓库不能与 v2 的 9,641/169/18 对比得分。v2 §§2–5、Tables 1–3 分开 Raw README、BM25、Oracle 提供的信息，以及商业 API 的 quarter-set/full-set；通过实际执行评价仓库任务，同一分母才允许比较 agent、oracle 和检索的贡献。只保留实验口径修正，不将 appendix 的失败归因外推到生产代码安全。

### [EgoPlan-Bench v2](https://arxiv.org/html/2312.06722v2)

[v1](https://arxiv.org/html/2312.06722v1) 对照：v2 Table 2 将 GPT-4V 纳入本表并将 Video-LLaMA 数值与 Table 3 的 all 集对齐；Table 1 总问题数仍为 3,355，谱系仍是 Epic-Kitchens/Ego4D。§§3–5 的任务是按过去视频、当前观察和目标从候选中选下一动作，部署演示在模拟器；不能由离线选项正确率批准长序列闭环动作。仅报告实际纠正。

### [On Diversified Preferences v4](https://arxiv.org/html/2312.07401v4)

相对 [v3](https://arxiv.org/html/2312.07401v3) 的已有 RM、重排对照，v4 §§5–6 将 reward accuracy/ECE 与对齐实验分节核实，不能把单一域准确率上升当所有人偏好的校准。MORE 用多数据源梯度组合处理偏好冲突，新增设置仍绑定偏好集、score 及下游方案，不是对真实人群长期效果的独立证据。仅报告。

### [Scaling Down to Scale Up v3](https://arxiv.org/html/2312.14972v3)

相对 [v2](https://arxiv.org/html/2312.14972v2) 的单 token 时延与 Jaccard，v3 §VI Figs. 10–15 另给整请求时延和排序重叠口径；文本长度差异使每 token 胜负不自动成为产品延迟胜负，自动 judge 也不能替人评。成本曲线依赖作者实例、利用率和当期计费，只用作切片证据，不能推出普遍降本。仅报告。

### [Retrieval-Augmented Generation: Is Dense Passage Retrieval Retrieving? v2](https://arxiv.org/html/2402.11035v2)

与 [v1](https://arxiv.org/html/2402.11035v1) 比，v2 §§2–4/Tables 1–4 拆开几个 hard-negative 的闭集 probe 与 top retrieval，并给出了 BERT 编辑的正/反方向、邻近误差与编辑成功分母。probe 可读到部分信息并不保证 DPR 会检索到同一 passage；编辑可能外溢，训练集也不是被编辑的测试样本。限原 DPR 的 BERT backbone 和所用事实读口，不能据此认定检索不需要外部知识，或把相关性提升当参数化记忆删除。仅报告。

### [AttentionStore v2](https://arxiv.org/html/2403.19708v2)

核对 [v1](https://arxiv.org/html/2403.19708v1) 与 v2 `Experiments` 的 `Models` 原段：中间激活从 v1 声明的 FP32 改为 FP16，不能把两版的实验条件混填，也没有证据证明具体实验运行时为什么改变记法。Mistral-7B 的长序列 A100 切片在 v1 已有，v2 将其图调整到 25–26；同一会话分层缓存、搬回与位置的边界没有因图号改变。部署需分别计 GPU、host 与存储；Ch45 的 KV 身份/读写时序仍适用，不把这次说明当新机制。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。未运行作者代码或重做实验。

- Seed 论文及博客目录存在 47/52 与 2/31 的回行差额；未获得对应 2024-04-18 的完整原始日期切片，不将其用于覆盖成功或零命中结论。恢复时只用能归日的官方内容（包括更新日期）或带身份和发布时间的等价归档补查缺行。
- DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 当前入口的历史目录可见性限制见 §2；没有确定需等待的已识别正文，若取得当日官方历史索引或原始发布日期，只重开受影响来源与候选，既有证据不重跑。
- 腾讯混元源按接力要求暂停；没有本窗覆盖结论。仅新授权解除暂停后从当日官方归档恢复，不从本轮重扫。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对本日原榜、Meta 初始权重/模型卡及同家族早期工件。两轮定点复核将 AgentKit 的 04-10 DAG 工件与 04-18 新实验证据分开，补入此前漏列的 Gboard v1（不并入隔日厂方部署说明），将 Ch13 已有论点的 6 分位置坐标案例按标准审阅。核查实际 8 项修订及 BurstAttention、IL-CLIP、攻击类等排除，保留测试分母、模型卡、有限对照和版本口径，未宽化来源。逐项核对已覆盖论点、报告限制与不改 Books 的结论。
