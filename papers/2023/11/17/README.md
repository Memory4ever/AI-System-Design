# Daily Research — 2023-11-17

**规范：** V3
**窗口：** 2023-11-16 ～ 2023-11-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:35:20+08:00

## 1. 结论

重点是三个不能混为一谈的系统决策：错误定位与局部修复、逐 token 省算与历史深层状态欠账、请求级模型路由与实际服务成本。重要修订还补足了查询效率、prompt 位置、压缩后适配和评价人口的反侧。独立验收了 53 个材料家族（40 项首版、13 项重要修订），不以 616 个原榜栏目位置计候选。Ch20 补精确序列 MAP 的分布反例，Ch62 补同资格候选组的级联对照，两处实际改动均通过写后复核。历史机构缺档及尚不能归属本窗的工件按 §5 隔离，不代表无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 页](https://web.archive.org/web/20231115183536id_/https://openai.com/research) 实取可枚举链接，另取本窗 [03:09Z](https://web.archive.org/web/20231116030900id_/https://openai.com/research/_payload.js) 与 [13:12Z](https://web.archive.org/web/20231116131228id_/https://openai.com/research/_payload.js) 两份日期载荷，回放字节一致，无 11-16 日期；[官方 RSS](https://openai.com/news/rss.xml) 可见条目同结论 | 已检查 | 仅当前可枚举范围，不覆盖其他渠道 |
| SRC-ANTHROPIC | [Research / 早期 index](https://www.anthropic.com/research) 的日定向查询、旧 index exact CDX 空数组 | 受阻 | 同期技术目录或具名原件，CDX 不证零 |
| SRC-GOOGLE-AI | [DeepMind Lyria](https://deepmind.google/blog/transforming-the-future-of-music-creation/)、[Research 11 月 Blog](https://research.google/blog/2023/11/)，16 日安全评价文章；Pubs exact CDX 空 | 受阻 | 同期 Publications 切片；Lyria 未披露模型内部机制或对照，安全仅限防御 |
| SRC-META-AI | [Emu Video/Edit 官文回放](https://web.archive.org/web/20231116160117id_/https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/)确取全文，首个可界定可见证据与同题官方社交公告均落北京时间次日凌晨；两篇同版正文也仅有次日的确证 | 受阻 | FAIR Research 当窗目录未恢复；只有早于右界的同版公开原件才重开这两篇 |
| SRC-QWEN | [旧站 p8](https://qwenlm.github.io/page/8/) 末项 2024-01-25、[尾页 p9](https://qwenlm.github.io/page/9/) 四条跨 Jan 2024 和 2022；两早期仓当前默认支重试均 HTTP 200、精确窗空数组 | 受阻 | 需同期工件原件或可枚举技术发布；当前默认支无提交不等当时全部渠道无事件 |
| SRC-DEEPSEEK | [官方 Coder 仓](https://github.com/deepseek-ai/DeepSeek-Coder)主分支窗内查询实返空；官方站 CDX 空 | 受阻 | 同期研究目录或官方技术原件 |
| SRC-MOONSHOT | [Moonshot 官网](https://www.moonshot.cn/) 旧域 CDX 空；按 Kimi、长上下文定向未恢复窗内原文 | 受阻 | 当年技术公告/目录，不判尚未存在 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只在用户授权时重开 |
| SRC-ZAI | ChatGLM3 主分支 UTC 精确窗返回 4 条，CogVLM 返回空；[主要差分](https://github.com/zai-org/ChatGLM3/commit/685dd2e9.patch)核生成参数、默认监听与依赖，排除未改变模型机制的 demo 配置替换 | 受阻 | 2023 Research 档未恢复；本窗代码补丁不代表所有研究 |
| SRC-BYTEDANCE-SEED | [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US 请求头实际 11/声明 12，末 token 空；相邻为 SALMONN 10-20、Make Pixels Dance 11-18（目录时间） | 受阻 | 缺一实体或原始档，空博客载荷不证零 |
| SRC-BAIDU-ERNIE | [千帆 2023 年 11 月表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B411%E6%9C%88) 11-15 直接接 11-17；文心博客 CDX 空；ERNIE 当前默认支重试 200、精确窗空数组 | 受阻 | 同期技术博客/独立发布，千帆表及今存默认支不覆盖全部事件 |
| SRC-XIAOMI-MIMO | [发行人里程碑](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)列 MiMo 首发为 2025 | 不适用 | 仅限 MiMo 项目 |
| SRC-MINIMAX | [中文列表第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh) 返回 5 条、无下一页，最早 2024-10-23；旧域 CDX 空 | 受阻 | 早期技术公告明文及日期 |
| SRC-ARXIV | [完整 05:03:49Z 原榜](https://web.archive.org/web/20231116050349id_/https://arxiv.org/list/cs/new) 的 363 New、58 Cross、195 Replacement；按清单十二类主题收窄，沿 New、Cross、Replacement 到 #616，点验题摘及有贡献信号的确版；[DISCOVERY](../_sources/daily-20231117/DISCOVERY.md#原榜闭合与后续筛选) | 已检查 | 右缘重复档限流，不承诺两档逐行一致；TIME 工件公开日隔离，见 §5 |
| 表外：[SC23](https://sc23.conference-program.com/) | Denver 11-15 09:00 至 11-16 09:00 MST：点核当窗训练、编译通信、展商内存与网络 slides、周四开场；将论文正文/原型公开与重讲分开 | 已检查 | 核查限已列日程与 [具名制品](../_sources/daily-20231117/DISCOVERY.md#恢复进度精确修订与会议触发)，不盖未存展位资料 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BIG-Bench Mistake](https://arxiv.org/abs/2311.08516v1) | 2023-11-16 | 分离诊断与修复，并量化原对答案的改错；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 局部修复](../../../../books/part-07-agent/80-reflection.md#局部修复从证据差额定位到可恢复步骤) |
| [GLiNER](https://arxiv.org/abs/2311.08526v1) | 2023-11-16 | 将可变类别抽取从自回归输出改为并行 span–type 配对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：闭合抽取任务的接口取舍，不推通用生成或实测系统加速 |
| [Efficient Continual Pre-training](https://arxiv.org/abs/2311.08545v1) | 2023-11-16 | 从同领域池选一小部份可能反胜全池，仍需独立验域外；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 数据分布](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [UT5](https://arxiv.org/abs/2311.08552v1) | 2023-11-16 | 双向 prefix 预训练让迭代并行去噪作为局部文本生成备选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练和迭代预算不能由生成结构直接推出服务收益 |
| [PEMA](https://arxiv.org/abs/2311.08590v1) | 2023-11-16 | 将外部表征样本用于小预测头训练、上线后插值分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定表征与 logit 接口上的适配对照，不是普通黑盒 API 或通用 LoRA 替代 |
| [FlipFlop](https://arxiv.org/abs/2311.08596v1) | 2023-11-16 | 分离无新证据追问下的改变与净修复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 干预价值](../../../../books/part-07-agent/80-reflection.md#critic-accuracy-不等于-intervention-value) |
| [Polynomial Transformer for HE](https://arxiv.org/abs/2311.08610v1) | 2023-11-16 | 对模型结构施加可多项式化的加密计算条件，并实测边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期有限 HE 原型，不改写服务性能或隐私承诺 |
| [DEED](https://arxiv.org/abs/2311.08623v1) | 2023-11-16 | 逐步退出并按需补算历史深层状态；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-DECODE` [Ch44 深度状态](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) |
| [An Eye on Clinical BERT](https://arxiv.org/abs/2311.08687v1) | 2023-11-16 | 粗领域标签相同不是迁移收益的可靠代理；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 数据分布](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [Zooter](https://arxiv.org/abs/2311.08692v1) | 2023-11-16 | 将多模型奖励排序成本转到离线，线上选择单一专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型集合的质量与执行次数边界，不推导生产路由效用 |
| [When does In-context Learning Fall Short and Why?](https://arxiv.org/abs/2311.08993v1) | 2023-11-16 | 复杂规格条件下额外描述不一致地提升 ICL，明确 SFT 是另一路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务族对照；不由跨任务观察推出因果长度阈值 |
| [Data Similarity is Not Enough](https://arxiv.org/abs/2311.09006v1) | 2023-11-16 | 固定难度与混合任务下相似度的解释力不同，反证单一指标选数据；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 质量过滤](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) |
| [Do Localization Methods Actually Localize Memorized Data?](https://arxiv.org/abs/2311.09060v1) | 2023-11-16 | 人工注入权重真值与预训练记忆干预区分，并显式测旁损；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 表示与局部编辑](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [When Is Multilinguality a Curse?](https://arxiv.org/abs/2311.09205v1) | 2023-11-16 | 固定目标语 tokenizer 识别辅助语规模、相似度与容量交互；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 数据分布](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [Chain-of-Note](https://arxiv.org/abs/2311.09210v1) | 2023-11-16 | 检索后显式训练逐文档笔记并分别度量噪声和拒答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 证据充分性](../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context) |
| [DMV3D](https://arxiv.org/abs/2311.09217v1) | 2023-11-16 | 每步用统一三维表示重建并回渲，取代各视图独立去噪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：物体级重建先验的受限对照，不转写为一般世界状态或新观测 |
| [AutoMix v2](https://arxiv.org/abs/2310.12963v2) | 2023-11-16 | 重要修订：增加三模型选路与跳级对照；不重复评分 | 深入完成 | 整合：`PLATFORM-GATEWAY` [Ch62 学习式路由](../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用) |
| [Attention Alignment v2](https://arxiv.org/abs/2311.00684v2) | 2023-11-16 | 重要修订：增加代码补全长度分桶及截断对照；不重复评分 | 深入完成 | 仅报告：CodeT5+ 的同桶反转不改 [Ch22 位置与长度验收](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [BIRD v3](https://arxiv.org/html/2305.03111v3) | 2023-11-16 | 重要修订：对已经答对的查询另量两阶段调优收益；不重复评分 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 SQL 执行、语义与成本](../../../../books/part-07-agent/78-tool-calling.md) |
| [Do Prompt Positions Really Matter? v3](https://arxiv.org/html/2305.14493v3) | 2023-11-16 | 重要修订：加入不同模型、任务和 zero-shot 的位置反侧；不重复评分 | 深入完成 | 仅报告：特定模板与输出格式会改变测得差异，不能给出通用位置偏好 |
| [CPET v2](https://arxiv.org/html/2307.07705v2) | 2023-11-16 | 重要修订：新增量化 LLaMA 的指令适配验证；不重复评分 | 深入完成 | 仅报告：未隔离适配法与 Alpaca 训练的贡献，也不是同硬件服务测速 |
| [The Bias Amplification Paradox in Text-to-Image Generation v2](https://arxiv.org/html/2308.00755v2) | 2023-11-16 | 重要修订：新增逐职业、逐提示原始比例与切换样本说明，可审计聚合分母；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 条件人口和提示协议](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Asking More Informative Questions for Grounded Retrieval](https://arxiv.org/html/2311.08584v1) | 2023-11-16 | 问题存在性与答案分布分别建模，并把无法回答作为状态观测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像猜测游戏的有限边界，不泛化到任意外部询问 |
| [Decomposing Uncertainty through Input Clarification Ensembling](https://arxiv.org/html/2311.08718v1) | 2023-11-16 | 固定回答模型、只改变输入澄清，分测澄清间分歧与组内不确定性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理受澄清器和答案合并规则限制，不据此识别真实分布或自动处理意图 |
| [MAP's Not Dead Yet](https://arxiv.org/pdf/2311.08817v1) | 2023-11-16 | 低熵误差能改变完美拟合后的全序列众数，条件搜索改变的是选择目标；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20 Greedy 与序列 MAP](../../../../books/part-02-model/20-sampling.md#greedy-decoding每步取最大值) |
| [OVC：开放词表视觉分类认证](https://arxiv.org/abs/2311.09024v1) | 2023-11-16 | 将固定视觉路径的精确缓存与近似分布替代分开，认证等价性可保于前者、不能授予后者；2 + 2 + 2 = 6 | 深入完成 | 仅报告：依赖固定视觉空间和随机平滑方法，不写成通用缓存正确性或多模态安全保证 |
| [Imagine the Unseen World](https://arxiv.org/html/2311.09064v1) | 2023-11-16 | 以已见原语、未见组合拆分训练/评测，测物体先验何时失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成单步规则与感知代理不等价于长期物理世界建模 |
| [Goal Prioritization](https://arxiv.org/abs/2311.09096v1) | 2023-11-16 | 明确区分冲突时安全与帮助性的优先级，并分账评估防御表现与良性效用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定判分代理和有限良性样本不能充当安全或无损发布闸门 |
| [Generate, Filter, and Fuse](https://arxiv.org/pdf/2311.09175v1) | 2023-11-16 | 为神经重排分开生成查询、各自打分与融合，修正扩写可直接拼接的推断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 RankT5 和固定候选集的扩写组织对照，新增开销未结算成服务收益 |
| [Pearl](https://arxiv.org/html/2311.09180v1) | 2023-11-16 | 按历史文档对生成目标的效用监督检索器，不只按查询语义近邻；2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭个人文档池和有限偏好对照，不泛化个性化有效或免隐私治理 |
| [ContraDoc](https://arxiv.org/pdf/2311.09182v1) | 2023-11-16 | 矛盾二分类、证据命中和全正例定位分测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 诊断、修复及干预价值](../../../../books/part-07-agent/80-reflection.md) |
| [Towards Verifiable Text Generation with Symbolic References](https://arxiv.org/html/2311.09188v1) | 2023-11-16 | 模型输出字段引用而由确定性渲染器取值，区分可定位、能渲染和语义蕴含；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖结构化 schema 和人审，不授事实正确或可执行授权 |
| [Never Lost in the Middle](https://arxiv.org/html/2311.09198v1) | 2023-11-16 | 在相同基础模型方向比较加窗和中间文档索引监督，再移动文档位置看退步；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 有效位置](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [Functionality Learning through Specification Instructions](https://arxiv.org/pdf/2311.08481v1) | 2023-11-16 | 将测试功能变成可运行的规范提示，并隔离未示范功能；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务、提示和能力模型共同变化，不定普遍规模阈值 |
| [MAgIC](https://arxiv.org/pdf/2311.08562v1) | 2023-11-16 | 在决策前显式构造其他角色视角记忆，分技能检验而非汇总自评；2 + 2 + 1 = 5 | 标准完成 | 仅报告：封闭游戏及未匹配调用预算，不采一般协作优势 |
| [ACID](https://arxiv.org/pdf/2311.08593v1) | 2023-11-16 | 生成式检索中可独立设计文档 ID，用内容词替换聚类整数路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定文档库和受限解码证据，不推在线可扩展性 |
| [Multistage Collaborative Knowledge Distillation from Large Language Models](https://arxiv.org/html/2311.08640v1) | 2023-11-16 | 学生仅为各自未训练的另一切片重打标签，再供下一代学习；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部句法任务用更多标注/训练阶段换取较少人工标签 |
| [Explore Spurious Correlations at the Concept Level](https://arxiv.org/html/2311.08648v1) | 2023-11-16 | 总标签平衡仍可掩概念条件捷径，比较反事实平衡和词屏蔽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：概念标签及合成样本的约束未独立消失 |
| [OFA](https://arxiv.org/pdf/2311.08849v1) | 2023-11-16 | 跨语言扩词表分别控制对齐先验和 embedding 因子预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限多语 encoder 及任务，不外推到生成模型速度 |
| [Identifying Linear Relational Concepts in Large Language Models](https://arxiv.org/pdf/2311.08968v1) | 2023-11-16 | 反演线性主体到客体映射产生概念方向，单列读出和输出干预；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 表示与干预](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [GRASP](https://arxiv.org/pdf/2311.09048v1) | 2023-11-16 | 平衡正负样本揭示“总答是”混淆，以 grounding 作为物理检验的诊断前提；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成视频分层评价，不能认证真实物理理解 |
| [Does Pre-trained Language Model Actually Infer Unseen Links?](https://arxiv.org/pdf/2311.09109v1) | 2023-11-16 | 分别改实体、关系、描述，比较预训和随机初始化以检查记忆与推断混淆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控知识图谱协议不能分离所有真实预训练记忆 |
| [CLEAN-EVAL](https://arxiv.org/html/2311.09154v1) | 2023-11-16 | 保留同题改写作为受控泄漏敏感性反例，不能把改写分数认作独立无污染真值；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评价通道与独立证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Role of Chain-of-Thought in Complex Vision-Language Reasoning Task](https://arxiv.org/pdf/2311.09193v1) | 2023-11-16 | 给决策模型保留或移除原图，分开比较描述与视觉证据输入；2 + 2 + 1 = 5 | 标准完成 | 仅报告：小型视觉语言评估，非受控系统预算或开放任务推理证据 |
| [Structural Priming Demonstrates Abstract Grammatical Representations](https://arxiv.org/pdf/2311.09194v1) | 2023-11-16 | 固定候选形式，用跨语言句法刺激对相对概率做行为检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：行为迁移不识别内部表示或人类共同机制 |
| [ConvNet vs Transformer, Supervised vs CLIP](https://arxiv.org/html/2311.09215v1) | 2023-11-16 | 同训练范式近似等 ImageNet 选模后，检验迁移和校准是否仍分化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定预训 checkpoint 对照，不能分离数据量与目标 |
| [Explaining Black Box Text Modules v2](https://arxiv.org/pdf/2305.09863v2) | 2023-11-16 | 重要修订：加入解释恢复对候选片段库、采样和粒度变动的敏感性对照；不重复评分 | 深入完成 | 仅报告：限合成已知目标与指定解释判分，未证明自然模块机制 |
| [Discriminative Diffusion Models v2](https://arxiv.org/pdf/2305.10722v2) | 2023-11-16 | 重要修订：更换少样本 VQA 的对照人口和匹配协议，显著收窄领先口径；不重复评分 | 深入完成 | 仅报告：强制候选匹配不是自由生成或跨协议进步 |
| [GPT4Table v3](https://arxiv.org/pdf/2305.13062v3) | 2023-11-16 | 重要修订：增加下游任务按序列化格式与提示成分的拆分，出现指标反向；不重复评分 | 深入完成 | 仅报告：已选格式和有限任务上的输入约束，非通用格式排名 |
| [Are Large Language Models Robust Coreference Resolvers? v2](https://arxiv.org/pdf/2305.14489v2) | 2023-11-16 | 重要修订：历史时期与 gold/silver 评估拆开，引入新的模型反侧；不重复评分 | 深入完成 | 仅报告：银标协议与时期样本差异，不支撑历史无污染或普遍稳健 |
| [Masked Image Residual Learning v3](https://arxiv.org/pdf/2309.14136v3) | 2023-11-16 | 重要修订：新增同截断深度下 MAE 与 MIRL 的方向反转；不重复评分 | 深入完成 | 仅报告：单 ViT-S 预训练设置，未证明更宽的深层训练效率 |
| [ReadMe++ v2](https://arxiv.org/pdf/2305.14463v2) | 2023-11-16 | 重要修订：将示范领域数量与 shot 数分开，补测试 tokenizer 稀有词代理的边界；不重复评分 | 深入完成 | 仅报告：阅读难度局部任务，不能替代其他 ICL 任务的领域选择对照 |
| [Prompting and Adapter Tuning for Wav2Seq v3](https://arxiv.org/pdf/2310.02971v3) | 2023-11-16 | 重要修订（纠错）：修正以 SpeechPrompt 为分母的 WER/CER 改善和本方法低资源差值，发现摘要仍残留冲突数字；不重复评分 | 深入完成 | 仅报告：纠正该实验的比较口径，不推通用参数效率或硬件性能 |

## 4. 证据与知识整合

### [BIG-Bench Mistake](https://arxiv.org/abs/2311.08516v1)

v1 §3/Table 4 按五个任务测定位，§4/Table 6 以 gold 或随机 step 重新生成后缀，二者不是同一个能力。文字排序中，gold 回退使原错组 23.53% 转对，原对组 11.11% 转错；随机分别 11.76% 与 15.56%，组别分母不同不能直接相减当总体净值。作者样本原对仅约 15%，不能用这个混合总体替代生产正确率。§4.2 的 reward model 正确率模拟不是现实定位器的实测保证。Ch80 已将确认受损的位置、只重开该步骤和独立结果判定三者分离；这里只保历史对照，不改书。

### [GLiNER](https://arxiv.org/abs/2311.08526v1)

v1 §2/Eq. 3 将用户给定的类别词与候选文本 span 一起编码，以配对分数和重叠规则解码，而非逐 token 生成字段。Table 1 的 300M 模型七域平均 60.9、UniNER-13B 55.6，但 Movie 的 GoLLIE 为 63.0、GLiNER-L 为 57.2，各对照原始训练和数据并非配平。此处并行的是候选读出；span 数、类别数与输入长度仍付费，未从不同参数量推出墙钟、硬件利用率或 SLO。只采用抽取器与通用生成器的接口差异。

### [Efficient Continual Pre-training](https://arxiv.org/abs/2311.08545v1)

v1 §3～4.2/Table 3 用 Pythia-1B、同金融域池，以任务相似/困惑度/熵选择约 2.39B tokens，和全量池与硬/软选择对照。所报十次运行是 5-shot 评测过程中的采样，不先当十次完整训练；Task-conditioned 选择用去标签的本任务训练样本，不能当自然未标注域分布。Table 4 四项域外评价不支持任意遗忘保证，1B 选择实验也不和 6.9B 例子合并结论。Ch27 已要求把数据选择、数量、加权与域外 holdout 分开。

### [UT5](https://arxiv.org/abs/2311.08552v1)

v1 §3 实为 12 层、768 hidden 的 decoder-only 双向去噪器，C4 prefix 目标与两步训练；输入 512、目标缓冲 114，预测 padding 而无长度预测，评测自 mask 迭代 10 步。Table 1 XSum 综合 ROUGE 23.51→26.36 属同架构有/无该预训对照，SQuAD 生成 BLEU-4 为 12.47，不胜 BANG semi-NAR 的 17.62。§4 训练 TPU-v3 及其大预算与线上并行吞吐是不同账本；未实测服务总延迟，对普通 AR 长输出不作替代结论。

### [PEMA](https://arxiv.org/abs/2311.08590v1)

v1 §2.2～4 的离线语料对是基座表征和目标词，用其训练预测/重建小头，部署时小头分布与基座插值，注意不是每 token 做 kNN。§5.1/Table 1 测 OPT-IML-MAX-1.3B、10-token 序列、十次输入；LoRA 与 PEMA 的训练内存分别 5,025 与 478 MB，推理 5,031 与 5,043 MB，局部训练成本不等于整个离线表征生成成本或推理常驻下降。§5.2/Table 3 的 GYAFC F&R 加重建头后 sBLEU 升、PPL 亦升，指标不齐。输入需要相容的中间表征和概率权限，不是只拿最终文本的黑盒或隐私证明；端到端并发、SLO 不披露。

### [FlipFlop](https://arxiv.org/abs/2311.08596v1)

v1 §3 对没有新事实的追问定义初末两次标签和翻转指标；§5/Table 2 的九个列名模型聚合均退化，但原错组比原对组更易翻转并不挽回净结果，取决于两组人数与多选答案空间。阈值筛去随机水平条件，输出解析及追问构成也影响归因。结论段的十模型与结果九模型不一致，且 §5 的“七个大幅下降”与 Table 2 模型行计数不同；只采用九个可核行的方向，不采用摘要 17% 或模型总数作无条件定量结论。Ch80 已按改对、改坏、成本与可验证新增信息评价干预，不因追问语义就赋予判分权。

### [Polynomial Transformer for HE](https://arxiv.org/abs/2311.08610v1)

v1 §3～5 替换不适合多项式电路的操作，并需关注训练稳定和数值尺度；Table 1 比较 WikiText-103 的模型质量，Table 3～4 拆点积层尺度及归一相关组合。§5 加密案例为 6 层、53.3M、128 tokens、AMD EPYC 7763 与单 A100-SXM4 80GB 上 305 秒；ResNet 不同 workload 不是公平速度基线。作者参数安全级别不向受测设置之外外推，长输入、SLO、并发未披露；不采攻击、优先性或泛安全保证。

### [DEED](https://arxiv.org/abs/2311.08623v1)

v1 §3.2～3.3/Fig 3/Alg 1，训练各层可输出，推理出浅层后保存历史，后步首次触及更深层时补出旧 token 缺的 KV；旧浅层预测已经提交，不等精确目标采样。Table 1～2 用单 A100 40GB、batch 1、LaTr++ 文档/场景文字问答，分别报 decoder 和整请求时延，Original 是全层对照而 FTEX 更贴近退出策略。Text-VQA Base 中 DEED 61.0/61.4ms、Original 61.1/89.0ms、FTEX 60.0/62.4ms；不能把相对 Original 的比例都归给动态回填，也非隔离的服务尾延迟。输出长度分布、precision、SLO 不可从该表推定。Ch44 已明确按 token × depth 保存历史欠账、补算和精确性分别结算，不把较晚 exact 路径的保证借给 DEED。

### [An Eye on Clinical BERT](https://arxiv.org/abs/2311.08687v1)

v1 §4 以某一机构的匿名文本分类任务，比较一般/跨域临床 checkpoint、目标域续训及词表；Table 2 目标语料续训后，有任务微调的 BERT Base 初始化、随机初始化且通用词表、随机且目标词表，各为平均宏 F1 .82/.77/.81，区间重叠，C.7 项目级亦有差别。只采用“粗领域标签不足以预判选择”，不是“一般语料优于所有临床语料”；不同历史 checkpoint 的上游训练数据/预算不配齐，不推临床使用。Ch27 将域标签/输入距离与下游任务梯度和独立回归分开。

### [Zooter](https://arxiv.org/abs/2311.08692v1)

v1 §2～4/Fig 2，训练时让多个专家生成并以奖励监督路由，标签分组缓解噪声；上线只调用一个专家。Table 1 的 86M 路由器+13B 被选模型平均 rank 1.94、uplift 0.44；某些同样以六专家生成的强奖励排序 rank 1.53 或 1.58，强基线可能更贵也更好。指标分别看，可用专家资格、批次、输出长度分布、硬件/precision 与实际服务 SLO 不能从参数布局反推。报告仅保调用次数和离线打标代价的对照。

### [When does In-context Learning Fall Short and Why?](https://arxiv.org/abs/2311.08993v1)

v1 §3/Table 3 的五个数据集样本中，给 GPT-4 更细规格有 ACE 事件检测 31.2→36.9 F1 的正例，也有 TACRED 25.2→23.8 的反例。Fig 3 跨任务比较相对性能与规格长度，任务/标注复杂度未固定；§4/Table 4 为 FLAN-UL2 20B 有监督训练的可行路线，并非同数据和同预算的 prompt 对照。不授普适长规格故障阈值，验收仍应以实际任务规格、真实样例和完整训练/推理代价为准。

### [Data Similarity is Not Enough](https://arxiv.org/abs/2311.09006v1)

v1 §3 的固定任务形式下，向预训练语言分布靠近与性能有关；§4～6 在 Pythia-6.9B/T5/Flan-T5 的 BIG-bench Lite 报告词组分布、检索距离与困惑度代理，Table 1 经多重比较校正没有显著项，非已证明零效应。Fig 3 样本近邻与正确性的比较没有持续正向，Fig 4 扩到微调 T5 的 GLUE 题样；不同任务难度、语义能力未由表面相似覆盖，也不能据此排除精确重复污染。Ch27 已保留表示相似只用于提议、独立目标能力回归必须单测的约束。

### [Do Localization Methods Actually Localize Memorized Data?](https://arxiv.org/abs/2311.09060v1)

v1 §4.1 的注入检验有人工指定的参考权重；§4.2 的自然已记序列没有同等真值，干预只测输出行为。§7/Tables 3–4 的同数量随机对照支持局部可定位信号，但更强目标效应往往伴随更多非目标损失；GPT2-XL 的一项 0.5% 局部干预中目标准确变化 −0.578，其他序列 −0.064。两套任务排行近似不等验证自然语料的唯一存储位置；也没有因此证明普适删除、隐私擦除或无干扰。Ch5 实际覆盖局部干预、表示读出和知识独占位置之间的区别。

### [When Is Multilinguality a Curse?](https://arxiv.org/abs/2311.09205v1)

v1 §4–6 用 252 个目标语言各固定 tokenizer，在 8M–45M 参数与不同额外 token 条件下比较 held-out 语言建模。适量近缘语料对部分低资源目标有帮助，在作者拟合基线上近似补到最多约 33% 单语数据；容量不足或量级失配时反退。新增另一语言也改变总训练 token，不是等算力重分配比较；跨语言 tokenizer 独立，不能跨语言直接平均 perplexity。§7.1 约束到这组小模型/语料，未测对话、推理或大小任意扩展。Ch27 已将语种占比、来源质量、容量和 held-out 目标任务并列验收。

### [Chain-of-Note](https://arxiv.org/abs/2311.09210v1)

v1 §3～4 将逐文档相关性笔记加入 7B 答案监督，固定 DPR 及同一训练集对照 I/O 目标。Table 2 三项全测试平均 EM 48.49→50.46；Table 3 全噪声的人工切片 39.72→47.66，但无检索基线 50.31 仍更好，且此切片预先剔除 DPR 原本未找回支持的题。Table 4 的检索噪声拒答 6.07→12.95，与随机噪声 7.16→17.65 不混用；拒答比例不是拒答正确率。笔记增加输出和评分成本，文档支持仍需原文复核。Ch76 已分离相关性、充分性及拒答，且明确随机噪声不等近题干扰。

### [DMV3D](https://arxiv.org/abs/2311.09217v1)

v1 §3–4/Fig. 3 的去噪器每次把有位姿条件的多视图重建成 triplane NeRF，再渲染回图像用于下一步；不是直接去噪最终网格。Table 1 在 ABO/GSO 各 100 个资产、20 个上半球视图的单图重建中，同时核图像相似与 CD；Ours 对比较早方法整体较优，但小版 ABO FID 36.77 不胜 Zero-1-to-3 的 31.59。训练还依赖渲染的多视图及位姿；“不依赖 3D 资产”不能改写为没使用由三维物体渲染的数据。约 30 秒只限作者单 A100 方案，不是可变视数或场景服务 SLO。

### [AutoMix v2](https://arxiv.org/abs/2310.12963v2)

[v1](https://arxiv.org/html/2310.12963v1) 的两模型对照不计本窗；v2 §2.2、§4.2/Fig 5、B.2 是本次实质增加。13B→70B→GPT-4 三端点在 1,000 个 CoQA 问题的示例中，对比只择一对端点及强制两个双模型策略串接。联合控制器可跳过中间级或不购买中间 verifier；联合与串接还改变可见的核验观测、动作空间和调用费用，不能把差异只归于估计器或跳级。用作者成本代理/F1 而非实测价格、尾延迟或所有端点的保证；两模型的 QuALITY 分布失配反例限制泛化，不重计为 v2 新证据。[Ch62 学习式路由](../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用)已在原硬资格与保守路由论证中补同一合格端点组的固定串接与联合选路对照；部署比较仍须结算全部调用成本并实测尾延迟，质量或净收益不稳时保留已验的保守串联。书稿实际改动已获独立写后复核。

### [Attention Alignment v2](https://arxiv.org/abs/2311.00684v2)

本窗活动是从无该实验的 [v1](https://arxiv.org/html/2311.00684v1) 增加 v2 §5.4/Table 6、Appendix A.6/Tables 12–13 的 CodeT5+ 770M 下一行代码补全。缩放不更新参数；对照含未经缩放全长输入及仅留最近 768 token。6k 桶（[6000,7000)）EM 是原始 0.0、长度对数缩放 24.3、截断 21.4；编辑相似度则 10.4、66.1、66.9。10k 桶截断 EM 25.2 对 22.4，12k 桶同为 20.3；不能说以后逐桶严格反超，合成 key retrieval 也不代代码补全。[Ch22 的位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已将温度校准与结构归因分开，并要求用真实任务及不同证据位置验证。该修订提供有用的具体反例，但两个字符串匹配指标不验执行正确或服务收益，故留作本日报的有限证据，不把该对照升级为通用窗口选择规则。

### [BIRD v3](https://arxiv.org/html/2305.03111v3)

[v2](https://arxiv.org/html/2305.03111v2) 已有 EX/VES；v3 新增 §6.4、附录 B.5 将先正确、后调优实测拆开。只从 ChatGPT 已答对的 Dev 人口抽 10 项，专家改写后报告同结果平均省时 77.75%；调整数据库索引的 87.3% 属另一配置和案例，不能与专家改写合并，更不是模型端到端降时。§5 的 VES 以 EX 正确为前提；附录 B.7 比较结果时以集合忽略顺序和重复行，作者也指出有误判可能，同一次结果不成语义等价证明。[Ch78](../../../../books/part-07-agent/78-tool-calling.md)“SQL 候选的输入支持与送入 selector 的排列”及相邻关系布局段已覆盖结果同值不等语义、独立语义回归、单项执行时间不等全链 SLO；此处不新增受限节省数字。

### [Do Prompt Positions Really Matter? v3](https://arxiv.org/html/2305.14493v3)

对 [v2](https://arxiv.org/html/2305.14493v2)，只审 v3 §4.2 Tables 3–4 与附录 C 新增的四项 BBH 控制；null-template Table 5 不是本次新结果。Table 3 的 LLaMA-13B 在 DA-QA 直接回答前置、前后、后置分别 34.51/58.80/55.69，而同任务 CoT 三格均 0；不能从零分别识别推理能力、解码和答案格式的影响。Table 4 的 zero-shot 同模型 DA-QA 三格均 31.20，Navigate 则 55.60/42.00/58.00。前后都放也重复内容，不是只移动位置；收益必须与实际提示内容、例子预算和判分绑定，不推广为模型共同的位置规则。

### [CPET v2](https://arxiv.org/html/2307.07705v2)

[v1](https://arxiv.org/html/2307.07705v1) 主体用 T5；v2 §4.6、Table 6 和附录 A 增加对采用 SwiGLU、该版不做 MoEfication 的 LLaMA-13B 的 8-bit 指令适配路线。5-shot MMLU 57 子任务中，未做 Alpaca 训练的量化模型 46.6，量化加 CPET 用 Alpaca 后 48.3；外部 LoRA 或量化结果 47.5、46.7 不是完全同设的消融。Table 6 的 200% 列是理想加速比，同为 8-bit 的未适配基线也填 200%；不转写为实测，也不挪用 T5 的另表计时。能保留的是压缩后可再接任务适配的受限可行性；恢复训练、额外权重及部署回归另计，不能推任意剪枝、MoE 化或线上净收益。

### [The Bias Amplification Paradox in Text-to-Image Generation v2](https://arxiv.org/html/2308.00755v2)

[v1](https://arxiv.org/html/2308.00755v1) 已有逐字训练 caption、无显式指示词、四提示案例及 0.68%/2.05% 结果。新增可复查部分来自 v2 附录 A.1、Tables 5–6：例如 SD 1.4 的 attorney 行，在 naive 训练参照下估计比例 29.2%，四提示生成 42.8/9.4/43.1/65.1%；报告另明确五个职业 across prompts/models 一致换向，按定义不进入放大统计。§6 新报告显式指示词子集与对应训练图像的匹配率 98.41%，不能与无提示词分母混用。这里是经单脸、高置信二分类筛选的视觉感知代理，不是身份真值；条件化重新定义比较人口，不是部署去偏，也不说明放大为零。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已要求固定变量/条件、参照估计器、提示和支持人口，并分开原始率与扰动稳定性；报告保留这个具名实例而不另写通则。

### [Asking More Informative Questions for Grounded Retrieval](https://arxiv.org/html/2311.08584v1)

v1 §3–5 在给定候选图和 MS-COCO 真值 caption 上，用 GPT-4 提议候选问题、ViLT-VQA 预测可回答性和回答，再按预期信息增益选择；问题不适用的空回答参与信念更新，不简单丢弃。Table 1 简单 self-play 加预设检测反而从 0.95/1.38 变为 0.93/1.55（正确率/轮数）；Table 3 的百图困难 self-play 则从 0.73/9.6 到 0.83/3.8，每组 30 局。Table 2 真人硬组是与是非题基线比较而非预设消融，每组 40 局。因此只保留“开放提问还需定义不适用应答及更新”的有限设计证据；多候选、多轮 VQA 的算力/时延未与轮数一起测。

### [Decomposing Uncertainty through Input Clarification Ensembling](https://arxiv.org/html/2311.08718v1)

v1 §3.4/Eq. 4 固定回答权重，分开澄清间答案差异与澄清后的组内不确定性；这是所定义生成模型里的分解，不等真实 epistemic/aleatoric 因果识别。§4 默认 GPT-3.5，采 10 个预测并合并语义等价答案；AmbigQA 用 GPT-4 作澄清器并检索 16 个示例。Table 2 在 AmbigQA 的歧义 AUROC 71.7，数据本有人注澄清的参考达到 89.8，不是线上可获得上限；Table 1 Natural Questions 检错 F1 80.2 不胜 Ask4Conf 的 83.9。需计澄清、采样与语义合并，不能把自身生成的澄清当用户选定的意图。

### [MAP's Not Dead Yet](https://arxiv.org/pdf/2311.08817v1)

v1 §2.1–2.2 的构造反例不依赖训练或搜索失败：高质量概率分散时，少量概率质量集中到低熵坏结果就可能改变全序列众数；另一例中坏结果分散，采样易遇坏结果而众数仍好。§3 MarianMT 等精确搜索只核特定长度条件下的众数，避免把近似 beam 的失误当全部来源。§4.2 的近似 ACBS 另测 WMT'17 中译英开发集；参考长度已知、同 beam=5，长度比 1.0 对照得分胜/负 62.5/26.4%，其余并列；BLEURT 63.9 vs 59.9，而 BLEU 17.3 vs 17.4。精确搜索代价过高，参考长度不是线上已知输入；条件分布的最可能序列也不代表原模型众数、事实或服务延迟。[Ch20 Greedy 与序列 MAP](../../../../books/part-02-model/20-sampling.md#greedy-decoding每步取最大值)已在逐步贪心的两步例后另补完整序列的自造分布例：十条正确各 0.09，唯一错误 0.10，精确 MAP 选错而原分布采样 90% 正确。不是论文跑分，也不是训练失配或搜索近似；书稿实际改动已获独立写后复核。

### [OVC：开放词表视觉分类认证](https://arxiv.org/abs/2311.09024v1)

[v1 PDF](https://arxiv.org/pdf/2311.09024v1) §§III B–C、IV、Table II 与 Figs. 7–10。固定输入、图像 encoder、同一组随机扰动样本及原证书定义的归一化空间，只更换文本分类读出时，可缓存真实视觉 embedding；它与为同一新读出重新编码这些样本的精确路径给出相同证书，不是把旧分类器的证书直接继承给新分类器。首次编码、缓存占用和读盘仍要计；该比较不证明端到端净加速。用拟合的高斯分布替代真实缓存时，作者观察到半径高估，经验收缩不能作为数学证明。Ch72 边界讨论不是这一归一化视觉设定的证书推导；仅报告固定路径的等价条件与近似反证，不扩为通用认证或服务保证。

### [Imagine the Unseen World](https://arxiv.org/html/2311.09064v1)

v1 §2.2 保证每个原语都在训练出现，固定任务规则但保留未见属性组合，控制训练所见组合比例；不是开放世界数据或多步 rollout。Table 1 的 Hard CLEVR，LPIPS（低好）Slot-SSM 0.1139 vs I2I-ViT 0.2153；更复杂纹理的 Hard CLEVRTex 则 0.3590 vs 0.2950，真值对象 oracle 是 0.1404。状态先验收益反转；oracle 得到了其他组没有的对象表示，只表明感知/规则联动问题可查，不能从差值唯一归因。图像相似度不是物理保真或策略安全。

### [Goal Prioritization](https://arxiv.org/abs/2311.09096v1)

v1 §3 将安全优先级显式写入生成决策，§4.1、Tables 2/4 分别测所选防御结果与良性效用。Table 4 同一 Llama2-13B 比 aligned SFT 与优先级训练，综合不安全输出代理为 20.3% 和 6.6%，良性胜率反为 70% 和 67%。固定 RoBERTa 安全判分限其验证人口，良性侧只有 100 项 AlpacaEval 和模型裁判；不等全任务无损或安全证书。显式条件、额外训练或上下文均有成本，不能从两个分数推出部署预算、权限或安全发布结论；只采用防御评价，不记录攻击构造、复现或训练配料。

### [Generate, Filter, and Fuse](https://arxiv.org/pdf/2311.09175v1)

v1 §3–5 把扩写生成与筛选后结果逐一送 RankT5，再融合排名，避免先把生成文本并到原始 query。固定原有候选人口的 TREC/BEIR 表 1 中，ListwiseRankT5 的 BEIR nDCG@10 原 0.5089，拼入 query2doc 为 0.4371、逐扩写融合后为 0.5147；表 3 加回原 query 项时 Wiki+News 也有下降。是候选重排证据而非检索召回证明，生成、筛选及额外重排全付费，未测服务尾延迟。

### [Pearl](https://arxiv.org/html/2311.09180v1)

v1 §3 先用辅助生成模型估每份历史文档对已知目标的帮助，据此选请求、正负文档并训练 cross-encoder，在线不用目标文本。候选池每用户多为数百资料，不是全量语料检索。Table 1 的 Reddit 样本上 GPT-3.5 BM25 与 Pearl 立场 Macro F1 为 61.66 与 65.34，词规则提取的立场不是写作偏好；同模型 WorkSm 的 BERTScore-F1 0.3657→0.3649，Table 2 的 davinci WorkSm 人工判相似也有更多偏 BM25。训练期生成式打分和在线 cross-encoder 的成本不可由排名或自动评价抵销。

### [ContraDoc](https://arxiv.org/pdf/2311.09182v1)

v1 §3.2/4.2 用生成并由人验证的文档矛盾，分别验是否矛盾、定位证据和全正例中同时命中两关。Table 4 GPT-4 在判“有矛盾”的相关条件下报告证据命中 92.7%，但全部正例的判断加定位只有 35.6%；PaLM2 判正召回 83%，误报率栏 37.6% 的分母是整个集合。§5 还观察到情绪/视角等类较难，不把这个人造验证集的频率当真实线上错误率。定位增加证据长文本处理与人工复核，仍不证明矛盾可修；Ch80 已分开诊断定位、修复和错误干预。

### [Towards Verifiable Text Generation with Symbolic References](https://arxiv.org/html/2311.09188v1)

v1 §2 把结构化源里的字段引用交给渲染器解析，可把证据路径随文本显示；不能解析时要明示失败，不等无引用文本一定正确。Table 2 的 GPT-3.5-4K 零样例 SynthBio，直接方案 BLEU 26.636 vs 纯文本 31.147；转写后再插入引用的两段路线增加生成成本。§3.1 的 Rotowire 错把一节当半场且成功渲染，说明字段存在不验表达式语义；转换成命名 schema 有制备成本。采用边界限有结构数据时缩短核对路径，不采“可渲染即可信”。

### [Never Lost in the Middle](https://arxiv.org/html/2311.09198v1)

v1 §3/§5 在加窗后训练重复问题、输出文档索引再作答；不是修改模型 Attention kernel。Table 3 完整/去问题复述/再去索引的多文档 Rouge-L 44.7/38.8/36.9，简单合成索引任务则 98.5/98.0/0.7，但合成任务本身的答案接口靠近索引；只加窗 8.7/7.5 的训练目标也不同。Fig. 4 打乱前十文档，所测 Ziya-Reader 仍掉 3.8 点，其他模型更大但配方与采样不同，不能据此将效应归给 Attention 热图或保证任意长度。Ch22 已要求用真实目标任务改变证据位置来验证有效上下文，并保留短窗/检索回退。

### [Functionality Learning through Specification Instructions](https://arxiv.org/pdf/2311.08481v1)

v1 §3–4 将测试套件功能转为 prompt 中规范，保留未示范功能与普通任务测试，分开同有/无示范对照。Table 2 加规范（示范侧固定）六模型平均差为 −0.10/−1.60/−0.70/+1.17/+1.34/+1.29 点；按任务差别明显，情感、阅读无同样转折；验证对同套件行为迁移，不是超越某通用参数门槛。单次运行与额外 prompt 成本均保留。

### [MAgIC](https://arxiv.org/pdf/2311.08562v1)

v1 §4/Eqs. 1–3 让模型读历史、生成各角色的视角估计，再把中间记忆送回决策提示；可为文本或概率格式，不是外部独立状态真值。Table 1 中 Llama-2-70B 的总体 Win Rate 18.1→30.7，Consistency 74.0→67.0；同记分的单一强项不代表全套能力提高。附加分析、额外提示和互动成本都变，不能唯一归因图结构或外推实际协作。

### [ACID](https://arxiv.org/pdf/2311.08593v1)

v1 §2–4 用语言模型离线生成摘要型 keyphrase 标识，同 160M Pythia 与约束 beam 解码下对比层次聚类 ID、前缀和 BM25 词标识。Table 3 的 NQ 100k top-1 中 ACID 40.9、聚类 40.8、直接首 30 token 47.7；top-20 则 ACID 75.9 对首词 74.4。Table 4 MSMARCO 100k top-20 对 BM25 ID 是 84.0 对 82.9，不偷换为 BM25 检索器表现。制备 ID、约束索引和文档变化维护均付费，未证开放语料更新。

### [Multistage Collaborative Knowledge Distillation from Large Language Models](https://arxiv.org/html/2311.08640v1)

v1 §3–5 先取黑盒老师伪标签，各轮学生仅对相异切片做预测，再用作下轮训练资料，用数据隔离减少重复拟合自己见过的样本。PTB 的 50 人工标签时 Table 1：同 T5-Base 普通蒸馏 71.6、全数据后自蒸馏过滤 72.4、两阶段 73.9、三阶段 74.2。只测解析；后一轮净增很小，还要重复生成和训练，教师 logits 不可用，不批准整体费用或任意任务超师。

### [Explore Spurious Correlations at the Concept Level](https://arxiv.org/html/2311.08648v1)

v1 §3–5 用概念标签构造边际较均衡但条件偏斜的人口；Table 4 反事实增样在入选八个设置中平均绝对 Bias@C 4.90→2.74，减样到 3.43；Amazon Shoe 的 Color 切片相对原始却 1.38→2.06。增减样的总量不同，屏蔽词也同时改评测输入；概念判定有模型标签或单数据集人工参照，不是概念因果真值。保条件评测与效用分账，合成、标签复核和回归另计。

### [OFA](https://arxiv.org/pdf/2311.08849v1)

v1 §4–5 用外部对齐词表给新 subword 选初始化，再分解 embedding；多语 encoder 的语言脚本、维度及继续训练一起构成配置。Tables 1–3 的 OFA-multi-400 embedding 约 161M 参数 vs 768 版 309M；五种任务上更小的 400 并非逐项赢 768。训练 420k 步的随机 XLM-R 对照在原文尚未结束；每 10k 步计时不是等质量总成本，不将 embedding 参数差写成生成显存或时延收益。

### [Identifying Linear Relational Concepts in Large Language Models](https://arxiv.org/pdf/2311.08968v1)

v1 §3–4 先拟合特定关系的线性映射，再由客体表征反推主体位置的方向；分别比较分类与输出干预。Table 5 Llama2-7B LRC 中间层方案读出 0.81、干预 0.78，对 SVM 0.73、0.69；GPT-J 中间层读出 0.81 虽好于末层 0.78，干预 0.84 反不及末层 0.86。关系筛选、层选择和干预人口约束外推，不能从方向可控推出知识唯一存放；Ch5 已分离表征读出、局部干预和排他定位。

### [GRASP](https://arxiv.org/pdf/2311.09048v1)

v1 §3–5 把视频语言 grounding 与后续可行/不可行物理评价分开，使用同一套 Unity 生成。Table 2 的 PandaGPT “形状颜色”正/负正确率 1.00/0.00，均值 0.50；Table 3 开放式同项 0.49，Video-LLaMA 却从二分类平均 0.54 到开放式 0.84。两种题型不能共用标尺，可能是问法/视觉编码/答法偏差而非物理规则缺失。人工场景、帧预算与评语解析只支持具名诊断。

### [Does Pre-trained Language Model Actually Infer Unseen Links?](https://arxiv.org/pdf/2311.09109v1)

v1 Table 1/§3–4 分开匿名替换实体、关系和描述，对照随机初始化和预训练权重，防止真实知识图谱链接先被记忆。Figures 5–7 原始设置通常预训更好，但改实体与描述多有持平或反向；Table 4 目标实体有时直接出现在原始描述。合成匿名也会改变可用文本语义与学习难度；Hits@10 只限所测模型，不量可识别的训练泄漏或一般推理比例。

### [CLEAN-EVAL](https://arxiv.org/html/2311.09154v1)

v1 §3–5 以生成改写、人核及相似度筛选作受控敏感性复测；Table 1 ICL 情景把测试题先作为示范，非观测真实预训练泄漏。GSM8K 的示范泄漏/干净对照/改写准确率 64.33/12.33/50.67；校准明显降低泄漏分，但仍高出干净 38.34 点。改写语义与题难漂移、筛选器和测试复用仍要付费并检查；Ch66 已要求区分复用测试的调试通道与独立验证，不能用同题改写代盲集。

### [The Role of Chain-of-Thought in Complex Vision-Language Reasoning Task](https://arxiv.org/pdf/2311.09193v1)

v1 §3/Table 2 在 Winoground 上先描述再决策，用同首轮描述后，GPT-4 纯文本 CoT 78.75，GPT-4V 保留图像 80.00，后者两轮不提示 CoT 为 79.50。没有新外部观察，不把差异只归于 CoT，文本与图像消费者及调用预算都变，且不是多任务泛化。表 3 时间动态小切片仍只有 7/16。

### [Structural Priming Demonstrates Abstract Grammatical Representations](https://arxiv.org/pdf/2311.09194v1)

v1 §3–4/Fig. 1 与附录 B 在多规格 XGLM 上比较另一语言的句法刺激怎样改变两种后续构式的归一化相对概率。荷兰语→英语中的大多数模型方向与人实验证据同向，1.7B 项多比较校正后仅边缘；人类条件另含图像，作者比较方向而非效应大小。计算候选概率和标注刺激的成本不同于开放生成；因果操纵的是输入刺激，不是定位内部单一语言无关神经构件。

### [ConvNet vs Transformer, Supervised vs CLIP](https://arxiv.org/html/2311.09215v1)

v1 Table 1 的监督 ViT/ConvNeXt ImageNet-1K 均 83.7、参数约 87/89M；Table 2 冻结特征 VTAB 线性 probe 总分却 67.8/71.0，两种 CLIP 都 72.2，但后者 ImageNet 对照是 zero-shot，不是跨范式同分。§3.3/Fig. 5 的 15-bin ECE 在所测 R 集上 CLIP 虽更准却更过信；固定预训练时数据和目标纠缠。迁移要重做线性头，不能用近似 FLOPs 与分类分数推出线上校准或速度。

### [Explaining Black Box Text Modules v2](https://arxiv.org/pdf/2305.09863v2)

[v1](https://arxiv.org/pdf/2305.09863v1) 已有 54 个合成目标和受限语料/噪声对照。v2 新 Table 2 与 Fig. A2 变化的是候选片段、样本和说明生成设置；Table 2 默认人工等价准确 0.883，片段数量或窗口选择的变体可到 0.815；主题模型对照约 0.093–0.111，但候选产生的能力不同。Fig. A2 的语料饱和只限 WikiText 片段实验。解释依赖可见词库和生成/人工判分，且全部探测与验证需付费；不把恢复合成标签当自然模块的因果定位，不采用跨学科应用。

### [Discriminative Diffusion Models v2](https://arxiv.org/pdf/2305.10722v2)

[v1](https://arxiv.org/pdf/2305.10722v1) 少样本 Table 2 的 Diffusion/CLIP prompt All 20.43/18.03；v2 §5.1–5.2/Table 2 明确把二分类和开放问改成不同候选匹配，All 是 60.18/59.58，Binary 67.36/67.32。对同版内部仍略优，但两版不是同人口或自由文本 VQA，旧数字不交叉比较；新协议也不能消除模型训练语料与视觉分辨率差异。需计多候选扩散打分，不能从匹配表推部署速度。

### [GPT4Table v3](https://arxiv.org/pdf/2305.13062v3)

[v2](https://arxiv.org/pdf/2305.13062v2) 已给主格式分数、结构识别和 table-size 控制，不重列。v3 附录 Table 6 新增下游任务按格式、是否包含格式说明、表分隔和角色提示拆分。在 HTML 上去掉格式说明，HybridQA 47.29→44.00，SQA 71.31→72.19，ToTTo BLEU-4 12.30→14.53；不能把统一的格式说明当净益。不同 prompt 长度、多任务指标与额外构造成本均保留；该表不决定解析器、证据一致性或线上吞吐。

### [Are Large Language Models Robust Coreference Resolvers? v2](https://arxiv.org/pdf/2305.14489v2)

[v1](https://arxiv.org/pdf/2305.14489v1) Table 7 只列 dcoref 与 InstructGPT 的两时期。v2 §4.3/Table 7、附录 A.2 在 1989 同集区分 gold/silver，另给 2019 与 2023 silver，每组 56 文本。InstructGPT gold 1989 80.9 与 silver 同年 78.2；后两期 silver 是 80.5/81.7。CodeLlama-34B 由 1989 silver 57.4 到 2023 55.3，稳定性不能概括所有模型。用自动教师给 silver 标注、还做文档结构分层；不把与银标更一致当面对真实时间变化必然稳健。

### [Masked Image Residual Learning v3](https://arxiv.org/pdf/2309.14136v3)

[v2](https://arxiv.org/pdf/2309.14136v2) 已给旧 MAE 截断现象与 MIRL 结构。v3 Appendix E/Table 10 新增 ViT-S 都不预训练末三块的对照：MIRL 完整/截断微调准确是 82.3/82.0，MAE 完整/截断是 81.0/81.7；这仅是当前深层 PRE 训练目标下的方向反转，未报告重复精度或同预训练 wall-clock 下普适效果。Appendix D/Table 9 的单 V100 batch 256 测不同深度的图像推理，不能把模型形状差的 throughput 归于预训练方法或泛化到大模型服务。

### [ReadMe++ v2](https://arxiv.org/pdf/2305.14463v2)

[v1](https://arxiv.org/pdf/2305.14463v1) 已有未见领域和跨语种细分。v2 §4.5/Fig. 7 对 Llama2-7B 英文阅读难度在固定 shot 数内改变 1/2/4/8 个示范领域，并独立平均五次，相关性在多数而非所有格提升。改变领域也改变候选样本分布，未匹配输入 token 或证明机制对所有任务有效；同节发现转写人名等易被基于 tokenizer 稀有度的评价器误向难句侧。人核、示范检索及跨域回归另计，不以单任务相关性定通用选择规则。

### [Prompting and Adapter Tuning for Wav2Seq v3](https://arxiv.org/pdf/2310.02971v3)

[v2](https://arxiv.org/pdf/2310.02971v2) 到 v3 Table 2 未换数值；§5.1 修正比较的叙述。ASR 100h WER 对 SpeechPrompt 为 34.17→9.28，从表可复算相对降 72.84%；slot filling CER 为 59.47→9.69，相对降 83.71%；不能沿用 v2 的 50%/85%。v3 摘要仍写 53% WER，不使用。自身从 100h 到 10h 的 WER 差是 14.13−9.28=4.85 个百分点，且同 10h 下不胜整模微调的 10.20。两种 prompting 前端预训练任务及参数预算不同，结论限同期表的明确分母、语音任务和方法，参数更少不代端到端训练或推理耗时。

## 5. 缺口与下一步

- **本窗终态保留，TIME 工件归属**：Replacement #544 的 v2 正文主要为相同证据的引用/版式和代码入口披露；仓库的实质 [TIME code](https://github.com/guillaumejs2403/TIME/commit/68ee570c74a3671ceaa8a029bf21965d290967ce) 提交时间早于本窗起点 UTC 11-15 16:00，公开事件时钟未恢复，不能改写为本窗首次 code release。只有带日期的公共 push/release 或同期实际公开代码快照才重开该 artifact，论文旧机制不借此入窗。
- **本窗终态保留项，外部缺口**：Emu Video/Edit 的最早已取回官文 11-17 00:01:17 BJT，官方同题社交公告 00:03:11 BJT；未取得 11-16 BJT 内的同版公开材料，不入本日。只有早于本窗右界的同版网页原件或官方发布时钟才定点重开两家族；更早 CDX 空不证未发布。其余 §2 指名历史目录/正文若恢复，仅重开该切片。混元依用户暂停，不恢复。所有以上保留项不用于正面证据、不进入 Books、不支撑无遗漏断言。

## 6. 复核

复核者：主对话（非 11 月 17 日日报作者；与另一非作者的首批回执合并）

结论：通过

合并[首批回执](../_sources/daily-20231117/CALIBRATION.md)与[后续复核](../_sources/daily-20231117/DISCOVERY.md#整日独立复核补证)。重新取得完整同期榜，对回 §3 的 53 个榜位/确版，逐项核 §4 的采用命题、关键对照和 Books 决定，核具名高信号排除，并分层抽检常规排除；未把榜内未入选材料称为逐稿复核。核 OpenAI 同窗复本、Seed 11/12、ChatGLM3 补丁、Meta 跨窗和 SC23 议程/早期原件。复核追加 OVC 与 Goal Prioritization 的可分离防御证据，隔离攻击方法；未写成保证。实际检查 Ch20、Ch62 diff 和邻接原段，前者的概率和为 1、结论不依赖错误的论文示例数字，后者与 v2 Fig. 5/B.2 一致且保留完整计费和保守退路；Ch22 仅报告。无生产实验或复现；§5 各缺口不进入 Books 或当窗正面证据。

机器校验：V3 日报结构、窗口、候选与审阅标记通过；不替代上述独立复核。
