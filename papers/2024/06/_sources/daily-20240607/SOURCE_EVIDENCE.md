# 2024-06-07 Daily 来源核查

来源事件窗口为北京时间 2024-06-06 00:00–次日 00:00，对应 `[2024-06-05T16:00Z, 2024-06-06T16:00Z)`。原始覆盖、定位角色和保留限制见[日报正本](../../07/README.md)。

## arXiv 公告

- [前一轮原件](https://web.archive.org/web/20240606003400id_/https://arxiv.org/list/cs/new)捕获 00:34:00Z，内标 Wednesday 5 June，442 New／76 Cross／398 Replacement。依[当时的官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)与原榜区分回放 UTC 时间和内页日名。当窗 [01:52:43Z](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new)和 [09:51:17Z](https://web.archive.org/web/20240606095117id_/https://arxiv.org/list/cs/new)均实得原 cs HTML，内标 Thursday 6 June，442／72／366。两份实际解码响应均为 2,686,034 bytes，SHA-256 `91381bd2db2c1df39a364519c894656368d33bf820a6f4b6afa0714011d74733`。
- [DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-05T16%3A00%3A00Z+TO+2024-06-06T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name)为单页 944 个首登记，最早 01:49:33Z，与原榜 New 442、Cross 72 全交集，Replacement 原 DOI 不按当日首次注册。前后同历法页共 956、849，后方周六对照 0。[OAI cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-06&until=2024-06-06&set=cs) 531 records（相邻 593、494），为记录更新时间用途。
- 用原榜分栏滤 cs.CL/LG/DC/AI 的生成、训练、上下文、调度、工具与评价，并交叉核 CV/RO 多模态、AR/PL 的编译与 kernel、OS/PF 性能、IR/MA 检索与协作。先扫 880 个题名并按主题查摘要、前版，新机制和具名机构原文继续定点。宽榜只用于这个范围，非逐项正文队列。最初 CDX TLS 无响应后，正常查询锁定的两个时间戳成功；范围据实际下载页面。精确正项与代表排除见[论文回执](PAPER_NOTES.md)。

## 窗内真实工件

- Qwen2 [#478](https://github.com/QwenLM/Qwen3/pull/478)官方页面给开启 14:40:04Z、合入 14:41:53Z。[原 patch](https://github.com/QwenLM/Qwen3/pull/478.patch) SHA-256 `5754058ac0b8aacf2d7c05547562739ee4e7bbaff89f809c8fb7044ad110a7ca`，Dockerfile 支路固定 CUDA 镜像下的软件组合，AutoAWQ 和 vLLM 分别受安装 bundle 开关控制。[#479](https://github.com/QwenLM/Qwen3/pull/479) 15:39:26Z→15:41:09Z 为同日跟进。不从模型地址推权重出版。原 Qwen2 技术博客[已读原回放](https://web.archive.org/web/20240606161711id_/https://qwenlm.github.io/blog/qwen2/)与其本地时标 `2024-06-07T00:00:00+08:00` 落下一日；Qwen 博客仓 16:00:24Z 的公开推送为 README 字样，并非技术正文证明。具名 7B/72B 公开 HF 互动的可证点也在下一窗，互动只给上界。
- CogVLM2 用公共事件索引把 commit 4666b35ab602e905c87942fed50fba0c8b35414d 绑定 PR #85，官方[初开](https://github.com/zai-org/CogVLM2/pull/85) 06:35:32Z，独立事件 06:35:33Z，相同 head。[一提交 exact patch](https://github.com/zai-org/CogVLM2/pull/85.patch) SHA-256 `a8cfb262a0bed4d3472749737c430933277c258bd329a12b4bd0e92e72e16c0b`。仅说明批处理输入对齐和输出切片，作者日期 06:32:20Z 不代替公开起点。下载 [原事件小时](https://data.gharchive.org/2024-06-06-06.json.gz)超时，仅取得部分，不把截断当空；起点已由初开 exact patch 独立支持。
- [Llama 3 #135](https://github.com/meta-llama/llama3/pull/135) 06-05T16:59:07Z 实际合入，北京 06-06；04-23 公共 PR 初将长度及文件检查放在两个例程，05-21 旧变更移到 `Llama.build` 初始化通信前，本次沿用检查，无新的运行机制。[原 GH Archive 小时工件](https://data.gharchive.org/2024-06-05-21.json.gz)正常 Range 实取 66,000,000 B，SHA256 `ba15dad4962b68075619898cf1a44d51389facdf2d96322eba117d2ac660fcde`；141,976 个完整记录至 21:40:24Z，含 public PushEvent `39038770437` UTC 06-05T21:27:09Z（BJT 06-06）。repo ID `667297720`，分支 `refs/heads/raft`，head 从 `f44281…` 到 `d5b67ab4e7a89cd0b7ff00ea8b94e9120ed76cb2`。[实际 patch](https://github.com/meta-llama/llama-cookbook/commit/d5b67ab4e7a89cd0b7ff00ea8b94e9120ed76cb2.patch)拆提问/打分模板、为 baseline 与 RAFT 分设 RAG prompt/上下文封装，并更新题集。可以证明代码示例与评测输入改变，未给等提示/同检索输入的实测对照，也不构成训练机制、main 版本或模型能力新增，闭为具名教程。近邻 [#554](https://github.com/meta-llama/llama-cookbook/pull/554)实属 torchtune 另一分支。
- OpenAI Python [v1.31.1 tag](https://github.com/openai/openai-python/releases/tag/v1.31.1) 06-05 16:13:38Z、首 wheel 16:14:24.988948Z。[v1.31.2 tag](https://github.com/openai/openai-python/releases/tag/v1.31.2) 06-06 14:22:21Z、首 wheel 14:23:07.918921Z。精确 [1.31.0→1.31.1](https://github.com/openai/openai-python/compare/v1.31.0...v1.31.1) 和 [1.31.1→1.31.2](https://github.com/openai/openai-python/compare/v1.31.1...v1.31.2)主要改音频 speech 测试／旧 completions 测试，加版本和日志，未发现新的业务接口或默认运行时行为。1.32.0 的第一文件 06-06T21:31:38.994350Z 属下一窗。
- OpenAI GPT-4 SAE 官方正文以该日 UTC 17:01:37Z 的[原论文发布链接](https://news.ycombinator.com/item?id=40599749)作为当时的外部引文线索，以[首方 17:51:24Z 原回放](https://web.archive.org/web/20240606175124id_/https://openai.com/index/extracting-concepts-from-gpt-4/)和[精确论文](https://arxiv.org/abs/2406.04093v1)补证公开角色。捕获正文 343,051 bytes、SHA-256 `b70999d5aeadc7a898cecb0e9fbabe02524803afff6afabc87a35f1351e63a95`。首次提交 06-06T14:10:12Z，原 arXiv 公告／DOI 06-07T01:59:53Z 在后窗；文章页日期和现在 Git 仓创建日期均不能证明早权重或源码公开。作者文已交 06-08 日报。
- [Google 软件工程](https://research.google/blog/ai-in-software-engineering-at-google-progress-and-the-path-ahead/)页面主张 June 6，已知原件[17:23:38Z](https://web.archive.org/web/20240606172338id_/https://research.google/blog/ai-in-software-engineering-at-google-progress-and-the-path-ahead/)捕获为后一北京窗，102,655 bytes，SHA-256 `9248481ae1f1997db547dc84a17882be3ba1a81a569b86491e3d2b006abb9388`。原文复述早先代码补全及其他研究并给团队采用观察；捕获可证时间与日级名义分开，无早原件或新的受控发布范围时不正计本日。

## 其余到期固定来源和停点

- Anthropic 当前 [Research](https://www.anthropic.com/research)／[News](https://www.anthropic.com/news)及现行开发日志，指定 API/PyPI 检索止当窗，最近 Tools GA 后至 Sonnet 公告间；现代列表不保完整日切面。历史回放请求普通 TLS 未恢复；只以可读同期目录或具体正文补。
- Google 论文年级筛选、DeepMind 论文 p4–5 和博客 p9，以及 Research 月级 p1／Gemini、Vertex 日志实际抓取。Google 已停的 OpenReview 同身份不用别入口探测；旧日线未恢复。
- Meta Engineering 六月月档与 06-06 路径（后者 404）、FAIR 当前列表、明确的阶段性公开仓定点。FAIR 历史 CDX 网络失配仍按机构目录隔离。
- DeepSeek 官方 V2/Coder 精确窗主线与 API 当前版本历史；Moonshot Kimi Blog、Changelog 和 Cookbook 主线，另尝试当日历史站定位；已见源未有合格的日内新增。Kimi 无同期完整技术文章。
- Z.ai 当前 Research、新闻 p3、服务发布日志、GLM/Cog 项目的精确分支，只有报告中确认的 #85 可用于技术证据。该年完整日目录未恢复。
- Seed 现行官方 2024 论文 token 0／20／40／60 实得 19／18／10／0，相对 total 52；博客 token 0／20／40／60 为 2／0／0／0 相对 31，最晚和最早可见条目与本日实体日期不混。火山方留官方 2024 发布归档，仅用于具名日期。
- 百度的千帆官方发布表、Paddle ERNIE 的指定分支及 Python SDK 显示 erniebot 0.5.6 为 06-04T02:24:02.759496Z，qianfan 0.3.15 06-06T17:35:44.240246Z；两者均在窗外。百度博客的 2024-06-06 历史目录未恢复。
- MiMo 本日早于公开项目。MiniMax 当代中英的 API p8–p10 至空及 Agent Tech Blog 均实看，日期不足以覆盖当前旧窗。
- 腾讯混元用户停止维持至全源及已识别同身份。该范围未打开或取替代材料。上述缺口的限定重开条件见日报 §5。
