# Weekly Research — 2025-W27

**规范：** V3
**窗口：** 2025-06-29 ～ 2025-07-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:34:23+08:00

## 1. 结论

七份已验收 Daily 覆盖 06-29～07-05，342 条原候选表行沿原去重、证据及 Books 结论。周级和具名旧稿差额实际采纳 16 个家族，深入审阅 10 项、标准审阅 6 项，已有覆盖 13 项、仅报告 3 项。已复核的既有书稿归属没有新增写入要求。

Dynamo 将索引失效范围与真实 KV 驻留分开，FlashInfer 包把 mask 语义、设备分派与工件装载拆到可分别验证的位置。Sakana 用规定调用数的 ARC-AGI-2 对照递增已有自适应搜索依据，报告把至少一次搜到与实际提交区分。收回曾缺的 MARVIS v1 原件后只采用通用表示／验证结论。七月假期后公告四项在 W28，并已定位原 Daily。

## 2. 来源覆盖

[七份 Daily 的窗口与原始状态](./_sources/DAILY_REUSE.md) · [机构周查](./_sources/WEEKLY_ORG.md) · [工程版本](./_sources/WEEKLY_PROJECTS.md) · [具名论文日期](./_sources/PAPER_DELTA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ANTHROPIC | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-GOOGLE-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-META-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-QWEN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-DEEPSEEK | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MOONSHOT | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-TENCENT-HUNYUAN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 混元全源及已经识别的同身份材料保留原停点，需用户明确恢复授权。 |
| SRC-ZAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MINIMAX | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ARXIV | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的 06-11 Compute → 07-03 [AI for Citizens](https://mistral.ai/news/ai-for-citizens) → 07-10 后续新闻，另核 [release notes](https://docs.mistral.ai/resources/release-notes)。 | 已检查 | 07-03 是公共服务合作与部署方向，正文未给新增训练／部署机制及控制对照。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 无可定日期历史分页；[Research 偏移 72](https://allenai.org/research?o=72) 06-24 OMEGA → 07-01 [SciArena](https://allenai.org/blog/sciarena)，实际相邻上段覆盖新闻。 | 受阻 | SciArena 与 07-02 论文为同族，重点为科学文献排序，按当前范围关闭；仍缺同期 Papers 目录或可定日原件。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 的 Kontext 项目、06-26 [dev 权重](https://bfl.ai/blog/flux-1-kontext-dev)定点沿 W26；比较与 NVIDIA 合作的 07-02 原技术稿。 | 已检查 | 只陈述已见工程事件和具名工件，当前 Blog 首屏无完整当期目录。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 历史目标直接访问 429；公开早期 [Knowledge Insulation](https://www.pi.website/blog/knowledge_insulation) 已见 05-28，结合 W26 具名官方 VLA 主题检索。 | 受阻 | 缺真实覆盖本窗的官方列表切片或可定日具名研究原件。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 所见研究卡 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds；另查访谈日期两端。 | 已检查 | 可见不同栏目按各自实际时间段。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项；2024-09-04 → 2025-07-03 → 2026-07-26。 | 已检查 | 07-03 为领导职务、人事离任和组织信息，未新增研究机制。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 显示至 08-09，[News](https://reflection.ai/news) 当前已见日期为后窗，检查页面停止位置。 | 受阻 | 需要能覆盖本窗的首方归档段或具日具名原件。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 首个公开发布 2026-03-10。 | 不适用 | 此机构公开运营晚于本窗。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可读末端 09-10，[News](https://thinkingmachines.ai/news/) 末端 10-01。 | 受阻 | 需要本窗带原公开日的技术页或历史列表。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 的 06-23 [SYNTHETIC-2](https://www.primeintellect.ai/blog/synthetic-2) → 07-10 [四百万轨迹](https://www.primeintellect.ai/blog/synthetic-2-release)。 | 已检查 | 项目开始和数据发布分开，两者均窗外。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-23 RLT → 07-01 [AB-MCTS](https://sakana.ai/ab-mcts/) 英日双版本 → 07-29 Applied Team；复核旧版与新增 ARC-AGI-2。 | 已检查 | 同语言镜像去重，当前代码树只支持可复查路径。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构公开见 2026-05；可见公开研究始于 2026-06。 | 不适用 | 晚于窗口。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 已见最早 2026-05-12，[Updates](https://www.mindlab.im/updates) 已见最早 2025-12-01；结合仓库已存原始源起点。 | 不适用 | 本窗早于机构入口所公告节点。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 MAGI-1；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无发布表；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 项，05-28 v1.0.2 → 07-30 v1.0.3。 | 已检查 | 只覆盖公开工件和实际标签区段。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 所见至 09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 所见末项 2026-06-06。 | 受阻 | 缺本窗历史带日切片；未来作品不可倒填。 |
| SRC-METR | [Research](https://metr.org/research/) 06-27 [评测](https://metr.org/evaluations/deepseek-qwen-report/) → 07-10 开发者生产率，另核 [Updates](https://metr.org/blog/) 06-27 公开风险披露稿及可见 Notes 末项。 | 已检查 | 实际覆盖只到可见技术切片；06-27 机制沿 W26。 |
| SRC-PYTORCH | [2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项，[v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。[PyPI torch](https://pypi.org/pypi/torch/json) 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-MEGATRON-LM | [4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 项，[core_v0.13.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc0) 06-28 → [core_v0.13.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc2) 07-03 → [core_v0.13.0rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc1) 07-03 → [core_v0.14.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc0) 07-07。[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.13.0rc0 06-28 → 0.13.0rc2 07-03 → 0.13.0rc1 07-03 → 0.14.0rc0 07-07。 | 已检查 | 同日 rc1／rc2 对应不同代码 tag 与 distribution 时点；核心比较见证据。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项，[v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1) 06-10 → [v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) 07-08。[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.1 06-10 → 0.17.2 07-08。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项，[v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) 06-27 → [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24。[PyPI verl](https://pypi.org/pypi/verl/json) 0.4.1 06-27 → 0.5.0 07-24。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-VLLM | [5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项，[v0.9.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1) 06-11 → [v0.9.2rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc1) 07-04 → [v0.9.2rc2](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc2) 07-07。[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.9.1 06-11 → 0.9.2 07-08。 | 已检查 | 07-04 是 RC；稳定版交 W28。只核局部改动与已验日报，不把 Q3 规划列成实现。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项，[v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) 06-25 → [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01。[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.8.post1 06-26 → 0.4.9 07-06。 | 已检查 | 本窗无独立发布；官方 Q3 标为规划，未采性能或承诺。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31。[PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-FLASHINFER | [36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 项，[v0.2.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6.post1) 06-07 → [v0.2.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7) 07-01 → [v0.2.7.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7.post1) 07-02 → [v0.2.8rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8rc1) 07-09。[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.6 06-07 → 0.2.7 07-01 → 0.2.7.post1 07-01 → 0.2.8rc1 07-09。 | 已检查 | post1 含内核／工件变化和模块导入修复，同一家族分别审阅。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.5 06-26 → 2.27.6 07-16。 | 已检查 | GitHub Release 无该历史页，下界由明确的原包和文档补证。 |
| SRC-HF-TRANSFORMERS | [8 页](https://github.com/huggingface/transformers/releases?page=8) 10 项，[v4.53.0](https://github.com/huggingface/transformers/releases/tag/v4.53.0) 06-27 → [v4.53.1](https://github.com/huggingface/transformers/releases/tag/v4.53.1) 07-04 → [v4.53.2](https://github.com/huggingface/transformers/releases/tag/v4.53.2) 07-11。[PyPI transformers](https://pypi.org/pypi/transformers/json) 4.53.0 06-27 → 4.53.1 07-04 → 4.53.2 07-11。 | 已检查 | 独立审 4.53.0 → 4.53.1 的打包输入 mask 修订。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 项，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项，[ray-2.47.1](https://github.com/ray-project/ray/releases/tag/ray-2.47.1) 06-19 → [ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19。[PyPI ray](https://pypi.org/pypi/ray/json) 2.47.1 06-18 → 2.48.0 07-19。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 相邻正式版本和候选稿之间无可见当期新规格。 |

| SRC-TENSORRT-LLM | [7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 项、[8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 项，[v1.0.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc0) 06-25 → [v1.0.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc1) 07-03 → [v1.0.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc2) 07-08。[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.0.0rc0 06-25 → 1.0.0rc1 07-01 → 1.0.0rc2 07-08。 | 已检查 | 07-01 首个 PyPI sdist，07-03 GitHub 对应 RC 变更说明，不从源封装推出可运行。 |

| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项，[v0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0) 06-06 → [v0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1) 07-02 → [v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-OPENREVIEW | [07-02](../../07/02/README.md#5-缺口与下一步)、[07-04](../../07/04/README.md#5-缺口与下一步)、[07-05](../../07/05/README.md#5-缺口与下一步)原日对指定 note 的论坛／API 停止。 | 受阻 | 仅所列具名版本、早稿日期或对应关系，按原请求证据定点重开。 |
| 表外：[NVIDIA Kontext 工程](https://developer.nvidia.com/blog/optimizing-flux-1-kontext-for-image-editing-with-low-precision-quantization/) | 06-26 签发工件后定点查 07-02 技术说明，读 Fig.4–7、Table 1 与硬件原注。 | 已检查 | 计算组件、全管线显存与编辑质量分开；仅具名原厂实验。 |


## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [JAM-Flow](https://arxiv.org/html/2506.23552v1) | 2025-07-01 | 在同一次条件流生成中用局部联合注意与不对称时间 mask 处理音频／脸部运动耦合。2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 生成路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [SPIRAL](https://arxiv.org/html/2506.24119v1) | 2025-07-01 | 同一 policy 通过显式角色条件参加零和自博弈，按角色分估优势以稳定多轮学习。2+2+3=7 | 深入完成 | 仅报告：游戏规则和训练资源限制迁移 |
| [FlashInfer 0.2.7 与 post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7) | 2025-07-01 | 将 PDL 开启交给设备/显式参数，修正 batch attention 与采样的掩码边界。2+2+2=6 | 深入完成 | 已有覆盖：MODEL-SELF-ATTENTION [Ch14 · Mask](../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在) |
| [Sakana AB-MCTS / ARC-AGI-2](https://sakana.ai/ab-mcts/) | 2025-07-01 | 重要修订，不重复评分。添加公开 ARC-AGI-2 多模型定预算对照并说明选择器缺口。 | 深入完成 | 已有覆盖：AGENT-PLANNING [Ch79 · 规划](../../../../books/part-07-agent/79-planning.md) |
| [TensorRT-LLM 1.0.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc1) | 2025-07-01 | 重要修订，不重复评分。收窄 LoRA 请求对象、统一 KV 配置所有权并给出按请求观测边界。 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 · 执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [Dynamo 0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1) | 2025-07-02 | 重要修订，不重复评分。清理一个 worker 状态不撤销其他持有者，卸载队列另作容量与优先级排程。 | 深入完成 | 已有覆盖：INFER-DYNAMO [Ch52 · 状态索引](../../../../books/part-05-inference-system/52-dynamo.md#selection-service-与状态索引的扩展边界) |
| [FLUX.1 Kontext 量化与运行证据](https://developer.nvidia.com/blog/optimizing-flux-1-kontext-for-image-editing-with-low-precision-quantization/) | 2025-07-02 | 重要修订，不重复评分。解释已发 Blackwell 工件的 mixed-precision SDPA 和质量／显存口径。 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 · 执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [Megatron Core 0.13.0rc1/rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc1) | 2025-07-03 | 重要修订，不重复评分。无 PP 的 CUDA graph capture 兼容分支去掉多算的 warmup microbatch。 | 深入完成 | 已有覆盖：TRAIN-MEGATRON [Ch40 · Megatron](../../../../books/part-04-training-system/40-megatron.md) |
| [MARVIS](https://arxiv.org/html/2507.01544v1) | 2025-07-03 | 用具名视觉压缩产物让 VLM 看到高维特征的局部空间，测试投影和消费接口。2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 · 多模态表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Depth Anything at Any Condition](https://arxiv.org/html/2507.01634v1) | 2025-07-03 | 以未扰动图的伪标签约束扰动后一致性，再约束视觉 token 注意的空间距离。2+2+2=6 | 标准完成 | 仅报告：相对深度及设定扰动有限 |
| [Locality-aware Parallel Decoding](https://arxiv.org/html/2507.01957v1) | 2025-07-03 | 限制同组冲突的空间顺序与训练 mask 共同允许图像 AR 组并发。2+2+3=7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 生成路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Transformers 4.53.1](https://github.com/huggingface/transformers/releases/tag/v4.53.1) | 2025-07-04 | 重要修订，不重复评分。修 packed sequence 的隔离条件，并扩 VLM 子类的兼容键映射。 | 深入完成 | 已有覆盖：MODEL-SELF-ATTENTION [Ch14 · Mask](../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在) |
| [vLLM v0.9.2rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc1) | 2025-07-04 | 重要修订，不重复评分。包装已合并的 Prefix Cache 正确性修复，下一调度重算陈旧 token 计数。 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45 · Prefix reuse](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse) |
| [HiRA](https://arxiv.org/html/2507.02652v1) | 2025-07-04 | 把专家能力描述和子任务上限一起交 meta planner，并独立测执行及中间状态。2+2+2=6 | 标准完成 | 已有覆盖：AGENT-PLANNING [Ch79 · 规划](../../../../books/part-07-agent/79-planning.md) |
| [LimitGen](https://arxiv.org/html/2507.02694v1) | 2025-07-04 | 对评判材料局限同时比较人写真例和受控制造的缺陷，分开类型和内容命中。2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Bourbaki](https://arxiv.org/html/2507.02726v1) | 2025-07-04 | 让 Lean 证明搜索用运行中产生的中间命题作为独立目标，区分局部进展与原定理完成。2+2+2=6 | 标准完成 | 仅报告：具名 prover 与形式系统内的探索 |

## 4. 证据与知识整合

### [JAM-Flow](https://arxiv.org/html/2506.23552v1)

§§4.2–4.6 与 §5.4 Table 4。先冻结 Audio-DiT 训练 motion 与共享连接，再有条件调整 audio。半数量 joint block 和 motion mask 对同步指标有不同贡献；全量连接的数值并无一致劣势，稳定性来自作者定性观察。同步分在消融使用真实音频，WER/SIM-o 来自所列生成条件，codec 对同步分有干扰。机制只用于说明模态 consumer 的可见路径及分阶段验收。

### [SPIRAL](https://arxiv.org/html/2506.24119v1)

§§4.1–4.3 的同一参数双边策略与 role-conditioned advantage 拆开胜负奖励和角色基线。§§6.2–6.3 Tables 3–6 比有限固定对手、时段和专攻/混合游戏；分数基于少量规则环境，相对上一阶段自身的胜率也不同于对静态对手。仍需设计可判定环境，不能据此推出任意任务无需人标、角色能力因果或低成本。

### [FlashInfer 0.2.7 与 post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7)

[#1117](https://github.com/flashinfer-ai/flashinfer/pull/1117)将 paged/ragged prefill 和 decode 的 PDL 默认分派按设备决定，显式覆盖保留。[#1148](https://github.com/flashinfer-ai/flashinfer/pull/1148)查 causal-mask 正确性；[#1178](https://github.com/flashinfer-ai/flashinfer/pull/1178)跳过全为负无穷的中间块以避免 reduction 中的无效值，测试含仍有有效 token 的局部遮蔽，不能承诺整行空输入。每 KV head 的变大小/block mask 是额外支持。post1 的 PyPI 条目为 07-01，GitHub 公告 07-02；[#1187](https://github.com/flashinfer-ai/flashinfer/pull/1187)按用到的特定 cuDNN cubin 下载并本地缓存，[#1200](https://github.com/flashinfer-ai/flashinfer/pull/1200)改 persistent batch kernel，[#1203](https://github.com/flashinfer-ai/flashinfer/pull/1203)恢复模块导出。启动期、形状、数值与全服务吞吐分开验收。 [post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7.post1)

### [Sakana AB-MCTS / ARC-AGI-2](https://sakana.ai/ab-mcts/)

[v2](https://arxiv.org/html/2503.04412v2) Appendix B 已有模型选择的 mixed-effects 与 separate prior；[v3](https://arxiv.org/html/2503.04412v3) Appendix D.2 和 07-01 作者公告补 120 个公开 ARC-AGI-2、250 次调用、基于题内示例的奖励。覆盖到至少一解的 pass@k 中重复 o4-mini 约 23%、单模型 AB-MCTS 约 27.5%、三模型超过 30%；正式只交两解用其有限选择流程是另一指标。相同调用总数不配平 token、成本、耗时或最终选择。同方法角色保留在 Ch79 的预算/依赖讨论。

### [TensorRT-LLM 1.0.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc1)

PyPI sdist 07-01、GitHub 公告 07-03，承接 W26 rc0 的 Python 后端默认改动。[#5080](https://github.com/NVIDIA/TensorRT-LLM/pull/5080)使每个请求免传整个 LoRA 对象；[#5328](https://github.com/NVIDIA/TensorRT-LLM/pull/5328)调整解耦采样状态与完成原因处理；[#5384](https://github.com/NVIDIA/TensorRT-LLM/pull/5384)统一 KV config 入口；[#5497](https://github.com/NVIDIA/TensorRT-LLM/pull/5497)给出请求时间戳/传输等性能观测字段。接口与测试证明路径变化，未做传输延时与有效吞吐测试。

### [Dynamo 0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1)

[#1279](https://github.com/ai-dynamo/dynamo/pull/1279)在索引侧只清理报告 worker 的 memberships，共享路径仍留其他 worker；重复或未知 worker 有单测，不能证明 GPU 实体页面实际释放或全局实时一致。 [#1093](https://github.com/ai-dynamo/dynamo/pull/1093)分开全局序列 hash 注册和池内 block handle；[#1425](https://github.com/ai-dynamo/dynamo/pull/1425)容量满即跳过卸载，inactive pool 优先从当前叶选择，父节点需等孩子退出。发布的 KVBM 仅支持 Python 3.12，0.3.0 与后续版本不可混推。

### [FLUX.1 Kontext 量化与运行证据](https://developer.nvidia.com/blog/optimizing-flux-1-kontext-for-image-editing-with-low-precision-quantization/)

W26 已见 06-26 dev 与预告的低精度工件。07-02 具名合作方技术稿 Fig.4 展开低精度 projection、两段 FP8 per-tensor BMM、FP32 softmax 与编译时融合。Fig.5 需区分 transformer 组件与整个 pipeline 的 VRAM；Table 1 的计时只测单个 diffusion step，RTX 5090 的 BF16 运行条件受 VRAM 限制；Fig.6–7 为定性编辑示例。校准消费配对的 prompt／参考图；在迭代编辑中逐轮质量、纹理/文本回归和不同硬件不能由单图或净显存比较签发。

### [Megatron Core 0.13.0rc1/rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc1)

[rc0 到 rc1](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.13.0rc0...core_v0.13.0rc1.patch) 共七份补丁，第六份 !3550 让 PP=1 的无流水兼容分支 warmup 1→0，另增加测试。 [rc1 到 rc2](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.13.0rc1...core_v0.13.0rc2.patch)仅 package_info 一小段变化；两者发布卡及 PyPI 日期同为北京 07-03，后缀不能推导上传顺序或代码内容。此前 rc0 的 Mamba CP 属于 W26，未在此重复。

### [MARVIS](https://arxiv.org/html/2507.01544v1)

精确 v1 补回结构正文及 48,755,722 字节作者 PDF，SHA256 和 URL 见实际请求。§§3.1、4、C.2 的 specialist embedding → 作图（主流程 t-SNE 搭配全 embedding 空间的 KNN）→ 标出 query 与图例 → VLM 分类/提取。通用 CC18 表格同 VLM 下 TabPFNv2 embedding 84.5、专用版本 87.8；小数据、投影碰撞、训练与评测转移限制。只用通用任务证据，未采用生物医学结论。

### [Depth Anything at Any Condition](https://arxiv.org/html/2507.01634v1)

§§3.1–3.2、4.2–4.3 Tables 2、6 以相同底座检查扰动增强、预测一致性、空间约束的加入。训练还对未扰动图单独拟合冻结教师的预测（Eq1/4）；空间约束同时含二维位置和预测视差（Eq5–7）。评测含受控和实景天气/照明条件，输出相对尺度。教师系统错误会传给退化条件，图像几何一致性不能作为 Metric Depth、动作安全或全传感器数据证据。

### [Locality-aware Parallel Decoding](https://arxiv.org/html/2507.01957v1)

§2 Figs2–6 区分 raster、随机和按局部依赖拆组；Flexible Parallelized AR 的 context/query 两种注意角色需和推理决策一致。§§3–4 Tables1–2/Fig9 对所测 ImageNet 及固定 XL 消融比较 FID、步骤、实际推理时间。组内近似独立性和顺序受任务影响，不把 256→20 次采样宣称实际 12.8 倍加速，也不覆盖文字或物理序列。

### [Transformers 4.53.1](https://github.com/huggingface/transformers/releases/tag/v4.53.1)

[#39194](https://github.com/huggingface/transformers/pull/39194)在有 position_ids、无显式 attention mask 和 past KV 的调用路径推导 packing 边界；附加掩码组合依赖该构造中的 torch≥2.6 检查及具体后端，padding、窗口及 cache 条件仍须逐项核对。不能推每个 attention 变体或老版本具备同语义。 [#39029](https://github.com/huggingface/transformers/pull/39029)在 save/load 遍历 class MRO 识别 VLM，显式加载映射与默认回退分开。单元路径不代替目标模型的打包泄漏与 checkpoint 回归。

### [vLLM v0.9.2rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc1)

07-04 是候选发行工件；[#18957](https://github.com/vllm-project/vllm/pull/18957)在特定 V0 调度分支清理 sequence 对应的 cached token tracker 项，涵盖未获调度、移出及优先级抢占等路径，供后续以当前 block 状态重算。最终补丁未清整实例 KV。此 PR 的公开讨论早于本窗，工件和首次问题披露分账；不推 V1 path 或任意抢占均通过。[#18343](https://github.com/vllm-project/vllm/pull/18343) 同在 rc1 正式内容，EPLB 用滑窗 token 负载决定逻辑专家到物理副本的重排，分组／节点形状不合则使用全局方案；分开验证权重移动、路由映射提交及与其它精度路径兼容。W28 GA 不把 EPLB 的这一已发增量重复计分。 [编译 RFC #20283](https://github.com/vllm-project/vllm/issues/20283)公开 UTC 06-30 21:47，讨论 compile/graph capture 的配置拆分，作为设计线索，不拿后续评论反写当前实现。v0.9.2 稳定版和 rc2 在 W28。

### [HiRA](https://arxiv.org/html/2507.02652v1)

Fig2 和 Tables1–2 将 meta planner、coordinator 与工具执行分开；Fig3 变更专家描述和子任务上限，Fig5 另计 token 与环境交互。GAIA 是否有附件、使用外部搜索和 LLM judge 会改变观测，planner token 下降不能独立证明费用或部署稳健。Ch79 的依赖、critical path 与权限足以承载。

### [LimitGen](https://arxiv.org/html/2507.02694v1)

§§3.2–3.5、4.1–4.2 分列真实评审线索和人为改动，记录类型/内容是否真的命中；同类措辞不能代替依据。人工一致性和部分自动判定仍有匹配逻辑与开放答案偏差；只采用通用技术结果审阅的校验边界，未外推自动科研。

### [Bourbaki](https://arxiv.org/html/2507.02726v1)

§§3.1–3.2 将中间 conjecture 当为搜索对象，由 Lean 同时有真实 tactics 和局部验证，MCTS 回传可以包含已经证出的新中间目标。Table2 在指定采样预算比较 STP/DeepSeek-Prover-v2；跨方法 Table1 的 644/658 分母、预算与实现都不完全一致。局部路径信用不能代替主命题完整验签，且只观察具名 Lean/任务。

## 5. 缺口与下一步

本窗终态保留项不支持正面证据、Books 或无遗漏断言；以下资料到达时只定点重开相应来源、日期或材料。

- 混元整源及已识别同身份材料继续照原停止记录。此次未执行补抓或镜像恢复；仅用户明确授权后才重开指定原件。已识别的 Google OpenReview 明确停止亦同。
- [日报原来源结果](./_sources/DAILY_REUSE.md#原-daily-来源结果)与各日 §5 保留对应历史目录缺段。OpenAI、Anthropic、Google、Meta、Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiMo、MiniMax 只在对应缺段的官方可定日切片或具名原正文/工件到达时打开。RSS、语言子版或当前页面均按原实际视野。
- arXiv 的历史公告日期、早稿及匹配证据缺段见 [07-02](../../07/02/README.md#5-缺口与下一步)、[07-03](../../07/03/README.md#5-缺口与下一步)、[07-04](../../07/04/README.md#5-缺口与下一步)、[07-05](../../07/05/README.md#5-缺口与下一步)。CroPA 22982、22977 及 TemporalCoT 02001 只恢复原指定论坛公开日期及对应稿件，或同身份首方原始日证。07-05 盘古声明需同日作者/官方原件与修订；两项撤回仍沿 [07-06 已验收记录](../../07/06/README.md#5-缺口与下一步)，未把撤回反证套到其他事件。
- 每周机构缺段的替代材料和重开位置见 [WEEKLY_ORG](./_sources/WEEKLY_ORG.md)。Ai2 Papers 缺当期可定日段，Physical Intelligence 历史访问 429；Reflection、Thinking Machines、EverMind 可见起点偏晚。相应作者具名公开研究或原发布段到达后才恢复。
- [W26 交接与四项假期公告](./_sources/PAPER_DELTA.md#判决与相邻周复用)已经按实际所属日复用，窗口不伸到 07-08。W28 的 vLLM 稳定版另核新工件；本窗 Q3 Roadmap [vLLM](https://github.com/vllm-project/vllm/issues/20336) 与 [SGLang](https://github.com/sgl-project/sglang/issues/7736)只提供目标和依赖，未来勾选不证明在本窗发出实现。

## 6. 复核

复核者：`/root/weekly_projects`，独立于作者 `/root`。
结论：通过

首批校准核对 MARVIS、AB-MCTS、Dynamo、FlashInfer、TensorRT-LLM。最终复核覆盖其余 11 个候选的精确版本、证据范围、分数和 Books 处置；复核了七份 Daily 的日期边界、归属差额和周级发布。分层检查了 Thinking with Images 修订、FreeMorph 与相关 survey、领域项、SciArena、两个撤回及明确停止项；普通材料不做全目录重读。没有待补的 Books 修改。

据复核细化 JAM-Flow 分阶段训练、Depth Anything 两类目标和空间条件、Transformers 的组合 gate 及 vLLM tracker 清理范围。复核确认 FLUX.1 量化/主干和端到端口径、MCore 比较版本、HiRA/LimitGen/Bourbaki 评价分母；W26 交接五项已归本周原 Daily，假期顺延四项归 W28。终态保留限 §5 所列证据权限。

V3 报告、Markdown 内链及锚点、工作树与原暂存差异的空白检查通过。
