# Daily Research — 2023-05-23

**规范：** V3
**窗口：** 2023-05-22 ～ 2023-05-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:00:36+08:00

## 1. 结论

当窗确认 56 个家族，其中 55 项来自两份真实 arXiv 公告，另 1 项为 MMS 上游 artifact。证据和 Books 处置已逐项通过整日独立复核。四处实际整合分别记录示教协议与语义、结构删减与可执行形状、工具选择与外部执行、生成式 DocID 的规模反证。独立复核纠正了 Explicit Planning 表 4 的比较对象，避免把 DeBERTa 微调的负向结果误归给额外规划。机构历史目录缺口按 §5 隔离，不构成无遗漏声明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)含 05-22 [Governance of superintelligence](https://openai.com/index/governance-of-superintelligence/)；读正文三个起点、排除范围及公共监督 | 已检查 | 作者政策倡议，无已实现工程机制、评价结果或技术约束变化；仅限公开 feed 切片 |
| SRC-ANTHROPIC | [05-27 Research 回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)相邻 05-24 两项、05-04 一项 | 已检查 | 限可见同期研究目录 |
| SRC-GOOGLE-AI | [05-22 北京窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-21T16%3A00%3A00Z&published-max=2023-05-22T16%3A00%3A00Z&max-results=50)无条目；[Google Publications](https://web.archive.org/web/20230521225609id_/https://research.google/pubs/)仅日期粒度不足的索引；[DeepMind Blog 前档](https://web.archive.org/web/20230521065137id_/https://www.deepmind.com/blog)/[后档](https://web.archive.org/web/20230522192531id_/https://www.deepmind.com/blog)三条可见原日期均为四月 | 受阻 | DeepMind Research / Publications 05-21～23 指定 CDX 无捕获，博客不能替代当窗截止的研究目录 |
| SRC-META-AI | [官方日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-21T00:00:00&before=2023-05-23T23:59:59&per_page=100&_fields=link,date,date_gmt,title) 3 条，MMS 新闻已出窗；[fairseq PR](https://github.com/facebookresearch/fairseq/pull/5110)是当窗 artifact；[旧出版目录当窗原档](https://web.archive.org/web/20230522081128id_/https://research.facebook.com/publications/)首屏 10 张卡片标 06-18 至 08-06 | 受阻 | 目录 Load More 实际跳 06-09，标签是出版/会议，并不证明已覆盖本窗所有作者发布 |
| SRC-QWEN | 04-11 作者亮相在窗前，[Qwen 公开仓](https://github.com/QwenLM/Qwen)8 月创建 | 受阻 | 缺本窗同期技术目录或具日作者原件 |
| SRC-DEEPSEEK | [DeepSeek-Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder) 建仓 10-20，仅源身份参照 | 受阻 | 缺本窗可裁机构发布目录 |
| SRC-MOONSHOT | [组织官方历程](https://www.moonshot.cn/)春季成立、10 月产品亮相 | 受阻 | 组织在本窗的技术发布没有可裁日档案 |
| SRC-TENCENT-HUNYUAN | 用户已暂停，不访问 | 受阻 | 仅待用户解除暂停 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当前目录和 [ChatGLM-6B 当窗提交](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-05-21T16:00:00Z&until=2023-05-22T15:59:59Z&per_page=100)空数组；[官方日期 HTML](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-22&until=2023-05-22)实际 `commitGroups=[]` | 受阻 | 精确空数组限单仓默认分支，不能替代历史发布目录 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客按 US/CN 四切片，11/0/0/0 到终页；`PublishDate` 北京 05-22 为 0 | 已检查 | 限现行目录，不等同期全量归档或作者首次发布 |
| SRC-BAIDU-ERNIE | [ERNIE 当窗默认分支提交](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-21T16:00:00Z&until=2023-05-22T15:59:59Z&per_page=100)空数组，[官方日期 HTML](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-22&until=2023-05-22)实际 `commitGroups=[]` | 受阻 | 五月内测不能作为技术发布、单仓不覆盖机构 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://mimo.xiaomi.com/)当前可见模型线为 2025 年起 | 不适用 | 仅限 MiMo 来源 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)未取到本窗索引；[作者披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)月份里程碑 | 受阻 | 产品/签约月份不决定本窗是否有公开机制 |
| SRC-ARXIV | [两份真实同日公告与三分区](../_sources/daily-20230523/DISCOVERY.md)，核 New 330、Cross 39、Replace 197 的有界主题入口和具名版差；583 注册是查漏线索，必要 Cross 带确版日期证据 | 已检查 | 宽榜未逐项全文审阅；按主题、相关标题补检及确版审核，不宣称全分类、全 arXiv 或全球首公开穷尽 |

目前未启动每周来源。来源或原文若指向实际窗内按需发布，再定点核对对应入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ToolkenGPT: Augmenting Frozen Language Models with Massive Tools via Tool Embeddings](https://arxiv.org/pdf/2305.11554v1) | 2023-05-22 | 冻结底座，用扩展输出头处理大量已训练工具的选择，选中后另作参数推理；3+2+2=7 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#参数化-tool-只优化稳定目录执行权仍留在显式-contract) |
| [LLM-Pruner: On the Structural Pruning of Large Language Models](https://arxiv.org/pdf/2305.11627v1) | 2023-05-22 | 依赖组原子裁剪的质量反事实，区分执行张量变小和可交付模型；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [Do Models Really Learn to Follow Instructions? An Empirical Study of Instruction Tuning](https://arxiv.org/pdf/2305.11383v1) | 2023-05-22 | 保持输出空间但移除指令语义、破坏任务样例映射的两组受控反证；3+2+2=7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么) |
| [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/pdf/2305.11738v1) | 2023-05-22 | 用外部观测而非只凭模型自产反馈检验和修订答案；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别) |
| [Decouple knowledge from paramters for plug-and-play language modeling](https://arxiv.org/pdf/2305.11564v1) | 2023-05-22 | 在 encoder 的上层 FFN 内使用可更换的外部知识 KV，而非提示拼接；2+2+2=6 | 标准完成 | 仅报告：该模型内部支路的受限结果不改变通用外部索引契约 |
| [Diving into the Inter-Consistency of Large Language Models: An Insightful Analysis through Debate](https://arxiv.org/pdf/2305.11595v1) | 2023-05-22 | 按两方匹配/不匹配与圆桌对照，发现一致性和准确率可背离；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [HELMA: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models](https://arxiv.org/pdf/2305.11747v1) | 2023-05-22 | 分开生成再筛出的困难检测测试与模型实际回答的人工检查切片；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Post Hoc Explanations of Language Models Can Improve Language Models](https://arxiv.org/pdf/2305.11426v1) | 2023-05-22 | 用小模型归因构造 ICL 理由，并控制样例选择与 proxy 的训练强度；2+1+2=5 | 标准完成 | 仅报告：组合效果不能独证大模型采用归因依据或忠实解释 |
| [Compression-Aware Prompts](https://arxiv.org/pdf/2305.11186v1) | 2023-05-22 | 不重训压缩底座而学习短软提示，显示压缩与条件适配不是独立选择；2+2+2=6 | 标准完成 | 仅报告：受测恢复及跨压缩转移不能规定通用压缩部署或成本 |
| [Parameter-free Differentiable Pruning (PDP)](https://arxiv.org/pdf/2305.11203v1) | 2023-05-22 | 将目标稀疏率作为约束，用权重分布生成软掩码而非另学门限；2+2+2=6 | 标准完成 | 仅报告：训练掩码不是可用的稀疏执行路径，补充上一节结构裁剪而不重复写入 |
| [Fast-StrucTexT](https://arxiv.org/pdf/2305.11392v1) | 2023-05-22 | 按跨模态关联压缩中间 token 并恢复输入位置身份，保留文档级输出；2+1+2=5 | 标准完成 | 仅报告：结果限文档实体任务，不改变通用多模态 token 身份契约 |
| [Base-(k+1) Graph](https://arxiv.org/pdf/2305.11420v1) | 2023-05-22 | 给定通信度数，在有序的混合步骤中实现有限步精确平均；2+2+2=6 | 标准完成 | 仅报告：未和大模型同步训练 collective 的实测瓶颈作同条件对照 |
| [Shattering the Agent-Environment Interface](https://arxiv.org/pdf/2305.11455v1) | 2023-05-22 | 将反馈和策略更新放入同一构造，区分拟合偏好分布与选择其均值最优解；2+1+2=5 | 标准完成 | 仅报告：示例范式不构成真实标注或生产 RLHF 替代 |
| [Reverse Chain-of-Thought](https://arxiv.org/pdf/2305.11499v1) | 2023-05-22 | 将解答反推回题面，与题给事实对比后局部修订；2+1+2=5 | 标准完成 | 仅报告：同一模型的反向生成不是可独立执行的正确性判据 |
| [DiffuSIA](https://arxiv.org/pdf/2305.11517v1) | 2023-05-22 | 在扩散序列生成中使编码器和解码器逐层交互，而非一次固定源条件；2+1+2=5 | 标准完成 | 仅报告：负向任务及未匹配的训练、采样成本不支持普遍更优架构 |
| [Late-Constraint Diffusion Guidance for Controllable Image Synthesis](https://arxiv.org/pdf/2305.11520v1) | 2023-05-22 | 冻结扩散基座，在推理期间用条件一致性更新生成；2+2+2=6 | 标准完成 | 仅报告：条件梯度的成本和跨条件适用性没有可对齐的端到端账 |
| [Image-as-Pivot (IAP)](https://arxiv.org/pdf/2305.11540v1) | 2023-05-22 | 用同图驱动的注意力对齐迁移文本条件，不要求逐条双语翻译匹配；2+1+2=5 | 标准完成 | 仅报告：同图跨语的结果不支撑任意语言、编码器和扩散骨架 |
| [Introspective Tips](https://arxiv.org/pdf/2305.11598v1) | 2023-05-22 | 从已成功的训练环境轨迹提炼提示，在未见任务按难度检验迁移；2+1+2=5 | 标准完成 | 仅报告：提示的依赖关系限 TextWorld，不能替代执行状态或环境验证 |
| [Multilingual Consistency](https://arxiv.org/pdf/2305.11662v1) | 2023-05-22 | 条件语言的内译诊断把答案一致、翻译质量和任务正确性分开；2+1+2=5 | 标准完成 | 仅报告：诊断协议可复用，特定语言对现象不作模型性质写入 |
| [A Generic Performance Model for Deep Learning in a Distributed Environment](https://arxiv.org/pdf/2305.11665v1) | 2023-05-22 | 用有工序语义的时长模型与随机森林等预测器比较留出误差；2+1+2=5 | 标准完成 | 仅报告：CNN 留出配置的拟合不足以重写 LLM 算力模型 |
| [DQ-VAE / DQ-Transformer](https://arxiv.org/pdf/2305.11718v1) | 2023-05-22 | 视觉编码在空间上变粒度，自回归模型还需重建 token 的位置、内容与粒度；2+2+2=6 | 标准完成 | 仅报告：变粒度并非统一压缩率，不将单卡结果当多模态服务吞吐 |
| [Inference-time Re-ranker Relevance Feedback for Neural Information Retrieval](https://arxiv.org/pdf/2305.11744v1) | 2023-05-22 | 用 reranker 给初回候选的信号优化查询向量，再召回初回未见文档；2+2+2=6 | 标准完成 | 仅报告：对照含多轮检索成本，未证明生成任务同质提效 |
| [Enhancing Vision-Language Pre-Training with Jointly Learned Questioner and Dense Captioner](https://arxiv.org/pdf/2305.11769v1) | 2023-05-22 | 将密集描述与问答联合监督，并显式筛选生成的问题答案；2+1+2=5 | 标准完成 | 仅报告：特定预训练配方的消融，不作跨数据源不变量 |
| [Cross-Lingual Supervision improves Large Language Models Pre-training](https://arxiv.org/pdf/2305.11778v1) | 2023-05-22 | 动态混合平行翻译目标与普通 LM 训练，和固定混比对照；2+2+2=6 | 标准完成 | 仅报告：所需可用平行数据、语言和任务边界不能从均分抹掉 |
| [Prompting with Pseudo-Code Instructions](https://arxiv.org/pdf/2305.11790v1) | 2023-05-22 | 成对比较自然语言与伪代码，并对结构及注释做对照；2+1+2=5 | 标准完成 | 仅报告：提示不是执行程序，没有等义和普遍质量保证 |
| [Any-to-Any Generation via Composable Diffusion](https://arxiv.org/pdf/2305.11846v1) | 2023-05-22 | 借桥接模态对齐输入条件与输出潜空间，减少组合训练对全配对样本的依赖；2+2+2=6 | 标准完成 | 仅报告：联合输出的演示不是逐组合的受控质量或同步验收 |
| [Multimodal Web Navigation with Instruction-Finetuned Foundation Models](https://arxiv.org/pdf/2305.11854v1) | 2023-05-22 | 模拟购物的离线监督比较 HTML 及视觉观测，为状态输入选择提供局部证据；2+1+2=5 | 标准完成 | 仅报告：结果限受控善意任务，不支撑开放网站自动化 |
| [Let's Sample Step by Step: Adaptive-Consistency for Efficient Reasoning with LLMs](https://arxiv.org/pdf/2305.11860v1) | 2023-05-22 | 将固定多采样改为按答案一致度自适应停止，核样本成本及精度反向变化；2+2+2=6 | 标准完成 | 仅报告：停止协议以离线阈值和任务条件成立，不作可校准的真值判定 |
| [Reducing Sequence Length by Predicting Edit Operations with Large Language Models](https://arxiv.org/pdf/2305.11862v1) | 2023-05-22 | 局部文本任务由整段重生成改为生成 edit，区别开敞任务是否可重用；2+2+2=6 | 标准完成 | 仅报告：编辑 token 省量不能替代实际时延、执行错误与端到端质量 |
| [LIMA: Less Is More for Alignment](https://arxiv.org/pdf/2305.11206v1) | 2023-05-22 | 将少量精选监督作为可行分支，并另测质量、覆盖与同源数量；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) |
| [MMS 上游训练/推理 artifact](https://github.com/facebookresearch/fairseq/pull/5110) | 2023-05-22 | 公开区分通用预训练、不同语言覆盖的专用 checkpoint 和对齐组件；2+2+2=6 | 深入完成 | 仅报告：是具版本、覆盖边界的原始发布，不以配套论文后来日期或宣传指标代行对照 |
| [Fast Inference from Transformers via Speculative Decoding v2](https://arxiv.org/pdf/2211.17192v2) | 2023-05-22 | 重要修订：新增理论—测量的可比较墙钟核算；不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) |
| [OSDP: Optimal Sharded Data Parallel for Distributed Deep Learning v4](https://arxiv.org/pdf/2209.13258v4) | 2023-05-22 | 重要修订：新增双机 16 GPU 混合策略边界对照；不重复评分 | 深入完成 | 仅报告：此版新增的是受限部署证据，不改变已有分片所有者或通用执行契约 |
| [Explicit Planning Helps Language Models in Logical Reasoning v2](https://arxiv.org/pdf/2303.15714v2) | 2023-05-22 | 重要修订：扩到 GPT-3.5 并证实规划收益随任务和基础系统而变；不重复评分 | 深入完成 | 仅报告：合成推理对照不把局部搜索控制宣传为通用 Agent 能力 |
| [SlotDiffusion arXiv 扩展稿](https://arxiv.org/pdf/2305.11281v1) | 2023-05-22 | 重要修订：相对 05-04 workshop 稿新增 Physion 使用已有对象动力学的对照、及真实场景分割边界；不重复评分 | 深入完成 | 仅报告：新增证据是限定条件下的视觉表示迁移，不是新的动作条件转移或因果发现 |
| [Big Little Transformer Decoder v2](https://arxiv.org/pdf/2302.07863v2) | 2023-05-22 | 重要修订：对 fallback 与 rollback 分开消融，并补充共享前层的适用分支；不重复评分 | 深入完成 | 仅报告：有阈值和质量回退的近似策略，不能作为 Ch48 exact 分布验证的替代 |
| [Modulating Pretrained Diffusion Models for Multimodal Image Synthesis v2](https://arxiv.org/pdf/2302.12764v2) | 2023-05-22 | 重要修订：增加与 ControlNet 的参数规模/条件质量对照；不重复评分 | 深入完成 | 仅报告：特定条件样本和分割来源的比较，没有足以通用化的同预算推理对照 |
| [How Does Generative Retrieval Scale to Millions of Passages?](https://arxiv.org/pdf/2305.11841v1) | 2023-05-22 | 检索表示随 100K 到 8.8M 变化时，文档训练覆盖、ID 容量、模型规模和在线算力无法独立读；3+2+2=7 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#生成-document-identifier-把排序压力移到编码与解码) |
| [PointGPT](https://arxiv.org/pdf/2305.11487v1) | 2023-05-22 | 将无序点块加上空间顺序和双重遮蔽，建立可测试的自回归预训练；2+1+2=5 | 标准完成 | 仅报告：排序和遮蔽对照支持点云表征，不把点云生成题等同做好通用 3D 语义 |
| [QUEST: A Retrieval Dataset of Entity-Seeking Queries with Implicit Set Operations](https://arxiv.org/pdf/2305.11694v1) | 2023-05-22 | 用集合交、差等显式测试检索器是否满足全部约束，而不只测主题相似；2+2+2=6 | 标准完成 | 仅报告：构造语料的实体集合与文本归因是局部评价条件，不改写原文充分性定义 |
| [AlignAtt](https://arxiv.org/pdf/2305.11408v1) | 2023-05-22 | 流式语音翻译由固定等待改为按源注意力发射输出；2+1+2=5 | 标准完成 | 仅报告：这是所测骨架及语言对的发射判据，不能把注意力当真实时序对齐 |
| [SeeGULL](https://arxiv.org/pdf/2305.11840v1) | 2023-05-22 | 按地区人口重测社会偏见，暴露对单一地域标注者的依赖；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Recycle-and-Distill](https://arxiv.org/pdf/2305.11685v1) | 2023-05-22 | 固定部分层间 attention 权重复用并做遮盖蒸馏，分开可删投影与声学任务质量；2+1+2=5 | 标准完成 | 仅报告：作者没有把 MAC 和参数减少转化为真实 serving/cache 可替换性 |
| [Improving Multimodal Joint Variational Autoencoders through Normalizing Flows and Correlation Analysis](https://arxiv.org/pdf/2305.11832v1) | 2023-05-22 | 用相关性表征约束跨模态共享因素，以 flow 改变后验表达力；2+2+2=6 | 标准完成 | 仅报告：共同类别、条件一致性和分布保真是三种边界，不向任意更丰富模态外推 |
| [Discrete Unit Back-translation for Speech Translation](https://arxiv.org/pdf/2305.11411v1) | 2023-05-22 | 把连续语音换为离散单位后可回译构造监督，但量化造成信息损失；2+2+2=6 | 标准完成 | 仅报告：单位表示的训练收益不保证语音编码无损、无额外标注预算 |
| [Attributable and Scalable Opinion Summarization](https://arxiv.org/pdf/2305.11603v1) | 2023-05-22 | 先把评论放在离散表示空间聚合，并保持编码到原句的映射；2+1+2=5 | 标准完成 | 仅报告：返回原句候选不等生成概括已被支持 |
| [Syllable Discovery and Cross-Lingual Generalization in a Visually Grounded, Self-Supervised Speech Model](https://arxiv.org/pdf/2305.11435v1) | 2023-05-22 | 比较跨模态对齐与掩码训练在近似骨架上何时保留语音分段；2+2+2=6 | 标准完成 | 仅报告：受测标签及分段协议不足以决定通用跨语语音 tokenizer |
| [Language-Universal Phonetic Representation in Multilingual Speech Pretraining](https://arxiv.org/pdf/2305.11569v1) | 2023-05-22 | 在 HuBERT 预训练中用跨语音素伪标签替换部分 K-means 监督；2+1+2=5 | 标准完成 | 仅报告：依赖 IPA teacher、目标语言和语料覆盖，不是无先验的通用声学歧义处理 |
| [Language-universal phonetic encoder for low-resource speech recognition](https://arxiv.org/pdf/2305.11576v1) | 2023-05-22 | 在 encoder–decoder ASR 中研究音素编码的域/语种错配与适配；2+1+2=5 | 标准完成 | 仅报告：不把低资源的识别收益变成跨架构或同等模型计算量的比较 |
| [Characterizing tradeoffs between teaching via language and demonstrations in multi-agent systems](https://arxiv.org/pdf/2305.11374v1) | 2023-05-22 | 在任务复杂度和教师能力受控时，语言或示教的优先级可以反转；2+1+2=5 | 标准完成 | 仅报告：信号 bandit 的训练与通信预算不等人类教学或真实 Agent 协同 |
| [SPECTRA](https://arxiv.org/pdf/2305.11579v1) | 2023-05-22 | 除对话配对外，明确监督文字时间戳以学习语音与文本时序关系；2+1+2=5 | 标准完成 | 仅报告：转录时间戳及多轮监督的对照只支持对话类受测任务，不作任意跨模态编解码 |
| [A Unified Prompt-Guided In-Context Inpainting Framework](https://arxiv.org/pdf/2305.11577v1) | 2023-05-22 | 用参考/遮盖区域的联合输入替代分别训练每种视觉操作，并测试需要多少可训练模块；2+2+2=6 | 标准完成 | 仅报告：受控图像条件的结果不能通用到任意视角、隐私内容或生产推理效率 |
| [Writing your own book: A method for going from closed to open book QA](https://arxiv.org/pdf/2305.11334v1) | 2023-05-22 | 先生成候选上下文，再把筛查与回答分别显化；2+1+2=5 | 标准完成 | 仅报告：自造上下文无外部证据身份，模型判分变化不授权真实事实性承诺 |
| [Federated Foundation Models](https://arxiv.org/pdf/2305.11414v1) | 2023-05-22 | 在联邦聚合轮之间加入中央公共数据适配，与单独中央和单独联邦训练作对照；2+1+2=5 | 标准完成 | 仅报告：实验是少样本受控分布，不能替代已有分布式 LLM 训练论证或验证隐私 |
| [CHBias: Bias Evaluation and Mitigation of Chinese Conversational Language Models](https://arxiv.org/pdf/2305.11262v1) | 2023-05-22 | 把防御性的成对评价、人评和对话质量副作用分开；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [FedSMOO](https://arxiv.org/pdf/2305.11584v1) | 2023-05-22 | 异质客户端的本地漂移与全局更新目标偏差同时约束，量化达到匹配准确率时的通信账；2+2+2=6 | 标准完成 | 仅报告：联邦非 IID 假设和小规模视觉测量不等普通同步 LLM 集群 |

## 4. 证据与知识整合

### [ToolkenGPT: Augmenting Frozen Language Models with Massive Tools via Tool Embeddings](https://arxiv.org/pdf/2305.11554v1)

§§3.1–3.2：词表输出 logits 与受监督学习的工具行拼接；预测出工具行才切到该工具的参数演示提示，外部执行结果回填后恢复原生成。只优化工具嵌入，不要求梯度穿过底座；新增工具仍需可学习的调用示例和参数路径。§4.2 图 2 的 LLaMA-13B KAMEL 为 30/60/100/234 关系、每组 500 题；2048 token 内 ICL 只容纳约 30 个工具的说明与示例，desc 变体最多 60 个，所以不是与任意长上下文或检索路由公平比价。§4.1 表 2 的 13 个算子多跳 FuncQA 上为 0.15，ReAct 为 0.06，绝对性能仍低；§4.3 表 3 的 VirtualHome 执行性 0.82 与达成最终状态 0.68 也分离。新增选择头、样例、切换推理和真实执行都计费；目录未知、权限、净延迟、并发/硬件/精度配置均不由作者结果担保。

### [LLM-Pruner: On the Structural Pruning of Large Language Models](https://arxiv.org/pdf/2305.11627v1)

§3/Fig. 2 先构造耦合依赖组，再聚合梯度重要性及按组物理删除，最后用 LoRA 吸收部分质量差。表 5 去掉依赖组时，LLaMA 对照的七分类平均在未恢复时 38.32 对 56.69、恢复后 38.10 对 59.23，说明各矩阵单独按同类重要性删并非等价压缩。表 2 的 64-token 统计中，未剪 6.74B/12884.5 MiB，20% Block 5.42B/10375.5 MiB；这是作者的固定输入进程记账，不是服务吞吐或尾延迟。表 1 控制提示后未剪平均 63.25，20% Block 的联合得分再恢复为 59.82，50% 仍明显退化；不将不同提示的官方 68.59 当同配基线。恢复约 5 万 Alpaca、两轮的成本单列；不同设备、并发、上下文/输出分布、SLO 均待重新验收。

### [Do Models Really Learn to Follow Instructions? An Empirical Study of Instruction Tuning](https://arxiv.org/pdf/2305.11383v1)

§§2–5、图 2–4：NatInst-V2 用 T5-large-lm-adapt（770M）在训练任务拟合、在留出任务测试。保标签集合、去定义语义的分支与原指令分数接近；错映射的演示只在训练每任务 ≤50 样本时接近，约 200 后正确示教开始占优，在测试 ICL 错置示例时又显著退化，尤其是类比任务。图 4 把输出集合内均匀猜标签的 40% 读数和较充分 IT 的约 48% 分开，同时读格式正确率。不推出示例语义无用、现代 decoder、其他训练法或 RLHF 行为；其强结论是评价要分开格式遵循与条件语义能力。

### [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/pdf/2305.11738v1)

只采用 benign QA 对照 §§3.4、4.1 表 1：同一 QA 提示下对比取外部搜索证据、只让模型提供证据、以及原 CoT。ChatGPT 在 AmbigNQ 的 F1 为 74.9、67.3、64.3；三组公开任务各取 500 题，搜索至多 7 次，修订至多 3 轮。用于确认边界的是 TriviaQA 上 rejection sampling 的 87.1 高于 CRITIC 的 81.7；只修错题的 oracle 条件没有上线可用的失败标签。外部证据能带来不同于重复采样的增量，不等搜索得到真值或固定预算最优；Ch80 已区分额外调用、真实观测和独立 verifier。

### [Decouple knowledge from paramters for plug-and-play language modeling](https://arxiv.org/pdf/2305.11564v1)

§4、图 1 把 top-L 层 FFN 换成 DPM 检索加融合，记忆是可版本化的文块、编码键、值三元组，不是输入上下文拼接或 token KV cache。§5.2 替换知识三元组而不重训练；表 2 SQuAD v1/v2 F1 89.44/76.90 对 WikiBERT 88.68/75.89，只有受限 encoder 任务，不是外部事实均能覆盖旧预测。§5.4 图 4 改检索数和增强层数时比较准确度/延迟；预算和外置状态版本须重验，不外推至 decoder 的在线缓存及知识可验证性。

### [Diving into the Inter-Consistency of Large Language Models: An Insightful Analysis through Debate](https://arxiv.org/pdf/2305.11595v1)

§§2–4 区分七个常识数据集的同级双人、强弱双人，以及只在 e-CARE/PIQA 上的固定顺序三人讨论。表 7 中 e-CARE 的 LLaMA、ChatGPT、两者 FORD 为 66.97/81.53/74.88；表 9 的 ChatGPT→Davinci-003→GPT-4 圆桌虽胜简单同步聚合，作者仍报告劣于 GPT-4 单独处理。最多九轮、只处理不一致子集、裁判不同均限制归因；不把结构化辩论普遍视为比同等成本的最佳单模型强。Ch82 已有弱候选拉低质量、分歧人口和单强/同预算基线。

### [HELMA: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models](https://arxiv.org/pdf/2305.11747v1)

§2 两阶段先生成再筛选，三项任务各构造 10k 个难样例；另人工检查 5k 组实际查询及 ChatGPT 回答，其中 616 标为幻觉，只对该组采样口径成立。表 6 的 ChatGPT 合成摘要二分类 58.53%，不同于 General 切片 86.22%；表 9 知识补充的 QA 76.83 vs 62.59 不支持摘要同幅改善（摘要证据是源文档而非开放检索）。生成器、筛选、标签与 scorer 改了测量人口；Ch66 已明确风险主张绑定真实人口和评分规则，不能以合成难样例估现网发生率。

### [Post Hoc Explanations of Language Models Can Improve Language Models](https://arxiv.org/pdf/2305.11426v1)

§§3–4、表 1–4：以 GPT-2 对有真标签的候选做高置信错例筛选，再把 proxy 的归因转成带正确标签的 few-shot 提示。七任务平均 GPT-3.5 相对人工 CoT 62.9→72.7；同方法代理模型 0/10/200 epoch 为 65.4/68.4/72.7，且样例选择也影响效果（随机样例 62.0、选高置信错例 72.7）。组合收益不能单独归归因文本，更不能说目标模型的解释忠实；需计入代理训练、梯度归因、挑样和提示 token。

### [Compression-Aware Prompts](https://arxiv.org/pdf/2305.11186v1)

§§4–5、表 1：冻结底座、针对量化/稀疏产物学习输入 embedding；C4 上 LLaMA-7B 同一 50% 稀疏+4 bit 设置的 PPL 无/有提示为 10.94/7.38，原模型为 7.59，而 Wikitext-2 恢复后仍是 7.31 对原模型 6.34。用 V100 进行作者实验，不把提示训练、额外 prefill、量化运行表示的成本从部署账删除。

### [Parameter-free Differentiable Pruning (PDP)](https://arxiv.org/pdf/2305.11203v1)

§3、图 1/4、表 5–6：目标稀疏率约束动态软掩码，权重更新时可更替保留位置。BERT/MNLI 比较非结构化裁剪，N:M 则另有视觉分类对照；不同稀疏形式的质量表不是同一 kernel 的运行对照。没有由参数个数直接推出吞吐、显存或 SLO。

### [Fast-StrucTexT](https://arxiv.org/pdf/2305.11392v1)

§3.3、§4.4、表 4–5：小时玻璃中按视觉与文本关联选择合并对象，再扩展回标注粒度；在 FUNSD 的候选合并策略及 encoder 对照中比较 F1 与速度，表 4 的 FPS 只计编码器。局部文档/图文序列条件不能外推到 decoder 的任意 token 裁剪。

### [Base-(k+1) Graph](https://arxiv.org/pdf/2305.11420v1)

§§4–6、图 6–9：特定按序图与混合权重给定时，平均共识可在有限步精确达到；先用标量共识误差，再用 CIFAR 图像训练的测试准确率比较不同度数及数据异质性。前者不是训练优化收敛结论，后者不能证明现代集群的 GPU 利用率、尾时延或集合通信吞吐。

### [Shattering the Agent-Environment Interface](https://arxiv.org/pdf/2305.11455v1)

§§2.3、3、图 1：在简化响应概率构造中，带不同 KL 系数的 REINFORCE 对照可能压低次优响应概率，联合方案可拟合它的目标频率。比较的目标是人口偏好分布而非只选一种回答；例示结果没有大型模型、人类多标注员协议及真实部署对照。

### [Reverse Chain-of-Thought](https://arxiv.org/pdf/2305.11499v1)

§§3–4、表 1：重建题目、按差异给出细粒度反馈后再次作答；七个算术推理数据集对比 CoT 等，成本限制下是多次抽取的子集，不是全量评估。模型反推可能同样错，额外调用和较长推理链不等价于可执行验证器。

### [DiffuSIA](https://arxiv.org/pdf/2305.11517v1)

§§4–5、图 2、表 1–2：多个噪声解码层与源序列层交互；四项含改写与问答的任务上，QQP 与 Wiki-Auto 的若干指标较好，但 CCD 未复现优势；表 2 部分基线取自 DiffuSeq，未统一重跑。不能由质量指标得出同质量延迟或适配其他条件的结论。

### [Late-Constraint Diffusion Guidance for Controllable Image Synthesis](https://arxiv.org/pdf/2305.11520v1)

§§3–4、表 1：将预训练条件模型的比较信号用于反推扩散步骤；COCO 2017 验证主要可比切片为 edge 条件，底座为 Stable Diffusion 1.4，FID 和 CLIP Score 分开，表中既有仅文本基准也有边缘条件和复现配置。不是等预算的多条件泛化结论；推理的额外梯度及条件模型成本未被效果表消除。

### [Image-as-Pivot (IAP)](https://arxiv.org/pdf/2305.11540v1)

§§2–3、图 2、表 2：共同图像作为跨语条件的桥，使用图像所对应的注意力匹配；控制初始化与损失并在 CC3M 训练、MS-COCO 评价。图像指标、人工评价及模型初始化分别影响结论，不能当作不依赖图文覆盖的翻译等价性。

### [Introspective Tips](https://arxiv.org/pdf/2305.11598v1)

§§3–4、图 3–4、表 2：从训练游戏成功序列总结帮助信息，再在未见 TextWorld 任务比较无/有提示、难度和人写提示；已有专训 baseline 的设置及缺报条目不完全对齐。最窄结论是成功轨迹提炼的提示在这个协议内可迁移，不是开放环境中的经验正确性。

### [Multilingual Consistency](https://arxiv.org/pdf/2305.11662v1)

§4、表 1–4：用模型自己的内译切换输入，逐语对比较 PAWS-X/XNLI 的输出一致、翻译 BLEU 和任务准确；表 3 的相关性与表 4 的准确率是不同结果，同答案也可能同错。仅测试指定任务、提示与语言，并不判定模型内部理解是否跨语共享。

### [A Generic Performance Model for Deep Learning in a Distributed Environment](https://arxiv.org/pdf/2305.11665v1)

§IV、表 1、5：用随机配置的 900 次观测拟合 CNN 工序耗时，表 5 在 300 个留出配置比较解释式、随机森林与 SVM；未正则化模型在 TensorFlow/MXNet/PyTorch 的 MAPE 为 5%/5%/12%。它是同采样体系的留出测试，不是换模型家族、较大 GPU 数或未见硬件的外推。系数的工序含义不是物理瓶颈的因果测量。

### [DQ-VAE / DQ-Transformer](https://arxiv.org/pdf/2305.11718v1)

§4、表 6–7、图 6：FFHQ 上按内容分配空间网格粒度，再为自回归预测编码内容、位置和粒度；增加细粒度有时只略降 FID 却明显加长代码。单张 RTX 3090 的生成速度随 batch 和码长变化，不能折算成任意尺寸图像、其他 codec 或线上服务的收益。
### [Inference-time Re-ranker Relevance Feedback for Neural Information Retrieval](https://arxiv.org/pdf/2305.11744v1)

§§2–3、表 1–4、7 对同组初回候选先用判断较精细的 reranker，再把相对相关性反馈给查询向量并发起第二次检索；不需要在线改全库向量。英语 BEIR 及 Mr.TyDi 有 Recall@100 增量，表 2 固定 K=100 的 CPU 下另算优化和二次召回，比普通重排更慢。跨语任务、不同反馈宽度和成本不同；召回并非最终答案正确率。

### [Enhancing Vision-Language Pre-Training with Jointly Learned Questioner and Dense Captioner](https://arxiv.org/pdf/2305.11769v1)

§3、§4.4、表 6–7：基于同一图像共同生成问答和密集描述，再过滤不可靠问答；在 CC3M 衍生数据上拆不同预训练任务和过滤策略，按 VQA、图文检索及说明生成分别测效果。数据构造、监督目标、训练数据量不是一件事，模型过滤不等于所有标注真实，证据限所测 VLP 架构及来源。

### [Cross-Lingual Supervision improves Large Language Models Pre-training](https://arxiv.org/pdf/2305.11778v1)

§§3–5、表 3–4、8：将普通 LM 与平行翻译损失的任务采样做固定混比或自适应调度；在 1.2B/3.8B 对 TyDiQA、跨语摘要和翻译分开评价，表 8 用同批平行数据的非英语侧替代翻译目标作对照。问答、摘要的最优策略并非所有规模相同；特定平行语料、提示、规模和验证信号不决定现代单语或多语预训练的通用配比。

### [Prompting with Pseudo-Code Instructions](https://arxiv.org/pdf/2305.11790v1)

§4、表 4–9：同任务配对提示输入，比较 BLOOM 和 CodeGen 的零样本/两样本，以及删去注释和函数结构的条件。收益随任务和良好格式而变，QA 也有落后子项；指标与两种字符串并不保证严格语义和 token 预算等价，模型没有执行这些伪代码。

### [Any-to-Any Generation via Composable Diffusion](https://arxiv.org/pdf/2305.11846v1)

§§3–4、图 2/4/5、表 1–3：先分别训练各模态生成器，用桥接模态对齐条件编码，再对部分配对训练的潜空间加交互，支持没有专门训练过的组合。COCO 图像和 MSR-VTT 视频表是单输出对照；多输入/多输出主要为定性示例，并未逐组合给出在等算力下的对齐、保真和生成失败率。未查或回放任何原音频。

### [Multimodal Web Navigation with Instruction-Finetuned Foundation Models](https://arxiv.org/pdf/2305.11854v1)

§§5.3–5.4、表 3、图 6：只采用 WebShop 模拟商品比较的离线学习分支及视觉/HTML 的良性观测对照。表 3 成功率同表报告不同模型、训练和提示预算，不是只有视觉因素不同；图 6 按数据量及模型大小拆分。仅归纳受控模拟观测的边界，不采用其他任务、真实站点或可转作攻击的工作流。

### [Let's Sample Step by Step: Adaptive-Consistency for Efficient Reasoning with LLMs](https://arxiv.org/pdf/2305.11860v1)

§§2–4、表 1 和图 2：在同一模型的 sampled answer 流按一致度置信停止，对 13 个推理数据比较固定 Self-Consistency 的平均样本数和准确率；部分任务略降，平均值相近。阈值及停止规则与验证数据、回答同义归并和采样相关性有关，样本数不是设备端长尾延迟，更不是答案真值保证。

### [Reducing Sequence Length by Predicting Edit Operations with Large Language Models](https://arxiv.org/pdf/2305.11862v1)

§3、表 1–4、图 2：LLaMA、OPT 等在同一局部转写任务对比预测 edit 与直接目标文本；在开放题另外用 BERTScore 和 edit/普通监督比较。按局部改动量可缩短输出，但并非所有任务都相当，额外的应用、错误处理、验证及原文本输入仍需付费；没有直接将输出变短量化为线上加速。

### [LIMA: Less Is More for Alignment](https://arxiv.org/pdf/2305.11206v1)

§§2–5、图 1/5/6：从 LLaMA 65B 出发，用 1,000 条精选示教做普通有监督微调；300 个测试提示的人类比较中，LIMA 对 GPT-4（四月版本）偏好 18%、平局 25%，不能写成获胜 43%。数据来源、质量和同源数量另用 7B 模型作消融；来源对照并非每个变量独立，数量曲线是特定质量过滤的 Stack Exchange 和作者评分协议。论文不证明新知识不会在后训练形成，也不否定 RLHF 或多样示教。Ch29 已明确基座支持是小样本分支的前提，并要求按目标行为、监督覆盖和模型规模检验，故无第二处 Books 写入。

### [MMS 上游训练/推理 artifact](https://github.com/facebookresearch/fairseq/pull/5110)

[上游 PR](https://github.com/facebookresearch/fairseq/pull/5110) 2023-05-22 00:23:13Z 建立、04:15:50Z 合入公开主支。合入树列出 MMS-300M/MMS-1B 预训练，以及 FL102/L1107/1162 的具体 ASR checkpoint 和不同训练集；[对齐说明](https://raw.githubusercontent.com/facebookresearch/fairseq/728b947019fd186753197add48c39cbb24ea43e2/examples/mms/data_prep/README.md) 把对齐工具依赖和数据准备分开。只确认接口和可识别产物，没有导入、运行或拉取音频；覆盖语言数并非每种同等质量。Meta 新闻是北京 05-23；arXiv v1 是另一公告事件，不能用来证明本窗全球首次论文公开或本次运行质量。

### [Fast Inference from Transformers via Speculative Decoding v2](https://arxiv.org/pdf/2211.17192v2)

Replace #439。[v1](https://arxiv.org/pdf/2211.17192v1)已有算法与 T5 加速；v2 附录 §A.3、表 4 实测 profiler 拟合的草稿开销率 `c`、接受率和步长，交代相同项的理论与墙钟收益如何有差。如 ENDE、T5-Small、贪婪、γ=7 为期望 3.2 与测量 3.4，T5-Base 同设置为 3.3 与 2.8，理论不是服务承诺。Ch48 已从前缀存活和每步配平推算收益，且要求将排程、驻留及验证费用计入；不同硬件和并发需真实复验。

### [OSDP: Optimal Sharded Data Parallel for Distributed Deep Learning v4](https://arxiv.org/pdf/2209.13258v4)

Replace #423。[v3](https://arxiv.org/pdf/2209.13258v3)已有对不同算子选复制/分片和切分执行；v4 §§3.2–4.2、图 5–6 新增 16 GPU 实验，分别对比 FSDP/ZeRO、纯 OSDP、DeepSpeed 3D 与 3D+OSDP。8 GPU RTX TITAN/PCIe 3.0 与双机 A100/100 Gb 是两个环境，模型语言、层宽、容量上限与 OOM 条件须按图分看；不把报告的最大值转成 A100 所有训练吞吐或零成本自由分片。

### [Explicit Planning Helps Language Models in Logical Reasoning v2](https://arxiv.org/pdf/2303.15714v2)

Replace #496。[v1](https://arxiv.org/pdf/2303.15714v1)已有 selection/deduction、lookahead 及 QASC 实验。v2 §§5.2–5.3 补充 QASC 和 GPT-3.5 分支。PrOntoQA 表 4 在深度 1/3/5 各用 5 个示例和 100 个测试样本：带显式规划的 System A 准确率为 0.90/0.55/0.55，高于 SI 的 0.88/0.51/0.45，但各深度与 SI 的 95% bootstrap 区间都重叠；CoT 为 0.71/0.57/0.52，深度 3 时 System A 点估计略低。§5.3 所说未改善的是用 EntailmentBank 微调 DeBERTa 的消融，而非去掉或加入规划的对照。这些结果说明规划的收益随基线和证据深度而变，不是等预算的通用 Agent 规划结论。

### [SlotDiffusion arXiv 扩展稿](https://arxiv.org/pdf/2305.11281v1)

原榜 New 并不决定家族首公开：[ICLR 05-04 议程](https://nesygems.github.io/schedule/)给出同作者 Spotlight，[同期 workshop 正文](https://nesygems.github.io/assets/pdf/papers/SlotDiffusion.pdf)已含 slot-conditioned diffusion 和合成图/视频重建表 1–2。05-22 公告的扩展稿 §§4.4–4.5、表 1–3 新增 Physion：在同 SlotFormer 体系下换 slot 来源，改善对 STEVE 的部分视频预测指标；只看 MSE 又不如 PredRNN。真实图像对照以 DINO ViT 提供表示，VOC 中部分重叠指标更好但 FG-ARI 低于 DINOSAUR，不是通用胜出。新增对照限定对象表示可支持的任务，不能声称扩展稿才首次提出核心生成机制或验证了动作条件的通用可控世界模型。

### [Big Little Transformer Decoder v2](https://arxiv.org/pdf/2302.07863v2)

Replace #483。[v1](https://arxiv.org/pdf/2302.07863v1)已有小模型置信不足时 fallback 并由大模型差异判断 rollback。v2 §4.3、图 5–6 单测禁用一种策略并比较 early-exit 的共享前层分支，附录图 8 将 arithmetic intensity 与墙钟开销分开。作者 T4、batch 1、mT5/T5 对比中，省回退不总更快且会伤质量；不同阈值、对齐训练、输出长度和双模型驻留不能用 v1 整体均值代替。这是质量可变的近似解码，不能推出采样分布精确、生产 SLO 或在更大 batch 同样获益。

### [Modulating Pretrained Diffusion Models for Multimodal Image Synthesis v2](https://arxiv.org/pdf/2302.12764v2)

Replace #487。[v1](https://arxiv.org/pdf/2302.12764v1)已有把输入条件编码成冻结扩散模型预测的调制参数。v2 §4.3/附录 D 增加 ControlNet，同数据量下比较分割、草图对齐和视觉质量；在结构更复杂的场景和较差的分割标签下，两法都有对齐困难。新增的是替代分支的数据/条件质量及训练参数对照，不是不同骨架上可重现的最短 generation time，也未证明参数更少就有同幅显存或端到端加速。

### [How Does Generative Retrieval Scale to Millions of Passages?](https://arxiv.org/pdf/2305.11841v1)

原榜 New #315，精确 v1 §§4.1–6.2、表 1/3/4：将文本检索改为生成 DocID；100K、1M 和 8.8M 同时改变人工配对的覆盖，分别为 92.9%、51.6% 和 5.8%。合成查询能补训练覆盖，但表 3 的 full MRR@10 仍不及同一语料的 GTR-Base，不能把差距仅归容量。表 4/§6.2 分别核算原子词表投影及 softmax 与顺序 ID 的多步 beam，还需付合成查询、模型训练和实际在线解码的成本。现已窄幅整合进 Ch76 生成 Document Identifier 小节的 resolver 段之后：保留显式索引、同语料基线、权限和原文回读，不用合法 ID、离线排序或 FLOPs 代替相关性、热更新和 SLO 验收。[独立 POST](../_sources/daily-20230523/BOOKS_POST_RETRIEVAL_INDEPENDENT.md)已检查写入及前后衔接。

### [PointGPT](https://arxiv.org/pdf/2305.11487v1)

§§3–4，表 1、4：点云先按局部空间关系分块和排序，以区域位置为条件、遮蔽一部分前文信息学下一点块。表 4 在基于 ShapeNet 预训的 PointGPT-S 固定模型比较顺序、位置、遮蔽与目标函数；表 1 中较大版本另使用跨集监督 post-pre-training，不能将其综合分数全归遮蔽。点云分类/分割不代表连续动作、物理预测或同成本替代。

### [QUEST: A Retrieval Dataset of Entity-Seeking Queries with Implicit Set Operations](https://arxiv.org/pdf/2305.11694v1)

§§3–5、表 3–6：根据 Wikipedia 实体和分类构造多条件问题，用人工判断约束对应原文；比较 BM25 和 T5 双塔召回配分类重排，区分结果集中召回比例与“找足整组”的完全召回。强基线平均 F1 0.192，交集与差集常无法同时满足约束；合成模板、类别人口与标注的边界不能代表所有搜索。正式系统仍须分别校验候选和每条约束的原文证据。

### [AlignAtt](https://arxiv.org/pdf/2305.11408v1)

§§2–3、图 1–2、表 2：在离线训练的语音翻译模型上，当 token 的源注意力落在仍缺未来输入的最新区间时延迟输出。MuST-C 八语对的 LAAL–BLEU 曲线与 wait-k、LocalAgreement、EDAtt 比较；LAAL 的计算代价与分割设置不能泛化到其他部署，模型表中的外部数据也不全配平。这里不把 attention 的决策代理误成已验证的真实对齐。

### [SeeGULL](https://arxiv.org/pdf/2305.11840v1)

只采用 §§3.2、5.1 及图 4 的聚合结果：作者比较同一组英语候选在地区内标注者与北美标注者之间的一致程度；同批样本可因 rater 人口不同得到系统性不同的判断。冒犯程度的另一阶段只采北美人群，不支持全球校准；生成器、英语与标注招募限制覆盖，不从生成群体样本估现实发生率。Ch66 已明确评估结论受分布与评分者约束，本次不复制数据中的具体内容。

### [Recycle-and-Distill](https://arxiv.org/pdf/2305.11685v1)

Cross #357，联合日期核查见[日期原件](../_sources/daily-20230523/DISCOVERY.md#第三批证据和日期复算)。§§2–4、表 1–4：部分层沿用前层 attention map，从而省去其 Q/K 投影；同一声学教师下比较重用层序和 masked/unmasked 蒸馏目标。SUPERB 的 PER、WER 与说话者/语义任务并非总同向，表 2 的 MAC 不是测量延迟或质量承诺。蒸馏重新训练、历史输入和未查的执行路径需单列，不等 LLM decode 复用 KV。

### [Improving Multimodal Joint Variational Autoencoders through Normalizing Flows and Correlation Analysis](https://arxiv.org/pdf/2305.11832v1)

Cross #365，[同日官方 v1 论文页实际归档](https://web.archive.org/web/20230522065933id_/https://arxiv.org/abs/2305.11832)展示完整题摘、唯一 v1 与 PDF 链接，不用晚到的 DataCite 登记替代。§§3–5、表 1–3：按相关表示缩小共享后验，再用 flow 扩展条件分布表达，并由 product of experts 合并观测条件。MNIST/SVHN 及三模态数据用同标签配对，条件一致度、FID、似然和采样次数分别核；表有多次运行，仍不意味着任意语义配对、模态数或推理成本同样成立。原件不支持一般语言视觉融合的机制替换。

### [Discrete Unit Back-translation for Speech Translation](https://arxiv.org/pdf/2305.11411v1)

§§3–6、图 1、表 1/4/6：先以离线单位编码压缩语音，再从目标文本回译出单位序列供翻译训练；MuST-C/CoVoST-2 对比普通语音输入和不同伪序列/混合策略。表 6 直接比较离散和连续 HuBERT 输入，离散会失去语义信息，较好单位嵌入和合成可补一部分。训练合成、外部数据和单位生成有成本；不从翻译 BLEU 断言语音编码无损或同吞吐。

### [Attributable and Scalable Opinion Summarization](https://arxiv.org/pdf/2305.11603v1)

§§3–5、表 1/5/6：重复意见按离散表示频率聚合而非把所有评论串进上下文；生成段同时有相应编码可反查的原句。在 SPACE、AMASUM 单列自动分、人工判断和关闭部分组件的消融。频数和相同编码不能认定评论观点完全等价，所返回的证据也不认证生成句每个主张；规模受评论分布与域条件限制。

### [Syllable Discovery and Cross-Lingual Generalization in a Visually Grounded, Self-Supervised Speech Model](https://arxiv.org/pdf/2305.11435v1)

Cross #345，日期旁证见[原件](../_sources/daily-20230523/DISCOVERY.md#第三批证据和日期复算)。§§3–4、表 1–2：对视觉语音检索训练得到的表示和 HuBERT 式掩码表示施加相近的音节边界探针，在 SpokenCOCO 和未用于训练的 Estonian 切片报告分段精确率/召回。差异不能单由模型结构解释，但训练目标、语料/任务设置、无监督边界探针也不能全部拆开，不推所有语言都可由同一表示切分。未回放语音。

### [Language-Universal Phonetic Representation in Multilingual Speech Pretraining](https://arxiv.org/pdf/2305.11569v1)

Cross #352。§§2–4、表 2–5：在 MLS 的 HuBERT 预训练替换或混合 K-means、IPA 伪标签；表 3 针对固定语料条件比较不同教师标签，表 4 的 phone error 并不与每项下游 WER 成固定比例。训练教师、人工语言覆盖和目标样本规模有成本，以 ASR 对照为限，不认为全部时间对齐或非目标语库都得到替代。

### [Language-universal phonetic encoder for low-resource speech recognition](https://arxiv.org/pdf/2305.11576v1)

Cross #354。同作者同日但事件不同：本篇把 IPA 迁移用于 ASR encoder–decoder，并训练针对极低资源条件的适配器；不是上篇把教师音素改成 HuBERT 预训练目标。§§2–4、表 2–3 联合区分语言与域错配，报告 MLS 各语言 WER；外部 baseline 的 wav2letter++/ESPnet 和 CTC/混合目标不完全可比，未披露足以比较生产推理开销的证据。

### [Characterizing tradeoffs between teaching via language and demonstrations in multi-agent systems](https://arxiv.org/pdf/2305.11374v1)

§§2–4、图 3–5：以小型受训 teacher/student 的 signaling bandit 控制状态空间和教师能力。留出状态下，简单任务可从少量示教获益，任务变复杂时语言消息分支反超；当教师能力变化时不能保持同一优势。消息长度上限与示教数量各自固定，非等比特或预训练大模型的通用比较。只保留通信信号随环境复杂度变化的边界。

### [SPECTRA](https://arxiv.org/pdf/2305.11579v1)

§§3–4、图 2、表 1–2：从成对语音和转录给出字词的起止时间监督，使融合层学习时序对应，再以跨模态响应选择保留多轮信息。作者使用 Spotify100K 的 960 小时片段，分别移除跨模态预训练、时间位置目标或对话目标，评价五个数据集的情感、意图与状态预测。时戳来自转录管线，指标与监督人群各异，不说明对未见语言、实时解码或设备成本的净改善；不播放语音。

### [A Unified Prompt-Guided In-Context Inpainting Framework](https://arxiv.org/pdf/2305.11577v1)

§§3–5、图 2、表 1–6：统一参考图与目标遮盖区为同一输入，再用预训练 T2I 的去噪交互；MegaDepth 把匹配/掩码条件和 prompt 深度分开比较，Objaverse 新视角另报同训练设置重训的 Zero123 及 prompt、LoRA，不统称所有设置零训练。PSNR/相似度和感知对齐按任务划分，小可训练参数不免前向去噪和条件构造，也不了解真实交互延迟。

### [Writing your own book: A method for going from closed to open book QA](https://arxiv.org/pdf/2305.11334v1)

§§3–6、表 1–2：用树搜索生成候选上下文，整理后才给小模型回答，同一实验比较无上下文与自造上下文；仅使用作者的常识型问答聚合结果。表 1 由 text-davinci-003 评分，表 2 处理改写问题，未见对独立证据或整个采样计算预算的控制。新增做法把上下文生成和回答显式分开，但自造信息不是 RAG 的外部事实，多个同源样本也不是独立核验。

### [Federated Foundation Models](https://arxiv.org/pdf/2305.11414v1)

只采用一般训练证据 §§5.1–5.3、表 1–3：以 FedAvg 聚合十客户端，聚合后的中央模型再用单独公共数据适配；DistilBERT/RoBERTa 低样本拆分比较仅中央、仅联邦与组合。组合同时看不同监督人口，非配平通信量、总暴露或真实机构部署；没有隐私机制或安全保证证据，也不将分类试验当作大模型分布式吞吐。

### [CHBias: Bias Evaluation and Mitigation of Chinese Conversational Language Models](https://arxiv.org/pdf/2305.11262v1)

只读防御评估 §§3.4–5.4 和表 3–6 聚合数据：成对测试统计量、修改前后 CDial-GPT/EVA2.0 的对话质量指标及人工判读是三种观察，不能用其中一种代替另外两种。部分减偏方案对不同指标不一致，受数据收集、人评样本和语言人口约束，不由评估集结果推部署自然风险率。Ch66 已区分分布、评价协议和实测人群，未复述语料实例。

### [FedSMOO](https://arxiv.org/pdf/2305.11584v1)

§§3–5、表 1/3：局部更新用动态正则降低客户端漂移，同时约束全局较平坦区域的搜索。CIFAR-10/100 的 Dirichlet 与极端分割在相同轮数按准确率比较；表 3 另在 CIFAR-10 特定 split 以达到同一质量目标的估算传输比特比较，FedAvg 成本被归一化。不同本地梯度次数、客户端参与率、异质性与物理链路不可省略，不推出链路时间、普通大模型训练吞吐或无条件收敛。

## 5. 缺口与下一步

无本窗可执行待办。整日独立复核结果见 §6。

本窗终态保留项：Google/DeepMind 与 FAIR 历史出版目录日期层、Qwen/DeepSeek/Moonshot/Z.ai/ERNIE/MiniMax 机构历史日档中缺可裁本窗的官方发布原件；腾讯混元按用户要求不访问。已处理的 Atom、博客、Newsroom、确日 artifact、有效公告和单仓结果保留原范围。缺口部分不用于正面证据、Books 或无遗漏断言。只有拿到同机构当窗分页原件、具日期的作者正文或时间可核的版本档，才按 §2 对相应源定点重开；混元须先有用户解除暂停。

## 6. 复核

复核者：主协调（非本日报作者）

结论：通过

[整日独立回执](../_sources/daily-20230523/FINAL_INDEPENDENT.md)逐家族核了 56 项日期、版本、证据和 Books 处置，复核来源边界，按理由抽查排除及具名版本差额，而非逐篇审查原宽榜。Explicit Planning 已按 v2 表 4 和 §5.3 定点更正，未改公开日。四处实际写入核 [Ch29/Ch49/Ch78 POST](../_sources/daily-20230523/BOOKS_POST_INDEPENDENT.md) 和 [Ch76 POST](../_sources/daily-20230523/BOOKS_POST_RETRIEVAL_INDEPENDENT.md)。完成态单报告 V3 校验通过，不替代以上语义复核。
