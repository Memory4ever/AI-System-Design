# Weekly Research — 2026-W11

**规范：** V3
**窗口：** 2026-03-08 ～ 2026-03-14
**窗口说明：** 2026-11-22 增量恢复；旧档 03-09～03-15 候选、日期、分数和有效证据冻结；新差额按当前七个北京时间自然日检查。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:58:14+08:00

## 1. 结论

本周新增材料有两条主线。第一，**换验收协议就要把已知正例也重测**：维护者复审能发现自动测试放过的问题，但历史真正合并的补丁在复审里也会被拒绝，不能把差额都归给 Agent。第二，**状态可分配不代表已可消费**：vLLM 的混合模型要在新分配块第一次消费前完成初始化，DeepSpeed 的归约流要等待实际生产梯度的流，FlashInfer 的低位递推状态还要独立验证舍入路径和参考实现是否匹配。MolmoBot 在限定的操作任务上提供了全仿真动作监督到真机的直接反例，不能据此取消真实接触、时序及安全回归。

[原归档指针](./_sources/LEGACY_ARCHIVE.md)所指 Git 对象逐字保留 55 条原评分行和原保留状态，不继承其完成声明；[七份已验 Daily](./_sources/DAILY_REUSE.md)的 359 个原表链接行不是本周新增或去重后家族数。此次新差额为 7 个事件家族，6 项深入、1 项标准；Ch66 整合 1 项、3 项具体已有覆盖、3 项仅报告。没有运行模型、kernel、真实机器人或实验；外部缺口见 §5。

## 2. 来源覆盖

