# 03-15 机构原始入口与本窗停点

仅复算 2025-03-14 北京自然日。目录只能定位；同家族有正文和后挂 arXiv 时只记同一事件。

## 已取可判切片

- OpenAI：[03-16 Research Index 原档](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)实取 241,025 bytes，列表最晚所读研究卡是 03-10（推理监测）；[官方 News RSS](https://openai.com/news/rss.xml)解析 1,434 个有时区项，本窗只命中 [公司声明](https://openai.com/index/court-rejects-elon/)（北京 17:00）。原文只讨论公司法律/治理，不给本项目模型或系统机制，排除；邻近技术卡 03-11 Agent 工具、03-20 音频 API 不归本日。
- Anthropic：[03-14 Research 原档](https://web.archive.org/web/20250314092355id_/https://www.anthropic.com/research)、[04-04 News 原档](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/news)、[03-15 Engineering 原档](https://web.archive.org/web/20250315011023id_/https://www.anthropic.com/engineering)解压正文分别 343,893 / 578,080 / 230,412 bytes。解析嵌入的明确 `publishedOn` 值分别有 32 / 78 / 2 个不同时间；仅 Research、News 各命中一项，Engineering 切片无 3 月日期。不将上述数量当全站条目数。
- Qwen：[官方 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)读取 dated 卡，03-06 QwQ-32B 与 03-24 Qwen2.5-VL-32B 夹本窗，无 03-14 发布卡。仅限该切片。
- DeepSeek：[官方 API 变更表](https://api-docs.deepseek.com/updates/)见 01-20 R1、03-24 V3；[官方 Open Infra 的 202502OpenSourceWeek](https://github.com/deepseek-ai/open-infra-index/tree/main/202502OpenSourceWeek)实核已有系统概览入口，不把普通 Git 活动或之后的登记视作新公开。限官方变更和具名项目入口。
- Moonshot：[Kimi 开放平台 Blog](https://platform.kimi.com/blog)实际 dated 卡 03-03 到 04-07 之间无条目；限平台发布流，具名训练/推理原件仍可定点补。

## Anthropic 两项具名命中，交非作者校准

| 事件与窗内依据 | 作者准入边界 | 暂定分档与 owner |
| --- | --- | --- |
| [Auditing language models for hidden objectives](https://www.anthropic.com/research/auditing-hidden-objectives)：Research 原档 `publishedOn=2025-03-13T16:00:00.000Z` 即北京 03-14 00:00，页面显示当地 03-13；原档卡已指向[当时的官方 PDF](https://assets.anthropic.com/m/317564659027fb33/original/Auditing-Language-Models-for-Hidden-Objectives.pdf)，实取重定向资产的 63 页完整报告，题名作者与 [arXiv 同家族](https://arxiv.org/abs/2503.10965)相符。arXiv 提交 03-14 00:21:15Z 晚于机构卡所示时间，不能替代机构正文归属。 | 只取防守审计：组织已知真值但对调查者盲化的测试、按访问权限分开比较支撑线索，区分找出行为和解释成因。原文为刻意构造的受控模型，不推广为自然模型的部署安全证明；不复写诱导或规避的方法。 | 2 + 2 + 3 = 7，沿 Ch66 评价证据和 Ch72 审计边界比差；安全相关只深入审计设计、负结果与证据权限。 |
| [Token-saving updates on the Anthropic API](https://www.anthropic.com/news/token-saving-updates)：News 原档 `publishedOn=2025-03-13T16:24:00.000Z` 即北京 03-14 00:24，现官文重定向到同名正文。 | 暂只取 Claude 3.7 Sonnet Anthropic API 可执行策略的差额：命中提示缓存的 read token 不占 ITPM、OTPM 保持不变；设置断点后自动匹配此前最长缓存前缀。另列工具输出压缩及文档编辑，但不因本篇重计可能更早的 beta，不采用宣传百分比。 | 2 + 2 + 2 = 6，先核 release 早侧与模型/渠道范围，比 Ch62 配额和 Ch45 缓存 owner；不由配额收益推出 GPU 性能、SLO 或租户公平。 |

## 其他机构的检查范围

- Google：实取 [DeepMind Publications 03-11](https://web.archive.org/web/20250311202506id_/https://deepmind.google/research/publications/)及 [03-21](https://web.archive.org/web/20250321002611id_/https://deepmind.google/research/publications/)历史首屏（121,226 / 121,217 bytes），后侧唯一新增 publication ID 为 [157741 Gemini Embedding](https://deepmind.google/research/publications/157741/)，不把之前正文重计。实核 [03 月官方 Blog](https://research.google/blog/2025/03/)的 03-06 与 03-18/20/21 前后界；[DiLoCo 页面](https://research.google/pubs/communication-efficient-language-model-training-scales-reliably-and-robustly-scaling-laws-for-diloco/)与 CS #80 同家族。另一路 Google Research [03-12](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)与 [03-16](https://web.archive.org/web/20250316131728id_/https://research.google/pubs/) Publications 只有各 15 卡的轮换首页，不构成 03-14 日期级列表；InstructPipe 管线主体已见 [2023 arXiv](https://arxiv.org/abs/2312.09672)，企业软件评价框架的[原题摘](https://research.google/pubs/a-strategic-framework-for-ai-product-development-and-evaluation-in-enterprise-software/)不给本项目相关的技术差额。**取不到日级 Publications 切片，单列受阻**，不撤销前述三块已核证据。只凭覆盖 03-14 的日期级目录/分页原档或可定位该日的官方具名正文重开。
- Meta：[FAIR Publications 第 9 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)见有日期的 03-13 Subobject、03-17 reWordBench；[03-14](https://web.archive.org/web/20250314032353id_/https://ai.meta.com/blog/)及 [03-18](https://web.archive.org/web/20250318083854id_/https://ai.meta.com/blog/)官方 Blog 首屏所见最近列表日期同为 03-12 Smartly，不是本窗新增；[技能缩放 New #202 v1](https://arxiv.org/html/2503.10061v1)的 Meta/UW 署名与原榜同核，不重复建机构条。
- Seed：[官方历史 Research 04-27 原档](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)读取内嵌 16 个不同 `PublishDate` 字段，窗内 `1741881600000` 指 ClassDiffusion 家族。主协调另实读复算[论文目录](https://seed.bytedance.com/en/public_papers) `article_type=1/page_token=20`：北京 03-14 两条，ID 225 为 ClassDiffusion（目录不指定当日版本；只保原榜 #613 v2 的差额），ID 2143 为拓扑绝缘体，属暂缓的 AI for Science，范围排除。[Blog `type=2` 切片](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&page_token=0&count=20)本窗无。作者此前仅出分页字段的响应不作正面证据；本窗停在主协调核到的论文页、原档 Research 与 Blog 切片，不扩扫全库。
- MiMo：[小米 2025 Q1 业绩公告](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700617_c.pdf#page=3)明示 2025 年 4 月才推出 Xiaomi MiMo、其首支开源推理大模型；[官方开源时间轴](https://tech.mi.com/opensource)同标 4 月。MiMo 来源在本窗不适用。[模型对象](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) `createdAt=2025-04-29T23:48:55.000Z` 只证后置登记，不能替代首发时刻或对小米其他技术渠道作零命中结论。

## 有限历史入口

- Z.ai：现行 [Research](https://www.zhipuai.cn/zh/research)、[Release notes](https://docs.z.ai/release-notes/new-released)、[官方里程碑](https://www.zhipuai.cn/en/about)实取；Archive 对 2025-03-15 仅返 [2026-06-28 Research](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)，实际首屏不能夹本窗。里程碑的 AutoGLM Rumination 只给月份。缺本窗可读历史目录或有明确日级证据的技术正文，不以月标签补日期。
- ERNIE：[2025-06-30 技术博客历史档](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)是日期回退查询返回的最近档，只及后期开源；[百度署名的 4.5/X1 发布](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)日标 03-16，非本窗。缺独立历史技术目录。
- MiniMax：[官方 Blog](https://www.minimax.io/blog)和 Archive 最近的 [2026-06-01 同页](https://web.archive.org/web/20260601015052id_/https://www.minimax.io/blog)实际响应不覆盖 2025-03-14，已查 [MiniMax-01 官方仓库发布材料](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL)与 [M1 官文](https://www.minimax.io/news/minimaxm1)作前后具名边界。缺 03 月 Research 原始目录，不以晚版覆盖推零命中。

## 整日来源停点

- 到期 Daily 来源均在[日报 §2](../../15/README.md#2-来源覆盖)有实际范围或处置。OpenAI 停在 03-16 原档加按窗复算的 RSS；Anthropic 停在三类日期原档与确实命中的两份原件；Meta 停在 FAIR 第 9 页、两份 Blog 首屏及具名 #587；Qwen、DeepSeek、Kimi 停在记录中的官方前后边界和具名入口。各切片均不推成全站覆盖。
- Google 已核 DeepMind、月 Blog 和同核 DiLoCo；仅 Research Publications 轮换首页缺当窗日期级切片。Seed 停在论文页 20、Research 历史档与博客有日期切片；ID 2143 保范围排除。MiMo 以 4 月官方首发资料界定 3 月不适用。
- 终态保留只隔离 Google Research Publications 子入口、Z.ai、ERNIE、MiniMax 的实际历史缺口，以及 #325 的日期冲突；它们不用于正面证据、Books 或无遗漏断言。各源仅按上文所列具名原件、日期级正文或目录定点重开。混元用户停查，未访问、无重试，除非用户解锁。没有从本窗已核材料发现另需追的会议正式发布、重要协议或实现事件；Weekly 与 Catchup 不执行。
