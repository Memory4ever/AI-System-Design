# 2023-12-10 Daily：首批发现与代表性排除

来源仅北京时间 2023-12-09（UTC `[2023-12-08T16:00:00Z, 2023-12-09T16:00:00Z)`）。2026-12-09 22:45 +08:00 开工；不使用 Catchup，不访问暂停来源。

## 常规 arXiv 的真实边界

- [同期公告 ET 规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)无周六例行批次，但仅作名义判断。实际 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231209&to=20231209&filter=statuscode%3A200&output=json)中重放 [05:08:09Z](https://web.archive.org/web/20231209050809id_/https://arxiv.org/list/cs/new)、[15:47:33Z](https://web.archive.org/web/20231209154733id_/https://arxiv.org/list/cs/new)及刚越过右界的 [16:02:59Z](https://web.archive.org/web/20231209160259id_/https://arxiv.org/list/cs/new)，均实际 200，原页列 Fri, 8 Dec 23，New/Cross/Replacements 为 384/40/212；不是周六新榜。逐条解析 hash `a41a48f62fb8ed9a9580ede692571f37544da0e81b760ac213cb16c530c8a5e9`与前日 [15:58:41Z](https://web.archive.org/web/20231208155841id_/https://arxiv.org/list/cs/new)相同。[12-11 04:59:47Z](https://web.archive.org/web/20231211045947id_/https://arxiv.org/list/cs/new)是实际后续 Mon, 11 Dec 23，289/34/188，结构 hash 不同。
- [DataCite 精确 registered](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2023-12-08T16%3A00%3A00Z%20TO%202023-12-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=5)本窗返回 HTTP 200、`total=0`。同接口参数只改日期至 [BJT 12-08](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2023-12-07T16%3A00%3A00Z%20TO%202023-12-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=5)返回 864，样本登记客户端 `arxiv.content`；仅作独立名义榜对照，不证明全部 arXiv 特殊分发、第三方公开或机构零产出。没有把 636 个旧栏位转成当日题摘筛选队列。

## 首批具名边界，供非作者校准

| 材料 | 拟处理与可检验原件 |
| --- | --- |
| Mixtral 首条权重公开线索 | 排除于本窗，不把后来发布倒回。 [MistralAI 原帖](https://twitter.com/MistralAI/status/1733150512395038967)用官方 X syndication 取到 `user.screen_name=MistralAI`、`created_at=2023-12-08T15:44:17.000Z`，即 BJT 12-08 23:44:17；ID snowflake 独立复算至 15:44:17.191Z。帖子只是具名磁链交付，不为性能、许可和实现加速作证；正式 [Hugging Face 发布](https://huggingface.co/blog/mixtral)是另一个 12-11 事件。具名 llama.cpp 改动尚待查其原 PR，不把邻窗变成当日候选。 |
| Distributional Bellman Operators over Mean Embeddings | 不作为本窗已证候选。 [DeepMind 目录原页](https://deepmind.google/research/publications/42395/)显示 December 9，当前链接指 [arXiv](https://arxiv.org/abs/2312.07358v1)。v1 的 12-09 11:36:14Z 是提交；[12-13 CS 原榜](https://web.archive.org/web/20231213155556id_/https://arxiv.org/list/cs/new)Cross-list #409，且同 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.07358)由 `arxiv.content` 12-13 02:39:31Z 登记。目录未见可证当窗已公开的独立正文；若找到具版本和确时的当窗作者稿，只重开该家族。正式 [ICML 会稿](https://proceedings.mlr.press/v235/wenliang24a.html)是 2024 年，不能证明当日。 |

## 下一步

[千帆 2023-12 产品日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)在 BJT 12-08 后为 12-13，无 12-09 行只限定这个日志。OpenAI 现 2023 标签目录、近窗搜索及其余机构的旧入口/官方代码范围未全部核验；恢复时按本日 §5 逐源查，不能以一轮搜索摘要记机构零。当前没有可先定稿的已锁定候选，也没有 Books 改动。
