# 2023-06-28 Daily：LongCoder 制品和论文差额的独立核验

复核者：主线程，非当日报告作者。结论：通过窄项准入；普通代码补全文本评价，不纳入安全、执行或攻防工作流。

在 [2023-06-27 06Z GH Archive](https://data.gharchive.org/2023-06-27-6.json.gz)解压流中按微软 CodeBERT 的 repository ID `272909064` 精确过滤，确有：

- `30026107140` 为公共 `PushEvent`，`2023-06-27T06:15:36Z`，`refs/heads/master`，[新增 LongCoder 目录的 HEAD](https://github.com/microsoft/CodeBERT/commit/7831e8df6b678a3060eeeb7de28a6caca65892c6)。另有 `30026161259` 紧跟 [README 更改](https://github.com/microsoft/CodeBERT/commit/177cb0a11732c83b726307ae599c054c8741054e)，`06:18:29Z`。两者在同一北京时间 06-27 窗，证明此公开分支中的新增目录而非权重第一次可获得。
- 复取 [HF 确切较早根树](https://huggingface.co/api/models/microsoft/longcoder-base/tree/d7ce2671b43b69abca215495dc8d1f7b573d23ea?recursive=false)为配置、分词、权重及训练参数等八项，没有 README（确读 HTTP 404）或单列实现/评价。配置的 LongformerModel、4098 位和逐层窗口 1024 不披露桥接位置和语法选点，也不能替正文的单侧窗口单位。与第三方 06-12 处理记录并用，不能把旧权重认成本窗新资产。
- 独立复核 [exact v1 p.7 Table 6](https://arxiv.org/pdf/2306.14893v1#page=7)。不预训练的 LongCoder、去 bridge、去 memory、换等距 memory 的 Java Edit Similarity 分别为 60.81、57.48、60.35、60.42；这是两类稀疏访问职责的有界反侧，不是同实物 KV 驻留、生产墙钟或推导通用代码行为。§5.2 的 512 单侧上下文比较和最多 592 past KV 是运行配置，不能绑到每个消融实测成本。作者正式 [PMLR 同稿](https://proceedings.mlr.press/v202/guo23j.html)的页面元日期 07-03 晚于本窗；Microsoft Research 的 “June 2023” 不够裁日。本窗已具出版预印本 New 条目和公共推送的相互支持，不需围绕假设的早稿穷搜。

推荐 2+2+2=6，标准审阅、仅报告。只写本窗的代码补全消融及可证公开实现区分，不能说早权重从未实现过该机制。
