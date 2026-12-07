# Daily Research — 2024-10-03

**规范：** V3
**窗口：** 2024-10-02 ～ 2024-10-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:35:53+08:00

## 1. 结论

KV-Compress 区分 token 被淘汰与块可回池。按同一请求、层和 KV head 移动剩余槽，只有页尾形成完整空页且读依赖就绪，才能归还物理块。精确论文与作者代码同审，已在 Ch47 补上原地尾搬的约束。LayerKV 从逐层驻留与准入处理不同压力；Block-Attention 的本日修订发现同分块微调仍需位置重编码，不能仅用已有段状态替任意前缀的完整 Prefill。

OpenAI DevDay 四项各有公开接口证据。Realtime 把打断生成、客户端已播放的音频与对话历史截断分开；Prompt Caching 通过可计量前缀和使用量字段暴露复用；蒸馏链路把教师轨迹的选择与独立验证分开。公开条件不能替代内部实现、生产 SLO 或独立质量验证。

arXiv 官方整榜 771 个唯一 ID，三栏为 385/59/327。对 135 条新稿、21 条跨列和 124 条修订的主题切片做了初筛，另有机构源。共 48 个候选家族，包括 31 新稿、13 具实质差分的修订与 4 个已证 API 发布，作者证据审阅 30 深入、18 标准。Books 整合 1 项，11 项已有覆盖，36 项仅报告。整日报已通过非作者验收，外部目录和停止身份按 §5 保留。[日期、覆盖和来源记录](../_sources/daily-20241003/SOURCE_EVIDENCE.md)、[代表排除和修订记录](../_sources/daily-20241003/PAPER_NOTES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 9 月末至 10 月初条目、[当期 DevDay](https://openai.com/devday/2024/)、[现场原记录](https://community.openai.com/t/devday-2024-san-francisco-live-ish-news/963456.json)、[API 日志](https://developers.openai.com/api/docs/changelog)与 PyPI 包时序。 | 受阻 | 四项可核发布落本窗；Research 现行首页未提供历史逐日原目录。RSS 的名义 GMT 与现场发生日冲突，见原始记录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[9 月 29 日原 News](https://web.archive.org/web/20240929185514id_/https://www.anthropic.com/news)、[10 月 2 日 16:55:17Z 原 News](https://web.archive.org/web/20241002165517id_/https://www.anthropic.com/news)、[API 日志](https://platform.claude.com/docs/en/release-notes/overview)和 PyPI 首件切片。 | 受阻 | 两侧 News 最新均是 09-19 Contextual Retrieval，没发现新的当窗正文。无完整同期研究目录。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/) 和 [Blog 第9页](https://deepmind.google/blog/page/9/)，以及 [Google Research 2024 Publications](https://research.google/pubs/?category=2024)、[Blog](https://research.google/blog/?category=2024)、[Vertex AI 版本史](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)和 [Gemini 版本史](https://ai.google.dev/gemini-api/docs/changelog)。 | 受阻 | 相邻可定日原件逐项处理，Vertex 的 10 月 1 日阶段开放见原记录。Research 年筛无同期逐日目录，已停止身份不走替代路径。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[新闻第9页](https://ai.meta.com/blog/?page=9)及[第10页](https://ai.meta.com/blog/?page=10)、[工程目录](https://engineering.fb.com/2024/09/)和 [Llama Models 10-01–03 主干](https://github.com/meta-llama/llama-models/commits/main/?since=2024-10-01&until=2024-10-03)。 | 受阻 | 当窗可见 Python 依赖、测试与版本递增，MPS mask 修订在后窗。完整旧 FAIR Publications 不可恢复。 |
| SRC-QWEN | [官方博客第6页](https://qwenlm.github.io/page/6/)历史段、[Qwen2-VL 原文](https://qwenlm.github.io/blog/qwen2-vl/) 和现更名仓 [10-01–03 主干](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-10-01&until=2024-10-03)，72B [基础](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)及 [AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)可见版本。 | 已检查 | 主干历史过滤为空，两个官方工件历史本窗无新权重。 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)、[API 更新史](https://api-docs.deepseek.com/updates/) 09-05→12-10、[V2.5 工件史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)与 [V2 主干过滤](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-10-01&until=2024-10-03)。 | 已检查 | 主干过滤为空，接口与工件相邻节点无窗内独立新增。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog)的历史段 09-30 到后继条目，以及 [官网 GitHub 组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 09-30 的联网搜索和文件管理早于本窗，所核公开产品记录无另一个本窗机制。 |
| SRC-TENCENT-HUNYUAN | 按用户指示全源及已识别同身份停止。 | 受阻 | 等待用户明确解除停止、原站可用，仅届时按本日定点重开。 |
| SRC-ZAI | [Research 首屏](https://www.zhipuai.cn/zh/research)、[第2页](https://www.zhipuai.cn/zh/research?page=2)、[Release 说明](https://docs.z.ai/release-notes/new-released)、[CogVideo 主干](https://github.com/zai-org/CogVideo/commits/main/?since=2024-10-01&until=2024-10-03)与 [GLM-4 主干](https://github.com/zai-org/GLM-4/commits/main/?since=2024-10-01&until=2024-10-03)。 | 受阻 | CogVideo main 实见四提交分布于 BJT 10-01、10-03；GLM-4 主干查询为空。原 Research 当期独立目录未取得。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[组织仓](https://github.com/ByteDance-Seed)与 2024 分类历史分页。论文页 0/20/40/60 为 19/18/10/0，博客为 2/0/0/0。 | 受阻 | 原站日期字段换算见来源记录；文章列表实际少于接口声明的 52/31，不用出现三条名义 10-02 的归档日期倒推为同期首发。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE Release](https://github.com/PaddlePaddle/ERNIE/releases)、[仓库主干日期过滤](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-10-01&until=2024-10-03)及 [千帆历史版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)。 | 受阻 | 主干查询为空，现存发布日志无本窗独立技术原件。原博客最近可定位快照已在 2025-06，不能回推完整旧日目录。 |
| SRC-XIAOMI-MIMO | [官方站](https://mimo.xiaomi.com/)、[组织仓](https://github.com/XiaomiMiMo)、[首期技术原文 v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该研究系列在 2025 年出现。 |
| SRC-MINIMAX | [英文目录](https://www.minimax.io/blog)、[中文目录](https://www.minimaxi.com/blog)、[技术博客](https://code.minimax.io/docs/techblog)、[组织仓](https://github.com/MiniMax-AI)。双语或地区 API 第8/9/10页各为 6/5/0。 | 受阻 | 英文到 2025-02，中文到 2024-10-23，旧新闻可定位快照到 2025-05；Video-01 及 API 的迁移日期不能填本窗。 |
| SRC-ARXIV | 核 [原整榜 02:09:29Z](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new)、14:35:16Z 与 15:39:38Z 同摘要；Wednesday 2 October 含 385 New / 59 Cross / 327 Replacement，共 771 个不同 arXiv ID。按注册表主题筛选，日期/分类交界在来源笔记。 | 已检查 | 原榜可证普通批及当期版本；与 DataCite 登记数分开。未把宽列表等同候选。具名旧稿、修订或停止见 §5 与筛选笔记。 |
| 表外：[Kyutai](https://github.com/kyutai-labs/moshi) | 仅对 Cross #395 的作者 09-18 原 PDF、同期 README 与 10-02 exact arXiv PDF 做定点比较。 | 已检查 | 本窗为后到收录。预印本比较见原始记录，审阅按 09-18 公开归属。 |
| 表外：[BlackForestLabs](https://bfl.ai/blog/24-10-02-flux) | 按具名的 FLUX1.1 [pro] / BFL API 联合公告，核 14:56Z 元字段、速度对照与独立画廊盲评的角色。 | 已检查 | 未披露版本所用执行路径、比较负载和质量等价；API 功能变化的发布事实不作设计候选。 |
| 表外：[LiquidAI](https://www.liquid.ai/blog/liquid-foundation-models-our-first-series-of-generative-ai-models) | 只核初代 LFM 原件具名线索、官方页面日期字段和技术角色。 | 已检查 | 原文标 09-30，最晚可能归属不达本窗。定点交相应日报，未纳入本窗。 |
| 表外：[NVIDIA-NVLM](https://huggingface.co/api/models/nvidia/NVLM-D-72B/commits/main) | 检查既有 NVLM-D-72B 官方权重、加载代码和随后版本是否有 10-02 同角色增量。 | 已检查 | 原权重和代码均 BJT 10-01，近日后继 safetensors 变体按其官方时间处理，无本窗独立新工件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Realtime API 公测与中断状态](https://openai.com/index/introducing-the-realtime-api/) | 2024-10-02 | 持续 WebSocket 的双向音频和播放控制界面，让取消、已听到的内容和历史状态可分别表达。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#streaming-multimodal-identity-不止是-token-type) 的可见前缀与 interrupt frontier |
| [Prompt Caching 的可观察复用](https://openai.com/index/api-prompt-caching/) | 2024-10-02 | 用最长可复用前缀和 usage 计数将请求复用与普通重算区分。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#可复用前缀的-admission-与命中口径) 的前缀身份、淘汰与费用 |
| [Model Distillation 的平台化链路](https://openai.com/index/api-model-distillation/) | 2024-10-02 | 自愿收集教师输出、筛训练数据和独立评估小模型在同平台接轨。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) 的训练/验证人口和评估复跑边界 |
| [GPT‑4o 视觉微调接口](https://openai.com/index/introducing-vision-to-the-fine-tuning-api/) | 2024-10-02 | 在同一 Chat 类型训练数据中正式支持可指定图像的监督输入。1 + 2 + 2 = 5 | 深入完成 | 仅报告：特定模型服务契约 |
| [音素监督的表示取舍](https://arxiv.org/html/2410.00025v1) | 2024-10-02 | 按层更新音素分类与量化，比较语言辨识和表达。2 + 1 + 2 = 5 | 标准完成 | 仅报告：语料切片 |
| [Tracr 的学习式反编译](https://arxiv.org/html/2410.00061v1) | 2024-10-02 | 区分程序源码完全匹配和输出等价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控合成族 |
| [M2Distill 的模态稳定与策略保留](https://arxiv.org/html/2410.00064v1) | 2024-10-02 | 将图像、语言表示与动作分布分别稳定。2 + 2 + 2 = 6 | 标准完成 | 仅报告：LIBERO 任务 |
| [交互式推测规划](https://arxiv.org/html/2410.00079v1) | 2024-10-02 | 区分近似计划、异步校验与用户可见顺序。2 + 2 + 2 = 6 | 深入完成 | 仅报告：普通交互规划的回退证据 |
| [ACE 的长上下文条件单元](https://arxiv.org/html/2410.00086v1) | 2024-10-02 | 成组文字、图像与目标位显式组织可见域。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务对照 |
| [Scheherazade 问题链](https://arxiv.org/html/2410.00151v1) | 2024-10-02 | 同算术题族分开链长和向前、向后依赖。2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部设计反证 |
| [Gaussian 概念子空间](https://arxiv.org/html/2410.00153v1) | 2024-10-02 | 比较单探针差异与多方向分布估计。2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针及受控干预 |
| [KV-Compress 的按头逐页回收](https://arxiv.org/html/2410.00161v1) | 2024-10-02 | 按请求、层、头组织 KV 页，处置逻辑剪裁和实际归还显存的差额。3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-PAGED-ATTENTION` [Ch47 空洞与回收](../../../../books/part-05-inference-system/47-pagedattention.md#当-token-已被淘汰block-仍可能无法回收) |
| [SSR 的对齐和语音压缩](https://arxiv.org/html/2410.00168v1) | 2024-10-02 | 以训练对齐定义语音分段，再分别测输出和保词。2 + 2 + 2 = 6 | 标准完成 | 仅报告：对齐和文本能力切片 |
| [图表实体与关系分测](https://arxiv.org/html/2410.00193v1) | 2024-10-02 | 分开图中实体、关系和由背景知识补全的测量。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的测量和背景旁路 |
| [多模态生成端到端分解](https://arxiv.org/html/2410.00215v1) | 2024-10-02 | 在不同 I/O 任务下区别 GPU 等待、Attention 和线性算子。2 + 2 + 2 = 6 | 深入完成 | 仅报告：具名系统与负载 |
| [基础模型通信与负载建模](https://arxiv.org/html/2410.00273v1) | 2024-10-02 | 把拓扑、二维 TP、带宽和重算放在统一性能估计中。2 + 2 + 2 = 6 | 标准完成 | 仅报告：分析模型 |
| [多对象生成的文字表示串扰](https://arxiv.org/html/2410.00321v1) | 2024-10-02 | 把对象文本上下文引入的混放和单对象控制分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 encoder 与生成器 |
| [注意力分解与回路追踪](https://arxiv.org/html/2410.00340v1) | 2024-10-02 | 分出奇异分量的分数贡献、干预和前向变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 GPT‑2/IOI |
| [FedPT 的边缘代理式蒸馏](https://arxiv.org/html/2410.00362v1) | 2024-10-02 | 小模型联邦更新与服务端大小模型 proxy 校验分工。2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟联邦负载 |
| [多模态似然组合约束](https://arxiv.org/html/2410.00363v1) | 2024-10-02 | 分离解码时的模型内评分对照与模型间组合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控解码开销 |
| [AHA 的普通操作失败诊断](https://arxiv.org/html/2410.00371v1) | 2024-10-02 | 对受控失败分开视觉检测、解释与执行改正。2 + 2 + 2 = 6 | 标准完成 | 仅报告：台架证据 |
| [上下文非调用与真实知识删除](https://arxiv.org/html/2410.00382v1) | 2024-10-02 | 区分行为不答和知识是否仍可表示。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的可测行为与真值 |
| [确定性校准与问题是否开放](https://arxiv.org/html/2410.00423v1) | 2024-10-02 | 把是否确定的预测和解码温度调节分离。2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定题型和口径 |
| [ManiSkill3 的多环境 GPU 仿真](https://arxiv.org/html/2410.00425v1) | 2024-10-02 | 同入口分配不同环境和模型状态，独立计物理、渲染与观测交付。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的仿真与真实边界 |
| [LayerKV 的逐层驻留与准入](https://arxiv.org/html/2410.00428v1) | 2024-10-02 | 由 decode 的预测余量控制 prefill 进入，再按层分配和卸载 KV。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#ttft-不等于-prefill-kernel-time) 的 TTFT、TPOT 和准入压力 |
| [FlipGuard 的更新反退约束](https://arxiv.org/html/2410.00508v1) | 2024-10-02 | 把已有正确偏好与本轮新增适应分开验收。2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限偏好人口 |
| [TPI-LLM 的异构边缘互联](https://arxiv.org/html/2410.00531v1) | 2024-10-02 | 分解 tensor parallel 的通信启动与滑窗权重预取。2 + 2 + 2 = 6 | 深入完成 | 仅报告：边缘台架 |
| [稀疏近最坏组的优化界](https://arxiv.org/html/2410.00690v1) | 2024-10-02 | 风险间隙与活跃组数共同改变采样复杂度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界凸问题 |
| [BabelBench 的混合数据执行判据](https://arxiv.org/html/2410.00773v1) | 2024-10-02 | 247 个普通分析题分别验读取结构、代码与输出。2 + 2 + 2 = 6 | 标准完成 | 仅报告：本地受控资料和执行 |
| [四张 MI250X 的数据路径矩阵](https://arxiv.org/html/2410.00801v1) | 2024-10-02 | 按 GCD 和传输接口分开直访、拷贝、MPI 与 RCCL。2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限节点 |
| [视觉热词辅助的语音识别](https://arxiv.org/html/2410.00822v1) | 2024-10-02 | 将候选视觉热词与声学主读出分路再融合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：四个图像配对数据集 |
| [RAG 路径的内部归因](https://arxiv.org/html/2410.00857v1) | 2024-10-02 | 在受控事实问答中区分检索读出和参数路径。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测层位和提示 |
| [冗长机器翻译的评分偏差](https://arxiv.org/html/2410.00863v1) | 2024-10-02 | 分别测回复额外内容和实际译文。2 + 1 + 2 = 5 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的评价人口和混杂 |
| [MAP 的视觉扫描与遮盖](https://arxiv.org/html/2410.00871v1) | 2024-10-02 | 比较扫描顺序、遮盖和 Mamba/Transformer 交替安放。2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉与点云切片 |
| [L-Mul 的算术近似和实现边界](https://arxiv.org/html/2410.00907v1) | 2024-10-02 | 分开 bit-level gate 估值、计算误差与可实现硬件支出。2 + 2 + 2 = 6 | 深入完成 | 仅报告：数值模拟 |
| [Atomic Inference v2 的事实和句子输入对照](https://arxiv.org/html/2305.13214v2) | 2024-10-02 | 把同 NLI 任务的事实分解与句段对照，同时测试改写风险。重要修订，不重复评分 | 深入完成 | 仅报告：ANLI 和受控文本 |
| [SwitchHead v3 的同 MAC 对照](https://arxiv.org/html/2312.07987v3) | 2024-10-02 | 在既有 SwitchHead/SwitchAll 之外，以实际执行容量约束评价 baseline。重要修订，不重复评分 | 深入完成 | 仅报告：旧方法的新配置对照 |
| [SpeedUpNet v4 的负条件分支](https://arxiv.org/html/2312.08887v4) | 2024-10-02 | 新增无需额外负分支前向时保留负提示影响的目标。重要修订，不重复评分 | 深入完成 | 仅报告：指定 diffusion 采样与短步条件 |
| [FiTv2 的可变网格与扩规模修订](https://arxiv.org/html/2402.12376v2) | 2024-10-02 | 明确旧灵活空间位置之外的模型规模和数值调整。重要修订，不重复评分 | 深入完成 | 仅报告：受控 ImageNet 生成与架构组合 |
| [视觉类比评测 v3 的示例与采样对照](https://arxiv.org/html/2403.04732v3) | 2024-10-02 | 在旧版 1-shot 与自一致投票之外，单列提示示例数量与结果方差的受控比较。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的组件诊断与样本边界 |
| [新增知识 SFT 的拒答与评价修订](https://arxiv.org/html/2405.05904v3) | 2024-10-02 | 把拒答改变和实际答对分开，明确虚构新事实会改变混杂。重要修订，不重复评分 | 深入完成 | 仅报告：具名事实任务与评价边界 |
| [LUMA v2 的标签噪声评价对照](https://arxiv.org/html/2406.09864v2) | 2024-10-02 | 分开同一多模态输入中的标签噪声比例和 uncertainty 输出。重要修订，不重复评分 | 深入完成 | 仅报告：作者噪声切片 |
| [MMNeuron v2 的阈值与消融范围](https://arxiv.org/html/2406.11193v2) | 2024-10-02 | 在旧的 silent-neuron 描述之外补阈值敏感性和跨尺寸的对照。重要修订，不重复评分 | 深入完成 | 仅报告：选择性失活与受测模型 |
| [OMG-LLaVA v2 的骨干与对象投影消融](https://arxiv.org/html/2406.19389v2) | 2024-10-02 | 以新增模型和接口配置对照核原像素问答路径。重要修订，不重复评分 | 深入完成 | 仅报告：受限骨干和分割任务 |
| [知识神经元 v3 的相同事实对措辞差异](https://arxiv.org/html/2408.03247v3) | 2024-10-02 | 分开同一事实、语言实现和神经元分数稳定性。重要修订，不重复评分 | 深入完成 | 仅报告：有限模板、事实和层位 |
| [LLaMA3-70B W8A8 v2 的校准敏感性](https://arxiv.org/html/2408.15301v2) | 2024-10-02 | 增加 LLaMA3.1-70B-Instruct 双向尺度平衡的校准来源、样本数与统计量消融。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) 的量化形状与分布适配 |
| [CPL v2 的规划与解答偏好采样对照](https://arxiv.org/pdf/2409.08642v2) | 2024-10-02 | 分别扩大规划和解答步骤的数据，反驳更多步骤对一定更好的假设。重要修订，不重复评分 | 深入完成 | 仅报告：限定于 MATH、BBH、GPQA 与作者生成的搜索状态 |
| [Block-Attention v3 的位置消融与指标纠错](https://arxiv.org/html/2409.15355v3) | 2024-10-02 | 增加同为分块微调的无位置重编码对照，且明确修订 Mistral 复合精度。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) 复用段状态的身份和同 mask 训练约束 |

## 4. 证据与知识整合

### [Realtime API 公测与中断状态](https://openai.com/index/introducing-the-realtime-api/)

初始付费 API 公测使用 gpt-4o-realtime-preview；普通 WebSocket、事件和函数调用是外部行为。同期 [19:21:17Z 公共仓](https://web.archive.org/web/20241001192117id_/https://github.com/openai/openai-realtime-api-beta)固定在 [50e43b9 client.js](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js)，server speech_started 发出 conversation.interrupted，由应用管理是否调用取消。音频消息有 item ID 和已听样本数时，另发 truncate 并把样本数按采样率折成毫秒，无 ID 路径只发 cancel。无本地播放已停止、远端状态原子回滚或请求时延保证。10-17 的 Chat Completions 音频和 10-30 的语音缓存不属于首发协议。

### [Prompt Caching 的可观察复用](https://openai.com/index/api-prompt-caching/)

原 Monitoring Cache Usage 节写从 1024 token 起按 128 token 递增，并在 usage 中给 cached_tokens。原公告通常空闲 5–10 分钟清理、最长为最后一次使用后一小时，且称组织间不共享。它是该版 API 的观察与承诺范围，不能推出真实 Tensor 地址、任意组织内部隔离、跨模型重放或稳定命中 SLO。

### [Model Distillation 的平台化链路](https://openai.com/index/api-model-distillation/)

原链路将 opt-in Stored Completions、现有 Fine-tuning 和可单独运行的 Evals beta 分开，先建目标模型基线，逐次用策选训练样例适配小模型，再回到 evaluator。日志并非可直接复用的训练真值，质量、同源和外部测试仍独立。未公开内部蒸馏算法或可泛化负载结果。

### [GPT‑4o 视觉微调接口](https://openai.com/index/introducing-vision-to-the-fine-tuning-api/)

原训练格式与 Availability 固定到 gpt-4o-2024-08-06 和付费开发者。作者和合作方案例分别涉及定位/理解、文档与布局，样本人口和模型配置不同，不能归因预训练架构、普遍自动化能力或通用 SFT 质量。视觉训练 API 与公开 Realtime 音频 beta 的角色分开。

### [音素监督的表示取舍](https://arxiv.org/html/2410.00025v1)

[同期原榜 New #12](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item12)。§2.1–2.5 固定各层与 k-means，§3/Figs.1–2 和 T1 联看 ABX、语言建模和重合成。某些层的语境稳定提升伴表达损失，低 ABX 不能代理听感。

### [Tracr 的学习式反编译](https://arxiv.org/html/2410.00061v1)

[同期原榜 New #31](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item31)。§§3.1–3.2/Figs.4–5 给 RASP 程序和权重序列化，§4/Figs.6–8 的测试分别报告序列完全匹配和功能等价。给定真实前缀时，约 30% 的程序完全匹配，41% 功能等价。自回归生成时，这两项分别为 26% 和 73%。结果限 Tracr 编译的生成程序和论文的测试判据。

### [M2Distill 的模态稳定与策略保留](https://arxiv.org/html/2410.00064v1)

[同期原榜 New #32](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item32)。§III/Fig.2 对齐跨任务的视觉、语言表示和 GMM 策略分布，§IV/Figs.3–4 对照 LIBERO 任务序列的成功率和表示偏移。t-SNE 是诊断，顺序、回放与真实控制另验。

### [交互式推测规划](https://arxiv.org/html/2410.00079v1)

[同期原榜 New #39](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item39)。§§3.1–3.2/Figs.2–3 将推测步骤的异步核验与面向用户的顺序呈现分开，§§4–5 对照相符率、额外 token 与模拟或受控响应延迟。收益受近似准确率、核验与重做影响，只取无外部动作的前置规划证据。

### [ACE 的长上下文条件单元](https://arxiv.org/html/2410.00086v1)

[同期原榜 New #44](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item44)。§2.1–2.2/Figs.2–3 规定条件单元图文位置和帧级文字读取，历史 self-attention 与它分开。§3 的数据合成和挖掘过程与 §4 的评测分开。Table 1 报 MagicBrush，Table 2 的人评分别打提示遵从和视觉质量。同一主干不保证任意组合和历史保真。

### [Scheherazade 问题链](https://arxiv.org/html/2410.00151v1)

[同期原榜 New #58](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item58)。§2/Fig.1 明确题间答案传播，§3/Fig.2、Table1 分列链长和方向。o1-preview 的向后切片是少数选题和快照的初验，题链变化同时影响输入和累积错误。

### [Gaussian 概念子空间](https://arxiv.org/html/2410.00153v1)

[同期原榜 New #59](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item59)。§3 的多线性探针估计分布及 faithfulness/plausibility，§4.2–4.4 对照单向量和条件干预。训练人口、层与概念限制方向，干预有效不证明唯一语义。

### [KV-Compress 的按头逐页回收](https://arxiv.org/html/2410.00161v1)

[同期原榜 New #61](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item61)。§4.1 与 Fig.5 将 GQA 组内 query 评分汇合，每请求/层/KV-head 独立页表。Alg.1 文面省略目的推进，采用[同期 CUDA 代码](https://github.com/IsaacRe/vllm-kvcompress/blob/17da8eb5c6cfd99a2bb1f51c4e79e039a895dda1/csrc/kvcompress_eviction_kernels.cu#L223-L294)核 move_count 递进、不同目的槽与读取资格。§5 的 vLLM 0.6.0 fork、eager、16 block、L4/8B 与 H100/70B-FP8 分开；较大可行 batch 与各任务质量损失、排序搬运均计。Ch47 采用已明确淘汰的空槽直接接回尾部 live KV，限同请求、层和头。

### [SSR 的对齐和语音压缩](https://arxiv.org/html/2410.00168v1)

[同期原榜 New #64](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item64)。§3.1–3.3 以对齐器和分段聚合压缩表示，再在分阶段蒸馏和微调中校验。§4.3–4.4/§5.1 把对齐、任务和文字保留指标分开，换口音、边界及运行时延需另验。

### [图表实体与关系分测](https://arxiv.org/html/2410.00193v1)

[同期原榜 New #76](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item76)。§2 控制真实/合成图，§§3–5 分比较实体识别、边与推理，以及额外背景。有限 GPT‑4V、GPT‑4o、Gemini 及特定提示支持排查 shortcut，不能给视觉关系能力作普遍结论。

### [多模态生成端到端分解](https://arxiv.org/html/2410.00215v1)

[同期原榜 New #90](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item90)。§§III–V/Table III/Figs.3–6 分开展示 Code Llama、Seamless、Chameleon 和 HSTU。SDPA/compile 及设备未来优化来自不同路线，峰值不能拼。先核算子间空窗、序列长度、batch 和质量支持再判断瓶颈。

### [基础模型通信与负载建模](https://arxiv.org/html/2410.00273v1)

[同期原榜 New #116](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item116)。§§II–IV 的通信模型用附录 C 的 Perlmutter A100 collective 实测核对，B200 大规模训练天数是模型外推。1D/2D TP 的拓扑、global batch、流水与重算分别对照，不能把模型图改称真实运行。

### [多对象生成的文字表示串扰](https://arxiv.org/html/2410.00321v1)

[同期原榜 New #139](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item139)。§3.1–3.2/Figs.1–3 分开单/多对象表征并作受限干预，§4 比较属性错配、缺失与生成结果。cross-attention 图只支撑具名设置，无法独立证明所有错配来自文字 encoder。

### [注意力分解与回路追踪](https://arxiv.org/html/2410.00340v1)

[同期原榜 New #147](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item147)。§§4.1–4.3、5.1–5.4 比较 QK 分解、保去方向及现有 circuit。softmax 和后层仍耦合，有限 IOI 不证明所有模型的唯一结构或概念线性化。

### [FedPT 的边缘代理式蒸馏](https://arxiv.org/html/2410.00362v1)

[同期原榜 New #163](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item163)。§3/Fig.1 及 §4/Figs.2–4 给客户端、聚合、proxy tuning 和回蒸馏，比较 FedAvg 与不同代理大小。训练与真实设备分开，不认为传小模型即获得隐私或实测网络承诺。

### [多模态似然组合约束](https://arxiv.org/html/2410.00363v1)

[同期原榜 New #164](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item164)。§4.1–4.3/Figs.1–3 描述单模型与多模型的似然组合。§§5–6/Table 1、Tables 2–3 分开比较单模型修正和多模型组合。可用阈值、图像语义、额外前向和同权重控制不能互换，局部结果不等训练改良。

### [AHA 的普通操作失败诊断](https://arxiv.org/html/2410.00371v1)

[同期原榜 New #168](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item168)。§§3–4/Fig.2、Table 1 记录普通模拟操纵与训练数据，§5/Table 2 及下游任务实验分报失败检测、解释和后续任务结果，说明不能从解释内容或已知任务命中推出开放机器人安全与未知失效控制。

### [上下文非调用与真实知识删除](https://arxiv.org/html/2410.00382v1)

[同期原榜 New #174](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item174)。§§3.1–3.3、4.2–4.4、5 的遗忘/保留对照和内部观察只用于防御性解释。少回答与实质删除的证据权限分别记录，不展开抽取或绕过流程。

### [确定性校准与问题是否开放](https://arxiv.org/html/2410.00423v1)

[同期原榜 New #192](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item192)。§2/Eq.2、Figs.1–3 对 next-token 概率的归一化峰度按题型比较，归一化参照同词表的一热分布。§§3–4 再比较 DetBlock 和温度调节，输出分布的集中程度不能判定答案唯一。

### [ManiSkill3 的多环境 GPU 仿真](https://arxiv.org/html/2410.00425v1)

[同期原榜 New #193](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item193)。§3.1–3.5 和 §4 分物理 batch、渲染数据传输和训练评测。不同环境类型或传感器会改容量和步率，受控 GPU 仿真不能确认真实动作、自然场景或跨设备时延。

### [LayerKV 的逐层驻留与准入](https://arxiv.org/html/2410.00428v1)

[同期原榜 New #195](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item195)。§3.1/Alg.1 用历史 decode 和当前进度估算允许的 prefill。§3.2/Fig.3 把逐层块与传输就绪绑定。§5 的 7B–70B、到达率、分位、连接硬件与目标阈值需相同再比较，调度预测不提供任意 SLO。

### [FlipGuard 的更新反退约束](https://arxiv.org/html/2410.00508v1)

[同期原榜 New #234](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item234)。§4/Fig.2 和 §5/T1 以负向翻转率、原任务和新任务对照。模型评分与训练/检验目标可能同源，限于给定数据、任务和约束，不推出其他能力或安全不退。

### [TPI-LLM 的异构边缘互联](https://arxiv.org/html/2410.00531v1)

[同期原榜 New #248](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item248)。§3.1–3.3/Figs.2–4 分别建模 AllReduce 往返和滑窗权重预取，§4 的有限模型、RAM、链路和分片比较限定。加载、稳定 decode、文件布局不合成一个速度数字。

### [稀疏近最坏组的优化界](https://arxiv.org/html/2410.00690v1)

[同期原榜 New #304](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item304)。§2.1、§§3–4/T1、Figs.1–2 区别给定 λ 和自适应未知 λ，sleeping-bandit 只计可用近最坏组。在论文 oracle、有界凸和 uniform 稀疏性条件下，不外推大模型墙钟或非凸界。

### [BabelBench 的混合数据执行判据](https://arxiv.org/html/2410.00773v1)

[同期原榜 New #338](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item338)。§§2.1–2.3/T1 与 §3 的代码/最终结果框架，按输入形式和错误原因对照。只核良性封闭数据/执行，不推出联网自动化或真实数据治理。

### [四张 MI250X 的数据路径矩阵](https://arxiv.org/html/2410.00801v1)

[同期原榜 New #346](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item346)。Fig.1、Figs.2–10/Tables I–II 在单节点八 GCD 区分 host-device、同卡和跨卡直访、拷贝及点对点 MPI。Figs.11–12 另报 collective，并区分 peer 数、接口和消息大小。结果不外推跨节点，也不合并不同路径声称整训倍率。

### [视觉热词辅助的语音识别](https://arxiv.org/html/2410.00822v1)

[同期原榜 New #351](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item351)。§3.1–3.3 及 §4.2–4.3 看视觉候选、纯音频和普通融合的 WER。相关图能补稀见词，也会带来错误候选，部署须控制图音语境，不具净提速实测。

### [RAG 路径的内部归因](https://arxiv.org/html/2410.00857v1)

[同期原榜 New #362](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item362)。原 Methods/Results 对外部内容和主语做 attribution 和局部 attention 干预。Llama/Phi 与输入构造限制结果，不能由局部路径变化推出参数知识未使用或真实检索可靠。

### [冗长机器翻译的评分偏差](https://arxiv.org/html/2410.00863v1)

[同期原榜 New #366](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item366)。§2–3.2/Tables1–2 以 WMT24 原任务和剔除/重筛后的 MetricX23、人工 MQM 对照。筛选改变人口而非改了翻译器，排序变化不能证明真实翻译更准。

### [MAP 的视觉扫描与遮盖](https://arxiv.org/html/2410.00871v1)

[同期原榜 New #369](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item369)。§§3–5/T1–3/Figs.2–5 分开 AR/MAE、mask 和次序，在混合模型上再测 2D 与 3D。只能支持受测拓扑和预训练组合，不推通用优势。

### [L-Mul 的算术近似和实现边界](https://arxiv.org/html/2410.00907v1)

[同期原榜 New #384](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item384)。§2.2–2.3 和 §3.2–3.3 给误差分析与局部替代，T1 的旧硬件单位算术估算并非该原型。无同工艺积加器、缓冲和请求测量，不采名义能耗百分比为真实性能。

### [Atomic Inference v2 的事实和句子输入对照](https://arxiv.org/html/2305.13214v2)

[同期原榜 Replacement #466](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item466)。对读 [前一精确版 2305.13214v1](https://arxiv.org/html/2305.13214v1)。§4.2–4.6/Table1 对照生成事实和直接句子，分开用 atoms 训练及推理时重组。v1 已有 FGLR 与生成事实，只采用 v2 显式输入粒度和 OOD 边界，不把分解产物当独立可核事实。

### [SwitchHead v3 的同 MAC 对照](https://arxiv.org/html/2312.07987v3)

[同期原榜 Replacement #502](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item502)。对读 [前一精确版 2312.07987v2](https://arxiv.org/html/2312.07987v2)。v2 已有 SwitchAll，并非 v3 首提。v3 §3.5 明列 MAC-matched，Appendix T7–8 补 RoPE/no XL-cache 下困惑度、zero-shot 和显存。模型计算估计与真实 kernel/路由开销分开，比较只依论文模型和任务。

### [SpeedUpNet v4 的负条件分支](https://arxiv.org/html/2312.08887v4)

[同期原榜 Replacement #505](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item505)。对读 [前一精确版 2312.08887v3](https://arxiv.org/html/2312.08887v3)。v3 已有 CFG 加速思路和 attention normalization。v4 §3.2 训练负/正偏移，Fig.5 报固定正提示改负提示的效果，§4 的步数与视觉对照有限。条件控制改良不保证任意负指令屏蔽或全生成质量。

### [FiTv2 的可变网格与扩规模修订](https://arxiv.org/html/2402.12376v2)

[同期原榜 Replacement #524](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item524)。对读 [前一精确版 2402.12376v1](https://arxiv.org/html/2402.12376v1)。v1 已有二维位置与尺寸外推。v2 §IV-C/V-C 增 QK-Norm、训练和采样配置及组选型，Fig.7/8 分 no-CFG scaling 和 CFG。不能把分辨率外推或 FID 提升归于一个组件，吞吐随真实 token 网格和硬件另验。

### [视觉类比评测 v3 的示例与采样对照](https://arxiv.org/html/2403.04732v3)

[同期原榜 Replacement #533](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item533)。对读 [前一精确版 2403.04732v2](https://arxiv.org/html/2403.04732v2)。v2 与 v3 的 Table 2 均有 GPT‑4V/Gemini 的 1-shot 与自一致采样结果。v3 新增 App. A.1/Fig.4，在 Raven 最容易的 20 题用 GPT‑4V 比较 0 至 4 个示例，每档运行 4 次。该子集上随示例数增加，平均准确率略升、方差下降。Fig.2–3 的 3 道人工题分段解释已在 v2；结果的适用范围限于指定题型与评测预算。

### [新增知识 SFT 的拒答与评价修订](https://arxiv.org/html/2405.05904v3)

[同期原榜 Replacement #565](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item565)。对读 [前一精确版 2405.05904v2](https://arxiv.org/html/2405.05904v2)。v2 已有主结果、OOD 与答题率。v3 Table 3 把旧答题率对照移入正文；新的 §3.1 与 App. F 说明伪事实构造会使表面上未知的样本与真实未知事实不同。其余分布与拟合细节多沿用前版。新增依据只用于限定样本与拒答的解释。

### [LUMA v2 的标签噪声评价对照](https://arxiv.org/html/2406.09864v2)

[同期原榜 Replacement #594](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item594)。对读 [前一精确版 2406.09864v1](https://arxiv.org/html/2406.09864v1)。v1 已讨论标签噪声并有多模态不确定性数据，v2 Fig.6 单列不同噪声比例下不确定性估计及基线变化。不同标签生成、模态和可信度指标须分开，合成扰动不代任意真实校准。

### [MMNeuron v2 的阈值与消融范围](https://arxiv.org/html/2406.11193v2)

[同期原榜 Replacement #596](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item596)。对读 [前一精确版 2406.11193v1](https://arxiv.org/html/2406.11193v1)。v1 已有 vision encoder silent neurons。v2 App.F T6–8 对照 1%、5% 阈值，给 LLaVA-NeXT-13B 失活的任务差。对神经元的统计和干预随模型/选择人口变化，不宣布域语义唯一定位。

### [OMG-LLaVA v2 的骨干与对象投影消融](https://arxiv.org/html/2406.19389v2)

[同期原榜 Replacement #605](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item605)。对读 [前一精确版 2406.19389v1](https://arxiv.org/html/2406.19389v1)。v1 已有 mask 作为对象条件及回答格式、segmentation embedding 的对应消融。v2 T7–8 新给 LLM 骨干与 object-centric visual token projector 的替代比较。仍限训练资料、对象注释和分割输出协议，不推任意视觉骨干互换。

### [知识神经元 v3 的相同事实对措辞差异](https://arxiv.org/html/2408.03247v3)

[同期原榜 Replacement #635](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item635)。对读 [前一精确版 2408.03247v2](https://arxiv.org/html/2408.03247v2)。v2 已有知识检索与 shortcut 的因果干预，v3 App.E/Table7–8 报两种不同变化：各事实之间差及同事实改写。系数和干预只支持所用模型与模板，不能以激活、归因或相同实体断言储存位置固定。

### [LLaMA3-70B W8A8 v2 的校准敏感性](https://arxiv.org/html/2408.15301v2)

[同期原榜 Replacement #654](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item654)。对读 [前一精确版 2408.15301v1](https://arxiv.org/html/2408.15301v1)。混合组和 weight/activation 的双向平滑已在 v1。v2 §5.4 Figs.21–23 才逐一比较所选 GPQA/WG/PQ 切片、1 与 8 个 GPQA 样本及所选统计量。放缩保持未量化的矩阵乘积；在这组模型的量化准确率相近不能证明一个样本能校准所有模型或实时 kernel 兑现吞吐。

### [CPL v2 的规划与解答偏好采样对照](https://arxiv.org/pdf/2409.08642v2)

[同期原榜 Replacement #665](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item665)。对读 [前一精确版 2409.08642v1](https://arxiv.org/pdf/2409.08642v1)。[09-17 对 v1 的审阅](../../09/17/README.md)已涵盖规划级 MCTS、异父状态不可乱配和原 Step-APO。v2 PDF §3.5/Fig.3 新增从每类一对出发的分步对照：先扩大规划对时作者各任务有增益，再扩大解答对时出现退步。样本数和选择分布随之变化，未隔离更普遍的比例或 RL 扩尺度规律。v1 PDF §§4.5–4.6 只有计划格式与偏好目标对照，不包含这张数据构建图。

### [Block-Attention v3 的位置消融与指标纠错](https://arxiv.org/html/2409.15355v3)

[同期原榜 Replacement #687](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item687)。对读 [前一精确版 2409.15355v2](https://arxiv.org/html/2409.15355v2)。[v1 已审](../../09/26/README.md) 及 exact v2 已有分块、RoPE 重定位、同 mask 微调和 32K / 50 token 的预载 TTFT。v3 §§3.3、3.5/T1 新增两个 w/o-pos 行；混合均值 Llama3 68.4→63.9、Mistral 62.3→58.8。摘要仍是 62.8，与修订正文/T1 矛盾，保留正文口径和冲突，不移植 62.8。预载 TTFT 未计预计算/保存成本；现有 Ch45 已写必要回退。

## 5. 缺口与下一步

- 本窗无尚可执行项。源级保留和被排除论文的具名依据见 [来源记录](../_sources/daily-20241003/SOURCE_EVIDENCE.md) 与 [排除笔记](../_sources/daily-20241003/PAPER_NOTES.md)。
- **本窗终态保留项**。OpenAI、Anthropic、Google Research、Meta FAIR、智谱、Seed、百度、MiniMax 的历史目录缺口见 §2 各行。取得含 10 月 2 日可核原件的官方日索引、当时原站等价快照，或 Seed 当年分页覆盖遗漏条目时，在对应源定点重开。Google 已明确停止的原件须解除当前停止并恢复可读原件，混元全源及同身份须用户明确解除停止且原站可用，才按身份定点重开。以上各项不用于正面证据、Books 或无遗漏判断。
- NVLM 既有权重与加载码归 10 月 1 日，Moshi 原始完整论文归 9 月 18 日。10 月 2 日完整 arXiv 收录是后到目录角色；原件时间及精确正文对读见 [来源记录](../_sources/daily-20241003/SOURCE_EVIDENCE.md#具名版本与发布)。当前报告不为错日工件追加候选。Seed 目录日期跨到 10 月 3 日及已证的智谱 / Meta 后继日期只留接力，不阻塞本窗。

## 6. 复核

复核者：/root/weekly_projects（非作者，整日报验收），/root（非作者，首批准入及 Books 写前、写后复核）。

结论：通过

独立复核重解析 02:09:29Z 至当日停止点的原整榜，771 个唯一 ID，385 New/59 Cross/327 Replacement，逐一对齐正本锚点、原榜角色和精确版本。复核 DevDay 四项的首发角色、官方论坛未编辑的同期帖子与 Realtime 固定 SDK，核 31 个首次候选的机制和实测边界，逐一对读 13 个重要修订的前版及本版。修正 Tracr 两种解码的实验人口、QuATS 归一化峰度和 R533 已在 v2 的 Table 2，保留 R533 新增的 Raven 样本量与方差试验。同步修正语音、图像、模型通信与 GPU 测量中用作证据的图表位置。Ch47 `INFER-PAGED-ATTENTION` 写前核 exact v1 §3.3 和固定 C++/CUDA 源；写后由非作者实际比较，仅在原临时页工作集段与下游约束之间增加针对原地回收的一段，保留索引 `0a491a5e750d788e1866eb4f1acc5ffc32120f53` 和既有工作区改动。新增 [Ch47 实际正文](../../../../books/part-05-inference-system/47-pagedattention.md#当-token-已被淘汰block-仍可能无法回收)的 marker 为 `SF-2024-ARXIV-2410-00161`。另复看固定 CUDA 的逻辑源/目的索引条件、尾部截断和读依赖，实盘与写前相差一段及空行。对 §5 与排除笔记中的近邻资料，复核 4 条窗外或表外材料、Moshi 的较早同核 PDF、10 条 New 的具名去重或证据边界、28 条 Replacement 的具名版本差异及 4 条安全身份。其余范围明确的宽榜位置只抽核题名与范围，未逐篇访问正文。V3 报告、语义范围、实际 Books 差分、内部链接和 git 差分检查通过。
