# Weekly Research — 2025-W13

**规范：** V3
**窗口：** 2025-03-23 ～ 2025-03-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T11:17:39+08:00

## 1. 结论

本周源可支持三条彼此不同的工程变化：调度计划与执行资格分离、prefill/decode 的状态交接和实际 kernel 组合、工具协议的传输代际和 SDK 接收处理分离。发布时间、包上传和 tag 不是同一个时钟。论文侧重点是改动一个系统选择之后还能否与原基线比较：FFN 串行变并行不是等价算子替换，视频生成评分的相关性也不是逐项正确，Flow Matching 的早步禁用有实际反例。

已复用七份完成的 Daily，以身份和精确 ID 跨日去重；§3 的 25 个家族已完成独立核验。Ch17、Ch56、Ch24、Ch83 各一段一注，实际写后复核均通过。初检发现的 CoMP 证据列名和日期表排版已定点复验，见 [§6](#6-复核)。旧稿只作具名线索，日期与筛选均未继承。

## 2. 来源覆盖

每日入口与日级证据见 [03-24～03-30 逐份回执](_sources/DAILY_REUSE.md)；[周源时间与实际入口](_sources/WEEKLY_SOURCES.md) 保留原链接、历史页停点和发行双时钟。[旧稿 ID 恢复](_sources/LEGACY_DATES.md) 是具名补检，不代 arXiv 分类覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日报；0327 窗 Agents SDK v0.0.7、图像生成/产品边界按日级记录。 | 已检查 | 产品页不代模型训练证据。 |
| SRC-ANTHROPIC | 日报 Research/News 近窗；Tracing 03-27、Economic Index 03-28。 | 受阻 | 较早 03-23/24 Research 部分只有历史卡；有正文家族不重报。 |
| SRC-GOOGLE-AI | DeepMind 与 Research Blog 日级近窗，Gemini 2.5、Gemma 3、Apps 开放分别走原记录。 | 受阻 | Research Pubs 没有完整历史逐日刊卡。 |
| SRC-META-AI | 日级 p9 与 Blog 等历史快照，Cornerstone 只据官稿，不当模型技术新证据。 | 受阻 | 旧 FAIR 逐日公开论文目录仍缺。 |
| SRC-QWEN | 日级俩 VL 家族／Omni／QVQ 原记录。 | 已检查 | Omni 早期资产需可验证公开时标，固定页面不证明当日可读。 |
| SRC-DEEPSEEK | 日级官方及具名 0324 API/自托管路径。 | 受阻 | 模板与当时公开部署不能用较晚资产倒推。 |
| SRC-MOONSHOT | 复用日级 Platform Blog 和 GitHub 具名切片。 | 受阻 | 历史档不是全日清单。 |
| SRC-TENCENT-HUNYUAN | 日级用户暂停一路照用，未访问或替代。 | 受阻 | 只在用户解除暂停后定点重开。 |
| SRC-ZAI | 复用日级 Research 与原项目记录。 | 受阻 | 无可靠逐日历史页。 |
| SRC-BYTEDANCE-SEED | 日报官方 Papers/Blog 具名日期边界；不重扫。 | 已检查 | 按日级实际观察范围。 |
| SRC-BAIDU-ERNIE | 日级技术 Blog/Repo 可见范围。 | 受阻 | 可日期定位的历史资料不完整。 |
| SRC-XIAOMI-MIMO | 日级当前入口与最早可定日后续公开边界。 | 不适用 | 不借晚于目标窗的项目发布回补。 |
| SRC-MINIMAX | 复用日级博客、项目切片和受限停点。 | 受阻 | 旧目录不能逐日追溯。 |
| SRC-ARXIV | 七日来源记录与去重；按具名旧稿核 v1，不按提交字段取公开日；没有 Catchup 或重跑。 | 受阻 | 北京 03-27 CL/AI 起始分页、RO 尾 9、PF 独立原榜未恢复。 |
| SRC-MISTRAL | News 03-17 Small 3.1 → 04-09 RAG judge。 | 已检查 | 无本窗目录项。 |
| SRC-AI2 | Papers 年级及 Blog 03-26 Paper Finder 原件。 | 受阻 | Papers 目标旧偏移页未恢复。 |
| SRC-BLACK-FOREST-LABS | Research/Blog，从可见后续技术归档回查，拿到 05-29 Kontext。 | 受阻 | 未取得同期历史页。 |
| SRC-PHYSICAL-INTELLIGENCE | 主页 02-26 与 04-22 研究记录相邻。 | 已检查 | 本窗目录无。 |
| SRC-WORLD-LABS | Research 2024-12-02 与 2025-09-16 相邻，另读 News 段。 | 已检查 | 当前官方可见目录范围。 |
| SRC-SSI | Updates 三件公告，跨 2024-09 与 2025-07。 | 已检查 | 本窗无技术材料。 |
| SRC-REFLECTION-AI | Blog、News 和限定 03-23～29 线索。 | 受阻 | 早期历史层未恢复。 |
| SRC-AMI-LABS | Updates、主页公开启动 2026-03。 | 不适用 | 入口较晚。 |
| SRC-THINKING-MACHINES | Connectionism 可见早期研究到 2025-09。 | 受阻 | 不能因博客较晚证明组织未公开。 |
| SRC-PRIME-INTELLECT | Blog 02-28 与 04-15 相邻，另核 02-20 SYNTHETIC。 | 已检查 | 本窗无目录项。 |
| SRC-SAKANA-AI | Blog 03-21→04-01；03-24 公告类排除；AI Scientist-v2 的原帖更新定在 04-07。 | 已检查 | 有界目录，不展开风险公告，非全 GitHub。 |
| SRC-RECURSIVE | 主页历史公开启动 2026-05、研究始于 2026-06。 | 不适用 | 窗口内该版研究入口未见。 |
| SRC-MIND-LAB | 官网 Updates 最早可见 2025-12，另核 Publications 入口。 | 受阻 | 缺同期；只排除可确认更晚的内容。 |
| SRC-SAND-AI | 官 Research、MAGI-1／MagiAttention 可见最早为 04-21。 | 受阻 | 排除具名晚事件，不推组织当时无其它发布。 |
| SRC-EVERMIND | EverMind 官方、EverMemOS v1 只恢复较晚内容。 | 受阻 | 无本窗目录，记录日期不前推。 |
| SRC-METR | Research 03-19 Horizon 与 04-04 Claude 3.7 测评之间。 | 已检查 | 不重报之前评估。 |
| SRC-PYTORCH | GitHub Releases 与包索引，2.6→2.7。 | 已检查 | 不把 nightly 当稳定版本。 |
| SRC-MEGATRON-LM | #1404 有早期 preview、03-30 官方宣告 dc385c7 归入主线；committedDate BJT 03-23。 | 受阻 | 需实际公开 merge 事件或可读制品，不能用提交时间作为首公开。 |
| SRC-DEEPSPEED | 0.16.5 release/sdist 03-28；限定 AutoTP 与 compile。 | 已检查 | 不称新 TP 算法，编译补丁不推全栈生产。 |
| SRC-VERL | 0.3.0.post0 GitHub、PyPI 都在 03-30。 | 已检查 | 不移动归属。 |
| SRC-VLLM | 0.8.2 release 03-24、PyPI 03-26；查固定 tag。 | 已检查 | 不宣称全矩阵兼容或性能。 |
| SRC-SGLANG | 0.4.4 两 post 标签及 PyPI 03-27／29；三个 wheel 对比。 | 已检查 | tag 不是独立 release，无运行测试。 |
| SRC-TRITON-LANGUAGE | Releases 和 PyPI 3.2 正式版→3.3 正式版。 | 已检查 | 非逐日 commit。 |
| SRC-FLASHINFER | 0.2.4 Release 03-29、PyPI 03-30，POD 源码与 AOT 排除。 | 已检查 | 不倒推窗内制品。 |
| SRC-NCCL | GitHub 标签与 nvidia-nccl-cu12 分发两端，详见周源。 | 已检查 | 2.26.2 与 2.26.5 可核时钟均窗外，标签日期不重定义分发。 |
| SRC-HF-TRANSFORMERS | 4.50.1／.2／.3 的 Releases、PyPI、具体修复。 | 已检查 | 以差分为限，不扫所有修复。 |
| SRC-KSERVE | GitHub 0.15.0-rc1 03-08 与稳定 v0.15.0 03-31。 | 已检查 | 近窗两端均窗外。 |
| SRC-RAY | 2.44.1 03-28，官方明确相对 2.44.0 无行为差异。 | 已检查 | 已排除，不能从 sdist 修订推运行机制。 |
| SRC-MCP | 03-26 规范、SDK 1.6.0 03-28，精确规范及代码、另核 SDK 1.8.0。 | 已检查 | 规范已发布不等 SDK 已实现，未测互通。 |
| SRC-MLCOMMONS | MLPerf Inference v5.0 规则与结果时标，后者 04-02。 | 已检查 | 不进入本窗成绩。 |
| SRC-OPENREVIEW | ICLR proceedings 和日级已知具名论文，不扩成会议批审。 | 受阻 | AdaWorld／Collab／QuestBench 等原 note 的可见性保留。 |
| SRC-TENSORRT-LLM | 确认 03-26 dev 包及 05-09 稳定版。 | 受阻 | dev 无确版关键机制回执，不从早期版本号倒引稳定 Release。 |
| SRC-STANFORD-CRFM | 无 HELM 新轮次被具体候选依赖。 | 未触发 | 无。 |
| SRC-LM-EVAL-HARNESS | 未指向需要跨版复查的 harness。 | 未触发 | 无。 |
| SRC-MLSYS | 没有拟采用材料需要同期正式会议批次。 | 未触发 | 无。 |
| SRC-USENIX | 没有 W13 具名来源依赖该论文批次。 | 未触发 | 无。 |
| SRC-JAX | 已见 0.5.3 在邻近窗外，未见 W13 新编译变更线索。 | 未触发 | 无。 |
| SRC-LLAMA-CPP | 本周没有待证 llama.cpp 端侧质量或执行新增。 | 未触发 | 无。 |
| SRC-TORCHTITAN | 未见训练产物依赖本周 TorchTitan 发布。 | 未触发 | 无。 |
| SRC-KUBEFLOW | 无新训练控制线索。 | 未触发 | 无。 |
| SRC-LLM-D | 没有候选需要该服务接口。 | 未触发 | 无。 |
| SRC-GATEWAY-INFERENCE | 没有本周 gateway controller 交接原件。 | 未触发 | 无。 |
| SRC-KUEUE | 不由 GPU/执行批次公平性触发准入控制。 | 未触发 | 无。 |
| SRC-DEEPEP | 当前未采用独立 EP 发布主张，若后端差额需要则定点查。 | 未触发 | 无。 |
| SRC-DEEPGEMM | 当前未采用独立 GEMM 发布主张。 | 未触发 | 无。 |
| SRC-A2A | MCP 的确版变化不触发 A2A。 | 未触发 | 无。 |

## 3. 候选与判断

审阅状态指作者实际达到的证据范围，不是完整独立验收。首批实际独立检查见[准入回执](_sources/ADMISSION_CALIBRATION.md)；其余不借首批签字。历史版本事实与运行验证分开。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM 0.8.2](https://github.com/vllm-project/vllm/releases/tag/v0.8.2) | 2025-03-24 | V1 调度接口、FP8 硬件资格与拒采样的确版前置条件；2+2+2=6 | 深入完成 | 已有覆盖：INFER-VLLM [Ch50](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) |
| [SGLang 0.4.4.post2 / post3](https://pypi.org/project/sglang/0.4.4.post3/) | 2025-03-27 | 03-27 PD 两角色分配与传输门；03-29 per-adapter rank/scale 及后端限制；2+2+2=6 | 深入完成 | 已有覆盖：INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md)、INFER-VLLM [Ch50](../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么) |
| [FlashInfer 0.2.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.4) | 2025-03-29 | 单 prefill 与 paged batched decode 在 kernel 层联合执行，AOT 不在该路径；2+2+2=6 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length)，独立 POST 通过 |
| [MCP 2025-03-26](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26) | 2025-03-26 | 由双 HTTP/SSE 地址切到单 endpoint，断连、取消与恢复另有契约；3+2+2=7 | 深入完成 | 整合：AGENT-MCP [Ch83](../../../../books/part-07-agent/83-mcp.md#data-layer-与-transport-layer)，独立 POST 通过 |
| [MCP Python SDK 1.6.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.6.0) | 2025-03-28 | 接收流消费者责任由 shared session 分给 client 与 server；2+2+1=5 | 深入完成 | 仅报告：确版实现正确性，不另立协议规则 |
| [Transformers 4.50.1 / .2 / .3](https://github.com/huggingface/transformers/releases/tag/v4.50.3) | 2025-03-25 | 03-25／27／29 同族：Gemma 3 样本内 crop 归属及 beam 结果裁剪边界；2+2+2=6 | 深入完成 | 仅报告：静态修复，通用样本身份与生成状态已有论证 |
| [Ai2 Paper Finder](https://allenai.org/blog/paper-finder) | 2025-03-26 | 预算昂贵的逐文判读按查询自适应在多个来源间选批；2+1+2=5 | 标准完成 | 仅报告：无 bandit 消融，不能批准检索架构改型 |
| [FFN Fusion](https://arxiv.org/html/2503.18908v1) | 2025-03-25 | 无 Attention 的残差链改为同入口并行，删层、末层和蒸馏对照限制沿用；3+2+2=7 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER [Ch17](../../../../books/part-02-model/17-transformer-layer.md#改变子层顺序与内部计算图)，独立 POST 通过 |
| [CFG-Zero*](https://arxiv.org/html/2503.18886v1) | 2025-03-25 | 优化 velocity 混合比例与前置零更新是两个开关，后者有反退；3+2+2=7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，独立 POST 通过 |
| [CoMP](https://arxiv.org/html/2503.18931v1) | 2025-03-25 | 原始分辨率和以词嵌入为原型的表示监督分别改变视觉适配；2+2+2=6 | 标准完成 | 仅报告：顺序消融未隔离原型目标一般性；Ch23 已有语言原型读出和跨模态分工 |
| [Video-T1](https://arxiv.org/html/2503.18942v1) | 2025-03-25 | 按前缀进行候选剪枝继续采样，算力口径与近评分目标须隔离；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的候选、采样与验收分责 |
| [FAR](https://arxiv.org/html/2503.19325v1) | 2025-03-26 | 帧间因果/帧内全注意，近远史分辨率与推理位置衰减两轴分开；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的因果组成与不同空间分辨率的历史 |
| [VBench-2.0](https://arxiv.org/html/2503.21755v1) | 2025-03-28 | 把物理/常识等内在可靠性与画面相似分开，模型级相关不代逐项真值；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的 proxy、目标与模型池 |
| [LeX-Art](https://arxiv.org/html/2503.21749v1) | 2025-03-28 | 按词项最小成本匹配度量是否写对，顺序与排版被排除在指标外；2+1+2=5 | 标准完成 | 仅报告：词项 OCR 量尺的适用示例，不能代视觉位置/事实评价 |
| [Video SimpleQA](https://arxiv.org/html/2503.18923v1) | 2025-03-25 | 把外部可回读的事实参考与片段/动作识别分开；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的事实支持、可答性和识别分账 |
| [HAVEN: Exploring Hallucination in Video Understanding](https://arxiv.org/html/2503.19622v1) | 2025-03-26 | 单题准确和语义变体一致性分账，frame budget 观察到非单调；2+1+2=5 | 标准完成 | 仅报告：评测现象不能归因为采样策略单独改变 |
| [Reasoning to Learn from Latent Thoughts](https://arxiv.org/html/2503.18866v1) | 2025-03-25 | 同一词表里的合成思路与原文按顺序及标记做两种条件学习；2+2+2=6 | 标准完成 | 仅报告：保标记式 CPT 的有界对照，不建立新表示机制或整体节省 |
| [Lumina-Image 2.0 技术报告](https://arxiv.org/html/2503.21758v1) | 2025-03-28 | 二月制品不重列，新增 v1 训练阶段和采样提速反例；2+1+2=5 | 标准完成 | 仅报告：当版实测锁定分辨率、单 GPU 和 batch 1 |
| [SimpleRL-Zoo 技术报告](https://arxiv.org/html/2503.18892v1) | 2025-03-25 | 新增 Zero RL 跨底座对照，但 greedy 与随机采样混比需纠正；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-GRPO [Ch33](../../../../books/part-04-training-system/33-grpo.md) 分母、基座和评估配方分开 |
| [Reasoning Features via SAE](https://arxiv.org/html/2503.18878v1) | 2025-03-25 | 良性数学推理切片中，改变某特征有跨题反向与长度混杂；2+1+2=5 | 标准完成 | 仅报告：不建立跨题推理轴或通用解释证据 |
| [ReaRAG](https://arxiv.org/html/2503.21729v1) | 2025-03-28 | RAG 蒸馏对照中宽松判分与 exact-match 可背离；2+1+2=5 | 标准完成 | 仅报告：具体取样口径反证，不外推开放环境 |
| [CaMeL: Defeating Prompt Injections by Design](https://arxiv.org/html/2503.18813v1) | 2025-03-25 | 仅防御性采用可信控制、来源标注与 effect 决策分责；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 的 data/control 分工与 effect-time gate |
| [DeepSpeed 0.16.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.5) | 2025-03-28 | torch.compile 时把观测开关与 ZeRO hook 建立时机分开，不重定义 TP；2+2+2=6 | 深入完成 | 仅报告：编译捕获修正与确版前提，不是 ZeRO 分片新机制 |
| [Synthetic Video Enhances Physical Fidelity](https://arxiv.org/html/2503.20822v1) | 2025-03-28 | 合成材质、镜头与渲染质量有分别对照，不能用规模替质量；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-DATA [Ch27](../../../../books/part-04-training-system/27-data.md) 的合成条件、筛选与目标支持分账 |
| [OlymMATH](https://arxiv.org/html/2503.21380v1) | 2025-03-28 | 同题双语时测得失配，答案匹配与证明正确是不同目标；2+1+2=5 | 标准完成 | 仅报告：受测语言/子集与验证器的校准样例，不泛化排名或推理机制 |

## 4. 证据与知识整合

### [vLLM 0.8.2](https://github.com/vllm-project/vllm/releases/tag/v0.8.2)

固定 tag 表明 worker 消费计划与 scheduler 本身分离；FA3 + capability major 9 是受检 FP8 门槛，top-k/top-p 进入 target 分布而非事后丢 token。这是作者静态核验；独立首批只为实际读过的 Release 留回执。Ch50 已区分统一 token budget 与执行下沉；版本资格只保留在报告。 [工程原件与限制](_sources/ENGINEERING.md)。

### [SGLang 0.4.4.post2 / post3](https://pypi.org/project/sglang/0.4.4.post3/)

两个分发事件各有实际 wheel。PD 一侧先预留并等 KV 可消费；Triton 读取各 adapter 槽位的数据，FlashInfer 保留同 rank/scale 前提。已有 Books 负责分配、交接就绪和适配器驻留，制品限制及命令不进书。 [工程原件与限制](_sources/ENGINEERING.md)。

### [FlashInfer 0.2.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.4)

源码 plan/run 分别消费两种输入、保留分开的输出；核 AOT 移除、JIT 修补和次日 PyPI，不把联合 launch 当线上可用扩展或调度策略。[Ch56 已实际写入](_sources/BOOKS_PRE.md#ch56--infer-scheduling)，并区分 AOT 移除与按 URI JIT 分派。 [工程原件与限制](_sources/ENGINEERING.md)。

### [MCP 2025-03-26](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26)

对读固定 transport revision 的 POST/GET、协议协商、授权；授权仍是单独的 transport 约束，不能证明 tool 的业务授权。[Ch83 已实际写入](_sources/BOOKS_PRE.md#ch83--agent-mcp)，只限定两代规范。 [工程原件与限制](_sources/ENGINEERING.md)。

### [MCP Python SDK 1.6.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.6.0)

核 #325，避免默认 client 依赖自己不消费的共用消息队列，server 仍拥有按流读取的路径。1.8.0 首次支持新 transport，1.6.0 不做倒证。 [工程原件与限制](_sources/ENGINEERING.md)。

### [Transformers 4.50.1 / .2 / .3](https://github.com/huggingface/transformers/releases/tag/v4.50.3)

核 #36864 的 `num_crops` 归并、#37080 的有效 beam trace 长度加 decoder prompt；批形状和 trace 尾部不能直接代表真实输出，不声称排序/分布变化。 [工程原件与限制](_sources/ENGINEERING.md)。

### [Ai2 Paper Finder](https://allenai.org/blog/paper-finder)

原文章节给出 judge 分项、动态来源优先级、Fast/Exhaustive 两工作点。文内扩大语料池不能剥离 bandit 的收益，不采用时延或 recall 保证。 [工程原件与限制](_sources/ENGINEERING.md)。

### [FFN Fusion](https://arxiv.org/html/2503.18908v1)

§3 区分组内并行与原串行不等价；归一化取融合组末层，不是各支各读各自 norm。§5.1–5.3 分不重训和蒸馏、删层与末层保留；§4.2 另有 253B 受单 GPU 显存限制的四段组合。见[精确证据](_sources/RESEARCH_DELTA.md)及[Ch17 实际写入](_sources/BOOKS_PRE.md#ch17--model-transformer-layer)。

### [CFG-Zero*](https://arxiv.org/html/2503.18886v1)

按 §4 Eq.10 数学推导非零向量的一维投影，不接 v1 Eq.11 印式，也不声称确版代码或运行已签。表 1 的 400M 模型在 160 epoch 已见 FID 2.84→2.85、sFID 4.56→4.97 的反侧，别于表 2 的 700M SiT-XL；零的是采样速度，不是起始噪声。[Ch24 已实际写入](_sources/BOOKS_PRE.md#ch24--multimodal-generative-paradigms)，未改 W08 的训练目标段。[论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [CoMP](https://arxiv.org/html/2503.18931v1)

§3、Tab.5 的顺序对照区分数据、分辨率和 alignment；不把同一模型 DocVQA 的增益当任意 encoder 的提升。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [Video-T1](https://arxiv.org/html/2503.18942v1)

表 1 的 GFLOPs 与表 2 的 VBench 改善不是等口径端到端测量；代理同源和全搜索成本限制解释。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [FAR](https://arxiv.org/html/2503.19325v1)

v1 §4.1–4.3 和 Fig.6–7 纳入的是帧因果、FlexRoPE 与远史 patchification，不倒写作者在四月新增的多级 KV 改进。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [VBench-2.0](https://arxiv.org/html/2503.21755v1)

§3 的专用评分器与 §4/Fig.5 模型级人类偏好验证不是物理检查器；Tab.3 时长/FPS 异构，不能当完全匹配的排名实验。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [LeX-Art](https://arxiv.org/html/2503.21749v1)

§3.3 Alg.1 与附录 I 显示重排不改 PNED 却会改句义；拼写、漏/误读、字序和版式分别验。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [Video SimpleQA](https://arxiv.org/html/2503.18923v1)

§2–3 从短回答做外部链接校验，支持何种事实有明确权限边界；不是所有题都依赖跨时间理解，也不把网页当未来仍有效的真值。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [HAVEN: Exploring Hallucination in Video Understanding](https://arxiv.org/html/2503.19622v1)

表 3 的选项变化与图 4 的长度人口是不同因素；只采用这两个检查，不用新评测分数替代事实证据。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [Reasoning to Learn from Latent Thoughts](https://arxiv.org/html/2503.18866v1)

§3.2 是同一离散文本空间：把合成思路放原文前或后，配合边界标记，训练不同条件输入；没有替代词表或无 token 隐变量运算。表 1 的混配／关闭对照联动了文本配对或评测格式，固定 8B CPT token 也不匹配 teacher 与推理费用。[论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [Lumina-Image 2.0 技术报告](https://arxiv.org/html/2503.21758v1)

§5.4 表 8 和图 11：GenEval 末段可退，FDPM 对样本稳定性、TeaCache 对清晰度有代价；不把二月模型、开源或效率再计一次。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [SimpleRL-Zoo 技术报告](https://arxiv.org/html/2503.18892v1)

只采访表中相同设置的 Avg@32 等可比读数；明确是三月多底座证据，不重报二月 SimpleRL-Reason 及旧 GRPO。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [Reasoning Features via SAE](https://arxiv.org/html/2503.18878v1)

§4.3 表 1 的 AIME 提高和 MATH-500 下降可同现；未匹配长度，不能把得分差归为找到了同一个推理机制。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [ReaRAG](https://arxiv.org/html/2503.21729v1)

附录 A 表 4 的 MuSiQue `ACC_L` 和 EM 方向相反；课程训练和一般问答不改变已有 RAG 支持与答案质量分工。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [CaMeL: Defeating Prompt Injections by Design](https://arxiv.org/html/2503.18813v1)

采用仅限非操作性防御。入口、工具和策略覆盖是前提；不改变控制/数据流的内容保真并不受承诺。没有攻击复现、对抗方法或总体有效率。 [论文原件与限制](_sources/RESEARCH_DELTA.md)。

### [DeepSpeed 0.16.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.5)

AutoTP 只增两类 module 识别，不以此准入；可用差额是 NVTX 只走非编译路径、受 Torch 版本及配置约束的 logging，以及 ZeRO 安装时生成 backward wrapper、保重复 forward 的 prefetch 计数。编译时不留观测不等训练无副作用，也不说全图稳定捕获。[工程原件](_sources/ENGINEERING.md#deepspeed-0165-与-ray-2441-的不同处置)。

### [Synthetic Video Enhances Physical Fidelity](https://arxiv.org/html/2503.20822v1)

§3 表 1–2 分开改镜头与材质/渲染，低质合成会造成本采样下的反退；不能以合成样本较多代质量或物理真实。为视觉伪影控制另训的参考模型有成本；只取实验定义的合成质量差额，不引向动作控制。[精确日期和对照](_sources/RESEARCH_DELTA.md)。

### [OlymMATH](https://arxiv.org/html/2503.21380v1)

表 4–5 比同题双语；受测难题不保证跨学科单向差，o3-mini 少采样不能和别的 Cons@10 拼。作者还区分猜中与可验证证明，字符长度不当 token。只取任务与语言资格，不引表 6 跨来源排名。[精确日期和对照](_sources/RESEARCH_DELTA.md)。

### 跨日复用

- [03-26 日报 xKV/Aether](../../03/26/README.md#4-证据与知识整合)、[03-27 日报 PS3 与 Flow](../../03/27/README.md#4-证据与知识整合)：前者讲节约实际保留的缓存和可见的世界表示，后者讲高分辨率 pretraining 和采样预算；不同计算阶段，不能把视觉更细、长视频更多帧和推理状态更廉价合成一个性能论点。
- [03-28 日报](../../03/28/README.md#4-证据与知识整合)已核 Qwen2.5-Omni、Open Deep Search、Dr. GRPO、Agents SDK v0.0.7、Anthropic Tracing 等。工具发现/调用循环可以共用协议，但不让 SDK 证明其中任何规范被改变；Open Deep Search 的检索结果和 SDK 的传输/队列 correctness 是不同 gate。
- [03-29 日报](../../03/29/README.md#4-证据与知识整合)的 UniDisc、UI-R1 和 Video-R1 已有独立记录。把视频理解的参考证据、生成的 scorer、训练的奖励分开；不将这三个分母作同一个“视频推理提升”。

## 5. 缺口与下一步

**可继续执行：无。** 首批准入之后，25 项候选和四处实际 Books 写入已独立核验；初检发现的 CoMP 证据列名和日期表排版已修后读回，候选日期、评分和 Books 处置不变。

**本窗终态保留项。** 下列材料不用于正面证据、Books 写入或无遗漏断言，也不视为已完整覆盖。各项定点重开条件如下：

- 日级机构旧目录、03-27 CL `skip=78`、AI `skip=110`、PF 原榜及 RO 尾九条，按[日级停点](_sources/DAILY_REUSE.md#具名保留与停止)等待可定日首方档、同期精确分页或能解开该具名归属的原件。CS 总榜可供主题投影，不代替缺失原分类。具名旧稿、发布边界和 Wayve Fig. 13 分母沿用该记录的单项恢复条件；不重试已停验证入口。指定暂停仅在用户授权变化后才恢复。
- Ai2 Papers 旧偏移，以及 BFL、Reflection、Thinking Machines、Mind Lab、Sand.ai、EverMind 等未恢复的同期机构目录，按[周源实际入口与停点](_sources/WEEKLY_SOURCES.md#机构)等待可夹窗的首方历史目录或有日期的具名原文。个别原文可解个案，不补全整站历史。
- [Megatron MTP](_sources/WEEKLY_SOURCES.md#工程版本)仅待可绑定实现和版本的主线公开 merge/PR 记录或具同等证据力的发行原件；提交时钟和 03-30 后出公告不能证明窗内首发。[TensorRT-LLM 03-26 dev 构件](_sources/WEEKLY_SOURCES.md#按需触发)仅待可绑定分发与关键改动的原始 commit/build 记录或同版官方机制说明；不以 stable 说明或包上传时间补足。

**窗外路由。** [具体 ID 和 DOI 归属](_sources/LEGACY_DATES.md) 中，03-31／04-01 家族，以及 03-30 的 verl 和 FlashInfer 的 PyPI 制品，保留真实日。03-29 FlashInfer 源码发行已在本窗。只把窗外项目带给其负责报告，不顺带生成或改变既有记录。

## 6. 复核

复核者：本次独立 Codex（非本周作者、非四处 Books 写入者）。

结论：通过

[独立回执](_sources/INDEPENDENT.md)记录首批实际准入、后续对七份日报、25 项证据、来源停点及分层排除的复核，以及 Ch17、Ch56、Ch83、Ch24 实际写后通过。初次终验未通过；主线修正 CoMP 表 5 列名与日期表排版后，本次只定点读回两处并收口 §5。Synthetic Video 的 03-28 公告仍由原榜 Cross #441 支持。未倒填审阅时序或重做通过项；§5 的外部终态保留不等于覆盖通过。V3 结构校验通过，不替代语义验收。
