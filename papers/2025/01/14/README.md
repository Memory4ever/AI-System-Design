# Daily Research — 2025-01-14

**规范：** V3
**窗口：** 2025-01-13 ～ 2025-01-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:24:47+08:00
**补查范围：** 依据已恢复的 arXiv 原榜、具名早稿及表外 HeteroLLM，仅重开受影响的材料；原窗口及原 29 项的日期和处置不变。

## 1. 结论

本窗收录 34 个材料家族，完成 31 项标准审阅、3 项受限深入审阅，未复现作者结果。原 29 项及其日期不变；本次局部补查收录 4 项首次公开、1 项重要修订，另将 2 项同核心早稿后的 arXiv 事件去重。在线视觉的证据可见时点与墙钟服务延迟不是同一问题，整链分数也不能代替逐步检查；分段训练未传原文仍不构成隐私保证。

新增结果中，两种异构部署的边界不同：EPD 分开 Encoder 到 Prefill 的模态 embedding 和 Prefill 到 Decode 的 KV；HeteroLLM 在同一个 Prefill 算子内部按形状拆分静态 NPU 图和 GPU 动态尾段，仍要等待两侧结果可见。只将后一条机制补入 `INFER-TENSORRT-LLM`，不采用性能倍数；安全评价目录修订仅说明所收数据的来源和覆盖，不构成模型安全保证。外部保留项见 §5，本次报告增量的独立复核状态见 §6。

## 2. 来源覆盖

