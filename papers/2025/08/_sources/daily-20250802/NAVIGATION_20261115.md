# 同一CL尾段有界查漏与实际停止

窗口2025-08-01 BJT。只修本日已取得CL July列表中ID≥22880的87个标题（含crosslist），没有把全月/宽分类建成Methods队列。87标题实际读完；正文原件仍在[D/arxiv-cl-202507.html](../../02/_sources/arxiv-cl-202507.html)。已在本日候选/初筛的身份直接复用，跨来源不加家族。查询词形/synonyms及已知KLLM/SE/Softmax正控见启动过程，官方API190条只是标题导航，不冒190完整AB审阅。

## 新补完整题摘及贡献裁定

原件navigation-five-current.xml、navigation-related-current.xml（17单页）、navigation-surveys-current.xml（3单页）、navigation-ambiguous-current.xml（4单页），均在D。精确v1另读23358/22968/22935/23334 HTML完整题摘，不用后来版本数字。current Comments逐条轻检只为已有撤回/纠错说明，不做全版本。以下凡N不评分、不进Books；没有为无关日期另建请求。

- 23104 RASL：原完整AB及同DOI恢复后，typedentity→LLM table prediction→fullschema为具体多粒度链，2+2+2=6，R46；标准必要与具体gap整合R50实际POST。
- 23319 Taboo：普通paraphrase未要求去毒仍发生敏感类别定向迁移，2+1+2=5，R50；必要仅支持语域类变化，不证明语义不忠实或安全提升。
- 23358 TeQoDO：查询现库→DST重述→为dialogue成功更新SQL ontology，2+1+2=5，R50；必要与具体Books差额见EVIDENCE/BOOKS_DELTA。
- 23404 ARS：learned nonlinear query-passage scorer，2+1+2=5，R50；Eq5/8正Std最小化与防uniform文字方向冲突，必要反侧隔离，不把正面成绩当机制归因。
- 23407 ProactiveQuestion：完整题能力不等缺项主动问答，删变量/干扰人口与后训练为实际盲区，2+1+2=5，R48/R51；REQ不代ACC，旧清晰题反退保留。
- 22914 FullTripleMatcher N：字符串/fuzzy/vector与triple上下文的KG标签/实体对齐，AB未给foundation表示/训练或模型系统的新机制；不凭KG名称映射RAG。
- 22935 TrustedO&M N：16既有NLP/LLM组件（NER/coref/link/relation等）用于维护文档的集成，local/confidential本身不是新信任保证或新的抽取机制。
- 22937 CoEOps N：LLM任务分类/RAG路由expert给AIOps答案，AB只局部routing/solution分数，没有独立新增conditional-routing规则或可复用失效边界，R48样本通过。
- 23082 FrameICL N：用FrameNet定义/例子构造ICL识别violence语义frame，局部F1不构成新prompt机制或训练推理边界，R48。
- 23334 MUST-RAG N：音乐Wiki库+context train/infer组合，无独立新增检索机制；current通知更晚ArtistMus不因此扩窗/全版本。
- 23364 HolisticTopic N：1140BERTopic runs/参数多维观察，AB没指出修正当前主线的具体新失效命题，R48；不是因为survey/传统算法标签。
- 23400 MRGSEM：原“非foundation/通用摘要”N经sole具体纠偏撤回，只重开三步决定性说明。精确v1 Sx2实读确认graph→greedySE分组→position裁组改变保留选择，2+1+2=5准入及标准必要获sole通过，当前65家族；具体Books差额见BOOKS_DELTA AU。借用TFIDF/discourse/Kshortest不冒全新发明，greedy非全局、n/c*仍有参数、摘要评分不授真实RAG充分性。
- 23740 Rule2Text N：AMIE挖规则再常见prompt/CoT让LLM释义，人评/LLMjudge没有给独立新失效边界，R48。
- 22964 VietnameseASR N：SSCFtransition/MFCC/pseudoF0等经典声学特征及性别独立WER组合，无foundation声学表示或跨模态接口实际新增；不因所有ASR都范围外。
- 22912 IllicitMarket N：ModernBERT领域finetune/手工结构+entropyweighted XGB/RF/SVM二层分类，只有领域组合成绩，未分离新的学习或执行机制。
- 23399 LocalTranslator N：CPU本地LLM的功能/易用性观察与云端选择倡议，未提供可比质量/资源取舍或新runtime条件，不把本地部署自动当新系统研究。
- 22920 DiscreteTokenizationSurvey N：current完整AB归纳8 VQ族/codebook collapse等已知问题，未给新证明/受测反例；22933 AugmentedVLMReview N：外符号系统分类及概括收益，无独立新验证；22934 IntentSurvey N：方法/数据/挑战归纳，无新机制或具体修正证据。三项只据实际增量不足，不因综述标签硬排，N后日期不求。
- 22918 SemanticConvergence、22921 LMC、22923 Translate、22930 PII、22938 Flowchart、22968 C3、22913 HybridSubject、22926 MultiRelation：完整AB有潜力但日期早提交跨日，分离到下节，不以“非LLM/领域小”消除；未读Methods，不算确定64家族。

仅标题即可确定的领域应用停点：22910旅游部署经验、22911电力营销答题、22919临床不良事件预测、22922股票情绪预测、22924同伴反馈情感、22929眼科工作流、22932金融情绪、22936财报分析、22939放射报告数据、22941肿瘤生存预测、22943临床chartreview、22944Opacity规范论述、23227阿尔茨海默biomarker分类、23247精神健康pragmatic任务、23486医疗临床benchmark、23541医学RAG应用、23661阿语hate分类/遮蔽应用、22892临床EEG语言康复、22898院前卒中、22902自主医生对比、22947教育情境benchmark、23607试验入组预测。不宣称这些题摘/Methods已审；标题无本项目新机制或具体纠错信号，不把它们逐项全附件关闭。

