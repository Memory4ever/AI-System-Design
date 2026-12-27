# 2023-04-03：当窗来源与准入交接

当窗北京时间 2023-04-02，自 UTC 2023-04-01T16:00Z 到 04-02T16:00Z（不含右端）。作者：主协调。本文件不是独立复核。

## arXiv 与机构可判断范围

- 实读 [04-02 01:02:59Z](https://web.archive.org/web/20230402010259id_/https://arxiv.org/list/cs/new) 和 [15:02:11Z](https://web.archive.org/web/20230402150211id_/https://arxiv.org/list/cs/new) 两份完整 CS New/Cross/Replace 原件，三段均仍标 Fri 31 Mar，492 个榜位。解压哈希分别为 `7b1e46d27563129f38fb7abaf49b219f24b51db5d47e6186f769252c57dd2e51`、`99b0910b689cf6be15380697fb5540f850b4d6a42c1df92cec2a79f6027a738d`。[窗后 04-03 03:18:59Z](https://web.archive.org/web/20230403031859id_/https://arxiv.org/list/cs/new) 三栏才是 Mon 3 Apr，432 个榜位，哈希 `c1e9555fec58c04356016d92aa1323c78ea636b53e873ad8ef3071fe4b0e69f1`。[同期日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)纽约周日 20:00 对应北京时间周一 08:00；本窗无常规批次，也无已证额外批次。不筛相邻旧/新榜的摘要，不用 Catchup 或提交日期。
- [DataCite 精确日窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-01T16%3A00%3A00Z%20TO%202023-04-02T16%3A00%3A00Z%5D)一页为 0，仅旁证；[Google Research Atom 日窗](https://blog.research.google/feeds/posts/default?published-min=2023-04-01T16%3A00%3A00Z&published-max=2023-04-02T16%3A00%3A00Z&max-results=50)实读 `totalResults=0`。[OpenAI News RSS](https://openai.com/news/rss.xml)的 1,492 条有日期记录经北京时间转换为 0，最近 03-24 和 04-05。实读 [Anthropic 同期题录](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)，相关部分 03-16 后接 05-04。资讯、博客、Research 和注册查询各有不同人口。
- 窗内 CDX 精确查询（`from=20230401160000&to=20230402155959&output=json&filter=statuscode:200&limit=6`）对 OpenAI Research、Anthropic Research、Google Pubs、旧 FAIR Publications、Qwen、DeepSeek、Kimi、Z.ai Research、ERNIE Blog 与 MiniMax 双语博客均返回 200 空索引；不能推未找到的原件不存在。补检主题是模型、训练/推理、Agent、模型计算和多模态，不能由当代搜索排序补齐所有版本。[Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-01T00:00:00&before=2023-04-03T23:59:59&per_page=100&_fields=link,date_gmt,title)返回空数组。[Meta SA-1B 卡](https://ai.meta.com/datasets/segment-anything)标 04-05，仅作相邻的窗外例，不采用其中新发布证据。
- [Seed 官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客与 `x-tt-locale: US/CN` 四组为 11/0/0/0、无下一页；按 PublishDate 最邻近 02-20/05-25。可判现行年档切片，不能证明同期历史全集。Qwen 04-11 企业公告、DeepSeek Coder 2023-10-20 仓资料、XiaomiMiMo 2025-04-26 仓与发行人同期披露各只约束具名项目；不推组织的所有旧研究。腾讯混元继续暂停，不访问替代渠道。

## ChatGLM 生成评测的定点证据

- [公开 PushEvent 原件](https://data.gharchive.org/2023-04-01-17.json.gz)记录事件 `28138829535`，`public=true`，`THUDM/ChatGLM-6B` 的 `refs/heads/main` head 为 `c508f62b7009a5d5c0b390fb0e67f297dbcd014e`，公开时间 2023-04-01 17:59:14 UTC，即北京时间 04-02 01:59:14。补丁头的提交时间早 7 秒，不是入窗依据。
- [精确 patch](https://github.com/zai-org/ChatGLM-6B/commit/c508f62b7009a5d5c0b390fb0e67f297dbcd014e.patch)与[改后 trainer](https://raw.githubusercontent.com/THUDM/ChatGLM-6B/c508f62b7009a5d5c0b390fb0e67f297dbcd014e/ptuning/trainer_seq2seq.py#L155)一致：仅在 `prediction_step` 的生成分支把输入已有的 `position_ids` 放进 `gen_kwargs` 交给 `generate`，原有 mask/续写截取和缺键路径不变。[调用入口](https://github.com/THUDM/ChatGLM-6B/blob/c508f62b7009a5d5c0b390fb0e67f297dbcd014e/ptuning/main.py#L260-L317)向 `Seq2SeqTrainer` 传入 collator；实际 tokenizer/model 由配置的模型仓加载，不能保证每次调用都加载同一个权重或代码版本。
- [同期模型仓 tokenizer 原件](https://huggingface.co/THUDM/chatglm-6b/blob/373fd6b9d484841b490856a5570d6c450f20c22c/tokenization_chatglm.py#L349-L443)在相应 padding 路径可构造和填充二维位置；[同版生成 consumer](https://huggingface.co/THUDM/chatglm-6b/blob/373fd6b9d484841b490856a5570d6c450f20c22c/modeling_chatglm.py#L1075-L1135)仅在缺显式值时按 mask/context 重建，缓存分支会截取传入值的末列。模型仓代码是机制对照，不拿其提交字段给 GitHub 主仓定日，也不声称这是每次运行实际 pin 的版本或全序列消耗行为。
- **结论范围与 Books。** 有/无这两行只构成静态对照：有值不再被此 adapter 丢弃；只有显式值与模型默认重建不同等情况下才有望造成行为差异。没有运行对照、已知指标变化、内核或模型架构性能收益。Ch66 `PLATFORM-EVALUATION-SYSTEM` 的首个不变量已覆盖 adapter 决定实际输入、按代码版本纳入评估身份以及验证语义等价，故不改书。

## 请独立复核的具名排除

1. [ChatGLM-6B 本窗 Git 历史](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-04-01T16:00:00Z&until=2023-04-02T15:59:59Z&per_page=100)共 5 条。[相邻公开推送](https://data.gharchive.org/2023-04-01-18.json.gz)事件 `28138881793` 是北京 04-02 02:05:11，载 [4227999 补丁](https://github.com/zai-org/ChatGLM-6B/commit/4227999d4c61f17bacf9d09272168cbd46f5b1f5.patch)，对已有 collator 指定 `padding=False`；未给可比较评测或机制外推，不拿它证明前一补丁的作用。其余是合并和量化说明，不升级成新量化机制。
2. **近窗组织发布不入表。** 公开 Google Research 目录只有此前的 [ViT 22B 说明](https://research.google/blog/scaling-vision-transformers-to-22-billion-parameters/)，原 Atom 发布时间已落 04-01 BJT；不能把现站 03-31 标签或另一次查询时间当 04-02 新事件。Meta SA-1B 发稿 04-05 同样不属本日。

作者未见其余可支持当窗且可入选的材料；没有 Books 差额、未写 Books。下一步由非作者复核实际报告、唯一候选的调用链、具名排除、多入口边界与已有覆盖。
