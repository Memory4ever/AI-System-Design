# Weekly Research — 2026-W12

**规范：** V3
**窗口：** 2026-03-15 ～ 2026-03-21
**窗口说明：** 用户授权恢复缺周并仅补遗漏。按当前周日～周六 BJT 窗补新；[旧档](./_sources/LEGACY_ARCHIVE.md) 2026-03-16～2026-03-22 的身份、日期、评分和有效证据逐字保留，不移期、不重评。原件来自 Git `20407589620098ebaf209b5737a0510084907a63` 同路径，blob `ac9f2ba919e0bc6259a43d110a44beab9cd4fed7`；旧 Gate 不是本轮验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:58:13+08:00

## 1. 结论

本周补回两条机制边界。METR 用同一批 Agent 尝试换拟合曲线，发现 50% 与 80% 成功率阈值对应的时长可以反向变化；给定曲线的重采样区间不替代拟合敏感性。EverMind 的 MSA 将文档局部位置、路由索引和本次请求生成位置分开；更大的可寻址文档库不等于请求读过等量上下文。这两条分别已写进 Ch66 和 Ch22，并经非写入者回读，未采用标题规模、普适性能或能力数字。

发布方面，vLLM 增加可选的 CPU KV 写入准入，和已入缓存的淘汰是两件事；verl 把部分 rollout 的恢复和工具调用解耦，但不发外部副作用完成保证；Megatron 的补丁修复了非均匀 PP 静默漏层，不能仅用作业正常结束验收结构。

[七份已验日报](./_sources/DAILY_REUSE.md)覆盖七个自然日，292 是原候选表行数（未去重，非周级新增量）；旧档 49 个评分行冻结。本轮差额 12 个家族：6 项深入、6 项标准；2 项整合、4 项具体已有覆盖、6 项仅报告。未跑 GPU、生产部署或性能复现；§5 的外部保留不支持无遗漏。

## 2. 来源覆盖

