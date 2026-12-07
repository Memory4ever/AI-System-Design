# Weekly Research — 2026-W20

**规范：** V3

**窗口：** 2026-05-10 ～ 2026-05-16

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-11-22T17:47:47+08:00

## 1. 结论

连续听说不要求模型内部维护两条并行的因果序列。Thinking Machines 把每 200 ms 到达的输入和对应输出交错放进同一 token 序列，保留静默、重叠和打断的信息；长任务可另交后台。新增 Ch23 的是这个表示边界，不是响应 SLO、GPU 同时执行或生产能力保证。

本轮新增 **9 个材料家族，9 项完成相应证据审阅**：3 项标准、6 项定点深入；1 项已写入 Books 并获非写入者回读，2 项有具体已有覆盖，6 项仅报告。Prime 的两次工程研究分别揭示 rollout 的 token 前缀为何不要被重新分词、以及自动优化搜索为何不等于独立提出新方法；METR 的新自报调查不能替代反事实。PyTorch、vLLM、FlashInfer 和 MCP 的结论限于具名版本、运行约束或草案。原档全部 31 个评分行及其他有效证据留在[原始冻结件](./_sources/REUSE.md#原始周报冻结)，不改原日期、原身份与原分数，不计进上述分母；七份 Daily 也不相加。整周独立复核尚待签署；外部限制在 §5。

## 2. 来源覆盖

每日来源复用七份 Daily 的**补充自然日**、具体筛选／证据与原限制；均可从[逐日原件与停点](./_sources/REUSE.md#七个实际自然日)回到 §2、§5、§6。周频与实际触发源的原入口、相邻边界、UTC 原值、排除理由见[周频原始切片](./_sources/WEEKLY_SCAN.md)，没有重跑每日源或把宽列表变成待审全集。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 Research/RSS/命中官方原文与两次近邻去重；Parameter Golf、Windows Sandbox、TanStack 防御边界、Safety Summaries 与 business release 按各日报停点 | 受阻 | 个别早时段历史页及具名 Signals 正文仍受限，不视为整个源零命中 |
| SRC-ANTHROPIC | 复用域内 Research 目录与 05-15 BJT 政策情景的具名原文；不采用为技术证据 | 受阻 | 若干历史 Research 日级切片未恢复 |
| SRC-GOOGLE-AI | 复用 DeepMind Blog 相邻日、Research Blog 五月目录、0512 AI pointer 与窗口原有限 publications 入口 | 受阻 | 本窗 Publications 日级切片与部分 DeepMind 历史片未恢复 |
| SRC-META-AI | 复用官方 results 有限页、05-12 NeuralSet 排除与 GIM 窗外日期冲突 | 受阻 | 目录混排／空文；不是全站日期快照 |
| SRC-QWEN | 复用动态同源条目/浏览器跨日前后切片与 QwenScope 早稿信号 | 受阻 | WebWorld、早稿资格和缺失日期片以对应日报 §5 为限 |
| SRC-DEEPSEEK | 复用 News/研究近期有限条目及各日停止点 | 受阻 | 首页与当前档案不证明目标周各日历史完整 |
| SRC-MOONSHOT | 复用 Kimi Blog 及实际仓库/release 切片；CLI 1.44.0 在 05-14，另有 05-16 终止反馈线索 | 受阻 | 2026 平台 Blog 目标片缺；该反馈缺官方 exact issue/版本 |
| SRC-TENCENT-HUNYUAN | 仅引用已验 Daily 当时可见 Research all 目录；本轮用户停止全源 | 受阻 | 不请求、重试、另找仓库、委派或镜像补截止点 |
| SRC-ZAI | 复用 Research 日期卡 Apr29→May20、每日明确的 release 页止点 | 已检查 | 限可见集合与已验范围；不将晚发布倒填 |
| SRC-BYTEDANCE-SEED | 复用 publications/Blog 实际页；Seed1667、INSET、MMProLong、Charon 按已验目录/文档的证据角色分开 | 已检查 | 具名摘要先于全文、部分 artifact 和日级首公开资格按各日报 §5 |
| SRC-BAIDU-ERNIE | 复用 Blog 首页及各日实取后页；05-09 ERNIE 5.1 不搬进本窗 | 已检查 | 限实际技术 Blog，不据此概括所有 Paddle 仓库 |
| SRC-XIAOMI-MIMO | 复用 Paper 目录及各日实际看到的 Blog 卡和结尾 | 受阻 | Blog 卡缺发布日，不能不限量恢复五月历史 |
| SRC-MINIMAX | 复用英中 Blog 跨日切片与 Agent Tech 目录 | 受阻 | Agent Tech/部分中文目录缺历史日界 |
| SRC-ARXIV | 复用七份 Daily 的主题查询、分页、官方公告/合证路径及具名纠错与去重；无重新检索 | 受阻 | 周末目标列表及已隔离的身份/日期/中心资格见各日限界，不能据月份或提交填公开日 |
| SRC-MISTRAL | News 04-27 Workflows → 05-22 Vibe/Studio MCP | 已检查 | 限公开目录 |
| SRC-AI2 | Papers 精选；Latest o=18 05-08 EMO → 05-13 AIMIP → 05-19 OlmoEarth；气候 benchmark 排除 | 受阻 | 未恢复 Papers 的完整五月主题日期片；不遍历科学应用 |
| SRC-BLACK-FOREST-LABS | Research 四张卡，03-03 Self-Supervised Flow → 09-22 FLUX 3 Action | 已检查 | 限注册栏目 |
| SRC-PHYSICAL-INTELLIGENCE | 用户停止，未发送请求或委派 | 受阻 | 整源不作覆盖结论 |
| SRC-WORLD-LABS | Research & Insights 04-14 streaming → 06-03 taxonomy；Magnific 是使用案例 | 已检查 | 不代其它未刊载渠道 |
| SRC-SSI | Updates 只见品牌／使命，不能划定五月历史日期片 | 受阻 | 需官方目标历史原文或目录 |
| SRC-REFLECTION-AI | 只查独立 Blog，2025-08-09 → 2026-10-05；未接触 Newsroom 缓存 | 受阻 | Newsroom 用户停止，无覆盖结论 |
| SRC-AMI-LABS | Updates 可见 03-10 launch，并非五月历史索引 | 受阻 | 需官方目标技术目录/具名材料 |
| SRC-THINKING-MACHINES | Connectionism 05-11 Interaction Models 原文与发布列表、所链 SGLang #19171 | 已检查 | 原文作者预览；没有实际运行或全部配置 |
| SRC-PRIME-INTELLECT | Blog 05-07 → 05-12 renderers → 05-14 nanoGPT → 05-18；两个原始正文 | 已检查 | 不从促销或其他研究扩大窗口 |
| SRC-SAKANA-AI | Blog 05-09 研究、05-11 工程成员访谈；后者不是主线技术发布 | 已检查 | 限博客/具名原件，不泛查仓库普通活动 |
| SRC-RECURSIVE | Recent Stories/Updates 05-13／14 公司消息 → 06-11 技术稿 | 已检查 | 不把报道当优化或 kernel 实验 |
| SRC-MIND-LAB | Updates 04-30 Macaron-A2UI → 05-29 MinT Cookbook；MinT 论文采用原档 exact 身份/原审阅 | 已检查 | Cookbook、后到 v2 不回填首发，不重跑 arXiv |
| SRC-SAND-AI | 官方组织，MAGI-1 空 releases；MagiAttention 02-28 v1.1.0 → 05-21 v1.1.1 | 已检查 | 只认公开发行与可见目录 |
| SRC-EVERMIND | 官网页及 Blogs 日期卡；EverOS Releases p3 最早 06-06 v1.0.0 | 已检查 | 不以现有产品／发行推更早草稿和全站 |
| SRC-METR | Research 05-08 理论、05-11 调查、05-19 报告，相邻 Notes 限定 | 已检查 | 调查不是随机实验 |
| SRC-PYTORCH | Releases p1 v2.11.0 → 05-14 BJT v2.12.0 → v2.12.1；仅实质兼容和正确性 | 已检查 | 未跑迁移、性能或全版本对照 |
| SRC-MEGATRON-LM | Releases p2 05-07 26.04-alpha.rc2 → 05-29 BJT Core v0.17.1 | 已检查 | 不从 commit 反推发行 |
| SRC-DEEPSPEED | Releases p2/1 05-07 BJT v0.19.0 → 05-27 v0.19.1 | 已检查 | 限正式发布 |
| SRC-VERL | Releases p1 03-16 v0.7.1 → 06-01 v0.8.0 | 已检查 | 供应商集成不是上游版本 |
| SRC-VLLM | Releases p2/包：05-10 0.20.2 已审原件，只纠边界；05-15 0.21.0 读取 NIXL 路径；下项 05-29 | 已检查 | 不把预发布提交、后版 lease 或其他 367 个 commit 的变化全作贡献 |
| SRC-SGLANG | Releases p2 与 exact PyPI 包，0.5.11 → 0.5.12；后者 GitHub／PyPI 均 05-17 BJT；只按 TML 明链看 #19171 | 已检查 | 0.5.12 不作当窗正式 tag／包 |
| SRC-TRITON-LANGUAGE | Releases p1 05-08 BJT v3.7.0 → 06-18 v3.7.1 | 已检查 | 只核 kernel language |
| SRC-FLASHINFER | 05-09 稳定版窗外；05-13、14、16 三个准确 post tag/包、三段 compare，读取受影响 W4A16 | 已检查 | 不能按发行条数计新机制，未运行 GPU |
| SRC-NCCL | Releases p2/1 04-23 BJT v2.30.4-1 → 06-05 BJT v2.30.7-1；独立 Python 绑定分开 | 已检查 | 只核各自 release |
| SRC-HF-TRANSFORMERS | Releases p3 与包 05-13 v5.8.1 原档同件；05-05 v5.8.0 → 05-20 v5.9.0 的边界 | 已检查 | 不接触受限 HF Papers #42894；不以框架补丁倒推模型变化 |
| SRC-KSERVE | Releases p2/1 04-30 BJT v0.18.0 → 05-21 v0.17.1 | 已检查 | 版本线不同，发布日期不按版本号排序 |
| SRC-RAY | Releases p2/1 04-23 BJT 2.55.1 → 06-30 BJT 2.56.0 | 已检查 | 只核正式 release |
| SRC-MCP | Releases 2025-11-25→05-29 的 RC；独立 SEP 标题查询三条后停止、核实际 draft | 已检查 | W18 受限五个 exact commit-history 不重开；当前索引状态不回填 |
| SRC-TENSORRT-LLM | 旧稿具名比较触发；05-07 rc14 → 05-21 rc15；核 exact tag | 已检查 | 窗外 RC 的行为不计入 |
| SRC-OPENREVIEW | 只复用日报 14553/14779 及其具体版本/资格依据 | 受阻 | 14553 已停止的原地址不重试；不由此关闭日期或扩大大会扫描 |
| 表外：[Kubernetes](https://kubernetes.io/blog/) | 仅复用原档 PSI、Workload-Aware Scheduling、externalIPs、Mixed Version Proxy 和 CCM 指标的具名证据 | 已检查 | 保留各自原日期、阶段与防御边界；未重扫博客 |
| 表外：[NVIDIA 技术博客](https://developer.nvidia.com/blog/) | 仅复用原档 Fleet Intelligence、Vera Rubin 工程合同和 serving pipeline 的具名依据 | 已检查 | 厂商工程内容不等于独立对照或生产保证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Thinking Machines：Interaction Models](https://thinkingmachines.ai/blog/interaction-models/) | 2026-05-11 | 传统整轮边界不能表达持续重叠 → 单因果序列可按微轮保留同一时钟的多流 → 将感知并发与执行并发分验；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 · Streaming Multimodal Identity](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#streaming-multimodal-identity-不止是-token-type) |
| [METR：Measuring the Self-Reported Impact of Early-2026 AI](https://metr.org/blog/2026-05-11-ai-usage-survey/) | 2026-05-11 | 单一自报节省时间混淆任务替换 → 同一调查分问速度／价值，三种价值问法也不等价 → 分列测量工具与真实因果效果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 识别与证明边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界) |
| [Prime Intellect：renderers](https://www.primeintellect.ai/blog/renderers) | 2026-05-12 | 文本重新渲染可能改变历史样本 → 按 sampled IDs 追加并标记 loss 所有权 → 不把可打印等价当已采轨迹等价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Replay 与轨迹身份](../../../../books/part-04-training-system/33-grpo.md#replay-是成本与分布的共同选择不是越新越好) |
| [Prime Intellect：Autonomous AI research for nanoGPT speedrun](https://www.primeintellect.ai/auto-nanogpt) | 2026-05-14 | 将榜单改善与方法自主发明分开 → 已知组合搜索与 novelty-only 路径明显不同 → 验收须记录外部记录与人工干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限优化器实验，不把搜榜方式升级为通用算法 |
| [PyTorch v2.12.0](https://github.com/pytorch/pytorch/releases/tag/v2.12.0) | 2026-05-14 | 旧编译 collective／布局与单机默认继续沿用会失配 → 兼容性和回退真实变化 → 必须按版本重新验证执行合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告：编译/启动/工具链的版本迁移，通用 collective 分责不变 |
| [vLLM v0.21.0](https://github.com/vllm-project/vllm/releases/tag/v0.21.0) | 2026-05-15 | 只按 P→D 转移会在下一轮重复 prefill → 允许从上一轮 D 读回满足条件的前缀、短段重算 → 检查 block 生命周期和通信版本；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体 connector 的可选路径、阈值与版本约束 |
| [FlashInfer 0.6.11.post1～post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.11.post3) | 2026-05-13 | 同低位权重下 activation 精度变化不是换拼写 → 两个实际 W4A16 执行布局先后进包（同家族后续 05-14、05-16）→ 校验 ABI、路由 staging 和 fallback；2 + 2 + 1 = 5 | 深入完成 | 仅报告：限定 SM120 系列具体 artifact，不推普遍 kernel 优势 |
| [MCP #2716：Unsupported Protocol Version 纠错提案](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2716) | 2026-05-13 | 错误归类含混让 consumer 难以区分版本失败 → 草案引入可辨别错误类型 → 部署应分开测试版本不支持与普通参数误差；2 + 2 + 1 = 5 | 深入完成 | 仅报告：当时提议、后窗才处理，非五月稳定规范 |
| [MCP #2725：MRTR 规范与示例纠错](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2725) | 2026-05-15 | 分支已在 draft 中，但示例漏 discriminator → 把生产者 required 与消费者 legacy 默认拆开 → 迁移不能从一个示例反推协议；2 + 2 + 1 = 5 | 深入完成 | 仅报告：定点 draft/example 衔接，无新协商机制 |

## 4. 证据与知识整合

### [Thinking Machines：Interaction Models](https://thinkingmachines.ai/blog/interaction-models/)

作者 05-11 技术报告（DOI `10.64434/tml.20260511`），`Our approach / System overview / The interaction model`：每轮把已到达的 200 ms 多模态输入与为对应时段生成的输出排成同一序列，输入输出在用户感知上仍可持续重叠。其实现用轻量音频/视觉前处理和共训的 transformer，推理小块作为分开的 request 追加到 GPU 上的持续 session；这减少反复初始化，但也让频繁小 prefill/decode 成为必须实测的压力。后台模型异步处理长推理/工具任务，返回时才并入交互；不把本文没有定义的取消、结果排序或权限当作该表示的保证。

`Benchmarks` 的 FD-bench v1.5 用预录 audio 和预期回应时点，不测真实连线或播放末端；v1 的 turn-taking 指标和微轮长度也不是同一个时钟。QIVD 采用流式视频/音频输入和固定判分器，TML 在这栏并非最高；带工具/部分推理的比较启用了后台 Agent，不能归为单模型对照。披露模型是 276B MoE、12B active；上述表没有足以绑定硬件、精度、batch、并发与端到端 SLO 的部署值（Not Disclosed）。不采用宣传性的普遍第一或任何安全保证。

Ch23 实际在 `SF-2025-ARXIV-2512-06810` 之后、split observation/text prefix 之前补上单序列微轮这个较简单分支，标识 `SF-2026-TML-INTERACTION-MICRO-TURN`。周报作者未写 Books，已读取磁盘新段及前后；核到表示/时钟、持续会话开销和不把 200 ms 等同延迟／GPU 并行，且不扩大 Ch23 至 Agent 调度 owner。

### [METR：Measuring the Self-Reported Impact of Early-2026 AI](https://metr.org/blog/2026-05-11-ai-usage-survey/)

05-11 原始调查的 `Methodology / Results / Validation / consistency`：2026 年 2～4 月便利样本 349 位技术工作者，受邮件邀请响应率约 2%，约七成人付费；10 份多处异常响应被剔除。三种价值提问的自报中位数 1.4～2 倍，任务速度自报约 3 倍。看的是对问法的反应：三种价值问题对同一理论量未完全吻合，部分差异有可解释的提问定义／并行替代成本，内部一致性不测真值。没有随机采用、独立记录的同投入价值或可信无 AI 对照，不能对总产出、工具选择或未来预测做因果认定。与 [05-08 理论](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/)分开；Ch66 已明确固定旧任务、新任务反算与同投入价值的分账，现场调查只是新局部实例。

### [Prime Intellect：renderers](https://www.primeintellect.ai/blog/renderers)

05-12 公开的 `Design: the renderer protocol and the bridge / Where the renderer boundary ends` 给出可检接口：解析面可生成结构化 tool 消息，但训练源仍是实际 sampled IDs；`bridge_to_next_turn` 只 append 新环境消息与下一 assistant 开头，不能证明安全则返回空，不能把重渲过的 assistant 字节作为旧样本。截断时补 turn-close 是不计 loss 的 prompt context；`message_indices` 给 loss attribution 并把 scaffold 分出。已发生的 harness 修理/压缩不靠 renderer 事后恢复；模板故意重写历史时需显式策略或分段，不保证所有 tokenizer/template 保前缀。文中的约 3 倍是五轮全断的示例性 forward token 工作量，不是服务/训练基准或通用吞吐。Ch33 已有 gateway token lineage、retokenization 对 action/loss mask 的后果与分离的 environment outcome，用此原件限定具体实现，不新写同个不变量。

### [Prime Intellect：Autonomous AI research for nanoGPT speedrun](https://www.primeintellect.ai/auto-nanogpt)

05-14 作者原文 `Context / Harness / Results` 只允许在固定 124M 模型、数据/架构下改优化器/调度/初始化等，目标达到指定 validation loss 的步数而非训练墙钟。作者报告最优 2930 对起始人类记录 2990 steps；约一万 runs、约 1.4 万 H200 小时是整项搜索消耗，不是单轮速度。novelty-only 一轮没超过基线，后续不是完全重起；harness/人员检查、重启、开局和中间人类记录改变了可见证据，作者约报一百次干预，未配平外部协助、预算或真正从零偏离已知方法的实验。不据此判代理无法发明、已能完全接手研究或净 GPU 费用更低；只报告这一受限设置下，需要分开看记录改进、方法来源、人工干预与全搜索成本。

### [PyTorch v2.12.0](https://github.com/pytorch/pytorch/releases/tag/v2.12.0)

精确 tag `0d62256`，不是 05-11 签名日期。发行原文 `Backwards Incompatible Changes`：旧 `torch.distributed.nn.functional` 在 `torch.compile` 下明确抛错，迁移需考虑 functional collective 对返回值、group、编译支持的契约（[#177342](https://github.com/pytorch/pytorch/pull/177342) 指向修正）；不能据 eager 跑通免 compiled-path 回归。Inductor [#175330](https://github.com/pytorch/pytorch/pull/175330) 因 regional Inductor 失败默认恢复立即 layout freeze，defer 变为 opt-in，仍可在明确需要 fusion 时另行对照。单机 torchrun 在不提供 master port / standalone 时 [#175699](https://github.com/pytorch/pytorch/pull/175699) 默认由 OS 分配空闲端口，多机与显式配置未作同样切换；源码构建的 CUDA 12.6 / C++20 门槛不同于已装 wheel 或 GPU 性能保证。只取原版本迁移契约，不声称已回归生产拓扑及全部后端。

### [vLLM v0.21.0](https://github.com/vllm-project/vllm/releases/tag/v0.21.0)

NIXL 的 [#32553](https://github.com/vllm-project/vllm/pull/32553) 合并早于本窗；此次是稳定 tag 事件。[固定版 scheduler](https://github.com/vllm-project/vllm/blob/v0.21.0/vllm/distributed/kv_transfer/kv_connector/v1/nixl/scheduler.py#L318-L362) 可从 D 已完成的上一轮状态取本地未命中的 prefix，需 remote engine/request、block、地址、可用 token 数等；少于默认 64 个可从远端复用的 token 时跳过读、保留本地重算。该路径默认关闭，D 仅为特定完成终态持有发布的 block，使用 [同版 timeout 和通知边界](https://github.com/vllm-project/vllm/blob/v0.21.0/vllm/distributed/kv_transfer/kv_connector/v1/nixl/scheduler.py#L528-L584)，不倒填后版 Decoder 专用 TTL/heartbeat；[requirements](https://github.com/vllm-project/vllm/blob/v0.21.0/requirements/kv_connectors.txt) 为 NIXL ≥1.1.0。源码与维护者测试支持该语义，但不能把 transfer 延时、驻留、失败重算以及 P/D 服务叠加成本忽略，未本地测 GPU 或生产 SLO。Ch55 已分责 remote state 的身份、补算、完成与回收（这里不是 Ch55 的 Decode host 代读外部存储实例），精确开关和阈值只作版本证据。

[v0.20.2](https://github.com/vllm-project/vllm/releases/tag/v0.20.2) 是 05-10 BJT 的既有 patch 事件，旧 W19 源家族保留。其 DeepSeek V4 Hopper 恢复 persistent top-k、CUDA graph capture 时覆盖 memset、特定 MTP hang 修补，和 0.20.1 的禁用行为不是同一版本；该稳定化不另计为 v0.21.0 的 D→P 贡献。

### [FlashInfer 0.6.11.post1～post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.11.post3)

三个已发行 artifact 和官方 adjacent compare 见[字段记录](./_sources/WEEKLY_SCAN.md#软件发行相邻边界)。[.post1 的 34dfecf](https://github.com/flashinfer-ai/flashinfer/commit/34dfecff4f21e046a6ccc150149ffcb766d2453e) 给 SM120 b12x 增加 W4A16 可选路径，不把原 W4A4 路径的 activation scale 要求原封用于 BF16；直接 micro 路径另受 local/global expert id 条件约束，不能自动给任意 EP 映射获准。[.post2 的 compare](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.11.post1...v0.6.11.post2) 记录 CI/构建与 SM121 特化的加入/撤下，不把某个中途提交的 CUDA 版本或特化归为该包普遍运行条件。[.post3 的 7784884](https://github.com/flashinfer-ai/flashinfer/commit/7784884736f129c2169a1eeaccc2ddc0b37e89db) 改 W4A16 为 packed route index、block expert id、route count 驱动同一分组工作表给 FC1/FC2，激活/top-k reduction 仍是独立阶段。由此可提出“同精度表示也要按包验证工作区、路由和 kernel”的迁移条件，未核整个硬件矩阵、数值回归、编译及端到端性能；不把 W19 0.6.11 已有的机制、三个包或后来的 issue 改成新的正面证据。

### [MCP #2716：Unsupported Protocol Version 纠错提案](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2716)

05-12 UTC 开提案，BJT 05-13。[精确文件差额](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2716/files) 在 SEP-2575/lifecycle 与 draft schema 和示例引入可和其他 JSON-RPC 错误区分的 `UNSUPPORTED_PROTOCOL_VERSION`。它修的是 wire representation 与 client 识别，而不许可无条件降级版本或重试，也不证明客户端实现已迁移。05-20 UTC 关闭（BJT 05-21），后续状态不倒填本窗；只报告这份具体草案，不采用为已发布规范或新协议模型。

### [MCP #2725：MRTR 规范与示例纠错](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2725)

05-15 PR 原始 [files](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2725/files) 修正已有 SEP-2322 的 `resultType` 文本/示例与过时命名：发送端场景中的 discriminator 是所述 contract，缺字段的 complete 解释为兼容旧响应，不等于新实现可以省该字段。只支持已见 draft 及示例，未运行语言 SDK、没有跨版本对照，不把它说成本周正式新协议。另三条命中的第三条 #2730 将已讨论的 sampling 条款转 Final 并说明测试 harness 的盲区；不凭标签证明新增技术或已测 conformance。

## 5. 缺口与下一步

**本窗终态保留项**不用于正面证据、不进 Books、不支撑“无遗漏”或性能／安全保证：

- Physical Intelligence 整源、Reflection Newsroom、腾讯混元整源，以及明确受限的 exact OpenReview、HF Papers #42894、W18 五个 exact MCP commit-history，本轮不访问、重试、委派、镜像或换道。仅在用户明确解除相应限制并取得相符官方原件后，定点重开那个身份或入口；已查的独立 Reflection Blog 不代替 Newsroom。
- [逐日原件](./_sources/REUSE.md#七个实际自然日)保留具体历史目录、版本材料、具名日期与中心结论的外部缺口。Seed1667/INSET/11887 待可绑定同一 exact 稿及公开日期的正文原件；日报 §5 中跨日日期项待同一身份的官方日公告/完整合证，不能截取日期；Charon 待作者固定 artifact，Kimi 终止反馈待 exact issue 和版本化原件，Signal 待允许访问的官方正文。具体中心争议按原日报要求的修正证明／等口径对照重启，不因汇总把争议材料移为证据。
- SSI、AMI Labs 和 Ai2 Papers 历史目录只按 [周频切片](./_sources/WEEKLY_SCAN.md#机构目录命中与排除) 中实见入口处理；缺官方 05-10～05-16 主线相关历史日目录或可绑定日期的具名当窗原文。出现这些材料只重开相应来源槽，已有 Latest 及无候选日期段不重查。

**窗外线索／身份对照，不阻塞本窗：** SGLang v0.5.12 的两发布面均属于 05-17 BJT；TensorRT-LLM rc15 于 05-21、MagiAttention v1.1.1 于 05-21、KServe v0.17.1 于 05-21；不在本周启动相邻批次，不改旧归属。

## 6. 复核

复核者：`root`（非周报作者）；Ch23 写后复核：`w20_recover`（非书稿写入者）。

结论：通过

核七日覆盖与 31 行旧档、29 周频与具体触发。九项逐一对读：TML 的同序列微轮与后台协作不授延迟 SLO，删掉缺配套条件的延迟点数；Ch23 已实际写入，并由非写入者对照前后分支。METR 是不同问法下的自报而非出勤或观察因果；Prime 的 renderer 保实际 sampled IDs、nanoGPT 把总搜索努力与榜单分开。PyTorch 编译兼容、vLLM D→P 的限定版持有与回退、FlashInfer 三个包的 shape/ABI 条件不作通用运行保证。两份 MCP 只核精确草案类别或示例修正，不把后发状态当正式发布。

负侧分层抽查 TML 相邻版本、已复用的 Transformers 5.8.1、两个发行面的 SGLang 05-17、Recursive 公司公告与窗外技术原文、MCP Final 仅标签变化和具名日级材料。只验本周有效范围，保留不替代的外部限制，不将抽检写成全历史覆盖。V3 格式一致性、局部链接和空白检查另行通过。
