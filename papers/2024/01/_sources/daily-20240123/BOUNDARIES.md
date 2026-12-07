# 2024-01-23 Daily｜来源边界与版本分流

窗口仅为北京时间 2024-01-22；检查于 2026-12-04 CST。原始记录 [DISCOVERY](DISCOVERY.md)，独立首批 [CALIBRATION](CALIBRATION.md)，判断正文 [日报](../../23/README.md)。本文件是源路径/排除理由，不是第二张验收表。

## 公告与主题边界

- [原榜](https://web.archive.org/web/20240122050251id_/https://arxiv.org/list/cs/new) 的存档快照 05:02:51 UTC，缓存 SHA-256 `5b9854254068adbda5781f49602272c07e3a12e556188927f7a1d83e6dc59b35`。解析 `dt` 榜位到 `dd` 题名：519 个不同 ID，New 1–291 / Cross 292–337 / Replace 338–519，无后页。归属以该期原榜为证，不用 PDF 页眉提交日。[同期 arXiv 规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)只作明确日期和延期边界的交叉检查，不用名义日程证明覆盖。
- 从三栏以主题词和相关标题查漏：语言/基础/序列模型、attention、训练/并行/adapter、tokenizer、量化、kernel/compiler/scheduler、检索/工具/Agent、视觉语言/扩散/机器人。词只是入口；如 N105 DeepEdit 由相邻题名补检；按原身份去重。New 末到 N291、Cross 末到 C337、Replace 末到 R519 是**榜单停止点**，不是对所有条目的全文审阅，也不为了填满清单扩扫领域论文。
- 题摘补检排除分层样本：N27 [2401.10273](https://arxiv.org/abs/2401.10273v1) 为领域趋势综述、未改变通用模型选择；N120 [2401.10506](https://arxiv.org/abs/2401.10506v1) 为特定金融 Text-to-SQL 管线，不把业务准确率当通用工具执行证据；C297 [2401.10282](https://arxiv.org/abs/2401.10282v1)、C307 [2401.10334](https://arxiv.org/abs/2401.10334v1) 按暂缓领域排除，不展开方法。N206 [2401.10700](https://arxiv.org/abs/2401.10700v1) 的结果是通用 offline RL 仿真控制，没有接到本日的 LLM、VLA 或模型驱动基础设施机制，不将其保障主张迁给具身系统。
- 安全信号分别隔离：N53 [2401.10360](https://arxiv.org/abs/2401.10360v1) 的输出隐蔽信道研究不采操作方法或不可检测性主张；N62 [2401.10375](https://arxiv.org/abs/2401.10375v1) 只保留合成数据供应链需独立验来源、质量和结果回归的风险提醒，不提取攻击实现，也不把特定联邦设定的结果外推到本日 LLM 发布流程。交非作者校准的是排除边界；日报已另收 N184/N280/N281 的可公开防御结论。
- 对上述候选的现行 arXiv `abs` 页点查身份、版本记录及撤回提示；未在本次所读页发现明确撤回标记，不因此宣称遍历全部实现和勘误。N8 的 2023-12-07 是原始提交，原榜是 01-22 的独立公开证据，未找到更早公开正文。
- 原榜第二批已定位：N75 时序 SR；N89 语言专家；N99 grokking；N105 编辑约束、N113 生成簇再向量排序；N128 跨语言编辑；N184/N280/N281 防御性评价；N190 词元验证；N213 CST；N217 多模态工具标签；N239 知识一致性；N259 视频背景。证据位置、局部结论在日报 §4。复核时用 N105/N113 检验主题词漏项，用 N184/N280/N281 检验安全信号是否被当成普通主题排除。

## 替换栏具名判定

| 榜位 | 版本定位与处置 |
| --- | --- |
| R409 | [2307.14995v1](https://arxiv.org/html/2307.14995v1) → [v2](https://arxiv.org/html/2307.14995v2)：旧版已有算法；§4.1 对位置编码的表述和实际 Mix 选择变化，Appendix C 有稳健递推代数等价证明，§4.2 添质量对照。重要差分进入 §4，不重记原机制。 |
| R429 | [2309.14393v1](https://arxiv.org/html/2309.14393v1) → [v2](https://arxiv.org/html/2309.14393v2)：摘要措辞、致谢及正文对图 5 的指引变化；逐段比较 Optimal Parallelism Setting 及式 (6)/(7)，既有 dense/MoE 假设、估算式和图 7 碳减排推算未见决策性变化，不能把作者估算变实测，不重列。 |
| R436 | [2310.05492v2](https://arxiv.org/html/2310.05492v2) → [v3](https://arxiv.org/html/2310.05492v3)：等样本量对照、其他域、不同子集 seed 属证据增量；见 §4。 |
| R482 | [2401.00368v1](https://arxiv.org/html/2401.00368v1) → [v2](https://arxiv.org/html/2401.00368v2)：污染审计和上游盲区非普通排版修订；见 §4，不改 [v1 初版日期](../../03/README.md)。 |
| R499 | [2401.08326v1](https://arxiv.org/html/2401.08326v1) → [v2](https://arxiv.org/html/2401.08326v2)：网页散列不同，但提取的 118 段标题、说明和图表题注顺序一致；核对 §2/3 三相工具指标和噪声分层没有具体新信号，不重复已有 [01-17 事件](../../18/README.md)。 |
| R501 | [2401.09149v1](https://arxiv.org/html/2401.09149v1) → [v2](https://arxiv.org/html/2401.09149v2)：v3 的 06:40:44Z 提交晚于原榜快照。v2 多 Related Work 及措辞，原以为新增的 OPro slowdown 定义、图 13 及 7B/256K/128 GPU 规划的 32、2、4 分片选择都能在 v1 查到；因此解除草稿的拟入选，不移动 [01-18 事件](../../19/README.md)。 |
| R505 | [2401.09566v1](https://arxiv.org/html/2401.09566v1) → [v2](https://arxiv.org/html/2401.09566v2)：108 段标题、说明与图表题注对读，仅见风格提示定义示例的一段文字整理，不重列 DPO 机制。 |
| R509 | [2401.09796v1](https://arxiv.org/html/2401.09796v1) → [v2](https://arxiv.org/html/2401.09796v2)：48 段主要标题、说明与题注顺序一致；分段/TEE 约束在 v1 已见，未确认新的安全结论，不重复记。 |

## 历史入口及来源外排

- Research 原站查询的已有捕获：OpenAI 的 18 日 16:58、19 日 07:42、20 日 16:10、21 日 03:26 UTC，未到足以夹住窗尾的版本；Anthropic Research 到 19 日 23:41、News 到 20 日 05:32 和 23 日 00:43 UTC，两侧可见最新研究均是 Sleeper Agents；Google Research Pubs 到 21 日 03:42 和 24 日 02:04 UTC。后者保存的是 publication cards，不能以页面外壳时间或论文年份给卡片定日。[Google DeepMind P6](https://deepmind.google/research/publications/page/6/) 实际跨 01-26 → 01-20 → 01-17；[P7](https://deepmind.google/research/publications/page/7/) 从 01-17 更早。Google DeepMind News P10 的一月两个 Research 卡片原件为 01-04 和 01-02；这不是 Google Research Publications 子源全量。
- Meta 读公开历史页 P20 的 January 25/18/09/06 卡片。小米由[公司里程碑](https://www.mi.com/global/about/)与[仓的 created_at](https://api.github.com/repos/XiaomiMiMo/MiMo)确证所查 MiMo 项目晚于 2024 年，不复用投资者网站的拒绝页。Moonshot 的 01-18 原站有壳无可用发布清单；DeepSeek/ERNIE/Z.ai 的窄仓查询空常指默认分支本次返回，而非公司无发布；MiniMax 的同期档案缺失，保持 §2 的恢复条件。Seed、Qwen 和 OpenAI 的新检查见下。未访问暂停混元、未浏览 Weekly 或 arXiv Catchup。
- N3 [Zero Bubble](https://arxiv.org/abs/2401.10241v1) 随本日 New 公开 arXiv 载体，但 [Sea AI Lab 出版页](https://sail.sea.com/research/publications/34)明确列 2023-11-30 且描述相同的拆分反向与同步目标。[OpenReview 论坛](https://openreview.net/forum?id=tuzTN0eIO5)要求验证；可读的正式 ICLR 稿不是当时公开版本。暂不重计 v1 贡献，缺精确早稿用于差分；不补更早日报。
- llama.cpp 窄查：[#5041](https://github.com/ggml-org/llama.cpp/pull/5041) 合并 01-20T23:14:18Z；[#5047](https://github.com/ggml-org/llama.cpp/pull/5047) 01-21T12:42:44Z；[#5050](https://github.com/ggml-org/llama.cpp/pull/5050) 对应记录 01-21T06:01:20Z；[#5051](https://github.com/ggml-org/llama.cpp/pull/5051) 01-21T15:17:35Z；[#5054](https://github.com/ggml-org/llama.cpp/pull/5054) 01-21T03:17:28Z；[#5063](https://github.com/ggml-org/llama.cpp/discussions/5063) 首帖 01-21T12:33:45Z。以上 UTC 时间均不入本窗，讨论不是发布。#5060 HTML 的首帖时间为 01-21T07:58:20Z（窗外），[事件锚](https://github.com/ggml-org/llama.cpp/pull/5060#event-11554908240) `datetime=2024-01-22T10:43:33Z`、`66d575c45c5a370d668f9c3283cdf348e2329fa2` 才是本窗合并；[后续 MoE 修正 #5113](https://github.com/ggml-org/llama.cpp/pull/5113)不回填到本版。API 的速率限制原样保留；时间证据来自官方公开 PR 页，而不是重试受限 API。

## 定点补查：Seed、Qwen 与 OpenAI

执行于 2026-12-04 09:44 +08:00；筛选窗 `[2024-01-21T16:00Z, 2024-01-22T16:00Z)`。以下只记录本次定点恢复，不扫描各机构全年条目作为候选。

- **Seed。** 使用[公开论文目录](https://seed.bytedance.com/en/public_papers)的 [GET 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，`publish_year=2024,count=20,order_desc=true`，以官网公开的 `x-tt-locale: US/CN` 各查 `article_type=1`（论文）和 `2`（博客），跟随 `next_page_token` 到 `has_more=false`。US 论文游标 0/20/40、实际 19/18/10、去重 47，声明 52；CN 同三页无实体。US 博客 0/20、2/0、声明 31；CN 博客 0/20/40、2/0/0、声明 43；两语言可见博文北京时间为 10-11、12-12。本次新取的 11 个响应状态均成功，未补造未返回的实体。保留缺页恢复条件，不把目录缺项视为零发布。公开调用的结果与同批缓存口径一致。
- **Seed 与原榜对账。** 最早英文论文为 `ArticleID=28`、`PublishDate=1705593600000`（北京时间 01-19 00:00），后邻 `ArticleID=21` [MegaScale](https://arxiv.org/abs/2402.15627v1) 的目录字段为 02-23，窗外。把 47 篇的 ExternalLinks 中 arXiv ID 与 01-22 原榜做等值交集，唯一是 ID 28 → `2401.10891` → N291。[v1 页](https://arxiv.org/abs/2401.10891v1) 的 01-19 18:59:52 UTC 是提交时间，[作者仓 News](https://github.com/LiheYoung/Depth-Anything#news)将论文和项目工件公开标为 01-22，和 N291 一致；Seed 的日期字段不覆盖这两项公开证据。故本窗补同一家族的 Depth Anything，不把 01-19 目录条目计为本窗独立的 Seed 发布。论文 v1 与现行仓分别核身份和发布，不把 01-23 ONNX/TensorRT 支持倒灌。
- **Qwen。** [英文 Blog P8](https://qwenlm.github.io/blog/page/8/) 到 01-25 Qwen-VL 为止；[P9](https://qwenlm.github.io/blog/page/9/) 可见四条且无下一页，目标邻项为 01-23 Introducing Qwen 与 2022-11-14 OFA，余两条为 2022 年。P9 的三条旧帖内部不是严格时间序，读取整个末页确定范围，不用排序假设。对照 [OFA 原页](https://qwenlm.github.io/blog/ofa/) 与 Introducing Qwen 的[英文](https://qwenlm.github.io/blog/qwen/)、[中文](https://qwenlm.github.io/zh/blog/qwen/)原页；后者同标 01-23、回顾已有模型，不移入。Qwen-VL 原页为 01-25。仅就官方 Blog / 具名原件恢复范围，未见 01-22 事件。
- **OpenAI。** 实取 [官方 RSS](https://openai.com/news/rss.xml) HTTP 200，XML `channel/item` 解析读取 `pubDate` 并转北京时间筛选，不假定整个 feed 严格倒序。该次 1,444 个 item 中，2024-01 共 9 个、01-22 为 0。定位到相邻 item 1148（01-25 08:00Z，Embeddings/API）和 1149（01-16 08:00Z，Democratic Inputs）；分别点开[模型公告](https://openai.com/index/new-embedding-models-and-api-updates/)及[治理原文](https://openai.com/index/democratic-inputs-to-ai-grant-program-update/)，日期一致，两者均窗外。Research 旧快照只保留作前界；可复开的情形是出现具名同期原件或可覆盖 RSS 漏项的同期研究索引，不是再扫全部新闻。

## CivRealm 隔离记录

[CivRealm v1](https://arxiv.org/html/2401.10568v1) 与 N155 对应；不改已经证实的 01-22 arXiv 公告事件。此前拟入选不是首发证明：[OpenReview 论坛](https://openreview.net/forum?id=UBVNwD3hPN)要求验证，[正式会刊](https://proceedings.iclr.cc/paper_files/paper/2024/file/76d2f8e328e1081c22a77ca0fa330ca5-Paper-Conference.pdf)能确认是同一家族，不能证明较早稿何时公开或 01-22 增量；[PyPI](https://pypi.org/pypi/civrealm/json)首次上传 01-24T04:14:36.711696Z 只是工件事件。保留作者原有读稿笔记：v1 §3 定义部分可观测、动态动作和多目标，§5.1–5.2 对照 tensor RL、语言代理和层级分解；mini-task 三 seed 有局部成功，但 full-game 指标与不同子任务/代理预算不可并成一排名。以上不作为当窗新增知识、Books 或首发正证。恢复时只需有原始公开日期的精确早稿及与 v1 的评测差分，不绕过论坛验证。

## Ch49 写后交接

共享 Books owner 已批准两处窄写入。作者以本轮写前快照与现文件逐行比对，实际仅加两段，各保留左右段落原样；待非作者作写后语义检查。

| 材料 | 实际插入首句 | 两侧衔接 |
| --- | --- | --- |
| AutoChunk v1 | [单个算子已经融合，临时激活的峰值仍可能由多个中间张量的存活期重叠决定。](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) | 前接 SequenceLayers 的流式状态与时间合同，后接固定 tensor 图在动态路由/不等长序列上的表达限制。只取 v1 §3 的依赖、liveness、预算与拼接及 §4 的负载边界。 |
| A2Q+ v1 | [如果后端还要缩窄整数累加器，QAT 就有了独立于权重码宽的约束：点积不能溢出。](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel) | 前接 PTQ/QAT 基础及导出合同，后接 `W4A16` / `W8A8` 命名不完整规定累加器的段落。命题 3.1 与实际命题 3.2 分清，真实 bias/初态/zero-point/partial 路径另验。 |

Ch48 无作者写入，写前写后文件哈希一致。已有覆盖见 [Draft 变体](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) 中保留或重训 backbone 的不同对照，以及 [近似分布](../../../../books/part-05-inference-system/48-speculative-decoding.md#允许改变分布之后质量仲裁不是透明加速) 的独立质量合同。另核 Resolution Chromatography v1 Fig. 4/5/7 和 SSR v1 Table 6 的 VCK190 子列，均已在日报 §4 收窄。
