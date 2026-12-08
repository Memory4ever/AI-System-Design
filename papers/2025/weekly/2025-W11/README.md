# Weekly Research — 2025-W11

**规范：** V3
**窗口：** 2025-03-09 ～ 2025-03-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T10:39:46+08:00

## 1. 结论

03-16 汇编，复用 [03-10](../../03/10/README.md)、[03-11](../../03/11/README.md)、[03-12](../../03/12/README.md)、[03-13](../../03/13/README.md)、[03-14](../../03/14/README.md)、[03-15](../../03/15/README.md)、[03-16](../../03/16/README.md) 七份已完成且 §6 通过的 Daily，实际依次覆盖 03-09～15。跨日只归并来源和必要证据，不相加日报候选，不重列 Gemma 3、OpenAI Responses API 与 Agents SDK、VisualPRM 等已处理事件。`2040758` 只定位差额，旧稿周一至日窗、评分与完成状态不沿用。

本周 19 个周级增量完成独立复核，不加总日报候选。工程上有三个边界：FlashInfer 抽样参数、失败分支和随机流需要一并迁移；NCCL 的本地提交有序不能替跨 rank 匹配；OLMo 的异步保存仍可能拖慢整段训练。SGLang 的 FlashInfer MLA + NextN 不重报 W08 的 prefix；Megatron 的正式制品也不是归约机制首发。研究上区分少步生成的教师轨迹匹配与自举边缘匹配，再用日报 TPDiff 说明步数不等于处理的时空维度；DyT 提供不作输入归约却仍可训练的受限反例，不是 LayerNorm 的等价实现。[Ch20、Ch36](./_sources/ENGINEERING.md#独立写后复核)通过实际写后，[已有覆盖的长期约束](./_sources/DISCOVERY.md#论文-books-覆盖复核)不重复写。

## 2. 来源覆盖

[起始证据与独立首批准入](./_sources/START.md)；[工程精确证据](./_sources/ENGINEERING.md)；[旧稿差额及来源原始记录](./_sources/DISCOVERY.md)。每日来源沿用实际日报 §2/5 原件、日级独立结论和 Books，不将个别目录缺失扩大为全部来源受阻。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报 §2，重点复用 [03-12 发布与权限边界](../../03/12/README.md)。 | 已检查 | 不用现行 API 倒填初始发布。 |
| SRC-ANTHROPIC | 七日报 Research/News 与具名等待点。 | 已检查 | 以各日报实际查询切片为限。 |
| SRC-GOOGLE-AI | 七日报 DeepMind/Research 原件；Gemma 3、Gemini Embedding／Robotics 按 [03-13 的早期原件](../../03/13/README.md)。 | 受阻 | Google Research 的若干日级分页仍未恢复；不影响已证具名条。 |
| SRC-META-AI | Daily 的 FAIR、Blog 与作日界的原件、时区；reWordBench 的官方相邻卡在 03-17。 | 受阻 | 部分 FAIR 目录缺失，不能由 Blog 冒充完整研究索引。 |
| SRC-QWEN | 七日报官方博客与作者原件；不同公告和研究稿按原记录。 | 已检查 | 不重复进入本周候选。 |
| SRC-DEEPSEEK | 复用 Daily 官方发布、具名代码和论文版本。 | 已检查 | 仅实际记录范围，不扩扫仓库。 |
| SRC-MOONSHOT | Kimi Blog 具名事件和 [03-11 日报的日志区间](../../03/11/README.md)；已看到 03-03、04-07 相邻官方条。 | 受阻 | 历史组织目录未完整恢复。 |
| SRC-TENCENT-HUNYUAN | 整源和明确关联或不可隔离项按暂停处理，未访问。 | 受阻 | 仅用户解除暂停才定点恢复。 |
| SRC-ZAI | 复用 Daily 官 Research、具名路由与出窗活动归属。 | 受阻 | 原年月/旧前端索引不足以确认具体历史日。 |
| SRC-BYTEDANCE-SEED | 复用 03-10 COMET 开放、Seedream 2.0 具名项目/技报以及 [03-15 切片](../../03/15/README.md)。 | 已检查 | 保留原观察与截止范围，不重采已审实质修订。 |
| SRC-BAIDU-ERNIE | 七日报技术门户与具名制品；ERNIE 4.5/X1 正式发布 03-16。 | 受阻 | 近窗历史 Blog/Research 切片仍缺；不由窗外公告推空。 |
| SRC-XIAOMI-MIMO | 七日报的具名首发日期核验。 | 不适用 | MiMo 发布晚于本窗。 |
| SRC-MINIMAX | 每日中英 Research/Agent Blog、具名同期界限。 | 受阻 | 03 月部分已改站目录不可按日定位。 |
| SRC-ARXIV | 复用日报公告批次；旧稿额外具名 ID 对 exact DOI、v1 公告范围与原件定点检查。 | 已检查 | [DISCOVERY](./_sources/DISCOVERY.md) 给出具名停止点和隔离项；没有重抓日报全组，未用 Catchup。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 与 [Small 3.1 官方日期](https://docs.mistral.ai/resources/release-notes/2025-03-17-mistral-small-3-1-release)。 | 已检查 | 03-17 属后窗；只据可见近邻记录。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)、[OLMo Release Notes](https://docs.allenai.org/release_notes/olmo-release-notes/index.html)、[03-13 制品及工程文](https://allenai.org/blog/olmo2-32B)。 | 已检查 | 证实具体模型/入口，Papers 年标不等精确日索引。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 最早现存 05-29、Blog 01-16 具名 Finetuning 与其后产品边界。 | 已检查 | 仅可访问日期切片。 |
| SRC-PHYSICAL-INTELLIGENCE | [官方项目清单](https://www.pi.website/) 所见 02-26 Teaching Robots 到 04-22 π0.5。 | 已检查 | 源站一次 429，所取的是可用公开索引，不外推完整档案。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 现存列表 2024-12-02 到 2025-09-16。 | 已检查 | 不以空档否定所有历史研究。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 与主页，现存两侧公告日期为 2024-09-04、2025-07-03。 | 已检查 | 无所见技术正文。 |
| SRC-REFLECTION-AI | Blog / News，历史露出线索为窗前公司发布、其后具名产品。 | 受阻 | 尚无可核本窗技术原件或日期有界的历史目录。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 官方 2026 成立。 | 不适用 | 晚于历史窗。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可见技术卡从 09-10 起。 | 已检查 | 不将机构成立新闻当机制发布。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)，02-28 融资帖与 04-15 INTELLECT-2 相邻。 | 已检查 | 只封此公开 Blog。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 对照 03-04／03-12–13／03-21；窗内具名内容为 AI Scientist 影响、暂缓。 | 已检查 | 不扩读暂缓工作流。 |
| SRC-RECURSIVE | [Updates](https://www.recursive.com/updates)，当前尝试无法取得完整回应，所见 2026 公开线索不能代表历史。 | 受阻 | 缺日期有界历史列表。 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 当前历史首端在 2025 年末。 | 已检查 | 只覆盖现存目录。 |
| SRC-SAND-AI | [研究列表](https://sand.ai/research/) MAGI-1/MagiAttention 三个具名入口实际日期均从 04-21 起。 | 已检查 | 不把 2026 年 3 月卡和建仓字段当 2025 发布。 |
| SRC-EVERMIND | [官网](https://evermind.ai/) 请求超时，已有早期资料未到本窗。 | 受阻 | 无日期可核的当时原件，非零命中断言。 |
| SRC-METR | [03-11 原文](https://metr.org/blog/2025-03-11-good-for-ai-to-reason-legibly-and-faithfully/) 与官方 [Research](https://metr.org/research/)。 | 已检查 | 03-11 为可读性与忠实性区分的论述，非新评测。 |
| SRC-PYTORCH | [v2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) 到 [v2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) 的当期稳定发布边界。 | 已检查 | OLMo 中途升级 2.6 不是当周 PyTorch 新事件；稳定发布不覆盖 nightlies。 |
| SRC-MEGATRON-LM | [0.11.0 PyPI](https://pypi.org/pypi/megatron-core/0.11.0/json)、2 月 RC0 与正式 tag，实际两个 DDP 文件做 SHA 匹配。 | 已检查 | 仅证 CPython 3.11 两个 wheel 的 Python 源，不测 ABI。 |
| SRC-DEEPSPEED | 公开包邻接 0.16.4（02-20）至 0.16.5（03-28 BJT），并看 Release 原件。 | 已检查 | 不回收 W08。 |
| SRC-VERL | 分发 0.2.0.post2（02-21）至 0.3.0.post0（03-30），对照公开发布线。 | 已检查 | 此通道不代表开发提交。 |
| SRC-VLLM | [v0.7.3](https://github.com/vllm-project/vllm/releases/tag/v0.7.3) 到 [v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0) 稳定标签及正式分发。 | 已检查 | 不把 0.8 开发线提前记入。 |
| SRC-SGLANG | 0.4.4 PyPI/Release 与确版 #4218/#4237；#3643 已归 W08。 | 已检查 | CUDA Graph/兼容组合未运行，不据标题宣称所有路径。 |
| SRC-TRITON-LANGUAGE | 3.2.0 到 3.3.0 官方标签与包邻接。 | 已检查 | 不宣称覆盖所有开发提交。 |
| SRC-FLASHINFER | v0.2.3、[#869](https://github.com/flashinfer-ai/flashinfer/pull/869) 与 [#912](https://github.com/flashinfer-ai/flashinfer/pull/912)，旧/新 tag API。 | 已检查 | 不将 per-head Hopper 和 sampler 变更拼成单因果。 |
| SRC-NCCL | [2.26.2 tag](https://github.com/NVIDIA/nccl/releases/tag/v2.26.2-1) 与 [exact 文档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html)。 | 已检查 | 只采用 launch/diagnostic/QoS 各自合同，不做分布式运行保证。 |
| SRC-HF-TRANSFORMERS | [v4.49.0](https://github.com/huggingface/transformers/releases/tag/v4.49.0) 至 [v4.50.0](https://github.com/huggingface/transformers/releases/tag/v4.50.0) 正式版本。 | 已检查 | 未把旧稿集成项目列表当本窗机制。 |
| SRC-KSERVE | 包 0.15.0rc1（03-08 BJT）到 0.15.0（03-31 BJT）近邻。 | 已检查 | 仅所见正式发布线。 |
| SRC-RAY | [ray-2.43.0](https://github.com/ray-project/ray/releases/tag/ray-2.43.0) 到 [ray-2.44.0](https://github.com/ray-project/ray/releases/tag/ray-2.44.0)。 | 已检查 | 仅正式版本，邻接日期见原始账。 |
| SRC-MCP | Protocol Release 与 SDK 1.4.0/1.4.1 比对；[WebSocket #179](https://github.com/modelcontextprotocol/python-sdk/pull/179) 与 [容器回退 #282](https://github.com/modelcontextprotocol/python-sdk/pull/282)。 | 已检查 | 当周 SDK 发布，不重新计 W08 callback 或新 spec。 |
| SRC-OPENREVIEW | 复用 [03-11 的 DeFT 具名复核](../../03/11/README.md)，区分 v4 实证与早期论坛日期。 | 受阻 | 早稿可见性缺口按原记录，不绕过。 |
| SRC-JAX | 旧稿触发，0.5.2（03-05）与 0.5.3（03-20 BJT）正式制品相邻。 | 已检查 | 无所见当窗稳定版本。 |
| SRC-TENSORRT-LLM | 旧稿触发，03-12 的 `0.18.0.dev2025031100` 与 04-02 才发布的 0.18.0。 | 已检查 | dev stub 不能作精确机制的正面证据。 |
| 表外：[Accelerate](https://github.com/huggingface/accelerate/releases/tag/v1.5.0) | 1.5.0 / .1 / .2 制品、确版 #3420 与 .2 patch。 | 已检查 | 不照抄“不受硬件或 PyTorch 版本影响”。 |
| 表外：[Cohere](https://cohere.com/blog/command-a) | 03-13 Command A 原公告可读；同期 model-card revision API 401。 | 受阻 | 缺当时可复核的 config/card；只据公告，不采用后续论文回填。 |
| 表外：[Kubernetes](https://github.com/kubernetes/kubernetes/releases/tag/v1.32.3) | 旧稿具名正式发行 / DRA patch 信号。 | 已检查 | 不做漏洞复现；只据普通软件维护与发布边界筛。 |
| 表外：[Luma AI](https://lumalabs.ai/news/inductive-moment-matching) | 03-11 发布文与 IMM 精确 v1 一家族。 | 已检查 | 宣传倍率不是全面服务收益。 |
| 表外：[Open-Sora](https://github.com/hpcaitech/Open-Sora/commit/febf3ad) | 03-12 公开项目与 03-14 技报 v1 一家族。 | 已检查 | 仅审本项目自己的机制和成本，不延伸暂停来源。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.4.4](https://github.com/sgl-project/sglang/releases/tag/v0.4.4) | 2025-03-13 | MLA 给 draft extend、target verify 各自绑定 paged/graph metadata；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 的逻辑身份/物理格式分责，保留后端实例。 |
| [FlashInfer v0.2.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.3) | 2025-03-11 | 抽样返回与随机源的兼容/正确性迁移，另有 Hopper FP8 prefill 路；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#random-seed-与确定性边界) 已写随机源/失败回退边界，独立 POST 通过。 |
| [Megatron Core 0.11.0](https://pypi.org/project/megatron-core/0.11.0/) | 2025-03-15 | 正式制品/新增可安装入口；实证 DDP 源与早期 RC 同，限装载和归约验证责任；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md) 已分通信组/DP 样本数，非机制首发。 |
| [MCP Python SDK 1.4.0/1.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.4.0) | 2025-03-13 | WebSocket 客户端接入，03-14 回退内部消息容器但不移除 transport；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md) 的 transport / negotiation / 授权分责。 |
| [NCCL 2.26.2](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html) | 2025-03-13 | 同设备多 communicator 的 launch-order opt-in 与并发发起诊断分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#并行策略怎样消费通信原语) 已写发起顺序/诊断边界，独立 POST 通过。 |
| [OLMo 2 32B](https://allenai.org/blog/olmo2-32B) | 2025-03-13 | 新的分阶段制品与异步 checkpoint 争用实证；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 的异步争用与频率/持久性，保留报告实例。 |
| [Accelerate v1.5.0–1.5.2](https://github.com/huggingface/accelerate/releases/tag/v1.5.0) | 2025-03-12 | Generator 随默认设备变更，并在当窗补旧 PyTorch 兼容；2 + 2 + 1 = 5 | 标准完成 | 仅报告：版本回归例，与 Ch20 的调用端抽样合同不同，不另改书。 |
| [Learning Few-Step Diffusion Models by Trajectory Distribution Matching](https://arxiv.org/html/2503.06674v1) | 2025-03-11 | 沿学生采样轨迹匹配加噪边缘而不逐条跑 teacher ODE；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已分 teacher 分布匹配、fake score 和逐样本组合。 |
| [Inductive Moment Matching](https://arxiv.org/pdf/2503.07565v1) | 2025-03-11 | 从头学跳步映射，用中间时点自举匹配端点分布；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已把组合自举与数据分布锚分开验收。 |
| [Optimizing Test-Time Compute via Meta Reinforcement Fine-Tuning](https://arxiv.org/html/2503.07572v1) | 2025-03-11 | 用相邻前缀下强制回答的期望得分差学习单位推理进度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 已分前缀效用、策略/验证器口径及过程真值。 |
| [GTR: Guided Thought Reinforcement](https://arxiv.org/html/2503.08525v1) | 2025-03-12 | 对推理文本施加纠正监督与动作受环境回报分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限仿真示范，不从语言形式改 Ch31 的奖励或行为默认。 |
| [Perplexity-Trap](https://arxiv.org/html/2503.08684v1) | 2025-03-12 | 把语言风格与相关性分开诊断密集排序偏差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) 已分检索相关性与可信证据；作为审计切片。 |
| [OmniMamba](https://arxiv.org/html/2503.08686v1) | 2025-03-12 | 共享状态主干，分理解/生成的编码、词表、头和 LoRA；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已分共享协议与模态读口。 |
| [QuoTA](https://arxiv.org/html/2503.08689v1) | 2025-03-12 | 用查询相关帧分数在固定主干预算内分配每帧 token；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的压缩可能遗漏短事件及回读原片段义务。 |
| [PerCoV2](https://arxiv.org/html/2503.09368v1) | 2025-03-13 | 层级分组熵编码与语义 side information 共同改变真实码率及重建；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 将熵码往返与重建、真实码率/速度分开验收。 |
| [Open-Sora 2.0](https://arxiv.org/html/2503.09642v1) | 2025-03-12 | 单次训练费用有具名配置；数据、时空 codec 与训练阶段共同约束成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工程组合未隔离单一设计收益，Ch24/25 不据标题改成本模型。 |
| [CINEMA](https://arxiv.org/html/2503.10391v1) | 2025-03-14 | 用联合条件与显式实体读口约束多主体视频生成；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的主体条件与身份区分，不把生成当身份事实。 |
| [Transformers without Normalization](https://arxiv.org/html/2503.10622v1) | 2025-03-14 | 用可学习点式饱和代替某些架构中依赖 token 统计的归一化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) 的逐元素饱和替代及训练非等价。 |
| [Charting and Navigating Hugging Face’s Model Atlas](https://arxiv.org/html/2503.10633v1) | 2025-03-14 | 对缺失资产父边做权重距离/时间的候选推断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) 的 lineage 为可追溯声明，推断只能找待核边。 |

## 4. 证据与知识整合

### [SGLang v0.4.4](https://github.com/sgl-project/sglang/releases/tag/v0.4.4)

正式包在北京时间 03-13 先可用、Release 页 03-14。`flashinfer_mla_backend.py` 的 draft-extend 与 target-verify 具有不同 prefill metadata；verify 有单独 paged wrapper 与 CUDA Graph 的实际 KV 索引/查询段数组。不是首次 prefix cache、并不是 Graph capture 免更新地址，也不能宣称任意 MTP 与所有 cache/chunk/硬件配置同时通过。已有 Ch51/Ch48 分责保持，详见[代码与测试](./_sources/ENGINEERING.md#sglang-044flashinfer-mla-的-nextn-元数据路径)。

### [FlashInfer v0.2.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.3)

#912 的旧 top-p/top-k 及相应联合路径可检查每行 `success`，由调用者决定排序回退，并从 uniform tensor 读值。新版迁至可选 `torch.Generator`、对应入口回 token IDs，不能照搬 tuple 解包/随机策略；chain speculative 仍回多项状态，不能笼统写“抽样全部只返回一项”。#869 是另一路 Hopper per-head 量化、SM90 layout 与 `pv_scale` 归一，不证明通用 FP8 KV、全硬件或端到端吞吐。两条确版、迁移和反侧见[工程证据](./_sources/ENGINEERING.md#flashinfer-023两个独立的行为变化)。

### [Megatron Core 0.11.0](https://pypi.org/project/megatron-core/0.11.0/)

两份上游制品（stable aarch64 与 RC0 x86_64）均校验哈希；解包后 DDP 和梯度 buffer 与正式 tag 完全一致。周窗增加正式发布入口，不是公式首发。单 optimizer instance 的 AVG 校验以实际 collective group 归一，多个 instance 另有层级约束；SUM 与 per-token loss 都不能混用这一断言。训练样本数、rank group、梯度单位、PP rank 无专家挂起限制各自核；不推定编译和整 wheel 等价。保留[确版原件与哈希](./_sources/ENGINEERING.md#megatron-core-0110正式制品入口非-ddp-机制首发)。

### [MCP Python SDK 1.4.0/1.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.4.0)

#179 提供可选 WebSocket client / `mcp` 子协议接入。#282 次日回退 `MessageFrame` 到原消息/异常的 stream 形状，不移除该 transport、不恢复出另一份 wire 规范，也不能推断宿主授权或业务事务发生变化；W08 callbacks 已审。见[两个 SDK 相邻版本](./_sources/ENGINEERING.md#mcp-140141transport-与消息容器分开升级)。

### [NCCL 2.26.2](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html)

exact notes L121–129 明确同 device 的 implicit host launch 顺序默认关闭，要显式开启；host 竞发的独立检测默认开启；traffic class 是 QoS，IB/RoCE 已有配置有优先权。三者不是同一门。库仍不能把不同 ranks 上不相容的 collective 调用改正确或保证同时并行，未运行任何死锁、提交或吞吐试验。Ch36 已保留显式顺序旧方案并补此反例，待独立写后。

### [OLMo 2 32B](https://allenai.org/blog/olmo2-32B)

本周是 32B base、SFT、DPO、Instruct 及中间/RL 制品，13B 和 32B 已共用四路 anneal/soup，不是此周首创。1024 进程上传的实际争用下，作者同时调整保存频率和上传速率；不拆出哪个旋钮独得增益，不和 PyTorch 或 NIC 变化相加，也不以即时 MFU 抵全程进度。Ch35 的异步保存、资源争用与频率/回放边界已覆盖；实例不新增存储算法或书稿小节。

### [Accelerate v1.5.0–1.5.2](https://github.com/huggingface/accelerate/releases/tag/v1.5.0)

以 [#3420](https://github.com/huggingface/accelerate/pull/3420) 和 [.2 release](https://github.com/huggingface/accelerate/releases/tag/v1.5.2) 约束：1.5.0 为内部 Generator 指定默认 device，旧 PyTorch 不一定有调用的 `get_default_device()`，1.5.2 补该兼容并另修生产包 pytest import。1.5.1 的 tag 不是第三次 Generator 机制。最小回归是分别校验安装环境的依赖版本、默认 device 和种子，不凭能 import、某卡支持或一个测试就承诺旧环境全支持或随机流等价。此例限发布组合，长期 RNG 迁移以 FlashInfer 确版反例入 Ch20 协调。

### [Learning Few-Step Diffusion Models by Trajectory Distribution Matching](https://arxiv.org/html/2503.06674v1)

v1 §3.1–3.3 Eqs. (5–6) 沿学生的离散采样状态构造加噪边缘，用 teacher score 和另训 fake score 估计目标；不逐样本求解一条 teacher ODE。匹配跨多个时段的边缘不证明恢复 teacher 的联合路径分布或逐样本配对。附录 F.2 表 7 在同一 SD-v1.5 四步条件报告 noisy 31.35 vs clean 24.63 HPS，表 6 则给不同 solver 的交叉结果；这更支持目标/步/solver 成套验收，不是“四步一定比 25 步更快且更好”。[同窗多样性反侧](https://arxiv.org/html/2503.10637v1)把基础模型留在早期可以恢复部分多样性，也多付该段算力；不能对两篇做合并收益估计。

### [Inductive Moment Matching](https://arxiv.org/pdf/2503.07565v1)

[03-11 作者公告](https://lumalabs.ai/news/inductive-moment-matching)与 v1 §3、Fig. 2、表 1–2 一起读。在 marginal-preserving interpolant 下，学一次从 `t` 跳到 `s` 的隐式采样，把经中间时点的自举边缘作为比较对象，以 MMD 做分布匹配。不同于 TDM 依赖外部 teacher score；也不是要求两条样本路径端点逐点相等。定理依赖理想插值、群体目标和相应连续性/收敛假设；8 步 ImageNet-256 的作者 FID 1.99 与 CIFAR-10 2 步结果不能推出有限训练天然收敛、同等训练成本或统一“十倍”延时收益。

### [Optimizing Test-Time Compute via Meta Reinforcement Fine-Tuning](https://arxiv.org/html/2503.07572v1)

v1 §6–8 为同一问题多个前缀采样“现在回答”时的期望结果，鼓励前缀的进度差而不仅终局或一律长度惩罚。STaR 的前缀采样和 RL 的密集奖励不是免费的推理期自适应；RL 实验为 1.5B、16K 上限，两个底座的先前训练和题量不同（4,000 NuminaMath 或 919 AIME），表 1 应在各底座同数据内对照。进度是基于可判分答案的策略条件估计，不能当语义过程真值、跨任务统一停止或长度必降。

### [GTR: Guided Thought Reinforcement](https://arxiv.org/html/2503.08525v1)

v1 §4 Eqs. (3, 5) 与算法 1 将纠正后的 thought token 监督和由环境后果决定的 action PPO 分开，校正样本另有聚合缓冲。§5.3 Fig. 9/10 中去掉全程监督或 DAgger 有退化，把 SFT 扩到动作反而会将校正模型的幻觉带入执行。只采用训练目标分工及其反例，不把可读 thought 当模型因果机制；游戏/ALFWorld、外部 corrector 和额外 rollouts 都限制迁移。

### [Perplexity-Trap](https://arxiv.org/html/2503.08684v1)

v1 §3–4 将来源、困惑度和相关性拆开，在受控语料用回归和诊断对照支持“检索分数可能混入语言形式”这一质量风险。附录 B/C 的理论只涉及 encoder-only 双塔和 mean pooling 等条件，不能从该指标反推文本作者、相关性真值或抗操纵能力。只用于离线分层审计：在同主题、有独立标注的检索切片上按内容评价，不对生产库的文本做针对排序器的优化。

### [OmniMamba](https://arxiv.org/html/2503.08686v1)

v1 Fig. 2、§3.2–3.5：理解和生成共用 Mamba，却保有独立 encoder/词表/预测 head、任务 LoRA 及分段训练。§4.5 同一 RTX 4090/FP16 是有用硬件控制，但模型、codec、序列长度下的任务不全等；§4.6 消融也只在这些人口。证明“共享更新规则不要求共享读口”，不证明状态能回读所有既往位置、全算力等价或跨模型有同一倍率。

### [QuoTA](https://arxiv.org/html/2503.08689v1)

v1 §3.2–3.5 先用轻量 LVLM 与拆分 query 评分，再给采样帧不同保留量；这是输入删减，不是主干注意力无损近似。§4.4 表 3 的相同 token 预算中，采更多帧有赖于有判别力的评分才改善；漏采或误评分的证据主干无法补回。把解码、ViT、query/评分和回读算进全链条；任务依赖短事件时保均匀/原帧回读，而非用 VQA 分数证明故障恢复。

### [PerCoV2](https://arxiv.org/html/2503.09368v1)

v1 §4.2–4.4、§5.2 与附录 A.2–A.3：分组掩码按已解码边界建模并做熵编码，空间符号和 caption 边信息共同送入 SD3 重建。Kodak 0.03 bpp、FP32、去前 3 样本的慢档对照，SD3 版 PerCo 到 PerCoV2 编码 0.04→0.31 s、解码 3.08→3.35 s；延长自动 caption 可以改善感知分，却损像素还原。真实码流符号往返、感知重建、像素和时延分别验，不由低 bpp 或漂亮样例授无损、实时。

### [Open-Sora 2.0](https://arxiv.org/html/2503.09642v1)

[03-12 项目发布](https://github.com/hpcaitech/Open-Sora/commit/febf3ad)，技术稿 v1 随后 03-14。§2–4 的过滤/标注、3D 高压缩 autoencoder 与阶段化低分辨率运动训练共同改变可负担的 token 和训练工作量；Table 3 按每 H200 小时 2 美元估的是该生产训练口径，不代表含失败实验、全部上游资产和团队成本，不由对照基准推全行业预算或单因。证据只取本家族可分离设计/成本；不采暂停机构的对照。

### [CINEMA](https://arxiv.org/html/2503.10391v1)

精确 v1 §3.3 让联合 MLLM 读文本/参考并对齐到 MM-DiT，同时保视觉实体分支。§4.3 Fig. 7 把联合路径换成分离 T5/VAE 后，指定互动可落到非目标主体；Fig. 8 仍有多人身份混淆。这个对照支持在所测底座区分“识别指定实体”与“调好全局生成条件”，不授任意人物身份可靠保留或归属确认。

### [Transformers without Normalization](https://arxiv.org/html/2503.10622v1)

v1 §3–7 中 DyT 学一个标量 `alpha` 的逐元素 `tanh(alpha*x)`，再做按 channel affine，不读取当前 token 的均值或方差。它近似所测某些模型中观察到的输入输出形状，不保持 LN 的平移不变性，无法原样插入旧 checkpoint；初始化和架构仍需验证。附录 C 表 15 的 ResNet-50 BN→DyT 从 76.2% 退到 68.9%，也不由少归约导出任意 kernel 更快。Ch17 已把尺度控制、饱和和梯度条件分开，保现有 Pre-Norm 默认。

### [Charting and Navigating Hugging Face’s Model Atlas](https://arxiv.org/html/2503.10633v1)

v1 §4 Algorithm 1 先保已知父边，对其余用权重空间距离和时间顺序提候选，量化节点单独处理；§4.1 的血缘测试仅覆盖三个已知连通组，属性任务的标签另有 model-card 自动读出。例子支持补查疑似来源，不自动认定登记的 base model、许可证或继承关系。维护 Ch59 的身份和资产登记义务：候选边应留待确版资产与显式声明核对，不据距离写入可信 lineage。

**与日报一起读。** [03-13 Domain Draft](../../03/13/README.md#training-domain-draft-models-for-speculative-decoding)的训练监督资格和 token 接受率不回答 SGLang 当前后端 metadata 正确性；[03-14 TPDiff](../../03/14/README.md#tpdiff)的早低 FPS、晚补校正噪声也不是 TDM/IMM 的少步目标。日报 [PLADIS](../../03/13/README.md#pladis) 减少重复主干遍历不省新增 attention 处理，其性能反侧留在原件。这些已有证据不另起候选、不重复 Books。

## 5. 缺口与下一步

**已关闭的可执行工作：** [Ch20 和 Ch36](./_sources/ENGINEERING.md#独立写后复核)已通过实际独立 POST，完成 19 个周级家族、重要修订与纠错及分层排除复核。其他家族按已有覆盖或仅报告处置。

**本窗终态保留项：** [具名恢复点](./_sources/DISCOVERY.md#外部恢复点)分别覆盖日报历史目录、三个机构档案、OpenReview DeFT 对应早版、Cohere 同期配置和暂停项。均隔离，不用于正面证据，不进入 Books，不支撑无遗漏断言；只按原件和权限条件定点重开。TensorRT-LLM 的 03-12 开发包仅在可绑定该构建的固定源码或同版发布说明到达时重开，不复投稳定版。出窗事件仅留真实归属，不改 Daily、不派其他周。

## 6. 复核

复核者：主协调（非 W11 作者，也未写入此周两处 Books 正文）

结论：通过

首批六个工程或机构家族先独立准入，再核确版、必要反侧和 Books。终验逐份核 7/7 份 Daily 的路径、标题、窗口和独立回执，保留周源实际停止范围。19/19 家族复核；重取 12 项 arXiv DOI 的 Submitted/Registered，Open-Sora 分开 03-12 官方制品和稍后 arXiv v1。TDM/IMM 条件、角色读口、压缩码费用、有限生成预算均不外推。工程对照核 SGLang metadata、MCP 内部回退、FlashInfer 随机接口、Megatron 制品与 DDP 文件证据、OLMo 全程进度及 NCCL 两默认值。按来源和理由抽查错窗版本、Cohere 同期证据边界、Atlas 同名材料及 TensorRT 开发包。实际 Ch20/36 正文及相邻段通过独立 POST；未做 GPU 或论文复现。V3 和窗口回归不替代语义复核。
