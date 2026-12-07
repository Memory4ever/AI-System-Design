# 2026-11-09 独立复核

复核者：root，非本日报作者；报告与来源记录由 `nov09_daily_author` 独占。窗口为2026-11-08北京时间自然日，周一不生成当前周Weekly，历史队列保持暂停。

## R1 — 公告窗口与有界补检校准

已重读当前AGENTS、统一Prompt、研究合同、Report合同、来源使用说明/每日组与arXiv范围，以及ROADMAP和最新相关停点；不接回旧日方法队列。

实际打开[arXiv官方公告规则](https://info.arxiv.org/help/availability.html)173、183～187行：美国周五/周六没有常规公告，周日20:00 EST映射北京时间周一Nov09 09:00，不属于本窗Nov08。该规则是常规批次边界，不证明世界没有作者站独立发布；本日实际来源记录仍须核相关日期头和机构事件，不把今日新批材料扩为本窗队列。

独立有界补检使用三组查询：`"2026-11-08" ("language model" OR LLM OR "模型") (research OR training OR inference)`；`"November 8, 2026"`限定OpenAI/Anthropic/DeepMind/Google Research；同日期限定Seed/Zhipu/MiMo/MiniMax/Kimi。结果只作发现，不以搜索首页或无命中证明覆盖。未将返回的其它模型目录、旧论文和会议日程变成逐项队列。两条具名线索实际恢复如下：

- [Xinference4.2.0](https://github.com/xorbitsai/inference/releases/tag/v4.2.0)：实际读Highlights148～154及release日期，兼容prefix共享/rolling reload可能相关，但[官方API](https://api.github.com/repos/xorbitsai/inference/releases/tags/v4.2.0)公开字段为 `published_at=2026-11-07T13:07:47Z`、`created_at=2026-11-07T13:07:02Z`，北京时间Nov07，不是第三方Nov08日报日期。留真实窗外线索、不评分，不扩PR或回补旧日。
- [TwIL-8B官方card](https://huggingface.co/webAI-Official/TwIL-8B)：实际读训练核心496～500、限制501～509、评价510～513及模型/variant说明。常规SFT→GRPO/DAPO→按domain length reference的长度奖励没有披露改变设计判断的新算法、成立条件或匹配对照；跨模型harness、variant与LiveCodeBench版本存在自述局限。贡献前排除，不采排行榜数字或把更短输出等同新机制，不为不影响排除的日期继续追完整history。此判断不等对模型学术价值或可用性的全面否定。

上述两项已交作者归入其来源记录/正文必要范围，不支持全网无遗漏或其他原始来源已完成。Hunyuan既有平台明确Stop继续遵守，不重试或换浏览器/API绕过。当前只授本节已发生校准，不预签本日来源、候选、Books或完成态；待实际日报与来源记录到盘再执行一次日级复核。

## R2 — 新增具名线索的日期与准入校准

实际读本日`anthropic-news.txt`：科学合作条目的日期是Oct28；搜索出现的Nov08/当前Nov09是页面日期，不能计作本窗事件。此项不进入本窗N数量。作者补检又发现两条旧文：root直接打开[Inkling2 Small](https://thinkingmachines.ai/news/inkling-2-small/)第3行Nov05与[Bridgewater原文](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/)第3行Jun30（其Citation亦June2026），精确对应第三方摘要的标题/内容。只核窗外身份，不重新审其方法、不回补其他日，也不将“窗外”写成“已审重复”。第三方汇编无法打开不使可取得的原始日期失效。

[vLLM PR66190](https://github.com/vllm-project/vllm/pull/66190)准入通过。root实际读取官方core151～188及本日API meta，定点查11-07/08候选记录未见同PR有效审阅。PR首公开Nov07 BJT，Nov08 `merged_at=2026-11-08T05:36:26Z`、merge SHA `73d0083d282081e5fe8236338f36f03c19d34a01`是默认main采纳事件，不冒充机制首次公开或已发布wheel。旧image-based video estimate与真实processor video limit不一致，admission拒绝与profile低估后OOM是两个不同错误；更保守encoder预留还挤压KV。它改变一个具体升级/兼容判断，不能因是patch排除，也不应将本周/本日所有PR扩为队列。

本次评分命题限定main采用的版本正确性合同，`2+2+1=5`：重要边界、跨processor/admission/profile/KV接口、本模型版本实现价值；不借用成熟内存预算原则抬高Durability。5分标准必要后，仅对实际正确性受影响域加深，不默认全篇/关联PR深审。A10合成视频与作者测试是原作者报告，不是本次运行；部分模型/尺寸已修不等全部模型及生产SLO已验。已交作者按此范围完成必要证据与Books决定，当前尚不授最终Evidence/Books或DAY。

后到必要层已实读：本日`vllm-pr-files.json`的Qwen2.5-Omni processor/dummy patch及对应budget、canvas、size-hint与image-unchanged测试，确认video kwargs/resize、two-frame预算与dummy尺寸的具体改动；只静态核验，没有运行所列测试。另定点读取Ch50现有release-unit、frontend/parser与pre-GPU验证的正文：这些稳定论点不等66190的具体patch已在书中，故“仅报告版本实施”比冒称完整已有覆盖准确，不为新例证强造gap。

作者恢复的KVGuard `2611.06138` / ACCA `2611.05632` 在本日`arxiv-specific-dates.txt`均处官方cs.CR最近列表Thu5Nov2026段。root另直接打开两篇精确abs，只见v1、提交记录Nov04/Nov03，无本窗修订或撤回信号；连同官方较早公开列表证明它们在Nov08之前已公开，不以提交日替公告日，也不把列表标日机械改成北京时间。只关闭当窗资格，不重读15/81页方法或回补旧日，不采第三方“本日新研究”的日期。

## R3 — 日级语义验收：通过

已实际完整读本日README六部分、SOURCE_SCAN，以及本日WEB_A～E的官方入口/返回状态和日期片、Pubs年序/未来年份、Meta混排当前列表、Qwen40项完整日期摘要、Moonshot43库/当前默认main/空窗commits与首10release日期、12分类实际最近日期头。核14每日来源与具体触发SRC-VLLM共15个注册ID各有一行；无宽分类/机构历年材料待逐项队列，未扫描每周组，周一不生成Weekly。Hunyuan平台Stop继续遵守，Pubs/Meta已作本日实际恢复与目标窗补检，三外部片只隔离、不授零或正面覆盖。

全部拟入选1项已按R2核实际PR、精确merge日期/身份与必要代码/测试，不从修复标签推正确；5分只对明确correctness采用域加深。日期分别保存Nov07 PR/实质commit与Nov08默认main采纳，不能据merge说机制本窗首发，也不推出已发布wheel可装或本地运行。2+2+1没有把成熟原则/可映射章节或机构权威算成增量。作者所报A10合成视频与回归测试保作者证据、限定人口及未复现，修admission与填足profile是两种契约，增加encoder预留会挤占KV，no-resize/Clef/共享VL边界未删。仅报告当前模型版本实施，不假称Ch50逐patch已覆盖、不为Books强造缺口；Books改动0、待POST0。

代表贡献前N仅TwIL1项，R1已实读其官方核心并给出具体非增量理由，不评分、不外推发布日；其余窗外项只按日期/身份关闭本窗资格，不说已审方法。已见correctness/safety信号的66190全部进入必要审阅，KVGuard/ACCA则实际核无当窗修订，不拿普通主题排除掩盖信号。Anthropic页面日期误识别已在成稿前纠正；源中其他旧卡只按日期/范围有界检查，未无差别重读其附件或声称全网召回。

实际窄纠与读回：README§4及SOURCE把“main artifact可用性”改为“默认主干采纳事实/当前实现合同”，避免与运行/构建验证混淆；删除无必要的动态checks计数，保作者所列测试/平台检查的证据角色。除此之外未重开有效层。

机器检查：V3通过；本日README28个本地引用存在，15个注册来源ID唯一、候选表1行；报告与来源Markdown标题/围栏/空白、限定diff检查由作者执行并通过，root已复跑V3与限定State检查。只授格式/可判定一致性，不替语义或实验。本次唯一候选处置1仅报告，0Books，普通来源/证据/Books/语义待办0；三外部片按合同终态隔离，仍须在完成态§5保明不支持正面证据、Books采用或无遗漏及定点重开条件。

**DAY通过。** 作者可仅更新已发生的§1/5/6、完成状态与实际检查时间，自读后保存；root随后只核实际终存受影响段，不第二次全稿/Methods。当前不预签尚未发生的完成态保存；历史队列仍暂停，未stage/commit/push。

## R4 — 实际完成保存：通过

作者结束写入后，root实际读回完成头、检查时间2026-11-09T09:17:14+08:00与§1/5/6。1候选、5分窄correctness审阅、仅报告1、Books改动0及普通待办0均相合；三来源片明确为本窗终态保留项，不支持正面证据、Books采用、零命中或无遗漏，并有逐片定点恢复条件，未以完成标签洗掉缺口。旧原件与有效审阅不重做。

磁盘SHA256 `f6e3c586098fea9912908b01a92e26a895b246b30f1b0a5f6440722c70c9a27a`与作者真实终存相同；root复跑最终V3及本Report/SOURCE_SCAN的no-index空白检查无诊断。来源/证据/Books判断和独立验收已处理到合同允许终态；本轮不生成Weekly、不开历史cursor、不声称运行复现。作者已结束，无Books写位需交回；未stage、commit或push。
