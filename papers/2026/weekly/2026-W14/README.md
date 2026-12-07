# Weekly Research — 2026-W14

**规范：** V3
**窗口：** 2026-03-29 ～ 2026-04-04
**窗口说明：** 2026-11-22 增量恢复；冻结旧 03-30～04-05 候选、日期、分数及有效证据，新差额按当前北京时间自然日判定。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:06:50+08:00

## 1. 结论

本周的两个系统判断都可以落实到接口：**异步执行要分别保留待完成的物理操作和被更新的逻辑状态**，否则一次请求释放、一个 optimizer subgroup 或一块共享内存无法替另一个状态决定何时可复用；**相同模型、字段名或压测主程序并不构成相同的测量合同**，还要绑定默认返回语义、场景阈值及实际被测版本。METR 的有限实验证据提醒，trace 的可控性不是同一个 monitor 的检出能力。

[原周报冻结入口](./_sources/LEGACY_ARCHIVE.md)保留 27 个旧评分行和两个旧身份保留项，不采纳其 Gate 为本轮验收。[七份已验 Daily](./_sources/DAILY_REUSE.md)覆盖整个当前周窗，不重复抓取或相加作家族数。原八个差额家族照原验收；获当日 Mind Lab 的正式原页后，仅定点重开该保留项。合计 9 个差额家族（vLLM 和 FlashInfer 各有两个本窗发行事件），6 个深入、3 个标准；Books 整合 1、有具体覆盖 2、仅报告 6。不宣称已运行训练、引擎、Agent 或硬件基准。来源限制和恢复条件见 §5。

## 2. 来源覆盖

