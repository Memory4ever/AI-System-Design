# 2024-06-23 Daily 来源证据

[回到日报](../../23/README.md)。北京时间 2024-06-22 的窗口为 UTC `[2024-06-21T16:00:00Z, 2024-06-22T16:00:00Z)`。

## arXiv 原榜与停点

| 同期原响应 | 解码字节 | SHA-256 | 实际日与三栏数 |
| --- | --- | --- | --- |
| [06-21 16:14:31Z](https://web.archive.org/web/20240621161431id_/https://arxiv.org/list/cs/new) | 4,124,071 | `ebc78fed19540c2e3532ca77b56b429fa56624626964101c74a226eba21d046e` | Friday June 21，794 / 113 / 505 |
| [06-21 18:36:16Z](https://web.archive.org/web/20240621183616id_/https://arxiv.org/list/cs/new) | 4,123,886 | `9aaa868615a24d59831ae3ad6f3e2b232fb7f137170c4d27da8c7635f1101f51` | 同上 |
| [06-22 11:37:01Z](https://web.archive.org/web/20240622113701id_/https://arxiv.org/list/cs/new) | 4,123,886 | `9aaa868615a24d59831ae3ad6f3e2b232fb7f137170c4d27da8c7635f1101f51` | 同上 |
| [06-22 15:28:33Z](https://web.archive.org/web/20240622152833id_/https://arxiv.org/list/cs/new) | 4,123,886 | `9aaa868615a24d59831ae3ad6f3e2b232fb7f137170c4d27da8c7635f1101f51` | 同上 |

- [当窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240621160000&to=20240622155959&output=json&filter=statuscode%3A200) 的两个正文摘要对应 6 与 78 个捕获。按三栏对齐标题、ID、位置和题摘，四份快照中的 1,412 个唯一 ID 及序次相同。逐项结构比对只有 #412 `2406.13807` 的作者链接排版和 #726 `2406.14442` 的机构展示有变化；后者题域也超出项目范围，未深入。不要把正文校验和变化、页面可见时钟或旧榜继续显示当作新公开事件。
- [DataCite 精确注册窗](https://api.datacite.org/dois?query=registered%3A%5B2024-06-21T16%3A00%3A00Z+TO+2024-06-22T15%3A59%3A59.999Z%5D+AND+prefix%3A10.48550&page%5Bsize%5D=1000) HTTP 200、`total=0`。[OAI UTC Jun22](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXiv&from=2024-06-22&until=2024-06-22) 的实际 HTTP 200 XML 返回 `noRecordsMatch`。UTC 更新日与北京时间自然窗不等同。结合 [当时使用的官方日历规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 周五和周六东部当地时间不公告、原榜前后一致，判该窗没有常规新批次。前一日广榜由其对应 Daily 独立审阅。

## RAFT 公开版本链

从现 [Cookbook 日期限定的原网页](https://github.com/meta-llama/llama-cookbook/commits/main?since=2024-06-21&until=2024-06-23) 看到五个对象，无续页。该 main 的当前历史回看显示这些早对象，但不能代替它们当时的公开分支和 merge 时间。旧作者 repo `meta-llama/llama-recipes` 的可公开 GH Archive 两个小时原压缩文件经 gzip 完整性验证，解码行据 `repo`、`public:true` 与 `head/before` 联合提取，下列真事件全部是北京时间 06-22。

| 公开时钟（UTC 06-21） | 事件 ID / ref | 该步直接原件 | 差额边界 |
| --- | --- | --- | --- |
| 17:19:50 | `39511845850`，`refs/heads/raft` | [`ca74a840→af53ee05`](https://github.com/meta-llama/llama-cookbook/commit/af53ee051ea5e780660080a4fb95536623a37cf4.patch) | 把采样参数交配置，正样本后尝试另加无支持版本。`raft_utils.py` 读 `oracle_p`，当时 YAML 和日志写 `orcale_p`，下游无证项另有返回值丢失。 |
| 17:38:55 | `39512311187`，`refs/heads/raft` | [`af53ee05→890d49d4`](https://github.com/meta-llama/llama-cookbook/commit/890d49d45b69110344c78518f89b3ff0424557b3.patch) | 从最后换行分题变成找最后文档闭合标记，差分把 Python `\/` 带进实际查找串，producer 未写反斜杠。 |
| 17:47:25 | `39512501671`，`refs/heads/raft` | [`890d49d4→83949271`](https://github.com/meta-llama/llama-cookbook/commit/839492714c9d7be366eb44e543599a810a932d13.patch) | 去除 Llama 2 回退；以 Llama 3 chat token 和词表阈值入该路径。旧模板支持差别以 06-06 正本核对。 |
| 17:51:39 | `39512601465`，`refs/heads/raft` | [`83949271→06d6be5f`](https://github.com/meta-llama/llama-cookbook/commit/06d6be5f5d7629d9aadbafe871b6857ac0846f42.patch) | 训练、生成和评估模板的 answer marker 恢复一致，静态模板栏。 |
| 18:04:41 | `39512897598`，`refs/heads/raft` | [`06d6be5f→98ee7488`](https://github.com/meta-llama/llama-cookbook/commit/98ee7488e6c8fdc9fac0a6c82b1f7432dde7c412.patch) | 键名拼写修复，数据导出脚本独立加入分支，删除重叠的 chatbot 演示目录。 |
| 18:06:25 | `39512936978`，PR open | [#569](https://github.com/meta-llama/llama-cookbook/pull/569) | PR 最初 `head 98ee7488… / base e6b0f971…`。原 WIP 开启事件与七月最终合入分开。 |

事件原件为 [UTC 17 时](https://data.gharchive.org/2024-06-21-17.json.gz) 101,477,193 B 与 [UTC 18 时](https://data.gharchive.org/2024-06-21-18.json.gz) 100,857,562 B，只按该精确旧 repo 和已见 commit 匹配。完整来源列表的仓库检索没有扩成普通 PR 扫描。标准 GitHub REST 请求返回限额 403、`X-RateLimit-Remaining: 0`，使用已读的普通日期页面、官方对象与公开事件直接证明以上具名提交的作用。Qwen、GLM、CogVideo、CogVLM、Llama3、DeepSeek-V2/LLM、ERNIE 日页可正常打开，都没有该时间窗主支改动。Coder-V2 日期页的两个 06-21T06:17:27Z / 04:35:45Z 均窗外。

静态回读 [训练消费](https://raw.githubusercontent.com/meta-llama/llama-cookbook/98ee7488e6c8fdc9fac0a6c82b1f7432dde7c412/recipes/finetuning/datasets/raft_dataset.py)、[生成](https://raw.githubusercontent.com/meta-llama/llama-cookbook/98ee7488e6c8fdc9fac0a6c82b1f7432dde7c412/recipes/use_cases/end2end-recipes/raft/raft_utils.py) 与 [格式化](https://raw.githubusercontent.com/meta-llama/llama-cookbook/98ee7488e6c8fdc9fac0a6c82b1f7432dde7c412/recipes/use_cases/end2end-recipes/raft/format.py)。HF `Dataset.add_item` 的非 inplace 路径直接构造新对象；原 `raft_utils.py` 只在有证样本分支赋值，拒答分支调用不影响此前对象。AST 验明 consumer 目标字面多一个 `\`，未执行训练或推理。`format.py` 接受 arrow/jsonl，各物理输出可配 JSONL/Parquet；代码的 `question`/`cot_answer` 映射和原输入上下文不是同一信息载荷。实际 PR base `e6b0f971…` 与 head `98ee7488…` 的 `peft.py` 均 `f114e4a011447ae2ecc01bbcdaecbfe1509356d6a3de4f7f96715b4f57b70a29`，Q/V 是恢复基线，不授新的 main 默认配置。`orcale_p` 只在之前的代码对象有矛盾，最后 head 的 YAML 和主程序日志已对齐 `oracle_p`。末端导出分支未抹去前述输出内容、监督格式和 tokenizer 条件。

## 机构可见边界

- [OpenAI Research 窗初](https://web.archive.org/web/20240621160152id_/https://openai.com/research/)和[窗中](https://web.archive.org/web/20240622041632id_/https://openai.com/research/) 两份正文都是 256,797 B、`53c889b3fd43ec7d88369a2faef6bbabe231bef779a566c670feacf8cd3b2227`。官方 RSS 中 Rockset 时钟已在窗外。Anthropic [06-22 13:48:10Z](https://web.archive.org/web/20240622134810id_/https://www.anthropic.com/news) 原归档 228,521 B，`4213cb591143a3df38ef7f2e32ef367f982b19fb2368a2b42a98d205aaa0b5d1`，卡片的较晚 CMS 日期亦早于本窗，不能覆盖已存在的同期原告。两官方 PyPI 包选取窗口 `06-21T16:00:00Z ≤ t < 06-22T16:00:00Z`，无对象。
- Google Research 六月实际可见日期从 06-18 到 06-25/26；DeepMind 的六月研究桥接到七月，旧官方 blog 入口的 CDX 日切空。Gemini 缓存的 [0.7.0 tag](https://github.com/google-gemini/deprecated-generative-ai-python/releases/tag/v0.7.0) `06-17T23:17:43Z` 是确证旧家族事件。FAIR Blog 当前分页和工程原有六月档都无本窗完整成果目录；可用 RAFT 公开补丁并不令源覆盖全通过。
- Qwen 旧文章分页和两个真正的模型仓历史、DeepSeek Coder 当前有限历史的 `06-19T03:13:04Z` → `06-24T12:04:32Z` 夹窗，GLM-4-9B Chat 的 `06-21T09:30:15Z` → `06-24T06:38:15Z` 夹窗。模型历史对象时间仅用于已读主支边界；有明确事件才将其纳入日历。Kimi 当前更新日志到 `05-29 / 06-28`；百度千帆 2024 段六月 `06-20 / 06-24` 两界，0.3.17 实际早于目标窗。
- Seed 官方 2024 API `article_type=1` token `0/20/40` 返 `19/18/10` 唯一件，末页 `has_more=false`；`article_type=2` token `0/20` 返 `2/0` 末页 false。核 `ArticleMeta.PublishDate` 后 49 个实际身份均不落本窗，近界 北京时间 06-19 / 07-10；服务自报 52/31 有 5/29 无实际条目。MiniMax 中英新闻 p8–10 和博客的回包未取得同期档。两者只留具体外部恢复条件。
