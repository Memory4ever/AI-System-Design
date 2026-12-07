# Weekly Research — 2026-W13

**规范：** V3
**窗口：** 2026-03-22 ～ 2026-03-28
**窗口说明：** 按 2026-11-22 授权保留旧档 03-23～03-29 的候选、日期、旧评分和有效证据；新增只按当前七个北京时间自然日检查。原档不搬移、不重评。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:01:17+08:00

## 1. 结论

这周补了两个容易被混读的工程边界。**分开测准确性和速度，就必须分开解释结果**：MLPerf 的 GPT-OSS 协议允许两种负载各做最合适的测量，再加有限的合规交叉检查；它仍不提供同一部署负载的联合质量—性能点。**监测也能制造被监测的故障**：Ray Data 的挂起检测会在调度器的关键路径发出阻塞查询，补丁先去掉默认探针，恢复调度与恢复观测覆盖是两件事。两点分别写入 Ch66、Ch67，实际书稿已由非写入者回读。

另有三个版本化工程边界：FlashInfer 的 device barrier 不能由主机端启用重叠来代替；Transformers 的内部生成状态与旧 remote code 的桥接参数要区分；SGLang 在 RC 中默认尝试分段图捕获，但只有满足运行条件的分段才能重放。

[七份已验 Daily](./_sources/DAILY_REUSE.md) 复用原结果；[45 个历史评分行及原证据](./_sources/LEGACY_ARCHIVE.md)逐字保留，不计入本轮新增。本轮 9 个差额家族，6 项深入、3 项标准；2 项实际整合、4 项已有覆盖、3 项仅报告。FIPO 是唯一按旧档具名错周线索恢复的 arXiv 家族，不重跑日池。未实际复现训练、推理、评测或故障；覆盖只指 §2 的有界检查。

## 2. 来源覆盖

