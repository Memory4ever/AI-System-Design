# 2026-09-05 Daily：增量查漏，北京时间 2026-09-04

执行于 2026-11-21 北京时间。只补 09-04 自然日；旧滚动窗、两候选、日期、评分和证据段保留。原日版的独立复核仍然只支持旧窗口。版本和日期以下述官方日组为准；不把摘要页的提交时间或现行 HTML 链接当历史发布版本。不估算独立原始命中数。

## arXiv 入口、定点去重与日期

12 类 [日页水位](./DISCOVERY_20261121.md) 全到各 New/Cross/Replacement 组末；主题限定为推理与 KV 容量、分布式训练/推理、安全边界调整、Agent rubric 与记忆、生成世界模型及 VLA。用当前精确摘要与必要正文处理有具体机制或反证的条目，不逐项精读宽列表。作者核对正式六项在官方 `Fri, 04 Sep 2026` 的 New 分组，后发修订只用于核对没有错用最新正文：

| 09-04 官方 New 列表 | 公告事件与精确采用正文 |
| --- | --- |
| [cs.CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-04) | [2609.02897v1](https://arxiv.org/html/2609.02897v1)；[2609.03430v1](https://arxiv.org/html/2609.03430v1)。前者 abs 的 `Submitted on 3 Jul` 不改此公告日；两者 Catchup 的 HTML 当前均指后来的版本。 |
| [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-04) | [2609.03294v1](https://arxiv.org/html/2609.03294v1)；[2609.03949v1](https://arxiv.org/html/2609.03949v1)。后者亦见 cs.CL Cross，只计一次；当前 v2 不回填。 |
| [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-04) | [2609.04094v1](https://arxiv.org/html/2609.04094v1)，cs.LG Cross 同事件。 |
| [cs.CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-09-04) | [2609.03153v1](https://arxiv.org/html/2609.03153v1)。 |

与 [09-04 日报](../../04/README.md) 及本日报原候选表对照精确标识，六项不命中已有采用。独立终审纠正了 Text-Audiobox 的去重理由：[arXiv 精确 v1](https://arxiv.org/html/2609.03992v1)与 [Meta 09-06 卡片](https://ai.meta.com/research/publications/alignment-free-text-audiobox-for-voice-dubbing-and-full-duplex-dialogue-synthesis/)同一材料，但旧两表未采用；直接核 v1 摘要、模型与评价段，现有方案同时改变 codec、跨注意力对齐、数据及规模，不将整体合成指标当作单因素或线上全双工交互证据，作为 09-04 贡献关闭，后发卡片不另计。Moonshot 的发布与包制品同事件，checkpoint-engine 原两个 merge 同家族不重审。未发现需要对已采用材料重开受影响命题的具体修订信号；这不是对 12 类所有旧版本逐字比较，也未把普通替换单列评分。

## 首批校准与代表性排除

送独立 reviewer 的首批拟保留是 Random Attention、VestigeKV、DRACO；代表性排除为 RIWM、Semantic Bayesian World Models 和机器人学习综述。校准保留这三项，要求 Random Attention 同预算反证 scoped 深审、VestigeKV 不把热层宣称为总显存、DRACO 仅使用标准审阅。后续以 v1 独立测量反侧保留 VeriPhy，以限定析因和完全相同组件的目标消融保留 AdaptiveSpec 与 LEAP。原文均为作者证据，未执行代码或复现。

| 题摘或定点正文 | 未准入及理由 |
| --- | --- |
| [2609.03235v1 SGD-KV](https://arxiv.org/html/2609.03235v1) | §3.3 仍用 HeadKV 类 head 配额与 SnapKV 类 token 评分，只换离线 proxy（分块摘要关键词回看，各任务/语料再平均）。§4–5 是两个 Qwen 配置、固定预算与有限长上下文数据；Qwen2.5-7B-1M 已另行微调，Table 3 的 query 可见性也改变结果。没有隔离出新部署/选择时机边界，不把固定 KV 预算写成总显存或端到端收益；只记代理比较。 |
| [2609.03450v1 Plan Pointers](https://arxiv.org/html/2609.03450v1) | §5、§13：同长度准则相对裸 ID 的请求路由差额对直接供应商面板存在，换为完全不相交的面板未达预登记阈值；不能区分模型、配置和供应商。六条记忆/一次请求测试、两种 instrument 和少量合成决策场景：不同措辞/预算确可改变读哪条，未验证调度层或普适的可靠选择策略；不是“负结果不收”，而是在此人口内不能新增长期行为边界。 |
| [2609.03774v1 RIWM](https://arxiv.org/abs/2609.03774v1) | risk/likelihood、intervention/prediction、长期后果三组问题是观点和研究方向，现有世界模型章节已区分预测与安全行动，未新增可验证约束、反证或介入方法的证据。 |
| [2609.03834v1 Semantic Bayesian World Models](https://arxiv.org/abs/2609.03834v1) | RDF/概率信念的规范愿景及动机案例，没有可核实的校准、观测更新或跨 Agent 一致性结果，不把架构术语当已交付机制。 |
| [2609.03927v1 Unified Robot Learning](https://arxiv.org/abs/2609.03927v1) | 现有方法按表征、VLA 与 World Model 分组并归纳公开挑战，题摘未显示独立的新设计判定或可信反例。 |
| [Anthropic FLT](https://www.anthropic.com/research/formalizing-fermats-last-theorem) | 官方日期 Sep04，作者主叙述以领域证明工程为贡献。规模、流水线或已知验证器的使用与多变化不构成可独立归因的通用 Agent 机制；原日排除理由与证据复用。 |

## 每日机构：入口、日期水位与限制

| 来源 | 实际核对与范围 |
| --- | --- |
| SRC-OPENAI | [原始 RSS 与过滤水位](./DISCOVERY_20261121.md) 1,421 条；本次核 [Research index](https://openai.com/research/index/) 当前页不是按目标日定档，因此 RSS 限于可观测发布，不从动态首页推出全历史。 |
| SRC-ANTHROPIC | [Research 目录](https://www.anthropic.com/research)，并在官方域定位 09-04/FLT；实际命中旧 FLT 家族。未把不是目标日的月度文章或后续回顾当新结果。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 268 项中的首屏 09-16 政策条目之后到 09-01 Thought Partners；[两 RSS 的目标日记录](./DISCOVERY_20261121.md) 共两项目标日领域文章，按 ROADMAP 阶段排除；Google Research Publications 仅悉知旧稿具名两页日期不明，未重跑全年。缺精确首公开支持，不支持候选或无遗漏断言。 |
| SRC-META-AI | [官方 Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) 当前首屏从 11-12 到过时条目，不能验证索引在目标日完整；保留原文具名 Text-Audiobox 对应 arXiv 家族的去重，而不把现行卡片或其上架时间等于首次正文。 |
| SRC-QWEN | [官方英中 API](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)：每版 41 条，解析 `data.articles[].extra.date`；09-03 08:00 Qwen Drive、09-03 10:00 E-Commerce Bench 后直接到 09-18 15:00；[Qwen Code npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 无目标日制品，旧 09-03 事件不搬移。 |
| SRC-DEEPSEEK | [官方 Research & News](https://www.deepseek.com/en/news/) 与 [中文更新](https://api-docs.deepseek.com/zh-cn/updates/)：最近两个相邻时间是 09-10 与 08-21，无目标条目。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 可见旧入口，[Kimi Code GitHub releases 首 100 条](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=100) 当日包装发布 `11:01:07Z`，对应 [npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) `11:01:04.740Z` 同家族，不再评分。已在旧范围点明 checkpoint-engine 同日两个 merge。非有新信号不重遍历原 43 仓。 |
| SRC-TENCENT-HUNYUAN | 平台停止要求下未访问、未换入口、未做搜索或提取。只保留原九行截图不够覆盖的限制；需获准提交的原始目录或条目，不据并未查到推断没有发布。 |
| SRC-ZAI | [Research 时序](https://www.zhipuai.cn/zh/research) 08-26 后到 08-14/06-16；[New Released](https://docs.z.ai/release-notes/new-released) 最晚同为 08-26。 |
| SRC-BYTEDANCE-SEED | [Blog](https://seed.bytedance.com/en/research) 可定日期条目到 08-05；[Publications](https://seed.bytedance.com/en/public_papers) newest→oldest 第 1 页 `1-20 of 278` 中 09-19 后到 09-01 与 08-31，已跨 09-04。 |
| SRC-BAIDU-ERNIE | [中文博客](https://ernie.baidu.com/blog/zh/) 当下到主页；[Research 目录](https://ernie.baidu.com/research) 11-05 后为 05-09，再到 04-30，跨日期无匹配。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) 中 Paper 首条 06-29；Blog 具名 [long horizon](https://mimo.xiaomi.com/blog/mimo-code-long-horizon) 是 06-10，混合排列当前卡片不全带日，不能推全历史；[MiMo Code releases](https://github.com/XiaomiMiMo/MiMo-Code/releases) 只补目标版本定点，不将 `0.1.14` 从原 09-03 归属挪到 09-04。 |
| SRC-MINIMAX | [中英 Research](https://www.minimax.io/blog) 的模型文章 10-19 与 08-13 相邻；[Code Research](https://agent.minimax.io/docs/techblog) 可见条目到 09-19；不以旧文章被新版 sitemap 下架当没有。 |

窗口内无具名按需来源批次或独立的发布/RFC 信号；本日仅读取候选必要原文，没有检查周频来源。
