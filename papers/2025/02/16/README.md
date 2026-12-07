# Daily Research — 2025-02-16

**规范：** V3
**窗口：** 2025-02-15 ～ 2025-02-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:11:46+08:00

## 1. 结论

确认 **1 个当窗候选家族，深入审阅 1 个，Books 已有覆盖 1 个、无书稿修改**。KTransformers v0.2.1 把 SGLang 的 Triton MLA 解码内核接入本地 CPU/GPU 混合推理：同一 MLA 状态需要同时调整物理页布局和消费接口，换 kernel 并不只是替换算子名。官方宣称的上下文与速度增益不能归因到单个 kernel，也不能外推到多请求服务。

arXiv 本窗没有例行公开批次；这不能决定官网、制品是否同日发布。若干在当时已存在的机构目录无法恢复到日级，不能从现存入口无命中推断当日为零。用户暂停的材料未访问。

## 2. 来源覆盖

以北京时间自然日归属；[取源、日期边界、停止位置和排除依据](../_sources/daily-20250216/DISCOVERY.md)保留具体入口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 索引、官方 RSS 的 02-14 Guardian 内容合作到 02-18 SWE-Lancer；对照独立官网正本。 | 已检查 | 该官方发布切片未见当窗候选。 |
| SRC-ANTHROPIC | Research、News 官方数据的 02-14 英国政府 MoU 到 02-24 Claude 3.7 Sonnet；另核 Constitutional Classifiers 02-13 官方更新。 | 已检查 | 该官方发布切片未见当窗候选。 |
| SRC-GOOGLE-AI | DeepMind News 第 8 页 February 三条逐一回官方日级日期；Google Research Publications、Research Blog/RSS、按域和日期的专题索引补检。 | 受阻 | DeepMind 新闻日期已闭；Google Research 论文目录未恢复目标日首公开记录，见 §5。用户暂停的单一 Google/OpenReview 对象不计入查验。 |
| SRC-META-AI | Research 页、官方 FAIR Blog 第 6 页 02-12 到 02-19 的邻接段；恢复 02-15 Research 历史快照。 | 受阻 | Blog 切片未见当窗发布；Research 快照未给出可解析日级研究目录，见 §5。 |
| SRC-QWEN | 官方 Blog 第 3、4 页边界为 02-25 QwQ-Max-Preview 与 01-28 Qwen2.5-Max；核到第 4 页。 | 已检查 | 该官方发布切片未见当窗候选。 |
| SRC-DEEPSEEK | 官网、模型 Transparency、官方 API changelog 01-20 到 03-24、DeepSeek 官方组织的 02-14～16 新建制品索引及窗口补检。 | 已检查 | 公开版本清单未见当窗官方模型/制品事件；KTransformers 是独立项目，不归作 DeepSeek 发布。 |
| SRC-MOONSHOT | Kimi Platform Blog 检到末条 02-17；官方 GitHub 制品入口及定点日期索引。 | 受阻 | 早于现存博客索引的目标日出版档案未恢复，见 §5。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及关联材料；未访问、未取镜像。 | 受阻 | 等用户恢复授权；不是零命中。 |
| SRC-ZAI | 智谱官方 Research、现行发行说明；zai-org/THUDM 官方 GitHub 02-14～16 新建制品查询与机构域日期补检。 | 受阻 | 官方当前目录与历史快照未还原目标日日级档案，见 §5。 |
| SRC-BYTEDANCE-SEED | 官方 Research 与 Publications 实际分页 API：2025 论文末页 token 80 夹在 02-13 / 02-17；Blog token 20 / 40 夹在 02-12 / 02-25；官方 GitHub 日期补检。 | 已检查 | 官方目录日期证明该索引的事件边界，不反推独立正文首公开日；未见当窗候选。 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客、官方 GitHub 发行列表最早 2025-06-30、官方 Q1 公告及机构域题录。 | 受阻 | 历史技术博客未恢复到目标日，见 §5。 |
| SRC-XIAOMI-MIMO | [首代 MiMo 项目](https://github.com/XiaomiMiMo/MiMo)的仓库创建日期为 2025-04-26，官方首代材料与组织日期索引均在本窗之后。 | 不适用 | 本窗时尚无此研究发布线。 |
| SRC-MINIMAX | MiniMax 中英文 Blog、Agent Tech Blog、官方 MiniMax-01 release/news 与 GitHub；最接近可证技术日期为 01-15，查询后停止。 | 受阻 | 当前站点未给出目标日可核档案，见 §5。 |
| SRC-ARXIV | 适用 2025-01-06 官版日程；两份 Computer Science 官网快照各段（New/Cross/Replacement）均停 Friday 14 February；按日程本窗横跨的周五晚与周六均无例行公告。 | 已检查 | 只确认无例行公开批次；未把窗外旧列表条数当作当窗计数。 |
| 表外：[KTransformers](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.2.1) | 核实 GitHub 正式 release、0.2.0→0.2.1 精确差异、原作者 PyPI 制品和发布版技术对照。 | 已检查 | 1 个家族；源码/文档经过静态核对，不是实机复现。 |
| SRC-DEEPEP | 基于 DeepSeek 日期补检的相邻独立制品线索核官方仓库；未找到当窗发行触发。 | 未触发 | 不把相邻日期或与 KTransformers 同用 DeepSeek 模型当触发。 |
| SRC-DEEPGEMM | 同上，定点核官方仓库，未找到当窗发行触发。 | 未触发 | 不用后续公开制品补写本窗。 |

其余按需源未发现实际触发。不扫描每周来源；SGLang 仅作为已入选制品源码标明的依赖来源，不作 SGLang 的发布扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KTransformers v0.2.1](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.2.1) | 2025-02-15 | 旧混合推理已能跑 DeepSeek-V3/R1；本版发布与 Triton MLA 解码消费方成套的静态页布局，改变了后端替换与兼容性验证，属重要执行接口变更；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 分页状态如何交给其它算子](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) |

