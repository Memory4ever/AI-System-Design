# Weekly Research — 2025-W21

**规范：** V3
**窗口：** 2025-05-18 ～ 2025-05-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:23:49+08:00

## 1. 结论

Prime PCCL 把跨站训练的成员接纳和上一轮更新归属交给同一条交接协议。新成员在可归约切换的边界加入。新成员已成多数时，过去一轮训练状态仍由原成员确定。该边界已写入 Ch36 并经独立写后检查。

Ch17 增补另一条约束子层写入方向的残差更新。对当前状态的径向分量做投影修正，直接残差路径保留。数值稳定项、投影归约开销和图像分类验证反例均保留在书稿。实际写入已通过独立复核。

本周对 Git 旧稿、W20 交接、机构和工程新事件完成 49 项定点审阅，其中四项是既有工程家族的重要修订。七份 Daily 复用 283 个逐日事件键。llm-d、Responses API 和 Claude 4 定时发布各沿对应 Daily 采用一次。证据限精确材料和受测环境，无独立运行结果或生产兼容结论。整周独立复核结论见 §6。

## 2. 来源覆盖

[七份 Daily 与其来源停点](./_sources/DAILY_REUSE.md)覆盖实际日窗。[周级机构](./_sources/WEEKLY_ORG.md)、[工程发布](./_sources/WEEKLY_PROJECTS.md)及[旧稿和 W20 具名交接](./_sources/ARCHIVE_DELTA.md)保存实际覆盖原件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-20、05-21 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-ANTHROPIC | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-22 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-GOOGLE-AI | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-23、05-24 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-META-AI | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-22、05-23 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-QWEN | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 已检查 | 覆盖以已审 Daily 的范围与停点为界。 |
| SRC-DEEPSEEK | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 已检查 | 覆盖以已审 Daily 的范围与停点为界。 |
| SRC-MOONSHOT | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-22 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-TENCENT-HUNYUAN | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 整源 Stop。保持原隔离与重开条件。 |
| SRC-ZAI | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-22、05-23、05-24 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-BYTEDANCE-SEED | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-21、05-23、05-24 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-BAIDU-ERNIE | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-22、05-23、05-24 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-XIAOMI-MIMO | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 已检查 | 覆盖以已审 Daily 的范围与停点为界。 |
| SRC-MINIMAX | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-22、05-23、05-24 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-ARXIV | [七日实际来源与停点](./_sources/DAILY_REUSE.md#日期与来源复用矩阵) | 受阻 | 05-19、05-20、05-21、05-22、05-23 的日级原件或日期缺口见复用记录的各日 §2／§5。 |
| SRC-MISTRAL | [官方 News](https://mistral.ai/news/?categories=research) 05-07 Medium 3、05-21 Devstral、05-27 Agents API 两侧夹住窗口，打开本窗作者公告与卡 | 已检查 | 05-21 Devstral 仅采具名权重、脚手架和厂商对照 |
| SRC-AI2 | [Research 第 73～81 条](https://allenai.org/research?o=72) 06-03 CBS→04-28 Atlantes，另核 [Papers](https://allenai.org/papers) 精选入口、[五月通讯](https://allenai.org/newsletters/2025-05-newsletter) 与 [OLMo 2 1B 05-01 版本](https://docs.allenai.org/release_notes/olmo-release-notes) | 受阻 | 新闻切片已查，尚缺可校验五月日期的完整主题论文档案或具名原稿 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 最早 05-29 Kontext，[Blog](https://bfl.ai/blog) 05-29 到 01-16 相邻卡夹住窗口 | 已检查 | 只证当时可见官方日期序列 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 历史序列 05-28 VLAs that Train Fast 与 04-22 π0.5 相邻。HTTP 429 后从官方网页检索读取日期卡 | 已检查 | 限官方博客已发布条目 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 09-16 Bigger and Better Worlds 与 2024-12-02 Generating Worlds 相邻，同时核访谈分栏 | 已检查 | 只授栏目公开日期与范围 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 可见三条，05 月两侧最近为 07-03 与 2024-09-04 | 已检查 | 官方条目无本窗技术原文线索 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 现行日期卡止于窗后，结合 [W19 已核官方加载边界](../2025-W19/README.md#2-来源覆盖) | 受阻 | 需能覆盖该周的同期机构目录或带日具名原件 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 机构启动为 2026-03-10 | 不适用 | 窗口早于机构公开发布入口 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 项止 09-10，[News](https://thinkingmachines.ai/news/) 现行最早 10-01 | 受阻 | 两个目录末项皆晚于窗口，需同期技术目录或具名原稿 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 06-23 SYNTHETIC-2→05-20 Prime PCCL→05-11 INTELLECT-2。打开 PCCL 代码、公告与 exact v1 报告 | 已检查 | 首发与随后的 arXiv 正文合为同一新集体通信家族 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 05-26 附近条目→05-19 MUFG 同族英日公告→05-12 CTM；核本窗公告为合作，不披露模型或运行机制 | 已检查 | 05-19 合作关闭，无技术候选 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 最早 2026-05 机构公开，结合 [W19 检查](../2025-W19/README.md#2-来源覆盖) | 不适用 | 目标周早于机构正式研究入口 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早 2025-12-01 介绍，[Publications](https://www.mindlab.im/publications) 末项 2026 年 | 不适用 | 目标周早于机构正式研究入口 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 MAGI-1 与后续 2026 研究相邻，[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 五条，05-13 v1.0.1 到窗后 2026 条目 | 已检查 | 命名相似的晚到正文另按其实际家族和日期 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 121 个日期止 2025-09-30，[EverOS Releases 第 3 页](https://github.com/EverMind-AI/EverOS/releases?page=3) 末项 2026-06-06 | 受阻 | 需同期历史目录或作者原件，不由当下文章倒推本窗 |
| SRC-METR | [Research](https://metr.org/research/) 06-05 Reward Hacking 与 04-16 o3/o4-mini 相邻，[Blog](https://metr.org/blog/) 06-27 Risk Transparency 和 03-15 OSTP 跨窗 | 已检查 | 只授已检查的日期卡和相关主题 |
| SRC-PYTORCH | [GitHub Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，04-24 v2.7.0 到 06-05 v2.7.1。核 [PyPI 文件目录](https://pypi.org/pypi/torch/json) 的同一窗口 | 已检查 | 限官方 release 和 artifact |
| SRC-MEGATRON-LM | [Releases 第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 条，05-07 core_v0.12.0 → 05-23 core_v0.12.1，核 PyPI 同日 wheel 与 13 个补丁标题 | 已检查 | 仅 exact tag 中路由与融合语义，未运行 |
| SRC-DEEPSPEED | [Releases 第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 10 条，核 05-20 v0.16.8 和 05-23 v0.16.9，PyPI sdist 与 release 同 BJT 日 | 已检查 | FP8 只查相关修复，ZeRO 只授具名阶段及 API |
| SRC-VERL | [Releases 第 2 页](https://github.com/verl-project/verl/releases?page=2) 六条，到末项，近邻 04-03 v0.3.0.post1 → 06-07 v0.4.0，[PyPI](https://pypi.org/pypi/verl/json) 复核 | 已检查 | 不以普通提交替代公开 release |
| SRC-VLLM | [Releases 第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条，05-15 v0.9.0→05-31 v0.9.0.1，PyPI 邻接可见。另核有旧稿信号的 V0 RFC #18571 | 已检查 | 提案保留创建时点与计划边界 |
| SRC-SGLANG | [Releases 第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，04-28 v0.4.6→06-12 v0.4.7，包索引核 05-24 post5，读取 post4→post5 共 137 个提交摘要及相关差分 | 已检查 | 不重复计算 W18 发布族 |
| SRC-TRITON-LANGUAGE | [官方 Releases](https://github.com/triton-lang/triton/releases) 最早所见 v3.4.0 07-31，次页空。 [PyPI](https://pypi.org/pypi/triton/json) 23 个文件版本，3.3.0 04-09 至 3.3.1 05-30 BJT | 已检查 | 只定位 kernel language 项目 |
| SRC-FLASHINFER | [Releases 第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37) 10 条和邻页，04-04 v0.2.5→06-07 v0.2.6；[PyPI](https://pypi.org/pypi/flashinfer-python/json) 123 个版本对照 | 已检查 | 项目明确版本；TensorRT-LLM 的依赖/调用路径按宿主计 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) 最早可见在窗后。[PyPI](https://pypi.org/pypi/nvidia-nccl-cu12/json) 35 个版本，2.26.5 05-03 到 2.27.3 06-04 BJT | 已检查 | 只认发行官方版本或公开包 |
| SRC-HF-TRANSFORMERS | [Releases 第 9 页](https://github.com/huggingface/transformers/releases?page=9) 10 条，[PyPI](https://pypi.org/pypi/transformers/json) 复核 05-21 4.52.0／.1／.2，05-22 .3，05-30 .4 窗外 | 已检查 | 承接 W19 的预览模型。只计 stable API 和正确性差额 |
| SRC-KSERVE | [Releases 第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，05-15 v0.15.1→05-27 v0.15.2，llm-d 的适配另归产品发布 | 已检查 | 限已见官方版本 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，05-08 2.46.0→06-13 2.47.0，PyPI 同向 | 已检查 | 限两入口所示正式版本 |
| SRC-MCP | [官方规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 九份、次页空，2025-03-26 与 06-18 规范版本跨窗；5 月 API 的协议接入为各 vendor 事件 | 已检查 | 只用品类适配证明，不当规范发布 |
| SRC-LLM-D | 由 Daily 05-20 首发、[Red Hat 原始架构稿](https://developers.redhat.com/articles/2025/05/20/llm-d-kubernetes-native-distributed-inferencing)及 [Daily 复核](../../05/21/README.md#6-复核) 支持 | 已检查 | 该项目的首发只计一次，05-18 历史合并可见性保持原隔离 |
| SRC-GATEWAY-INFERENCE | llm-d 使用触发。复用 Daily 的 v0.3.0→v0.4.0 原始上下界及 EPP、InferencePool 证据 | 已检查 | 无同名平台独立版本重计 |
| SRC-TENSORRT-LLM | [Releases 第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 条，05-13 v0.20.0rc2 → 05-20 rc3，精确 .patch 与 PyPI stub 日期 | 已检查 | 作为 W18 v0.20 重要修订，无 GPU 验证 |
| SRC-JAX | 旧周稿的兼容项触发。定点 [0.6.1](https://github.com/jax-ml/jax/releases/tag/jax-v0.6.1) 和 [tagged changelog](https://github.com/jax-ml/jax/blob/jax-v0.6.1/CHANGELOG.md#jax-061)，UTC 05-21 18:30:19，BJT 05-22 | 已检查 | `axis_size`、PartitionSpec 类型与 ShapeDtypeStruct 不可变是局部 API 版本事实，恢复 CUDA 版本检查不证运行。只记上述兼容变化 |
| SRC-DEEPEP | 05-24 SGLang 的具名 dispatcher 与 abort 变更触发，上游 [Releases](https://github.com/deepseek-ai/DeepEP/releases) 最早所见 09-16，查后端的 tag diff | 受阻 | 仅上游 05 月独立发布历史保留，SGLang 的宿主变化由 tag 可证 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | Releases 第 8 页四条，05-01 v0.2.0→05-23 v0.2.1→06-06 v0.3.0，逐读受影响 PR | 已检查 | 只限 v0.2.1 条件差额及兼容反侧 |
| 表外：[NVIDIA NVLink Fusion](https://developer.nvidia.com/blog/integrating-custom-compute-into-rack-scale-architecture-with-nvidia-nvlink-fusion/) | W20 具名交接，定点比较 Newsroom 与 NVIDIA 技术博客的公开日和两种接入拓扑 | 已检查 | 设计公告，合作方实现与运行证据未公开 |
| 表外：[Microsoft Build](https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/) | 旧账的 05-19 NLWeb 发布触发。查作者首发、Build 与现行参考实现。 | 已检查 | 项目早期与当前扩展分别解释。 |

## 3. 候选与判断

下表是需要新增审阅的周级材料。[已验收的日级候选、证据与书稿](./_sources/DAILY_REUSE.md)由各 Daily 承接。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Microsoft NLWeb](https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/) | 2025-05-19 | 站点在已发布语义数据上选择提供自然语言 MCP 查询；2+1+2=5 | 标准完成 | 仅报告：站点 POC 的查询与发布边界 |
| [GuardReasoner-VL](https://arxiv.org/html/2505.11049v1) | 2025-05-19 | 把图、文和图文输入下的请求与响应判定纳入训练并分开评测。2+1+2=5 | 深入完成 | 仅报告：Guard 的误判与输出 token 预算限这个 3B／7B 对照 |
| [Scaling Reasoning can Improve Factuality](https://arxiv.org/html/2505.11140v1) | 2025-05-19 | 以 Wikidata 路径约束训练 trace 并设无 KG 对照。2+1+2=5 | 标准完成 | 仅报告：六套 QA 的事实性指标限该实体判别与测试人口 |
| [Visual Planning](https://arxiv.org/html/2505.11409v1) | 2025-05-19 | 以连续自回归图像表征候选状态，用环境规则反馈推进、其他有效走法和无效动作。2+1+2=5 | 标准完成 | 仅报告：格子状态解析与最短轨迹对照限已知环境规则 |
| [Improving Assembly Code Performance with LLMs via RL](https://arxiv.org/html/2505.11480v1) | 2025-05-19 | 把编译、有限用例正确和相对 `GCC -O3` 性能逐级验证，通过全部测试后速度才进入终局奖励。2+1+2=5 | 标准完成 | 仅报告：通过测试才比较速度，受种子编译和本地硬件限制 |
| [Prime PCCL](https://www.primeintellect.ai/blog/pccl) | 2025-05-20 | 跨站 collective 分开接纳、同步和归约，上一轮状态发布权留给已有训练成员；2+2+3=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · 跨地域同步与状态](../../../../books/part-04-training-system/36-distributed-training.md#跨地域电力约束会把全局同步改成层级且有陈旧度的聚合) |
| [TensorRT-LLM v0.20.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc3) | 2025-05-20 | 重要修订：按具名 token 形状捕获部分执行图并更新预览依赖和 ABI，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Orthogonal Residual Updates](https://arxiv.org/html/2505.11881v1) | 2025-05-20 | 在保留旧状态加法的同时，对新写入减去沿该状态的投影。2+1+3=6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 · 尺度与几何](../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制) |
| [Low-Rank Clone](https://arxiv.org/html/2505.12781v1) | 2025-05-20 | 低秩投影从较强老师初始化学生，并给 attention/FFN activations 加对子层监督。2+1+2=5 | 标准完成 | 仅报告：同老师下激活匹配蒸馏，受注意力实现约束 |
| [FedSVD](https://arxiv.org/html/2505.12805v1) | 2025-05-20 | 减少 DP 噪声经不平衡因子相乘放大。2+2+2=6 | 标准完成 | 仅报告：客户端低秩基与隐私会计的局部效用 |
| [TarFlow GS-Jacobi](https://arxiv.org/html/2505.12849v1) | 2025-05-20 | 固定点用模块内并行更新、模块间逐段推进控制依赖。2+2+2=6 | 标准完成 | 仅报告：Flow 生成的固定点迭代对初始化和截断敏感 |
| [Neurosymbolic Diffusion Models](https://arxiv.org/html/2505.13138v1) | 2025-05-20 | 在程序约束对应的可行概念赋值上训练去掩码后验，使概念能联合表达。2+1+2=5 | 标准完成 | 仅报告：联合概念可行域有助具名 MNIST／程序人口 |
| [GUI grounding 自上而下合成](https://arxiv.org/pdf/2505.13227v1) | 2025-05-20 | 分别构造界面区域／组件结构和语言监督，分见真实 screen grounding 与完整交互效果。2+1+2=5 | 标准完成 | 仅报告：区域标签与模拟交互限定 GUI 数据补充结论 |
| [LatentSeek](https://arxiv.org/html/2505.13308v1) | 2025-05-20 | 在单题推理时优化隐表示，使用当前模型提供更新信号，和增加 text tokens 是不同预算。2+2+2=6 | 标准完成 | 仅报告：单题隐状态更新依赖数学验证和独立预算 |
| [Thinkless](https://arxiv.org/html/2505.13379v1) | 2025-05-20 | 再分开模式选择与具体 response 的 GRPO credit。2+2+2=6 | 标准完成 | 仅报告：长短模式信用拆分以小模型数学任务为界 |
| [CompeteSMoE](https://arxiv.org/html/2505.13380v1) | 2025-05-20 | 由部分 expert 计算反馈参与选择，额外候选计算换更具任务条件的路由。2+2+2=6 | 标准完成 | 仅报告：专家反馈路由尚缺实际稀疏执行收益 |
| [R3](https://arxiv.org/html/2505.13388v1) | 2025-05-20 | pointwise、pairwise、binary 共享显式 rubric 输入及理由输出，分报人校 trace 和 judge 分数。2+2+2=6 | 标准完成 | 仅报告：共享 rubric 消费可测，放行政策须独立见证 |
| [MM-PRM](https://arxiv.org/html/2505.13427v1) | 2025-05-20 | 把 rollout 后续成功率保留为软步骤标签，消费端编排跨多步分数。2+1+2=5 | 标准完成 | 仅报告：后续成功率依赖源 policy 和续采样 |
| [QZO](https://arxiv.org/html/2505.13430v1) | 2025-05-20 | 离散权重的训练通过量化 scale 接受连续扰动和更新，方向导数裁剪用于抑制方差。2+2+2=6 | 标准完成 | 仅报告：scale 更新的峰值显存和收敛时间要分量 |
| [Mistral Devstral](https://mistral.ai/news/devstral/) | 2025-05-21 | 同一 OpenHands 环境评估专项开放权重的代码任务，模型和工具链形成共同的部署边界；2+1+2=5 | 标准完成 | 仅报告：具名模型和脚手架对照 |
| [Vittle](https://arxiv.org/html/2505.13946v1) | 2025-05-21 | 以视觉及文字表示两份 KL 声明信息瓶颈。2+1+2=5 | 标准完成 | 仅报告：两侧 KL 的局部视觉扰动控制 |
| [Hallucination Tax](https://arxiv.org/html/2505.13988v1) | 2025-05-21 | 数学 RFT 除回答对错外，另测能否识别信息不足并正确拒答。2+2+2=6 | 深入完成 | 仅报告：合成数学中拒答与可答准确率须分量 |
| [UniVG-R1](https://arxiv.org/html/2505.14231v1) | 2025-05-21 | 以冷启动的多图 CoT 再用可验证 grounding reward 与经验难度分组。2+1+2=5 | 标准完成 | 仅报告：冷启动、grounding 及训练样本数分开归因 |
| [Visual-ARFT](https://arxiv.org/html/2505.14246v1) | 2025-05-21 | 把有无外部视觉操作和 final EM/F1 分开对照，工具成功、答案正确与底层执行权限各自验收。2+2+2=6 | 标准完成 | 仅报告：受限视觉操作与真实权限、最终答案分别验 |
| [Latent knowledge elicitation](https://arxiv.org/html/2505.14352v1) | 2025-05-21 | 限定在作者知道真实隐标签的人工构建模型，检查外显与内部诊断指标。2+1+2=5 | 深入完成 | 仅报告：已知隐标签的合成诊断限其人工设置 |
| [Distillation source matters](https://arxiv.org/html/2505.14464v1) | 2025-05-21 | 在共享 1.89M 查询上核老师轨迹的验证输出并同 Qwen2.5-32B 配方训练。2+2+2=6 | 标准完成 | 仅报告：教师轨迹验证率和路径风格混杂模型身份 |
| [Reasoning and confidence](https://arxiv.org/html/2505.14489v1) | 2025-05-21 | 将答案正确率、ECE、Brier、AUROC 与答后 verbal confidence 分开。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Self-Braking Tuning](https://arxiv.org/html/2505.14604v1) | 2025-05-21 | 将适于提前停止的可读边界写成训练监督，消融 step/token granularity、继续推理样本与停止信号阈值。2+1+2=5 | 标准完成 | 仅报告：停止监督的 token 节约限受测数学分布 |
| [Reward Reasoning Model](https://arxiv.org/html/2505.14674v1) | 2025-05-21 | pairwise reward 先推理后判，多候选通过比较路径把分数用于搜索。2+2+2=6 | 标准完成 | 仅报告：成对 reward 的位置与比较预算须控制 |
| [Transformers 4.52 系列](https://github.com/huggingface/transformers/releases/tag/v4.52.3) | 2025-05-22 | 4.52.3 补宿主已初始化 Torch distributed 时的 device 绑定；2+1+2=5 | 深入完成 | 已有覆盖：`TRAIN-TENSOR-PARALLEL` [对应章节](../../../../books/part-04-training-system/37-tensor-parallel.md) |
| [RL Tango](https://arxiv.org/html/2505.15034v1) | 2025-05-22 | 交替训练生成者与 verifier。2+2+2=6 | 标准完成 | 仅报告：验证器和生成器交替训练的局部对照 |
| [ReflAct](https://arxiv.org/html/2505.15182v1) | 2025-05-22 | 基于实际 state 和目标检查接续行动，将反思依赖的观测明确化。2+1+2=5 | 标准完成 | 仅报告：接续行动依赖实际观察和模拟环境状态 |
| [Web-Shepherd](https://arxiv.org/html/2505.15277v1) | 2025-05-22 | 目标先转换成 checklist，过程奖励按观测和动作的里程碑评分，区分 step accuracy、trajectory accuracy 与真实任务成功。2+2+2=6 | 标准完成 | 仅报告：过程与轨迹评分是分离的浏览器代理证据 |
| [When to Continue Thinking](https://arxiv.org/html/2505.15400v1) | 2025-05-22 | 短模式首先生成，允许在预算不足时重新进入思考，与请求开始只选一个模式有不同条件。2+2+2=6 | 标准完成 | 仅报告：生成中重新进思考模式的局部阈值 |
| [TAPO](https://arxiv.org/html/2505.15692v1) | 2025-05-22 | 训练中让外部思路同时参与 rollout 与信用分配。2+2+2=6 | 标准完成 | 仅报告：训练时指导信号的固定 rollout 对照 |
| [Keep Security](https://arxiv.org/html/2505.15805v1) | 2025-05-22 | 实际任务完成、安全性和授权范围共同测，正常文档也可能造成策略偏离。2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [ProxyV](https://arxiv.org/html/2505.15816v1) | 2025-05-22 | 早层用少量 proxy 替代高成本视觉运算，保留完整视觉 token 后用代理引导更新，和永久删除 token 不同。2+2+2=6 | 标准完成 | 仅报告：临时视觉 proxy 节约算力，文档切片退步 |
| [vLLM V0 deprecation RFC #18571](https://github.com/vllm-project/vllm/issues/18571) | 2025-05-23 | 冻结 V0 功能并以明确 feature/backend 清单管理迁移；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-VLLM` [对应章节](../../../../books/part-05-inference-system/50-vllm.md#v0-到-v1统一的是控制对象不是阶段物理特征) |
| [DeepSpeed v0.16.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.9) | 2025-05-23 | ZeRO-3 将 NVMe 分片状态物化后的读写接入 introspection API；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [对应章节](../../../../books/part-04-training-system/39-zero.md) |
| [Megatron Core 0.12.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.1) | 2025-05-23 | 重要修订：Llama4 MoE 改变激活与路由权重的组合路径，不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [对应章节](../../../../books/part-04-training-system/40-megatron.md) |
| [Dynamo v0.2.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.1) | 2025-05-23 | 重要修订：区分等待、执行请求与 TRT-LLM partial KV 索引资格，不重复评分。 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [对应章节](../../../../books/part-05-inference-system/52-dynamo.md) |
| [FoVer](https://arxiv.org/pdf/2505.15960v1) | 2025-05-23 | 从可形式验证的英语步骤构建标签，独立对照自动与人工判断、早期首错及 best-of-K 的计算用量。2+2+2=6 | 标准完成 | 仅报告：形式验证覆盖给定上下文的构造标签 |
| [Local Routing Consistency](https://arxiv.org/html/2505.16056v1) | 2025-05-23 | 区分可后验选择 best resident experts 的 SRP 和模拟每段 cache best hit 的 SCH。2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md#请求-locality-与-expert-placement-是两道决策) |
| [LLM Retraction](https://arxiv.org/html/2505.16170v1) | 2025-05-23 | 分别测检测到矛盾、继续生成与明确承认错误。2+1+2=5 | 标准完成 | 仅报告：识别矛盾与公开撤回在受测模型中分离 |
| [QuickVideo](https://arxiv.org/html/2505.16175v1) | 2025-05-23 | CPU 并行按可解码间隔读取视频，GPU 以组式 prefill 和近似 KV 选择流水。2+2+2=6 | 标准完成 | 仅报告：CPU／GPU 视频流水受视频长短与采样影响 |
| [VLM-R3](https://arxiv.org/html/2505.16192v1) | 2025-05-23 | 动态 region tool 查询使新图证改变后续轨迹，区分原有视觉信息、迭代观察和 RL 的训练状态。2+1+2=5 | 标准完成 | 仅报告：区域观察、视觉榜分与执行权限分别验 |
| [AudioTrust](https://arxiv.org/html/2505.16211v1) | 2025-05-23 | 将音频模型的多个风险人口按 modality、可观察输出与判别目标分开。2+1+2=5 | 深入完成 | 仅报告：音频防御随模态和判定任务改变 |
| [SpatialScore](https://arxiv.org/html/2505.17012v1) | 2025-05-23 | 分认多视图评价与空间工具面，Plan-Execute 与 ReAct 有不同工具预算。2+1+2=5 | 标准完成 | 仅报告：空间评价按几何任务与工具预算分账 |
| [SGLang 0.4.6.post5](https://pypi.org/project/sglang/0.4.6.post5/) | 2025-05-24 | 重要修订：P/D transfer 失败由明确请求终态消费并增加受限输出状态，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [对应章节](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |

## 4. 证据与知识整合

[llm-d 日级证据](../../05/21/README.md#llm-d-kubernetes-native-distributed-inferencing)已核 endpoint 选择、worker 与 connector 分工。其对照受硬件、prefix 人口与目标边界影响。[Claude 4](../../05/24/README.md#introducing-claude-4)及 [Responses API](../../05/23/README.md#responses-api开发者社区功能公告)分别沿定时发布和官方能力公告收据，模型未披露机制不进入分析。日级书稿改动按已有独立写后结论复用。

### [Microsoft NLWeb](https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/)

旧稿地址由官方 Microsoft Source 重新定位。05-19 的发稿及 Microsoft Build 官方总公告同日，采用作者给出的公开日。首发的具体部署选择是在站点的 Schema.org/RSS 上同时给人提供自然语言界面，并为机器提供站点自己启用的 MCP `ask` 入口。站点自身的发布选择仍决定这里能查询什么。当前 NLWeb `main` 仅支持实现存在，近期规格中的 A2A、异步 promise 或 action 模式不倒写为 05-19 的特性。以 Proof of Concept 为限，实际认证、文档权限传播、可信网页与结果准确率均缺生产对照。`2+1+2=5`，标准，仅报告部署模式。 [作者证据及范围](./_sources/WEEKLY_ORG.md#microsoft-nlweb)

### [GuardReasoner-VL](https://arxiv.org/html/2505.11049v1)

§2.1–2.3、§3.1–3.3 与 Table 3，把图、文和图文输入下的请求与响应判定纳入训练并分开评测。Eco 变体以少 12.20%／13.56% 输出 token 换 3B／7B 平均 F1 相对下降 0.48%／1.42%。消融中单用图片训练使文本任务退步，输出 token 也不是服务延迟或部署误放行率。

### [Scaling Reasoning can Improve Factuality](https://arxiv.org/html/2505.11140v1)

§§2.1–2.2、3.2、4.1–4.2，以 Wikidata 路径约束训练 trace 并设无 KG 对照。在线推理不重新检索这些训练证据。作者六套 QA 用模型判断实体等价并报告部分近似问题重合。32B 的任何样本答对 `any@k` 随采样增加，实际多数投票 `consensus@k` 约 k=2 后转弱。已测约 2K token 平台只属两种 32B 配方。

### [Visual Planning](https://arxiv.org/html/2505.11409v1)

§§2.1–2.3、3–4，以连续自回归图像表征候选状态，用环境规则反馈推进、其他有效走法和无效动作。三套格子任务分报最短参考匹配与正确前缀，误差另区分合规但非最短与违反约束。基于离散状态与规则提取，不等同真实机器人进度。

### [Improving Assembly Code Performance with LLMs via RL](https://arxiv.org/html/2505.11480v1)

§§3.1–3.3、5.1–5.3，把编译、有限用例正确和相对 `GCC -O3` 性能逐级验证，通过全部测试后速度才进入终局奖励。Table 3 稀疏奖励在该种子设置更强，Table 4 无种子时微调模型的编译与测试通过率从 96% 降到 0%。用例与单一架构环境限定结论。

### [Prime PCCL](https://www.primeintellect.ai/blog/pccl)

05-20 作者公告。论文 `2505.14065v1` 后续作为同一家族的设计与实测正文，区别于 W18 另一 PCCL 缩写。§2.3～2.6 的 coordinator 分开注册、正式接纳、共享状态同步、按 tag 的 collective 进度。从已接纳成员批准变更，失败可取消本轮并由应用调整参与者重试。§3.3.1 以已有训练成员对上一轮尚未消费的 outer update 保持发布权，用两次同步解决新成员漏过的进度。新成员人数更大时，普通 popular hash 会选择错误版本。此处同一 communicator 的成员重配置与在途 collective 的边界取 prose 限定，Algorithm 4 对第二次同步与下一轮 async launch 的印式顺序不用于一般执行证明。§2.6.1 的约八小时 CI 反复启动/杀死 peer 是受测环境的协议压力。§6 WAN 字节吞吐取决于实际多条 TCP 连接、节点、链路和量化，无法作为统一到账训练吞吐或生产故障保证。`2+2+3=7` 深入。Ch36 只整合成员加入、两次同步和旧状态写权限，独立写后已通过。 [作者证据及范围](./_sources/WEEKLY_ORG.md#prime-pccl)

### [TensorRT-LLM v0.20.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc3)

#3804 把可捕获分段固定在 token/count shape 和 CUDA graph 配置，无法选到对应 entry 时保留普通执行。可捕获范围取决于该配置与已捕获的 token shapes。tag notes 还调整 TRT 10.10.0、CUDA 12.9、公开 PyTorch 2.7 与 pre-built wheel CXX11 ABI。核了 rc2、rc3 与具体 patch，在 W18 0.20 family 深审 preview 变化，不重复计分。Ch49 已承载 shape 与设备执行状态的机械验证。[rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc3) · [rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc2) · [#3804](https://github.com/NVIDIA/TensorRT-LLM/pull/3804) · [PyPI](https://pypi.org/pypi/tensorrt-llm/0.20.0rc3/json) [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)

### [Orthogonal Residual Updates](https://arxiv.org/html/2505.11881v1)

§3.1–3.4、Eq.3–6、算法 1／2、§4 Table 2／3。在保留旧状态加法的同时，对新写入减去沿该状态的投影。`ε > 0` 仍留径向余量，投影导数仍进入完整 Jacobian。逐 token／逐样本归约成本单独验证。Table 2 受限 ViT／ResNetV2 图片分类、验证 epoch 选择与退步切片，Table 3 不支持现成 checkpoint 无条件互换。

### [Low-Rank Clone](https://arxiv.org/html/2505.12781v1)

§3.1–3.2、§4.1–4.5，低秩投影从较强老师初始化学生，并给 attention/FFN activations 加对子层监督。Table／消融把初始化和激活 clone 分开，同老师 2.5B token 的受测控制比不同模型的全量预训练对照更有归因力，FlashAttention 是否可用改变老师开销。

### [FedSVD](https://arxiv.org/html/2505.12805v1)

§2.2、§3.1–3.3 把 LoRA 低秩两因子里可训练的一端与 round-level 基变化分开，减少 DP 噪声经不平衡因子相乘放大。具名 GLUE 模型、会计与客户端设置限制结论，随机固定正交初始化单列。

### [TarFlow GS-Jacobi](https://arxiv.org/html/2505.12849v1)

§3.1–3.4／§4，固定点用模块内并行更新、模块间逐段推进控制依赖。图片初始化不是通用的，Img64 两模型的零起点会退化。数据集、flow block 和 iteration 截断共同决定 FID 与时间。

### [Neurosymbolic Diffusion Models](https://arxiv.org/html/2505.13138v1)

§3.1–3.5／§4，在程序约束对应的可行概念赋值上训练去掩码后验，使概念能联合表达。reasoning shortcut 与 IID/OOD 及可扩展性分别度量。受测 MNIST/program 人口，无法验证任意任务程序或真实开放模型置信度。

### [GUI grounding 自上而下合成](https://arxiv.org/pdf/2505.13227v1)

PDF §2–4、Tables 1–3，分别构造界面区域／组件结构和语言监督，分见真实 screen grounding 与完整交互效果。合成标签、模型基线与具体 Android/Web 环境要绑定，数据扩充不能认证实机权限或任务完成。

### [LatentSeek](https://arxiv.org/html/2505.13308v1)

§2、§3.1–3.5，在单题推理时优化隐表示，使用当前模型提供更新信号，和增加 text tokens 是不同预算。另有使用正确答案的 perfect sparse reward 实验，只是 oracle 分支。Llama 3.1 8B 数学结果不许诺开放任务推理或计算收益。

### [Thinkless](https://arxiv.org/html/2505.13379v1)

§3.1–3.2、§4.1–4.4 先蒸馏长短两种模式，再分开模式选择与具体 response 的 GRPO credit。Figure 3 标准 GRPO 会模式塌缩，1.5B 数学任务的 token 数不授端到端 latency。

### [CompeteSMoE](https://arxiv.org/html/2505.13380v1)

§3–5，由部分 expert 计算反馈参与选择，额外候选计算换更具任务条件的路由。理论保证只在文中可识别性与非线性假设下，Table 3 改 top-k 可见局部配置取舍。

### [R3](https://arxiv.org/html/2505.13388v1)

§3.1–3.5、§4，pointwise、pairwise、binary 共享显式 rubric 输入及理由输出，分报人校 trace 和 judge 分数。目标 rubric 的合成与测试迁移不能把一组人工一致性推成真实领域政策审批。

### [MM-PRM](https://arxiv.org/html/2505.13427v1)

§3.2–3.4 和 §4–5，把 rollout 后续成功率保留为软步骤标签，消费端编排跨多步分数。软标签和 aggregator 对照保留，MC continuation 与源 policy 依赖，不能等同步骤真值。

### [QZO](https://arxiv.org/html/2505.13430v1)

§3.2、§4.1–4.2，离散权重的训练通过量化 scale 接受连续扰动和更新，方向导数裁剪用于抑制方差。4-bit GPTQ 约 7B、2-bit AQLM 13B 分账，前 100 步峰值和真实收敛时间分开。

### [Mistral Devstral](https://mistral.ai/news/devstral/)

官方公告 05-21，模型卡原历史 commit `887d1e7cade0` 为 UTC `2025-05-21T14:56:45Z`，支持同一北京时间日期的卡版本。模型为 Mistral Small 3.1 的专门适配，移除 vision encoder 并保留 128K 声明上限。精确 2505 模型卡 Table 以 OpenHands 运行同一 SWE-bench Verified 给 Devstral 46.8%。同一 scaffold 的其他模型与不同 scaffold 的总榜分开，研发方的 compare 支持可部署模型＋harness 的边界。量化、真实上下文占用和设备响应未披露可比对照，保留不运行作者代码及任意任务程序安全性的范围。`2+1+2=5`，标准，具体开放配置仅报告，既有系统设计把模型、可执行环境及 evaluator 分开。 [作者证据及范围](./_sources/WEEKLY_ORG.md#mistral-devstral)

### [Vittle](https://arxiv.org/html/2505.13946v1)

§3.2–3.4、§4.1–4.2，以视觉及文字表示两份 KL 声明信息瓶颈。9 种视觉扰动与清洁人口分测，主要 LLaVA 1.5/Vicuna 7B，测得鲁棒性不证任意 OOD、表示保真或攻击防护。

### [Hallucination Tax](https://arxiv.org/html/2505.13988v1)

§3–6、Table 2，数学 RFT 除回答对错外，另测能否识别信息不足并正确拒答。10% 等规模替换的 SUM 分支有受测恢复，保可回答准确率和多个拒答基线，合成题和 PPO 实验不认证所有任务安全。

### [UniVG-R1](https://arxiv.org/html/2505.14231v1)

§3.2–3.4／§4.3，以冷启动的多图 CoT 再用可验证 grounding reward 与经验难度分组。同 21k 数据比较下 pure RL 弱于 CoT-SFT，后续 90k+10k 不与同数据比较混计。

### [Visual-ARFT](https://arxiv.org/html/2505.14246v1)

§3.2／§5.1–5.2，把有无外部视觉操作和 final EM/F1 分开对照，工具成功、答案正确与底层执行权限各自验收。MAT-Coding 与 MAT-Search 用不同任务及 reward，对照限 Qwen2.5-VL，均值不能保证真实任务权限。

### [Latent knowledge elicitation](https://arxiv.org/html/2505.14352v1)

§4–5，限定在作者知道真实隐标签的人工构建模型，检查外显与内部诊断指标。Toy success 不证普遍可检测隐瞒或真实模型的意图，不采信息提取细节。

### [Distillation source matters](https://arxiv.org/html/2505.14464v1)

§2.2–2.3 和 §3–4，在共享 1.89M 查询上核老师轨迹的验证输出并同 Qwen2.5-32B 配方训练。正确轨迹仍有来源和风格差，老师产出的长度／验证后覆盖不等预算，也不能单独因果归给模型身份。

### [Reasoning and confidence](https://arxiv.org/html/2505.14489v1)

§3–5、Tables 1/9，将答案正确率、ECE、Brier、AUROC 与答后 verbal confidence 分开。在知识类和推理类设置分别看截断/替换 reasoning，收益随任务和测试采样变化。

### [Self-Braking Tuning](https://arxiv.org/html/2505.14604v1)

§2–4，将适于提前停止的可读边界写成训练监督，消融 step/token granularity、继续推理样本与停止信号阈值。7B/1.5B 数学结果中输出 token 与每题 accuracy 分账，不推真实服务 SLO。

### [Reward Reasoning Model](https://arxiv.org/html/2505.14674v1)

§3.1–3.3／§4.4–4.7，pairwise reward 先推理后判，多候选通过比较路径把分数用于搜索。顺序、测试预算和奖励准确率与 policy 改进必须分别测，单一随机置换不等稳健奖励。

### [Transformers 4.52 系列](https://github.com/huggingface/transformers/releases/tag/v4.52.3)

稳定 line 的 PyPI 4.52.0/4.52.1、.2 同为 BJT 05-21，.3 05-22。五个 W19 preview 的模型架构沿前事件；本周采用 .3 #38294 纠正宿主已初始化 `torch.distributed` 时本地 non-CPU device，仍要求宿主环境提供正确 `LOCAL_RANK`，不授跨 backend 兼容。4.52.1 的源解析安全修正只按防御性依赖规则报告，未复现问题。`2+1+2=5`，深审兼容／安全边界，Ch37 已有物理 placement 与 process group 分责。[4.52.1](https://github.com/huggingface/transformers/releases/tag/v4.52.1) · [4.52.2](https://github.com/huggingface/transformers/releases/tag/v4.52.2) · [4.52.3](https://github.com/huggingface/transformers/releases/tag/v4.52.3) · [TP #38294](https://github.com/huggingface/transformers/pull/38294) [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)

### [RL Tango](https://arxiv.org/html/2505.15034v1)

§3.2／§4.1–4.3，交替训练生成者与 verifier。固定验证器对照与金标步骤的小型合成分析各说一件事，不能把相互提升称为新分布上 reward 永不退化。

### [ReflAct](https://arxiv.org/html/2505.15182v1)

§3–4、§6，基于实际 state 和目标检查接续行动，将反思依赖的观测明确化。ALFWorld、ScienceWorld、Jericho 与消融的 prompt/可观察状态是边界，不能推出真实工具执行自主性。

### [Web-Shepherd](https://arxiv.org/html/2505.15277v1)

§§4–7，目标先转换成 checklist，过程奖励按观测和动作的里程碑评分，区分 step accuracy、trajectory accuracy 与真实任务成功。WebRewardBench 与 BrowserGym 的成本来自具名 evaluator、候选和观察模态，未证权限与交易安全。

### [When to Continue Thinking](https://arxiv.org/html/2505.15400v1)

§2／§3.1–3.4，短模式首先生成，允许在预算不足时重新进入思考，与请求开始只选一个模式有不同条件。阈值与作者模型实验决定 token/accuracy，No-Think 仍可能嵌入文字推理。

### [TAPO](https://arxiv.org/html/2505.15692v1)

§3–4.3，训练中让外部思路同时参与 rollout 与信用分配。Figure 6 固定总 rollout 比指导人口，未获得多个可控条件之外的持出因果结论；真实推理不需要依赖同一外部指导器。

### [Keep Security](https://arxiv.org/html/2505.15805v1)

§2.3–2.5、§3 防御结果，实际任务完成、安全性和授权范围共同测，正常文档也可能造成策略偏离。用 QMSum 构造的评价和作者标注方式限定结论。不复述攻击配置。

### [ProxyV](https://arxiv.org/html/2505.15816v1)

§3.1–3.3，早层用少量 proxy 替代高成本视觉运算，保留完整视觉 token 后用代理引导更新，和永久删除 token 不同。Table 5 的文档 BLEU 0.7991→0.7923 保留反侧，不授信息全保、准确率普遍提升或代码已运行。

### [vLLM V0 deprecation RFC #18571](https://github.com/vllm-project/vllm/issues/18571)

GitHub 原件 embedded issue 为 05-22T21:45:16Z，后续编辑与评论为不同记录。维护者宣布冻结新增功能，并拟按迁移条件移除 V0。待迁移项明确含 logits processor 新 API、OpenTelemetry 与指定后端。模型/硬件/功能失配影响能否升级，某项在原计划中暂弃或永弃的分类也只是 RFC 时点。拟议 CI 费用下降不作为实测。`2+2+2=6`，深入。Ch50 已覆盖 V0 旧硬件回退和引擎/runner 区分。 [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)

### [DeepSpeed v0.16.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.9)

#7046 在 ZeRO-3 optimizer/NVMe offload 下扩展安全的全局／局部 getter 和 setter 对照，必须让 swap buffers 和读写完成符合 state 生命周期。返回 tensor 在 accelerator 上，不把 NVMe 存储等同 CPU 可直接访问或无 IO。Suite 参数化 NVMe，非 stage 3 跳过。05-20 v0.16.8 #7265 的 dequantizer 和 FP8 GEMM 改动是独立局部维护，未有同预算质量对照，保存关闭事实。`2+2+2=6`，深入，Ch39 已区分 live shard、持久存储与 materialization。[0.16.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.9) · [ZeRO #7046](https://github.com/deepspeedai/DeepSpeed/pull/7046) · [0.16.8](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.8) · [FP8 #7265](https://github.com/deepspeedai/DeepSpeed/pull/7265) [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)

### [Megatron Core 0.12.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.1)

release 09:54:23Z 与 first PyPI 09:54:23.513278Z。`core_v0.12.0...core_v0.12.1.patch` 有 13 个提交。#04 的 TP 与 shared expert overlap 修改在 #05 回退。#12 给 Llama4 所需 MoE 激活/路由行为，#13 调整 TE 断言。分发和 unpermute 的 router 权重应用位置必须与 expert kernel 一致，不能把版本通过推成所有新组合支持。是 W19 0.12 GA 产品线的重要兼容修订，不重复评分。Ch40/Ch36 已承载并行与路由配置的边界。[正式 tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.1) · [差分](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.12.0...core_v0.12.1.patch) [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)

### [Dynamo v0.2.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.1)

#989 用 pending/waiting 人口代替 active 请求数的归一化，保留 KV/占用信号。#866 将 TRT-LLM cache events 接到 Python bindings，未写入 router 的 partial block 不应产生普通可命中或移除事件。该示例注释明确部分 disagg KV 路径可出现零 prefix hits，真实路由能力仍需对照；实际部署体系不能用 producer 所见事件直接证明目标副本真实匹配。W18 Dynamo v0.2.0 家族重要修订，不重复评分。Ch52 现有 KV 路由与滞后公开状态的验证边界。[v0.2.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.1) · [#866](https://github.com/ai-dynamo/dynamo/pull/866) · [#989](https://github.com/ai-dynamo/dynamo/pull/989) [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)

### [FoVer](https://arxiv.org/pdf/2505.15960v1)

v1 PDF §3.1–3.2、§4.1–4.5，从可形式验证的英语步骤构建标签，独立对照自动与人工判断、早期首错及 best-of-K 的计算用量。规则标签只认证附有给定上下文的形式命题，未证明开放语言步骤正确。

### [Local Routing Consistency](https://arxiv.org/html/2505.16056v1)

§§2.3–5，区分可后验选择 best resident experts 的 SRP 和模拟每段 cache best hit 的 SCH。稀疏度相近的 checkpoint 也有跨域差，局部命中率不能代端到端 PCIe/offload 延迟。

### [LLM Retraction](https://arxiv.org/html/2505.16170v1)

§§3–7，分别测检测到矛盾、继续生成与明确承认错误。受控内部诊断影响终止或按评价定义的 retraction，但不证用户可依赖内在 truth meter，模型特定标签也受基座限制。

### [QuickVideo](https://arxiv.org/html/2505.16175v1)

§3.1–3.3、§4.1–4.3、Appendix A，CPU 并行按可解码间隔读取视频，GPU 以组式 prefill 和近似 KV 选择流水。短视频、稀疏帧采样和长视频的反侧各异，20 秒只是指定 Qwen2.5-VL-7B 流水的大段视频结果。

### [VLM-R3](https://arxiv.org/html/2505.16192v1)

§§3.1–3.3、§4.4–4.5，动态 region tool 查询使新图证改变后续轨迹，区分原有视觉信息、迭代观察和 RL 的训练状态。公开多模态榜与区域定位准确、实际工具权限各自验。

### [AudioTrust](https://arxiv.org/html/2505.16211v1)

§§2–7 的高层数据与防御结果，将音频模型的多个风险人口按 modality、可观察输出与判别目标分开。直接套文本指标无法认证音频落地，单一音频数据或代理评判仍不能确认实际隐私和信任。

### [SpatialScore](https://arxiv.org/html/2505.17012v1)

§§3–4，分认多视图评价与空间工具面，Plan-Execute 与 ReAct 有不同工具预算。保几何/尺度误差和跨 benchmark 迁移区别，未经证实的版本、空间能力排行榜和不受控调用不作为落地结论。

### [SGLang 0.4.6.post5](https://pypi.org/project/sglang/0.4.6.post5/)

Wheel `2025-05-24T07:48:27.147373Z`。post4→post5 从 #6504 的显式 fail/abort 路径推进到 #6535 的失败处理，#6558 有失败测试。P/D 传输失败应转成 owner 可清理的请求终态，成功保留由 #6507、#6560 扩出的 speculative/structured output 状态资格。测试只限对应路径，不许诺任意组合的故障恢复。不重复评分，Ch55 在途状态与 abort/ready 分责已有覆盖。[精确包](https://pypi.org/pypi/sglang/0.4.6.post5/json) · [差分](https://github.com/sgl-project/sglang/compare/v0.4.6.post4...v0.4.6.post5.patch) · [#6504](https://github.com/sgl-project/sglang/pull/6504) · [#6535](https://github.com/sgl-project/sglang/pull/6535) · [#6558](https://github.com/sgl-project/sglang/pull/6558) [工程原件及定点范围](./_sources/WEEKLY_PROJECTS.md#受影响事件)


## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。只在各项恢复条件满足时定点重开。

- Daily 历史目录、日期争议与停查见 [七份原记录](./_sources/DAILY_REUSE.md)。混元整源及指定 Google OpenReview 同族继续隔离。Ai2 的缺口是当时论文目录，Reflection、Thinking Machines、EverMind 的现有历史档案晚于目标周。仅以实际同期机构原件重开。DeepEP 本窗独立发布史缺可判时间的上游原件，已有宿主差分单独采用。
- 旧稿相对 Daily 的身份、日期与版本隔离集中于 BAGEL、OCR Heads、潜在停查同族及未唯一辨认的旧索引项。各个排除、限制及重开条件见 [旧稿差额](./_sources/ARCHIVE_DELTA.md#关闭与隔离)。这些外部保留项不支持证据采用、书稿或覆盖保证。
- 窗外：旧账 24 个精确论文的最早公告界落在 05-26 或以后，见 [日期字段](./_sources/ARCHIVE_EXACT_DATES.json.gz)，按真实归属处理。
- W20 具名交接中的 NVLink Fusion 是 05-19 可落日的设计公告，CPU 一致性接入和 ASIC scale-up 分属两条合作路径。合作方互操作协议、性能或运行经验公开时再判断技术增量。 [定点关闭原件](./_sources/WEEKLY_PROJECTS.md#w20-交接关闭)

## 6. 复核

复核者：`/root`（独立于本周报告作者）

结论：通过

核对七份 Daily 的实际窗口与 283 个既有逐日键、51 行来源范围和定点停止位置、49 个增量候选及全部 Books 处置。逐项核正文命题与具名原件，39 个论文以 exact-v1 对应章节核证据，10 个机构及工程事件按发布、版本文件和定点差分检查。安全与反证着重查阈值误判、任务真实成功和判分权限，未采用攻击执行方法。分层核对旧稿明确排除的专项科学、任务基准、混淆版本、重复与暂停，同类其他明确排除以原筛选为限。独立复核补回 W20 交接的五份精确论文，并确认 05-19 NVLink Fusion 作者公告只是两条集成路线和生态事实。

Books 写后查 Ch36 的 PCCL 上一轮发布权和 Ch17 的残差写入几何。Ch36 保留会员变化与状态同步边界，Ch17 区分加法恒等项、投影导数与图像分类的被测范围。两文件的既有索引对象均核对。外部保留项按 §5 独立隔离。V3 格式校验、19 个日期测试、143 个报告校验测试、86 个本地链接及工作树和索引空白检查通过。