日频沿用[七份日报及实际原记录](./_sources/DAILY_REUSE.md)，不重新扫描；新增查[周频入口、实际停点及具名日期](./_sources/WEEKLY_SCAN.md)。腾讯混元、Physical Intelligence、Reflection Newsroom 和已经明确拒绝的 OpenReview/HF 请求全程不触达、重试、绕行或委派。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily Research 和 RSS；复用 SAST 与 mini/nano 原事件 | 已检查 | 限已核日期/RSS 段，不由机构全史外推 |
| SRC-ANTHROPIC | 七份原 Research 与有日期子页，复用使用研究和 Monitor | 受阻 | 部分日级历史段不完整，见已验 Daily §5 |
| SRC-GOOGLE-AI | 日级 Blog/DeepMind/Pubs 有限历史，保留认知 taxonomy 中独立事件差额 | 受阻 | Pubs 主题日期切片和已列具名正文日期边界 |
| SRC-META-AI | 七份 Research、Blog、可见 Publication 与精确原稿 | 受阻 | 机构日期化历史目录未恢复；当前倒序不稳定 |
| SRC-QWEN | 七份原 API/旧站/原技术卡；复用 Max Preview、HopChain | 已检查 | 只实际可见目录与原件 |
| SRC-DEEPSEEK | 七份原 Research 数组和 Blog；已核主题段跨窗 | 已检查 | 不由当前 Research 表外推其他入口 |
| SRC-MOONSHOT | Kimi 原中英目录、官方 GitHub 或具名论文；Attention Residuals 不重评 | 已检查 | 只复用已核负载和原记录，不扩历史站点 |
| SRC-TENCENT-HUNYUAN | 仅引七份日报已有本地证据及旧停止，未发新请求 | 受阻 | 不以单语子页代全历史 |
| SRC-ZAI | 原 Research、配置及 release note 有限表；GLM-5-Turbo 原处置复用 | 已检查 | 仅实际记录段 |
| SRC-BYTEDANCE-SEED | 七份实际 Paper/Blog 或原字段，FlexTrain／MixedDimKV 归属继承 | 受阻 | Blog 缺历史差额；目录字段不同于正文发布 |
| SRC-BAIDU-ERNIE | 七份原技术 Blog 有限断面，复用模型原日判断 | 已检查 | 未用 GitHub 或旧目录缺项证明全史无遗漏 |
| SRC-XIAOMI-MIMO | 七份 Paper 目录与实际 Pro/Omni 原件，03-18 有日级字段 | 受阻 | Blog 的日期化历史切片不全 |
| SRC-MINIMAX | 七份官方 EN/CN Blog 包括 03-18 M2.7；Agent Tech 原可读片段 | 受阻 | Agent Tech 的本窗历史切片 |
| SRC-ARXIV | 七份主题/日期证据及原处置；只定点核 Sommelier/SEAR/FIPO、MSA 后补身份 | 受阻 | 日级异常公告、具名较早正文与外部证据限制不解除 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-23→03-16/17→03-11；Small 4 与 Leanstral 入选 | 已检查 | 有界厂商目录；Forge、合作不具新增机制证据 |
| SRC-AI2 | [Latest 28–36](https://allenai.org/research?o=27) 03-24→03-18→03-11；Papers 定点核同名原稿 | 已检查 | 接受 MolmoPoint 发布，不把目录当完整历史论文表 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22→03-03，Blog 公开首屏只到 06-03 | 受阻 | Research 技术栏跨窗；必要 Blog 旧页还需可读日期切片 |
| SRC-PHYSICAL-INTELLIGENCE | 既有访问停止，未触达 | 受阻 | 需正常公开入口或用户提供原件 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 04-14→03-03；News 切片跨窗 | 已检查 | 限可见栏目，不推内部研发 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项跨窗 | 已检查 | 限公共目录 |
| SRC-REFLECTION-AI | [独立 Blog](https://reflection.ai/blog) 相邻可见段跨窗；Newsroom 不触达 | 受阻 | Blog 不能证明 Newsroom 本窗覆盖 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 03-10 启动说明；03-16 构建时间非新文 | 已检查 | 限公开更新 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 项跨窗，机构 News 补 03-19 Mantic | 已检查 | 不以客户或政策宣传作性能证据 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-30→03-16→02-10；仅取 03-16 合作中的 sandbox 负载对照 | 已检查 | 异平台 SMT 配置不对称，内存负载代理不等生产运行 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 03-23→03-19→03-13；银行访谈无可分离系统增量 | 已检查 | 不将行业适用性当模型效果 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 05-13/14 公告→06-11 首技术原文 | 已检查 | 仅公开栏目边界 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 03-24→03-16→02-28；MindClaw 用原 MetaClaw 和 MinT | 已检查 | 不把封装及未控制效果当独立新方法 |
| SRC-SAND-AI | [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) v1.1.0→v1.1.1，MAGI-1 历史正式发布未复验 | 受阻 | MagiAttention 已查；MAGI-1 同入口缓存缺段、不能记零 |
| SRC-EVERMIND | [作者 Blog](https://evermind.ai/blogs) 04-17→03-18→01-05；[软件第 3 页](https://github.com/EverMind-AI/EverOS/releases?page=3) 初始 06-06 | 已检查 | MSA 作者文与 03-19 Zenodo 同家族，非软件 release |
| SRC-METR | [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/) 和 [Updates](https://metr.org/blog/) 邻接；03-20 研究笔记入选 | 已检查 | 03-19 桌面推演不作实测 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases) v2.10.0→2.11.0，跨窗 | 已检查 | 不逐 nightlies |
| SRC-MEGATRON-LM | [第 2 页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) v0.16.0→0.16.1→0.17.0；入 03-21 补丁 release | 已检查 | 不由补丁保证所有 PP layout 或 checkpoint 内存 |
| SRC-DEEPSPEED | [第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 0.18.8→0.18.9 跨窗 | 已检查 | 不扫普通 PR |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases) v0.7.0→v0.7.1；核实际 release 与部分 rollout | 已检查 | 不推跨崩溃幂等或全部 backend 兼容 |
| SRC-VLLM | [第 3 页](https://github.com/vllm-project/vllm/releases?page=3) v0.17.1→v0.18.0→v0.18.1，核必要 tag 代码 | 已检查 | 旧 expert weight PR 不当新 KV release；保已知精度反侧 |
| SRC-SGLANG | [第 2 页](https://github.com/sgl-project/sglang/releases?page=2) v0.5.9→v0.5.10rc0，gateway 查到相邻页 | 已检查 | 消费依赖不等上游释放 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases) v3.6.0→v3.7.0 跨窗 | 已检查 | 仅编译语言，不含推理服务器 |
| SRC-FLASHINFER | [PyPI 历史](https://pypi.org/project/flashinfer-python/#history) 0.6.6 03-11→0.6.7 03-25 | 受阻 | 稳定线已查，GitHub 历史夜构切片未恢复 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 2.29.7-1→2.30.3-1 跨窗 | 已检查 | 仅正式 release |
| SRC-HF-TRANSFORMERS | [第 5 页](https://github.com/huggingface/transformers/releases?page=5) v5.3.0→[第 4 页](https://github.com/huggingface/transformers/releases?page=4) v5.4.0 | 已检查 | GitHub 已公开版本；非受限 HF 入口 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) v0.17.0→v0.18.0-rc0 跨窗 | 已检查 | v0.17.0 复用 W11，不改旧档 |
| SRC-RAY | [第 2 页](https://github.com/ray-project/ray/releases?page=2) v2.54.0→v2.54.1 跨窗 | 已检查 | 不由普通修复推版本 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2025-11-25→2026-07-28-RC 跨窗 | 已检查 | 正式协议，不扩 SDK 与草案 |
| SRC-KUBEFLOW | 旧档 Trainer v2.2 和 SDK 0.4.0 触发定点复用；旧 Distribution 03-22 归档不改 | 已检查 | 不是同窗整体 Kubeflow 扫描 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases) | 具名旧档 Dynamo 两事件复用，身份不重评 | 已检查 | 不沿 GTC 推测或全场扫描 |
| 表外：[NVIDIA](https://nvidianews.nvidia.com/news/nvidia-vera-rubin-platform) | Vera Rubin 与 DSX Air 复用；仅按 Prime Intellect 具名关联合核 03-16 NemoClaw／OpenShell 技术公告 | 已检查 | 不沿 GTC 推测、全场扫描或倒填较晚版本 |
| 表外：[Kubernetes SIG Apps Agent Sandbox](https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/) | 年度具名缺口；核 03-20 原博客及邻近 0.2.1→0.3.10，晚版不倒填 | 已检查 | 博客公开本身不是首次产品实现或性能验证 |

## 3. 候选与判断

只列本轮新增事件或差额家族。冻结的旧评分和旧措辞不改；日报有效处置也不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral Small 4](https://mistral.ai/news/mistral-small-4/) | 2026-03-16 | 同一多模态 MoE 版本把推理深度变成请求配置，使模式取舍不必全部通过不同 checkpoint 表达；2 + 2 + 1 = 5 | 标准完成 | 仅报告：公开接口与配置对照，不采新架构原理 |
| [Leanstral](https://mistral.ai/news/leanstral/) | 2026-03-16 | 用真实 formal repository 的 PR 级多个证据义务和 Lean 检查替代孤立题目的语言判分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#completion-proposal-与-admission-authority-必须分离)：候选提案、可执行验收与实际提交分责 |
| [Prime Intellect：Vera 上的 RL 沙箱负载](https://www.primeintellect.ai/blog/nvidia-collaboration) | 2026-03-16 | 分开瞬时 active VM 的内存压力、SMT 并发和名义可驻留 VM 数，使训练配套 CPU 比较按实际活跃负载验收；2 + 2 + 1 = 5 | 标准完成 | 仅报告：对照与内存代理限所披露设备，不推单位成本或线上端到端收益 |
| [NVIDIA OpenShell／NemoClaw](https://developer.nvidia.com/blog/run-autonomous-self-evolving-agents-more-safely-with-nvidia-openshell/) | 2026-03-16 | 安装组合和运行时分开；策略执行及模型目的地选择在 Agent 进程外，不把模型提示当防线；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖 — `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#agent-privacy-必须对整条-trajectory-记账)：可信侧按收件者和实际披露做独立准入 |
| [verl v0.7.1](https://github.com/verl-project/verl/releases/tag/v0.7.1) | 2026-03-16 | 异步中断后可恢复部分 rollout，工具调用与续采样分离，行为与后端版本须单验；2 + 2 + 2 = 6 | 深入完成 | 仅报告：固定版本接口，不能由 resume 推外部动作处理保证 |
| [MolmoPoint](https://allenai.org/blog/molmopoint) | 2026-03-18 | 由写坐标改为当前视觉特征的分级指针；用前次指点状态和停止类控制多点输出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示)：已有输入绑定和独立定位验收；多点细节留作版本证据 |
| [Memory Sparse Attention](https://evermind.ai/blogs/breaking-the-100m-token-limit-msa-architecture-achieves-efficient-end-to-end-long-term-memory-for-llms) | 2026-03-18 | 文档可独立预编码，路由与 Attention 位置分工，为超长地址库提供不同于全文统一位置的读取协议；2 + 2 + 2 = 6 | 深入完成 | 整合 — `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#multimodal-long-context-需要联合迁移数据与位置策略) 紧前的文档位置段及末注 |
| [Mantic / Thinking Machines：概率预测后训练](https://thinkingmachines.ai/news/training-llms-to-predict-world-events/) | 2026-03-19 | 在固定研究输入下，用有界概率评分训练预测器而保另一评价评分，使概率输出、优化目标、研究上下文及组合预算分账；2 + 2 + 1 = 5 | 标准完成 | 仅报告：单组任务和研究工具下的观察，非独立时间外验证 |
| [METR：Time Horizon 拟合敏感性](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/) | 2026-03-20 | 同一批尝试换拟合即可使不同阈值反向位移，重采样、选择曲线和任务时长代理错误必须分开；2 + 2 + 3 = 7 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) 新段与末注 |
| [Kubernetes Agent Sandbox](https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/) | 2026-03-20 | 在 CRD 设计中将稳定工作区标识、空闲缩容和待分配的预热供给分离；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#workspace-是长期行动的隔离单元)：workspace 寿命、执行代际、容量与进入资格分开 |
| [Megatron Core v0.16.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.16.1) | 2026-03-21 | Mamba 非均匀 PP 不能用均分层数替代实际布局，修复静默漏层而非仅新版本；2 + 2 + 1 = 5 | 深入完成 | 仅报告：指定代码/模型路径纠错与回归边界 |
| [vLLM v0.18.0](https://github.com/vllm-project/vllm/releases/tag/v0.18.0) | 2026-03-21 | CPU KV offload 写入门按观察复用统计过滤，再交既有淘汰管理；同时保留特定精度已知反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：可选发行路径和具体组合已知问题，不把配置策略写成普适调度 |

## 4. 证据与知识整合

### [Mistral Small 4](https://mistral.ai/news/mistral-small-4/)

读 03-16 发布 “Key architectural details / Why / Reasoning on demand” 与[官方 Changelog](https://docs.mistral.ai/resources/changelogs)的 `mistral-small-2603`。厂商披露 119B、128 experts/每 token 4 active、256k 文本与图像输入，公开 `reasoning_effort` 的低等待与高推理选择；详情页与博客的 active 参数口径有差异，本报告不合一。作者在不同延迟/吞吐调优条件下各给一项比较，未提供足以消除长度、batch、并发、precision、质量预算和硬件混杂的统一配置，不能合并成一个部署倍率。保留选择面，不从公告推新 router/训练配方或输出协议保证。

### [Leanstral](https://mistral.ai/news/leanstral/)

读 03-16 发布的 Lean 4、FLTEval 和成本图。并行生成由 Lean 检查，评估看 FLT 仓库 PR 中的多条全证明及概念定义，不以数学短题代仓库工作。pass@k、工具/harness、模型身份及 API 成本不是同一费用口径，厂商结果限 FLT。Lean 检查通过只支持具体形式陈述与信任前提，不能给规格忠实或真实软件上线签字；公告承诺的后续技术报告不倒填该模型训练机制。Ch81 的输出提案、有限形式/执行判据和最终提交职责已承载采用点。

### [Prime Intellect：Vera 上的 RL 沙箱负载](https://www.primeintellect.ai/blog/nvidia-collaboration)

读 “Sandboxes on NVIDIA Vera CPUs” 的启动敏感、SMT 比较和 dynamic-load 图／工具指向。作者描述 1–2 vCPU 的短突发单线程环境与 snapshot 启动，实验分 Vera 内开关 SMT 的 throughput、Vera 对 AWS Zen 5（后者仅物理核）和并行内存负载代理；三者不能用同一提升数字表示。压力模型只能提示活跃 VM 数与内存延迟应单测，未给完整请求分布、可比 backend / 内存组合、冷启动分位或 RL 进度的全链开销，不采宣称的成本节省。合作的未来设备与集成不作已投入生产。

### [NVIDIA OpenShell／NemoClaw](https://developer.nvidia.com/blog/run-autonomous-self-evolving-agents-more-safely-with-nvidia-openshell/)

以 03-16 [NemoClaw 公告](https://nvidianews.nvidia.com/news/nvidia-announces-nemoclaw)辨发布身份，以同日技术文 “How NVIDIA built OpenShell” 与 Figure 1 审防御性分工。NemoClaw 是打包入口，OpenShell 的外置控制才是发布命题：sandbox、外置 policy 和隐私路由各有控制面，Agent 只能提出修改，批准及模型目的地由外部策略决定。厂商公开的是架构和设计意图，不是所有通道受控、运行中策略变更立即生效、任意配置零披露或硬隔离的证明，也不把之后的正式 release、prover 等特性倒填。Ch72 已具体要求看可信侧、授权、收件者和实际外送，Ch84 的 workspace 只消费这些策略；本轮不改书或列操作步骤。

### [verl v0.7.1](https://github.com/verl-project/verl/releases/tag/v0.7.1)

固定正式 release 的 Model/Rollout/Checkpoint/Trainer Highlights，并核 [#5487 原说明](https://api.github.com/repos/verl-project/verl/pulls/5487)：fully async / one-step-off 的部分 rollout 支持 abort 后自动续采，工具调用从部分 rollout 解耦，作者还标出 trainer validate 当时未就绪。R3 router replay、独立 vLLM model runner（CUDA IPC refit）、Checkpoint Engine 和后端版本同属这一发布生态，不能相互担保；已有 Ch33 明确记录 behavior policy 的模型/路由等身份。release 不证明中断前工具动作已提交、热更时跨版本继续等价、任意 backend 幂等，未发现适当当窗全链故障对照。边界留周报。

### [MolmoPoint](https://allenai.org/blog/molmopoint)

作者 03-18 “From writing coordinates” 公布 PATCH → SUBPATCH → LOCATION，选择绑定本图/帧的视觉 token 后再读低层特征并回映射坐标。前一 PATCH 通过相对位置影响下一选择；no-more-points 可以结束列表。同期博客给的每点 8→3 是编码 token 数，不包括额外 key cache、路由/约束开销，不能换算 E2E；训练数据亦改变。较晚[精确报告](https://arxiv.org/html/2603.28069v1) §3.3–3.4、4.2、5.6 Table 9 单独 corroborate：去停止类会使其轻量消融的过度计数上升，去排序在图像 PointBench 有改善而视频退步。博客 Vid-4B、较晚报告 Vid-8B 的标示不合，本报告不合并两版结果或推真实动作正确。Ch23 已以 PaDT 具体承载当前图像指针身份、映射和独立几何验收；多点停止是此版本的具体实现与限定实验，不改通用主线。

### [Memory Sparse Attention](https://evermind.ai/blogs/breaking-the-100m-token-limit-msa-architecture-achieves-efficient-end-to-end-long-term-memory-for-llms)

03-18 作者技术介绍及 [03-19 Zenodo 精确正文](https://zenodo.org/records/19103670)为一族。已下载并验 MD5，读 §3.1、§3.2.2 的局部 / global RoPE，§3.4 的离线独立编码、在线路由与生成，§4.1 QA/NIAH 对照及 §7 强跨文档依赖限制。训时位置策略和推理时离线位置/候选组装各有身份：先用文档路由键选候选，再载入被选文档的压缩 K/V；这不表示当前 Query 实际读取全部历史，跨文档交互仍可丢失。作者的 4B 骨干、选定 QA/NIAH、2×A800 专门实现及假定 pooling/头维的 BF16 容量估算不支持生产并发、任意上下文外推或成本保证；精度、batch/并发与 SLO 无同一可比协议。Ch22 实际新增一段局部位置与请求位置的分工和末注并已非写入者回读；不搬运 Ch45 的硬件驻留或 Ch77 的长期保留治理。

### [Mantic / Thinking Machines：概率预测后训练](https://thinkingmachines.ai/news/training-llms-to-predict-world-events/)

读作者 Datasets、Implementation、Results/Figures 6–9。两阶段架构已有先例；本次作者预先保存研究提示，只训练输出事件分布的 gpt-oss-120b 预测模型，以有界 Brier 型概率奖励训练而排行榜用重标 log score。两条训练支路从同一底座出发，但有无研究上下文和分布工具共同变化，不能把差异单独归因于数据、工具或某一 scorer。训练约万道 2024-08 到 2025-12 已解决题，测试是未见题 Q2 2025 而不是整个训练时段以后的留出；五样本组合是同榜上的选择，未披独立组合验证及硬件/运行成本。同题证据只支持在该域/条件下分别验研究输入、概率评分和组合，不采用通用预测力结论。

### [METR：Time Horizon 拟合敏感性](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/)

读本次 Research Note 的 Refresher、Alternative success-rate curves、LOFO、Private vs Public、Noise in task lengths。二元尝试在约 230 任务、约 80 个相近任务族；当时的基准 logistic 在 log human duration 上分别为模型拟合斜率，不是替代实验的共用斜率。人任务用时包括实测与估计。03-03 修正历史正则化已发生，03-20 增量是同一数据的曲线替代和横轴敏感性。任务族留一检验在此检验预测，不认证新任务群；靠近覆盖边界时短题失败可改变斜率和两个阈值的相对方向。任务分布导致的宽重采样 CI、拟合差和横轴估计误差分别呈现。Ch66 实际正文/相邻段及末注已由非写入者回读，未采用新的 model ranking、线程时间或特定模型外推。

### [Kubernetes Agent Sandbox](https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/)

原博客 “Introducing / Scaling agents with extensions” 描述稳定网络身份、生命周期缩到零、SandboxClaim/SandboxTemplate 和暖池供给。单实例已有工作区的可恢复状态和从池取一个新的就绪执行体不同；承诺的隔离强度取决于 runtime / storage / credential 设计，博客没有给全量压测和正式恢复/清理证明，不能采其 cold-start 或安全概括。[0.2.1 及后版](./_sources/WEEKLY_SCAN.md)表明不能将 4 月 TTL、volume template 和 adoption 修复倒填到文中。Ch84 已分开 workspace identity、generation/恢复与 warm pool proposal/admission，无新改书。

### [Megatron Core v0.16.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.16.1)

同 tag 发出原 UTC 03-20 21:24:09，BJT 03-21。[#3544](https://github.com/NVIDIA/Megatron-LM/pull/3544)之前已公开：默认均分逻辑在 Mamba 的不等 PP 上可漏层，作者给出 Nemotron3-nano-30B 52 层/8 GPU 非均匀布局验证；精确发行变更是纳入该改动，不能当成首次设计。release 另列 [#3628](https://api.github.com/repos/NVIDIA/Megatron-LM/pulls/3628) 持久 checkpoint worker 的显式 GC，不能证明长期内存上界或任何 checkpoint 都可靠。只有厂商/贡献者指定回归和版本身份，无独立吞吐、全 layout/模型兼容或故障注入证据。

### [vLLM v0.18.0](https://github.com/vllm-project/vllm/releases/tag/v0.18.0)

同 tag 发出原 UTC 03-20 21:31:36，BJT 03-21。核 Highlights/Known Issues 及 [tag 的 reuse manager](https://github.com/vllm-project/vllm/blob/v0.18.0/vllm/v1/kv_offload/reuse_manager.py)、[CPU spec](https://github.com/vllm-project/vllm/blob/v0.18.0/vllm/v1/kv_offload/cpu.py)：有界 LRU 表对 lookup 访问的 hash 计数而非只统计 hit；默认不启用，阈值至少 2 才先过滤 prepare_store，之后再由既有 LRU/ARC 管理块。统计受工作负载和追踪容量影响，不等历史证明未来复用；可能增加冷 miss/重算。已知 Qwen3.5 + B200 + FP8 KV 精度降低要单独验，不能把 release 的其他优化外推质量/时延。未运行该组合，未保留非必要的安全操作细节。

## 5. 缺口与下一步

本窗无尚可执行的普通待办；两处 Books 已实际写入并由非写入者回读。下列为本窗终态保留项，不用于正面证据、Books、无遗漏断言或安全保证，只在符合所列各项重开条件后定点处理。

- **明确停止**：腾讯混元、Physical Intelligence、Reflection Newsroom 需要可用的公开原件或授权且可读的目标日期存档；不能用另一入口、语言或他站作为已覆盖。Daily 已隔离的 OpenReview/HF 请求不重试；FlexTrain 仅在同身份公开原文与日期重新可用时复开有关判断。
- **机构历史切片**：BFL Blog 当前首屏未覆盖目标早期页，需公开可读的 03-15～21 对应日期切片才核同周 Blog；MAGI-1 需要该周可读 release 节点，不由现在空列或 cache miss 记零；FlashInfer 缺当窗历史 nightly 切片，PyPI 稳定线和 vLLM 的消费证据不替代。Daily 的 Google/Meta/Seed/MiMo/MiniMax 等实际历史、具名材料日期或中心结论限制逐一留在[七份日报 §5](./_sources/DAILY_REUSE.md)；不消耗为重新扫描或无遗漏结论。MixedDimKV 只接受能将确切同稿公开版本落在窗内的作者原件/Seed 发布字段。
- **相邻周**：FIPO arXiv 为 03-23 BJT，由 W13 处理；Sommelier/SEAR 的 [精确区间](./_sources/WEEKLY_SCAN.md#定点日期与相邻事件)均落在 W12 常规公告窗之后，仍没有能够定确后周单日的原公告；若取得较早作者原稿、正式公告再定点核，不以提交日期算 W12 候选。其它旧日期和可能窗外项只见[冻结稿](./_sources/LEGACY_ARCHIVE.md)，不阻塞本周。

## 6. 复核

复核者：`/root`（非本报告研究作者）；Ch66 与 Ch22 的实际正文、相邻段落和来源末注由非写入者 `/root/w12_recover` 回读。

结论：通过

独立复核七日复用、49 个冻结历史评分、29 个周频入口、具名触发与 12 个差额证据。对照 MSA 作者原文、精确 Zenodo 正文与后续 arXiv 的事件及位置规则；限定同批任务的 METR 曲线假设与 Mantic 训练条件，不使用跨模式效果外推。核模型与框架版本、Vera 的同设备控制和不同平台反侧、Kubernetes 工作区与预热实例的权限/状态分工、OpenShell 公开设计的防御性范围；核实际 CPU KV 写入准入与淘汰差异及 Megatron/verl 修正的适用条件。检查同稿、后续公告、经营合作和日期不闭的负样本，不因此开启历史日报全量重审。机械检查另行，不代替证据判断。
