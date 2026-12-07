# Daily Research — 2025-08-29

**规范：** V3
**窗口：** 2025-08-28 ～ 2025-08-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-24T09:15:11+08:00

## 1. 结论

[本地官方 CS 原榜](../_sources/daily-20250829/arxiv-cs-20250828.html)含 426 New、44 Cross、272 Replacement、742 个唯一 ID；这是发现分母，不是逐项审阅数量。[Linnaeus](../_sources/daily-20250829/INDEPENDENT_READBACK_20261124.md)确认 17 个材料家族的身份；A 批通过首批 9 项证据，B 批通过尾批 8 项准入、7 项证据与 1 项 CASC 争议隔离，不采 CASC 正面效果。Books 处置为 6 项已有覆盖、8 项仅报告、1 项证据暂缓、2 项整合至 Ch45/56，并已通过实际写后复核。

首批暴露两个不同的系统成本：HAP 为阶段间专家权重换布局付费，短输入长输出时 TP 常已足够；Spotlight 用紧凑索引减少本轮注意力读取，不等于删除完整 KV 历史。两项都是论文限定条件下的结果，不给生产延迟、吞吐或质量保证。

尾批中，Blockwise SFT 把监督条件对齐到推理可见的前缀与活动块；匹配算量和匹配监督 token 是两类不同对照。CORE 和 CASC 都在 Reader 前改写上下文，但前者直接用 Reader 答题反馈训练压缩器，后者在固定 Reader 的对照里试拆冲突检查，尚不能量化检查的净收益。

## 2. 来源覆盖

