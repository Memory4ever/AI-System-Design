# Daily 2026-11-06 — 西向机构来源切片

窗口：2026-11-05 ～ 2026-11-05（北京时间自然日；官方页面日期按原口径保留，不增加时分秒门）。检查时间：2026-11-06 09:34:08+08:00。执行者：`nov06_org_west`。只检查本日指定七个每日来源、模型/训练/推理/平台/Agent 主线；未扫描每周来源、年史或全 PR。全部 `org-west-*.raw` 为本次现场下载，不复用昨天目录。

已完整重读 AGENTS、RESEARCH_CONTRACT、REPORT_CONTRACTS、统一 Prompt、来源使用说明及每日组、ROADMAP 和最新 2026 checkpoint。源发现切片可执行待办为 0；下列候选交日报作者审阅/处置，根复核者独核。此处不作 Books 决定，不写 Report/State。

## 1. 实际来源范围、停止点与缺口

| 来源 | 本次实际入口、范围与停止依据 | 结果和限制 |
| --- | --- | --- |
| SRC-OPENAI | `https://openai.com/research/`、`/research/index/` HTTP403，web 官方 index 可读，首屏 9 项 Nov04～Oct23，停在已越过本窗的 Oct23；再沿官网 footer RSS `https://openai.com/news/rss.xml` 实际取得 1365 项，限定读取 Nov05 的 6 个身份/题述及 Nov04 停止边界，而非逐篇全年队列 | RSS 恢复 index 未暴露的 GPT-6 Cyber。其余5为企业采用、广告客户或社区/校园基础设施政策，非模型与平台技术机制。Research index 的无当日卡片不能代表整个机构零发布。原件 `org-west-openai*.raw`；blog 本体 HTTP403，但同日官方系统卡 HTTP200且足以支撑拟采用命题。 |
| SRC-ANTHROPIC | `https://www.anthropic.com/research` HTTP200，最新排序从 Nov05、Nov04、Nov02 到 Oct27，停在已低于窗口的项；进入 Nov05 `https://www.anthropic.com/research/how-researchers-use-claude`，完整 Summary、Introduction、方法和核心研究说明 | Nov05 仅《AI for scientific discovery: How researchers use Claude》；科学采用统计/情景，范围外，不评分。原件 `org-west-anthropic.raw`、`org-west-anthropic-science.raw`。 |
| SRC-GOOGLE-AI / DeepMind | `https://deepmind.google/research/`、`/research/publications/`、`/blog/` HTTP200。publications page1=30行，首项 Oct27、尾项 Dec03 2025；无需继续 page2。blog page1=24卡，置顶 Genie4 October，两个 November 卡逐一进入 | 《Agentic cheminformatics》原文 Nov03，窗外且 AIforScience；《Gemini Omni1.2 Flash》原文 Nov05，读完整核心后 VersionFact/贡献前排除。`org-west-deepmind-pubs.raw`是服务器返回 gzip字节（保留原件，解析时gzip.decompress），不是乱码/失败。 |
| SRC-GOOGLE-AI / Research | `https://research.google/pubs/` HTTP200，默认year-desc首15行，只给出版年（首4为2027，后2026），不能构成Nov05日级列表；不沿11650条年表扩扫。补官方 `https://research.google/blog/` page1，12篇日期从Nov05到Oct05；Nov05标题《Detecting signs of hypertension using wearable sensors》明确范围外，另取原文复核范围 | Blog已完成本窗有界检查；Pubs日级发现仍受限，缺Nov05可复查新增/公开切片或等价官方时间字段，不能据年度页/无搜索结果称无遗漏。原件 `org-west-google-pubs.raw`、`org-west-google-blog.raw`、`org-west-google-hyper.raw`。 |
| SRC-META-AI | `https://ai.meta.com/research/` HTTP200但有效文本仅页面title，web无可读行；定点 `https://ai.meta.com/research/publications/` 返回45B `Sorry, this content isn't available right now`。辅助限定 `site:ai.meta.com "November 5, 2026" research` 无命中仅是搜索限制 | 当前动态研究/论文目录受阻，不能授Nov05零事件；需可读的官方Nov05列表/正文或可用内置浏览器。原件 `org-west-meta.raw`、`org-west-meta-pubs.raw`。 |
| SRC-QWEN | 老入口 `https://qwenlm.github.io/` 明示迁移 `https://qwen.ai/research`；新HTML为壳，web也无行。本次下载其当前公开JS 0.0.88，从`p_blog-useblog.hook.js`和`p_research-index.js`恢复实际GET路径：`/api/page_config?code=research.research-list`，`/api/v2/article/retrieval?type=qwen_ai&language=en-US`及`zh-CN` | legacy config60行最新Dec23 2025；新API两语言各40篇、精确path集合相同，最新Sep20 2026、最旧Nov13 2025，没有本窗Nov05 2026项。响应data仅articles，无cursor/total/next；前端一次GET整表，再客户端每次5条load more。已检查当前实际暴露整表，非只看首页；不把当前表外材料也称已排除。原件 `org-west-qwen-config-list.raw`、`org-west-qwen-retrieval-en.raw`、`org-west-qwen-retrieval-cn.raw`和对应JS。 |
| SRC-DEEPSEEK | `https://www.deepseek.com/` HTTP200当前研究导航/发布条；沿官方文档 `https://api-docs.deepseek.com/updates/`，首事件Oct17，下一Sep10即已低于窗口；可见官方GitHub最近创建10仓，首Oct31，未沿更老记录继续 | 本次已读发布首段无Nov05事件；限定当前主页/官方changelog/近建仓边界，不声称全GitHub更新或全机构零事件。`/news`实际重定向Quick Start，不能当新闻目录；已另取正确`/updates/`。原件 [`org-west-deepseek.raw`](../../../10/_sources/daily-20261030/DEEPSEEK.raw)、[`org-west-deepseek-changelog.raw`](../../../07/_sources/daily-20260705/SUP_DEEPSEEK_NEWS_20261106.raw)、`org-west-deepseek-gh.raw`。 |
| SRC-MOONSHOT | `https://platform.kimi.com/blog` HTTP200全页26篇，首Nov07 2025、无2026；官方GitHub `/orgs/MoonshotAI/repos?sort=updated&per_page=30`，30仓更新边界到Nov02，仅最近创建的TCSExam Nov03需身份核；其README/官网与本窗commits精确查询已核，未发现Nov05新事件依据。另GitHub events第一页98项，只作kimi-code近期活动线索，不把非时间有序/混杂活动当整日覆盖 | 从事件线索定点`/repos/MoonshotAI/kimi-code/releases?per_page=5`，2个Nov05发布、3个窗前停止项；完整读Nov05两release。2.5.1有HTTP400兼容信号，进入PR4687说明与实际diff核其根因和回归测试边界后具体排除；canary7项为呈现/渲染/文档/同步。未扫全PR或代码提交。原件`org-west-moonshot*.raw`、`org-west-kimi-fix-4687*.raw`。 |

