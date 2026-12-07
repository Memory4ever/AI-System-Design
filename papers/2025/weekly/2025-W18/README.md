# Weekly Research — 2025-W18

**规范：** V3
**窗口：** 2025-04-27 ～ 2025-05-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:55:01+08:00

## 1. 结论

已从 Git 恢复[旧稿原件](./_sources/LEGACY_2040758.txt)，内容对应 `2040758` 中的 blob `c993b348bc0c0788e0c76495162915791d79337d`。旧稿覆盖 04-28～05-04，历史日期和六维评分只供定位。当前周窗是北京时间 04-27～05-03。

[四份 Daily](./_sources/DAILY_REUSE.md)覆盖 04-30～05-03，按原独立复核范围复用证据和 Books 决定。04-27～29 缺 Daily，本周补查相应来源。周级机构与工程入口按实际日期段检查，arXiv 补查四个主题、12 类日期切片及具名原件。去重后，本周新增处理 **50 个材料家族**，26 个完成深入审阅，24 个完成标准审阅。Books 共整合 6 项、确认已有覆盖 37 项、保留为仅报告 7 项。

同卡 P/D 仍有两项独立选择。Semi-PD 在调整 SM 配额、重建 worker 时让权重和 KV 继续驻留。EcoServe 则在多个副本间错开 Prefill，利用预测的等待和解码余量接纳新请求。两项分别验证状态所有权与阶段协调的成本，已写入 Ch55。

另外四项变更落在各自的机制 owner。SwiftMoE 用固定 optimizer owner 接住动态 expert 放置。Ray 回归说明缩容要读取尚在等待的 gang。Softpick 给注意力全零读出，同时改变权重归一化与局部梯度。Leaderboard Illusion 的受限模拟说明退榜和任务分布漂移会同时改变比较图。外部材料及日期保留项见 §5。

## 2. 来源覆盖

