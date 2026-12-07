# Weekly Research — 2026-W46

**规范：** V3
**窗口：** 2026-11-08 ～ 2026-11-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T13:55:19+08:00

## 1. 结论

周编号取汇总日 2026-11-15 所属 ISO W46；覆盖前一周日到本周六，不以补跑日平移。
已核七份 Daily 的实际窗口、当日验收及跨日材料身份。[复用账](./_sources/DAILY_REUSE.md)记录 700 条原日事件归并为 694 个家族。原来 3 个中心争议及未恢复的来源/日期片仍分别隔离；这 694 个家族不是本次新审的论文数。

本周最强的新证据是**低位训练的数值策略不能只跟随 GEMM 的位宽**：同一个权重的前、后向分组不同，专家通信的 dispatch 与 combine 也消费不同的数值对象。Thinking Machines 的原生实现给出可核的具体反例与退路，已窄补入 [Ch28](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区)。EverOS 则显示，后台提取从「可靠写完」推进到「已撤销来源不再写回」时，清除必须同时考虑已存在的记录、已进入的队列和已经在飞的派生任务。工程发布另提供一个共同边界：逻辑 rank 顺序、梯度归属及输出所有权不能由执行优化重定义。以下证据只约束具名版本、路径和条件，不授通用加速、安全或全渠道覆盖保证。

## 2. 来源覆盖

