# Weekly Research — 2026-W44

**规范：** V3
**窗口：** 2026-10-25 ～ 2026-10-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-05T05:55:00+08:00

## 1. 结论

本周由运行周日11-01汇总，完整覆盖Oct25～31，不按月末截断。每日组直接复用[Oct26](../../10/26/README.md)、[Oct27](../../10/27/README.md)、[Oct28](../../10/28/README.md)、[Oct29](../../10/29/README.md)、[Oct30](../../10/30/README.md)、[Oct31](../../10/31/README.md)、[Nov01](../../11/01/README.md)七份Daily的有效来源、筛选、必要证据、Books与实际POST；新增只检查29个每周来源及实际触发的具名原件，没有重跑七次Daily。

七份Daily的480条事件记录，经arXiv基ID/官方项目身份及跨日Kimi Code四事件归并，复用477个唯一家族；新增周级8家族（六个代码项目的九次release、Prime与Mind Lab两篇官方说明），合计485家族，不等485篇新论文或已证实的新贡献。按家族最终采用归并为428整合、50具体已有覆盖、6仅报告/关闭、1中心争议；Kimi早晚事件的两次低关闭和两次整合仍分别保留，不用后事件倒签早事件。归并及实际终存独核依据见[Daily复用](./_sources/DAILY_REUSE.md)。

本周新增8家族均完成受影响必要审阅及独立复核：5项最小缺口已真实写入Ch28、30、35、49的六段正文并通过唯一非writer实际POST，另3项由现有具体论证承载。普通扫描、审阅、Books与POST待办为0；唯一reader已在R14通过完整六部分语义DAY，本次实际保存完成态，保存态FINAL以唯一REVIEW末节的实际读回为准。不是把正文写出或V3通过当完成。

真正值得保留的是三个边界：adapter placement会改变共享KV的生产者身份；activation重算与checkpoint恢复都必须声明究竟保留哪份状态；并发路径的原子、完成与phase资格不能由“有wait”或数值输出相同代签。它们是不同层的原理复用，不是同一产品的直接演进。所有性能与正确性结果仍限原配置，本轮没有运行GPU实验或认证生产能力。Daily目录缺额、早正文差额、31681中心争议及Ai2 Papers日期切片继续隔离，不授相应正面Coverage/Evidence或无遗漏保证。

## 2. 来源覆盖

