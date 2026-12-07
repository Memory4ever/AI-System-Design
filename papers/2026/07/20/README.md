# Daily Research — 2026-07-20

**规范：** V3
**窗口：** 2026-07-19T09:00:00+08:00 ～ 2026-07-20T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-14T06:58:27+08:00
**窗口说明：** 用户授权仅补既有 Daily 的遗漏，保留原小时窗、候选完整行、原日期评分和整个原 §4；旧材料只作去重，不搬移归属。
**补充窗口：** 2026-07-19 ～ 2026-07-19
**冻结候选日期：** [本轮启动原稿](../_sources/daily-20260720/baseline-before-supplement-20261114.md)

## 1. 结论

本轮只补 07-19 北京时间自然日，保留原报告 5 个候选及有效证据。已检查的官方日期与有限来源切片中，尚无确定属于补充窗口的新增候选；不是全渠道零发布或无遗漏。原稿的 357 条身份、62 项旧队列和后续恢复包属于不同历史版本，均不成为本轮逐项待审队列，也不据旧标签重评候选。

arXiv 常规公告在本补充日没有对应批次：美东周五、周六不公告，下一次美东周日 20:00 对应北京时间 07-20 08:00。它不证明作者其他渠道未发布，也不改变原五项的保留日期。Qwen 的目录 `extra.date` 与正文公开字段确有差异，已定点抽取当前返回 40 个身份的 `datePublished` 与 `article:published_time`，其中没有 07-19；只据字段层判断日期，不把 40 篇变成全文审阅任务。

本轮新增评分 0、Books 写入 0；旧五项的既有处置保留。来源历史子段与混元目录平台 Stop 明确隔离，不授正面覆盖、证据或 Books 采用；普通研究工作0，root已完成独立来源与日级复核并通过。详见[本日补查依据](../_sources/daily-20260720/SUPPLEMENT_20261114.md)。

## 2. 来源覆盖

