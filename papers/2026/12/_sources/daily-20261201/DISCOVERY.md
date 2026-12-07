# 2026-12-01 Daily：11 月 30 日窗口的检索边界

按北京时间 2026-11-30 自然日，检查于次日 09:04 开始。本文补充停止依据；正文保留每个必查来源的实际结果。

## arXiv 批次和去重

[感恩节调度原件](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)把受影响批次放在美东 11-29 20:00（北京时间 11-30 09:00）；[arXiv 可用性说明](https://info.arxiv.org/help/availability.html)区分提交截点与公告，不按编号或提交日推首公开。以 11-30 的官方 catchup/公告分组为目录锚点；抽核原件与 `arxiv.content` 的可发现记录，后者只作关联证据。例如 [2611.36826 登记](https://api.datacite.org/dois/10.48550/arxiv.2611.36826)与 [2611.37869 登记](https://api.datacite.org/dois/10.48550/arxiv.2611.37869)均在北京时间当天。

- [CL](https://arxiv.org/catchup/cs.CL/2026-11-30)、[LG](https://arxiv.org/catchup/cs.LG/2026-11-30)、[AI](https://arxiv.org/catchup/cs.AI/2026-11-30)、[IR](https://arxiv.org/catchup/cs.IR/2026-11-30)：New / Cross / Replacement 位置分别为 119/69/114、218/176/241、176/234/246、21/10/17。重点查模型训练与蒸馏、Agent 状态、长上下文以及可改变决策的测量。跨分类、平台同步和版本均按家族归并；区分仅标题排除、相关题摘筛选与入选后的原件审阅。
- [DC](https://arxiv.org/catchup/cs.DC/2026-11-30)、[CV](https://arxiv.org/catchup/cs.CV/2026-11-30)、[RO](https://arxiv.org/catchup/cs.RO/2026-11-30)、[AR](https://arxiv.org/catchup/cs.AR/2026-11-30)、[PL](https://arxiv.org/catchup/cs.PL/2026-11-30)、[OS](https://arxiv.org/catchup/cs.OS/2026-11-30)、[PF](https://arxiv.org/catchup/cs.PF/2026-11-30)、[MA](https://arxiv.org/catchup/cs.MA/2026-11-30)：见[系统侧主题范围、各分组截至和精确证据](./ARXIV_SYSTEMS.md)。OS 目录实际为 2 条 New、3 条 Cross，而非零；另一个入口的空响应不作覆盖凭据。

上述分组数有重合、既有家族与宽主题，既不合计为当日新论文，也不宣称全量逐项题摘。与项目无关的任务应用和历史重复不送全文队列；修订只沿纠错/设计变化的具体线索查新原件。撤稿未进入候选。

独立复核对齐两个官方入口：CL 的 catchup 多一篇临床 rubric 修订，CV 多一篇 MRI 交叉项，均不在项目范围；OS 的 catchup 为空而当天 `/new` 有 2 New/3 Cross。实际按后者继续检查，核 Ambar 的 AR 交叉记录与同日身份；其它条目按 Agent 控制边界、普通 Linux/嵌入式系统及非基础模型函数调度区分。不用错误入口的空列表代替主题覆盖。其余九类分组 ID 一致。

## 补检、机构与工程边界

- 日期补检仅读首批结果：`"November 30, 2026" (AI systems OR agent OR LLM) research`，`"2026-11-30" LLM release GitHub serving training`，另点查实际影响任务评价的 METR。原件和作者窗口可复核后才使用，聚合结果不作发表日期或内部机制。DeepSeek 主站脚本取得不到完整研究目录，官方可见新闻切片和 API 变更页分别检查，不把分站的空结果扩大为全机构断言。
- Google Research 按 11 月目录看 11-30 至较早研究卡，机构出版年表不是日级列表；当天气候建模卡属于暂停领域。Meta 主站可读的近端研究卡是 11-09、11-06，FAIR 旧入口不可用。Qwen 官网与公开研究卡、Cloud 变更和精确 Code tags 各按自身可支持的边界；缺正式逐日研究列表的入口不记零。约定停查的来源/材料不访问。
- Qwen 只沿昨日 `c66e3b5a`、正式 `v0.29.1` 和随后 `d038c00f` 具名发行检查。Kimi Desktop 仅核两枚同日 canary 及相邻提交，不由 tag 推公开 CDN 分发。METR 只点查[本窗确切文章](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)，不替代或提前执行 Weekly 来源扫描。
