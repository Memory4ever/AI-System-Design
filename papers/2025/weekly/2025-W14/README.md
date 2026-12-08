# Weekly Research — 2025-W14

**规范：** V3
**窗口：** 2025-03-30 ～ 2025-04-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T11:23:31+08:00

## 1. 结论

本周基于 04-06 周日之前结束的七个北京时间自然日。七份 [Daily 复用及独立验收记录](_sources/DAILY_REUSE.md)已逐份核对，不重算日报候选、不重跑日源。新增工程证据明确了三种不同的边界：缓存源标识不等于实际制品就绪，恢复训练权重不等于恢复数据进度，限制 GPU kernel 派发工作量不等于物理资源隔离。

本周正文 29 个家族：原 13 项及 16 项具名差额，各有证据与 Books 处置，不把旧稿题录作候选配额。Ch61、Ch29、Ch35、Ch23、Ch45、Ch24 六处实写均通过独立写后检查；其余局部证据只在报告使用，或由已有章节承载。已核实的范围与外部保留见 §2、§5。

## 2. 来源覆盖

周级原始入口、时间字段、实际分页和停止点见 [周源账](_sources/WEEKLY_SOURCES.md)。日报的具名来源、证据、Books 和复核以原件为准。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily 的 RSS / Research 历史、PaperBench | 已检查 | 仅原 RSS 和恢复卡；未宣称全源覆盖。 |
| SRC-ANTHROPIC | Daily 的 Research/News 夹窗和 RSP 2.1 原件 | 受阻 | 窗内个别历史路由限流；RSP 精确版可读不等首公开可定。 |
| SRC-GOOGLE-AI | Daily 的 Google Research 月档、DeepMind 列表与官文 | 受阻 | Google Publications 独立历史序列未全恢复。 |
| SRC-META-AI | Daily 的 FAIR 选编与 Blog p5；继承 04-05 日窗的 Llama 4 检查 | 受阻 | 英文同版首公开未定；可定时官发北京 04-06，不作窗内候选。 |
| SRC-QWEN | Daily 的官方 Blog p2/p3 03-28 和 04-29 夹窗 | 已检查 | 限实际博客。 |
| SRC-DEEPSEEK | Daily 的 API 日志和 GRM 具名证据 | 受阻 | 研究站近窗原档未得；不重试限制入口。 |
| SRC-MOONSHOT | Daily 的平台日志、官仓、Kimi-VL 后界 | 受阻 | 不能替缺失的当期技术清单。 |
| SRC-TENCENT-HUNYUAN | 继承暂停，未请求 | 受阻 | 用户恢复授权才重开相应切片；不替采。 |
| SRC-ZAI | Daily 的 Research、发布日志及 AutoGLM 沉思具体事件 | 受阻 | 并未恢复同期 Research 或同版任务状态/恢复技术原件。 |
| SRC-BYTEDANCE-SEED | Daily 的实取论文数组与 Research 快照、具名事件 | 已检查 | 限各日目录及同版原件。 |
| SRC-BAIDU-ERNIE | Daily 的三月／四月具名官发和中文旧档 | 受阻 | 缺同窗技术目录及 03-31 语音同版条件，不与后续 API 拼接。 |
| SRC-XIAOMI-MIMO | Daily 的首代具名来源晚于本窗 | 不适用 | 仅登记系列，建档不冒充发布。 |
| SRC-MINIMAX | Daily 的双语目录、历史 News 及 Speech-02 原件 | 受阻 | News 不代同期 Research/Agent。 |
| SRC-ARXIV | Daily 的有界主题、日期、New/Cross/Replacement 停点；[旧稿具名差额](_sources/LEGACY_DATES.md) | 已检查 | 只核能改变采用判断的具名增量，不重抓日组、不宣称全榜覆盖，不用 Catchup。 |
| SRC-MISTRAL | News/Release Notes 03-17 至 04-09／04-16 | 已检查 | 限两入口。 |
| SRC-AI2 | Research 两页 03-26 至 04-09；03-31 CodeScientist 出项目范围 | 受阻 | Papers 未返当期切片。 |
| SRC-BLACK-FOREST-LABS | Research 可见最早 05-29，Blog 后录 | 受阻 | 缺同期原始日期段。 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Blog 02-26 与 04-22 夹窗 | 已检查 | 限发布表。 |
| SRC-WORLD-LABS | Research、News 各自相邻卡跨窗 | 已检查 | 限公开目录切片。 |
| SRC-SSI | Updates 三卡，2024-09-04 与 2025-07-03 夹窗 | 已检查 | 限官发。 |
| SRC-REFLECTION-AI | 现行 Blog、News | 受阻 | 无当期原始列表。 |
| SRC-AMI-LABS | 2026-03-10 官方正式启动 | 不适用 | 本窗早于登记来源。 |
| SRC-THINKING-MACHINES | Connectionism 可见早界 2025-09-10 | 受阻 | 不能据该后界判当期零发布。 |
| SRC-PRIME-INTELLECT | 官方 Blog 02-28 至 04-15 | 已检查 | 没有该切片的新增技术卡。 |
| SRC-SAKANA-AI | Blog 03-24 至 05-12，Karamaru、采访定点 | 已检查 | 窗内两篇均无合格采用命题。 |
| SRC-RECURSIVE | Recent Stories 只见后续公开故事 | 受阻 | 未得历史夹窗。 |
| SRC-MIND-LAB | Updates 可见 2025-12-01 后界 | 受阻 | 未得历史夹窗。 |
| SRC-SAND-AI | 官方仓和 MAGI-1 / MagiAttention | 受阻 | MAGI-1 后界可用；缺相邻历史技术目录。 |
| SRC-EVERMIND | EverCore 说明及 LoCoMo 后界 | 受阻 | 后界不证明本窗覆盖。 |
| SRC-METR | Research 03-19 至 04-16；04-04 初步评估 | 已检查 | 只读防御性方法与局限，不取攻击、工作流、案例或混合能力结果。 |
| SRC-PYTORCH | GitHub API p1 2.6.0→2.7.0 夹窗并查包 | 已检查 | 限 Release/包。 |
| SRC-MEGATRON-LM | API p1 0.11.0→0.12.0rc2 夹窗并查包 | 已检查 | 限 Release/包。 |
| SRC-DEEPSPEED | API p1 v0.16.5→v0.16.6 夹窗并查包 | 已检查 | 两个时钟分别出窗。 |
| SRC-VERL | API p1、post0 与 post1 两钟及特定补丁 | 已检查 | 两事件一家庭。 |
| SRC-VLLM | API p1 v0.8.2→v0.8.3rc1→v0.8.3 和包 | 已检查 | rc1、stable 均北京 04-06。 |
| SRC-SGLANG | API p1 v0.4.4→v0.4.5，包 post3→post4 | 已检查 | post4 北京 04-06，不能以 GitHub 不列 post 做否证。 |
| SRC-TRITON-LANGUAGE | GitHub 确版 3.2.0/3.3.0 和官方包 | 受阻 | 常规 API 页仅返回较新历史，不作 Release 全窗覆盖。 |
| SRC-FLASHINFER | .2.4/.2.5 精确 Release、源包；API p4 共 91 条并夹窗 | 已检查 | 本窗唯一 GitHub Release v0.2.5；.2.4 源包不是第二次机制发布。 |
| SRC-NCCL | 确版 v2.26.2-1、cu12 包与 p1 | 受阻 | 主列表未检得同期段。 |
| SRC-HF-TRANSFORMERS | API p1/p2 4.50.3-DeepSeek-3→4.51.0，包同钟 | 已检查 | 4.51.0 北京 04-06。 |
| SRC-KSERVE | API p1、rc1→stable→.15.1，固定 tag/测试和 stable 包 | 已检查 | 只采稳定版确证的路径边界纠错。 |
| SRC-RAY | API p1 ray-2.44.1→2.45.0 与包 | 已检查 | 限 Release/包。 |
| SRC-MCP | 协议 API p1 03-26→06-18 与 Python SDK 03-27→05-01 | 已检查 | 不外推所有语言 SDK。 |
| SRC-MLCOMMONS | 04-03 Daily 定点复用 v5.0 | 已检查 | 不把榜单值作机制证据。 |
| SRC-OPENREVIEW | 04-02 / 04-05 Daily 的 PQCache、TiC-LM、MiLo | 受阻 | MiLo 缺具名早期确版日期，不重试原停查入口。 |
| SRC-MLSYS | 04-05 Daily 的 MiLo 正式稿 | 受阻 | 正式稿不能排除早稿。 |
| SRC-LLAMA-CPP | 04-04 / 04-06 Daily 的具名补丁和发行边界 | 已检查 | 仅已审补丁或确版。 |
| SRC-TENSORRT-LLM | 复用 04-06 Daily；v0.18.0 精确稳定版与包，NVIDIA 真 wheel 与 PyPI dev stub 分开 | 受阻 | 0.19.0.dev2025040100 缺可核的产物/精确源码关系；没据 stub 认定机制。 |
| SRC-JAX | 旧稿 0.5.3→0.6.0 两版与分发夹窗 | 已检查 | 只核具名稳定版，不扫 nightly。 |
| 表外：[Accelerate](https://github.com/huggingface/accelerate/releases/tag/v1.6.0) | v1.6.0 Release/包双钟 | 已检查 | 输入分配和裁剪语义的确版证据见 §4。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KServe v0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) | 2025-03-31 | 稳定版从裸前缀转为路径分隔判据，避免匹配相邻存储标识；3+2+2=7 | 深入完成 | 整合：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) 已写，独立写后通过。 |
| [verl v0.3.0.post0](https://github.com/verl-project/verl/releases/tag/v0.3.0.post0) | 2025-03-30 | checkpoint 恢复步、权重与 loader 位置分属不同对象；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#data-cursor-为什么必须保存)、`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)。 |
| [FlashInfer v0.2.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.5) | 2025-04-04 | Hopper paged MLA 供数、persistent grid/tile 约束及 FP16 QK 分派纠错；2+2+2=6 | 深入完成 | 仅报告：确版内实现/分派事实，不构成新算法、调度保证或隔离。 |
| [Accelerate v1.6.0](https://github.com/huggingface/accelerate/releases/tag/v1.6.0) | 2025-04-01 | 把 FSDP2、DeepSpeed TP 的分组及状态语义暴露到 trainer 与 dataloader 接口；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排)。 |
| [EAST v1](https://arxiv.org/html/2503.23913v1) | 2025-04-01 | 把生成候选按最终答案分簇的离散熵用作自训练 loss 权重，与答错率、逐 token 低概率分开；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#从固定-mask-到有条件的监督分配) 已写，独立写后通过。 |
| [AdaMMS v1](https://arxiv.org/html/2503.23733v1) | 2025-04-01 | 在目标架构对齐后用无标签的一致性代理选插值系数；2+2+2=6 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名) 已写，首句修订后独立写后通过。 |
| [Command A 技报 v1](https://arxiv.org/pdf/2504.00698v1) | 2025-04-02 | 提供 SFT/RL 专家合并的分阶段证据，以及单项专家退化与回归评价代价；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名)。 |
| [SkyReels-A2 v1](https://arxiv.org/html/2504.02436v1) | 2025-04-04 | 分开视频条件注入位置、训练参数范围和身份/背景评价；2+2+2=6 | 深入完成 | 仅报告：局部读数可用，正配方的表文标签未闭，不支持新的 Books 配方或通用最优。 |
| [Thinking Intervention v1](https://arxiv.org/html/2503.24370v1) | 2025-04-01 | 同模型比较普通请求提示和可控生成阶段的无害格式遵循；2+1+2=5 | 深入完成 | 仅报告：有限无害输入处置；不采攻防工作流、具体对抗行为或安全保证。 |
| [Scaling Language-Free Visual Representation Learning v1](https://arxiv.org/html/2504.01017v1) | 2025-04-02 | 用同 MetaCLIP 图片来源而非不同数据池比较语言监督与纯视觉目标，再从固定下游读口分验规模效应；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) 已写，独立写后通过。 |
| [Trimmed Llama v1](https://arxiv.org/html/2504.00557v1) | 2025-04-02 | 首层 cross-attention 分头评分取并集，裁后续层投影前的视觉特征；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#multimodal-kv-选择必须区分-prefill-key-统计与-decode-query-需求) 已写，独立写后通过。 |
| [Scaling Analysis of Interleaved Speech-Text Language Models v1](https://arxiv.org/html/2504.02398v1) | 2025-04-04 | 文字初始化与交错训练用固定追加 FLOPs 重新考察语音模型参数／token 分配；2+2+2=6 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义)。 |
| [FreSca v1](https://arxiv.org/html/2504.02154v1) | 2025-04-04 | 将单个 CFG 差分倍数拆成低/高频两个控制，原等权分支可退回；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) 已写，独立写后通过。 |
| [Chapter-Llama v1](https://arxiv.org/html/2504.00072v1) | 2025-04-02 | 用语音提案选择哪些帧付描述成本，同帧预算比分章；2+2+2=6 | 标准完成 | 仅报告：章节任务、可读性和付费边界，不外推通用长视频读出。 |
| [JudgeLRM v1](https://arxiv.org/html/2504.00050v1) | 2025-04-02 | 判断结果奖励与长度奖励消融，配合交换答案顺序看偏差反侧；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计) 的交换位置、偏差与独立判定。 |
| [IGPG v1](https://arxiv.org/html/2504.02012v1) | 2025-04-04 | 用任务/架构条件生成权重码而不只选现成制品，跨尺寸实测限小网；2+2+2=6 | 标准完成 | 仅报告：候选初始化，不能改变交付制品验证；规模证据不足以替换正式的初始化或预训练论证。 |
| [WikiVideo v1](https://arxiv.org/html/2504.00939v1) | 2025-04-02 | 指定相关视频与真实检索分验，聚合仍可能引用相关性差的摘要；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#连续媒体必须回到原始时间窗口验收)对检索、观测与最终聚合分验。 |
| [YourBench v1](https://arxiv.org/html/2504.01833v1) | 2025-04-03 | 文档派生题检出总排名与学科级相关不等价；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-相关性应分解共同构念与生态噪声) 的逐项与聚合分责。 |
| [vsGRPO v1](https://arxiv.org/html/2504.00883v1) | 2025-04-02 | 视觉空间训练的去 KL 及格式奖励反例；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#多-reward-聚合不能掩盖-channel-collapse)，现稿拆开各奖励通道及参考约束。 |
| [Visual SAE v1](https://arxiv.org/html/2504.02821v1) | 2025-04-04 | 区分视觉激活的概念代理与跨消费者的输出干预；2+2+2=6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#干预表示先声明几何与行为预算)，可读与可控分验。 |
| [ACTalker v1](https://arxiv.org/html/2504.02542v1) | 2025-04-04 | 生成条件分路和区域支持不能用单一同步分数代验；2+2+2=6 | 标准完成 | 仅报告：受控生成的通道消融，不外推身份、物理一致性或部署配方。 |
| [Agent S2 v1](https://arxiv.org/html/2504.00906v1) | 2025-04-02 | 特定 GUI 输入的定位改善后，失败可能转移到规划，不能只验坐标；2+2+2=6 | 标准完成 | 仅报告：无害 UI 的评估及失效分层，不采操作代理实现或攻击场景。 |
| [Query and Conquer v1](https://arxiv.org/html/2503.24364v1) | 2025-04-01 | 在普通只读查询中，用执行结果而非语法投票，部分结果可用性另有方言前提；2+2+2=6 | 标准完成 | 仅报告：基准条件下选择代理的代价和反侧；不扩为数据访问、执行权限或安全保证。 |
| [RIG v1](https://arxiv.org/html/2503.24388v1) | 2025-04-01 | 联合学习动作、预演与复核后选取动作，要分开检验生成和真实反馈；2+2+2=6 | 标准完成 | 仅报告：受限虚拟环境，不能以预演或训练产物替实际环境验收。 |
| [GeometryCrafter v1](https://arxiv.org/html/2504.01016v1) | 2025-04-02 | 点图表示与 VAE 的消融暴露归一视差的远处信息损失；2+2+2=6 | 标准完成 | 仅报告：受测表示选择与例外，不能据某分项推出通用坐标/真实几何。 |
| [VideoScene v1](https://arxiv.org/html/2504.01956v1) | 2025-04-03 | 普通快速蒸馏与保留 3D 先验的蒸馏分验，动态去噪另有消融；2+2+2=6 | 标准完成 | 仅报告：受限重建任务，非整个制品生成链一步或普遍几何恢复。 |
| [RISEBench v1](https://arxiv.org/html/2504.02826v1) | 2025-04-04 | 真人与视觉 judge 对总分和物理合理性分项的一致性不同；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计) 的分项、人评标尺和放行独立性。 |
| [VerifiAgent v1](https://arxiv.org/html/2504.00406v1) | 2025-04-02 | 内容/形式审查与任务特定核验影响精度和召回不同，反馈再用也可反退；2+2+2=6 | 标准完成 | 仅报告：给定题集与调用成本的分账，不把组合或工具输出当通用正确性证明。 |
| [ScholarCopilot v1](https://arxiv.org/html/2504.00824v1) | 2025-04-02 | 生成中检索触发与正文/引文佐证分开；同触发拿走正文的对照揭示不同评价轴；2+2+2=6 | 标准完成 | 仅报告：保留有无参考正文的例证，不以检索命中代事实支持。 |

## 4. 证据与知识整合

### [KServe v0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0)

[固定 rc1 的默认逻辑](https://github.com/kserve/kserve/blob/v0.15.0-rc1/pkg/apis/serving/v1beta1/inference_service_defaults.go#L454-L494)对 ModelCache 直接做裸 `HasPrefix`。同一桶的相邻路径名可以误中缓存。固定 stable 的 [MatchStorageURI](https://github.com/kserve/kserve/blob/v0.15.0/pkg/apis/serving/v1alpha1/local_model_cache_types.go#L67-L82)仅各去掉一个尾斜杠，然后要求同串或下一字符为斜杠；[回归测试](https://github.com/kserve/kserve/blob/v0.15.0/pkg/apis/serving/v1alpha1/local_model_cache_types_test.go)验证正向子目录、邻名和反向父路径。补丁中间版本的 exact-only 不是最后行为。首次通过的匹配仍获 label / 注解，不是最长前缀搜索。该判据不能证明认证、租户隔离、制品版本、PVC 已就绪或请求加速。

[Ch61 的共享缓存邻接段](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane)原有 v0.15.1 独立回收和节点组选定，但未定义前置路径边界。按独立写前检查与单章授权，在二者之间加入稳定版路径判据，保留后续独立 readiness 和原 W18 推导。作者已回读，非作者已查实际正文、相邻和末注；见[写入交接](_sources/BOOKS_PRE.md#ch61--kserve)及[独立复核](_sources/INDEPENDENT.md#books-实际写后)。

### [verl v0.3.0.post0](https://github.com/verl-project/verl/releases/tag/v0.3.0.post0)

固定 [post0 trainer](https://github.com/verl-project/verl/blob/v0.3.0.post0/verl/trainer/ppo/ray_trainer.py#L642-L739)顺序是保存 actor、启用时的 critic、`data.pt`、latest tracker。加载恢复步数和 worker 状态后才读 loader，缺件只警告并保留已经恢复的模型和步；不能称全 job 回滚、恰好一次或从远端可精确重放。打开 HDFS 配置的 resume 尚未实现。现有 [Data Cursor](../../../../books/part-04-training-system/35-checkpoint.md#data-cursor-为什么必须保存)已经区分一个 step 的模型状态和初始/错误游标的后果，并在 [Restore 验收](../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确)要求核下一批与完整更新。实现实例不再造一份规则。

[post1](https://github.com/verl-project/verl/releases/tag/v0.3.0.post1) 公开于北京 2025-04-03，同家族不重复评分。[#850](https://github.com/verl-project/verl/pull/850.patch)只在采用该 Ulysses 补丁的训练路径中检查 Q head 可被 SP 整除、KV head 与 SP 两者一方可整除另一方；少 KV heads 时在 sequence/head All-to-All 前复制到所需数量。同版保留不同模型分支；不能推出任意架构、并行拓扑或端到端性能。[Ch36 Ulysses/GQA 现段](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)已有“Q 合法分片、KV 受限复制并重算通信/驻留”，不把一版具体断言泛化为统一能力。#773 padding 与 #756 lifecycle 的阅读止点独立，详见[确版证据](_sources/FIRST_BATCH.md#定点补证)。

### [FlashInfer v0.2.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.5)

[#991](https://github.com/flashinfer-ai/flashinfer/pull/991.patch)把页索引和 K/V 地址偏移提前给 Hopper paged MLA 固定路径，边界检查仍留在该路径；不把它说成别的后端或别版 ragged 优化，亦不改 attention 的逻辑位置。 [#982 的确版](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.5/flashinfer/triton/sm_constraint_gemm.py#L64-L92)传入 `num_sms`，grid 是其与 tile 数的最小值，persistent kernel 按该值跨 tile；这只是减少可派发工作量，不推出物理 SM 独占、共租 QoS 或同 workload 的 SLO。[#962](https://github.com/flashinfer-ai/flashinfer/pull/962.patch)修补 FP16 QK reduction 的 build/dispatch 选择，不能承诺默认用低精度、资源节省或数值保证。已有 [Ch47 Kernel 语义](../../../../books/part-05-inference-system/47-pagedattention.md#kernel-怎样保持语义)区分间接寻址与计算语义；没有匹配的测量以更新从局部到端到端或硬件隔离的判断，故不改书。v0.2.4 源包不是 POD 的第二次机制公开。

### [Accelerate v1.6.0](https://github.com/huggingface/accelerate/releases/tag/v1.6.0)

v1.6.0 [prepare_data_loader](https://github.com/huggingface/accelerate/blob/v1.6.0/src/accelerate/data_loader.py#L1095-L1111)用 TP 组大小缩减 DeepSpeed 的数据 process index/count，因此同 TP 组消费相同批、沿 DP 分配，非每个物理 rank 都独立读一批。[同版 dispatcher](https://github.com/huggingface/accelerate/blob/v1.6.0/src/accelerate/data_loader.py#L756-L776)明确拒绝 TP 加 DP/FSDP 的 dispatch 组合，不能把普通分片路径等同所有输入模式。FSDP2 opt-in 的 [clip](https://github.com/huggingface/accelerate/blob/v1.6.0/src/accelerate/accelerator.py#L2575-L2589)在对应完整模型参数时用 PyTorch 接口，而 DeepSpeed 的同名 API 返回 None，实际 clipping 在 backward 执行；不能把一个统一 API 的返回或调用时机继承给另一 backend。这里只验静态实现，无匹配速度/梯度结果；[Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排)已明确“同 TP 组复制、沿 DP 分片，按消费布局付搬运和校验”，版本接口不另入书。

### [EAST v1](https://arxiv.org/html/2503.23913v1)

§3.1–3.3 / Algorithm 1 按问题对最终答案分簇，用簇频率算 entropy，以均值归一权重乘原 loss；§4.3 把答错比例和最常见错误与该熵分开。反复给同一错答可以高错误率、低熵。训练正/负样本仍用金标末答筛选，§4.1-2 用 128 次生成/题，1B/8B 指令模型，三轮训练 epoch、等基础 loss 超参，另有 exponent 搜索；1B KTO/GSM8K 53.0 不变，MATH 28.8→29.9，不能用有利局部签稳定增益。§3 公式只在正熵给出有效映射条件，精确零熵处理未明确，不给可复现配方。作者结论限两数学集与相应协议，不推高熵就是新知识或正确性。按独立 PRE 融入 Ch29 的固定 Mask 导语与逐位置／历史分配之间，只采按题重权与监督来源的区分，实际段见 [Ch29 交接](_sources/BOOKS_PRE.md#ch29--east)。

### [AdaMMS v1](https://arxiv.org/html/2503.23733v1)

§3 / Algorithm 1 先按角色将目标参数映射到可对应的源参数，在目标架构上插值，再以无标签目标输入上“相邻候选是否改答”作提名信号。评估用测试输入子集做无标签选参，即使不见答案也不构成样本独立评价。Table 4/5 的 Qwen2-VL-7B 方向：MMMU 50.11→51.11，OCRBench 86.00→85.50；颠倒目标不自动继承最佳 parent 的能力。在给定网格内与 oracle 接近也不能普适，§6.2/6.3 有任务反退和权重较大时输出异常。正文的凸性假说不作为正确性或通用最优证明；无标签并不省映射、多候选推理或独立回归。按独立 PRE 写在 Ch35 参数坐标导语之后、dual matching 之前，保留未对应参数与反向合并边界，不触及 W11 的异步保存已有覆盖。实际段见 [Ch35 交接](_sources/BOOKS_PRE.md#ch35--adamms)。

### [Command A 技报 v1](https://arxiv.org/pdf/2504.00698v1)

[03-13 官发](https://cohere.com/blog/command-a)已公布模型、权重和性能主张，不重报。v1 §3.4.3、§4.9–4.10 的新增是同基座专家权重合并后的能力保留、留一诊断与独立修整。作者 Figure 12 的跨指标平均保留跌幅只反映所跟踪的指标，RAG/通用与代码保留不同，且不是同预算各方法普遍优势；§4.9.2 的低学习率后训练与 §4.10 多阶段修整不能反推合并自身免费或全无损。[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名)已有把相容坐标、expert 子集与配权、全域回归与评估开销分账的制度，不再按厂商重写。

### [SkyReels-A2 v1](https://arxiv.org/html/2504.02436v1)

[项目页](https://github.com/SkyworkAI/SkyReels-A2)把 04-03 预览代码/权重和 04-08 leaderboard 分开；这里归的是北京 04-04 v1 论文，不用可变 README 定出版时间。§3.4 声称固定数据/步数、seed、学习率做架构消融，但 data mixing 实际另以固定多主体规模增加单主体，不是等量换比。Table 2 的 Before→After VAE：ID .398→.388、背景 .677→.697；Cross-1→Full 则图像质量 .683→.692，ID .398→.389。表题说 After VAE 与 1:0，逐行和正文不能拼成唯一最优配方；只采有限反向取舍，不采参数选择或跨闭源端的总体优势。Table 1 也有背景弱项，样本、硬件与端到端成本不足以承诺一致性或服务吞吐。

### [Thinking Intervention v1](https://arxiv.org/html/2503.24370v1)

只审阅 §3 无害 IFEval 格式约束、§6 的上下文限制和附录 B 受试范围。相同开放模型和本地可控生成接口下，普通提示与提醒基线对照说明输出对控制位置敏感；编辑措辞、额外 tokens 或模型可控接口会影响结论，不把差异全部归因于介入位置或内部推理状态。原文测试是合成可判定格式，不是绕过/攻击、真实权限访问或可操作防御的证据；不采相应流程或样本，也不据该结果替 Books 中的输出约束或独立验证改机制。

### [Scaling Language-Free Visual Representation Learning v1](https://arxiv.org/html/2504.01017v1)

§2.3 固定视觉 VQA 读出使用 Llama-3 8B Instruct、冻结 vision encoder，但两阶段适配仍有文字（先 projector、再 projector 与 LLM）；§3.1 的 ViT 尺寸与训练图像来源相同，各方法仍用各自原训练 recipe，不宣称 FLOPs 等价。§3.2 的 8B 是从 2B 唯一图像池增加样本读次数。§4 Table 2 同 2B encoder 的全采集数据下 Web-DINO OCR/Chart 26.8，低于 CLIP 36.1；筛到 1.3% 的图表/文档图像可在所报运行中到 40.4，General 72.8→70.7，筛图用 SmolVLM2 也付费。无文字目标不等于图像没文字、数据选择没语言模型、下游开箱 zero-shot 分类或所有切片胜。主张是数据来源与预训目标需要分别控制，不是纯视觉必然替代 CLIP。[Ch23 PRE](_sources/BOOKS_PRE.md#ch23--web-ssl)。

### [Trimmed Llama v1](https://arxiv.org/html/2504.00557v1)

§3–5 给出首次 cross-attention 上对 query 求和、逐 head top-k 再取并集；比例是每 head 预算，不是最终并集大小。90B 的 15% head 比例实际视觉保留约 45.7%–52.4%，部分指标仍退。A100 80GB、11B、Table 2 的 backbone 首 token 在 50.9% 实际特征时 Batch 1 从 95.1 到 91.2ms，Batch 32 从 3940.0 到 3165.5ms；不是整个服务 TTFT/SLO，也不是 90B 相同设置。首次完整 cross-attention、分数、去重索引和后层重投影均计费；随机及规则空间采样是同类反侧，不证未来解码 query 或跨请求通用。[Ch45 PRE](_sources/BOOKS_PRE.md#ch45--trimmed-llama)。

### [Scaling Analysis of Interleaved Speech-Text Language Models v1](https://arxiv.org/html/2504.02398v1)

§4.3 从头 vs 文字初始化与训练时交错分别比较；0.5B Qwen2.5 约 5k 步所见语音语义收益不能继承给 OPT 125M。§5 在离散模型尺寸按追加训练的近似 FLOPs 固定 N/D，未包括已有 TextLM 的训练账；放大模型也改变起点专家性。Table 2 的语音单向与跨模态并非全优于 SpiritLM；同家族更长追加训练下 Qwen 7.6B 部分跨模态方向反退，没有通用指数。该受限例支持 [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义)已经分开的 base 曝光、追加语料和独立全生命周期预算，不再加一条普遍语音模型容量配方。

### [FreSca v1](https://arxiv.org/html/2504.02154v1)

§3.3–3.5 对 CFG 有条件／无条件分支预测差按半径分两个互补频带，再回到采样器；等权退回同一整体缩放，不改双支求值。§4.2 Table 2：DDPM 分支 VLM 判断成功 75→80，质量 4.23→4.18；LEdits++ 成功 72.5 持平、质量分有变化。两基座超参不同，§4.3 也观察高频权重可以改结构，不能说低频等于结构、高频只等于细节。FFT/逆变换和调参均不为零，不拿深度小节替编辑的因果/延迟证据。[Ch24 PRE](_sources/BOOKS_PRE.md#ch24--fresca)。

### [Chapter-Llama v1](https://arxiv.org/html/2504.00072v1)

§3、§4.3 Table 3：先由 ASR 预测分章点，只对候选帧付描述费，分章器随后读时间戳、转写和描述。1,000 训练／300 验证视频，10 均匀帧与 10.3 学选帧时分段 F1 40.1→42.6；100 均匀帧的 CIDEr 83.8 高于学选帧的 82.4。不把较少帧当端到端计时，ASR、选帧器另训与帧描述仍计费；无语音或非分章任务不继承。

### [JudgeLRM v1](https://arxiv.org/html/2504.00050v1)

§3.2–3.3 按判断结果奖励，不由生成更长的理由代理判对。§4.3 Table 1 加长度奖励反而退，§4.4 Table 3 换序后相对 Qwen 基座一致率 77.11→84.50，一侧偏差下降，另一侧 9.93→10.11，偏差差距反而扩大 3.04→4.72；不能说排序不变或总体偏差消失。判分器、训练/生成成本及人类真值仍要分开。

### [IGPG v1](https://arxiv.org/html/2504.02012v1)

§2–4 以 VQ-VAE 编码参数块，自回归生成码后解回权重，架构描述决定消费布局。§4.4 跨变体实验训练集是 CIFAR-10 上的 ResNet 56 系列小网，不能推无约束大模型；§4.3 的 MobileNetV3 域迁移未微调时可接近随机，早期才见改善；附录 D 逐层编码在 OOD 更好，不照取整模型一定更连贯。训练模型库、码本、生成、解码和独立精调/功能校验均计费。

### [WikiVideo v1](https://arxiv.org/html/2504.00939v1)

§4.1 先以视频逐个抽观察，再由文本聚合文章；§5.3 Table 5 同 QwenVL2.5 的 CAG 对照：指定相关视频到实际检索，ROUGE-1 33.96 变成 24.13 或 23.84。更好的检索 nDCG 不自动带来更高聚合分，误召回仍可被写进内容；§5.2 加音频转写可缩短文章并降覆盖。保留检索、回原片、聚合与 claim 核验的分责，不能由局部生成分签事实完整。

### [YourBench v1](https://arxiv.org/html/2504.01833v1)

§2.3 引文过滤只量文字匹配，去重后仍可按原簇大小重加权，不认证答案被引内容蕴含。§3.3 与附录 F：模型平均结果的秩相关可达 1，但按学科×模型的 56 对只有约 .30；正文与附录对聚合样本数有不同记法，不将二者混成同一置信陈述。题生成、多个 judge 与事实抽检仍计费；文档更新日期与冻结测量方案不能保证无污染。

### [vsGRPO v1](https://arxiv.org/html/2504.00883v1)

§§3.3.2–3.3.4 / Figure 3：此设置去 KL 的反侧主要由 format reward 曲线说明；小正 KL 不是通用初值，格式收敛早于准确性，额外长度奖励也未认证有效观察。Table 2 对 SFT 与 DPO 的比较受 preference pair 构造等预算条件限制，不从特定 Qwen2-VL 与 VSI 训练套件外推全部 GRPO 或视觉推理。

### [Visual SAE v1](https://arxiv.org/html/2504.02821v1)

§§3.2–3.3 / Tables 1、3：稀疏坐标的高激活图像相似是一种代理；固定消费端，改变视觉 encoder 的稀疏激活可让输出词的 CLIP 相似度变动。扩展系数可同时改善最好坐标却恶化最低坐标；干预的人口包括空白图与有限 ImageNet 图，并无全域概念纯度或行为因果的保证。需要另验重建、无干预以及非目标任务，不能只报最高激活例。

### [ACTalker v1](https://arxiv.org/html/2504.02542v1)

§3.2–3.3 用分支与区域掩码划分生成条件；§4.3 Table 3 同一音频条件移除 mask-drop 策略（非取消区域掩码）的 Sync-C 4.953、完整音频分支 5.317，但移除身份条件的 Sync-D 7.748 反而低于完整音频分支 7.869，不能把单一同步读数当全维度。视听共同分支看到更多输入，不代等预算单分支。无部署、无身份冒充或对抗细节。

### [Agent S2 v1](https://arxiv.org/html/2504.00906v1)

仅看无害 UI 的 §4.3–4.4 评估。按作者消融，定位模块在较长执行预算下的变化比短预算大；去掉专家后的子任务率只来自曾路由给该专家的子集，不能当全任务估计。作者仍把规划列为最大故障类，误定位减少不能证明任务状态、权限、确认和完成。一律不采用自主攻击或操作工作流。

### [Query and Conquer v1](https://arxiv.org/html/2503.24364v1)

§3、§4.3 用结果空间比较普通只读查询，输出一致不是意图正确或其它数据上语义等价。Table 2 的局部执行效果不总赢，例如较大模型部分指标退；这个分支还依赖可执行前缀的方言、转换语料和更长提示，候选运行与选择都不是免费。仅采用评估边界与安全普通数据库用途，不展开越权或攻击路径。

### [RIG v1](https://arxiv.org/html/2503.24388v1)

§3.3、§4.4–4.5 分开预测后果、按预测复核和实际任务完成；Table 2 加入 lookahead 的 FID 改善不伴所有子指标同向，例如环境理解分 8.4→8.1。控制在同一虚拟环境，联合数据/工具与运行预算不一致不拿样本效率倍数做因果；生成帧不是独立真实观察，不给具身部署或安全保证。

### [GeometryCrafter v1](https://arxiv.org/html/2504.01016v1)

§3、§4.3 Tables 3–5 分验点图重建和扩散预测；同一工程中把点图 VAE 换为归一视差的原 VAE 并重训，远处的信息在若干数据集退，但 KITTI 的相对误差 5.00→5.25 反向、另一列略升。测试真值距离上限与坐标变换共同限定结果，不能签通用 3D 重建。

### [VideoScene v1](https://arxiv.org/html/2504.01956v1)

§3.3–3.4、§4.3 Table 3 把 3D-aware 蒸馏与动态去噪分开，对照 RealEstate10K 中完整分支 FVD 97.53、无动态分支 106.28、普通加速替换 543.53；后者换蒸馏方案而不只单一常数。结果是给定粗几何和数据下的视频质量，非测量真实场景或整个数据制备/推理链一步。

### [RISEBench v1](https://arxiv.org/html/2504.02826v1)

§§2–3.2 分开指令、外观与视觉可信度；六名评审只对两种生成器的人口核对自动分，且整体 MAE 0.53 掩盖较难约束的视觉可信度分项，它在合成分中权重还较小。只采独立分项的诊断，不将分数、视觉合理或任何模型的排序当物理真值。

### [VerifiAgent v1](https://arxiv.org/html/2504.00406v1)

§4.3 Tables 4–5 分开一般审查、专门核验和反馈再用；MATH 的移除工具分支召回变高而精度下降，ProverQA 的追加反馈也可低于原答。附录 D 的调用费比较依赖后端、候选数和任务；强单次推理可胜较弱多次核验，不授通用节省或把工具证词当真值。

### [ScholarCopilot v1](https://arxiv.org/html/2504.00824v1)

§3、§4.4 Table 2：生成触发检索与消费参考内容不是同一事；保留触发但不给参考内容，连贯性 3.66→3.25，完整性却略升。§5 的 10 人是局部使用者评分，召回和正文评分都不认证逐项引文真支持；训练检索器、索引与内容核读全部计费。

三条 Daily 复用的边界：① [MTA 的 Ch14 写后](../../04/03/README.md#6-复核)说明带宽/复用方式要与生成语义分开；这和 FlashInfer 指针供数属于不同层。② [ZClip 的 Ch28 写后](../../04/05/README.md#6-复核)保留训练尖峰与最终优化状态的区分；不以它为 verl 数据连续性做背书。③ [PaperBench / MLPerf](../../04/03/README.md#4-证据与知识整合)各自保有独立的评价对象与协议，不同评价数不直接拼成同一进展。

## 5. 缺口与下一步

**本窗终态保留项：** [复用账](_sources/DAILY_REUSE.md)所列的日报覆盖、限流和日期事件只定点重开。混元仅用户解除暂停；FAIR/DeepMind/DeepSeek/Moonshot/Z.ai/ERNIE/MiniMax 按原报告使用当期可读、可夹窗的官方原件；RSP 2.1、ORZ、MiLo 需要能定日的同版首公开依据。Llama 4 英文需区分北京 04-05 与 04-06 的独立官方源或当期时间化快照，原 gate 不绕。没恢复的 Ai2 Papers、BFL/Reflection/TML/Recursive/Mind Lab/Sand/EverMind 历史目录和 Triton/NCCL Release 原段见[周源账](_sources/WEEKLY_SOURCES.md)，同窗可读正文或有可核边界的公开日期段才重开。TensorRT-LLM dev 缺能将对应 wheel 绑定精确源码及关键变化的官方证明；不把 stub、发布时间或稳定版说明用于推测 dev 机制。上述保留项不用于正面证据，不进入 Books，不支撑无遗漏断言。

**窗外定点：** Transformers 4.51.0、vLLM 0.8.3/rc1、已有日期的 Llama 4 官发为北京 04-06；Rethinking Reflection v1 北京 04-08。均不迁移日期或代签 W15。

## 6. 复核

复核者：主协调（本周报告非作者、六处 Books 正文非写入者；区别于周报作者 Erdos）。

结论：通过

已查七份 Daily 的窗和各自验收、周级入口及实际停止条件、全部 29 项候选、须复核的关键排除及分层样本。复核纠正 ACTalker 的消融对象，确认 Ch35 共同预训练来源首句的实际修订；另五处 Books 回读也通过。详见[独立复核](_sources/INDEPENDENT.md)。V3 结构校验仅作机械检查；具名外部保留仍按 §5 隔离。
