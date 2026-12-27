# Jun27 — Jun26 BJT institutional Daily discovery

执行者：`jun27_source_pair`；执行日2026-11-05。仅处理 `SRC-OPENAI` 至 `SRC-MINIMAX` 的13个机构Daily源，窗口为北京时间2026-06-26完整自然日；不接 arXiv/Weekly/新日期，不自行评分或Methods，不拥有canonical/README/REVIEW/Books/State。

本次重新读取AGENTS、SOURCES使用说明/每日组，复用同日本轮已读Research/Report合同、Prompt、ROADMAP与本日checkpoint。与sole-writer协调确认：本日暂无reader-accepted可复查机构raw coverage；旧B1实际browser观察只供定点恢复，不借旧小时窗或其他Daily结果授自然日覆盖。

## 1. SRC-OPENAI

实际从[Research](https://openai.com/research/)进入[Research index](https://openai.com/research/index/)，初始页Oct23–Nov4且有Load more，不能以首页判零。继而沿同站实际RSS链接取得[官方RSS原件](RAW_ORG_OPENAI_RSS_20261105.xml)（HTTP200，827429bytes，1359项；这是响应本身含全部历史，不是另行逐年扫描），只解析目标日上下肩：Jun28 17:00GMT HP合作 → **Jun26 10:00GMT Previewing GPT-5.6 Sol** → Jun25 02:00GMT agents/work；对应BJT Jun26 18:00，RSS的原字段为 `Fri, 26 Jun 2026 10:00:00 GMT`。日期范围内只有该项，不把整份feed1359项称当日命中或待逐项审阅池。

[官方预览文章](https://openai.com/index/previewing-gpt-5-6-sol/)实际显示June26；已读核心说明的能力/发布边界、layered safeguard、automated redteam、误拦与delay。潜贡献交接的是生成中classifier触发pause→更大reasoning模型完整context review→disallowed输出到用户前withhold，以及跨会话account风险审查；不是型号/榜单/价格准入，也不采未披露的ultra执行实现。已立即发writer/reader，后续准入/Source/Books由他们负责，本文件不重复评审。该article直连curl与urllib均403，**没有伪造成功HTML原件**；官方web读取成功，URL和段落标题可独立回读，system-card链接已交主写。RSS原件与文章读取权限不同，不将403泛化为事件不存在。

## 2. SRC-ANTHROPIC

已实际读取[Research](https://www.anthropic.com/research)初始目录与[HTTP原件](RAW_ORG_ANTHROPIC_RESEARCH_20261105.html)（200，363967bytes）；初始页仅近期卡片/See more，SSR的related graphs不是完整日序列，不能凭其缺目标卡片判零。定点官方检索恢复[Cadences](https://www.anthropic.com/research/economic-index-june-2026-report)，完整核心说明是小时使用频率、产物分类和用户经济调查；不新增模型/Agent执行机制或可靠性设计边界，按范围/贡献关闭，不评分。其公开页明确Jun26。

首页See more的合并列表未展开，改沿**该页实际链接的七team入口**作同日目标切片，全部在首个静态列表跨过目标日；它们是同一Research分区，不是追加七机构或逐年扫描。下表原件均实际HTTP200，可由原始HTML独立核到card title/date、Most recent和底部See more。只读这些上下肩与当日项，不重审窗外材料；需要更旧的See more不影响已跨过的目标日，故停止。

| 分区 | 本次实际目标上下肩 / 停止 | 原件 |
| --- | --- | --- |
| Alignment | Jul8 off-switch → May8 Teaching Claude why；无Jun26 | [alignment](RAW_ORG_ANTHROPIC_ALIGNMENT_20261105.html) |
| Economics | Jul14 Canada → Jun26 Cadences → Jun16 expertise；只有Cadences | [economics](RAW_ORG_ANTHROPIC_ECONOMICS_20261105.html) |
| Engineering（入口redirect `/engineering`） | Oct13 source control → May25 containment；无Jun26 | [engineering](RAW_ORG_ANTHROPIC_ENGINEERING_20261105.html) |
| Frontier Red Team | Jul9 Claude plays robotics → Jun18 Project Fetch phase2；无Jun26 | [frontier](RAW_ORG_ANTHROPIC_FRONTIER_20261105.html) |
| Interpretability | Jul6 global workspace → May7 natural-language autoencoders；无Jun26 | [interpretability](RAW_ORG_ANTHROPIC_INTERPRETABILITY_20261105.html) |
| Societal Impacts | Jul13 values → Jun12 Public Record；无Jun26 | [societal](RAW_ORG_ANTHROPIC_SOCIETAL_20261105.html) |
| Science（入口redirect `/science`） | Aug10 math capability → Jun8 biology；无Jun26 | [science](RAW_ORG_ANTHROPIC_SCIENCE_20261105.html) |

这些分区相互有交叉，不将card总数相加作家族分母。最初只用全站搜索恢复Cadences不够授Coverage，现新增七个官方team目标切片才补齐这个缺层；不是沿旧B1标签复用。[Cadences原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_ANTHROPIC_CADENCES_20261105.html)HTTP200/338207bytes。Footnote11实际链接到[claude-code-expertise](https://www.anthropic.com/research/claude-code-expertise)，原页标题Agentic coding and persistent returns to expertise、**Published Jun16 2026**，见[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_ANTHROPIC_COMPANION_20261105.html)200/249957bytes；只核身份/日期即按窗外停止，不将Cadences Jun26日期传给链接对象，也不在本日重做其Methods。

## 3. SRC-GOOGLE-AI

[Google Research June目录](https://research.google/blog/2026/06/)及[实际原件](RAW_ORG_GOOGLE_JUNE_INDEX_20261105.html)（200，181966bytes）：月份切片完整12项、无分页，下肩Jun25 cloud economics、上肩Jun30两项；**Jun26唯一条目 frozen MTP**。[文章](https://research.google/blog/accelerating-gemini-nano-models-on-pixel-with-frozen-multi-token-prediction/)及[原HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_GOOGLE_JUN26_MTP_20261105.html)（200，177331bytes）完整核心已读：部署后冻结Nano v3骨干，仅训late-exit MTP head，复用主模型hidden/KV、避免独立drafter history；交回writer/reader准入，不自行Methods/评分。非手机应用包装；Quicklinks指向此前Gemma4 MTP不当新事件。

DeepMind实际从Research→News进入[page1](https://deepmind.google/blog/)、[page3](https://deepmind.google/blog/page/3/)确定目标在page2，随后读[page2](https://deepmind.google/blog/page/2/)与[原HTML](RAW_ORG_GOOGLE_DEEPMIND_PAGE2_20261105.html)（200，192133bytes）。月份不足以关日门，最初只取头两项日字段；sole-reader指出未见明确descending声明，故**不再依赖first2默认有序的假设**，只补该页余下九张已具名June卡的官方日字段，不读窗外Methods或扩站。全部11卡结果如下，原件均HTTP200；除注明字段外，取JSON-LD `datePublished`并对照`article:published_time`。没有一项落Jun26 BJT；不是只凭列表月份或搜索零项。

| June卡 | 官方原字段 | 原件 |
| --- | --- | --- |
| Nano Banana2 Lite / Omni Flash | `2026-06-30T16:00:00+00:00` | [upper](RAW_ORG_GOOGLE_DM_UPPER_20261105.html) |
| Gemini3.5 Flash computer use | `2026-06-24T16:00:00+00:00`（BJT Jun25） | [lower](RAW_ORG_GOOGLE_DM_LOWER_20261105.html) |
| A24 research partnership | `2026-06-22T14:30:00+00:00` | [A24](RAW_ORG_GOOGLE_DM_A24_20261105.html) |
| Securing the future of AI agents（现页标题Securing internal systems...） | `2026-06-18T14:00:00+00:00` | [securing](RAW_ORG_GOOGLE_DM_SECURING_20261105.html) |
| UK house-building | `2026-06-16T22:30:00+00:00` | [housing](RAW_ORG_GOOGLE_DM_HOUSING_20261105.html) |
| Multi-agent safety funding | `2026-06-11T12:00:00+00:00` | [multi-agent](RAW_ORG_GOOGLE_DM_MULTISAFETY_20261105.html) |
| DiffusionGemma | `2026-06-10T16:00:00+00:00` | [diffusion](RAW_ORG_GOOGLE_DM_DIFFUSION_20261105.html) |
| Live Translate | `2026-06-09T15:00:00+00:00` | [translate](RAW_ORG_GOOGLE_DM_TRANSLATE_20261105.html) |
| Sierra Leone learning | `2026-06-09T13:00:00+00:00` | [Sierra](RAW_ORG_GOOGLE_DM_SIERRA_20261105.html) |
| Europe robotics | `2026-06-09T10:00:00+00:00` | [robotics](RAW_ORG_GOOGLE_DM_ROBOTICS_20261105.html) |
| Gemma4 12B | `2026-06-03T16:00:00+00:00` | [Gemma12](RAW_ORG_GOOGLE_DM_GEMMA12_20261105.html) |

`RAW_ORG_GOOGLE_DM_SECURING_20261105.html`响应原始bytes是gzip压缩，读取时先按magic bytes解压；未覆盖/改写原件，也未把UTF-8 decode失败当来源不可读。其余原件为直接HTML。

**隔离限制：** Google Research [pubs](https://research.google/pubs/)及[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_GOOGLE_PUBS_INDEX_20261105.html)200/341029bytes只取得year-level动态filter（2026有441）而非自然日切片；不把year列表或空结果当June26零论文，也不逐项遍历441篇。可用Blog目标片已完成，publication day-level历史段本次不授覆盖；重开需要可按首次正文日定位的官方publication切片/可核原件，不因机构Blog无其他项推导publication零项。

## 4. SRC-META-AI

初开[Research](https://ai.meta.com/research/)返回title但0可读行；随后以实际官网资源链接恢复[Blog page1](https://ai.meta.com/blog/)与[page2](https://ai.meta.com/blog/?page=2)，HTTP原件分别为[page1](RAW_ORG_META_BLOG1_20261105.html)200/212640bytes、[page2](RAW_ORG_META_BLOG2_20261105.html)200/219052bytes。两页完整card切片实读：page1有Jun29 Brain2Qwerty及Apr8/Apr6等，page2是Mar27/Mar11/Feb9与2025条目；可见无Jun26，但置顶/类型顺序混杂，不能假装全目录严格按日期倒排。

从该页Publications实际进入[publication结果页](https://ai.meta.com/results/?content_types%5B0%5D=publication)，[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_META_PUBLICATIONS_20261105.html)200/290946bytes；初始混有2026Oct/Nov与2019/2018条目，存在Next却无已取得的自然日顺序界。有限官方域名目标日期检索命中Jun26 recipes/test/HR beginner usage指南，标题与核心都是普通使用案例，不改变模型/大模型系统设计，范围关闭，不逐项展开或评分。**未授publication历史段零项；**主IAB若有直接日期filter可仅补目标切片，否则保精确检索限制，不扩大为全机构历年遍历。

## 5. SRC-QWEN

[旧入口](https://qwenlm.github.io/)实际提示迁移；旧2025博客不授2026覆盖。[qwen.ai/research](https://qwen.ai/research)实际HTTP200原件见[CSR原HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_QWEN_RESEARCH_20261105.html)，但其中 `__ICE_APP_CONTEXT__.routePath=/home`、只有home CSR，无日期目录。为定位合法入口只读该页引用的[p_home-index.js](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_QWEN_HOMEJS_20261105.js)，它是产品首页而非研究列表，未由此猜API或判零。待独立browser读取真实research日期切片；不把网站迁移日期当新研究事件，不借旧B1 July21→June23→June16验本轮。

## 6. SRC-DEEPSEEK

实际从[官网](https://www.deepseek.com/)的“研究/更多”进入[研究与动态](https://www.deepseek.com/news/)，[原件](RAW_ORG_DEEPSEEK_NEWS_20261105.html)HTTP200/113923bytes。动态按日期September10 V4.1→April24 V4 preview，研究索引最上**June24 V4技术报告**，其次Feb25 DualPath；首屏10条研究已越过Jun26，其“查看全部”只会展开更旧项目，目标切片到此停止。两个列表都无June26条目。仅授此官方新闻/研究索引内无当日命中，不替独立未注册仓库活动作全网保证；不重审窗外V4正文，不把June24列表项移到June26。

## 7. SRC-MOONSHOT

[平台Blog](https://platform.kimi.com/blog)及[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_MOONSHOT_BLOG_20261105.html)HTTP200/13388bytes，列表真实停在Nov7/Nov6 **2025**，共26链接直至2024，不能据此判2026零命中。定点官方域名检索恢复[当前Kimi Research](https://www.kimi.com/en/blog/)与[原件](RAW_ORG_KIMI_CURRENT_RESEARCH_20261105.html)200/144136bytes：19项至2024，目标相邻 **Jul16 K3/PerceptionBench → Apr20 K2.6**，无Jun26，底部footer无paging。Mooncake的June26是**2024**而非本窗，不搬日期。

同一官方检索还命中Code docs真实Jun26 release标签：[changelog](https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.html)与[原件](RAW_ORG_KIMI_CODE_CHANGELOG_20261105.html)200/249313bytes。只读0.20.0与0.20.1完整entry和相邻June29/June24停止：首次`kimi web --host`允许internet暴露并称token auth/rate limit hardened；.1新增`--allowed-host`/`KIMI_CODE_ALLOWED_HOSTS`显式DNS-rebinding allowlist、403提示。潜贡献是local→remote agent runtime的访问/Host边界变化，不是UI小修或仅版本号。两entry作为同家族两个release事件线索已发writer/reader；**官方changelog日标签尚不替代actual release公开日**，主写接有限日期/准入/必要证据，不由helper评分或安全保证。其余UI/排版fix不构成另家族。

## 8. SRC-TENCENT-HUNYUAN

2026-11-05实际原生Safari打开[官方Research](https://hunyuan.tencent.com/research)，最终URL为 `https://hunyuan.tencent.com/research?page=1`。IAB本轮不可用（浏览器inventory为空），改用可用原生浏览器；不是将页面判为不可达。实际AX看到 `research all list`、默认“全部”与论文/模型tab，完整显示13条、底部直接social/footer，无load-more或page2控件。

目标日相邻两项为 **2026-07-06 Hy3正式发布 → 2026-05-21 Hy-MT2：面向实际应用场景的高性能多语言翻译模型**；其后是Apr30、Apr23、Feb13、Feb3，最上为Nov4/Nov2/Sep22等。June26落在上述相邻日期缺口，本官方完整可见目录没有当日条目。只在该研究目录/页面日序列内记无窗内命中；不为窗外Hy3/Hy-MT2开展Methods，不声称所有独立GitHub活动或全球渠道无遗漏。与历史B1的11条数字不同，本次真实看到13条，不能沿旧条数验收。

[当前HTTP原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/06/_sources/daily-20260627/RAW_ORG_HUNYUAN_RESEARCH_20261105.html)200/6893bytes仅是动态shell，不能代替浏览器证据。以下是本次实际工具返回的**页面相关AX字段转录**，不是完整DOM导出；省略导航与featured的长摘要，不复制用户私人tabs/地址栏历史。完整的all-list单text、目标上下肩、控件及footer停止位置保留，前面的featured只是重复其中四项，不是另一个日期队列。

```text
341 HTML内容 Description: 腾讯混元, URL: hunyuan.tencent.com/research?page=1
349 container
  350 文本 研究
  351 container research featured list
    352 container Hy4 正式发布
      353 文本 2026-11-04
      354 标题 Hy4 正式发布
    357 container Hyra 2.0：自动化科研的下一步
      358 文本 2026-11-02
    362 container Hy Image3.5 preview 发布：为专业创作提供高性价比模型
      363 文本 2026-09-22
    367 container 当大模型强化学习走向规模化，Batch Size Scaling 有什么不一样？
      368 文本 2026-09-22
  372 container research all list
    373 container research all tab list
      374 按钮 全部
      375 按钮 论文
      376 按钮 模型
      377 text 2026-11-04 Hy4 正式发布 Hy LLM 2026-11-02 Hyra 2.0：自动化科研的下一步 Hyra Team 2026-09-22 Hy Image3.5 preview 发布：为专业创作提供高性价比模型 caesarqin 2026-09-22 当大模型强化学习走向规模化，Batch Size Scaling 有什么不一样？ RL Team 2026-08-28 Hy4 preview 发布 Hy LLM 2026-08-11 From LR to ELR: A Better Heuristic for Pretraining Dynamics Pretrain Team 2026-07-21 Hyra: 简单有效的科学发现智能体 Hyra Team 2026-07-06 Hy3 正式发布 Hy LLM 2026-05-21 Hy-MT2：面向实际应用场景的高性能多语言翻译模型 pokolv moonzheng jasonzli 2026-04-30 Real life is where context gets hard Shihan Dou and Pluto Zhou 2026-04-23 Hy3 preview : 混元大模型重建的第一步 Hy LLM 2026-02-13 Stabilizing RLVR via Token-level Gradient Diagnosis and Layerwise Clipping 黄冠华 许庭强 王锦波 2026-02-03 Learning from context is harder than we thought Shihan Dou and Pluto Zhou
  378 container social links
    379 按钮 微信公众号
    380 link GitHub, Value: github.com/Tencent-Hunyuan?utm_source=hy
    381 link Hugging Face, Value: huggingface.co/tencent?utm_source=hy
    382 link ModelScope, Value: modelscope.cn/organization/Tencent-Hunyuan?utm_source=hy
    383 link AtomGit, Value: atomgit.com/tencent_hunyuan?utm_source=hy
  384 文本 模型
  385 link Hy 模型, Value: hunyuan.tencent.com/model/hy-model
  386 link 开源模型, Value: hunyuan.tencent.com/model/open-source-model
  387 文本 产品
  388 link WorkBuddy, Value: codebuddy.cn/home/?utm_source=hy
  389 link 元宝, Value: yuanbao.tencent.com/
  390 link ima, Value: ima.qq.com/
  391 文本 更多
  392 link 研究, Value: hunyuan.tencent.com/research
  393 link 政策, Value: hunyuan.tencent.com/polices/hy-crawlers
  394 link 招聘机会, Value: careers.tencent.com/home.html?utm_source=hy
  395 图像 腾讯混元
  396 文本 版权所有 © 1998 - 2026 腾讯。保留所有权利
```

## 9. SRC-ZAI

已实际读取[官方Research](https://www.zhipuai.cn/zh/research)默认“全部/时间排序”首15项与[HTTP原件](RAW_ORG_ZAI_RESEARCH_20261105.html)200/1276382bytes。相邻 **Aug14 GLM5.3 → Jun16 GLM5.2 → May20 ZCube**，并继续到2025-12-09再出现“查看更多”，故目标日切片已在首屏越过，查看更多仅更旧，不为追全历史而点击。June26无目录条目；不重读窗外GLM5.2或ZCube，不将OPID引用外部GLM analyzer变成此机构当日发布。

## 10. SRC-BYTEDANCE-SEED

[Research入口](https://seed.bytedance.com/en/research)/[原件](RAW_ORG_SEED_RESEARCH_20261105.html)真实包含Blog五主题与Publications。[论文目录](https://seed.bytedance.com/en/public_papers)/[原件](RAW_ORG_SEED_PUBLICATIONS_20261105.html)200/160661bytes，Newest→oldest、page1共20/247、page1/13；目标上下肩 **Jun30 Seed2.0 Model Card → Jun19 chemical-network research**，再往下Jun11/Jun4/Jun3已越目标日，故论文目录目标切片停止page1，无Jun26条目。Jun19科学应用只作窗外边界，不展开其摘要；不以论文目录替代Blog发现。

本轮另沿首页五个实际Blog主题链接，取得同日全片原件，全部是Newest→oldest且目标已越过后到footer，无需扩到更旧历史：

| Blog切片 | 实际目标日期上下肩/停止 | 原件 |
| --- | --- | --- |
| Foundation | 最新Jun23 Seed2.1→Jun19 Preview，已早于Jun26 | [foundation](RAW_ORG_SEED_FOUNDATION_20261105.html) |
| Visual | Jul8 Seedream5 Pro→Apr23 Seed3D2 | [visual](RAW_ORG_SEED_VISUAL_20261105.html) |
| Audio | Jul20 Seed Audio1→Apr9 Full-Duplex | [audio](RAW_ORG_SEED_AUDIO_20261105.html) |
| AI Infra | 真实完整三条，最新Aug14 **2025** VeOmni；日期不足以单独证明2026不存在，但与已读当前五主题/论文切片共同限定本目录无新增 | [AI Infra](RAW_ORG_SEED_AINFRA_20261105.html) |
| Frontier | Jul7 EdgeBench→Dec2 **2025** GR-RL | [frontier](RAW_ORG_SEED_FRONTIER_20261105.html) |

这五个原件各HTTP200，未用空shell或旧扫描标签授零；当前主题目录实际返回的完整内容就是上述停止依据。不重读窗外Seed2.1/科学应用Methods，也不把所有Publications247项转成队列。只有这些约定官网目录内未见June26新增，不声称GitHub全活动/全网无遗漏。

## 11. SRC-BAIDU-ERNIE

[技术Blog](https://ernie.baidu.com/blog/zh/)/[原件](RAW_ORG_ERNIE_INDEX_20261105.html)200/28100bytes，page1最新May9 2026 ERNIE5.1，其后Apr30/Apr15/Feb6/Jan29等至Nov21 2025，末尾“下一页2/2”。目标比当前最新日期更晚，page2只更旧；该目录没有June26发布，无须重读窗外模型宣传或扫描旧第二页。这里只证明这个当前可见官方Blog的日期切片，不替所有独立发布渠道作无遗漏保证。

## 12. SRC-XIAOMI-MIMO

[MiMo主页](https://mimo.xiaomi.com/)/[原件](../../../../2025/08/02/_sources/mimo.html)200/58220bytes：Paper八项完整可见、无paging，目标相邻 **June29 2026 MOPD → March13 2026 ARL-Tangram**，论文目录无Jun26。Blog列表有`More`（aria-controls=`blog-more`）且卡片不提供日期；不能从无日期标题断言June26没有Blog。

只为恢复公开目录日期读取该主页实际引用的[入口JS](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261102/mimo_blogjs.raw)和[route/frontmatter JS](RAW_ORG_MIMO_ROUTES_JS_20261105.js)，均HTTP200。后者确有en/zh route与公开frontmatter：tool-call repetition Sept27、long-horizon Code June10、TileRT June8、full-pipeline inference May30；没有June26字段，但若干custom页没有date，**所以不以检索无Jun26当全Blog零项**。已请主IAB仅展开More查看剩余目录/日期，无新browser方式；若仍无日期，则仅保这些无日期卡的历史发现缺口。未读文章Methods或遍历site所有routes。

## 13. SRC-MINIMAX

已打开[英文Blog](https://www.minimax.io/blog)、[中文入口](https://www.minimaxi.com/blog)（实际redirect至minimax.cn/blog）与[Agent Tech Blog](https://agent.minimax.io/docs/techblog)。英14条/中15条当前目录直接可见，目标相邻 **July31 H3 → June9 MaxProof → June1 M3**，无Jun26条目；两语同家族不重复计数。它们不完全按置顶顺序排序，但目标两侧各条日期实际读过，不借“最新版首页”推出空窗。

原件均已真实保存：[英文](RAW_ORG_MINIMAX_EN_20261105.html)200/99405bytes、[中文](RAW_ORG_MINIMAX_ZH_20261105.html)200/103679bytes、[Agent](RAW_ORG_MINIMAX_AGENT_20261105.html)200/263425bytes。Agent目录当前共10个文章链接，日期从Oct29至Sep19；再读该页实际链接的[官方文档索引](https://agent.minimax.io/docs/llms.txt)与[原件](RAW_ORG_MINIMAX_DOCINDEX_20261105.txt)200/14964bytes，其techblog条目同属当前Code文档，没有June26历史入口/日期材料。**这不证明旧Agent历史段不存在。**本次可用当前目录与文档索引已到边界，明确隔离旧Agent Tech Blog June26段：不授零项，重开需要官方历史索引/dated旧页/可验证归属的原始材料；不为证明没有旧文遍历所有repo或猜无界URL。

## 当前交接边界

已供复核的是具名已完成切片；Qwen/主IAB已接的动态目标层仍是普通待办。其余明确隔离的历史/日期精度缺口不授零事件或无遗漏。OpenAI/Google与Kimi Code潜贡献已分批交writer/reader，机构helper不重审他们已成层。

### 本轮浏览器实际边界（只作本日记录）

子环境首次 `cua.createBrowserTab("iab", "https://hunyuan.tencent.com/research", {visible:false})` 实际错误为 `Browser is not available: iab`，随后 `cua.getState()`的`browsers`为空；这只描述该次子环境，不证明主环境没有IAB。原生Safari只取得上述Hunyuan结果；观察到共享页面被其它活动改变后停止。独立Chrome的bundle识别歧义后按工具给出的app路径调用，getApp一次真实耗时2497秒才返回，后来fresh AX后的动作仍报user-changed，Qwen只贴入地址未确认访问，不算coverage。没有显式请求/点击任何OS授权按钮；工具内部是否自动弹过权限没有可见证据，不作断言。用户随后要求停止所有原生浏览器/权限尝试，已遵守；root现已验证主IAB可用并接最少动态缺层，helper后续只HTTP/已存原件，不再跨browser尝试。
