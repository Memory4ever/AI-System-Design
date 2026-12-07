# Daily Research — 2024-04-30

**规范：** V3
**窗口：** 2024-04-29 ～ 2024-04-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:52:23+08:00

## 1. 结论

本窗最重要的反例是：并发参数已发布，不等于后端给每个并发序列保留预期上下文；即使推理网格是同一种非对称量化，训练该网格的参数坐标也会改变更新行为；线上任务人口一旦与排行榜样题权重不同，原有模型顺序没有自动继承。另有两条证据区分了提案与验收：小模型会改答案，不等于它能判断何时该改；整序列的目标分布，也不是逐步局部偏置自动产生的结果。

原始 arXiv 历史榜单共 323 New、43 Cross、237 Replacement，603 是宽榜的原始条目，不是有效贡献数或全量审阅数。按主题与相关性做完整题摘、必要原件和修订差额的检查；28 个独立材料家族完成证据审阅（8 深入、20 标准，含 5 个家族的重要证据修订）。Books 整合 1、已有覆盖 6、仅报告 21。机构源、近日期反例和停止位置见[发现记录](../_sources/daily-20240430/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)核 4/26～5/02 北京时间边界；4/29 FT 合作无模型接口技术增量；另核 [ChatGPT Release Notes 4/29](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 与[2/13 Memory 测试](https://openai.com/index/memory-and-new-controls-for-chatgpt/) | 已检查 | 新增是 Plus 可用人口（欧洲、韩国除外），不是首次记忆机制，也不推断后端或当时的逐地域实时生效 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 具名历史复核 4/26 Circuits Update 和本窗 4/29，定位原件及发布时间 | 已检查 | 可见历史研究页不等未收录公告全表 |
| SRC-GOOGLE-AI | [Google Research 4 月档](https://research.google/blog/2024/04/)晚端 4/23，[DeepMind Blog 第 8 页](https://deepmind.google/blog/?page=8)与第 9 页 4 月交接及 4/29 主题原件 | 已检查 | 机构页未给本日相同主题的新增正文，不含 arXiv 作者个人条目 |
| SRC-META-AI | [Meta AI Blog 历史页](https://ai.meta.com/blog/?page=8)和具名 Llama 3／FAIR 正文定点；Meta Llama 3 权重是 4/18、4/25 有官网更新 | 已检查 | Ollama 新打包或 NVIDIA 部署文章不构成 Meta 首发 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/)第 7/8 页交接，当前可见[4/25 Qwen1.5-110B](https://qwenlm.github.io/blog/qwen1.5-110b/)至 5/11 的日界，另核官方 [GGUF 历史](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-GGUF/commits/main)实际权重上传在本窗 | 已检查 | GGUF 是已有训练家族的不同交付格式；未发现新的格式/执行合同，不作为模型首发重算 |
| SRC-DEEPSEEK | [DeepSeek 官方入口](https://www.deepseek.com/)、[GitHub](https://github.com/deepseek-ai)与 4/29 单日仓库日期查漏 | 受阻 | 没有该日官方完整历史研究目录；仓库搜索不能代表技术发布 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)可见旧端 2024-05-29、[MoonshotAI](https://github.com/MoonshotAI)具名日期查漏 | 受阻 | 4/29 机构研究目录未恢复 |
| SRC-TENCENT-HUNYUAN | 本批暂停；不打开机构和替代入口、不作来源覆盖 | 受阻 | 不恢复暂停源 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布日志](https://docs.z.ai/release-notes/new-released)和 [GitHub](https://github.com/zai-org)具名日期查漏 | 受阻 | 当前发布说明、组织仓库无法重建 4/29 官方目录 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和 [Research](https://seed.bytedance.com/en/research)切 2024：论文 47/52，博客 2/31，终页告知无更多；4/29 元数据命中 PLLaVA，归并榜单 arXiv:2404.16994 v1 | 受阻 | 该命中不补齐回执差额，不把目录时间当模型首次发布或计两次 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 只核可见研究条目和日界 | 受阻 | 缺 4/29 官方历史研究目录 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/)及[小米投资者材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)表明模型发布从 2025 年 4 月起 | 不适用 | 历史窗口无这一发布源 |
| SRC-MINIMAX | [Research Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)和 [GitHub](https://github.com/MiniMax-AI)当日查漏 | 受阻 | 当前索引与旧材料不能重建 4/29 完整研究发布 |
| SRC-ARXIV | [原始历史公告](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new)，主 4 分类和补检 4 组按模型/系统主题找相关条目；同 ID 归并题摘，版本差额及风险信号走定点恢复，不用 Catchup | 已检查 | 603 为宽榜条目，检索不是逐项全文队列 |
| SRC-TENSORRT-LLM | 由 [NVIDIA Llama 3 部署技术文](https://developer.nvidia.com/blog/turbocharging-meta-llama-3-performance-with-nvidia-tensorrt-llm-and-nvidia-triton-inference-server/)触发；[厂商 JSON](https://developer.nvidia.com/blog/wp-json/wp/v2/posts/81223)为 4/28 18:07:15 UTC，北京时间 4/29；比对 [v0.9.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.9.0)已在 4/16 发布 | 已检查 | 已有构建/部署路径的模型演示，未发现本日执行语义或新版本；不泛化厂商受限数字 |
| 表外：[Ollama v0.1.33](https://github.com/ollama/ollama/releases/tag/v0.1.33) | GitHub release 精确时间 4/28 17:51:17 UTC 即 4/29，北京时间；复核该 tag 代码、上一版与必要后续修正 | 已检查 | 静态代码与发布公告，不声称实测或生产容量 |
| 表外：[Hugging Face Candle](https://github.com/huggingface/candle/pull/2137) | 定点检查 CUDA FP16 dequantize 的 PR 时间和实际测试／配置差额 | 已检查 | 不扫描相邻发布；与早前 fallback 不同 |
| 表外：[Gradient AI 模型历史](https://huggingface.co/gradientai/Llama-3-8B-Instruct-Gradient-1048k/commits/main) | Ollama 目录线索单项复核；空 repo 的创建与初始权重、卡片的北京时间未落同日 | 已检查 | 可验证原作者模型正文与权重不纳本窗；Ollama 当窗提及不证明同 tag 当时下载边界 |
| 表外：[GitHub Copilot Workspace 官方预览](https://github.blog/news-insights/product-news/github-copilot-workspace/) | 由开放 Agent 工作流线索核原文 HTML 三处时间字段，UTC 4/29 16:00:02 → BJT 4/30 | 已检查 | 不按日期标题迁入本窗，不追加另一天报告 |

其余无实际按需触发；未扫描每周源或暂停的 OpenReview。机构源的约定范围和恢复方法见 §5。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ollama v0.1.33](https://github.com/ollama/ollama/releases/tag/v0.1.33) | 2024-04-29 | 同模型槽位和多模型常驻成为两个设置；该 tag 的上下文乘法没有进入 runner 请求；3+2+2=7 | 深入完成 | 仅报告：版本特定的实际与宣布接口差，不改变现有容量模型 |
| [Add the cuda dequantize f16 kernels.](https://github.com/huggingface/candle/pull/2137) | 2024-04-29 | 增加低比特块直接展开为 FP16 的后端选择和消费接口；2+2+2=6 | 深入完成 | 仅报告：位宽消费路径与测试合同改变，不声称整体提速 |
| [Machine Unlearning in Large Language Models](https://arxiv.org/html/2404.16841v1) | 2024-04-29 | 定向降低原输出与维持正常问答使用不同监督；2+2+2=6 | 标准完成 | 仅报告：表层行为再训练不证明记录删除 |
| [AdaQAT: Adaptive Bit-Width Quantization-Aware Training](https://arxiv.org/html/2404.16876v1) | 2024-04-29 | 连续可训位宽与量化前向中的离散位宽分开；2+1+2=5 | 标准完成 | 仅报告：小型视觉网络、位宽/精度代理而非部署验证 |
| [How to Parameterize Asymmetric Quantization Ranges for Quantization-Aware Training](https://arxiv.org/html/2404.16898v1) | 2024-04-29 | 同一非对称前向网格的三套训练坐标改变 STE 更新方向、步长和稳定性；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 数值身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#训练恢复与导出必须保留同一数值身份) |
| [Evolve Cost-aware Acquisition Functions Using Large Language Models](https://arxiv.org/html/2404.16906v1) | 2024-04-29 | 生成可复验 acquisition rule，不把每次代价相同或把 LLM 直接当最优点；2+1+2=5 | 标准完成 | 仅报告：优化器搜索的受限实验 |
| [Prediction Is All MoE Needs: Expert Load Distribution Goes from Fluctuating to Stabilizing](https://arxiv.org/html/2404.16914v1) | 2024-04-29 | 训练 transient 和近稳态的负载历史有不同预测资格；2+2+2=6 | 标准完成 | 仅报告：没有实现或验收 expert 重放置闭环 |
| [Examining the robustness of LLM evaluation to the distributional assumptions of benchmarks](https://arxiv.org/html/2404.16966v1) | 2024-04-29 | 以实测的 item 表现相关性重加权能翻转相对顺序；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评估分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [PLLaVA : Parameter-free LLaVA Extension from Images to Videos for Video Dense Captioning](https://arxiv.org/html/2404.16994v1) | 2024-04-29 | 同家族重要修订（完整技术证据增补）：直接堆帧与时空池化的数据/模型尺度对照；不重复评分 | 深入完成 | 仅报告：视频特征和读出路径的受测结论，不重复旧 demo/权重 |
| [Small Language Models Need Strong Verifiers to Self-Correct Reasoning](https://arxiv.org/html/2404.17140v1) | 2024-04-29 | 把 refiner 的修订能力与 verifier 的触发质量分开；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 误放行与误拒绝](../../../../books/part-07-agent/80-reflection.md#误放行误拒绝与允许修改的范围) |
| [Quantifying Memorization of Domain-Specific Pre-trained Language Models using Japanese Newspaper and Paywalls](https://arxiv.org/html/2404.17143v1) | 2024-04-29 | 用可控私有续文分层看语料暴露与模型记忆；2+1+2=5 | 标准完成 | 仅报告：不是通用污染检测或隐私保证 |
| [A Unified Debugging Approach via LLM-Based Multi-Agent Synergy](https://arxiv.org/html/2404.17153v1) | 2024-04-29 | 将定位、变量追踪、修复解释与可执行验收分离；2+1+2=5 | 标准完成 | 仅报告：QuixBugs/CodeFlaws 的局部修复对照 |
| [MovieChat+: Question-aware Sparse Memory for Long Video Question Answering](https://arxiv.org/html/2404.17176v1) | 2024-04-29 | 同家族重要修订：问题相关度改变入长期记忆的目标保留帧数，邻帧相似度仍决定合并次序；不重复评分 | 深入完成 | 仅报告：有问题参与 memory 构造的具体分支与评测限制 |
| [Human-Imperceptible Retrieval Poisoning Attacks in LLM-Powered Applications](https://arxiv.org/html/2404.17196v1) | 2024-04-29 | RAG 输入层面临人可读表面和模型读入语义不等的审批边界；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Query Policy 与证据图](../../../../books/part-07-agent/76-rag.md#query-policy-与-evidence-graph-分开拥有控制与证明) |
| [ObjectAdd: Adding Objects into Image via a Training-Free Diffusion Modification Fashion](https://arxiv.org/html/2404.17230v1) | 2024-04-29 | 将目标定位同非编辑区域保护分开验收；2+1+2=5 | 标准完成 | 仅报告：掩码/特征规则在指定扩散基座的局部分支 |
| [Reinforcement Retrieval Leveraging Fine-grained Feedback for Fact Checking News Claims with Black-Box LLM](https://arxiv.org/html/2404.17283v1) | 2024-04-29 | reader 不可反向时以文档与子问题反馈训练检索政策；2+2+2=6 | 标准完成 | 仅报告：新闻核验的监督来源、榜单不等通用检索 |
| [When to Trust LLMs: Aligning Confidence with Response Quality and Exploring Applications in RAG](https://arxiv.org/html/2404.17287v1) | 2024-04-29 | 将回答质量和置信排序共同纳入训练，再单独验检索阈值；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序与校准](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [ExcluIR: Exclusionary Neural Information Retrieval](https://arxiv.org/html/2404.17288v1) | 2024-04-29 | 显式排除条件会让常规相似排序遗漏用户约束；2+1+2=5 | 标准完成 | 仅报告：特定负条件数据和 retriever 的对照 |
| [InspectorRAGet: An Introspection Platform for RAG Evaluation](https://arxiv.org/html/2404.17347v1) | 2024-04-29 | 同一问答逐项对齐检索、人工/自动量尺并暴露判断差异；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 RAG 阶段归因](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [Multi-view Image Prompted Multi-view Diffusion for Improved 3D Generation](https://arxiv.org/html/2404.17419v1) | 2024-04-29 | 多个视角的证据可作为联合条件，但不同补充视角方案得失有别；2+1+2=5 | 标准完成 | 仅报告：ImageDream 分支与有限视角/数据的结果 |
| [Learning text-to-video retrieval from image captioning](https://arxiv.org/html/2404.17498v1) | 2024-04-29 | 自动帧字幕对视频检索是可比较的弱监督而非人工正例等价物；2+1+2=5 | 标准完成 | 仅报告：所测 captioner、检索数据和帧采样 |
| [A Comprehensive Evaluation on Event Reasoning of Large Language Models](https://arxiv.org/html/2404.17513v1) | 2024-04-29 | 把事件 schema 知识与具体实例的因果/时间关系分账；2+1+2=5 | 标准完成 | 仅报告：题型、图构造和多选工艺限定解释 |
| [Ag2Manip: Learning Novel Manipulation Skills with Agent-Agnostic Visual and Action Representations](https://arxiv.org/html/2404.17521v1) | 2024-04-29 | 把任务表示与机器人专属执行转换分开验证；2+2+2=6 | 标准完成 | 仅报告：受控仿真和台架迁移不等部署安全 |
| [Exploring the Distinctiveness and Fidelity of the Descriptions Generated by Large Vision-Language Models](https://arxiv.org/html/2404.17534v1) | 2024-04-29 | 描述检索的可区分性与是否忠实原图是不同测量；2+1+2=5 | 标准完成 | 仅报告：CLIP/回生成与人工仍是不同评价器 |
| [Probabilistic Inference in Language Models via Twisted Sequential Monte Carlo](https://arxiv.org/html/2404.17546v1) | 2024-04-29 | 用终端目标的前缀延续期望学习中间 twist，并给出分布准确度的受限检验；2+2+2=6 | 标准完成 | 仅报告：保留区别于现有局部 power/权重修正的首版理论例，不另开 owner |
| [Efficient All-to-All Collective Communication Schedules for Direct-Connect Topologies](https://arxiv.org/html/2309.13541v2) | 2024-04-29 | 重要修订：v1→v2 增加拓扑损伤测试和端到端 FFT 对照；不重复评分 | 深入完成 | 仅报告：路由实现、拓扑与负载限定通信迁移 |
| [Decoding Speculative Decoding](https://arxiv.org/html/2402.01528v2) | 2024-04-29 | 重要修订：v1→v2 新增同尺寸深宽微基准、最佳 lookahead 条件与不同目标验证对照；不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 Drafter 的演进](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents](https://arxiv.org/html/2403.08715v3) | 2024-04-29 | 重要修订：v2→v3 披露独立人评标注一致性，校验社会交互分数的测量边界；不重复评分 | 深入完成 | 仅报告：标注与自动评分的有效范围，不改变训练机制 |

## 4. 证据与知识整合

### [Ollama v0.1.33](https://github.com/ollama/ollama/releases/tag/v0.1.33)

原始 release UTC 4/28 17:51:17 属于北京时间 4/29。v0.1.33 的两个实验设置分别控制单 runner 同时处理请求数和常驻 runner 上限，默认都是 1。该 tag [server/sched.go L47–98](https://github.com/ollama/ollama/blob/v0.1.33/server/sched.go#L47-L98) 将值类型 `opts` 复制到 `req.opts` 后才乘 `numParallel`；队列中的 `pending.opts` 没有该乘积。[llm/server.go](https://github.com/ollama/ollama/blob/v0.1.33/llm/server.go) 从收到 options 设置 `--ctx-size`，另传 `--parallel`；因此不能把该 tag 写成已经实现每槽完整上下文预算。窗外 v0.1.34 [GetRunner](https://github.com/ollama/ollama/blob/v0.1.34/server/sched.go#L61-L72) 先乘再复制，是精确反证；不倒灌到当前版本。加载上限、实际显存、总 KV 额度、单槽可见长度和队列等待应分开核；静态代码不等价于特定设备上执行/压测。

### [Add the cuda dequantize f16 kernels.](https://github.com/huggingface/candle/pull/2137)

PR 原件创建 4/28 17:04:17 UTC、合并 18:05:05 UTC，均为北京时间 4/29。[精确补丁](https://patch-diff.githubusercontent.com/raw/huggingface/candle/pull/2137.patch)添加 CUDA dequantize FP16 目标 buffer、可选进入 FP16 matmul 后转回输入 dtype，以及比较直接解码与 FP32 解码再转 FP16 的若干 GGML block tests。它改变输出存储和消费精度，不是新增权重编码、所有路径自动启用或前一日 fallback 的重收。测试代码表明要校验数值边界；本次未跑 GPU、未量性能，FP16 展开仍付完整权重驻留/搬运。

### [Machine Unlearning in Large Language Models](https://arxiv.org/html/2404.16841v1)

v1 §§IV–VI 以外部评估器选出需改行为，优化远离旧输出、接近期望响应，并另加正常 QA 的维持目标；表 II–IV 报受测有害、知识/事实与幻觉子任务及正常行为。保留改变答复与留存评估的分账，不将拒绝、替代响应或有限语料的分数解释为参数中的信息已删除、权利请求合规或任意改写后都不可读出。

### [AdaQAT: Adaptive Bit-Width Quantization-Aware Training](https://arxiv.org/html/2404.16876v1)

v1 §III–IV 表 I–III 将权重与激活的位宽作为可训练实数、为实际均匀量化取对应离散值，同时以代价系数改变平均位宽与 accuracy。CIFAR-10 ResNet20 与 ImageNet ResNet18 有从头训/微调的有限对照；过小位宽会损失质量，平均 W/A bits 或 BOPs 不能代替高效 kernel、端到端能耗或 LLM 结果。

### [How to Parameterize Asymmetric Quantization Ranges for Quantization-Aware Training](https://arxiv.org/html/2404.16898v1)

v1 §3 表 1、图 3–5 将 step＋offset、独立两个裁剪端点，以及相对端点系数 β/γ 映到可比较的网格；同样输入的饱和和导出公式不使近似梯度/Adam 的更新等价。独立端点可分别追踪两侧，但离散映回零点仍影响边界。表 2 的固定权重 GPT-2 与 OPT（125M、1.3B）对照随学习率、模型、坐标改变；OPT-125M 高学习率下 min/max 也退化，不能换成 LLaMA 或宣称任一总是最好。附录 A 对 scale/offset 学习率调整、初始范围和位宽的局部消融支持窄边界。已整合到 [Ch49 数值身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#训练恢复与导出必须保留同一数值身份)，新增训练坐标/优化器状态与导出 scale/整数零点合同的区别；由非书稿作者用精确原文与实际段及相邻段完成写后检查，未复现训练或 kernel。

### [Evolve Cost-aware Acquisition Functions Using Large Language Models](https://arxiv.org/html/2404.16906v1)

v1 §§3–4 图 1、表 1–3 将函数程序当遗传候选交给可执行 Tuning 目标判分；对照 EIpu、EI-cool 等在合成实例和三个超参任务、重复运行下的预算—结果。搜索期 LLM 调用、候选试验、移到别的成本分布的回归都需计入，不等同给未知真实任务自动最优采集。

### [Prediction Is All MoE Needs: Expert Load Distribution Goes from Fluctuating to Stabilizing](https://arxiv.org/html/2404.16914v1)

v1 §§III–V 在 GPT-3 125M/350M MoE 训练轨迹上按层、窗口与训练时段观察专家 token 份额，再比滑窗均值、ARIMA、LSTM 的预测误差和计算。不是预测每个 token 的 top-k，也不表示所有训练最终稳定；切换数据、路由或迁移时另计估计误差和搬运、失衡、通信。作者将基于预测的实际 placement 留作未来工作，不能据此称已验证节省。

### [Examining the robustness of LLM evaluation to the distributional assumptions of benchmarks](https://arxiv.org/html/2404.16966v1)

v1 §§3–5 表 1–2、图 1–3 用置换检验、item 表现向量聚类和非均匀权重，检查 ANLI、HellaSwag、CommonsenseQA 等的模型排序。题数或独立均匀加权不是目标线上人口；重加权范围内的排名变化不反证所有排行榜，也没用业务流量证明所提权重更真实。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)已经要求把部署人口、评价样本与评分器绑定。

### [PLLaVA : Parameter-free LLaVA Extension from Images to Videos for Video Dense Captioning](https://arxiv.org/html/2404.16994v1)

[作者仓库](https://github.com/magic-research/PLLaVA)已记 4/24 模型开发原件 release；以及 Seed 的 4/29 机构目录关联，都不构成新的池化机制首发计数。本窗精确 v1 §3 图 2–5、表 1 与 §4 表 2–3 按训练样本、帧方案和模型大小对照：直接堆多帧时高范数特征聚集伴随生成趋短及任务饱和，时空池化提供不同的 token 分布与预算。多因素共同变化，异常高范数是机制线索而非所有退化的单因果。Parameter-free 指池化单元，无需新增可训练参数，不等于整个视频适配未经过训练。

### [Small Language Models Need Strong Verifiers to Self-Correct Reasoning](https://arxiv.org/html/2404.17140v1)

v1 §§3–5 表 2–4、图 2–3 分别用固定的 Gemma-7B-it/LLaMA-2-13B-chat 与不同 gate 看修订频率、verifier F1 和最终正确率。相同 refiner 在较强验证器下能修复错误，而较弱自身判别器易错过该修的答案，或改坏已正确答案；训练反馈数据、verifier 调用和额外生成仍要付费。不推任何小模型均必须调用同一强模型。[Ch80](../../../../books/part-07-agent/80-reflection.md#误放行误拒绝与允许修改的范围)已有原候选保留、分记真假判定与修后验收。

### [Quantifying Memorization of Domain-Specific Pre-trained Language Models using Japanese Newspaper and Paywalls](https://arxiv.org/html/2404.17143v1)

v1 §§2.4–4 图 2、表 1–2 对照受控训练的日语 GPT-2 与通用日语模型，按训练轮数/大小、重复与前缀长度分析逐字和近似续写。付费墙是降低未知模型接触的有条件代理而非排除所有数据路径；仅保在可追踪训练人口中测试再现，不扩展为其他语料或权重的可见性承诺。

### [A Unified Debugging Approach via LLM-Based Multi-Agent Synergy](https://arxiv.org/html/2404.17153v1)

v1 §§IV–VI 表 IV 等在主要修复实验和消融中把角色分工、显式追踪关键变量及程序上下文与基础模型对照，额外调用/提示状态也是成本。测试通过（plausible）与补丁实际正确分开；小程序用例不能推出真实多仓库、生产泛化或安全认证。不以生成更多修复当成已完成验证。

### [MovieChat+: Question-aware Sparse Memory for Long Video Question Answering](https://arxiv.org/html/2404.17176v1)

旧 [MovieChat v1](https://arxiv.org/html/2307.16449v1) 和本窗前最新的 [v4](https://arxiv.org/html/2307.16449v4) 已有短期与长期稀疏视觉记忆；这里采 v1 §III-D 式 (5)、图 3–4 的两步合同：问题相关性只决定本段合并后的目标保留帧数 M，顺序仍按相邻帧间的余弦相似度迭代合并。§V-B 图 12 对固定压缩弱相关段后的强相关帧保留量显示先增益后退化；作者讨论其位置扩展与覆盖的折中，不证明单因果。表 XII–XIV 仍分全局与定位评价、输入帧和读出 token；换问题时不保证同一记忆保有所需旧证据。

### [Human-Imperceptible Retrieval Poisoning Attacks in LLM-Powered Applications](https://arxiv.org/html/2404.17196v1)

v1 §3 的模型和应用测量提醒：人工看到的文档表面不能代替核对模型实际收到什么，相关材料可信度与其能否作为指令尤其要分开。只采用防守层面的边界：来源、索引版本、最终支撑链和文档权限单验；不主张指定系统普遍失效，也不提供操纵、复现或绕过步骤。Ch76 将证据图、query 控制与授权分开已有覆盖。

### [ObjectAdd: Adding Objects into Image via a Training-Free Diffusion Modification Fashion](https://arxiv.org/html/2404.17230v1)

v1 §§3–4 图 2–5 和消融先看单纯拼接提示对原对象改变，再比较有目标区域约束、细化掩码和最终补绘的差别。区域内出现目标和区域外保持在同一个 edit 门槛下都要验；无需再训练不意味着无迭代/额外求值，也不是在未见对象和复杂遮挡下守住所有像素。

### [Reinforcement Retrieval Leveraging Fine-grained Feedback for Fact Checking News Claims with Black-Box LLM](https://arxiv.org/html/2404.17283v1)

v1 §§4–6 图 1–3、表 1 和两数据集对照把文档级打分、问题级检索策略与联合 reward 分开，另控制部分支撑文档已泄漏标签的情形。标签相关反馈是检索训练信号，不是运行时真值；reader 调用、reward 评估与标注成本须同时算。没有证明更细 reward 在其他文档体裁或任意不可微 reader 上均有利。

### [When to Trust LLMs: Aligning Confidence with Response Quality and Exploring Applications in RAG](https://arxiv.org/html/2404.17287v1)

v1 §§3–5 表 1–2 和图 2–3：只追表面 calibration 的前置方法可能降低回答准确率；CONQORD 将答案质量与置信随质量的次序约束合用。有限 TruthfulQA/NQ、LLaMA-2-7B/13B 的对照不能用单个较低 ECE 保证逐例概率可信；检索 gate 的阈值、检索代价和无证据率还需目标流量确认。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已经拆分排序、概率与放行三份责任。

### [ExcluIR: Exclusionary Neural Information Retrieval](https://arxiv.org/html/2404.17288v1)

v1 §§2–4 表 1–2 与训练量对照把含排除意图查询和正/负文档配对，比较同档常规检索与 ExcluIR 表现。训练有关切片可缓解相似性把被排除文档捞回的问题；生成式与普通 retriever 的不同模型、训练人口和任务支持有限，不能把语言排除意图的检出代替生产硬过滤或授权。

### [InspectorRAGet: An Introspection Platform for RAG Evaluation](https://arxiv.org/html/2404.17347v1)

v1 §§2–4 表 1、图 5–6 与判分对照拆出模型、数据切片、自动指标及 annotator 行为，让相同运行样本上发现自动和人类量尺的偏差。不把界面可视化当新算法或统计独立性保证；模型输出、支撑资料和评分配置仍需冻结。Ch66 已有 RAG 各阶段与 judge 不能互相代理的诊断。

### [Multi-view Image Prompted Multi-view Diffusion for Improved 3D Generation](https://arxiv.org/html/2404.17419v1)

v1 §§2–4 图 2、表 1–2 将多帧条件纳入多视图扩散，并分别评直接扩散输出和重建 3D 的渲染。某些自生成参考上的改进仍依赖原视图与条件质量，新增视图有前置采样/编码与一致性费用，不证明遮挡处真实、无参考相机鲁棒或所有视角都提升。

### [Learning text-to-video retrieval from image captioning](https://arxiv.org/html/2404.17498v1)

v1 §§3–4 图 2、表 1–2 对比中帧、随机、多个候选字幕与不同 captioner，再以多个文本查询评分方式衡量变化。增加监督可能改善 zero-shot CLIP，但字幕通常保留静态语义，未认证顺序和动作；多个数据集合并/人工监督与更贵 captioner 的成本不能混算。

### [A Comprehensive Evaluation on Event Reasoning of Large Language Models](https://arxiv.org/html/2404.17513v1)

v1 §§2–5 表 2、图 2–4 以 schema 与 instance graph 构题，对照有无说明、不同关系及人类表现。图层/题型改变时准确率轨迹不同，事件摘要的相关性不等于因果关系正确；假设图和自动干扰项会改变难度，未提供广泛现实事件的因果保证。

### [Ag2Manip: Learning Novel Manipulation Skills with Agent-Agnostic Visual and Action Representations](https://arxiv.org/html/2404.17521v1)

v1 §§III–IV 将物体中心视觉表示和不同本体共享的动作表征与机器人特定 retarget 分开，在模拟对照及消融中分别看视觉进度一致性、任务回报和 imitation 局部结果。物体表征/奖励、控制转换和实体可行性分别承担成本和边界；不把任务完成外推出未见机器人、环境或安全约束。

### [Exploring the Distinctiveness and Fidelity of the Descriptions Generated by Large Vision-Language Models](https://arxiv.org/html/2404.17534v1)

v1 §§3–4 图 3–5、表 1–2 对同批细粒度描述分别检查检索辨识、图文相似和回生成视觉接近程度并对人评。语言露出特征有助寻找原图，不保证未添不实细节；回生成误差还混入生成器，不以检索提升授权图像事实正确。

### [Probabilistic Inference in Language Models via Twisted Sequential Monte Carlo](https://arxiv.org/html/2404.17546v1)

v1 §3.1 Prop. 3.2：在基座有支持的前缀上，最优中间 twist 正比于该前缀下未来终端 potential 的条件期望，使中间分布与最终目标边缘对齐；§4 用学习近似，不是已知最优。§5.2 Prop. 5.1 的 log Z 双向界为期望性质，上界需要至少一个来自精确目标的样本，不能用被评价 sampler 的输出自行证立；§7 图 2 与其余结果仍取决于有限粒子、proposal、打分/支持和受测任务，粒子驻留、模型前向及权重重采样均计费。Ch20 有真实目标和权重修正的基线；此处保留新诊断例而不宣称有限粒子是独立精确样本。

### [Efficient All-to-All Collective Communication Schedules for Direct-Connect Topologies](https://arxiv.org/html/2309.13541v2)

[v1](https://arxiv.org/html/2309.13541v1) 已有多商品流建模和 GPU/torus 验证。v2 §§3,5 图 3–6 将 link vs path schedule、lowering runtime 与 topology 分开，并加入随机断边的 punctured torus 重复试验及分布式 3D FFT；在该测试床对照支持不该只看抽象均衡流量。仍需计求解与 schedule 放置、失败后当前拓扑和完整 workload；FFT 不是 MoE 的 chunk 分布，更不是线上恢复保证。

### [Decoding Speculative Decoding](https://arxiv.org/html/2402.01528v2)

[v1](https://arxiv.org/html/2402.01528v1) 有模型大小与接受率/起草代价，但其 Fig3 lookahead 固定 8。v2 Figs 3–6、表 3–4 与附录的受控深宽配置增加证据：逐步起草变快比单看较高 acceptance 更重要的条件可因目标/任务和最优 lookahead 改变；同参量也不是同层数、单步或全请求成本。取新对照，不直接复用旧实验分母，或夸大少层模型的通用优势。Ch48 已把 proposal 成本与 accepted prefix 独立。

### [SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents](https://arxiv.org/html/2403.08715v3)

[v2](https://arxiv.org/html/2403.08715v2) 已含行为克隆＋自强化、自动/人评对照和额外人评。v3 附录 C.9 表 8 新增维度级 pairwise agreement 和 Randolph’s kappa，因每条标注者配对不同，不直接用固定两人的 Cohen kappa。该信息影响维度解释而不改变训练策略；与模型 judge 的相关性、观察样本的标注一致性与社会能力真值是不同证据，均不推广到开放交互。


## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- DeepSeek、Moonshot、Z.ai、百度文心和 MiniMax：缺 §2 所列入口的原日历史发布目录；当前可见研究索引或组织查询不足。取得带日期的原始研究条目、同站完整索引快照或历史版本发布说明时，只重开相应机构的 4/29 主题切片。
- ByteDance Seed：官方 2024 分类计数分别缺 5 条、29 条回执，当前页界已到尾，无法把未返回条目判在窗口内外。仅用官方历史索引、原接口可对账的条目回执或可归档同站原件补齐；按日期筛后再决定准入。
- 腾讯机构来源暂停，OpenReview 不接入。范围需等用户更改暂停条件，arXiv 作者单位或作者页不改变这个条件。

窗外定点线索，不阻塞本窗：GitHub Workspace 公告与 Gradient 1048K 可下载权重的已证据时间属于北京时间 4/30。Ollama v0.1.34 只用于定位本窗 v0.1.33 的源代码差额，不能倒填后续修正。本任务不创建后续报告。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。

结论：通过

按原榜、人可复查的版本化 release 及当日补充原件核清 28 个家族的归属、去重、贡献、证据与 Books 去向。抽核重要修订差额，包括 PLLaVA／MovieChat+ 的早稿身份和新的证据，以及无实质变化的 Packing、In2 与多轮泄漏后续版；对照普通 CV 与 Agent 应用、领域名单和攻击主张的排除范围。精查 Ollama 精确 tag 的参数复制、Candle 的 FP16 路径与测试、MovieChat+ 保留预算与合并次序、twisted SMC 上界的精确目标样本要求及量化训练参数的三种坐标。Ch49 的实际整合由报告作者作为非书稿作者对照 §3、表 1–2 与邻近论证复核；没有把本窗兼容性事实外推为生产性能。V3、链接和空白检查通过。
