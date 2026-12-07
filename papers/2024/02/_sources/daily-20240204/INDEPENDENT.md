# 2024-02-04 Daily 独立首批与整日复核

复核者：Aquinas（非作者）。实际对象为[日报 §§1–6](../../04/README.md)及[发现记录](DISCOVERY.md)。窗口为北京时间 2024-02-03，UTC `[2024-02-02 16:00, 2024-02-03 16:00)`。**候选、代表排除和 Books 处置通过；下列三处来源更正已回填，日级复核通过。**

## 临界窗口与精确主线

- 实读 arXiv CS [窗首 02-02 16:01:30Z](https://web.archive.org/web/20240202160130id_/https://arxiv.org/list/cs/new)、[窗内 02-03 02:01:07Z](https://web.archive.org/web/20240203020107id_/https://arxiv.org/list/cs/new)、[窗末 02-03 15:58:32Z](https://web.archive.org/web/20240203155832id_/https://arxiv.org/list/cs/new)和 [下一自然日 02-04 02:03:10Z](https://web.archive.org/web/20240204020310id_/https://arxiv.org/list/cs/new)。四档都为 02-02 旧榜，三段 379/49/215、643 个唯一 ID，顺序相同；中间、末缘和下一日报文 SHA-256 同为 `db3db5f1fd7fcd06051bc3c2b5f02121950eb0890e1f1b7d0f9e0be5e8136448`。同期日程与这些实际原件一致，只结常规 CS 公告；[DataCite](https://api.datacite.org/dois?query=registered%3A%5B2024-02-02T16%3A00%3A00.000Z%20TO%202024-02-03T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=1)本窗 `arxiv.content`、`findable` 的公开登记复算为 0，不用于排除非例行修订、作者渠道或未登记内容。未用 Catchup，不重筛旧宽榜。
- 解析 [GitHub `master` 近邻历史](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-02&until=2024-02-04)嵌入的 3 组 19 条，`hasNextPage=false`、`hasPreviousPage=false`；以每条 `committedDate` 转 UTC 取 4 条，不用界面分组或其他 PR 的讨论时间。

| 主线对象与 UTC | 实查裁定 |
| --- | --- |
| [#5286 a305dba8](https://github.com/ggml-org/llama.cpp/commit/a305dba8ff642e57f538f42010868fe0bc5262a1.patch) · 02-03 08:11:37 | 准入，保 `2 + 2 + 2 = 6`，纠错定点深审。补丁从只允许 F16 目的张量，改为按目的类型实例化 `sycl::half*` 或 `float*`，输入仍为 `src0=F16`、`src1=F32`。实文件 Git blob `51445b5e7eaaf5cf40a5b1e32e99339bd4f3ff9e` 与补丁相符；[完整 kernel](https://github.com/ggml-org/llama.cpp/blob/a305dba8ff642e57f538f42010868fe0bc5262a1/ggml-sycl.cpp#L8250-L8286)的 padding 零和有效取样两处均先 `.convert<sycl::half>()`，其中有效取样的舍入不能由 F32 存储恢复。不能用标题称完整 FP32 数值修复或全模型可用。实际 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)分开接口、参考数值和状态门槛，已有覆盖；未运行 SYCL 设备测试，不改书。 |
| [#5285 1ec3332a](https://github.com/ggml-org/llama.cpp/commit/1ec3332ade60aeb1494ace2211cf1a966db6d770.patch) · 02-03 11:22:06 | 准入，保 `2 + 1 + 2 = 5`，深审限公共字段兼容。`common`、公开 `llama_context_params`、内部训练字段、字符串映射改表示；`rope_finetuned` 在内部重新放置，`none/linear/yarn` 和缩放算法未改。用前后精确头文件在 Apple Clang `arm64-apple-darwin27.3.0` 下仅做 C record layout 检查：字段偏移均 20，后续 `rope_freq_base` 均 24，整体均 `sizeof=88, align=8`，字段宽度则从 1 变 4。这反驳「后续偏移必改」，**不**验证旧 binding、跨版本按值传参与跨平台 ABI 互通，也不证明 ABI 已破。[Ch13](../../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转)的算法边界不变，仅报告。 |
| [#5291 52bb63c7](https://github.com/ggml-org/llama.cpp/commit/52bb63c7082c859c3f1dfc527227e6a95b299c7c.patch) · 02-03 11:23:37 | 排除。逐看八文件变更：CLI/服务参数、评测对构造、benchmark 输出字段及 grammar 测试容器改原位构造；未见候选语义、推理执行机制或可归因的性能证据。 |
| [#5284 6a66c507](https://github.com/ggml-org/llama.cpp/commit/6a66c5071a74a96c4f52cf1015a092acd18c3714.patch) · 02-03 11:20:26 | 排除。README 只新增 Tenere 链接，非同版推理执行集成或制品发布。 |

上述阶段没有运行完整历史构建、推理验证或性能试验；按需只核已经触发的 llama.cpp 主线范围，未把发现工单/开放 PR 当作已合入版本或部署证据。

## 其余来源与停止点

- OpenAI：独立解析 [News RSS](https://openai.com/news/rss.xml) 1,441 个有效日期，窗内 0，前后 `01-31 08:00Z`、`02-13 00:00Z`。补实读 [Research 02-03 22:19:56Z 近档](https://web.archive.org/web/20240203221956id_/https://openai.com/research)，339,276 B，最晚可见日期 01-31；属于北京时间 02-04 的右侧近邻，不当作窗内回放或机构完整覆盖。
- Anthropic：实读 [02-02 News](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)与 [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)，所取 59 个不同 `publishedOn` 与 63 个可见 News/Research 路径顺序一致；[01-31 Research](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research)与[作者 02-05 Research](https://web.archive.org/web/20240205050027id_/https://www.anthropic.com/research)各 28 个不同 `publishedOn` 与可见 32 路径也一致。最新 `publishedOn` 为 `2024-01-14T22:10Z`。足以结束两份可见目录的检查，不证明其他渠道或暂上又撤的条目。
- Google 02-02/06 官方 Blog 和 DeepMind P6 可见日期都夹住目标日；[02-07 普通论文库回放](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)实取 15 个条目但无逐项日级字段。代表卡 [Chain-of-Table](https://arxiv.org/abs/2401.04398)在 [01-10](https://web.archive.org/web/20240110050806id_/https://arxiv.org/list/cs/new)和 [01-22](https://web.archive.org/web/20240122050251id_/https://arxiv.org/list/cs/new)原榜已有，不把新目录快照当新论文。普通论文库缺口仍保留。Meta 02-05 实物是精选；两个历史论文目录域在近窗未找到精确可读档，不能拿精选代 FAIR 日目录。
- Qwen 01-30 可见索引最晚 01-25，原 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)归 02-04，作窗外代表排除。DeepSeek 的 02-22 产品入口、Kimi 的 02-01 北京时间产品壳、Z.ai 的当前 Research/非同期结果均不能代同期技术目录；无具名可核的当日正面事件，按原缺件条件只重开各自 §2 行。
- 对 Seed 的实际公开接口两种 `x-tt-locale` 原响应重新按 BJT 筛选。US 论文页 `0/20/40` 为 `19/18/10`、共 `47/52`，末页 `has_more=false`；窗内 0，已读边界 01-19/02-23；CN 论文无实体，博客两区各实见 2 项且窗外，均不代缺失记录。ERNIE 官方产品更新表 02-02/05 夹定，不能代历史技术正文。MiniMax p9 实有 5 个带日期实体、`hasMore=false`、最早 2024-10-23，非同期覆盖。小米历史不适用仅限 MiMo；混元为用户暂停，未访问、不恢复，不计外部缺档。

## 来源投影修正

1. **Red Hat 已从「日期冲突待原件」推进为「所见研究确认窗外」。** [作者同题帖](https://www.linkedin.com/posts/eldar-kurti%C4%87-77963b160_how-well-do-quantized-models-handle-long-context-activity-7292291606991327232-kWDw)的 [短链](https://lnkd.in/dP3YY84K)落原 Neural Magic 域。[原站 2025-02-07 回放](https://web.archive.org/web/20250207200544id_/https://neuralmagic.com/blog/how-well-do-quantized-models-handle-long-context-tasks/)实取 134,275 B，SHA-256 `3b9e5a823bf9ac5a6e285ea42bd222f281291e55a670436320f8b240b436fdd3`，`article:published_time=2025-02-03T18:48:17Z` 且 JSON-LD `datePublished=2025-02-03T13:48:17-05:00` 一致（北京时间 2025-02-04 02:48:17）。同题、同 RULER、同 Llama 3.1 8B/70B 和量化比较，对应 Red Hat 所见研究；[Meta](https://ai.meta.com/blog/meta-llama-3-1/)官方 2024-07-23 公布进一步否定 Red Hat 的 2024-02-03 页面值可以给现正文归窗。§1/2/4/5 改为已核窗外，并移除等待这份原件的保留项；不为 Red Hat 迁移页的精确首次上线另猜日期，也不生成别日。
2. **Anthropic**：§2/5 应反映两对实读原档已夹定可见 News/Research 目录；不能再写成未取得可夹定 News 快照。可标「已检查」并限定可见索引范围，不把未列渠道写为零。
3. **OpenAI**：将实读 Research 右近邻补入 §2，维持 RSS 和实际 Research 视图的证据边界。§5 保留其余真实历史目录或实体缺口，独立复核普通待办由作者签收时移除；不加无遗漏断言。

未增删当窗候选或修改 Books。经作者交接，只回填本日来源投影及 §6、状态；未写发现原账、Books、索引或 Learning State。14 个每日来源、1 个已触发来源及 1 个表外条目按上述边界核查，未扫每周或其他按需源。
