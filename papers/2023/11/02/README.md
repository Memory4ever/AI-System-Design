# Daily Research — 2023-11-02

**规范：** V3
**窗口：** 2023-11-01 ～ 2023-11-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:16:00+08:00

## 1. 结论

首批经独立校准的两项原文证据提醒：更轻的去噪网络不等于在同等质量下省下同样比例的时间；更长的检索编码上限只有在额外位置带来任务信号时才有益。两点分别要用质量与计算边界、有效证据与索引成本去验证，不能用一个厂商数字归纳。

§3 列 47 个材料家族：32 个 arXiv 首版（其中若干只采用当窗确版的实证差额）、14 个有确切父子对照的实质修订、1 个 ChatGLM3 项目家族（同窗的已合并纠错与初次接口提案）。46 项采用，另有 1 项数学主张因可定位的引理条件冲突隔离。DeepShare 的窄增量已写入 Ch63 并通过独立写后；其余未改变 Books。703 是归档页的全 CS 分区行数，不是主题命中量或最终候选数。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)完整解析 1,457 条带 pubDate 并按北京时间筛窗，无本窗条目；站内模型、训练和系统查漏 | 已检查 | 只代表可用的公告切片，不证明当时 Research 其他渠道无遗漏 |
| SRC-ANTHROPIC | [官方 News 档](https://www.anthropic.com/news?subjects=alignment)近窗、11-01 峰会发言和 09-19 RSP 正文；发言非新研究证据 | 受阻 | News 已定点核对；Research 当窗 exact CDX 空，历史目录未恢复 |
| SRC-GOOGLE-AI | [Google Research 11 月博客档](https://research.google/blog/2023/11/)单页及 MetNet-3，后者属天气范围排除；[DeepMind Publications p.9](https://deepmind.google/research/publications/page/9/)限 10-30 至 11-02，RoboVQA 已找到 10-25 BJT 公开项目和匿名正文，arXiv 可限定 11-03 | 受阻 | 只证核心早已公开；11-01 目录标记是否曾伴随独有新版及同期目录完整性，仍缺原件 |
| SRC-META-AI | 官方人员及研究页 11-01 的 compositionality concurrence 条目，同稿 arXiv 通过官方时钟与 DOI 登记限定为 10-27 BJT | 受阻 | 当前仅复核具名事件和近窗入口，历史 Research exact CDX 空 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/)、官方仓主支限窗、[Release](https://github.com/QwenLM/Qwen/releases)、14B Chat 模型卡近窗及 Apsara 具名议程；通义千问 2.0 原公告为 10-31，11-01 具名议程不提供同范围新增机制 | 已检查 | 仅为主项目、模型卡和具名公告切片，不外推所有 API；详细入口与停止点见[续核](../_sources/daily-20231102/DISCOVERY.md#12-12-定点续核) |
| SRC-DEEPSEEK | [DeepSeek-Coder 项目](https://deepseekcoder.github.io/)、模型仓提交记录和 11-01 的确切卡 | 受阻 | 10-28 上传和 11-01 卡创建是 Git 时钟；未见证明此卡当时已公开的精确记录，见 §5 |
| SRC-MOONSHOT | [当前官方 Blog](https://platform.kimi.com/blog)读到页末 2024-05-29，补检官方域名的长上下文/模型主题 | 受阻 | 现行目录不含目标年份；需要同期官方旧公告和当窗目录 |
| SRC-TENCENT-HUNYUAN | 遵照用户授权继续暂停 | 受阻 | 本次未恢复、未检索，不称无命中；仅用户明确解除暂停才重开 |
| SRC-ZAI | [ChatGLM3 同期公开事件及确版](../_sources/daily-20231102/DISCOVERY.md#旧稿公众证据与当窗机构接口)：#93 本窗合并，#111 本窗提案，#116/#118 同一提案；前两项在同家族证据段区分 | 受阻 | GitHub 窗口事件与差分有原件；仍缺同期官方 Research 目录或具名发布 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)及 2023 论文接口按 `PublishDate`，US/en 实返 11 条；单项分页对照得未显示槽位分别位于降序首和升序末，已读 11 条无本窗 | 受阻 | 尚无未显示实体的实际日期或可核原件；记录[首尾页和游标实查](../_sources/daily-20231102/DISCOVERY.md#12-12-定点续核)，不称整个来源零命中 |
| SRC-BAIDU-ERNIE | [百度 10-17 年会原件](https://developer.baidu.com/article/detail.html?id=2143694)及 [Form 20-F p.93](https://ir.baidu.com/static-files/cd96c440-1fbc-4346-9d47-4248b2ef77c0#page=93)区分模型邀请发布与 11-01 付费公众开放 | 受阻 | 本窗已知是访问变化，无同期新技术证据；须带日期的技术档/接口差分才可补足，不报全量覆盖 |
| SRC-XIAOMI-MIMO | [官方 MiMo-7B 系列报告与代码](https://github.com/XiaomiMiMo/MiMo)可追溯公开记录为 2025，不将后成立的 MiMo 模型系列回拨到 2023 | 不适用 | 不外推至其他小米研究 |
| SRC-MINIMAX | [官方 Research Blog](https://www.minimax.io/blog)和近窗官域长上下文、abab、多模态查漏；[官方语音回顾](../_sources/daily-20231102/DISCOVERY.md#12-12-定点续核)只支持 2023 年 11 月的累计服务起点 | 受阻 | 未恢复同期技术目录或日级发布原件，不用月份填 11-01 |
| SRC-ARXIV | [同期 cs/new 原榜](https://web.archive.org/web/20231101064940id_/https://arxiv.org/list/cs/new)三分区一页至 #703；New #1–358、Cross #359–415 依约定主题做标题补检和具名切片，Replacement #416–703 按高信号对读相邻版 | 已检查 | 检查所列公告及主题范围，不证明全球首发或全部收录；具名版本、公开性和争议的外部保留见 §5 |
| SRC-OPENREVIEW | 只查已触发的具名 note；[首批 8 个线索](../_sources/daily-20231102/DISCOVERY.md#具名-openreview-日期恢复)中 7 个核到 `odate`；续用 title API 限具体题名/作者，分别核较早或较晚公开记录 | 受阻 | 部分具名编辑或早期附件端点 403，#177 未匹配同一 note ID；只恢复明确影响当窗差额的确版，不拿投稿截止或当前 PDF 推断公开时间 |
| 表外：[CIKM 2023 个性化生成工坊](https://sites.google.com/view/pgai2023/schedule) | 仅定位 #105 的 10-22 正式议程与当前论文链接 | 受阻 | 同题报告安排先于窗口；没有该报告当时的正文、幻灯或完整录制 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Beyond U: Making Diffusion Models Faster & Lighter](https://arxiv.org/abs/2310.20092v1) | 2023-11-01 | 保留 DDPM 的目标，替换去噪骨架，观察每次去噪开销与质量最优步数的联合变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有局部骨架取舍，未证等质量端到端收益 |
| [Jina Embeddings 2: 8192-Token General-Purpose Text Embeddings for Long Documents](https://arxiv.org/abs/2310.19923v1) | 2023-11-01 | 同一编码模型的截断长度扰动给出检索与聚类相反案例，将输入能力与下游证据位置分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史对照可说明边界，未测完整分块/索引/服务替代 |
| [FollowBench: A Multi-level Fine-grained Constraints Following Benchmark for Large Language Models](https://arxiv.org/abs/2310.20410v1) | 2023-11-01 | 同一指令逐步增加约束，比较全满足、部分满足和约束类型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是局部基准与 judge 对照，不是可移植的放行阈值 |
| [LLMs may Dominate Information Access: Neural Retrievers are Biased Towards LLM-Generated Texts](https://arxiv.org/abs/2310.20501v1) | 2023-11-01 | 对固定混合候选，测出来源偏向可由排序阶段反转，要求按阶段和来源诊断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：支持条件切片，不支持按作者来源当质量真值 |
| [Learning From Mistakes Makes LLM Better Reasoner](https://arxiv.org/abs/2310.20689v1) | 2023-11-01 | 同样例预算下替换部分正确轨迹为带解释的纠错样例，可检验监督信息而不只比较更多数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定样例数的历史证据，不是在线自我纠错机制 |
| [DPOK: Reinforcement Learning for Fine-tuning Text-to-Image Diffusion Models](https://arxiv.org/abs/2305.16381v2) | 2023-11-01 | 重要修订 v2：从 4 prompts 对照扩展到 104/183 训练提示并引入值基线；不重复评分 | 深入完成 | 仅报告：训练提示上的评分器结果及值基线局部对比，不改生成器机制或泛化判断 |
| [Faith and Fate: Limits of Transformers on Compositionality](https://arxiv.org/abs/2305.18654v3) | 2023-11-01 | 重要修订 v3：新增对乘法组合 OOD 是否可由延长训练改善的反证；不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 的组合外推检验](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验)不以训练支持或短局部成功代替 OOD 试验 |
| [Fine-Tuning Language Models with Just Forward Passes](https://arxiv.org/abs/2305.17333v2) | 2023-11-01 | 重要修订 v2：在内存对照之外披露同模型配置下的每步延迟、收敛步数与 GPU 工时分离；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 的前向查询与完整训练预算](../../../../books/part-04-training-system/29-sft.md#full-fine-tuning-与-parameter-efficient-adaptation)已明确少状态需独立验收质量与完整用时 |
| [Unlimiformer: Long-Range Transformers with Unlimited Length Input](https://arxiv.org/abs/2305.01625v3) | 2023-11-01 | 重要修订 v3：增加跨层共享索引的实际内存对照，从全局总成本分离跨层边际增量；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态) 已分共同索引、各层投影和历史总容量。 |
| [OpenAssistant Conversations - Democratizing Large Language Model Alignment](https://arxiv.org/abs/2304.07327v2) | 2023-11-01 | 重要修订 v2：原计划中的 RLHF 增加实测，并保留训练组合在不同评估下的收益反转；不重复评分 | 深入完成 | 仅报告：有实测对照但不识别配比或 RLHF 的独立因果作用，不改长期训练决策 |
| [EvalPlus v3](https://arxiv.org/html/2305.01210v3) | 2023-11-01 | 重要修订：在新增代码模型对照中，扩充功能测试使原排名反转；不重复评分 | 深入完成 | 仅报告：只限定被测模型和固定功能测试协议。 |
| [ToolkenGPT v3](https://arxiv.org/html/2305.11554v3) | 2023-11-01 | 重要修订：比较冻结模型新增工具向量与 LoRA 的准确率及不同训练资源；不重复评分 | 深入完成 | 仅报告：测量条件不匹配，不能得到等质量净费用或执行保证。 |
| [ALCE v2](https://arxiv.org/html/2305.14627v2) | 2023-11-01 | 重要修订：固定检索结果对比两套生成与引用流程，流畅度可与正确性、引用召回相反；不重复评分 | 深入完成 | 仅报告：系统配方比较，不是生成器或 PostCite 单因素消融。 |
| [BIG-bench Extrapolation v2](https://arxiv.org/html/2305.14947v2) | 2023-11-01 | 重要修订：拆开纯模型规模外推与使用少量目标分布发现、选择的比较；不重复评分 | 深入完成 | 仅报告：限定 BIG-bench 与被留出模型，不把目标可见时的高拟合当纯外推。 |
| [Generative Evaluation Metrics v2](https://arxiv.org/html/2306.04675v2) | 2023-11-01 | 重要修订：用不同特征编码器检查稀有真实样本是否被误判，暴露特征和样本选择的影响；不重复评分 | 深入完成 | 仅报告：限定本轮真假判断和经过筛选的图像，不改写一般多样性度量。 |
| [InCA / Open-InCA v2](https://arxiv.org/html/2303.04105v2#A1) | 2023-11-01 | 重要修订：从冻结 backbone 的并行适配增补到按类别独立扩展读出口，隔离不能从 softmax 继承；不重复评分 | 深入完成 | 仅报告：限视觉分类和固定共享读出，不提出新的 LoRA 或在线多租户约束。 |
| [Table-to-Text v2](https://arxiv.org/html/2305.14987v2#S4) | 2023-11-01 | 重要修订：在无指定问题的表格洞见外增设查询条件，分开事实忠实分、答案正确与匹配指标；不重复评分 | 深入完成 | 仅报告：局部阅读口径，不推广为表格 Agent 或终局正确率代理。 |
| [Learning Transformer Programs v2](https://arxiv.org/html/2306.01128v2#A3.SS3) | 2023-11-01 | 重要修订：固定已知可行的程序结构，只改变部分初始读口，展示表达存在不等于可从随机参数找到；不重复评分 | 深入完成 | 仅报告：特定离散模型与 Reverse 任务；不改写 Ch4 的通用优化结论。 |
| [Propagating Knowledge Updates v2](https://arxiv.org/html/2306.09306v2#S7.SS3) | 2023-11-01 | 重要修订：对反事实替换另比目标命中、释义与邻域保持，区别于原先注入新实体；不重复评分 | 深入完成 | 仅报告：局部编辑验收的三轴反例，不提供修改真实知识或安全声明的操作。 |
| [CapsFusion: Rethinking Image-Text Data at Scale v1](https://arxiv.org/html/2310.20550v1) | 2023-11-01 | 同图像比较 raw、普通合成、混合与样本内字幕融合，给出随样本量增长的不同走向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限图文数据配方的对照，不把样本数收益或探测指标改写成普遍知识保真和总成本。 |
| [ChatGLM3 的 11-01 工程事件](https://github.com/zai-org/ChatGLM3/pull/93) | 2023-11-01 | 同一家族两种公开事件，分别暴露停止生成与向调用方返回定义明确的错误是两件事，以及同一调用在流式/非流式的表示并不必然相同；各 2 + 2 + 1 = 5，家族不相加 | 深入完成 | 仅报告：局部纠错与未当日并入的接口提案，证据不到协议兼容性、服务可靠性或权限。 |
| [The Expressibility of Polynomial based Attention Scheme](https://arxiv.org/html/2310.20051v1) | 2023-11-01 | 对固定构造的读出，提出幂次决定单个尖峰能否在归一化后被识别；2 + 1 + 2 = 5 | 争议 | 暂缓：确版高次数证明的条件引用冲突，见 §5；不以此支持模型或近似后端选择。 |
| [GAR-meets-RAG Paradigm for Zero-Shot Information Retrieval](https://arxiv.org/html/2310.20158v1) | 2023-11-01 | 回传检索片段做下一轮 query 改写，并单独消融末端重排，分开召回收益和排序质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限检索任务和实查负载，不将改写循环升级为普遍端到端答案质量/净成本结论。 |
| [Do large language models solve verbal analogies like children do?](https://arxiv.org/pdf/2310.20384v1) | 2023-11-01 | 仅收确版 GPT-3/XLM-V 的关系去除和干扰项分层对照，不把更早同题公开的联想现象当新发现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留受控评价的局部反例，不作认知机制或年龄类比。 |
| [Increasing The Performance of Cognitively Inspired Data-Efficient Language Models via Implicit Structure Building](https://arxiv.org/html/2310.20589v1) | 2023-11-01 | 低语料小模型把结构解析模块放在编码器前或中间，报告由接入位置和任务切片决定的不同方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限结构先验反例，不从单一评测或一次设置改通用预训练架构。 |
| [Herd: Using multiple, smaller LLMs to match the performances of proprietary, large LLMs via an intelligent composer](https://arxiv.org/html/2310.19902v1) | 2023-11-01 | 对同一模型池分开报告事后选最优和实际预测路由，量出覆盖潜力不能直接交付；2 + 2 + 2 = 6 | 标准完成 | 仅报告：MMLU 子集上的编排误差，不改写服务成本或普遍模型选择。 |
| [Automatic Evaluation of Generative Models with Instruction Tuning](https://arxiv.org/html/2310.20072v1) | 2023-11-01 | 让评判器缺席目标评价任务，再比较用全部其余任务或语义有关的其余任务训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留跨准则反退及局部增益，不能由指令覆盖推出通用评价。 |
| [Improving Prompt Tuning with Learned Prompting Layers](https://arxiv.org/html/2310.20127v1) | 2023-11-01 | 将软提示位置从固定超参改成门控学习，并在相近可训参数时比较层数和迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类设置的训练结构对照，未证整体调优成本或跨底模位置可直接复用。 |
| [DivKnowQA: Assessing the Reasoning Ability of LLMs via Open-Domain Question Answering over Knowledge Base and Text](https://arxiv.org/html/2310.20170v1) | 2023-11-01 | 用仅替换一条证据路或两条都替换的模型对照，区分结构化知识、自由文本和生成器的剩余瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工构造的特定双源任务，不外推工具适合性或净收益。 |
| [Class Incremental Learning with Pre-trained Vision-Language Models](https://arxiv.org/html/2310.20348v1) | 2023-11-01 | 冻结 CLIP 配小适配器仍会随任务漂移，保留上一任务部分权重时出现保持与适配的非单调取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限类别增量和单套保留率实验，不外推任意在线更新。 |
| [Battle of the Backbones](https://arxiv.org/html/2310.19909v1#S5) | 2023-11-01 | 在公开视觉 checkpoint 比较中，限制架构或数据规模后，预训练监督方式的相对名次随下游任务而变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用来识别 checkpoint 选择的混杂，不是训练预算配平后的因果结论。 |
| [PolyThrottle: Energy-efficient Neural Network Inference on Edge Devices](https://arxiv.org/html/2310.19991v1) | 2023-11-01 | 将联合频率搜索与在线共置分开；在同一到达轨迹下测到缩小 batch、分时安排微调可缓和但不能消除 SLO 违约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持 Jetson 局部控制分支，不据此改数据中心调度或承诺通用节能。 |
| [Interactive Multi-fidelity Learning for Cost-effective Adaptation of Language Model with Sparse Human Supervision](https://arxiv.org/html/2310.20153v1) | 2023-11-01 | 总标注条数固定时，改变人工占比会同时改变示例库与后续选样，精度不能按廉价标签数线性替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本轮只有局部标注编排与配比反证，不改通用数据裁决流程或成本口径。 |
| [Efficient Bayesian Learning Curve Extrapolation using Prior-Data Fitted Networks](https://arxiv.org/html/2310.20447v1) | 2023-11-01 | 将贝叶斯曲线预测的计算前移，发现曲线先验形状不合时，快速后验仍会误导不可恢复的早停；2 + 2 + 3 = 7 | 深入完成 | 仅报告：保留局部历史回放与作者勘误；不当作 LLM 训练上线的停止条件或可复现实装凭据。 |
| [Stereotypes in Stable Diffusion](https://arxiv.org/pdf/2310.19981v1) | 2023-11-01 | 以无属性提示对照指定属性的输出，辅以人工相似性抽核，发现通用描述不等于人口中性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：使用有限样本的防御性评估，不把嵌入或相似判断当人口真值。 |
| [Scaling Riemannian Diffusion Models](https://arxiv.org/html/2310.20030v1#S5.SS3) | 2023-11-01 | 在冻结视觉编码器下，对比同一球面向量的原检测与几何密度读出，暴露表示位置和读出方式的交互；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限视觉 OOD 切片，不把近似目标与良好下游读出直接等同。 |
| [GG-LLM: Geometrically Grounding Large Language Models for Zero-shot Human Activity Forecasting](https://arxiv.org/html/2310.20034v1) | 2023-11-01 | 以同一张语义地图把文本预测绑定到房间，再比较拒绝明显冲突与单纯最小化代理量的覆盖代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限仿真中的代理目标反证，不证明安全或真实执行。 |
| [Making Large Language Models Better Data Creators](https://arxiv.org/pdf/2310.20111v1) | 2023-11-01 | 只收论文在同训练样例数下的非生医 ID/OOD 与采样策略对照，不重算已在仓稿描述的框架；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留反向对照，不用历史生成费或选优结果替代验证和总成本。 |
| [Network Contention-Aware Cluster Scheduling with Reinforcement Learning](https://arxiv.org/html/2310.20209v1#S6) | 2023-11-01 | 只收确版分通信强度的对照：普通/中/重负载与低通信负载下，共置敏感性策略的价值不同；2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 拓扑内通信](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)已落稿并完成独立写后复核。 |
| [Enhancing the Spatial Awareness Capability of Multi-Modal Large Language Model](https://arxiv.org/pdf/2310.20357v1#page=6) | 2023-11-01 | 在同一视觉语言底模上拆开显式几何输入、场景图及合用，观测不同 benchmark 的组合差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定提示侧的位置信息，不把组合得分当输出中间表示或通用空间能力。 |
| [Res-Tuning: A Flexible and Efficient Tuning Paradigm via Unbinding Tuner from Backbone](https://arxiv.org/html/2310.19859v1#S4.SS3) | 2023-11-01 | 仅收 v1 固定输入的多任务前向复用对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 Ch30 区分权重与执行共享，受测图像任务不新增 LLM Serving 假设。 |
| [Unlearn What You Want to Forget: Efficient Unlearning for LLMs](https://arxiv.org/pdf/2310.20150v1#page=7) | 2023-11-01 | 只收 v1 连续合并与重训时保留集和测试集指标不一致的防御性评价对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保持能力、移除验证和隐私保障不能互代，不提供操作配方。 |
| [GOPlan: Goal-conditioned Offline Reinforcement Learning by Planning with Learned Models](https://arxiv.org/html/2310.20025v1) | 2023-11-01 | 以同轨迹与跨轨迹目标分别提出想象数据，用模型分歧筛选，再比较小与正常离线数据预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：规划、数据选择、先验同时变，不能由基准表证明单支正确或安全。 |
| [Dropout Strategy in Reinforcement Learning: Limiting the Surrogate Objective Variance in Policy Optimization Methods](https://arxiv.org/pdf/2310.20380v1#page=7) | 2023-11-01 | 复用行为策略数据时按样本贡献筛选，不同游戏的回报可正可负，且同文叙述与表不完全一致；2 + 2 + 2 = 6 | 深入完成 | 仅报告：依原表限制短基准的证据，不把样本筛选、裁剪、梯度方差和在线对齐能力混同。 |
| [SemanticBoost: Elevating Motion Generation with Augmented Textual Cues](https://arxiv.org/pdf/2310.20323v1#page=8) | 2023-11-01 | 在同一运动去噪架构上分离细粒度描述增强，度量骨骼局部可控性，不仅排名整体运动质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限人体运动数据与代理量，不推出通用生成条件或真实动作有效性。 |
| [Language Guided Visual Question Answering](https://arxiv.org/html/2310.20159v1#S4) | 2023-11-01 | 把单路结构文本和合并辅助输入分别对 CLIP、BLIP-2 做切片，发现同一视觉引导并非对两个消费者同时有利；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留辅助证据接口的有限反例，不签提示越长越好或质量无条件提升。 |
| [Causal Interpretation of Self-Attention in Pre-Trained Transformers](https://arxiv.org/html/2310.20307v1#S4) | 2023-11-01 | 对比原始权重排序与条件关联图提出的解释集合，并区分有限模型诊断与生成数据的因果识别；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只保实测读出，拒绝将协方差近似和较短解释集当作因果证明。 |

## 4. 证据与知识整合

### [Beyond U: Making Diffusion Models Faster & Lighter](https://arxiv.org/abs/2310.20092v1)

DDPM 的推理成本既取决于采样迭代次数，也取决于每次去噪的网络开销。[v1 正文](https://arxiv.org/pdf/2310.20092v1) §2 式 (1)–(4) 用含连续动力学块的 cU-Net 替代标准 U-Net 输出，保留外部 DDPM 逆向过程；不是把反向采样器直接换成连续时间求解器。表 2 将两骨架的计算量列为 7.21 与 2.90 GFLOPs，图 4 支持 cU-Net 约用基线四分之一参数，两者不可互换。表 1 则对 MNIST、CelebA、LSUN Church 各自选 FID 较好的步数；CelebA 的 FID 从 19.75 变为 21.44，同时步数从 100 降到 80。因此不能由耗时差识别同质量、同采样预算的骨架收益，也不能把表 2 复述为摘要的「30% FLOPs」。v1 未把运行硬件、数值精度/量化、batch、并发或 SLO 绑定到该表（`Not Disclosed`）；LLM 输入输出 token 长度不适用。最小结论是资源更轻的局部实现与有限图像生成的质量取舍，不改变 `MULTIMODAL-GENERATIVE-PARADIGMS` 的长期方案选择。

### [Jina Embeddings 2: 8192-Token General-Purpose Text Embeddings for Long Documents](https://arxiv.org/abs/2310.19923v1)

[10-25 原始发布](https://jina.ai/news/jina-ai-launches-worlds-first-open-source-8k-text-embedding-rivaling-openai/)和[同期固定模型卡](https://huggingface.co/jinaai/jina-embeddings-v2-base-en/blob/35180da371360580f794d8ceaf09f2f41769eda3/README.md)已披露长输入支持和双向 ALiBi；不是 11-01 的新机制。[v1 正文](https://arxiv.org/html/2310.19923v1) §4.1/§5 用双向距离偏置并以不超过 512 token 的文本做嵌入训练，新增证据在 §6.2.2 图 9：保持模型，改 tokenizer 的截断上限，比较检索 nDCG@10 和聚类 V-measure。长文本中的任务相关证据不集中在开头时，NarrativeQA 受益明显；BigPatent 聚类也有改善，而 WikiCities 多数设置反而略差。跨模型对照还受原生上限和评估配置影响，不能把差值归因于 ALiBi。与 `AGENT-RAG` 有关的是信息粒度与定位，不是「支持 8K 就能取消 chunk」；没有等质量索引总成本或在线延迟证据。保留论文级边界，仅报告，不改书。

### [FollowBench: A Multi-level Fine-grained Constraints Following Benchmark for Large Language Models](https://arxiv.org/abs/2310.20410v1)

原先的一次整体打分不能分清「违反一条硬约束」和「总体观感不好」。[v1 正文](https://arxiv.org/html/2310.20410v1) §2–3 对同一初始指令逐级加一条约束，并以逐项检查同时计 HSR（全满足）和 SSR（部分满足比例）。§4.2 表 2 中 GPT-4 的 L5 分别为 62.4% 和 73.3%；L4 比 L3 高，层数不是严格单调的难度真值，也不能将该级数当普遍能力上限。§5.1 表 3 在需用 LLM judge 的 100 例上，对三位专家的多数判断，逐项配合增量历史的提示为 88%，去掉增量历史为 79%，将总体质量提示二值化为 67%；不是整榜人审，也未计生产评估成本。`PLATFORM-EVALUATION-SYSTEM` 将硬门和指标切片分开，本例只为保留全满足与分项诊断的区别，不采用阈值或排名。

### [LLMs may Dominate Information Access: Neural Retrievers are Biased Towards LLM-Generated Texts](https://arxiv.org/abs/2310.20501v1)

区别「不同来源的召回机会」和「进入同一候选集合后的顺序」。[v1 正文](https://arxiv.org/pdf/2310.20501v1) §3.4 表 5 在 SciFact+AIGC 的人工文本与 Llama2 生成文本混合集上，BM25 top-100 不变：人工/生成的 nDCG@1 从 BM25 的 26.7/21.0 到 +monoT5 的 19.7/39.7；表 6 换 ChatGPT 生成语料，BM25 起点持平 24.3/24.3，+monoT5 为 21.3/39.3。生成文本由原文派生，复用相关性判定不等于内容完全等价；长度、表达、语义遗漏与评价都可能影响结果。压缩只作假说；不是线上流量、下游答案质量、污染或单独由 pretraining 所致的证据。按 `AGENT-RAG` 保留分阶段与来源的审计建议，不由来源标签代替相关性和可信度判断。未比较线上延迟、运行配置或增量重排费用。

### [Learning From Mistakes Makes LLM Better Reasoner](https://arxiv.org/abs/2310.20689v1)

[v1 正文](https://arxiv.org/html/2310.20689v1) §3 把错误位置、解释与修正作为教师给出的训练监督；学生并非推理时重新调用教师。§4.1–4.2，Table 1 的增强组样例更多；真正控制样例数的是 GSM8K Fig. 3：32,421 条纯 CoT 对 19,898 条 CoT 加 12,523 条纠错，区别于 44,944 条全量组。较大的若干底模仍获益，LLaMA-2-7B 等样例组接近纯 CoT。论文用 QLoRA、batch 96、2,000 步，Table 1 平均同组排名前三的 checkpoint，不是三次独立训练；等例数不等 token、教师生成成本或数据分布。末答案过滤不验证每条中间推导；效果证据只在所测数学任务，不能自动推及在线自纠或预算不变。`TRAIN-SFT` 已保留监督对象与推理时行为的区别；此处不新增训练配方。

### [DPOK: Reinforcement Learning for Fine-tuning Text-to-Image Diffusion Models](https://arxiv.org/abs/2305.16381v2)

对读 [v1](https://arxiv.org/html/2305.16381v1) 与 [本窗 v2](https://arxiv.org/html/2305.16381v2) §5.5 和表 1。v1 并非只有单提示：它已对 4 条提示做联合训练，评估同时列出原模型、SFT 和 RL。v2 将提示扩展为 104 个 MS-CoCo 与 183 个 Drawbench，每题 30 张图，并引入 value function；新表只比较原模型和 RL，不能把 v1 的 SFT 对照移植到新设置。附录 A.5 从轨迹的终点奖励减去以当前噪声状态和提示为条件的值基线；其有/无基线对照限于图 6–7 的实验。附录 E.3 同时调整采样 batch、KL 权重并拉长至 50,000 个在线样本，所以不能将表 1 变化全归因于基线。评估在训练使用的两组 prompts 上量 ImageReward 与审美代理；E.2 的 unseen 图像仅是定性例子。暂不把本修订写成等费用更强、人工对齐或泛化的证据。

### [Faith and Fate: Limits of Transformers on Compositionality](https://arxiv.org/abs/2305.18654v3)

[v2](https://arxiv.org/html/2305.18654v2)已有显式中间步骤与 OOD 反证；[本窗 v3](https://arxiv.org/html/2305.18654v3) §3.1 图 4 增设长训对照，才是本次事件。GPT-3 乘法问答与 scratchpad 两套训练各自超过 ID 平台，分别跑 420K 与 30K 步，未观察到乘法 OOD 改善。不能横比两个预算得到训练速率，也不能否定所有模型、正则化和任务上的 grokking；当下只用来辨别「同设置继续跑」与「换数据或结构以覆盖未见组合」。Ch8 已用受控最短路径分开局部成功、训练支持及组合外推，新增算术反证不改变该判断；结论待独立复核。

### [Fine-Tuning Language Models with Just Forward Passes](https://arxiv.org/abs/2305.17333v2)

[v1](https://arxiv.org/html/2305.17333v1)已有原位前向扰动和内存对比；[v2](https://arxiv.org/html/2305.17333v2) §3.4/F.6 表 23 在 MultiRC 上报告 OPT-30B 的 A100 80GB 测量：MeZO batch 16/1 卡为 5.896 秒/步，FSDP FT batch 8/8 卡为 45.608 秒/步，均值来自 100 步；同 batch 8 的 MeZO 另列 4.267 秒/步，不混用。按作者约 32 倍步数与主配置复算，GPU 工时约为 FT 的 0.52 倍，但墙钟约为 4.14 倍；这是推算，不是复现达标全程，不把未对齐的 batch 和通信瓶颈归因于算法本身。§2.2、附录 D 的前向自动微分及 B.5 单点估计不继承主表数字。Ch29 已明确区分更少反向状态、更高前向支出与完整训练时间，不将一张历史配置的工时比写为一般结论；待独立终核。

### [Unlimiformer: Long-Range Transformers with Unlimited Length Input](https://arxiv.org/abs/2305.01625v3)

[v2](https://arxiv.org/html/2305.01625v2)附录 D 表 6 的 GPU 时间对照原样进入 [v3](https://arxiv.org/html/2305.01625v3)表 7，不能当成本窗新结果。新增表 8 显示 BART 从 1 层到 6 层使用 Unlimiformer 时内存约 7.32–7.36 GB，0 层为 1.61 GB；后者只编码 1,024 token，而前者编码全文。共享索引削弱了索引成本随使用层数增长的压力，不等于输入越长也不增加内存、不会漏检或可接任意模型。v3 摘要的 LLaMA-2 代码支持另属制品主张，不由 BART 表提供质量及运行证据。Ch22 已用跨层共享索引和各层投影的对照区分更低的重复状态成本与仍随历史增长的索引/表示，本次不改书；两个方法选择粒度不同，不称实现等价。

### [OpenAssistant Conversations - Democratizing Large Language Model Alignment](https://arxiv.org/abs/2304.07327v2)

[v1](https://arxiv.org/html/2304.07327v1) §6 以 Pythia-12B 的用户偏好研究为主，LLaMA-30B 的 RLHF 仍是计划；[本窗 v2](https://arxiv.org/html/2304.07327v2) §6.1/表 1 新列正式的多个自动指标及 Falcon-40B 的 top1/mix。Falcon 混合组在 OAIE 与 HumanEval 更高，但 VEL 更低；LLaMA-30B 的两个发布 checkpoint 同样不是每一项随 RLHF 同向提升。附录 H 不支持将配比、数据量、训练设置等因素拆开归因；表中的较大 LLaMA baseline 不等于逐项同规模控制。两版 §4 的总消息/树/完整树/合成消息计量一致，附录 D 新披露过滤与剩余污染不能当新数据集版本。只收这次新增证据，不为既有生成模型或 artifact 补造本日报发布日期。

### [EvalPlus v3](https://arxiv.org/html/2305.01210v3)

[v2](https://arxiv.org/html/2305.01210v2) 已有扩充测试的方案。v3 Table 3 的同一贪心 `pass@1*` 口径：原测试 ChatGPT/WizardCoder-CodeLlama/Phind-CodeLlama 为 73.2/73.2/71.3，增加测试后为 63.4/64.6/67.1。只采用正常功能测试在相同输出上改变比较的结果，不把这几组数字当采样 `pass@1`、彻底正确或实际使用时的成功率。

### [ToolkenGPT v3](https://arxiv.org/html/2305.11554v3)

[v2](https://arxiv.org/html/2305.11554v2) 已定义冻结底模与新增工具向量。v3 Table 4 的 LLaMA-7B/FuncQA 中，工具向量单跳/多跳 0.55/0.06，低于 LoRA 的 0.62/0.07；训练分别 1×RTX 3090 2 分钟、8×A100 80GB 40 分钟。不是等硬件或等质量倍率，也不是工具注册和执行权限的证据。

### [ALCE v2](https://arxiv.org/html/2305.14627v2)

[v1](https://arxiv.org/html/2305.14627v1) 已有流畅性、正确性与引用三轴。v2 Appendix G.4 Tables 17–18 在相同 top-5 GTR 段落比较 FiD+PostCite 和 ChatGPT；ASQA 上 FiD 的 MAUVE 75.8 高于 66.6，EM recall 为 28.4 对 40.4，引用召回 58.1 对 73.6。ELI5 的 MAUVE 也反向。训练数据、骨架与提示同时不同，不能单独归给微调或后加引用。

### [BIG-bench Extrapolation v2](https://arxiv.org/html/2305.14947v2)

[v1](https://arxiv.org/html/2305.14947v1) 的可预测性主张不重复计入，v2 Appendix C.3 Table 4 另将目标样本的可见性拆开。留出 PaLM 535B 的纯外推 \(R^2\) 为 0.1535，把目标分布 10% 用作开发或训练分别为 0.5731、0.6789；留出 3-shot 的纯外推却是 0.9297。只用来区分用户真正要估的外推任务和已经看过目标样本的选择；不据一个规模留出预测任何大模型。

### [Generative Evaluation Metrics v2](https://arxiv.org/html/2306.04675v2)

[v1](https://arxiv.org/html/2306.04675v1) 的低维收缩/记忆实验已存在。v2 Appendix D.5 Table 11 比较 Inception、DINOv2 特征中的图像稀有度与人类把真图判假的比例，各数据集 2,000 张真图、人均口径为每图平均约 13 次判断。稀有度只对 encoder 定义的 on-manifold 子集计算；删除最常被判假的 6% 后，LSUN Bedroom 近零，但 CIFAR-10/Inception 仍为 0.216。删除难例不能证明原评估无偏，也不把结果变成对所有生成器的评价保证。

### [InCA / Open-InCA v2](https://arxiv.org/html/2303.04105v2#A1)

[v1 §§3–4](https://arxiv.org/html/2303.04105v1#S3)已冻结底座、共享中间激活并训练各适配器。v2 Appendix A 证的是新增类别接口：共享 cross-attention/LN 不变，每类的 query 与读出可分别扩展；同一个分类 softmax 仍通过分母耦合，换 sigmoid/BCE 才可分解训练损失。这不保证加入新类后全类 argmax 不变。Table 5 的 CIFAR-100 十段试验分报平均准确与遗忘；Table 6 的 Aircrafts Top-1 error，完整 Open-InCA 18.1%，只训练类别 query 与其分类读出为 38.6%，线性探针为 50.6%。保留隔离与容量取舍，不跨模型或训练设置合并。Ch30 的冻结底座与执行共享已有承载，视觉分类分支不另入 Books。

### [Table-to-Text v2](https://arxiv.org/html/2305.14987v2#S4)

[v1 §2](https://arxiv.org/html/2305.14987v1#S2)只以 LogicNLG 分析表格洞见、事实忠实评判及反馈；v2 §§2、4.1 增加按推理类型约束的洞见与带问题的生成。F2WTQ 全测试集 4,344 项；Table 8 采用的是同 2-shot CoT 下的 LLaMA2-70B-chat/GPT-3.5 两行，作者仓对应两份输出各 500 个且 ID 一致，不能把全测试集当这组结果的分母。TAPAS-Acc 分别 75.8/73.6，而短答案 Accuracy 43.2/58.6，说明两类量尺的排序可反向；TAPAS 是自动代理，此处不是微调、显著性或开放域正确性的证据。Ch66 已区分量尺、参考和消费目的，保新增人口对照为报告证据。

### [Learning Transformer Programs v2](https://arxiv.org/html/2306.01128v2#A3.SS3)

[v1 §4.2、附录 C.1](https://arxiv.org/html/2306.01128v1)已有 RASP 对照和长序列失败；v2 Appendix C.3/Table 5 在 Reverse 的词表和最大长度均为 16 时，按子模块给一部分已知可行解的初值，剩余参数随机并训练 100 epochs。三种子全随机的逐 token 准确率 23.2/23.6/24.1，按已知方案给所有列初值为 99.9/99.9/80.8；只撤第二层注意力的变量读口为 17.1/13.7/20.2。仍随机的内部 MLP/分类器都不因此自动正确。该任务和参数化只支持「有可行表示」和「有限优化能找到」不等价；不能据局部初始化对照给通用自回归计算解释或理论结论。已有 Ch4 的优化约束，不另增书段。

### [Propagating Knowledge Updates v2](https://arxiv.org/html/2306.09306v2#S7.SS3)

[v1 §7/Fig. 4](https://arxiv.org/html/2306.09306v1#S7)已有 10～150 实体及 GPT-Neo 保持性反例，不重报规模。v2 §7.3/Table 5 的 150 项 CounterFact 子样本、GPT2-XL 条件下，蒸馏的目标替换/释义/邻域分为 79.3/68.0/22.8，普通 FT 为 100.0/92.0/10.5。邻域分比较带前缀的邻域题上两个对象的相对概率，不等于未编辑输出不变。综合分是三项的调和平均，不替代分项指标与原能力检验。此结果不证明可安全更新事实库或普遍保持旧能力，不写 Books。

### [CapsFusion: Rethinking Image-Text Data at Scale v1](https://arxiv.org/html/2310.20550v1)

§3 用原始 alt-text 与合成看图描述在同一条样本内做融合，再用教师改写的数据微调 13B 模型接管批量生成。§4.1–4.4、表 1 在相同一批 LAION-COCO 图像、冻结 LLaMA-2-7B 与 EVA-01-CLIP-g、只训练连接器的 setup 中比较不同 caption。COCO CIDEr 上，10M 至 100M 的合成字幕组从 102.5 下降至 96.9，融合组从 107.7 上升至 115.7；TextCaps 的普通合成组并非同方向。§4.7 表 5 在另一个解冻设置里，融合组 MMLU 的 44.1 仍低于初始 LLaMA-2-7B 的 45.78。输入 caption 长度与信息共同改变，不能把差异只归给知识细节。图 7 计见过的样本，§3 的大规模改写本身约花 128 张 A100 40GB、12 天；未作等设备、等质量总成本对照，训练的数值精度按现有对照未披露，在线并发与 SLO 不适用。对应 `TRAIN-DATA` 中区分来源、配方和下游证据的判断，只保留历史多模态切片；不以等样本代替等成本或证明通用知识保真。[官方项目](https://github.com/baaivision/CapsFusion#-news)所列后续模型、代码与数据开放不计本窗。

同版配置有冲突：上文的 7B 准确对应 v1 §4.1 自述与表 5 的原底模行，不能当唯一可复现配置；§8 的 Table 6 把字幕融合器初始化为 LLaMA-2-13B，Table 7 又将 **LMM 对照**的 “Model init” 写成 LLaMA-2-13B。保留表内比较与涉及的原文分歧，不自行把 Table 7 改作 7B 或替任一配置签复现。

### [ChatGLM3 的 11-01 工程事件](https://github.com/zai-org/ChatGLM3/pull/93)

按[同期可见事件和固定源码](../_sources/daily-20231102/DISCOVERY.md#旧稿公众证据与当窗机构接口)拆分。同窗合并的 #93 在达到序列上限后不再继续当前生成路径，但合并结果没有定义调用者可依赖的客户端错误和恢复契约；不从这一分支推断整体可用性或 HTTP 行为。另一个 [#111](https://github.com/zai-org/ChatGLM3/pull/111)只记录首次公开提案：父版已有非流式的 `message.content` 序列化；公开提案的差额是流式 choice 的结果及 finish reason，以及非流式解析失败时的回退处理。不能据此说当日已部署、两类客户端等价，或证明工具执行和授权正确。#116/#118 固定头、基提交和补丁一致，首个当日提案、次日合并分开，适配展示不再立一个机制候选。对 `PLATFORM-GATEWAY` 和 `AGENT-TOOL-CALLING` 的一般边界没有新增测试证据，本日报只保留确切历史事件。

### [The Expressibility of Polynomial based Attention Scheme](https://arxiv.org/html/2310.20051v1)

v1 §3.2–3.3 的受限模型对正值取幂并归一化，再以随机符号投影与固定阈值读出；两个输入群都以 [2,4] 为底，第二群有一个指定幅度 32 的尖峰。§5.2 声称该读出在低幂次时均输出零，这不是对任何低阶网络的不可表达性。§5.1 Lemma 5.1 对高幂次的第一半直接援引 Lemma 4.1 Part 1，但后一引理明写 `β < 0.2 log n`，不覆盖前者的 `(⅓ log n, 0.45 log n)`。这指出 v1 明文证明交接缺口，不证明命题必然为假。不引用一个有冲突的高低分离证明改 `MODEL-SELF-ATTENTION`，也无真实文本、基础模型训练或端到端运行证据；待定点复算两侧界或可信勘误。

非作者 `h23_1102_review` 复算到一个更窄的 §5 判断：在给定输入及独立随机符号列下，对归一权重 `p_i`，低幂侧的误触发界显式依赖列数和 `Σp_i²`；高幂侧若满足 `8^β > n`，尖峰权重超过一半，才得到随列数减少的漏判界。这是带条件的逐输入论证，不支持任意小置信参数、其它对数底的同一写法或全输入统一保证。§6 两处使用的阈值尺度不同，不能从这一补算自动修复。候选保持争议，不改书。其余审阅范围不因此通过。

### [GAR-meets-RAG Paradigm for Zero-Shot Information Retrieval](https://arxiv.org/html/2310.20158v1)

§3.2 用当前 BM25 命中文段形成下一轮输入，合并候选再做一次按原 query 的末端重排。§5.2 Table 5 的 TREC-DL 20 Recall@100 为 58.6（带反馈）对 56.8（不带），TREC-COVID 的小样本为 13.0 对 13.2，方向不一致；§5.3 Table 7 给该 TREC-DL 20 配置的 nDCG@10 为 72.3（末端重排）对 42.0（用既有离散相关分数排序），不能归为循环本身的收益。TREC-DL 19 用于设计和调参，BEIR 仅选 8/18 项；§4C 明列作者侧单机 A100、24 CPU cores、220 GB RAM，调用 GPT-3.5-Turbo/GPT-4 的供应侧硬件和精度未披露。4097/8192 是上限，不是实测序列长度；并发和 SLO 未披露。§4/附录 B 的作者调用费用约每 query 1 美元，未证明等时延。[作者公告](https://abilityguy.github.io/)链接的就是 arXiv，并未提供另一更早正文。结果只作 `AGENT-RAG` 的阶段诊断反例，不扩大到答案正确性或净节省。

### [Do large language models solve verbal analogies like children do?](https://arxiv.org/pdf/2310.20384v1)

§7.1/Table 3 的 622 道荷兰语选择题上，只给待续的单词而不提供第一个关系时，GPT-3 仍答对 33%、XLM-V 28%；完整关系输入为 55%、56%。§7.2 剔除各模型已可凭单词选对的那些题后，正确率再下降；这个按已有输出筛样本的比较不是同分母的因果效应。§7.4 重新构造与新目标相关的干扰选项，只剩 34 项；留下高于 20% 随机水平的结果，不能由此否定所有关系推理，也不支持把人的年龄表现代成同一内部机制。[后续 CoNLL 版本](https://aclanthology.org/2025.conll-1.40/)使用 872 道题与不同模型，不倒填 v1。这是 `PLATFORM-EVALUATION-SYSTEM` 的有限案例：测试要提供捷径反事实，不为量表排名或认知同一性改书。

[2022-11-17 同题讲座](https://world-wide.org/seminar/do-large-language-models-zwgi2o36)的具名摘要与组织者录制已公开联想式错误及荷兰语任务设计；所列人群、候选池和模型与确版并非同一清单。仅保留 v1 已写出的 GPT-3/XLM-V 关系去除及干扰项具体对照，不重收研究问题或联想错误。未在可核议程证实另有同题 COSYNE 海报；若取得含这组比较的更早正文或原始附件，才重查该比较的日期。

### [Increasing The Performance of Cognitively Inspired Data-Efficient Language Models via Implicit Structure Building](https://arxiv.org/html/2310.20589v1)

§3.2 Set A 用同组 Transformer 设置比较普通基线和前置/中置结构解析器，Set B 用另一个 RoBERTa 架构组做变体对照，不能把跨组差异都归输入结构。Set A 的 §4 Table 2 pseudo-perplexity 是普通 32.84、前置 26.48、中置 38.26，而 Table 4 的 MultiRC 为 61、58、62，不能由更低困惑度推出稳定任务收益；Table 6 的最佳 0.55 又是该 shared task 对 39 项的汇总，不是普遍分数。仅作为 `TRAIN-PRETRAINING` 中数据和结构先验相互制约的有限反例；作者保持预训练步数与 batch，但明确有参数量差异，没有等 FLOP 或规模外推。[正式会议版本](https://aclanthology.org/2023.conll-babylm.29/)与本日 arXiv 正文分开。

### [Herd: Using multiple, smaller LLMs to match the performances of proprietary, large LLMs via an intelligent composer](https://arxiv.org/html/2310.19902v1)

路由并非此稿发明，而是复用 [Tryage](https://arxiv.org/abs/2308.11601) 预测查询在可选模型上的评分。v1 Figure 3 取 ChatGPT 字符 F1 低于 0.9 的一批 MMLU 问题，以候选回答 F1 大于 0.95 为成功；能找到任一合格结果的事后覆盖为 69.3%，真实预测器约 40%。只保留对同一池的 oracle 与可执行选择之间的缺口；不能把另一分母的 74% 重述为正确率。混合量化与未量化模型、名义 8×48GB 的模型池和分流加权参数量，不是已测 HBM/SLO、全费用或等质量模型成本；GPT-3.5 参数数也不透明。路由、模型常驻和调用必须另行核费，本文没有从这组局部数据改变 `PLATFORM-GATEWAY` 的一般处置。

### [Automatic Evaluation of Generative Models with Instruction Tuning](https://arxiv.org/html/2310.20072v1)

v1 §4–5 以人类评价标注训练任务描述条件下的评判器。Table 3 的 cross-task 不训练目标任务；在有上下文的任务组，读全部其余任务的平均准确率 55.26，限制到语义相关组反降到 50.03；另一组为 52.96 对 55.67。分别保留正反例，且与含目标标注的 single-task 不混用；训练人口大小/分布会随选择变化，不能只归因为“语义接近”。[GEM 2023 正式稿](https://aclanthology.org/2023.gem-1.4/)另有发表事件。该历史实验不认证 `PLATFORM-EVALUATION-SYSTEM` 的跨准则能力、生产级一致性或部署成本。

### [Improving Prompt Tuning with Learned Prompting Layers](https://arxiv.org/html/2310.20127v1)

v1 §4 由可学习概率门选择中间层 prompt 生成器，区分位置搜索与最终任务训练。§5.6 Table 2 中 RoBERTa-large 的 4 层/152K 可训参数在 RTE 为 79.2，16 层/166K 为 78.5；SST-2 的 8 层 95.3 略高于 4 层 95.2。保留非单调走向，不把小差值当显著收益；改变层数也改变其他提示配置，参数只相近而非相等。Table 3 的复用只是将来源任务的层位置转给四个目标任务分别重新训练，不是不用目标数据，也不证跨底模复用。可训参数量不含位置搜索、完整前向和实际运行成本；只报告这一 `TRAIN-SFT` 支线。

### [DivKnowQA: Assessing the Reasoning Ability of LLMs via Open-Domain Question Answering over Knowledge Base and Text](https://arxiv.org/html/2310.20170v1)

v1 §2 以 Wikipedia 文段和 Wikidata 结构条目编制跨源多跳问题；§3 的稀疏、密集与符号检索并非同方案。§4.3 Table 6 只给真实文本证据、只给真实 KB 和两路均给时，答案 EM 分别是 26.8、38.1、48.7；Table 7 另报其开放域检索方案为 32.1（Table 3 也列这一值）。单路 oracle 不是每路的单因素增益；真实证据加齐仍不到半数精确命中，定位出证据检索之外的剩余损失，但不能将剩余全部归生成器某一环。数据按需跨源构造，不能外推到自然流量中所有问题都要查两源。保留 `AGENT-RAG` 的诊断案例，不按总 EM 选择通用路由或证明服务收益。[NAACL 正式稿](https://aclanthology.org/2024.findings-naacl.5/)不回填 v1。

### [Class Incremental Learning with Pre-trained Vision-Language Models](https://arxiv.org/html/2310.20348v1)

v1 的 CLIP Adaptation / Parameter Retention 部分冻结两个编码器，训练当前任务的线性适配器后，沿参数漂移的排序复用过去适配器的一部分权重，再进入下一阶段。CIFAR-100 B0-10 消融 Table 3 保留率为 0、0.8、0.9 时，平均精度 83.2、84.2、81.6，最后阶段 73.2、76.9、76.5；过高并未继续提高，Table 4 的随机保留也不等价。与备选适配器 Table 2 是另一对照，不能把所有收益归给保留；路径含阶段安排和回放配置，不证明参数漂移就是因果重要性或可在真实增量服务无损用 0.8。限历史 `TRAIN-SFT` 适配分支，不扩大到所有模型演化。

### [Battle of the Backbones](https://arxiv.org/html/2310.19909v1#S5)

v1 §3 固定下游协议评估公开 checkpoint，§5 与附录 D 把预训练目标和数据规模分别切片。总体 ImageNet-21K 有监督模型占优；近似同数据规模时，自监督/图文预训练在分类和检索可占优，但检测和分割仍可偏有监督。固定 ViT-Base 的切片也未配平各组训练 FLOPs、数据内容和增强协议，不能把关联改写成监督方式的因果效应。`MULTIMODAL-REPRESENTATION` 的长期边界是由真正的下游消费者验表示；本例用于直观呈现比较条件，不用其排名更新架构或训练选择。

### [PolyThrottle: Energy-efficient Neural Network Inference on Edge Devices](https://arxiv.org/html/2310.19991v1)

v1 §3/Table 2 的 Jetson TX2 FP16 BERT Base 是固定 GPU 频率后调共享内存频率，表中 25.4% 是特定对照下的节能，不是模型结构变化。§§5–6 先用带约束搜索选频率和 batch，再用干扰预测决定是否给微调分时、改 batch 或丢弃请求。§7.3/Table 5 在 Jetson Orin、EfficientNet-B7、微调 batch 64、10 个迭代、平均 8 请求/秒、0.7 s 目标的 30 s 回放中，Poisson 的即时并训、适应式和不并训基线违约率分别 60.41%、5.42% 和 1.67%。改了调度、频率与 batch，不能归到单个旋钮；限短到达回放，尾部仍非零，也不保证无丢弃。训练/服务同机冲突是 `INFER-SCHEDULING` 的交付问题，设备搜索的局部数据不足以导入生产默认值；生成长度不适用，§7.3 未独立给出请求级并发配置或质量回归。

### [Interactive Multi-fidelity Learning for Cost-effective Adaptation of Language Model with Sparse Human Supervision](https://arxiv.org/html/2310.20153v1)

v1 §2 区分人工标注的难例选择与 LLM 标注的多样性探索，人工记录同时补充后续提示示例库。只核非生医的 FPB / Headline：§4.5/Table 7 固定 1,000 个标签，人工/GPT-3.5 从 200/800 改到 100/900 时，分别从 47.88 降到 43.66、81.09 降到 75.41（原表点估计）。§4.1/Table 3 的随机查询是另一个对照；不能从比例实验拆出初始模型、人工示例覆盖或后续选样的独立效应。§3.2 的标签数不是人工小时、实际 API 账单或训练全费。`TRAIN-DATA` 的现行裁决区分辅助标注和最终标签权威；本历史实验只给受限预算设计的反例，不把 20% 当普遍阈值，也不把自动标签当 gold。

### [Efficient Bayesian Learning Curve Extrapolation using Prior-Data Fitted Networks](https://arxiv.org/html/2310.20447v1)

v1 §§3.2–3.4 对模拟先验曲线训练预测器，把每次 MCMC 式推断的计算前移；§4.2/Fig. 4 相同修改先验的 LC-PFN 与 MCMC-PP 是有意的比较，不能把不同先验的 MCMC-OP 优劣归到实现。[10-28 的固定仓稿](https://github.com/automl/lcpfn/tree/8cd8fe10ad788ec607d79100a4881e21c522b2e4)已有训练、预测入口，但未见以下 Fig. 5 对照；Git 时钟不证明其早已公开，不重数程序发布。不涉及生物任务的回放边界以 §4.3/Fig. 5 为例：固定运行顺序，被停运行不可恢复；用已花训练 epoch 到达目标 regret，而非训练墙钟或线上实验。NAS-Bench-201 三任务的测试停止策略（含 patience）都失败，拐点超出先验是作者解释，不是已识别的唯一因果。§5 的推断时间不包含训练预测器、先验校准与误停代价；[作者实现声明](https://github.com/automl/lcpfn#readme)还明确指出论文中的噪声先验记法和代码不一致，不按印刷先验给复现配方，也未核运行。`TRAIN-PRETRAINING` 的选点依赖留出质量、训练与后续成本，本例只支持把预测与停止权分离，不作大模型自动早停推荐。

### [Stereotypes in Stable Diffusion](https://arxiv.org/pdf/2310.19981v1)

v1 §3.2–3.3 在 Stable Diffusion v2.1 的网页端取 136 个提示、每个 50 张。条件组的两两图像嵌入相似度共用图像，不能把 2,500 个组合当独立样本；§4.1 的通用请求与两组属性请求的均值为 0.64 和 0.41，仅表示该量尺更接近哪组输出。人工五类相似度是补核，不是独立人口标签真值，也未识别偏差来自生成器、表征评估器还是两者。`PLATFORM-EVALUATION-SYSTEM` 需要保存评估器身份与切片，保留这一有限防御诊断，不认证发生率、训练数据因果或跨版本公平性。[正式论文](https://aclanthology.org/2023.findings-emnlp.465/)是另一次出版。

### [Scaling Riemannian Diffusion Models](https://arxiv.org/html/2310.20030v1#S5.SS3)

只看 v1 §5.3/Table 2 的非领域通用视觉表征证据。在 CIFAR-100 上固定 CIDER 特征生产者，按 5% 假负率比较假阳率：LSUN 的球面特征基线 93.68，球面扩散密度读出 35.78，但原倒数第二层基线为 16.16；SVHN 则分别为 93.53、28.95、23.09。故概率密度读出可挽回部分投影后损失，不证明更好表示、几何普适或更快推理。作者指出底模本就针对倒数第二层使用而调，模型数据和校准成本不等价。仅作为 `MULTIMODAL-REPRESENTATION` 的消费者读出反例，不将科学应用或后版结果纳入本日。

### [GG-LLM: Geometrically Grounding Large Language Models for Zero-shot Human Activity Forecasting](https://arxiv.org/html/2310.20034v1)

v1 §§IV–V 以地图标注和物体关联将预测活动映射到可被规划消费的分区评分。§VI/Table II 的 VirtualHome 三环境、三活动程序中，排除最高扰动分区的策略相比随机选择，把平均同室扰动量由 205.1 降至 145.3，未覆盖率却由 18.3% 升到 20.5%；总选最低分区的贪心策略扰动量更低，但 93.3% 没做完。不同提示 Table I 是另一个控制，不等于地图单因素，更不是实机测距或制动。`MULTIMODAL-EMBODIED-VLA` 的状态预测只能提议，真实覆盖、物理反馈与控制权另验；此处仅保存代理改进伴随任务退步的仿真案例。

### [Making Large Language Models Better Data Creators](https://arxiv.org/pdf/2310.20111v1)

[10-19 固定仓稿](https://github.com/microsoft/llm-data-creation/tree/ad1690c6ebfb5a57f911fa2c38dfcef9fa5d2892)已经描述单格式样例、迭代生成以及笼统跨域收益；未见逐项表，不把这个 Git 时钟当公开时刻，也不把说明文字重当本窗机制。v1 §4.2–4.3、§5.1/Tables 3–4 保持下游 RoBERTa-large 和例数（RTX A5000、FP32、上限 256，学习率和 batch 各自从共同格点选），PIQA 原 in-domain 80.95 对 Tree 68.35；转 WinoGrande 最好合成组 51.57 仍低于人工训练 52.05，反向 WinoGrande→PIQA 的合成 Similar 52.25 则高于人工 44.65。只保非生医、固定设置与反退。原文没有对其它生成器配平，也不能从同例数判断同 token、置信度、生成时评价题污染或总训练成本。`TRAIN-DATA` 的配方要回到来源与留出验证；Table 5 历史 API 费用只作旁证，不作当前预算。

### [Network Contention-Aware Cluster Scheduling with Reinforcement Learning](https://arxiv.org/html/2310.20209v1#S6)

[同期公众推送](https://data.gharchive.org/2023-10-31-8.json.gz)事件 `32973161969` 于北京 10-31 16:11:04 公开 head [`fd58625`](https://github.com/gajagajago/deepshare/tree/fd586254cd4042eefe18c97ca530014a4b350c7a)，其 [README](https://github.com/gajagajago/deepshare/blob/fd586254cd4042eefe18c97ca530014a4b350c7a/README.md)与 [exp.png](https://github.com/gajagajago/deepshare/blob/fd586254cd4042eefe18c97ca530014a4b350c7a/assets/exp.png)已展示核心机制、尾部结果和普通负载的利用率权衡。v1 §III–V 将孤立/共置吞吐比用于放置比较，在线 profile 与异步快照恢复是额外执行成本；只当窗采 §VI/Fig. 8(b–d) 对通信混合强度的新增切片。四节点各 8 张 Titan XP、合成混合 trace 现跑（含 FSDP/MoE 任务），比较 LAS、SRTF 和两套策略；低通信组中简单基线已接近带利用率规则的 RL-Hybrid。不能把普通负载的单点倍率外推到生产、跨网络或天然的公平收益；不同作业混合还改变资源需求，未把通信强度单独随机化。真实新平台须比较相同可行放置、队列规则、迁移费用、JCT 分位和 GPU 占用；硬件和精度以原实验为界，未给每类唯一输入输出长度或服务 SLO。该新增命题已融入 Ch63 共享链路的放置权衡，独立写后见 §6。

### [Enhancing the Spatial Awareness Capability of Multi-Modal Large Language Model](https://arxiv.org/pdf/2310.20357v1#page=6)

v1 Tables 7–9 不把不同模型的榜单当消融，保留同一 BLIP-2 的位置切片。MME 的基线、几何、场景图、两者合用得分分别 73.33、78.36、80.48、87.54；MM-Vet 为 16.2、18.8、19.6、20.1，后者合用只小幅好于场景图。两个 benchmark 的量尺不同，而且替换输入也改变提示长度、检测/场景图误差，不能把 MME 的表观超加成视为内在几何能力。原件公开日用同期 arXiv New；[机构库](https://ir.pku.edu.cn/handle/20.500.11897/677446)标 10-31、Publisher 为 arXiv、没有独立附件，不当作另一次历史公开。`MULTIMODAL-REPRESENTATION` 的关键是假设外部感知产物是有误差的接口，不因局部得分新增必选 pipeline。

### [Res-Tuning: A Flexible and Efficient Tuning Paradigm via Unbinding Tuner from Backbone](https://arxiv.org/html/2310.19859v1#S4.SS3)

[10-28 固定项目页](https://github.com/Res-Tuning/Res-Tuning.github.io/blob/818375852804a17fc078112d272d80ccc88278e4/index.html)已有旁路脱耦、共享前向、VTAB 准确率与 COCO FID 的展示，没有 v1 §4.3/Fig. 4 的多任务处理时间；其早 deployment 仅留 inactive，不能当可见时钟。不重收项目或机制首发。v1 §3.2 用冻结不回写的 backbone 特征供任务专属旁路；§4.3 把同一图像送 19 个 VTAB-1K 任务，生成对照也对同一图像提交 10 个固定长度提示。大幅相对收益的参照是完整微调模型的分别执行；不同请求、不同输入、底模版本或共享激活驻留不自动满足复用条件。Table 4 还显示 LST 与本方法显存和准确率的取舍方向不同；在线并发、SLO 和等质量完整费用不由这些表保证。`TRAIN-LORA` Ch30 已分执行共享与 checkpoint/租户资格，本次只留视觉实证差额，不改书。

### [Unlearn What You Want to Forget: Efficient Unlearning for LLMs](https://arxiv.org/pdf/2310.20150v1#page=7)

[旧固定仓稿](https://github.com/SALT-NLP/Efficient_Unlearning/tree/6abab5ba7159586322da4e0184bf1e1a268dd288)已描述轻量层与融合；固定归档中未见 Table 6 或论文报告，Git 时钟不证当时可见。仅收 v1 §4.5/Table 6 的防御性能力保持：三次融合后测试/保留集为 92.4/60.8，而从头重训为 91.3/90.0。记录的是同文所测顺序中的分类指标；整体测试分接近不能代替保留数据表现，无序、不同模型或不同消费者不继承结果。`TRAIN-LORA` Ch30 已明确组合后验旧消费者、经验行为不构成隐私保证；仅报告，不给数据提取评估或删除合规背书。[ACL 正式稿](https://aclanthology.org/2023.emnlp-main.738/)是后发事件。

### [GOPlan: Goal-conditioned Offline Reinforcement Learning by Planning with Learned Models](https://arxiv.org/html/2310.20025v1)

v1 §2.2/Fig. 2 分原轨迹目标与跨轨迹目标，用模型间分歧拒绝部分想象路径；通过筛选只是进训练数据池的资格，不是实际执行授权。§3/Table 1 在正常 200 万与较小 20 万 transition 的模拟任务比较整套策略：FetchSlide 的正常组 10.08±0.8 低于 WGCSL 的 10.73±1.0，小数据组 5.04±0.4 高于 0.98±0.4。不是同量合成轨迹或只开关分歧筛选，不能把差额全归筛选，也不能由低分歧排除集体预测错误。Fig. 5 的测试期再规划是另一个计算预算，不能和训练期 reanalysis 混记。`MULTIMODAL-WORLD-MODELS` 的预测支持域与真正环境反馈仍分开；无实机和相同总开销对照，只报告历史分支。[工坊 note](https://openreview.net/forum?id=qU6tZmppN7) `odate=1701128516683` 晚于本窗。

### [Dropout Strategy in Reinforcement Learning: Limiting the Surrogate Objective Variance in Policy Optimization Methods](https://arxiv.org/pdf/2310.20380v1#page=7)

v1 §III/Alg. 1 改的是多轮更新中的样本保留，不是网络层 dropout；§IV/Fig. 4 报 surrogate objective 方差和回报，不等于梯度噪声或实际优化步方差。Table I 两组按相同 Atari 环境步数 1,000 万、8 actors、batch 2,048、4 个 update epoch，Fig. 4 五组随机种子，但筛样本改变了实际参与训练的人口，不构成等有效样本或等计算。Table II 全时段均值的 Breakout 是 79.615→135.457，Boxing 90.923→83.171，BattleZone 18,148.5→18,119.5；不能用 §IV 邻近文字概括成除 Boxing 全增。Table III 是最后 10 万步，另计。这只支持 `TRAIN-PPO` 的有限协议对照，不采为普遍方差界、无偏性或 LLM 训练收益，也不把 v2/v3 结果回填。

### [SemanticBoost: Elevating Motion Generation with Augmented Textual Cues](https://arxiv.org/pdf/2310.20323v1#page=8)

v1 §§3–4 在 HumanML3D 以运动属性补充原描述，再条件化运动去噪器；Table 2 不只用整体 FID，还单列平移、头部朝向和左前臂匹配。CAMD only 与完整输入增强对照：FID 0.098→0.070，左前臂 0.557→0.620，但 SAD-only 的 Top-1 R-Precision 0.530 仍高于完整组的 0.516。不同标签、指标与模型侧消融不能混合归因；KIT-ML 的关节定义不同，作者不做同样的语义增强对照。`MULTIMODAL-GENERATIVE-PARADIGMS` 只留此生成条件与局部控制的历史切片，不改变现有分责或推广到机器人控制。

### [Language Guided Visual Question Answering](https://arxiv.org/html/2310.20159v1#S4)

v1 §3.5 对 CLIP 扩位置输入到 512 token 并调位置表，对 BLIP-2 则把无/有引导分别前向后融合，Q-Former 仍训练，视觉编码器冻结。§4/Table 2 三次运行均值中，VSR 的 CLIP 无引导 63.99、单场景图 63.75，BLIP-2 对应 76.76、77.00；两种模型合并 caption/scene graph/objects 时分别 64.24 和 78.15。小差只作点估计反例，不当显著性测试。A-OKVQA 的理由生成器用该任务训练集，且用验证集评分，不能当未见任务外部知识证据。两消费者的训练和运行协议不同，没配平输入增量和调用全费；`MULTIMODAL-REPRESENTATION` 只留表示接口更换的有限对照，不改变默认选择。

### [Causal Interpretation of Self-Attention in Pre-Trained Transformers](https://arxiv.org/html/2310.20307v1#S4)

区别于直接看 attention 大小，作者用最后一层权重构造条件关联图，提出待干预的解释集合。v1 §4.1/Eqs. (7)–(8) 在固定 `A` 的式 (7) 给出 `Cov(Z)=A Cov(V) Aᵀ`；替换成 `AAᵀ` 需要位置维度的白化条件，仅由投影列相互独立并不能保证。同一输入内两个相同的表示行会让对应投影值相同；即使抽取独立投影，两位置也不因此不相关。§4.2 的 Theorem 1 另假设数据来自指定 SCM、输入符号身份可辨、CI 算法可靠，并需 Markov/faithfulness；不能凭单条实际模型 attention 推断这些前提成立。§6.2/Table 1 在长度为 60 的 IMDB 评论上，将两种权重基线的平均集合长度 13.14/6.41 降到 3.53；§6.3/Figs. 5–6 的删词/替换结果只说明该 BERT4Rec 模型在输入被改后如何响应，非生成世界的因果真值，且仍有纯权重解释集更短的会话。`MODEL-SELF-ATTENTION` Ch14 已区分相关诊断和独立干预，本文只保有限读出，不把理论主张或真实因果归因引入 Books。

## 5. 缺口与下一步

以下是本窗终态保留项：不用于正面证据、不进入 Books、不支持无遗漏或性能与安全保证；只按具名证据重开。

- [#89 多项式注意力](https://arxiv.org/html/2310.20051v1#S5)：局部独立复算不代全文证明。解除争议须有修正的置信及增长条件，以及 §6 另一构造与确切阈值的独立证明或作者勘误。保留原 §3 日期与受阻判定，不计作采用项。
- [具名日期续查](../_sources/daily-20231102/DISCOVERY.md#具名-openreview-日期恢复)：#57/#87/#351/#352 及 [#314/#341](../_sources/daily-20231102/DISCOVERY.md#续查的非候选保留及停点)在北京 10-14 已有同核心公开入口；原编辑 API 返回 403，只重开能证明本窗首次可见的具体差额。SEINE 限 Tables 1–2，LaMo 限同形随机权重消融，Offline RL 限历史压缩的条件及 Wordle 对照。#177 缺同 ID 历史可见附件，只重开 §4.4.1 跨语配对差额。#17 NetDistiller、Cross #379 AdaSub、#208 ToM 及 #324 GEAR 的确切重开材料见[收束记录](../_sources/daily-20231102/DISCOVERY.md#收尾证据与复核边界)。
- #33/#118/#130/#264 已只收目前可定位的论文对照。若以后取得早于本窗、且已公开相同对照的确版，只重比对应 Fig. 4、Tables 3–4、Table 6、Fig. 5，不把旧仓描述再当首发。
- #105 [个性化摘要与检索 v1](https://arxiv.org/html/2310.20081v1)的同题在 [CIKM 工坊 10-22 官方议程](https://sites.google.com/view/pgai2023/schedule)列具名报告；当前 [accepted papers](https://sites.google.com/view/pgai2023/accepted-papers)链接为本 arXiv，不证明链接当时在场。只等论坛出版物、同期幻灯或录像能区分是否早公开同一技术和主要对照。若 #238 取得早期同核心正文，只重比本日报保留的具体 GPT-3/XLM-V 对照。
- 机构原件：DeepSeek 需 6.7B Base 具名 HF 模型卡当时可见性或带日期官方发布；DeepMind 需证明 RoboVQA 11-01 有别于[10-25 BJT 已公开核心原件](../_sources/daily-20231102/DISCOVERY.md#12-12-定点续核)的公开更新，不把 arXiv 11-03 倒拨。Meta 同稿更早已证，Anthropic/Meta/Google/Z.ai/Moonshot 的同期目录和具名技术公告缺口仍按 §2 限定；Seed 缺未显示槽位日级原件，MiniMax 缺日级官方历史原件，百度缺技术档/接口差分。恢复时只取对应机构的该窗可见原件，不把宽目录空搜索当零。

腾讯混元维持用户授权的暂停，不恢复、不判无命中。

## 6. 复核

复核者：Codex / root（既有 43 个家族、来源与排除）；Carver（主对话新增的四个确版及两项排除、Ch63 独立写后）；复用原两批准入与证据回执。

结论：通过

合并[原独立回执](../_sources/daily-20231102/CALIBRATION.md)、[既有稿及抽检](../_sources/daily-20231102/DISCOVERY.md#非作者收尾及新增版本)、[四项新增回执](../_sources/daily-20231102/DISCOVERY.md#四项新版定点具名回执)，逐项核 46 项必要证据、当地公告/公开归属和 Books 决定，并隔离 #89。#525/#537/#545/#548/#571 复取父子版确认榜内增量；#203 保留固定投影与解释量尺的边界，#635 记录基线列勘误但核心结果不重收。新稿按独立意见收紧每类读出、2-shot 工作点和邻域量尺，既有候选日期不动。

分层核 New #87/#103/#131/#215、Cross #407/#409、Replace #520/#572/#635/#643/#670/#679 与 ChatGLM3、Anthropic、百度公开切片；不逐篇读原榜、不复现论文，也不把机构历史缺件算已覆盖。Carver 对固定旧仓图、确版 Fig. 8(b–d) 与 `SF-2023-ARXIV-2310-20209` 实稿完成写后，确认只用通信强度对照，不将放置取舍替代 Ch64 的配额与回收。V3 结构校验通过。