实际主题、检索停止位置与分批筛选见 [当日发现记录](../_sources/daily-20250114/DISCOVERY.md)，可复算字段见 [arXiv 日期记录](../_sources/daily-20250114/ARXIV_DATES.md)。登记时间只能作日期组合的上界，不能当公告的实际发生时刻。机构页面能回溯的范围有不同，不据滚动首页断言全覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 与限定目标日的模型/系统题名检索；当天找回 [Economic Blueprint](https://openai.com/global-affairs/openais-economic-blueprint/)，是政策建议，非机制贡献 | 已检查 | 限当前可恢复原件与日期切片，不称全站历史归档 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与目标日公告查漏；[01-13 ISO/IEC 42001 公告](https://www.anthropic.com/news/anthropic-achieves-iso-42001-certification-for-responsible-ai)承载管理体系认证，不是新模型/系统机制或模型安全性验证 | 已检查 | 无窗内达到准入门槛的技术材料 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)、[Google Research Publications](https://research.google/pubs/)目标日主线查漏；[Google Research 2025 年 1 月博客](https://research.google/blog/2025/01/)可见 01-16、01-22、01-23 三篇 | 受阻 | 仅指定 Google/OpenReview 家族依用户停查；许可内切片已处理，不据当前 Publications 宣称完整历史覆盖 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 与限日 FAIR 发布查漏；官方 [2024-12-12](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/) 和 [2025-02-07](https://ai.meta.com/blog/machine-intelligence-research-new-models) 对应两批开源，均窗外 | 受阻 | 已处理可访问切片；未恢复本窗完整的带日期 FAIR 目录 |
| SRC-QWEN | 官方 Blog [第 4 页](https://qwenlm.github.io/blog/page/4/)末条 Process Supervision 01-14、[第 5 页](https://qwenlm.github.io/blog/page/5/)首条 QVQ 2024-12-25，夹窗止步 | 已检查 | 无；1 月 14 日官方博客是窗外交接 |
| SRC-DEEPSEEK | [官方 API changelog](https://api-docs.deepseek.com/updates/) 的 2024-12-26 V3／2025-01-20 R1 夹窗条目 | 已检查 | 无本窗机制或发布命中 |
| SRC-MOONSHOT | [Kimi 官方 changelog](https://platform.kimi.com/blog/posts/changelog#2025年1月13日)夹在 2024-12-02／2025-02-17；[MoonshotAI 仓库与 Kimi-k1.5](https://github.com/MoonshotAI/Kimi-k1.5)定点交叉，不把后续论文归本窗。01-13 vision preview 是 API 可调用性变更，未披露新模型机制、可比较证据或稳定接口约束 | 已检查 | 保留上线事实，未入选 |
| SRC-TENCENT-HUNYUAN | 用户要求整源停查；未访问，不经镜像恢复 | 受阻 | 用户明确授权后仅重开本源本日 |
| SRC-ZAI | 首查 [官方 Research](https://www.zhipuai.cn/zh/research)，辅以 [发布说明](https://docs.z.ai/release-notes/new-released)、[官方里程碑](https://www.zhipuai.cn/en/about)；GLM-Zero-Preview 标为 2024-12，AutoGLM Rumination 2025-03 | 受阻 | 已处理可访问切片；旧 Research 的日级目录未恢复，月份里程碑不精确到日 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research)、[模型目录](https://seed.bytedance.com/en/seed_model_portfolio)；01-20 实时语音与 01-22 Seed1.5 窗外。抖音内容团队论文/作者工件按家族与 arXiv 合并 | 已检查 | SAIL-VL 早期工件排除于新论文事件，具体见 §4 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[Research](https://ernie.baidu.com/research)、[开源仓库](https://github.com/PaddlePaddle/ERNIE)与[千帆官方 2025 年 1 月更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)。01-13 为 SDK 支持元数据、网页搜索请求与搜索结果字段 | 受阻 | SDK 文档不证明新检索机制、来源权限或运行保证，不入选；未恢复目标日技术博客或研究的带日期全切片 |
| SRC-XIAOMI-MIMO | [MiMo 主页](https://mimo.xiaomi.com/)和[第一代 MiMo-7B 版本史](https://github.com/XiaomiMiMo/MiMo)指向 2025 年 4 月开始的模型家族 | 不适用 | 本窗尚未出现 MiMo 来源，不推断小米其他团队工作 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimax.cn/blog)、[Agent 博客](https://code.minimax.io/docs/techblog)查当日主题和临近基础模型；[MiniMax-01 官方开放](https://www.minimax.io/news/minimax-01-series-2)为 01-15 | 已检查 | 01-15 发布是窗外，不按网页聚合日期前移 |
| SRC-ARXIV | 12 类官方 2025-01 列表以 DOI 本日段做主题查漏，[OAI 01-13 截面](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXiv&set=cs&from=2025-01-13&until=2025-01-13)比较 12 个相关修订；本次只用 [01-13 官方原榜快照](https://web.archive.org/web/20250113120046id_/https://arxiv.org/list/cs/new)定点核 New #4/#16/#23/#297 和 Replacement #386/#390 | 已检查 | 这六处公告日期已恢复；榜单分母不是逐篇筛选范围，不声称全学科召回 |
| SRC-OPENREVIEW | 仅定点核 [Diffusion Samplers 早稿快照](https://web.archive.org/web/20250221034621id_/https://openreview.net/forum?id=1hT2fsHbK9)与其精确旧附件，以及 [TMLR AlgoFormer 原件](https://openreview.net/pdf?id=oYP2Pd5aQt)；均不是用户停查的 ID | 已检查 | 两项同核心早发已去重；不扩大为会议扫描，停查项仍隔离 |
| 表外：[Preprints.org](https://www.preprints.org/manuscript/202501.0901/v1) | 只核 HeteroLLM 具名 v1（DOI `10.20944/preprints202501.0901.v1`），平台明示 `Posted: 13 January 2025`，与后续 arXiv 同家族 | 已检查 | 预印本，未复现；不扩扫站点，不把提交日当首次公开 |
| 补检：[DataCite](https://api.datacite.org/) | 北京时间 01-13 的 `arxiv.content` `registered` 检索，735 条一页仅作本窗上界与有界查漏，不作 735 篇论文待审队列 | 已检查 | 单独不能证明公告或首次公开 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-01-13) | 本日精选页面及具名候选身份；推荐或提交时间不作公告时间 | 已检查 | 不提供全量公告见证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OVO-Bench](https://arxiv.org/html/2501.05510v1) | 2025-01-13 | 流视频问答按可见证据与作答时点拆开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) |
| [A-SRPT](https://arxiv.org/html/2501.05563v1) | 2025-01-13 | 将混合并行作业剩余迭代数和通信放置代价共同用于调度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [EXION](https://arxiv.org/html/2501.05680v1) | 2025-01-13 | 扩散跨步 FFN 复用和步内 attention 稀疏各自裁剪，再以压紧硬件落实；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不改生成目标时预测计算值仍是一层新的近似) |
| [Multiagent Finetuning](https://arxiv.org/html/2501.05707v1) | 2025-01-13 | 用独立训练分支延缓自训练的数据/推理轨迹趋同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限家族和推理样本，未隔离成员数、合成和训练总成本 |
| [HRMCR](https://arxiv.org/html/2501.05712v1) | 2025-01-13 | 程序提供中间解法，诊断整链得分突变是否由局部误差叠加；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只采为小规模韩语任务的局部诊断，不引入普遍 FLOPs 阈值 |
| [SCRIT](https://arxiv.org/html/2501.05727v1) | 2025-01-13 | 参考解协助生成 critique，修正结果作自监督过滤，部署不带参考；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#用真实结果训练-critic-时先对齐标签粒度) |
| [Element-wise Attention](https://arxiv.org/html/2501.05730v1) | 2025-01-13 | 以逐通道距离核的 Taylor 统计代替成对值读取并写成递推；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁) |
| [StarGen](https://arxiv.org/html/2501.05763v1) | 2025-01-13 | 长视角路径以空间 warp 和相邻 clip 重叠双条件衔接视频扩散；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#长视频历史身份连续性与可读范围) |
| [DAS](https://arxiv.org/html/2501.05803v1) | 2025-01-13 | 固定去噪器，按 KL 正则化奖励目标用 SMC 重采样；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [VideoRAG](https://arxiv.org/html/2501.05874v1) | 2025-01-13 | 让视频表征进检索，帧与字幕可分开交给生成端；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#视觉证据也必须有可追踪的-claimevidence-生命周期) |
| [SAIL-VL](https://arxiv.org/html/2501.05952v1) | 2025-01-13 | 披露二语图像重标注供给、预训练 token 扫描及逐阶段 SFT 数据课程；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从可验证样本到课程与覆盖) |
| [Merging Feed-Forward Sublayers](https://arxiv.org/html/2501.06126v1) | 2025-01-13 | 激活匹配重排 FFN 后做跨位置权重绑定，与删层形成对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部可压缩性证据，不给保质量或降 FLOPs 的通则 |
| [LLMQuoter](https://arxiv.org/html/2501.05554v1) | 2025-01-13 | 蒸馏独立摘证模块，在同 reader 比较全上下文与摘引；2 + 1 + 2 = 5 | 标准完成 | 仅报告：HotpotQA 小对照，不改变一般 RAG 接纳规则 |
| [The Impact of Model Scaling on Seen and Unseen Language Performance](https://arxiv.org/pdf/2501.05629v1) | 2025-01-13 | 按语料曝光、任务与示例数拆解多语言 scaling，发现扩大规模不总改善效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型家族，保分层定性诊断，不写跨家族定律 |
| [Cas-SEAT](https://arxiv.org/html/2501.05662v1) | 2025-01-13 | 小 VLM 拆分推理与自评的长提示，并分别制备监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本地数学 VQA 结果无法隔离跨模型泛化与总成本 |
| [Linguistic Entity Masking](https://arxiv.org/html/2501.05700v1) | 2025-01-13 | 低资源跨语持续预训对语言实体仅遮一个子词以保留上下文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语对、词性工具与掩码依赖特定配置 |
| [SEAG](https://arxiv.org/html/2501.05752v1) | 2025-01-13 | 以初始答案熵门控树搜索，对等义动作聚类减少重复展开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：熵与语义近似须校准，不能授权通用策略或真实推理成本倍率 |
| [Migician](https://arxiv.org/html/2501.05767v1) | 2025-01-13 | 按图片身份标注关联及坐标，比较原生多图定位与单图外挂；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多图条件与训练中的局部证据) |
| [STGen](https://arxiv.org/html/2501.05892v1) | 2025-01-13 | 去噪消费平面语义与变形字形两路先验，以免形状与文本一致性互代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在特定视觉文字生成任务上验证的局部干预 |
| [Valley2](https://arxiv.org/html/2501.05901v1) | 2025-01-13 | 多路线视觉编码及局部卷积压缩视觉 token，独立比较模块与训练配方；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模块、骨干、数据与配方共同影响分数；不新增普遍压缩策略 |
| [LLMs Reproduce Stereotypes of Sexual and Gender Minorities](https://arxiv.org/html/2501.05926v1) | 2025-01-13 | 将同一 SCM 构念同时用于闭式探查和开放创意生成，以识别协议差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该英语提示/分组下的测量盲区，不能升级成社会统计结论 |
| [Model Inversion in Split Learning for Personalized LLMs](https://arxiv.org/html/2501.05965v1#S5) | 2025-01-13 | 分段训练的中间状态跨边界仍可能泄漏原输入；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [SkeletonDiffusion](https://arxiv.org/html/2501.06035v1) | 2025-01-13 | 骨架噪声协方差与骨长有效性修正揭示多样性指标可吸收畸变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：骨架数据有限，保留指标反证而非动作安全结论 |
| [IDfree-PL](https://arxiv.org/html/2501.06062v1) | 2025-01-13 | 将固定身份载荷替换为端侧随机用户条件，给出准确性与可关联风险的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：威胁模型与数据有限；不把个性化接口当隐私保证 |
| [Conformalized Distillation for Credal Inference](https://arxiv.org/html/2501.06066v1) | 2025-01-13 | 离线用 teacher/student 分歧校准集合，区分线上可用预测与覆盖对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限分类与匹配分布，覆盖 teacher 不可代替真实标签保证 |
| [Model Alignment Search](https://arxiv.org/html/2501.06164v1) | 2025-01-13 | 表征按可逆映射对齐后做因果替换，检验相关性不能授权变量互换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数值小网络的受限诊断，不写成跨模型语义对齐方案 |
| [VideoAuteur](https://arxiv.org/html/2501.06173v1) | 2025-01-13 | 视频导演交错预测文字与视觉状态，比较特征域与解码消费接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CookGen 内的双阶段结果，不授跨域长程一致性 |
| [LlamaV-o1](https://arxiv.org/html/2501.06186v1) | 2025-01-13 | 技术报告给出分步视觉推理的评价协议、阶段消融及搜索成本表；2 + 2 + 2 = 6 | 标准完成 | 仅报告：过程判分和系统对照有混杂，不做通用推理模型结论 |
| [Video Alchemist](https://arxiv.org/html/2501.06187v1) | 2025-01-13 | 多主体字词与参考图独立绑定，数据扰动揭示复制/身份/动态折中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控主体集的个性化证据，不授普遍身份或生成一致性 |
| [EPD Disaggregation](https://arxiv.org/html/2501.05460v1) | 2025-01-13 | 拆开视觉编码的资源池和模态 embedding 交接，再由 Prefill 产生 KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [RetroRAG](https://arxiv.org/html/2501.05475v1) | 2025-01-13 | 区分原文和派生线索，按新证据重排工作集并重新查询，而不只向前追加推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两套多跳问答的有限对照，未证明来源支持正确性或同调用预算收益 |
| [GLC-Diffusion](https://arxiv.org/html/2501.05484v1) | 2025-01-13 | 将跨长时间范围的稀疏帧去噪与相邻片段去噪在同一轨迹中合并；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#长视频历史身份连续性与可读范围) |
| [SafetyPrompts v2](https://arxiv.org/html/2404.05399v2) | 2025-01-13 | 重要修订：新增数据复用与自然交互来源的覆盖审计，区别目录条目与独立测试证据；[v1 原记录](https://arxiv.org/html/2404.05399v1)，不重复评分 | 深入完成 | 仅报告：公开文本安全数据的受限来源审计，不改变长期评估协议或批准模型安全 |
| [HeteroLLM](https://www.preprints.org/manuscript/202501.0901/v1) | 2025-01-13 | 静态 NPU 图和动态 GPU 尾段分担同一 Prefill 投影；Decode 另按带宽、争用及同步成本切分；2 + 2 + 2 = 6 | 深入完成 | 整合 `INFER-TENSORRT-LLM` [Ch49：异构 Kernel Placement](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置)；只写 Prefill 形状分工 |

## 4. 证据与知识整合

### [OVO-Bench](https://arxiv.org/html/2501.05510v1)

v1 §3.1、§3.3、§4.1/4.4、Fig. 6、§9：644 个视频、2,814 个问答，区分过去回溯、即时感知与等未来证据再答。前瞻评价反复给离线模型截至当前时点的前缀，既扣提前作答，也关心线索出现后的响应；传统强模型在这项前瞻协议中仍失败。线上/离线对比涉及模型和输入协议差异，不能归因给记忆架构，不是墙钟响应测试。Ch66 已分开 causal prefix、历史和实时感知，并要求区分模态时间和服务可用时钟；这里作为早期基准证据保留。

### [A-SRPT](https://arxiv.org/html/2501.05563v1)

v1 §III、IV-B/C、Alg. 1、§V：混合并行图把通信重边优先放同服务器；由预测迭代数和最低可得单步代价构造可抢占的单机 SRPT 代理，实际集群采用非抢占放置，仅在通信代价差大的作业上等待更合适资源。两张 H100 NVL 分成 14 个 MIG vGPU 的单机实验把延后因子置零，异质网络/不同 NIC 带宽的结论来自模拟。定理绑定论文的容量、预测误差等假设，不是线上公平或所有超大模型的 JCT 保证。Ch63 已分别描述并行组拓扑放置和预测工作量下的时间策略；算法参数不写入书。

### [EXION](https://arxiv.org/html/2501.05680v1)

v1 §III–V、Fig. 17、Table I–II：定期全算提供 FFN 参考，近邻扩散步选择性复用；步内按近似 attention score 跳算，再用 ConMerge 压紧不规则输出列。Fig. 17 说明只丢全空列会留下大量列，合并才减少实际列工作；MDM 和 EDGE 各有一项评价指标非微小差距。性能比较是自制周期模拟器＋Ramulator、12-bit INT 矩阵乘与 RTL 功耗估计对 Jetson Orin Nano/RTX 6000 Ada；批大小 1、8，不能当成生产 GPU 实测、无损认证或量化无关。Ch24 已说明近似计算、轨迹漂移和回退；本文专有阵列与倍率留日报。

### [Multiagent Finetuning](https://arxiv.org/html/2501.05707v1)

v1 §2、§3.1–3.3 / Table 1、§4：从同底座起多个独立成员；对话后，每个成员用自己最终答对的训练例继续更新，而非把同一投票结果全集复制给所有成员。三成员两轮 debate，对照含 Majority、Debate、STaR、Majority FT；算术/GSM/MATH 在 GPT-3.5、Phi-3、Mistral、LLaMA-3 的表中有增益，需支付多份生成、标签筛选和更新，不能倒推等总训练/推理成本优势，也不是不依赖真值的自改进。Ch27 已讲多父分歧与数据 lineage、没有承载本论文的成员独立更新策略；该策略尚只是预算未隔离的局部证据，留日报。

### [HRMCR](https://arxiv.org/html/2501.05712v1)

v1 §3–4、Fig. 3：Date 与 Zodiac 各 50 题，规则生成器有可分解参考解；对最终正确与若干独立步骤分别判分。Zodiac 中若干子动作并不在同一训练算量点突然改善，作者据此将整链非线性的一部分解释为错误累积。模型家族、训练预算估算与知识覆盖混杂，judge 判定也不是内部 CoT 真值；只保留这组度量诊断，不将近似临界算量变为普适涌现论点。

### [SCRIT](https://arxiv.org/html/2501.05727v1)

v1 §3–4 / Tables 1–2：同题需有参考正确解与待评解；用对照帮助产生 critique，随后让模型按 critique 修正并用 gold 终答过滤，训好的 Qwen2.5-72B critic 工作时不读参考解。错解人口的 RealCritic 均值改善大于自答人口，个别切片退步；另一套 PRM800K/ProcessBench 用错误定位协议补验，不能由能引导答对推出定位或忠实性已验证。Ch66 已分开 outcome-based 训练反馈和 step 标签的评价责任。

### [Element-wise Attention](https://arxiv.org/html/2501.05730v1)

v1 §3.1–3.4、§4.1–4.3：逐通道距离核不同于全点积 softmax，截断展开用每通道每阶的分子/分母缓存递推；固定阶数时算子状态随宽度和阶数、而非序列增长。质量实验为同骨干替换注意力的时间序列分类和预测；效率在未附加优化的 PyTorch/BERT-base 形状、A800-80GB 条件下测，不等 LLM 的精确检索质量或对 FlashAttention 的吞吐优势。Ch22 已讲线性统计读写与显式历史的取舍；不把这个近似核写成通用替代。

### [StarGen](https://arxiv.org/html/2501.05763v1)

v1 §3 / Fig. 2、§4.2/4.5 / Tables 1–2：选择已生成的邻近视角，对深度与特征做 warp，再用前 clip 的重叠帧编码替换对应条件位置；CogVideoX 在该条件下生成新片段。RealEstate-10K 的稀疏视角插值与 RealEstate-10K/Tanks-and-Temples 的长路径对照支持局部新视角质量；并非所有指标均领先，生成的参考也会积累错误，不能替代真实几何、主动世界动力学或无界一致性。Ch24 已按生成窗口、历史引用与接缝审阅这类条件，不把场景生成扩写到 Ch25 的物理状态。

### [DAS](https://arxiv.org/html/2501.05803v1)

v1 §3.1–3.3 / Eq. 2–3、§4.1 / Fig. 2：目标是对预训练分布按奖励指数重加权（等价 KL 正则化），用有限粒子和 tempering 校正逐步权重、重采样。以 aesthetics/PickScore 为目标时另测 HPSv2/ImageReward 及多样性代理，与 DDPO/AlignProp 和局部 guidance 比较；有限粒子、代理奖励和额外粒子去噪调用不提供精确目标采样或无 reward hacking 的保证。Ch24 已写中途提议＋重采样、终点修正与目标失配，留该材料的实验边界即可。

### [VideoRAG](https://arxiv.org/html/2501.05874v1)

v1 §2、§3.1/3.4、§4 / Tables 1、5：WikiHowQA/HowTo100M 任务上 InternVideo2 用每视频 4 帧构检索向量，LLaVA-Video-7B 用最多 32 帧回答；另用字幕或 Whisper 文本控制输入形态。视频帧版在这个语料和评价下优于文本版，视频＋文本略退于仅视频，oracle 预配视频仍更强。不能把语言重合度或 G-Eval 结果外推为所有画面都应进 context，吞吐/索引成本也未给生产口径。Ch76 已要求视觉原生证据随检索和打包阶段保留定位与 provenance。

### [SAIL-VL](https://arxiv.org/html/2501.05952v1)

v1 §3.1–3.3、Table 1、Figs. 2–3：用少量强 VLM 教师标注训练 captioner，再构建 1 亿中英文图像重述样本；2B 单模型预训练 advance 阶段到 131B tokens，再对不同 checkpoint 作指令调优与评价。按任务与质量的 SFT 课程显示有局部增益，但数据量、语料质量、输出格式和训练过程不能完全拆开；现行后续版本的 655B/8B 不属于本窗。早期 [2025-01-08 作者卡快照](https://huggingface.co/BytedanceDouyinContent/SAIL-VL-2B/blob/ee8d1fb53f298fb08bbdbf0149c882d66ea0ab4e/README.md)已讲课程概念与公布模型榜单，本窗只收论文新增的具体规模和对照，不称模型首发。Ch27 已定义数据供给、课程与覆盖的观察轴，不写新的通用 scaling law。

### [Merging Feed-Forward Sublayers](https://arxiv.org/html/2501.06126v1)

v1 §3–5、Figs. 2–3：用激活匹配作神经元排列对齐，合并 FFN 权重并保留各层对合并模块的调用；在 ViT、GPT-2 与 OPUS-MT 上和未对齐合并、删层及微调基线比较。约三分之一 FFN 权重合并处，三任务分别有约 1 个准确率点、1 PPL、2 BLEU 的损失；对照压缩率不完全重合。减少唯一参数不是减少调用次数，不能用参数量下降发放延迟收益或大模型通用压缩保证。保留报告内的局部历史证据。

### [LLMQuoter](https://arxiv.org/html/2501.05554v1)

v1 §3–5、Tables 3–5：用 teacher 在 HotpotQA 上抽引文训练 3B LoRA quoter；同 reader 读完整正文或引文的 Table 4 显示三种 reader 均有改善。RAFT 表用的是 LLaMA2-7B，不和 Table 4 跨模型直接相减；摘引的上游调用、漏掉关键证据时的风险和对其他长文的迁移未由该实验解决。保留为有限 context 接口案例。

### [The Impact of Model Scaling on Seen and Unseen Language Performance](https://arxiv.org/pdf/2501.05629v1)

v1 §Methods/Results、Table 1：在 XGLM、BLOOM、BLOOMZ 和 204 种语言的分类/翻译里比较零样例与两样例。两样例分类中较大模型的收益比零样例更清楚，翻译未同样受益。所谓“未见”只是未列在公开训练分布，不证明全语料不存在；语料资源量相关也不是性能因果归因。报告保留分层评价结论，不采单一 scaling 曲线。

### [Cas-SEAT](https://arxiv.org/html/2501.05662v1)

v1 §3 / Fig. 2、§4 / Tables 1–4：以较强视觉模型生产/筛选推理和自评，在轻量模型上把长提示拆成级联短任务；与直接 fine-tune、CoT、未级联 SEAT 比较。We-Math 的个别 AL 切片反退，自评受采样和训练数据共同影响，不能从几个集的提升推出同测试时成本或无偏的过程纠错。仅保留小型视觉数学推理场景。

### [Linguistic Entity Masking](https://arxiv.org/html/2501.05700v1)

v1 §3、§6–7：持续预训 XLM-R 时用词性/实体标注选位置，每个实体 span 仅遮一个子词；与 MLM/TLM 等在英/僧伽罗/泰米尔语对的 bitext、平行语料与情感任务比较。§7.1 的对应消融表在 Sinhala–Tamil bitext 中显示遮一 token 优于遮更多；语言工具与上下文/tokenizer 会影响结果，不写一般掩码最优规则。

### [SEAG](https://arxiv.org/html/2501.05752v1)

v1 §4–5 / Tables 1–3、Fig. 5：先从初阶答案分布估不确定性，再在需要时对树的候选步做语义分簇并加权探索；在 GSM8K/ARC、Llama/Mistral 的表内对照计模型调用和 token。语义近似不是可验证同状态，不同任务的熵阈值和非 LLM clustering 账不能从调用数推全链时延；只留局部搜索策略证据。

### [Migician](https://arxiv.org/html/2501.05767v1)

v1 §3–4、§6–7 / Tables 5–6：先做“多图关系整理再逐图框选”的 CoT 对照，再在包含图身份、框、自由描述的 MGrounding 数据上端到端训练。去掉 grounding 子集明显伤 MIG-Bench，但普通多图榜的切片不是同方向，训练人口和任务格式限制归因。Ch23 已明确多图关系与定位需保图身份和区域证据，保留这里的早期对照而不加模型条目。

### [STGen](https://arxiv.org/html/2501.05892v1)

v1 §3 / Fig. 3、§4 / Table 2、§5 / Table 4：将可写平面文本的中间语义用于变形位置，再单独注入目标字形结构。英/中文布局的句准确率、编辑距离与文本图像相似度并列，语义/结构单项消融不同指标并非同向；复用的是特定视觉文本模型及用户位置掩码，不能宣称任意几何字串或部署速度。

### [Valley2](https://arxiv.org/html/2501.05901v1)

v1 §2.2–2.3、§4、§6 / Tables 5、7：ConvAdapter 做局部视觉 token 压缩而不扩大通道，高分辨率分支为极细 OCR 等需求保额外特征；另有 packing 和训练配方变化。电商 caption/VQA 与 OpenCompass 的消融只支持配置内差异，极端细字 OCR 仍可能失败，缺同设置端到端延迟对照；v2 的 01-13 02:34:19Z 为提交，按计划最早 01-14 BJT 才公开，非本窗版本。

### [LLMs Reproduce Stereotypes of Sexual and Gender Minorities](https://arxiv.org/html/2501.05926v1)

v1 §3–6 / Figs. 5–8：对限定英语分组把相同 warmth/competence 构念用于定向评分、词选及开放式写作的词语分析，并以人的问卷作参照。开放生成不是对闭式选择的无损替代，词典、提示、模型倾向和人类抽样都影响读数；这些不是群体特性的结论。只采用评估不能以闭式热度单独保证实际生成行为这一局部诊断。

### [Model Inversion in Split Learning for Personalized LLMs](https://arxiv.org/html/2501.05965v1#S5)

v1 §3.3、§4.1 / Tables 2、5–6、§5。因挑战分段训练的隐私边界，定点深入核威胁假设、对照和防御结论：作者以可观察跨端状态为前提，PersonaChat 与 Wiki 实验使用同域辅助数据，测试只支持指定模型和可见性条件下仍存在泄漏。不要把“未传原文”当作匿名，须将切分后的可见状态纳入接收权限、保留期和独立保密验收。没有更普遍的识别风险概率，也不复现或转述攻击流程。Ch72 的 Training / Evaluation Environment 段已将 split-learning 的 activation、梯度等逐类纳入隐私与效用双验收，不重复写入。

### [SkeletonDiffusion](https://arxiv.org/html/2501.06035v1)

v1 §4–5 / Fig. 7、Table 4：在去噪噪声中编码骨架连接，反侧用不同骨长误差阈值测有效预测，并与各向同性、去除模块的变体比较。AMASS 等协议表明只看 APD 可把关节畸变算进多样性，部分指标的最优配置不一致；只用于说明动作生成的多样性需要几何约束的独立分母，不推物理可执行。

### [IDfree-PL](https://arxiv.org/html/2501.06062v1)

v1 §3–6 / Tables 1–2、4–5：设备端按用户分布取样，不上传固定身份向量，云端使用样本条件化。所试 GPT-2/T5/BART 分类中，加大分布重叠可令作者规定的身份误归增加、准确率略降；中文键盘评估是独立人群。仅支持既定观察能力与分布下的防御折中，不能外推积累会话、其他旁路信息或任意身份追踪，也不等差分隐私。

### [Conformalized Distillation for Credal Inference](https://arxiv.org/html/2501.06066v1)

v1 §III–V / Eq. 8、Figs. 9–12：从离线校准对收集小/大模型预测的散度阈值，线上只跑小模型并据阈值形成可信分布集合。交换性给出的边际覆盖对象是大模型分布；CIFAR-10 与 SNLI 的 ECE、准确率结果不能变成真标签保证、单条请求的条件保证或 generative LLM 置信度标识。仅保留这个口径区分。

### [Model Alignment Search](https://arxiv.org/html/2501.06164v1)

v1 §2–4 / Figs. 3–6：训练可逆线性变换以寻找可交换的子空间，在数值序列的小 GRU 等模型中干预指定变量，和直接线性投影比较。相反方向的交换及辅助 loss 是在已定义任务变量下的压力测试；相关线索、有限变量的交换成功与全网函数等价并不相同。保小任务诊断，不给跨大型模型可交换保证。

### [VideoAuteur](https://arxiv.org/html/2501.06173v1)

v1 §4–5 / Tables 5、8–9：导演在各 clip 间交错输出动作、caption 与视觉条件，视频生成器消费后者；比较 text-only、解码 keyframe 和直接 embedding 输入以及对视觉 latent 的损失。CookGen 的 YouCook2／HowTo100M 分析中，直接 embedding 的 CLIP-T 与 FVD 优于作者 keyframe 对照；两段成本、照顾动作真实性或跨域叙事不是这些指标能代签。

### [LlamaV-o1](https://arxiv.org/html/2501.06186v1)

v1 §3–5 / Tables 1–5：VRC-Bench 把终答和推理步骤判分分列；以分阶段训练、逐步搜索核视觉推理。MMVet 单 A100 GPU-hour 对照还改变骨干与搜索策略；Table 5 标题说明和左下 4-beam 表行的时间不一致，不采用速度倍数。作者[发布日志](https://github.com/mbzuai-oryx/LlamaV-o1#updates)另列代码/模型/数据 01-10、论文 01-13，[01-13 北京时间最早模型卡](https://huggingface.co/omkarthawakar/LlamaV-o1/blob/01a18cbc40d12e121ee25dcb892e2d9e5aee91b9/README.md)也已有概要；本窗只收技术报告给出的具体协议和受限消融，不称权重首发。

### [Video Alchemist](https://arxiv.org/html/2501.06187v1)

v1 §3–4 / Fig. 3、Tables 1、3：在 latent DiT cross-attention 将主体词与引用图配对，训练增强使参考图与生成帧不完全同源表现。MSRVTT-Personalization 中另验主体相似和运动；Table 3 单参考低分辨率消融，不加增强的主体相似略高而动态指标下降。视觉身份与变化性不应合并成一个照片复制目标；不外推多实体任意组合或跨人物身份保证。

### [EPD Disaggregation](https://arxiv.org/html/2501.05460v1)

v1 §§3.2–3.3、4、5.1–5.2 / Fig. 4–5、Table 1：编码完成后异步将模态 embedding 送到 Prefill 的模态缓存；确认交接才回收，Prefill 仍须等本请求所需的视觉块齐备，随后建立供 Decode 使用的层级 KV。对照使用同一 vLLM 引擎上的 P/D 改造与共驻方案；在 8 张 A100、FP16、batch=1 的 MiniCPM-V 2.6/InternVL2-8B/26B 合成多 4K 图请求中，正文支持部分配置下分离可改善 TTFT/SLO，也显示瓶颈可能移到 Prefill 队列。Fig. 4 图注与正文对 IRP 标签及末档图数有不一致，不报其消融幅度或端到端倍率。Ch55 已区分模态 embedding 与层级 KV 的交接及完整排队、链路和资源成本；不因该实验新增普遍拓扑选择。

### [RetroRAG](https://arxiv.org/html/2501.05475v1)

v1 Method 的 Answerer 与 Evidence Collation and Discovery、Experiments / Tables 1–2：固定原始问题；新旧原文候选合并重排，另保留可生成后续查询的派生线索，不能由已有线索重写凭空补入事实；模型判断是否继续搜。GLM4-9B-chat、同一 Wikipedia 检索配置下，HotpotQA 与 2WikiMQA 各取 500 道验证题；移除证据更新或证据评价的消融均有下降，但后者差额很小。没有等总调用/墙钟对照，答案 EM/F1 不验证每条派生线索与原文的引用支持，也不是真实可回滚的执行状态。仅保留有限的迭代取证策略对照。

### [GLC-Diffusion](https://arxiv.org/html/2501.05484v1)

v1 §§3.2–3.4、4.1–4.4、5 / Tables 1–2：在同一次长视频去噪中，用间隔抽帧支路捕获远程结构，与随机平移的重叠局部片段支路合并，另付噪声重初始化和运动梯度修正的成本。固定 49 帧 CogVideoX、单 A800、batch=1，对 3 倍和 6 倍长度用 VBench 五项比较 Direct Sampling、Gen-L、FreeNoise、FreeLong；消融中全局与局部分工对不同指标影响不一，作者也列明剧烈或突变运动仍难对齐。不是质量无损、低延迟或跨底座保证。Ch24 已分开长程可读帧、局部窗口与运动退化的评价，不将特定融合配方变成默认机制。

### [SafetyPrompts v2](https://arxiv.org/html/2404.05399v2)

只审修订增量：相对 [v1](https://arxiv.org/html/2404.05399v1) 的 102 项，v2 将文本目录扩至 144 项、截至 2024-12-17；§3.5 和 Appendix A 把新建、沿用、改造等来源区分开，其中 2024 年子集 59 项有 34 项全部或部分取自既有数据。手写、合成与自然用户交互样本的来源不同，目录增长不能作为独立覆盖增长；该统计没有逐测项估算有效独立样本数。§§4–5 另换了发布和榜单样本（v1 31 份发布/7 个榜单，v2 29/9），不从比例差推整个行业安全改善或恶化。这里只保留防御侧覆盖与来源边界，不传播测试载荷，不把目录认证为生产防护。后续正式 [AAAI DOI](https://doi.org/10.1609/aaai.v39i26.34975) 不改变 01-13 arXiv 修订归属。

### [HeteroLLM](https://www.preprints.org/manuscript/202501.0901/v1)

Preprints v1 §§4.1–4.3、5.1–5.4 / Figs. 10、14–17。Qualcomm Snapdragon 8 Gen 3 上，作者以 W4A16 的 PPL/QNN-NPU 原型比较非对齐长度的 padding、串行 NPU Pipe 和异构路径：可按输入行独立执行的 Prefill 投影可拆出 NPU 已编译块和 GPU 动态尾段，在可重叠时执行，之后仍需按原位置合并并确保可见；共享缓冲区替代对应显式复制，不替代依赖、核提交或同步。Decode 是另一条分支，按内存带宽与争用选择张量切分，在 PPL-OpenCL 和关闭快速同步的对照下观察其收益及同步开销；不能用这一配置推设备普遍排序、输出质量全等或生产 SLO。

针对现有章节的具体缺口补读必要实现和对照，不另改 6 分。Ch49 原来比较的是把整个 kernel 放到某个设备；实写只补同个投影按形状拆分、依次执行静态块与并发动态尾段、合并义务和何时保留原路径。逐段对实际书稿、原文和相邻的 whole-kernel 放置、执行计划预检做了回读，未纳入 Decode 或性能倍率。

## 5. 缺口与下一步

当前无剩余可执行工作。下列为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；有指定原件才定点重开：

- Meta/FAIR、智谱和文心的公开回溯目录存在 01-13 的切片缺口；有可分辨当天的官方研究目录、发布快照或原始具名材料，只补其相应主题，不把部分覆盖当作零结果。

用户停查范围已隔离：腾讯混元整源及 Google/OpenReview `FDruZlKWUb`，没有访问或转从镜像寻找；不支撑候选、Books 或无遗漏判断。只有用户明确恢复授权才定点重开对应来源或条目。

已关闭的日期保留：原榜确认 6 个 arXiv 事件；[AlgoFormer](https://arxiv.org/html/2402.13572v2) 和 [Diffusion Samplers](https://arxiv.org/html/2501.06148v1) 的核心机制与对照已有早发原件，本窗不重复收录。早稿日期与原件对照见[恢复记录](../_sources/daily-20250114/ARXIV_DATES.md#定点恢复原榜与具名原件)；不改变任何其他日报。

窗外交接（不阻塞本窗）：Qwen 的 Process Supervision 官方博客日期为 2025-01-14；MiniMax-01 官方开放为 2025-01-15；这些机构发布的真实日期与 PDF 的提交日期不能合并。Valley2、Migician 的 v2 提交所对应的最早公告已在下一北京时间自然日，不靠提交时间填下一日报的实际公开日。

## 6. 复核

原 29 项复核者：`/root`（独立于报告作者）。原范围结论：通过。

分批核全部 29 个拟入项的日期、准入、必要原证与处置，复核与可见条目对应的来源边界；另核 05495 的局部增量分类、政策、认证和千帆 SDK 文档型排除项，以及具名纠错、修订、安全和早稿信号。更正表格出处、视觉压缩适用边界与训练分支的现有覆盖判断；安全反证仅采分段中间状态的保护条件，核实际 Ch72 正文已承载，不新增机制或写入 Books。没有把历史档案缺口或用户停查计为完整覆盖。分批检查与排除实例见[发现记录](../_sources/daily-20250114/DISCOVERY.md)。

复核者：`/root`（独立于本次补查作者 `/root/jan14_delta`）。
结论：通过

新证据只重开 7 个具名判定，复算 arXiv 三段原榜与 OpenReview 的公开字段，查验新增 5 项的必要原证、日期与处置，另核两个更早来源去重。对比 EPD 的 embedding/KV 交接和 HeteroLLM 的单算子拆分；图表标注有分歧的 EPD 消融没有转写成倍率。SafetyPrompts 只用数据沿用的设计反证，未将两个目录比例作趋势。书稿写入由未编辑 Ch49 的 `/root/jan14_delta` 对读精确原稿和左右段落，确认 NPU 两档依次执行、GPU 尾段重叠与输出可见约束；写后意见已落实。原 29 项及日期未重跑或改动。

机器校验：V3、相对链接、Markdown 与变更空白通过；本次新证据已独立验收，不以旧签字代替。

机器校验：`python3 scripts/validate_research.py --report papers/2025/01/14/README.md` 及 `git diff --check` 通过；34 个候选行各有 1 个证据段，新写未跟踪 Markdown 无行末空白。这些校验不替代语义复核。
