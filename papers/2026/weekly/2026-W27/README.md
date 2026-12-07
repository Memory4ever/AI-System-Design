# Weekly Research — 2026-W27

**规范：** V3
**窗口：** 2026-06-28 ～ 2026-07-04
**窗口说明：** 按 2026-11-22 缺周恢复、复用已验 Daily 且不移动既有候选日期的授权，按本窗七个北京时间自然日检查新增。[旧 ISO 周档](./_sources/RESEARCH.md#冻结旧档)的 2026-06-29～07-05、原身份、日期、原评分及有效证据保持原样；旧 Gate 不作为当前验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:15:09+08:00

## 1. 结论

同一台机器上可见的设备，与某个 worker 实际绑定的设备，是两份不同的资源合同。vLLM 本周开始显式表达后者；Ray 的 placement group 则把“同一拓扑域”从首次放置延续到部分故障后的补位。Transformers 的模型导出/编译改动，和 MCP 预发行 SDK 的升级，分别说明框架内部 ABI、包版本与远端协议版本也不能用一个版本号代签。

新增周级候选 **8 个家族**，5 个已完成必要的深入审阅、3 个已完成标准审阅。两项实写并经非写入者读回：Ch63 的同域恢复与 Ch50 的设备身份。其余以版本事实、有限实验或已有知识覆盖处理。不重跑七份已验 Daily，也不把它们或旧档评分直接相加；实际查到的来源边界、历史切片和精确证据限制见 §2／§5。

## 2. 来源覆盖

实际日窗、原来源、独立回执和具名保留见[逐日复用](./_sources/RESEARCH.md#七个日窗)。发行采用各 tag 自己的公开字段；[周频原字段和停止点](./_sources/RESEARCH.md#周频入口与精确事件) 与正文同步，不以安装包首次上传、commit、tag 名或相邻发布回填日期。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用各日 Research 和具名对照；GeneBench-Pro 的旧身份只冻结，不延伸生物材料 | 已检查 | 限日报的公开日切片，不采用暂缓方向的材料 |
| SRC-ANTHROPIC | 复用各日官方 Research 已见日切片和具名披露，见各日 §2 | 已检查 | 防御性边界以日报为准，不补对抗附件 |
| SRC-GOOGLE-AI | 复用 DeepMind June/July 卡和 Google Research Blog 月片；TabFM、Omni/Nano 的版本与时间分账 | 受阻 | Publications 06-28～07-03 的日级历史片，见 §5 |
| SRC-META-AI | 复用官方 Blog 两页及 06-29 Brain2Qwerty 的范围排除 | 受阻 | 06-29 的完整历史 Publications 片不由 Blog 替代 |
| SRC-QWEN | 复用日级官方 Blog/发布切片及 Qwen Code 07-02 产品更新判定 | 已检查 | 明示范围内的技术发布，不以产品周更判定内部机制 |
| SRC-DEEPSEEK | 复用日级官方 Research/News 与具名项目记录 | 已检查 | 正式官方片，普通仓库提交不补扫 |
| SRC-MOONSHOT | 复用日级 Platform Blog 与 GitHub 具名记录 | 已检查 | 已见技术片和身份，不扩大为组织全量历史 |
| SRC-TENCENT-HUNYUAN | 仅复用日报已获材料和原停止说明；不发新请求、不绕行 | 受阻 | 07-04 历史目录明确缺段；以各日 §5 为准 |
| SRC-ZAI | 复用各日 Research 月段及 release note 的具名条目 | 已检查 | 限原可见目录和具名版本 |
| SRC-BYTEDANCE-SEED | 复用技术 Blog 与 Papers p1 的 07-06→07-01 MSQA→06-30 Seed2.0→06-19 片 | 受阻 | MSQA 07-01 是否存在对应公开正文仍不明确；Seed2.0 同家族不复计 |
| SRC-BAIDU-ERNIE | 复用官方技术 Blog 日片和具名仓库；见七日报告原停止位置 | 已检查 | 不推断未列历史 |
| SRC-XIAOMI-MIMO | 复用日报官方 Papers/Blog 和 Flash 展示页的具名日期复核 | 已检查 | 无日期展示不能替全历史；07-03 后来实际恢复的路由不标成故障 |
| SRC-MINIMAX | 复用中英 Blog 07-31→06-09/06-01 夹片、及当前 Agent/Code 已见目录 | 受阻 | 06-28～07-03 的旧 Agent Tech Blog 历史段不由新产品目录替代 |
| SRC-ARXIV | 复用七日日报的实际主题、公告/组合日界及具名复核，未重跑检索 | 受阻 | 少数历史分页与具名 v1 日界、早稿或中心争议，按 §5 隔离 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 07-09 Studio→07-08 Robostral→07-02 Leanstral→06-24 Connectors；读 Leanstral 原稿 | 已检查 | 只采用正式证明训练/验证的限定事实，不把报告的成本排序当统一基准 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 当前精选；[Latest offset 12](https://allenai.org/research?o=12) 07-13→06-29 DiScoFormer→06-25→06-17 | 受阻 | 只恢复日期清楚的技术 Blog 和当前精选；旧稿转述不入本周，不能据此签历史 Papers 日片 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22→03-03；[Blog p1](https://bfl.ai/blog) 07-23 技术卡→06-18 G7→06-17 案例→06-04 | 已检查 | 实际列表跨窗；不授未列站点或模型部署能力 |
| SRC-PHYSICAL-INTELLIGENCE | 按原停止未开源、不另发请求、转交或替代 | 受阻 | 需合法提供本周官方原件或限制明确解除 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R→06-03 taxonomy；News 07-21→02-18 | 已检查 | 限公开日期卡 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07-26 合作→2025-07-03 更新 | 已检查 | 限公开有日期条目，不推断内部进展 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 2026-10-05 Beam→2025-08-09 | 受阻 | Blog 不代已停止的 Newsroom，不以替代方式复查 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见列表止 03-10 官方 launch | 已检查 | 限公开日期；不推断未公开工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-10→05-11；[News](https://thinkingmachines.ai/news/) 07-15→06-30→05-19，读作者协作原稿 | 已检查 | 限清洗和对照条件，不将内部六任务外推为行业基准 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 的精确题名／链接边界：07-12 Verifiers v1→07-06 Algorithms layer→06-22 RL at 1T | 已检查 | W28 按原 href 分开同一目录的三条卡；本周仍无新事件，不移动 06-22/23 老稿和发版 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-06→07-05 Sheaf→07-04 BBO→07-03 人事；两篇宣传页与精确论文身份对照 | 已检查 | 报道同一 ICML 稿不变首公开，未见同窗技术修订 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 的 06-11 早期结果卡和 05-13／14 公司新闻；沿当前目录无本窗新增技术卡 | 已检查 | 只记录可见目录，不重开 W24 精确 API 或用博客卡补证早稿 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 07-16 REPL→06-07 Preview；最新 07-21 V1 分开 | 已检查 | 不按产品版本向早期倒写；不触达已停止 HF 精确页 |
| SRC-SAND-AI | [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无正式卡；[MagiAttention p1](https://github.com/SandAI-org/MagiAttention/releases) 09-15 v1.1.2→05-21 v1.1.1 | 已检查 | 只覆盖主题内公开 release，不等于浏览组织普通提交 |
| SRC-EVERMIND | [官网](https://evermind.ai/) 技术/产品博客 06-26 Skill Hub→07-14 LangGraph 间有 07-03 两篇记忆导读；[EverOS p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 07-07 v1.1.1→06-24 v1.1.0 | 已检查 | 导读、既有接口示例不证明新算法；不请求此前受限递归树 API |
| SRC-METR | [Research](https://metr.org/) 07-21→05-19；Blog/Updates 07-28→06-26、[Notes](https://metr.org/notes/) 07-08→04-21 | 已检查 | 仅公开日期显式的研究切片 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.13.0（07-09）→v2.12.1（06-18） | 已检查 | 稳定 release 夹窗；构建时间不是发布 |
| SRC-MEGATRON-LM | [Releases p1/p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core_v0.18.2（07-21）→core_v0.18.0（06-23） | 已检查 | 限 core/同入口 alpha 卡；未打开此前受限 PR |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases) 0.19.3（07-23）→0.19.2（06-17） | 已检查 | 不扩普通 PR |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) 0.9.0（08-14）→0.8.0（06-01） | 已检查 | 依赖公告不作本项目发布 |
| SRC-VLLM | Releases p2 v0.25.0（07-12）→v0.24.0（06-30）→v0.23.0（06-15）；只深查实际接口变化 | 已检查 | 不把发行包含的每个模型、kernel 和 PR 当独立首发 |
| SRC-SGLANG | [Releases p1/p2](https://github.com/sgl-project/sglang/releases) 0.5.15（07-11）→0.5.14（06-27） | 已检查 | 06-26 UTC 的正式发布转日后仍是 06-27，窗外 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) 3.8.0（08-29）→3.7.1（06-18） | 已检查 | 编译语言，不用推理服务同名版本替代 |
| SRC-FLASHINFER | [v0.6.14 原 tag](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.14) 与 PyPI；0.6.13→0.6.14→0.6.15 | 已检查 | 只深读当窗的形状/运行时、已具名正确性和兼容边界 |
| SRC-NCCL | [Releases p1](https://github.com/NVIDIA/nccl/releases) Core 06-05→08-11、Python wrapper 06-12→08-12；EP 06-09 | 已检查 | 分账、无本窗核心 release；不打开此前受限递归树 API |
| SRC-HF-TRANSFORMERS | Releases p2 末 5.13.1→p3 首 5.13.0→5.12.1；只深查公开模型/运行时 ABI 变化 | 已检查 | 不以此替代此前已停止的 HF 精确材料页 |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) 0.18.1（07-15）→0.19.0（06-14） | 已检查 | 按各发布物时间，不按版本数值排序另设窗口 |
| SRC-RAY | Releases p1 末 ray-2.56.0、相邻 2.56.1（07-18）及 p2 首 2.55.1（04-23）；定点核 2.56.0 | 已检查 | 只作指定发行与必要实现结论 |
| SRC-MCP | 规范 Releases 的 05-29 RC → 07-29 北京 GA 之间无同窗规范 tag；独立官方 Blog 06-29 有四 SDK beta 公告 | 已检查 | beta 支持 RC 不是 GA，也不证明交叉 SDK、代理或生产可用性 |
| SRC-TENSORRT-LLM | [Releases p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) 06-24 rc19→06-30 rc20→07-16 rc21（北京）；复核 rc20 后端、请求兼容和具名正确性 | 已检查 | 仅 RC，不把下一版的实际移除倒写进 rc20；不触达此前受限 #13815 |
| SRC-DEEPEP | 由 vLLM v0.24.0 DeepEP V2 接入触发：[上游 Releases](https://github.com/deepseek-ai/DeepEP/releases) 可见 v1.2.1 与 vLLM [该版集成记录](https://github.com/vllm-project/vllm/pull/41183) 分开 | 已检查 | 下游用到 V2 不给上游发行或性能自动标 06-30 |
| SRC-OPENREVIEW | 复用 [07-03 SELR](../../07/03/README.md#5-缺口与下一步) 精确停止；Sakana 两条只看作者原稿和[会期](https://icml.cc/Conferences/2026/Dates) | 受阻 | SELR 精确 forum/API 不重开；ICML 正会 07-07～09，无本周会期触发全会议扫描 |
| 表外：[NVIDIA Technical Blog / Secure Workspace](https://developer.nvidia.com/blog/how-to-govern-autonomous-agents-in-enterprise-ai-factories/) | 与旧档为同家族；只核作者防御架构和凭据/审批/审计职责、[Ch84](../../../../books/part-07-agent/84-agent-platform.md) | 已检查 | 参考架构及当前文档不证明 06 月实际部署或完备威胁覆盖 |
| 表外：[TensorRT Edge-LLM](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases) | 定点核同旧候选的 v0.9.0，区间 v0.8.0→v0.9.0→v0.9.1 | 已检查 | Edge runtime 不是 `SRC-TENSORRT-LLM`，只核原版本支持和变更，不泛扫其 GPU 服务发行 |
| 表外：[PMLR Vol. 336](https://proceedings.mlr.press/v336/) | 定点复用 07-02 日报中的 Random Reshuffling 2606.32005 同标题正式版核日 | 已检查 | 只处理这一早正文/日界，不作卷或会场全量复查 |

其他按需入口未出现具名当窗触发；目录、会期和普通依赖不构成发布同件。未扩展到所有 PR 或会议评审。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MCP：四 SDK 的 2026-07-28 RC beta](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/) | 2026-06-29 | 规范文本的变更与 transport 启用可分别推进；各语言的默认选路及协商回退不同；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖 — `AGENT-MCP`，[Ch83 请求合同与版本迁移](../../../../books/part-07-agent/83-mcp.md) |
| [Ray 2.56.0](https://github.com/ray-project/ray/releases/tag/ray-2.56.0) | 2026-06-30 | Placement group 可在同标签拓扑域内跨节点，但部分修复仍受原域约束；2 + 2 + 2 = 6 | 深入完成 | 整合 — `PLATFORM-GPU-SCHEDULER`，[Ch63 碎片与拓扑](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生) |
| [vLLM v0.24.0](https://github.com/vllm-project/vllm/releases/tag/v0.24.0) | 2026-06-30 | 外部进程可见的 GPU 与 vLLM 给 worker 分配的 GPU 不再由同一内部环境改写承担；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-VLLM`，[Ch50 V1 进程与执行职责](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) |
| [Thinking Machines / Bridgewater：专家判断](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/) | 2026-06-30 | 用同训练集上模型/初标分歧筛出要专家复核的条目，再以留出集验结果；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 — `TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) 区分复核优先级和真值 |
| [TensorRT-LLM v1.3.0rc20](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc20) | 2026-06-30 | 明确 legacy backend 最后一版支持，并使客户端模板权限从隐式接收转为 server opt-in；缩小 teardown 与 slot 正确性范围；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — RC、弃用与版本限定的默认值/修复，不另写长期机制 |
| [Mistral Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) | 2026-07-02 | 编译反馈的单命题环境之外另训练仓库级多轮证明，并把判定绑定给独立检查器与推理预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 组合应用支持所披露的 Lean 任务，不单证新 RL 算法或普遍 verifier 可靠性 |
| [FlashInfer v0.6.14](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.14) | 2026-07-02 | 受限 GDN kernel 让批维成为运行时参数、恢复状态写回已分配的 slot；另限定 Hopper FP8 KV 的内核输入合同；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 这些精确后端约束不改变 Ch49/48 的通用编译身份和状态提交机制 |
| [Transformers v5.13.0](https://github.com/huggingface/transformers/releases/tag/v5.13.0) | 2026-07-04 | 标准化层、mask/cache 和 hybrid-attention 的构造配合图导出；修复 Gemma 局部图像掩码并改变特定内部接口；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 可复现性和 ABI 改动限所指模型、tag 和执行边界 |

## 4. 证据与知识整合

### [MCP：四 SDK 的 2026-07-28 RC beta](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/)

公告的[原始元数据](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/blog/content/posts/2026-06-29-sdk-betas-for-2026-07-28.md)是 06-29 09:00 UTC。“Your existing server keeps working”“What beta SDKs implement”及各语言迁移段把包选型、线上的协议启用和已有客户端三者分开：当时 TypeScript/Go 须在 HTTP transport 显式启用新版，Python v2 在同端点答新发现和旧初始化，C# 预览 HTTP 默认走新模式。包可以是新版 API 断点而线上的旧请求仍支持，反过来一个冻结的旧 SDK 也不会因规范标签公布而自动支持新请求契约。要求部署验收分别记录 exact SDK、transport 配置、client/server 协商结果与 fallback；这里没有做网关、跨语言、已有工具 effect 或重试的运行矩阵，不能把公开 beta 当生产已兼容。旧规范下的握手仍是兼容路由，不是新无会话规范把 session 语义偷偷带回来。

[Ch83 的已有正文](../../../../books/part-07-agent/83-mcp.md)已区分两代协议的状态归属、显式 opt-in、向旧握手退回与生产前的 capability/兼容门。四 SDK 当天的不同缺省值属版本事实，留在报告，不再写成恒久的 SDK 对照表。05-29 规范 RC 与 07-28 UTC 稳定规范均不移动到本周。

### [Ray 2.56.0](https://github.com/ray-project/ray/releases/tag/ray-2.56.0)

Release 的 Ray Core 指向 GPU-domain-aware placement group。旧的节点级 PACK 只是在候选节点上选布局；这条分支先将候选节点按 selector 所指的标签值分组，再在合适的域内对 bundles 执行节点级策略。[精确 GCS L57–112](https://github.com/ray-project/ray/blob/ray-2.56.0/src/ray/gcs/gcs_placement_group_scheduler.cc#L57-L112)记录选择结果，只在 `AllUnplacedBundles` 时清空已有域。[调度参数 L518–546](https://github.com/ray-project/ray/blob/ray-2.56.0/src/ray/gcs/gcs_placement_group_scheduler.cc#L518-L546)传入当前 assignment，[策略 L55–116](https://github.com/ray-project/ray/blob/ray-2.56.0/src/ray/raylet/scheduling/policy/label_domain_bundle_scheduling_policy.cc#L55-L116)剔除其他域，若该域总体资源不够则返回 infeasible，而非把余下的一小部分跨域迁走。全失后的重选仍受新域容量和节点级约束，不一定能选到新域。

[发行 tag 的两域回归](https://github.com/ray-project/ray/blob/ray-2.56.0/python/ray/tests/test_bundle_label_selector.py#L382-L443)用合成 GB300 labels 和 CPU bundles：只删 rack-1 一节点时有带空位的 rack-2，但 placement group 仍为 RESCHEDULING；所有 rack-1 bundles 均未放置后才在 rack-2 完成。没有运行这个用例、没有测 GPU/fabric，也不把 group 重新放置当作 checkpoint、ranks 或在途任务恢复。无同域要求的小作业仍可用常规 pack/spread；域硬约束会多等、不见得更高利用率。[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)在首次拓扑筛选与具体通信组映射之间新增这一恢复状态，已由非写入者实际核原代码、原测试和前后正文。

### [vLLM v0.24.0](https://github.com/vllm-project/vllm/releases/tag/v0.24.0)

Release 的 Device selection change 与 [#45026](https://github.com/vllm-project/vllm/pull/45026.patch) 不再以引擎内部改写 `CUDA_VISIBLE_DEVICES` 表达 worker 选卡。固定顺序且有独占环境时，三种编号可偶然相同；跨容器、NUMA/NIC 亲和或外部选卡时，这个假设会错绑。精确版 [Platform L275–328](https://github.com/vllm-project/vllm/blob/v0.24.0/vllm/platforms/interface.py#L275-L328)从逻辑编号查物理分配，再从当前进程可见环境查 ordinal；匹配不到物理设备就失败。[GPUWorker L273–314](https://github.com/vllm-project/vllm/blob/v0.24.0/vllm/v1/worker/gpu_worker.py#L273-L314)发布分配的是拓扑用映射、传 CUDA API 的是 visible index。这不是解除容器/调度器的可见集，也不是把物理 ID 硬传 `cuda:N`。

检查配置时须一起记录 `device_ids`、local rank、物理分配和实际进程可见集；[Engine Core L179–206](https://github.com/vllm-project/vllm/blob/v0.24.0/vllm/v1/engine/utils.py#L179-L206)还区分 DP shard 与 TP/PP 子 worker，不能把同一个 rank 直接跨进程解释。未运行 ROCm、Ray 或跨节点组合，不授所有设备后端兼容，也不把发行的 DeepEP / DFlash / MRv2 功能名单变成独立基准。[Ch50](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界)的 V1 进程分责后已补 narrow 段，非写入者已对照接口、worker 和两侧正文读回。

### [Thinking Machines / Bridgewater：专家判断](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/)

作者的 *Training dataset construction / Training recipe / Results* 把限制说清：先在供应商非专家标注数据上训练一个筛查模型，再用同一训练集找模型/初标不一致，送专家改标；最终评价另用 holdout。分歧用于排复核的队，不是训练集内的预测就能越权变更标签，亦不能发现模型和初标一致地犯错。六个私有任务的分类与过滤，受限于投资团队对“相关”和“有用”的标签标准；未见等专家工时随机复核对照或被漏的同错率，不能把发布表中 Qwen3-235B 训练增益归因于这道清洗。消融还改变混批、CISPO、on-policy distillation 与教师晋升，有限的是对应该任务群的结果，不泛化到行业决策或训练成本。

[Ch27](../../../../books/part-04-training-system/27-data.md)关于模型分歧只是送核信号、覆盖与真值另由人核参考控制的既有正文（人核参考与模型标注分开，及按 disagreement＋coverage 排序）已承载这个判断。这里保同训练集分歧作为特定节省复核预算的实现例，不另写通用机制。

### [TensorRT-LLM v1.3.0rc20](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc20)

RC20 仍保 legacy TensorRT backend，并预告下一版移除；[RC21](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc21)自己的 API 列项才指向 Python 模块和测试移除。已有部署须按旧 build artifact 与执行后端看迁移资格，不能把同号 prerelease 当生产可用或假定新后端对原基线数值/性能等价。

这版请求上的 `chat_template` 改成由 server 显式准许，服务端拥有模板选择：[变更 #14646](https://github.com/NVIDIA/TensorRT-LLM/pull/14646)有普通与 disaggregated 路径的默认门；不扩写对抗输入、利用、或把 opt-in 当模板安全认证。实现侧，[teardown #15422](https://github.com/NVIDIA/TensorRT-LLM/pull/15422)给 disagg KV 传输清理/取消加约束，[encoder-decoder 回归 #15461](https://github.com/NVIDIA/TensorRT-LLM/pull/15461)把并行 flush 使用的 fragment 指针缓冲绑定到 batch slot 而不再共用一行。只支持该 RC 的具体生命周期/槽位修正，现有 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)的执行计划和版本身份无需改写；未测取消、故障回收或新旧 backend 组合，也保 release 的 DeepSeek V3/V3.2 暖机与部分 Qwen3 autotune 已知问题。

### [Mistral Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/)

作者稿的训练段区分单命题编译反馈循环和仓库级证明任务：后者有文件与交互环境、辅助引理和上下文压缩，最后以独立检查判定证明，不用 Agent 的自然语言宣称过关。发布稿未披露两环境×算法在同训练预算下的隔离消融；不是 CISPO 首提。PutnamBench 的公开图在作者规定的 Pass@8 里增加每次 token budget，说明同一验证门下，搜索预算能改变成功数；榜单含不同指导、每题预算、系统成本和基线条件，不能用最高点声称普遍 RL 效果或同预算净收益。硬件、重试时延及一致的推理成本口径未完整披露。记为可验证训练与评估的受限发布，不复述可用于攻击复制的内容，不另改书。

### [FlashInfer v0.6.14](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.14)

不是“任意 batch 都用同一个 kernel”：[#3649](https://github.com/flashinfer-ai/flashinfer/pull/3649.patch)在所改 GDN decode/MTP kernels 将 batch 维显式改成编译时动态而不放进编译键，其他布局、dtype、数据步幅和 kernel 变体仍约束制品；[#3502](https://github.com/flashinfer-ai/flashinfer/pull/3502.patch)给特定 BF16 GDN speculative 路径提供状态恢复/写回与已分配的 slot，不从 kernel 写回推导上游接受 token 和请求状态提交。不同职责分别参见 [Ch49 编译资产](../../../../books/part-05-inference-system/49-tensorrt-llm.md#调优结果也是带执行条件的可复用资产)、[Ch48 试探与验证](../../../../books/part-05-inference-system/48-speculative-decoding.md)，本周只记录新版本的执行资格。

同家族的相容/纠错也只取必要差额：[#3694](https://github.com/flashinfer-ai/flashinfer/pull/3694.patch)给 Hopper SM90 的 FA3 MLA 增加特定 BF16 Q + FP8 KV E4M3 和 scale 约定，在 kernel 做转换而非每层写回中间 HBM；不能把基于相同已量化输入的对照等同无量化损失或推理吞吐保证。workspace [#3465](https://github.com/flashinfer-ai/flashinfer/pull/3465.patch)把不同后端会用的 scratch 留出独立区域，换稳定复用但吃实际可用 buffer；MoE A2A [#3371](https://github.com/flashinfer-ai/flashinfer/pull/3371.patch)收回会 hang 的旧 warp-token 策略，不能保证其他 collective 永不 hang。没跑样例，不采用“生产就绪”或 release headline 倍率；对具体可用状态需在模型、精度、后端、批形、负载与 GPU 上重验。

### [Transformers v5.13.0](https://github.com/huggingface/transformers/releases/tag/v5.13.0)

Release 的 Breaking changes 和 HfExporters 分别对应模型侧与导出器，不是加装 exporter 就可把 Python 建模路径原样变成图。[#46738 的变更说明](https://github.com/huggingface/transformers/pull/46738)统一 layer types、mask/cache 构造及 hybrid 层类型；[对应 tag 的 cache 映射](https://github.com/huggingface/transformers/blob/v5.13.0/src/transformers/cache_utils.py#L1077-L1100)分 full/sliding 与线性状态，两类层的 length 与 mask 不能靠假设首层就是全注意力；测试说明仍列编译阻塞模型。依赖内部建模接口或旧 kernel repo 格式的调用方要检查具体迁移，不意味着所有模型能全图编译。Kimi、MiMo 接入是版本事实，不是模型首次公开。

必要的正确性边界：[Gemma 3/4 修复 #46850](https://github.com/huggingface/transformers/pull/46850.patch)将局部窗口限制保留在双向多模态掩码的外层，短窗回归覆盖窗内/窗外位置，因而旧模型结果的可复现性要绑 mask/backend 版本。Gemma 4 所涉及的 global 层行为也须按该路径，不外推到 Gemma 3 或所有图像模型。另 [#46818](https://github.com/huggingface/transformers/pull/46818.patch)是 EP router/FP8 scale format 的版本纠错，不把配置已接受当作当前模型、分片布局或转换输出已验证。登记确切导出模型、后端、内部接口、相同版本输入上的质量/状态对照；本次未运行导出、forward 或 GPU 测试。保版本专属行为，不另扩 Books。

## 5. 缺口与下一步

以下为**本窗终态保留项**，均不用于正面证据、Books、无遗漏或性能／安全保证；仅在取得所需材料后定点重开。

- [七个日窗逐日 §5](./_sources/RESEARCH.md#七个日窗)是已隔离的实际限制，不因周级聚合消失。外部切片限 Google Publications 06-28～07-03、Meta Publications 06-29、旧 MiniMax Agent 06-28～07-03，以及腾讯混元 07-04 具名目录；只收有正式日期与身份的官方旧目录或原正文。混元全源停止维持，不通过替代路线访问。
- [06-30 自然日](../../07/01/README.md#5-缺口与下一步) arXiv 历史分页（原报告的 AI、CV、RO 尾片）只能由目标分页的有效原件恢复；27383／27401／27378／27379／27416、28385／28351、02612／01308／2608.13570 各需精确当期官方公告或作者公开原件来缩紧公开日界，不从旧提交或登记日择一个本周日。Seed [MSQA](../../07/02/README.md#5-缺口与下一步) 只在找到 07-01 已公开的相符正文/版本时重开；不能用晚回填字段替同日正文。
- 已验日报明列的中心命题保留（具体版本、反证和重开材料见[逐日复用](./_sources/RESEARCH.md#七个日窗)）：只接收匹配该命题的作者更正、可复查证明或精确所测版本/实现，不由周报的相邻用例或已采的非争议证据复活。SELR 只待具名当期可用首稿／公开日，原 exact OpenReview 请求继续停止。
- Ai2 Papers：只有现有精选与实际 Latest 切片；若有官方 06-28～07-04 Papers 历史日列表，或具名当期公开正文才定点复查，不用现 Blog 授零。Physical Intelligence 全源、Reflection Newsroom 子入口沿既有停止，未请求、重试、绕行或委派；只有可合法使用的当期官方原件或限制明确解除才重开，Reflection 独立 Blog 的实见卡仍有效。

窗外只记边界：MCP 05-29 RC 与 07-28 UTC GA、以及冻结旧稿里落于当前窗外的当时材料仍属原口径。旧稿挂在后面的三个 August arXiv 身份（2608.20400／2608.20397／2608.21375）不由 owner 或补查日倒填为六月末事件；只有新的具名早正文资格才会改变这一本窗的处理。

## 6. 复核

复核者：`root`（非本周报告作者）；Ch63、Ch50 写后复核：`w27_recover`（非书稿写入者）。

结论：通过

复核七日旧证据复用及具名限制、29 个周频和实际触发、8 个新增家族及原档引用；核三种不同的 MCP 日期（RC 规范、SDK beta、GA）。补查 Core RC20 的迁移与输入许可，未与 RC21 或 Edge release 混同；FlashInfer 的动态 batch 不解开其它编译约束，Transformers 导出与掩码回归仅绑定精确版本。抽查 DiScoFormer、Sakana 两篇已公开稿及 EverMind 明显后置实现的排除；未复查其它无影响普通条目。Ch63 的 Ray 只有全组无落位才允许重新选域，合成测试不测 GPU 网络；Ch50 的 worker 设备身份不会放宽外部进程可见集。两处写后实际非写入者读回详见[回执](./_sources/RESEARCH.md#books-写后读回)。

V3、已引用的局部文档和空白检查通过；§5 的具体保留不纳为正面证据或覆盖保证。
