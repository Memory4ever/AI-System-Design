# Weekly Research — 2025-W08

**规范：** V3
**窗口：** 2025-02-16 ～ 2025-02-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T10:08:29+08:00

## 1. 结论

本周值得优先复核的不是大版本清单，而是三条接口边界：训练状态的真实长度、分片布局与 checkpoint 不能只靠 rank 编号推断；推理侧前缀缓存能命中，不代表已有兼容该布局的 kernel 执行路径；协议握手声明 capability，也不等于宿主已经配置处理器或批准操作。

周日 02-23 汇编。复用 [02-17](../../02/17/README.md)、[02-18](../../02/18/README.md)、[02-19](../../02/19/README.md)、[02-20](../../02/20/README.md)、[02-21](../../02/21/README.md)、[02-22](../../02/22/README.md)、[02-23](../../02/23/README.md) 七份已验收 Daily 的实际窗、§2/4/5、原始材料和 Books 决定，不相加其家族数。周级新增及具名差额列 35 个家族：9 项深入、25 项标准、1 项隔离的中心公式争议，未运行制品。[四处 Books 实写](./_sources/EVIDENCE.md#独立写后复核)均通过独立写后。本周验收不等全覆盖；旧稿周一至日窗口、评分和完成声明均未沿用。

## 2. 来源覆盖

[窗口、来源停止范围、旧稿归并及版本时间](./_sources/DISCOVERY.md)；[精确证据、反侧与 Books 建议](./_sources/EVIDENCE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily 的 OpenAI 原件和 §6；SWE-Lancer 用 [02-19](../../02/19/README.md) 与 [02-20](../../02/20/README.md) 两个事件。 | 已检查 | 不重报原版及窗内修订。 |
| SRC-ANTHROPIC | 复用 Daily Research/News、Sitemap 停止位置；Sonnet 3.7 为 02-24。 | 受阻 | 当期部分 Research 日表未恢复，§5。 |
| SRC-GOOGLE-AI | 复用 Daily Blog/Research；旧稿定点补 [SigLIP 2 v1](https://arxiv.org/html/2502.14786v1)。 | 受阻 | 当期论文目录有日切片缺口；暂停边界不变。 |
| SRC-META-AI | 复用 Daily FAIR、具名论文和历史目录停点。 | 受阻 | 不用个别具名命中封闭目录，§5。 |
| SRC-QWEN | 复用博客和作者 v1；[02-21 Qwen2.5-VL 独立技术报告](../../02/21/README.md)。 | 已检查 | 已审技术披露不重复进池。 |
| SRC-DEEPSEEK | 复用 [02-19](../../02/19/README.md) NSA 首发与 [02-20](../../02/20/README.md) V3 v2 累加精度实质修订；02-22 Daily 的 Open-Source Week Day 0 只是预告。 | 受阻 | 02-20 的官方主站历史索引未恢复，见 [02-21 Daily](../../02/21/README.md)。 |
| SRC-MOONSHOT | 复用 [02-22 Daily](../../02/22/README.md#5-缺口与下一步) 的 MoBA/Moonlight 前后边界、Kimi Blog/官方仓。 | 受阻 | 动态 Blog 缺当期可按日列表。 |
| SRC-TENCENT-HUNYUAN | 整源、具名关联和不可隔离项均未访问或查镜像。 | 受阻 | 仅用户解除后定点恢复。 |
| SRC-ZAI | 复用 Daily Research 新旧路由、英文、GLM-4 和日期边界。 | 受阻 | 旧 Research 日表未恢复，§5。 |
| SRC-BYTEDANCE-SEED | 复用 Daily 作者/技术记录与公开目录、排除 AI for Science。 | 已检查 | 以原记录切片为限。 |
| SRC-BAIDU-ERNIE | 复用技术博客、Git 日志、4.5/X1 三月官宣边界。 | 受阻 | 旧 4.0 线的历史博客/研究目录未恢复。 |
| SRC-XIAOMI-MIMO | 复用 Daily 所核本窗口早于 MiMo 品牌首发。 | 不适用 | 本窗口无当时 MiMo 发布源。 |
| SRC-MINIMAX | 复用 Daily 中英 Blog、MiniMax-01 相邻公告。 | 受阻 | 当期技术 Blog 历史索引缺页。 |
| SRC-ARXIV | 复用七个报告的限定主题批次证据；只对 `2040758` 未匹配的具名 ID、原报告 §5 定点补核。 | 受阻 | 日级档案缺口、单篇精确日期以及暂停范围见 §5；不使用 Catchup。 |
| SRC-MISTRAL | [News/Saba](https://mistral.ai/news/mistral-saba/) 的 02-17 区域语种发布。 | 已检查 | 非可归因的配方对照，未准入。 |
| SRC-AI2 | [Research 历史页](https://allenai.org/research?o=81)、[Papers](https://allenai.org/papers?o=111) 与作者项目对照，补 CoSyn。 | 已检查 | 研究页 02-11/25 夹窗，Papers 仅年标，不作目录完备性结论。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) / [Blog](https://bfl.ai/blog) 所见日期 01-16 到 05-29。 | 已检查 | 仅公开目录。 |
| SRC-PHYSICAL-INTELLIGENCE | [所见官方列表](https://www.pi.website/) 02-04 π0 开源到 02-26 Teaching Robots。 | 已检查 | 未见目录内周窗技术稿。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 当期相邻日期项 2024-12-02、2025-09-16。 | 已检查 | 仅限现存列表。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 与官网 2024-09-04 到 2025-07-03 公告边界。 | 已检查 | 未见本窗正文。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom) 的可见公开项。 | 受阻 | 缺可按日期覆盖 02-16～22 的历史目录或有日期正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 机构公开成立为 2026-03-10。 | 不适用 | 晚于窗口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 首端，区分成立与技术发表。 | 已检查 | 不把机构成立当模型、训练机制。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 对 02-06 预告和 02-20 正式制品作同家族差额。 | 已检查 | 不是全链训练性能归因。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 01-30～02-25 夹窗，另查其组织公开入口。 | 已检查 | 不外推为全仓库提交归档。 |
| SRC-RECURSIVE | [Updates](https://www.recursive.com/updates) 所见公开故事首端 2026 年。 | 已检查 | 不宣称公司全部档案不存在。 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 公开目录首端晚于目标期。 | 已检查 | 仅可见现存记录。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 日期首端 04-21 与官方 MAGI-1/MagiAttention 具名仓。 | 已检查 | 仅可见入口、无当期发布证据。 |
| SRC-EVERMIND | [官网](https://evermind.ai/) 的 EverCore 技术入口及可见文章日期。 | 已检查 | 无所见当期技术稿；旧索引未用作无遗漏保证。 |
| SRC-METR | [Research](https://metr.org/) / [Updates](https://metr.org/blog/) 02 月相邻研究、更新入口。 | 已检查 | 已知 kernel 评估窗前，不扩查攻击性实现。 |
| SRC-PYTORCH | [v2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) 到 [v2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) 稳定版边界及 pip 检查。 | 已检查 | 不声称涵盖 daily builds。 |
| SRC-MEGATRON-LM | [0.10 tag 原件](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.10.0/CHANGELOG.md) 与包 0.10.0、0.11.0rc0；区分五月同名 GitHub Release。 | 已检查 | rc0 仅确立特定 wheel 制品。 |
| SRC-DEEPSPEED | [0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4) 发布、同版 tag 与 #6963/#6974。 | 已检查 | 无实机恢复或吞吐测试。 |
| SRC-VERL | v0.2 W07 归属；只核 post1/post2 相邻 tag 和分发。 | 已检查 | 不把配置上界当可运行承诺。 |
| SRC-VLLM | v0.7.3 的时间与 [02-22 Daily](../../02/22/README.md#vllm-v073) 同一事件。 | 已检查 | 不重复评分或列 §3。 |
| SRC-SGLANG | 0.4.3 W07；post1/post2 相邻 diff 和 #3643。 | 已检查 | 只声明指定 backend 路径。 |
| SRC-TRITON-LANGUAGE | 3.2.0 到 3.3.0 官方 Releases/正式分发。 | 已检查 | 无窗内正式事件，不代表无开发提交。 |
| SRC-FLASHINFER | 0.2.1.post2 Release/包、#847/#854/#863/#864。 | 已检查 | 无实机、无通用吞吐。 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases)、CUDA 12 正式包相邻 01-24/03-13。 | 已检查 | 仅所见通道。 |
| SRC-HF-TRANSFORMERS | v4.49.0 official/包，核 #35673 新旧 tag 与模型名单。 | 已检查 | 不重报 Qwen2.5-VL 技报、不测漏洞。 |
| SRC-KSERVE | Releases / 包的 0.15 rc0→rc1 相邻边界。 | 已检查 | 无所见当窗正式 tag/包。 |
| SRC-RAY | 相邻稳定 ray-2.42.1（02-11 UTC）→2.43.0（02-27 UTC）。 | 已检查 | 不以未审 PR 代替发布。 |
| SRC-MCP | Spec 2024-11-05→2025-03-26；SDK 1.3.0 rc1→stable 活动。 | 已检查 | 新候选仅为 Host callback 行为，不重报 W07 lifespan/并发/取消。 |
| SRC-OPENREVIEW | Daily 具名早稿信号；定点查看四个 root，不扫会议名单。 | 受阻 | 回 challenge/早稿公开时间不足，§5。 |
| SRC-JAX | 旧稿触发，0.5.0→0.5.1 相邻官方版本。 | 已检查 | 无当窗稳定版命中。 |
| SRC-TENSORRT-LLM | 旧稿触发；当周 [PyPI dev stub](https://pypi.org/project/tensorrt-llm/0.18.0.dev2025021800/)、[NVIDIA wheel 索引](https://pypi.nvidia.com/tensorrt-llm/) 和后续 v0.18.0。 | 已检查 | 已解读 stub，找不到同期可归属到 wheel 的机制差额，未准入；不由稳定版倒填。 |
| SRC-USENIX | FAST '25 在 02-25 起；公开程序作相邻会期。 | 已检查 | 不据会期推断所有论文首公开。 |
| SRC-LLAMA-CPP | [02-17 Daily](../../02/17/README.md) 已审同家族三事件，含量化/Metal/Vulkan。 | 已检查 | 复用该日 §2/4/6，不重列 §3。 |
| SRC-STANFORD-CRFM | 复用 [02-19 Daily](../../02/19/README.md) 对 KernelBench 同一家族的作者页、CRFM 回顾和较早工件核对。 | 已检查 | 实际触发仅此家族，不扫全机构出版。 |
| 表外：[Accelerate](https://github.com/huggingface/accelerate) | v1.4.0 Release、包及 #3173。 | 已检查 | 不证明任意并行组合。 |
| 表外：[xAI](https://x.ai/news/grok-3) | Grok 3 Beta 当周公告；旧版排名、preview 和配方因果分开。 | 已检查 | 能力披露不足以归因训练/编排实现，不准入。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.4.3.post2](https://github.com/sgl-project/sglang/pull/3643) | 2025-02-18 | paged MLA 将可复用 prefix 布局接进 prefill/verify 执行分支；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) |
| [FlashInfer 0.2.1.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1.post2) | 2025-02-18 | 长度感知计划、partial/LSE 归并及显式 caller output 改变 kernel 契约；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#backend-能力必须贯穿-builddispatch-与-metadata)；本周只留版本实例 |
| [DeepSpeed 0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4) | 2025-02-20 | 局部 padding 属于分片区间；参数放置不再代替 optimizer swap 判定；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#checkpoint-不只是-save_checkpoint-成功) ZeRO-1/2 分片保存，独立 POST 通过 |
| [verl 0.2.0.post1 / post2](https://github.com/verl-project/verl/releases/tag/v0.2.0.post2) | 2025-02-21 | 同家族 02-17 可选化 packing 依赖、02-21 rollout 后端上界收紧，改变默认安装契约；2 + 2 + 1 = 5 | 深入完成 | 仅报告：可复核的版本级 resolver 差额，不重写 W07 的角色分责 |
| [MCP Python SDK 1.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.3.0) | 2025-02-21 | stable 新增 Host 回调可配置路径；默认拒绝仍可宣告 capability；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md#samplingelicitation-与递归能力) 确版部署反例，独立 POST 通过 |
| [Megatron Core 0.10.0](https://pypi.org/project/megatron-core/0.10.0/) | 2025-02-18 | 同一物理 rank 用不同 dense/expert 逻辑布局；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md) 两个 decoder rank generator，独立 POST 通过 |
| [Transformers v4.49.0](https://github.com/huggingface/transformers/releases/tag/v4.49.0) | 2025-02-17 | 生成输出的旧 cache 兼容从启发式默认收敛到显式 opt-in；2 + 2 + 1 = 5 | 深入完成 | 仅报告：具体版本/消费者迁移，不是新缓存机制 |
| [Accelerate v1.4.0](https://github.com/huggingface/accelerate/releases/tag/v1.4.0) | 2025-02-18 | TP ranks 同样本的要求落到 dataloader 的逻辑索引；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#global-batch-与-pipeline-schedule-必须一致) 的样本/物理 rank 分责 |
| [SigLIP 2](https://arxiv.org/html/2502.14786v1) | 2025-02-21 | 多训练消费者分责，NaFlex 的分辨率/宽高比不等一律升质；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前用作表征目标和预算的多因素对照，不把合成配方增益写为机制定律 |
| [CoSyn](https://arxiv.org/html/2502.14846v1) | 2025-02-21 | 同一生成程序派生渲染和说明，合成问答与真实分布仍分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可执行数据来源的本地对照，不修改长期 owner |
| [Mixture-of-Memories](https://arxiv.org/html/2502.13685v1) | 2025-02-20 | 条件路由控制持久 recurrent state 的更新和读取，区别于 FFN MoE；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测变体不能替写序列状态长期取舍 |
| [CLIPPER](https://arxiv.org/html/2502.14854v1) | 2025-02-21 | 长书先按章/全局变换成生成视图，不改变验证的原文责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告：六本书上的监督构造，不推广到在线压缩或事实核查 |
| [SYNTHETIC-1 实际制品发布](https://www.primeintellect.ai/blog/synthetic-1-release) | 2025-02-20 | 原始 attempts、可验标签、SFT 和同题偏好分开交付；2 + 2 + 1 = 5 | 标准完成 | 仅报告：制品分层与预算偏差，不从不配平比较改训练定律 |
| [Intuitive Physics from Natural Videos](https://arxiv.org/html/2502.11831v1) | 2025-02-18 | 潜表示预测通过配对反事实读出测表征，和像素预测、文字 QA 不是同一消费者；2 + 2 + 2 = 6 | 标准完成 | 仅报告：探针支持部分性质，不是现实模拟或安全结论 |
| [Embedding Space Capacity](https://arxiv.org/html/2502.13063v1) | 2025-02-19 | 用逐输入优化找到容量上界式对照，区分可找到向量与在线编码器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：优化探针不是可部署压缩器或信息论上界证明 |
| [Small Model Learnability Gap](https://arxiv.org/html/2502.12143v1) | 2025-02-18 | 长链/强教师并不总是更适合小学生，专用预训练与混合教师能改变反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界学生和教师配置，不改变蒸馏总原则 |
| [Soundwave](https://arxiv.org/html/2502.12900v1) | 2025-02-19 | 把不动 LLM 的声文对齐与缩短声学序列分阶段验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的 CTC 对齐资格与声学读出取舍 |
| [Decomposed Reward Models](https://arxiv.org/html/2502.13131v1) | 2025-02-19 | 共享 encoder 上分解成对偏好差向量，再以目标样本拟合偏好投影；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限统计分解不认证独立人类价值维度 |
| [AdaptiveStep](https://arxiv.org/html/2502.13943v1) | 2025-02-20 | 低置信边界改变 PRM 标注/消费位置，不把断句当过程真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：校准和成本范围不足以改通用过程监督合同 |
| [video-SALMONN-o1](https://arxiv.org/html/2502.11775v1) | 2025-02-18 | 模态敏感步骤触发同前缀比较，把终局校验回分到候选前缀；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 的后续 solver、prefix 与 verifier 分责 |
| [Atom of Thoughts](https://arxiv.org/html/2502.12018v1) | 2025-02-18 | 以临时依赖图构造新的问题状态，不必把旧草稿全交后续 solver；2 + 2 + 2 = 6 | 标准完成 | 仅报告：等价性未经认证，不将状态压缩提升为定理 |
| [Temporal Heads](https://arxiv.org/html/2502.14258v1) | 2025-02-21 | 改条件/针对性消融区分部分年份事实 recall 与时不变 QA；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件性功能信号，不编写通用头定位或知识写入方法 |
| [Model-guidance](https://arxiv.org/html/2502.12154v1) | 2025-02-18 | arXiv v1：把条件/空条件估计差放进训练目标，省一路部署求值但不省训练；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) 的训练/采样边界，独立 POST 通过 |
| [HumanUP](https://arxiv.org/html/2502.12152v1) | 2025-02-18 | 接触类技能的探索与达到真机执行约束分阶段，而非从同硬约束开始搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实机证明受姿态、平台和地形限制 |
| [RAD](https://arxiv.org/html/2502.13144v1) | 2025-02-19 | 从同一重建场景对比开环模仿和有反馈策略，明确仿真只支持闭环逻辑检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不确立真实道路安全或泛化 |
| [SoFar](https://arxiv.org/html/2502.13143v1) | 2025-02-19 | 语义方向的向量读出与点云坐标、实际动作条件分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把语言描述升级为可执行姿态保证 |
| [YOLOv12](https://arxiv.org/html/2502.12524v1) | 2025-02-19 | area attention 限定空间交互并在无 FlashAttention 时独立看延迟；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定检测工作负载，不延伸到语言或通用最佳布局 |
| [RealSyn](https://arxiv.org/html/2502.12513v1) | 2025-02-19 | 将文档找回的自然文本与生成细粒度描述并列用于视觉表示训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据来源/目标对照，不将检索或 teacher 生成当标注真值 |
| [Dynamic Concepts Personalization](https://arxiv.org/html/2502.14844v1) | 2025-02-21 | 先用无序帧拟合外观，再冻结其基并训练运动残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：从单视频编辑不能推出真实因素已解耦 |
| [PAFT](https://arxiv.org/html/2502.12859v1) | 2025-02-19 | 同任务的训练表述从固定 prompt 改成重采样，在留出的表述集合看分布而非最佳提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能把模板鲁棒性当域外迁移或普适提速 |
| [SongGen](https://arxiv.org/html/2502.13128v1) | 2025-02-19 | 同一自回归框架可输出单混轨或双轨；双轨 token 人口与帧时钟不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界音频片段的序列化比较，不展开声音模仿应用 |
| [Diffusion-Sharpening](https://arxiv.org/html/2502.12146v1) | 2025-02-18 | 训练期挑选和使用轨迹，部署期不重复候选搜索；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不采用全费优势或统一目标等价性 |
| [HermesFlow](https://arxiv.org/html/2502.12148v1) | 2025-02-18 | 同源图文构建两个偏好任务；印刷乘积与作者确版代码目标不等价；2 + 2 + 2 = 6 | 争议 | 暂缓：缺 Eq. 6、确版代码与 Table 5 的实验绑定，不采用配方或结论 |
| [Logic-RL](https://arxiv.org/html/2502.14768v1) | 2025-02-21 | 有可核结果的受限任务对照训练人口、格式与可核结果，不能把外域榜当新增算法证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限题域，不声称数学泛化由新 RL 机制导致 |
| [SuperGPQA](https://arxiv.org/html/2502.14739v1) | 2025-02-20 | 数据制品 02-20、论文后到；专家取源与复审对照揭示难度切片的人口偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：题库分布和基线受筛选器影响，不把分数当通用能力系数 |

## 4. 证据与知识整合

### [SGLang 0.4.3.post2](https://github.com/sgl-project/sglang/pull/3643)

准确变更是可走 paged MLA prefill/verify，不是首次 MLA decode 或“prefix cache 一般加速”。`enable_flashinfer_mla && !disable_radix_cache` 时，`qo_indptr`、`kv_indptr`、`kv_indices`、逐项 KV 长度进入 MLA plan；关闭 radix 或未开 MLA 的分支不作同推。Ch51 已明确复用身份与物理表示分责。对照 [02-22 Daily 的 MHA2MLA 和 LServe](../../02/22/README.md)：权重/cache 形状转换、索引解释、scheduler 驱动是不同层，不合并最快数字。

### [FlashInfer 0.2.1.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1.post2)

#863 的长度元数据影响 KV 工作分割，FP32 intermediates 再按 LSE merge，付出 workspace/额外归并；#847 仅带指定字段的 decode offset，#854 caller `out` 仍匹配形状/dtype/device，`return_lse=True` 校验 FP32 LSE。#808 已被 #864 回退，未作为生效优化。Ch49 已分开执行计划、实际布局和 metadata 传递；未测 alias、图捕获和端到端容量，不补写该版兼容或吞吐结论。

### [DeepSpeed 0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4)

真实长度 5、四片各宽 2 的算例已有两片包含 padding，最后一片才截尾会写出错误的 lean 片。#6974 的本地量既被 optimizer state 去 padding 消费，又入 checkpoint 元数据。#6963 是独立问题：NVMe 参数驻留不等优化器交换，保存只在 `swap_optimizer` 下走对应 swap 状态。Ch41 现有例子重点是 ZeRO-3 取参；写入建议仅补 ZeRO-1/2 真实分片区间和旧制品边界，Ch35 持有恢复/提交不变量。

### [verl 0.2.0.post1 / post2](https://github.com/verl-project/verl/releases/tag/v0.2.0.post2)

v0.2 GitHub Release BJT 02-15 23:18:59，跨午夜的 PyPI 上传不立新机制；[W07 原证](../2025-W07/_sources/EVIDENCE.md)。post1 将 Liger 移出默认依赖、修示例路径；post2 对 pip 的真实差额是 `vllm<=0.6.3`，不是“默认支持 vLLM 0.7+”或“固定等于 0.6.3”。安装变量、运行验证和理论后训练数据流独立，不改 Books 的角色预算章节。

### [MCP Python SDK 1.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.3.0)

对 rc1 精确限定为新增 #218 的客户端 sampling/roots 回调与支持/拒绝测试。stable 初始化在无显式 callback 时仍宣告对应能力，但默认 handler 拒绝；显式 callback 启用的调用路径也不能跳过宿主政策。不是 spec 升级，不报告 W07 的 async 生命周期、并发或取消为新事件。Ch83 的现有宿主授权观点正确，逐字建议补的是“默认也宣告、请求时拒绝”这项可验证的部署反例。

### [Megatron Core 0.10.0](https://pypi.org/project/megatron-core/0.10.0/)

冻结 0.9/0.10 源码对照从同一 rank generator 成员规则转到 dense/expert 两套、允许 expert TP 与 dense TP 不同，仍强制专家布局整除与 PP groups 对齐。0.10 首个正式包当周可用，GitHub 同名 Release 后建；rc0 不凭一只 wheel 补作机制事件。Ch40 只提醒布局不是唯一，建议补一个支撑“相同物理 rank 不等相同通信身份”的具体分组样例。

### [Transformers v4.49.0](https://github.com/huggingface/transformers/releases/tag/v4.49.0)

两版支持路径都可能将 legacy tuple 输入转 Cache。旧版对库创建的默认 cache 有额外的兼容判定；新版只有显式设置 `return_legacy_cache=True` 且对象可转时才回 tuple。此变化对封装 `generate()` 的结果消费者实际可见；不要把 ARIA 型号的另外一条长度修正和新模型清单当同一论证。现行缓存生命周期和身份原则不从这一迁移细节改变。

### [Accelerate v1.4.0](https://github.com/huggingface/accelerate/releases/tag/v1.4.0)

patch 把 `process_index` / TP size 映到逻辑 sample rank，单机 ×2 路径有作者测试。共享一个批次不是两份新样本；与 [Ch40 实际 batch 计数](../../../../books/part-04-training-system/40-megatron.md#global-batch-与-pipeline-schedule-必须一致) 一致，不另写并行理论，也不把新的可选 FP8 后端当吞吐证据。

### [SigLIP 2](https://arxiv.org/html/2502.14786v1)

v1 §2.2–2.5、§3、Fig.3、Tables 5/7：图文/decoder 训练不等局部蒸馏，以进度 80% 为开关在增强视图另施 EMA 与 mask 目标；NaFlex 接受可变长宽、输出带位置和 padding mask。自然图 B 版、训练长之外及 LocCa 定位对照限制外推。仅保训练目标与特定消费者不同，未逐项归因到 80% 切换、长宽比或训练数据。

### [CoSyn](https://arxiv.org/html/2502.14846v1)

v1 §3–6 / A.2、ChartQA 人标与模板切片、pointing 的合成/真人/混合比较支持“渲染数据的来源可以程序化追溯”，但语言模型生成的答案仍需独立验。作者选择同一 backbone 下的训练数据组合，人工样本和模板范围没有被清除；不外推出真实文档/截屏上的稳定正确性。该例对现有表征与 data provenance 是受限替代，不要求改章。

### [Mixture-of-Memories](https://arxiv.org/html/2502.13685v1)

v1 §3–4：未激活的 recurrent state 原样保留，shared state 始终更新，混合和加宽单个状态都要计入比较；有共享与无共享受测对照。预期代价是多状态驻留、路由与组合，稀疏激活不能批准状态恒免费或“从未遗忘”。仅留架构替代的受测边界。

### [CLIPPER](https://arxiv.org/html/2502.14854v1)

v1 §2–4：一组六本书的小对照给出了模板性错误减少的证据，章提纲/总摘要负责生成训练数据而非在线事实来源；原书保留并在下游使用。原文分开的人工核验子样本、估算单价、SFT 与叙事 QA 各自核算，不把较便宜造数据外推成更强真实检索或更低终端延迟。

### [SYNTHETIC-1 实际制品发布](https://www.primeintellect.ai/blog/synthetic-1-release)

原始约 2M attempts、约 900K SFT、约 11K preference 对比 02-06 设计有可用新制品；作者的实际训练例约 800K。预算截断改变人口，验证语义不是跨任务同一真值，Python 切片有反侧；合成、拒绝、后处理及训练都须计费。只用数据来源和评估可比性的结论，不推广到新增训练算法、任意语域或算力效率。

### [Intuitive Physics from Natural Videos](https://arxiv.org/html/2502.11831v1)

v1 Fig.1、像素对照、固定上下文 Fig.S3、InfLevel 局限：同任务的可行/不可行视频配对，V-JEPA 在学习到的空间算遮挡片段预测误差，再和随机模型、VideoMAEv2、文字答题对照。对象持续存在的切片强于一些速度敏感的交互，固定上下文会退化，部分样本还存在视觉难度不对称。只改变评价分责：潜空间的惊讶程度、语言答案和安全控制不能互代。不把训练一周的独特素材当训练墙钟或完整算力。

### [Embedding Space Capacity](https://arxiv.org/html/2502.13063v1)

v1 Fig.1、token/information gain、自然/未见/随机文本及解码阈值：冻结解码器而为每段文本单独拟合 memory，量化给定模型的先验与附加向量能降低多少交叉熵；8B 上 1,568 token 是指定文本、99% token-level 准确率和搜索网格内读数，非零错误不叫逐位无损。每段优化/前后向、精度、完整解码都付费，不能把“存在一个可解码向量”写成编码器速度、KV 替代或信息容量常数。

### [Small Model Learnability Gap](https://arxiv.org/html/2502.12143v1)

v1 Figs.2–3、Tables 1–3：长/短 CoT 中连 teacher checkpoint 也改变，因而不是纯长度消融；同样本量的两个 3B 学生混合配置在多数格受益，不证明等 token/FLOP、全域最优或普适 3B 台阶。专门数学学生的差距更小，强教师不应成为默认唯一来源；保留较短教师、固定学生与预算的回归。v2 的 02-22 是投入字段，实际公告在下周，未以 v2 改本周证据。

### [Soundwave](https://arxiv.org/html/2502.12900v1)

v1 Fig.2、§5.4、Tables 2–3/8：先在无语言主干求值时用 ASR/CTC 对齐适配器，再学缩短帧序列，最后以任务混合给语言消费者接入。比较 tokenizer/adapter 需分声学信息、token 减量、TTFT 和下游质量，原文的比较路径不是同全部预训练预算的实验。Ch23 已解释不必知道每帧标注的 CTC、读出分责及未编码的韵律/音色，不以这一分支把声文序列等价化。

### [Decomposed Reward Models](https://arxiv.org/html/2502.13131v1)

v1 §3–4、Tables 1–3：从选中与拒绝回答的 embedding 差矩阵取 PCA 方向，以同 encoder 和少量带偏好判断的例子拟合组合。单头、共享底座多头、随机多头是对照；多头可选择配置和报告逐属性最佳不能当一个冻结 head 同时达到的性能。数学正交不保证属性语义独立、不免适配样本和对照成本；这里只用“可以构建候选方向再校准”的局部结论。

### [AdaptiveStep](https://arxiv.org/html/2502.13943v1)

v1 Fig.2–3、Tables 1–4：置信阈值先指定分段位置；prefix 的标签另由 rollout 与终值核验给出。比较了随机、低置信和换行评级位置以及同域、跨模型，评级位置并不一定是人类推理步骤或错误原因。贪心/Best-of-N/逐 token 调 PRM 成本口径不统一，不直接采用文中的全链效率说法；保留独立标签质量和总预算的必要性。

### [video-SALMONN-o1](https://arxiv.org/html/2502.11775v1)

v1 Fig.3、Tables 2–4：只在模态输入变化下有反应的一部分步骤构造同前缀替代，结局由条件 rollout 的最终回答与参考判定，标签仍依赖生成器及裁判。pDPO 与 SFT、整路径 pDPO 分线比较；Major@20/RM@20 另付在线候选成本，不等一次部署开销。Ch31 已要求前缀效用对指定后续 solver 与 verifier 成立；不把局部过程偏好当逐步真值或视听因果认证。

### [Atom of Thoughts](https://arxiv.org/html/2502.12018v1)

v1 §3/Alg.1、Table 1/Figs.3–4：临时 DAG 指示子问题依赖，合并已求前提后输出一份缩约问题，后续可以停止或接原 solver。固定深度与多次运行挑选不应混在同一费用；中间问题的逻辑等价在一般任务没有外部证明，漏掉关键依赖会丢原题约束。更短文本不是成功提交信号，保原题和独立核验。

### [Temporal Heads](https://arxiv.org/html/2502.14258v1)

v1 §3–5/Tables 1–2：年份可用数值和文字重述，有限受试模型以 circuit 筛选、针对性干预和时不变/通用 QA 对照描述部分 recall 分责。不同 checkpoint 的位置不同且有 backup heads；统计变化不证明唯一知识位置、跨数据普适、任意编辑安全或真正改变事实。不转成工程操作教程。

### [Model-guidance](https://arxiv.org/html/2502.12154v1)

[作者 Models 1.0 公告](https://github.com/tzco/Diffusion-wo-CFG/releases/tag/1.0) 在北京时间 02-17；本表事件是 02-18 的 arXiv v1（[版本时间证据](./_sources/EVIDENCE.md#model-guidance-归属与公式边界)），同家族不加计。§3.2 Eq. 18 用停止梯度的 EMA 模型估计条件/空条件差，Alg. 1 和 flow Eq. 20 不明确使用 EMA。§3.3 的 scale-aware 是可选训练分支，允许在推理时改强度，不把 MG 概括为固定强度；沿用现有 checkpoint 时仍要计训练替换成本。§4 DiT/SiT、ImageNet 256 对照的单路是每个去噪时刻的调用差，不是全流程两倍或消除条件控制。窄边界已写入 Ch24 CFG 段后，并通过独立写后。

### [HumanUP](https://arxiv.org/html/2502.12152v1)

v1 方法、Fig.3 与 Limitations：第一阶段为复杂接触找到起身策略，第二阶段才让采样、动作平滑与真机约束共同收紧。G1 在作者验证的两类初始姿态及六类地形上的测试支撑这一训练分工，不等任意摔倒姿态、障碍、人机接触或运行许可。接触仿真、迁移和真实回归另计。

### [RAD](https://arxiv.org/html/2502.13144v1)

v1 Tables 2–4：3DGS 重建给学习策略一个能根据行为变化重观测的环境，IL 留作约束，作者分开比较 reward、辅助目标与闭环行为。场景能重渲染不承诺所有反事实、物理交互或行为参与者可信，曲线/碰撞在特定仿真边界内，真实验证与部署硬条件另做。无安全承诺。

### [SoFar](https://arxiv.org/html/2502.13143v1)

v1 PointSO、Open6DOR/SIMPLER 和真机图：无固定物体模板仍需 RGB-D 点云的世界坐标和投影才能让语言方向被读取；这是一种语义可询问的轴，不是全姿态约束。融合方式对照、模拟定量与真机演示分开记；感知/碰撞校验及看不准时的拒绝仍由实际控制闭环承担。

### [YOLOv12](https://arxiv.org/html/2502.12524v1)

v1 Tables 1–5：area attention 用空间划分换全域关系的可见性，R-ELAN 单独消融；Table 3 无 FlashAttention 的比较助分辨架构与库 kernel，Tables 1/4 又是指定 640²、设备和精度下的结果。不相加独立消融或迁移到所有输入形状、检测器、吞吐和服务时延。

### [RealSyn](https://arxiv.org/html/2502.12513v1)

v1 训练数据管道与 Table 6 对照真实文档检索文字和图像条件合成描述，15M 部分受试对照分开背景语义与粒度；线性 probe、zero-shot 和 retrieval 是不同消费者。两侧都会继承弱相关描述或生成错误；不能仅从等样本数量推出相同文本 token 或训练预算。单个数据机制确立局部取舍，不认证标注质量或覆写数据 provenance。

### [Dynamic Concepts Personalization](https://arxiv.org/html/2502.14844v1)

v1 Table 1、Fig.7 与 limitations：无序帧拟外观，连续帧上再拟运动系数，冻结第一阶段基不等生成时完全不互相影响；消融验证的是指定换物/背景等小域编辑。训练/正则、视频生成和评价都付费，不能把可组合演示当解耦证明或跨时长部署能力。

### [PAFT](https://arxiv.org/html/2502.12859v1)

v1 §5 / Tables 1–3：Llama3-8B 的 LoRA 实验按留出 prompt 比较均值、方差与通过阈值的比例；训前生成提示的覆盖和采样方向仍会影响结果。推理时估算减少挑选 prompt 的支出与同一个请求的模型 forward 不是一个吞吐口径。保留固定高质量模板基线和按任务/表述分层的评价，不把随机改写当语义恒等。

### [SongGen](https://arxiv.org/html/2502.13128v1)

v1 §3.2/Fig.3 与 Tables 1/3：混轨可在训练端附人声预测，双轨可在 codebook 维并接，或在时间轴把同帧的两轨错开。选法改变每步可见性与后期可编辑性；同一框架不等两种输出有相同条件分布或总 latency。训练消融以混轨居多，片段/codec 上限阻止外推整曲生产。不采用声音模仿应用细节。

### [Diffusion-Sharpening](https://arxiv.org/html/2502.12146v1)

v1 轨迹奖励段、SFT/RLHF 两路径和 Fig.6：选择高评价轨迹后可监督微调，或在线生成正负对再用偏好更新，这不是“原模型以同样成本多搜索”；候选制备、扰动与奖励求值从部署挪到训练。作者以最初 1,000 步 SDXL log 等做受限对照；不由早期代理奖励推出同质量全流程较省、精确路径积分性质或部署无需任何控制。

### [HermesFlow](https://arxiv.org/html/2502.12148v1)

v1 §4.1–4.2/Fig. 3 的同源数据配对可单独审视；Eq. 6 写 `-log σ(ΔUnd × ΔGen)`，两项均为负时乘积仍为正，不保证两侧偏好同向改善。作者原仓 [6e0576b6 L540–558](https://github.com/Gen-Verse/HermesFlow/blob/6e0576b615515c70a2efa9da5e1c81903b9ddbfe/training/train_pairdpo.py#L540-L558) 对两路 margin 分别做 `-log σ`，再按两个配置系数求和并反传；02-11 初提交同路径一致。冻结版本的时间只证版本身份，不证明公开日；源码和印刷式不同，不证明 Table 5 当时运行哪一个目标。未运行代码，不把 v1 表中结果归因于乘积或代码加权和，不进入 Books。

### [Logic-RL](https://arxiv.org/html/2502.14768v1)

v1 题目构造、reward 说明和 Tables 2–3：可调难度的逻辑训练与若干难度的独立测试分开，输出格式信号不等最终答案正确。文中的超训练难度结果只支持该受控任务；外域数学和输出的自检样例不证明同题跨学科、任何模型的策略效果，也不只归因给一个 reward 开关。不提出替换通用后训练的方法。

### [SuperGPQA](https://arxiv.org/html/2502.14739v1)

首个[数据文件提交](https://huggingface.co/datasets/m-a-p/SuperGPQA/commit/05eef0be7d48bb605979bc70f9b95b1a9d417073) 为 02-20 08:26:19Z，论文在北京时间 02-21 公告，记一族。v1 标注分工和 Tables 1/5：数据源由专家收口、候选另由 LLM 筛查和专家复审，不同模型在难度层的排序仍可变化。学科分布偏 STEM，干扰项数量和筛查模型会改变题目人口，不从分数变动单独推断知识量或开放域推理提升。只保评测数据责任，不使用专业题目内容。

## 5. 缺口与下一步

**已关闭的可执行工作。** 全部候选、重要纠错和排除、来源范围及[四处 Books 实写](./_sources/EVIDENCE.md#独立写后复核)均已复核。Ch41 的 W04 段、既有 Daily 候选日期及他改未动。

**本窗终态保留项。** 以下外部缺口不用于正面证据，不进入 Books，不支撑无遗漏断言，按指定原件定点重开。[02-18 的 Model Folding](../../02/18/README.md#5-缺口与下一步)、[02-19 的 J4xLuCt2kg](../../02/19/README.md#5-缺口与下一步)、[02-21 的 MMTEB/MLGym 时间保留](../../02/21/README.md#5-缺口与下一步)、[02-22 的 KadOFOsUpQ](../../02/22/README.md#5-缺口与下一步) 以及 [02-23 的 RWKV-7 上海会议](../../02/23/README.md#5-缺口与下一步)，分别只接受有可读公开版本/版本日的同核心早稿、可验证公共 PR 记录、同时代公开讲话或首发材料。当前登录挑战、索引或较晚会议材料不作日期证据，未绕过；现有已审 MLGym 论文仍按原日报有效。仅按各身份和真实归属日期重开。

- [Revisiting the Test-Time Scaling](https://arxiv.org/html/2502.12215v1) 缺可裁决的 02-18 或 02-19 精确公开公告；两份定位到的官方批次 replay 超时，作者版本页只给提交日。接受具名公告条目或当时作者公开原件，仅重开该文，不以日期近似改日报。细节见[差额表](./_sources/DISCOVERY.md#旧稿余项与处置)。
- [HermesFlow v1 §4.2 Eq. 6 / Table 5](https://arxiv.org/html/2502.12148v1)：冻结代码已经定位，缺的是将 `6e0576b6` 所示目标与当时 Table 5 运行、论文公式绑定的作者实验日志、对应 config 或勘误。只在取得这类桥接材料时重开 §4 本项，不再请求定位实现，不作为 Books 或正面证据。

**目录/暂停。** Anthropic、Google、Meta、DeepSeek、Kimi、Z.ai、ERNIE、MiniMax 由 §2 的日级证据给出实际切片与停止范围；Reflection AI 当前索引也未补齐本窗。所缺是指定期间的日期有界原域目录／历史快照，或可判定同一事件的作者当期原件，不以空检索结论或单篇命中覆盖整周。腾讯混元、明确关联/不可分对象、指定单项暂停仅随用户恢复授权重开；未用它们支撑候选、Books、保证或无遗漏声明。

## 6. 复核

主执行者已独立校准首批准入：直接回读 MCP stable `session.py` L27–97、L311–317（宣告、默认拒绝与实际 callback；rc1 共享变更不重收），DeepSpeed `stage_1_and_2.py` L378–390、L2111–2140、L2172–2178（跨 rank padding 与保存消费），FlashInfer #863（partial LSE 和 merge）与 SGLang #3643（MLA + radix gate）。旧 RoPE 路径、回退 PR、后端条件及 timing 不上升为 SLO。首批排除校准：vLLM 0.7.3 已在 Daily，Grok 3 预告不采机制，AI for Science 暂缓。该校准不覆盖后加候选、全表来源、Books 写后或最终验收。

复核者：主协调（非 W08 作者、非四处 Books 正文写入者）

结论：通过

核 7/7 份 Daily 路径、日期、前日窗与独立签收；确认实际周源入口及有界缺口。逐条核 §3 的 35 项身份、真实贡献和 Books 处置，复算候选 arXiv v1 的公告范围及制品时钟。回读训练分片、MLA 完成条件、SDK 兼容、剪枝及评测各必要边界；特查 1.0 制品与 Model-guidance 论文不重复评分、SuperGPQA 数据与论文两时钟，以及 HermesFlow 冻结代码和 v1 Eq. 6 不等价。后者不归因 Table 5、不进 Books。代表排除包括窗外 Sonnet 3.7、已审 vLLM 0.7.3、Grok/Saba 披露无可归因训练机制和 Test-Time Scaling 日期不闭。实际四处 [Books 独立写后](./_sources/EVIDENCE.md#独立写后复核)通过。V3 结构检查不代语义复核；未运行项目、模型或 GPU 实验。
