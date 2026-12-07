# Daily Research — 2026-07-26

**规范：** V3
**窗口：** 2026-07-25T09:00:00+08:00 ～ 2026-07-26T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-14T20:56:21+08:00
**窗口说明：** 按用户“保留旧候选与日期、只补遗漏”的授权保留原小时窗及原 0 候选基线；新增只检查前一北京时间自然日，不搬移旧材料，不生成 Weekly。
**补充窗口：** 2026-07-25 ～ 2026-07-25

## 1. 结论

本次补查没有新增已确认落在 2026-07-25 的候选家族，新增标准/深入证据审阅及 Books 写入均为 0。这个 0 是当前可用材料中的确认数，不是所有渠道“当天没有论文”的保证。14 个每日来源均已处理到下表所述实际切片；混元受限目录、arXiv 公告日期索引和 Google Publications 日级日期限制明确隔离，不计作覆盖通过。Qwen 原生 v2 索引与 Kimi 新 Research 目录的普通恢复已落实，不能再以旧入口过时为阻碍；Anthropic 混合字段和 July News 没有被冒充完整 Research 分母。root 已通过修后日级语义验收，普通待办为无；本次完成保留 §5 的三类终态限制，不继承旧完成标签。

原小时窗、原 0 候选和完整原 §4 已保存于[逐字基线](../_sources/daily-20260726/baseline-before-supplement-20261114.md)，正文 §4 的原段仅描述旧处理层。旧报告的“来源清单尚未生效，所以不适用”和“全窗闭环”不延伸为本次结论。旧迁移记录中的 Real2Sim2Real（2607.22997）与 Libra（2607.23250）仍不在本日评分；不把提交日期、DataCite `created` 或本次检索空响应改造成首次公开日期的新证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/) 首屏只到 10/26，改查[官方 RSS](https://openai.com/news/rss.xml)：完整响应 1387 项，2015-12-11 至 2026-11-13；提取 7/23～7/27 日期段，7/23→7/27 之间无 7/25。模型、训练、推理、Agent/可靠性主题的定日补检未找到当窗原始发布。[解析原件](../_sources/daily-20260726/supplement-http-openai-20261114.json) | 已检查 | 仅对所述官方 feed/主题检查负责，不保证所有未列入 feed 的渠道 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 当前 HTML 恢复 91 条去重带日期记录，实为 69 research + 22 news；July 的 7/9、20、22、27、30 六条全部为 news，不是 Research 当月分母。定点核 HTML 仅见 `publishedOn` 日期字段，未发现另一日期字段；暴露的 research 最近边界为 6/26→8/12。[成功字段核查](../_sources/daily-20260726/supplement-anthropic-existing-html-field-check-corrected-20261114.json)；本日主题补检未确认窗内材料 | 已检查 | 混合字段已核，不授独立 July Research 日级集合覆盖；91 不是候选数、209 articles 全量或遗漏数，计数差异本身不构造必要外部请求 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 完整 100 项（2025-12-11～2026-11-12）、[Google Research RSS](https://research.google/blog/rss/) 完整 100 项（2025-12-04～2026-11-13），均未见 7/25；[publications](https://research.google/pubs/) 当前暴露年份/主题目录，未恢复日级历史集合。[DeepMind](../_sources/daily-20260726/supplement-http-deepmind-20261114.json)、[Google](../_sources/daily-20260726/supplement-http-google-feed-parsed-20261114.json) | 受阻 | Blog/feed 已检查；论文目录日级公开归属不能由年份或空搜索补足 |
| SRC-META-AI | Research 首页无可读文本，改读[官方 publications 第 3 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3) 的 7/29→7/17→7/13 日期段；另作 7/25 的模型/LLM/research 主题补检。只读相关日期标题，不把页面后续 2020 等无序旧条目变成队列。[原件](../_sources/daily-20260726/supplement-official-indexes-20261114.json) | 已检查 | 只覆盖上述暴露目录片和主题补检，非全机构召回 |
| SRC-QWEN | [旧 Blog](https://qwenlm.github.io/) 指向新站；[Research](https://qwen.ai/research) 文本层为空，旧配置 60 项确实只到 2025，但 root 指出仍有具名原生入口。依[本日前端引用](../_sources/daily-20260726/supplement-qwen-v2-route-reference-20261114.json)请求 `/api/v2/article/retrieval?type=qwen_ai&language=en-US`，成功读完当前响应 40 项，40 项均有日期、响应仅 `articles` 无下一页字段；最近边界 7/21 Qwen-Image-3.0→8/3 Qwen3.8-Max，没有 7/25。[原生日期字段](../_sources/daily-20260726/supplement-qwen-v2-native-date-fields-20261114.json)、[计数解析](../_sources/daily-20260726/supplement-qwen-v2-date-index-20261114.json) | 已检查 | 只对原生 Research 响应负责；旧 60 配置与省略必要参数的空响应均不再作为阻碍或零发布证据 |
| SRC-DEEPSEEK | [Research/News](https://www.deepseek.com/news/) 当前研究索引最新 6/24，动态 9/10→4/24；读过覆盖目标附近的可见日期标题，定日模型/训练/推理主题补检无确认入窗材料。[日期切片](../_sources/daily-20260726/supplement-official-date-slices-20261114.json) | 已检查 | 限当前公开索引与本日主题查询，不以当前模型卡推导所有历史事件 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 只到 2025，不能据此停下；按官方同域[新 Kimi Blog/Research](https://www.kimi.com/blog/) 读目标附近 10/24 K3.1 Pro→7/16 K3、PerceptionBench→4/20 K2.6，当前响应无下一页、页尾已到 2024 Mooncake，没有 7/25。[原生目录](../_sources/daily-20260726/supplement-kimi-native-research-index-20261114.json)。GitHub 仅作线索，具名 kimi-code 0.29.1（7/24）→0.29.2（7/27）亦窗外 | 已检查 | 新 Research 当前响应已核，不再保留“旧 Blog 仅到 2025”的虚假外阻；不把整 org 项目或目录全部旧文转为审阅队列 |
| SRC-TENCENT-HUNYUAN | [官方 Research](https://hunyuan.tencent.com/research) 的目标历史目录片沿用[7/05 平台 Stop 精确停点](../_sources/daily-20260705/REVIEW_20261106.md#r3--平台停止后的安全-checkpoint非-day--final)；本次没有重试、借 reader、换浏览器或 API 绕行受限会话 | 受阻 | 最后确认是 Safari 的误入搜索页，正确地址粘贴后工具 Stop、最终 URL 未返回；不推定混元站/全机构材料违规，独立 artifact 不补目录 Coverage |
| SRC-ZAI | 首查 [Research](https://www.zhipuai.cn/zh/research)，当前日期段 8/14→6/16；再读[官方 release notes](https://docs.z.ai/release-notes/new-released) 的 8/18→6/16，均未列 7/25。到目标以下的 6/16 后停止，不按“查看更多”扩扫旧年。[原件](../_sources/daily-20260726/supplement-official-pages-20261114.json)、[release](../_sources/daily-20260726/supplement-official-alternate-entries-20261114.json) | 已检查 | 只对上述研究与模型发布目录片负责 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research) 为 7/31→7/20；[public papers](https://seed.bytedance.com/en/public_papers) 第 1/13 页、1～20/247 已含 8/6→7/23→7/6，最低到 5/26，目标以下停止，不读取后 12 页旧条目。[原件](../_sources/daily-20260726/supplement-official-pages-20261114.json) | 已检查 | 上述可读页没有 7/25 事件，不能外推全机构论文首公开召回 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/) 进入[Research](https://ernie.baidu.com/research/)，当前完整暴露段 11/9、11/5→5/9，经过目标窗口后停止；7/25 定日补检没有确认研究项。[原件](../_sources/daily-20260726/supplement-official-date-slices-20261114.json) | 已检查 | 不把当前暴露段称为所有历史渠道全集 |
| SRC-XIAOMI-MIMO | [首页](https://mimo.xiaomi.com/) Paper 最新 MOPD 6/29；当前 14 个主线 Blog/series 入口及另外具名 Flash safety 页只查日期，iframe 壳跟到官方内页。已读日期为 2025-12、2026-3/18、4月、4/22、4/27、5/30、6/8、6/10、9/22、9/27，无 7/25；材料 R&D 标题属于暂缓 AI for Science，不扩扫。[Blog 路由日期](../_sources/daily-20260726/supplement-mimo-visible-blog-date-checks-20261114.json)、[iframe 原件](../_sources/daily-20260726/supplement-mimo-blog-iframe-date-restoration-20261114.json)、[剩余内页日期](../_sources/daily-20260726/supplement-mimo-inner-dates-20261114.json)、[V2.6 series 内页日期](../_sources/daily-20260726/supplement-mimo-v26-native-date-20261114.json) | 已检查 | 月精度只用于排除整月均窗外的页面，不补造日；不声称全网站版本史已核 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog) 当前可读段 7/31→6/9；[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 转至 Code Research，暴露条目为 9/19～11/5，没有目标日。目标以下即停，未扩扫 GitHub 普通修复。[中文日期](../_sources/daily-20260726/supplement-http-minimax-cn-20261114.json)、[Code 目录](../_sources/daily-20260726/supplement-official-alternate-entries-20261114.json) | 已检查 | 仅所述公开目录片，不把稍后公开的安全/运行时机制倒填本日 |
| SRC-ARXIV | [官方公告日程](https://info.arxiv.org/help/availability.html) 表明周六 BJT 无常规公告；模型/系统/Agent/多模态 4 组自然日主题检索并未获得可靠日级集合。已修复同日起止表单错误并采用原生多 terms OR；正常公告日正控仍空，而无日期 Libra 标题检索有 131 项且含 2607.23250，故不把空响应当无公告。[原生查询](../_sources/daily-20260726/supplement-arxiv-native-or-target-20261114.json)、[身份正控](../_sources/daily-20260726/supplement-arxiv-known-title-positive-20261114.json)、[日期正控](../_sources/daily-20260726/supplement-arxiv-known-announcement-positive-20261114.json) | 受阻 | 7/25 历史公告日级索引缺口隔离；月目录只作可用性线索，未转成全分类逐篇队列，旧 0 桶和日程均不单独授 Coverage |

本次模型、训练/后训练、LLM 推理/GPU/kernel/编译、Agent/RAG/上下文、多模态/World Model/VLA 的实际日期查询与响应保存在 [west](../_sources/daily-20260726/supplement-search-west-20261114.json)、[cn-a](../_sources/daily-20260726/supplement-search-cn-a-20261114.json)、[cn-b](../_sources/daily-20260726/supplement-search-cn-b-20261114.json)、[topic](../_sources/daily-20260726/supplement-topic-search-20261114.json)。搜索返回的宽泛/窗外条目只作线索，不形成逐项关闭队列。没有扫描每周分组，也未触发会议批次、版本机制或其他按需来源的新发现扫描；打开已有具名原件不扩大来源频率。

## 3. 候选与判断

原候选分母为 0，新增已确认落窗候选亦为 0；日期/目录保留项列 §5，不以访问受阻缩减已准入池。没有需要评分的已准入材料，也没有候选可以仅凭摘要改写称为审阅完成。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无候选需要证据审阅。Books 判断为 No Change；本窗没有长期知识增量，也没有待写入的机制结论。

### 2026-11-14 遗漏补充的证据边界

上面的原段含标题连续原样保留，只记录旧处理层。当前依据如下；没有借此宣布未恢复目录没有长期增量。

- [OpenAI incident 原始公告](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) 页首为 **2026-08-26**；正文提及 7/25 的停训/事件时间不等于本日公开。它有具体安全信号，但本次只核身份、原始公开日期，不据此把技术结论倒填 7/25，也不扩读窗外 report/Methods。
- [kimi-code changelog](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/release-notes/changelog.md) 的 0.29.1 为 **7/24**，下一 0.29.2 为 **7/27**。更早版本号和附近的兼容修复不能证明 7/25 有新机制事件；本次不评分、不全读版本史。
- Seed 的 **Sample-Efficient Learning from Agent Experience（7/23）**、百度 Research 的当前跨窗日期片均只支持对应原件的日期排除；不推定全球首次公开，也不据稍后发表的正式目录改写旧论文日期。root 已对这两项和上述两项作首批日期/准入校准。
- MiMo 的 **Diagnosing and Mitigating Tool-Call Repetition in MiMo-V2.6** 是具名纠错/可靠性线索，原页日期 **9/27**，MiMo-V2-Flash safety 页为 **2025-12-22**，本次不把题目中的可靠性含义误当 7/25 的重要修订。两项均留给 reader 检查日期关闭，不扩到无关 Methods。
- arXiv 首轮“同日起止”表单报错、内嵌 OR 查询以及随后失败的公告日正控均保留原件，但没有覆盖权限。具名正控只能定位“标题索引能找见、日期过滤未能恢复”的差异，不能证明服务端为何空、论文撤回或公开日期重归属。

本次 Books 为 **No Change**：没有证据合格且确定落窗的新增命题需要比较或写入唯一 owner；这不是将未知材料标为“已有覆盖”，也不是制造 gap 后再排队。没有本次 Books 写位或 POST，不更动运行前已有书稿差异。

## 5. 缺口与下一步

普通可执行待办：无。作者的有界来源恢复、必要纠正与 root 独立日级复核已完成，不自领下一日。

以下三类为**本窗终态保留项**，不是 Coverage/Evidence/Books 通过；**均不用于正面证据、不进入 Books、不支撑“无遗漏”、性能或安全保证**。原件以后到达时只重开指定片，不阻塞本次安全终态：

1. **Hunyuan 7/25 Research 历史目录片**：缺合法可读的目标目录。7/05 平台 Stop 的最终 URL 未知；本次不重试或绕行该受限会话，不推及全机构禁令。重开条件是平台明确恢复合规访问，或收到可验证的独立历史目录原件；独立单篇 artifact 可核身份/内容，但不能补目录覆盖。重开位置仅本日该来源行。
2. **arXiv 7/25 公告日级索引**：正常公告日期正控也为空，旧月表/提交时间/created 不补缺。可接受该日可验证的官方公告列表，或恢复后的公告日期检索先通过现有具名正控再做本日主题查询；无常规周六公告只是限定，不是填平缺口。若具体论文原件到达，只核其精确身份、版本及当前合同允许的日期联合约束。
3. **Google publications 目标历史日期精度**：缺年级论文目录到日级公开事件的依据；两份已读 Google feed 不扩大为论文目录全量。可接受官方日级目录、明确同期发布页或可复查的归属组合；只恢复本日相关来源/材料，不无界搜索全站。Anthropic 的 July News 不能补独立 Research 日片，现有混合字段的有界核查已完成；91/209 不同计数口径不独立构造材料请求或外阻。Qwen 旧配置、Moonshot 旧 Blog 的局限分别已由原生 v2 索引和新 Kimi Research 目录恢复，不保留虚假外阻。

日期不确定或中心主张争议：没有已准入候选的中心主张待裁决；上述为发现/日期覆盖缺口，未用降分、改为仅报告或删除候选伪装关闭。窗外具名线索只记录其真实日期，不在本次推进其报告或 Books。

## 6. 复核

复核者：`/root`（本次唯一非作者；作者 `/root/jul26_supp_author_nov14`）
结论：通过

首批校准已由 root 实际核验 OpenAI incident 8/26、kimi-code 7/24→7/27、Seed 7/23→8/6 与 ERNIE 当前跨窗目录片；限定为具名原件/日期关闭，不授全机构召回。root 指出内嵌 OR 的空响应不能证明查询正确后，作者补做原生 OR、正常日与 Libra 具名正控并撤回来源零命中覆盖断言；前表单错误和解析失败均未计覆盖。root 又指出 Qwen 原生 v2 索引、Kimi 新 Research 目录仍是普通可做，作者实际恢复后移除旧入口造成的虚假外阻，并核清 Anthropic 91 条为混合 research/news 字段。

root 已独读 Qwen 40 项日期字段/实际前端调用、Kimi 新目录 7/16→10/24、Anthropic 69 research + 22 news 与唯一 `publishedOn` 成功原件，且核过 MiMo 路由/series、具名纠错 9/27、Flash safety 2025-12 及 iframe 月精度日期关闭；没有要求对窗外材料重读 Methods。其余来源原件与停止边界按来源/日期/排除理由分层核查，全部 0 个拟入选项及具名纠错/安全排除均在复核范围，不把未读旧年 Methods 称为全量验证。[本日独立复核 R4](../_sources/daily-20260726/REVIEW_20261114.md#r4-修后来源与日级语义验收)已对修后 Source 行、结论/缺口/复核、原段保护及本日实际写入通过日级语义验收；本次不新增第三审，不以作者机器检查代替独立判断。

作者机器检查：`python3 scripts/validate_research.py --report papers/2026/07/26/README.md` 通过（1 份 V3）；本地链接缺失 0，六个一级报告部分，baseline 原 §4 含标题连续精确出现 1 次；本日范围 `git diff --check` 通过。机器结果不替代语义复核。没有新增 Books 改动，因此没有可宣称的本次 PRE/POST 完成项。
