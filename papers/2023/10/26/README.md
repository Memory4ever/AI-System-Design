# Daily Research — 2023-10-26

**规范：** V3
**窗口：** 2023-10-25 ～ 2023-10-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T20:17:43+08:00

## 1. 结论

26 个材料家族已独立验收：15 个首次论文公告或可证首发事件、11 个重要修订或相对旧公开产物新增的论文证据。LaVIN 的零样本结果不替不同消费者验收；SyncFusion 用时点和内容两个条件，完整链仍受时点生产者限制。CoAnnotating 的固定标注配比不能推出人力节省，MindLLM 的等样本数扫点不认证单调损失阈值。Function Vectors 只保留早稿差额待证；MetaTool v3 只补链接，实质数据集已在窗外公开。无需改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 当窗仅 [联署公告](https://openai.com/index/frontier-model-forum-updates/) 07:00Z；[10-23 Research](https://web.archive.org/web/20231023110608id_/https://openai.com/research) / [10-25 16:49:58Z Research](https://web.archive.org/web/20231025164958id_/https://openai.com/research) 夹窗目录的可见研究链接集合相同 | 已检查 | 仅覆盖这两个目录的实际可见项和 RSS，不否定临时或未存档叶；联署非技术 |
| SRC-ANTHROPIC | [10-23 Research 原件](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)、联署公告、Sycophancy 具名 v1/v2 | 受阻 | 尚缺窗口的同期 Research 目录或另有公开日期/内容可核的官方技术叶；邻档非覆盖 |
| SRC-GOOGLE-AI | [Google Research 10 月原档](https://research.google/blog/2023/10/)实际命中两件，只有 EdiT5 部署披露入选；DeepMind 相邻发布和两研究出版目录的 CDX 见来源账 | 受阻 | 保留实查 Blog；需 Google Pubs/DeepMind Publications 当窗目录、或具名同期原件以补论文口 |
| SRC-META-AI | [02:10:36Z](https://web.archive.org/web/20231025021036id_/https://research.facebook.com/) 与 [06:51:42Z](https://web.archive.org/web/20231025065142id_/https://research.facebook.com/) 两旧域同期原页实读，精选列表相同 | 受阻 | 精选不是发布日志；需要 All Publications 当窗原件或具名叶 |
| SRC-QWEN | 主仓固定父子 patch、同窗公开 PushEvent；Qwen-VL Git 切片及五个指定 HF 模型历史同窗零 | 受阻 | 只有所列仓/模型有边界证据；项目入口 exact CDX 空，需当日官网/未覆盖具名发布件 |
| SRC-DEEPSEEK | 主页 exact CDX 空；官方 [DeepSeek-Coder main 切片](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-24&until=2023-10-26)空 | 受阻 | 需同期官网或具名官方材料；单支零提交不能证明全机构零发布 |
| SRC-MOONSHOT | Kimi Blog exact CDX 空；[Moonshot 项目页仓 main 切片](https://github.com/MoonshotAI/MoonshotAI.github.io/commits/main/?since=2023-10-24&until=2023-10-26)空 | 受阻 | 需同期官网可读原件或精确日期的公开技术叶 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停、未访问 | 受阻 | 仅经用户恢复才重开，不计零 |
| SRC-ZAI | Research exact CDX 空；[ChatGLM2-6B main 切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-10-24&until=2023-10-26)空 | 受阻 | 需同期旧官网或具名官方技术事件 |
| SRC-BYTEDANCE-SEED | [官方 2023 年论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) US locale，11 项，无下页，回填 `PublishDate` 当日零 | 受阻 | 现代回填不能代表同期完整发布；需旧目录或具名同期技术原件 |
| SRC-BAIDU-ERNIE | 技术 Blog exact CDX 空；[ERNIE release/v1.5 切片](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-24&until=2023-10-26)空 | 受阻 | 需旧目录或具名同期正式发布，分支历史不能代替机构研究 |
| SRC-XIAOMI-MIMO | [集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)正式 MiMo 首款归 2025 年 4 月 | 不适用 | 仅限正式 MiMo，不外推其他小米研究 |
| SRC-MINIMAX | Blog exact CDX 空；[MiniMax-01 main 切片](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-10-24&until=2023-10-26)空 | 受阻 | 当前仓非旧公司目录，需同期可读官方或具名原件 |
| SRC-ARXIV | [Wed25 三段同期原件](https://web.archive.org/web/20231025153351id_/https://arxiv.org/list/cs/new)，New/Cross/Replacement 364/51/260；主题语义筛选、[具名增量及公开事件](../_sources/daily-20231026/DISCOVERY.md#增量作者收口)见来源账 | 已检查 | 原榜 675 个唯一 ID，不是 675 篇全文；四个可证早公开家族的匿名稿差额按 §5 隔离 |
| SRC-OPENREVIEW | 按需定点：[Function Vectors](https://openreview.net/forum?id=AwyxtyMwaG)、[CRaSh](https://openreview.net/forum?id=PXkS70nuNp)、[Factual Recall](https://openreview.net/forum?id=OUiW2DzpzT)等按同题身份及 `odate`/`pdate` 核验 | 受阻 | Function Vectors 当批旧正文未恢复；后来 EMNLP/AAAI/ICLR 不回填本窗 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CRaSh v1](https://arxiv.org/html/2310.15477v1) | 2023-10-25 | 以层表示相似性选代理层并共享冻结块，在原模型上评价回插适配器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：补的是替身选择案例，不改 Ch30 回插验收条件 |
| [Characterizing Mechanisms for Factual Recall v1](https://arxiv.org/html/2310.15910v1) | 2023-10-25 | 对预训关联与上下文提供答案的竞争，比较局部归因和因果干预，实测迁移失败；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#模型状态里有知识不等于当前路径会正确取用)分开存储、取用和正确性 |
| [TRAMS v1](https://arxiv.org/pdf/2310.15494v1) | 2023-10-25 | 相同模型和读入宽度用更大状态池换候选，显式测出质量、驻留、选择开销反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)将逻辑池、可读子集和实际执行分账 |
| [EpiK-Eval v1](https://arxiv.org/pdf/2310.15372v1) | 2023-10-25 | 分段与完整故事训练后，单独测全文召回和给定正确召回的推理；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)按条件人口分级验收，不混作自然轨迹总分 |
| [E-Sparse v1](https://arxiv.org/pdf/2310.15929v1) | 2023-10-25 | 用输入分布和受约束通道重排改变剪枝决策，分别评价质量、稀疏布局和 GEMM；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch49 边界已在，保留此版有限取舍及表内纠错，不推默认实现 |
| [Irreducible Curriculum v1](https://arxiv.org/html/2310.15389v1) | 2023-10-25 | 用离线代理损失变化对样本排课，固定域占比后检验排名和日程敏感性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从可验证样本到课程与覆盖)的难度代理、覆盖和最终能力分验 |
| [Mixture of Tokens v1](https://arxiv.org/html/2310.15961v1) | 2023-10-25 | 在专家计算前沿样本轴聚合，再还原每个位置的输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21 维持普通 per-token 接口；此稿无可单独验收的独立推理质量与成本 |
| [Visual Cropping v1](https://arxiv.org/html/2310.16033v1) | 2023-10-25 | 提问条件下保留全图再聚合区域证据，区分人工框对照与可运行选择器；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部目标与语言内部的视觉保持)的局部视觉证据与 Ch66 的信息权限分开 |
| [TCRA-LLM v1](https://arxiv.org/pdf/2310.15556v1) | 2023-10-25 | 对受限 RAG 人口区分领域适配摘要与跨度可调语义压缩，明确其代价不只 LLM token；2 + 2 + 1 = 5 | 标准完成 | 仅报告：有限单域总费用模型，不扩展成 Ch76 的证据压缩保证 |
| [Woodpecker v1](https://arxiv.org/html/2310.16045v1) | 2023-10-25 | 重要修订：相对[窗前公开仓版本](https://github.com/BradyFU/Woodpecker/tree/7bb5d5fab3a0915bc3f5eb236ddad9fc7ef1ccfe)只收 Fig.5–6 的分模块和误纠对照，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)分开视觉证据、阶段产物与归因 |
| [Qwen 微调加载默认值](https://github.com/QwenLM/Qwen/commit/daf00604d95f9d49d720a5e13e4909f887a46b9d.patch) | 2023-10-25 | 重要修订：相对[同家族既有审阅](../20/README.md)补验固定父子版和公开 PushEvent；普通加载路径不再请求自动放置，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确)的加载成功、位置与完整运行分开 |
| [Google Search EdiT5 部署披露](https://research.google/blog/grammar-checking-at-google-search-scale/) | 2023-10-25 | 重要修订：相对 [2022 EdiT5](https://aclanthology.org/2022.findings-emnlp.156/)新增具体训练数据与产品放行接口，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)分验生成结果与放行口，没有此 gate 的独立量化收益 |
| [DSIR v2](https://arxiv.org/pdf/2302.03169v2) | 2023-10-25 | 重要修订：[v1](https://arxiv.org/pdf/2302.03169v1)没有 v2 App.B 的神经表征/重要性权重反侧；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)要求验选择器、实际子集与完整预算 |
| [Just Ask for Calibration v2](https://arxiv.org/pdf/2305.14975v2) | 2023-10-25 | 重要修订：[v1](https://arxiv.org/pdf/2305.14975v1)无 Claude 1/2、Llama2 跨模型对照及其跨指标反侧；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)把区分、校准和阈值风险分开 |
| [MM-Vet v3](https://arxiv.org/pdf/2308.02490v3) | 2023-10-25 | 重要修订：[v2](https://arxiv.org/pdf/2308.02490v2)没有 GPT-4V 直接被测和分项结果；不重复评分 | 深入完成 | 仅报告：同榜模型表现更新，未新增判分器对 GPT-4V 响应的独立人验 |
| [Batch Prompting v2](https://arxiv.org/pdf/2301.08721v2) | 2023-10-25 | 重要修订：[v1](https://arxiv.org/pdf/2301.08721v1)无同表 GPT-4 结果，破除组内节省可保证不退的解读；不重复评分 | 深入完成 | 仅报告：提示内打包不等调度器独立组批，未给本次新增模型的线上总成本 |
| [GQA v2](https://arxiv.org/pdf/2305.13245v2) | 2023-10-25 | 重要修订：对 [v1](https://arxiv.org/pdf/2305.13245v1) 增补约 600 TPUv3 chip-days 的迁移预算、源架构限制和 Table 1 差额，不重复评分 | 深入完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现)已分开架构、uptraining 与运行时等价 |
| [Cheap and Quick / LaVIN v3](https://arxiv.org/pdf/2305.15023v3) | 2023-10-25 | 重要修订：比 [v2](https://arxiv.org/pdf/2305.15023v2) 新增 COCO 的额外预训练对照与语言、视觉各自的零样本反侧；旧 MMA 不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#评分函数与层内适配的保留条件)已要求层内适配后分别回归新旧消费者，不从更新参数量批准质量或总成本 |
| [SyncFusion v1](https://arxiv.org/html/2310.15247v1) | 2023-10-25 | 把视频事件时点与声音内容作为两个条件，分别量合成器与完整链路的同步反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#条件载体统一后角色和坐标仍须保留)已分条件角色、坐标和消费者；不以这组 Foley 指标添加默认生成规程 |
| [RetriKT v1](https://arxiv.org/pdf/2310.15594v1) | 2023-10-25 | 对比把教师合成样本蒸馏进小模型和保在外部检索索引；压参数不等压总状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低资源分类的索引路线不证开放问答真实证据或端到端压缩，Ch76 已把取数成本与证据资格分开 |
| [CoAnnotating v1](https://arxiv.org/html/2310.15638v1) | 2023-10-25 | 同机器标注占比比较不同分配器，独立看下游而不以标注者自报置信当正确；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#标签的真值分歧与裁决不能合并)已分派单代理、裁决真值和下游验收 |
| [TRAN v1](https://arxiv.org/html/2310.15746v1) | 2023-10-25 | 用已揭示错误的标签写可复用规则，保留更新前后的消费区别；横跨题目的收益并非每项都胜；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch80](../../../../books/part-07-agent/80-reflection.md#经验写得更好是否真的被执行)已有区分经验写入与真实采用，不以同题过关批准自动长期更新 |
| [Flipped-VQA v1 论文对照](https://arxiv.org/html/2310.15747v1) | 2023-10-25 | 重要修订：相对 [10-19 图示产物](https://github.com/mlvlab/Flipped-VQA/blob/7bbb1135ff0bd10f0de06a733f4829ae2f034a48/asset/main.png)只收目标消融、同累计步数和语言先验分层对照，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)已分目标监督、语言捷径与实际视觉消费 |
| [MindLLM v1](https://arxiv.org/html/2310.15777v1) | 2023-10-25 | 固定每簇样本量扫预训练模型的指令交叉熵，找到非单调且随基座/任务变化的下游反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)已分代理、实际子集和完整训练/回归预算 |
| [FOWM v1 论文对照](https://arxiv.org/html/2310.16029v1) | 2023-10-25 | 重要修订：相对 [早期项目表图](https://raw.githubusercontent.com/owmcorl/owmcorl.github.io/bcf1e52909b9cee50ddcb139bb99d440b80c7cc2/images/results.png)只收新增 Kitchen 实机的线上适配和任务变化对照，不重复评分 | 深入完成 | 仅报告：[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么)已分支持域和闭环结果，小样本不授权更宽规划或物理安全 |
| [WebWISE v1](https://arxiv.org/html/2310.16042v1) | 2023-10-25 | 在良性 MiniWoB++ 模拟环境对照输入视图、反馈与示例预算，收益依任务组合变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#computer-use-action-与完成判断应优先读取程序真实状态)已明确受约束视图和真实结果验收的分责，不扩展为开放站点执行方案 |

## 4. 证据与知识整合

### [CRaSh v1](https://arxiv.org/html/2310.15477v1)

exact-v1 §3.1–3.2、§4 Tables 1–3/Fig.5、§5。Offsite-Tuning 仍在训练端调整少量首尾 adapter；CKA 用支持集聚集相似层、删除冗余中部层，再重复使用冻结块恢复代理执行深度。免的是构建代理时的额外蒸馏，不是 adapter 训练，也不是回插时免原模型；权重共享不等于节省重复前向。Table 1 OPT-1.3B 的 OpenBookQA，uniform/蒸馏/CRaSh 回插分别为 26.4%/29.0%/30.2%，完整微调 31.4%；同表 ARC-C 的 CRaSh 24.8% 低于完整微调 27.7% 和蒸馏回插 27.8%。不抄 OpenBookQA 旁注 `+4.8`（与本行对照差不一致）。Table 3 换聚类支持人口改变回插表现；§5 有限 loss 插值不是一般代理等价证明。全成本须纳入聚类、代理训练及原模型验证，等成本收益和隐私保证均未披露。实际 [Ch30](../../../../books/part-04-training-system/30-lora.md#冻结与隔离参数之后仍须验收旧消费者) L1260 的 GradOT 段已经区分代理训练与完整骨干回插，并要求付全费用及重验；这里的层聚类而非 rank/channel 截断不改变交接，保留一条受限替身构造案例，不改书。

### [Characterizing Mechanisms for Factual Recall v1](https://arxiv.org/html/2310.15910v1)

exact-v1 §3、§6.1–6.5 Figs.4–7、App.E/F。先固定国家—首都的参数关联与冲突上下文，区分相对 logit 归因与实际生成响应。作者以 62,992 个提示分析频率关系，干预选择另有小组调参，不把两者混成干预分母。其 Pythia 受测最佳世界首都段，88% 采纳上下文城市、4% 保留参数城市；上下文可能是错的，不能当准确率。迁到所选 COUNTERFACT 改写时，同样的干预使两类有效答案都可下降、无效输出变多；不报跨节不一致的头号，不提供操作方案。未证唯一知识位置、开放域可迁移或事实权威。实际 owner [Ch5 存储、取用与正确性](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#模型状态里有知识不等于当前路径会正确取用)已承载这三个量的分离；事实与来源需外部验证，不交给头部信号作放行。

### [TRAMS v1](https://arxiv.org/pdf/2310.15494v1)

exact-v1 §2、§3.2–3.3 Table 1、§4 Figs.4–6/Table 2。以重参数化 key 的廉价投影分数提名历史，非逐 query 的精确注意力排序。相同 Transformer-XL 权重、目标段 64、读入历史 200；TRAMS 可从存 600 的池中取。WikiText-103 24.17→23.98 PPL，enwik8 1.215→1.198 bits/character（以 §3.3 单位为准，不沿用 Table 1 的通用列头）。WikiText-103 峰值显存 3529→3719 MB，整轮 33.27→49.55 秒；作者只在该协议付费，未签在线尾延迟或并发。扩大池可反退，排序和选择不能免。现有 [Ch22 的计算、状态、读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已明确候选 recall、总体结果和验证成本，旧的局部历史仍合理。

### [EpiK-Eval v1](https://arxiv.org/pdf/2310.15372v1)

exact-v1 §§3–4.2/Tables 1–2/Figs.2–4。把同故事训练成整段或独立句段，再令 T5/Flan-T5/OPT 回忆同题相关故事并作答；18 种模板各 100 故事，另制 1,800 训练问答，样本/epoch 为 3,600 对 8,600，样本粒度与训练分布同时改变。Fig.3 左图完整召回退步；中图只在正确召回者中评价推理，右图还筛对推理，分母不同且段版剩余更小，不能说拆段提高了整体推理或证明人类式知识状态不存在。训练/数据制备、checkpoint 选择和人工语义核验均计费，exact match 区分不了全部等价表达。现有 Ch5 分开存储和取用，[Ch66 的阶段对照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)明确条件结果不自动拼成因果分解；本条给诊断实例，不替代独立可重放事实证据或改书。

### [E-Sparse v1](https://arxiv.org/pdf/2310.15929v1)

exact-v1 §3、§5 Tables 1/3–6。用校准分布的 entropy 加输入范数/权重判别保留项；在通道块内改变哪些项目竞争同组，生成 N:M 规则产物，未更新剩余权重不等于无需校准、重排及匹配下游布局。Table 4 有范数、熵、重排不同组合；Table 1 同 LLaMA-7B 2:4、WikiText2，E-Sparse 10.56、Wanda 11.53、SparseGPT 11.00、dense 5.68 PPL；表内分别只差 0.97 和 0.44，不能引标题与 §5.2 的差值。Table 5 为 A100 40GB、FP16 的选定 GEMM 形状对照，Table 6 权重表示量不等 KV/峰值，未测同质量端到端或生产路径。对照 [Ch49 两种稀疏的布局与 kernel 合同](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel)：不因本质量点或微基准更换既有稀疏回退，未证 TensorRT-LLM 内置。

### [Irreducible Curriculum v1](https://arxiv.org/html/2310.15389v1)

exact-v1 §3–5/Table 1；用 82M 代理前期与后期（后者平均三个 checkpoint）损失的差，在固定数据域比例时分别给域内样本排序，渐次开放，训练被评价的 124M 模型。随机排序 MMLU 22.9/log-PPL 3.810，25%/5000 方案 26.9/3.802，同方向 25%/10000 只到 23.5/3.840，且部分逆序方案不比正序更差。不要把更高 MMLU 当处处更低语言建模损失，更不要把域内结果移植成全局域分配。需要支付代理训练、逐样本评分/排序和完整目标训练；未配平全管线预算。实际 [Ch27 课程与覆盖](../../../../books/part-04-training-system/27-data.md#从可验证样本到课程与覆盖)已经把代理难度、采样/覆盖及目标回归分开，不增加固定日程建议。

### [Mixture of Tokens v1](https://arxiv.org/html/2310.15961v1)

exact-v1 §3.1–3.4、§4.1–4.2、§5：按同一序列位置聚合不同样本后送专家，再将专家结果分配回每个样本；与 [Ch21 的单序列压缩再展开](../../../../books/part-02-model/21-moe.md#conditional-compute-之前也可以先压缩-sequence)分界在混合轴。四层宽 256、C4、上下文 256、batch 256/group 32 的作者设定，FF 参数约为 dense 32 倍；其到达普通 Transformer 最终训练损失用约 24% 步数、33% 实测时间。不同参数容量和学习率，不是等参数或开放任务质量；关闭混合是接口选择而非输出/质量等价证明。端到端还要计聚合、分配、布局及独立推理回归，不报告线上加速，不研究对其他样本的异常影响路径。仅留训练分支；独立运行时仍以常规逐样本执行作基线。

### [Visual Cropping v1](https://arxiv.org/html/2310.16033v1)

exact-v1 §§3–5/Tables 1–3。保留全图分支，另外以区域/问题筛选候选，结合（而非无条件替换）图文模型的预测。Table 1 人框为另一个有标注的任务子集，不能当自动提议能达到的效果。Table 2 同 BLIP2 OPT-2.3B 的 CLIP-CROP，TextVQA 23.93→26.35，但 VQAv2 51.22→49.67；换模型与提议器不能混作同一因果比较。Table 3 耗时只含裁剪方法对照，不是完整请求时延。应保全图对照、区域遗漏、错选与第二路推理费用；[Ch23 局部目标与视觉保持](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部目标与语言内部的视觉保持)承载视觉粒度，[Ch66 的阶段干预](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)分人工信息与运行可得条件，既有覆盖，不把 oracle 当可部署方案。

### [TCRA-LLM v1](https://arxiv.org/pdf/2310.15556v1)

exact-v1 §§4.2、5.1–5.4/Figs.5–6。对取回的文本用按目标长度构造伪摘要再适配 mT5，另比较可调的语义单位删减。1000 道受限领域四选一，GPT-3.5-turbo 无检索 51%、有检索无压缩 90.2%；作者对比未适配摘要 60% 与适配点 90.6%，但不同长度（未适配平均 15 个词，适配各点报告 21/46/88），不能归因于适配且不受长度影响，也不能把检索收益算到压缩上。0.383s 是 4090 的摘要端平均耗时，云费用表把它代入异型 A10G、利用率、输入 512/输出 64 和当时价格假设，不是线上测价/时延，更不是领域事实或用药/营养结论。与 [Ch76 证据取得、成本与充足性](../../../../books/part-07-agent/76-rag.md#evidence-access-rightcost-与-sufficiency-是联合检索状态)相照，只有保留原检索片段并独立验信息损失，才可决定是否用压缩；此次仅报告。

### [Woodpecker v1](https://arxiv.org/html/2310.16045v1)

exact-v1 §4.3/Figs.5–6 相对已公开的仓产物新增检测器和 VQA 分模块报告：同一恒回答 Yes 的 MME 简化基线，检测器主要支撑存在/数量，VQA 更多支撑颜色；全流程的保留正确加修正 79.2%、漏纠 14.6%、误纠 6.2% 均以所有问题为分母，不是相对于错误/正确子集的条件概率，不识别真实模型唯一根因。旧仓已公开的 Table 1 对应图中，POPE random 的 LLaVA accuracy 86.00→87.67%，但 recall 84.00→78.67%；这只是核对旧事实，不重计。开放描述 Table 3 只有 10 个描述式查询，GPT-4V 视觉裁判非独立人验。额外检测、问答、模型调用与核验仍有成本，无整链 SLO；[Ch66 阶段协议](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)已覆盖需按实际信息可得性分验与错误不明时保留原输出，不因裁判同意写入真值。

### [Qwen 微调加载默认值](https://github.com/QwenLM/Qwen/commit/daf00604d95f9d49d720a5e13e4909f887a46b9d.patch)

看 [父子补丁](https://github.com/QwenLM/Qwen/commit/daf00604d95f9d49d720a5e13e4909f887a46b9d.patch)及两份固定 `finetune.py`。普通分支 `device_map="auto"` 改为 `None`；原有 QLoRA 特例未改，不能说所有路径均移除自动映射。父子已有完整 `low_cpu_mem_usage` 三元式，均通过 CPython AST；这笔变更不是当次修复旧语法。真实公开事件见来源账，未运行训练，不签部署/正确放置、多卡支持、OOM 或内存改善。和 [Ch35 可加载不等于可恢复](../../../../books/part-04-training-system/35-checkpoint.md#load-成功不等于-restore-正确)的证据边界一致，版本记录留日报。

### [Google Search EdiT5 部署披露](https://research.google/blog/grammar-checking-at-google-search-scale/)

[10-25 首方原文](https://research.google/blog/grammar-checking-at-google-search-scale/) “Improved training data” / “Putting it all together” 两节：教师先生成去噪伪目标、自训练，再用第二遍改写补部分未修错误；线上先出改写候选、另用语法分类器决定是否展示。记录的是技术披露，不是产品上线（[外部 8 月已见界面](https://9to5google.com/2023/08/06/google-search-grammar-check/)）。架构与 BEA EdiT5-large 391M、4.1ms 均值均见 [2022 原论文 Table 4](https://aclanthology.org/2022.findings-emnlp.156.pdf)，对照 T5-base 248M 不是同参，不能从两套统计（公开基准均值与分位数）推出线上 p99。产品文章没拆教师和 gate 的贡献，也没给语义保真、放行阈值的分层准确率或在线净成本；若阈值/语义不合，可不展示自动改写。实际 [Ch66 的分数、校准与放行阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已有此决策分工，不宜补未经校准的 gate 收益。

### [DSIR v2](https://arxiv.org/pdf/2302.03169v2)

v1 §7/Table 4 已有普通 DSIR 的 GLUE 82.30，不把它计成 v2 增益。v2 §7/Table 3、App.B/Table 4 新增用 held-out 神经特征和判别式估权的组合：Wiki+Books 目标、The Pile、BERT 式预训、五组微调种子，同表 neural-feature 81.40、高于 random 80.25 而低于 hashed n-gram 82.30；注意更换表征连估权方式都变了，不是纯表征归因。GLUE dev 不认证通用模型收益或净成本；全池提取/估权、实选子集与下游仍需同预算。与 [Ch27 实际 selection recipe](../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)已有同一决策边界，保较便宜的 n-gram/随机对照。

### [Just Ask for Calibration v2](https://arxiv.org/pdf/2305.14975v2)

v1 Tables 1–2 面向 GPT-3.5/GPT-4；v2 §2–3、Tables 3–5 加 Claude 1/2 与 Llama2-70B-Chat。Claude-1 TriviaQA 语言化 top-2 相对采样 label-prob，ECE 0.074→0.046，AUC 0.915→0.875；Llama2 同任务 top-2 ECE 0.151→0.060，AUC 0.865→0.815，并非另验放行。采样票数是条件回答分布估计，且涉及答案语义归并；不同方法可同时改变候选和当作置信度的信号，不能分离出提问格式的纯校准收益。基线多次调用、标签和温度校准需计费，短答人群、模型版本和指标的迁移另验；保 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 的独立工作点与真实标签，不能拿自报数放行。

### [MM-Vet v3](https://arxiv.org/pdf/2308.02490v3)

v2 §4.3.2 到 Bard，v3 §4.3.3/Tables 7–8/Figs.3–6 加 GPT-4V，原 §4.4 的机构判分对照未扩大为 GPT-4V 人验。Tables 7–8 GPT-4V 按所测协议 67.7±0.3、MM-ReAct-GPT-4 44.6±0.2；后者 math 69.2 vs 前者 58.6，整体名次不消除分项逆转。± 不能当全人口置信区间；GPT-4（0613）评分器的 138 个客观题人验只比较先前 MM-ReAct 输出，不能排除对自家模型输出的评价偏好。两者的工具和提示接口也不同，不把差额归为视觉架构。仅保当批观测， [Ch66 聚合与失效分项](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#聚合指标必须能暴露不同-failure-type) 已拒绝用总体名次替代分项。

### [Batch Prompting v2](https://arxiv.org/pdf/2301.08721v2)

v1 §4/Table 4 已有 GPT-3 和初版 ChatGPT 对照，v2 §3.4/Table 2 新增 GPT-4 的同模型逐题/组合提示对照。CSQA 84→86，GSM8K 96→93，SVAMP 98→95（受测样本正确率）；不能从作者概括「类似」推所有任务不掉，且表不提供净在线 p99。主开销图的 API 限流/调用往返和 Codex 结果不自动继承给 GPT-4。应用把多题放进同一串 token 后还需核对输出对应与错误重试；不是调度器每个请求独立状态的 continuous batching，不能合租户外推。与 [Ch70 共享批的边际费用](../../../../books/part-06-ai-infrastructure/70-cost.md#共享-batch边际贡献与分摊政策要分开)分界，未提供改变部署成本模型的新证据；不合则逐个询问或用独立运行时批法。

### [GQA v2](https://arxiv.org/pdf/2305.13245v2)

v1 §3.1 已有旧 T5.1.1 K/V 平均聚合、decoder self/cross attention 和 5% 继续训练条件；v2 §2–3 新明确 encoder 并行的瓶颈差异、Adafactor 和约 600 TPUv3 chip-days，且 Limitations 明确无同规格从零训对照、未测 decoder-only。Table 1 的 MQA-XXL PubMed ROUGE-1 47.2→46.9、表报平均 46.5→46.6，不能假定同一项更改解释均值或证明新训练；GQA-8 的 47.1 与 0.28 s 表内不变，不能由一个模型/批配置签线上延迟。旧架构的表示/带宽权衡仍在 [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现)，历史数字不改从头训练、既有模型转换与运行时验证的分工。

### [Cheap and Quick / LaVIN v3](https://arxiv.org/pdf/2305.15023v3)

同期 Replacement #531；[版本史](https://arxiv.org/abs/2305.15023v3)的 10-24 09:34:02 UTC 是 v3 提交钟。固定 [v2 §4](https://arxiv.org/pdf/2305.15023v2#page=5) 已有 MMA 与 ScienceQA；[v3 §4.2 Tables 4–5](https://arxiv.org/pdf/2305.15023v3#page=7)才增两类证据。COCO Karpathy test 同为 5.4M 可训练参数，无额外预训练为 126.9 CIDEr，使用 0.6M 条预训练数据为 131.7；这是同参数口径的两种数据配方，不是相同数据、算力或墙钟，且 131.7 仍低于 BLIP-2 的 145.3（后者数据与可训练参数不同）。Table 5 的 LaVIN TruthfulQA 47.9 对 LLaMA-Base 38.7，但 MME-C 963.6 低于 LLaMA-Adapter V2 972.6，不能把语言题的改善当任意视觉任务的保持，也不能把架构、数据和路由拆成单因果。需计额外预训练和真实新旧任务回归；[Ch23 层内适配](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#评分函数与层内适配的保留条件)已分开验新旧域与消费者成本，此版只给新增的具体对照，不改书。

### [SyncFusion v1](https://arxiv.org/html/2310.15247v1)

New #13，v1 §§3–5 Tables 1–3。视频支路只提事件起点，独立的音频或文本 embedding 给声音内容，扩散模型消费两种条件，而不是让音色提示决定时点。Greatest Hits 160 个短切片：带标注时点的单独音频合成器同步 AP 98.75；完整无增强链用预测时点为 84.37，CondFoleyGen 为 62.44；完整链加增强后 AP 79.11 而 FAD 从 5.50 到 5.38，两指标并不同向。单独和全链的测试裁剪、时点来源/检测不同，不能拿 AP 差作为检测器的独立因果代价，也不推带噪长视频或实时。检测、坐标转成音频采样率、扩散和重复验收都计费；Ch24 已分条件载体、坐标和输出，不另写新的默认处理方式。

### [RetriKT v1](https://arxiv.org/pdf/2310.15594v1)

New #169，v1 §§3–5 Tables 2–3。教师产生的监督可供知识蒸馏，也可连同实例建成键值存储，让小分类器推理时另读邻居，两路径的在线状态不同。Table 3 同 BERT2，KD 与 Retrieval 的 CoLA 为 40.94/47.87（Matthews coefficient 按文中尺度），移去生成端 RL 后 Retrieval 为 41.57；这不是同端到端成本或单独记录 KB 大小的对照。受测的是六个低资源分类任务，不把合成样本升为可信事实，也不从学生参数说整个系统按同倍数压缩。比较应计教师制备、存储/服务检索、线上分类和任务回归；小模型单独蒸馏仍是低状态备选。Ch76 已分实际读取、证据权限和成本，本条仅报告。

### [CoAnnotating v1](https://arxiv.org/html/2310.15638v1)

New #182，v1 §§3–4 Table 2/Figs.4–5。多输出的离散度用于决定哪些训练样本交人复核或标注，在相同机器标注占比下比较派单法，再用实际混合标签微调 RoBERTa；不是直接用置信度替 gold。TempoWIC 机器占 40% 时，随机/自评/多提示熵的 macro-F1 为 53.2/55.9/56.9；同占比 MRPC 的同提示熵 72.7 低于随机 74.4，且表以 10% 作为标星阈值。多次标注、真实人工时间、复核和训练分别计费，固定配比不证明同人力预算，保随机或完整人审参照。Ch27 已分派单代理、数据谱系、人工裁决与最终质量；本项补一组同配比反侧，不改书。

### [TRAN v1](https://arxiv.org/html/2310.15746v1)

New #234，v1 §§2.2–2.4/§3 Tables 1–2。任务按序出现，获得当前题的正确标签后生成规则，用该题重测才允许写入有容量上限的外部规则集合，供后续题检索；冻结模型且不写参数，不等零监督。BBQ-Lite 零示例平均 91.6 对默认 75.4、Zero-Shot CoT 85.3；TweetEval 零示例 78.0 不高于 SALAM 78.1。当前题上修正不是未来证据，离线序列标签、顺序和检索人口须保，并计额外生成、重测和上下文；没有金标签时不启用此更新条件。Ch80 已分经验写入、后续采用与独立验收，因此只留有明确标签回路的实例。

### [Flipped-VQA v1 论文对照](https://arxiv.org/html/2310.15747v1)

New #235 只认当窗论文新对照。10-19 公开仓的图已给 VQ→A、VA→Q、QA→视频三类目标，不能将其重新记作本日新机制。v1 §4.2 Table 4 中 LLaMA 7B 的 NExT-QA，单目标 5/15 epochs 为 68.7/67.1，加问句目标为 71.2，三目标 72.0；15 epoch 控制的是累计步数的近似对照，不是同总 FLOP 或墙钟。§4.3 Table 5 对题面先验不正确的切片另验，不能从中推出无视觉偏差或归因给唯一内部回路；Table 4 两目标的 STAR 打印值 `6.1` 与邻行显著不齐，不用于结论。独立验题面先验、原始视频支持、额外目标及训练成本；Ch23 已分联合监督与是否真实消费视觉证据。

### [MindLLM v1](https://arxiv.org/html/2310.15777v1)

New #250，v1 §5.3.1 Tables 17–19。论文所谓“数据熵”是冻结的基座对每条指令的交叉熵，不是标签的熵或质量真值；每个合格簇抽同样 50,000 条，匹配样本数但不保证任务、长度和 token 开销相同。MindLLM-3B 的 C-Eval，未 SFT 25.0，熵 1.93 簇 23.4、2.33 簇 26.0、3.28 簇 23.9；1.3B 的 MMLU 最佳所列簇又不是最低熵。不能由扫点推全局最优阈值、大小模型一致，或所有高损失样本都该丢；保混合/随机基线和独立跨域验收，计每条打分、聚类、SFT 和回归。Ch27 的实际子集与下游预算合同已承载，不写固定阈值。

### [FOWM v1 论文对照](https://arxiv.org/html/2310.16029v1)

New #352 只作版差。早期项目图已有 Reach/Pick 及四个变体（含 Pick 换色 0），不能把那些结果或 offline-to-online 机制重计。固定 v1 §4 Tables 1–2 新列真实 Kitchen：20 次在线适配后，offline-to-online TD-MPC 为 61±17，本方案为 78±0；Kitchen 换干扰物从首次 0 到 20 次的 67±11。20 是适配预算，表头另称 18 次评价、2 seeds；原图表头称 20 次评价，不拼作同一复验。规划里的 Q ensemble 分歧只是支持域代理；这些小样本不隔离全部训练和探索因素，也不证明真实环境安全或长期稳定。成本包括离线数据、在线采集、适配和真实结果核验；Ch25 已分支持域和闭环结果，本项只报告新增条件。

### [WebWISE v1](https://arxiv.org/html/2310.16042v1)

New #356，v1 §5.2 Table 1，只采 MiniWoB++ 良性模拟对照。固定一份示例时，最简单组 `Instruction + Filtered DOM` 与 `WebWISE` 同为 .97；可变任务组为 .44/.75，较不同训练成本的 CCNet BC+RL .89 仍低；两功能组无示例时，全视图 .71 反高于过滤视图 .64。前两整组差异不能拆作单一反馈效应。收益依状态支持和任务组合，非视图越短越好，测试没有真实权限、网站变化或线上成本验证。需另计状态采集、额外交互与独立效果检查；Ch78 已分程序真实状态、动作提议及结果验证，不从模拟榜单授一般自动操作，也不保留执行流程。

## 5. 缺口与下一步

**本窗终态保留项。** [Function Vectors](https://openreview.net/forum?id=AwyxtyMwaG)同题早稿最迟北京 10-14 已公开；已读本窗作者站与 exact-v1 §3.1、§3.3/Table 7，但尚无可归于公开当批的旧 PDF/补充原件。另有同批 KITAB、ReLiT、RASP 三件同类归属，实际差额及恢复方法见[来源记录](../_sources/daily-20231026/DISCOVERY.md#其他已审原件与停止范围)。只在官方旧版、同期镜像或明示版本的等价原件可绑定公开时间后核具体差。尚缺的同期机构目录按[来源止点](../_sources/daily-20231026/DISCOVERY.md#每日机构的已核切片)获取目标日原件后重开；缺目录不记零。腾讯混元只有用户取消暂停才重开。保留项不支持本窗正面证据、Books 或无遗漏断言。未验证的代码行为及论文结果均不称复现。

**不在本窗。** Woodpecker 的框架（最迟北京 10-09）与已核主表（最迟北京 10-24）、MetaTool 的实质数据集（最迟北京 10-07）、Flipped-VQA 的早期三目标披露，以及 FOWM 的早期项目机制不移入本日报；也不用提交时钟推 TCRA-LLM v2 的公告日。只留本窗确版的新贡献和比较。

## 6. 复核

复核者：主对话（非日报两批作者）

复用[前 17 项独立回执](../_sources/daily-20231026/DISCOVERY.md#非作者证据与来源复核)，另对[后九项、代表排除和来源截止](../_sources/daily-20231026/DISCOVERY.md#增量实际稿与整日验收)独立重核确版与实际文字，修正合并比较的因果表述。没有 Books 写入或待复核书稿；外部保留项已隔离。V3 结构校验通过，未作为语义证据。

结论：通过