每日来源不重新抓取；七份Daily的实际入口、查询与停止点沿原记录复用。新增29源的原始响应、核心初筛、分页与具名恢复见[DISCOVERY](./_sources/DISCOVERY.md)，每行只对实际暴露的范围作判断，不声称机构全网绝无发布。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份Daily的Research/News/RSS及具名原文；Terra、监测说明、AIPREF与Model Spec事件沿原日 | 已检查 | 仅已记录公开入口；不重算原日证据 |
| SRC-ANTHROPIC | 七日Research MostRecent越窗停止与Oct27 judgment原件 | 已检查 | 无新增具名普通待办 |
| SRC-GOOGLE-AI | 七日DeepMind/Research Blog及具名Genie/Carbon/PlanAssist原日处置；Pubs年/主题目录无法映日 | 受阻 | Oct25～31完整Pubs日级切片隔离；Blog原件不因此失效 |
| SRC-META-AI | 七日Research/Publications真实不可读/混序与Blog替代、有界查询 | 受阻 | 同窗Research日目录未恢复；不授零发布或无遗漏 |
| SRC-QWEN | 原日公开retrieval中英40条/config60与release；nightly已审层复用 | 受阻 | 当前暴露列表有效，但2026独立Research日期切片缺额不由旧列表补齐 |
| SRC-DEEPSEEK | 七日News/changelog最新Oct17→Sep10等原停止点 | 已检查 | 不扩全部repo普通commit |
| SRC-MOONSHOT | 七日Blog/Research导航及Kimi Code release/四实施原件 | 已检查 | 目录滞后不授全机构无活动；同项目事件按family归并 |
| SRC-TENCENT-HUNYUAN | 可恢复日实际publicList/UI All沿原日；不借后日UI补前日目录 | 受阻 | Oct27/Oct30的具名中文All目录缺额仍隔离 |
| SRC-ZAI | 七日Research时间列表与当前原件，越窗停止 | 已检查 | 不扩旧全部论文 |
| SRC-BYTEDANCE-SEED | 原日public_papers分页/五类Blog；Recycler保Oct25官方稿归属 | 受阻 | Oct30 AIinfra total4/list3未暴露身份保留；不造第四项 |
| SRC-BAIDU-ERNIE | 原日中文Blog页1/2越窗停止 | 已检查 | 仅该实际目录范围 |
| SRC-XIAOMI-MIMO | 原日Paper/Blog/More及具体日期路由，旧产品壳日期恢复沿原日 | 已检查 | 不将模型菜单当新公开事件 |
| SRC-MINIMAX | 七日中英Blog/Agent Techblog窗口及Time说明 | 已检查 | 原日有限工程采用，不扩所有repo |
| SRC-ARXIV | 七日约定主题/分类相关标题浏览与精确公告/版本；Oct29维护停发与Oct31周末边界已核 | 已检查 | 不是submitted缓存或全学科召回；六早正文差额与一中心争议另隔离 |
| SRC-MISTRAL | News Oct29→Oct21；Le Chonk完整核心及linked card/report日期定点 | 已检查 | 无贡献候选；窗外后补report不回填Oct29 |
| SRC-AI2 | Papers首10无可靠日日期；Latest Nov3→Oct27→Oct23；novelty原文/旧题摘及精确DOI | 受阻 | Papers完整日期级历史切片隔离；已见blog不是新论文首发 |
| SRC-BLACK-FOREST-LABS | Research整页3项，最新Mar3，无分页 | 已检查 | 仅当前研究目录 |
| SRC-PHYSICAL-INTELLIGENCE | 主页研究日期序最新Oct13→Apr16，越窗停止 | 已检查 | 无当前目录本窗项 |
| SRC-WORLD-LABS | Research与News整页，最新Sep28 | 已检查 | 无当前目录本窗项 |
| SRC-SSI | Updates三条最新Jul26 | 已检查 | 无当前目录本窗项 |
| SRC-REFLECTION-AI | Blog两项最新Oct5；Newsroom首9条最新Jul14即停 | 已检查 | 未Load more无关旧项 |
| SRC-AMI-LABS | Updates仅Mar10 launch | 已检查 | 无当前目录本窗项 |
| SRC-THINKING-MACHINES | Connectionism7项最新Jul31 | 已检查 | 无当前目录本窗项 |
| SRC-PRIME-INTELLECT | Blog Nov3→Oct29 MegaMoE→Oct19；核心与三图实际读 | 已检查 | 局部微基准与fullstep分开，无复现 |
| SRC-SAKANA-AI | Blog Nov2→Oct30/28/27→Oct23；两个可能技术条目完整核心 | 已检查 | 三项具体N，不扩旧附件 |
| SRC-RECURSIVE | 主页→Updates自家研究Oct21/Jun11；媒体混序逐日期看 | 已检查 | 无当前目录本窗自家研究，不将旧Flint重列 |
| SRC-MIND-LAB | Publications最新Oct16；Updates Nov2→Oct29→Sep22；LoRA全文必要域 | 已检查 | 客户/production宣传未采用 |
| SRC-SAND-AI | 组织研究导航及四repo releases 0/0/14/2；已见Nov4和Sep18/Jul1窗前界 | 已检查 | updated不等研究发布，无逐普通commit扫描 |
| SRC-EVERMIND | 主页→带日期/blogs两组；研究最新Sep4，通用Blog Nov4/3/2→Oct30/29/27/26→Oct23；EverOS releases22条至Oct22 | 已检查 | 四篇核心N；不再保留已恢复Blog的伪受阻，不授全网完整性 |
| SRC-METR | 主页Recent/Updates Oct22→20，Research最新Aug26；Oct29重要修订复用DailyOct30 | 已检查 | 修订仍只是整改声明，未获独立复验，不新增family |
| SRC-PYTORCH | releases API第一页30条，v2.15 Oct29→v2.14.1 BJT Oct1；BC/安全与具名变化 | 已检查 | 不逐整版PR；版本支持非全后端验证 |
| SRC-MEGATRON-LM | API30条，core0.20 Oct30→Oct13；highlights及7771/6388必要域 | 已检查 | 既有PR机制不冒称本周first |
| SRC-DEEPSPEED | API30条，0.19.9 Oct30→0.19.8 Oct20；8891/8876/8782 | 已检查 | 特定硬件回归非所有后端/配置 |
| SRC-VERL | API16条全返回，首0.9.1 Sep20 | 已检查 | 无当前目录本窗release |
| SRC-VLLM | API30条，Nov2 rc→Oct18 0.32，已跨下界 | 已检查 | 无当前目录本窗release |
| SRC-SGLANG | API30条，Nov3 0.5.23→Oct19 0.5.22 | 已检查 | 无当前目录本窗release |
| SRC-TRITON-LANGUAGE | API8条，3.9 Oct28→3.8 BJT Aug29；frontend/compiler及10816/11624 | 已检查 | 不把编译器语言当推理服务器；性能宣传未采用 |
| SRC-FLASHINFER | API30条，Nov4 0.7.3→Oct30 rc1→Oct24 post1；6157/5663/6443 | 已检查 | 未遍历全部生成程序/benchmarks；仅采用必要域 |
| SRC-NCCL | API17条全返回，首tag2.32.3-1（BJT Sep18），另nccl4py0.6（BJT Sep24） | 已检查 | 无当前目录本窗release |
| SRC-HF-TRANSFORMERS | API30条；5.21 Oct27、5.21.1/5.22 Oct29、5.22.1 Oct30，至Oct20窗前；三具名PR深入 | 已检查 | 四release一family；未支持路径与旧PR日期保留 |
| SRC-KSERVE | API30条，最新0.21 BJT Sep26 | 已检查 | 无当前目录本窗release |
| SRC-RAY | API30条，Nov4 2.60→Oct21 2.58.1/2.57.1 | 已检查 | 无当前目录本窗release |
| SRC-MCP | API9条全返回，首tag2026-07-28，published Jul28 16:47:49Z（BJT Jul29） | 已检查 | 教程提MCP不等重要协议变化 |
| SRC-OPENREVIEW | DailyOct31三个具名早稿身份/正文恢复实际触发，原失败与保留复用 | 受阻 | 37679/37685/38296的公开早稿/修订记录及正文，见§5；未扫会议全站 |
| SRC-DEEPGEMM | Prime正文具名引用的原始项目仅用于识别所扩前向路径 | 已检查 | 不据引用宣称代码已核、反向开源或性能复现；未扩repo扫描 |
| 表外：[IETF AIPREF](https://www.ietf.org/archive/id/draft-kelley-aipref-training-preference-signal-00.txt) | DailyOct31已触发草案00，必要层/实际POST直接复用 | 已检查 | 草案接口不是已部署标准或法律结论 |
| 补检：[Ai2官方域](https://allenai.org/) | Oct25～31七日期OR×model/research/training；只看首批返回结果，不翻页；精确查询见DISCOVERY | 已检查 | 搜索不授召回，未得额外具名线索不等零论文 |
| 补检：[EverMind官方域](https://evermind.ai/) | October2026 memory research EverCore；只看首批返回结果，不翻页，定位后回/blogs及原文；精确查询见DISCOVERY | 已检查 | 仅线索恢复，不以摘要/crawl日期代官方证据 |

其余按需组没有本周新发布批次/重大变化触发；已有候选打开必要PR/card不等新增整站发现任务。日级14 ID与周级29 ID均有明确处置，外部覆盖保留不计正面通过。

## 3. 候选与判断

下表仅列本周新增8家族。477个有效Daily家族按合同直接去重复用，不再列为待审候选或重复评分；完整原候选、精确事件与Books处置仍可从七份Daily定位。[跨日归并](./_sources/DAILY_REUSE.md)明确Kimi与METR的重要不同事件。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Prime Mega MoE: Fast Fused MoE Kernels for Training](https://www.primeintellect.ai/blog/prime-mega-moe) | 2026-10-29 | 前向融合扩到重叠反向，layer/fullstep不同分母需分别验；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 MoE dispatch与UniEP](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)，tile-ready forward/backward与完整step资源；R11具体NC |
| [PyTorch v2.15.0](https://github.com/pytorch/pytorch/releases/tag/v2.15.0) | 2026-10-29 | SAC ordered-effect重放、通信dtype/PG及加载边界实际改变；2+2+2=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Activation checkpointing](../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈)，一段实际POST；其余具体边界沿下节既有owner |
| [DeepSpeed v0.19.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.9) | 2026-10-30 | 跳moments不应丢FP32 master；多组collective顺序与masked softmax反证；1+2+2=5 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35低精度恢复](../../../../books/part-04-training-system/35-checkpoint.md#低精度参数恢复要区分数值编码与更新状态)，一段实际POST；其他域具体已有覆盖 |
| [Adapting Causal Encoder–Decoder Models with LoRA](https://www.mindlab.im/updates/adapting-causal-encoder-decoder-models-with-lora) | 2026-10-29 | placement改变shared-KV writer身份，冻结block20写路径后保global共享；2+2+3=7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 Rank与target modules](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)，LayerLoRA后两段实际POST |
| [Triton v3.9.0](https://github.com/triton-lang/triton/releases/tag/v3.9.0) | 2026-10-28 | 原子memory语义需要CTA协作ordering，E8M0 byte极值纠错；1+2+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 TMA/同步](../../../../books/part-05-inference-system/49-tensorrt-llm.md#tma-解决搬运不负责矩阵计算)，lane/CTA一段实际POST；格式细节留报告 |
| [Megatron Core v0.20.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.20.0) | 2026-10-30 | 超时继续读旧routing与预取未发布参数是两种silent corruption；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，TokenDispatch、expected epoch/ready与Failure分责；group次序回指`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#process-group-是执行语义)；R11具体NC |
| [FlashInfer v0.7.3rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.3rc1) | 2026-10-30 | parity领先两phase会alias；rendezvous与pack语义不能由地址/shape代签；1+2+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#tma-解决搬运不负责矩阵计算)，phase复用一段实际POST；其余具体实现边界留报告 |
| [Transformers v5.21 / v5.21.1 / v5.22.0 / v5.22.1](https://github.com/huggingface/transformers/releases/tag/v5.21) | 2026-10-27 | functional通信/冻结FP8仍需input backward，cache位置元数据随生命周期操作；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 autograd/completion](../../../../books/part-04-training-system/36-distributed-training.md#collective-进入计算图后completion-也成为-autograd-语义)、`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)、`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩索引与共享必须提交同一个-kv-identity)具体论证；R11 NC，后续三事件不重复评分 |

## 4. 证据与知识整合

### [Prime Mega MoE: Fast Fused MoE Kernels for Training](https://www.primeintellect.ai/blog/prime-mega-moe)

采用官方Oct29核心与三张[原始图](./_sources/prime-blog_layer.png)，作者/reader均实际看图。新增是把DeepSeek融合前向扩到重叠反向，不是改变router。3.11×对应30B-shape的forward 12.0→3.9ms；full-AC layer是2×forward+backward，为39.3→15.9ms（2.47×），235B-shape为71.9→43.7ms（1.64×），不能称3.11×训练层。

全step同Prime-RL基线为2.78→2.08s与12.72→9.65s；另比TorchTitan不是同一纯kernel消融。条件为每节点8×H200，Qwen30B四节点/235B十六节点、16k、microbatch1无累积、EP8+全局FSDP、FP8、full checkpoint、fp32 AdamW、fullgraph、无offload；只报20步中6～20均值，不含长期质量/多seed/部署SLO证据。BF16与Blackwell MXFP8支持声明不由H200图统一认证。

Ch36的TokenDispatch/UniEP已具体讲forward/backward的tile-ready融合、完整top-k combine、SM/HBM/队列费用与顺序reference回退；Overlap小节又要求完整critical-path而非overlap比例。故新实现验证有价值，但没有缺失的长期机制需再写一段。未核Prime反向代码或本地复现。

### [PyTorch v2.15.0](https://github.com/pytorch/pytorch/releases/tag/v2.15.0)

精确published_at `2026-10-28T17:09:49Z`对应BJT Oct29。已读相关BC、New Features的lazy_init与Security全部三条，不只读Highlights。SAC eager的PREFER_RECOMPUTE现在保存ordered-effect输出，MUST_RECOMPUTE仍显式选择；compile不能把forward effect接入backward effect-token chain时拒绝，c10d不适用该eager override。Ch28原有activation存储/重算/压缩而缺副作用重放边界，已补一段；不会把持久Checkpoint搬到此owner。

其他实际变化保版本性：FSDP2 `reduce_dtype=None`随原grad dtype，不能由param dtype推通信字节；NCCL PG默认device绑定与P2P communicator策略改变，但Options.lazy_init是显式例外，不能称所有new_group立即分配；DCP stride metadata让新checkpoint不兼容旧reader。Ch36已保实际dtype/group/readiness，Ch35保存format/layout与reader兼容，这些未另造版本手册。

Security三项分别限制NEWOBJ无BUILD的未初始化对象、过长SHM socket path与process-wide exception allowlist/list-subclass override；它们支持Ch72现有“不可信模型/代码输入、隔离转换与固定digest”的具体装载风险，不支持weights_only或整版安全保证。没有实际执行这些回归或安全测试。

### [DeepSpeed v0.19.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.9)

本周release事件为BJT Oct30；背景[8891](https://github.com/deepspeedai/DeepSpeed/pull/8891)、[8876](https://github.com/deepspeedai/DeepSpeed/pull/8876)、[8782](https://github.com/deepspeedai/DeepSpeed/pull/8782)分别更早公开，不重定first。实际body/patch核master-only加载、排序前移与第二次row-max shift。8891将FP32 master与Adam历史分开：跳moments仍读master，显式module-only是更弱warm-start；缺必要shard/对齐资格失败拒绝，不能从BF16副本重造额外精度。Ch35原canonical-state论证后已补这一最小区别。

8876的多组gather要在分bucket之前按一致ds_id排序，组内排序不保证组间次序；XCCL实际挂起而NCCL/Gloo未复现不能消除错误issue order。Ch36执行不变量与Ch40ProcessGroup已明确相同顺序/独立communicator责任。8782防mask抑制原最大项后exp全underflow，保持首次FP32 shift再重平移；不由此保证全mask/任意非有限输入正确。作者BF16无offload及指定XPU/CUDA回归不覆盖所有FP16/MoE/NVMe；未本地跑测试。

### [Adapting Causal Encoder–Decoder Models with LoRA](https://www.mindlab.im/updates/adapting-causal-encoder-decoder-models-with-lora)

采用Oct29正文Setup/Tables1–2、placement依赖及直接反侧。Block20虽是首decoder仍写最后一个shared compressed KV segment；只有其K/V与compressor写路径也冻结，decoder-side adapters才保同base/input/producer的global KV共享，128-token局部window仍私有。不是全部cache共享或只要名字叫decoder就可复用。Ch30的LayerLoRA与soft-gate placement之间缺这项生产者约束，已写入两段。

对照是Geometry3K三seed验证（1472训练/224验证，去跨split图重复），4×8 H20、BF16、CP2/EP16、full recompute与CPU optimizer offload、4k、100步；测试/300步/A2UI为单seed扩展。Rank8同样或更好，未证明只适配decoder普遍最优；少半adapter state主要减少host优化状态，不是GPU峰值减半，gradient-energy不等消融重要性。六PR/客户5.96%与production宣传未当实现已验或长期效能证据，未核全代码或复现实验。

### [Triton v3.9.0](https://github.com/triton-lang/triton/releases/tag/v3.9.0)

采用BJT Oct28 release及[10816](https://github.com/triton-lang/triton/pull/10816)受影响lowering。协作payload由多lane访问时，单lane原子acquire/release不自动替全CTA建立相同ordering；release前barrier汇聚此前访问，acquire后barrier约束后续协作，memory scope仍单独声明，multi-CTA另走受支持cluster分支。Ch49已讲TMA/proxy的ready/reuse，但缺这一lane/CTA边界，补一段并保relaxed/显式同步回退。

[11624](https://github.com/triton-lang/triton/pull/11624)另核software E8M0 `0x00=2^-127`、`0xFF=NaN`，不能用zero/inf互换；FP16可能round到0，fast_math NaN假设与native block-scaled MMA路径另有边界。已有Ch49格式/scale/consumer数值身份承载选择，具体byte与后端细节留报告，不写成所有量化都需同一decoder。两PR早于本周release；作者GPU/解释器回归未在本轮运行。

### [Megatron Core v0.20.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.20.0)

采用BJT Oct30 release中[7771](https://github.com/NVIDIA/Megatron-LM/pull/7771)与[6388](https://github.com/NVIDIA/Megatron-LM/pull/6388)的root cause/实际核心patch。HybridEP custom allgather超时后继续读取上一dispatch routing map，会silent corruption；改routing-map gather走NCCL是受版本接口限制的mitigation，不是所有payload迁移、无超时保证或根本库修复。最快step相近的噪声对照不是精确零代价证据。

GTP提前读DDP bucket时，其module prehook可能未运行，需producer发布真实ready callback；recompute在backward内，不能盲目再gather进grad-aliased buffer。Ch36已有当前token/parameter version、tile-ready/expected epoch、Failure终止/重建group及不得消费未完成数据的具体责任，Ch40明确collective同序与stream/buffer依赖，足以承载这两个新反例。实现细节保报告，不重复原则；未运行作者4-rank或256GB300实验。

### [FlashInfer v0.7.3rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.3rc1)

精确published_at `2026-10-30T05:42:23Z`；只将长变更列表作为定位，深入三处具体变化，不称所有生成程序已读。[6443](https://github.com/flashinfer-ai/flashinfer/pull/6443)的FP8 MSA每item复用corr_sig时，producer可领先两phase，使parity等待alias；uniform分支等最终p_full acknowledgement，q1分支拆softmax_done，限制lead而非只加任意barrier。Ch49原phase/reuse未讲这条generation限制，已补一段；作者长压测无hang/bitwise相同不证明任意调度活性。

[6157](https://github.com/flashinfer-ai/flashinfer/pull/6157)针对旧torch NVSHMEM地址复用的undersized handle，按rank一致vote、park/retry/上界处理；其实现明确足够大的旧handle在限定地址/signal前提下仍可用，不能泛化“任意旧handle拒绝”。[5663](https://github.com/flashinfer-ai/flashinfer/pull/5663)核config/pack/runner支持三方，避免scale被静默忽略或autotune按另一模式选plan。Ch36已拆group/registration/lifetime/completion，Ch49既有execution-plan/格式兼容承载这些接口选择。未跑B200/B300或全后端验证，旧PR不冒本周首次。

### [Transformers v5.21 / v5.21.1 / v5.22.0 / v5.22.1](https://github.com/huggingface/transformers/releases/tag/v5.21)

四个event分别Oct27、29、29、30，同family只评分一次，后patch的rope setter与未初始化crop不独增家族。[49710](https://github.com/huggingface/transformers/pull/49710)在torch2.7～2.10 functional all-to-all缺autograd时丢expert/input梯度，换autograd collective并为wait接identity backward；[50031](https://github.com/huggingface/transformers/pull/50031)为冻结FP8 dense/grouped matmul恢复input backward，FP4及batched/deepgemm未支持路径不因此获认证。Ch36的completion/autograd formula与Ch30冻结低位仍需input-gradient实际论证完整承载。

[49840](https://github.com/huggingface/transformers/pull/49840)把indexer position history归indexed layer owner，使reset/crop/reorder与keys同步；batch维是dim1、首次indexed层可非layer0，不给static cache补未实现crop。Ch45逻辑position/physical owner与“压缩、索引、共享同一KVIdentity”已实际约束这类metadata。三源实际核心patch已核，不把不报错/loss finite当梯度正确，未运行作者CPU/GPU回归或认证整版。

### 跨日关系：placement改变共享资格，不等近似复用变精确

本周Daily的KV与adapter状态沿既有owner处理。通常每adapter独立Prefill最容易守身份；Ch45的ForkKV是允许误差的base/residual共享分支，而本周Mind Lab只在生产共享KV的路径冻结后扩大读侧adapter容量。两者条件不同，不能把一个的近似质量直接授给另一个，也不能由global共享省掉私有window。下一重压力是producer/input变化后的失效与真实多租户容量；缺资格时独立cache仍是正确旧方案。

### 跨日关系：从“调用过”走到“这个消费者现在能用”

七份Daily已有的监测送达、Context缓存与Agent effect分责，和本周通信/重算约束是原理复用，不是一条产品谱系。GTP读参数要等真实发布；Triton的协作ordering要与lane/CTA及memory scope匹配；FlashInfer的wait还受phase领先界限制；DeepSpeed则把可恢复master与可重置moments分开。收益来自复用昂贵状态，代价是显式identity、驻留、同步和回归，不能由日志里的完成、同shape或局部bitwise输出统一代签。

## 5. 缺口与下一步

无尚可执行的扫描、筛选、必要审阅、Books或POST待办；R14完整独立DAY已通过，完成保存态由同一reader在唯一REVIEW末节实际核对。以下为本窗终态保留项，不用于正面证据、Books或无遗漏断言，也不授该缺额的正面Coverage/Evidence；每项给出定点重开条件，不是将未读普通工作改名受阻：

- 来源目录：Google Pubs Oct25～31缺可核完整日级切片；Meta同窗Research/Publications不可读/混序。需官方日期列表/合法快照或具名原公告，只恢复相应源/日，不重扫全年。Qwen 2026独立Research切片在Oct30/31尤未闭；旧retrieval/config不替代。Hunyuan Oct27与Oct30缺实际可读中文All当日覆盖，其他日恢复UI不倒填；Seed Oct30 AIinfra total4/list3未曝光身份需官方完整payload或原文一次。原日实际失败/替代与具体停点均保留在七份Daily。
- Ai2 Papers：当前首屏仅year/venue、非可靠日期序，Latest/blog及官方域补检不能证明研究论文目录全覆盖。需要Oct25～31带公开日期的官方相关论文切片或具名原始材料；当前仅这一Coverage资格隔离，不把可读blog或确定候选算受阻。
- [2610.31681v1](https://arxiv.org/html/2610.31681v1)：相同k=5离线pool/Top5定义与Table2随选择器改变冲突，复用DailyOct27已成必要层；需作者明确pool/Topk/valid-oracle或同pool可复算结果。中心争议不用于selector提高coverage的正面采用，不降分删候选。
- [TMA 2610.34907](https://arxiv.org/abs/2610.34907v1)：旧IISWC publisher正文401/Basic，当前技术层不闭合早正文/本窗B200新实测身份；需合法旧body及出版字段或明确新增事件原件。沿DailyOct28隔离，不改成贡献N。
- [CRISP 2610.37442](https://arxiv.org/abs/2610.37442v1)：ACM DOI `10.1145/3795866.3844472`具名Oct26早公开但正文不可读，需对应publisher/作者正文区分本窗实质事件；原未验采用已撤回，沿DailyOct29隔离，不搬新论文日期。
- [37679](https://arxiv.org/abs/2610.37679)、[37685](https://arxiv.org/abs/2610.37685)、[38296](https://arxiv.org/abs/2610.38296)：具名OpenReview早稿/forum/API challenge，需要各自公开publication/revision记录及对应body一次，只恢复该家族身份/日期差额，不扩会议全站。与[CopyLoop 38822](https://arxiv.org/abs/2610.38822)不同：后者Station4仅tick85/Archive无日历，需tick日期对应与早body或本窗实质修订。四项沿DailyOct31保留，不授Books/正面Evidence。

窗外线索不属于本周，也不阻本周处置：Ai2 [2610.02022](https://arxiv.org/abs/2610.02022)的v1已由arXiv DOI registered上界限定窗前公开，Oct27 spotlight/同题摘版本号不构成新事件；旧记录未命中不称已审重复，原研究若需恢复只回真实归属窗。Mistral Oct29当前页linked report至迟BJT Nov02已有正文（[R115原件与独核](../../11/_sources/daily-20261104/REVIEW.md#r115-mistral-large-4-链接报告的有限日期恢复)及[官方immutable PDF](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/eb92e221eb3ca49a6e722f58aebcf10d346be70d/assets/technical_report.pdf)，Nov03元数据修改不是已证实新机制）；不拿后补正文支持Oct29，不按alphaXiv当前Submitted03移归首次。证据已交Nov04协调者去重，此处不再展开或重开已成Daily。

另对DailyOct28留出的[34436v2负结果修订](https://arxiv.org/abs/2610.34436v2)做一次明确gap恢复：官方v2提交Oct29 18:36:41Z即NY14:36EDT，已过Thu14cutoff；[官方公告规则](https://info.arxiv.org/help/availability.html)明确replacements同排期且Fri/Sat不公告，最早arXiv公告为BJT Nov02，足够排除本周，但不等已确认Nov02实际首次或全球首发。版本DataCite Updated仅保原名，不作公开日替身。原日R22/R24已完成的受影响纠错/Books有效层直接复用，不增家族/不重复评分；后续实际事件只交真实窗口定点恢复，不扩本周。

其他Daily既有窗外线索仍保留原真实身份/停点，不随Weekly扩大授权。新原件到达只定点重开受影响项；整体安全终态不等Coverage/Evidence被证明。

## 6. 复核

复核者：`w44_reader`（唯一独立非writer）

结论：通过

[唯一REVIEW](./_sources/REVIEW.md) R1已核七Daily实际窗口和最终FINAL；首批准入、全部新增8family受影响必要层与安全/反证决定点已独核。R8/R9/R10记录五family真实写后，R11记录Prime/Megatron/Transformers三个实际NC；R12/R13核Ai2旧事件、485family归并与34436v2有限排窗，R14通过完整六部分DAY。复用477family的既成Methods/POST未重新遍历，也不将本次reader说成二读全部旧附件。

实际N分层范围：8项中5项完整核心独读（Mistral发布、Sakana API/社媒、EverMind MCP/security），覆盖模型/安全宣传、平台功能、领域应用、协议教程与旧安全综述；GTM仅独读官方title/date，AutoGPT与cross-platform两项未由reader独读核心，依作者具体排除理由保留，不称全量N二审。安全决定点均实际核，未发现需扩查整个N集合的共同误判。来源层独立解析13份release返回边界，另直接看五个低活动机构目录及相关候选/决定域；其余机构沿作者原件/停止记录审查，不称全29源重新抓取。

本作者已分段实际通读整稿并读回窄修，V3、24处README本地引用（全部authored文档31处）、9个Books标题锚点及日期独核链接、8表/8同题同URL、限定working/cached Books diffcheck及untracked新文档直接空白检查通过。完成保存态的实际FINAL由同一reader记录在唯一REVIEW末节，不由本节预签。机器只检可判定一致性，不证明来源召回、机制正确、实验复现或生产安全。未stage、commit、push或修改其他日/State，既有大量dirty/staged/untracked均保护。
