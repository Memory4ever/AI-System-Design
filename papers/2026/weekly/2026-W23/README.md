# Weekly Research — 2026-W23

**规范：** V3
**窗口：** 2026-05-31 ～ 2026-06-06
**窗口说明：** 按 2026-11-22 用户授权恢复缺周并补遗漏。新增检查按北京时间七个自然日；[冻结旧档](./_sources/RESEARCH.md#冻结旧档与去重)保留原 06-01～06-07 窗口、全部 33 个旧候选及原日期和有效证据，不迁移、不重评，旧 Gate 不作本次验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:02:58+08:00

## 1. 结论

本周最有用的差额不是“通信更快”，而是**看到一次完成通知时可以读什么**。NCCL 2.30.7 把远端强通知、远端弱通知与本地计数分开；若多个 PUT 才能组成一份输入，最后一笔的弱通知不能代先前写入签收。这一接口约束已补入 Ch36，非书稿作者已读回。公开发行还披露两级 zero-SM 路径和已知限制；实现存在不证明无 CPU 开销或净吞吐提高。

EverOS 首版提供另一个分责例子：可编辑的持久记录已写入，与检索端已消费新版本是两次承诺。Gemma 4 12B 则把模态编码工作移进共同主干，而不是取消表示成本。共处理 6 个新家族（3 标准、3 因兼容／纠错／知识差额深入；1 处 Books 整合、2 已有覆盖、3 仅报告）；已验 Daily 及旧档不加总为新候选。具名日期冲突和外部来源缺口见 §5。

## 2. 来源覆盖

本周已验收 [06-01](../../06/01/README.md)、[06-02](../../06/02/README.md)、[06-03](../../06/03/README.md)、[06-04](../../06/04/README.md)、[06-05](../../06/05/README.md)、[06-06](../../06/06/README.md)、[06-07](../../06/07/README.md) 的自然日补充窗口正好覆盖 05-31～06-06。只复用各份真实检查、已处置证据和具名缺口；原小时窗、评分和旧日期归属不改。各源每日缺口与复核定位见[来源附页](./_sources/RESEARCH.md#逐日复用)。周频响应与停止界均是本窗口重新核表；用已取得官方响应时只复用原件，不借用其他周的结论。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 Daily 的 Research、RSS 日期切片与 Dreaming 的具名原件 | 已检查 | 仅实际可见时段；不复述已暂停应用，不推断历史无删除 |
| SRC-ANTHROPIC | 复用各 Daily 的 Research 历史分页，取实际日界及具名防御处置 | 受阻 | 有的历史段未恢复；不打开或复述攻防及范围外应用材料 |
| SRC-GOOGLE-AI | 复用 Daily 的 DeepMind、Research Blog 与 Agentic RAG；由 Transformers 新模型入口仅补 [Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/) 具名原文 | 受阻 | 只恢复一项，不关闭多日 Publications 历史目录缺口 |
| SRC-META-AI | 复用 Daily 实际官方列表及具名论文；旧版与当日补窗不混用 | 受阻 | 部分目标日正式研究目录或分页不可恢复 |
| SRC-QWEN | 复用 Daily 的 qwen.ai 迁站、可读中英目录与具名去重 | 受阻 | 个别目标日旧研究历史目录未识别，有限新 API 不补全部历史 |
| SRC-DEEPSEEK | 复用官网、News、API 实际日级切片 | 已检查 | 不扩查普通提交或历史删除稿 |
| SRC-MOONSHOT | 复用 Kimi Blog/官方仓库、具名版本及处置 | 受阻 | 平台目录旧尾和无日期 curated research 不代本周历史段 |
| SRC-TENCENT-HUNYUAN | 只复用已经验收的目标日实际列表证据，本轮停止整源新请求 | 受阻 | 现有证据仍有效；不触达、委派或改入口 |
| SRC-ZAI | 复用 Research 日期切片及发行说明；保实际分页边界 | 已检查 | 不推断未披露或已删除历史版本 |
| SRC-BYTEDANCE-SEED | 复用 Daily 的 publications 分页与可取得的技术博客段 | 已检查 | 不将 AI for Science 或未读历史恢复为任务 |
| SRC-BAIDU-ERNIE | 复用技术 Blog 和已读 repo/release 的日期邻段 | 已检查 | 仅原记录可见范围 |
| SRC-XIAOMI-MIMO | 复用技术 Paper/Blog、正式 Model Release 与 06-02 ASR 具名处置 | 受阻 | 部分 CSR 历史只返壳，已知版本发布日期不能补齐 Blog 目录 |
| SRC-MINIMAX | 复用中英 Research / Blog 目标段与 Agent Tech 可见卡 | 受阻 | 部分 Agent Tech 历史日期不可复得，不以当前五卡推断无遗漏 |
| SRC-ARXIV | 复用按题范围、实际公开公告及精确 DOI 联合日界；未重扫七日 | 受阻 | 实际筛选有效；若干具名日期、早稿、中心争议及部分历史日组缺口见 §5 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 06-23 OCR 4、06-24 connector 工程卡，向早读至 05-28 Vibe/Search Toolkit | 已检查 | 限官方可见卡片，不把窗外条目挪入 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 为精选／年份；[Latest 19–27](https://allenai.org/research?o=18) 06-12 olmo-eval→05-19 OlmoEarth | 受阻 | Latest 的日期邻界不能补齐无日标的精选论文历史切片，见 §5 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 与 [Blog](https://bfl.ai/blog) 06-17→06-04 on-device FLUX→06-03 顾问新闻→05-28 VTO；读具名产品正文 | 已检查 | 未披露 8GB 目标的可比机制/实测，不作性能采用 |
| SRC-PHYSICAL-INTELLIGENCE | 按用户要求停止整个登记源；未请求、重试或改用其他入口 | 受阻 | 保留停止，见 §5 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28→06-03 functional taxonomy→04-14；读 06-03 主文 | 已检查 | 旧 POMDP 功能拆分及产品例示，不作为新机制或对照证据 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 计算合作→2025-07-03 人员公告 | 已检查 | 限公开 Updates，不据此推断内部无研究 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 10-05 Beam→2025-08-09 Building Frontier Open Intelligence | 受阻 | Blog 已查；Newsroom 按授权停止 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见正式清单止于 03-10 launch | 已检查 | 仅实际公开 Updates 范围 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 05-11 Interaction Models／On-Policy Distillation；[News](https://thinkingmachines.ai/news/) 06-30→05-19→03-19 | 已检查 | 目录与正文的日期分别取值，不移相邻卡日期 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 06-22→True Agents→06-04 Nemotron 伙伴稿→05-30；核正文与独立元字段 | 受阻 | True Agents 公开日期口径跨窗，见 §5；06-04 合作说明已处置 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-15→06-05 RSI Lab（双语同件）→06-01／05-29→05-28；[组织入口](https://github.com/SakanaAI) 限博客指向项目 | 已检查 | RSI Lab 现页混有 09 月更新；只判创建研究组，无同窗新机制 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 06-11 训练/kernel 文章→05-13/14 公司报道 | 已检查 | 06-11 正文窗外，新闻不证明内部研究 |
| SRC-MIND-LAB | [Updates](https://macaron.im/mindlab) 06-07 Macaron-V1-Preview→05-29 MinT Cookbook | 已检查 | 可见官方日期窗，不借 HF 展示日或已停止的精确页面 |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) v1.1.2→v1.1.1 05-21→v1.1.0；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 已取得页面无发行卡 | 已检查 | 仅发行证据与相关目录，不把普通提交作公开版本 |
| SRC-EVERMIND | [官网 Blogs](https://evermind.ai/blogs) 06-08 前后卡；[EverOS Releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3) v1.0.1→v1.0.0，现场打开精确 tag、README、架构 | 已检查 | GitHub tree API 403 后停止；tag 原件支持所述分层，不授实现全审、实时性或安全 |
| SRC-METR | [Research](https://metr.org/research/) 07-21→05-19→05-11，[Updates](https://metr.org/updates/) 06-26→05-08，[Notes](https://metr.org/notes/) 可见卡片 | 已检查 | 不延展到操作性安全材料，不推断未披露评估 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.12.1 06-18→v2.12.0 05-14 北京 | 已检查 | 仅精准发行，不逐审普通 PR |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core_v0.18.0 06-23→core_v0.17.1 05-29 北京 | 已检查 | alpha 与稳定 Core 不互当版本证据 |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases) v0.19.2 06-17 北京→v0.19.1 05-27 | 已检查 | 限已发行，不用计划里程碑 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) v0.9.0→v0.8.0 06-01→v0.7.1 ，定点核 OPD 和兼容迁移 | 已检查 | 新发行非既有 PR 首发，不推通用收益，不审所有合入 |
| SRC-VLLM | [Releases p2](https://github.com/vllm-project/vllm/releases?page=2) v0.23.0 06-15→v0.22.1 06-05→v0.22.0 05-29 | 已检查 | v0.22.1 精确同件已冻存，不重新计分；保 Ray 端口/NIXL CUDA major 条件 |
| SRC-SGLANG | [Releases p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.13 06-13→v0.5.12.post1 05-27 北京；具名 issue #27462 与旧档同件 | 已检查 | issue 当前 roadmap 不证明事件日全量文本或实现；见 §5 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) v3.7.1 06-18→v3.7.0 05-08 北京 | 已检查 | 仅 kernel language 发行 |
| SRC-FLASHINFER | [PyPI 发布文件](https://pypi.org/pypi/flashinfer-python/json) 0.6.13rc1 06-10→0.6.12 05-30 北京 | 已检查 | 文件上传不是所有 source/tag 的发布凭证；不把 nightly 计候选 |
| SRC-NCCL | [Releases p1](https://github.com/NVIDIA/nccl/releases) v2.30.7-1 06-05 北京→nccl4py-v0.2.0 04-25 北京；核精确 release 和 GIN header | 已检查 | wrapper 与 core 分账；GitHub tree API 403 后停止，不宣称全面实现覆盖 |
| SRC-HF-TRANSFORMERS | [Releases p3](https://github.com/huggingface/transformers/releases?page=3) 5.11.0 06-11 北京→5.10.2 06-05 北京→5.10.1 06-03→5.9.0 05-20；核 CLIP 转换纠错 | 已检查 | LightGlue 披露为旧档精确同件，仅保防御界限；不触碰已停止 HF Papers 子项 |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) v0.19.0 06-14→v0.19.0-rc0 05-28；[p2](https://github.com/kserve/kserve/releases?page=2) v0.18.0 04-30 北京 | 已检查 | release 阶段不混作功能首次公开 |
| SRC-RAY | [Releases p1–p2](https://github.com/ray-project/ray/releases?page=2) 2.56.0 06-30 北京→2.55.1 04-23 北京 | 已检查 | vLLM 修 Ray 消费方式不是 Ray 项目同窗 release |
| SRC-MCP | [规范 Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 07-28 正式版→05-29 RC | 已检查 | 不把 RC 的版本名当日期；不请求已停止的 PR commit history |
| 表外：[Hugging Face Datasets](https://github.com/huggingface/datasets/releases/tag/5.0.0) | 旧档具名 5.0.0 发行，作为 breaking release 证据复用 | 已检查 | 格式转换不证明完整轨迹、执行效果或来源链 |
| 表外：[NVIDIA Nemotron 3 Ultra](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/) | 由 Prime 06-04 伙伴稿定点归并到同名官方模型、报告 | 已检查 | 不扩到 NVIDIA 历年目录；合作和模型机制不分拆重复计数 |

其余登记的按需入口没有发现具名触发；直接使用既有 Daily 对其窗内已发现的按需材料的处置，不重跑会议或项目目录。合作稿提及训练、推理或评测依赖不等于各依赖有独立的同窗关键发布。

## 3. 候选与判断

下表只列本轮新事件。冻结档的 33 个身份、原日期、旧评分和有效证据仍在[原件](./_sources/RESEARCH.md#冻结旧档与去重)。同一身份在 Daily 与旧档同时出现时，以自己的精确版本和窗口解释所引用结论，不比较两种评分或搬移日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [verl v0.8.0](https://github.com/verl-project/verl/releases/tag/v0.8.0) | 2026-06-01 | Legacy FSDP/Megatron worker 向统一 engine 迁移；异步 rollout 可配独立 teacher 计算策略蒸馏所需 logprob；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 作为当前版本兼容和受限部署证据，不新增训练目标或跨后端保证 |
| [Transformers v5.10.1](https://github.com/huggingface/transformers/releases/tag/v5.10.1) | 2026-06-03 | 更正训练样本计数、视觉数值精度；并入 06-05 v5.10.2 的 CLIP 转换纠错；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 限部署中的已知回归与修复条件，不授其他模型或 backend 正确性 |
| [Gemma 4 12B Unified](https://developers.googleblog.com/gemma-4-12b-the-developer-guide/) | 2026-06-03 | 去除专用深视觉与音频编码塔，输入用模态各自的浅投影交给共享 decoder；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-REPRESENTATION`，[Ch23 共同索引与实际融合深度](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共同索引与实际融合深度) |
| [NVIDIA Nemotron 3 Ultra](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/) | 2026-06-04 | 按域教师对学生自己的 rollout 作密集指导，rollout、教师评分和优化分阶段流水；迭代之间以新学生的 checkpoint 衍生下一轮教师；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 现有蒸馏与异步职责的此型号放大例，未把依赖和收益拆开独证 |
| [NCCL v2.30.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.7-1) | 2026-06-05 | 明确 remote signal 的前序／单 PUT 范围，和本地完成计数不可混用；2 + 2 + 2 = 6 | 深入完成 | 整合 — `TRAIN-DISTRIBUTED-TRAINING`，[Ch36 Kernel 内 Remote Memory](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) |
| [EverOS v1.0.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.0.0) | 2026-06-06 | 人可编辑持久记忆记录、持久索引变化队列和可重建检索索引分责；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-MEMORY`，[Ch77 Temporal Index](../../../../books/part-07-agent/77-memory.md#temporal-index-可以把生成式整理移出-write-critical-path) |

## 4. 证据与知识整合

### [verl v0.8.0](https://github.com/verl-project/verl/releases/tag/v0.8.0)

Release 原字段 `2026-06-01T11:24:51Z`。Highlights / Modern Training Stack 和 Breaking Changes 分开读：旧 worker 和入口的迁移是具体兼容变化，不是 FSDP/Megatron 被替代。定点联读 [#5604](https://github.com/verl-project/verl/pull/5604) 兼容迁移意图、[#6056](https://github.com/verl-project/verl/pull/6056) What does this PR do? / Test，取独立教师与异步学生 rollout 同管线，不把多 teacher、同步／全异步、框架 backend 三个轴合并成所有组合都已验证。PR 作者记录是 Qwen3-VL-2B student、文字与视觉两个不同教师、GSM8K／Geo3K、GRPO+k1、6×H100（rollout、训练、teacher 各两张）的流程测试；没有同质量同成本的稳态比较，不能把另一独立站上的 Nemotron 报告的实验或几套后端写成实测。release 自称下一版才纳入的 fully async TransferQueue 不当本版可用事实。

### [Transformers v5.10.1](https://github.com/huggingface/transformers/releases/tag/v5.10.1)

5.10.1 的 `2026-06-03T15:37:41Z` 为北京 06-03，5.10.2 的 `2026-06-04T18:43:06Z` 为北京 06-05。5.10.1 的两条定点纠错：[Trainer #45994](https://github.com/huggingface/transformers/pull/45994) 中 TP/EP-as-TP 会复制同一批样本；以全进程数补偿损失会重复计入相同 token，改为按实际参与的副本轴核对。作者在 8×H100 上用小型随机初始化 Qwen3-MoE 验证损失量级，不是收敛比较。[Gemma 视觉 #46277](https://github.com/huggingface/transformers/pull/46277) 则将乘法与随后的标准化保在 FP32，回落后才转回工作精度；先在 FP16 溢出，后续标准化无法修复。这是既有有塔 Gemma-4 视觉 pooler，不是下述 Unified 的实验证据，亦不承诺 BF16 输出逐位不变。

[5.10.2](https://github.com/huggingface/transformers/releases/tag/v5.10.2) 的 [#46406](https://github.com/huggingface/transformers/pull/46406) 与 [tag conversion mapping L497–498](https://github.com/huggingface/transformers/blob/v5.10.2/src/transformers/conversion_mapping.py#L497-L498) 表明，CLIP 视觉/文字具体类的前缀处理不能对共享 model type 的不同类无条件触发，Sam3 的嵌套 CLIP 投影是明确反例。三项都是可复查的版本级行为；不作全发行 PR 的深入审查、全面 checkpoint 兼容声明或复现结果。

### [Gemma 4 12B Unified](https://developers.googleblog.com/gemma-4-12b-the-developer-guide/)

开发者指南的 `datePublished=2026-06-03` 为日期级，按官方公开日登记工程披露；同一家族[模型发布稿](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/) 页面也显示 06-03，带时区的 `published_time=2026-06-03T16:00:00+00:00` 则落北京时间 06-04。两份都落本窗，不补造指南时分秒、网页先后或全球权重首发。指南 The Architecture：将 48×48 图像 patch 经单次矩阵投影并加入因子化的 X/Y 位置编码，16kHz 原波形按 40ms 切片后线性映射，统一交给 decoder。删除的是独立深塔，不是 patch/frame 边界、投影或下游表征开销。作者指南的演示、发布稿的模型比较不能控制训练、尺寸与推理设置，不能把质量、端侧时延或内存净收益全归删除编码塔；更不能称原始输入无处理。Ch23 现有论证已经区分模型共同权重与实际融合深度，早层仍可分别编码，保留独立编码器作为只在适用时放弃的分支，因此不重复写书。

### [NVIDIA Nemotron 3 Ultra](https://research.nvidia.com/labs/nemotron/Nemotron-3-Ultra/)

官方模型页与[技术博客](https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents/) 均为 06-04，博客 `article:published_time=2026-06-04T13:02:49Z`。在该 550B／55B active 模型上，博客 MOPD 节与图 4 支持 student rollout、对应域教师密集反馈、student 更新分责并流水，以及下一阶段可由更新后的 student checkpoint 初始化教师训练。它不是每个优化步骤更新教师或在线 EMA，也不能从厂商跨模型/跨 harness 的结果分离 MOPD、架构、精度和服务栈的独立效应。Prime Lab 的同日支持属交付伙伴事实，不证明另一个训练实现跟上述完全一致。暂不采用峰值倍率，不从后出的精确报告反推发布时的配方。

### [NCCL v2.30.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.7-1)

`2026-06-04T22:33:08Z` 为北京时间 06-05。[精确版 GIN header L23–101](https://github.com/NVIDIA/nccl/blob/v2.30.7-1/src/include/nccl_device/gin.h#L23-L101) 给出 strong/weak 远端完成操作和 weak local counter 承诺。强远端信号可见确认该上下文对相应 peer 的先前 put，弱远端信号只确认同它绑定的 put，本地计数也不证明远端可消费。其设计差额是如何选择完成范围，而不是推荐任意拓扑强同步。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) 中 `SF-2026-NCCL-2-30-7-GIN-COMPLETION-SCOPE` 实际保存在多段注册与最小排序例之间，已由非书稿作者读回正文及两侧。前序 fragment 另有依赖时，显式完成/同步或普通 collective 仍是回退。

同一 tag 的 Zero-SM Collectives 与 GIN Enhancements 分开：前者公开 AllGather/All2all 节点间 RMA CPU proxy、节点内 Copy Engines；不是 GPU 发起 GIN 的同义词，也不是“零 CPU”。Known Issues 明列两 rank CE 路径可能挂起、同 backing allocation 的多个 symmetric windows 可能发生 one-sided RMA 数据损坏；dev 修复不等于本 tag 修复。没有自跑 workload、硬件矩阵、带宽或端到端吞吐证据。

### [EverOS v1.0.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.0.0)

首版 tag 的 `2026-06-06T05:50:36Z` 确认本窗公开。[v1.0.0 架构](https://github.com/EverMind-AI/EverOS/blob/v1.0.0/docs/architecture.md#storage-three-piece-set) 的 Storage / Write / Read / Cascade 描述三层：Markdown 是对系统可编辑的持久记录；SQLite 记录同步状态、变化及回放；LanceDB 对文本/向量提供派生查询，热写入成功不证明检索已可见。以 tag 自述为限，“源记录”也不表示记录内容必然为真、所有写入原子提交、索引永不丢失或端到端新鲜度已经测量。Ch77 的 Temporal Index 明确后台维护、陈旧读与回源，且现有异步记忆段更进一步分离接收、提交与派生。保留这条教训而不重复写书，也不把后续版本的状态机倒写进首版。首版发行页明确链接窗外 [1.0.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.0.1) 加固；这里仅提醒外部标识和写入根目录需要独立约束，不把可编辑和可移植当安全保证。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books、性能／安全保证或无遗漏判断。恢复材料出现时仅重开指定项：

- Prime [True Agents Model the World](https://www.primeintellect.ai/blog/true-agents-model-the-world) 正文日期与早版官方目录为 06-05，同一正文的 `article:published_time` 和现官方 Blog 卡为 06-10。两个日期跨周；见[证据定位](./_sources/RESEARCH.md#prime-true-agents-同一原文的日期冲突)。只在作者发文记录、带历史可读时间的官方快照或站方明确勘误确认本体首公开日后重开，不能先评分或写书，也不因引用 PaW 重计已验论文。
- Ai2 精选 [Papers](https://allenai.org/papers) 未恢复目标日级清单；Latest 两个相邻可见卡不证明无其他发表。须目标 dated Papers 历史片段或具名同日原文，只重开涉及的目录与身份。
- `SRC-PHYSICAL-INTELLIGENCE`、Reflection **Newsroom**、腾讯混元的目标恢复请求、前期明确停止的 OpenReview/HF Papers 子项、W18 MCP 指定 commit history、W21 MLSys 虚拟会场均不再请求、重试、改入口或委派。只可在新的授权与可用原始材料同时具备时定点恢复。Reflection Blog 与七份 Daily 已有效原证不是这些被停止入口的替代通道。
- EverOS/NCCL 的 GitHub 递归 tree API 同一执行批次收到 403 rate limit，见[停止位置](./_sources/RESEARCH.md#技术补查范围与停止)。立即停止两处 API，不重试或换入口恢复递归树；当前版本化声明只取已读必要原件，不授目录或实现全覆盖。若将来待采用命题依赖不在已读原件的实现，只在精确版本的必要代码合法到达后复开对应命题。
- 历史旧档的 11 个未验证家族保留身份、原日期及缺失项，[旧档定位](./_sources/RESEARCH.md#冻结旧档与去重)指向 L1208–1236 的原表与重试边界；仅当各自精确版本正文／需要的事件时点 artifact，或已验 Daily 的同版本证据真正到达才定点重开，并与既成层对账。StreamMA 精确 v1 已见 06-05 Daily 采用，不能再把旧 v1 访问失败说成当前全局状态；可运行事件时制品仍不由 v1 正文或后出 v2 替代。SGLang #27462 需带 revision 的事件时设计/实现才可改称已落地，不用今日本体替代。原科技应用与安全观测不因存档而获得本轮正面采用。
- Daily 具名日期／中心结论及机构历史缺口按[逐日复用](./_sources/RESEARCH.md#逐日复用)隔离；只在其指明的精确原件、可信正文日期或必要勘误到达后重开。没有把七个日级独立验收改成周级“无遗漏”。

窗外线索：当前链接的 [Nemotron 3 Ultra 报告](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf) 封面标 06-09；§2.2 / 图3 有同训练 checkpoint 改 BF16 的有限仿照，以及该分支未解除原发散的反证。封面不等可证的 PDF 首公开回执，且后见精确实验不倒写本周的 06-04 产品公开事件；只保为后续窗口按真实时点核验的独立披露线索。

## 6. 复核

复核者：`root`（非周报作者）；Ch36 写后复核：`w23_recover`（非书稿写入者）。

结论：通过

实核七份已验日报、冻结 33 个旧身份、29 项周频及真实触发。六个差额各核有效原件：verl 的实际兼容迁移与 async teacher 的测试分开；Transformers 同一家族的训练、视觉和加载回归不证明所有路径；Gemma 指南是 06-03 日期级工程披露，带时区的后续发布稿在北京时间 06-04，不动任何旧候选；Nemotron 次轮教师初始化是阶段间，晚技术报告不倒填；EverOS 仅采用首个 tag 的已审架构，不借后版机制。NCCL 三种完成范围与语义适用条件已实写 Ch36，非写入者实际读回，无跨 peer、零 CPU、已修已知问题或实测性能外推。

抽检 Prime 正文/目录双日期、NCCL 精确 tag 与修复分支、EverOS 后发说明、旧 StreamMA 当前可用的同版 Daily 与仍缺制品。外部精确 API 停止及原件缺口按 §5 留待定点重开，不用作本窗正面证据。V3、局部链接与空白检查已执行，不替代来源验收。
