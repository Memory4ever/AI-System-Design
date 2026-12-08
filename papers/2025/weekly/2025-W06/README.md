# Weekly Research — 2025-W06

**规范：** V3
**窗口：** 2025-02-02 ～ 2025-02-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T10:02:20+08:00

## 1. 结论

本周最清楚的增量不只是模型指标，而是系统必须明确**什么可交付、谁拥有状态、何时才有资格复用**。openpi 公开了不同动作解码路径的可用物料，但没有取消目标机体校准；SYNTHETIC-1 把题目、验证器与后续轨迹分开，任务数不代表验证轨迹数。Ray、vLLM、SGLang 与 Gateway Inference Extension 则分别显露了应用 batch 取消、逐序列 logits 后处理、多 LoRA 执行和副本选择的责任边界，不从源码或发布公告推导端到端性能。

本窗 §3 列出 30 个唯一家族，完成 9 项深入、21 项标准审阅；独立审阅发现漏入的 ÉCLAIR 已补，不叠加 Daily 候选数。七份 Daily 已按标题、窗口和 §6 核对，现成证据只在 §4 做综合。`2040758` 的旧稿从 02-03 到 02-09，旧数目、评分和完成结论均不继承。Ch42 与 Ch24 的两处实际写入已由非写入者核对正文、邻接与原件；外部保留仍按 §5 隔离，不作为完整覆盖。

## 2. 来源覆盖

