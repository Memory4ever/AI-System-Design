# Daily Research — 2023-08-22

**规范：** V3
**窗口：** 2023-08-21 ～ 2023-08-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:20:37+08:00

## 1. 结论

北京时间 08-21 的延期公告批通过定向 DOI 索引与确版原件恢复，29 个候选家族逐项处置。SONAR 只留 Meta 官方日标摘要线索，不列候选；WizardMath 不重计早期报告。两处 Books 改动获独立写后：视频评估区分证据总长与搜索跨度，生成与判别共训仍需分别核算上线成本。未恢复的原榜与机构档不计为零发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；08-21 无条目，最近邻为 08-16 收购公告与 08-22 微调 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[新闻切片](https://www.anthropic.com/news?subjects=alignment)及 [08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)；官方域 08-21 模型/对齐/系统定点检索没有同窗具名证据，Research CDX 空 | 已检查 | 限可恢复栏目与主题，空查询不代替全站档案 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；[Google at Interspeech 2023](https://research.google/blog/google-at-interspeech-2023/)落窗，TokenSplit、2-bit Conformer 和 10 项具名会议稿未发现当窗新增 | 已检查 | 限已读栏目和具名原件；不把博客当成 Google 全研究日档 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；SONAR 官方页进入首批局部校准，GraphAGILE 是既有 [2302.01769](https://arxiv.org/abs/2302.01769) 的目录事件 | 已检查 | SONAR 只有官网日标，PDF 当窗公开未证；见 §5 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-20T16%3A00%3A00Z&until=2023-08-21T16%3A00%3A00Z)；展示 10 项、窗内 7 项，均对照 patch/合入。04f896f 的作者公告确认发布 GPTQ Int4 制品；其它为静态摆放 helper、示例或排版 | 已检查 | 只按作者新闻确认日期，不由提交或 HF 当前模型页推算首公开时分 |
| SRC-DEEPSEEK | 组织 REST 403；[当前官网](https://www.deepseek.com/)与[公开仓页](https://github.com/deepseek-ai?tab=repositories)可读，日期/主题未见当日具名原件，官网同期 CDX 空 | 受阻 | 缺同期日档或同窗明确的正式制品 |
| SRC-MOONSHOT | [早期网站仓默认分支](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-20T16%3A00%3A00Z&until=2023-08-21T16%3A00%3A00Z)有效且空、无续页，平台博客当前档未覆盖本窗、早期站点同期 CDX 空 | 受阻 | Git 提交档不代替当期部署、博客或全机构档 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)可访问、同期 CDX 空；[ChatGLM2 主分支日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-20T16%3A00%3A00Z&until=2023-08-21T16%3A00%3A00Z)有效空、无续页 | 受阻 | 需同窗机构研究目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2023-08 节最邻 08-16 和 08-22；[默认分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-20T16%3A00%3A00Z&until=2023-08-21T16%3A00%3A00Z)有效空、无续页，技术博客 CDX 空 | 受阻 | 缺同期研究记录，平台日志/主线不代替研究档 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文技术入口](https://www.minimaxi.com/blog)限定 08-21 和模型/训练/推理查找，英文入口同期 CDX 空 | 受阻 | 缺同期博客切片及 2023 具名研究追溯 |
| SRC-ARXIV | 官方延期明确 08-20 美东 20:00（北京时间 08-21 08:00）公告。CS 同窗 CDX 没有直接捕获；DataCite 三组有界主题检索分别 45、25、7 条（各 1/1 页，跨组去重 71），继续以 arXiv v1/原件核归属 | 受阻 | 三组定向证据和具名边缘项已处置；不以 71 个登记身份代完整 New/Cross/Replacement |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-20T16%3A00%3A00Z&until=2023-08-21T16%3A00%3A00Z)；6 个显示项，窗内 3 个并已核确版。#2681 发布 08-21 08:51:10Z；#2686 有确版主线事件，同名 tag 404；#2663 发布 08-20 20:50:37Z 且有实质字节计量差异。GGUF 合入转北京时间为 08-22，不误归本窗 | 已检查 | #2663 的相邻源码只作订正校准，不对本窗叠加发布，不声称运行验证 |

