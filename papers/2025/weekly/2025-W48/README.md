# Weekly Research — 2025-W48

**规范：** V3
**窗口：** 2025-11-23 ～ 2025-11-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:59:43+08:00

## 1. 结论

MCP 实验 Tasks 为长调用增加独立任务状态和结果接口，仍需由实际执行层验证取消后的副作用。Ch83 新增该条件。INTELLECT-3 的在途权重更新、rollout 陈旧上限与训练/推理实际概率差需要分别验收。Dynamo 0.7 的请求传输、服务发现及 KV 数据按各自支持范围推进。FLUX.2 的同族表示实验把重建、生成可学性及压缩维度分开。

七份已验收 Daily 的 426 个原表行按 ID 或原材料 URL 得到 426 个键，复用原日期、证据及采用范围。本周新增或单独复核的差额家族 27 项，深入 17 项、标准 10 项。Books 整合 1 项、已有覆盖 24 项、仅报告 2 项。具名历史日期、受限外部材料及用户原排除按 §5 区隔。周级独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-ANTHROPIC | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。旧 W48 Claude Opus 4.5 身份依用户 2026-08-01 排除，无复查或采用。 |
| SRC-GOOGLE-AI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 11-23, 11-24, 11-25, 11-26, 11-28, 11-29 的目标历史段仍有限。 |
| SRC-META-AI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 11-23, 11-24, 11-25, 11-26, 11-28, 11-29 的目标历史段仍有限。 |
| SRC-QWEN | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 11-23, 11-24, 11-25, 11-26, 11-28, 11-29 的目标历史段仍有限。 |
| SRC-DEEPSEEK | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-MOONSHOT | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-TENCENT-HUNYUAN | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 全源 Stop 及同身份材料保持，需用户明确重开。 |
| SRC-ZAI | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 11-23, 11-24, 11-25, 11-26, 11-27, 11-28, 11-29 的目标历史段仍有限。 |
| SRC-BYTEDANCE-SEED | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-BAIDU-ERNIE | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-XIAOMI-MIMO | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 11-23, 11-24, 11-25, 11-26, 11-27, 11-28, 11-29 的目标历史段仍有限。 |
| SRC-MINIMAX | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 原日 11-23, 11-24, 11-25, 11-26, 11-27, 11-28, 11-29 的目标历史段仍有限。 |
| SRC-ARXIV | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 具名缺口回核 11-25～27 原新榜和 11-26 cs.LG；感恩节后下一批 12-01 BJT。 | 受阻 | 11-24 replay 429，11-27 首次访问返回存档壳，11-28 捕获可读回放 11-27 原榜；[材料处置](./_sources/PAPER_DELTA.md)。 |
| SRC-STANFORD-CRFM | 复用 [七份 Daily 的原入口与期末止点](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 已检查 | 限原日实际窗口和历史库存。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 从 12-09、12-02 邻接到 11-19；11-19 来自合作公告，下一批 12-02 Mistral 3 在窗外。 | 已检查 | 未取得删除历史。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)、[Latest Research offset=54](https://allenai.org/research?o=54) 首屏回找 11-20 Olmo 3、11-18 DR Tulu；同页后至 11-04、10-22。目标限定开放训练/数据，Olmo 3 系列走 W47 原件。 | 已检查 | 混排论文与研究博客，首屏可见边界不供无日期条目定日。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 2026-03 Self Flow 至 2025-11-25 Representation Comparison 至 05-29 Kontext；并读 [FLUX.2 发布](https://bfl.ai/blog/flux-2)、[作者研究入口](https://bfl.ai/research/representation-comparison) 与实际 [技术正文](https://bfl.ai/techblog/representation-comparison/index.html)、[权重说明](https://huggingface.co/black-forest-labs/FLUX.2-dev)。同家族两个公开角色。 | 已检查 | dev 工件和 pro/flex 产品权限区分，来年 klein 计划不倒填。 |
| SRC-PHYSICAL-INTELLIGENCE | [官方目录](https://www.pi.website/) 和 blog 已记录实际 429，承接既有访问停止。 | 受阻 | 保留目标 VLA 公开目录切片，收到可用官方下载材料才重开，无绕行。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 读至 11-12 Marble、11-10 邻接；第一批较新项跨至 2026。目标窗未见可归档研究。 | 已检查 | 当前可见目录与日级旧库存区分。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 返回现有官方文本，实际无 2025 日期组技术资料。 | 受阻 | 只该页面当前范围，缺具名技术记录或历史目录。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 首查当前目录，[News](https://reflection.ai/news) 补官方档案。以早期 ASIMOV/开放模型时段与当前内容边界为止，无本窗已定技术条目。 | 受阻 | 可见新闻及博客历史不完整。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 窗口时代尚无该机构公开更新；站点最早自身新闻为 2026。 | 不适用 | W48 不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 可见段；News 12-12 与 11-07 邻接，较早 LoRA／数值／on-policy 蒸馏回原周。 | 已检查 | 未见本周新公开技术，不据此推全网。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 2026-01-01 至 11-26 INTELLECT-3 至 10-27 环境项目；读 [发布](https://www.primeintellect.ai/blog/intellect-3)、[当日所链技术报告](https://storage.googleapis.com/intellect-3-paper/INTELLECT_3_Technical_Report.pdf) 原 27 页、[作者卡](https://huggingface.co/PrimeIntellect/INTELLECT-3)。 | 已检查 | 512 卡部署池与 §3.3 的 60×8 个 RL 节点不同；私有平台或开放生产权限不由作者稿授予。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 12-23、11-19、11-17 到 11-05 邻接；目标实验与原技术稿无窗内已定事件。 | 已检查 | 不扩读机构其他应用目录或已知安全关闭材料。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 现页故事和公开介绍，无可据以回建目标周的技术日期段。 | 受阻 | 需要项目原稿或历史更新切片。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 与 [Updates](https://www.mindlab.im/updates) 当前两个入口；未出现可绑定目标日的 PEFT/rollout 原文。 | 受阻 | 不从现页空目标段推该周无活动。 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 与 [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 实际上下界见 [工程范围](./_sources/WEEKLY_PROJECTS.md)，另 [Research](https://sand.ai/research/) 现页首条 MAGI-2 为 2026-11-24。 | 已检查 | 新项目公开日不能倒填本窗。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 11-18、11-24 ReRank、11-26 Unified Evaluation，下一项是后续 EverOS。统一评估原文和日期已取得；11-24 [ReRank landing](https://evermind.ai/blogs/evermind-ai-sets-the-new-standard-of-rag-with-evermemrerank) 当前返回站点壳，目录只给 2Wiki/HotpotQA 榜位，不构造新机制。 | 已检查 | [旧 evaluation 子路径](https://github.com/EverMind-AI/EverOS/tree/main/evaluation) 404，[结果仓](https://huggingface.co/datasets/EverMind-AI/EverOS_Eval_Results) 401；作者方法可限用，独立复现和逐条件面板不给保证。 |
| SRC-METR | [Research](https://metr.org/research/) 从 2026-01-22 往 11-19 Codex-Max，[Updates](https://metr.org/blog/) 目标邻近后项 12-09 Policies，补查 [Notes](https://metr.org/notes/) 可见时间导航。W48 未见具名独立测评命中。 | 已检查 | 访问现有目录不确证未列历史版本。 |
| SRC-NCCL | [官方 Release](https://github.com/NVIDIA/nccl/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-TRITON-LANGUAGE | [官方 Release](https://github.com/triton-lang/triton/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-MEGATRON-LM | [官方 Release](https://github.com/NVIDIA/Megatron-LM/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-PYTORCH | [官方 Release](https://github.com/pytorch/pytorch/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-MCP | [官方 Release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。2025-11-25 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-VERL | [官方 Release](https://github.com/verl-project/verl/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-VLLM | [官方 Release](https://github.com/vllm-project/vllm/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-KSERVE | [官方 Release](https://github.com/kserve/kserve/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-DEEPSPEED | [官方 Release](https://github.com/deepspeedai/DeepSpeed/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-HF-TRANSFORMERS | [官方 Release](https://github.com/huggingface/transformers/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。v4.57.3、v4.57.2 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-RAY | [官方 Release](https://github.com/ray-project/ray/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。ray-2.51.2、ray-2.52.1 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [官方 Release](https://github.com/ai-dynamo/dynamo/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。v0.7.0 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-SGLANG | [官方 Release](https://github.com/sgl-project/sglang/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-TENSORRT-LLM | [官方 Release](https://github.com/NVIDIA/TensorRT-LLM/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。窗内该 channel 无 release 条目。 | 受阻 | rc4 stub 与 NVIDIA 三 wheel 字段取得，必要当时 build/源码绑定待厂商原证。 |
| SRC-FLASHINFER | [官方 Release](https://github.com/flashinfer-ai/flashinfer/releases)；[实际分页与日期界](./_sources/RELEASE_RANGE.json)。七个 nightly，11-23～29 | 已检查 | 工件内容见 [本周工程记录](./_sources/WEEKLY_PROJECTS.md)，限所读取版本。 |
| SRC-OPENREVIEW | 复用相关 Daily 具名早稿与 [本周补核](./_sources/PAPER_DELTA.md)。 | 受阻 | 原停止项继续停止，其余只有可核日期/版本限定早稿。 |
| SRC-MLCOMMONS | 本周额外范围未遇具名独立发布；原有触发依实际日报。 | 未触发 | 无。 |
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
| 表外：[MDPI Mathematics](https://www.mdpi.com/2227-7390/13/23/3754) | 沿 [原 11-23 日窗](./_sources/DAILY_REUSE.md#2025-11-23) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Pace SARD2025](https://csis.pace.edu/~scha/SARD2025/) | 沿 [原 11-23 日窗](./_sources/DAILY_REUSE.md#2025-11-23) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[ChicagoHAI具名项目](https://github.com/ChicagoHAI/llm-coverage-efficiency-claude) | 沿 [原 11-23 日窗](./_sources/DAILY_REUSE.md#2025-11-23) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[CVF具名MamTiff-CAD原文](https://openaccess.thecvf.com/content/ICCV2025/html/Deng_MamTiff-CAD_Multi-Scale_Latent_Diffusion_with_Mamba_for_Complex_Parametric_Sequence_ICCV_2025_paper.html) | 沿 [原 11-23 日窗](./_sources/DAILY_REUSE.md#2025-11-23) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Anthropic Engineering](https://www.anthropic.com/engineering/advanced-tool-use) | 沿 [原 11-24 日窗](./_sources/DAILY_REUSE.md#2025-11-24) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[AMD原发布](https://newsroom.amd.com/news/amd-powers-frontier-ai-training-for-zyphra/) | 沿 [原 11-24 日窗](./_sources/DAILY_REUSE.md#2025-11-24) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[GitHub作者artifact](https://github.com/) | 沿 [原 11-24 日窗](./_sources/DAILY_REUSE.md#2025-11-24) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ACL Anthology](https://aclanthology.org/2025.acl-long.1085/) | 沿 [原 11-25 日窗](./_sources/DAILY_REUSE.md#2025-11-25) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[CVF ICCVW](https://openaccess.thecvf.com/content/ICCV2025W/P13N/html/Jeong_MINDiff_Mask-Integrated_Negative_Attention_for_Controlling_Overfitting_in_Text-to-Image_Personalization_ICCVW_2025_paper.html) | 沿 [原 11-25 日窗](./_sources/DAILY_REUSE.md#2025-11-25) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Zenodo](https://zenodo.org/records/17671171) | 沿 [原 11-25 日窗](./_sources/DAILY_REUSE.md#2025-11-25) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Mixpanel](https://mixpanel.com/blog/sms-security-incident/) | 沿 [原 11-26 日窗](./_sources/DAILY_REUSE.md#2025-11-26) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[DA3官方项目](https://github.com/ByteDance-Seed/depth-anything-3) | 沿 [原 11-26 日窗](./_sources/DAILY_REUSE.md#2025-11-26) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Agent0项目](https://github.com/aiming-lab/Agent0) | 沿 [原 11-26 日窗](./_sources/DAILY_REUSE.md#2025-11-26) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Hunyuan-GameCraft-2 官方项目](https://hunyuan-gamecraft-2.github.io/) | 仅记录 [原 11-26 日窗](./_sources/DAILY_REUSE.md#2025-11-26) 的历史来源身份。 | 受阻 | 本周同身份用户停止。 |
| 表外：[作者项目/代码](https://tracegen.github.io/) | 沿 [原 11-27 日窗](./_sources/DAILY_REUSE.md#2025-11-27) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[Liquid AI](https://www.liquid.ai/blog/lfm2-advancing-open-science-in-ai) | 沿 [原 11-28 日窗](./_sources/DAILY_REUSE.md#2025-11-28) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[作者项目](https://github.com/fanglioc/ita-fpga-prototype) | 沿 [原 11-28 日窗](./_sources/DAILY_REUSE.md#2025-11-28) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 补检：[GH Archive](https://www.gharchive.org/) | 沿 [原 11-28 日窗](./_sources/DAILY_REUSE.md#2025-11-28) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 表外：[作者项目/GitHub](https://github.com/Hunyuan-GameCraft-2/Hunyuan-GameCraft-2.github.io) | 沿 [原 11-29 日窗](./_sources/DAILY_REUSE.md#2025-11-29) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 补检：[Internet Archive](https://archive.org/wayback/available) | 回放官方 11-25、26、27，11-28～30 均回 11-27；只处理具名日期缺口。 | 受阻 | 11-24 replay 429，官方 11-27 原捕获错误壳替由 11-28 原正文回放。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [A³ 部分 KV 重算](https://arxiv.org/html/2511.17560v1) | 2025-11-25 | 让问题相关 token 的 KV 重新进入计算以恢复拼接后注意分配；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Cross-Matrix Krylov 扩散分数预计算](https://arxiv.org/html/2511.17634v1) | 2025-11-25 | 按步在不同图像的相关稀疏线性系统中复用投影基底，单独测基底收益；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [EgoCogNav](https://arxiv.org/html/2511.17581v1) | 2025-11-25 | 把受试者感知不确定性作为额外预测量并与自视角运动联合评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [FLUX.2 发布与表示原研](https://bfl.ai/research/representation-comparison) | 2025-11-25 | 分别测试 latent 的重建保真、生成可学性与压缩，限定模型参照编辑的证据角色；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量) |
| [FreeFlow 蒸馏](https://arxiv.org/html/2511.19428v1) | 2025-11-25 | 把教师/数据错配显式当作失真源，利用教师导向生成及回噪纠正；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [GateRA](https://arxiv.org/html/2511.17582v1) | 2025-11-25 | 将低秩增量写入每个 token 的可学习门控，保同一适配器的按输入条件激活；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [GenCache](https://arxiv.org/html/2511.17565v1) | 2025-11-25 | 为结构重复提示缓存带参数的输出程序，并在验证不合格时走原模型；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [LexInstructEval](https://arxiv.org/html/2511.17561v1) | 2025-11-25 | 把字符到段落的可组合约束及其适用范围变成独立可判定的评分；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MCP 2025-11-25 规范](https://modelcontextprotocol.io/specification/2025-11-25/changelog) | 2025-11-25 | 明确任务身份的接受、状态轮询、结果和取消的分工，补跨生命周期接口；3 + 2 + 3 = 8 | 深入完成 | 整合：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md#mcp-与-workflowmulti-agent-的边界) |
| [Majority of the Bests](https://arxiv.org/html/2511.18630v1) | 2025-11-25 | 在相同抽样池中用子集赢家的答案频次抑制错误高分尾巴；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [PocketLLM](https://arxiv.org/html/2511.17637v1) | 2025-11-25 | 把传输检查点编码为离散 latent 并在目标设备恢复原形状，再核对恢复开销；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Projection-to-Prediction](https://arxiv.org/html/2511.17599v1) | 2025-11-25 | 把词表投影、目标分数和稳定 logsumexp 融入同一核以避免完整 logits 写入 HBM；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [SWITCH](https://arxiv.org/html/2511.17649v1) | 2025-11-25 | 将常见封闭器材中选择动作、识别状态及核实延迟效果分别评分；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Tensor Gauge Flow Models](https://arxiv.org/html/2511.17616v1) | 2025-11-25 | 把张量值几何信息引入可学习 flow 的局部参数化，测其表达与状态成本；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Token Space Scaling v4 实测补充](https://arxiv.org/html/2412.18387v4) | 2025-11-25 | 补充实际视觉 token 数影响的分阶段测时，限制同一 workload 的 decode 比较；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量) |
| [Transformers 4.57.2 → 4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) | 2025-11-25 | 同日补丁区分本地模型身份、tokenizer 识别及离线读取，前一版宣布 yank；2 + 2 + 1 = 5 | 深入完成 | 仅报告：受限版本与兼容处置，不改变长期机制。 |
| [Variational Flow Matching](https://arxiv.org/html/2511.17583v1) | 2025-11-25 | 将轨迹沿时间的速度变化显式纳入变分训练并检查单步生成；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [vLLM／TGI 负载对照](https://arxiv.org/html/2511.17593v1) | 2025-11-25 | 在同作者负载中分开首 token、全程尾部和高压容量，因此服务器选型不能用单一延迟指标；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [合成数据污染的分层检测](https://arxiv.org/html/2511.17602v1) | 2025-11-25 | 按字面、嵌入与语义裁判递进，区分复写和推理模式共享；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [多价值解耦对齐](https://arxiv.org/html/2511.17579v1) | 2025-11-25 | 用依赖度惩罚及外推处理相互相关的多种偏好分量；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [表示普适性 v2 stitching 追加对照](https://arxiv.org/html/2410.08255v2) | 2025-11-25 | 既有拼接的测试 loss 增加特定 OPT 组合的 in-context 家谱任务分数；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [透视畸变下的结构提取](https://arxiv.org/pdf/2511.17607v1) | 2025-11-25 | 用旋转和梯形畸变两个自变量区分字串识别与字段读取顺序失效；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [EverMind 统一记忆评估](https://evermind.ai/blogs/a-unified-evaluation-framework-for-ai-memory-systems) | 2025-11-26 | 同回答模型下要把记忆后端时间语义与各自适配协议带入比较；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [INTELLECT-3](https://www.primeintellect.ai/blog/intellect-3) | 2025-11-26 | 开放 100B+ MoE 后训练，分开 rollout 版本、实际 log-prob 差与在途权重更新证据；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Opt4GPTQ](https://arxiv.org/html/2511.19438v1) | 2025-11-26 | 共同核查共享内存调度、向量加载及地址布局优化在异构加速器上的贡献；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Dynamo 0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0) | 2025-11-27 | 请求平面传输、服务发现与 KV 事件汇合分别变化，部署时各自核验；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md#三条系统路径) |
| [Ray 2.52.1／2.51.2 安全维护](https://github.com/ray-project/ray/releases/tag/ray-2.52.1) | 2025-11-28 | 同一守方修复在两个维护分支分别发布，按所属分支核升级；2 + 2 + 1 = 5 | 深入完成 | 仅报告：受限版本与兼容处置，不改变长期机制。 |

## 4. 证据与知识整合

各候选使用当时可核验的精确正文；Daily 已验内容单独沿原事件。

### [A³ 部分 KV 重算](https://arxiv.org/html/2511.17560v1)

[原 New #39](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item39)。v1 方法、Fig.1–3、LongBench Table 1、RULER Table 2、Fig.6。重新拼接片段后旧 KV 与新问题的注意关系有偏差，按相关性选重算 token 与按旧新值差异选 token 的目标不同。作者测 Llama 3、Mistral 与 Qwen 2.5 的分开协议，疏重算不保证与完整 prefill 一致；额外相关性计算、上下文分布及 TTFT 仍需验。Ch45 已区分 KV 的物理可读和逻辑重用资格。

### [Cross-Matrix Krylov 扩散分数预计算](https://arxiv.org/html/2511.17634v1)

[原 New #108](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item108)。v1 §§2–4；§5.1 比单图去噪、§5.2 比直接稀疏解、§5.3 固定作者计算预算。复用前提是离散化系统相近，种子基底预生成、每步局部算术及训练需要单算；不是对生产 latent diffusion 的替换，有限规模图像结果不支持通用提速。Ch24 既有数值模型、条件和离散误差分别验收。

### [EgoCogNav](https://arxiv.org/html/2511.17581v1)

[原 New #59](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item59)。v1 §3 数据流、§5 Tables 1–4／Fig.4。方向、视觉和历史运动进入共享表示，自报不确定性与轨迹/头动分别有监督或测试口径。高不确定子集和总体要分开；与回看/停顿的相关性受测量和场景人口限制，长程记忆失败与无多假设反例保留。Ch25 已区分状态代理、未来预测和真实控制。

### [FLUX.2 发布与表示原研](https://bfl.ai/research/representation-comparison)

[11-25 发布](https://bfl.ai/blog/flux-2)／[作者技术正文](https://bfl.ai/techblog/representation-comparison/index.html) Experiments、Autoencoders、Table 1、Figs.1–3、Limitations。用相同样本数量与 50 Euler 步比较，可见 RAE 的 gFID 可优于 FLUX.2 但 LPIPS 明显更差。相同序列长度不等相同通道、码率或训练过程；作者为各表示调 timestep 分布和 shift，最优配置的差异不能归于单一设计。发布的多参考编辑和 dev 权重分别提供可用性和工件，图像偏好不证内部机理或用户流程生产表现。Ch23 已承载空间/通道瓶颈、重建误差和下游 prior 资格。

### [FreeFlow 蒸馏](https://arxiv.org/html/2511.19428v1)

[原 New #1067](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item1067)。v1 §§3.1–3.2/4.1–4.2，Figs.1–6 与 §5 Table 1。固定 teacher 改 augmentation 观察不匹配，训练的生成流近似误差由回噪方向约束；teacher 前向、步数与条件标签仍有成本，不是没有监督。有限 ImageNet 图像和 NFE 对照不认证分布外多模态或任意教师。Ch24 已按轨迹职责解释真实采样分布与 distillation 目标。

### [GateRA](https://arxiv.org/html/2511.17582v1)

[原 New #60](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item60)。v1 任务/门控及熵正则，Tables 1、4 与具体被适配模块。接近二值的软门不是硬裁剪或省 kernel，基础任务和组件消融给条件局部结果；基座计算、门费用与条件折叠能力需分验。Ch30 已区分固定低秩权重、输入依赖路由和合并资格。

### [GenCache](https://arxiv.org/html/2511.17565v1)

[原 New #44](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item44)。v1 §§3.1–3.5／Table 1。缓存命中从复用旧答案改为先量化聚类再执行已验程序；在模拟 WebShop 和作者任务上逐项计负命中。示例吻合或模型裁决不证明所有参数、权限和副作用可重放，生成/验证费与回退仍计，模板或数据漂移时保原模型。Ch81 既有流程缓存的输入和效果边界；仅取封闭良性负载。

### [LexInstructEval](https://arxiv.org/html/2511.17561v1)

[原 New #40](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item40)。v1 谓词定义 Tables 1–4、分难度及各类复合关系的结果。程序化 evaluator 是对声明谓词的 exact judge；词数、位置等基本谓词的叠加提高难度，深层逻辑的下降不能推断同模型对任意开放语义指令的能力。语言分词、适用规则与解析错误仍进入评价账。Ch66 既有可判定约束与语义评价分开。

### [MCP 2025-11-25 规范](https://modelcontextprotocol.io/specification/2025-11-25/changelog)

[Tasks 原规范](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks) Capability Negotiation、Tool-Level Negotiation、TTL、Result Retrieval、Task Cancellation；原网页规范日 11-25，GitHub 发布工件 11-25T21:17:42Z 为北京 11-26。receiver 按请求类型宣告，tool 未列支持缺省 forbidden。接受后返 Task 身份，get 轮询、result 返回底层结果或 JSON-RPC 错误，非终态必须等待，状态通知可选。接收方可改 TTL 并于到期删除任务与结果；成功取消落不可逆 cancelled，仍只应尝试停止底层。URL elicitation、scope consent、sampling 工具能力与 SSE reconnect 同版但各有条件，未运行 SDK。Ch83 已新增一段，A2A 保持独立委派边界。

### [Majority of the Bests](https://arxiv.org/html/2511.18630v1)

[原 New #643](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item643)。v1 §§3–5／Fig.2–6、§6 Tables 1–2。有限有放回子集估的是小池 BoN 胜者答案分布；有 oracle 的魔法上界与实际样本量不混用。N=128 的受测基础/奖励模型组合存在条件性，不能从近似 mode 估计推真实答案必胜；额外 reward、重采和聚合均计。Ch20 既有采样、排序和验证分别负责。

### [PocketLLM](https://arxiv.org/html/2511.17637v1)

[原 New #111](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item111)。v1 压缩、恢复与 Tables 1–4。不同模块压缩幅度、量化回归与位级尺寸需分别记；五项零样本与两家族下的表现支持本试验的压缩—质量选择，恢复后计算图、临时内存、预热与持续推理速度未等价验证。Ch54 已把 checkpoint 字节、解码和实际 runtime 计算分账。

### [Projection-to-Prediction](https://arxiv.org/html/2511.17599v1)

[原 New #77](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item77)。v1 §§3–5，Table 1–2／Figs.1–5。分块累积对数分母仍用全词表各项，目标位置在核内收集，前反向重算和并行版本按各自路径计。原实验的词表／batch／token配置配对支持局部活跃显存与时延，不能证明任意 TP、精度或训练端到端收益。Ch28 已区分逻辑 logits、可融合中间量和物理显存。

### [SWITCH](https://arxiv.org/html/2511.17649v1)

[原 New #120](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item120)。v1 §§3–4、Tables 2–4 与 §4.3。保常见良性单步/多步任务，文字/图像/视频条件不同；预测选项正确与实际操作后观测状态是不同验收。固定器材、提示与 evaluator 的 proxy 不能替任意设备控制或安全合格。Ch25 已有条件动作、预测后继和观察真实结果的交接。

### [Tensor Gauge Flow Models](https://arxiv.org/html/2511.17616v1)

[原 New #92](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item92)。v1 §§2–4 与 Figs.2–4。高阶张量系数改变可表示的几何场，不由术语证明真实可生成分布。小高斯混合对照比较训练/测试 loss 与参数数量，高阶配置也增状态；不推图像/视频或高维优越。Ch24 已分别讨论速度场参数化、表达资格与采样误差。

### [Token Space Scaling v4 实测补充](https://arxiv.org/html/2412.18387v4)

[原 Replacement #1279](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item1279)；[v3](https://arxiv.org/html/2412.18387v3) 沿旧 scale 与视觉查询理论。v4 新 Table 7 分 prefill Time、decode tokens/s 与 FLOPs；500 COCO 图、固定描述 prompt、最多 256 新 token，24GB RTX 3090，直接量 model.forward。降低视觉 token 明显改变前段工作，单部署 decode 观测较平，输入图裁片与两个附加模块仍变资源。不能授所有 KV 读代价、批量或端到端延迟。Ch23 已有视觉瓶颈、消费者和各段费用。

### [Transformers 4.57.2 → 4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3)

[.1→.2 六 patch](https://github.com/huggingface/transformers/compare/v4.57.1...v4.57.2.patch) 与 [.2→.3 两 patch](https://github.com/huggingface/transformers/compare/v4.57.2...v4.57.3.patch) 对应同日 GitHub/PyPI。#40994 显式选择是否绑定输出末层 hidden states，#42299/#42363 改 Mistral/Tekken 的解析与 pattern；#42389 更新识别并传递 local_files_only，修复上一版离线读取。以明确版本/类型和作者用例为准，不外推所有本地缓存、tokenizer 数据或模型兼容；只留发行差异。

### [Variational Flow Matching](https://arxiv.org/html/2511.17583v1)

[原 New #61](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item61)。v1 §§4.1–4.3 与 §5.1–5.4。让速度沿路径近常量与另外换 coupling 不是同一操作；比较合成轨迹、CIFAR-10/图像与 NFE 指标。理论/目标保所用 interpolant 和导数条件，局部质量和一 NFE 不能替任意数据/分辨率的路径直线或端到端加速。Ch24 已以采样轨迹及步数区分速度场与落地误差。

### [vLLM／TGI 负载对照](https://arxiv.org/html/2511.17593v1)

[原 New #71](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item71)。v1 §§3.1–3.5、§§4.1–4.2/Fig.1/Table 1、§5.4。旧 vLLM 0.6.1/TGI 2.3.0、FP16、A100、Llama 2 7/13/70B、ShareGPT、均值 512/256 输入/输出、每条件 3×1,000 请求。25 并发 TGI 的 TTFT 与 vLLM 较好的总延迟分账；作者极高压倍率含饱和/不稳定运行，不采作一般结果，也没有单因素切换页管理的归因。Ch56 已把目标按工作负载和 SLO 拆开。

### [合成数据污染的分层检测](https://arxiv.org/html/2511.17602v1)

[原 New #79](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item79)。v1 §§3.1–3.3、4.2–4.4、5.2／Tables 1–3。分层绕开单一 n-gram 对语义改写的盲区；污染等级来自构造控制及人工/模型规则。阈值 grid、裁判误差和预算依所测语料，F1 不能确认真实模型训练成员关系或所有推理相似均违规。Ch27 已有去重证据、污染假设与评估隔离。

### [多价值解耦对齐](https://arxiv.org/html/2511.17579v1)

[原 New #57](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item57)。v1 方法中 HSIC 与 extrapolation 分责，Table 1 去组件反映受测数据和各偏好维差异；奖励分量统计依赖减弱不证明真实价值完全独立，边外权重及表示域的可靠性须换标注和人群重验。保各目标质量、可接受阈值和完整效用。Ch34 已区分偏好约束、标签代理和目标使用人群。

### [表示普适性 v2 stitching 追加对照](https://arxiv.org/html/2410.08255v2)

[原 Replacement #1249](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item1249)；[v1 §5](https://arxiv.org/html/2410.08255v1) 已有跨模型拼接与测试 loss。v2 §4.2 Fig.5 左把 OPT-2.7B 到 OPT-6.7B 不同接入深度的家谱提示内准确率作为额外读口，早中层对齐较好只支持这份 probe。独立系统性能、所有任务迁移、统一表示几何均需再验；不把标题改写或原拼接本身重算。Ch17 已有跨层状态交接和读出边界。

### [透视畸变下的结构提取](https://arxiv.org/pdf/2511.17607v1)

[原 New #84](https://web.archive.org/web/20251125072611id_/https://arxiv.org/list/cs/new#item84)。v1 PDF §§IV–VI／Figs.7–11。作者用常见近似梯形模拟票据，Gemini 1.5 Pro 对抬头和日期走字串相似度，对数值/项目等用各自准确量尺。中间角度叠加畸变放大结构错误，受测对齐角度降退有限；不能推一般透视校正可省，也未验证模糊、任意文档或其他模型。Ch66 已有原生结构与可读文字的独立验收。

### [EverMind 统一记忆评估](https://evermind.ai/blogs/a-unified-evaluation-framework-for-ai-memory-systems)

原文 Evaluation Scope、Implementation Approach、Evaluation Results。LoCoMo/LongMemEval，五个后端同 GPT-4.1-mini，但各官方提示和接口保留；事件时间与对话时间错接会测到适配差。full-context 是独立消费者及费用。[evaluation 子路径](https://github.com/EverMind-AI/EverOS/tree/main/evaluation) 404、[结果仓](https://huggingface.co/datasets/EverMind-AI/EverOS_Eval_Results) 401；保作者公开比较协议，不采用独立复现或精确榜值声明。Ch66 已区分评价构念、消费者和数据。

### [INTELLECT-3](https://www.primeintellect.ai/blog/intellect-3)

[作者 27 页报告](https://storage.googleapis.com/intellect-3-paper/INTELLECT_3_Technical_Report.pdf) §2.1/Fig.3、§§3.2–3.3/Eq.1–2/Figs.9–10、§4 Table 2/Appendix A。部署池 64×8 H200，实际 RL 60×8 卡，16 节点训练与 44 节点推理。比率双侧屏蔽、极端整条排除和版本陈旧上限分责。约 1500s/step 与关闭在途更新后 step time 超过两倍只在作者实现；Fig.10 是早期 GSPO/CISPO，而非最终 IcePop 单变量对比。良性数学与普通代码的作者评价保协议、SFT/RL 与 API 样本，未证多机制各自产生的收益。Ch33 已覆盖版本、执行概率和样本筛选。

### [Opt4GPTQ](https://arxiv.org/html/2511.19438v1)

[原 New #1](https://web.archive.org/web/20251126073407id_/https://arxiv.org/list/cs/new#item1)。v1 方法三支分开，§IV Tables I–II 的 4-bit GPTQ、ShareGPT、固定作者 vLLM baseline 以及芯片和模型组合；报告逐项与累积吞吐有硬件差异，不能当任意 4-bit 模型、通用吞吐、质量等效或线上尾延迟。Ch54 已有低位存储、算术与服务跨设备可用性分账。

### [Dynamo 0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0)

11-26T19:54:20Z 即北京 11-27。[#4307](https://github.com/ai-dynamo/dynamo/pull/4307) 加可选 HTTP/TCP 请求平面，[#4136](https://github.com/ai-dynamo/dynamo/pull/4136) EndpointSlice/metadata 与 [#4179](https://github.com/ai-dynamo/dynamo/pull/4179) operator discovery 各自选择，etcd 仍缺省。独立 KVBM wheel 与 [#3725](https://github.com/ai-dynamo/dynamo/pull/3725) KV 事件汇合限适配器，不能推已全面去 NATS/etcd。厂商注明 TRT-LLM 普通 1.0.0 wheel 缺 connector；容器/UCX 与原生 NIXL 另验。Ch52 已有三路径、索引与物理 KV 的职责。

### [Ray 2.52.1／2.51.2 安全维护](https://github.com/ray-project/ray/releases/tag/ray-2.52.1)

[2.52.1 原公告](https://github.com/ray-project/ray/releases/tag/ray-2.52.1) 与 [11-29 2.51.2 原公告](https://github.com/ray-project/ray/releases/tag/ray-2.51.2)，tag/PyPI 同日分别对应；官方两版差异六与三个 patch。只沿 CVE-2025-62593 的防御升级受影响分支和版本，不运行或重现。只留版本边界，不认证通用安全或生产权限。

## 5. 缺口与下一步

以下受限部分保留为本窗终态。不用于正面证据、Books、无遗漏结论或性能与安全保证。

- [逐日原限制](./_sources/DAILY_REUSE.md#实际来源与停止位置) 保留现行可执行范围。混元及已标记的同身份材料、已知验证页保持停止。用户明确恢复相应身份且原材料可读时只重开该项。旧稿 Claude Opus 4.5 依 2026-08-01 用户决定排除；原日期与身份见 [旧档](./_sources/LEGACY_2040758.txt)，未重开。
- [具名论文资格、修订和终态保留](./_sources/PAPER_DELTA.md)。仅在精确主分类原公告、同版早期原文或更严格的联合日期到达时定点重开。11-28 指定早期仓 ITA/db-SP 与 11-29 Video-R2 的 repo 行为不替相应公开证据。明确窗口外 12-01 附近事件归其原周。
- [机构旧档](./_sources/WEEKLY_ORG.md) 中 PI 429、SSI、Reflection、Recursive、Mind Lab 需要各自目标期官方内容或历史快照。EverMind 旧评估面板需可核原数据、脚本版本和实际协议。TensorRT rc4 需官方 build 对应源，按 [工程证据](./_sources/WEEKLY_PROJECTS.md) 重开。它们不计入缺失中心主张的正证或无遗漏断言。

## 6. 复核

复核者：`/root`（原报告作者为 `/root/weekly_org`）

结论：通过

- 核七份已完成 Daily 的对应自然日、独立复核、426 条原表行及精确链接或 ID 去重。核旧稿对象 `a69686819f1bfd1833d02f9691acbebadaacc7c8`、原榜日期和候选条目锚点，不合并 New、Cross 和 Replacement。149 个具名身份含 81 个已在 Daily 的键，不视作新增候选或全部已读原文。
- 复核 27 对候选表及实质证据、版本角色和稳定 Books owner。核 INTELLECT-3 实际 RL 配置和在途策略的证据边界、FLUX.2 不同 VAE 的表示与生成比较、MCP 取消和 TTL 规范、Dynamo 三条实现路径、vLLM/TGI 同一负载结果，以及两个旧论文的重要修订。修正 BlockCert 和 MINDiff 早同核归属，移除官方已撤回的 SyncMV4D。Ray 仅使用防御版本处置，MCP 和其余工程项未据原件声称运行时验证。
- 分层复核正式出版早稿、领域应用、弱对照、重要修订与安全/访问停项，抽查 17554、17573、17575、17647、18889、19109、20623、20928、21477 和该窗工程暂缓。已识别验证页和用户排除保持原停点，未复读其余普通排除附件。机构范围、具名禁止及精确 TRT-LLM 工件绑定见 §5。
- Ch83 单段已通过独立写前与实际写后复核。任务被接受、协议结果、取消后的事实并行保留，原 A2A 段在位。缓存区对象 `0f98b7d3db4675ee2c3a643dceac43112774ca2e` 一致。V3、周窗 42 项测试、143 个局部引用及工作树与缓存区 diff 检查通过。