## 4. 证据与知识整合

### [KTransformers v0.2.1](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.2.1)

**身份与时间。** 本次对象是正式 GitHub release（提交 `65d73ea3f862bd33712db2c5ce81e745c24265b1`）及同日 [PyPI 0.2.1 源码包](https://pypi.org/pypi/ktransformers/0.2.1/json)，不是 wheel、论文首发、也不是预览版。混合推理支持见 [02-10 v0.2.0](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.2.0)；[对应 PR](https://github.com/kvcache-ai/ktransformers/pull/294) 02-14 已合并，不能把正式 release 日期写成技术首次公开。

**什么变了。** [版本差异](https://github.com/kvcache-ai/ktransformers/compare/v0.2.0...v0.2.1)与源码包相互核实。旧 DeepSeek MLA cache 分别存 latent、位置 K，按连续 token 坐标写入。新版 [`StaticCache`](https://github.com/kvcache-ai/ktransformers/blob/65d73ea3f862bd33712db2c5ce81e745c24265b1/ktransformers/models/custom_cache.py#L51-L73)在每层将 latent 与 RoPE K 写在同一张量的末维，使用 64-token 静态页及按 device 预构造的映射。非 Windows 的[单 token 分支](https://github.com/kvcache-ai/ktransformers/blob/65d73ea3f862bd33712db2c5ce81e745c24265b1/ktransformers/operators/attention.py#L222-L279)把合并张量、latent view、映射、有效位置与 page size 交给移植的 [Triton grouped decode](https://github.com/kvcache-ai/ktransformers/blob/65d73ea3f862bd33712db2c5ce81e745c24265b1/ktransformers/operators/triton_attention.py#L352-L385)，再投影输出；多 token prefill 则展开 K/V 后调用 causal FlashAttention。Windows 明确走 chunked 路径，读合并缓存后展平，而不是调用同一 Triton kernel。Linux 单 token 依赖匹配的 cache；未发现无 cache 自动回退。这里的页号和位置是内核索引约定，仍按最大 cache 长度预分配；没有动态页池、请求间调度或 prefix sharing。

**证据边界。** [发布版教程 V0.2.1](https://github.com/kvcache-ai/ktransformers/blob/65d73ea3f862bd33712db2c5ce81e745c24265b1/doc/en/DeepseekR1_V3_tutorial.md#v021)披露 DeepSeek V3 Q4_K_M、Xeon Gold 6454S 双 NUMA、24 GB GPU、热身后局部 prefill/decode，表内 2/969/1930/3846 输入 token 与 10/300 输出。两版测试的 GPU 由 4090D 换到 4090，且教程明确 6-expert 路径属于 v0.3 预览；不能将表中相对结果归因于 MLA 改动，也不采用新版上下文容量宣称。相同输入、显存与机器下的端到端显存分解、质量对照、服务 batch/concurrency、SLO 与独立 evaluator 未披露（Not Disclosed）。CPU MoE 计算和 DRAM 带宽仍约束总体收益；本次仅静态核验发布源码与作者数据，未运行 CUDA/Windows、未复现实机吞吐或上下文容量。

**Books。** [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#和普通-attention-的关系)已区分 Attention 数学与页寻址，并在[分页状态的算子交接](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子)明示页映射、序列边界、已验消费方与失配回退。该版是已有论点的受限历史证据，不把其静态页包装改写为通用 PagedAttention 动态分配，不写入 64、8K 等版本限定值，不改 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books、性能判断或“无遗漏”断言；新材料到达后按各项条件定点重开。

- **Google Research / Meta Research 历史发布目录。** [Google Research Publications](https://research.google/pubs/)只给可用的年度/当前目录，Google Research 博客 RSS 已滚动到 2026；[Meta 02-15 原站快照](https://web.archive.org/web/20250215183502id_/https://ai.meta.com/research/)没有返回当时可读的日期清单。需当日或跨过本窗日期边界的官方目录/导出、带原始公开日期的公告或制品；到件仅重开 §2 对应行及当日相关候选。DeepMind News 与 Meta FAIR Blog 的已完成部分无需重查。
- **Moonshot / Z.ai / Baidu ERNIE / MiniMax 历史发布目录。** [Kimi](https://platform.kimi.com/blog)现存索引从 02-17 起；[智谱 Research](https://www.zhipuai.cn/zh/research)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[MiniMax 技术博客](https://www.minimaxi.com/blog)现存目录和现有制品无法填实本窗，Wayback CDX 定点未取得对应月目录。需带 02-15 日级的原始文章/制品列表或当时官方公告快照；出现后只重开对应源行。GitHub 日期检索限流或只返回仓库创建，均不能证明没有发布。
- **用户暂停项。** 腾讯混元及关联材料，和单一 Google/OpenReview 对象 `FDruZlKWUb`，均未获取或补检。仅在用户明确恢复相应授权后重开本日源行与该精确对象；无其他 Google 研究被一并暂停。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

独立核对全部 14 个每日源的入口、可判边界和终态缺口，以及一个正式发布、两个按需近邻查证；抽检机构合作、窗外发布和 arXiv 周末的两份同内容原榜。复核唯一候选的 02-15 GitHub release、同日 PyPI 源包、提前合并的 PR、静态页表和解码调用源码；已更正源包类型、Windows 分支和 Linux 无缓存回退边界。Ch47 已区分页物理布局与算子消费约定，故不重复写 Books。原始工作站吞吐或模型质量未复现；V3 结构校验不是整日无遗漏证明。
