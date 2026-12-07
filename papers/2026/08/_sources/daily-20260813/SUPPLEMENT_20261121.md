# 2026-08-13 Daily：北京时间 2026-08-12 增量停点（作者）

只补前一完整自然日。保留《08-13》原 09:00 滚动窗、29 项原候选的日期/评分/链接及证据；《08-12》旧窗含 08-12 08:00 公告批次，32 条已审 v1 只用于精确去重，不继承作者筛选。混元 Research 原动态表面已明确停止，不重试、不换访问方式；旧稿 ELR 日期冲突不证明补窗覆盖。

## 首批待独立准入校准

- **拟入 Qwen3.8-2.4T-A95B：** 作者 [正式可用公告](https://github.com/QwenLM/Qwen3.8#news)及[阿里云 Model Studio](https://help.aliyun.com/en/model-studio/newly-released-models)均列 2026-08-12；不是 08-03 的 Qwen3.8-Max 技术发布，也不把 08-09 的制品上传当公开。单纯发权重不构成机制；[vLLM Day-0](https://vllm.ai/blog/2026-08-12-qwen3.8)的新增可核验命题是：复用 3.5 architecture，按注意力和 experts 选择不同并行/后端，FP4 制品把该官方公开规模的推荐部署条件从双节点变为单节点。质量只见作者初检 GSM8K/AIME25，文字称能维持精度不等于统一 serving SLO 或跨厂硬件可比，分数拟 `2 + 2 + 1 = 5`，Books 先核现有 Ch49/50/54 是否已有覆盖。
- **明确反例：** 旧报告已审 Qwen3.8-Max 的任务/工作区/harness 与在线训练配比，08-12 权重公告与 runtime 处置可增补但不重复收录架构/训练披露；Model Studio 同页的 `qwen3.8-27b` 是后续不同变体，不能用系列名归入本日。

## 当前停点

父任务已校准 Qwen 准入、5 分与仅报告，明确区分制品及实际条件；作者已将该证据写入日报；后续配方按 9 月版本使用，不替代 Day-0 事实。第二批 arXiv 准入待校准，实际停点是官方分类窄页返回的补检与候选 exact-v1，而非邻窗的全量公告。待完成精确证据及书稿判断后再做补窗独立终审。

**19:15 实际续点。** 父任务已准入第二批 6 篇；MESA／Stream Forcing／Gated VLA-Cache／ReOrder-OPD／ASMI 的 exact-v1 已读且写进日报。`11110` exact-v1 的 §2–6 已达标准审阅；固定预算时几个重要因素是同语复现、等长/预算、有效非空 trace、chance agreement 和脚本可解析性，且不实际执行工具。Microsoft [作者机构归档](https://www.microsoft.com/en-us/research/page/41/?taxonomy=msr-locale&term=en_us)标 08-11，但[本条 publication](https://www.microsoft.com/en-us/research/publication/actions-speak-louder-than-words-measuring-cross-lingual-policy-retention-in-tool-using-agents/?lang=ja)只标 August 2026、[作者个人站](https://souro.github.io/)链接到 arXiv、[COLM 目录](https://proceedings.colm.cc/paper_files/paper/2026/hash/85c0735854c2df1cdf6884a9ea53d45f-Abstract-Conference.html)指向后续工作。精确 [OpenReview](https://openreview.net/forum?id=8rHKNOCDA8)返回验证挑战，不绕过。由此只支持 arXiv `08-12`，是否更早作者全文待恢复，不当正面候选。IROS 线索已定点查看作者的[项目页](https://zjw4321.github.io/neural-introspection-gating-page/)，仅链接同一 arXiv 正文，接受不是公开；未见项目页的独立早期全文，Gated VLA-Cache 的 `08-12` 本地界限成立。

第三批已有实际 v1 读据：`10519` SparSTAR、`10528` 锚点重排复现、`10260` OmniLens、`10424` Autoresearch、`11079` SkillZip、`10956` ClusterBench；独核意见后 `10905`/`10528` 仅报告，不改 Ch33/76。`10010 CurveFP`、`10037 DocsChisel`、`10039 FlowScout` 有技术贡献线索但其唯一 v1 提交按排程最早 08-11，精确 DOI `registered` 是 08-12，不能以登记或近邻 ID 截断公告区间；具名原件检索无足够当日官方公告，隔离为日期缺口。`09907` 和 `09926` 八月 DataCite 与排程一致是 08-11，非补窗；`08600` Khora 的 arXiv v1 是 08-11，作者 07-23 [技术 Blog](https://ophilus.ai/blog/khora)已有多视共享与人口扩展核心，08-12 [Technical Report 条目](https://ophilus.ai/tech-report/khora)主要链接已公开正文／旧 Blog／项目，不是新全文或同日重要修订。

## 作者末读与剩余独立门

2026-11-21，约 19:21 +08。当前落盘 29 条原候选、33 条自然日新增（Qwen 1 + arXiv 32）。原 29 行逐字不变；原 §4 证据块在增量段之前逐字可定位。新增 32 个 arXiv 均在本目录保留 exact-v1 摘要页、正文、精确 DOI JSON；逐一复算 `arxiv_publication_date.py` 有唯一 v1 与登记合取的本窗界限，未用 `Updated`、`created` 或搜索汇总改日期。与两份冻结候选精确 v1 没有交集；七份 query 自身命中旧窗的 19 条精确候选只作复用。29 标准／4 深入，27 仅报告／5 已有覆盖／1 整合，主表、证据标题和正文统计已对照。

最后主题边缘：`10729` 正文 III–VIII/Obs. 1–2/Prop. 4/Fig. 7 证实有可限定的共享阈值与同任务和固定轮数对照，列为标准仅报告；`10716` DuplexWorld 在六个模拟世界、156 个场景测任务、交互与语音自然度；未提供用匹配声学时钟分离语音和工具机制的反事实。现有 Ch66 的终态、过程、效果和复现验收未因新榜发生可支持变化，不另追日期。`10224` LinkedIn 有真实流量 A/B，结果是 RAG、提示进化、评价与 guardrails 的整体业务改用效益，题摘没有识别一个可迁移的机制或改变现有发布门，作为生产应用样本排除；`10690` QGDE 有方法增量但对比为 BPE token-ID/ratio 的受条件估计，SmolLM/构造混合不能校准任意真实隐藏训练历史或改变部署 tokenizer 的已知取舍，不引作系统证据；`11191` GUI 自适应题摘用模型 reflector 当反馈，以 on-policy 自蒸馏再加 prefix 对比校准，但没有展示部署时环境真值可用、当前或回放路径对照稳定，对在机 rollout 状态/权限没有独立新条件。三者不因有 08-12 登记而自动入选。截断数据、通常的纯应用、静态榜、综述和攻击/科学范围外条目不从辅助目录逐项追全文。

Ch66 仅 `SF-2026-ARXIV-2608-10986` 一处正文加一条审阅注，限定于负控制段原总论与文件可见性之间。父任务实际独立写后检查通过，未重复签日报整体。其余 Books 原范围保留。V3 与限定空白检查通过；没有 stage/commit/push；本文件剩余的唯一正常动作是独立审阅落盘，书稿及原报告其他处置不代签。

## arXiv 实查范围与日期边界

- 依据 [arXiv 公告及发号规则](https://info.arxiv.org/help/availability.html)，本窗对应美东夏时 08-11 周二 20:00 常规批次；`submittedDate:[202608101800 TO 202608111759]` 是前一 14:00 至本日 14:00 的 UTC 提交线索，不是公开时间。七个主题从 `start=0` 到当页末，返回 54（Agent/工具/记忆/检索）、40（语言模型架构/长上下文）、2（评估）、10（多模态/世界模型/VLA）、2（推理 runtime）、4（系统同义词/GPU/并行）、45（训练/后训练/rollout）；返回完整查询及结果在 `arxiv-query-*.xml`。共 144 个原始版本身份（含已审重复、窗外、延迟公告和当前修订），不是本窗候选数。只用《08-12》《08-13》两份冻结表精确核同一已审 v1，不以相似标题去重，不自动认当前 v2+ 为本窗修订。
- 公开日期按唯一 v1 Submitted、发号约束和同一 `arxiv.content` / `findable` DOI 的 `registered` 联合限定。时间戳仅上下界；例如 `2608.10108` v1 提交 `2026-08-10T18:23:04Z` → 最早公告 `2026-08-12T00:00:00Z`；`registered=2026-08-12T02:03:37.000Z`，上下界均为 8 月 12 日北京时间。`2608.10824` 和 `2608.10905` 的登记上界分别 `02:20:13.000Z` 和 `02:22:10.000Z`，均同日。直接原件为本目录的 `abs-*.html`、`datacite-*.json`。对延迟、修订及更早正文不按入窗 ID、API 时间或精确登记单字段认定。
- 官方 8 月窄页只在中心 ID 带 `2608.09900–2608.11199` 浏览相关标题以发现别名（**不是**公告窗口或最终 ID 边界），以实际返回的 `skip/show` 校正：`cs.CL 500/550`、`cs.AI 750/800`、`cs.CV 950/1000`、`cs.LG 650/700`、`cs.RO 300/350`、`cs.AR 50`、`cs.DC 50`、`cs.IR 50`、`cs.MA 25`、`cs.OS 0`、`cs.PF 0/50`、`cs.PL 0`，页长均取 50，原页存本目录。其他 offset 仅查导航边界，不逐项关闭；窄页命中与查询交叉去重，讨论需以作者全文和精确日期为准。

### 第二批代表与反例

- `2608.10108` MESA：固定全部/单一 view → 查询级选择与融合多个结构，按基准的答案反馈优化读路径；拟 `2+2+2`，核同一 frozen reader、query 不可见 oracle 消融及 evidence-token 总成本。
- `2608.10439` Stream Forcing：直接逐帧独立抽噪不能匹配推理有序相关 → 逐帧噪声训练轨迹与有序推理的连续兼顾；拟 `2+2+2`，核采样、外推与训练配置约束。
- `2608.10824` Gated VLA-Cache：局部视觉相似不保证策略可靠 → action logit margin 触发缓存重算；拟 `2+2+2`，核同策略下的门限、共享视野触发与真实执行外推。
- `2608.10905` ReOrder-OPD：局部置信度不等于教师能继续学生前缀到达 verifier 正解 → prompt 级聚合的 teacher-continuation reliability 先排序、另采训练 rollout；拟 `2+2+2`，核 oracle、proxy 成本和 curriculum 的顺序效应。
- `2608.11138` ASMI：输出概率集中的答案仍可能依赖脆弱注意力路径 → 扰动信号用 grounded QA 与 parametric QA 成对限定；拟 `2+2+2`，不把采样更少写成端到端算力更少。
- `2608.11110` Cross-Lingual Policy Retention：末答案一致不证明工具策略同等 → 对 trace 提取、随机重合和同语复现设对照；拟 `2+2+2`，以 8 月 12 日 v1 为本窗，v2 时间和证据不得前移。
- 反例：`2608.10372` 的共享标量校准器可启发可信度读数，但实验只支持分类 logits / 图像任务，软单调也不保证生成管道自身行为；`2608.10299` 给 self-evolution 资料分类而无新运行机制或反证；`2608.10692` 新任务数据与工具使用统计没有控制“检索不足”和“判断失败”间的机制归因。具攻击操作、攻击复现、暴力实施或双用生物线索只作范围隔离，不追实施细节。

## 每日入口与具名时间线

按日级官方目录及 `after:2026-08-11 before:2026-08-14` 的机构域定点补检；域搜索只用于找原件，不作为公开日期或历史全量覆盖。

| 来源 | 实际检查及停止点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)／[RSS](https://openai.com/news/rss.xml) 1,421 条按 `pubDate` 换算北京时间。8 月 12 日 2 条：[企业采用报告](https://openai.com/index/how-enterprises-put-ai-to-work/)14:00 为系统采用差异的观察数据，无匹配机制干预；[RingCentral](https://openai.com/index/ringcentral/)08:00 是应用个案，不给通用架构增量与有效性条件。原 RSS 已留本目录。 |
| SRC-ANTHROPIC | [可见 Research 公告](https://www.anthropic.com/research?hsLang=en)出版表跨 `08-13 Multiagent → 08-12 worker retraining → 08-10 数学`；08-12 就业再培训证据回顾不属模型或系统机制；08-13 日期级公告不用于补窗。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)／[Google Publications](https://research.google/pubs/)当前研究目录，Google Research 官方域定位 [Empty Shelves](https://research.google/blog/empty-shelves-or-lost-keys-recall-is-the-bottleneck-for-parametric-factuality/) 08-12。blog 的编码/生成区别、长尾、逆序、多次采样与思考来自 [2602.14080v2 §2、§5](https://arxiv.org/html/2602.14080v2) 6 月修订稿，而非新实验；保留同族重述，不记本日论文。未恢复 Google 两个官方目录的逐日历史完整投影。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)可见研究首页和官方域日期切片；[FAIR Publications](https://ai.meta.com/research/publications/)响应内容不可用，没把首页等同于正式全文目录。前近邻 Muse Glimmer 08-10，不是本窗。 |
| SRC-QWEN | [旧入口](https://qwenlm.github.io/)标已迁移；新入口及 [权重公告](https://github.com/QwenLM/Qwen3.8#news)、[Model Studio](https://help.aliyun.com/en/model-studio/newly-released-models)命中 08-12 2.4T-A95B；08-14 27B 在作者 News 属不同制品，日期不移。原上传、作者首次公告、部署支持与后续配方分别处理。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)可见精选与[变更日志](https://api-docs.deepseek.com/zh-cn/updates/)跨 08-13 V4-Pro 与 07-31 Flash 版本，未见 08-12 具名。只限已公开目录。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)可见最新标题 2025-11-07；[MoonshotAI](https://github.com/MoonshotAI)研究及具名仓抽看，不把当前仓更新时间当 08-12 首发。未见 08-12 机制，未恢复平台当时博客快照。 |
| SRC-TENCENT-HUNYUAN | 已明确停止的动态 Research“全部”表面无同日合法本地切片可用，不重开，不换接口/浏览器/代理，也未委派绕行；旧 ELR 日期冲突留在原窗。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首屏按日期，08-14 GLM-5.3 与 06-16 GLM-5.2 夹窗；[API 发布](https://docs.z.ai/release-notes/new-released)的 08-18 又是服务事件。本次没有扩扫常规提交。 |
| SRC-BYTEDANCE-SEED | [Blog](https://seed.bytedance.com/en/research)近邻 SeedRealtime 08-05；[Publications](https://seed.bytedance.com/en/public_papers)第 1/14 页跨到 08-06 GST-Bench，08-12 唯一具名 Harness-IF 核原件如下。作者 [组织仓](https://github.com/ByteDance-Seed)可见项目作身份补证，没用更新时间定归属。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)实际转官方精选；[Research](https://ernie.baidu.com/research/)可见首屏从 11 月 05 到 05 月 09 跨窗，辅核 [ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE)及有界域搜索，未见当日机制。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)可见 Research/Paper/Blog 与 [作者仓](https://github.com/XiaomiMiMo)项目切片未给 08-12 原始记录。首页较多卡片无逐日日期，不据此作完整覆盖。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英](https://www.minimax.io/blog)研究页、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[作者仓](https://github.com/MiniMax-AI)可见切片。H3 [技术正文](https://www.minimax.io/blog/minimax-h3)07-31／[开权重](https://www.minimax.io/news/minimax-h3-open-source)08-03 不按聚合日期移窗；未恢复 08-12 逐日全表。 |

**Seed Harness-IF 日期反例。** 原保存 `seed-publications.html` 的 08-12 是作者目录对 [arXiv 正文](https://arxiv.org/abs/2608.11727v1)的条目显示日，不是独立全文事件。唯一 v1 Submitted `2026-08-12T07:07:57Z`；官方日程最早 `2026-08-13T00:00:00Z`，`datacite-2608.11727.json` `registered=2026-08-13T01:53:03.000Z`，联合只限定北京时间 08-13。目录当前的摘要与 PDF 路径不足以证明 08-12 已有全文可读。材料题摘给出有价值的 against-prior 对照：跨设置拆开自然会服从的一般行为与规则本身的因果作用；因此不是主题排除。下一归属日只需核原稿及题摘贡献，若新获可钉版本的早公开全文才重开 08-12。没有从此反向扫描 08-13 的整个 arXiv 批次。

## 独立终审

2026-11-21，`/root`，非作者。核七份保存的主题响应 157→144，分页均为首响应内收齐；实际补检仅 12 个相关分类窄片段，目录可达和精确带日期资料分别处理。复算 32 条正面 arXiv 初版的精确 Submitted / findable DOI registered，日期界落在北京时间 08-12；Qwen 只认同日的 2.4T 权重开放及已披露的适配边界，不把后续文档当首次上线，也不比较不同拓扑的裸性能。原 29 个候选行和原证据块逐字复核。独立核全表 33 项候选及证据处置，针对高信号边界打开 10729、10716、10224、10690、11191；仅 10729 留受限停机机制，余项关闭原因在作者复核记录，未以标题计为证据。不重扫相邻已验窗，不读无关版本。

写后实际复看 Ch66 负控制附近新段与 Review notes，确认 10986 的共随机数、双轴分离、必要正控、未定义与真零边界，不以作者实验保证现网。实际 1 项写入、5 项已有覆盖、27 项仅报告，V3/引用/限定差异检查通过。合法档案未恢复、平台停止、较早出版或跨自然日界保留了精确重开条件，不等同整窗无遗漏保证。
