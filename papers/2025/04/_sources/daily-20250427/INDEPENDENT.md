# 2025-04-27：非作者定点验收

复核者：主会话（非本日报作者）。只核北京时间 04-26。本节实际复核后作者须按下面三处同步 canonical；在看到同步版本前不签日级通过。

- **arXiv 公告无目标常规榜成立。** 独立拆四个 [历史原件](DISCOVERY.md#arxiv-原榜)的 `dt a[title="Abstract"]`，周五/周六/周日的页头均 Friday 25、663 个 ID，序列 SHA-256 均 `2f573c1835d0d528f785dfa060b11c4db0fa7e76039b2d09c615c791ae38c0ad`；Monday 28 的实榜切换为 648 个 ID 与另一 SHA。北京时间周六的规则和实际周末榜一致，不扫 663 个已出窗 ID，不用 Catchup。
- **Kimi-Audio：首公开日无法在 04-25/04-26 两种一手日期间定点收敛，留本窗终态；没有可独立入选的新制品差额。** [Moonshot Research 实际卡](https://www.kimi.com/en/blog/)标 `2025-04-26` 并直链仓库，但[首版同族 README](https://github.com/MoonshotAI/Kimi-Audio/blob/ecd710b69060868fb0d9018239211708451eeba4/README.md)把同报告/模型标 04-25，没有时区。实际 [PDF 同期档](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf)与固定仓 PDF 同 SHA-256 `8928bbfc59d21811a2ecdbaabe277763973aa3ff761682efb8c614bc6fc77666`，证明北京 04-26 00:45:01 前可读；公共 issue 在更晚、PublicEvent 更晚于实际快照，均不能作早界。独立抽取 PDF 文本与 Monday v1 比，10,944/10,949 个词只差单位字母大小写和新 arXiv 标戳；博客卡、仓库报告及 arXiv 是同核心，不把第三次传播记重要修订。HF/仓 logo 和链接修改不是技术变化。只在取得能排除 04-25 或确定它的同期具名正式发帖、可复查官方源时标或成功公开档后重开日期；不改现有候选归属。不作正面证据或 Books。
- **实审来源与代表排除。** [小米官仓](https://github.com/XiaomiMiMo/MiMo)创建字段不是已有可用工件，以相邻最早主线内容为边界；Google 的 From Few to Many 旧同核心与后入会不重录；ICLR 日程只证会期，四份 OpenReview 验证页与 API 限制不得重试或外推零，现无可独立新正文证据。核 [OpenAI RSS](https://openai.com/news/rss.xml)、Anthropic 三历史页、Qwen 两近邻，限各实际入口。另独立复算 [Seed 论文 API token40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=40)实际 raw 19 行，04-25 ShadowKV 后直接跨到 05-02 另一领域条目；[Blog token0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0) 17 行，04-23 至下一条五月以后，均无 04-26 实卡。这比精选页无命中更强，只限实收的日期查找。
- **要求作者同步。** ① Kimi 由普通待办改为上述日期终态（不入候选／Books，不允许称毫无技术）；② Google Research Pubs 如仍只有首页/年级筛选，则标受阻并列独立历史缺口，别把深查的具名 Qwen 等理由混入；③ Seed 增补已经复算的两种 API 实据而非只把限定精选当范围完整。混元按用户暂停不访问。若上述同步无新矛盾，可在没有确定候选的情况下通过日级，等我回核实际稿。

## 整日独立验收

复核者：主会话（非作者）。

结论：通过

终验回读实际 [4 月 27 日日报](../../27/README.md)与原件记录，三项修正全部反映在结论、来源和 §5：Kimi 终态不入表/书，Google Pubs 单入口受阻，Seed 两页真实内容止在目标窗之外。实际候选为零且无 Books 待写。OpenReview 及各外部源仍限相应范围，分开用户停查与材料缺失，提交/捕获/关闭窗口不混用，也不由缺资料作无遗漏断言。机器 V3 与范围内 `git diff --check` 通过，仅辅助结构复核，正文状态由协调同步。
