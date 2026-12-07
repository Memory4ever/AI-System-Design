# Weekly Research — 2026-W01

**规范：** V3
**窗口：** 2025-12-28 ～ 2026-01-03
**窗口说明：** 2026-01-04 日曜汇总对应七个完整北京时间自然日。旧 ISO 自然周 `2025-12-29 ～ 2026-01-04` 的报告及 11 个候选原日期、评分、审阅和当时书稿状态，原样保留在[旧档](./_sources/LEGACY_2040758.txt)；它不代替本周 V3 验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T14:53:28+08:00

## 1. 结论

旧档可逐字节复原：其文件 Git blob 和 `20407589620098ebaf209b5737a0510084907a63` 下原版本同为 `5fd717168fc96cdb76092340af6e03d9b5f00311`。[旧账归属对照](../_sources/W01_LEGACY_DELTA_20261122.md)独立保留 Jan05/06 的现行日期证据；不能由旧档标题或提交日把这些候选重记作本窗新增。

[七份 Daily](./_sources/DAILY_REUSE.md)均已有独立验收和前一自然日证据；本周对原 193 个事件行只复用已验结论，不重跑日报，也不把事件行数当本周新增候选分母。本周新增两件达到证据门槛的事件：一项 SGLang 兼容性修复，说明分段 CUDA Graph 重放必须传入本请求的混合前缀状态；一项同 RLM 机制家族的独立实验，说明主模型 token、工具调用限时与完成用时不能相互替代。非作者复核已通过，两项均无必要新增书稿。

## 2. 来源覆盖

