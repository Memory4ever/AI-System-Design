# 2025-07-14 Daily：来源与边界

本日唯一窗口为 BJT `2025-07-13`，相当于 UTC `[2025-07-12 16:00, 2025-07-13 16:00)`。2026-11-22 复跑。目标目录与本日来源目录无旧稿或本日停点。没有使用其他日期的日报或 Weekly 作为候选池，没有使用 arXiv Catchup。

## arXiv：公告边界、非空档案与正控

- [2025 年适用的官方日程与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)明确新稿、替换、撤回、cross-list 均走公告，周五、周六（美国东部时间）无正常公告，2025 年 7 月假期延期列的是 6 日。核对 [当前公开规则](https://info.arxiv.org/help/availability.html)及 [状态站](https://status.arxiv.org/) 的 `July 13/14 2025 mailing/defer` 定点补检，未发现针对这段的例外公告。以 `America/New_York`（EDT，UTC−4）换算：前一常规公告为 7 月 10 日 20:00 EDT，即 7 月 11 日 08:00 BJT；后一常规公告为 7 月 13 日 20:00 EDT，即 7 月 14 日 08:00 BJT。星期日当地晚间公告不能写成 BJT 星期日。
- 官方 `https://arxiv.org/list/cs.<分类>/2025-07?skip=<offset>&show=100` 实际 GET、解析 `dl#articles dt a[title=Abstract]`，十二类均非空。下列是对月档中邻界位置的有界核查，非 July 13 当日计数；分页拆主类别和交叉列表，不能推断整页日期，也没有把类别全量送筛。

| 分类 | 月档计数（含类别内交叉列示） | 实际读取的定位页 offset（另均读 0） | 主题核对 |
| --- | ---: | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/2025-07?skip=300&show=100) | 1673 | 300、400；定位时另查 500、600 | LLM、生成/去噪、上下文、后训练、评价 |
| [cs.LG](https://arxiv.org/list/cs.LG/2025-07?skip=600&show=100) | 3459 | 600、700；定位时另查 900、1000、1100 | foundation model、Transformer、MoE、训练与优化 |
| [cs.DC](https://arxiv.org/list/cs.DC/2025-07?skip=0&show=100) | 302 | 100 | 并行、GPU、模型状态、服务调度 |
| [cs.AI](https://arxiv.org/list/cs.AI/2025-07?skip=1600&show=100) | 3579 | 1400、1500、1600、1700；定位时另查 900、1000、1100 | Agent、工具、规划、模型推理 |
| [cs.CV](https://arxiv.org/list/cs.CV/2025-07?skip=700&show=100) | 2881 | 700、800、900 | 多模态基础模型、生成、World Model |
| [cs.RO](https://arxiv.org/list/cs.RO/2025-07?skip=100&show=100) | 801 | 100、200、300 | VLA、具身策略与闭环 |
| [cs.AR](https://arxiv.org/list/cs.AR/2025-07?skip=0&show=100) | 127 | 100（27 条） | 加速器、kernel |
| [cs.PL](https://arxiv.org/list/cs.PL/2025-07?skip=0&show=100) | 99 | 0（尾页） | 编译、执行计划 |
| [cs.OS](https://arxiv.org/list/cs.OS/2025-07?skip=0&show=100) | 10 | 0（尾页） | 运行时、资源管理 |
| [cs.PF](https://arxiv.org/list/cs.PF/2025-07?skip=0&show=100) | 55 | 0（尾页） | 性能测量、LLM serving |
| [cs.IR](https://arxiv.org/list/cs.IR/2025-07?skip=0&show=100) | 341 | 100 | RAG、检索表示、记忆 |
| [cs.MA](https://arxiv.org/list/cs.MA/2025-07?skip=0&show=100) | 203 | 100 | Agent 协作、委派 |

- [官方 Atom 查询](https://export.arxiv.org/api/query?id_list=2507.07696%2C2507.08333%2C2507.07586v2) 返回具名记录，`published/updated` 不单独当作公告日。原件边界正控如下，三笔 DOI 当次实取 `client=arxiv.content`、`state=findable`，`registered` 是上界，不改称公告原时刻。

| 精确版本 | UTC 提交 | DataCite `registered` | 联合得出的 BJT 日期 |
| --- | --- | --- | --- |
| [2507.07696v1](https://arxiv.org/abs/2507.07696v1) | 07-10 12:19:05 | [07-11T01:33:22.000Z](https://api.datacite.org/dois/10.48550/arxiv.2507.07696) | 07-11，前一批的数学正控，不入项目范围 |
| [2507.07586v1](https://arxiv.org/abs/2507.07586v1) | 07-10 09:42:47 | [07-11T01:30:42.000Z](https://api.datacite.org/dois/10.48550/arxiv.2507.07586) | 07-11；在 cs.CL offset 300、cs.AI offset 1600 命中同一身份，不重计 |
| [2507.08333v1](https://arxiv.org/abs/2507.08333v1) | 07-11 06:25:49 | [07-14T01:20:55.000Z](https://api.datacite.org/dois/10.48550/arxiv.2507.08333) | 07-14，后一批的离散扩散音频正控，不入本窗 |
| [2507.08325v1](https://arxiv.org/abs/2507.08325v1) | 07-11 05:31:35 | [07-14T01:20:44.000Z](https://api.datacite.org/dois/10.48550/arxiv.2507.08325) | 07-14；另作 cs.MA offset 100 中具名后一批正控 |

## 已见信号与只读 Books 判断

- **Cooper Doyle 的实质修订，不在本窗。** [2507.07586v2](https://arxiv.org/abs/2507.07586v2) 精确提交 `Sun, 13 Jul 2025 12:37:30 UTC`（7 月 13 日 20:37:30 BJT），落在 Fri 14:00–Mon 14:00 EDT 的公告队列，替换公告最早 7 月 14 日 20:00 EDT（BJT 7 月 15 日 08:00）。这一推断只给下界，不用 v1 的 DOI 登记来给 v2 定日；直接公告未恢复不影响本窗排除。对照 [v1 §4.1](https://arxiv.org/html/2507.07586v1#S4.SS1) 与 [v2 §4.1](https://arxiv.org/html/2507.07586v2#S4.SS1)，全样本与只对被遮样本聚合是实质变化，PPL 叙事也由对 GPT-2 的 8.8 vs 20.3 更换为逼近内部参照，不能沿用旧排序。[`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24「连续高斯去噪迁往离散文本时，采样路径也要重验」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) 已用单 token 反例区分两种平均、退化自条件概率、序列似然与抽样成本；本日无差额。不采 v2 摘要中的普遍精确后验、校准或 PPL 排序。
- **Kimi K2（7 月 11 日已发布）**：[开放平台日期锚点](https://platform.kimi.com/blog/posts/changelog)（上邻 7 月 17 日）和 [发布正文](https://www.kimi.com/en/blog/kimi-k2)同一家族。[仓库合并 diff](https://github.com/MoonshotAI/Kimi-K2/commit/fd4a3a2cecb56a7b238ede2963f678216d2e5ba1.diff)仅把温度映射说明里 `compatible` 改成 `compatiblity`，公式未动；连同原分支共两条 Git commit，不是两个事件。[模型卡 diff](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/23bdc5fcf4927af4b0c7ac39273763df80b53175)（`2025-07-13T01:35:04.000Z`）给 README 加仓库链接；未改权重、tokenizer 或推理逻辑。7 月 15 日的 tokenizer 改动不回投本窗。`AGENT-TOOL-CALLING` 不因既有兼容适配说明的拼写改动产生差额。
- **ERNIE 4.5 / Iluvatar GPU**：[精确 patch](https://github.com/PaddlePaddle/ERNIE/commit/c391f24804d8b0fc10e3139dac9357ba8e81e2fb.patch)，作者与 committer 日期均为 `2025-07-13 16:28:26 +0800`（只作版本线索，不将 commit 时间当 release 公告），仅改 `docs/devices/README_ILUVATAR_GPU.md` 两行：`sft_lora_8k` 示例变更模型路径、`--recompute 0` 改 `1`，已有 `recompute_granularity=full` 未变。没有训练实现、故障原因、正确性回归或单变量显存/step 对照。它不是全局默认变化，也不能证明该卡必须重算。对照 [`TRAIN-DEEPSPEED` / Ch41「Activation Checkpointing 与 ZeRO 是两条轴」](../../../../../books/part-04-training-system/41-deepspeed.md#activation-checkpointing-与-zero-是两条轴) 与 [`TRAIN-PIPELINE-PARALLEL` / Ch38「分块、保存与重算怎样共同选择」](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)：已有保存激活与重算的容量/计算边界，且与 ZeRO/调度开销分开验收；示例未提供可改变判断的硬件边界，不入选。若取得同模型同设备同序列/batch 配置的 OOM 或峰值/step 证据再定点重开，而非照录硬件 recipe。

## 机构入口与停止位置

代码入口只查与窗口相邻的模型家族与公开发布，不全量枚举 commit 或 issue。GitHub 组织 Repository Search 用 `org:<owner> created:2025-07-12..2025-07-14`、`per_page=30`，QwenLM、deepseek-ai、MoonshotAI、Tencent-Hunyuan、zai-org、ByteDance-Seed、XiaomiMiMo、MiniMax-AI 八个查询各返回 `total_count=0, incomplete_results=false`。该字段只用于补找仓库，不能给旧仓内容定首公开。具名仓的 commits 查询用 `since=2025-07-12T16:00:00Z&until=2025-07-13T16:00:00Z&per_page=100`；release 以 `published_at` 而非 tag 创建时间为准。没有把 API 403 当零命中。

| 来源 | 有界补检及停止点 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 实取 1421 条，其中 7 月 21 条，只读窗邻日期；07-11 09:30 UTC 与 07-15 `00:00:00 GMT` 中间无条目。后一字段不解释为真实午夜发稿。与报告所引 Research 快照核对，未见在窗技术发布。 |
| Anthropic | [07-13](https://web.archive.org/web/20250713034134id_/https://www.anthropic.com/research) 与 [07-16](https://web.archive.org/web/20250716033722id_/https://www.anthropic.com/research) Research 回放都解压读取；首页不作为完整日期索引。同期[官网 News 回放](https://web.archive.org/web/20250717014542id_/https://www.anthropic.com/news) 卡片与序列化 `publishedOn` 一致，从 07-09 15:00Z Claude for Education 跳至 07-14 15:35:53.261Z 合作公告，再到 07-14 17:00Z Connectors；都在 BJT 窗外。 |
| Google AI | DeepMind [同期 Research 回放](https://web.archive.org/web/20250713205421id_/https://deepmind.google/research/) Publications 显示的最近日期为 06-20（AuPair）；Google Research Blog [07-13](https://web.archive.org/web/20250713090457id_/https://research.google/blog/)与 [07-15](https://web.archive.org/web/20250715192811id_/https://research.google/blog/)回放都以 07-10 Graph foundation models 居首、下邻 07-09 MedGemma。Google Pubs [07-14 回放](https://web.archive.org/web/20250714034315id_/https://research.google/pubs/)首屏为 1–15 / 10399，2025 facet 141 项但条目以年/会议标识；现站 `?year=2025` 及 `&page=2` 不等于 `2025-07-13`，未把年档变成本日队列。用 `site:deepmind.google / site:research.google` 配合日期边界 `after:2025-07-10 before:2025-07-16` 定点补查，未取得 07-13 具名首发，不能证明未上 Blog 的论文无遗漏。 |
| Meta / FAIR | [Research 回放](https://web.archive.org/web/20250714063202id_/https://ai.meta.com/research/)保留 V-JEPA 2 等原始项目。[Blog 07-13](https://web.archive.org/web/20250713195044id_/https://ai.meta.com/blog/) 与 [07-19](https://web.archive.org/web/20250719225755id_/https://ai.meta.com/blog/)同步于 06-27 Seamless Interaction、06-11 V-JEPA 2 等旧发布；当前 [FAIR Publications](https://ai.meta.com/research/publications/)返回正文不可用提示，入口最近回放落于 2026-10。官方域名 `after:2025-07-10 before:2025-07-16` 补查无具名日窗首发，仍缺同期可分页的 FAIR 论文索引。 |
| Qwen | [英文](https://qwenlm.github.io/en/sitemap.xml) 53 URL、[中文](https://qwenlm.github.io/zh/sitemap.xml) 47 URL；结合 [06-27 Qwen-TTS](https://qwenlm.github.io/blog/qwen-tts/)、[07-22 Qwen3-Coder](https://qwenlm.github.io/blog/qwen3-coder/) 正文定窗，Qwen3 release/窗内 commits 均空。 |
| DeepSeek | [官方 API 更新](https://api-docs.deepseek.com/updates/) 05-28 R1 与 08-21 V3.1 间无 7 月事件；R1/V3 的有界 commits 均空，release 列无目标日发布。 |
| Moonshot | [K2 模型卡 history](https://huggingface.co/api/models/moonshotai/Kimi-K2-Instruct/commits/main)查看 07-11 权重上传组到 07-15 tokenizer 组，本窗仅一条 README 链接；仓库与平台发布对照见上。 |
| 腾讯混元 | [Research](https://hunyuan.tencent.com/research)先查，动态“全部”目录的官方接口 `POST https://api.hunyuan.tencent.com/api/blog/publicList`、`{"renderType":0,"pageSize":100,"pageNum":1}` 得 12/12，最早 2026-02。Wayback nearest 2026-02-06，不能补 2025 目录。查 [T1](https://github.com/Tencent/llm.hunyuan.T1)、[A13B](https://github.com/Tencent-Hunyuan/Hunyuan-A13B) release/窗内 commits 无事件；[A13B model card history](https://huggingface.co/api/models/tencent/Hunyuan-A13B-Instruct/commits/main) 首页 50 条穿过目标窗至 07-01，无窗内条目。缺同期独立目录，不扩大到任意项目/日期。 |
| 智谱 | [Research](https://www.zhipuai.cn/zh/research)先查，当前页面数据指向后续 GLM 系列，Wayback nearest 2026-06。回到[官方新闻](https://www.zhipuai.cn/zh/news)、[更新说明](https://docs.z.ai/release-notes/new-released)、[GLM-V 仓](https://github.com/zai-org/GLM-V)（相邻 07-01 与 07-16 的项目公告）和 [GLM-4.1V 模型卡](https://huggingface.co/api/models/zai-org/GLM-4.1V-9B-Thinking/commits/main)全部 12 条、早至 06-28；无目标日改动线索。GLM-4/GLM-4.1V 指定仓 commits/releases 均空；未恢复完整历史 Research 列表。 |
| Seed | 官方论文目录快照的日期切片，收窄至所列相关主题；07-10 CoT 与 07-21 GR-3 是前后边界。再以[官方模型目录](https://seed.bytedance.com/zh/seed_model_portfolio)的 Seed1.6 06-25、Seed Diffusion Preview 07-31 及 Seed1.5-VL GitHub 定点核实，不把月底发布补入本窗。 |
| ERNIE | [官方历史 Blog](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)解压后为 `ERNIE 4.5 模型系列正式开源`；[当前入口](https://ernie.baidu.com/blog/zh/)只列近期更新。ERNIE 官方仓的窗邻 commits/release 检查、Iluvatar patch 处置见上。 |
| MiMo | [官网 Paper](https://mimo.xiaomi.com/) 可见相邻 06-04 MiMo-VL 与 09-19 MiMo-Audio，Blog 栏亦实际打开。[MiMo 定时 GitHub commits](https://github.com/XiaomiMiMo/MiMo/commits/main/?since=2025-07-12&until=2025-07-14) 返回空日期范围视图，替代 API 403；两仓 releases 无条目，[MiMo-7B-RL 官方模型卡](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL/commits/main) 11 条早至 04-29，无窗内变更。未把 API 失败当作无记录，也未全扫提交。 |
| MiniMax | 中英 Research 与 Agent 技术入口实取；中文可见 2025-01-15 MiniMax-01，Agent 站本次首屏仅 2026。回到作者[06-16 M1](https://www.minimax.io/news/minimaxm1)、[06-18 Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02)，[M1 网页 releases](https://github.com/MiniMax-AI/MiniMax-M1/releases)明确无 release，补上 API 403；[M1-80k card](https://huggingface.co/api/models/MiniMaxAI/MiniMax-M1-80k/commits/main) 24 条早至 06-13，无窗内改动。未找回旧 Blog 完整日期索引。 |

## 按需：ICML/OpenReview 日期定点核验

会议开始本身不触发发现扫描。只核“是否在本窗公开一批正文”，未筛整个 ICML 列表。[Author Instructions](https://icml.cc/Conferences/2025/AuthorInstructions)明确投稿审稿期不公开，accepted 的 camera-ready 在 deadline 后通过 OpenReview 公开；[Dates](https://icml.cc/Conferences/2025/Dates)给 May 1 通知、June 9 camera-ready 截止，均不替代实际公开字段。[PMLR v267](https://proceedings.mlr.press/v267/) HTML title 将 7 月 13–19 日会期和 2025-10-06 正式发布分开。

- [OpenReview 1nEBAkpfb9 历史原页](https://web.archive.org/web/20250806015029id_/https://openreview.net/forum?id=1nEBAkpfb9)（Distillation Scaling Laws）实际显示 `Published: 01 May 2025, Last Modified: 25 Jul 2025`；序列化 `pdate=1746105584863`，即 05-01 13:19:44.863 UTC，同日 BJT。
- [OpenReview rbI5mOUA8Z 历史原页](https://web.archive.org/web/20251224094243id_/https://openreview.net/forum?id=rbI5mOUA8Z)（Focus On This, Not That!）显示 `Published: 01 May 2025, Last Modified: 23 Jul 2025`；`pdate=1746105286804`，即 05-01 13:14:46.804 UTC，同日 BJT。
- 现站这两个论坛页为 challenge、notes API 返回 403；不再把它记成这两个 note 日期的缺口，因原件回放已恢复。两例只证明已有公开正文不应随会期平移，不能外推为全会统一 `pdate`。未发现目标窗同期官方新增批次公告或有入窗信号的具名 note，`SRC-OPENREVIEW` 不触发。周源未扫描；其他按需项未见具体发布、协议变更或候选证据需求。