## 日期、撤回与有限恢复

22887 WhereShowDemos：唯一v1Jul30T17:59:46Z，适用2025schedule earliestJul31T00Z，sameDOI arxiv.content/findable registeredJul31T01:40:47Z，全界BJT Jul31，明确窗外，不是未知。SMART23095 current官方abs明确v2Aug5 withdrawn（internal approval required），不评分、不Books，R48实核；不能因为API摘要没变而漏掉撤回。

新的17 DOI原件navigation-related-dois.json为total17/1页无next，两补身份navigation-two-dois.json为total2/1页。全部所述关系client=`arxiv.content`、state=`findable`，Submitted唯一v1与current官方身份相符。已确认窗内四新P的Submitted/registered UTC：23319 Jul31T08:02:04/Aug1T01:35:20；23358 Jul31T09:08:59/Aug1T01:36:18；23404 Jul31T10:18:28/Aug1T01:37:25；23407 Jul31T10:27:48/Aug1T01:37:30。earliest Aug1T00Z，全界同BJT Aug1。RASL原同DOI在systems-training.json，Jul30T21:09:47/Aug1T01:30:03，同日界。没有把created/Updated/Submitted或ID月份叫公告。

八个新潜力跨日原字段（Submitted / registered UTC，均唯一v1）：22918 Jul21T07:09:32/Aug1T01:25:30（specific原件）；22921 Jul21T14:31:16/Aug1T01:25:34（specific）；22923 Jul21T19:37:15/Aug1T01:25:38；22930 Jul24T12:32:40/Aug1T01:25:48；22938 Jul25T07:36:13/Aug1T01:26:00；22968 Jul30T17:56:23/Aug1T01:26:44；22913 Jul19T15:32:46/Aug1T01:25:23；22926 Jul23T13:24:32/Aug1T01:25:42。适用schedule最早界早于Aug1，不截取目标日，Updated-v1不单独证明公开。没有撤回/纠错Comments信号。

有限恢复实际执行与停止：

- SemanticConvergence：精确title/ID+作者名及ACL2025SRW官方目标搜索，只有Submitted复述与后收录，原abs无作者项目链接；未得单日公告，不用会议名当July公开证明。
- LMC：官方abs完整history/AB；作者LeeHarris CV只列July2025，www作者主页SSL失败，裸域有限恢复亦执行；月份不够日界。未要求medical全数据/Methods来补日期。
- Translate：具名KDD PromptOptimization原接受页/PDF线索与Amazon官方publication页仅2025；OpenReview YmeyPXD9pU的API与forum均challenge403，原响应保early-translate-note.json，原Amazon页保early-translate-amazon.html，不用Aug4会议日期替首次。
- Flowchart：原作者workshop PDF可识别同core，OpenReview OSpqs2PdpG API与forum均challenge403（early-flowchart-note.json/early-flowchart-forum.html），无可核发布日期。媒体Aug1/Jul25不替官方公告，停止在必要日期，不开始全文审阅。
- PII：大学preprint记录Jul24与Submitted相同，当前project完整核心/下载规则可读但没有首次日期（early-pii-project.html）。作者repo untilAug1一条Dec11/2024精确commit063c629b61c04e13f6b81af792196e8d2f59ea89 README实读Llama2/3/Zephyr合成、utility及unlinkable宣称，但无完整19类/人类indistinguishability协议；不因早code存在排整论文首次，也不照cosine宣称批准privacy。raw early-pii-history.json/early-pii-dec2024.md保留。
- C3：作者project有限历史API一条July30T18:40:15Z Version0 commit4d78c229dfeb39010d4d56667b3f01df47d16dda；immutable index全文已读，双语/7轴/10模型/主要表格及例子已具备AB核心（early-c3-july-history.json/early-c3-july30.html）。commit不冒具体Pages部署时间；same sole R53已核只能保精确日期资格，有限恢复到此停止，不强授Aug1或窗前duplicate，不再等第三回执。
- HybridSubject：精确title/作者项目及Wiley出版方，正式acceptedAug9/onlineOct16只支持后来发表，UNT项目页无首次日，不能补本窗公告；没有具名作者早稿链接。MultiRelation精确title/作者搜索仅arxiv/后索引，原current无早稿链接。两者唯一v1与DOI已核，不用后来索引日期或早Submitted强排。

旧早提交六项TA-RAG22917/H-MEM22925/PRGB22927/CoT-SAE22928/ACC-RAG22931/Trustworthy22940及八后延2508.00041/.00046/.00935/.00943/.00945/.02711/.08275/.08276保留身份/原界/有限恢复见SOURCES。PRGB22927 July23 README同core但公开链未闭，按C3同标准保日期资格，旧窗前重复签名撤回；05660 ScienceRAG范围N不为它求日期。必要官方日公告或作者可核首次全文及同核心身份可重开受影响项；在此以前所有资格保留项均不评分、不进Books、不支持“零命中/无遗漏”。不因相同日期恢复困难把已核有效同日界64候选批量改未知。

## 当前层

本有界漏域所有实际标题/完整AB与停止理由已落盘。候选65为唯一家族，22未确认日期潜力另列；N样本由sole分层抽检，不声称其全量读87项。MRG必要已完、具体Books与日级完整报告的普通事项继续，不能把它们改外部hold；C3精确资格隔离已核，不扩全repo历史或月列表。
