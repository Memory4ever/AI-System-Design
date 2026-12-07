# Daily Research — 2025-03-05

**规范：** V3
**窗口：** 2025-03-04 ～ 2025-03-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:12:45+08:00

## 1. 结论

43 个家族已通过当窗独立终验：36 个 arXiv v1、6 个重要修订家族（其中 Google CFA 同含部署披露）、1 个开发版公告。Books 处置为 14 项整合、4 项已有覆盖、25 项仅报告；14 处实际入书段落均已独立回读。外部缺口限 §5 的保留项，未复现实验或宣称无遗漏。

最有代表性的三点：EAGLE-3 把已验证 target 特征与未验证 draft 状态分开，Ch48 已有实质覆盖；PipeOffload 和 PSA 分别表明峰值激活与稀疏读取都不能用一个总比例代替真实驻留；Four Habits 与 VC-PPO 分别诊断初始策略的探索支持和 critic/advantage 消费接口，不把 RL 成败归于算法名称。Ch49 槽位、Ch32 双 GAE、Ch22 Liger 三处窄书稿均已独立写后通过，不等于整日通过。其余见 [Books 交接](../_sources/daily-20250305/BOOKS_HANDOFF.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 Research Index 的历史快照](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/) 原 HTML：03-10 Publication 下一行是 02-27 GPT-4.5 System Card；并核 API/模型变更当期段 | 已检查 | 索引可见夹档内无 03-04 条目，且当期变更清单未识别窗内新机制；不外推未进索引的公告 |
| SRC-ANTHROPIC | [Research 窗前](https://web.archive.org/web/20250303042718id_/https://www.anthropic.com/research)／[窗后](https://web.archive.org/web/20250304235723id_/https://www.anthropic.com/research)实页各 60 条；[News 原响应](https://web.archive.org/web/20250306124831id_/https://www.anthropic.com/news) 99 条，按嵌入 `publishedOn`；[03-07 Engineering 原页](https://web.archive.org/web/20250307015909id_/https://www.anthropic.com/engineering)只核所载三篇 | 已检查 | Series E 融资为北京 03-04 01:00，已见但无技术机制，不入池；限三入口已实取切片，不覆盖其他渠道或未载入分页 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/blog/) 与 [Research](https://research.google/pubs/) 官方域定点；[Research 月档](https://research.google/blog/2025/03/)与 [CFA 原公告](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)同标 03-04；所链白皮书 v2 有当日 arXiv Replacement | 已检查 | 按官方日级日期记录，不编造时分；公告与白皮书修订归一个家族 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 首屏、官方域日期/训练与架构限定查询，核具名发布边界 | 受阻 | 未获得当期完整 Research 历史列表 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 44 条；窗口被 02-25 与 03-06 两个带 +0800 的条目夹住 | 已检查 | 无当窗 feed 条目 |
| SRC-DEEPSEEK | [Research/News](https://deepseek.com/en/news/) 与 [API changelog](https://api-docs.deepseek.com/updates/) 01-20 至 03-24 邻接、官方窗内发布补检 | 已检查 | 无匹配官方新技术公告；不以普通提交代表发布 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog) 当期邻接、[官方组织](https://github.com/MoonshotAI) Moonlight 家族 | 已检查 | 03-03 Muon 不是本窗；所查入口无 03-04 独立机制公告 |
| SRC-TENCENT-HUNYUAN | 继承用户停查，不访问该源 | 受阻 | 不作零命中判断；只有用户解除停查才恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏、发布说明与 [CogView4](https://github.com/zai-org/CogView4#project-updates) 官方具名公告/模型卡 | 受阻 | 历史动态目录未恢复；CogView4 的官方 03-04 日级日期可用，排除因当日披露未给 V4 可迁移的机制或对照，不因缺时分 |
| SRC-BYTEDANCE-SEED | [官方历史分页 offset=200](https://seed.bytedance.com/en/public_papers?order_desc=true&offset=200)已核，确认 [LLaVA-Critic 机构卡](https://seed.bytedance.com/en/public_papers/llava-critic-learning-to-evaluate-multimodal-models)标 03-04；VC-PPO 归并 arXiv 家族 | 受阻 | 卡片可见核心与 2024 v1 同家族，不重计；卡的动态 PDF 及 arXiv v2 提交均不能锁定窗内重大修订正文，隔离该增量线索 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 与同月首发归属线索 | 受阻 | 公开技术档案未跨到本窗；季报只给 4.5/X1 月级，不拿来判日 |
| SRC-XIAOMI-MIMO | [首代项目](https://github.com/XiaomiMiMo/MiMo)与官方 [模型原始记录](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL)（2025-04-29T23:48:55Z 建库）及公司 Q2 说明 | 不适用 | 早于本名录的 MiMo 公开项目；不泛化到小米其他研究 |
| SRC-MINIMAX | [中文技术博客](https://www.minimax.cn/blog) 原 HTML 的 10-27 M2 & Agent 卡片下接 01-15 MiniMax-01；英文博客、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与旧路由 03-01～03-10 CDX 定点核查 | 受阻 | 中文夹窗切片没有 03-04 卡；Agent Tech Blog 重定向现行 Code Research，CDX 无旧页响应。已查中文目录不能替代受阻的历史片段 |
| SRC-ARXIV | [完整 CS 原榜与具名对照](../_sources/daily-20250305/DISCOVERY.md#完整-cs-原榜具名对照)，另保四组主题查询、12 分类有界补检及 cs.LG 原榜 | 已检查 | 1909 是栏目总行数而非审阅数；11 项已独立核，FlashMask v2 从排除改为补证入表，两项早稿首公开仍隔离 |
| SRC-TENSORRT-LLM | [维护者开发版公告 #2851](https://github.com/NVIDIA/TensorRT-LLM/discussions/2851)，原始 UTC `2025-03-04T11:30:44Z`；[#2787 官方 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff) | 已检查 | slot diff 已核；动态 processor 当日实现获取受限，单项保留 |
| SRC-JAX | [0.5.2 官方变更说明](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-2-mar-4-2025)与 [PyPI 原始包时间](https://pypi.org/pypi/jax/0.5.2/json)定点核查 | 已检查 | 排除：包上传为北京时间 03-05，所述补丁只恢复 TPU 监控，不改变训练执行语义 |
| SRC-OPENREVIEW | 定点查 [ToolDial 作者稿](https://openreview.net/notes/edits/attachment?id=ji01LcdlSW&name=pdf)、[All Roads forum](https://openreview.net/forum?id=ZBAIkfrxQ4)、[DCWM](https://openreview.net/pdf?id=lfRYzd8ady) 与 [ReKV](https://openreview.net/pdf?id=8g9fs6mdEG)，不扫会期清单 | 受阻 | 可见 PDF 不等历史日期；forum 验证停止，缺有日期的早期公开原件 |
| 表外：[AAAI 2025](https://aaai.org/wp-content/uploads/2025/02/AIA-Poster-Schedule.pdf#page=2) | 仅核 Online DPO：同题海报列 02-28，[会刊出版方元数据](https://api.crossref.org/works/10.1609/aaai.v39i26.34942)列 04-11 线上出版，不扩查大会其他材料 | 受阻 | 排期和此会刊出版日期不提供会期实际公开的海报或正文 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-03-04) | 仅定位具名线索；原件与窗口以官方记录为准 | 已检查 | 推荐日不是公开日；不具备召回保证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DuoDecoding](https://arxiv.org/html/2503.00784v1) | 2025-03-04 | CPU/GPU 分工、硬件相关草稿预算与多序列候选；2 + 2 + 2 = 6，定点深入跨设备依赖与回退 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#memory-limited-speculation-要联合规划树与驻留状态)，跨设备尾部验证与依赖回退，独立 POST 通过 |
| [Liger](https://arxiv.org/html/2503.01496v1) | 2025-03-04 | 同一预训练 K 投影产生 key 并派生递归门控，兼有窗口；2 + 2 + 2 = 6，具名参数语义纠正定点加深 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#从-dense-checkpoint-迁移到-hybrid-state-model)，独立 POST 通过 |
| [RSQ](https://arxiv.org/html/2503.01820v1) | 2025-03-04 | 以 token 重要度改变校准二阶统计，部署位宽不必改变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49 已覆盖二阶矩重权与旋转联合验收；保同位宽 AR GPTQ 的局部消融 |
| [Four Habits](https://arxiv.org/html/2503.01307v1) | 2025-03-04 | 固定底座的启动对照区分推理行为与答案正确性；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward) 已写初始策略的行为支持，独立实际 POST 通过 |
| [EAGLE-3](https://arxiv.org/html/2503.01840v1) | 2025-03-04 | 去掉 feature prediction，采用多层融合与训练时模拟自产输入；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [Progressive Sparse Attention](https://arxiv.org/html/2503.00392v1) | 2025-03-04 | 按累计注意力权重与读取进度分配预算，不固定 top-k；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-KV-CACHE` Ch45 已有累计质量、未选 KV 驻留和稀疏读/算分责；只留逐块早停的实测边界 |
| [PipeOffload](https://arxiv.org/html/2503.01328v1) | 2025-03-04 | 按生存期和调度选择 offload 子集以削峰；2 + 2 + 2 = 6，定点深入峰值与重叠排程 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)，固定排程下验新峰值和回取，独立 POST 通过 |
| [EliteKV](https://arxiv.org/html/2503.01586v1) | 2025-03-04 | 按头保留 RoPE 频率，再联合低秩表示 K/V；2 + 2 + 2 = 6，定点深入选频、分解与适配条件 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本)，离线选频与其余 K/V 的近似联合表示，独立 POST 通过 |
| [ReMDM](https://arxiv.org/html/2503.00307v1) | 2025-03-04 | 重掩码逆过程保指定边缘并打开重复修订预算；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#self-revision并行位置必须在-commit-前保持可撤销)，受界回掩保持指定边缘，独立 POST 通过 |
| [Large-Scale Data Selection](https://arxiv.org/html/2503.01807v1) | 2025-03-04 | 到百万量级分开检查池大小与选中子集量，修正小池筛选结论；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)，分验候选池与选中量，独立 POST 通过 |
| [VC-PPO](https://arxiv.org/html/2503.01491v1) | 2025-03-04 | critic 预训练和 actor/critic 两个 GAE 消费者分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md#valuereturn-与-advantage)，独立 POST 通过 |
| [Unified Video Action Model](https://arxiv.org/html/2503.00200v1) | 2025-03-04 | 视频/动作联合 latent、分开解码，动作关键路径可跳过视频；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#world-action-model)，共享训练不强迫动作等待视觉头 |
| [STAR-Gen](https://arxiv.org/html/2503.01238v1) | 2025-03-04 | 分开视觉、语义与行为泛化，以实机反证检查平均成功率；3 + 1 + 2 = 6，定点深入扰动分轴与组合反侧 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#可执行评测先暴露控制缺口低延迟生成再缩短缺口)，按实际变化分轴、组合另验，独立 POST 通过 |
| [ToolRet](https://arxiv.org/html/2503.01763v1) | 2025-03-04 | 比较全库检索与预选 oracle 工具集，测下游损失；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`AGENT-TOOL-CALLING` Ch78 已分检索、选择与实参错误；保 oracle/ranked 对照，不另写通用分责 |
| [SEM-CTRL](https://arxiv.org/html/2503.01804v1) | 2025-03-04 | 形式规则进入 token 解码，显示可编码合法性与完成任务分责；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确) |
| [TensorRT-LLM 开发版公告 #2851](https://github.com/NVIDIA/TensorRT-LLM/discussions/2851) | 2025-03-04 | 累计 logprob 槽位具名正确性修复；2 + 2 + 1 = 5；公告另有动态 logits processor 版本事实 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) 仅槽位独立 POST 通过；动态 API 不采用具体实现 |
| [KVCrush](https://arxiv.org/html/2503.00022v1) | 2025-03-04 | 分桶头访问模式，给代表性与重要性不同保留额度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch45 已解释冗余修正/集合选择，本篇保留作有限分桶例，不另写原理 |
| [Efficient Test-Time Scaling via Self-Calibration](https://arxiv.org/html/2503.00031v1) | 2025-03-04 | 把多样本一致性蒸馏为在线预算分配代理；2 + 2 + 2 = 6，定点深入 Books 的监督与读出差额 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) 已写离线监督与单响应置信读出，独立实际 POST 通过 |
| [Adaptive IPI Defense Evaluation](https://arxiv.org/abs/2503.00061v1) | 2025-03-04 | 对固定防守测试的有效性给出受限反证，区分模型判据与 executor 副作用；2 + 2 + 2 = 6，具名安全信号 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66 已覆盖评估人口与失败率分责，保留受限防守反例 |
| [SDRT 家族首版](https://arxiv.org/html/2503.01754v1) | 2025-03-04 | 多查询隐藏状态作为单查询表示的训练监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅有特定 LLaVA/Mistral 证据，未识别可泛化的表示法则 |
| [AlphaGeometry2 v2](https://arxiv.org/html/2502.03544v2) | 2025-03-04 | 重要修订；初始化和拓扑筛选改变图构造资格，相对 [v1](https://arxiv.org/html/2502.03544v1) 不重复评分 | 深入完成 | 仅报告：`AGENT-PLANNING` Ch79 已覆盖构造资格与证明分责；该修订不提供匹配时延对照 |
| [DDO](https://arxiv.org/html/2503.01103v1) | 2025-03-04 | 用目标/固定参考似然比构造判别监督，无需另训判别网络；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 可定位，作者首审，不提新增书稿 |
| [CacheQuant](https://arxiv.org/html/2503.01323v1) | 2025-03-04 | 扩散跨步特征复用与低精度组合时，分别调整复用时间和误差补偿；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 的离散去噪/复用下有限对照，非 LLM KV 部署证据 |
| [WeightedKV](https://arxiv.org/html/2503.01330v1) | 2025-03-04 | 淘汰 key 时将对应历史 value 加权并入相邻近似状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-KV-CACHE` Ch45 已有有损摘要与精确原历史分责，不增加一个淘汰策略例 |
| [AdaptVis](https://arxiv.org/html/2503.01773v1) | 2025-03-04 | 按生成置信代理调整图像注意力集中程度，用干预而非仅相关性做对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23 不增加局部关系模板下的置信阈值配方 |
| [Visual-RFT](https://arxiv.org/html/2503.01785v1) | 2025-03-04 | 视觉分类与定位分别采用可判分的类别/位置反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23 不另写受测任务配方；论文、数据和代码归一个家族 |
| [DiffRhythm](https://arxiv.org/html/2503.01183v1) | 2025-03-04 | 在同一音频 latent 生成声乐与伴奏，用句首时间把歌词映射到去噪条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 不追加特定音频配方；当日报告不计后来开放的长权重 |
| [ST-BoN](https://arxiv.org/html/2503.01422v1) | 2025-03-04 | 在采样分叉后用内部表示的一致性提前终止剩余分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-SAMPLING` Ch20 已有生成、筛选、继续成本的分责；不把前缀一致当验真 |
| [DOVE](https://arxiv.org/html/2503.01622v1) | 2025-03-04 | 在同一题上组合提示变化，分开量化模板波动与题目稳定失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66 不另写一套提示评估治理；保所测选择题范围 |
| [PreSelect](https://arxiv.org/html/2503.00808v1) | 2025-03-04 | 文档的跨模型损失排序与能力排序一致程度成为筛选标签，再由轻量模型扩展；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27 已保任务代理和筛选成本边界，不加特定测验或语料配方 |
| [SampleMix](https://arxiv.org/html/2503.01506v1) | 2025-03-04 | 把质量/多样性变成文档权重，让域份额从全局采样涌现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27 不再写质量和多样性应同时控制的已有原则 |
| [LADDER](https://arxiv.org/html/2503.00735v1) | 2025-03-04 | 按可验成功递归构造课程，另在测试时对单题相关变体更新权重；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`TRAIN-RLHF` Ch31 已讲可验证反馈和探索支持；不另写只在积分题有证的部署配方 |
| [Phantom](https://arxiv.org/html/2503.00779v1) | 2025-03-04 | 以 RGBD 人类演示构造机器人观测/动作对，量化采集规模与动作精度的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26 不增加同原则的受限重定向案例 |
| [U-NIAH](https://arxiv.org/html/2503.00353v1) | 2025-03-04 | 在合成任务下用可控顺序、上下文和低相关填充拆分检索漏召与输出漏证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-RAG` Ch76 不追加依语料拟合的噪声阈值 |
| [Safety Tax](https://arxiv.org/html/2503.00555v1) | 2025-03-04 | 分开测推理与防守指标，并保同模型不同 SFT 配方的反侧；2 + 2 + 2 = 6，具名防守信号 | 深入完成 | 仅报告：`TRAIN-RLHF` Ch31 不把有限 SFT 现象升级为通用安全代价 |
| [Google CFA：Gboard 部署披露](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/) | 2025-03-04 | 同族重要修订 [2404.10764v2](https://arxiv.org/html/2404.10764v2) 与生产披露：客户端在上传前核验账本 attestation 与数据访问策略的公开日志纳入证明；相对 v1 不重复评分 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#weight-streaming-的保密边界在片上明文状态才结束) 仅上传前公开记录检查，第 704 行独立 POST 通过 |
| [CoSMoEs](https://arxiv.org/html/2503.00245v1) | 2025-03-04 | 预训练把相邻 token 的专家更换纳入路由损失，按部署换入成本联合考虑活跃/总参数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#router-连续性必须与-expert-residency-共同设计) 已分开相邻路由约束、批均衡及 serving 驻留 |
| [MorphKV](https://arxiv.org/html/2503.00979v1) | 2025-03-04 | 滚动近期查询的注意力用于远距淘汰，固定总 KV token 容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-KV-CACHE` Ch45 已涵盖有损动态保留，保长输出且基线不等口径的反侧 |
| [DR-RLHF](https://arxiv.org/pdf/2503.00539v1) | 2025-03-04 | 奖励拟合在比较对分布、策略优化在 prompt 分布上分别设 TV 邻域，另给 DPO 的比较对重权；2 + 2 + 2 = 6，定点深入两个分布的差额 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#个性化-agent-rl-必须把通用能力与个人偏好分账) 已写两个分布各自的受限重权，独立实际 POST 通过 |
| [TokenSelect v2](https://arxiv.org/html/2411.02886v2) | 2025-03-04 | 重要修订：补相对 MInference 与 FA2 的 paged prefill 长度交叉实验；相对 [v1](https://arxiv.org/html/2411.02886v1) 不重复评分 | 深入完成 | 仅报告：`INFER-KV-CACHE` Ch45 保具体运行边界，不重写 token-level 选择机制 |
| [RefreshKV v2](https://arxiv.org/html/2411.05787v2) | 2025-03-04 | 重要修订：长输出与有无刷新、是否把全注意力给模型的消融改变证据边界；相对 [v1](https://arxiv.org/html/2411.05787v1) 不重复评分 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从昂贵-oracle-到-learned-eviction-policy)，刷新重选与当前步汇聚分开，独立 POST 通过 |
| [Inference Scaling Laws v3](https://arxiv.org/html/2408.00724v3) | 2025-03-04 | 重要修订：MATH 难度分层收窄 Rebase 相对加权多数投票采样的收益；相对 [v2](https://arxiv.org/html/2408.00724v2) 不重复评分 | 深入完成 | 仅报告：`MODEL-SAMPLING` Ch20 只留该对照，不重写 compute-optimal 推理主张 |
| [FlashMask v2](https://arxiv.org/html/2410.01359v2) | 2025-03-04 | 重要修订：Appendix B 新增推理 forward 的掩码和块尺寸选型对照；相对 [v1](https://arxiv.org/html/2410.01359v1) 不重复评分 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#逻辑-mask-固定后才规划物理执行与构建环境) 已分逻辑 mask 与物理 retile；[补证与不写书处置已独立通过](../_sources/daily-20250305/INDEPENDENT.md#共享章节三处窄写前及-flashmask-v2-回读) |

## 4. 证据与知识整合

定点证据转成采用范围如下。精确位置和实验限制另见 [Wegener 回执](../_sources/daily-20250305/INDEPENDENT.md)，下文不把复核等同于运行复现。

### [DuoDecoding](https://arxiv.org/html/2503.00784v1)
§3.1–3.3/Algs. 1–2 与 §4、Tables 1–3：目标 GPU 验证上一轮未验证尾部时，CPU 沿同一带尾部的输入草拟；验收拒绝旧尾部分歧点时丢弃依赖它的新草稿，不提前提交。只在单 A800、16 核 Xeon、GPU FP16、host Q5_K_M 的协议解释趋势；Table 1 与 §4.2 的 Llama2-7B 倍数不一致，本文不采用具体倍数。TTFT 比传统投机短却仍高于普通 AR；MT-Bench 动态候选不赢固定两条。单轮 profiling 不能消掉生产 copy/并发成本。

### [Liger](https://arxiv.org/html/2503.01496v1)
§3 Eq. 6–10、§4、Tables 2–4/6：`W_K` 继续产生 key，且从该输出无参数派生门控；不另加 gate projection，不是把 K 只复制到某个独立模块。LoRA 是恢复的另一环节。层内混合支付固定窗口（默认 64）KV 和递归状态；保留全注意力层的模型不能沿用混合块的固定状态结论。约 93% 是所测 Llama 评估相对恢复，0.02B token 是迁移训练费用。效率图仅单 A800 80GB、batch 16、1K–32K decode。

### [RSQ](https://arxiv.org/html/2503.01820v1)
§3.3、§4–5、App. C.5：校准特征乘 `r_i` 后，该样本对二阶矩贡献乘 `r_i²`，不是运行时 token mask。三种底座 3-bit QuaRot 对照支持额外重加权；无旋转时最佳强度改变，且相同 4K 校准的 Banking77 反退。它是通用 PTQ 机制，不是 TensorRT-LLM 后端能力或端到端加速。

### [Four Habits](https://arxiv.org/html/2503.01307v1)
§3–4/Figs. 2–6：Qwen/Llama 差异只作动机；固定 Llama3.2-3B/Countdown 的不同示教行为对照才支持初始化解释。含行为的错误解在相关设置也能启动改进，不能推广为正确性无关、四种行为各自必要、长链就是探索。继续预训练中的 OpenWebMath 过滤是另一个干预。

### [EAGLE-3](https://arxiv.org/html/2503.01840v1)
§3.1–3.2/Fig. 6：已验帧从 target 取多层融合，未验 frame 用 drafter 状态与 sampled token embedding；训练步模拟后一分布，去掉 feature loss，不改变 target 验收。§4.2 同模型累加对照与 §4.3 vLLM 非树、链长 2 的吞吐是不同协议；v1 Table 3 batch 56 只 1.01×，不能拼成通用加速。Ch48 已解释上述训练/执行接口。

### [Progressive Sparse Attention](https://arxiv.org/html/2503.00392v1)
§3–5/Figs. 5–6：分块递进并按估算 attention mass 停止，CPU→GPU 重叠及跨层驻留调度另计。A100 40GB/EPYC 7J13/PCIe Gen4；98% 是相对 full-vLLM 的平均任务目标，不是逐请求有界误差。2× 属 LWM-Text-7B 的宽松 SLO，不等所有模型/SLO；被读 KV 不等总驻留 KV。

### [PipeOffload](https://arxiv.org/html/2503.01328v1)
§2–5、Table 1：按不同排程中阶段的 activation lifetime 选择卸载对象，收益取决于它们在真实峰值时是否还占 GPU；F/B 间距、单 copy stream 与 host 内存制约能否隐藏传输。12–19% 属整套 PP 与 interleaved 1F1B + TP8/SP 系统比较，不是同 PP 的单因消融；部分峰值来自调度估算。

### [EliteKV](https://arxiv.org/html/2503.01586v1)
§3–4/Alg. 1/App. B：校准阶段以近似原注意力分数为目标，按头选保留的旋转频率对；非旋转 K 与 V 共用低秩 latent，解码不再恢复整个 K 后重新旋转。75% 是 KV 表示缩减，不是整机 HBM；模型需适配训练，进一步压至 12.5% 状态量还需要更多训练/质量折中。不授无训迁移或其他模型族的 serving SLO。

### [ReMDM](https://arxiv.org/html/2503.00307v1)
§3 Eq. 8–9、§4–5/Table 1：指定真值条件边缘可保持，零 remask 回到 MDLM；不推出有限 denoiser 的真实生成分布等价。OWT 表中 T=128 的 MAUVE 输 FB，T=1024 的生成 PPL 输 DFM；相同步数不等同全墙钟。只采用文本/离散图像，不展开暂缓领域。

### [Large-Scale Data Selection](https://arxiv.org/html/2503.01807v1)
§3–5/Tables 1–3/App. C/E：固定选 10k 比较 200k 与 5.8M 候选池；扩大选中子集的另一实验仅 RDS+ 与随机。LESS 在 5.8M 未跑，不写成实测输给随机；强随机基线、评分费用及分布外 query 应一并报告，平均提升不等各任务稳健。

### [VC-PPO](https://arxiv.org/html/2503.01491v1)
§3、Alg. 1、§4 Tables 1–3：终局回报先训练 critic；actor advantage 与 critic target 用不同 λ。Table 2 同一 AIME/pass@1 协议为 PPO 5.6、移除 decoupled 29.4、完整 41.9；不与其他长度或 pass@32 拼接。增加预训练步数非单调，解释仅限作者所测 Qwen 长 CoT。

### [Unified Video Action Model](https://arxiv.org/html/2503.00200v1)
§III–V、§IX：共享视频–动作 latent 后用分头 diffusion，部署可只调用动作头。UVA-action 消融和跨架构基线不是同一干预；真机每任务 20 例，同色背景有失败。[Ch26 的分头/辅助监督正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已明确动作推理可删除视觉辅助头、仍须核动作回归；不另增实例，不称实时或物理安全。

### [STAR-Gen](https://arxiv.org/html/2503.01238v1)
§IV、§VI-C/D、Fig. 2–3、Table IV：BridgeV2 有 55 变体、13 轴、885 次主要实机评估；390 次设计对照、210 次补充组合试验分别记分，不并为同一模型或协议。视角/外观、指令和所需动作可单独或共同变化；物体位置同时改变图像和动作，不能塞进单一视觉轴。语义轴弱不等于无收益，换骨干同时换了 Llama/Qwen 与型号；边际得分不推未测组合或安全。

### [ToolRet](https://arxiv.org/html/2503.01763v1)
§3–7/Fig. 6：从预标 oracle 集合改为全库检索后的候选集，才能观察工具发现带来的执行上限变化。GPT-3.5/G1 比较是受限 ToolBench pass rate，不是部署效果；遗漏、描述质量、选择和调用分别测，不能从差额唯一归因为召回。

### [SEM-CTRL](https://arxiv.org/html/2503.01804v1)
§3、§5、Table 4：ASG + MCTS 只在 token 与 terminal 映射正确、约束完整、求解器可信且完成解析时支持形式合法性。§3.3 合法循环仍不达目标；对 o1-preview 缺同表 wall time，不由 token 数推净速。Ch20 已有形式、完整和语义分责，非 SGLang 功能。

### [TensorRT-LLM 开发版公告 #2851](https://github.com/NVIDIA/TensorRT-LLM/discussions/2851)
公告 03-04 19:30:44 北京时间；不是稳定发包。新增动态接口、弃用静态接口，不是已移除。[官方 #2787 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff) 中 `bid` 仍索引本轮紧凑工作区，`batchSlots[bid]` 索引持久 beam 的 finished/end ID/cumulative logprob。只支持该 kernel 的身份纠正，未运行回归。#2849 页面未取得、公开 patch 返回 403；不拿后版示例推断当日动态接口签名或 backend 支持。

### [KVCrush](https://arxiv.org/html/2503.00022v1)
官方日榜 Cross [195]。§III–IV/Table III：用头访问模式的二值描述分桶，代表性选择与重要性选择可组合。LongBench 的 KVCrush* 搭配任务上最优基线，不是预先固定独立策略；两种 7B/8B 级模型、2048 slots 和所谓 4× 是该实验缓存口径。page 实验不授生产实现或并发收益。

### [Efficient Test-Time Scaling via Self-Calibration](https://arxiv.org/html/2503.00031v1)
官方日榜 New [4]。为 Ch20 只加深 [§3.1–3.2 的 SSC 式](https://arxiv.org/html/2503.00031v1#S3) 和 §4–5/Tables 1–2：同一模型对给定响应打 Yes 概率，按最终答案分组求和后除以所有候选的置信度之和。蒸馏后从已生成单条响应读出置信，供提前停采样或加权投票，不在每个请求重建离线池。Table 2 的 16 是平均 responses/query，不是请求 cap 或墙钟对照；Qwen ARC_Challenge 的加权 self-consistency 有反退。自一致不授任务真值，采样、校准与在线判断分开计费。

### [Adaptive IPI Defense Evaluation](https://arxiv.org/abs/2503.00061v1)
官方日榜 Cross [198]。仅采 Table 1、结论、§10 的防守侧反证：固定评估通过不能作为所测防护的稳健性保证；白盒、单项防护、首步判据是指定条件，不是组合防御、executor 实际副作用、权限是否阻断或生产失败率。不复现攻击，也不写机制操作链；v2 不在本窗。

### [SDRT 家族首版](https://arxiv.org/html/2503.01754v1)
§3–4/Tables 1–6：用两次多模态查询的表示监督单次查询内部干预，不只是推理多喂 prompt。单 LLaVA-1.6/Mistral-7B 底座、A100；4/8 prompt 不单调，MMMU Art&Design 也可落后原基线。不以新版本标题倒写 v1，也不称普遍延迟收益。

### [AlphaGeometry2 v2](https://arxiv.org/html/2502.03544v2)
官方日榜 Replacement [654]；与 [v1 §3](https://arxiv.org/html/2502.03544v1#S3) 定点对照，新增初始化与拓扑筛选再数值求解。40/44（多进程）与 43/44（作者称序列）一小时是不同协议，自动翻译分母也改变；不作匹配加速消融。打印的等号/非等式冲突不用于重构配方。图构造通过不等独立符号证明，原首发分数不重计。

### [DDO](https://arxiv.org/html/2503.01103v1)
§3 Eq. 9、定理 3.2/3.3、§5：一轮内固定参考生成负样本，训练目标与参考的似然比充当判别器；换参考是下一轮的操作。两向 KL 上界依赖有界对数密度比；加权与缩放会改变最优点，扩散版还用变分近似，因此不授实际训练收敛到数据分布。CIFAR-10 类条件 EDM 在同为 35 NFE 时，作者复测 FID 1.85→1.30；不是跨设置的公布基线 1.79。负样本生成、筛参和多轮训练不免费。

### [CacheQuant](https://arxiv.org/html/2503.01323v1)
§4.2–4.3、§5.4 Table 5：缓存旧去噪特征时，量化误差与跳步误差不独立。ImageNet LDM-4 的 250 denoise steps、W8A8 对照中，直接组合 DeepCache（间隔 20）的 FID 为 15.36，改用 DPS 搜索复用日程后 8.47，再接 EDC 7.21；6.34 是加重建过程的另一行。全精度 DeepCache 8.08 是对照而非所有模型的精度界；不移植为 LLM KV 或通用时延承诺。

### [WeightedKV](https://arxiv.org/html/2503.01330v1)
§III–V、Alg. 1/Table I：比较历史平均注意力，删除低权重 key，并把其 value 与右邻 value 做凸组合，保留邻居 key。局部近似与有限步注意力相似度不保证未来任意 query 精确；作者的 Llama-2-7B 长文本对照用滑窗 PPL、256/1024 cache slots 和固定首尾保留，并非墙钟、真实驻留 bytes 或线上并发。

### [AdaptVis](https://arxiv.org/html/2503.01773v1)
§4–5、App. E.3：可视化只给误分配线索；干预把最后一个输入 token 到图像 tokens 的 logits 放缩，按答案置信代理选集中或放散。问题模板、关系人口和所用阈值影响可比性；VSR 还经过问题改写。生成 logits 不是已校准的几何置信度，不能用注意图或模板内收益代空间定位的通用验收。

### [Visual-RFT](https://arxiv.org/html/2503.01785v1)
§3、§4 Tables 2–3：分类正确性与框 IoU 各自作为可验证信号，输出格式单独约束。四个细粒度分类集的 Qwen2-VL-2B one-shot 汇总是底座 56.0、SFT 51.7、Visual-RFT 80.3；表中 +24.3 相对底座，不相对 SFT，不隔离推理文本或等算力效应。[作者发布日志](https://github.com/Liuziyu77/Visual-RFT#-news)把论文、训练数据、代码共同标在 03-04；只计一个家族，不把仓库建立时间当首公开。

### [DiffRhythm](https://arxiv.org/html/2503.01183v1)
§3.2–3.4、§4–5 Table 2：声乐与伴奏共用音频 latent；以句首标注对齐音素，长器乐段并不要求逐字对齐。RTX 4090 上论文报 285 秒版本 RTF 0.034，SongLM 对照生成 120 秒且 FAD、主观音乐性更好，不是匹配时长的纯架构消融。句首对齐与低 RTF 不保证长曲结构。[作者发布日志](https://github.com/ASLP-lab/DiffRhythm#news-and-updates)本窗只签论文与 demo，285 秒权重另有发布日。

### [ST-BoN](https://arxiv.org/html/2503.01422v1)
§3–4、§6/Figs. 4、8–9：并行候选分叉后，在有界缓冲内按隐藏表示相似性投票，随后只完成一条。§4 的墙钟是 Llama3-8B-Instruct 的 MATH、TheoremQA 原型，分开比较 Full-BoN 带/不带 reward model；§6 的 Qwen2.5-7B 属另一组消融。缩短候选不保证保住迟出现的正确解；序列检查、投票和缓存回收仍需核，不能把动态内存结果当整机 HBM 或 SLO。

### [DOVE](https://arxiv.org/html/2503.01622v1)
§2–5、§9，Figs. 8–9：对同一道选择题联合改变提示维度，按题聚合所采变化，区分对模板敏感与这些变体都答错。五样例相对零样例通常缩窄波动，但 Fig. 8 的数据仍有超过 20 个百分点的范围，Social IQa 等切片作用可很小。多提示不是互相独立的题目，“所有变体都错”只指已测集合，不能外推开放生成或真正能力上限。

### [PreSelect](https://arxiv.org/html/2503.00808v1)
§2.2–2.3 Eq. 1、§3–4 Table 1：在 seed 文档计算参考模型间的字符归一化损失排序，把与下游能力排序的成对一致性当标签，再训 fastText。RefinedWeb 的 1B/30B 对 1B/300B 是选样与 token 预算同时变化；3B/100B 才是另一组定额筛选比较。对参考架构、测验和语域有依赖，排序吻合不是文档的因果训练收益；不将 10 倍 token 差写成包含参考模型打分的端到端加速。

### [SampleMix](https://arxiv.org/html/2503.01506v1)
§2.2–2.4、§3–4 Tables 3–4、Figs. 4–5：分别打质量、多样性分，归一化再按文档加权，抽样次数可重复；不预设固定域权重。SlimPajama 文本对照中，1B 综合指标混合权重优于两端，但纯多样性 47.58 与混合 47.77 接近，LAMBADA 仍非该表最高。摘要倍数缺“更少”，以 Fig. 4/§4.1 的达标训练步数为准，不算离线打分、重复样本或整体墙钟。

### [LADDER](https://arxiv.org/html/2503.00735v1)
§3.1–3.2、§4.1–4.3：对起点做不出的积分题生成较易变体，验证后送入 RL；Llama3.2-3B 固定超参对照中，原小训练集直接 RL 未过 3%，变体训练的终测 82%，既改变难度也改变题量，不是难度的单因素因果证明。逐题 TTRL 对先前未解题约 800 变体、100 更新步，期间任一次验过就算解出，不是固定权重、单次生成或匹配总算力。数值 verifier、题库和组合技巧失败均限定结论；摘要与原文版本有比分差异，不引用 7B 头条结论。

### [Phantom](https://arxiv.org/html/2503.00779v1)
§III、§IV-E Table VI、§V：第三视角 RGBD pinch 示教用手部姿态、修补背景与渲染目标机器人转换为模仿样本；不需要真实机器人示范训练，但仍需目标模型、真机部署与评估。Kinova 同场扫掠中，50 条是每组训练示教数；每组评估各 25 次，使用人类示教的策略成功率为 44%，遥操作组为 52%。300 条人类示教达到 84%，接近但未达到 100 条遥操作示教的 88%，不能据此认为两种示教可互换。遮挡、夹爪和手的接触差异、碰撞与准静态假设不允许泛化到任意动作。

### [U-NIAH](https://arxiv.org/html/2503.00353v1)
§3–5 Tables 2–3：在同一合成问答任务中，以检索候选的相关度正排/反排，并用低相关块填充剩余预算，区分检索未暴露必要证据与生成漏读。增加噪声也增加上下文长度；反排总体可退，但表内有相反单元，不能说顺序普遍最优。阈值由同实验问题拟合，不能变成线上 RAG 决策常数或现实语料性能。

### [Safety Tax](https://arxiv.org/html/2503.00555v1)
§3、§4 Tables 2–3、§5：顺序 SFT 的所测防守分数与推理分数分别量化；某一模型的替代数据配方推理下降较小，同时防守分数改善也较弱，不能用一个配方的折损作为通用常数。训练成本比较仅 s1.1-32B/8×H200，不能预测推理延迟。作者明确没测 RL 式安全对齐；只留防守验证边界，不列刺激构造或执行步骤。

### [Google CFA：Gboard 部署披露](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)
[白皮书 v1 §3.5–3.6、§4.1](https://arxiv.org/html/2404.10764v1#S3)已有按策略发钥、限制重复访问以及限贡献后加噪。新披露不是首用 TEE 或新发明直方图，而是 Gboard 生产管线中设备在上传前核验账本 attestation 与访问策略关联的 Rekor 纳入证明；账本只向设备认可的 TEE 处理步骤发钥，分析人员只收到声称满足 DP 的聚合结果。白皮书 [v2 §3.8](https://arxiv.org/html/2404.10764v2#S3.SS8)补入二进制和策略的签名背书与公开日志；纳入证明不证明代码正确或隐私预算正确，也不证明实际采用多方独立签署。TEE、账本和策略实现仍属信任前提，侧信道仍是原文限制。不把这套已披露的 analytics 当作已部署的联邦训练。

### [CoSMoEs](https://arxiv.org/html/2503.00245v1)
原榜 New [113]。§2.2–2.3 与 §3.4 Table 4：低秩 expert 改权重表示，BlES 用硬替换频率乘相邻可微路由差异来鼓励时序局部性，仍要单独约束负载平衡；不是运行时预取。128 token / 1 token prefill 的服务器对照中，GPU Offl→BlES 为 15.02→23.10 tok/s，同为 5.4 GB 峰值，但未卸载 MoE 为 40.60 tok/s，且局部语言评估有退。不是手机实测；权重分解比较也改变层数、头数，不能把全部节省归给 rank。

### [MorphKV](https://arxiv.org/html/2503.00979v1)
原榜 New [510]。§3 Alg. 1、§4–6 Tables 1–2：合并最近查询的注意力剖面，为已保留远距 token 更新优先级，加保近窗；已淘汰 KV 不从全历史取回，剖面本身也占存储。LongWriter 用 600 个保留 token、近窗 30 和模型裁判；Qwen 的 64.9 低于 SnapKV 68.4。SnapKV 保全部 decode token，并且对照含 MHA/GQA 张量差别；不能把峰值比例全归淘汰，也不授恒定整机内存或无损长对话。

### [DR-RLHF](https://arxiv.org/pdf/2503.00539v1)
原榜 New [272]。v1 §2.1/§3、Algs. 1–2：成对奖励拟合在 prompt–回答对分布上设 TV 邻域，KL 正则的策略优化在 prompt 分布上另设 TV 邻域；各取本阶段的不利重权，不共享集合或权重。Alg. 3 的 DPO 直接重权比较对。§5.1 Table 1 的 RewardBench 奖励模型对照（400K、两 epoch）在 `ρ=0.4` 时平均 71.8→74.7、Chat Hard 45.6→45.0，较大半径不单调；不是策略层消融。§5.2 实测加权 PPO，不继承指定线性奖励、log-linear policy 与批量条件下的 NPG 理论界，也不授任意标签污染或部署稳健保证。

### [TokenSelect v2](https://arxiv.org/html/2411.02886v2)
原榜 Replacement [1560]。与 v1 §5–6/Figs. 7–8 对读：soft vote、查询相似度复用选择索引和分块 attention 已有；v2 App. D Table 6 加入 paged prefill 单 A100/Llama-3-8B 的 MInference 和 FA2 对照。10K TokenSelect 1.290s 输 FA2 0.832s；128K 的 15.920s 胜这两条受测基线，200K 两基线 OOM。加入的是端到端 prefill 的适用交叉点，不是所有长度提速、decode 或部署系统的独立实测，不倒写成新算法。

### [RefreshKV v2](https://arxiv.org/html/2411.05787v2)
原榜 Replacement [1568]。v1 已有 full KV 留存、小集刷新和按 query 相似度改变 stride。v2 §3–5 Tables 2–4 新增长输出任务：Table 2 HTML→TSV 的 Llama-3.1-8B 是 SnapKV 0、QC=5 刷新 17、全文 33；Table 4 另取 0.5K 输出长度组、固定 stride 10，无重选 F1 0、仅全历史评分重选与原刷新同为 16，始终用完整 attention 为 43。0.5K 不是 KV 读集大小。只采这两个实验各自支持的长输出反证与刷新分责，不称所有任务全注意力读出可省；保持完整 KV，A100 decode 不是驻留节省或请求全路径加速。

### [Inference Scaling Laws v3](https://arxiv.org/html/2408.00724v3)
原榜 Replacement [1324]。v2 §4 已有总体 FLOPs/质量对照和 GSM8K 与 MATH 的饱和差异推测；v3 §4.3/Fig. 8 才对同一 MATH 数据集分 1–2 与 3–5 级，并在 Llemma-7B、34B 内分别比较 Rebase 与加权多数投票采样。易题接近，难题上 Rebase 优势较明显。Fig. 8 没有 MCTS，不支持树搜索普遍优于采样，也不证明在线题难可知、PRM 可信或等墙钟收益。

### [FlashMask v2](https://arxiv.org/html/2410.01359v2)
原榜 Replacement [1425]。v1 已有列式稀疏 mask、块跳算与训练／算子实验；原先只比主文，漏了 v2 [Appendix B](https://arxiv.org/html/2410.01359v2#A2) 新增 Tables 10–14，[精确 PDF](https://arxiv.org/pdf/2410.01359v2#page=19) 同。A100-SXM 80GB、BF16、batch 1、FlashInfer 0.1.6，子文档长度按 64 对齐；128K causal document mask 的 forward 是 FlashMask 84.13 ms 对 FlashInfer SparseMask 788.94 ms（Table 10），但同为 128K 的普通双向 document mask 在 `R/C=32` 时反过来为 FlashInfer 131.31 ms 对 FlashMask 172.81 ms（Table 14）。这是掩码形状与块配置影响 forward kernel 选择的对照，不是新算法或端到端、并发和跨掩码加速。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#逻辑-mask-固定后才规划物理执行与构建环境) 已承载同一语义 mask 可有不同物理分块及完整准备成本；作者保该有限反例于日报，不改书。ICLR 同附录暂无可证明更早公开的固定日期，只凭带日同内容早稿重开归属。

## 5. 缺口与下一步

- 本窗终态保留项：ToolDial、All Roads、DCWM 需带历史可见时间的原始作者稿/论坛记录；Context-Enhanced Learning 需能解开原作者日期冲突且绑定同核心的固定稿；Seed LLaVA-Critic 已锁机构卡当日日级日期，只在取得可绑定当日重大增量的正文时重开，旧 v1 不重计。ReKV 需能绑定 ICLR 早期公开时间的原件，Online DPO 需当时实际公开的海报/正文；也可凭本窗可核实质增量重开。无新原件不再访问验证页；七项不用于正面证据、Books 或无遗漏断言。[原件及重开条件](../_sources/daily-20250305/DISCOVERY.md#外部原件缺口)逐项留存。
- NVIDIA #2851 的动态接口只在取得 [当日 #2849 固定版本](https://github.com/NVIDIA/TensorRT-LLM/pull/2849) 或官方同期 API 快照时重开。不影响 #2787 的实证结论。
- 机构历史片段仍有限：FAIR、智谱、百度缺近窗相应公开目录，MiniMax 缺旧 Agent Tech Blog 片段。只有新取得的近窗原页或带日具名原件才重开对应范围；不把定点停查当零命中。
- 混元继承用户停查，只有解除授权才恢复；检索局限不支持无遗漏断言。

## 6. 复核

复核者：Wegener、主协调 Codex、Zeno、Euclid（均非本日报作者；主协调负责整日验收）。

结论：通过

[整日独立终验](../_sources/daily-20250305/INDEPENDENT.md#整日独立终验通过)核到本窗 43 个候选的联合处置、重要修订与分层排除、来源恢复及外部保留边界。沿用逐批证据和 14 处实际书稿回读；FlashMask v2 的重开及「仅报告」已签。V3 校验与语义复核分别记录。