以下为本轮新增自然日的实际检查；撤销旧稿以“登记较晚”代替历史检查的理由。当前目录的有限可见段不等于历史全量，具体未恢复段在 §5 隔离。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research/Index 首屏不足后补[官方完整 News RSS](https://openai.com/news/rss.xml)，1386身份只作日期导航，Jul20 10:00GMT→Jul17 10:00GMT跨补窗，BJT Jul19无条目；[RSS字段](../_sources/daily-20260720/SUP_OPENAI_RSS_DATES_20261114.json)。Misalignment中Jul19是incident、first posted Nov10，不纳本日 | 已检查 | 只授当前官方RSS及已查目录范围，不证明删除/未收录历史；Publication首屏403不再冒整源受阻 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 69个序列化title/date对不足后，实际沿链接检查Alignment、Engineering、Frontier Red Team、Interpretability、Economics与Societal六列表，各到目标日前：Aug28→Jul8、Oct13→May25、Jul24→Jul9、最新Jul6、Aug12→Jul14、Aug26→Jul13，未见Jul19 | 已检查 | 停于各列表首批跨窗处，非209篇全文或所有team外历史；AI for Science暂缓，删除/未索引历史不保证 |
| SRC-GOOGLE-AI | [Google Research七月Blog](https://research.google/blog/2026/07/)一页六项Jul22→15；DeepMind Blog p2定点日期Jul21/16/14，沿Research实际到[Publications](https://deepmind.google/research/publications/)p1/9、268目录的当前30项日期段，Jul28→Jul15跨窗；[Google Pubs](https://research.google/pubs/?year=2026)受限 | 受阻 | DeepMind目标目录段已查，不再列其未请求缺口；Google独立Pubs历史段仍未恢复，不能由Blog代证 |
| SRC-META-AI | [Blog p1](https://ai.meta.com/blog/?page=1)可见 Jul27/21/9/7 后至六月；Research 主入口空解析、[Publications](https://ai.meta.com/research/publications/)显示不可用；日期域检 | 受阻 | 当前 Blog 可见段不等于 FAIR 论文历史段；未恢复的 Publication 不记零命中 |
| SRC-QWEN | [原入口](https://qwenlm.github.io/)跳转新站；新站动态壳经公开前端指向的只读 retrieval 恢复 40 当前身份，仅检查正文公开日期字段；Image3.0 正文 Jul16、extra Jul21。见[字段原片段](../_sources/daily-20260720/SUP_QWEN_BODY_DATES_20261114.json) | 已检查 | 仅当前响应；extra 不是 first-public，删除/未返回文章历史不作保证 |
| SRC-DEEPSEEK | [官方动态/研究索引](https://www.deepseek.com/news/)可见 Jun24 研究及 Sep10/Apr24 动态；[更新日志](https://api-docs.deepseek.com/updates/)日期序列 Jul31→Apr24；停止于跨窗相邻项，未见本日事件 | 已检查 | 当前官方可见段，不证明删除史或所有未索引早稿 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)只显示到 2025；沿[官方主页](https://www.moonshot.ai/) Research 到[Kimi Blog](https://www.kimi.ai/blog/)，当前单页 K3/PerceptionBench Jul16，上一 Oct24、下一 Apr20，未见 Jul19 | 已检查 | 不把旧 Platform 目录无 2026 当零发布；当前 Research 列表不证明删除史 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)“全部”目录继承已发生的 CUA 平台 Stop；本轮未访问该会话、未开其他浏览器/API，也未请他人绕行 | 受阻 | 该目录的 Jul19 历史片精确隔离；不从其他正常来源推定其没有事件 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) web 超时后用压缩响应恢复可读 HTML；可见日期序列 Aug14→Jun16，抽取16当前文章身份 createAt/显示日期；[Release](https://docs.z.ai/release-notes/new-released) Aug18→Jun16。见[原字段](../_sources/daily-20260720/SUP_ZAI_RECORDS_20261114.json) | 已检查 | createAt 与显示日期各保原角色；当前目录段不代证删除、未显示或站外历史论文 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research) Jul20→Jul7；[论文 p1](https://seed.bytedance.com/en/public_papers)按新至旧，1–20/247、p1/13，Jul23→Jul6 跨窗，停止于该页；未见 Jul19 | 已检查 | 只查目标历史段与相关标题，不把247篇变成题摘队列，不保证删除史 |
| SRC-BAIDU-ERNIE | [Blog 入口](https://ernie.baidu.com/blog/zh/)进入[Research](https://ernie.baidu.com/research/)，All 当前显示日期 Nov5→May9 跨窗，后续至2025；未见 Jul19，停止于该可见段 | 已检查 | View more 及未展示/删除历史不作全量断言；空筛选提示不当零命中依据 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)Paper八项最新Jun29；沿主index实际导入router4752→home async9712/8557，确认More为静态数组展开。15个Blog标题中1个材料研发应用按暂缓范围关闭，余14官方route仅核日期头；V2.6 iframe实际到article.html得Sep22，其余头为Sep27/Jun10/Jun8/May30/四月/三月/2025十二月，均非Jul19。见[日期头](../_sources/daily-20260720/SUP_MIMO_EVENT_HEADERS_20261114.json)和[route字段](../_sources/daily-20260720/SUP_MIMO_BLOG_DATES_20261114.json) | 已检查 | 当前More数组与可见路线已查，不保证已删/未列历史；不把iframe示例/试用结束日误作发布，不读窗外Methods |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)当前列表 Jul31→Jun9已查；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)当前目录最早Sep19，未见Jul19；日期域检 | 已检查 | 主双语Blog已查不代表Agent旧Jul19目录历史片已恢复；后者在§5精确隔离，不因当前最早日期较晚写不适用 |
| SRC-ARXIV | [当前公告规则](https://info.arxiv.org/help/availability.html)及[历史适用版本](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)确认本BJT周日无常规公告批次；主题/date API start0/max5只作提交日期线索，不能用published字段代公告日，也不把113匹配变队列 | 已检查 | 日程不证明作者其他渠道无早稿；API检索不授实际公开日期或113项已筛；无本日常规列表可变逐项队列 |

来源原始日期片段及查询/停止点见[补查依据](../_sources/daily-20260720/SUPPLEMENT_20261114.md)。本轮没有确定落窗的新材料进入贡献初筛，因此没有以“局部实验”“Books已有主题”或宽关键词拒绝新候选，也没有新撤回版本进入评分。未扫描每周来源，未出现需要新增发现扫描的按需来源触发。

## 3. 候选与判断

评分依次为 Design Delta + System Reach + Durability；7～9 分深入审阅，5～6 分标准审阅。

以下五行按授权完整保留原稿，不把 Jul20 事件搬进 Jul19；本轮新增候选0、评分0。原 §4 从标题至末段连续保留，其完成/收益/Books 叙述只归属旧稿及旧证据，不表示本轮重新复现或再次写书。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](https://arxiv.org/html/2607.15456v1) | 2026-07-20T08:00:00+08:00 | `INFER-KV-CACHE`；3 + 3 + 2 = 8 | 深入完成 | 整合：INFER-KV-CACHE，[目标章](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Think at 5 Hz, Act at 20 Hz: Asynchronous Fast-Slow Vision-Language-Action Inference for Closed-Loop Driving](https://arxiv.org/html/2607.15621v1) | 2026-07-20T08:00:00+08:00 | `MULTIMODAL-EMBODIED-VLA`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [ContinuityBench: A Benchmark and Systems Study of Stateful Failover in Multi-Provider LLM Routing](https://arxiv.org/html/2607.15899v1) | 2026-07-20T08:00:00+08:00 | `PLATFORM-GATEWAY`；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-GATEWAY，[目标章](../../../../books/part-06-ai-infrastructure/62-gateway.md) |
| [Every Microsecond Matters: Achieving Near Speed-of-Light Latency in GPU Collectives](https://arxiv.org/html/2607.16100v1) | 2026-07-20T08:00:00+08:00 | `INFER-TENSORRT-LLM`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[目标章](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已有 latency floor、barrier 与 failure contract |
| [PagedWeight: Efficient MoE LLM Serving with Dynamic Quality-Aware Weight Quantization](https://arxiv.org/html/2607.16184v1) | 2026-07-20T08:00:00+08:00 | `INFER-GPU-MEMORY`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[目标章](../../../../books/part-05-inference-system/54-gpu-memory.md) 已有 bit-plane、desired/committed precision 与 KV pressure 正文 |

## 4. 证据与知识整合

### [Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](https://arxiv.org/html/2607.15456v1)

**机制。** 权重共享的 looped Transformer 不增参数，却为每次迭代生成不同 K/V；保存全部 loop state 使 memory 随推理深度增长，简单复用最后一轮又丢掉 loop-specific 信息。Looped Latent Attention 存低维 K/V latent，读取时按 loop 重建。

**证据边界。** 在论文模型、cache budget 与任务上，per-head codec 优于 head-axis MLA、跨层共享、KV 量化和 final-loop reuse，支持“跨 loop 状态低秩但不能坍缩为单一状态”。未证明相同秩/误差边界适用于普通 Transformer、所有长度或生产并发。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.15456v1#A5 — Appendix E Design-ablation detail; https://arxiv.org/html/2607.15456v1#S5.SS0.SSS0.Px5 — Design ablations.。Evaluation：https://arxiv.org/html/2607.15456v1#A1 — Appendix A Experimental details; https://arxiv.org/html/2607.15456v1#A1.SS0.SSS0.Px4 — Evaluation suite and protocols.。Limitations / counterevidence：https://arxiv.org/html/2607.15456v1#S8 — 8 Discussion; https://arxiv.org/html/2607.15456v1#S9 — 9 Conclusion。

**Trade-off。** 压缩降低 footprint，却增加重建 compute、codec 校准和近似误差；loop 差异大时需升 rank 或保留原 K/V。

**Books：已整合。** `INFER-KV-CACHE` 的误差预算主线已将 cross-loop reuse 限定在受校准的 latent 共享：loop/iteration identity 与读出误差共同决定能否提交旧状态，越界时回退 FullCache/重算。

### [Think at 5 Hz, Act at 20 Hz: Asynchronous Fast-Slow Vision-Language-Action Inference for Closed-Loop Driving](https://arxiv.org/html/2607.15621v1)

**机制。** 大模型语义推理可低频刷新，底层控制却需高频反应；同一模型承担两种时钟会阻塞控制。论文将慢速语义/轨迹更新与快速动作控制解耦，后者以固定成本消费最近高层状态。

**证据边界。** 作者在 driving workload 和单张消费 GPU 上报告 waypoint error 降低与约 32ms/tick。未证明 open-loop error 等于道路安全，也未覆盖传感延迟、状态过期和极端场景。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.15621v1#S3 — 3 Method。Evaluation：https://arxiv.org/html/2607.15621v1#S4 — 4 Experiments; https://arxiv.org/html/2607.15621v1#S4.SS6 — 4.6 Ablations。Limitations / counterevidence：https://arxiv.org/html/2607.15621v1#S5 — 5 Conclusion。

**Trade-off。** 快慢分层提高频率，却新增 plan version/freshness 与切换瞬态；过期时应减小 action horizon 或回退安全控制。

**Books：仅报告。**`MULTIMODAL-EMBODIED-VLA` 已有 fast/slow 与 freshness contract；这是 driving-specific 实例。

### [ContinuityBench: A Benchmark and Systems Study of Stateful Failover in Multi-Provider LLM Routing](https://arxiv.org/html/2607.15899v1)

**机制。** 多供应商 failover 若只重发当前请求，备端不拥有原对话、工具与策略状态，HTTP 成功仍会语义断链。论文用 history-forwarding proxy 显式转移 conversation state，并以 context preservation 衡量切换。

**证据边界。** 750 次论文设定的 failover 中，stateful proxy 报告 99.20% preservation，stateless baseline 近零。结果依赖作者对话集和 LLM judge；未证明 tool state、provider policy、隐私许可或长历史截断时无损迁移。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.15899v1#S3 — 3 System Design; https://arxiv.org/html/2607.15899v1#A1 — Appendix A LLM Judge System Prompt。Evaluation：https://arxiv.org/html/2607.15899v1#A2 — Appendix B Extended Results: Per-Run CPR Stability; https://arxiv.org/html/2607.15899v1#S2.SS2 — 2.2 LLM Evaluation and LLM-as-Judge。Limitations / counterevidence：https://arxiv.org/html/2607.15899v1#S6 — 6 Discussion and Systems Failure Modes; https://arxiv.org/html/2607.15899v1#S7 — 7 Limitations。

**Trade-off。** 状态转移提高连续性，却增加数据暴露、token、schema 兼容和重复副作用风险；不可迁移时应显式降级而非假装透明。

**Books：已整合。** `PLATFORM-GATEWAY` 的 “Stateful Failover” 正文已把 conversation、tool、policy 与 provider-specific serialization 纳入可迁移状态和授权边界；不兼容时拒绝透明切换、显式重建 Context 或要求用户确认。

### [Every Microsecond Matters: Achieving Near Speed-of-Light Latency in GPU Collectives](https://arxiv.org/html/2607.16100v1)

**机制。** Decode 每 token 触发多个小 collective；payload 小时固定同步/barrier 开销主导，峰值带宽优化无效。论文以 barrier-free protocol 和低延迟 API 减少启动协调，使控制流接近互联传播下界。

**证据边界。** 微基准在论文硬件/消息范围将延迟压到其 speed-of-light 下界的 7% 内，支持固定协议开销是瓶颈。未证明端到端吞吐或 tail latency 同比改善，也未覆盖跨拓扑拥塞与故障。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16100v1#S4 — IV Designing Barrier-Free Collectives; https://arxiv.org/html/2607.16100v1#S5 — V Low-Latency API Design。Evaluation：https://arxiv.org/html/2607.16100v1#S7 — VII Microbenchmarks; https://arxiv.org/html/2607.16100v1#S7.SS1 — VII-A Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.16100v1#S10 — X Conclusion; https://arxiv.org/html/2607.16100v1#S9 — IX Related Work and Discussion。

**Trade-off。** 去 barrier 降延迟，却把 ordering、progress 与错误处理交给协议/调用者；复杂 collective 或强同步需求下成熟路径仍合理。

**Books：已有覆盖。** `INFER-TENSORRT-LLM` 已明确小 payload Decode 的固定同步成本可主导、barrier-free path 必须承担 ordering/progress/failure contract，并保留常规 collective 回退；本材料只增加硬件受限实证。

### [PagedWeight: Efficient MoE LLM Serving with Dynamic Quality-Aware Weight Quantization](https://arxiv.org/html/2607.16184v1)

**机制。** MoE expert weights 与 KV cache 争用 HBM；静态量化把质量损失固定在 artifact 上，无法随 KV 压力变化。PagedWeight 把 expert weight 组织为可切换精度页，以 desired precision 控制计划，以 committed precision 表示 kernel 可消费状态。

**证据边界。** 作者在所测 MoE/硬件上报告最高 72% memory 节省、1.94× throughput 和同预算质量改善；均为配置绑定结果。未证明 prompt-wise sensitivity 可稳定预测，也未覆盖所有格式、并发/SLO 或频繁切换抖动。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.16184v1#S2.SS1 — 2.1 Mixture-of-Experts Architecture and Routing Imbalance; https://arxiv.org/html/2607.16184v1#S3 — 3 PagedWeight System。Evaluation：https://arxiv.org/html/2607.16184v1#S4 — 4 Experimental Methodology; https://arxiv.org/html/2607.16184v1#S5 — 5 Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.16184v1#S7 — 7 Conclusion。

**Trade-off。** 动态精度把 HBM 转给 KV，却增加转换开销、估计误差和 desired/committed race；不稳定时应固定保守精度或拒绝超量 admission。

**Books：已有覆盖。** `INFER-GPU-MEMORY` 已把 MoE expert bit-plane 建模为 page，并区分 desired/committed precision：降精度先提交再释放，升精度先加载再提交，kernel 只读 committed state；该 family 已真实进入正文。

## 5. 缺口与下一步

可执行研究工作：无。root独立来源与日级复核通过；无新增候选待审，无Books待写或已保存未写回项。完成稿保存后的磁盘一致性核验由root独立执行，作者不代签其实际完成态结论。

本窗终态保留项（不用于正面证据、不进入 Books、不支撑无遗漏或性能/安全保证）：

- Google独立Pubs及Meta/FAIR的Jul19论文历史片：前者目标年份入口不可达、后者官方Publication路径不可用；已有Blog/域检不替代它们。可接受替代为官方目标日目录或精确论文原页及日期；只重开对应来源的Jul19段。OpenAI RSS、Anthropic六team列表、DeepMind Publications及MiMo More/routes已实际恢复，不再沿用首稿的四处假终态。
- MiniMax Agent旧Jul19目录历史片：当前Agent目录最早显示Sep19，未恢复旧目标日段；主站中英文Blog的跨窗检查不替代该段。接受官方Agent历史目录或目标日文章原页及日期作为替代，仅重开该Jul19片，不由当前最早条目推断来源当时不存在。
- Hunyuan Research 全部目录的 Jul19 片：继承已发生的 CUA 平台 Stop，不重试、不换浏览器/API或委派绕行；仅在平台解除限制或用户提供可用原始历史片后定点重开，不因此停止其他正常独立来源。
- 当前目录未返回/已删除历史、Qwen extra与正文公开字段的已知差异，以及 arXiv 作者其他渠道早稿：有限检查不证明全球首公开或历史逐字状态。没有具体新线索不扩建无限日期请求；若未来取得明确早稿/撤回/重要修订原件，仅重开受影响家族与真实日期。

窗外日期导航：[OpenAI incident Jul19](https://alignment.openai.com/misalignment-reports/using-peers-work-to-gain-unauthorized-access-to-openai-research-infrastructure/)的目录 first posted 为 Nov10；[Qwen-Image3.0](https://qwen.ai/blog?id=qwen-image-3.0)正文公开字段为Jul16而目录extra为Jul21；Seed Audio1.0目录Jul20。此处只保存角色/去重线索，不声称已审技术贡献，也不在本轮扩日恢复。arXiv topic API 的五条提交线索保留于[原字段](../_sources/daily-20260720/SUP_ARXIV_TOPIC_20261114.txt)，均不以提交日授Jul19候选资格。

## 6. 复核

复核者：root（非作者，本轮唯一独立复核者）。

结论：通过

root在[本日独立复核R1–R4](../_sources/daily-20260720/REVIEW_20261114.md)实际检查来源查询/停止范围、arXiv日程与具名OpenAI日期角色、Qwen40个当前公开字段、四处恢复原件及修后六部分；初稿四处可执行恢复已实际补齐，不靠隔离归零。拟新增候选0，因此无新增Methods/Books写后对象；MiMo材料研发应用仅按明确题名范围关闭、日期未核不评分，其他来源按目标日导航处理，未把NAV母数或窗外日期项算全部贡献独审。未查/删除历史及具名缺段维持隔离，不授无遗漏。V3、引用与限定diff检查只证明接口一致性，不能替代上述语义复核；完成稿保存后的实际FINAL另见同一复核记录。

历史有效记录：/root/aug11_20在2026-09-10对原五项及既有写后结果给出通过，本轮复用其未变化有效层，不改其技术证据和实际书稿，不重Methods或旧Books整合。
