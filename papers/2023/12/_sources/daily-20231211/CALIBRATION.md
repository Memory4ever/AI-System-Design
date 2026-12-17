# 2023-12-11 Daily：非作者首批准入校准

复核身份：2023-12-06～12-10 日期隔离作者，非本日报作者。复核于 2026-12-09 22:14–22:16 +08:00。范围仅为 [DISCOVERY 首批](DISCOVERY.md) 的准入、代表排除、窗口与覆盖边界；不是报告 §6 签收，不核签性能、复现、Books 或整日完成。

## 准入与代表性排除

| 样本 | 独立判断 | 供作者继续 |
| --- | --- | --- |
| [llama.cpp #4396](https://api.github.com/repos/ggml-org/llama.cpp/pulls/4396) | **准入，可以深入。** PR 创建 UTC 12-09 19:42:47，主线合入 21:29:27，分别为 BJT 12-10 03:42:47、05:29:27；同一纠错家族，只计一次。原始 [#4376](https://github.com/ggml-org/llama.cpp/issues/4376) 已在 12-08 报告症状，不能将症状首次公开与本次主线纠错混为一谈。[精确合入](https://github.com/ggml-org/llama.cpp/commit/e18f7345a300920e234f732077bda660cc6cda9c)仅修改 `llama.cpp` 两处：候选过滤和已选 token 推进状态均从裸词表文本恢复到 `llama_token_to_piece`，后一处紧接 UTF-8 解码。不是纯回退标签：有具体的表示契约变化。 | 保留拟 3+2+2=7；即使评分校准后较低，纠错仍深入。核旧优化提交、当时 tokenizer 的具体分支、issue 触发条件和相关测试；不能从两行 diff 声称所有 tokenizer 修复、复现或新的快慢结论。候选 owner `INFER-SGLANG` 的 [Ch51 结构化生成节](../../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state)已有字符路与 token 路的区别，重点确认是否已明确约束过滤和状态推进都应消费解码 piece；不要归因成 SGLang 已实现该 llama.cpp 修复。 |
| [旧 arXiv 榜](https://web.archive.org/web/20231210154506id_/https://arxiv.org/list/cs/new) | **排除，窗外日榜。** 三栏确实是 Fri, 8 Dec 23，不是回放当天新增。此项是发现入口/批次排除，不是将 636 项逐一排除。 | 结论限于恢复的正常 CS 批次与辅助查询，不写 arXiv 所有公开事件为零。 |
| [Mixtral 作者技术博客](https://mistral.ai/news/mixtral-of-experts/) | **排除该事件，窗外。** 原页标 12-11；BJT 12-10 不收这篇博客。 | 不把博客日期归给权重链接、代码支持、初稿或后来报告；有可定日的独立工件再按事件判断。不触发 Weekly 来源的全站扫。 |
| [Google at NeurIPS 2023](https://research.google/blog/google-at-neurips-2023/)／同家族 | **同意活动介绍不立论文候选。** [Hummingbird v1](https://arxiv.org/abs/2306.01667v1)与[会稿](https://papers.neurips.cc/paper_files/paper/2023/hash/c94a632545000531f0b47000e9caa5b6-Abstract-Conference.html)均已描述标注特征近邻检索与跨图预训练；[被动学主动策略 v1](https://arxiv.org/abs/2305.16183v1)已包含测试时干预机制。 [FLD 会稿](https://papers.neurips.cc/paper_files/paper/2023/hash/68b138608ef80b08d65b1bd9594d9559-Abstract-Conference.html)和[早期 v1](https://arxiv.org/abs/2302.04440v1)属同家族，但 v1 名为 FLS；不要把名字或家族相同等同于精确版本无增量。 | [v3](https://arxiv.org/abs/2302.04440v3)明确为 12-03 提交，不是 12-10 公告证据。后续如找出会稿有可定日的重要新约束，再定点重开。NeurIPS 官网 12-10 有 Expo、12-11 起有教程；二者都不证明同日论文首公开。 |

## 窗口与覆盖复算

- 12-11 报告使用 BJT 12-10；换为 UTC 为 `[12-09 16:00Z, 12-10 16:00Z)`。回读 [2023-08-03 官方规则原文](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：普通周日 20:00 EST 是 BJT 周一 09:00，下一批不属当窗。
- 独立复得 [左界后 12-09 16:02:59Z](https://web.archive.org/web/20231209160259id_/https://arxiv.org/list/cs/new)、[12-10 05:03:22Z](https://web.archive.org/web/20231210050322id_/https://arxiv.org/list/cs/new) 与[右界前 15:45:06Z](https://web.archive.org/web/20231210154506id_/https://arxiv.org/list/cs/new)均 HTTP 200，实页三栏同为 Fri 8 Dec，1–636。后两份 SHA-256 为 `077bfa5acc144cc420160d54aeadbd8fb0410af8a46ddce4585249d13e14fb8b`，有效区段实数 New 384 / Cross 40 / Replace 212。窗外[12-11 04:59:47Z](https://web.archive.org/web/20231211045947id_/https://arxiv.org/list/cs/new)恢复 Mon 11 Dec，新/交叉/替换 289/34/188；仅比页界，不借候选。故没看到窗内例行切榜，不等于捕获每分钟或其他事件。
- [当窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-12-09T16:00:00Z%20TO%202023-12-10T15:59:59.999Z%5D&page%5Bsize%5D=2) 复得 0；[下一窗对照](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-12-10T16:00:00Z%20TO%202023-12-11T15:59:59.999Z%5D&page%5Bsize%5D=2) 687/344，抽见两个 02:20Z 的登记；[OAI CS UTC 12-10](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-12-10&until=2023-12-10&set=cs)确实返回 `noRecordsMatch`。两者是登记和元数据范围的旁证，不能扩大为首发或全入口覆盖。
- [Seed 年过滤](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)复得 `total=12` 而无文章列表；[MiniMax 中文第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh)复得最早 2024-10-23、5 条、无后页。因此两个接口均不能证明 2023 当窗无发布，分别保留缺列表和档案起点边界。对作者列出的其他官网和项目提交，未逐项重抓；各自只可声称具体已查入口，不用当前精选目录、空提交或月度表推历史全覆盖。混元暂停，未访问。

独立抽核了首批完整 1 项拟准入和 2 项代表排除、另核 3 个会议重复线索的核心身份和两项档案限制；没有逐篇读旧 arXiv 榜，也未检查其余排除、评估数据、所有每日来源或 Books 写入。首批准入可往下走，剩余来源、实证和后续独立复核开放。
