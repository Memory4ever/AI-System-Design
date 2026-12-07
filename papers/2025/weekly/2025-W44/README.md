# Weekly Research — 2025-W44

**规范：** V3
**窗口：** 2025-10-26 ～ 2025-11-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:37:22+08:00

## 1. 结论

中训后先验行为的恢复有了逐 token 的 student/teacher 对照，账目仍应包含教师取得与评测开销。SGLang-JAX 复用上层服务语义而独立验 TPU 的编译形状与 kernel。主线 SGLang 的清空条件扩展到可能仍持有旧树引用的调度中间状态，Ch51 已补该条件。Ray 的应用级扩缩需同时检查各部署的指标，Dynamo 的磁盘筛选只判断候选是否下沉，二者都依赖不同控制回路。

七份已验收 Daily 的 555 个表行对应 555 个精确键，原日期和证据直接复用。周级具名差额新发现采用 58 个家族，深入 14 项、标准 43 项、证据争议 1 项；5 个同族修订处置不重复评分。Books 整合 1 项、已有覆盖 52 项、仅报告 4 项、暂缓 1 项。全周独立复核通过，外部条件见 §5。 [日级原件和复核](./_sources/DAILY_REUSE.md) · [Git 历史底稿](./_sources/LEGACY_2040758.txt)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-ANTHROPIC | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-GOOGLE-AI | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 受阻 | 原日 10-26, 10-27, 10-28, 10-31, 11-01 的历史缺段限具名定点恢复。 |
| SRC-META-AI | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 受阻 | 原日 10-26, 10-27, 10-28, 10-29, 10-30, 10-31, 11-01 的历史缺段限具名定点恢复。 |
| SRC-QWEN | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 受阻 | 原日 10-27, 10-28, 10-30 的历史缺段限具名定点恢复。 |
| SRC-DEEPSEEK | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 受阻 | 原日 11-01 的历史缺段限具名定点恢复。 |
| SRC-MOONSHOT | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-TENCENT-HUNYUAN | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 受阻 | 全源 Stop 及已识别同身份材料保持，需用户明确恢复授权。 |
| SRC-ZAI | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 受阻 | 原日 10-26, 10-27, 10-28, 10-29, 10-31, 11-01 的历史缺段限具名定点恢复。 |
| SRC-BYTEDANCE-SEED | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-BAIDU-ERNIE | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-XIAOMI-MIMO | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-MINIMAX | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 | 已检查 | 覆盖限原日实际窗口。 |
| SRC-ARXIV | 沿 [七份 Daily](./_sources/DAILY_REUSE.md#实际来源与停止位置) 的原入口、范围及审阅层。 已恢复 10-27～31 原 New/Cross/Replacement，按原 §5 具名历史差额补查，11-01 捕获实为 10-31。 | 受阻 | 部分主分类首日、早稿或离线范围仍受外部材料限制，详 [具名对账](./_sources/PAPER_DELTA.md)。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 历史顺序的 10-24 Studio → 11-19 产业事项，向后技术核后才到 11-24 及之后。 | 已检查 | 本窗没有可录新技术，同一平台公告不跨日移用。 |
| SRC-AI2 | [Research 第 54 偏移](https://allenai.org/research?o=54) 10-22 olmOCR 2 → 11-04 OlmoEarth，[10 月 newsletter](https://allenai.org/newsletters/2025-10-newsletter)、[Papers](https://allenai.org/papers) 分开。 | 受阻 | newsletter 回顾 10-01 Asta 和 09-16 Fluid 等，10-30 是展示活动。AskOlmo bot 链接只到现有聊天服务接入，没有新训练或 runtime 边界。Papers 历史切片仍需当窗带日原件。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) Kontext 05-29 → FLUX.2 11-25；[Blog](https://bfl.ai/blog) 可见 Adobe/Kontext 09-25 旧渠道。 | 受阻 | Research 的合法可见区间保留。需当窗 Blog 历史正文或确切同日作者材料，不能从当前截断目录判零。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 按此前合法入口 429 保持停止，前侧已有 [Knowledge Insulation](https://www.pi.website/research/knowledge_insulation) 原件。 | 受阻 | 需本窗授权可读具名原文或当期正确目录，不用他窗代验。 |
| SRC-WORLD-LABS | [Insights](https://www.worldlabs.ai/blog) 10-16 RTFM → 10-28 Content 3.0 → 11 月开放，研究和 News 子序列分别看到。 | 已检查 | 10-28 指向 [TED 访谈](https://www.ted.com/talks/christoph_lassner_what_if_you_could_talk_to_your_favorite_character_in_a_movie)，是媒介愿景和演示，未给机制、配置或公开评价新件。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 机构消息 → 2026-07-26 合作。 | 已检查 | 可见历史段无目标窗可核技术材料。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom) 当前项目／新闻，并核已见 08-09 作者文章的入口。 | 受阻 | 仍需直接落在 10-26～11-01 的官网历史段或具名原文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 首条对外启动始于 2026-03。 | 不适用 | 目标窗早于该公开来源。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-29 LoRA → 10-27 [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/) → 2026-05-11 Interaction Models；[News](https://thinkingmachines.ai/news/) 10-01 Tinker beta 保原角色。 | 已检查 | 技术文采用实际方法、内外评测边界。2026 June 编辑换模型说明不回写为 2025 原实验，媒体发布日期与 DOI 命名数字分开。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Hub → 10-27 [Scaling Environments Program](https://www.primeintellect.ai/blog/scaling-environments-program) → 11-26 INTELLECT-3。 | 已检查 | 本窗是扩大资助及收件/复现验收，有政策和环境池计数，未验证新的 rollout、数据接入机制或可比任务评估。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 10-16 ICFP → 10-30（日本日期）[成员](https://sakana.ai/applied-team-profiles/)／[团队](https://sakana.ai/applied-team-intro/) → 11-05 [PD-NCA 企业介绍](https://sakana.ai/pd-nca/)；另查 [10-31 作者技术页](https://pub.sakana.ai/pdnca/)、[三页早型稿](https://pub.sakana.ai/pdnca/assets/pdf/pdnca.pdf)及[简短技术页](https://sakanaai.github.io/pdnca/)。 | 已检查 | 10-30 两篇为招聘。PD-NCA 早期 ALIFE 会议展示与当周长技术页分开，资格仅新增数字模拟对照。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 首条已核机构材料 2026-05。 | 不适用 | 本窗早于公共发布。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早已核 2025-12-01，[Publications](https://www.mindlab.im/publications) 起点在目标窗后。 | 不适用 | 本窗早于已证公共发布流。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/)、[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)、[MagiAttention Releases 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) v1.0.4 10-13 → v1.0.5。 | 已检查 | MAGI-1 当时无独立正式 release 行；不把旧模型媒体更新当新训练工件。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 所见 09-30 LoCoMo → 11-18、11-24、11-26；只定位长期记忆研究。 | 已检查 | 09-30 归 W40，本窗没有可见的具名新技术正文。 |
| SRC-METR | [Research](https://metr.org/research/) 10-14 MALT → 11 月后续；[Updates](https://metr.org/updates/) 10-23 GPT-OSS 方法复核 → 10-28 [Anthropic 外部复核](https://metr.org/blog/2025-10-28-sabotage-report-review/) → 12-09；[Notes](https://metr.org/notes/) 10-06 → 2026-01-22。 | 已检查 | 只采用审查的证据权限、代表性与适用任务边界。归当周的是独立审查公开事件。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。10-16 [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) → 11-13 [v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1)。 [PyPI torch](https://pypi.org/pypi/torch/json) 10-15 [2.9.0](https://pypi.org/project/torch/2.9.0/) → 11-12 [2.9.1](https://pypi.org/project/torch/2.9.1/)。 | 已检查 | 稳定发行在前后窗。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。10-08 [core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) → 12-18 [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0)。 [PyPI 时间段](https://pypi.org/pypi/megatron-core/json) 10-08 0.14.0, 10-30 0.16.0rc0.dev104455, 11-01 0.16.0rc0.dev129219, 11-02 0.16.0rc0.dev111890。 | 已检查 | 本窗 PyPI 26 个唯一 0.16.0rc0.dev 版本，只有多架构分发构建身份，未核绑定正式 source tag 或对应语义差额。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。10-24 [v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1) → 11-06 [v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2)。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 10-24 [0.18.1](https://pypi.org/project/deepspeed/0.18.1/) → 11-06 [0.18.2](https://pypi.org/project/deepspeed/0.18.2/)。 | 已检查 | 前窗 0.18.1 不搬用。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。10-15 [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) → 11-14 [v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1)。 [PyPI verl](https://pypi.org/pypi/verl/json) 10-16 [0.6.0](https://pypi.org/project/verl/0.6.0/) → 11-14 [0.6.1](https://pypi.org/project/verl/0.6.1/)。 | 已检查 | 0.6.0 属 W42，0.6.1 在后。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。10-03 [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) → 11-19 [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1)。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 10-04 [0.11.0](https://pypi.org/project/vllm/0.11.0/) → 11-19 [0.11.1](https://pypi.org/project/vllm/0.11.1/)。 | 已检查 | 0.11.0 属 W40，Dynamo 依赖版本非 vLLM 二次发布。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条、[第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条。10-07 [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) → 10-26 [v0.5.4](https://github.com/sgl-project/sglang/releases/tag/v0.5.4) → 11-07 [v0.5.5](https://github.com/sgl-project/sglang/releases/tag/v0.5.5)。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 10-24 [0.5.4](https://pypi.org/project/sglang/0.5.4/) → 10-27 [0.5.4.post1](https://pypi.org/project/sglang/0.5.4.post1/) → 11-01 [0.5.4.post2](https://pypi.org/project/sglang/0.5.4.post2/) → 11-05 [0.5.4.post3](https://pypi.org/project/sglang/0.5.4.post3/)。 | 已检查 | 10-26 GitHub 0.5.4 与 10-24 W43 首包同 tag，只记角色。post1/2 工件实差 98/157。JAX 另有具名项目。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。10-21 [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) → 11-13 [v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1)。 [PyPI triton](https://pypi.org/pypi/triton/json) 10-14 [3.5.0](https://pypi.org/project/triton/3.5.0/) → 11-12 [3.5.1](https://pypi.org/project/triton/3.5.1/)。 | 已检查 | 3.5.0 的发布日志已在前窗，不以具体调用方版本代上游。 |
| SRC-FLASHINFER | [第 33 页](https://github.com/flashinfer-ai/flashinfer/releases?page=33) 10 条、[第 32 页](https://github.com/flashinfer-ai/flashinfer/releases?page=32) 10 条、[第 31 页](https://github.com/flashinfer-ai/flashinfer/releases?page=31) 10 条。10-25 [nightly-v0.4.1-20251025](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251025) → 10-26 [nightly-v0.4.1-20251026](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251026) → 10-27 [nightly-v0.4.1-20251027](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251027) → 10-29 [nightly-v0.4.1-20251029](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251029) → 10-30 [v0.5.0rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0rc1) → 10-31 [v0.5.0rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0rc2) → 10-31 [nightly-v0.5.0-20251031](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.0-20251031) → 11-01 [v0.5.0rc3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0rc3) → 11-01 [nightly-v0.5.0-20251101](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.0-20251101) → 11-02 [v0.5.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0)。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 10-14 [0.4.1](https://pypi.org/project/flashinfer-python/0.4.1/) → 10-30 [0.5.0rc1](https://pypi.org/project/flashinfer-python/0.5.0rc1/) → 10-31 [0.5.0rc2](https://pypi.org/project/flashinfer-python/0.5.0rc2/) → 11-01 [0.5.0rc3](https://pypi.org/project/flashinfer-python/0.5.0rc3/) → 11-02 [0.5.0](https://pypi.org/project/flashinfer-python/0.5.0/)。 | 已检查 | 0.5.0 RC1/2/3 三段实差 49/3/3。Nightly 不自动当独立进入接口。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。10-18 [v2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) → 11-11 [v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1)。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 10-22 [2.28.7](https://pypi.org/project/nvidia-nccl-cu12/2.28.7/) → 11-18 [2.28.9](https://pypi.org/project/nvidia-nccl-cu12/2.28.9/)。 | 已检查 | W42 GitHub/ W43 对应 CUDA 12 分布已经归原窗。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条。10-14 [v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) → 11-25 [v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3)。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 10-14 [4.57.1](https://pypi.org/project/transformers/4.57.1/) → 11-25 [4.57.2](https://pypi.org/project/transformers/4.57.2/)。 | 已检查 | 4.57.1 的 checkpoint/load 差额属 W42。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。10-20 [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) → 11-03 [v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0)。 | 已检查 | 0.16.0rc1 和正式版在两侧。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。10-19 [ray-2.50.1](https://github.com/ray-project/ray/releases/tag/ray-2.50.1) → 10-29 [ray-2.51.0](https://github.com/ray-project/ray/releases/tag/ray-2.51.0) → 11-01 [ray-2.51.1](https://github.com/ray-project/ray/releases/tag/ray-2.51.1) → 11-22 [ray-2.52.0](https://github.com/ray-project/ray/releases/tag/ray-2.52.0)。 [PyPI ray](https://pypi.org/pypi/ray/json) 10-18 [2.50.1](https://pypi.org/project/ray/2.50.1/) → 10-29 [2.51.0](https://pypi.org/project/ray/2.51.0/) → 11-01 [2.51.1](https://pypi.org/project/ray/2.51.1/) → 11-22 [2.52.0](https://pypi.org/project/ray/2.52.0/)。 | 已检查 | 2.51.0 与 2.51.1 分别在 10-29/11-01 工件和 release，实际比较 315/3。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。06-19 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) → 11-15 [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)。 | 已检查 | 协议版本两侧，Dynamo 和 SGLang 消费方依赖不证明新 MCP 版本。 |
| SRC-TENSORRT-LLM | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条。10-22 [v1.2.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc1) → 11-07 [v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2)。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 10-22 [1.2.0rc1](https://pypi.org/project/tensorrt-llm/1.2.0rc1/) → 11-07 [1.2.0rc2](https://pypi.org/project/tensorrt-llm/1.2.0rc2/)。 | 已检查 | 前窗 1.2.0rc1 与后续 rc2 在首尾两侧。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。10-14 [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) → 10-28 [v0.6.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.0) → 11-07 [v0.6.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.1)。 | 已检查 | 0.6.0 原 release 与 0.5.1→0.6.0 257 份差分。 |
| SRC-JAX | [LMSYS 技术发布](https://www.lmsys.org/blog/2025-10-29-sglang-jax/)配合 [项目仓库](https://github.com/sgl-project/sglang-jax) 与 [当时历史](https://github.com/sgl-project/sglang-jax/commits/main/?until=2025-10-29)；仅核该继承关系及 JAX/XLA/Pallas。 | 已检查 | 有早实施快照，10-29 采用带日期技术面，未将下游独立稿视为 JAX 基础库 release。 |
| SRC-DEEPGEMM | FlashInfer RC1 exact 变更中定点核 SM90 FP8 block-scale JIT。 | 已检查 | 调用方的支持不是 DeepGEMM 独立发布。 |
| SRC-OPENREVIEW | 沿具名早稿的原触发，仅消费 [各日真实核验与限制](./_sources/DAILY_REUSE.md#实际来源与停止位置)。 | 受阻 | 合法论坛未恢复或明确停止对象，取得公开 note/附件历史才重开。 |
| SRC-MLCOMMONS | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-STANFORD-CRFM | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-LM-EVAL-HARNESS | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-MLSYS | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-USENIX | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-LLAMA-CPP | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-TORCHTITAN | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-KUBEFLOW | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-LLM-D | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-GATEWAY-INFERENCE | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-KUEUE | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-DEEPEP | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| SRC-A2A | 当周相关材料未产生额外具名触发。 | 未触发 | 既有日级角色沿相应出处。 |
| 表外：[CVF](https://openaccess.thecvf.com/) | 沿 [原 10-27 日窗](./_sources/DAILY_REUSE.md#2025-10-27) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[ISCA](https://www.isca-archive.org/) | 沿 [原 10-27 日窗](./_sources/DAILY_REUSE.md#2025-10-27) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[inclusionAI/Ling-V2](https://github.com/inclusionAI/Ling-V2) | 沿 [原 10-28 日窗](./_sources/DAILY_REUSE.md#2025-10-28) 的具名原入口及止点。 | 已检查 | 限原日实际读取结论。 |
| 表外：[出版方与作者原始材料](https://aclanthology.org/2025.findings-emnlp.1147/) | 沿 [原 10-30 日窗](./_sources/DAILY_REUSE.md#2025-10-30) 的具名原入口及止点。 | 受阻 | 限原日实际读取结论。 |
| 补检：[Internet Archive](https://archive.org/wayback/available) | 10-27～31 官方日榜、11-01 重现 10-31、窗外 11-03 邻接；保 New、Cross 与 Replacement 身份。 | 已检查 | 宽类榜只针对需确认日期的具名旧记录。直接公告范围外的未取得原件详 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Building Rational Information-Seeking Agents](https://arxiv.org/html/2510.20886v1) | 2025-10-27 | 将询问的信息增益和消费回答后的动作有效性分责，在有限受控游戏验证。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md) |
| [CESAR](https://arxiv.org/html/2510.20867v1) | 2025-10-27 | 音频推理的过程项和可核终局正确性可分验，并按模型区分思考预算的最佳点。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [FPT-Noise](https://arxiv.org/html/2510.20856v1) | 2025-10-27 | 以单样本的特征稳定性约束部署时防御强度，防御收益与干净准确率成对验收。 2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [GranViT](https://arxiv.org/html/2510.21501v1) | 2025-10-27 | 区域到说明负责局部特征学习，反向说明到坐标在冻结视觉编码器后验证可用性。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [HA-RAG](https://arxiv.org/html/2510.20878v1) | 2025-10-27 | 给域内预制 KV 分别分配压缩精度及存储层，热度改变解码费用和摆放成本。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md#kvbm-与多层-cache) |
| [Multimodal Negative Learning](https://arxiv.org/html/2510.20877v1) | 2025-10-27 | 强模态指导弱模态压低非目标类，弱模态的目标证据保留自身监督。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/) | 2025-10-27 | 学生当前轨迹上的逐 token 概率差支持行为恢复，知识注入与恢复成本要分别验收。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher) |
| [SGLang 0.5.4.post1/2](https://pypi.org/project/sglang/0.5.4.post1/) | 2025-10-27 | HiCache 编码身份与清空时仍持有旧树引用分别核验；同族重要修订，不重复评分。 | 深入完成 | 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) |
| [Avi](https://arxiv.org/html/2510.21746v1) | 2025-10-28 | 把目标点云预测和显式几何变换的动作生成拆开，前者误差不会由后者自动消失。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Behavior-Aware Safety Sampling](https://arxiv.org/html/2510.21885v1) | 2025-10-28 | 抽样时把已观察的应答行为和类别覆盖拆开，再验证有用性是否退化。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Capability Ceilings in Autoregressive Language Models](https://arxiv.org/html/2510.21866v1) | 2025-10-28 | 语言 loss 与所测任务准确率可出现不同尺度曲线，两指标需一起报。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md) |
| [Crosslingual Tokenizer Inequities](https://arxiv.org/html/2510.21909v1) | 2025-10-28 | 在同内容语料上分别比较词表、预切分与语种特性，词表加大无法单独消除 token premium。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md) |
| [DiffGRM](https://arxiv.org/html/2510.21805v1) | 2025-10-28 | 离散扩散让同一 semantic ID 的多段条件可双向消费，掩码和解码预算分别校验。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Dynamo 0.6.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.0) | 2025-10-28 | 跨引擎取消路径与 KVBM 分级下沉的资格分开，各依具体后端；同族重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md#kvbm-与多层-cache) |
| [EventFormer](https://arxiv.org/html/2510.21786v1) | 2025-10-28 | 将视频事件内参数与跨事件联系作为两级注意的不同输入。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [FUGU 图表理解诊断](https://arxiv.org/html/2510.21740v1) | 2025-10-28 | 用 probe、activation intervention 和真实坐标补充区分坐标编码与推理消费。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [In-Context Fast Weights](https://arxiv.org/html/2510.21908v1) | 2025-10-28 | 把样本内可变 fast weights 与跨样本固定参数拆开，局部联想和长程信用支持的规则不同。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [KARIPAP](https://arxiv.org/pdf/2510.21844v1) | 2025-10-28 | 把稠密权重换成张量网络收缩，压缩结构与量化精度同时变动使规模收益无法分解。 2 + 2 + 2 = 6 | 争议 | 暂缓：固定实现、同精度同模型对照和总成本，见 §4/5 |
| [LSF-Animation](https://arxiv.org/html/2510.21864v1) | 2025-10-28 | 从中性几何和帧级语音分别提取身份与表达条件，替代每次提供离散身份/情绪标签。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [METR 独立任务范围复核](https://metr.org/blog/2025-10-28-sabotage-report-review/) | 2025-10-28 | 审查记录须保适用范围、证据权限以及对不同任务外推的分歧。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MPCC 被遮盖内容推断](https://arxiv.org/html/2510.21807v1) | 2025-10-28 | 借遮盖建立必须读取图像上下文的训练样本，先验采样和评价须与图像证据分开。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Numerical Fragility in Transformers](https://arxiv.org/html/2510.21770v1) | 2025-10-28 | 把低精度误差诊断落到 attention 的量级、softmax 敏感和 V 条件数，并单独量化归一化条件。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [Policy Optimization Prefers the Path of Least Resistance](https://arxiv.org/html/2510.21853v1) | 2025-10-28 | 保留自由输出时，低难度格式奖励可以压过较高权重的复杂格式。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [RestoreLCC](https://arxiv.org/html/2510.21834v1) | 2025-10-28 | 从成对 dense/pruned 激活差定位受损头，并只给选中的输出加补偿向量。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [SCoPE VLM](https://arxiv.org/html/2510.21850v1) | 2025-10-28 | 文档可由行动逐页选读并显式保留 note，单步 VRAM 和完整导航的代价各自验证。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) |
| [TITA](https://arxiv.org/html/2510.21794v1) | 2025-10-28 | 给冻结 VLM 的生成端提供逐 token 偏好增量，避免等待整条候选完成再评分。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [TernaryCLIP](https://arxiv.org/html/2510.21879v1) | 2025-10-28 | 图像和文本两个编码器同时三值化，蒸馏和实际量化实现要分账。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [The Mirror Loop](https://arxiv.org/pdf/2510.21861v1) | 2025-10-28 | 用真实外部检查前后文本变化测反复自检能否产生新的可用信息。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原证和适用条件，未改变已有长期知识 |
| [TowerVision](https://arxiv.org/html/2510.21849v1) | 2025-10-28 | 多语训练混合、视觉编码器和语言端起点分别改变能力，不宜固定指令微调初始化。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Variance-Reduction Guidance](https://arxiv.org/html/2510.21792v1) | 2025-10-28 | 给定去噪步数时，离线估计局部误差并重选采样轨迹。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Xihe](https://arxiv.org/html/2510.21795v1) | 2025-10-28 | 时序 patch 先保局部，再用错位的跨块连接获取较远历史。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Chain of Execution Supervision](https://arxiv.org/html/2510.23629v1) | 2025-10-29 | 把程序执行状态展开为训练监督，比较原代码、执行解释与不同训练阶段。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Chimera 约束闸](https://arxiv.org/pdf/2510.23682v1) | 2025-10-29 | 对同一有限模拟，将语言策略提出的动作、符号 gate 和反事实效益模型分别验。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：受限原证和适用条件，未改变已有长期知识 |
| [ELBO-KTO](https://arxiv.org/html/2510.23658v1) | 2025-10-29 | 用扩散似然的 ELBO 代理处理非配对偏好，并给 batch baseline 单独减方差。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [Game-TARS](https://arxiv.org/html/2510.23691v1) | 2025-10-29 | 将普通电脑操作和游戏轨迹投影到统一输入接口，单独检查训练分布与推理选择预算。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [LongCat-Video v2](https://arxiv.org/html/2510.22200v2) | 2025-10-29 | 同族重要修订，训练期视频续写的条件画面引入每帧独立噪声水平，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [NUM2EVENT](https://arxiv.org/html/2510.23630v1) | 2025-10-29 | 数字时序先经过受控生成与事件标注再消费，事件推断应按结构化边界评价。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Noise Combination Sampling](https://arxiv.org/html/2510.23633v1) | 2025-10-29 | 线性观测可通过合成噪声的采样项进入扩散逆问题，复用冻结先验。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Ranked Choice Preference Optimization](https://arxiv.org/html/2510.23631v1) | 2025-10-29 | 多候选排序可以提供多于一对的选择似然，但目标仍要取决于可信排名协议。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [Ray 2.51.0/2.51.1](https://github.com/ray-project/ray/releases/tag/ray-2.51.0) | 2025-10-29 | 应用级扩缩容统一读取跨部署指标，稳定性责任仍在 policy；同族重要修订不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [SGLang-JAX](https://www.lmsys.org/blog/2025-10-29-sglang-jax/) | 2025-10-29 | 保请求与复用语义，在 TPU 独立验 batch executable、掩码支持和不同 MoE 路径。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Semantically-Aware Logit Interventions](https://arxiv.org/html/2510.23650v1) | 2025-10-29 | 依据对照上下文差选择性调整 logits，并并行复测任务规则、合法输出和偏见代理。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [Sparsity and Superposition in MoE](https://arxiv.org/html/2510.23671v1) | 2025-10-29 | 把网络激活稀疏与特征数据稀疏分开，再用专家语义指标解释特征分工。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [Structural Scalpel 连续剪层](https://arxiv.org/html/2510.23652v1) | 2025-10-29 | 用连续段的软门搜索剪层，再只补断点附近的层。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [TEMPEST](https://arxiv.org/html/2510.23665v1) | 2025-10-29 | 直接读取压缩媒体的可解析块为编码器提供结构，不必先还原完整媒体视图。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [VisCoder2](https://arxiv.org/html/2510.23642v1) | 2025-10-29 | 将原始生成通过、执行后修复以及图像可用性分别纳入多语言评价。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [FlashInfer 0.5.0rc1–rc3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0rc1) | 2025-10-30 | 把分页输入契约、设备支持与 scale tensor 的实际布局分别验证；同族 RC 的重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Fortytwo](https://arxiv.org/html/2510.24801v1) | 2025-10-30 | 相同候选群内，成对判断聚合和多票多数可以产生不同答案，额外评审预算须单独验收。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [LLM Self-Reference Reports](https://arxiv.org/html/2510.24797v1) | 2025-10-30 | 用非自指条件和干预分离第一人称报告率与待测潜变量。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原证和适用条件，未改变已有长期知识 |
| [MASPRM](https://arxiv.org/html/2510.24803v1) | 2025-10-30 | 由多代理搜索轨迹标记部分交互历史，可在承诺最终答案前选择哪些搜索分支继续。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Ming-Flash-Omni](https://arxiv.org/html/2510.24821v1) | 2025-10-30 | 统一稀疏主干与视频位置、语音/视觉消费者按不同训练目标承担任务。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Parallel Loop Transformer](https://arxiv.org/html/2510.24824v1) | 2025-10-30 | 将不同 token 的 loop stage 错开并共享首轮 KV，缩小后续循环的独立状态。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [ProofSketch](https://arxiv.org/html/2510.24811v1) | 2025-10-30 | 显式符号闭包验证能给短推理草图独立反馈，预算可按未解决前提动态改变。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [Stable-by-Design LPV State Space](https://arxiv.org/html/2510.24757v1) | 2025-10-30 | 让状态转移稳定性从参数化约束进入时序学习，并将潜状态一致性和多步预测并行验。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Emu3.5 技术报告](https://arxiv.org/html/2510.26583v1) | 2025-10-31 | 在统一多模态 NTP 基础上，以第二阶段离散生成适配并行图块，同时保自回归路径的模型任务边界。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Magentic Marketplace](https://arxiv.org/html/2510.25779v1) | 2025-10-31 | 双边模拟可把先到顺序和全可见搜索分别验收，局部团队分数会掩盖搜索受限。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Petri Dish NCA 技术说明](https://pub.sakana.ai/pdnca/) | 2025-10-31 | 把被冻结的局部更新改为模拟中持续优化，并用数字网格消融表明竞争、网格与阈值会改变观察到的模式。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限原证和适用条件，未改变已有长期知识 |
| [zFLoRA](https://arxiv.org/html/2510.25784v1) | 2025-10-31 | 低秩适配一部分乘在输入投影前后可融合到基底，运行时还保留具体 forward 支持条件。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |

## 4. 证据与知识整合

以下为周级材料的证据、局部反证及 Books 判断。原日报证据仍沿原报告。

### [Building Rational Information-Seeking Agents](https://arxiv.org/html/2510.20886v1)

原始 [New #16](https://web.archive.org/web/20251027072757id_/https://arxiv.org/list/cs/new#item16)。v1 §§3–5/Figs.2–5，保角色可见信息、结构化答案和主动询问。受控棋局及 Guess Who 的枚举/采样先验、工具与预算限制了外推，问题数量与人类相关性不是行动质量的因果。只消费普通信息获取案例，Ch79 已有探索预算、可核观测与决策。

### [CESAR](https://arxiv.org/html/2510.20867v1)

原始 [New #8](https://web.archive.org/web/20251027072757id_/https://arxiv.org/list/cs/new#item8)。§§3.2–3.4、§4/Fig.3、Tables4/8。保二值正确性、质量/依据过程分及过长惩罚的不同作用。Qwen2.5-Omni 的未校准思考可退，逐组件消融支持局部控制；AI judge 与真实声学内容、各题答案和请求费用是不同口径。Ch33 负责过程奖励、终局与预算。

### [FPT-Noise](https://arxiv.org/html/2510.20856v1)

原始 [New #5](https://web.archive.org/web/20251027072757id_/https://arxiv.org/list/cs/new#item5)。v1 Fig.2、Table I 与针对干净样本的小节。作者在冻结 CLIP 上使用输入特征变化的阈值调节防御分支。只消费防御效用及原任务干净准确率的反侧，不引入扰动生成细节、攻击复现或泛化鲁棒性结论。Ch72 的安全检测器有效域、miss/误判与独立执行权适用。

### [GranViT](https://arxiv.org/html/2510.21501v1)

原始 [New #329](https://web.archive.org/web/20251027072757id_/https://arxiv.org/list/cs/new#item329)。§§4.1–4.3/Fig.3 与 §5.3 Table3。先 tune vision/projector 的 box-to-caption，再 freeze vision 更新 projector/LLM 的 caption-to-box，局部 teacher 辅助监督。OCR、细粒度与迁移的结果伴随数据和训练变化；候选框/教师生成质量仍是上游约束。Ch23 的区域索引和消费者定位已涵盖。

### [HA-RAG](https://arxiv.org/html/2510.20878v1)

原始 [New #13](https://web.archive.org/web/20251027072757id_/https://arxiv.org/list/cs/new#item13)。v1 Mixed-Precision、Data Placement、Algorithm 1/Figs. 12–14。热度估计同时影响保留精度和数据层级，TurboRAG 是磁盘 BF16 KV，对照并未单独归因一个机制；限 LLaMA2-7B/MS MARCO、厂方指定条件，系统还需支付校准、解压和冷请求尾部。Ch52 的 tiering 按复用分布及数据可读性决策。

### [Multimodal Negative Learning](https://arxiv.org/html/2510.20877v1)

原始 [New #12](https://web.archive.org/web/20251027072757id_/https://arxiv.org/list/cs/new#item12)。§§3.1–3.4 的 late fusion、UCoM 与非目标指导，§4/消融。margin 下界依赖所用的模态权重与条件；动态融合已经偏向强模态，追加改善相对静态更小。不能把独立信息保留当任意噪声下的鲁棒性认证。Ch23 的模态对齐与可消费信息保留已承载。

### [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/)

“Loss function”“Pseudocode”“Distillation for reasoning/personalization”“Dense supervision”核作者原文。用已采样 token 的 teacher/student log-prob 比作负向近似反向 KL、零折扣，不推全 trajectory 正确性。固定教师的 domain/行为证据分开：70/30 中训内部 QA 36→41、IFEval 79→83，原模型 18/85，留未完全恢复。数学 SFT 2M 为外推、Qwen RL 从不同初始跑，作者某实验实际 8B teacher 而成本用 32B估，另有先花 RL 得 teacher 再蒸馏的同起点实验。只采用部分 rollout、density、全费和回补局部证据。2026 退休注与原实验分档。Ch29 教师先与 student prefix 对齐并独立核质量。

### [SGLang 0.5.4.post1/2](https://pypi.org/project/sglang/0.5.4.post1/)

10-26 GitHub 0.5.4 沿 W43 10-24 首包及相同实现，只记公告。后缀版 [98 份差分](https://github.com/sgl-project/sglang/compare/v0.5.4...v0.5.4.post1.patch) 的 #12025 恢复 EAGLE 双 token 标识处理，不能表述哈希保证所有身份隔离。11-01 [157 份差分](https://github.com/sgl-project/sglang/compare/v0.5.4.post1...v0.5.4.post2.patch) #12107 拓宽清空前的旧批次、重叠结果、流水和 P/D 队列检测，释放时的根节点断言用于诊断。#11656 将 PD decode offload 查询提到队列推进前；新 PD multiplex 提案已被 #12267 撤回。Ch51 在统一树 reset 后插入清空条件，实际独立 PRE/POST 已通过。额外回调和组合运行未实证。

### [Avi](https://arxiv.org/html/2510.21746v1)

原始 [New #33](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item33)。v1 §§3.1–3.4/Fig.3、§5/Table3 及 limitations。输入点云与物体分割辅助定位，未来三维表示由 VLM 预测，最终由几何拟合产生动作。初步部件和推拉操作展示不证明接触、失败恢复或普通环境部署。Ch26 已分预测、几何规划、真实控制与反馈。

### [Behavior-Aware Safety Sampling](https://arxiv.org/html/2510.21885v1)

原始 [New #133](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item133)。v1 §§Sampling/Experiments、Fig.2、Tables1–2。固定小量数据增补中，对比随机策略，行为分层和多样性影响作者安全代理分数。类别、标注、首轮/跨次评估和有用性人口有不同误差，只取防守再回归的证据，不列危险样本或规避方式。Ch72 已有定向回归和评价独立性。

### [Capability Ceilings in Autoregressive Language Models](https://arxiv.org/html/2510.21866v1)

原始 [New #124](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item124)。v1 Figs.1–2、评估协议、讨论。OPT/Pythia 特定选择题用固定评分，数学与算术曲线分离；低于随机水平本身是这套协议的限制信号，跨模型 attention 交换会改变兼容性，不能把失败解释成 decoder-only 结构上限。Ch7 已有 loss 与能力任务分账。

### [Crosslingual Tokenizer Inequities](https://arxiv.org/html/2510.21909v1)

原始 [New #147](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item147)。v1 §§3–5/Fig.4/Appendix L Table10。近七千个单语 tokenizer 的词表/平行语料对照；允许跨 whitespace 合并时，CTC 均值/离散度降低但部分长度相关仍在。单语最适词表不说明多语联合分配，压缩也不能推出模型质量或实际成本。Ch11 已有字节、词界与语种预算。

### [DiffGRM](https://arxiv.org/html/2510.21805v1)

原始 [New #70](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item70)。v1 §§3.2–3.4、§§4.3–4.4。将语义 ID 的组成改为并列编码，以不确定度选 coherent mask，并以置信度安排 parallel denoise。只采用结构离散生成案例，仍需查所有元素的合法联合映射、搜索工件和完整解码费用。NDCG 的推荐协议不可以替通用生成质量。Ch24 已区分 mask、状态更新和提交。

### [Dynamo 0.6.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.0)

官方 exact [0.5.1→0.6.0](https://github.com/ai-dynamo/dynamo/compare/v0.5.1...v0.6.0.patch) 为 257 份。此处只核 #3465/#3193 多后端取消、#3481/#3513 协调关停、#3352 vLLM PD 连接、#3532 磁盘 offload 过滤。后者是候选下沉时按 sequence hash 更新衰减计分，非真实读取的命中率或已复制承诺。已列 EPP 打包与 DS-R1 预 profiling 限制，后端组合、实际清理时序和收益未复现。Ch52 已分 tiering、结束态和路由状态。

### [EventFormer](https://arxiv.org/html/2510.21786v1)

原始 [New #55](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item55)。§§3–5/Fig.2、Tables2–3。原数据集由已有视频事件语料构建，节点包含模态细节和共指。共指强度 0.5 配置比无共指更差，不能把结构标注或分数当真实动态/因果。Ch25 已区分结构状态、可预测事件与环境转移。

### [FUGU 图表理解诊断](https://arxiv.org/html/2510.21740v1)

原始 [New #30](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item30)。§§3.2–4.4/Figs.2–5。合成散点 3968 个题图对；单／少点可受益于真实坐标，多点统计任务有退步。线性读出表征能含坐标，因果替换影响输出，但 probe 可读不证明语言模块正常使用，也不认证真实多图表设计。Ch23 的表示可读性与消费分验为 owner。

### [In-Context Fast Weights](https://arxiv.org/html/2510.21908v1)

原始 [New #146](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item146)。v1 §Method、Fig.2 及 toy task 对照。数字序列/回归及 CIFAR-FS/Omniglot 闭集实验中，显式短时矩阵由局部受调制更新或内循环的梯度更新，外部学习静态参数。线性可分短联想的静态基线也能解决，另有矩阵占用与序列状态重置。不会据此采用实际生物或任意部署在线改参数。Ch17 已覆盖推理态可变性与训练信用。

### [KARIPAP](https://arxiv.org/pdf/2510.21844v1)

原始 [New #105](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item105)。精确 v1 PDF pp.20–25 方法和 Fig.1/Table1。将权重 reshape 后以 iPEPS/TRG 近似，Figure/Table 的 93% 方案还用了混合 FP16/INT4，百分比是存储口径，不能代独立收缩收益。文中的推导用局部 bond rank 忽略实际布局，GPU 配置、完整稀疏/量化基线及运行成本未能闭合。只保问题，不采用性能或训练可行性。取得固定实现、同精度/模型的端到端对照与完整成本后重开。

### [LSF-Animation](https://arxiv.org/html/2510.21864v1)

原始 [New #122](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item122)。v1 SIE-Encoder、HIFB、两阶段 VQ 接口和 §Experiments/Fig.6。同语句多情绪、多身份的演示和 3DMEAD 分项只支持其源数据，冻结特征也有既有预训；未知身份/音频分布不保证任意可迁移。Ch24 已把条件、运动 latent 与解码分开。

### [METR 独立任务范围复核](https://metr.org/blog/2025-10-28-sabotage-report-review/)

原 Executive Summary 区分草稿、受限原件、书面或口头补充和公开报告。第三方审查的记录拆开政策意见、可审核材料与被质疑的任务外推，不能从双方条件性一致推无风险。公共读者不能复核全部私有样本；只采独立监督、覆盖面与不确定性，不保危险交互或再现步骤。Ch66 已区分外部复核授权、总体与切片。

### [MPCC 被遮盖内容推断](https://arxiv.org/html/2510.21807v1)

原始 [New #72](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item72)。v1 训练/评测数据构造与 §Experiments/Fig.4。隐去物体后用剩余上下文判别候选，作者对比 SFT、RFT 与先验样本；错误答案也参与生成选项。仅支持同协议任务及 OOD 探索，不能把遮盖目标识别当全开放图像可验证推理。Ch23 已覆盖视觉线索、代理监督和消费者。

### [Numerical Fragility in Transformers](https://arxiv.org/html/2510.21770v1)

原始 [New #42](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item42)。§§3.1–3.4 的一阶近似、Tables1–3、§4 的 Tiny-ViT/CIFAR-10 模式。名义 unit roundoff 与实际混合乘累的核行为分开；实测预警是同实验里相关/置换证据，非部署的已校准停机指标。LayerNorm 指标及 epsilon 小改限 epsilon-dominated 条件，不能当作任意 transformer 成功率或训练稳定性定理。Ch17 已分残差/归一化及数值预算。

### [Policy Optimization Prefers the Path of Least Resistance](https://arxiv.org/html/2510.21853v1)

原始 [New #113](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item113)。v1 §§3–5/Figs.2–5 的嵌套、互斥和 KL 约束对照。多模型/多策略更新在此人工奖励任务先满足较简单格式，即使复杂格式倍率增加；行为是显式输出格式，不能推断模型没进行隐式推理，也不证明所有可验证奖励都有同样排序。Ch33 的奖励支持、机会和代理信用足够承载。

### [RestoreLCC](https://arxiv.org/html/2510.21834v1)

原始 [New #95](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item95)。v1 Eq.2 起、激活校准、§Experiments 的恢复和消融。BoolQ/Wanda 探索只提供定位证据；最终补偿是任务校准后的常量偏置并保持稀疏结构，需分开验各剪枝模式、参数融合和端到端时延。Ch49 已有压缩产物、补偿与实际执行格式。

### [SCoPE VLM](https://arxiv.org/html/2510.21850v1)

原始 [New #110](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item110)。v1 Chain-of-Scroll 状态/转移、episodic GRPO、Tables2–3。当前页、已有 note、滚动与终止分工，固定每步视觉预算，仍有非法索引、过早回应、跨页信息遗漏和总轮次费用。ANLS/VRAM 的页级对照不是页面恢复或整体 net latency。Ch75 分活跃上下文和可追溯历史。

### [TITA](https://arxiv.org/html/2510.21794v1)

原始 [New #61](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item61)。v1 §§3.1–3.3/Alg.1 和 §4 对照。奖励模型与目标模型同一 prefix 的 log-prob 比用于下一步引导；异 tokenizer 只近似映射 top-k。每步两模型推理以及偏好样本和视觉条件都计费，不能称偏好即图像事实、零成本或目标主干已适配。Ch20 已区分 logits steering/完整序列检验。

### [TernaryCLIP](https://arxiv.org/html/2510.21879v1)

原始 [New #129](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item129)。v1 §§Ternarization/Distillation、CC12M 配方、Tables2 起模型及分类/检索。近似梯度和蒸馏均消耗训练，三值编码只对应权重表示，存储、GPU/CPU 实际执行、激活精度与质量必须分别比较。Ch49 已保 QAT、格式与后端运行的配套条件。

### [The Mirror Loop](https://arxiv.org/pdf/2510.21861v1)

原始 [New #120](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item120)。精确 v1 PDF Methods、Results/Figs.1–3。144 序列、3 个供应方、四种任务，某轮加入外部信息后的 edit distance 与 n-gram/embedding 变化。文本漂移和可验证正误是不同目标；不能把距离衰减解释为推理极限或支持未证的 autoregressive 因果。只报告受限观察。

### [TowerVision](https://arxiv.org/html/2510.21849v1)

原始 [New #109](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item109)。v1 训练配置、逐语种/数据配方结果和 cultural comprehension/translation 分项。混合多语样本的增益和语种方向不对称，不外推未测语种；数据与架构并变的模型级排名不授唯一因果。Ch23 已有语种、表示与监督分层。

### [Variance-Reduction Guidance](https://arxiv.org/html/2510.21792v1)

原始 [New #59](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item59)。v1 误差分解、轨迹选择及多配置生成对照。保持当次采样步数只能约束模型调用数的一个维度，误差代理及离线搜索、不同 sampler 和噪声参数均影响真实端到端成本；图像生成质量不证明每个路径误差单调或跨模型直接复用。Ch24 的频率/时间步和独立采样预算适用。

### [Xihe](https://arxiv.org/html/2510.21795v1)

原始 [New #62](https://web.archive.org/web/20251028072401id_/https://arxiv.org/list/cs/new#item62)。§3.1–3.3/Fig.2、§4.4 的原消融。HIBA 在块内和块间的稀疏路由支持若干尺度预测，受测 GIFT-Eval 时序和量化评价并非任意语言长上下文；模型家族规模、混合数据、目标及真实执行都需另算。Ch22 的局部预测/跨块可达性已有覆盖。

### [Chain of Execution Supervision](https://arxiv.org/html/2510.23629v1)

原始 [New #10](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item10)。v1 数据制备、§3 和 Tables1/3/4。对同一代码来源构造执行轨迹，监督还同时受实例、解释目标与生成采样范围影响；只消费闭合普通程序与数学题证据，不从代码 explain 表面认证任意思路正确、复现或环境授权。Ch27 已覆盖可执行数据质量和制备溯源。

### [Chimera 约束闸](https://arxiv.org/pdf/2510.23682v1)

原始 [New #48](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item48)。精确 v1 PDF §§3–4/Figs.2–3。TLC 仅在离散价格/投入菜单及有限转移下检查显式不变量，实际部署、观测误差和估计器因果正确性无证。消融比较有/无 gate 的特定模拟，改变整体策略与候选选择，不采用真实价格建议、不声称正式保障已扩到线上系统。已知工作流的受限案例，只保报告。

### [ELBO-KTO](https://arxiv.org/html/2510.23658v1)

原始 [New #33](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item33)。v1 §§3.1–3.2、§4 的 loss bias 与 §5/LLaDA-8B 对照。ELBO 代换可产生目标偏差，普通题质量、自动偏好、样本配比和目标估计不是一回事；同采样协议局部支持，不认证 AR 和 diffusion 可共用精准似然口径。Ch34 已有训练目标与似然替代分工。

### [Game-TARS](https://arxiv.org/html/2510.23691v1)

原始 [New #50](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item50)。v1 §§2–4，训练期比较 loss 衰减，执行期保 Sparse Thinking 的路径选择。只采用非战斗游戏、常规代理的统一输入与预算证据，具备输入接口不等任意动作授权、设备或任务适配。Ch81 的动作归属、观察和独立结果回传适用。

### [LongCat-Video v2](https://arxiv.org/html/2510.22200v2)

[原 Replacement #848](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item848)。对 [v1](https://arxiv.org/html/2510.22200v1) 的主要差额是 §4 Progressive Pre-training 增加条件帧噪声和 Diffusion Forcing 归属，§3.3.1 已存在的固定随机时间步只新增来源说明。原 W43 发布覆盖运行和资产；10-28 New 是技术稿渠道。原文没有在相同配置隔离新训练扰动的反漂移量，不能把演示当一般正确保证。Ch24 已区分训练扰动、采样阶段和续写状态。

### [NUM2EVENT](https://arxiv.org/html/2510.23630v1)

原始 [New #11](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item11)。v1 §§3–4、Tables1–2。结构事件与数值编码对齐，包含模型辅助标签、合成过程和实际测试两域。precision/recall 仍只核代理目标，从时序推断的事件句及解释不能作为真实因果。Ch23 已有模态 provenance 与跨表征融合。

### [Noise Combination Sampling](https://arxiv.org/html/2510.23633v1)

原始 [New #14](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item14)。v1 §3 的 noise subspace/观测项和 §4/Tables1–2。少步与常规步数、FFHQ/ImageNet 及多种 solver 各看 PSNR/FID/LPIPS；收益不同任务不齐，额外估计不随去噪步数自动消失。Ch24 区分条件、采样器与实际调用。

### [Ranked Choice Preference Optimization](https://arxiv.org/html/2510.23631v1)

原始 [New #12](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item12)。v1 §3.1–3.2、Tables1–2 与 §4。MNL 和 Mallows-RMJ 的目标读取不同排序结构，二元条件才退化到部分熟悉目标；AlpacaEval/Arena-Hard 的自动 judge 和多候选制备费用分别承担。多标注项不自动消除顺序、相关性与 tie 偏差。Ch34 已覆盖从偏好比较到训练概率模型。

### [Ray 2.51.0/2.51.1](https://github.com/ray-project/ray/releases/tag/ray-2.51.0)

10-29 [2.50.1→2.51.0](https://github.com/ray-project/ray/compare/ray-2.50.1...ray-2.51.0.patch) 315 项，#57857 才是 Train v2 default 变化，Serve application policy #57535/#57548/#57637 和 replica 指标 #57202/#56871 是不同证据。11-01 [2.51.1](https://github.com/ray-project/ray/compare/ray-2.51.0...ray-2.51.1.patch) 3 项，#58309 支持相同 GPU tensor list 的 NIXL metadata 重用，仍不支持部分重叠但不同的 tensor 集合同在一 actor。受测版本外存储/生命周期、稳定控制、已发布 wheel 全架构一致性未验。Ch63 已覆盖跨层控制与实际资源。

### [SGLang-JAX](https://www.lmsys.org/blog/2025-10-29-sglang-jax/)

技术发布 Architecture、RPA v3、Scheduling、MoE、Speculative 和 Roadmap，Git 历史已有前件。RadixCache/overlap 输入合同与 JAX/XLA shape 预编译、Pallas 核分开。RPA tree verify 的自定义 mask、EPMoE/FusedMoE 按负载条件，调度空隙只为作者 Qwen3-32B 观察，不代表端到端 latency，Megablox 比较另计。P/D 与 HiCache 当时只列 roadmap。Ch49 Semantic Portability 的同期版本案例已承载。

### [Semantically-Aware Logit Interventions](https://arxiv.org/html/2510.23650v1)

原始 [New #29](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item29)。v1 §2、Tables1–2、Figs.2–3、Limitations。Dynamic 调节和静态方向的剂量对照只在所测选择题、可删除上下文设定与特定模型成立，双 forward 新增时延；invalid rate 不能代真实流畅性或全人口公平性。Ch20 已分分布引导及采样后任务评价。

### [Sparsity and Superposition in MoE](https://arxiv.org/html/2510.23671v1)

原始 [New #42](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item42)。v1 §§3–5/Figs.2–4/Table1。合成稀疏特征的 toy MoE 在不同初始化观察不同分工，专家激活比例和 monosemantic proxy 有可对照变化。测试没有认证大模型所有路由、负载均衡或保真实能力。Ch21 已分容量、路由及专家功能。

### [Structural Scalpel 连续剪层](https://arxiv.org/html/2510.23652v1)

原始 [New #30](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item30)。v1 机制、训练剪接和 LLaMA 系列结果。连续段和单层剪枝的表示破坏不同；优化、端点调校、评测不同稀疏率都计费，局部任务保留率不能变成服务加速或与量化无条件可加。Ch49 已有持久压缩产物与修复回归。

### [TEMPEST](https://arxiv.org/html/2510.23665v1)

原始 [New #39](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item39)。v1 §3/Fig.1、§4/Tables1–2。块 embedding 及重建辅助负责不同目标，分类端在限定压缩格式和任务可以少 token；文件解析、校验、跨 codec 及不能保留的细节仍须验。分类结果不说明无损解码或所有输入少费。Ch23 已分 codec 和消费者能力。

### [VisCoder2](https://arxiv.org/html/2510.23642v1)

原始 [New #23](https://web.archive.org/web/20251029073024id_/https://arxiv.org/list/cs/new#item23)。v1 §§3–4 与 §6。679K 训练样本覆盖十二语言，基准的 888 任务覆盖八语言，验证两者不共用分母；多轮增加环境调用及修复预算，运行成功不能代图像语义或生产安全。Ch66 区分测试、render 与真实目标。

### [FlashInfer 0.5.0rc1–rc3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0rc1)

官方 [0.4.1→rc1](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.1...v0.5.0rc1.patch) 49 份，#1930 取 page prefill 真实 max_q_len、#1769 FP8 MHA/KV 特定路径、SM90 FP8 JIT 另核。10-31 [rc1→rc2](https://github.com/flashinfer-ai/flashinfer/compare/v0.5.0rc1...v0.5.0rc2.patch) 3 项，#2012 SM121 mm_fp4 可达；11-01 [rc2→rc3](https://github.com/flashinfer-ai/flashinfer/compare/v0.5.0rc2...v0.5.0rc3.patch) 3 项 #1963 修 SM120／121 特定 BMM scale 输入的连续性，#2013 调整 POD benchmark 人口。按包、硬件和 kernel 矩阵，不从具体修复推所有 FP8/FP4 或生产净速。Ch49 已有量化布局和后端执行。

### [Fortytwo](https://arxiv.org/html/2510.24801v1)

原始 [New #42](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item42)。v1 §4、§6 与 GPQA 等普通任务比较。保集体候选池、排序和评价预算；同一模型群不代表相同推理/裁判次数，不采用抗滥用、隐蔽或安全保证。官网 10-31 宣传另是事件，本窗依据 10-30 原 New。Ch82 的聚合、独立验证和代价已有覆盖。

### [LLM Self-Reference Reports](https://arxiv.org/html/2510.24797v1)

原始 [New #39](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item39)。v1 §§2–5、Tables1–3 和报告标注。三个闭源族的文本现象与开权重模型的 SAE 干预并非同一个总体实验；prompt、评判器与控制各有边界。这里只保评价可被措辞和输出分布改变的反证，不把自述或预期干预效果当可观察的主体状态。

### [MASPRM](https://arxiv.org/html/2510.24803v1)

原始 [New #44](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item44)。v1 §§4.1–4.2 与 Tables1–3，MCTS return 用作局部训练目标，推理与 ORM 终值不同。匹配平均 agent calls 的比较仍有 PRM calls、总 token 与搜索费用，不能把 MATH/GSM8K 答案当多代理治理机制。Ch82 拥有搜索状态、角色验证和提交。

### [Ming-Flash-Omni](https://arxiv.org/html/2510.24821v1)

原始 [New #57](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item57)。v1 Fig.2、§§2–4、Tables1–3。明确早先模型 preview 与 arXiv 技术披露，主体是更稀疏 MoE、VideoRoPE 和条件生成/识别的具体接口。容量、活跃参数、对照模型与长输出预算不等于服务性能；多任务表无法验证所有链路同一成本。Ch23 已分对齐、条件与读出。

### [Parallel Loop Transformer](https://arxiv.org/html/2510.24824v1)

原始 [New #60](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item60)。v1 Figs.1–3、§2、§3/Tables2–3。因果允许的跨 token 工作错开，首轮 KV 提供全局历史，后续有 gated SWA 补局部状态。同参数对照不等同有效计算/训练方案，状态共享和并行优化各有 memory/scheduling 成本，不能称零增量或跨系统一律更快。Ch17 温和推导跨轮状态、执行深度和可保信用。

### [ProofSketch](https://arxiv.org/html/2510.24811v1)

原始 [New #49](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item49)。v1 §3.1–3.2/Fig.1、§4/Table1。前向闭包在原规则集上限定资格，verifier 正确不补形式化漏项；比较模型的 token 和准确率，不从 verifier 输出推开放世界真值。Ch80 已分自我澄清、独立检测和证据范围。

### [Stable-by-Design LPV State Space](https://arxiv.org/html/2510.24757v1)

原始 [New #13](https://web.archive.org/web/20251030072852id_/https://arxiv.org/list/cs/new#item13)。v1 Schur 约束、潜在初值 encoder 和基准识别对照。定理仅沿原参数条件，不能由单步矩阵稳定任意延伸到所有时变切换、外扰与闭环系统。基础系统识别小模型支持稳定性要求与长期误差区分。Ch25 已有学习转移和独立状态闭环。

### [Emu3.5 技术报告](https://arxiv.org/html/2510.26583v1)

原始 [New #370](https://web.archive.org/web/20251031072959id_/https://arxiv.org/list/cs/new#item370)。v1 §2/Fig.3、§5 DiDA、§6 若干图生成对照。模型公告 BJT 10-30 与精确论文 10-31 分工，原公告未附可核同样的研究正文。作者并行加速的图像口径与全长交错生成、视频交互、闭环控制各自验收，不宣称总服务倍率。Ch24 已有从串行预测到扩散掩码解码的边界。

### [Magentic Marketplace](https://arxiv.org/html/2510.25779v1)

原始 [New #4](https://web.archive.org/web/20251031072959id_/https://arxiv.org/list/cs/new#item4)。v1 §3–5 的模拟市场、理想/受限发现和规模对照。先出现偏好只在作者控制任务/代理，不推真实价格、交易或对参与方影响。MSR 当日发布记录与 New #4 同日，后续博客另算。Ch66 已规划反事实控制、协议和总体分数分验。

### [Petri Dish NCA 技术说明](https://pub.sakana.ai/pdnca/)

作者 10-31 页面 Methods、State update、Grid size impact 和 [三页简稿](https://pub.sakana.ai/pdnca/assets/pdf/pdnca.pdf)分开。早型稿已经展示同步学习、空间权重与选定帧，正式会议在 10-06～10，11-05 为后续传播。此处只采用作者新增公开的单/多代理、网格尺寸和共享占据阈值对照，argmax 图只是连续加权状态的渲染，entropy 非复杂度/长期适应证明。只限合成数值网格，不能外推推理训练或实体材料，故仅报告。

### [zFLoRA](https://arxiv.org/html/2510.25784v1)

原始 [New #7](https://web.archive.org/web/20251031072959id_/https://arxiv.org/list/cs/new#item7)。v1 §§3.1–3.2、§4–5/Fig.2/3。固定激活和两个融合方向的代数与各端实测分别验。H100 和 Galaxy NPU 属不同内核路径，初始和已装载状态不同；省中间步不等适配热交换或所有精度上零延迟。Ch30 已区分合并权重、训练旁路与实际推理。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。只有对应的具名原件到达后才定点重开。

- [Daily 原始覆盖和终态限制](./_sources/DAILY_REUSE.md#实际来源与停止位置)保留每一日的缺段与精确再开条件。混元整源及特定平台原停止对象保持。未直接保存的日级首方目录须取得当时带日入口，不能用当前目录倒推历史。
- [周级机构](./_sources/WEEKLY_ORG.md)中的 Ai2 Papers、BFL Blog、Reflection 与 PI 需对应原始时间切片或同窗作者正文。旧 PI 429 入口延续既有停止。
- [日期及早稿账](./_sources/PAPER_DELTA.md)记实际日档能解决什么，以及仍需早版、主分类原日榜、作者／出版方补件的精确身份。获得新证据仅重开该家族与其依赖结论。
- KARIPAP 结构与混合量化同时变化，保 §4 中心争议。只凭固定版本的实现、匹配精度/模型的收缩对照和可核运行费用重开。
- 窗外 11-03 原公告已经单列原件并移交 W45。11-01 最近公开 New 实为 Oct31，本周不把捕获时间换成新论文日期。

## 6. 复核

复核者：`/root`，独立于正文和 Ch51 作者 `/root/weekly_org`。
结论：通过

Ch51 的一处清空条件已完成独立 PRE 与实际写后复核。


复核七份 Daily 的实际窗口和 555 个复用键、五日官方原榜及周六重复。检查全部 58 个家族的日期、证据和 Books 处置。对照早论文或产品与修订的身份，抽检 CiteGuard、FlowMesh、LongCat、SGLang 和 Emu3.5。LongCat 10-29 差额只采精确 v2 新披露的训练条件，早作者 PDF 的同字节仍待证。KARIPAP 报告继续隔离混合精度、存储与收缩计算的关键争议；Sakana 只留作者数值网格的受限新增对照。按日证、范围、安全、撤回、机构宣传和 Cross 原主分类分层检查排除及保留项，未将有限抽检视作全站覆盖。

Ch51 原书上下段与对照快照仅新增一段，清理的等待、运行批、重叠结果和 P/D 队列，以及树根错误检测的适用性分别核验。原索引对象 2a99dc9b70bbd491040640db87afbc5a8952b333 保持。V3、187 个相对链接与工作区／索引差异检查通过。框架和 GPU 均未运行。