[日报复用与各自然日原始停点](./_sources/DAILY_REUSE.md)和[周频、触发入口与排除记录](./_sources/SUPPLEMENT_20261122.md)可复查。日报沿用已有独立验收；源级有限或外部缺口不被其他入口抵销。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 Research、官方 3 月 RSS 邻段及 Sora、Model Spec 等具名事件 | 已检查 | 仅原 RSS 与具名原件，不证明历史所有版本逐字一致 |
| SRC-ANTHROPIC | 复用 Research 的 3 月日期元数据、Engineering 具名 Harness、Learning Curves 原件及范围判断 | 已检查 | 只限已记录研究范围，非机构全部新闻 |
| SRC-GOOGLE-AI | 复用 Google March 博客两页、DeepMind 第 3 页及具名原件 | 受阻 | 目标日 Publications 的历史主题日序切片；Blog 不替代 Publications |
| SRC-META-AI | 复用 Blog 两页、TRIBE／SAM 原事件与具名 HyperAgents 日期 | 受阻 | 非日序 Research／Publications 的目标切片 |
| SRC-QWEN | 复用 40 条实际公开 API 的日期与身份 | 已检查 | 没有总数/历史分页证明 |
| SRC-DEEPSEEK | 复用实际 News 及 Research 的有限可见目录和同身份字段 | 已检查 | 不宣称删除或私有历史 |
| SRC-MOONSHOT | 复用 Kimi Research 19 条与 Platform Blog/changelog 有限范围 | 已检查 | 不以渠道旧目录覆盖其他仓库 |
| SRC-TENCENT-HUNYUAN | 仅引用原日证停点；本轮不查 | 受阻 | 明确停止继续有效，不重试、替代或转交 |
| SRC-ZAI | 复用官方 Research 与实际 release 日期邻段 | 已检查 | 内部字段或收录日不替代首发 |
| SRC-BYTEDANCE-SEED | 复用有限 locale、论文页和 Blog 公开返回 | 受阻 | Blog 有返回数与总量差额及身份/日期缺口 |
| SRC-BAIDU-ERNIE | 复用技术 Blog 日期邻段 | 已检查 | 仅原日具体语言与页范围 |
| SRC-XIAOMI-MIMO | 复用可见 Paper、具名元数据及原有 Blog 恢复 | 受阻 | 个别日期 Blog/More 切片与具名 TTS 日期按原停点 |
| SRC-MINIMAX | 复用英文/中文 Blog、Agent Tech 现存和原日目录 | 受阻 | 03-28 Agent Tech 目标历史日期切片 |
| SRC-ARXIV | 复用七日主题窗、具名版本和贡献审阅；只定点回收 W12 分流的 FIPO 精确 v1 | 受阻 | 原日报 §5 与 Sommelier/SEAR 的具名公共日期、公告切片，不扩整个分类 |
| SRC-MISTRAL | News 03-31→03-23→03-17 和 Changelog 同 Voxtral TTS | 已检查 | 厂商比较不能证明通用时延或组件因果 |
| SRC-AI2 | Papers 精选、相邻 Latest 与 MolmoWeb/Point/Bot 具名正文 | 受阻 | Papers 连续主题日序不由精选目录或具名原件替代 |
| SRC-BLACK-FOREST-LABS | Research 09-22 FLUX 3 Action→03-03 Self-Flow | 已检查 | 有限研究卡，不扫普通产品发布 |
| SRC-PHYSICAL-INTELLIGENCE | 继承明确停止，未新访问 | 受阻 | 不走代查或等价入口 |
| SRC-WORLD-LABS | Research & Insights 04-14→03-03→01-21 | 已检查 | 限技术目录 |
| SRC-SSI | Updates 三条公告跨越窗前窗后 | 已检查 | 不推测未披露研究 |
| SRC-REFLECTION-AI | 独立注册 Blog 10-05→2025-08-09；Newsroom 不查 | 受阻 | Blog 有限范围不能替代明确停止的 Newsroom |
| SRC-AMI-LABS | Updates 现有唯一启动公开卡 03-10；此后本窗无可见卡 | 已检查 | 不回填后到机构研究或创始人个人研究 |
| SRC-THINKING-MACHINES | Connectionism 05-11→2025-10-27 | 已检查 | 限公开研究卡 |
| SRC-PRIME-INTELLECT | Blog 03-30 Browserbase→03-16 NVIDIA | 已检查 | 不扫普通提交 |
| SRC-SAKANA-AI | Blog 04-02→03-26→03-24→03-23→03-19；Namazu α 具名必要正文 | 已检查 | 不把本地化指标、转载或科学应用发表当新机制 |
| SRC-RECURSIVE | Recent Stories/Updates 可见技术稿最早 06-11 | 已检查 | 不以报道重建未公开技术 |
| SRC-MIND-LAB | Updates 04-03→03-24 Triquetra→03-16；本窗工作读正式说明 | 已检查 | Publications 精选不是全部历史索引 |
| SRC-SAND-AI | MagiAttention v1.1.1→v1.1.0；MAGI-1 Releases 无卡 | 已检查 | 不扫普通提交 |
| SRC-EVERMIND | Blog 04-17→03-18；EverOS 最早正式软件 06-06 | 已检查 | 区别研究公开和软件版本 |
| SRC-METR | Research、Notes 和 Updates 目标邻段；03-26 只读披露、防御含义和时点 | 已检查 | 私有报告与运行原件未公开，May 后更不回填 |
| SRC-PYTORCH | p1 v2.12.0→2.11.0→2.10.0；03-25 工程邻段 | 已检查 | 2.11、Flight Recorder、TorchTitan 已在冻结档，不重评 |
| SRC-MEGATRON-LM | p2 core_v0.17.0→core_v0.16.1；另核相邻 alpha/RC 日期 | 已检查 | 限维护者发行 |
| SRC-DEEPSPEED | p2 v0.18.9→0.18.8 | 已检查 | 两版本均不在窗中 |
| SRC-VERL | p1 v0.8.0→v0.7.1 | 已检查 | 不扩普通提交 |
| SRC-VLLM | p3 v0.18.1→v0.18.0；仅对齐旧具名 issue/PR | 已检查 | 稳定版相邻窗外；实验 PR 不冒充稳定能力 |
| SRC-SGLANG | p2 v0.5.10→0.5.10rc0→0.5.9；精确 RC 实现及独立 gateway | 已检查 | RC 不作所有后端/负载生产保证 |
| SRC-TRITON-LANGUAGE | p1 v3.7.0→3.6.0 | 已检查 | 非推理服务 |
| SRC-FLASHINFER | v0.6.8→0.6.7→0.6.6；0.6.7 Release 的具名 PDL 更正与 patch | 已检查 | 不扩各 GPU、AOT 和依赖版本组合 |
| SRC-NCCL | p2 v2.30.3-1→2.29.7-1 | 已检查 | 非 PyTorch 自有诊断 |
| SRC-HF-TRANSFORMERS | p4 v5.5.0→5.4.0→5.3.0；5.4.0 具名生成状态入口 | 已检查 | GitHub Releases 不代 HF Papers，不扫全部 model PR |
| SRC-KSERVE | p2 v0.18.0-rc0→0.17.0 | 已检查 | 不扩无发布实现 |
| SRC-RAY | p2 ray-2.55.0→2.54.1→2.54.0；核 #61895 | 已检查 | 未运行受影响的流水线或测性能 |
| SRC-MCP | 规范 Releases p1 2026-07-28-RC→2025-11-25 | 已检查 | 不把各语言 SDK 当协议版本 |
| SRC-MLCOMMONS | 03-24 GPT-OSS 与 DeepSeek-R1 的 benchmark 协议说明，核 TEST07/09 | 已检查 | 04-01 结果不在窗；不是当周才建立规则的证明 |
| SRC-TORCHTITAN | 旧 03-25 B200 recipe 及原合入证据复用 | 已检查 | 不是新版本或通用性能结论 |
| SRC-DEEPEP | 同旧 03-25 TorchTitan 公开 recipe 中的具体计算/通信分工 | 已检查 | 不另设家族、不遍历普通 PR |

