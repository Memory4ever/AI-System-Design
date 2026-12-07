# Daily Research — 2024-07-08

**规范：** V3
**窗口：** 2024-07-07 ～ 2024-07-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:25:46+08:00

## 1. 结论

保留 1 个候选家族，深入审阅 1 个，Books 改动 1 处。Stanford 作者站发布的 JRT 表明，在问题已知且原文可重取时，给固定状态第二次读取机会，可以缓解第一次扫描时不知道该记什么的压力；前缀线性注意力则把非因果读取留在 Prefill、保留因果 Decode。两路都不消除受限模型的最坏情况容量下界。Ch22 纳入的是这项可见性与状态的取舍，不引入性能承诺。

arXiv 的当日回放仍是 7 月 4 日批次，下一批是北京时间 7 月 8 日；JRT 归本窗的是作者站日期，非 arXiv 提交或公告。7 月 7 日还确有 openKylin for AIPC 现场发布，原件能确认桌面接入统一 AI 接口和端侧模型的演示，但不足以据此判断其请求路由、资源或隔离机制。部分机构历史日期档未恢复。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按原 `pubDate` 换算北京时间：[06-27 CriticGPT](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)至下一条 07-10，之间无当日条目。 | 已检查 | 仅限该订阅面，不覆盖未索引渠道。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[官方 Newsroom](https://www.anthropic.com/news?subjects=alignment)的 2024 历史切片：07-01 第三方评估资助 → 07-09 控制台评估；官方域按日期和模型、Agent、训练、评估主题补查至两侧条目。 | 受阻 | 恢复 Newsroom 日期边界，未恢复 07-07 的完整 Research 日期段。 |
| SRC-GOOGLE-AI | [Google Research 7 月归档](https://research.google/blog/2024/07/)共七条，首条 07-09；[DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)的 06-17 → 07-16 日期跨窗，没有 07-07 项。 | 受阻 | 两个可见入口都未见当日项；DeepMind 列表明确是精选，Research 月博客不是论文首公开档。 |
| SRC-META-AI | [Research Publications](https://ai.meta.com/research/publications/)没有返回目录正文；官方域 07-04 至 07-10 以模型、训练和系统作补检，[FAIR 06-18 开放合集](https://about.fb.com/news/2024/06/releasing-new-ai-research-models-to-accelerate-innovation-at-scale/)及 [07-23 Llama 3.1](https://ai.meta.com/blog/meta-llama-3-1/)均窗外。 | 受阻 | 具名原件不能替代 FAIR 07-07 日期档。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)原字段为 `+0800`，[06-07 Qwen2](https://qwenlm.github.io/blog/qwen2/) → [08-08 Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/)之间无当日条目。 | 已检查 | 限已取官方订阅面。 |
| SRC-DEEPSEEK | [官方版本记录](https://api-docs.deepseek.com/updates/)的 06-28 V2-0628 → 07-24 Coder-V2-0724；[V2](https://github.com/deepseek-ai/DeepSeek-V2/commits/main?since=2024-07-06&until=2024-07-08)及 [Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commits/main?since=2024-07-06&until=2024-07-08)具名仓库的主支网页在日期夹窗内也无返回记录。 | 已检查 | 限版本公告和具名项目主支；不代表所有分支或未发表研究。 |
| SRC-MOONSHOT | [官方平台日志](https://platform.kimi.com/blog/posts/changelog) 07-01 缓存公测 → 07-10 扩大可用层级；在 [MoonshotAI](https://github.com/MoonshotAI)定位公开发布线索；[Mooncake 主支](https://github.com/kvcache-ai/Mooncake/commits/main?since=2024-07-06&until=2024-07-08)在日期夹窗内无返回记录。 | 已检查 | 限日志和具名项目，不把当前产品界面反推为历史状态。 |
| SRC-TENCENT-HUNYUAN | 整源及不可分材料按用户授权暂停，未查替代入口。 | 受阻 | 不计零；只在用户按源恢复授权时重开。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)；[WAIC 复盘](https://www.zhipuai.cn/en/news/108)把 CodeGeeX4 发布明确归于 07-05，All Tools API 的展台陈述没有新的协议增量；[GLM-4](https://github.com/zai-org/GLM-4/commits/main?since=2024-07-06&until=2024-07-08)与 [CodeGeeX4 主支](https://github.com/zai-org/CodeGeeX4/commits/main?since=2024-07-06&until=2024-07-08)的原时区字段未见本窗事件。 | 受阻 | 官方 Research 当前首屏最早为 2025-12-09；定点公告和主支历史未恢复 07-07 日期档。 |
| SRC-BYTEDANCE-SEED | [官方目录](https://seed.bytedance.com/en/public_papers) 2024 年 Paper / Blog，US、CN cursor 各到 `has_more=false`；实际返回条数和相邻日期见[原始记录](../_sources/daily-20240708/DISCOVERY.md#2-机构停止点)。 | 受阻 | Paper 与 Blog 的实际返回数不等于声明总数；可见项无 07-07，不能归零。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)与[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)定位 2024 年 7 月段，07-04 → 07-08 无当日行；[百度 WAIC 复盘](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)将企业开放与工具升级明确归 07-05。 | 已检查 | 查证公开版本日志与具名披露，不代替论文档。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)与[小米官方披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)：首个 MiMo 推理模型在 2025 年 4 月发布。 | 不适用 | 只指此注册来源，不泛化到小米其他业务。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)与[中文技术博客](https://www.minimaxi.com/blog)可见列表未回到目标日；[MiniMax 07-03 展位预告](https://www.minimax.cn/news/%E6%83%B3%E4%B8%8E%E6%98%9F%E9%87%8E%E6%B5%B7%E8%9E%BAai%E4%B8%BB%E5%88%9B%E5%9B%A2%E9%98%9F%E8%BF%91%E8%B7%9D%E7%A6%BB%E4%BA%A4%E6%B5%81%E6%88%91%E6%9D%A5%E5%AE%89%E6%8E%92)列 07-04～07-07 展示、07-04 论坛和 07-04/05 主创交流，未定位 07-07 新研究工件。 | 受阻 | 具名展出事实不能恢复 07-07 的技术日期档。 |
| SRC-ARXIV | [历史公告时程](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)、[07-07 原榜回放](https://web.archive.org/web/20240707003512id_/https://arxiv.org/list/cs/new)及[07-08 对照](https://web.archive.org/web/20240708042014id_/https://arxiv.org/list/cs/new)：本窗没有常规 CS 新榜，包含 New、Cross、Replacement 三栏。 | 已检查 | 只限 arXiv 官方公告流；具体取样和时区见[原始记录](../_sources/daily-20240708/DISCOVERY.md#1-arxiv-公开窗口)。 |
| 补检：[DataCite](https://api.datacite.org/dois) | `arxiv.content` [本窗登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-06T16%3A00%3A00Z+TO+2024-07-07T15%3A59%3A59Z%5D&page%5Bsize%5D=1) `total=0`，下一北京时间自然日同口径 `1378`。 | 已检查 | 仅 v1 登记旁证，不包括修订，不能代替原榜。 |
| 表外：[WAIC 2024](https://english.shanghai.gov.cn/en-2024waic/) | [会场日历](https://english.shanghai.gov.cn/en-2024waic/20240703/4fd7c9dadd1241a2bed76517d05ce400.html)明确论坛至 07-06、展览至 07-07；[收官稿](https://english.shanghai.gov.cn/en-2024waic/20240709/0e07cd0d44f741c6ab81165fc274334e.html)与具名模型作者日期交叉核对，仅看最后一天的模型、系统或具身技术事件。 | 已检查 | 限官方时间表和已发现具名原件；展出及汇总数字不能判逐个首发。 |
| 表外：[CCF 系统软件技术论坛](https://ccf.org.cn/13IDppF) | 只查 07-07 议程中的端侧 AI 执行、异构基础软件线索及 [openKylin 官方发布](https://www.openkylin.top/news/3446-en.html)；停止于可复核公告和技术摘要，不扩成通用 OS 会议综述。 | 已检查 | 无可用于候选的同版执行/接口契约或同工况结果；不等于没有召开论坛或发布产品。 |
| 表外：[Stanford Hazy Research](https://hazyresearch.stanford.edu/blog/2024-07-01-jrt) | 后窗 arXiv 发现 JRT 的作者正文后，只回查该家族的作者站日期、最早已存原文、项目历史及模型元数据。作者页有直接公开日期 `2024-07-07`。 | 已检查 | 日期级；不以旧提交、权重创建或 URL slug 推断公开时刻。 |

本窗没有触发清单内其他按需采集，不运行每周来源。详细时间、查询和代表排除项见[原始记录](../_sources/daily-20240708/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Just read twice: closing the recall gap for recurrent language models](https://hazyresearch.stanford.edu/blog/2024-07-01-jrt) | 2024-07-07 | 问题最后到达时，一遍因果递推先压缩历史、再看到查询；将已知问题带入第二遍读取，或先聚合可双向读取的前缀再因果接续，改变固定状态能优先保留什么，而不只扩容量；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 固定预算、查询时点与训练信用](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用)。 |

## 4. 证据与知识整合

### [Just read twice: closing the recall gap for recurrent language models](https://hazyresearch.stanford.edu/blog/2024-07-01-jrt)

- **公开身份。** 作者页与博客目录写 7 月 7 日，原 HTML 字段是 `date:"2024-07-07", published:true`，URL 的 `07-01` 不作日期。最早可恢复的[作者页快照](https://web.archive.org/web/20240709165443id_/https://hazyresearch.stanford.edu/blog/2024-07-01-jrt)保留同一日期和正文；作者只标日期，记录该日期而不补造时间或时区。博客已披露两条方法、理论边界与核心对照，后来 [arXiv v1 §3–5、附录 G.4](https://arxiv.org/html/2407.05483v1)用于核实精确定义，不作为本窗发榜证据。该 arXiv 事件归北京时间 07-09，不重开同一技术贡献；早期 Git 时间不是更早公开的证明，详见[日期证据](../_sources/daily-20240708/DISCOVERY.md#4-jrt-作者日期与家族去重)。
- **回读为什么有用。** §3.1 图 2 与附录 B.1 的受控实验让模型输出交集元素，显示单遍 Based 的表现与先看到哪一组及状态大小相关；这不是旧事实再访问的普适基准。Prop. 3.1 与附录 G.4.1 命题 G.29 把集合不交问题归约到一般关联回读（GAR），据随机通信复杂度证明其有限状态流式模型在 `p` 次重放下仍需 `Ω(min(|A|,|B|)/p)` bits。附录 G.3 的特制 Based 构造受编码和输入依赖核条件约束，并非所有架构都能达到同一收益；文中也保留 BaseConv 的另一些回读下界。所采用命题是：问题先进入状态能改变第二遍写什么，但固定次数重读并不消除最坏情况容量压力。
- **两种执行路径。** §3.2 的 JRT-Prompt 不改参数，用 `[D,Q,D,Q]` 让第二次读 `D` 带着 `Q`，付更多 token 和 Prefill；§4 式 (3)–(5) 与附录 D 算法 2 的 JRT-RNN 则给预设前缀独立的 K/V 投影，使非因果前缀归约与因果递推在同一状态交接。训练使用前缀 MLM 和因果后缀 NTP；固定模型维度下，线性 attention 的 Decode 状态大小及每步计算不随历史长度增长。不是生成阶段开放未来 token，也不是同一个 causal checkpoint 可以不重训切换。
- **两条证据不能合并。** §3.2 表 1、附录 B.2 比同样可见事实的单遍/双遍输入，信息量对齐、处理 token 不等（至多约 1K/2K）；作者在 16 个 recurrent checkpoint、六个经过格式转换的回读任务上报均值 `+11.0 ± 1.3` 点，不能由此证明开放问答、较长历史或 SLO。§5.1 表 2 的约 1.3B、50B 训练 token 对照，JRT-RNN 平均 49.5、Based 42.6、Transformer 51.4；部分 512-token 项的 JRT-RNN 自身也用了重复填充，不能把全部收益归于前缀结构。§5 表 5 在单 H100、batch 16、原始输入 32,768 token 做 kernel Prefill 计时；JRT-Prompt 实际读两份输入 9.0 ms，JRT-RNN 5.6 ms，作者的因果 Based CUDA 4.5 ms，FlashAttention-2 107.8 ms。是不同 mixer/kernel 的 20 次平均，该表未单列 kernel 精度或量化口径，且无输出长度、排队并发、在线 SLO 或同模型质量对照。不能当作端到端加速；未复现实验。
- **Books。** [Ch22 的固定容量论证](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用)原先有显式历史与有损状态、分段读出及非因果训练教师，没有运行时何时可重读这一分支。在原位加入两小段，说明因果一遍仍适合不能重读的流，对可重取的已知问题可选择重放，或训练非因果前缀再因果接续；只保留 GAR 模型下界、状态限制和额外成本，不采纳 headline 倍率。

## 5. 缺口与下一步

以下本窗终态保留项不支持正面证据、Books 或无遗漏断言：

- Anthropic Research、Google/DeepMind 论文及 Meta/FAIR 目录：缺覆盖 07-07 的带公开日期研究列表或具名原始发布。有原机构的日期区间快照或可直接定日的报告，即只重开该机构与对应事件；现有 Newsroom、精选目录或窗外原件不足以替代。
- Z.ai Research、Seed Paper/Blog、MiniMax 技术目录：缺 Z.ai、MiniMax 的 07-07 历史切片，或 Seed 当前没返回的 2024 目标日目录行。可接受带原始日期的官方列表/API 或目标日第一方作品；取到后只重开 §2 对应来源。
- 用户暂停的腾讯混元（含不可分材料）及指定 OpenReview `FDruZlKWUb` 维持暂停；AI for Science 仍按 ROADMAP 暂缓，不使用替代入口。

窗外事项不阻塞本窗：CodeGeeX4、MiniCPM-S-1B、百度 WAIC 企业开放按 07-05 事件留在 [2024-07-06 Daily](../06/README.md) 范围；Kolors 07-06 发行见 [2024-07-07 Daily](../07/README.md)。本日不重新评分或移日期。

## 6. 复核

复核者：主智能体（非本日报及 Ch22 增量作者）

结论：通过

独立核对了 14 个每日源的取证与停止点、周末 arXiv 原榜／相邻新榜和 DataCite 边界、全部 1 个候选，以及 openKylin、GLM All Tools、CodeGeeX4、千帆、Kolors、MiniCPM 6 项具名排除或跨日去重。JRT 用两份作者日期显示、历史页和原公告核验首次披露与后来 arXiv 事件，未把提交或模型创建当发布日期；同时核 Prop. 3.1、§4 和表 1、2、5，纠正了单遍扫描的前提、注明 kernel 精度未据表核验。检查实际 Ch22 写入和邻段：重新读原文的系统约束、仅在 Prefill 非因果、固定维度的适用边界及显式历史回退被保留，无第二 owner。未重新扫未涉及的领域、未复现实验；§5 历史目录缺口仍不用于无遗漏断言。

机器检查：V3 格式、一致性、报告内本地链接和 `git diff --check` 通过；不代替以上复核。
