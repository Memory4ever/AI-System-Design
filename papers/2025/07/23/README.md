# Daily Research — 2025-07-23

**规范：** V3
**窗口：** 2025-07-22 ～ 2025-07-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T19:40:50+08:00

## 1. 结论

已恢复 arXiv 本窗官方目录（813 New、132 Cross、516 Replacement，共 1,461 个不同条目，非相关候选数）。当前有 35 项通过独立验收的记录：26 项首列论文、一条 Qwen 官方发布、一条 Kimi K2 已有家族的新报告、六项 Replacement 及一项以新 ID 公告的实质评价差额。Kimi K2 披露同步 rollout 的权重交接选择，不重复收模型，实际入书及独立写后已通过。外部缺片和日期不确定项已隔离，不作本窗的覆盖承诺。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 07-23 回放](https://web.archive.org/web/20250723120604id_/https://openai.com/research/index/)实际取回，首屏定位 [07-22 Penda](https://openai.com/index/ai-clinical-copilot-penda-health/)、ChatGPT agent 旧条目 | 已检查 | 仅当时可见首屏；只核 Penda 的评价性质，行业应用不作通用机制或临床有效性依据 |
| SRC-ANTHROPIC | [Research 07-22 BJT 回放](https://web.archive.org/web/20250721211725id_/https://www.anthropic.com/research)实际取回 280,104 字节；另见 [Alignment 当日具名发布](https://alignment.anthropic.com/2025/subliminal-learning/)及同家族 arXiv #312 | 受阻 | 主目录为栏目框架，不证当日全流；具名材料只保日期和数据来源审计警示，技术处置见 §5 |
| SRC-GOOGLE-AI | [月度 Blog](https://research.google/blog/2025/07/)本窗 LSM-2；[早期 v1](https://arxiv.org/abs/2506.05321v1)已披露区分真实缺失和人工 mask 的训练接口 | 受阻 | 本次 Blog 未识别不同训练机制，不重复取。Google Research Pubs 最近回放 07-25 不充当 07-22；[DeepMind 选编第 2 页](https://deepmind.google/research/publications/page/2/)已见 08-01／07-21／07-16 邻期，非完整历史学术流 |
| SRC-META-AI | [工程发布](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/)网页写 July 22，HTML 的 `article:published_time` 是 18:45:16 UTC，折合 07-23 02:45:16 BJT | 受阻 | 当窗正式 Publications 近档只在 2026-10，不能用工程 Blog 代填。具名工程发布已按原分钟交下一日 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/qwen3-coder/)与[模型制品历史](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/commits/main)核 07-22；固定卡与 241 分片有实际版本树 | 已检查 | Parser、后续 tokenizer 更新是下窗；不等全平台第一可用时间 |
| SRC-DEEPSEEK | [官方 Research](https://www.deepseek.com/en/news/)在 10-21/05-14 间无窗内记录，[API 记录](https://api-docs.deepseek.com/updates/)在 08-21/05-28 间无窗内项；R1/V3 默认分支本窗 HTTP 200 空数组 | 已检查 | 只覆盖上述官方可见流与两默认分支，不外推论文、部署和其他分支 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)夹 08-01／07-17／07-11；[K2 仓首版完整技术报告](https://github.com/MoonshotAI/Kimi-K2/commit/776a8c9afefa83429412a0f8fcea402f284bab6c)及两次 PDF 修订均落窗 | 已检查 | 本窗报告 §3.3 是同家族披露差额提名；模型原日期不变，不把后来 arXiv 或同日修订写作新模型 |
| SRC-TENCENT-HUNYUAN | 用户明确要求完全停查，无请求 | 受阻 | 只在用户明确恢复后重开，不计零命中 |
| SRC-ZAI | [Research 定点历史查询](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250722113000)最近只到 2026-06-28，现行页可达 | 受阻 | 需当窗正式研究条目或具名制品，不能由后期目录写零 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)与[Blog](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)各 18 条；Blog 夹 07-15/23并见本日 GR-3 | 已检查 | 论文卡 07-21 与本日 Blog/公告角色不同，早正文仅作具名停点；局限见 §5 |
| SRC-BAIDU-ERNIE | [官方 Research](https://ernie.baidu.com/research/)可见 08-14 FastDeploy 2.0 与 06-30 ERNIE 4.5 夹窗 | 已检查 | 只签可见目录，不外推全部代码与发布，也不把邻接条目收进本日 |
| SRC-XIAOMI-MIMO | [官网 Papers](https://mimo.xiaomi.com/)看 09-19 与 06-04，默认分支本窗 HTTP 200 空数组 | 已检查 | 官网可见区间与 [MiMo 默认分支](https://github.com/XiaomiMiMo/MiMo)明确窗口，不外推未扫分支 |
| SRC-MINIMAX | [MiniMax-M1 默认分支](https://github.com/MiniMax-AI/MiniMax-M1)窗内空数组，HTTP 200；[M1 研讨](https://www.minimax.io/news/minimax-m1-technical-seminar-2)与[合作上线](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)是两个有邻日意义的具名线索 | 受阻 | Agent Tech Blog 最近回放 2026-07-27；两个 News 和主仓窗口均不恢复失落的目标日技术目录，需正式当窗目录或具名原件 |
| SRC-ARXIV | [当日三栏及首批](../_sources/daily-20250723/CALIBRATION.md)实取，页头为 Tuesday, 22 July 2025；首批有[非作者校准](../_sources/daily-20250723/INDEPENDENT_ENTRY.md) | 已检查 | [本窗分层、日期及重要信号](../_sources/daily-20250723/REVIEW_HUME.md)已补，只证有界覆盖，最后证据读回另见 §5；不使用 Catchup |
| SRC-OPENREVIEW | OCRM 的同核、窗前时点触发，[具名全文 PDF](https://openreview.net/pdf?id=0zxugBcgF5)无首次公开日，论坛显示验证 | 受阻 | 只以同核心正常可读公开历史定点重开，不绕验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mangosteen](https://arxiv.org/html/2507.14664v1) | 2025-07-22 | 固定 token 档位对照本地化过滤和对已清洗数据再过滤；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 过滤分布](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)，保已处理语料再过滤的具名反例 |
| [AgentFly](https://arxiv.org/html/2507.14897v1) | 2025-07-22 | 区分环境观察进入条件与生成 token 学习资格；异步在 rollout 环境层；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-PPO` [Ch32 工具轨迹的动作身份](../../../../books/part-04-training-system/32-ppo.md#工具轨迹中哪些位置属于policy动作)；工作链的异步对照未隔离，不另写 Ch36 |
| [Being-H0](https://arxiv.org/html/2507.15597v1) | 2025-07-22 | 把人手动作编码、物理空间对齐和机械手适配分开验证；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 人类视频制备与本体验证](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从图像与视频制备动作监督)，不改实际执行合同 |
| [Small LLMs / Theory of Mind](https://arxiv.org/html/2507.15788v1) | 2025-07-22 | 结构阶数、数据集和输出格式分别留出，结果可不同；2+1+2=5 | 标准完成 | 仅报告：保同族高阶转移与跨数据集失效的反例，不改泛化定义 |
| [LEAR](https://arxiv.org/html/2507.15586v1) | 2025-07-22 | 把可用证据/理由与下游答案信号分开，长度均值不是批时延；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 packing 与实际证据](../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名)，有限吞吐条件不构成新调度结论 |
| [Qwen3-Coder](https://qwenlm.github.io/blog/qwen3-coder/) | 2025-07-22 | 分离训练环境并发、执行反馈和推理侧预算；可回查当时权重接口；2+1+2=5 | 标准完成 | 仅报告：当时制品和训练披露，不补写未公开机制 |
| [Characterizing Communication Patterns in Distributed LLM Inference](https://arxiv.org/html/2507.14392v1) | 2025-07-22 | 同一请求跨节点扩大 TP 时，prefill 与 decode 的方向可相反；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 拓扑预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)，保受测反例 |
| [Efficient LLM Inference](https://arxiv.org/html/2507.14397v1) | 2025-07-22 | 更快显存读取后的资源瓶颈可迁移至逐层 exposed sync；2+2+2=6 | 标准完成 | 仅报告：具体芯片假设和 batch 规约中的分析，不把数量级建议部署化 |
| [The New LLM Bottleneck](https://arxiv.org/html/2507.15465v1) | 2025-07-22 | MLA 释放 KV 预算可换更大的 expert 批，但权重容量和 all-to-all 可能先触顶；2+2+2=6 | 标准完成 | 仅报告：Ch44/54 既有资源计量之外的有限分析条件，不采生产吞吐结论 |
| [Kimi K2 技术报告首次完整提交](https://github.com/MoonshotAI/Kimi-K2/commit/776a8c9afefa83429412a0f8fcea402f284bab6c) | 2025-07-22 | 本窗首次披露旧家族的参数广播和推理按分片消费，新增不同布局的传输取舍；重要修订，不重复评分 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 布局交接](../../../../books/part-04-training-system/36-distributed-training.md#L1534)，[独立写后通过](../_sources/daily-20250723/KIMI_BOOKS_POST_20261123.md) |
| [Unary Feedback Optimization](https://arxiv.org/html/2507.14295v1#S3.SS3) | 2025-07-22 | 将失败信号作为下一轮的真实观察，对多轮修订而非独立多采样做训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch32 已有环境回执与训练动作分责，对照不足以把收益独归单比特 |
| [Selective Translation](https://arxiv.org/html/2507.14304v1#S3.SS2) | 2025-07-22 | 在改语言时不改变代码和结构化字段，另查过滤和原语混配是否改善下游；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch27 已区分转换、过滤与训练分布，单语言且翻译器有混杂 |
| [NPUEval](https://arxiv.org/html/2507.14403v1) | 2025-07-22 | 分开在真实 NPU 上算对与向量化充分；2+1+2=5 | 标准完成 | 仅报告：实际 AMD 工具链和选中算子限制迁移，不作 GPU 性能基线 |
| [Cleanse](https://arxiv.org/html/2507.14649v1#S4) | 2025-07-22 | 将生成答案的簇内一致性和整体语义相似区分；2+1+2=5 | 标准完成 | 仅报告：采样标签与校准人口不足以让一致性评分替代事实核验 |
| [Long CoT / Long Context](https://arxiv.org/html/2507.14849v1#S2) | 2025-07-22 | 在同家族分开提示推理、蒸馏权重和证据位置；2+1+2=5 | 标准完成 | 仅报告：固定单跳选证台架中的反例不代表 CoT 长文普遍退步 |
| [Feedback-Induced Performance Decline](https://arxiv.org/html/2507.14906v1) | 2025-07-22 | 将反馈类型及历史累积作为独立测试轴，而非默认加反馈即提高决策；2+1+2=5 | 标准完成 | 仅报告：小型模拟中的分项回归，不是现实反馈或行动的因果定律 |
| [Latent Denoising Tokenizer](https://arxiv.org/html/2507.15856v1) | 2025-07-22 | 训练视觉 latent 时加入去噪约束，并独立检查下游生成器；2+2+2=6 | 标准完成 | 仅报告：已有 Ch23 要求真实消费者回归；受测结果不是所有预算下的可移植排序 |
| [Omni-Think](https://arxiv.org/html/2507.14783v1) | 2025-07-22 | 以任务顺序和不同反馈源处理共享策略更新；2+1+2=5 | 标准完成 | 仅报告：有局部迁移和反退，既不能统一评分尺度也不改通用后训练路线 |
| [SegQuant](https://arxiv.org/html/2507.14811v1) | 2025-07-22 | 把结构分段和正负激活双尺度分成可独立验证的近似；2+2+2=6 | 标准完成 | 仅报告：受测扩散生成的量化配置不足以签通用生产内核和采样费用 |
| [SASFT](https://arxiv.org/html/2507.14894v1) | 2025-07-22 | 以稀疏特征的目标 pre-activation 提供额外 SFT 信号，而非只约束输出语言；2+1+2=5 | 标准完成 | 仅报告：所选特征和码切换率不足以证明通用概念或所有任务保真 |
| [U-MARVEL](https://arxiv.org/html/2507.14902v1) | 2025-07-22 | 对照多模态检索的阶段过渡、难负例与重排蒸馏；2+1+2=5 | 标准完成 | 仅报告：特定视觉文本检索及顺序消融，不建立任意领域新 embedding 合同 |
| [Brittle Mechanical World Models](https://arxiv.org/html/2507.15521v1) | 2025-07-22 | 通过粗扰动和外形近似反例分离浅层线索与结构连通；2+1+2=5 | 标准完成 | 仅报告：Ch66 可借作负对照样式，不依输出替内部因果或世界模型真值 |
| [Bilingual LLM Reasoning](https://arxiv.org/html/2507.15849v1) | 2025-07-22 | 在解码时直接限制是否切换语言，和用户可读性的训练目标分开；2+1+2=5 | 标准完成 | 仅报告：同轨迹控制附加步骤与两类任务翻转不导出通用语言策略 |
| [WebShaper](https://arxiv.org/html/2507.15061v1#S4.SS3) | 2025-07-22 | 先用可核任务关系约束扩展再合成文本，而非只将信息不断加入问题；2+1+2=5 | 标准完成 | 仅报告：现有 Ch27 要求分开结构验证与任务真实性，有限合成比较不替线上检索验收 |
| [Diffusion under data constraints v1](https://arxiv.org/html/2507.15857v1#S4) | 2025-07-22 | 固定唯一训练数据，增加重复暴露后，受测扩散/AR 验证损失排序可换；2+2+2=6 | 标准完成 | 仅报告：保 unique tokens、总 FLOPs、下游和生成预算四个分母，不用受限拟合换通用定律 |
| [CoLD v1](https://arxiv.org/html/2507.15698v1) | 2025-07-22 | 用内容近似固定的长短对与 PRM 重排分开核长度捷径；2+1+2=5 | 标准完成 | 仅报告：对照受改写同义、任务和已采候选限制，不定义通用长度罚 |
| [GUI-G² v1](https://arxiv.org/html/2507.15846v1#S4) | 2025-07-22 | 只采良性离线测量，连续位置反馈和是否命中框须独立评价；2+1+2=5 | 标准完成 | 仅报告：离线定位读数不认证界面可执行或多步成功 |
| [Draft-based Approximate Inference v2](https://arxiv.org/html/2506.08373v2#S6) | 2025-07-22 | 同家族重要修订：新增 SpecPrefill 对照和首 token 评价边界，不重复评分 | 深入完成 | 仅报告：同主缓存数不等同 draft 工作，v2 不能替草稿不同的统一预算或质量保证 |
| [APIGen-MT v4](https://arxiv.org/html/2504.03601v4#S5.F6) | 2025-07-22 | 同家族重要修订：Retail 的 Fig. 6 读数发生变化，不重复评分 | 深入完成 | 仅报告：保更正后的局部图证，未查到更正原因或重跑 |
| [ChronoSense v2](https://arxiv.org/html/2501.03040v2#S4.T1) | 2025-07-22 | 同家族重要修订：扩大测试人口后部分 few-shot 方向变更，不重复评分 | 深入完成 | 仅报告：保评价人口区别，不能把两个版本的差额当单因素 |
| [LLM Intrinsics v2](https://arxiv.org/html/2504.11704v2#S3) | 2025-07-22 | 同家族重要修订：新增查找策略反侧与跨底座评价，不重复评分 | 深入完成 | 仅报告：保固定检索口径，不认证标签变化、迁移无损或服务净省 |
| [ChartScope v1](https://arxiv.org/html/2507.14298v1#S3.SS3) | 2025-07-22 | 同家族重要修订（新 ID）：在既有图表评测定义上加 MMC 和 ChartX 的对比，Chart-to-Table 未同向，不重复评分 | 深入完成 | 仅报告：特定合成及人工筛选测试的分母，非新式图数据抽取或普适视觉评价 |
| [StableAnimator++ v1](https://arxiv.org/html/2507.15064v1#S4.SS5) | 2025-07-22 | 仅采几何条件失配的窄消融，区分无学习预测与完整对齐；2+1+2=5 | 标准完成 | 仅报告：固定失配测试的对照不能推出身份、物理或跨域可靠性 |
| [Search-R1 v4](https://arxiv.org/html/2503.09516v4#S4) | 2025-07-22 | 同家族重要修订（Replacement #1187）：新增 Rejection Sampling 实验对照，不重复评分 | 深入完成 | 仅报告：新增基线改变比较边界，不证明固定预算下 RL 单因素收益 |
| [Plan for Speed v2](https://arxiv.org/html/2506.19037v2#S4.SS3) | 2025-07-22 | 同家族重要修订（Replacement #1306）：新增 BBH/MMLU-Pro 及日程和规划器拆项，不重复评分 | 深入完成 | 仅报告：同报告的步次预算与准确率，不能替代墙钟、资源或通用调度决策 |

## 4. 证据与知识整合

### [Mangosteen](https://arxiv.org/html/2507.14664v1)

New #230，§5、§6.1 Tables 3–4。CommonCrawl 按语言过滤、质量筛选、去重、内容筛选形成顺序变体，每档训练 GPT-2 的 token 预算为 10B；原料 202M→约 25M 是网页文档数量，不是训练 token 预算。关键反侧是已经处理过的 FineWeb2：同样 10B 选样，本地管线再过滤后 Thai 评测总体略降，不能由原料实验推出重复净化总有效。条件是特定 Thai 任务、采样和既有清洗状态；还要计被删除覆盖、处理和标注代价，不用 8B 继续预训结果反签逐环因果。

### [AgentFly](https://arxiv.org/html/2507.14897v1)

New #359，§2.1–2.3、§3 与正文实验。工具输出是后续可见上下文而非模型生成动作，mask 限定其训练资格，不意味着擦去观察；执行上，各链独立穿过生成、等待工具和恢复，verl/vLLM 作为其生成后端。这两条改动分别影响训练语义与等待成本。报告的任务训练结果并非固定轨迹、失败或超时分母下对异步与同步做独立墙钟消融；不认异步通用加速，也不由较高任务回报签工具权限或 credit 正确。只看执行接口与非操作评价。

### [Being-H0](https://arxiv.org/html/2507.15597v1)

New #684，§3–4、§5、§6.6 Table 7。多来源人类观察先对齐到部件动作表示，再做目标平台适配，不能用毫米级手部重建认证机械手任务。在每项 20 次初始位姿随机试验中，固定架构的 InternVL3 未做物理指令预训对照；以 Pick-Place 已见物为例，Being-H0 0.75、GR00T N1.5 0.75，而新物和干扰物是另外列。任务分项、平台和目标数据仍有条件，外部基线与作者模型不自动等示教训练预算，不给真实环境安全保证。

### [Small LLMs / Theory of Mind](https://arxiv.org/html/2507.15788v1)

New #780，§3.2、§5、Table 1 与 Fig. 1。HiToM 的同族未见四阶可以明显改善，不能用标题抹去该结果；跨 OpenToM 的叙事分布和 FANToM 列式输出迁移并没有因此稳定改善。三类留出均未用于该主试验训练和验证；后文显式使用四阶训练的消融不属于这一主评估。该反例支持训练内、同族未见阶数外推与跨分布／输出格式迁移分账，而非证明 RL 学不会通用推理或模型具有人的心智。

### [LEAR](https://arxiv.org/html/2507.15586v1)

New #678，§4.3–4.6 Tables 4–6。分别给完整上下文、理由或抽取证据作答题输入，最低限度能区分压缩与单题回答代价，不能以 EM 替证据召回。7B 的抽取答案与理由答案可不同；奖励曲线中的生成器不是 Table 4 的生成器。Table 5 的 1.5B、单 A800、batch 64、max_new_tokens 768 下，短输出基线仍可因长度分散更慢；不要把证据提取阶段的秒数或 token 压缩比写作完整 RAG 的线上 P99 和成本。

### [Qwen3-Coder](https://qwenlm.github.io/blog/qwen3-coder/)

发布文和[窗内模型卡](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/blob/7dd863cfab5d9e28c4390dc7d8e47cdc7f9fc011/README.md)支持分别写原生 256K、YaRN 外推 1M。训练方面公布可并行运行的独立环境数量与执行反馈，报告 SWE-bench Verified 的测试设置；训练并发不是测试时推理轨迹预算，公开说明没有足以将该分数单独归因于环境数量的等预算对照。模型卡的提交与之后的 parser 文件改动分开，不倒填兼容性，不取操作性例子或安全结论。

### [Characterizing Communication Patterns in Distributed LLM Inference](https://arxiv.org/html/2507.14392v1)

New #104，v1 §IV/Table II、§V-C/Fig. 8。在单请求的 Llama-3.2-3B、128 输入／128 decode token、每节点四张 H100、节点内 NVLink／节点间 InfiniBand 的约束内，TP 从同节点的 4 到跨两节点的 8 时，TTFT 约 90→30 ms，但 TPOT 约 0.86→11.56 ms、整体时延约 210→1,520 ms。作者显式禁用 vLLM 自定义 allreduce 和编译，使用 NCCL 2.21.5，不能把该对照当当前默认内核、并发或尾延时。字节量不等暴露在关键路径的 collective 时钟；单轴 SLO 通过不够，增加 PP 也不是对交互 workload 的免费替代。

### [Efficient LLM Inference](https://arxiv.org/html/2507.14397v1)

New #107，v1 §§2–3、§§4.4–4.5/Fig. 3 与附录 E。分析模型分带宽读、计算及暴露的同步，DeepSeek 分支另算专家不均衡；不能用内存带宽反演同步。Fig. 3 固定 Llama3-405B、128K、batch 1，以 200 ns 的 TP8 为参照，对 TP128 扫 200 ns～10 μs，分别在 HBM3、3D-DRAM、SRAM 档内看取舍；不假定 TP8 与 TP128 的聚合容量或带宽相同。附录 E 同 405B/H100 的单个 GEMV，估 146 μs 而实测 736 μs，说明模型不能替服务实测。所见临界点只属假设芯片、同请求形状和模型条件，不把 1 μs 写成普适部署阈值或 SLA。

### [The New LLM Bottleneck](https://arxiv.org/html/2507.15465v1)

New #626，v1 §§V–VII/Eqs. 10–13、Figs. 9–11。拆 core attention 的运算/读取比与每专家 token 数；Eq. 10 在近均匀路由及指定 EP 布局下用平均专家批估接近 roofline 转折的参考点，非不满足便不能运行的硬门。MLA 减少 KV 字节有时可换更大批，MoE 则另付权重驻留与 dispatch/combine；容量上限、TPOT 预算与有效专家批分别验。Fig. 9 的 32 B200、8192 长度跨模型结果，不能和 Fig. 10 的 64 卡或 Fig. 11 的 32 卡加 XDR 当同配置链路消融。慢链路是单独的边界检查；不作生产实测、普适硬件或服务调参结论。

### [Kimi K2 技术报告首次完整提交](https://github.com/MoonshotAI/Kimi-K2/commit/776a8c9afefa83429412a0f8fcea402f284bab6c)

与[07-11 模型发布](../12/README.md)是同一家族，保模型日，不重叙 QK-clip 和偏好评分。最早固定 [PDF](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/776a8c9afefa83429412a0f8fcea402f284bab6c/tech_report.pdf) §3.3.1–3.3.3/Fig. 10 讨论共享设备、同步的 rollout 与 trainer：节点侧权重中转从训练引擎取本地分片，逐参数流水广播，每个推理 rank 只装它所需的部分。相较只发送目标分片，多搬 bytes 换训练布局与推理消费的较少耦合；不能把“全部参数均广播”读成“每卡同时保有完整模型”。Appendix G/Fig. 13 另将 H2D、广播、load 分阶段；H800 的共享 PCIe 在并发 H2D 与广播时饱和，作者实际回退先做同步 H2D，再重叠广播与装载。报告的换权耗时不代表训练总账、通用吞吐，且未披露可独立核验的原子激活、跨轮故障恢复与在途请求策略。`Checkpoint Engine` 是这个交付过程的组件名，不等含优化器和进度的可恢复 checkpoint。两次随后 PDF 更新不另算家族，以上取 v1 固定仓文档。

### [Unary Feedback Optimization](https://arxiv.org/html/2507.14295v1#S3.SS3)

New #69，精确 v1 §§3.2–3.4、4.1–4.2 和 Table 1。用可信答案检查器在失败后产生单比特观察，同题下一轮同时看到以前尝试；训练仍是 PPO，另有较晚成功折减、重复惩罚和格式惩罚，不能把结果只归给“再试一次”的文案。Qwen2.5-3B-Instruct、200 更新、5 回合评价，MMQ-Math 训练的单轮 RL 对比加 5-turn UFO 为 79.7→88.5；换 HotPotQA 训练后 TheoremQA 列 31.8→29.2，是同训练集的单轮 RL 对照；§4.2.1 的 +0.9 则相对未做 RL 的 28.3，不合并两种基线。基线独立采样与顺序获得反馈的成功率分开；同为最多五份答案并不等同墙钟、总 token 或相同标签可见性。训练 10 回合未在五回合评价显示显著追加收益；带真值的封闭环境不能模拟不确定用户反馈。Ch32 已写环境观察不等策略动作；这里保不同训练和评价人口的具名对照。

### [Selective Translation](https://arxiv.org/html/2507.14304v1#S3.SS2)

New #74，精确 v1 §§3.1–3.5、4，Tables 1–3。选择性 Llama-3.1-405B 译路在整条指令/回答中保留代码、公式、URL 及需要保持的结构；再把译文与原英语分别配给 SFT 和 DPO，不把结构保存等同译义无损。固定 Hindi-4B 基座，200K 英语加 60K 印地语的 SFT，LLM 选择性译路与 GCP 的 GSM8K-Hi 为 42.15 对 38.36；60K 属过滤子集，到各加 200K 未过滤样本时方向变为 43.44 对 44.50。两种译器同时变化，且混配与只用印地语改变了总样本量，不隔离结构保留的单独因果。过滤后部分指标提高也有方向相反的切片。训练预算、译文结构回归与原语言能力仍需分开验，不推广到其他语种、任意译器或同质量省费；选择性转换分支仅作 Ch27 数据验收的对照实例。

### [NPUEval](https://arxiv.org/html/2507.14403v1)

New #109，v1 数据集、实验与附表。按相同目标 AMD NPU/编译器验证代码功能，再算向量化指标；模型生成效果可对编译反馈和例子分别变化。R1 选中核超过 50% 向量化，102 个算子全体均值约 10%，且后者包含编译反馈/示例的实验条件。不能拿表现最好的算子替分母，也不能由向量化率直接推时延、功耗或移植性。编译、重试、候选与硬件计时都付费；Ch66 的功能、真实执行与资源指标分责保留。

### [Cleanse](https://arxiv.org/html/2507.14649v1#S4)

New #222，v1 §3/Eq. 3、§4/Table 1。以语义聚类把簇间相似从整体相似的贡献里分开，目的是反映样本竞争解释；同四个模型双 QA、固定正确标签 ROUGE-L 阈值与定好的语义模型比较整体 cosine。与 cosine 相比，LLaMA-7B 第二列 AUC 78.5→79.4 但 PCC 48.4→47.6，不能照总结写各量尺均优。多次采样、语义模型和聚类成本不等零；一致地错、参考措辞造成错标和换域阈值都要留对照。

### [Long CoT / Long Context](https://arxiv.org/html/2507.14849v1#S2)

New #336，v1 §§2.1–2.3/Table 2。以不同文档位置和输入长度测单跳取证，分开基座直接 QA、同基座 Zero-CoT 与经蒸馏 checkpoint；蒸馏一臂同时改变训练和生成模板/预算，不是仅拉长答案。各模型和位置上的读数不同，不能把平均 EM 变成所有远端证据的可读保证。必须另验原文命中、回答准确、输出与计算预算，结论只覆盖该单跳构造而非多跳推理或任意检索架构。

### [Feedback-Induced Performance Decline](https://arxiv.org/html/2507.14906v1)

New #365，v1 §§III-B、IV-A–C/Tables II–IV。三种 MiniGrid 配置逐步叠加任务反馈/历史，比较固定模型的任务累计回报和成功读数。16×16 同邻接对照中，加入更丰富反馈后 Llama 0.313→0.448、Qwen 0.742→0.776；故不能说每一步都退，加入回合内 PF 的下一臂已反向（Llama 0.000、Qwen 0.262）；再下一行的跨回合 PF 才有作者所称的学习阶段（Llama 0.000、Qwen 未列），都不能当纯提示长度因果。有的反馈项同时改 token 预算、向模型暴露信息和状态格式，增加评估人口、生成与状态成本。只取良性模拟的评价反侧，不采控制流程。

### [Latent Denoising Tokenizer](https://arxiv.org/html/2507.15856v1)

New #812，v1 方法、Table 1–2。给视觉编码器输出的 latent 加噪并训练去噪，目标是让生成器消费表征，不只追求图像重建；六种不同 AR/非 AR 模型分别评估。Table 1 在各自最优 CFG 的比较里，MAR-VAE→l-DeTok 的 MAR FID 3.71→2.43、RandomAR 11.78→5.22；同时对比的若干语义蒸馏 tokenizer 在 AR 与非 AR 的相对顺序不恒定。比较必须留统一训练预算、容量和译码器身份，第二表的长训练及译码器再微调读数不混合，不从 rFID 推普适生成。

### [Omni-Think](https://arxiv.org/html/2507.14783v1)

New #295，v1 §4、Tables 1–2 与 Fig. 5。先组有规则答案的训练任务，再加入由生成偏好 judge 评价的任务，对照反向课程、联合训练与 TIES 合并。Table 1 的反向课程是顺序反侧；Table 2 中 Business 子项 curriculum 47.53、joint 49.81，不能由总体均值推各域都更佳。规则、judge、任务比例与训练步共同变动；标注、生成评审和旧能力复验都有成本，多任务保留不保证单一偏好尺度或净优。

### [SegQuant](https://arxiv.org/html/2507.14811v1)

New #315，v1 §§3–5、Table 4/Figs. 9–10。按实际子图/输出职责分段校准；在偏态激活用正负不同 scale 以保小范围细节，两种机制的输入与作用位置不同。SD3.5/MJHQ W8A8 比较分段、双尺度和组合的质量；RTX 4090 Figure 10 的 INT8 用 SmoothQuant、INT4 用 SVDQuant，分别报告单步端到端时间、峰值显存和仅计 backbone 的模型大小，且额外分段/双尺度产生运行开销。留同位宽、画质与完整采样回归，不能推所有扩散任务用同一数值策略或端到端必省。

### [SASFT](https://arxiv.org/html/2507.14894v1)

New #358，v1 §§3–5、Table 3。定位与目标语言有关的 SAE 稀疏特征，据预估均值监督 pre-activation，而不是各处强制清零或只按输出语言奖。Gemma-2-2B、230k 的 any→zh，普通 SFT 1.02、零目标 0.78、原 SASFT 0.32；any→ru 的零目标与原 SASFT 同为 0.15，不能照作者概述说每配置严格更好。识别器、SAE、训练和原能力回归均需预算；降低误切换不等数学过程、所有语言、翻译或文化表达无损。

### [U-MARVEL](https://arxiv.org/html/2507.14902v1)

New #362，v1 §§3.1–3.3、Appendix E/Tables 13–15。将 decoder-only 视觉语言模型变为检索向量产出端；双向注意力后对非指令 token 做均值汇聚，向量交索引和召回消费，随后分别改难负例的采样、以重排教师蒸馏。Table 13 的阶段连续增加，后段收益不能当三个独立处理的加和；Table 6 的继续采难负、蒸馏、教师重排 Local/Global 分别是 62.2/60.0、63.2/60.7、64.5/61.7，移除重排不保同分；本地候选和全局池是不同分母，五训练/三留出任务也不是任意分布偏移。采难负、教师重排与分阶段编码器适配有实际成本，最终部署少一个 re-rank 不证明结果保全、真实 RAG 整链净省或不需要原证。

### [Brittle Mechanical World Models](https://arxiv.org/html/2507.15521v1)

New #650，v1 Studies 1–3 与 Tables A3–A4。粗排组件的伪系统很容易靠外观取线索；另一组外形相似、组件貌似连接却不传力，判断才要求更细连通关系。文中对照平均 accuracy 80.7% 与 50.8% 是两种测试，不能和摘要 F1 混写。均是用编码后的示意表述测试受测语言模型；模型可依据数量等启发式，也未在匹配变化中证实际受力机制。保构造对照、任务难度和样本预算，不外推任意物理预测、安全或有无世界模型。

### [Bilingual LLM Reasoning](https://arxiv.org/html/2507.15849v1)

New #807，v1 §§3–4、Figs. 6–7。保持输入语言，对 QwQ32B-preview 对照允许切换和受限单语解码。在中文 MATH500 上限制纯中文，作者报准确率少 5.6 个百分点；Gaokao Cloze 同类限制反而更好。输出语言正误、内部推理行为、附加 probe 调用和任务成功分别计费；受限解码同时改了搜索空间，不能因此认 RLVR 单因素因果、语言混合普遍有用，或直接用它改最终用户语言约束。

### [WebShaper](https://arxiv.org/html/2507.15061v1#S4.SS3)

New #431，v1 §§4.3.4–5/Fig. 7。合成信息问题前以集合和跨关系支持表达推理结构；与纯自然语言改写的比较不是同一组控制。层式与串行扩展另固定 formalization 和 Expander，三种 Qwen 大小/变体各自做 SFT；验证采用作者选定基准，不能由训练结果给真实网页、问答必需性或所有等 token 成本授权。结构校验、扩展调用、资料核查与下游归因须计；只取良性数据生成，不打开或复现网络执行。

### [Diffusion under data constraints v1](https://arxiv.org/html/2507.15857v1#S4)

New #813。§§3–4 把 unique tokens 固定 25M／50M／100M，再扫训练 FLOPs、参数和重复轮次，不按见到的 token 总数当独立新样本。Fig. 1 在 Chinchilla 一次资源线附近 AR 较好，延长训练后受测扩散验证损失可较低；Fig. 2 的 100M 唯一数据网格内，扩散最优格为 500 epochs（该图比较网格），AR 最优格约 50，不是跨规模的最佳轮次。§5 随机 mask 提供更多条件组合只是可能解释，未独立排除架构、目标或梯度差异。下游测量、预训练 compute 及迭代生成费用分别记录，不能从 loss 交叉宣布线上吞吐或较多数据时同样反转；Ch7 的受限 scaling 解释不变。

### [CoLD v1](https://arxiv.org/html/2507.15698v1)

New #735。方法与实验将已配对的长短过程步骤拿来估计奖励的长度依赖，再在选答时用偏差修正；长短改写仍可能改变有效内容，相关降低不等已识别因果或步骤均正确。§4/Table 2 的数学 best-of-16 从固定已采回答按步骤最低分重排，不等让整模型训练后产生更高收益。受测 Base-PRM、Llama-3-70B 下，不联合训练时 MATH500 从 44.8／555.7 到 48.0／370.4（Arithmetic ACC、平均长度）；另一消融的无 penalty 也是另一设置，不能混成单开关。配对制备、PRM/偏差估计和全部候选须付费；Ch31 仍用独立 outcome、长度和评分人口分账，不写默认短优先。

### [GUI-G² v1](https://arxiv.org/html/2507.15846v1#S4)

New #805。只取良性截图的离线定位评价：命中框的二值目标和连续位置反馈不是同一训练信号。§4.3/Table 2 的作者消融报告连续反馈 93.3%、Point 臂 87.4%，Fig. 4 的距离曲线另外只选 10 个基线先错样本，每点八次响应；不把十样本轨迹当整集。Table 3 的 ScreenSpot-Pro 总体则是 GUI-G²-7B 47.5 对 SE-GUI-7B 47.3，Icon 19.6 对 21.0，表明困难元素有反侧，而且跨模型表不是单改 reward 因果。标注框尺度、预测预算和离线协议要冻结；不采用实际操作路径，也不授多步执行、权限或安全结论。

### [Draft-based Approximate Inference v2](https://arxiv.org/html/2506.08373v2#S6)

Replacement #1288。相对[固定 v1](https://arxiv.org/html/2506.08373v1)，v2 §§2、6/Table 4–5、Fig. 6 加 SpecPrefill 基线，而不是另一个新的原机制。v2 的 Llama LongBench 同目标模型的保留 prompt token 上限 `Cmax=1024`，SpecPC/SpecPrefill 平均 43.73／43.00，few-shot 59.74／62.18 反向；同主缓存上限不等辅助模型前向、预读长度或全部计算相同。单 H100 的 TTFT 只评到首 token，不能算解码、真实请求 goodput 或普适质量。只保修订增加的对照和分母，不重复评分、不动旧日期或 Ch45/Ch46 的职责。

### [APIGen-MT v4](https://arxiv.org/html/2504.03601v4#S5.F6)

Replacement #1222。与 [v3 图 6](https://arxiv.org/html/2504.03601v3#S5.F6) 的实际两个 SVG 图对读：默认用户模拟的 Retail 曲线在 k=1，GPT-4o 约 .46→.63、Claude 约 .50→.70，只是图坐标近似，不当表值。Airline 子图未见同量级变更；修改说明只写图有误，未证重跑、不同协议或真实代理质量提升。保 [独立图证](../_sources/daily-20250723/REVIEW_HUME.md#三项直接版本差分)，不重评家族或写 Books。

### [ChronoSense v2](https://arxiv.org/html/2501.03040v2#S4.T1)

Replacement #1114。对照 [v1](https://arxiv.org/html/2501.03040v1#S4.T3)，每个关系/时间运算测试单元由 50 到 500，训练/验证仍 4,000/500。Allen 的 Gemma2-9B（v2 标 -it）1→3 shot 从 .74→.79 变为 .75→.26，GPT-4o 三样例仍 .95。复制旧表会错写 few-shot 的受测反侧；模型身份、采样和子集未配平，不能全归测试量，不改原技术日期或推作用于所有任务。

### [LLM Intrinsics v2](https://arxiv.org/html/2504.11704v2#S3)

Replacement #1235。与 [v1](https://arxiv.org/html/2504.11704v1#S2.SS2)对读，v2 表 2–3 的旧值只更换了 LoRA 底座标签，而 v2 表 6 仍写 3.2，不能把这些数作为 3.3 的无损迁移。实际新增表 8–9：Query Expansion / Query Rewrite LoRA 在 top-50 Recall 为 87/84，RAD-Bench@50 67/68，两个指标方向不同；附录表 23 的跨底座 MT-RAG answerability weighted F1 为 90.5→90.0。配置、候选数量与实际检索成本单核，复用 Ch76 的多目标评价，不另外定默认。

### [ChartScope v1](https://arxiv.org/html/2507.14298v1#S3.SS3)

New #70，以新 ID 公告的实质评价差额。[同作者 ChopinLLM v3 §2.3、§3.1](https://arxiv.org/html/2407.14506v3#S2.SS3)已经给出 20 类图、三层问题、部分无显式标注、可答性和正确性，以及 Chart-to-Table、PlotQA 等旧评价，不重收该部分。仅记录 [本窗 Table 2](https://arxiv.org/html/2507.14298v1#S4.SS2)新增的真实 MMC 与合成 ChartX 比较：同列 3.1B@768 的 ChartScope/TinyChart 在 MMC 为 .59/.57，ChartX 为 35.7/33.4，Chart-to-Table 却为 93.3/93.8；ChartMoE MMC .77 另用了该集合的训练数据，不能混作同训练人口。不同数据配方及训练预算未配平，不能用表中差额隔离双路径、外推底层读数或采用为新训练规则。沿用 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)分开证据可用性与任务结果的既有评价义务。

### [StableAnimator++ v1](https://arxiv.org/html/2507.15064v1#S4.SS5)

New #433。[旧版](https://arxiv.org/abs/2411.17697v1)已有图像条件和生成主干，不重收。仅用 §IV-E Table III 中的几何条件对照：MisAlign100 人为施加视图条件失配，作者报告去掉学习预测与完整对齐的平均姿态欧氏距离是 .345/.105，FVD 为 571.56/384.27；普通旧基线同时改变了更多模块，不能替这次局部消融。100 个未见视频的所测扰动之外，未验证新的姿态、观察噪声或真人身份一致性；也不推导实机状态或部署算量。只保几何输入质量与输出指标的分工，不记录身份处理、复现或实际操作。

### [Search-R1 v4](https://arxiv.org/html/2503.09516v4#S4)

Replacement #1187。与 [v3 §4/Table 2](https://arxiv.org/html/2503.09516v3#S4) 相比，v4 为两个 Qwen2.5 尺度增加 Rejection Sampling 行，旧 Search-R1 行未改。七个问答集平均 EM 在 7B 档新增基线 .348，对 Search-R1-base .431；3B 档为 .265 对 .303，且 3B 普通 RAG 为 .270，反高于新增基线。3B 的 Bamboogle 上新增臂 .210 又高于 Search-R1-base .088，平均优势不能代单集方向。§4.2 尝试共享原始数据和检索环境；新增臂每题采五条候选并保留结论正确的轨迹，不能据此认为与在线臂的学习轨迹人口、采样全费或底座后训练状态已配平，不能从新行证明在线 RL 一般强于离线选择。§4.3 的检索协议共用 2018 Wikipedia、E5 和 3 篇返回文档，以 NQ/HotpotQA 的原训练集构造训练问题。训练硬件与 FLOPs 未在该行披露；这不是同预算吞吐比较。[Ch76](../../../../books/part-07-agent/76-rag.md) 的检索与生成分别评估不变，不另写模型机制。

### [Plan for Speed v2](https://arxiv.org/html/2506.19037v2#S4.SS3)

Replacement #1306。[v1](https://arxiv.org/html/2506.19037v1)已提出调度和置信度规划，新增的是 v2 §§4.3–4.4 的更广任务评测与拆项。Table 2 的 LLaDA-Base B=32，MMLU-Pro 在 Conf./DUS 为 24.11%/32.50%；表的标称 6.4×是调用/步次预算，未证墙钟。Table 3 另固定 GSM8K 的 300 样本，B=16 Base 的置信度规划由固定日程 55.00 到 dilated-incremental 49.33 反退，同日程再改 DUS 规划器才为 61.33。§4.1 给标称倍率的分母是相对逐 token 方式的去噪调用数，B=32 为 32/log₂(32)=6.4。换了并行块宽，单次去噪实际工作量及额外规划成本也可能改变；这一对照没有墙钟、硬件或并发组，不用摘要的速度措辞补齐。[Ch44](../../../../books/part-05-inference-system/44-decode.md) 仍把单步开销和需要多少步分开，不写在线调度默认。

## 5. 缺口与下一步

**本窗可执行项已闭合。** [35 项实证与日级](../_sources/daily-20250723/REVIEW_HUME.md)均已读回，Kimi Ch36 实际书稿及前后衔接独立通过。以下是只在有新证据时重开的保留，而非待放宽的准入。

**归属隔离。** [首批准入的日期边界](../_sources/daily-20250723/INDEPENDENT_ENTRY.md)分别记录：SpeedLLM 有同核心会议和冲突日期角色，OCRM 有窗前接收通知但无可定日的早期全文，GR-3 论文卡标 07-21 而本日 Blog 和公告为 07-22。LaCache 的 [v1](https://arxiv.org/abs/2507.14204v1)有同核心 ICML 2025 标记与[会方条目](https://proceedings.mlr.press/v267/shi25b.html)，会期 07-13～19 不等首次全文可得；作者仓限定日前历史 403，不绕，需可定日同核原件或明确的本次差额。均不先列作确定首公开的正选，也不挪既有日期。混元完全停查。

**本窗终态保留项。** 主 Anthropic Research 列表、Google Research Pubs 日期片、Meta FAIR Publications、智谱 Research 与 MiniMax 技术及 Agent 历史流只在具名当时记录可正常取得时重开，OpenReview 的缺少同核定日正文按上述条目单列。已核实的分流范围见 §2；不把可见选编、日期线索或停查来源当完整覆盖，不用于正面证据、不进入 Books、不支持无遗漏断言。

[#312 Alignment 同家族](../_sources/daily-20250723/REVIEW_HUME.md#312-安全处置及-2-可用来源表述)登记权威发布日期与数据来源审计警示；技术细节隔离不进入正面采用或 Books，不取训练构造、实施或复现。

另外，#539 的正常输入误报对照按场景分别选阈值，不能用来认证全局固定阈值；#546 的英语单轮条件化读数不是自然故障率。两条只留非操作安全证据边界，不入候选或 Books，需可独立读取、分母明确的正常输入测试才重开。

## 6. 复核

复核者：Hume（日级，非作者）；Epicurus（首批准入）；Avicenna（补批及三条推理段实证）；Gibbs（Kimi 实际写后）。
结论：通过

[独立日级回执](../_sources/daily-20250723/REVIEW_HUME.md)关闭来源有界覆盖、35 条实际证据与 Books 处置；5 条已有章节覆盖、29 条仅报告、1 条整合已写后复核。结构与差异检查另行通过，不替代语义验收。
