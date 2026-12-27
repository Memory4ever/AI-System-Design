# Daily Research — 2023-02-18

**规范：** V3
**窗口：** 2023-02-17 ～ 2023-02-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:57:03+08:00

## 1. 结论

arXiv 当时公告仍缺原件；历史日程、精确 v1 收件和各自 DOI 登记把下表 37 项定在北京时间 02-17，均已读到相应证据。登记 640 个唯一 DOI 不等候选数或全榜覆盖。可复用的设计取舍是：自动并行必须同时看规划成本与累计步时（已整合至 Ch36）；偏好分布固定后，不同散度仍可能有不同的支持要求；并行生成局部预测也不意味着它们能各自走完整条去噪轨迹。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项逐原日戳裁窗 0 | 已检查 | 仅可读 RSS 历史切片 |
| SRC-ANTHROPIC | 当窗 Research CDX 空；最近实际定位 03-09，具名 [Moral Self-Correction](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models) 02-15 窗外 | 受阻 | 缺可读同期研究目录或具名同版原件 |
| SRC-GOOGLE-AI | [旧 Blog Atom 时间切片](https://blog.research.google/feeds/posts/default?published-min=2023-02-16T16%3A00%3A00Z&published-max=2023-02-17T16%3A00%3A00Z&max-results=50) 为 0；Pubs/DeepMind 同窗 CDX 空，两侧邻件不入窗 | 受阻 | Blog 已查，Pubs 与 DeepMind 缺同期索引；FRMT 归北京次日 |
| SRC-META-AI | [Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-16T16%3A00%3A00Z&before=2023-02-17T15%3A59%3A59Z&per_page=100&_fields=link,date_gmt,title)空；FAIR 精确窗 CDX 空，近邻为北京 02-18 | 受阻 | Newsroom 不替 FAIR 研究目录 |
| SRC-QWEN | [具名通义发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 晚于窗口 | 不适用 | 只限具名技术源，不涉及集团其他项目 |
| SRC-DEEPSEEK | [当前公开组织](https://api.github.com/orgs/deepseek-ai)为较晚项目，不能回推旧研究发布 | 受阻 | 缺同期目录或原件 |
| SRC-MOONSHOT | [现名项目组织](https://api.github.com/orgs/MoonshotAI) 03-28 才建立 | 不适用 | 只限所列 Kimi 模型路线，不代表团队前史 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 用户明确恢复后才定点重开 |
| SRC-ZAI | [GLM-130B 当窗提交查询](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-16T16%3A00%3A00Z&until=2023-02-17T15%3A59%3A59Z&per_page=100) 403 限额，现行 Research 非同期 | 受阻 | 缺同期具名技术原文或可用历史日志 |
| SRC-BYTEDANCE-SEED | [英语论文目录](https://seed.bytedance.com/en/public_papers) 2023 接口可见 11 条，最早目录标签 02-20 | 已检查 | 不代表完整旧目录，不把标签当首发 |
| SRC-BAIDU-ERNIE | [旧 ERNIE develop 日查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-16T16%3A00%3A00Z&until=2023-02-17T15%3A59%3A59Z&per_page=100) 403 限额，当前博客不覆盖 | 受阻 | 缺同期具名技术原文或可用历史日志 |
| SRC-XIAOMI-MIMO | [首代 MiMo 发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)始于 2025-04 | 不适用 | 仅限 MiMo 路线 |
| SRC-MINIMAX | [现行英语 Blog](https://www.minimax.io/blog)及当前项目入口非同期 | 受阻 | 缺同期题录或可定日期的具名发布 |
| SRC-ARXIV | [CS/CL/LG 历史旧榜](../_sources/daily-20230218/DISCOVERY.md#arxiv-原件补检和日期限制)同窗 CDX 空；后邻是 Mon 20 Feb 公告而非本窗。联合日期条件逐项核确版 | 受阻 | 原榜 New/Cross/Replace 无法全段恢复；现有候选继续审阅 |
| 补检：[DataCite](https://api.datacite.org/dois) | 裁 UTC 窗，三页 300/300/40 共 640 个唯一 arXiv DOI，按技术主线筛选 v1 | 已检查 | 登记只是最晚界，不能替代完整榜及更版事件 |

## 3. 候选与判断

本表 DOI、收件和公告约束见[窗口原始记录](../_sources/daily-20230218/DISCOVERY.md)、[首九项独立准入](../_sources/daily-20230218/ADMISSION_FIRST_NINE_INDEPENDENT.md)、[后十项及补收独立核对](../_sources/daily-20230218/LATE_TEN_INDEPENDENT_PAULI.md)、[后续含糊线索独立核对](../_sources/daily-20230218/ADMISSION_AMBIGUOUS_EIGHT_INDEPENDENT.md)和[主题补检原证](../_sources/daily-20230218/EVIDENCE.md#主题补检的精确证据)。均为可定日期的 arXiv 首版事件，不外推所有渠道的确切首发时刻。TREFree 已有 2022 同机制同对照公开稿，不重列。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Low-Resource Language Alignment v1](https://arxiv.org/html/2302.07912v1#S3.SS3) | 2023-02-17 | 对齐误差与标签投射的下游收益不一定同向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小语种词级投射的对照，不改变模型内部符号接口定义 |
| [InfoNCE v1](https://arxiv.org/html/2302.07920v1#S4) | 2023-02-17 | 将有限负例时可保簇的目标性质归因于函数类和增强条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离散模型的受限定理，不是连续表示训练保证 |
| [MiLEt v1](https://arxiv.org/html/2302.07958v1#S4) | 2023-02-17 | 分开主动识别任务的策略与执行策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅受控模拟，任务簇与额外交互预算均未外验 |
| [PRedItOR v1](https://arxiv.org/html/2302.07979v1#S3.SS1) | 2023-02-17 | 分开语义条件修改与输出结构保持；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 编辑目标身份](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#恢复与编辑先要区分目标身份) |
| [CXL over Ethernet v1](https://arxiv.org/pdf/2302.08055v1#page=4) | 2023-02-17 | 远端 CPU 内存的透明接口保留协议但不消除网络代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 FPGA 路径，未改变在线显存状态的分层边界 |
| [MINOTAUR v1](https://arxiv.org/html/2302.08063v1#S3.SS2) | 2023-02-17 | 共享视频资源不消除模态入口和各任务输出协议差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ego4D 特定任务的轮转 batch 与切分对照 |
| [ChatGPT Query/Aspect Summary v1](https://arxiv.org/html/2302.08081v1#S4.SS2) | 2023-02-17 | 金标窗口和样本舍弃改变评价协议，非真实入口的人评；1 + 2 + 2 = 5 | 标准完成 | 仅报告：人工操作的旧配置，不推生产结果 |
| [MultiDiffusion v1](https://arxiv.org/html/2302.08113v1#S3) | 2023-02-17 | 同步聚合每一步的重叠局部扩散状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 共享画布状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Rhino v1](https://arxiv.org/html/2302.08141v1#S4.SS3) | 2023-02-17 | 将分片策略搜索的编译预算与反复支付的步时纳入同一取舍；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 并行策略选择](../../../../books/part-04-training-system/36-distributed-training.md#正确的并行策略选择顺序) |
| [Meta Prompt Tuning v1](https://arxiv.org/html/2302.08143v1#S5.T2) | 2023-02-17 | 用多任务 episode 学软 prompt 初始化，收益依任务族；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定骨干的软提示初始化，不替代任务选择与验证 |
| [f-DPG v1](https://arxiv.org/html/2302.08215v1#S3.SS2) | 2023-02-17 | 固定目标后改变拟合散度，目标支持决定某些方向是否可用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 KL 方向与支持](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径) |
| [EXTRA v1](https://arxiv.org/html/2302.08268v1#S2.SS1) | 2023-02-17 | 扩外部检索索引可不重训读器，但检索噪声仍传至生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Flickr30k/COCO 专用 caption 读器的受限对照 |
| [Boundary Guided v1](https://arxiv.org/html/2302.08357v1#S5) | 2023-02-17 | 寻找受控图像属性的去噪混合步与编辑空间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理距离与视觉模型条件，不是任意语义的控制协议 |
| [LEALLA v1](https://arxiv.org/html/2302.08387v1#S4.T2) | 2023-02-17 | 以教师约束缩小双语句向量并分测质量损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定语言与任务的质量前沿，无服务性能证据 |
| [ToM 反例 v1](https://arxiv.org/html/2302.08399v1#S2) | 2023-02-17 | 改观察权限与被问主体后按其视角重算标签；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 主体所知与实际环境状态边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [T2I-Adapter v1](https://arxiv.org/html/2302.08453v1#S3.SS3) | 2023-02-17 | 冻结去噪器并通过多层残差接入多个空间控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已受测控制与条件组合，不改变条件冲突边界 |
| [AIMC 硬件感知训练 v1](https://arxiv.org/html/2302.08469v1#S2.SS7) | 2023-02-17 | 分离器件误差的单层诊断与多层按敏感度分配保真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件校准模拟，不替实际 GPU 量化或推理实测 |
| [三层 LLM 审计 v1](https://arxiv.org/html/2302.08500v1#S4) | 2023-02-17 | 分开供方、模型发布与使用方的证据责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告：审计架构建议，不是已校验的采用规范 |
| [Text-driven Visual Synthesis v1](https://arxiv.org/html/2302.08510v1#S3.SS2) | 2023-02-17 | 以 decoder 特征和 latent 正则把去噪先验施加于可微输出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测输出的视觉取舍，未证明通用几何保证 |
| [多智能体视角迁移 v1](https://arxiv.org/html/2302.08084v1#S5.SS3) | 2023-02-17 | 同视图可用的通信协议在独立视角退化，可独立设置迁移验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型合成像素任务的受限反例，未验证现代 LLM Agent |
| [Biased Soft Labels v1](https://arxiv.org/html/2302.08155v1#S3.SS2) | 2023-02-17 | 分开真标签未进 top-k 与错误标签共现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：弱监督分类的受限误差条件，不是无真值教学协议 |
| [Shapley 可解释性反例 v1](https://arxiv.org/html/2302.08160v1#S5.SS4) | 2023-02-17 | 精确归因的排序仍不守局部逻辑相关性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小布尔范例不替通用因果识别或 LLM 机制读出 |
| [Task Reward Tuning v1](https://arxiv.org/html/2302.08242v1#S4.T2) | 2023-02-17 | 可训练任务代理和最终测量口径分离，且候选有好解不等会选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 代理分数与独立任务评价](../../../../books/part-04-training-system/31-rlhf.md#reward-hacking-与-goodharts-law) |
| [Gscore v1](https://arxiv.org/html/2302.08287v1#S5.SS2) | 2023-02-17 | 让无标签批次的可分性测量消费有标签历史校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：OOD 批次构造与基准范围，非普适无标签验收 |
| [MT Coreference v1](https://arxiv.org/html/2302.08464v1#S3.SS3) | 2023-02-17 | 无参考译文仍可用源标注验证目标指代的局部一致；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖性别可判别和目标词对齐，非一般长文指代能力 |
| [Multicalibration v1](https://arxiv.org/html/2302.08507v1#S3) | 2023-02-17 | 区分单标量可校准目标与需联立暴露条件的性质；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限分布与标量理论，不给 LLM 放行阈值 |
| [pix2pix3D v1](https://arxiv.org/html/2302.08509v1#S3.T2) | 2023-02-17 | 同一辐射场出相互对齐的图像和标签，为跨视角编辑提供状态接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单对象类别和训练相机估计，非完整世界状态 |
| [Norm-only 表达力 v1](https://arxiv.org/html/2302.07937v1#S3) | 2023-02-17 | 只训练仿射归一化参数的表达力取决于固定随机网络和额外宽度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：存在性没有给出训练或 Transformer 保证 |
| [Kohonen VQ v1](https://arxiv.org/html/2302.07950v1#S3.SS2) | 2023-02-17 | 每次分配允许邻近码共同更新，从而改变码本占用与局部结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定格与 VQ-VAE 的码本训练分支 |
| [APT v1](https://arxiv.org/html/2302.07994v1#S4) | 2023-02-17 | 在固定模型上将数据源的训练状态及其可读性分别管理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定图像分类任务，不等于训练数据删除 |
| [Shared Microexponents v1](https://arxiv.org/html/2302.08007v1#S3) | 2023-02-17 | 在同一组尺度下引入更细分组的指数移位，改变表示与累加设计的分工；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 Microscaling Format](../../../../books/part-05-inference-system/49-tensorrt-llm.md#microscaling-format-也有阶段身份) |
| [DocFlat v1](https://arxiv.org/html/2302.08079v1#S3.SS3) | 2023-02-17 | 分别扩张跨句可见范围和控制跨句信息写入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定文档翻译和 batch 组织，不是上下文通用规律 |
| [Latent-variable Distillation v1](https://arxiv.org/html/2302.08086v1#S6.SS1) | 2023-02-17 | 将蒸馏的潜变量分组与学生可精确边缘化的目标区分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：原 VQ-VAE 与概率电路证据，不比较不可测的教师真似然 |
| [RepAdapter v1](https://arxiv.org/html/2302.08106v1#S3.SS2.SSS2) | 2023-02-17 | 将训练时可分规模与部署时固定仿射折叠分别设计；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 线性兼容与合并](../../../../books/part-04-training-system/30-lora.md#低秩增量怎样进入线性层) |
| [符号推理策略 v1](https://arxiv.org/html/2302.08148v1#S3.SS2) | 2023-02-17 | 用控制实验分开监督链的输出粒度、构造策略与测试外推；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成推理长度比较，不签发普通推理的忠实性 |
| [LEVER v1](https://arxiv.org/html/2302.08468v1#S2.SS2) | 2023-02-17 | 候选程序的实际执行结果可以参与打分但不等真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限基准的选解反例，不授执行权限或生产正确性 |
| [FOSI v1](https://arxiv.org/html/2302.08484v1#S3.SS9) | 2023-02-17 | 只对少量曲率方向换二阶更新，须单列谱估计成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需要独立谱估计与端到端预算，未证明对大规模训练有净收益 |

## 4. 证据与知识整合

### [Low-Resource Language Alignment v1](https://arxiv.org/html/2302.07912v1#S3.SS3)

同人工词对齐比较传统和多语 Transformer 对齐器，并报告单语料量与序列长度切片；把对齐拿去投射 NER/POS 后，内在误差和下游收益没有总同向。适配需要双语数据，有限四组双语与三类任务不是语种或词表迁移保证。

### [InfoNCE v1](https://arxiv.org/html/2302.07920v1#S4)

在离散超立方编码、有限负例和指定增强关系上，若存在同时均匀又保簇的函数且不易保持增强约束地拆簇，可得到受限全局最小值结论。不可实现时换近均匀和闭包条件；更换函数类、增强、优化器可能使结论失效，不能把最小化的性质说成模型训练必然学语义。

### [MiLEt v1](https://arxiv.org/html/2302.07958v1#S4)

独立探索任务 latent 和簇，再交给执行策略拿回报；对照包含预设簇数误设以及无显式簇的 Ant-U。适应计入探索交互、拟合和 RL 预算，不将受控环境的回报提升用作真实任务类别或 LLM Agent 稳定性的证据。

### [PRedItOR v1](https://arxiv.org/html/2302.07979v1#S3.SS1)

扩散 prior 编辑源图 embedding，再以逆 DDIM 或 SDEdit 类起点保留外观结构。比较职责与要求、原图保持的可视样例，不训练权重仍有求逆和条件计算，不能把图例当同预算定量提升。目标身份与恢复证据已由 Ch24 管理。

### [CXL over Ethernet v1](https://arxiv.org/pdf/2302.08055v1#page=4)

CPU load/store 仍走本地 CXL 语义，远端数据另走 FPGA 桥、以太网和队列。原型 100 GbE/PCIe 4×8 的 64B 回环约 1.97 µs；板上缓存命中约 415 ns 是另一路径。论文引用的 RDMA 对照不是同设备 LLM A/B；未验证真实 GPU 并发、HBM 路径或服务 SLO。

### [MINOTAUR v1](https://arxiv.org/html/2302.08063v1#S3.SS2)

模态专用编码后共享 video grounding，输出仍保每类查询的时间区间或时空轨迹协议。Ego4D 对比公开基线、Table 4 对比轮转 batch 与并集抽样；模型、附加数据和任务口径不同，不能把结果解释为全部输出变成一个等价接口。训练混合仍需控制任务平衡。

### [ChatGPT Query/Aspect Summary v1](https://arxiv.org/html/2302.08081v1#S4.SS2)

英文会议 QMSum 的受限设置给 gold spans；长任务还可能分段或截断，SQuaLITY 有拒答后舍弃样本。ROUGE 指标间及 CovidET 短答均有反侧。操作由人工进行而评价主要是 ROUGE，完整人评留未来；不能解释成生产入口、任意上下文或独立人审收益。

### [MultiDiffusion v1](https://arxiv.org/html/2302.08113v1#S3)

并行生成各局部下一个去噪状态，再在同一画布坐标解聚合而非完成后拼图。精确边缘性质条件包含每步零残差和初始边缘分布正确。原式 4 权重先进入残差，平方后与式 5 所示权重的一般实数解可能不同；二值掩码才自动一致，不能泛化任意权公式。比较主要是视觉例；每步多 crop、冲突和峰值都需预算，已有 Ch24 同步共享状态。

### [Rhino v1](https://arxiv.org/html/2302.08141v1#S4.SS3)

从单设备 HLO、设备与通信约束编译出 SPMD/流水切分和逐卡任务 DAG。O2 先粗化图，再以子问题 ILP 和动态规划组合；O3 对全图求 ILP。同系统 Fig.10 的 GPT hidden 512/FP32 的实测，在超过约 36 层、约 3 万 HLO 指令的测例以 2 GPU 上更短的规划换 V100 M8 平台约 10% 的运行差；AllToAll 解释是作者推测，跨 CUDA 版本的框架数字不当生产倍数，不保证全局最优。Ch36 实际整合少花的规划时间能否覆盖后续累计步时，不以规划效率替代数值验收。见[写前独立审查](../_sources/daily-20230218/RHINO_PRE_INDEPENDENT.md)和[实际写后复核](../_sources/daily-20230218/RHINO_POST_INDEPENDENT.md)，不据此代签整日。

### [Meta Prompt Tuning v1](https://arxiv.org/html/2302.08143v1#S5.T2)

固定 T5-Large，源和目标少量 episode 用于学习软 prompt 初始，和随机初始化、普通多任务训练对照。Table 2 是对目标任务 PT 的相对 ARG，不是准确率点差；分类和 QA、近域和跨域并不一致。额外费用是源任务训练和元优化，不是简单换推理提示。

### [f-DPG v1](https://arxiv.org/html/2302.08215v1#S3.SS2)

先以奖励和参考策略确定目标，再以 f-divergence 拟合；改变散度不等改变任务目标。GPT-2-small 117M 受控试验多用 EMA 0.99，而 forward KL 的基线有解析口径；硬词条件可使目标质量为零，reverse KL 不适用该目标。不能从一类实验归纳统一排序；Ch31 已覆盖固定目标与方向边界。

### [EXTRA v1](https://arxiv.org/html/2302.08268v1#S2.SS1)

以图检索 caption，LXMERT 融合 Faster-RCNN 视觉区域与文字，GPT-2 通过 cross-attention 生成；改检索数、扰动 caption 或图另做对照。Table 7 是先用 Flickr30k 训练后扩 COCO 检索库，不重训仅指该次扩库，不能说首训和外部事实核验都免费。

### [Boundary Guided v1](https://arxiv.org/html/2302.08357v1#S5)

从代理距离估的混合步接入冻结去噪链，在 h/ε 空间用有限样例的线性边界诊断受测属性。真实图需求逆而自由生成不共享该入口；样例/失真度量没有证明普适语义边界或真实 Markov mixing，仍承担求逆和切入决策成本。

### [LEALLA v1](https://arxiv.org/html/2302.08387v1#S4.T2)

以教师关系约束和投影传给较小 encoder，单测骨干与输出宽度。Table 2 的 LaBSE 471M/768 到 small 69M/128，UN 平均 89.6 到 87.3，BUCC 93.1 到 91.5。容量、语言质量和索引服务端到端性能不是一个指标，受测任务外需另验。

### [ToM 反例 v1](https://arxiv.org/html/2302.08399v1#S2)

变透明观察、传话或被问主体后标签随可知状态重算，不要求对改写都给旧答案。早期 GPT-3.5 个案说明原模板成功不证稳健视角推理，小样本和输出概率均不构成当代泛化或内部因果证据。已有 Ch66 的主体可见、测量条件与实际环境分离。

### [T2I-Adapter v1](https://arxiv.org/html/2302.08453v1#S3.SS3)

在冻结 SD1.4 的多层对齐状态加入条件残差，多个 adapter 可按权组合。训练条件为 4×32GB V100、batch 8、512²、10 epochs；单条件和组合主要是图示，未证明冲突约束普遍有解、物理必然成立或服务开销为零。只读具名 arXiv，未恢复暂停的机构入口。

### [AIMC 硬件感知训练 v1](https://arxiv.org/html/2302.08469v1#S2.SS7)

通过硬件校准模拟层级误差。Fig.7(A) 是单层加重 PCM 噪声的诊断；B/C 按敏感度移除部分层的编程误差、长期导电噪声与漂移，仍保读噪声与转换通路，不是整层回退 FP32。对设备资源分配有启发，未执行任意实卡整网也不能用于 GPU 量化承诺。

### [三层 LLM 审计 v1](https://arxiv.org/html/2302.08500v1#S4)

将供方治理、模型发布检查与使用方功能/影响分开，权限独立性与构造效度是尚未解决的前提。属于架构建议，不是生产审计或法律结论。[SSRN](https://papers.ssrn.com/abstract=4361607) 的 `Posted` 无可核时区，DOI `created` 也不是公开点；此处只认可落窗的 arXiv v1 一家族，不声明严格的跨渠道首发顺序。

### [Text-driven Visual Synthesis v1](https://arxiv.org/html/2302.08510v1#S3.SS2)

用 decoder 多层特征匹配和直接对 latent 样本的 KL 正则，把一般扩散先验施加到图像或渲染中间状态。§4.2 的图像合成消融是六种配置，§4.3 仍有多前脸和过饱和，不保证任意可微 3D 输出几何一致、时间等预算。

### [多智能体视角迁移 v1](https://arxiv.org/html/2302.08084v1#S5.SS3)

共享视角上训练/测试可取高分，换到独立随机视图后下降；预训练保目标关系并改变视图，再换训练后的接收流程。Figure 7/8 给小型 Object Placement 和 Multi-Listener、各五种子；增加下游 listener 再训练，结果只说明这类协议该做跨主体验收，不代表 LLM 团队能迁移到所有现场。

### [Biased Soft Labels v1](https://arxiv.org/html/2302.08155v1#S3.SS2)

扩大 `k` 可降低漏掉真标签但增加歧义；存在函数类、阈值和可实现性条件的分类一致与 ERM 定理。CIFAR-10/100 通过受控构造软标签比较学生，不是（无需真标签就能估计漏真率的）筛选器，也不保证分布迁移。教师构造、校准标签与目标任务评价须各付成本。

### [Shapley 可解释性反例 v1](https://arxiv.org/html/2302.08160v1#S5.SS4)

§5.4 Fig.1 对小布尔函数检查最小充分特征，存在逻辑无关特征获非零分、相关者反获零。该反例只否定指定归因博弈与局部逻辑相关性的一般等价；比较背景分布、真实因果和广义解释器另需权限与全成本，不升级为 LLM 内部可读性的结论。

### [Task Reward Tuning v1](https://arxiv.org/html/2302.08242v1#S4.T2)

从 MLE 初始策略用可计算的单例代理更新，另验数据集级任务指标。Table 2 的 COCO mAP 分支 39.2→54.3，不是 recall 分支的结果；Fig.5 是另一任务（图像描述），大量 MLE 抽样虽可能有好样本，按模型似然选并不能等同用真实奖励选择。另付 reward 标定、候选采样、训练和独立评价，Ch31 已分开代理和实际任务评价。

### [Gscore v1](https://arxiv.org/html/2302.08287v1#S5.SS2)

先用 150 个历史组合（OOD/Gbench 加 CIFAR-10）和真实 AUROC 等训练线性校准，后用 50 个不同组合比较代理与实测。待预测测试批才无需标签，历史校准仍要；可分性高度重叠或比例失衡会使一些估计分支退化。结论不变成实时正确率、自认证、逐样本检测或无需另验新域。

### [MT Coreference v1](https://arxiv.org/html/2302.08464v1#S3.SS3)

将源语有标注的提及映到译文并估目标中性别一致：不要求参考译文，但依赖源标注、对齐和可判别语种。750 个人工检查样本的平均 >90% 评的是对齐与抽取，非翻译共指正确率；部分 pro-drop 和性别不区分场景也是边界。需要另付人工审校和对应语言切片的成本。

### [Multicalibration v1](https://arxiv.org/html/2302.08507v1#S3)

类别混合可使组内预测按同一输出分箱后不再有相同方差，即使正确预测各细条件方差。理论连接可 elicitation 的连续标量与多校准，另在首坐标的水平集上允许条件性质联立校准；分布类、正则、组和量的定义仍是前提。不是标签免费或通用阈值，实际人口和估计成本另验。

### [pix2pix3D v1](https://arxiv.org/html/2302.08509v1#S3.T2)

条件标签图驱动同一 3D 表示预测颜色、密度与语义；Edge2Car Table 2 的直接生成边图 AP 在移除跨视约束与完整设置为 0.61/0.63，RGB 另行提边则都为 0.59，不是所有指标一起改善。训练消费的是估计的关联相机位姿，模型局限单对象类；新视角编辑不保证复杂空间真值或可行动动力学，需另付条件编码、渲染与几何核验。

### [Norm-only 表达力 v1](https://arxiv.org/html/2302.07937v1#S3)

若每层主权重完全冻结，可训练的归一化仿射项仍能组合已经存在的随机特征。§3 定理 1 要求固定统计、随机全连接 ReLU、足够宽度及深度与有界输入域；定理 2 的已加深分支另有跳连条件。§5 只是讨论和未来研究，不是训练对照。额外宽度与保留骨干有代价，不能由存在性推出 SGD 会找到该构造或 Transformer 的归一化可作无损替代。仅报告。

### [Kohonen VQ v1](https://arxiv.org/html/2302.07950v1#S3.SS2)

单赢家的 EMA 容易只反复更新少数码；§3.2 的网格邻域权重扩展到附近码，并各自维护加权特征和计数，零邻域退回普通 EMA。§4.2 表2 中最终重构接近，较晚阈值相对调校过的 EMA 所需步数减少不到 5%，不等端到端加速。新增格、邻域宽度和训练状态也需选择，词表编号未因此取得自然语义。仅报告。

### [APT v1](https://arxiv.org/html/2302.07994v1#S4)

各数据源分别训练 prompt，冻结预训练视觉骨干。图4的固定结构是普通图像 token 不读源 prompt，各源 prompt 不跨源互读，源分支可读共享图像状态、自身提示与本源 memory；部署选择允许的源分支后才组合或平均预测。表2 的 ViT-B/16 分类比较不是所有类别都同向，提示长度、训练和组合评估计费。撤出一个源只移除对应提示及读取线路，不抹掉共享预训练的知识，更不是隐私或删除证明。仅报告。

### [Shared Microexponents v1](https://arxiv.org/html/2302.08007v1#S3)

先用较粗组共享主 scale，再让较小组以少量移位细调范围，和累加、面积、可用精度一起比较。§§III–VI 估算电路成本并测不同模型配置：直接使用更紧格式有反退，也有表5 的 BERT MX6 直接转换变化小、不用 QAT 的配置；不能把某一路的额外训练归给全部路径。模拟面积及任务分数不授实芯吞吐。命名不等后来的 OCP MX 规格。Ch49 已保留组尺度、阶段、累加和 kernel 联合验收，不新增格式说明。

### [DocFlat v1](https://arxiv.org/html/2302.08079v1#S3.SS3)

§3 允许在批内跨短分段做注意力，连续 gate 或阈值二值 gate 逐元素混合句内和跨句状态。与简单扩大独立 batch 不同，它改变 token 的可见关系；按 §3.4 来自同一原文的伪文档通常相邻，但也偶尔跨原文，不能称已严格隔离。表2的 UPS 是训练更新速率，表3–4 的翻译结果依赖数据和排批；推理历史、显式边界 mask 和额外注意力成本需单独验证。仅报告。

### [Latent-variable Distillation v1](https://arxiv.org/html/2302.08086v1#S6.SS1)

先让教师诱导潜码划分，再让能够精确边缘化的学生拟合相应联合结构。§6 的图像密度对照须分别看教师的 ELBO 与学生真正的对数似然；超过下界不等胜过教师的未知真实似然。选择划分、结构约束、扩增与学生推理仍计费。仅报告。

### [RepAdapter v1](https://arxiv.org/html/2302.08106v1#S3.SS2.SSS2)

把低维线性投影、受限连接和偏置留在训练期；只对消费者相邻且顺序相容的固定仿射分支做折叠。§4.3 的参数和组数扫点并非单调，亦不实测动态热切换或任意 kernel。中间激活、样本条件或动态路由不同就不能直接静态合并。Ch30 的线性更新与部署合并边界已覆盖。

### [符号推理策略 v1](https://arxiv.org/html/2302.08148v1#S3.SS2)

在推理深度 1–5 训练并到 6–12 测试，固定同一最短链比较整段、逐 token、逐逻辑步，再固定逐步方式比较最短、穷举与回溯构造。§3 分开答对与中间链数学一致性；更长监督和推理有额外计算，合成任务上的外推不是普适正确性或模型内部忠实性的证明。仅报告。

### [LEVER v1](https://arxiv.org/html/2302.08468v1#S2.SS2)

从同一代码模型采若干普通候选，排序器读问题、程序和执行结果，再聚合同结果的候选分数。获得执行信息与聚合不是同一收益：表6 中取消聚合让两个 Spider 配置略升，GSM8K 则下降。无法补出候选未生成的解，多个错误程序也可碰巧给同值。样本数、隔离运行、计算上限与独立验真都计费。仅报告。

### [FOSI v1](https://arxiv.org/html/2302.08484v1#S3.SS9)

给少量极端 Hessian 方向做谱估计并改变对应更新，在其正交补保原一阶规则。§4.2 给所列 DNN 配置每隔 800 steps 重估，取十个高曲率方向、零个小方向；用近似公式瞄准的 10% 不是实测开销。表1有到达目标的时长反侧，例如 Adam 的 LR 任务 9→15 秒。Hessian-vector 计算、方向存储和重估预算会抵消收益，条件数和局部对照不授全规模收敛保证。仅报告。

## 5. 缺口与下一步

Slapo 本窗 v1 与此前可见原件的同机制、同实验数据比较已完成，不列候选、不重复评分。只有原结果有具体修正或增加受控证据，才定点重开该事件。

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- 同期 arXiv CS 原公告缺失，Cross/Replace 不可由 DOI 登记推回；另有 Effective Data Augmentation v1 的公布区间跨日。只在取得原榜、原列表邮件或同版带日期的作者原件时[定点重开相应范围](../_sources/daily-20230218/DISCOVERY.md#arxiv-原件补检和日期限制)。
- Anthropic、Google Pubs、DeepMind、FAIR、DeepSeek、MiniMax 缺可读同期题录（或可定日的具名官方原件）；Z.ai GLM-130B、ERNIE 历史接口限额，待可访问的同期日志或具名官方技术原件。没有把旁窗目录、新闻切片或 403 当作无遗漏。[机构记录](../_sources/daily-20230218/DISCOVERY.md#机构来源)
- Hunyuan 按用户要求暂停，仅明确恢复并有同期原件时重开对应来源。

## 6. 复核

复核者：Sartre（非本日报告及 Books 写入作者）。

结论：通过

[日级复核及修后读回](../_sources/daily-20230218/FINAL_INDEPENDENT.md)覆盖来源与停止范围、37 个候选的准入、版本与证据、相关排除和 Books 处置；复用分批已签记录并定向补查，实读 Ch36 Rhino 的书稿及相邻论点。已修正 Norm-only、APT、DocFlat、LEVER、FOSI 的证据边界，关闭已公开同核心及实验数据的 Slapo，未将外部保留项当正面证据。V3 结构与一致性校验另行通过，不替代语义结论。