下列日频仅复用[实际日窗与原始停点](./_sources/DAILY_REUSE.md)，不重扫。周频原字段和停止位置见[增量证据](./_sources/SUPPLEMENT_20261122.md)，只核本窗机制、兼容性及评价变化。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日报原 Research/RSS 日期与具名边界 | 已检查 | 仅日报证明的栏目范围 |
| SRC-ANTHROPIC | 复用官方公开 Research 字段及 AuditBench 具名版本；外部 METR 审阅另列 | 受阻 | 03-09 主 Research 历史切片未全恢复 |
| SRC-GOOGLE-AI | 复用 Blog、Research 与月归档的有界原证；Groundsource 原判范围排除 | 受阻 | Publications 原历史日级清单不足 |
| SRC-META-AI | 复用 Blog/具名 MTIA 正式事件与窄论文页 | 受阻 | 原 Research 日级切片不由 Blog 或独立 Newsroom 代替 |
| SRC-QWEN | 复用官方 Blog/repo/Paper 及邻近事件 | 受阻 | 03-10 dated Blog 相关切片仍有限 |
| SRC-DEEPSEEK | 复用官方 Research 与 News 可见卡及定点日期 | 受阻 | News View All 缺失切片保持原保留 |
| SRC-MOONSHOT | 复用七日报 Platform Blog/repo 官方日期 | 已检查 | 不把 repo 更新日当首公开 |
| SRC-TENCENT-HUNYUAN | 仅本地已验 Daily，保持本轮停止，不新读、不走替代或委派 | 受阻 | 本轮没有新增覆盖结论；等待合法原件 |
| SRC-ZAI | 复用七日报官方 News/Research 可见切片 | 已检查 | 只限原记录范围 |
| SRC-BYTEDANCE-SEED | 复用 type1/type2、locale 条件下目录与实际返回 | 受阻 | total/返回矛盾及不完整 Blog 历史不作零命中 |
| SRC-BAIDU-ERNIE | 复用官方技术 Blog/原证跨窗 | 已检查 | 只限原目录 |
| SRC-XIAOMI-MIMO | 复用 Paper 及已验窄技术原件 | 受阻 | 无日期 Blog 历史不能由 Paper 目录补齐 |
| SRC-MINIMAX | 复用中英 Blog 及原 Agent Tech 可见范围 | 受阻 | 缺 Agent Tech 历史目录，不由少数现有文档代证 |
| SRC-ARXIV | 复用七日报四主题与精确身份；仅恢复 03-15 Daily 三条具名 arXiv v1 公告边界 | 受阻 | 个案排窗不等恢复历史公告、先稿或原缺段 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-16→03-11 Rails→02-04；[Changelog](https://docs.mistral.ai/resources/changelogs) 03-16→03-12 Guardrails→02-04 | 已检查 | Rails 案例无独立新验收机制；Guardrails 只采具名 API 变化 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 精选；[Latest](https://allenai.org/research?o=27) 第4页 03-18→03-11 MolmoBot→03-05 | 受阻 | 最新研究目录只证自身切片；Papers 不是连续日级档案 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→2025-11-25；[Blog 第2页](https://bfl.ai/blog?page=2) 05-07 UTC→02-24 UTC | 已检查 | 仅两公开入口的实际卡片 |
| SRC-PHYSICAL-INTELLIGENCE | 继承停止；未访问、绕行或委派 | 受阻 | 等待合法的同窗作者原件 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 可见 03-03、01-21 与其后项目 | 已检查 | 03-03 技术项窗前；不推全部历史 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项跨 2026-07、2025-07、2024-09 | 已检查 | 仅公开更新 |
| SRC-REFLECTION-AI | [注册 Blog](https://reflection.ai/blog) 2026-10-05→2025-08-09；Newsroom 停止 | 受阻 | Blog 不代替 Newsroom；无访问、绕行或委派停点 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 原 03-10 启动 | 已检查 | 研究议程与融资公告未交付本窗机制或结果 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 05-11→2025-10-27；[News](https://thinkingmachines.ai/news/) 03-19→03-10→12-12 | 已检查 | 03-10 NVIDIA 合作未披露模型、系统机制或结果 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-16 NVIDIA→02-10 Lab | 已检查 | 不把时间临近的经营宣布或 repo 提交当发布 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 03-19→03-13→03-06，兼核 [SakanaAI](https://github.com/SakanaAI) 官方组织入口 | 已检查 | 03-13 委托公告非公开技术结果；组织页非全仓提交历史 |
| SRC-RECURSIVE | [Recent Stories/Updates](https://recursive.com/updates) 最早研究公开卡 06-11 | 已检查 | 可见五月公司事件不代实际训练研究 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 03-16→02-28；[Publications](https://www.mindlab.im/publications) 仅精选 | 已检查 | 不追目录外的全机构论文；03-16 略晚 |
| SRC-SAND-AI | [Org](https://github.com/SandAI-org) 定位 [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 与 [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 05-21→02-28 | 已检查 | MAGI-1 无 release 条，不等于无普通开发 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 03-18 MSA→01-05；[EverOS 第3页](https://github.com/EverMind-AI/EverOS/releases?page=3) 最早 06-06 | 已检查 | 不前移论文或软件公开事件 |
| SRC-METR | [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/) 03-19→03-10→03-03、[Blog](https://metr.org/blog/) 03-26→03-12 | 已检查 | 两个具名家族；审计分析不是另一次实验 |
| SRC-PYTORCH | [Release](https://github.com/pytorch/pytorch/releases) 2.11.0→2.10.0 | 已检查 | 无该窗稳定版；DeepSpeed 同步规则只由其具名修复判断 |
| SRC-MEGATRON-LM | [Release 第2页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) Core 0.16.1→0.16.0 | 已检查 | 已核正式发布，不扫普通提交 |
| SRC-DEEPSPEED | [Release 第2页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 0.18.9→0.18.8→0.18.7 | 已检查 | 0.18.8 只采用实际流依赖纠错，不外推配置兼容 |
| SRC-VERL | [Release](https://github.com/verl-project/verl/releases) 0.7.1→0.7.0 | 已检查 | 0.7.1 在 03-16，不提前 |
| SRC-VLLM | [Release 第3页](https://github.com/vllm-project/vllm/releases?page=3) 0.18.0→0.17.1→0.17.0 | 已检查 | 只采用具名初始化纠错，不把模型支持列表逐项立案 |
| SRC-SGLANG | [Release 第2页](https://github.com/sgl-project/sglang/releases?page=2) 0.5.10rc0→0.5.9 及前后 gateway | 已检查 | 03-28 RC 并非本周发布 |
| SRC-TRITON-LANGUAGE | [Release](https://github.com/triton-lang/triton/releases) 3.7.0→3.6.0 | 已检查 | 不把 FlashInfer 对 Triton 测试的判断当 Triton 新版本 |
| SRC-FLASHINFER | [PyPI 历史](https://pypi.org/project/flashinfer-python/#history) 0.6.7→0.6.6→0.6.5；精确 release 与核验影响条目 | 已检查 | 未核全平台动态路径，未按每日夜构展开 |
| SRC-NCCL | [Release 第2页](https://github.com/NVIDIA/nccl/releases?page=2) 2.30.3-1→2.29.7-1 | 已检查 | 不把下游流等待纠错变成 NCCL 版本修复 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases) 5.4.0→5.3.0 版本段，精确 release 日期 | 已检查 | 库发行不回填模型首发；未访问停用 HF 页面 |
| SRC-KSERVE | [Release 第2页](https://github.com/kserve/kserve/releases?page=2) 0.18.0-rc0→0.17.0 stable→RC1→RC0 | 已检查 | 同旧档家族；RC 的 GIE CRD bundle 差额已在稳定版安装/拓扑论证覆盖 |
| SRC-RAY | [Release 第2页](https://github.com/ray-project/ray/releases?page=2) 2.54.1→2.54.0 | 已检查 | 两端范围内无另外正式记录 |
| SRC-MCP | [协议 Release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2026-07-28-RC→2025-11-25 | 已检查 | 不是 SDK 全版本扫描 |
| SRC-OPENREVIEW | 只保留七日报与原档指名先稿关系和旧停点 | 受阻 | 不访问已限制精确项或用其它端点补绕；须原始公开历史 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v1.0.0) | 旧档 v1.0.0 GA；官方文档 03-12 与 GitHub release 03-14 BJT 分列 | 已检查 | 两个载体同一 GA 家族，不重评分或改旧日 |

## 3. 候选与判断

只列本轮新家族；旧归档及 Daily 中已经处理的同事件不复计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [METR：Many SWE-bench-Passing PRs Would Not Be Merged into Main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/) | 2026-03-10 | 测试与维护者验收不是一个标签；用已合并补丁测新验收对已知正例的保留率。2 + 2 + 3 = 7 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先验证-benchmark-的-reference-artifact再比较-agent)，正文和末注实写并经非写入者核对 |
| [Ai2：MolmoBot 技术发布](https://allenai.org/blog/molmobot-robot-manipulation) | 2026-03-11 | 自动规划和训练分布随机化支持不采真实机器人动作示教的有限实体操作迁移。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#sim-to-real-不只是视觉-domain-gap)：仿真动作支持、真实校准与安全验收分开 |
| [FlashInfer v0.6.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.6) | 2026-03-11 | int16 缩放状态与 FP16 随机舍入是不同分支，实现和参考检查的硬件覆盖也不同。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)：跨步误差、舍入和全精回退已有具体论证 |
| [vLLM v0.17.1](https://github.com/vllm-project/vllm/releases/tag/v0.17.1) | 2026-03-11 | 混合模型已分配块须在下一消费者使用前显式初始化，避免复用旧值破坏数值。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#cache-object-从-token-kv-扩展到可组合-transition) 的 initializer/reset，Ch50 承接 scheduler/worker 交接 |
| [METR：Review of the Anthropic Sabotage Risk Report: Claude Opus 4.6](https://metr.org/blog/2026-03-12-sabotage-risk-report-opus-4-6-review/) | 2026-03-12 | 两精确输入版本的独立审阅把评估检出灵敏度从模型侧风险结论中分开。2 + 1 + 2 = 5 | 深入完成 | 仅报告：具名范围和敏感性反侧，不是新的评估方法或独立安全证明 |
| [Mistral：Custom Guardrails API 更新](https://docs.mistral.ai/resources/changelogs) | 2026-03-12 | 由独立 moderation 调用扩展到模型请求入口的 agent/请求级准入配置，不能把通过入站检查当授权。2 + 2 + 1 = 5 | 深入完成 | 仅报告：具名 API 能力与边界，不改变已有入站审查、模型输出和实际操作分责 |
| [DeepSpeed v0.18.8](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.8) | 2026-03-14 | ZeRO-3 归约消费必须等待运行实际 backward hook 的流，而非默认流。2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确版本兼容与正确性修正，不改通用 ZeRO 状态分片或设备重叠论证 |

## 4. 证据与知识整合

### [METR：Many SWE-bench-Passing PRs Would Not Be Merged into Main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)

Methods、Results、Technical limitations 和 Appendix A1–A3：3/12 个仓库、95/500 道题、4 位有维护经验的复核员；五种已有模型运行的自动测试通过补丁进入复审，历史已合并人工补丁随机抽一部分作为正对照，不告知来源但可能被认出。评审环境没有历史 CI，要求忽略测试提交，只有静态一轮评判，没有共同生成、迭代返工或交付成本。已合并人工补丁约 68% 被复审接受，说明新协议不是历史真实合并的等价替身；自动 grader 未过者主分析多被设为不合并，小复验只是敏感性反侧。只保留「换验收后重新估计已知正例接受率」，不采用真实提交合并率、通用人机差值或生产率。Ch66 现文在 benchmark reference-first/cross-machine 回放后、零通过逐题检查前新增这一步；`/root/w11_recover` 非写入者实查正文、前后邻接、精确来源末注与 `git diff --check`。

### [Ai2：MolmoBot 技术发布](https://allenai.org/blog/molmobot-robot-manipulation)

采用 03-11 官方技术页原发布部分，排除上方后加的 `Update 3/27`；[arXiv v1](https://arxiv.org/abs/2603.16861v1) 是后来正文事件。MolmoSpaces 上的任务/运动规划生成轨迹并变化物体、视角与外观，行为克隆让部署 policy 消费 RGB 观察、任务条件与历史，而不要求访问训练时模拟器特权标签。原文声明在 Franka FR3 桌面抓放与 RB-Y1 的关节物体/门操作中展示不做真实机器人动作微调的迁移，导航明确排除。匹配 setup 不等匹配全部训练数据、视觉主干、预算或评价；作者的相近架构比较是真实/合成训练的线索，主模型对 π0.5 的差值不是数据来源的唯一归因。生成、仿真、训练、实体测试和控制仍有成本，原发布未充分披露独立统计和全部运行预算；不从后版补造初次验证规模、可下载日或性能。Ch26 已在 domain-randomization 段与固定训练/留出模拟/真实任务分列中落实部署边界，无需追加。

### [FlashInfer v0.6.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.6)

[#2645](https://github.com/flashinfer-ai/flashinfer/pull/2645) 作者将两个分支分开：int16 block-scale 按行极值算量化/反量化尺度，尺度与状态一起保存；Philox stochastic rounding 专用于 FP32 累加结果写回 FP16 状态，并非 int16 路径的随机舍入选项。状态写回的误差会在后续 step 成为输入；这不是模型全权重或 attention KV 量化。[#2699](https://github.com/flashinfer-ai/flashinfer/pull/2699) 调整依赖特定指令的 Triton reference/测试；相应 SM120 比较路径不能沿用，不等 FlashInfer 全实现不支持该设备，也不等 fallback 已具端到端保证。另一个 BF16 GDN pool+indices 是访问接口，不能为 SSU 精度背书。[#2642](https://github.com/flashinfer-ai/flashinfer/pull/2642) 将 fused FP8 MoE 激活索引乘积提升到 64 位，修正具名大形状的数值索引边界，不授权全部 kernel 形状/安全结论。Ch49 已完整处理「递归 state 在每步反量化/重写」、舍入与全精回退，版本化变更不再另写。

### [vLLM v0.17.1](https://github.com/vllm-project/vllm/releases/tag/v0.17.1)

[#35219 的 diff](https://github.com/vllm-project/vllm/pull/35219/files) 将混合配置的 `needs_kv_cache_zeroing` 与新分配块的 `SchedulerOutput` 字段相连，worker 在更新调度状态时用对应 id 初始化，不把已命中的缓存状态当新空块。实际支持的是具名 V1 Mamba/Attention 共享缓存路径在消费前避免旧值或 NaN 干扰；不说释放瞬间全池清除、租户安全隔离，亦未实测任意 runner/backend。Ch45 将 hybrid cache 的 initializer、merge、reset 分开；Ch50「一个 Request 的 Engine 流」区分分配、执行及提交，具名 patch 无需进入长期主论证。

### [METR：Review of the Anthropic Sabotage Risk Report: Claude Opus 4.6](https://metr.org/blog/2026-03-12-sabotage-risk-report-opus-4-6-review/)

同一 03-12 公布的 02-11 输入审阅与 03-03 输入审阅，按两份原件的 `Our assessment`、`Recommendations` 及修订附录核对：后版撤去部分意见，但同样保留灵敏度不足、可能受协议识别和已知目标调试影响的窄分歧。METR 接触非公开材料，发布经被审方过程约束；没有可独立公开复算的总体检出率。留出且不用于迭代的协议是建议而非实验结果。仅保留对声明边界的独立反侧，不发布复现方案，不把无观测提升为不可能发生，不采风险估计、普适攻击能力或任何安全保证。Ch66 的已知正控、独立行为测试及评估人口/协议身份足以承载这个审计原则；此处只保留具名对象。

### [Mistral：Custom Guardrails API 更新](https://docs.mistral.ai/resources/changelogs)

03-12 Changelog 证实 API 新增 Agent 配置和 Conversations/Chat Completions 请求字段，并有独立 `mistral-moderation-2603` 模型发布。当前[产品技术文档](https://docs.mistral.ai/studio/safety-moderation)明确这条托管路径在模型调用前执行输入检查，管理配置和请求作用域须分开审计，审核服务失败是区别于规则命中的另一结果；当前文档没有证明首日所有细节。独立 Moderation API 可给出分类分数，服务端入站配置不等输出复核、工具/能力授权或端到端安全。原发布没有披露对应部署流量、延迟、误报与漏报；未调用 API，不从一个字段推安全保证。Ch72 的独立可信执行授权与持续审查边界不因某厂具名接口变化而改写。

### [DeepSpeed v0.18.8](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.8)

[#7898](https://github.com/deepspeedai/DeepSpeed/pull/7898) 的根因与后续作者澄清：原来默认流与生产流可能吻合，非默认 backward 下归约流等待了错误的流；grad post-accumulate hook 在当前 backward 流，改为在复制之前等待实际生产者，PyTorch backward 同 forward 流的接口语义此前已有，不把新运行组合误写成 API 变更。作者具名 7×H200、Qwen3-4B、BF16、DeepSpeed 0.18.7、PyTorch 2.10.0、CUDA 12.8、NCCL 2.27.5，前版第一步有 NaN、改后报告 3 步以上未见 NaN；不是独立复现、吞吐承诺或全硬件/任意 stream 修正。正式 release `2026-03-13T18:48:54Z` 为 03-14 BJT；合入 PR 日期不是第二家族。

## 5. 缺口与下一步

本窗无尚可执行的普通待办。以下为本窗终态保留项，不用于正面证据、Books、无遗漏断言或性能/安全保证，只在符合各项重开条件后定点处理：

- 七份 [Daily §§2、5](./_sources/DAILY_REUSE.md) 的日级原缺段及具名早稿/修订限制不重扫；收到同比历史日期目录或同家族明确首发原件后，按各日报精确位置定点重开。禁止访问或替代的 Tencent Hunyuan、Physical Intelligence、Reflection Newsroom、具名 OpenReview/HF 停点保持停止，只有收到授权可核的原件才可重新判断。
- Ai2 的 Papers 精选页无法替代连续日级历史；等 03-08～14 原具主题/日期目录后补其独立差额。Reflection Blog 仅证明自身目录。不得由这些有限扫描支持「全机构无遗漏」。
- 原档的 Safe Web Agent Learning 缺原标题/作者/唯一 primary ID，不用近名论文代替。HomeSafe-Bench 与 Think While Watching 的旧阻断已经由 03-14 Daily 的实际证明处理；Groundsource 原保留作为历史，当前范围排除、不另追全文。
- [三条具名日期恢复](./_sources/SUPPLEMENT_20261122.md#定点恢复三个具名日期限制)只确定 arXiv v1 公告：TERMINATOR 为 03-16，另外两项 KWM、OATS 的允许区间为 03-16～17，不能确定具体日，但整个区间均在本窗之外。若取得本窗同核心作者原发正文及日期，只重开对应家族；TERMINATOR 不从摘要采纳标签、误停或性能。日期发现不反写 Daily 或原周档。
- 窗外：Mistral Small 4/Leanstral、MindClaw、EverMind MSA 等按各自真实原日留至对应周；MolmoBot 后来 arXiv 正文/项目更新不倒填为 03-11 已公布细节。原归档 03-15 的旧条目只留原范围。

## 6. 复核

复核者：`/root`（独立于周报研究作者）；Ch66 实际写入由非写入者 `/root/w11_recover` 回读。

结论：通过

独立复核原档 55 行冻结、七日复用、周频目录与七个新增家族。读 METR 正对照、自动测试筛选和限制，核 MolmoBot 初次技术披露与后来制品日期，明确真机范围；核 Mistral 版本的输入治理、METR 独立评估的测量局限，不取攻击或复现细节。核 FlashInfer 低位状态与测试资格、vLLM 新块初始化而非全池清除、DeepSpeed 归约等待的实际流与原 PyTorch 语义。检查三条具名 arXiv 公告定位均不入窗、代表性日期/产品/旧同稿排除及书稿实际非写入者回执；不以机械校验代替语义验收。