[七份 Daily 与原件索引](./_sources/DAILY_REUSE.md)逐项链接 Daily 的 §2、原始发现记录和实际 §6；[机构](./_sources/WEEKLY_ORG.md)、[工程](./_sources/WEEKLY_PROJECTS.md)和[旧稿具名日期](./_sources/LEGACY_DATES.md)记录新增检索边界。所有日期若无另标均为北京时间。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 日源复用；02-03 Deep Research 见 [02-04 Daily](../../02/04/README.md#2-来源覆盖)。 | 已检查 | 无 |
| SRC-ANTHROPIC | 日源复用；仅对 [Constitutional Classifiers](../../02/04/README.md#5-缺口与下一步)定点复算登记及公告，作者页日期与存档为另外的可见证据。 | 受阻 | 精确公开日仍有冲突；不采实验作防护保证。 |
| SRC-GOOGLE-AI | 日源复用；02-06 Gemini API 首发采用 [02-07 Daily](../../02/07/README.md#2-来源覆盖)实际原件。 | 受阻 | 单一家族依授权暂停，其他家族不受影响。 |
| SRC-META-AI | 日源复用，并对 [02-05 Daily](../../02/05/README.md#5-缺口与下一步) 的具名保留找回 Frontier AI Framework v1.1 官方文件同期捕获。 | 已检查 | 发布日期由公告；02-13 PDF 存档不证明发布日逐字版或实际采用。 |
| SRC-QWEN | 日源复用；各日报按作者官方条目、既有首发和关联制品区分。 | 已检查 | 无 |
| SRC-DEEPSEEK | 日源复用；沿实际日报的首发与资产边界。 | 已检查 | 无 |
| SRC-MOONSHOT | 日源复用官方文章与定点仓库变更；不将仓库任意提交当研究发布。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 日报记用户暂停整源及关联材料；没有访问、重试、替代、镜像或补证。 | 受阻 | 执行授权，不是网络失败或零命中。 |
| SRC-ZAI | 七份 Daily 的 Research、发布边界、具名 GLM 查阅，追加本窗主题定向确认。 | 受阻 | 当前历史目录范围未覆盖 02-02～08；不可从具名仓库推出全覆盖。 |
| SRC-BYTEDANCE-SEED | 日源复用；CTRL 依 [02-08 Daily](../../02/08/README.md#3-候选与判断)，不沿用原机构目录日期。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 日源复用技术博客与作者仓库限定切面。 | 已检查 | 现代站点不能恢复逐日历史，限仅实际可见与具名切片。 |
| SRC-XIAOMI-MIMO | 日源复用其机构、项目存在与目标日期边界；本窗早于公开 MiMo 技术源。 | 不适用 | 无 |
| SRC-MINIMAX | 日源复用，限日报报告的官方研究、发布与仓库切面。 | 已检查 | 现站不证明早期历史全集，限实际可见主题。 |
| SRC-ARXIV | 七份日源的官方分节、题摘与精确版本；只对已具名缺口及 Git 旧稿差额复算，不重扫日组、不用 Catchup。 | 受阻 | 分节缺失、个别身份/日期差额分开，见 §5。 |
| SRC-MISTRAL | News 主题/日期查询至 [02-06 Le Chat](https://mistral.ai/news/all-new-le-chat/)原文；公开功能和速度宣传未披露可审执行机制。 | 已检查 | 搜索型补查不代表恢复原 News 全量列表。 |
| SRC-AI2 | Papers 年份型目录与[二月新闻通讯](https://allenai.org/newsletters/2025-02-newsletter)追到 Tülu 3 405B、ScholarQA 和 DSRI 原始日期。 | 已检查 | 具名事件窗外；目录不提供全量逐日字段。 |
| SRC-BLACK-FOREST-LABS | Research 时间卡和图像主线目标窗定向查询；所见最早 2025 技术为 05-29 Kontext。 | 已检查 | 可见 Research 切片。 |
| SRC-PHYSICAL-INTELLIGENCE | 官方日期卡 01-16→[02-04 openpi](https://www.pi.website/blog/openpi)→02-26；核 Checkpoints、原代码入口、硬件边界。 | 已检查 | 无 |
| SRC-WORLD-LABS | 官网 Research & Insights 可见日期链跨越 2024-12-02 至 2025-09-16。 | 已检查 | 无本窗技术卡，不扩称全机构。 |
| SRC-SSI | Updates 到 2025-07-03，主页是公司使命。 | 已检查 | 可见公开目录不是技术工作全量。 |
| SRC-REFLECTION-AI | Blog + News 可见模型、RL、Agent 目录在本窗之后。 | 受阻 | 尚无 02-02～08 的可追溯旧目录或具名技术原件。 |
| SRC-AMI-LABS | 官方 Updates 首载 2026-03-10 launch。 | 不适用 | 该来源尚未公开成立。 |
| SRC-THINKING-MACHINES | Connectionism 可见日期末端 2025-09-10，News 2025-10-01。 | 受阻 | 可见端点晚于本窗，不据此推成立或当窗完整覆盖，需同期官方日期档。 |
| SRC-PRIME-INTELLECT | Blog 01-28→[02-06 SYNTHETIC-1](https://www.primeintellect.ai/blog/synthetic-1)→02-20，核任务、验证器与异步库。 | 已检查 | 无 |
| SRC-SAKANA-AI | 官方博客 01-30 日文 TAID 附近至 02-25 英文消息。 | 已检查 | 日期卡的技术切片。 |
| SRC-RECURSIVE | Recent Stories 与 Updates 的公开启动为 2026-05。 | 不适用 | 目标周早于来源公开启动。 |
| SRC-MIND-LAB | 当前原站 Publications/Updates 的有日最早项均晚于目标窗。 | 不适用 | 目标周早于该研究入口公开可见期。 |
| SRC-SAND-AI | Org 指向 MAGI-1 / MagiAttention，公开记录首批均 2025-04。 | 不适用 | 本窗尚未有这两个具名研究入口。 |
| SRC-EVERMIND | EverCore 主页、Blogs、EverOS Releases 的最早可见内容晚于本窗。 | 受阻 | 当前材料不能推断同期有无公开研究；未取到同窗原件。 |
| SRC-METR | Updates 01-17→02-08 政策索引→03-11，Research 02-12 DeepSeek-V3 在窗外。 | 已检查 | 02-08 索引不是新的实测，也不为其他机构文件签证。 |
| SRC-PYTORCH | 2.6.0→2.7.0 与 52 个实际分发版本，切在相邻公开稳定版。 | 已检查 | nightly 不作完整枚举。 |
| SRC-MEGATRON-LM | 完整 Release API 页一 53 项、无后页；最接近 core_r0.9.0→core_r0.10.0。 | 已检查 | 无 |
| SRC-DEEPSPEED | 0.16.3→0.16.4 官方发行，137 个有文件 PyPI 版本。 | 已检查 | Release API 页一 403，不称全 tag 覆盖。 |
| SRC-VERL | Release API 不可访问；0.1→0.2 的 PyPI 历史切面。 | 受阻 | GitHub 未打包 release 的日期段不能由 PyPI 证明。 |
| SRC-VLLM | 精确 v0.7.1/v0.7.2 tag、发行说明、分发及对应实现对照。 | 已检查 | 未运行项目或评测。 |
| SRC-SGLANG | post1→post2→post3→post4 的分发边界；前三个 wheel 逐一核哈希并比较包体。 | 已检查 | GitHub Release API 历史页不可得，包体界限不等同全分支。 |
| SRC-TRITON-LANGUAGE | 官方 3.2.0→3.3.0 与 23 个有文件的 PyPI 版本。 | 已检查 | 不全扫普通提交。 |
| SRC-FLASHINFER | GitHub API 历史页 403；0.2.0.post2→0.2.1 以及 PyPI 126 个分发版本。 | 已检查 | 分发没有本窗新版本；未公开 tag 不由此证明。 |
| SRC-NCCL | 2.24.3-1→2.25.1-1→2.26.2-1 tag 和 NVIDIA release 文档边界。 | 已检查 | 无 |
| SRC-HF-TRANSFORMERS | 官方 v4.48.3 patch 发布及 4.48.2/4.49.0 边界，核确版 Llama RoPE 恢复和 Trainer 调用契约。 | 已检查 | 普通兼容性无新设计主张；未运行目标模型/训练。 |
| SRC-KSERVE | 官版 0.14.1→0.15.0 + 版本发布说明，独立 Gateway 源另记。 | 已检查 | 稳定版覆盖，不推 GitHub 所有提交。 |
| SRC-RAY | 2.42.0→2.42.1 release 边界；2.42.0 精确版本的 `replica.py` 与 `batching.py`。 | 已检查 | 未运行、不验证所有取消组合。 |
| SRC-MCP | 官方 2024-11-05→2025-03-26 规范与 Releases，SDK 和协议分开。 | 已检查 | 无新增当窗规范。 |
| SRC-OPENREVIEW | 只核 RandLoRA 与 Analytic-Precond 具名早稿，后者 ICLR 正式论文可读。 | 受阻 | 早期同核心 OpenReview 首次公开字段仍未恢复；不绕过 403。 |
| SRC-GATEWAY-INFERENCE | rc.1 与 v0.1.0 实发时间及 exact tag schema；维护者声明只供评估。 | 已检查 | 无生产认证；未看作 KServe 发布。 |
| SRC-TENSORRT-LLM | 稳定 0.17.0 窗外；读 post1/dev 的 PyPI stub 元数据和 NVIDIA exact wheel 索引。 | 已检查 | 两个 PyPI 日期不能证明实际 wheel 的独立机制、当时支持边界或运行结果；不把版本号本身入选。 |

其他按需源未见触发它们的实际变更事件：MLCommons/HELM 新轮次、MLSys/USENIX 会议正文批次、JAX、lm-eval、llama.cpp、TorchTitan、Kubeflow、llm-d、Kueue、DeepEP、DeepGEMM、A2A 不做常规全站扫描。有界核对的相邻发布见 [工程记录](./_sources/WEEKLY_PROJECTS.md)，不把窗口外发布或旧版本依赖视为触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.7.2](https://github.com/vllm-project/vllm/releases/tag/v0.7.2) | 2025-02-06 | 按序列并行运行可选 logits 处理，保留结果提交的汇合点；同族 02-02 的 v0.7.1 另核 MLA 兼容互斥；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-VLLM`，[Ch50](../../../../books/part-05-inference-system/50-vllm.md) 的执行路径与 cache identity、组合验收边界 |
| [Open Sourcing π₀](https://www.pi.website/blog/openpi) | 2025-02-04 | 对 flow/AR 的具体公开接口及各 checkpoint 的适配资格分层；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具版可取得性，不改变既有机体闭环解释 |
| [SYNTHETIC-1 初始公告](https://www.primeintellect.ai/blog/synthetic-1) | 2025-02-06 | 将题目、可执行判定、软评价和轨迹发布分开核验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) 的 task/verifier 同一版本及独立质量锚 |
| [Ray 2.42.0](https://github.com/ray-project/ray/releases/tag/ray-2.42.0) | 2025-02-05 | 区分收齐批后、调用前剔除取消与在途 batch 的接收生命周期；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42 请求状态机](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机) |
| [SGLang 0.4.2.post2](https://pypi.org/pypi/sglang/0.4.2.post2/json) | 2025-02-05 | 多 LoRA backend 成为批执行路径的一部分，02-08 post3 修改工具解析和 EAGLE 执行接口；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG`，[Ch51](../../../../books/part-05-inference-system/51-sglang.md) 的批执行、结构合法性和任务正确性分责 |
| [Gateway API Inference Extension v0.1.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.1.0) | 2025-02-07 | v1alpha1 分开请求模型身份、可选 Pod 与 picker 调用；同族 02-05 RC；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY`，[Ch62 Gateway、EPP 与 Engine Scheduler](../../../../books/part-06-ai-infrastructure/62-gateway.md#gatewayepp-与-engine-scheduler) |
| [Adaptive Semantic Prompt Caching with VectorQ](https://arxiv.org/html/2502.03771v1) | 2025-02-07 | 每个缓存项有不同的相似度证据边界和重新验答代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的逐项错误控制、独立抽查与真实调用回退 |
| [VideoJAM](https://arxiv.org/html/2502.02492v1) | 2025-02-05 | 把运动从像素重建的隐含责任变成训练目标和推理引导；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定视频 DiT 对照，不证明世界动力学 |
| [UltraIF](https://arxiv.org/html/2502.04153v1) | 2025-02-07 | 约束与其可检查问题一起产出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) 的题目、判分合同、独立验证分责 |
| [Transformers v4.48.3](https://github.com/huggingface/transformers/releases/tag/v4.48.3) | 2025-02-07 | 只纳设备迁移后 RoPE 状态恢复、训练 loss 参数接收这两个正确性边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：确版兼容性与调用合同纠正，不改 RoPE 算法或通用训练原理 |
| [Inverse Bridge Matching Distillation](https://arxiv.org/html/2502.01362v1) | 2025-02-04 | 不依赖成对 clean targets 的有条件/无条件一步学生；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限桥模型局部实现，不从结果证明全范式替代 |
| [Improved Training Technique for Latent Consistency Models](https://arxiv.org/html/2502.01441v1) | 2025-02-04 | 离散相邻点的重尾残差改变 loss 的梯度权重选择；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Few-step Distillation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [ZebraLogic](https://arxiv.org/html/2502.01100v1) | 2025-02-04 | 新增的 oracle、投票与 RM 对照拆开候选可达上界和选择效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采新实验，非基准首发 |
| [AlignVLM](https://arxiv.org/html/2502.01341v1) | 2025-02-04 | 连接器输出被限制到语言词嵌入凸包而非直接自由投影；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文档场景对照不能给任意视觉任务批准机制替换 |
| [PhD Knowledge Not Required](https://arxiv.org/html/2502.01584v1) | 2025-02-04 | 普通知识谜题暴露继续生成和停止边界，测试协议须保截断人口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定谜题、模型和停止条件的实证切片 |
| [The Differences Between Direct Alignment Algorithms are a Blur](https://arxiv.org/html/2502.01237v1) | 2025-02-04 | 把 SFT 分阶段、温度与比较粒度作为 DAA 可比条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO`，[Ch34](../../../../books/part-04-training-system/34-dpo.md) 的起点、β 与目标协议分离 |
| [LongDPO](https://arxiv.org/html/2502.02095v1) | 2025-02-05 | 长答案的偏好标签从整段移到可选的步骤级；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO`，[Ch34](../../../../books/part-04-training-system/34-dpo.md) 的比较粒度、共同 prefix 与真实质量验证 |
| [Sample, Scrutinize and Scale](https://arxiv.org/html/2502.01839v1) | 2025-02-05 | 固定验证次数仍可能从扩大候选池获得验证增益，分开核生成和验证预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限验证试验，不改长期候选与提交区分 |
| [AceCoder](https://arxiv.org/html/2502.01718v1) | 2025-02-05 | 把测试一致性作为造数筛选，再分别驱动硬奖励与偏好模型；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) 的可执行标签不等于独立真值 |
| [Generating Multi-Image Synthetic Data for Text-to-Image Customization](https://arxiv.org/html/2502.01720v1) | 2025-02-05 | 同一主体的多样视图监督和共享 attention 分别解除单图适配约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限定制任务的身份/风格取舍 |
| [AStar](https://arxiv.org/html/2502.02339v1) | 2025-02-05 | 以离线抽取的结构指导后续多模态搜索，改变离线/在线预算分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一个 thought-card 来源及局部预算切面，不替规划 owner 的运行验收 |
| [Activation-Informed Merging](https://arxiv.org/html/2502.02421v1) | 2025-02-05 | 以少量 activation calibration 为保留基座权重的额外依据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只有有限合并家族和基准对照 |
| [Large Language Model Guided Self-Debugging Code Generation](https://arxiv.org/html/2502.02928v1) | 2025-02-06 | 按仍待修复的轮次人口计量，边际成功率总体走低但非单调；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测代码生成质量/停止条件，不作安全外推 |
| [Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/html/2502.03544v1) | 2025-02-07 | 把可形式化语言覆盖率和跨树事实共享分开作为设计变量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79](../../../../books/part-07-agent/79-planning.md) 的分支状态与可验证证据共享 |
| [MAGA](https://arxiv.org/html/2502.04235v1) | 2025-02-07 | 源文本改写扩大训练供给时，不同验证人口的 loss 方向可以相反；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) 的改写来源、独立回归和分域质量 |
| [ÉCLAIR v1](https://arxiv.org/html/2502.04223v1) | 2025-02-07 | 比较同源 PDF 制备语料与下游效果，并拆开多 token 监督和实际提交策略；2 + 2 + 2 = 6 | 深入完成 | 仅报告：未验证的贪心多 token 与等价投机不同，局部增量不改 Ch27/48 的规则 |
| [Learning Real-World Action-Video Dynamics with Heterogeneous Masked Autoregression](https://arxiv.org/html/2502.04296v1) | 2025-02-07 | 把跨本体动作条件、视觉拟合与可控仿真分层核验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 的异构控制身份和真实状态区分 |
| [Meta Frontier AI Framework v1.1](https://web.archive.org/web/20250213105620id_/https://ai.meta.com/static-resource/meta-frontier-ai-framework/) | 2025-02-04 | 原始治理版本把停止开发与暂不公开发布设为不同动作，不能用后版处置覆盖前版；2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本化发布声明，不能证明技术防护或实际执行 |
| [Almost Surely Safe Alignment of Large Language Models at Inference-Time](https://arxiv.org/html/2502.01208v1) | 2025-02-04 | 累计安全成本的逐轨迹约束与期望小于阈值不是同一个声明；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 的剩余安全预算、可信放行与代理不足 |
| [COCONut-PanCap](https://arxiv.org/html/2502.02589v1) | 2025-02-05 | 用具区域身份的密集 caption 替换同量全局 caption，与推理时 mask 来源另分账；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的可寻址区域监督与全局配对边界 |

## 4. 证据与知识整合

### [vLLM v0.7.2](https://github.com/vllm-project/vllm/releases/tag/v0.7.2)

[v0.7.1 `logits_processor.py`](https://github.com/vllm-project/vllm/blob/v0.7.1/vllm/model_executor/layers/logits_processor.py#L137)在序列循环内直接调用。合并 [#12368](https://github.com/vllm-project/vllm/pull/12368) 与 [v0.7.2 同文件](https://github.com/vllm-project/vllm/blob/v0.7.2/vllm/model_executor/layers/logits_processor.py#L146)对照：未配置线程池仍同步；启用后按序列提交，每条内部处理仍顺序，等待所有 `future.result()` 并写回 logits 行才交还采样。此改动主要面向能释放 GIL 的 CPU 工作或需要额外 CUDA kernel 的路径；Python/GIL 型处理不推断会同比受益。线程排队、最慢序列及汇合仍计费。没有把 MLA 内存对齐、量化 kernel 或原 release 性能数字拿来证明此分支。

同家族 02-02 的 v0.7.1，确版 [MLA config](https://github.com/vllm-project/vllm/blob/v0.7.1/vllm/config.py#L3255) 与 [#12601](https://github.com/vllm-project/vllm/pull/12601) 确认 compressed KV 与 RoPE state 的实现交界：启用 MLA 会关 chunked prefill 和 prefix caching；不能因同一 release 出现 V1 prefix 文档便宣称可共用。这是当时的组合限制，不覆盖后来版本。v0.7.2 [#12621](https://github.com/vllm-project/vllm/pull/12621) 按发布方防御说明看作降低错误缓存复用风险的修订，不能签跨请求隔离或安全保证，不取攻击细节。[Ch44](../../../../books/part-05-inference-system/44-decode.md) 已单列 CPU 约束与 GPU 采样的关键路径，[Ch50](../../../../books/part-05-inference-system/50-vllm.md) 第 196、368 行明确 prefix 的 adapter 身份和不同 batch/状态路径的版本验收；本周补历史版本证据，不直接向书写平台绑定的开关或旧限制。

### [Open Sourcing π₀](https://www.pi.website/blog/openpi)

作者页 `Supported platforms and checkpoints`、`Perspectives` 与官方 [openpi](https://github.com/Physical-Intelligence/openpi) 的 artifact 声明区分 base、针对 DROID/ALOHA 的 demo checkpoint 与用于训练的通用 base。π₀ 的连续 flow 与 π₀-FAST 的离散 AR 路径并存；作者称后者在其经验中推理更贵，但未披露配对的模型 runtime、硬件、动作片段长度与实时 SLO，不采用倍数。DROID 跨环境示例与 ALOHA 特定任务并非等条件机体比较；训练前需绑定观测/动作约定、真实机体与目标环境。Ch26 的 [Action Chunk 时间契约](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约)已明确执行周期与反馈权；本周只新增具体 artifact 的可用边界，不改书。

### [SYNTHETIC-1 初始公告](https://www.primeintellect.ai/blog/synthetic-1)

`Our Contributions` 与 `GENESYS` 分别确认首批任务/验证器与异步执行库的发布；受控 harness 的可执行核查与开放题的模型打分不是同一种标签，也不是独立金标。不复现对抗、攻击或双用途任务，只采用一般数学与受控评价接口的设计。02-20 发布的轨迹不回填；训练规模、学生效果、环境隔离强度与吞吐无同窗验证。Ch27 已分开固定任务/环境/判定版本、轨迹接受资格和独立验证，不需要因工程公告改写。

### [Ray 2.42.0](https://github.com/ray-project/ray/releases/tag/ray-2.42.0)

[合并 #50054](https://github.com/ray-project/ray/pull/50054)与确版 [`batching.py`](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/batching.py#L289)、[`replica.py`](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/_private/replica.py#L1636)：收齐 batch 后、调用共享函数前剔除取消 future；全空回到等下一批。副本只对尚未完成的接收任务检查是否为批方法，不因单个请求取消就结束共享工作所需的输入；这不是活成员数检测。作者只手测特定分支；本周未运行验证，不推出任意 streaming、worker 故障的正确性。Ch42 已接在**迟到副本分配**之后写入此处边界。

### [SGLang 0.4.2.post2](https://pypi.org/pypi/sglang/0.4.2.post2/json)

[post1/post2/post3 wheel 证据](./_sources/WEEKLY_PROJECTS.md#sglang-精确-wheel-对照)确认两次分发均在当窗。post2 的选择落到 manager、批次 `seg_indptr` 与 FlashInfer segmented GEMM，而非“后端安装就自动加速”；实际还有同 rank/scale 及 adapter 数限制。EAGLE draft graph runner 和 decode-only wrapper 已进入包中，未验证其 graph 资格与每个 backend。post3 工具解析只映射任务中已声明的工具名，数组输出可能部分接受；这不是完整业务校验或执行授权。EAGLE tree/verify 接口也变更，未从静态差分推出采样等价或吞吐。Ch51 的约束状态与后处理关键路径、Ch78 的已声明能力与执行授权分工已覆盖；当年接口只进入版本例证。

### [Gateway API Inference Extension v0.1.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.1.0)

以 [exact tag 的 InferenceModel](https://github.com/kubernetes-sigs/gateway-api-inference-extension/blob/0b6b6eb57968cacdc9eecaa6a7c5301df7ef561c/api/v1alpha1/inferencemodel_types.go) 与 [InferencePool](https://github.com/kubernetes-sigs/gateway-api-inference-extension/blob/0b6b6eb57968cacdc9eecaa6a7c5301df7ef561c/api/v1alpha1/inferencepool_types.go) 为依据：请求 `model`、目标模型/权重、criticality 和对 pool 的引用归前者；pod selector 与 ext-proc 需要的 picker 引用归后者。选择端点不接管该 engine 的 token 迭代。RC 与 v0.1.0 是同一家族验证路径；[维护者说明](https://github.com/kubernetes-sigs/gateway-api-inference-extension/discussions/296)把这一 v1alpha1 限定为试用/集成，官方对象分工不能推出所有兼容组合或生产资格。Ch62 已经明确外部流量资格、picker 的端点选择和 engine scheduler 的迭代；不把旧模型 API 名写入现行 v1 契约。

### [Adaptive Semantic Prompt Caching with VectorQ](https://arxiv.org/html/2502.03771v1)

v1 §5 将单一全局 similarity cutoff 换为 per-entry 的接受/拒绝区间，中间区域按不确定性核验；标签要重新取得答案并判断是否可用，不是简单多查一次 ANN。§6 的多任务 benchmark 与采样消融比较静态阈值、均匀与不确定性驱动采样，支持在其 embedding、判定器和工作负载下减少错答或增加命中，不能推进到多语漂移、过期响应、端到端服务或跨身份安全。v1 §6.3 把误差保证列为未来工作；不用后版 vCache 补这一承诺。Ch45 已有逐 entry 与全流错误成本、随机抽查额外调用、授权/时效及 exact 退路，现阶段不增同义机制。

### [VideoJAM](https://arxiv.org/html/2502.02492v1)

v1 §3–4、表 1–3：同一视频 DiT 路径一起预测 appearance 与 optical flow，推理在各步用当前运动预测作引导。作者以 DiT-4B/30B 基座与同家族变体作人工比较，并在 4B 上去除运动引导、去 optical flow 和替换 guidance，运动项下降。专有模型分辨率与配置不同，不把人偏好当同规模纯机制因果；远景的小物体、复杂物体交互仍失败，光流信号与额外引导计算仍花费，未披露可迁移生产延迟。限 Ch24 的受控生成证据，不替 Ch25 的真实动作条件转移提供验证。

### [UltraIF](https://arxiv.org/html/2502.04153v1)

v1 §2–4：UltraComposer 把复杂指令拆成基本请求、追加约束及对应检查问题，再由联合生成与 filter 构造训练数据；迭代 DPO 并非唯一变量。§4.5 在 Llama-3.1 8B 配方上增加约束及去掉 evaluation-question filter，后者使多项指令遵循指标变差，不能单归因于更复杂的 prompt。共同来源判定 question 和 response 仍可共错；训练效果限作者 benchmark，不声称通用语义或 benchmark 隔离已经证明。Ch27 已有 target、判分合同和独立质量复核的正文分责。

### [Transformers v4.48.3](https://github.com/huggingface/transformers/releases/tag/v4.48.3)

不以整版 patch label 准入，实际核了两个边界。[#35608](https://github.com/huggingface/transformers/pull/35608) 与 [v4.48.3 Llama](https://github.com/huggingface/transformers/blob/v4.48.3/src/transformers/models/llama/modeling_llama.py#L100) 中短序列重置时，额外保存的原频率引用不同于随 module 迁移的注册 buffer，恢复前必须核实际 device，不能只在首次长序列生成时验位置结果。[#35875](https://github.com/huggingface/transformers/pull/35875) 与 [Trainer](https://github.com/huggingface/transformers/blob/v4.48.3/src/transformers/trainer.py#L626) 中显式 `accepts_loss_kwargs` 优先于签名探测，batch 计数能传进 `forward` 不证明 loss 消费了该归一因子。只确认特定 tag 的纠正，未跑迁移、模型兼容或训练归一实验。Ch13 的位置语义、Ch29 的监督标度不由这两个补丁改变。

### [Inverse Bridge Matching Distillation](https://arxiv.org/html/2502.01362v1)

v1 §2.4、§3、§5–6：教师 diffusion bridge 既可能含 condition 也可能不含，学生由退化输入直接生成目标；训练再交替拟合学生诱导的辅助 bridge 并更新学生，不等不用教师或无需训练。§5 表 5–6 在 I²SB/DDBM 的图像转换和恢复上列不同 NFE 的比较；训练复用的是原有退化输入，教师、辅助 bridge 和学生的反传让内存费用更高。只采用少步部署与更重训练的条件分工；NFE 不是等质量端到端时间，不从图像恢复推到其他领域。

### [Improved Training Technique for Latent Consistency Models](https://arxiv.org/html/2502.01441v1)

v1 §4.1–4.6、§5.2 表 2：同数据—噪声对的相邻预测差在受测 latent 配置里呈重尾，像素 CIFAR-10 与 latent CelebA-HQ 不配平数据或形状，不能归因给 codec。对固定正尺度 `c` 和残差 `r`，式 (6) 的梯度为 `2r/(2c²+||r||²)`，因此大残差的梯度范数会衰减。表 2(a) 从 iCT 单改 Cauchy 的 FID `37.15→13.02` 后才逐项加小噪声 diffusion、OT 配对、尺度调度与非缩放归一化；表 2(c) 是固定其它组件的替代损失对照。两者均限 256 像素 CelebA-HQ、1400 epochs、1 NFE 下的 FID/recall，不授通用最优或净速。Ch24 已在离散/切向比较之后写入损失的影响机制，不改前向噪声部分。

### [ZebraLogic](https://arxiv.org/html/2502.01100v1)

[2024-07-27 作者原文](https://huggingface.co/blog/yuchenlin/zebra-logic)已发布题库、按大小分层、榜单及部分采样/贪心比较；只纳 v1 §5 及表 2 的新增对照与 Z3 侧复杂度读数。oracle 指示池中已有正确候选，不是部署能取到的答案；作者在 GPT-4o 的同题采样上看到多数投票一定幅度改善后趋于饱和，所用通用聊天 RM 仍不能达到 oracle 上界。额外候选、判分与停止都需计费。这是可控拼图的覆盖与选择差，不是逻辑推理普遍上限或部署 SLO。

### [AlignVLM](https://arxiv.org/html/2502.01341v1)

v1 §3.1–3.3 用视觉特征在词表嵌入上做非负归一加权，确保嵌入位于凸包而不是强迫量化成某个离散文本 token；语言头初始化和训练阶段亦参与。§4 的同底座 connector 比较与表 3 噪声扰动切片，支持作者文档理解任务中对该表示约束的兴趣；没有证明所有视觉细节都在文本嵌入域可恢复。词表投影及合成特征另收费，非延迟宣称。Ch23 的通用 projector 路径不被局部受控实验替代。

### [PhD Knowledge Not Required](https://arxiv.org/html/2502.01584v1)

v1 的 NPR 普通知识谜题和 `Does reasoning longer help?`、`R1 failing to finish thinking` 分析分别看能力、预算与最终回答是否提交；长输出触到 token cap 并不等已拿到可评答案。作者对两个最坏例加到更长上限仍观察到失败，但该二题经过极端选样，不能推全流量发生率。对比应保模型版本、上限、截断分母与真正交付的结果；不能从语言表现推断隐藏的内省或所有 o1 类模型实际用何种控制机制。

### [LongDPO](https://arxiv.org/html/2502.02095v1)

v1 §3 以共享历史下的步骤候选构造偏好，使用搜索、外部批评和跨步一致性记忆，区别整答 DPO 只收尾段总体偏好。§4 表 1–2 比较 LongWriter-Llama/Qwen 与整答 DPO；长度满足、模型 judge 质量和通用任务能力分别评价，长文变长并不证明每一步事实正确。搜索人数、批评和记忆是本方新增成本，对照也不是把步级 objective 单变量切换。作者单位为 WeChat AI 等，精确稿未见混元单位/制品，未访问暂停源。Ch34 已讲 pair 内前缀、局部反馈与整答偏好并存，当前只需增加论文证据，不直接写书。

### [Sample, Scrutinize and Scale](https://arxiv.org/html/2502.01839v1)

v1 §2.1–2.3 的 Verification@k 和 Consistency@k 分开候选池与在线验证次数。前者分析的是当次池中有正确答案再过滤部分题后的条件人口，集合可随 k 变化，不是不同池始终在同一题集上配平。较大候选池在其设置里提供了关于不同答案的线索，AIME 上多数一致性出现平台。§3 的对照同时指向不加额外引导的验证能力薄弱，不能把“多生成”直接称为“确定更准”。结论依赖作者模型、题型、选择方式与 token/验证总预算，不跨 API/硬件合并；不以 oracle 知道正确候选替代实际判定。

### [MAGA](https://arxiv.org/html/2502.04235v1)

v1 §3–5 把 genre/audience 改写视为已有文本的扩增，不称每个派生样本独立；配比比较包含真实原文、不同改写/扩张配置。§5.2 图 6–7 中 FineWeb-Edu 等真实侧 loss 可能变差，Cosmopedia-V2 的合成侧方向不同，Python-Edu 还随模型大小改变；曲线只表明验证人口会改变诊断，不证明训练永不 collapse。生成、过滤、去重、模型训练及持出回归均计费。Ch27 已有 provenance/budget 和独立质量而非单一 loss 的采用约束。

### [ÉCLAIR v1](https://arxiv.org/html/2502.04223v1)

[日期回执](./_sources/LEGACY_DATES.md)用同一 DOI、当年公告约束和精确 v1 锁定 02-07，不从 HTML 页眉的提交日期归窗。§3.4 表 7 用同批 PDF 的两路提取文本从头训练 Nemotron-8B：PyMuPDF4LLM 与 ÉCLAIR 分别提取 43.6B / 55.1B token，MMLU 37.2 / 39.1；不能只把差额归到读序、标注或等 token 的数据质量。§3.5、表 8 与补充 §S2 的下一组实验固定 document OCR 工作点，训练监督覆盖未来多个 token，部署可只用首 token，或不经另一个模型验证直接贪心提交多个。表 8 同系列每步 2/3/4 token 的 WER 为 0.13/0.15/0.17，普通版为 0.14；同为两-token 训练时，保首 token 的 WER 0.12 比全提交的 0.13 略好。H100 BF16 计时只覆盖论文所述 PyTorch 生成，不包括整个 OCR 管线、训练或通用 Serve SLO。这是质量和提交策略的反侧，不是 exact speculative decoding。Ch27 已要求把数据制备、成员/token 预算和独立回归分开；[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标)明确区分未来预测和可验证的目标提交，本项不改这两条规则。

### [Learning Real-World Action-Video Dynamics with Heterogeneous Masked Autoregression](https://arxiv.org/html/2502.04296v1)

v1 §3–5 对异构 action 先用各自条件接口再共享时空预测，MaskGIT/MAR 执行不同。§4.1 对被动、前向动作条件、完整动力学及注入方式有局部消融：被动视频缺因果提示，完整目标也未均胜只训前向。表 1 在同一 RTX 4080 的 16 帧测量比较帧率，表 2 的 Language Table 200 条 held-out 是质量/控制代理；不能把帧率表外推所有机体或真实控制与安全。Ch25 已讲动作身份、可控性与视觉一致性分开，真实闭环由 Ch26 消费而不是视频分数批准。

### [The Differences Between Direct Alignment Algorithms are a Blur](https://arxiv.org/html/2502.01237v1)

v1 §3–5 让原单阶段 ORPO/ASFT 也能在显式 SFT 后训练，并调节 β；表 2、图 3–5 固定底座家族、对比相同阶段起点及 AlpacaEval 2/ArenaHard。8B 下 pairwise 在作者实验更强，3B 区分较弱，足以反对“只凭隐式 reward 公式给 DAA 排序”，不证明所有数据、规模或训练目标 pairwise 都占优。SFT 数据比例与 β 搜索均是成本及混杂项。Ch34 已有固定起点和目标验证的比较纪律，局部排名不改机制推导。

### [AceCoder](https://arxiv.org/html/2502.01718v1)

同期原榜 Wed 02-05 确立确版日期。v1 §3、§4.5 表 5 用可执行测试提高普通代码样本的筛选一致性，硬通过率和使用 pair 训练的 reward model 分开；在本地 7B/8B 配方与 Best-of-16 有测试过滤对照，作者同时报告 RL 增益不如重排稳定。用一个代理生成解过滤测试可能保留相同的错误规范；原文不同段落的测试规模不一致，不记录为精确样本数。全部生成、执行、筛选和独立评估有成本，不跑程序、不提取安全用途的任务或攻击例。Ch27 的独立 verifier 条件直接承载。

### [Generating Multi-Image Synthetic Data for Text-to-Image Customization](https://arxiv.org/html/2502.01720v1)

同期原榜 Wed 02-05 确立确版日期。v1 §3–5、表 4–5 分开数据中同一物体的背景/照明/姿态变化、共享 attention 获得多图细节及 text-image guidance 归一；有多图时共享上下文的消融收益与单图时全局特征重要性不是同一个选择。训练合成组织与同目标过滤、参考图数及推理 guidance 的全成本都在，视觉/相似度代理不认证任意身份、不同风格或实际时延。只保作者调优范围的定制结果。

### [AStar](https://arxiv.org/html/2502.02339v1)

v1 §3–4、表 3–4 离线用树搜索归纳 thought cards，再在视觉问答中选择卡片约束在线 rollout；Qwen 7B 切片的多任务成绩、移除卡片/改选择策略与搜索迭代对照支持该策略作为试验分支。报告的在线迭代数不包含卡片发现、离线标注、训练预算和每次候选的完整 token 费用。不能由计数直接得到等成本最优、正确规划或域外流水线泛化。

### [Activation-Informed Merging](https://arxiv.org/html/2502.02421v1)

v1 §3–4 与表 1 以少量校准输入计算 activation 相关权重重要性，对原 merge 的保留/合并排序加入基座保护信号，对比分别在多种 merge 方法上开启/关闭 AIM。表中并非每个任务或比例都获益，超体积改变也不解释与目标分布不符的校准输入。新增前向与权重排序费用，强度还影响专门能力能否保留，不推导通用 merge 规则或任何实际 checkpoint 的生产兼容性。

### [Large Language Model Guided Self-Debugging Code Generation](https://arxiv.org/html/2502.02928v1)

v1 §4 与图 2–3 对 GPT-4-1106-preview、GPT-3.5-Turbo-1106 与 Qwen2.5 Coder，分“该轮解决数/进入该轮时仍未解决的题数”和累计成功。前者总体随轮次下降，个别后轮有反弹；后者仍可提高。难题留到后轮、错误反馈信息不足是作者解释，不是控制后证实的单因果。其他系统表格部分取各自官方报告，不能当预算完全齐的对照。只采用普通代码质量和停止条件，不给攻击复现或安全保证。

### [Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/html/2502.03544v1)

区分 [2024 官方比赛公告](https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/) 与本窗 v1 首次可核的详细技术分析。v1 §2、§6、§8/表 4：扩展几何 DSL 增加可形式化人口，多树可互读已证明且不依赖私有辅助点的事实；没有把失败中间状态无条件提升为共享真值。对比同版树设置、符号引擎与结果时，训练集、规则覆盖和模型也变化，不能把全体成绩归于共享。Ch79 的局部上下文等价和可验证证据提交要求覆盖这一边界；不是为历史榜单更新书。

### [Meta Frontier AI Framework v1.1](https://web.archive.org/web/20250213105620id_/https://ai.meta.com/static-resource/meta-frontier-ai-framework/)

只补 Daily 留下的详细文书缺口，不重复为官方公告报道打分。[日期、原件及 SHA-256](./_sources/DAILY_REUSE.md#meta-原件恢复)：发布公告的北京日为 02-04，所获最早 PDF 是 02-13 捕获的 v1.1。表 1 及相邻页让停止开发、高风险不发布和可进入发布流程的级别成为不同处置；后版出现不同处置，不能倒灌。政策文字只说明发行方当时公开承诺，以及开发与发布可分闸；无模型对照、实际执行数据或独立安全测量。只采用治理层信息，不写任何风险情景的操作细节或推认保证。

### [Almost Surely Safe Alignment of Large Language Models at Inference-Time](https://arxiv.org/html/2502.01208v1)

只核防御性理论与评价限制。v1 定理 1–2 与附录 B：用剩余预算增强状态，且存在具有有限代价的最优策略等条件成立时，所定义的累计成本约束可得到逐轨迹性质；它不是任意语义安全判定正确，也不自动属于近似 critic。实际对照在 PKU-SafeRLHF、Alpaca/Beaver 7B、V100，评价是所用 judge/预算下的局部代理；未认证开放分布、单次响应、真实风险阈值或硬服务延迟。学习估计与多候选评价都有成本，不把高分数签作真实安全。Ch72 的剩余预算/策略提议/可信提交分工已经存在，不加攻击或对抗复现案例。

### [COCONut-PanCap](https://arxiv.org/html/2502.02589v1)

v1 §3–4、表 3–8：将局部文字挂到 panoptic mask；在 LLaVA-NeXT/Llama3-8B 上等量替换 23K caption 数据，另外比较同图集不同合成标注来源。训练使用真掩码，推理使用预测掩码，这是两个身份而非给部署额外真值。文档报告的人标数量优势不是所有 benchmark 单调获益（例如表 7 分项有反向或近似），也不能单因果归于“人写”或“mask 更准”。标注、mask 预测和复核另计费；Ch23 已将区域定位与描述的可寻址约束和全局配对分别验收。

### 已验收 Daily 的两条交叉线索

- **快路径首先要保护完整语义。** [02-05 Daily 的 FastKV](../../02/05/README.md#4-证据与知识整合)、[02-06 的边界与投机](../../02/06/README.md#4-证据与知识整合)、[02-08 的压缩传输/预取证据](../../02/08/README.md#4-证据与知识整合)约束不同：少算 prefill、为传输改制品和推测会用到的 KV 不是同一种 cache hit。按实际阶段、数据布局和最终验收对象分别计成本；不能把局部倍率相加。
- **候选更多与测量更独立不是同义。** [02-05 的 Rollout Roulette 与 Preference Leakage](../../02/05/README.md#4-证据与知识整合)一项改变模拟预算怎么分给候选分支，另一项表明使用共同合成教师和评判者会污染比较。验证器的预算和身份需要与生成的预算并列；两份实验不共享任务、分数或可合成结论。

## 5. 缺口与下一步

**尚可执行：** 无。[独立复核提出的差额](./_sources/INDEPENDENT_REVIEW.md#应退回作者修正)已落实到 §2–§4，新增材料以及 Ch42、Ch24 的实际写入已由非写入者复核。

**本窗终态保留项及授权边界：** 不用于正面证据、Books、安全或无遗漏断言。

- 日榜分页/修订、Z.ai 旧研究目录与暂停源详情见 [复用记录](./_sources/DAILY_REUSE.md)及逐日 §5。需要相应自然日与精确版同在的历史公告、同期目录或具名第一方同版正文；停查只待用户恢复授权，不找替代。Reflection、EverMind 及 Thinking Machines 仅取到窗口外可见端点，分别等待可追溯的同期官方目录或具名原件，不从后期目录倒推本周覆盖。
- [Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)：官方网页日期、旧存档及 arXiv v1 登记只限定不同事件；复算的两个时刻都落 02-03，但工具因 `2501` 与 2 月公告月份冲突拒绝，不能覆盖旧缺口。需精确 v1 的官方公告，或可定唯一北京日的作者正文；只复核非操作性防御。
- [窄精度 BFP v1](https://arxiv.org/abs/2502.00026v1)：包络跨 01-22～02-04，AAAI 排期只证标题。需精确 ID 的当时官方公告或同核心作者定日全文。[Analytic-Precond](https://arxiv.org/abs/2502.02922v1)缺早期 OpenReview 可见字段和同版正文；只接受带时间的第一方前稿或历史公告，不绕过访问限制。
- PRIME 在 [1 月作者时间线](./_sources/LEGACY_DATES.md#定点解歧) 已公开核心与 artifact；2 月 v1 只有在原 1 月完整正文可读且确证新增同设置消融时，才重开那项独立证据。

**窗外已定位，不阻塞本窗：** [同期原榜](./_sources/LEGACY_DATES.md#定点解歧)确认 On-device Sora、Self-Backtracking、CMoE、CodeSteer 在 02-10；[已验收 02-13 Daily](../../02/13/README.md#3-候选与判断)与其 [02-12 原榜回执](../../02/_sources/daily-20250213/SOURCES.md)确认 Competitive Programming 为 02-12 New 第 8 个，不重复请求。另有 NoLiMa、VideoRoPE、Sliding Tile Attention 等后窗，均不进入本周。

## 6. 复核

复核者：Arendt（非 W06 作者、非本次 Books 写入者）。

结论：通过

初轮逐件审阅的 29 个家族、七份 Daily 的窗与独立记录、29 条周源和具名排除样本见[原独立回执](./_sources/INDEPENDENT_REVIEW.md)。本轮只重开受影响判断：核 ÉCLAIR v1 §§3.4–3.5、表 7/8、§S2 与 02-07 日期约束；Competitive Programming 以 02-12 原榜移出；ZebraLogic 限相对 2024 早稿新增的实验；回读了变化的评分、来源限度、Sample, Scrutinize and Scale 的条件人口、PyCapsule 的趋势边界。InferenceGuard 只核所采理论与对照，未采用风险样例；Meta 标时 PDF 仍按原精确回执复用，独立重取未完成，不宣称独立重获原件。未重读其余无变化材料。

实际 Books POST：完整回读 `SF-2025-RAY-50054` 的 [Ch42 请求状态机](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机)新增段、迟到分配和 retry 邻段及章末绑定；对读 `ray-2.42.0` 的批前过滤和 batched receive-task guard，不以客户端断连证明执行停止或资源可回收。回读 `SF-2025-ARXIV-2502-01441` 的 [Ch24 离散一致性分支](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收)、sCM 和视频运动监督邻段及章末绑定；对核 v1 式 (6) 与表 2(a)/(c)，保留不同数据不识别 codec 因果及损失替换与组件叠加的分责。两处均未复现。外部日期缺口和用户暂停按 §5 隔离，未签全量召回或防护保证。

机器检查：`python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W06/README.md` 的 V3 一致性检查通过；`python3 -B -m unittest scripts.test_report_windows` 的 42 项窗口测试通过。机器校验不判断来源实际覆盖、复核独立性或是否应写 Books。
