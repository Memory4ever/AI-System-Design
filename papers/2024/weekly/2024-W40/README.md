# Weekly Research — 2024-W40

**规范：** V3
**窗口：** 2024-09-29 ～ 2024-10-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T06:01:30Z

## 1. 结论

两项已独立准入：KServe RC1 的节点制备控制面，以及 OLMo 单条训练轨迹中平均尺度降低与局部离群增强可以并存。SGLang 正式对象与 W39 官方 wheel 的运行代码相同，不重复纳入。已验 Daily 只复用，Books 不改；§5 保留实际外部缺口。

## 2. 来源覆盖

逐份核验 [09-30](../../09/30/README.md)、[10-01](../../10/01/README.md)、[10-02](../../10/02/README.md)、[10-03](../../10/03/README.md)、[10-04](../../10/04/README.md)、[10-05](../../10/05/README.md)、[10-06](../../10/06/README.md) 的日期、前一北京时间自然日、完成与 §6 通过。复用 [Daily 源记录](../_sources/DAILY_REUSE.md#2024-w40)及 [实触发索引](../_sources/DAILY_TRIGGERS.md)；[本周证据](_sources/EVIDENCE.md)区分发布、分发和去重，不重跑日源。

A 组统一复用[恢复后的九个实际分页及 85 个正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)；本窗 1 个。与 [PyPI 分发](../_sources/PYPI.md#2024-w40)分别记时钟，不外推裸 tag、普通提交或未存档事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 7 份来源记录（1 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ANTHROPIC | 复用 7 份来源记录（0 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-04、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-GOOGLE-AI | 复用 7 份来源记录（0 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-04、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-META-AI | 复用 7 份来源记录（1 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-QWEN | 复用 7 份来源记录（5 日已检查）；实际停点见 [10-01](../../10/02/README.md#2-来源覆盖)、[10-04](../../10/05/README.md#2-来源覆盖) | 受阻 | 10-01、10-04：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-DEEPSEEK | 复用 7 份来源记录（5 日已检查）；实际停点见 [10-01](../../10/02/README.md#2-来源覆盖)、[10-04](../../10/05/README.md#2-来源覆盖) | 受阻 | 10-01、10-04：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-MOONSHOT | 复用 7 份来源记录（6 日已检查）；实际停点见 [09-30](../../10/01/README.md#2-来源覆盖) | 受阻 | 09-30：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-TENCENT-HUNYUAN | 原 Daily 按暂停或授权范围外处置，本周未访问 | 受阻 | 仅用户明确恢复授权后重开 |
| SRC-ZAI | 复用 7 份来源记录（0 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-04、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BYTEDANCE-SEED | 复用 7 份来源记录（0 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-04、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-BAIDU-ERNIE | 复用 7 份来源记录（0 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-04、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-XIAOMI-MIMO | 复用原 Daily 的来源适用性边界（[09-29](../../09/30/README.md#2-来源覆盖) 至 [10-05](../../10/06/README.md#2-来源覆盖)） | 不适用 | 仅限所注册公开研究线，不否定其他研究 |
| SRC-MINIMAX | 复用 7 份来源记录（0 日已检查）；实际停点见 [09-29](../../09/30/README.md#2-来源覆盖)、[10-05](../../10/06/README.md#2-来源覆盖) | 受阻 | 09-29、09-30、10-01、10-02、10-03、10-04、10-05：缺对应日期的历史逐日切片或具名原件；按各 Daily §5 定点恢复 |
| SRC-ARXIV | 复用 7 个日级目录及具名判断（[09-29](../../09/30/README.md#2-来源覆盖) 至 [10-05](../../10/06/README.md#2-来源覆盖)） | 已检查 | 限各 Daily 实查范围，不重抓，不从索引推全文覆盖 |
| SRC-MISTRAL | 复用机构账公开 News 及已夹界 release notes | 已检查 | 限官方可见技术／API 档，标签与工件分别定日 |
| SRC-AI2 | 04-02 之后的 2024 机构切片；本窗 10-02 OLMo 0724 诊断官文实际正文 | 已检查 | 观察性 checkpoint 证据不等控制实验 |
| SRC-BLACK-FOREST-LABS | 10-02 原 FLUX1.1/BFL API，与 10-03 Daily 处置同核 | 受阻 | 具名事件已验；可见 2024 官稿不覆盖完整历史 Research |
| SRC-PHYSICAL-INTELLIGENCE | 官网 Research 最早可见 10-31 π₀ | 受阻 | 无同期源或可定日公开起点 |
| SRC-WORLD-LABS | 研究档最早官方技术 12-02，News 自 09-20 见外链 | 受阻 | 无本窗官方研究切片或明确起点 |
| SRC-SSI | 机构账可见融资/人事，未见对应的原始技术档 | 受阻 | 缺本窗官方技术条目或公开起点 |
| SRC-REFLECTION-AI | 机构账仅见可定日后期卡片，2024 成立旁证非技术公开 | 受阻 | 缺本窗同期一手技术档 |
| SRC-AMI-LABS | Updates 2026-03-10 Official launch | 不适用 | 限注册研究公开线 |
| SRC-THINKING-MACHINES | 共享 Blog/News 最早所见为 2025 | 受阻 | 缺可定日官方起点或本窗原档 |
| SRC-PRIME-INTELLECT | 机构账 Blog 04-23→年末→2025-01-06 的可见技术段 | 已检查 | 只覆实见档，不从当前目录排除未保留条目 |
| SRC-SAKANA-AI | 复用机构账 Blog 的 2024 条目及隔年夹界；合并同日英日文 | 已检查 | 限公开技术切片，不取范围外风险主体 |
| SRC-RECURSIVE | 官方研究公开线始于 2026 | 不适用 | 限注册公开研究线 |
| SRC-MIND-LAB | Updates 到最早 2025-12-01 Introducing Mind Lab | 不适用 | 不以母机构早期作品代替 |
| SRC-SAND-AI | Research 只见 2025-04-21 后原件 | 受阻 | 缺本窗原档或官方起点 |
| SRC-EVERMIND | Blog 所见最早定点 2025-11-18 | 受阻 | 缺本窗自有研究档或官方公开起点 |
| SRC-METR | 复用机构账的普通评估目录和日期；风险邻项只作边界 | 已检查 | 只记录测试规范或良性评估；不取攻防内容 |
| SRC-PYTORCH | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-MEGATRON-LM | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-DEEPSPEED | 已恢复的完整正式对象清单与分发账：本窗均未见该源对象 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VERL | p1 触底，首个正式对象 v0.1rc 为 11-01（窗外）；本窗无分发记录 | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-VLLM | 窗前 v0.6.2 北京 09-26；本窗正式对象及分发清单均无 vLLM | 已检查 | 限正式 Release 对象与账内分发，不外推主线或历史裸 tag |
| SRC-SGLANG | 正式 v0.3.2：北京 10-03，UTC `2024-10-02T17:19:13Z`；与 W39 09-25 wheel 的 130 个 Python 文件逐字节一致 | 已检查 | 正式日期与分发日期分别保留，范围不含非 Python 文件、文档、其它 commit |
| SRC-TRITON-LANGUAGE | 正式 Release 页到 2025，无 2024 对象；本窗分发账无 Triton | 受阻 | 旧裸 tag 的同期公开时钟仍缺，不以提交日期或 PyPI 代替 |
| SRC-FLASHINFER | [Release B 2024-09](../_sources/RELEASES_B.md#2024-09)、[Release B 2024-10](../_sources/RELEASES_B.md#2024-10)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-NCCL | [B 旧档停点](../_sources/RELEASES_B.md#nccl-旧档与受阻)；已见文档与二进制时钟分别记 | 受阻 | 原 API 恢复后具名旧正式对象返回 404；缺同期可定日发行原件，不否定历史 tag 或分发 |
| SRC-HF-TRANSFORMERS | [Release B 2024-09](../_sources/RELEASES_B.md#2024-09)、[Release B 2024-10](../_sources/RELEASES_B.md#2024-10)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-KSERVE | 10-03 v0.14.0-rc1；固定 ClusterLocalModel CRD 和 controller，包另钟 | 已检查 | RC 不回填后出 WorkerSpec 或稳定版实现 |
| SRC-RAY | [Release B 2024-09](../_sources/RELEASES_B.md#2024-09)、[Release B 2024-10](../_sources/RELEASES_B.md#2024-10)（已达相应项目列表底），本窗无该列表对象 | 已检查 | 只结算可见正式 Release 对象；不推全部开发历史，包/RC 分开 |
| SRC-MCP | [Release B 2024-09](../_sources/RELEASES_B.md#2024-09)、[Release B 2024-10](../_sources/RELEASES_B.md#2024-10)（已达相应项目列表底），本窗无该列表对象 | 不适用 | 限注册协议/SDK 的公开发布线，不能否证通用工具机制 |
| 表外：[DiffiT / NVIDIA Research](https://research.nvidia.com/publication/2024-09_diffit-diffusion-vision-transformers-image-generation) | 复用 [09-29](../../09/30/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[ViDoRe / Hugging Face](https://huggingface.co/vidore/colqwen2-v0.1) | 复用 [09-29](../../09/30/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Diffusers](https://github.com/huggingface/diffusers) | 复用 [09-30](../../10/01/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[NVIDIA NVLM](https://research.nvidia.com/labs/adlr/NVLM-1/) | 复用 [09-30](../../10/01/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| SRC-OPENREVIEW | 复用 [10-01](../../10/02/README.md#2-来源覆盖)、[10-04](../../10/05/README.md#2-来源覆盖) 的原已验记录 | 受阻 | 原日级具名缺口与恢复条件见对应 §5，不扩大为常规扫描 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/mm15-methods-analysis-insights) | 复用 [10-01](../../10/02/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[HPT](https://github.com/liruiw/HPT) | 复用 [10-01](../../10/02/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Kyutai](https://github.com/kyutai-labs/moshi) | 复用 [10-02](../../10/03/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[BlackForestLabs](https://bfl.ai/blog/24-10-02-flux) | 复用 [10-02](../../10/03/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[LiquidAI](https://www.liquid.ai/blog/liquid-foundation-models-our-first-series-of-generative-ai-models) | 复用 [10-02](../../10/03/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[NVIDIA-NVLM](https://huggingface.co/api/models/nvidia/NVLM-D-72B/commits/main) | 复用 [10-02](../../10/03/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[NVIDIA OpenMathInstruct-2](https://huggingface.co/datasets/nvidia/OpenMathInstruct-2) | 复用 [10-03](../../10/04/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[LLaVA-Video 作者项目仓](https://github.com/LLaVA-VL/blog) | 复用 [10-03](../../10/04/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[DiVA](https://diva-audio.github.io/) | 复用 [10-04](../../10/05/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Loong](https://yuqingwang1029.github.io/Loong-video/) | 复用 [10-04](../../10/05/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[SageAttention](https://github.com/thu-ml/SageAttention) | 复用 [10-04](../../10/05/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |
| 表外：[Diffusers #9482](https://github.com/huggingface/diffusers/pull/9482) | 复用 [10-05](../../10/06/README.md#2-来源覆盖) 的原已验记录 | 已检查 | 限原记录身份、主题和已验切片 |

## 3. 候选与判断

两项经非作者定点准入；已在 Daily 或 W39 处理的同核事件不重计。整周已通过独立复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ai2：OLMo checkpoints 的预训练动力学](https://allenai.org/blog/investigating-pretraining-dynamics-and-stability-with-olmo-checkpoints-ece6f0c4947a) | 2024-10-02 | 用同轨迹的归一化参数/激活范数和稀疏统计分开一般尺度变化与离群量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch28 已将训练诊断与导致不稳的因果分开 |
| [KServe v0.14.0-rc1：ClusterLocalModel 与节点制备](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc1) | 2024-10-03 | 把模型源、节点组和节点下载制备做成独立于 serving rollout 的控制面；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#发布流量与回滚)区分节点制备、业务 readiness 和放量 |

## 4. 证据与知识整合

### [Ai2：OLMo checkpoints 的预训练动力学](https://allenai.org/blog/investigating-pretraining-dynamics-and-stability-with-olmo-checkpoints-ece6f0c4947a)

Aggregate parameter norm 排除 embedding，测线性投影并按元素数归一化 1/2 范数；activation 用 Pile valid 500 文档、各截 2048 token，从同一组 OLMo 7B 0724 checkpoint 逐层读数。总体趋降与早层少量离群增大可并存，最后激活层相对平；T5 引文方向不同，模型规模、LR、optimizer 等都未控制。Discussion 提的 z-loss 和 unit scaling 是后续试验，不是本文已经证明的稳定性修复。[Ch28](../../../../books/part-04-training-system/28-pretraining.md)的窗口、独立回归与控制组要求不变。

### [KServe v0.14.0-rc1：ClusterLocalModel 与节点制备](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc1)

确版 [ClusterLocalModelSpec](https://github.com/kserve/kserve/blob/v0.14.0-rc1/pkg/apis/serving/v1alpha1/cluster_local_model_types.go#L25-L45)声明来源 URI 与节点组，[controller](https://github.com/kserve/kserve/blob/v0.14.0-rc1/pkg/controller/v1alpha1/localmodel/controller.go#L298-L371)解析节点组、建 PVC，提交下载 Job 并另行调和 InferenceService。下载与制品可消费/模型业务 ready 都不是同一事件；仍有节点磁盘、网络搬运、物化校验和失败回退成本。只证 RC1 本地模型控制面，后出 WorkerSpec／实际多节点接口不回填。Ch61 与 Ch53 已分开节点资产就绪和真实模型消费。

### 跨日复用

[10-03 Daily](../../10/03/README.md#2-来源覆盖)已核 FLUX1.1 及 BFL API 联合公告：官方内部速度与独立图像盲评不同人口。与本周 KServe RC 一起说明服务接入、资源声明与可验证执行机制不同，不把已验公告重计。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** 各日报具名早稿、访问挑战与机构日期档按 §2 所链原日期、原身份和原件要求定点重开；旧 NCCL 与 Triton 只接明确绑定版本和时钟的同期官方原件；混元仅按原授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 09-30～10-06 七份日报的自然日窗口，10-05 OpenReview 实际触发及表外来源的原处置。Ai2 原文的同一 checkpoint 轨迹、规范化与 500 样本不能定因果；KServe RC1 的确版 spec/controller 明确节点组、PVC、下载 Job 与 InferenceService 的各项职责。独立重取 SGLang 官方 wheel 校验 SHA，对照 tag ZIP 的全部 130 个 Python 文件，路径和内容均相同；只补晚到的正式发布时钟，不重计 W39 的分发机制。抽检 FLUX1.1 已验日报、后出 WorkerSpec 与 Ai2 未重发权重。现有 Ch28/61 无新增知识缺口，不写书。V3 一致性校验通过；未运行环境。
