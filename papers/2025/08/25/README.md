# Daily Research — 2025-08-25

**规范：** V3
**窗口：** 2025-08-24 ～ 2025-08-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:16:47+08:00

## 1. 结论

**本窗 1 个项目家族，4 组实质代码事件通过独立复核**：llama.cpp 同仓库、相邻构建的执行路径与兼容变更合并计数。另有 3 份 medRxiv v1 完成作者审阅；此前按站点显示的 `2025-08-24` 暂列，后取到同版官方 JATS，`epub`/`epub-version` 换算均落在 **北京时间 08-25**。保留日期原字段与审阅，不计本窗候选、不改其他日报；`25334087` 的图文矛盾已单独深审。

推理实现侧，Vulkan Attention 扩大可走合作矩阵快路径的形状范围；Add→RMSNorm 给单行计算分配跨 workgroup 的归约工作；KV 改动则把已有跨层共享策略的声明从 cache 特例移到模型一侧。把合并/制品证据与作者性能数字分开，该日的兼容修复也不等所有旧驱动均受支持。

Books 仅整合 #15281 的并行粒度取舍，主会话写入 Ch49，独立复核读取实际段落及前后上下文后通过；其余两组已有覆盖、一组仅报告。常规 arXiv 公告未确认当窗事件，不代表没有其他原始研究。

## 2. 来源覆盖

