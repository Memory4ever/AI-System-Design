# 2023-04-03：非作者来源、准入与最终复核

复核者：04-01～04-10 分片作者（非 04-03 日报作者）。

结论：通过。以当前 [日报 §§1–5](../../03/README.md) 的一个候选版本为准；不是先前的零候选草稿。机构同期目录缺口和用户暂停按 §5 隔离，不作无遗漏断言。

## 已独立核实的来源

- 对北京 04-02 窗独立重解压并核 SHA-256、原 dateline、三段标题与榜位数：[01:02:59Z](https://web.archive.org/web/20230402010259id_/https://arxiv.org/list/cs/new) 为 `7b1e46d27563129f38fb7abaf49b219f24b51db5d47e6186f769252c57dd2e51`，[15:02:11Z](https://web.archive.org/web/20230402150211id_/https://arxiv.org/list/cs/new) 为 `99b0910b689cf6be15380697fb5540f850b4d6a42c1df92cec2a79f6027a738d`，都是 03-31 的 492 条。后榜 [04-03 03:18:59Z](https://web.archive.org/web/20230403031859id_/https://arxiv.org/list/cs/new) 为 `c1e9555fec58c04356016d92aa1323c78ea636b53e873ad8ef3071fe4b0e69f1`，写 Mon 03 Apr，New/Cross/Replace 分界为 1/242/278、总数 432。两个不同日期的榜都只作边界，不作为本窗逐篇审阅队列。另重取[同期历史日程原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)，确认纽约周日 20:00 对应北京周一 08:00。
- [DataCite 日窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-01T16%3A00%3A00Z%20TO%202023-04-02T16%3A00%3A00Z%5D)解析 1 页 0 条，只作旁证；[Google Atom 日窗](https://blog.research.google/feeds/posts/default?published-min=2023-04-01T16%3A00%3A00Z&published-max=2023-04-02T16%3A00%3A00Z&max-results=50)独立解析为 0 个 entry，totalResults=0；[OpenAI News RSS](https://openai.com/news/rss.xml)独立换算 1,492 条，本窗无，邻 03-24/04-05。这些不是完整 Research 目录。
- 机构分层抽查：11 个同期 CDX 缓存均可解析为空列表，不能推出无发布；[Anthropic 05-27 捕获](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)实际可见 03-16 和 05-04，不把该捕获称为全站历史；Seed 四组缓存见 11/0/0/0、无 next page，非空组读取 11 个嵌套 `ArticleMeta.PublishDate` 值，没有本窗条目。只支持当前切片。未独立遍历各机构全部历史，也没有访问暂停的混元。

## ChatGLM-6B：准入与证据

- 独立重取 [GHArchive 17Z 原件](https://data.gharchive.org/2023-04-01-17.json.gz)，解压按事件 ID 并用 JSON 检验：`28138829535` 是 `public=true` 的 `THUDM/ChatGLM-6B` `PushEvent`，`refs/heads/main` head `c508f62b7009a5d5c0b390fb0e67f297dbcd014e`，事件 `2023-04-01T17:59:14Z`（北京 04-02 01:59:14）。日期依据为记录的公开推送，非 patch 中的提交者时间；不宣称全网更早路径不存在。
- 独立取 [c508f62 补丁](https://github.com/zai-org/ChatGLM-6B/commit/c508f62b7009a5d5c0b390fb0e67f297dbcd014e.patch)，仅给 `ptuning/trainer_seq2seq.py` 的 `prediction_step` 加两行：如果输入批已有 `position_ids`，传到生成调用的 kwargs。对照原行只有现成 `attention_mask` 及后续可选 mask；不是改位置编码模型、输入无此键时的行为或新增通用训练机制。准入命题：评测生产的位置信息不能在生成接口被无声丢掉；须从精确树核生产者/消费者以及默认回退，不从补丁推已观察的输出区别、精度改善或测试结果。
- 独立取 [GHArchive 18Z 原件](https://data.gharchive.org/2023-04-01-18.json.gz)；`28138881793` 为同仓后续公开主线推送，`2023-04-01T18:05:11Z`（北京 04-02 02:05:11），head 是另一个 [4227999 补丁](https://github.com/zai-org/ChatGLM-6B/commit/4227999d4c61f17bacf9d09272168cbd46f5b1f5.patch)。后一补丁只在 collator 声明处传 `padding=False`；没有观测结果，也不是前一位置参数修正同一次事件，不作为其输出效应的证据。若作者要改判后一事件，需交代实际输入变化和影响边界，不能仅以相同日期合并因果。

## 更新后正文及 Books 处置

- 分别重取并读到 c508f62 [调用入口 107–113、260–317](https://github.com/THUDM/ChatGLM-6B/blob/c508f62b7009a5d5c0b390fb0e67f297dbcd014e/ptuning/main.py#L260-L317) 和 [Trainer 166–203](https://github.com/THUDM/ChatGLM-6B/blob/c508f62b7009a5d5c0b390fb0e67f297dbcd014e/ptuning/trainer_seq2seq.py#L166-L203)。生成评测才走这段，普通/仅损失分支返回父类调用；`inputs` 经准备后有键则进入 `gen_kwargs`，原 mask、生成列切片不改。Tokenizer 与模型仓由配置加载，不能证明当次执行 pin 了下面这个 HF 版本。
- 独立重取 HF `373fd6b9d484841b490856a5570d6c450f20c22c` 的 [tokenizer 399–439](https://huggingface.co/THUDM/chatglm-6b/blob/373fd6b9d484841b490856a5570d6c450f20c22c/tokenization_chatglm.py#L399-L439) 及 [consumer 1041–1156](https://huggingface.co/THUDM/chatglm-6b/blob/373fd6b9d484841b490856a5570d6c450f20c22c/modeling_chatglm.py#L1041-L1156)。前者在对应 padding 路径可造两行位置并左补齐。后者首步用显式非空值，缺值才调用 `get_position_ids`；有 past 时传最后 token，显式位置切当前张量末列，缺值另由 mask/context 重建该步位置。更新钩子会 clone 末列、推进第二行并追加，故不能把末列理解为始终复用原输入的旧位置。Wrapper 的 forward 再把位置交给 Transformer。正文描述符合这个边界，也没有声称运行复现或实测差异。
- **已有覆盖通过。** 读回 [Ch66 评估对象身份](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)，明列 tokenizer、protocol adapter、runtime/decoding，并在实文要求核 adapter 的语义等价并固定 revision。本案是已有“评估接线可改变实际模型输入”约束的一处实现故障，不产生新的长期位置编码结论或需要另写的 Books 义务。
- **全候选与代表性排除。** 唯一候选及同日关联 collator 补丁均已实核；相邻补丁单独记录推送，不用于证明输出效果。另抽查源日期差异：ViT-22B 原 Atom 事件时刻为 03-31 13:48 PDT（北京 04-01，不在 04-02），Meta SA-1B 原卡标 04-05。不将无同期档的机构视为零事件，也不将抽查称为全互联网复核。
- 重新执行 `python3 -B scripts/validate_research.py --report papers/2023/04/03/README.md` 和 `git diff --check`，通过。最终状态及 §6 由日报作者按此回执落实；复核者未改日报及 Books。
