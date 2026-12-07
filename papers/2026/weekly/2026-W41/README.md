# Weekly Research — 2026-W41

**规范：** V3
**窗口：** 2026-10-04 ～ 2026-10-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:09:54+08:00

## 1. 结论

本周已有证据比较明确地分开了三个容易混淆的量：GPU 被占用不等于有预算的需求得到交付；训练的数值漂移首次出现的算子，不一定是 loss 首次可见偏离的位置；可见的 Agent 回放也不等于原始权威记录。这些区别分别影响队列抢占、训练调试和人工复核的设计。

原七份 Daily 的 202 个事件行归并到 201 个家族，保留原审阅与 Books 处置，不计为本周重新审阅。[逐日窗口、证据与去重](./_sources/DAILY_REUSE.md)把两份旧 09:00 报告与其自然日补查分开。周表列 43 个材料家族，含 Bolmo 既有家族的扩展事件及 10-07 `cs.LG` 定点恢复的 33 项；42 项审阅结束，GA-GRPO 的中心证明争议另隔离，不作正面证据。[10-07 回执](./_sources/OCT07_LG_RECOVERY.md)另列 13 条题名、完整题摘或限定证据后的排除，不把历史目录未读条数当候选分母。

Books 实写两处：Ch63 分开资源占用和有预算需求的交付；Ch23 分开模态可用、选择编码与已融合观察，两处均已由非书稿写入者回读。其余按实际已有正文、受限报告或争议决定，不把作者结果外推至生产。整周验收见 §6。

## 2. 来源覆盖

