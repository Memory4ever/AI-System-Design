# 2026-08-25 Daily 补查：初始发现与去重

本次只核北京时间 2026-08-24 自然日。正文的原 08-24 09:00 至 08-25 09:00 窗口及 64 个候选保持不变；这里的结果不是候选或日级验收。

## 已完成的初始检索

- [DataCite DOI 查询](https://api.datacite.org/dois)：`client-id=arxiv.content`，`query=registered:[2026-08-23T16:00:00Z TO 2026-08-24T15:59:59.999Z] AND (titles.title:"…" OR …)`，`page[size]=75`。2026-11-21 20:24 +08:00，五组实际返回分别 24、20、10、15、11，均只有第 1 页；有交叉和非本领域，不合称 80 篇论文、不直接作候选。登记日期只用于发现，与 arXiv 官方日程、唯一 v1 提交及同一精确 DOI 联合才可限定公告日；有更早正文迹象另核。

| 主题 | 实际题词（OR） | 原始命中 |
| --- | --- | ---: |
| 推理系统 | cache / prefill / kernel / inference / quantization / scheduling / speculative / serving / checkpoint | 24 |
| 训练 | policy optimization / post-training / reinforcement learning / distillation / pretraining / data mixture / gradient | 20 |
| 架构 | Transformer / long context / mixture of experts / linear attention / reasoning models / scaling law | 10 |
| Agent | computer use / tool calling / evaluation harness / Agent Memory / LLM agent / multi-agent / retrieval augmented | 15 |
| 多模态 | vision-language-action / world model / diffusion transformer / autoregressive image / video generation / flow matching | 11 |

- 定点查 08-24 原报告确认 `2608.20370` XPerf、`20397` Nexus、`20627` AgenticRAG-FP、`20735` ForeTime-VLA、`20953` Quantization-Aware Healing、`21240` SPICE、`21247` Action-JND 已按原日期审阅，同事件不计第二次。还需核下列潜在线索的 exact v1 完整题摘、贡献及日期；括号内编号前缀皆为 `2608.`：Gated DeltaNet speculative verification (`20961`)、VLM precision (`21134`)、parallel drafting (`20530`, `20743`)、GPU 实现空间决策 (`21157`)、LM ordinal probing (`20999`)、quantization robustness (`20988`)、context scheduling (`20799`)、heterogeneous state exchange (`20617`)、Adam stability (`20638`)、SFT factual access (`20794`)、video RL (`20492`)、expert routing (`21236`)、long-context measurement (`20853`)、sparse retrofit (`20427`)、self-speculation (`20359`)、structured RAG (`21252`)、calibrated communication (`20564`)。这个清单不表示准入。标题已明确的领域应用只做范围排除；不展开攻击方法。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml) 1,421 项中只有 [GPT‑5.6 接入 Kiro](https://openai.com/index/gpt-5-6-in-kiro/) 的 `pubDate` 落在本窗（08-24 20:00 +08:00），官网日期一致。正文说明既有模型进入既有工作流；没有提供可分离模型与 harness、精度等部署条件的比较协议，不以价格性能主张做长期机制或新增候选。
- [Qwen Code npm registry](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 发布时钟仅命中 `0.22.0-nightly.20260824.3a1f86d805`（`2026-08-24T00:53:14.373Z`），该版本 `gitHead=b5d7410047056c6bf1bacaa1262d7947952a1242`；08-23 制品是 `d3cf1d699b880c0346c6660d6d0106891b976027`，不能拿名字后缀当 commit。新[官方 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0-nightly.20260824.3a1f86d805)再次列出 08-23 的元数据静态解析及审阅发布边界，不重计。新增 **#9499** 持久 Node REPL 移为独立 MCP 服务、**#9098** dynamic workflows 设置门及 **#9397** watchdog 与传输重试关系是窄查入口，待原实现/邻版确认；不逐项审查整份变更列表，也不外推整个 Agent 安全性。
- [Qwen Cloud 模型发布](https://docs.qwencloud.com/changelog/models)的 08-24 段仅证明 `wan3.0-video` 从 08-06 邀请转公开及 `wan3.0-video-prime` 的界面能力。旧模型不重计；Prime 需有与本项目相关且可证的机制或接口设计增量才入，单独支持时长、接入和产品宣称不够。

## 初筛校准与待核边界

已打开上面 18 个 arXiv 精确 v1 的完整题摘。初步保留（不是审阅完成）：`20961` 将树上快照改为只提交接受节点的状态，`20530` 区分并行位置边缘提案与轻量跨位置相关性，`20743` 只有并行度跨架构实验确实分离提案/验证时才入，`21157` 系统按 workload 与契约跨算子/库/自定义 kernel 搜索，`21134` 在 CPU 执行的实际格式/布局条件才构成增量，`20999` 同一模型内部序关系与冻结读出之间的可核对反差，`20988` 受限的 attention 敏感性与量化训练条件，`20617` 异构缓存翻译控制状态布局而非语言文本通道，`20638` 固定曲率下优化器反馈的充分条件及反例，`20794` 同事实的受限识别与生成分离，`20492` oracle 入组导致 advantage 反号，`20564` 条件为“到达该轮”的单步覆盖、非整个轨迹保证。围绕原摘要主张做定点复核。

明确排除例：`20799` 控制环境课程不对应模型系统；`20853` 在现有位置/粒度诊断增加语言与样例，摘要未给可隔离的新评价机制；`21252` 既有实体索引＋源段回链，对照为既发表的成绩，无法分离索引机制增量。不要把拒绝扩成全文任务。

以 [arXiv 公告规则](https://info.arxiv.org/help/availability.html)计 Thu 14:00 EDT→Fri 14:00 EDT 提交的常规最早公告是 08-23 20:00 EDT（08-24 00:00Z / 北京 08:00）。以下是单篇 [DataCite 原件](https://api.datacite.org/dois)中的 Submitted v1 / registered 字段，均同 DOI、arXiv `findable`、client `arxiv.content`；仍须核 arXiv v1 记录行与较早正文/重复事件。

| 精确 v1 尾号 | DataCite Submitted v1 (UTC) | registered (UTC) |
| --- | --- | --- |
| 20961 | 08-21 10:31:15 | 08-24 01:54:01 |
| 21134 | 08-21 14:10:31 | 08-24 01:58:56 |
| 20530 | 08-20 19:43:02 | 08-24 01:42:15 |
| 20743 | 08-21 05:03:10 | 08-24 01:48:03 |
| 21157 | 08-21 14:29:20 | 08-24 01:59:33 |
| 20999 | 08-21 11:33:22 | 08-24 01:55:05 |
| 20988 | 08-21 11:16:40 | 08-24 01:54:46 |
| 20617 | 08-20 23:35:36 | 08-24 01:44:40 |
| 20638 | 08-21 00:22:11 | 08-24 01:45:14 |
| 20794 | 08-21 07:11:36 | 08-24 01:49:24 |
| 20492 | 08-20 18:28:19 | 08-24 01:41:11 |
| 20564 | 08-20 20:57:25 | 08-24 01:43:12 |

`20427`（08-19 18:35:12 → 08-24 01:39:24Z）和 `20359`（06-17 15:16:20 → 08-24 01:37:29Z）的联合区间本身跨窗；下列官方新刊表确认它们分别在 cs.LG 和 cs.CL 的 08-24 New submissions，不以较早提交或登记独自决定。仍核是否另有更早公开正文。

## 直接公告恢复：官方 Catchup 仍可用

2026-11-21 本轮实测 `GET https://arxiv.org/catchup?subject=<分类>&date=2026-08-24` 返回 `Catchup results … on Mon, 24 Aug 2026`。分别读新刊、跨列和替换三块，只按日期与已发现的主题样本核原件；不把整页变成逐项候选队列。新刊表与纽约周日晚发布/北京时间周一早批一致；跨列不等于第二次首次公开；Replacement 单独核实质修订后才计。`date=2026-08-21`/`08-20`/`06-20` 本轮实测因门户的 90 天限制返回 HTTP 400，不能据此推断那些日期没论文。现有日期因新原件可用而加强证据，不改变原 08-24 或 08-25 冻结候选的归属。

| 日期页 | New / Cross / Replacement（显示数=所述总数） | 本批待判的命中 New |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-24) | 70 / 17 / 52 | 20359、20530 |
| [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-08-24) | 55 / 57 / 83 | 20427、20638、20988 |
| [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-08-24) | 88 / 112 / 91 | 20564、20617、20743、20794、20961 |
| [cs.DC](https://arxiv.org/catchup?subject=cs.DC&date=2026-08-24) | 9 / 6 / 10 | 21157 |
| [cs.CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-08-24) | 82 / 21 / 48 | 20492、20999、21134 |
| cs.RO / cs.AR / cs.PF | 25/12/10、3/3/5、1/2/1 | 无；20961 是 cs.PF 跨列 |
| cs.OS / cs.PL / cs.IR / cs.MA | cs.OS 无对应发布段；4/2/2、9/7/7、1/7/4 | 无 |

`20427` 有同训练预算、近似交互数拓扑对照及局部到整模型延迟的反差；不可把部分替换说成整个模型亚二次。`20359` 使用同一模型不同推理预算生成答案草案，再由全预算答案路径确认，缓存策略的真实节省依赖重叠与额外开销；核实际采样语义、跨任务收益边界，不假设无损。这两个此前日期待核的例子可继续审阅，不再属于当前日期缺口。

Qwen Code 新事件窄样本（本次成稿需要精确 tag 的实际范围）：[#9499](https://github.com/QwenLM/qwen-code/pull/9499) 把持久上下文执行交给独立、显式接入的 MCP 进程；不将进程/授权选择外推为执行沙箱保证。 [#9098](https://github.com/QwenLM/qwen-code/pull/9098) 把启用动态工作流区分成用户能力授予和仓库配置。 [#8992](https://github.com/QwenLM/qwen-code/pull/8992) 区分别名/版本协商和对象能力：遗留会话保留原始工具发现请求以兼容漏声明能力的已实现服务，现代会话仍走强类型发现；审查初稿见到反例，最终需核具体快照，不能只读功能宣传。 [#9763](https://github.com/QwenLM/qwen-code/pull/9763) 是 08-22 `#9665` 可选恢复的新纠错，不重计原恢复设计；区分用户真的拒绝与无人应答、补齐协议尾段与误写下一次恢复的持久记录。四项均是同一 08-24 夜版家族，按实际合同变化限制深入范围，若已经在更早实际发行采纳则不再计。
