# Daily Research — 2023-12-13

**规范：** V3
**窗口：** 2023-12-12 ～ 2023-12-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T03:26:14+08:00

## 1. 结论

本窗独立复核通过，共 43 个材料家族：28 个 arXiv New、14 个重要修订及 1 项 Phi-2 技术披露。四处 Books 写后通过，分别保留 Apparate 的回包与资源释放、Pensieve 的散置历史读取、ReST-EM 的样本生成与训练起点、ESPN 的预取与候选资格。音频两项只记新增对照，LLM360 只留训练失稳证据，不重复制品发布。机构历史原件的缺口见 §5，不据此宣称无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [12:26:30Z Research](https://web.archive.org/web/20231212122630id_/https://openai.com/research/)和[12:30:52Z Blog](https://web.archive.org/web/20231212123052id_/https://openai.com/blog)均实取 200，各见 21 个非 payload 内容/栏目路径，旧材料去重 | 受阻 | 已消除旧 Blog 429；两时点不代全日，待同期完整目录或可定日具名技术原件 |
| SRC-ANTHROPIC | Research/News 四个 exact CDX（含 www 变体）[终验重试](../_sources/daily-20231213/TERMINAL_REVIEW.md#实际来源与外部边界)均 200、无捕获记录 | 受阻 | 缺同期可枚举目录或带正文的具名原件；空结果不等零命中 |
| SRC-GOOGLE-AI | [DeepMind 五个目录标签及早稿](../_sources/daily-20231213/FINAL_SOURCE_BOUNDARIES.md)：四项已有旧核心，Video-first v1 提交在右界后；[Google Research 窗前 Pubs 与真实 JSON](../_sources/daily-20231213/TERMINAL_REVIEW.md#实际来源与外部边界)已复取，546 个 2023 实体无可用日字段 | 受阻 | 待可定日目录或 Video-first 当窗同核心原件；目录标签和窗前样本不代日切 |
| SRC-META-AI | [Research](https://web.archive.org/web/20231212080457id_/https://ai.meta.com/research/)和 [Blog](https://web.archive.org/web/20231212080453id_/https://ai.meta.com/blog/)窗内真实回放；Blog 12 条可见路径 | 受阻 | 单时点载荷只证明当时可见；需同期完整目录或具名原文 |
| SRC-QWEN | [主支日切](../_sources/daily-20231213/ADMISSION_FOLLOWUP.md#同日机构原件)无本窗提交，另[旧 Blog feed](https://qwenlm.github.io/blog/index.xml)覆盖不含 2023 | 受阻 | 只随同期可枚举官博或带公开时钟的具名技术原件重开 |
| SRC-DEEPSEEK | [两个主支日切](../_sources/daily-20231213/ADMISSION_FOLLOWUP.md#同日机构原件)到末页无窗内提交 | 受阻 | 两仓不代替同期机构研究全集；需可枚举目录或具名历史工件 |
| SRC-MOONSHOT | Kimi Blog exact CDX 200 无记录；[当年三个公开仓的默认分支日切](../_sources/daily-20231213/TERMINAL_REVIEW.md#实际来源与外部边界)到末页均无窗内提交 | 受阻 | Git 与 Blog 采样不代全站；缺具名原件或可枚举历史技术目录 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅经用户授权恢复 |
| SRC-ZAI | [两仓日期切](../_sources/daily-20231213/ADMISSION_FOLLOWUP.md#同日机构原件)；TRT-LLM 原文档两提交在窗外，窗内 Git 差分只补汉化 | 受阻 | 缺同期 Research；若找到首文档公开事件时钟再判，Git 时间不代首次可见 |
| SRC-BYTEDANCE-SEED | [2023 US/CN 论文博客 API](../_sources/daily-20231213/DISCOVERY.md#机构日期定点补核)；[Vista-LLaMA 两次公开推送及确版](../_sources/daily-20231213/EVIDENCE_REVIEW_VISTA_LLM360.md)确认本窗为同族重复 | 受阻 | US 只返 11/12，CN 未返实体；只随同期可枚举实体或具名技术原件重开，不作无遗漏 |
| SRC-BAIDU-ERNIE | [千帆日切](../_sources/daily-20231213/DISCOVERY.md#机构日期定点补核)无独立产品行，ERNIE 技术博客 exact CDX 实取空 | 受阻 | 产品日志不替研究档，只随可枚举同期研究档或具名历史原件重开 |
| SRC-XIAOMI-MIMO | [发行人披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首个 MiMo 开源推理模型为 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [末页实查](../_sources/daily-20231213/FINAL_SOURCE_BOUNDARIES.md)，中文末 5 条最早 2024-10-23；旧域 exact CDX 为空或 503 | 受阻 | 只在取得同期可枚举 Research 目录或可定日具名技术原件时恢复 |
| SRC-ARXIV | [原榜初筛](../_sources/daily-20231213/DISCOVERY.md)与[独立终验](../_sources/daily-20231213/TERMINAL_REVIEW.md)：早/右榜 670/68/401 一致，按 12 个 CS 分类的项目主题切片、已触发修订和代表排除复核，纳入 28 New 与 14 Replace | 已检查 | 1,139 是目录人口而非逐篇审阅数；不宣称全分类无遗漏 |
| SRC-OPENREVIEW | [会议具名定点](../_sources/daily-20231213/FINAL_SOURCE_BOUNDARIES.md)核三项旧稿、TDQ 同族补件、OPT 旧对照；另查 [4M](../_sources/daily-20231213/CALIBRATION_LATE_SYSTEM_VISION.md) 和 [R935/R968 精确旧附件线索](../_sources/daily-20231213/REVISION_REVIEW_RELORA_OFFLINE_ALIGNMENT.md) | 受阻 | 已解决的具名重复不计；确切历史附件的先后证据缺口见 §5；会期不代全文时间 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/blog/phi-2-the-surprising-power-of-small-language-models/) | Phi-2 作者原页机器字段为 12-12 06:00:00−08:00（14:00Z）；与 Ignite 早期提及分开 | 已检查 | 不外推 Microsoft 整站或私有训练数据 |
| 表外：[LLM360 / Cerebras](https://www.llm360.ai/news/introducing-llm360-fully-transparent-open-source-llms.html) | [合作方普发](../_sources/daily-20231213/DISCOVERY.md#llm360-正文同一性定点复算)时钟为本窗左界；同核心只收论文新增实验边界 | 已检查 | 无更早同一 Amber 故障观察原件，技术发布不重计 |
| 表外：[ACL Anthology](https://aclanthology.org/2023.findings-emnlp.80/) | 只对 N337 NovaCOMET 确版定点；[正式现存全文与 v1](../_sources/daily-20231213/TERMINAL_REVIEW.md#实际来源与外部边界)已有同核心与相同主对照，不另立正面候选 | 受阻 | 旧会刊全文的精确可见时钟未恢复；不将会期、DOI 创建或全球首发彼此替代 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [StableQ v1](https://arxiv.org/html/2312.05272v1) | 2023-12-12 | 原数据不可用时用图像先验及筛选构造校准数据，少样本分支另有真实数据权限；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ImageNet 校准反侧，不外推 LLM PTQ |
| [Apparate v1](https://arxiv.org/html/2312.05385v1) | 2023-12-12 | 早交部分用户响应而继续全模型执行，换取在线校准所需末端对照；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#tp-degreepd-split-与-deadline-risk-是联合控制面) 用户回包与工作量分账，独立写后通过 |
| [Pensieve v1](https://arxiv.org/html/2312.05516v1) | 2023-12-12 | 分层保留跨轮 KV，增量 prefill 可直接读非连续历史块；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) 跨轮回迁后的散置 KV 读路径，独立写后通过 |
| [Batched Low-Rank Adaptation v1](https://arxiv.org/html/2312.05677v1) | 2023-12-12 | 逐样本乘性适配与同底座执行组织成一个 minibatch；2 + 2 + 2 = 6 | 标准完成 | 仅报告：另一种受限参数化，不替代已有加性 LoRA |
| [Agile-Quant v1](https://arxiv.org/pdf/2312.05693v1) | 2023-12-12 | 低位激活、按激活裁 token 与边缘设备 SIMD 执行一起设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 端侧特定设备/内核的工作点，不能独立归因 |
| [ASVD v1](https://arxiv.org/pdf/2312.05821v1) | 2023-12-12 | 用激活加权改变 SVD 截断方向，再按逐层灵敏度分 rank；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 误差坐标与 rank](../../../../books/part-05-inference-system/49-tensorrt-llm.md#低秩预算要同时说明误差坐标和真实执行路径) |
| [Fine-Tuning or Retrieval? v1](https://arxiv.org/pdf/2312.05934v1) | 2023-12-12 | 已见与新事实、带检索与多表述训练分别比较；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch76 的可获取性/采用边界增加历史对照，不批准替代选型 |
| [Vary v1](https://arxiv.org/pdf/2312.06109v1) | 2023-12-12 | 保留原通用视觉分支，同时注入专门的文档视觉表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 受限组合证据，未分离 encoder、数据和 LLM |
| [Functional Gradient Descent in Context v1](https://arxiv.org/pdf/2312.06528v1) | 2023-12-12 | 非线性注意力在指定数据模型下构造函数空间梯度更新，与训练学得的条件证据分开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch5 机制证据的合成工作点，不解释一般模型的全部 ICL |
| [ReST-EM v1](https://arxiv.org/html/2312.06585v1) | 2023-12-12 | 当前模型采样并由二元反馈筛选，以同一 base 重做 SFT，再刷新采样分布；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#demonstration-schedule-也是-objective-的一部分) 采样迭代与固定 SFT 起点分开，独立写后通过 |
| [W.A.L.T. v1](https://arxiv.org/pdf/2312.06662v1) | 2023-12-12 | 因果压缩下图像视频共用 latent，时空读边与数据组合分验；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch24 的窗口、训练步速和质量取舍，不是实时生成或世界转移 |
| [Phi-2 作者技术披露](https://www.microsoft.com/en-us/research/blog/phi-2-the-surprising-power-of-small-language-models/) | 2023-12-12 | 未指令微调的 2.7B base 提供窄任务能力可行性点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未分离初始化及数据作用 |
| [ESPN v1](https://arxiv.org/html/2312.05417v1) | 2023-12-12 | 利用单请求尚未结束的探测提前读取重排向量，完成后按全候选补齐；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 SSD 检索](../../../../books/part-07-agent/76-rag.md#ssd-检索可以先分开图导航与向量读取)的预取时钟，独立实际写后通过 |
| [LDM PTQ v1](https://arxiv.org/html/2312.05431v1) | 2023-12-12 | 全局选敏感块，局部另处理离群与时步校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，位运算和生成质量不是实测延迟 |
| [JitSpMM v1](https://arxiv.org/html/2312.05639v1) | 2023-12-12 | 已知稀疏模式时特化 CPU 内核，按复用摊销编译；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，所测 CPU 和矩阵人口，不外推 GPU |
| [FP8-BERT v1](https://arxiv.org/html/2312.05725v1) | 2023-12-12 | 等标称位宽下改变数值分布，GEMM 与敏感算子采用不同精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 的 PTQ 质量工作点，不证明原生加速 |
| [Spreeze v1](https://arxiv.org/html/2312.06126v1) | 2023-12-12 | 桌面 RL 的经验传输和权重同步分离，吞吐与更新次数可反向；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Ch31 的过程分账，不外推多机 LLM |
| [RWKV v2 的 MathQA 修正](https://arxiv.org/html/2305.13048v2) | 2023-12-12 | 重要修订：改正引用的任务分数与解释；不重复评分 | 深入完成 | 仅报告：同协议未证，不改一般序列建模结论 |
| [TDQ v2 的补充对照](https://arxiv.org/html/2306.02316v2) | 2023-12-12 | 重要修订：补三种子与 U-Net 中层低时变的反侧；不重复评分 | 深入完成 | 仅报告：Ch49，不重收动态量化机制或部署断言 |
| [VerilogEval v2 勘误](https://arxiv.org/html/2309.07544v2) | 2023-12-12 | 重要修订：作者明确更正 GPT-4 的两组评价数值，同表其它行不变；不重复评分 | 深入完成 | 仅报告：Ch66，版本与代际错读修正，不是重新训练或新测试协议 |
| [LLM360 v1 的训练故障记录](https://arxiv.org/html/2312.06550v1) | 2023-12-12 | 公开模型权重不等可恢复训练；补 Amber 训练失稳及回放限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch35 已区分 checkpoint 和完整训练状态，不重收博客先前的制品承诺 |
| [水印检测 v4 的补充证据](https://arxiv.org/html/2307.16230v4) | 2023-12-12 | 重要修订：新增生成端开销和类别分层对照；不重复评分 | 深入完成 | 仅报告：Ch72，检测精度、推理费用与来源证明分开 |
| [毒性检测 v2 的 Jigsaw 对照](https://arxiv.org/html/2312.01648v2) | 2023-12-12 | 重要修订：新增官方 Jigsaw 测试人口和少标签对照；不重复评分 | 深入完成 | 仅报告：Ch72，不据 ROC-AUC 推线上阈值或通域保证 |
| [L2MAC v2 的人写用例对照](https://arxiv.org/html/2310.02003v2#A12) | 2023-12-12 | 重要修订：额外真实用例分母与适配代价；不重复评分 | 深入完成 | 仅报告：Ch81，功能代理不代独立验收 |
| [Geometry of Truth v2 的测量差额](https://arxiv.org/html/2310.06824v2#S5.SS1) | 2023-12-12 | 重要修订：相关性分区及受限读出的敏感性；不重复评分 | 深入完成 | 仅报告：Ch5，内部读出不代开放事实判定 |
| [History Matters / METO v1](https://arxiv.org/html/2312.05497v1) | 2023-12-12 | 分历史与当前事实更新，时间范围另作监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch5，权重编辑不等有版本的事务更新 |
| [Aligner v1](https://arxiv.org/html/2312.05503v1) | 2023-12-12 | 共享可训练 prefix 与分层 gating，不更新底座；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30，形式偏好与推理不同判据，参数数不等并发 |
| [PiLLow v1](https://arxiv.org/html/2312.05621v1) | 2023-12-12 | 生成模型与选择演示的学习器分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79，环境反馈优化选择器不等给 LLM 做 RLHF |
| [METAL v1 的评价协议](https://arxiv.org/html/2312.06056v1) | 2023-12-12 | 旧同族工件已有框架，仅收论文给出的评价分母与代理反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66，不重计工件、不认证开放域鲁棒性 |
| [AntGMM v1](https://arxiv.org/html/2312.05795v1) | 2023-12-12 | 逐阶段重建结构并蒸馏，不能只按最终形状选方案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，私有任务工作点，无等预算因果或线上尾延迟 |
| [FedKSeed v1](https://arxiv.org/html/2312.06353v1) | 2023-12-12 | 固定种子与标量账换掉整权重的周期传输；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36，初始权重、重建和零阶局部计算另入账 |
| [ControlNet-XS v1 的深度控制反侧](https://arxiv.org/html/2312.06573v1) | 2023-12-12 | 窗前技术项目页已披露反馈机制，只收深度/数据对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24，不重复旧架构，不把小参数当低延迟 |
| [QARepVGG v2 的分支消融](https://arxiv.org/html/2212.01593v2) | 2023-12-12 | 重要修订：相同 FP32 质量不能推出量化质量，训练还可中止；不重复评分 | 深入完成 | 仅报告：Ch49，留同配置反侧，不将 CNN 结论迁到所有模型 |
| [Extracting Reward v2 的绝对回报对照](https://arxiv.org/html/2306.01804v2) | 2023-12-12 | 重要修订：相对奖励与真实奖励训练的直接比较；不重复评分 | 深入完成 | 仅报告：Ch31，特定模拟不认证奖励可辨识 |
| [LDMVFI v3 的训练域对照](https://arxiv.org/html/2303.09508v3) | 2023-12-12 | 重要修订：单训练域提供帧插补的质量反侧；不重复评分 | 深入完成 | 仅报告：Ch24，插帧不等物理预测，感知收益不是实时性 |
| [Anticipatory Text Generation v1](https://arxiv.org/html/2312.06149v1#S2) | 2023-12-12 | 给当步 beam 加入未来满足约束的软分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch20，不把软分数当作硬约束或事实证明 |
| [KnowGPT v1](https://arxiv.org/html/2312.06185v1#S4.SS3) | 2023-12-12 | 同一黑盒模型下分验外部图路径选择与提示渲染；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76，窄域知识图和选择代价不能外推通用检索 |
| [MMICT v1](https://arxiv.org/html/2312.06363v1#S3.SS4) | 2023-12-12 | 多模态训练演示可经训练桥接而不成为默认在线证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/29，冻结底座的局部训练对照，不支持任意请求加入演示 |
| [Module Latency Prediction v1](https://arxiv.org/html/2312.06440v1#S3.T5) | 2023-12-12 | 观测共置负载并按算子在回归误差和预测耗时间选型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch56，算子样本指标不代端到端延迟或集群调度 |
| [ReLoRA v4 的规模与重置反例](https://arxiv.org/html/2307.05695v4#S4.T4) | 2023-12-12 | 重要修订：增 1.3B 全秩对照，并观察更频繁的合入不必更好；不重复评分 | 深入完成 | 仅报告：Ch30，给既有参数化增加可行性边界，不把固定 rank 当成结论 |
| [Offline Alignment v2 成本勘误](https://arxiv.org/html/2308.12050v2#S5.T3) | 2023-12-12 | 重要修订：离线样本构造说明与 A100-hours 同时修订；不重复评分 | 深入完成 | 仅报告：Ch31，修订工时口径，不重收已有目标或声称通用提速 |
| [V2A-Mapper v3 的跨骨干对照](https://arxiv.org/html/2308.09300v3#Sx4.T6) | 2023-12-12 | 重要修订：在原视觉骨干之外加入 BLIP 有／无桥接对照；不重复评分 | 深入完成 | 仅报告：Ch24，所测质量不代同步保真和部署成本 |
| [UniAudio v5 的码本时钟对照](https://arxiv.org/html/2310.00704v5#S3.T4) | 2023-12-12 | 重要修订：补同码本数下的不同序列组织及跨数据域反侧；不重复评分 | 深入完成 | 仅报告：Ch24 已区分帧内生成与播放提交，不外推在线首包 |

[首批具体材料及排除理由](../_sources/daily-20231213/DISCOVERY.md)和[终验样本与范围](../_sources/daily-20231213/TERMINAL_REVIEW.md)记录在过程稿；本表为已处理的独立家族，不是整个目录的人口。

## 4. 证据与知识整合

### [StableQ v1](https://arxiv.org/html/2312.05272v1)

[§4](https://arxiv.org/html/2312.05272v1#S4)的零样本路径用类别名和模板；少样本路径利用每类一张真实图反演文本 embedding。生成后还使用能量或 BN 统计等过滤，不能把两种训练信息权限并称无原数据。[§5.2](https://arxiv.org/html/2312.05272v1#S5.SS2)的 W4A4/W2A4 CNN PTQ 用筛后的 1,024 图，ViT PTQ 用 32 图，先生成约双倍再筛；数个 ResNet 与 Genie-D 接近，MobileNet-b/MNasNet 的 W2A4 差异较大。W3A3 ResNet-18 的少样本 QAT 另靠 1k 真实图初始化及 1.2M 合成图，不为零样本 PTQ 背书。A100 一图/秒约为生成阶段，非量化总流程或推理吞吐；不能外推 LLM。

### [Apparate v1](https://arxiv.org/html/2312.05385v1)

[§3](https://arxiv.org/html/2312.05385v1#S3)冻结原模型，过阈值先返回 ramp 输出，但 GPU 对所有样本仍执行后段；CPU 用末端参照更新阈值、维护 ramp 预算。触发看近 16 个样本与原模型的一致性，不是外部真值。减少用户等待不省深层工作量，还增加 ramp、信号读取和调度代价。[§5](https://arxiv.org/html/2312.05385v1#S5)的单 RTX A6000 48GB、主报 Clockwork、构造的情感分类流量中，默认 1% 一致性损失门槛、2% ramp 最坏时延预算，NLP 中位时延减少 10.0–24.2%。不从该分位推出服务总体 p99；原文 CV 分位在总述与分项记法不一致，本稿不采用精确 CV 倍数。GPU 容量本已紧张或目标是省计算时，保留原完整服务，不能按提前回包直接扩容。

### [Pensieve v1](https://arxiv.org/html/2312.05516v1)

[§4](https://arxiv.org/html/2312.05516v1#S4)分层保留同会话 KV，回迁后可直接用非连续历史块执行多个新位置的增量 attention；缺失部分仍重算。这里多 query 指多个新位置，不是共享 K/V heads 的 MQA。[§6 图 8](https://arxiv.org/html/2312.05516v1#S6.SS2)单 A100 PCIe 80GB、固定 40GB KV，随机初始化的 GPT-3 6.7B/13B 配置 FP16、2,048 主要上下文；真实会话形状配合 Poisson 到达和按参考长度强制 decode，对手为作者驱动的 vLLM v0.2.0。ShareGPT 两配置峰值吞吐为 1.51/1.65 倍、LMSYS 为 1.84/1.95 倍，时延指标是按输出长度归一的 P90。低负荷 GPU-only 接近，高负荷会话才有显著层级压力。图 10 的 batch32、8 个新增位置是内核微基准，不代完整请求或质量；要计跨轮间隔、回迁及未命中费用。

### [Batched Low-Rank Adaptation v1](https://arxiv.org/html/2312.05677v1)

[§3](https://arxiv.org/html/2312.05677v1#S3)的 fLoRA 用逐样本低秩因子乘性调制底座权重，低秩时可重排为逐样本缩放输入/输出及共享底座 matmul；更高 rank 还要广播和归约，不与既有加性 LoRA 等价。[§4.1 图 2](https://arxiv.org/html/2312.05677v1#S4.SS1)对 H100 FP16、作者 vLLM v0.1.3、StarCoder 1B/3B/15B 的 BMM LoRA 对照量峰值，最大 batched tokens 8,192；15B 的时延另用 8 req/s 与 2,560 batched tokens，指标为每输出 token 秒数。低 rank 优势不能推广到越过交叉点、现代 adapter kernel 或不同请求分布；语言/代码质量分项也不全同向。

### [ReST-EM v1](https://arxiv.org/html/2312.06585v1)

[§3](https://arxiv.org/html/2312.06585v1#S3)当前 policy 提出多条轨迹，用二元结果过滤；M-step 从同一预训练 base 对正例做条件最大似然。轮间更新的是 proposal，不沿上一轮参数直接做 on-policy 梯度。[§5.1/5.3](https://arxiv.org/html/2312.06585v1#S5.SS3)的 PaLM-2-L / Hendrycks MATH，一轮采三倍候选得 pass@1 40.3%，两/三轮 41.0%/41.9%；候选数量并不配平筛后人口、训练步和总算力。APPS/HumanEval 的主要收益反而在第一轮，后续回退。终值通过不验逐步推理，按受测数据、反馈权限、采样与训练支出限定；不把 pass@k、投票和单样本正确率互换。

### [Phi-2 作者技术披露](https://www.microsoft.com/en-us/research/blog/phi-2-the-surprising-power-of-small-language-models/)

作者训练段与表 1 给 2.7B base、1.4T tokens、96×A100/14 天、合成与网页数据混合，未做指令微调或 RLHF。按该表口径，coding 对表内 Mistral-7B 53.7 对 39.4，language understanding 却为 62.0 对 63.7。和 Phi-1.5 的图没有分别配平数据、规模和训练策略；不把收益拆归扩容或数据质量。公开去污染论据明确指 Phi-1，不能继承至 Phi-2；小参数工作点不证同延迟、所有任务更好或安全性。

### [Agile-Quant v1](https://arxiv.org/pdf/2312.05693v1)

§§3–4/Figs. 4–6 将激活量化、按激活信号裁 token 和用较窄存储配合 byte-oriented SIMD 的矩阵乘分开；低位算术仍付打包、位移、扩展及部分求和费用。§5/Table 4 为 Snapdragon 870 与 Raspberry Pi 4B 的设备实验，报告的是作者路径和模型的时延条件；±token pruning 及 8/4-bit 为分别标注的配置。作者 4-bit 对 8-bit 乘法近 1.75× 是所测内核比较，不等设备全链或 triplet 三项独立贡献。Fig. 8 对短输入及较高 token 稀疏率可退步，不能据低比特保证能力持平。未运行代码与设备；以 Ch49 的格式/硬件条件和原路径回退为界。

### [ASVD v1](https://arxiv.org/pdf/2312.05821v1)

§3 是先用激活统计构造变换，在变换后的权重上截断并把逆变换折回因子，再按小校准集 PPL 逐层选择 rank；既不是只看原始谱，也不是低比特 GEMM。§4/Tables 3–4 同 LLaMA-7B、0.8 参数保留比的 WikiText-2 为 8.89（ASVD）与 10.70（FWSVD+STRS），但原 LLaMA-7B 为 5.68；另一模型 LLaMA-2-7B 在 0.95 比率的 5.64 也略差于 FWSVD+STRS 5.59。保留比非减少后的字节、运行时间或跨任务无损，Table 5 的额外量化另计。Ch49 既有输入相关误差坐标、异构 rank、校准成本和 kernel 必须实测的原则未改变；本次不写。

### [Fine-Tuning or Retrieval? v1](https://arxiv.org/pdf/2312.05934v1)

§§4–6/Tables 1–2 把已有知识的 MMLU 与 2023-08～11 新闻事件分开：事件题从提供给检索的维基材料构造，存在明确的题源关联，不代表未知资料库上的召回、撤回与冲突处理。Table 2 同一 Llama2-7B：base .353、正常微调 .219、多个释义 .392、base+RAG .585、释义微调后+RAG .520；FT+RAG 不是必然叠加。Fig. 4 的复述数量增加也改变训练暴露与 token 预算，不孤立归因“表达多样性”；同样不能排除先验与相邻事实。对 Ch76 只保留有相关证据可取时，参数更新与条件访问的受限取舍；未测试噪声、权限、线上费用与更新时延，不改既有检索判断。

### [Vary v1](https://arxiv.org/pdf/2312.06109v1)

§3 的第二视觉分支把高分辨率文档/图表图像映射到与 CLIP 分支兼容的视觉 token 布局，仍保通用 CLIP，不替换语言 tokenizer；先训小模型的视觉表征，再给 Qwen-7B 的组合消费。§4/Tables 1–3 中 80k/665k SFT 的 DocVQA test ANLS 78.2/78.1，ChartQA 平均 65.3/66.1，两个指标不统一上涨。和其它底座/配方的表征、训练数据以及分辨率未全部配平，不把总体增益归给第二 encoder，更不签通用视觉或延迟。仅记录组合接口及证据边界。

### [Functional Gradient Descent in Context v1](https://arxiv.org/pdf/2312.06528v1)

§3/Propositions 1–2 和 Figs. 1–2：指定 value、query 等参数的注意力前向可实现核回归的函数空间更新；生成核与 attention 非线性相配时才可进入相应 Bayes 比较。构造与训练证据分开：§4/Theorems 1–2 在输入/标签条件下刻画驻点，放开 value 子块可交替转换 covariate 与做函数更新，不能把参数构造等同于所有随机训练都收敛；实验为指定 GP/目标函数及层数、给定 demos 的 loss，并非开放文本模型机制定位。此处只为 Ch5 表达能力、驻点和实际算法三层证据留一对照。

### [W.A.L.T. v1](https://arxiv.org/pdf/2312.06662v1)

§§3–4/Fig. 2 的 causal 3D codec 令单图与视频可同用 latent；空间窗口看单帧，时空窗口对视频建模、对图像可用 identity mask。不是整条视频生成器的流式因果保证。§5/Table 3b 在 UCF-101 消融中 `5×16×16` 的 FVD 55.3、1.75 step/s，full attention 则 59.9、1.20 step/s；更小 `5×4×4` 2.24 step/s 但 FVD 56.9，速度与质量不在同一序。Table 5 的图像/视频联合训练和文本视频级联、帧率是不同条件，不把训练步速替换成在线生成时延，不用视频连贯性认证真实动作转移。Ch24 仅收当时窗口与视频生成取舍的对照。

### [ESPN v1](https://arxiv.org/html/2312.05417v1)

§§4.1–4.4：用于多向量重排的文档向量放 SSD，ANN 倒排索引仍在主存。早期少量 IVF 探测簇只产生预取候选，在继续探测期间可重叠 GDS 读取与部分 MaxSim；以探测结束后的最终候选补足漏取再融合。部分重排会变更评分人口，不是完备重排的等价优化。§5/Table 4 的 MS-MARCO v1 dev（ColBERTer、Xeon W-2255/A5000/PM983 PCIe 3.0）10 GB 进程预算下 mmap/GDS/GDS+10% 预取为 183.2/54.2/46.5 ms，30 GB 下缓存 swap 45.6 ms、GDS+预取 46.6 ms。所测是平均检索链，不是 p99、语言生成或实际生产流量；大批量另有固定带宽估计。漏预取、队列、GPU 消费抢占与 GDS 依赖必须验证，工作集可驻内存时保已验内存路径。[Ch76 窄差额](../_sources/daily-20231213/CALIBRATION_LAYOUT_AND_RETRIEVAL.md)是单请求探测未完成时的预取时钟与最终排名权限分开，已由主对话写入并经[实际独立 POST](../_sources/daily-20231213/BOOKS_POST_ESPN.md)。只复用最终有资格 ID 的早算值是工程验收条件，非原文已证逐查询等价。

### [LDM PTQ v1](https://arxiv.org/html/2312.05431v1)

§§3–4 用相对量化噪声辨识敏感 U-Net 模块，在选定块保高精度；局部离群处理和时步校准另做，混合表并非每步重选位宽。T1 固定作者随机种子、512² 的 LDM 1.5，FP32、W8/A8+FP16、W4/A8+FP16 的 FID 分别为 18.27、16.58、21.76；不能凭一次 FID 认定普遍改善。TBops 是单步按位宽乘 MAC 的估算，校准、精度转换、可用 kernel 与真实端到端时钟另验。Ch49 已分代理敏感性和在线执行，保这组受限实证，不写 Books。

### [JitSpMM v1](https://arxiv.org/html/2312.05639v1)

§IV 根据已经知道的稀疏模式发射汇编，减少间接索引与分支，再组织并行执行；模式变更会影响已编代码可否复用。§V 十次平均，14 个 SuiteSparse 大型方阵与 16/32 列随机 FP32 稠密输入，24 核 Xeon 6126/48 线程；16 列对 MKL 的均值随划分约 1.4–1.5×，所测最高 2.3×，不混 ICC 对照。Table IV 的 JIT 开销只证 16 列 row split，不推任意模式、规模、GPU 或完整在线请求。Ch49 已说明形状/模式复用、编译费与真实执行分账，只报告。

### [FP8-BERT v1](https://arxiv.org/html/2312.05725v1)

方法采用静态 min/max、权重按通道且激活按层，GEMM 测 E4M3，LayerNorm、GELU 和 softmax 保留 BF16。§5 T1 中 BERT-base 的 MNLI-m，FP32 / INT8 PTQ / FP8 PTQ 是 84.58 / 34.39 / 84.63；T2 的 SQuAD v1.1 EM/F1 是 80.8/88.5、0.18/4.42、78.89/86.44。所测 INT8 校准不是所有 INT8 的代表；论文讨论 FP32 模拟和 Photon 原生，但表中没有逐项绑定执行后端，不能据 H100 格式支持写其原生吞吐或无损。[独立确版复核](../_sources/daily-20231213/CALIBRATION_FP8_SPREEZE.md)，不改 Ch49。

### [Spreeze v1](https://arxiv.org/html/2312.06126v1)

§III 中共享内存传递经验，低频 SSD 保存权重是另一条同步路径，仍有锁、样本年龄和 I/O；双卡分 actor/critic 属另一个消融。在单卡 Walker2D 的 §§IV/TII–III，标准设置约 370,000 更新帧/s 而只有 45.2 次更新/s，BS128 约 42,000 更新帧/s、330.3 次更新/s。前者是 batch×更新频率，与唯一新经验或有效更新速度不同。T I 是到任务指定回报的时间，不同框架用不同算法与各自配置，不据此隔离通信框架单因果、保证收敛或外推 LLM rollout。只报告，不改 Ch31。

### [RWKV v2 的 MathQA 修正](https://arxiv.org/html/2305.13048v2)

原榜 R886。[v1 T7](https://arxiv.org/pdf/2305.13048v1)列 80.69，正文另写 48.11；v2 T7/App. L 明确数学任务为 5.43（CoT）、4.13（无 CoT）。引用必须标版本与协议，不把两版差当同权重、同模板、同评测数据下性能退化。RTE 44.2→74.8 在 v1 已有；LRA 也有 [EMNLP 同族原件](https://aclanthology.org/2023.findings-emnlp.936.pdf)，不是本次重复发现。不把改印分数解释成 RWKV 架构已经变更。

### [TDQ v2 的补充对照](https://arxiv.org/html/2306.02316v2)

原榜 R899。与 [v1](https://arxiv.org/pdf/2306.02316v1) 对读，仅保 v2 S-VII 的三种子补表、S-VIII 非每层都有明显时变的反侧和 S-IX 小样本激活。Churches LDM W4A4 三次 FID 为 TDQ 4.92±0.28 与 LSQ 5.30±0.04，均值改善不等所有方差更小；某 U-Net 中层的量化区间接近常数。Stable Diffusion 的激活诊断不是生成质量或真机净费；同一 [NeurIPS 补件](https://papers.nips.cc/paper_files/paper/2023/file/983591c3e9a0dc94a99134b3238bbe52-Supplemental-Conference.pdf) 不另计。不扩写 Ch49。

### [LLM360 v1 的训练故障记录](https://arxiv.org/html/2312.06550v1)

[博客](https://www.llm360.ai/news/introducing-llm360-fully-transparent-open-source-llms.html)已描述 Amber 权重和数据序列。只采 [v1 §4.1.5/§5](https://arxiv.org/html/2312.06550v1) 的不同证据：360 个训练数据块中四块出现 NaN，移至更晚仍出现；同时未保存 optimizer states、恢复时 AdamW 重新初始化，早期 FP32 权重也曾以 BF16 保存。由此只能削弱“仅发生于原训练阶段”的解释，不能给数据、随机性、精度或优化器缺失单独定因，也不能把项目透明承诺等同本次可逐步恢复。未找到更早具名公开原件包含这项故障对照；以本窗 v1 的可证差额记录，只随具名确时原件定点重开，不改日期或 Books。

### [VerilogEval v2 勘误](https://arxiv.org/html/2309.07544v2)

原榜 R986 的作者说明明确说 v1 Table II 的 GPT-4 数值有误。[v1 Table II](https://arxiv.org/pdf/2309.07544v1#page=6)→[v2 Table II](https://arxiv.org/html/2309.07544v2) 的 VerilogEval-machine pass@1/5/10 从 47.9/67.8/72.9 更正为 60.0/70.6/73.5，human 从 27.0/45.8/52.0 更正为 43.5/55.8/58.9。GPT-3.5、codegen-16B-verilog-sft 的同表数值没变；不能继续把 v1 结论误读成 GPT-4 持平。两版均标 0613、默认 4K 的受测 API；电路仿真 testbench、两套问题叙述以及 pass@k 口径不能换成开放代码质量、一次运行成功率或模型升级的因果证据。只更正本窗受影响引用；既有 Ch66 测试和分母原则未变，不写书。

### [水印检测 v4 的补充证据](https://arxiv.org/html/2307.16230v4)

原榜 R951。[v3](https://arxiv.org/html/2307.16230v3)已比较共享 embedding、检测效果和文本困惑度，v4 的 T2 并未改变表列结果；Fig.3 改了模型底座。新增 App. H/T7 给单 V100 32GB 上 200 个生成 token 的水印网络费用：在固定其余配置的一组对照里，top-k 20→20,000 时，耗时 0.62→1.20 秒，内存 23→228 MB；不是完整在线推理。App. I/T8 增加三个 DBPedia 类别切面，所报 F1 在三个切面均低于同表 key-based 对照；这些范围不能给未知分布、身份认证或生产误报背书。不用改标题证明形式性质，Ch72 保留现有水印与来源证据分责。

### [毒性检测 v2 的 Jigsaw 对照](https://arxiv.org/html/2312.01648v2)

原榜 R1096。[v1 Fig.1](https://arxiv.org/html/2312.01648v1)已有少层与全层的毒性探针对照；v2 §3.2 另把冻结模型的几何特征交给梯度提升树，在 Jigsaw 官方 Wikipedia 测试集报告列均 ROC-AUC 99.88%（Llama2-7B），对照榜单 98.85%，不配平模型与训练特征。70B 数值在 Fig.1 与附录 T4 不一致，不采用；T2 的少标签另从官方训练集拆分，不与官方测试混用；早期三层探针的图文冲突也保留。受测检测分数不保证跨域、实际阈值的误报率或端到端时延；仅报告本窗新增评估，不改 Ch72。[两项独立复核](../_sources/daily-20231213/EVIDENCE_REVIEW_DEFENSIVE_REPLACE.md)。

### [L2MAC v2 的人写用例对照](https://arxiv.org/html/2310.02003v2#A12)

原榜 R1010。[v1](https://arxiv.org/html/2310.02003v1)已有持久文件与长任务；v2 新增 URL shortener 的作者人写用例。生成时不提供用例，但评估时用 GPT-4 将它们适配到各生成代码库。T7 同行五个 seed、95% CI：Features 89.4±12、适配人写测试 71.1±50.3、系统生成测试的行覆盖 77.2±53.7。三个分母不互换；人写起点不等未经改写的独立执行 oracle，宽区间不支持通用差值或新的验收保证。仅报告此反侧，Ch81 现有测试分责不改。

### [Geometry of Truth v2 的测量差额](https://arxiv.org/html/2310.06824v2#S5.SS1)

原榜 R1022。[v1 附录 D](https://arxiv.org/html/2310.06824v1#A4)已指出公司事实聚类与三个模板有关，不重计。v2 §5.1/Fig.6 补隐藏状态相关性分区，附录 J 补敏感性与归一化；主 LLaMA-13B 图从第 12 层换到第 13 层。给定任务中的 TRUE/FALSE 输出概率差，不等模型完成事实核验或解释了所有层的因果。保有限模型、标签、模板与需访问内部状态的成本，不重述诱导步骤。Ch5 已区分可读性和行为因果，仅报告新增证据。[四项确版独立回执](../_sources/daily-20231213/EVIDENCE_REVIEW_REPLACE_FOUR.md)。

### [History Matters / METO v1](https://arxiv.org/html/2312.05497v1)

原榜 N111。§3 从带有效区间的 YAGO 链先挑底座已答出的事实，再区分单次、连续及延长有效期；§5 联合监督最近已知历史、待更新事实和时间，增加目标及编辑开销，不把旧值直接覆盖成新值。T3 的 GPT-J / AToKe 单次编辑，MEMIT 加时间目标的历史 recall 为 24.32%（+23.11 个百分点），当前 recall 74.07%（-1.24 个百分点）。排除了底座未正确掌握的初始条件，既非任意事实链，也不能保证历史问法、持续更新或副作用。Ch5 已把局部可编辑性和可核验知识存储区分，留作历史反侧。

### [Aligner v1](https://arxiv.org/html/2312.05503v1)

原榜 N114。§3 的共享软 prefix 经各层独立 gating 增加 attention 分支，仍分别花层内计算，参数共享不等在线无附加状态。§4/T2 在 Llama2-7B、Alpaca SFT 八个 epoch 的所选 checkpoint 上，用 GPT-4 评 Vicuna 的 1-token Aligner 对 LoRA 调整胜率 0.463（平手为 0.5）；T3 的 13B 单答案 LoRA 6.1625、高于 1-token 的 5.625。Fig.5 分开 Alpaca 后的 MMLU 与 MetaMath 后的数学，不证明格式、事实与推理在表示上正交。T1 的十 token 参数数与正文同版不一致，不采容量倍数；没有多 adapter 并发、显存隔离或真实吞吐对照。只报受限参数化的选择，不改 Ch30。

### [PiLLow v1](https://arxiv.org/html/2312.05621v1)

原榜 N166。§2–3 先 LoRA 再固定生成模型，优化的 policy 是从人工示例池选索引，小模型需生成供相似度代理打分的答案；推理仍加示例并支付上下文。作者的 100/900/200 是选择器提示池、训练和测试的划分，和论文描述的 LoRA/SFT 全集训练不是同一层的数据独立性。App. B/T2 同 Bloomz-1b1 Alpaca 的模型评分 SimMatch 3.12、PiLLow 3.21，而 T1 Alpaca 560M 的 reward 由 LoRA 4.89 到 PiLLow 4.68，非全面上涨。训练用 V100/A100 的比较不配平硬件，RTX 3090 评估不推出生产的成本或迁移；不把选择器效果记给基座权重。只报 Ch79 的选择证据。

### [METAL v1 的评价协议](https://arxiv.org/html/2312.06056v1)

原榜 N368。[Zenodo v2 的实取同族制品](../_sources/daily-20231213/CALIBRATION_LATE_EVALUATION.md)在 10 月已有模块、例照及样本，因此不重收工具首发；只报 §§III–IV 的定量评价协议。TIII 900 原输入、按任务选择关系，估算每个模型 42,000 请求及 19.15M tokens，比较的含在线 API 与本地 Q4，不是同预算模型单因果。Fig.3(c) 对每个原输入用 5×4 次执行看同输入的输出差异，输出相似不等任务正确；§IV-B 将变化关系未满足和输入变化质量结合排序，也依赖自动相似代理、任务模板及阈值。只在授权防御评价中用作回归线索，不复述攻击或规避做法，不把这批工作量推广至生产。Ch66 已区分代理与外部真值，不写。

### [AntGMM v1](https://arxiv.org/html/2312.05795v1)

原榜 N256。§3 先剪尾层，再改 FFN/attention 内宽，最后同步改共享残差宽度，每轮重新蒸馏；只看同一最终形状找不到失败路径。§4/T2–3 的私有 12k/3k 任务及 A10 表中，原版 5.4B/1.38 samples/s/.928，逐步达 0.3B/7.62/.923。同为最后吞吐和参数的 one-shot 准确率 .021，但两路线未证完全等训练预算；仅裁块的 .903 质量对 7.93 samples/s 又是不同点。Eq.5 的两概率项同印，不能替作者重构损失；正文倍率未与表一致，不采用。§5 线上时间另有请求/精度/并发缺口。已有 Ch49 形状、训练和运行费用分责，只报告。

### [FedKSeed v1](https://arxiv.org/html/2312.06353v1)

原榜 N521。§§3–4 的客户端以同基础权重和可复现扰动，按种子累计标量重建；每步的有限差分需两次前向，全坐标可变但方向受有限种子张成空间约束。§5/T3 在 16-bit LLaMA-3B、A100、每轮抽 5%、NI 任务的作者口径里，FedKSeed 对 FedIT 17,988 B 对 20.31 MB，单步 .3451 对 .0848 s；本地步数/epoch 也不同，不可转总墙钟和生产带宽。T2 的 DataJuicer/Dolly α=5，Pro 33.00 略低于普通 33.12 ROUGE-L。回放、初次分发、网络封装和隐私仍另验，不将相关工作点扩成任意规模的结论。

### [ControlNet-XS v1 的深度控制反侧](https://arxiv.org/html/2312.06573v1)

原榜 N623。[9 月作者页同核心](https://web.archive.org/web/20230919164535id_/https://vislearn.github.io/ControlNet-XS/)已有双向分支和 FID；本窗 §4.1/T2 的 SD1.5 在 COCO val 5,000 用 MiDaS 深度代理测得，55M 控制支对 361M 的 MSE（×10³）为 19.6 对 29.1，1.7M 反为 29.9；低质数据对照的 FID 又劣于无控制基座。T3 的 50 步 DDIM、batch 10 七次平均只是一组局部计时，未给推理硬件/精度，不采用单图加速或 SLA 断言。保参数量、边界保真及数据成本的反侧，不重计旧机制，不改 Ch24。[四项确版独立证据](../_sources/daily-20231213/CALIBRATION_LATE_SYSTEM_VISION.md)。

### [QARepVGG v2 的分支消融](https://arxiv.org/html/2212.01593v2)

原榜 R799。[v1 T5](https://arxiv.org/html/2212.01593v1)已有 S3/S4 和折叠结构；v2 T4 在 A0 无 identity BN 的条件下，1×1 分支无 BN 与无仿射 BN 两组的 ImageNet FP32 top-1 都为 70.1%，INT8 为 69.5% 对 65.5%；另两组去 3×3 BN 的训练因 NaN 中止。固定导出算子结构不使训练与量化数值等价。在一个 CNN 配方上的反侧不是层融合的一般损失、在线收益或 LLM 校准建议，Ch49 仅报告。

### [Extracting Reward v2 的绝对回报对照](https://arxiv.org/html/2306.01804v2)

原榜 R898。[v1](https://arxiv.org/html/2306.01804v1)已用预训练扩散模型提取相对奖励并做引导；v2 App. E/T2 才单列用真奖励同用相对奖励分别训练的对照，MediumMaze 实报 423.21±51.30 对 276.10±65.21，代理仍有明显差距。T3 的上下值是时步截止及 guidance scale 的调参范围，不是可靠性置信界；换种子迁移的 T8 在旧 T6 已有。任务监督与计算量是所测模拟条件，不把相对目标当普适真奖励或部署验收，Ch31 不改。

### [LDMVFI v3 的训练域对照](https://arxiv.org/html/2303.09508v3)

原榜 R836。[父版](https://arxiv.org/html/2303.09508v2)已有条件 latent 插帧与标准评价；v3 App. F 新比较只用 Vimeo90k-triplet 的训练人口，SNU-FILM Hard/Extreme 的 FID 为 28.726/51.022，相对 CDFI 20.829/43.418 反退；另用 Vimeo90k-septuplet 与 BVI-DVC 的 v3 分别 26.520/47.042。数据制作、难例分布和光流感知代理同时变化，不横推视觉真实或导航。当时 3090 生成一帧 480p 约 8.48 s、扩散测试设 200 步，感知指标不证在线实时。只报历史代价，不改 Ch24。

### [Anticipatory Text Generation v1](https://arxiv.org/html/2312.06149v1#S2)

§2 Eq.3 将局部 beam 的累计 log probability 与模型给出的未来约束满足分相加；还可把关键词 token 放进候选池。§3.1 Table 1 的 CommonGen 测试集中 Llama2-13B-Chat greedy／beam／本文方式覆盖率 93.6／93.8／95.2，BLEU-4 14.8／16.2／17.8。覆盖度不是句句满足；Fig.2 的前缀排序低于完整句，Fig.3 过大权重也会伤质量。每步额外评分增加开销，未以此表估 Serving SLO。Ch20 的采样与合法性区分无需改写。

### [KnowGPT v1](https://arxiv.org/html/2312.06185v1#S4.SS3)

§3 将图路径选择和文本表达选择置于黑盒 ChatGPT 之外，不是修改其权重。§4.3 Tables 3–4 的 CommonsenseQA IHtest，同为 ChatGPT 时无图、直接路径和训练路径的准确率为 0.710、0.739、0.800；全套 0.818 同时变了格式策略，不能把差额全归路径。固定训练路径而改格式时，三种格式得到 0.769、0.800、0.793，说明有了图边不等于模型采用；还需图覆盖、额外选择和调用预算。Ch76 已区分证据选择、渲染和采用，留测试点，不改泛化判断。

### [MMICT v1](https://arxiv.org/html/2312.06363v1#S3.SS4)

§3.4 Eq.6 的默认推理只给当前视觉表征和指令；训练演示由 Q-Former 起步的 M-Hub 融合，冻结 EVA 与 FlanT5-XL/OPT-2.7B。§4.5 Table 3 的数据缩减实验中，MMICT 相对文本编码演示基线：MSVD VideoQA 64.3 对 63.5、VQAv2 69.9 对 68.8。§4.8 Table 6 中 FlanT5 方案再加随机在线演示时 MSVD 66.7 降为 56.7，不能把训练收益变成在线检索默认。训练还读视觉演示，默认执行请求不需要这些示范，不以此表推出吞吐提升。

### [Module Latency Prediction v1](https://arxiv.org/html/2312.06440v1#S3.T5)

§2 采可用显存和利用率，允许按算子分别配置回归模型；§3.1–3.3 是 Tesla P100 PCIe 上九种算子/组合、随机共置任务和 7:1:2 切分。Table 5 的 avgpool，RF 的 P20 命中 0.7625 高于 MEDN 0.6700，但每条预测为 83.4442 对 0.4148 ms；linear 的 MEDN 命中 0.9600、R² 仅 0.0328。P20 是相对误差 20% 内占比，不是尾延迟；预测正确与预测开销要分别量，不能据此设 GPU 放置策略。

### [ReLoRA v4 的规模与重置反例](https://arxiv.org/html/2307.05695v4#S4.T4)

[独立的父子版对照](../_sources/daily-20231213/REVISION_REVIEW_RELORA_OFFLINE_ALIGNMENT.md#r935-relora-v3v4规模与失败模式实质追加仅报告)：v3 已有 warm start、周期合入和状态重置。v4 Tables 4–5 新有 C4 1.3B 的 30K 步、23.1B token 对照，表内全秩／LoRA + Warm Start／ReLoRA 的 PPL 为 16.83／18.23／17.27；正文另写 17.24，不混用。高频 Online 在两种规模的定点对照落后常规 ReLoRA。§4.1 的 8×A100 墙钟含 warm start（86 对 93.5 h），部分收益来自能放更大的 microbatch；Table 7 是吞吐对照，不用其比例或摘要倍率覆盖其他规模与策略。

### [Offline Alignment v2 成本勘误](https://arxiv.org/html/2308.12050v2#S5.T3)

[独立的父子版对照](../_sources/daily-20231213/REVISION_REVIEW_RELORA_OFFLINE_ALIGNMENT.md#r968-offline-alignment-v1v2数据协议与工时纠正仅报告)：旧的条件生成机制和 Table 2 模型评分基本不变。v2 Tables 2–3 与 §§4.5–4.6 把离线构造改述为从 SFT/RM 数据均匀采约 100k 再打分，不再列 v1 的 33.3k SFT 生成份额；CA 从 90 更正为 65 A100-hours，PPO 仍 730。v2 表注仍计离线预处理，人工对照人口也由 100 改述为 160，但不能据此认定实际重跑。只保 8B、bf16、多节点 NeMo 与作者 PPO profiling（无异步生成）的配置差额，不称工程框架通用加速。

### [V2A-Mapper v3 的跨骨干对照](https://arxiv.org/html/2308.09300v3#Sx4.T6)

[父子确版独立回执](../_sources/daily-20231213/EVIDENCE_REVIEW_AUDIO_REPLACE.md)。v2 已有视觉到音频表示的扩散映射；v3 Table 6 才在 CLIP 之外加 BLIP，VGGSound 无→有 mapper 的 FD 为 BLIP 53.621→24.788、CLIP 72.527→24.168。BLIP 原始分较低，不说明桥接后继续领先；表不支持同步保真、所有视觉骨干或线上时延。各版旧表的个别值变动，不混为相同基线。Ch24 不重收映射机制。

### [UniAudio v5 的码本时钟对照](https://arxiv.org/html/2310.00704v5#S3.T4)

[父子确版独立回执](../_sources/daily-20231213/EVIDENCE_REVIEW_AUDIO_REPLACE.md)。v4 的 LibriTTS 三码本展平／多尺度前置比较已存在；v5 §3.4.2 Tables 4–5 新有 parallel、delay、MCD 与 Million Song 对照。作者非官方对照实现用 20 秒音频、近似参数量、100 次平均；delay 13.65 GB、0.59 s/iter 比多尺度更省，但 MOS 3.48 低于 3.77，Million Song 的 FAD 和 KL 亦不都同向。算的是训练每步，不是播放首包或实时期限，Ch24 只留受限历史反侧。

## 5. 缺口与下一步

下列为**本窗终态保留项**，不用于正面证据、Books、无遗漏断言或性能/安全保证。到达原件时只按各项条件定点重开；当前主题、已具名修订、候选证据和 Books 无普通待办。

- **机构档案**：[§2 的实际定点清单](../_sources/daily-20231213/TERMINAL_REVIEW.md#实际来源与外部边界)。OpenAI/Meta 的真实回放只覆盖该时点；Anthropic、Google Research、Qwen、DeepSeek、Moonshot、Z.ai、ERNIE 与 MiniMax 的档案受各自行所列捕获、分支、目录或日字段限制。只在找到含真实技术条目的当期可枚举目录，或经日期与版本绑定的具名公开正文/发布工件时重开对应入口。DeepMind Video-first 只接受本窗同核心正文或可审计的公开记录，不接受晚于右界的 arXiv 提交或裸目录日期。Seed 只随缺失的实体/带可核日期的具名原件重开；混元仅经用户授权恢复。
- **同族与版本**：4M、N337 NovaCOMET 不重计同核心；缺固定早期 PDF/会刊时钟，只随能界定旧版正文或定位本窗不同实验的原件重开。R935/R968 的 OpenReview 早工件、TDQ 的同族会议补件仅在出现带公开时钟的精确附件时重判对应新增边界；不变更已由两榜确认的 arXiv 事件。LLM360 只随包含同一 Amber 故障对照的更早具名全文重开，不重复博客主命题。Vista-LLaMA 的[本窗及早期公共推送](../_sources/daily-20231213/EVIDENCE_REVIEW_VISTA_LLM360.md)已确版去重，后日 arXiv 的新评价不回填。
- **R1125 [Moirai v2 撤回](../_sources/daily-20231213/REVISION_REVIEW_MOIRAI.md)**：v2 无正文，不评分、不采用。窗外 v3 的 138 个源文件与 v1 同字节，不能证明实验已修；不影响 Ch49 已采用的无倍率融合机制。仅凭作者勘误、真实实验制品或独立复算定点重开旧性能数字，不联动改其他日期。

## 6. 复核

复核者：Popper（非本日报作者）

结论：通过

[独立终验回执](../_sources/daily-20231213/TERMINAL_REVIEW.md)记录两个真榜、来源查询与停止位置、四篇晚到确版、全部批次落稿以及按来源/主题/理由抽核的 9 个普通排除项。已具名纠错、撤回、防御及设计反侧逐项核处置；不把非主题宽池或其余普通排除当作实证审阅。补查发现 R965/R1007 的真实新增对照，已由作者补入，只收版本差额，不重复评分。

§3 与 §4 的 43 个唯一材料家族逐链接一一对应（28 New、14 Replace、1 项厂商技术披露）。复读 [三处 Books POST](../_sources/daily-20231213/BOOKS_POST.md)和 [ESPN POST](../_sources/daily-20231213/BOOKS_POST_ESPN.md)，四处实际段与邻接均通过；未修改共享书稿。§5 为外部隔离，不等覆盖缺口已恢复。V3 单日报严格校验、目标 Markdown 本地链接和空白检查通过。
