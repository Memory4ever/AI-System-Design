# W13 独立复核与四处实际 Books POST

非本周作者、非 Ch17/56/83/24 写入者。Arendt 已在对话中明确释放 `README.md` 与本文件，确认不存在进行中的 W13 写入。[首批准入](ADMISSION_CALIBRATION.md)只覆盖当时实际读过的原件：MCP、POD、FFN Fusion、CFG-Zero、Paper Finder 的具名证据，以及 vLLM 和 MCP SDK 的 release 页面。本次补查源码、其余候选、真实 Books 写后及来源边界；不给首批回执追加其未做的工作。

## 初检与修后结论

1. [作者证据 CoMP 行](RESEARCH_DELTA.md#可采用的窄命题)把 [v1 表 5](https://arxiv.org/html/2503.18931v1#S4.T5) row 7→8 的 `62.0→61.9` 记作 ChartQA。该列实际是 **AI2D**；ChartQA `65.2→66.7`，DocVQA `75.0→75.9`。row 4→5 DocVQA `55.3→67.7` 无误。仍有不同时改善的反例，候选、分数与「仅报告」不须改，但须改作者附件中的证据列名，不能让相反方向留在维护入口。
2. [README §5](../README.md#5-缺口与下一步)第一段仍把已做的候选复核与四处 POST 写为泛化待办；应改为本回执列出的确切纠正项，写后验证后再与最终 §6/状态一致。另有 [LEGACY_DATES 首个数据行](LEGACY_DATES.md)多一个 `+`，造成 2503.18878 离开日期表；精确 DOI 与实际归属 03-25 已另核，属非语义的排版瑕疵。

初检结论：四处 Books 的实际静态 POST 各自通过，25 项均完成独立读回；当时因 CoMP 证据列名及 §5 未收口，整周未通过。以上是当时实际发现，未改写首批或写后时序。

修后结论：2026-12-08，主线修正两份附件后，本次只定点读回实际改动。[CoMP 修正行](RESEARCH_DELTA.md#可采用的窄命题)现为 DocVQA `75.0→75.9`、ChartQA `65.2→66.7`、AI2D `62.0→61.9`；[日期表首行](LEGACY_DATES.md)的 `+` 已移除，2503.18878 的原字段和 03-25 归属均未变。随后收口 README §5、§6 和完成状态，外部缺口保留原恢复条件。整周终验通过；沿用已通过的候选判断、来源范围和四处 POST，未重做这些项目，也未改作者附件、Books、Daily、索引或 State。

## 窗口、来源与分层排除

- 路径、标题、每份单日来源窗和 §6 都逐份验了：[03-24](../../../03/24/README.md#6-复核)、[03-25](../../../03/25/README.md#6-复核)、[03-26](../../../03/26/README.md#6-复核)、[03-27](../../../03/27/README.md#6-复核)、[03-28](../../../03/28/README.md#6-复核)、[03-29](../../../03/29/README.md#6-复核)、[03-30](../../../03/30/README.md#6-复核)共 7/7，来源日为北京时间 03-23～29；离 03-30 汇编日一日。证据和已经落书的结果仅复用 [Daily 实际停点](DAILY_REUSE.md)。`2040758` 旧稿的 03-24～30 窗不予采用，不移任何候选日期。
- 逐行比照 [周级实际入口、停点及按需触发](WEEKLY_SOURCES.md) 和报告 §2。Mistral/PI/World Labs/Prime Intellect 的目录夹窗只覆盖可见的研究目录；Ai2 Paper Finder 的具名首方正文不替 Papers 全部历史页面；BFL/Reflection/Mind Lab/EverMind 旧目录保留可定日原件的恢复条件。核当窗 release 的发布字段与实际采样分发字段，区别 Git tag、commit、PyPI wheel 和独立 release；不把 Trigger 页全站或没有看到的条目叫零命中。
- 17 篇在 §3 的精确 v1 都核同 DOI 的 `arxiv.content`、`findable`、`registered` 与提交字段，按历史公告规则判，而非把 `submitted` 叫公开。特别是 [2503.20822](https://arxiv.org/abs/2503.20822v1)：DataCite 上界 03-28 01:55:32Z，最早名义公告可到 03-27 00:00Z，二者单独跨北京日。定点用日报已经定位的原件复取该 ID：[03-27 CS 原榜](https://web.archive.org/web/20250327114752id_/https://arxiv.org/list/cs/new)页头 Thursday、2,058,192 bytes，无该 ID；[03-28 CS 原榜](https://web.archive.org/web/20250328095633id_/https://arxiv.org/list/cs/new)页头 Friday、2,334,539 bytes，Cross #441（主类 eess.IV）直链 `2503.20822v1`。以实际公告原榜支持 03-28，不以更新字段推首发；不扩称已恢复 CL/AI/RO/PF 缺段。
- 重复／重要修订层：xKV/Aether、AdaptiVocab/PS3、Omni/Open Deep Search、Dr. GRPO 与 Agent SDK 已处理的事件不再重列。CalibQuant，MagicDec v4 的 SnapKV／动态选取代价，以及 Relevance Judgments v2 的特权证据适用边界按 [03-27](../../../03/27/README.md#6-复核)、[03-28](../../../03/28/README.md#6-复核)原记录复用，不重评旧稿。Lumina 与 SimpleRL 只审当窗技术报告新增对照，不重算早期模型/工件。W13 的 SGLang 两个 post、Transformers 三个 patch 只按各自家族计一次；MCP 规范与 Python SDK 实现仍是两个独立事件。
- 代表排除：Ray 2.44.1 官方注明相对 2.44.0 无行为增量；DeepSpeed 的 AutoTP 类名扩展不是一条新并行路径。Think Twice 的每轮长度不等于总预算；ReSearch 的观察掩码已有 Search-R1 早稿，未见隔离出的新差额；LEGO-Puzzles 用原日筛出难度/步数混杂，不另议。Agent Survey 只归类，Embodied-Reasoner 的联合结果无单独控制差额。窗外项目只核身份与实际时标；Sakana 窗内公告不扩入暂缓 AI for Science。风险排除只核类别和隔离原则，不取 TBA/LookAhead 等实验流程、攻击方法或数据。停查的混元、指定家族和验证入口不重新访问，不用 Catchup。
- 外部终态保留不作正面证据：指定机构缺同期有日期目录；03-27 CL `skip=78`、AI `skip=110`、PF 原类和 RO 尾 9 缺件；Megatron MTP 需公开 main/PR 时标绑定，TensorRT-LLM dev 需同期构建到源码及重要差额的原件。已停的具名旧论坛和 Wayve 反侧只按各 Daily 的条件重开。本次没有穷举机构全部历史、所有未命中材料或未触发项目。

## 25 项证据与处置

| 家族 | 实际回读重点及可采边界 |
| --- | --- |
| vLLM 0.8.2 | release `03-23T21:05:21Z` 北京 03-24，非晚两天的 PyPI；[#15250](https://github.com/vllm-project/vllm/pull/15250.diff)接口分工与 exact [FA helper](https://github.com/vllm-project/vllm/blob/v0.8.2/vllm/vllm_flash_attn/fa_utils.py#L51-L54)、[rejection sampler](https://github.com/vllm-project/vllm/blob/v0.8.2/vllm/v1/sample/rejection_sampler.py#L250-L284)分开。只认受检 FA3/SM90 门槛和 target logits 在归一化前处理，不外推全后端、所有采样组合或 SLA。 |
| SGLang 0.4.4.post2/post3 | 两个 PyPI 首件 `03-27T02:58:24.983317Z`、`03-29T06:21:46.460435Z`，指定 wheel 重取后 SHA-256 与 PyPI 相符。tag 中复读先分配／transfer 后才构造 prebuilt、默认 `null`；post3 的 LoRA metadata 按槽写 rank/scale，FlashInfer 消费公共 scaling，不能把 Triton 槽位支持泛化到所有 backend。存盘、交接和运行互不代签。 |
| FlashInfer 0.2.4 | 源码 release `03-29T05:09:57Z`，PyPI 次日。exact [POD plan/run](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.4/flashinfer/pod.py)、[#956 AOT 撤除](https://github.com/flashinfer-ai/flashinfer/pull/956.diff)证实执行组合而非排程，URI 分支不等当前设备自带兼容。见 Ch56 POST。 |
| MCP 2025-03-26 | 精确 [两代 transport](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports)和[生命周期](https://modelcontextprotocol.io/specification/2025-03-26/basic/lifecycle)；单 endpoint、GET 可返回 405、显式通知取消、恢复是可选消息机制。区分协商和业务 effect 权限；见 Ch83 POST。 |
| MCP Python SDK 1.6.0 | release UTC 03-27 16:45:11Z，北京 03-28；[#325](https://github.com/modelcontextprotocol/python-sdk/pull/325.diff)分别核默认 handler 和 server 的 incoming stream，进展/消费者职责不是声明 wire 兼容；[1.8.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.8.0)才列明确支持新 transport。 |
| Transformers 4.50.1/.2/.3 | 发布字段分别落北京 03-25、27、29。[#36864](https://github.com/huggingface/transformers/pull/36864.diff)的 crop 计数随样本归并、[#37080](https://github.com/huggingface/transformers/pull/37080.diff)以有效 `beam_indices` 加 decoder prompt 确定裁剪长度；同批仍可有 padding、不是新搜索或概率规则。 |
| Ai2 Paper Finder | [首方正文](https://allenai.org/blog/paper-finder)有多源候选、分项 judge 和批次 bandit；Fast 同时改变其它工作，不把异候选池下的召回／耗时归一个 controller。 |
| FFN Fusion | exact v1 §3 Eq.4–5/Thm.3.1 的并行等价不是原函数等价；49B 表 4 的 26→3 未蒸馏 80.39/8.30、有蒸馏 80.56/9.00，删层与末层反侧见 Fig.5/T5；253B 限制与 405B 混合倍率不串用。见 Ch17 POST。 |
| CFG-Zero* | exact v1 Eq.10 的一维局部投影与 Eq.11 印式不一致；表 1 400M/160 epoch 的 FID 和 sFID 已反退，表 2 是 700M 的另一个实验。零更新非零初噪，也非实测省前向。见 Ch24 POST。 |
| CoMP | §3 原生分辨率/位置、原型监督分开；T5 顺序对照非全因子。DocVQA、ChartQA 增加，下降的是 AI2D；初检列名问题已修后读回，保候选和报告级处置。 |
| Video-T1 | 表 1 GFLOPs 只约束测试预算，表 2 的 VBench 与剪枝评分接近；未证明端到端质量—成本等价，或固定多样性／独立评测收益。 |
| FAR | exact v1 §4.1–4.3：帧间因果、单帧内全注意，FlexRoPE 为推理时衰减，远帧 patch 压低单帧成本，不支持总驻留常数；04 月多级 KV 工件不前置。 |
| VBench-2.0 | 第 3 节各评分器及 Fig.5 **模型级**偏好胜率相关，表 3 的模型输出时长/FPS 异构；非单条真实物理检查、非统一预算排行榜。 |
| LeX-Art | Alg.1 是 OCR 词项的最小成本配对/罚项；同一词多集合重排不改变配对问题，附录 I 验的是这一口径，字序语义和排版不在指标内。 |
| Video SimpleQA | 参考答案的外部证据可回读，事实、辨认与时间条件分开；T2 的 GPT-4o-0806 判评分母中 CGA 只计实际尝试，不能给全体请求背书。 |
| HAVEN | T3 的选项变体一致性不等准确率；Fig.4 帧数、视频或问题长度是不同人群切片，观察到非单调不证明帧数的单因素因果。 |
| Reasoning to Learn from Latent Thoughts | §3.2/T1 是同词表内带标记顺序的合成文本训练，不是隐藏状态；480M 原料和 8B CPT 预算不把 teacher、配对数据或推理解码成本匹配起来。 |
| Lumina-Image 2.0 报告 | 与二月工件区分；§5.4 的 FDPM 稳定性、TeaCache 清晰度及后段 DPG/GenEval 方向不同，维持 1024/A100/批 1 口径，不外推可用性。 |
| SimpleRL-Zoo 报告 | 三月多底座技术正文不重报旧工件。T1 的 greedy 基线/采样训练后不能用于直接归因，唯 AIME24 Avg@32 有该表内配方匹配，不能代所有任务/训练费用。 |
| Reasoning SAE | 仅良性推理 T1；同一次干预可见跨题异向，延长输出也改了比较条件，不能签普适机制。 |
| ReaRAG | App.A/T4 同一 MuSiQue 小对照的宽松判分上升而 EM 下降 3 点；不把检索器、评分器和真实答案合成一个有界推理保证。 |
| CaMeL | 只核 [方案能力与策略分责](https://arxiv.org/html/2503.18813v1)及 [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md)：可信控制、数据 provenance、外部 effect 执行准入三层不互代；依赖受信入口/工具/策略覆盖，不授文本保真、普遍安全或实验通过。不取攻击方法、样本、测试输入或复现细节。 |
| DeepSpeed 0.16.5 | release UTC 03-27 21:47:06Z，北京 03-28；核 [NVTX](https://github.com/deepspeedai/DeepSpeed/pull/7081.diff)的非编译范围、[#6999](https://github.com/deepspeedai/DeepSpeed/pull/6999.diff)的版本/opt-in、[#7062](https://github.com/deepspeedai/DeepSpeed/pull/7062.diff)的安装期 wrapper 和 prefetch 计数。不是所有日志关闭、AutoTP 新算法或编译全覆盖。 |
| Synthetic Video | 03-28 官方原榜确证。v1 表 2 同一 spin-shot 从默认 85% 降到低质资产 22.5%，渲染预算的其它场景与 COLMAP/伪影评估是不同条件，不能用规模、视觉逼真或局部成功率背书物理真值。 |
| OlymMATH | T4–5 是同题双语而非全语言可交换；受测子集差异同表示、较少的采样次数及猜中与可验证证明必须分别说明，表 6 跨源不能直接并比。 |

## 四处实际 Books POST

| 实际正文／末注 | 写后结果 |
| --- | --- |
| [Ch17](../../../../../books/part-02-model/17-transformer-layer.md#改变子层顺序与内部计算图) L453／1486，`SF-2025-ARXIV-2503-18908` | **通过。** 读回 FAL → 共享末层 norm、一次写回的 FFN 并行和 → Composer；分别是不同依赖重排。保删层、末层、蒸馏与显存分组反侧，末注回指精确 v1，未授等价或通用净速。 |
| [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length) L493／2688，`SF-2025-FLASHINFER-024-POD` | **通过。** 读回前置 #728 空 KV 占位、实际 POD 分别输入输出/上层准入不合并、后置 co-serving。末注和正文区分 AOT binding/build 撤除、URI/JIT 与 PyPI 次日首件，不授兼容或运行结果。 |
| [Ch83](../../../../../books/part-07-agent/83-mcp.md#data-layer-与-transport-layer) L69／558，`SF-2025-MCP-2025-03-26` | **通过。** 读回业务授权句、两代 transport、Server Primitives 的实际肩部；W08 另段仍单列。GET 405、断连非取消、可选恢复非 effect exactly-once，SDK 1.6.0 不倒证；末注适用范围一致。 |
| [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) L586／8194，`SF-2025-ARXIV-2503-18886` | **通过。** 读回有限区间 CFG → 同 checkpoint 下两个 inference 开关 → W08 训练式 Model-guidance，保留 160 epoch 反侧与式 (11) 疑点；末注未把数学推导写成运行验证。 |

上述只核实际文本、前后论证与有权限的原件；没有运行 GPU、网络互通、模型实验或防御测试。V3 validator 只核结构，不替语义终验。
