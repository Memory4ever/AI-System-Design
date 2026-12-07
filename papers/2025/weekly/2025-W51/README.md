# Weekly Research — 2025-W51

**规范：** V3
**窗口：** 2025-12-14 ～ 2025-12-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:19:30+08:00

## 1. 结论

vLLM 0.13 的 NIXL 兼容指纹在解释详细 KV 元数据前检查版本和类型，Ch50 新增这一接收次序。Megatron 的实际 Python 工件进一步把推理块分配、生成容量保留和 Flash MLA 物理条件分开。FlashInfer 的 release candidate 分别处理 ragged KV 描述符和可变 Q 解码资格。Nemotron 3 的 Nano 工件已在当周发布，后到的技术报告和其他型号各归其真实证据角色。

七份已验收 Daily 的 714 个原表行按 ID 或原材料 URL 归并为 714 个键，按原日期、证据和采用范围复用。新增或重要修订 34 个家族，深入 23 项、标准 11 项。Books 整合 1 项，已有覆盖 31 项，仅报告 2 项。五项同族重要修订不重复评分。具名外部日期与历史限制见 §5，独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-15, 12-16, 12-17, 12-18, 12-19, 12-20 的目标历史段仍有限。 |
| SRC-ANTHROPIC | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-15, 12-16, 12-17, 12-18, 12-19, 12-20 的目标历史段仍有限。 |
| SRC-GOOGLE-AI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-14, 12-15, 12-16, 12-17, 12-18, 12-19, 12-20 的目标历史段仍有限。 |
| SRC-META-AI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-17, 12-18, 12-19, 12-20 的目标历史段仍有限。 |
| SRC-QWEN | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-15, 12-16, 12-20 的目标历史段仍有限。 |
| SRC-DEEPSEEK | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-16, 12-17 的目标历史段仍有限。 |
| SRC-MOONSHOT | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-TENCENT-HUNYUAN | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 全源 Stop 及同身份材料保持，需用户明确重开。 |
| SRC-ZAI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-17, 12-20 的目标历史段仍有限。 |
| SRC-BYTEDANCE-SEED | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-17, 12-18, 12-19, 12-20 的目标历史段仍有限。 |
| SRC-BAIDU-ERNIE | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-XIAOMI-MIMO | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-14, 12-15, 12-17, 12-18 的目标历史段仍有限。 |
| SRC-MINIMAX | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 12-18, 12-19, 12-20 的目标历史段仍有限。 |
| SRC-ARXIV | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 具名缺口回核 12-15～19 原新榜和 12-19 cs.LG。 | 受阻 | 14 捕获是 12-12；20/21 捕获回放 12-19，保仍未闭的具名早稿；[材料处置](./_sources/PAPER_DELTA.md)。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 2026-01-21 至 12-17 OCR 3 至 12-09 Devstral 2。 [OCR 3](https://mistral.ai/news/mistral-ocr-3/) 与 [release notes](https://docs.mistral.ai/resources/release-notes) 12-18 格式选项各一角色；12-16 Small Creative 是 Labs 可用性。 | 已检查 | 无架构与独立文档复现；Small Creative 未披露需另采用的差额。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 和 [Latest Research offset 45](https://allenai.org/research?o=45) 见 [12-15 Bolmo](https://allenai.org/blog/bolmo)、[12-11 Molmo 2](https://allenai.org/blog/molmo2)、11-20 Olmo 3。 | 已检查 | Bolmo 作者技术和工件先于 12-18 arXiv，核心复用 [12-19 Daily](../../12/19/README.md#4-证据与知识整合) 的 2512.15586v1/Ch18。旧技术 landing 当次 TLS EOF，不能由后来正文反推当日逐字。Molmo 2 3/3 代码标签在后续，不倒填。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 从 2026-03 至 11-25 FLUX.2；[Blog](https://bfl.ai/blog) 查 FLUX.2 与其后 Series B。 | 已检查 | 融资及营销没有新的生成机制；不保证已删除历史。 |
| SRC-PHYSICAL-INTELLIGENCE | [原目录](https://www.pi.website/) 和 blog 共用源已实际 429，延续停止。 | 受阻 | 如得目标周官方切片或授权原稿，只核该身份。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 2026-01-21 World API 到 11-12 Marble、11-10。 | 已检查 | 可见段无本周新增机制；不覆盖删除史。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 当前可见入口无可精确定日的 2025 研究切片。 | 受阻 | 需具名本周官方材料或历史原件。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[News](https://reflection.ai/news) 实际目录到早期开放模型／ASIMOV。 | 受阻 | 历史库存不全，无可核本周新正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 最早自身事件 2026，机构 2025-W51 该入口尚无。 | 不适用 | 不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 12-12、11-07 在早侧，较新可见技术在 2026。 | 已检查 | 无本周已定新训练/数值事件。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 2026-01-01 RLM 到 11-26 INTELLECT-3；12-19 arXiv 2512.16144 已在 [12-20 Daily §5](../../12/20/README.md#5-缺口与下一步) 回链早技术家族。 | 已检查 | 无本周新方法正证。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 从 12-23 到 11-19/11-17，按模型和运行机制过滤。 | 已检查 | 12-23 归 W52。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 现页故事无可用 2025-12 原首文。 | 受阻 | 需具名新原稿或历史段。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 与 [Updates](https://www.mindlab.im/updates) 无可绑定本周的 PEFT/RL 原稿。 | 受阻 | 保精确历史页。 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases)、[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 页/窗口见 [日期范围](./_sources/RELEASE_RANGE.json)；[Research](https://sand.ai/research/) 的 MAGI-2 为 2026。 | 已检查 | 不用当前页面改写 2025 事件。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 邻接 2026-04 与 2025-12 EverOS、11-26 evaluation。 | 已检查 | 无已定本周新原文。 |
| SRC-METR | [Research](https://metr.org/research/)、[Updates](https://metr.org/blog/) 从 2026-01 到 12-09 Policies、11-19 Codex-Max；另读 [Notes](https://metr.org/notes/) 当前时间导航。 | 已检查 | 无已定新测评；SOC2 内部日期不改公开研究资格。 |
| SRC-NCCL | [官方 Release](https://github.com/NVIDIA/nccl/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-TRITON-LANGUAGE | [官方 Release](https://github.com/triton-lang/triton/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-MEGATRON-LM | [官方 Release](https://github.com/NVIDIA/Megatron-LM/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。core_v0.15.0 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-PYTORCH | [官方 Release](https://github.com/pytorch/pytorch/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-MCP | [官方 Release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-VERL | [官方 Release](https://github.com/verl-project/verl/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-VLLM | [官方 Release](https://github.com/vllm-project/vllm/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。v0.13.0 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-KSERVE | [官方 Release](https://github.com/kserve/kserve/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-DEEPSPEED | [官方 Release](https://github.com/deepspeedai/DeepSpeed/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-HF-TRANSFORMERS | [官方 Release](https://github.com/huggingface/transformers/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-RAY | [官方 Release](https://github.com/ray-project/ray/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。ray-2.53.0 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [官方 Release](https://github.com/ai-dynamo/dynamo/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。v0.7.1 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-SGLANG | [官方 Release](https://github.com/sgl-project/sglang/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-TENSORRT-LLM | [官方 Release](https://github.com/NVIDIA/TensorRT-LLM/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。v1.1.0 | 已检查 | 1.1.0 GA 与旧 RC 累计差异部分查得，定义精确 #9437；全量页面未能展开。 |
| SRC-FLASHINFER | [官方 Release](https://github.com/flashinfer-ai/flashinfer/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。12-18 v0.6.0rc1、12-20 v0.6.0rc2 和六固定 nightly | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-OPENREVIEW | 复用相关 Daily 具名早稿与 [本周补核](./_sources/PAPER_DELTA.md)。 | 受阻 | 原停止项继续停止，其余只有可核日期/版本限定早稿。 |
| SRC-MLCOMMONS | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-STANFORD-CRFM | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-LM-EVAL-HARNESS | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-MLSYS | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-USENIX | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-JAX | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-LLAMA-CPP | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-TORCHTITAN | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-KUBEFLOW | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-LLM-D | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-GATEWAY-INFERENCE | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-KUEUE | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-DEEPEP | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-DEEPGEMM | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| SRC-A2A | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
| 表外：[IEEE原出版](https://ieeexplore.ieee.org/document/11330332) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[LLRC作者](https://sidhantls.github.io/research/) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[sandbox作者](https://yanboyang.com/) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[SciTePress原出版](https://www.scitepress.org/Link.aspx?doi=10.5220/0011037900003209) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[LoopBench作者](https://ali-parsaee.github.io/) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ValuePilot作者](https://www.zlz.link/publication/conf_neurips25_value_pilot/) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[大学论文库](https://project-archive.inf.ed.ac.uk/msc/20247298/msc_proj.pdf) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 补检：[Crossref](https://api.crossref.org/works/10.1109/AIMLSystems67835.2025.11330332) | 沿 [原 12-14 日窗](./_sources/DAILY_REUSE.md#2025-12-14) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[EFLA作者仓库](https://github.com/declare-lab/EFLA) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ACL Anthology原出版](https://aclanthology.org/2025.coling-main.87/) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 补检：[具名原日期检索](https://www.google.com/search) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 检索受限 | 限原日实际读取结论。 |
| 表外：[arXiv公告与发号原规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[REMODEL作者先稿登记](https://api.datacite.org/dois/10.13140/RG.2.2.15123.54564) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[ACM后续正式出版登记](https://api.crossref.org/) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Springer AutoFSM](https://link.springer.com/chapter/10.1007/978-981-95-4088-4_29) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[IEEE/Crossref正式出版登记](https://api.crossref.org/works/10.1109/BigData66926.2025.11402145) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Zenodo CJE](https://zenodo.org/) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Reproducible AI workshop](https://reproducibleai.github.io/accepted.html) | 沿 [原 12-15 日窗](./_sources/DAILY_REUSE.md#2025-12-15) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[SGLang/Xiaomi技术Blog](https://lmsys.org/blog/2025-12-16-mimo-v2-flash/) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Preprints NN-Caption v1](https://www.preprints.org/manuscript/202512.0778) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[IEEE WhyText](https://doi.org/10.1109/ICDMW69685.2025.00245) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ACM IaC](https://doi.org/10.1145/3817608) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[CodeMetal Workflows](https://www.codemetal.ai/research/workflows-vs-agents-for-code-translation) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[CVF](https://openaccess.thecvf.com/) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[AAAI RoutingGen](https://ojs.aaai.org/index.php/AAAI/article/view/37030) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Dual作者artifact](https://github.com/ltgoslo/dual-language-models) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[MMGR作者artifact](https://github.com/Zefan-Cai/MMGR) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[MemFlow作者artifact](https://github.com/KlingTeam/MemFlow) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[EVOLVE作者artifact](https://github.com/showlab/EVOLVE-VLA) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[FLAME匿名artifact](https://anonymous.4open.science/r/FLAME-D83F) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[FOL作者trainer](https://github.com/ChunjinJiang/sgrpo/blob/ea98503ac7d297cabf893920394987a8d97c6d1f/utils/sgrpo_trainer.py) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[SDAR作者artifact](https://github.com/JetAstra/SDAR-VL) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[UNBRANDING作者artifact](https://github.com/gmum/UNBRANDING) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[RADAR作者evaluator](https://github.com/minaduki-sora/RADAR/tree/ec3cfa4cfd717683d5df5f30ab7cf10be96463c2) | 沿 [原 12-17 日窗](./_sources/DAILY_REUSE.md#2025-12-17) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Microsoft TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 沿 [原 12-18 日窗](./_sources/DAILY_REUSE.md#2025-12-18) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[Agent Skills specification](https://agentskills.io/specification) | 沿 [原 12-18 日窗](./_sources/DAILY_REUSE.md#2025-12-18) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ADRS作者文章](https://ucbskyadrs.github.io/blog/let-the-barbarians-in-how-ai-can-accelerate-system/) | 沿 [原 12-18 日窗](./_sources/DAILY_REUSE.md#2025-12-18) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 补检：[网页搜索](https://www.google.com/) | 沿 [原 12-18 日窗](./_sources/DAILY_REUSE.md#2025-12-18) 的具名原入口及止点。 | 检索受限 | 限原日实际读取结论。 |
| 表外：[PMLR GraFT](https://proceedings.mlr.press/v267/english25a.html) | 沿 [原 12-19 日窗](./_sources/DAILY_REUSE.md#2025-12-19) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ACL ClarityEthic](https://aclanthology.org/2025.ijcnlp-long.11/) | 沿 [原 12-19 日窗](./_sources/DAILY_REUSE.md#2025-12-19) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[IEEE](https://ieeexplore.ieee.org/document/11405274/) | 沿 [原 12-19 日窗](./_sources/DAILY_REUSE.md#2025-12-19) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[ACM](https://dl.acm.org/doi/10.1145/3779212.3790183) | 沿 [原 12-19 日窗](./_sources/DAILY_REUSE.md#2025-12-19) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[NeurIPS Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3151e460c41ba67dc55412861184ef35-Abstract-Conference.html) | 沿 [原 12-20 日窗](./_sources/DAILY_REUSE.md#2025-12-20) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[TechRxiv](https://www.techrxiv.org/) | 沿 [原 12-20 日窗](./_sources/DAILY_REUSE.md#2025-12-20) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Nunchaku](https://github.com/nunchux-ai/nunchaku) | 沿 [原 12-20 日窗](./_sources/DAILY_REUSE.md#2025-12-20) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[RUC-NLPIR ARPO](https://github.com/RUC-NLPIR/ARPO) | 沿 [原 12-20 日窗](./_sources/DAILY_REUSE.md#2025-12-20) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[SparseWorld](https://github.com/MSunDYY/SparseWorld) | 沿 [原 12-20 日窗](./_sources/DAILY_REUSE.md#2025-12-20) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[eLLM](https://github.com/lucienhuangfu/eLLM) | 沿 [原 12-20 日窗](./_sources/DAILY_REUSE.md#2025-12-20) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[NVIDIA Nemotron](https://research.nvidia.com/labs/nemotron/Nemotron-3/) | 12-15 作者家族页、Tech Blog、原工件和限定的后到白皮书/技术报告日期。 | 已检查 | 后到报告与未来 SKU 不倒填。 |
| 补检：[Internet Archive](https://archive.org/wayback/available) | 回放 12-15～19 原公告，只处理具名日期；12-20/21 实见 12-19。 | 已检查 | 只对已取得原公告、约定分类和具名身份负责。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Computer Use 逐步过滤](https://arxiv.org/html/2512.10962v1) | 2025-12-15 | 成功终局里仍有不能当监督的 GUI 操作，拆出逐步判断与轨迹筛选；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Dora 边缘混合并行](https://arxiv.org/html/2512.10990v1) | 2025-12-15 | 把整体延迟 QoE 和异构设备通信纳入分布式推理可行性，检验资源目标冲突；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [KBQA-R1](https://arxiv.org/html/2512.10999v1) | 2025-12-15 | 让候选逻辑式通过图谱 schema 的实际查询反馈，分开参考 SFT 和交互 RL；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Mixture of Bidders](https://arxiv.org/html/2512.10969v1) | 2025-12-15 | 将持续任务的专家分配改为显式机会/遗忘成本，检验当前任务与历史保持；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [NVIDIA Nemotron 3 Nano](https://developer.nvidia.com/blog/inside-nvidia-nemotron-3-techniques-tools-and-data-that-make-it-efficient-and-accurate/) | 2025-12-15 | 以少数全注意力层围绕 Mamba-2 与稀疏 FFN，可用 Nano 实物约束系统消费者；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [SDialog v2](https://arxiv.org/html/2506.10622v2) | 2025-12-15 | 增加模拟接触中心中按条件追问与工具 trace 各自的比较；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [TritorX](https://arxiv.org/html/2512.10977v1) | 2025-12-15 | 把生成算子按编译、运行及框架 OpInfo 属性测试逐层判定；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [多目标 GPU 调度仿真](https://arxiv.org/html/2512.10980v1) | 2025-12-15 | 分别评价放置碎片、队列饥饿及吞吐，控制同一作业混合；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [Dynamo v0.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.1) | 2025-12-16 | NIXL 适配、并行状态与输入停止参数的受影响分支各自核验；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md#三条系统路径) |
| [FSL-HDnn 后续机制报告](https://arxiv.org/html/2512.11826v1) | 2025-12-16 | 保旧单遍 HDC，新增分支提前退出与同类样本批量单遍时的芯片口径；重要修订，不重复评分。 | 深入完成 | 仅报告：保留特定实现和试验条件，尚无独立长期知识增量。 |
| [GH-PID 受约束随机输运](https://arxiv.org/html/2512.11859v1) | 2025-12-16 | 在硬终点分布下以软路径代价比较 guide，分别验收终点和路径总体；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [基于鞍点的训练相变诊断](https://arxiv.org/html/2512.11866v1) | 2025-12-16 | 把 L2 随扫下的表示盆地、局部鞍点及准确率跃迁一起量；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [演化优化器](https://arxiv.org/html/2512.11853v1) | 2025-12-16 | 用固定资源限制评估规则搜索出的 optimizer，区分入选 fitness 与独立迁移；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [LoopBench](https://arxiv.org/html/2512.13713v1) | 2025-12-17 | 在环状图着色里以收敛接近度与稳定性分别看协作策略；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Mistral OCR 3](https://mistral.ai/news/mistral-ocr-3/) | 2025-12-17 | 同一文档结果保文字、表格跨行跨列和下游结构读取条件；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [FlashInfer 0.6.0rc1 → rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0rc2) | 2025-12-18 | 分清 ragged-KV 地址语义和可变 Q 长度的执行资格；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md) |
| [GR-Agent](https://arxiv.org/html/2512.14766v1) | 2025-12-18 | 在显式缺边图上把规则推断和检索缺失回退分别设计和评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [InpaintDPO](https://arxiv.org/html/2512.15644v1) | 2025-12-18 | 把前景内和边缘外的偏好归属分开，找受损主体、边界及关系错误；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Megatron Core v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) | 2025-12-18 | 稳定工件中拆出 block allocator 并保生成储备和 MLA 布局约束；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md) |
| [SocialNav-MoE](https://arxiv.org/html/2512.14757v1) | 2025-12-18 | 诊断静止局部避让与移动行人反馈要分别测，限定安全/质量评价；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [zk-MCP 通信审计](https://arxiv.org/html/2512.14737v1) | 2025-12-18 | 将提交消息一致性、披露与验证对象分开，保持审计证据范围；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md) |
| [指令跟随的 Cousin Prompts](https://arxiv.org/html/2512.14754v1) | 2025-12-18 | 把合规从单原始 prompt 改为同题约束变体的联合可靠性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [AdaGradSelect](https://arxiv.org/html/2512.15764v1) | 2025-12-19 | 用短梯度探测筛一组 transformer 块作实际更新，注意独立层预算；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [CodeMem](https://arxiv.org/html/2512.15813v1) | 2025-12-19 | 把可复现流程作为版本化代码资产，分开录制成功、重跑及应用效果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [DPO 联盟的数据估值](https://arxiv.org/html/2512.15765v1) | 2025-12-19 | 共享 reference 下由单来源策略近似组合，分开理想可加与实际训练拟合；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [IPNet 物理短期状态](https://arxiv.org/pdf/2512.15829v1) | 2025-12-19 | 用人工器件残余状态承载有限短期时间信息，与软件记忆模块同场对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留特定实现和试验条件，尚无独立长期知识增量。 |
| [LOOPRAG](https://arxiv.org/html/2512.15766v1) | 2025-12-19 | 按可验循环属性提取和匹配转化用例，生成后再测普通程序等价/速度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Large Video Planner](https://arxiv.org/html/2512.15840v1) | 2025-12-19 | 把视频计划、动作后处理以及机器人真实执行分别比对，检验视觉 plausible 的不足；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [NeuroInv](https://arxiv.org/html/2512.15816v1) | 2025-12-19 | 将 LLM 提案与 weakest-precondition 的符号验证分离，考察多循环条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [SHARe-KAN](https://arxiv.org/html/2512.15742v1) | 2025-12-19 | 样条边形状共享与幅度分别编码，区别 magnitude pruning cliff 与量化重用；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Speculative Tool Calls 的等待成本](https://arxiv.org/html/2512.15834v1) | 2025-12-19 | 在良性只读工具模型中把分支接受率、缓存、等待和推理资源分别评价；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [TensorRT-LLM v1.1.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0) | 2025-12-19 | 同族稳定支路修正 NVFP4 swizzled scale 的 rank/layout 交接；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [vLLM v0.13.0](https://github.com/vllm-project/vllm/releases/tag/v0.13.0) | 2025-12-19 | 在解析详细 KV 元数据之前限制已知不兼容，后续执行分区和数据迁移另验；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面) |
| [Ray 2.53.0](https://github.com/ray-project/ray/releases/tag/ray-2.53.0) | 2025-12-20 | 把 broker offsets、表格式更新和集群资源申请从同一 Data 执行路径拆分；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |

## 4. 证据与知识整合

各候选使用当时可核验的精确正文；Daily 已验内容单独沿原事件。

### [Computer Use 逐步过滤](https://arxiv.org/html/2512.10962v1)

[原 New #3](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item3)。v1 §§3–4／Tables 2–3。作者模型轨迹先过成功筛，再从中区分可靠步骤供 SFT；表中 thought augmentation 另为干预。保普通图形任务、固定训练池与 Pass@1/4，未核标签独立或高风险动作，不复现真实界面或越权行为。Ch29 已按监督目标与错误步骤定义有效人口。

### [Dora 边缘混合并行](https://arxiv.org/html/2512.10990v1)

[原 New #17](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item17)。v1 §§3–5、Table 2–3/Figs.8–9、17。六种异构终端、两台边缘服务器，训练与推理分别测时；先设该负载的 QoE 延迟，再看网络干扰下可用计划，不把吞吐最高自动等同每请求最省。受测设备、压力及能耗模型须保，未证通用边缘或跨模型实时服务。Ch56 已按 SLO 与布局分账。

### [KBQA-R1](https://arxiv.org/html/2512.10999v1)

[原 New #21](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item21)。v1 Figs.1–4 与方法/结果。带参考拒采为产生初始有效轨迹，后续环境反馈改变可生成轨迹；在 WebQSP 等封闭图谱里，查询执行成功仍不能保证语义对应题面。受测图谱、分解、执行和评价各自计费用。Ch76 已有证据检索与任务验证。

### [Mixture of Bidders](https://arxiv.org/html/2512.10969v1)

[原 New #9](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item9)。v1 §§3–4／Table 1、五种子 Split-MNIST。以预测损失与 EWC 给同批次专家的可见 proxy；竞价机制需要正确成本假设。玩具任务下结果不能证语言模型 router 抗遗忘、公平或整体成本更低。Ch21 已有专家资格、路由目标与负载校验。

### [NVIDIA Nemotron 3 Nano](https://developer.nvidia.com/blog/inside-nvidia-nemotron-3-techniques-tools-and-data-that-make-it-efficient-and-accurate/)

[同日 Research](https://research.nvidia.com/labs/nemotron/Nemotron-3/) 和 [Newsroom](https://nvidianews.nvidia.com/news/nvidia-debuts-nemotron-3-family-of-open-models)，作者 Tech Blog Fig.1/Hybrid MoE 与 Nano Availability。30B total/约 3B active 的 Nano 公开当日，配置和 BF16 权重见 [作者卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)；卡片 Git 历史只保工件内容，不能推访问开放更早。量化、批量、长度和硬件控制影响 throughput，不采用宣传倍率或人与任务类型无关的上下文效果。Super/Ultra 当日是未来公告。当前 PDF 封面 12-23、白皮书 12-24，后到方法与定量证据归 W52，不能倒填。Ch21 已有专家活动量、全局上下文与容量的区分。

### [SDialog v2](https://arxiv.org/html/2506.10622v2)

[原 Replacement #465](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item465)。[v1](https://arxiv.org/html/2506.10622v1) 已依 persona、合成对话及评价示例形成 toolkit。v2 §4.1–4.3/Table 1/Fig.2 增四种 Qwen3 尺寸、每尺寸共 200 个模拟对话的 Case A/B，Ask-Verify 由裁判判行为，Tools-OK 用规则查目标 trace。A/B 不是现实授权流程，更大模型询问率或可读性不直接等同工具遵循、真实效果或安全；保模拟用户、后端混用和全部评估费用。Ch66 已有程序化评价与裁判各自职责。

### [TritorX](https://arxiv.org/html/2512.10977v1)

[原 New #13](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item13)。v1 §§3–4／Tables 1–2。读取 linter 和 JIT／OpInfo 验收对象，真实 MTIA 与下一代模拟明确不同；通过的是受测算子和配置覆盖，不证明未测语义、优化质量、显存峰值或生产加速。Ch49 已按算子语义与执行计划分验。

### [多目标 GPU 调度仿真](https://arxiv.org/html/2512.10980v1)

[原 New #15](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item15)。v1 仿真设置、Fig.1 及结果；64 GPU/8 节点、1000 个训练/推理作业，在预测 backfill、priority 和 batch 候选上看不同目标。模拟固定工作量、到达和执行时钟，实际集群资源碎片、故障及抢占成本不可据此保证。既有 quota/admission 章节分开调度效率及公平。

### [Dynamo v0.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.1)

[实际标注基线 release/0.7.0.post1→v0.7.1](https://github.com/ai-dynamo/dynamo/compare/release/0.7.0.post1...v0.7.1) 12 commits、104 files；通用 v0.7.0 比较 18 行历史含被回滚 #4824，不能据依赖版本先后授稳定。#4860/#4862 修改 NIXL 字节/并发交接，只对实际运行时实现；#4858 规范预处理 stop 字段，#4908 移除 ignore_eos 把 min_tokens 绑 max_tokens 的分支，保其他终止处理。静态版差不足声称并发普遍提速或安全终止；Ch52 已有传输、预处理和调度分责。

### [FSL-HDnn 后续机制报告](https://arxiv.org/html/2512.11826v1)

[原 New #16](https://web.archive.org/web/20251216072901id_/https://arxiv.org/list/cs/new#item16)。[2024 原 ESSERC 稿](https://arxiv.org/html/2409.10918v1) 已有同一 40nm/HDC 单遍/分组权重核心，未披露本稿 §V.A–B 的退出/组批。Fig.11 先定初次可停层与连续预测确认数，Fig.12 复用同批权重；Figs.16–18 保 ResNet-18 及 5/10-way、5-shot 的深度/质量与时能，跨芯片图有分辨率归一和其他工作估计。连续确认和组批的成本各付，不推通用 Transformer 或不同硬件。在此沿具体芯片证据，不新增长期书稿。

### [GH-PID 受约束随机输运](https://arxiv.org/html/2512.11859v1)

[原 New #46](https://web.archive.org/web/20251216072901id_/https://arxiv.org/list/cs/new#item46)。v1 原 Green-function/终点条件与 Figs.1–3。仅在线性可解及给定 Gaussian-mixture 支持中讨论可算 score；导向形状或刚度可改变路径集中而目标端点相同，示例属于理论/合成域。不能证明通用 diffusion 条件、真实图像保真或数值求解的实际资源收益。Ch24 已区分目标分布和轨迹。

### [基于鞍点的训练相变诊断](https://arxiv.org/html/2512.11866v1)

[原 New #52](https://web.archive.org/web/20251216072901id_/https://arxiv.org/list/cs/new#item52)。v1 §§2–4／Figs.1–3；小网络不同数字类别在局部 geometry 的数值证据。L2 变化同时改变目标，局部 Hessian 与连接路径并不能识别任意深网的全局损失地貌或模式连通。后续期刊非这次原稿当天公开的来源。Ch28 已有谱/优化与条件地貌的分责。

### [演化优化器](https://arxiv.org/html/2512.11853v1)

[原 New #40](https://web.archive.org/web/20251216072901id_/https://arxiv.org/list/cs/new#item40)。v1 §§3.1–3.3、4–6／Table 1、Fig.1。搜索以训练短跑和该基准准确率组合为 fitness，搜索发现的配方只支持所试小网络及 CIFAR；训练、候选试跑和选择预算单列。已参与适应度的人口不能当未见验证，不能将小试结论直接替换 AdamW 或所有 bias correction。Ch28 已有学习率/optimizer 等预算与域外边界。

### [LoopBench](https://arxiv.org/html/2512.13713v1)

[原 New #20](https://web.archive.org/web/20251217073224id_/https://arxiv.org/list/cs/new#item20)。v1 §§3–5／Table 1、Figs.2–3，封闭 C3/C5/C11，Soft Colorer FP 近最优表现仍强于模型。模型历史策略变化是该图输入及停顿行为，不是开放多 Agent 协作因果、策略真实可解释或可靠。Ch82 已有拓扑、局部动作与终局协调证据。

### [Mistral OCR 3](https://mistral.ai/news/mistral-ocr-3/)

作者发布 12-17，[发布日志](https://docs.mistral.ai/resources/release-notes) 的 OCR3 与 OCR API 输出选项 12-18，工件角色不同。模型 ID mistral-ocr-2512，markdown 里可重建 HTML 表格的 rowspan/colspan 与图片，不把纯文字得分当原结构重建证明。74% 是作者用自定对照和 fuzzy match 的内部胜率，数据和完整权重均未披露，不支持跨形式全部更好。Ch23 已有文档视觉保真和实际消费者结构读取。

### [FlashInfer 0.6.0rc1 → rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0rc2)

[rc1 原版](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0rc1) 12-18 和 [rc1→rc2](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.0rc1...v0.6.0rc2.patch) 12-20。#2134 只在 TRT ragged TMA descriptor 归零负 batch stride，#2125 成对传 max_q_len 和 cum_seq_lens_q 是 trtllm-gen 支路，XQA 明拒这组可变 Q 参数；#2244 删除特定 sm120 gemm 中同步旨在 graph capture，未测全路径。只保各 kernel 边界和指定硬件，Ch47 继续拥有物理布局与消费者条件。

### [GR-Agent](https://arxiv.org/html/2512.14766v1)

[原 New #52](https://web.archive.org/web/20251218073045id_/https://arxiv.org/list/cs/new#item52)。v1 §§3–5／Tables 1–3 及相关消融，完整图与缺失图人口明确；从同一图导出的 rules、证据和可回答性都须保存。检索可达不证明相同事实在开放世界真实或任意跨域迁移。只保封闭知识图题和约束。Ch76 已有可用证据、缺口与由谁判定。

### [InpaintDPO](https://arxiv.org/html/2512.15644v1)

[原 New #384](https://web.archive.org/web/20251218073045id_/https://arxiv.org/list/cs/new#item384)。v1 §3、Fig.2–3、§4 Tables 1–3。数据偏好定义与区域目标不是同一支，受测人审 ELO、自动分数和修补区域分别比较。偏好更高不能证明逐像素守边或观察真实世界关系，所有生成/评分成本计入。Ch24 已有 mask 条件、原内容及生成器消费身份。

### [Megatron Core v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0)

[PyPI rc7](https://pypi.org/pypi/megatron-core/0.15.0rc7/json) 10-06 与 [GA](https://pypi.org/pypi/megatron-core/0.15.0/json) 北京 12-18，CP311 x86_64 原 wheel 直接解读。dynamic_context 新 allocator 区分通用与保留的块，实际 Flash MLA 分支断言 block size 64，fused append 明确物理 stride。rc1/2 旧暂缺/硬容量不再重计。公告提 HybridEP，但两 wheel 及 exact tag 对应 dispatcher 同字节，核 config/fused_a2a 不含具体实现，不用新闻充当已支持。未运行，Ch40 已把训练 owner 与推理消费者分开。

### [SocialNav-MoE](https://arxiv.org/html/2512.14757v1)

[原 New #46](https://web.archive.org/web/20251218073045id_/https://arxiv.org/list/cs/new#item46)。v1 方法、数据设置与结果。保封闭良性导航的模拟交互、时序和若干模型速度，视觉策略参数/帧率与实际规划成功不同。任务训练和部署条件变化，不能从模拟或个别轨迹授真实人群安全、控制可靠。Ch26 已有闭环状态和真实环境验收。

### [zk-MCP 通信审计](https://arxiv.org/html/2512.14737v1)

[原 New #30](https://web.archive.org/web/20251218073045id_/https://arxiv.org/list/cs/new#item30)。v1 系统模型、Fig.3 及 evaluation。作者原型只证明该声明、输入承诺和假设下的验证性质，不能由可验 transcript 授远端服务授权、真实效果或所有消息完整性。计算成本和证明生成/验证分账，未做实网检验，不含攻击或绕过。Ch83 已有协议证据与真实权限职责。

### [指令跟随的 Cousin Prompts](https://arxiv.org/html/2512.14754v1)

[原 New #43](https://web.archive.org/web/20251218073045id_/https://arxiv.org/list/cs/new#item43)。v1 §§2–4、Table 1／Figs.2–3、可靠率和置信估计对照。程序 validity 检查保要求可满足，增加变体数或复杂度改变 reliable@k 人口。约束变化不等同自然语义泛化，聚合稳定不能由单次 pass 导出，模型选择也应持独立题。Ch66 已有联合/边际结果和评价身份。

### [AdaGradSelect](https://arxiv.org/html/2512.15764v1)

[原 New #20](https://web.archive.org/web/20251219034445id_/https://arxiv.org/list/cs.LG/new#item20)。v1 §3.2–3.3、§§4–6、Table 1、Figs.1–3。选中的块执行全参数更新，梯度探测和选择耗费额外；与 LoRA 比是不同更新空间而非等 rank 的方法比较。三个受测小模型和两个数学集局限，GPU 使用峰值、时延和质量都要分开。Ch30 已有层选/低秩边界。

### [CodeMem](https://arxiv.org/html/2512.15813v1)

[原 New #60](https://web.archive.org/web/20251219073225id_/https://arxiv.org/list/cs/new#item60)。v1 §§3–5／Figs.1–2、Tables 1–3。只读封闭良性工具的 replay 和版本依赖，摘要辅助发现不能替宿主授权；可编译代码、不变输入以及受测回放不能给任意真实外部副作用确定性。票数、路由延时和重跑测量不给生产保证。Ch81 已有执行资格与工作流资产上下文。

### [DPO 联盟的数据估值](https://arxiv.org/html/2512.15765v1)

[原 New #21](https://web.archive.org/web/20251219034445id_/https://arxiv.org/list/cs.LG/new#item21)。v1 §§2.2–4、Alg.1、Eq.5–7、Fig.2。解析等价依赖 KL 目标的理想最优策略和一致 reference/温度，有限 DPO 得到的策略仅近似；SmolLM-135M 四来源估值用两 reward，16 个组合求值仍付费。Shapley 精确仅对近似组合定义，不能从图推真实联合训练因果。Ch34 已有同 reference 的目标支持边界。

### [IPNet 物理短期状态](https://arxiv.org/pdf/2512.15829v1)

[原 New #69](https://web.archive.org/web/20251219073225id_/https://arxiv.org/list/cs/new#item69)。41 页精确 PDF §§3、5/Figs.3、5 与 Methods，人工 8 个 MTJ 串行复用出 49 个逻辑记忆单元，只有这一层硬件执行，训练和其余层仍软件。600 帧录像转角离线比较有原软件时序、去记忆和 LSTM 对照，不能当真实道路部署或安全。DVS 手势顺序切片和结构位置消融属另一协议；能耗比较限在作者估算的附加时序组件，不能代全网物理实测。只保有限计算介质证据，不连接生物脑机制或更大生成模型。

### [LOOPRAG](https://arxiv.org/html/2512.15766v1)

[原 New #30](https://web.archive.org/web/20251219073225id_/https://arxiv.org/list/cs/new#item30)。v1 §§2–5／Tables 1–3。PolyBench/TSVC/LORE 的 pass@k 和编译执行时间分开。原有等价 checker、选例、编译器与 flags 仍决定有效性，固定 k=7 的质量比较不证明所有优化无错误或总代价净省。Ch49 已有编译合法性、目标成本和实跑资格。

### [Large Video Planner](https://arxiv.org/html/2512.15840v1)

[原 New #72](https://web.archive.org/web/20251219073225id_/https://arxiv.org/list/cs/new#item72)。v1 §§3–5、Tables 1–2；作者八个训练数据来源，100 个用户提示的视频计划评价另有几项有限实体运行，二者不是同人口。只保封闭操作与动作轨迹映射，保模型推理和后处理费用及无充分物理约束的失效，不授开放世界安全。Ch26 已有动作解码与真实效果度量。

### [NeuroInv](https://arxiv.org/html/2512.15816v1)

[原 New #62](https://web.archive.org/web/20251219073225id_/https://arxiv.org/list/cs/new#item62)。v1 §§2–4／Figs.1–3、Tables 1–2。程序分段产生不变量候选，符号求解器在其自身语义与给定前提下确认结果。作者基准成功率不能代外部真实程序验证，也没有额外证明 solver 资源上限、循环外环境或并发安全。Ch49 已有改写搜索和合法条件。

### [SHARe-KAN](https://arxiv.org/html/2512.15742v1)

[原 New #3](https://web.archive.org/web/20251219034445id_/https://arxiv.org/list/cs.LG/new#item3)。v1 §§3–5／Table 1、Figs.1–2。作者小型视觉 KAN 在 PASCAL VOC，Int8 压缩有效状态和 Ampere L2 测量是各自口径；shape 字典、查表及峰值 footprint 不等通用 Transformer 延迟。Ch54 已分量化后的工作集、常驻和显存路径。

### [Speculative Tool Calls 的等待成本](https://arxiv.org/html/2512.15834v1)

[原 New #71](https://web.archive.org/web/20251219073225id_/https://arxiv.org/list/cs/new#item71)。v1 §§3–6／Figs.1–3 与 workload 假设，只消化非外部副作用的 trace 与吞吐；错误猜测的费用仍存在，端侧与服务侧结果须分开，不拿只读条件外推可自动触发真实动作。没有执行工具。Ch81 已有预计算与真实提交的权限、时段和回退边界。

### [TensorRT-LLM v1.1.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0)

当日稳定 Release 和 [PyPI](https://pypi.org/pypi/tensorrt-llm/1.1.0/json) 独立于 1.2 分支。官方 [rc5→GA](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.1.0rc5...v1.1.0) 有 429 commits、3146 files，页面不能全展开；精确 [#9437](https://github.com/NVIDIA/TensorRT-LLM/pull/9437) cherry-pick 保 padded row×col 的元素总数，将临时 scale buffer 从二维改为一维以匹配消费者布局。仅采用稳定标签受影响的 shape/格式，不重列既有 FP4、KV 或采样 RC 的累计特性；未运行设备或证实其他输入安全。Ch49 有物理布局和上层量化语义分验。

### [vLLM v0.13.0](https://github.com/vllm-project/vllm/releases/tag/v0.13.0)

GitHub 与 PyPI 均是 BJT 12-19。配对 [#29503](https://github.com/vllm-project/vllm/pull/29503)、[#29013](https://github.com/vllm-project/vllm/pull/29013)、[#29805](https://github.com/vllm-project/vllm/pull/29805)。默认兼容指纹在解码内层前比较，取 vLLM/connector 版、模型及其维度、dtype/backend，不取 TP/block/layout，后者依实际路径后置验证。CPU KV 复用 transfer stream 并等前一事件，混合 allocator 的 connector 默认关、实验选择。全 release 442 commits 未当逐项证据，不跑分布式或外部传输；Ch50 实际只新增一个两阶段握手段落。

### [Ray 2.53.0](https://github.com/ray-project/ray/releases/tag/ray-2.53.0)

[Kafka #58592](https://github.com/ray-project/ray/pull/58592) 的分片范围、读取位置共同决定数据源；[Iceberg #59335](https://github.com/ray-project/ray/pull/59335) 核所选提交模式；[Data coordinator #59366](https://github.com/ray-project/ray/pull/59366) 独立选择、分阶段资源请求与已执行位置不等恰好一次或故障恢复证明。GH 12-20，PyPI first wheel 是 12-21（W52 仅工件角色，不重计设计）。Ch63 已有资源分派、阶段准入和实际执行的区别。

## 5. 缺口与下一步

以下是本窗终态保留项。受限材料不用于正面证据、Books、无遗漏结论或性能与安全保证。

- [逐日原限制](./_sources/DAILY_REUSE.md#实际来源与停止位置)保原真日期、已审证据和早文恢复条件。混元整源和已点名平台 Stop 继续维持。
- [具名论文与旧家族](./_sources/PAPER_DELTA.md) 保早稿、撤回、噪声和后到身份的具体判定。已停止的 OpenReview／IEEE 具名入口仅在用户明确恢复且原入口可读时重开对应身份，其他日期缺口以可绑定正文的同期原件为准。LLMCache 的一次误请求及实际停止位置见差额记录。
- [机构](./_sources/WEEKLY_ORG.md) 的不同站点仍各缺具体 2025 历史片段。Megatron HybridEP 发布文案与确切 Python 工件不一致，需匹配版本的官方构建／配置证据。TensorRT 未展开的大量累计项不作本周判断。
- 12-21 Ray wheel 仅作为 W52 工件；后到 NVIDIA Nemotron 技术报告和相关实验另归 [W52](../2025-W52/README.md)。旧 Gemini 3 Flash 核心沿已验 12-18 Daily，不重复评分。

## 6. 复核

复核者：`/root`（原报告作者为 `/root/weekly_org`）

结论：通过

- 逐份核 7 个实际自然日与独立通过状态，复算 714 个原表条目与精确键。核 60 个来源 ID 和实际停止范围，核 17 个 GitHub、12 个 PyPI 入口的发布与安装工件角色。Git 旧稿对象 `c35caf5b1de71265fc200231730aac4e345efb8c` 与本地副本一致；Gemini 3 Flash 已由原日报核证据及书稿，不重复准入。
- 实际核 34 对候选与证据，23 项深入、11 项标准，含 5 项同族重要修订，Books 实际整合 1 项、已有覆盖 31 项、仅报告 2 项。复算原榜请求哈希，逐锚核 25 个 New 与 SDialog 的 Replacement，核 12-20/21 两次捕获是同一回放，12-19 当天捕获另有哈希。W50 两个 Replacement 的 v1/v2 精确 HTML 完成对照，方法、受测比较和表格无实质变化，分开留版本角色。
- 复核 Mistral OCR 3 输出格式、Dynamo 的实际发布基线与两条 stop 条件、Ray GitHub 及 PyPI 的跨周分责、Megatron 的 rc7→GA wheel 差异和未进入工件的发布描述。精确 TRT #9437 修正为缓冲 rank/layout 交接，Dora 分设备实测条件与训练/推理目标。核 FSL-HDnn 旧稿、后续退出与组批对照及 IPNet 的 41 页原 PDF、600 帧离线验证和全网络实测缺口。分层复核窗前正式发表、研究应用范围、弱对照、具名停止和撤回等反侧，样本含 11831、12686、12914、14600、14706、14751、14792、16814、16843。其余普通排除附件未逐个复读。
- Ch50 正常衔接 W49 跨层 KV 布局与后续 v0.22 分层块就绪段。实际新增一段，经写前与写后独立复核，读回 #29503 的外层指纹和后续布局校验，索引对象 `00322d13f24c90647161d49832ee640a698e638a` 一致。V3、42 项窗口测试、188 个局部引用及两份 Git diff 检查通过，未运行硬件或端到端基准。
