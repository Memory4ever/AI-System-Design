# Weekly Research — 2025-W24

**规范：** V3
**窗口：** 2025-06-08 ～ 2025-06-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:41:21+08:00

## 1. 结论

七份已验收 Daily 覆盖 06-08～14，沿用各自原始来源、证据和 Books 判断。周级新增中，Cartridges 让教师把完整语料的使用能力蒸馏到共享的训练态 KV。Self Forcing 的视频对照显示，训练时消费自身产生的历史是一项独立于推理步数的选择。DeepSpeed v0.17.1 的 ZeRO 1/2 把 BF16 溢出检测变成可配置的更新门，已写入 Ch41。旧稿请求的 Institutional Books 正文现已取回，可把近重判定和数据保留策略分开审阅。

本次处理 42 个新材料家族，深入审阅 24 项、标准审阅 18 项。Books 整合 1 项，已有覆盖 33 项，仅报告 8 项。七份 Daily 已采用的材料未重复计数。[旧稿原件](./_sources/LEGACY_2040758.txt)保留原窗口和证据，现行判断按精确来源。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-09, 06-13 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-08, 06-09, 06-10, 06-11, 06-12, 06-13, 06-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-08, 06-09, 06-10, 06-12, 06-13, 06-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-09, 06-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 06-09, 06-10, 06-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | 七份 Daily 主题切片加 [旧稿具名及 W23 交接](./_sources/PAPER_DELTA.md)，本次复算十批 DOI/对应 v1 并定点检索历史快照。 | 受阻 | 06-11～13 原 Daily 的历史目录缺段仍有外部保留；具名差额处理和停止位置见 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 06-04 Mistral Code（W23）→ 06-10 [Magistral](https://mistral.ai/news/magistral) → 06-11 [Compute](https://mistral.ai/news/mistral-compute) → 07-03 AI for Citizens。再核 06-13 精确作者技术稿。 | 已检查 | 06-11 Compute 为集群/合作公告，披露设备和市场部署，未披露新训练/推理机制或对照。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 无可定日分页。实际 [Research 第 73～81 条](https://allenai.org/research?o=72) 的 06-03 临界 batch→06-13 ACE→06-24 相邻跨本窗；06-13 ACE 是气候建模应用，按范围关闭。 | 受阻 | 需要同期技术论文目录或具日原件；新闻切片仍有效。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 和 [Blog](https://bfl.ai/blog) 定点比较 05-29 Kontext 与 06-26 Kontext dev 卡。 | 已检查 | 限首方可见切片。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 本窗普通请求返回 429，按实际停点；[05-28 作者研究](https://www.pi.website/blog/knowledge_insulation)沿既有已核日期。 | 受阻 | 需可读原 Blog 的六月切片或具名具日公开原文。 |
| SRC-WORLD-LABS | [Research](https://www.worldlabs.ai/blog) 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds，访谈 2024-09-20 → 2025-10-28。 | 已检查 | 研究和访谈分别按已核公开日期段。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全三条，2024-09-04 → 2025-07-03 两条跨窗。 | 已检查 | 未出现当窗技术命中。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) Load More 末项 08-09；[News](https://reflection.ai/news) 当前首屏对应 2026 日期。 | 受阻 | 缺到本窗的历史目录或具名具日作者原件。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 首个公开机构发布 2026-03-10。 | 不适用 | 不纳入创立前成员独立研究。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 末项 09-10，[News](https://thinkingmachines.ai/news/) 末项 10-01。 | 受阻 | 两段均晚于本窗，历史条目没有可核目录。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 05-20 PCCL → 06-23 SYNTHETIC-2 相邻卡跨窗。 | 已检查 | 限可见技术目录和实际归档。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 的 05-30 DGM→06-09 EDINET-Bench→06-10 地区银行 MOU→06-12 [Text-to-LoRA](https://sakana.ai/text-to-lora/)→06-17 ALE-Bench。 | 已检查 | EDINET 限日本上市公司监管文件，MOU 无技术披露；Text-to-LoRA 对照原稿和精确工件。 |
| SRC-RECURSIVE | [官网](https://recursive.com/)与 [Updates](https://recursive.com/updates)，机构公开 2026-05-13～14，公开研究始于 2026-06。 | 不适用 | 目标周早于机构成立公开节点。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 最早 2026-05-12，[Updates](https://www.mindlab.im/updates) 最早 2025-12-01。 | 不适用 | 目标周早于已核公开入口与机构介绍。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 至 2026-06-10；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 当前无条目，[MagiAttention Releases 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 05-28 v1.0.2 → 07-30 v1.0.3 跨窗。 | 已检查 | 仅覆盖列明的官方入口。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 当前日期末项 09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 末项 2026-06-06。 | 受阻 | 两个目录均晚于本窗。 |
| SRC-METR | 重读 [Research](https://metr.org/research/) 06-05 Reward Hacking→06-27；[Updates](https://metr.org/blog/) 06-27 到 03-15；沿 Notes 末项 08-22 的实际停止。 | 已检查 | 限可见技术切片，06-05 W23 处理。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，[v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 条，[core_v0.12.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.1) 05-23 → [core_v0.13.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc0) 06-28。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.12.1 05-23 → 0.13.0rc0 06-28。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.17.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.0) 06-03 → [v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1) 06-10 → [v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) 07-08。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.0 06-03 → 0.17.1 06-10 → 0.17.2 07-08。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.4.0](https://github.com/verl-project/verl/releases/tag/v0.4.0) 06-07 → [v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) 06-27。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.3.0.post1 04-03 → 0.4.0 06-09 → 0.4.1 06-27。 | 已检查 | GitHub W23，本窗 PyPI wheel 对应同 v0.4.0。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条，[v0.9.0.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.0.1) 05-31 → [v0.9.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1) 06-11 → [v0.9.1rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1rc1) 06-10 → [v0.9.2rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc1) 07-04。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.9.0.1 05-31 → 0.9.1 06-11 → 0.9.2 07-08。 | 已检查 | RC、GitHub GA 与 wheel 分别按原字段；精确资产与当前 release tag 同属 06-11。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条、[第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，[v0.4.6](https://github.com/sgl-project/sglang/releases/tag/v0.4.6) 04-28 → [v0.4.7](https://github.com/sgl-project/sglang/releases/tag/v0.4.7) 06-12 → [v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) 06-25。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.6.post5 05-24 → 0.4.7 06-10 → 0.4.7.post1 06-17。 | 已检查 | 06-10 首个分发文件，06-12 正式公告；核 post5 的真实增量。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条，[v0.2.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6.post1) 06-07 → [v0.2.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7) 07-01。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.6 06-07 → 0.2.7 07-01。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.3 06-04 → 2.27.5 06-26。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-HF-TRANSFORMERS | [第 8 页](https://github.com/huggingface/transformers/releases?page=8) 10 条，[v4.52.4-ColQwen2-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-ColQwen2-preview) 06-02 → [v4.52.4-VJEPA-2-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-VJEPA-2-preview) 06-11 → [v4.52.4-Kyutai-STT-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-Kyutai-STT-preview) 06-25。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.52.4 05-30 → 4.53.0 06-27。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条、[第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条、[第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，[ray-2.46.0](https://github.com/ray-project/ray/releases/tag/ray-2.46.0) 05-08 → [ray-2.47.0](https://github.com/ray-project/ray/releases/tag/ray-2.47.0) 06-13 → [ray-2.47.1](https://github.com/ray-project/ray/releases/tag/ray-2.47.1) 06-19。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.46.0 05-08 → 2.47.0 06-12 → 2.47.1 06-18。 | 已检查 | 06-08 源码压缩包字段是 tag 生成，GA 说明与 wheel 分别保留。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-03-26](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26) 03-26 → [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-TENSORRT-LLM | [第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 条，[v0.21.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc0) 06-04 → [v0.21.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc1) 06-11 → [v0.21.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc2) 06-18。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 0.21.0rc0 06-04 → 0.21.0rc1 06-11 → 0.21.0rc2 06-18。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0) 06-06 → [v0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1) 07-02。 | 已检查 | 实际范围是版本列表和明确的发布事件。 |
| SRC-OPENREVIEW | 只复用 06-11 至 06-14 Daily 对 Diffuse Everything、D2O、AWP 的具名采集与停止。Google FDruZlKWUb 保持已登记的停止。 | 受阻 | 已有论文与证据沿原审，具体缺期次和日期见各日。 |
| 表外：[Apple](https://developer.apple.com/documentation/FoundationModels) | [WWDC25 286](https://developer.apple.com/videos/play/wwdc2025/286/)实作与当期北京日程，核结构化输出和 app 所有工具。 | 已检查 | 限带日期的具名事件，和旧 Illusion of Thinking 分开。 |
| 表外：[NVIDIA AI Blueprint](https://developer.nvidia.com/blog/chat-with-your-enterprise-data-through-open-source-ai-q-nvidia-blueprint/) | [AI-Q、Data Flywheel 和 NIM 安全](./_sources/WEEKLY_PROJECTS.md#表外按需项目)的 06-11 原始参考实现或部署说明；另核 RTX SDK 06-12、Holoscan 2.0 的历史版本及 Cosmos 06-11 原件。 | 已检查 | 核所列功能和边界，关闭无单独新增设计的具名材料。 |
| 表外：[AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/) | 定点核旧稿 Qwen 导入和 Adobe RAG 个案。见 [表外项目](./_sources/WEEKLY_PROJECTS.md#表外按需项目)。 | 已检查 | 仅具名产品及客户流程。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [World Models from Dynamics Models](https://arxiv.org/html/2506.06006v1) | 2025-06-09 | 视觉语言模型输出动作关系仍可在输入侧失效，用动态轨迹与视觉重要性重加权分查；2+2+2=6 | 标准完成 | 仅报告：离线模型预测不代替交互物理轨迹 |
| [Text-to-LoRA](https://arxiv.org/html/2506.06105v1) | 2025-06-09 | 从任务描述生成冻结基座的 LoRA，并比较重构权重与直接监督训练；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-LORA [Ch30 · 生成适配器](../../../../books/part-04-training-system/30-lora.md#从学习适配器到生成适配器只有低维且可复用时才成立) |
| [Cartridges](https://arxiv.org/html/2506.06266v1) | 2025-06-09 | 训练少量可插入的 KV 对象，由全语料条件 teacher 蒸馏，而非只截取原生缓存；2+2+3=7 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45 · 状态身份](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围) |
| [Apple Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/286/) | 2025-06-10 | 将设备本地模型、结构化输出和受应用控制的工具调用分别交付；2+2+1=5 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78 · Tool Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-contract) |
| [DeepSpeed v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1) | 2025-06-10 | 把 BF16 非有限梯度检测从 dtype 默认推导变成有条件的 runtime 状态策略；2+2+2=6 | 深入完成 | 整合：TRAIN-DEEPSPEED [Ch41 · Mixed Precision](../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略) |
| [Saffron-1](https://arxiv.org/html/2506.06444v1) | 2025-06-10 | 固定防护计算预算时，更多树搜索可比简单抽样差，说明安全评价的有效预算不同于解题；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72 · 执行前防护](../../../../books/part-06-ai-infrastructure/72-security.md#pre-execution-guardrail检测-off-task-不能等到副作用发生后) |
| [ConfQA](https://arxiv.org/html/2506.07309v1) | 2025-06-10 | 将答得对与在知识不足时拒答作为可分的训练和评价目标；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Thinking vs. Doing](https://arxiv.org/html/2506.07976v1) | 2025-06-10 | 在同序列总 token 下分开增加环境交互与单步思考，并观察反复自查反退；2+2+3=7 | 深入完成 | 已有覆盖：AGENT-REFLECTION [Ch80 · 继续反思的净值](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) |
| [POET](https://arxiv.org/html/2506.08001v1) | 2025-06-10 | 用正交重参数更新训练权重，在所选谱初始化下比较数据效率与计算代价；2+2+2=6 | 标准完成 | 仅报告：固定谱/局部模型结果不足更换既有优化设计 |
| [Self Forcing](https://arxiv.org/html/2506.08009v1) | 2025-06-10 | 训练时让自回归生成器读自产历史，并测同 Wan 初始化下 exposure bias 相对 teacher forcing 的差；3+2+2=7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 少步生成与历史](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [SafeFlow](https://arxiv.org/html/2506.07564v1) | 2025-06-10 | 将工作进程的可见权限与跨工作区事务提交分开验收，隔离多任务冲突；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72 · 执行前防护](../../../../books/part-06-ai-infrastructure/72-security.md#pre-execution-guardrail检测-off-task-不能等到副作用发生后) |
| [Uncertainty-o](https://arxiv.org/html/2506.07575v1) | 2025-06-10 | 在多模态输入与答案语义粒度分开估计间隔，检查不访问 logits 时仍可观测的失配；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 评分与阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Form-independent Unlearning](https://arxiv.org/html/2506.07795v1) | 2025-06-10 | 训练格式上内容抑制可被换格式推翻，分别显示跨格式、未见 token 与保留能力；2+2+3=7 | 深入完成 | 仅报告：输出改写证据不能证明模型已遗忘或数据已清除 |
| [vLLM v0.9.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1) | 2025-06-11 | 混合 attention 的缓存按组分配，并把跨层共享、在位权重加载分别约束；2+2+2=6 | 深入完成 | 已有覆盖：INFER-VLLM [Ch50 · KV 分层数据面](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面) |
| [TensorRT-LLM v0.21.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc1) | 2025-06-11 | MLA handoff 的已复用前缀改变需要搬运的状态，PyTorch sampler 另改变生成 logits 输出接口；2+2+1=5 | 深入完成 | 仅报告：按候选发布约束采用所列后端与路径 |
| [Institutional Books 1.0](https://arxiv.org/pdf/2506.08300v1) | 2025-06-11 | 将 OCR 近重标记、卷册权利及选择策略留给不同数据消费者；2+2+3=7 | 深入完成 | 已有覆盖：TRAIN-DATA [Ch27 · 去重](../../../../books/part-04-training-system/27-data.md#去重为什么改变梯度而不只是节省磁盘) |
| [Text-to-Music AR vs Flow Matching](https://arxiv.org/html/2506.08570v1) | 2025-06-11 | 固定音乐条件比较两种生成范式，并分开时间控制与听感收益；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 多模态生成](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Dense Retrievers Can Fail on Simple Queries](https://arxiv.org/html/2506.08592v1) | 2025-06-11 | 细粒度条件在稠密 embedding 召回中能被语义整体性掩盖，按条件组合分类评价；2+2+2=6 | 深入完成 | 已有覆盖：AGENT-RAG [Ch76 · 检索证据](../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context) |
| [iFAM](https://arxiv.org/html/2506.08915v1) | 2025-06-11 | 在输入上限制分类路径能消费的视觉区域，核验预测证据与事后热力图的区别；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 视觉状态](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [Autoregressive Semantic Visual Reconstruction](https://arxiv.org/html/2506.09040v1) | 2025-06-11 | 将预测目标换成语义视觉表示，再分别比较下游理解与像素式重建；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 · 表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [SGLang v0.4.7](https://github.com/sgl-project/sglang/releases/tag/v0.4.7) | 2025-06-12 | 将早期 PD 分离及大 EP 支持落实为同时列明的 Qwen3/GPU 兼容路径；2+2+1=5 | 深入完成 | 仅报告：版本和真实支持范围，旧机制仍按原说明 |
| [Lawsen 对 Illusion of Thinking 的评论](https://arxiv.org/html/2506.09250v1) | 2025-06-12 | 指出 puzzle 要求中的输出预算与实际推理前提可混淆结论，并给重审边界；3+2+2=7 | 深入完成 | 仅报告：修正原结论能推出的范围，不建立替代的通用能力结论 |
| [UTBoost](https://arxiv.org/html/2506.09289v1) | 2025-06-12 | 用生成且定向验证后的增量回归测试揭示固定 SWE-bench oracle 的假阳性；2+2+3=7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 验证分层](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证) |
| [MLA for Small Language Models](https://arxiv.org/html/2506.09342v1) | 2025-06-12 | 小模型 latent 压缩过深时表现可突变，不能沿大型模型质量趋势线性缩减；2+2+3=7 | 深入完成 | 已有覆盖：MODEL-MULTI-HEAD-ATTENTION [Ch15 · 压缩状态](../../../../books/part-02-model/15-multi-head-attention.md#从共享-kv-到可执行的压缩状态) |
| [Query-Level Uncertainty](https://arxiv.org/html/2506.09669v1) | 2025-06-12 | 在采样回答前分离 query 难度与回答条件不确定性；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Unstructured Knowledge Editing](https://arxiv.org/html/2506.09672v1) | 2025-06-12 | 把编辑目标由事实三元组扩展到非结构化材料，并从 locality 明确跨样本副作用；2+2+2=6 | 标准完成 | 仅报告：受限语料、目标和调参不能支撑统一编辑方案 |
| [MVP Shortcut-aware Video-QA](https://arxiv.org/html/2506.09987v1) | 2025-06-12 | 最小视频对与问题、视频遮蔽控制联合消除发生在单个输入分量的捷径；2+2+3=7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 视觉状态](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [Ming-Omni](https://arxiv.org/html/2506.09344v1) | 2025-06-12 | 将同骨干融合的多模态路由与图像、语音的输出解码分开，可拆评路由和端侧接口；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 · 表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [IntPhys 2](https://arxiv.org/html/2506.09849v1) | 2025-06-12 | 单独构造四类物理原则的最小可行／不可行视频对，跨理解与预测模型比较；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 视觉状态](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [Chain-of-Action](https://arxiv.org/html/2506.09990v1) | 2025-06-12 | 从任务终点逆向组织远到近的子轨迹，比较即刻动作与完整计划约束；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26 · Hierarchical Generative Planner](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#hierarchical-generative-planner-要把-subgoal-与低层轨迹分权) |
| [CausalVQA](https://arxiv.org/pdf/2506.09943v1) | 2025-06-12 | 真实视频问题的反事实、假设、预期、计划及描述分开，针对 distractor 和证据遮蔽重测；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 视觉状态](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [TensorRT for RTX SDK](https://developer.nvidia.com/blog/run-high-performance-ai-applications-with-nvidia-tensorrt-for-rtx/) | 2025-06-12 | 首次 SDK 交付显式分开可移植的 AOT engine、运行时形状特化及首批 fallback；2+2+2=6 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 · State 与 Kernel 选择](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [Ray 2.47.0](https://github.com/ray-project/ray/releases/tag/ray-2.47.0) | 2025-06-13 | 将可插拔 replica 排序与 P/D 首版执行分开，并公开连接器依赖和适用条件；2+2+2=6 | 深入完成 | 已有覆盖：INFER-SCHEDULING [Ch56 · 调度](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Discrete Audio Tokens](https://arxiv.org/html/2506.10274v1) | 2025-06-13 | 对 speech、music、音频多任务实证区分码率、重建与下游，补充只按 codec 排名的视角；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 · 表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [OPT-BENCH](https://arxiv.org/html/2506.10764v1) | 2025-06-13 | 以固定外部 validator 跟踪较长迭代，比较继续运行是否增益及无效提交；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-REFLECTION [Ch80 · 继续反思的净值](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) |
| [VRBench](https://arxiv.org/html/2506.10857v1) | 2025-06-13 | 长视频同时做结果问答和步骤定位，区分得到答案和对对时证据；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 分阶段证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [The Diffusion Duality](https://arxiv.org/html/2506.10892v1) | 2025-06-13 | 把均匀离散扩散与高斯中间过程接通，使少步一致性训练可以复用并约束极限；2+2+3=7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 离散采样时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟) |
| [Magistral 技术稿](https://arxiv.org/html/2506.10910v1) | 2025-06-13 | 将 no-reference RL 的优势比例、长度归一化与稀疏奖励偏差放在同一实验中；2+2+3=7 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33 · 优势与尺度](../../../../books/part-04-training-system/33-grpo.md#relative-advantage-还要保留数值尺度与平移身份) |
| [NoLoCo](https://arxiv.org/html/2506.10911v1) | 2025-06-13 | 用局部配对平均替代全局同步，并考察流水线随机路由对一致性的作用；2+2+3=7 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36 · 联邦协作](../../../../books/part-04-training-system/36-distributed-training.md#联邦协作先定义共同对象再定义-merge) |
| [Domain2Vec](https://arxiv.org/html/2506.10952v1) | 2025-06-13 | 从数据域向量及元域调混合比例，先验证相对排名再验证真实 loss；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-DATA [Ch27 · 配比对照](../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测) |
| [Learning from Language Feedback](https://arxiv.org/html/2506.10341v1) | 2025-06-13 | 用可筛减环境假设的信息量比较语言反馈与奖励反馈的探索成本；2+2+3=7 | 深入完成 | 仅报告：理论承载明确但不能泛化到任意人类语言反馈 |
| [Reward Models for Code Verification](https://arxiv.org/html/2506.10056v1) | 2025-06-13 | 先用小测试集淘汰明显失败，再让奖励模型排名，观测代码排名成本与失误的具体转移；2+2+3=7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 可执行测试](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证) |

## 4. 证据与知识整合

### [World Models from Dynamics Models](https://arxiv.org/html/2506.06006v1)

§§3–4 Figs1–3 以可得到的模拟轨迹训练两条方案，数据增强和视觉 token 权重独立做对照。UCF-101 等的动态信息、GPT 评分和空间注意力是侧证。输入重加权可以改变被模型使用的信息，现有配方不能证明动力学真实、开放环境外推或可部署性。

### [Text-to-LoRA](https://arxiv.org/html/2506.06105v1)

§3 Fig2 以描述 embedding 条件化 hypernetwork，分别重构已有权重和通过下游 loss 学生成。§4 Table1 核 9 已知任务，§6／附录 Table6 比较约 10 小时的方案和零样本，Arrow Routing 不同训练任务只宜间接比较。06-12 作者 demo 是同方法的实作；不把更短 prompt 当作已验多租户 adapter 交付，Ch30 已覆盖按条件生成及适配 gate。

### [Cartridges](https://arxiv.org/html/2506.06266v1)

§4.2 对完整 corpus 的预测做 context distillation；§5／Appendix A 对照 full ICL、truncation、summarization 及可训练 LoRA。在指定语料/会话下比较同模型质量与按 request 保存的 KV，但离线自学和训练成本要算，不能当逐位等价。Ch45 保存实际 producer、生成/重放身份与容量口径，已经支持此类生成的缓存身份分开。

### [Apple Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/286/)

[Apple 06-09 当地新闻稿](https://www.apple.com/newsroom/2025/06/apple-intelligence-gets-even-more-powerful-with-new-capabilities-across-apple-devices/)与[官方北京日程](https://www.apple.com.cn/newsroom/2025/05/apples-worldwide-developers-conference-kicks-off-june-9/)交叉。采用 WWDC 主题活动北京 06-10，视频页本地标 06-09。WWDC 286 transcript Guided Generation、Tool Calling 以 Swift schema 固定解码结构，应用实现工具与权限。demo 证明可声明接口和可用 profiler，结构合法不保证值/行为正确，硬件和 OS 条件只按开发者发布。

### [DeepSpeed v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1)

[#6976](https://github.com/deepspeedai/DeepSpeed/pull/6976) 及 v0.17.1 生效路径分别检查 BF16 配置、ZeRO optimizer 传参和溢出检测/跳过。生产配置须核所用 dtype、optimizer 及 stage，有限测试不保证训练收敛。标签中的 BF16 配置默认 False，Stage 1/2 独立归约、统一跳步，Stage 3 仍为 FP16 门。Ch41 已写入该条件、失效和回退；写前及写后独立复核通过。

### [Saffron-1](https://arxiv.org/html/2506.06444v1)

§3 Fig2/Table1 的对照先固定比较口径，§5 Table2 固定生成到 32 token 的计算预算，安全指标由所列数据和评价器定义。只保留防护评估中搜索并非单调改善的反例，既不以单一评价器认证上线安全，也不向其他模型推测阈值。Ch72 已要求安全判定与效用、资源、真实副作用分账。

### [ConfQA](https://arxiv.org/html/2506.07309v1)

§3–6 Fig1 及按知识范围划分的结果说明拒答增长会影响 coverage，不能仅比较生成错误占原数据的比例。数据与知识划分、模型及阈值都要报告，改进受所用对象与 factuality 判据限制，不能证明自报 confidence 等于校准。Ch66 已把概率、阈值放行和覆盖拆开。

### [Thinking vs. Doing](https://arxiv.org/html/2506.07976v1)

§4.1–4.2 Figs1–2 用 WebArena 变更交互次数和每步预算，逐步成本未必等真实端到端；反复检查会把正确答案改坏，Map 是原作者明确的反例。§5 训练后的长轨迹收益依任务而变。Ch80 已要求反思依赖新增可验证信息及明确停止界，不能推更多工具调用普遍更好。

### [POET](https://arxiv.org/html/2506.08001v1)

§3–5 Figs1–3 和 Table2 比较冻结谱的正交更新及 full/block 两种实现。C4 上 Llama 60M–1.3B 与 AdamW/GaLore 的模型／seen-token 比较，Figs7–8 测更长训练和局部配方。矩阵运算、尺寸、泛化均未全配平，不能将较少 trainable 参数写成显存/墙钟同比降低。

### [Self Forcing](https://arxiv.org/html/2506.08009v1)

§3 Fig2 用 rollout 自产历史，再让 distribution matching 在生成路径训练；§4 Tables1–2 比较同 Wan-1.3B initialization 分支（训练截断梯度与推理滚动 cache 分别计）和所列 VBench，DMD/SiD/GAN 均有对照。推断实验限定作者视频模型、分辨率、单机设置，FPS 不能替 tail latency、长期可控性和实际外部物理验证。Ch24 已解释生成历史污染与训练时间状态分布。

### [SafeFlow](https://arxiv.org/html/2506.07564v1)

§§3.1–3.3、Fig1 按来源与上下文决定可见状态，并对写入、恢复、冲突设独立边界；§5 的 SafeFlowBench 并发及权限回归只覆盖所用模拟/受控接口。远端已经提交的不可逆副作用及外部权限不能随本地回滚消失。只采用最小权限与安全发布的组织方式。

### [Uncertainty-o](https://arxiv.org/html/2506.07575v1)

§2 Figs1–3 用文本与视觉扰动、回答语义分组估计不确定性。§3 的跨模型、任务与消融支持诊断输出多样性，但扰动改变了输入分布，语义聚类也有误差，不能把 score 当校准概率或原请求风险量。

### [Form-independent Unlearning](https://arxiv.org/html/2506.07795v1)

§III Fig2 把 QA、填空、选择题的忘却分别测，匹配训练格式的收益无法稳定外推。§§IV–VI 另测 rank-one 编辑和 retain，受模型、资料和模板限制。将“忘却”限定为指定协议输出，不能从报告的定向编辑证明已经删除、抵御未知恢复或满足法律条件。

### [vLLM v0.9.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1)

RC 06-10 与精确 GA asset 06-11 分开。[#17996](https://github.com/vllm-project/vllm/pull/17996)处理 hybrid KV 的不同组，[#18212](https://github.com/vllm-project/vllm/pull/18212)给跨层共享例，[#18745](https://github.com/vllm-project/vllm/pull/18745)验证在既有模型内加载真实权重。后一测试并非并发请求服务一致性。组的页面约束、加载版本及共享资格须独立验，不能据 release 估生产内存。

### [TensorRT-LLM v0.21.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc1)

[#4749](https://github.com/NVIDIA/TensorRT-LLM/pull/4749) selective transfer 面向 MLA formatter 共享前缀，已完整缓存和新片段的 copy 路径不同；[#4819](https://github.com/NVIDIA/TensorRT-LLM/pull/4819)是 TRTLLMSampler 生成 logits 支持，不能将两条合成一项通用加速主张。RC 代码和测试限定支持范围，不替代跨版本/模型验证。

### [Institutional Books 1.0](https://arxiv.org/pdf/2506.08300v1)

精确 v1 完整 PDF 已恢复。§4.6 在手审 100 组的末轮记录 97% 指标，73,797 卷存在近重候选，估算 41,366 可能重复但发布只附 barcodes。§§4.7、5 分列 OCR 与卷级权利标记，无法证明全集无漏判、均可自由使用或模型收益。Ch27 将检测组、保留策略、许可 lineage 分成独立职责。

### [Text-to-Music AR vs Flow Matching](https://arxiv.org/html/2506.08570v1)

§4–5 Tables1–3 切 latent frame rate、EnCodec/VAE 和时间对齐，指定设置下 AR 的 chord/melody 控制优，beat 例不一。音质和可控性没有统一胜者；不同 representation 的测量不能直接归为 AR/flow 本体。现有 Ch24 先判断表示、时钟和信号，再做生成路径的选择。

### [Dense Retrievers Can Fail on Simple Queries](https://arxiv.org/html/2506.08592v1)

§§3–4 Tables1–3 比较 CapRetrieval 单实体/组合属性及模型规模差异。nDCG 回归暴露单整体向量对细条件的误差，不能归因 embedding 维度本身或所有 RAG 场景。Ch76 已要求检查所需证据，而非把相关候选整体相似作为授权。

### [iFAM](https://arxiv.org/html/2506.08915v1)

§3 Fig2 先选视觉区域，再从受约束图像输入分类，验证只留该信息时可得到什么；§4–5 比较 fidelity 和任务表现。选区头仍可读取全输入，通道受限并不证明所有原解释忠实。Ch66 已区分输入屏蔽、消费者权限和归因命题。

### [Autoregressive Semantic Visual Reconstruction](https://arxiv.org/html/2506.09040v1)

§4 Fig2 让 decoder 辅助预测语义表示，§5 比较 appearance vs semantic、AR vs noise-denoise 和多任务表现。仍随基座、目标 teacher 及训练组合变化，不能把结果扩成视觉 token 学到真实因果或所有生成质量更好。Ch23 已区分表示与下游可恢复性。

### [SGLang v0.4.7](https://github.com/sgl-project/sglang/releases/tag/v0.4.7)

06-10 wheel 与 06-12 release 是两事件。[旧说明](https://lmsys.org/blog/2025-05-05-large-scale-ep/)已经披露 PD/EP 原理，按 post5→0.4.7 精确变更核 Qwen3、通信及需额外配置的硬件路径。公告 TPS 比较缺同负载条件，不推 fleet 性能或所有已有组合。历史增量为可采用的交付，否则仍按 W19/W20 已核机制。

### [Lawsen 对 Illusion of Thinking 的评论](https://arxiv.org/html/2506.09250v1)

原 [Apple 研究](https://machinelearning.apple.com/research/illusion-of-thinking)已在 06-09 日报定点跨窗。本评论 v1 的 Table1 和 puzzle 几点论证指出输出体量、设定可解性与复杂度不是一个变量。短评和手工协议构成反证线索，未提供配平且可复现的模型全量比较，不能证明原现象全由长度或替代协议消除。

### [UTBoost](https://arxiv.org/html/2506.09289v1)

§3 Figs1–2 将增量测试与既有测试独立验证；§4 把相同 agent 输出置于扩充判据后再计正确率。能够证原通过具有 coverage 偏差，不证明生成测试已完整表达需求、可代人审或能检测所有实现问题。Ch66 已将测试要求、实际执行和缺陷判决分层。

### [MLA for Small Language Models](https://arxiv.org/html/2506.09342v1)

§3 Tables1–2 对所列小型 decoder 方案的参数、潜维度和质量作对照，§4–5 明示性能及范围。已有条件内的塌陷值不能作通用 head/latent 比阈值；压缩模型的 KV byte 用量与良好部署吞吐有独立验证。Ch15 已把共享与 latent 压缩绑定模型工作点。

### [Query-Level Uncertainty](https://arxiv.org/html/2506.09669v1)

§§2–5 Fig1、Fig2、Table1 按 query 和模型分离 AUC/内部读数。该观测仅说明选择性预测的额外信号，不能推概率已校准、跨代理可靠或无偏。Ch66 已给产生分数的阶段、阈值与 coverage 分责。

### [Unstructured Knowledge Editing](https://arxiv.org/html/2506.09672v1)

§§3–5 Fig1–2、Tables1–2 使用结构/非结构 query 和 locality 负样本分别比较 fine-tune 类方法，显式记录被修改知识之外的扰动。输入长度、数据构造和模型大小改变，不能以成功保留了全部无关知识或成立删除权利。

### [MVP Shortcut-aware Video-QA](https://arxiv.org/html/2506.09987v1)

§§3–5 Fig1–2 和 Appendix Table1 按最小视频对双项一致计分，旧 benchmark 默认分别遮蔽问题或视频衡量捷径。受限素材/答案标签与人评说明需检验信息差，不证明所有因果理解。FAIR 早期卡的无日级原件初次公布状态不由日历元数据推定。

### [Ming-Omni](https://arxiv.org/html/2506.09344v1)

原精确 §2 构造专用编码器、共享 MoE 和模态路由，生成端再接不同解码路径。评价表中的感知/语音/生成不可相互代证，也不能从组合训练唯一归因到 modality-specific router；推理速度及下游应用保留实验设置。Ch23 已覆盖接口复制、模态和表示所有权。

### [IntPhys 2](https://arxiv.org/html/2506.09849v1)

§§2–4 Fig1、Table1 同一场景配可行／不可行的对象连续性/永久性等扰动，VLM 和预测式模型用不同接口评价。标注一致与受控生成不证明模型掌握真实物理，更不能与真实世界 CausalVQA 得分合并。保留 paired 诊断和分布。

### [Chain-of-Action](https://arxiv.org/html/2506.09990v1)

§5 Table1、Fig3 对比 RLBench 的 ACT/DP，训练每任务 100 示范，主要 var0，另有有限真机证据。预测完整路径靠共享约束，控制器仍需按可执行性和环境变化验收。空间外推及视觉误差不能由生成轨迹图消除。

### [CausalVQA](https://arxiv.org/pdf/2506.09943v1)

官方 HTML 只回 Introduction，精确 v1 PDF 回收 §§2–5，Tables1/3/5及遮蔽结果覆盖 1,786 条，区分问题分类、干扰选项和真视频信息。视频条件变化不能等同真实介入；现有设计只核所列场景，和 IntPhys 2 的同场景最小物理对照、MVP 的 shortcut 控制各有范围。

### [TensorRT for RTX SDK](https://developer.nvidia.com/blog/run-high-performance-ai-applications-with-nvidia-tensorrt-for-rtx/)

[05-19 Microsoft Build 技术预告](https://developer.nvidia.com/blog/nvidia-tensorrt-for-rtx-introduces-an-optimized-inference-ai-library-on-windows/)已披露 RTX JIT，本窗按可下载 SDK 交付与接口范围采用。原 Key features 的 Fig1–3 和 helloWorld 示例分开 AOT 引擎、实际 RTX 卡/形状的本地 JIT、编译未完先走 fallback；runtime cache 可持久化，refit 可把权重与 engine 部分分开。部署验收需按首批和稳定路径分别看设备、精度、时延，厂商单工作负载无通用收益证据。

### [Ray 2.47.0](https://github.com/ray-project/ray/releases/tag/ray-2.47.0)

06-12 PyPI 与 06-13 发布页分别保留。[#53251](https://github.com/ray-project/ray/pull/53251)把 replica 排序放到自定义 routing；[#53092](https://github.com/ray-project/ray/pull/53092)核 P/D 部署与 NIXL 支持/版本检查。可改候选优先级不等任意执行权限，首版传输和 mocks 不能认证 GPU 故障恢复或生产 SLO。

### [Discrete Audio Tokens](https://arxiv.org/html/2506.10274v1)

实证框架 Fig1 和 Table1 区分 tokenizer 结构、quantizer、训练目标，后续下游与恢复口径分账。具体 representation 未必支持同等模型预算，单公开模型比较受到预训练数据和解码器差异。已覆 Ch23 的接口职责与按真实消费者评估。

### [OPT-BENCH](https://arxiv.org/html/2506.10764v1)

§§2–3 Figs1–2、Table1 的 20 个 Kaggle/10 个 NP 任务通过外部 evaluator 衡量历史与多轮再解，长搜索并非单调改善，额外成本和 invalid code 同时存在。训练/评价条件限于作者 harness，外推生产复杂任务仍需独立证据。

### [VRBench](https://arxiv.org/html/2506.10857v1)

§3 Fig2 固定多步事件及时间标记，§4 分开最终答案和过程评分，再按变长图像/语言条件评模型。位置相近、关联性及步数标签仍受标注和反事实情况限制，不认作叙事或因果充分证明。

### [The Diffusion Duality](https://arxiv.org/html/2506.10892v1)

§§3–4 Fig1–2 区分两条 Markov 过程；代理温度有限时并非有效 NELBO，只对文中极限勾连。§5 Fig3 比较生成 PPL 和低 NFE，不能用 NFE 推端到端延迟或任意离散状态能训练。Ch24 已要求对齐参数化、状态和采样时钟。

### [Magistral 技术稿](https://arxiv.org/html/2506.10910v1)

06-10 产品公告与精确稿 06-13 分账。§2.1–2.2 使用组均值、minibatch 标准差、全体生成 token 归一化、clip-high 和零优势过滤，移除显式 reference KL。§§5–6 为原基座直接 RL 的 Medium 和先 SFT 的 Small 分开实验，部分代码奖励和 entropy bonus 非普遍有益。不能从榜单宣布逐项独立因果。Ch33 已把 advantage、reference、clipping 与稳定性分层。

### [NoLoCo](https://arxiv.org/html/2506.10911v1)

§3 Fig1 以交错 DP 组按邻居交换，选择性混合而非每步 all-reduce；§§4–5 Fig3 比较 DiLoCo/FSDP 配置，无 PP 的纯 DP 设置出现轻度收敛退化；另在 PP 内比较随机/固定路由时观测权重方差变化。理论消息模型与研究拓扑边界只支持特定效率分支，不证明任意 WAN、同步次数或容错。Ch36 已对 merge 权限、同步状态与选邻通信约束分层。

### [Domain2Vec](https://arxiv.org/html/2506.10952v1)

§3 Figs1–2 构造域向量/聚类，§4 Table2、Fig5 区分预测排序与有限 Pile-CC 的训练损失。与相同预算、相同架构比较应以作者的协议为准，估计误差和未覆盖领域仍需独立选择。Ch27 已把数据配比变更与真正消费、外部目标分开验证。

### [Learning from Language Feedback](https://arxiv.org/html/2506.10341v1)

§§2–3 定义环境文本假设、可区分反馈、Transfer Eluder Dimension 及可学习条件；§§4–5 则用 LLM 假设采样作近似。只有信息量和假设集满足论文约束时才可讨论样本优势，实际反馈会有噪声、缺覆盖与延迟，实装不是定理独立实证。

### [Reward Models for Code Verification](https://arxiv.org/html/2506.10056v1)

v1 §§2–4／Table1 同一 Qwen2.5-Coder-7B-Instruct 的 128 候选池、最高 1024 tokens、三次运行，分列 Best-of-64 与 programs/s。§4.3 Fig3 保持 reward model 不变，局部测试可先去掉其高排位错误，完整判据仍有高正确率。HumanEval 的 10 测试单独分数高于其后再接两个不同规模的 ORM，故该排序也会有反退。程序吞吐不等端到端延迟，参数/压测和未校验样本的放行仍独立。Ch66 已分层要求做实际可执行测试。

## 5. 缺口与下一步

以下是本窗终态保留项，已和采用范围隔离，不支持候选的正面证据、Books 或无遗漏断言。仅在取得下列对应原件或授权时定点重开。

- 按既有明确指示，混元与 Google OpenReview FDruZlKWUb 保持停止。本周没有执行源、镜像或其他路径的恢复。明确撤销停止后，只核定点原件。其他 OpenReview 线索按原 Daily 的具体识别记录恢复，Diffuse Everything 的 ICML 根稿、08210/08436 的早期会议可得时间、AWP 的具名论坛是精确重开入口。
- [Daily 状态表](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)列出 Anthropic 06-14、Google 06-09/13、Z.ai 除 06-11 外、Seed 06-14、Baidu 06-09/14、MiniMax 06-09/10/14 的目录限制。需要覆盖相应自然日的机构官方历史切片，或带可信日期的具名完整作者原件。Meta/Seed 的附件身份问题见 06-12 原报告，不能借当前附件名断言当时逐字一致。
- arXiv 的 06-11～13 日期段尚有继承的公告缺口。具名 [CUDA-LLM 09092](https://arxiv.org/abs/2506.09092v1)和 [TaskCraft 10055](https://arxiv.org/abs/2506.10055v1)的候选日期仍缺定日形态；[Infinity Instruct 11116](https://arxiv.org/abs/2506.11116v1)和 [JAFAR 11136](https://arxiv.org/abs/2506.11136v1)有跨周界。核过的 cs.CV、cs.CL、cs.LG、cs.SE 和 cs 综合快照实际停点见 [现场请求](./_sources/SOURCE_REQUESTS.json.gz)。Infinity 有 06-16 cs.AI cross-list 日批，不能单独代其主类首公告。索引不全和页面访问限制均不能充当定日证据。需要精确 v1 的当期发布条目或具日作者全文。
- [Ai2、Physical Intelligence、Reflection、Thinking Machines、EverMind](./_sources/WEEKLY_ORG.md) 按各官方日期段与实际限制收口。Ai2 无日级 Papers 各段，Physical Intelligence 返回 429 后停止。后几家现目录起点晚于本窗，只在历史页面或具日具名研究可得时恢复其具体范围。
- 历史正文的日期按可回查原件，不随现目录日期同步移动。本窗之前的 Apple Illusion of Thinking 与 06-12 评论分别归属。ArXiv McMetric 等确定窗外 06-16 事件交 W25，不以 06-13 的出版日卡或后期提交覆盖精确日期。后续 [W25/其他周 DOI 路由](./_sources/PAPER_DELTA.md)按其真实窗口确认早稿和修订。

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/week_acceptance`。
结论：通过

核过七份 Daily 的实际窗口、159 条原记录的复用口径、周级机构的日期切片和版本页停止位置。逐项对照 42 个当周候选的精确版本、贡献与 Books 处置。抽查 FlashInfer 早发正文、GUI-Reflection、VIKI-R 的原日报、同名 Resa/ReSA、NVIDIA RTX／Holoscan／Cosmos、AWS 和 Sakana ALE-Bench 的重复或排除判断；对照安全类仅采用防御测量和权限证据。样本外的普通摘要排除沿原筛选表，未扩大为全目录重审。

复核确认 ConfQA 和后发 ConfRAG 的身份分开，Lawsen 短评仅收窄原实验解释，竞赛和 SDK 的已公开事件不重复记机制。重新核 Institutional Books 原 PDF 的手审口径、CausalVQA 精确 v1、06-13 cs.SE 主类公告和代码验证负例。Self Forcing 的重复短句已删除；Ch41 写后核对了 BF16 门、归约和跳步及 Stage 3 路径，原 Git 索引对象保持一致。§5 的原目录缺口和明确停止继续隔离。

V3 报告校验、Markdown 内链与锚点、工作树及既有暂存差异的空白检查通过。
