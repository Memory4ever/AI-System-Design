# Daily Research — 2023-05-20

**规范：** V3
**窗口：** 2023-05-19 ～ 2023-05-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:14:00+08:00

## 1. 结论

已恢复本窗 arXiv 官方综合公告，三栏共 651 条，不等候选量。[两批准入](../_sources/daily-20230520/ADMISSION_INDEPENDENT.md)和[独立定向补检](../_sources/daily-20230520/FINAL_INDEPENDENT.md)后，36 个首次事件和 5 个重要修订通过语义验收。两个反例是：模型自评分会否决某些已解状态，MAE 在同量级算量下也可能变慢。专用推理芯片的受测收益与大集群实际建成是不同性质的证据。Google 的两个博客条目是已有成果的解释或回顾，不重新计入。TrueTeacher 的 Ch66 已完成写后复核；同期源限制列 §5，不计为来源覆盖通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)解析 1,492 个日期，本窗 0；[同期 Research](https://web.archive.org/web/20230519102021id_/https://openai.com/research)两份正文实际回放，索引已渲染的最新研究条为 05-09。 | 已检查 | 仅同期可见索引与现存 RSS 的可验证范围。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当窗精确 Wayback CDX 200/空。 | 受阻 | 需要可按 05-19 检查的同期目录或具名论文。 |
| SRC-GOOGLE-AI | [官方 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-18T16%3A00%3A00Z&published-max=2023-05-19T16%3A00%3A00Z&max-results=50)两条已定本窗并与先行版本对照。同期 Pubs 正文与其数据文件已恢复，2023 年 225 行只有年份粒度；旧 DeepMind Publications CDX 空。 | 受阻 | Blog 范围已检查；论文目录需同期逐日变更索引或具名原件，不能按快照日认领全表。 |
| SRC-META-AI | [FAIR 旧 Publications](https://ai.facebook.com/research/publications/)本窗精确 CDX 200/空；[Meta 官方基础设施发布](https://about.fb.com/news/2023/05/metas-infrastructure-for-ai/)的 GMT 原字段落窗，已按 MTIA v1 和 RSC 二期两件事核。 | 受阻 | 已核新闻线；FAIR 论文目录需要本窗可定位索引或具名原文，不能由工程公告代替。 |
| SRC-QWEN | 官方技术入口精确 CDX 200/空，[04-11 公开活动](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为近窗年代背景。 | 受阻 | 未恢复 05-19 技术目录。 |
| SRC-DEEPSEEK | [注册主页](https://www.deepseek.com/)精确 CDX 200/空。 | 受阻 | 需同期目录或具名研究事件。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)本窗精确 CDX 200/空。 | 受阻 | 缺可裁 05-19 的模型、长上下文或 Agent 原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问任何批准范围外的替代入口。 | 受阻 | 仅用户授权恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX 200/空；[ChatGLM-6B 当窗提交](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-05-18T16%3A00%3A00Z&until=2023-05-19T15%3A59%3A59Z&per_page=100)返回空列表。 | 受阻 | 单仓查空和索引缺口不代研究正文。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按语言与内容类型共四路 11/0/0/0，无下一页；PublishDate 当窗无结果。 | 已检查 | 限当前可切分年档。 |
| SRC-BAIDU-ERNIE | 旧文心技术博客[精确日期 CDX 重试](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&matchType=exact&from=20230518160000&to=20230519155959&output=json&filter=statuscode%3A200)实返 200/空，[官方 develop 分支当窗 API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-05-18T16%3A00%3A00Z&until=2023-05-19T15%3A59%3A59Z&per_page=100)实返 200/空。 | 受阻 | 两入口不代日级研究公告，有同期技术原件才定点重开。 |
| SRC-XIAOMI-MIMO | [发行人正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 模型线为 2025-04。 | 不适用 | 仅 MiMo 模型线。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)当窗精确 CDX 200/空。 | 受阻 | 缺日期可核的研究目录或具名公开原件。 |
| SRC-ARXIV | [窗内实际原榜](https://web.archive.org/web/20230519112955id_/https://arxiv.org/list/cs/new)三段均 Fri 19 May，376 New、54 Cross、221 Replace，页位 1–651；[定向筛选](../_sources/daily-20230520/DISCOVERY.md)及独立补检补入 #200、#364、#376，五项重要更版与代表排除见 §4 和[独立回执](../_sources/daily-20230520/FINAL_INDEPENDENT.md)。 | 已检查 | 限已声明的主题、窗口和原榜，不等宽榜全文审查。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PYoCo](https://arxiv.org/pdf/2305.10474v1) | 2023-05-19 | 将独立图像噪声先验改为相关视频先验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已区分时间相关先验与条件反馈，当前对照不新增通用配置。 |
| [KaRR](https://arxiv.org/html/2305.10519v1) | 2023-05-19 | 多种表述代替单模板的事实模型评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限特征、人评与 logits 门槛，不作为模型知识量。 |
| [Tree of Thoughts](https://arxiv.org/pdf/2305.10601v1) | 2023-05-19 | 以 thought 为状态的生成、评价和多路搜索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 分支预算与验证](../../../../books/part-07-agent/79-planning.md#search-based-planning-的边界)。 |
| [逐 token 隐状态分解](https://arxiv.org/html/2305.10614v1) | 2023-05-19 | 固定前向，把状态按各源 token 和 bias 划分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型个案和归因的条件边界，不当原始输入反事实。 |
| [PTQD](https://arxiv.org/html/2305.10657v1) | 2023-05-19 | 扩散量化噪声按相关项和残差校正，步级选择精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定扩散任务的校正与质量，不采用 bit ops 估墙钟。 |
| [Paxion](https://arxiv.org/html/2305.10683v1) | 2023-05-19 | 通过动作反义和时间倒放揭露仅靠对象的问题，并给冻结基座的监督适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时间与动作 probe 不替真实任务验证。 |
| [GPUSQ-ViT](https://arxiv.org/html/2305.10727v1) | 2023-05-19 | 同时约束稀疏格式、数值格式和目标 GPU executable；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化未必加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)。 |
| [TextDiffuser](https://arxiv.org/html/2305.10855v1) | 2023-05-19 | 布局模型交付字符 mask 给图像生成，字形与总体画质分别验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 文字条件读口](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)。 |
| [VideoFactory](https://arxiv.org/html/2305.10874v1) | 2023-05-19 | 在三维局部窗口内交换空间/时间 Attention 的读取角色；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时空窗口实验证据与扩大数据的变化分列。 |
| [Diff-Pruning](https://arxiv.org/html/2305.10924v1) | 2023-05-19 | 按一组活跃扩散步的梯度裁剪可移除结构；2 + 2 + 2 = 6 | 标准完成 | 仅报告：恢复训练和 step 重要度不代上线测量。 |
| [DragGAN](https://arxiv.org/html/2305.10973v1) | 2023-05-19 | 调整 latent 后在当前特征上定位按点编辑的控制误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成特征承担跟踪条件，不证明任意真实图像编辑。 |
| [SpeechGPT](https://arxiv.org/html/2305.11000v1) | 2023-05-19 | 离散语音、指令和可生成语音单元联合训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仍有单元提取、声码解码与独立语音回归需求。 |
| [PDDL 域内规划器](https://arxiv.org/html/2305.11014v1) | 2023-05-19 | 从解一题到合成能在同域复用的程序，对照反馈与留出测试；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 执行验证](../../../../books/part-07-agent/79-planning.md#plan-不是解释文本)，限普通符号模拟。 |
| [TrueTeacher](https://arxiv.org/html/2305.11171v1) | 2023-05-19 | 用教师给真实模型生成摘要打标，改变错误训练人口；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)，[实际独立 POST](../_sources/daily-20230520/BOOKS_POST_TRUETEACHER_INDEPENDENT.md)通过。 |
| [VisionLLM](https://arxiv.org/html/2305.11175v1) | 2023-05-19 | 以语言指定视觉任务与输出粒度，训练可控视觉词元；2 + 2 + 2 = 6 | 标准完成 | 仅报告：坐标 bins、任务模板和对象词表的条件证据。 |
| [Meta MTIA v1](https://ai.meta.com/blog/meta-training-inference-accelerator-AI-MTIA/) | 2023-05-19 | 推荐负载下专用计算单元、SRAM 与编译栈的匹配，复杂度改变相对利弊；2 + 2 + 2 = 6 | 深入完成 | 仅报告：专用 ASIC 发布与受控 DLRM 结果不确定 LLM 设备选型。 |
| [Meta RSC 二期](https://ai.meta.com/blog/supercomputer-meta-research-supercluster-2023/) | 2023-05-19 | 既定 16,000 GPU 计划的落地与三层互连拓扑披露；2 + 2 + 1 = 5 | 深入完成 | 仅报告：部署拓扑不是已测量的训练 goodput 或现代互连最优方案。 |
| [TIP-CLIP / Visualness](https://arxiv.org/html/2305.10434v1) | 2023-05-19 | 显式给非视觉查询共同的空图像目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：测试以英文图文和指定文本为限，分类分不是生成条件许可。 |
| [AnalogNAS](https://arxiv.org/html/2305.10459v1) | 2023-05-19 | 搜索显式考虑模拟存内精度、面积与测量残差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：验证的是受测芯片矩阵向量阶段的分类准确率，不是完整端侧图。 |
| [Masked LM scoring](https://arxiv.org/html/2305.10588v1) | 2023-05-19 | 评分时遮盖当前词内右侧 pieces，避免标签侧同词信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于指定双向模型的伪似然度量，不定义真实文本联合概率。 |
| [PiP-MColl](https://arxiv.org/html/2305.10612v1) | 2023-05-19 | MPI 把共享地址空间和多对象复制用于小消息 collective；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CPU 消息与平台条件不改 GPU collective 的算法责任。 |
| [Language Models Meet World Models](https://arxiv.org/html/2305.10626v1) | 2023-05-19 | 模拟轨迹采集增量和语言基座保留分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：虚拟家居轨迹与文本任务不证学到物理世界机制。 |
| [Brainstorm](https://arxiv.org/html/2305.10679v1) | 2023-05-19 | 写良性程序前生成、筛选多个方案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部多阶段采样，不是等预算搜索或生产运行保证。 |
| [Discriminative Stable Diffusion](https://arxiv.org/html/2305.10722v1) | 2023-05-19 | 冻结扩散特征后对其图文注意力做受监督判别读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：少样本、任务标签和读出条件限定结果，Attention 不认证因果。 |
| [CoFactSum](https://arxiv.org/html/2305.10736v1) | 2023-05-19 | 以文档遮盖/隐式反事实作为生成时的纠偏代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照以特定新闻摘要为限，不把代理当真实因果干预或事实裁判。 |
| [OpenShape](https://arxiv.org/html/2305.10764v1) | 2023-05-19 | 多源 3D 数据、骨架容量与近邻负样本的可分比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线识别与切片泄漏控制不能定义世界模型能力。 |
| [Catch-Up Distillation](https://arxiv.org/html/2305.10769v1) | 2023-05-19 | 同次训练对齐多步去噪预测，避免一概依赖先训教师；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一步实验仍另付蒸馏成本，未给同质量/硬件端到端收益。 |
| [DDLM](https://arxiv.org/html/2305.10818v1) | 2023-05-19 | 连续文本扩散按 token 实际变化提前停止；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前不变不是真值或普遍收敛判定。 |
| [UNIWEB](https://arxiv.org/html/2305.10998v1) | 2023-05-19 | 置信代理触发网页检索，显著片段预测是额外学习目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：触发、证据权限与模型训练成本不能合并。 |
| [LLMScore](https://arxiv.org/html/2305.11116v1) | 2023-05-19 | 全图、对象两种描述交给生成式裁判，检验组合视觉条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：描述器遗漏和人评分布未从裁判相关中消失。 |
| [Evidence of Meaning](https://arxiv.org/html/2305.11169v1) | 2023-05-19 | 保程序外观、改变操作语义的探针反事实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：读出与行为相关，不能把模型隐藏态中的可读性当模型内在因果。 |
| [PromptingWhisper](https://arxiv.org/html/2305.11095v1) | 2023-05-19 | 分离冻结模型的任务提示和外部视觉条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：声音及语言评估对照不支持可忽略外部模型/服务成本。 |
| [mLongT5](https://arxiv.org/html/2305.11129v1) | 2023-05-19 | 同系列分语种、输入长度测量已有长序列机制的有效范围；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未引入本窗的新注意力架构，可读更长与同成本最优分开。 |

| [X-IQE](https://arxiv.org/html/2305.10843v1) | 2023-05-19 | 同评分模型区分提示、输出格式与跨项读取的评价效应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部人评相关、格式失败与覆盖分母不能证明通用品质排序。 |
| [QA4RE](https://arxiv.org/html/2305.11159v1) | 2023-05-19 | 同任务改成候选问题接口后，比较模型、模板及无关系标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限文本抽取基准，无法归因预训练语料或一般提示收益。 |
| [Instruct2Act](https://arxiv.org/html/2305.11176v1) | 2023-05-19 | 普通仿真中拆分图像和掩码两种感知处理，核末端任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定桌面任务的组件消融，未将其作为真实执行或安全证据。 |
| [Bamboo v3](https://arxiv.org/html/2205.10505v3#A2) | 2023-05-19 | 相对 v2，新增 MAE 训练算量与实测吞吐并报；重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的实际形状/吞吐和质量各自核算。 |
| [Distilling Reasoning Capabilities v2](https://arxiv.org/html/2212.00193v2#S5) | 2023-05-19 | 相对 v1，新增 StrategyQA 分开标注事实与生成事实的反例；重要修订，不重复评分 | 深入完成 | 仅报告：支持分开核事实和最终任务，不从一个学生模型对照推出通用监督较优策略。 |
| [GRAIN v2](https://arxiv.org/html/2212.07634v2#S5.SS4) | 2023-05-19 | 相对 v1，新增结构规整损失与形状、时延、质量对照；重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) 已区分结构可执行形状、算量和实速。 |
| [Neural Comprehension v2](https://arxiv.org/html/2304.01665v2) | 2023-05-19 | 相对 v1，新增协作模块的同批同长延迟代价，未重新计旧编译机制；重要修订，不重复评分 | 深入完成 | 仅报告：局部执行开销，不推实际系统每请求延迟或通用正确性。 |
| [LMEye v2](https://arxiv.org/html/2305.03701v2#S4) | 2023-05-19 | 相对 v1，增加强基座同型对照、不同视觉任务反向变化和输出不合规的缺测；重要修订，不重复评分 | 深入完成 | 仅报告：输出接口影响分数，不把混合训练增益全归视觉读口。 |

[其余具名 Replace 的精确差额和关闭理由](../_sources/daily-20230520/DISCOVERY.md#当窗-replace-前后版本核对)。

## 4. 证据与知识整合

[首批 15 项确版证据](../_sources/daily-20230520/EVIDENCE_FIRST.md)逐篇绑定方法和对照。PYoCo 的两个相关方案在 IS、FVD 不同方向，不能从一次对照挑出通用噪声强度；Diff-Pruning 减少 MACs 的同时质量退步，筛评分的时间步比减少线上求解步是不同改变；ToT 扩搜索也不能免独立 verifier。精准对照支持这些限制，不声称复现、全预算节省或生产质量。只有 TrueTeacher 实写 Ch66，并通过独立写后核对。

### [PYoCo](https://arxiv.org/pdf/2305.10474v1)

v1 §3–4.3 把相邻帧的噪声相关性直接放进训练和采样的分布。UCF-101 无条件对照 mixed FVD 337.40、IS 52.71，progressive 对应 339.67 和 53.52，两个指标不一起改善；不与零样本文生视频合并比较。

### [KaRR](https://arxiv.org/html/2305.10519v1)

v1 §§3–4/表 3 以多实体别名和关系模板估计。在 GPT2-XL 的受限人工评估设置，所报 prompt variance 低于 ParaRel 与 LAMA@1；多个前向和 logits 限制可部署范围，不能把分数当知识量。

### [Tree of Thoughts](https://arxiv.org/pdf/2305.10601v1)

v1 §§3–4 的搜索把多方案生成、自评和回溯分开。Game of 24 的 4%/45%/74% 属不同路径宽度和预算，不能证明等成本策略优越；填字例中的 evaluator 会误剪正确状态。

### [逐 token 隐状态分解](https://arxiv.org/html/2305.10614v1)

v1 §3.1 固定本次 attention 与归一统计，再用局部线性分解得到来源贡献及 bias。§§4–6 的结果是归因/行为相关性或某些依存探针，并非移除 token 后前向也不变，不支持将预测概率归于唯一机制。

### [PTQD](https://arxiv.org/html/2305.10657v1)

v1 §4 区分可预测的关联误差、残差统计与步级精度。表 1 同 LDM-4、250 步、混合精度下 Q-Diffusion FID 9.97，联合校正 6.44，FP32 5.05。联合改动不擅归单组件，bit ops 不能代实际运行时间。

### [Paxion](https://arxiv.org/html/2305.10683v1)

v1 §§2–4 以时间倒放和动作反义对比对象替换。表 1 固定 InternVideo+4.2M Patcher，加入 DVDM 后四个探针均值 67.7→85.9；表内不含改成下游 fuser 的归因，余下原有任务另验。

### [GPUSQ-ViT](https://arxiv.org/html/2305.10727v1)

v1 §3 要求配对稀疏支撑、位宽和目标核同时匹配。表 2 DeiT-Tiny 224² 在 A100 对 FP32、batch 1/256 的 INT4 比较报告分别 1.39×/3.43×，同时改变稀疏和精度；AGX Orin 的吞吐批量为 64，不能横比同批。

### [TextDiffuser](https://arxiv.org/html/2305.10855v1)

v1 §§3、5 让布局生成和去噪分别消费关键词与字符 mask。表 4 的 MARIO-Eval 中 OCR 分数优于 ControlNet，DeepFloyd 的 FID 却优于 TextDiffuser；两种目标必须分评，跨模型比较也不能隔离布局这一项。

### [VideoFactory](https://arxiv.org/html/2305.10874v1)

v1 表 2 以 1,000 个 WebVid-10M 样本测同三维窗口的 S→T 与 swapped，FVD 490.60→475.09；指定形状的算量或时间不同于端到端。表 6 的数据变化单列，不把训练语料收益归于算子。

### [Diff-Pruning](https://arxiv.org/html/2305.10924v1)

v1 §4 选择一组去噪步来累计梯度重要度。表 3 轻裁仍会退步，裁剪比 16% 时 FID 4.19→4.62，70% 时 9.33。表 4 的 244/1,000 是估剪的重要度步，而不是线上采样预算。

### [DragGAN](https://arxiv.org/html/2305.10973v1)

v1 §§3–4 在受约束 latent 上改画，并在每次改变后再识别同一 handle。人脸单点比较较低偏差却多付编辑时间；无纹理、罕见姿态和真实图 inversion 限定结果，[同期项目页](https://web.archive.org/web/20230519060439id_/https://vcai.mpi-inf.mpg.de/projects/DragGAN/)和 v1 不重计。

### [SpeechGPT](https://arxiv.org/html/2305.11000v1)

v1 §§3–5 先以离散语音延续适配再分两种指令训练，末端仍需声码器。LLaMA-13B 的表 2 主要是十条语音对话案例，没有同预算的级联质量或时延对照，不外推实际语种覆盖。

### [PDDL 域内规划器](https://arxiv.org/html/2305.11014v1)

v1 §5 表 1 分开普通符号域的训练执行反馈和留出任务。10 seeds、每组 30 测试中，Delivery 非调试 0.10 对完整 0.90，Heavy 无 CoT 反优 1.00 对 0.60；没有给通用规划成功或现实动作授权。

### [TrueTeacher](https://arxiv.org/html/2305.11171v1)

v1 §2、§4.2/Table 3 把依人工设计规则用模型扰动参考摘要与真实生成器自己产生的错误分开，后者由教师模型对照原文打标。各增广方法取 10 万条、标签平衡，仅由 CNN/DM 文档造训练材料、留出 XSum 评价域。同 T5-11B 的 ANLI、Falsesum+ANLI、TrueTeacher+ANLI 的域内/外 AUROC 分别是 81.1/85.0、87.8/75.4、87.9/86.0；同样数量的源域增广可有相反的域外结果。生成器、错误类型和标签机制同时变化，不能证明是哪一项单独造成收益；生成、教师判分和独立真值核验均有费用，AUC 不为实际放行阈值签字。

### [VisionLLM](https://arxiv.org/html/2305.11175v1)

v1 §3 和表 3 在限任务匹配、词表与视觉 tokenize 形状后，COCO 的 average pooling 23.1 AP、专用 tokenizer 44.8；坐标粒度变了也会改变结果。是已定义任务及对象的读出，不等任意任务理解。

### [Meta MTIA v1](https://ai.meta.com/blog/meta-training-inference-accelerator-AI-MTIA/)

作者发布将推荐模型的 embedding、FC 及灵活控制分别落到可编程 PE、专用单元、片上存储和 PyTorch 编译路径。五个 DLRM 的性能/瓦不是同一矩阵形状，较小/简单的配置与较复杂配置并不全同向。7nm、800 MHz、102.4 INT8 TOPS 和 25 W TDP 是芯片标称，不是每条请求实测功耗/吞吐或跨平台精度控制。

### [Meta RSC 二期](https://ai.meta.com/blog/supercomputer-meta-research-supercluster-2023/)

配置段给 2,000 台 DGX A100 共 16,000 GPU；部署新闻披露三层 Clos。[2022 作者原案](https://ai.meta.com/blog/ai-rsc/)已经提 16,000 和峰值预期。区别是实施状态和披露覆盖，不以拟议与实物的拓扑计数差推理论收益；未给等训练目标、任务、流量和容错的端到端复测。

### [TIP-CLIP / Visualness](https://arxiv.org/html/2305.10434v1)

v1 §§3、5–6/Table 2/4：把非视觉文本对齐 NULL 图像，视觉文本保留对应图像。人标 TImeD 测试 TIP-CLIP F1 0.865；若将全部视觉文本也对同一共享图，F1 仍 0.842，却使检索 MRR 为 0.014。人标与弱标签的训练、英文阅读感受及生成模型消费分开。

### [AnalogNAS](https://arxiv.org/html/2305.10459v1)

v1 §§VI–VII/Table IV：将 PCM 噪声/漂移和面积代理带进候选筛选，按相近参数量比较；芯片上 MVM、非 MVM 仍由 host，通过 FPGA 通信。Table IV 对 T500/ResNet32 的五次实测均值为 92.07%/89.55%；该节文字另列 92.05%/89.87%，两处数值不一致，这里按表并只保相同方向。模拟面积和精度不是完整模型运行费，分类结果不证明 LLM ASIC 路径。

### [Masked LM scoring](https://arxiv.org/html/2305.10588v1)

v1 §§3–4/Table 1/3：给目标 piece 打分时再遮住同词右侧内容，减少同词构词提示。RoBERTa large 在 BLiMP 上原 PLL/新逐词从左到右/整词全屏蔽为 86.5/87.5/85.9；按语法套件结果不一致。共享模型和分词器限定比较，分词人口不同不保同一误差。

### [PiP-MColl](https://arxiv.org/html/2305.10612v1)

v1 §§2–3/Fig.2：共享地址空间将拷贝与同步移到不同边界，多对象方式对不同 collective 影响不同；128 Xeon Broadwell 节点的 Allgather 比较为 16–512 B，64 B 的超过 4.6 倍只对该实现、消息与对照成立。只共享地址空间的 PiP-MPICH 有时反而不佳，并非协议无需同步或 GPU 网络替换。

### [Language Models Meet World Models](https://arxiv.org/html/2305.10626v1)

v1 §§3–4/Tables 1–3：用目标探索与随机探索获得 VirtualHome 事件串，再正则化 LoRA 以约束原语言损失。Pile 测试子集 GPT-Neo 原/后 4.120/4.193、GPT-J 3.443/3.537；省略特定模拟监督会影响对应任务且另有互扰。PPL 小幅变化不表示原能力全保留，轨迹标签不是传感器与物理验证。

### [Brainstorm](https://arxiv.org/html/2305.10679v1)

v1 §§3–4/Table 1：候选解法先以多样 prompt 获得、筛选后才写普通竞赛程序；CodeContests 测试同名 ChatGPT 基座的 pass@1 为 4.5、CoT 为 2.9、Brainstorm 为 7.0，pass@100 分别 18.2/23.4/29.3。代码样本数相同也不配平前端筹划的总请求和 token；测试通过不等开放代码部署或测试覆盖足够。

### [Discriminative Stable Diffusion](https://arxiv.org/html/2305.10722v1)

v1 §§4–5/Table 2/Fig.6：训练 prompt、跨层聚合并读出图文 attention，LogSumExp 与 max 等替代分开。5% VQAv2 数据下 DSD 全类 20.43 对 CLIP prompt learning 18.03，binary 与 other 相差很大。不同预训练底座与读出预算不能配平为纯 attention 路径的收益。

### [CoFactSum](https://arxiv.org/html/2305.10736v1)

v1 方法/§4/Table 2 与 4：用遮盖或训练形成反事实评分，在生成时控制不同语言偏好。XSum 去掉动态控制后，Table 4 人工以外的 QAGS 和若干事实读数比完整模型差，ROUGE-L 却可增；人评价同原 Pegasus 配对则有大量平局。是特定干预代理/额外推理的净取舍，不由因果图推普遍事实正确。

### [OpenShape](https://arxiv.org/html/2305.10764v1)

v1 §§3–4/Table 3/5：先用粗配对训练再离线查 3D embedding 的近邻组 hard negatives。去掉 LVIS 重叠的组里，Objaverse-LVIS top-1 的重训 ULIP 21.4，对 OpenShape SparseConv 37.0；两骨架/数据和文字过滤并非完全匹配，封闭候选识别不证环境状态。

### [Catch-Up Distillation](https://arxiv.org/html/2305.10769v1)

v1 §§3–4/Tables 2–4：训练中匹配相邻去噪步骤的预测，同一次训练的 CIFAR-10 FID 2.80 对应 15 次求值，单次求值 FID 3.37 另用 final multi-step 训练。表 4 的 SAM 在 CIFAR-10 让 IS 上升、FID 略降质量（3.74→3.77），两项指标分开；迭代、求值和墙钟不能折成同一加速数字。

### [DDLM](https://arxiv.org/html/2305.10818v1)

v1 §§3–4/Table 5 和 sampling speed 曲线：CDCD 按连续 score 回映离散 token，连续检查窗口内不再发生 token switch 时可退出；用 AR-NLL 比较指定 generation step/检查间隔，并另报最终 50 步语料质量设置。相似 AR-NLL 不说明输出同分布，也未计在线调度、batch 或部署迟延。

### [UNIWEB](https://arxiv.org/html/2305.10998v1)

v1 §§4–5/Table 4：先让模型自评何时取网页，再以匹配显著 span 追加预训练；zsRE 完整 72.42、去 self-evaluation 68.34、去 continual knowledge learning 69.70。不同问答和 NLI 任务不共享同一难度或评价量尺，也不从其可检索性推出可信度、证据准确或权限。

### [LLMScore](https://arxiv.org/html/2305.11116v1)

v1 §§3–4/Tables 1–2/4：图片级描述与物体级描述交给生成模型，研究不同生成器及数据上与人评的 Kendall/Spearman 关联。局部对象描述可能漏检空间关系，主题和人群拟合影响整体结果；评分理由不是独立可见证据，另付描述器及判分成本。

### [Evidence of Meaning](https://arxiv.org/html/2305.11169v1)

v1 §4、Fig. 3：保持词法/语法而交换部分操作的含义，用真实和另定义的形式状态分别训练探针，检验把探针本身学到语义的解释。另读出未来一两步的状态与任务分同步变动；脑内是否真的调用这些特征不能由读出或相关性定因果，限受控程序生成。

### [PromptingWhisper](https://arxiv.org/html/2305.11095v1)

v1 §§2–4/Table 2/3/5：视觉条件由外部对象标签生成，并非 Whisper 直接看图；VisSpeech 上对较小模型有效而某些更大多语模型退步。语言切换用不同提示，Whisper Large 在 ASCEND 总 MER 的默认/组合为 22.1/21.3，不能和视觉条件收益合并。外部模型、标注和任务接口仍要验收。

### [mLongT5](https://arxiv.org/html/2305.11129v1)

v1 §§3–4/Table 3/4：LongT5 与 mT5 数据/训练目标组合，4K 预训练输入不等所有任务只消费 4K；在 TyDi QA mLongT5 base 4K/16K 的 EM 为 50.76/52.43，mT5 base 4K 为 45.41，非仅改变长度的同模型架构对照。WikiLingua ES→EN 的 XL ROUGE-L 34.3 对 mT5 的 34.6；不能把长输入和英语汇总当所有语言净提升。

### [X-IQE](https://arxiv.org/html/2305.10843v1)

v1 §3.4、§4.3/Table 1 在 MiniGPT-4 上把直接打分、加任务分析要求和再约束输出形式逐步分开；alignment Pearson 分别为 0.118、0.082、0.263，另将前项结果作为后项条件能再次改变相关度。只加解释提示并不稳升，非数值结果单独影响可评分人口；人评相关也不是视觉事实真值。与外置描述器相比，这里改变的是同一评分路径的输出和上下文协议；只保局部判断，不以有限相关批准跨任务评分器。

### [QA4RE](https://arxiv.org/html/2305.11159v1)

v1 §§5.2–5.3/Tables 2–3 在 TACRED 的同 text-davinci-003 上，原关系抽取 F1 48.1，四问答格式 56.6/59.4/48.7/50.1。Table 3 另报含无关系的 macro F1 及正负关系指标，不是另换无关系输出格式。不能把 best-template 当作任何模板的净收益，也不将描述性预训练数据分析作因果。报模型、任务、无关系人口与模板预算，不从一组抽取结果替换通用任务接口。

### [Instruct2Act](https://arxiv.org/html/2305.11176v1)

v1 §4.4/Table 2 在六个普通桌面仿真任务各用三个泛化档评估。两种处理都不加、只图像、只掩码、两者皆加，表内均值为 51.0、50.0、83.0、84.1；增加图像处理并不单独获益，也不是每任务同向。感知中间件、规划与仿真执行分责，另计实际成本；这组结果只限既定任务、观测和评测，不用于物理安全或部署授权。

### [Bamboo v3](https://arxiv.org/html/2205.10505v3#A2)

Appendix B/Table 6：v2 已有深窄架构和 MAE 质量；新增分别在 Base/Large/Huge 以原配置为 1，训练 FLOPs 是 1.0/1.1/1.0，实测 images/s/TPUv3 core 都约 0.9。前两档使用 128 核、Huge 256 核，只在本档比；不同层数/宽度也会改实际执行，不能从相当 FLOPs 推同吞吐，或从小单层推部署 offload 已有墙钟净省。

### [Distilling Reasoning Capabilities v2](https://arxiv.org/html/2212.00193v2#S5)

§5/Table 2/Fig. 4：对子问拆解不重报；新增 StrategyQA 的监督来源比较。按 Table 2，GPT-2 XL (1.5B) 只学最终答案为 60.51，加 GPT-3 生成的支持事实反为 58.07；§5 文字将这组值指为 Large，但表中的 Large (774M) 相应为 61.10→55.90，退步方向相同。人标事实、生成事实、生成子问是不同输入，多一次生成与真值核验要计费。不能由准确率差定位到唯一的噪声原因，也不保证更大教师或多一层推理更好。

### [GRAIN v2](https://arxiv.org/html/2212.07634v2#S5.SS4)

§5.4/Figs. 5–6：5% density 的 QNLI，规整前后由 95 个窄 head 改成 25 个更宽 head；M40、batch 128、长度 512，原 BERT-base 约 3840ms，剪枝无规整约 4 倍，最高规整档约 6–7 倍，QNLI/SQuAD 分别略降/升。不能将运行时变化归给剪掉的参数比例；需要测实际 shape 与目标 kernel，训练规整、重布局、改形状和质量复测都有成本。精度细节按该比较所披露范围，不当推理服务吞吐。

### [Neural Comprehension v2](https://arxiv.org/html/2304.01665v2)

Appendix D.3/Table 6：普通末字符拼接，T5-large CPU 的累计计时从 103.739 到 104.134 秒，固定比较序列数、长度与 batch 1；这是正开销，非接口插入可以凭空提速。计时段未列该 CPU 型号和序列实数，不转成服务单请求或生产 GPU 预算。旧版已有自动候选编译检验和算术反例，不算增量；外部调用、训练和端到端失败另验。

### [LMEye v2](https://arxiv.org/html/2305.03701v2#S4)

§4.2/Table 1：同 BLIP-2/FlanT5XL 型号加入 IPN 和指令训练，OK-VQA 48.91→53.96、VQAv2 59.95→57.60，VCR 57.30→57.40；另两模型没有遵循四选一的 VCR 格式，缺测不是零分。视觉访问、指令数据及输出长度共同改变，不据 VQA 的词面匹配解释为已证唯一原因。调用交互和训练预算另算，不重报初稿已具备的访问接口。

## 5. 缺口与下一步

- Books 已关闭：TrueTeacher 的[独立 PRE](../_sources/daily-20230520/BOOKS_PRE_TRUETEACHER_INDEPENDENT.md)与[实际独立 POST](../_sources/daily-20230520/BOOKS_POST_TRUETEACHER_INDEPENDENT.md)已通过，不代整日复核。
- 本窗终态保留项：§2 未恢复的 Anthropic、Google/DeepMind、FAIR、通义、DeepSeek、Kimi、智谱、ERNIE、MiniMax 子源缺具名技术公告、同期带日期目录或等价公开记录；现有日窗查询、机构快照和单仓结果不能替代这些材料。不用于正面证据、Books 或无遗漏断言；只在指定原件到手后定点重开，混元不恢复。

## 6. 复核

复核者：05-11～05-19 切片作者，未撰写本日报或当日书稿。

结论：通过

[独立最终回执](../_sources/daily-20230520/FINAL_INDEPENDENT.md)核原榜范围、36 个首次家族与 5 项重要修订、代表性排除和实际 Books。按原表修正 AnalogNAS 与推理蒸馏的表文差异，定点补入三个家族，隔离缺同期源。不扩大到未读条目或工件。不把结构校验视作实证；`validate_research --report` 通过。
