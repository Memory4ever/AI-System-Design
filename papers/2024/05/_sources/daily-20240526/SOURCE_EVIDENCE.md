# 2024-05-26 Daily 原始来源

目标北京时间 2024-05-25，UTC 05-24T16:00Z 至 05-25T16:00Z 前。[正文](../../26/README.md)维护结论和完成状态。

## arXiv 目标日公告与控制

- [当期官方日程](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)载本地 Friday/Saturday 不公告。目标 BJT 自然日覆 05-24 Fri 12:00 EDT 至 05-25 Sat 12:00 EDT。条列 Wed May22 特例不拿来解释这个窗。
- [窗前 05-24 15:56:05Z](https://web.archive.org/web/20240524155605id_/https://arxiv.org/list/cs/new)及[窗中 19:50:47Z](https://web.archive.org/web/20240524195047id_/https://arxiv.org/list/cs/new)、[23:55:48Z](https://web.archive.org/web/20240524235548id_/https://arxiv.org/list/cs/new)实际都是 Friday May 24，完整 955/126/590，1671 个唯一身份。三个解码体 4,753,212 B，SHA-256 同为 b8140a3050a413321c6a7f9dfaf49890b199f238554e36500a8c7a1c76cb9a26。[后侧 05-26 22:49:15Z](https://web.archive.org/web/20240526224915id_/https://arxiv.org/list/cs/new)哈希不同但三栏 1671 条的身份、角色和位置全等。不能凭回放快照时间把旧榜换成新发现。
- [窗中 05-24 20:14:50Z stat.ML](https://web.archive.org/web/20240524201450id_/http://arxiv.org/list/stat.ML/new)独立同期正控，同 Friday 三栏，28/40/56 不是窗口新公告。普通批次置信来自同期公告和相邻控制，并未逐篇重读 1671 个已归前日对象。
- [精确 DataCite 目标窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-05-24T16%3A00%3A00Z%20TO%202024-05-25T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name)返回 0，相同字段前日 1891（本次只用总数与第一分页作正控）、次日 0、05-27 日窗 897。[2024-05-25 OAI cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-05-25&until=2024-05-25&set=cs) 与 05-26 相同查询返回 noRecordsMatch，05-24 返回 832 条、无续 token。前后证实日期职能，不把 OAI 变更时点叫作公告时刻。

## 日窗内的公开工程工件

- [05-24 16Z GH Archive](https://data.gharchive.org/2024-05-24-16.json.gz) HTTP 200，89,531,345 B、201,319 条，SHA-256 72e9e7904e4fc09447e996debc7ba7e9174e39ca9a4a1dd1bf15b9a606216a38。公开 PushEvent 38687945741，旧仓 THUDM/CogVLM2，refs/heads/main，UTC 05-24T16:01:10Z、北京时间 00:01:10。父 a0e7b079e5fa1983102feed1c7132fc883e968be，head eaddf2e2a584b40db3e614e66fca128bb6126a56。父支 INT4 两语 README 独立早公开（05-24T10:26:55Z），不再计。
- [精确 patch](https://github.com/zai-org/CogVLM2/commit/eaddf2e2a584b40db3e614e66fca128bb6126a56.patch) SHA-256 c7496a5588b685de1b97107222ff2fee0cda03ad1299f62381b8c7cbf61d3405。[同 SHA 脚本](https://raw.githubusercontent.com/zai-org/CogVLM2/eaddf2e2a584b40db3e614e66fca128bb6126a56/finetune_demo/peft_lora.py) SHA-256 c73291b9adcfd5c14ec04b70ad8838be6af08764085dd778883f07d1184fcd0f。实际 L194–220、257、281–310、332–347 对照默认 LoRA 目标与两个长度，确认读取 DeepSpeed YAML，再对照评估和训练统计。内存追踪仍有局部输出，不能说已经产生可比集群汇总。已有 [Ch30 的 target modules](../../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)与 Ch41 的有效 token 分母可复用。
- 另一 [71bdbe5c 对象](https://github.com/zai-org/CogVLM2/commit/71bdbe5c39d38beb0151cb106b3966a2a8e012f6)的 Git commit 与 author 字段均为 05-25 21:07:30+08，不能当成公推。完整查 [13Z](https://data.gharchive.org/2024-05-25-13.json.gz) 188,254、[14Z](https://data.gharchive.org/2024-05-25-14.json.gz) 171,927、[15Z](https://data.gharchive.org/2024-05-25-15.json.gz) 181,978、[16Z](https://data.gharchive.org/2024-05-25-16.json.gz) 170,213、[17Z](https://data.gharchive.org/2024-05-25-17.json.gz) 165,136 行，无指定旧或新仓身份中携 SHA 的公开事件；当前提交页未得到带时的 PR 证据。13–15Z 属本窗，16–17Z 后控。处置停在 §5。
- [OpenAI SDK 1.30.3](https://github.com/openai/openai-python/releases/tag/v1.30.3) 时间 UTC 05-24T16:05:29Z，[PyPI](https://pypi.org/pypi/openai/1.30.3/json)首 wheel 16:06:14.491135Z，同属北京时间 05-25。精确 1.30.2→1.30.3 5 个补丁，CI/Rye 下载入口、Pyright、移除 typing cast、Azure 中加 cast 随即撤回、版本元数据，不改变运行时 API/类型契约。首包与日期有证，技术筛选关闭。
- [05-24 15Z GH Archive](https://data.gharchive.org/2024-05-24-15.json.gz) HTTP 200、118,688,672 B、235,194 条，SHA-256 88b9fee3033894ed7d0d9a9f5c831bdf65bf9de5b226d0ccd6ae2c77757b2204。DeepSeek-V2 public main PushEvent 38687035046 05-24T15:29:35Z，7cafc417b68b1294c5e517840bc2b0c7d4dc8444，父 2ab6a658317bd6fe895781a1f19cd1cf5d2f829f。只标本窗外身份，前日报对 PDF 和后到 arXiv 归属另有精确处置。ChatGLM3 [#1235](https://github.com/zai-org/ChatGLM3/pull/1235)也处前窗。

## 其余来源的实际停点

- [Google DeepMind 邻日前目录](https://web.archive.org/web/20240524102209id_/https://deepmind.google/research/publications/)实达旧页，日期 05-24 18:22:09+08；[Meta 邻日前目录](https://web.archive.org/web/20240524072309id_/https://ai.meta.com/research/)及[Anthropic 邻日前目录](https://web.archive.org/web/20240524070645id_/https://www.anthropic.com/research)也是 05-24。报告 §2 已列现存历史目录、主题和实物查验。
- [Seed 原 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)论文页实得 19/18/10（47）、total52、token40 has_more=false，Blog 2/0、total31、token20 已末。使用真实实返，无补造。
- MiniMax News [英 p9](https://www.minimax.io/api/news?page=9&locale=en)／[中 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)各 5，p8 各 6、p10 各 0，p9 hasMore=false。两个可见时界最早为 BJT 2025-02-10（英）和 2024-10-23（中）。旧域 CDX 05-24 至 05-27 请求空。
- Kimi 官网最近可回放 05-24T01:08:45Z 在前窗，本次正常正文传输未得同日历史目录。Qwen p7、DeepSeek API、摘要索引和 ERNIE 技术博客已查实际近邻与窗限制。历史博客无对应可读原文保窗口外部缺口。
