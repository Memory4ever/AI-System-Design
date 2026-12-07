# Weekly Research — 2026-W04

**规范：** V3
**窗口：** 2026-01-18 ～ 2026-01-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:23:32+08:00

## 1. 结论

本周的共同问题是**谁能提交哪一种结果**。异步 rollout 只有在指定策略版本仍合格时才能消费轨迹；工具驱动推理可提早准备不依赖工具的前缀，却不能把推测状态当作最终输出；在评价系统里，拿到证据、用到证据和交付正确结果也须单独验证。这些是训练、运行时及评价的不同设计约束，不是一条相互替代的技术路线。

复用七份 Daily 的 334 个不同材料家族，原评分、日期、证据与 Books 处置不改。周级差额为 14 个家族（11 项深入、3 项标准审阅），落实 1 项 Books 整合、5 项已有覆盖、8 项仅报告。旧周报 23 个身份逐项保存在[旧档差额](./_sources/DAILY_REUSE.md#旧档的精确归档和-23-项差额)，没有沿用旧门禁、周窗或提交日。周级覆盖仍有下列具体保留；不声称全源或分类全集。

## 2. 来源覆盖

已验收日频的窗口、计数和具体复用条件见 [七日原件](./_sources/DAILY_REUSE.md#日报覆盖和身份归并)。周频以站内日期段和 release 首条原始发布时间停止；补查只在具名缺口。发布、普通提交、制品和论文首公开分开。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [01-19～25 Daily](./_sources/DAILY_REUSE.md#日报覆盖和身份归并) §2；01-23 20:00 BJT 的 [Codex agent loop](../../01/24/README.md#4-证据与知识整合) 复用。 | 受阻 | 原 Research 历史分页缺段，RSS 只支持既得片段。 |
| SRC-ANTHROPIC | 七日报 Research 原段；[Assistant Axis](https://www.anthropic.com/research/assistant-axis) 按原生字段 Jan20 BJT 恢复；constitution 与具名评价说明见 [01-22、23](./_sources/DAILY_REUSE.md#日报覆盖和身份归并)。 | 受阻 | 历史 Research 缺段；具名测试包警告的早期公开记录另见 §5。 |
| SRC-GOOGLE-AI | [01-24/25 §2](../../01/24/README.md#2-来源覆盖) 及其它 Daily；Google Blog 1 月九项、GIST 原文及旧论文对照，不复计同核心。 | 受阻 | DeepMind/Google Pubs 日级历史目录未恢复，不用作者 Blog 替代。 |
| SRC-META-AI | [七日报 §2](./_sources/DAILY_REUSE.md#日报覆盖和身份归并) 现存精选及定点查。 | 受阻 | 缺目标周有日期的 Research 列表。 |
| SRC-QWEN | 七日报 §2 与 [01-23/24 精确事件](../../01/24/README.md#5-缺口与下一步)；release／wheel 与技术正文分开。 | 受阻 | Blog 目标段、Qwen3-TTS 正文和 Qwen Thinking 事件日期未决。 |
| SRC-DEEPSEEK | 七日报 §2；复用 [01-24](../../01/24/README.md#2-来源覆盖) 原目录和窗口内可读片段。 | 受阻 | 官方研究历史段不是全量，缺具名 release 邻接列表。 |
| SRC-MOONSHOT | 七日报 §2；[01-25](../../01/25/README.md#2-来源覆盖) 已核近期 Kimi CLI 变更而非全 repo。 | 受阻 | 缺本周 Blog/模型官方历史段；K2.5 Jan27 不入窗。 |
| SRC-TENCENT-HUNYUAN | 仅复用七日报原可见范围与失败记录；遵从访问停止。 | 受阻 | 无本周历史原件；不新取所有入口或替代途径。 |
| SRC-ZAI | 七日报 §2，含 [01-23](../../01/23/README.md#2-来源覆盖) 已取的 02-02→01-19 release 切片及 Research 首屏。 | 受阻 | 未获得 Research「查看更多」目标内容；release 不作全文目录。 |
| SRC-BYTEDANCE-SEED | 七日报 §2；论文目录首屏和已做的局部核查。 | 受阻 | 目标日历史分页没有回包；不逐项扫全库。 |
| SRC-BAIDU-ERNIE | 七日报 §2；复用可核的技术日期段。 | 受阻 | 中文入口历史切片缺失，现存记录未覆盖全部目标日。 |
| SRC-XIAOMI-MIMO | 七日报 §2 的 Paper 列表和无日期 Blog。 | 受阻 | 需历史 Blog 日期或具名材料。 |
| SRC-MINIMAX | 七日报 §2 的主 Blog 与 Agent Tech Blog 已读页面。 | 受阻 | Agent 技术文章的目标周历史段未恢复。 |
| SRC-ARXIV | 七日报 §2 的同步假日、四类主线主题、有界副分类标题与版本停点；旧档具名差额[单独复算](./_sources/DAILY_REUSE.md#旧档的精确归档和-23-项差额)。 | 受阻 | 早提交/延迟发布、历史公告页及修订片段仍有具体缺项，见 §5；不扫描全分类库存。 |
| SRC-MISTRAL | [官方 News](https://mistral.ai/news/) 日期邻接 Jan27 Vibe→Jan21 vLLM 事故→Dec17 OCR3；Jan21 原文具名审阅。 | 已检查 | 无本周其它可见研究条目；不外推所有新闻。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 年级精选；复用本次相邻窗口的 [Latest 第 5 页 `?o=36`](https://allenai.org/research?o=36) HTTP 200 内嵌日期（16:16 BJT，Jan28 Theorizer→Jan27 Open Coding Agents / SERA）及[第 6 页 `?o=45`](https://allenai.org/research?o=45&tags=asta) Jan21 HiRO-ACE→Dec15 Bolmo，跨窗即停；HiRO-ACE 是暂缓的气候模拟应用。 | 已检查 | Latest 已跨窗；Papers 只给年级，未用它证明任意论文的日级归属。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 2026-03-03→2025-11-25；[Blog](https://bfl.ai/blog) 原内嵌最近旧卡 Jan15（`2026-01-15T15:00Z`）→Dec01。 | 已检查 | 本周可见原件无新技术发布。 |
| SRC-PHYSICAL-INTELLIGENCE | 延续会话平台停止，不访问官网、搜索或替代路径。 | 受阻 | 需要可用的目标周一手日期材料；没有声称零事件。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 研究卡 03-03→01-21 World API→11-12 Marble；News 栏 Feb18 后越入 2025。读 World API 原公告：旧 Marble 公开封装为异步资产服务，没有新的世界表示/状态机制或受控评价，不单列候选。 | 已检查 | 只核公开接口，不核未披露训练与模拟真实性。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07-26→2025-07-03→2024-09-04；没有当窗公开机制。 | 已检查 | 无；公告愿景不构成研究证据。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 相邻工程卡 2026-10-05→2025-08-09；Newsroom 维持平台停止，不访问。 | 受阻 | Blog 仅证可见段；Newsroom 需官方本周原件或可用的历史切片，不以 Blog 代为覆盖。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 官网上线说明为 2026-03-10，目标窗早于上线。 | 不适用 | 无；不外推团队个人的早期论文。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 相邻 May11→Oct27 2025；News 可见 2026-03→Dec12 2025 的切片检查至越窗。 | 已检查 | 无周内可见技术事件。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) Feb10 Lab→Jan01 RLM→Nov26 INTELLECT-3。 | 已检查 | 无周内技术卡。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) Feb16→Jan23 合作、Jan20 招聘指南、Jan19 RePo→Jan12；[团队项目](https://github.com/SakanaAI/repo) 指向 2025-12 arXiv 同机制／1B 权重。 | 已检查 | 合作和招聘不改变机制；RePo 本周博客同核心重述，不用最新 7B 反填本周。 |
| SRC-RECURSIVE | [主页](https://www.recursive.com/)→[Updates](https://recursive.com/updates) 可见最早作者研究 Jun11，公开上线报道在 May；非目标窗。 | 已检查 | 仅限该机构官方当前可见列表，不倒推团队个人记录。 |
| SRC-MIND-LAB | [Publications/Updates](https://www.mindlab.im/updates) Jan28→Jan24 Streaming Memory→Jan01；原始博客审阅。 | 已检查 | 只采实际评价，不采未测 Management 或全记忆系统保证。 |
| SRC-SAND-AI | [Org](https://github.com/SandAI-org) 定位 [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)（明确无条目）及 [MagiAttention page 1](https://github.com/SandAI-org/MagiAttention/releases?page=1)（10 项，Feb28 v1.1.0→Nov19 2025 v1.0.5 跨窗）。 | 已检查 | 不把 tag 或普通分支提交当已发布研究。 |
| SRC-EVERMIND | [团队 Blog](https://evermind.ai/blogs) 的 01-05 EverOS 原作者文章早于本周；[EverOS Releases page 3](https://github.com/EverMind-AI/EverOS/releases?page=3) 最早 Jun06 v1.0.0。 | 已检查 | 不把后续 EverCore／EverOS 更新归到当窗。 |
| SRC-METR | [Research](https://metr.org/research/) Jan29→Jan22 monitorability→Nov19；[Notes](https://metr.org/notes/) Jan29→Jan22 时间阈值澄清→Oct06；[Updates](https://metr.org/blog/) Feb17→Dec09。两份 Jan22 技术文区别处理。 | 已检查 | 只用防御评价与测量边界，不提取或复现对抗方法。 |
| SRC-PYTORCH | [Releases page 1](https://github.com/pytorch/pytorch/releases?page=1) 10 项，Mar24 2.11→Jan22 2.10→Nov13 2.9.1；2.10 正件。 | 已检查 | 不复现所有平台或 release 的全部 PR。 |
| SRC-MEGATRON-LM | [Core Releases page 2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 项，Feb07 0.15.3→Jan08 0.15.2。 | 已检查 | 本周无 Core 正式 release，不外推任意分支。 |
| SRC-DEEPSPEED | [Releases page 2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 项，Jan31 0.18.5→Jan08 0.18.4。 | 已检查 | 本窗无正式 release。 |
| SRC-VERL | [Releases page 1](https://github.com/verl-project/verl/releases?page=1) 10 项，Mar16 0.7.1→Jan05 0.7.0。 | 已检查 | 本窗无正式 release。 |
| SRC-VLLM | [Releases page 3](https://github.com/vllm-project/vllm/releases?page=3)/[4](https://github.com/vllm-project/vllm/releases?page=4) 各 10 项，Jan25 0.14.1→Jan20 0.14.0→Dec19 0.13.0；核 0.14.0 的具体变化。 | 已检查 | 0.14.1 发布 `01-24 20:29:27Z` 实为 Jan25 BJT；不从这版补本窗。 |
| SRC-SGLANG | [Releases page 2](https://github.com/sgl-project/sglang/releases?page=2)/[3](https://github.com/sgl-project/sglang/releases?page=3) 各 10 项，Feb24 0.5.9→Jan24 0.5.8→Jan09 gateway 0.3.1；区分 engine 与 gateway。 | 已检查 | 前置 diffusion/PP/EPD 文章不重计；镜像修复只采用公开缓解信息。 |
| SRC-TRITON-LANGUAGE | [Releases page 1](https://github.com/triton-lang/triton/releases?page=1) 8 项，May08 3.7.0→Jan22 3.6.0→Nov13 3.5.1，核 Gluon 接口。 | 已检查 | 不混推理服务器，不声称所有硬件 layout 互换。 |
| SRC-FLASHINFER | [0.6.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.1) Jan14→[0.6.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.2) Jan24 BJT→[0.6.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.3) Feb06 的稳定版切片；release page 3 只到 8 月夜构。 | 受阻 | 稳定版正件已处理；本周夜构完整日期段未得，不能以 8 月切片证明无其它正式机制事件。 |
| SRC-NCCL | [Releases page 2](https://github.com/NVIDIA/nccl/releases?page=2) 8 项，Feb03 2.29.3-1→Dec24 2.29.2-1。 | 已检查 | 无当周正式 release；不以普通 tag 代替。 |
| SRC-HF-TRANSFORMERS | [Releases page 5](https://github.com/huggingface/transformers/releases?page=5) 10 项，核实际发布时间非展示顺序；Jan26 5.0.0/rc3 都在窗后，Jan16 4.57.6 在窗前。 | 已检查 | 无当周 release；不复核旧 429 的 PR。 |
| SRC-KSERVE | [Releases page 2](https://github.com/kserve/kserve/releases?page=2) 10 项，Mar07 0.17.0-rc0→Nov03 0.16.0。 | 已检查 | 本周无正式 release。 |
| SRC-RAY | [Releases page 2](https://github.com/ray-project/ray/releases?page=2) 10 项，Feb19 2.54.0→Dec20 2.53.0。 | 已检查 | 本周无正式 release。 |
| SRC-MCP | [Specification Releases page 1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项，May29 2026-07-28-RC→Nov26 2025 spec；Codex 接入说明不是 MCP 协议修订。 | 已检查 | 不外推其它 SDK/草案仓。 |
| SRC-OPENREVIEW | 实际触发：[01-23 Daily 对 STEAD 的更早公开反证](../../01/23/README.md#5-缺口与下一步) 与 ICLR 2026 具名决定批次线索（[Author Guide](https://iclr.cc/Conferences/2026/AuthorGuide) 的 Jan22 与 [Call for Papers](https://iclr.cc/Conferences/2026/CallForPapers) 的 Jan25 只证排程口径不一致）。 | 受阻 | OpenReview 原受限端点不重试、不绕行。无可证本周正文新发布的具名批次，不以决定日期充当论文公开。 |
| 表外：[美团 LongCat](https://tech.meituan.com/2026/01/20/LongCat-Flash-Thinking-2601.html) | 只核旧档精确身份，[1 月官方 release/博客](./_sources/DAILY_REUSE.md#旧档的精确归档和-23-项差额) 与 arXiv DOI 证据；不扫描团队全站。 | 已检查 | 正文、模型 release 和宣传再发布不可换用。 |

其它按需入口本周无已知独立发布信号，仅在候选已明确需要的材料范围内读所链 release/PR；普通依赖名称不触发一遍上游版本普查。

## 3. 候选与判断

下表是周级差额，334 个复用家族详见 [Daily 归并](./_sources/DAILY_REUSE.md#日报覆盖和身份归并)。不把同一案件的目录卡、博客、制品或 PR 相加。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Assistant Axis](https://www.anthropic.com/research/assistant-axis) | 2026-01-20 | 以同一学习方向读出角色漂移并用受控干预压制其部分表现，限定从 probe 到因果证据的跨度；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，读出及局部干预与完整因果控制分责。 |
| [StaleFlow](https://arxiv.org/html/2601.12784v1) | 2026-01-21 | 用为轨迹分配的最旧容许策略版本约束预留、奖励回流和训练消费，允许重叠而不绕过 staleness 门；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，轨迹版本和 buffer 生命周期联合约束。 |
| [Sutradhara](https://arxiv.org/html/2601.12967v1) | 2026-01-21 | 把工具依赖和语义复用提示交给 engine，使部分 prefill 提前但仍由编排层管理续接／取消；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)，窄提示接口、续接和回收边界。 |
| [CooperBench](https://arxiv.org/html/2601.13295v1) | 2026-01-21 | 同仓协作评价的 textual merge conflict 与联合测试成功可背离，区分消息、验证和提交；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)，可验证承诺和共享状态提交。 |
| [RM-RF](https://arxiv.org/html/2601.13097v1) | 2026-01-21 | 以执行标签训练无执行的测试筛选器，并暴露跨语言/目标排名迁移的偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文本代理无提交执行正确性的资格。 |
| [Mistral：Debugging a memory leak in vLLM](https://mistral.ai/news/debugging-memory-leak-in-vllm/) | 2026-01-21 | 从 Python 堆视野漏掉的 host mapping 回到通信注册缓存和回收条件，改变故障归因；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55 Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机)，已独立读回。 |
| [vLLM 0.14.0](https://github.com/vllm-project/vllm/releases/tag/v0.14.0) | 2026-01-20 | 相容路径默认异步调度，并将支持覆盖到部分 speculative decode 和 structured outputs，不改变不相容组合的边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本默认与适配合同，不替代一般 continuous batching。 |
| [METR monitorability evaluations](https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/) | 2026-01-22 | 固定误报口径下联合报告任务表现与防御监测表现，避免用单一可检测率签安全结论；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限原型、观测面和样本，不批准真实防御有效性。 |
| [METR time horizon limitations](https://metr.org/notes/2026-01-22-time-horizon-limitations/) | 2026-01-22 | 纠正用同一稀疏 logistic fit 的多个成功率阈值当独立证据，并明确人类参考时长不是部署时钟；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限定原 benchmark 的估计与外推，不把具体独立性限制套到所有长程指标。 |
| [PyTorch 2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0) | 2026-01-22 | 引入 packed `varlen_attn` 的变长 attention 入口，同时移除 FlexAttention 的 Nested Jagged Tensor 支持；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本化执行接口迁移，不说明后端和输入自动等价。 |
| [Triton 3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0) | 2026-01-22 | Gluon 调整显式 warp specialization 接口；发版时需要按 API 重新验证 kernel 的 partition 参数；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体 DSL 迁移，不把初始多 CTA 支持当通用保证。 |
| [Mind Lab Streaming Memory Benchmark](https://www.mindlab.im/updates/streaming-memory-benchmark-diagnosing-memory-with-evidence-grounded-episodes) | 2026-01-24 | 把一份 episode 的形成、检索和应用分开评分，显示最终答题与真实证据复用可不一致；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#用干预矩阵定位写入检索与阅读失败)，层间失效需分开验。 |
| [SGLang 0.5.8](https://github.com/sgl-project/sglang/releases/tag/v0.5.8) | 2026-01-24 | P/D 场景增加 decode pipeline 的事件循环；需按阶段协调执行，而非混同旧单阶段 decode；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本能力与防御性镜像修补说明，未经本地运行不授可部署性。 |
| [FlashInfer 0.6.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.2) | 2026-01-24 | 精确版的融合 FP4 路径改为原地更新 residual，调用方必须按新别名／写入合同处理；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本化内核输入/后端正确性条件，不称 v0.6.1 或所有后端同能力。 |

## 4. 证据与知识整合

### [Assistant Axis](https://www.anthropic.com/research/assistant-axis)

取公告的角色表征映射、长对话投影和局部激活干预，以及旧档 §Full Source Review 的模型与对照限度。[原生发布日期](../../01/19/README.md#2-来源覆盖)明确 Jan20 BJT，不以网页展示 Jan19 重填。相关度方向能用于局部读出与干预，不证明唯一或跨语言、跨模型的完整人格控制，更不是代替外部行为评估或权限系统的做法。Ch5 已区分读出、干预和完整因果控制；不引入任何诱导方法、复现参数或效果保证。

### [StaleFlow](https://arxiv.org/html/2601.12784v1)

复用旧档 exact-v1 §§4.1–4.2、5 的轨迹版本、staleness buffer、TS/PS 生命周期及对照：系统为轨迹分配最旧容许策略版本以限制训练消费版本，partial rollout 后续片段可使用较新版本，该标签不必等于实际观察到的最旧生成版本。预留不等于奖励到达后的占槽，未完成占位的 buffer 可反压。v1 的受控比较为有限 Qwen、64/128 H20、指定步数与 rollout 比例；较宽版本滞后可恶化收敛。未证明故障恢复、命令恰好一次或通用的安全滞后。Ch33 的 `Reserve before generation` 至消费链已承载机制，后来的 PSRL 公布不倒算进 1 月。

### [Sutradhara](https://arxiv.org/html/2601.12967v1)

复用旧档 exact-v1 的工作流执行模型、API 与消融；依赖安全的前缀可与工具等待重叠，编排层传提示，engine 保留 KV/batch 所有权。两类合成企业 trace、vLLM 0.11.0、A100 80GB 和有限模型的 replay 不是实际工具副作用或跨节点编排的保证。Ch81 已把续接状态与取消/回收纳入原论证；普通浅工作流保留黑盒请求接口。

### [CooperBench](https://arxiv.org/html/2601.13295v1)

复用 v1 的任务对构造、Solo/Coop、通信消融和失败分类；侧重同一仓库不同功能 patch 从文本合并到双方测试的差别。通信减少一部分冲突并不证明端到端协作成功，结果绑定合成匹配的 652 对、12 仓库及选定工具权限；四 Agent 测试是更小子样本。Ch82 已用 base revision、可核提交与真实执行回执区分承诺和外部状态；不把该任务集当通用能力上限。

### [RM-RF](https://arxiv.org/html/2601.13097v1)

复用旧档 exact-v1 的三类真实执行训练标签、repository-disjoint validation 和按语言结果。文本代理用 correctness、coverage 与 mutation 改善量作训练目标；聚合模型排序与语言分项不等同，排除超时的语料也不代表生产任务。没有训练进 RL loop 的结果，不用代理替代单 testcase 的执行与验收；不重写已有 evaluator／执行职责链。

### [Mistral：Debugging a memory leak in vLLM](https://mistral.ai/news/debugging-memory-leak-in-vllm/)

原文的「GDB automation」「Identifying the role」「Solving」把宿主匿名映射地址与调用栈对上：UCX 的 registration cache 拦截进程内映射事件，普通堆工具不能把所有相关映射串起；宿主驻留增长不等于 GPU KV 泄漏。在此次 NIXL/UCX、整段预分配 KV 的路径中，不必逐小块跟踪注册，故作者验证了关闭通用 hook 的特例，并提出限制失效队列积压的替代方案；通用通信路径仍可能需要注册复用的收益。原文称所测无性能退化但未给足多负载可比条件，不借用成生产吞吐或普遍修复。实际已写入并独立读回 [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) 的是注册及其退役状态与逻辑 KV 槽位回收分责；不改变在途 RDMA 槽位回收的 ACK 义务。原文确认 progress 已调用，但为何没及时排空待退役队列仍未闭合。

### [vLLM 0.14.0](https://github.com/vllm-project/vllm/releases/tag/v0.14.0)

正式发布 `01-20 09:20:31Z`；Highlights/Engine Core 与 [#27614](https://github.com/vllm-project/vllm/pull/27614) 证明调度器可以在 GPU 执行同时做部分主控侧工作，现由可配置路径转为相容设置默认；[spec decode](https://github.com/vllm-project/vllm/pull/31998) 与 [structured outputs](https://github.com/vllm-project/vllm/pull/29821) 的支持声明属于指定版本组合。并不让实验性 Model Runner V2 变成默认，也不保证每个分布式 backend、取消语义或基准结果。Hybrid allocator 与 connector 是别的更具体变化；#30166 页面本次未取到正文，不借用它断言状态兼容。

### [METR monitorability evaluations](https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/)

公开页日期及 Research 卡均为 Jan22，URL 中的 Jan19 不是发布时间。只核方法的监测指标与 Limitations：以指定正常 population 校准 false-positive rate，分开评价监听器是否检测到行为和原主任务是否成功；观测不足与能力不足会混杂，有限任务环境和现有行为诱导不能外推真实 adversarial robustness。未采集、引用或讨论可操作的绕过过程，也不以局部防御评价给出生产防御保证。

### [METR time horizon limitations](https://metr.org/notes/2026-01-22-time-horizon-limitations/)

作者澄清里的 20/50/80% 阈值来自同一两参数 logistic success curve，数据量不支持各自独立拟合；更高阈值还对标签错误率、任务分层及尾部样本数量敏感。人类参照时长不同于工具执行时长、更不同于收益；自足任务也不代表协作项目。本文修正解释条件，不否认作者在已覆盖 benchmark 中的观察，更不从 01-29 的 TH1.1 更新回填此次说明。

### [PyTorch 2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0)

正式发布 `01-21 17:05:16Z`。原 Highlights 的 varlen 支持与 Backwards Incompatible Changes 的 [FlexAttention NJT 移除](https://github.com/pytorch/pytorch/pull/161734) 属于不同入口：packed variable length 的调度意义不保证可直接传原 Nested Tensor 或原 mask。版本备注另称 `torch.compile` 尊重 deterministic mode，不证明任意第三方 kernel、设备与版本的位级稳定。未运行迁移、未验证 wheel/backend matrix 或训练速度。

### [Triton 3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0)

正式发布 `01-21 23:27:22Z`。Gluon & Layout Improvements 里的 [#8527](https://github.com/triton-lang/triton/pull/8527) 说明调用方现在以数组分别传入各 partition 的函数及参数，MLIR 聚合参数后由 `WarpSpecializeOp` 的规范化去重；该 PR 已于 2025-10-24 合并，本周事件是出现在 3.6.0 正式版，不倒写开发日期。初始 multi-CTA、device-side TMA 和布局是相邻功能，不保证所有组合、GPU 或原调用兼容；未运行迁移及基准。

### [Mind Lab Streaming Memory Benchmark](https://www.mindlab.im/updates/streaming-memory-benchmark-diagnosing-memory-with-evidence-grounded-episodes)

§1–2 把 LoCoMo／PersonaMem 转成 evidence-grounded streaming episodes，按形成、检索和应用分别测；Comparative 使用同一 Gemini-3-flash 作骨干与 evaluator、每个数据源 50 个 episode。答对但证据未取回，或取回证据仍答错，都说明最终 QA 不能单独定位失效；变换过的两份数据和这种 evaluator 不能支持一般因果结论。Management 明确未测；延迟/成本数字不外推。Ch77 的固定 reader 干预矩阵进一步区分这些环节，已有同一判断，不新增段落。

### [SGLang 0.5.8](https://github.com/sgl-project/sglang/releases/tag/v0.5.8)

正式发布 `01-23 22:09:28Z`。原变更 [#14945](https://github.com/sgl-project/sglang/pull/14945) 从 2025-12 已公开开发，作者说明此版引入 P/D 的 decode pipeline-parallel scheduler／事件循环，准确性和基准栏目未给可用数字，故只采用正式版的兼容边界；Jan15 的旧 chunked pipeline 方法、Jan16 diffusion 和 Jan12 EPD 博客不是本周首创。`Security` 所列修补 [#17439](https://github.com/sgl-project/sglang/pull/17439) 只记版本有依赖修复，不讨论漏洞复现；本任务没有核实际镜像内安装状态，不给出部署安全保证。不要把此版依赖的 FlashInfer 0.6.1 与下项 0.6.2 合并。

### [FlashInfer 0.6.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.2)

正式发布是 `01-23 21:48Z`，北京时间 Jan24。精确 release 中 [#2385](https://github.com/flashinfer-ai/flashinfer/pull/2385) 更改 `add_rmsnorm_fp4quant` 的输出／别名合同：加法结果写回 `residual`，再做 normalization/FP4 量化；不能假定旧调用保留原 residual，PR 的覆盖不等独立 kernel 验收。ragged KV/cuDNN（#2352）与 GDN decode（#2370）是另两个版内后端事项，不为上述 FP4 合同提供证据。未独立跑 kernel 或验证训练对照、生产 SLO、不同显卡并发。

## 5. 缺口与下一步

以下为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。按每项所列条件定点重开。

- 每日站点历史缺段和 arXiv 具名日期/主张保留按各日报 §5 收束：等待相应机构的带原始日期列表、原发布快照或确切标题链接；不把当前首屏和空响应当零事件。前述受限网站、端点不重试、不换工具恢复。旧稿在默认窗外的 arXiv 公告仅保路由，不回写日期或删除既有书稿。
- 定点外部例：VibeTensor `2601.16238v1` 作者仓库可读，但当前 README 不给当时公开日；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2601.16238) `registered=2026-01-26T02:25:21Z` 上界仍跨周。Qwen3-TTS 论文的原技术正文何时已公开与 Jan22 wheel 分开；Qwen Thinking 各原字段冲突未改变；Anthropic 技术评价的工作样本警告 commit 不等历史可见发布。只收相应具名历史正文原件、公告或可核存档，不能采为正面 Evidence/Books。日期保留中的早提交候选按 [01-23](../../01/23/README.md#5-缺口与下一步) 复用 exact-v1 和已知上界，不将里面含潜在安全信号的材料作为操作证据或指南。
- FlashInfer 夜构、Reflection Newsroom 及 Physical Intelligence 未获得的本周历史切片，只接受对应官方日期段或具名原证；OpenReview 只接受可核同期具名批次原件。没有这些材料也不把隔离结果改为 Coverage 通过。
- 本次普通可执行待办为 0；上述外部保留项不进入候选或 Books，亦不支持全源通过、无遗漏、性能或安全保证，需对应原件或反证才定点重开。

## 6. 复核

复核者：`/root`（非本周报告作者）；Ch55 实际整合另由 `/root/w04_recover` 作为非书稿作者复核。

结论：通过

非作者 `/root` 读回本周终稿、实际来源停止点、假期日期边界、14 个拟入选家族和 Books 处置。必要原件包含 StaleFlow v1 §§4.1/4.2/5、Sutradhara v1 §§4/5 的合成回放与预录工具输出、CooperBench v1 §§2/5 和 Appendix 的人写功能配对、RM-RF v1 §§III-A/V 与 Table IV 的运行代理定义及语言分项、两份 METR 01-22 正件的评价／外推界。采用范围不包含操纵或绕过方法。初期校准与终稿排除样本分别覆盖：World Labs API 的旧 Marble 封装、Sakana RePo 同核心更早、SGLang EPD 早于本窗，以及 Daily 已审的 GIST 和 Constitution。复核纠正了周末 arXiv 公告下界和 StaleFlow 版本标签措辞，未逐读未返回的历史页、整类论文库存、附件或普通变更。

Ch55 写后复核由报告作者（非书稿作者）逐段核对实际正文和唯一 Review Note，确认原 Handoff ACK→注册退役→Transfer Cost 的论证顺序、未解释的进度路径及单一区域适用边界，没有把配置、性能或显存数值当通用结论。七份 Daily 各自的 §6 保留原独立记录，不冒充本周终稿复核。`validate_research.py --report papers/2026/weekly/2026-W04/README.md` 检查 V3 格式、一致性和目录链接；周报文件的 whitespace 和 Ch55 实际差额另查，均不代替语义验收。未对附件、基准和实现做本机复现。