## 3. 候选与判断

本表是当前补查差额。候选与[冻结原档](./_sources/LEGACY_ARCHIVE.md)按家族去重，不改动原档内容。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Voxtral TTS](https://mistral.ai/news/voxtral-tts/) | 2026-03-23 | 逐帧语义 AR、帧内连续 Flow 和因果波形解码分工；有限模型窗口不同于 API 分段服务。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 音频三层](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层) |
| [FIPO: Eliciting Deep Reasoning with Future-KL Influenced Policy Optimization](https://arxiv.org/html/2603.19835v1) | 2026-03-23 | 以实际采样后缀的 current/rollout log-ratio，经掩码、折扣与有界变换调节原 outcome 信用。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 — `TRAIN-GRPO`，[Ch33 序列 reward 到 token 信用](../../../../books/part-04-training-system/33-grpo.md#sequence-reward-怎样作用到-tokens) 已有后缀信号边界；本报告保留配方差异 |
| [Triquetra for LoRA](https://www.mindlab.im/updates/triquetra-for-loras-entangled-knobs-when-lora-rank-changes-how-should-learning-rate-move) | 2026-03-24 | 控制 rank 的缩放关系后，迁移同一 LR 的可行性和最终质量仍分别测量。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `TRAIN-LORA`，[Ch30 联合尺度和优化器条件](../../../../books/part-04-training-system/30-lora.md#学习率alpha-与初始化必须联合比较) |
| [MLPerf Inference v6.0：GPT-OSS 与 DeepSeek-R1 协议说明](https://mlcommons.org/2026/03/mlperf-inference-gpt-oss/) | 2026-03-24 | 准确性与性能分用不同工作负载，引入两种范围有限的合规桥接。2 + 2 + 2 = 6 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM`，[Ch66 不同负载与不同证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmarkevaluation-与-testing-不是同一个层次)，已独立回读 |
| [FlashInfer v0.6.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7) | 2026-03-25 | 主机启用 PDL 不足以保证 device 端依赖已编译；发布带回退后收窄到受影响的构建分支。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 精确发行的构建/正确性更正，不把 macro 当通用性能机制 |
| [METR：Anthropic 内部监测的外部试点](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/) | 2026-03-26 | 高访问独立检查发现历史系统中监测覆盖存在需要单独核验的缺口，不能把接入等同于有效覆盖。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 仅采用防御和历史范围；首发未公开足以支撑新的通用性或当前系统结论的具体证据 |
| [Ray 2.54.1](https://github.com/ray-project/ray/releases/tag/ray-2.54.1) | 2026-03-26 | 调度循环内的挂起检测可阻塞自身观察对象；默认停用减少因探针而停，同时失去该探针的自动覆盖。2 + 2 + 2 = 6 | 深入完成 | 整合 — `PLATFORM-MONITORING`，[Ch67 监测反过来改变系统](../../../../books/part-06-ai-infrastructure/67-monitoring.md#monitoring-也会改变系统)，已独立回读 |
| [Transformers v5.4.0](https://github.com/huggingface/transformers/releases/tag/v5.4.0) | 2026-03-27 | 生成循环不再维护 `cache_position`；只有精确需要旧参数的远端模型在准备输入时临时生成。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 稳定版迁移及向后兼容的具体行为，不改变通用 KV 状态语义 |
| [SGLang v0.5.10rc0](https://github.com/sgl-project/sglang/releases/tag/v0.5.10rc0) | 2026-03-28 | Piecewise CUDA Graph 由选择启用改为默认尝试，实际仍由配置资格和本轮形状决定。2 + 2 + 1 = 5 | 深入完成 | 已有覆盖 — `INFER-SGLANG`，[Ch51 release 的三种 ownership](../../../../books/part-05-inference-system/51-sglang.md#一个-release-可能同时改变三种不同-ownership) |

## 4. 证据与知识整合

### [Voxtral TTS](https://mistral.ai/news/voxtral-tts/)

Architecture 与 Streaming：以 Ministral 系列 decoder 按时间产生逐帧语义 token，Flow Matching head 再细化声学 latent，因果 codec 解码。外层步数、帧内求值、波形提交和 API 拼接要分别计时；官方标注的有限本地生成窗口与 API 的 interleaving 是不同制品承诺。九种语言上的厂商两两人评比较指定商用基线、音色条件及每对三位标注者，未作同模型的三个模块消融；未披露所有计时硬件、网络和 concurrency，model latency 不代用户首包或 SLA。Ch24 的音频三层和连续 TTS 已解释局部生成与实际波形提交，不为收取一个模型名称再写。

### [FIPO: Eliciting Deep Reasoning with Future-KL Influenced Policy Optimization](https://arxiv.org/html/2603.19835v1)

旧档的 03-20 是原线索，未入原 45 个评分行；七份日报未见此精确身份。v1 提交晚于周四截点，公告下界是 03-23 00:00 UTC；同身份的 `arxiv.content`／`findable` DOI `registered=03-23T02:00:25Z` 提供上界，两端均为 BJT 03-23（[原字段与计算](../2026-W12/_sources/WEEKLY_SCAN.md#定点日期与相邻事件)）。这是 arXiv 公告日，不把登记时间称为实发或更早渠道的排除证明。[v2 说明](https://arxiv.org/abs/2603.19835v2)只声明替换官方链接，定点比对的 horizon 反侧仍在；不作为新机制重评，v3 提交在本窗外。

v1 §§3.1–3.3、4、7、附录 D.4/F：以已采样的同一 suffix 的 current/old log-ratio，掩码、指数衰减后转为截断的正权重，乘回 group relative advantage；终局 verifier 继续提供正负方向。该可带符号读数不是标准非负 KL，更不是对 token 的反事实因果归因。32B 的 DAPO-17K 对照采用匹配最大输出长度但不同 mini-batch 和更新次数；AIME 使用每题 32 次生成，平均改善与可解覆盖改善不同，不是 32 次重新训练。7B 的最佳衰减长度随 AIME 切片变化；32B 小 batch 的失败试次、不同训练轨迹长度/完整 token 费用阻止把全部差额归给重权，亦不认证长思考必然更准。Ch33 已用 PRL 分支解释后缀 log-ratio 如何调节局部信用而不创造正确性标签；FIPO 改成 rollout 参照、折扣后乘性有界，而非固定 reference 加性扣分；有限实证不新增通用因果规则，不再写一份配方。

### [Triquetra for LoRA](https://www.mindlab.im/updates/triquetra-for-loras-entangled-knobs-when-lora-rank-changes-how-should-learning-rate-move)

首发文章的 Analytic Proxy、AG News 及 MATH 两个实验段：比较固定 `alpha/r`、固定 `alpha`、`alpha ∝ sqrt(r)`。DistilBERT/AG News 的最佳区位于搜索内部，固定 alpha 较平；Qwen3-4B-Instruct 的 MATH 设定（r=2/8/32/128）多数有效点挤在低 LR 搜索边缘，两种规则可能选择同一 LR 却产生不同高 rank 质量。代理解释的是更新尺度，不证明完整优化动力学、最佳 LR 或任意任务的排序；窄网格、未见跨种子不确定性及训练费用也限制比较。Ch30 已把初始化、rank、有效 multiplier、LR 和 optimizer 一起识别，且保留任务反退和局部近似边界；本来源只增加一个受限迁移验证，不写通用超参定律。

### [MLPerf Inference v6.0：GPT-OSS 与 DeepSeek-R1 协议说明](https://mlcommons.org/2026/03/mlperf-inference-gpt-oss/)

任务组 03-24 官方文本的 Accuracy / Performance / Compliance 段是本次事件；[suite 官方索引](https://docs.mlcommons.org/inference/index_gh/)的 v6.0 提交截止在 02-13，故不能把文章日当作规则首次提出或采用日；04-01 的结果不移入本窗。GPT-OSS 以高推理投入组合题测准确性、低推理投入摘要测吞吐／时延；[TEST07](https://github.com/mlcommons/inference/tree/master/compliance/TEST07)让采用性能设置的实现接受 GPQA 子集质量检查，[TEST09](https://github.com/mlcommons/inference/tree/master/compliance/TEST09)比较性能集的平均生成长度与 reference。前者不覆盖完整准确性集合，后者是算量/输出形状代理而非质量函数。不同任务与投入的结果不能拼成同一质量—性能点，若要该结论仍须在目标请求人口上联合测量。

DeepSeek-R1 Interactive 是同说明下的另一场景：沿用已有评价数据，收紧交互时延目标，限定官方 MTP head 和被允许的推测解码合同，不能将该场景效果归于 GPT-OSS 的拆分负载，或从规范推测特定提交已经达标。Ch66 在 Benchmark/Evaluation/Testing 交界，实际写入双人口与两个有限合规桥接的边界，保留不具联合保证；非写入者回读正文、邻接与 Review note。

### [FlashInfer v0.6.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7)

0.6.7 release 清单和 [#2780 的精确 patch](https://github.com/flashinfer-ai/flashinfer/pull/2780.patch) 共同说明：先加两套 GDC 编译开关（#2716），因另一架构的 AOT 编译失败而撤回（#2737），后在有影响的 CUTLASS GEMM 构建支恢复 SM100-family GDC。主机端请求 PDL 只表示可能重叠发射，device 端等待与依赖发射指令还要在所选构建中存在；如果编译时退成无操作，则整链数据依赖不能靠一个主机标志成立。不把该诊断外推到所有设备、CUTLASS 版本、预编译 wheel 或所有 GEMM，不以 patch 叙述冒充实测。报告只采用发布与修正边界；内存安全类修复不展开触发或复现。

### [METR：Anthropic 内部监测的外部试点](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/)

官方告示显示 03-26，URL 里的 03-25 不是公开日期。外部研究者在约三周内有条件接触部分当时的内部系统；可正面支持的只是这种检查找到了监测覆盖方面的具体缺口、作者称部分已修复，以及私有完整报告未公开。定量覆盖、部署总体的漏检率、补丁效果和当前系统状态没有可独立复算原件。May 添加的结果不视为三月首发已含；不收或转述具体规避、复现方法、私有轨迹或策略。Ch67 已分独立观察路径、触发与实际送达、响应权限，本次是独立检查的有界历史例子，不以披露口径新写监测保证。

### [Ray 2.54.1](https://github.com/ray-project/ray/releases/tag/ray-2.54.1)

原 release `03-25T23:37:39Z` 转北京时间 03-26。[#61895 维护者说明](https://github.com/ray-project/ray/pull/61895)和[改动及测试](https://github.com/ray-project/ray/pull/61895/files)：同步 State API 查询位于调度循环，可能阻塞轮转；本补丁从默认配置移除该检测器，测试仍显式注册它，并未删除所有配置下的检测或交付新的非阻塞实现。失去默认信号后，“没有告警”不能解读成没有挂起。没有维护者可外推跑分或本次复现；预算受限的异步、隔离、鲜度与交叉核对是设计推断，不是版本声明。Ch67 实际写入阻塞的因果反向路径及停用后观测资格，保留简单低成本同步采样分支；非写入者回读正文、邻接与 Review note。

### [Transformers v5.4.0](https://github.com/huggingface/transformers/releases/tag/v5.4.0)

[第 #44816 项迁移](https://github.com/huggingface/transformers/pull/44816)及 [v5.4.0 精确 generation 源码](https://github.com/huggingface/transformers/blob/v5.4.0/src/transformers/generation/utils.py) 的 `prepare_inputs_for_generation`：不再把该字段作为 `model_kwargs` 中跨 step 持有的 generation 状态；仅对 remote code 且 `forward` 声明该参数的模型，用已有 cache 长度及本次有效输入位置即时构造并告警。旧 W10 的 v5.3.0 是切片输入合约，不是此桥接收窄的完成时点。模型覆写、导出路径、未来版删除和不同 cache 不能据此自动保证；记录稳定版迁移，不把库级兼容桥接变成一般序列位置原语。

### [SGLang v0.5.10rc0](https://github.com/sgl-project/sglang/releases/tag/v0.5.10rc0)

Release 的 #16331 与 exact RC 的 [ServerArgs](https://github.com/sgl-project/sglang/blob/v0.5.10rc0/python/sglang/srt/server_args.py) 和 [ModelRunner](https://github.com/sgl-project/sglang/blob/v0.5.10rc0/python/sglang/srt/model_executor/model_runner.py) 表明默认尝试不等于强制：当时自动退出条件包括 device/feature 不满足、例如 speculative decoding 或 DP attention；未初始化 runner 或本次 batch 不在 `can_run` 范围时仍走原路径。不要用后来放宽 guard 的提交倒证 RC 已支持。RC 未给固定模型、负载、shape/generation 组合在所有后端的同等性能对照；Ch51 已分段 capture/replay 与 eager fallback、shape/cache 成本及独立 EP/PD 责任。只保留 RC 实际接口事件，不重复入书。

## 5. 缺口与下一步

本窗无可执行的普通待办。以下为本窗终态保留项，不用于正面证据、Books、无遗漏断言或质量保证，符合各项重开条件才定点补查：

- [七份 Daily §5](./_sources/DAILY_REUSE.md)的具名首公开和切片限制仍按原停点；Google Publications、Meta Research、Seed Blog 返回差额、MiMo Blog 与 MiniMax Agent Tech 历史段只在获得对应当日历史目录、可靠原始元数据或同材料官方公开证据时重开，不把现行空目录/提交库存视为零。
- Ai2 Papers 的当窗连续主题切片未恢复，待有可达官方日序索引或明确的相关漏项原件再查；03-24 MolmoWeb 与 03-27 MolmoBot 更新只消除这两个具体身份未知，不证明 Papers 整体完整。
- 腾讯混元、Physical Intelligence、Reflection Newsroom 及既有明确拒绝的 HF／OpenReview／OpenAlex 路径维持停止，不重新访问、替代或转交。旧 [ClawKeeper](./_sources/LEGACY_ARCHIVE.md)仍缺允许使用的精确正文，不使用标题或索引推机制；只待授权变化或获得合法原始材料，不改变既有未评分、未采用边界。
- [Sommelier（2603.25750）和 SEAR（2603.26728）](../2026-W12/_sources/WEEKLY_SCAN.md#定点日期与相邻事件) 的公告下界同为 03-23 BJT，但各自登记上界分别到 03-30 与 03-31，跨过本窗；没有可定位到本窗的日批次或较早独立作者公开原件。只在取得对应公告或具名当期首次正文时重开，不猜其周级归属，也不恢复旧宽搜索。
- 窗外仅定位，不扩本周：MolmoBot 03-11 主家族、04-01 MLPerf 结果、04-06 SGLang 稳定版与后到兼容、Prime Intellect 03-30 Browserbase 均不是本窗新评分行。旧 03-29 候选及 vLLM 实验路径仍在原档日期，不搬到 03-28。

## 6. 复核

复核者：`/root`（非本报告研究作者）；Ch66、Ch67 实际写入由非写入者 `/root/w13_recover` 回读正文、相邻论证和 Review notes。

结论：通过

独立核七份日报复用、45 行旧档冻结、29 个周频、实际触发和九个新增家族。区分 MLPerf 的 03-24 公开规则说明、早先提交截止和后续结果，确认合规子集与长度代理不代表联合质量—性能。核 Ray 默认检测器阻塞调度及停用后失去信号、FlashInfer 构建回滚/受限恢复、Transformers 精确 tag 的远端桥接与 SGLang RC 资格回退。核 FIPO 精确 v1 的后缀信用和同日归属，及 Voxtral 帧内/帧间界、LoRA 搜索网格边界；安全评估仅作受限的防御证据。对照已验同稿、领域排除和窗外事件，旧日期不动；机械检查不替代语义验收。
