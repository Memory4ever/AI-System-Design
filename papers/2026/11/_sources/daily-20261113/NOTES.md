# 2026-11-13 Daily 原始检查与判断依据

窗口仅为 2026-11-12 北京时间自然日。执行于 2026-11-13；不扫描每周来源、不恢复暂停的年度补查。以下数量是本次公开入口实际暴露的范围，不是全部互联网材料数。

## 来源与停止依据

- OpenAI：从 [Research](https://openai.com/research/) 进入 [Research index](https://openai.com/research/index/)，最新日期为 Nov06；首屏顺序至 Oct26，Load more 后为更早材料，本窗不继续翻旧页。
- Anthropic：[Research](https://www.anthropic.com/research) 的 Most recent 实际列表最新 Nov09（featured 顺序不当时间序）；[Engineering](https://www.anthropic.com/engineering) 最新 Nov06。没有把旧 science 条目重新收录。
- Google：读 [DeepMind Research](https://deepmind.google/research/) 与 [News](https://deepmind.google/blog/) 第一页至 October；月级标记逐项必要核日期：Hydrogen页面日签Nov12，但官方JSON-LD `datePublished=2026-11-12T18:00:00+00:00`对应北京Nov13，故窗外；Carbon availability Nov10、Robotics2.5 Nov10、AlphaProof Code Nov10、Omni1.2Flash Nov05亦不落窗。另查 [Google Research Blog](https://research.google/blog/) 第一页，最新Nov11至Oct07；[Pubs](https://research.google/pubs/)只有年份/venue、非日级列表，不能以其当前目录证明Nov12无论文，也不把全年目录变成全文队列。换算所属北京自然日不等于按时分秒筛选。
- Meta：[Research](https://ai.meta.com/research/) web 可读正文为零行；[Engineering](https://engineering.fb.com/)最新Intelligent Delivery正文日签Nov11，官方JSON-LD与article元数据均为`2026-11-11T17:00:38+00:00`，对应北京Nov12。已纠正只凭日签排窗外的初判，改为完整核心说明后的贡献前排除。[Newsroom AI](https://about.fb.com/news/tag/ai/)第一页Nov12清洁制造供应链原件`datePublished=2026-11-12T12:00:07+00:00`对应北京Nov12，之后即Nov06，见下方范围排除。工程与新闻替代入口不证明FAIR研究目录完整。
- Qwen：旧站声明迁到 qwen.ai；本轮只读公开前端 GET [article retrieval](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)，返回 `success=true`、`data.articles` 40条，无总数或 next cursor。完整检查这40条标题、`extra.date` 和正文 `datePublished`；两种字段均无 Nov12，最新暴露日期为 Sep20。数组不按日期排序，故未在第一条旧记录处停止。某些旧条目两个日期字段冲突，不搬移既有候选，也不以当前40条宣称全站完整。
- DeepSeek：[主页](https://www.deepseek.com/) 所指 [API updates](https://api-docs.deepseek.com/updates/) 最新 Oct17；官方 Harness 的 [releases API](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=5) 首5条最新 `dsh-v0.2.2-rc.2`，`published_at=2026-11-11T11:33:06Z`，余项 Nov04、Nov03、Oct30、Oct28。没有 Nov12 新 release，不重做前日已审 rc.2。
- Moonshot：[Platform Blog](https://platform.kimi.com/blog) 完整26条最新2025-11；successor [kimi-code releases API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=5) 首5条涵盖 Nov12～Nov10。Nov12正式2.6.0和当日canary归并同一项目发行家族；完整读正式发行的68条变更说明，以实际行为变化分流，不把它们称68篇候选。
- Hunyuan：沿用未解除的浏览器平台 Stop，不重试该受限会话，不换浏览器、代理或 API 绕行。未取得当日“全部”列表；是覆盖保留项，不是零命中。
- Z.ai：首查 [Research](https://www.zhipuai.cn/zh/research) 时间倒序第一页，最新 Aug26，至2025-12已早于本窗；[release notes](https://docs.z.ai/release-notes/new-released) 最新同为 Aug26，不翻更早页。
- Seed：[Research/Blog](https://seed.bytedance.com/en/research) 和 [Publications](https://seed.bytedance.com/en/public_papers) 页1（1–20/247，13页，Newest→oldest）已读，论文最新 Oct25、Sep28、Sep01，停止在旧日前页；Blog首项 [Seedream5.5原文](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)定点恢复为 Nov09，其余 Aug05、Jul31、Jul20、Jul07。目录首项没有日期不能直接当零，进入原文核到日期后才关闭本次日期判断。
- ERNIE：[技术博客](https://ernie.baidu.com/blog/zh/) Latest Updates 最新 Nov11，随后 Nov09、Nov05、May09、Apr30、Apr15；均不搬日期。
- MiMo：[主页](https://mimo.xiaomi.com/) 8篇已标日期论文均早于本窗；从本页真实脚本 [route manifest](https://cdn.cnbj1.fds.api.mi-img.com/aife/mimo-blog-fe/doc_build/static/js/4752.452e255d.js) 提取16个英文文章 route，逐个只读日期/页面身份。6条明确旧日期：long-horizon Jun10、tilert Jun08、inference May30、tool-call-repetition Sep27、hss/safety Dec22 2025。material-research 为暂停的科学应用，不为其追日期。其余9条无可用发布日期/正文或仅copyright，详见保留项；不会把 copyright 当发布年。
- MiniMax：[English](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 当前整页最新 H3Image 分别 Nov11/Nov10，后续 Oct22；差异均不落本窗，不迁旧候选。[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 当前目录最新 Nov05，往下 Oct29、Oct27，无 Nov12条目。

## arXiv：假日日程与实际列表共同限定

[availability](https://info.arxiv.org/help/availability.html) 的 2026 Holidays 明列 Wednesday 2026-11-11；该美东晚间公告若正常运行才对应北京时间 Nov12。[status](https://status.arxiv.org/) 当前站点正常、无 planned outage。不能从“站点正常”推出当天有公告。

本轮实际 GET 以下12个 `/list/<category>/new`，日期头全部为 **Wednesday, 11 November 2026**，即旧批次，不是本窗新批次。这里只核日期边界，不重新筛选旧摘要：

| category | 实际最新页总条目数（旧批次，含 cross-list/replacement，不相加作论文数） |
| --- | --- |
| cs.CL | 178 |
| cs.LG | 383 |
| cs.DC | 29 |
| cs.AI | 381 |
| cs.CV | 239 |
| cs.RO | 111 |
| cs.AR | 17 |
| cs.PL | 15 |
| cs.OS | 2 |
| cs.PF | 6 |
| cs.IR | 29 |
| cs.MA | 19 |

CL/LG recent/pastweek 首日同为 Nov11。假日公告规则与实测列表支持“本窗无常规 arXiv 公告批次”，不证明没有机构提前公开的正文。搜索 `site.arxiv.org "Thu, 12 Nov 2026" "cs.CL"`、`site.arxiv.org/list "12 November 2026"` 未恢复另一批本窗官方公告；搜索本身不授零命中，也没有把无关搜索结果变成队列。

## 贡献前排除与去重

| 材料/事件 | 具体处置 |
| --- | --- |
| Meta Nov12 Clean Manufacturing to Data Center Supply Chains | 标题明确是清洁制造与供应链采购；不改变大模型/Infra运行机制，范围前排除，不评分。 |
| Meta Intelligent Delivery | [原文](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)的带时区字段换算属北京Nov12，不能以正文Nov11日签排除。完整读Goal、ResourceCore、allocation hierarchy、agentic loop与Next Frontiers：新增判断围绕广告request utility、候选漏斗和region/SKU/host联控；向LLM规模GPU的fixed-block、batching、memory新控制仍明确是待建方向，未给已解决LLM serving约束的机制。Agent读code/docs/logs后提建议、人审上线也未披露新增执行/可靠性机制。当前仅可作系统类比，不因“模型大”或“资源控制”映射节点就准入；范围/贡献前关闭，不评分。 |
| Google Carbon/Robotics2.5/AlphaProofCode/Omni1.2Flash | 上述官方原文日期分别 Nov10/Nov10/Nov10/Nov05，窗外，不按今日发现日计分。 |
| Google AlphaGenome2、cheminformatics；MiMo material-research | 明确科学应用，当前阶段暂停；不借通用 Agent owner 纳入，日期不影响范围排除。 |
| Kimi2.6.0 canary与正式 | 同发行家族，计1而非两篇；同一旧变更不因正式发布重复给机制分。 |
| Kimi #4757 / #4550 / #4663 / #4822 / #4827 | 权限规则已见Nov11更早canary；#4757在11-10 Report已有有效审阅。#4663是11-07 Report及Ch84已吸收的旧协议事件；#4822前日报已审；#4827为Nov11canary。均不作为本窗新机制。 |
| Kimi #4839 / #4832 | 两PR均Nov11公开/合并；本窗发行可列接口兼容背景，不能称Nov12首次研究。#4832保持same-profile fork baseline，显式profile override仍重算，不能授跨任意profile缓存或权限继承。 |
| Kimi UI/剪贴板/动画/局部兼容项 | 正式发行说明已读；在对应局部配置下有工程价值，但不以产品体验、版本号或通用状态词汇构造长期机制缺口。保留发行链接，不增加候选。 |

## 本窗必要证据与窗外已读线索

### Gemini 4 Hydrogen：窗外，供Nov14恢复

- [官方公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)与[模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf)，访问Nov13。独立复核发现官方精确JSON-LD/`name=published_time`为`2026-11-12T18:00:00+00:00`，属于北京Nov13；仅日签字段Nov12不能覆盖它。撤销本窗初拟准入，今天不计候选、不评分、不作本窗Books产出。卡只标November2026，不能补造其独立公开日。
- 下述已读证据仅供Nov14 Daily（窗口Nov13）定点恢复，未创建该日报、不扩张本次任务。公开命题是同session模型分工和thinking资源选项及有限取舍；不是已披露router算法或训练方法。
- 公告的多模型工作负载、四档thinking与卡印刷p1/p5/p6–8已核。1M为统一输入输出窗口，默认同步输出64K、background long decode最多1M，不是1M输入加1M独立输出。高thinking仍可能更多token、超时或幻觉。
- 厂商的TB4.0近Carbon成功率、平均quota少24%/时间少19%没有在所读资料内闭合硬件、精度、长度、batch、concurrency、SLO、完整evaluator及不确定性；quota不是总cost。方法页尝试后未读到正文，不采用这些数字作设计保证。完整安全报告coming soon，内部自动评价也不等独立人审/red-team，部分拒绝读数反退；本轮不采用安全提升百分比。
- 已作的Ch82比较仅供未来处理复用：逐步routing、coordination tax与同预算frontier可解释公开分工，但不是Hydrogen router本身已被写入。没有为本窗修改该章节，也不计本窗“仅报告”完成。

### Kimi Code 2.6.0：恢复执行准入

- [精确正式release](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.6.0)，API `published_at=2026-11-12T09:56:17Z`；[PR4848](https://github.com/MoonshotAI/kimi-code/pull/4848) Nov11公开、Nov12合并，本窗处理正式发行/修复事件，不冒机制首公开。
- 精确合并commit `9ae2757d0385ca255ce3ca4bfd2babe6d31b0539`；读原PR Requirement/Root Cause/Behavior/Validation、[8文件diff接口](https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4848/files?per_page=100) 中受影响的 Loop、runGate 与三个相关回归测试。评分2+2+2=6；具名恢复/安全变化仅此域深入，不扩大为整份release深审。
- 旧append write guard只在持久化处拒绝，Loop恢复却能先重建completion并发起通知turn。实际diff（比PR prose更精确）在initializeLoop/resetLoop的恢复工作前 `runGate.acquire()`，经 `begin()`检查并取得session operation lease，跨await持有并在finally释放。保留append guard；不是新增第二套锁状态机，也不是只把begin移前。
- 测试静态核验：occupied分支没有Loop、completion、LLM或turn.prompt；释放后重试只产生一次相关通知；operation lease不因idle释放计时器被提早释放。作者报告聚焦测试通过，但整套并发suite仍有3失败/30跳过，不能写全套测试通过。本项目未运行这些测试、未部署，不证明跨进程崩溃或外部工具effect exactly-once。
- Books已落实：Ch84现有恢复对账/日志来源/提交顺序未具体揭示“恢复构造本身可先启动工作，晚拒写无效”；已在“长任务恢复依赖Event Log”内补两段执行lease边界，并指回Ch78/81的外部effect对账。独立PRE收窄锁释放/重试用词后通过，真实保存及作者顺读后，非作者实际POST在REVIEW R4通过。没有把跨进程或外部effect exactly-once写成已验证保证。

## 精确外部保留项

- Google Pubs日级新增集合、Meta Research动态研究正文、Hunyuan受限“全部”目录：当前可用原始入口没有给出可核的Nov12完整切片。恢复条件为官方日期化原始列表/导出或原平台限制解除后的合法读取；只重开对应来源片。
- MiMo9条无可用公开日的route：`blog1`、`mimo-v2-5-asr`、`mimo-v2-5-pro`、`mimo-v2-5-tts`、`mimo-v2-5`、`mimo-v2-flash`、`mimo-v2-omni`、`mimo-v2-pro`、`mimo-v2-tts`。恢复需精确文章的官方公开日期及可读正文；版权年份和当前route存在均不替代日期。
- Seed首项Seedream5.5已恢复官方Nov09日期，移出普通待办；不在本日展开其方法或重开旧日报。

这些未闭来源/日期不支持候选、Books、正面覆盖或“无遗漏”断言；普通待核与真正外部限制分开处理。
