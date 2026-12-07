# Weekly Research — 2026-W03

**规范：** V3
**窗口：** 2026-01-11 ～ 2026-01-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T14:50:00+08:00

## 1. 结论

恢复 [W03 原档](./_sources/LEGACY_ARCHIVE.md)。原档显示窗口为 01-12～18，七条历史评分和处置仍按旧口径保存；旧 `7/7 Books dispositions` 与 `Partial Recall Repair` 都不是本次验收。本次增量按 01-11～17 七个北京时间自然日，只复用 [01-12](../../01/12/README.md)、[01-13](../../01/13/README.md)、[01-14](../../01/14/README.md)、[01-15](../../01/15/README.md)、[01-16](../../01/16/README.md)、[01-17](../../01/17/README.md)、[01-18](../../01/18/README.md) 七份已验收日报，不迁移历史评分或重跑每日来源。

七份日报 §3 共 516 条记录（512 个 arXiv 基 ID，另 4 项机构/项目记录），按主链接/基 ID 归并无重合。这只是已验收的日级复用规模。周级新证据保留两个发行家族：FlashInfer 用持久多 CTA 的混合行正确性和兼容缓存形状区分状态与表示；Transformers 旧稳定线的 Qwen-VL 修复则说明成功保存配置并不保证重新加载时走到正确模型身份。旧 RAPID 的确切 v1 身份保留，但其提交已晚于本次自然周末，不计新增；Sakana DRoPE 的一月博文不为十二月原稿重授首发。没有追加书稿，实际可用证据和终态缺口见 [过程记录](./_sources/CHECKPOINT.md)。本轮通过独立复核，无普通待办。

## 2. 来源覆盖