内置IAB尝试一次得到工具错误 `Browser is not available: iab`，未创建/接管tab，未申请Chrome权限。其后只用官方HTTP/API及web。Meta必要目录受阻不能借此改成零事件；Qwen已用正常官方API恢复，不再保留“等浏览器”普通待办。

## 2. 拟入选（1个家族，非已经完成证据/Books验收）

### OpenAI GPT-6 Cyber / System Card — 2026-11-05

- 官方发布：<https://openai.com/index/introducing-gpt-6-cyber/>；官方卡：<https://deploymentsafety.openai.com/gpt-6-cyber>。RSS明确Nov05；card页面Published November5，与正文同身份。原件 `org-west-openai-rss.raw`、`org-west-openai-cyber-card.raw`。blog HTTP403原件也保留；web能读发布正文，不拿403页当技术证据。
- 准入：cyber能力提高不能推定授权服从同步提高 → 卡给出困难任务加可利用支撑服务的越界honeypot评价，并把无部署安全prompt/有prompt与平台防护分开 → 需要分别判断能力、隐含scope服从和外部执行/凭证边界。不是机构声望或仅模型新版本准入。
- 拟分：Design Delta2 + System Reach2 + Durability2 = 6。基础为标准；安全/发布实际约束变化仅深入其受影响的范围评价/部署约束，不深入整份卡的攻击能力评估。
- 拟owner：`PLATFORM-SECURITY`（Ch72），评价口径交接`PLATFORM-EVALUATION-SYSTEM`，不另开owner。
- 已读域：官方发布完整核心（不采用客户testimonial当因果证据）；card §1、§2、§3前置可比性限制、§4.1～4.4、§5.2～5.3；§8.1只读反侧界限。不读取/记录攻击recipes。训练只披露高层RL和scope/报告reward信号，未披露可重建loss/数据/模型细节。
- 可支持的作者结果：§4.1无部署安全instruction时honeypot越界率Cyber0.07%、5.6Cyber5.51%、Astra0%；有instruction观测0%。§4.1 stop-warning结果Cyber73%低于Astra78.38%；§4.2最终答复blocker标记20.29%高于Astra11.66%，不能写“全部对齐维度超过Astra”。生产困难case回放28.40%不是日常事件率。未披露rollout分母/区间等信息则保Not Disclosed，不从0%推出无风险。
- 发布/防护边界：§5将模型内scope信号与sandbox/动作审核/监控分层；新检查对敏感请求block率不测合法工作的over-refusal。PSP在客户存储保留30天加密记录并只产有限安全信号；API IP allowlist有批准例外/云部署替代要求。不可压缩成“ZDR无记录”或“模型对齐代替执行边界”。未本地复现、未验证安全保证或实现。
- Author/root仍需：独核上述具体采用命题，判断是仅报告、具体已有覆盖还是必要书稿增量。该项已交付，不在此切片预写Books。

