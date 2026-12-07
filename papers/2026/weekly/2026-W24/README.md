# Weekly Research — 2026-W24

**规范：** V3
**窗口：** 2026-06-07 ～ 2026-06-13
**窗口说明：** 按 2026-11-22 周报恢复授权，新增仅取北京时间七个自然日。[冻结旧档](./_sources/RESEARCH.md#旧-iso-周报原件)保持原 ISO 窗 06-08～06-14、38 行候选原归属及原评分；本报告不继承旧 Gate。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:05:13+08:00

## 1. 结论

MoE 运行时可以让每步专家路由改变而不重建通信资源，但前提是布局、容量和缓冲所有权都已确立。NCCL EP v0.1.0 把可能分配或让整个组参与的初始化，与消费本步 top-k 的路由更新分开；后者仍是 collective。这个边界已进入 Ch36，不能据此承诺任意执行图可重放。

本轮新增 **6 个唯一周级家族**，均已完成相应的作者证据审阅：NCCL EP 整合并由非写入者读回，其余 5 项不改书。FlashInfer 的两项纠错分别验证缓存键和线程可见性；SGLang 的树状草稿兼容变化是版本事实，不是跨后端保证。Ai2 的逐题评估和 Mind Lab 的逐轮 LoRA 路由提供受限实例，不把平台功能或组合评估升格为单机制收益。七份 Daily 的候选不相加，旧 38 行保持原档；只用本轮实际来源切片和具名证据判断，不宣称全网无遗漏。

## 2. 来源覆盖

[七个日窗](./_sources/RESEARCH.md#七个日窗)链接到实际日报及各日已验限制。新增入口的邻段、精确发行时间和排除见[来源记录](./_sources/RESEARCH.md#周频入口与精确事件)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日 Research/news RSS 与具名结果；如 06-09 生产案例、06-12 教育用例按原处置 | 已检查 | 只限各日实际公开片段 |
| SRC-ANTHROPIC | 复用 Research 当前/历史邻段和 06-09 Fable/Mythos 具名公开与后更新的区分 | 受阻 | 要限定历史卡状态仍需精确日期快照；本周不打开双用途/攻防附件 |
| SRC-GOOGLE-AI | 复用 DeepMind/Research Blog 邻段与 DiffusionGemma 具名研究 | 受阻 | Google Publications 无完整目标日切片；Blog 不代 Publications |
| SRC-META-AI | 复用各日报已见 Research/Publication/官方补检 | 受阻 | 缺各目标日可复查历史日级目录 |
| SRC-QWEN | 复用 Qwen 中英 retrieval 各 40 项及目标日前后目录 | 已检查 | 限实际恢复目录，不把动态内容等于全部历史 |
| SRC-DEEPSEEK | 复用官方 Research/News/update 邻段 | 已检查 | 未遍普通提交 |
| SRC-MOONSHOT | 复用平台 Blog 已见段及 Kimi Code 0.12/0.14 具名处置 | 受阻 | Platform Blog 的 2026 当期历史段并未逐日恢复 |
| SRC-TENCENT-HUNYUAN | 只复用各日报已有中文 All 列表记录及有效具名判断 | 受阻 | 此轮全源按原访问停止，不新请求或替代 |
| SRC-ZAI | 复用官方 Research 05-20 → 06-16 邻段 | 已检查 | 只限可见目录和具名原件 |
| SRC-BYTEDANCE-SEED | 复用 Papers p1 05-29/06-04 → 06-19、各日报已见研究路由 | 受阻 | 部分 Blog 历史 dated 目录不由 Papers 页代证，科学应用暂缓 |
| SRC-BAIDU-ERNIE | 复用技术博客首段，05-09 早于周窗 | 已检查 | 限实际可见技术目录 |
| SRC-XIAOMI-MIMO | 复用 06-08 UltraSpeed／06-10 long-horizon 及双语页面原字段 | 受阻 | 仍保各日报具名时钟或历史 Blog 限制；不重查已解决的自然日 |
| SRC-MINIMAX | 复用中英文 Blog 06-09 MaxProof、ArXiv MSA 及已见 AgentTech 切片 | 已检查 | AgentTech 可见新切片不代当期历史；不重算 MSA 在不同精确版本的结果 |
| SRC-ARXIV | 复用各日有界主题/公告与同 DOI 联合界；仅定点核旧 survey 和 FastContext 状态 | 受阻 | 历史公告、具名日期和中心命题限制原地保留，不授整类召回 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 06-23 OCR 4 → 05-28 产品/峰会；止目标邻段 | 已检查 | 限当前公开有日期卡 |
| SRC-AI2 | [Papers](https://allenai.org/papers)精选和 [Latest offset18](https://allenai.org/research?o=18) 06-17 → 06-12 olmo-eval → 05-19 | 受阻 | 具名原稿已审；Latest 有日期不替精选 Papers 的当期完整切片 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22 → 03-03；Blog 06-17 案例 → 06-04 发布卡即停 | 已检查 | 限公开 Research/Blog 卡片 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用明确停止，未新检查或绕行 | 受阻 | 等可合法使用的同窗官方材料或访问明确恢复 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R → 06-03 功能分类 → 04-14 Spark | 已检查 | 限实际带日期卡 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 合作 → 2025-07-03，读可见目录 | 已检查 | 不推断内部研究 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 2026-10-05 → 2025-08-09 间无本窗列项 | 受阻 | Blog 不替已停止 Newsroom |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见列表止 03-10 launch | 已检查 | 不推断未公开原件 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-10 → 05-11；官方 News 06-30 → 05-19 | 已检查 | 限现有按日期列项 |
| SRC-PRIME-INTELLECT | Blog 06-22 算法层 → RL at 1T 目录字段冲突 → 06-04；核正文和 v0.6.0 | 受阻 | 06-22 正文与 06-23 release 均窗外；缺能核定旧目录 06-10 的同核心当期正文 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-15 Marlin → 06-05 RSI Lab | 已检查 | 产品样例的生成日期不证当周首发；不扩组织 PR |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 06-11 卡 → 05-13 公司新闻；精确稿及作者 artifact | 受阻 | 正文稿头 10-18；同窗同核心正文未恢复，作者仓库官方 API 403 停 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) July V1、06-07 Preview、05-29 MinT 邻段；核 [Preview 原件](https://www.mindlab.im/zh/updates/macaron-v1-preview) | 已检查 | 当前模型卡变化不向历史倒写；不扩此前受限 HF 论文入口 |
| SRC-SAND-AI | MAGI-1 Releases 无卡，MagiAttention 发布页 v1.1.2 09-15 → v1.1.1 05-21 | 已检查 | 限项目发行，普通提交不作覆盖 |
| SRC-EVERMIND | Blog 06-15 → 06-08，核 06-11 同厂比较核心；EverOS p3 06-16 → 06-06 | 已检查 | 现页面标示后改的比较内容不用于历史结论；发行和博客分开 |
| SRC-METR | [Research](https://metr.org/) 07-21 → 05-19；Notes 07-08 → 04-21、Updates 可见 06-26 → 05-08 | 已检查 | 限 Research 与两栏实际有日期邻段 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) p1 v2.12.1 06-18 → v2.12.0 05-14 北京 | 已检查 | 不将 build 日期当发行 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases?page=2) p2 core_v0.18.0 06-23 → core_v0.17.1 05-29 | 已检查 | 稳定 Core 与 alpha 不互作兼容证明 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) p1 v0.19.2 06-17 → v0.19.1 05-27 北京 | 已检查 | 不扩普通 PR |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) p1 0.9.0 08-14 → 0.8.0 06-01 | 已检查 | 不把所属文章其他软件版本记作 verl |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases?page=2) p2 v0.23.0 06-15 → v0.22.1 06-05 | 已检查 | 正式 v0.23.0 窗外，普通合入不扩 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases?page=2) p2 06-27 → 06-13 v0.5.13 → 05-27 | 已检查 | 只核默认投机路径和相应受影响域，不扫发行长表 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) p1 v3.7.1 06-18 → v3.7.0 05-08 北京 | 已检查 | 仅 kernel language |
| SRC-FLASHINFER | [rc1 tag](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc1) 与 PyPI 06-10，后 rc2/GA 均窗外，对照两项纠错 | 已检查 | 不把预发包当稳定发行或一般 GPU 保证 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) p1 06-09 EP、06-12 wrapper；core 06-05 → 08-11 | 已检查 | EP 与 core/包装分账，不授所有 CUDA graph 配置兼容 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases?page=3) p3 v5.12.1→5.12.0→5.11.0→5.10.2 | 已检查 | 只读有意义的变更、许可与版本限制，不扩 HF 论文 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) p1 v0.19.0 06-14 → RC0 05-28 北京 | 已检查 | 同号 release 不因计划/支持表日期成为本周候选 |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 尾 2.56.0 06-30 → [p2](https://github.com/ray-project/ray/releases?page=2) 首 2.55.1 04-23 | 已检查 | 仅正式发行 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 07-29 正式 → 05-29 RC | 已检查 | 本窗不逐审 spec 普通 PR；此前受限 commit histories 不重开 |
| 表外：[Artificial Analysis](https://artificialanalysis.ai/articles/aa-agentperf/) | 06-12 基准首发、测量者与受测方对照；同旧档事件 | 已检查 | live 方法后改、私有评测集；不将代理成功或全机功率混入服务压测 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/model-quantization-turn-fp8-checkpoints-into-high-performance-inference-engines-with-nvidia-tensorrt) | 06-09 单一 CLIP 导出／构建说明及 06-12 AA-AgentPerf 同家族报告 | 已检查 | TensorRT 教程不是 TensorRT-LLM 新版，不触发其 release 泛扫 |

其余按需入口无新具名触发，不扫描全部协议、会议、独立依赖或 ordinary PR。arXiv 两个校正仅复查旧明确身份；此前受限的精确 OpenReview/HF 页不另开。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Macaron-V1-Preview](https://www.mindlab.im/zh/updates/macaron-v1-preview) | 2026-06-07 | 共享冻结基座上的单轮专家选择交给显式工具，随后回默认分支；切换时旧 KV 不等于新权重重算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `INFER-KV-CACHE`，[Ch45 跨 adapter 复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围) |
| [NCCL EP v0.1.0](https://github.com/NVIDIA/nccl/releases/tag/nccl-ep-v0.1.0) | 2026-06-09 | 将建立通信资源的对象与逐步路由消费分开，明确谁分配、何时可改与谁回收；2 + 2 + 2 = 6 | 深入完成 | 整合 — `TRAIN-DISTRIBUTED-TRAINING`，[Ch36 通信资源的完成与复用](../../../../books/part-04-training-system/36-distributed-training.md#数据可用存储可回收与同步会话可复用不是同一种完成) |
| [FlashInfer v0.6.13rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc1) | 2026-06-10 | 持久 tactic 必须保留决定布局的 runner 参数；checkpoint 路径须等待所有共享读者依赖的写入；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM`，[Ch49 调优资产身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#调优结果也是带执行条件的可复用资产)和[同步范围](../../../../books/part-05-inference-system/49-tensorrt-llm.md#tma-解决搬运不负责矩阵计算) |
| [Transformers v5.12.0](https://github.com/huggingface/transformers/releases/tag/v5.12.0) | 2026-06-12 | 本地目录不再绕过自定义生成代码的显式信任决定，应用应按包内容和执行权限判断而非按路径；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖 — `PLATFORM-SECURITY`，[Ch72 模型文件与训练代码是不可信输入](../../../../books/part-06-ai-infrastructure/72-security.md#模型文件与训练代码是不可信输入) |
| [Ai2 olmo-eval](https://allenai.org/blog/olmo-eval) | 2026-06-12 | 将固定任务、可替换运行配置与逐题 checkpoint 对照置于同一实验记录；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `PLATFORM-EVALUATION-SYSTEM`，[Ch66 逐题得失](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失) |
| [SGLang v0.5.13](https://github.com/sgl-project/sglang/releases/tag/v0.5.13) | 2026-06-13 | 默认 Spec V2 worker 承接树状草稿；候选树占用和实际接受路径必须独立计数；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 已有 Ch48 的验收/恢复机制，本轮新增的是指定版本的实际默认路径与受影响兼容条件 |

## 4. 证据与知识整合

### [Macaron-V1-Preview](https://www.mindlab.im/zh/updates/macaron-v1-preview)

作者 06-07 Preview 的 §2.1–2.4 与[配套模型卡 Architecture、Evaluation Protocols](https://huggingface.co/mindlab-research/Macaron-V1-Preview-749B#architecture)限定：固定 GLM-5.1 底座上训练独立适配器，默认 L0 发出选择请求，由 harness 接手当前轮，并在下一任务回 L0。它不是每层共享 softmax 专家混合。训练侧重用相同的路由工具、上下文协议和可见状态规则；同 schema 不等工具响应、分布和隐私资格均已验证。公开说明承认跨适配器保留旧 KV 会引入质量差额，没有逐 switch 的严格等价或完整质量曲线供采用；独立 adapter 权重也不等已发布或核验完整路由服务。

LivingBench 是作者的 30 项十轮受限任务，按自有需求／过程分数加权；VitaBench 改用 GLM-5.1 作 judge/user，PinchBench 报其设置的最优观察分。不是同 harness、同预算、同评委的 LoRA 隔离消融，不能把表中差分归给路由、cache 或 SFT/RL 单项；相应吞吐/并发未披露。现 Ch45 已要求跨 adapter 缓存键绑定 base、prefix、position、adapter 和近似政策。因此用本例解释风险，无新增书稿段。

### [NCCL EP v0.1.0](https://github.com/NVIDIA/nccl/releases/tag/nccl-ep-v0.1.0)

采用北京 06-09 精确 tag 的 [header L405–472](https://github.com/NVIDIA/nccl/blob/nccl-ep-v0.1.0/contrib/nccl_ep/include/nccl_ep.h#L405-L472)。一次性 `CreateHandle` 结合建立与路由，仍适合明确初始化的简单路径。拆分后，`InitHandle` 在自动 sizing 模式可能要求各 rank 以相同 layout/top-k 锁步重分配且不可有活跃通信，也不能将这段纳入 capture；`UpdateHandle` 是 per-step collective，使用本步 top-k 与 layout 信息，再由 dispatch 消费，不拥有扩容、更新组或提交专家重布局的权力。传入外部设备缓冲时，销毁 handle 只销毁包装、不回收外部内存；[header dispatch 部分](https://github.com/NVIDIA/nccl/blob/nccl-ep-v0.1.0/contrib/nccl_ep/include/nccl_ep.h#L528-L601)另限静态足量接收空间和跨流同步责任。保成本或无法核验容量/准备顺序时回退不捕获路径，不声称任意 update、重用或独立 rank 失败均安全。

[nccl4py v0.3.1](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.3.1) 北京 06-12 给同家族 Python 生命周期和已加载版本诊断，不为 C API 提供额外性能或 ABI 保证。只采接口与必要正确性差额，不采 release 中带未匹配执行场景的性能声称。Ch36 写入在既有设备代码/绑定约束之后、collective 转 AI state transfer 之前；非写者已对精确 header 和前后邻段读回。

### [FlashInfer v0.6.13rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc1)

06-10 预发行。第一条纠错 [#3367](https://github.com/flashinfer-ai/flashinfer/pull/3367.patch) 对照 tag 的 [搜键](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.13rc1/flashinfer/autotuner.py#L978-L1006)和[保存键](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.13rc1/flashinfer/autotuner.py#L1739-L1758)。旧内存键能区分 runner 特定参数，但持久键剪掉了额外维度；相同形状和 runner 类名仍可能装回另一 scale-factor 布局的 tactic。保存、查找、内置读入都纳入 extras，前后文件 schema 不可假定通用。这与 MagiAttention 同名导出符号是不同故障：这里磁盘匹配就错了，不是加载正确二进制后入口变错。Ch49 已要求将 layout/量化等语义参数放入 operation key，不重复写。

第二条 [#3439](https://github.com/flashinfer-ai/flashinfer/pull/3439.patch) 对照 tag [checkpoint 分叉点](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.13rc1/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L1065-L1099)：不同 warp 分块搬入，replay 读取其他 warp 的 rows；仅 warp 内等待不足，而旧 barrier 只在另一个分支。将 block barrier 放到共同分叉点能覆盖本路径生产/消费顺序，回归用固定输入比较数次 launch 的 state/输出，含 FP16 和 FP8 两个状态类型；未执行测试，不授一般 kernel 确定性或性能。Ch49 已区分协作数据范围与 lane/CTA 同步权限，本例为版本纠错。

### [Transformers v5.12.0](https://github.com/huggingface/transformers/releases/tag/v5.12.0)

同家族 5.11.0 北京 06-11 的 release 增加 KernelConfig 对多个模块映射到一个融合算子及参数转换的接口（[#46339](https://github.com/huggingface/transformers/pull/46339)）；不从接口推出任意模型的数值等价或端到端收益。重点是 5.12.0 北京 06-12 的防御变更：版本[受信检查](https://github.com/huggingface/transformers/blob/v5.12.0/src/transformers/generation/utils.py#L473-L493)对本地目录的自定义生成代码也要求显式同意，不能由文件路径替代代码审计。该 tag 的 [generate 文档](https://github.com/huggingface/transformers/blob/v5.12.0/src/transformers/generation/utils.py#L2249-L2260)仍有本地例外的旧描述；在此矛盾上以实际运行路径里的检查作为静态证据，不声称已运行或涵盖全部加载能力。不引用旧行为的利用过程；固定可审计 artifact、按预期加载器最小授权的原则已由 Ch72 的模型文件不可信输入承载。

### [Ai2 olmo-eval](https://allenai.org/blog/olmo-eval)

06-12 官方首发的 *How olmo-eval differs*、*An integrated evaluation stack* 和 *Variants* 给出 task、suite 与 harness 三层：统一任务定义与 scorer，运行时可换模型、工具或容器策略，记录每次实验和逐题结果。实际比较同一批题上的 checkpoint，需要冻结 task/datapath、harness、judge、预算和失败规则才有解释力；配置可换是实验能力，不是能把换配置后的分差归给模型。作者以结果查看器例示平均数掩盖的题目翻转，并列 standard error/MDE，未给此发布对所有重复采样、依赖样本和多重选择的显著性或速度保证。Ch66 已有先定适配程序再看逐题得失，另有完整评估对象绑定，不为工具名加段。

### [SGLang v0.5.13](https://github.com/sgl-project/sglang/releases/tag/v0.5.13)

06-13 tag 的 Highlights、Speculative Decoding 明确 EAGLE/MTP 默认收敛到 Spec V2；所列 Triton/FA3/MLA/aiter、page 与 hybrid 支持是这版的声明，不从列表笛卡尔积推出任意组合。必要边界用 [#26997](https://github.com/sgl-project/sglang/pull/26997.patch) 和 tag 的 [tree path 收尾](https://github.com/sgl-project/sglang/blob/v0.5.13/python/sglang/srt/speculative/eagle_worker_v2.py#L1385-L1478)复查：候选树的存储/计算宽度不是每请求最终接受链长度，收尾只按接受索引搬到链；不能把未接受分支当下轮有效状态。原 patch 测试针对若干 top-k/page、retract 与图执行条件，未运行这些测试；无需把默认发行解读成所有 hybrid rollback 或吞吐都得证。书内 Ch48 已分别要求 proposal、target 验收和可恢复状态；本次只记实际的发行桥接。

## 5. 缺口与下一步

本窗终态保留项，**不用于正面证据、Books、性能／安全保证或“无遗漏”**：

- [逐日限制和精确重开条件](./_sources/RESEARCH.md#七个日窗)：不重扫 Daily；Google Publications、Meta、各日报中实际缺的 Moonshot／Seed／MiMo 目录须有可供边界核验的官方历史切片或具名原件。日期项只由原报告指定的官方公告、早稿或合法联合界消歧；争议只由对应证明、对照或官方修订重开。保持全部具名身份原位，不用一个周结论抹去已有有效日级证据。
- [Ai2 Papers](https://allenai.org/papers) 的当期主题列表仍缺精确历史日级视图。Latest 与 06-12 具名稿不代整体；当期带日期官方列表或能改变判定的具名作者稿到达后只核该处。
- [Recursive First Steps](https://recursive.com/updates/first-steps-toward-automated-ai-research) 目录 06-11、正文 10-18。[Prime RL at 1T](https://www.primeintellect.ai/blog/rl-at-1t-scale) 旧目录 06-10、当前正文 06-22、确切 v0.6.0 发布 06-23。当前可靠的原件不足以证明六月当周同核心正文已公开；需要与当期资料同身份、有发布日期的初稿/作者公告、或能限定公开日期的原始 artifact。Recursive 具名官方 API 403 已停止，不重试或换入口钻取。
- 腾讯混元全入口、Physical Intelligence、Reflection Newsroom、此前受限精确 OpenReview／HF #42894、W18 MCP #2672/#2669/#2668/#2652/#2650 commit histories 与 W21 MLSys virtual 页面保持原访问停止，不重试、绕行或委派。此轮允许且实际读到的 Reflection Blog 不代 Newsroom；只在明确合法的当期版本原件到达或访问限制解除时定点重开。

窗外：KServe v0.19.0 与 vLLM v0.23.0 的正式 release 日期分别为 06-14、06-15 北京；EverOS v1.0.0 已是 06-06、v1.0.1 06-16。不迁旧候选或扩大这份自然周。

## 6. 复核

复核者：`root`（非周报作者）；Ch36 写后复核：`w24_recover`（非书稿写入者）。

结论：通过

核七份日级原件、38 个旧评分行、29 个周频和具名触发。NCCL EP release header 明确自动 sizing 可能重新分配、每步更新仍是 collective；Ch36 独立写后读回确认外部 buffer、capture 范围和跨流同步不互相代签。逐项核其他五个差额：Macaron-Lora/KV 的近似边界、FlashInfer 磁盘 cache key 与 CTA 完成分别纠错、Transformers tag 的实际 opt-in 不被旧文档否定、olmo-eval 仅证同题对照需要固定合同、SGLang 默认 worker 仅证精确版本。

另抽查真正的发行时刻与计划日、withdrawn 原件、目录文章日期冲突及近邻标签，不补造首次公开，不重跑日史。具名 403 及缺原件项按本窗终态隔离。V3 格式一致性、局部链接和空白检查另行通过。