[四份 Daily 及日期对照](./_sources/DAILY_REUSE.md)记录既有窗口和复核入口。[日级缺段与旧稿对照](./_sources/DAILY_DELTA.md)限定 04-27～29 及具名差额，保留正文、原入口与停点。[周级机构](./_sources/WEEKLY_ORG.md)、[工程来源](./_sources/WEEKLY_PROJECTS.md)和 [arXiv 缺段](./_sources/ARXIV_DELTA.md)按各自主题查补。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 四份 Daily 与邻日前后 RSS 实际日期段，04-27～29 无 RSS 条目 | 受阻 | Research 日级历史目录仍不全；初报按 RSS 归 04-30，与 05-02 同事故。 |
| SRC-ANTHROPIC | Daily 与公开 News/Research 04-28 两条，读用量研究方法及公开防守流程 | 已检查 | 仅授新闻目录和具名 Research。 |
| SRC-GOOGLE-AI | Daily 与 Google Research 四月归档九条；DeepMind 具名 04-29 论文对到 2024 年 arXiv 早稿 | 受阻 | Google Publications 的年份字段欠精确首公开日。 |
| SRC-META-AI | Daily 与 Meta Blog 原存第 4 页，定点回读 LlamaCon、防护工具及 Private Processing 架构原文 | 受阻 | Publications 当前不可读；官网预览、工具发布及论文分责。 |
| SRC-QWEN | Daily 与原 Blog 第 2、3 页包住日期范围，04-29 发布，读当日官方博客 | 已检查 | 五月技术报告属于同家族后续事件。 |
| SRC-DEEPSEEK | Daily、API Changelog 03-24～05-28 可读日期段，具名 Prover V2 复用 Daily | 受阻 | 旧全研究目录尚未恢复。 |
| SRC-MOONSHOT | Daily 与官方平台 Blog 04-07～05-06 日期片段及 changelog 相同边界 | 已检查 | 不授未列仓库发布。 |
| SRC-TENCENT-HUNYUAN | 仅读已在库内的 Daily 与后来复核记录中的全源 Stop | 受阻 | 历史缺段仅在用户解除该来源 Stop 后定点重开。 |
| SRC-ZAI | Daily 保存 Research 终页和发布记录起点；补检旧 GLM-4 具名原件 | 受阻 | 当前研究目录不覆盖四月。 |
| SRC-BYTEDANCE-SEED | 复算保存的官方 2025 US Blog/Papers 日期片段，04-27～29 无返回日期行 | 已检查 | 仅实际 locale/入口；不以门面字段归论文首公开。 |
| SRC-BAIDU-ERNIE | Daily 保存技术 Blog 实际终页；仓库 Releases 显示 06-30 ERNIE 4.5 | 受阻 | 四月技术入口日级切片缺失。 |
| SRC-XIAOMI-MIMO | Daily 核过 MiMo-7B 精确版本 04-30，定点查看 README 与 Paper 入口 | 受阻 | 仍缺 04-27～29 原博客目录。 |
| SRC-MINIMAX | Daily 保存的中英文博客及 Agent 目录；官方具名 MiniMax-01 在一月 | 受阻 | 当前保留卡片缺四月历史段。 |
| SRC-ARXIV | 复用四份 Daily；缺段核四个主题查询、12 类日期交集、实际历史公告切片及精确 DOI 包络。见 [arXiv 原件](./_sources/ARXIV_DELTA.md) | 受阻 | 04-27 异常/延期公告与全体历史分类索引无可审完整日级段，具名材料日期及修订限权见 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的日期列表在 2025-05-07 Mistral Medium 3 / Le Chat Enterprise 与 04-09 Evaluating RAG with LLM as a Judge 之间跨窗。再核[官方更新](https://docs.mistral.ai/resources/release-notes) 05-07 Medium 3 → 04-16 Classifier Factory，两列表均无本窗条目。 | 已检查 | 仅公开 News 与 API 更新目录。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 及 `?o=10` 至 `?o=80` 共九页，每页 10 条，至 2025 年级记录，只有年份/会议信息。沿 [Latest](https://allenai.org/research) `?o=9` 递进到 [`?o=72`](https://allenai.org/research?o=72)，该页 06-03 critical batch size → 04-28 Atlantes → 04-15 DataDecide 跨窗；`?o=81` 为 03-13 OLMo 2 32B 等更早项，停止。另核 [05 月通讯](https://allenai.org/newsletters/2025-05-newsletter) 和 [OLMo 官方 Release Notes](https://docs.allenai.org/release_notes/olmo-release-notes/index.html#olmo-2-1b-may-2025)。 | 受阻 | Latest 日期切片已查，具名 `Olmo 2 1B` 与 Atlantes 原件已核。Papers 自称精选且无日级字段，须取得按日官方切片或具名作者/论文的确切公开原件才能扩大覆盖断言。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 全 4 条，最早 2025-05-29 FLUX.1 Kontext。补看 [Blog](https://bfl.ai/blog) 页内原始序列化数据 31 组唯一 `publishedAt`+标题；05-29 Kontext → 01-16 FLUX Pro Finetuning API 越窗，最早 2024-08-01。 | 已检查 | Research 只授实际列出的四项。Blog 补足其当前可见日期层。 |
| SRC-PHYSICAL-INTELLIGENCE | 指定[官方首页](https://www.pi.website/)本轮正常返回正文与完整日期卡，站内同页导航直接打开 [Research/Blog](https://www.pi.website/blog)，2025-05-28 VLAs that Train Fast → 04-22 π0.5 → 02-26 Teaching Robots。可读的是日期目录，本窗无目录项。 | 已检查 | [W46 §2](../../../2026/weekly/2026-W46/README.md) 曾遇 challenge，[W47](../../../2026/weekly/2026-W47/README.md) 与 [W48](../../../2026/weekly/2026-W48/README.md) 记录后续正常可见的公开页面。本轮直接访问正常公开主页及其链接，不重试挑战或改道绕过；范围只授本轮返回页面。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 研究卡 2025-09-16 Bigger and Better Worlds → 2024-12-02 Generating Worlds；访谈分栏 2025-10-28 → 2024-09-20。两栏越过本窗，停止于相邻旧卡。 | 已检查 | 只授公开目录与分栏日期。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全 3 个日期块，2026-07-26 → 2025-07-03 → 2024-09-04，无分页。 | 已检查 | CEO 变更或融资消息不能支撑技术贡献，且均在窗外。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 首屏 9 项，内嵌供页面 Load more 的数据共 12 项，最早为 [2025-08-09 Building frontier open intelligence](https://reflection.ai/blog/building-frontier-open-intelligencence)。[News](https://reflection.ai/news) 重定向 Newsroom，所返回 9 项数据 `date/url` 均为 2026 年。对 2025 年 4–5 月创立与技术发布进行有界域名检索，命中 08-09 原文，未得目标周技术发布。 | 受阻 | Blog/Newsroom 当前返回的目录均止于窗后，Newsroom 的 Load more 在已取得的数据中无可查历史页。需当时可枚举目录或窗口内带日的具名官方技术原件；不以切片作本窗无事件结论。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 文本中唯一正式机构事件为 2026-03-10 Official launch，项目窗口在此前。 | 不适用 | 按研究机构的公开入口，不涵盖成员此前独立工作。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 共 8 日期项，最早 2025-09-10 Defeating Nondeterminism in LLM Inference；[News](https://thinkingmachines.ai/news/) 共 16 项，最早 10-01 Announcing Tinker。均至列表末尾。 | 受阻 | 可见作者目录未跨目标周，不能由公开目录的起点证明机构不存在或更早没有相关研究。仅有可核的同期官方技术原件或历史日期清单时扩大覆盖。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 2025-05-11 INTELLECT-2 release → 04-28 Planetary-Scale Inference → 04-15 INTELLECT-2 训练，读窗口内一篇正式原文和所链接的三项作者代码说明。 | 已检查 | 只采用研究预览中的条件推导及代码身份。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 的 `<time>` 由 2025-05-12 Continuous Thought Machine 中英文卡（同一事件）越至 04-04 研究员访谈及 04-01 条目。核 [GitHub](https://github.com/SakanaAI) 公开 org 项目入口，以及 April 28 / May 1 / May 2 定向检索，未形成需打开的具名窗口发布。 | 已检查 | GitHub 项目置顶和更新时间不能作首公开证据，不遍历普通提交。 |
| SRC-RECURSIVE | [Recent Stories](https://recursive.com/) 及 [Updates](https://recursive.com/updates) 当前目录 7 张有时间标签的卡、5 个日期，最早 2026-05-13～05-14 公开出潜消息，首批可见研究卡为该年 06-11。 | 不适用 | 所载公开机构启动晚于本窗，不推断团队成员的独立旧研究。 |
| SRC-MIND-LAB | [Mind Lab](https://macaron.im/mindlab) 重定向官网。从站内 [Publications](https://www.mindlab.im/publications) 查全 7 条（最早 2026-05-12 δ-mem），[Updates](https://www.mindlab.im/updates) 最早为 2025-12-01 Introducing Mind Lab。 | 不适用 | 公开研究入口及机构介绍均在窗后。 |
| SRC-SAND-AI | [org](https://github.com/orgs/SandAI-org/repositories) 当前列表读到 11 个仓库链接含 `.github`。复查 [官方 Research](https://sand.ai/research/) 公开记录，2025-04-21 MAGI-1 inference code/weights 与 MagiAttention code 均窗前；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 可见空页；[MagiAttention Releases 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 条，2025-05-13 `14:00:14Z` → 04-21 `01:51:24Z` 越窗并到末页，首/次页实际 10/5 条。 | 已检查 | 已检查该范围的技术公开目录与 release；一次批量请求的两个具名仓历史提交 API 返回 403 限流后停止。无需以普通提交替代项目公开事件。 |
| SRC-EVERMIND | [官网](https://evermind.ai/) 当前研究入口与 [Blogs](https://evermind.ai/blogs) 的 121 个 `<time>`，最早 2025-09-30 EverOS LoCoMo。关联 [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 可见 `page=1..3` 为 10/10/7 条，末条 `2026-06-06T05:50:36Z`。 | 受阻 | 官方目录及 GitHub release 实际范围均在窗后，未知本窗是否有早期正文。只以可核同期官方目录或具名原件定点重开。 |
| SRC-METR | [Research](https://metr.org/research/) 有界核到 2025-06-05 Recent Frontier Models Are Reward Hacking → 04-16 o3/o4-mini Evaluation；[Updates](https://metr.org/blog/) 的 06-27 Risk Transparency → 03-15 OSTP，日期段越窗。[Notes](https://metr.org/notes/) 可见末项 08-22，止目录末尾。 | 已检查 | Research、Updates 均跨目标窗，无日期卡需要核正文。Notes 仅授实际可见范围。 |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，窗边相邻 `v2.7.1` 06-05、`v2.7.0` 04-24；窗内零 Release。第 3 页 10 条全部更早，首项 2024-03-28，止。 | 已检查 | GitHub Release 事件。 |
| SRC-MEGATRON-LM | [Releases 第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 和[第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5) 各 10 条，前页最早 `core_v0.12.0` 05-07，后页最新 `v0.12.0rc3` 04-16；窗内零 Release。 | 已检查 | Git tag 和发布条目分开。 |
| SRC-DEEPSPEED | [Releases 第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 和[第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 各 10 条；第 4 页跨窗，邻接 `v0.16.8` 05-20、`v0.16.7` 04-18；窗内零 Release。 | 已检查 | GitHub Release 事件。 |
| SRC-VERL | [Releases 第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条、第 2 页 6 条到末项，邻接 `v0.4.0` 06-07、`v0.3.0.post1` 04-03；窗内零 Release。 | 已检查 | 不借后来的版本接口追认窗内公开。 |
| SRC-VLLM | [Releases 第 5 页](https://github.com/vllm-project/vllm/releases?page=5)、[第 6 页](https://github.com/vllm-project/vllm/releases?page=6)、第 7 页各 10 条；第 5 页最早 05-15，第 6 页含 `v0.8.5` 和 `v0.8.5.post1`，最近窗前为 `v0.8.4` 04-14，第 7 页全早于本窗。 | 已检查 | 两个发布事件并为同一发布家族，旧 PR 日期另记。 |
| SRC-SGLANG | [Releases 第 4 页](https://github.com/sgl-project/sglang/releases?page=4)、[第 5 页](https://github.com/sgl-project/sglang/releases?page=5)、第 6 页各 10 条；第 5 页窗内为 `v0.4.6`，邻接 `v0.4.7` 06-12、`v0.4.5` 04-07。维护者在 [#6279](https://github.com/sgl-project/sglang/issues/6279) 说明 Release 页只维护主要版本，故补 [PyPI JSON](https://pypi.org/pypi/sglang/json) 目录实际 161 个含文件版本，邻接 `0.4.5.post3` 04-22 到 `0.4.6.post3` 05-10，窗内另有 `post1`、`post2`。 | 已检查 | 两个 post 是同一家族的独立 artifact 事件，见下方定点 diff。 |
| SRC-TRITON-LANGUAGE | [GitHub Releases](https://github.com/triton-lang/triton/releases) 首页八条最早 `v3.4.0` 07-31，第 2 页没有条目。项目 [PyPI 发布史](https://pypi.org/project/triton/#history) 跨窗 `3.3.0` 04-09、`3.3.1` 05-29，无窗内发布。 | 已检查 | 只核编译器语言；PyPI 日期是官方 artifact 日期。 |
| SRC-FLASHINFER | [Releases 第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36)、[第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)、第 38 页各 10 条；第 37 页最近窗边 `v0.2.6` 06-07、`v0.2.5` 04-04。项目 [PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 123 个含文件版本给出相同邻接，无窗内独立发布。 | 已检查 | vLLM V1 中的 FlashInfer backend 接入归 vLLM 发布事件。 |
| SRC-NCCL | [GitHub Releases 第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 九条到末项 `v2.28.3-1`，第 3 页无条目，日期未到本窗；转查 [NVIDIA Release Notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html) 2.26.2、2.26.5、2.27.3 和 [官方分发包 JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json) 35 个含文件版本，邻界 04-08 的 2.26.2.post1、06-04 的 2.27.3。窗内 `2.26.5`。 | 已检查 | 05-03 是 NVIDIA wheel 上传对应北京时间，不由代码 tag 推公开日期。 |
| SRC-HF-TRANSFORMERS | [Releases 第 8 页](https://github.com/huggingface/transformers/releases?page=8)、[第 9 页](https://github.com/huggingface/transformers/releases?page=9)、第 10 页各 10 条；第 9 页窗边为 04-24 Qwen2.5-Omni preview、05-08 多个 preview，第 10 页最新为 04-22。唯一窗内为 [Llama Guard 4 preview](https://github.com/huggingface/transformers/releases/tag/v4.51.3-LlamaGuard-preview)，`2025-04-30T08:43:37Z`。 | 已检查 | 官方明确为基于 main 的非 semver tag，按模型家族的配套 artifact 记录。 |
| SRC-KSERVE | [Releases 第 2 页](https://github.com/kserve/kserve/releases?page=2)、[第 3 页](https://github.com/kserve/kserve/releases?page=3) 各 10 条，后者窗边 `v0.15.1` 05-15、`v0.15.0` 03-31；无窗内 Release。 | 已检查 | 只限可见发布条目。 |
| SRC-RAY | [Releases 第 3 页](https://github.com/ray-project/ray/releases?page=3)、[第 4 页](https://github.com/ray-project/ray/releases?page=4)、第 5 页各 10 条；第 4 页唯一窗内 `ray-2.45.0`，邻接 `ray-2.46.0` 05-08、`ray-2.44.1` 03-28。 | 已检查 | 发布与较早 PR 分开。 |
| SRC-MCP | [规范 Releases 列表](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9 条，窗边规范 `2025-06-18` 的发布时间为 06-19 BJT，`2025-03-26` 为 03-26；第 2 页无条目。窗内零规范 Release。 | 已检查 | 规范日期字段和 GitHub 发布元数据分开，范围为规范库。 |
| SRC-OPENREVIEW | 沿 4 份 Daily 的具名论坛、会议早稿与版本处置，确认原停止范围 | 受阻 | 原日报未取得的公开论坛身份沿各具体停点。会议展示与同一论文首发分开。 |
| SRC-USENIX | 复用 05-01 Daily 的 Genie 具名 NSDI poster 和官方时刻 | 已检查 | 只授该场展示时间与身份。 |
| SRC-TENSORRT-LLM | Dynamo 已知 backend 例外触发；工程记录第 8、9 页各十条，核 `v0.20.0rc1` 原件 | 已检查 | 预览引擎可用路径与 Dynamo 示例不可用并存。 |
| SRC-DEEPGEMM | SGLang `#5580` 启用条件触发；上游 GitHub Releases 首 10 条最早 09-29，第 2 页为空 | 已检查 | 只授绑定和可见 Releases，不推上游无早期实现。 |
| SRC-DEEPEP | SGLang `#5068` 低时延适配触发；上游所见 Releases 末条为 09-16 | 已检查 | 已核 SGLang 绑定，当前上游 releases 不授四月版本全史。 |
| SRC-JAX | 旧稿训练主线触发；Release 第 3 页和 PyPI 199 个版本，邻窗 04-17 与 05-22 | 已检查 | 只授正式发布和 artifact。 |
| SRC-KUEUE | Ray placement-group 反侧触发；release 第 11、12 页夹 04-25～05-27 | 已检查 | 只授实际可见发布。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases?page=8) | 旧档具名触发；第 7、8 页 10/4 项，夹住 `v0.2.0`，查 tag Planner | 已检查 | 实验 backend 和真实生产资格分别验证。 |
| 表外：[NAACL Anthology](https://aclanthology.org/events/naacl-2025/) | 04-28 ACL 官方公告交叉核两篇具名长文和 Phonemes 版本差额 | 已检查 | 只处理相同卷及具名全文。 |
| 表外：[ICPC](https://conf.researchr.org/details/icpc-2025/icpc-2025-research/17/Large-Language-Models-are-Qualified-Benchmark-Builders-Rebuilding-Pre-Training-Datas) | 只查同题预印本、会议排期与 IEEE 收录，原匿名历史访问记录到 04-25 | 已检查 | 历史 PDF 字节未恢复，日期只用于同家族去重。 |
| 表外：[AWS Nova Premier](https://aws.amazon.com/blogs/aws/amazon-nova-premier-our-most-capable-model-for-complex-tasks-and-teacher-for-model-distillation/) | 只核旧稿具名 04-30 正文、模型可用性和 teacher 角色 | 已检查 | 未披露长久设计增量；无 AWS 全站范围。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen3 发布](https://qwenlm.github.io/blog/qwen3/) | 2025-04-29 | 同一 checkpoint 承载思考和直接回答，发布材料说明模式融合的训练阶段，使运行时模式及预算成为单独的服务身份；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 · Reasoning Budget](../../../../books/part-05-inference-system/56-inference-scheduling.md#reasoning-budget-必须进入调度与评估身份) |
| [Prime Intellect · Planetary-Scale Inference](https://www.primeintellect.ai/blog/inference) | 2025-04-28 | 把公网 PP 的串行 hop 和 batch 带宽条件显式带入与单机 baseline 的比较；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 · 低带宽拓扑](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps) |
| [Meta · Private Processing](https://engineering.fb.com/2025/04/29/security/whatsapp-private-processing-ai-tools/) | 2025-04-29 | 分别验证请求明文的 TEE 执行边界和网络身份暴露，给出客户端、流量与代码证明的责任拆分；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · Private Inference](../../../../books/part-06-ai-infrastructure/72-security.md#private-inference-是跨协议编码内存与硬件的联合合同) |
| [Meta · LlamaFirewall](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) | 2025-04-29 | 把输入检测、行为与意图审计、静态代码检查接到独立的运行时观察和阻断点；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 执行前防护](../../../../books/part-06-ai-infrastructure/72-security.md#pre-execution-guardrail检测-off-task-不能等到副作用发生后) |
| [Llama Guard 4](https://huggingface.co/meta-llama/Llama-Guard-4-12B) | 2025-04-29 | 由有共享专家的混合模型取常开专家路径初始化 dense 多模态分类器，以指定分类准则重新验收；2+2+2=6 | 深入完成 | 仅报告：仅采用应用级裁剪与分类用途的具名实例，缺剪枝前后同政策消融，不能给出通用 MoE 迁移结论 |
| [The Leaderboard Illusion](https://arxiv.org/html/2504.20879v1) | 2025-04-30 | 分解公开排名背后的待选版本、比较人口和停止采样，通过模拟说明比较图能随任务分布变化而偏移；3+2+3=8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Anchor 与比较人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#anchor-先固定比较坐标再验证目标人口上的效度) |
| [UniversalRAG](https://arxiv.org/html/2504.20734v1) | 2025-04-30 | 把是否检索、模态和检索单元粒度交给路由显式选择，同时暴露跨域路由与作答质量差别；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · Online Retrieval Pipeline](../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline) |
| [Meta Policy Optimization](https://arxiv.org/html/2504.20157v1) | 2025-04-30 | 将评分 rubric 交给外环版本化迭代；训练时的 reward 涨幅与固定测试下的策略质量须分别比较；2+2+3=7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 · 跟踪变化中的奖励尺子](../../../../books/part-04-training-system/31-rlhf.md#policy-变化以后奖励尺子怎样跟踪) |
| [Softpick](https://arxiv.org/html/2504.20966v1) | 2025-04-30 | 以保留分母惩罚的截断归一核赋予注意力头全零读取路径，给出有限训练下的 sink 与激活诊断；3+2+2=7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 · 归一化与 no-op](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op) |
| [SGLang v0.4.6 发布族](https://github.com/sgl-project/sglang/releases/tag/v0.4.6) | 2025-04-28 | 把 P/D KV 交接从逐槽扩展到显式页布局，并区分模拟 warmup、实际可消费路径和阶段兼容；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 · 交接布局](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |
| [vLLM v0.8.5 与 post1](https://github.com/vllm-project/vllm/releases/tag/v0.8.5) | 2025-04-29 | 外部 KV 的匹配、页面预留与 worker 分层可读成为三个状态，后续修复暴露跨层 AOT 窗口和请求对象寿命；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 · 分层 KV 数据面](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面) |
| [TensorRT-LLM v0.20.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc1) | 2025-04-29 | 以 MNNVL 可寻址 workspace、变长计数和反向索引扩出 MoE 通信路径，快速分支条件显式；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · Routed Activation Materialization](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从-routed-activation-materialization-到-indexed-execution) |
| [Ray 2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0) | 2025-04-30 | 把待置放 gang 的资源需求纳入缩容保留判断，避免未来需求与当前 idle 观察冲突；2+2+2=6 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 · Gang、Queue 与 Fairness](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gangqueue-与-fairness) |
| [NVIDIA Dynamo v0.2.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.0) | 2025-05-01 | 预览 Planner 从静态角色池迈向按 backlog 与 KV 占用调容量，并区分 ready 和 drain；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-DYNAMO` [Ch52 · Planner 是反馈控制](../../../../books/part-05-inference-system/52-dynamo.md#planner-是反馈控制) |
| [NVIDIA NCCL 2.26.5](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html) | 2025-05-03 | cuMem host allocation 从按版本推资格改为检测当前环境分配可行，失败回退；2+2+2=6 | 深入完成 | 仅报告：按当版 cuMem 环境检查及失败回退采用，未验证为一般 runtime 或集群保证 |
| [Triton-distributed](https://arxiv.org/html/2504.19442v1) | 2025-04-29 | 在计算 kernel 中用 device wait 和依赖 token 表达跨 rank 数据就绪，通信和消费分开；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · Kernel 内 Remote Memory](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) |
| [Dynamic Spatial-Temporal Orchestration（Bullet）](https://arxiv.org/html/2504.19516v1) | 2025-04-29 | 同设备 P/D 把 SM 份额和 deadline 约束连到单层调度，并以干扰 profile 作为必要输入；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 · 共驻与分离之间](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [FlashOverlap](https://arxiv.org/html/2504.19519v1) | 2025-04-29 | 从逐 tile 计算进度产生连续可通信数据，再恢复消费顺序，给通用库 collective 以更早入口；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · Collective Policy](../../../../books/part-04-training-system/36-distributed-training.md#从静态通信配置到受验证的-collective-policy) |
| [NORA](https://arxiv.org/html/2504.19854v1) | 2025-04-29 | 小型 VLA 把动作码表、动作序列长度和闭环消费者连为可验接口，暴露 tokenizer 归因边界；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · VLA policy](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy) |
| [Semi-disaggregated P/D](https://arxiv.org/html/2504.19867v1) | 2025-04-29 | 让 P/D worker 的重建脱离常驻权重与 KV owner，仍需对共享页和原子交接负责；2+2+3=7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [具体章节](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [SwiftMoE](https://arxiv.org/html/2504.19925v1) | 2025-04-29 | 固定每个 expert 的 optimizer 分片身份，按每步负载重新放置供执行的权重副本；2+2+3=7 | 深入完成 | 整合：`TRAIN-ZERO` [具体章节](../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner) |
| [Mem0](https://arxiv.org/html/2504.19413v1) | 2025-04-29 | 把既有历史原文与抽取、合并的长期记忆分开用于检索和响应，显出写入及在线读取的分账；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 · Memory Write](../../../../books/part-07-agent/77-memory.md#memory-write-是高风险决策) |
| [TD-EVAL](https://arxiv.org/html/2504.19982v1) | 2025-04-29 | 用 backend 一致性和策略合规定位逐轮错误，再对整段做比较评价，二者不共享同一分母；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 行为层级与证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估必须把行为层级测试分布与发布证据分开) |
| [UQLM](https://arxiv.org/html/2504.19254v1) | 2025-04-29 | 黑盒采样、白盒 token 概率和 Judge 可见范围不同，混在相同分数尺度也须独立校准；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序和校准](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [VideoHallu 数据集发布](https://huggingface.co/datasets/IntelligenceLab/VideoHallu/tree/e41764e8681f58d95a6bcb98f70cb5be45e3c0df) | 2025-05-02 | 以反常识画面和对应问答检查模型能否根据视频作答；冻结首表支持按问答、视频和标注字段分别核分母；2+2+2=6 | 标准完成 | 仅报告：保留冻结发布物与其评测条件，缺跨分布验证和可从首表重建的实验划分 |
| [EcoServe](https://arxiv.org/html/2504.18154v1) | 2025-04-28 | 在副本内阶段分时、跨副本错开 Prefill，以即时进展和预估余量配置入队；2+2+3=7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55 · 共驻与分离之间](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1) | 2025-04-28 | 分别测用户看见的输出节奏与后端生成节奏，指出只有后者释放调度预算；2+2+2=6 | 标准完成 | 仅报告：用户阅读与后端生成的分责来自独立对照，其 WPS 预算替代指标不足以新增生产调度约束 |
| [PCCL](https://arxiv.org/html/2504.18658v1) | 2025-04-29 | 按拓扑将 GPU 子组映到独立 NIC，并在分层 collective 后恢复消费顺序；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理) |
| [Adaptra](https://arxiv.org/html/2504.19232v1) | 2025-04-29 | 失速时动态改变 pipeline warm-up 与跨 stage 数据路径，保留依赖和内存预算；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 · Readiness](../../../../books/part-04-training-system/38-pipeline-parallel.md#runtime-variability-下由-readiness-取得-dispatch-authority) |
| [Learning to Drive from a World Model](https://arxiv.org/html/2504.19077v1) | 2025-04-29 | 以可干预模拟给策略生成 on-policy 训练反馈，区分回放画面与闭环效果；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · Planning](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout) |
| [GVPO](https://arxiv.org/html/2504.19599v1) | 2025-04-29 | 把 KL 约束目标重写为组内残差方差，明确最优解依赖 reference support；2+1+2=5 | 标准完成 | 仅报告：总体最优条件可核，v1 缺可比较的训练收敛证据，不为神经参数空间采用此结论 |
| [RAG safety](https://arxiv.org/html/2504.18041v1) | 2025-04-28 | 分开原模型与接入证据后的安全测量，以检索人口改变作为配置反例；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 信任边界](../../../../books/part-06-ai-infrastructure/72-security.md#从资产与信任边界开始) |
| [DREAM](https://arxiv.org/html/2504.18053v1) | 2025-04-28 | 在多模态防护中分别测联合风险识别与正常请求过拒；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 图文输入](../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义) |
| [VLM Training Data Audit](https://arxiv.org/html/2504.18349v1) | 2025-04-28 | 重建同源成员／非成员对照，检验审计器是否只学到采样来源；2+2+3=7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · Membership Signal](../../../../books/part-06-ai-infrastructure/72-security.md#membership-signal-必须先通过可识别性审计) |
| [Fast-Slow Thinking](https://arxiv.org/html/2504.18458v1) | 2025-04-28 | 把模型成功率和输入复杂度分开用作训练数据、长度与参考策略的条件；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Reasoning Cost](../../../../books/part-04-training-system/33-grpo.md#reasoning-cost-也是版本化的-reward-prior) |
| [Susceptibilities](https://arxiv.org/html/2504.18274v1) | 2025-04-28 | 在局部后验用 observable–loss 协方差估计训练分布扰动的影响；2+1+2=5 | 标准完成 | 仅报告：局部后验近似、短上下文小模型及分布设置限定，尚无大模型的独立因果对照 |
| [TLoRA](https://arxiv.org/pdf/2504.18735v1) | 2025-04-29 | 固定双随机基并训练小矩阵和层级尺度，提供更少可训练参数的表示压力；2+1+2=5 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 · 冻结随机基座](../../../../books/part-04-training-system/30-lora.md#冻结随机基座是另一种训练假设) |
| [WuNeng](https://arxiv.org/html/2504.19191v1) | 2025-04-29 | 以同层 attention 与 recurrence 分工验证 hybrid heads 的表示入口；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 · Hybrid 与迁移](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [SLM function calling](https://arxiv.org/html/2504.19277v1) | 2025-04-29 | 分别测结构解析、工具语义与端侧费用，避免用格式替代任务成功；2+1+2=5 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 · Tool Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-contract) |
| [AndroidGen](https://arxiv.org/html/2504.19298v1) | 2025-04-29 | 用真实模拟状态裁出已达成子目标的前缀，限制合成训练轨迹的采用；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Trajectory Judge](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据) |
| [Unified guardrailing](https://arxiv.org/html/2504.19333v1) | 2025-04-29 | 让分类器消费政策文本并比较多个规则及权重合并方案；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 动态规则](../../../../books/part-06-ai-infrastructure/72-security.md#动态规则先绑定可信事实与输入来源) |
| [Location privacy assessment](https://arxiv.org/html/2504.19373v1) | 2025-04-29 | 用具名配对样本检查部署输出中的位置隐私，区分能力和披露许可；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 隐私检测](../../../../books/part-06-ai-infrastructure/72-security.md#隐私检测是-policy-bound-sensor不是安全判决) |
| [Judgment score formats](https://arxiv.org/html/2504.19445v1) | 2025-04-29 | 以标签交换和阈值对照揭出二元与连续读出的负判偏差；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序、校准和阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Long Context Hallucination Detection](https://arxiv.org/html/2504.19457v1) | 2025-04-29 | 跨块压缩原证并聚合一致性，区分漏支持和证据矛盾；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Reference Coverage](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-coverage-决定未匹配能否被判错) |
| [MINDcraft / MineCollab](https://arxiv.org/html/2504.17950v1) | 2025-04-28 | 用受控游戏任务拆开计划可见性、环境权限、沟通与出动作；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 · 通信](../../../../books/part-07-agent/82-multi-agent.md#通信先决定传什么再决定怎样压缩) |
| [Random-Set Large Language Models](https://arxiv.org/html/2504.18085v1) | 2025-04-28 | 给有限 token 集合分配置信质量，分别验排序、置信宽度和回答效果；2+2+2=6 | 标准完成 | 仅报告：在有限 QA 里说明 token 置信集合的读出，缺相同预算下的其它 UQ 方法对照 |
| [LLM uncertainty measurement and mitigation comparison](https://arxiv.org/html/2504.18346v1) | 2025-04-28 | 同题展示排序辨识变好而概率校准变差的对照；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序、校准和阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [BrowseComp-ZH](https://arxiv.org/html/2504.19314v1) | 2025-04-29 | 把中文网页可访问性、难度与答案唯一性分别纳入检索型评价设计；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估与分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [GPA-RAM](https://arxiv.org/html/2504.19683v1) | 2025-04-29 | 用可复用的初始抓取先验支持后续动作，分开视觉空间与时序更新；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 动作先验](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#动作先验与跨本体参考必须分开验收) |
| [Max-Affine Attention](https://arxiv.org/html/2504.19901v1) | 2025-04-29 | 单头配合线性预处理实现受限 max-affine 分区，明确表达性与可训练性的区别；2+1+2=5 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 · 单层函数表达范围](../../../../books/part-02-model/14-self-attention.md#全局可见不等于单层能够表达全局函数) |

## 4. 证据与知识整合

### [Qwen3 发布](https://qwenlm.github.io/blog/qwen3/)

当日官方文档的 Key Features、Post-training 和 Develop with Qwen3 指向同一个变化：调用方可在一套支持混合模式的权重中选择是否思考，仍需保留模板、模式、预算和解析版本。发布说明给出长 CoT cold start、基于规则的 reasoning RL、长短行为融合 SFT 和 general RL 四阶段。作者的跨预算图只支持其披露设置下的表现变化，缺少能把变化单独归因于模式融合的对照，也缺统一硬件下的时延、负载、排队和 SLO 对照。五月同家族论文作为后续事件处理。[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#reasoning-budget-必须进入调度与评估身份) 已把 checkpoint、路由与预算作为服务对象。发布所述融合阶段作为版本实例，缺隔离融合步骤的同预算对照，未据此修改 Ch31。SGLang `0.4.6.post1` 的 parser 和 vLLM `v0.8.5` 的模型适配归此家族，另见[工程原件](./_sources/WEEKLY_PROJECTS.md)。

### [Prime Intellect · Planetary-Scale Inference](https://www.primeintellect.ai/blog/inference)

当期预览的 Trading-Off Memory and Latency 令显存上限对应的批量近似随均衡 stage 数增长，在可忽略序列化的模型下将每步串行 hop 加入吞吐临界条件。Asynchronous Pipelining 的反例又假设整批和单个微批都由权重读取主导，此时即使链路时延取零，逐微批重复权重读取仍可抵消重叠收益。实际模型、batch、KV 占用、链路延迟和容错分开检验。三项公开代码角色见 [机构记录](./_sources/WEEKLY_ORG.md#拟入选与排除)，当前代码不能代表当周性能。Ch56 已将串行 hops、每跳 bytes、decode steps、microbatch overlap 和 KV residency 纳入放置预算，本周保留公式作为条件示例。

### [Meta · Private Processing](https://engineering.fb.com/2025/04/29/security/whatsapp-private-processing-ai-tools/)

04-29 工程预览的 Request flow 分别描述 third-party relay 转送 OHTTP、请求端以 RA-TLS 校验 TEE 及第三方透明记录、端到 TEE 的临时会话密钥与请求清理。验证正在运行预期代码、隐藏直接请求者地址和保护请求明文是三项条件；任何一项通过仍需约束另一项的受信组件和生命周期。其威胁模型、non-targetability 与可审计承诺是架构描述，未做独立复现。Ch72 已按明文落点、通道和可观察性分别建模；本周把三种条件留作具名系统实例。

### [Meta · LlamaFirewall](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/)

04-29 作者研究页和保护工具公告同家族。保护工具的公开分工是输入分类、实验性轨迹一致性检查与代码静态检查，带来多处 false-positive 和误放行的联合维护。独立读到的当前官方链接 PDF 为 1,221,866 字节，创建及修改均为 05-05T22:14:30Z（北京时间 05-06）。只采用 04-29 发布及研究摘要已交代的架构，把该 PDF 和 05-07 arXiv v1 的评测留待后续公开事件。Ch72 已区分执行前的监测信号与 executor 授权；不能从多层检测授广义安全保证。

### [Llama Guard 4](https://huggingface.co/meta-llama/Llama-Guard-4-12B)

[Meta 当期发布](https://ai.meta.com/blog/ai-defenders-program-llama-protection-tools/)和[发布合作方](https://huggingface.co/blog/llama-guard-4)同标 04-29，04-30 的 Transformers 非 semver preview 为配套 artifact。作者 Model Architecture / Model Training 说明 Scout 各 MoE 层移除 routed experts 与 router，保留 shared expert 权重作为 dense 层初始化，没有额外预训练，再以安全分类数据做后训练。Evaluation 比较绑定特定 hazard policy；作者明确未拿政策不等价的其他模型直接比较。不能由保留权重推出原生成能力、剪枝单因素收益或目标硬件实际延迟。作者 Model Card 当前可读。当期合作方的 Model Details 也给出裁剪与后训练步骤。仓库 history API 为 401，未取得原权重快照。作者比较中的 multilingual recall 有反退，早期视觉基线只看多图输入的末图。

### [The Leaderboard Illusion](https://arxiv.org/html/2504.20879v1)

v1 §3–5 与 §7 的足够证据落在未公开候选的选择性筛选、比较图中的采样暴露与退榜、训练数据与评价人群重叠。§5 的两阶段四模型模拟只复现了设计可能性。真实匿名模型身份由代理线索推定，窗口有限且缺全量票。[平台原回应](https://arena.ai/blog/our-response)质疑抽样份额、置信区间、身份推定和 Arena-Hard 对线上投票的代表性。Ch66 已接入退榜与任务漂移的联动，以及开发候选选择预算须独立复验的测量设计。平台回应标 05-09、后更新，用于限制解释。真实平台的因果归属、供应方份额和大于置信区间的排序差额均不采用。

### [UniversalRAG](https://arxiv.org/html/2504.20734v1)

v1 §2–4，Tables 1–3 和 Figure 4。查询可跳过检索或选择段落、文档、图像、片段、视频；专用 encoder 接受所选检索单元。统一索引和随机路由等对照支持作者数据集内的归纳偏置，单独训练的分类器跨域退化，路由 accuracy 与生成质量不同步。这里的 DistilBERT/T5 跨域路由下降，同表的 GPT-4o 免训练路由没有同向变化，跨域 ensemble 的平均回答分也低于 GPT-4o。测试任务定义了闭集模态及粒度；Ch76 的 Online Retrieval 已将检索域、路由与 reader 验收分开。

### [Meta Policy Optimization](https://arxiv.org/html/2504.20157v1)

v1 §2.2–3.3 及 Figure 4/Table 1。固定粗 rubric 评分时，MRM 提议修改打分描述，RM 和策略依序使用不同版本。训练 reward 不能跨 rubric 等距比较，论文另以成对评价做 Elo；32B 与 72B 组合排序也不构成模型规模普律。理论明确假定阶段 observation partition 在旧分区内细化，而 prompt 加标准和拉宽量程无法逐次证明这个假设；作者也明确实际用原始分值与形式化设定不同。Ch31 已要求在线 rubric 独立版本与独立晋升判断；本周限定为该篇实验。

### [Softpick](https://arxiv.org/html/2504.20966v1)

v1 §3 Eq.1–2 与附录 A。负分数经指数减一后不进正分子，绝对值仍承担分母份额；稳定式保留全非正行时权重为零的路径，改变分数整体偏移可改变读取资格。§4–6 的两次 Llama-style 约 340M（不含 embedding）训练为相同 52B token、8×H100、序列长 4096 的作者对照，观测注意力质量、激活和稀疏性；负 score 虽给对应位置零权重，仍参与分母。§7.7 Table 4 的 passkey 证据没有稳定的长窗收益；Ch14 采用有界零读取与读出稀释的机制，保留训练与 mask 要求。

### [SGLang v0.4.6 发布族](https://github.com/sgl-project/sglang/releases/tag/v0.4.6)

公开版本及两次 PyPI 后发事件。base 的 P/D 改动绑定源和目标 page size、非末页填满及实际 byte span。04-29 post1 的 fake transfer 是 warmup；其 Qwen3 parser 路由同模型家族。05-01 post2 单列 PP group 和 proxy tensor 交接。对照缺页布局异构和尾部可靠性运行轨迹。见[工程来源与原件](./_sources/WEEKLY_PROJECTS.md)。

### [vLLM v0.8.5 与 post1](https://github.com/vllm-project/vllm/releases/tag/v0.8.5)

精确 tag 的 V1 connector 把计算匹配长度、分配后元数据和 worker 可读的同步分开。05-03 post1 含独立的 FA3 AOT 混合窗口回退及 finished request 不复入对象池修复，本周按同家族版本事件不重复计分。只有受影响配置和具名回归，不能推广到其他 backend。见[工程来源与原件](./_sources/WEEKLY_PROJECTS.md)。

### [TensorRT-LLM v0.20.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc1)

用预览 tag 和 PR #3504 限定 MNNVL 探测、attention DP、多 rank 与 EP 条件。计数、rank 映射、缓冲与汇回规则同一协议。未验证未知拓扑的速度或 correctness。见[工程来源与原件](./_sources/WEEKLY_PROJECTS.md)。

### [Ray 2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0)

Release UTC 04-29 21:21:07，转北京时间 04-30。#51122 的保护集合防止 autoscaler 移除可参与在途 placement group 的 idle node；模拟回归使用两份 CPU bundle，初始仅一台 worker，检查该 worker 不因 idle 被回收。该回归未运行整组工作。#52202 把 CREATED 后改派与 prepare/commit 中的本轮恢复区分。Ch63 采用的是 autoscaler 保护未来 gang 所需节点的约束，保留估算误差和暂缓回收成本。见[工程来源与原件](./_sources/WEEKLY_PROJECTS.md)。

### [NVIDIA Dynamo v0.2.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.0)

release 与 tag Planner 说明各角色指标和逐次扩缩。Decode 缩减先撤销路由资格并等待在途，公开矩阵和文字的 Kubernetes backend 表达不一致，当版 Planner 实际读取 LocalConnector，且 release 明列 TRT-LLM 示例不可运行。不能用预览阈值宣称生产 SLO。见[工程来源与原件](./_sources/WEEKLY_PROJECTS.md)。

### [NVIDIA NCCL 2.26.5](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html)

05-03 是 NVIDIA wheel 的北京时间上传日。作者 Fixed Issues 明示容器 NUMA 与驱动条件，带分配失败回退；RoCE ECE、CUDA Graph 和 MNNVL 修正分别限定条件，不由版本号判断运行时已验证。见[工程来源与原件](./_sources/WEEKLY_PROJECTS.md)。

### [Triton-distributed](https://arxiv.org/html/2504.19442v1)

v1 §2–4 的 symmetric buffer、device wait 与 consume_token 绑定具体输入就绪，特定 8～64 GPU 配置和矩阵比较支持路径可行，原 GEMM 有局部反退。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [Dynamic Spatial-Temporal Orchestration（Bullet）](https://arxiv.org/html/2504.19516v1)

v1 §3、§4 核 A100 PCIe/SGLang v0.3.0 跨配置对照，单配资源不等请求有效进展。预测误差与共用内存的竞争限制质量和 SLO 外推。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [FlashOverlap](https://arxiv.org/html/2504.19519v1)

v1 §3、§5、§6 按 AllReduce、ReduceScatter、All-to-All 分别保存需求顺序与目的映射。预先规划的 tile／swizzle 映射与运行时 readiness counter 分工，后者不是按任意完成顺序动态重排。小组低链路利用率和 SM 争用保留为反侧。Ch36 已区分可消费顺序、真正 readiness 与布局；本周保留这一库兼容实现的具名条件。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [NORA](https://arxiv.org/html/2504.19854v1)

v1 §3–4 说明 Qwen2.5-VL-3B＋FAST+，单步/五步对比也变更了训练预算。Table 1 的蓝立方体／右盘任务低于 SpatialVLA，多个物体的成功率亦低；动作成功率不证明闭环安全或 tokenizer 单因素增益。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [Semi-disaggregated P/D](https://arxiv.org/html/2504.19867v1)

v1 §4.3–4.5、§6–7 的 MPS 进程重建让读写通过 IPC 消费常驻状态。要求一致 TP/PP 规则，切换时旧新 worker 短暂争用且 HBM 不隔离；已落实到 Ch55 同一 GPU 资源分工小节，采用的是计划内重配和跨进程常驻页的生命周期分离。v1 需要相同 TP/PP 布局，MATH-500 的 DeepSeek-V3 尾 TTFT 存在反退。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [SwiftMoE](https://arxiv.org/html/2504.19925v1)

v1 §3.1–4.4、§5–6 在旧目的和新 slot 之间复用本来就需传的 updated-weight 传输。动作边界必须联合记源 expert、版本和下一步配置。GPU slot 更新与 CPU optimizer 仍各有负担，原始 16×A100/100 Gbps 测试不认证机群通用收益。Ch39 写入固定逻辑 optimizer owner、当前归约映射与下一步参数映射的消费顺序；同槽位的字节分析不能免实际规划费用。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [Mem0](https://arxiv.org/html/2504.19413v1)

v1 §2–4 的 LoCoMo 对照保留 full context 质量反侧，以及事前建库、人工提取和响应 latency 各有费用。图边关系和事实写入不取得事实权威。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [TD-EVAL](https://arxiv.org/html/2504.19982v1)

v1 §3、§4、§5、§8 的受控运行业务数据库、模拟对话、GPT-4o 评委和有限人工核对支持粒度分工，缺真实用户的同质外推。v1 §5.2 文字与 Table 4 的 Elo 和排序不齐（Table 3 与 Table 4 的参与模型数也不同），只采用逐轮诊断与整段评价的分工。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [UQLM](https://arxiv.org/html/2504.19254v1)

v1 §3–5 区分三类 scorer 与校准依赖。多个样本和评价者有新增成本，白盒观察在若干端点不可得；v1 Eq.15 的指数写成 `L_i`，与几何均值文字冲突。v2 Eq.15 改为 `1/L_i`，v2 提交时间仅给北京时间 05-01 08:00 的最早日界。v2 官方 PDF `Last-Modified` 为 05-01 01:03:25 GMT，只表明文件时间，欠文档支持其能给出公告上界。保留修正事实、独立公开日缺口和同家族关系，分数不重复计算。见[arXiv 原文与对照](./_sources/ARXIV_DELTA.md)。

### [VideoHallu 数据集发布](https://huggingface.co/datasets/IntelligenceLab/VideoHallu/tree/e41764e8681f58d95a6bcb98f70cb5be45e3c0df)

[共同作者](https://wuxiyang1996.github.io/)明确记载 05-02 release，[作者库历史](./_sources/VIDEOHALLU_DATASET_COMMITS.json)最早两条是 05-02 00:49Z 与 00:54:32Z。第二条对应冻结上传，目录有 862 个 MP4。[首版 CSV](https://huggingface.co/datasets/IntelligenceLab/VideoHallu/resolve/e41764e8681f58d95a6bcb98f70cb5be45e3c0df/data.csv) 实有 3,233 条 QA、549 个唯一视频路径，两列分类标签分别有 4 类和 13 类。全部 549 个路径可匹配冻结目录，1,629 条 QA 的 `annotator` 字段非空。文件没有实验划分或训练样本字段，所涉视频分母取 CSV 的唯一视频路径。同家族 [arXiv v1](https://arxiv.org/html/2505.01481v1) 的公开包络在 05-05～06，§3–4 另行解释如何区分无需看视频的常识问答与需按反常识画面作答的题。合成数据评测和后来论文的训练结果各按其版本归属。[首版下载与字段复核](./_sources/WEEKLY_ACCEPTANCE.md#videohallu-冻结数据回读)

### [EcoServe](https://arxiv.org/html/2504.18154v1)

§3.2–3.5、§4.1–4.4。单实例长分时段减少 phase interference，macro instance 调错开 prefill phase，迁移的是 handle 和路由所有权，已有实例仍持 KV。多实例状态必须持续上报，单实例切换不满足 TTFT。作者用 vLLM/Ray/ZeroMQ，L20 PCIe＋10Gb Ethernet 与 A800 PCIe＋25Gb RoCE；具体模型/流量和相同 SLO 才支持比较，端侧可平滑播放以累积 TPOT slack 不等任意打字节奏。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1)

§3–5、§6。§3.2 的难易成对试验招募 100 人、保留 79 个有效成对样本；§5 另有 200 人试验。实验选择及排除条件约束了舒适阅读速度的标定。段落已经生成后才知道应缓放，只有服务端暂停或减慢下一段，才可能把算力给别的请求；单纯前端控制字速不减已用 GPU。实验以 WPS 模拟计算预算，复杂度算子费用、并发 decode 尾延时和调度公平未实测。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [PCCL](https://arxiv.org/html/2504.18658v1)

§3.1–3.4、§4.1–4.3、§5.2、§6.2。按 GPU group 映射不同 NIC 并行，先后组合节点间、节点内 collective。AllGather 末尾要用局部转置恢复顺序，ReduceScatter 则相反。指定 Slingshot 上 RCCL/NCCL 节点内路径、MPI 节点间路径与各子组算法分别选择；对比的是特定 large message/Frontier 和 Perlmutter，ZeRO-3 强扩展 GPT 7B/13B 报 batch time。Perlmutter 的一项 256-GPU 比较中 NCCL 更快，保留这条反侧，不外推跨网络加速或到目标 loss。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Adaptra](https://arxiv.org/html/2504.19232v1)

§3.1–3.3、§4–5、§7.1/7.4/7.5。拥堵使 forward、backward bubbles 向后级扩散，提前调 warm-up 数还受 activation memory 和上下游数据依赖。另允许慢链路由 CPU 代理走备用数据路径，代理激活与重排作用不同。作者 128 H800/IB 实验含干扰注入，规模增大时全走 CPU 的反侧开销明显，不等可透明替换所有 GPU-direct。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Learning to Drive from a World Model](https://arxiv.org/html/2504.19077v1)

§3.1、§4.3–4.6、§5.1–5.3。策略控制横向动作并接自身 rollout；reprojective 与 learned simulation 生成反事实观测，带 plan head 的未来锚定模型给训练目标。自回归误差累积需训练时噪声增强。真机横向转向采用该 policy，纵向仍由经典 ACC；作者模拟 24 个回中、20 个变道情景及离线轨迹不能证明完整驾驶自治或物理安全。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [GVPO](https://arxiv.org/html/2504.19599v1)

§3.1–3.5、定理 3.1/3.3。固定 prompt 组上对 reward 残差的联合方差施加目标，唯一最优指总体策略且要覆盖 reference support，不授神经网络参数空间凸性、采样截断下同一解或实际训练一定收敛。1/(k−1) 的经验损失无偏依赖组内采样条件；v1 未给性能实证。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [RAG safety](https://arxiv.org/html/2504.18041v1)

§3–5及§7。在 11 个 LLM 的 RAG／非 RAG 条件下，以同一安全评价框架观察上文检索改变失效人口。安全配置和可读数据各自独立通过不保证联合路径保持通过。结论依赖语料分布、任务、守则与执行设置，不能外推所有 RAG；只采用防御性的联合验收结论。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [DREAM](https://arxiv.org/html/2504.18053v1)

§3.1–3.3、§4.1–4.2、§5.1/5.3、§7。用来源／联合风险分解监督生成，再用模型反馈的两种评分选偏好训练对。传统训练与显式推理时分解并非同处理成本。作者用 image/text 配对、危险与 benign benchmark 对应不同指标，不把拒答增多等同认出风险，也未覆盖视频、音频。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [VLM Training Data Audit](https://arxiv.org/html/2504.18349v1)

§3.1–3.4、§4.1–4.3、§5。原基准的成员和对照样本来源错位，使强分类也可能只是识别数据来源。作者在四类开放 VLM 的同源划分检验方法，下降支持混杂解释；成员真值仍依赖公开训练流水线，fine-tuning、已知真实文本及集合级观察是不同问题，near chance 不证明普遍隐私。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Fast-Slow Thinking](https://arxiv.org/html/2504.18458v1)

§3.1–3.3、§4.1–4.5。把成功率反映的模型当前难度与图像输入复杂度分开，再以二者调筛选和长度/参考约束。消融固定 reward shaping 条件并报告准确率/长度，仍有 verifier、生成预算、数据选择和题型作用；v1 关于复杂度的描述和打印的 β 调度与“反比”措辞不齐，保留控制目标，不照录完整公式配方。MathVision 的长度目标消融有准确率反退。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Susceptibilities](https://arxiv.org/html/2504.18274v1)

§3.1、§4、§6。在局部参数后验中以 observable 与数据扰动 loss 的协方差近似对微扰的响应，符号贡献既可来自语言规律也可来自标点／空白的分布。作者只测两层纯注意力模型和局部 SGLD；有限混合量、温度、定位窗口与链混合决定估计，不授大模型全局训练因果。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [TLoRA](https://arxiv.org/pdf/2504.18735v1)

§2.2、§3、Table 3。冻结输入和输出的随机投影、训练中间 r×r 与层级 scale，减少可更新参数亦限制子空间。四个 GLUE 分类任务使用 RoBERTa。Table 3 其它方法全为引用数据，正文均值与表中更高均值不一致。仅采用机制和受限对照，不照录任何总体均值、生成质量或执行性能。HTML 404，核官方 exact-v1 PDF。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [WuNeng](https://arxiv.org/html/2504.19191v1)

§3.1–3.3、§4.1–4.5、Table 1。在同层引入 standard attention 和 RWKV-7 state-driven heads，再试 cross-head 信息共享和多 token 处理。16 H800 的多阶段蒸馏、SFT 和 DPO 与头架构一起改动，Table 1 标 preliminary。7B 对照行的七项均高，1.5B 与不同基线有取舍。没有把结构与训练效应独立归因，也没有发布长上下文 scaling 或运行时间证明。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [SLM function calling](https://arxiv.org/html/2504.19277v1)

§5–6、Tables 2/3/5。同一调用任务区分 JSON 可解析、函数/参数和值的正确性，设备侧须分别实测时延与内存。端侧只测 100 条子集。Table 4 是内存、Table 5 才是时延，端上与服务端的有效路径可以不同。格式改善不能代替环境中的真实效果或授权验证。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [AndroidGen](https://arxiv.org/html/2504.19298v1)

§3.2、§4.1–4.2、§5.4–5.6。仿真手机记录实际轨迹和每个子目标完成位置，从不完整轨迹裁出真正先完成的可训练前缀；判定器以完整轨迹约束筛选。§5.5 的同一 70B 设置中 StepCritic 的选择分 25.2，环境 oracle 为 27.0，hard 子集两者为 0。StepCritic 是 GPT-4o 判定器，整体准确率也不替代真实手机验证。任务源和重叠仍需说明。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Unified guardrailing](https://arxiv.org/html/2504.19333v1)

§3、§4、§5。按策略文字训练单策略和多策略小分类器，再搜索已训练参数的合并方案。作者分别比公共数据与自有 DynaGuardrail，并保留不同合并方案和训练样本；同族合成训练、重复测试和生产输入迁移需独立验收。F1 不直接授工具授权或未知风险覆盖。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Location privacy assessment](https://arxiv.org/html/2504.19373v1)

§IV-A–B、§V。只采用部署侧的敏感性结论，原 v1 使用单个 o3 和 50 个自建配对样本，输入内容可能泄露不该对外输出的位置事实。地理区域、样本构造和外部知识均限制外推，当前更大的 benchmark 不属于 v1。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Judgment score formats](https://arxiv.org/html/2504.19445v1)

控制组、Results 和 Discussion。比较 binary 作答与连续答案经预设阈值后的离散结果，交换 Yes/No／数值标签，界定作答格式仍影响负判。控制中有 Llama 3.3 70B 的反例。结论限作者模拟标签、选定模型和离散边界，不外推真实用户或高风险判断。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [Long Context Hallucination Detection](https://arxiv.org/html/2504.19457v1)

§4–6、Limitations。将长原输入划分为 encoder 可读块，再以层次共享表示聚合；分别比较无证据与矛盾两类注入。数据由作者构造并核验，黑盒端点未进入连续分数的 ROC 对照。Table 2 标为 Latency 的量实际以 samples/s 给出。超长文本和生产尾时延需要另验。 可回查[来源与证据](./_sources/ARXIV_DELTA.md)。

### [MINDcraft / MineCollab](https://arxiv.org/html/2504.17950v1)

§3–5 的 Minecraft 任务分别配置可访问材料、动作、计划和代理间消息，建设以 blueprint 编辑距离计分，另外任务有成功率。附录 Table 4 的 14 个 full plan 与 11 个 partial plan 属不同 crafting 子集。匹配的隐藏计划干预须看 Figure 3(c,d)。更详细的交流约束会改变代理获取状态与计划的方式，在具名任务上暴露协作信道的成本。不同任务、计划可见性、模型和执行规模不能压成自然语言通信的单独因果效应。 可回查[来源与证据](./_sources/PAPER_DELTA.md)。

### [Random-Set Large Language Models](https://arxiv.org/html/2504.18085v1)

§4.1–4.4 在 token 单点之外只保有层次聚类选出的有限 focal sets，输出尺寸按实际 K 增长，再映回供采样的概率。credal interval width 是该表示下的置信范围，需以外部正确性和校准检验。§5/Fig.5 在 OBQA 上普通 entropy 不明显分离正误。4-bit LoRA 的 Llama2/Mistral/Phi-2 受限设置只对两组 QA。压力对照替换 CoQA 问题或 OBQA 选项，以有限样本观察，且没有和其它 UQ 方法比较。 可回查[来源与证据](./_sources/PAPER_DELTA.md)。

### [LLM uncertainty measurement and mitigation comparison](https://arxiv.org/html/2504.18346v1)

原创新证据位于 §V 和 Table V。TriviaQA 的 Qwen2.5-7B-Instruct 在 CoT 条件可出现 AUROC 上升而 ECE 变差，排序辨识与概率校准需要分别验。Table V 的不同模型、任务和评分协议并非统一可部署条件。文章自己说明 BLEU 对 CoT 长度敏感，另有政策边缘题剔除。不能把单次 ECE 或题目排除用于普遍阈值。 可回查[来源与证据](./_sources/PAPER_DELTA.md)。

### [BrowseComp-ZH](https://arxiv.org/html/2504.19314v1)

§3.1–3.3 的中文原生反向出题由可核验短答案出发，先按不同搜索者能否在限时内解出筛难度，再以多个 Agent 和人工检查答案可替换性。§4.2/Table 1 的模型出答经正则和 GPT-4o 评估，GUI 产品由人手抽读和对账，不能把排行榜差额隔离为浏览或模型机制；实时网页变化也会破坏唯一性。精确对照 v2 后，方法、289 题和原有对照不变，Table 1 只增 Qwen3-235B-A22B 两种模式各一行。不同模式结果缺等预算对照，不作独立重要修订收录。 可回查[来源与证据](./_sources/PAPER_DELTA.md)。

### [GPA-RAM](https://arxiv.org/html/2504.19683v1)

v1 §III–V 将示范中的初始抓取转为先验，并将视觉空间表示与动作时序状态分开。图 2 冻结预训练抓取姿态特征提取器，主体策略仍训练。完整系统去除 GPA 的对照在方块转移相同，在插入任务退步，均绑定指定 RLBench 或实机设置。后续版本和受限实验无法普遍保证真实控制成功和安全。见 [补检记录](./_sources/ARXIV_DELTA.md#分类补检的具名差额及最终停止点)。

### [Max-Affine Attention](https://arxiv.org/html/2504.19901v1)

v1 §§3–5、定理 4.1/4.2 与 §7 的论证采用固定输入长度、紧域、适当的线性处理及足够的结构容量。小视觉模型另接 FFN。图注和正文对噪声施加对象表述不一，只保留该受限加噪观察。模型训练结果和理论存在性界限分别验收。有限模型 scale 上的结果不能证明标准固定宽度单头可学习任意映射。见 [补检记录](./_sources/ARXIV_DELTA.md#分类补检的具名差额及最终停止点)。

## 5. 缺口与下一步

本窗没有可继续执行的待办。以下为已隔离的外部终态保留项，仅按各自条件重开，不用于支持结论或写入 Books。

- 日级目录缺段沿[机构来源与恢复条件](./_sources/DAILY_DELTA.md)和[四份 Daily 复用](./_sources/DAILY_REUSE.md)。逐项取得同期带日官方目录或确切原件后定点恢复。Hunyuan 全源 Stop 见 [2026-W01 §5](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，仅在收到明确解除后重开。
- [arXiv 缺段](./_sources/ARXIV_DELTA.md)已有四组主题、12 类两个日期切片与可读异常公告补检范围，缺 04-27 日级异常／延期公告及部分历史页。仅用可审官方日告或快照扩大覆盖。
- [FineQ](https://arxiv.org/abs/2504.19746v1) 有具体的 DATE 窗前同稿信号，需可审同版首正文或能认定 arXiv 实质变化的对照。保留会议与 04-29 镜像各自的日期角色，详见[独立复核](./_sources/ARXIV_ADMISSION_REVIEW.md)。
- [PARD](https://arxiv.org/abs/2504.18583v1)、[BadMoE](https://arxiv.org/abs/2504.18598v1)、[DriVerse](https://arxiv.org/abs/2504.18576v1)、[EMPG](https://arxiv.org/abs/2504.18587v1) 的特定 v1 或其新增命题日期跨窗。[ARTIST](https://arxiv.org/abs/2505.01441v1) 的作者页只标月，仍缺首日。按已记录的具体日界和角色，仅用官方首公告、带日的同版作者正文或等价存档定点恢复。[arXiv 停止点](./_sources/ARXIV_DELTA.md#分类补检的具名差额及最终停止点)和[旧稿具名对照](./_sources/DAILY_DELTA.md#旧稿具名-arxiv-与日报记录的日期核对)。
- UQLM v2 公式变化已核，若取得 [该版](https://arxiv.org/html/2504.19254v2) 的日公告或同期作者具名版本，才确立修订事件的归属。LlamaFirewall 的当期架构可采用，4 月评测只接受同时期作者 PDF 或等价原件，5 月二进制不作为 4 月的评测证据。
- 周级机构覆盖缺口见[实际停止位置](./_sources/WEEKLY_ORG.md#来源与停止位置)。不能从 Papers 精选列表、目录最早日期或辅助搜索零结果推出窗内零事件。

窗外线索记录在[旧稿日期对照](./_sources/DAILY_DELTA.md#旧稿具名-arxiv-与日报记录的日期核对)。5 月 5～7 日公开的论文和之前已出现的产品／artifact 事件分别归档。同题 ICPC 代码数据材料复核到北京时间 04-25 的匿名作者稿预览，04-29 arXiv 版不重复入选。见 [首公开原件记录](./_sources/ICPC_19444_PREPRINT_DATE.json)。

## 6. 复核

复核者：`/root/week_acceptance`

结论：通过

独立复核检查了窗口与来源停止位置、50 个候选及其证据和 Books 处置，分层抽查 15 个明确排除项，并复查纠错、重要修订和安全信号。五项带公式或表格反证的审阅更新为深入完成，VideoHallu 的首版 CSV 已恢复并核对分母。实际书稿写入六项均通过写后复核。外部保留项的证据边界与各批核验详见[独立复核回执](./_sources/WEEKLY_ACCEPTANCE.md)。

V3 结构校验、42 项窗口回归测试、Markdown 相对链接与锚点、工作树及 Git 索引的空白检查均通过。
