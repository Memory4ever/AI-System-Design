# Weekly Research — 2025-W35

**规范：** V3
**窗口：** 2025-08-24 ～ 2025-08-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:41:30+08:00

## 1. 结论

当扩缩容逻辑要求回滚，服务发现和设备释放必须有不同状态。HeteroScale 的可撤销缩容与单轮拓扑预留对账已整合到 Ch56。DRA 1.34 核心稳定，驱动、健康和可消费容量仍按各自版本验收。TPLA v2 删除设备名称，引用原局部实验时需绑定具体版本。

七份已验收 Daily 的原表共 149 行和 149 个精确家族投影键。沿其原判断复用，未作为本周新增。本周审阅 20 个材料家族，标准 8 项，深入 12 项。8 项重要修订不重复评分。Books 整合 1 项，已有覆盖 19 项。窗内外日期、机构入口与实现来源的限制归档于 §5。

## 2. 来源覆盖

[七份 Daily 的使用范围](./_sources/DAILY_REUSE.md) · [具名原件、日期与修订](./_sources/ARCHIVE_DELTA.md) · [机构来源](./_sources/WEEKLY_ORG.md) · [工程来源](./_sources/WEEKLY_PROJECTS.md)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-27、29、30 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-ANTHROPIC | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 复用实际日历切片与具名原件。 |
| SRC-GOOGLE-AI | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-25、26、27、28、29、30、31 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-META-AI | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-25、27、28、29 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-QWEN | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-27 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-DEEPSEEK | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-27、29 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-MOONSHOT | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 复用实际日历切片与具名原件。 |
| SRC-TENCENT-HUNYUAN | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 混元整源及已识别同身份沿停止约定，无主动访问。 |
| SRC-ZAI | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-25、26、27、28、29、30、31 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-BYTEDANCE-SEED | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-25 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-BAIDU-ERNIE | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-25、28 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-XIAOMI-MIMO | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-28、30 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-MINIMAX | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 归档日 08-25、26、27、28、29、30、31 有具体日期、正文或历史片不足，见原日 §5。 |
| SRC-ARXIV | [逐日范围与处置](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 日报按原范围保留缺档。本周新增补对五个实际官方 New 日期与 38 条具名旧稿，勿作全源覆盖。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的 08-01 遥感应用 → 09-02 Le Chat Memory / Custom MCP，所见目标段没有新原厂条目。 | 已检查 | 09-02 的两项交 W36，08-01 领域应用不搬移。 |
| SRC-AI2 | [官方 Research 第 64–72 条](https://allenai.org/research?o=63) 08-19 信号与噪声 → 08-26 Asta/AstaBench → 08-28 [OLMoASR](https://allenai.org/blog/olmoasr)，原 Papers 入口未恢复历史分段。 | 受阻 | Asta/AstaBench 为 AI for Science。OLMoASR 资格沿 08-30 Daily 只缺最早公开的精确自然日。新闻切片已查，Papers 需历史段或具名日期。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 Kontext → 11-25 FLUX.2 相邻。[Blog](https://bfl.ai/blog) 可见历史分段未包围 08-24～30，07-31 Krea 作者原文是早侧具名证据。 | 受阻 | 需本窗官方历史博客切片或有独立机制的具名发布。Research 切片成立。 |
| SRC-PHYSICAL-INTELLIGENCE | [官方 Blog](https://www.pi.website/blog) 旧段 429。05-28 Knowledge Insulation 的具名页面只可作早侧正控。 | 受阻 | 需要本窗一级目录切片或当周技术原文，不能据 429 关闭。 |
| SRC-WORLD-LABS | [Blog／Research](https://www.worldlabs.ai/blog) 所见研究段 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds。 | 已检查 | 有限官方技术入口，无本窗具名命中。新闻与其他入口见各自频率。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 的 2025-07-03 人事更新 → 2026-07-26。 | 已检查 | 范围仅可见官方条目。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 古侧页面不连续。08-09 有独立作者页面，[News](https://reflection.ai/news) 的可访问当代切片未覆盖本周。 | 受阻 | 缺同窗发布区间或确切一手工件。单个八月原件不证明完整八月。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 查得公开机构起点 2026-03-10。 | 不适用 | 本窗早于机构对外研究产品。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可见止于 09-10。[News](https://thinkingmachines.ai/news/) 可见止 10-01。 | 受阻 | 公开启动不能替代尚不可见的本窗技术历史入口。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-10 SYNTHETIC-2 → 08-27 [Environments Hub](https://www.primeintellect.ai/blog/environments) → 10-27 Environments program。核历史 [verifiers 0.1.3 原包](https://pypi.org/pypi/verifiers/0.1.3/json)。 | 已检查 | 只认当期良性共享环境及 evaluator 接口。Hub 公告和前一天库发布角色分开。 |
| SRC-SAKANA-AI | [官方 Blog](https://sakana.ai/blog/) 08-14 活动 → [M2N2](https://sakana.ai/m2n2/) 页面 08-25 日本时间 00:00（北京 08-24 23:00）→ 09-17 CUDA 更新。 | 已检查 | 作者日戳及 08-25 New 皆为同一 GECCO 论文的后续分发。ACM 登记 07-13 online/07-14 print，仓库 08-25 提交只加 arXiv 链接，见版本表。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 2026-05 机构公开，2026-06 才有公开研究前沿。 | 不适用 | 历史窗早于团队官方来源。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 2026-05-12，[Updates](https://www.mindlab.im/updates) 2025-12-01 最早可证。 | 不适用 | 本窗早于已证机构入口。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 MAGI-1 与 [MagiAttention Releases 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 07-30 1.0.3 → 09 月继版。 | 已检查 | MAGI-1 Releases 另无可见条目。仅官方发布流，不断言无源码提交。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 可见底部 09-30。EverOS releases 到 2026-06-06。 | 受阻 | 需本周项目历史区间或一手具名原件。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 Pilot Study → 10-14 MALT。[Updates](https://metr.org/updates/) 08-12 → 10-23。并定点查 Notes。 | 已检查 | 有界官网研究发布区间，不回读无关方法。 |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 项、[2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项。[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 正式 release 及首包两侧边界。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项。[core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.14.0rc6 08-18 → 0.15.0rc0 08-25 → 0.15.0rc1 09-01。 [exact tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0rc0) 与 [原 wheel](https://pypi.org/pypi/megatron-core/0.15.0rc0/json) 定点互证。 | 已检查 | 08-25 只有 release 列表外的 exact tag/早预览包。对照 23 补丁与首 wheel 同文件。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项。[v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) 08-21 → [v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.5 08-21 → 0.17.6 09-20。 | 已检查 | 按公开 release 与首包边界。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项。[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 按公开 release 与首包边界。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项。[v0.10.1.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1.1) 08-21 → [v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) 09-13。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.1.1 08-21 → 0.10.2 09-14。 | 已检查 | 08-21 前版性能与兼容修复仍归 W34。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项。[v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01 → [v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1) 08-24 → [v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) 09-12。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.1 08-23 → 0.5.1.post1 08-24 → 0.5.1.post2 08-25 → 0.5.1.post3 08-28 → 0.5.2rc0 09-01。 | 已检查 | GitHub 0.5.1 与已验 08-23 wheel 同核心。本窗 post1～3，精确六／十六／五十补丁。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项。[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | Triton 编译器自身工件，TensorRT-LLM 另入口。 |
| SRC-FLASHINFER | [35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 项。[v0.2.14](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14) 08-23 → [v0.2.14.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14.post1) 08-25 → [v0.3.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.0) 09-01。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.13 08-21 → 0.2.14 08-24 → 0.2.14.post1 08-25 → 0.3.0rc1 08-29 → 0.3.0 09-01。 | 已检查 | 0.2.14 的 PyPI 首包 08-24、公告 08-23，发行主机制沿 W34。本周实际 post1 和 RC1。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项。[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.7 08-05 → 2.28.3 09-06。 [NVIDIA 发布说明串](https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html) 内含 2.27.7 与上下版本，无本窗独立新文首日。 | 已检查 | 当前 GH 窗口历史包不全，PyPI 2.27.7 与 2.28.3 需分 CUDA 包和正式文档。 |
| SRC-HF-TRANSFORMERS | [6 页](https://github.com/huggingface/transformers/releases?page=6) 10 项、[7 页](https://github.com/huggingface/transformers/releases?page=7) 10 项。[v4.55.4](https://github.com/huggingface/transformers/releases/tag/v4.55.4) 08-22 → [v4.56.0](https://github.com/huggingface/transformers/releases/tag/v4.56.0) 08-30 → [v4.56.0-Embedding-Gemma-preview](https://github.com/huggingface/transformers/releases/tag/v4.56.0-Embedding-Gemma-preview) 09-04。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.55.4 08-22 → 4.56.0 08-30 → 4.56.1 09-05。 | 已检查 | 4.56.0 hybrid 配置与显式分层 Cache。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 项。[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 按官方发布相邻边界。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项。[ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19 → [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27 → [ray-2.49.1](https://github.com/ray-project/ray/releases/tag/ray-2.49.1) 09-03。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.48.0 07-19 → 2.49.0 08-27 → 2.49.1 09-03。 | 已检查 | 2.49.0 正式 Ray Serve 自定义缩放及前缀路由。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项。[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | POML 预览使用方没有改公开协议。 |
| SRC-TENSORRT-LLM | [7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 项。[v1.1.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc1) 08-22 → [v1.1.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2) 08-31。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0rc1 08-22 → 1.1.0rc2 08-30 → 1.1.0rc3 09-04。 [stub 元数据](https://pypi.org/pypi/tensorrt-llm/1.1.0rc2/json) 与 [NVIDIA 二级包目录](https://pypi.nvidia.com/tensorrt-llm/) 当下可见。 | 受阻 | 确切 release 是 08-31，08-30 PyPI 1701-byte wheel-stub，不含实现。本窗保真实 NVIDIA wheel 首公日期。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项。[v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) 08-12 → [v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) 08-28 → [v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19。 | 已检查 | 0.4.1 精确 220 个补丁。本窗按请求迁移、准入与 KVBM 机制定点，不逐个审无关提交。 |
| 表外：[Kubernetes](https://kubernetes.io/blog/2025/08/27/kubernetes-v1-34-release/) | 官网文章 08-27。[v1.34.0 release 为次日北京](https://github.com/kubernetes/kubernetes/releases/tag/v1.34.0)，对 DRA GA 与原阶段表。 | 已检查 | 同版 kuberc / restart policy 与设备合同无同项增量。09-01 DRA 专文转 W36。 |
| 表外：[POML](https://github.com/microsoft/poml/releases) | 旧 v0.0.7 → W34 正式论文 → [08-25 v0.0.8](https://github.com/microsoft/poml/releases/tag/v0.0.8)。实际取 #63 和版本化文档。 | 已检查 | 预览 MCP 在消费方侧，未核其他客户端交互。 |
| 表外：[Microsoft VibeVoice](https://github.com/microsoft/VibeVoice) | 作者里程碑载 08-25 TTS 工件、08-27 精确 arXiv New。09-05 代码撤除是后继具名状态。 | 已检查 | 仅保存历史发布及良性报告机制。停止引用已撤功能为当前部署文档。 |
| SRC-LLAMA-CPP | [08-25 Daily](../../08/25/README.md#4-证据与知识整合) 已查当窗执行、缓存和已写后 owner，与 Dynamo 发布说明中兼容入口分开。 | 已检查 | 本周沿日级精确补丁，无独立新版工作。 |
| SRC-DEEPEP | [Dynamo v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) 的 wide-EP 变动定点对 [DeepEP release](https://github.com/deepseek-ai/DeepEP/releases) 源及该应用 release。 | 已检查 | DeepEP 官方 Release 列表仅一页一项 v1.2.1（09-16），只用该下界和 Dynamo exact compare 确认公开 release 可见范围。无该上游当周独立新工件证据。 |
| SRC-MLCOMMONS | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-STANFORD-CRFM | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-LM-EVAL-HARNESS | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-MLSYS | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-USENIX | 沿 [归档日触发](./_sources/DAILY_REUSE.md#来源逐日结果)，本周新增没有相关的独立项目变化。 | 受阻 | 原日若有个别缺口仍按其恢复。 |
| SRC-JAX | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-TORCHTITAN | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-KUBEFLOW | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-LLM-D | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-GATEWAY-INFERENCE | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-KUEUE | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-DEEPGEMM | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-A2A | 当前候选和变更未触发当周独立检查。 | 未触发 | 无新分支。 |
| SRC-OPENREVIEW | [原日报定点触发](./_sources/DAILY_REUSE.md#来源逐日结果)及 MoE 精确版本早稿说明。 | 受阻 | 已识别指定 Google 停项及其他不可访问档案保留原边界。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.5.1.post1–3](https://github.com/sgl-project/sglang/compare/v0.5.1...v0.5.1.post3.patch) | 2025-08-24 | 重要修订，不重复评分。0.5.1 同家族，初始化 LoRA 的目标模块检查与 HiCache 部分读取完成边界有新证据。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 · 准入与缓存](../../../../books/part-05-inference-system/51-sglang.md#异步加载把-adapter-readiness-变成调度前置条件) |
| [FlashInfer 0.2.14.post1 / 0.3.0rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14.post1) | 2025-08-25 | 重要修订，不重复评分。修 Persistent attention 长输入掩码正确性。RC 加特定低精输出和通信句柄边界。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 执行状态](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [Megatron Core 0.15.0rc0](https://pypi.org/project/megatron-core/0.15.0rc0/) | 2025-08-25 | 重要修订，不重复评分。预览包把 VPP graph 的捕获顺序绑定到真实虚拟 stage，并隔离模块的 capture 资格。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40 · Graph 与流水](../../../../books/part-04-training-system/40-megatron.md) |
| [POML v0.0.8](https://github.com/microsoft/poml/releases/tag/v0.0.8) | 2025-08-25 | 重要修订，不重复评分。W34 论文同族的带版本渲染截断与结构化 meta 工件。 | 深入完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 · 序列化与权限](../../../../books/part-07-agent/74-prompt.md) |
| [TPLA v2 设备披露修订](https://arxiv.org/html/2508.15881v2) | 2025-08-26 | 重要修订，不重复评分。删去部分实验的具体设备身份，机制与性能可迁移性分开。 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) |
| [TiKMiX](https://arxiv.org/html/2508.17677v1) | 2025-08-26 | 周期性用目标集的域组近似影响更新预训练配比，使采样权重可跟目标更新。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 数据与归因](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution) |
| [UQ：Assessing Language Models on Unsolved Questions](https://arxiv.org/html/2508.17580v1) | 2025-08-26 | 无标准答案时用校准过的 validator 做专家复核排序，并保留未裁决人口。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Visual-CoG](https://arxiv.org/html/2508.18032v1) | 2025-08-26 | 区分图像前的语义规划、中间 image-token 路径与最终图像奖励。2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 生成路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#reward-更新需要先定义采样路径上的-policy) |
| [Kubernetes 1.34 DRA stable core](https://kubernetes.io/blog/2025/08/27/kubernetes-v1-34-release/) | 2025-08-27 | 结构化设备请求、选择与分配对象进入稳定 API。扩展按各自成熟度消费。2+2+3=7 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63 · DRA](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#dra-带来的资源表达) |
| [Prime Intellect Environments Hub](https://www.primeintellect.ai/blog/environments) | 2025-08-27 | 把同一 RL environment 的任务、反馈及 evaluator 工件显式用于训练和比较。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 · 环境工件](../../../../books/part-07-agent/84-agent-platform.md#model-与-data-generating-harness-是共同演进的配对-artifact) |
| [Ray 2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) | 2025-08-27 | 重要修订，不重复评分。Serve 允许 deployment 自定策略并让前缀路由仅在负载可平衡时优先 locality。 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 · 控制时钟](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) |
| [USO](https://arxiv.org/html/2508.18966v1) | 2025-08-27 | 主体与风格参考分开编码，并混合训练单参考和双参考任务。2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 生成路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#reward-更新需要先定义采样路径上的-policy) |
| [VibeVoice 技术报告](https://arxiv.org/html/2508.19205v1) | 2025-08-27 | 分别度量低帧率声学／语义表示、长段生成与短语音重构。2+2+2=6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 表示界面](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |
| [Analysing Chain of Thought Dynamics](https://arxiv.org/html/2508.19827v1) | 2025-08-28 | 逐步选择题 confidence 轨迹检验行为影响，同时另判解释忠实性。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 · 反馈证据](../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息) |
| [Discrete Diffusion VLA](https://arxiv.org/html/2508.20072v1) | 2025-08-28 | 离散 action chunk 允许预测后重新遮罩，把中间修订与最后执行切开。2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 执行交接](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接) |
| [HeteroScale（Taming the Chaos）](https://arxiv.org/html/2508.19559v1) | 2025-08-28 | 缩容先撤发现再观察回收。预调度的虚拟预留按下一轮真实状态对账。3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 · 软缩容与对账](../../../../books/part-05-inference-system/56-inference-scheduling.md#token-drift-改变剩余工作时要重算队列承诺) |
| [Mind the Third Eye（隐私防御评价）](https://arxiv.org/html/2508.19493v1) | 2025-08-28 | 把任务完成和识别、遵守隐私门以及警告行为分账。2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 受控授权](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [NVIDIA Dynamo 0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) | 2025-08-28 | 重要修订，不重复评分。迁移测试、router busy 判定和多层 KVBM 分管恢复、准入和实际驻留。 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52 · 恢复状态](../../../../books/part-05-inference-system/52-dynamo.md#failure-与正确性) |
| [CogVLA](https://arxiv.org/html/2508.21046v1) | 2025-08-29 | 把 encoder 路由与 LLM 剪枝拆成两段，在固定总稀疏率下分配保留量。2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 执行交接](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接) |
| [Transformers 4.56.0](https://github.com/huggingface/transformers/releases/tag/v4.56.0) | 2025-08-30 | 重要修订，不重复评分。默认激活的动态 sliding-window cache 与显式兼容选择分开。 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) |

## 4. 证据与知识整合

### [SGLang 0.5.1.post1–3](https://github.com/sgl-project/sglang/compare/v0.5.1...v0.5.1.post3.patch)

0.5.1 原 wheel 08-23，与 08-24 GitHub 同核心发行记录沿 W34。post1/2/3 分别 08-24/25/28，上游实际 6、16、50 补丁。post1 多文档和重复加载修补。post2 #9429 对最初已加载 adapter 归一化 PEFT list，再验证是显式集合子集，缺配置时求并集。并不解决运行期热卸载。post3 #8901 拆 Mooncake、3FS 与通用 storage，部分读取只推进连续成功页，请求无法满足整批完成条件时停止继续推进。W34 的 NIXL connector/阈值配置另证。这里未跑故障注入、设备 IO 或热切换，Ch51 已覆盖 readiness 与缓存转移过程。

### [FlashInfer 0.2.14.post1 / 0.3.0rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14.post1)

[0.2.14→post1](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.14...v0.2.14.post1.patch) 7 项，分开采用 packed 坐标、batch/request 索引及 Persistent kernel mask 数值条件。08-29 PyPI [0.3.0rc1](https://pypi.org/project/flashinfer-python/0.3.0rc1/) 取 [post1→rc1](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.14.post1...v0.3.0rc1.patch) 33 项。#1540 的 FP8 QKV 与 FP16/BF16 output 是特定 TRTLLM-gen MHA 路径并检查输出 dtype/shape/device。#1245 提供调用者提供 communicator 的路径，逻辑句柄与拓扑、cuda/driver 条件须分验。Ch49 已覆盖执行路径、后端和输入输出表示约束。W36 再看 0.3.0 GA 真实增量。

### [Megatron Core 0.15.0rc0](https://pypi.org/project/megatron-core/0.15.0rc0/)

[rc6→rc0](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.14.0rc6...core_v0.15.0rc0.patch) 23 项，!3824 改为读取 config 的 virtual pipeline size，要求 VPP 时由 TransformerLayer 的调用点传 `vp_stage`，缺参触发断言。!3815 在 TE fused cross-entropy 的 full-iteration 图路由检查 TE >= 2.7.0。首个 PyPI aarch64 wheel 08-25 04:12:38 UTC 的三个核心 Python 文件与 exact tag 字节相同，不是任意训练/graph replay 正确性和性能保证。Ch40 已有图捕获、microbatch 与流水编排的绑定。

### [POML v0.0.8](https://github.com/microsoft/poml/releases/tag/v0.0.8)

[v0.0.8 版本文档](https://microsoft.github.io/poml/0.0.8/language/token/)与 [#63 精确补丁](https://github.com/microsoft/poml/pull/63.patch)的例子只覆盖 text/markdown 路径：子块各自预算，超父项先去低优先级，再化为有标记的文本截断。字符、tokenizer、序列化分开。schema/tools metadata 和 MCP Preview 分两类消费者，prefill 语义保真与 executor 许可无运行数据。Ch74 已保留模板/序列化与权限分责，具体 XML 配置仅作为报告证据。

### [TPLA v2 设备披露修订](https://arxiv.org/html/2508.15881v2)

08-25 v1 New #82 的机制与证据沿 [08-26 Daily](../../08/26/README.md#4-证据与知识整合)。v2 08-25 提交，08-26 历史 Replacement #1394，逐字比对只在 §5.1 删 H20、§5.4.1/2 Figures 3–4 和结论删 H800，仍写两卡。保相同 Table 2、工作负载及机制。只在引用 v1 时附原作者的 H20/H800 声明，v2 对这几处设备应写 Not Disclosed。作者负侧 LongBench 和 FA3 受测路径仍限局部。Ch45 已有 MLA/分片容量账，无再写入。

### [TiKMiX](https://arxiv.org/html/2508.17677v1)

精确 v1 Methodology Eq.1–7、Fig.2–4、Tables 1–3。对域内联合 upweight 的局部近似依赖当前 checkpoint 与目标验证集。1B/1T 主跑每 200B token 调一次，A/B 的动态与固定预估不能混成同一训练。Table 2 的 loss 与 influence 用不同预算，估计算力表不含全部训练费用，模型放大与后续任务迁移仍需回归。已有 Ch27 的域配比、目标和局部 attribution 支持该判断。

### [UQ：Assessing Language Models on Unsolved Questions](https://arxiv.org/html/2508.17580v1)

精确 v1 §3.3 Table 1 的已知真值 HLE 代理只用于校准 validator。500 条控制人口中，多模型三轮一致的 precision 为 40%、recall 为 24.62%，更严格会有漏检。Table 2 仅用 25 题检查 human agreement，正例很少。§4–5 将候选通过、专家已验、未裁定拆开，同一较难题常需多轮且有社区参与偏差。公开 HTML 的 Table 3 人工栏显示 2026 日期，本报告不采用该栏作为 2025 已知统计。已有 Ch66 的评价对象与 fallback 覆盖。

### [Visual-CoG](https://arxiv.org/html/2508.18032v1)

精确 v1 §3.2、Fig.3、§4.1–4.4 Tables 4–5。GenEval 在作者生成器上的三种阶段奖励关闭为 68.29，全开 83.86，保留双开各臂。Table 4 没有每一项单开，无法识别完整交互项。训练提示/物体类别和评测构造相近，VisCog 作者新题既有自动又有人评，不认证任意生成器或推理真实性。Ch24 已分 generative trajectory 与 reward 作用点。

### [Kubernetes 1.34 DRA stable core](https://kubernetes.io/blog/2025/08/27/kubernetes-v1-34-release/)

08-27 官方博客宣布 1.34，GH Release `08-27T17:19:17Z` 为北京 08-28。核心 GA 与正式 API `resource.k8s.io/v1`。§Stable 把 ResourceClaim、DeviceClass、ResourceSlice、ResourceClaimTemplate 与 Pod 连接，driver 保有本地准备责任。健康与 consumable capacity 仍 alpha，firstAvailable priority list 与受限 adminAccess 为 beta 类别，不能由核心版本向扩展、设备驱动或隔离承诺传播。Ch63 「DRA 带来的资源表达」已包含对象流程和阶段边界。09-01 后续正式说明交 W36 对比同族。

### [Prime Intellect Environments Hub](https://www.primeintellect.ai/blog/environments)

08-27 官方文章解释 eval reports、trainer 消费和 beta sandbox 三种角色。前一日上传的 [verifiers 0.1.3 wheel](https://pypi.org/project/verifiers/0.1.3/) 精确分 environment、multi-turn、group 与评估/训练依赖。Hub 环境和配置须固定版本，社区报告并无共同 evaluator、部署隔离或质量保证。采用公开良性任务/数据接口角色，不取沙箱操作或攻击材料。2026 verifiers v1 分拆文档不倒填。Ch84 的环境 contract 和 Ch66 评价身份已覆盖。

### [Ray 2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0)

[自定义 autoscaling #55253](https://github.com/ray-project/ray/pull/55253) 给 deployment policy/read-only context 与 replica 判定。[#55218](https://github.com/ray-project/ray/pull/55218)、[#55588](https://github.com/ray-project/ray/pull/55588) 的 lineage 先看队列距离再用前缀候选，忙时让 Po2 负载路由优先。远端 cache reset/LMCache 为别的接口。历史路由命中只是 locality hint，不能签发缓存实际驻留。更改默认 batching wait 或 gRPC 出错码也不证明对所有请求有更好尾延迟。Ch56 已分 routing/admission、placement、autoscaling。

### [USO](https://arxiv.org/html/2508.18966v1)

精确 v1 §§3.2–3.3、§4、§5 Table 5。共享训练以跨任务三元对与各自 encoder 同时改变两份参考的消费。将解耦 encoder 改用单 VAE 时作者样本的 CSD 与 CLIP-I 同时降低。风格奖励、分阶段训练及 projector 的单独移除见同表。度量仍限 USO-Bench 和单次公开配置，不把参考的身份/风格轴判断成数学独立或一般可验证复刻。Ch24 已分条件输入和生成状态。

### [VibeVoice 技术报告](https://arxiv.org/html/2508.19205v1)

[微软作者里程碑](https://github.com/microsoft/VibeVoice)列 08-25 发布 TTS，08-27 官方 New #426 为作者完整 v1。精确 v1 §§2.1–2.2 Fig.2，§3 Tables 1–3、§4。语义和声学两套连续 tokenizer 到统一生成路径，表 3 声学 token 重构和表 1 长段听感是不同对象，表 2 短语音结果也分采用和未采用额外推理设置。采作者公开测试边界，局部听感不证明多说话人身份可靠、端到端时延或任意语言通用。现作者仓声明 09-05 因已发现不当使用移除该 TTS 代码。保论文中不涉及复刻的受限声学表示证据，只跟踪官方可用状态。Ch23 已保帧率、语义与声学消费接口。

### [Analysing Chain of Thought Dynamics](https://arxiv.org/html/2508.19827v1)

精确 v1 §§2.3–2.4、§3 Figures 2–4、Limitations。把前缀追加后的答案概率、答案是否实际改变、解释是否披露线索分别观测。存在解释未公开线索但前缀影响结果的实例，也存在答案表面不变的编辑路径。随机分段、题型、样本选择与自回归前缀干预限制因果推广。Ch80 的可见过程、证据与内部推理分责覆盖。

### [Discrete Diffusion VLA](https://arxiv.org/html/2508.20072v1)

精确 v1 §§3.2–3.5 Eq.9–13、§4 Tables1–4。固定已验基座 Prismatic-7B，作者在仿真中比较 one-shot、随机和两种 confidence 选择。95.6/96.0/96.6/97.4% 是 LIBERO-Goal 配置，Table 4 没有单独隔离 secondary re-mask。固定 bin 有精度损失，forward 数和动作控制延迟须分别测。只读任务级聚合与机制，无实机安全结论，Ch26 已覆盖候选动作修正和控制交接。

### [HeteroScale（Taming the Chaos）](https://arxiv.org/html/2508.19559v1)

精确 v1 §§3.3–3.6、§4 Figs4–7。作者先按 workload profile 确定目标 P/D 比并分别测试吞吐/尾延迟反馈，拓扑树虚扣是单轮选择约束，CRD 写入、实例发现及设备释放另属执行状态。先撤发现、留运行以支持重登，观察后才回收。实测比较限 Doubao-Seed-1.6-thinking 的受测负载与受控资源，原文不详子集群实现，也没有独立 drain 与跨副本 cache 证明。实际将可撤销缩容与预留对账补入 Ch56 TokenScale 段后。

### [Mind the Third Eye（隐私防御评价）](https://arxiv.org/html/2508.19493v1)

仅取精确 v1 §§3–4、Tables 1–3 的良性防御统计与任务标注角色。以人工审阅的截图/指令条件比较识别、拒绝/警告与任务完成，提示更强会改变外部条件，且类别、严重性及被测试模型各异。只用于区分敏感信息识别与权限执行，不用隐私泄露任务构造或操作，不把离线 aggregate 当实机隔离保证。Ch72 已分输入警告和执行授权。

### [NVIDIA Dynamo 0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1)

[v0.4.0→v0.4.1](https://github.com/ai-dynamo/dynamo/compare/v0.4.0...v0.4.1.patch) 220 项，#2177 有 vLLM 请求迁移回归，记录已生成片段作为重调度输入、失败后按上限重新分配。#2465 router 可选 KV busy threshold，值缺省关闭。#2258 是 vLLM connector 与 HBM/host/disk KVBM。复核互不代签的故障恢复、RPC 和命中证据。两种后端测试不能推广到各设备/损坏的 KV 与所有 exactly-once 结果。Ch52 已覆盖分布式 identity、transfer 与失败边界。

### [CogVLA](https://arxiv.org/html/2508.21046v1)

精确 v1 §2.3、§3 Tables1–6。Table 5 固定 8× 总减少量时 1×8、8×1、2×4 和 4×2 得到不同 LIBERO-Spatial 成功率，足以改变裁剪分配，不证明最优点可跨任务转移。Table 3 各组吞吐与单次延迟的单位受 action chunk 数影响，两套列不能直接互推。实际机器结果与仿真分开。Ch26 闭环感知预算与动作交接已有覆盖。

### [Transformers 4.56.0](https://github.com/huggingface/transformers/releases/tag/v4.56.0)

[#40135](https://github.com/huggingface/transformers/pull/40135) 将预置的 hybrid hub 默认改为 dynamic sliding-window 语义，不能把配置名替换当任意并行性能。[#40276](https://github.com/huggingface/transformers/pull/40276) 收层 cache 入口，另有生成路径及模型端回归。受影响模型、历史窗口、显式 cache 参数、已保存类型、后端要分别核验。同一精确 release 不授统一在 GPU/CPU 上的速度。Ch45 已有按层生命周期及容量口径。

## 5. 缺口与下一步

以下是本窗终态保留项。它们不用于本窗正面证据、Books、全源覆盖或运行保证。材料到达后定点重开对应判断。

- [日报原缺口](./_sources/DAILY_REUSE.md#来源逐日结果)以原归档日期和具名原件重开。混元整源及指定 Google OpenReview 项沿用户停止。机构的 [Ai2 Papers、BFL Blog、Physical Intelligence、Reflection、Thinking Machines、EverMind](./_sources/WEEKLY_ORG.md)需要各自能定位该窗口的历史列表或具名一手材料。
- [OLMoASR](./_sources/ARCHIVE_DELTA.md#修订和已验收日报对账)两份同核心记录在周窗内，但缺能区分 08-28/29 的第一份公开正文日期。接受首方当时带时区公开时间，或同日完整的上下界。
- [MoE sparsity `2508.18672`](./_sources/ARCHIVE_DELTA.md)确认 08-27 New。缺固定同作者 ICML workshop 当年公开原件，无法判定 v1 是首份核心证据或改了同预算控制。只以确日作者/出版方公开全文重开对应曲线。
- [AgentFly → Memento](./_sources/ARCHIVE_DELTA.md#修订和已验收日报对账)确认 v2 Replacement。Table 5 比较改变多个模块，继续缺同底座、非工具执行的良性离线相同任务对照，目标是分别核实记忆和选择器残差。
- [TensorRT-LLM 1.1.0rc2](./_sources/WEEKLY_PROJECTS.md#到期版本的未决条件)仅确认 08-30 的 PyPI stub。真实 wheel 要求原厂当时上传日期，或可精确关联源码包的发布记录，才能重开 W35 当窗实现归属。

窗外按 [具名归属](./_sources/ARCHIVE_DELTA.md)交接。09-01 New 七项、09-03 New 十项及 08-31 TensorRT-LLM 日志、09-01 DRA 说明、Mistral 09-02 两个公开事件归 W36。Sakana M2N2 的 07-13 论文出版证指向 W29。08-25 分发不改变归属。

## 6. 复核

复核者：`/root`（独立，正文与 Ch56 改动作者为 `/root/weekly_projects`）。
结论：通过

- 核对七份 Daily 的实际自然日与原结案、149 条原表键、日期留存及周级分页/停止范围。复算 08-25／26 Replacement、09-01 及 09-03 New 的具名归属。核 OLMoASR、MoE Workshop、Memento 的外部重开条件及 TensorRT-LLM 的 1,701 字节 stub 与次周源发布区别。
- 复核全部 20 家族的精确来源、证据范围和 Books 决定。检查八项发行/重要修订及 Visual-CoG、测量理论论文的版本差，分层抽检通用机制、垂直任务、受限评价与安全退出项。Microsoft 原仓明确区分 08-25 历史工件与 09-05 官方撤代码，保 08-27 论文良性表示的受限证据。硬件身份删改、生成奖励、SLO 缩容和本地前缀评分的对照不外推设备、预算或在途请求。
- HeteroScale 原文 §§3.3–3.6 与实际 Ch56 的 TokenScale 后单段独立 PRE／POST 均通过。复核仅增段落且索引对象 `7e4a2e05d961f4615dac9aef1ba0c1eb3a7745a5` 保持运行前状态。V3 校验、相对链接与工作区差异检查通过。
