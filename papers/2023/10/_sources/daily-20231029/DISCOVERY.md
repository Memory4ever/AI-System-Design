# 2023-10-29 来源账

本日作者主对话；北京 2023-10-28，UTC `[2023-10-27T16:00:00Z, 2023-10-28T16:00:00Z)`。不访问暂停来源，不使用 Catchup 或写入共享书稿。

## arXiv 历史公告

[2023 年原日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)和 EDT 同时区的本窗核对：北京星期六对应美东星期五中午至星期六中午，期间无约定公告。窗内 `20231028143525Z` 与窗后 `20231029141934Z` 原页仍 Fri 27。三段实际分别 346/38/275，全部 659 个事件 ID 顺序一致；两页 SHA-256 各为 `c61ff53d8d88fdfa5817ee5755d75ae8ec1080719b814901e32bb8875cf986b5`、`292a2db67871998e20603e7593339572145a725b452593553a14e1dd95340e34`。下一份 `20231030111525Z` 原页 Mon 30 为 257/42/247，ID 序列变化。检查到共用公告空档及夹窗原件停止，范围不等全学科阅读或所有线上研究。

## 具名机构、项目与会议

- [ChatGLM3 PR #32](https://github.com/zai-org/ChatGLM3/pull/32)原页面 09:22:46Z 创建、11:14:26Z 合入；[固定合入](https://github.com/zai-org/ChatGLM3/commit/e1372814606973e8d6024d5aebd47336459f4e4f)图和说明绑定至当日。仅按良性工具路径核必要源码及调用边界；不记录可用于绕过执行限制的细节。代码目录 10-28 添加并不意味着 10-27 的基座/API 权重在本日重新首发。主支 `2cf2ef9` 的[说明补丁](https://github.com/zai-org/ChatGLM3/commit/2cf2ef98de27175a2be56b0f1c6b586d28a3ee63.patch)明确该版本 `chat` 与 `stream_chat` 边界；再晚的 OpenAI API 演示合入在 10-29 北京当日，不倒推本窗。官仓 [ChatGLM2](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-10-27&until=2023-10-29)的 `921d7e9`、[CogVLM](https://github.com/zai-org/CogVLM/commits/main/?since=2023-10-27&until=2023-10-29) 的 `e39f186` 均在 10-27，未作为当窗新增。HF 原模型 [6B](https://huggingface.co/api/models/THUDM/chatglm3-6b/commits/main)、[Base](https://huggingface.co/api/models/THUDM/chatglm3-6b-base/commits/main)、[32k](https://huggingface.co/api/models/THUDM/chatglm3-6b-32k/commits/main) 限本窗无提交，不能由仅存公开制品历史推其他站没有发布。
- [Tabular 原会场定点题名](https://api2.openreview.net/notes/search?term=Tabular%20Representation%20Noisy%20Operators&content=title&limit=8)：`Ld5UCpiT07` 当前 `readers=everyone`，初始私下 `cdate=1696367595279`，`pdate=odate=1698503867394`（北京 10-28 22:37:47），`mdate=1701103598207` 不拿来给原版背书。当前摘要同早 [arXiv v1](https://arxiv.org/html/2310.10358v1) 的格式比较、表查询与扰动，早归 [10-18 日报](../../18/README.md#tabular-representation-and-noisy-operators-v1)。定点 PDF、note 和固定附件返回 403，需当批 Tables 1–4 或确有公示差额的原对照，再判断是否是重要修订；同题会场不是首发。
- [Llemma 具名题名](https://api2.openreview.net/notes/search?term=Llemma%20Open%20Language%20Model%20Mathematics&content=title&limit=10)：当日 `0QHZrCWCH0` 的 `odate=2023-10-28T02:38:31Z`，Venue 为 MATH-AI 23 Poster，未给 PDF；同题 `4WnqRR915j` ICLR 早 `odate=2023-10-13T16:17:52Z`，再经 [arXiv](https://arxiv.org/html/2310.10631v1)。只在发现固定当期 poster 或独有评价之后核数学训练差额；标签变化不证明模型或证据改变，停止于两个确有触发的具名项目。

## 其余每日源的范围

- OpenAI 1,481 RSS 项按北京窗过滤，夹窗为 10-26 15:00 与 11-06 16:00；10-25 旧 Research 原件见首页策展、未发现支持 10-28 的条目。Anthropic 10-23 原页最新卡为 10-17，离本窗有间隔且没有 10-28 同窗目录；Meta 本窗回放可读但前排六件为 LLaMA、Presto、BoTorch 等精选旧研究。Google Papers p9 靠近本窗是 30 到 26，月档可见 27、26、25 等卡。公开目录切片不能否证未存旧内容。
- [实际 CDX 请求示例](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20231026160000&to=20231030155959&output=json&filter=statuscode%3A200)同范围查看 OpenAI Research、Anthropic、Google Pubs、DeepMind Publications、Meta 新旧域、DeepSeek、Moonshot、Qwen、Z.ai、Seed、ERNIE、MiniMax 等目标 URL；实际多入口 200 空 JSON，Meta 旧域有多条原回放，检查确版见 §2。非空只说明该间隔有可尝试的存档索引，空不说明当日没有公开。
- Qwen/VL、DeepSeek、Moonshot、ERNIE v1.5、MiniMax-01 的本日 §2 分支实际恢复 `commitsRefRoute` 并读到空组；Qwen 托管 [7B](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[14B](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)列表各 36 与 34 条，日期跨目标窗，本窗 0。Seed 的目标年用 `x-tt-locale: US`，11 项无下一页；同窗 0 指 `PublishDate` 回填时间，不是历史首发否证。研究与站外来源若只找到媒体复述的 10-27 发布，不当原证或本窗新机制。此处没有据现在首页删减历史义务；仅已走到实际外部约束的部分才能按 §2 重开。