每日组只复用 [11-09](../../11/09/README.md)、[11-10](../../11/10/README.md)、[11-11](../../11/11/README.md)、[11-12](../../11/12/README.md)、[11-13](../../11/13/README.md)、[11-14](../../11/14/README.md)、[11-15](../../11/15/README.md) 及各自 §2 指向的原件。下表只计实际来源切片，不重复拉取已处理日级入口。周级精确入口、查询边界和入选前排除见[机构记录](./_sources/ORG.md)与[工程记录](./_sources/INFRA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily §2：Research/Index 与官方 News RSS（后日可读） | 已检查 | 只及各日报实际目录范围，短暂 403 不当零 |
| SRC-ANTHROPIC | 七份 Daily §2：Research Most recent，Nov09 与 Nov13 具名研究按原日处置 | 已检查 | 无新增补查 |
| SRC-GOOGLE-AI | 七份 Daily 的 DeepMind 与 Research Blog；Pubs 本次仅定点核 `?year=2026` | 受阻 | Pubs 仍以年度/主题为索引且混年份，未取周日级原件；Nov13 Hydrogen 的同版早档亦保留原日限制 |
| SRC-META-AI | 七份 Daily 的 Research/Engineering/Newsroom；本次仅定点核 Publications（200、45 字节不可用声明） | 受阻 | 仍缺日期可查的 Research 周切片，不扩扫混序历年或换权限 |
| SRC-QWEN | 七份 Daily §2：官方迁移后中英 article retrieval 的时间字段，逐日原件 | 已检查 | 只及实际暴露条目 |
| SRC-DEEPSEEK | 七份 Daily §2：News、研究索引及具名发行差额 | 已检查 | Release 与研究首发分开 |
| SRC-MOONSHOT | 七份 Daily §2：Kimi Blog、release 与实际触发的具体 commit/PR；[事件归并](./_sources/DAILY_REUSE.md) | 已检查 | 同家族不同事件不按发布日期重拆家族 |
| SRC-TENCENT-HUNYUAN | 七份 Daily §2 的明确 Stop；本次各入口均未请求、未重试或转交 | 受阻 | 七日 Research「全部」目录，须既有平台限制解除才重开 |
| SRC-ZAI | 七份 Daily §2：Research 时间表、官方发布说明 | 已检查 | 不扩至历史底表 |
| SRC-BYTEDANCE-SEED | 七份 Daily §2：Publications 时间序首段与具名 Blog（Seedream 5.5 已筛） | 已检查 | 不扩大至暂缓的 AI for Science |
| SRC-BAIDU-ERNIE | 七份 Daily §2：Research/All 与具名发布，原始 Evolve 等点查 | 已检查 | 无新增补查 |
| SRC-XIAOMI-MIMO | 七份 Daily §2；定点核原具名九条路由，八条确认窗外，一条 `blog1` 为旧 MiMo-V2-Flash 介绍无增量 | 受阻 | 具名日期缺额关闭；仍缺 Nov13 同期有日期的目录切片，不以当前未露条目作零。见[局部核对](./_sources/ORG.md#已知-daily-缺口定点) |
| SRC-MINIMAX | 七份 Daily §2：中英 Research 与 Agent/Code，按 reveal 切片去重 | 已检查 | 不以 WebPage.dateModified 充发布时间 |
| SRC-ARXIV | 七份 Daily §2、公告组与 §3 分母；无新增全分类检索 | 已检查 | 原日具名日期与争议保留项仍隔离，不以提交时间作公告日 |
| SRC-MISTRAL | News 94 卡时间序，首条 11-05 Studio，后 10-29、10-21 | 已检查 | 窗前即停；不以近期转述重收旧卡 |
| SRC-AI2 | Papers 首 1–10 仅出版年＋会议；Latest research 首 11-13 XYBench，下一 11-06 | 受阻 | Papers 列表不能产生日级切片；XYBench Nov13 为具名 artifact 核对，不证明该目录零新增 |
| SRC-BLACK-FOREST-LABS | Research 4 卡，最新 09-22；Blog 首 10-15 | 已检查 | 所见有序切片无当窗，不遍历模型历史 |
| SRC-PHYSICAL-INTELLIGENCE | 指定官方主页 HTTP429 / Vercel challenge；实际停止 | 受阻 | 无可读公开目录；不重试、不换工具或端点规避 |
| SRC-WORLD-LABS | Research & Insights 首 11-12 Atlas 公开发布，下一 11-05；产品页、公共 docs，Sept1 首曝作版别核对 | 已检查 | 开发者控制台要求登录，未继续；无必要的私有训练机制或质量数据 |
| SRC-SSI | Updates 完整三条首 07-26；主页使命声明无新论文 | 已检查 | 无当窗暴露事件 |
| SRC-REFLECTION-AI | Blog 定日期 11-18、11-17、11-05；Newsroom 11-20/11-09/11-06 区段；置顶项另核日期 | 已检查 | 11-09 伙伴新闻主题明确排除，不扩科学应用或生物内容 |
| SRC-AMI-LABS | Updates 仅 03-10 launch；主页愿景声明 | 已检查 | 没有匹配窗的露出项 |
| SRC-THINKING-MACHINES | Connectionism 11-13 End-to-End 4-Bit；Tinker changelog 11-12 与 11-05 边界 | 已检查 | Nov12 权重／Tinker 为新可得性，原架构与旧比较是 Nov05，不重收 |
| SRC-PRIME-INTELLECT | Blog 11-19、11-18→11-03；Changelog 11-08、10、11、12；具名 Sandbox 文档 | 已检查 | Agent v0.10.3 REST 本轮触发限流，未绕行；当日官方发布概述可判断公开机制范围，不宣源码安全性质 |
| SRC-SAKANA-AI | Blog 跨界 11-17/11-11/11-02；org push 仅作具名验证，核 11-08 TreeQuest、11-11 PC-ALM、11-14 DreamCubed | 已检查 | 发布时间不由 org `pushed_at` 或提交署名单独决定 |
| SRC-RECURSIVE | 主页→Updates，完整公开卡最新 10-21；置顶 Flint 原文日期 10-18 | 已检查 | 不把相对置顶当当周 |
| SRC-MIND-LAB | 注册入口正常迁至 `mindlab.im`，Publications 始于 10-16，Updates 始于 11-05 | 已检查 | 停在已早于窗的首项，不扩查 HF 全站 |
| SRC-SAND-AI | 官网注册的 GitHub org 首页已读；两项目 release（MAGI-1 0 条、MagiAttention 15 条首 11-07 中国时间） | 受阻 | org 排序目录 API 返回限流，未把置顶/当前更新当历史完整扫描；已核 release 状态不受影响 |
| SRC-EVERMIND | 官网 Blog 11-09～13 五篇、下一 11-06；官网链接 EverOS Releases 首屏十项，1.7.1 11-20→1.5.1，实审 1.6.0rc1/stable 与 1.7.0 | 已检查 | 五篇 Blog 具体前排除，原 EverCore 不移本窗；release 不按 RC 重复评分 |
| SRC-METR | Research 11-20→08-26、Notes 11-16→09-27、Updates 首 11-05 | 已检查 | 不把置顶能力榜单刷新视作新研究 |
| SRC-PYTORCH | 官方 releases p1 30，首 v2.15.0 10-28Z | 已检查 | 停于已旧的页内边界，无当窗正式 release |
| SRC-MEGATRON-LM | releases p1 30，`core_v0.20.1` 11-19Z → `core_v0.20.0` 10-29Z | 已检查 | 不从仓库更新推新发布 |
| SRC-DEEPSPEED | releases p1 30；0.20.0 于 11-12T23:02:58Z（北京 11-13）；定点读取受影响 PR | 已检查 | 仅审发生执行语义变化的路径，未假定全部后端实测 |
| SRC-VERL | releases 全 16 项，首 0.9.1 09-20Z | 已检查 | 普通仓库活动不扩 |
| SRC-VLLM | releases p1 30，0.34.0 11-16Z→0.33.0rc3 11-02Z；Daily 的 PR66190 已有处置 | 已检查 | 标签列表无另一个窗内 release；不重复 Daily PR |
| SRC-SGLANG | releases p1 30，首 0.5.23 11-02Z | 已检查 | 窗内无所查 release，不代表无代码活动 |
| SRC-TRITON-LANGUAGE | releases 全 8 项，首 3.9.0 10-27Z | 已检查 | 不与同名推理服务混用 |
| SRC-FLASHINFER | releases p1 30：0.7.4rc2/0.7.4/0.7.5rc1；RC2 的 compare 17 commits，后两份核 release 与具名 PR | 已检查 | RC 与正式版保安装/支持差异；重复变更不再计为另一机制 |
| SRC-NCCL | releases 全 18 项；2.32.6-1 11-09T19:28:46Z（北京 11-10） | 已检查 | 只采 vendor 变更与可核正确性条件，不作性能复现 |
| SRC-HF-TRANSFORMERS | releases p1 30，5.23.0 11-13T14:10:57Z | 已检查 | 主线变更按实际语义筛，不因模型支持标题准入 |
| SRC-KSERVE | releases p1 30，首 0.21.0 09-25Z | 已检查 | 无当窗正式 release |
| SRC-RAY | releases p1 30；首 2.58.2 11-18Z，各维护分支逐项以 `published_at` 筛整页 | 已检查 | 列表非严格日期序；本页适用时间段无当窗发布 |
| SRC-MCP | releases 全 9 项，首 2026-07-28 | 已检查 | 非运行时流量或 RFC 全量覆盖 |
| SRC-OPENREVIEW | 复用 11-10、11-11、11-12、11-14 的具名触发，原始记录见对应 Daily | 受阻 | 具体三个早稿缺项沿用其 §5；不重复 challenge/403 |

其余按需源未因本周材料触发独立发现扫描。Ai2 EMNLP 奖项不改变首公开归属；直接 GitHub/HF 精确 artifact 是证据核对，不触发全会议、HF 或各主干仓库扫描。

## 3. 候选与判断

周级新增材料按实际公开事件去重，下表为 10 个新家族（8 深入、2 标准；2 整合、8 仅报告）。与 Daily 归并为 704 家族；这不重复列已验 Daily 家族、不同发布事件或同一修复的重复 release 条目。Ai2 XYBench 的旧论文与本次无法核定确切数据差额的 artifact 分开，不计新候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [End-to-End 4-Bit Training](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/) | 2026-11-13 | 同权重的低位分组影响前后向重编码；MoE 算力提速后，dispatch 与 combine 需要另外选格式；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区) |
| [Atlas 公共发布](https://www.worldlabs.ai/atlas) | 2026-11-12 | 将重建/生成结果作为可交接的相机—图像—深度或场景资产，而非仅一段输出视频；2 + 2 + 1 = 5 | 标准完成 | 仅报告：发布实现与可读接口，未新增可验证的世界状态更新或模型学习机制 |
| [Prime Sandbox：成组放置与独立卷发布](https://www.primeintellect.ai/changelog) | 2026-11-10 | Nov10 gangs 与 Nov11 multiple writers：同组调度/联动终止并不提供同一可写状态；每个私有写入经显式 publish 按完成次序合并；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体运行和发布合同，非一般 gang、恢复或合并原语替换 |
| [TreeQuest PR26：过额 ToT-BFS 返回失效](https://github.com/SakanaAI/treequest/pull/26) | 2026-11-08 | 异步 ask/tell 结果在仍有别节点待执行时也可能已失效；先按 action/node 剩余额度验证再变更树；2 + 1 + 2 = 5 | 深入完成 | 仅报告：一条算法调度正确性修订，不推普适树搜索或整个库并发安全 |
| [DreamCubed camera-ready artifact 主干合入](https://github.com/SakanaAI/DreamCubed/commit/6b4066ea1e02b6e8865675ab2a716bd3ec5c7158) | 2026-11-14 | 3D voxel 生成比较补可用的 AR/扩散评估代码与模型/数据/提取器接口，测量绑定实际 feature extractor；2 + 1 + 2 = 5 | 标准完成 | 仅报告：公开复现边界，非新的模型论文结论、也不是闭环 world model |
| [EverOS 的 scope 删除与 purge](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0rc1) | 2026-11-11 | Nov11 RC/stable、Nov13 v1.7.0：删除要阻断尚在飞的派生写；以 owner/source 复核及已确认范围内的写入协调、排空、再扫处理这一差额；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#memory-transaction-boundary-同时约束-admissionvisibility-与-recovery) |
| [DeepSpeed v0.20.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.0) | 2026-11-13 | 把 ZeRO-1/2 request 边界从实际 optimizer commit 拆开，另新增冻结张量 affine 直接写与具名正确性修订；2 + 2 + 2 = 6 | 深入完成 | 仅报告：保本版状态和执行条件，不重写通用 sharding / checkpoint 机制 |
| [FlashInfer v0.7.4rc2 / v0.7.4 / v0.7.5rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.4rc2) | 2026-11-10 | 11-10 RC2、11-11 stable、11-13 RC1：低位 GEMM 与限定 BF16 attention 把跨 batch 不变约束显式化；另修状态、填充和参与者边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具名版本、算子与架构约束，不作系统 end-to-end 位一致 |
| [NCCL v2.32.6-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.6-1) | 2026-11-10 | device Flow/插件契约有新的启用与互操作边界；单机 NVLS 还需保用户 rank 顺序，不能沿物理 dense 顺序交付；2 + 2 + 2 = 6 | 深入完成 | 仅报告：是具体集成与正确性边界，不改 collective 原语语义 |
| [Transformers v5.23.0](https://github.com/huggingface/transformers/releases/tag/v5.23.0) | 2026-11-13 | 逻辑层不一定拥有物理 KV，参与 rank 也不一定物化完整 checkpoint；版本明确拆分身份与物化路径；2 + 2 + 2 = 6 | 深入完成 | 仅报告：当前实现、加载语义与具名修复，不作为新的结构模型或通用内存指标 |

## 4. 证据与知识整合

### [End-to-End 4-Bit Training](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/)

11-13 作者文的 Block-scaled backward passes/Fig.4 和 Quantized communications/Fig.5：保持权重转置前后共享 `16×16` tile scale 虽保持重构值，却在其配方过粗。改以 `1×16` NVFP4 权重做专家前向，从保存的已经量化的权重/激活反量化后用 stochastic rounding 重编 MXFP8 供后向；不宣称重新获得原 BF16 值或所有梯度无偏。MoE GEMM 改快后，GB300 NVL72 的通信尾部转成约束：dispatch 复用 NVFP4 激活，直接 MXFP8 combine 损失质量；可保 BF16，或用 32-wide 随机 Hadamard 变换配合 block-scaled S2F6，epilogue 编码、接收时解码归并并逆变换。16 → 8.25 bits/value 是通信编码开销，不是吞吐倍数。Recipe details 给 Inkling 2 Small 预训练约 2% 计算效率代价（MXFP8 到达同 loss 可少用约 2% FLOPs），不是高 2% loss，也未报告隔离数值策略后的整步墙钟对照；68h 系统总训时、RL end-to-end 与训练配方/其余优化耦合，详细 workload、配置及不确定性未完全披露（Not Disclosed）。未复现 BBBK kernel 或性能。

整合至 `TRAIN-PRETRAINING` [Ch28 的 precision policy](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区)，保留原逐路径数值选择，新增**分组方向约束同一已消费状态的前后向寿命，以及低位计算把压力转移至不同语义通信边界**。Books 写入作者 `/root`；`/root/w46_rebuild` 实际写后读回（非 Ch28 写入者）核对作者原文、修正后的“无饱和等舍入条件”和“缩放元数据”、前后两段与 review note，POST 通过。整合不扩入硬件/量化其他章节，不采速度倍数。

### [Atlas 公共发布](https://www.worldlabs.ai/atlas)

官方 [Research & Insights](https://www.worldlabs.ai/blog) 11-12 是工具和 API 的公开发布；9 月介绍模型原文不改日期。[生成/姿态/编辑](https://docs.atlas.worldlabs.ai/generated-world-edit-workflow)与[相机文档](https://docs.atlas.worldlabs.ai/cameras-and-posed-images)显示客户端必须保存同网格来源的 RGB、深度、camera-to-world（内参/外参）及生成资产身份，再交给相应任务；仅文字/流畅帧不携带同一几何约束。单图估计、独立变换、多视图融合不是同一比较；文档有独立裁剪或 resize 改变射线的限制。现版指南只作公开接口说明，未验证每个端点在 11-12 已上线，Not Disclosed：匹配的模型/重建质量、时延、闭环 dynamics 及 backend。仅报告；不赋商用产品“可编辑”以持久的行动状态、物理因果或新训练机制。

### [Prime Sandbox：成组放置与独立卷发布](https://www.primeintellect.ai/changelog)

原 11-10/11 changelog 分别公布单节点 gang 和多个 writer；[生命周期](https://docs.primeintellect.ai/sandboxes/lifecycle#gangs)给最多 12、all-or-nothing、任一成员结束其余被终止（启动失败的 wait helper 也会清组）。[卷契约](https://docs.primeintellect.ai/sandboxes/volumes#multiple-writers)不是让多机写同一挂载上的实时共享：每沙箱写自己的副本，publish 变更入当前逻辑卷版本，最后完成 merge 的发布按文件胜出，删除目录可能覆盖别人已发布的内容；普通 sandbox checkpoint 不固定挂载卷历史，恢复时挂载的是最近已发布内容，`DURABLE` 和 `merge=merged` 也不是同一个读回条件。Prime CLI 至少 0.20.4 或 SDK 0.5.11 才等待对应合并完成；这是已改变的兼容/持久化边界，不是普通用法文。未测冲突率、时延、SLO、实际实现或 12 沙箱观测。仅报告：按版本验收 co-placement、lifecycle 和独立 publish 的具名实例，不把产品方法上升为通用 snapshot/冲突控制；不据此重写原 `AGENT-WORKFLOW` 恢复原则。

### [TreeQuest PR26：过额 ToT-BFS 返回失效](https://github.com/SakanaAI/treequest/pull/26)

11-08 `13:28:13Z` 主干合入 `9ca1788`，由 PR thread 的 merge 与 [main 日志](https://github.com/SakanaAI/treequest/commits/main/)共同核实；不是 Nov03 开 PR、也不是 10-16 封版。非根节点同一 action 有多候选，异步 `ask` 可对队首同一节点发出超过实际有效扩展数的试验，额外 `tell` 原先先变树再发现队列没该节点。试验返回仍须绑定 action/node 资格；在 trial store 先标过额 `INVALID`，跳过 mutation，与原 action 队列全部结束时语义一致。作者回归对照过去仅根节点的通过、新增 below-root 测试与其报告的 112 pytest；非量化搜索质量或分布式并发吞吐，未独跑。仅报告这条实现修复，不把 INVALID 标记升格为远端 durable execution 保证。

### [DreamCubed camera-ready artifact 主干合入](https://github.com/SakanaAI/DreamCubed/commit/6b4066ea1e02b6e8865675ab2a716bd3ec5c7158)

11-14 `11:24:03+09:00` 默认主干合入 `6b4066e`，有两个 parent，实际 README、AR/扩散 eval 脚本和 3D feature-extractor 工件差分。对照问题是不同生成方法输出须在相同 extractor、reference、样本数量与协议下比分，作者公开 core procedural 与 human-authored model/dataset 两条线的装载资产。README 明示脚本示例不是表中完整配置；代码/权重角色给独立复现路径，不提供新的可比 benchmark 结果、跨语义 3D realism 或控制闭环证据。此记录只计主干接受的 artifact 事件，Nov07 分支改动与原论文首发保原归属。仅报告。

### [EverOS 的 scope 删除与 purge](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0rc1)

11-11 RC/stable 与 [11-13 v1.7.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.7.0) 是一个家族、三次事件。[精确版本、反侧及评测](./_sources/ORG.md#everos官方公开版本的补核与边界)：1.6.0 区分 owner/session 与精确 episode 的范围、计数和级联；派生的 Markdown 写入须在 owner lock 内检查源仍存在，正在处理的 session 不可假装已删。1.7.0 的 root/app/project purge 是经确认并按 scope 追踪的 job，对已协调的范围阻普通新写，抑制符合条件的旧排队工作，等待以前在飞并再次清扫；读与范围外写可继续，超时/失败可能部分完成，未覆盖的跨域后台作业或直接写入仍可留下内容。未自带调用者认证；确认、完成反查、授权、索引与物理擦除各自验收。未运行服务或认证真实生产隐私。

既有 `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#memory-transaction-boundary-同时约束-admissionvisibility-与-recovery) v1.5.0 段讲可靠写完，并不单独保证旧派生者不会在删除后写回；本次在其后新增这条写入/删除时序差额及受限回退，未改 Ch76 索引物理生命周期或 Ch72 平台授权。新版 profile 的引用核、pending/do-not-record 和 LoCoMo 修订评分只报告：引文能回指≠事实可信或覆盖其他副本；94.61 与 94.35 是原回答换 gold 的重判口径、best of three，step 与 batch 还同时变了格式，不作新的模型能力或全系统效果承诺。

Books 写入者 `/root`；`/root/w46_rebuild` 写后实际读回正文及 `SF-2026-EVEROS-16-17-SCOPED-DELETION` 注。初读要求明确锁内检查由派生**写入者**执行，修正后与 v1.6.0 Changed 一致；对照 v1.7.0 `While a purge runs`/`Known gaps` 核作用域内待执行与确认时在飞的分责、读继续、部分失败、未协调写入及无全局擦除/授权承诺，POST 通过。

### [DeepSpeed v0.20.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.0)

精确变更和反侧见[工程记录](./_sources/INFRA.md#deepspeed-v0200)。跨 request 继续累积的正确性由 `step`、参数真实参与及分片写入确定，不能拿 request flag 代 optimizer 更新；作者 CPU/Gloo 的实际参数更新对照并非 GPU 路径实测。冻结 affine 直接搬运承诺的是有界 staging、布局语义与 stream order，不是整个恢复事务；较旧 H100 测试和当前 CPU 合规的覆盖须分开。TP reduction、clipping contributor 唯一性与 NVMe completion 验收分别是发布正确性差额，不等所有训练状态一致。仅报告版本执行边界，长程收敛/可靠性及一般吞吐不被授予。

### [FlashInfer v0.7.4rc2 / v0.7.4 / v0.7.5rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.4rc2)

精确配置、对照和逐版本重复见[工程记录](./_sources/INFRA.md#flashinfer-v074-与-v075rc1)。低位 GEMM 的 invariance 钉住有效 row 输入、量化 scale 与运算顺序，不等 quantizer、所有 Attention 和模型全链一致；0.7.5rc1 在支持的 BF16 paged/ragged Attention 固定绝对 KV tile/chunk、softmax 运算和 merge 时序。作者局部 kernel 有 0.60～0.71× 的 prefill 反退（GB200/300 cold-L2 graph replay，最佳可用对照），价值在确定性而非变速。0.7.4rc2 compare 已包含低位 GEMM、ReplaySSM 微小行 scale 保护与若干 KDA padding/空 rank 修订；0.7.5rc1 的具体 KDA workspace 与 GDN buffer 边界独立。保支持路径和未实测边缘，不把各修复、编译支持及 RC 状态合成稳定全系统保证。仅报告局部实现/兼容范围。

### [NCCL v2.32.6-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.6-1)

见[工程原件与路径](./_sources/INFRA.md#nccl-v2326-1)。Flow API 的 experimental pipeline 不移除主机的 communicator/transport 责任；GENK 需 build/runtime opt-in。尤其 NVLS 单节点非注册快路按 dense topology rank 索引时会把逻辑数据错序，复用显式 rank mapping 修复；每调用 CTA 上界也应在整数通道数规整之后验。插件协议更换与已知 FP8/编译相关例外不可当新增性能收益。本文不披露安全触发内容；仅报告具名版本和兼容性条件，不构成完整网络正确或安全。

### [Transformers v5.23.0](https://github.com/huggingface/transformers/releases/tag/v5.23.0)

见[工程原件与路径](./_sources/INFRA.md#transformers-v5230)。KV role 明确内部层可以消费而不持久化 KV，这与末尾截断既有列表不同，但不授权把未训练层随意改成 consumer；Gemma4 的空槽修正与边界另核。ZeRO-3 加载组只 rank0 物化权重、其他 rank 读 meta，buffer 同步仍存在；FSDP2 只对后续必覆盖者不分配，不能删去每 rank 需要的本地 buffer。56→3/1 GiB 为作者指定模型的双 GPU load、排除 OS cache；不能导出不同配置整机峰值或吞吐。仅报告 release 特定接口、兼容和纠错，不将其当新 KV 结构、已验证端到端安装或生产安全。

## 5. 缺口与下一步

本窗无可执行普通待办。以下是本窗终态保留项，不等于覆盖或证据通过；按各项的条件定点重开受影响来源或结论。

隔离保留项（均不用于正面证据、Books、无遗漏、性能或安全保证）：

- [Google Pubs](https://research.google/pubs/) 和 [Meta Research](https://ai.meta.com/research/) 分别缺 11-08～14 具有有效日期边界的官方列表/已知具名材料的原文，周年目录或动态壳不足；本周定点请求及限制见[机构记录](./_sources/ORG.md#已知-daily-缺口定点)。[MiMo](https://mimo.xiaomi.com/) 未同期暴露、不能确定其与现目录同一性的日级缺口仍要有原档或原正文。
- [腾讯混元 Research](https://hunyuan.tencent.com/research)：既有明确平台 Stop 下各入口不访问、不重试、不转工具/执行人；需要限制解除或合规的官方历史导出，才从同周缺口重开。
- [Physical Intelligence](https://www.pi.website/) challenge；只在正常访问恢复或获得可核官方日期清单后定点补该周。Sand.ai 的 [官方 org 列表](https://api.github.com/orgs/SandAI-org/repos?per_page=100&sort=pushed)被限流，已核两具名 release 不足以代整个 org 切片；待合法正常访问恢复再核具体窗，不重试本轮、不换工具规避。
- [Ai2 Papers](https://allenai.org/papers) 缺日级出版批次目录；具名 [XYBench](https://allenai.org/blog/xybench)缺可合法复核的 11-13 数据快照、旧→新对应 id 及生效的过滤/参考集变化，不能宣称更新带来更准确的模型排名。若取得原标签与提交声明，只复核其 artifact 差额；旧论文、后续修正或奖项均不迁日。
- [Daily 复用账](./_sources/DAILY_REUSE.md)：三个中心争议和三个具名早稿资格缺口分别按所属日报的真实条件重开；保留本周当前裁决，不把访问限制改写为该日零材料。窗外发行（例如 FlashInfer v0.7.5 stable、vLLM v0.34.0、EverOS v1.7.1）不是 W46 的待办。

## 6. 复核

复核者：`/root`（非本报告作者，准入校准及终稿）；`/root/w46_rebuild`（非 Ch28/Ch77 写入者，分别实际写后读回，详见 §4）。
结论：通过

首批准入校准核 TML 的计算效率/通信边界、四个工程 release 的具名正确性、Atlas 与 Inkling 的发布身份与实际访问限制。终稿独立复核覆盖 10 个新增拟入选家族的日期、准入、证据和 Books 处置；独立原文抽核含 TML 原文、Atlas 公开 API、Prime Sandbox、TreeQuest、EverOS 精确版及 API，以及 DeepSpeed/FlashInfer/NCCL/Transformers 的关键 release 与受影响路径。DreamCubed 仍只依作者官方主支合入和 [确切 HTTP 原件／file anchors](./_sources/ORG.md#dreamcubed-原件的复查位置)，未要求复跑所有文件。排除项分层抽检覆盖重复发布/晚公开（Inkling、XYBench）、旧版本/日期片（MiMo、release 页边界）、范围不足或纯配置（EverMind Blog、Prime Agent 概述），以及实际受限入口；未将抽检冒充重审全部 PR、网页、附件或七份 Daily 的 694 个原家族。依据 [机构记录](./_sources/ORG.md)、[工程记录](./_sources/INFRA.md)和[复用账](./_sources/DAILY_REUSE.md)核了范围及停止位置。

独立首轮终审发现首页首跳的 EverOS Releases 漏项；已补核 v1.6.0rc1/stable、v1.7.0 的编辑和删除竞态（同一新增家族），按现有 owner 整合，不扩扫旧版本或误计 Nov20。`/root` 复核受影响来源与采用命题后接受；[Ch28](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区)和 [Ch77](../../../../books/part-07-agent/77-memory.md#memory-transaction-boundary-同时约束-admissionvisibility-与-recovery) 都有实际写入与非写入者 POST。§5 外部保留与早稿/版本范围不参与正面结论。

机器检查：`python3 scripts/validate_research.py --report papers/2026/weekly/2026-W46/README.md` 通过；局部 Markdown 链接目标和空白检查不替代语义验收。
