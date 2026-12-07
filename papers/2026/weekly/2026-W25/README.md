# Weekly Research — 2026-W25

**规范：** V3
**窗口：** 2026-06-14 ～ 2026-06-20
**窗口说明：** 按 2026-11-22 周报恢复授权，本轮差额按北京时间自然日。[冻结旧档](./_sources/RESEARCH.md#冻结原件)仍保持原 06-15～06-21 窗口的 35 个评分行、候选原归属、原分和有效证据。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:20:00+08:00

## 1. 结论

本周最有用的两个差额都是关于状态在哪里交接。DeepSpeed 让同一次更新中的梯度归约延到显式窗口退出，少付重复归约的代价是各 rank 暂留未分片梯度；MolmoMotion 让预测器交付带共同参照和查询点身份的米制轨迹，供渲染或策略学习消费，但预测不取得动作执行或环境真值的权限。两项分别整合 Ch41、Ch25。PyTorch 与 Triton 的同周纠错说明依赖升级要核到实际编译和执行路径，不能只看上层框架版本。

本轮新增审阅 8 个不重复家族：2 个标准、6 个因兼容、正确性、防御修订或实际知识差额深入；2 项整合、3 项已有覆盖、3 项仅报告。另恢复 1 个旧候选 MemGUI-Agent 的日期与正文，不重计旧分；原报 vLLM、NVIDIA MoE 与 MLPerf 的同事件证据按实际来源复用。七份已验 Daily 的候选不直接相加，旧报告的完成标签不作为本轮验收。

## 2. 来源覆盖

[逐日窗口、具名缺口与原始资料](./_sources/RESEARCH.md#七个自然日)以补充自然窗为准；旧小时窗原位保留。周频只检查本窗相邻发布卡、原稿和终止边界；GitHub 归属取各 tag 自己的 `released this`。按需仅处理实际触发；不将产品目录、宽论文列表、普通 PR 或所有依赖升级扩成审阅队列。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七份 Daily 的 Research/News 历史邻段和 06-17 具名处置 | 已检查 | 科学应用暂缓，不打开或转述双用途细节 |
| SRC-ANTHROPIC | 复用官方 Research 邻段及 Expertise/Fetch 具名原判断 | 已检查 | 06-18 官方已足定自然日；旧小时窗的时刻缺口不延伸为自然日缺口 |
| SRC-GOOGLE-AI | 复用 DeepMind、Google 博客及 Publications 查询；保 06-18 Agent 安全稿日期冲突 | 受阻 | 缺日级 Publications 原清单及该件当期首发原证 |
| SRC-META-AI | 复用各日报 Research/Blog 有界补检 | 受阻 | 不以现可见首屏替完整历史目标日 |
| SRC-QWEN | 复用七份 Daily 中英博客及原发布判断 | 已检查 | 限原报告实际版本与邻段 |
| SRC-DEEPSEEK | 复用官方发布目录与具名研究原判断 | 已检查 | 不扩平日 commit |
| SRC-MOONSHOT | 复用七日 Kimi Blog 与官方仓库点检 | 受阻 | 2026 当期平台技术历史未完整恢复，见各日报 |
| SRC-TENCENT-HUNYUAN | 只复用已有日级入口记录与有效结论 | 受阻 | 全源明确停止；无新请求、重试、转交或替代 |
| SRC-ZAI | 复用 Research、原稿及 release 邻段 | 已检查 | 仅日级检查实际覆盖的目录切片 |
| SRC-BYTEDANCE-SEED | 复用各日报已核论文/发布原件及 06-20 五主题定点补足 | 已检查 | 依各日报保留 Blog 历史可见范围，不把 Papers 目录扩大成全站 |
| SRC-BAIDU-ERNIE | 复用技术博客与具名机制审查 | 已检查 | 限可见切片 |
| SRC-XIAOMI-MIMO | 复用日级双语官网/仓库记录与已验技术稿 | 已检查 | 仅各日实际可见窗口，不证明各渠道无遗漏 |
| SRC-MINIMAX | 复用官网/Agent Tech Blog 与各日具名结果 | 受阻 | 缺 06-20 对应六月 Agent Blog 历史段 |
| SRC-ARXIV | 复用七日主题/公告、联合界、版本史记录；仅定点恢复旧 MemGUI、核旧 XPerf 日期争点 | 受阻 | 见原日报具名日期、勘误与中心争议；不授整类召回 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 06-24 connectors、06-23 OCR 4 → 05-28 产品/峰会 | 已检查 | 限实际带日期卡 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 精选、[Latest offset18](https://allenai.org/research?o=18) 06-25 hybrid → 06-17 MolmoMotion → 06-12 olmo-eval | 受阻 | 有日期作者稿已审；Latest 不替 Papers 的目标历史切片 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22 → 03-03；[Blog](https://bfl.ai/blog) 06-18 政策、06-17 客户案例 → 06-04 部署 | 已检查 | 目标两卡无生成机制或受控系统对照 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用明确停止 | 受阻 | 未新请求；需合法当期官方原件或明确解除限制 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R → 06-03 功能分类 | 已检查 | 限实际带日期卡 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 合作 → 2025-07-03 | 已检查 | 仅可见公开研究，不推断内部研究 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 10-05 Beam → 2025-08-09；无六月卡 | 受阻 | Blog 不替明确停止的 Newsroom |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见列表止 03-10 启动 | 已检查 | 融资稿不提供世界模型机制 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-10 → 05-11；News 邻段 06-30 → 05-19 | 已检查 | 限有日期公开列项 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 06-22 算法层、RL at 1T 冲突卡 → 06-04；正文 06-22，配套 `prime-rl` v0.6.0 北京 06-23 | 已检查 | 两个可核公开事件都在窗外，不为 W24 的旧目录日期在此建第二受阻件 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-22 Fugu → 06-15 Marlin → 06-05 RSI Lab | 已检查 | Marlin 官方案例属产品发布，不采用为可归因的 Agent 机制 |
| SRC-RECURSIVE | [主页](https://www.recursive.com/) 与可用 [Updates](https://recursive.com/updates) 原列表，06-11 卡至 05-13；未打开已停止的精确 API | 已检查 | 06-11 卡/10-18 正文矛盾属原 W24 定点保留，不作为 W25 研究事件 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 07-16 REPL harness → 06-07 Macaron Preview → 05-29 MinT 邻段 | 已检查 | 不扩此前受限 HF 论文入口或倒写 July artifact |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) 09-15 → 05-21；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无公开发布卡 | 已检查 | 限公开项目发行，不外推所有 Git commit |
| SRC-EVERMIND | [官方研究与 Blog](https://evermind.ai/) 06-22 → 06-15～18 教程 → 06-12；[EverOS p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 06-24 → 06-16 v1.0.1 → 06-06 | 已检查 | 只采用 v1.0.1 防御差额，不用已受限递归树或重述前一版架构 |
| SRC-METR | [Research](https://metr.org/) 07-21 → 05-19；[Blog/Updates](https://metr.org/blog/) 06-26 Sol → 05-08；[Notes](https://metr.org/notes/) 07-08 → 04-21 | 已检查 | 限有日期研究与更新切片 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) v2.13.0 07-09 → v2.12.1 06-18 → v2.12.0 05-14 | 已检查 | 回归只及发行所列路径，不外推任意 CUDA 组合 |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) Core v0.18.0 06-23 → v0.17.1 05-29 | 已检查 | 只取正式发布；先前精确 #4556 API 不重开 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) v0.19.3 07-23 → v0.19.2 06-17 → v0.19.1 05-27 | 已检查 | 只跟与训练语义直接相关的版本证据 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) v0.9.0 08-14 → v0.8.0 06-01 | 已检查 | 不以文章里的其他框架 tag 当 verl 发布 |
| SRC-VLLM | [Releases p2](https://github.com/vllm-project/vllm/releases?page=2) v0.24.0 06-30 → v0.23.0 06-15 → v0.22.1 06-05 | 已检查 | 同旧报完整家族去重；变更不是任意特性兼容矩阵 |
| SRC-SGLANG | [Releases p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.14 06-27 → v0.5.13 06-13 | 已检查 | 限发行列表，不将日常合入当发布 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) v3.8.0 08-29 → v3.7.1 06-18 → v3.7.0 05-08 | 已检查 | kernel language；不是 NVIDIA Triton Inference Server |
| SRC-FLASHINFER | [rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc2)、[rc1→rc2](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.13rc1...v0.6.13rc2) 三个提交，前 rc1 北京 06-10、后 GA 发布为 UTC 06-24（北京 06-25） | 已检查 | 只采 rc2 新精度路径和其局部回归；不重计 rc1 纠错 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) 08-11 core → 06-12 wrapper、06-09 EP → 06-05 core | 已检查 | 不重开明确停止的递归 tree；主发行不代理普通分支 |
| SRC-HF-TRANSFORMERS | [Releases p3](https://github.com/huggingface/transformers/releases?page=3) v5.13.0 07-04 → 两个 06-16 tag → v5.12.0 06-12 | 已检查 | Git tag、可安装包和 vLLM 兼容计划分别验，不扩 HF 论文 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) v0.18.1 07-15 → v0.19.0 06-14 → RC0 05-28 | 已检查 | 正式版 own timestamp，不用计划、支持表或 tag commit 日期 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) p1 尾 v2.56.0 06-30 → [p2](https://github.com/ray-project/ray/releases?page=2) 首 v2.55.1 04-23 | 已检查 | 只限正式 release 邻段 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 北京 07-29 GA → 05-29 RC | 已检查 | 不用普通 spec PR 填充；原 W18 commit histories 不重开 |
| SRC-MLCOMMONS | [Training v6.0](https://mlcommons.org/2026/06/mlperf-training-v6-0-results/) 06-16 新结果批次；链接规则、reference、公开 submissions | 已检查 | 同冻结家族，规则作者与厂商结果分开 |
| SRC-JAX | [jax-v0.10.2](https://github.com/jax-ml/jax/releases/tag/jax-v0.10.2) 北京 06-18，核 tracing/接口说明 | 已检查 | 未披露可独立归因的编译或并行语义变化，不立候选 |
| SRC-LLM-D | KServe migration 触发精确 release 对照：[发行列表](https://github.com/llm-d/llm-d/releases) v0.8.0 06-25 → v0.7.0 05-13 | 已检查 | KServe 接入 llm-d v0.6 组件不等 llm-d 本周首发 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/boosting-moe-training-throughput-with-advanced-fusion-kernels/) | 06-15 MoE fused kernels 和同周 submitter v6.0 的旧家族；核图 2/3 和机制 | 已检查 | 不从每段吞吐外推一般训练收益 |

仅以旧档 “本周无 TensorRT-LLM 正式版” 信号/与当周内核对照做 [release 邻段](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) 核验，rc19 北京 06-24、rc18 北京 06-10，未见窗内新 tag。其余按需无具名触发，不重开历史受限入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KServe v0.19.0](https://github.com/kserve/kserve/releases/tag/v0.19.0) | 2026-06-14 | 让声明配置、实际路由和已观察的 workload/ready 分开呈报，迁移与 artifact 就绪不再只能靠单一条件推断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `PLATFORM-KSERVE`，[Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md) |
| [EverOS v1.0.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.0.1) | 2026-06-16 | 校验调用方写入标识外，存储 writer 还独立验证实际写入目标限于授权根目录；3 + 1 + 2 = 6 | 深入完成 | 仅报告 — 属特定版本的纵深防御修订，不改变长期隔离原则 |
| [Transformers v5.10.3 / v5.12.1](https://github.com/huggingface/transformers/releases/tag/v5.10.3) | 2026-06-16 | 上游为 vLLM 补 PEFT 约束和 Mistral tokenizer 解析，但实际 wheel 版本不是 tag 字符串；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 双分支的短期实际兼容与发布身份，不是通用生成机制 |
| [DeepSpeed v0.19.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.2) | 2026-06-17 | 同更新内多次反向可推迟 ZeRO-2/3 梯度归约，换取较少归约轮次但要预算未分片本地梯度；2 + 2 + 2 = 6 | 深入完成 | 整合 — `TRAIN-DEEPSPEED`，[Ch41 Batch Invariant](../../../../books/part-04-training-system/41-deepspeed.md#batch-invariant-必须显式推导) |
| [MolmoMotion](https://arxiv.org/html/2606.18558v1) | 2026-06-17 | 显式场景坐标与查询点位移交接预测，允许策略学习与视频渲染消费同类状态而不混成执行命令；2 + 2 + 2 = 6 | 深入完成 | 整合 — `MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [FlashInfer v0.6.13rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc2) | 2026-06-18 | BF16/MXFP8 特定 MoE kernel 将逐专家 gated activation 参数传至同一 FC1 epilogue，精度与布局决定能否使用；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 窄预发执行接口，无条件支持或长期模型结构差额 |
| [PyTorch v2.12.1](https://github.com/pytorch/pytorch/releases/tag/v2.12.1) | 2026-06-18 | 两个 Blackwell 路径的回归由依赖更新修复，上层算子成功运行不足以验证批不变或依赖正确；3 + 2 + 1 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Triton v3.7.1](https://github.com/triton-lang/triton/releases/tag/v3.7.1) | 2026-06-18 | 修复共享存储到异步复制的可见性边，以及一个独立 LLVM 合并规则，运行时同步和编译等价需分别验证；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM`，[Ch49 TMA](../../../../books/part-05-inference-system/49-tensorrt-llm.md#tma-解决搬运不负责矩阵计算) |

MemGUI-Agent 是冻结行的证据恢复，见 [§4](#memgui-agent-v1恢复旧候选证据)，不改原日期/原分，也不作为第九个新增评分。vLLM v0.23.0、MLPerf v6.0 和 NVIDIA MoE fused kernels 分别与冻结报告去重，见[已有同事件证据](#已有同事件证据)，不另立候选行。已验 Daily 的原候选与采用关系按各日报保留。

## 4. 证据与知识整合

### [KServe v0.19.0](https://github.com/kserve/kserve/releases/tag/v0.19.0)

该 tag 自身 `2026-06-14T03:09:11Z`，北京 06-14。支持表、计划日期或前一 RC 不改变这个事件；原 W24 冻结历史也不移动。发行的 observed routing/workload/config、LocalModelCache（#5318）、llm-d 组件迁移（#5433）、readiness transitions 与 graceful termination 把期望状态、观察状态、节点 artifact 和流量转换分开。声明式 CR 不提供 backend token/KV 的正确性证据，列有 e2e 覆盖也不表示全部组合生产可用。复杂拓扑需要分别核路由、就绪、旧新资源重叠和退出；简单模型服务仍可保较轻的路径。[Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md) 已有同版 versioned evidence 和 controller、节点 cache、adapter、Gateway 及 runtime 的分责，未重写。

### [EverOS v1.0.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.0.1)

精确 release 安全段：API 层把输入身份作为不可信数据校验，存储 writer 在读取、建目录和写入前再验证解析后的实际目标位于配置内存根下，错误可由 API 拒绝。第二层不继承第一层的许可，只证这个版本说明的受限写入边界；不等租户 ACL、所有文件操作、并发路径或运行中的生产隔离已验证。仅记录防御处置，未打开利用材料、未复现或访问已停止树入口。现 Ch72 有实际执行面隔离与外部输入链，v1.0.1 不另写或重复 v1.0.0 架构。

### [Transformers v5.10.3 / v5.12.1](https://github.com/huggingface/transformers/releases/tag/v5.10.3)

两个 tag 同属北京 06-16。上游 [5.12.1](https://github.com/huggingface/transformers/releases/tag/v5.12.1) 说两条分支共有 PEFT 版本下界（[#46605](https://github.com/huggingface/transformers/pull/46605)）及安装 `mistral-common` 时的 AutoTokenizer 解析修正（[#46667](https://github.com/huggingface/transformers/pull/46667)）；其它部分已在较新主发行，不能把两支变更相加。`v5.10.3` tag 说明 vLLM 同步目标而发行包改用 `5.10.4`；[PyPI 包原件](https://pypi.org/pypi/transformers/5.10.4/json)证实该 wheel 与 sdist 确实上传，不代表所有 tokenizer、processor 或 PEFT 组合经验证。对旧模型仍要以安装制品、实际 tokenizer/backend 和回退测试为准。此处是重要依赖升级边界，不凭 tag 名宣布 vLLM 的所有运行组合。

### [DeepSpeed v0.19.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.2)

[精确 tag 的 Coalesced Gradient Reduction](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.2/docs/code-docs/source/training.rst#coalesced-gradient-reduction) 和 [#7992](https://github.com/deepspeedai/DeepSpeed/pull/7992) 区分多次 backward 与 optimizer 更新：ZeRO-2/3 才从逐 backward 归约改为退出窗口统一处理；ZeRO-1 原本边界归约，只省重复 bucket 准备。本地暂存完整梯度改变内存驻留，ZeRO-3 参数仍按原规则分片；稳态 shards 和瞬时峰值不能混算。文档对照是双 GPU、134M MLP、BF16、四次 backward 的特定实验，不能保证别种配置一定省显存或加速。wrapper 支持不等禁止所有低精度计算；此版原生 BF16/FP16 optimizer wrapper、ZeRO-0/PP 不支持，不在区域内 step 或把同一 GAS 分成多个窗口，也不嵌入 `no_sync`。本轮只补 Ch41 的 runtime 分责，不改 Ch39 的 ZeRO 原理。发行还列 AutoEP 和 DeepCompile 的生命周期修复；精确 [AutoEP #7938](https://github.com/deepspeedai/DeepSpeed/pull/7938) 是检测/重排/组建 EP 与 EDP group 的有限支持（ZeRO 0/1/2），并非同一机制或 ZeRO-3 兼容证据。

### [MolmoMotion](https://arxiv.org/html/2606.18558v1)

[Ai2 发布](https://allenai.org/blog/molmo-motion)明确 06-17 当日推出；六月后续补窗认出该早稿并撤回原拟归属，不重复计入 06-18。精确 v1 §2/§3、App C/D/E：查询点和短历史、语言与图像条件进入 Molmo2；用查询帧相机作为共同参照，每个查询点再预测相对自己起点的米制轨迹。这样输出可被其他消费者恢复，不是直接控制命令；单目深度、尺度、跨帧匹配与遮挡仍是误差源。AR 离散坐标和连续 flow 不是同一成本点；固定去噪步数不抵消 points×time，且预训只使用八个查询点，密集预测需要额外 forward。

§4.1／表 1 和 App E 支持 anchor/语言设定，但更多 history 并非所有指标更好；best-of-5 和不同 baseline 的 mesh、输入与可与哪个子集比较必须保留。HOT3D/WorldTrack 使用各自的原运动证据，DAVIS 3D 由作者标注流水线估计后人工核验，不等独立传感测量。§4.2 后抓取策略在同类模拟实验中比较 backbone 初始化，DROID 只评离线预测；§4.3 是 DaS 消费轨迹的渲染路径，不是等额计算下的真实物理实验。正文只采用 Ch25 既有点运动与反事实边界之间的坐标/点身份接口，不新增 Ch26 控制权声明。

### [FlashInfer v0.6.13rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc2)

[rc1→rc2](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.13rc1...v0.6.13rc2) 列两件实质改动：[BF16 #3532](https://github.com/flashinfer-ai/flashinfer/pull/3532)、[MXFP8 #3504](https://github.com/flashinfer-ai/flashinfer/pull/3504)。逐专家 activation 参数被送到 FC1 epilogue（未提供则保原调用）；激活类型、精度、设备与逐本地专家的形状仍有约束，不从一个参数名推出 NVFP4、其他 MoE kernel 或任意组合也支持。作者分别报告 GB100/B300 的小范围数值/参数回归，不是本次实测或吞吐对照；本窗是 RC2 的具体执行契约，不重复上一窗对 RC1 的缓存键与同步纠错，也不把后 GA 结果倒写进 RC2。

### [PyTorch v2.12.1](https://github.com/pytorch/pytorch/releases/tag/v2.12.1)

发行列出 B200 FLASH_ATTN 批不变性回归、B100/B200 Triton 卷积反向权重内核回归和非对齐 byte view 的 `fill_` 修正。[依赖变更 #186814](https://github.com/pytorch/pytorch/pull/186814)确认这两个特定 Blackwell 回归由 `3.7.1` 更新路径解决；不能只见同版就为其他 build 或 workload 签发相同行为。发行同时移除 CPython 3.13t binary build，窗口内兼容事实不外推到源码编译或其它 Python ABI。没有运行这些回归或读攻击复现；现 Ch49 以版本/执行路径与数值正确性为验收对象，保留原通过的路径直至新 build 验证。

### [Triton v3.7.1](https://github.com/triton-lang/triton/releases/tag/v3.7.1)

release 只列两个回归、无新 API。`FenceAsync` 在普通共享存储写入与异步复制读出之间补必要依赖（[#9610](https://github.com/triton-lang/triton/pull/9610)）；地址相同或发射先后不能替代 proxy 之间的可见性边。另一个是固定 LLVM 版本中的 `InstCombine` 已知零位推理修正，不把两项都归因于 fence 或映射到每条 PyTorch 回归。两者是源码／发行层更正，不是 GPU 定量结论。Ch49 的 TMA 与依赖分层已有明确异步 proxy fence，不为版本名加段。

### [MemGUI-Agent v1：恢复旧候选证据](https://arxiv.org/html/2606.19926v1)

旧档保留 25/30 与原归属；本轮把正面日证限定在北京 **06-19**，未将旧日字段改成新结果。[精确 v1](https://arxiv.org/abs/2606.19926v1) 提交 `2026-06-18T08:26:09Z`；按公告规则最早北京 06-19 08:00，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2606.19926) 为 `arxiv.content / findable`，`registered=2026-06-19T01:59:45.000Z` 是同日上界，不是公告时刻。未拿 HF 卡日作首发日。

v1 §2–4 的 ConAct 令同一 policy 可提出历史折叠、关键 UI 事实保存与正常 UI 动作；运行时把已折叠动作、UI 事实及近步记录作为下轮的有限视图，不能因进入字段获得观测真值或执行授权。Table 5 以同 235B backbone 在 40 个 Android 风格任务上作 ReAct 与三个单一组件加成对照，完整组合在该样本有局部支持，单组件不足；235B 零样本结果不能替 8B 的 SFT 效果，MobileWorld GUI-only 不能替跨桌面／平台迁移，也没证折叠的全部端到端成本或信息充分。[Ch75 Context Mutation](../../../../books/part-07-agent/75-context.md#context-mutation-是-agent-proposalstate-owner-负责校验与提交) 已覆盖同输出提出 context edit、运行时地址/权限/原史校验与回退分责，不改书。另一旧受阻家族 From Trainee to Trainer 已在 06-18 Daily 以精确 v1 标准审阅，不造重复恢复。

### 已有同事件证据

- [vLLM v0.23.0](https://github.com/vllm-project/vllm/releases/tag/v0.23.0)，北京 06-15：精确版本将 KV layout、per-request offload lifecycle、object-store tier 与 PP connector 协调显式化，另有 MRv2 特定模型路径和实验 Rust frontend。保留原受限结论和 [Ch50 状态身份](../../../../books/part-05-inference-system/50-vllm.md) 覆盖，不把同时发布的路径签成任意组合已可用。安全修复只采接纳不可信输入与失败关停原则，不打开利用材料。
- [NVIDIA MoE fusion](https://developer.nvidia.com/blog/boosting-moe-training-throughput-with-advanced-fusion-kernels/)，06-15：GLU/量化等工作进 grouped GEMM epilogue，设备侧 token counts 使选定路径不用每步回 host 读动态形状；部分 SM 留给通信，说明单 kernel 占满资源不一定最优。图 3 与厂商内部 GB200 对照不证明跨 workload、硬件、并行度或 SLO 的总体增益；[Ch21](../../../../books/part-02-model/21-moe.md) 已有同受限案例。
- [MLPerf Training v6.0](https://mlcommons.org/2026/06/mlperf-training-v6-0-results/)，06-16：DP/EP 等选择须在 DeepSeek-V3／GPT-OSS-20B 的 reference workload、目标质量、训练配置、division 与重复 run 规则下比较。只采 suite owner 对新增 workload 的定义；[规则](https://github.com/mlcommons/training_policies/blob/master/training_rules.adoc)和[结果原件](https://github.com/mlcommons/training_results_v6.0)不把厂商组合效果归因给某一 fusion。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已有 v6.0 的 convergence contract。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books、性能或安全保证，也不支持“无遗漏”。

- [原七日限制与重开点](./_sources/RESEARCH.md#七个自然日)：Google Publications 的当日列表、Meta 的连续历史切片、Moonshot 2026 Blog 与 MiniMax 具名日缺档只接受可核的同窗官方原件或历史快照。各日报日期界、首发冲突（含 Google Agent 安全具名稿）、中心争议保持原位；只用匹配身份的公告/联合界或被争议命题的更正、可比实验定点恢复，不重扫日源。
- [Ai2 Papers](https://allenai.org/papers) 精选视图不提供完整目标日期切片；同窗 Latest 与 06-17 原稿给到的正面证据不补齐 Papers 缺口。只在目标周公开官方清单、同窗归档或具体改变处置的相关作者稿到达后重开。
- 明确访问停止名单见[来源原件记录](./_sources/RESEARCH.md#停止边界)。仅在合法可使用的当期精确原件到达或访问限制被明确解除时，按具名范围重开；不重试、绕行、转交或替代。未登录、空发布列表或无链接不当作无事件。

窗外／旧档日期纠正：[`2608.20370v1` XPerf](https://arxiv.org/abs/2608.20370v1) 的 06-19 17:17:04 UTC 是提交，arXiv 归 August，[同 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2608.20370) 08-24 且 [08-24 Daily](../../08/24/README.md) 已审同 v1；没有可核的六月作者公示正文，不当作本周漏候选。只有同核心、带确切日期的六月官方首公开原件才重开此归属，不撤现有八月证据或迁动旧周记录。

## 6. 复核

复核者：主协调智能体（非本周报告作者）。

结论：通过

复核七份日报的复用窗、29 个周频入口及实际触发的边界、8 个新家族及 MemGUI-Agent 恢复证据。旧 35 行由原 Git 对象保留；XPerf 的早期提交不等于公开，MolmoMotion 的机构首发与后续论文版本分开，两个 Transformers tag 也不替代实际 wheel。抽查 Marlin 商用公告、JAX helper、Prime 跨窗和 EverMind 教程排除项；不复查其他普通 PR 或发布卡。核对 DeepSpeed 的实际 tag 限制和 MolmoMotion 的每点起始位置：前者在 Ch41 保留原更新语义并明确暂存代价，后者在 Ch25 区分轨迹消费者与控制执行。两处书稿均有非写入者实际读回。§5 的具名限制未进入正面证据。

V3、局部链接与锚点、工作树空白检查通过；机器结果不证明独立来源的全量召回。
