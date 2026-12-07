# Weekly Research — 2025-W26

**规范：** V3
**窗口：** 2025-06-22 ～ 2025-06-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:45:53+08:00

## 1. 结论

Megatron Core 预览版在 Mamba 层把 Context Parallel 的序列切片暂时换为持有完整序列的 head 切片，卷积和扫描完成后恢复原布局。两个方向的交换、B/C 复制及时间顺序共同限定适用性，已整合 Ch40，并通过独立写后检查。

本周复用七份已验收 Daily 的 184 行，合计 183 个家族投影键。另审阅 28 个具名周级事件与旧稿差额，其中标准 18 项、深入 10 项。Books 处置为整合 1 项、已有覆盖 17 项、仅报告 10 项。其中 FLUX.1 Kontext dev 改变既有编辑模型的工件可得性，Prime 启动新异构数据生成运行。两者分别保留版本或阶段边界。所有实际采用命题限原件，不把代码查验当 GPU 执行。

## 2. 来源覆盖

[七份 Daily](./_sources/DAILY_REUSE.md)、[机构](./_sources/WEEKLY_ORG.md)、[工程版本](./_sources/WEEKLY_PROJECTS.md)和[具名论文日期](./_sources/ARCHIVE_DELTA.md)留有窗口及真实停止边界。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-ANTHROPIC | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-GOOGLE-AI | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 受阻 | 混合可得性。06-27 的模型工件与已停止的指定 OpenReview 同族按原日记录，已验不被外部缺口撤销。 |
| SRC-META-AI | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-QWEN | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-DEEPSEEK | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-MOONSHOT | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-TENCENT-HUNYUAN | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 受阻 | 用户停止，沿 Daily 保留。 |
| SRC-ZAI | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-BYTEDANCE-SEED | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-BAIDU-ERNIE | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-XIAOMI-MIMO | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-MINIMAX | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 沿 Daily 原有状态、时间停点和独立复核。 |
| SRC-ARXIV | [日报与证据复用](./_sources/DAILY_REUSE.md)，归档日 23, 24, 25, 26, 27, 28, 29 的具体来源项沿原报告。 | 已检查 | 仅有具名身份的日期和版本差额另查，外部保留亦见 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可见 06-11 Mistral Compute→07-03 AI for Citizens；官方文档 06-20 条后至 07 月 | 已检查 | 目录范围内无当窗候选 |
| SRC-AI2 | [Papers](https://allenai.org/papers)，定点 [Research 偏移 72](https://allenai.org/research?o=72)，核 [SciArena](https://allenai.org/blog/sciarena) | 受阻 | 目录卡 06-24，原公告 07-01，该科学文献应用关闭。官方 Papers 的当年日期范围尚不能复原，需同期目录或具名原件 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见 05-29 Kontext，[Blog](https://bfl.ai/blog) 现行筛选未显示目标条；定点核 06-26 版本公告、模型卡和论文 v1／v2 | 已检查 | 权重有访问 gate，未下载。作者公开范围为版本证据 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 直取 429，sitemap 同样。Web 可见官方目录，辅以限定时窗的作者搜索 | 受阻 | 现行页无法给完整当周切片，该周无新增结论，需当时官方目录或具名原件 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 的 Research 日期段 2024-12-02→2025-09-16 | 已检查 | 可见历史边界没有新机制 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 历史可见条目，区分非技术的人事消息与研究 | 已检查 | 无具名机制 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 的公开可见末端与 06-22～28 | 受阻 | 当前目录无法复原历史分页，仅需同时段候选原件 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 属后续成立机构的资料 | 不适用 | 此入口晚于时窗 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 可见技术文最早 09-10 | 受阻 | 无可核当窗技术列表，待实际原件定点恢复 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 05-20 PCCL→06-23 SYNTHETIC-2→07-10 同名数据集 | 已检查 | 分开两个同族事件，论证权限限具名原件 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-17 ALE-Bench→06-23 RLT→07-01 AB-MCTS；读 RLT 原论文首公告与当时 GitHub 的六个提交 | 已检查 | 06-11 论文不重复计，本窗为实际工具与复现工件 |
| SRC-RECURSIVE | [Stories](https://www.recursive.com/) 公开所见为后发机构记录 | 不适用 | 入口晚于时窗 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 与 [Updates](https://www.mindlab.im/updates) 核可见目录起点并查目标周限定主题 | 受阻 | 晚期目录不能复原该周历史 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 的 04-21 MAGI-1／MagiAttention，查两个 GitHub release 列表及 MagiAttention 精确 tag | 已检查 | v1.0.2 annotated tag UTC 05-28T08:34:30，发布列表亦 05-28。README 的 June 月份标签不改归属 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 可读最早一侧 2025-09-30 | 受阻 | 目标窗历史原档欠缺，后发 EverCore 不倒填 |
| SRC-METR | [Research](https://metr.org/research/) 06-05→06-27→07-10；[Updates](https://metr.org/blog/) 另有 06-27 透明度稿，定点核两份 | 已检查 | 采用公开聚合与判定条件，透明度初稿不足以支持部署机制 |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2)，PyPI torch 2.7.1→2.8.0 | 已检查 | 前后版本分属 06-05 与 08-06／07，本窗无独立发行 |
| SRC-MEGATRON-LM | [Releases 第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4)，core 0.12.1→0.13.0rc0→0.13.0rc2，精确 tag 与前版差分 | 已检查 | 预览的混合模型 context layout 新增，见技术证据 |
| SRC-DEEPSPEED | [Releases 第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3)，v0.17.1 06-10→v0.17.2 07-08 | 已检查 | 本窗仅复用对应 Daily 定点，官方发布未新增 |
| SRC-VERL | [Releases 第 1 页](https://github.com/verl-project/verl/releases?page=1)，0.4.0 与 0.5.0 之间 0.4.1，PyPI、#2125、#1948 | 已检查 | 延续 W23 0.4 家族，仅审存储及实验性工具接口新边界 |
| SRC-VLLM | [Releases 第 5 页](https://github.com/vllm-project/vllm/releases?page=5)，0.9.1 06-11→0.9.2rc1 07-04，PyPI 同核 | 已检查 | 发布无新增，具名 Daily PR 已沿原记录 |
| SRC-SGLANG | [Releases 第 4～5 页](https://github.com/sgl-project/sglang/releases?page=5)，0.4.8 正式包 06-24、GitHub 06-25、post1 06-26 exact diff | 已检查 | 不把 SGLang 与 FlashInfer 的宿主架构条件混用 |
| SRC-TRITON-LANGUAGE | [Releases 第 1 页](https://github.com/triton-lang/triton/releases?page=1)，上界 07-31 v3.4.0，查官方公开包 | 已检查 | 本窗无对应发布 |
| SRC-FLASHINFER | [Releases 第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36)，v0.2.6.post1 06-07→v0.2.7 07-01，以及 SGLang 的宿主采用证据 | 已检查 | 下游集成不代替本窗独立首发 |
| SRC-NCCL | [官方 2.27.5 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-5.html) 与 PyPI，本窗窗口含 06-26 包，精确 tag 指向 `3ea7eed` | 已检查 | 官方 GitHub Releases 归档不能单独复原包的首次可得 |
| SRC-HF-TRANSFORMERS | [Releases 第 8 页](https://github.com/huggingface/transformers/releases?page=8)，识别 4.52.4 Kyutai preview 与 4.53.0 stable 的兼容变化 | 已检查 | 两者共有模型工件，不重复评分，Gemma 3n 精确代码的原日证据继续有效 |
| SRC-KSERVE | [Releases 第 2～3 页](https://github.com/kserve/kserve/releases?page=3)，0.15.2 05-27→0.16.0-rc0 09-15 | 已检查 | 本窗无新宿主版本，Gateway 另记 |
| SRC-RAY | [Releases 第 3 页](https://github.com/ray-project/ray/releases?page=3)，2.47.1 06-19→2.48.0 07-19 | 已检查 | PyPI 与前周 exact 范围不重复 |
| SRC-MCP | [Releases 第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1)，2025-06-18 规格发布的 GitHub 事件为 06-19 北京时间，下一 RC 为 11 月 | 已检查 | 本周 verl 宿主接入与 MCP 规格首发分账 |
| SRC-TENSORRT-LLM | [Releases 第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8)，0.20.0→1.0.0rc0→1.0.0rc1，原件/包与 #5312、#4467 | 已检查 | 预览的默认后端、MLA graph 适配，Daily 06-28 后来 PR 不反归 rc0 |
| SRC-GATEWAY-INFERENCE | 候选依赖触发，查 [v0.4.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.4.0)、#752/#768/#761 与 0.3.0 家族时序，06-23T04:32:12Z | 已检查 | v0.4.0 起的 plugin 接口和 prefix 选择，保现有 gateway 与 launcher 版本边界 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases?page=7) | 同族后续查 0.3.0 06-06→0.3.1 07-02 | 已检查 | 本窗无新发行 |

## 3. 候选与判断

本表只列当周新增审阅。已验收的 [Daily 事件、证据和 Books](./_sources/DAILY_REUSE.md)沿日级记录，论文首次公开和重要版本仍区分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DualTHOR](https://arxiv.org/html/2506.16012v1) | 2025-06-23 | 让低层技能失败分支直接约束规划与重试的验收。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [SparseLoRA](https://arxiv.org/html/2506.16500v1) | 2025-06-23 | 训练按激活选择冻结基座的部分通道，适配支路维持 dense。2 + 2 + 2 = 6 | 标准完成 | 仅报告：匹配任务和硬件下的冻结主支路选择与索引成本 |
| [TabArena](https://arxiv.org/html/2506.16791v1) | 2025-06-23 | 表格评价按版本保数据、调参、组合模型及时间预算。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Tower+](https://arxiv.org/html/2506.17080v1) | 2025-06-23 | 对翻译和一般能力分别检查四阶段训练的适用边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：翻译训练与通用能力回归限原模型和语言 |
| [MEXA](https://arxiv.org/html/2506.17113v1) | 2025-06-23 | 按可用模态和任务挑专家，以文字证据交独立聚合者。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Prime SYNTHETIC-2](https://www.primeintellect.ai/blog/synthetic-2) | 2025-06-23 | 跨站流水以激活前送、采样 token 回传与校验组织合成数据。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps) |
| [Sakana RLT 材料开放](https://sakana.ai/rlt/) | 2025-06-23 | 重要修订，既有 RLT 的 teacher/student 训练配置和代码可得，不重复评分。 | 深入完成 | 仅报告：提供可复查训练入口，机制已有原日报 |
| [Gateway Inference Extension v0.4.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.4.0) | 2025-06-23 | EPP 从单一路径扩展为过滤、评分与挑选的模块组合。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY` [对应章节](../../../../books/part-06-ai-infrastructure/62-gateway.md) |
| [AggTruth](https://arxiv.org/html/2506.18628v1) | 2025-06-24 | 将上下文注意按 passage 聚合并与预测 token 对齐，用作事实检测代理。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值) |
| [ParallelPrompt](https://arxiv.org/html/2506.18728v1) | 2025-06-24 | 先声明可分任务与共同依赖，按单查询量 wall-clock 和语义保真。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [对应章节](../../../../books/part-07-agent/79-planning.md#依赖并行与-critical-path) |
| [CACE](https://arxiv.org/html/2506.18796v1) | 2025-06-24 | 以模型载入代价和任务紧迫性改变共享 accelerator 上的驱逐对象。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用单节点四 accelerator 上的模型驱逐效果 |
| [Understanding Software Engineering Agents](https://arxiv.org/html/2506.18824v1) | 2025-06-24 | 分开观察文字计划、实际工具事件与结果，测试失配与任务终态。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) |
| [STU-PID](https://arxiv.org/html/2506.18831v1) | 2025-06-24 | 从 chunk 冗余估计反馈调节 activation steering 的强度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受具名数学基座、冗余分类器和 chunk 粒度约束 |
| [Vision as a Dialect](https://arxiv.org/html/2506.18898v1) | 2025-06-24 | 文本词表投影视觉码本，专用 de-tokenizer 负责局部细节。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [SGLang 0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) | 2025-06-24 | OpenAI 兼容实现迁移模块并补具体 Blackwell 与 P/D 版本边界。2 + 2 + 2 = 6 | 深入完成 | 仅报告：明确直接 import 与运行工件的具体兼容 |
| [HOLA](https://arxiv.org/html/2506.18952v1) | 2025-06-25 | 对具名端侧组合分别评价近似解码、检索和适配代价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：熵阈值与 RAG 的具名组合对照 |
| [SAGE](https://arxiv.org/html/2506.19783v1) | 2025-06-25 | 给定改写策略与相对 credit 抑制复制原查询的训练捷径。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [对应章节](../../../../books/part-07-agent/76-rag.md) |
| [Data Analysis Agent Empirical Study](https://arxiv.org/html/2506.19794v1) | 2025-06-25 | 用数据干扰及交互轮数拆解规划与代码执行边界。2 + 1 + 2 = 5 | 标准完成 | 仅报告：只支持固定基座和两套数据的规划／预算反侧 |
| [KnowRL](https://arxiv.org/html/2506.19807v1) | 2025-06-25 | 把可核主张奖励和最终答案正确分开训练。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [对应章节](../../../../books/part-04-training-system/33-grpo.md) |
| [TensorRT-LLM 1.0.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc0) | 2025-06-25 | 顶层 LLM 默认切 PyTorch，保留显式 TensorRT，MLA 有条件捕获。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#backend-choice-必须携带-previous-backend-state) |
| [WattsOnAI](https://arxiv.org/html/2506.20535v1) | 2025-06-26 | 对齐实际任务时段的多设备计量，碳强度另记估算。2 + 1 + 2 = 5 | 标准完成 | 仅报告：采样时钟和归一口径的原型证据 |
| [FLUX.1 Kontext dev 权重](https://bfl.ai/blog/flux-1-kontext-dev) | 2025-06-26 | 开放 dev 工件与量化变体改变既有家族部署，重要修订不重复评分。 | 深入完成 | 仅报告：权重和 Blackwell 工件的可得性 |
| [NCCL 2.27.5](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-5.html) | 2025-06-26 | GB200 的多个 communicator 通过 ring 与 NIC/GPU 分配减少资源冲突。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [对应章节](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Discovery Spaces](https://arxiv.org/html/2506.21467v1) | 2025-06-27 | 可运行状态与测量资产可复用，迁移前用代表子空间比对。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [METR DeepSeek and Qwen evaluation](https://metr.org/evaluations/deepseek-qwen-report/) | 2025-06-27 | 将名义共用脚手架下的实际预算与无效尝试单列，限定 horizon 比较。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Transformers 4.53.0](https://github.com/huggingface/transformers/releases/tag/v4.53.0) | 2025-06-27 | mask 分派与默认 dtype 改变客户端兼容契约。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [对应章节](../../../../books/part-02-model/14-self-attention.md) |
| [verl v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) | 2025-06-27 | 改变 dist-checkpoint 磁盘布局及实验 MCP 接入，重要修订不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [对应章节](../../../../books/part-04-training-system/40-megatron.md#distributed-checkpoint-是并行组合的反向映射) |
| [Megatron Core 0.13.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc0) | 2025-06-28 | Mamba 卷积和扫描暂用每 head 完整序列，前后换 layout。2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-MEGATRON` [Ch40 · Sequence 与 Context Parallel](../../../../books/part-04-training-system/40-megatron.md#sequence-与-context-parallel-的组合边界) |

## 4. 证据与知识整合

[Project Vend](../../06/29/README.md#anthropicandonproject-vend-第一期)的实际环境证据按 06-28 自然日沿用。端侧 Gemini Robotics 在 [06-24 原 Daily](../../06/25/README.md#gemini-robotics-on-device)已审。Gemma 3n [本窗合并的代码](../../06/27/README.md#gemma-3n-transformers-support)和权重日期证据分账。Ch36 的 [PAT](../../06/27/README.md#pat-a-new-algorithm-for-all-gather-and-reduce-scatter-operations-at-scale)沿 Daily 确定的写后边界。NCCL 2.27.5 的物理路径映射和 PAT 的聚合轮次各回答不同问题。

### [DualTHOR](https://arxiv.org/html/2506.16012v1)

New #177。§§3.3–3.4、4.1–4.4、Table 3 把对象约束、低层技能失败和规划器重试拆开。三个指定技能失败条件对比可见方案效果随环境而退，分双臂必需、可选及单臂任务。概率是模拟器测试设计，356 任务和两种机器人条件不授物理转移或真机安全。

### [SparseLoRA](https://arxiv.org/html/2506.16500v1)

New #384。§§3.1–3.3、4.2–4.3、A.7 以离线 SVD 构造打分，按 batch 激活改变冻结基座参与计算的通道。主支路可稀疏，低秩适配支路保持 dense。实测墙钟与等 FLOP 曲线分别评价，Table 5 的 LLaMA2-7B HumanEval 有退步。每层敏感性以及预测、索引开销限制替换。

### [TabArena](https://arxiv.org/html/2506.16791v1)

New #514。§§2.1–2.3 及结果讨论把模型包、数据 splits、搜索预算和 ensemble 后处理锁在版本内，直接比较调参和组合的成本与质量。51 个标记数据集的 v0.1 是中小型 IID 表格预测工作负载，既定榜历史不被下一版本结果静默覆盖。

### [Tower+](https://arxiv.org/html/2506.17080v1)

New #639。§§2–4、Table 1、阶段消融。CPT、SFT、偏好学习和规则奖励分别用于翻译及一般能力，作者同时测翻译、指令和一般任务。模型尺度、基座与可验规则一起限定结果；训练覆盖 27 语言不等所有语言和每阶段质量都经过同样对照。

### [MEXA](https://arxiv.org/html/2506.17113v1)

New #652。§§3.2、4.1–4.4 和限制。按问题与可用模态选专家，将输出的文字表示交一个聚合者。Video-MMMU、MMAU 和 SQA3D 加上 router/aggregator 局部消融支撑部署分工，专家和运行配置变化影响归因。模型借用生成的文字不具有原观测效力。非报告域的实验不采用。

### [Prime SYNTHETIC-2](https://www.primeintellect.ai/blog/synthetic-2)

异构流水推理的 forward 激活逐段传，终段采样 token 回首段，异步 microbatch 用于填流水空隙。公开题目与验证任务类型。TOPLOC v2 作者描述抽样校验与失败分段复核，整组成功无法单独认证各节点诚实。难度 pass@k 绑定代理和 verifier，规则结果与偏好用例分证。07-10 才是正式四百万 trace 公开。 [后续事件](https://www.primeintellect.ai/blog/synthetic-2-release)

### [Sakana RLT 材料开放](https://sakana.ai/rlt/)

论文 exact v1 已于 06-11 公告，并在 Daily 06-12 验收。作者公告链接实现，截至公告的可见 GitHub 树提供 teacher logprob/KL reward、GRPO 训练器与评估依赖。仓库创建和 Git 提交自身不等公开时间。未复训或验证权重。 [当时树](https://github.com/SakanaAI/RLT/tree/86a3f5c78ff2) · [已有 Daily](../../06/12/README.md#reinforcement-learning-teachers-of-test-time-scaling)

### [Gateway Inference Extension v0.4.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.4.0)

该版将 EPP 调度拆为 filter/scorer/picker，能按就绪、缓存估计等信号决策，加入 prefix-cache 选择插件与初始 conformance。#761 在协议提案中描述可选多个 fallback endpoints，和实际选点路径分开。Gateway 的 HTTPRoute 仍定后端对象，pod 选择权只在候选池内。共享缓存存在与可用健康端点须分别见证，release 的泛化 tail latency 不采。 [#752](https://github.com/kubernetes-sigs/gateway-api-inference-extension/pull/752) · [#768](https://github.com/kubernetes-sigs/gateway-api-inference-extension/pull/768) · [#761](https://github.com/kubernetes-sigs/gateway-api-inference-extension/pull/761)

### [AggTruth](https://arxiv.org/html/2506.18628v1)

§§3.1–3.4、4.1–4.3 和 §5。按输入 passage 聚合注意权重，并对齐真正预测该 token 的时点，用受训分类器把上下文注意作为检测代理。Natural Questions 与摘要分别作同任务／跨任务，训练分割做五折，输出用 greedy，自动标签与头选择共同限制外推。代理判别有用，单看头注意不能认证事实。

### [ParallelPrompt](https://arxiv.org/html/2506.18728v1)

§§3.1–3.3、4.1–4.3。把 prompt 准备为模板、共用上下文和各独立迭代输入，只有依赖关系成立时并行。Claude 3.5 抽结构，GPT-4-1106 执行，GPT-4o 判语义，分别测 wall-clock 与语义保真。重复生成与需要共享踪迹的任务有不同质量，抽取与合并成本、API 并发和判分偏差不能省略。

### [CACE](https://arxiv.org/html/2506.18796v1)

§§IV–VI。驱逐对象是代码模型和其重新载入代价，按编程语言流量、时间偏好、装载与任务紧迫性选中牺牲对象。四个 48GB accelerator 的单节点 vLLM 和三种构造需求中，工作负载不同使 TTFT 和 E2E 效用不同；对照有去除各因子的消融。每模型单活跃实例，其流量和设备条件限制共享多副本外推。

### [Understanding Software Engineering Agents](https://arxiv.org/html/2506.18824v1)

§§II–IV。用 RepairAgent、AutoCodeRover 与 OpenHands 的轨迹，将文字计划、实际工具调用及结果分别标注并和修补成功比较。原作者三套评测及轨迹采样边界不同，语言注释能露出失配，不能认证工具行动的因果效果或内部动机。

### [STU-PID](https://arxiv.org/html/2506.18831v1)

§§3.2–3.3、4–6。按 chunk 从基模状态估计冗余，再把误差送给 PID 调整 activation steering。离线仍需冗余分类器和 steering 向量，在线对照在指定数学基座和 chunk 间隔，其额外状态读取／分类需要计费。减 token 的结果有限，不能授控制稳定或在线排队延迟。

### [Vision as a Dialect](https://arxiv.org/html/2506.18898v1)

§§3.1–3.4、4.3–4.4。把语言词表投影成图像码本，使视觉 token 更贴近可共享语义，图像输出仍交专用 de-tokenizer 并带尺度和低层细节再建。多任务对照绑定码本训练、数据与 de-tokenizer；语义对齐不能保证像素可逆。

### [SGLang 0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8)

首个 PyPI wheel UTC 06-24T06:14:45，GitHub tag 页 UTC 06-24T18:43:35。OpenAI 兼容协议定义移到 `srt.entrypoints.openai`，旧直接 import 是实际迁移面。DeepSeek-R1 FP4 + MTP 限 Blackwell，依 FlashInfer NVFP4 MoE，文中 B200 1k/1k、batch 16 不推广。post1 06-26 exact 35 patches 见 第 3 个补丁的 Mooncake 批量 transfer 和提前 NIXL KV 注册，P/D 传输兼容权仅限标记版本。 [PyPI](https://pypi.org/pypi/sglang/0.4.8/json) · [精确协议](https://github.com/sgl-project/sglang/blob/v0.4.8/python/sglang/srt/entrypoints/openai/protocol.py) · [post1 差分](https://github.com/sgl-project/sglang/compare/v0.4.8...v0.4.8.post1)

### [HOLA](https://arxiv.org/html/2506.18952v1)

§§3.1–3.3、4、5.1–5.3 和限制。作者把 entropy-aware speculative verification、按问调整检索/上下文、低成本适配组合用于受限部署。其多组件移除表只提供具名模型任务的质量与成本落差，不把熵阈值接受称为 exact sampling，也不把端侧作者对照外推真实并发。

### [SAGE](https://arxiv.org/html/2506.19783v1)

§§3.2–3.5、4.1–4.3、5.3。将专家给定改写模式变成候选，按批及策略分组分配相对信号，原查询重述的训练捷径用显式改写约束抑制。BGE retriever 与 HotpotQA 等受测人口限局部排名，原查询本来最优时强迫改写也会损失，须保原查询回退。

### [Data Analysis Agent Empirical Study](https://arxiv.org/html/2506.19794v1)

§§3.1–3.2、4.1–4.3、5。对数据理解、代码能力与策略规划分置测试，额外干扰输入和交互轮数改变完成率。Qwen 7B 家族、DiscoveryBench 与 QRData 提供有限设计对照，不能从同作业中的介入归因开放模型总体能力。

### [KnowRL](https://arxiv.org/html/2506.19807v1)

§§3.1–3.3、4.1–4.4。轨迹内事实被拆为外部快照可验证的原子主张，回答正确性依然单独进入优化。Wiki 版本、处理不可检索主张的选择与验证器错误均限制奖励。多基准中有相对 SFT 或直接生成退步，不能把两类奖励都提高写成保证。

### [TensorRT-LLM 1.0.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc0)

#5312 顶层 `LLM` 默认选择 PyTorch 后端，TensorRT 路径仍可显式选择，旧 0.20 已有 PyTorch。#4467 将 MLA inplace 跨图边界纳入 piecewise CUDA Graph，仍受 shape 和资源 set 约束。#5246 显式资源管理类型且只按 preview 适配证据；#5285 的专门路径纠错不能推出普遍确定性。 [#5312](https://github.com/NVIDIA/TensorRT-LLM/pull/5312) · [#4467](https://github.com/NVIDIA/TensorRT-LLM/pull/4467) · [#5246](https://github.com/NVIDIA/TensorRT-LLM/pull/5246)

### [WattsOnAI](https://arxiv.org/html/2506.20535v1)

方法把 NVML／RAPL 等采样对齐实际任务区间，区分功率采样、累计能量、碳强度估算及部署计量盲区。原型报告开销只限该调用频率与设备组合，相关性分析不能当成工作阶段能耗因果。未测机房 PUE 与 embodied 度量不合并。

### [FLUX.1 Kontext dev 权重](https://bfl.ai/blog/flux-1-kontext-dev)

W22 既有 05-29 pro／实验 max API 与 dev private beta。本窗原厂开放 dev 权重，并宣布 Blackwell TensorRT BF16／FP8／FP4 工件。模型卡的授权确认 gate 仍可见。精确 v1 在同期官方 New 06-23 #48。它与 W22 先行 PDF 的 reference-latent 机制相同。v1／v2 HTML 所核科学正文和评价不变，论文到达不重复采用。NVIDIA 07-02 量化技术稿窗外。 [前次发布](../2025-W22/README.md#flux1-kontext) · [作者模型卡](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev) · [v2](https://arxiv.org/html/2506.15742v2)

### [NCCL 2.27.5](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-5.html)

官方包与 notes 证实 GB200 交替 ring 方向和 NIC→GPU 绑定以减少 communicator 争同一路径，DGX B200 调整 graph search 的带宽输入。还单列 GDR 禁用时的 C2C 探测、MNNVL 的 PXN 修复，以及 Blackwell CUDA 12.8 FP8 symmetric kernel 特定支持。6 月 18 commit 时间不是公开包时间。Ring 映射只授具名机型和拓扑，无独立吞吐复现。 [官方 tag](https://github.com/NVIDIA/nccl/tree/v2.27.5-1) · [PyPI 工件](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.5/json)

### [Discovery Spaces](https://arxiv.org/html/2506.21467v1)

§§III–V。持久化可跑／不可跑配置和实际测量；优化算法可复用历史，跨配置域须先做代表子空间的测试匹配。Ray Tune 三算法和三类 workload 用分位阈值与测量开销分账，低样本、软硬件版本及 SLO 漂移仍需真测。

### [METR DeepSeek and Qwen evaluation](https://metr.org/evaluations/deepseek-qwen-report/)

六模型名义共用 Triframe，实际脚手架细节、温度及 2M／8M token 上界不同。HCAST/RE-Bench 131 tasks × 8／模型，监控复看后的无效尝试按 0。整体 50% horizon 纳入 SWAA，token-budget Figure 6 不含 SWAA。有限 elicitation 和 API 稳定度限制模型对比。只采防御性聚合。

### [Transformers 4.53.0](https://github.com/huggingface/transformers/releases/tag/v4.53.0)

#37866 统一受支持 attention 后端 masking 推导的接口，并把 padding、cache position、窗口条件交给相应 mask 函数。#38882 使 pipeline 的 dtype 默认随 config／模型解析以 auto 表达，运行仍要验目标 device。4.52.4 Kyutai preview 06-25 同属下一稳定版模型接入，Mimi 离散音频流与 Moshi-like decoder 只作工件事实，Gemma 3n 代码沿 Daily。 [#37866](https://github.com/huggingface/transformers/pull/37866) · [#38882](https://github.com/huggingface/transformers/pull/38882) · [Kyutai preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-Kyutai-STT-preview)

### [verl v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1)

#2125 切换到 MCore distributed checkpoint，磁盘 layout 和管理器参数改变，异步保存还须完成同步才消费。#1948 把 MCP 工具作为 SGLang rollout 的独立工具会话接入，不把支持客户端 schema 推为任意远端权限或多轮 policy 质量。只看精确 tag、checkpoint 和工具接口。 [#2125](https://github.com/verl-project/verl/pull/2125) · [#1948](https://github.com/verl-project/verl/pull/1948)

### [Megatron Core 0.13.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc0)

PyPI 06-27T16:35:16.575065Z 和 GitHub 16:39:14Z 均归次日。精确 changelog 只有混合模型 CP 一项。比较 0.12.1→rc0 的 Mamba !2276（312 补丁中 #286），转置 CP 序列片到 head 片并恢复 Attention 时序，中间运行需要原时间顺序的 conv/scan，结束反向转置。B/C 局部组少于 CP 时有复制，受两种整除约束，CP=1 无额外换位。只采用静态 exact code 与版本测试配置。 [精确代码](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.13.0rc0/megatron/core/ssm/mamba_context_parallel.py) · [tagged changelog](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.13.0rc0/CHANGELOG.md)


## 5. 缺口与下一步

以下为本窗终态保留项，不支持候选的正面证据、Books 或无遗漏断言；仅在取得相应原件或授权时定点重开。

- 七份 [Daily](./_sources/DAILY_REUSE.md)的限定范围与实际停止继续生效。混元整源、指定 Google OpenReview 同族未查。各原报告欠缺的日期与证明只在有新作者原件时重开。
- [周级机构记录](./_sources/WEEKLY_ORG.md)里的 Ai2 Papers、Physical Intelligence、Reflection、Thinking Machines、Mind Lab、EverMind 欠目标时段可恢复的档案。保留外部缺口，后发网站材料限当前可见日，不据此补造本窗发布。
- [具名旧稿差额](./_sources/ARCHIVE_DELTA.md)记录已停止的敏感操作机制与 CoMind 范围关闭。W25 交接的十三条经 06-23 官方 New 核日，当中四件沿日级已验收，两件维持日级排除，五件写入本次，两件初筛关闭。窗外五个 arXiv 版本交真实 06-30／07-01 归属，只在 W27 定点处理。

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/weekly_projects`。
结论：通过

复核了七个独立 Daily 的窗界与沿用约束、周级发布与工件时间、全部 28 个新增候选的原件和 Books 处置。抽核 CoMind 的范围排除、具名防御性边界、Juneteenth 后首个公告的保留和排除、Black Forest Labs 早稿和精确主类公告。样本以外普通排除沿既有日级记录。本周五项晚公告按当时材料交 W27 后，均已同 W27 对应 Daily 核到同身份。

- 交接中的 13 个 June 23 New 条目按原榜复算，4 项采用原日报、2 项维持原排除、5 项补入、2 项读具名依据后关闭。HOLA 的 06-25 主类条目和前一日缺证分别核过。Physical Intelligence 和 Ai2 Papers 的缺段独立保留，未用主题搜索补写全量覆盖。
- 确认 P/D 的候选筛选、卡和版本兼容各自有依据。06-26 FLUX.1 dev 以可用工件增量为准，NCCL 的拓扑行为限定 GB200 和原包；Gateway 多回退保留为提案。Prime 和 METR 的发布阶段、评价范围、无效尝试和预算口径已分开。
- Ch40 写后复核实际一段 diff 与相邻章节，核 rc0 的 pre/post 布局、CP=1 路径和 B/C 局部组状态。原索引对象 2243cf2a97c0ea925f8988be9a801c0e27dd3ee9 保持一致。未运行 GPU 实验。

V3 报告校验、Markdown 内链及锚点、工作树与暂存区差异的空白检查通过。
