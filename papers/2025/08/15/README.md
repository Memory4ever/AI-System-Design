# Daily Research — 2025-08-15

**规范：** V3
**窗口：** 2025-08-14 ～ 2025-08-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:55:15+08:00

## 1. 结论

已恢复本日官方 CS 总榜：441 New、49 Cross、333 Replacement，823 个唯一 ID；只是原始公告数。实际保留 23 项：20 个 arXiv 事件（14 个 New、3 个 Cross、3 个不重复评分的重要修订），3 个机构事件。17 项标准完成、6 项深入完成；Books 为 3 整合、6 已有覆盖、14 仅报告。三项 Books 的[实际 POST](../_sources/daily-20250815/INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)已通过；三条 Cross、Block v2 归因修订及整日来源均经非作者复核；外部保留不进入采用。

M3-Agent 确在本日 arXiv New #314；Seed 的 08-13 条目未能证明当时可读同核心正文。保留 08-14 Daily 的前窗隔离，本窗只记公告，不移动、不列候选。D2F #40 技术门通过，但有 08-08 推理代码先发证据，未能确定论文的独立首次披露，亦不列候选。VeOmni 与 ERNIE 不重收原家族。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | ChatGPT 08-13/15 更新相邻，API changelog 精确日期点查；实取 08-15 12:37 BJT Research 精选首页，Index 定位 08-18。 | 受阻 | 首页是窗后精选，不能替本日 Research 正文目录或具名原件。 |
| SRC-ANTHROPIC | Research/Newsroom 当前页与具名 08-05、08-15 公告日期；归档定位 08-15 03:11 BJT。 | 受阻 | 定位在窗外，未恢复可读当日 Research 历史流。 |
| SRC-GOOGLE-AI | Research 八月 Blog 至 08-12/14/20；CTCL 同核心旧文；Gemma 270M 的官方公告与作者制品元数据。 | 受阻 | 已查上述具名事件；缺目标日 Google Publications 与 DeepMind 新闻精确切片。 |
| SRC-META-AI | 已实取本窗 Research 项目首页（08-14 03:36 BJT），另核 DINOv3 与同家族 WRI 应用。 | 受阻 | 首页为旧项目选录，不代 FAIR 当日论文目录；不据仓创建日期断权重开放。 |
| SRC-QWEN | 官方 08-13 10:14:36Z Blog 回放；Qwen-Image 08-04／Image-Edit 08-19；Model Studio 国际段 08-14 现有型号托管。 | 已检查 | 国际托管日期与中国版及模型首发分开；不扫普通仓库改动。 |
| SRC-DEEPSEEK | 官方 API 日志 05-28、08-21 夹点。 | 已检查 | 仅 API 切片，无本日列项不等论文/代码零发布。 |
| SRC-MOONSHOT | 平台 Blog 08-01／08-22 相邻；官方回顾性变更记录 08-01／09-05 夹住目标日；Kimi-K2 官方仓默认支窗内提交查询返回空。 | 受阻 | 已核产品及具名仓范围；不代历史研究、发布制品或其他仓，首页归档定位在窗外。 |
| SRC-TENCENT-HUNYUAN | 按用户要求全渠道停查，无请求。 | 受阻 | 无覆盖、无替代入口。 |
| SRC-ZAI | 官方 Research 超时，第 2 页无可读结果，上新说明未给 2025 当日切片。 | 受阻 | 缺可定日研究流或具名制品，不能报零。 |
| SRC-BYTEDANCE-SEED | 官方英文论文和 Blog 各 18 条；论文 09-01/08-13，Blog 08-21/14/01；实读 M3 条目与 VeOmni，恢复 VeOmni 08-05 公开仓。 | 已检查 | 仅两个子流；M3 首公开缺同期可读同核心原件，另作受阻项；VeOmni 08-14 Blog 不作为首次仓库公开。 |
| SRC-BAIDU-ERNIE | 官方 Research 可见 19 条，本窗 FastDeploy 2.0；旧技术报告同核心定点。 | 受阻 | 公告内容已证；精确 release 429 后停止，当前包索引不能替代 2.0.0 历史制品。 |
| SRC-XIAOMI-MIMO | 官方首页与 8 条无日期的论文文件索引。 | 受阻 | 尚无可定日的窗内发布或官方代码切片。 |
| SRC-MINIMAX | 中英文 Research、Agent 技术页，News 导航归档定位 07-23。 | 受阻 | 当前选录与窗外定位不代本日历史技术列表。 |
| SRC-ARXIV | [官方归档 `20250814115517`](https://web.archive.org/web/20250814115517id_/https://arxiv.org/list/cs/new)，441/49/333；Cross 独立标题/类别浏览后定点核六项，Replacement 注释复点命中 11 条。 | 已检查 | 入报 14 个 New、3 个 Cross、3 个重要修订；普通排除样本为六个 New、三个 Cross，不是 823 项逐条审阅，见[题目与抽样范围](../_sources/daily-20250815/SOURCES.md#独立日级交接范围)。 |
| 表外：[PMLR ICML 2025](https://proceedings.mlr.press/v267/tan25g.html) | Google CTCL 官博触发同核心前证比对，见 ICML 正文和早期 arXiv。 | 已检查 | 只核 CTCL 控制机制与对照是否旧稿已有；不是新会议发布批或 ICML 全集覆盖。 |
| 补检：[Hugging Face](https://huggingface.co/) | DED 固定旧模型卡、DINOv3 模型仓生命周期、Gemma 270M 卡及配置。 | 受阻 | DED 两份固定卡实读，DINOv3 元数据只证仓库且不申请访问；Gemma 固定配置 401 停，不确证权重驻留。 |
| 补检：[GitHub](https://github.com/) | Kimi-K2 默认支点查，VeOmni 旧仓快照并比对 [PyPI 历史上传](https://pypi.org/pypi/veomni/json)；D2F 与 FastDeploy 触发精确制品/日期比对。 | 受阻 | 仅具名树和元数据：D2F 早期固定 README 缺失、FastDeploy release 遇 429；不重试或用当前仓、包和镜像替历史原件。 |
| 补检：[Wayback Machine](https://web.archive.org/) | 恢复 arXiv 榜及 VeOmni、Meta/Qwen 等具名历史页；网页角色与实际快照分账。 | 检索受限 | 只将已恢复的原件用作相应证据；其余窗外定位和超时不证明历史零命中。 |
| 补检：[Seed M3-Agent 官方条目](https://seed.bytedance.com/en/public_papers/seeing-listening-remembering-and-reasoning-a-multimodal-agent-with-long-term-memory) | 08-13 标示日期与本窗 arXiv New #314 核同一家族。 | 受阻 | 欠 08-13 可定时且可读的同核心正文、同期可验证的直接链接或等效官方发布记录；仅保留本窗公告，不改前窗。 |

实际入口、归档元数据、已核主题与[按需触发边界](../_sources/daily-20250815/SOURCES.md#实际触发的补检)见[来源记录](../_sources/daily-20250815/SOURCES.md)。未扫描每周组；候选引用的引擎、仓库或会议不自动触发该来源的发布流。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Topology-Driven Expert Placement v1](https://arxiv.org/html/2508.09229v1#S3.SS3) | 2025-08-14 | 既定路由按拓扑与激活统计放专家，以 hops 为优化目标；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 请求 Locality 与 Expert Placement](../../../../books/part-05-inference-system/56-inference-scheduling.md#请求-locality-与-expert-placement-是两道决策) |
| [ParallelSearch v1](https://arxiv.org/html/2508.09303v1#S3.SS2) | 2025-08-14 | 训练根据问题的依赖结构决定是否展开并行检索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 依赖与 Critical Path](../../../../books/part-07-agent/79-planning.md#依赖并行与-critical-path) |
| [GraphGuard v1](https://arxiv.org/html/2508.09505v1#S3.SS2) | 2025-08-14 | 从分布式图逐算子推断能否重构顺序规格；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 计划等价与运行验证](../../../../books/part-04-training-system/36-distributed-training.md#先检查计划等价再验证运行结果) |
| [GFPO v1](https://arxiv.org/html/2508.09726v1#S3) | 2025-08-14 | 全组采样与参加同题相对更新的子集分开；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 候选支持变化后的组统计](../../../../books/part-04-training-system/33-grpo.md#候选支持变化后不能沿用原采样解释)，实际 POST 通过 |
| [MoE μP v1](https://arxiv.org/html/2508.09752v1#S3.SS3) | 2025-08-14 | router 与专家按不同矩阵角色缩放，宽度迁移不代粒度变化；2 + 1 + 3 = 6 | 深入完成 | 整合：`MODEL-MOE` [Ch21 架构身份下的宽度与粒度](../../../../books/part-02-model/21-moe.md#expert-数量改变后超参数也需要架构身份)，实际 POST 通过 |
| [PRELUDE v1](https://arxiv.org/html/2508.09848v1#S3.SS3) | 2025-08-14 | 长篇一致性题按最终答案和书面理由分验；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 从答案评分到可执行证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据) |
| [LLMC+ v1](https://arxiv.org/html/2508.09981v1#S4) | 2025-08-14 | 细节任务和后轮新问揭示删 token 反侧，权重压缩另账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只用局部评测，隔离硬件倍率的实现日期冲突 |
| [Meta DINOv3 正式发布](https://ai.meta.com/research/publications/dinov3/) | 2025-08-14 | 长训后期用 patch 关系锚定局部表征；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 全局读出与局部质量锚](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配)，实际 POST 通过 |
| [Google Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/) | 2025-08-14 | 超小主干仍保大词表，标准与 INT4 QAT 交付另计；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 词表与序列成本](../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡) |
| [Baidu FastDeploy 2.0](https://ernie.baidu.com/research/posts/fastdeploy2.0/) | 2025-08-14 | 混合部署空闲拉取与 PD 分离的低载随机派发分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：正式发布的派发语义，不签历史制品实现或归因 |
| [Camel v1](https://arxiv.org/html/2508.09173v1#Sx4.SSx2) | 2025-08-14 | 联合 GPU 频率与批大小对照能耗、等待和执行；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 目标函数不止吞吐](../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐)及后文的频率、队列与批边界 |
| [DQT v1](https://arxiv.org/html/2508.09176v1#S4) | 2025-08-14 | 高位 master 通过受限 scale 与整数算子产生低位视图；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CNN 操作量与精度对照，不证 LLM 精度路径或硬件净速 |
| [Memory-side Tiering Telemetry v1](https://arxiv.org/pdf/2508.09351v1#page=2) | 2025-08-14 | 真实 CXL logger 给热页画像、查出采样覆盖上限；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-GPU-MEMORY` Ch54 相关，但主机遥测和受控放置不是 GPU/KV 在线迁移 |
| [EffiEval v1](https://arxiv.org/html/2508.09662v1#Sx3.SSx1) | 2025-08-14 | 用指示模型激活并集挑子集，排行和绝对误差分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66 已分目标人口与指标，不给激活代理放行资格 |
| [Memory Decoder v1](https://arxiv.org/html/2508.09874v1#S3) | 2025-08-14 | 检索教师进小解码器，在线把两路概率插值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` Ch76；替 token 检索路径，不替证据归因或更新 |
| [RIZE v2](https://arxiv.org/html/2502.20089v2#S4.SS2) | 2025-08-14 | 重要修订：恢复占用率差项与适用条件，不重复评分 | 深入完成 | 仅报告：`TRAIN-RLHF` Ch31；保留精确纠错，不将局部 IRL 的点态界用作迭代验收 |
| [MoQE v1](https://arxiv.org/html/2508.09204v1) | 2025-08-14 | 单样本在独立量化整模间选路，驻留不能按一个执行臂算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：量化整模路由与 PPL 对照，不证等资源部署或 Ch49 新硬件路径 |
| [DED v1：新增教师及数据分阶段对照](https://arxiv.org/html/2508.09883v1#S4) | 2025-08-14 | 只计本窗明确的换教师及筛选反侧，不重收旧模型/配方；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA`；长度、采样与筛选费未配平，不能将样本数当普适费率 |
| [CyC3D v2](https://arxiv.org/html/2504.14975v2#Sx7.T10) | 2025-08-14 | 重要修订：分段回传说明和条件控制/画质反侧，不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；旧 cycle 未变，未证训练峰值净省或新长期机制 |
| [Block v2](https://arxiv.org/html/2508.03611v2#S6.SS5) | 2025-08-14 | 重要修订：纠正自动扩容实验的指标归因，复用同一图及延迟对照，不重复评分 | 深入完成 | 仅报告：`INFER-SCHEDULING` Ch56；原调度机制不变，不能把 GPU block 指标作计算利用率证据 |
| [Objective Soups v1](https://arxiv.org/html/2508.09228v1#S3) | 2025-08-14 | 按任务分层组合梯度，选冲突层求动态方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` Ch28；语音目标层次与求解开销有对照，不升为通用优化配方 |
| [ProMode v1](https://arxiv.org/html/2508.09389v1#S3) | 2025-08-14 | 固定韵律摘要展开成逐时刻声学条件，另验声学辅助训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；英语韵律和下游听测不授身份、多语或服务承诺 |
| [说话人匿名评价 v1](https://arxiv.org/html/2508.09803v1) | 2025-08-14 | 防御评价分开原身份泄露与评价器读到的替代线索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；保留有限匿名审计，不采身份识别构造或认证保证 |

## 4. 证据与知识整合

### [Topology-Driven Expert Placement v1](https://arxiv.org/html/2508.09229v1#S3.SS3)

在所建拓扑上，按实际激活样本比较落位。Table 3(a) 的 FatTree 中裸 ILP 不及 Greedy，ILPLoad 才更低；无真实集群网络及端到端时延验证。[必要证据](../_sources/daily-20250815/EVIDENCE.md#61-expert-placement)。

### [ParallelSearch v1](https://arxiv.org/html/2508.09303v1#S3.SS2)

比较型子问允许并行，依赖前证的桥接题不默认并行；Table 3 的 2.34 对 3.36 是可并行切片的 LLM 回合，不是总检索次数或线上耗时。去搜索回合奖励的对照效果另计。[必要证据](../_sources/daily-20250815/EVIDENCE.md#87-parallelsearch)。

### [GraphGuard v1](https://arxiv.org/html/2508.09505v1#S3.SS2)

重排与归约等限定关系可给重构证据，搜索未证不是已证有错。所报验证时间多为单层、并行度 2，公开框架只核前向；不代数值或运行验收。[必要证据](../_sources/daily-20250815/EVIDENCE.md#187-graphguard)。

### [GFPO v1](https://arxiv.org/html/2508.09726v1#S3)

精确 v1 §§3、5–6／表 1–2：完整采样后筛选，在留存回答上重算筛前已按原配方算好的响应级奖励统计，落选优势置零。原奖励已有长度因素，不能把筛选写成替换奖励。小组只筛的改善弱，Omni-MATH 有长度反退；扩大组另付全部生成、评分和筛选费，相对 SFT 的额外长度减少不是净省。Ch33 的具名差额是完整采样后重选更新人口，区别于原段的途中淘汰和连续候选。[必要证据及已写入位置](../_sources/daily-20250815/EVIDENCE.md#307-gfpo)。

### [MoE μP v1](https://arxiv.org/html/2508.09752v1#S3.SS3)

精确 v1 §§3.3、4.1–4.3／图 1–2、表 1：固定 router 输出数与 top-k 时，专家按 hidden、router 按 output 角色缩放。simple P 也近似跨宽度迁移，两类最优率均有漂移，宽度 128 的两次发散属于 μP MoE，不建立普适稳定性排序。增专家数和改粒度是超出固定条件的独立实验，后者的最佳学习率不能照搬。Ch21 在已有架构身份基础上补尺度分工与推导停止点。[必要证据及已写入位置](../_sources/daily-20250815/EVIDENCE.md#321-moe-μp)。

### [PRELUDE v1](https://arxiv.org/html/2508.09848v1#S3.SS3)

长文一致性、获证和理由正确性各算，人工基线来自熟悉原著的 100 例；理由核验为选取输出，不能替全测试集。RAG 也有误拒与两类 F1 同退。[必要证据](../_sources/daily-20250815/EVIDENCE.md#376-prelude)。

### [LLMC+ v1](https://arxiv.org/html/2508.09981v1#S4)

同图双问换序后看条件第二轮保真；表内有细节准确率反侧，单独量化与 token 裁剪组合亦不是无损。当前 v1 HTML/PDF 的 RTX 4090 段引 `q8 team 2026`，未找到可定在本窗的实现证据，不采用硬件倍率。[必要证据和隔离](../_sources/daily-20250815/EVIDENCE.md#439-llmc)。

### [Meta DINOv3 正式发布](https://ai.meta.com/research/publications/dinov3/)

同核心精确 v1 §§4.1–4.3／图 8–9：关系锚定改善受测分割，所测早锚有利于稠密探测，过晚锚反退；较早两档的差异不显著，分割改善也不等全局分类同幅改善。Ch23 在既有双验收和 Gram 原则之后，只补锚点选取、阶段刷新及独立的 teacher 分辨率对照。官方发布负责窗口归属，精确论文负责技术证据。[必要证据及已写入位置](../_sources/daily-20250815/EVIDENCE.md#meta-dinov3)。

### [Google Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/)

厂商分账约 170M embedding 与 100M blocks，词表仍 256K。作者卡的 270M IFEval 不及 1B；固定配置 401 未读取，不推真实驻留，单手机电量试验也不作部署保证。[必要证据](../_sources/daily-20250815/EVIDENCE.md#google-gemma-3-270m)。

### [Baidu FastDeploy 2.0](https://ernie.baidu.com/research/posts/fastdeploy2.0/)

只采混合部署由空闲实例拉取、分离部署按周期状态筛低载节点再随机派发。旧报告的 EP/PD 和传输不重收；组合 TPS 不归调度，release 限流后未核制品。[必要证据](../_sources/daily-20250815/EVIDENCE.md#baidu-fastdeploy-20)。

### [Camel v1](https://arxiv.org/html/2508.09173v1#Sx4.SSx2)

同一 Orin 上两个搜索法最终选到相同配置；另用固定配置比较三个默认角点。对高频大批的 EDP 下降不等降能耗；1B 对高频小批的平均延迟增至 3.4 倍。既不以搜索阶段费用代固定配置，也不据均值签服务尾部。[必要证据](../_sources/daily-20250815/TAIL_EVIDENCE.md#26-camel)。

### [DQT v1](https://arxiv.org/html/2508.09176v1#S4)

保留高位 master，受约束 scale 允许向低档移位，Eq. 4 保留近似误差。重写算子和控制器都要付费；ResNet 的 BitOPs、移位数和浮点运算数不能替等精度内核时延。[必要证据](../_sources/daily-20250815/TAIL_EVIDENCE.md#29-dqt)。

### [Memory-side Tiering Telemetry v1](https://arxiv.org/pdf/2508.09351v1#page=2)

真实 FPGA logger 提取 CXL 侧轨迹，PEBS 击中热页的准确度与配额覆盖不同。DLRM 的受控放置测到 65,454 μs，Linux NUMA balancing 为 127,294 μs，全 DRAM 为 63,324 μs；这是画像挑页的对照，不是已实现在线 HMU 迁移。[必要证据](../_sources/daily-20250815/TAIL_EVIDENCE.md#108-cxl-内存侧遥测)。

### [EffiEval v1](https://arxiv.org/html/2508.09662v1#Sx3.SSx1)

选题覆盖的是指示模型激活并集，该模型也在受评列表内。GSM8K 同一切片排名相关性优于随机，但 MAE 反差；需另付满集采样、提激活及选题成本，也不以此替罕见失败切片。[必要证据](../_sources/daily-20250815/TAIL_EVIDENCE.md#278-effieval)。

### [Memory Decoder v1](https://arxiv.org/html/2508.09874v1#S3)

小解码器与冻结基模各做前向再插值；共享 tokenizer 与跨词表重训不能混报。Qwen 金融域 PPL 降低不担保跨域，Llama 法律域对 LoRA 有反退；域内拟合并非事实证据或即时资料更新。[必要证据](../_sources/daily-20250815/TAIL_EVIDENCE.md#390-memory-decoder)。

### [RIZE v2](https://arxiv.org/html/2502.20089v2#S4.SS2)

v2 的点态最优奖励含归一占用率差，专家与当前策略占用率之和为正、策略和两目标固定，界两端可比纯凸组合各扩 `1/(2c)`。不担保交替 SAC 收敛。新增 critic 对照只及所测 MuJoCo 任务，无通用优势结论。[两版必要差分](../_sources/daily-20250815/TAIL_EVIDENCE.md#600-rize-v2)。

### [MoQE v1](https://arxiv.org/html/2508.09204v1)

v1 §§4.1–4.3／表 2：另训 router 按样本选一套量化整模，不是层内专家或同一父权重的低位视图。Qwen-4B/C4 的 PPL 为 15.94，优于所列最好的单量化臂 SmoothQuant 16.71，仍不及 FP16 11.84。单样本只执行一臂不意味着只驻留一份；未配平显存、设备和队列，吞吐持平是有条件的并行论证而非这张表的实测。仅报告多制品选择，不写默认部署、硬件路径或净收益。

### [DED v1：新增教师及数据分阶段对照](https://arxiv.org/html/2508.09883v1#S4)

表 1、3 在同 DS-32B 学生和 s1 配题规模下比较换教师：R1→QwQ 的 AIME25 为 65.83→73.22，平均输出也从 12,930→16,275 token，不能孤立归因教师品质或长度。830／237／965 条的分阶段 AIME25 为 75.21／72.29／77.29，同时改变选取与规模，不是单因素对照；教师生成、验题与 SFT 另付费。[早期固定卡](../_sources/daily-20250815/SOURCES.md#ded-早期资料与当窗对照)已公开教师与筛选要点和混合样本配方，本窗仅报告论文追加的比较，不改模型/配方历史归属。

### [CyC3D v2](https://arxiv.org/html/2504.14975v2#Sx7.T10)

同家族重要修订。v1 表 5 已有 edge PSNR 12.87→15.09；v2 表 10 补出同对照的 FID 165.38→168.71、CLIP-I 0.854→0.846，显示控制改善并不保证画质同向。v2 Fig. 7 新说明在生成的中间条件处保存梯度、分两段回传，未配对报告训练峰值和耗时，Fig. 8 的单卡推理计时不能填补。仅报告受影响的训练图说明和局部反例，不重收旧 loss、不签数值等价或训练净省。[两版对照](../_sources/daily-20250815/TAIL_CALIBRATION.md#631-cyc3d-重要修订)。

### [Block v2](https://arxiv.org/html/2508.03611v2#S6.SS5)

同家族重要修订，复用[08-07 日报的 v1 原记录](../07/README.md#L548)，不重评调度机制。v2 §6.5 改称随时间的内存利用情况；两版 Figure 8 字节相同，右轴实际是 GPU block 均值与方差，不能支持 GPU 计算利用率或显存带宽的结论。24 QPS／70 秒阈值下，Relief→Preempt 仍为 P99 89.2→71.2 秒，超阈请求 627→129；静态 10 实例另为 32.5 秒／0。纠正的是该实验可支持的解释，不是改策略、换基线或重跑。Books 原有路由取舍不变；[原图及差分](../_sources/daily-20250815/SOURCES.md#arxiv-官方日榜)。

### [Objective Soups v1](https://arxiv.org/html/2508.09228v1#S3)

同一 150M Conformer＋Transformer、CoVoST-2 设置，平面求共同方向的平均 WER 19.7%，分层 UAS 18.4%，交换监督任务优先顺序则为 18.7%。只用选定冲突网络层的梯度估求解方向，不是只训练这些层；相对全层分支开销下降，但 12.8 GB／3.7 小时每 epoch 仍高于两阶段基线的 12.5 GB／3.5 小时。保识别、翻译和各语言分项，不给通用排序或等预算支配。[必要证据](../_sources/daily-20250815/CROSS_EVIDENCE.md#459-objective-soups)。

### [ProMode v1](https://arxiv.org/html/2508.09389v1#S3)

有文本语境的固定声学 latent 用逐时刻的调制支持受测英语韵律，训练侧另有声学辅助目标；推理不保留辅助支路。GigaSpeech 表 1 的帧级 F0 RPA 为 43.9%，改普通调制后为 40.9%，去辅助目标为 25.8%；去上下文文字时能量误差反降但音高准确率退。下游 TTS 与听测另账，不采身份模仿、多语泛化或实时结论。[必要证据](../_sources/daily-20250815/CROSS_EVIDENCE.md#472-promode)。

### [说话人匿名评价 v1](https://arxiv.org/html/2508.09803v1)

只取防御性评价：同匿名器、评价集及指标下，评价器变化可能改变残余身份泄露读数，不能把替代身份线索当成原身份保护。表 1 有均值 EER 17.4→13.9% 的切片，另有 18.4→18.9% 的反侧；较低 EER 在此表示测得风险较高，不是匿名器改善。只到 LibriSpeech 窄条件，不授普遍匿名效果、身份识别流程或发布资格。[必要证据](../_sources/daily-20250815/CROSS_EVIDENCE.md#483-说话人匿名评价)。

## 5. 缺口与下一步

- 本窗可执行项已清，必要证据、Books 去留、实际写后和来源停点均已独立复核。以下**本窗终态保留项**不用于正面证据、不进入 Books、不支持无遗漏断言；按各条定点重开条件恢复。
- **日期保留。** M3-Agent #314 缺 Seed 08-13 同核心正文当时可访问的证据，保留 08-14 Daily 前窗隔离；本窗只记公告，不列候选、不挪归属。[D2F #40](../_sources/daily-20250815/SOURCES.md#d2f-论文与早代码定点)缺可定日的 08-08 固定 README、发行说明或同期完整稿，08-20 的训练代码不能证明这些内容较早未公开。VeOmni 08-05 源码已可见；只在有 08-14 固定新交付或独立新增对照时重开。
- **制品保留。** LLMC+ 不采 2025/2026 实现冲突下的硬件倍率，需可定时的同 kernel 原件；Gemma 固定 config 401，需可正常读取的同 SHA 配置；FastDeploy 2.0 精确 release 429，需 `2.0.0` 的不可变 release/镜像标识及相关内容。不以现版补证，不重试受限通道。
- **日频切片保留。** [各源真实停点与恢复条件](../_sources/daily-20250815/SOURCES.md#日频子流的实际边界)逐源分账：独立历史目录或带日期的具名原件缺失时，不将产品日志、窗外首页、超时或用户停查写成零命中或完整覆盖。

## 6. 复核

复核者：主会话（非作者，必要域、Books 写后及整日）；首批和后批准入分别由 Mencius、Gibbs 独核
结论：通过

[整日复核](../_sources/daily-20250815/INDEPENDENT_DAY_20261123.md)记录普通样本、具名修订和实际来源停点。继续保留 [D2F 窗前归属](../_sources/daily-20250815/SOURCES.md#d2f-论文与早代码定点)及 §5 的历史记录缺口，不从完成状态推出全面召回。

[Cross 独立准入](../_sources/daily-20250815/INDEPENDENT_CROSS_20261123.md)和[三处书稿写后](../_sources/daily-20250815/INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)已经通过。

结构校验：V3、§3/4 的 23 个原始链接对应、本地引用与 `git diff --check` 均通过；格式结果不替代语义验收。
