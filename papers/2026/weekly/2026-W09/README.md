# Weekly Research — 2026-W09

**规范：** V3
**窗口：** 2026-02-22 ～ 2026-02-28
**窗口说明：** 2026-11-22 增量恢复按当前周日～周六 BJT 窗；旧档 2026-02-23～2026-03-01 的身份、日期、评分与有效证据原样冻结，不倒填、不重评。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:43:30+08:00

## 1. 结论

本周最重要的证据是：**随机分配不能修复试验前后的筛选。** METR 在开发者生产率复测中同时遇到招募和选题偏差、分配后任务完成不齐，以及并行 Agent 下的人时口径问题。它支持改变评估合同，不支持采用一个 2026 年生产率数字。Ch66 补了随机分配前后应分别记录的分母；范围与已存在的日志计时段分开。

系统发布还有两条不能从版本名读出的边界：MagiAttention v1.1.0 用新 collective 消费路径替换特定数据搬运方案，仍依赖实际拓扑/后端；NCCL 2.29.7 的 GIN 必须重新编译调用方，旧 LSA 的初步兼容不能外推到 GIN。训练、推理、运行时的变更分别按实际合约验收，不从厂商 release 推线上性能。

[62 行旧评分与证据](./_sources/LEGACY_ARCHIVE.md)冻结；[七份已验 Daily](./_sources/DAILY_REUSE.md)的 507 条原表行是未去重的复用规模，不是本周新增。本轮差额入选 16 个家族，6 项深入、10 项标准；1 项 Books 整合，6 项具体已有覆盖，9 项仅报告。没有新跑实验、基准或生产部署。

## 2. 来源覆盖