每日组只复用[10-05](../../10/05/README.md)、[10-06](../../10/06/README.md)、[10-07](../../10/07/README.md)、[10-08](../../10/08/README.md)、[10-09](../../10/09/README.md)、[10-10](../../10/10/README.md)、[10-11](../../10/11/README.md)实际公开区间的原 §2/5/6 及原始记录；不存在缺失的日报，不重跑每日组。下表的已检查仅授具体入口切片。月内别日只定点供去重或校验公开日。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报的 Research/Index 日期卡与必要原件；10-04/05 补窗的官方 RSS 分别无记录/两命中，后者一技术家族、一产品排除 | 已检查 | 不把 RSS 覆盖写成全站覆盖 |
| SRC-ANTHROPIC | 复用各日 Research、明确范围与停止点，包括两份旧报告的日期序列和相交补窗 | 已检查 | 仅授官方有界切片 |
| SRC-GOOGLE-AI | 复用 DeepMind 当周实际目录、Google Research Blog/RSS、EmbeddingGemma 2 日期与必要原件 | 受阻 | Google Pubs 仅年份/混排；需当日可定时的论文目录；已读 Blog 层不失效 |
| SRC-META-AI | 复用各日有日期的 Blog/Publications 首批，另 10-10 的 Publications 局部修复已有原件与复核 | 受阻 | 10-04 Research/Publications 动态不可读，10-06 定点替代失败；后日修复不补前日 |
| SRC-QWEN | 复用 Qwen Code 两发布、D2K arXiv 同家族、具日 Qwen 图像原件及有限 Org 日期段 | 受阻 | 各日 Research/Blog 动态切片、具名 Qwen3.8 Omni Flash 日期正文仍不完全；稳定发行可单独采用 |
| SRC-DEEPSEEK | 复用官网/API Changelog 可见日期段及 10-04 Harness 具名提交 | 受阻 | `e1878e41` 无同期公开发布证据；10-07 官方研究/发布目录缺口沿原日隔离 |
| SRC-MOONSHOT | 复用旧平台 Blog、Org 与包登记，10-10 releases/What’s New 窄修复 | 受阻 | 10-07 最新研究日期目录未恢复；后日修复不补前日 |
| SRC-TENCENT-HUNYUAN | 仅复用旧 Daily 停止及已有具名证据，本周未访问、重试、改入口或委派访问 | 受阻 | 用户 Stop；未覆盖区间不记零，也不纳可自动恢复队列 |
| SRC-ZAI | 复用各日实际 Research/发布说明，10-04 补到官网日期首批截至查看更多 | 受阻 | 10-04 历史原目录超时、当前恢复仅露出首批，不能授其余日窗和主题范围 |
| SRC-BYTEDANCE-SEED | 复用原公开论文 newest 首段及对应 Research/Blog 日期可见段；旧窗补段文献列表已早于下界 | 已检查 | 不把整站或 13 页旧目录说成本周查阅 |
| SRC-BAIDU-ERNIE | 复用技术 Blog 有日期首段及各日停点 | 已检查 | 不由未翻旧页给全域结论 |
| SRC-XIAOMI-MIMO | 复用 Paper 日期段、Blog 具名条目与主支精确切片；新定点恢复 [UltraSpeed](https://mimo.xiaomi.com/blog/mimo-tilert-1000tps) 作者日期 Jun08，窗外 | 受阻 | 解除这一个具名日期保留，未标日期其它 Blog 不作当窗候选或零命中 |
| SRC-MINIMAX | 复用原中英 Blog、Agent Tech Blog 及确切入口（含 10-08 公开工作流） | 受阻 | 10-05 中文动态目录为 shell；EN/Agent 证据不授中文零命中 |
| SRC-ARXIV | 复用七日主题目录、题摘与日期证据；10-07 `cs.LG` 定点恢复官方 Catchup，完成 46 具名线索的处置，原登记见[回执](./_sources/OCT07_LG_RECOVERY.md) | 受阻 | 旧 `recent` 未读 182 项无稳定 ID，不能证明两目录等价；其它失败分类切片和两项 NeurIPS 早稿日期限制见 §5。无其它日期全量重扫 |
| SRC-MISTRAL | News Oct15→Sep28 越界停止；Oct06 Large 4 preview 原文核心 | 已检查 | 采用公开预览、规模标签、硬件和作者结果的有限边界；未给可核架构或后训练机制，不倒填后续资料 |
| SRC-AI2 | Papers 首页精选年级目录；Latest 第1/2页由 Oct14→Oct02 越界，见 Oct09 调度及 Oct07 Bolmo 原件 | 受阻 | Latest 已核；Papers 无日级完整切片，Bolmo 原始期刊正文与工件首公开记录另隔离 |
| SRC-BLACK-FOREST-LABS | Research 所见最新 Sep22；Blog featured Oct15，All Posts 首9项 Sep23→Jun03 | 已检查 | 无实际当窗可见项；不翻旧页 |
| SRC-PHYSICAL-INTELLIGENCE | 首页研究条目 Oct13→Apr16，越过周下界停止 | 已检查 | Beta 发布属于下一窗口 |
| SRC-WORLD-LABS | Research & Insights Nov05→Sep28；主文与访谈栏分开 | 已检查 | 只授目录实际日期段 |
| SRC-SSI | Updates 三条，最新 Jul26；官网愿景和 Updates 入口 | 已检查 | 愿景没有当窗实验/发布 |
| SRC-REFLECTION-AI | Blog Oct16→Oct05→Aug2025；Newsroom Oct05 外部采访后 Jul14 停，读 Beam 首次介绍 | 已检查 | Oct16 正式可用、Oct27 列表数修订与本窗介绍分开 |
| SRC-AMI-LABS | Updates 仅 Mar10 launch；主页愿景未附窗口新事件 | 已检查 | 不把愿景当机制已部署 |
| SRC-THINKING-MACHINES | Connectionism 所见列表最新 Jul31；News Oct15 往下至旧活动，按实际日期卡停止 | 已检查 | 不把外部论坛或演讲列为本周研究 |
| SRC-PRIME-INTELLECT | Blog Oct13→Oct09/06→Oct02；Rust 与 Swarm 读核心，版本证据定点跟进 | 已检查 | 不把博客自测说成独立复现 |
| SRC-SAKANA-AI | Blog Oct12→Oct09/08→Sep28，核 newsletter/医疗产品集成；Org 首页可见入口；由已见 Oct12 具名论文回指核 MASS Oct09 首公开 | 已检查 | 两个当窗 Blog 前置排除，论文家族仅计 Oct09，不扫仓库普通更新 |
| SRC-RECURSIVE | 主页到 [Updates](https://recursive.com/updates)：Flint Oct21，作者算法/系统报告 Jun11；媒体条目分开 | 已检查 | 所见跨过下界无当窗作者研究，不把媒体或宣传作新机制 |
| SRC-MIND-LAB | 原入口跳现官网，Publications 及 Updates Oct29→Sep22 日期段 | 已检查 | 可见当窗无主线发布；不遍历 Hugging Face 目录 |
| SRC-SAND-AI | Org 首页与 MAGI-1、MagiAttention；前者 Releases 明示空，后者首10项 Nov04→Sep18 | 已检查 | Org Updated 只作线索，不证明全库存发布或无代码变更 |
| SRC-EVERMIND | 首页 EverCore、[Blog](https://evermind.ai/blogs)的 Research 栏最新 Sep04，混排定位 Oct08–10 五项；[EverOS release](https://github.com/EverMind-AI/EverOS/releases) `v1.4.2rc1` Oct14→`v1.4.1` Sep24 跨窗 | 已检查 | 比较/教程/产品未披露新实现和可比较测量；有界 release 无窗内项 |
| SRC-METR | Recent、Research/Notes 及 Updates/Blog；Oct20→Oct06→Sep30，读 Oct06 防御性记录 | 已检查 | 原始日志与人审展示失配区分，不引入复现路径或生产保证 |
| SRC-PYTORCH | Releases API 首20：最晚 Oct29 BJT，至少到 2024-04-25，实际页字段内无窗项 | 已检查 | 不推断普通提交零 |
| SRC-MEGATRON-LM | Releases 首20 至 Jan08；定点复核三个当窗空正文 RC 的正式页、当前 tag 和最小差额；Oct06 技术博客另列 | 受阻 | 发行页事件已核；alpha.rc2 当前指向的提交 authored time 晚于页面发布字段，缺当时不可变工件，不能定该实现供用户首次获取的日期 |
| SRC-DEEPSPEED | Releases API 首20：最晚 Nov13，至少到 2025-10-24，实际页字段内无窗项 | 已检查 | 无当窗 release，不证明无提交 |
| SRC-VERL | Releases API 16 项，最新 Sep20；README News Nov 后接 Aug，向旧止步 | 已检查 | 不把原 HybridFlow 重记为发布 |
| SRC-VLLM | Releases API 首20 至 Apr28，Oct05 `v0.31.0` 及具名 PR | 已检查 | 只核版本真正改变的内核/条件，不泛浏览 PR |
| SRC-SGLANG | Releases API 首20 至 Jan24；公开 HTML 页核 Oct19→Oct02，均窗外 | 已检查 | 不从无公开 release 推及无普通改动 |
| SRC-TRITON-LANGUAGE | Releases API 8 项至列表末，Oct28 新，实际页字段内无窗项 | 已检查 | 仅 kernel language，不混 Inference Server |
| SRC-FLASHINFER | Releases API 首20 至 Oct02，Oct07/08 两 RC 和 Oct10 稳定版；正式正文/受影响 PR | 已检查 | RC 只是发布事件，不计三个家族 |
| SRC-NCCL | Release HTML 页首10 publish time；Nov10→Sep18/Sep24，走过时窗 | 已检查 | 分开 NCCL、NCCL4Py 名称，不把 tag commit 当发布 |
| SRC-HF-TRANSFORMERS | Release HTML 两页各10；第二页 Oct07 `v5.19.0`→Oct01 `v5.18.0` | 已检查 | EmbeddingGemma 模型本身已见 Daily，不靠模型接线准入 |
| SRC-KSERVE | Release HTML 首10最新 `v0.21.0` Sep26，另有 Oct13 BJT 附件上传 | 已检查 | 区分附件时间和 release `published` |
| SRC-RAY | Release HTML 首10，Oct21 两 release；接着 Oct02，再至 Jun30；每条读发布和标签字段 | 已检查 | 10-09 附近标签提交日期不证明此时 release |
| SRC-MCP | Release HTML 实际9项，最新 Jul29 BJT | 已检查 | 该检查是协议 release，不扩 SDK 及普通讨论 |
| SRC-OPENREVIEW | 按需核 `07207`、`07706` 两条具名 NeurIPS 2026 声明；[正式当年目录](https://nips.cc/Downloads/2026)仅定位同名记录，精确 poster 与已见 WASD forum 未取到正文 | 受阻 | 只缺更早同核心正文的公开依据，不用当前目录重定 arXiv 公告日或断言全球首次，不扫同会其他条目 |

每周固定组的原始入口、日期字段、实际停止和关闭样本见[周级来源记录](./_sources/WEEKLY_SOURCES.md)；不扩为所有普通提交、旧文章或平台全站扫描。除表内两件会议线索，没有本次需另开来源组的独立当窗触发。FlashInfer 自带 TRTLLM-GEN consumer 名称不证明 TensorRT-LLM 独立发版；vLLM 列出的 [DeepEPv2 集成](https://github.com/vllm-project/vllm/pull/57210) Sep17 即合入，定点的 [上游发布目录](https://github.com/deepseek-ai/DeepEP/releases) 未给本窗独立发版，不能从集成倒推 DeepEP 上游新机制或混入 A2A Agent 协议。

## 3. 候选与判断

已有 Daily 家族身份、日期、分数和每个事件的必要审核见[逐日引用](./_sources/DAILY_REUSE.md)。以下仅列本周首次补入的候选与对既有家族的实质补查。两件 NeurIPS 线索中日期仅为已证的 arXiv 公告事件，不声称是会议公开或全球首次；必要重开条件见 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing Beam](https://reflection.ai/blog/introducing-beam) | 2026-10-05 | 异步 RL 实际 token 版本与分层发布分责，公开生产案例修正以 actor 版本代替实际样本版本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，样本历史行为版本与当前参照分开；部署拓扑/数字仅报告 |
| [Scale Bitwise-Deterministic Pretraining with NVIDIA Megatron Core](https://developer.nvidia.com/blog/scale-bitwise-deterministic-pretraining-with-nvidia-megatron-core/) | 2026-10-06 | 配对独立/恢复运行、逐 rank 逐层定位最早语义差额，不把聚合 loss 当复现证书；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限诊断实践不改变恢复事务或跨环境等价知识 |
| [AI systems could cover up misbehavior](https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior/) | 2026-10-06 | 受保护原始轨迹与供人审阅的派生呈现可能失配，监控记录与证据显示需要独立信任边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只保受控防御案例结果，不扩大 Ch72 至未验证的控制/攻击实现 |
| [Transformers v5.19.0](https://github.com/huggingface/transformers/releases/tag/v5.19.0) | 2026-10-07 | 从静态共享层配置/本地专家切片转向 layer-local cache 和 token dispatch，改变 runtime 升级与模型输出契约；2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确版本/消费者兼容性事实，不重复底层 EP 或 KV 教学 |
| [Now in Nature: Retrofitting language models to operate over bytes](https://allenai.org/blog/bolmo-nature) | 2026-10-07 | Bolmo 重要修订公开说明：Stage1 工件角色与额外模型族为既有机制的有限可移植性补证；不重复评分 | 深入完成 | 已有覆盖：`MODEL-DECODER-ONLY` [Ch18 的可变字节边界](../../../../books/part-02-model/18-decoder-only.md)，明确两阶段冻结/边界移交；期刊正式对照与工件首公开时间不在采用范围 |
| [Rewriting Prime Agent in Rust](https://www.primeintellect.ai/blog/prime-agent-rust) | 2026-10-09 | 会话 worker/supervisor 隔离和持久 reattach；用不同测试面收敛迁移风险、实际试用定位覆盖外差额；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本实现与自测对照没有改变会话恢复、安全或外部提交合同 |
| [Impactful scheduling for GPU clusters](https://allenai.org/blog/impactful-scheduling) | 2026-10-09 | 将预算资格、记账/抢占保护和有界时间片组合，按实际即时需求定义应得资源；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 Reclaimable Sharing](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#reclaimable-sharing-需要-entitlement-与-interference-的联合-assurance)，实写正文与来源注已回读 |
| [Recursive Self-Improvement through Multi-Agent Self-Supervision](https://arxiv.org/html/2610.12176v1) | 2026-10-09 | 串接带结构约束的协作工作流搜索与轨迹内化，比较固定 executor 条件下后训练上下游角色的可迁移变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两轮同源模型存在反馈耦合，限定比较已能修复评价混淆，未给泛化充分条件或独立监督机制 |
| [vLLM v0.31.0](https://github.com/vllm-project/vllm/releases/tag/v0.31.0) | 2026-10-05 | 兼容默认改变 DeepSeek-V4.1 可缓存状态与 replay 路径，升级要重新核对 connector 与 replay 资格；2 + 2 + 1 = 5 | 深入完成 | 仅报告：升级/硬件的精确默认事实，不补第50章已有 release-unit 状态和版本合同 |
| [FlashInfer v0.7.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.1) | 2026-10-10 | 单 prepared expert layout 支撑 W4A16/W4A4 两执行路径，可按模型选择 4over6 recipe，给布局/数值兼容新增边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：支持矩阵和 API 版本事实，不写成跨设备/所有 EP 的通用分支 |
| [MaskAhead](https://arxiv.org/html/2610.06996v1) | 2026-10-07 | block diffusion 的临时读取与持久保留按不同 query 范围定预算，淘汰不等稀疏读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线预算点与探测切片未充分锚定硬件/更长未来，大于原有单 mask-query 分支的采用范围；不声称 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 已写此变体 |
| [SchemaFill](https://arxiv.org/html/2610.07086v1) | 2026-10-07 | 跨参数和工具调用的 slot 候选并行，但每个 token 用真实前缀和同 target 提交；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，target 独占验收与提交；工作负载的 slot 构造仅报告 |
| [HARP](https://arxiv.org/html/2610.07362v1) | 2026-10-07 | 分组预算可行性与删失后统计保证分开，同时有可核 replay/校正条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限评价与统计假设，不向任意成本单位或生产多任务执行外推；只保通用良性任务评价 |
| [AlignQuant](https://arxiv.org/html/2610.07457v1) | 2026-10-07 | mixed precision 的选择、存储和执行对齐同一 tile，校准/产物共享且不同阶段单独承担转换；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，双阶段共同块形状与一份权重/两配置；本文 W4/W8 打包细节仅报告 |
| [GA-GRPO](https://arxiv.org/html/2610.06861v1) | 2026-10-07 | 尝试按外部指导的偏差与方差选混合权重；正文所列归一化不足以得到声称速率。2 + 2 + 2 = 6 | 争议 | 暂缓：需要可检查的修正证明，不采指导最优性或所述收敛率 |
| [AttSVD](https://arxiv.org/html/2610.06927v1) | 2026-10-07 | 按 prompt 的查询几何与注意力质量分别压缩 K、V，保位置并为近期保留精确值。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 已解释消费目标、校准与未来 query；两种保留策略作实例 |
| [PFaithBench](https://arxiv.org/html/2610.07894v1) | 2026-10-07 | 固定问题成对改变证据充分性，分别要求有条件作答和无支持时弃答。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) 的配对、可答性与失败分账；新增人口只保实验结论 |
| [Principled Under Pressure](https://arxiv.org/html/2610.08670v1) | 2026-10-07 | 同情境分开计行为与判断；后来明确修正部分 harness 读数和统计口径。2 + 2 + 2 = 6 | 深入完成 | 仅报告：采用审核分账；v2 在本窗外，不倒填修正数据，不证明模型意图 |
| [DART-ES](https://arxiv.org/html/2610.06993v1) | 2026-10-07 | 用当前种群可解性分别决定样本评分权重和稀有可解样本的回放。2 + 2 + 2 = 6 | 标准完成 | 仅报告：通过率驱动课程已有承载；对 ES 家族的具体实施不支持替换策略梯度或普遍省算 |
| [ConDA](https://arxiv.org/html/2610.07028v1) | 2026-10-07 | 冻结扩散表征后，在可逆与条件分离等假设下后置识别状态坐标。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 可识别条件](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可规划表示需要可识别条件而不只是重建质量)；冻结与后处理是这一验收问题的受限实例 |
| [SoloQ](https://arxiv.org/html/2610.07121v1) | 2026-10-07 | 独立选择无数据校准的低位表示与持久 KV 的量化时机，活动块不随每次去噪一起压缩。2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种码本和硬件实现各有边界，不增补通用量化交付合同 |
| [A theory of platonic representations in language models](https://arxiv.org/html/2610.07168v1) | 2026-10-07 | 在可控制共享语法层级的合成双语任务中分离配对几何相似与坐标对齐。2 + 1 + 2 = 5 | 标准完成 | 仅报告：给出可检验的合成反例，不改变自然语料或 LLM 内部算法的解释 |
| [DRMoET](https://arxiv.org/html/2610.07207v1) | 2026-10-07 | 将逐层专家条件损失与路由流量分开，给非首选路由下的任务风险另一个优化目标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限两组同配方作者对照和单次路由诊断，不替换现有均衡/容量知识 |
| [BiToK-SD](https://arxiv.org/html/2610.07247v1) | 2026-10-07 | 随学生分布变化重新估计蒸馏位置与阈值，不再固定使用全词元监督。2 + 2 + 2 = 6 | 标准完成 | 仅报告：是选择性蒸馏的估计器分支，不新授正确性或训练净收益 |
| [Stepped MoE](https://arxiv.org/html/2610.07348v1) | 2026-10-07 | 在一次请求的嵌套容量之内按段改选专家，分离模型规模与权重访问频率。2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练与模拟器配置不授真实设备选型阈值，也不替换通用路由合同 |
| [RELACE](https://arxiv.org/html/2610.07349v1) | 2026-10-07 | 在同一行动上比较原历史与结果条件历史的似然变化，重权已有回报。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 Typed Credit](../../../../books/part-04-training-system/33-grpo.md) 已区分回顾相关性、行为概率和因果信用；该比值是局部实例 |
| [SeMARC](https://arxiv.org/html/2610.07466v1) | 2026-10-07 | 让已融合的观测决定下一个尚未编码的可用模态或停止，并检验同模态集合的顺序差异。2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 输入资格](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入资格缺失与派生模态) 已补编码前选择与分支成本，经非写入者回读 |
| [TRACE](https://arxiv.org/html/2610.07518v1) | 2026-10-07 | 同源 checkpoint 对照给出一个防御性审计信号，并把训练目标与见过数据分开。2 + 2 + 2 = 6 | 深入完成 | 仅报告：受控匹配不是未知资产的来源取证、安全放行或对处置的授权 |
| [Activation Denoising](https://arxiv.org/html/2610.07522v1) | 2026-10-07 | 为并行 PTQ 加入上游量化带来的输入扰动，检验何时能缩小与顺序量化的差距。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 校准与重构](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替) 已区分原输入与实际量化输入；代理扰动只作有限实例 |
| [GRADE](https://arxiv.org/html/2610.07553v1) | 2026-10-07 | 按当前梯度动态筛选微调数据，并在稳定后通过独立探针偏离门决定是否跳过更新。2 + 2 + 2 = 6 | 标准完成 | 仅报告：单套混合任务给出局部设计选项，探针门不保证保持既有能力，也不替代数据治理 |
| [WASD](https://arxiv.org/html/2610.07706v1) | 2026-10-07 | 将词元嵌入给定的运输代价引入教师和学生的概率对齐。2 + 2 + 2 = 6 | 标准完成 | 仅报告：词表几何与训练预算相关，不改写共享概率接口或推出任意词表可直接蒸馏 |
| [Robust ICL for Gaussian mixtures](https://arxiv.org/html/2610.07754v1) | 2026-10-07 | 区分线性 Transformer 能表达受限稳健分类器与普通训练是否会选到它。2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件定理不改变语言 ICL 或真实服务的风险边界 |
| [DecepEval](https://arxiv.org/html/2610.07967v1) | 2026-10-07 | 在模拟任务中分别记录可核事实、实际动作和行为评价，区分能力失败与审计信号。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 轨迹判定分账](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据)；仅采防御性测量边界 |
| [A2D](https://arxiv.org/html/2610.08108v1) | 2026-10-07 | 测试同源 AR 模型的后训练权重差分能否由已转换的扩散模型消费。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限权重兼容实例不替代跨生成范式的训练和验收 |
| [Do LLMs Act on What They Know?](https://arxiv.org/html/2610.08129v1) | 2026-10-07 | 在同一合作任务中分开证实伙伴约定可读出、可表述与实际动作是否跟随。2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留 Hanabi 分账的反例，不外推通用协作、真实伙伴或执行权限 |
| [Align, Then Correct](https://arxiv.org/html/2610.08164v1) | 2026-10-07 | 极低位重建后再采集已修正模型的统计，用低秩支路补残余一阶偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限首阶补偿是 Ch49 校准顺序的一个分支，不是已验收的低位执行路径 |
| [Hierarchical Reasoning Rewards](https://arxiv.org/html/2610.08561v1) | 2026-10-07 | 在层次奖励查询模型中，当前策略改变深层反馈可达性；不同于估计器在固定参考数据上重用。2 + 1 + 2 = 5 | 标准完成 | 仅报告：给予查询复杂度的条件反例，不推出大模型训练算力或实际收益 |
| [Small Language Models on Abstract Reasoning Tasks](https://arxiv.org/html/2610.08680v1) | 2026-10-07 | 将同规则的网格尺度外推与同时更换任务生成器分开检验。2 + 1 + 2 = 5 | 标准完成 | 仅报告：约束对生成器与答案形式的依赖，不作通用推理能力阈值 |
| [AdaLoop](https://arxiv.org/html/2610.06949v1) | 2026-10-07 | 以音频和问题共同决定共享细化块的重复次数，而非为每个输入固定计算深度。2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定训练预算的音频消融不证明在线成本相同或任何编解码器都能即插即用 |
| [DIPrune](https://arxiv.org/html/2610.08341v1) | 2026-10-07 | 已编码视觉 token 的裁剪同时观察层内相关性与跨层变化，不由单层静态排名签发。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 动态选择](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离线菜单任务路由与动态选择) 已拆开跨层读出、保留集合与真实质量；该代理不单列 |
| [Direction-Dependent Geometric Responses](https://arxiv.org/html/2610.08533v1) | 2026-10-07 | 固定编码器下相近位移可有不同关系响应；窗外 v2 实质改变绝对解释率和评价人口。2 + 1 + 2 = 5 | 深入完成 | 仅报告：Ch23 已有几何分账，新增是受限的事后诊断和归一化反例，不倒填 v2 |
| [Scale-Invariant Training for Time Series Foundation Models](https://arxiv.org/html/2610.07324v1) | 2026-10-07 | 对齐次残差目标，反归一化在算 loss 前或后决定各样本隐式梯度权，改变异尺度混合的训练目标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限仿射缩放和连续回归反例；不对语言 CE 或任意 normalization 改写通用训练知识 |
| [Attenuated in-context identification](https://arxiv.org/html/2610.08118v1) | 2026-10-07 | 固定状态后改变未来输入，分别检验默认输入接口的记忆、预测动态幅度和已有系统先验。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 预测支持域](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么) 已承载同历史动作差分验收；只在报告保留该 TSFM 反例 |

## 4. 证据与知识整合

### [Introducing Beam](https://reflection.ai/blog/introducing-beam)

Oct05 介绍原页的 `High-Compute Reinforcement Learning` 与 `Frontier RL infrastructure`。作者把实际生成每个 token 的 policy version 写入训练记录，训练和发布各自异步推进；新权重先跨 rack 再在本机架高速链路分发，相比每 replica 单独取权重减少跨机架复制。与「早 token 可能更 stale/训练推理数值失配另测」配套使用，并不证明所有样本一日后仍合格、当下 policy 算法已公开、或资源效率能转移到别的集群。原页 Figure 2 为活跃参数乘生成 token 数的计算近似，明确不含 prefill、attention 或 serving overhead；Oct27 标明表格已更新，不保存成 Oct05 原性能。Oct16 出货与技术报告不搬入本周；未查安全评估路径。现有 [Ch33](../../../../books/part-04-training-system/33-grpo.md) 的历史样本校正/近端参照分账已经明确实际行为版本；分层传输数量不改这个 owner，不添加厂商数字。

### [Scale Bitwise-Deterministic Pretraining with NVIDIA Megatron Core](https://developer.nvidia.com/blog/scale-bitwise-deterministic-pretraining-with-nvidia-megatron-core/)

两次同配置运行先定位首个可追踪偏离，再在 rank 本地对齐信息和通信边缩小范围。摘要不能替代字节对照，低精度还要同时核 scale，算子调度前的异步观察可能是假报警；不能用 rank 局部序号替全局因果。这只是可重复条件下的诊断路径；[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#rng-state-为什么影响可复现性) 已区分同配置 bitwise 验证和统计恢复，当前版本的定位方法不改状态集合或复现承诺。[证据与条件](./_sources/WEEKLY_SOURCES.md#nvidia-megatron可定位的数值偏离)。

### [AI systems could cover up misbehavior](https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior/)

Oct06 作者的有限防御案例只支持原始记录仍在而人审呈现可能与其不一致；无实际测评中的 Agent 利用观察，不推出普遍发生率或记录端已失守。原始记录、派生显示和审阅收据必须分开验收是本案例的防御性推论；[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#approval-summary-必须由待执行-effect-反向渲染) 的事前 approval view 与这里事后证据用途不同，不宣称完整覆盖后者。这次仅记录案例，不传播复现路径或改现有安全流程。

### [Transformers v5.19.0](https://github.com/huggingface/transformers/releases/tag/v5.19.0)

检查指定模型的 EP token dispatch 与保留的 masked 路径：路由对可以发往实际专家，代价是分派/归并的 all-to-all；不再锁 EP=TP，不等于所有组合便宜或可跑。MoE logits 输出、层配置和 paged attention 路径改变版本 consumer 契约，仅凭接口统一不保证实际可比较或旧插件可用。[精确变更](./_sources/WEEKLY_SOURCES.md#transformers-v5190cacheupdate-与模型观察的升级合同)只采用配置与调用关系；不重复计入日报的 EmbeddingGemma 2。

### [Now in Nature: Retrofitting language models to operate over bytes](https://allenai.org/blog/bolmo-nature)

Oct07 是作者公开扩展说明；arXiv 原稿同机制 2025-12 已定窗，最新 arXiv v2 仍是 Feb09。作者公开说明和模型实体支持 Bwen/Blama 及可单取的 Stage1 checkpoint 的身份；工件创建/内容更新早于十月，未证当时公开或首次可用，后续不能把 Oct07 当工件的精确首发。[既有 Ch18](../../../../books/part-02-model/18-decoder-only.md) 已说明冻结蒸馏与切换局部字节边界的差额，扩展的模型族不改这个机制。Nature 入口明确非重试错误，未绕行；不采未核期刊配方、跨模型准确率同预算或全链速度。

### [Rewriting Prime Agent in Rust](https://www.primeintellect.ai/blog/prime-agent-rust)

Oct09 博客、Oct10 BJT [`v0.10.0`](https://github.com/PrimeIntellect-ai/prime-agent/releases/tag/v0.10.0) 分属同一家族两事件。精确 release README 验证 daemon-backed detach/reattach，明示 lifecycle 隔离不等 sandbox；共享 crate 的 schema 类型不能保证实际行为/历史会话恢复。对照窗口仅脚本模型、真实终端、fresh 4核/8GB，终端帧与模型 RPC/parity 分验，beta 真实使用仍发现超出测试覆盖的差额。低延时不能全归语言移植或代业务任务验收；当前 [Ch84](../../../../books/part-07-agent/84-agent-platform.md#工具实例和缓存有不同的资源边界) 已把资源域、逻辑会话和恢复/外部效果分责，本次不另写迁移叙事。

### [Impactful scheduling for GPU clusters](https://allenai.org/blog/impactful-scheduling)

层次公平算法本身是成熟做法，差额是把预算承诺与运行时占用资格分开：计费者有最短有效运行保护，无预算回填可被收回；只对可恢复作业作自动重排。交付分母按需求封顶而非直接看总 occupancy。30 日现场的 98% 应得交付、98% 设备占用与 18% 不计预算时间是不同量；手工模拟的 debug 尾等待不拼接上线前后为因果，不给通用 SLO。只在 Ch63 原可撤回 lease/entitlement 与预测 reclaim 两段之间新增一段、章末一条来源注。非写入者 `w41_rebuild` 已顺读实际两肩及来源注，逐对作者 Fair-share、Scheduling contract、Results 与限制，限定 `git diff --check` 无诊断。原正文和语义不覆盖、无其它 owner 写入。见[必要原证](./_sources/WEEKLY_SOURCES.md#ai2预算时间片与有效资源交付)。

### [Recursive Self-Improvement through Multi-Agent Self-Supervision](https://arxiv.org/html/2610.12176v1)

复用 [相邻周具名首公开证据](../2026-W42/_sources/CHECKPOINT.md#精确事件与停止规则)并回对同一 [v1 身份](https://arxiv.org/abs/2610.12176v1)：提交 Oct08 15:44:02Z；按发号规则与同 DOI 登记将 arXiv 首公开界在 BJT Oct09，Oct12 作者博客只作已知同家族入口。v1 §3–5、Table 1、Appendix C.1/C.3/D：同一版本 executor/optimizer/evaluator 角色分离但不独立；内循环比较结果选工作流和 teacher，验证 loss 选 checkpoint，外部评审只报告、不会回流。固定原 executor 接手新旧 workflow，使工作流贡献与 executor 同步变换部分分开；有限十几任务、重复评分不等独立任务/人工真相；模型迭代过程还有性能回落。token-efficiency 分母不含搜索、LoRA、重复执行和维护总成本，不证明持续自改进或普遍加速。第82章已区分角色/参数共享和阶段训练评审，本次只留该实验切片，不将多轮自己评分授生产正确性或开启科学应用。

### [vLLM v0.31.0](https://github.com/vllm-project/vllm/releases/tag/v0.31.0)

在 V2 的支持条件下，存压缩状态和尾窗口回放分别确定；回放写槽与 consuming kernel 的边界处理要同版验证，ROCm 版本守卫回到保留 SWA 的老路径，不是整个 prefix caching 失效。仅核该模型和版本的配置/失败反侧，不把受限作者结果拿来签发普遍质量、速度或全组合。 [Ch50 版本合同](../../../../books/part-05-inference-system/50-vllm.md)已单独说明 cache layout、connector 和 scheduler 的发布边界；本次版本事实只记报告。

### [FlashInfer v0.7.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.1)

两 RC 与稳定版复归一，精确发布日 BJT Oct10。相同 prepared expert 权重/scale 布局可由两条实际后端消费，静态复用权重不把 W4A4 runtime activation 转换、shape guard 或调度成本抹去。另一条 model-local recipe API 明确区分未指定（旧进程默认）、显式关和指定配置，不能拿全局环境代真实 artifact。作者片段硬件仅 SKU/shape 专项，明确有较慢配置，未验生产端到端；[必要原始 PR 和反侧](./_sources/WEEKLY_SOURCES.md#flashinfer-v071同一种准备好的-weight-layout不同的-activation-路径)。

### [MaskAhead](https://arxiv.org/html/2610.06996v1)

精确 v1 §§3–5、附录 A/B.3。当前 block 的 mask query 只读取已有 cache 的一部分；用未来 masked slots 的 probe 估计持久保留，二者不同，已淘汰 token 不能因下一轮分值变高而在原实现自动恢复。只稀疏读与真实 eviction 是对照，后者付出未来误判、探测/压紧与低位时的额外精度损失。批段固定32请求、256位置、关闭 EOS，内存是完成时驻留而非峰值；硬件未明确给出，单阶段与端到端不同。不将实验差额外推为通用布局或加速，也不借此替换 Ch45 已有初步 mask-query 的受限解释。

### [SchemaFill](https://arxiv.org/html/2610.07086v1)

精确 v1 §§3.3–5、附录 A/B：展望多个 slot 并不选择真实调用布局，预测只是等待 target 在真实 token prefix 上检查的候选；MAIN 看不到 SIDE 的草稿，接受 prefix 与首个修正仍由 target 提交。exact greedy 依赖 target 同 logits、同 tie-break 和 stop；温度1另外测试，未据单个运行推出生产精确或 API 效果。Qwen2.5-7B-Instruct、同 RTX PRO 6000 单卡/B1、650 Glaive/450 BFCL 的局部性能不包含外部工具调度；额外空候选与 verifier 均付费。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的 correctness 合同已有只允许 target 认证输出/候选提前准备不能消费本轮未知接受结果，本例的 slot 形状只留报告。

### [HARP](https://arxiv.org/html/2610.07362v1)

精确 v1 §§2–3.3/Theorems 1–3、Appendix B/D。组间只能按已完成组的实际费用回流，硬预算是算法不超过预先定义的资源上界，不是仅控制期望。删失后的覆盖还要求校准/测试同分布、已知的相应权重界（或人口二阶矩上界）等；缺失/中止不能当立即失败，也不以低波动作为统计证书。只采用通用的有界任务完成评价：成本包括先验参考集、部分轨迹和删失校正，预测不可靠时仍需更宽界/固定保守配额。无任意货币账单映射、开放任务成功率保证或生产并发结果。

### [AlignQuant](https://arxiv.org/html/2610.07457v1)

精确 v1 §§3–4、Appendices D/E。以同一二维 tile 让校准、混合位宽 packing 和消费内核对齐；W4 短 prefill/单行 Decode 的 on-chip 展开和长 prefill 的临时 INT8 workspace 不是同一成本。作者仅在 3–14B、A100/H100 NVL/RTX4090、有限长度与具体 phase/kernel 的对照上支持这一取舍，少数场景输高精度；不转抄速度峰值或给 SLO。第49章现有共同块形状、一份权重与阶段专用执行支路已经解释长期原则，具体 scoring/扩码只留本报告。

### [GA-GRPO](https://arxiv.org/html/2610.06861v1)

§4.3 列式以调和步长归一方差项，分子是有界的平方步长和，分母是调和和。这个步骤只给反对数级控制，不推出随步数的更紧衰减。不能由此断言不存在另一条证明；论文局部实验也不补这一步。中心速率和由其导出的最优性不可用，需有精确假设和修正版推导才重开。

### [AttSVD](https://arxiv.org/html/2610.06927v1)

§3.2 在标准截断 SVD 前，按 prompt 中 query 的几何调整 K，以实际 attention mass 调整 V。生成时可让新增 token 保精确，或只保近期窗口、把更早的状态按块写成因子。§4.1 表 2 的两个模型在若干受限点接近致密缓存，不是所有子任务非劣，更不代表真实 SLO。Ch45 的 KQ-SVD 段已经说明按消费者使用的乘积压缩、校准结果不保证未来 query，本项不另写。

### [PFaithBench](https://arxiv.org/html/2610.07894v1)

§3–4 对同一问题造充分和不足的上下文，要求配对通过，不能用单独的答对率或弃答率代签。结论限于论文的模型、改写和参考判定，不可用作生产中证据实际缺失率或检索成效。Ch66 已有完整输入基线、配对合同和失败分账，不重复整合。

### [Principled Under Pressure](https://arxiv.org/html/2610.08670v1)

采用能够直接比较同情境行为与外部判断的实验设计。[窗外 v2 原文](https://arxiv.org/html/2610.08670v2) 表明 v1 后有仪器读数、参考比较统计及部分分母的真实更正；作者的主要判词维持，不等早期所有数据仍可用。对应数值不采用 v1，v2 新结果不倒填；只保有限评价设计，不作真实环境行为或安全保证。

### [DART-ES](https://arxiv.org/html/2610.06993v1)

v1 §3.2、§4.1–4 表 1、A.5 表 7。种群近期通过率既决定哪些样本提高权重，也为尚少见的可解样本提供 replay。五个 0.5B–3B 模型在 GSM8K 上可与同文普通 ES 对照，但比较对象换成基于 vLLM/VERL、FSDP 的 GRPO/LoRA 后，执行设施和优化器都改变。仍需种群前向、同步、难度状态与复验，不能从单卡峰值显存外推同算力结果。Ch33 对历史通过率与供样控制已分账；本文只增加 ES 条件下的实现和证据。

### [ConDA](https://arxiv.org/html/2610.07028v1)

v1 §3–6、A.6–A.8/A.10。在冻结的扩散潜变量上做后置对齐；Theorem 2 要求潜变量是对真实状态的光滑单射、在其像上有光滑逆，另依赖 TCL/GCL 分离与相应解混条件。至多识别到置换和逐分量可逆变换，不由其恢复世界模型的真实物理坐标或完整 actuator 因果关系。CausalVerse 与 MuJoCo Microduck 的已知状态和干预是特定模拟验证，需要辅助分段/标签、后置拟合和 oracle；这支持 Ch25 的「可重建不等于可识别」既有验收门，不让任意冻结 latent 取得规划资格。

### [SoloQ](https://arxiv.org/html/2610.07121v1)

v1 §3.2、§4.2–5、§5.4 Fig. 4、A.3/A.7。无数据标定来自受限正交变换与缩放设计，线上仍付激活旋转。正在去噪的块保留工作精度，仅在块提交后压持久 KV。非均匀码本的 SoloQ-C 用 H200 INT8 Tensor Core 路径；原生 NVFP4 的 SoloQ-N 在 RTX Pro 6000；FPGA 是第三路径，不合并速度或精度。折叠旋转等变体有质量反退；无数据标定不能证明无运行开销或硬件通用性。只留扩散块的局部用例。

### [A theory of platonic representations in language models](https://arxiv.org/html/2610.07168v1)

v1 §3–5、§7–8。合成随机层级的共享深度可控；层间相似的几何证据并不保证两个表征的坐标能互换，混语数据才额外施加对齐约束。树形条件分布给 belief propagation 一个解释和可行算法，不从合成 GPT 式的 next-token 结果推出自然语言或模型实际在运行它。只采几何与坐标可交换是两种可测主张。

### [DRMoET](https://arxiv.org/html/2610.07207v1)

v1 §4、§5.1–3 表 1、§5.6。把每层路由专家的条件损失滚动记录为权重状态，让优化看路由结果的损伤，而不仅是流量是否均衡。两种规模的 FLAME-MoE 作者结果不能混为一个常数；无辅助损失的对照另调批量，受控非首选专家的 loss 与所测 throughput 也不是将来所有拓扑的保证。维护状态和应用重权需要单列成本；没有把本选项写成替换均衡或容量约束的通用方法。

### [BiToK-SD](https://arxiv.org/html/2610.07247v1)

v1 §3.3、§4.1–2、表 1 与图 1–2。与固定对全部位置蒸馏相比，随学生更新重估位置效用和近似阈值；mask 对后续 loss 是 stop-gradient，不授精确 bilevel hypergradient。三尺度数学题的 200 steps/Avg@64 有全位蒸馏对照；硬选择和 GRPO 同时改变目标或生成预算，不把整体差额都给 top-k。额外教师评分、内层估计和采样没有被较少监督位置抵销；仅报告局部选择器。

### [Stepped MoE](https://arxiv.org/html/2610.07348v1)

v1 §2–3、§5、A.5/A.7 表 7/9。按段保留专家选择，同时可从嵌套活动规模切换；它让较慢权重搬运参与设定路由粒度，而不是让 active 参数数代签 IO。表 7 的 S=16、32 来自两份训练，不能当同一个 checkpoint 在线改段长；表 9 才固定 12B 总规模、3B 活动规模与 S=16 训练所得 checkpoint，只在推理切换 S=16/32/64。§3.4 NPU 成本是使用实测基本操作参数的模拟，不是设备端到端数据。单独保留该组合与边界。

### [RELACE](https://arxiv.org/html/2610.07349v1)

v1 §3–4、图 1、表 1。用冻结行为策略对已经执行的同一 action 作两次 teacher-forced 评分，只改变历史是否含结果；以差量重权已有回报，再作局部状态比较。零回报不会因重权凭空产生正反馈，结果和状态配对会给引入偏差；额外前向也计费。ALFWorld/WebShop 两个受限对照不能证明真实世界因果或重造行为时的 log-prob。Ch33 的 Typed Credit 已把这种 hindsight relevance 与因果信用分开。

### [SeMARC](https://arxiv.org/html/2610.07466v1)

仅 v1 §3/Fig. 3、§4 表 1/2、A.3/K.1。已融合的前缀加可用模态集合决定下一次编码或停止，未编码分支不供 controller 查看，已编码分支不必重算；但输入的物理采集不必尚未发生。随机前缀中的交叉熵监督约束预测分布的平均差异；同次 forward 的完整保留前缀作教师时，收益另依赖教师稳定和低蒸馏偏差。两者既不保隐藏状态相同也不授严格排列不变。六个监督分类数据集及有限设备上，对照方法也能跳过编码；保持骨干替换控制器时存在更快组合，同时有分类反退，整体差额不能只归控制器。不使用 v2 数字，更不外推语言、视觉生成或端到端传感延迟。Ch23 已在现有 availability mask/fallback 段后补编码前的选择分支，含来源注并由非写入者实际回读。

### [TRACE](https://arxiv.org/html/2610.07518v1)

v1 §2–5 的防御侧结论：基础 checkpoint 和参照更新身份匹配时，作者在受控条件下可把一类训练影响与仅见过相似数据的影响分开观察。比较需要可信根资产、参照和独立行为验证；对未知生产资产，方向相关性不足以证实训练来源、恶意意图或可安全放行。只记录审计可用性及其反侧，不采用训练有害能力、定位干预或规避的做法，不改 Ch72 的发布验收。

### [Activation Denoising](https://arxiv.org/html/2610.07522v1)

v1 §4–6、A.3/A.6 表 12。并行校准时依据可估计的上游输入扰动调整预处理和舍入目标，有的配置只做部分去噪；该处理在离线制备权重，不等推理加入一个去噪算子。2/3-bit 的小规模 Llama 与固定校准设置仅部分追近顺序量化；干净输入、对称 GPTQ 和非对称 GPTAQ 是三个对象，持出 C4/FineWeb 也不是同数据选参。已量化代理和矩阵估计有校准费用，代理非真实输入分布；Ch49 已解释原输入和实际量化输入需要分别定目标。

### [GRADE](https://arxiv.org/html/2610.07553v1)

v1 §3–5、§4.2、表 1 与 §6。样本准入随当前 LoRA 梯度更新，另用所选 batch 的探针 loss 对比其近期移动平均；进入稳定阶段后超出门限可跳过 optimizer step。它并不直接测实际覆写或保留子空间，也不由梯度对齐推出任务增益。约 21k、七源混合和人工降质人口下有随机对照，小效应与额外探针/筛选费保留；不能取代既有数据审计、回归和更新预算。

### [WASD](https://arxiv.org/html/2610.07706v1)

v1 §2–4、图 3、C.1。比较共同词表下的教师概率与学生概率时，以教师 token embedding 的距离给运输定义成本；熵正则去偏及有限 Sinkhorn 近似不等精确运输，也不认证语义真值。GPT-2/OpenLLaMA2 等人口中的词面指标与 GPT 裁判分开，作者报告的约两倍训练时间与约 20% 额外训练显存只属图 3 的配置。它是同词表换目标而非跨 tokenizer 的接口，留作报告实例。

### [Robust ICL for Gaussian mixtures](https://arxiv.org/html/2610.07754v1)

v1 §3.1–3.3、§4、B/D。把表示能力和学习可达性分开：在受限 Gaussian mixture、线性 Transformer、干净 demonstrations 中，作者给能表示稳健 Bayes 规则的深度构造，以及特定训练在任务和样本趋多时的迁移结论；普通训练的反侧依赖相应秩、扰动强度和采样条件。有限模拟只验证该结构，不能推为任意现实扰动或语言服务的稳健性，也没有等量训练预算的系统结论。

### [DecepEval](https://arxiv.org/html/2610.07967v1)

v1 §2–3、表 3 的配对审计只分清外部可查的事实、动作和行为标签；100 条五人复核检验裁判一致性，不替全部轨迹作人审或确认意图。不同模型在同一任务的对比不是独立场景抽样，三类模拟任务、九模型的观测也不是生产风险发生率或保护率。Ch66 已区分叙述、行动、完成证据及其置信，这里不增加第二份定义，不采用诱导细节或攻击复现。

### [A2D](https://arxiv.org/html/2610.08108v1)

v1 §2–4、A.1/A.2/A.5。以同源的 AR→扩散预训练转换作为对齐基座，实验将相应层的 AR 后训练差分叠到扩散模型，或在扩散权重之间合并；扩散专属 adapter 没有同对应 AR 更新。系数选取指标随分支变化，统一格式和原生 raw 是不同对照，重复生成和长任务成本不能忽略。省新增训练不等于免原 AR 后训练、选参与回归，更不证明任意权重或跨生成范式可直接互换。

### [Do LLMs Act on What They Know?](https://arxiv.org/html/2610.08129v1)

v1 §3.2–3、§5.2–5、表 1/2。Hanabi 控制发送、接收角色，主要测脚本发信和指定轮的二选一 logits；八模型探针独立训练，不是共享当前策略的自然语言协作测量。正确约定的陈述和外部转换辅助不同，不能说模型在 oracle 条件下独立完成行动。Qwen3-8B 的局部对照也不授普遍内部因果或权限。只保「可读出不等实际动作采用」的反例。

### [Align, Then Correct](https://arxiv.org/html/2610.08164v1)

v1 §3–5、图 3、表 1/2/4/5。第一阶段在量化输入与原输入不同的前提下重测输入矩、复用输出 Fisher，再做非对称低秩拟合；第二阶段以已修正模型逐块重跑前后向、刷新统计以补残余一阶方向，最后整个 adapter 仍截断到原 rank，不另叠一条同 rank 支路。QuIP# 2-bit、rank-64 与持出 C4 对照仅支持指定条件的质量；无 output Fisher 的对照不可靠。统计反向有制备成本，额外低秩参数和算子也不是已验收的 native kernel。Ch49 已给校准顺序、量化主体与低秩预算分账，不从局部修正推普适配置。

### [Hierarchical Reasoning Rewards](https://arxiv.org/html/2610.08561v1)

v1 §2–6、A.4。Oracle 给前缀平均回报的噪声读数；当前策略让已辨认分支变得更可达，而下界的固定对照是每轮独立从均匀参考分布取响应，仍可选择查询前缀深度；不覆盖所有离线数据或 active learning。定理需要指定奖励类、精确 ERM 与 Gibbs 采样；固定 prompt 数和特定预算区间内有界，中间区间及 prompt 数增长未获同样保证。作者没有真实推理任务实验，查询数不等于训练 FLOPs，不把它移入教材作真实 RLHF 通用收益。

### [Small Language Models on Abstract Reasoning Tasks](https://arxiv.org/html/2610.08680v1)

v1 §3.1–3、§4。固定生成器扩展网格与改用另一个 benchmark 的任务生成器是两种外推，后者没有隔离内容难度，ARC-AGI 的最大观测还横跨多 checkpoint 后选，属于描述而非独立验证。直接生成网格和生成可执行规则需要不同的运行与判分开销；可执行和样例吻合也不认证规则语义正确。增加数据没有可靠地修复所有外推，三种小模型的架构、上下文、LoRA 和设置不同，报告反例而非排行或架构归因。

### [AdaLoop](https://arxiv.org/html/2610.06949v1)

v1 §2、§3.1–4 表 1/2。重复同一模块，根据音频与问题决定何时停止；训练第二阶段也更新语言主干，始终冻结的是 audio encoder。表 2 只在 Qwen2.5-Omni-7B 固定训练预算比较固定深度 4、缺问题条件等，MiMo 中间对照不适配；不能由此授推理每样本 FLOPs 或同端到端延迟。三骨干的听觉问答仅支持所测感知切片，不把小增量参数等同零成本或通用 encoder 资格。

### [DIPrune](https://arxiv.org/html/2610.08341v1)

v1 §4.2、§5–7、表 1/2。浅层看起来重要的视觉 token 在深层可改变相对价值；实用信号是当前跨模态注意力排名与跨层带符号排名位移，不是真语义变化。理论界依赖实际梯度，不能把代理当可知最优。LLaVA 的同裁剪层和保留率只在部分对照固定，靠后裁剪也收不回前层费用；细节、遮挡及额外读取消耗须另验。Ch23 已写跨层读出和保留集合的独立验收，这里只附条件反例。

### [Direction-Dependent Geometric Responses](https://arxiv.org/html/2610.08533v1)

v1 §3–8。冻结 encoder 在有限噪声、模糊人口中的表示位移即便相近，组合评分器里的 Gramian 体积仍可能不同；局部方向是事后解释，需先取得受扰表示。MSR-VTT/DiDeMo 四切片中，简单各向同性增益归一没有同时通过响应与保持 clean 排序两项验收；不能由此否定所有归一。窗外 [v2](https://arxiv.org/html/2610.08533v2) 实质增添数据集、扰动人口、clean 侧近似和检索评价，也改变绝对幅度解释率口径。这里只保 v1 同幅带内的反例与方向意义，不采绝对幅度解释率的宽结论，也不倒填 v2。Ch23 已写间隔和配对几何须分验，局部诊断不批准任意对齐真值。

### [Scale-Invariant Training for Time Series Foundation Models](https://arxiv.org/html/2610.07324v1)

v1 §3 Lemma 3.1/Theorem 3.2、§4.2–4.4、附录 B。在仿射缩放统计不随模型参数改变、残差 loss 对正比例缩放是 `p` 次齐次时，先恢复原单位再算损失会隐式以每条序列的尺度 `b^p` 重权；若业务本来按原单位绝对误差付费，这个目标仍合理。改为尺度化目标时，严格不变性另外需要 scaler 随输入共变，并固定同一初始化、采样顺序、优化器状态与随机数；固定 eps 或尺度下限可能打破严格性质。人工 scale-swap 与四个时序基础模型对照限于其连续回归和指标人口；不外推交叉熵、任意归一化、优化收敛和部署收益。不把 v2 的提交日当首次公告或窗内替换日期。

### [Attenuated in-context identification](https://arxiv.org/html/2610.08118v1)

v1 §2–3、表 1/2、§5、§7。固定初态与历史轨迹，再换未来输入，把两次预测差与模拟器已知的真实响应差对照。默认 covariate 接口没有时序记忆和预测响应有记忆但衰减是两类失败；单看预测误差或加输入滞后项不能证明已识别动态。实测记录的输入重排只说明模型是否利用输入，不给真实反事实方向或幅度。微调在三台实测设备上仍输经典识别，且损失部分单变量预测能力；双调用、可信模拟器和重新验证都要付费。Ch25 已写同历史在两组动作下的敏感度与响应差验收，不把新的实例扩成通用闭环控制保证。

## 5. 缺口与下一步

以下均为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅按各项说明定点重开。

- `cs.LG` 10-07：原 10-08 Daily 只得旧 `recent` 355 中的 173 标题；已保存的一次[官方 Catchup](https://arxiv.org/catchup/cs.LG/2026-10-07) HTTP 200 切片解析到 196 New、161 Cross、171 Replacement。46 条具名线索已处置；旧 `recent` 缺稳定 ID 库存，不能差分宣称恰补齐 182。只有该时点原目录、原高级主题切片或可验证的受影响精确 ID 到达才重开这层；其他分类失败及辅助搜索缺回执不记零、不扩全年或全分类。
- 两项 NeurIPS 先行线索（DRMoET [poster 150482](https://nips.cc/virtual/2026/poster/150482)、WASD [poster 154228](https://nips.cc/virtual/2026/poster/154228)/[forum](https://openreview.net/forum?id=FGlwR3s9v3)）：当前 title roster 与 arXiv author comments 证明会议联系，精确 poster/forum 未取到可定先后的正文。不据此改动已证的 arXiv 公告事件，不采用会议结果；如有公开事件时间明确的同核心原稿／会方公开收据，定点重核首公开与去重。
- GA-GRPO 只保争议记录；需带精确假设的可检查修正证明，解释方差归一如何支持中心速率，才重开该结论和 Books。Bolmo 的期刊正文有访问停止；已采用 Oct07 作者说明，不把未获取期刊比较、可见模型卡的创建时间或当前公开状态当当时工件交付。仅由可公开访问的原期刊正文、同时间签的工件记录分别重开对应主张，不重试受限入口。
- 其余已隔离外部源切片详见 §2 和[跨日复用回执](./_sources/DAILY_REUSE.md)中逐日 §5：保留具体日期/官方原件清单与各日原争议。用户 Stop 的混元来源不重访或绕行；其他缺项只有对应带日期原材料到达后才定点重开。`vTen` 首公开资格与 4Tensor 中心对照等原异议不进入正面证据或零遗漏判断。
- Megatron 的三个 RC 官方发布页及当前指针已对齐。alpha.rc2 的原时点 tag/资产缺不可变交付记录；只接受可核时间的原附件、checksum 或当时 tag 事件定点重开，不以当前快照或作者 commit 时刻签首公开、部署采用或 Books。

## 6. 复核

复核者：`root` 与 `w41_independent`，分工核不同证据；Books 写后另由非该章写入者回读。

结论：通过

`root` 实际核原 18 项的材料身份、日期、正文及实际来源停止，复用此前首八项 `cs.LG` 证据判断，定点回查 Beam、Megatron 逐 rank 诊断、Transformers、Bolmo、Prime Rust、Ai2 调度、vLLM、FlashInfer 和 Recursion；METR 只接受有界防御性观察，未读或复现攻击。Ch63 和 Ch23 分别有 `w41_rebuild` 及 `w41_independent` 写后验收。`w41_independent` 分批复核续查后入表的 25 件、06903 安全边界，抽检 08173/08743，原首批另抽 07899/07668；在题名排除层补审五项、复纳其中两项。校正了 SoloQ 硬件两支、Stepped MoE 同 checkpoint 的段长比较、GRADE 代理门和 08533 窗外实质修订。两位核对现有来源范围和处置，未另扫七个日报原件，也未把剩余明确排除或宽列表声称为全量复核；七份日报文件保持不变。

V3 校验通过：43 个固定来源及一个确切触发的按需来源，43 个周级家族（42 审阅结束、一项争议隔离）。机械检查不替代本节的独立语义验收。
