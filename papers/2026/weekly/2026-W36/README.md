# Weekly Research — 2026-W36

**规范：** V3
**窗口：** 2026-08-30 ～ 2026-09-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T14:20:50+08:00

## 1. 结论

运行周日 2026-09-06（ISO W36），覆盖 08-30～09-05 北京时间。七份 Daily 实际独立验收通过；旧 09:00 滚动窗口按原授权冻结，七份另有逐日前一自然日补窗，周报只按实际公开区间择取窗口内事件。[复用账](./_sources/DAILY_REUSE.md)的 394 条事件归并为 390 个已有家族，原 16 项中心争议、1 项受阻及各自外部缺口不用于正面论据。

本周最有用的两处变化是：**权重搬运的边界取决于接收端真实加载器**，不能由 trainer 的 checkpoint 名称猜物理地址；**评价的题项能同时测多个构念**，充分预测缺测答题也不等于榜单排序可靠。两项有限证据分别进入 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#通信对象从无类型字节演进为有版本的训练状态) 和 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，不采厂商通用速度、跨模型安全或覆盖保证。其他周级证据只标明具体模型、实现、工具链和评估条件。

## 2. 来源覆盖

复用 [08-31](../../08/31/README.md)、[09-01](../../09/01/README.md)、[09-02](../../09/02/README.md)、[09-03](../../09/03/README.md)、[09-04](../../09/04/README.md)、[09-05](../../09/05/README.md)、[09-06](../../09/06/README.md) 及对应 §2 原始记录，不重跑每日组。[机构依据](./_sources/ORG.md)和[工程依据](./_sources/INFRA.md)分别保存实际窗口、顺序和定点筛选。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Daily §2 原研究和 RSS；Path to Astra、Safety Overview 独立事件 | 受阻 | 具名 Defense Factory 首公开证据不足，不把同类公告日期替代正文归属 |
| SRC-ANTHROPIC | Daily 档含 08-31 研究／安全更新和 09-01 EFS 原件 | 受阻 | `reward-seeker` 原正文只有月份，缺确日；不灭已验条目 |
| SRC-GOOGLE-AI | 七日 DeepMind、Google Blog 时间与 RSS、实际具名文章 | 受阻 | Pubs 历史日截面、两项具名首公开，保原始条件 |
| SRC-META-AI | 七日 Research 精选、具名原文与日期切片依各记录 | 受阻 | 历史 Research 日期目录未得，不以精选/搜索代全页 |
| SRC-QWEN | 七日 Paper、Qwen/发布与 Code 事件复用 | 已检查 | 只及实际暴露集合；3 个 Code 家族记录归一 |
| SRC-DEEPSEEK | Daily 研究与具名 Vision-Exp 卡、recipe 日期去重 | 已检查 | 不复扫未触发渠道 |
| SRC-MOONSHOT | Daily Kimi 正式目录和具名 PR/commit；两 Code 版本同家族 | 已检查 | 另见 [Daily 账](./_sources/DAILY_REUSE.md) |
| SRC-TENCENT-HUNYUAN | 原用户截图只可见到 08-28；现明确 Stop，所有入口都未访问／重试／改工具 | 受阻 | 窗口可核的官方 Research「全部」尚缺，待平台合法恢复或等证据 |
| SRC-ZAI | Daily Research 顺序与发布，见各日 §2 | 已检查 | 非机构全渠道声明 |
| SRC-BYTEDANCE-SEED | Daily Public Papers 卡/具名原文；精确原 09-01 core 证据去重 | 受阻 | S³Gym/Aspire 同核心在最早中文目录首次公开资格未证，不迁 arXiv 或当前正文 |
| SRC-BAIDU-ERNIE | Daily 技术博客、Research 明示首卡和可读日期 | 受阻 | 08-31 目录切片未得，保旧日具名证据 |
| SRC-XIAOMI-MIMO | Daily 七日可核 Paper 和 Blog 日期，MiMo Code 当前事件已验 | 受阻 | 缺对应日当时官方卡目录；已核旧日期不外推完整覆盖 |
| SRC-MINIMAX | Daily Research 中英/相关 Agent Blog 日期 | 已检查 | 当前及历史暴露字段不作全渠道保证 |
| SRC-ARXIV | 七日既有 official catchup/公告分组、原窗与自然日补片 | 受阻 | 以旧报告中精确日期／早稿或更正的终态保留为准，不作全 arXiv 重抓 |
| SRC-MISTRAL | News 94 卡与官方 RSS 交核日期，RSS 邻项 09-08→08-24 | 已检查 | 无具名本窗机制；不把商业新闻当研究 |
| SRC-AI2 | Papers 仅年，Latest 页1和2（10～18）跨 09-01 / 08-07，正式报告《BenchMIRT》可读 | 受阻 | 不能用作者 Latest 结果替 Papers 全部日级条目 |
| SRC-BLACK-FOREST-LABS | Research 4 条，09-22→03-03；Blog 边界止于首卡相关 | 已检查 | 无本窗技术发布 |
| SRC-PHYSICAL-INTELLIGENCE | 上轮同批次平台明确 429 challenge 已停止 | 受阻 | 没有重复访问或替代路线，待法律允许的目录/正文 |
| SRC-WORLD-LABS | Research & Insights 09-28→09-01 Atlas→07-28 | 已检查 | 仅本次具名原始机制，不将后续 API 当在窗证据 |
| SRC-SSI | Updates 三条 07-26 起；主页使命 | 已检查 | 所见无本窗 |
| SRC-REFLECTION-AI | Blog 技术日期 Oct/Nov；Newsroom 首屏跨 10-05→07-14 | 已检查 | 不以外部融资新闻作自主研究 |
| SRC-AMI-LABS | Updates 03-10 起；主页陈述 | 已检查 | 无当窗研究原件 |
| SRC-THINKING-MACHINES | Connectionism 8 卡 11-13→07-31；News 的 08-27 已窗前 | 已检查 | 未扩早期资料 |
| SRC-PRIME-INTELLECT | Research 09-17→09-03 NIXL/ModelExpress→08 月 | 已检查 | 仅核实际本窗技术披露、没有把现行产品代码倒签到旧时间 |
| SRC-SAKANA-AI | Blog 09-10→09-03 Percept-Lens→08-24；org 路由与作者论文身份 | 已检查 | 09-03 再发布基本相同机制，既有 08 月公开正文不迁日 |
| SRC-RECURSIVE | Updates 10-21 和 09-09；首页首模型 | 已检查 | 露出区均晚于本窗，无当窗技术记录 |
| SRC-MIND-LAB | Publications/Updates 分界，09-02 应用排，08-31 Muon 标准审阅 | 已检查 | 没有把后一天的科学应用扩大到 Books |
| SRC-SAND-AI | org 项目路由与 MAGI-1 全部 releases／MagiAttention 15 项按日期筛 | 受阻 | release 范围已核，组织历史日列表因此前 REST 限流缺；未绕过 |
| SRC-EVERMIND | Blog 8-31～9-04 九原文；EverOS release 第二页 09-07→08-07 | 已检查 | 八篇前置排除，一篇技术留 report；无已核当窗 EverOS release |
| SRC-METR | Research、Notes、Updates 时间片；08-31 安全更新只取防御证据 | 已检查 | 未采用攻击执行细节，无具名通用安全保证 |
| SRC-PYTORCH | 官方 release p1 30 个，返回 v2.14.0 09-02 UTC（BJT 09-03） | 已检查 | 精确兼容与有限测试，不复跑发布矩阵 |
| SRC-MEGATRON-LM | 官方 release p1 30，11-19→2025-07-21 | 已检查 | 无独立本窗 release |
| SRC-DEEPSPEED | 官方 release p1 30，11-12→2025-05-19 | 已检查 | 无独立本窗 release |
| SRC-VERL | 官方列表 16 项，09-20→2024-11-01 | 已检查 | 无独立本窗 release |
| SRC-VLLM | 官方 release p1 30，11-16→01-24 | 已检查 | Prime 候选的 vLLM loader 是原证，不扩此组提交史 |
| SRC-SGLANG | 官方 release p1 30，v0.5.19 09-05，按实际变化查 PR | 已检查 | 786 记录不是 786 项单审，支持主线和实质条件按范围核 |
| SRC-TRITON-LANGUAGE | 全 8，10-27→2025-07-30 | 已检查 | 无本窗 release |
| SRC-FLASHINFER | p1 30，0.6.18.post1 09-05 与 exact compare | 已检查 | 读原版本条件差额，未把主干新增方法迁入 |
| SRC-NCCL | 18 项，nccl4py 0.5.0 09-01 UTC（BJT 09-02） | 已检查 | Python 绑定不冒独立全 NCCL 版本变化 |
| SRC-HF-TRANSFORMERS | release p1 30，11-21→05-05 | 已检查 | 无独立本窗 release |
| SRC-KSERVE | release p1 30，09-25→2024-06-05 | 已检查 | 无独立本窗 release |
| SRC-RAY | release p1 30，11-18→2025-04-29，实筛整页 | 已检查 | 多分支顺序不等时间轴 |
| SRC-MCP | 全 9，首 07-28 | 已检查 | 不扩 issue/RFC 待办 |
| SRC-DEEPEP | SGLang 说明有实际 v2 接入，触发具名 backend 核；DeepEP 官方 releases 可见 09-16 稳定项 | 已检查 | 仅处理 SGLang 发生的兼容，不把它当另一个 DeepEP 本窗发行 |

