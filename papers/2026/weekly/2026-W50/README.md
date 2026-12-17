# Weekly Research — 2026-W50

**规范：** V3
**窗口：** 2026-12-06 ～ 2026-12-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-13T10:57:00+08:00

## 1. 结论

七份日窗均已验收，连续覆盖 12-06～12-12。各日报 §3 共 572 条记录行；其中 512 行指向 arXiv 原件，按基础编号归为 510 个家族。另 60 行包含机构和工程复合记录，不能直接加成全周家族数。周频另收 9 个不与日报重复的材料家族：3 项作者研究/设计说明，2 项 SandAI 独立项目材料，4 项其他工程发行。仅 Atlas 的已知视角锚帧改变了 Ch25 的长期设计说明；其余为既有原则的受限验证或确版实现，不重写书稿。

本周三个设计问题能连起来看：**不用同一硬件重放，什么必须不变？缓存保住了，为什么请求还会等待？模型尚在工作，谁有权认定执行继续或完成？** 第一问要区分算术、设备拓扑及实际的数据身份；第二问要分清逻辑容量、物理回收与实时调度；第三问要分清证据、时间预算、授权与已生效的外部动作。它们都不能从单一结果或标签反推整个过程。

## 2. 来源覆盖

日频复用：[12-07](../../12/07/README.md)、[12-08](../../12/08/README.md)、[12-09](../../12/09/README.md)、[12-10](../../12/10/README.md)、[12-11](../../12/11/README.md)、[12-12](../../12/12/README.md)、[12-13](../../12/13/README.md)。日报日期与事件日相差一个自然日，周号使用周日 ISO W50，实际窗为上周日到本周六；不按 ISO 星期边界挪动事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日日报中的 Research/RSS、正式 API 和 Codex 发行。 | 已检查 | Astra 官方发行及 CLI 的目录能力为不同事件，不重复计模型。 |
| SRC-ANTHROPIC | 日报中 Research、App/Platform 文档及版本化 Claude Code。 | 已检查 | 同一状态度量说明仅一次，RSS 时间差异见 12-13 日报 §5。 |
| SRC-GOOGLE-AI | DeepMind/Google Blog、具名论文／API 和各日归属，复用日频证据。 | 受阻 | Research/Pubs 日级编年不完整。 |
| SRC-META-AI | 复用 FAIR、公开模型与项目具名原件。 | 受阻 | FAIR 同期论文目录未完整可枚举。 |
| SRC-QWEN | 七日官方模型与 Qwen Code 工件；同一版本的 CLI/Desktop/SDK 不多计。 | 受阻 | 研究目录动态空响应不等于无发布。 |
| SRC-DEEPSEEK | 日报官网、API、Harness alpha/RC 版本及实际关联差额。 | 受阻 | 月份级具名历史报告不由目录更新定首公开；保留原日缺口。 |
| SRC-MOONSHOT | 各日报的 Blog、Kimi Code 和确切分发差额。 | 已检查 | pre-release 不当稳定版或 CDN 证据。 |
| SRC-TENCENT-HUNYUAN | 继承持续暂停，不开正式或替代入口。 | 受阻 | 解除授权后才补实际周窗缺口，不记零。 |
| SRC-ZAI | 复用研究、GLM 及具名文档/项目入口。 | 已检查 | 地区与商业供应信息不推作模型机制。 |
| SRC-BYTEDANCE-SEED | 日报研究/API、论文与具名工程发行。 | 受阻 | 12-13 CN 论文分页响应缺实体验证；保留原日缺件。 |
| SRC-BAIDU-ERNIE | 复用技术博客与确版工程入口。 | 已检查 | 不重开既有型号或当新首公开。 |
| SRC-XIAOMI-MIMO | 复用研究卡、MiMo Code 发行及实际具名稿。 | 受阻 | 出版编年缺页，不能保证未显示原件不存在。 |
| SRC-MINIMAX | 复用研究、技术博客、Code 与原始工程记录。 | 已检查 | 模型、训练及系统配方按同源与确版处理。 |
| SRC-ARXIV | 复用日限定分类、同主题 New/Cross/Replacement 与已审确版；周首及周尾无例行公告。 | 受阻 | 具名首公开与精确版缺件仍按原日报 §5，不扩扫宽技术统计。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 日期列首项已到 12-03 Crash Dynamics，再到 12-02。 | 已检查 | 无窗内技术发布。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 首 10 卡与[最新研究](https://allenai.org/research) 12-10→12-03；核 Olmo 预告、SPECTER3 与 Vernier。 | 受阻 | 新闻已筛；精选论文卡无日级全目录，不推未列论文为零。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 12-03→09-22，[Blog](https://bfl.ai/blog) 另核 12-09 FLUX 3.1 Video 与 12-10 mimic 收购。 | 已检查 | 产品入口与收购未新增可审系统机制。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 最新 10-13 API→04-16 π0.7；[Research](https://www.pi.website/research) 7 个精选条目。 | 受阻 | 精选目录无日期，暂缺可按周回放的论文目录。 |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog) 12-08 Atlas 技术报告→11-12 产品→11-05，核同家族确版。 | 已检查 | 1 项；不重计早期产品。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 最新 07-26 合作公告，主页技术更新补检。 | 已检查 | 无窗内可审相关发布。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 12-08 Beam 2→11-30；[Newsroom](https://reflection.ai/newsroom) 12-09/07→12-02。 | 已检查 | 1 项；签署和成员身份不作技术证据。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 及主页；已到 03-10 机构发布。 | 已检查 | 无窗内相关技术发布。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 到 11-13；[News](https://thinkingmachines.ai/news/) 12-11 Inkling 2 Mini Base、12-09 Tinker Serving Beta→11-24。 | 已检查 | 基座 checkpoint 和托管接口未单独新增长效机制或可信对照，不把目标可用率当成实测。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 12-07 Prime Edge→12-01；核网络/服务边界。 | 已检查 | 1 项。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 12-11→12-03；另核公开 ALE-Bench 与 ShinkaEvolve 版本。 | 已检查 | 窗内合作不入选；仓库活动更新时间非新版本证明。 |
| SRC-RECURSIVE | [Updates](https://www.recursive.com/updates) 首个 Flint 条目 10 月、下项 06-11。 | 已检查 | Flint 列表与详情的日期差异均在窗外。 |
| SRC-MIND-LAB | 注册页重定向后查[论文](https://www.mindlab.im/publications) 7 项至 10-16、[Updates](https://www.mindlab.im/updates) 11-26→11-05。 | 已检查 | 无窗内相关技术发布。 |
| SRC-SAND-AI | [Org](https://github.com/SandAI-org) 活跃项目首 10 到 12-03；MAGI-1 无窗内发行；核 MagiAttention 发行及 MagiCompiler 主分支。 | 已检查 | 2 项；技术文档与发布版不能互证。 |
| SRC-EVERMIND | [主页](https://evermind.ai/) 两个既有论文、[Blog](https://evermind.ai/blogs) 12-10 产品对比卡及 11-19 边界。 | 已检查 | 应用/横评卡不提供新研究机制。 |
| SRC-METR | [Research](https://metr.org/) 11-20→08-26、Updates 11-24→11-09、Notes 12-11→12-05。 | 已检查 | 12-11 Notes 属探索性评价片段，观察人群、对手及设置共同变化，不升级为独立鲁棒性证据。 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) 到 v2.15.0 10-29。 | 已检查 | REST 限额，正式发布 HTML 含日期并越过当地窗前界。 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases) 到 core_v0.20.1 11-20。 | 已检查 | 本次为相关 release 切片，不是逐 commit。 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) v0.20.3 12-11→v0.20.2 11-29。 | 已检查 | 单独处理部署确版，不把累计机制都算本周首次公开。 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) v0.10.0 12-03。 | 已检查 | 窗前，未转扫日常提交。 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases) v0.35.0 12-08→v0.34.0 11-17。 | 已检查 | 1 个确版家族；只采用已核查语义。 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) v1.0.0 12-05。 | 已检查 | 本周窗口不含 12-05，不重计。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 到 v3.9.0 10-28。 | 已检查 | kernel language，不混推理服务器。 |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases) 12-07～12-12 各 RC 与 v0.7.7 稳定版→12-04 v0.7.6.post1。 | 已检查 | 同一接口族只列一次，非最终 RC 支持不等稳定版。 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) core v2.32.7-1 11-24、nccl4py-v0.7.0 12-03；分支列不只看 Latest。 | 已检查 | 无窗内相关 release。 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases) v5.27.0 12-08、v5.27.1 12-11→v5.26.0 12-04。 | 已检查 | 两处不同正确性边界，不重引 W49 recurrent rollback。 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) v0.22.0-rc1 12-10→rc0 11-28；逐条对已筛技术项。 | 已检查 | 两版说明均列 #6006/#6323/#6386/#6411/#6221/#6174，不能当作 rc1 新机制。 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) ray-2.61.0 12-05、维护线 2.57.2 11-25。 | 已检查 | 无窗内相关 release。 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 最近规范 2026-07-28（发布 07-29）。 | 已检查 | 无窗内新发布规范。 |
| SRC-OPENREVIEW | 复用日报定位，[NeurIPS 2026 日期](https://neurips.cc/Conferences/2026/Dates)、[正式卷](https://proceedings.neurips.cc/)和[12-08 奖项](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)定点核具名原件与公开归属。 | 受阻 | 2026 正式卷未取得，venue 页仅壳/API 403，不能以会议日替代论文公开；其中 `2606.04834v2` 已由 12-09 日报处置。 |
| SRC-LLAMA-CPP | 复用 12-12／13 日报 §2 具名发行与正式版本核对。 | 已检查 | 未发生需再扫的周级新触发，不做全量 release/PR 遍历。 |
| SRC-DEEPGEMM | 由 vLLM 新发行的[确版 CMake pin](https://github.com/vllm-project/vllm/blob/v0.35.0/cmake/external_projects/deepgemm.cmake)触发；官方 [Releases](https://github.com/deepseek-ai/DeepGEMM/releases)首屏至窗前，核 upstream [#451](https://github.com/deepseek-ai/DeepGEMM/pull/451)与 fork。 | 已检查 | 旧修复进入下游发行，不另计上游本周首发。 |

## 3. 候选与判断

下表只列经周频新发现、适用本窗的家族。发行列用正式发行事件归属，不把同一变更的 PR 首公开改成 tag 的公开日。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Atlas 技术报告 v1](https://arxiv.org/html/2612.12474v1) | 2026-12-08 | 已知相机轨迹时以预生锚帧改变长序列的依赖图；2 + 2 + 3 = 7 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#空间时间与历史怎样共同构成可推进状态) |
| [Pretraining Beam 2](https://reflection.ai/blog/pretraining-beam2) | 2026-12-08 | 固定目标字节但更换条件前缀时，跨模型相对读数可反转；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分合法合同变化与-scorer-实现错误) |
| [Prime Edge](https://www.primeintellect.ai/blog/prime-edge) | 2026-12-07 | 传输层用肯定未派达的信号限制一次换线，避免静默重做；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md#重试与幂等性) |
| [MagiAttention v1.1.9](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.9) | 2026-12-09 | 显式有效前缀及前后向共享可见性，限定了打包稀疏算子的正确性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#路由改变前先区分可见边与读取偏好) |
| [MagiCompiler 权重卸载](https://github.com/SandAI-org/MagiCompiler/blob/6804d5a4f08b85862930288f30f4bd1d184a7813/docs/magi_offload_blog.md) | 2026-12-11 | 把同物理链路的 collective/拷贝冲突编进驻留和 staging 规划；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)，新增的是受限合编译实现 |
| [DeepSpeed v0.20.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.3) | 2026-12-11 | 序列并行身份与参数分片分开；已恢复的 rank-local 权重不能被共享路径再覆写；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#checkpoint-不只是-save_checkpoint-成功) |
| [vLLM v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) | 2026-12-08 | 递推边界的请求私有保留与可复用索引发布解耦；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面) 和 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态) |
| [FlashInfer v0.7.7rc2／v0.7.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.7) | 2026-12-07 | 把批组成不变量扩到特定低比特 KV 数值类与图回放接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先声明数值参考合法输出与可重放要求) |
| [Transformers v5.27.0／v5.27.1](https://github.com/huggingface/transformers/releases/tag/v5.27.0) | 2026-12-08 | 后端不能表达额外可见性时显式拒绝，能表达还需传递实际边界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#flashattention-优化的是执行不是模型语义) 与 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |

## 4. 证据与知识整合

### [Atlas 技术报告 v1](https://arxiv.org/html/2612.12474v1)

[作者 12-08 技术报告](https://worldlabs.ai/blog/atlas-paper)与 v1 同一材料；不是 11-12 的产品发布。§3.1／图 4、§5／图 9 与附录 A.5 的表 A4–A5 分别交代视角级自回归、固定视角轨迹和固定顺序的上下文对照。顺序滑窗容易实现，但驱逐会丢失早期参照，且剩余缓存可能仍依赖被驱逐的上下文。已知所有目标相机位姿时，先生成共享锚帧并保留 KV，再让每个片段只依赖输入、共享锚点及本片段历史；改变的是片段间依赖，不是让片段内部不再自回归。作者在给定输入的轨道重建对照支持受限长路径一致性，不能外推到交互、动力学、线上延迟或真实物理状态。将共享前缀、预先等待与共模错误写入 Ch25 的已知／未知输入差别，保留在线滑窗及真实反馈的选择。

### [Pretraining Beam 2](https://reflection.ai/blog/pretraining-beam2)

12-08 官方原文的 Formatting bias／图 5：作者对同一 300 个私有代码文件的目标字节计分，路径、仓库标记与邻近文件排除在损失外，仍作为模型可读条件。原始单文件与格式化设置下部分点排名反向；有邻近文件的设置还改变了可用信息，不能独归序列化。每字节归一有助于跨 tokenizer 比较分母，不能替代冻结输入、评分掩码和数据身份。图 4 残差与训练重叠相符但未单独识别因果；恢复出的 base 不与原生 base 自动等价。本条采用对照协议，不采用综合能力、普遍算力倍率或上线结论；Ch66 已区分固定输出重评分与更换条件后重跑。

### [Prime Edge](https://www.primeintellect.ai/blog/prime-edge)

官方原文的 Redundancy and at-most-once failure attribution：共享的出站反向连接让出口不必依赖单一 socket owner，代价是预建连接、健康维护及独立路由判定。只在 fabric 能明确标记请求尚未到达集群内部 gateway 时，才允许一次暖备链路重试；没有收到 token 或回执不是这份未派达证明。到达 gateway 后，含中途 Prefill 的失败，不由传输层重放。这个限定正是 Ch62 的未派达、结果未知与局部交付分路；作者系统说明不证明通用 exactly-once、会话无缝或生产 SLO。

### [MagiAttention v1.1.9](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.9)

正式发行的 New Features 与 [#394](https://github.com/SandAI-org/MagiAttention/pull/394)、[#405](https://github.com/SandAI-org/MagiAttention/pull/405)把每条变长序列的 key pool、Top-k 选择和稀疏读取/训练分开。传实际有效前缀长度可避免再扫掩码，但调用者必须保证范围；前后向允许不同遍历，仍须表达同一逻辑掩码。另见 [#376](https://github.com/SandAI-org/MagiAttention/pull/376) 的两 CTA deallocation barrier 回归：恢复分配器不能清掉对端已经到达的同步状态。检查限该发行链接、直接改动和受支持后端，不声称任意 shape、旧后端、选择质量或端到端速度。Ch14 已分开选择有效域与按它执行，不再复制实现细节。

### [MagiCompiler 权重卸载](https://github.com/SandAI-org/MagiCompiler/blob/6804d5a4f08b85862930288f30f4bd1d184a7813/docs/magi_offload_blog.md)

[#142](https://github.com/SandAI-org/MagiCompiler/pull/142) 的公开提议在 12-09；12-11 的[文档提交](https://github.com/SandAI-org/MagiCompiler/commit/6804d5a4f08b85862930288f30f4bd1d184a7813)与[AOT 首个真实调用的重绑提交](https://github.com/SandAI-org/MagiCompiler/commit/253c669ead8d72ae760f438641fa6ca5556a2052)进入主分支，不是稳定版。纯 PCIe 且计算占主导时，规划器可以把 collective 占用区间从 H2D 可用窗口划掉，再决定有限常驻权重、最晚启动和在途 staging；若共享链路却是传输主导，作者另用并发分支，NVLink 与 PCIe 分离也不照搬排除区间。落位仍需物化，回收仍受设备事件约束。权重预算不等于总显存；所测 BF16 视频模型的局部 trace 与同图 ablation 不代表所有请求/互联或线上 SLO。Ch54 已把截止、物理竞争、临时驻留和真实消费者完成分开，本文保留具体的联合规划案例。

### [DeepSpeed v0.20.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.3)

发行说明及 [#9178](https://github.com/deepspeedai/DeepSpeed/pull/9178) 把 Ulysses-SP 暴露的进程组与真实 TP 权重分片分开：只在旧元数据符合保护条件时以 TP=1 解释，真实缺失的 TP shard 仍失败；ZeRO 1/2 native 恢复需要重绑优化器分片视图。[#9265](https://github.com/deepspeedai/DeepSpeed/pull/9265)在成立的 native AutoEP 非分片冻结专家路径防止 rank 0 共享碎片覆盖已恢复的本地专家。这两部分各自有作者回归，不认证 ZeRO 3、通用改分片、不同 offload 或任意拓扑恢复。Ch41 已要求内容、分片身份、运行态与恢复后轨迹联合验收；此处只补确版反例，不改恢复合同。

### [vLLM v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)

最终 [#67053 路径](https://github.com/vllm-project/vllm/pull/67053)及[确版 cache manager](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/v1/core/single_type_kv_cache_manager.py#L2571)：sparse/align 模式可在当前请求私有地多保留最近一次 Decode 跨过的边界；finish 或 preemption 时只在完整键已可计算且语义位置一致时，将该本地块放入索引。不继承 PR 早期“每步密集发布”的设计，不由本地发布推出 connector offload，MTP 远尾边界也可能尚无键。[#66938](https://github.com/vllm-project/vllm/pull/66938)补足 mid-block prefill：私有恢复块可作暂存，非整块终点的值不得登记成整块；独立 partial checkpoint 仍可用真实位置建立键。两项在 11 月公开合入、v0.34.0 确版未含，对本窗是发行差额而非发明日。缓存驻留与真实重用要分测，作者局部减少 forward 不是端到端吞吐保证；Ch50/45 已分状态身份、发布资格和恢复，以确版证据留在周报。

### [FlashInfer v0.7.7rc2／v0.7.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.7)

[低比特改动 #9290](https://github.com/flashinfer-ai/flashinfer/pull/9290)叠加 [#9747](https://github.com/flashinfer-ai/flashinfer/pull/9747) 已有的 BF16 分页 Graph 入口，[12-07 rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.7rc2)加入受支持的低比特类，12-10 稳定包承载同一增量。在支持形状下固定归约与低比特数值类：同类输入的字节、scale 与布局必须一致，FP8／NVFP4 不是与 BF16 跨类型逐位相同。分页 Graph 回放需要固定内核模式、缓冲容量和类型；其动态页与长度由调用方在重放前按受支持路径更新，不推广到 ragged graph 或任意掩码。作者测试支持受测内核，不签模型级一致性、跨设备等价或加速。Ch49 的先定参考和回放条件已经承载此判断。后续 rc 不另记同一能力或当稳定包。

### [Transformers v5.27.0／v5.27.1](https://github.com/huggingface/transformers/releases/tag/v5.27.0)

12-08 v5.27.0 [#51564](https://github.com/huggingface/transformers/pull/51564)在受影响路径无法表达额外 mask 时拒绝，而非运行看似可用但丢失 overlay 的后端；已有语义等价的快速路径不在该拒绝内。12-11 [v5.27.1](https://github.com/huggingface/transformers/releases/tag/v5.27.1) 的 [#51756](https://github.com/huggingface/transformers/pull/51756)将 packed position 边界真正传进相应 mask builders，不是“开启位置编码即可隔离”；小模型 packed/standalone 回归不认证所有布局和模型。选择核前必须验证实际可见集合，拒绝不支持设置或回到能表达的实现。Ch14 与 Ch27 已建立两层边界；此处是发布版证据，不重计 W49 的 recurrent rollback。

### 日报复用：算术一致、拓扑一致和执行证据不是一回事

12-07 的 [Rank-Provenance Gap](https://arxiv.org/html/2612.06664v1)把进程可启动与计划 rank 映射分开；12-08 的 [SamePath](https://arxiv.org/html/2612.11575v1)是在逻辑算术保持一致时才允许设备摆放有差异，[Collective Trace](https://arxiv.org/html/2612.11497v1)提醒相同操作尺寸和序列还不足以识别数据与进度；12-09 的 [Certunda](https://arxiv.org/html/2612.12468v1)选择另一条路，用正确舍入的认证约束输出，不是复刻同一并行执行。固定位置和顺序较容易调试，迁移时则应说明具体承诺的是哪一种一致性，并对所放松的约束另验。现有落点 Ch36/49 已从对应日报落实，不按周重写；不从低层数字签实际硬件等价。

### 日报复用：缓存的存在不能给服务就绪签字

12-07 的 [Replay Trace](https://arxiv.org/html/2612.07778v1)说明仅凭前缀共享图缺并发准入和命中分母。12-08 的 [SALT](https://arxiv.org/html/2612.11196v1)把新会话首轮拒绝和已经建立的续轮承诺分开。12-10 的 [UnifiedKV](https://arxiv.org/html/2612.15197v1#S4)在计算仍拆分的前提下用具备连接条件的余量承接容量，不推出共享所有链路或推理相位。12-11 的 [ServiceDebt](https://arxiv.org/html/2612.15521v1#S3)及 [KVCC](https://arxiv.org/html/2612.16243v1#S3)又把真实等待与策略发布、读写和物理回收顺序分开。若只是单请求复用且无资源竞争，简单缓存成立；承诺并发尾延迟时，必须单列容量、预留、在途与实际送达时钟。保留日报已写 Ch45/55/56，不把不同 workload 的数字拼成普遍收益。

### 日报复用：运行状态、授权和外部结果仍需分开

12-06 的 [Qwen Code](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5)处理接收确认与恢复：能以同一执行身份补记录，不代表没有执行过。12-09 的[异步工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools)要识别真正的 pending 工具与作用域；12-11 的 [ASSAY](https://arxiv.org/html/2612.17171v1)再用同一可重放执行前缀分对照，防止看到轨迹转好就宣称干预有效。12-12 [Astra](https://openai.com/index/introducing-gpt-6-3-astra/)的推理截止仍只是一个发布合同，外部回执、恢复所有权和授权不因时间额度改变。不是产品谱系或相互替代关系；短同步任务仍可只用简单状态，遇重试、取消或跨执行者交接，必须先问哪种状态属于谁、以何证据提交。沿原日 Ch78/81/84 处置，不从新产品重新写同一条机制。

## 5. 缺口与下一步

本窗终态保留项（不支持确定候选、正面技术证据、Books 或无遗漏断言）：

- 七份日报的来源与具名材料缺口仍以其 §5 为准，包含 12-12 的 ProvDOM 精确旧稿、12-13 的 Seed 中文分页实体和 SLI 日界差异。只在对应确版、按日目录或明确 CMS 时间语义可查时重开具名项。混元来源按用户要求暂停，不以其他入口替代。
- Ai2／Physical Intelligence 的精选列表只支持当前可见切片，不能证明该周没有未列研究。取得可按日期复查的历史列表，或给出与本窗有关的作者确版后，才打开该来源对应切片。
- NeurIPS 2026 的英文会议日程与获奖公告只能证明会议/奖项；当期 proceedings 没有取到可读正式卷，OpenReview 组页和 notes 访问也不足以证实正文发布批次。取得有日期与版本身份的原始出版列表、具名 camera-ready 或同版作者原件时，仅补差额。

跨日／跨周去重：`2612.08575`、`2612.13120` 的首次公开和重要修订仍各归原日报，同一基础编号只计一族；`2606.04834v2` 获奖不再计分；Astra、Gemini Transcribe、Claude 状态 SLI 的已验收日级归属不因本周复用改写。Atlas 11 月的产品、KServe rc0 的累计条目、DeepGEMM 旧上游修复和较早公开的 vLLM PR 均不另立本窗首发。周频材料均有唯一周报处置，不补造 Daily、不挪既有日期。除上述外部限制，没有本窗待筛候选或待写书稿。

## 6. 复核

复核者：`/root/w50_reuse`（非作者独立复核）；`/root/w50_org`、`/root/w50_infra` 分别提供独立分片的原始来源与停止依据。

结论：通过

独立复核核对了 7/7 份日窗与两个重复 arXiv 家族、14 个复用日频／29 个周频／3 个触发来源记录、9/9 个新增家族日期、证据、评分范围和 Books 判断，以及 Ch25 实际写入及 Ch24／26 的交接。分层抽检包括 KServe 两版累计说明、Thinking Machines 两项、FLUX 产品页及 DeepGEMM 下游依赖；确认未把发布日期等同于首次机制披露，不宣称全站重抓或实验复现。V3 结构、42 项报告窗口测试、19 项 arXiv 日期工具测试及本次文件空白检查通过；机械校验不替代本节的证据复核。
