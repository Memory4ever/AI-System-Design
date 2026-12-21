# Daily Research — 2023-10-18

**规范：** V3
**窗口：** 2023-10-17 ～ 2023-10-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T19:30:00+08:00

## 1. 结论

数据移动、量化／剪枝率与实际执行分账：PIM-GPT 和 G10 不提供实机部署收益；Chameleon 有 FPGA 原型，但子系统和整请求不可混算；Qwen Int8 是 GPTQ 权重格式。AdaLomo 的训练显存收益与吞吐下降并存。RaLLe v2 阻止把固定检索的 Identity 任务数值错归给生成器。原榜 1,138 是 New/Cross/Replacement 原始数，不是候选数。正文保留 38 个归属已核家族，含十二项重要修订；首次公开归属未闭的 NASH 含原证据段移到来源账隔离，不改动其原记 arXiv 事件日期。本页没有共享文件写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 实取 1,481 个日期项，UTC 窗内为 0，前后记录 10-11 07:00Z、10-19 07:00Z | 受阻 | RSS 不是当年 Research 全量目录；以本窗同期目录或可定日具名原件恢复 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)实取现代目录及日期范围补检；Wayback 最近指针 10-20 12:13Z 晚于时窗，旧正文直接回放尝试未得 | 受阻 | 缺同期研究页可枚举切片或当窗具名技术原件 |
| SRC-GOOGLE-AI | [Google Research 十月 Blog](https://research.google/blog/2023/10/)第 1/2 页按降序读过 10-18 到 10-13 边界，无 10-17 日期卡；[DeepMind 论文 p9](https://deepmind.google/research/publications/page/9/) 10-18 到 10-09 之间无同日卡，现代题录自述是精选；旧 Pubs 回放未取到 | 受阻 | 两个现代列表的窗边片段已核；需同期完整研究目录或具名可定日原件 |
| SRC-META-AI | 实读[同窗 FAIR Research 回放](https://web.archive.org/web/20231016175912id_/https://ai.meta.com/research/)的六个精选出版物链接与分类导航；另读[当前 Research](https://ai.meta.com/research/)及混排博客片段。同题预训练稿的较早公开见 OpenReview 行 | 受阻 | 已恢复同期主页，不是按日的完整发布账；只有同期可枚举完整题录或可定日的具名官方原件补齐余缺 |
| SRC-QWEN | [当日发布补丁](https://github.com/QwenLM/Qwen/commit/899bc5bb98b786c9dc946ecf3949d09b1444b463.patch)、[GH Archive 12Z](https://data.gharchive.org/2023-10-17-12.json.gz) public event、两份确版模型配置及父子评测表；[明细](../_sources/daily-20231018/DISCOVERY.md#qwen-当窗发布) | 受阻 | 主支及模型具名发布已核，不能代表同期 Research 全站；以同期目录或其他可定日具名件恢复 |
| SRC-DEEPSEEK | [11-07 官网回放](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)取到，晚于本窗；[旧 Coder 主支限窗历史](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-16T16%3A00%3A00Z&until=2023-10-17T15%3A59%3A59Z)的提交组为空 | 受阻 | 缺同期官方研究目录或具名技术原件；具名分支不能代表站点整日 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)取到现代目录；[Cookbook master 限窗](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/?since=2023-10-16T16%3A00%3A00Z&until=2023-10-17T15%3A59%3A59Z)提交组为空 | 受阻 | 需要同期旧入口或可定日的具名技术件 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停，未访问 | 受阻 | 仅用户明确恢复后重开；不计无命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)取到现代目录，历史指针在 2026-06；[ChatGLM2 主支限窗](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-10-16T16%3A00%3A00Z&until=2023-10-17T15%3A59%3A59Z)提交组为空 | 受阻 | 需要本窗官方目录或原始具名发布 |
| SRC-BYTEDANCE-SEED | [官方 2023 年论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)无地区头为空；`x-tt-locale: US` 已留存的当前回填目录有 11 条、末页无后续，逐条核时间后本窗 0 条，最近前后条目为北京时间 09-09／10-20 | 受阻 | 目录字段不是同期公开日志；只有同期目录或可绑定团队及公开日的原件能补历史余缺 |
| SRC-BAIDU-ERNIE | [百度供稿的 4.0 公告](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)北京时间 10-17 17:22，证实 ERNIE Bot 邀测与千帆可申请；[ERNIE 博客](https://ernie.baidu.com/blog/zh/)现代页、[release/v1.5 限窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-16T16%3A00%3A00Z&until=2023-10-17T15%3A59%3A59Z)提交组为空 | 受阻 | 发布事实已核，演示或厂商百分比不支持模型设计、可比质量或全站覆盖；若找到同期技术报告或有稳定评估协议的原件，定点重开 4.0 |
| SRC-XIAOMI-MIMO | [原始项目](https://github.com/XiaomiMiMo/MiMo)官方 README 的 MiMo-7B 是 2025 系列 | 不适用 | 只限正式 MiMo 来源 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)取到现代页，未得历史指针 | 受阻 | 以本窗早期官方目录或可定日具名技术件恢复 |
| SRC-ARXIV | [Tue 17 官方榜回放](https://web.archive.org/web/20231017150248id_/https://arxiv.org/list/cs/new)，New 630／Cross 72／Replacement 436；[主题词、原件指纹、分区、停止范围与具名处置](../_sources/daily-20231018/DISCOVERY.md) | 已检查 | 限约定主题与两个具名版差队列，不宣称全学科召回；早稿外部缺口见 OpenReview 和 §5 |
| SRC-OPENREVIEW | 实读 KGQuiz、STORM、MiniGPT-v2、Abstract Symbols、In-context Pretraining、Llemma、NASH 等早稿触发，[日期字段、确版与重开](../_sources/daily-20231018/DISCOVERY.md#具名早稿与本窗差额) | 受阻 | 多个 ICLR 初稿已知更早公开，STORM 实现也早于本窗；NASH 的早 `pdate` 不单独证明附件公开。不将当前会议终稿倒推 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PIM-GPT v1](https://arxiv.org/html/2310.09385v1) | 2023-10-17 | 自回归阶段在 bank 内执行向量矩阵乘，将向量操作交外部 ASIC；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#硬件升级不是最终答案) 有近存／主机交接准则，不采用模拟规模与倍率为硬件资格 |
| [SALM v1](https://arxiv.org/html/2310.09424v1) | 2023-10-17 | 直接给语音 reader 文本候选并用语音训练教其消费，显示关键词精度／召回取舍；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器) |
| [OOD Logical Reasoning v1](https://arxiv.org/html/2310.09430v1) | 2023-10-17 | 同题拆持答案的置换和改变答案集合的替换，分别解释得分变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#context-evaluation-要分离-knowledgeuse-与-harness-brittleness) |
| [G10 v1](https://arxiv.org/html/2310.09443v1) | 2023-10-17 | 以图内张量非活跃期安排 GPU／主存／SSD 迁移，快层兜住短期限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch39](../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级) 承载预算原则，G10 的统一页表和整套迁移只有模拟对照 |
| [Setwise v1](https://arxiv.org/html/2310.09497v1) | 2023-10-17 | 将有限组内赢家用于堆排序，实际比较调用、质量和费用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) |
| [Sensitivity-Aware Mixed Sparsity v1](https://arxiv.org/pdf/2310.09499v1) | 2023-10-17 | 固定总稀疏预算下拆敏感度分配和局部评分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [Qwen 7B／14B Chat GPTQ Int8 发布](https://github.com/QwenLM/Qwen/commit/899bc5bb98b786c9dc946ecf3949d09b1444b463.patch) | 2023-10-17 | 在同发布表把中间精度选项、任务反侧与两个不同加载路径分账；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [KGQuiz v1](https://arxiv.org/pdf/2310.09725v1) | 2023-10-17 | 区分知识图谱支持下的识别、回忆与开放读出，排名跨协议翻转；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#context-evaluation-要分离-knowledgeuse-与-harness-brittleness) |
| [OMoE v1](https://arxiv.org/html/2310.09762v1) | 2023-10-17 | 用其他专家的历史子空间影响本专家更新，不改变路由定义；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#扩大容量时先决定稀疏单位与共享边界) |
| [MONITOR v1](https://arxiv.org/html/2310.09820v1) | 2023-10-17 | 以正提示锚点对比分离措辞与干扰敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定选入人口与分母，不替 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#context-evaluation-要分离-knowledgeuse-与-harness-brittleness) 分条件事实评价 |
| [Chameleon v1](https://arxiv.org/html/2310.09949v1) | 2023-10-17 | 分离 GPU 初扫／生成、独立近存 PQ 扫描和控制面，可按各自负载配置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#远端对象存储要分别预算往返请求与字节) 的远端状态／传输和回退；近存物理边界对照 Ch54 |
| [TRANSOM v1](https://arxiv.org/html/2310.10046v1) | 2023-10-17 | 异步持久化前设易失热副本，重启时可按恢复域回读；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io) |
| [Verbosity Bias v1](https://arxiv.org/html/2310.10076v1) | 2023-10-17 | 将模型偏长与违背人类偏好分开估计，按人的偏好方向报告异质性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#长度奖励改变学习支持不只是节省输出) 与 Ch66 evaluator 输入协议 |
| [ReMax v1](https://arxiv.org/html/2310.10505v1) | 2023-10-17 | 用同策略贪心输出奖励作基线，把 critic 更新代价换为额外生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch31](../../../../books/part-04-training-system/31-rlhf.md) 的 critic-free／reward 责任不变；未证明整体净速可迁移 |
| [SnapFusion v3](https://arxiv.org/pdf/2306.00980v3) | 2023-10-17 | 重要修订：新增相同移动生成配置跨三代实机分阶段时间；不重复评分，[v2](https://arxiv.org/pdf/2306.00980v2) | 深入完成 | 仅报告：不以设备代际实测改写 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 扩散路径与质量合同 |
| [Merging Experts into One v1](https://arxiv.org/html/2310.09832v1) | 2023-10-17 | 从混合已执行输出改为先按路由合 affine 权重，暴露激活位置的等价边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#扩大容量时先决定稀疏单位与共享边界) |
| [AdaLomo v1](https://arxiv.org/html/2310.10195v1) | 2023-10-17 | fused backward 保留时点，并加分解的二阶矩而不是全部 AdamW 状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch28](../../../../books/part-04-training-system/28-pretraining.md) 有 optimizer 状态与预算责任，受测全参替代中没有免除激活或通信 |
| [Rewarded Soups v2](https://arxiv.org/pdf/2306.04488v2) | 2023-10-17 | 重要修订：captioning 新增同目标权重插值与预测 ensemble 直接比较，并分实际选系数；不重复评分，[v1](https://arxiv.org/pdf/2306.04488v1) | 深入完成 | 仅报告：[Ch31](../../../../books/part-04-training-system/31-rlhf.md#从人群差异到多目标聚合) 已区分偏好来源、效用与评价；不把受限 proxy frontier 作部署选择 |
| [Generalized LoRA v2](https://arxiv.org/pdf/2306.07967v2) | 2023-10-17 | 重要修订：补 attention-only LLaMA-1/2 适配与有限 leaderboard 反侧；不重复评分，[v1](https://arxiv.org/pdf/2306.07967v1) | 深入完成 | 仅报告：[Ch30](../../../../books/part-04-training-system/30-lora.md#低秩以外的结构约束与参数共享) 的结构分责不变，不能移用视觉折叠计时 |
| [Does Localization Inform Editing? v2](https://arxiv.org/pdf/2301.04213v2) | 2023-10-17 | 重要修订：新增 ZSRE 外部人口的定位分数／编辑层预测对照；不重复评分，[v1](https://arxiv.org/pdf/2301.04213v1) | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 分位置诊断与改写权限 |
| [AMR-LDA v2](https://arxiv.org/pdf/2305.12599v2) | 2023-10-17 | 重要修订：已有训练增强外补直接给生成模型的提示增广和比较；不重复评分，[v1](https://arxiv.org/pdf/2305.12599v1) | 深入完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 提示与逻辑保真分验；不把增广当证明协议 |
| [Parallel Sampling of Diffusion Models v3](https://arxiv.org/pdf/2305.16317v3) | 2023-10-17 | 重要修订：增加固定 SD-v2 200-step DDIM 的容差—质量—时间对照；不重复评分，[v2](https://arxiv.org/pdf/2305.16317v2) | 深入完成 | 仅报告：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写) 不以域内 CLIP 变化定通用停止阈值 |
| [HyPoradise v2](https://arxiv.org/pdf/2309.15701v2) | 2023-10-17 | 重要修订：增加普通话／中英混说的 N-best 后校正对照；不重复评分，[v1](https://arxiv.org/pdf/2309.15701v1) | 深入完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器) 保留原声和首遍错误边界 |
| [LanguageBind v3](https://arxiv.org/pdf/2310.01852v3) | 2023-10-17 | 重要修订：新增语言枢纽的视频 scale 与音频跨模态读出切片；不重复评分，[v2](https://arxiv.org/pdf/2310.01852v2) | 深入完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器) 不从语言对齐推任意模态互换 |
| [PERQA v1](https://arxiv.org/html/2310.09696v1) | 2023-10-17 | 从初池递推表示再用原始多源证据回答，比较阶段去除与 precision/recall 反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融) |
| [Informative Query Rewriting v1](https://arxiv.org/html/2310.09716v1) | 2023-10-17 | 将改写是否自足与在特定 retriever 里是否有用分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融) |
| [VLIS v1](https://arxiv.org/html/2310.09767v1) | 2023-10-17 | 在文本模型解码时将视觉增量与视觉模型原文字先验拆开比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的观察与语言先验分责不变，不能将概率比当独立观测 |
| [Tabular Representation and Noisy Operators v1](https://arxiv.org/html/2310.10358v1) | 2023-10-17 | 冻结基础表，拆序列化与行列重排对结构任务读出的影响；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融) |
| [Position Bias in Summarization v1](https://arxiv.org/html/2310.10570v1) | 2023-10-17 | 分原语料首部偏置、模型出处与负例填充，比较不同协议的结论；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#long-context-reasoning-要冻结-positioncontent-与-length) |
| [Instruction Tuning with Human Curriculum v1](https://arxiv.org/html/2310.09518v1) | 2023-10-17 | 同指令样本改变跨主题和局部难度的训练排序；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#demonstration-schedule-也是-objective-的一部分) |
| [Contextual ASR Lattice Rescoring v1](https://arxiv.org/html/2310.09680v1) | 2023-10-17 | 保留首遍声学候选，另验路径语义重排与插入代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本次支持有限 WER，不替 [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器) 热词真值与独立流式验收 |
| [LLM-Aware In-Context Learning for Code Generation v1](https://arxiv.org/html/2310.09748v1) | 2023-10-17 | 用下游模型消费信号训练示例选择，拆结构相似与可用性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch74](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声) 的下游评估责任不变 |
| [Untying the Reversal Curse v1](https://arxiv.org/html/2310.10322v1) | 2023-10-17 | 增加事实评估的反向问答和判别两个接口，显示不能由正向成功外推；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从内部读数到机制证据) 保持读出与实际回归，不采用编辑配方 |
| [ConsistNet v1](https://arxiv.org/html/2310.10343v1) | 2023-10-17 | 去噪过程中按相机声明共享中间 3D 表示，再投回各视图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已分视图先验与几何真实，有限结果不验物理 |
| [CLEVA v2](https://arxiv.org/pdf/2308.04813v2) | 2023-10-17 | 重要修订：新增可复核数据／评分实现披露，英汉翻译明确为 SacreBLEU；不重复评分，[v1](https://arxiv.org/pdf/2308.04813v1) | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Counterfactual Memorization v2](https://arxiv.org/pdf/2112.12938v2) | 2023-10-17 | 重要修订：增加训练语料不同网站及分母的反事实记忆分布，给去重／合规审计补切片；不重复评分，[v1](https://arxiv.org/pdf/2112.12938v1) | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#去重为什么改变梯度而不只是节省磁盘) |
| [CoT Collection v2](https://arxiv.org/pdf/2305.14045v2) | 2023-10-17 | 重要修订：增加任务覆盖／样本扩量及域内保持对照；不重复评分，[v1](https://arxiv.org/pdf/2305.14045v1) | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#demonstration-schedule-也是-objective-的一部分) |
| [RaLLe v2](https://arxiv.org/pdf/2308.10633v2) | 2023-10-17 | 重要修订：实体链接结果更正并明确 Identity、不经 LLM 的测量对象；不重复评分，[v1](https://arxiv.org/pdf/2308.10633v1) | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融) |

## 4. 证据与知识整合

### [PIM-GPT v1](https://arxiv.org/html/2310.09385v1)

§§III–V、Table I、Fig. 8。bank 内做投影与注意力所需的向量矩阵乘，ASIC 做 softmax、归一化等不适合该阵列的操作，权重及 KV 的映射和中间量回传仍要付费。作者用 8 channel × 16 bank GDDR6、28 nm ASIC 综合参数及周期模拟器，同 T4 实测／Xeon 实测对比最多约 1.4B 的 8 个 GPT 配置，基准生成 1024 token、10 次平均，不能把跨证据类型的倍率称为同等部署验证。Ch54 近存节实读已有 placement、剩余跨界成本和硬件可得性；这是一种更偏 dense decode 的专用历史实例，未验证更大模型、批量请求、完整 prefill 或实际芯片，作为报告证据，不加新的生产路径。

### [SALM v1](https://arxiv.org/html/2310.09424v1)

§§3.1–3.4、5.1–5.2、Tables 1/3/4、Fig. 4。Conformer 及 4 倍下采样、投影把语音放到文本指令前；原语言权重冻结而 adapter、LoRA 等参与适配。GTC Talk 的 SALM 无／有文字热词：WER 17.0→15.8，关键词召回 .21→.45、精度 .94→.74；另换 nucleus 时 WER 14.9、精度 .66、召回 .57，不能把差值全归热词。Speech ICT 对照及扩大词表的误接受说明文本指令可消费不等声学证据，也不等专用 ASR 已淘汰。Ch23 已把原声、候选文本、读出身份以及插入／漏词分验；它另有 CTC 检索分支，不能倒写成本稿也使用 CTC 首遍候选。保无偏转写，分别计编码、适配、候选和生成。

### [OOD Logical Reasoning v1](https://arxiv.org/html/2310.09430v1)

§§3–5、Table 4。Shuffle 持原题语义与正解、但会换位置；Replace-Answer 在论文构造中把正解替成 NOTA，因此改的是备选集合及判读规则，不是第二次纯位置扰动。验证集 ReClor 的零样本 GPT-4 原题／置换／替换／二者为 .8735/.8405/.1454/.1312，LogiQA 置换反而 .4324→.5283；生成模型也换了相应提示，不能将差额唯一归给逻辑能力，更不能从 validation 移到私有测试集。Ch66 已区分同题保答案干预和真正改变输入任务，且要求冻结 harness/scorer；保逐切片及原题，不以一个 OOD 平均或一次提示代替。

### [G10 v1](https://arxiv.org/html/2310.09443v1)

§§4–5、7.1–7.6、Tables 1/2、Figs. 11–16。编译期按两次使用的间隔估计迁移 deadline，从 SSD 与 host 中安排去回路径，运行时仍须按页处理未在 GPU 驻留的访问。五个 FP32 训练负载、模拟 40GB A100／128GB DDR4／PCIe Gen3 ×16 与 3.2/3.0 GB/s SSD，相对无限 GPU 内存模拟上界为 90.3%；大批 ViT 受迁移带宽限制，ResNet152 的 SSD-only G10-GDS 不优于 DeepUM+，加入 host 后才改善，不能把整个差额只归 UVM 扩展。当前和下一 kernel 共同工作集超 HBM 时，预取也遮不住等待。Ch39 已分状态复用距离、期限和链路，Ch54 负责推理状态，不移植训练模拟为线上 KV 结论。

### [Setwise v1](https://arxiv.org/html/2310.09497v1)

§§3、4.2、5、Tables 1–3。一次让模型从三篇中选赢家，再将胜者读出用于堆／冒泡；不评价组合作为多跳证据的效用。BM25 top-100、同 Flan-T5-large、RTX A6000 的 TREC DL 2019，成对堆→三元堆平均调用 230.3→125.4、墙钟 16.1→8.0 s、nDCG@10 .657→.670；DL20 为 .619→.618，XL 的 DL19 为 .705→.693。单查询不同方法能用的 batching 不同，且没测跨请求批处理；listwise likelihood 另需 logits。Ch76 现有多人候选位置依赖、重复 heapsort 吞掉局部收益及重排预算，不将此次受限行当作任意组大小、模型、召回或 RAG SLO 结论。

### [Sensitivity-Aware Mixed Sparsity v1](https://arxiv.org/pdf/2310.09499v1)

§§2.2–2.3、3.1–3.2、Tables 1–4、Fig. 3。用校准输入的 Hessian 代理安排各权重矩阵稀疏率，局部显著性和剪后补偿另负责；128 个 C4 片段仅校准、不重训。总稀疏率 50% 的 LLaMA-7B，在 WikiText2 上 uniform OBS→uniform ISC→mixed OBS→mixed ISC 的 PPL 为 7.79/7.11/6.77/6.76；LLaMA-13B 的 50% mixed 仍为 5.68、dense 5.03。Table 4 的 4-bit＋50% 只是理论 8×；文中从相同总稀疏率推相同加速，未给相同 packing、非零分布、kernel 或墙钟，不采用该推断。Ch49 已分删选、编码、实际执行和形状依赖；不新增硬件格式结论。

### [Qwen 7B／14B Chat GPTQ Int8 发布](https://github.com/QwenLM/Qwen/commit/899bc5bb98b786c9dc946ecf3949d09b1444b463.patch)

当窗公开事件、固定子稿和确版配置见[来源账](../_sources/daily-20231018/DISCOVERY.md#qwen-当窗发布)。两模型配置都是 `gptq`、8 bits、group 128；名为 Int8 不等 W8A8，也不等旧 README 另节的 KV 量化。新旧补丁同时改旧 BF16／Int4 单元格，不能用跨版本分差讲 Int8 因果；同表 7B MMLU BF16/Int8/Int4 为 55.8/55.4/55.1，GSM8K 为 50.3/48.3/49.7，位宽不单调。单 A100-SXM4-80GB、PyTorch 2.0.1/CUDA 11.8，原补丁明示量化性能数字来自 AutoGPTQ，并另述 Transformers 通用加载路径有速度差；不能归给精度独一因素。不采用作者近似百分比为其他运行时保证。Ch49 已区分权重表示、量化内核、消费者、回退和真正的执行收益；早先日报的解码配置补丁是独立事件，本项不冒称已重新独立运行或配平。

### [KGQuiz v1](https://arxiv.org/pdf/2310.09725v1)

§§2–5、Table 1 和 Tables 2/4 的通用知识切片。同源图谱不等同问题或评分器：对错／选择提供选项，填空取匹配，开放生成再比较抽出的事实；十模型平均名次 TURBO/DAVINCI 在 T1 为 1/2、T3 为 3/1.7，不能用一项替另一项。图谱缺项、负例构造及语义判分会影响得分，开放生成的抽取也不是独立真值。保原答案、标签来源和各任务分项并计额外调用；Ch66 已分事实输入支撑、提取和 scoring 角色。只使用一般领域对照，不采专业领域内容。

### [OMoE v1](https://arxiv.org/html/2310.09762v1)

§§III–IV、Eqs. 10–14、Alg. 3、Tables I/II/IV。常规步骤积累输入和更新各参数，间隔步骤只对专家用其他专家的正则化投影平均。平均近似不等同时与各子空间严格正交，更不能从参数方差推出可解释专家或更均衡负载。8×A100、四专家、复制 BERT-base／RoBERTa-base／ALBERT-base 初始化；BERT QQP 的参数方差从 8.98e-5 到 3.11e-4，GLUE 平均小幅改善，同时低资源 MRPC／CoLA 有反侧。累计状态、投影及完整训练成本未折成净吞吐。Ch21 已实写交替更新、与语义分工不等价、历史子空间费用及原普通更新回退，不加同一分责的另一个 optimizer 目录。

### [MONITOR v1](https://arxiv.org/html/2310.09820v1)

§§3–5、Fig. 3、Eqs. 1–3、主结果表。校验正提示（已给正确事实）作为锚，同一目标在改写和添加干扰下比较输出概率；再按平均正锚概率归一。连正锚都不成功的项目被排除，且两个轴分别抽样，少调用不能替代全析因的交互测量。12 模型里 WizardLM-13B 的平均正确率 51.477，高于 Vicuna-13B 的 44.882；MONITOR 却 .560 对 .484（越低越好）。这证明两量尺排序可不同，不证明隐藏知识更真、概率跨模型可直接解释或可诊断任意用户场景。Ch66 已固定证据、人口、度量和逐条件失败；新复合标尺保为报告对照，不变更发布门禁。

### [Chameleon v1](https://arxiv.org/html/2310.09949v1)

§§3–6、Fig. 3/4/9。查询在 GPU 做 IVF 中心扫描，CPU 控制面转给多个存有 PQ shard 的 FPGA–DRAM 节点，本地做 PQ 距离与 top-k，CPU 汇聚再交生成；检索间隔决定两侧能否配平。AMD Alveo U250 64GB 与等容量 8 核 EPYC 配置的评估包含真实 SIFT/Deep 以及复制成高维的合成向量；CPU 扫 IVF＋FPGA 算 PQ、GPU 扫 IVF＋FPGA 算 PQ 各自相对全 CPU 搜索基线为 1.36–6.13×、2.25–23.72×。两者不是相互作分母，也不是整请求倍率。原型 RTX 3090、移入新的片段和重新消费的成本都在完整路径上；索引近似质量、并发和尾延迟不能从局部极值批准。Ch76 已分别对账远端对象的往返／字节／候选，以及检索与 reader；Ch54 的近存物理分支已明确一致性、放置及硬件不合的退路，不新增一套 RAG owner。

### [TRANSOM v1](https://arxiv.org/html/2310.10046v1)

§§III、IV.C、VI.B–D、Figs. 5/6/8。先写本地内存，数据再异步发到下一节点及持久存储；读回可用热副本重建。返回内存并不证明冗余或持久提交已达，缓存淘汰及共同失效也不能用下一节点自动兜住。GPT3-7B 单节点 8×A800-80GB 与 175B 16 节点的 checkpoint 微测不混；作者整栈 118→85 天是 §VI-B GPT3-175B、512×A800-80GB、300B 数据的提交至完成时间（本节提要另称 A100，以设置明细为限），同时变更诊断、重启和保存，未隔离 TCE。Ch35 实有稳定 snapshot、后台 I/O、全局 metadata/finalize 与上一已提交点回退；不把内存完成当可靠持久性或固定 RTO。

### [Verbosity Bias v1](https://arxiv.org/html/2310.10076v1)

§§4–7、Figs. 3/4、Eq. 6、Table 1。先用同 Vicuna 对三条创作问题的候选做位置交换，判断偏长，但内容未配平，不能从相关说偏差。再以人类偏好为参照，按人喜欢较短还是较长分层；GPT-4／GPT-3.5 的方向性差异 .328/.428，依赖受测语料、人偏好与平局处理，二元阈值还会漏掉组内距离形状。逐顺序、长度分箱及独立质量核验都收费。Ch31 已区分长度奖励、偏好与真实质量，Ch66 保留 evaluator 对象与分布；不采用一律偏短作为修复。

### [ReMax v1](https://arxiv.org/html/2310.10505v1)

§§4–5、Figs. 5/6、Table 1。采样序列的 reward 减去同 prompt 下 greedy 序列的 reward 形成基线；在该步它不由被采样动作决定。以第二次生成换掉 learned critic 的状态／反传，仍付 reward、生成和独立质量。GPT2 137M 的 IMDB 无 DeepSpeed、PPO 4 off-policy epoch 实验约 2.2×，OPT 1.3B 未见明显提速；表 1 对 7B 的 26s 对 14s 是单 PPO epoch 估算，而实际该配置 PPO OOM，不能当作实测。LIMA 300 样本用 GPT-4 判优仍见重复输出；不能由无 critic 宣告更稳、无偏好投机或必提速。Ch31 分配 critic、policy 和 reward 责任，保原 PPO／已验基线；本文只记录这种替代的局部工作点。

### [SnapFusion v3](https://arxiv.org/pdf/2306.00980v3)

重要修订实看 [v2](https://arxiv.org/pdf/2306.00980v2) App. B.2/Table 4 与 v3 App. B.2/Table 4–5、§5.2/Figs. 6–7。新增三个同系列 Apple 设备的 text encoder／每步 UNet／VAE 与总耗时：以 8 步计，iPhone 14 Pro／13 Pro Max／12 Pro Max 的每步 230/315/526 ms、全图 1.96/2.67/4.40 s，旧 v2 披露 14 Pro 点，但没有另两代同表；GPU 单精度、batch 2 的 A100 40GB 数据由旧 Table 4 移到 Table 5 不是新增移动证据。额外 FID/CLIP 曲线有旧附录证据，不把图重排全算新实验。设备散热、输入 population 与尾延迟不能由这三点补齐；结论限设备依赖，Ch24 仍分生成步数、学生和真实时延，不提升为所有端设备合格。

### [Merging Experts into One v1](https://arxiv.org/html/2310.09832v1)

§§2–3、Tables 2/3、Fig. 4。合并的是当前 router 选出的 affine 运算；同一个 post-merge activation 时，线性部分可交换求和／计算；逐 expert 各自先过非线性时一般不等价。BERT-Base 的 GLUE 五次均值，task-level MoE／MEO 为 82.2/82.3、所列 FLOPs 72.0G/28.6G；sequence-level 82.8/83.0，MRPC 等有回落。不能把估算 FLOPs 当实测时延，也不能把 token-level 瓶颈块和动态权重物化费用遗漏。Ch21 的共享 FFN 相邻段实分先合线性 delta 与完整非线性输出后混合，并有动态权重的生成、放置及回退。另一个 10 月早稿 Merge, Then Compress 对合并后压缩分工，非此家族。

### [AdaLomo v1](https://arxiv.org/html/2310.10195v1)

§§2–4、Table 2、App. A/D Table 6。沿较早 LOMO 把梯度消费同 backward 耦合，但不再只靠 SGD：保分解二阶矩、弃动量，再对分组更新做归一化。表 6 A800/NVLink、ZeRO-3，LLaMA-13B 8 GPU、microbatch 4，AdamW/AdaLomo 报表记忆 320.7/95.8 GB、每 GPU 每秒 1679.6/1456.3 token；不是更快。Table 2 7B 平均 29.1→30.8，HumanEval 11.6→11.0。激活主导时可释放量有限；校准及后续调优、额外二阶矩和全步费用均计，未核当前库实现或生产精度。Ch28 分 moment/optimizer 与训练系统预算，Ch30 的 LoRA 只训子空间，不把两者当同一个低内存合同。

### [Rewarded Soups v2](https://arxiv.org/pdf/2306.04488v2)

重要修订：[v1](https://arxiv.org/pdf/2306.04488v1) captioning 已有 COCO、ExpansionNetv2/Swin 及多 proxy 的权重插值，不能把既有样条当新；v2 §3.3 Fig. 5(a–c) 新列用户效用系数与插值系数的经验关系、其他指标曲线，并实比输出 ensemble 和参数 soup。相同起始模型对 BLEU1 和 ROUGE 专门化，COCO 代理上权重插值前沿至少不被示出的 ensemble 普遍压过，但仍要另选系数，且与 CIDEr 原起点及真实人偏好是不同验收；等于或接近 MORL 的工作点不证明普遍最优。训练 endpoints、同版本合并、参数搜索、组合质量和 inference ensemble 费用分开。Ch31 保多目标聚合与真实偏好合同，未授权自动从插值系数导出偏好。

### [Generalized LoRA v2](https://arxiv.org/pdf/2306.07967v2)

重要修订：v2 §3.2 的 language adaptation 与 Table 2 是 [v1](https://arxiv.org/pdf/2306.07967v1) 未有的机器对照；v1 已有视觉应用、结构搜索和折叠构造，v2 Table 4 的视觉吞吐不是语言端实测。LLaMA-1/2 7B 对 attention 层适配，结构搜索另用四套数据中各 5% 的随机样本做验证，不假设完全独立 held-out。LLaMA-1 ShareGPT，LoRA/GLoRA 平均 51.2/52.7，而 HellaSwag 77.9/77.4；LLaMA-2 表无匹配 LoRA 行，不以 pretrain 比较补造。Ch30 的结构求值已区分支撑张量、拟合与可折叠，现有证据不把视觉可折叠速度推作给定 LLM kernel 或服务净速。

### [Does Localization Inform Editing? v2](https://arxiv.org/pdf/2301.04213v2)

重要修订：对照 [v1](https://arxiv.org/pdf/2301.04213v1) §§4–5、Tables 1–6，旧稿的结论来自 CounterFact；v2 新增 Table 8 的 ZSRE 独立题集，另外 Table 7 用 RMSE/MAE 核 CounterFact。ZSRE 上，按所选层或 tracing effect 单独回归 rewrite score，R² 为 .795/.042，整体指标 .654/.059；在这套模型、编辑器和测量协议里，诊断信号不适合独自挑层。该相关比较不反证恢复诊断的用途，也不证明唯一知识位置或可靠编辑；保留原功能及非目标回归。Ch5 已明确编辑有效层未必是原存储层，不能由此施工改书。

### [AMR-LDA v2](https://arxiv.org/pdf/2305.12599v2)

重要修订：旧 [v1](https://arxiv.org/pdf/2305.12599v1) 已有同义逻辑变化的训练增强与 parser 对照；v2 的 Fig. 3/Table 5 把这些增广作为固定生成模型的额外输入。ReClor/LogiQA Test 上 GPT-4 的 .8960/.5388 增至 .9020/.5806；GPT-3.5 的 ReClor Test-H 反退 .5375→.5339。验证问题不变但提示内容和长度都变，不能唯一归因于逻辑定律或声称在 #43 的答案移除任务已获益。需另验 AMR 往返语义和无增广基线，并计入 parser、额外提示 tokens 和评测。Ch66 的分条件协议能承载边界，不提交通用增强配方。

### [Parallel Sampling of Diffusion Models v3](https://arxiv.org/pdf/2305.16317v3)

重要修订：[v2](https://arxiv.org/pdf/2305.16317v2) 已有迭代并行和主图像比较（200 步 DDIM 31.9/10.3s 基线），v3 App. C/Table 6 明列多个残差容差。固定 SD-v2、200 步 DDIM、CLIP 1,000 样本和 A100 计时：容差 0.1 的 CLIP/串行轮数/每样本为 31.9/15/2.6s；容差 0.5 为 31.5/13/2.1s。实际并行轮数和扩散步口径不等，也不因 CLIP 单指标相同就认为样本、种子与尾部等价。并行设备、工作窗及重复迭代付费；退回更紧容差或串行受控路径。只保良性图像生成证据，Ch24 保留 sampler 的独立验收。

### [HyPoradise v2](https://arxiv.org/pdf/2309.15701v2)

重要修订：与 [v1](https://arxiv.org/pdf/2309.15701v1) 原 Table 8 的 ATIS 比较，ATIS 已有，v2 移到 Table 9，不重计；v2 附录 Table 8 补普通话 AISHELL-1 与 ASRU 中英混说，改用 Chinese LLaMA2-7B，分别 20k/15k 对 N-best–transcript 训练。AISHELL-1 CER 6.3→5.0，ASRU MER 11.0→8.3，两个量尺不同；较优 oracle、更低 WER 或短配对时数不证明端到端同结果或任意混说泛化。N-best 漏项、第二遍改坏已对词、适配、词表和独立原声检查都留在验收。Ch23 的多语声学输入与文字消费者继续分责。

### [LanguageBind v3](https://arxiv.org/pdf/2310.01852v3)

重要修订：[v2](https://arxiv.org/pdf/2310.01852v2) 的 CLIP4Clip 数据替换实验不是新；v3 §5.1/Table 2 补 CLIP-L/14 支路和扩展的视频检索表，其中 LanguageBind 的 3M 对 MSR-VTT R@1 42.6、InterVideo 12.8M 对 40.7；两套语料、冻结方式和骨干不能当可比的增量数据价格。v3 §5.2/Table 4 也加 Clotho 的 text-to-audio R@1 7.7（ImageBind 6.0），不与 ESC-50 音频分类准确率合并。语言枢纽不等各模态间直接对齐，更不是传感信息无损。计编码、检索、原样本 provenance 与逐模态回归；Ch23 澄清统一读口不代表语义共享资格。

### [PERQA v1](https://arxiv.org/html/2310.09696v1)

§§3–4、Figs. 2–4、Tables 3–6。初筛有限候选后，下一轮匹配同时读问题和已取的证据，最后 reader 分开读多源证据；早轮漏项不能由固定池自动补回。MultimodalQA Table 6 全子集，SKURG→PERQA 的检索 P/R 为 89.6/77.7→87.1/81.6，QA F1 64.0→67.8；去迭代支路后 F1 53.4。去初筛另改成随机 16 件，不能把差额只归一个打分器，也不可用较高回答分代原证据已齐。Ch76 已要求冻结初始候选、后继重排、实际送入材料与最后答案；保原文及独立支持，计多轮读写和回退。

### [Informative Query Rewriting v1](https://arxiv.org/html/2310.09716v1)

§§3–5、Tables 1–3、Fig. 3。改写、编辑和蒸馏都不能代索引挑选，效果必须绑定下游检索器。同 QReCC，BM25 的人工改写／零样本增益改写 MRR 39.81/42.63，却 R@10 62.65/60.46；换 GTR，人工 MRR 43.15、零样本 40.64。移除 informativeness 指令的对照不是等 token 或等语义，因此只认证受测 prompt bundle；较长改写会添加不受支持的内容，额外 calls、词数与实际检索费用分计。Ch76 已分原 query、候选读出、改写监督代理与 final 支持，不让该方法替换原 query 回退。

### [VLIS v1](https://arxiv.org/html/2310.09767v1)

§§2–4、Fig. 2、Tables 2/3/6、附录阈值反侧。分别读同一视觉模型的有图／无图输出，以其相对支持重加权另一文本模型的词分布，和直接混合两个模型不同；输入同源，不能把比值解释成新增独立视觉证明。BLIP-2、OPT-IML 组合在 OK-VQA 上 34.2，BLIP-2 31.7、朴素混合 26.6；开放故事的 CLIP 代理 .72 仍低于 BLIP-2 的 .87，高阈值还缩去可用词。Ch23 已审同图读出的 visual vs text 起因，并保原图与独立核验；本稿报告这个特殊双模型折衷，不发通用概率校准或净费用结论。

### [Tabular Representation and Noisy Operators v1](https://arxiv.org/html/2310.10358v1)

§§3–5、Tables 1–4。以同表自动生成结构任务，区别坐标查找与结构重建；text-davinci-003、temperature 0、4,097 token 上限的受限结果。JSON/Markdown 平均查找 77.93/67.32，但 HTML 列寻找 79.83 高于 JSON 的 65.00；JSON 的重建 F1 在行重排下降 45 点。这些格式连表头与分隔符一起变，也不能把原结构任务的行列置换全部当标签保真。保行列身份、原表／parser 与不同长度成本，不把平均赢面宣告普遍格式优势。Ch76 实读已有 serialization 与 schema 的身份交互、行列回查及普通解析器退路。

### [Position Bias in Summarization v1](https://arxiv.org/html/2310.10570v1)

§§2–4、Figs. 2–4、Table 3。同语料内先比较参考稿与生成稿的源句对齐位置，再看 attention 和重排／替换输入端，三者不是同一证据。Multi-XScience 的 Llama2-7B，全部七篇／首尾两篇／首尾加随机中间是 Mean-R 20.21/20.06/19.32；BERTScore 82.80/82.80/82.58，说明接近指标与对源文定位不是同结论。随机填充改变信息分布，句子对齐只是显著性代理，不能把 attention 当证据充分或普遍确定位置因果。Ch66 已要求分别固定位置、内容和长度，计分层样本，保全文与原文引用。

### [Instruction Tuning with Human Curriculum v1](https://arxiv.org/html/2310.09518v1)

§§2–4、Tables 1/2。用同套 66K 指令在 LLaMA2-13B 比跨主题按全局难度交替、逐主题困难度阶梯、局部顺序和随机。Interleaving/Blocking/Shuffle 的 MMLU 为 57.74/55.63/54.76，但同表 Lambada 上 Spiral 76.13 略高于 Interleaving 76.10，基底 76.56 又更高；不把教育标签认作模型真实难度，和更大 Vicuna／WizardLM 样本比较也不归因顺序。教师合成与层次造数、优化顺序／批次边界及真实任务验收都需支付。Ch29 已要求 schedule、样本身份和独立能力恢复共同检查，不提交单一人类课程默认。

### [Contextual ASR Lattice Rescoring v1](https://arxiv.org/html/2310.09680v1)

§§3–5、Tables 1–4。在原 Kaldi lattice 上把路径词序的神经语言分数与首遍声学信息组合，而不是重做声学感知；原候选缺字无法靠重排补回。以 Lattice Type 1、LM scale 7、插入惩罚 .5，clean WER 7.64→6.65、other 21.03→17.32。两个测试子集的绝对率直接取表，不采用原文相对百分比；同一路调参和独立热词误插入没有验证，额外重排费用与流式时延未知。Ch23 的语音条件／文本 prior 与后验分责已有，保无重排首遍和独立原声核验。

### [LLM-Aware In-Context Learning for Code Generation v1](https://arxiv.org/html/2310.09748v1)

§§3–5、Tables 1–3。将特定生成器对候选示例的有用度做监督训练检索器，不是简单用题面相似或部署仍能拿到答案；课堂小型编程题用测试验最终输出。MBPP 上同 CodeGen 的随机／GraphCodeBERT／LAIL pass@1 为 15.20/17.40/18.60；样本平均仅三个测试，不能从执行代理批准生产代码正确，也不能假设换消费者仍有排名优势。训练标签产生、真实调用、检索 token 和独立测试都计入。Ch74 既有冻结生成器下"设计信号和采样噪声"分验；报告保这个教学题工作点，不另写选择器。

### [Untying the Reversal Curse v1](https://arxiv.org/html/2310.10322v1)

只取事实一致性检测 §§4–5、Tables 2–4，较早 Reversal Curse 检查训练反向读出，不是同一编辑评价数据。这里把正向成功、近邻保留及反向补问／是非判别分开。GPT-2 XL 的 ROME/BIRD 正向成功 98.74/98.70，反向判别 32.25/34.50，但反向补问 3.44/2.91，拒绝“反向普遍改善”。一对一及一对多的反向唯一性资格不同，指标也绑定提示与参照，不能视为新事实已经被无损写入。Ch5 继续要求分读出、干预和行为验收；不提供编辑配方。

### [ConsistNet v1](https://arxiv.org/html/2310.10343v1)

§§4–5、Fig. 2、Table 1。根据声明相机把各 latent 预测映到共同 3D 表示聚合，再沿视线分配给原去噪路径；只要求视图之间信息交换，不证明观测真值或显式深度。Google Scanned Objects 0°，PSNR 22.75 对 SyncDreamer 17.41；30° 时 23.67 对 23.81，表中 40s 与 2min 的整过程比较不使它比 Zero123 的独立生成 5s 更快，也不控制各路预算。要计体积采样、相机与遮挡误差及一致性／观测误差，回到独立视图与原观测。Ch24 已分相机条件、生成先验与真实几何，有限设备及物件不改变物理资格。

### [CLEVA v2](https://arxiv.org/pdf/2308.04813v2)

重要修订：对照 [v1](https://arxiv.org/pdf/2308.04813v1) 的翻译附录，v1 只说 BLEU，v2 在同双向翻译条目明确 WMT 来源和 SacreBLEU；v2 的数据来源还分别补了 PKU Paraphrase Bank 等。主体 23 个模型表、覆盖/污染总论与主要 UI 流程不重计。这个差额改变对评分协议可重建程度的判断，不证明 v2 重跑、分词／SacreBLEU 签名完整或历史排名变化。Ch66 将 evaluee、任务数据、metric、聚合与版本拆开已有承载；缺签名仍保原数据与配置分别验，不混两套时间口径。

### [Counterfactual Memorization v2](https://arxiv.org/pdf/2112.12938v2)

重要修订：[v1](https://arxiv.org/pdf/2112.12938v1) 已定义含／不含样本的反事实训练、重复文本与总分布；v2 §4.1 Fig. 2 增加 RealNews/C4 按来源域及样本量的 95 分位切片。较大域的分位更集中，小域离散更大，语言、表示和样本数共变，不能归因网站或推单条隐私结论。只采防御性语料去重和审计分母，不处理样本定位、原文复现或提取路径。Ch27 已区分重复是有效权重变化、罕见有效信息保留和同源划分，计入多模型比较和重新验证；该新曲线不规定删除某来源。

### [CoT Collection v2](https://arxiv.org/pdf/2305.14045v2)

重要修订：[v1](https://arxiv.org/pdf/2305.14045v1) 的主要零／少样本对照不重新评分。v2 §5.1–5.2 Figs. 3–4 在 Flan-T5 同训练配置、同 BBH CoT 读出的条件下，比较宽来源的 10K/100K/1.84M 及原九任务 180K；10K 宽来源高于九任务基线，并补域内读出。任务、教师生成监督质量和有效样本数同时变，不是固定总 tokens 的单轴因果，域内分数也不证明所有既能能力保持。Ch29 已将训练人口、监督支持、排程和回归分开；计教师、过滤、训练与独立终局成本，不采用“更多任务永远优先”的配方。

### [RaLLe v2](https://arxiv.org/pdf/2308.10633v2)

重要修订：[v1](https://arxiv.org/pdf/2308.10633v1) 与 v2 §4/Table 2 的实体链接列变化：开发集表下半部 **KILT-EM** 中，e5＋W-Vicuna-13B 的 AY2/WnWi/WnCw 从 39.5/32.3/32.2 改为 51.2/48.6/45.5；v2 同 retriever 的 Llama 行也与之相同。表上半部普通 EM 的 v2 第三列为 45.6，不是同一量尺。v2 表注明 KILT 前缀需 R-Prec=1，且这些任务是检索后 Identity，不经过 LLM；BM25 行仍另值。这个更正移除了对同一路实体链接生成器能力的读法，不说训练提升或全面重跑。检索、reader、打分和 provenance 分账，Ch76 的阶段合同已有，不加入旧表分数。

## 5. 缺口与下一步

本窗无未处理的可执行工作。Books 处置为已有覆盖或仅报告，无实际书稿改动。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。STORM、iRank、RankC、NASH 需冻结旧正文与同期公开权限／公告判首篇还是实质修订；已知早公开的 #8/#67/#229/#316/#385/#606/#614/#620 仅需冻结对应早稿核新增差额，不在本页冒充当窗首发。具体早版、受影响表和定点重开条件见[具名早稿](../_sources/daily-20231018/DISCOVERY.md#具名早稿与本窗差额)。机构历史目录及百度报告的受阻范围和定点重开条件见 §2。

## 6. 复核

复核者：主对话 `/root`（非本日作者 Carver）。

结论：通过

按[独立落稿复核](../_sources/daily-20231018/DISCOVERY.md#独立落稿复核)核 §2 窗口、范围与停止条件，全部 38 个入表家族的日期、必要证据和 Books 处置，以及具名的版本、纠错与反例信号；另按来源和理由抽取明确排除项。已修 Meta／Seed 访问记载、RaLLe 普通 EM 与 KILT-EM、Chameleon 的基线和 TRANSOM 端到端口径；NASH 保留原 arXiv 事件日期及证据但不作本窗正证。无实际书稿改动。§5 的外部保留不用于 Books、正面证据或无遗漏保证。

机器检查：`python3 scripts/validate_research.py --root . --report papers/2023/10/18/README.md` 通过；§3/§4 原始链接一对一共 38 项、其中 12 个重要修订，候选事件日期均为 2023-10-17。此项不替代独立判断。
