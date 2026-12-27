# 2023-04-08 Daily：北京 04-07 首批校准交接

- [arXiv 原榜 04-07 02:48:13 UTC](https://web.archive.org/web/20230407024813id_/https://arxiv.org/list/cs/new)显示 Fri 7 Apr，1–489 一页、分 New 1–259、Cross 260–305、Replace 306–489。缓存 `20230407.arxiv.20230407024813.html.gz` 解压哈希 `b10b4b09fbe0ef71f19c247a18cc6f6c6e7accfbe7085c537a2f85933687dffa`。本窗北京 04-07 为 UTC 04-06 16:00～04-07 16:00（右端不含）。[DataCite 日注册入口](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-04-06T16%3A00%3A00Z+TO+2023-04-07T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)缓存 643 条/3 页，是新发 ID 和同件去重线索，不替代官方 Replace。
- [Google Research Atom 北京日窗](https://blog.research.google/feeds/posts/default?published-min=2023-04-06T16%3A00%3A00Z&published-max=2023-04-07T16%3A00%3A00Z&max-results=50)共 2 项。 [Project Starline](https://research.google/blog/how-project-starline-improves-remote-communication/) 原字段 2023-04-06 12:22:00.000 -07（北京 04-07 03:22），本次说明对比视频会议中的人类沟通行为，并非模型或系统架构研究的新证据，拟排除。[HyperBO 博文](https://research.google/blog/pre-trained-gaussian-processes-for-bayesian-optimization/) 原字段 2023-04-06 10:02:00.010 -07（北京 04-07 01:02），现页指向后续期刊且说明链接更新；机制对应较早 [2109.08215](https://arxiv.org/abs/2109.08215)。核同一原稿的先验学习和对照设计，未判新机制前不得以博文日期重列。只考虑普通模型训练超参调优。
- Cerebras-GPT 后续论文本日在 New #222，模型/权重的企业原宣布见 [2023-03-28 官方稿](https://www.cerebras.ai/press-release/cerebras-systems-releases-seven-new-gpt-models-trained-on-cs-2-wafer-scale-systems)；本日候选需绑定以前原件没有的训练/尺度证据，不能将开放工件改为本日首发。

## 首批完整题摘：待非作者校准

按模型缩放/训练、推理级联、检索对齐和反事实、具身任务图、生成/表示预训做标题发现。以下题摘已读全，未引用 headline 作为结论：

| 材料 | 拟处置与必要反证 |
| --- | --- |
| New #4 [BiSupervised](https://arxiv.org/abs/2304.02654v1) | 拟入选，PLATFORM-GATEWAY：本地门负责减少远端调用，远端门负责拒绝或后备，两种错误与成本不能混看；核实际远端成本、错放/错拒率和四任务阈值，不承诺普遍更便宜。 |
| New #37 [Behavioral estimates of conceptual structure](https://arxiv.org/abs/2304.02754v1) | 拟入选，WORLDVIEW-REPRESENTATION：同一模型的概念结构估计可能强依赖提问任务；核两类 elicitation、人类参照和采样不确定性，不能把行为估计当直接读取模型内部。 |
| New #95 [Can Large Language Models Play Text Games Well?](https://arxiv.org/abs/2304.02868v1) | 待校准，AGENT-PLANNING：终局游戏分未能区分掌握世界状态与仅给局部动作；核失败是否有受控反证、对比信息权限，不能用旧 ChatGPT 单设置签认模型不能建 world model。 |
| New #152 [Revisiting Dense Retrieval with Unanswerable Counterfactuals](https://arxiv.org/abs/2304.03031v1) | 拟入选，AGENT-RAG：文本相关可以不具可答性，无答案反事实作为对照检验重排，查 synthetic 偏差与实际 reader 提升。 |
| New #157 [ETPNav](https://arxiv.org/abs/2304.03047v1) | 拟入选，MULTIMODAL-EMBODIED-VLA：从无全图的视域/历史维护在线拓扑给长程计划、低层执行仍校验连续障碍，核地图动作权限和 held-out 仿真。 |
| New #202 [CoT-MAE v2](https://arxiv.org/abs/2304.03158v1) | 拟入选，AGENT-RAG：同编码瓶颈用密/疏两种表示及自编码/自回归两种目标，须定点查比较中是否真正区分了哪个组件带来迁移，不能用加模块数量作理由。 |
| New #222 [Cerebras-GPT](https://arxiv.org/abs/2304.03208v1) | 拟入选，WORLDVIEW-SCALING-LAW：只核 04-07 论文带来的固定预算、开放数据和尺度预测证据；3 月权重发布另分事件，理论 FLOP 不是 CS-2 端到端与 GPU 成本。 |
| New #245 [When do you need Chain-of-Thought Prompting for ChatGPT?](https://arxiv.org/abs/2304.03262v1) | 拟入选，AGENT-PROMPT：旧 CoT 头部结果不自动移植至 instruction-tuned 模型；相同题的零样本有/无提示对照是证据候选，“记住数据集/可验证训练数据”只是作者假设。 |
| New #252 [Instruction Tuning with GPT-4](https://arxiv.org/abs/2304.03277v1) | 拟入选，TRAIN-SFT：同类机器生成监督只换更强教师/语言源后是否可提高持出；尤其检查教师数据与评委是否同源，不能记成独立质量验证。 |
| New #257 [Diffusion Models as Masked Autoencoders](https://arxiv.org/abs/2304.03283v1) | 拟入选，MULTIMODAL-REPRESENTATION：以 masked context 限定扩散训练，使表示初始化与生成式 inpainting 同时可测；需匹配训练预算和保留纯扩散预训的负对照。 |
| New #32 [Core Challenges in Embodied Vision-Language Planning](https://arxiv.org/abs/2304.02738v1) | 代表性排除：完整摘要为任务分类及已有 KPI/模拟器综述，没有新的执行机制或对照；如全文线索指明跨任务指标失配的新分析，再局部重开。 |

恢复：独立校准后开始 exact-v1 必要证据。其他题摘、重要修订、按日机构入口及早稿事件去重仍未闭；不以日报相邻而自动继承其候选。混元保持暂停。

## 机构源终态与实质排除

- 当窗 UTC `from=20230406160000&to=20230407155959&output=json&filter=statuscode:200&limit=6` 的 12 个精确 CDX：OpenAI Research、DeepMind、Qwen、DeepSeek、Kimi、Z.ai、ERNIE、MiniMax EN/CN 返回 HTTP 200 `[]`；另三处有可读实体。OpenAI [RSS](https://openai.com/news/rss.xml)按日期过滤的实际切片本窗 0，另缺 Research。
- [Anthropic Research 当窗 01:47:16Z](https://web.archive.org/web/20230407014716id_/https://www.anthropic.com/research)实读精选一条和 15 张带日题录，最晚 03-16；不代其他同期发布入口。[FAIR 旧 Publications 18:27:15Z](https://web.archive.org/web/20230406182715id_/https://research.facebook.com/publications/)实际 10 张 Paper 卡，日期标签范围 05-05～06-20，即使在本窗档案展示也不按捕获日入选；不能从首屏证明没有早期原件。[Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-06T00:00:00&before=2023-04-08T23:59:59&per_page=100&_fields=link,date_gmt,title)定点 UTC 返回空数组，非完整 FAIR 历史。
- [Google Pubs 当窗 14:05:21Z](https://web.archive.org/web/20230407140521id_/https://research.google/pubs/)并非只有动态壳：从该壳的资源名恢复 [14:05:27Z 原始 JSON](https://web.archive.org/web/20230407140527id_/https://research.google/static/data/publications-baaf3d823d29bbd536f4d0f0c7d8dc8d76c6b1329d89cb37b093815ee6bcd59c.json)，完整 gzip 解压、结构校验，`publications` 15,042 条、`year=2023` 有 152 条。年是唯一单列日期字段，`venue_html` 在这 152 条未见对应 04-07 的日标签；不可用发布年或快照时点反推单篇所属，也不可将不可裁当零论文。若获同期按日可裁原件才定点重开论文子源。Google Atom 两条可证，DeepMind Research 仍无可裁档。
- **Google 两条 Atom 代表性排除**。Starline [原页](https://research.google/blog/how-project-starline-improves-remote-communication/)明确该技术 2021 已发布，本窗读到的是复合产品和普通会议的人类沟通行为比较，不隔离某个视觉/模型组件或新系统实现，不采用为模型质量。HyperBO [本窗博客](https://research.google/blog/pre-trained-gaussian-processes-for-bayesian-optimization/)注明后续更新期刊链接。手工 GP 先验改为跨任务最大边际似然拟合、PD1 与持出调参已在 [2109.08215v1 §§4–5](https://arxiv.org/html/2109.08215v1#S4)；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2109.08215)为 `arxiv.content`、`findable`、registered 2022-02-21 03:05:04Z，只作更早界。另成功回读[2023-03-07 04:58:51Z 原始 arXiv 页](https://web.archive.org/web/20230307045851id_/https://arxiv.org/abs/2109.08215)，页面历史和历史链接已给精确 v5；[v5 §7.6](https://arxiv.org/html/2109.08215v5#S7.SS6)实际已有 HPO-B，多任务先验及两组实证均非本博客新增。只讨论普通超参调优，未看跨到受限工程的应用。
- **Qwen 04-07 企业邀测有限事实**：[阿里云创业页 04-11 原通知](https://startup.aliyun.com/city/sh/notice/1645704943035387906.html)明确回溯 04-07 启动限定邀请，单独[04-11 发布会官方稿](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)谈产品集成和 API 申请。不能把 04-11 的 API、稍后的公开权重或稳定能力倒灌 04-07。这里只用第一方日期陈述核当窗服务范围，未有可验证技术机制、版本、精度或对照，不作为技术候选。其余具名同期研发目录仍缺。
- **ChatGLM 默认监听排除经公开树验证**。当窗捕获 Git 图 12 条，ERNIE legacy 0。确见 [c9f68cf 精确补丁](https://github.com/zai-org/ChatGLM-6B/commit/c9f68cf39a63660e831310675d7a8f8ba934fbd2)在 `web_demo.py` 显式扩大监听范围，但必须区分被合并的提交与合并后实际文件。[03Z 公共 PushEvent](https://data.gharchive.org/2023-04-07-3.json.gz) `28263609408` UTC 03:18:42、head `e3943665505…`；[08Z 公共 PushEvent](https://data.gharchive.org/2023-04-07-8.json.gz) `28267531714` UTC 08:44:36、head `7836739311…`，二者均为官方 `public=true` 主线。确认 `c9f68cf` 是后者祖先，但 [03Z 工件](https://github.com/zai-org/ChatGLM-6B/blob/e3943665505f324f6136d5d65f0c94d8019caac7/web_demo.py)与 [08Z 实际工件](https://github.com/zai-org/ChatGLM-6B/blob/7836739311cd44c06962c37df0fd6fc08692e710/web_demo.py)以及中间合并树 `c44c68c5` 的文件 SHA-256 同为 `34cb25c69e4904427244a4227904b4437dc370a1b591a0f553192c12994e57ac`，均 `launch(share=True, inbrowser=True)`，无新增 bind/port。不能把未存活的分支差异写成已发布默认变化，也不声称整个小时没有其他推出路径。#433 typo、`6426660` 加 `sentencepiece` 和 `0cf46b2` 放宽 protobuf 版本只证案头依赖声明，未验证实际环境/内核，不归模型运行机制。
- Seed 2023 年档论文/博客及 US/CN 共 11/0/0/0，无续页，按 PublishDate 暂无本窗记录；供本次裁切，不推断所有同期研究。机构源终态仍仅用同窗第一方原件、具名事件定点重开。混元暂停，不接触替代来源。

## 后续完整题摘与先前声明分离

- **Cerebras-GPT 本次实际候选范围**：[03-28 企业发布](https://www.cerebras.ai/press-release/cerebras-systems-releases-seven-new-gpt-models-trained-on-cs-2-wafer-scale-systems)已公开七个规模和 Chinchilla 训练预算的工程结果。exact v1 [§3.3–4](https://arxiv.org/html/2304.03208v1#S4)另给 SP / μP 在相同实验安排里的尺度方差比较、并将一次预训练与预期推理 token 的支出放同一条 Pile-loss/FLOP 曲线。仅拟保留**生命周期预算**与受限受控对比，不重复算权重开放，不把预计推理量、参数规模和 FLOPs 冒作真实 GPU/CS-2 账单或普遍交叉点。
- [#109 Audio Captioning](https://arxiv.org/abs/2304.02916v1)拟准入只限文本分析：音频 patchout 与派生标签各自对检索/描述作用，需要独立消融和真实推理费；不获取或输出示例中的音乐。
- [#149 TagGPT](https://arxiv.org/abs/2304.03022v1)拟准入普通标签工作流：生成后匹配与先筛允许集合是不同消费者，先核真值、映射误差与普通两库人口。不扫暂停机构，不把 OCR/ASR 文字标注当模型已看到媒体。
- [#179 CL-DETR](https://arxiv.org/abs/2304.03110v1)拟准入：增量类别下同时处理教师背景预测与新标注冲突，按真实新旧类和同回放预算核条件。
- [#236 文学段落翻译](https://arxiv.org/abs/2304.03245v1)拟准入：同模型输入段落或逐句的比较可检验文档权限，双语人评中仍有高代价遗漏，不能用整体人评优胜改写成译文完备。
- [#256 DependencyViT](https://arxiv.org/abs/2304.03282v1)拟准入：反向 attention 改变按子 token 归一和信息传播角色，粗树出现不证明真实结构；分别查语义分区和实际可剪 token 对照。
- [Cross P2M](https://arxiv.org/abs/2304.02968v1)待校准：若有同精度、同视觉负载的像素端计算证据而非技术全景综述，核实际模拟/芯片证据和带宽边界；否则只记范围外硬件综述。

## RPTQ 当窗更版核验

Replace #472 [exact v2 §5.2](https://arxiv.org/html/2304.01089v2#S5.SS2) vs [exact v1 §5.2](https://arxiv.org/html/2304.01089v1#S5.SS2)，同时对照 Table 1–3 并确认原榜是北京 04-07。v1 把 `W4A8` 的文字释义误写成权重和激活都 4-bit；v2 改成 `W4A4` 对应两者 4-bit，而表格的 W4A8/W4A4 行及结果仍分开，未见这部分有新训练或提升。v2 §2.2 还补认已用显式范围重排的 PGQ；当窗只拟准入**评测配置身份的纠错**，不重算原 RPTQ 家族分数，不能把 v2 的解释倒签给 v1。上一窗口证据只采用实际分组与布局，不依赖该处冲突数值；若整合 Ch49 应保留既有参与者和实际协同重排的区别。

## 其他重点更版确版对照

均来自北京 04-07 原榜 Replace 位号；只对读与项目主线相交的版本差额。不同代的推理吞吐、统计人口和书稿采用均不跨日报套用。

| 原位／两版 | 具体判定 |
| --- | --- |
| #321 [硬件 Pythia v4](https://arxiv.org/html/2109.12021v4) → [v5](https://arxiv.org/html/2109.12021v5)；#368 [Morpheus v1](https://arxiv.org/html/2209.10914v1) → [v2](https://arxiv.org/html/2209.10914v2) | 拟不重列。Pythia 这里是处理器预取器，不是同名 LLM 套件；Table 4 的 24 KB QVStore +1.5 KB 队列已在 v4，v5 补合计 25.5 的 KB 文本单位，未改元数据预算。Morpheus 实读正文/主表 diff 只见感谢段格式字符，不采作新增缓存性能。 |
| #344 [EfficientViT v2](https://arxiv.org/html/2205.14756v2) → [v3 §§2–3](https://arxiv.org/html/2205.14756v3) | 拟重要修订。v2 已做 ReLU 全局线性注意、局部多尺度和移动端比较，不重复算机制。v3 新增 B 系列分割数据点及 [ADE20K Table 6](https://arxiv.org/html/2205.14756v3#S3.T6) 的设备预算：Snapdragon 8Gen1 CPU、TFLite、batch 1、FP32，r480 B1 42.7 mIoU / 0.10 s，SegFormer-B1 42.2 / 0.65 s。整模型、输入尺寸及算子实现都可能不同，不从表倒推出 ReLU 归一是唯一原因、任意尺度都快或生产尾延迟。 |
| #402 [Teaching Matters v1](https://arxiv.org/html/2212.03862v1) → [v2](https://arxiv.org/html/2212.03862v2)；#404 [Data-Based Distillation v3](https://arxiv.org/html/2212.05422v3) → [v4](https://arxiv.org/html/2212.05422v4) | 拟排除本次版本事件。前者读同六种监督的 ViT，新增同期工作和表达澄清，没发现主条件比较换训练人口；后者精准两版相应正文和表无影响中心结论的改动。不能拿文献重排当监督新机制。 |
| #408 [RegMean v1](https://arxiv.org/html/2212.09849v1) → [v2](https://arxiv.org/html/2212.09849v2) | 拟不重列。可复用的线性层输入二阶矩和 OOD 合并五/六模型结果在原版已有；把至多 1,000 训练批次的输入统计从成本段移到超参段，主要两张表保持。所谓无训练样本交换不等计算统计不需要本地训练样本；不靠改措辞批准数据隐私或零准备成本。 |
| #409 [Not Just Pretty Pictures v1](https://arxiv.org/html/2212.11237v1) → [v2 §4.1](https://arxiv.org/html/2212.11237v2#S4.SS1) | 拟重要修订。原已有人类提示改变环境、旧版也已有 untargeted 场景及背景反例；v2 新增 NICO++ 及两骨干比较，另重呈有限域描写知道／留出的 PACS 对照。只采新环境分布证据、提示可见性和真实标签保持均须保存，不由生成看起来合理声称做到了物理因果干预或模型掌握真实环境。 |
| #441 [Zero-Shot Cross-Lingual Summarization v1](https://arxiv.org/html/2302.14229v1) → [v2 Tables 2–3](https://arxiv.org/html/2302.14229v2) | 拟重要评价修订。旧 ChatGPT 多阶段/追加交互和 CrossSum 输出缩短已存在；新版新增 GPT-4 及开放模型同任务证据，GPT-4 在 CrossSum 直接与直接加交互的平均 token 数 227.1→102.2，R-1 13.7→20.3。表还明确 Vicuna demo 长输入被截断，只在 XSAMSum 评，且非会话模型没有同样交互权限。保可见内容、入口、预算和字数变化，不按模型名称归因，自动指标也不证明事实完备。 |
| #420 [Activation Search v2](https://arxiv.org/html/2301.05785v2) → [v3](https://arxiv.org/html/2301.05785v3)；#457 [Pruning-Adapter v1](https://arxiv.org/html/2303.14704v1) → [v2](https://arxiv.org/html/2303.14704v2)；#488 [ParroT v1](https://arxiv.org/html/2304.02426v1) → [v2](https://arxiv.org/html/2304.02426v2) | 拟不重列。前两项定点可抽主正文和表没有中心变化；ParroT v2 的主要文字改为澄清目前 API 访问状态，不变教师、任务对照或误差标签，原 v1 仍待 04-07 相应筛查，不改日。 |

## 作者证据收口与新增排除

[独立准入](ADMISSION_INDEPENDENT.md)后的[实际日报](../../08/README.md#3-候选与判断)为 18 项。具名原件的新增查漏如下；其中 #109 是新证据触发的去重，不是降分或因为访问困难而缩池。

- **#109 [2304.02916v1](https://arxiv.org/html/2304.02916v1) 不重列。** 定点对读 DCASE 2022 官方[获奖结果与报告目录](https://dcase.community/challenge2022/task-automatic-audio-captioning-results)的 [Kouzelis 等同名报告 §§2–4/Table 1](https://dcase.community/documents/challenge2022/technical_reports/DCASE2022_Kouzelis_60_t6a.pdf)。同 Patchout、PaSST 文字提示、预训练与 Mixup 已公开，同五行 Clotho SPIDEr `.233/.292/.293/.295/.296` 已有，arXiv 摘要提到奖项和消融但未给不同的控制结果。原稿结语也有 `DCASE2021` 字样，赛事身份以页眉、目录和同作者条目为准。不访问媒体，不另建旧日报。
- **Cross #285 [P2M v1 §§2–3、Eq. 4–11/Fig. 6](https://arxiv.org/html/2304.02968v1#S3) 不列模型级候选。** 确有 CMOS/RRAM 的像素内卷积设想与前端能量/带宽计算，并非只汇总论文；读出次数、输出通道/stride、ADC 位宽和 I/O 使结论反转。Fig. 6 是前端估算，特定 5 核/stride 的低通道点不能代等质量整条模型流水线。初步隔帧的 BDD100K 描述不是同硬件、同模型完整能耗的控制。需同任务、同质量和等 I/O 的部署对照或独立芯片实测才重开，现有值不用作性能或 Books。

待非作者复核当窗实际 18 项证据、两项新排除及其他既有分层样本。未写 Books；同期机构档案仅按 §5 重开。
