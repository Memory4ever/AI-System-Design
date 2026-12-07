# Daily Research — 2024-05-22

**规范：** V3
**窗口：** 2024-05-21 ～ 2024-05-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:13:37+08:00

## 1. 结论

- ParallelGPUOS 在运行时预判 GPU 缓冲依赖，恢复失败可能污染已经写过的其他缓冲，因此须先回载原值再重放。Ch35 补入这项恢复边界。Biathlon 同样在执行中提早判停，但针对抽样特征的统计误差，不能沿用快照的正确性约束。
- FIFO-Diffusion 以异噪队列拆分采样时钟和反馈交付，额外前视以双重计算换条件质量，活动队列不授长视频质量不变。Splitwise 的修订只增加设备与传输的观测切片，保留新仿真与旧系统原理的不同证据角色。
- [同期原榜](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new) 有 1,034 个唯一 ID，结合主题筛选、两项工程公开及一项机构研究，共保留 52 个家族，28 项深入、24 项标准，含 12 项重要论文修订不重复评分。1 项整合 Books、2 项已有覆盖、49 项保留报告。整日独立复核已通过，历史目录保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)及[SDK 工件](https://pypi.org/pypi/openai/json) 20–22 日；定点核 [05-21 首尔实践原文](https://openai.com/index/openai-safety-update/) 与 13:58Z 归档。 | 受阻 | 原文是既有制度和做法说明，无新训练、技术执行或评测证据。SDK 此窗无首工件，旧研究全目录缺日级原件。 |
| SRC-ANTHROPIC | 对读 [05-21 15:02:11Z 发布原页](https://web.archive.org/web/20240521150211id_/https://www.anthropic.com/research/mapping-mind-language-model) 和 [15:02:32Z exact 技术原页](https://web.archive.org/web/20240521150232id_/https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)，以及 [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[平台历史](https://platform.claude.com/docs/en/release-notes/overview)与[官方 SDK](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 当日 Claude 3 Sonnet 字典证据已审。RSP 回顾标 05-20；[SDK #510](https://github.com/anthropics/anthropic-sdk-python/pull/510) 当窗早开，另见后到版本，0.26.1 05-21T17:06:35Z 属北京 05-22。机构其他历史研究仍只证可见切片。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4–5](https://deepmind.google/research/publications/page/4/)、[博客 p9–11](https://deepmind.google/blog/page/10/)、[Google 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 分开 I/O 先前文章与 05-22 后资料，当前公开技术目录能看的旧条目不支撑本日完整，未读取被停止的原件。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[博客 p13–14](https://ai.meta.com/blog/?page=13)、[工程 05 月](https://engineering.fb.com/2024/05/)及[Llama3 历史](https://github.com/meta-llama/llama3/commits/main/?since=2024-05-20&until=2024-05-22)。 | 受阻 | 定点回读 [PR #135](https://github.com/meta-llama/llama3/pull/135#pullrequestreview-2068770981) 和 [原公共事件](https://data.gharchive.org/2024-05-21-13.json.gz) 证实当窗前置检查公开。旧机构研究索引仍不足。 |
| SRC-QWEN | [博客第 7–8 页](https://qwenlm.github.io/page/7/)及[主线 20–22 日](https://github.com/QwenLM/Qwen/commits/main/?since=2024-05-20&until=2024-05-22)。 | 已检查 | 05-11 与后续博文分开，近邻 05-22T09:25:14+08 为二维码文字材料，非本日机制。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、DeepSeek-V2 主线/固定 Base、Chat 工件近邻，检查 05-17 Lite 既有公告。 | 已检查 | 本日登记的 V2 主线无项目差分。仅按实际可查日期线和发布状态，不扩大到所有服务接口。 |
| SRC-MOONSHOT | [更新目录](https://platform.kimi.com/blog/posts/changelog)与[官方组织](https://github.com/MoonshotAI)，04-30 Tool Calling 至 05-29 Blog 的实际可见条目。 | 受阻 | 2024-05-21 研究目录或 API 声明缺完整日级证据。 |
| SRC-TENCENT-HUNYUAN | 按授权停止整源和已识别同身份。 | 受阻 | 仅用户恢复明确范围或提供获准原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[新闻 p4](https://www.zhipuai.cn/zh/news?page=4)、[变更日志](https://docs.z.ai/release-notes/new-released)与旧 GLM/Cog 主线；[CogVLM2](https://github.com/zai-org/CogVLM2)按模型卡固定状态对读。 | 受阻 | 首发标 05-20；入窗卡片删除一个既有参考模型行，未给新测试，#10 只是用户多卡运行反馈。旧机构论文日级目录不足。 |
| SRC-BYTEDANCE-SEED | [官方年度论文](https://seed.bytedance.com/en/public_papers) / [博客](https://seed.bytedance.com/en/research)，API 2024 type 1/2 分页。 | 受阻 | 论文 19/18/10 共 47/52；博客 2/0 共 2/31，末页 has_more=false 仍少于总数。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[文心历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)与 [ERNIE 主仓](https://github.com/PaddlePaddle/ERNIE)。 | 受阻 | 已读 [千帆 JS #539](https://github.com/baidubce/bce-qianfan-sdk/pull/539) 的本窗首开及精确实现。Preview-0518 和 70B 行只证服务入口，历史研究正文切片仍不完整。 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/)与[首代论文](https://arxiv.org/abs/2505.07608v1)定项目边界。 | 不适用 | 小米 MiMo 研究项目在 2025 才出现。 |
| SRC-MINIMAX | [官方双语博客](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、新闻 p8–10 与[官方组织](https://github.com/MiniMax-AI)。 | 受阻 | 历史页终止仍在 2024 年末或之后，不能重建 05-21 研究日目录。 |
| SRC-ARXIV | [2024-05-21 原榜](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new)与[15:48Z 复核](https://web.archive.org/web/20240521154812id_/https://arxiv.org/list/cs/new)，主题分类核 583 New/47 Cross/404 Replacement，1034 个 ID。 | 已检查 | DataCite 1,276 与 OAI 614 仅补日期角色和对象，分栏与实际准入见附录。 |
| 表外：[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | 因 New #89 定点查早期主线到 04-26 现有 vLLM 兼容，及 05-20T23:16Z 的 2bd6ca… 和 0.2.8 PyPI 路径。 | 已检查 | 代码工件状态与年代冠名分开；不以 Git 时钟证明即刻公共交付，亦不补作 0.2.8 包发布。 |

[实际来源与窗口证据](../_sources/daily-20240522/SOURCE_EVIDENCE.md) · [精确版本与筛选](../_sources/daily-20240522/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude 3 Sonnet 的稀疏字典尺度与可解释性](https://web.archive.org/web/20240521150232id_/https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html) | 2024-05-21 | 在固定 Sonnet 激活层比较字典尺度，分开激活重建、概念标注与有限行为读出。 3+2+3=8 | 深入完成 | 仅报告 |
| [Llama 3 构造器的前置检查](https://github.com/meta-llama/llama3/pull/135#pullrequestreview-2068770981) | 2024-05-21 | 在初始化分布式进程组之前校验长度和两个本地路径，限公开 PR。 1+2+1=4 | 深入完成 | 仅报告 |
| [千帆 JS 发布 Reranker 客户端代码](https://github.com/baidubce/bce-qianfan-sdk/pull/539) | 2024-05-21 | JS 客户端将 query 和 documents 交给固定重排入口，返回分数及原输入序号。 2+2+1=5 | 深入完成 | 仅报告 |
| [BSR 控制端侧视觉微调所需的激活](https://arxiv.org/html/2405.10951v1) | 2024-05-21 | 选择特征块重编程，分别约束可训练参数、激活和实际训练时间。 3+2+2=7 | 深入完成 | 仅报告 |
| [LIFL 的层级联邦聚合数据面](https://arxiv.org/html/2405.10968v1) | 2024-05-21 | 把本节点共享内存、跨节点连接及聚合容器伸缩分别配置。 3+2+2=7 | 深入完成 | 仅报告 |
| [生成式文档检索的索引瓶颈](https://arxiv.org/html/2405.10974v1) | 2024-05-21 | 分离文档索引的信息容量和查询生成器的可辨认度。 2+2+2=6 | 标准完成 | 仅报告 |
| [Flow Score Distillation 的跨视角噪声](https://arxiv.org/html/2405.10988v1) | 2024-05-21 | 按相机条件关联初始噪声，比较文本到三维的视角质量和多样性。 2+2+2=6 | 标准完成 | 仅报告 |
| [任务对话的回放样本选择](https://arxiv.org/html/2405.10992v1) | 2024-05-21 | 在固定缓存比较示例选择和分阶段训练对旧域留存的作用。 2+2+2=6 | 标准完成 | 仅报告 |
| [演化调参中的模型反馈](https://arxiv.org/html/2405.10999v1) | 2024-05-21 | 把模型提议的参数与固定优化器的目标实测分开。 2+2+1=5 | 标准完成 | 仅报告 |
| [Prompt 回归分开无真值诊断与选择](https://arxiv.org/html/2405.11083v1) | 2024-05-21 | 把单提示元素的估计和依标签选择任务提示拆开。 2+2+2=6 | 标准完成 | 仅报告 |
| [分布式 SGD 的展平一位压缩](https://arxiv.org/html/2405.11095v1) | 2024-05-21 | 区分压缩有偏、方差控制和通信字节，保参数服务器前提。 2+2+2=6 | 深入完成 | 仅报告 |
| [使用历史 UI 状态估计的动作评测](https://arxiv.org/html/2405.11120v1) | 2024-05-21 | 将当前观测、过去动作估计和正常任务完成分别评分。 2+2+2=6 | 标准完成 | 仅报告 |
| [CondMDI 利用稀疏动作关键帧](https://arxiv.org/html/2405.11126v1) | 2024-05-21 | 比较训练中融入关键帧约束与推理期施加约束的差异。 2+2+2=6 | 标准完成 | 仅报告 |
| [OpenRLHF 固化四模型的编排比较](https://arxiv.org/html/2405.11143v1) | 2024-05-21 | 确认早仓已有后训练框架，本日论文补编排、权重交接和限制明确的基线对照。 2+2+2=6 | 深入完成 | 仅报告 |
| [CARA 按证据面看多模态弃答](https://arxiv.org/html/2405.11145v1) | 2024-05-21 | 按问题所需上下文构造分组，对照无证据、追加和拒答。 2+2+2=6 | 标准完成 | 仅报告 |
| [多任务 LoRA 的库构建与零样本路由](https://arxiv.org/html/2405.11157v1) | 2024-05-21 | 训练期根据适配器参数分组，部署才能单列路由知识和条件。 3+2+2=7 | 深入完成 | 仅报告 |
| [多模态偏好分级监督](https://arxiv.org/html/2405.11165v1) | 2024-05-21 | 用多级候选比较图文偏好，保合成标注和独立输出评分区别。 2+2+2=6 | 标准完成 | 仅报告 |
| [Biathlon 在聚合特征上分配精度](https://arxiv.org/html/2405.11191v1) | 2024-05-21 | 按特征开销、影响和统计停止条件在线追加样本。 3+2+2=7 | 深入完成 | 仅报告 |
| [Uni-MoE 各模态适配后再共用专家](https://arxiv.org/html/2405.11273v1) | 2024-05-21 | 分开各模态编码器/投影、专用学习阶段和联合路由。 2+2+2=6 | 深入完成 | 仅报告 |
| [扩散 ODE 轨迹与时步选择](https://arxiv.org/html/2405.11326v1) | 2024-05-21 | 将近似去噪轨迹规则性用于给定步数的离线调度。 2+2+2=6 | 标准完成 | 仅报告 |
| [机会式批处理 λ 演算](https://arxiv.org/html/2405.11361v1) | 2024-05-21 | 运行器按显式依赖并行推进，形式语义与模型调用批处理的实现分开。 2+2+3=7 | 深入完成 | 仅报告 |
| [MAML-en-LLM 用共享优化矩估计跨任务适配](https://arxiv.org/html/2405.11446v1) | 2024-05-21 | 外层跨任务目标与内层适配切开，并在已测模型保存优化器状态成本。 2+2+2=6 | 标准完成 | 仅报告 |
| [DocReLM 组合检索候选与引用扩展](https://arxiv.org/html/2405.11461v1) | 2024-05-21 | 区分合成训练监督、检索排序和引用候选扩展三个途径。 2+2+2=6 | 标准完成 | 仅报告 |
| [FIFO-Diffusion 将去噪时钟与交付拆开](https://arxiv.org/html/2405.11473v1) | 2024-05-21 | 固定异噪窗口中首部交付、尾部补噪，分区和前视各解不同问题。 3+2+2=7 | 深入完成 | 已有覆盖 · `MULTIMODAL-GENERATIVE-PARADIGMS` · [Ch24 从噪声窗口到提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆) |
| [Go 到 Rust 的普通代码迁移评测](https://arxiv.org/html/2405.11514v1) | 2024-05-21 | 将编译、普通功能测试与反馈修复分别比较。 2+2+2=6 | 标准完成 | 仅报告 |
| [增量 MoE 按使用统计合并专家](https://arxiv.org/html/2405.11530v1) | 2024-05-21 | 把专家资源替换和随后更新 Router 的效果分开看。 2+2+2=6 | 标准完成 | 仅报告 |
| [SLAB 联合渐进归一化与线性注意力](https://arxiv.org/html/2405.11582v1) | 2024-05-21 | 训练渐进替换统计归一化，同时保线性注意力的独立成本。 2+2+2=6 | 深入完成 | 仅报告 |
| [DeCK 对照同一生成端的编辑条件](https://arxiv.org/html/2405.11613v1) | 2024-05-21 | 将上下文新事实的响应变化与原记忆分支及任务人口分开评价。 2+2+2=6 | 标准完成 | 仅报告 |
| [Era3D 按相机归一后做行内跨视图注意](https://arxiv.org/html/2405.11616v1) | 2024-05-21 | 先估输入相机并变成规范视点，再沿对齐的行约束跨视图注意。 2+2+2=6 | 深入完成 | 仅报告 |
| [RapidIn 将梯度缓存与查询检索分开](https://arxiv.org/html/2405.11724v1) | 2024-05-21 | 用压缩训练梯度缓存检索指定 token 的归因代理，保近似误差。 2+2+2=6 | 标准完成 | 仅报告 |
| [FedCAda 在客户端调节优化器状态](https://arxiv.org/html/2405.11811v1) | 2024-05-21 | 将服务器参数聚合和本地适应状态分开，观察状态不同步的影响。 2+2+2=6 | 标准完成 | 仅报告 |
| [等价提示下的条件推理代理](https://arxiv.org/html/2405.11880v1) | 2024-05-21 | 比较等价表述和上下文变化对记忆／推理归因代理的影响。 2+2+2=6 | 标准完成 | 仅报告 |
| [GSM-MC 与 MATH-MC 的问题格式控制](https://arxiv.org/html/2405.11966v1) | 2024-05-21 | 用不同模型的错答构造选项，在同题分开看开放生成与选择分数。 2+2+2=6 | 标准完成 | 仅报告 |
| [MTVQA 分开图文文字与语言维度](https://arxiv.org/html/2405.11985v1) | 2024-05-21 | 分别记录文字识别、答案格式和图文语言，避免整体均值代验收。 2+2+2=6 | 标准完成 | 仅报告 |
| [CLAMBER 分开歧义判断与追问选择](https://arxiv.org/html/2405.12063v1) | 2024-05-21 | 按歧义类别判决并评价澄清是否必要，保不足与多义的边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [ParallelGPUOS 验证推测的快照与恢复](https://arxiv.org/html/2405.12079v1) | 2024-05-21 | 在受控 kernel 缓冲边界重叠计算和 C/R，并明确猜错后的版本回退。 3+3+2=8 | 深入完成 | 整合 · `TRAIN-CHECKPOINT` · [Ch35 的异步快照](../../../../books/part-04-training-system/35-checkpoint.md#减少写入量与隐藏写入时间是两条不同路径) |
| [SOURCE 按训练轨迹分段做数据归因](https://arxiv.org/html/2405.12186v1) | 2024-05-21 | 把逐步反传的时间链近似为分段，再记录梯度噪声与优化状态代价。 2+2+2=6 | 深入完成 | 仅报告 |
| [技能标签驱动的数学样例选择](https://arxiv.org/html/2405.12205v1) | 2024-05-21 | 先建立技能样例库，再对同样的数学题比较有无技能条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [MathBench 分级数学题的诊断](https://arxiv.org/html/2405.12209v1) | 2024-05-21 | 按阶段、教材与题目格式区分计算与应用，避免把整体均值扩到全数学能力。 2+2+2=6 | 标准完成 | 仅报告 |
| [Slicedit 用时空切片传播视频编辑](https://arxiv.org/html/2405.12211v1) | 2024-05-21 | 复用图像去噪器在静态与时序切片上施加不同约束。 2+2+2=6 | 标准完成 | 仅报告 |
| [Multimodal-CoT 扩充独立问答数据对照](https://arxiv.org/html/2302.00923v5) | 2024-05-21 | 增加 A-OKVQA 的解释生成及后端读取对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [部分参与 FedCLG 增加服务端分布偏移对照](https://arxiv.org/html/2304.05397v2) | 2024-05-21 | 旧参与修正和客户端轮次不重计，保新增服务端数据偏移模型。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FlakyFix 补文本相似分失败反例](https://arxiv.org/html/2307.00012v3) | 2024-05-21 | 保原修复类别方法，追加代码修改比例与误用相似分的检验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Draft & Verify 补跳层离线搜索预算敏感性](https://arxiv.org/html/2309.08168v2) | 2024-05-21 | 保旧自投机核心，补跳层搜索预算、最大草稿和动态退出的对照。 重要修订，不重复评分 | 深入完成 | 已有覆盖 · `INFER-SPECULATIVE-DECODING` · [Ch48 草稿和验证](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [Auto-GUI 补类别内的 ICL 比较](https://arxiv.org/html/2309.11436v3) | 2024-05-21 | 只新增固定 AITW 切片下按任务类别与 ICL 基线比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SiDA-MoE 增语言模型困惑度对照](https://arxiv.org/html/2310.18859v2) | 2024-05-21 | 旧专家预测和 offload 保留，独立增加 Switch 困惑度切片。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [生成蒸馏补历史回放输入质量切片](https://arxiv.org/html/2311.14028v2) | 2024-05-21 | 固定旧去噪回放机制，核不同再采样输入质量用量边界。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Splitwise 补 A100 迁移对照与仿真接口](https://arxiv.org/html/2311.18677v2) | 2024-05-21 | 旧 prefill/decode 隔离和 H100 KV 复制已有，增加另一设备同类 trace 与仿真范围。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [主动标签纠错补训练量和噪声结构切片](https://arxiv.org/html/2401.05467v2) | 2024-05-21 | 原始人审纠错不重计，补有限对照下的噪声结构和样本量。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ISRR 用固定分数尺度校准随机排序风险](https://arxiv.org/html/2306.07188v3) | 2024-05-21 | 独立分数尺度和固定该尺度的阈值上包络改变风险校准。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PMI-TR 补工作与长期记忆的语言建模对照](https://arxiv.org/html/2310.09297v2) | 2024-05-21 | 新增长序列语言建模对照，双记忆核心沿用。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Resfusion 把退化图像的残差写入前向过程](https://arxiv.org/html/2311.14900v2) | 2024-05-21 | 保原去噪初始思路，新增明确的前向条件化与多恢复任务对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Claude 3 Sonnet 的稀疏字典尺度与可解释性](https://web.archive.org/web/20240521150232id_/https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)

[原厂公告](https://web.archive.org/web/20240521150211id_/https://www.anthropic.com/research/mapping-mind-language-model) 与[技术本文](https://web.archive.org/web/20240521150232id_/https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html) 的同期捕获分别为 05-21T15:02:11Z、15:02:32Z，均落北京时间 05-21；两个入口是同一个家族。[早期单层模型研究](https://transformer-circuits.pub/2023/monosemantic-features/index.html) 已有稀疏字典思路。这次在 Claude 3 Sonnet 固定激活位置试约 100 万、400 万、3400 万个字典特征。三个作者工作点平均每 token 少于 300 个特征激活，在其数据上重建至少 65% 的激活方差。字典大小、数据概念频次与重建各有各的分母；受限例的跨语言和词义解释，需要区分高激活展示、抽样标签和输出行为，不能从解释一致或个别行为变化推出概念唯一、完整因果机制或全模型可观测。对照限该模型、激活位置和作者样本。Ch66 的重建、发火预测与任务干预已有分责，仅报告此处规模与证据。

### [Llama 3 构造器的前置检查](https://github.com/meta-llama/llama3/pull/135#pullrequestreview-2068770981)

[公共 PushEvent 38570830106](https://data.gharchive.org/2024-05-21-13.json.gz) 05-21T13:47:49Z 首次在已核事件中公开 [c4b2f5d8 差分](https://github.com/meta-llama/llama3/commit/c4b2f5d8b2019324bfe710fdce8bda08c861a5e7.patch)。同日 14:13:35Z 的上游 [PR #135 review](https://github.com/meta-llama/llama3/pull/135#pullrequestreview-2068770981) 指向此 head。差分在 Llama.build 初始化 NCCL 前断言序列长度 1–8192、checkpoint 路径为目录、tokenizer 路径为文件。路径类型不能证明内容可用或模型匹配；禁用 Python 断言时三项都不会执行。后来 16:10:36Z 的 23e448f1 含相同检查但已跨窗。当前证据范围限于已公开的静态补丁，未验证合入、实际 launch 或上下文能力。兼容防护仅报告。

### [千帆 JS 发布 Reranker 客户端代码](https://github.com/baidubce/bce-qianfan-sdk/pull/539)

[官方 PR #539](https://github.com/baidubce/bce-qianfan-sdk/pull/539) 于 05-21T03:06:14Z 公开。其中 [首提交 dfb0ff33](https://github.com/baidubce/bce-qianfan-sdk/commit/dfb0ff33657578467ede780a0d7cb0c3341e43ec.patch) 增导出的 JS Reranker、必需的 query/documents 与可选 top_n，结果类型保原输入 index 及 relevance_score。默认模型通过预置入口，DYNAMIC_INVALID 跳过此类型的动态端点刷新。原测试只查响应已定义，实际排序和跨语种质量未验证。05-23 的 README、alpha.1 版本名、合入与公开 npm 包各属后到交付。客户端交付不改已有重排原理，仅报告。

### [BSR 控制端侧视觉微调所需的激活](https://arxiv.org/html/2405.10951v1)

[原榜 New #5](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item5)，精确 `2405.10951v1`。§§3.2、4.1–4.3、5.1–5.3，Fig.1 及 Tables 1–3 核对冻结权重并不自动释放反传激活。固定视觉分类与微调场景下，选择重编程块可改变经过的梯度路径，随块位置和计算预算而变。表中峰值、显存与实测训练分别按设备和任务比较，未验证在线 LLM 微调或模型任意可拆。 仅报告。

### [LIFL 的层级联邦聚合数据面](https://arxiv.org/html/2405.10968v1)

[原榜 New #10](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item10)，精确 `2405.10968v1`。§§4.1–4.4、5.1 与 §7 将子聚合的本节点读取和跨节点发送区分；本机共享内存、原位队列与轻型事件代理减少中转，placement 决定能否收益。对照针对作者的模型更新大小、节点和聚合设置；该性能路径不等隐私或任意失联恢复。 仅报告。

### [生成式文档检索的索引瓶颈](https://arxiv.org/html/2405.10974v1)

[原榜 New #13](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item13)，精确 `2405.10974v1`。§§3.1–3.4/Figs.1–2 按 rate-distortion 分析索引表示的瓶颈，两侧约束文档信息与查询可预测性。§4–5 固定查询/文档集和模型训练见检索差异。给定查询分布是前提，文档 ID 的编码开销、歧义和知识外更新仍在。 仅报告。

### [Flow Score Distillation 的跨视角噪声](https://arxiv.org/html/2405.10988v1)

[原榜 New #20](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item20)，精确 `2405.10988v1`。§§3.2–3.4、4.1/Figs.1–2 区分参考采样势场、固定视角共享/独立噪声与面向多视角的分配。结果来自预训练二维生成器、单场景优化与特定多样性对照，从局部三维一致性不能外推物理或速度。 仅报告。

### [任务对话的回放样本选择](https://arxiv.org/html/2405.10992v1)

[原榜 New #23](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item23)，精确 `2405.10992v1`。§§3.2–3.4/Fig.1 和 §4/Table 1 描述 HESIT 依训练信号选择旧域示例并选择训练顺序，对照不同预算。联合目标准确率、意图、槽错和 BLEU 各有变化，单一任务切分不保证域外与长程知识。 仅报告。

### [演化调参中的模型反馈](https://arxiv.org/html/2405.10999v1)

[原榜 New #27](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item27)，精确 `2405.10999v1`。§§3.1–3.5/Figs.1–2 以正常连续优化函数考察模型提议、执行及反馈。目标函数实测才提供优化信号，固定若干预算、函数族和演化配置，未证明通用研究提案、实验自治或更优收敛。 仅报告。

### [Prompt 回归分开无真值诊断与选择](https://arxiv.org/html/2405.11083v1)

[原榜 New #60](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item60)，精确 `2405.11083v1`。§§3.1–3.2、4.1–4.2/Fig.1 与 Table 1 将组合效果的回归和有标签的选择置于不同输入要求。只读无害任务的提示选择对照。对模型、要素组合和用作真值的评判有依赖，跨模型迁移及交互项未由单因素保住。 仅报告。

### [分布式 SGD 的展平一位压缩](https://arxiv.org/html/2405.11095v1)

[原榜 New #66](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item66)，精确 `2405.11095v1`。算法及理论 §2–4 对梯度先展平再一位量化，误差制约依预设分布变换、梯度和步长条件。局部压缩省有效载荷，但不能用位宽推真实速率、稳定性或所有拓扑可用。只采用分析和论文原对照。 仅报告。

### [使用历史 UI 状态估计的动作评测](https://arxiv.org/html/2405.11120v1)

[原榜 New #75](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item75)，精确 `2405.11120v1`。§§4–6/Tables 2–3 核对模型对不可直接读取状态的估计与任务达成；初始观测、先前动作日志和环境变化构成判断输入。只保良性模拟或通用界面的汇总，不写个人操作和权限。状态预测可以错，任务成功指标不证明副作用安全或状态真值可读。 仅报告。

### [CondMDI 利用稀疏动作关键帧](https://arxiv.org/html/2405.11126v1)

[原榜 New #80](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item80)，精确 `2405.11126v1`。§§4.1–4.3、5.2–5.3/Fig.2 在人类动作插值中给不同空间条件和时间约束，对照指导或补值。关键帧拟合、动作自然、多样性和原数据归一方式是各自指标，局限人体动画，不把生成的连续运动当实时控制。 仅报告。

### [OpenRLHF 固化四模型的编排比较](https://arxiv.org/html/2405.11143v1)

[原榜 New #89](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item89)，精确 `2405.11143v1`。§§2.1–2.3、Tables 2–4：Ray 放置 actor/critic/reward/reference，在线生成由 vLLM 运行，权重以 NCCL 和框架 loader 交接到执行侧，CPU optimizer offload 改变 GPU 余量；对照为文中的 Llama2 70B、GPU 配置和调过的 DSChat。早期主线已支持 vLLM；本日采用论文记录的布局与测量，不当作新框架或所有算法的实测。 仅报告。

### [CARA 按证据面看多模态弃答](https://arxiv.org/html/2405.11145v1)

[原榜 New #90](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item90)，精确 `2405.11145v1`。§§4.1–4.3、5.1–5.2、6.2–6.3 将外部补充的证据选择与弃答检测分开。已有 VQA 基准中具争议样本由原标签协议确定，增加上下文改善的部分结果仍受图文配对、教师和人核验影响。不能把拒答分当事实性或模型已能取证。 仅报告。

### [多任务 LoRA 的库构建与零样本路由](https://arxiv.org/html/2405.11157v1)

[原榜 New #95](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item95)，精确 `2405.11157v1`。论文的 MBC 依独立训练的任务适配器之间参数相似度确定合并用的数据组；§§4.1–4.2、5.1–5.3 的 Arrow 从已有适配器提取方向作为未见任务的零样本路由信号。两者分别要求对齐基座、适配器形状、评价分割和训练材料。表中对照在指定适配器库与任务下；路由并不授跨基座重用或生产动态热切换。 仅报告。

### [多模态偏好分级监督](https://arxiv.org/html/2405.11165v1)

[原榜 New #99](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item99)，精确 `2405.11165v1`。§§III–IV、Figs.1–2 将生成候选和相对质量分层放入偏好训练，再按受测 MLLM 检验图像忠实度与开放任务。标签与评审有模型依赖，同样提示和固定图片的人口也有限，仅采用正当视觉质量证据。 仅报告。

### [Biathlon 在聚合特征上分配精度](https://arxiv.org/html/2405.11191v1)

[原榜 New #111](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item111)，精确 `2405.11191v1`。§§3.1–3.4 逐次抽样估计聚合特征及误差，再用当前预测相关的影响做调度。原误差门的覆盖概率、同模型近似判定与系统时延是三个量，需保推断条件、采样分布和代理计算。作者实例包括具体特征管线。限其成本与误差目标，保全量聚合回退，不作业务 SLO 认证。 仅报告。

### [Uni-MoE 各模态适配后再共用专家](https://arxiv.org/html/2405.11273v1)

[原榜 New #151](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item151)，精确 `2405.11273v1`。§III/Figs.1–2 把输入投影、模态专项训练与联合 MoE 指令训练分开。作者分别用图像、音频、视频相关数据和任务，激活专家数只报计算子集，模型驻留/跨种类专家分派仍付费。各规模和数据共同变化，不从多模态榜单推架构独立增益。 仅报告。

### [扩散 ODE 轨迹与时步选择](https://arxiv.org/html/2405.11326v1)

[原榜 New #176](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item176)，精确 `2405.11326v1`。§§4.1–4.2、时步动态规划节及 Table 1 比较一组已训练扩散模型在固定 NFE 下的路径。隐式轨迹是模型和流形假设下的解释，调度拟合另付样本与设置成本，不能从低 FID 推概率流或任意引导严格等价。 仅报告。

### [机会式批处理 λ 演算](https://arxiv.org/html/2405.11361v1)

[原榜 New #198](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item198)，精确 `2405.11361v1`。§§3.1–3.4/Figs.2–8 用自由变量依赖、显式绑定及外部 call 解析约束独立步骤，§§4–5 给调度和固定模型的案例。此正当计算语义不含任意副作用的重排，结果依可并行子式和外部批处理。没有跨部分失败或有状态操作的普遍等价保证。 仅报告。

### [MAML-en-LLM 用共享优化矩估计跨任务适配](https://arxiv.org/html/2405.11446v1)

[原榜 New #234](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item234)，精确 `2405.11446v1`。§§3.1–3.4/Figs.1–2 与 §4 比较 ICL 专用训练和跨任务内外循环，有一支共享 adaptive optimizer moments。测试任务、shots、模型大小与计算不保证匹配，额外内循环消耗不由任务准确率覆盖。 仅报告。

### [DocReLM 组合检索候选与引用扩展](https://arxiv.org/html/2405.11461v1)

[原榜 New #242](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item242)，精确 `2405.11461v1`。§§2.1–2.3、3.1–3.3、5.1–5.2/Figs.1–2 对比学术检索器、reranker 及候选引用发现。各分支依初始召回、文本源和排序训练，固定学术题材上的排名不能代真实引用核对、来源可追溯或跨领域承诺。 仅报告。

### [FIFO-Diffusion 将去噪时钟与交付拆开](https://arxiv.org/html/2405.11473v1)

[原榜 New #251](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item251)，精确 `2405.11473v1`。§§4.1–4.3、5.1–5.3/Fig.4、Table 1。预训短片模型面对帧间噪声不齐，分区减小噪声跨度，lookahead 让待更新帧读到前侧较干净帧，同时多计算。活动 latent 状态受配置限定，产生输出的时间、全局一致性与有限窗口不是同一保证。Ch24 已有异噪窗口、提交与算力边界，仅保作者对照。 已有覆盖 · `MULTIMODAL-GENERATIVE-PARADIGMS` · [Ch24 从噪声窗口到提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆)。

### [Go 到 Rust 的普通代码迁移评测](https://arxiv.org/html/2405.11514v1)

[原榜 New #273](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item273)，精确 `2405.11514v1`。§§III–VI 选两套普通 Go 到 Rust 任务和现成测试，分开观察语言映射、译码反馈、编译及功能验证。成功只在受测样本、依赖与测试覆盖内，不能部署未审的修改，也不涉及漏洞重现或入侵。 仅报告。

### [增量 MoE 按使用统计合并专家](https://arxiv.org/html/2405.11530v1)

[原榜 New #282](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item282)，精确 `2405.11530v1`。Fig.1 与 §4/Table 2 对持续学习中 Expert 共享层及按使用频率合并的分支做对照。更新低选中专家会改变后续模型行为，未证明该代理代表相似性、稳定保留所有旧任务、或对线上专家权重可原地替换。 仅报告。

### [SLAB 联合渐进归一化与线性注意力](https://arxiv.org/html/2405.11582v1)

[原榜 New #305](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item305)，精确 `2405.11582v1`。§§4.1–4.2、5.1–5.3/Fig.2、Table 1 的 Progressive Re-parameterized BatchNorm 在训练中逐步从原归一化过渡；线性注意力简化为另一消融。区分视觉部署与语言建模。BN 存在训练/推理统计条件，线性变体不继承 softmax 数值，也不保证任意设备快。 仅报告。

### [DeCK 对照同一生成端的编辑条件](https://arxiv.org/html/2405.11613v1)

[原榜 New #315](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item315)，精确 `2405.11613v1`。§§3.1–3.2、4.1–4.2、5.2–5.4/Fig.1 比较受控事实编辑条件、原输出分布和纠正后推理。只取良性问答与正常知识更新，结果受实体、目标词汇、模型和解码设定限制，不能当权重中的知识已被删除或下游真值。 仅报告。

### [Era3D 按相机归一后做行内跨视图注意](https://arxiv.org/html/2405.11616v1)

[原榜 New #317](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item317)，精确 `2405.11616v1`。§§3.1–3.3、4.1–4.3/Figs.1–2 对比相机参数、生成视图质量及按行读与全图读的费用。相机轴和极线对齐是节省前提，焦距估计、遮挡及纹理歧义依旧。规范相机和图像质量不证明几何闭合或真实尺度。 仅报告。

### [RapidIn 将梯度缓存与查询检索分开](https://arxiv.org/html/2405.11724v1)

[原榜 New #363](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item363)，精确 `2405.11724v1`。§§3.1–3.3、4.1/Figs.1–2 将离线低维表示和在线选样查询区分，评估资源及相关实例。近似映射和训练位置影响排序，观察到相似例不能认证训练来源、更改因果或许可；不用于反推用户私有样本。 仅报告。

### [FedCAda 在客户端调节优化器状态](https://arxiv.org/html/2405.11811v1)

[原榜 New #408](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item408)，精确 `2405.11811v1`。§§3.1–3.2、4/Figs.1–2 比较异构客户端下的优化状态、参数和全局轮次。受模型、非 IID 划分、参与率和消息设定限制，局部收敛不保证延迟、端侧资源或隐私。 仅报告。

### [等价提示下的条件推理代理](https://arxiv.org/html/2405.11880v1)

[原榜 New #440](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item440)，精确 `2405.11880v1`。§§2.1–2.4、Tables 1–2 以已定义提示子集和模型输出分解两类效应；等价是数据构造和计算约定。探针读数依前提和模型，不能作为内部因果过程或可解释链的证据。 仅报告。

### [GSM-MC 与 MATH-MC 的问题格式控制](https://arxiv.org/html/2405.11966v1)

[原榜 New #481](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item481)，精确 `2405.11966v1`。§§3.1–3.4/Fig.1、Table 1 检查无效回答、干扰项及选项顺序对排名的影响。随机猜测、污染及解题过程不由稳定 MC 分排除，受题集和用于生成干扰项的模型限制。 仅报告。

### [MTVQA 分开图文文字与语言维度](https://arxiv.org/html/2405.11985v1)

[原榜 New #492](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item492)，精确 `2405.11985v1`。§§3.1–3.3、4.1–4.3/Figs.1–2、Table 1 按九种语言的文字型图片和独立人工标注测试。不同语言、脚本和图像类型覆盖有差别，聚合视觉问答分不能证真实 OCR 或跨语泛化。 仅报告。

### [CLAMBER 分开歧义判断与追问选择](https://arxiv.org/html/2405.12063v1)

[原榜 New #521](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item521)，精确 `2405.12063v1`。§§3.1–3.4、5.1–5.2/Tables 1–2 按认知缺口、语言多义和回复随机性分组，区分识别、要追问什么和实际改答。标签与选择由原人口和条件限定，不足以签发工具权限或真实满意度。 仅报告。

### [ParallelGPUOS 验证推测的快照与恢复](https://arxiv.org/html/2405.12079v1)

[原榜 New #526](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item526)，精确 `2405.12079v1`。§§4.1–4.2、5.1–5.2/Figs.6–9。运行时用依赖图管控先复制/先恢复的缓冲，未知访问用插桩校验。保存漏写按软脏位补拷或作废 CoW 快照；恢复漏读先回载可能被错误计算修改的原缓冲再重放。作者工作负载没有观察到实际推测失败，失败处置是机制描述。有限 API 和 GPU 插桩，未授外部副作用或完整跨节点恢复。整合至 Ch35 的异步快照。 整合 · `TRAIN-CHECKPOINT` · [Ch35 的异步快照](../../../../books/part-04-training-system/35-checkpoint.md#减少写入量与隐藏写入时间是两条不同路径)。

### [SOURCE 按训练轨迹分段做数据归因](https://arxiv.org/html/2405.12186v1)

[原榜 New #566](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item566)，精确 `2405.12186v1`。§§3.1–3.4、5.1/Table 1/Fig.1 对比局部逆 Hessian 近似与展开训练，两者估计的对象与条件不同。分段、预条件和可能的训练轨迹缺失会改变误差，移除样本表现需重验。只取正常模型诊断，不认证训练数据所有权。 仅报告。

### [技能标签驱动的数学样例选择](https://arxiv.org/html/2405.12205v1)

[原榜 New #574](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item574)，精确 `2405.12205v1`。§§3.1–3.3、4.1–4.4/Fig.1 与 Table 1 先由模型标技能，再以相关样例帮助解题。指标看标签是否有用，无权将有用的外部标签归为模型真实内部元认知。题型、模型、示例和总预算不统一时不能沿用比较。 仅报告。

### [MathBench 分级数学题的诊断](https://arxiv.org/html/2405.12209v1)

[原榜 New #577](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item577)，精确 `2405.12209v1`。§§2.1–2.2、3.1–3.4/Tables 1–3 以双语、单题和考卷层次测基础题和应用题，另列代码辅助配置。题库构造、分段和评分协议限定结果，不以解题分认证开放数学研究或工具代理。 仅报告。

### [Slicedit 用时空切片传播视频编辑](https://arxiv.org/html/2405.12211v1)

[原榜 New #578](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item578)，精确 `2405.12211v1`。§§4.1–4.2、5.2–5.5/Fig.2 将空间帧和跨时间切片送入适配的同源去噪器，在既有输入视频上对比非刚性运动和保持。预训模型、分辨率与边界一致性各自限制；不当作动态三维真值或自由生成的时长承诺。 仅报告。

### [Multimodal-CoT 扩充独立问答数据对照](https://arxiv.org/html/2302.00923v5)

[原榜 Replacement #671](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item671)，精确 `2302.00923v5`。对读 [前版 2302.00923v4](https://arxiv.org/html/2302.00923v4)。v4 已有先生成理由再形成答案的两步，v5 §4 Table 5 新列 A-OKVQA 验证集，隐藏测试见附录。Table 4 的 ScienceQA 和 Tables 6–7 的训练阶段消融及大模型对照另列，生成理由和给定理由各有条件。解释可让特定答题成立，但不认证理由为模型真实因果过程；图像、文本、教师及模型训练封装保持有限。 仅报告。

### [部分参与 FedCLG 增加服务端分布偏移对照](https://arxiv.org/html/2304.05397v2)

[原榜 Replacement #678](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item678)，精确 `2304.05397v2`。对读 [前版 2304.05397v1](https://arxiv.org/html/2304.05397v1)。v1 已有部分参与和服务器本地轮次影响，v2 §V/Figs.5–7 补非 IID CIFAR-100 及服务端类别偏移（以分布余弦作设置口径）试验。偏移方式、客户端抽样和服务端数据量共同限制，不用这个曲线证明任意漂移时的收敛或系统时延。 仅报告。

### [FlakyFix 补文本相似分失败反例](https://arxiv.org/html/2307.00012v3)

[原榜 Replacement #700](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item700)，精确 `2307.00012v3`。对读 [前版 2307.00012v2](https://arxiv.org/html/2307.00012v2)。v2 已有标签、普通测试分类及 GPT-3.5 生成修复。v3 Figs.10–11 比原开发者修复和未成功修复的 CodeBLEU、变化比例。文本相似和实际修复有效性可分离。原 III-B5、III-D3 实际执行五个项目中 35 个可运行普通修复样本，未遍历所有生成候选。本文未复现，仅采正常测试和汇总比较。 仅报告。

### [Draft & Verify 补跳层离线搜索预算敏感性](https://arxiv.org/html/2309.08168v2)

[原榜 Replacement #724](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item724)，精确 `2309.08168v2`。对读 [前版 2309.08168v1](https://arxiv.org/html/2309.08168v1)。v1 §§3.2–3.4 已有同模型跳层草稿、完整验证及动态草稿退出。v1 已给 1000 次离线贝叶斯优化的成本。v2 App.E/Tables 7–10 新增 200、800、1000 次的预算敏感性、不同跳层策略、激进跳层的生成长度和 adaptive exit 的最大草稿设置。离线搜索与在线收益分账；一次配置不推出吞吐、大批次或任意模型的优势。Ch48 已有跳层草稿和验证边界，保新对照于报告。 已有覆盖 · `INFER-SPECULATIVE-DECODING` · [Ch48 草稿和验证](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)。

### [Auto-GUI 补类别内的 ICL 比较](https://arxiv.org/html/2309.11436v3)

[原榜 Replacement #730](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item730)，精确 `2309.11436v3`。对读 [前版 2309.11436v2](https://arxiv.org/html/2309.11436v2)。v2 已有屏幕到动作的结构和计算成本表。v3 §5.2/Table 6 针对 General 测试集按类别比较 ICL，表中效果不当作动作接口改版或通用代理收益。仅用正常合成界面任务总体统计，模型动作输出、正确界面状态及实际执行许可分开。 仅报告。

### [SiDA-MoE 增语言模型困惑度对照](https://arxiv.org/html/2310.18859v2)

[原榜 Replacement #751](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item751)，精确 `2310.18859v2`。对读 [前版 2310.18859v1](https://arxiv.org/html/2310.18859v1)。v1 已有激活预测线程、专家搬运、性能保持和报告的 Top-3 命中率。v2 §4.4/Table 3 补多种 Switch 配置的困惑度；专家命中率、任务分及困惑度分别报告。仅用原批量、站点储存和模型条件，预测失准仍可改变具体序列、搬运队列和真实尾时延。 仅报告。

### [生成蒸馏补历史回放输入质量切片](https://arxiv.org/html/2311.14028v2)

[原榜 Replacement #762](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item762)，精确 `2311.14028v2`。对读 [前版 2311.14028v1](https://arxiv.org/html/2311.14028v1)。v1 已有生成回放与蒸馏及小数据对照。v2 §4.3/Figs.9、11 及 App.B 把既有 Fashion-MNIST 的步数和高斯／LwF 对照扩到 CIFAR-10，再列回放和知识蒸馏差别；线下生成器耗费和持续训练不能合并成一个免费步骤。Fashion-MNIST、CIFAR-10 等固定训练任务不能证明任意序列与覆盖。 仅报告。

### [Splitwise 补 A100 迁移对照与仿真接口](https://arxiv.org/html/2311.18677v2)

[原榜 Replacement #766](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item766)，精确 `2311.18677v2`。对读 [前版 2311.18677v1](https://arxiv.org/html/2311.18677v1)。v1 Figs.13–14 已有依 prompt 长度的 KV 传输和 H100 coding trace。v2 Figs.13–15 加入 A100 的 coding trace TTFT/E2E、拆分实际测量与仿真器的内存和调度模型，另列 artifact appendix。SLO 和数据搬运取决于设备、带宽与负载，不能从重现入口推出实盘生产容量。 仅报告。

### [主动标签纠错补训练量和噪声结构切片](https://arxiv.org/html/2401.05467v2)

[原榜 Replacement #794](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item794)，精确 `2401.05467v2`。对读 [前版 2401.05467v1](https://arxiv.org/html/2401.05467v1)。v1 已有主动纠错及人审流程。v2 §§4.2–4.4/Table 2 与 App.E 明示随机、类依赖、输入依赖等产生的噪声参照，并衡量数据量对误标检测的影响。用业务题量、是否能获得真实标签和训练设置限制将结论外推；App.A 讨论生成模型的可能扩展，不能代表已做生成应用验证。 仅报告。
### [ISRR 用固定分数尺度校准随机排序风险](https://arxiv.org/html/2306.07188v3)

[原榜 Replacement #695](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item695)，精确 2306.07188v3。对读[前版](https://arxiv.org/html/2306.07188v2)。v2 已有阈值化 Plackett–Luce 与 Hoeffding–Bentkus / DKWM 效用校准。v3 §§3.2–3.3、4.2.4/T4 将分数尺度 ζ 单独参数化，对固定尺度下有限阈值集合取风险上包络以恢复校准所需的嵌套关系。Tables 2、4–6 扩到来自随机排序的预训分数，分别报告效用覆盖、尾部和曝光读数。只在校准查询与原三基准定义成立时解读，效用约束不能自动承担独立公平目标。 仅报告。
### [PMI-TR 补工作与长期记忆的语言建模对照](https://arxiv.org/html/2310.09297v2)

[原榜 Replacement #742](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item742)，精确 2310.09297v2。对读[前版](https://arxiv.org/html/2310.09297v1)。v1 已有快慢记忆、bAbI 与图像比较。v2 §4.4/Tables 2–4 和 App.F.1 实加 decoder-only PMI-TR，在 WikiText-103 和 PG-19 报验证/测试困惑度、在 Enwik8 报测试每字符比特。有限模型、序列和基线预算并未统一，不能由跨表数值把差额独归记忆模块、当作训练缩放规律或长对话性能。 仅报告。
### [Resfusion 把退化图像的残差写入前向过程](https://arxiv.org/html/2311.14900v2)

[原榜 Replacement #763](https://web.archive.org/web/20240521030254id_/https://arxiv.org/list/cs/new#item763)，精确 2311.14900v2。对读[前版](https://arxiv.org/html/2311.14900v1)。v1 §§3.1–3.3 已有 resnoise 与近似起步。v2 §§2.1–2.2 将现有退化输入的结构作为前向残差项，明确可切入反向链的连续近似点，而非直接重采全链。§§4.1–4.2/Tables 1–4 和 App.A.6–A.7 分开阴影、低照及去雨的条件、近似步数与输出误差；CIFAR-10 的零起始是另种生成设置。限已测定的退化、模型与步数，不授生产泛化和固定画质。 仅报告。

## 5. 缺口与下一步

本窗现有材料及可执行核验已处理。以下为仍需外部依据的终态保留项，不支持正面证据、Books 或无遗漏断言。对应证据或授权到达后仅定点重开。

- OpenAI、Anthropic、Google Research、FAIR、Kimi、Z.ai、百度文心与 MiniMax 的一些历史研究目录只取到近邻、现有档、手头窄分支或日级不足的字段。需当时的原厂技术正文、可定位的原目录或足以确定该日与版本的新原档，定点重开对应 §2 项。已取得的产品或政策条目按实际证据使用。
- Seed 已返回有效尾页但条数少于标称值。只有补齐当时可读的官方页、给出可绑定到原件的台账或确认目标日候选，才定点复查差额。
- 腾讯混元整源和已识别同身份维持停止；原厂范围或产品须获相应恢复授权后处理。

## 6. 复核

复核者：`/root/week_acceptance`（独立非作者）

结论：通过

- 独立对读 52 个家族的候选与证据。49 个 arXiv 事件均与同期原榜身份、分栏、位置及 exact 版本对应（37 New、12 Replacement），另 1 项机构技术原件、2 项公开代码工件。核对 14 个固定源与表外 OpenRLHF 的实际范围，原榜 583/47/404、DataCite 1,276 和 OAI 614 分开。样本包括正常工具与测试、机构产品／政策、图像／扩散、微服务、历史同族和撤回边界。没有逐篇阅读全文中排除的 1,034 个原始身份。
- 对读 12 项保留修订的精确前后原件。围绕可能改变设计、反证和日期的额外 21 对替换材料复查，恢复 R695、R742、R763 并确认旧机制不重记；修窄 R671 的验证集与表号、R700 的实际测试子集和 R724 的新增预算敏感性。另对同期 Anthropic 公告和技术档核固定激活位置、字典宽度、三种指标的分母与界限，补一个技术家族；SDK #510 首开在本窗，后到合包独立。Llama #135 的 public SHA／PR 与千帆 JS #539 的当日公开补丁分别核验。保留只证身份、无新增及停止项的限定。
- 复看实际 Ch35 `SF-2024-ARXIV-2405-12079` 段、两侧和索引，结合 `/root` 对同一增量的独立写前和写后原件，保存、恢复和重放边界与 v1 一致。没有本窗普通可执行余项。

- `/root` 独立核过 ParallelGPUOS v1 §§4.1–4.2、5.1–5.2/Figs.6–9、书稿写前及实际写后，确认 Ch35 在多步重建段和物理 I/O 段之间仅增 `SF-2024-ARXIV-2405-12079` 一段和空行。保留原邻段及索引 `4d9112c56bb7a4b71456c5e2d363d9b4a0d2d56a`，保存写校验、恢复读校验、原缓冲和依赖重放分别成立，明确实际实验没有观察到推测失败。
- V3、精确版本与当窗原榜位置、Markdown 局部链接、工作树与索引空白已校验。
