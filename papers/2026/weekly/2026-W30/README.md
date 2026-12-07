# Weekly Research — 2026-W30

**规范：** V3
**窗口：** 2026-07-19 ～ 2026-07-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:36:06+08:00

按周日 07-26 所属 ISO 周编号，以北京时间周日到周六归档。复用 07-20～26 七份已验 Daily 的完整自然日补窗；原小时窗、候选归属与有效证据不迁移。[冻结旧 W30 原档及身份对照](./_sources/RESEARCH.md#冻结旧档)保留旧 07-20～26 口径的所有材料和旧评分，不继承旧 Gate。

## 1. 结论

本周最值得留下的是两个关于分母的判断。流水线把同一个优化步骤分给多级后，不能随着反向传输重复归一；评估持续优化能力时，需要对齐支出口径和返验目标，不能用不同预算下的两个终点判断人和 Agent 的相对效率。两项分别补入 Ch38 和 Ch66，均完成写后读回。

本轮有 **9 个需周级新处理的候选家族**（其中 1 个是既有家族的重要修订），9 个完成相应证据审阅，其中 2 个落实 Books、7 个仅报告。Dynamo v1.3.0／SGLang v0.5.16 精确补核既有发布事实，不改旧身份或重评分；已验 Daily 的本文、评分和 Books 直接复用，不把七天行数相加作周候选总数。源码、公开对照和厂商结果均按其适用范围使用，本次未运行 GPU／机器人／生产服务；§5 的历史缺片不授无遗漏判断。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日来源](./_sources/RESEARCH.md#七个日窗)；日级实际 Research／News 路径不变 | 受阻 | 07-21 独立历史 Research/News 切片按该日报隔离，非全部来源不可用 |
| SRC-ANTHROPIC | 同七日 §2；复用 07-24 的 Opus 5 和 Project Pilot 证据边界 | 受阻 | 07-21、07-25 独立 Research 历史片有不能由 News 填补的限制 |
| SRC-GOOGLE-AI | 同七日 §2；DeepMind／Google Research 独立入口，不把博客等同论文目录 | 受阻 | 07-19/20/21/23/24/25 的 Pubs 历史片及 07-22 仅披露博客切片，见逐日 |
| SRC-META-AI | 同七日 §2 | 受阻 | 07-19/20/21/23 的 FAIR 旧目录缺片；已查 Blog 不代替 |
| SRC-QWEN | 同七日 §2，07-25 用既有原生 v2 定点补证，不重抓 | 已检查 | 限各日报实际技术／日期片 |
| SRC-DEEPSEEK | 同七日 §2 | 已检查 | 不把代码依赖联动视作官方新模型技术事件 |
| SRC-MOONSHOT | 同七日 §2；07-25 复用恢复后的 Kimi research 历史目录 | 已检查 | 平台旧 Blog 与历史补充入口分开 |
| SRC-TENCENT-HUNYUAN | 日报的历史列表和平台 Stop；全源不请求、不重试、不绕路、不转交 | 受阻 | 合法可用的当期官档或停止限制明确解除才定点恢复 |
| SRC-ZAI | 同七日 §2 的 Research 论文目录和 release 记录 | 已检查 | 不从当前可见目录推全站召回 |
| SRC-BYTEDANCE-SEED | 同七日 §2；复用 07-23 官方技术披露、对应 arXiv 更晚事件资格分流 | 已检查 | 当时元数据日期与正文可访问日期须分开，不以晚回填补旧正文 |
| SRC-BAIDU-ERNIE | 同七日 §2 的博客/Research 日期片 | 已检查 | 限可回查的日期化机制材料 |
| SRC-XIAOMI-MIMO | 同七日 §2 的论文及技术博客；07-25 复用 iframe 原件 | 已检查 | 仅相关技术切片，暂缓科学应用 |
| SRC-MINIMAX | 同七日 §2；复用中英博客和可见 Agent Tech 目录 | 受阻 | 旧 Agent 历史缺片由对应日原件恢复，不用主站掩盖 |
| SRC-ARXIV | 同七日 §2 的模型、训练/推理/系统、Agent、多模态主题；按家族跨日去重 | 受阻 | 07-23～25 部分历史公告切片及具名单项日期边界按既有独核隔离 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 08-24→07-09 Studio→07-08 Robostral，夹住本窗 | 已检查 | 只覆盖日期化相关更新 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 当前精选；[Latest offset=12](https://allenai.org/research?o=12) 07-28 OlmoEarth→07-13 Shippy，续至 06-29 | 受阻 | 技术 Blog 跨窗；精选不是可验的历史 Papers 日级清单 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)；[Blog](https://bfl.ai/blog) 08-04 Video→07-23 两篇 FLUX→06-18 G7，核两篇核心正文 | 已检查 | 两篇同一家族；无开源权重或生产泛化断言 |
| SRC-PHYSICAL-INTELLIGENCE | 沿既有全源停止，未另请求、重试、替代或委派 | 受阻 | 仅在合法当期官方原件到达或限制解除时重开 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 real-to-sim-to-real、07-21 SceniX、此前 06-03 taxonomy | 已检查 | 07-21 是并购及研发方向，没有发布可核机制/对照，不用 07-28 稿倒填 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07-26 合作、2025-07-03 更新 | 已检查 | 07-26 本身窗外；合作不证明训练机制 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 可见 10-05 Beam 等至 2025-08-09；Newsroom 停止延续 | 受阻 | 独立 Blog 不代 Newsroom；未请求后者 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见日期化公开更新，止于 03-10 launch | 已检查 | 不推断未公开工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-31→07-10；[News](https://thinkingmachines.ai/news/) 07-30 Inkling-Small→07-15 Inkling | 已检查 | 正式模型原公告不按 SGLang 支持日期重算 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-22 Agentic RL 核原文、邻 07-12 Verifiers v1；扩至 06-22 旧算法层后停止 | 已检查 | 不把下游任务数或使用上游接口记成新训练算法 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-29→07-24 Fugu→07-23 UMF→07-21 Fugu-Cyber→07-16；作者稿与精确 v2 只审实际差额 | 已检查 | 07-23 为具名作者事件，不代表 arXiv v2 首公告日；安全题材只保发布和防御边界 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 06-11 research card→05-13/14，公司公开目录无本窗技术卡 | 已检查 | 不触达 W24 已停精确 API，也不推断未公开材料 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 08-10 serving→07-21 V1→07-18 UI4A；具名正文不可得 | 受阻 | 仅 V1 的历史原件缺失；不请求此前已停 HF 页 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 无公开 release；[MagiAttention p1](https://github.com/SandAI-org/MagiAttention/releases) 09-15 v1.1.2→05-21 v1.1.1 | 已检查 | 限主题相关发行，不把组织所有 commit 逐一送审 |
| SRC-EVERMIND | [官网](https://evermind.ai/) 07-29→07-14 技术卡；[EverOS Releases p2/p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 读 07-21 两次版本变化 | 已检查 | v1.1.2/.3 同项目、不同修复；没有请求已停递归树 API |
| SRC-METR | [Research](https://metr.org/) 07-21→05-19；[Blog](https://metr.org/blog/) 07-28→06-26；[Notes](https://metr.org/notes/) 07-24/22→07-08 | 已检查 | 07-24 方法札记作同研究线补证；07-22 观点札记不等实测结果 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) 2.14.0（09-03）→2.13.0（07-09） | 已检查 | 本窗未见独立发布物；构建日不是发行日 |
| SRC-MEGATRON-LM | [Releases p1/p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core 0.19.0→0.18.2→0.18.0；核 0.18.2 精确 guard | 已检查 | 不打开此前已停 #4556；不把分支 bump 作另一发布 |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases) 0.19.4→0.19.3→0.19.2；核必要正确性项 | 已检查 | 不逐个扩散到普通 PR |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) 0.9.0（08-14）→0.8.0（06-01） | 已检查 | 下游依赖更新不计 verl 发布 |
| SRC-VLLM | [Releases p1/p2](https://github.com/vllm-project/vllm/releases?page=2) 0.26.0（07-27）→0.25.1（07-14） | 已检查 | 两侧均窗外；不用 07-27 发布填 W30 |
| SRC-SGLANG | [Releases p1](https://github.com/sgl-project/sglang/releases) 0.5.17→0.5.16→0.5.15.post1；核 0.5.16 的具体状态及相容差额 | 已检查 | 已有旧事件，不重评分或按模型支持列表增加候选 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) 3.8.0（08-29）→3.7.1（06-18） | 已检查 | kernel 编译语言，不用 Triton 推理服务器替代 |
| SRC-FLASHINFER | [0.6.15.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15.post1)、[版本差分](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.15...v0.6.15.post1)、[PyPI](https://pypi.org/pypi/flashinfer-python/json)，前 0.6.15 及后 0.6.16 邻界 | 已检查 | 包上架、正式 tag 和 PR 合并是不同事件；只记录本次 host 路径修补 |
| SRC-NCCL | [Releases p1](https://github.com/NVIDIA/nccl/releases) Core 2.31.2（08-11）→2.30.7（06-05），nccl4py 0.4.1（08-12）→0.3.1（06-12） | 已检查 | EP、Python wrapper 与 Core 分账，不开此前已停递归树 API |
| SRC-HF-TRANSFORMERS | [Releases p2](https://github.com/huggingface/transformers/releases?page=2) 5.15.0（08-10）→5.14.1（07-16） | 已检查 | 不代以前已停的精确 HF 论文页 |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) 0.20.0rc1（08-04）→0.20.0rc0（07-17）→0.18.1 | 已检查 | 依发布自身日期，不按分支号排序推导 |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 2.57.0（08-11）→2.56.1（07-18） | 已检查 | 07-17 UTC 的 release 北京为 07-18，仍窗外 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 05-29 RC→07-29 北京 GA；未把四 SDK beta 重作本周规范发行 | 已检查 | 不查此前已停的精确 MCP APIs |
| SRC-TENSORRT-LLM | [Releases p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) rc21→rc22→rc23 正夹窗；核 rc22 精确混合精度和错误处理 | 已检查 | RC 结论限相关路径；不触达此前停止的 #13815 |
| SRC-OPENREVIEW | 复用 [07-22](../../07/22/README.md#5-缺口与下一步)／[07-25](../../07/25/README.md#5-缺口与下一步) 具名历史停点；UMF 只查作者 blog 和 arXiv | 受阻 | 已明确停止的 API/forum 不重试、不换路；不扩搜会议全站 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v1.3.0) | 旧同件定点读取 v1.3.0 与 tag 下架构/兼容原件 | 已检查 | 区分索引、负载建议、预留和发送，不重评旧件 |
| 表外：[TensorRT Edge-LLM](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases) | 旧 W27 同项目 v0.9.0→v0.9.1→v0.10.0；只核 0.9.1 推理执行相容增量 | 已检查 | 不把 Edge runtime 当作 TensorRT-LLM 核心服务发行 |
| 表外：[Hugging Face Blog / Nunchaku Lite](https://huggingface.co/blog/nunchaku-diffusers) | 冻结旧 W30 具名材料，仅核当前原页和已有发布结论 | 已检查 | 不代不可比负载的时延，非 SRC-HF-TRANSFORMERS 资格 |

其余按需源没有具名触发；常规依赖、会期和会议收录不是本窗独立事件。原始日期字段、相邻停止点、准入／排除和逐日借据见[来源记录](./_sources/RESEARCH.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Megatron Core 0.18.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.18.2) | 2026-07-21 | 固有交叉熵 fusion 并非都可继续运行：该分支因稳定性显式拒绝 TE 实现，留 native 或不融合；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 精确 guard、同分支测试配置与迁移边界，不授所有后端的训练数值等价 |
| [METR：Expenditure Horizon](https://metr.org/blog/2026-07-21-expenditure-horizon/) | 2026-07-21 | 持续优化的能力评价比较同预算下人/Agent 的进步曲线；交点与返验、支出边界和人侧估计绑定；2 + 2 + 3 = 7 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM`，[Ch66 不确定性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) |
| [EverOS 1.1.3 与 1.1.2](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.3) | 2026-07-21 | 倒排索引的位置数据是查询能力与维护的共同约束；功能等价须对齐当前查询语义，修补须有旧盘数据迁移；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 特定 LanceDB/OR-mode BM25 故障和恢复门，不以版本修复改写通用检索合同 |
| [Prime Intellect：Scaling Agentic RL](https://www.primeintellect.ai/blog/scaling-agentic-rl) | 2026-07-22 | 标准化任务接入仍须保原评分语义；默认任务由独立的 no-op 失败／gold 成功筛查，提高信号卫生而非证明奖励正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 现有验证门的一组真实构建实例，非新 RL 算法、完整 verifier 正确性或吞吐结论 |
| [DeepSpeed v0.19.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.3) | 2026-07-23 | Pipeline 微批累积归一只应执行一次；通用梯度处理被每级复用时会破坏上游参数更新；2 + 2 + 2 = 6 | 深入完成 | 整合 — `TRAIN-PIPELINE-PARALLEL`，[Ch38 Micro-batch](../../../../books/part-04-training-system/38-pipeline-parallel.md#micro-batch-怎样填充-pipeline) |
| [TensorRT-LLM v1.3.0rc22](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc22) | 2026-07-23 | KV 的 FP4 压缩与 Mamba 循环状态的存储/数值资格须分别核定，并保编译与启动故障边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 受限 RC 兼容／正确性变更，不改写 Ch49 的通用执行合同 |
| [Black Forest Labs：FLUX 3 / FLUX-mimic](https://bfl.ai/blog/flux-3) | 2026-07-23 | 原生加动作模态与用中间表示训练动作 decoder 是两条训练/控制路线；发布提供受限恢复、冻结和端到端部署观察；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — Ch24/26 的因果链不因早期厂商系统和非隔离对照而变 |
| [Sakana AI：UnMaskFork 的作者更新](https://sakana.ai/umf/) | 2026-07-23 | 重要修订；[v2](https://arxiv.org/html/2602.04344v2#S6.SS3.SSS3) 新增同 NFE 的第三模型动作臂并澄清缓存计数；不重复评分 | 深入完成 | 仅报告 — 既有解码方法增加一组有限对照，不授任意异构模型或墙钟优势 |
| [TensorRT Edge-LLM v0.9.1](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases/tag/v0.9.1) | 2026-07-24 | draft tree／精简 draft 词表同时要求执行层有明确的模型配对、回退和可见输出合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 目标端侧运行时的 feature/纠错组合不授随机解码等价或速度 |

## 4. 证据与知识整合

### [Megatron Core 0.18.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.18.2)

Release 的 Changelog Details 把本次变更钉在 0.18 分支：[#5185](https://github.com/NVIDIA/Megatron-LM/pull/5185.patch)先关闭不稳的 TE fused cross-entropy，再把入口的 guard 移到训练参数验证；保 `native` fusion 或关闭 fusion，测试配方也换为 `native`。这是训练配置可接受性的变化，不是“新版全不支持 cross-entropy”，也不能将其它 TE kernels 一起禁用。它没有披露跨模型稳定性、失败率或 native 的 matched 吞吐增益。固定旧训练配方须核版本、fusion 实现和数值/step 回归；[Ch40](../../../../books/part-04-training-system/40-megatron.md)的分层说明不需要演化成该 RC/分支兼容表。

### [METR：Expenditure Horizon](https://metr.org/blog/2026-07-21-expenditure-horizon/)

旧的 time horizon 按人类解题时长校准成功率，适合明确 pass/fail；连续优化在相同目标下仍可能随追加预算提升。原报告的定义与 *Estimating the Returns to Human Labor*、*Estimating Agent Expenditure Horizons*、*Qualitative Observations and Mergeability*，以及 07-24 [方法札记](https://metr.org/notes/2026-07-24-metrics-of-model-ability/#expenditure-horizon-human-matching-expenditure)，把同支出同进步的交点、单预算测量、边际回报相同的换轨点分开。若两曲线形状近于平行、观察区间无交叉，或 Agent 在全部支持区间都占优，不给确定美元阈值。共同美元口径至少拆分 Agent token、实验计算和人力，不把原生时间或 token 互相代换。

NanoGPT 例固定 8×H100、验证目标和 held-out FineWeb，允许改架构和训练方案；人侧是历史 PR、两位贡献者访谈和以 PR 为输入的 LLM judge 估算，未完整包括上游研究、共用实验或解释全量支出。因此人力成本有模型性误差，不能以 PR 数当试验样本或作为反事实控制。作者还区分轨迹最佳结果、独立返验的实现和可合并改进，不能把不同轨迹的 raw best 相乘；同一任务、显示价格的交点不证明人机协作或自主替代。长期增量已在 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) 现有单曲线/拟合敏感性之后补入，保返验、价格敏感性和未识别；[读回](./_sources/RESEARCH.md#books-写后读回)通过。

### [EverOS 1.1.3 与 1.1.2](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.3)

1.1.3 的 *Fixed* 将所报存储增长定位为旧 FTS 带 position 的索引在 LanceDB ≥0.32 合并 unindexed tail 时 `optimize()` 失败，连同旧版本清理一起被跳过；该版取消 position，以标记防重复的启动重建旧索引，重复优化失败升级日志级别。保持 recall 不变的前提仅是所用 OR-mode BM25 不消费 phrase positions，不能外推需要短语/位置重要性的其它检索系统。本次不宣称部署切换、重复迁移、崩溃恢复或长时间磁盘增长已运行验证。[v1.1.2](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.2)的 agent-track 查询修复是同日另一个精确事件，并非这次 compaction 或全局数据迁移。保留操作限制，不替 Ch76 的索引生命周期新立机制。

### [Prime Intellect：Scaling Agentic RL](https://www.primeintellect.ai/blog/scaling-agentic-rl)

读发布的 *One API*、*One integrity standard*、*Multiple validation stages*、*Training* 及文末误判讨论。已发布的 verifiers v1 接口把 taskset、harness 和 runtime 分开；07-22 这次证据是任务集移植时仍执行各任务自己的评分，验证素材与 rollout 隔离，对 ready 默认入口用彼此独立的无修改失败／参考修改成功路径筛除坏环境、漂移或错误初始状态。重试检查只减 flakiness 风险；参考解通过也不能检出所有正确但实现不同的解被拒。计数混合已默认开放与仍在验证的来源，不把 365k 当成全通过、人群独立或去污染。发布的有限 SWE 训练配置和 ablations 不孤立整套清洗的净端到端收益，未独立重跑；本周采用受限构建/验证案例，不新写通用 verifier 论点。

### [DeepSpeed v0.19.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.3)

Release 的 [#8154](https://github.com/deepspeedai/DeepSpeed/pull/8154.patch)追到精确 [PipelineEngine L537–541](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.3/deepspeed/runtime/pipe/engine.py#L537-L541)：末级对 loss 对应梯度调用父级微批累积归一，已经从下游传入梯度的非末级不再除一次。否则日志或消息形状都对，早级参数却被额外缩小。[同版本回归](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.3/tests/unit/runtime/pipe/test_pipe.py#L53-L85)使用两级、两固定等量微批、两个 bias-free 线性层、MSE 与 SGD，在一次更新后验每个 rank 的权重；未运行，不授变长权重、DP、混精和其它调度组合。这个实际失败点补在 [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#micro-batch-怎样填充-pipeline) 的分母合同之后，按[写后读回](./_sources/RESEARCH.md#books-写后读回)核准。

同版 [#8035](https://github.com/deepspeedai/DeepSpeed/pull/8035.patch)把 BF16 配置项 `check_grad_overflow` 的缺省改为开启、在受影响路径检测并拒绝该次 optimizer step；实际非有限监测、clipping 和 loss scaling 是不同职责，不能从配置说明推导对任意小梯度下溢或任意后端的检测。只留版本兼容事实；不把这次 PP 纠错改写为所有梯度比例或所有优化器状态已数值收敛。

### [TensorRT-LLM v1.3.0rc22](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc22)

RC22 在 *Known Issues* 与 *Fix* 分开列实际发行限制与修补。受影响的特定 Mamba hybrid 路径允许 attention KV 为 FP4 而 recurrent state 不为 FP4；[#16304](https://github.com/NVIDIA/TensorRT-LLM/pull/16304.patch)在 per-window/pool 配置与测试中分开处理数据类型和别名视图，不能据这一项承认任意 hybrid 形状、Mamba state 自身可 FP4 或精度同原版。Release 还写明特定多 GPU `torch_compile` 配置的 KeyError 与已知 H200 内存限制；启动 OOM/崩溃报告更清楚，不是消除 OOM。保退回已验配置与独立状态、数值和端到端回归；仅 RC，不把具名缺陷的修复概括成 release 已具生产资格。

### [Black Forest Labs：FLUX 3 / FLUX-mimic](https://bfl.ai/blog/flux-3)

07-23 两份原稿同发布家族：主稿 *Action / Launch Plan* 区分在同 backbone 内继续学动作模态，与另训 decoder 消费视频中间特征；[合作稿](https://bfl.ai/blog/flux-3-mimic)的 *Decoding the learned world model* 和后面的 latency 段提供后一路的冻结 vs 微调、部署链描述。加入动作后已有视频任务先退后回到自归一化锚，缺同预算“不加动作”的反事实；不能说明不存在容量成本或所有生成能力保持。冻结实验也未隔离视频训练数据、Self-Flow、decoder 与对照 VLA 的差异。厂商报告的 backbone 单段费用不是闭环 reaction，也非任务间泛化或工业安全许可。

早 release 支持的是一份训练/部署组合及其约束，而非把“看得像”提升为精确可干预动力学。已有 [Ch24 Self-Flow](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的训练取舍和 [Ch26 mimic-video](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的冻结视频特征、部分去噪与动作采样，均不必以这个发布覆盖。后来的通用 Video、Action 开放不是本周已有能力。

### [Sakana AI：UnMaskFork 的作者更新](https://sakana.ai/umf/)

原方法在 [v1](https://arxiv.org/html/2602.04344v1) 已存在：把同一份部分去掩码状态给不同 MDLM 继续，在近确定的动作分支中做树搜索。07-23 带日作者稿链接的[技术报告](https://pub.sakana.ai/umf/#increasing-the-number-of-models-can-further-improve-performance)公开了精确 [v2 §6.3.3 Table 5](https://arxiv.org/html/2602.04344v2#S6.T5) 和 [A.3](https://arxiv.org/html/2602.04344v2#A1.SS3) 才包含的 DiffuCoder-cpGRPO 第三模型臂，与 v1 Table 5 的模型对相区别。相同披露的 `NFE=12,288` 下，LiveCodeBench、MBPP+ 好转，HumanEval+ 从 88.0 到 87.0；多模型不是每项单调改善，额外动作同时改变模型身份及可选路径，不能把均值增量归给“第三个”这个数量。模型前向工作量、异种 tokenizer 转换、验证器、模型驻留和墙钟不由同 NFE 自动等价。

v2 Table 3 的数字是相对假想无缓存扩展尝试少做的 NFE，并非已执行 NFE，因而省掉的计数可能大于预算，不能照它推延迟倍数。深审只核第三臂与计数更正；不重跑 v1 的 Methods，不把 07-20 arXiv v2 提交当公开日，也不泛化为所有扩散模型可无条件互换。该新增对照是旧机制的局部实证，不改写 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 按实际评估调用、模型身份和状态合同的取舍。

### [TensorRT Edge-LLM v0.9.1](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases/tag/v0.9.1)

精确 0.9.1 的 *Key Features* 与 *Server and API* 同时列了 Qwen3/3.5 hybrid 的 DFlash/DDTree、draft vocabulary reduction、Python LLM API 按 engine 目录路由 speculative decoder、logprobs，以及 greedy fallback 修正。旧基线的单 decoder 输出合同并不会由“带草稿”自动保持；该发行所覆盖的模型、draft/target 制品、输出概率与 fallback 都需要独立核定。没有匹配吞吐/分布或精确可复现的硬件对照，不采“端侧更快”因果或所有随机解码/输出 API 已相容。本版不是 TRT-LLM core rc22；[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)保 target 验证与提交的通用原则，不因 release 另扩架构。

### 旧事件的定点补证，不重复评分

- [Dynamo v1.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v1.3.0)，own `2026-07-22T08:46:26Z`。旧 W30 同件。精确版 [Selection](https://github.com/ai-dynamo/dynamo/blob/v1.3.0/docs/components/router/standalone-selection.md#consistency-invariants) 与 [Slot Tracker](https://github.com/ai-dynamo/dynamo/blob/v1.3.0/docs/components/router/standalone-slot-tracker.md)区分 advisory load 与有生命周期的预留：分两步不能声称原子，原子合一也是本地；跨副本同步允许丢失、延迟和乱序。Release 的 branch-sharded 接口允许接未来远程 shard，不把当前 in-process 优化称为已验证跨节点 shard；[Standalone Indexer](https://github.com/ai-dynamo/dynamo/blob/v1.3.0/docs/components/router/standalone-indexer.md)提供查询/启动恢复而不负责发送请求。迁移须保 worker 注册、匹配身份、在途释放、配置及重试的差别；`nvext`／admin 默认变化和以 trajectory-based tags 替代 sticky session 属版本行为，不当作已满足权限或恢复。已由 [Ch52](../../../../books/part-05-inference-system/52-dynamo.md#selection-service-与状态索引的扩展边界) 承载长期判断；不采用整体 release benchmark。
- [SGLang v0.5.16](https://github.com/sgl-project/sglang/releases/tag/v0.5.16)，own `2026-07-25T00:13:18Z`。旧 W30 同件。Release 将 unified radix 路径扩到 SWA/Mamba/DSA；[精确 registry](https://github.com/sgl-project/sglang/blob/v0.5.16/python/sglang/srt/mem_cache/registry.py)仍有纯 SWA 和不同缓存入口的分支，统一索引不意味着所有模型共用一个布局；[#31643](https://github.com/sgl-project/sglang/pull/31643.patch)区分整个 prefix 的完整状态 recency 与实际消费的单个 Mamba state，不能据此声称每个 adapter 命中都重置所有状态。DSpark 的 confidence-driven verify window 归该版本执行增量，不是同日首篇论文；Inkling 早稿不重新入选。按 release 所列，某些 DP attention＋breakable prefill graph 条件仍可能 temperature-0 非确定，且 Mamba overlap 修复有回退，不能从默认迁移推导确定性承诺。长期状态责任由 [Ch51](../../../../books/part-05-inference-system/51-sglang.md)已有段承载。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books、全覆盖、性能或安全保证；按各项所列条件定点重开：

- [逐日 §2／§5／§6](./_sources/RESEARCH.md#七个日窗)所列 OpenAI/Anthropic 历史片、Google Publications、Meta/FAIR、旧 MiniMax Agent、混元及 arXiv 目标公告日片，只有精确目标日材料或允许的同身份原始记录足以定点重开；有效日报和其它来源不因此重跑。具体 arXiv 跨日、publication v. submission、早稿互证，以对应日报原始依据和恢复条件为准。
- [2608.20401](https://arxiv.org/abs/2608.20401v1)早期归属是旧挂项而非 07-23 已公开：已验 [07-25](../../07/25/README.md#5-缺口与下一步)保最早可能 07-24、最晚 08-24 的跨日约束；[08-25 日报](../../08/25/README.md#3-候选与判断)已处理该日所见的精确事件和 Ch25，不移动当时日期。只在取得把相同核心正文唯一限定在本窗的日期原件时重开归属。
- Ai2：只有访问时精选 Papers 和跨窗日期化 Blog，不掌握 07-19～25 官方日级 Papers 完整历史切片。Physical Intelligence 全源与 Reflection Newsroom 依既有停止隔离，不绕行；收到合法可用的同期官档或限制解除才定点复核。Reflection 独立 Blog 的实见范围继续有效。
- Mind Lab：官网目录显示 07-21 Macaron-V1，原文路径及其正常语言路由均 404；要看到当期正式的模型/训练技术或能力对照原件才可分辨版本公告与机制增量。不能拿现有目录摘要、后来的 serving 博文或此前已停止的 HF 材料代证。
- 已验日报保存的两类资格限制保持原状：[07-24](../../07/24/README.md#5-缺口与下一步)、[07-25](../../07/25/README.md#5-缺口与下一步)各自的 exact V1／官方发布时限与中心反证，[07-26](../../07/26/README.md#5-缺口与下一步)的 arXiv 正控失败等；只接受其已列必要原件或更正，不新增队列。

窗外：HiKV、Ground Truth First 和 Scaling Native Multimodal 原旧档的日期是提交字段，已验 [07-27](../../07/27/README.md#3-候选与判断)的记录与归属保持原处。vLLM v0.26.0、MCP 规范 GA、后出的 FLUX 3 Action 也不因本周有相关机制而提前。已暂停的其它历史 Daily 不启动。

## 6. 复核

复核者：`root`（非本周报告作者）；Ch38、Ch66 写后复核：`w30_recover`（非书稿写入者）。

结论：通过

独立核对七份日报补窗、29 个周频和实际触发、旧档 25 个评分行及九项当前处置。源码/测试区分 PP 末级归一与其它精度/训练路径；METR 的人侧估算、返验和无交点边界留在 Ch66，两处实际整合均由非写入者读回。UMF 是既有机制新增第三模型臂，保同 NFE 下有反退且未证等墙钟；EverOS 的索引迁移仅限不消费位置信息的现有查询，TensorRT RC22 不宣称 Mamba 状态可 FP4，Edge 是另一发行。抽核 Dynamo/SGLang 旧身份、两篇精确 DOI 日期证据、World Labs 并购与 Mind Lab 缺原文，未重跑其他日报或普通发行条目。窗口、引用、V3 与空白检查通过；§5 不支持无遗漏声明。
