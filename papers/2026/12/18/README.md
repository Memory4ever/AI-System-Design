# Daily Research — 2026-12-18

**规范：** V3
**窗口：** 2026-12-17 ～ 2026-12-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-18T09:06:21+08:00

## 1. 结论

本窗的重要变化是让验收对准配置和真实状态：**模型不变，校准集的训练暴露仍会破坏覆盖；名称同是 vLLM，实际执行和有效请求分母却可能不同；Decode 容量不能既把可驱逐前缀算成余量，又按命中抵扣需求。** 另外两处写入分别区分整段采样的随机源、以及会话绑定与旧构建的实际可用性。

去重后 57 个材料家族完成证据审阅：37 项深入（含 9 项不重评分的重要修订），20 项标准。7 项写入现有章节、7 项已有覆盖、43 项仅报告。§5 单列外部证据与覆盖限制，不声称无遗漏。

## 2. 来源覆盖

公开日期取北京时间 12 月 17 日；确切时间戳对应 UTC `[2026-12-16T16:00:00Z, 2026-12-17T16:00:00Z)`。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)、[News RSS](https://openai.com/news/rss.xml)近端到 12-15，[Publications](https://openai.com/research/)到 12-11；[Codex 最近 30 个发行](https://api.github.com/repos/openai/codex/releases?per_page=30)至 12-09，并核 npm。 | 已检查 | v0.179.0 正式版在下窗；.5.1 alpha 只核 [#68643](https://github.com/openai/codex/pull/68643) 目录的后端选择，不构成新长期机制。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[Claude Code](https://github.com/anthropics/claude-code/releases)、[原包时间](https://registry.npmjs.org/@anthropic-ai%2fclaude-code)与具名 SDK。 | 已检查 | .349 发包属上窗，公告不重复；.350/.351 窄修复不单列，.352 发包本窗但说明下窗。Conjectures 为本阶段不纳入的 AI for Science。 |
| SRC-GOOGLE-AI | [DeepMind 论文索引](https://deepmind.google/research/publications/)首页 12-04 至 3 月；[Google Research](https://research.google/pubs/)与具名[实时模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)及正式模型卡。 | 受阻 | DeepMind 和具名原件已查；Google Research 的年级索引不能证明覆盖全天；新资助发布属 AI for Science。 |
| SRC-META-AI | [Research](https://research.meta.ai/)近端 Realtime Voice 12-17T00Z、Video2 12-16T00Z 到 12-14；试 [FAIR 出版入口](https://ai.meta.com/research/publications/)。 | 受阻 | 具名发布可判；未得独立可访问的 FAIR 日级目录。 |
| SRC-QWEN | [旧入口](https://qwenlm.github.io/)跳转到[新动态研究页](https://qwen.ai/research)；解出的 research-list API 返回空列表；[Qwen Code](https://github.com/QwenLM/qwen-code/releases)对齐 npm CLI/SDK 及相邻版本。 | 受阻 | 0.30.5 与 SDK 同族，.6 在下窗；空响应不是研究零命中。 |
| SRC-DEEPSEEK | [Research／News](https://www.deepseek.com/en/news/)可见研究上沿 06-24、新闻 09-10，[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)近端 12-14；具名 DeepEP／DeepGEMM release 亦早于窗口。 | 已检查 | 只关闭可核的源切片，不把博客更新晚当发布。 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog)近端 2025-11、[研究](https://www.kimi.com/en/blog/)近端 10-24、[组织](https://github.com/MoonshotAI)最近新库 11-09；[Kimi Code 45 项](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=45)到 12-07。 | 已检查 | 保留当窗可判六个 canary 为一族；正式分发和界面版本不混记。 |
| SRC-TENCENT-HUNYUAN | [既有暂停](../_sources/daily-20261204/DISCOVERY.md)，未访问或绕行。 | 受阻 | 用户解除后定点补 12-17。 |
| SRC-ZAI | [官方 Research「全部」](https://www.zhipuai.cn/zh/research/) 11-22→08-26→08-14，[发布说明](https://docs.z.ai/release-notes/new-released)上沿 08-26，ZCode 11-23。 | 已检查 | 带末尾斜线入口恢复了索引，具名最新已早于窗。 |
| SRC-BYTEDANCE-SEED | [英](https://seed.bytedance.com/en/public_papers)／[中](https://seed.bytedance.com/zh/public_papers)论文前 20/267 条约 11-14→09-25；[Blog](https://seed.bytedance.com/en/research)近端 Seed3D 12-14→11-30，VeOmni 12-09、组织最近新库 11-06。 | 已检查 | 首屏已越早边，不逐页扫描旧内容；不以批次更新时间归属。 |
| SRC-BAIDU-ERNIE | [研究「全部」](https://ernie.baidu.com/zh/research/)读取排序 11-11→11-09→11-05，[技术博客](https://ernie.baidu.com/blog/zh/)及[官方发行](https://github.com/PaddlePaddle/ERNIE/releases)近端 2025-06-30。 | 已检查 | 可见研究目录与同族博客不重复。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)八个可见 Paper 跨 06-29 至 2025-05，Blog 15 个未具日、另有 More；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)确版近端 11-27。 | 受阻 | 具名条目可核，缺含后段的日级博客编年；不把 UI 可见项当完全覆盖。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)非置顶首项 M4 RL/MOPD 属前窗；[Code 技术文](https://code.minimax.io/docs/techblog)近端 11-05，Code v0.8.5 12-07；[OAC](https://github.com/MiniMax-AI/OpenAgentCore/releases)确版对比跨窗。 | 已检查 | v0.14–0.17 是一族，v0.18 窗外；不重新审前窗 M4。 |
| SRC-ARXIV | [12 类日榜、RSS、主题回执](../_sources/daily-20261218/ARXIV.md)同一 Thu Dec17，精确版本／分类去重；首批两组互校准。 | 已检查 | 定点旧稿或正式版未决见 §5；不宣称全学科召回。 |
| SRC-OPENREVIEW | 按需，仅检查 [TRIDENT 论坛](https://openreview.net/forum?id=2UTqijjMAy)和[线性注意力会前稿](https://openreview.net/pdf?id=BJanFBEsT1)的具名原件与会议公示，不扫描其他条目。 | 受阻 | TRIDENT 未取得初版全文时间；线性注意力稿有较早同题会议公示，未证本窗差额。两项隔离见 §5。 |
| 表外：[NeurIPS](https://neurips.cc/virtual/2026/poster/155841) | 只核具名海报、同题作者入口和出现日期；完整稿归属另核 OpenReview。 | 已检查 | 海报可定日，只证较早披露的内容。 |
| 表外：[MICRO](https://www.microarch.org/micro59/program/) | 只核具名会程、作者 artifact 和出版商入口，不扫描其他会议研究。 | 受阻 | 未取得出版商确版正文及可证实的新旧差额。 |
| 表外：[Perplexity Frontier Research](https://www.perplexity.ai/en-GB/hub/blog/hydra-multi-agent-rl-for-research) | 仅定点全文、作者帖确切时间与较早公开模型卡，不扫描全站。 | 已检查 | 技术报告新增证据，不移较早权重归属。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Code v2.1.352](https://github.com/anthropics/claude-code/releases/tag/v2.1.352) | 2026-12-17 | 开始执行与被拒绝是不同状态，恢复不能由界面动作授权重做；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 恢复的效果账本](../../../../books/part-07-agent/81-workflow.md#resume-的语义必须比有-checkpoint更具体) |
| [Gemini Live 1 and Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 2026-12-17 | 把实时可见性与该停、该说、该继续听的评估责任分开；2+3+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 双工输入](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#full-duplex-输入让-fusion-变成在线状态路由)、`PLATFORM-EVALUATION-SYSTEM` [Ch66 双工评估](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#duplex-agent-evaluation-要联合测-timing-与-content) |
| [Muse Realtime Voice](https://research.meta.ai/blog/muse-realtime-voice) | 2026-12-17 | 前台话轮、后端委派和外部效果完成应成为独立状态；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 实时语音的提交边界](../../../../books/part-07-agent/81-workflow.md#continuous-time-agent-需要可中断可恢复的-workflow-state) |
| [Qwen Code v0.30.5](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.5) | 2026-12-17 | 工具结果的模型视图必须与原始证据、显示与真实效果分开；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 模型读到的工具结果](../../../../books/part-07-agent/78-tool-calling.md#tool-catalog-与-tool-result-都必须有-typed-admission) |
| [Kimi Code：12 月 17 日的 CLI／Desktop canary](https://github.com/MoonshotAI/kimi-code/compare/15a2e059...de521047) | 2026-12-17 | 进行中的转向与新轮独立排队不能共用覆盖式状态；2+3+2=7 | 深入完成 | 仅报告：Ch81，canary 宿主的有限收条 |
| [OpenAgentCore v0.14.0–v0.17.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.17.0) | 2026-12-17 | 会话绑定可执行工件身份，默认切换不自动替换仍在用的旧工件；3+3+2=8 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84 Release、Canary 与 Rollback](../../../../books/part-07-agent/84-agent-platform.md#releasecanary-与-rollback) |
| [Hydra: Scaling Multi-Agent Reinforcement Learning for Research](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf#page=1) | 2026-12-17 | 同一团队的总生产成本与最后一个 peer 的完成时间是不同学习目标；3+3+2=8 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 成本与时延](../../../../books/part-07-agent/82-multi-agent.md#总-cost-与-wall-clock-latency-需要不同-credit-assignment) |
| [Sampling a Language Model by Perturbing Its Weights](https://arxiv.org/html/2612.27227v1) | 2026-12-17 | 随机性也可在轨迹前采一次权重，而非每步采 token；2+2+3=7 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20 随机性与目标分布](../../../../books/part-02-model/20-sampling.md#token随机性与目标选项分布) |
| [Cardea: Learning How Much Robot Policies Should Rely on Imagination](https://arxiv.org/html/2612.27229v1) | 2026-12-17 | 同一世界模型保留两个训练端点，当前状态选择动作侧依赖未来预测的程度；2+2+3=7 | 深入完成 | 仅报告：Ch26，合成与小实机压力点 |
| [Conformal Prediction Under Calibration Data Leakage in Language Models](https://arxiv.org/html/2612.27189v1) | 2026-12-17 | 校准样本与训练来源重叠可在 checkpoint、测试和准确率不变时破坏覆盖；3+2+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准状态](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#continual-update-需要同步推进-calibration-state) |
| [Why LLM Routing Is Hard](https://arxiv.org/html/2612.26120v1) | 2026-12-17 | 同测试上选最优模型与对新任务能学到该选择是两种问题；3+2+2=7 | 深入完成 | 仅报告：Ch62 的路由可学性受限对照 |
| [Can Weight-Space Programming Replace GRPO for LLM Post-Training?](https://arxiv.org/html/2612.25872v1) | 2026-12-17 | 拆掉 parser 后表观 post-training 收益可不再伴随内容改善；3+1+2=6 | 深入完成 | 仅报告：Ch66，受限解析／内容比较 |
| [My Mom Is Not Your Mom: Measuring False Merges of Context-Dependent Reference in Agent Memory](https://arxiv.org/html/2612.25673v1) | 2026-12-17 | 上下文相对实体写入后可能不可逆错并，区别读出归因；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 记忆身份与写入](../../../../books/part-07-agent/77-memory.md#graph-memory-的-relation-也需要-provenance) |
| [Fast Block Diffusion Training via Multi-Mask Context Sharing](https://arxiv.org/html/2612.26899v1) | 2026-12-17 | 共享 clean block 上下文提升每份原始序列的监督密度，但需分开可见性和训练目标；2+2+3=7 | 深入完成 | 仅报告：Ch24，原原则已在，保留具体训练与评价反证 |
| [Which vLLM? Baseline Identity and Version Sensitivity in Multi-LoRA Serving Evaluations](https://arxiv.org/html/2612.25800v1) | 2026-12-17 | 对照须匹配实际 adapter 执行、有效输出与首 token 协议，不能用引擎名替代；3+3+2=8 | 深入完成 | 整合：`INFER-VLLM` [Ch50 Dynamic LoRA](../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么) |
| [EvoDP: Capacity- and Prefix-Aware Decode Rank Scheduling for Disaggregated LLM Serving](https://arxiv.org/html/2612.26085v1) | 2026-12-17 | 按完整冷进入计页并用 worker 累积 ACK 替在途预留做单计转移；3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 的 Cache 准入](../../../../books/part-05-inference-system/56-inference-scheduling.md#cache-reuse-不能越权承诺-accelerator-deadline) |
| [A Roofline Analysis of Communication in Distributed LLM Inference](https://arxiv.org/html/2612.26201v1) | 2026-12-17 | 通信资源上界需与最热点方向及算子依赖共同计；3+3+2=8 | 深入完成 | 仅报告：Ch54，对 Roofline 方法的局部部署设界 |
| [RetroInferV2: A Faster and More Accurate Sparse Attention Engine via Second-Order Estimation and GPU-Centric Fused Execution](https://arxiv.org/html/2612.25912v1) | 2026-12-17 | KV 数据可以留在主机而设备拥有访问与逐层分配决策；2+3+2=7 | 深入完成 | 仅报告：Ch45/54 的受限 GPU 执行案例 |
| [Noisy Latent Semantics Matter: Pushing the Reconstruction-Diffusability Frontier of VAEs for Multimodal Synthesis](https://arxiv.org/html/2612.27231v1) | 2026-12-17 | 语义蒸馏读带噪 latent，重建保真相同也不代表对下游扩散同样好；2+2+3=7 | 深入完成 | 仅报告：Ch23，受限 codec 与生成器对照 |
| [PD Next: Reconciling Prefill and Decode for High-Goodput Sparse-Attention MoE Serving](https://arxiv.org/html/2612.26609v1) | 2026-12-17 | 稀疏 Attention 的长期 KV 压力可翻转 P/D/F 分池，并需独立排干执行；3+3+2=8 | 深入完成 | 仅报告：Ch55，保留单机共池的条件，不替换静态分池 |
| [CP-KV Sharding: Breaking the KV Capacity Wall in Context Parallelism for Long-Context LLM Serving](https://arxiv.org/pdf/2612.26616v1) | 2026-12-17 | CP 的查询拆分、常驻 KV 页 owner 与活动拼一起算须分开；3+2+2=7 | 深入完成 | 仅报告：Ch45，Prefill 的新布局证据而非通用持久缓存 |
| [No Capacity Resurrection: Stateful Testing and Durable Allocation Semantics for Kubernetes Dynamic Resource Allocation](https://arxiv.org/html/2612.26410v1) | 2026-12-17 | 动态资源只对已提交的历史记账承诺，不从当前目录回填解释；3+2+2=7 | 深入完成 | 仅报告：仅限 Ch63 的防御原则；不采用具体漏洞复现 |
| [SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models](https://arxiv.org/html/2612.26528v1) | 2026-12-17 | 浅层预填充的跨循环对齐要分开保护位置 sink 和深化证据 token；3+2+2=7 | 深入完成 | 仅报告：Ch50／Ch22 的实验分支，局部拟合不成为默认 |
| [Do Loops Count as Reasoning Steps? On the Nature of Recurrence in Pretrained Looped Language Models](https://arxiv.org/html/2612.25599v1) | 2026-12-17 | 循环深度的收益须在相同 FLOPs 或硬 token 限制下与外部续写分别比较；3+2+2=7 | 深入完成 | 仅报告：Ch17，同模型机制分辨 |
| [LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving](https://arxiv.org/html/2612.25945v1) | 2026-12-17 | 闭环评估在背景仍变化时把模型等待计入控制步，排名会反转；3+2+2=7 | 深入完成 | 仅报告：Ch26，指定 simulator 与延迟计量的反证 |
| [Silent Failures in Tool-Using LLM Agents](https://arxiv.org/html/2612.26750v1) | 2026-12-17 | 工具成功 envelope 未收到必要证据, 衡量作答倾向和事实正确要分开；2+2+2=6 | 标准完成 | 仅报告：Ch78 的假成功对照，无一般成功率保证 |
| [Hindsight Process Reward Modeling for Reinforcement Learning of Multi-turn LLM Agents](https://arxiv.org/html/2612.25436v1) | 2026-12-17 | 离线过程评分的信息集可与人工标签都读到最终结果，但动作不能；2+2+2=6 | 标准完成 | 仅报告：Ch31 的受限 hindsight 监督例 |
| [Direction-Stratified Distillation: Directional Supervision and Gradient Concentration in On-Policy Distillation](https://arxiv.org/html/2612.26111v1) | 2026-12-17 | 同一蒸馏采样率也可改变正负训练信号的构成；2+1+2=5 | 标准完成 | 仅报告：Ch29，受限选择分布，并非新通用采样法 |
| [Disagree to Deploy: Discordance Retrieval for Sparse Evaluation of LLMs](https://arxiv.org/html/2612.25779v1) | 2026-12-17 | 从相似模型取历史全题与锚点差，而不拿近邻分当新模型真值；2+2+2=6 | 标准完成 | 仅报告：Ch66，历史可比性下的稀疏评估 |
| [Online Context Distillation: Learning from a Single Forward Pass](https://arxiv.org/html/2612.26372v1) | 2026-12-17 | 把文档在线读数变成后续请求可读的 adapter，同时支付质量与训练成本；2+2+2=6 | 标准完成 | 仅报告：Ch75，不证可长期保留或安全 |
| [Knowing How to Respond: Response-Strategy Alignment and LLM-as-a-Judge Reliability](https://arxiv.org/html/2612.26537v1) | 2026-12-17 | 回复方式与偏好、judge 和读者一致性分别计；2+1+2=5 | 标准完成 | 仅报告：Ch66，小样的人评与特定 judge 对照 |
| [Characterizing Responsiveness in Interactive World Model Serving](https://arxiv.org/html/2612.25931v1) | 2026-12-17 | 流式世界模型需要从动作到画面反馈计响应，不只看 FPS；2+2+2=6 | 标准完成 | 仅报告：Ch25，给定配置，未证框架普遍排序 |
| [AlignDiag: Stage-Aware Multi-Source Diagnosis for Cross-Hardware Training Migration](https://arxiv.org/html/2612.25179v1) | 2026-12-17 | 按阶段限制跨加速器数值漂移与真实错误的归因；2+2+2=6 | 标准完成 | 仅报告：Ch66，有限迁移诊断 |
| [AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?](https://arxiv.org/html/2612.25206v1) | 2026-12-17 | 算子总体提速不能抵消指定硬件 case 的退化；2+2+2=6 | 标准完成 | 仅报告：Ch49，受测 Ascend 运维形状集 |
| [Dynamic LLM Routing: When to Admit a New Model?](https://arxiv.org/html/2612.25237v1) | 2026-12-17 | 候选接入新 router 之前，应同时测历史残差可预测性与得失重定向；2+2+2=6 | 标准完成 | 仅报告：Ch62，只支持给定离线池和回归 |
| [The Calibration Forward Is Part of the Artifact: Build Nondeterminism and Calibration-Execution Sensitivity in Weight-Only LLM Quantization](https://arxiv.org/html/2612.26652v1) | 2026-12-17 | 校准前向可能改变最终量化权重；制品复现与目标任务验收不能互代；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 选择误差度量与更新轨迹](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化算法必须区分选择误差度量与忠实执行更新轨迹) |
| [Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators](https://arxiv.org/html/2612.26425v1) | 2026-12-17 | 策略排序正确时，模型单次判决仍可能系统性漏掉真实成功；3+2+2=7 | 深入完成 | 仅报告：Ch25 的配对实机反例；现有章已分责，不改书 |
| [TideCache: Training-free KV Caching for Insertion-Deletion Editing in Diffusion Language Models](https://arxiv.org/html/2612.26137v1) | 2026-12-17 | 把插删引起的显式坐标偏移与表示陈旧分成旋转、局部重算和快照刷新；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 非 Prefix 复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) |
| [Resource-Compatible Elision of Speculative Value Construction for Semantic JSON Decoding](https://arxiv.org/html/2612.26115v1) | 2026-12-17 | 省去 mask 探测的临时值写入，仍要保留预算错误、资源状态及提交语义；3+2+2=7 | 深入完成 | 整合：`INFER-SGLANG` [Ch51 Structured Generation 也是 Runtime State](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |
| [Tailor: Compiling Triton and PyTorch for a Configurable Open GPU](https://arxiv.org/html/2612.25381v1) | 2026-12-17 | 编译移植应分开高层 legalization 与低层 MMA／访存改写；2+2+2=6 | 标准完成 | 仅报告：Ch49，有限仿真/器件映射 |
| [FlowMatch-Parallel: Low-Latency Multi-GPU Temporal Parallelism for Flow Matching Inference](https://arxiv.org/html/2612.25258v1) | 2026-12-17 | 时间子区间的依赖转发与低成本求解器是不同优化；2+2+2=6 | 标准完成 | 仅报告：Ch24，模型与数值容忍条件内 |
| [Hybrid Inference: Serving LLMs on Local GPUs with SLO-Aware Remote Offloading](https://arxiv.org/html/2612.26123v1) | 2026-12-17 | 本地队列下按 deadline 预算转远端，而不是本地/全远端二选一；2+2+2=6 | 标准完成 | 仅报告：Ch56，回放估算非硬 SLO |
| [Benchmarking the Energy of Successful AI Goals on the NVIDIA GB10: Readings, Trust and a Public Leaderboard](https://arxiv.org/html/2612.26400v1) | 2026-12-17 | 每成功目标能耗要把失败/重做计入分子，并明确系统边界；2+2+2=6 | 标准完成 | 仅报告：Ch70，单机功耗测量合同 |
| [PruneFS: Regeneration-Aware Filesystem Checkpointing for Coding Agents](https://arxiv.org/html/2612.26545v1) | 2026-12-17 | 恢复文件系统保留路径和来源语义，而不要求所有文件逐版本驻留；2+2+2=6 | 标准完成 | 仅报告：Ch81，可再生本地工件的实例 |
| [ExpertFetch: An Autonomous Engine for Predictive Prefetching and Deterministic Caching in LLMs](https://arxiv.org/html/2612.27039v1) | 2026-12-17 | 专家预取需要同时约束流量优先级和发现已被实际消费者释放；2+2+2=6 | 标准完成 | 仅报告：Ch54，模拟的硬件 metadata 路径 |
| [Learned Rotations for Low-Bandwidth Pipeline-Parallel GRPO](https://arxiv.org/html/2612.25732v1) | 2026-12-17 | 流水线激活压缩的局部坐标选择影响长轨奖励更新；2+2+2=6 | 标准完成 | 仅报告：Ch37，有限模型与软仿真 |
| [Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos](https://arxiv.org/html/2612.25745v1) | 2026-12-17 | 跨本体 3D 手位姿监督与多视角数据配方须分开比较；2+2+2=6 | 标准完成 | 仅报告：Ch26，组合数据而非单因素视角 |
| [Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation](https://arxiv.org/html/2612.27215v1) | 2026-12-17 | 流式蒸馏由因果 teacher 的 chunk 速度信号与双向 teacher 的窗口 endpoint 分责；2+2+2=6 | 标准完成 | 仅报告：Ch24，保留同设置的质量反侧 |
| [Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training v2](https://arxiv.org/html/2612.19411v2) | 2026-12-17 | 重要修订：约束理想去空闲参照以及新增生成工作与完成速率的分离；不重复评分 | 深入完成 | 仅报告：Ch33 的有限采样，保留原日报结论 |
| [How Predictable Is Expert Routing in MoE Models? v2](https://arxiv.org/html/2612.13265v2) | 2026-12-17 | 重要修订：更正 expert routing 的模型人口和预取收益适用条件；不重复评分 | 深入完成 | 仅报告：Ch21，保留费率与批条件 |
| [AdERA: Adaptive Exponent Reuse for Lossless Allgather in Sharded MoE Training v2](https://arxiv.org/html/2609.04609v2) | 2026-12-17 | 重要修订：两层消融把 GraphATen 改写与压缩开销分开，限制早期 headline 的归因；不重复评分 | 深入完成 | 仅报告：Ch39，已纳入的指数复用不受影响 |
| [Cross-Facility LLM Pre-training on HPC: Elastic Aggregation, Lease-Based Data Allocation, and Queue-Aware Placement v2](https://arxiv.org/html/2610.03457v2) | 2026-12-17 | 重要修订：加入单站匹配对照，跨站并非训练质量差的唯一解释；不重复评分 | 深入完成 | 仅报告：Ch36，新的反事实不改原多站报告 |
| [TENT: A Declarative Slice Spraying Engine for Performant and Resilient Data Movement in Disaggregated LLM Serving v3](https://arxiv.org/html/2604.00368v3) | 2026-12-17 | 重要修订：移除两类专有平台性能引用，保留采纳的通用分层边界；不重复评分 | 深入完成 | 仅报告：Ch52，不继承删除的平台数字 |
| [Native-Block Execution for Quantized Projection and K/V-Resident Computation with Dual-View Access for LLM Inference on RISC-V Vector Processors v2](https://arxiv.org/html/2611.31937v2) | 2026-12-17 | 重要修订：新增优化 RVV 的端到端消融，区分权重读入与 KV 局部读出的贡献；不重复评分 | 深入完成 | 仅报告：Ch49，只证特定 FPGA 的比较 |
| [CMT-RAG: Complementary Memory Traces for Multi-turn Multi-hop RAG v3](https://arxiv.org/html/2607.26470v3) | 2026-12-17 | 重要修订：跨版本问答分数不可脱离换掉的 passage pool 和测试集；不重复评分 | 深入完成 | 仅报告：Ch76，证据修订而非简单质量回退 |
| [VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents v3](https://arxiv.org/html/2612.05497v3) | 2026-12-17 | 重要修订：同协议补齐 WebShop Agent-Omit 对照；不重复评分 | 深入完成 | 仅报告：Ch33，单一受测切片的适用边界 |
| [CoRe-VLA: Preserving Cross-View Coordination in VLAs under Camera Shifts v2](https://arxiv.org/pdf/2609.37150v2) | 2026-12-17 | 重要修订：在共同成功轨迹上独立计异步切换延迟与被拒计划；不重复评分 | 深入完成 | 仅报告：Ch26，新证据边界，不重新宣布 ETCA |

## 4. 证据与知识整合

### [Claude Code v2.1.352](https://github.com/anthropics/claude-code/releases/tag/v2.1.352)

[npm 官方登记](https://registry.npmjs.org/@anthropic-ai%2fclaude-code) `12-17T15:32:57.374Z`，GitHub 发布说明 `18:35:15Z` 已下一日，仅作同版证据；相近 SDK 不再计。Esc 在命令或编辑开始后不能标记被拒从而再次执行；续跑原 workflow 不等新运行。说明仅厂商版本声明，不保证任意中断的幂等、原子回放或已提交的外部效果可逆。

### [Gemini Live 1 and Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

官网 JSON-LD `12-16T20:00Z`。[模型卡](https://deepmind.google/models/model-cards/gemini-live-duplex-1/)和 LiveAV-Bench §2.4–2.5/表3、§3、§5 区分 Duplex 连续感知与 Live 的轮转。正在说话才计某些停止／续答机会，基线可见人口不一定相同；应明示每模型适格机会并另报不以其开口为条件的机会。按完整 tape 比较，不能把同一 tape 的 moments 当独立试验；静态英文素材、有限画面频率及 judge 不是生产时限或分支交互。现有书稿已有时序与内容分责。

### [Muse Realtime Voice](https://research.meta.ai/blog/muse-realtime-voice)

原页 `12-17T00Z`。[API 原件](https://dev.meta.ai/docs/muse-realtime-voice)界定自动／手动 turn endpoint 和异步 backend delegation。客户端交回的委派结果按 opaque ID 在轮之间关联；Responses 的 call ID、delegation ID 与之后续接不是已提交效果的凭据。取消回复/丢弃前台音频不自动撤回后端操作，也未承诺重连续游标；固定 speech/backend 配置不能归因通用底层架构。

### [Qwen Code v0.30.5](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.5)

GitHub 发行页时钟为 `12-17T01:19:53Z`，[npm CLI](https://registry.npmjs.org/@qwen-code%2Fqwen-code)为 `12-17T01:42:41Z`，两者同属本窗；相邻 SDK 同家族不再计。[#20848](https://github.com/QwenLM/qwen-code/pull/20848)在 model-facing 工具输出实施投影，独立处理原媒体／恢复 metadata 和 replacement 预算。异常替换可被截留，执行 hook 失败却可回到原结果；Hosted Harness 不支持该字段，ACP 原件、显示或会话可能保留原始结果。不许用作全链脱敏。另核 [#20716](https://github.com/QwenLM/qwen-code/pull/20716)有限只读 Plan 和 [#20417](https://github.com/QwenLM/qwen-code/pull/20417)有界分页；不作为独立产品或成功率结论。

### [Kimi Code：12 月 17 日的 CLI／Desktop canary](https://github.com/MoonshotAI/kimi-code/compare/15a2e059...de521047)

窗内六个桌面／CLI canary 是一个版本族，不宣称 CDN 全部上线。[#6483](https://github.com/MoonshotAI/kimi-code/pull/6483)在同一 ACP driver 对 steering 和 idle race 作边界；不是打开第二个并发 prompt，也不撤消工具效果。[#6039](https://github.com/MoonshotAI/kimi-code/pull/6039)证据只涉独立早到轮不覆写的脚本测试，[#6560](https://github.com/MoonshotAI/kimi-code/pull/6560)空用量不应冒为确切零但旧口径仍有限。PR 在包前可见，归属是分发，不写实现初发。

### [OpenAgentCore v0.14.0–v0.17.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.17.0)

[四次确版差异](https://github.com/MiniMax-AI/OpenAgentCore/compare/v0.13.0...v0.17.0)尾端 `12-17T10:42:40Z`。[v0.16.0 契约](https://raw.githubusercontent.com/MiniMax-AI/OpenAgentCore/v0.16.0/docs/contracts.md)以 manifest 的 driver/worker digest 与能力验证绑定会话并留仍在用的旧 build。旧式会话下一轮迁移；v0.17.0 改新默认名称，只有保留旧 build 的会话才延续，显式旧名可拒绝。版本公告/测试不保证所有远端分发后端或无中断恢复。模板净化/预算上限只作说明，不把本窗计成四份材料。

### [Hydra: Scaling Multi-Agent Reinforcement Learning for Research](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf#page=1)

[作者索引公告](https://x.com/perplexity_ai/status/2133248476440117552)与[同线程全文链接](https://x.com/perplexity_ai/status/2133248617842622697)原时间 `12-16T17:10:45Z`／`17:11:18Z`，落北京时间 12-17；只采技术报告发布事件，不以 PDF 服务器时间、权重仓库创建或[先发布权重的模型卡](https://huggingface.co/perplexity-ai/hydra-1-flash/blob/09377a56dce44570986d58af58847e72b4a653cc/README.md)证明全文首发：这份早期卡列出方法方向但正文仍标为待发。报告 §§3–5、表3／图11 比较 cost-only、latency-only 和双项惩罚：同样的 tokens/调用可在串行等待或重叠执行，按最晚逻辑时钟付时延 credit，工具费用另记；在 WANDR 的双 peer 低 effort 独立训练中，只有延迟惩罚又损失部分任务分。同一 team checkpoint 扩 peer 的模型时钟有改善，但不总比独立 single-agent RL 在相同 effort 更快；K=8/16 非原训练规模。[作者博客](https://www.perplexity.ai/en-GB/hub/blog/hydra-multi-agent-rl-for-research)所述 Vals 外部实验是 K=1，不能认证协作；模型时钟也不是实际生产时延。故障剔除是作者数据规则，不自动消除选择偏差。

### [Sampling a Language Model by Perturbing Its Weights](https://arxiv.org/html/2612.27227v1)

§2–5、表1：整段轨迹由同一扰动模型 greedy，token-space 每步抽样则不同。小扰动下 logit 噪声取决于 Jacobian、相关且非各向同性；特定小模型归一化参数扰动替代全权重，只支持局部近似。长输出受限任务有更多触顶与准确性反例，未测真实服务成本。 书稿保留采样粒度和权重/KV 身份约束，MathArena 的特定模型反例不写成普遍规律。

### [Cardea: Learning How Much Robot Policies Should Rely on Imagination](https://arxiv.org/html/2612.27229v1)

§4–5 表2、5：从相同冻结的端点训练生成器出发，逐 chunk 用状态门控制 action 对预测的读取，亦同固定有/无未来端点及预选固定混合比较。在较难的 RoboTwin 切片局部优于固定端点，小型实机只验证给定策略和试次，不代表预测总正确或物理安全； gating 没有无条件免除预测成本。

### [Conformal Prediction Under Calibration Data Leakage in Language Models](https://arxiv.org/html/2612.27189v1)

§3–5、§9、§11：对 Qwen2.5-1.5B 的三组 MMLU 切片，只互换未用于适配／已被微调的校准池；同 seed 共享 checkpoint 与测试。答案字母监督下保留池接近名义覆盖、暴露池欠覆盖甚至空集合；不同监督/评分幅度不同。已知暴露不能代表未知预训练污染，改变分数缩窄相对差距也非恢复名义覆盖。正文落实训练→校准的第二条边界。

### [Why LLM Routing Is Hard](https://arxiv.org/html/2612.26120v1)

§3–7：已知相同的候选也会因有限采样在 max plug-in 下出现表观差异。用独立重试估计是否有真优势，另当作 held-out 路由学习问题；受测 TF-IDF 路由未超过固定候选，不意味着更强路由也不可能。

### [Can Weight-Space Programming Replace GRPO for LLM Post-Training?](https://arxiv.org/html/2612.25872v1)

§3.2–4.6、表1、附录F：分开严格输出和宽松可解析的内容，引入不改权重的 constrained decoding control；严格和宽松的差并非语义真值。小模型、单一 WSP agent／步预算／LoRA recipe，不能外推通用推理互换。6 分仅纠正结果解释。

### [My Mom Is Not Your Mom: Measuring False Merges of Context-Dependent Reference in Agent Memory](https://arxiv.org/html/2612.25673v1)

§5–10 表3：成对模板的信息位置改变可触发 Graphiti 误写与派生问答归错，即使读侧固定也可出错；姓名显式化与重复等条件共同变动，不能把差全部归给代词或从单次改写许诺通用修复。现有 Ch77 区分 speaker、merge/split owner 和按操作审计。

### [Fast Block Diffusion Training via Multi-Mask Context Sharing](https://arxiv.org/html/2612.26899v1)

§3.2／式6、§4.1、附录 A：多个噪声视图只读同一份较早 clean blocks 与各自当前块，不跨视图看答案。理想独立取样及原重要性权重可保持旧目标；实际互补 mask、按次数及等权 CE 对应不同估计，不能搬用无偏证明。固定 masked copies 也减少 unique examples；SlimPajama 与七域 NELBO 比较不认证大模型扩展性、生成质量或线上节省。

### [Which vLLM? Baseline Identity and Version Sensitivity in Multi-LoRA Serving Evaluations](https://arxiv.org/html/2612.25800v1)

§3–7、表5–6：确切复跑两篇的发布基线并读第三篇代码；只跑主干、合并副本、原生混批的计算不同。旧版显存计账变化能启动失败或生成空响应；streaming 非同口径改变达标率而非论文原吞吐结果。固定 Qwen3-8B/A100 的合成 adapter 结果也对 slots、MPS 和 seed 敏感。未重跑各提案、未推翻其工作负载结果。

### [EvoDP: Capacity- and Prefix-Aware Decode Rank Scheduling for Disaggregated LLM Serving](https://arxiv.org/html/2612.26085v1)

§3–5、§6.1–6.4：预测命中不能同时抵扣已含可驱逐页的库存；提交前先入控制面账本，worker 在快照包含连续序号时交接，过期不派发；真正锁页仍由 worker。多节点 GLM 受控回放的逻辑传输量不是物理流量，队头保护也会让其他请求延后；超过初始输出额度仍可能发生撤回。

### [A Roofline Analysis of Communication in Distributed LLM Inference](https://arxiv.org/html/2612.26201v1)

§2–5、附录B：共享资源上的同向热点因子、传输合并/打包及发布依赖会改变所需带宽；不可重叠阶段需分别求资源下界再相加。GH200 跨节点 GEMM→AllReduce 与 B300 expert combine 为分别独立的测试；单 kernel 或 trace 模型不是端到端、跨拓扑的 SLO。

### [RetroInferV2: A Faster and More Accurate Sparse Attention Engine via Second-Order Estimation and GPU-Centric Fused Execution](https://arxiv.org/html/2612.25912v1)

§3.1–4.3、表1：GPU 端 CLOCK 近似与设备分配使逐层 host miss 不在同一控制关键路径，仍保 PCIe 数据搬运；Residual 只估 cluster 的对角二阶项，不等 full attention。受测 A100+EPYC、给定稀疏比例和请求不证明跨模型服务达标或去掉 off-diagonal 无代价。

### [Noisy Latent Semantics Matter: Pushing the Reconstruction-Diffusability Frontier of VAEs for Multimodal Synthesis](https://arxiv.org/html/2612.27231v1)

§3–5、表1、10–13：固定/匹配生成器和宽度对照，区分普通重建、清洁 latent 语义和加噪后语义监督。多个 VAE 的评价主要是图像，语音分支另外对照；更强早期读出仍不代表域外或一般压缩等价。

### [PD Next: Reconciling Prefill and Decode for High-Goodput Sparse-Attention MoE Serving](https://arxiv.org/html/2612.26609v1)

§2、§3.1–3.3、§4、§6：当 F 侧空余 HBM 超过复制权重成本，可把 P/D/F 页放同一 pool；按 Decode lookahead 在图边界排干 Prefill，不改专家派发 kernel。8 GPU 单 NVLink、受测稀疏 GLM 有优点，短请求吞吐反退；多节点只是分析，低时限/慢 fabric 仍可分离。

### [CP-KV Sharding: Breaking the KV Capacity Wall in Context Parallelism for Long-Context LLM Serving](https://arxiv.org/pdf/2612.26616v1)

PDF §3.1–3.4、§5.5、§7.1：在 CP ranks 条带化 MLA/DSA/MTP cache，运行时临时 gather 活跃 prefix 并经行映射读取，不是永久全层广播。测试容量仅特定 Prefill 与 NVLink，active-prefix 临时缓冲会随批变化，也不证明跨节点或 256K+ 可完全隐藏搬运。

### [No Capacity Resurrection: Stateful Testing and Durable Allocation Semantics for Kubernetes Dynamic Resource Allocation](https://arxiv.org/html/2612.26410v1)

确版方法、验证与限制段（不延伸到复现）：比较分配时持久快照与后续可变资源目录，缺少证据时不自动放行；反事实回放只支持其模拟中部分历史，另有偏离与共享参考模型限制，不是生产漏配比例或公开改版声明。不记录触发逻辑、复现或操作性细节。

### [SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models](https://arxiv.org/html/2612.26528v1)

§3–5.3、附录 B/C：将少数初始位置跑完深度，其他关键 tokens 局部深化，背景 KV 在读取时以 per-head 近似而不落完整深态；只靠对齐可迁走注意力 sink。Ouro/Huginn 的短而密提示和自由生成存在反侧，teacher-forced KL 不充分，拐点是受测诊断而非常数。

### [Do Loops Count as Reasoning Steps? On the Nature of Recurrence in Pretrained Looped Language Models](https://arxiv.org/html/2612.25599v1)

§§3/6、图2/10：多圈对首选项的修正多于替换，仅小部分正确案例产生可见中间答案；不否定 latent reasoning。Inkling-V 128 的 GSM8K 样本，多数多 loop 条件被更低单题计算的单 loop 匹配或反超，但硬长度预算有限时有反转，FLOPs 不是延迟。

### [LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving](https://arxiv.org/html/2612.25945v1)

§3.4、§5.1–2、表2、图2、附录 C/G：在传送带仍移动时按硬件推理量测折算离散控制步，并统一注入延迟；动作 chunk 用尽后保持旧动作，可让无延迟较强的策略显著退步。用每 suite 固定延迟、固定种子，未测真实抖动或泛化排名。

### [Silent Failures in Tool-Using LLM Agents](https://arxiv.org/html/2612.26750v1)

§3–6 表4–5：同一 Hotpot 子集、同 BM25 工具的 8 个配对条件中，缺少目标证据但表面正常的返回较显式错误更易让模型作答。形状合法、证据支持与业务 outcome 不是同一验收；探索性混合 checker 需另付验证和误拒费用。

### [Hindsight Process Reward Modeling for Reinforcement Learning of Multi-turn LLM Agents](https://arxiv.org/html/2612.25436v1)

§3–5：在单 forward 的可见性约束下，让过程奖励 scorer 与标签器都消费已实现的完整轨迹，另和任务成功信号分开；动作 policy 仍只读当时状态。不把回溯 proxy 视为因果归因、在线可见或对所有任务可靠。

### [Direction-Stratified Distillation: Directional Supervision and Gradient Concentration in On-Policy Distillation](https://arxiv.org/html/2612.26111v1)

§3.3–6、表1–3：正方向只指 teacher 对实际生成 token 的概率更高，不等任务正确。绝对值 top-k 偏负向；分层可控制保留比例但不恢复梯度比或原目标无偏。1.5B/4B 与特定老师，未证明统一门槛。

### [Disagree to Deploy: Discordance Retrieval for Sparse Evaluation of LLMs](https://arxiv.org/html/2612.25779v1)

§3–4、附录 A–C：新模型用锚点成绩，近邻只补历史全题与锚点残差；时间留出、同查询预算比较误差和选择损失。必须共享评分制度并留有逐题历史，不能拿掉新测试或用于未核私域。

### [Online Context Distillation: Learning from a Single Forward Pass](https://arxiv.org/html/2612.26372v1)

§3–5、表2–4：按文档保实际在线 forward、增加无文档训练 pass，冻结主模型并迁移到文档 adapter。配对请求更少 GPU 时间但 Qwen 切换后准确率退步；负载试验 uses 同 rank 随机 adapter，不是部署墙钟与持久知识保证。

### [Knowing How to Respond: Response-Strategy Alignment and LLM-as-a-Judge Reliability](https://arxiv.org/html/2612.26537v1)

§3–5、附录G：judge 选择非直接回答的比率与小样的人类选择明显不同，且人工标注一致也较低。UK 样本、历史 Arena 回答，不能认为某个回应策略本身因果提升满意度。

### [Characterizing Responsiveness in Interactive World Model Serving](https://arxiv.org/html/2612.25931v1)

§2–7：追踪 chunk 边界等待与显示，后来动作可能被合并。四种发布配置在 H100 1–4 卡的差不隔离模型机制；只统计已应用动作排除了丢弃、编码、网传/显示时延，不能当真实互动 SLO。

### [AlignDiag: Stage-Aware Multi-Source Diagnosis for Cross-Hardware Training Migration](https://arxiv.org/html/2612.25179v1)

§3–7：固定输入及 trusted reference，按集中消差、回放和撤销干预区分表现位置与来源。历史成对标签和少数 Qwen 小模型的是受限证据；两侧均错时可能通过，不推真实迁移正确性。

### [AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?](https://arxiv.org/html/2612.25206v1)

§3–5：在真实 Ascend 910B 的维护 CANN operators 上，用绑定参考、smoke、完整及 profile 三组，正确性、合计性能和每 case 下限分开。作者发现部分合计较好的案例过不了单点门，不代表任意形状或编译器。

### [Dynamic LLM Routing: When to Admit a New Model?](https://arxiv.org/html/2612.25237v1)

§3–4 算法1：现有 pool 的 pseudo onboarding 检查不确定性，另用新候选纠正/伤害的差额作为资格；多套离线池不是生产用户代价。历史残差、分布与稀疏事件改动时不得自动扩模型。

### [The Calibration Forward Is Part of the Artifact: Build Nondeterminism and Calibration-Execution Sensitivity in Weight-Only LLM Quantization](https://arxiv.org/html/2612.26652v1)

§3.1、§4–5、§7.1：同一 Llama 3.1 8B W4A16 的 GPTQ 配方，在 H20 默认 SDPA 的可变形状路径可因校准激活和 Hessian 差别产生不同 packed weights，连长上下文验收也可改变；Qwen 补充只证张量差异。固定 prompt 对照中，长度效应随校准后端而变，不能比较不同校准流或用其窄 PPL 分布代验长上下文。Ch49 补上舍入前的制品身份：记录 dispatch、复建逐张量对照和目标任务回归。未证明所有 PTQ 都不确定、某个长校准设置普遍更好或生产延迟改善。

### [Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators](https://arxiv.org/html/2612.26425v1)

§3.3、§4.1–4.4、表2–3：开放环重放给生成器真实动作并与同一次实机结果配对；Ego-100k 在三策略上排序一致，却与约一半的单次真值不一致，主要漏掉真实成功。闭环让策略消费合成观察，测的不是同一条动作路径；同任务实机重复也不是必然一致。真实视频 judge 标定不代证生成视频，RoboArena 是另一人群。Ch25 已将代理、实机行动结果和授权区分；只留本窗反例，不用它替实机验收。

### [TideCache: Training-free KV Caching for Insertion-Deletion Editing in Diffusion Language Models](https://arxiv.org/html/2612.26137v1)

§4.1–4.2、表1–2及附录 D：snapshot 中的存活位置随插删重新映射；在同一未旋转 key 下，重旋只纠正显式位置，V 和被改变的上下文表示仍可能陈旧。编辑邻域在当轮逐层重算、不回写 snapshot，远处累积差异靠整次刷新回收。DreamOn / ME-DLM 的局部比较不是逐 token 恒等；ME-DLM 表2只统计编辑期 FLOPs，非端到端服务。Ch45 已分清位置与上下文，不另写一套规则。

### [Resource-Compatible Elision of Speculative Value Construction for Semantic JSON Decoding](https://arxiv.org/html/2612.26115v1)

§III-B–D、§IV–V：mask 检查针对可证明没有值完成或 observer 事件的候选；仍保留原资源预算、失败顺序与 native advance。MaskForge 要求已有容量，OC 保留必要的 reserve；漏 native 预算错误的无检查消融是反例，而不是可用提速。差分涵盖多次 probe、rollback/replay 与配对输出；作者在 Apple M5 Pro/Qwen2.5-Coder-3B 的局部实验不代证其他 engine 或物理分配失败时序。Ch51 写入的是状态等价合同，不宣称 SGLang 已实现。

### [Tailor: Compiling Triton and PyTorch for a Configurable Open GPU](https://arxiv.org/html/2612.25381v1)

§4–5：在保持 Triton/PyTorch lowering 的情况下只补四层不同转换，主加速结果来自周期模拟；FPGA 只证部分机制，不能给全部线上模型的实际性能。

### [FlowMatch-Parallel: Low-Latency Multi-GPU Temporal Parallelism for Flow Matching Inference](https://arxiv.org/html/2612.25258v1)

§3.2、§5、§7、附录 A/C：依赖 ready 时允许按同 Parareal 更新提前结束阶段，另以离线风险/端点检查选局部 solver。'full' 是比较方法而非数学真解；多 GPU 图像实验没免离线规划，有限图片及延迟条件不认证真人交互。

### [Hybrid Inference: Serving LLMs on Local GPUs with SLO-Aware Remote Offloading](https://arxiv.org/html/2612.26123v1)

§3–5：预测本地完成、远端回程和 admission backpressure 分责。FreeInference 繁忙回放中延迟违约与远端成本的数字分别用不同基线；线上日与前一日不随机，且 replay 固定输出，不承诺生产因果。

### [Benchmarking the Energy of Successful AI Goals on the NVIDIA GB10: Readings, Trust and a Public Leaderboard](https://arxiv.org/html/2612.26400v1)

§II、§IV–VIII：Acer GB10 同样本口径对 chip、board 与成功目标，J/token 相近不保证 J/goal 相近；受测小任务和单器件比较不能作为多节点设施或真实插座电表。

### [PruneFS: Regeneration-Aware Filesystem Checkpointing for Coding Agents](https://arxiv.org/html/2612.26545v1)

§3–7：仅受信来源、有 retention 标记的可再生内容走临时侧存；恢复清理易失物、遮蔽旧副本。节省 retain bytes 仍要付 map、再生成和缺件成本；不构成任意外部效果回滚。

### [ExpertFetch: An Autonomous Engine for Predictive Prefetching and Deterministic Caching in LLMs](https://arxiv.org/html/2612.27039v1)

§III–IV：按预测载入，用 demand 与 prefetch 分账，并把驻留到消费结束交给硬件状态；Qwen3-30B-A3B/Phi3.5 的 Verilator+HBM2e 模拟、H100 microbench 参数非实际器件或服务证明。

### [Learned Rotations for Low-Bandwidth Pipeline-Parallel GRPO](https://arxiv.org/html/2612.25732v1)

§2–5：学正交变换把较大幅度的信息集中于较高精度坐标；四段模拟的 Qwen2.5-Math-1.5B 与等 payload 只证明受测任务。传输时间是单设备多进程模拟，不是真多机训练/收敛保证。

### [Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos](https://arxiv.org/html/2612.25745v1)

§3–5.3、表2：固定 tokens 且关闭 RSI，移除第三人称数据会同时改变预训和少量 replay，受测 RoboTwin 2.0 C2R 的差异不证明三人称这一个因素因果，完整配方还调整混合。

### [Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation](https://arxiv.org/html/2612.27215v1)

§4–5、表5、附录 B.4/F.3：在 student 自滚上分别约束局部和窗口，更换 causal teacher 可改善动态指标却降低总排序；训练预制、两套 teacher 及缓存读写仍有成本。15 秒小片段不能支持统一线上实时。

### [Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training v2](https://arxiv.org/html/2612.19411v2)

§6.2、表3–4、图3、§7：用保留 Sync 其余工作的局部乐观参照估算可去除 idle，排队 idle 不等 GPU 闲置；快慢端口还由尝试工作量和单位完成速率决定。Qwen3 家族、A100、前50步的对照不认证生产上限。与[此前 v1](../16/README.md#4-证据与知识整合)区别在参照与归因，不是新发布。

### [How Predictable Is Expert Routing in MoE Models? v2](https://arxiv.org/html/2612.13265v2)

§6.4：实验模型数、拥有保存轨迹的子集与不同视角的读数不共用分母；当预取通信不再是瓶颈或 batch 扩大，模型估算的好处变小。比较[旧 v1](https://arxiv.org/html/2612.13265v1)，不写新生产提速或主张存在通用可预测率。

### [CMT-RAG: Complementary Memory Traces for Multi-turn Multi-hop RAG v3](https://arxiv.org/html/2607.26470v3)

§4 表1/4：新版拆出测试划分，将自然多轮 MTRAG 纳入新的迁移对照，语料/检索和 passage 合同一起改。与[旧 v2](https://arxiv.org/html/2607.26470v2)分数只能各自引用，不能归因为同数据上的精度回退。

### [VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents v3](https://arxiv.org/html/2612.05497v3)

§4–5 表2、附录 A.5：当前 4B WebShop 上新增同协议对照；[旧 v2](https://arxiv.org/html/2612.05497v2)已包含 signed objective。保持无额外 rollout 的区分，不证明任何任务中屏蔽观测都更差或发布真实墙钟增益。

### [CoRe-VLA: Preserving Cross-View Coordination in VLAs under Camera Shifts v2](https://arxiv.org/pdf/2609.37150v2)

[v2 PDF](https://arxiv.org/pdf/2609.37150v2) §4.3、§5.5 表5、附录 C/J–L 和[旧 v1](https://arxiv.org/html/2609.37150v1)：新增多 backbone、相机与匹配 handoff 对照；共同成功子集的墙钟不代全任务成功。等待中拒绝的多个块仍花时间，未观察到定义冲突不代表无物理风险。

### [AdERA: Adaptive Exponent Reuse for Lossless Allgather in Sharded MoE Training v2](https://arxiv.org/html/2609.04609v2)

§5、表5：先固定图改写再切图加压缩。单节点 A100 上大部分差来自改图，多节点不同通信环境中压缩贡献更高。v2 调整模拟范围并扩部分长度，不将早期总倍数全归压缩；[旧 v1](https://arxiv.org/html/2609.04609v1)。

### [Cross-Facility LLM Pre-training on HPC: Elastic Aggregation, Lease-Based Data Allocation, and Queue-Aware Placement v2](https://arxiv.org/html/2610.03457v2)

§III-A、§IV 表IV：相同站点/机型、内层优化器、LR、batch 和训练预算；即使单站也可能比集中训练差，撤掉通信不等取消 BF16 roundtrip、outer update 或返回状态启动条件。[v1](https://arxiv.org/html/2610.03457v1)的多站结果保留；不能归因全给外层动量。

### [TENT: A Declarative Slice Spraying Engine for Performant and Resilient Data Movement in Disaggregated LLM Serving v3](https://arxiv.org/html/2604.00368v3)

对照[旧 v2](https://arxiv.org/html/2604.00368v2)和当前 v3 的实验段，GB200 NVL72 多节点和 Ascend 数字不在新稿；保留 H800 的受限结果与通用接口的区分。移除不自动表明全论文撤回，也不应继续把这些数字用作当前正面证据。

### [Native-Block Execution for Quantized Projection and K/V-Resident Computation with Dual-View Access for LLM Inference on RISC-V Vector Processors v2](https://arxiv.org/html/2611.31937v2)

§V-B：在 Q4_K_M、给定 RISC-V FPGA、Qwen3-1.7B/Llama3.2-1B 及 128 输入／64 输出对照里，补量化权重格式／KV 路径的独立贡献，主要收益不来自单独 KV 部分。与[旧 v1](https://arxiv.org/html/2611.31937v1)不同的是完整请求消融，不是现代商用 ASIC 或全 CPU 的通用加速。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、不进入 Books、不支撑无遗漏断言）：

- [Google Research](https://research.google/pubs/)、[Meta FAIR](https://ai.meta.com/research/publications/)、[Qwen Research](https://qwen.ai/research)及 [MiMo](https://mimo.xiaomi.com/)已核具名可见材料，缺日级研究编年或动态列表的可靠分页。重开条件：对应原厂日级条目、可核完整动态当日切片，或可以把机制、确版和 12-17 日期连起来的同期原件；只补相关原件和判断。
- 混元沿用[既有暂停](../_sources/daily-20261204/DISCOVERY.md)，未访问或绕行；用户解除后定点补查该日官方「全部」。
- [MMA 数值算术 2612.26952v1](https://arxiv.org/abs/2612.26952v1)与[正式 MICRO 会程](https://www.microarch.org/micro59/program/)及[更早作者 artifact](https://zenodo.org/records/23031788)同题；IEEE 出版原件和可验证公示日期未取得。重开条件：有明确日期的正式/作者完整版本，以及与本窗 arXiv 的具体技术差额。不给 12-17 首发分，也不臆造正式公开日。
- [TRIDENT 证据校准 2612.25259v1](https://arxiv.org/abs/2612.25259v1)在[官方 NeurIPS 海报](https://neurips.cc/virtual/2026/poster/155841)同题、同作者且公开核心比较；排程为北京时间 12-08 07:00～10:00，早于本窗。[作者同题 OpenReview](https://openreview.net/forum?id=2UTqijjMAy)的更早全文和确切日期受挑战，未证本窗新增机制/比较。重开条件：确切较早正文及能证明 12-17 实质差额的原件。与[前日报道的同名自投机解码](../17/README.md#4-证据与知识整合)不是同族，不挪已有日期。
- [线性注意力选择性记忆 2612.25687v1](https://arxiv.org/abs/2612.25687v1)对应 [SLMW 12-13 官方录用清单与海报](https://slmw2026.github.io/accepted-papers/#BJanFBEsT1)（同作者、同题机制，565 号），官方清单给出 [camera-ready](https://openreview.net/pdf?id=BJanFBEsT1)。不把 arXiv 本窗索引视为机制首发。重开条件：确版对照证明本窗新增可改变择用判断的机制或实验，不挪旧候选。
- [Codex #68587](https://github.com/openai/codex/issues/68587)是在窗内提交的运行异常用户报告，涉及 0.178.0 的结构化输出与续跑账本，是前一日披露的设计例外的反侧，不是维护者确认或新版本结论。§2 已核包时间，问题仍在待办；重开条件：维护者确认其语义与影响范围，或给出可审、无业务副作用的正式回归／修复。暂不复现或改 Books。

## 6. 复核

复核者：`dec18_gate`（新上下文、非作者；另有各领域确版审阅与写后检查）

结论：通过

独立核对 12 类公告段、57 组候选/证据卡及归属（50 项 arXiv 确版含 9 项重要修订，7 项具名机构/平台材料）、受限判断、§5 的隔离及 7 项 Books 实际写入和 owner。按主题抽查 5 条普通排除、核 4 条具名修订排除及 TENT 等证据边界，另核机构发布时钟、3 条会议早稿线索与 Auto-KForge 的已验收重复。复核补入四项、隔离较早会议材料并剔除已验收的重复证据，修正了源日期标签；不等同逐项重读全部论文附件或宽目录。V3 格式／一致性、42 项窗口测试、`git diff --check` 均通过。
