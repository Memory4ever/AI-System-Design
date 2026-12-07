# Daily Research — 2026-08-18

**规范：** V3
**窗口：** 2026-08-17T09:00:00+08:00 ～ 2026-08-18T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复授权保留旧滚动窗及有效结果，仅补查前一个北京时间自然日。
**补充窗口：** 2026-08-17 ～ 2026-08-17
**冻结候选日期：** [补查前原稿](../_sources/daily-20260818/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:38:04+08:00

## 1. 结论

旧滚动窗结论保留：当时检查 14 个每日来源。arXiv 按官方 `new` 公告归属得到 1,151 个去重身份；从批次首项 `2608.14550` 到末项 `2608.16889` 完成旧窗扫描，最终保留 24 个材料家族。更早版本的 3 项曾以提交时刻代替公开时刻；SkillEffect 属于 8 月 19 日，不在这 24 项内。

旧窗形成三条演进：Serving 从静态指标和统一分页转向 workload、硬件、Agent 拓扑与 state identity 联合决策；训练与 Agent runtime 从只恢复进程演进为同时恢复模型可见上下文、KV 与环境副作用；kernel、量化和并行优化都要求 correctness gate 与 artifact identity，而不能只比较吞吐数字。24 项均完成与分数相称的证据审阅，未发现候选版本被 withdrawn。9 项长期机制已经写入 Books，14 项由现有章节实质承载，1 项仅保留日报。

补窗另有 **32 个新家族**（31 篇精确 v1 论文、1 项 Qwen Code release），均完成必要证据审阅；邻日报已经审过的 16 个 exact-v1 家族只去重，不搬正文与 Books。新增证据最影响三项选择：重复率随模型增大应固定总 tokens 还是 tokens/参数、低精度重建该在初始化还是每步调整、Agent 串行时间/评测重复次数减少后是否真的降低全链成本。新增 1 项已整合至 Ch28，6 项由既有 Books 机制承载，25 项只保留为有限证据。DataCite 的 988 个登记是发现底盘，不是新候选数；未能定日的早提交材料和混元动态目录不进入该统计或完整性断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及官方 News RSS 1,421 项读到页末；BJT 08-17 三项为政策、机房投资与防御原则，没有独立技术机制/受控对照入选 | 已检查 | 无 |
| SRC-ANTHROPIC | 官方 Research 日期序列跨 08-13 与 08-18；08-17 Transparency Hub 为既有 cards 导航与摘要，不另计新技术报告 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind News 第 2 页及 Google Research Publications 年份检索；Google Research RSS 100 项页末，当日一项健康领域应用排除 | 已检查 | Publications 年份索引只作主题发现，不替代日精度的原件 |
| SRC-META-AI | 官方 Research、Publications 第 2–3 页和 Newsroom August 第 1–2 页；可见日期夹界到 08-04，未见本窗同主题新正文 | 已检查 | Publications 非严格日期序列 |
| SRC-QWEN | 作者文章 API 中英各 41 条；作者模型索引前 100 项；核 Qwen Code 0.21.12、同日 nightly 与 0.21.13 的精确 commit 祖先，保留稳定升级及新增工作树正确性 | 已检查 | GitHub REST 列表受 rate limit；具名 release 与 tag 可得 |
| SRC-DEEPSEEK | 官方 Updates / Research 夹界 08-13、08-21；08-17 价格生效不是既有 V4-Pro 说明的新公开事件 | 已检查 | 无 |
| SRC-MOONSHOT | Kimi Platform Blog、作者研究导航、模型索引 20 项；Kimi CLI 具名版本夹界 07-16/09-02，[Kimi Code 官方 changelog](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-37-0-2026-08-18) 另夹界 08-14/08-18 | 已检查 | 当前平台 Blog 非完整历史目录 |
| SRC-TENCENT-HUNYUAN | 旧窗已存“全部”目录历史判断；本次原 Research 动态目录已有明确平台停止，不重新访问 | 受阻 | 目标补窗没有可用的合法同日目录原件，不记零命中 |
| SRC-ZAI | 官方 Research 可见条目及 API 发布说明夹界 08-14、08-18、08-26；08-17 附件创建不是 08-14 技术正文新发 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Research / Blog 可见索引与 Publications 当页夹界 08-12 与 08-18；作者模型索引 63 项 | 已检查 | 当前 Blog 历史日期切片不完整 |
| SRC-BAIDU-ERNIE | 技术博客与作者 Research 目录；作者模型索引 39 项跨窗，无同日创建线索 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | Paper 及 Blog 可见卡片、推理优化原文日期和作者模型索引 30 项；未见目标窗内新事件 | 已检查 | 未找到可用完整带日期的 Blog 历史列表 |
| SRC-MINIMAX | 中英文 Blog 日期序列、Agent Tech Blog 可见列表及作者模型索引 24 项；Music 3.0 是 08-13 | 已检查 | Agent 技术博客可见日期只到 09-19 |
| SRC-ARXIV | 旧窗公告清单与结果保留；补窗扫描日期限定登记 10 页及官方 12 类同期标题切片，先去重邻日报 16 个 exact-v1；31 个新增 v1 已闭合日期和审阅 | 受阻 | 一组早提交版本只有跨日的可能公告区间，见 §5；无相符的日公告原件，不计为零 |
| 补检：[oMLX 具名发布及问题](https://github.com/jundot/omlx/releases/tag/v0.6.0) | 核 0.6.0 及 #2775 的各自原始日期 | 已检查 | 均窗外，见 §5 |

见[补窗来源、查询边界与原字段](../_sources/daily-20260818/SUPPLEMENT_20261121.md)。未触发固定的按需来源；具名外部线索只定点检查，不扫周频组。

## 3. 候选与判断

旧候选的公开时间保留原官方 `new` 时段，不是作者提交时间。随后新增行使用经独立来源或 v1 公告区间联合核实的北京时间自然日。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CacheCraft](https://arxiv.org/html/2608.14555v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | correctness-gated program search 寻找 KV eviction scorer；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Agentic Kernel Optimization](https://arxiv.org/html/2608.14560v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 将 kernel 生成约束为 correctness、anti-hacking、profiling 闭环；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [HW-Router](https://arxiv.org/html/2608.14575v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | queue、KV、TTFT/TPOT 与设备状态联合路由；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [CacheScout](https://arxiv.org/html/2608.14624v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | Agent 转移图预测固定前缀复用并联合 eviction/prefetch；3 + 3 + 2 = 8 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Belayer](https://arxiv.org/html/2608.14635v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 分离 GPU worker 与环境恢复并维护 prefix consistency；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-CHECKPOINT，[Ch35](../../../../books/part-04-training-system/35-checkpoint.md) |
| [AGENTCHAOSBENCH](https://arxiv.org/html/2608.14680v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 成对正常/故障 trace 定位跨组件 runtime fault；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-MONITORING，[Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md) |
| [The Recall Trap](https://arxiv.org/html/2608.14838v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 固定 context budget 下 recall 上升可降低任务成功；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Wide-Area Distributed Inference Co-Design](https://arxiv.org/html/2608.14967v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | KV 迁移、重算、压缩、routing 与 WAN capacity crossover；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-KSERVE-TOPOLOGY，[Ch53](../../../../books/part-05-inference-system/53-kserve-llm.md) |
| [P-PAS](https://arxiv.org/html/2608.15171v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | token budget 成为 prefill/decode pressure 的闭环变量；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [AgentR](https://arxiv.org/html/2608.15264v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | intent、query、assessment 变为可恢复 workflow artifacts；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [ExactMoE](https://arxiv.org/html/2608.15383v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 保持 top-k 语义，以 host W4 expert bank + GPU slot cache 管驻留；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Q-First](https://arxiv.org/html/2608.15473v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 调整依赖图以重叠 memory-side KV sweep 与 compute；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-PD-DISAGGREGATION，[Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [FlashQuant](https://arxiv.org/html/2608.15531v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 融合 dense low-bit GEMM 与 sparse outlier path；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [DeltaLog](https://arxiv.org/html/2608.15533v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | dense base + bounded update log 延迟物化 recurrent state；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [GraniKV](https://arxiv.org/html/2608.15584v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | shared prefix 与 private suffix 使用不同分页粒度；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-PAGED-ATTENTION，[Ch47](../../../../books/part-05-inference-system/47-pagedattention.md) |
| [KV-Rescue](https://arxiv.org/html/2608.15797v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 用小模型 full-context steps 修补 eviction 信息缺口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Bounded Agents](https://arxiv.org/html/2608.15888v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | delegation chain 累计收紧 scope、budget 和历史约束；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Aborted but Not Forgotten](https://arxiv.org/html/2608.15939v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | transcript rollback 不等于 model-visible KV rollback；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [KV-Pipe](https://arxiv.org/html/2608.15943v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | cross-layer KV sharing 成为 Pipeline balance 的结构旋钮；3 + 2 + 2 = 7 | 深入完成 | 整合：TRAIN-PIPELINE-PARALLEL，[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) |
| [Pallas](https://arxiv.org/html/2608.16477v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | handover 前预测并拆分 prefix recompute/suffix migration；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [The Working Set of a Coding Agent](https://arxiv.org/html/2608.16630v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 将失败归因于耦合事实不在可用 working set；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [LM Head Gradient Bottleneck](https://arxiv.org/html/2608.16671v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | causal intervention 区分梯度几何压缩与有害瓶颈；3 + 1 + 3 = 7 | 深入完成 | 仅报告：受限负结果 |
| [ClawGym II](https://arxiv.org/html/2608.16798v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | opaque harness 调用重建为 trajectory tree；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Proteus](https://arxiv.org/html/2608.16844v1) | 2026-08-18T08:00:00+08:00 ～ 2026-08-18T09:00:00+08:00 | 随上下文推进逐步解锁 memory capacity；2 + 2 + 3 = 7 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Qwen Code v0.21.13](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.13) | 2026-08-17 | 稳定升级新增 PR 工作树会话租约，把并发占用和清理交给同一所有权规则；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Ontology-Grounded Project Memory for Coding Agents](https://arxiv.org/html/2608.13662v1) | 2026-08-17 | 对比关系型 supersession、否定与集合完整性，分辨检索与可判查询；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定代码文档与实现对照 |
| [Second Thought: Reasoning in Parallel as LLM Agents Act and Observe](https://arxiv.org/html/2608.13667v1) | 2026-08-17 | 利用 action/observation 等待窗口，把只读推理分支移出串行 critical path；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Coverage Aware Active Evaluation for Failure Discovery with Paired Systems](https://arxiv.org/html/2608.13719v1) | 2026-08-17 | 先用目标样本校正 proxy 风险，再在支持域内选择多样故障样例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对所测执行/仿真配对的诊断 |
| [Capacity-Dependent Effects of Data Selection for Reasoning](https://arxiv.org/html/2608.13721v1) | 2026-08-17 | 固定题目下按样本似然选监督，其优劣受学生与训练时长交互改变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限数学 SFT 对照 |
| [A Barrier-Free Synchronization Algorithm for Multi-Engine AI Accelerators](https://arxiv.org/html/2608.13757v1) | 2026-08-17 | 动态循环次数转为每条依赖的就绪阈值，取代不必要的全引擎屏障；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Trainium ISA 与可分配依赖范围 |
| [Amplified Does Not Mean Predictive: Reasoning Behaviors in Thinking Models](https://arxiv.org/html/2608.13760v1) | 2026-08-17 | 分开推理痕迹的出现频率与条件正确率，揭示外显犹豫不是校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有 judge/模型配方混因的观察 |
| [VoiceChat-TTS: A Low-Latency Continuous Speech Synthesis Model for Interactive Agents](https://arxiv.org/html/2608.13831v1) | 2026-08-17 | 中断与沉默进入连续语音生成协议，下一轮不清空模型状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 TTS 路径与音频预算 |
| [Exploring High-Bandwidth Flash for Modern LLM Inference](https://arxiv.org/html/2608.13868v1) | 2026-08-17 | 用容量与读带宽/写耐久联合约束反证“更大即可满足 TPOT”；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型化而非物理设备证据 |
| [MemoryLake on MemoryArena: A Matched Study of Agent Memory Backends](https://arxiv.org/html/2608.13883v1) | 2026-08-17 | 换完整 memory backend 后部分域改善、两个域整体成功率近零，区分 recall 与运行闭环；2 + 1 + 2 = 5 | 标准完成 | 仅报告：组合替换、有限匹配系统样本 |
| [Agentic Transaction: Towards ACID-Compliant Agent Systems](https://arxiv.org/html/2608.13900v1) | 2026-08-17 | 将数据 Agent 的探索、验证和更新做成独立事务步骤，并测试去除组件的影响；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [When Personal Memory Has No Single Answer: Evaluating LLM Agents under Irreducible Conflict](https://arxiv.org/html/2608.13921v1) | 2026-08-17 | 把不可消解冲突与唯一真值分离，Oracle/pipeline 成对测试定位冲突证据丢失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成冲突与 rubric 对照 |
| [BICPO-VLA: Behavior-Identified Continuation Preference Optimization](https://arxiv.org/html/2608.13924v1) | 2026-08-17 | 同一意图下按实际接管状态比较续接动作，而不是只压低推理时延；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测异步机械臂场景 |
| [Post-training Quantization for Hybrid Iterative Generative Models](https://arxiv.org/html/2608.13932v1) | 2026-08-17 | 区分通道异常值与迭代放大，校准再覆盖步间动态误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：W8A8 图像生成的受限量化路径 |
| [HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/html/2608.13951v1) | 2026-08-17 | 记录同题不同 harness 的可验证 sibling 差分，区分当前覆盖与训练数据产出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只验证一轮、不证明递归增益 |
| [How retriever redundancy and diversity impact RAG effectiveness](https://arxiv.org/html/2608.13956v1) | 2026-08-17 | 等深度比较复制、改写和异载体证据，分辨重复与互补；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [QUASAR: Lowering the Loss Floor of Quantization-Aware Training with Loss-Aware Reconstruction](https://arxiv.org/html/2608.13966v1) | 2026-08-17 | 在 STE 回路每步重选量化重建，而非只在初始化校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定预算 QAT/QAD 的条件性证据 |
| [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://arxiv.org/html/2608.13987v1) | 2026-08-17 | 一套同权重循环前向的恢复证据区分正确加载、内存峰值与工具调用回归；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：INFER-PREFILL，[Ch43](../../../../books/part-05-inference-system/43-prefill.md) |
| [Beyond Text Conditioning: A Systematic Study of MLLM-DiT Fusion for Video Generation](https://arxiv.org/html/2608.14043v1) | 2026-08-17 | 比较离散视觉条件、隐式连接与 prompt 改写，显示中间表示与注入位置是独立旋钮；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Qwen3-VL + Wan 的有限桥接对照 |
| [Evolve Vision-Language-Action Model into an Agent with On-the-fly Tool-use](https://arxiv.org/html/2608.14047v1) | 2026-08-17 | 让能力模块处理局部识别，系统比较纯 reasoning 与可调用感知时的数据代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限灵巧操作，不认证泛化或安全 |
| [Scaling Domain Data Repetition in LLM Pretraining](https://arxiv.org/pdf/2608.14071v1) | 2026-08-17 | 比较固定总 tokens 与固定 tokens/参数的尺度切片，重复率方向不同；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账) |
| [Regime-Conditional Verification: Correctness Estimation for Adapting and Monitoring Safety Classifiers](https://arxiv.org/html/2608.14089v1) | 2026-08-17 | 以独立的策略一致性验证头和标签预算决定只校准还是重训分类器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御评估与有限漂移证据 |
| [SPARGen: Unifying Spatial Perception and Reasoning through Native Multimodal Generation](https://arxiv.org/html/2608.14138v1) | 2026-08-17 | 共用生成主干但分开紧凑 token 与稠密几何读出，检查跨任务监督转移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务组合与专门基线不完全等条件 |
| [Self-Supervised Visual On-Policy Distillation](https://arxiv.org/html/2608.14144v1) | 2026-08-17 | 用原图教师对照增强视图学生构造监督差异，检验对称与去相关反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像感知 OPD，非无成本学习 |
| [QuaSAR: Quantization Compensation via Stable Activation-Aware Rank Truncation](https://arxiv.org/html/2608.14149v1) | 2026-08-17 | 区分补偿本身无益与 Gram 矩阵病态致求解失败，改用截断逆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限视觉模型 PTQ 反例 |
| [SimpleOPD: Simple Tokenizer-Agnostic On-Policy Distillation for Long-Context Reasoning](https://arxiv.org/html/2608.14277v1) | 2026-08-17 | 以相同文本 span 做部分逐 token 对齐，再独立控制终止和发散；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定长证明蒸馏与验收约束 |
| [Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](https://arxiv.org/html/2608.14290v1) | 2026-08-17 | 分开共享 FFN 权重与迭代 attention，测试数据/输出长度取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重构架构下不能隔离因果的作者对照 |
| [Local and Global Regimes of Geometric Complexity in Language Model Representations](https://arxiv.org/html/2608.14361v1) | 2026-08-17 | 末词采样频度与近邻尺度能改变 intrinsic dimension 比较方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表征度量的有限混淆反例 |
| [Reflex: Enabling Fast and Predictive Vision-Language-Action Models for Reaction-Critical Manipulation](https://arxiv.org/html/2608.14379v1) | 2026-08-17 | 仿真时间不随模型暂停，分别比较同步停等与异步读取陈旧观测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控任务延迟切片 |
| [Knowing When to Stop: Bayesian Optimal Stopping for LLM Evaluations](https://arxiv.org/html/2608.14425v1) | 2026-08-17 | 以声明的精度和低成功率保护替换一律固定重复次数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Designing Reinforcement Learning for Diffusion Models: A Unified Path-Space View](https://arxiv.org/html/2608.14430v1) | 2026-08-17 | 从同一 SDE 目标导出反向轨迹与前向拟合的估计器差别，拆开方差、权重和采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：连续扩散假设及图像基线有限 |
| [You Only Pass Once: Answering and Abstaining Together in a Single Forward Pass of a Frozen Language Model](https://arxiv.org/html/2608.14465v1) | 2026-08-17 | 同一前向的 steering 改写 abstention 的读取状态，配对重建可部分消除干扰；2 + 2 + 2 = 6 | 标准完成 | 仅报告：基于特定冻结权重和持出对照 |

## 4. 证据与知识整合

### [CacheCraft](https://arxiv.org/html/2608.14555v1)

v1 将 eviction 限定为可检查 scorer interface，再以 cascade evaluator、输出不变量和 reward-hacking 诊断演化程序。RULER 4K/8K、两种 8B 模型只证明该搜索空间可行。Ch45 已覆盖 attention-aware signal、预算和漂移；LLM 只产生 proposal，已有覆盖。

### [Agentic Kernel Optimization](https://arxiv.org/html/2608.14560v1)

B200 与 FlashInfer-Bench 的三类 workload 采用生成、编译、profile、修复和 correctness gate；相对 PyTorch 的倍数不能外推。Ch49 已冻结 kernel、shape、hardware、数值与 correctness contract，Agent 不拥有验收权。

### [HW-Router](https://arxiv.org/html/2608.14575v1)

predictor 合并模型/input shape 与 queue、KV occupancy、GPU utilization、近期 TTFT/TPOT；受测 workload 的改善不证明跨集群稳定。Ch56 已要求 router 读取实时资源与 tail state，并在漂移时回退。

### [CacheScout](https://arxiv.org/html/2608.14624v1)

系统在线学习 Agent transition，不要求预先给 workflow DAG；预测只拥有 prefetch/eviction hint，不能改变 prefix identity。**已整合：** Ch45 在 recency/attention-aware eviction 后加入 semantic transition 分支，预测错误只浪费容量，identity validation 仍是 reuse gate。

### [Belayer](https://arxiv.org/html/2608.14635v1)

worker failure 验证 owner/GPU health 后复用 weight/raw arena 并按 prefix 重建 KV；environment failure 则恢复 filesystem/runtime 并协调 LLM context。Ch35 已承载两类状态与外部不可逆副作用边界。

### [AGENTCHAOSBENCH](https://arxiv.org/html/2608.14680v1)

五个 A2A/MCP 应用、十类故障与 275 条 trace 说明最终分数不足以定位 tool/model/guardrail/delegation failure。Ch67 已有 typed trace、跨组件因果链与 fault injection，保留为受限评价实例。

### [The Recall Trap](https://arxiv.org/html/2608.14838v1)

论文固定 12-slot context、模型和环境，只切换 per-file dedup；更高 gold-file recall 却降低两个模型的 issue resolution。**已整合：** Ch76 在“召回率不是最终目标”后补充 budget-conditioned evidence composition：检索单元、冗余、文件深度与 executor 搜索权共同决定成功。

### [Wide-Area Distributed Inference Co-Design](https://arxiv.org/html/2608.14967v1)

材料把跨站 KV 迁移与重算、压缩、locality routing、packet/optical capacity 放进同一 workload model；阈值依 70B、MHA/GQA 和链路假设。Ch53 已以 state size、recompute、network tail 和 locality 做选择，不写死数值。

### [P-PAS](https://arxiv.org/html/2608.15171v1)

vLLM 的 MBT 在低 pressure 时宜大、高 pressure 时宜小；相同阈值不能跨模型/SLO 外推。Ch56 已将 token budget 写成负载反馈变量，并保留 oscillation/starvation guard。

### [AgentR](https://arxiv.org/html/2608.15264v1)

PostgreSQL 持久化 intent、queries、assessment、gap 与 usage，BullMQ 只推进显式状态和 retry；技术栈不是必要条件。Ch81 已覆盖 durable state、idempotency、resume 与审计。

### [ExactMoE](https://arxiv.org/html/2608.15383v1)

所有 routed expert 以 group-128 W4、MARLIN-native 形式驻留 host pinned memory，GPU slots 缓存热专家；“Exact”不指数值等价。Ch54 已有 immutable weight tiering、slot identity 与 miss 成本。

### [Q-First](https://arxiv.org/html/2608.15473v1)

KV sweep 只依赖 query，因此作者交换 attention/FFN 使 memory-side sweep 与 compute-side block 并行；相对误差不证明任意 checkpoint 可透明换序。**已整合：** Ch55 增加“改变依赖图而非增加 in-flight sequences”的分支，并绑定训练/模型兼容性。

### [FlashQuant](https://arxiv.org/html/2608.15531v1)

W4 dense GEMM 与 sparse outlier SpMM 在同一 tile 融合，收益主要针对 memory-bound Decode；准确率、outlier pattern 与 shape 均受合同限制。Ch49 已把 mixed-precision subpaths、fusion 与数值验证归于 execution plan。

### [DeltaLog](https://arxiv.org/html/2608.15533v1)

完整 recurrent state 改成 dense base + bounded compact-update log，并周期 merge。**已整合：** Ch45 分离逻辑状态、物理增量日志与 materialization epoch；cache identity 必须包含 base version 和 log prefix。

### [GraniKV](https://arxiv.org/html/2608.15584v1)

HOT pool 为 shared prefix 保留连续大粒度，COLD pool 为 suffix 使用 token-level allocation。**已整合：** Ch47 从 uniform page 演进到 region-specific granularity；代价是双 allocator、迁移和 fragmentation accounting。

### [KV-Rescue](https://arxiv.org/html/2608.15797v1)

小型 full-context helper 的步骤与被 eviction 的大模型 interleave，改变生成路径而非恢复被删 KV，收益依额外 compute。Ch45 已覆盖 lossy eviction 后的 recompute/helper/quality fallback。

### [Bounded Agents](https://arxiv.org/html/2608.15888v1)

APC 沿 principal chain 累积 scope、budget 与 prior actions，sub-agent 只能缩权；形式化 closure 不证明工具都 enforce。Ch72 已写明 delegation attenuation 与 action history authorization。

### [Aborted but Not Forgotten](https://arxiv.org/html/2608.15939v1)

same-token/different-cache audit 固定决策 tokens，仅改变 stale KV 是否重建。**已整合：** Ch45 加入 rollback consistency：commit cursor 同时约束 transcript、KV pages、prefix hash 和 speculative branch；无法证明时重建 committed prefix。

### [KV-Pipe](https://arxiv.org/html/2608.15943v1)

tail-first cross-layer KV sharing 改变每层 FLOPs 并迭代降低 pipeline imbalance；它是模型结构改动。**已整合：** Ch38 增加“先改 partition，再改 per-layer work”的分支；checkpoint 不可改时仍使用标准 PP。

### [Pallas](https://arxiv.org/html/2608.16477v1)

handover 前在目标重算 stable prefix 并迁移 evolving suffix；预测错误、竞争和重规划会制造负载。Ch45 已写入预测式迁移、residency hint 与 identity fallback。

### [The Working Set of a Coding Agent](https://arxiv.org/html/2608.16630v1)

七模型五 harness 的 supply/withhold 实验显示缺失依赖事实时 Agent 常编造，更多 token 无法修复，陈旧 convention 甚至更差。**已整合：** Ch75 把 dependency working set 作为 context selection 目标，并在写动作前校验耦合事实可用。

### [LM Head Gradient Bottleneck](https://arxiv.org/html/2608.16671v1)

backward-only intervention 保持 logits 与 LM-head update，只降低回传 rank；几何压缩有损，但 forward factorization 更有害，辅助反馈未超过 tuned backprop。规模限于 WikiText-2 小模型，只作为对强因果断言的反证。

### [ClawGym II](https://arxiv.org/html/2608.16798v1)

model-boundary proxy 捕获 opaque harness 调用，按 prefix tree 恢复轨迹并适配 PPO/GRPO；sandbox、retry、retokenization 与 shared terminal reward 限制已在 Ch33 写明。

### [Proteus](https://arxiv.org/html/2608.16844v1)

早期 bottleneck 强制压缩，随后随时间解锁 memory capacity，减少早期 token 占满状态。**已整合：** Ch22 在 fixed-capacity memory 后加入 capacity scheduling；短上下文或早期细节必须无损时静态容量仍合理。

以下为 08-17 补窗新增证据，和上方冻结原窗分开。性能与质量数字仅属作者对照；未复现。关键未披露的硬件、运行精度、并发或 SLO 不补造。

### [Qwen Code v0.21.13](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.13)

这是稳定制品的升级事件，[npm](https://registry.npmjs.org/@qwen-code/qwen-code) `2026-08-17T02:10:18.724Z`；不是 #9156 的代码首次公开。精确 tag 比较表明 [#9156 的 `e7a7ac1`](https://github.com/QwenLM/qwen-code/commit/e7a7ac1bfb806ce6c74ade16d6e403783b1f421f) 不在前一稳定版，已在此前及同日 nightly，本日仅注明进入稳定轨；仍默认提示、可另启拒绝。独立新增正确性是 [#9211 的 `7091b8c`](https://github.com/QwenLM/qwen-code/commit/7091b8c76157501fab5761f96dafbc1612723456)（合并记录 `2026-08-17T00:48:00Z`），不在 0.21.12 或同日 nightly，确在 0.21.13。静态核租约服务、取件/清理消费与具名测试：同一个 PR 的新会话发现他人的有效租约则拒绝占用，清理按拥有者和生命周期释放，清理失败及非正常退出可能仍留下租约。这是本地同仓 PR 工作树的并发契约，不是跨主机锁、所有清理场景安全或默认拒绝全部外部变更，未运行原测试。Ch81「并行写入先声明 intent，运行中扩张 scope 必须重新 admission」已有 base revision、lease/writer fencing 与 worktree provenance 分责，不另改章。

### [Ontology-Grounded Project Memory for Coding Agents](https://arxiv.org/html/2608.13662v1)

v1 §§2–4：同一 CLI/模型跨条件，CodeGraph 单语料下将 typed records、原文搜索、BM25 扁平化及原生向量记忆分开。结构化路径在集合完整性、否定与 supersession 类题上明显占优，但 835 个结构记录并不等同 Mem0 的 553 项；真值有作者/结构查询参与，GPT-5.4-mini 三次 regrade 不是跨任务真人真值。证明受限语料下“按关系回答”和“语义相关”是不同验收，不证明专有引擎或 typed memory 普遍更优。

### [Second Thought: Reasoning in Parallel as LLM Agents Act and Observe](https://arxiv.org/html/2608.13667v1)

v1 Method 与 Experiments 的实计时、compute-matched 顺序实验及 Tables 1–3：工具仍由主线程执行；生成分支只读取已完成的 thought/context，在 observation 来时结合已经可得的分支建议。不把分支当新观察或动作权限。主线程少解码不等于请求端到端少付费：SWE-Bench Pro 四分支按作者 07-01 的 API 计价较基础增加约 66%–182%，且多个通过率差异不显著；等并发通道、平台限流和尾延迟未验证。Ch81 已把可撤销推测状态与观察/真实提交分离，这里给其空闲窗口的受限对照。

### [Coverage Aware Active Evaluation for Failure Discovery with Paired Systems](https://arxiv.org/html/2608.13719v1)

v1 §§3–6：目标环境小样本先学习 proxy→target 的局部残差，再用有覆盖支持的信息目标在“最可能失败”和“发现不同失败类型”之间分配昂贵试验。在 SIMPLER RT-1x 仿真配对下，仅追高风险的 BNN-CV 会反复找到相近失败；另有 proxy 与 target 失败不对应的反侧，不能把仿真失败直接搬到目标端。结论限于受测任务的故障发现比较；获取目标端标签仍需付费，不能据此认证真实部署安全或故障全覆盖。

### [Capacity-Dependent Effects of Data Selection for Reasoning](https://arxiv.org/html/2608.13721v1)

v1 §4、Tables 1–2、Appendix C 比较相同数学题的教师候选按学生似然分组；高似然组早期通常高，1.5B/3B 到五 epoch 仍较稳，7B 只在一些 checkpoint/子任务反转，8B 有更多持续反转但 GAOKAO 等仍是反侧。对照是 MATH12K 用公开教师、数学 pass@1（temperature 0.6）及披露的训练时长；最佳 checkpoint 和整条轨迹分开看，不能因不同家族和数据风格把参数量视为唯一自变量。仅报告对“用高似然排监督”的修正条件，不给通用难度配额。

### [A Barrier-Free Synchronization Algorithm for Multi-Engine AI Accelerators](https://arxiv.org/html/2608.13757v1)

v1 §§4–9、Table 2： producer 完成数和结构化循环实际进入次数确定 consumer 等待阈值，不必每轮 drain 所有 engine；依赖精确不代表资源免费。Trainium 2 单 Neuron core、固定 ISA 调度下，dropless MoE 循环上界动态、不能静态展开；测试三种配置为 barrier 基线的 0.87–0.88 倍时延，但手写 0.79–0.81 倍更优；FlashAttention 一例需要更多 semaphore/寄存器，对静态展开另有代码大小权衡。这是内核同步、不是整模型推理/框架速度；依赖手提取、Lean 只及给定执行模型和 per-loop 分配，不覆盖全部资源优化、ISA 或自动编译。

### [Amplified Does Not Mean Predictive: Reasoning Behaviors in Thinking Models](https://arxiv.org/html/2608.13760v1)

v1 §§3–5：对 15 个 3B–9B chat/thinking 变体在六项题集的 15,282 条可解析输出分别分析行为频率与条件正确率。表示不确定性频率提高却不稳定关联正确；不能把频率当可优化的因果信号。GPT-4o 标签员可见标准答案，置信校准标签与任务成败并不独立；输出长度、配方差异、排除不可解析样本也会改变条件人口。仅作为流程评分不能只数外显词的受限反证。

### [VoiceChat-TTS: A Low-Latency Continuous Speech Synthesis Model for Interactive Agents](https://arxiv.org/html/2608.13831v1)

v1 §§2、3.4–3.6、Tables 2–4：对连续上游 text-token stream 加明确中断/空白，声学模型保留历史，不把插话当 reset 后的独立 utterance。固定 PersonaPlex 文本的对照分离部分文本生成因素；controlled interruption 评价通过检测音频静音与残留，另列 RTX A6000 12.5 Hz 帧生成和 codec。强制静音只能收紧合成输出边界，不能代替上游分段、ASR、会话权限或端到端响应验收；质量与时延仅对披露的模式成立。

### [Exploring High-Bandwidth Flash for Modern LLM Inference](https://arxiv.org/html/2608.13868v1)

v1 §§III–IV、Table I、Fig. 3：相同 GPU 核假设下比较 HBM4、投影 HBF 与较低带宽变体，后者即使容量足以存放权重/KV，也会被 `TPOT=0.1 s` 限制可用 batch。写频繁的中间状态另留 HBM/SRAM；这与邻日报只输送不可变专家权重不同。读带宽、写耐久和配套 staging 均来自器件规划或模型，不是 HBF 整机实测、服务价格或生产 SLO。

### [MemoryLake on MemoryArena: A Matched Study of Agent Memory Backends](https://arxiv.org/html/2608.13883v1)

v1 §§3–6、Tables 2–5 固定同一 requested `gpt-5-mini` 别名、题目及大部分 harness，再替换完整 backend；Mem0 的 progressive 写入另有特例上限，成本也未匹配。五域中旅行规划全为 0，购物只有 long-context 一条 bundle 成功；MemoryLake 的渐进检索子样本较好不能据其单独全件跑结果推基线差。仅支持“对应用测跨会话交付并明确分母”，不隔离结构、写策略、额外读取和提示组装的贡献，不称 SOTA。

### [Agentic Transaction: Towards ACID-Compliant Agent Systems](https://arxiv.org/html/2608.13900v1)

v1 §§2–4、Tables 2–4 把探索、执行、检查及提交分别建模，用同一 Qwen3.5-397B-A17B 在 KramaBench 环境子集比较拆除组件，并报告环境子集的重复运行分布。各阶段可检查不等于所有外部工具可回滚，作者 §4 也保留重现性和实现边界；不能把重述的 semantic ACID 当数据库级形式保证。Ch81 已有持久状态、可逆与不可逆分支和外部副作用验收；这是一项数据任务的设计实例。

### [When Personal Memory Has No Single Answer: Evaluating LLM Agents under Irreducible Conflict](https://arxiv.org/html/2608.13921v1)

v1 §§3–4.5 比较 Oracle 已给冲突信息与多会话抽取 pipeline，用 40 persona 的 541 条合成例区分情境、行为波动和来源矛盾。前者有直接证据但仍不总正确澄清，后者还会在记忆压缩中丢掉冲突关系。五维 rubric 允许多个合理回复，说明正确检测、置信与采取动作是不同指标；没有证明任意冲突都可自动分型、或该 benchmark 代表真实长期用户。

### [BICPO-VLA: Behavior-Identified Continuation Preference Optimization](https://arxiv.org/html/2608.13924v1)

v1 §§3.2–3.5、§4.4–4.6 与 Tables 3–6：Haar coarse/residual 把 action chunk 分阶段生成，按已知 outgoing 动作推到接管点，在同语义行为下比较续接。LIBERO 并列 chosen-only SFT 与 preference 版本，在设定的固定/随机 delay 下检查接管相容性；CALVIN 另验去 Haar、同参数的 instruction intervention。推理延迟、干预误配和 context 无法达到目标时仍需稳定 controller/停等，不从这些场景推真实安全或跨机器人有效性。

### [Post-training Quantization for Hybrid Iterative Generative Models](https://arxiv.org/html/2608.13932v1)

v1 §§III–VI、Tables I/V/VI/VIII：先隔离极端通道，再对去噪边界的逐步激活异常调尺度；消融使通道覆盖与递归失配成为两个验收轴。作者 MAR-H batch 32 的最好速度不等于最高质量配置：表 VI 部分 HyGenQ 比 PTQ4DM 更慢，表 I 全量化较保留边界层高精度仍有画质损失；低位更易 collapse。只支持该模型/位宽/采样步数上的代价，不授 W4A4 普遍可行或生产吞吐。

### [HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/html/2608.13951v1)

v1 §§3–6 与 §9 将 recipe、测试结果、执行轨迹及同题 sibling 变化做持久绑定。固定模型做一轮普通代码修复任务，用 selected-member SWE-bench official evaluator 检查局部受益、回归和未合格；Table 3 的 438 条是从同一批经历派生的多种训练记录，不是 438 个独立 rollouts。未实际完成权重更新→重建 harness 的闭环，组合覆盖角度也支付多次试验与选中偏差，不据此主张自主系统持续变强。

### [How retriever redundancy and diversity impact RAG effectiveness](https://arxiv.org/html/2608.13956v1)

v1 §§3–5、Tables 2–5 按等文档深度比较复制、paraphrase、不同体裁证据，并用 252 条 screened queryset 排除部分答案文字匹配解释。FictionalQA 使原世界事实不能直接作答案，受测 diverse 条件改善；重复/同稿改写未显示同样收益。不是固定精确 token 或开放域生产对照，结果依文档构造、judge 和选题覆盖。Ch76 已写入固定 context 预算与 evidence composition、冗余和最终成功分账，受测差异只作增量实证。

### [QUASAR: Lowering the Loss Floor of Quantization-Aware Training with Loss-Aware Reconstruction](https://arxiv.org/html/2608.13966v1)

v1 §§4–6、Fig. 2、Table 5 将 scale search 与基于梯度二阶矩的加权反量化拟合放进每步 STE，且控制相同模型/配方/4096 step 整数预算。Qwen3-4B INT2 QAD 的 held-out KL：标准 0.175、仅初始化 0.172、逐步仅 scale search 0.114、完整版 0.112；不能把主要增益全归 saliency。理论是光滑、给定 Hessian 界和 identity-STE 假设下的 SGD，不等 AdamW 全路径证明；Table 6 的额外 1.4% 只测 8×H100 的同模型 INT3 QAD 单步，不是完整训练或部署吞吐。当前有晚出的 v2，未将后版结论倒灌 v1。

### [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://arxiv.org/html/2608.13987v1)

v1 §§2–5、Tables 1–4 是部署纠错：作者在 Transformers 5.8.1/MPS 中区分 RoPE buffer 和 cache API 等兼容性，与循环第二次 forward 提高 prefill 峰值；修复兼容性不自动删除该容量罚。Chunked prefill 在 32 GiB 机器延长可运行窗口；LongBench-Pro 50 样本、3 次重复及 MCPMark 文件系统 easy、BFCL 子类的测试是不同合同。不能把修复、prompt 和系统内存改变混在一个因果性能结论。Ch43 已将完整 prefill、分块峰值和吞吐/长序列质量权衡放在一起，没必要新增兼容列表。

### [Beyond Text Conditioning: A Systematic Study of MLLM-DiT Fusion for Video Generation](https://arxiv.org/html/2608.14043v1)

v1 §§3–4.7、Tables 1/3/5/6：同一下游训练数据的 Wan2.2-5B 基线，比较 prompt、隐式 latent 与显式视觉码，显式方案以额外 MLLM 规划作为条件、DiT 仍渲染。在作者固定 50 denoise steps 的表 VI，MLLM+DiT 为 45s、基线 37s；减少到 30 steps 为 31s，但质量点亦变，不是等步/等成本净加速。VBench-Long 与 DAVIS 不等同开放动态和物理一致性；多层注入、编码器训练和生成均有费用。

### [Evolve Vision-Language-Action Model into an Agent with On-the-fly Tool-use](https://arxiv.org/html/2608.14047v1)

v1 §§3–5、Tables 1–3：将局部视觉/affordance 模块的结果交给 VLA 消费，保持动作仍由受训策略选择；作者同时对照 reason-only、所定义的同训练量 FAST，以及换视角/照明任务。训练数据的工具轨迹、外部模块成本和场景支持范围一起变化，不能把组合收益归于所有「工具化」或通用数据效率。仅保留受测操作分工；当前有窗外 v2/v3，未代入原版实验。

### [Scaling Domain Data Repetition in LLM Pretraining](https://arxiv.org/pdf/2608.14071v1)

v1 PDF Fig. 1/3/5、§§3–4.1、5.1–5.2 及附录 A：随尺度固定总 `D` 与固定 `D/P` 是两个预算问题；后一主实验同尺度固定总量，用重放域材料替换非重复 web。另一个同域比重实验固定 web 量，重复材料只替换该域独特材料；两种对照不混写。重复 1–7 的有限网格、单高质量域加 web、域内外 held-out loss/correlation 和二次曲线估计均只支撑趋势，验证损失不是通用知识质量或最优轮次。与既有 Ch28 对比，缺的是“固定尺度约束不同可反转选重复量”。已加至 [Ch28 数据受限的 Scaling](../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账)，保留有限 pilot、目标尺度复验与域外边界，独立写后检查通过。

### [Regime-Conditional Verification: Correctness Estimation for Adapting and Monitoring Safety Classifiers](https://arxiv.org/html/2608.14089v1)

v1 只审防御侧：正文 Table 1 和附录 Tables T1–T4/T10 区分外部目标策略、冻结分类器和校准验证头；审核发现偏离时，标签预算决定先重校还是升级 fine-tuning，并伴随独立验收上限。三分类器×两数据集中的局部一致性改善不认证未见人口；附表中裸 fine-tuning 会提高 over-block，需另核拒绝和误放，正确性估计也不是独立真值。窗口只采用维护架构抽象，不涉及攻击配置、方法、样例或复现，后续 v2/v3 不当作当天证据。

### [SPARGen: Unifying Spatial Perception and Reasoning through Native Multimodal Generation](https://arxiv.org/html/2608.14138v1)

v1 §§3–4、Tables 1–4 对深度/点图/位姿、光流和空间推理分设输出格式：小结构/文字走序列，大几何输出保留对图像位置的关联。共用主干不是共用同一 loss/输出协议；任务监督组合的消融支持部分互补，专用模型和原始训练数据不同，不能据表宣称泛用空间理解或动态状态可承诺。仅报告作为多输出表示边界实例。

### [Self-Supervised Visual On-Policy Distillation](https://arxiv.org/html/2608.14144v1)

v1 §§3–4.4、Fig. 2、Tables 2–4：学生在增强图 rollout，教师在原图给同一 prefix 的分布，避免把“更强/更多标注”当唯一不对称来源。Qwen3.5-4B 消融同一表的感知平均 76.35；去增强为 70.52、冻结教师 75.95，HR-4K 切片反降，不能全归 EMA。形变消除题目所需证据时预测差异不可用；教师计分、rollout、样本筛选与 judge 非零费用。仅限自然图像细粒度感知及其外推验证。

### [QuaSAR: Quantization Compensation via Stable Activation-Aware Rank Truncation](https://arxiv.org/html/2608.14149v1)

v1 §§3.1–4.4：低位激活可使正规方程病态；拟合分数负值先区分不可补偿与数值求解失败，再用截断伪逆重验。ViT-B W4A4 对比的恢复只是 ImageNet 分类、有限模型和内存预算；截断会放弃小奇异值对应方向，存储占用与额外补偿计算不能写成设备净速。与同日训练侧 QUASAR 不是同一材料家族。

### [SimpleOPD: Simple Tokenizer-Agnostic On-Policy Distillation for Long-Context Reasoning](https://arxiv.org/html/2608.14277v1)

v1 §§2–5、Table 1、Fig. 5–6：学生输出在双方 tokenizer 完全同起止文本 span 才转移 token 信号，其余位置没有该 teacher 监督，不能称为词表概率的完整对齐；长老师产生的终止错位也须用 special-token masking 与 reference KL 分治。32K 与 6K 有不同模型和预算，ProofBench 的评估 judge/样本数必须绑定（正文与 Fig. 1 的 judge 设定不同），不可拼成同一排行榜。只采用对齐支持与长度失败的训练边界，不用其他领域题集证明 AI for Science。

### [Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](https://arxiv.org/html/2608.14290v1)

v1 §§2.1–3.2 把共享 FFN、迭代 Attention、backward residual 与短显式 CoT 放在同一模型；从头训练的 7B 对照中，作者按约 0.626 倍 tokens 达到原 Transformer 的所选 MMLU 参照点；Qwen3.5 续训则是另一组对照。请求吞吐伴随回答长度变化，作者也不确定哪一组件导致短 CoT；不把同一次复合改动当知识、推理功能完全解耦的因果证据或单 token latency 提升。

### [Local and Global Regimes of Geometric Complexity in Language Model Representations](https://arxiv.org/html/2608.14361v1)

v1 §§3–4.3、§7：固定样本数而改变末词类型数，在每类均匀抽样时若同词最多 `m-1` 个邻点，则到 `k ≥ m` 时近邻球被迫混入其他词；这解释在受测 WikiText 隐状态上改变 `k` 或末词多样性可翻转某些 ID 排序。交叉 estimator/architecture/POS 只增加稳健证据，不将 combinatorial 阈值写成真实语义流形或全部语料的复杂度定律。

### [Reflex: Enabling Fast and Predictive Vision-Language-Action Models for Reaction-Critical Manipulation](https://arxiv.org/html/2608.14379v1)

v1 §§3.3/5.1–5.5：不暂停世界、显式注入同步或异步 delay，测动作停等与过时状态的不同失败。在报告设置中 6 项任务各训练 200 demos，同异步比较以 action horizon 2、chunk 8、RTX 5880 Ada、每任务 150 episodes×三 seeds；不是一项推理优化独立作用。潜变量预测、多帧融合和 CUDA Graph 均改变模型/运行时；未比较更成熟实时 chunking，不承诺动态真机或其他硬件的安全响应。

### [Knowing When to Stop: Bayesian Optimal Stopping for LLM Evaluations](https://arxiv.org/html/2608.14425v1)

v1 §§2–3、Appendix B.4/B.8/B.9/B.11：预定 posterior 区间宽度与稳定条件，弱表现时按少量罕见成功保守处理；题目仍保有被采样资格。九格实验用同一完整 200 题（GPQA 198）×10 epoch 的 shadow run 回放早停，57.2%–97.3% 是相对完整重复计划少请求的 trials；B.9 在相同 trials 做随机顺序的固定样本回放也接近全量分数，不能说自适应策略优于经校准的小固定预算。题内重复相关性、固定顺序、近零边界和审阅开销仍限制外推，未测生产账单或墙时。Ch66「部分评测必须预先声明停止与淘汰状态」与「名次稳定、分差精确与可发布切片是不同停止条件」已明确同一设计责任；本文补固定重复实例，不改正文。

### [Designing Reinforcement Learning for Diffusion Models: A Unified Path-Space View](https://arxiv.org/html/2608.14430v1)

v1 §§3–4、App. C/F：在论文给定 SDE、噪声日程和 importance-sampling 条件下，反向轨迹估计与 value-gradient 前向匹配可以从同一路径空间目标推导；应用到离散、近似权重/样本后并非梯度恒等。SD3.5-M/Qwen-Image 在指定 reward 下的噪声、局部方差测量、KDE 和权重消融，另有受控运行计时，不构成跨模型的无偏/低成本保证；multi-sample 增加组内比较与内存。只采用估计器视角，不外推所有扩散训练。

### [You Only Pass Once: Answering and Abstaining Together in a Single Forward Pass of a Frozen Language Model](https://arxiv.org/html/2608.14465v1)

v1 §§3–6/8–11、Tables 1–2：同层 reader 在 clean 与被 steering 改写的 residual 比较；用相同输入的 clean/steered 配对训练重建映射，冻结 abstention 读出，避免把域内任务标签当重建目标。1.5B 跨 HellaSwag 的 AUROC 从 0.836 到 0.888，仍低于干净两 pass 0.918；7B 的多层重建不收敛，部分构造评价饱和。减少一遍计算不等同真实端到端减半，额外训练 forward、reader、校准与部署判断仍计费。后续 v2 单独归属。

## 5. 缺口与下一步

旧窗 9 项 Books 增量已写入相应机制正文；旧窗其他候选均已终态处置。本次新增 1 项已落 Ch28 并通过独立写后验收。补窗无尚可执行的待办。

定点重开条件如下；终态保留项不用于正面证据、Books 或无遗漏断言：

- [腾讯混元 Research](https://hunyuan.tencent.com/research)“全部”动态目录原表面已有明确平台停止，不复访、不改道。缺本日目录条目和必要对应正文；近邻旧记录不能排除本窗遗漏。取得合法同时段官方目录原件或有原始发布日期的作者提交后，仅对该日该项定点重开。
- [12 个早提交 arXiv 版本](../_sources/daily-20260818/SUPPLEMENT_20261121.md#代表性不入选与日期保留)虽在 08-17 登记，但从 v1 提交得到的最早界跨过本窗前界；例如 LSP 研究 `2608.13568` 有早稿和官方 OAI 元数据日期，尚不能证明其第一份正文或 exact-v1 恰在本日公告。直达日列表、历史公告/RSS 的实际尝试见记录。只接受具名同日官方名单、保存官方字段的历史 feed、可靠作者原文日期或独立有效日期联合约束；重开受影响论文的归属及其贡献审阅，不当作本日候选或 Books 证据。
- Seed、MiMo、MiniMax 的独立 Blog 历史切片及 Kimi 平台部分历史目录不完整；已核的研究目录、具名版本和作者正文不能补足不可见区间。只有拿到本日官方史料或对应的具名首发正文时才定点补查。

窗外线索（不阻塞本窗）：[oMLX v0.6.0](https://github.com/jundot/omlx/releases/tag/v0.6.0)稳定发布归 08-16 BJT；[缓存与 greedy 复现性问题 #2775](https://github.com/jundot/omlx/issues/2775)首个公开报告由 GitHub `createdAt=2026-08-17T19:27:20Z` 定为 08-18 BJT，若该归属日尚未记录，只对问题首次公开/后续具体纠错分事件核实。此处不提前称已入选或已修复。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

保留原 24 条及有效证据。复算新增 31 个精确 arXiv v1 的联合日期，另核 Qwen Code 稳定版中新增工作树租约，不将较早 nightly 已有的权限机制重新计分。核对全部新增候选的日期、证据口径与 Books 处置；纠正分类器防御研究的审阅深度，核对已有覆盖，实际读取 Ch28 的新增段及衔接并通过。见[独立终审记录](../_sources/daily-20260818/SUPPLEMENT_20261121.md#独立终审)。旧窗复核保留于[补查前原稿](../_sources/daily-20260818/baseline-before-supplement-20261121.md#6-复核)，不代替本次验收。