只复用七份 Daily 的查收成果，新增扫描限定[周频入口与实际停点](./_sources/WEEKLY_SCAN.md)及[具名日级日期缺口](./_sources/DATES.md)。腾讯混元、Physical Intelligence、Reflection Newsroom 及明确被拒的 OpenReview/HF 请求都未访问、重试、绕行或委派。具名保留不支持零命中，也不支持整个源的可靠性断言。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份官方研究/RSS；复用发布与威胁观察原记录；02-28 公开部署边界不重评 | 已检查 | 限日级实际 RSS/页面范围，更新不回填 |
| SRC-ANTHROPIC | 七份 Research/已核原字段；仅补日级 cue 的 Anthropic 防御声明，BJT 02-24 | 受阻 | 02-28 历史 Research 分页仍未恢复；不影响已有原声明 |
| SRC-GOOGLE-AI | 七份原 Blog/Pubs/DeepMind 实际日期段；Nano Banana 2 复用其已验发布 | 受阻 | Research、Pubs 日级缺段，局部 RSS 非机构全史 |
| SRC-META-AI | 七份动态 Research/原具名作品；PAHF 已证窗前，V-SONAR 版本/日期隔离 | 受阻 | 日期化的 Research 历史段及精确旧稿证据仍缺 |
| SRC-QWEN | 原旧站／新站有界检查和日级有效事件；旧 Qwen3-Coder-Next 日期只冻结 | 受阻 | 新站历史目录壳不证明零事件 |
| SRC-DEEPSEEK | 七份原目录；03-01 日报已恢复官方 Research Index 10 项，对照 02-25 DualPath→06-24 | 受阻 | 定点恢复目录不授未列的 News/技术事件完整 |
| SRC-MOONSHOT | 原平台记录，复用 03-01 的官方 Kimi Research 19 项和 02-09→04-20 跨界 | 受阻 | 已恢复可见 Research 子段；其它历史页非正面覆盖 |
| SRC-TENCENT-HUNYUAN | 仅复用既有 Daily 的原本地范围；遵循停止 | 受阻 | 不重试，不以 EN 可见材料证明 CH 全目录 |
| SRC-ZAI | 原 GLM-5 02-21→GLM-5-Turbo 03-15、有界 release notes | 已检查 | 仅可读历史段，旧 GLM-5 不计新修订 |
| SRC-BYTEDANCE-SEED | 原 API 论文分页与 Blog，World Guidance 日级 arXiv 差额去重 | 受阻 | CUDA/World Guidance 目录回填不能证明同版首公开；历史 Blog 余缺隔离 |
| SRC-BAIDU-ERNIE | 七份日级技术 Blog 02-06→04-15 节点与 ERNIE 原覆盖 | 已检查 | 仅已核目录，不从 git 空列表外推 |
| SRC-XIAOMI-MIMO | 原 Paper 02-03 HySparse→03-13，Blog 无可靠日级 | 受阻 | 需有日期的博客段或确定原稿 |
| SRC-MINIMAX | 原英中主目录 02-12/14 Forge→03-18 M2.7；Agent TechBlog 取实际历史限界 | 受阻 | TechBlog 当前片段不能重建目标周 |
| SRC-ARXIV | 七份题摘/原页/批次，只恢复原记录和 Ai2 具名论文必要身份；[逐条 DOI 复算](./_sources/DATES.md) | 受阻 | 按同日条件确认一组具体身份；非标准公告和未恢复批次仍隔离，非月度重扫 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-11 → 02-04 → 01-27 有界段，无窗内技术卡 | 已检查 | 只可见 News 日期段 |
| SRC-AI2 | [Latest 28–36](https://allenai.org/research?o=27) 03-05 → 02-27 AID；[37–45](https://allenai.org/research?o=36&tags=asta) 02-25 PreScience → 01-27；主题 Papers 补原稿 | 受阻 | AID RAG 行为证据收、PreScience 领域退出；Papers 不是完整日序目录 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→2025-11-25；[Blog](https://bfl.ai/blog) 含 BJT 02-25 的防护评估 | 已检查 | 仅公开评估，缺独立的开放权重改动鲁棒性证据 |
| SRC-PHYSICAL-INTELLIGENCE | 继承访问停止，未触达 | 受阻 | 需正常公开访问恢复或用户提供官方原件 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 03-03→01-21；News 02-18；窗内无技术页 | 已检查 | 按可读栏目，不推研发无进展 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项 2026-07→2025-07→2024-09 | 已检查 | 无该公开目录内的窗内研究 |
| SRC-REFLECTION-AI | [独立 Blog](https://reflection.ai/blog) 2026-10→2025-08 跨窗；未访问 Newsroom | 受阻 | 不能用 Blog 替 Newsroom 授覆盖 |
| SRC-AMI-LABS | [官方启动](https://amilabs.xyz/updates) 03-10，晚于本窗 | 不适用 | 组织源当时尚未公开启动 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8项 05-11→2025-10-27 | 已检查 | 只正式可见研究栏目 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-16→02-10→01-01 | 已检查 | 不以 2025-02-28 同月同日算今年 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 03-06→02-27/26/24→02-19；Doc/Text-to-LoRA 作者原文及较早稿 | 已检查 | 财务/合作无技术增量；02-27 交互示例非新机制或实质修订 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 至 06-11 首个机构技术原文；05-13/14 为媒体 | 已检查 | 不从当前机构列表推当时未公开研发 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 03-16→02-28 Context Learning→01-28 | 已检查 | 02-28 既有 OPD 与拟议循环；未公布新的控制或试验 |
| SRC-SAND-AI | [MagiAttention releases](https://github.com/SandAI-org/MagiAttention/releases) 第1页 v1.1.1→v1.1.0 02-28→v1.0.5；MAGI-1 原快照空、当前请求 cache miss | 受阻 | MagiAttention 已查；MAGI-1 正式发布切片未实时复验 |
| SRC-EVERMIND | [作者 Blog](https://evermind.ai/blogs) 03-18→01-05；[软件第3页](https://github.com/EverMind-AI/EverOS/releases?page=3) 末项 v1.0.0 06-06 | 已检查 | 论文与软件各自定界；窗内无正式软件发版 |
| SRC-METR | [Research](https://metr.org/research/) 04-10→02-24→01-29；[Notes](https://metr.org/notes/?page=3) 03-03→02-19；[Updates](https://metr.org/blog/) 03-12→02-17 | 已检查 | 02-24 设计更新不代测试通过，02-17 旧记录不重列 |
| SRC-PYTORCH | [第1页](https://github.com/pytorch/pytorch/releases) 10项；v2.10.0 01-22 BJT→v2.11.0 03-24 BJT | 已检查 | 无窗内正式 release，不扩夜构 |
| SRC-MEGATRON-LM | [第2页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10项；0.15.3→0.16.0 02-26→0.16.1；核目标 release 与 #2101 | 已检查 | 不由版本推训练一致性或吞吐 |
| SRC-DEEPSPEED | [第2页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10项；0.18.6 02-13→0.18.7 03-06 BJT | 已检查 | 无窗内正式 release |
| SRC-VERL | [第1页](https://github.com/verl-project/verl/releases) 10项；0.7.0 01-05→0.7.1 03-16 BJT | 已检查 | 只 release，不由 commit 推正式版 |
| SRC-VLLM | [第3页](https://github.com/vllm-project/vllm/releases?page=3) 10项；0.15.1→0.16.0→0.17.0；02-25 UTC 的旧标签仍保原日期 | 已检查 | 同版 dedup；新查 02-26 BJT 不搬移旧归属 |
| SRC-SGLANG | [第2页](https://github.com/sgl-project/sglang/releases?page=2) 10项；0.5.8→0.5.9 02-24→0.5.10rc0，跨到 gateway 第3页 | 已检查 | v0.5.9 旧已收；非 nightly/PR 全量 |
| SRC-TRITON-LANGUAGE | [第1页](https://github.com/triton-lang/triton/releases) 八项；3.6.0 01-22→3.7.0 05-08 BJT | 已检查 | kernel 语言，不是推理服务器 |
| SRC-FLASHINFER | [PyPI history](https://pypi.org/project/flashinfer-python/#history) 接 GitHub v0.6.4 02-19→v0.6.5 03-04 | 受阻 | 稳定版有界；GitHub 第4页仍为 8 月夜构，不授二月历史 nightly 完整 |
| SRC-NCCL | [第2页](https://github.com/NVIDIA/nccl/releases?page=2) 八项；2.29.3→2.29.7-1 02-28 BJT→2.30.3；读取 2.29.7 原说明 | 已检查 | 兼容结论绑定运行时与调用方二进制 |
| SRC-HF-TRANSFORMERS | [GitHub 第5页](https://github.com/huggingface/transformers/releases?page=5) 10项；v5.2.0 02-17→v5.3.0 03-05 BJT | 已检查 | GitHub 正式版本，不访问曾拒绝的 HF Papers 请求 |
| SRC-KSERVE | [第2页](https://github.com/kserve/kserve/releases?page=2) 10项；v0.16.0 2025-11-03→v0.17.0-rc0 03-07 BJT | 已检查 | 无窗内正式 release |
| SRC-RAY | [第2页](https://github.com/ray-project/ray/releases?page=2) 10项；2.54.0 02-19→2.54.1 03-26 BJT | 已检查 | 不由普通 PR 推版本 |
| SRC-MCP | [规范第1页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 九项；2025-11-25→2026-07-28-RC | 已检查 | 无窗内正式规范或 RC，不扩 SDK |
| SRC-DEEPEP | MagiAttention v1.1.0 触发查 exact group-collective 消费方、[依赖项目](https://github.com/deepseek-ai/DeepEP/releases)的发布身份 | 已检查 | 本次为消费方事件，不能当 DeepEP 自身新 release |

## 3. 候选与判断

只列本轮新增或恢复的确定家族。日期直接来自公开事件精确字段、官方显示日或[同日联合约束](./_sources/DATES.md)，不更改既有日级或旧周候选行。评分只对应下述最窄命题。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [METR：开发者生产率实验重设](https://metr.org/blog/2026-02-24-uplift-update/) | 2026-02-24 | 随机前招募、选题与随机后完成分别能改变观察人口，决定哪些效果还可估；2 + 2 + 3 = 7 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界)，正文一段及末注，已独立回读 |
| [Anthropic：检测和防护声明](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) | 2026-02-24 | 单账户处置之外，厂商披露跨账户相关性与访问控制是独立防御层；1 + 2 + 2 = 5 | 深入完成 | 仅报告：平台自述，不披露可验分类器与效果 |
| [BFL：FLUX.2 权重防护评估](https://bfl.ai/blog/capable-open-and-safe-combating-ai-misuse) | 2026-02-25 | 原权重、多检查点与下游运行态的风险不是同一个评估对象；2 + 2 + 2 = 6 | 深入完成 | 仅报告：厂商委托评价的条件性版本事实 |
| [AIForge-Doc v1](https://arxiv.org/html/2602.20569v1) | 2026-02-25 | 真实使用时应分别验文档级区分和局部证据消费，旧域协议或文字框不能代像素图；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 — `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)，连续两条不变量要求分开绑定对象/输出协议和评估人口 |
| [SpecMind v1](https://arxiv.org/html/2602.20610v1) | 2026-02-25 | 把无判定探索和正式提交分开，以 checker 尝试而非所有推理轮次计质量/成本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#completion-proposal-与-admission-authority-必须分离)，提案与有界验证、实际 commit 分责 |
| [GPU DAG 实时调度 v1](https://arxiv.org/html/2602.20826v1) | 2026-02-25 | 为 DAG 引入组间顺序、局部 SM 配额和核分段后，可按组建立有条件的 makespan 上界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是资源和时限模型下的核图；不采用 LLM deadline 保证 |
| [Megatron Core v0.16.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.16.0) | 2026-02-26 | 正式版记录/重放 MoE 路由；要把路由轨迹与策略权重、已采 token 身份分开验；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖 — `TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#moe-route-replay-也属于-behavior-policy-identity)，逻辑专家／层身份与 rollout、learner 绑定 |
| [GPOcc v1](https://arxiv.org/html/2602.21552v1) | 2026-02-26 | 相机局部稀疏 occupancy 先变换到世界坐标，再在有坐标身份的记忆库合并或插入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：估计场景表示的局部实现，不是环境状态转移 |
| [MIGRASCOPE v1](https://arxiv.org/html/2602.21553v1) | 2026-02-26 | 单 retriever 的排名不能决定组合；对答案条件下的排名分布显式估计互补和冗余；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先确定检索域与信息需求再改变查询表达)，单路排名、组合补证和最终支持分开 |
| [RLHF reward shift / clipped KL v1](https://arxiv.org/html/2602.21765v1) | 2026-02-26 | 把 prompt/rollout 抽样误差、reward shift 和 KL clipping 的系统偏差从同一目标差中分开约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依有界性与分布假设的评价上界，不是训练稳定结论 |
| [ProactiveMobile v1](https://arxiv.org/html/2602.21858v1) | 2026-02-26 | 主动助理的有用动作和不应打扰时拒动不是一个准确率，输出格式可令两指标相反变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate)，已经明确过度调用与压制必要调用的共同风险，以及外部授权 |
| [Dream-SLAM v1](https://arxiv.org/html/2602.21967v1) | 2026-02-26 | 支持探索的未观测结构可参与规划，但到访后必须按真实观察刷新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Memory 与规划接口处明确预测只能作为 planning evidence，不能未经验证写成事实 |
| [Asta Interaction Dataset v1](https://arxiv.org/html/2602.23335v1) | 2026-02-27 | RAG 报告作为可回访产物，证据点击与搜索跳出、重新发问、回访必须分开计量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：opt-in 人口的使用观察，不支撑改排序或科学任务效果 |
| [ManifoldGD v1](https://arxiv.org/html/2602.23295v1) | 2026-02-27 | 仅靠类中心会偏窄；导向中组合分层模式覆盖和随噪声变化的局部切空间偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定合成图像预算内的分类实验，未证模型预训练可迁移性 |
| [MagiAttention v1.1.0](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.0) | 2026-02-28 | native group collective 改变通信的打包/去重位置，early FA4 路径与通信版本分开验；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体平台与依赖下的版本接口，不把晚版覆盖倒灌 |
| [NCCL v2.29.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.7-1) | 2026-02-28 | GIN 信号、队列、window 与回收合同变更；升级需重编 GIN，LSA 旧核只有初步兼容；2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本限定重编/拓扑/完成边界，不推通用通信速率或恢复保证 |

## 4. 证据与知识整合

### [METR：开发者生产率实验重设](https://metr.org/blog/2026-02-24-uplift-update/)

读 02-24 作者说明的设计、问题、拟议替代与数据描述。作者让有经验的贡献者在其原有开源项目中工作，按提交的任务随机分配；总体记录范围不是各组分配、完成或能取得等质产物的分母。随机之前，禁用 AI 的可能性影响谁愿意参加、上报哪些任务；随机之后，有人更少完成禁用组任务。薪酬和 repo 构成也变了，并行执行造成自报人时误差，交付质量不同让「更快」不能替「等质」。原始组间区间不能外推为效应量。改用固定任务、缩短实验或按人随机是拟议取舍：可能改善任务级筛选，但不解决自选参加；按人随机还会降低试验检验力。Ch66 的 OBS/EXP/SIM 与 02-17 人日计时段之后新增「改用随机实验，仍要检查随机分配前后」一段及 `SF-2026-METR-PRODUCTIVITY-REDESIGN` 末注，未引入生产率数字；非写入者已回读正文、前后段和末注。

### [Anthropic：检测和防护声明](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)

原日期字段位于 [DATES](./_sources/DATES.md)。只取作者 “How we’re responding” 的防御性分工：聚合观察用于检测，访问治理另行管控，外部协作与仍在开发的措施不当作已测方案。厂商未披露有对照的误报、漏报或对合法用户代价，不能由厂商归因表述推到可复现实验。已有 Ch72 安全控制边界不因运营说明改书。

### [BFL：FLUX.2 权重防护评估](https://bfl.ai/blog/capable-open-and-safe-combating-ai-misuse)

精确 02-25 BJT 发布。作者披露委托第三方在五个 FLUX.2 开放模型/多个开发阶段进行风险评价，以及原权重受测与服务层审核的差异。受测接口并非每个对照都同模态，公开结果主要为厂商呈现的聚合和相对比较；不采用相对倍数，也不由检查点差异归因单个训练措施。原文明确未测权重被修改后的鲁棒性；不采用内容安全、上线可控或所有衍生版通过等保证。

### [AIForge-Doc v1](https://arxiv.org/html/2602.20569v1)

精确 v1 §5 Tables 2–3：1,624 份等比例原始/异常测试图像只覆盖该资料与该干预。分类和像素定位是两消费者；GPT-4o 的文字定位不提供可比像素图，其图像级区分在该设置下区间含随机基线。DocTamper 的作者原域分数与本表来自不同评测协议，不能归因某一算法/数据因素。保留 Ch66 的协议／输出证据分离；不描述样本生成或规避方法。

### [SpecMind v1](https://arxiv.org/html/2602.20610v1)

精确 v1 §4 协议与 §5–6、Limitations：允许先写不消费测试预算的探索，真正 submit 才由检查结果更新已知最佳；评估含 EvalPlus 164 Python 短任务与 FixEval，验证质量/杀死变异等代理以及 token/检查成本必须分账。有限 checker 不能证明全语义后置条件，公开 benchmark 不支持推广到任意语言或代码库；不是用测试上线判安全。Ch81 已明确工作流提案、动作等级和提交后的完成/失败。

### [GPU DAG 实时调度 v1](https://arxiv.org/html/2602.20826v1)

精确 v1 §4.2 Lemma 4.1/Theorem 4.2、§5 T1/2：先约束每组并发 SM 需求，再用额外依赖固定各组先后，以组内最慢上界、组间可加形成受限的 DAG 时限。切段和更严格顺序本身也会牺牲可重叠空间；证明须依赖每个核自身执行时间上界及资源假设。Greedy / Graham 对照之外实测是 Laplace、Gaussian elimination、Stencil 在 RTX 3060 与 Jetson Orin Nano，不是共享 LLM 多租户或请求 SLO。配置中的模型 token、batch、生成指标均不适用。

### [Megatron Core v0.16.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.16.0)

核 `04:17:50Z` release Highlights 和 [#2101](https://github.com/NVIDIA/Megatron-LM/pull/2101)相关说明。相同 learner 轨迹不必重新选择 MoE 路由，确定重放把已记录选择作为输入；这不固定权重版本、专家物理分派、数值执行或全部分布漂移。Ch33 现有正文已经明确逻辑 expert、物理副本、层和记录者的身份，可直接覆盖留存判断。其余 eager CP / MTP packing 和 optimizer config release 记录不作为该路由命题的实验，也不宣称整版已验证。

### [GPOcc v1](https://arxiv.org/html/2602.21552v1)

精确 v1 §3.2–3.4 与 §4 Tables 1–2：给一帧预测的稀疏 Gaussian 先做局部到世界的 pose 变换，再对半径内邻居按置信与新旧权重融合，未匹配增量入库；区别是先声明 frame identity/坐标，再决定原对象更新还是新增，非单纯 IoU 换源。受限 Occ-ScanNet/EmbodiedOcc-ScanNet 的 VGGT 和 DepthAnything 支持局部观察表示选择，但仍依赖 pose/depth 先验、阈值和视域，局部合并不验证过时地图消退或真实世界定量校准，也不是可用于规划动作的动力学。

### [MIGRASCOPE v1](https://arxiv.org/html/2602.21553v1)

精确 v1 §§3–5 和 Fig 3.1：把排名看成有噪声的答案条件 chunk 分布，给候选集合的独特信息与冗余敏感性另立口径。实验最佳组合中有时含单项较弱的 BM25，而非所有单项图检索的最强组合。估计依分布截断/建模与超参，集合搜索和归因都花费预算，retrieval recall 不等生成质量或真实线上收益。Ch76 已分别解释 lexical/dense 互补、固定库对照中的多路补证与答案回归；本周仅呈现这一估计方法，不改该选择规则。

### [RLHF reward shift / clipped KL v1](https://arxiv.org/html/2602.21765v1)

精确 v1 §4.1–4.5/Theorems 1–2 的目标差有三角不等式上界，不是观测到的训练动态或恰等分解；prompt 抽样与给定 prompt 的同策略 rollout 是两层；数据后选择加入相对独立 prior 的 PAC-Bayes 复杂度。目标 clipping 偏差不因更多样本自动消失，reward shift 则需分布覆盖及训练误差前提。§5.2 OU 只是常步长、局部二次、正定并具交换条件的稳态特例，非 LLM 优化器或 GRPO 一般保证；不用于设置 clip 或接受大规模训练质量。

### [ProactiveMobile v1](https://arxiv.org/html/2602.21858v1)

精确 v1 §4.2/Table 4：SR 用 judge 评功能等价，FTR 单计不应行动的触发。作者同系列训练中把 Think 加到推荐加函数格式，FTR 下降但 SR 也下降；单报 FTR 会把过度拒动当质量。限定 Qwen2.5-VL/MiMo-VL 7B 系列的作者数据、格式、judge 与阈值；模拟触发和实设备风险未等证，不能靠分数决定授权。Ch78 已区分行动正确、权限检查、拒绝/不动作及其评价。

### [Dream-SLAM v1](https://arxiv.org/html/2602.21967v1)

精确 v1 §§V–VII、Table IV–VI：未观测几何可降低探索的短视，但只是规划线索；到访后用新的真实观测更新。作者另有 cross-time 生成先验供定位/建图，不能说所有生成都只用于路线提案。作者公开数据将定位建图与探索拆开，联合对照来自有限实采场景；环境结构不确定、动态遮挡和额外生成/校正成本不能省略。不采用场景补全等同真实状态、不碰设备安全保证；Ch25 已反复限制预测/观测的不同权限。

### [Asta Interaction Dataset v1](https://arxiv.org/html/2602.23335v1)

精确 v1 §§2–4.2、§6、App.D 与[当日作者发布](https://allenai.org/blog/asta-interaction-dataset)。数据为 opt-in 用户在 PaperFinder（PF）与 ScholarQA（SQA）两种界面中的轨迹；两组都有回访原报告，近似查询重发与回访在两种界面中的时间尺度不同。SQA 跨段展开、内联证据点击与 PF 搜索链接点击是不同记录，不能把一种行为代理当共同质量尺。两接口布局与用户选择不同，研究未随机分配界面；回访或跳读不证明输出正确、更有用、存在界面因果收益或可推广到任意领域。只采用通用 RAG 测量判据，不采用科学领域研究流程、业务结果或个人信息事实。

### [ManifoldGD v1](https://arxiv.org/html/2602.23295v1)

精确 v1 §§3–4, §6 Table 3/4，Limitations。先以多层聚类保不同数据模态再以局部切空间引导合成轨迹，用退火平衡约束与多样性；Table 3/4 小预算 ImageNette 消融将聚类/半径和投影作用限定在作者配置，不能证明各域。高噪声或高曲率时局部估计有偏，过强投影会平滑掉多样性；training-free 不是没有预训练模型或样本引导成本。不以局部分类代理写成预训练数据生产合同。

### [MagiAttention v1.1.0](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.0)

精确 v1.1.0 Major Features 将 Blackwell 的初步 FFA_FA4 路线与 DeepEP 的节点内/节点间 native group collective 独立开放；后者把 all-to-all-v 之前和之后的一部分打包/规约责任移入路径，并以跨节点去重减少不必要搬运，依赖配置、IBGDA 和硬件。当前 benchmark 文档只辅助识别对照维度（训练 CP，H100/B200、mask 与序列等相依），不采用比较幅度或倒灌后版 CuTeDSL 行为。没有复现吞吐或数学/梯度正确性。Ch36 已保通信分块、归并数值、完成与成本的合约；该版不补造长期缺口。

### [NCCL v2.29.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.7-1)

精确 release 原 UTC `02-27 20:38:14`，BJT 02-28；[厂商说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2297/release-notes/rel_2-29-7.html) 分 Features、Fixed、Known Issues。GIN 设备侧的上下文、队列、signal/window 顺序与实际进度/回收各有要求；本版 reset/释放修复和 LSA 暂定二进制兼容不是 GIN 旧制品兼容。反侧是厂商明确要求 GIN 应用与 2.29.7 一起重编；对称注册用于部分 hybrid ReduceScatter，也不能假设所有 transport 共有。Ch36 已拆发起、transport、完成可见性；仅报告具名兼容边界，不推通用死锁规避、带宽或透明恢复。

## 5. 缺口与下一步

无本窗尚可执行的普通待办；Ch66 实际写入经非写入者回读。下列为本窗终态保留项，不用于正面证据、Books、无遗漏断言或安全保证，只有取得各项指定原件才定点重开：

- [七份日报的历史子段与具名请求](./_sources/DAILY_REUSE.md)保留真实停止地址。Google/Meta/Qwen/DeepSeek/Kimi/Seed/MiMo/MiniMax 等尚缺部分原官方日期目录，接受该精确事件公告或可信历史切片，只重开命中的源/身份。arXiv 已按[追加的 DOI 包络](./_sources/DATES.md)恢复一组，但常规公告不能证明无非例行事件；CalibRL、MLIR 和 AutoQRA 的精确区间仍跨自然日，接受同版本带公开日的官方公告或可界定首次正文的可靠原件。其他已验具名请求只按原日报 §5，不扩成重扫/全文队列。
- [V-SONAR](https://arxiv.org/abs/2603.01096v1)、[MoFit](https://arxiv.org/abs/2602.22689v1) 尚缺较早同核心稿的精确公开日期或能识别重要修订的发布说明；在既知 OpenReview 停点不重试。Seed 的旧 CUDA Agent 目录、World Guidance 回填只在收到能绑定原版且定日期的作者原发布时重开；不从既有旧周日期、arXiv 边界或更晚会议稿倒推。
- 腾讯混元、Physical Intelligence、Reflection Newsroom：按访问停点，仅在正规授权可用或收到用户提供的官方本窗切片时恢复；不因其它领域可访问而替代。Ai2 Papers 需本窗日序的原档而非 Latest 一栏；MAGI-1 只缺目标周的可核 release 切片；FlashInfer 缺历史 nightly 精确目录，接受具名机制变更的原版发布即可，不请求全夜构。稳定发布边界照 §2。

## 6. 复核

复核者：`/root`（独立于报告作者）；Ch66 写后由非写入者 `/root/w09_recover` 核正文、相邻论证及对应 Review note。

结论：通过

独立核七日有效复用、周频及 DeepEP 的实际触发、冻结旧候选和差额书稿处置。核窄域判据：GPOcc 的坐标状态不等动力学，Dream-SLAM 的规划推测与到访观察分责，ManifoldGD 的有限几何引导不外推预训练，RLHF 上界不等训练误差恒等式，Asta 两个接口都可回访，不作随机归因。核 METR 的两阶段选择并删去不必要总量，MagiAttention 兼容条件和 NCCL 重编版本，官方安全材料只作非操作性、未外推的防御与评价证据。复核原日提示、跨日包络、旧同稿与只含产品消息的排除层；未重扫已验日报，不把机械检查当成语义保证。