每日组仅复用受影响 7 日的实际 §2 / §5 / §6 与具名证据。周级只读日期段、窗内事件核心与必要版本工件；首篇日期跨界或最后页即停，不将同一条工件链扩成库的历史全扫。[过程记录](./_sources/CHECKPOINT.md)保存依据和具体限制。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份日报内官方下载/博客切片与具名 OpenResponses 原规格 | 受阻 | 01-15/16 历史 Research 切片及 OpenResponses 首公开边界未恢复；不以公司消息代正文 |
| SRC-ANTHROPIC | 七日日报和原档的 Economic Index 原件；已确认数据与分类器口径 | 受阻 | 01-15/16 历史 Research 切片不完整；经济研究不重新准入 |
| SRC-GOOGLE-AI | 七日报告所载 [January Research](https://research.google/blog/2026/01/) 九项与 DeepMind 具名材料 | 受阻 | 已核博客不代 Google Publications/DeepMind 缺失日级切片 |
| SRC-META-AI | 七日报告的 Research shell、有限 Blog 邻接与相关正文 | 受阻 | 没有该周可核完整公开目录；空壳不作为无事件 |
| SRC-QWEN | 七日报告原入口、具名技术工件与历史目录停止点 | 受阻 | 当前动态页、旧 research-list 不等历史日级清单 |
| SRC-DEEPSEEK | 七日日报 News、公开研究原件及有日期边界 | 已检查 | 限已核具名事件与各日夹窗，不覆盖普通代码活动 |
| SRC-MOONSHOT | 七日日报 Kimi Blog 与精确 CLI 版本，包括 01-12/15/16 的有限记录 | 受阻 | Blog 日级历史切片不足，不能以 CLI 代研究档案 |
| SRC-TENCENT-HUNYUAN | 用户要求全源停止；仅原样保留本地旧证据 | 受阻 | 无本次来源访问、重试、绕行或委派，不授覆盖 |
| SRC-ZAI | 七日日报的 Research/发布及 GLM-Image 精确工件 | 受阻 | 01-13 的首公开日仍缺可核原件；不以页面迁移或仓库创建字段定日 |
| SRC-BYTEDANCE-SEED | 七日日报的有日期论文与 Blog 原切片，遵循人工停点 | 受阻 | 日报仍有必要日期目录缺失，不以后续条目反推 |
| SRC-BAIDU-ERNIE | 七日日报技术博客、相关官方仓库与目标日索引 | 已检查 | 限所列入口，未扩普通提交 |
| SRC-XIAOMI-MIMO | 七日日报有日期 Paper 位于 01-08→02-03，具名事件沿原记录 | 受阻 | Blog 无日级日期；Paper 邻界不代 Blog |
| SRC-MINIMAX | 七日日报中英文 Blog 与 Agent 技术入口的原始停点 | 受阻 | 有界 EN/CN 可见切片不代旧 Agent 归档 |
| SRC-ARXIV | 七份日报实际公告、主题与证据；仅对老周报四个基 ID 定点核身份和日期 | 受阻 | 01-15 历史日头与既有具名早稿/时点隔离沿 [01-16 Daily §5](../../01/16/README.md#5-缺口与下一步)；不再抓每日分类或授完整召回 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 工程 01-21 → OCR 3 12-17 夹窗 | 已检查 | 不把更晚博客或旧公告当本周机制 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 年粒度；[Latest](https://allenai.org/research?o=27) 到 02-27，另有已记录的 [46–54](https://allenai.org/research?o=45) 01-21→12-15 | 受阻 | 日级 Papers 全量未恢复；详见过程页的分页证据权限 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→11-25；具名 [01-15 FLUX.2 klein](https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence) 核发布核心 | 已检查 | 出厂蒸馏和可适配 base 分开交付，不披露可隔离原因的新比较或新训练机制 |
| SRC-PHYSICAL-INTELLIGENCE | 项目此前官方访问停止，遵守该源指示 | 受阻 | 不提出替代入口或重试，不授本周搜索覆盖 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 01-21 World API → 2025-11-12 Marble；媒体卡另列 | 已检查 | API 在窗外，不从可用性更改旧世界模型归属 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07-26→2025-07-03 夹窗 | 已检查 | 无该有日期作者清单的新条目 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 2026-10-05→2025-08-09；[Newsroom](https://reflection.ai/newsroom) 可见首批日期另核 | 已检查 | 新闻采购、访谈不代技术正文；不外推未列披露 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 03-10 正式 launch 为最早 | 不适用 | 当前官方研究项目在窗后启动 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 2026-05-11→2025-10-27 夹窗 | 已检查 | 无本目录日期段内新研究 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-10 Lab → 01-01 RLM → 2025-11-26 | 已检查 | 旧研究和窗后服务不迁入 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 01-19→01-12→01-08，核 [DRoPE](https://sakana.ai/drope/) 所链原始论文 | 已检查 | 01-12 是旧论文同核心说明，无已证可另计修订 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 作者研究最早可见 Jun11、机构公开新闻 May13 | 已检查 | 仅公开目录，不断言一月无内部活动 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 七项；[Updates](https://www.mindlab.im/updates) 01-24→01-01 MinT 夹窗 | 已检查 | 与实际日期范围相符，不将后到 Router Replay 倒填 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org) 与 MAGI-1/MagiAttention/MagiCompiler 的 release 元数据 0/15/2 项 | 已检查 | MagiAttention 02-28→2025-11-19；另两项目无本窗公发，空表不代所有技术活动 |
| SRC-EVERMIND | [News/Research](https://evermind.ai/blogs) 01-05 EverOS 论文解说、旧十一月；EverOS 发布共 26 项，最早 06-06 | 已检查 | 日历混排，限有日期技术和版本条目；纸稿/软件 release 不混为一事 |
| SRC-METR | [Research](https://metr.org/research/) 01-22→2025-11-19，[Notes](https://metr.org/notes/) 与 [Updates](https://metr.org/blog/) 有日期段 | 已检查 | 仅日期列表，不打开非相关评测细节 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) 当轮 30 项；`v2.10.0` 01-21 UTC，前版 `v2.9.1` 11-12 UTC | 已检查 | 无本窗公发，不证普通提交零 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases) 30 项，0.15.2 01-08→0.15.3 02-06 | 已检查 | 不把训练仓库普通提交当 release |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) 30 项，v0.18.4 01-07 UTC→v0.18.5 01-30 UTC | 已检查 | 无本窗公发 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) 16 项到尾，v0.7.0 01-05，后继晚于本窗 | 已检查 | 不倒填 02 月后版本 |
| SRC-VLLM | [GitHub 历史页](https://github.com/vllm-project/vllm/releases?page=3) ～[下一页](https://github.com/vllm-project/vllm/releases?page=4) 和 [PyPI](https://pypi.org/project/vllm/#history)；v0.14.0 01-20、前版 2025-12-19 | 已检查 | 不用里程碑日期证明发版，不泛扫普通 PR |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) 30 项；Gateway v0.3.1 01-09、服务 v0.5.8 01-23 UTC | 已检查 | 服务和网关分为各自工件，均无入窗 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 8 项到尾；v3.6.0 为 01-21 UTC | 已检查 | kernel 项目，不是推理服务 |
| SRC-FLASHINFER | [Python 工件](https://pypi.org/project/flashinfer-python/#history) 01-08→14→23；GitHub [v0.6.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.1) 及具名核心 PR | 已检查 | 稳定版证据已核；历史 nightly 索引不作为同一发布渠道或候选全集 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) 18 项到尾，v2.29.2-1 12-24→v2.29.3-1 02-03 | 已检查 | 主库和 Python 绑定分别看发布身份 |
| SRC-HF-TRANSFORMERS | [GitHub Release 第5/6页](https://github.com/huggingface/transformers/releases?page=5) 及 [PyPI](https://pypi.org/project/transformers/#history)；稳定 v4.57.4/.5/.6 与一个 RC 工件 | 已检查 | RC 的仓库发版与工件上传不同时，不按同一日期推首发；见 §5 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) 30 项，`v0.16.0` 11-03 UTC→`v0.17.0-rc0` 03-06 UTC | 已检查 | 无该窗口 release，不泛扫普通提交 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) 30 项；Ray 2.53.0 12-20→2.54.0 02-18 UTC | 已检查 | 无该窗口 release |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 全 9 项，2025-11-25→2026-05-29 预览发行跨窗 | 已检查 | SDK 变化或旧 spec 不充当一月新协议 |
| SRC-OPENREVIEW | 复用 Daily 01-13、01-15、01-16 已触发的六项具名去重，见 §5 | 受阻 | 既有 forum／PDF 访问停止，不复访、不改道，不扩大为会议扫描 |

OpenReview 仅复用日级具名触发和停止记录；这里只打开周级候选实际需要的原件，不增扫关联项目。

## 3. 候选与判断

旧录 `{22,20,19,25,25,25,27}/30` 与原日期不转换为 V3 分数，也不算本轮七项新候选；[原始全记录](./_sources/LEGACY_ARCHIVE.md#candidate-scoring)和[日期与处置说明](./_sources/CHECKPOINT.md#旧档和现行归属)保留其证据。下表只列需本轮新增处置的发行家族。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.6.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.1) | 2026-01-14 | 持久 top-k 的跳过路径也须给下游行建立正确的 scratch 初态；MLA 兼容输入维数不改计算语义。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，仅记版本与已测边界 |
| [Transformers v4.57.6（含 v4.57.5 配套修复）](https://github.com/huggingface/transformers/releases/tag/v4.57.6) | 2026-01-16 | 组合配置的保存/回读必须保外层模型类型，不能让子配置覆盖 loader 身份。2 + 1 + 2 = 5 | 深入完成 | 仅报告：旧稳定线具体修复，与通用工件验证不重复 |

## 4. 证据与知识整合

### [FlashInfer v0.6.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.1)

`cc1a362` 的变更说明及 [#2325](https://github.com/flashinfer-ai/flashinfer/pull/2325) 的原因、设计和测试：持久 kernel 复用每行统计区，某行不需要再做筛选时，跳过计算不等于允许保留这行的旧统计给下一行使用；旧路径把后续行的 pivot/选择建立在 stale histogram 上。修版在跳过的分支仍清理相关状态，测试覆盖 logit masking 与概率重整、混合 `k` 和多种 dtype。只成立于所核多 CTA 分支与回归，不把 PR 的讨论/合入日写成稳定版首发，不引用速度或安全认证。Ch49 已区分选择的提交权与候选状态、scratch 生命周期和跨 CTA 消费，本版只是具体反例。另 [#2334](https://github.com/flashinfer-ai/flashinfer/pull/2334) 的文档为兼容接受 3D 与带单例维度的 4D MLA KV 输入，并将前者在内部统一成后者；讨论仍指出直接 3D/4D 等价的测试缺口，不把接口描述写成数值验证，也不外推任意四维页布局、后端或速度。发布纠错与对外兼容是真实变化，所以对这两处加深，其他 patch 不各计一项。

### [Transformers v4.57.6（含 v4.57.5 配套修复）](https://github.com/huggingface/transformers/releases/tag/v4.57.6)

01-13 [v4.57.4](https://github.com/huggingface/transformers/releases/tag/v4.57.4) 是同一维护窗口的 tokenizer/生成/adapter 小修；同日 [v4.57.5](https://github.com/huggingface/transformers/releases/tag/v4.57.5) 把部分保留字段纳入 Qwen-VL 的属性转发排除，[01-16 v4.57.6](https://github.com/huggingface/transformers/releases/tag/v4.57.6) 记录 Qwen2/2.5-VL 的 `model_type` 保存再加载不一致修复，与前者协作。[#41808](https://github.com/huggingface/transformers/pull/41808)／[#41758](https://github.com/huggingface/transformers/pull/41758) 是先前公开的修复记录；稳定版交付属本周，不说本周才发现机制。文件可解析、权重可取与 loader 仍识别同一个模型是三个条件。只保此配置/版本范围和回归诊断，不授所有 AutoClass、导出或离线环境兼容，也不声称运行作者测试。

旧证据按范围复用：Daily 01-15 已用现行证据判定 MoE 总/活跃参数是成本坐标而非结构优化器；TableCache 的 PK/FK 关系选择离线联合编码范围，并不能用在线位置修补切断的 hidden dependency，实际 Ch45 最近写后证据不搬到 Ch51。KVzap 的逻辑裁剪压缩不等物理 HBM 或端到端收益；RAPID 一节点模拟/实测条件不能替代机架协调或更大规模部署。经济统计、医疗域工件和降水研究只以原档范围保存，未重新采纳为系统机制。

## 5. 缺口与下一步

- 无普通可执行待办。以下终态保留项不用于正面证据、Books 或无遗漏断言，见具体定点重开条件。
- 本窗终态保留项：`SRC-TENCENT-HUNYUAN` 是用户全源停止；`SRC-PHYSICAL-INTELLIGENCE` 继承平台访问限制。本次均无访问、重试、改道或委派；分别须用户明确解除并具有官方原件，或平台正式恢复合规途径并取得目标周具名原件，才可定点重开。Daily 受限目录及 Ai2 的日级 Papers 仅在有相应精确官方历史输入时重开。
- 本窗终态保留项：[01-13 Daily 四份具名早稿](../../01/13/README.md#5-缺口与下一步) `05823/05637/05680/05870`、[01-15 的 3DGS-Drag 07963](../../01/15/README.md#5-缺口与下一步)、[01-16 的 Tool-Memory Conflicts 09760](../../01/16/README.md#5-缺口与下一步) 已有 OpenReview 早稿线索和明确访问停点；需官方可正常取得的对应全文及首次公开/实质修订日期。其余实际日级 hold 仍靠官方公告或可证作者原稿日期重开；不把区间内某一天当首发、不转成周级正面候选。OpenResponses 的社区存在上界也不授首发日期，仅收目标原规格正式日期或同正文的作者发布。
- 本窗终态保留项：FlashInfer 的官方历史 nightly 清单没有建立日界；保已核的稳定版及可查的分发序列，不宣称该周没有其他 nightly。Transformers [v5.0.0rc3 分发工件](https://pypi.org/project/transformers/5.0.0rc3/) `01-14T16:48:59Z`（BJT 01-15），[GitHub Release](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc3) 记录 01-26；不把后写 release 说明冒充 01-15 的原版本披露，也不据先到日期推机制。若需重开，只据同版可核冻结说明/相关确切行为差额，不据 RC 数量扩池。
- 窗外或原日期差异：[RAPID](https://arxiv.org/abs/2601.12241v1) 的旧 01-18 属原档窗口且实际是 v1 提交日；官方 DataCite 记录到 01-21，不能移动旧评分、本轮不入新增。KVzap、MoE 与 TableCache 旧 01-12/13 和现行证据不同，具体 per-family 身份/窗口见[归属表](./_sources/CHECKPOINT.md#旧档和现行归属)，不改原档也不移任何已验收日报。

## 6. 复核

复核者：`/root`（独立于报告作者）

结论：通过

本次独立复核核查了精确 Git 归档、七份 Daily 实际停点与日期映射、到期来源及具名触发，不将日报日期隔离重作宽筛。逐项复核 FlashInfer 稳定版与两个具名 PR、Transformers 三个旧线稳定版及配套修复和有时间差的 RC 分发；查了 FLUX.2 klein 仅版本事实、DRoPE 旧论文、RAPID 窗外提交与现有 Books 处置。调整了 FlashInfer 形状兼容的测试证据边界，以及用户停止与平台限制各自的重开条件；没有据抽查宣称所有早稿或无关项目全集验收。两项工程证据都没有新增 Books 写回。

V3、相对链接及锚点、到期来源 ID、恢复对象哈希和周目录空白检查通过，机器测试不替代独立证据判断。
