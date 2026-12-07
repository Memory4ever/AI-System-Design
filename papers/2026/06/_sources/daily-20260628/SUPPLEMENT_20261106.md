# 06-28：既有 Daily 的 Jun27 自然日遗漏补查

作者：`jun28_supp_author_nov06`。启动/当前来源核验时间：2026-11-06T13:35:20+08:00。

## 1. 范围、旧层与本轮方法

已重读当前 AGENTS、RESEARCH_CONTRACT、RESEARCH_SOURCES 使用说明/每日组/arXiv 范围、REPORT_CONTRACTS、CODEX_RESEARCH_PROMPT、ROADMAP 与 LEARNING_STATE 最新相关路由。只拥有 `papers/2026/06/28/README.md` 和本日 `_sources`；不改 State、共享索引、公共合同或其他日报。未 stage/commit/push。

用户授权保留旧小时窗 `2026-06-27T09:00:00+08:00 ～ 2026-06-28T09:00:00+08:00`、已有候选日期/评分及有效证据，仅补前一北京时间自然日 **2026-06-27 ～ 2026-06-27**。启动旧 Report 无候选，旧 §4 完整保留；旧 09-14 再认证只作历史来源说明，其概括式 14/14 及“无缺口”不替代本轮验收。旧官方 owner receipt 把 `DataCite created` 当公告登记依据的解释不用于本次日门；没有搬移其 65 条 provenance 成为新候选。

首查本日旧 Report、`CURRENT_CONTRACT_RECERTIFICATION_20260914.md`、`v3-admission-audit-20260910.json`。随后真实打开当前14个每日源，机构只核目标日期切片，未从旧 Weekly 或前一日候选池反推本日。不把宽目录全量变成题摘/Methods 队列。

同一官网的原始目录已经由 root 明确授权复用，故独立重算其 **Jun27** 边界，而不是复用 Jun26 的筛选结论。以下链接中 `../daily-20260627/RAW_*` 是 2026-11-05 实际保存的官方 HTTP 原件；MiMo `ROOT_*` 为 2026-11-06 原件。跨日报只引用未变化的原始来源字段，不复制证据、不重跑 Methods、不传递原日候选/评分。动态目录的实际 AX 原字段另有具名来源，不能称作本作者亲自浏览器重现。

本作者本轮内置浏览器 `createBrowserTab('iab',...)` 返回 `Browser is not available: iab`，已结束 CUA 部分；未尝试 Safari/Chrome 或权限操作。HTTP 与 web 可用原件继续处理，不把该错误解释为网站不存在。

## 2. arXiv：没有常规公告批次，不建立假想周末候选池