具体捕获、分页、正控、下一步见[来源实际停点](../_sources/daily-20250829/SOURCE_RECOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 08-31 实档](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/)与[具名公开日期核对](../_sources/daily-20250829/SOURCE_RECOVERY.md#2026-11-24-有界恢复结果)；精确 URL CDX 8 条，最早回放为 08-29 BJT；历史 API 日志确认 GA 无时区日期 | 受阻 | 直播在 08-29 BJT；正文和独立 API 事件的 BJT 归属未定，隔离不收 |
| SRC-ANTHROPIC | 窗内/窗后 Research 档、[当日 Terms](https://www.anthropic.com/news/updates-to-our-consumer-terms)及 API 正式日志 | 已检查 | 08-27 可见出版字段对应教育使用研究；Terms 是政策，PHP beta 固定 release 均在窗前；不代其它子流 |
| SRC-GOOGLE-AI | DeepMind Research、[DeepMind News 第 6 页](https://deepmind.google/blog/page/6/)、Pubs 08-20 与 09-01 各首 15 卡及[具名正文反查](../_sources/daily-20250829/SOURCE_RECOVERY.md#2026-11-24-有界恢复结果) | 受阻 | 08-28 Gemini Live 上架不是正文首发；Pubs 无目标日完整切片，Sensible Agent 无可定本窗的正文日期 |
| SRC-META-AI | [工程前后档、Meta AI Blog 后档与 FAIR 历史定位](../_sources/daily-20250829/SOURCE_RECOVERY.md) | 受阻 | 工程与 Blog 可见卡已查，FAIR 只返 2026 后档，保该子流缺口 |
| SRC-QWEN | [旧官方 Blog](https://qwenlm.github.io/blog/) 08-19→09-23 可见条及具名作者范围补检 | 已检查 | 只限可见正式 Blog，用户发布不作作者技术事件；不给新版 Blog 历史全量断言 |
| SRC-DEEPSEEK | [V3.1 08-21 正文](https://www.deepseek.com/en/news/deepseek-v3-1/)和[固定 API 日志](https://api-docs.deepseek.com/updates/) 08-21→09-22 | 受阻 | 英文 Research/News 未恢复相应历史子流 |
| SRC-MOONSHOT | [官方 Kimi Blog](https://platform.kimi.com/blog) 08-22→09-05 相邻条及 [Kimi-K2 Releases](https://github.com/MoonshotAI/Kimi-K2/releases) 可见空列表 | 已检查 | 仅可见正式 Blog 与具名仓正式发布；未查普通提交 |
| SRC-TENCENT-HUNYUAN | 用户停查，本窗零请求 | 受阻 | 仅明确解停才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)档定位、[正式日志](https://docs.z.ai/release-notes/new-released)、[GLM-V Project Updates](https://github.com/zai-org/GLM-V#project-updates) | 受阻 | GLM-4.5V 官仓发布为 08-11，窗外；Research 仅恢复 2026 后档 |
| SRC-BYTEDANCE-SEED | [英文论文与技术博客双流，到服务末页](../_sources/daily-20250829/SOURCE_RECOVERY.md#seed-分页与正文) | 已检查 | 可见 85/40，服务计数 94/45，不以计数差断言未见条目的内容 |
| SRC-BAIDU-ERNIE | [中文 Blog](https://ernie.baidu.com/blog/zh/)后档及 ERNIE/FastDeploy 官仓正式 release | 已检查 | 窄查 08-14 已发技术帖、09-02/09 FastDeploy 正式版本，不扫普通提交 |
| SRC-XIAOMI-MIMO | [官方 Papers](https://mimo.xiaomi.com/)所见 MiMo-VL 06-04→MiMo-Audio 09-19 和 [MiMo-VL Releases](https://github.com/XiaomiMiMo/MiMo-VL/releases) 可见空列表 | 已检查 | 官网选录加具名仓正式发布，不赋予所有工件覆盖 |
| SRC-MINIMAX | [英中 Research、Agent Tech](../_sources/daily-20250829/SOURCE_RECOVERY.md)与 News | 受阻 | 未恢复三条历史日期流，News 不作技术流替代 |
| SRC-ARXIV | [官方原榜](../_sources/daily-20250829/arxiv-cs-20250828.html)、[有界主题查漏](../_sources/daily-20250829/CALIBRATION.md#标题路由与最小补查)、两批独立准入及 #605/#632 相邻版定点对读 | 已检查 | 宽榜非逐项队列；#419 仅标题身份与风险隔离，未取攻击材料；未用 Catchup |
| 表外：[EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1114/) | #194、[#382](https://aclanthology.org/2025.emnlp-main.832/)、[#339](https://aclanthology.org/2025.emnlp-main.1326/) 的同题会议原件 | 已检查 | 会议正式出版为 11 月，非窗前同题证据，不扫会议 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MultiPL-MoE v1](https://arxiv.org/html/2508.19268v1) | 2025-08-28 | 共享 token 专家与段级专家选择并行融合，分开局部专长和已有能力留存；2 + 1 + 2 = 5 | 标准完成 | 仅报告：配方的段路与容量增量未隔离；六种编程语言的结果不足以修改共享/路由分工。 |
| [HAP v1](https://arxiv.org/html/2508.19373v1#S3) | 2025-08-28 | 联合求解固定 Attention/KV 布局与可切换的专家布局，显式计换权重费用；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 · MoE 并行形态](../../../../books/part-05-inference-system/56-inference-scheduling.md#moe-并行形态从部署配置演进为运行时状态)；写后通过。 |
| [Functional Consistency v1](https://arxiv.org/html/2508.19558v1#S4) | 2025-08-28 | 将句法相似和功能一致性交叉测量，暴露代码嵌入对功能反例的误判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务内测试及数据拆分口径有限，不将合成功能反例的效果写成通用检索机制。 |
| [Context-faithful Experts v1](https://arxiv.org/html/2508.19594v1#S3) | 2025-08-28 | 先以任务监督重调路由再挑专家微调，给原始激活频率一个实测对照；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 · Routing Overlap](../../../../books/part-02-model/21-moe.md#routing-overlap-也限定-post-training-的参数更新域) 已解释由路由观测提出更新域、冻结边界及迁移限制。 |
| [RLTR v1](https://arxiv.org/html/2508.19598v1#S4) | 2025-08-28 | 以过程完整性和最终答复分别考核信用分配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 · 训练计划生产者](../../../../books/part-07-agent/79-planning.md#训练计划生产者也要训练并验证消费者) 已分开过程信号、消费者与终局验收；不加入特定评分配方。 |
| [Vision-SR1 v1](https://arxiv.org/html/2508.19652v1#S3) | 2025-08-28 | 用看不到图像的第二遍答题反馈，为视觉读出增加区别于最终答案的约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外答题 pass 测描述充分性；跨任务反侧与无独立像素对照，不改视觉 grounding 机制。 |
| [Spotlight Attention v1](https://arxiv.org/html/2508.19740v1#S3) | 2025-08-28 | 用边界排序训练紧凑非线性哈希，再以位运算选出实际消费的 KV；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 · 稀疏读集与物理 I/O](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#把稀疏读集变成可摊销的物理-io)；写后通过。 |
| [Memory-R1 v1](https://arxiv.org/html/2508.19828v1#S4) | 2025-08-28 | 分开训练记忆维护与读出筛选，并测量对答题的各自影响；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 · 写入、检索与阅读干预矩阵](../../../../books/part-07-agent/77-memory.md#用干预矩阵定位写入检索与阅读失败) 已独立归因写与读，答题分不代状态正确性。 |
| [Demonstration Selection v1](https://arxiv.org/html/2508.19999v1#S5) | 2025-08-28 | 用输入梯度代理样例子集求值，缩小需要完整推理的选择预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：梯度代理是看得到权重与嵌入时的候选搜索实现，排序、墙时和通用胜出未证，不改 Prompt 主线。 |
| [Blockwise SFT v1](https://arxiv.org/html/2508.19529v1) | 2025-08-28 | 只监督当前块，以干净前缀和遮蔽未来对齐半 AR 推理条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 因果模型与并行块](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#因果模型也能学习并行块但不是无损改变原分布) 已分开可见性、监督位置和提交粒度，要求分别固定部署块宽；不重复写该 SFT 配方。 |
| [Prophet v1](https://arxiv.org/html/2508.19982v1) | 2025-08-28 | 以动态置信差阈值决定是否一次提交剩余去噪位置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：进度分段阈值的任务参数与墙时依据未闭；无可泛化的退出门槛。 |
| [CORE v1](https://arxiv.org/html/2508.19282v1) | 2025-08-28 | 用固定 Reader 的答题结果训练上下文压缩器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · Reader 效用监督](../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口) 已给出固定 Reader 的下游反馈及换 Reader 重验；压缩器的局部实证保留在报告。 |
| [LongReasonArena v1](https://arxiv.org/html/2508.19363v1) | 2025-08-28 | 将输入长度和参考程序执行深度分别测量；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 推理效率与实际正确性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#推理效率栏目覆盖与实际正确性分别取证) 已以参考证明、输入条件和真实输出分账，不把参考复杂度当模型内部步数。 |
| [LFD v1](https://arxiv.org/html/2508.19614v1) | 2025-08-28 | 在固定外部上下文中选择中间层读出与最终分布融合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只识别 gold 文档在场时的读出分支和开销，不能改变真实检索信任或层功能的长期判断。 |
| [Youtu-GraphRAG v1](https://arxiv.org/html/2508.19855v1#S4) | 2025-08-28 | 建检复用 schema，匿名化与拒答协议分解评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：匿名集和联合实现给出局部公开对照，未分离替名造成的难度、查询费用和整段可靠性。 |
| [Outcome Reward Models v1](https://arxiv.org/html/2508.19903v1#S4) | 2025-08-28 | 测试结果奖励模型是否受训练错误分布和候选样本上界影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：错误类型增量受演绎题、生成器及样本上界限制，未证可迁移的错误分布处方。 |
| [CASC v1](https://arxiv.org/html/2508.19357v1#S4) | 2025-08-28 | 固定 Reader 分步对照，把跨文档一致性检查与单纯抽取区分；1 + 2 + 2 = 5 | 争议 | 暂缓：`AGENT-RAG` [Ch76 · 证据集合的互补与冲突](../../../../books/part-07-agent/76-rag.md#从逐篇相关转向证据集合的互补与冲突)；等作者澄清指标及匹配冲突分层，当前不采用。 |

17 项均为原榜 v1 New 公告事件，身份、入窗日期和准入层见 [Linnaeus 的 A/B 批](../_sources/daily-20250829/INDEPENDENT_READBACK_20261124.md)。CASC 的初排与改判依据均保留；#605/#632 的当前公告为 Replacement，定点未见本窗需重审的实质变化。未用后版或正式出版替换本窗 v1。

## 4. 证据与知识整合

以下是作者对固定 v1 的审阅。没有运行、复现或采用源码；未披露的完整服务负载与并发、时延分布或费用不从论文图表外推。Books 决定见 §3；需整合的命题、相邻内容和落点见本节末。

### [MultiPL-MoE v1](https://arxiv.org/html/2508.19268v1)

§3.1–3.3 归一化总是包含共享专家的 token gate；段路另由专家按池化段表示选有容量上限的段，最后融合两路，固定滑窗并不识别真实语法边界。§4.1–4.2/Tables 1–2：Qwen1.5-1.8B upcycling，3.3B The Stack tokens（低/高资源 9:1），BF16、长 1024、训练 batch 64。MultiPL-E 的 HumanEval/MBPP 显示低资源语言 pass@1 收益，同时高资源组相对稠密后训有损；去掉段路和去掉共享专家分别影响不同组。对照共享数据，不等激活算量（该模型 3.5B、Qwen1.5-MoE 对照 2.7B）；不能隔离融合与额外容量，也没有同口径服务时延。限良性编码评价，问题归 `MODEL-MOE`。

### [HAP v1](https://arxiv.org/html/2508.19373v1#S3)

§III-A–D/Eq. 4：分别估算 Attention、Expert 和 collective 时延，但在一个受显存及可行布局约束的 ILP 中联合求解；KV 的阶段连续性固定 Attention 布局，专家可变。选择 GPU collective 重分片或 CPU INT4 权重副本上传后反量化；运行时成本不能忽略，模型估算也不保证预测在其它硬件/负载成立。Table I 的 GSM8K 原权重 58.3%、per-tensor 55.6%、per-group 58.0%，权重余弦高不等于行为无损。

§IV/Tables II–III、Figs. 6–9：DeepSpeed-FastGen，Mixtral/Qwen MoE，单机 PCIe 或 NVLink，对 TP 计端到端并包含求解开销。Fig. 8 的 Mixtral-8x7B 对照是 8×A100、2048 入/128 出时约 1.29×，8×V100、2048 入/64 出时约 1.57×；输出长度不同，不归因给硬件本身。§IV-C3 将 1.68× 写在 A6000、1.77× 写在 A100，摘要相反，不采其未统一的平台峰值。§IV-C2 在 256 入/2048 出的多组配置未超过 TP；§IV-C4 的换布局只支持特定单机负载，不代表线上连续重配或物理 PD 分离。布局调度的唯一 owner 是 `INFER-SCHEDULING`；跨池状态传输仍归 `INFER-PD-DISAGGREGATION`。

### [Functional Consistency v1](https://arxiv.org/html/2508.19558v1#S4)

§3.1–3.2、§4.2–4.4/Tables 6–12：交叉改变句法近似和功能一致性，任务内共享测试加 CodeBLEU 过滤、人工抽检。Table 7 的 BGE-M3 功能反例表现支持 POJ-Evl 对齐的局部增量；另用 bge-en-icl 在 HumanEval-Evl 与 xCodeEval 做下游验证，不能混归同基座。正文称 3:1，Table 6 汇总是 6203/2432（约 2.55:1），未明示按原程序家族隔离；模板、生成器与有限测试可能共同定义难度，测试不证明语义等价。合成、验证及任务对齐都付费。问题归 `PLATFORM-EVALUATION-SYSTEM`。

### [Context-faithful Experts v1](https://arxiv.org/html/2508.19594v1#S3)

§3、§4/Tables 1–3、5 与 Figs. 3/9：Router Lens 冻结专家、重调路由，再以任务选择频次选专家。Fig. 3 在同一调路由模型屏蔽相同数量的原路由专家与所选专家，后者影响更大；CEFT 是后续专家微调。OLMoE 的 NQ-Swap EM：CEFT 90.5、FFT 88.3、ESFT 91.4，CEFT 并非逐项胜出；可训练参数 0.5B 对 FFT 6.9B，不是全流程工时。专家数效应不单调；识别依赖任务监督，不证实固定、可移植的专家职责。问题归 `MODEL-MOE`。

### [RLTR v1](https://arxiv.org/html/2508.19598v1#S4)

仅审良性聚合评价。§4.2–4.6/Tables 1–3：同数据/交互环境下对 E2E SFT/RL，分离的 planner 以过程完整性受评，答复由另一个未专训的 summarizer 生成；因此端到端差异不能单归因于奖励。另用 925 条冷启动轨迹及对应答复与人工正确性标签比较，完整性评分与人工标签的准确率、F1 高于答案奖励。不能用同样由模型评分的主要指标代过程可靠性，不能说省了验证数据或成本；场景以中文为主，评分调用和二次生成均付费。问题归 `AGENT-PLANNING`。

### [Vision-SR1 v1](https://arxiv.org/html/2508.19652v1#S3)

§2.2、§3.3/Tables 2–5：第二遍只见问题和第一遍视觉描述、不见图，以能否答对给读出奖励。Qwen2.5-VL-7B 均分 58.8 vs 同 47K 数据重训的 Vision-R1 57.4；保结构只去自奖励的近对照为 58.8 vs 57.7。Gemini-2.5-Flash 判断描述能否支撑答题，LSR 分母是全部样本，且 MM-Vet 的 LSR 反升 7.0→8.0。描述足够不等于忠于像素，第二遍仍可能借语言先验且增加 rollout。Table 5 的纯文 MATH-500，7B 相对 RL 前 73.4→70.8、3B 65.2→68.6，不泛化退化方向。问题归 `MULTIMODAL-REPRESENTATION`。

### [Spotlight Attention v1](https://arxiv.org/html/2508.19740v1#S3)

§3.2–3.3：两层学习哈希以同一 query 的 oracle top-k 内外排序为目标，不要求复现集合内全排序。推理用硬 bit 表示，将 NXOR/popcount 的候选检索与精确 KV gather、稀疏注意力相接；可检索的原 K/V 仍要驻留，索引和 gather 不是免费。§4.1/Table 1 的 PG19 首样本对齐候选口径，作者 §5 报 IoU 仍约 40%；LongBench 的 LLaMA3-8B 比较使用不同候选预算，App. B.5–B.6 的 loss/低维表示消融及 MagicPIG 的 NIAH 反侧限定结论。输出相似或局部质量接近不是无损。

§4.2/Fig. 6：单 A100 的 512K bit-packing/相似搜索内核指标不覆盖 gather 和整服务。另一个实验是 Qwen2.5-7B、8×A100、Transformers pipeline parallel 与 KV 预分配，扩位置编码、重复 PG19 一样本、生成 8 token，以 CUDA events 计生成时间，每点 3 次；这个 decode 吞吐不是 TTFT、在线业务 SLO 或 2M 质量。问题归 `INFER-KV-CACHE`。

### [Memory-R1 v1](https://arxiv.org/html/2508.19828v1#S4)

只审良性 LOCOMO。§3.1、§4/Tables 1–4：维护策略与 answer agent 选读分开，上游最多取 60 项。Table 1 的 LLaMA-3.1-8B 组，相对 Mem0 的 GRPO overall Judge 45.68→62.74。Tables 2–4 F1/B1 表文次序不一致；Table 3 单独选读的 GRPO Judge 是 52.87，相邻正文却引联合系统的 62.74。选读消融只采 Table 4 表文一致的 Judge 60.14→62.74。答题代理未独立测长期状态正确性、同预算时延或实际修改权限。问题归 `AGENT-MEMORY`。

### [Demonstration Selection v1](https://arxiv.org/html/2508.19999v1#S5)

§3–5/Tables 3–4、7：先用锚点的输入嵌入梯度近似子集的模型输出，再算子集损失，以包含某样例的随机子集平均损失给样例评分；不更新权重。Coin-Flip GradRE 的 19.7× 对应 FLOPs 比；SST-2 上 GradRE 91.6 仍低于 GradFS 94.2。小子集过早启用近似可有偏，低代理误差不证明 top-k 排序；锚点前后向、投影和子集求值都付费，FLOPs/GPU 小时不等单请求在线时延。问题归 `AGENT-PROMPT`。

### [Blockwise SFT v1](https://arxiv.org/html/2508.19529v1)

§3.3–3.4、§4/Table 1、Figs. 4–8：训练输入保留干净已定型前缀、扰动活动块并遮蔽后缀，只从活动块取损失。LLaDA-8B-Instruct/MetaMathQA 下，同训练步和形状是论文的近似等 FLOPs，对最强非 Blockwise 基线 GSM8K/MATH pass@1 为 76.0/34.2 对 70.8/32.6；等监督 token 的对照却增加 Blockwise 训练轮数，不能同时写成等成本。块大小远错配、前缀污染或未来泄漏使收益下降。约束限该半 AR 口径和两任务，不给跨架构或训练墙时保证。问题归 `MULTIMODAL-GENERATIVE-PARADIGMS` 的块生成条件。

### [Prophet v1](https://arxiv.org/html/2508.19982v1)

§3.2 的早显观察只统计最终输出含参考答案的样本，不是全量的可退出率。§4–5/Algo. 1 和 Table 1：先对输入指定的答案区域取平均 top-2 logit gap，按进度阈值过门后，才一次 argmax 补全部剩余 mask；打分区域和提交范围不同。LLaDA-8B/Dream-7B、greedy、50 步 full vs 25 步 half 和自适应；例如 Dream MMLU 67.6→66.1，并非等质量，LLaDA GPQA 中 half 降分而自适应接近 full。倍率未配足可复核的墙时/并发条件，不当生产加速；高分差也可能自信错误，早提交失去后续修正。问题归 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [CORE v1](https://arxiv.org/html/2508.19282v1)

§2.2.3、§3/Tables 1–3：固定 Qwen2.5-14B Reader，以答案 EM/F1 奖励 Qwen2.5-1.5B 压缩器，分开蒸馏 warm-start 和在线 rollout。四个 QA 集使用固定语料及各自检索器；与相同 1.5B 基座的 RECOMP 等及原文拼接比较，每设定 5 次均值。NQ top-10 情形报告压缩后文档 token 为未压缩的 3.6%、EM 高 3.2 点；仍需支付查询时压缩生成，以及训练期 SFT、8×H20 RL 和固定 Reader 调用。转 LLaMA-3.1-8B 给出一项迁移对照，不证明信息无损、任意 Reader 迁移或服务净降本。问题归 `AGENT-RAG`。

### [LongReasonArena v1](https://arxiv.org/html/2508.19363v1)

§3.2、§4/Tables 1–2、Figs. 2/5 与 App. A：以参考程序的实际执行行数划分难度，另统计输入长度与实际生成长度。多模型 Table 2 的 Level 3 正确率中，QwQ 为 10.7%、完整 DeepSeek-R1 为 7.5%。Fig. 5 的长度分布只画 QwQ 与 DeepSeek-R1-Distill-Qwen-32B，受测错误样本常生成更长，不把更多输出当更有效推理，也不外推完整 DeepSeek-R1 或其余模型。参考实现行数不是最优解或模型真实步数；开源大多在 8×A100/vLLM，部分模型走 API，App. A 的本地推理/非推理配置最大输出 32K/8K，不是严格同预算的跨模型因果对照。只支持构造演绎任务的双轴评价。问题归 `PLATFORM-EVALUATION-SYSTEM`。

### [LFD v1](https://arxiv.org/html/2508.19614v1)

§3、§4/Tables 1、3、App. D：IKS 选定后半段中间层，用与最终层置信相关的门控融合，比较 GD、DoLA、CS 与随机层。对照以附有 gold 文档的同输入测 Reader，而不是检索召回；例如 Table 1 的 Llama2-7B 在 NQ 上由 GD(0) 的 0.5745 到 LFD 的 0.5949。不同模型/层范围收益不同，DeepSeek 的前半层版本可差于 GD。论文计额外解码时延与显存（相对 DoLA 约 1.05×/1.01×），不是相对纯 greedy 免费，也不证明被测层分别储存两类知识。问题归 `AGENT-RAG` 的证据消费。

### [Youtu-GraphRAG v1](https://arxiv.org/html/2508.19855v1#S4)

只审良性建检接口与聚合评价。§3.1、§4/Tables 1–3/Fig. 5：抽取与查询共用 schema；同 DeepSeek-V3-0324/Qwen3-32B 等基座，比平面/层级 GraphRAG 和去 schema 消融。Open 允许参数记忆，Reject 要求依据不足时拒答；替名也会改相似性、线索与难度，不能证明参数记忆捷径消失。论文的 top-k Accuracy 是 DeepSeek-V3-0324 判的最终回答准确率，不是证据集合召回；Table 3 匿名中文完整 42.88、去 schema 35.61。32 线程的建图/社区 token 与时间不覆盖查询多轮账单和时延分布，不采线上净收益倍率。问题归 `AGENT-RAG`。

### [Outcome Reward Models v1](https://arxiv.org/html/2508.19903v1#S4)

只审良性形式逻辑评价。§2–4/Figs. 2–4、App. C：在相同候选采样数比较常规与带更丰富错误来源的 ORM 重排及多数票。ProverQA 对错误多样性较敏感，JustLogic 中常规 ORM 已接近“样本中有正确项”的上界；FOLIO 的对照表明增加样本数不必替代错误类型差异，但生成器质量和样本分布不完全等价。上界不是部署可达指标；训练标最终答案而非证明过程，仍需付生成、标注与测试重排成本。问题归 `TRAIN-RLHF` 的结果监督。

### [CASC v1](https://arxiv.org/html/2508.19357v1#S4)

§IV-C/Table II 的固定 Llama-3-70B 对照把仅抽取和抽取加一致性检查分开；§IV-A 定义标准 EM/F1，但 Tables I–II 的 EM 均高于 F1，未给能解释的样本及聚合口径。不能自行交换列名或采纳分数；按常用同样本逐题 QA 计法，精确匹配样本也贡献完美 F1。§IV-E 的 405 vs 1280 是 Reader 入参 token，不含 Llama-2-7B CAS 生成费用；§IV-F 是冲突子集的整管道比较，不是同消融、等长度配对。只留方法与争议，不采用分数、净降本或事实性改善。问题归 `AGENT-RAG`，不进入领域科学路线。

### 两处 Books 整合

- **HAP → `INFER-SCHEDULING` [Ch56 · MoE 并行形态从部署配置演进为运行时状态](../../../../books/part-05-inference-system/56-inference-scheduling.md#moe-并行形态从部署配置演进为运行时状态)**。现段先解释固定 TP/EP，再解释 Decode step 中在并发变化时保持 byte-identical 地址与 epoch 的在线切换。已在该段之后、Failure Recovery 之前补同机 Prefill→Decode 的另一条分支：注意力/KV 不重排，专家布局可随阶段变化；只有布局收益超过求解、通信重分片或 CPU 权重上传和反量化的总成本才切。低比特备份是另一种带质量约束的权重来源，不套用现有在线切换段的 byte-identical 状态合同。短 prompt/长输出、布局或质量不合仍保静态 TP/EP。Ch55〈两种阶段，两种节奏〉保留物理分池和 KV 交接，不复制此段。
- **Spotlight → `INFER-KV-CACHE` [Ch45 · 把稀疏读集变成可摊销的物理 I/O](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#把稀疏读集变成可摊销的物理-io)**。本章在〈读取、保留与淘汰〉分开少读与少存，现目标段把近似候选接到 host 页组织和批量搬运。已在其两段之后、Agent Idle Window 之前补 GPU 内选择的另一条分支：把训练监督对齐到同 query 的 top-k 集合边界，才有理由用更短的非线性二值索引选择真实 K/V 行；bit scan 之后还要 gather、稀疏 attention 并保留原历史。索引、选择、搬运、质量应分验，单 A100 微基准和八卡 decode 吞吐不代完整服务。召回/质量或净费用不合则加宽读集或回到 dense；不改淘汰语义。

## 5. 缺口与下一步

**本窗终态保留项：** [来源实际停点](../_sources/daily-20250829/SOURCE_RECOVERY.md#2026-11-24-有界恢复结果)保留 OpenAI 正文/API 时区、Sensible Agent 日期、Google Pubs、FAIR、DeepSeek、Z.ai、MiniMax 历史缺档和各自的定点重开条件。这些缺口不用于正面证据、Books 或无遗漏断言。混元零请求，只在用户明确解停时重开。#419 仅保留标题层安全信号；若有独立非操作防御结果仅重开对应结论。

**CASC 指标争议：** 需作者勘误，或逐题预测与明确聚合定义，才重开 Tables I–II 的 EM/F1；需同 Reader、固定长度的冲突样本配对，才重开一致性模块的实际收益。未解决不作收益或可靠性依据。

## 6. 复核

复核者：Linnaeus（非作者，独立证据、Books 写后与日级复核）
结论：通过

[Linnaeus 读回](../_sources/daily-20250829/INDEPENDENT_READBACK_20261124.md)：A/B 批实查 17 项榜位、版本和证据，C–E 批覆盖来源分层、逐项 Books 处置与两处实际写后。F 批核实 #67 的模型与指标人口、#376 的纳入条件均已按固定 v1 修正，日级通过。CASC 只通过隔离，#10/#419 分别维持范围外和标题层隔离；不签全量来源覆盖。

保留 [Gibbs 首批准入](../_sources/daily-20250829/INDEPENDENT_ENTRY_20261123.md)及此前 CLI 的[尾批过程](../_sources/daily-20250829/INDEPENDENT_TAIL_ENTRY_20261124.md)、[首批证据过程](../_sources/daily-20250829/INDEPENDENT_FIRST_EVIDENCE_20261124.md)、[旧稿日级过程](../_sources/daily-20250829/EXTERNAL_CLI_PROCESS_20261124.md)；后者不作为当前验收，实际证据回到原榜、固定版本和官方原件。