日报覆盖只复用[实际窗口与原始停点](./_sources/DAILY_REUSE.md)，新增周频和触发源的原字段、分页及排除证据见[周源增量记录](./_sources/SUPPLEMENT_20261122.md)。不要把一个站点的成功返回当全站全史验证。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份日报原 Research/历史和可见 RSS 日切片 | 受阻 | 部分目标日 Research 历史分页，RSS 不替代 |
| SRC-ANTHROPIC | 七份日报官方日切片及 RSP/Roadmap 确切事件 | 已检查 | 只限原记录、未读附件不算证据 |
| SRC-GOOGLE-AI | 七份日报 Research Blog/DeepMind 可见档与具名论文精确身份 | 受阻 | Research Publications 年份列表不足以限定部分目标日首次公开 |
| SRC-META-AI | 七份日报原 Research/Blog，保留 04-03 已恢复部分 | 受阻 | 其余目标日历史 Publications 切片缺段，不以 Blog 代证 |
| SRC-QWEN | 七份日报官方 Blog/Repo 目标日可见范围 | 受阻 | 03-29～30 历史目录/回溯限制，以日报 §2 为界 |
| SRC-DEEPSEEK | 七份日报 Research/News 与可见原件 | 受阻 | 缺部分日的 News View All 历史目录 |
| SRC-MOONSHOT | 七份日报 Platform Blog 与仓库有界停点 | 受阻 | 历史 Blog 缺 2026 目标日切片，不以仓库代证 |
| SRC-TENCENT-HUNYUAN | 仅引用已经验收的本地 Daily，本轮停止 | 受阻 | 不新请求、不重试、不替代、不委派；待允许输入的原件 |
| SRC-ZAI | 七份日报官方研究及发布记录，旧 GLM 产品节点不从技术稿反推 | 已检查 | 只限日报实际目录与具名事件 |
| SRC-BYTEDANCE-SEED | 七份日报 Research/目录与 Blog 实际返回 | 受阻 | 03-29～30 目录及 locale/分页限制保持原边界 |
| SRC-BAIDU-ERNIE | 七份日报官方技术 Blog 和相邻停点 | 已检查 | 不外推到未列子域 |
| SRC-XIAOMI-MIMO | 七份日报 Paper/Repo 可见原件 | 受阻 | MiMo Blog 目标历史切片缺日期，Paper 不替代 |
| SRC-MINIMAX | 七份日报中文、英文及 Agent Tech 可见条目 | 受阻 | Agent Tech 目标日历史目录不全 |
| SRC-ARXIV | 七份日报已验主题筛选及公告判定；不重扫旧交叉索引 | 受阻 | 日报具名日期/公告切片保留；04-04 常规无 batch 不等同所有首次公开为零 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-23～04-27，核 03-31 Spaces | 已检查 | 只有厂商工程例，没有受控多实验 |
| SRC-AI2 | [Papers](https://allenai.org/papers)；[Latest o=27](https://allenai.org/research?o=27) 的 03-24 MolmoWeb→04-07 WildDet3D 跨窗 | 受阻 | Latest 仅证该栏目；Papers 精选、年份级，缺按首公开日期覆盖本窗的可核目录 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03 旧研究越过本窗至 09-22 研究条目 | 已检查 | 不证明 Blog、无日期内容或仓库全覆盖 |
| SRC-PHYSICAL-INTELLIGENCE | 延续本轮停止，不请求、重试、替代或委派 | 受阻 | 无新增覆盖结论；待合法可用的原件 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 03-03～04-14 相邻正式索引 | 已检查 | 无当窗目录条目；限该栏目 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 与主页可见范围 | 受阻 | 使命/联系页无本窗有日期研究停止点 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 可见归档 2025-08-09～2026-10-05 | 受阻 | Blog 无当窗条目，不代表 Newsroom；后者保持停止，不请求、重试、替代或委派 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见最早创建公告 03-10 | 受阻 | 快照无窗后历史停点，无法核本窗逐日条目 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)；News 列表 03-19～05-19 补充边界 | 受阻 | 公开技术 Blog 列表仅至 05-11；News 不代其更早历史 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-16～04-16，03-30 Browserbase 定点筛选 | 已检查 | 只有环境/合作交付边界，不采泛化或自动操作保证 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 03-26～04-07，核 Marlin Beta；官方组织入口 | 已检查 | 未见定点新机制，组织首页不作历史仓库穷尽 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/)；最早可见 05-13/14 | 受阻 | 目前目录早端未跨窗，不能据此声称机构本窗尚不存在 |
| SRC-MIND-LAB | [官方 Updates](https://www.mindlab.im/updates) 03-24～04-20；旧域 04-03 具名链接 404 后，由当前官方目录恢复同标题、同日期正文 | 已检查 | 只恢复该已登记家族，不扩到同机构未具名入口或数据集原样本 |
| SRC-SAND-AI | SandAI 官方组织、MAGI-1 发行空列表与 MagiAttention 02-28～05-21 相邻发行 | 已检查 | 只限官方发行列表，空数组不是仓库无变更 |
| SRC-EVERMIND | [EverMind](https://evermind.ai/) 日期目录 03-18～04-13 相邻条目 | 已检查 | 只限可读官方目录 |
| SRC-METR | [Research](https://metr.org/research/) 与 Notes 03-20～04-21；新增 04-01 作者 Note | 已检查 | Note 的实验对象不是实地 monitor |
| SRC-PYTORCH | Releases 第 1 页，2.11.0 → 2.12.0 | 已检查 | 同期 nightly 不作为正式发行 |
| SRC-MEGATRON-LM | Releases 第 2 页，core 0.16.1 → 0.17.0 | 已检查 | 无当窗正式发行，未逐 PR 扫 |
| SRC-DEEPSPEED | Releases 第 2 页，0.18.8 → 0.18.9 → 0.19.0 | 已检查 | 只深挖具名版本行为 |
| SRC-VERL | Releases 第 1 页，0.7.1 → 0.8.0 | 已检查 | 不把 repo 标签/提交视为新公共 release |
| SRC-VLLM | Releases 第 3 页，0.18.0 → 0.18.1 → 0.19.0 → 0.19.1 | 已检查 | 两个新事件，限定接口与纠错层 |
| SRC-SGLANG | Releases 第 2 页，0.5.10rc0 → 0.5.10 | 已检查 | 日期两端窗外，未以旧 Kernel-Smith merge 代新 release |
| SRC-TRITON-LANGUAGE | Triton language Releases，3.6.0 → 3.7.0 | 已检查 | 与 NVIDIA Triton Server 分开 |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases) 0.6.7 → 0.6.8；[官方 PyPI 发行记录](https://pypi.org/pypi/flashinfer-python/json)核 0.6.7 的 3 个 `.post` 包与对应精确标签 | 已检查 | post1、post2 在窗，post3 窗外；不替 nightly 或其他包 |
| SRC-NCCL | Releases 第 2 页，2.29.7-1 → 2.30.3-1 | 已检查 | 无当窗正式 release |
| SRC-HF-TRANSFORMERS | GitHub Releases 5.4.0 → 5.5.0 → 5.5.1 | 已检查 | 缓存接口限 exact version，不请求先前受限 HF URL |
| SRC-KSERVE | Releases 第 2 页，0.17.0 → 0.18.0-rc0 | 已检查 | 无当窗正式 release |
| SRC-RAY | Releases 第 2 页，2.54.1 → 2.55.0 | 已检查 | 无当窗正式 release |
| SRC-MCP | Releases 2025-11-25 → 2026-07-28-RC | 已检查 | 不代各 SDK/connector 发行 |
| SRC-MLCOMMONS | 04-01 [结果轮次原稿](https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/)与一个 exact v6.0 提交的 Interactive log，03-24 规则分开 | 已检查 | 不采用厂商跨设备速度，不把 03-24 GPT-OSS 规则重列 |
| SRC-TENSORRT-LLM | 旧周 Infra 明确缺段与实际 RC 语义变化触发；release API rc9→rc10→rc11 | 已检查 | 仅 rc10 受影响的输出契约，不扫普通 PR |

## 3. 候选与判断

这些是本周新增的发行、工具系统、测量证据；旧归档原表不迁移到当前 V3 表。表中得分为 Design Delta + System Reach + Durability；同一项目的 vLLM 或 FlashInfer 两次发布各只计一个家族分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.19.0](https://github.com/vllm-project/vllm/releases/tag/v0.19.0) | 2026-04-03 | 抢占前 connector 化交接的等待粒度，以及同家族 [v0.18.1](https://github.com/vllm-project/vllm/releases/tag/v0.18.1)（2026-03-31）SM100 后端回退/精度与路由的兼容边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：区分 exact release 所保证的边界，不泛化未完成的逐块触发 |
| [DeepSpeed v0.18.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.9) | 2026-03-31 | SuperOffload 将任务交给 CPU worker 时保留 optimizer group 和 state subgroup 两套身份；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 Offload 的工作集问题](../../../../books/part-04-training-system/41-deepspeed.md#offload-的工作集问题)，实际正文已写、非写入者读回通过 |
| [TensorRT-LLM v1.3.0rc10](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc10) | 2026-03-31 | 不主动设定 normalization 时改变默认 logprob，兼容性依赖 API/consumer；2 + 2 + 2 = 6 | 深入完成 | 仅报告：RC 中与具体 path 绑定的默认值变化 |
| [Spaces: A CLI Built for Humans and Agents](https://mistral.ai/news/spaces/) | 2026-03-31 | 交互、非交互输入共用操作核心，registry 与导出 context 分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：工程案例，非通用权限或自主部署保证 |
| [METR: Fine-tuning experiments on CoT controllability](https://metr.org/blog/2026-04-01-fine-tuning-cot-controllability/) | 2026-04-01 | 可见 trace 的指令服从率不是后训练不变量，不能替 monitor 安全评估；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reasoning-trace-是独立的安全评测对象) |
| [MLPerf Inference v6.0 results](https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/) | 2026-04-01 | 把按更紧 token deadlines 约束的 Interactive 试验实际落到可读结果及日志；2 + 2 + 2 = 6 | 深入完成 | 仅报告：本轮受控提交证明的是特定场景有可核合格点，非新的性能定律 |
| [Transformers v5.5.0](https://github.com/huggingface/transformers/releases/tag/v5.5.0) | 2026-04-03 | 原生递归/Attention layer cache 统一到 cache composition 的接口，却保留不同序列语义；2 + 2 + 2 = 6 | 深入完成 | 仅报告：本版本迁移边界，不把单库接口改造成一般模型结构 |
| [FlashInfer 0.6.7.post1 / post2](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.7...v0.6.7.post2) | 2026-04-03 | 跨 worker 取用的产物须完成校验后再交接；[post2](https://pypi.org/project/flashinfer-python/0.6.7.post2/)（2026-04-04）在特定 paged attention launcher 传递实际的 K/V scale strides；2 + 2 + 1 = 5 | 深入完成 | 仅报告：核这两个版本的正确性与兼容性修正，不扩到通用量化策略 |
| [Mind Lab — Intent–Capability–Behavior](https://www.mindlab.im/updates/openclaw-skill-security-intent-capability-behavior-consistency-framework) | 2026-04-03 | 将技能声明、实际授予的能力、观测行为分开，并按审查阈值对照静态筛查；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖 — `PLATFORM-SECURITY`，[Ch72 技能声明与行为分别审计](../../../../books/part-06-ai-infrastructure/72-security.md#skill-描述与可执行行为必须独立审计) |

## 4. 证据与知识整合

### [vLLM v0.19.0](https://github.com/vllm-project/vllm/releases/tag/v0.19.0)

v0.18.1 直接改变相对 v0.18.0 的兼容默认：SM100 MLA prefill 回到 TRT-LLM，Renormalize routing 不用 monolithic TRTLLM MoE，修复 Qwen3.5 FP8/Blackwell 特定 E8M0 精度退化。发行说明是具体组合的兼容/纠错，不是所有 Blackwell 路径都更快或其他精度问题消失；没有同批次全面基准。

v0.19.0 的 Core Highlights 与 [#34805](https://github.com/vllm-project/vllm/pull/34805) 是两个证据层：接口让 runner 在 forward 前送 connector 自己的 metadata，并允许多个 connector 各处理自己的数据；接口注释要求在可能覆盖请求/驱逐 block 所在地址前交接。**实际 stock host offloader 在这个标签仍用 `preempted_req_ids` 生成 `reqs_to_flush`**；`handle_preemptions` 启动待交的 store，然后只等待这些请求相关 job。不能推出没有整请求抢占时也对每个 evicted block 独立等待，不能从 general/hybrid 支持推所有后端等价，也不把 W12 已报告的 0.18 等待命中后才准入 CPU 写回策略重计。旧方式请求级粗调度便于追踪；移交粒度变细仍需安全检查完成事件，可能把复制等待放到 critical path。原书 [Ch50 分层数据面](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面) 已按 layout、policy、connector 与 scheduler 分责；本例只写发行边界。

### [DeepSpeed v0.18.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.9)

此处深入的是 [#7906](https://github.com/deepspeedai/DeepSpeed/pull/7906) 的实际影响及 v0.18.9 固定 tag 的 [`superoffload_stage3.py`](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.9/deepspeed/runtime/superoffload/superoffload_stage3.py#L166-L183)、[`superoffload_utils.py`](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.9/deepspeed/runtime/superoffload/superoffload_utils.py#L95-L143)。CPU worker 建立与主优化器对应的 group，`param_group_id` 保证学习率等设置来自正确 group，`sub_group_id` 则标示子组 step/rollback 的对象；工作消息和实际 `UPDATED_PARAM` 回包都携两者。exact tag 接收参数和梯度、使用 worker 的本地 staging buffer 并返回结果，不能把原 PR 系列中的原地更新或少复制实现嫁接给发行版。同步路径、小工作集与显式完成检查仍是核对/回退手段，成本包括队列、缓存、结果交接及回归。release 中 AutoTP checkpoint、HF `tp_plan`、Muon/ZeRO-3 与 AutoSP 是其它同时发布的变化，不能从这条修复推出这些功能互相兼容、全局 checkpoint 恢复、数值等价或训练必然收敛。现有 Ch41 已写 working-set 与异步完成，缺的是组/子组身份的实质分责；本轮只落实这一点。

实写在 [Ch41「Offload 的工作集问题」](../../../../books/part-04-training-system/41-deepspeed.md#offload-的工作集问题)末段、单卡 Placement/Recompute 之前，标记 `SF-2026-DEEPSPEED-0-18-9-SUPEROFFLOAD-GROUP-IDENTITY`。写入者 `/root`；非写入者 `w14_recover` 按精确发行 tag 读回新段及直接两侧：接续原 buffer 生命周期，再区分超参组和 step/rollback 子组；没有把原地更新、完整恢复或性能写成事实，下一节原单卡放置论证未被接管。Books 写后核验通过，周报独立验收仍由非作者做。

### [TensorRT-LLM v1.3.0rc10](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc10)

这是 prerelease；API Highlights 明确 breaking。[发布关联 #12366](https://github.com/NVIDIA/TensorRT-LLM/pull/12366)在 Executor/绑定、`ModelRunnerCpp` 和对应 Triton backend 把 `normalize_log_probs` 的默认与显式配置对齐，默认 `false` 并继续保留显式开启能力；绑定测试也改变默认期望。使用上版默认且消费阈值、重排或校准分数的调用方应以同一输入、候选和温度分别复核旧新设置，不宜混成同一分数尺度。`false` 不等于输出未处理 logits，不取这个改动替其它 runner/API 的概率语义、输出逐 bit 等价或吞吐。发布同时列出可重用 KV 容量计数与 model/backend 支持变化，本次不拿这些并列条目给 logprob 行为背书。

### [Spaces: A CLI Built for Humans and Agents](https://mistral.ai/news/spaces/)

作者工程文从 TUI 在非交互调用中卡住的反例开始。`Every prompt is a flag in disguise` 把必备输入从 TUI、显式参数、可解析默认值接到同一语义执行路径；缺参数失败而不等 stdin。`Structured Data` 用一份插件 registry 给人和机器分别渲染，`Teaching Agents` 提供由工具写出并在变更后更新的 context，`Implicit State` 暴露配置路径以减少隐藏 CWD。部署博客样例仅是一次厂商自用观察；没有随机对照、失败总体、权限分布、重试或机器运行配置。静态快照会过期，显式输入也不授予副作用权限，部署仍需独立批准与回退；保持为工程例，不用产品路径代替 [Ch78 工具语义](../../../../books/part-07-agent/78-tool-calling.md) 或平台控制面。

### [METR: Fine-tuning experiments on CoT controllability](https://metr.org/blog/2026-04-01-fine-tuning-cot-controllability/)

作者标为审查程度低于正式 Research 的 Note。`Summary`、结果图及 `Limitations` 比较四个被测推理模型的 base 与调整后版本：代理可控性在其自称 OOD 的评估均值 2.9%→8.8%，但训练与测试任务结构有部分共性，去除一个高度重叠类型后差距缩小，不能理解为清洁无重叠的跨任务因果证据。绝对率仍低，不证明真实监测失效，也没度量同一 monitor 的误报、漏报或多轮实际 effect；不保留任何优化/攻击配方。对防御评价的有限含义是：模型更新后应把代理、真实风险检出和外部行为分开回归。Ch66 `Reasoning Trace 是独立的安全评测对象` 已绑定 trace 与最终输出、monitoring 与 controllability 分账，并防止由低代理分数批准安全。

### [MLPerf Inference v6.0 results](https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/)

04-01 是结果轮次公告；[03-24 规则](https://mlcommons.org/2026/03/mlperf-inference-gpt-oss/)已另由 W13 处理，不能把 GPT-OSS 的准确性/性能分账或 DeepSeek-R1 Interactive 的规则首发再记一遍。仅核 [v6.0 Closed NVIDIA GB300 NVL72 / DeepSeek-R1 Interactive 的该次性能日志](https://github.com/mlcommons/inference_results_v6.0/blob/4d3916ac9cf474b679cdfcf492d43a0559418ad1/closed/NVIDIA/results/GB300-NVL72_GB300-288GB_aarch64x72_TRT/deepseek-r1/Interactive/performance/run_1/mlperf_log_summary.txt)和同一提交的[独立准确性输出](https://github.com/mlcommons/inference_results_v6.0/blob/4d3916ac9cf474b679cdfcf492d43a0559418ad1/closed/NVIDIA/results/GB300-NVL72_GB300-288GB_aarch64x72_TRT/deepseek-r1/Interactive/accuracy/accuracy.txt)（4,388 样本）。性能日志的实际 `Scenario` 写 `Server`，但路径、README、实际参数把它识别为 Interactive 提交，而不是普通 Server 口径；其目标 TTFT 1.5s、TPOT 15ms，日志记录该次运行 `VALID`。资格只属于固定模型、场景、测量工具和此系统，不把官方允许受限 speculation 改成所有提交都使用，也没有 matched 开/关 speculative decoding 或同硬件的两种场景因果对照。公告还允许使用 serving-style 的 LoadGen++，这个运行日志不证明该提交使用它，也不保证两套工具跨请求一致。性能日志与独立准确性是同一配置下分设的两支，不是同遍单次保证；不据此写跨厂商排名、生产 SLO 或为 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 新造一个准则。

### [Transformers v5.5.0](https://github.com/huggingface/transformers/releases/tag/v5.5.0)

release `Breaking changes` 与 [#44950](https://github.com/huggingface/transformers/pull/44950)区分全递归层、Attention/Mamba 交替层、同层两类状态。递归 cache 是与序列增长无关的状态，进入 `StaticCache` 和 `DynamicCache` 不等于同层 Attention 的序列维也固定；后者仍按自身合同读取 seq-length/mask-size。原公开的 `MambaCache` 等直接调用路径有迁移边界，不能从旧类名假定原径仍在，也不能从提交者的可 compile 声明推生产 serving 引擎已支持所有混合模型/硬件。实际合同时要同时核 cache composition、mask 对象、模型 version 与调用方读写；本文只采用接口行为，不采用模型成绩或 CUDA Graph 的端到端性能。书稿已有 [Ch22 的表示与状态模型分工](../../../../books/part-02-model/22-long-context.md)；本版本的类迁移留在报告。

### [FlashInfer 0.6.7.post1 / post2](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.7...v0.6.7.post2)

[post1 tag 差额](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.7...v0.6.7.post1)在 `jit/cubin_loader.py` 统一读取并按校验值检查 cubin/头文件等产物，在调用处核验链接后的头文件，且增加并发模块编译回归用例。这说明产物缓存命中、头文件正确与编译可用不是同一件事；不声称此版已经解决所有并发链接竞争，也不把窗外 post3 的修复算进来。[post2 tag 差额](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.7.post1...v0.6.7.post2)中 TRT-LLM 的 paged context/decode launcher 分别从存在的 K/V block-scale 张量读取 HND 的 head/page strides，传给 runner，而不再凭 K/V 值张量的 layout 推出 scale 的 layout。量化附带数据可随另一个 view 交接，kernel 调用方因此需要确认两者 layout；不能外推到其余后端、任意 dtype、所有 stride 或吞吐。与 [W13 的 PDL 构建边界](../2026-W13/README.md#flashinfer-v067)是不同事件；只采用必要代码及回归存在，不声称运行过 GPU 测试或改变 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的长期设计。

### [Mind Lab — Intent–Capability–Behavior](https://www.mindlab.im/updates/openclaw-skill-security-intent-capability-behavior-consistency-framework)

官方新域保留 04-03 公布字段及 §§2–4 方法。声明描述不是权限，安装时实授权限也不等于运行效果；因此审计可比较三者是否一致，而不是由自述或静态扫描直接判定可放行。作者的防御评估混合合成风险案例与良性对照，将中、高风险都计入筛查阳性；中风险是需复核的升级带，不能把这类召回解释为拦截率或真实运行时检出。报告不采用原始攻击样本、实现细节或生产安全保证。Ch72 已明确对比技能自述、实际能力和可观测行为，原文作为受限例证，不另写 Books。此次只重开 §5 原列的具名 04-03 正文缺口，其余八个家族复用原验收。

## 5. 缺口与下一步

**本窗终态保留项：** 以下缺段和必要材料不足不用于正面证据、Books 或无遗漏判断；只有满足各条精确条件才定点重开。七份已验日报不重抓。

- 既有 Daily 明确的历史目录、多日分页、具名公告身份、来源受限及中心结论争议均照各日 §5 原身份、影响和重开条件保存；[日复用表](./_sources/DAILY_REUSE.md)逐一链接。只有官方带日期窗口清单或该家族精确原件可重开，晚发现窗外材料只归真实日期。旧 04-05 事件与旧宽推荐/审稿交叉索引不触发增量复扫。
- 机构存档缺段：Ai2 需要同时能确定开放模型/评估/Agent 范围和 03-29～04-04 首公开日期的官方历史切片；SSI、AMI、Recursive 需要各自有日期的目标周官方目录或原公告；Thinking Machines 需要 Connectionism 的目标历史切片，News 不代；Reflection Blog 可证范围与被停止 Newsroom 分开。Hunyuan、Physical Intelligence、Reflection Newsroom 及此前受限精确 OpenReview/HF 不请求、重试、绕行、替代或委派；需要合法获得的独立官方原件再定点复核。这些来源限制不作无遗漏或零命中。
- Mind Lab 04-03 的旧域原请求 404 如实保留；同家族正文已从当前官方目录精确恢复，只解除该具名正文限制，不授全目录覆盖。
- 原 [冻结对象](./_sources/LEGACY_ARCHIVE.md)的 “Backdoor Attacks on Decentralised Post-Training”（旧记 03-31）仍无可用 primary ID/防御侧原文证据；只接受具名作者、精确版本、可定日官方原件和与授权评估有关的必要描述，不采攻击复现。旧 “Cactus”（旧记 04-05）位于当前周窗外，原样保留而不重开、不改日期评分。两者不授本窗正面证据。

## 6. 复核

复核者：`root`（原周报告作者 `w14_recover`；FlashInfer 增量由独立 `w17_recover` 复核）

结论：通过

核七份 Daily 的日窗复用、27 旧评分行与两个旧身份的原档冻结、29 个周频入口、实际触发及八个增量家族。核正反例：vLLM 接口意图不等于 stock 的整请求等待覆盖每个 evicted block，区分兼容回退与性能保证；DeepSpeed 精确标签仍传回更新结果，未把 PR 过程中的共享载体写成发行标签的原地更新。Ch41 的两类逻辑身份已实写，`w14_recover` 在该段非写入者回读中核了相邻语义与版本。TensorRT-LLM 核 RC 受影响接口，Transformers 分开递归状态和 Attention 序列，Mistral CLI 不扩成权限保证；METR 只支撑受限代理与防御评估分账。核 MLPerf 轮次原稿和精确提交的场景阈值/合格日志，去掉未绑定全部可比条件的性能数字。

独立遗漏抽检发现只看主发行列表漏掉 FlashInfer 两次包发布；`w17_recover` 逐一复查 PyPI 最早文件时间和三个标签差额，确认前两个版本的产物/scale-layout 区别，后续链接竞争修复为 04-06 窗外。具名排除和原日证据按各自身份复用，不重扫未触发附录。§5 不是无遗漏声明。V3 格式及一致性、局部链接与空白检查另行通过，不替代这些语义判断。

具名增量复核：`w17_recover` 独立回读恢复后的 Mind Lab 原件及 Ch72 相邻正文，核 04-03、三层责任、良性对照与中／高计入筛查阳性的口径，纠正“召回即送审／拦截”的不精确措辞；仅通过这项标准审阅，不重做此前验收。
