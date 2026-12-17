# Daily Research — 2023-08-24

**规范：** V3
**窗口：** 2023-08-23 ～ 2023-08-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:14:18+08:00

## 1. 结论

验收 22 个材料家族。#2707 是已有 K-quant 类型之间的离线量化拟合与张量混配，不是新格式或实测提速；L²R 的旧库兼容要验相对排名，而不是逐点对齐向量；视频标签是否真的需要长程信息要用短片段对照。SONAR 不因 arXiv 入索引重报；CLIP4Cir 只收相对旧稿新增的训练对照。SPEGTI（后名 MarkovGen）与另外三份确版因首公开时间跨窗而隔离。Ch76、Ch28 的两处窄补均已独立核过实文。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗无条目，相邻日期为 08-01、08-15、08-16、08-22 内的最近条目 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [新闻切片](https://www.anthropic.com/news?subjects=alignment)、[08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)；[最接近的 Research 回放](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)的首个日期为 08-08 Influence Functions，未覆盖本窗 | 受阻 | 须 08-23 研究主题目录、可核时点的官方通告或作者工件；邻档不判零 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)及[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；08-22 Language to Rewards 至 08-24 两项之间无 08-23 月档条目；[08-30 Publications 回放](https://web.archive.org/web/20230830223242id_/https://research.google/pubs/)是导航和主题选摘，不是 08-23 日档。[MarkovGen 机构条目](https://research.google/pubs/markovgen-structured-prediction-for-efficient-text-to-image-generation/)标 2024 | 受阻 | 需同期研究日档或可定日的公开号；MarkovGen 单列 §5 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)、[SONAR 机构页及官方 PDF](https://ai.meta.com/research/publications/sonar-sentence-level-multimodal-and-language-agnostic-representations/)与 [arXiv exact v1](https://arxiv.org/pdf/2308.11466v1)正文对读；[08-22 SeamlessM4T 官方发布](https://ai.meta.com/blog/seamless-m4t)已披露 SONAR 的文本空间及语音师生接口，两者均不凭本窗 arXiv 索引重报 | 已检查 | SONAR 旧 PDF 的确切公开时点不由文件生成或 08-26 回放证明；不改变既有日期 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)；13 项、窗内 10 条、末页；#232 非流式停止词见 §4，#227/#228 实改三语 README 社区链接 | 已检查 | 限可见代码主线；不是量化配置、榜单数据或权重更新 |
| SRC-DEEPSEEK | [DeepSeek-Coder 默认 main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)有效空、无续页；组织 REST 403，官网最近回放为 11-07 | 受阻 | 需同期官网研究目录或带日期的作者稿、权重或发布记录 |
| SRC-MOONSHOT | [早期网站仓默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)有效空、无续页，旧官网根最近回放为 12-10 | 受阻 | 分支不代实际部署、博客或当期机构发布档 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页可读，历史 Availability 无捕获；[ChatGLM2 默认 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)有效空、无续页 | 受阻 | 需同窗机构研究目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间；[Research Availability](https://archive.org/wayback/available?url=https%3A%2F%2Fseed.bytedance.com%2Fen%2Fresearch&timestamp=20230823)未给最近历史捕获 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)在 2023-08 节从 08-24 跳至 08-22；[默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)有效空、无续页；技术博客最近回放为 2025-06-30 | 受阻 | 需技术博客或作者同期研究原件，平台日志与代码分支不代研究目录 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)最近回放为 2026-06-01；[中文博客](https://www.minimaxi.com/blog)现页可读、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)十个日期锚最早 2026-09-19；[MiniMax-01 默认 main](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)有效空、无续页 | 受阻 | 后起仓库不能代表 2023 研究，需同期中文/英文技术博客或有日期的作者工件 |
| SRC-ARXIV | [CS pastweek](https://web.archive.org/web/20230823094236id_/https://arxiv.org/list/cs/pastweek?skip=25&amp%3Bshow=25)与 [CV pastweek](https://web.archive.org/web/20230823093254id_/https://arxiv.org/list/cs.CV/pastweek?skip=25&amp%3Bshow=25)实读 08-23 各第 26–50 条；三组 DataCite 主题查询各一页止，去重 73，限定分类剩 63。日期与有界筛选见来源记录 | 受阻 | 缺同窗 New/Cross/Replacement 分栏和未恢复的涉及主题分页；四篇第一公开时间不由索引代替，见 §5 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-22T16%3A00%3A00Z&until=2023-08-23T16%3A00%3A00Z)显示 31 项、窗内 17 个；对照确版 800c963、b8ad1b6、词表 #2724/#2725、默认 MMQ #2683、LoRA #2738、PPL #2714 和 #2707 的最终合入 | 已检查 | 限可见主线和具名发布；静态补丁不代运行回归 |

[发现和本日恢复记录](../_sources/daily-20230824/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Tryage v1](https://arxiv.org/abs/2308.11601v1) | 2023-08-23 | 目标模型按请求预测的损失与外部约束一起决策，而非选静态榜单最高分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GATEWAY`，[Ch62 学习式路由先限制候选](../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用) |
| [ProAgent v1](https://arxiv.org/abs/2308.11339v1) | 2023-08-23 | 未知队友时显式预测其他行动以改自身规划，改变协调所需状态与泛化条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT`，[Ch82 拓扑的执行合同](../../../../books/part-07-agent/82-multi-agent.md#拓扑的执行合同成员工作视图与交接)；预测、合法动作与结果分开 |
| [llama.cpp CUDA softmax 纠错 master-800c963](https://github.com/ggml-org/llama.cpp/releases/tag/master-800c963) | 2023-08-23 | 指数归约需采用数值稳定表述；同一项目另有 GGUF/LoRA 兼容与新 API 输入事件；1 + 1 + 2 = 4（正确性变化深入） | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 验证数值、接口与状态](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；其它确版分项见 §4 |
| [Qwen #232 停止词](https://github.com/QwenLM/Qwen/pull/232) | 2023-08-23 | API 将停止请求接入非流式解码路径，但不支持流式自定义停止词，涉及合同的一致性；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE`，[Ch42 请求状态机](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机)；停止、实际 token 与已交付输出不可混同 |
| [Large Language Model as a User Simulator v1](https://arxiv.org/html/2308.11534v1) | 2023-08-23 | 由真实对话学习用户侧下一问，与固定助手交互制备多轮 SFT 轨迹；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 按角色分配监督](../../../../books/part-04-training-system/29-sft.md#是否应该对-prompt-也计算-loss)；保留用户模拟、助手监督及评分三者身份 |
| [L²R v1](https://arxiv.org/html/2308.11512v1) | 2023-08-23 | 检索器更新时对齐同候选集的排名分布，允许只编码新增文档，而不是按旧坐标逐点拟合；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)只补排序兼容的可选迁移；实际写后通过。 |
| [GrowCLIP v1](https://arxiv.org/html/2308.11331v1) | 2023-08-23 | 数据分阶段增加时重选双塔和共享层容量，并把超网初始化与最终子网训练分开；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)只补随数据到达重选结构与累计费用；实际写后通过。 |
| [Are current long-term video understanding datasets long-term? v1](https://arxiv.org/html/2308.11244v1) | 2023-08-23 | 用独立人评的短片段与完整视频对照，发现长视频标签可能不需要长程信息；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 视频评估的时间必要性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) |
| [Diversity Measures v1](https://arxiv.org/html/2308.11189v1) | 2023-08-23 | 用同提示多次输出的离散或向量分歧提出错误风险信号，不取内部置信度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 风险与预测集中程度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先分清风险预测分布的集中程度与参数信心) |
| [ViLLA v1](https://arxiv.org/html/2308.11194v1) | 2023-08-23 | 从整图说明推得区域–属性弱标签，再交给标准双向对比训练；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 区域地址监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督) |
| [Hey That's Mine v1](https://arxiv.org/html/2308.11123v1) | 2023-08-23 | 以新生成样本中可检测的训练子集标记提出消费线索，而不是检查生成器权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 归属对象与可见权限](../../../../books/part-06-ai-infrastructure/72-security.md#先声明归属对象与可见权限再选择标记载体)已有训练数据弱标记传播与独立负对照 |
| [Furnishing Sound Event Detection with Language Model Abilities v1](https://arxiv.org/html/2308.11530v1) | 2023-08-23 | 将声学事件类别与起止时刻放入语言 decoder 的结构化序列，由声学证据独立验时间；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 音频时钟与可见范围](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#音频时钟空间通道与可见范围) |
| [Multi-event Video-Text Retrieval v1](https://arxiv.org/html/2308.11551v1) | 2023-08-23 | 一段视频用多个代表帧，处理视频和事件文本的一对多正例，并区分命中任一事件或全部；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 帧预算与事件覆盖](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#帧预算事件覆盖与补充读取) |
| [Video OWL-ViT v1](https://arxiv.org/html/2308.11093v1) | 2023-08-23 | 把对象身份槽移出每帧空间 grid 并传给下一帧的定位解码器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 静态生产者与时间消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#静态生产者与时间消费者的交接) |
| [SUM-L v1](https://arxiv.org/html/2308.11489v1) | 2023-08-23 | 以叙述近邻构造不要求同步的跨视点弱配对，再约束视频–文字对齐；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 配对范围与监督接入](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [LTContext v1](https://arxiv.org/html/2308.11358v1) | 2023-08-23 | 让窗口内局部与跨窗口同偏移稀疏注意串接，保留全时间跨度而不是只看低帧率视频；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 帧预算与事件覆盖](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#帧预算事件覆盖与补充读取)；不扩大成线上流式能力 |
| [MatFuse v1](https://arxiv.org/html/2308.11408v1) | 2023-08-23 | 按材质通道分别压缩，拼接后联合去噪、由同一渲染读口评价，而非把各材质图独立生成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 分验重建表示和带噪路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#表示的重建几何不等于带噪路径的学习几何) |
| [IT3D v1](https://arxiv.org/html/2308.11473v1) | 2023-08-23 | 用已知姿态的粗模型渲染组织派生视图，把对这些视图的约束与扩散先验并用，不把每张派生图当逐像素真值；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 恢复视图是派生条件](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#恢复视图仍是派生条件) |
| [Unsupervised Prototype Adapter v1](https://arxiv.org/html/2308.11507v1) | 2023-08-23 | 用每类高置信目标样本建 visual prototype，保留 CLIP 文字先验并与带训练的 adapter 分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23 的局部适配边界不变；该证据只比较给定类别与目标样本上的初始化/适配 |
| [Knowledge-Aware Prompt Tuning v1](https://arxiv.org/html/2308.11186v1) | 2023-08-23 | 用外部类别描述与可学 prompt 引导不同粒度的 CLIP 匹配，并报告已见与未见类反向变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；是类别描述的有限适配分支，不改变外部文本与独立图像支持分验 |
| [ReLLa v1](https://arxiv.org/html/2308.11131v1) | 2023-08-23 | 同一历史窗口预算按目标项选相关行为，并将检索视图作为额外训练输入，区分更长与更相关；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76 检索域与信息需求](../../../../books/part-07-agent/76-rag.md#先确定检索域与信息需求再改变查询表达)；不把点击预测当通用回答 |
| [Composed Image Retrieval using Contrastive Learning and Task-oriented CLIP-based Features v1](https://arxiv.org/html/2308.11485v1) | 2023-08-23 | 重要修订：只采用相对 CVPR 旧稿的分阶段与联合训练的配对消融；双塔和 TargetPad 代码不重报、不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；实验改变训练阶段选择的局部证据，不扩大现有表示与真实任务分验 |

## 4. 证据与知识整合

### [Tryage v1](https://arxiv.org/abs/2308.11601v1)

[v1 预测路由与图 2–5](https://arxiv.org/html/2308.11601v1)先区分已知所有候选损失的 oracle 与预测每个 `prompt × model` 损失的实际 router，再用模型属性的加权惩罚改变候选选择。实验用 Pile 多域 masked language modeling、11 个候选模型；对 Gorilla/GPT-3.5 的对比是选择器对照，不把它们当同路生成模型。图 5 主要比较有效模型大小与 proxy 质量，不能证明真实尾延迟、单位费用或新域的质量。Ch62 已要求先筛权限与合格候选，再按净效用路由。

### [ProAgent v1](https://arxiv.org/abs/2308.11339v1)

[v1 方法及表 1／图 2](https://arxiv.org/html/2308.11339v1)将环境的符号状态写成文字，按队友最近行为修正 belief，同时检查自身 skill 的前置条件，再用环境的既有控制器执行。Overcooked 五种布局分别交换玩家位置，人类代理不是人类实测；图 2 用五个随机种子、每局 400 步。表 1 玩家 1 在 cramped room 不及 FCP、forced coordination 不及 PBT，不由玩家 0 的优势推导全布局适应。未配平 LLM 重规划开销，亦不证明实际团队授权或安全。

### [llama.cpp CUDA softmax 纠错 master-800c963](https://github.com/ggml-org/llama.cpp/releases/tag/master-800c963)

Release UTC 08-22 18:57:57Z，转北京 08-23。[确版](https://github.com/ggml-org/llama.cpp/commit/800c963.patch)只改 CUDA `soft_max_f32` 有效行的最大值处理及随后指数归约，稳定表述在精确实数有效行上不改变归一化目标。浮点误差、极端非有限值、掩码和其它后端仍需独立测试；本轮没有运行或声称修复所有 softmax 缺陷。

同窗 [#2724](https://github.com/ggml-org/llama.cpp/commit/46ef5b5fc.patch)更正 tokenizer 空格处理；[#2725](https://github.com/ggml-org/llama.cpp/commit/777f42ba1.patch)改转换特殊 token 标识及 loader 的对应消费，[#2738](https://github.com/ggml-org/llama.cpp/commit/335acd2ff.patch)改 LoRA tensor 名称映射，均非新量化格式、无旧制品无损证明。[#2683](https://github.com/ggml-org/llama.cpp/commit/c63bb1d16.patch)让 MMQ 默认启用并保留选择路径，不能签到所有负载都更快；[#2306](https://github.com/ggml-org/llama.cpp/commit/b8ad1b66b.patch)在输入边界允许文本与 token ID，明确 tokenizer/制品身份与调用者责任，未做运行时安全校验。[#2714](https://github.com/ggml-org/llama.cpp/commit/62959e740.patch)将 PPL 的上下文/累计方式可配置，不和旧无步长 PPL 混比。

同窗 [#2707 合入](https://github.com/ggml-org/llama.cpp/pull/2707#event-10160610431)为 UTC 08-22 16:14:09Z。[最终 patch](https://github.com/ggml-org/llama.cpp/commit/bac66994cf356cf488078c056831396eb4ce31d5.patch)把两件事分开：`make_qkx2_quants`尝试不同整数赋值，用权重拟合 scale/min 并按加权误差选结果；Q2 reference 用绝对误差，Q4 与改到的 Q5 路径用平方误差。另一处按张量递交不同已有类型：`MOSTLY_Q2_K` 下 `attn_v`、`attn_output`、`ffn_down/up/gate` 转 Q3_K，不是全模型两位；`MOSTLY_Q4_K_S` 的前四个 `attn_v` 与 `ffn_down` 用 Q5_K，并非早期的前两个 Q6_K。[PR 汇总](https://github.com/ggml-org/llama.cpp/pull/2707)在 LLaMA-2 7B、512 上下文报告的制品大小与 PPL 不是相同方向的统一收益：Q2 混配的文件略缩，Q3_K_M/Q4_K_S 的改进伴文件增大；不把 squash message 里的中间数值逐一当成合入版结果。改的是离线重编码，不是新解码格式或实测 kernel 提速；[Ch49 的量化粒度与校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)及其执行路径分验已覆盖。

### [Qwen #232 停止词](https://github.com/QwenLM/Qwen/pull/232)

[确版](https://github.com/QwenLM/Qwen/commit/a3a5b3de4.patch)给 API 增加 `stop`，非流式把该条件交 tokenizer/model 并处理响应文本；流式生成器仍显式不接受自定义列表，README 对该限制一致。只确认非流式接口改变，不把源码里流式分支的参数形状当已经支持，不宣称停止后的可见文本与 token 边界普遍等价。Ch42 要求分别保存生成终止原因与实际对外提交。

### [Large Language Model as a User Simulator v1](https://arxiv.org/html/2308.11534v1)

§3 在 ShareGPT 上用用户侧 token 训练 UserGPT，另让它和 GPT-3.5-turbo 对话，最终助手 ReaLM 的 SFT 只监督助手侧；超过 2048 token 用清空历史启新会话限制循环，不能保证自然的人类结束分布。表 3 的等 10K、同主干对照，Vicuna-Bench 均分略高，但 MT-Bench 逐点均分 5.3406 低于 Vicuna 的 5.9406，图 2 成对胜负却方向不同。制备和评测依赖外部模型，不能代真实用户检验；适用结论是角色监督与制备来源分账。

### [L²R v1](https://arxiv.org/html/2308.11512v1)

§4.1–4.3 保存有限回放候选，给新、旧文档做难负例选择，再在同一当前 query 与训练候选上约束用旧文档向量、现文档向量得到的 score 分布；这不是对整个旧库保证排序不变。表 3/4 比较同代重编码与混合代消费，表 4 的 LL-LoTTE 最后一轮 S@5 为 rank 44.6、embedding 38.8、vanilla 33.3；表 6 去掉一项多样性时个别 MRR 可小涨。评估是人工构造的渐变/热点文档流，含合成伪正例制备；不证明端到端 RAG、ANN 更新或线上省时。

### [GrowCLIP v1](https://arxiv.org/html/2308.11331v1)

§3 图 2/3：每阶段在前一子网基础上扩展超网，将保留/复制的旧权重与随机初始化做混合，再经超网训练和参数量惩罚选结构，最后训练所选子网；这里的 PIM 是参数初始化，不是复用 optimizer moments。表 3 以 CC12M 随机分四批累积，6M 处平均零样本分类 32.0 对 29.7（从头训练的固定 CLIP），但 CIFAR-10、CIFAR-100 均退；表 6 同一 188.4M 最终结构从头 vs 增长路径在 ImageNet 为 33.3 vs 36.1。前者还改变结构，后者经历的数据/训练路径不同，均不足以证明全流程等算力或任意漂移稳定；搜索、超网与训练费用都须计入。

### [Are current long-term video understanding datasets long-term? v1](https://arxiv.org/html/2308.11244v1)

§3 用不同的人评任务分别判完整视频、单一短片段；短片段口径按每个视频中最有共识的片段给出视频类别，不是随机抽一帧。表 2 中 Breakfast 为 93.33% 对 90.0%，而 LVU–Speaking 为 80% 对 60%；后者还出现全局标签仅指片中部分人物的歧义。该实验否定“长素材本身使长程信息必要”，但不证明随机片段可替换全文、所有长视频标签都无用，或自动系统能无成本挑到有信息的片段。

### [Diversity Measures v1](https://arxiv.org/html/2308.11189v1)

§3–5 从重复回答计算答案频率的 entropy/Gini 和表示的质心距离；在 CSQA、DRAW-1K、Last Letters 上检查不同温度下的失败相关。§5.4 的 DRAW-1K 中，质心选提示的失败率比平均提示相对高约 18%；§5.6 错误预测器按各数据集单独训练、在未配平留出集测，不能用公共特征冒充跨域无需校准。共同偏误可以产生一致错误，数值答案嵌入邻近也不等任务答案等价；须计重复生成和分域回归，不把少分歧作为正确证书。

### [ViLLA v1](https://arxiv.org/html/2308.11194v1)

§4 图 3 在固定总属性预算的 DocMNIST 上改变每图区域–属性对数量，整图监督的双向区域检索均下滑。§5 先从候选区域和属性学习弱映射（正例图至少一处、缺失属性作对照），再以分数接近该属性最大值的区域构造伪对，加入原整图对做常规对比学习。表 3 在 DocMNIST 与 DeepFashion 支持局部检索，表 2 的 LVIS common AP 42.4 低于 RegionCLIP (CC3M) 的 43.5，训练来源也不完全相同；MIMIC-CXR 缺真实区域–属性标记，表 4 分类不能代位置真值或临床验证。

### [Hey That's Mine v1](https://arxiv.org/html/2308.11123v1)

§3–4 在受控训练子集使用共享弱标记，用生成后样本的检测统计而不是单张图片回指训练资产。表 1 是检测器在已标真实图与增强图上的准确率，表 2 才是生成传播检验；例如 CIFAR100 的弱档位 `p=0.194`，不是可靠阳性，不能把在原图能解码外推到再训练。仅 CIFAR 受控设置和披露增强，不授任意模型可检、单图确有训练来源、阻止复制或法律归属。

### [Furnishing Sound Event Detection with Language Model Abilities v1](https://arxiv.org/html/2308.11530v1)

方法节把起点、终点和类别编码为同一可解码文本序列，声学 encoder 与 decoder 可分别替换。DESED 表 2 中同一 HTS-AT encoder 下，BART 的测试 event F1 为 .491，低于原 baseline 的 .520，BERT 到 .537；segment F1 与 event F1 并不等价。要解析并评估实际时间，不从可读句子或单一数据集宣称开放事件覆盖、流式时钟或通用声学精度。

### [Multi-event Video-Text Retrieval v1](https://arxiv.org/html/2308.11551v1)

§4 图 2 从 CLIP 帧向量以 K-Medoids 选代表，在 text-to-video 训练去掉同视频其余正例的竞争，不把其它事件描述强制聚成当前语言向量；均值和最大值是不同视频相似度入口。表 2 的 video-to-text 不用 Recall@1 冒充多事件全命中；表 4/5 中 max 在 Charades-Event 的结果不能继承到 ActivityNet。两套既有活动数据和代表帧代理不证明边界定位或任意事件可召，聚类及多帧读入也有代价。

### [Video OWL-ViT v1](https://arxiv.org/html/2308.11093v1)

§3.2–3.3 图 1/2 用 grid 外的 decoder queries 表示对象，上一帧更新后的 query 作下一帧初始化；微调冻结图像、文本 encoder，只改 decoder 和检测头。训练把已匹配轨迹和新出现对象区分，不是一帧一帧独立跑 detector 后关联。表 1 TAO-OW 的 Unknown OWTA 45.4 对独立检测再跟踪基线的 31.0；AOA 行见过对应类别，不是同一未见类控制；Known OWTA 仍低于 OWTB（59.0 对 60.2）。没有真实遮挡/切镜一般保证，也没有端到端实时或缓存预算证明。

### [SUM-L v1](https://arxiv.org/html/2308.11489v1)

§3.1–3.3 以第一/第三视角的叙述向量相似寻找最近配对，用跨视点弱对和视频–文本目标共同训练；语义近邻不能作为同步事件、同一物体或同一动作细节的真值。Charades-Ego 表 5 从仅第一视角 24.7 mAP 到跨视点 25.6 再到 26.3，表 6 共享两侧 encoder 权重降到 25.3。保留叙述生成、近邻匹配、额外视角 encoder 与回归成本，不另签机器人动作或真实多摄像头校准。

### [LTContext v1](https://arxiv.org/html/2308.11358v1)

§3.1 图 2：局部分支按窗口查询并给 K/V 重叠，远程分支按窗口内相同偏移跨所有窗口交互；它既不是任意帧全连接，也不是简单丢帧。表 3 的 50Salads F1@50 为 82.0，去掉局部或长程分别为 77.4、74.1；附录图 9 单纯下采样也退。结果针对帧级分割和既有特征，不与完整视频分类的必要性共用评价，亦不证明因果流式或任意长时延可控。

### [MatFuse v1](https://arxiv.org/html/2308.11408v1)

§3.1–3.2 分别以码本压缩 diffuse/normal/roughness/specular，沿通道拼接 latent 后联合扩散与重建，rendering loss 在消费者所用空间里量误差。表 2 多 encoder 的合成材质 rendering RMSE 为 .041，对照单 encoder 的 .227（16,384 码）；这是重建消融而非全条件生成质量。§5 最大分辨率 256²，高频纹理受限；真实材料、任意光照、控制组合和部署资源不能由该表签发。

### [IT3D v1](https://arxiv.org/html/2308.11473v1)

§4 先从粗 NeRF 渲染固定姿态，用 image-to-image 合成候选，再将判别器分布约束与 SDS 的先验共同用于细化。同姿态候选仍会内容不一致，图 3 的 L2 分支倾向平均，图 5 只展示轻度的几何与多面问题可有修正。§5 人评在 15 个 prompt 比较外观，§6 复杂 prompt 可令制备失败；没证明几何真值、通用多视图一致、自动数据更新或同成本收益。

### [Unsupervised Prototype Adapter v1](https://arxiv.org/html/2308.11507v1)

§3.2 用已有类别及 CLIP 分数为每类取 top-K，无标注图像的归一特征均值初始化 prototype；读出与原 CLIP logits 融合，另对比拟合单线性层。表 3–4 说明直接用 prototype 与训练版本不可混，且 (K) 的收益不单调。未消除初始 CLIP 的选样偏差，也没有开放词表下自动发现类别或端到端服务证据。

### [Knowledge-Aware Prompt Tuning v1](https://arxiv.org/html/2308.11186v1)

§3.2 图 3 区分依赖类别文字知识的 prompt 与可学习适配，并以视觉适配头给局部条件。表 4 只加 knowledge 时平均新类 64.02→67.24，旧类 79.41→77.70；完整组合旧类 78.41，仍非各维度都增。外部文字描述及少样本接入均有成本，测试是在已定义类别和分类读出上，不证明事实依据、开放任务检索或未见任何类别描述时仍能迁移。

### [ReLLa v1](https://arxiv.org/html/2308.11131v1)

§3.2–3.3 以待读目标作查询，从既有行为里取相关的 `K` 条代替最近 `K` 条，另将原输入和检索变体都纳入 SFT。图 6 对比行为条数而非严格等 tokens；表 2 的 AUC 为 0.7872，去 mixture 为 0.7724，去 retrieval 为 0.7596；零样本去 retrieval 是 0.7013→0.6993，不能把训练混合的全部增益记到线上检索。标签是域内推荐点击，不是问答正确；训练变体、历史编码与读取都付费，未验线上体验或任意扩窗。

### [Composed Image Retrieval using Contrastive Learning and Task-oriented CLIP-based Features v1](https://arxiv.org/html/2308.11485v1)

[CVPR 2022 正文与 demo](https://openaccess.thecvf.com/content/CVPR2022/papers/Baldrati_Effective_Conditioned_and_Composed_Image_Retrieval_Combining_CLIP-Based_Features_CVPR_2022_paper.pdf)已用修改文字与参考图融合做检索，[2022 代码](https://github.com/ABaldrati/CLIP4Cir/blob/a6cd95d9f00a3aa8fa5ab4eb1d0442518d28ad7f/src/clip_fine_tune.py)已支持 image/text/both 与 TargetPad。只取 v1 §4 表 5/6 的新对照：双塔可调条件下，分开训练 encoder 和 Combiner，对比同时训练的 FashionIQ 平均 R@10 为 40.80 对 37.71，CIRR 全库 R@1 为 42.05 对 40.03；CIRR 的子集 R@1 另列，不当成同一全库分母。阶段数和真实算费不等价，有限验证集不证明普遍两阶段更优、索引兼容或端到端省时。

## 5. 缺口与下一步

- **本窗终态保留项：** [SPEGTI/MarkovGen](https://arxiv.org/abs/2308.10997v1)、[TVM 量化](https://arxiv.org/abs/2308.10905v1)、[RepFusion](https://arxiv.org/abs/2308.10916v1)、[UniDoc](https://arxiv.org/abs/2308.11592v1) 的 v1 已读，提交与登记组合范围仍跨北京时间日界。只以受影响条目的 08-22/23 原榜、邮件或带时点的作者确版重开，见[源记录](../_sources/daily-20230824/DISCOVERY.md#具名筛选及复核样本)。SONAR 不重报；若取得同期旧 PDF 字节证据或有实质差异的可定日版本，只重开该家族。
- **本窗终态保留项：** arXiv 未恢复的同窗主题分页与 New/Cross/Replacement 原始记录，及 §2 所列机构同期目录，只在同期原榜、邮件或具名确版原件到达后逐源重开。仓库有效空仅对分支、Seed 的 11/11 仅对回传论文目录。混元持续暂停。以上保留项不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Hegel（非作者，候选及 Books 实际段落）

结论：通过

独立核 22 项、九个原榜定位、登记查询 48/21/7、#2707 与 Qwen #232 的固定补丁、四项跨日隔离，及 SONAR 与已有家族的关系；局部回放不是完整三栏。Diversity Measures 的约 18% 明确为 DRAW-1K 失败率相对变差。Ch76 段落保留混合代与全量重编码的对照，Ch28 段落保留固定结构续训与同结构从头的总成本口径，并通过 [GrowCLIP v1 Table 7](https://arxiv.org/pdf/2308.11331v1#page=8) 的同分与更高分工作点核了反侧。V3 结构另验。
