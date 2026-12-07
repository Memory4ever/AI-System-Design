# Daily Research — 2024-08-14

**规范：** V3
**窗口：** 2024-08-13 ～ 2024-08-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:37:37+08:00

## 1. 结论

能在一张卡上编码短视频，不意味着放大帧数后可以逐片无通信处理。CogVideoX 方法稿明确了时间因果卷积的单向历史边界，已整合到 Ch23；它与 08-06 的 2B 权重和 codec 工件是不同事件。SWE-bench Verified 可用于理解评测为什么要拆开题意、测试和筛后分母，但其通过率不是模型升级的因果收益，后续作者复审也否定了它可持续衡量前沿能力的判断。

本窗保留 32 个材料家族，其中 7 项为重要修订，不重复评分。证据审阅已逐项形成边界；书稿只写入上述 codec 执行机制，其余保留既有章节论点或作为受限报告证据。原榜三栏展示数不等于逐项初筛数或候选数。机构历史目录缺页和用户暂停范围见 §5；未执行工件或复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)，转北京时间检查 08-08 System Card 至 08-14 邻接发布，打开 08-13 Verified。 | 已检查 | 处理一项评测协议事件；其余邻近日期不归本窗。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)与具名 [July Circuits](https://www.anthropic.com/research/circuits-updates-july-2024)，定点查 08-13 的模型、Agent、解释性与可靠性。 | 受阻 | 在当期线索中未恢复按日的历史研究目录；不能写零。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)、[历史 Blog](https://deepmind.google/blog/page/9/)、[Google Research 八月档](https://research.google/blog/2024/08/)的 08-09 至 08-16 夹口；核 DeepMind 08-13 所列 CCT 对应 ACL 原件。 | 已检查 | CCT 按 DeepMind 有日原页，ACL 的月级记录不另计；科学应用不入选。 |
| SRC-META-AI | [FAIR Publications p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13) 的 08-11 至 08-16 段，定点查 08-13 基础模型、架构与训练。 | 已检查 | 无此切片可采纳的当日新材料；不扩展到其他学科。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)顺序夹查 08-09 Qwen2-Audio 至 08-29 Qwen2-VL。 | 已检查 | 可见博客无本窗新模型技术条目。 |
| SRC-DEEPSEEK | [API 更新历史](https://api-docs.deepseek.com/updates/)、[作者仓](https://github.com/deepseek-ai)，从 08-02 Context Caching 起查 08-13 模型架构、训练和服务。 | 已检查 | 可见入口未命中当日技术发布，不代表未公开内容。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)实际 07-31、08-28 邻接标题与 [MoonshotAI](https://github.com/MoonshotAI) 同日长上下文、模型和 Agent 具名补检。 | 已检查 | 可见日志无 08-13 条目；结论限所查公开入口。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未查原源、镜像或替代路径。 | 受阻 | 不计覆盖，明确恢复授权后再查。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[release notes](https://docs.z.ai/release-notes/new-released)，以 [CogVideo 原仓](https://github.com/zai-org/CogVideo)核工件时点，再回官方 arXiv 榜核论文。 | 受阻 | CogVideoX 原稿已独立恢复；研究目录的目标日切片未恢复。 |
| SRC-BYTEDANCE-SEED | 按 2024 年 [论文](https://seed.bytedance.com/en/public_papers)英中 0/20/40、[技术博客](https://seed.bytedance.com/en/research)英 0/20、中 0/20/40，限 08-13 模型/后训练/Agent/系统。 | 受阻 | 英文论文见 47/52、中文空；历史博客分页未恢复当日切片。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[千帆模型历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 作者仓](https://github.com/PaddlePaddle/ERNIE)定点查 08-13 架构、训练与推理。 | 受阻 | 可见模型日志不是当日可回放的技术目录。 |
| SRC-XIAOMI-MIMO | [MiMo 作者项目](https://github.com/XiaomiMiMo/MiMo)始于 2025 年。 | 不适用 | 该来源晚于目标窗口。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)与[作者仓](https://github.com/MiniMax-AI)查 08-13 长上下文、生成、Agent 和训练推理。 | 受阻 | 未恢复当日的技术目录切片。 |
| SRC-ARXIV | [08-13 官方 CS 榜原件](https://web.archive.org/web/20240813022922id_/https://arxiv.org/list/cs/new)三段显示 517/63/382；仅在约定 12 类按主题、同义词、相关标题和修订信号定点筛到各段终点，去重看精确版；见 [DISCOVERY](../_sources/daily-20240814/DISCOVERY.md)。 | 已检查 | 宽榜数字只是各栏展示，不是独立候选或全球召回。 |
| 表外：[ACL Anthology](https://aclanthology.org/events/acl-2024/) | 08-12～14 主会范围只定点比对已触发的 CCT、FastFiD、CoBBLEr、LongLLMLingua 与 PTQ 的家族和正文。 | 已检查 | 会议日期范围和月级出版字段不能单独替代论文公开日；未扩扫会议。 |
| SRC-MLCOMMONS | 定点核查 08 月 [Mixtral suite](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/)与 [Inference v4.1](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)具名发布。 | 未触发 | 两件实际均为 08-28，不入本窗。 |
| SRC-OPENREVIEW | 既有指定稿保持暂停；不使用替代路径。所采纳其他论文按各自本窗公告／精确原文核验，未触发会议扩扫。 | 未触发 | 本行不证明指定稿、其他日期或会议覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) | 2024-08-13 | 用独立人审拆开可推导规格、测试误拒与筛后评测人口。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 隐藏测试](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#隐藏测试可以隐藏答案不能无声新增不可推导义务) |
| [The Probabilities Also Matter（CCT）](https://aclanthology.org/2024.acl-short.49/) | 2024-08-13 | 同类预测未翻转时，仍可用输出分布变化检查解释响应。2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定类别、特征与干预的解释相关度。 |
| [SLO-aware GPU Frequency Scaling](https://arxiv.org/html/2408.05235v1) | 2024-08-13 | 以未来批组成和 KV 驻留估计调频空间，并区分 TBT/E2E。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Can a Bayesian Oracle Prevent Harm from an Agent?](https://arxiv.org/html/2408.05284v1) | 2024-08-13 | 将后验一组可信假说中的最坏风险，与普通后验均值分离。2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件性统计护栏，不是实务控制授权。 |
| [Revisiting Multi-Modal LLM Evaluation](https://arxiv.org/html/2408.05334v1) | 2024-08-13 | 复杂条件计数与检测所有匹配区域揭示聚合 VQA 分数盲区。2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限任务切片，不能替代独立质量证据。 |
| [VACoDe](https://arxiv.org/html/2408.05337v1) | 2024-08-13 | 图像对比解码不再固定扰动，按分布差异选择对照信号。2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测任务与增广条件下的经验替代。 |
| [SAMSA](https://arxiv.org/html/2408.05391v1) | 2024-08-13 | 可微无放回采样训练选择器，推理只读取有限的原始 K/V 候选。2 + 1 + 2 = 5 | 标准完成 | 仅报告：不授给自回归缓存或长文本 SLO。 |
| [LLMServingSim](https://arxiv.org/html/2408.05499v1) | 2024-08-13 | 将 batch/KV 反馈送入迭代级模拟，并复用同构算子计算。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Your Context Is Not an Array](https://arxiv.org/html/2408.05506v1) | 2024-08-13 | 对照说明位置可见不等于可靠的按位置索引。2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成推理边界；不改写 Ch22 的模型能力定义。 |
| [Context-Driven Index Trimming](https://arxiv.org/html/2408.05524v1) | 2024-08-13 | 用多见证查询累计的上下文冲突改相似链接，而不只对一次查询重排。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测索引和问答的边界，不采用未核共享更新语义。 |
| [P3: A Policy-Driven, Pace-Adaptive, and Diversity-Promoted Framework](https://arxiv.org/html/2408.05541v1) | 2024-08-13 | 用当前策略更新样本难度，再以多样性约束选择同预算课程。2 + 1 + 2 = 5 | 标准完成 | 仅报告：定向微调的动态选择对照。 |
| [Speculative Diffusion Decoding](https://arxiv.org/html/2408.05636v1) | 2024-08-13 | 并行长草稿即使接受比例下降，也可能提高每次验证接受的 token 数。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#diffusion-proposal-与-ar-verifier-必须对齐同一个-prefix-条件分布) |
| [Eigen Attention](https://arxiv.org/html/2408.05646v1) | 2024-08-13 | 分开压缩特征维度与其数值精度、辨别 RoPE 路径与缓存身份。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · Token/Feature](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Efficient Diffusion Transformer with Step-wise Dynamic Attention Mediators](https://arxiv.org/html/2408.05710v1) | 2024-08-13 | 以去噪时间决定中介 token 数，而不把每步的全局注意力预算固定。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定图像生成配置下的质量和 FLOPs 分账。 |
| [Defining Boundaries: A Spectrum of Task Feasibility for LLMs](https://arxiv.org/html/2408.05873v1) | 2024-08-13 | 将预设任务可行性、置信校准与拒答后的有用性拆开评价。2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成任务的拒答／置信反侧，不当作实时授权信号。 |
| [HiCCL](https://arxiv.org/html/2408.05962v1) | 2024-08-13 | 用统一 collective 分解适配层级和多 NIC，再以切片 pipeline 摊销。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理) |
| [LUT Tensor Core](https://arxiv.org/html/2408.06003v1) | 2024-08-13 | 把混合位宽乘法换成跨输出重用的激活查表，再用编译融合与硬件抵消建表费用。2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成 PPA、执行模拟和实际硬件路径不混算。 |
| [ControlNeXt](https://arxiv.org/html/2408.06070v1) | 2024-08-13 | 用轻分支与交叉归一调节注入，替换复制大主干和严格零起点。2 + 1 + 2 = 5 | 标准完成 | 仅报告：有条件的收敛与注入替代，不改生成范式。 |
| [CogVideoX](https://arxiv.org/html/2408.06072v1) | 2024-08-13 | 从因果 codec 的跨片依赖推导传输边界，并用独立模态归一维持联合注意力。2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 · 状态操作](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#状态操作增量与版本兼容须另验) |
| [Stable-BC](https://arxiv.org/html/2408.06246v1) | 2024-08-13 | 将专家轨迹附近的局部误差回归作为模仿策略约束，区分已知动力学与有界扰动。2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限状态与控制假设下的策略证据。 |
| [Anchored Preference Optimization and Contrastive Revisions](https://arxiv.org/html/2408.06266v1) | 2024-08-13 | 分别给 winner/loser 更新直接方向，且与偏好对相对目标模型的品质联动。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 · 相对 Margin](../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事) |
| [Body Transformer](https://arxiv.org/html/2408.06316v1) | 2024-08-13 | 以身体图约束局部信息的逐层传播，不靠全连接注意力学习所有拓扑。2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定本体的控制策略证据。 |
| [Can We Rely on LLM Agents to Draft Long-Horizon Plans?](https://arxiv.org/html/2408.06318v1) | 2024-08-13 | 等参考输入下区分找得到信息、能判约束、能可靠修订。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 · 反馈与接受权](../../../../books/part-07-agent/79-planning.md#反馈复用与-incumbent-接受权) |
| [VisualAgentBench](https://arxiv.org/html/2408.06327v1) | 2024-08-13 | 明确标出感知标签先验，拆开视觉落点、规划和最终达标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只取受控良性模拟中的评测切片。 |
| [FastFiD](https://arxiv.org/html/2408.06333v1) | 2024-08-13 | 先完整编码再按句裁剪解码读域，区别于检索少召回或省掉编码。2 + 2 + 2 = 6 | 标准完成 | 仅报告：FiD 特定路径的条件对照。 |
| [Benchmarking Cognitive Biases in LLMs as Evaluators · v2](https://arxiv.org/html/2309.17012v2) | 2024-08-13 | 新增平局、流行度比例和混杂因素压力，校正“偏差稳定”解释；前版 v1，重要修订，不重复评分。 | 深入完成 | 仅报告：审判人口与提示新增的边界。 |
| [LongLLMLingua · v2](https://arxiv.org/html/2310.06839v2) | 2024-08-13 | 补另一消费者及多跳、长依赖实证，核压缩对下游约束的差异；前版 v1，重要修订，不重复评分。 | 深入完成 | 仅报告：已有压缩机制的条件证据扩展。 |
| [On the Impact of Calibration Data in Post-training Quantization and Pruning · v2](https://arxiv.org/html/2311.09755v2) | 2024-08-13 | 用更宽模型/数据面板及重复抽样分开样本池与样本抽取影响；前版 v1，重要修订，不重复评分。 | 深入完成 | 仅报告：扩大原实证范围，不指定普遍校准集。 |
| [A mathematical perspective on Transformers · v4](https://arxiv.org/html/2312.10794v4) | 2024-08-13 | 补二维大逆温聚簇和高维收敛速率条件；前版 v3，重要修订，不重复评分。 | 深入完成 | 仅报告：连续理想化动力学，不换真实 LLM 机制。 |
| [MambaByte · v3](https://arxiv.org/html/2401.13660v3) | 2024-08-13 | 补 subword Mamba 同计算对照解释，并把更长训练行和同预算行分开读；前版 v2，重要修订，不重复评分。 | 深入完成 | 仅报告：PG19 所测字节／子词模型配对和预算边界。 |
| [Decoding Speculative Decoding · v3](https://arxiv.org/html/2402.01528v3) | 2024-08-13 | 补随机采样对照，检验低 draft latency 结论是否只在 greedy 成立；前版 v2，重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Q-Bench+ · v2](https://arxiv.org/html/2402.07116v2) | 2024-08-13 | 补 GPT/人评、闭集提示失效与 yes/no 切片，验证分数对 evaluator 的依赖；前版 v1，重要修订，不重复评分。 | 深入完成 | 仅报告：v1 已含成对图像；本次保留评价器反例。 |

## 4. 证据与知识整合

### [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)

作者发布归 08-13，官方 RSS 18:00 +08:00；当前公告注明 2025-02-24 更新，不能把页面后来内容都当时已有。作者的筛选说明：93 位 Python 开发者，随机抽 1,699 个样本、每题 3 位各自判断，取单题最高严重度；过滤题面不足、测试误拒和其他问题，优先保留较难题，再随机抽取剩余部分，交付 500 条。两个测试角色分别检查变化和既有行为，不需要复述具体仓库、补丁或漏洞。1,699 样本中题意不足 38.3%、测试可能误拒 61.1%、综合过滤 68.3%，事件可重叠；高敏感筛除仍可能排掉能解的题。相同 GPT‑4o 在作者评估里从原集 16% 到最佳 scaffold 在 Verified 33.2%，不是锁定任务人口后的能力对照。后来的[官方复审](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)仍看到测试误拒和污染，所抽难题不是整个 500 条总体；这也不是建议今天仍以该集当主验收。Ch66 已把规格可推导、oracle、正常／有缺口子集及全分母拆开，不需为历史读数再建一套机制。

### [The Probabilities Also Matter（CCT）](https://aclanthology.org/2024.acl-short.49/)

[DeepMind 作者机构页](https://deepmind.google/research/publications/78755/)标 08-13，ACL DOI 是同一正文，不按会议范围重计。[ACL PDF](https://aclanthology.org/2024.acl-short.49.pdf) §3/Table 1 比较反事实特征改动前后的类别分布，以总变差距离（TVD）与解释是否提及该特征计算相关，而非只看 argmax 翻转。§4–5/Table 2 固定 Llama-2 系列、三项任务和先答后解释/先解释后答提示，模型规模趋势看任务且不同提示可变。信号是相关、仅测选定反事实及评分标签，不证明内部推理轨迹或可将解释作为安全证书。

### [SLO-aware GPU Frequency Scaling](https://arxiv.org/html/2408.05235v1)

§IV-C–F 先按预计生成长度、每轮 cache/batch 向量在最高频做 admission，再搜索兼顾 E2E/TBT 的最低频；超出预计长度改回请求上限，已失约路径尝试最高频。§V-A/D/E 用 Azure 到达 trace 缩放及 Triton/TensorRT-LLM、AWS p4d 上 8×A100 40GB 实验，对照 Llama3‑8B、Llama2‑13B 和 Llama3‑70B 各自并行点；TBT 是平均 200ms 界、E2E 阈值由各模型饱和处 P99 制定。调度加控制开销测在高负荷，平均切钟成本测于这个设备栈，不能移作其他系统 prefill 的通用常数；没有优化 TTFT，Llama2‑13B/TP1 的 P99 E2E 还有失约。Ch56 的剩余时限、阶段不同瓶颈和可用频率控制已覆盖这一判断。

### [Can a Bayesian Oracle Prevent Harm from an Agent?](https://arxiv.org/html/2408.05284v1)

§3–4 的 i.i.d./非 i.i.d. 条件分别限制真分布/假说、先验支持、可观察证据与后验可信集合；对可信假说取保守风险避免只看平均，但假说集缺真因、规范记录错误或日志支持不足时没有环境保证。§5 是玩具交互实验，§6 明列可扩展推断与设定难题；不把理论转成实际运行授权，未调用实验工件。

### [Revisiting Multi-Modal LLM Evaluation](https://arxiv.org/html/2408.05334v1)

§3 固定各 slim suite 抽样，§4.1–4.5 报多区域 VQD、TDIUC 分项、TallyQA 难度及 DVQA 图表上的模型差异。在简单 counting 进步的模型未必保持复杂计数相对优劣；只验一个指称框还会漏掉召回不足。结果依赖抽样、模板、可解析输出与 prompt（附录 C/E），API 和开放模型不能据此获得普遍视觉能力认证。

### [VACoDe](https://arxiv.org/html/2408.05337v1)

§3 以原图与不同扰动的输出 softmax 距离提出对照，再以对应 score 差改变解码。§4 的多任务比较及附录 A/D 把距离与选择策略分开，证据限受测视觉问答和增广池；最大差异还可能来自破坏任务证据，不自动等正确性，生成多个对照的前向与选参也不是免成本。仅保留可选对照不同于固定扰动的报告边界。

### [SAMSA](https://arxiv.org/html/2408.05391v1)

§4/Alg. 1–2 以每头上下文相关分数选 K/V，训练借无放回梯度近似，推理不保可微过程；固定采样数时降低成对读取，若采样数随长度增，不能笼统称注意力线性。§5/Table 1–4 的 LRA、点云与图任务有质量/运行时间反侧，全部 token scoring、训练选择和 gather 仍付费；没有自回归服务、长生成和缓存质量对照。

### [LLMServingSim](https://arxiv.org/html/2408.05499v1)

§IV/Fig. 4 由迭代 scheduler 给出当步 batch/KV 和算子图；同构 decoder block 复用编译，attention 与 non-attention 分开，并以受测配置和算子状态复用模拟结果。§V-B 明列新架构可扩展不等原版已验证；§VI/Fig. 6 用 ShareGPT 长度、Poisson 到达、vLLM/4×RTX 3090 24GB 与 7B/30B、TP 1/4 比较吞吐波动，该图对比未明确披露模型精度，不是以达标率判 SLO；异构 NPU/PIM 是与另一个模拟器比较。模拟吞吐误差和模拟器运行时间不是生产尾延迟或服务提速。Ch56 已保留 scheduler/memory/runtime 闭环，不回写真机承诺。

### [Your Context Is Not an Array](https://arxiv.org/html/2408.05506v1)

§3/Figs. 2–6 比较普通 scratchpad、与输入交错的 scratchpad、及两端匹配的 mnemonic。BLOOMZ‑560M 训于 10～20 位 parity，长度 40 的输入归因出现普通方案离开训练域即错读的位置；交错和与内容对齐的标记是不同干预，常量或不对齐控制不能代替有效地址。§4/Appendix B 另测加法和有限模型；不是内容查找总优于索引的定理，也不把归因图当唯一解释。

### [Context-Driven Index Trimming](https://arxiv.org/html/2408.05524v1)

§3–4/Alg. 1、Fig. 4 用多次 query 的语义成分对照积累不一致见证，再在所示 HNSW 中剪相似边，使下一次查询也消费改变后的索引，不等单次 rerank 或删除原文。§5 与附录 C 在有限问答和 Flat/HNSW/IVF 配置做 top-k 及规则对照；不同索引不能共享同一“剪边”实现推断。长文本判错、规则手工性和共享索引的回滚/完整读域未证；线上更新不能只凭问答均分批准。

### [P3: A Policy-Driven, Pace-Adaptive, and Diversity-Promoted Framework](https://arxiv.org/html/2408.05541v1)

§4/Alg. 2 在训练后用当前策略重估难度、随阶段扩课程，再用 DPP 缓解所选数据过同质；难度是模型相关，不是样本固有等级。§5 RQ4–5/Tables 1–3 使用 LoRA/4-bit 路径的 APPS 和 MATH 子集，在每轮固定训练样本数和三类模型中做对照；T3 只分离加入 DPP 的效果，不比较全部评分/选样成本或授权所有任务收益。此处取良性算法任务的训练人口、准确率和成本，未读取安全任务材料。

### [Speculative Diffusion Decoding](https://arxiv.org/html/2408.05636v1)

§4/Alg. 1 将离散扩散块接 AR target 验证；作者草案可能由并行 greedy 得到，不能把任意位置的 diffusion softmax 当完整前缀条件 proposal 来宣称严格采样无损。§5/Tables 1–2 用双 A100 80GB/CUDA 11.8/FlashAttention，SEDD‑Small 90M 比 GPT‑2 86M，target 是 GPT‑2 XL 或 GPT‑Neo，CNN/DM、OpenWebText、输出 1,024 tokens、温度 1；草稿 40/45 vs 5，接受比例下降也可让每轮交付更多。walltime 仅属该离线比较；实际服务并发和 SLO 不适用，批量和计算精度未明确披露。§6 缺共同 tokenizer 之外与较强 tree/多分支对照。Ch48 已区分同一 prefix 的实际 proposal、target 提交权及预算。

### [Eigen Attention](https://arxiv.org/html/2408.05646v1)

§4/Table 1 在代表性激活上求 SVD，按层约束注意力误差选 rank，将较低维的 K/V 放入缓存；RoPE 需要先区分旋转前表示与计算坐标，不把同一投影机械放到所有模型位置。§5/Tables 2–4 分开能力、语言困惑度与每 attention layer token-generation latency；Fig. 3 固定 2,048 token 后再对低秩结果量化，缓存容量下降有质量代价。没有将模块延迟改写成生产请求净速。Ch45 已把沿特征的近似、量化位宽与 token 轴及全链回归分账。

### [Efficient Diffusion Transformer with Step-wise Dynamic Attention Mediators](https://arxiv.org/html/2408.05710v1)

§3 用 32 个样本的 JSD 观察 DiT-S/2 随时间步的冗余变化，§4 以两次经 mediator 的注意力代替直接 Q–K，再按预调 schedule 增减中介数量。§5/Figs. 2–4、Tables 1–3 比较静态/动态与原 DiT/SiT；ImageNet 256×256 的 FID/FLOPs 改善绑定采样、guidance 和网络规模。固定中介大小时的复杂度与全部去噪墙钟不同，保留训练/选择和小样本冗余估计的费用。

### [Defining Boundaries: A Spectrum of Task Feasibility for LLMs](https://arxiv.org/html/2408.05873v1)

§2 在四种预设不可行任务类型中构造可行/不可行提示，测试模型报告的置信度，不从回答语气推任务可行。§3/Tables 2–4 比较可区分性、校准及较长指令，并以 GPT‑3.5 改造一部分题源复测；§4 的拒答微调仍有有用性取舍。题目由有限生成器/标签定义，不能代表真实工具权限或运行时环境；高区分度也不等置信可做外部执行 gate。

### [HiCCL](https://arxiv.org/html/2408.05962v1)

§3–4/Table 2 把数据搬动、归约与同步拆成可组合阶段，按 rank 对应的分层 tree 切 collective，再尝试多 rail striping、环树和 pipeline；不改 reduce 的数学接口。§6 在 Frontier、Delta、Perlmutter、Sunspot 的大消息下比较原生 MPI/vendor 库，5 次 warmup、10 次测量，量的是所有 buffer 可重用前的有效带宽。结果依赖节点/NIC、后端互操作、消息长和 pipeline 深度，不能替 LLM 训练 step/P99 或 bitwise 对照。Ch36 已有 topology/rail、collective 次序、chunk 费用与端到端条件。

### [LUT Tensor Core](https://arxiv.org/html/2408.06003v1)

§II-C、III 把建表与重用拆开：融合前置 activation 变换、重解释低位权重/表对称，延长 tile 提高同表访存复用，再用 bit-serial 指令覆盖多位宽。§IV-A–F 的电路对照是 28nm 综合、kernel 与模型对照是所选硬件模型/编译与 shape，不是量产 GPU 同配置测试。软件端 Table I 中融合只减建表增量，不等无开销；表量化需保留独立 PPL/任务回归及精度格式。已有低位 GEMM 替代路径不以该硬件结果作为默认。

### [ControlNeXt](https://arxiv.org/html/2408.06070v1)

§3.2–3.3 将完整控制副本换成轻分支，并以跨分支归一协调控制和主干特征的分布；由零起点换成直接梯度路径不是保初始行为完全不变。§4/Figs. 3–4 与 Tables 1、4 的训练曲线和相对参数量限受测 UNet、注入位置和图像/视频控制，统计没有计入 VAE 与 encoder；主干更新与控制模块可以共同改变曲线，不强归因单一归一化或推广为总成本下降。

### [CogVideoX](https://arxiv.org/html/2408.06072v1)

官方 CS 榜 New #401 的 08-13 与 v1 的 08-12 提交不同；[项目记录](https://github.com/zai-org/CogVideo)将 08-06 的 2B/因果 VAE 与 08-27 的 5B 权重分开。§2.1/Fig. 3 的 3D VAE 约 4×时间、每空间轴 8×；跨时间片不是每片独立从头 padding，而是一次只传该层因果卷积所需的前片历史。短视频学习后仍需长视频 context-parallel 微调，不由空间外推推时间外推。§2.2/Figs. 2/4c 的 text/visual AdaLN 独立、joint attention 公共，附加专家 MLP 未体现收敛优势；不误称成稀疏 router，也不把视频运动指标当真实因果 dynamics 或纯 codec 消融。§4 评价包含作者 5B 实验，不能倒推出权重已当日披露。

Books 只更新 [Ch23 状态操作、增量与版本兼容](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#状态操作增量与版本兼容须另验)的一段：逐层单向历史窗口、padding/stride 身份、交换与激活成本；既有前后段分别讲状态等价与时间倒序，没有把 codec 的因果性迁移成 denoiser 可流式提交。Ch24/25 不重复写。

### [Stable-BC](https://arxiv.org/html/2408.06246v1)

§IV-A–C 将专家轨迹附近的误差动态与行为克隆监督共同考虑。在完整动力学可知时检查局部稳定；缺外部状态动态时只能在有界环境误差与本体条件下做弱保证。§V–VI 的有限仿真及 Franka 气垫球小任务提供示范量和回归比较，不批准开放世界、真实系统安全或整条 VLA 行为稳定。

### [Anchored Preference Optimization and Contrastive Revisions](https://arxiv.org/html/2408.06266v1)

§2–4/Fig. 3：DPO 只确定两侧相对 log-ratio 的差，APO-zero 提升优选、压低劣选的直接压力；APO-down 也直接压优选，但对劣选施更强相对压力的目标不能推出每个样本概率一定按配方更新。CLAIR 以同一回答修订使差别较聚焦，不保证改写或偏好标签为真。§5/Tab. 2/Fig. 4：Llama‑3‑8B‑Instruct、18 epoch、8×H100、多个数据来源，相比 DPO 某些数据/目标组合反退；best checkpoint 与跨 epoch 均值不混用。Ch34 已明确 relative margin、输出锚、逐侧约束和共享参数边界。

### [Body Transformer](https://arxiv.org/html/2408.06316v1)

§4/Fig. 2 用自连接加本体邻接遮罩，每一层只能看到一跳，深层才逐步传播较远消息；局部观测、动作映射由本体指定。§5 的模仿、强化学习和单个 Unitree A1 演示不是统一样本或安全证明；Fig. 6 的稀疏 runtime 来自 CPU NumPy 单头/单样本，不能赋给通用 GPU FlashAttention。所测“身体形态就是信息约束”不保证跨本体迁移或全局联动信息在固定深度可达。

### [Can We Rely on LLM Agents to Draft Long-Horizon Plans?](https://arxiv.org/html/2408.06318v1)

§2–4/Tables 1–3 只在 Sole Planning（必要标注参考给定）比较 context scrubbing、示例数、反馈修订和 FAFT；GPT‑3.5 的更多示例和自评修订都不稳，Llama‑3‑8B 的反馈监督依赖受控训练和可判约束。改进、持平、退步分别统计；不推为在线自动行动、普适 self-refine 或跨任务约束满足。Ch79 已将反馈作为提议、独立验收才有 incumbent 接受权。

### [VisualAgentBench](https://arxiv.org/html/2408.06327v1)

以[作者更新](https://github.com/THUDM/AgentBench/blob/main/README.md)确认 08-13，同族与 arXiv 只计一次。§5–6/Figs. 4–6 只取良性模拟中视觉标签/观察表达与完成、规划错误的分责；辅助对象标签给模型额外观察，不把收益归给不变设置下的规划。多任务微调与直接 API 的预算不同，较早 VAB‑Mobile 图与主表不是同版。未检查外部访问、自动任务执行或任何漏洞场景，不以成功率给真实环境授权。

### [FastFiD](https://arxiv.org/html/2408.06333v1)

官方当日榜 New #514 确认该版公开，ACL 原件为同族且仅月级记录。§3/Fig. 2 将检索 passages 完整编码，在 encoder 输出上做句选择，并提前用同一选句读域训练 decoder；不像先少召回文档，降的是解码输入而非全部计算。§4–5/Tables 2/5–8 固定 T5/FiD 对照与 NQ、TriviaQA、ASQA，另测 decoder-only 选择缓存；质量小退、已召回正确证据与数据切片限制归因。计的是离线每题平均模型推理时间，不是检索全链；实测硬件与推理精度未明确披露，在线并发和 SLO 不适用。

### [Benchmarking Cognitive Biases in LLMs as Evaluators · v2](https://arxiv.org/html/2309.17012v2)

vs [v1](https://arxiv.org/html/2309.17012v1)：已有六类现象和人评，不重新给 benchmark 采纳。v2 §5.2、Appendix B.1–B.5/Tables 6/9–10 探索同提示的比例变化、平局和显著性；部分中间模型在允许平局时压到近全平，判别人口变化本身影响偏差分数。顺序检验的二比例假设不授给全部偏差维度；长度和真实质量、self preference 和候选构成仍会混，Baseline 模型/评分变化不能当稳健因果。

### [LongLLMLingua · v2](https://arxiv.org/html/2310.06839v2)

vs [v1](https://arxiv.org/html/2310.06839v1)：原版已有疑问条件压缩、重排及 token 恢复。v2 App. C.3–C.6/Tables 5–8 新增 LongChat‑13B‑16K、ZeroSCROLLS、MuSiQue 和 LooGLE；多跳 QA 的去噪受益与 summary、few-shot 或长链压缩的变化不可合并。要固定压缩/重排、原 prompt 和模型窗口，也要计压缩器费用；额外数据只支持这些消费者，不把相关内容丢失写成无损。

### [On the Impact of Calibration Data in Post-training Quantization and Pruning · v2](https://arxiv.org/html/2311.09755v2)

vs [v1](https://arxiv.org/html/2311.09755v1)：原版已有 seed/语料敏感性。v2 §3.3/3.6、§4/Fig. 2、Tables 1–2 以五个语料来源各 10 不重叠集合，每集 128×2,048 tokens，扩到九个 LLaMA/Vicuna/OPT，比较 GPTQ/AWQ/SparseGPT/Wanda，单 A100 80GB。Perplexity 与 zero-shot 能力不等同；置换抽样比较受固定格式和压缩目标约束，部分方法/模型对选样不如其他敏感。不能以原始模型拟合好坏或校准来源单一选择下游质量，也不推出生产 kernel 速度。

### [A mathematical perspective on Transformers · v4](https://arxiv.org/html/2312.10794v4)

vs [v3](https://arxiv.org/html/2312.10794v3)：v4 §4–6 与 Appendix B 扩大对自注意力粒子系统的讨论：Theorem 5.1 的大逆温/低维一般初值条件，与已知的高维长时收敛结果（Theorem 6.1）及 `d ≥ n` 时可非常慢的指数速率（Theorem 6.3）分开。梯度流、受限权重与球面动力学，不是训练好 Transformer 的一般层映射；亚稳多聚簇不是最终不收敛的例子，更不直接解释真实 LLM 质量或注意力 collapse 的频率。

### [MambaByte · v3](https://arxiv.org/html/2401.13660v3)

vs [v2](https://arxiv.org/html/2401.13660v2)：v3 Table 3 同一 PG19 的 1.03B 子词 Mamba 行由 150B 改列 600B effective bytes，表中 972M MambaByte 仍为 150B。§5.2 另述近似计算匹配时二者 PPL 接近，以及子词模型进一步训练的收益有限；不能把表中两行的字节数当作同预算的直接证明。长度外推与字节级草稿机制不是本次新增；训练字节数、估算 FLOPs 与实际延迟不可互换。

### [Decoding Speculative Decoding · v3](https://arxiv.org/html/2402.01528v3)

vs [v2](https://arxiv.org/html/2402.01528v2) 的 greedy 对照，v3 §4.2/Table 3 补 temperature 0.5 和 1 下多任务的 NoFT‑Wide‑796M 与原 draft 路径。保留 target/draft 配对、采样规则、接受进度和 walltime 四项：较快 draft 可抵掉部分接受损失，不证明小模型/宽浅模型总优，也不能由随机采样表证明每个实现无损。Ch48 已区分 draft 花费、接受进度和提交分布。

### [Q-Bench+ · v2](https://arxiv.org/html/2402.07116v2)

vs [v1](https://arxiv.org/html/2402.07116v1) 的单图/图对、软分数和 prompt ensemble，v2 Table VI 与附录 Tables VIII/IX/XIII 新增特定描述任务的 GPT 与人评一致性、闭集 likelihood 对 prompt-failure 的影响及 yes/no 切片。对照中的 base API、格式约束与模型不同，不是同一个 judge 能无条件替代人工，也不是修正一项得分就提高端到端视觉能力；arXiv 的 v2 overlap 标记属已有同源基准，不重报原包。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言，取得下列原件或恢复授权后只重开对应来源或材料：

- 本窗外部保留项：Anthropic、Z.ai、Seed、文心、MiniMax 的当日官方目录见 §2。现有可见切片不用于断言无缺漏；只在取得与目标日对应的原档、可信分页或具名作者正文时定点重开。Z.ai 的目录局限不影响已有 arXiv 原件支持的公告日和证据。
- 腾讯混元及用户指定暂停材料不进入来源检索、候选或 Books。不以同族转载、镜像或查找替代；只有明确恢复授权才重开。
- 本窗外后续事件：CogVideoX 的 08-27 5B 工件及 10 月改版不复用 v1 日期；MLCommons 两篇 08-28 公告不是 08-13 新评测。报告之外未新增扫描任务。
- 本窗无其他可执行待办；上列保留项不支撑候选、Books 或无遗漏结论。

## 6. 复核

复核者：/root（非报告作者）
结论：通过

独立核对 14 个每日入口和三段官方原榜的日期、主题止点及触发范围，逐项对账 32 个家族的日期、精确版本、证据、审阅档及 Books 处置；7 个修订只看实质差额，不重新评分。抽查范围外（05233、05314）、相关但无独立增量（05344、05517、05568、05781、06273）、暂停范围及修订（Infini-attention、TTT、MoMa、Judging the Judges），未逐项复审宽榜。重点复查 SWE-bench 新人口与正式出版去重、CDIT/P3/可行性题的核心对照、MambaByte 两版 Table 3 与 §5.2（已区分表中资源点和正文计算匹配说法），并限定推理时间数据的实验条件。实检 Ch23 前后段与 v1 的单向 halo、stride 相位和不等价边界，未运行论文工件。V3 校验及差异空白检查通过；§5 保留外部边界。
