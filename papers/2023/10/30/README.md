# Daily Research — 2023-10-30

**规范：** V3
**窗口：** 2023-10-29 ～ 2023-10-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T19:46:00+08:00

## 1. 结论

arXiv 本窗无公告。本窗的新增工程证据是 ChatGLM3 在既有模型外增加一个 API 演示，把一次性返回和 SSE 流分成两条响应路径。端点名相同并不表示共享相同工具语义：只有非流式路径可以把调用提案序列化到消息内容并附相应结束标记，流式则用文本 delta 和结束事件与客户端交接。不重复采用前一日的综合工具 UI；没有支持质量、吞吐或全协议兼容的实验，也没有 Books 改动。

## 2. 来源覆盖

原公告、归属与排除细节见[当日来源账](../_sources/daily-20231030/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,481 条实读，UTC 窗内 0，北京最近前后 10-26／11-06；Research 的本窗 CDX 为空 | 受阻 | 当前可枚举公告已查，需本窗官方目录或具名历史研究正文 |
| SRC-ANTHROPIC | [当前 Research](https://www.anthropic.com/research)及[10-23 原页](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)，后者最新可见 10-17，本窗 exact CDX 无目录 | 受阻 | 需同期官方目录或可定日原件，邻档不是闭合证据 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/10/)最新 10-27；[DeepMind p9](https://deepmind.google/research/publications/page/9/) 30→26 跨窗；旧 Pubs 本窗 CDX 无目录 | 受阻 | 缺同期可枚举的完整研究题录或具名当日原件 |
| SRC-META-AI | [本窗旧机构回放](https://web.archive.org/web/20231029090331id_/https://research.facebook.com/)实读，LLaMA、Presto、BoTorch 等是精选旧条 | 受阻 | 缺同期按日 Publications 或能定日的具名官方研究，不以主页六件代全部 |
| SRC-QWEN | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-28&until=2023-10-30)、[Qwen-VL main](https://github.com/QwenLM/Qwen-VL/commits/main/?since=2023-10-28&until=2023-10-30)及 7B/14B Chat 制品，两条主支具名修改是北京 10-30 | 受阻 | 已核分支与模型切片，本窗仍缺同期官方目录；不移入 10-30 API 和评价脚本修改 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)与[早 Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-28&until=2023-10-30)，实际分支组为空 | 受阻 | 缺同期研究官网目录或日期可核技术原件 |
| SRC-MOONSHOT | [当前平台博客](https://platform.kimi.com/blog)与[早期站点仓 main](https://github.com/MoonshotAI/MoonshotAI.github.io/commits/main/?since=2023-10-28&until=2023-10-30)，分支组为空 | 受阻 | 目录、同期叶页或可核公开日原始说明未恢复 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未访问 | 受阻 | 仅用户明确恢复后重开，不写零命中 |
| SRC-ZAI | [主支历史](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-10-28&until=2023-10-30)、[#47 时间线](https://github.com/zai-org/ChatGLM3/pull/47)和固定源码；README 后续只增演示入口，未发现本窗新基座 | 受阻 | 收有具体 API 变更；仍需同期官方 Research 目录或其他具名确版，不以该仓覆盖整个研究口 |
| SRC-BYTEDANCE-SEED | [英文 2023 年论文回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) 11 条，末页无后续；本窗 0，最近前后北京 10-20／11-18 | 受阻 | `PublishDate` 是当前目录字段，不是同期发布凭据；需同期原目录或可定日原件 |
| SRC-BAIDU-ERNIE | [现行博客](https://ernie.baidu.com/blog/zh/)、[release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-28&until=2023-10-30)限窗提交组为空，4.0 厂商公告窗外 | 受阻 | 需本窗正式技术稿或同期可枚举目录 |
| SRC-XIAOMI-MIMO | [集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)给正式 MiMo 首款为 2025 年 4 月 | 不适用 | 只限注册来源 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)当前入口与[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-10-28&until=2023-10-30)主支限窗，后者组为空；本窗 CDX 无结果 | 受阻 | 只有旧站同期目录或带公开日期的具名 abab 技术原件才能补齐 |
| SRC-ARXIV | [10-29 窗内回放](https://web.archive.org/web/20231029141934id_/https://arxiv.org/list/cs/new)仍 Fri 27、346/38/275，[10-30 窗后回放](https://web.archive.org/web/20231030111525id_/https://arxiv.org/list/cs/new)三段均 Mon 30、257/42/247；[同期日程](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)换算 | 已检查 | 只核实本窗未排公告且榷取为两期，不把期间提交件当公开事件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 #47 API 演示](https://github.com/zai-org/ChatGLM3/pull/47) | 2023-10-29 | 既有模型与 HTTP 适配器解绑，同一路径的流式/非流式调用提案、结束及用量是不同接口；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 Streaming 与完成](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#streaming-与完成)，调用提案和真实动作另由 Ch78 承接 |

## 4. 证据与知识整合

### [ChatGLM3 #47 API 演示](https://github.com/zai-org/ChatGLM3/pull/47)

独立于前日综合演示，[合入父子 diff](https://github.com/zai-org/ChatGLM3/compare/9ff15559a24a915953c6f1d5da4620407f7f3299...bd50fdeddf35b1aa61bc70391ec07cb58bc8199b.diff)增加单独的 `openai_api.py`。公开 PR 09:19:20Z、合并 12:16:38Z。`POST /v1/chat/completions` 复用模型与 tokenizer，`/models` 的对外名称不证明处理权重是同名远端模型。非流式生成后，系统给出工具且客户端请求返回调用提案时才做解析；若得到对象，序列化的 JSON 仍位于 `message.content`，`finish_reason` 标成 `function_call`，而不是独立的同名响应字段。完整响应另附 `usage`。SSE `predict` 走另一条生成路，发送文本 delta，正常路径尾部写 `stop`／`[DONE]`，不提供这组提案及用量响应。代码路径分工是静态可证的版本约束，不等于所有出错/提前中止/长度分支的外部协议一致，也不意味着下游工具已经执行。

对照仅限确版源码，无 SDK 兼容矩阵、相同请求集合的运行比较或质量/性能证据。应分开验目标运行身份、完整与流式的停止事件、调用结构和消费者处理；客户端转码、事件输送和独立并发与超时验证仍付费。Ch42 已将请求输入、流式分发和终结独立验收，Ch78 将提案与实际执行权分开；该 HTTP 演示不认证后者，不因旧响应字段写入新的长期机制。仅采用良性消息契约及防御判断，不运行、复现或发布可操作执行细节。

## 5. 缺口与下一步

非作者复核已见 §6；无未处理的普通待办。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。未取得的同期研究目录与技术发布按 §2 定点重开；混元仅用户明确恢复后再查。跨窗 (10-30) Qwen 的 API 和评价脚本不阻塞本窗，转至真实归属时才判断其新旧差额，本日不新增或移动任何既有候选。

## 6. 复核

复核者：Codex（10-20 作者对话，受托独立复核 10-30，非本日作者）

结论：通过

- 复算北京周日窗口为纽约周六 12:00 至周日 12:00，周日 20:00 EDT 的名义公告尚未到窗。实取两份原页哈希均与来源账相符，Fri 27 为 346/38/275、659 个不同 ID，Mon 30 为 257/42/247、546 个不同 ID；后榜只用于夹界，不借入其论文。
- 全查唯一候选 #47：GitHub 原公共记录和 merge 父子确认 09:19:20Z、12:16:38Z、`bd50fded`；主线父 `9ff15559` 到此新增 `openai_api.py`。仅静态读良性响应组织，澄清非流式 JSON 所在 `message.content` 与 `finish_reason`，以及 SSE 的 delta/正常结束/无同等提案及 `usage`，不保证其他终止分支或 SDK 兼容。实际回读 Ch42 的停止、提交、final 与记账，以及 Ch78 的 proposal/可信执行权；已有覆盖，不改书、不执行示例。
- 原始 Qwen 主支结构化组确认两项分别是北京 10-30 15:50:34 与 19:13:14，不能拨回本窗；两个具名权重历史 36/34，无窗内提交。查前日 #32 及 Qwen 窗外两项作为具名排除，抽核 OpenAI 1,481 项 RSS、Anthropic/Meta 邻档、Google 月档与字节 11 件回填，重查其余具名分支为空及历史目录缺口的隔离。窗口及来源停止条件成立，不外推全站无遗漏。
- V3 结构校验通过；机构历史缺页保留定点重开条件。
