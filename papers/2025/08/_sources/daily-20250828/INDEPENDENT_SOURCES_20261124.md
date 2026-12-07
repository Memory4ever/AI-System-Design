# 08-28 · 非作者来源停点与机构制品回执

复核者：Codex，本轮非作者。只核 2025-08-27 BJT 的[已有日频入口和停止范围](SOURCES.md)与[具名机构原件](INSTITUTION_EVIDENCE.md)，以及实际可恢复的日期疑点。以下是分批签收，不是整日来源通过或验收；未访问用户停查源，未查 Catchup。

## #138 Wan-S2V：首公开疑点已解决

[档案定位响应](https://archive.org/wayback/available?url=https%3A%2F%2Fhumanaigc.github.io%2Fwan-s2v-webpage%2Fcontent%2Fwan-s2v.pdf&timestamp=20250826160000) 返回 `closest.status=200`、`available=true`、`timestamp=20250826140224`。独立实际下载[作者项目 PDF 的原始回放](https://web.archive.org/web/20250826140224id_/https://humanaigc.github.io/wan-s2v-webpage/content/wan-s2v.pdf)，不是只见索引：11 页，14,751,324 字节，SHA-256 `29184a4355ba7fc00152d4fbe7527e97c9cfd680ca4b74bf9b9e44408d58a27b`。抓取时刻为 **2025-08-26 22:02:24 BJT**，证明该公开入口至迟当时已有完整正文；不是精确首发时间，不用 PDF 创建戳或页面链接替证。

另实取 [arXiv v1](https://arxiv.org/pdf/2508.18621v1)，11 页、14,663,161 字节，SHA-256 `154fe1ebebede23c805109e74087dc965a6d4aabf7545a5dce74d75384ea2550`。以 pdfminer 提取文本并对齐小写词和标点序列（6603 对 6635 个 token），相似度 0.9872；核对差块为 arXiv 水印、断行连字符、页码和图题/段落提取顺序，未见机制或评价正文新增。不据此声称图像像素和 PDF 字节恒等。**处置：关闭 #138 本窗首公开缺口；08-27 arXiv 公告事实保留，但对同核心正文不再列本窗候选；08-27 卡文档/新闻不作新增机制。** 不重开或改写旧日期，仅供作者把真实归属记入本日说明。

## 可签收的实际覆盖切片

| 来源 | 直接核对与可终结边界 |
| --- | --- |
| OpenAI | 解压重读 [08-31 Research 回放](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/) 首屏，`Collective alignment` 原有 `2025-08-27T13:00` 无区，不推首时。调查拟定变化不当部署；Codex 另见下。签有界首屏及具名制品，不签全站。 |
| Anthropic | 解压 [Research 08-28 原档](https://web.archive.org/web/20250828030301id_/https://www.anthropic.com/research)，教育条目 slug 与 `publishedOn=2025-08-27T00:09:00.000Z` 同对象。正文用途是观察，不当训练/推理机制。治理只判公告身份，Chrome 官文日期和预览分离；社交原帖外部缺口保留，不过问案例、技术复现或附件。签已读入口，不把未取原帖当零。 |
| Qwen | [官方 Blog 首屏](https://qwenlm.github.io/blog/)实见 09-23/08-19；[模型卡主支](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit/commits/main) 7 条、最晚 08-25 04:41:11Z。签这两个子流，并可复用作者 Model Studio 两份日期夹点；不从新版脚本站推出整体研究历史。 |
| DeepSeek / Moonshot | 实读 DeepSeek [V3 同窗历史](https://api.github.com/repos/deepseek-ai/DeepSeek-V3/commits?since=2025-08-26T16:00:00Z&until=2025-08-27T15:59:59Z&per_page=100) 三记录及固定代码，见[九项回执](INDEPENDENT_EVIDENCE_20261124.md)；API 日志夹点和代码事件分账。[Kimi Blog](https://platform.kimi.com/blog)相邻 `time` 为 09-05、08-22；K2 Fig.7 复用 [Avicenna 双固定 PDF 对读](INDEPENDENT_ENTRY_20261123.md#具名版差)，只改图引用，不新列模型。 |
| Seed | 对[论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&count=20&locale=en&publish_year=2025&page_token=0)和 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&count=20&locale=en&publish_year=2025&page_token=0)两份英语公开 JSON 实读 `sub_article_list[].ArticleMeta.PublishDate` 毫秒时间戳、换算 BJT，各 18，均 `has_more=true`，相邻日期分别 08-13/09-01、08-21/09-09。可终结此两有序子流的目标日，非全语言/全仓。 |
| 日榜及按需入口 | 日榜原件与范围复用 Avicenna；实际后批另有[回执](INDEPENDENT_TAIL_20261124.md)，还有 Evidence 待做，不关 SRC-ARXIV 整行。OpenReview #167 不重复请求；现有指针不能证明历史公开权限，保留精确重开。IEEE #370 只用作者保存的同题出版社身份与出版日判断为独立书目事件，不覆盖 arXiv；本轮 DOI 普通打开未取正文，不把它当独立 IEEE 正文复核。[USENIX Hotspot](https://www.usenix.org/conference/nsdi25/presentation/bazzaz)保持具名旧件结论，不扩会务范围。 |

## 机构具名制品：可复用判定

- **Codex 0.25.0：窄公开协议事件，建议仅报告。** 复核[发布](https://github.com/openai/codex/releases/tag/rust-v0.25.0) `2025-08-27T08:42:26Z`、[#2752 diff](https://github.com/openai/codex/pull/2752.diff) 与 tag 的 `protocol.rs`/`core.rs`/`client.rs`：正常任务和 compact 的 `TaskStarted` 均从该 turn client 取 `Option<u64>` 上下文窗，是配置或模型族元数据，非剩余预算。该公开事件结构有可观察兼容差额，不能用产品日志证明 IDE/云接力内部协议。另核 [#2613](https://github.com/openai/codex/pull/2613.diff) 仅 manager 内句柄移除，不签持久删除、任务终止或完整回收。`AGENT-PLATFORM` Ch84 的恢复权威不从字段或句柄派生，不提改书。
- **ERNIE #1187：窄兼容/默认变化，建议仅报告，不另计模型。** 查询原件中 [#1187](https://github.com/PaddlePaddle/ERNIE/pull/1187) 的合并节点 `0f830952` 为 09:32:20Z。实对 diff 的 `download_utils.py`、CLI、训练/评估/导出/推理消费者：旧三开关改成一个 `download_hub`，已识别官方远端模型在旧依赖 fallback 的 `None` 报错，旧实现未选则默认 AI Studio；新版委派 `check_repo`，本轮未实请求新版默认或跨源权重。不写无缝兼容、权重等价或生产可用。#1180 两个 YAML 各一行输出目录，关闭普通修订。
- **ERNIE VL SFT：窄实施差额，建议仅报告。** 实核[合并树](https://github.com/PaddlePaddle/ERNIE/commit/5ee24fb4f4134120568dc4fdac56334e3bc2968d) 13:49:25Z 的父 `5445e87d`，以及[实际固定 workflow](https://github.com/PaddlePaddle/ERNIE/blob/5ee24fb4f4134120568dc4fdac56334e3bc2968d/erniekit/train/vl_sft/workflow.py) 第 121–126、435–436 行，按配置 `max_seq_len <=8192` 关闭两个 loss flags、长侧打开，配置进入模型构造。`cfg.recompute` 是另外赋值，不从此推出全局重计算、普适阈值或性能。无 Books 新长效采用项。
- **ERNIE #1185：不能按“纯移位”整项关闭。** [固定 commit](https://github.com/PaddlePaddle/ERNIE/commit/7ef2fd56a19d3d3602407b88ab6b73060d5c2e4b) 是上述合并的第二父。`combining_fused_auto` 本体移位、实际走框架 `moe_combine`，旧 `GateCombine.apply` 的包装调用退出，不是新 fused kernel。另一个实际差额是旧 `moe_use_bpr` 不再传到 MoE 模块、构建端不再挂接 preprocess/postprocess；还移除 `in_auto_parallel_align_mode()` 的 router-loss 单独复制分支，固定 forward 改为总经 `calc_router_loss_and_logging`。可按窄行为/兼容修订仅报告；不以删代码证明数值回归、优劣、性能或所有 BPR 旧工作负载都曾走该路径。若采用更强训练结论，配平原 align-mode／旧配置的行为是普通证据待办，而非本窗外部失败。
- **`20e7c2b1` 与 MTP 保留两个外部缺口。** 8 条记录的实际父链中，两直接父同指 `20e7c2b1`；因此后者在可见树祖先，但详情未得，不能由标题补具体配置。`ba10033f` 与之同父 `0f830952`，不在已核窗末父链，固定树 `modeling_auto.py` 未见新增 MTP 符号。只在补到前者具体配置差额或后者带当时公开时序的合入/固定发布时分别重开。403 不绕，不把当前可达当窗口采用。

## 仍不能终结的来源边界

- Google Research 的 [08-29 Publications 回放](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)独立解析恰 15 个具体 URL，未提供逐条目标日日签；可复用 Mufu、SSDTrain、Hotspot 具名旧件，但不能用这页作整源零命中。恢复仅需同期带时间排序的学术出口或具体论文公开记录；Blog 月档/DeepMind 页段单独成立，不补学术档案。
- Meta FAIR 只见 Research 首屏专题而非同期论文流；晚期 Publications 指针无法代替。Z.ai 当前研究与发布导航不还原目标日；MiMo 两卡历史无窗内记录不代目录，最近站点档在 12 月；MiniMax 中英 `time` 复核只支持中文夹窗，英文最旧 10-27，旧 Agent 入口/历史未恢复。保留已读切片和作者所记普通端点失败，不签整个来源、无遗漏、候选或 Books。只在具名当期记录或对应历史子流可读时重开。
- 未读完的 v1 与后批判断是可执行工作，不标受阻。按本次授权不做整日报告终验、不代改报告或共享材料。