本轮重新读取[官方公告规则](https://info.arxiv.org/help/availability.html)的 Announcement Schedule 与发号说明：美东周五/周六无常规公告；规则覆盖新稿、替换、撤回通知、交叉列表和期刊引用。此规则不是任何具体稿已经公开的证明。

用 `zoneinfo` 实算：Jun27 BJT 全天对应 **Jun26 Fri 12:00 EDT ～ Jun27 Sat 12:00 EDT**。前一常规公告是美东 Jun25 Thu 20:00（BJT Jun26 08:00），后一常规公告是美东 Jun28 Sun 20:00（BJT Jun29 08:00）。因此 Jun27 BJT 无常规公告；不是把提交日、索引日、DOI created 或周末第三方 digest 当公告日。

适用于来源清单的 `cs.CL/LG/DC/AI` 及主题补检 `CV/RO/AR/PL/OS/PF/IR/MA`；没有当日常规列表可建立逐项队列，故不扩扫前后公告批次。不宣称该日全球不存在独立作者稿/官网先公开，也不把旧 inventory 零项当本轮来源依据；机构发现单独执行如下。

## 3. 13 个机构每日来源的实际目标切片

### OpenAI

当前 [Research index](https://openai.com/news/research/) 首屏只到近期，`?page=4`/`?limit=100`未形成目标历史页，不用它们判零。独立解析[官方 RSS 原件](../daily-20260627/RAW_ORG_OPENAI_RSS_20261105.xml)的全部 1359 个 item 的日期字段，仅提取目标上下肩；响应全历史不等于1359项都进入本日筛选。

原字段 `Fri, 26 Jun 2026 10:00:00 GMT` 对应 Previewing GPT-5.6 Sol，BJT Jun26 18:00；下一条 `Sun, 28 Jun 2026 17:00:00 GMT` 对应 HP partnership，BJT Jun29 01:00；另 Jun29 07:00GMT workforce opportunity。目标 Jun27 无 RSS 项。日期转换实际输出已核，不把网页 Jun26 日标签暗改 Jun27。当前域名定点检索 `site:openai.com "June 27, 2026" research` 仅给旧模型退役日期与普通社区帖子，不是该日新研究机制；不因品牌或退役标签准入。搜索只辅助发现，不替 RSS 覆盖。

### Anthropic

当前 Research 首页只有近期卡片，不授目标覆盖。独立从以下七个官方 team 原件的 **可见列表文本**（剔除 script/style）读取 Most recent 目标上下肩，而非 hidden related graph：

| 官方分区原件 | 已读 Jun27 上下肩与停止位置 |
| --- | --- |
| [Alignment](../daily-20260627/RAW_ORG_ANTHROPIC_ALIGNMENT_20261105.html) | Jul8 off-switch → May8 Teaching Claude why；首列表越过目标 |
| [Economics](../daily-20260627/RAW_ORG_ANTHROPIC_ECONOMICS_20261105.html) | Jul14 Canada → Jun26 Cadences → Jun16 expertise；无Jun27卡 |
| [Engineering](../daily-20260627/RAW_ORG_ANTHROPIC_ENGINEERING_20261105.html) | Oct13 source control → May25 containment；首列表越过目标 |
| [Frontier Red Team](../daily-20260627/RAW_ORG_ANTHROPIC_FRONTIER_20261105.html) | Jul9 robotics → Jun18 Fetch；首列表越过目标 |
| [Interpretability](../daily-20260627/RAW_ORG_ANTHROPIC_INTERPRETABILITY_20261105.html) | Jul6 global workspace → May7 natural-language autoencoders；首列表越过目标 |
| [Societal](../daily-20260627/RAW_ORG_ANTHROPIC_SOCIETAL_20261105.html) | Jul13 values → Jun12 Public Record；首列表越过目标 |
| [Science](../daily-20260627/RAW_ORG_ANTHROPIC_SCIENCE_20261105.html) | Aug10 math capability → Jun8 biology；仅核日期边界，不开展AI for Science |

没有把七分区重复卡片计作新家族。[Cadences 官方页](https://www.anthropic.com/research/economic-index-june-2026-report)明确 Published Jun26；只是窗外日期核对，不在本日重审其 Methods、改前日报或据月度PDF建立日期缺口。

### Google AI

独立解析 [Google Research June 原件](../daily-20260627/RAW_ORG_GOOGLE_JUNE_INDEX_20261105.html)：该月12张可见卡，Jun30两张 → Jun26 frozen MTP → Jun25 cloud economics，接下为Jun24/16/12/10/5/4/3；无Jun27卡，无paging，月片到此停止。本轮web打开同URL失败不撤销仍可核的官方原件。

本轮真实打开 DeepMind page1/page3 后定位 [page2](https://deepmind.google/blog/page/2/)，目标落其中11张 June 卡；目录仅给月份，不能据顺序猜具体日。复用其具名官方正文原字段，而不读窗外Methods：

| June卡原件 | `datePublished` 原字段 |
| --- | --- |
| [Nano Banana / Omni](../daily-20260627/RAW_ORG_GOOGLE_DM_UPPER_20261105.html) | 2026-06-30T16:00:00+00:00 |
| [computer use](../daily-20260627/RAW_ORG_GOOGLE_DM_LOWER_20261105.html) | 2026-06-24T16:00:00+00:00 |
| [A24](../daily-20260627/RAW_ORG_GOOGLE_DM_A24_20261105.html) | 2026-06-22T14:30:00+00:00 |
| [securing agents](../daily-20260627/RAW_ORG_GOOGLE_DM_SECURING_20261105.html) | 2026-06-18T14:00:00+00:00 |
| [housing](../daily-20260627/RAW_ORG_GOOGLE_DM_HOUSING_20261105.html) | 2026-06-16T22:30:00+00:00 |
| [multiagent safety](../daily-20260627/RAW_ORG_GOOGLE_DM_MULTISAFETY_20261105.html) | 2026-06-11T12:00:00+00:00 |
| [DiffusionGemma](../daily-20260627/RAW_ORG_GOOGLE_DM_DIFFUSION_20261105.html) | 2026-06-10T16:00:00+00:00 |
| [Live Translate](../daily-20260627/RAW_ORG_GOOGLE_DM_TRANSLATE_20261105.html) | 2026-06-09T15:00:00+00:00 |
| [Sierra Leone](../daily-20260627/RAW_ORG_GOOGLE_DM_SIERRA_20261105.html) | 2026-06-09T13:00:00+00:00 |
| [Europe robotics](../daily-20260627/RAW_ORG_GOOGLE_DM_ROBOTICS_20261105.html) | 2026-06-09T10:00:00+00:00 |
| [Gemma4 12B](../daily-20260627/RAW_ORG_GOOGLE_DM_GEMMA12_20261105.html) | 2026-06-03T16:00:00+00:00 |

上述日期逐项转换均不交 Jun27 BJT；securing 原件为 gzip magic，须解压再读，不当不可取。Google [Publications](https://research.google/pubs/)本轮实际打开，只有年份级目录/筛选，没有取得Jun27历史公开日切片；不把441年级条目送成逐项审阅，也不拿Blog代签Pubs。**该日级历史段隔离保留**，不支持零论文、候选或Books；恢复需要带首次正文公开日的官方publication切片/原件，定点重开此处。

### Meta

本轮 Research web为0可读行，不据此判零。独立解析 [Blog page1](../daily-20260627/RAW_ORG_META_BLOG1_20261105.html)/[page2](../daily-20260627/RAW_ORG_META_BLOG2_20261105.html)：实际置顶/普通卡混序，第一片 Jun29 Brain2Qwerty、Apr8等，第二片 Mar27及更旧；无Jun27，但不假称整个Blog严格倒序。

Publications使用[已观察的原始AX字段](../daily-20260627/ORG_IAB_ROOT_20261105.md#meta-publications--year-filter与实际第三页目标切片)：root在2026-11-05实际选year2026、零基page2，12项完整可见，Jun29 brain recording → Jun5 retrieval agent，中间没有Jun27；顶部Jul29/17/13/3，底部到May6，页码2/3及footer已观察。该字段的本日边界重新核算，不采用前日“无命中”的一句结论；不称本作者重新操作浏览器、不将目录日期当全球first或全Meta渠道零发布。

### Qwen / DeepSeek / Moonshot

Qwen旧入口本轮显示已迁移，current HTTP为CSR shell；用[实际AX十卡原字段](../daily-20260627/ORG_IAB_ROOT_20261105.md#qwen--目标切片已读取)恢复研究目录：一次真实Load more后的Jul21 Qwen-Image3.0 → Jun23 AgentWorld → Jun16 Robot Suite已跨Jun27，仍有更旧Load more，不称全目录耗尽。

[DeepSeek news](https://www.deepseek.com/news/)本轮web重新打开成功：研究索引最新Jun24 V4报告，第二项Feb25 DualPath；动态Sep10→Apr24，无Jun27，两个查看全部仅会展开更旧条目。另实际读取[官方changelog](https://api-docs.deepseek.com/updates/) Jul31→Apr24目标切片。只授上述目录内未见新事件，不扫描全部普通repo活动。

Moonshot旧平台Blog本轮实际仅到2025 Nov7，不由此豁免2026。沿当前[19项研究目录](https://www.kimi.com/en/blog/)重新打开成功，Jul16 K3/PerceptionBench → Apr20 K2.6跨Jun27，footer无paging；Mooncake是2024 Jun26，不迁年。已触发[Code官方changelog](https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.html)定点日门，当前及[原件](../daily-20260627/RAW_ORG_KIMI_CODE_CHANGELOG_20261105.html)均为0.20.2 Jun29 → 0.20.1/0.20.0 Jun26 → 0.19.2 Jun24，无Jun27 entry。Jun26安全变更不在本日重审，不把revision名字当新事件或先认全部修复有效。

### Hunyuan / Z.ai

Hunyuan当前HTTP shell身份一致。读取[实际Safari AX完整all-list原字段](../daily-20260627/ORG_DISCOVERY_20261105.md#8-src-tencent-hunyuan)13条及social/footer：Jul6 Hy3 → May21 Hy-MT2直接跨Jun27；该原件确实是“全部”，而非旧8条publicList收据。不称本作者操作Safari、不申请权限、不由空shell判零。

[Z.ai Research](https://www.zhipuai.cn/zh/research)本轮web可读，默认全部/时间排序首屏Aug14 GLM5.3 → Jun16 GLM5.2 → May20 ZCube，继续到2025 Dec9后More。目标已跨，停止首屏，不展开只会更旧的历史条目。

### Seed / ERNIE

[Seed Publications](https://seed.bytedance.com/en/public_papers)本轮web/HTTP均可取，Newest→oldest，1–20/247、page1/13；Jun30 Seed2 Model Card → Jun19 chemical-network条目跨Jun27，后续Jun11/4/3，停止page1，不读科学应用Methods。Blog五主题不能由Pubs代签，独立解析原片：

| 主题原件 | Jun27边界及停止 |
| --- | --- |
| [Foundation](../daily-20260627/RAW_ORG_SEED_FOUNDATION_20261105.html) | Jun23 Seed2.1 / Jun19 preview，已早于本窗 |
| [Visual](../daily-20260627/RAW_ORG_SEED_VISUAL_20261105.html) | Jul8 Seedream5 → Apr23 Seed3D2 |
| [Audio](../daily-20260627/RAW_ORG_SEED_AUDIO_20261105.html) | Jul20 Audio1 → Apr9 Full-Duplex |
| [AI Infra](../daily-20260627/RAW_ORG_SEED_AINFRA_20261105.html) | 完整3条最新Aug14 2025 VeOmni，无2026卡；仅此目录切片 |
| [Frontier](../daily-20260627/RAW_ORG_SEED_FRONTIER_20261105.html) | Jul7 EdgeBench → Dec2 2025 GR-RL |

上述各主题到footer，未把Publications247篇变成待逐项关闭的队列。[ERNIE Blog](https://ernie.baidu.com/blog/zh/)本轮实际跳转新站，沿View All进入[Research](https://ernie.baidu.com/research/)；All可见Nov5 2026 → May9 2026 → Apr30/15，目标无卡，旧[原件](../daily-20260627/RAW_ORG_ERNIE_INDEX_20261105.html)也是May9上界。当前站改版不搬现有候选或产生新研究事件；不展开更旧View more。

### MiMo

本轮[主页](https://mimo.xiaomi.com/)HTTP/web均可取；Paper八项无paging，Jun29 MOPD → Mar13 ARL-Tangram跨Jun27。Blog本轮HTTP暴露的15标题与[实际展开AX原字段](../daily-20260627/ORG_IAB_ROOT_20261105.md#mimo--more实际展开但blog日期不能凭目录补造)身份一致；卡没有日期，不据此判零。独立读官方 iframe/route 原件，按原始字段排除Jun27而不扩Methods：

| 卡片 | 日期原字段及原件 |
| --- | --- |
| Tool-Call Repetition | 2026-09-27，[routes JS](../daily-20260627/RAW_ORG_MIMO_ROUTES_JS_20261105.js) |
| Introducing V2.6 | September 22nd, 2026，[官方article](../daily-20260627/ROOT_MIMO_V26_ARTICLE_20261106.html) |
| Materials R&D | 标题/核心为新材料领域应用，ROADMAP暂缓；非日期不足的潜贡献，不继续索日期 |
| MiMo Code | 2026-06-10，routes JS |
| TileRT/UltraSpeed | 2026-06-08，routes JS |
| Full-Pipeline Inference | 2026-05-30，routes JS |
| V2.5-ASR | April 2026，[iframe0](../daily-20260627/ROOT_MIMO_IFRAME_0_20261106.html)；月份不交Jun27，不造日 |
| V2.5-TTS | April 2026，[iframe2](../daily-20260627/ROOT_MIMO_IFRAME_2_20261106.html) |
| V2.5-Pro | April 27th 2026，[iframe1](../daily-20260627/ROOT_MIMO_IFRAME_1_20261106.html) |
| V2.5 | April 22nd 2026，[iframe3](../daily-20260627/ROOT_MIMO_IFRAME_3_20261106.html) |
| V2-Pro | March 18th 2026，[iframe8](../daily-20260627/ROOT_MIMO_IFRAME_8_20261106.html) |
| V2-Omni | March 18th 2026，[iframe4](../daily-20260627/ROOT_MIMO_IFRAME_4_20261106.html) |
| V2-TTS | March 18th 2026，[iframe5](../daily-20260627/ROOT_MIMO_IFRAME_5_20261106.html) |
| V2-Flash | December 16 2025，[iframe6](../daily-20260627/ROOT_MIMO_IFRAME_6_20261106.html) |
| HSS | 正文December22 2025，[原件](../daily-20260627/ROOT_MIMO_HSS_20261106.html)；frontmatter Dec19同样窗外，不替其他日选择first |

至此该15卡不是“普通未读被外部化”；已核可用日期/暂缓范围均不产生本日候选。只授本目录已暴露范围，不作MiMo全渠道零发布保证。

### MiniMax

本轮重新打开 [EN](https://www.minimax.io/blog)/[ZH](https://www.minimaxi.com/blog)/[Agent techblog](https://agent.minimax.io/docs/techblog)。英中显式日期切片Jul31 H3 → Jun9 MaxProof → Jun1 M3，无Jun27，不将置顶顺序混同严格排序。Agent当前页只有Sep19及以后Code文章，旧历史无法据此判零；复用[实际官方完整docs索引原件](../daily-20260627/RAW_ORG_MINIMAX_DOCINDEX_20261105.txt)核现有techblog路由，没有Jun27历史入口。**旧Agent Tech Blog Jun27段隔离保留**，需要官方历史索引/dated旧页/可验证归属的原件才定点重开，不猜URL遍历全站。

## 4. 当前贡献准入与后续

来源范围已做上述有界核查；新增确定本窗候选 **0**，评分/必要Methods/Books写入 **0**。没有以Books已覆盖、访问困难或深审耗时缩池；没有候选就不为I强造gap。明确代表性范围关闭：MiMo Materials R&D为暂缓科学应用；OpenAI搜索出现的旧模型退休/社区使用反馈不新增机制；Cadences是Jun26，属窗外身份日期而非本日候选。

两个精确历史段保留（Google Publications、MiniMax旧Agent Tech Blog）不用于正面Coverage、Evidence、Books、零发布或无遗漏保证。当前无其余普通扫描/题摘/证据/Books待办。

唯一非writer `jun28_supp_reader_nov06` 已完成[R1 DAY](REVIEW_20261106.md#r1--day通过尚待作者实际完成保存)：实际核全部14来源的日期/停止边界、零候选准入、MiMo科学范围关闭样本及两个精确历史段隔离，未发现需改判候选。普通研究/Books待办0，未扩Methods或为整合制造缺口。

完成态保存时间：2026-11-06T13:47:33+08:00；本作者随后全稿自读README与本页，交同一reader核实际FINAL，不以旧再认证或仅V3通过代签本轮。完成态校验要求§5显式写“终态保留项/不支持”，已窄补该格式字段，隔离范围与研究结论未变。Books写位/改动0；本轮只修改本日Report与本页，独立reader只写本日REVIEW，不动State/索引或暂存区。
