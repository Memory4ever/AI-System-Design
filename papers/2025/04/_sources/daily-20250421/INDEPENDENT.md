# 2025-04-21 日级独立复核

复核者：主会话（非本日作者；只核北京 04-20，不复用相邻日的判断）。

## 准入、去重与代表排除

- 实读 [窗口末 CS 公告原件](https://web.archive.org/web/20250420154756id_/https://arxiv.org/list/cs/new)：北京 23:47:56 为 Friday 18 页头及 704 条旧榜；[2025 版原规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)中 Sunday 20:00 EDT 等于北京 Monday 08:00，作者后档看到 Monday 21 的实际页头。核的是常规公开榜断点，不要求读旧 704 条，不把 submission 或 Catchup 充当首公开证据。
- 准入一个**已有家族的重要版本变动**：[Thinking 官史](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Thinking/commits/main)与 [Instruct 官史](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Instruct/commits/main)均在 UTC 04-20 00:43～12:30 之间，北京仍 04-20；没有 04-19 UTC 16:00 后但不在 04-20 列出的条目。两权重变体以同种行为改变处理，不重评分或另算新的模型首发。
- 同日两 tokenizer 提交 [Thinking](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/5b6731b3d267b64cef49b7f616294c102601f974)及 [Instruct](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/commit/bd66f6c07bbfc02c9a501b9e32d4e7600ea838e6)前后实读：删除日志与未消费的临时 token list，实际 `special_tokens_mapping`、传给 tiktoken 的表和 BOS/EOS 路径不变，非重要修订。另核 Anthropic 04-18/04-21 工程与研究卡、Google 04-18 InstructPipe/04-21 量子主题、Seed 04-15/04-22 论文卡与 04-17/04-22 Blog 相邻，排除范围仅具名、场景和日期，不作全站或全文排除。

## 正式证据、Books 与范围

- 抽出实档四个固定 JSON，不以 README 当前版代替：初始 Instruct/Thinking 分别只有 `temperature=0.2/0.6`；最终都有 `do_sample=true` 及相同温度。最终 SHA-256 分别 `da26dd1916774784790db2b83336bad62d0917356743478ba6eb0c425c53eac5`、`35ad1985a08535077a2c1dbe678ff7c41d84f3e671864a310403a2967c663d85`。同日公开两次变更之间的中间状态不作最终行为；BOS/PAD/EOS 出现不代表实测停止行为变化。
- 对照 [4.50.3 generation config](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/generation/configuration_utils.py#L402)默认 `do_sample=False` 与普通单束 greedy/sample 分支、[model loader](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/modeling_utils.py#L4482)、[kwargs 优先](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/generation/utils.py#L1555)，以及 Kimi 固定类使用 `GenerationMixin`、未重写 `generate`。确认「只有消费仓配置且无覆盖的默认调用发生变化」。不加载/执行模型远程代码，不以静态证据确认质量、延迟或其它 Serving 框架的行为。
- [Ch20 参数组合](../../../../../books/part-02-model/20-sampling.md#参数组合的顺序很重要)已要求版本化整份 decoding config，并区分策略与 logits processor，另有可复现章节。此处只是固定资产的版本事实，Books 仅报告成立，没有写入或待 POST。
- [实际来源与停点](SOURCES.md)与 14 个到期行相合。复核抽样覆盖官方公告、研究目录、固定发行资产、暂缓领域及缺失历史来源。Google Research、FAIR、智谱、ERNIE、MiniMax 未复原的部分与用户暂停的混元分别处理；不拿它们支撑正面证据或无遗漏，不开全仓。未声明旧候选日期变更。

V3 与 Git 空白检查只作结构一致性补充；准入、正式证据、Books 和本窗来源边界分别以以上结论为准。

结论：通过
