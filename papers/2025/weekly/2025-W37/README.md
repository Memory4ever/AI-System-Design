# Weekly Research — 2025-W37

**规范：** V3
**窗口：** 2025-09-07 ～ 2025-09-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:54:09+08:00

## 1. 结论

七份已验 Daily 的用户授权补充窗口逐日覆盖北京时间 09-07～13。复用原候选表 436 行及证据，按 arXiv 或其他原始链接有 428 个论文 ID 与 8 个其他键。Qwen3-Next 的原模型发布与 VaultGemma 的隐私单位已经日级审阅。旧稿 [原件](./_sources/LEGACY_2040758.txt)只用于定位具名差额。

本周有 39 个独立增量家族，其中 27 项深入、12 项标准。Books 有 2 项整合、35 项已有覆盖、2 项仅报告。Ch46 补齐动态合批下缓存切分如何改变归约顺序，Ch14 记录因果前缀可为旧位置增加一条匹配分支和相应状态义务。PyTorch 的分布式工程材料说明保存负担、本地恢复与全局持久化，以及首 token 返回和 Decode 可运行资格，都需要独立验收。旧稿中的 v1 日期和 release 渠道纠错见 §5 和附件。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 09-07, 09-08, 09-09, 09-10, 09-12, 09-13 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 09-07, 09-08 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)。历史目录或明确识别的同身份材料保留停止。 | 受阻 | 仅在用户明确恢复授权后定点继续。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 09-07, 09-08, 09-10, 09-11, 09-12, 09-13 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 09-10, 09-11, 09-12, 09-13 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 09-07, 09-08, 09-10, 09-11, 09-12, 09-13 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | [七份 Daily](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)及[实际原公告](./_sources/PAPER_DELTA.md#实际原始榜单范围)，定点 09-08／10／11／12 New 340／414／366／370；对比 09-13 回放仍是周五榜，按需核 cs.SD。 | 受阻 | 09-09 原回放 429／超时，明确当窗 v1 已用可核联合界；不作全列表承诺。具体早稿／撤回和跨周保留见 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-02 Memory → 09-09 融资 → 10-24 Studio，读取可见日期邻接。 | 已检查 | 09-09 是融资公告，未提供新的训练、推理或部署实证。 |
| SRC-AI2 | [Research offset 56](https://allenai.org/research?o=56)、[offset 60](https://allenai.org/research?o=60) 各 9 条，08-28 OLMoASR → 09-16 流动评测 → 10-01 Asta。 | 受阻 | Research 可见段无本窗具名采用；[Papers](https://allenai.org/papers) 的完整日期切片未取得。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 限四张可见卡，05-29 Kontext 至 11-25；07-31 Krea 沿 [W31](../2025-W31/README.md#2-来源覆盖)。 | 已检查 | 当期主研究目录所见范围，未将其他渠道算作零发表。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 本窗定点普通请求 HTTP 429 后止。 | 受阻 | 只在正常得当期目录或有明确日期的新技术披露时定点重开。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 的研究技术条目 2024-12-02 → 2025-09-16 Bigger and Better Worlds。 | 已检查 | 09-16 交 W38；当前只签该可见技术片。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三条，2025-07-03 非技术更新 → 2026-07-26。 | 已检查 | 官方列表所见范围。 |
| SRC-REFLECTION-AI | [News](https://reflection.ai/news) 原件九项最早可见 2026-05-22，保该日报告范围之外的实际停止位置，当前 [Blog](https://reflection.ai/blog) 夹窗见 [W33](../2025-W33/README.md#2-来源覆盖)。 | 受阻 | 缺当期可复查技术切片或具名首方内容。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见正式机构公开始于 2026-03-10。 | 不适用 | 目标窗早于机构公开。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 的 09-10 确定性专文 → 09-26 Modular Manifolds → 09-29。核官网首篇及相关实验。 | 已检查 | 采用缓存边界和固定切分约束；未随 09-10 原库分发的 FlexAttention 修改保限制。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 扩展开放环境项目，实读列表邻接。 | 已检查 | 只签该官方公开研发列表。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 08-25 模型融合 → 09-17 AI CUDA Engineer → 09-25 ShinkaEvolve。 | 已检查 | 后两条窗外；不把采访或组织内容收为机制。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构公开见 2026-05；公开研究始于 2026-06。 | 不适用 | 早于机构公开。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 首端 2026-05-12；[Updates](https://www.mindlab.im/updates) 首端 2025-12-01，比照当期机构介绍。 | 不适用 | 早于已证机构入口节点。 |
| SRC-SAND-AI | [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无版本；[MagiAttention p2](https://github.com/SandAI-org/MagiAttention/releases?page=2) 实核 07-30 v1.0.3 至 10-13 v1.0.4。 | 已检查 | 限近窗版本；未见当周版本或独立新机制触发。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 目前可定日最早 09-30 LoCoMo，EverOS 公开 Releases 仍止 2026。 | 受阻 | 需当期技术入口的日期记录或具名原件。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 预测 pilot → 10-14 MALT；[Blog](https://metr.org/blog/) 08-12 科学沟通 → 10-23 gpt-oss 评审。 | 已检查 | 两种出版条目按实际空档，未把后文提到的九月活动当对应日期的公开报告。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条、[第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 正式版本跨窗；官方 Blog 扩到 DCP 09-12、XCCL 案例及 Meta 分离 09-13 BJT，时区与页面文字分开。只核三具名当窗披露。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条，[core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.15.0rc2 09-03 → 0.15.0rc3 09-08 → 0.14.0rc7 09-08 → 0.15.0rc4 09-15。 | 已检查 | 0.14.0rc7 tag 09-04 而 wheel 09-08；0.15.0rc3 tag 及 wheel 09-08。真实 rc2→3 的 !3892/revert/!3962 通信组变化单独审。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) 08-21 → [v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.5 08-21 → 0.17.6 09-20。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条，[v0.10.1.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1.1) 08-21 → [v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) 09-13 → [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.1.1 08-21 → 0.10.2 09-14。 | 已检查 | 补 GitHub rc1 09-10、rc2 09-12、rc3 09-13；GA 09-13，PyPI 首 wheel 09-14 BJT。rc3→GA 仅两条 CI/ARM 打包变更，系列功能在前沿 RC 的源码比较。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条，[v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1) 08-24 → [v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) 09-12 → [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) 10-07。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.2rc2 09-05 → 0.5.2 09-12 → 0.5.3rc0 09-15。 | 已检查 | RC2→GA 精确 166 条；核 09-10 HiCache 说明和发布版 #9741/#9861 边界。前窗 host 回收不重计，已识别停止材料不展开。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-FLASHINFER | [第 34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 条、[第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 条，[v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) 09-05 → [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008) 10-08。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.3.1 09-05 → 0.4.0rc0 09-18。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.3 09-06 → 2.28.7 10-22。 | 已检查 | GitHub 当前版表在 10-07，具体 CUDA 12 工件夹窗较早 09-06 至稍后版本，只签到实际可见渠道。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条、[第 7 页](https://github.com/huggingface/transformers/releases?page=7) 10 条，[v4.56.1](https://github.com/huggingface/transformers/releases/tag/v4.56.1) 09-05 → [v4.56.1-Vault-Gemma-preview](https://github.com/huggingface/transformers/releases/tag/v4.56.1-Vault-Gemma-preview) 09-12 → [v4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2) 09-17。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.56.1 09-05 → 4.56.2 09-19。 | 已检查 | 09-12 VaultGemma Preview 指向同一 VaultGemma 发布，模型及 DP 粒度已在 09-13 Daily 核；单独对比 preview 版本。普通 v4.56.x 依各阶段实际发布时间。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条、[第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条，[ray-2.49.1](https://github.com/ray-project/ray/releases/tag/ray-2.49.1) 09-03 → [ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) 09-20。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.49.1 09-03 → 2.49.2 09-20。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-TENSORRT-LLM | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条，[v1.1.0rc2.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2.post1) 09-06 → [v1.1.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc4) 09-10 → [v1.1.0rc2.post2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2.post2) 09-15。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0rc3 09-04 → 1.1.0rc4 09-10 → 1.1.0rc5 09-17。 | 已检查 | RC4 GitHub 与 PyPI 09-10 BJT，rc3→rc4 107 commits。定点 #7117/#7360/#7106，保护性隔离不扩大授权。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) 08-28 → [v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19。 | 已检查 | 08-28 0.4.1 至 09-19 0.5.0，跨窗结束；只作 P/D 相关周级具名比较对照。 |
| SRC-OPENREVIEW | [Daily 实际触发](./_sources/DAILY_REUSE.md) 复用具体会议、稿件和限制，仅核各日已建立身份；不重跑会议目录。 | 受阻 | 受阻原稿沿各日的具体外部条件；单列指定材料的 Stop 不变。 |
| 表外：[IEEE Xplore](https://ieeexplore.ieee.org/document/11111950) | [Guided Decoding 的旧出版定点](../../09/_sources/daily-20250910/REPAIR_REVIEW_20261019.md#48-bacon实际guided-decoding06631精确旧出版family有限d通过2026-10-21)，只按相同题名、作者、DOI 与精确 v1 关系核旧刊。 | 受阻 | 06-25 出版身份可证；原 IEEE 全文未取得，不把旧日期当全文同一。 |
| 表外：[WinT3R 作者发布](https://github.com/LiZizun/WinT3R) | 08-29 固定 README／checkpoint、09-04 代码时点、09-08 原始 arXiv New #339；只比较同家族可验的源和正式论文增量。 | 已检查 | GitHub Pages 的仓提交接口 403 后停止；早仓文件只证制品层，不从提交时刻推上线时分。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Megatron Core 0.15.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0rc3) | 2025-09-08 | 同族候选版重要修订：FSDP 通信组角色统一仍要保调用默认、拓扑和 buffer 资格，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40 · FSDP 状态分片](../../../../books/part-04-training-system/40-megatron.md#distributed-optimizer-与-fsdp-style-state-sharding) |
| [WinT3R: Window-Based Streaming Reconstruction with Camera Token Pool](https://arxiv.org/html/2509.05296v1) | 2025-09-08 | 同族重要修订（正式论文新增实质证据）：分别改变可交互观测窗和相机历史池，对点图、姿态和等待做定点消融，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · 重建到可推进表示](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation) |
| [Can Multiple Responses from an LLM Reveal the Sources of Its Uncertainty?](https://arxiv.org/html/2509.04464v1) | 2025-09-08 | 多次作答的不一致可触发不同诊断与处理，但辅助解释须有独立参照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 回答或拒答](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) |
| [Just-in-time and distributed task representations in language models](https://arxiv.org/html/2509.04466v1) | 2025-09-08 | 持续可探知的任务标识与能恢复任务行为的局部状态是两种证据；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 · 中间状态](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#表示是为后续计算服务的中间状态) |
| [No Clustering, No Routing: How Transformers Actually Process Rare Tokens](https://arxiv.org/html/2509.04479v1) | 2025-09-08 | 罕见 token 的高影响单元不必形成可检出的局部模块或单一注意力入口；2 + 1 + 2 = 5 | 深入完成 | 仅报告：两种架构和限定检测方法的负面证据 |
| [DecMetrics: Structured Claim Decomposition Scoring for Factually Consistent LLM Outputs](https://arxiv.org/html/2509.04483v1) | 2025-09-08 | 拆分事实声明时分验原意、完整性和原子性，以防形式短而消费端效果差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 可执行表示与原观测保真](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表示可执行消费者可用与原观测保真是三份义务) |
| [DeepTRACE: Auditing Deep Research AI Systems for Tracking Reliability Across Citations and Evidence](https://arxiv.org/html/2509.04499v1) | 2025-09-08 | 把既有引用质量量尺带进具名 deep research 结果，核“有引文”和“证据确实支撑”的分歧；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 完整评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |
| [Do MLLMs Really Understand the Charts?](https://arxiv.org/html/2509.04457v1) | 2025-09-08 | 控制题型来测图形估读，将 OCR 捷径、允许误差和解题格式变化分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 输入与整链评估](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#完整对象怎样落到输入适配器与执行路径) |
| [CoCoNUTS: Concentrating on Content while Neglecting Uninformative Textual Styles for AI-Generated Peer Review Detection](https://arxiv.org/html/2509.04460v1) | 2025-09-08 | 评审检测要区分原内容来的判断和风格改变造成的误报，不能只报二类精度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 检测单位与分布](../../../../books/part-06-ai-infrastructure/72-security.md#检测单位与生成分布必须对应) |
| [RECAP: REwriting Conversations for Intent Understanding in Agentic Planning](https://arxiv.org/html/2509.04472v1) | 2025-09-08 | 固定 planner 时改变意图重写，需分别测计划变化、用户偏好和真实执行；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 · 偏好、观察和意图](../../../../books/part-07-agent/78-tool-calling.md#偏好当前观察与意图澄清) |
| [UniVerse-1: Unified Audio-Video Generation via Stitching of Experts](https://arxiv.org/html/2509.06155v1) | 2025-09-09 | 拼装已有视频与音频专家需测跨流联合注意力与训练时序噪声，单模能力不能替代同步；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 音频时间与播放提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层) |
| [Reverse-Engineered Reasoning for Open-Ended Generation](https://arxiv.org/html/2509.06160v1) | 2025-09-09 | 让参考答案约束离线思路搜索，检查思路和新任务结果各自的识别条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 · 反向生成示范](../../../../books/part-04-training-system/29-sft.md#demonstration-可以由当前失败轨迹反向生成) |
| [Test-Time Scaling in Reasoning Models Is Not Effective for Knowledge-Intensive Tasks Yet](https://arxiv.org/html/2509.06861v1) | 2025-09-09 | 较长推理同时改变作答率和作答后的准确率，知识评价须逐题区分两条转换；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 回答与拒答效用](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) |
| [MAS-Bench: A Unified Benchmark for Shortcut-Augmented Hybrid Mobile GUI Agents](https://arxiv.org/html/2509.06477v1) | 2025-09-09 | 在相同可用 GUI 任务中，外部预制和 Agent 制备捷径分别验收，以免把多给的接口当原模型能力；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 · 工具资产制备与执行](../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新) |
| [HICRA：作者项目的多模态与错误诊断增量](https://tiger-ai-lab.github.io/Hierarchical-Reasoner/) | 2025-09-09 | 同族重要修订：新增视觉语言对照的作者公开材料，用于约束策略短语代理，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 功能短语的信用](../../../../books/part-04-training-system/33-grpo.md) |
| [Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) | 2025-09-10 | 固定归约图需包含同序列缓存／新算边界及 split 大小，不只 batch 行数；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 · Selective Determinism](../../../../books/part-05-inference-system/46-continuous-batching.md#selective-determinism把-verify-变成第三类-iteration-work) |
| [Causal Attention with Lookahead Keys](https://arxiv.org/html/2509.07301v1) | 2025-09-10 | 后到且已进入当前因果前缀的 token 可增加旧位置匹配分支，值路径和可见边界分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 · 条件化匹配](../../../../books/part-02-model/14-self-attention.md#改变匹配表示从独立-qkv-到条件化替代) |
| [Mini-o3: Scaling Up Reasoning Patterns and Interaction Turns for Visual Search](https://arxiv.org/html/2509.07969v1) | 2025-09-10 | 以轮数封顶的未知结果不宜被训练成明确失败，测试预算扩大需独立计费；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 轨迹长短和预算](../../../../books/part-04-training-system/33-grpo.md) |
| [vLLM 0.10.2 RC 与 GA](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) | 2025-09-10 | 同族重要修订：后端可用域、服务输入契约与发布工件分开校验，不重复评分 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 · Runtime 和接口](../../../../books/part-05-inference-system/50-vllm.md) |
| [TensorRT-LLM 1.1.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc4) | 2025-09-10 | 同族候选版本重要修订：传输的 PP 层范围、视频映射与缓存隔离身份分别入约束，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 执行计划与请求状态](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [CARE: Decoding Time Safety Alignment via Rollback and Introspection Intervention](https://arxiv.org/html/2509.06982v1) | 2025-09-10 | 逐段防护要先定未提交前缀和检测延迟，再单独评价回退与重新生成增加的成本；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 生成控制前移](../../../../books/part-06-ai-infrastructure/72-security.md#safety-control-从生成后过滤前移到候选与失败轨迹) |
| [FediLoRA: Heterogeneous LoRA for Federated Multimodal Fine-tuning under Missing Modalities](https://arxiv.org/html/2509.06984v1) | 2025-09-10 | 异构 rank 的填零位置不能进入同一归一分母，模态缺失处理与本地个性化须独立查；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 · 多 Adapter 合并](../../../../books/part-04-training-system/30-lora.md#多个-adapter-能否直接相加) |
| [Not All Splits Are Equal: Rethinking Attribute Generalization Across Unrelated Categories](https://arxiv.org/html/2509.06998v1) | 2025-09-10 | 按未见类别自身划分仍可能泄露共享上类，且要分开属性分布偏移和概念相似性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 结论相对于分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [veScale: Consistent and Efficient Tensor Programming with Eager-Mode SPMD](https://arxiv.org/html/2509.07003v1) | 2025-09-10 | Eager 分片的随机流、dispatch 元数据和梯度通信各自携带逻辑布局；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · 分布式不变量](../../../../books/part-04-training-system/36-distributed-training.md#分布式训练必须保持哪些不变量) |
| [GSTBench: A Benchmark Study on the Transferability of Graph Self-Supervised Learning](https://arxiv.org/html/2509.06975v1) | 2025-09-10 | 在统一图预训底座上切换下游任务和读出，防止单类迁移结果被当成跨任务一般性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [DIET-CP: Lightweight and Data Efficient Self Supervised Continued Pretraining](https://arxiv.org/html/2509.06990v1) | 2025-09-10 | 只有已发布 backbone 时可用不依赖原预训头的少样本续训，需分配到下游标签和读出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 · 预训练](../../../../books/part-04-training-system/28-pretraining.md) |
| [FedAPT: Federated Adversarial Prompt Tuning for Vision-Language Models](https://arxiv.org/html/2509.06992v1) | 2025-09-10 | 联邦调优中客户端标签支持与服务端防守评价人口分开，稀缺类需独立回归；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 训练链身份与安全](../../../../books/part-06-ai-infrastructure/72-security.md#模型与生成链的供应链状态也要可验证) |
| [MoLoRAG: Bootstrapping Document Understanding via Multi-modal Logic-aware Retrieval](https://arxiv.org/html/2509.07666v1) | 2025-09-10 | 从语义候选沿页面关系有限扩展，验证可达页、证据充分与答案分别作用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · RAG](../../../../books/part-07-agent/76-rag.md) |
| [VLMs-in-the-Wild: Bridging the Gap Between Academic Benchmarks and Enterprise Reality](https://arxiv.org/html/2509.06994v1) | 2025-09-10 | OCR 分块方式不同也可对照字符，但未匹配区域与语义完整性要另留；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估输入和适配器](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#完整对象怎样落到输入适配器与执行路径) |
| [LALM-Eval: An Open-Source Toolkit for Holistic Evaluation of Large Audio Language Models](https://arxiv.org/html/2509.08031v1) | 2025-09-11 | 分开输入模态对成绩的影响，以及多端测量许可与模型 token 的两个资源口径；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Harness 与 Environment](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |
| [Bias after Prompting: Persistent Discrimination in Large Language Models](https://arxiv.org/html/2509.08146v1) | 2025-09-11 | 基准偏差减少仍可保留方向性，应在相同任务的 intrinsic、零样本和示例适配之间对账；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 人口和行为维度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义) |
| [AntiDote: Bi-level Adversarial Training for Tamper-Resistant LLMs](https://arxiv.org/html/2509.08000v1) | 2025-09-11 | 防御发布模型被后续改权重时，须在固定授权和预算人口同时查对齐退化与任务质量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 模型与制品供应链](../../../../books/part-06-ai-infrastructure/72-security.md#模型与生成链的供应链状态也要可验证) |
| [Video Parallel Scaling: Aggregating Diverse Frame Subsets for VideoLLMs](https://arxiv.org/html/2509.08016v1) | 2025-09-11 | 改同一视频的分帧证据给多次推理后合并，验证流间误差相关和单流遗漏分别影响收益；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 帧预算与事件覆盖](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#帧预算事件覆盖与补充读取) |
| [Reshaping the Forward-Forward Algorithm with a Similarity-Based Objective](https://arxiv.org/html/2509.08697v1) | 2025-09-11 | 把逐层正负写入变成对代表特征的局部训练，固定模型后可一遍读出，训练和推理成本分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4 · 训练目标和梯度路径](../../../../books/part-01-worldview/04-why-models-learn.md#方向估计梯度代理与真实目标) |
| [SpatialVID: A Large-Scale Video Dataset with Spatial Annotations](https://arxiv.org/html/2509.09676v1) | 2025-09-12 | 把连续相机估计、离散运动词和自由描述分开标注并保存导出关系；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · 重建到可推进表示](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation) |
| [Distributed Checkpoint: Efficient checkpointing in large-scale jobs](https://pytorch.org/blog/distributed-checkpoint-efficient-checkpointing-in-large-scale-jobs/) | 2025-09-12 | 后台进程减少控制面争用，规划与落盘缓存需要不同一致性和故障域资格；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 · 异步保存](../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io) |
| [SGLang 0.5.2：RC 之后的缓存和兼容变更](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) | 2025-09-12 | 同族重要修订：远程缓存前缀只取已匹配缺块，特定后端禁用不兼容组合，不重复评分 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 · Runtime 与缓存](../../../../books/part-05-inference-system/51-sglang.md) |
| [PyTorch 2.8 native XCCL: Intel / Argonne cases](https://pytorch.org/blog/pytorch-2-8-brings-native-xccl-support-to-intel-gpus-case-studies-from-argonne-national-laboratory/) | 2025-09-13 | XPU 默认 collective 选择及训练框架接入获得借用旧发布的新验证口径；2 + 2 + 1 = 5 | 标准完成 | 仅报告：既有 backend 交付后的具名接入验证，区域配置不普适 |
| [Disaggregated Inference at Scale with PyTorch & vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/) | 2025-09-13 | 代理可先发布首 token，而 Decode 仍须等待本地 KV 注入并回到 scheduler，预算独立；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 · Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |

## 4. 证据与知识整合

### [Megatron Core 0.15.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0rc3)

0.15.0rc3 tag 和首个 PyPI 工件均 09-08 BJT。[rc2→rc3](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.15.0rc2...core_v0.15.0rc3.patch) 35 条独立提交，!3892 引入、随后 revert、!3962 再引入通信组角色合并。保最终放回代码及测试的实际范围：区分模型和梯度通信需求的命名，从统一参数容器显式选组；对已有消费者应验组 topology、fallback 与测试覆盖，不把同一容器变成一次 collective 或数值等价证明。同支 !3881 可用对称 GPU buffer 的条件与兼容分开；未运行。另 0.14.0rc7 tag 为 09-04，09-08 上传旧源同版 wheel，单记为渠道差额。

### [WinT3R: Window-Based Streaming Reconstruction with Camera Token Pool](https://arxiv.org/html/2509.05296v1)

08-29 固定首方 README 已描述重叠窗、token pool 与同版本 checkpoint 的下载；09-08 New #339 本周只保论文 §3.1–3.2/Fig.3、§4.6 Tables 5–6 的正式实验和延迟义务。窗内帧可双向互动，作者用宽 4/步长 2，等待窗满才处理；局部点图不消费全历史，姿态头消费相机 token pool，仍随时间增加。去除 pool 与去除窗口的受限对照分别检查点图和 pose。不能把 4 帧等待当逐帧严格因果或较快平均重建当 p99。现 Ch25 将观测恢复与预测、控制效用分开，早项目和论文不作为两个新家族。

### [Can Multiple Responses from an LLM Reveal the Sources of Its Uncertainty?](https://arxiv.org/html/2509.04464v1)

09-08 官方 New #10。v1 §§4–5 Tables 2–4 将回答分歧归为输入歧义、知识缺口或并存，再分别试消歧与资料补充。改善回答是间接干预证据，§7 说明缺诊断标签和抽取内容的直接指标；补资料仍有推理失败。每题十次采样再加两步分析，未验证线上成本。Ch66 已分测量分数、真实正确性与处理决策。

### [Just-in-time and distributed task representations in language models](https://arxiv.org/html/2509.04466v1)

09-08 官方 New #12。v1 §§2–3 Figs2–4 和附录 T4，Gemma v3 4/12/27B 的层残差替换预先在 50 条查询中择层。11/14 个简单任务能在最后 A: 冒号看到示例累积，多个格式位置仍可线性读出任务标识却不能同样恢复准确。长答案和混合任务的效果常局部衰减，后者基于原 8-shot 能完整作对样本。局部可移植性不证明内部任务如何计算。Ch5 已将可读与功能性干预分开。

### [No Clustering, No Routing: How Transformers Actually Process Rare Tokens](https://arxiv.org/html/2509.04479v1)

09-08 官方 New #24。v1 §§2–4 Fig1/Tables1–2 对 Pythia-410M 和 GPT-2 XL 的高影响单元按所建图做社区检验，模块度接近随机对照，p=0.42～0.84；单 head 与累积干预得到不同依赖。选择阈值、图定义、token 频率、模型及消融条件固定，未建立普遍无路由或该现象的训练因果。只保受限反证与日期，原 OpenReview challenge 保持隔离。

### [DecMetrics: Structured Claim Decomposition Scoring for Factually Consistent LLM Outputs](https://arxiv.org/html/2509.04483v1)

exact v1 §§3–6/Tables 1–3、§8。DecMetrics 用三种结构质量信号评估分解，分解评测与后级 fact-check 结果分别报告；训练目标及受控合成族不等真人判断或真实检索真值。T5 容量和训练信号的局部比较仍有个别指标回退，不能从表连推通用事实可靠性。原仓早信号未证同全文，09-08 原 New 确认 arXiv 层，Ch66 已分表示保真和真实消费。

### [DeepTRACE: Auditing Deep Research AI Systems for Tracking Reliability Across Citations and Evidence](https://arxiv.org/html/2509.04499v1)

exact v1 §3/§4 Table 1、App A/B/Tables 2–3。此前 2410.22349 有用户研究、16 种问题与多指标，沿 [原回执](../../09/09/README.md#5-缺口与下一步)保前史。新增只取五个具名 deep research 系统及 GPT-5 普通搜索的结果，分开来源数量、可访问性及 citation/claim 支持。Table 1 用阈值分段且样本窄，2025 的 provider／检索权限／配置未完全匹配，不能从 rank 断言机制或深搜必优。Ch66 已承载来源、时间、检索路径和 judge 身份。

### [Do MLLMs Really Understand the Charts?](https://arxiv.org/html/2509.04457v1)

exact v1 CRBench、Evaluation、Tables 1–4。数值须由视觉图形近似读取而非直接寻找完整数字；标称容差准确率与训练/直接答/CoT 口径分别核。合成样式、图表种类、题目构造以及传统评估对比条件变动意味着范围较窄，消融不能证明内部逐步可解释或任意真实图都能正确估值。早 OpenReview 路线曾遇挑战，原榜确立 arXiv 公告，本次不据论坛元数据推全球首发。Ch66 已分原输入、工具辅助、解析和输出验证。

### [CoCoNUTS: Concentrating on Content while Neglecting Uninformative Textual Styles for AI-Generated Peer Review Detection](https://arxiv.org/html/2509.04460v1)

exact v1 Data Construction、Experiments Tables 2–5。原始人与合成混合场景区分后对比多类 F1 和二类鲁棒，部分通用检测器在混合与风格分层明显不稳定。模拟写作来源和合成编辑链不能认证逐句真实作者，人工和模型共评数据不能作为现实研究诚信判决。本次只收防御性误报量尺、分布边界和人工复核，不采用绕过检测的优化流程。Ch72 已保检测定位、真实分布与处置权限。

### [RECAP: REwriting Conversations for Intent Understanding in Agentic Planning](https://arxiv.org/html/2509.04472v1)

exact v1 §§2–5、Table 2/Fig.3。把原对话编为意图输入，在固定 GPT-4o 参数比较两种重写，对 RECAP-toy 的人评偏好强于 IN3，后者多 tie，结果随对话长度、人工/合成样本组成和判断器变。结构图编辑距离与选中一份计划均不能证明正确理解或真实操作成功。作者 2026 的 Blog/后刊仅作同族，未回填结果。Ch78 已保明确目标、不确定与澄清、原观察和执行后检验。

### [UniVerse-1: Unified Audio-Video Generation via Stitching of Experts](https://arxiv.org/html/2509.06155v1)

exact v1 §§3.2–3.5 Fig.1／2、§4 Tables 1–2、§5。预训练 Wan2.1-1.3B 视频和 ACE-Step 音频分支在每块互读，拼装需要投影、跨流 position、联合标注和音频表示监督；独立噪声时刻作为训练分支。表 2 的无独立采样对照在多个音画共同指标上变差，也在部分分项优于完整配置；数据约 7600 小时及不同配对任务限定归因。现 Ch24 已分音频时间推进、联合生成的条件化与最终播放消费者；不能由同流输出推在线情感或音画闭环质量。

### [Reverse-Engineered Reasoning for Open-Ended Generation](https://arxiv.org/html/2509.06160v1)

exact v1 §§2.1–2.3、3.1–3.4 Tables 1–2。围绕优质目标答案，在离线由教师生成和局部修改候选 trace，训练时让学生以正常指令作为条件；参考答案只属离线生成权限，trace 是可解释的假设。Table 2 初始未优化 trace 与完整路径在写作分项明显异向；有无 20K 合成数据比较也改变训练人口和处理费，不能确认文体以外的通用增益或独立内部推理。Ch29 已覆盖从训练可得结果反推示范、训练产物与在线消费者分别验收。

### [Test-Time Scaling in Reasoning Models Is Not Effective for Knowledge-Intensive Tasks Yet](https://arxiv.org/html/2509.06861v1)

exact v1 §§3–5/Figs.1–4、Tables 1–2、附录 A。12 个 reasoning 模型和两个短答事实基准中，增加 test-time 预算未一致提升准确；同题转移显示有的幻觉率下降来自弃答，有的增加来自由弃答转错答。thinking vs non-thinking 的比较角色不同，开放模型用相应预算方法，闭源模型部分是 effort / thinking budget 参数，不能把单位和实际 FLOPs 混为同量。作者短答与确认偏误案例只支持分开验 outcome 与作答策略；Ch66 已保决策分层、条件正确率、标注与失败分母。

### [MAS-Bench: A Unified Benchmark for Shortcut-Augmented Hybrid Mobile GUI Agents](https://arxiv.org/html/2509.06477v1)

exact v1 §§3.4–3.6、5.1–5.3 Tables 2–4，139 个任务／11 个 app，原题可只走 GUI，另给 88 个已有 shortcut。让生成的捷径过实际调用，分看其重用到基准后的任务结果，而不是只数产生多少工具；作者结果中生成捷径与预制的效率或鲁棒有差距。题目为可由特定工具加速的任务，工具覆盖量、调用次数和环境状态改变均影响结果，不能推出任意 UI 自主构造成功或业务授权。Ch78 已把制备、依赖、运行时检查、读取真实结果与普通 GUI 退路分开。

### [HICRA：作者项目的多模态与错误诊断增量](https://tiger-ai-lab.github.io/Hierarchical-Reasoner/)

沿 [09-06 Daily v1](../../09/06/README.md#4-证据与知识整合)及 Ch33。作者项目 News 09-09 公布，固定 09-10 BJT 初始 [页面源码](https://github.com/TIGER-AI-Lab/Hierarchical-Reasoner/blob/90a43f11886d77bf70bfaf583e1a11ba90c294e1/index.html)已有文本/VLM 结果与 token 熵／策略短语分开；后来 09-19 BJT 回放可证 [arXiv v2](https://arxiv.org/html/2509.03646v2)正式稿，不把提交日或早项目归作 v2 精确公告日。v2 §4 Tables 1–2 及错误类型新增细分，但仍以作者的短语、人审/模型、合成任务统计作证；作者项目未给每一正式表格的当日原样证据。保模型规模/初始化、相对 GRPO 及熵维度不同角色，不能从相关性推出通用策略形成因果，Ch33 已承载受限信用和回退。

### [Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)

Batch invariance、Batch-invariant Attention、Implementation/Experiments。对 80+48、32/block，分别处理会形成 3+2 个逻辑块；统一 page table 先提交新 KV，再按与请求批次无关的固定 split-size 归约。作者说明部分 FlexAttention 内部改动最初未随代码发布。Qwen3-235B 固定提示、温度 0 的 1000 次输出从 80 种变一种；单 GPU、Qwen3-8B、1000 序列、90–110 输出 token 的计时 26→55 秒、优化 attention 后 42 秒，硬件型号/精度/并发数未披露。BigMath 的 RL 对照按 sampler/trainer identity 单独验证，不能从 greedy 近似确定性证明跨训练栈等价。Ch46 在 verifier 前增加 KV 布局与归约契约，保原 fallback。

### [Causal Attention with Lookahead Keys](https://arxiv.org/html/2509.07301v1)

exact v1 §§2.2–2.5/Eq.2、8、10、Theorems 1–3、§§3、9.2.1/2 Tables 6、8。当前已见 token 的更新投影对旧位置的 Q^U 加权，递推加到 lookahead 累积 U；当前 query 结合 causal 与 lookahead 两路分数，真正传值仍用 causal V。Prefill 通过三角结构重排避开为所有位置显式物化，decode 用线性于历史的更新，但必须保 U、Q^U、K^C、V^C。保 v1 消融中近 head 数的对照及新增状态和带宽，不能从 FLOPs 阶数推相同部署净时，更不能读取模型正在预测的未来内容。Ch14 在同 token QK 耦合后补一段，明确附加 score 分支、缓存义务及标准注意力的退路。

### [Mini-o3: Scaling Up Reasoning Patterns and Interaction Turns for Visual Search](https://arxiv.org/html/2509.07969v1)

exact v1 §§3.2–3.4/4.1–4.3、Tables 1–3/Figs.7–8。超过轮数上限的未完成响应屏蔽损失，视觉冷启动、hard RL 样本和图像像素上限共同影响搜索；六轮训练的某些样本测试时可运行更多轮，不能把完整结果归 masking 单因果。Table 1 不同基准分别用 Avg@32/@8/@1，§4.3 六轮初期更快但 12 轮较晚可到更高，12M 像素例早停反退。Ch33 已列预算截断对分组/有效训练人口的影响，保原未完成/真实错误、工具回合和像素开销分开。

### [vLLM 0.10.2 RC 与 GA](https://github.com/vllm-project/vllm/releases/tag/v0.10.2)

GitHub rc1 的 UTC 09-09 18:05 转 09-10，rc2 09-12、rc3 与 GA 09-13、PyPI 首 wheel UTC 09-13 23:00 转 09-14。[GA 比 rc3](https://github.com/vllm-project/vllm/compare/v0.10.2rc3...v0.10.2.patch) 两项仅 CI/ARM wheel。系列的受影响实现看 [#24521](https://github.com/vllm-project/vllm/pull/24521) FlashMLA Blackwell 可用性检查、[#24577](https://github.com/vllm-project/vllm/pull/24577) FlashInfer/Triton 在非 SM100 FP8 KV 分支，以及 [#18800](https://github.com/vllm-project/vllm/pull/18800) 旧 prompt 参数 fallback 移除。后端可派发、数值与请求正确性须分别验，现有 Ch50 版本生命周期与后端回归承载；不把 RC 同核心改动重复归到 GA。

### [TensorRT-LLM 1.1.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc4)

[rc3→rc4](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.1.0rc3...v1.1.0rc4.patch) 107 条，PyPI 与 GitHub 09-10；只有 branch manifest 和具体测试覆盖这个历史版本。[#7117](https://github.com/NVIDIA/TensorRT-LLM/pull/7117) 在不均匀 PP 侧交换实际层区间并定点支持 NIXL，[#7360](https://github.com/NVIDIA/TensorRT-LLM/pull/7360) 增视频缓存身份且约束预测 token 数与真实 encoder 数据，[#7106](https://github.com/NVIDIA/TensorRT-LLM/pull/7106) 用请求 cache salt 区分匹配命名域，测试验证同 salt 的命中行为及异 salt 序列下的边界。后者只作为防御性复用隔离信号，不能替代访问授权、可信传输或所有 RDMA/并行拓扑已验；Ch49 保布局、消费者与兼容前提。

### [CARE: Decoding Time Safety Alignment via Rollback and Introspection Intervention](https://arxiv.org/html/2509.06982v1)

exact v1 §§2–4.4/Figs.4–5/Table 1 和限制。防护 guard 对尚未交付的内容保有限缓冲和重新生成机会；作者在指定模型和风险测试中比较缓冲范围、复核次数、输出质量及平均等待 tokens。重复失败与等待资源可能同时增长，平均 token 等待不等端到端 P95；已送用户/外部 tool 副作用另有提交权与撤回条件，不能被重解码。证据只采用防护机制和边界，Ch72 已分候选、检测、复核、人审和发布。

### [FediLoRA: Heterogeneous LoRA for Federated Multimodal Fine-tuning under Missing Modalities](https://arxiv.org/html/2509.06984v1)

exact v1 §§2.2–4/Tables 1–3、Limitations。§3.1 在共同 rank 支集上归一，填零等于无贡献而真实零值可仍属有贡献的客户端；§3.2 用前一轮全局参数修补选层，是另一干预。分别平均 A 和 B 不等于平均 BA，rank 坐标可对齐是额外条件；局部 ROUGE-L-Sum、分层和给定遗漏率不认证跨客户端隐私、通用模态补全或无偏。Ch30 已保合并表示兼容、实际更新变换和验证。

### [Not All Splits Are Equal: Rethinking Attribute Generalization Across Unrelated Categories](https://arxiv.org/html/2509.06998v1)

exact v1 §§2–3、Tables 1–2。候选拆分为普通类别、上类或嵌入群组，报告属性预测和上类 proxy，并重看 K 变化。分组更强时属性分也下降，两个量非同一个事实，概念关联统计不证出现测试标签串流或因果识别；嵌入共享偏误、支持差异和监督预算需另验。结论限属性探针及当前类别、Ch66 已覆盖支持域、预测分母与基线。

### [veScale: Consistent and Efficient Tensor Programming with Eager-Mode SPMD](https://arxiv.org/html/2509.07003v1)

exact v1 §§3–6、§8/Tables 1、3、5、真实 eager 模型限制。按逻辑张量视图组织分布式 RNG 的位置来区分协调 shard 与本 rank RNG，dispatch C++ 路径、缓存布局和通信融合分开。权重初始化错配示例和相近 FP32 loss 支持具体一致性，不授 FSDP/任意随机算子、数值或墙钟等价；需要独立计 CPU dispatch、同步和丢失回退。旧 veScale 项目公开年份与论文的 09-10 original New 区分，Ch36 已承载计算同一性、拓扑和执行约束。

### [GSTBench: A Benchmark Study on the Transferability of Graph Self-Supervised Learning](https://arxiv.org/html/2509.06975v1)

exact v1 §§4.1–4.4、Tables 3–4 与 Link Prediction 对照。固定 ogbn-papers100M 来源，分别测 GCN/GAT、节点分类与链路预测，比较随机初始化与多个目标。VGAE 的分类表现不保链路预测方向，某些迁移退步亦说明冻结/微调方式和数据结构会改变预算结论。数据集、目标标签、LLM 派生特征及所支持图任务限制共因，不从排名推一般模型scale。Ch66 已承载迁移任务、读出、人工或测量分母的分开。

### [DIET-CP: Lightweight and Data Efficient Self Supervised Continued Pretraining](https://arxiv.org/html/2509.06990v1)

exact v1 §§2–3/Table 2、非临床的附表和限制。续训用样本身份式自监督替代未发布的原训练头，和独立分类评估分开。只读非医疗视觉数据为通用对照；近邻和线性读出、in-domain 与外部类目出现异向变化，1000 图例受模型、增强和训练轮次限制。原模型单独权重、继续预训状态和下游切片须分别验收，现 Ch28 已承载数据分布/目标、回归成本和停止边界。

### [FedAPT: Federated Adversarial Prompt Tuning for Vision-Language Models](https://arxiv.org/html/2509.06992v1)

exact v1 §§3.2、4.1–4.3、Table 主对照与限制，仅采用防御。聚合侧标签表示辅助各客户端的本地防御调优；实验证据只对给定的划分、视觉任务与受限威胁口径有效。全局标签支持、少类参与、非 IID、良性退回和客户端资源必须同时核，局部防护分数不能代表真实更新权限、联邦隐私或新类别。Ch72 现有版本隔离、授权及干预前后回归是消费边界，不采攻击构造。

### [MoLoRAG: Bootstrapping Document Understanding via Multi-modal Logic-aware Retrieval](https://arxiv.org/html/2509.07666v1)

exact v1 §§3.2–3.4、4.1–4.4、相关表与 App。按文档页建相似边，从语义 Top-w 开始让 VLM 评分，只扩未访近邻再按融合分选择可读 Top-K；微调相关判断器额外消耗合成标签。它会遗漏图不连通或起始分低的关键页，相关概率和正文证据支持仍分责。文档任务提升受候选跨度、模型和组件预算，实际 VLM 调用不可省略。Ch76 已有受控目标索引、证据充分性与回退原文约束。

### [VLMs-in-the-Wild: Bridging the Gap Between Academic Benchmarks and Enterprise Reality](https://arxiv.org/html/2509.06994v1)

exact v1 §§III-E–G、IV 及 Algorithm 1。BlockWeaver 对应文本分块，以片段重组后作字符级比对，并列未匹配内容，区别文字相等与组块一致。此法尚依赖合理文字顺序，跨块交错可能失败；作者 gold 部分由 VLM 生成并经审核，不能以局部对齐当开放领域正确性、空间归属或完整企业验收。采用无边框被测输出的可比性，Ch66 已给输入、解析、主评分与覆盖分别验收。

### [LALM-Eval: An Open-Source Toolkit for Holistic Evaluation of Large Audio Language Models](https://arxiv.org/html/2509.08031v1)

09-11 官方 New #22 确立 v1；09-12 Replacement #624 [v2 AU-Harness](https://arxiv.org/html/2509.08031v2) 经规范化实际只改名字、工程链接和文字，观测指标不变，当前 v4 不回填。exact v1 §§3–6、T1–6、附录/限制沿 [已验事实](../../09/_sources/daily-20250912/SUP_SCREEN_20261012.md#forms8-08031首次必要source与有限跨日恢复终点待唯一采用)：全局 token 是并发许可，按端点容量分片、归还和重试排队，和模型计费单位独立。Parallel 用最长数据集耗时构造理想下界；T6 BFCL 文本 88→音频 78.5 只说明指定 TTS/模型处理链的分布差，不能隔离语音或 ASR 根因。Ch66 已要求测量前绑定输入通道、并发/harness、重试与有效人口。

### [Bias after Prompting: Persistent Discrimination in Large Language Models](https://arxiv.org/html/2509.08146v1)

exact v1 §§3–4、Table 1/Fig.3/Tables 2–3、伦理及 App。WinoBias 的明确题用于任务正确率，偏差量尺分语义歧义和职业；适配后均值和分项方向可以异步变化，绝对下降不能代模型个别职业或现实公平性。样本、适配与美国劳动统计标签的有限定义要随结论保存，同现象跨版本相关性不识别训练原因。只作防御监测、比较和人工验证，不采用开发者假定或跨语言公平保证。

### [AntiDote: Bi-level Adversarial Training for Tamper-Resistant LLMs](https://arxiv.org/html/2509.08000v1)

exact v1 §§2.1、3–5 的防护目标和评测，不转录移除限制的机制或配置。比较原防护模型与有防守训练的模型在指定权重编辑威胁下的拒绝及一般任务代价；对有限预算、模型和训练分布的常见修改，不能证明全访问权重不可被改变或不会影响无害能力。实际发布消费层仍要核版本、允许变更、回归和服务隔离，Ch72 已列防御性完整性及发布门。

### [Video Parallel Scaling: Aggregating Diverse Frame Subsets for VideoLLMs](https://arxiv.org/html/2509.08016v1)

exact v1 §§3.1–3.2/Eqs.8–12、§4 Figs.2–4、Limitations。让多流看不重叠的帧集合再合并输出分布，把流间误差相关和未见事实造成的偏差分别带入近似分析；采样互斥不能保证误差独立或能证跨流细粒度事件。模型 2B–32B、Video-MME 无字幕及 EventHallusion 对照只支持指定人口；总帧处理、多次运行、聚合与尾延迟都计入。Ch23 已有帧预算和事件覆盖分责。

### [Reshaping the Forward-Forward Algorithm with a Similarity-Based Objective](https://arxiv.org/html/2509.08697v1)

exact v1 §§4–6、逐层训练与代表项对照。单 triplet 与多负集合的局部目标读同类/异类 embedding，推理可相对预制各类表示查距离；选择单个代表省比较费用但代表身份与分布改变，不能保证通用最优或消除训练反传。MLP 图像分类中的 CIFAR-10 距反向传播仍有差距，多负候选增加训练 forward 次数。Ch4 已把局部训练代理与真实端目标、训练和实际推理比较分开。

### [SpatialVID: A Large-Scale Video Dataset with Spatial Annotations](https://arxiv.org/html/2509.09676v1)

09-12 原 New #367。exact v1 §§3–4/Figs.3、6–13、Table 1。用估计 pose 的相邻相对位移和旋转映射受限动作词，阈值过滤静止片段，再用几何信息修订 VLM 描述；它会改变数据采样与标签分布。估计轨迹和对象运动共线、变焦、强畸变时不能充当运动真值；阈值过滤与可见人口改变都需保 lineage。规模、相机描述反例和同处理统计不够证明控制成功或标签误差净收益，Ch25 已区分重建有效性与下游动作充分性。

### [Distributed Checkpoint: Efficient checkpointing in large-scale jobs](https://pytorch.org/blog/distributed-checkpoint-efficient-checkpointing-in-large-scale-jobs/)

官方 UTC 09-11 18:51:46，BJT 09-12。原文 Figs.1–7、Local Checkpointing 和 Appendix 把 badput 拆为加载、保存前台损失和回退重算；线程参与 collective、pickle 和训练抢 GIL，背景进程仍需 staging/固定内存；仅当 plan 无变化才复用全局 metadata，重分片或 storage/schema 改动须重新核 plan/可恢复性。节点本地保存与跨节点副本/RPO、远端持久退路分开，2× 是指定实验 GPU 堵塞阶段的 staging，不是端到端。Ch35 同步基线、异步完成障碍、局部故障域和 RPO 已承载；不把现行文档列的所有实现状态回填 2.8。

### [SGLang 0.5.2：RC 之后的缓存和兼容变更](https://github.com/sgl-project/sglang/releases/tag/v0.5.2)

[精确 0.5.2rc2→0.5.2](https://github.com/sgl-project/sglang/compare/v0.5.2rc2...v0.5.2.patch) 166 条，09-12 BJT PyPI/GitHub。核 [#9741](https://github.com/sgl-project/sglang/pull/9741) 用原 Radix 前缀结果后只向 LMCache 请求对齐缺段，按层交换装载，定点测试空 miss、命中量及 K/V 对照；[#9861](https://github.com/sgl-project/sglang/pull/9861) 是特定 MLA+SM100+DP>1、非 Triton backend 关闭 chunked prefix cache 的启动分支。两项是功能与兼容，不授跨设备完整支持或同模型速度。[09-10 HiCache 工程说明](https://lmsys.org/blog/2025-09-10-sglang-hicache/)同族说明 GPU/CPU/后端源及不同 workload 的配置，不能用条件外的倍数证明该两个补丁的独立收益。更早的 Host 预取释放与边界测试沿 W36，不能直接把总 release notes 的日期贴到新增改动。

### [PyTorch 2.8 native XCCL: Intel / Argonne cases](https://pytorch.org/blog/pytorch-2-8-brings-native-xccl-support-to-intel-gpus-case-studies-from-argonne-national-laboratory/)

官方 UTC 09-12 20:19:31，BJT 09-13。08 月 2.8 已有 backend，本文支持 Linux Intel 数据中心 GPU 上 native XCCL 的运行资格和 TorchTitan Llama3 8B 接通；按设备选择默认组和显式后端探测分别理解，不能把 GPU 存在当编译支持。Fig.3 单 Aurora 节点 12 ranks 的 FSDP2 收敛和保存与 Fig.4 约 2K ranks 的 C4、节点内 TP／跨节点 FSDP 分开；未得到同载荷 backend 速度对比。其他 AI for Science 案例保范围外，报告只记录公开部署条件与具名训练验证。

### [Disaggregated Inference at Scale with PyTorch & vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/)

UTC 09-12 16:35:34 为 09-13 BJT。原 Components / Optimizations / Performance Results。Prefill 逐层产生 KV 并经临时 host/GPU buffer 和多 TCP streams 注入预分配的 decode blocks，完成才使请求再进 scheduler；proxy 可先发送 Prefill 的首 token，timeout/cancel 仍需清临时状态，不能代远端写完成。效果比较绑定 Llama4 Maverick、每机 8×H100、TCP、输入 2000/输出 150；同 QPS 的 1P1D TTIT 更平，极高负载的 TTFT 反而陡增；精度/完整 SLO 未披露。缓存缺段单传仍是作者试验，RDMA 是未来路线；Ch55 已保恢复、背压与输出/存储分责。

## 5. 缺口与下一步

本周已按可读原件处理具名项。下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。指定材料到达后定点重开。[论文与公告差额](./_sources/PAPER_DELTA.md)保留旧稿 22 键、具名日级新证、版本修订和有界排除。

- arXiv 两份 09-09 原回放分别为 429／超时，实际具名硬公告已由其余四日原榜恢复，当天确定候选可用出版时制与同 DOI 登记的联合日界。LAVa .09754 的旧范围是 09-12 至 09-15 BJT，09-12 原 New 无该 ID，09-15 两个不同回放均 429、cs.LG CDX 未给此前原榜；若正常取得 09-15 原公告、同期具名首方记录或有效的更窄日证，就只复查此条。`.05360`（09-05～09-09）和 `.10546`（09-09～09-16）仍缺可定位 exact v1 首公开的原榜/原文闭界，见 [09-08](../../09/08/README.md#5-缺口与下一步)、[09-14](../../09/14/README.md#5-缺口与下一步)；跨周早稿未移。其他未缩界的日级材料按[各日保留](./_sources/DAILY_REUSE.md)逐项重开，原类无完整日期页不能由 CS 总榜补签。
- **具名版本／早期层。** `2509.08022v2` 已正式撤回，09-11 v1 的受影响结论仍需作者勘误；2026 v3 不回填。`2509.04457`、`2509.04479` 原 OpenReview 路线遇验证停止，需正常可读、明确发布的同核心 note 才会改变早版先后，当前已证的 arXiv 范围不变。HICRA 原 09-09 项目说明与固定 09-10 页其中的 VLM 结果成立，exact v2 的精确原公告日仍缺，09-19 BJT 捕获只为存在上界。`.08829` 学术平台原响应 403 仅保早线索。对 WinT3R 只保早代码/模型与本周可读实验的不同角色，同期项目完整早正文比较需要固定历史截面。
- **机构和工程。** 日级保留来自 [09-09](../../09/09/README.md#5-缺口与下一步)、[09-10](../../09/10/README.md#5-缺口与下一步)、[09-11](../../09/11/README.md#5-缺口与下一步)、[09-12](../../09/12/README.md#5-缺口与下一步)、[09-13](../../09/13/README.md#5-缺口与下一步)、[09-14](../../09/14/README.md#5-缺口与下一步) 的具名技术历史空段、正证所缺版本及中心争议。Google Publications、FAIR 历史、Z.ai、小米旧段、MiniMax Music 1.5 等按原记录仅可由当期资料改变；不以新闻卡代技术发布。Ai2 Papers、Physical Intelligence、Reflection、EverMind 需目标窗正常可读官方资料，停点见[机构表](./_sources/WEEKLY_ORG.md)。Thinking Machines 首发未同时分发的 FlexAttention 修改只有固定早工件才可核历史实现，已支持的归约解释和作者台架不变。
- **用户停止项。** 腾讯混元沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，旧卷 .05209 同一材料不打开、不展开。Google 指定 OpenReview 材料沿原日同身份 Stop。

窗外接续。World Labs 09-16、Sakana 09-16 北京／09-17 日本日期、KServe 09-15 rc0 各按 W38 重新校验。vLLM 0.10.2 首个 PyPI 文件 09-14 BJT 是既有周内 GA 的另一渠道；不再为同一功能计分。09-14 或以后独立新增修订仅按其真实公开日路由。

## 6. 复核

复核者：`/root`，独立于正文与两处 Books 改动作者 `/root/week_acceptance`。
结论：通过

核对七份实际日窗与原结果、48 源的分页/停止位置、39 个增量家族的日期、采用依据、未决限制和 Books 处置。检查 09-08 的官方 New、随后三日的公告及 v1/v2 同一性，把晚来的可见工件与已验日证分开。核 HICRA、WinT3R、LALM、撤回 .08022 以及 TensorRT-LLM 的防御性身份隔离，不跨版本沿用或声称执行安全。分层抽检普通、范围/安全及早稿排除，具名日期恢复和采用条件见 §5。对 09-08 三项原始方法/结果及 04500 排除独立读取，对应已保存正文。PyTorch 三篇按原发布时间转换北京时间，保原工件成本、局部实验和消费者隔离。

Ch46 固定逻辑块归约与 Ch14 CASTLE 条件匹配分别通过非作者 PRE 和实际 POST。读回原文、仅各一段的真实 diff、邻接论点及运行前索引。V3、39 对候选证据、133 个相对链接与锚点、42 个时间窗口单元测试及工作区/索引差异检查通过。