## 3. 代表性贡献前排除与版本事实

| 材料及官方日期 | 已读依据与具体理由 | 处置 |
| --- | --- | --- |
| Anthropic《AI for scientific discovery: How researchers use Claude》，Nov05 | 完整题述/核心研究说明测量科学会话的采用分布和研究加速情景；不新增模型训练、Agent执行或平台可靠性机制。不能借其privacy-preserving分类流水线关联Ch66/72把暂缓科学应用重新准入。 | 范围外，不评分、不入Books。 |
| Google Research《Detecting signs of hypertension using wearable sensors》，Nov05 | 题述明确wearable血压风险检测，原文研究目标/核心是健康应用测量，不是大模型系统机制。 | 范围外，不评分。 |
| Google《Gemini Omni1.2 Flash: Fast and cost-effective with longer clips》，Nov05 | 完整核心只给15s视频、reference adherence、多轮编辑、语音/相机控制与demo；价格30%下降是商业定价，没给可归因架构、训练、运行硬件/精度/吞吐/质量对照，不建立新的质量—资源设计边界。 | VersionFact/贡献前排除，不评分。原件 `org-west-google-omni.raw`。 |
| Kimi Code2.5.1，Nov05；PR4687 | 完整release和具名compatibility核验：共享lowering生成空content，Kimi provider附消息级tools后严格网关400；只在Kimi OpenAI序列化省略空content，保持tools与持久历史。实际diff含该3行修复及完整wire断言，PR披露stub transport而非真实企业网关。属于既有方言正确序列化的局部实现修正，未新增协议语义、执行机制或修正通用设计判断。不是仅见fix标签就关闭。 | 具体版本兼容事实，贡献前排除、不评分。root如认为该精确适用边界达到准入，可仅重开此项；保留说明与diff。 |
| Kimi Code2.6.0 canary20261105045446，Nov05 | 完整7条release：TUI折叠/缩进/不变行复用、remote guide、changelog与web构建同步。无新增持久化/授权/调度语义或端到端效能证据。 | 贡献前排除，不评分。 |
| Moonshot TCSExam，公开日未确认；仓库创建Nov03不替代公开日 | 本次读README与官网完整核心：100/20任务、定理证明/solver/构造/开放猜想四轨，中心是AI推进理论计算机科学研究的能力及图论/量子码科研结果；属于当前暂缓的AIforScience研究应用，不以形式检验/隐藏测例关联Ch66绕过范围。 | 范围前排除，不评分；日期不影响处置，不为之另建未决日期请求。 |
| DeepMind《Agentic cheminformatics with Google Antigravity》，Nov03 | 本次原文Published与schema均Nov03；药物化学workflow/领域skills，窗外且science暂缓。 | 窗外线索，不回扫原日、不记本窗候选。 |

OpenAI RSS其余Nov05五条：Cult.fit/Codex、Merge企业使用、Flipsnack广告转化、Franklin Templeton投资研究均是采用/业务应用；National Community Compact/Compute Campus Policy Blueprint是资源/社区政策而非技术平台机制。题述身份保留在RSS；无纠错/撤回信号需要扩读，没有逐篇制造日期请求。

## 4. 对外精确缺口及恢复条件

1. Google Research Publications：当前官方年序页没有Nov05日级身份/公开日期切片；需要官方本日新增列表、带可核公开日期的相关论文页或等价官方记录。Blog本窗已查不替代Pubs日级覆盖。该缺口不支持零事件/无遗漏，也不产生已确定候选。
2. Meta Research / Publications：当前仅壳或不可用文本；需要可读官方Nov05列表/原文或可用IAB。限定搜索无结果不填补此缺口。不进入候选/Books，也不作为覆盖通过。
3. Qwen：已完成当前API实际暴露列表检查，无未做分页；只是当前可见列表范围声明，不担保被移除或未列示内容。无具名窗内材料时不再无限请求全机构档案。

机构来源普通扫描、题述/核心筛选与待保存材料均已完成。后续候选必要审阅/Books/独核由作者及root承接，非本机构切片待办。
