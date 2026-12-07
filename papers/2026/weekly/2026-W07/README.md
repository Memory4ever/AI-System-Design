# Weekly Research — 2026-W07

**规范：** V3
**窗口：** 2026-02-08 ～ 2026-02-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:43:39+08:00

## 1. 结论

本周的两个 Books 增量都关乎何时可以复用旧状态。[Olmix](https://arxiv.org/html/2602.12237v1) 不把语料变更等同于从零搜索：未变域可先共享旧的**相对**比例，遇到与新域强耦合的旧域再扩大重估范围。[DeepSpeed v0.18.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.6) 则表明，设定好 ZeRO-3 工作集仍不够；同一 leaf 的并发反向 hook 需要一个在途取参 owner，等待线程不能自己再发一遍 fetch。两条分别已写入 Ch27、Ch41，均已非写入者按实际正文及前后文回读。

本次补查表有 8 个未在有效 Daily/旧档按同一事件处理的家族：6 个源自周频入口，2 个源自具名日级日期恢复；6 项标准审阅、2 项深入审阅。已有覆盖 2 项（How2Everything、METR），限定报告 4 项（Prime Lab、MolmoSpaces、SAGE、Hydra-Nav），整合 2 项。七份已验收 Daily 与[原 W07 档案](./_sources/LEGACY_ARCHIVE.md)的有效研究、候选身份和原日期均保留；不叠加日级候选或旧档 52 行，不把历史结论当作新验收。外部缺口不算零命中或无遗漏，详见 §5。

## 2. 来源覆盖

复用日级来源记录、证据和 Books 判定，不启动 Daily。七份历史 Daily 原来各自按 09:00 切分、后来有已独立验收的北京时间自然日补窗；按[02-09](../../02/09/README.md)、[02-10](../../02/10/README.md)、[02-11](../../02/11/README.md)、[02-12](../../02/12/README.md)、[02-13](../../02/13/README.md)、[02-14](../../02/14/README.md)、[02-15](../../02/15/README.md)顺序，其补窗实际为 02-08、09、10、11、12、13、14，恰好覆盖本周。不用原 09:00 时段移入 02-15 正文；只有具名待定项定点重开。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily §2 原入口及官方 RSS；复用 First Proof 事件身份与原稿限制 | 受阻 | Research 历史完整切片和当时原件未完全恢复 |
| SRC-ANTHROPIC | 七份 Daily §2：Research 与具名模型/系统卡，使用原更正和日期判断 | 受阻 | 本窗历史列表未恢复 |
| SRC-GOOGLE-AI | 七份 Daily §2：Research 2026-02 Blog 与具名正文、DeepMind 及 Pubs 有界段 | 受阻 | Pubs/DeepMind 历史全段未恢复，不以 Blog 代全部论文 |
| SRC-META-AI | 七份 Daily §2：Publications 第3页、UniT 与 FERRET 具名身份 | 受阻 | FERRET 当时可见原版本仍不足；见 §5 |
| SRC-QWEN | 七份 Daily §2：原生 40 条 02-10 Qwen Image→02-16 Qwen3.5；复用正式事件日期判断 | 受阻 | 博客直接提取的活动限制保留；Qwen3.5 可见 02-15/16 均不作本窗确证 |
| SRC-DEEPSEEK | 七份 Daily §2：相关首页/release 与 News 02-25 DualPath→01-28 OCR2 的可读段 | 受阻 | 历史部分入口缺段，不能由覆盖一条目录推全部 |
| SRC-MOONSHOT | 七份 Daily §2：Kimi Blog 当前可读旧段、具名 `kimi-cli`/SDK 版本与 issue | 受阻 | 目标期历史研究和 release 目录缺段 |
| SRC-TENCENT-HUNYUAN | 沿用停止指令；只记日级已经验收记录，不作任何新增访问 | 受阻 | 有效的旧记录不补未恢复的历史段 |
| SRC-ZAI | 七份 Daily §2：官方 Research 02-02 GLM-OCR、02-11 GLM5 与相邻报告、原 release 判断 | 已检查 | 只限已读历史切片与实际指名事件 |
| SRC-BYTEDANCE-SEED | 七份 Daily §2：原论文目录 token 分页、Blog、具名稿件。定点恢复 SAGE、BagelVLA、Hydra-Nav 与 FLAC 的日期证据，不扫第二遍目录 | 受阻 | 目录显示日期不等当时正文可见；日报已列分页、缺段及 FLAC 限制 |
| SRC-BAIDU-ERNIE | 七份 Daily §2：技术博客首页已读日期切片与 02-06/相邻期研究 | 受阻 | 有些语言页的历史日标未取到，不泛称整个项目无发布 |
| SRC-XIAOMI-MIMO | 七份 Daily §2：Paper 02-03→03-13 夹窗；Blog undated 首段/More | 受阻 | Paper 检查不代历史 Blog 日期 |
| SRC-MINIMAX | 七份 Daily §2：中英文 Blog、02-12 中文 Forge 与 02-13/14 表述差异。复用已核的中文正文/Books | 受阻 | Agent Tech Blog 可见导航不等历史目录；无证据认定英文摘发是重要修订 |
| SRC-ARXIV | 七份 Daily §2 的原主题、日期切片和停止点；[具名 DataCite 字段](./_sources/WEEKLY_CHECKS.md#精确字段与局部日级缺口)只处理有边界意义的恢复线索 | 受阻 | 日期或早版身份未明的原项继续隔离；不借全类标题或月清单补全 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 日期切片 03-11→02-04 Voxtral→01-27；02-04 旧产品发布并非本周新事件 | 已检查 | News 切片不代产品全史 |
| SRC-AI2 | [Latest o=36](https://allenai.org/research?o=36) 02-25→01-27 九项、W07 5 项，接前 `o=27`、到下个 `o=45` 前停止；三入选、两 AI for Science 范围外 | 受阻 | Latest 可核五项，Papers 精选列表的完整历史切片未恢复 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→2025-11-25，[Blog](https://bfl.ai/blog) 02-24→01-15 | 已检查 | 无新增候选；仅可见夹窗范围 |
| SRC-PHYSICAL-INTELLIGENCE | 本轮停止，未发请求且未用替代入口 | 受阻 | 需恢复授权与目标周官方出处 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 研究 03-03→01-21、News 02-18→2025-10-28 | 已检查 | 无新增候选；限定分栏 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项：2026-07、2025-07、2024-09 | 已检查 | 公开更新不支持未披露训练结论 |
| SRC-REFLECTION-AI | [注册 Blog](https://reflection.ai/blog) 10-05→2025-08-09；Newsroom 保持停止，不以其他路径访问 | 受阻 | 仅 Blog 可见切片，仍缺 Newsroom 历史段 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 官方组织 launch 03-10 | 不适用 | 本窗早于公开源启动 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 八项，05-11→2025-10-27 | 已检查 | 研究栏目限度内无新增 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-10 Lab→01-01 RLM 的相邻内容；Lab 进入候选 | 已检查 | 未验证托管内部执行或上线服务指标 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 02-16→01-23 的日期段 | 已检查 | 不逐仓库扫常规活动 |
| SRC-RECURSIVE | 注册首页 [Updates](https://recursive.com/updates)，首次机构技术披露 06-11，比本窗晚 | 已检查 | 只能判断公开列表；不推组织未披露活动 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 02-28→01-28，与精选 [Publications](https://www.mindlab.im/publications) | 已检查 | 在已读相邻区未识别新事件，不覆盖作者所有出版物 |
| SRC-SAND-AI | [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 第一页 v1.1.0 02-28→v1.0.5 2025-11-19；MAGI-1 release 有限记录 | 受阻 | MAGI-1 完整历史缺段，空页非 0 |
| SRC-EVERMIND | [主页](https://evermind.ai/) 及作者 Blog 03-18→01-05；EverOS release 第3页最早 06-06 v1.0.0 | 已检查 | 无窗内公开；仅所述日期切片 |
| SRC-METR | [Research](https://metr.org/research/) 02-24→01-29、Notes 第3页 02-17→13→10→01-29、Updates 02-17→01-29 | 已检查 | 1 个 scaffold 测量候选；timeline 外推关闭 |
| SRC-PYTORCH | [Release 第1页](https://github.com/pytorch/pytorch/releases) 10 项，v2.11.0 03-23→v2.10.0 01-22，北京日 | 已检查 | 只限正式目录，不作主分支 PR 全覆盖 |
| SRC-MEGATRON-LM | [第2页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 项，core_v0.16.0 02-26→core_v0.15.3 02-07，北京日 | 已检查 | 02-07 不归本窗；不重复审阅 |
| SRC-DEEPSPEED | [第2页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 项，v0.18.7 03-06→v0.18.6 02-13→v0.18.5 01-31，北京日 | 已检查 | 发行正文和具名正确性影响已核；没有运行回归 |
| SRC-VERL | [第1页](https://github.com/verl-project/verl/releases) 10 项，v0.7.1 03-16→v0.7.0 01-05 | 已检查 | 未扩普通 PR |
| SRC-VLLM | [第3页](https://github.com/vllm-project/vllm/releases?page=3) 10 项，v0.16.0 02-26→v0.15.1 02-05，北京日 | 已检查 | 没把更晚合并说明提前 |
| SRC-SGLANG | [第2页](https://github.com/sgl-project/sglang/releases?page=2) 10 项，v0.5.9 02-24→v0.5.8 01-24，北京日 | 已检查 | 限 server/gateway 的官方 release 行 |
| SRC-TRITON-LANGUAGE | [第1页](https://github.com/triton-lang/triton/releases) 8 项，v3.7.0 05-08→v3.6.0 01-22，北京日 | 已检查 | 仅 kernel 语言发布 |
| SRC-FLASHINFER | [PyPI 包记录](https://pypi.org/project/flashinfer-python/#history) v0.6.4 02-19→v0.6.3 02-06；GitHub 第4页仍为八月 nightly 段 | 已检查 | 正式安装包的有限切片不是所有 GitHub nightly/RFC 的覆盖 |
| SRC-NCCL | [第2页](https://github.com/NVIDIA/nccl/releases?page=2) 8 项，v2.29.7-1 02-28→v2.29.3-1 02-03，北京日 | 已检查 | 无窗内正式版 |
| SRC-HF-TRANSFORMERS | [第5页](https://github.com/huggingface/transformers/releases?page=5) 10 项，v5.2.0 02-17→v5.1.0 02-05，北京日 | 已检查 | 不从 PR 作者日期倒灌 |
| SRC-KSERVE | [第2页](https://github.com/kserve/kserve/releases?page=2) 10 项，v0.17.0-rc0 03-07→v0.16.0 2025-11-03，北京日 | 已检查 | 本窗无 release；仅该段 |
| SRC-RAY | [第2页](https://github.com/ray-project/ray/releases?page=2) 10 项，v2.54.0 02-19→v2.53.0 2025-12-20，北京日 | 已检查 | v2.54.0 的 02-14 tag commit 不是正式公开 |
| SRC-MCP | [Specification 第1页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 9 项，2026-07-28-RC 05-29→2025-11-25 版发布 UTC 11-25 | 已检查 | 无新协议版；不替 SDK 或全部草案 |
| SRC-OPENREVIEW | 复用 [Daily 02-14 具名身份及失败停点](../../02/14/README.md#5-缺口与下一步)、[Daily 02-13 的早稿信号](../../02/13/README.md#5-缺口与下一步)；只服务已知早稿归属，不重新查已停止的 forum/API | 受阻 | 浏览器验证/API403 或当时正文时间未恢复；不是没有早稿 |

其余按需源未发现可定位到本周的会议发布批次、重要版本/协议事件，或采用命题所必须的原件，因此不扫历史各站。[周频原件定位与停止点](./_sources/WEEKLY_CHECKS.md)保留原始 UTC 字段、目录行、日期推断与反例，不把辅助域内搜索当完整覆盖。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [How2Everything v1](https://arxiv.org/html/2602.08808v1) | 2026-02-10 | 开放任务无独占答案时，按步骤缺失/次序错误是否阻断目标来评 procedure，再以有限人评校准蒸馏 judge；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Scorer](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#scorer-不是绝对真相) |
| [Prime Intellect Lab](https://www.primeintellect.ai/blog/lab) | 2026-02-10 | 将任务、harness 和 rubric 作为训练/评价共用接口，独立 orchestrator 可与共享 LoRA trainer/inference 分开；2+2+1=5 | 标准完成 | 仅报告：托管部署样例，未提供可泛化的隔离/性能证据 |
| [SAGE v1](https://arxiv.org/html/2602.08354v1) | 2026-02-10 | 在 token 级探索高信心分支、主动尝试结束并将部分此类轨迹送入组比较，改变停止与训练样本的选取；2+2+2=6 | 标准完成 | 仅报告：有限统计/工作负载，仅将方案作 `MODEL-SAMPLING` 的对照案例，不扩充长期停止保证 |
| [MolmoSpaces 公开发布](https://allenai.org/blog/molmospaces) | 2026-02-11 | 用可组合场景、机器人、任务和相机做仿真分布切片，另以真机候选排名检验模拟器代理；2+2+2=6 | 标准完成 | 仅报告：可复用实验范例，部分真机场景相关性不足以改变仿真/控制边界 |
| [Hydra-Nav v1](https://arxiv.org/pdf/2602.09972v1) | 2026-02-11 | 从固定频率慢推理变为按模拟失败轨迹回定干预点和重标短动作序列，给同一 VLM 学会快慢切换的监督；2+2+2=6 | 标准完成 | 仅报告：模拟支持下的门控训练个例，不改长期控制与真实验收分工 |
| [METR：Measuring Time Horizon using Claude Code and Codex](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/) | 2026-02-13 | 同一模型换专用与通用 scaffold，在固定测量任务下不自动获得更长 time horizon；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Harness 与 Environment](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |
| [DeepSpeed v0.18.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.6) | 2026-02-13 | 把同一 ZeRO3 leaf 的并发反向取参合并为一个在途操作，并修正 AutoTP 自定义切分规则与 preset 的解释；2+2+2=6 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 Stage 3 Parameter Lifecycle](../../../../books/part-04-training-system/41-deepspeed.md#stage-3-parameter-lifecycle)，仅吸收 leaf 取参所有权 |
| [Olmix v1](https://arxiv.org/html/2602.12237v1) | 2026-02-13 | 离线域集变化时将未变域合组，保留相对比例但重估组总份额，并可重新打开名义未变的强耦合旧域；3+2+2=7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 版本化 Data Control Plane](../../../../books/part-04-training-system/27-data.md#静态-mixture-到版本化-data-control-plane) |

## 4. 证据与知识整合

### [How2Everything v1](https://arxiv.org/html/2602.08808v1)

无可执行真值时，参考词重叠容易错罚等价步骤，也放过漏掉必要前提的流程。§§3–4 先把真实来源转为带目标与约束的步骤，How2Score 要求 judge 识别足以使目标失败的关键问题，而非逐字匹配。§4.3–4.4 对 200 个样本做人评对照，LLM judge 与人工多数的一致率为 76.5%～83.0%，蒸馏 8B judge 为 80.5%，都不是任务执行成功率。§6 的三模型 RL 局部对照在同类评价上提升；§7 的格式干预及记忆度探针收窄部分替代解释，不能取消训练奖励和评价共用协议产生的共同盲区。真实执行、安全、高风险专业判断不由这个文本 judge 替代。Ch66 “Scorer 不是绝对真相”已明确区分 reference、human、model judge、真实执行和结果，要求人评/可执行校准；本例未改变该决策。

### [Prime Intellect Lab](https://www.primeintellect.ai/blog/lab)

Product 与 Configuring a Run 的任务 ID 指向 dataset、harness、rubric 共用对象；当时托管训练只发布 agentic RL with LoRA，SFT/其他算法仍为计划。Infrastructure/Hosted Training 将一个运行的环境编排交给专属 orchestrator，但共享 Trainer/Inference 的多租户 LoRA 硬件。相较每个 run 部署全套服务，这改变了模型执行和状态租用边界；代价应包括策略版本、adapter/输出/工作区隔离、队列和失败域。厂商没有给出按租户控制的延迟、干扰或故障隔离对照，不能从产品开通直接推安全或通用性能。Ch71 [共享 Backbone、私有状态](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md#共享-backbone私有状态多租户-vla-后训练的隔离与复用边界)已有同一责任划分；本次只报告明确披露的 February 部署，不用后来 GA 或当前 `main` 证明当时实现。

### [SAGE v1](https://arxiv.org/html/2602.08354v1)

§3 TSearch 在每步高概率支路探索，当 `</think>` 达到局部排名阈值时收为完成候选；预算用尽可强制收尾，再 greedy 解码答案，因此不是从一条长 CoT 证明“模型知道何时停止”。§5 SAGE 将信心收尾规则带回随机采样，§6 再把部分 SAGE rollouts 与普通采样混入 group RL，使训后推理仍能走原 pass@1。§7 Table 2 在四个数学集上记录准确率与 token 数，有普通 GRPO/长度控制对照；缩短输出与额外搜索、混合采样和训练费用均不能互相抵销。附录 D.4 的复杂度分析不是生产端到端时延。Ch20 [Sampling](../../../../books/part-02-model/20-sampling.md)已把停止的正确性、继续计算的价值与预算区分开；本次不写入混合采样的一般无偏性或任意任务更短的保证。日期为本窗 arXiv v1 事件；Seed 的 02-09 显示是否指向当时正文保持未决，不推全球首公开日。

### [MolmoSpaces 公开发布](https://allenai.org/blog/molmospaces)

作者 02-11 发布环境与基准工程，[02-13 arXiv 论文 v1](https://arxiv.org/html/2602.11337v1)在同一家族。§§3.5、4 可拆换 asset、场景、机器人、相机、任务和可解初始条件；固定其余因素后，可将仿真差异落在某个观察/动力学或任务切片，而不只看总成功率。§5.2 的 752 个 RoboArena pick 任务是过滤后用 partial-success 判据；作者报告该切片的模拟侧/真实侧 Pearson 0.96、Spearman 0.98，open/close 的实际 episode 更少、误差更宽。这个跨策略相关性不是逐 episode 成功预测，也不证明物理安全、任意机器人迁移或不同 backend 接触完全一致。§5.3/5.4 单列分布改变与控制对照；不把任务定义不同造成的导航排序归给前端架构。Ch26 [Sim-to-real](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#sim-to-real-不只是视觉-domain-gap)已区分场景支持、传感、动力学、任务和真实独立控制验收；保留周报范例，不另造基准 owner。

### [Hydra-Nav v1](https://arxiv.org/pdf/2602.09972v1)

PDF §3.2、§3.5（pp. 3–7）在同一 VLM 中分开反应动作与读历史的慢推理；训练从失败 rollout 找回访或进度不佳的点，并借仿真可知的目标/距离和规划器补后段，迭代重训。题目中的真实运行不会自带这些训练时的地面真值；并非在线碰撞恢复或物理回滚。§4.2–4.4 使用 Habitat 的 HM3D、MP3D、OVON，分报成功、路径效率及 SOT；附录 B 估算物理时间与按 token 的推理时间，OVON-Unseen 的 SOT 对照不是实机逐跳计时，§4.5 真机仅有示例，不能签发真实 SLO。Ch26 已有按需推理、记忆写入和原 controller 验收的分工；这里是一个受限的触发监督方法，不另把导航门控推成通用策略。以 p1 作者日期、官方 PDF 时间及 DOI 包络确认 02-11 arXiv 事件；当前 HTML 的封面日期不作为历史原件，亦不确认 Seed 的 02-10 显示究竟何时有同稿。

### [METR：Measuring Time Horizon using Claude Code and Codex](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/)

Methods、Results、Limitations：对 Opus 4.5 分别用 ReAct 和 Claude Code，对 GPT-5 分别用 Triframe 和 Codex（并非 GPT-5-Codex）。两组差异作者均未判显著，报告的 bootstrap 胜出占比分别为 50.7% 和 14.5%；它们不是等价性界限，也不是任务成功率。作者重算了受空格/换行误判的分数，检查了其他 wrapper 限制；对 Opus 4.5 + Claude Code 大幅提高 token budget 的初步实验不能替所有配置的预算匹配。该任务包无人互动，不能据此推人机协作产品效用。落在 Ch66 已有 `model × benchmark × harness × environment × scorer` 身份与同题重复对照；无需另写产品名称或生命周期结论。

### [DeepSpeed v0.18.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.6)

正式 release 字段 `2026-02-12T23:21:28Z`，北京次日。原方案的 hook 在单执行路径可直接取齐 leaf 的工作集；[PR #7825](https://github.com/deepspeedai/DeepSpeed/pull/7825)及[确切 tag 实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.6/deepspeed/runtime/zero/partitioned_param_coordinator.py)显示，多输出叶模块的 backward hook 可能同时改 in-flight registry 参数状态。最终版本仅在 leaf 的反向路径启用 owner 登记；后到线程等待同 `ds_id` 的在途 event，锁外等，不重复 fetch。`finally` 也通知等待线程，通知不是无错误参数就绪的承诺；这不串行化所有 leaf 或保证跨 rank 恢复。patch 在发布前已合并；本次采用 release 交付边界及公开回归结构（多输出、autograd 多线程、leaf/non-leaf），未运行回归。

同版 [#7806](https://github.com/deepspeedai/DeepSpeed/pull/7806)让 AutoTP 切分可声明 parameter pattern 和不等宽 fused sub-block，[#7827](https://github.com/deepspeedai/DeepSpeed/pull/7827)纠正 `use_default_specs` 控制是否合并模型 preset，不是默认 `partition_type=none` 的开关。这影响定制模型的配置解释，不等任意正则或 layout 已正确；Ch37 的 fused layout/固定输入 forward、backward 等验证仍适用。[#7821](https://github.com/deepspeedai/DeepSpeed/pull/7821)和 [#7829](https://github.com/deepspeedai/DeepSpeed/pull/7829)保留为该版 eval 与 ZeRO2 梯度路径的具名变更，不授跨版本保证。仅把此前 Ch41 缺失的“并发消费者与工作集 owner”写入 Stage 3 生命周期，原邻接的外部参数访问协议不改。

### [Olmix v1](https://arxiv.org/html/2602.12237v1)

§§3.1–3.4：训练较小 proxy swarm、拟合各下游响应，再在有限 token 与重复约束下求混合比例。旧解只在原域集和目标下成立；§§4.1–4.4 的 FullMixtureReuse 将未变域合组，冻结组内**条件比例**，重算该组总质量及受影响组份额。PartialMixtureReuse 可重开影响同一批下游任务的旧域；§5.2 的 Stack-Edu 与 DCLM 软件开发域是高耦合反例。§5.1 的五次域更新，目标 1B 参数/100B token：作者报告 full 分支得到全重算相对基线收益的约 95%，少 74% proxy runs；partial 得到约 98%，少 67%。这是当组作者设置，不是所有能力持平、target training 省 74%、通用缩放定律或端到端成本实测。Appendix C 把对数线性代理及问题的已解性作为分析条件，未将 proxy-to-target 与参数估计误差算进保证。既有 Ch27 有跨 checkpoint 的在线/近在线候选变更，但未明确同阶段语料**域集**变化如何复用；只将这条离线边界写进版本化配方，保留耦合未知时的全量重扫对照，不另立 owner。

## 5. 缺口与下一步

无本窗尚可执行的普通待办。以下为本窗终态保留项，不用于正面证据、Books、性能、安全或无遗漏断言；符合各项重开条件时只按身份定点恢复。

- **周频历史切片**：Ai2 Papers 缺 02-08～14 具日期的当时目录（Latest 的五项不能代完整 Papers）；Reflection Newsroom 和 Physical Intelligence 按停止指令仅保留缺口，恢复须授权并有官网目标段。Sand MAGI-1 需要目标事件的官方版本说明或日期归档；现有有限空页不等从未发布。日级机构目录依各 Daily §5 的原停点，不再请求同 14 源整周历史；腾讯不补查。
- **日级日期与早稿**：[TSR-Adam](https://arxiv.org/abs/2602.08007v1)、[paired McNemar](https://arxiv.org/abs/2602.10144v1)本轮只把 arXiv 窗限收窄到 02-09～10、02-10～12，仍缺可定日公告或精确同正文公开原件。McNemar 等 [Daily 02-13](../../02/13/README.md#5-缺口与下一步)／[02-14](../../02/14/README.md#5-缺口与下一步)的具名 OpenReview 验证/API 停点不重试，不把会议标签当首次公开。SAGE 和 Hydra-Nav 都只采用可定的 arXiv v1，Seed 较早列表需要作者当时可见正文或带时间公开归档，取得后只重开首发关系。BagelVLA 已去重、无新增 Books；Seed 02-10 的标题标签只留早稿线索。FLAC 仍缺当时 Seed 正文与原始发布字段，不将已核为 02-16 的 arXiv 版本倒灌。
- **FERRET**：[Daily 02-14 原件请求](../../02/14/README.md#5-缺口与下一步)仍缺官方 Feb13 记录和当时正文版本/适用日期解释；不追停掉的下载路线，不把后提交的 arXiv 补成同日早稿。
- **Forge 与 Qwen3.5**：Forge 的可证中文 02-12 技术稿及 Ch36 已由 [Daily 02-13](../../02/13/README.md#4-证据与知识整合)核完，英文 [02-13 原文](https://huggingface.co/blog/MiniMax-AI/forge-scalable-agent-rl-framework-and-algorithm)和 02-14 标签两者尚无独立重要修订，不重复计。Qwen3.5 可见博客标签 02-15 和官方 News 02-16 都不证明 02-14 当时有正文；若出现落在本窗的原始正文和发布日，才重开事件身份，不把模型权重或抓取时间当证明。

窗外材料：原档 02-15 条目只按原日期冻结，不迁移旧结果或把它们补入当前周窗，不从 W07 扩张到相邻周。其他七份日报的中心争议保留准确到具体子命题，不随有效结果一并改判。

## 6. 复核

复核者：`/root`（非本报告研究作者）；非写入者 `/root/w07_recover` 已回读 Ch27、Ch41 实际段落、相邻章节论证和 Review notes。

结论：通过

独立核对七日覆盖、29 个周频入口、52 行旧档原物及八个新家族的准入、证据与处置。定点复读 Hydra-Nav 精确 v1 PDF 封面、§3.5 和评估限制，核官方响应时间与本地 SHA-256，不用 HTML 内页或 Seed 标题猜最早正文；核 MolmoSpaces 过滤后真机对照与 SAGE 训练/推理预算分账。区分 DeepSpeed 在途事件唤醒和成功就绪、Olmix 域比例复用和省总训练成本、METR 的脚手架差异不显著和等效。对照 Ai2 Latest 的范围外条目、Ray tag commit 与 release、Forge 同家族及 Qwen 窗外日期。具名外部原件保持隔离；机械检查另行，不代替证据复核。