实际查询、原字段与抽检依据集中在 [来源记录](../_sources/daily-20250825/SOURCES.md)。日期级字段保留原粒度；不补造公开时刻。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research → 官方 News RSS 的 2025-08 段；窗前 08-22 UTC、窗后 08-25 UTC；API changelog 八月段无落窗项 | 已检查 | 无，限公开切片 |
| SRC-ANTHROPIC | [窗中](https://web.archive.org/web/20250824031953id_/https://www.anthropic.com/research)、[窗后](https://web.archive.org/web/20250825031629id_/https://www.anthropic.com/research) Research 原页面及 Product/Safeguards/Threat Intelligence；两个历史切片最新 `publishedOn` 均为 08-15，08-20/21 与 08-27 新闻发布均窗外 | 已检查 | 无，限当期目录与公开新闻切片 |
| SRC-GOOGLE-AI | DeepMind News 第 6 页，Gemma 3 270M 至 08-26 图像编辑；Google Research 2025 目录与官方域主题补查 | 受阻 | DeepMind 切片已查；Google Research 的目标日论文目录只恢复到年粒度 |
| SRC-META-AI | Research 当前页及域内主题检索；DeepConf 08-22、DINOv3 08-14 原件证实窗外 | 受阻 | 未复原 Research 的带日当期清单 |
| SRC-QWEN | Blog RSS 09-23 至 08-19 图像编辑、下一项 08-04；对应官方仓新闻核至 08-19 纠偏 | 已检查 | 无，限查得的公开博客与版本说明 |
| SRC-DEEPSEEK | API 历史更新 08-21 V3.1 至 09-22 Terminus；V3.1 官方 artifact 历史相邻 08-22 / 08-26 | 已检查 | 无，限发布记录和具名制品变更 |
| SRC-MOONSHOT | Kimi Blog 08-22/08-01、changelog 08-01 至 09-05；Kimi-K2 官方仓版本说明 | 已检查 | GitHub 提交明细 API 限流，不承担无当窗提交断言；未出现待核具体修订 |
| SRC-TENCENT-HUNYUAN | 沿用访问停止，未访问或绕过 | 受阻 | 目标日官方研究清单及原件不在本次可访问范围 |
| SRC-ZAI | 官方 Research 首查、官方 release notes 下探到 09-30、GLM-4.5/4.5V 公开条目 | 受阻 | Research 目标日带日清单未恢复 |
| SRC-BYTEDANCE-SEED | Research/论文目录与 Foundation Blog；08-21 Seed-OSS、已核作者制品 08-22→08-25 | 受阻 | 博客/制品已查；论文目录没有可核定目标日的当期条目集 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客、08-14 FastDeploy 原稿、官方 Releases 单条 06-30 | 受阻 | 官方仓发行切片已查；旧技术博客目标日目录未恢复 |
| SRC-XIAOMI-MIMO | 官方报告列表 06-04 MiMo-VL 至 09-19 MiMo-Audio；GitHub 核已知项目 | 已检查 | 无，限该历史报告/版本切片 |
| SRC-MINIMAX | 中英 Blog、Agent Tech Blog、官方域下钻 M1/技术研讨会/Hailuo 日期原件 | 受阻 | 旧 News/技术稿无可判定 08-24 的带日切片 |
| SRC-ARXIV | 当期规则、旧 DC 原榜、两侧精确 v1/DOI、同接口有正控的窗内查询、具体误标与主题补检 | 已检查 | 常规公告与已查例外无确认窗内事件；未将空档/提交日期解释为逐版本或早稿无遗漏 |
| 表外：[medRxiv](https://connect.medrxiv.org/archive/index.php?dt=2025-08) | 本地刊期 08-24 四页 105 版本记录、08-23 一页 9 记录；按主题筛五份完整题摘。三份 medRxiv v1 逐件核官方 JATS，电子发布字段均落 BJT 08-25 | 已检查 | 只查系统与评估主题，不作临床建议；精确字段已独立复核 |
| SRC-LLAMA-CPP | 六条 BJT 内合并记录到页尾；四组实质事件为一个项目家族，#15506 挂对应机制，#15529 作具名排除 | 已检查 | 不扫其它 repo 或一般 PR；未经构建复现 |
| 表外：[WanGP](https://github.com/deepbeepmeep/WanGP) | 8.1 作者 changelog 与对应 commit、release 检查 | 受阻 | 作者日期粒度与精确提交换算跨 BJT 日界；无可定本窗的独立发布原件 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-08-24) | 日期入口跳转到 08-22；使用主题搜索的具体线索回原件，不用重定向判断目标日 | 检索受限 | 不覆盖 08-24 的推荐索引；无依赖该索引的证据结论 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp 当窗执行路径与缓存所有权变更](https://github.com/ggml-org/llama.cpp) | 2025-08-24 | 模型 KV 声明、Attention 形状及归约/兼容限制共同决定 runtime 能否选用高效且可执行路径；同一项目、相邻构建按一个家族评分，非按 PR 数求和；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 融合范围与调度粒度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)，仅 #15281 通过写后复核；其余三组见 §4 |

## 4. 证据与知识整合

评价人口、实验设置、原件位置和不能采用的结论见 [逐项证据](../_sources/daily-20250825/EVIDENCE.md)。原记录保留作者审阅过程，实际采用与独立复核见本文。

### [llama.cpp 当窗执行路径与缓存所有权变更](https://github.com/ggml-org/llama.cpp)

一个项目家族内列四组当窗事件，不另计 release、关联修复或先前草案。以下所有 §4 代码处置均据精确版本；未运行或复现实验。仅 #15281 写入实际 Books。

### [llama.cpp Add→RMSNorm 跨 workgroup 归约（#15281）](https://github.com/ggml-org/llama.cpp/pull/15281)

本日是 `611f419` 合并及 b6258 发布，不是 08-13 草案首公开。精确 patch 让 Add 写每个 workgroup 的平方和片段，后继 norm 从 scratch 汇总；不是 PR 简述中的单一全局 atomic sum。仅限特定单行图模式和支持 subgroup add 的设备，仍支付 partial 初始化、存储、同步及再归约。5090/4070 的 `tg128` 前后结果混入普通循环展开，不能归因于融合单项；同窗 #15506 另揭示 MoltenVK `multi_add` 编译限制。**已整合** `INFER-TENSORRT-LLM` [Ch49 融合范围与调度粒度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)：主会话只写并行粒度、代价和回退；Gibbs 独立比对补丁、已落盘正文和相邻段，写后通过。

### [llama.cpp 恢复 Apple Vulkan Conv2D 声明（#15526）](https://github.com/ggml-org/llama.cpp/pull/15526)

本日 `a9c6ffc` 合并与 b6261 发布。精确 patch 去掉 Apple vendor 排除，dtype/contiguous 谓词仍在。作者以窗外发布的 MoltenVK 1.4.0 修复为依赖，patch 本身没有最小版本 guard，未测旧环境、全模型或性能。实际改变支持矩阵，故深入核该分支；**仅报告**该版本事实，不改变书中 backend 能力须由 build、dispatch 和运行回执共同验收的原则。

### [llama.cpp Vulkan Attention 的 shape 路径（#15537）](https://github.com/ggml-org/llama.cpp/pull/15537)

本日 PR 首公开、`c9a24fb` 合并、b6262 发布。精确 diff 的 supports-op、shared-memory 检查、coopmat1 padding/清尾、coopmat2 bounded loads，以及新 shape 测试一起支持限定结论：逻辑 head 可为 8 的倍数，内核物理矩阵仍需满足 16 对齐；fast path 还依赖 dtype、后端支持和布局。pad/clamp 与更多 pipeline 形状有成本；作者 2.5× 未披露足够配置，不作为采用证据。**已有覆盖** `INFER-TENSORRT-LLM` [Ch49 保留读取语义，再改变布局与工作划分](../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分)：逻辑访问不由物理向量布局决定，真实 kernel shape 与原路径的回退要按实际负载验证；本项保留为实现例。

### [llama.cpp 将 KV 层所有权交给模型（#15504）](https://github.com/ggml-org/llama.cpp/pull/15504)

本日仅 `b730706` 主线合并，08-22 是提案，实见含该提交的 b6264 发布在 BJT 08-25。patch 表明 `has_kv` 和 `layer_reuse_cb` 分开标记生产与读取，缓存为实际 producer 开槽，让受限 consumer alias；不任意合并不同缓存域，也不等于新发明跨层共享。可比较前后实现，不可据此给吞吐、显存或等价性实测。**已有覆盖** `MODEL-KV-CACHE` [Ch19 Depth-wise KV Sharing](../../../../books/part-02-model/19-kv-cache.md#depth-wise-kv-sharing-是-model-contract不是-runtime-eviction)：模型声明映射，runtime 只物化合法生产者，布局失配保逐层 KV。

## 5. 缺口与下一步

- **本窗无未处理的可执行项。** 以下为本窗终态保留项，仅在出现所述证据后定点重开；不用于正面证据、Books 或无遗漏断言。
- **本窗外部保留项：** Google Research、Meta Research、Z.ai Research、Seed 论文目录、ERNIE 旧技术博客、MiniMax 旧 News/技术稿缺当期可判日的原始片段。定点重开条件是得到对应入口的有日期的 08-24 历史原始清单（或具日期的同期存档/原文），只恢复影响项。Anthropic 已取到窗中及窗后实页，移出此缺口。腾讯混元仅在访问停止解除、或主会话提供授权的本窗原件后重开；本次没有请求。
- **本窗外部保留项：** WanGP 8.1 缺可定位到 08-24 BJT 的独立公告/制品时间；作者的日期级 changelog 与带时区的实现 commit 要分开。接受同期作者原始发布、release/artifact 原字段或可确立整个可能区间的原件；其他截取 changelog 的 fork、无时间截图或发布日期为猜测不够。只重开版本事件，不扫全仓。所有这些保留项**不用于正面证据、Books 或无遗漏断言**。
- **窗外，不阻塞本窗：** medRxiv `25334049`、`25334084`、`25334087` 三份 v1 的官方显示日期 `2025-08-24` 不变，精确 JATS 电子发布字段对应 BJT `2025-08-25`，交接保留[原字段与限定审阅](../_sources/daily-20250825/EVIDENCE.md#medrxiv精确日期与-books-判断)。`25334087` 如需采用 FR 数字或显著性，重开条件是作者更正图文、逐格分母/配对计数、FR 判分协议与检验输出；不补正原文或采矛盾数字。IPIGuard 是 BJT 08-22，Boardwalk 08-25，`2508.17361v1` arXiv 公告为 08-26；不改其他日期的归属，不新建日报。

## 6. 复核

复核者：Gibbs（独立）。

结论：通过

核实一项目家族四组事件、关联兼容性修复和具名排除，回读 #15281 写后实际段落与相邻机制；三份窗外 medRxiv 只独立核日期范围，不采为本窗证据。核 14 个日频来源记录及按需触发，复取五个机构样本和 arXiv 两侧正控/三个具名日期边界；另抽核两条 medRxiv 普通排除、Griffith Voice 与 WanGP。外部目录与版本缺项独立隔离，不扩扫名单或宣称无遗漏。腾讯混元未访问。最终 V3、引用和范围检查不替代语义验收。
