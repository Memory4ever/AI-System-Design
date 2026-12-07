# Daily Research — 2026-08-01

**规范：** V3
**窗口：** 2026-07-31T09:00:00+08:00 ～ 2026-08-01T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:54:14+08:00
**补充窗口：** 2026-07-31 ～ 2026-07-31
**窗口说明：** 用户授权固定279份2026既有Daily只补遗漏，保留旧小时窗、原候选日期/评分/URL与有效证据；新增材料按前一北京时间完整自然日检查，不扩Live、Weekly或其他年份。
**冻结候选日期：** [补查前原报告](../_sources/daily-20260801/baseline-before-supplement-20261115.md)

## 1. 结论

原报告的零候选与“无公告批次”只适用于Jul31 09:00～Aug01 09:00旧小时窗，不代表新增Jul31自然日。Jul31的MiniMax H3及经组合限定于该自然日的arXiv v1均在补充窗口内，已重新有界检查；组合最早界不改名实际公告时刻，不用旧完成声明替代本次验收。

当前表 94 个家族（92 个独立评分、2 个旧家族重要修订不重复评分）。尾批独立复核纠正检索门、选择性校准和防御指标三项排除，并收窄 ReToken 的训练目标与 AISPA 的人审描述。三项补入均仅报告，不新增 Books；既有 Ch16、Ch17、Ch28、Ch78 整合和原候选归属不变。[初始补查原件](../_sources/daily-20260801/SUPPLEMENT_20261115.md)；[独核纠偏后的尾批](../_sources/daily-20260801/RESUME_20261121.md#独核纠偏与最后一段导航)。

LayerRAG-Bench、Explorative Modeling等精确同v1已在07-31旧表/§4处理，本次只去重，不搬移旧日期、不重评分或重写Books。562条宽API响应仅NAV，不是562候选或562项已关闭。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)及[RSS](https://openai.com/news/rss.xml)1387条中Jul30–Aug01邻接段，三具名Company/Europe/Scam核心已读且不准入结论通过 [R20](../_sources/daily-20260801/REVIEW_20261121.md#r20-来源尾与容易漏掉的口径)，Univé采用案例范围外；provenance Jul31音频/验证API重要修订深入完成，GPT-Live同家族去重 | 已检查 | 无；不以 RSS 首次日期遗漏修订 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)官方FilteringListing脚本导出真实[/listing/research/default/2](https://www.anthropic.com/listing/research/default/2)，24项逐条日期题名，Aug10/Jul28夹Jul31无条；page3 May27以下停止 | 已检查 | 无；旧无效query分页不作覆盖 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/publications/)第1页Jul28/Aug05夹窗无条；[Google Pubs](https://research.google/pubs/)真实目录仅year/venue、无日级date字段，2026年目录只NAV，目标日主线补检未得日列表 | 受阻 | Google Pubs当日公开身份片隔离，不以年目录签无命中/无遗漏；具名官方日期/日列表可重开 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)普通curl只shell；[Publications](https://ai.meta.com/research/publications/)实际内容不可用；Blog真实Next1–3读到2026后2025但含置顶/非全局时序 | 受阻 | Research/Publications历史片隔离；有限Blog页不替代该片，需目标历史listing或具名原文/日期重开 |
| SRC-QWEN | 旧站迁移；官方脚本与[公开v2入口](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)40项、旧page-config60项联合，extra.date Jul21/Aug03夹窗；已读完整返回停止，无Jul31目录事件 | 已检查 | 无；不取空壳/误参数空结果作依据 |
| SRC-DEEPSEEK | [官方更新记录](https://api-docs.deepseek.com/updates/#deepseek-v4-flash-update)中英文 07-31 段与 04-24 接口段定点核对：V4-Flash-0731 API 公测新增原生 Responses 格式及 Codex 适配，只影响 Flash API；同架构、同尺寸再后训练与厂商榜单未披露新方法 | 已检查 | 接口变更仅报告；当日逐字段兼容矩阵未披露，不从现行说明倒填 |
| SRC-MOONSHOT | 旧platform blog只到2025；[新Research](https://www.kimi.com/blog/)完整列表Jul16 K3/PerceptionBench后到Oct24，Jul31无目录事件 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | [Research目录](https://hunyuan.tencent.com/research)继承具名07-05 CUA平台Stop，仅隔离该目录片，不重试或绕行；不将旧Jul21/Aug11记作本次实际覆盖 | 受阻 | 受限会话/目录片，不扩大成全机构禁令 |
| SRC-ZAI | [Research全部时间排序](https://www.zhipuai.cn/zh/research)完整当前首段Jun16后Aug14，覆盖Jul31夹窗无条 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research blog](https://seed.bytedance.com/en/research)Jul31 Seedance2.5全文核心能力/方法说明；[论文目录](https://seed.bytedance.com/en/public_papers)第1页Jul23/Aug06夹窗 | 已检查 | 无；Seedance2.5 N已独核，不冒新机制已入选 |
| SRC-BAIDU-ERNIE | [旧blog迁移后的Research](https://ernie.baidu.com/research/)All列表May09后Nov05夹Jul31，无当日目录正文 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)Paper到Jun29；官方RSPress route/frontmatter与九个iframe正文恢复现有15Blog日期，Mar/Apr/May/Jun后Sep21/27、Jul31无条 | 已检查 | 无；month-only Apr不伪造日，研究样例blog1不计 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)Jul31 H3标准必要已读；旧Agent迁Code最早Sep19，robots/Agent8项sitemap/Code12项techblog及旧docs sitemap跳转都无历史映射，llms404 | 受阻 | 只隔离旧Agent Jul31历史片，当前迁站不证明不存在；目标历史listing/具名原文或迁移映射可重开 |
| SRC-ARXIV | 正确 Jul 月分类标题仅导航；有界 submitted Jul29 18:00～Jul30 18:00 主线 API 562 条仅导航；[模型训练、推理、视觉/World、Agent 评价四组主题](../_sources/daily-20260801/SUPPLEMENT_20261115.md#有界主题请求原件nov15-03365008后续补齐)均从 `start=0` 请求，四组实际返回与 total 相符，无待翻页。定点处理 500～561 的具名漏项，截止 18:00Z；补窗日期用官方公告规则与精确 DOI registered 约束 | 已检查 | published 非公告；具名不确定日期和中心争议见 §5 |

没有需追加扫描的注册表按需来源；具名早稿和接口对照仅用于对应候选核证。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax H3](https://www.minimax.io/blog/minimax-h3) | 2026-07-31 | 统一上下文与异质理解/生成负载拆分、重消费原上下文再生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开设计说明不足以形成特有的可验证长期recipe，非开源产物验证 |
| [DeepSeek V4-Flash-0731 API 公测](https://api-docs.deepseek.com/updates/#deepseek-v4-flash-update) | 2026-07-31 | Flash API 新增原生 Responses 格式和 Codex 适配，改变客户端接口选择；2 + 2 + 1 = 5 | 深入完成 | 仅报告：审阅限本次兼容性变化，不等全字段或工具/状态语义兼容 |
| [Beyond the Bidirectional Promise](https://arxiv.org/html/2607.27386v1) | 2026-07-31 | 特定DLM自然噪声/短梯度suffix的收益不一致，限制双向迭代天然更鲁棒判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型/协议特定反证不足以建立普遍架构定律 |
| [Skill Use or Skill Theater?](https://arxiv.org/html/2607.27484v1) | 2026-07-31 | 匹配no-skill/语义干预区分自述使用与answer-level依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：logic/math局部实例化通用自述不等因果原则，不新增通用执行替换 |
| [Prox](https://arxiv.org/html/2607.27591v1) | 2026-07-31 | 低精度proxy只选共享通道mask，选中通道用原weights精算以隔离数值误差；2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-FFN，[Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) SwiGLU段群，root R11实际POST通过 |
| [Advancing content provenance：Jul31修订](https://openai.com/index/advancing-content-provenance/) | 2026-07-31 | [May20既处理家族](../../05/20/README.md)的重要修订：扩至supported audio SynthID与验证API，保检测适用域；不重复评分 | 深入完成 | 仅报告：公开适用域变化，非未披露检测算法或普遍真实性证书；GPT-Live同更新同家族去重 |
| [PAUSE](https://arxiv.org/html/2607.27354v1) | 2026-07-31 | 持久状态、assistant/user双控制及多种目标/状态评价分开，暴露单一tool分的盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务/评价实例不等完整生产状态或权限验证协议 |
| [SkillMentor](https://arxiv.org/html/2607.27360v1) | 2026-07-31 | 冻结executor独训诊断/curation策略，以reference gap寻找skill更新点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个benchmark的训练策略验证，不立通用安全更新协议 |
| [GAMER](https://arxiv.org/html/2607.27415v1) | 2026-07-31 | 历史action graph正负TD值检索反馈到planner，分离重复记忆推理与复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：soft prompt引导的局部验证，不是硬动作过滤或风险证书 |
| [iCORE](https://arxiv.org/html/2607.27429v1) | 2026-07-31 | 交互/义务graph与可核证据map耦合，限定合法状态迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：validator adequacy与输入真实仍假设，不作一般语义正确保证 |
| [SkillSmith](https://arxiv.org/html/2607.27497v1) | 2026-07-31 | text与prefix-KV weights共同输入coprocessor生成组合prefix，比较组合条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同base有限组合证据不立任意adapter权重代数 |
| [B1ade](https://arxiv.org/html/2607.27506v1) | 2026-07-31 | 无显式citation reward的局部grounding行为及检索/预算敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：architecture/data混杂与base优势阻止泛化为RL归因涌现定律 |
| [Behavior-Aligned VLA](https://arxiv.org/html/2607.27549v1) | 2026-07-31 | 辅助trace/对象行为目标比较跨embodiment与action-free prior的条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限共享控制/视角实验及负例，不立通用embodiment invariance |
| [Training Skills Like Parameters](https://arxiv.org/html/2607.27557v1) | 2026-07-31 | corruption/reconstruction监督加read-trace路由更新外部skill，检验记忆约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可重复写回构造成立，训练历史比较非严格消融、不证明通用学习律 |
| [Compliance2LoRA](https://arxiv.org/html/2607.27594v1) | 2026-07-31 | policy subset经hypernetwork生成LoRA避免逐组合训练，并测试未见双mask；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限类别/模型条件不支持独立安全开关或任意policy语义泛化 |
| [HLE-MCQ psychometrics](https://arxiv.org/html/2607.27420v1) | 2026-07-31 | 检验domain subscore潜维与高能力测量盲区，中心单维/total充分性证据待解；2 + 1 + 2 = 5 | 争议 | 暂缓：单因子模型内部omega不等相对维数检验，不正面采用/不进Books |
| [Trajectory Graph Copilot](https://arxiv.org/html/2607.27443v1) | 2026-07-31 | 历史action/observation graph预测执行前错误并有限重试，检查诊断上下文条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限taxonomy/retry证据非实际graph充分性或硬安全保证 |
| [Automated Transcript Analysis](https://arxiv.org/html/2607.27518v1) | 2026-07-31 | 四类benchmark validity scanner经post-validation揭示可见/不可见错误与人核取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限辅助筛查结果，不授完整benchmark无漏洞认证 |
| [World Action Planner](https://arxiv.org/html/2607.27599v1) | 2026-07-31 | pose-image action conditioning与global反馈/local候选想象分工，比较policy泛化条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：纯sim、渲染控制先验与秒分钟级想象，不立通用真实机器人替代或安全保证 |
| [BridgeAlign](https://arxiv.org/html/2607.27366v1) | 2026-07-31 | rubric选高质来源后定向降质生成近边界pair，比较来源cue与token预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限HSS偏好构造，不将同judge rubric当普遍质量真值 |
| [Vector-form Adam under Heavy-Tailed Noise](https://arxiv.org/html/2607.27383v1) | 2026-07-31 | 有限p阶noise下vector-Adam/conversion收敛上界与已知radius输出控制差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件理论上界不立标准AdamW替换、必需clipping或普遍慢速下界 |
| [Probability Operators Benchmark](https://arxiv.org/html/2607.27405v1) | 2026-07-31 | validity/polarity分格与competence floor揭示均分掩盖的Yes/No偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语direct-answer局部测量，不推全部推理/规模定律 |
| [SWE-NFI](https://arxiv.org/pdf/2607.27409v1) | 2026-07-31 | 先行为保持测试gate再计规则NFI增量，区分功能正确与可维护性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限Python规则/测试的benchmark实例，不是生产语义质量证书 |
| [VAmoS Bench](https://arxiv.org/html/2607.27453v1) | 2026-07-31 | 完整voice/tool trace分辨声称完成、实际动作与披露/顺序，检查端到端containment；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单一合成银行卡欺诈领域的 100 个场景、单 judge，无终局 DB 查询或一般安全/模型排名保证 |
| [Latent States in Neural Networks](https://arxiv.org/html/2607.27482v1) | 2026-07-31 | 对齐weights的HMM分段在lag/label-shift控制后仍关联transfer差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：回顾性全时轴小MLP实验不立在线drift/retrain规则 |
| [FoMo-FD](https://arxiv.org/html/2607.27511v1) | 2026-07-31 | action-conditioned endpoint逆flow nonconformity接nominal rollout阈值，分开动力学警报与任务意图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线有限机器人检验，不授临床/在线干预或无条件安全保证 |
| [CoevolveSim](https://arxiv.org/html/2607.27512v1) | 2026-07-31 | 分离底模、role与network，比较个体belief更新及人口consensus的不同影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单family同步summary协议证据不立真实人类或所有multiagent规律 |
| [Good Rankers, Bad Objectives](https://arxiv.org/html/2607.27422v1) | 2026-07-31 | 同候选pool把contrastive兼容性ranking与可最大化value分开，boundedness不保证calibration；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件理论/局部return损失与他任务null并存，不否定全部对比表示 |
| [Corrigible Assistance in One Round](https://arxiv.org/html/2607.27508v1) | 2026-07-31 | WAFR 同家族重要修订：把可辨行动与零教学代价分开，收紧一步最优均衡的条件；不重复评分 | 深入完成 | 仅报告：条件理论，不作一般 POMDP 或真实 Agent 的纠正与安全保证 |
| [Recall Before You Rank](https://arxiv.org/html/2607.27692v1) | 2026-07-31 | 历史 query 的索引候选复用与当前 query 精排分开，联合相似度回退和定期刷新限定选择器代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部稀疏近似与质量取舍不构成端到端或质量保证 |
| [A Sparse Glimpse of the Whole](https://arxiv.org/html/2607.27735v1) | 2026-07-31 | 复用全 KV 校验的注意力统计更新稀疏草稿，并限制动态草稿长度的成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限实现条件，不是预测熵或固定阈值的普遍最优性 |
| [Memory Decoder at Scale](https://arxiv.org/html/2607.27919v1) | 2026-07-31 | 离线分片检索与稀疏监督流式装载使独立 memory decoder 扩至预训练尺度，验证有限参数分配边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参数效率不等算力、延迟或通用记忆扩展定律 |
| [FeatFix](https://arxiv.org/html/2607.27842v1) | 2026-07-31 | diffusion 缓存校验中转发已付费的完整 exact block 输出，同校验对照分离校正与调度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部同输入残差消除，并非端到端轨迹等价或部署保证 |
| [Kalman Meets Curriculum / KGPS](https://arxiv.org/html/2607.27610v1) | 2026-07-31 | 随 policy 漂移更新每题可解率估计，复用训练 rollout 作观测，以期望效用选题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部课程调度实验，不保证全池重访或普遍训练省时 |
| [Harness-G](https://arxiv.org/html/2607.27652v1) | 2026-07-31 | 固定语料图中以可枚举菜单暴露同状态替代，再按实际获取的证据和启用链分配步级 credit；2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭图与需已知答案的训练评分，不支持替代一般自由检索 |
| [LSPO](https://arxiv.org/html/2607.27787v1) | 2026-07-31 | 用临时有监督 LoRA 改变全错组的采样策略，再按实际行为概率更新基座；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需完整解题轨迹与额外重采样预算，不是无偏 on-policy 恢复 |
| [Looped Transformers with Source-Centered State Evolution](https://arxiv.org/html/2607.27656v1) | 2026-07-31 | 分别由输入确定锚点与初态，循环只更新二者的差；以序列级阈值显式保零，不推出收缩；2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER，[Ch17 固定点细化](../../../../books/part-02-model/17-transformer-layer.md#fixed-point-refinement-是-recurrence-的条件分支)，写后复核通过 |
| [Towards joint scaling laws with optimal batch size schedules](https://arxiv.org/html/2607.27731v1) | 2026-07-31 | 等逐步 η/B、总 token 和更新步仍可能改变验证损失；给定学习率形状下连续分配 batch 预算；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28 batch、tokens 与步数](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)，写后复核通过 |
| [When Does Explicit View Routing Work?](https://arxiv.org/html/2607.27530v1) | 2026-07-31 | 固定路由头换内容，再与最好的错误头比较，分开路由身份与实际证据消费；2 + 1 + 2 = 5 | 标准完成 | 仅报告：显式文本分段与依赖外部标签的评价个案，不证明自由文本路由或下游效果 |
| [HALO](https://arxiv.org/html/2607.27636v1) | 2026-07-31 | 完整混合响应可保留仍获支持且前置闭合的子集；保留、派发和实际结果分别判断；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-TOOL-CALLING，[Ch78 执行前修订与批次准入](../../../../books/part-07-agent/78-tool-calling.md#执行前修订与批次准入) |
| [VeriSkill](https://arxiv.org/html/2607.27733v1) | 2026-07-31 | 分开失败归因、同模式试改与冻结验证，并保留原程序可执行投影约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限验证环境给出局部对照，不改变技能级归因和回归的既有设计 |
| [Reasoning Consensus](https://arxiv.org/html/2607.27783v1) | 2026-07-31 | 聚合等义节点不摊平前置束，使「同束均须成立」与「多束择一」仍可追踪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件评分与部分对照，未分离保束的净贡献，也不改变派生图的证据权限 |
| [ReDiPPO](https://arxiv.org/html/2607.27631v1) | 2026-07-31 | 以同终局回报训练两个 critic，条件信息提供优势，差异提供权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 PPO 对照，不改变 critic 的证据权限 |
| [CSCR](https://arxiv.org/html/2607.27888v1) | 2026-07-31 | 固定同一轨迹用相反条件复评，区分敏感度与可靠的信用方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在有限数学训练内约束系数，不推翻所有自蒸馏 |
| [CoRA](https://arxiv.org/html/2607.27766v1) | 2026-07-31 | 输出在离线拟合任务检索空间，在线只读输入与索引；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留端侧建索引的条件取舍，不替代一般检索策略 |
| [Rehearse](https://arxiv.org/html/2607.27687v1) | 2026-07-31 | 分开 late-loop 判决覆盖率和选择性准确率，测试有结果记忆的预选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 AutoSOTA 设置，不作通用算力调度策略 |
| [Hidden APIs in Language Models](https://arxiv.org/html/2607.27617v1) | 2026-07-31 | 固定模型前缀后以预定后续行为来证伪共享接口，分开保真与描述成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选有限操作库的对照，不证明通用内部 API |
| [Witness Evidence Portfolios](https://arxiv.org/html/2607.27667v1) | 2026-07-31 | 同次白盒 prefill 增加与判断相关的视觉风险证据，并与 margin 配对检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭集排序不是输出修复或上线阈值授权 |
| [Calibrate Before Reason](https://arxiv.org/html/2607.27700v1) | 2026-07-31 | 压缩前筛选稳定锚点，再用未选 token 修正紧凑视觉表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 token 预算对照，不保证失去视觉细节可恢复 |
| [Baikal](https://arxiv.org/html/2607.27726v1) | 2026-07-31 | 把资料区供给、调查预算及最终证据合成解耦；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据湖对照，不推动单一策略默认 |
| [Cocktail-Talker](https://arxiv.org/html/2607.27756v1) | 2026-07-31 | 在固定轮次先决定发声、听或忽略，再检验没开口造成的误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有切点的合成对话，不等流式多人调度 |
| [Teacher-Union OPD](https://arxiv.org/html/2607.27770v1) | 2026-07-31 | 先改变后轮教师训练人口，再只在可靠教师中调节学生前缀监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一组联合训练和评价对照，不证明全解空间覆盖 |
| [Verifier-Guided Decoding](https://arxiv.org/html/2607.27823v1) | 2026-07-31 | 把对象风险判断绑定到局部回退，同时测正确内容被误删；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断和干预分责的有限例，不推出生产收益 |
| [Thinking Once Is Enough](https://arxiv.org/html/2607.27830v1) | 2026-07-31 | 区分视觉信息未取得和中间层没路由给下游；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部可编码证据，不替代所有图像重读 |
| [MSEval](https://arxiv.org/html/2607.27877v1) | 2026-07-31 | 按前置依赖记录功能失效，并分开独立尝试、反馈复跑和部署错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前项目组合、平台和测试器下的反侧，不立普遍拓扑排序 |
| [IFHierBench](https://arxiv.org/html/2607.27912v1) | 2026-07-31 | 分别计约束作用域和整份工件的联合满足；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留层次化 checker 诊断，不外推深度因果与模型通用智能 |
| [Margin Calibration](https://arxiv.org/html/2607.27836v1) | 2026-07-31 | 把当前不可提取与后续更新后的保持分开，检查遗忘与保留能力约束；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限防御评价；不是数据删除证明 |
| [CARE: Robust Model Experts](https://arxiv.org/html/2607.27897v1) | 2026-07-31 | 比较独立训练与协同表示后再合并的稳健/干净能力取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限视觉编码器训练和合并证据，不建立发布安全合同 |
| [Cross-Architecture Audit of Direction-Based Inference-Time Defences](https://arxiv.org/html/2607.27910v1) | 2026-07-31 | 用等幅随机对照区分方向性收益与普遍扰动，分开拒答和良性效用；2 + 2 + 2 = 6 | 深入完成 | 仅报告：架构限定防护审计；不支持统一策略 |
| [MLS-Neurons](https://arxiv.org/html/2607.27917v1) | 2026-07-31 | 检验有限参数跨语言/模态防护训练的迁移与过拒反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部防护对照，不将参数子集当作通用安全机制 |
| [ByDoRe](https://arxiv.org/html/2607.27928v1) | 2026-07-31 | 由实际训练消费反推概率配比，而非只拟合静态曲线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部训练数据调配对照，不改变一般采样规则 |
| [Meta-Task](https://arxiv.org/html/2607.27929v1) | 2026-07-31 | 实际执行通过后再判断轨迹是否值得训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单一 terminal benchmark 下的过滤对照 |
| [Reader Highlights](https://arxiv.org/html/2607.27739v1) | 2026-07-31 | 同文控制位置与长度后，纠正先前首段偏好及无效空检验的解释；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只深入纠错所及；社交高亮不是通用相关性真值 |
| [Tycho](https://arxiv.org/html/2607.28287v1) | 2026-07-31 | 在同一执行环境分别测试转移预测与预算内实际行动，展示两者不可互代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 ARC 的四策略比较，不外推普遍构建时机 |
| [Coherent Overlap](https://arxiv.org/html/2607.28308v1) | 2026-07-31 | 用前缀匹配和冻结路由对照区分专家几何重叠与后选专家功能；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) 的参数代理与任务干预分责 |
| [ObjectStream](https://arxiv.org/html/2607.28312v1) | 2026-07-31 | 在问题到来前分开预算内对象轨迹、近期画面与对象突变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视频 QA 的对象关联结果，不批准身份连续性 |
| [Token Tendencies](https://arxiv.org/html/2607.28341v1) | 2026-07-31 | 层内即时分数剪除之外保留跨层趋势证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留集合的改动，不推 KV 释放和实测吞吐 |
| [ShadowDancer](https://arxiv.org/html/2607.28362v1) | 2026-07-31 | 用外观重采样但保持同运动的配对限制 latent 学习到的因素；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限可控数据，不能泛化为真实世界动力学可分离 |
| [LedgerMind](https://arxiv.org/html/2607.28374v1) | 2026-07-31 | 将在用证据、claim 依赖合法性及对同一账本的修复分别校验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构验证不是外部证据鉴真 |
| [Specification Conflict](https://arxiv.org/html/2607.28384v1) | 2026-07-31 | 对称反事实将输出选择归因于相竞争的规格或呈现形式，避免把偏好当真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：控制任务上的测量，不定义权限顺序 |
| [TacWAM](https://arxiv.org/html/2607.28391v1) | 2026-07-31 | 当前触觉可供动作支路，未来触觉只作受隔离的预测监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限样机操控对照，不认领部署安全 |
| [GLM-RAG](https://arxiv.org/html/2607.28397v1) | 2026-07-31 | 同时测多跳迁移与图检索成本，单跳普通检索仍有工作区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限训练及域外对照，不给图检索通用门槛 |
| [QuantWAMs](https://arxiv.org/html/2607.28405v1) | 2026-07-31 | 以策略闭环访问的状态做模型块级量化校准，另测完整任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：等精度预算非等校准成本，不推实机控制周期 |
| [AgentRadio](https://arxiv.org/html/2607.28430v1) | 2026-07-31 | 将等待通知从工作阻塞变为后台接收，逐阶段对照与独立多样本比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段提示仍混杂，不把多智能体整体收益归给通知 |
| [Decentralized JEPA](https://arxiv.org/html/2607.28443v1) | 2026-07-31 | 把共享训练目标和部署时各自局部估计分离，在分层通信故障中复验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同步仿真图的有限反侧，不立安全或健壮性保证 |
| [Lightning OPD 2.0](https://arxiv.org/html/2607.28449v1) | 2026-07-31 | 跨折估计反复出现的教师差值，再用残差蒸馏学生真实采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：偏差代理不等知识/风格语义切分 |
| [SVR](https://arxiv.org/html/2607.28457v1) | 2026-07-31 | 让判决和置信度拥有停止建议，同时核错误早停及质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数学与逻辑设定，token 不替实测时延 |
| [CACHE-UK](https://arxiv.org/html/2607.28292v1) | 2026-07-31 | 连续编辑量化模型时，将当前编辑是否成功与后续保留能力分开，并由固定保留集反馈选择更新幅度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一个骨干下的量化编辑工作点，不给通用步长 |
| [LLMs struggle to simulate human belief updates](https://arxiv.org/html/2607.28347v1) | 2026-07-31 | 把已观测人类初态与代理自行生成的初态分开，分别验仿真结果及误差传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三议题人口的预置初态反例，不授模拟人类真值 |
| [When Derived Measurements Mislead](https://arxiv.org/html/2607.28421v1) | 2026-07-31 | 固定误用案例，置换而非撤掉可靠性证据以区分实际使用、模板提示与额外核验成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部接口验证，不采用临床结论或阈值 |
| [ESPP for Generative UI](https://arxiv.org/html/2607.28439v1) | 2026-07-31 | 把同一评委提示变化、证据约束和意见互动分开，检验多人模拟是否带来额外效益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：该 UI 评估的比较设计，不用代理面板代真实人口 |
| [VisualRouter](https://arxiv.org/html/2607.28463v1) | 2026-07-31 | 固定同一模型、帧数和 prompt，分别比较局部事件查找与全局覆盖需求；2 + 1 + 2 = 5 | 标准完成 | 仅报告：查询已知的视频任务，不推流式状态或成本 |
| [MANTA](https://arxiv.org/html/2607.28527v1) | 2026-07-31 | 把协作中发现的依赖反馈变成有权限范围的图路由变更，冻结任务验收另比固定拓扑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同拓扑和 token 费用共变，不推广任意自改图 |
| [ORCA-bench](https://arxiv.org/html/2607.28545v1) | 2026-07-31 | 在同一运行版本保留遥测、代码、初始线索与人工根因目标，评价诊断是否得到证据支撑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限可复原故障，不证明真实运维通用能力 |
| [Frontis-MA1 / OpenMLE](https://arxiv.org/html/2607.28568v1) | 2026-07-31 | 把同一组程序演进操作定义为后训练目标和运行时搜索提案，分别测模型与框架互换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限可执行机器学习工程环境，不认证递归自进化 |
| [PaiChecker](https://arxiv.org/html/2607.28587v1) | 2026-07-31 | 将 PR 合入的代码目标与问题当前真实要求分开，检查同一 oracle 是否其实验了别的问题；2 + 2 + 2 = 6 | 深入完成 | 仅报告：对数据身份及评价合同的具体纠错，不自动重写其它数据 |
| [Change2Task](https://arxiv.org/html/2607.28591v1) | 2026-07-31 | 从历史 PR 抽取目标与回归观察，再在维护中的版本上复建独立可执行前后状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选中项目及可构造任务，非历史行为完全等价 |
| [Beacon](https://arxiv.org/html/2607.28595v1) | 2026-07-31 | 在匹配工具可用性对照下分别测难题增益、易题退化和判断是否需要调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部多模态任务和提示协议，不授权通用工具策略 |
| [Chimera](https://arxiv.org/html/2607.28611v1) | 2026-07-31 | 按混合算子的功能 fan-in 与深度传参，再拟合激活规模、训练 token 及图像/视频配比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测视觉扩散架构和训练范围，不给整个模型族的缩放处方 |
| [AISPA](https://arxiv.org/html/2607.28617v1) | 2026-07-31 | 把系统级配置审计独立于基础模型测试，记录范围、注释一致性及无法裁决的说明；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只据可见配置做人审，不认证执行中的保护 |
| [ReToken](https://arxiv.org/html/2607.28627v1) | 2026-07-31 | 用独立可训练检索 token 读已预填的视觉状态，选择证据后才交生成器答题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视觉检索与跨任务迁移，不推出通用吞吐 |
| [A Structured Knowledge Infrastructure for Domain-Specific Data Asset Discovery](https://arxiv.org/html/2607.27748v1) | 2026-07-31 | 分开资产候选门和给 Agent 的字段/用法交付；不适用标注可改变最终检索结果而不只作为提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单库配对与维护成本，现有通用框架不改 |
| [Cybersecurity Detection Classification with Reasoning-enabled Language Models](https://arxiv.org/html/2607.28460v1) | 2026-07-31 | 固定标注事件切分，把策略变好与校准器训练分开比较；未训置信度不能代替防御性选择验证；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只深化安全评估反证；不授自动决策或攻击真值 |
| [2607.28319：歧义下的防御指标反侧](https://arxiv.org/html/2607.28319v1) | 2026-07-31 | 绝对敏感度与变化方向不是同一证据；同一模型的两种题面可出现相反方向，发布验证必须分层；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只深化防御验收反证，不采定位真值或操作方法 |

## 4. 证据与知识整合

下句为冻结原档的旧小时窗说明，不适用于此后的补充自然日。

无候选。MiniMax H3 只用于确认窗口边界，没有进入候选、评分或 Books 判断。

以上完整旧§4原块逐字保留，**只代表旧小时窗，不代表补充自然日**。当前新增候选及完整必要证据、对照、关键反证与日期原字段见[本日原始记录](../_sources/daily-20260801/SUPPLEMENT_20261115.md#首批必要证据与日期作者实际完成独立证据books待root复核)，不以旧零候选冻结当前表。

### [MiniMax H3](https://www.minimax.io/blog/minimax-h3)

采用Jul31官方Design Philosophy/Technical Choices。COR描述context-target与AV关系；理解/生成负载异质后拆分执行；高分辨率用base model重新消费原上下文而非只独立超分。公开说明未提供可重建codec/调度/regen目标与可比运行协议，4x/近30%仅厂商局部说法。权重与技术报告仍是未来承诺，不能当日已公开。标准必要完成，root已独核Only；不因有限披露降分或撤准入。

### [DeepSeek V4-Flash-0731 API 公测](https://api-docs.deepseek.com/updates/#deepseek-v4-flash-update)

比较 [4 月 24 日](https://api-docs.deepseek.com/updates/#deepseek-v4)旧接口说明和 [7 月 31 日中文公告](https://api-docs.deepseek.com/zh-cn/updates/#deepseek-v4-flash-update)：Chat Completions/Anthropic 之外，该次 Flash API 公测新增原生 Responses 格式和 Codex 适配，仅 Flash API 改动，Pro API、App、Web 不变。受影响的发布兼容性范围深入核至旧/新接口和型号边界；无逐字段历史兼容矩阵、无当时实际调用验证，不从现行文档倒推。本次仅报告接口历史，不把同架构同尺寸后训练的厂商排行纳入工程结论。

### [Beyond the Bidirectional Promise](https://arxiv.org/html/2607.27386v1)

§3–6/表1–4：LLaDA/Llama3与Dream/Qwen两组7–8B、3任务32噪声条件通常n200×3seed，参数相近不使训练数据/weights/推理预算相同。LLaDA的相对RDI优势不能复制到Dream，须同时读绝对准确率。短suffix4–8/50步D-GCG失败不签普遍安全；best-layer可读corruption仅相关证据，不证明全部decoder因果。final-sequence双向confidence与AR causal chosen-token basis不同；个别ECE和pre-generation patch格有反例，采用“无一致优势/改善”，不写任何格都失败。必要证据及Only已由root独核；只保模型/协议特定反证，不写普遍架构定律。

### [Skill Use or Skill Theater?](https://arxiv.org/html/2607.27484v1)

Problem Formulation Eq1–8/Framework/Experiments：先commit答案再问归因，matched no-skill及meaning/name/content等干预分别测答案变化、正确性变化与声称使用。r=0仅代表normalized answer不变，不能证明latent无影响。12模型×300 logic、6模型×283 math与有效parse分母限制外推，不以可见引用作因果证书，也不宣部署中所有技能均须无限审计。标准必要与Only已独核：它在有限logic/math人口实例化自述不等因果的一般原则，不提出通用新执行机制，不为本实例强造NC或Books段。

### [Prox](https://arxiv.org/html/2607.27591v1)

§3–5/表1–3：input稀疏+row-wise INT4 proxy只经静态校准阈值选intermediate mask，Stage2用原weights精算选中up/gate/down；丢弃通道仍近似，不等dense无损。A3直接复用proxy数值在70%工作点明显退步，支持决策/数值路径隔离。cost-model effective sparsity含proxy成本；A6000单batch steady decode 1.51–1.99x不等完整请求SLO，约12%额外proxy驻留、大batch不支持、lowbit联合kernel仍future。70% Qwen3-8B任务均分低于dense，不能只报同比TEAL收益。

实际差额已融入MODEL-FFN/Ch16的原L1保量段与原生SwiGLU选择段之间，补“便宜proxy只决定支持集、选中值另精算”及两阶段预算/失败条件，物理kernel继续由Ch49拥有。root R10逐字PRE、作者真实SAVE Nov15 03:00:53+08/完整新增及两肩自读、root R11磁盘实际POST已通过，窄位释放；未核代码或复现，不行政重存Books。

### [Advancing content provenance：Jul31修订](https://openai.com/index/advancing-content-provenance/)

采用明确标注Jul31的更新段和Detection限制，旧May19家族由May20 Daily处理，**不重复评分**。新增公开适用域是supported audio的SynthID与verification API；metadata/watermark未检出不能证明内容非OpenAI或非AI，验证信号也不证明被描述事件真实。GPT-Live对同更新的说明不另计家族。不把Oct05文本更新或当前API schema回填当日，也不推断未披露检测算法/一般鲁棒性。受影响域深入完成、Only独核通过，本次只保发布/适用域事实，不重写长期检测机制。

### 后续标准项：必要证据与处置

以下均为精确v1，完整方法、评价条件、成本及关键反证在[逐篇实际必要记录](../_sources/daily-20260801/SUPPLEMENT_20261115.md#后续标准必要与拟处置作者实际完成root差额待核)，日期组合已独核；未核代码或复现。仅报告是按当前有限证据作出的判断，不以Books已覆盖为由撤准入。

### [PAUSE](https://arxiv.org/html/2607.27354v1)

§3/4/5.2/5.4/7将持久状态、assistant/user权限与三种目标验证分开，180条oracle可行任务非用户随机人口。TC是目标满足比例，trajectory overlap为tool+args multiset、不保顺序；openended无全state证书，human agreement只subset。双控制/多regime是有限评价增量，不据此建立完整生产权限与状态验证协议；标准完成、拟Only，root必要域已预核。

### [SkillMentor](https://arxiv.org/html/2607.27360v1)

§3–4/A1冻结executor weights，Mentor训练task discovery/curation，context和repo仍变；GRPO200step/G8/4A100及strong-reference生成/score全部付费。相同repo接口的prompted-vs-RL与模块消融支持局部策略收益，同task Δ>.5 accept并非heldout或全库安全。非“无教师”，不立零成本或通用skill更新安全规律；标准完成、拟Only，root必要域已预核。

### [GAMER](https://arxiv.org/html/2607.27415v1)

§3–5以action graph正负TD值提供suggest/avoid软提示，节点不等完整state、Q−不等calibrated risk。FOSD依真实value与单向概率质量搬移，实际prompt未证满足。四模型/四环境每task N64rollout含32warmup、每episode10step，best-of-N oracle非部署选择器；token仍高vanilla/SFS/AWM，历史库/TD代价不可省。标准完成、拟Only：不把局部memory反馈升为硬过滤或普遍样本保证，root必要域已预核。

### [iCORE](https://arxiv.org/html/2607.27429v1)

§2–6的interaction/obligation graph和证据map检查合法迁移；finite derivation可核不证明输入事实真实，语义正确仍依validator adequacy。matched-quality非降是guard而非独立性能定理，assignment稳定性依归一/标量化；540controlled+108小模型有限选择实验不等开放自主系统。标准完成、拟Only：保形式条件而不授一般事实验证、安全或生产执行保证。

### [SkillSmith](https://arxiv.org/html/2607.27497v1)

§3–6把source prefix-KV与描述交给coprocessor生成新prefix，inverse-RoPE/MLP接口只在指定冻结base成立；source训练网格与教师pair生成均付费。CSNI/SNI/MMLUProX有限heldout组合、Elo来自NLL非生成准确率；ICL仍竞争、部分继续训练比较无实质差。标准完成、拟Only：有条件的组合机制验证不建立通用adapter互操作或权重代数。

### [B1ade](https://arxiv.org/html/2607.27506v1)

§3–5的ModelStock为既有算法，Llama3.2-1B GRPO无需SFT但需三epoch/723Mtokens与teacher/evaluator。旧新版本同时改base与训练，综合分.654仍低base Llama .684，correctness退而faithfulness升；训练已有citation，检测到引用不等claim级真实归因，K10比K5明显退。标准完成、拟Only：保局部条件，不称RL独立造成引用涌现。

### [Behavior-Aligned VLA](https://arxiv.org/html/2607.27549v1)

§III–V以bbox/动作描述/2D trace辅助MiniVLA，训练可服务action-only推理，不等零训练费。四sim任务共享controller/actionspace/camera、target50demos、best-of-three checkpoints；trace/合并在换gripper条件可退，action-free prior仍需target动作微调。真实两个task的+28%是taskprogress非全成功率。标准完成、拟Only：有限transfer证据不立一般embodiment invariance或数据替代配方。

### [Training Skills Like Parameters](https://arxiv.org/html/2607.27557v1)

v1§3–4确有从人稿corrupt-outline再重建、据loss/read trace写回卡片及串行microstep的训练构造，非仅一次reflection改名；“semantic diffusion/梯度”为类比、read trace非因果credit。六heldout小说385episode有无memory改善7/9指标，但VO退步；三代memory同时变语料和机制，作者明确非严格消融，不能证明优于普通reflect-edit的独立机制。外部仅一title五episode、检索失败仍不执行。标准完成、拟Only：保局部外部skill学习构造，不立通用学习律。

### [Compliance2LoRA](https://arxiv.org/html/2607.27594v1)

v1§2–4以masked policy embeddings聚合生成各层共享LoRA，冻结base/encoder但需SFT+DPO。Star41K/DAN与1.5B/7B下全policy安全率支持局部替代，双mask只三类别；显式reasoning减少不等回答独立安全开关，off-target变化与base拒答仍在。577vs2081token不含完整hypernetwork/切换latency，2^n基于每subset独训假设；GPT5/GPT4o标签亦有口径差。标准完成、拟Only：不授任意policy组合、权限或生产安全保证。

### [HLE-MCQ psychometrics](https://arxiv.org/html/2607.27420v1)

v1§2–3由37模型/513 MCQ筛29覆盖模型、删除85全错题后校准428题，missing当错，TIF条件于选择人口。omega_h=.998由已经假定单维的2PL loading得出，不能作为相对多维检验；PCA label R²低、residual近同和domain-total高相关也不排弱/未沿label对齐多维。保5分中心争议暂缓，不将“total充分/99.8%一般因子”正面采用，也不宣已证明多维；需可识别且能区分维数的独立检验才能重开，不以局部TIF Only绕过中心未决。当前Oct02 v2只作更新信号，不回填新simulation结果。

### [Trajectory Graph Copilot](https://arxiv.org/html/2607.27443v1)

v1§3–5/C.4–C.7的action-centric graph与GCN step诊断再提示重试，在有限error taxonomy/label与train-test variants下成立；action离散可能丢数字语义。三attempt各baseline匹配但confidence .6门槛仅可用于有score者；TravelPlanner发出plan不等约束全满足。graph充分统计是理论前提不是实现证明，retry也非硬安全检查。标准完成、拟Only：保有限诊断/再生成取舍，不签普遍风险/样本保证。

### [Automated Transcript Analysis](https://arxiv.org/html/2607.27518v1)

v1§3/4.1/5.1在5770dev/742postvalidatedtest与固定scaffold上评四scanner；test分层后指标已reweight，但人类可见scanner结果、非盲gold。F1可从GPT5.4 guessing .74到Sonnet4.6tool failure .14，组合有召回/精确取舍；tau2多轮失泛化和trace不可见环境/评分函数漏洞仍在。标准完成、拟Only：它支持筛可疑trace再人工核，不认证全部benchmark或无漏洞。

### [World Action Planner](https://arxiv.org/html/2607.27599v1)

v1§3–6/D.2.4/E以已知动力学/渲染pose-image条件world model，VLM global修正与local候选排序、必要时想象policy继续，保留controller/camera先验。四sim suite与12task×50trial下组件累计消融支持局部设计；zero-shot仍有50exploration轨迹、BoN用GT奖励作upper-bound，非全预算公平部署对照。理论依已知reward/共享dynamics或linear feature/κ>0，不等现实VLM可靠。A100batch1/20denoise约17s、global含VLM约30s、local2–3min，只在关键点调用；真实机器人与cache/AR加速仍未来。标准完成、拟Only：不立通用真实部署替代或安全保证。

### [BridgeAlign](https://arxiv.org/html/2607.27366v1)

v1§3–5/G/J以rubric选高质来源再定向降质成近边界pair，DPO本身既有。210k样本不等token预算：G补邻近442/663M token checkpoint后HP仍占优、KB几乎不变；120prompt×3人盲评提供局部独立支持，400+rubric校准非所有pair真值，13-gram不排paraphrase泄漏。标准完成、拟Only：保有限pair构造与预算控制，不将领域rubric或无tradeoff推广为普遍规律。

### [Vector-form Adam under Heavy-Tailed Noise](https://arxiv.org/html/2607.27383v1)

v1§3–7/Algorithm1–2/Theorem6.4/Corollary6.5需G-Lipschitz、无偏finite-p moment及β关系，vector-form不是常用coordinatewiseAdamW，转换还用随机步/历史分布输出。plain p>4/3、已知D限increment p>1的期望(ρ,ε)-stationarity上界不同；suboptimal upper bound不证明必然慢，是否无D也可最优仍open。[PMLR v337 出版页](https://proceedings.mlr.press/v337/pang26a.html)的文章发布日期为 08-06，08-17～21 是会议日，二者都不能作为 07-31 的首发依据；OpenReview具名链接受check/API403，不以未知note时间否定已核arXiv包络。标准完成、拟Only：不由条件界更改普通训练recipe或强造普遍clipping必要性。

### [Probability Operators Benchmark](https://arxiv.org/html/2607.27405v1)

v1§3/4/相关§5/6用四validity/polarity格与floor测Yes/No偏差，29模型英语temp0每prompt一次，thinking尽量关但Qwen4B输出有约束。9/29 floor>.5是该protocol，去争议valid模板/保守core分别9/10，不能称普遍逻辑能力上限；uncertain算错、首token/无humanbaseline限制内因。标准完成、拟Only：保均分盲区局部证据，不推广所有CoT/语言/规模结论。

### [SWE-NFI](https://arxiv.org/pdf/2607.27409v1)

官方v1 PDF pp3–9正常恢复。188任务只选human规则提升的mergedPR，92静态规则非所有质量；八config×五run先valid/功能测试gate，NFI只在合格人口计算，不能与全run成功混同。部分aspect可优于human而logic-pattern均低，模型/脚手架/成本meter混杂保留。标准完成、拟Only：这是行为保持+规则增量评价实例，不是有限unit tests证明全语义/生产质量。

### [VAmoS Bench](https://arxiv.org/html/2607.27453v1)

v1§3–6在单一合成银行卡欺诈领域构造 100 个场景，11stack×3run、3300audio call，57无grade算miss；单LLMjudge从speech/tool/returnedrows判合取、无人类gold，且无终局DB query，不称durable state证明。组件/ASR id/turncontrol并非全同，SE非95%CI、近分不证equivalence，host启动失败属于端到端非纯orchestration效应。标准完成、拟Only：保说/做/顺序/披露的评价差额，不泛化金融建议、安全认证或语音agent排名。

### [Latent States in Neural Networks](https://arxiv.org/html/2607.27482v1)

v1§3/相关§4–5为35/56不重叠窗各10seed小MLP、冻结features、全时轴PCA/HMM，descriptive而非在线drift预测。仅约11%weight方差、left-right不允许旧regime复现，equal-size分段已解释多数gap；lag/JSD后Fakeddit较强、Yelp弱，后者combined系数微负但特定permutation null更负，不能写所有控制正系数或因果。标准完成、拟Only：有限transfer关联不形成跨架构retrain规则。

### [FoMo-FD](https://arxiv.org/html/2607.27511v1)

v1§II–VI以已完成8步窗口逆flow endpoint到base取norm、19成功rollout的episode-max阈值标定；非精确likelihood或无条件/双view联合安全。四robot task/320failure/80successful离线检验，wrist96.6%FDR/1.3%FAR受人口与camera约束；RTX5090测13.98Hz只计算可行，未在线干预、非任务意图/程序正确性监视。标准完成、拟Only：保有限nominal-dynamics报警构造，不作临床或部署安全结论。

### [CoevolveSim](https://arxiv.org/html/2607.27512v1)

v1§3–5/limits为15个8B Llama系、48agent/20statement/10round，同步Markov summary；三option输出概率不是内在belief，consensus不是正确率。role仍改变个体更新，底模异质更改人口共识；未隔ft data/optimization，outgoing influence非因果介入。MCC与人口fidelity可分离，不把复杂surrogate局部结果泛化。标准完成、拟Only：保角色不等底模多样性的受控反证，不推临床、人类社会或全multiagent定律。

### [Good Rankers, Bad Objectives](https://arxiv.org/html/2607.27422v1)

v1§3–8以同query/cached候选pool分开兼容性retrieval与动作价值；raw norm drift非唯一失效，bounded cosine可有未饱和高分falsepositive。理论是off-support存在构造/最高badset假设，不是训练必然结论。TD监督更强、γ^d与目标重用有限，matched2×2/sharedtwohead提供归因支持；toy/PointMaze有realized损失，Ant/Humanoid是足功效null、AntSoccer缺可信signal，不隐去。标准完成、拟Only：保接口条件反证，不否定所有contrastive representation或support-regularized policy，也不指定TD唯一方案。

### [Corrigible Assistance in One Round](https://arxiv.org/html/2607.27508v1)

原审阅边界（原评分 2 + 2 + 2 = 6 作为历史记录，不计入本次修订评分）：shared reward、已知 prior/dynamics 及 oracle Q/V 下，IOC 重叠最优动作有歧义，有限理性极限受 leverage 约束；枚举需预先 oracle 值，玩具实验不支持现实 Agent 的可纠正性保证。

日期与修订补证：[WAFR 官方早稿](https://algorithmic-robotics.org/papers/WAFR_2026_Final_70.pdf)的同一 PDF blob 已见于 5 月 30 日（北京时间）[会方仓库记录](https://api.github.com/repos/wafr2026/wafr2026.github.io/commits/6ee486edf8bbc153e8e46f0c3fe32b22ea237397)，不硬定全球首次时刻；保留 7 月 31 日 arXiv v1 公告日期与原链接。WAFR pp.12–13 的 Def.4/Thm.1 以每个目标存在可区分动作陈述可辨条件，证明却使用能达到最优价值的动作；[新稿 §5.4 Def.3–4/Thm.5.1](https://arxiv.org/html/2607.27508v1#S5.SS4)将「可辨」与「给定最优后续反应仍达到 oracle value」分开，以零教学代价限制最优均衡结论。§5.3 有限理性讨论早稿已有，不算新贡献。仅深入实际受影响的定理与版本边界，不变成通用设计，也不新增 Books。[独立复核 R23](../_sources/daily-20260801/REVIEW_20261121.md#r23-既有行的日期语义与必要边界)。

### [Recall Before You Rank](https://arxiv.org/html/2607.27692v1)

v1 的 Methodology 和表 1、3、5：相似 query 的历史候选只用于缩小选择范围，当前 QK/注意力权重重算；低相似回退并定期刷新，但依然持有全 KV。匹配解码计时的收益小于单测 attention，且不含 prefill；默认阈值下 PPL 上升不大，但 NIAH 检索大幅落后于 Exact Top-K。仅报告，保选择器成本、回退和质量取舍，实验条件与数字见[必要证据](../_sources/daily-20260801/RESUME_20261121.md#recall-before-you-rank-similarity-guided-top-k-reuse-for-efficient-long-context-attention)。

### [A Sparse Glimpse of the Whole](https://arxiv.org/html/2607.27735v1)

v1 的 Methodology 与表 1、3：同权重草稿只访问稀疏索引，全 KV 校验得到的按头统计供下一轮召回，输出等价仍依赖正确的接受/修正。熵模型按估计的前缀接受和成本选择长度，在主测胜过同法所有受测固定长度，但不证明校准或普遍最优；非融合校验会物化统计，索引更新付费，未改变 prefill。仅报告该局部取舍，[必要证据](../_sources/daily-20260801/RESUME_20261121.md#a-sparse-glimpse-of-the-whole-train-free-self-speculative-decoding)保实验条件及口径。

### [Memory Decoder at Scale](https://arxiv.org/html/2607.27919v1)

v1 §2–5、§6.5–6.6 与 §9：不把前作的概率插值算新，增量是离线分片 ANN 检索和稀疏分布装载支撑预训练尺度。Pythia-410M + 6.9B memory 在 17 项均分上与 12B Pythia 接近（37.34 对 37.24），总参数少约 39%，非相同 FLOPs 和含索引的总成本。跨词表需换映射后再训，推理仍跑两个 decoder；保有限 CPT 对照和训练内容可提取性反侧。仅报告，不立架构通则。

### [FeatFix](https://arxiv.org/html/2607.27842v1)

v1 Method 与 Table 2 的 FLUX.1-dev 同位点校验实验：转发的是相同输入下已经计算的 exact whole-block 输出，与原始未经近似轨迹不等价。校验位置相同，观测延迟相近而 LPIPS 和 ImageReward 改善；相对原始 50 步 Vanilla 的加速不能归给仅切换转发。位点在开发期冻结，原先不做 exact 校验的系统不免费；GPU/精度等未披露，不推生产表现，仅报告。[必要证据](../_sources/daily-20260801/RESUME_20261121.md#featfix-reuse-what-you-verify-through-local-exact-feature-correction-for-faster-cached-diffusion-inference)保实验对照及未披露条件。

### [Kalman Meets Curriculum / KGPS](https://arxiv.org/html/2607.27610v1)

v1 §3、§4：对每题以随机游走更新可解率的方差，仅入选题复用训练 rollout 校正估计；以中等成功率的期望效用排名。效用峰处方差增大会降低而非提高期望分，不能把方差增长当保重访；论文公式和实验表对参数漂移范数的记法也不一致。相对加抽样筛选的基线减少 rollout，但同 rollout 预算的另一方法更快；预热、验证与全池排序成本不能忽略。仅报告局部证据，[标准证据与预算](../_sources/daily-20260801/RESUME_TRAINING_20261121.md)及[独立复核 R24](../_sources/daily-20260801/REVIEW_20261121.md#r24-本轮追加的准入复查与训练差额)。

### [Harness-G](https://arxiv.org/html/2607.27652v1)

v1 Method/RQ2 与附录 G：字符串不同可指向相同证据；把候选展示为有限动作，环境可只读预览同状态的替代，再以已知答案评分及证据启用链分配 credit。匹配对照固定语料图、可达目标转移、奖励和训练预算，跨栈 Graph-R1 榜单不能替代该对照。有限封闭图可能漏正确桥接，评分器与建图仍付费；只给受限训练接口证据。[本轮必要证据](../_sources/daily-20260801/RESUME_20261121.md#harness-g-a-graph-structured-harness-for-search-agents)。

### [LSPO](https://arxiv.org/html/2607.27787v1)

v1 §3–5：全错组无组内优势信号，先临时训练 LoRA 再采样，经校验的成功轨迹部分换入原组；基座接 RL，adapter 接 SFT，最终只交付基座。剪裁后的逐 token 比率和成功行过滤不保证无偏。五种子同更新步但每格各取峰值，额外 SFT/rollout 和完整解题轨迹使其并非同预算、只凭答案的 DAPO 对照。仅报告这一受限训练策略。[本轮必要证据](../_sources/daily-20260801/RESUME_20261121.md#lora-scaffolded-policy-optimization-lspo-a-sampling-time-low-rank-scaffold-for-recovering-reinforcement-learning-gradient-on-zero-reward-cliff-prompts)。

### [Looped Transformers with Source-Centered State Evolution](https://arxiv.org/html/2607.27656v1)

v1 Eq.2–5、主表 1–3、附表 18/20：输入一次生成锚点与初态，序列的偏差矩阵平方和没过阈值便不更新，指定参考点不动；错把锚点定为初态会锁死循环，区外不保证趋近。已有无偏置共享块也能保零，不把收益全归给 mask。WikiText-103 超受训深度仍可能退步，受控 C4 浅配置下调优的加法注入有反例。仅深入并整合这一构造、退化与计算边界，见 [MODEL-TRANSFORMER-LAYER / Ch17](../../../../books/part-02-model/17-transformer-layer.md#fixed-point-refinement-是-recurrence-的条件分支)；不推广收敛、早停或净收益。[独立写后复核 R25](../_sources/daily-20260801/REVIEW_20261121.md#r25-两处书稿改动的写后验收)。

### [Towards joint scaling laws with optimal batch size schedules](https://arxiv.org/html/2607.27731v1)

v1 §2–4、Theorem 3、附录 C.3/C.5：匹配 η/B、token 和步数仍不足以保证末步验证损失一致。条件推导固定步数、学习率形状与连续线性 batch 预算，以凸 SGD 的梯度二阶矩界（含随 1/B 衰减项）分配 batch；线性衰减至零可回到固定 batch。它是日程候选而非非凸最优性；全 BF16 的所测收益可消失，算量拟合不是墙钟。只将这一反例和条件设计整合到 [TRAIN-PRETRAINING / Ch28](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)，部署仍需按合法的整数累积和通信预算验证。[独立写后复核 R25](../_sources/daily-20260801/REVIEW_20261121.md#r25-两处书稿改动的写后验收)。

### [When Does Explicit View Routing Work?](https://arxiv.org/html/2607.27530v1)

v1 §3.2–3.5、§4.1–4.6 和附录 B：固定投影头时更换文本，同一文本再对照最好的错误头。两项比较分别检验内容是否有用、指定头是否有该语义视图的特异性。BBBP 和 BACE 各以 480/60/60 划分，每个种子的 60 条测试文本向训练图检索；外部相关性定义不使用文本编码器相似度，但和训练目标共享标签或描述量。BACE 拓扑仅通过内容差检验，未胜过错误头。不是自由文本路由、无标签预测或线上净收益；Ch23 已区分投影形状和消费者实际使用。[必要证据](../_sources/daily-20260801/RESUME_20261121.md#定点补读显式视图路由)。

### [HALO](https://arxiv.org/html/2607.27636v1)

v1 Eq. 5/8、Appendix B Theorems 1–5、匹配重放 Table 3：完整异构响应中先保留有支持且前置闭合的组件，真正派发仍须用当前状态、证据复验相关依赖、阶段、身份和许可。只检查准入会漏派发前变陈旧的状态；逐项孤立过滤会放过失去前置的组件。对照中的 AgentSpec-Scoped 可表达同一准入判定，不能写成 HALO 的规则天生更强。结论只到受控适配器调用，不证明实际效果、事务原子性或 exactly-once。深入与整合仅限 Ch78 先前没有交代清楚的局部保留与派发分责；不扩到平台实现或复现。[必要证据与章内对照](../_sources/daily-20260801/RESUME_RUNTIME_20261121.md)。

### [VeriSkill](https://arxiv.org/html/2607.27733v1)

v1 §3–6、Tables 1–2：同一已筛选失败模式内，迁移子集不构成本轮经验初稿，但参与试改反馈，不是未见错误家族；另用冻结验证集决定是否保留，再看独立 benchmark。PASS 同时要求目标验证通过和论文约定的可执行投影保持，不是任意语义等价。消融仅在 Dafny 的一个模型与工具组合上；人工参考、重试和验证器均有代价。Ch77 的技能级缺陷归因和 Ch81 的规格保持已承载对应原则，不把这一实例写成通用自动修复。[必要证据](../_sources/daily-20260801/RESUME_RUNTIME_20261121.md#veriskill-a-self-evolution-framework-for-program-verification-skills)。

### [Reasoning Consensus](https://arxiv.org/html/2607.27783v1)

v1 §3–5、§8：结构抽取后合并等义节点，保留原来的多前置理由束及不同备选；图中归并的支持不是模型真实因果或独立证据。异质组对照匹配 20 次采样，不匹配抽图、合并或评价成本；无效抽取可被丢弃，20 不是每题有效图数量。MuSR-MM 的局部差额不能盖过 FOLIO 持平和同源 Qwen 32B 的反例，也未隔离保束本身的收益。解释 judge 与部分组件同属 Qwen 系列，有限真人偏好不证明推理可信度。Ch82 既有原始证据与派生图的分责仍成立。[必要证据](../_sources/daily-20260801/RESUME_EVAL_20261121.md#reasoning-consensus-structural-ensembling-of-llm-reasoning-via-weighted-dag-aggregation)。

### [ReDiPPO](https://arxiv.org/html/2607.27631v1)

v1 §3.2–3.5/§4：同终局回报，特权 critic 提供优势，另一个只供差异比较。先乘正权再减去 mask 内均值，不保证最终符号。三骨干平均差额不覆盖 DAPO 的个别反例；两 critic 与更复杂估值另算。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [CSCR](https://arxiv.org/html/2607.27888v1)

v1 §2、§3.2、§4.3：受影响坐标可同向，而不是相反提示就给相反学习方向。正权平均为一不保原梯度；轻加权也有改善，过强减权可崩溃。等更新步不等总 token 或两次重评分的成本。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [CoRA](https://arxiv.org/html/2607.27766v1)

v1 §2.4、§3.3、§4.1、§5.4：两遍扫描避免物化完整拟合矩阵，但索引随样例数增长；代数等价不保检索价值。单 CPU 下流式峰值更低而总前置时间更长，小型设备可行性不等同同硬件下优于训练式检索。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Rehearse](https://arxiv.org/html/2607.27687v1)

v1 §4–6：296 个同基线主对照，70 个两项皆改善的辅助对照允许小幅基线变动。双方都给决断的深轮子集仍有改善，不能只归弃权。训练次数相同不等总费用，题材与模型未完全交叉。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Hidden APIs in Language Models](https://arxiv.org/html/2607.27617v1)

v1 §3–5/Tables 1–3：同前缀的分支不跨训练和测试；同族/跨族/随机配对断开单纯可读、可移植与泛化证据。J-space 特定层移植结果近似等效，合成组织有伪阳性。后续署名纠错不回填初版技术结论。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Witness Evidence Portfolios](https://arxiv.org/html/2607.27667v1)

v1 §3/RQ1–3：持出图像不参与嵌套选择，按图像聚类而非拆问题。12 格点估计均增，非全部区间排除零；高容量对照域内仍更强，需白盒、标签与额外提取，不宣称免费。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Calibrate Before Reason](https://arxiv.org/html/2607.27700v1)

v1 §3–4/Table 3–4：匹配保留 token 数并分别启用两模块，有个别配置反退。筛选与修正不是免费，且只能重分配已有表征，不能恢复编码时已经未取得的证据。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Baikal](https://arxiv.org/html/2607.27726v1)

v1 §3–5：基线读取同簇并不等会主动分配预算。整套消融用随机选区，预算较小时它也接近较强策略；HybridQA 段落召回接近零。相同子问题次数不等 API 成本及证据量，结果不能归给 Bayes 独立收益。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Cocktail-Talker](https://arxiv.org/html/2607.27756v1)

v1 §III–VI/Tables II–III：对比基线要将 listen 和 ignore 合并；另分全部该答轮和双方都生成的子集，防止沉默混入文本质量。奖励仅动作与格式，去除称呼后变难，不推真实流式会话。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Teacher-Union OPD](https://arxiv.org/html/2607.27770v1)

v1 §3–4/Tables 2–4：逐基准最强教师与逐题并集不是同一分母；4 教师均值改善但个别格落后于 2 教师。部署一个学生不免多轮教师训练和重打分，不能把有限能力覆盖结果写作真实解空间定理。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Verifier-Guided Decoding](https://arxiv.org/html/2607.27823v1)

v1 §3–5/Tables 2–3：匹配回退机制时单用置信度会退步，区分排序与实际修订效果；正确对象覆盖不能省。前缀保留不保证重写正确，同一 H20 的单图 caption 生成时间（不含加载）较 greedy 长。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Thinking Once Is Enough](https://arxiv.org/html/2607.27830v1)

v1 §3–5、附录 F：同预算比较 Oracle Core 与 Random；移除 oracle 位的变体反而保留更多 token。匹配覆盖实验不是匹配输出质量，oracle 不是部署标签，空间覆盖不保证可答性。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [MSEval](https://arxiv.org/html/2607.27877v1)

v1 §2–4：保存部署/判分异常和反馈循环内修好一项破坏另一项的观测。真实项目的局部评价仍依赖 grader、测试与平台；不同拓扑连同角色、沟通及迭代一起变化，不能将单项最优写成拓扑的普遍因果效应。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [IFHierBench](https://arxiv.org/html/2607.27912v1)

v1 §4–5：本地约束检查与联合全过使用不同分母；分组诊断可提示外层解析问题，但约束微平均与 prompt 宏平均倒挂不是因果证明。深度和约束种类/数量未完全正交。 [标准证据与拟采用边界](../_sources/daily-20260801/RESUME_20261121.md#r28r29-复核后的判断边界)。

### [Margin Calibration](https://arxiv.org/html/2607.27836v1)

v1 §2–4 与限制：只有满足驻点、诊断下界及有限变化约束才支持所述界。原始成员 AUC 降低不一定更接近机会水平，恢复行为和能力保持也非所有格同时改善。仅保留测量设计和防御证据边界。 [必要证据与处置](../_sources/daily-20260801/RESUME_20261121.md#剩余具名对象原件必要域和初步处置待独立复核)。

### [CARE: Robust Model Experts](https://arxiv.org/html/2607.27897v1)

v1 §III–VI Tables II–III、VIII：有干净与扰动视觉输入对照以及固定 LLaVA 下游，并非只有静态图像分类。小 ViT-B 的控制不隔离大骨干所有收益，且部分干净能力有所退步。保留这一有限 encoder 合并选择，不外推生产安全。 [必要证据与处置](../_sources/daily-20260801/RESUME_20261121.md#剩余具名对象原件必要域和初步处置待独立复核)。

### [Cross-Architecture Audit of Direction-Based Inference-Time Defences](https://arxiv.org/html/2607.27910v1)

v1 §3–5/Table 5–6：不同家族未找到统一支配的防护策略；只对一个维度兼容模型对试过跨模型迁移。有限多选效用和特定拒答指标不能证明广义不过拒、不误放或防自适应绕过。 [必要证据与处置](../_sources/daily-20260801/RESUME_20261121.md#剩余具名对象原件必要域和初步处置待独立复核)。

### [MLS-Neurons](https://arxiv.org/html/2607.27917v1)

v1 §3–4/Tables 4–5：英语监督的部分更新有局部迁移；良性 MM-Vet 在 Gemma 的拒答样本仍增加，不能以平均能力或其他骨干的下降抵消。有限人审与模型判分一致不是实际合规或跨域保证。 [必要证据与处置](../_sources/daily-20260801/RESUME_20261121.md#剩余具名对象原件必要域和初步处置待独立复核)。

### [ByDoRe](https://arxiv.org/html/2607.27928v1)

v1 §2–3、Appendix G：闭环更新要反映到实际抽样，对照里的 Enron 排名变化说明拟合迁移假设可失效，不证明任何先验普遍最优。只报搜索阶段的受限对照，不把较少估算 FLOPs 写成全训练预算省时。 [必要证据与处置](../_sources/daily-20260801/RESUME_20261121.md#剩余具名对象原件必要域和初步处置待独立复核)。

### [Meta-Task](https://arxiv.org/html/2607.27929v1)

v1 §2–3/Table 3：两组轨迹都通过执行检查，但只一组另经过质量筛选。5,004 对 3,221 条不是等 token 或算力；不能由下游变化证明任意生成工件都符合真实用途，或者某一层验证解释全部收益。 [必要证据与处置](../_sources/daily-20260801/RESUME_20261121.md#剩余具名对象原件必要域和初步处置待独立复核)。

### [Reader Highlights](https://arxiv.org/html/2607.27739v1)

v1 §4.2、§5.5–5.6 与附录 A 的纠错域：同一文档按相对位置与句长同时配对，仅深度分层对构造零效应也可能误报。原先把考试子组未显著信号解释成验证、把两种指令的 raw-recall 差额当去混杂，均在原文纠正；新匹配条件下指令差仍在，但幅度不同。与早期 [Selection, Not Salience](https://arxiv.org/abs/2606.10398v1) 的未条件化首段对照不复现，不等本稿撤回或同家族重复，也不把观察语料当一般任务相关性真值。可能存在训练污染，文中按标注日期的代理不替独立盲测。仅就实际纠错范围深入，不扩版本。

### [Tycho](https://arxiv.org/html/2607.28287v1)

匹配对照下触发式构建更能复现已知转移，但多付调用成本且任务表现不如选中的路由，分清“预测拟合”和“辅助执行”。不将公开套件的一次策略对比当普遍证据。

### [Coherent Overlap](https://arxiv.org/html/2607.28308v1)

前缀匹配控制表示差，冻结选择上的输出对照另测专家贡献。局部重叠不足以直接批准剪除；[Ch21](../../../../books/part-02-model/21-moe.md) 已把几何代理和行为干预分开。

### [ObjectStream](https://arxiv.org/html/2607.28312v1)

对未知未来查询先存对象时序、近端事实和突变残差，组件在不同任务不同向；匹配阈值与预算淘汰不是身份真值。

### [Token Tendencies](https://arxiv.org/html/2607.28341v1)

按层即时 top-k 之外持有趋势，用于本层保留判断；不由“恢复”术语推断已释放物理状态可无成本复活。

### [ShadowDancer](https://arxiv.org/html/2607.28362v1)

同运动跨外观的成对监督，与仅提供素材或非配对 latent 的受控对照区分其作用；可控配对不等自然世界自动因子分解。

### [LedgerMind](https://arxiv.org/html/2607.28374v1)

依赖只指在用证据，修复改变账本后再校验。合法链路、工具回执与事实真实性是不同验收边界。

### [Specification Conflict](https://arxiv.org/html/2607.28384v1)

用对称冲突测试形式偏好，不能将模型倾向翻译为授权顺序或跨领域合规。

### [TacWAM](https://arxiv.org/html/2607.28391v1)

当前感测可进入动作读路径、预测未来触觉可参加训练而不得给动作提供后见信息。不同传感器配方和有限真实任务限制归因及外推。

### [GLM-RAG](https://arxiv.org/html/2607.28397v1)

域外多跳迁移随更强的子图重排有所改善，单跳不普遍支配普通检索；更高训练与推理费用另计。

### [QuantWAMs](https://arxiv.org/html/2607.28405v1)

闭环访问分布参与校准，等位宽对照不能匹配梯度和环境采集，按块时延不能当闭环程序时延。

### [AgentRadio](https://arxiv.org/html/2607.28430v1)

后台接收使主动工作不必为等待停下。同模型逐阶段对照之外，近预算基线是单 Agent 独立跑六次取最好，不是每个协作臂各跑六次。最后一阶也改过阶段提示，不把它与收件的单独效果混为一谈。

### [Decentralized JEPA](https://arxiv.org/html/2607.28443v1)

统一训练目标不等共享推理状态，分布式局部估计依赖消息。单一中等故障和混合或更重故障结果不能合并成稳定保证。

### [Lightning OPD 2.0](https://arxiv.org/html/2607.28449v1)

通过其他 fold 提取重复性的分布差，在有限数学和代码测试里选择残差；这不是对每项残差作知识鉴定。

### [SVR](https://arxiv.org/html/2607.28457v1)

在训练走满回合、部署可早停的约束下，一起验停算量、提前错误与任务质量，不代换 latency 实测。

[本批日期、必要原件、对照反侧及后续纠偏](../_sources/daily-20260801/RESUME_20261121.md#独核纠偏与最后一段导航)。

### [CACHE-UK](https://arxiv.org/html/2607.28292v1)

v1 §4.3、§6–7/Table 3/Figs.10–11。一次原句改对不能保证改写、下一项满负荷和保留能力。固定一般＋金融保留条目反馈累积退步，但没有同骨干严格的 controller on/off 或跨精度对照；不将改写成绩或量化配置的代理扭成通用规律。

### [LLMs struggle to simulate human belief updates](https://arxiv.org/html/2607.28347v1)

v1 Results / The need for accurate initial stances 与 Fig.3：同一受试者和材料条件中，给真实初态与由代理先生成初态有不同最终分布。条件模拟贴近不能承诺端到端人口模拟；只讨论初始化及验证合同，不采用任何影响用户态度的配方。

### [When Derived Measurements Mislead](https://arxiv.org/html/2607.28421v1)

v1 §3 定义派生量；§4 DFOT evaluation protocol 的 matched/shuffled 与 E3 在冻结失败案例比较同一输入和输出、只换证据身份，并在本可直接好的对照另测不必要核验。病人级留出不等跨数据集、真实设备或临床采用；只将它作为评估派生输入可靠性的控制对照。

### [ESPP for Generative UI](https://arxiv.org/html/2607.28439v1)

v1 §4/Table 3 的同截图/提示集合对照区分多次代理与证据约束。逐行移除是累积而非全因子：较大的落差不能称单模块独立净效应，也不能将 persona 分歧解释为现实使用者的异质性。

### [VisualRouter](https://arxiv.org/html/2607.28463v1)

v1 §IV-C/Table IV：LongVideoBench 当次样本全部走局部分支，混合任务上只走局部略输，两者不是普遍相同选择；低级评分器、任务回退和选择计算仍计费，固定视频模型和无字幕的设定不作普适基准。

### [MANTA](https://arxiv.org/html/2607.28527v1)

v1 §3、§4 的图约束及 Table 2：去掉变更使消耗更低但任务成功也降，固定任务集合不是同费用。限制初始 topology、变更与验证，再记录任务差额；不把模型提议变更当写共享状态的授权。

### [ORCA-bench](https://arxiv.org/html/2607.28545v1)

v1 §§3–4 的构造协议保留告警、日志、trace 和真实可读源码；表 2 是单例。§5/Fig.1 在同一个 Terminus-2 下比较五模型。结果受故障构造、可见窗口、测量工具与人编根因标准约束；只采防御诊断证据。

### [Frontis-MA1 / OpenMLE](https://arxiv.org/html/2607.28568v1)

v1 §3–5；[作者发布](https://github.com/FrontisAI/OpenRSI)的 07-31 release 与 arXiv 页标题提交不同口径。四操作共享语义但监督、评估和实际 runner 不同权。基座与训练体共享框架的对照不等异步加强路径同预算；少量 held-out 任务和可重放份额不授普遍提升。

### [PaiChecker](https://arxiv.org/html/2607.28587v1)

v1 §§2–3/§4.1/§5：人工审阅 SWE-bench Verified，再在 SWE-Gym、SWE-bench Multilingual 子集检查误配；要求不完整、后来改义和附带变化不同。审核措辞和仓库状态需保留；论文样本比例并非所有 benchmark 同分布，也不让分类器充当修复正确性认证。仅就基准纠错的受影响命题深入。

### [Change2Task](https://arxiv.org/html/2607.28591v1)

v1 §§3–4：健康现代 base 先冻结，反向构造应失败的目标并恢复相关行为；普通回归保护未要求变化。构造成功率分母不含原来不合格的 PR；对照中高 agreement 不说明单批难度相同或能休眠重放真实缺陷。只采用数据和验证契约，不提供安全问题复现细节。

### [Beacon](https://arxiv.org/html/2607.28595v1)

v1 §3/§5–6/Tables 3–4：工具可用与无工具 prompt 两路之差包含提示协议；易难按受测模型自身的无工具表现而非任务固有属性定义。两个训练增量对模式自适应与净效果不总同向，不能只报调用更多或整体分。

### [Chimera](https://arxiv.org/html/2607.28611v1)

v1 §3–5 的 KDA、压缩全局 MLA 与 HeteroP 对比：先解决跨宽深模型的优化比较，再拟合预算，图像和视频资源不能自动交换。组件和 data recipe 共变，未测配置不享有同等位置泛化、loss 或部署时延。

### [AISPA](https://arxiv.org/html/2607.28617v1)

v1 §§3–6/Tables、独立人审与专家裁决：先提取候选段再独立验标注；保护/问题条款的数量不是实际执行效果，语料取得渠道、代表性和上下文限制可读范围。仅讨论防御性审计与同版本行为验收，不记操控或提示获取方法。

### [ReToken](https://arxiv.org/html/2607.28627v1)

v1 §3.2 默认冻结 VLM，用检索标签训练新 token 与末层投影，只有可选的部分微调加语言生成损失。§4/Tables 1–4 分开检索分数、QA 和证据人群；更干净的缓存也可能损伤视频跨帧融合。缓存构建、候选扫描和漏选仍计费，不能把单设备可运行当生产提速。

### [A Structured Knowledge Infrastructure for Domain-Specific Data Asset Discovery](https://arxiv.org/html/2607.27748v1)

v1 §§3–5/§6.3 表 2 在同一库的检索与消费接口下区分图候选门、适用性标注及所交付的用法材料。分别去掉适用标注、图路径、不适用抑制，单项对照都损失召回，差额不可相加；封闭的单库、现有知识标注、查询人口及人工维护均限制结论。作者部署额外产生检索时延，变更仍需人工审核；不证明通用生产优势或自动更新正确性。

### [Cybersecurity Detection Classification with Reasoning-enabled Language Models](https://arxiv.org/html/2607.28460v1)

v1 Results 的 CoT and Calibration Ablation（表 3）把基础分类策略和校准器分开：固定选择点下，未训校准器的两臂未覆盖良性事件，训练校准器而保留基础策略后有非零覆盖；再训练策略另有变化。验证到测试的良性精度回落，不能说固定精度已迁移。只采用单组织、已有标注和时间切分上的防御评价，不能替代独立标签、漂移检查或审批，不披露部署阈值和自动批准做法。

### [2607.28319：歧义下的防御指标反侧](https://arxiv.org/html/2607.28319v1)

v1 §V-C2 Tables VII–VIII、§VI-A/D 的同条件诊断中，歧义与消歧群体的指标变化可反向，换模型后同类信号也可能反向。只能据此拒绝用绝对敏感度或总体聚合代替方向和分层结果，不能定位可推广的内部真值，也不是受控缓解的证明。只保留防御评价边界。


## 5. 缺口与下一步

本窗无普通可执行待办，末轮差额经独立回读实际保存稿。宽列表数量不构成逐项闭环义务。

**终态保留项，不用于正面证据、Books 或无遗漏断言。** Google Pubs 日级日期、Meta Research/Publications、旧 MiniMax Agent 历史及 Hunyuan 受限目录四片单列。前三处的**定点重开条件**是可核该窗的官方目录或具名日期原件；Hunyuan 仅接收获授权的历史快照或具名日期原件，不重试或绕行已停止会话。

[PALATE v1](https://arxiv.org/abs/2607.27816v1) 的 arXiv 公告包络落在 07-31 BJT；作者链接的[固定仓库快照](https://github.com/Zhuyh1139/PALATE/blob/5bf4d60cb34567a49fcd682ce7abab3fde3fa107/results/paper/fixed_history/report.json)在 07-29 的提交记录已含相同的历史交叉实验。提交时间不等于那天公众可见，当前公开也不能回填历史可见性。归属暂隔离：不列入候选表或计分，不进 Books；只在有该实验公开时间的可核发布记录或可信历史快照时定点重开。[证据与日期边界](../_sources/daily-20260801/RESUME_EVAL_20261121.md#身份日期去重)。

窗外同家族线索：[MMOOC v1](https://arxiv.org/html/2607.27637v1) 的双人口评价先见于 07-29 的 [Pages 部署](https://github.com/ZhuWenjie98/MMOOC-project-page/actions/runs/30437363767)，[ODEWorld v1](https://arxiv.org/html/2607.27924v1) 的核心及表中多个结果先见于 07-25 的 [Pages 部署](https://github.com/Dstate/odeworld_website/actions/runs/30147264410)。初版正文的追加观察不满足本窗独立贡献门槛，不重复入候选，不由这两个已知成功部署反推出全球首公开精确时刻，也不更动他日报告。

HLE-MCQ/2607.27420v1中心单维与total充分性仍争议：同一单维模型内部omega不足以区分维数，暂缓、不正面采用或进Books；需可识别人口与独立相对检验才重开。

[Tight Sample Complexity for Low-Rank Adaptation v1](https://arxiv.org/html/2607.27680v1)中心证明争议，未列候选：Theorem 2 的目标真值限定 rank ≤ r*，证明却使用 rank-r packing，在 r > r* 时不在目标集合内。固定真值集合下，扩大估计器可行集不能迫使 minimax 风险升高；少量固定数据规模的分类实验未隔离估计器机制。需修正量化范围及自洽证明或直接实证对照才重开；不评分、无 Books。见[作者记录](../_sources/daily-20260801/RESUME_TRAINING_20261121.md)和[独立复核 R24](../_sources/daily-20260801/REVIEW_20261121.md#r24-本轮追加的准入复查与训练差额)。

窗外单家族恢复线索：HSS-Synth/2607.27379v1由官方ACL2026.findings-acl.1880既有同core正文与Jul29前公开repo快照/pdf hash恢复，排除Jul31首次、不评分。真实最早公开单日仍待定，不硬指会议开幕/ingest日、不冒旧Daily已审DUP；只重开该family归属，不扩会议或本窗。

## 6. 复核

复核者：aug01_final_reviewer（2026-11-21，整日终审）；复用前序必要证据与 Ch16、Ch17、Ch28、Ch78 实际写后复核
结论：通过

前序 20 项补入和 2 项窗外判断见[独立复核 R28～R30](../_sources/daily-20260801/REVIEW_20261121.md#r28-训练检索与第一组反例)。早前四项与 PALATE 归属核验见 [R26](../_sources/daily-20260801/REVIEW_20261121.md#r26-四项补入和-palate-首公开核验)；Ch78 [R27](../_sources/daily-20260801/REVIEW_20261121.md#r27-ch78-写后验收)及 Ch17、Ch28 [R25](../_sources/daily-20260801/REVIEW_20261121.md#r25-两处书稿改动的写后验收)有效。旧窗口的 2026-09-07 通过仅适用于冻结档案，不作为本次补充窗验收。

[独立 R32](../_sources/daily-20260801/REVIEW_20261121.md#r32-尾批与全日独立复核)核 14 个新入家族及代表性排除，确认 3 条误排应补入、修正 2 项事实与 3 处证据定位，实际保存稿回读通过。正文 94 个家族含 79 项标准、14 项深入、1 项中心争议，其中 92 项评分、2 个重要修订不重复评分。逐 URL 对比本轮先前保存的 77 条，原日期、评分及来源链接不变；冻结旧窗口与原证据保留。四个外部目录限制、PALATE 日期和中心争议仍隔离。V3 结构和限定 `git diff --check` 通过，不替代本次语义验收。
