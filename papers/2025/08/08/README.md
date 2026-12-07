# Daily Research — 2025-08-08

**规范：** V3
**窗口：** 2025-08-07 ～ 2025-08-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T13:41:59+08:00

## 1. 结论

arXiv 公告原始 927 条，不作逐篇队列。原轮实读 68 条 New 题摘，53 条初拟收、13 条初筛出、2 条早公开；另核 1 条非实质修订。加入 Google 后初拟 54 条，其中 48 个达到必要证据，[1 项正式撤回](../_sources/daily-20250808/SCREENING.md#当前事件局部重开)，[5 项隔离](../_sources/daily-20250808/EVIDENCE_BATCH_05.md#非操作证据隔离)。非作者发现标题层漏掉两项实际机制/反证，已补必要证据，当前共 51 个候选；[受影响层局部回查](../_sources/daily-20250808/SCREENING.md#独核发现漏项后的标题层回查)新增一项经独立准入的抽取/摘要对照，首 48 项不重开。KVSink v1 属本窗；[独立 COLM 日期回执](../_sources/daily-20250808/REVIEW_MENCIUS.md#kvsink-来源复核--colm-批次先后)区分窗前录用名单和窗后正文，不据录用挪日期。

CARD 将并行草拟、候选缓存和目标提交分责，但 v1 不证明一般随机采样等价。训练批显示，同组共享词项、程序级回报与环境步各有不同的信用对象；整组分数不能充当局部真值。Google 的专家复标只支持受限标签实验，不证生产“万倍”。Books 判断为 9 项整合且通过独立 POST、18 项已有覆盖、24 项仅报告。GPT-5 官方直播在 08-08 BJT，本窗不收入；网页制品仍按各自日期证据处理。

## 2. 来源覆盖

完整入口、日期字段、受阻点与可接受恢复依据见[本日来源记录](../_sources/daily-20250808/SOURCE.md)。以下十四条为日频；未扫周频或用 Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 历史件](https://web.archive.org/web/20250807200555id_/https://openai.com/research/)、产品/开发者/System Card 历史原件、官方 API changelog 与[发布直播](https://www.youtube.com/watch?v=0Uu_VJeVVfo)分事件 | 受阻 | 官方直播窗外；产品文、API 文、System Card 缺精确制品首公开的 BJT 日，不据网页展示或直播补齐 |
| SRC-ANTHROPIC | [Research 08-07 快照](https://web.archive.org/web/20250807151651id_/https://www.anthropic.com/research)及官方域主题/日期查找；[Opus 4.1](https://www.anthropic.com/news/claude-opus-4-1) 是 08-05 | 受阻 | 未恢复时序型本窗研究目录；已核现行入口及其初始响应不含完整历史分段；精选无新项不等完整历史 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)核 08-08 至 08-01；[Google Research 8 月博客](https://research.google/blog/2025/08/)核 08-06 至 08-12，命中 08-07 主动选样；[Pubs 当日快照](https://web.archive.org/web/20250807184821id_/https://research.google/pubs/)作论文线索 | 受阻 | Google Research 论文日期流未给可复核的同日分段；已实读官方博客候选不受此缺口影响 |
| SRC-META-AI | [Research 08-02 快照](https://web.archive.org/web/20250802235858id_/https://ai.meta.com/research/)及[博客近邻入口](https://ai.meta.com/blog/?page=3)和主题日期检索 | 受阻 | 原目录快照早于窗，近邻入口未恢复本窗论文时序或具名原件 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/)在 08-04 Qwen-Image 与 08-19 Image-Edit 之间；查具名主题范围 | 受阻 | 已查博客邻域；代码辅助查询限流，不称所有相关版本已覆盖 |
| SRC-DEEPSEEK | [官网近邻快照](https://web.archive.org/web/20250808163506id_/https://www.deepseek.com/) 及[官方 API 时间轴](https://api-docs.deepseek.com/updates/) 05-28 至 08-21 段 | 受阻 | API 发布流已查；官网研究历史目录未恢复，不能代表论文流 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 原 `time` 在 08-01 与 08-22 间无条目，查 K2 相关线索 | 受阻 | Blog 已查；GitHub 日期接口 403 限流，停止，不报零 |
| SRC-TENCENT-HUNYUAN | 用户明确止步；本日零请求 | 受阻 | 未查；仅用户解除后重开，不经任何别的入口绕行 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 GLM 具名日期检索 | 受阻 | Research 的可得近档远于 2025-08；代码日期接口限流，缺本日研究分段 |
| SRC-BYTEDANCE-SEED | [英文站方日期流](../_sources/daily-20250808/SOURCE.md#seed-站方日期原子流补证)实取 Publication 08-04～08-13、Blog 08-01～08-14 夹窗，token 20 已至 6 月；对读历史论文目录 | 已检查 | 两个英文原子流无 08-07 条目；不扩大为全部首发，代码辅助查询限流另留 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)和 ERNIE 4.5 报告／08-14 FastDeploy 近邻 | 受阻 | 旧中文历史段未恢复，项目日期接口限流 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)当前入口、MiMo-VL 具名日期查找 | 受阻 | 当时技术报告目录无可读目标日段，项目日期接口限流 |
| SRC-MINIMAX | 英文、中文、Agent 技术博客和 08-07 展示的 [Speech 2.5](https://www.minimax.io/news/minimax-speech-25) 正文 | 受阻 | Speech 2.5 明确贡献排除；历史研究分页及代码辅助日期查询不完整 |
| SRC-ARXIV | [官方 CS 公告历史原件](https://web.archive.org/web/20250807120650id_/https://arxiv.org/list/cs/new) 515 New／69 Cross／343 Replacement，三栏到尾；主线同义词补查与去重，不逐篇展开宽表 | 已检查 | 历史公告已覆盖；[后到状态与纠错](../_sources/daily-20250808/SOURCE.md#后到状态与安全停点)留局部停点；KVSink 的 COLM 批次线索已分开 |
| SRC-OPENREVIEW | 仅为 [KVSink COLM 论文](https://openreview.net/pdf?id=gIqb6zWZoO) 定点，论坛浏览器校验后停止 | 受阻 | 论坛停止不变；[独立 COLM 日期回执](../_sources/daily-20250808/REVIEW_MENCIUS.md#kvsink-来源复核--colm-批次先后)区分录用名单及 08-27 BJT 正文已开放公告，非逐件首发时间；未扫会议批次 |
| 表外：[IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11089442) | GanitBench 明确 07-30 入库，同核心早于本窗 | 已检查 | 无 |
| 表外：[ICDSNE 具名著作](https://link.springer.com/chapter/10.1007/978-3-032-07735-6_19) | HVT 作者早稿含同机制和数字，出版社正式版则 11-24；仅定点核同核心 | 已检查 | 无 |
| 表外：[GRETSI 具名稿](https://gretsi.fr/data/colloque/pdf/2025_lepage1593.pdf) | 仅核 Markov ICL 同作者同核心、官方 ID1593 和 08-25～29 会议；现 PDF 的 Last-Modified 是 08-22 UTC，不是首公开日 | 已检查 | 未发现可核窗前公开正文；若取得则定点重开，不扫会议 |
| 表外：[ACL Anthology 具名稿](https://aclanthology.org/2025.fever-1.22/) | 只跟 04390 精确 v1 页的关联 DOI，出版方标 2025-07，同作者、同单 A10 设定 | 已检查 | 月级刊载不冒充网页首公开时刻；保既有任务复用排除，不扫会议 |

MCP 是 TURA 所用接口，不是当窗协议版本事件。llama.cpp 的具名线索未取得足以认定本窗变更的原字段，不立新的 release 事件；仅把知道的制品作为各候选必要证据，不扩扫代码项目。

## 3. 候选与判断

下表 51 项包含原 48 项及局部重开 3 项，不等于 927 条原始公告或原轮实读的 68 个 New 题摘。其余原件与现行判据见[筛选记录](../_sources/daily-20250808/SCREENING.md#独核发现漏项后的标题层回查)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CARD 2508.04462v1](https://arxiv.org/html/2508.04462v1) | 2025-08-07 | 异步草拟与目标核验以多分支候选缓存解耦，已验路径反馈给草稿；2+2+3=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 跨轮重叠与云边协作](../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前) |
| [CRA 2508.04216v1](https://arxiv.org/html/2508.04216v1) | 2025-08-07 | 冻结策略和 PRM，外接重评分改变 beam 排序；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 从可见偏置到未知捷径的审计](../../../../books/part-04-training-system/31-rlhf.md#从可见偏置到未知捷径的审计) |
| [Google 高保真标签选样](https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/) | 2025-08-07 | 用不同伪标签的近邻定位专家复标预算；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 Post-training Data Selection](../../../../books/part-04-training-system/27-data.md#post-training-data-selection-是当前-policy-的在线控制环) |
| [Markov Chain Estimation with ICL 2508.03934v1](https://arxiv.org/html/2508.03934v1) | 2025-08-07 | 用未见转移矩阵和同上下文估计器区分记忆与估计；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 可表达的估计程序](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#可表达的估计程序还要能被训练选中) |
| [ISEval 2508.04017v1](https://arxiv.org/html/2508.04017v1) | 2025-08-07 | 显式要求核验与不提示核验分测，不能把提示后检错当自主；3+1+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 行为层级、测试分布与发布证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估必须把行为层级测试分布与发布证据分开) |
| [FlexQ 2508.04405v1](https://arxiv.org/html/2508.04405v1) | 2025-08-07 | 实际消费者是二值 MMA 与位权/组尺度归约，不是原生 INT6；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 低位码的算术消费者](../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者) |
| [Trajectory GTPO 2508.03772v1](https://arxiv.org/html/2508.03772v1) | 2025-08-07 | 同组正负轨迹的首尾连续同位 token 冲突先改局部信用，再独立管控高熵完成；2+2+2=6 | 标准完成 | 仅报告：首尾连续位 mask 和熵消融只证明有限对照，不新增信用规则 |
| [Group Token Policy Optimization / GRPO-S 2508.04349v1](https://arxiv.org/html/2508.04349v1) | 2025-08-07 | 成功组内按行为熵改 token/序列奖励，显示非同一类的两种加权；2+2+2=6 | 标准完成 | 仅报告：单 DAPO 训练比较与上尾奖励不验证独立质量；不采序列比率推导 |
| [mmGRPO 2508.04660v1](https://arxiv.org/html/2508.04660v1) | 2025-08-07 | 程序轨迹按模块与相对调用序号组批，处理未执行分支，但沿用程序终值；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 更新组与实际调用](../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值) |
| [MERA 2508.04460v1](https://arxiv.org/html/2508.04460v1) | 2025-08-07 | 交替控制/推理，控制段正则与任务推理的直接更新资格分开；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 更新约束](../../../../books/part-04-training-system/33-grpo.md#更新约束正则归约与-clipping-是不同设计轴) |
| [DPO 隐式奖励差选样 2508.04149v1](https://arxiv.org/html/2508.04149v1) | 2025-08-07 | 冻结选择器和对应 reference，以单 pair 的有符号 margin 排序，训练消费者另行指定；2+2+2=6 | 标准完成 | 仅报告：有符号 pair gap 是特定离线排序，未证跨人口选样优势 |
| [SFT token 遗忘 2508.04329v1](https://arxiv.org/html/2508.04329v1) | 2025-08-07 | 同一示范可保留为上下文，但以基座与参考的 token 损失差指定相反更新；2+1+2=5 | 标准完成 | 仅报告：同保留率反向 CE 是局部对照，未证标签真值或稳定训练边界 |
| [TempFlow-GRPO 2508.04324v1](https://arxiv.org/html/2508.04324v1) | 2025-08-07 | 同去噪状态分叉，以终值构造条件组优势，再按噪声处理更新强度；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 的条件分叉与时间尺度](../../../../books/part-04-training-system/33-grpo.md#生成器内部状态也可能成为-typed-credit-boundary) |
| [GuirlVG 2508.04389v1](https://arxiv.org/html/2508.04389v1) | 2025-08-07 | 朴素 RFT 反退，需将格式、输出动作和评价几何分开；3+1+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 字段信用与几何验收](../../../../books/part-04-training-system/33-grpo.md#sequence-reward-怎样作用到-tokens) |
| [VL-DAC 2508.04280v1](https://arxiv.org/html/2508.04280v1) | 2025-08-07 | PPO 比率按本步生成序列的 token，GAE/critic 按环境步骤，一个优势下发给本步 token；2+2+2=6 | 深入完成 | 整合：`TRAIN-PPO` [Ch32 环境步与 token 更新](../../../../books/part-04-training-system/32-ppo.md#时间单位终止边界与代理目标)，[分母复验通过](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立-post-二次定点复验--ch32-vl-dac) |
| [GM-PRM 2508.04088v1](https://arxiv.org/html/2508.04088v1) | 2025-08-07 | 生成评分器除排序还可提议局部修订并重采，修订与验收分开；2+2+2=6 | 标准完成 | 仅报告：生成式评分器修订后重采的局部收益未隔离 |
| [Bernoulli-LoRA 2508.03820v1](https://arxiv.org/html/2508.03820v1) | 2025-08-07 | 随机左/右低秩 sketch 将单步更新写成原权重空间的投影，收敛依赖期望投影；2+2+3=7 | 深入完成 | 仅报告：随机 sketch 更新原权重；理论限光滑和期望覆盖，小模型实验不足以替换 Ch30 LoRA 主线 |
| [TC-LoRA 2508.03999v1](https://arxiv.org/html/2508.03999v1) | 2025-08-07 | 先以任务语料聚类训练专家，再分解已对齐的任务×权重张量；2+1+2=5 | 标准完成 | 仅报告：同基座任务聚类贡献与 CP 增益分别保留，未形成新增合并规则 |
| [S²Q-VDiT 2508.04016v1](https://arxiv.org/html/2508.04016v1) | 2025-08-07 | 分开选扩散校准的 prompt/timestep 与蒸馏 loss 中被保留的 token；2+2+2=6 | 标准完成 | 仅报告：CogVideoX 双代理与重构 token 子集是已知校准分责的局部配方 |
| [IDCNet 2508.04147v1](https://arxiv.org/html/2508.04147v1) | 2025-08-07 | RGB/深度共同去噪，轨迹编码和尺度标定须独立可核；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 几何共同生成](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学) |
| [ICM-Fusion 2508.04153v1](https://arxiv.org/html/2508.04153v1) | 2025-08-07 | 用同任务适配前后的表征差条件化 VAE，潜空间融合再重建 LoRA；2+1+2=5 | 标准完成 | 仅报告：各表独立基座，不能把重新训练的 VAE 当免费或跨架构合并 |
| [KVSink 2508.04257v1](https://arxiv.org/html/2508.04257v1) | 2025-08-07 | 预填充的一次异常通道检测可提出非首部高精度 KV 例外；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 量化误差与精度例外](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) |
| [Dialogue Response Prefetch 2508.04403v1](https://arxiv.org/html/2508.04403v1) | 2025-08-07 | 半句话预测与最终预测可按语义一致而非字面相同来裁决预取；2+1+2=5 | 深入完成 | 仅报告：成功预取的探针提前量不是线上端到端收益，不改 Ch56 准入 |
| [Deformable ITSA 2508.04422v1](https://arxiv.org/html/2508.04422v1) | 2025-08-07 | 任务图仍全可访问，但各任务的空间特征只按少量可变形采样点读；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 稀疏连接与内容路由](../../../../books/part-02-model/14-self-attention.md#稀疏连接可以跨层补全可达性但不能免费替代内容路由) |
| [Small transformer task switching 2508.04461v1](https://arxiv.org/html/2508.04461v1) | 2025-08-07 | 交错控制带把在线任务切换与固定任务准确率分开，比较位置共享假设与不同 attention；2+1+2=5 | 标准完成 | 仅报告：固定 24 位置/合成程序不支持修改一般序列归纳偏置 |
| [4DVD 2508.04467v1](https://arxiv.org/html/2508.04467v1) | 2025-08-07 | 低清密视图确定结构条件，高清阶段另读单目原片补外观；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 几何与生成消费者](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学) |
| [FrEVL 2508.04469v1](https://arxiv.org/html/2508.04469v1) | 2025-08-07 | 冻结表示读出需要把实际提取纳入线上资源账，并保留信息瓶颈；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 消费者适配](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么) |
| [MASA 2508.04581v1](https://arxiv.org/html/2508.04581v1) | 2025-08-07 | 跨层共享矩阵字典，不同层仍有自己的系数与残差；2+2+2=6 | 标准完成 | 仅报告：跨层投影字典是共享基与独立系数的有限实例，不共享激活、KV 或 attention 结果 |
| [MagicGUI 2508.03700v1](https://arxiv.org/html/2508.03700v1) | 2025-08-07 | 跨 App 底层动作、整任务导航与辅助视觉任务进入同一分阶段 GUI 训练；2+2+2=6 | 标准完成 | 仅报告：分阶段训练是平台样例，未证明动作语义或跨应用安全 |
| [WiNELL 2508.03728v1](https://arxiv.org/html/2508.03728v1) | 2025-08-07 | 分节准入标准驱动搜索/去重，再给只产生局部 diff 的编辑器；2+2+2=6 | 标准完成 | 仅报告：逐节规则影响搜索与拟议 diff，未证明独立发布质量或通用控制机制 |
| [Latent Knowledge Scalpel 2508.03741v1](https://arxiv.org/html/2508.03741v1) | 2025-08-07 | 实体识别触发超网提供局部激活替换，区别于直接改主模型权重；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 请求内激活替代](../../../../books/part-04-training-system/29-sft.md#从低-loss-到知识编辑先拆开读取与写入) |
| [Galaxy 2508.03991v1](https://arxiv.org/html/2508.03991v1) | 2025-08-07 | 将本地长期状态与云端执行读口分开，整体 Kernel 变化不能独归隐私门；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 评分、路由和写权限](../../../../books/part-07-agent/77-memory.md#memory-的评分模态路由与写权限必须分离) |
| [RecAgent 2508.04025v1](https://arxiv.org/html/2508.04025v1) | 2025-08-07 | 推荐组件压感知输入，与动作后问询改变下一步规划分责；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 执行后反馈仅影响下一次](../../../../books/part-07-agent/78-tool-calling.md#执行后行为只能更新下一次-intent-gate) |
| [O-Bench 2508.04059v1](https://arxiv.org/html/2508.04059v1) | 2025-08-07 | 用原无遮挡对象保隐藏真值，将重叠、前后关系和内容恢复拆成不同任务；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 生成条件、被测呈现与人群](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则) |
| [AgREE 2508.04118v1](https://arxiv.org/html/2508.04118v1) | 2025-08-07 | 日期切出新实体，比较冻结知识和含普通/时效外部源的迭代取证；2+2+2=6 | 标准完成 | 仅报告：inception 定义新实体样本，不认证快照隔离或同预算新知识增量 |
| [Chain of Questions 2508.04350v1](https://arxiv.org/html/2508.04350v1) | 2025-08-07 | 以题目产生模态需求，但当前证据主要测是否问/模态命中；2+2+2=6 | 标准完成 | 仅报告：未证真实按需取证、下游正确或节省总资源 |
| [VITAL 2508.04416v1](https://arxiv.org/html/2508.04416v1) | 2025-08-07 | 工具回看把视频选择移入多轮策略，在时间定位和 QA 间分开验收；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 视觉工具段的整段覆盖与局部重读 |
| [TRAIL 2508.04474v1](https://arxiv.org/html/2508.04474v1) | 2025-08-07 | 图中已验事实与生成的候选关系分层，候选经评分可插入、调整或撤回；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 持久状态操作](../../../../books/part-07-agent/77-memory.md#persistent-memory-需要显式状态操作而不只是-record) |
| [TURA 2508.04604v1](https://arxiv.org/html/2508.04604v1) | 2025-08-07 | 将服务发现、简单路径/复杂 DAG 选择与蒸馏执行器分三段；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 工具空间与执行中间态](../../../../books/part-07-agent/81-workflow.md#toolspace-变大后schema-与执行中间态不应都塞回-prompt) |
| [P-Aligner 2508.04626v1](https://arxiv.org/html/2508.04626v1) | 2025-08-07 | 将按原则搜到的改写离线蒸馏给薄入口，但需独验意图保持；2+2+2=6 | 标准完成 | 仅报告：改善 judge 胜率未证改写保持用户需求或减少总费用 |
| [IFDecorator 2508.04632v1](https://arxiv.org/html/2508.04632v1) | 2025-08-07 | 把确定性约束与实质意图分别评分，用诊断集看两者何时脱钩；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 可验证过程监督](../../../../books/part-04-training-system/33-grpo.md#verifiable-process-supervision-要验证-claim不是奖励更长-trace) |
| [EncQA 2508.04650v1](https://arxiv.org/html/2508.04650v1) | 2025-08-07 | 以编码×任务成格检验图表读数，各格分母与 scorer 保留；2+1+2=5 | 标准完成 | 仅报告：编码×任务切片有用，缺同数值配对渲染与统一评分，不升为新协议 |
| [ANPrompt 2508.04677v1](https://arxiv.org/html/2508.04677v1) | 2025-08-07 | 用冻结文本主描述及弱语义扰动训练视觉/文本 prompt，测新类和域转移；2+1+2=5 | 标准完成 | 仅报告：训练提示族与扰动分布边界，未证一般抗噪机制 |
| [Hop, Skip, and Overthink 2508.04699v1](https://arxiv.org/html/2508.04699v1) | 2025-08-07 | 多文档答案与支持跳的覆盖、无关取证和额外跳数分报；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 证据链与答案](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evidence-trail-与最终答案必须分别验收) |
| [SEAgent 2508.04700v1](https://arxiv.org/html/2508.04700v1) | 2025-08-07 | 用真实观察轨迹评分并保成功和失败学习路径，再从 App specialist 蒸馏通才；2+2+2=6 | 标准完成 | 仅报告：分 App 课程与成功轨迹蒸馏为训练实例，未隔离各阶段及独立部署收益 |
| [AttnTrace 2508.03793v1](https://arxiv.org/html/2508.03793v1) | 2025-08-07 | 用可读注意力给上下文异常片段排序，只向人工或核验器提出归因候选；2+2+2=6 | 标准完成 | 仅报告：注意力排序是非操作诊断读数，不是来源身份或因果归因 |
| [MajorMark 2508.03829v1](https://arxiv.org/html/2508.03829v1) | 2025-08-07 | 在多位消息与输出质量之间改变生成期的候选集合，读出另计成本；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 检出与归因的分责](../../../../books/part-06-ai-infrastructure/72-security.md#从统计检出到抗伪归因还缺哪份证据) |
| [MI9 2508.03858v1](https://arxiv.org/html/2508.03858v1) | 2025-08-07 | 运行时语义监测、动态授权和分级限制是不同防线，不能从同一合成日志互证；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) policy-as-code 与 effect 绑定段 |
| [TCSAFormer 2508.04058v1](https://arxiv.org/html/2508.04058v1) | 2025-08-07 | 固定模型内比较视觉 token 裁剪与合并的分工，近似算量仍可有不同质量；2+1+2=5 | 标准完成 | 仅报告：Ch14 已分候选集合和实际执行，台架数据不证明新跨任务边界 |
| [Negative binomial regression via pretrained Transformer 2508.04111v1](https://arxiv.org/pdf/2508.04111v1) | 2025-08-07 | 将迭代估计替为一次前向后仍需同信息、同资源和非迭代经典基线；2+1+2=5 | 标准完成 | 仅报告：Ch8 已分学习式程序与经典同信息对照；不把特定统计模型改写成通用下游结论 |
| [AR 文献复现管线 2508.04612v1](https://arxiv.org/html/2508.04612v1) | 2025-08-07 | 将结果字段抽取、派生摘要、作者复现实验分别评价；2+1+2=5 | 标准完成 | 仅报告：已有证据和派生视图分责，仅见受限离线对照，未证摘要事实完整度 |

## 4. 证据与知识整合

逐项原证、实际章节邻文和 PRE 建议见[首批证据](../_sources/daily-20250808/EVIDENCE.md)、[训练与信用批](../_sources/daily-20250808/EVIDENCE_BATCH_02.md)、[系统批](../_sources/daily-20250808/EVIDENCE_BATCH_03.md)、[Agent 与评测批](../_sources/daily-20250808/EVIDENCE_BATCH_04.md)、[防护批](../_sources/daily-20250808/EVIDENCE_BATCH_05.md)。实际 Books 写入状态见表与 §6；其中批 04 的 LKS 已按独立书稿复验整合到 Ch29。

### [CARD 2508.04462v1](https://arxiv.org/html/2508.04462v1)

§3、§4/T1–3、Figs.6–7 与 PEARL 原稿：按祖先保留 draft 候选树，target 每次只验证排序选出的一条路径，验证反馈用来更正或淘汰分支。T1 的 Llama3 70B/1B GSM8K 为 41.34 对 25.76 tok/s，只按作者同表比较，不把异步当首创或横拼 PEARL 的原台架；K 增大时命中率升而吞吐可降。Ch48 已写入单路径核验、前缀绑定、过期拒绝及同步核验/target-only 回退。额外 GPU、驻留、通讯和作废有价；不授一般随机采样等价或生产并发收益。

### [CRA 2508.04216v1](https://arxiv.org/html/2508.04216v1)

式3–5、10–14、T1/F5：冻结生成策略和原 PRM，以受限 SAE 坐标替代重算 beam 排序。T1 的 Qwen2.5-Math-PRM-7B + Llama-3.2-3B-Instruct、beam=4 的 GSM8K 为 80.1→82.1；随机特征对照只证分数响应，按原分挑错步及经验加权不识别因果混杂。Ch31 已交付该推理消费者，不改策略参数，计轨迹和激活采集、SAE 制备训练、各次重评；保独立验答与固定评分回退。

### [Google 高保真标签选样](https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/)

官方 Curation/Measurement/Experiments：由同一临时标注器提出异类近邻对，专家复标，不把它写成双模型分歧。1.8B 无实质改进，3.25B 两任务 Kappa 0.36→0.56、0.23→0.38；约 400/450 的低复杂训练量口径未闭，专家均值不授 0.8 通用阈值。类别重配、选样与换标签源共变，不证生产万倍。Ch27 已计候选池伪标推理、聚类/近邻和专家成本，保随机/分层覆盖及独立自然流量留出。

### [Markov Chain Estimation with ICL 2508.03934v1](https://arxiv.org/html/2508.03934v1)

§3.1–3.2、§4/Figs.1–2：固定转移矩阵的状态重命名可改善受测留出，却不会产生独立动力学；冻结预测器、同上下文平滑计数器、知真矩阵 oracle 分列。正交表示比较同时改变层、head 和训练预算。Ch8 已落实真正未见转移矩阵的留出，oracle 仅是信息参照；不据合成结果判定内部算法、通用容量阈值或自然语言泛化。

### [ISEval 2508.04017v1](https://arxiv.org/html/2508.04017v1)

式1–5、T1/T2：原文只实测同批合成错误题有无核查提醒；GPT-4o 的 4.71% 与 55.14% 是自动裁判下的条件检出率，不是自然错率、有效题误拒或纠正后答分。Ch66 的第三臂仅为项目协议：保持题目、图像、错误设定和判分一致，只改变前提提示权限，另用有效题测误报和无谓拒绝；图文偏向也不认证内部注意力或来源真实。

### [FlexQ 2508.04405v1](https://arxiv.org/html/2508.04405v1)

§4.1–4.3/Eq4–6、§5/T2/T6：Ch49 已写入 GPU b1 BMMA 部分积及按位权、组尺度归约，GLU 敏感下投影可保更高激活精度，不套非 GLU。式5/6 的位权表述不齐，不授逐位等价；T6 的单 GEMV 中去掉融合反量化反而略快，T2 的 LLaMA-2-7B PPL 5.47→5.52，不授无损。RTX 3090 Ti 微核与 A6000/FastTransformer 端到端分账，不称原生 INT6/FP6 或 TensorRT-LLM 已实现。

### [Trajectory GTPO 2508.03772v1](https://arxiv.org/html/2508.03772v1)

§4–6/Figs.2/4/5：相反优势轨迹按 token ID 和首/尾 offset 对齐，仅标记两端各自遇到的首个连续冲突区，跳过负更新、加重正更新；中间孤立同位不入 mask，同位也不等条件状态或共享参数梯度守恒。去高熵过滤使 LLaMA MATH 反退；GSM8K 只留冲突修正、去两项熵机制，后期可低于 GRPO。Qwen 基线无同类 collapse，LLaMA MATH 的 pass@k 在 k>5 时 SFT 可胜。无 KL 不等免监测或首尾规则普遍有效。

Books：仅报告：首尾连续位 mask 和熵消融只证明有限对照，不新增信用规则。Ch33「Loss Reduction 也在重写 Credit 权重」已用相同上下文、有效权重区分共享前缀何时相消，后续也有负轨迹共享表示的选择性重权。v1 的同位词不等相同条件；首尾连续 gate 是局部取舍，熵消融和 pass@k 反侧不足以替换现有规则。

### [Group Token Policy Optimization / GRPO-S 2508.04349v1](https://arxiv.org/html/2508.04349v1)

§3.3–3.5：仅给成功序列加停止梯度的行为熵 bonus；token 支路按同位尚存序列和熵归一，序列支路使用均熵。失败奖励为零也可经组归一产生非零优势；平均 token ratio 不是整路径比率，§3.4.1 还写反算术与几何均值方向。§4–5 只有 Qwen2.5-32B/verl 对 DAPO 的长度、熵、best-16/32 奖励曲线；额外输出和全词表统计有价，未证独立质量或等总费，不采序列比率的理论外推。

Books：仅报告：单 DAPO 训练比较与上尾奖励不验证独立质量；不采序列比率推导。

### [mmGRPO 2508.04660v1](https://arxiv.org/html/2508.04660v1)

§3–5、App A.3/Alg2：完整程序 rollout 才是样本；按同程序输入下的模块与相对调用号分组，保各自 prompt，变长控制流的缺席/填充和为分数多样性补样不等真实调用或独立证据；终奖广播不识别模块因果。T1 为开发集三 seed，评三类程序和两个 8B 模型；MIPROv2 平均 1.4h/1 H100、纯 mmGRPO 18.7h/2 H100，不是等预算，LoRA 也不代表全参。

Books：整合：`TRAIN-GRPO` [Ch33 更新组与实际调用](../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值)。深入只限相对调用身份、缺席和 fill／重用不等新执行；终奖归因、组统计与完整费用不外推。Mencius 已实读正文及两侧并通过 POST。

### [MERA 2508.04460v1](https://arxiv.org/html/2508.04460v1)

§2.2–2.4/Eq5–8、§3/T1/T3：控制段依据外部示教接管点、参考语义和格式评分；式8 的 mask 只乘 clipped policy 项，所印 KL 不在 mask 内，不能说只有控制 token 有任意梯度。[表 3：7B 消融](https://arxiv.org/html/2508.04460v1#S3.T3)中 SFT+GRPO 74.68/6,078→全法 76.02/4,680；[表 1：按基座分组](https://arxiv.org/html/2508.04460v1#S2.T1)的 7B Original 是 71.16/7,488，76.02/7,316 属于 14B Original，不构成 7B 持平反例。示教、judge 和全链费用未匹配；语义相似不认证接管或停机正确。

Books：已有覆盖：`TRAIN-GRPO` [Ch33 更新约束](../../../../books/part-04-training-system/33-grpo.md#更新约束正则归约与-clipping-是不同设计轴)。Ch33「语义 Segment 可以成为 Token 与 Episode 之间的 Credit Boundary」已有段内信用职责；「更新约束」开头明确 reward 停更和 KL 停更不同。MERA 的接管提示和交替造轨迹是这个取舍的局部实例，不新增控制器正确性或停止资格，不写新段。

### [DPO 隐式奖励差选样 2508.04149v1](https://arxiv.org/html/2508.04149v1)

§4.1–4.2/Eq3–8、§5/T2–3、§6/App C.3：同一 pair 的选择器相对配套 reference 的有符号 log-ratio 差按升序排序，另训 RM 或 DPO；原文靠零的梯度系数论述限于非负 gap，不能移给可能优先被选的负 gap，也不认证参数梯度范数或训练价值。T3 UltraFeedback 的 GPT-4o 裁判 LCWR 18.41 低于全量 18.44；两模型×两侧回答的全池前向、长度聚合和独立偏好评价都要计。

Books：仅报告：有符号 pair gap 是特定离线排序，未证跨人口选样优势。Ch34 已分 prompt 难度、pair 标签质量及 policy/reference margin，并说明权重不是信号真值。本稿单 pair 有符号升序是特定选样启发式，非负区间论证不覆盖先入选的负值，未给跨人口的独立增益或拿掉现有随机/分层基线的理由。

### [SFT token 遗忘 2508.04329v1](https://arxiv.org/html/2508.04329v1)

§4.1–4.3/Eq4–8、§5/T3/Fig.1、§6：参考模型在不交叠样本上先微调，同 gold/prefix 用基座 CE 减参考 CE 排序，保留同示范上下文。高分位置下降 CE，其余上升 CE，不等整样本删除。T3 最佳展示比例为 0.7 对 0.5；§5 另报 LLaMA-3.2-3B 固定同一选择率 0.7，遗忘 52.18% 对忽略 48.39%。同选择率不等同全费或识别负侧真错；小负集合反退、超参敏感，式8 的权重/归一不补实现。参考模型训练、全语料双评分和旧能力回归仍计费。

Books：仅报告：同保留率反向 CE 是局部对照，未证标签真值或稳定训练边界。Ch29「减弱目标可生成性不等于删除知识」已有按位置调反向 CE、保留正向 CE 与独立回归的边界。v1 的新意是同语料中用双模型损失差排序来决定正负，而非预定 forget/retain；同保留率对照保日报，但不足以把这个代理升级成长期选位规则或删除凭证。

### [TempFlow-GRPO 2508.04324v1](https://arxiv.org/html/2508.04324v1)

§4.1–4.2、§5/T1/Fig.5、§6：ODE 到固定中间状态，局部 SDE 探索后确定性续跑并读终局分，噪声尺度另改 loss 权重；不把终值当中间真值或小噪声近似当所有调度无偏。SD3.5-M 的两个 4,400-step 表项 GenEval 0.97 对 0.90，等步不等续跑、打分或总费用；PickScore 和 GenEval 对两部件敏感度不同。沿用现有覆盖，不外推噪声方向或净速。

Books：已有覆盖：`TRAIN-GRPO` [Ch33 的条件分叉与时间尺度](../../../../books/part-04-training-system/33-grpo.md#生成器内部状态也可能成为-typed-credit-boundary)。

### [GuirlVG 2508.04389v1](https://arxiv.org/html/2508.04389v1)

§3.1–3.4/T1–4、§3.5–3.8/App C：ScreenSpot 同 500 步 SFT 82.6、朴素 RFT 79.2；软格式下 bbox/阈值 IoU 79.9，direct point/in-bbox 83.4，同时改了输出几何与 reward，不能独归任一项。点落框不是真实应用执行或权限验证；KL、LoRA 和最终 1300 步的实验不与这组拼成等预算。

Books：已有覆盖：`TRAIN-GRPO` [Ch33 字段信用与几何验收](../../../../books/part-04-training-system/33-grpo.md#sequence-reward-怎样作用到-tokens)。Ch33 在结构字段 credit 的 Point-VLM 邻段明确把代理几何验收和真实目标分开，落框也不签发精确点或真实动作。GuirlVG 的局部反例留下，用于提醒不能只看 bbox IoU；点输出与 reward 同改，未证新的长期目标选择准则。

### [VL-DAC 2508.04280v1](https://arxiv.org/html/2508.04280v1)

PPO 式3–6、Q1–4、Limitations：actor 与独立 value head 共用主干，但 value 梯度在主干处停止。critic 每环境步一次，同一步 GAE 给本步解析前生成序列的 token，各自 clip 后按步取 token 均值；不是每 token 都转移环境。四 seed 的 Q1 依次加 KL/warm-up/stop-gradient，不能当多项单 seed 迁移的重复。7B、50k 环境步、单 H100-80GB 约 20 GPU-hours；稀疏/长记忆失效及模拟器迁移限制仍在。

Books：整合：`TRAIN-PPO` [Ch32 环境步与 token 更新](../../../../books/part-04-training-system/32-ppo.md#时间单位终止边界与代理目标)已落盘。优势消费范围与逐 token clipping 后的归约分母均为解析前完整生成序列，非作者已[定点复验](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立-post-二次定点复验--ch32-vl-dac)。原公式与相邻论点未改。

### [GM-PRM 2508.04088v1](https://arxiv.org/html/2508.04088v1)

§3.2–3.3、§4/T1–2：GPT-4o 的意图、图像对齐、逻辑与修订文字用于造监督，MC 与评审一致只作筛选。先生成 N/2，首个判错步用修订和已保留前缀续写；若全部被判对，则从原提示重采，再统一排序。等候选数的 T2 Pass@8 三模型平均差额 +0.9/+1.3/+0.9 点；T1 综合收益不能拆作修订收益，judge、前缀评价与续写不等费，不使评分成为视觉真值。

Books：仅报告：生成式评分器修订后重采的局部收益未隔离。Ch31「把终局反馈分解成过程信用」已有训练评分器、搜索取分及独立终验三分。首个判错处修订/续写是具体搜索策略，Pass@8 小幅差额并未和额外判分、回写、生成费用独立匹配，不增加长期权限规则。

### [Bernoulli-LoRA 2508.03820v1](https://arxiv.org/html/2508.03820v1)

§6.1–6.3/Alg1–2/T2、§7/Thm1、App B–C、§8/App F：Bernoulli 选左右 sketch，求增量再累计到 W；原参数矩阵上的投影分析不是普通 A、B 长期双训收敛。光滑且下有界、期望投影正定及相应步长给取样迭代点的期望全梯度平方界，非末步/全局最优；Gaussian 等向例的投影均值尺度是 r/n。变体另有随机估计/压缩条件，非同一保证。作者回归/MNIST 不验 Transformer 或净通信、GPU 端到端，完整梯度/投影求解和刷新不能免单。

Books：仅报告：随机 sketch 更新原权重；理论限光滑和期望覆盖，小模型实验不足以替换 Ch30 LoRA 主线。Ch30「低秩更新与轮流更新原参数层是不同的预算分支」已分独立 adapter 和更新基座的路线。这里每步选左右 sketch、把增量合回 W；期望投影覆盖、光滑等条件约束采样点的期望梯度平方，不等固定 LoRA 因子收敛，更不给 Transformer 或端到端资源结论。

### [TC-LoRA 2508.03999v1](https://arxiv.org/html/2508.03999v1)

§3.2–3.3/Eq7–8、§4/T1：按 instruction embedding 分簇后独立训练，CP 共享内外积基、只归约任务坐标，不是 checkpoint 间架构对齐。Mistral 表内 C-LoRA 64.9、TC-LoRA 65.0，资源/秩和契合人口改变；还付文本编码、簇训练、张量拟合和独立任务回归，不能把总收益归分解。

Books：仅报告：同基座任务聚类贡献与 CP 增益分别保留，未形成新增合并规则。

### [S²Q-VDiT 2508.04016v1](https://arxiv.org/html/2508.04016v1)

§3.2–3.3/Eq3–9、§4/T1–2/F6、App B/J：候选样本上的扩散信息量与局部量化敏感代理分别归一、乘积排序；重构再按注意力信号选 token。CogVideoX W4A6/W4A4 对照与 2B W4A4 的三 seed 表表明降低部分波动；全 4 bit 仍有损，覆盖受 pool/尺度影响，重构稀疏不证明部署 attention 稀疏或有对应 native kernel。只取 CogVideoX 结果，不请求混元来源。

Books：仅报告：CogVideoX 双代理与重构 token 子集是已知校准分责的局部配方。Ch49 多去噪时刻校准与「校准人口与重构目标不能互相代替」已分时步、统计及重构消费者。候选池上归一后的双代理与注意力 token 子集是 CogVideoX 的取样/重构方案，不作为新规则或部署稀疏。2B W4A4 Dynamic Degree 36.11 对 FP 50.00；5B W4A6 单 A800/B1 为 203.2s 对 PTQ4DiT 203.1s，未测得对应净加速。

### [IDCNet 2508.04147v1](https://arxiv.org/html/2508.04147v1)

§3.1–3.3/Eq8–10、§4/T1–3：RealEstate10K/DL3DV 处理成相机/深度监督，RGB/深度共去噪再分开解码；逐层 cross-attention 读相机射线。消融对比一步训练与只首层注入；Tanks-and-Temples 的位姿并非全胜，作者生成/重投影不足以证明无绝对尺度误差。标定、伪标签、两阶段训练和独立重建都计费。

Books：已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 几何共同生成](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学)。正文已分几何通道共同去噪的一致性与外部校准／真尺度；拟合自产几何不能作独立参照。T2 Tanks-and-Temples 的 LPIPS 0.358 与估计平移误差 0.191（Seva 为 0.092）是两轴，不是等协议的独立真实尺度增量。

### [ICM-Fusion 2508.04153v1](https://arxiv.org/html/2508.04153v1)

Methodology Eq1–5、Experiments T1–6：task vector 是末层 token 激活差，不是参数 delta；VAE 编码扁平 LoRA，任务向量约束重建，元训练改变融合器。Florence-2、LLaVA、Llama 各自的实验不是三者互并；长尾检测 0% 近零，加 10% 数据与训练共同变化。须付专家 LoRA、任务前向、VAE 与元适配，不能宣称 zero-shot 治好长尾。

Books：仅报告：各表独立基座，不能把重新训练的 VAE 当免费或跨架构合并。

### [KVSink 2508.04257v1](https://arxiv.org/html/2508.04257v1)

§3–5、App D/F/G：激活异常出现层和通道预选，Prefill 做一次 top-k，据此保存对应 K/V 高精度，避开读 FlashAttention 中间分。对照固定保前 N 同预算、RTN 组 128，主要是 WikiText2/C4 PPL 和有限 Prefill/缓存开销；未证明输出新增 sink 都覆盖或真实生产 SLO。T2 同离群比例内有改善，但 LLaMA2-13B C4 6.28 对更高离群预算 6.24 不是全胜。CS New #295 证明本窗 v1 公告；[独立 COLM 日期回执](../_sources/daily-20250808/REVIEW_MENCIUS.md#kvsink-来源复核--colm-批次先后)区分窗前录用名单与窗后会议正文批次。

Books：已有覆盖：`INFER-KV-CACHE` [Ch45 量化误差与精度例外](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion)。Ch45 已有统一低精度与选定高精度例外、敏感度探针、双路径成本及实际精度预算。Prefill 异常通道只是一种定位 selector，不能把选中的固定位置、阈值或数量写成模型通用常量；不扩为 decode 或服务保证。

### [Dialogue Response Prefetch 2508.04403v1](https://arxiv.org/html/2508.04403v1)

§3–5/T1–3：英日分测，阈值以预测完整话与完整输入预测的 SBERT 相似拟标签，比较 literal；SpokenWOZ 高阈值也有 400ms 以上预测提前量，失取/误取并存。人工只看对话自然性比较，不核最终事实/任务结果；表的 P-Gain 非排队、抢占、取消、TTFT 的线上净测量。 [v2 局部勘误](https://arxiv.org/html/2508.04403v2)把英文人评 9 人改为 5 人（日文仍 3），T3 与对应均值未改。v2 在 2026-01-13 UTC 提交，不作本窗事件；不采用 v1 的英文人数或未一致的阈值解释。

Books：仅报告：成功预取的探针提前量不是线上端到端收益，不改 Ch56 准入。Ch56 已让外部状态定期限，并从交付和重试等成本倒推准入。T2 SpokenWOZ `T=.95` 的 419.20ms 是成功预取时相对 EOS 的预测提前量，失取／误取不纳入同一提前量分母；无含排队、取消、资源浪费、最终质量的线上净 SLO 对照。

### [Deformable ITSA 2508.04422v1](https://arxiv.org/html/2508.04422v1)

§3–4/T1–6：DeMT 的 task features 用 query 依内容采各任务的少量空间位置，未删去整个任务。RTX A3000 6GB/HRNet18/NYUD-v2 的 attention 模块 10.72s→1.34s，不是整网每请求延迟；PASCAL-Context 小骨干的 human-parts 项有反侧，梯度缩放/金字塔也改结果。

Books：已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 稀疏连接与内容路由](../../../../books/part-02-model/14-self-attention.md#稀疏连接可以跨层补全可达性但不能免费替代内容路由)。

### [Small transformer task switching 2508.04461v1](https://arxiv.org/html/2508.04461v1)

§3–6/F1/T1：IARC 中控制符在序列中改变输出规则；逐位置矩阵的 Cisformer、共享普通 Transformer 和 expressive attention 分别比较。窗口 24、one-hot 和固定训练设置只在构造人口给局部差异，Cisformer 约 1.3M、常规约 240K，不能将全部对比归结于 attention，未验长度外推/资源净值。

Books：仅报告：固定 24 位置/合成程序不支持修改一般序列归纳偏置。

### [4DVD 2508.04467v1](https://arxiv.org/html/2508.04467v1)

§3.2–3.5、§5/T1/T3、§6：SV4D 派生密集布局后通过结构分支输入细化器，单目原片是独立外观条件。T3 stage1→full LPIPS 0.147→0.133；替换 T2I 分支还反退，难几何/复杂动作有界，分开瓦解外观和结构不证明恢复真实表面或计算等量，仍付两批生成和 4D 重建。

Books：已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 几何与生成消费者](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学)。

### [FrEVL 2508.04469v1](https://arxiv.org/html/2508.04469v1)

§3.2–3.3、§4/T1–2：冻结 CLIP 表示接可训练融合。V100/B32 的同表是 FrEVL-B 512、OFA 203、BLIP-2 892 FPS；正文另称 BLIP 172 FPS 及 2.3 倍，不能与同表对象混用，且 512/172 并非 2.3。不采该倍率或边缘外推。COCO/VQA 指标也并非等质；冻结已丢的 OCR/计数/空间信息不能靠融合保证恢复，未见新输入不能免 encoder。

Books：已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 消费者适配](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么)。

### [MASA 2508.04581v1](https://arxiv.org/html/2508.04581v1)

Matrix PCA/Grouping/Local Refinement、Experiments/T1–2/T6–7：权重可以逐 Q/K/V/O 类在组内共享 atom，系数随层不同；pretrained 路径另需激活分组/加权残差。small 从头训局部可胜但 Llama3.2-1B 原 WikiText PPL 11.56、T6 三组压缩 12.55，组/字典增大非单调。attention 参数压缩不等整模型比例，预物化可能恢复原驻留，运行重构和质量回归未证净时延。

Books：仅报告：跨层投影字典是共享基与独立系数的有限实例，不共享激活、KV 或 attention 结果。Ch30「共享哪些方向，哪些系数保持独立」已给多个投影共基、各自系数以及表达和物化代价；MASA 重构整份层投影，不是同一 LoRA 残差算法。Ch14「Q、K、V 的角色与 shape」仍负责逐层实际投影与内容路由，权重字典不产生共享激活/KV。预物化与在线重构成本未形成独立净收益准则。

### [MagicGUI 2508.03700v1](https://arxiv.org/html/2508.03700v1)

§3.1–3.2、§5/T3–5、App A/F6：Qwen-VL CPT 解冻视觉编码器，统一表示后区分低级动作与高层导航；后续 RFT、annealing 和数据规模都可影响结果。App A 的 30k 包含中层和状态转换动作，不是 30k 同质点击；无动作监督组改变数据，同总量的带解释组另加 DF-GRPO，不给解释单因果。点落框与任务成功分计。T3 报 bf16 与不同阶段 GPU/批量，不能把完整成本算成等额更优。

Books：仅报告：分阶段训练是平台样例，未证明动作语义或跨应用安全。

### [WiNELL 2508.03728v1](https://arxiv.org/html/2508.03728v1)

§3.1–3.3、§4、§5 和 App C：Navigator 按 section criteria 探索，聚合判 ignore/add/replace 后由历史编辑训练的 8B 编辑器提出 diff。人类历史编辑是代理，T2 硬/软覆盖 15.4/34.4、一次搜索 9.5/21.5、已知人类来源的 oracle 30.6/62.2；正文把本法 soft 写作 33.2（T2 是本法章节准确率），oracle 章节准确率正文 43.7 而 T2 为 41.4，冲突项不用作强归因，人工池 5 位编辑，不能从覆盖推知已可自动发布。来源可用时点、候选搜索、逐段重写、人审和维护均计费。

Books：仅报告：逐节规则影响搜索与拟议 diff，未证明独立发布质量或通用控制机制。Ch81「在搜索候选之前，先把问题编译成可执行 contract」已有搜索前约束，「从‘对象已保存’到‘状态已激活’」已有独立提交。逐节准则驱动 Navigator 续查和生成 diff 是编辑工作负载实例；历史覆盖不等实质改进、来源资格或发布。

### [Latent Knowledge Scalpel 2508.03741v1](https://arxiv.org/html/2508.03741v1)

§3.1–3.3/Eq2、§4、§6/App C/T5：构造替代事实和未改事实的训练对，超网输出实体层位替换，范围指示器判适用。Counterfact 的 1000 编辑局部结果 Llama-2-7B reliability 100、related locality 80.5，Mistral-7B 97.1/73.6；命中不等监督事实真实、任意表达可触发或旧行为不变，实体识别另有成本，训练前生成候选和超网也另计。

Books：整合：`TRAIN-SFT` [Ch29 请求内激活替代](../../../../books/part-04-training-system/29-sft.md#从低-loss-到知识编辑先拆开读取与写入)。[LKS 独立 POST](../_sources/daily-20250808/BOOKS_POST_LKS_20261123.md)实际读回了新增段和直接两侧的参数编辑。深入只限实体命中后在所选层临时替代激活、未命中或停用走原路径；没有把按请求选层后仍更新权重的相邻分支当同一机制。保 T5 相关事实保持反侧，不承诺永久更新、行为完全不变或事实验证，不改评分。

### [Galaxy 2508.03991v1](https://arxiv.org/html/2508.03991v1)

Methodology 的 Cognition Forest/KoRa/Kernel 与 Experiments/T1–2：本地控制状态、云端动作链，以及缺字段求确认；M3 Max 本地 14B、云侧 GPT-4o-mini，去掉整个 Kernel，特定测试偏好保持 11.0%→94.0%、泄露 50.5%→18.5%，不能归因一个 gate 或保证零泄露。没有独立生产保留/遗忘生命周期、实际授权侧验，额外本地推理/检索/评审须计费。

Books：已有覆盖：`AGENT-MEMORY` [Ch77 评分、路由和写权限](../../../../books/part-07-agent/77-memory.md#memory-的评分模态路由与写权限必须分离)。

### [RecAgent 2508.04025v1](https://arxiv.org/html/2508.04025v1)

Method Eq3–6、Experiments/T1–5：关键词、语义、LLM 路径取并集供决策；单路径有漏召。Interaction Agent 是成功动作后的用户反馈，即使问询有帮助也不能认证首次动作前授权。Android 系列端到端任务与 Mind2Web 单步、人类/不同输入代理分别计；消融把筛选和重访分开，不由候选少或 action success 证明全局安全/实际全费改善。

Books：已有覆盖：`AGENT-TOOL-CALLING` [Ch78 执行后反馈仅影响下一次](../../../../books/part-07-agent/78-tool-calling.md#执行后行为只能更新下一次-intent-gate)。

### [O-Bench 2508.04059v1](https://arxiv.org/html/2508.04059v1)

Benchmark Construction/F3–4、Experiments/T1–2：SA-1B 可见原对象与独立合成遮挡层，1365 图/4588 问、五任务和三档遮挡；22 模型，三人各做 500 道非重叠题，不折算同题共识。最优模型 O-Score 仍落后该人类流程 27.4 点，开放真实遮挡不等单合成层；T2 Gemini-2.5-Flash 思考关／开 54.5／59.6，不称思考无效或规模单因子。

Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 生成条件、被测呈现与人群](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则)。正文的「程序化出题还可以把可解性、可见性与参照人群的难度分成三个消费者」已分几何 scene manifest、renderer 所见与参照人群；原几何唯一不等遮挡后可辨。本稿的三个遮挡能力分项是现成规则的实例。

### [AgREE 2508.04118v1](https://arxiv.org/html/2508.04118v1)

Methodology、Experiments/T1–5：先给已有描述，遇证据不足在固定文档与网页检索间继续；以 Wikidata inception 2025-01-01 至 05-01 构造新实体。T5 同骨干新集 Hits@1 45.2 vs ReAct 30.2；ReAct 只交一答，不用 Hits@10 当同 K 对照；inception 晚不认证所有先验描述/前身别名不存在，动态索引、工具次数和候选规模未统一总费。

Books：仅报告：inception 定义新实体样本，不认证快照隔离或同预算新知识增量。Ch76「Temporal Retrieval 要在 Admission 前验证事实有效期」已有生效、获取及语料版本分责。现有新实体测试不足以控制别名、前身、快照和工具预算；留作有日期的人口划分，不新提 admission 规则。

### [Chain of Questions 2508.04350v1](https://arxiv.org/html/2508.04350v1)

§3–5/T3–4：把 text prompt 变成 modality-specific questions，工具输出原则上进最终 context；实测从组合数据标注问不问、模态匹配，FLAN-T5-XL 76.2% match、80.0% asked，二者非同指标，7B LLaMA 43.9% match。跨架构、训练及数据来源共变；表不能支持实时传感质量、资源或等预算端到端正确性。

Books：仅报告：未证真实按需取证、下游正确或节省总资源。

### [VITAL 2508.04416v1](https://arxiv.org/html/2508.04416v1)

§3.1–3.3、§4/T1–6、App F：初次视频后可选 clip 工具，再读区间返回，难度平衡和工具阶段各有训练对照。Qwen2.5-VL-7B 的 LongVideo-Reason 79.3 vs 所列最佳开源 67.9 不代表等帧/等预算；工具、多个训练阶段、采样及推理上下文同时付费，音频和空间定位不在当前工具范围。

Books：已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 视觉工具段的整段覆盖与局部重读。

### [TRAIL 2508.04474v1](https://arxiv.org/html/2508.04474v1)

Methodology/Alg1、Experiment Setup/Result、Discussion：Truth KG 与自产 triple 区分标记，检索遇断点生成并由另一读数决定 prune/refine；JudgeLLM 0–100 不是独立真值，原 KG 仍不完备。评测只取既定领域问答的聚合与检索反侧，不读领域题目或操作内容；下游分不能证明单条事实正确、独立时变验证或持续库授权。建图、候选生成、自检及多跳成本另算。

Books：已有覆盖：`AGENT-MEMORY` [Ch77 持久状态操作](../../../../books/part-07-agent/77-memory.md#persistent-memory-需要显式状态操作而不只是-record)。

### [TURA 2508.04604v1](https://arxiv.org/html/2508.04604v1)

§4.1–4.3、§5/T1/T5–7：拆意图检索服务，复杂问才生成带依赖的 DAG；最后由蒸馏小模型调工具。MCP-Bench 是匿名生产 logs 的人工标注样本，作者答准 87.5 vs RAG 65.3；44.2% 延迟仅可并行复杂子集，P80/step 不是端到端 SLO，语义入图不认证真实依赖、授权或当前库存。MCP 技术依赖并非协议版本事件。

Books：已有覆盖：`AGENT-WORKFLOW` [Ch81 工具空间与执行中间态](../../../../books/part-07-agent/81-workflow.md#toolspace-变大后schema-与执行中间态不应都塞回-prompt)。

### [P-Aligner 2508.04626v1](https://arxiv.org/html/2508.04626v1)

§4.1–4.2、§5/T2、App B：按原则改写每个候选节点，搜索评分后制备训练对；薄重写器上线在后端推理前。对 vanilla/BPO 在 GPT-4-turbo、Gemma 等以裁判胜率变化报结果，ArenaHard 增益较少，prompt 质量和下游模型共变。没有独立逐条原意/约束保持验收，搜索/评分/训练及在线前置调用都应计费。

Books：仅报告：改善 judge 胜率未证改写保持用户需求或减少总费用。

### [IFDecorator 2508.04632v1](https://arxiv.org/html/2508.04632v1)

IntentCheck、Experiments/T1–2：格式/长度脚本和模型准则不能替代内容是否满足任务；另行设计构念诊断，不复用具体触发例。T1 同源 32B IFEval 79.48→87.43、FollowBench HSR 62.61→66.76，另一通用读数 75.32→75.28；难样本筛选、非指令过滤和训练器同时变化，不独归一个 verifier；自训练一致会共偏，诊断不是自然流量率。

Books：已有覆盖：`TRAIN-GRPO` [Ch33 可验证过程监督](../../../../books/part-04-training-system/33-grpo.md#verifiable-process-supervision-要验证-claim不是奖励更长-trace)。正文已将可验 claim、格式捷径和最终结果分开，覆盖不足时回退独立 trace audit／人工。仅保防御性分验，不采具体触发、绕过或攻击复现。

### [EncQA 2508.04650v1](https://arxiv.org/html/2508.04650v1)

§4–7/T4：§1/§4.1 为 2,076 图、2,250 题，但摘要称 2,076 QA 对，不混计，由生成属性把颜色/长度/位置/面积等与任务交叉；相对简图也会有错，例如 retrieve value 的定量颜色切片多模型仅 0–0.16，而 nominal color 为 0.56–0.96（T4 同列五模型）。先按格平均；ChartGemma 有额外 LLM 等价裁判，不能直接把评分器不同等同模型性差异。真实组合图和视觉冗余线索未覆盖。

Books：仅报告：编码×任务切片有用，缺同数值配对渲染与统一评分，不升为新协议。Ch66「平均值、切片与不确定性」及 artifact 渲染段已有分项和 scorer 身份。当前没有可采的同数值配对编码与共享判分，不能把格内差异归给编码或外推认知排序。

### [ANPrompt 2508.04677v1](https://arxiv.org/html/2508.04677v1)

Methodology 的 ANPrompt Framework/WALoss、Experiments/T1–4：同类描述轻改后混合 embedding，约束对齐并注入可学 prompt；消融 HM 80.91→81.70，跨域表均值 67.14 vs CoPrompt 67.00 但 ImageNet/SUN397 等反侧。训练接触指令扰动不等真实噪声保持语义，所有类描述生成/冻结前向/训练和独立跨域评测须计入，不称普遍抗噪。

Books：仅报告：训练提示族与扰动分布边界，未证一般抗噪机制。

### [Hop, Skip, and Overthink 2508.04699v1](https://arxiv.org/html/2508.04699v1)

§3–6/F3/F6/F13：以指定支持文档/跳为标注协议，人工迭代修 taxonomy，再用两段辅助自动化。跳数/覆盖/冗余可能重叠；Fig.5 左侧特定 8B 模型完整链由 2-hop 53% 到 4-hop 9%，不是终答准确率或 hop 数的因果，MuSiQue 单题人工约四分钟，脚本和 judge 不能认证内部推理、跨题型或反事实必需性。

Books：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 证据链与答案](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evidence-trail-与最终答案必须分别验收)。正文已分证据是否支持、需要支持的声明是否覆盖、最终是否答对，并保集合联合支持；Ch76 另分整组可答和每份证据是否必要。原 hop 标注不认证反事实必要性或内部过程。

### [SEAgent 2508.04700v1](https://arxiv.org/html/2508.04700v1)

§3.1–3.3、§4/T2–4、App F/T7：先在各软件环境生成/执行课程并由 World State Model 按动作类型评分，再从成功轨迹做 specialist→generalist 蒸馏，同时负反馈不是可复用的成功标签。OSWorld T2 三跑 overall General RL 30.6、专才集合 32.2、专才到通才 34.5；General RL 的 GIMP 39.7 高于专才 38.5。T7 VSCode 权重变化非单调；3.5K 是专才成功轨迹 SFT，随后另做 RL；不能称任意软件可自动无副作用演进。

Books：仅报告：分 App 课程与成功轨迹蒸馏为训练实例，未隔离各阶段及独立部署收益。Ch81「Synthetic Environment 必须先证明可执行，再用于训练」已分环境成立与真实验证；Ch84「Skill Lifecycle 从人工文件演进为受验证的 Policy」另分候选、verifier 和执行许可。专才成功轨迹进入 SFT、失败反馈不能当成功标签，只作有界训练实例，不新增部署契约。

### [AttnTrace 2508.03793v1](https://arxiv.org/html/2508.03793v1)

§3.3–3.4、§4/T1：聚合篇内显著注意力并以不同上下文读数缓解稀释。NQ 受限标签下 Llama3.1-8B 的 precision/recall 0.96/0.96、8.5s，TracLLM 0.89/0.89、144.2s，但较便宜的 DAA 0.87/0.87、0.8s。人工已知标签/模板化工作负载不等真实输入责任或事实真值。额外重读、注意权访问成本及不可见部署层不能省去。仅记定位与评价，不保留构造或样例。

Books：仅报告：注意力排序是非操作诊断读数，不是来源身份或因果归因。Ch75「先保来源身份，再构造消费者视图」已有原输入和派生视图的分责。定点读数能提出排查候选，但模板标签与局部 precision/recall 不能成为真实 provenance、责任或授权证据，不带操作样例。

### [MajorMark 2508.03829v1](https://arxiv.org/html/2508.03829v1)

§3.2–3.3、§4/T1–3：基于多数位区分生成期候选，块式版本改变读出及其开销。作者默认 20 用户，每用户名义 500 tokens；64 位局部 PPL 6.57/6.29 对 RSBH 6.85，长度/质量/bit 恢复及全消息身份分别估计。随机有限用户和逐 bit 不是校准人群误报或签名保证；更长消息和解码遍历仍有成本。只采用生成质量与正确读取的防护边界。

Books：已有覆盖：`PLATFORM-SECURITY` [Ch72 检出与归因的分责](../../../../books/part-06-ai-infrastructure/72-security.md#从统计检出到抗伪归因还缺哪份证据)。

### [MI9 2508.03858v1](https://arxiv.org/html/2508.03858v1)

§3.4、§4/T3、§5、App A.5.1/T11：框架分 telemetry、动态权限、状态机及分级拦截。T3 报的 FPR 用 false alarms / detections claimed，不是以全部实际阴性为分母，且是合成场景日志、LLM 执行规则解析；99.81% 检出不是生产安全证明。闭源可见性、监测成本、高吞吐均未闭合。只核非操作防护和度量。

Books：已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) policy-as-code 与 effect 绑定段。

### [TCSAFormer 2508.04058v1](https://arxiv.org/html/2508.04058v1)

New #181，§3.1.1–3.1.3、Table 3、§5。先以全局语义做 token 裁剪，再按相似性合并余下候选，随后稀疏读取并恢复空间映射；两次有效 token 选择不是同一决策，恢复坐标也不等于无损恢复被删的信息。同一 TCSAFormer 台架，作者声明各压缩方法用相同的压缩 token 数，DynamicViT 为 5.21G FLOPs／DSC 78.55，TCP 为 5.20G／79.31；无压缩为 7.96G／78.82。表的 PITOME 行绝对 FLOPs 与相对变动符号不一致，不用于排名结论。主消融只换该台架的压缩选择；阈值和合并率仍手设，算量不是稀疏 kernel 或服务时间，也无临床结论。[Ch14](../../../../books/part-02-model/14-self-attention.md#视觉候选集合的选择与复用)已经分开候选状态、收益、恢复与真实执行，保留为任务内比较而不写 Books。

### [Negative binomial regression via pretrained Transformer 2508.04111v1](https://arxiv.org/pdf/2508.04111v1)

Cross #552，官方精确 v1、公告日程和同 DOI findable 登记组合均落在 08-07 BJT，见[独立日期证据](../_sources/daily-20250808/REVIEW_MENCIUS.md#分层抽检与须重开项)。论文 Methods、Results / Figs. 1–3：以合成先验训练冻结估计器，接收固定双组样本，前向输出参数。Fig. 1 为各组 3 个观测、10,000 个模拟问题，统一在 Apple M4 Pro CPU 上矢量化。作者的 Transformer 比迭代 MLE 约快 20 倍且参数误差更小，但同题非迭代矩估计约快 1,000 倍于该 MLE，在这套试验中也取得较好的检验校准；样本数改变时并非每个指标都按同一顺序。只核这个先验和任务上的选择反例，不把离线训练成本纳入作者的单次计时，也不把有限比较当临床、基因或其他统计应用的选型指南。[Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#可表达的估计程序还要能被训练选中)已有同信息经典基线、训练选择与独立泛化检查。

### [AR 文献复现管线 2508.04612v1](https://arxiv.org/html/2508.04612v1)

New #472，§3、§4 Tables 1/2 与 §5。先把论文抽出的结构化字段交给检索／摘要，再用选出的设置重跑少量训练例。Table 1 的 50 篇人工标注中，结果字段 F1 为 0.83（P 0.81、R 0.86），超参抽取 F1 为 0.88；不能把两者或引用身份准确率当摘要事实准确。另一个 500 篇消融中，去掉 LLM 摘要让同表的抽取 F1 保持 0.88、台架时间从 20 变 18 分钟，抽取指标本来就不是评价摘要是否有用的尺。§5 的三个小规模运行是作者验证，非额外独立复现；失败样本、抽取段落身份和检查人力也不能由成功示例省掉。[Ch75](../../../../books/part-07-agent/75-context.md#先保来源身份再构造消费者视图)已有证据与派生视图的分责，本项只留一个验证协议实例。

HVT、GanitBench 早公开和 XSpecMesh v2 非实质修订见[原筛出依据](../_sources/daily-20250808/SCREENING.md#局部排除)。GPT-5 只留[逐制品日期及非操作防护边界](../_sources/daily-20250808/SOURCE.md#gpt-5展示日制品正式发布分开)。

## 5. 缺口与下一步

- **本窗无未处理的可执行工作。** 受影响标题层、三项新增证据、Books 与正文不一致均已独立复验。以下是本窗终态保留项：不用于正面证据，不进入 Books，不支撑无遗漏断言。
- **非操作证据隔离：** `03986`、`04097`、`04196`、`04204`、`04276` 只留筛选身份，不进候选、Books 或安全保证。逐项缺少的分母、访问条件、良性对照和可接受的证据见[定点重开表](../_sources/daily-20250808/EVIDENCE_BATCH_05.md#非操作证据隔离)。`04339` 是正式撤回而非访问缺口，见[筛选记录](../_sources/daily-20250808/SCREENING.md#当前事件局部重开)。
- **外部缺口：** [机构逐流停点](../_sources/daily-20250808/SOURCE.md#机构来源)已列日期范围和可接受原件；[整日来源交接](../_sources/daily-20250808/SOURCE.md#整日独立复核来源交接)归并已检查范围和本窗隔离边界。GitHub 批次 403 与 OpenReview 论坛校验后停止；KVSink 的 COLM 批次线索已闭；出现具名、可核窗前同核心正文才重开归属，不再卡技术处置。未恢复的历史目录/制品不支持正面证据、Books 或无遗漏断言；只凭精确制品和授权的可读日期原件定点恢复。混元只在用户解除后重开。
- **非本窗：** GPT-5 官方直播为 08-08 BJT，08-10 报告的 AMA 是另一事件；网页与 API 制品日期疑点定点隔离。DFT `2508.05629v1` 的 arXiv 提交 UTC 已晚于本窗上界，未把搜索结果的 Aug 7 或发现日挪入本窗。HVT、GanitBench 不移动旧日期。

## 6. 复核

复核者：Mencius（非日报作者、非书稿写入者）
结论：通过

[独立 DAY 最终复验](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立-day-最终复验--通过)关闭 §3 数量和 §4 Books 说明；前置回执已逐项核完 51 项证据和 Books、原始来源可用范围、受影响题名与分层排除。日级通过不意味着已恢复历史缺档、解封停查源或替代未来材料所触发的定点复核。

首批准入[回执](../_sources/daily-20250808/CALIBRATION.md#主会话非作者独立首批准入回执)限所列准入、日期和代表性排除。Mencius 的[首六项回执](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立-books-post--2026-11-23-bjt)记下 PRE、实际邻段 POST，以及 CRA、Google、ISEval 三处修订后的复验，六处均通过。表内深入只指各自实际整合的窄命题及关键反侧（冻结重评分、复标边界、留出、提示对照、算术消费者等），不提升评分或扩大原证结论。[训练批次 02](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立证据复核--作者批次-02--2026-11-23-bjt) 10 项有独立原证回执，本作者只重开被影响的证据；原证回执不授 Books 写入。后续[独立书稿 POST](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立-books-post--vl-dac-与-mmgrpo)：mmGRPO 通过；VL-DAC 的 token 范围修正和 loss 分母已获[独立 POST 二次复验](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立-post-二次定点复验--ch32-vl-dac)。[批 03 的 12 项](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立证据复核--作者批次-03--2026-11-23-bjt)和[批 04 的 17 项](../_sources/daily-20250808/REVIEW_MENCIUS.md#独立证据复核--作者批次-04)已有独立原证回执，不等于 Books 或整日通过。 [LKS 独立 POST](../_sources/daily-20250808/BOOKS_POST_LKS_20261123.md)另签 Ch29 实际写入及相邻正文，不签整日。

作者校验：V3 结构、评分和表/证据链接通过；候选、撤回与隔离逐项对账，检查本作者落盘文件的相对链接、章节锚点和外部引用格式。机器校验不替代独立复核。