每日来源按[七份日报自然日实读与停点](./_sources/DAILY_REUSE.md)复用；各行仅授其实际日期／入口范围。每周来源复核范围为作者研究发布、正式版本与已出现的机制线索，不翻普通提交、库的全存量或主题无关材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily 原 Research/News/API 日窗 | 受阻 | 12-28～30 历史 Research/Index 的可靠日期切片缺失；复用其余可读材料 |
| SRC-ANTHROPIC | 七份 Daily 原 Research／News 日期切片 | 受阻 | 12-28～30 历史 Research 日窗有限；不以有限入口判零 |
| SRC-GOOGLE-AI | 七份 Daily DeepMind 与 Google Research 博客、文章及论文目录 | 受阻 | 论文索引年级字段不能替代日级可读日期 |
| SRC-META-AI | 复用已验 Blog 与 Publications 可读范围 | 受阻 | 12-31、01-01、01-03 的 Research/Publications 日期切片留空，不由邻日补证 |
| SRC-QWEN | 复用官网、日期可读段及具名原证 | 受阻 | 12-28～30 动态历史 Blog 范围受限，不影响已证具名项 |
| SRC-DEEPSEEK | 复用七份日报原官网与变更受界段 | 已检查 | 仅实际日报公示入口 |
| SRC-MOONSHOT | 复用七份日报官网、Org 或已定位发布日期 | 已检查 | 仅有界切片，不外推整站 |
| SRC-TENCENT-HUNYUAN | 仅读本库历史日报停点和原有记录；本轮无访问、重试、替代路径或委派 | 受阻 | 用户 Stop，未覆盖部分不计零，不自动重开 |
| SRC-ZAI | 复用七份日报实际 Research / 发布切片 | 受阻 | 12-31 可读历史日期层不齐 |
| SRC-BYTEDANCE-SEED | 复用七份日报原论文／Blog 有界日期目录 | 已检查 | 不由可读部分推断整个目录无遗漏 |
| SRC-BAIDU-ERNIE | 复用七份日报原 Blog／Research 主线 | 受阻 | 12-31 的日级缺口单列 |
| SRC-XIAOMI-MIMO | 复用官网可读 Papers、具日 Blog 原件和具名定点证据 | 受阻 | 12-28～31、01-02 的动态／未标日 Blog 不算无新发布 |
| SRC-MINIMAX | 复用原中英 Blog／Agent Tech Blog 日期段 | 受阻 | 12-31 的不可读历史日期材料按日报隔离 |
| SRC-ARXIV | 复用七日主题与原补窗候选；精确 v1、公告规则、登记上界及作者原件按原判断取值 | 受阻 | 12-29/30/31、01-01 原主题／历史日公告有实欠，不用后见期刊、合计条目或检索零作替代 |
| SRC-OPENREVIEW | 已触发：12-29 更早同题与会议、12-30 DICE / NestBrowse；沿两日报的定点材料和 Stop | 受阻 | 已有的早稿照常去重；未过验证的论坛不继续，也不授最早公开结论 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 日期段 Jan21 工程→Dec17 OCR 3 | 已检查 | 目录实际区间跨窗，未推断无普通更新 |
| SRC-AI2 | [Latest 第6页](https://allenai.org/research?o=45) 46–54：Jan21 HiRO-ACE→Dec15 Bolmo；[Papers](https://allenai.org/papers) 仅精选、年级 | 受阻 | dated Latest 已跨窗，Papers 未给日级全量发表切片，不相互冒充 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) Mar03→Nov25；[Blog](https://bfl.ai/blog) 页面31个 `publishedAt`，Jan15 [klein]→Dec01 融资 | 已检查 | 官网公开两列表的实际范围；不推断未公开或曾删除材料 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用此前入口的访问限制与停点；仅读盘上原日报记录，不访问或改路径 | 受阻 | 本轮无源新增，不从历史具名项反推源覆盖 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) Jan21 World API→Nov12 Marble；访谈栏 Feb18→Oct28 | 已检查 | 两栏各自越过周窗，不混入媒体事件 |
| SRC-SSI | [Updates](https://ssi.inc/updates) Jul26 2026→Jul03 2025，旧第三条 2024 | 已检查 | 不用愿景或融资推断已发布机制 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) Oct05 2026→Aug09 2025；[Newsroom](https://reflection.ai/news) 分开看日期卡 | 已检查 | 作者博客跨窗；新闻/采访不代替研究正文 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 唯一可见 Mar10 2026 official launch | 不适用 | 机构正式公开入口在本窗之后；不推断个人窗前研究 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) May11→Oct27 2025；[News](https://thinkingmachines.ai/news/) Mar10→Dec12 2025 | 已检查 | Tinker 一般可用及视觉输入是窗外原发布 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) Feb10→Jan01 RLM 实验→Nov26 2025，读 Jan01 原文 | 已检查 | 不把不同作者的外部机制第一次发明重算 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) Jan08→Jan05→Dec23；[Org](https://github.com/SakanaAI) 首页已有／近期项目 | 已检查 | 不以 Org 最近更新时间当周内发布、或泛扫旧仓库 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 研究卡 Jun11、机构出潜新闻 May13–14，均在本窗以后 | 已检查 | 只核公开可读目录，不断言 Jan 未有内部研究 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) Jan24→Jan01 MinT→Dec21 2025；Jan01 正文已读 | 已检查 | MinT 当天只是可核对训练／采样服务接口，旧 LoRA 与后续技术报告不倒填 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 空；[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 第1页10项，止于 Nov19 2025 | 已检查 | 仅项目 Release，不读普通 commit 或混用项目发布时间 |
| SRC-EVERMIND | [Research／混合 Blog](https://evermind.ai/blogs) 实际121个可解析 `<time>`，Jan05→Nov26 2025；[EverOS](https://github.com/EverMind-AI/EverOS/releases) 10/10/6 至首版 Jun06 | 已检查 | Jan05 作者文/论文 ID 单独，不能由首 release 推断此前从未开放代码 |
| SRC-METR | [Research](https://metr.org/research/) Jan22→Nov19 2025；[Notes](https://metr.org/notes/) 可见末项 Jan22；[Updates](https://metr.org/blog/) Feb17→Dec09 2025 | 已检查 | 只授三个实际日期目录、未打开非当窗评测内容 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) 第1页10项，`v2.15.0` Oct29→`v2.9.0` Oct16 2025 | 已检查 | 只授发布字段，不代表普通提交零 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 三页各10项，`core_v0.15.1` Jan08→`core_v0.15.0` Dec18 2025 | 已检查 | 公开发版不与代码快照/一般提交混算 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 两页各10项，第二页到 `v0.18.1` Oct24 2025 | 已检查 | 仅可见 Release 事件 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) 第1页10项，`v0.9.1` Sep20→`v0.4.0` Jun07 2025 | 已检查 | 不重记旧训练架构或开发提交 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases?page=4) 四页各10项，`v0.14.0` Jan20→`v0.10.1rc1` Aug18 2025 | 已检查 | 仅发布日期；发布列表顺序可非严格单调 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases?page=3) 三页各10项；[v0.5.7](https://github.com/sgl-project/sglang/releases/tag/v0.5.7) Jan01 发布，定点读[修复](https://github.com/sgl-project/sglang/pull/16053) Dec29 | 已检查 | 回读主线修复、窗前实现，版本不重算家族 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 首8项到尾，`v3.9.0` Oct28→`v3.4.0` Jul31 2025 | 已检查 | 只核 kernel language |
| SRC-FLASHINFER | [PyPI](https://pypi.org/project/flashinfer-python/#history) `0.6.0` Jan08→`0.6.0rc2` Dec20；[GitHub 第25](https://github.com/flashinfer-ai/flashinfer/releases?page=25)/[26页](https://github.com/flashinfer-ai/flashinfer/releases?page=26) 有七则同型 nightly | 已检查 | 只含自动构建元数据；没把七版说成七个设计，不泛扫提交 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases?page=2) 两页 10/8 项，到 `v2.28.3-1` Oct07 2025 | 已检查 | NCCL、NCCL4Py 分开，不用 tag commit 冒发版日 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases?page=6) 六页各10项，`v5.0.0rc1` Jan08→`v5.0.0rc0` Dec02 2025 | 已检查 | 仅有界正式／预览版 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases?page=2) 两页各10项，第二页止于 `v0.15.2` May27 2025 | 已检查 | 不以附件上传替代发布日期 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases?page=2) 两页各10项，第二页到 `ray-2.51.0` Oct30 2025 | 已检查 | 不扫其他子项目和一般 tag |
| SRC-MCP | [Specification Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首9项到尾，末 `2024-10-07` 实际 Nov07 2024 | 已检查 | 只核协议发布；不泛扫 SDK 或讨论 |

[周级定界与排除证据](./_sources/WEEKLY_CHECKS.md)保留日期字段、精确来源 Stop 和可独立复核的排除样本。

## 3. 候选与判断

以下是两件新补的周级可采事件；不重列日报既有候选。SGLang 发布与同一 PR 是同一证据链；Prime 仅增加同机制家族中的独立实验证据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang #16053 · Fix Qwen Next GDN w/ Radix Cache](https://github.com/sgl-project/sglang/pull/16053) | 2025-12-29 | 混合模型分段图必须绑定当前批的 recurrent tracking 字段，不能只把 Attention/KV 数据送进 replay；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-SGLANG`，[Ch51 · Cache Tree](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) 的额外状态与恢复契约、分段图 ownership |
| [Prime Intellect · Recursive Language Models: the paradigm of 2026](https://www.primeintellect.ai/blog/rlm) | 2026-01-01 | 不同实现与任务的实验把主模型／子调用 token、每命令限时与端到端等待分账，显示限制单次 REPL 不是成本上界；2+2+2=6 | 标准完成 | 仅报告：作者 API 设置内的局部证据；[AGENT-CONTEXT／Ch75](../../../../books/part-07-agent/75-context.md) 持续覆盖外置原文、独立子调用与端到端预算，不改长期原则 |

## 4. 证据与知识整合

### [SGLang #16053 · Fix Qwen Next GDN w/ Radix Cache](https://github.com/sgl-project/sglang/pull/16053)

这是已有部署路径的正确性变化，6 分仍定点深入直接补丁和作者回归；不扩到该版完整变更历史，也没有运行实现。

公开 PR `createdTime=2025-12-29T07:27:12Z`，Dec30 `05:06:06Z` merge `9416464`，随后进入 Jan01 `v0.5.7`，不计另一事件。实际[补丁](https://github.com/sgl-project/sglang/pull/16053.patch)只改 `piecewise_cuda_graph_runner.py`：extra buffer 已启用、radix cache 未禁用、spec algorithm 为 none 时分配 index、mask、seq-lens 三个 graph-owned tracking buffer；warmup/capture 将其切片随 ForwardBatch 传入，replay 按 `bs` 把当前批字段拷入静态地址再构造对应的 ForwardBatch。这样可避免图照常 replay 但缺少这条 recurrent state 消费路径；只在已有验证的环境采用关闭 cache／回到 eager 的回退策略。作者用 Qwen3-Next‑80B‑A3B‑Instruct、TP8、`extra_buffer` 开启分段图，报告两次连续 GSM8K（各 200 条）：修前第二次才有明显准确率退化，修后两次接近。此记录不是禁用 radix 或改用 eager 的 A/B；无完整独立 benchmark 协议，不采用准确率数字、吞吐或多模型普适保证。这一版本化实例不改变 Ch51 已有的统一索引和专用物理／恢复契约。

### [Prime Intellect · Recursive Language Models: the paradigm of 2026](https://www.primeintellect.ai/blog/rlm)

作者 Jan01 日期卡及正文；读实现约束、`Timing by Environment` 与 `Math-Python Environment Ablations`。作者的已发布 **GPT‑5‑mini API** 场景把 needle-in-haystack 的总 token 和完成时间分开：RLM 没调用子模型、总 token 反而降低，依然更慢；作者把它解释为普通模型几乎只做 prefill 且短答案可直接返回，而 RLM 多轮生成代码及最终回答耗更多 decode。它说明总 token 不是同端点墙钟代理，不单独证明 decode 是唯一原因。Math‑Python 用相同种子／数据顺序及同 50 个 prompts，在 120/300/600 秒的 **单命令**限时下比较同一组设置；作者观察有子调用提示的模式仍少用子模型，子调用没有带来该设定下的数学收益，主模型 token 节省很小。没有等价硬件、排队、端点费率、cache 或完整独立复现，不授通用超时参数、成本或 wall-clock 改善。

这是 Prime 对自己 scaffold/API 测量的补证，不是 [Daily 01-02 的论文 v1](../../01/02/README.md#recursive-language-models) 中 Qwen 跨任务外置访问/关子调用对照，也不是 2025 年首发。保留日报的原采用；周报仅在这个测量限制下说明任务、主／子模型及墙钟的分账。

## 5. 缺口与下一步

普通待办：无。以下外部限制不是未完成的普通扫描或候选审阅。

终态保留项不支持正面证据、Books 或无遗漏断言，也不用于性能或安全保证。Hunyuan 的用户明确全源 Stop 继续生效，不访问、不改入口、不重试、不委派，只在用户明确解除后的授权范围重开。Physical Intelligence 是此前的入口访问限制；只有平台明确恢复该公开入口或提供相应合法访问路径时才定点重开，不能靠用户许可单独解除平台限制。每日组历史目录或特定 OpenReview 验证问题，按[各日原停点](./_sources/DAILY_REUSE.md)保留；同日期范围的可靠目录、作者公开时间或同版正文到达时只定点恢复。Ai2 Papers 精选目录无可读日级全发表切片，只以匹配的具名论文原件或该日期可读官方目录恢复，Latest 目录已有界可独立复用。GitHub Releases REST 返回 `403 rate limit exceeded` 后停止，无重试；报告以官方 Releases 页面上的发布字段定界，不借其证明所有仓库活动。

窗外：旧 11 项日期原样保于归档；两件旧档未配对材料只在实际 W02 工作中按[现行日期证据](../_sources/W01_LEGACY_DELTA_20261122.md)定点确认，不挪进 2025-12-28～2026-01-03。

## 6. 复核

复核者：`/root`（本报告非作者）

结论：通过

独立回读旧 Git blob、七份已验日报的 193 条事件（190 个唯一 arXiv ID＋3 个独立材料）、44 个来源行的范围与 Stop，并抽核有实质影响的排除（MinT 公开采样接口、后到论文与 Jan05/06 归属不倒填、SGLang 旧 PP/EPD 等不以版本重计）。两件拟入选均回读原源：SGLang 公开 PR、单文件补丁与每次 200 题的连续运行日志／版本并账及 Ch51 的已有契约；Prime Timing 与 Math-Python 的 50 个 prompts、120/300/600 秒逐命令限时、任务范围与归因边界。未把所见发布日期说成全平台首发或无遗漏。没有 Books 变更，V3 结构校验及当前正文链接与空白检查通过；机器结果不替代本次复核。
