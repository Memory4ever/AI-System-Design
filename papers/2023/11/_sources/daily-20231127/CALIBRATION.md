# 2023-11-27 首批准入独立校准

- 复核者：11-02～11-06 日报作者（独立于 11-27 作者）；检查时间 `2026-12-11 10:42 +08:00`。
- 窗口：北京时间 `2023-11-26`，即 UTC `[2023-11-25T16:00Z, 2023-11-26T16:00Z)`。仅复核 [DISCOVERY 首批](DISCOVERY.md)：拟准入 0、具名高信号排除 1、代表性日期排除 1 家族（两事件），另抽查 arXiv 周日边界和 Google Research 月度博客停止点。未复核其余机构、未做终核或签 §6。

## 入口与日期

- 独立完整重放 [窗内 15:03:11Z 榜](https://web.archive.org/web/20231126150311id_/https://arxiv.org/list/cs/new)，三组均标 `Thu, 23 Nov 23`，见末条 `item567` 和闭合 HTML；SHA-256 与发现记录一致。完整重放 [窗外 05:25:13Z 榜](https://web.archive.org/web/20231127052513id_/https://arxiv.org/list/cs/new)，三组均标 `Mon, 27 Nov 23`，见 `item803` 和闭合 HTML。[同期官方日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)确认感恩节延期条件、周五周六无常规公告；美东周日 20:00 EST 对应北京时间周一 09:00。以窗内旧榜、窗后新榜和名义时钟的组合支持「本窗未观察到新一轮 CS 公告」，不是以日历或 CDX 空值证明无条目、不外推全部公开渠道。主题限定和不把窗外宽榜全量入队的做法合理；未重扫旧榜或窗外新榜题摘。
- 独立复算 [DataCite 本窗](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2311.%2A+AND+registered%3A%5B2023-11-25T16%3A00%3A00Z+TO+2023-11-26T16%3A00%3A00Z%7D&page%5Bsize%5D=1) `total=0`，同谓词 [次窗](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2311.%2A+AND+registered%3A%5B2023-11-26T16%3A00%3A00Z+TO+2023-11-27T16%3A00%3A00Z%7D&page%5Bsize%5D=1) `total=1069`，首项 `10.48550/arxiv.2311.14352` 为 `arxiv.content` / `findable`、`registered=2023-11-27T02:57:02Z`。登记谓词不是公告全集，也不能用来排除替换或跨列事件；不要把次窗总数计作本项候选量。

## 逐项判定

| 对象 | 独立校准 | 核验依据及界限 |
| --- | --- | --- |
| DeepSeek-Coder PR #52 | 同意排除；本窗 PR 公开、次窗合并，两事件不可混写 | [GitHub PR 元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/pulls/52)显示创建 `2023-11-26T12:11:29Z`（北京 20:11:29），合并 `2023-11-27T05:59:24Z`（北京 13:59:24）；[提交 API](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits/020e786bb8c20e5382faa3e1c67ad2dc66f706a7)确认 head、唯一父 `0504740537eebb25a6fe837db0bd226c85b38d32` 与唯一文件。对照 [父版](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder/0504740537eebb25a6fe837db0bd226c85b38d32/Evaluation/HumanEval/eval_instruct.py)和 [子版](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder/020e786bb8c20e5382faa3e1c67ad2dc66f706a7/Evaluation/HumanEval/eval_instruct.py)：`lang` 已从普通 CLI 的 `args.language` 绑定；生成循环、题目路径和 evaluator 之间无赋值改变该属性。变更为就地读取同一值及文件末尾换行；没有改变评测人口、生成参数、提取语言或评分。静态核验，未运行，结论不覆盖自定义可变对象。 |
| Claude 2.1 首发、长上下文提示文章 | 同意两事件窗外；建议修正文献链接 | [首发](https://www.anthropic.com/news/claude-2-1)明示 11-21；[长上下文文章](https://www.anthropic.com/news/claude-2-1-prompting)重定向至官方资源页，明示 12-06，另有提示方式实验证据，并非首发重日期。DISCOVERY 现有的 `/news/long-context-prompting-for-claude-2-1` 未能取得正文，应改用此处有效链接。可见的两事件不能证明 Anthropic Research 总目录无遗漏。 |
| Google Research 博客档（入口抽检） | 确认博客切片，不能代表 Publications 或 DeepMind | [11 月档单页](https://research.google/blog/2023/11/)显示 11-22 至 11-01 的日期条目，未见 11-26；不把该博客切片替代其他目录。 |

首批不必因本校准重开：没有应改为准入的具名排除；修正 Anthropic 链接即可。若后续恢复窗内官方 CS 公告或实质性版本差异，只重开相应日期/材料；本回执不代替剩余来源、后续候选和最终书稿的独立复核。

## 追加校准：UltraFastBERT PR #4

- **准入，但仅作有边界的兼容性提案，非已修复。** 官方公开 PR 列表抓取的原始 JSON（`/tmp/asd22cal-fast-publicprs`，定点 `number=4`；当前单项 API 返回限流）与 [PR #4](https://github.com/pbelcak/UltraFastBERT/pull/4) 对应：创建 `2023-11-26T07:46:37Z`（北京 15:46:37），合并 `2023-11-29T15:17:54Z`（北京 23:17:54）。本日报只收首次公开提案；不能将之后的合并算作同日事件。
- 独立取得 [官方 raw diff](https://patch-diff.githubusercontent.com/raw/pbelcak/UltraFastBERT/pull/4.diff)，并对读[确切 base](https://raw.githubusercontent.com/pbelcak/UltraFastBERT/4d72f3a0fd2a8b4dc8783deab26f611bbf4520bb/training/cramming/architectures/crammed_bert.py#L261)及[确切 head](https://raw.githubusercontent.com/pbelcak/UltraFastBERT/af61e7c77ad1648cd148a1c8d09b19e64327174f/training/cramming/architectures/crammed_bert.py#L261)。两处都改变 `num_labels` 的来源，但不是两个分类头：一处为 `ScriptableLMForSequenceClassification`，其 `num_labels` 决定输出宽度和部分 loss 选择；另一处为 `ScriptableLMForSCRIPTTraining` 的预训练构造器，其 decoder 输出宽度仍是词表大小。不要把第二处写成分类 head 或训练目标被修正。
- 当两层字段都可读且值不同，代码确实由旧版的嵌套值改为优先外层；若嵌套字段不存在，Python [函数实参先求值](https://docs.python.org/3/reference/expressions.html#calls)，即使外层存在也会先取 `self.cfg.num_labels` 并可能抛错。标准库 `SimpleNamespace` 的最小运行检查：两处字段分别 3/2 得 3、仅嵌套得 2、仅外层抛 `AttributeError`。这是语言语义检查，不是 OmegaConf/Transformers 训练实测，也不说明显式 `None` 与缺键完全等价。拟采命题收窄为「外部配置字段优先级会改变构造，但默认值的求值顺序仍保留仅顶层场景的失败」；不承诺 checkpoint、模型性能或完整训练兼容。
- 同意暂用 `2 + 2 + 1 = 5`，依据是 HF 配置模式与下游模型构造/形状的边界实际被触及，不按参数名替换计分。此为纠错信号，应深审精确 diff；建议仅报告该项目的确版兼容边界，不进入 Books。不签整日 §6。

## 独立终核回执

复核者：11-02～11-06 作者，非 11-27 作者。检查时间 `2026-12-11T10:49:34+08:00`。对象为 [11-27 作者稿](../../27/README.md)（正文检查时间 `2026-12-11T10:46:35+08:00`）。

结论：通过。在日报 §6 引用本回执后可将本稿签为完成；当前作者稿正文尚未写入终核结果。我未编辑日报或 Books。

- 范围：复用本文件首批回执与追加校准。逐项终核本日唯一候选和具名高信号排除 `1/1`（DeepSeek-Coder PR #52），代表性日期排除 `1/1` 家族（Claude 2.1 两事件）；入口样本包括本窗/次窗 arXiv 完整回放、同期时钟和 DataCite 对照、Google Research 历史博客单页。未逐项重新访问所有其他机构。
- 来源补核：独立下载并解析 [OpenAI RSS](https://openai.com/news/rss.xml) 1,457 条、全部有日期，换算北京时间后当窗零条；结论仅限 RSS。[Seed 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)独立取到的顶层只有 `BaseResp`、`has_more`、`next_page_token`、`total`，无题名/记录实体。对 DeepMind、Meta、Seed/Google/Kimi 再做官方域名日期与主题查漏，没有得到可核的当窗具名新项；搜索无命中不关闭覆盖缺口。报告 §2/§5 将历史目录和日期缺口隔离并给出原件恢复条件，不用它们立候选、写 Books 或宣称零覆盖；混元继续按授权暂停。
- 证据：报告准确区分提案与合并、序列分类与 SCRIPT 构造、顶/嵌套字段优先级与仅顶层仍失败，未把语言级最小检查当作模型训练或实装兼容验证。Anthropic 12-06 引用已在发现记录更正。Ch59 已明确区分可加载、行为兼容和评估可比性（[模型注册章节](../../../../../books/part-06-ai-infrastructure/59-model-registry.md)），本提案不新增跨制品机制；同意仅报告，未见该章节工作树改动。
- 校验：`python3 -B scripts/validate_research.py --report papers/2023/11/27/README.md` 通过；定点 `git diff --check` 与这三份未跟踪 Markdown 的尾随空白扫描无发现。结构通过不代替上述语义核验。