[发现和本日恢复记录](../_sources/daily-20230822/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Graph of Thoughts v1](https://arxiv.org/abs/2308.09687v1) | 2023-08-21 | 由线、树扩展到可聚合和反馈的候选依赖图，改变推理状态与调度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79 候选算子、状态身份与选择器](../../../../books/part-07-agent/79-planning.md#候选算子状态身份与选择器) |
| [EgoSchema v1](https://arxiv.org/abs/2308.09126v1) | 2023-08-21 | 长视频不代表问题需要使用长时信息；用 temporal certificate sets 区分片长、充分证据总长和跨度，改变长视频评估；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 视频证据负担](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)分开证据总长、首末跨度与寻找位置的负担；已写后复核 |
| [An Empirical Study of Catastrophic Forgetting v1](https://arxiv.org/abs/2308.08747v1) | 2023-08-21 | 逐任务微调不能由新任务分数代理能力保留；对不同任务与模型的遗忘轨迹提供有限反证；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 区分暂态欠优化与持续遗忘](../../../../books/part-04-training-system/29-sft.md#早期回退还要区分暂态欠优化与持续遗忘) |
| [llama.cpp HellaSwag #2681 确版](https://github.com/ggml-org/llama.cpp/releases/tag/master-cb1c072) | 2023-08-21 | 重要修订：评估复用仍受执行 batch 预算，需要按块推进状态并恢复各位置 logits；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 把评估对象落到执行路径](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#完整对象怎样落到输入适配器与执行路径)；拆批须保评分合同 |
| [Qwen-7B-Chat-Int4 发布](https://github.com/QwenLM/Qwen/commit/04f896f7d4c332ac06a9f4197874ff2a74b28287) | 2023-08-21 | 重要修订：新增由 AutoGPTQ 加载的 GPTQ Int4 制品，低位宽是否提速取决于真实执行栈；不重复评分 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54 驻留不代搬运](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)及 [Ch49 制品与 Kernel Path](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path) |
| [llama.cpp Metal 同步 #2686](https://github.com/ggml-org/llama.cpp/pull/2686#event-10144007282) | 2023-08-21 | 后端算子变更需守住生产者与消费者的可见性契约；1 + 1 + 2 = 4（正确性修订深入） | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 容差、确定性与依赖隔离](../../../../books/part-05-inference-system/49-tensorrt-llm.md#容差逐位确定性与依赖隔离是三份合同)；仅静态防御性证据 |
| [llama.cpp type traits #2663 确版](https://github.com/ggml-org/llama.cpp/releases/tag/master-9e232f0) | 2023-08-21 | 集中块类型元数据时也改变了字节计量契约，不能用重构标签代理可观察行为；1 + 1 + 2 = 4（正确性修订深入） | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 布局消费与验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；不签运行安全 |
| [Beam Retrieval v1](https://arxiv.org/abs/2308.08973v1) | 2023-08-21 | 多跳检索按部分证据链搜而非逐段贪心，保留早期被误剪的备选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76 多跳依赖、剪枝与原文支持](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持) |
| [Semantic Consistency v1](https://arxiv.org/abs/2308.09138v1) | 2023-08-21 | 将开放式回答的语义一致性与质量指标分报，测出基于词面的代理失真；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 同题结构变换](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)；正确性和一致性分报 |
| [DENSE v1](https://arxiv.org/abs/2308.08780v1) | 2023-08-21 | 同一示例池分桶分别推断，在标签读出侧聚合，用重复推断换更短单路上下文及示例权重控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：较短单路上下文以重复模型调用为代价，固定示例量不等成本配平；无可直接改变 Ch74 的稳定结论 |
| [DiffDis v1](https://arxiv.org/abs/2308.09306v1) | 2023-08-21 | 共享部分生成主干，把判别重写为带图像条件的文本 embedding 去噪；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 理解和生成的消费责任](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#理解能力可以监督生成表示但不能兼任生成真值)补共训与线上判别分账；已写后复核 |
| [SimDA v1](https://arxiv.org/abs/2308.09710v1) | 2023-08-21 | 复用图像扩散主干，由时空适配器和局部跨帧读取承担视频差额；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 可编辑状态的时空范围](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可编辑状态从-token-槽扩展到时空区域)；各时空路径和净成片预算分别验 |
| [GraphReason v1](https://arxiv.org/abs/2308.09267v1) | 2023-08-21 | 用已有推理样本的跨解步骤关系做后验验证，不把操作调度图和验证输入混为一谈；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-REFLECTION` Ch80；同候选预算下 verifier 的局部增益不能覆盖生成或替代外部验收 |
| [Boosting Logical Reasoning via Graph of Thought v1](https://arxiv.org/abs/2308.08614v1) | 2023-08-21 | 另一作者组把复核后的中间结果晋升为后续搜索条件，而非保留已遍历路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79；对中间条件的任务内晋升，不建立独立事实或净预算优势 |
| [PMET v1](https://arxiv.org/abs/2308.08742v1) | 2023-08-21 | 保留 v1 的重要证据差额：目标激活优化和参数更新范围分离后，可靠性与非目标保持有不对称变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT` Ch29；局部编辑对照不支持通用知识定位或一次改写后不影响别的行为 |
| [ResQ v1](https://arxiv.org/abs/2308.09511v1) | 2023-08-21 | 视频感知的量化对象从绝对激活换为时序残差，依赖状态与关键帧更新合同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；保留固定点模拟及参考状态约束，不迁移到 LLM 权重格式 |
| [Tree-of-Mixed-Thought v1](https://arxiv.org/abs/2308.09658v1) | 2023-08-21 | 在搜索中切换逐步分支和多步提案，显式交换校验频率、步数和规划准确率；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79 规划预算](../../../../books/part-07-agent/79-planning.md#预算是规划状态不是事后统计)；减少规划步骤不等于等成本或质量不退 |
| [Q-GenX v1](https://arxiv.org/abs/2308.09187v1) | 2023-08-21 | 将无偏量化放进多工作节点 extra-gradient 的同步路径，需分验误差假设和训练完成时间；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36 通信压缩的关键路径](../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path)；压缩语义和实测更新分别验 |
| [SHARK v1](https://arxiv.org/abs/2308.09395v1) | 2023-08-21 | 推荐系统表级剪枝与字段内定点量化作用于两层不同成本，同模型既测质量也测在线负载；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-EMBEDDING` Ch12；推荐表的字段删改与表内数值压缩不能迁为 LLM 词表或吞吐承诺 |
| [LG-DVG v1](https://arxiv.org/abs/2308.09599v1) | 2023-08-21 | 把需要由语言定位的 box 当可多轮修正的状态，能分别控制步数、候选数量与定位精度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；框候选和迭代预算留作局部对照，不改变通用 grounding 决策 |
| [TCVE v1](https://arxiv.org/abs/2308.09091v1) | 2023-08-21 | 保留论文新增的消融证据：视频平滑可以保持，而目标编辑失败；实验分别检验时序支路与空间融合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；时序稳定与编辑保真分别测，窄消融不改设计默认 |
| [DALL-V v1](https://arxiv.org/abs/2308.09139v1) | 2023-08-21 | 不能访问源数据时，将域内伪标、源模型与图文先验合成老师再蒸馏，分离训练侧组合与部署侧单路；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；教师可见域、伪标污染与蒸馏消费者单列，不批准跨域有效性 |
| [C2F-DFT v1](https://arxiv.org/html/2308.08730v1) | 2023-08-21 | 从噪声回归转向约束实际去噪终点，分别比较等训练迭代数换目标、以及增加采样步数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已分训练目标、实际采样与质量验收；只保受限恢复对照。 |
| [Text-Only Training for Visual Storytelling v1](https://arxiv.org/pdf/2308.08881v1) | 2023-08-21 | 以冻结图文模型在线约束逐步生成，减少本任务的配对训练而增加候选打分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 的条件消费者仍按输出与部署费用验收；不把外部对齐写成免费。 |
| [NAPA-VQ v1](https://arxiv.org/html/2308.09297v1) | 2023-08-21 | 以邻域关系从旧类原型生成回放，不保存旧样本，仍要验旧类遗忘与新类准确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28 已分回放对象、表征与保留质量；小图像分类不足以泛化成 LLM 策略。 |
| [Le-RNR-Map v1](https://arxiv.org/pdf/2308.08854v1) | 2023-08-21 | 同一空间格分别保存渲染外观与语义查询读口，在动作前显示歧义目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-WORLD-MODELS` Ch25；预建地图的查询对照不保证导航 |
| [Self-Admitted Technical Debt v1](https://arxiv.org/pdf/2308.08943v1) | 2023-08-21 | 将开发者债务注释作为补丁生成的可用输入，对比缺失时的修复命中；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；与历史改动精确一致不等功能修复 |
| [MATLABER v1](https://arxiv.org/pdf/2308.09278v1) | 2023-08-21 | 用可解码的材质潜变量替代直接回归 BRDF 参数，再分验材质与文本对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；局部 3D 资产生成证据不签物理真值 |
| [O²-Recon v1](https://arxiv.org/pdf/2308.09591v1) | 2023-08-21 | 二维补全为不可见区域提供先验，与已观测深度的重建证据分别验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 原始测量与派生编辑](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#原始测量与派生编辑必须保留不同身份) |

## 4. 证据与知识整合

两处 Books 已写入并由非作者查看实文；其余仅记录报告内证据或已有覆盖。

### [Graph of Thoughts v1](https://arxiv.org/abs/2308.09687v1)

[v1 §3–4、§5.1、§7.1](https://arxiv.org/html/2308.09687v1#S7.SS1) 区分预设的操作图与运行中生成的候选状态图。排序有程序评分：检查相邻逆序和数字出现次数差，不是由同一个 LLM 自报质量。图允许拆分、合并并回访候选，代价是验证与预算需要显式调度。作者通常每方案试 100 输入、4k 上下文与相近 thought 数；文档合并另有 50 输入、16k 设置。GPT-3.5 排序对 ToT 的作者对照中，128 项的中位误差低约 62%、作者估算成本低逾 31%，但对简单 IO/CoT 的费用更高；相近 thought 数不等于同 token、调用或耗时，也不能隔离“图拓扑本身”的收益。[Ch79](../../../../books/part-07-agent/79-planning.md) 的“候选算子、状态身份与选择器”和“预算是规划状态，不是事后统计”已经覆盖把操作、候选和预算分别建模的原则。

### [EgoSchema v1](https://arxiv.org/abs/2308.09126v1)

[v1 §3.2、§4.1–4.2](https://arxiv.org/html/2308.09126v1#S3.SS2) 中，temporal certificate 是供人工回答的充分子片段集合，量的是保留片段总长，不是首末证据之间的跨度。标注协议对近邻子片段作合并，证据长度分析只取随机 100 段，不是 5,000 多道题的逐题 oracle。均匀采样会把漏看和推理失败混在一起，不能反推可用时间范围。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)写前独立通过，增段只把总长、搜索跨度、已给/待找分账，后两项是工程设计建议，不是 v1 已测结果。08-21 是可证的 arXiv 公告；08-17 作者 Git 树已有部分原图，不据此认定更早公开，也不主张本窗为全球首发。

### [An Empirical Study of Catastrophic Forgetting v1](https://arxiv.org/abs/2308.08747v1)

[v1 §3.2、§4–5](https://arxiv.org/html/2308.08747v1#S3.SS2) 使用固定五任务顺序 Simp、Emdg、InqQG、Exp、HGen，序列上限 512，文中使用三轮训练配置，但并非匹配 FLOPs 的对照。FG 聚合中间检查点相对微调前的下降，不是起终点差或百分比；表 4 BLOOMZ-7.1b 域内得分从 33.08 到 25.61，FG 另列 18.37。初始基线、模型家族和训练目标不同，这不能证明规模本身导致遗忘，也不能由所选模型推出普遍架构优劣。[Ch29](../../../../books/part-04-training-system/29-sft.md) 的“早期回退还要区分暂态欠优化与持续遗忘”已要求能力轨迹，不为该受控样本另增规则。

### [llama.cpp HellaSwag #2681 确版](https://github.com/ggml-org/llama.cpp/releases/tag/master-cb1c072)

Release 时间 08-21 08:51:10Z。[确版 diff](https://github.com/ggml-org/llama.cpp/commit/cb1c0727bd59803b439b6a3af121c99e6393ff3d) 按 `n_batch` 分段推进实际 token 数对应的位置，并在输出缓冲复用之前汇总位置 logits。它承接 #2677 的共同前缀复用，不改已有的首边界打分和候选长度归一化；执行拆批不等于 logits 总量消失。对照应同时核同一输入的逐位置 score 与最终排序；无运行记录，不能签数值等价或吞吐。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的输入、适配器与执行路径，以及 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的完整重算对照，已覆盖这一判断。

### [Qwen-7B-Chat-Int4 发布](https://github.com/QwenLM/Qwen/commit/04f896f7d4c332ac06a9f4197874ff2a74b28287)

该官方确版 README 的 News 具名写 2023.8.21 发布，指向相同 Int4 权重库。它替换以运行时 bitsandbytes 为主的比较，提供 AutoGPTQ 的预量化制品。确版同表给 BF16/Int4 在单 A100-SXM4-80G、PyTorch 2.0.1、CUDA 11.4 的长生成对照；四项质量指标都不完全相同，不能把作者的“无显著下降”当统计检验。性能表有 2048/8192 两列，但紧接说明只完整描述输入 1/生成 8192；因此仅用有明确条件的长生成点：当时表内 Int4 的生成速度更高（33.83 对 28.51 token/s），峰值显存更低（15.61 对 24.40 GB）。并发、SLO、端到端请求分布、重复分布与分项算子归因未披露。08-12 旧证据的 CUDA 版本、框架路径和 FlashAttention 对照不同，不能做跨表加速比，更不能声称位宽本身导致加速。

[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 的“装得下之后，还要检查搬得动”和 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 对量化制品格式与 kernel path 的区分已覆盖迁移判断。历史单点只留在日报。

原候选 [SONAR 官方技术页](https://ai.meta.com/research/publications/sonar-sentence-level-multimodal-and-language-agnostic-representations/)保留 **2023-08-21** 官方日标及摘要线索。技术报告当窗未证，不计候选、不写 Books。

Meta 页日标为 08-21，无公开时分及时区。页级摘要支持文本与语音用固定句级表示及共用文本 decoder；不支持把当前链接内的每项实验认作当窗公开。现链 PDF 文件元数据为 08-21 20:58:37Z（北京 08-22）；这是版本线索而非发布时间，不能证明早版存在或不存在。[后续 arXiv v1 §3.2、§5–6](https://arxiv.org/html/2308.11466v1#S3.SS2) 仅校准家族：语音学生拟合转写文本句向量，不以译文为训练目标；检索、翻译和逐词转写评价不等价。语音语种和测试结果不作为本日证据。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已区分声学、词面与语义三个对齐目标；时点证据不足，不用该 PDF 增补 Books。

### [llama.cpp Metal 同步 #2686](https://github.com/ggml-org/llama.cpp/pull/2686#event-10144007282)

主线合入 dadbed9 的工单事件为 08-21 10:59:29Z，猜测 tag 返回 404；此行只按公开主线合入。[确版 diff](https://github.com/ggml-org/llama.cpp/commit/dadbed99e65252d79f81101a392d0d6497b86caa) 在矩阵乘中调整同步的内存域和执行顺序。PR 的 M1 Max 本地反馈同时明说验证不充分且仍见问题，不视为成功回归。防御性范围仅为支持后端上的数值对照、依赖可见性与回退，不提供触发条件；无其它 kernel、所有 GPU 或吞吐保证。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的“容差、逐位确定性与依赖隔离是三份合同”覆盖责任边界。

### [llama.cpp type traits #2663 确版](https://github.com/ggml-org/llama.cpp/releases/tag/master-9e232f0)

发布页 `relative-time` 为 08-20 20:50:37Z（北京 08-21），不取后续验签日期。[确版 diff](https://github.com/ggml-org/llama.cpp/commit/9e232f0234073358e7031c1b8d7aa45020469a3b) 把类型名称、块大小、元素大小、量化标记收拢到 type traits，同时改了张量字节计量。确版 `ggml.c` 的最大张量字节数统计与清零都实际消费该值；[相邻主线](https://github.com/ggml-org/llama.cpp/blob/6381d4e110bd0ec02843a60bbeb8b6fc37a9ace9/ggml.c#L4084) 又将有效字节和对齐后字节分成两个接口，恢复分别计量。这只证明确版差异及调用职责，不提供触发条件、不签运行安全，也不把相邻发布合并计入本窗。Ch49 的量化格式与消费路径合同已覆盖防御性判断。

### [Beam Retrieval v1](https://arxiv.org/abs/2308.08973v1)

首跳对问题和单段评分，后续以已有证据链与备选段共同评分，保留多个部分假设；同一个 encoder 与首跳/后续两个 head 跨跳联合训练。§6 表 1 在 MuSiQue-Ans 约 10–20 个给定候选段上把 beam 从 1 加到 2，检索 F1 由 87.46 到 88.27，训练显存约为原来的 119%、速度约 58%；beam 4 质量并未继续上升。表 5 区分训练和推断宽度；Fig.3 是同 GPT-3.5 读全部候选或筛后的上下文，不是等上下文的拓扑对照。这里既不是开放语料首轮召回，也不能从联合训练版与其他模型比较推出 beam 单独收益。[Ch76](../../../../books/part-07-agent/76-rag.md) 已覆盖候选池上界、早剪风险与证据链成本。

### [Semantic Consistency v1](https://arxiv.org/abs/2308.09138v1)

分别改变问题表述和解码温度，再以语义等价、蕴涵或熵评价回答集合，不用词面一致代替事实分。TruthfulQA 中 3 位志愿者标注随机 100 个问题的回答对；图 4 只在所验 text-davinci-003 的上下文改写切片中报告与人评的相关性，不能外推到所有改写器或模型。表 2 的 A2C（从已生成答案里再选择）对不同指标/模型有升有降，并增加调用；不以 BLEURT 提升或更少样式变化批准事实可靠性。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已覆盖等义变体、judge 误差和稳定地答错这三个边界。

### [DENSE v1](https://arxiv.org/abs/2308.08780v1)

把同一组 6 或 10 个 demonstrations 按桶分给多路 GPT-J 6B 推断，再对标签概率加权聚合。§4.2 的 7 任务平均，6-shot 加权 max 比相似度排序的单路拼接高 1.2 分，但不加权 ensemble 不及该基线；固定示例总数没有固定 forward 次数，相同任务输入也会在每桶重复。只支持标签任务的小范围权衡，不泛化到生成或延迟。[Ch74](../../../../books/part-07-agent/74-prompt.md) 管示例的选择与独立预算；现有报告数字未给等成本净收益，暂不主张共享章节采用。

### [DiffDis v1](https://arxiv.org/abs/2308.09306v1)

判别分支以图像为条件对文本 embedding 去噪再匹配候选；文生图仍去噪图像 latent。两路复用部分训练主干和交互块，不共享同一标签目标或推理步数预算。附录表 15 的作者配置中，联合训练时长小于分别训练两条基线之和，但其 ImageNet 判别切片用时 252 s，作者 CLIP 基线是 148 s。表 11 已见不同预测目标的生成/判别指标次序翻转。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#理解能力可以监督生成表示但不能兼任生成真值)只补共训与消费者上线成本分账；非作者已复核实际段落无等质量或普遍节省主张。

### [SimDA v1](https://arxiv.org/abs/2308.09710v1)

空间适配器迁移图像先验到视频，时间适配与 latent shift 在不同位置改变跨帧信息流；§4.4 表 6 在 WebVid 验证切片逐项比较，四种组件去除都使该条件下的 FVD、CLIPSIM 变差。表 1 的 11.20 秒不计超分、补帧，不是 1024 输出的墙钟，也不能把对 CogVideo 的速度比视作逐组件因果或同规格端到端比较。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已有空时职责和帧级/序列级独立验收。

### [GraphReason v1](https://arxiv.org/abs/2308.09267v1)

§方法把多次生成中的相关中间步骤接成图，让受训练的 RGV 在既有候选内选解，既不改变生成端算子的拓扑，也不是无需训练 verifier。GSM8K 的 72.7% 是 greedy，不是对同一批候选的比较；相同多候选分母应比较 voting 的 85.4% 与 RGV 的 85.7%，不能把相对 greedy 的 13.0 个百分点归给图。局部消融只验算术题及一个 LLM 家族。Ch80 分验生成预算、候选选择及 verifier 附加成本。

### [Boosting Logical Reasoning via Graph of Thought v1](https://arxiv.org/abs/2308.08614v1)

§图更新把过 Checker 的中间结论加入 condition 集，后续尝试可重用条件但不必继续携带每条遍历路径；第一篇 GoT 的操作图与候选图不是该接口。§实验只给 24 点、高阶方程与数列递推的任务对照，Checker 质量和搜索次数会同时改变最终得分，不能由报告的准确率提升签独立事实验证或同预算收益。Ch79 待核承认中间结果时是否同时要求检查来源与失效条件。

### [PMET v1](https://arxiv.org/abs/2308.08742v1)

§3.3 在编辑目标优化时同时考虑 Attention 与 FFN 的子模块激活，主方案只用目标 FFN 激活反求 FFN 权重更新。[前窗作者仓](https://github.com/xpq-tech/PMET/tree/1656eceb1313bf9168403d1c1832a2b93f73e5a4) 已有两种激活的计算和权重写入实现，不能把本窗认作代码或机制首现。当前候选限 §4.3 的正文差额：在 GPT-J 6B／CounterFact 的受限消融中，放开 Attention 权重有有限泛化增益却损伤 specificity；不能由该测试反推出知识的唯一存放位置。Ch29 的参数侧更新是写前路由，Books 不改。

### [ResQ v1](https://arxiv.org/abs/2308.09511v1)

从关键帧保存的状态出发，以与绝对激活不同的尺度和更低位宽处理后续差量，动态档让差量较小时可用更少位，代价是参考状态、加回与刷新都进入运行契约。§5 把姿态、语义分割和视频目标分割在有限模型/配置上与逐帧量化比较；§8 的低位运行时间是面向固定点移动 NPU 的模拟，不是 GPU kernel 实测或通用提速。Ch49 预路由只接“量化对象及消费路径”，不把正文写成 LLM 权重格式。

### [Tree-of-Mixed-Thought v1](https://arxiv.org/abs/2308.09658v1)

ToT-OS 在部分深度尝试一次完成余下规划，再用 sanity check 筛选；ToT-Block 以数步为单位展开，改的是执行/校验粒度而不是底模型。§4.4 表 5 的较大 block 通常减少步骤却降低规划准确率，过早启用 one-stop 的误计划可过筛。受测 PTR／CLEVR 的离线工具环境不等真实交互，步数不等同累计 token 或端到端延迟。Ch79 待核快慢路径在同预算下是否还缺这条失败模式。

### [Q-GenX v1](https://arxiv.org/abs/2308.09187v1)

§3–4 把无偏压缩引入分布式 extra-gradient，压缩器和 VI 假设决定收敛/通信保证；§5 的实测是 ExtraAdam 接 `torch_cgx` 的近似实例，CIFAR-10/WGAN-GP，3 个 Ethernet 节点、有效 batch 1024、两边均 OpenMPI。Fig.1 的作者约 8% 快速结果有该栈和反传时长口径，不证明自适应量化公式逐项实装，更不等于 LLM 的端到端伸缩。Ch36 待核是否要补“通信统计与优化假设两份对照”。

### [SHARK v1](https://arxiv.org/abs/2308.09395v1)

§3 用一阶重要性信号在字段粒度删 embedding 表，在保留表内再做量化；字段是一个 lookup 及下游输入的契约，不等同 LLM token ID 或通用权重块。§4 在 Criteo/DLRM 和作者工业短视频排序上测试，线上作者报告联合配置节省约 70% 存储、QPS 约增 30%、平均观看时长未降；这没有给逐优化的线上因果归因或尾延迟证据。Ch12 只核字段身份与压缩分责是否可用，不能迁移数值到 LLM serving。

### [LG-DVG v1](https://arxiv.org/abs/2308.09599v1)

§3 在固定图像与文本条件下迭代精修 box 坐标，不是依据图像观感选样；§4.2 表 3 比采样步数和 IoU，表 4 另报候选框及推理代价。66.04 ms 仅是作者推理对照，不认定是单一模块或完整服务时延，且文本/图像 encoder 随对照变化。Ch23 只核候选身份、语义读口和精修代价，不把论文中的精度当通用 grounding 能力。

### [TCVE v1](https://arxiv.org/abs/2308.09091v1)

[早期仓库](https://github.com/mdswyz/TCVE/tree/869213ad063af479de45c95b70e1f83dee5271b3) 已有可读实现，本日只保留正文消融差额。表 2 分别移除时间 U-Net，或把时空连接 STU 替换为逐元素相加；图 7 有直接相加时画面仍平顺、指定编辑没实现的样本。这是同架构内分开验时序与编辑保真的证据，不证明该训练方案整体胜过所有免训方式。76 个视频的设定不等于任意视频或实时服务承诺，Ch24 写前不改。

### [DALL-V v1](https://arxiv.org/abs/2308.09139v1)

§4.3 的目标适配先以冻结 CLIP 伪标，随后把源 adapter、目标 adapter 和 CLIP 组合成教师供较小部署侧 adapter 蒸馏。源数据不可访问不等于没有源模型、类别表或图文预训练语料。表 4 是 Daily-DA 与 UCF-HMDB 的分项，Fig.5 的提示模板数本身改变结果；§限制明确 CLIP 训练人口不可审，也未证明其它域都增益。Ch23 写前候选只核“教师覆盖与部署消费者分别验收”，不以本日数据签迁移保证。

### [C2F-DFT v1](https://arxiv.org/html/2308.08730v1)

§3、Tables 4/7：先学习预测噪声，再把已有模型经有限步采样的恢复结果与原干净图比较，优化终点而不只是再次回归噪声。Rain100H 的 360k coarse 与 270k coarse + 90k fine 的 PSNR 为 30.97 与 31.62；同迭代不等每迭代耗时。4→10 步时 PSNR 30.93→30.00、LPIPS 0.1313→0.1231，评价方向反过来，时间也从 102 到 237 秒（作者表的恢复计时，不推单请求）。留已知退化和像素参照边界，不能泛化成所有去噪策略用更少步更好。

### [Text-Only Training for Visual Storytelling v1](https://arxiv.org/pdf/2308.08881v1)

§§4–5/Fig. 5/Table 4：故事模型可仅用文字训练，实际解码却对 top-`K` token 候选追加冻结 CLIP 的图文分数，并用顺序信息分配相册中全局与局部权重；CLIP 自身已有配对训练。加大 `K` 的实测耗时上升，大 `K` 的指标非单调，表 4 规划器的 METEOR 高于均值聚合（23.0 对 22.8），CIDEr 则略低（1.2 对 1.3）。不同域故事、有限人工排序和图文代理不证明忠实于所有画面，不能由省配对数据推上线总成本下降。

### [NAPA-VQ v1](https://arxiv.org/html/2308.09297v1)

§§3–4/Table 3：用量化原型邻域把旧类混淆与原型回放联系起来，保存原型和邻接，不保存旧输入，但也没有删除旧类表示或其维护成本。CIFAR-100 的 10 个增量任务，同基线骨干保持 NA-VQ，将 Gaussian 原型增强换成邻域增强，作者均准确率 65.44→69.04、均遗忘 16.20→9.65；不带原型增强时增加邻域项在 5 任务的准确率 49.83→49.31，部件并非所有分片增益。遗忘是历史峰值比最终的平均下降，不是准确率本身；不能推到语言知识、隐私或长期部署。

### [Le-RNR-Map v1](https://arxiv.org/pdf/2308.08854v1)

§3.2、§4.1–4.3/Table 1：物体文字通过 CLIP 特征检索空间格，另用原地图的辐射场表示渲染备选路径。Gibson tiny 预建地图的四场景平均定位成功率 0.66→0.72 是加场景特定负提示的对照，Markleeville 的距离反而从 1.38 m 到 1.50 m。地图缺面、镜面与错误语义嵌入能传播到候选；预览不证可达、避障或动态地图更新。Ch25 离线状态与实际观察分责不改。

### [Self-Admitted Technical Debt v1](https://arxiv.org/pdf/2308.08943v1)

§3–4 的 有债务注释参与微调的 M2CC 与无该输入微调的 M3CC-Ablation 对照中，首个候选与开发者改动精确匹配从 0.90% 到 2.30%，即使用注释的 M2 看前十候选也只有 8.10%。这是给定历史提交的匹配，不等实际编译、功能验收或技术债已消除；另一个不同模型回基线也不是注释消融。取注释、并行尝试与运行验证另计。

### [MATLABER v1](https://arxiv.org/pdf/2308.09278v1)

§3–4 将实测 BRDF 集合训练成可解码潜在材质空间，优化渲染时约束候选材质而非直接逐参数输出。人评表的解耦项相对 Fantasia3D 为 3.89 对 2.93，但文本对齐 3.81 低于 Magic3D 的 4.01，是不同对照。先验、光照、几何与渲染预算耦合；人评与重照演示不代实物材质、照明或自由视点真值。

### [O²-Recon v1](https://arxiv.org/pdf/2308.09591v1)

§3 与表 2 的补全分支把由人工辅助掩码约束的 2D 生成结果交给隐式表面优化，不能把生成的背面标成新测量。其消融里 Scan2CAD 对照的 F-score 为 0.502→0.568，同次 ScanNet 已观测对照 0.718→0.715；两个评估目标不合并。近似 CAD 的匹配不证明未见面的真实形状，须另计掩码、生成、逐资产拟合和重验；观察不足时保未知。

## 5. 缺口与下一步

- **已补证：** §4 落首批七项、#2663、第二批五项以及 GraphReason、同名 Graph of Thought、PMET、ResQ、Tree-of-Mixed-Thought 的确版对照；Books 均为写前判断，不作最终决定。[TokenSplit 出版稿](https://www.isca-archive.org/interspeech_2023/erdogan23_interspeech.html) 与另 10 项会议稿的出版社日期均为 08-20（日标），后两项通过重试闭合，不把超时报成外部缺档；2-bit Conformer 的 5 月预印本亦不重计。Qwen [8310e25](https://github.com/QwenLM/Qwen/commit/8310e255131635475d8c591e4bfa2071a29b296f) 做静态摆放，不是新增 TP kernel；其它为文档或评论示例。PEvoLM 暂缓领域，GraphAGILE 为旧 GNN FPGA 论文的目录事件。
- **已排重复公开：** [WizardMath 的 08-18 作者仓 PDF](https://raw.githubusercontent.com/nlpxucan/WizardLM/88206ef13a29632cde2b5f1b3fb0f1f7d88d6f30/WizardMath/WizardMath_Paper.pdf) 与本窗 [arXiv v1](https://arxiv.org/pdf/2308.09583v1) 的 28 页提取文本仅差 arXiv 标识行，较早 08-17 原件也已含三个训练阶段与主要表。本窗不把重登记记为新奖励方法或新实验，不引入后来 Mistral 版结果。
- **局部筛选差额：** TCVE 只按正文消融保留，DALL-V 按源模型与目标伪标分责保留。Chat-3D 的三阶段和对象关系已在早期代码中，v1 的 30 场景由 GPT-4 对文本化输入与输出合成打分，没有独立对象定位核验；保留排除供复核，不重记机制。Uni-NLX 统一文本格式且自报问答重述的捷径，具名作为排除样本留下该反证；没有独立受控忠实度结论，不许把少加载整模型与忠实度混写。
- **本窗终态保留项：** 原 CS 榜与五个定点类别的同期 CDX 未恢复 New/Cross/Replacement，只有带日期的官方原榜、邮件或具名替换通知才定点重开。SONAR 的后发正文不回填，只在有同期带时区快照或当窗版本时重开 PDF。DeepSeek、Moonshot、智谱、ERNIE、MiniMax、Seed 只凭同期具名原件或快照重开 §2 所列源。上述缺件不用于正面证据、不进入 Books、不支持无遗漏断言；混元继续暂停。

## 6. 复核

复核者：Codex（原稿九项与两处书稿承载差额），Plato（原稿其余十四项与来源），Euler（追加三项及两处 Books 实文），Leibniz（边缘七项、其中四项实文）；分别回避自己执笔的证据。

结论：通过

独立局部回执（本对话复核 Euler 旧稿，不是整日签收）：GoT、Catastrophic Forgetting、Beam Retrieval、Semantic Consistency、DENSE 的标准证据，以及 Qwen Int4、llama.cpp #2681/#2686/#2663 的确版与 Books 决定通过本轮复核，共 9 条。全部 18 个 arXiv v1 的投稿与 arXiv DataCite 登记窗口已独立逐一复算；不把该结论外推给尚未复核的机制、对照或来源全集。

Plato 核其余原稿证据、具体 Books 落位和有争议信号的排除样本；EgoSchema 只计可证的 arXiv 公开，SONAR 只签官方页摘要。Euler 对 C2F-DFT 分开等训练迭代数和采样步数，复查 Ch66 与 Ch24 实际改段。Leibniz 核地图查询、技债、材质、遮挡重建四项确版，已将技债口径修回不同微调配置；另外三项分别按会议早稿、效率证据未隔离和出版社早日处置。排除抽核还涵盖 WizardMath、会议日期、Chat-3D、Uni-NLX 与项目维护补丁；不对宽登记或缺失档案宣称逐条覆盖。V3 结构校验通过。