其余按需未触发独立查找；具名旧论文/会议的日期核对仅作证据去重，不扫整届会议。

## 3. 候选与判断

周级新增 **10 个家族**（深入 7、标准 3；2 项整合、8 项仅报告），与已验 Daily 归并为 400 家族。下表只记录本次新增，不把全部已验日报重新计为周级产出。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BenchMIRT](https://allenai.org/blog/benchmirt) | 2026-09-01 | 由模型×题目表现解开总分的多构念，并把缺测预测和排序目标拆开；2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 跨榜构念段](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-相关性应分解共同构念与生态噪声) |
| [Atlas: A World Model for Spatial Intelligence](https://www.worldlabs.ai/blog/atlas) | 2026-09-01 | 使用单一空间上下文组合跨模态条件，容纳生成与重建的不同输出；2 + 2 + 1 = 5 | 标准完成 | 仅报告：模型公开接口和说明不足以支撑训练因果、闭环动力学或通用质量 |
| [Prime Intellect NIXL/ModelExpress](https://www.primeintellect.ai/blog/nixl-modelexpress-weight-transfer) | 2026-09-03 | 追踪真实加载器后分出可远程地址化的视图前缀和接收 GPU 物化后缀；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#通信对象从无类型字节演进为有版本的训练状态) |
| [Mind Lab: Muon vs AdamW for LoRA](https://www.mindlab.im/updates/muon-vs-adamw-for-lora-when-the-optimizer-changes-where-should-the-learning-rate-move) | 2026-08-31 | 优化器变化可移动学习率绝对尺度，rank/alpha 汇总趋势仍能受限复用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：扫参格点/选择人口限定，不新订通用 rank 或 lr 法则 |
| [EverMind: Multi-Round Retrieval](https://evermind.ai/blogs/multi-round-retrieval-letting-the-model-decide-when-to-stop-searching) | 2026-09-04 | 项目对照把补召、停止与最终注入预算分开，使低注入的收益和答错代价可审；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限预算/应用比较，无新充分性保证或跨协议总排次 |
| [METR Security Update](https://metr.org/blog/2026-08-31-security-update/) | 2026-08-31 | 具体事件表明聚合用量和认证界面不能覆盖可使用凭证，须单独核暴露面、审查及异常读回；2 + 2 + 1 = 5 | 深入完成 | 仅报告：机构范围、已知不足与防御改进，不采攻击方式或声称完整保护 |
| [PyTorch v2.14.0](https://github.com/pytorch/pytorch/releases/tag/v2.14.0) | 2026-09-03 | 版本改变非光滑边界的梯度接口和 c10d 调用／迁移条件；2 + 2 + 2 = 6 | 深入完成 | 仅报告：准确版本兼容修订，不改模型数学/分布式职责主线 |
| [SGLang v0.5.19](https://github.com/sgl-project/sglang/releases/tag/v0.5.19) | 2026-09-05 | 统一 radix 索引扩大到 full-only 的默认路径，同时 restore/replay 和 graph 资格需各自验证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：当期默认/明确执行边界，不宣所有 state 已统一或 SLO 已验 |
| [FlashInfer v0.6.18.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.18.post1) | 2026-09-05 | ragged prefill 仅在调用方给出实际非空资格时避开同步检查；2 + 1 + 2 = 5 | 深入完成 | 仅报告：版本回归修复，非所有 prefill 的通用快捷路径 |
| [nccl4py v0.5.0](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.5.0) | 2026-09-02 | 可用类型级描述先编译，同时运行提交仍要真实 communicator/window 和匹配 IR；2 + 2 + 2 = 6 | 深入完成 | 仅报告：早期 DSL 资源契约与版本配对，不授权完整运行或访问能力 |

## 4. 证据与知识整合

### [BenchMIRT](https://allenai.org/blog/benchmirt)

精确 [Ai2 PDF](https://allenai.org/papers/benchmirt) pp5–8/12：条目区分参数随着待测维度变化，100 个旧模型、16 个评测、34,301 题（去饱和后 29,574）可见同一评测总分混合多种构念。十次重复拟合需要轴对齐，里面分维度的解释还依赖选定人口和外部证据；同一模型和题目已经出现、只是某一作答单元留出时，逐题误差可以改善，原均值却仍可能较好保总体排名。不是独立未知模型、未知任务或真实安全认证。与 [Ch66 跨榜构念段](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-相关性应分解共同构念与生态噪声) 既有跨榜相关和单项难度分工相邻，只新增项目级区分参数、轴对齐与三种验收目标；不发布敏感题排序或删选方案。`/root` 实际写入 `SF-2026-AI2-BENCHMIRT-ITEM-CONSTRUCT`，`/root/w46_rebuild` 实际回读正文、源文、相邻及 review note，POST 通过。[证据](./_sources/ORG.md#新候选依据与反侧)

### [Atlas: A World Model for Spatial Intelligence](https://www.worldlabs.ai/blog/atlas)

Sep01 首篇作者介绍说明空间上下文下的 AR diffusion transformer，原生组合图像、视频、文本和 3D；多帧重建、补生成新相机视角与改变已有视频的场景轨迹各有不同条件。公开可视示例不是独立、匹配条件的评估；模型版本、数据、硬件和 SLO 未披露，不将画面一致当真实世界状态、闭环推演或完整控制。仅报告具名公开分支。

### [Prime Intellect NIXL/ModelExpress](https://www.primeintellect.ai/blog/nixl-modelexpress-weight-transfer)

精确报道用无载荷元数据包装追踪 trainer→HF 与 vLLM 真正的 `load_weights` 到写入位置，再按可在原存储上表达的 offset/shape/stride 前缀计划远程跨分片读，将首次物化/转 dtype 之后的操作推给接收 GPU。固定 GLM-5.2、12 DGX H200、FSDP64/EP8→DPEP32、在线 FP8，三路径各取 15 次更新的窗口，86.1 / 9.3 / 3.9s 为**含 pause 与 resume**的中位数；末项改了同步 cadence，不能只归 transport 或推广 serving 吞吐。据 [ORG 证据](./_sources/ORG.md#新候选依据与反侧)只把布局探测与物化决策补进 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#通信对象从无类型字节演进为有版本的训练状态)，不改变写入完成/版本发布的权利。`/root` 写入 `SF-2026-PRIME-NIXL-LOADER-REPLAY`，`/root/w46_rebuild` 对实际段落、WeightBridge/ShardFly 邻文及原 `Discovering vLLM’s runtime layout/Results` 完成 POST。

### [Mind Lab: Muon vs AdamW for LoRA](https://www.mindlab.im/updates/muon-vs-adamw-for-lora-when-the-optimizer-changes-where-should-the-learning-rate-move)

对 DistilBERT/AG News 和 Qwen3/MATH500 的两组 sweep，区分“优化器换后先扫数量级”和“alpha/rank 随模型尺寸关系能否迁移”。前组 23/24 个格选较大率，仍有反例和接近饱和的任务；后组 optimizer-specific 网格并不重叠，常选下限，单 seed 且用同任务选优/报告，最优比例不可识别。仅保作者实际条件下的边界，不据此新订通用推荐。

### [EverMind: Multi-Round Retrieval](https://evermind.ai/blogs/multi-round-retrieval-letting-the-model-decide-when-to-stop-searching)

模型在召回后可以停止、改写查询再查、选核心证据作末端注入。LongMemEval-S 中具名 k=10→20 使实际输入约 4,891→8,594 tokens 且准确率不升；核心选择平均 1.95 条仍要看分数差和重检索是否有钱/时延。作者多数据集对照各自不同，未把回合外调用成本与同一版本的线上预算做完整对照，不授普适更优；仅报告小规模预算实验。

### [METR Security Update](https://metr.org/blog/2026-08-31-security-update/)

官方事后记录支持有限防御判断：管理面和公开模型凭证在同工作实例协作时，租户/授权边界和实际可使用 secret 不能从登录有保护推出；总体 usage 不能替每凭证异常统计，包括对限流信号的覆盖。公开披露含「未观察到敏感访问但某技术面有原则上风险」；未独立复现或传播攻击步骤。只保对外部署审查、数据与凭证分域和异常审计的真实实例，不认定整改全覆盖或安全保证。

### [PyTorch v2.14.0](https://github.com/pytorch/pytorch/releases/tag/v2.14.0)

正式版本的 clamp / min/max 在边界处应按 dispatcher schema 的 diff input space 解释；固定 scalar 与参加计算的 Tensor 各有回归迁移，不把局部非光滑约定推广所有梯度。c10d 重新配置与 `nccl2` preview、`dynamic_spec` 也分别受具体后端/编译路径限制，未复跑 GPU。发布／兼容改变触发精确深入，长期原理不单由 2.14 标签调整；[复查材料](./_sources/INFRA.md#pytorch-v2140)。

### [SGLang v0.5.19](https://github.com/sgl-project/sglang/releases/tag/v0.5.19)

UnifiedRadixTree 默认推到 full-only、原 flag 弃用，旧较早版本有部分支持，不能重计机制。具名 KDA 验证提交、cached-prefix graph admission 的 correctness 与支持矩阵分别核；作者 bitwise/KL 结果保固定的 B200／模型 shape 或 48 样本测试。DeepEP v2 是这次后端接入，DFlash2 则保 8 月主干事件与这次 release 的区别。不作具名路径以外性能、状态或 schedule 断言；[复查材料](./_sources/INFRA.md#sglang-v0519)。

### [FlashInfer v0.6.18.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.18.post1)

正式 post1 compare 含 2 commits/4 files。旧 ragged prefill 的非空检查可能造成逐调用 D2H 同步；新版让能证明 Q/KV 均为正的 caller 选择跳过，而默认保原空行语义，不把标志打开当修复正确性。仅此发布回归，未验证完整 CUDA Graph 与服务 SLO；[复查材料](./_sources/INFRA.md#flashinfer-v0618post1)。

### [nccl4py v0.5.0](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.5.0)

release 及 tag 示例把 CuTe DSL 的编译所需描述与运行所需 communicator/window 分开；类型级 fake 对象不能作为已注册资源执行。依赖 NCCL 2.31.2 的实际库与 bitcode 对齐，运行时不自动确认、部分设备路径有编译限制；具体 CFT 路径未暴露通信与 barrier。兼容变更不赋跨主机吞吐，也不把后续功能当本版现有；[复查材料](./_sources/INFRA.md#nccl4py-v050)。

## 5. 缺口与下一步

本窗无可执行普通待办；其余只在外部日期原件或具体反例到达时定点重开。

本窗终态保留项不用于正面证据、Books 或无遗漏断言，也不支持性能或安全保证：

- [Google Pubs](https://research.google/pubs/)、[Meta Research](https://ai.meta.com/research/)、[MiMo](https://mimo.xiaomi.com/)和 [Ai2 Papers](https://allenai.org/papers)：分别缺历史日级日期截面／具名初次公开日或必要的可排序原目录；不能以年份、精选和当前露出卡推全机构无遗漏。原日报两篇 Google 具名缺口的精确原 URL 与所需依据见 [09-05 §5](../../09/05/README.md#5-缺口与下一步)，其他逐日按[复用账](./_sources/DAILY_REUSE.md)的窗口定点恢复。百度 08-31 日截面、Anthropic `reward-seeker` 及 Seed 旧早稿资格同样沿 [09-01 §5](../../09/01/README.md#5-缺口与下一步)；OpenAI Defense Factory 正文的首公开日期按 [09-04 §5](../../09/04/README.md#5-缺口与下一步)保留。
- [腾讯混元 Research](https://hunyuan.tencent.com/research)明确平台 Stop，所有入口不访问、不换工具；只有恢复许可或官方带日期原材料才重开本周。[Physical Intelligence](https://www.pi.website/)明确挑战亦不重试；需要正常可核官方目录。[SandAI org](https://github.com/SandAI-org)缺历史有界名单，限定 MAGI-1/MagiAttention 已核 release 不作 org 全覆盖；待可合法取得原日期名单后只恢复这一片，不用替代入口绕开限流。
- 已继承的 17 个中心争议或缺必要原件的家族、其它 arXiv 日期矛盾和早稿资格按各 Daily §5 独立保留，不作为正面周证据、不把本周摘要修订当成旧日证据已经补足。

## 6. 复核

复核者：`/root`（非本报告作者，首批准入校准和独立终稿）；`/root/w46_rebuild`（非 Ch36/Ch66 写入者，实际写后复核）。
结论：通过

终稿实核七份 Daily 原滚动／补窗范围、来源证据与 394 事件→390 家族的 Kimi、Qwen、Astra 归并及继承缺口；核本周覆盖/停止位置与新增候选。独立原证检查含 BenchMIRT 正式 PDF、Prime loader 与实际结果分母、Atlas/Muon 标准审阅，以及 PyTorch/SGLang/FlashInfer/nccl4py 正式版本与具名兼容或正确性条目。Prime 中位数被限定为各取 15 次更新的窗口而非请求长度对齐；作者证据和书稿整合保持受限。排除分层覆盖早公开/再介绍（Sakana Percept-Lens）、范围外应用（Mind Lab 脑编码）、产品/比较条件不齐（EverMind 非技术博客）和已隔离 challenge/限流目录；不以此宣称重审全项目每笔提交、390 份既有研究或所有附件。两处 Books 的实际写后结果见 §4；§5 未解除的来源限制和争议维持终态隔离。

机器检查：`python3 scripts/validate_research.py --report papers/2026/weekly/2026-W36/README.md` 通过，Scoped Markdown 链接目标和 diff 空白检查通过；不代替独立复核。
