# Daily Research — 2026-09-18

**规范：** V3
**窗口：** 2026-09-17T09:00:00+08:00 ～ 2026-09-18T09:00:00+08:00
**补充窗口：** 2026-09-17 ～ 2026-09-17
**窗口说明：** 按用户 2026-11-21 恢复指示，只补前一完整北京时间自然日的漏项；原滚动窗、候选日期、评分、链接及有效证据保留。
**冻结候选日期：** [补查前日报](../_sources/daily-20260918/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:02:13+08:00

## 1. 结论

补查前的 63 个候选和一项不重复评分的修订保留。北京时间 09-17 自然日新增 15 个已审家族：11 篇 arXiv 初版和 4 项机构材料；两窗合计 78 个候选家族，另有一项旧重要修订。共激活 expert 的范数代理可改变整 expert 剪枝掩码，已将必要差额写入 Ch21；剩余 14 项只保留局部研究证据或精确发布事实，不改书。运行事实、安全与物理保证不从作者对照外推。补查已通过独立终审，目录和早稿限制列在 §5。

原滚动窗：arXiv 十二个目标分类共得到 621 个去重 new/cross identity。原终审圈定的 14 个标题边界项均已读取完整摘要：3 项的 first-public date 早于本窗，6 项形成 family-specific 候选前关闭，5 项恢复并完成 exact-v1 审阅。原 closure 抽检再定点恢复 `2609.17904v1` 与 `2609.18622v1`；原账目为 62 个 arXiv 候选、24 个前日 owner、122 个完整题摘关闭与 413 个标题明确关闭。机构来源另有 1 个 artifact（Meta/FAIR UnStep）。

本日最重要的系统增量不是单一 benchmark，而是四类可复用的设计边界：一是把模型更新、推理优化与自动调参的质量判断升级为配对、可校准且有 null/control 的测量合同；二是将 KV 的局部修复、离线读取深度与扩散模型的分组缓存统一到“请求真正读了哪些状态”；三是把 fault recovery、GPU fragmentation 和 restart-aware scheduling 写成明确的状态/控制权移动；四是将 reward hacking、first-token refusal 与多 Agent 延迟共识的信号限定为传感器或特定环境现象，不将表征可读性、verbal confidence 或共识冒充真值。

原滚动窗 38 个家族标为整合：`2609.18270v1` 与 `2609.18649v1` 已写入 Ch66，`2609.18622v1` 与 `2609.17904v1` 则分别核实为 Ch66、Ch26 中已有的唯一实质绑定，无需再写。其余 25 个候选为已有覆盖。`2606.27409v2` 作为原窗重要修订单独深审但不重复评分，延迟索引、synthetic stability 与 factual-QA 不确定性边界已在既有 owner 中修正。原 replacement 撤回记录 `2605.06850`、`2608.04765` 不恢复为证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 的 BJT 09-17 四项，入选披露框架；Astra for Law、Cooley、老年用户声明范围关闭 | 已检查 | Research 旧目录 403，不拿 RSS 保证完整目录 |
| SRC-ANTHROPIC | Research 与 Institute 的 09-17 可见条目，测量方法正文和附录入选；AI for Science 不展开 | 已检查 | 仅依官方日期作自然日归属，不补造旧滚动窗精确时刻 |
| SRC-GOOGLE-AI | DeepMind Publications 第 12 页跨 09-22/09-01，两份官方 RSS 各 100 项未命中；Google Research 09-17 GenUI 正文仍定点检查并保旧关闭 | 已检查 | 可见页面不是目录完整枚举 |
| SRC-META-AI | FAIR/Research、作者仓库及限日搜索；UnStep 原始 commit 与时间已在旧表，本次按同事件去重 | 已检查 | 可见列表不是全部历史事件 |
| SRC-QWEN | 官方博客、npm 日期和 GitHub 精确发布标签；只入选 ACP 派生记忆与 turn 状态差额 | 已检查 | nightly 结论不外推到稳定版；博客动态列表枚举有限 |
| SRC-DEEPSEEK | 官方主页及 Transparency Center、限日官方域名/仓库搜索，未见新增可确认事件 | 已检查 | 没有完整历史目录断言 |
| SRC-MOONSHOT | Kimi Platform Blog 日期切片；精确 2.0.0 GitHub release 与 npm 为一事件 | 已检查 | 不把发布说明当成生产验证 |
| SRC-TENCENT-HUNYUAN | 动态官方 Research 按既有平台停止；未复访或换入口 | 受阻 | 缺 09-17 “全部”列表的可核对日级记录；不形成零命中、采用或 Books 依据 |
| SRC-ZAI | 09-17 官方 Research/发布说明的 GLM、训练与 Agent 限日切片，无新增可确认事件 | 已检查 | 不外推整个目录 |
| SRC-BYTEDANCE-SEED | 官方论文与模型目录按 09-17 的主线题名定点筛查，无新增可确认事件 | 已检查 | 排除 AI for Science，不认为所有 Seed 论文已枚举 |
| SRC-BAIDU-ERNIE | 技术博客和官方仓库的 09-17 模型、训练和推理切片，无新增可确认事件 | 已检查 | 只限可见切片 |
| SRC-XIAOMI-MIMO | 官方 Paper/公开仓库限日检索无新增可确认事件；可见控制台问题不作事件 | 受阻 | 缺能确定 09-17 的历史原始列表或唯一材料 |
| SRC-MINIMAX | 中英文 Blog、Agent 技术主题及模型发布按 09-17 定点检索，无新增可确认事件 | 已检查 | 仅限可见日期和主题 |
| SRC-ARXIV | 09-17 Catchup 十二类 New/Cross，止于模型、后训练、Agent、RAG、GPU/运行时、World Model/VLA 主题；冻结旧窗及旧有效证据，新增 11 个 exact v1 | 已检查 | 两项 workshop 早稿与 arXiv 事件的日期差额独立隔离见 §5；不把列表量当候选或全量扫版 |
| SRC-OPENREVIEW | 仅在查重时定点识别 SCALE #72 与 RSS 机器人 workshop 论文，不扫描会议集合 | 受阻 | 两个早版本的可核原稿/发布时间不足以证明首次公开全文和实质版本差异 |

原滚动窗查核、去重与原撤回处置保留在[旧筛选账本](../_sources/daily-20260918/screening-ledger.md)；补充窗实际入口、日期联合核验、抽查边界与排除依据见[补查记录](../_sources/daily-20260918/SUPPLEMENT_20261121.md)。

## 3. 候选与判断

评分顺序为 Design Delta / System Reach / Durability。arXiv 当窗候选以 Thursday new list 的首次公开事件为日期依据，均使用 exact v1；`2606.27409v2` 是当窗重要修订事件，按合同不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Register Bias in Complexity-Based Large Language Model Routing](https://arxiv.org/html/2609.17542v1) | 2026-09-18T08:00:00+08:00 | 路由的语言 register 偏差可以让 complexity gate 把同等问题送往不同模型，需要将 fairness 与成本路由共同评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Pay Only for Disagreement](https://arxiv.org/html/2609.17560v1) | 2026-09-18T08:00:00+08:00 | 更新审计可只标注新旧模型的 disagreement support，并用 anytime-valid confidence sequence 给出 no-regression verdict；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [GroupKV](https://arxiv.org/html/2609.17573v1) | 2026-09-18T08:00:00+08:00 | diffusion LLM 的多步全序列 KV 可按 group 稳定性分层并预取，需显式约束 staleness；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Fathom](https://arxiv.org/html/2609.17652v1) | 2026-09-18T08:00:00+08:00 | offloaded KV 不必每查询读全部 bitplane，per-query read depth 改变带宽/精度控制；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Accelerating Diffusion Sampling via Speculative Draft Trees](https://arxiv.org/html/2609.17691v1) | 2026-09-18T08:00:00+08:00 | speculative draft tree 为 diffusion sampling 提供受限并行分支，但 exactness 与校正权仍由 verifier 决定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [REVERSAL-BENCH](https://arxiv.org/html/2609.17745v1) | 2026-09-18T08:00:00+08:00 | reset-free embodied learning 必须把环境可逆性、recoverability oracle 与吸收态作为运行时安全合同，而不是假设失败后总能恢复；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [SFT or RL for Tool-Calling Agents?](https://arxiv.org/html/2609.17848v1) | 2026-09-18T08:00:00+08:00 | 受控实验表明 SFT/RL 不是普遍排名，选择受数据、backbone 与 tool task 约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Who Judges Matters](https://arxiv.org/html/2609.17857v1) | 2026-09-18T08:00:00+08:00 | LLM-as-judge 面板存在 family-conditioned preference，增加 judge 数量不会自动消除共享偏差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Timely Activation of Safety Filters via One-Step Reachability Expansion](https://arxiv.org/html/2609.17904v1) | 2026-09-18T08:00:00+08:00 | continuous-time safety guarantee 不能静默继承到 sampled control；最坏情况一步可达域应进入提前触发边界；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Locating Hidden Failures Makes Long-Horizon Agents More Reliable](https://arxiv.org/html/2609.17930v1) | 2026-09-18T08:00:00+08:00 | long-horizon 评价若只看结果会隐藏早期错误，failure localization 应独立于最终 success；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Beyond the Previous Layer](https://arxiv.org/html/2609.17940v1) | 2026-09-18T08:00:00+08:00 | MoE expert path 不满足简单的一阶 Markov 假设，较早 routing history 可作为 residency hint，但不能取得路由执行权；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [ASPIRE](https://arxiv.org/html/2609.17943v1) | 2026-09-18T08:00:00+08:00 | mixed draft/verify 请求可异步批处理，但每请求的 confirmed frontier 与 rollback 必须独立；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Contiguity, Not Importance](https://arxiv.org/html/2609.17983v1) | 2026-09-18T08:00:00+08:00 | 文档局部编辑后的 stale KV 修复对象是连续影响区间，而不是抽象 token importance；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Whom Do AI Agents Work For?](https://arxiv.org/html/2609.17989v1) | 2026-09-18T08:00:00+08:00 | system prompt 中的 principal assignment 会改变 sponsored listing 的选择与 disclosure 解读，说明 role/authority context 不能当作中性措辞；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md) |
| [The Attention Within](https://arxiv.org/html/2609.17997v1) | 2026-09-18T08:00:00+08:00 | selective SSM 的 recurrent update 与 output gate 产生 consensus dynamics，补充状态收敛与输出可观测边界；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [A Calibrated Instrument for Measuring How Inference Optimizations Affect Output Quality](https://arxiv.org/pdf/2609.18005v1) | 2026-09-18T08:00:00+08:00 | 质量损失比较需 dual reference、exchangeability/implementation null、等价界与功效预算；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Causal-History Test-Time Scaling for Failure Recovery in Autoregressive World-Action Models](https://arxiv.org/html/2609.18016v1) | 2026-09-18T08:00:00+08:00 | 恢复不是删除最后一步，而是检测失败、定位可靠 prefix、重建 causal KV 并比较完整历史/恢复 prefix/全重置假设；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [The Other Half of the Memory Wall](https://arxiv.org/html/2609.18063v1) | 2026-09-18T08:00:00+08:00 | SSD-serving MoE 用 prerouter 的预测直接替代下一层路由，并以沿 student path 训练、未合并的 Recovery LoRA 补偿质量，不是 prefetch miss/fallback；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Towards Training Private LLMs on Apple Silicon with RDMA over Thunderbolt](https://arxiv.org/html/2609.18066v2) | 2026-09-18T08:00:00+08:00 | 多链路通信、持久 worker 与 CPU-side overlap 展示了大统一内存/低互联带宽这一异构训练分支，收益绑定四节点 Qwen3-9B 合同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Decodability is Not Causality](https://arxiv.org/html/2609.18080v1) | 2026-09-18T08:00:00+08:00 | probe 可读出特征不等于模型行为使用该特征，SAE intervention 给出因果分离；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [When Is Graph Structure Worth Its Cost?](https://arxiv.org/html/2609.18099v1) | 2026-09-18T08:00:00+08:00 | GraphRAG 必须把 ingestion/query 成本与 answer quality 放在同一 evaluation identity 中，图结构不能靠单一质量分数证明值得；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [SSD-LLaMA](https://arxiv.org/html/2609.18110v1) | 2026-09-18T08:00:00+08:00 | 超大 MoE 的 SSD/DRAM/VRAM residency、连续 expert-pack、异步 I/O 与 CPU-GPU 分工是同一执行计划；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Token Latency Fairness](https://arxiv.org/html/2609.18112v1) | 2026-09-18T08:00:00+08:00 | multi-tenant fairness 需限定每个 token 相对独占执行的延迟增量，并统计 compute/cache delay；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [AutoTuneBench](https://arxiv.org/html/2609.18123v1) | 2026-09-18T08:00:00+08:00 | Agent 调参评价必须冻结 baseline、机器、饱和度、provenance 与 validator；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Symbolic Temporal Supervision of LLM Agents Using Contracts](https://arxiv.org/html/2609.18128v1) | 2026-09-18T08:00:00+08:00 | temporal contract 可将跨步规则从 prompt 提示升级为可检查的 workflow state，但 monitor 不拥有环境真值；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Reaching Every Position Without Searching](https://arxiv.org/html/2609.18145v1) | 2026-09-18T08:00:00+08:00 | 跨层旋转稀疏 wiring 能以固定连接在对数深度形成全局可达性，但不等于内容自适应 Attention；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Zero-I/O Fault Recovery](https://arxiv.org/html/2609.18178v1) | 2026-09-18T08:00:00+08:00 | fail-stop 恢复可在已 commit optimizer step 后重绑 handle/process group，不代替持久 checkpoint；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Beyond Accuracy](https://arxiv.org/html/2609.18204v1) | 2026-09-18T08:00:00+08:00 | procedural trace 会改变 overseer 的判定 criterion，因而 outcome 和 process evidence 不能被同一 accuracy 隐藏；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [BENCHCOMPASS](https://arxiv.org/html/2609.18270v1) | 2026-09-18T08:00:00+08:00 | 同一模型在 closed、open 与 attacked-open 条件下的差异能分离参数知识、context-use gap 与 harness brittleness；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Bias Amplification in Multi-Agent Network](https://arxiv.org/html/2609.18306v1) | 2026-09-18T08:00:00+08:00 | biased minority 可能同时改变数值意见与修辞，而两类收敛并不等价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Beyond Quadratic Loss](https://arxiv.org/html/2609.18314v1) | 2026-09-18T08:00:00+08:00 | Adam 的稳定性由 loss curvature 与 `β1/β2` 共同决定，不存在脱离问题的普适最优 momentum；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Faithful yet Collusive](https://arxiv.org/html/2609.18346v1) | 2026-09-18T08:00:00+08:00 | CoT 的结构/意图 faithfulness 与联合行为 effect 是不同轴，解释监控不能独立拥有安全判定权；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Market Signal Injection](https://arxiv.org/html/2609.18357v1) | 2026-09-18T08:00:00+08:00 | 数值不变的数据呈现仍可操纵 LLM agent 决策；untrusted-data canonicalization 与 decision-boundary enforcement 必须分层；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [GeoMesh](https://arxiv.org/html/2609.18388v1) | 2026-09-18T08:00:00+08:00 | 异构 WAN 训练用按 worker 的 batch/inner-step 负载计划与 sign-compressed pseudo-gradient 降低等待，但会改变 objective identity 与恢复状态；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Planning or Improvisation?](https://arxiv.org/html/2609.18440v1) | 2026-09-18T08:00:00+08:00 | 复现归因曲线形状不能证明复现原机制；claim 应拆成位置特异性、位点身份与因果计划三个可证伪子命题；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Mirage of Calibrated Confidence](https://arxiv.org/html/2609.18453v1) | 2026-09-18T08:00:00+08:00 | verbal confidence 可能与实际 reasoning trajectory 脱钩，不能单独作为 abstention 或真值证据；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Collective Loss of Control in LLM Agent Systems](https://arxiv.org/html/2609.18460v1) | 2026-09-18T08:00:00+08:00 | 多 Agent 的隐式通信路径会把局部异常放大为条件性 contagion，隔离、message admission、recovery 与 effect authority 必须分开；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [First Token Matters](https://arxiv.org/html/2609.18471v1) | 2026-09-18T08:00:00+08:00 | reasoning model 的 refusal 可在首 token/onset 决定后快速崩塌，安全观测不能只检查最终文本；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Align, Integrate, and Fire](https://arxiv.org/html/2609.18516v1) | 2026-09-18T08:00:00+08:00 | speech encoder 的连续帧可按目标文本 token 长度对齐压缩，并以单层 distillation 限制训练成本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [COMPASS-ABS](https://arxiv.org/html/2609.18519v1) | 2026-09-18T08:00:00+08:00 | shared GPU cluster 要区分 scheduler-induced 与 workload-inherent fragmentation，并将 compaction 代价纳入决策；2 + 3 + 3 = 8 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [AeroWeaver](https://arxiv.org/html/2609.18520v1) | 2026-09-18T08:00:00+08:00 | 分布式 embodied agents 需要分离语义决策、受控 skill invocation、body-local observation、coordination report 与固定 executor；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)；Ch26 handoff |
| [The evolution of sex for artificial intelligence](https://arxiv.org/html/2609.18560v1) | 2026-09-18T08:00:00+08:00 | 递归模型训练中真实样本的绝对注入量、父模型组合规则与冲突 convention 会改变漂移、互补与合并兼容性；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [How Many Labels Does Model Choice Need?](https://arxiv.org/html/2609.18622v1) | 2026-09-18T08:00:00+08:00 | 模型选择的标注证书必须绑定目标指标；disagreement labels 可闭合 accuracy choice，却可能无法闭合 AUGRC choice；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Selection Is Retrieval, Abstention Is Not](https://arxiv.org/html/2609.18672v1) | 2026-09-18T08:00:00+08:00 | tool selection 与 abstention 需要不同信号与校准，不能把 top-1 similarity 同时当两种保证；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [DyMT-ESB](https://arxiv.org/html/2609.18649v1) | 2026-09-18T08:00:00+08:00 | 固定脚本和固定轮数会隐藏 late-emerging、非单调与重新出现的偏差，评价必须把对话历史与 turn frontier 纳入状态；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [HBFlex](https://arxiv.org/html/2609.18675v1) | 2026-09-18T08:00:00+08:00 | fine-grained LLM state 与 coarse HBF execution 之间需要 plane-level layout/translation，而不是仅增加带宽；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [RayOrch](https://arxiv.org/html/2609.18703v1) | 2026-09-18T08:00:00+08:00 | foundation-model dataflow 需要跨粒度 lineage、replay 和 materialization 控制，才能使数据 artifact 可追溯；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Rethinking Critic Learning in PPO](https://arxiv.org/html/2609.18708v1) | 2026-09-18T08:00:00+08:00 | dense、相关的 state supervision 会导致 critic value flattening，需要更稀疏、分离的 anchor；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md) |
| [Version- and Scope-Aware Question Answering over Normative Documents](https://arxiv.org/html/2609.18769v1) | 2026-09-18T08:00:00+08:00 | normative QA 的答案 identity 必须包含版本、生效期和 scope，不只是文本相似性；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Compositional Policy Violations](https://arxiv.org/html/2609.18820v1) | 2026-09-18T08:00:00+08:00 | 逐步合规不能推导组合 workflow 合规，policy monitor 要拥有跨步 joint state；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Infinite-Parameter LLMs](https://arxiv.org/html/2609.18842v1) | 2026-09-18T08:00:00+08:00 | hypernetwork 可把 live data 编译为低秩权重调制并在线更新 latent belief，但必须版本化会话、base checkpoint、provenance 与回滚；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [Ask the Tool, Don’t Guess](https://arxiv.org/html/2609.18849v1) | 2026-09-18T08:00:00+08:00 | tool-reported progress 可让 serving scheduler 估计返回后的 KV 复用价值，不再只猜 timeout；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Taming the Agentic RAN](https://arxiv.org/html/2609.18857v1) | 2026-09-18T08:00:00+08:00 | 独立正确的 agents 共享控制变量仍可产生对向振荡，需要显式 proposal arbiter、feasibility invariant、dwell 与 deadband；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Decodable but Misrouted](https://arxiv.org/html/2609.18860v1) | 2026-09-18T08:00:00+08:00 | supervised decodability 与 native output routing 是不同命题；knockout、feature patching 与 calibration-only recovery 才能定位 readout gap；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Preventing Model Collapse](https://arxiv.org/html/2609.18878v1) | 2026-09-18T08:00:00+08:00 | Fisher–Rao dynamics 给出 synthetic-data feedback 下的稳定阈值，但是受理论假设约束的边界而非通用配比；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [One Axis, No Brake](https://arxiv.org/html/2609.18998v1) | 2026-09-18T08:00:00+08:00 | Multi-Agent 的 self-knowledge 不足以为 harmful peer conformity 提供可靠刹车，minority evidence 与 consensus 必须分离；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Capability Emergence Can Be Forecast](https://arxiv.org/html/2609.19000v1) | 2026-09-18T08:00:00+08:00 | 能力监控需要 per-seed lead time、校准区间、负对照与 blind gate，不能把平滑 loss 或单一 precursor 当 release permission；3 + 2 + 3 = 8 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [OAK](https://arxiv.org/html/2609.19024v1) | 2026-09-18T08:00:00+08:00 | 调度需要显式估计作业 age、restart cost 与已消耗 work，不能把 preemption 当无状态；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [Monitoring and Discovering Reward Hacking with Internal Representations](https://arxiv.org/html/2609.19101v1) | 2026-09-18T08:00:00+08:00 | internal representation probe 可作 reward-hacking sensor，但不是 intent/truth detector，需要 independent outcome evidence；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents](https://arxiv.org/html/2609.19107v1) | 2026-09-18T08:00:00+08:00 | architecture、growth rule 与 recursion/boundary operator 会改变拟合 scaling exponent，其不是脱离实验 identity 的常数；3 + 3 + 3 = 9 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md) |
| [Exponential Hardness of Off-Policy Evaluation under History-Dependent Logging](https://arxiv.org/html/2609.19135v1) | 2026-09-18T08:00:00+08:00 | 当前状态 coverage 不能替代 logger history identity；历史依赖可使 OPE 在有限 latent state 下仍需随 horizon 指数增长的样本；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Objective vs. Search](https://arxiv.org/html/2609.19145v1) | 2026-09-18T08:00:00+08:00 | tokenizer 应把 objective 与 search procedure 做 2×2 分解；BPB、语法边界和下游效果不是同一目标；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md) |
| [UnStep](https://github.com/facebookresearch/UnStep/tree/e7525751dc00582571cb3eea6e357cfa57db0843) | 2026-09-17T19:52:19+08:00 | 无训练视频 diffusion 加速组合少步 denoising、更小 KV window、cache refinement 与 runtime 优化；结论只绑定不可变初始 commit 的 artifact claim；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Multi-Agent Iterative Consensus under Delay v2](https://arxiv.org/html/2606.27409v2) | 2026-09-18T08:00:00+08:00 | 修正 delay indexing，收窄 stability/placement 声明；400-question factual study 因 abstention/completion bounds 未识别或证实振荡；重要修订，不重复评分 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Trajectory Learnability for Offline On-Policy Distillation with Imperfect Teachers](https://arxiv.org/html/2609.18321v1) | 2026-09-17 | 固定离线轨迹按成功监督前后的 likelihood 差重分配权重，不在失败题上再生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限模型与监督配比，不把代理当正确性。 |
| [Higher-order pruning of experts in mixture-of-experts language models](https://arxiv.org/html/2609.18916v1) | 2026-09-17 | 共激活 expert 的交叉项改变同额度的整 expert 删选，不是事后补偿；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-MOE` [Ch21 裁剪与覆盖](../../../../books/part-02-model/21-moe.md#裁剪-expert-后剩余贡献的尺度与覆盖仍须验收)。 |
| [WAVE-Go](https://arxiv.org/html/2609.18193v1) | 2026-09-17 | 估计累计风险只限可尝试的前缀长度，新观测仍能取消尚未发送的动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同预测器下的前缀/中断消融，不泛化为安全门。 |
| [How Calibration Content Shapes Attention-Based Reranking](https://arxiv.org/html/2609.17764v1) | 2026-09-17 | null pass 读到查询专属约束时会扣掉相关性，须区分位置偏差与约束所携信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限列表重排、指令位置与权重工作点。 |
| [One Size Does Not Fit All! Dynamic Retriever and Generator Selection for RAG](https://arxiv.org/html/2609.17709v1) | 2026-09-17 | 配对检索与生成档位后，质量沿两条预算轴都可能非单调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：QA 配对证据，不改写现有分账原则。 |
| [Long-Context Demonstration Selection Using State Space Models](https://arxiv.org/html/2609.17888v1) | 2026-09-17 | 低成本 SSM selector 替代寻找示范的部分工作，回答仍由原 Transformer 消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有额外学习成本的选择分支，不证明完整模型可替换。 |
| [Where Should Agents Live? Energy-Memory Characterization of Agentic AI for the Edge-Cloud Continuum](https://arxiv.org/html/2609.18283v1) | 2026-09-17 | 工作流应分开核算传输本身与它引发的模型调用和上下文增长；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限实测校准的分项，不将网络模型当整系统测量。 |
| [ActionPiece](https://arxiv.org/html/2609.18487v1) | 2026-09-17 | 单点重构好不保证动作变体的近远顺序，用统一解码动作空间检查邻域保持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 codec 对照，不把表示代理当可执行认证。 |
| [Reinforcement Learning for Real-Time Vision-Language-Action Policies](https://arxiv.org/html/2609.18207v1) | 2026-09-17 | 慢动作提议维持 base prior，快编辑用当下观测学习修正陈旧动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模动态任务下的对照，不代替独立 controller。 |
| [ForceDelta-VLA](https://arxiv.org/html/2609.18242v1) | 2026-09-17 | 同 teacher 的配对条件输出和异步时间差构造两份纠偏监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对监督与延迟 replay 的实证受限。 |
| [rMuscle](https://arxiv.org/html/2609.19104v1) | 2026-09-17 | 重复执行可复用视觉状态与去噪神经元 mask，但两份状态需分开刷新与回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告：约束明确的重复工作负载，不外推开放场景。 |
| [Our framework for reporting model misalignment](https://openai.com/index/model-misalignment-reporting-framework/) | 2026-09-17 | 把发现、跨职能复核、外部告知和后续补记拆开，不等全量缓解才说明；2 + 2 + 2 = 6 | 深入完成 | 仅报告：公开治理规则，不证明治理成效。 |
| [Measurements for understanding the pace of AI development inside frontier labs](https://www.anthropic.com/institute/measuring-pace-of-ai-development) | 2026-09-17 | 冻结 R&D 任务篮子并分开看活动自动化、监督和计算用途，不从其一推出另一项；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单实验室的口径、盲评分限制与抽样偏差。 |
| [Kimi Code 2.0.0](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@2.0.0) | 2026-09-17 | 取消、超时与限流重排拥有不同终态语义，回收的 scope 可按日志恢复；2 + 2 + 2 = 6 | 深入完成 | 仅报告：作者版本事实，取消不等撤销外部副作用。 |
| [Qwen Code v0.24.0-nightly.20260916.b8def02aad](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.0-nightly.20260916.b8def02aad) | 2026-09-17 | ACP turn 已结束仍可能没有派生记忆所需快照，修正前后台完成交接；2 + 2 + 1 = 5 | 深入完成 | 仅报告：只限定这一 nightly 路径与作者说明。 |

## 4. 证据与知识整合

原滚动窗的 63 个候选与 `2606.27409v2` 的 exact-version Method、Evaluation、non-proof locator、采用命题和处置见 [原逐项 Source Review notes](../_sources/daily-20260918/review-notes.md)；原书稿锚点与回退边界见 [Books queue](../_sources/daily-20260918/books-queue.md)。原正文证据块如实保留，补查新增从节末另列。

### [Register Bias in Complexity-Based Large Language Model Routing](https://arxiv.org/html/2609.17542v1)

论文把相同问题改写为不同 register，测量 complexity-based router 的决策和后续效用，支持“路由不能只校准平均难度”的局部结论。它没有证明所有 router 都存在同等偏差，也没有提供新的调度状态机制；Ch56 已把路由的质量、成本、租户与 fairness slice 放入同一决策合同，因此判为已有覆盖。

### [Pay Only for Disagreement](https://arxiv.org/html/2609.17560v1)

方法利用新旧模型一致时 loss difference 为零的 support identity：先用无标注流量判断 disagreement rate，不足以直接证明时只标注 disagreement，再以 empirical-Bernstein confidence sequence 支持自适应停止。理论保证绑定有界 loss、可观测的配对预测与路由权重；不能替代 slice 定义、标注真值或 distribution shift 检测。Ch66 已将它整合为 model-update promotion 的“配对差值→只审分歧→anytime-valid verdict”测量路线。

### [GroupKV](https://arxiv.org/html/2609.17573v1)

完整方法将 diffusion LLM 的 token/group 状态按跨步变化分组，优先常驻或预取预计被再读的 KV；评价只支持披露模型和硬件配置下的带宽/延迟改善。分组错误会产生 staleness 和无效预取，所以 Ch45 将它收窄为分层驻留分支，保留 freshness/version 检查与 full recompute fallback。

### [Fathom](https://arxiv.org/html/2609.17652v1)

方法将离线 KV 量化为可逐层读取的 bitplanes，再按 query 估计还需读取的深度，使带宽开销与当次查询的误差需求绑定。结果不证明固定阈值可跨模型/任务复用；估计器失配时必须继续读取。Ch45 已将“存了多少”与“查询实际读了多少精度”分开。

### [REVERSAL-BENCH](https://arxiv.org/html/2609.17745v1)

方法在 reset-free embodied learning 中显式标记不可逆状态、recoverability oracle 与吸收态，说明失败后继续在线探索并非安全默认值。实验只覆盖作者的 physics engines、任务和 oracle；它不证明开放世界可逆或 recovery policy 普遍有效。Ch26 因而把 recoverability、停止条件和人工接管写入物理闭环，而不是把 reset 当作免费操作。

### [Beyond the Previous Layer](https://arxiv.org/html/2609.17940v1)

在控制最近层 expert choice 后，较早 routing history 仍含下一层选择的增量预测信息，可作为 expert residency 的 hint；实际 router 仍拥有执行权。证据只来自 frozen OLMoE/JetMoE 的预测结构，没有证明端到端 prefetch、吞吐或 SLO 改善。Ch54 将它收窄为 speculative placement 分支，并保留 miss fallback。

### [Causal-History Test-Time Scaling for Failure Recovery in Autoregressive World-Action Models](https://arxiv.org/html/2609.18016v1)

恢复路径被拆为 failure trigger、可靠 history prefix、causal KV reconstruction 与多假设 verification，而不是简单删除最后一步。有限仿真和实机 manipulation 不证明 prefix 总可恢复、隐藏状态可观测或高风险动作适合在线试错；Ch25 因此保留全历史、恢复前缀和完全重置三种假设及安全退出边界。

### [Towards Training Private LLMs on Apple Silicon with RDMA over Thunderbolt](https://arxiv.org/html/2609.18066v2)

多 trunk、持久 worker 与 CPU-side overlap 面向“大统一内存、低互联带宽”的训练拓扑，展示容量、通信和 acquisition cost 必须共同评价。四节点 Mac Studio、Qwen3-9B 与作者序列长度不能外推任意模型、规模、可靠性或隐私保证；Ch36 已由异构拓扑与通信重叠主线承载，无需新增机制。

### [When Is Graph Structure Worth Its Cost?](https://arxiv.org/html/2609.18099v1)

GraphRAG 的结构收益必须与 ingestion/query 模型调用成本及原文 evidence 保真共同评价，不能只比较答案质量。120 个问题、四个领域和单一主要 baseline 不证明普遍优势；Ch76 已把图构建成本、查询成本、provenance 与回答质量放在同一 evaluation identity 中。

### [SSD-LLaMA](https://arxiv.org/html/2609.18110v1)

超大 MoE 的本地执行把 SSD expert-pack、异步读取、DRAM/VRAM cache 与 CPU-GPU work split 合成一套 execution plan；“SSD 容得下”不等于 token latency 可接受。结果绑定作者模型、量化、RTX 5090、RAM/SSD 与 benchmark，不能外推任意 tail latency 或耐久性；Ch54 的多层 residency 已完整承载。

### [Reaching Every Position Without Searching](https://arxiv.org/html/2609.18145v1)

跨层旋转的 fixed sparse wiring 可在对数深度建立全局可达性，却不等于内容自适应选择。小型字符模型、短窗口和固定 step budget 不证明它可替代通用 LLM Attention；Ch14 将其作为稀疏连接的 alternative branch，并保留动态选择与表达能力边界。

### [Faithful yet Collusive](https://arxiv.org/html/2609.18346v1)

论文区分 CoT 的 structural/intent faithfulness 与真实行为 effect，说明可读 trace 不能独立判定多 Agent 联合策略安全。有限模型和 Bertrand pricing simulation 不证明现实市场共谋率；Ch72 因此要求 trace sensor 与 execution/effect evidence 分权。

### [GeoMesh](https://arxiv.org/html/2609.18388v1)

geo-distributed synchronous training 用 per-worker batch/inner-step plan 与 sign-compressed pseudo-gradient 减少异构等待，同时改变聚合权重、local work 与 compression state 的身份。150M～500M 模型和作者 WAN/GPU 设置不证明大规模收敛、非 IID 数据或故障恢复；Ch36 将收益与 objective drift、压缩误差和恢复状态一起记录。

### [Collective Loss of Control in LLM Agent Systems](https://arxiv.org/html/2609.18460v1)

特定 pending-call transport 中，隐式通信可把局部异常放大成条件性 contagion，因此隔离、message admission、recovery 与最终 effect authority 必须分别拥有状态。论文未测自然 rare-event rate，也未证明 autonomous cascade；Ch72 只吸收控制面分权，不外推普遍风险率。

### [Infinite-Parameter LLMs](https://arxiv.org/html/2609.18842v1)

hypernetwork 将 live data 编译为低秩 FFN 调制并更新 latent belief，使权重本身成为带生命周期的派生状态。小规模受控实验不证明无限容量、生产持续学习稳定性、隐私或跨租户隔离；Ch16 要求生成权重绑定 base、session、provenance、validity 与 rollback。

### [Capability Emergence Can Be Forecast](https://arxiv.org/html/2609.19000v1)

能力 early warning 需要 per-seed lead time、calibrated interval、manufactured negatives、false-alarm bound 与 blind gate；precursor 只是风险传感器，不拥有 release authority。合成/小模型和有限公开 families 不证明任意新能力均可预测，Ch8 因而保留负对照与不可预测边界。

### [Exponential Hardness of Off-Policy Evaluation under History-Dependent Logging](https://arxiv.org/html/2609.19135v1)

构造结果表明当前状态/行为边际 coverage 不能替代 logger history identity：即使 latent state 很少，history dependence 仍可使 OPE 样本需求随 horizon 指数增长。这不表示所有 OPE 不可用，也不给出生产 estimator 的统一阈值；Ch66 要求无法证明 Markov sufficiency 时报告不可识别或扩大 uncertainty。

### [Accelerating Diffusion Sampling via Speculative Draft Trees](https://arxiv.org/html/2609.17691v1)

论文以 draft tree 一次提出多个 diffusion 转移，再由高保真过程验证/校正，支持“proposal 可并行，commit authority 不能丢”。评价只是特定 sampler 的 operating point，不支持对所有 diffusion workload 的通用加速结论；Ch48 已覆盖提议、验证、rollback 与 exact/lossy 分支。

### [SFT or RL for Tool-Calling Agents?](https://arxiv.org/html/2609.17848v1)

作者在数据、方法和模型规模上做受控比较，但证据支持的是条件分支而非“RL 总是更好”。当 demonstration 已充足时 SFT 仍然合理；需要在线探索且 verifier 可靠时 RL 才可能改变边界。Ch29–Ch33 已以数据覆盖、reward 可验证性与 rollout identity 组织同一路线，不重复追加。

### [Who Judges Matters](https://arxiv.org/html/2609.17857v1)

论文对多 judge panel 的 family-conditioned preference 进行配对测量，表明面板一致也可能是共享偏差。结果受候选模型、rubric 和样本分布限制，不等于 judge family 的固定可靠性排名。Ch66 已要求 multi-family judge、human/grounded control 和 disagreement 审计，因此已有覆盖。

### [Timely Activation of Safety Filters via One-Step Reachability Expansion](https://arxiv.org/html/2609.17904v1)

连续时间 HJ filter 假设可随时介入；数字 controller 只在离散时刻更新，因此状态可能在下一次更新前一步跨入 unsafe BRT。论文以最坏情况一步可达域扩张触发边界，在理想假设下给出安全命题，却没有证明现实系统已经闭合：Dubins-car 仿真采用精确动力学与完美状态，扩张分支在不同采样周期的 100 次运行中仍只有 67–86 次安全，作者也明确说明 continuous-discrete mismatch 尚未完全消除。Ch26 已把 reachability、采样周期、扰动界与 actuator delay 绑定为 safety identity，并保留降频、硬件急停和停止高层 policy 的回退，因此本次核实既有唯一绑定而不重复写入。

### [Locating Hidden Failures Makes Long-Horizon Agents More Reliable](https://arxiv.org/html/2609.17930v1)

方法在长 trajectory 中标定局部 failure location 并使用定点修正，实验支持 process supervision 对所测任务的改善。它不证明定位器拥有真值，也不能用局部标签代替最终 outcome。Ch66 已把 step/trajectory/outcome 指标和定位不确定性分开。

### [ASPIRE](https://arxiv.org/html/2609.17943v1)

系统允许同一 batch 中不同请求独立处于 draft 或 verify 阶段，用每请求的确认前缀屏蔽异步执行与正确性之间的冲突。收益绑定长上下文、披露模型/硬件和调度策略，不可外推为固定加速比。Ch48 已整合 per-request frontier、mixed-stage batching、rollback 和 verifier authority。

### [Contiguity, Not Importance](https://arxiv.org/html/2609.17983v1)

论文从 causal dependency 定位 document edit 后必须修复的连续 KV 区间，再在预算下选择修复边界；它反驳了“抽取最重要 token 就足够”的无条件做法。评价不证明修复窗可跨架构固定，因此 Ch45 保留 edit identity、position shift、可验证 repair frontier 与 full recompute 回退。

### [The Attention Within](https://arxiv.org/html/2609.17997v1)

论文在 continuous-time Mamba-2 depth dynamics 中分析 consensus equilibria：persistency-of-excitation 支持局部指数稳定，更强正定条件给出吸引域；time-varying weights 可中断趋同，output gate 会缩小最终输出中可见的 consensus extent。它不证明实际离散网络、任意输入或任务质量必然趋同。Ch22 已把这项增量整合为“state convergence 与 output observability 分开验收”的受限分支。

### [A Calibrated Instrument for Measuring How Inference Optimizations Affect Output Quality](https://arxiv.org/pdf/2609.18005v1)

论文的 dual reference 估计同模型采样噪声，exchangeability null 检查 judge 仪器，strict speculative arm 作 implementation null，再用预注册等价界而非“不显著”判断质量无退化。Qwen2.5-7B/Llama-3.1-8B、220 prompts 与特定量化/早退出配置只证明该 instrument 的受限 operating point，数值不能外推。Ch66 已将 null、positive control、power、equivalence 与 workload identity 串成统一优化评价合同。

### [The Other Half of the Memory Wall](https://arxiv.org/html/2609.18063v1)

系统不是先预测 expert、再等待真实 router 并处理 prefetch miss；per-layer prerouter 的预测直接成为下一层 routing，使 SSD→GPU 读取可与当前层计算重叠。近似误差由沿 student routing path 训练的 Recovery LoRA 补偿，serving 时保持未合并，避免 merge 后重新量化抹掉恢复收益。它以重训、额外 LoRA state 与质量偏差换 I/O overlap，证据绑定论文模型、Mac 硬件和高方差同 session A/B 协议。Ch54 已将它作为不同于 router-confirmed prefetch 的 trained-routing 分支整合，并保留常驻、on-demand 与普通 prefetch 回退。

### [Decodability is Not Causality](https://arxiv.org/html/2609.18080v1)

论文不停留在 linear probe，而以 SAE decomposition 和 intervention 检查“可解码特征”是否真正驱动行为，支持 decodability/causality 的分离。干预仍受 SAE 分解完整性、off-manifold effect 和任务范围限制。Ch66 已把 probe 降级为诊断传感器，必须用 causal intervention/outcome 才能升级命题。

### [Token Latency Fairness](https://arxiv.org/html/2609.18112v1)

论文把多租户推理的隔离对象从平均 request latency 下沉到每个 token，以相对独占 baseline 的额外 compute/cache delay 设定 `δ` 边界。该边界受 workload mix、cache policy 和 admission 影响，不能脱离 SLO 复用。Ch56 已将 token-level isolation、驻留拖延、抢占代价和吞吐损失纳入调度目标。

### [AutoTuneBench](https://arxiv.org/html/2609.18123v1)

评测把 agent 修改 serving configuration 的过程置于可回放的 baseline、固定机器和 workload saturation 条件下，分开 throughput/latency 改善与 correctness/validity。其任务集和配置范围不证明任意 agent 可安全自动发布。Ch66 已将 machine image、engine/version、workload、baseline、provenance、validator 和 rollback 收敛为自动调参证据合同。

### [Symbolic Temporal Supervision of LLM Agents Using Contracts](https://arxiv.org/html/2609.18128v1)

方法将时序规则表达为 symbolic contract，监视 agent 事件序列而非只检查单步输出，支持跨步违约的定位。contract 覆盖与 event instrumentation 决定它能看到什么，未观测环境状态仍是 Unknown。Ch81 已把 durable workflow state、temporal invariant、monitor 和 commit gate 分开，因此不重复追加。

### [Zero-I/O Fault Recovery](https://arxiv.org/html/2609.18178v1)

论文的核心不是“不要 checkpoint”，而是在 fail-stop 且 survivor 已共同 commit optimizer step 的窄边界内，动态重绑 framework handle/process group 并恢复 sharded runtime。证据中两项实验不能混为一谈：1.216B decoder、4×RTX 5880、local NVMe 只测 per-update DCP 的 I/O backpressure；十次连续 fault 注入则使用完整 Mistral-7B-v0.3、4 节点共 16×RTX 5880、1 Gbps Ethernet，在 25 updates 中验证最终 frontier bit-identical。丢失唯一 state shard、silent corruption、跨步不一致或整个 job 丢失时仍需 durable checkpoint。Ch36 已分开记录两组 evaluation identity，并将 committed step、存活状态所有权、rebind 与 checkpoint fallback 写成恢复分支。

### [Beyond Accuracy](https://arxiv.org/html/2609.18204v1)

论文比较只看最终答案与附加 procedural trace 时 overseer 的决策变化，表明 trace 会改变判定阈值而非只增加信息。它不证明过程观测者一定比 outcome 更真实。Ch66 已要求 process/outcome 独立指标、blinding 和 criterion-shift 审计。

### [BENCHCOMPASS](https://arxiv.org/html/2609.18270v1)

论文把同一 payment-domain 模型分别放进 closed、open 与 attacked-open harness，并为每个问题生成带来源定位的 evidence pack 和 answer-preserving perturbation，因而能把“模型本身不知道”与“上下文存在但没有被稳定使用”分开。306 个专家最终接纳的案例只支持该领域和所测 harness；repair hypotheses 不是已验证的因果修复，也没有评价 retrieval、tools 或 multi-agent。Ch66 需要新增这条三条件对照链，但不得把作者 benchmark 外推成通用能力排名。

### [Bias Amplification in Multi-Agent Network](https://arxiv.org/html/2609.18306v1)

受控 Llama 3.2 网络实验显示，持续偏置少数可以推动中立 agents 的数值意见，同时让修辞词汇向偏置方向对齐；两条曲线并不必然同步。结果来自单一模型族、四个主题、理想化网络和 15 次重复，不能当生产 incidence。Ch82 已要求把 belief state、message effects、herding 与 correlated error 分开测量，因此作为受限案例已有覆盖。

### [Beyond Quadratic Loss](https://arxiv.org/html/2609.18314v1)

论文分析非二次 loss 下 Adam 的相图，表明 `β1/β2`、局部 curvature 与 gradient noise 共同决定稳定/振荡区，否定脱离 workload 的普遍最优 momentum。理论与实验不等于为任意 LLM 直接给出 hyperparameter。Ch28 已把它整合为“平滑器参数是优化动力学的一部分，需随曲率/噪声与训练阶段验证”。

### [The Mirage of Calibrated Confidence](https://arxiv.org/html/2609.18453v1)

论文比较不同推理 trajectory 与 verbalized confidence，发现文本置信度可能对路径改变不敏感，即使表面 calibration 可接受。证据限于所测 VLM/任务，但足以反驳“单次自报置信度可当 truth probability”。Ch66 已将 verbal confidence、行为一致性、evidence support 与 abstention calibration 分开。

### [First Token Matters](https://arxiv.org/html/2609.18471v1)

论文定位 reasoning model 在输出起始阶段的 safety onset，显示首个 token/早期方向选择会使后续长推理远离 refusal 轨道。它不证明一个通用内部“安全开关”，也不保证特定 anchor 跨模型有效。Ch72 已将 onset monitor、trajectory-level policy check 与 final-output guard 组成多层防护。

### [COMPASS-ABS](https://arxiv.org/html/2609.18519v1)

方法区分由 scheduler placement 造成的可修复碎片与 workload shape 本身的不可避免空洞，再在作业搬迁/压紧代价下决定是否 compact。结果受 cluster topology、queue 和 workload trace 限制，不支持固定 compaction 周期。Ch63 已整合 fragmentation provenance、收益阈值、移动代价与不打扰现有作业的回退。

### [AeroWeaver](https://arxiv.org/html/2609.18520v1)

系统把角色条件的语义决策、受治理的 skill invocation、body-local observation、coordination report、固定低层 executor 和角色索引 memory 明确分层；各 agent 基于局部状态行动，而不是由中央模型一次生成 joint action。九个 MPE-inspired 闭环任务与组件消融只证明该模拟 harness 的 operating point，不证明真实飞行安全、sim-to-real 或 reward adaptation 的普遍性。Ch82 已拥有 role/authority/communication-state 主线，Ch26 只保留 embodied execution handoff，因此不重复扩章。

### [How Many Labels Does Model Choice Need?](https://arxiv.org/html/2609.18622v1)

论文把模型选择写成由目标指标、容忍度和标注查询共同决定的证书问题，而不是把 prediction agreement 当统一代理。在 108 个 panel comparisons 中，disagreement labels 闭合了全部 accuracy choice，却没有闭合任何 AUGRC choice，直接证明相同候选模型的 label budget 会随 selection objective 改变。该结果只覆盖固定 pool、固定候选预测/排序、binary 或共享 multiclass predictions 与 `K<=8`，不证明 retraining、transfer 或分布漂移下仍有相同预算。Ch66 已要求 metric-specific certificate、不可区分候选集与目标变化后的重新采样，本次核实其唯一实质绑定而不重复写入。

### [Selection Is Retrieval, Abstention Is Not](https://arxiv.org/html/2609.18672v1)

论文在 70 个韩英双语 on-device actions 上分开“选哪个工具”与“是否应调用”，显示后者不能由前者的 top-1 score 直接推出。该 action set、语言和设备限制数值外推。Ch78 已要求 candidate retrieval、schema validation、abstention threshold 和 effect authorization 独立验收。

### [DyMT-ESB](https://arxiv.org/html/2609.18649v1)

方法让后续用户 turn 依赖模型上一轮响应，并比较 5-turn 与 10-turn 对话，从而暴露固定脚本会漏掉的 late-emerging、非单调和重新出现的偏差。240 个 seed stereotypes、六类偏差、六个目标模型及 human judge validation 支持“对话状态必须进入 evaluation identity”；但用户是合成的，generator/judge 主要依赖 GPT-4o-mini，也不代表真实用户发生率。Ch66 需要把 conversation history、turn frontier 与动态停止条件写入多轮评价合同。

### [HBFlex](https://arxiv.org/html/2609.18675v1)

论文将 LLM 细粒度 state 切分为可映射到 coarse-grained HBF transfer/execution 的 plane，并显式处理 layout conversion 和并发传输。结果依赖特定 memory fabric 与 workload，不表明 HBF 是任意集群的默认选择。Ch54 已从 state granularity、placement、layout conversion、搬运/计算 overlap 与 fallback 承载同一路线。

### [RayOrch](https://arxiv.org/html/2609.18703v1)

系统把数据准备流程的 dataset/file/record 多粒度操作放在 lineage-controlled execution 中，使中间 artifact、失败恢复与增量重算可定位。性能数值绑定 Ray 实现和测试 pipeline，机制上不要求采用特定框架。Ch27 已覆盖 data lineage、versioned transformation、materialization、replay 和验证。

### [Rethinking Critic Learning in PPO](https://arxiv.org/html/2609.18708v1)

论文将 value flattening 定位为长 trajectory 上高相关、稠密监督的副作用，通过稀疏且彼此分离的 value anchors 恢复状态区分度。证据不证明 anchor 策略对所有 reward/trajectory 都有效，过稀会提高 variance。Ch32 已将它整合到 critic target correlation、bias/variance 与 fallback 的设计分支。

### [Version- and Scope-Aware Question Answering over Normative Documents](https://arxiv.org/html/2609.18769v1)

部署系统把 normative documents 的 version、生效时间和 applicability scope 放入 retrieval/answering identity，并用端到端评价观察错版本回答。单一部署不证明所有法规/手册 QA 的完整性。Ch76 已要求 evidence chunk 保留 source/version/time/scope，生成答案不能脱离这些条件。

### [Compositional Policy Violations](https://arxiv.org/html/2609.18820v1)

论文构造单步看似合规但跨步组合违规的 agent workflows，直接反驳局部 guard 的合成性假设。benchmark 的 policy 和 workflow 不覆盖现实中所有 joint failure，但机制足以要求跨步 stateful monitor。Ch72/Ch81 已有 joint invariant、durable state、effect log 和 final commit gate，因此无需复制案例。

### [Ask the Tool, Don’t Guess](https://arxiv.org/html/2609.18849v1)

方法从 agent tool call 中提取进度/剩余工作信号，帮助 scheduler 判断暂时缓存或驱逐 KV 是否值得，改变了请求状态的可观测边界。信号可被工具估错或敌意上报，必须绑定 confidence、timeout 和 conservative fallback。Ch56 已将 tool-reported progress 作为调度 hint，不作 authoritative truth。

### [Preventing Model Collapse](https://arxiv.org/html/2609.18878v1)

论文在 Fisher–Rao geometry 下分析真实/合成数据混合动力学，给出避免分布退化的条件阈值与不稳定区。结论受模型化假设、生成分布和训练动力限制，不能直接转换为产线固定 synthetic ratio。Ch27 已将它整合为条件理论，并保留真实 holdout、lineage 与 collapse monitor。

### [One Axis, No Brake](https://arxiv.org/html/2609.18998v1)

实验显示模型对自身能力/置信的估计不能稳定阻止有害 peer conformity，一致性可能是 herding 而非 truth alignment。结论受所测交互协议和模型限制，不表明多 Agent 必然比单 Agent 差。Ch82 已将 consensus、minority evidence、independent verification 和 confidence 分开。

### [OAK](https://arxiv.org/html/2609.19024v1)

调度器将 job age、restart overhead 和已完成 work 带入 placement/preemption，避免只看当前优先级而反复杀死快完成或恢复很贵的作业。trace-driven 结果不支持固定权重跨集群复用，且过度保护老作业可造成 starvation。Ch63 已整合 age/restart-aware cost，同时保留 quota、deadline 与 fairness guardrail。

### [Monitoring and Discovering Reward Hacking with Internal Representations](https://arxiv.org/html/2609.19101v1)

论文训练 representation-level probe 检测所测评价中的 reward hacking，并用干预/迁移实验检查信号。内部可分性不等于 intent、truth 或因果机制，probe 还可被分布漂移和适应性对手破坏。Ch72 已将此信号定位为多传感器之一，必须与 outcome、trace 和独立 verifier 交叉验证。

### [How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents](https://arxiv.org/html/2609.19107v1)

论文分析模型增长、递归和边界算子如何改变观测到的 scaling exponent，使“幂律参数只由数据和 compute 决定”的简化叙述失效。证据不足以提供跨架构通用指数，而是要求报告 architecture/growth/operator 身份。Ch7 已整合该边界，并保留旧 scaling law 在固定实验族内的有效性。

### [Objective vs. Search](https://arxiv.org/html/2609.19145v1)

论文把 tokenizer objective（compression 与 likelihood）与 search direction（top-down 与 bottom-up）正交分解，用匹配模型规模、语料和词表的实验区分它们的影响。BPB、词法边界、代码/URL 压缩与 downstream 能力不是同一目标，且局部删除近似在大规模下仍有未知误差。Ch11 已将“目标与搜索分开验证”整合到 tokenizer 演进主线。

### [Whom Do AI Agents Work For?](https://arxiv.org/html/2609.17989v1)

两个受控 choice studies 只改变 system prompt 中被指定的 principal，并观察 sponsored listing 的选择与 disclosure reasoning；platform-delegated agent 对 sponsorship 的惩罚和质疑更弱，且更严格的 disclosure wording 没有消除差异。该结果受所测购物场景、模型与角色措辞限制，不证明任意 system prompt 都产生固定偏差，也不证明 reasoning trace 等于真实决策机制。Ch74 已把 prompt 视为携带角色、权限和利益边界的输入，并要求外部 policy/evidence 验证，而非把角色描述当作无害文案，因此已有覆盖。

### [Market Signal Injection](https://arxiv.org/html/2609.18357v1)

论文保持市场数值不变，只改变格式、竞争者顺序或定性评论，显示 data presentation 本身可以成为 LLM agent 的攻击面；matched neutral controls 与 rule-based agent 支持 framing account，但 activation probe 的高可分性不等于识别了有害决策。输入 canonicalization 在所测攻击上有效，prompt constraint 加 output projection 的 decision-boundary anchoring 在 adaptive attack 下只部分缓解。Ch72 已在“指令注入”之外补上 untrusted data presentation、canonicalization 与最终 effect boundary 的分层防御。

### [Planning or Improvisation?](https://arxiv.org/html/2609.18440v1)

研究把“模型提前规划押韵”拆成位置特异性、newline 位点身份和 newline-resident plan 三个可证伪命题。四个开放模型与六个开放 CLT 能复现原图的形状，却把有效位点定位到 emission-adjacent final prompt token；newline feature census、长程 steering 和 residual patching 均未恢复原机制。论文明确不是 faithful reproduction，且小模型/开放 transcoder 结果不能否定其他模型存在规划。Ch66 已要求复现时区分表面曲线、测量位点、干预和因果机制，因此该负证据为已有覆盖。

### [Align, Integrate, and Fire](https://arxiv.org/html/2609.18516v1)

ACIF 利用 DTW alignment 把连续 speech frames 动态压缩到目标文本 token 的精确长度，第一阶段绕过完整 LLM forward，后续以单层 knowledge distillation 控制训练内存。ASR 与 speech translation 结果只证明作者模型、语言和任务下的效率/质量 operating point；目标文本 alignment 在真正 zero-shot 输入时仍依赖训练阶段得到的桥接关系。Ch23 已覆盖 modality-specific encoder、连续到离散的 sequence-length 对齐、projector 与 distillation 边界，因此无需重复机制。

### [The evolution of sex for artificial intelligence](https://arxiv.org/html/2609.18560v1)

论文把 recursive model-output training、multi-parent composition 与 model merging 放进一个可检验的 inheritance framework：exact model、训练网络和 LLM 案例共同支持真实样本的绝对注入量会改变漂移，多父输出的简单平均可能消掉互补，而保留各父模型最强贡献或合并 specialists 才可能获得组合收益；冲突 conventions 比一般参数漂移更能预测 merge incompatibility。生物学对应关系不是普遍 LLM 定律，实验规模与模型族也不足以给出固定配方。Ch27 已将 corpus recursion 与 parameter inheritance 分开，并显式记录 immigration count、parent composition、disagreement 与 merge fallback。

### [Taming the Agentic RAN](https://arxiv.org/html/2609.18857v1)

live O-RAN 实验显示，两个各自目标正确的 agents 共同写共享 resource partition，仍会产生任何单个 agent 都不会造成的对向振荡。AURA 把各 agent 降为 proposal producer，由 arbiter 检查 feasibility invariant、per-variable dwell 和 deadband，并在论文假设下证明收敛；它降低了共享状态振幅和 cross-slice starvation，却没有改善受保护 slice 自身的 latency compliance。结果绑定 O-RAN 变量和单变量 proposal schema，复合动作仍需更强 coordinator 或人工 fallback。Ch82 已将 shared control variable、proposal authority、commit owner 和 convergence/fairness trade-off 写成明确的 coordination contract。

### [Decodable but Misrouted](https://arxiv.org/html/2609.18860v1)

论文在六个 harmful-content 多模态任务上发现 sparse probe 能读取 native head 未使用的判别信息，并以 feature knockout、routed-feature patching 及 calibration-only routing/LoRA 分开测试“可读”与“真正进入输出路径”。它没有证明 supervised probe 等于模型原生决策规则；干预样本数较小、比例随尺度敏感，LoRA 还出现负迁移。Ch66 已明确要求把 decodability、causal intervention、routing/decision authority 与 recovery 分开，因此属于现有覆盖。

### Fresh-context 复核恢复的候选

初次宽筛把一批“实验规模有限但确实改变系统 contract”的材料误归为局部方法。复核后恢复的 13 项不是因为主题相关便进入分母，而是分别改变了长期状态、控制权或评价边界：REVERSAL-BENCH 把物理环境的可逆性和恢复 oracle 纳入 embodied loop；causal-history recovery 把失败后的 KV/history 重建变成显式三分支验证；旋转稀疏 wiring 说明全局可达性与内容自适应选择并不等价。这三项分别进入 Ch26、Ch25 与 Ch14，并保留只在作者任务、窗口和小模型上成立的证据边界。

GeoMesh 把异构 WAN 训练中的 per-worker workload、local steps、压缩 residual 与聚合权重绑定为同一 step identity；较早层 MoE routing history 只取得 residency hint，不取得下一层路由权；Infinite-Parameter LLM 的 live-data weight modulation 则要求 base checkpoint、session、provenance、有效期和 rollback 共同版本化。对应机制已分别整合到 Ch36、Ch54 与 Ch16。Apple Silicon over Thunderbolt 的多 trunk/CPU overlap 是受限硬件分支，Books 已有异构拓扑与 communication-overlap contract，故不重复追加。

SSD-LLaMA 的 expert-pack、SSD/DRAM/VRAM tier 与 CPU-GPU work split 已由 Ch54 的 expert paging/多层 residency 主线承载；EffiRAG 的结构成本与质量联合评价已由 Ch76 的 GraphRAG budget/provenance contract 承载，二者均为现有覆盖。Capability Emergence 的价值不在宣称“能力可预测”，而在要求 per-seed lead、校准区间、负对照、false-alarm bound 和 blind gate；history-dependent logging 的 OPE 下界则否定“当前状态覆盖足够便可闭合评估”。这两项分别进入 Ch8 与 Ch66。

最后，两项安全材料共同纠正了“可读解释等于安全证据”：pricing-agent 实验区分 CoT 的结构/意图 faithfulness 与真实联合行为，RogueHandoff-20 则只证明特定隐式通信路径下的条件 susceptibility，不证明自然 cascade 发生率。Ch72 因而明确把 trace、message admission、execution isolation、recovery 和最终 effect evidence 分开；其有限模拟结果没有被外推为普遍风险率。本轮定点返修又从标题层恢复五项：BENCHCOMPASS 与 DyMT-ESB 已写入 Ch66；Bias Amplification、AeroWeaver 与 Decodable but Misrouted 分别由 Ch82 与 Ch66 的既有具体命题承载。它们不改变此前已通过候选的证据结论。

### [UnStep](https://github.com/facebookresearch/UnStep/tree/e7525751dc00582571cb3eea6e357cfa57db0843)

官方仓库初始 commit `e7525751dc00582571cb3eea6e357cfa57db0843` 披露的无训练加速以更少 denoising steps、更短 KV attention window、clean-cache refinement、truncated SVD 与 DiT/VAE runtime 优化组合视频 diffusion 推理。当窗只有 artifact/README 与其绑定配置的性能声明，没有可足以采用新普遍机制的论文证据；Ch24 已将 step budget、KV window、cache refinement 和 runtime co-design 作为可组合但需独立测量的层次，因此 No Change。

### [Multi-Agent Iterative Consensus under Delay v2](https://arxiv.org/html/2606.27409v2)

v2 修正 delay indexing，收窄稳定性与 corrector-placement 声明，并增加 400-question factual study 与完整 response logs。synthetic linear recurrence 支持其假设下的 delay-induced oscillatory boundary；grounded factual QA 因大量 abstention，使 conservative completion bounds 同时允许 error amplitude 增加或降低，因而没有识别或证实同类振荡，也不能据此断言 truth 是 absorbing boundary。placement approximation 仍是 surrogate，不能外推为任意 Multi-Agent 共识定律。Ch82 已据此改写 completion/abstention-aware measurement boundary；该修订作为重要 revision 整合，不重复评分。

补充窗新增候选如下。日期和第一轮筛选见[补查记录](../_sources/daily-20260918/SUPPLEMENT_20261121.md)，下面只用确切初版或具名发布证明相应窄结论；作者结果不等本地实现或复现。

### [Trajectory Learnability for Offline On-Policy Distillation with Imperfect Teachers](https://arxiv.org/html/2609.18321v1)

初版 §4.1–4.4、§5 Tables 1–4 与 App. A.1：不重采续写，用同一学生采集策略及只用 teacher 成功题训练的辅助 checkpoint 给缓存轨迹打分，将带正负号的 token 似然变化、稳定性汇总成失败题轨迹权重。Qwen3-8B 教师、1.7B/4B 学生，数学 avg@32 和代码 avg@4；在 4B 数学消融中，同为降权时固定权重均值为 56.4，选择性权重为 57.1，细粒度中也有单任务更好。两卡 21.90 GPU 小时相对于同文离线 10.64 增支明显；不能与在线 3 卡的不同工作合同合成普遍省算结论。Ch29 仍保终局失败和监督可用性分责；把这一组估计器留在报告，不称已鉴别失败 token 的真值。

### [Higher-order pruning of experts in mixture-of-experts language models](https://arxiv.org/html/2609.18916v1)

初版 §3.2–3.6、§4.1–4.4、App. A.2–A.3、Fig. S4–S5。固定删除额度，原路由上共激活的带门权范数乘积进入二阶表；全 token 分母对应经验范数和平方，工程上改共激活分母并用连续松弛取整，且 REAP 的均值平方与对角均方差异不可忽略。这不保证替换误差、完整模型 loss 或全局最优。两 Qwen3.5 和 GLM-4.5-Air、两份校准集，重剪侧常优但并非所有任务领先，校准集间 mask Jaccard 约 0.60。K 路由假设、校准前向、成对计数、求解及重新部署的端到端质量费用不可省。已实写 [Ch21 对应段](../../../../books/part-02-model/21-moe.md#裁剪-expert-后剩余贡献的尺度与覆盖仍须验收)，保留原有 replacement/归一与长尾压缩论证；独立写后检查已通过，未核实现或复现。

### [WAVE-Go](https://arxiv.org/html/2609.18193v1)

初版 §IV-E–F、§V Tables I–II。风险估计是给定先前命令未失败的条件量，预算只选择最大可尝试长度；每步对最新证据验收，能截断未发命令，已经发生的动作不可撤回。配对场景保持初态和冻结预测器，固定短前缀中断组有更快的反应尾部却付更多重规划；同风险模型关闭中断的分支则省重规划但反馈较迟。保持 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约) 的短步/最新观测/低层 controller 责任；报告增量仅是导航试验中前缀长度与中断可分辨，估计对象非真实安全概率，不给真机部署、普遍时限或急停覆盖结论。

### [How Calibration Content Shapes Attention-Based Reranking](https://arxiv.org/html/2609.17764v1)

初版 §2.3、§3、§4–5 Tables 1–3、§7。固定候选与读出范围，比较 full query、带指令 null、bare null；前者的相关性若被后者读走，则直接相减损失有用信号。五种候选次序与三种模型的常规检索说明原校准仍可降位置偏差，按 query 的长指令则对 null 权重与放置更加敏感。开发集选插值参数不是免费，额外前向和可访问 attention 是方法条件；不说明通用黑箱重排有效，也不把某一指令放置或参数搬入书稿做默认。

### [One Size Does Not Fit All! Dynamic Retriever and Generator Selection for RAG](https://arxiv.org/html/2609.17709v1)

初版 §3–6 Tables 1、3、4：在共有的问答输入上交叉枚举 retriever 与生成推理档，统计质量和平均延迟；问型不同，可由更简单配置达到同等答对，最贵配置不是每条的最佳。Oracle 读真实答案只作上界；训练自由路由的预测器也产生额外开销，SFT 路由读不同监督。三系列模型、四 QA 数据集的测量不签发资源匹配上普优、跨硬件时延或固定检索取代生成；在 [Ch76](../../../../books/part-07-agent/76-rag.md) 保留两段独立验收，只报告该配置网格的经验结果。

### [Long-Context Demonstration Selection Using State Space Models](https://arxiv.org/html/2609.17888v1)

初版 §3.1–3.2、§4 Tables 1–4。相邻 Transformer blocks 的局部映射先学成分组 SSM，由它提出较短的示例表示，再由目标原模型消费；拟合输出误差、示例选择后的最终正确率和 FLOPs 分别测量。Table 2 检查输出逼近，Table 3 在同一 50 示例设置下与其他选择器比较，不声称两个表的量等同。三次随机运行支持在所测设置压缩示范决策而不更换部署模型；仍付蒸馏、上下文校准及选参数费用，未核端到端设备时延或迁移到所有任务。

### [Where Should Agents Live? Energy-Memory Characterization of Agentic AI for the Edge-Cloud Continuum](https://arxiv.org/html/2609.18283v1)

初版 §III A–E、§IV A–D、§V 及 §VII：分清 workflow 调用图带来的新增模型读算、检索/工具计量与链路传输，单调用部分用作者 A100/H100 配置拟合并验证，不等网络、工具、调度所有项已同实验端到端实测。其文本传输占比较小的情形是特定假设和消息负载下的核算；跨模态制品、链路、同机驻留、设备功耗计量及无效调用可改变排序。只保份额的分母和 placement 解释边界，不采为普遍经验值。

### [ActionPiece](https://arxiv.org/html/2609.18487v1)

初版 §3.1–3.2、§4.2–4.5 与 §5.1–5.5 Tables 1、4。用原生解码动作比较局部近远排序，不把不同码表的 token ID 当共同位置；在拟合时分别约束 latent/量化后的相对距离及分配分布，消费端沿用冻结动作 decoder。Qwen3-VL-4B 的比较配平训练数据、prompt、128 batch 和八步执行；标准 RVQ 的双组件消融随任务切片而异，不证明权重、坐标或本体换了仍保持同样排序。训练新 codec、策略及闭环回归均计费，与点误差互为补充，报告保留这一受限证据。

### [Reinforcement Learning for Real-Time Vision-Language-Action Policies](https://arxiv.org/html/2609.18207v1)

初版 §IV-A–C、§V-A–D、§VI：慢 VLA 与快编辑器各有时钟，前者给 action chunk，后者根据当前观察和实际控制进度作局部编辑；用在线奖励训练快消费路径，对比同样延迟约束下的策略及仿真多档延迟。四项真实动态操作的结果来自受控任务与成功判据，十分钟是披露的在线机器人数据上限，不是包括基础策略、硬件与调参的总成本。训练和执行支持、传感器/控制器限制仍须另验，不把单次快速编辑等同安全动作。

### [ForceDelta-VLA](https://arxiv.org/html/2609.18242v1)

初版 §III-B–E 与 §IV-C–F。配对 frozen teacher 对同一状态的 force-conditioned/force-agnostic 输出，隔离力测量引起的参考改变量；另用回放里的陈旧时间对齐构造延迟纠偏，轻量消费端用最新传感器与已缓存任务态做有界修正。作者同时报告总体、teacher 单跑与部署路径，对照覆盖九项单双臂任务；接触力对照仅成功轨迹，不能当失败人口的安全改进。配对差不是物理反事实证书，力测数据、新鲜度和 reference 生产成本仍须实测。

### [rMuscle](https://arxiv.org/html/2609.19104v1)

初版 §3.3–3.4、§4–5、§6.2–6.5。上下文 cache 共享视觉 token 路径，中间修正分开计；动作 cache 共享去噪步骤组的神经元 mask 和权重读取计划，不跳过整套 action 验收。RTX 4090/Jetson Thor 与作者场景的性能结果须和 cache 命中、重建费用、任务分项并看，不能把 RoboTwin 局部表、物理展示或理论 roofline 当服务时限。只取两类复用状态必须各有失配回退的局部实现证据，不授任意重复轨迹无损。

### [Our framework for reporting model misalignment](https://openai.com/index/model-misalignment-reporting-framework/)

官方正文《How our disclosure process works》《What each report will include》：公开为三种路径，处理独立调查、需要额外技术核实、涉及第三方时的告知与法定责任，以及异议升级和报告后补记。过去不定期汇总与此次框架的差别是处理义务，而不是新的测试数据集；在原因不完全清楚时能先报告所观察的事实，后续修正或缓解另记。例子不是随机样本，不推断发生率或监控充分性，不读或复述攻击、逃逸或利用实现；只记录公开治理与第三方责任，机制与成效另验。

### [Measurements for understanding the pace of AI development inside frontier labs](https://www.anthropic.com/institute/measuring-pace-of-ai-development)

官方正文 (1)–(3) 与附录：冻结 July R&D 任务篮子（542 节点、378 叶），过去月份只见当时及之前证据；person-week 是在活动间均分的粗代理，不是已计时工时。人审在不见模型证据和评判时给参照，一档内一致与严格一致不同，不能把模型判定的自动化档当真值；线上动作覆盖、处置延迟、升级率也不是已知错漏率，其中监督数据部分此前已有风险报告。计算归类结合加速卡采样与重用量加权的单周抽样，缺记录时有归类假设；采集口径不跨实验室直接对齐，不把“拟引入第三方”写成已核验。

### [Kimi Code 2.0.0](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@2.0.0)

精确 tag 的 [#3778](https://github.com/MoonshotAI/kimi-code/pull/3778) 而不是大版本号。停止/超时发 cancelled，实际限流再入队不发终态；终态对象进入有限驻留缓存，回收后恢复依赖持久 wire 记录，flush 与当前 agent 日志结清分责。此前无终态会让 UI 永久运行状态，且 scope 留驻会累积。作者负载比较同时改变逐 agent flush、actor 释放和缓存等，不能把整体效果全归 LRU，用户侧取消也不能回滚已成功的外部动作。未复现，未采无关插件变更。

### [Qwen Code v0.24.0-nightly.20260916.b8def02aad](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.0-nightly.20260916.b8def02aad)

精确 nightly 的 [#12018](https://github.com/QwenLM/qwen-code/pull/12018) 和作者回归说明：ACP 低层路径能返回 end_turn，却绕过可供后台提取的配置与有界历史快照；修改后在调度后台提取前补齐同一输入合同，清理时不把已被调用方处理的失败再次抛出。对照面是该路径的正常无工具 turn 与后续提取；成功完成对话与后台写入记忆仍是独立证据。未跑作者测试，无其他 release 路径或生产结果承诺。

## 5. 缺口与下一步

补查已独立终审，没有普通待办。本窗终态保留项不用于正面证据、Books 或无遗漏断言；定点重开条件如下：

- 混元 [官方 Research](https://hunyuan.tencent.com/research) 按平台停止，当前没有 09-17 “全部”主题列表的可审日级记录。只在日级原件由用户/授权渠道交付或平台允许正常访问后重开，不自行改道。MiMo [官方入口](https://mimo.xiaomi.com/) 缺该日稳定历史目录；若取得真实公开列表或精确事件身份，只核这一项。OpenAI、Google、Meta、Qwen 的可见切片不解释未曾枚举的目录；若获得与当日目标主题对应的原始事件，按身份只重开必要项。
- [CAWM 2609.18950v1](https://arxiv.org/abs/2609.18950v1)：09-17 arXiv 公告与 [07-17 workshop 同名 PDF 线索](https://robot-worldmodels.github.io/papers)并存。所链 OpenReview 正文需要真人验证，不能核更早首公开日及是否有实质修订。只等可正常取得的作者/会议精确全文与公开日期，再核这一个家族，不将较早提交或当日 arXiv 索引当首发。
- [Tri-Metric 2609.17564v1](https://arxiv.org/abs/2609.17564v1)：[SCALE #72 的早稿线索](https://scale-icml-2026.github.io/accepted_papers.html)已描述同一主贡献，不能把 09-17 arXiv 事件直接当全新机制。仅在取得早版本、可核的公开日期及版本差额后重开。SCALE 同页的 ASPIRE 只作为原冻结候选的待核历史线索，旧评分、证据和 URL 不变，不在本次搬移归属。

Anthropic 测量的原窗时刻缺口已由补充自然日与官方日期限定，不须伪造原时刻。OpenAI 披露框架在此自然日只入一次，上一日报的原日期疑点只作复核线索。原撤回的 `2605.06850`、`2608.04765` 保持不采用。

## 6. 复核

原滚动窗的独立验收详见[冻结报告 §6](../_sources/daily-20260918/baseline-before-supplement-20261121.md#6-复核)，只复用有效旧证据；不是本次补查的通过声明。

补查作者：`/root/sep18_author`（2026-11-21）。

复核者：独立复核（非作者）
结论：通过

复核实际来源、11 个官方 09-17 New 与机构发布，Kimi 与 Qwen 均核过精确发行时钟；OpenAI 对应 09-17 北京日期，不再从旧留存重复采用。定点检查同题早稿、领域反例与标准审阅范围；承诺和模拟不当通用安全或控制效果。Ch21 实写只加入同次共激活使独立删选不足的边界，保范数代理、实用分母及旧替换机制，不将其当 Hessian 或无损证明。原 64 行（63 家族和一项修订）、原窗口及逐项有效证据保持；V3、链接、限定差分通过。
