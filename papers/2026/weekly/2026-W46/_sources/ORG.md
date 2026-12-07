# W46 周频机构来源：查询、停止依据与筛选

执行日 2026-11-22（北京时间），与公开归属日分开。首批官方入口实际请求在 13:55～13:56；官网正文及定点补件随后的 14:0x。只按 Nov08～14 日期及本项目主题切片，不翻历年论文。日期级资料保日级；有原字段时才做时区换算。

| 来源 | 实际入口与窗口边界 | 筛选与停止 |
| --- | --- | --- |
| Mistral | [News](https://mistral.ai/news/)，HTTP200，94 卡，首屏 11-05、10-29、10-21、10-20 | 首卡已早，停止未扫旧页；不因为已过期的发布时间断言全渠道无更新。 |
| Ai2 | [Papers](https://allenai.org/papers) 1～10 有 Next，显示年度和会议，不按日；[Latest research](https://allenai.org/research) 11-13→11-06 | 年度目录只作标题线索，不展开大队列。唯一该曝光段 Research blog 当窗条目 [XYBench](https://allenai.org/blog/xybench)，其旧论文和新 artifact 见下。 |
| Black Forest Labs | [Research](https://bfl.ai/research) 4 项，09-22→2025-05-29；[Blog](https://bfl.ai/blog) 10-15 卡 | 停在窗前。 |
| Physical Intelligence | [注册主页](https://www.pi.website/)，响应 `HTTP/2 429` + `x-vercel-mitigated: challenge`，`date: Sun, 22 Nov 2026 05:55:39 GMT`，网页标题 `Vercel Security Checkpoint`。 | 当场停止，不解决挑战、不改端点/访问方式。需要可合法访问的官方 Nov08～14 目录或带日期原始正文。 |
| World Labs | [Research & Insights](https://www.worldlabs.ai/blog) 11-12→11-05→09-28，次段 News 首 07-28；[发布日期由发布目录而非产品详情给出](https://www.worldlabs.ai/blog) | Nov12 是 [Atlas 发布](https://www.worldlabs.ai/atlas)，非 [Sep01 模型首次介绍](https://www.worldlabs.ai/blog/atlas)。开发控制台重定向登录停；产品页主动给出的独立[公共 API 文档](https://docs.atlas.worldlabs.ai/quickstart)可读，不登陆或运行工作流。 |
| SSI | [Updates](https://ssi.inc/updates) 全 3 条，最新 07-26 Nvidia compute 合作；[主页](https://ssi.inc/)只陈使命 | 无该日段披露的公开机制。 |
| Reflection | [Blog](https://reflection.ai/blog) 11-18、11-17、11-05，另置顶 [Mr. Beam 原文](https://reflection.ai/blog/mr-beam-partnering-with-andon-labs)日期 11-20；[News](https://reflection.ai/news)正常转 newsroom，11-20、11-09、11-06 | 11-09 是范围外的合作事务，不因机构名/AI 标签纳入，不深入其生物应用。 |
| AMI | [Updates](https://amilabs.xyz/updates) 仅 03-10 launch；[首页](https://amilabs.xyz/) | 世界模型愿景陈述非当窗实现，停止。 |
| Thinking Machines | [Connectionism](https://thinkingmachines.ai/blog/) [11-13 End-to-End 4-Bit](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/)；[Tinker Changelog](https://tinker-docs.thinkingmachines.ai/changelog/) 11-12→11-05 | [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) 原文明确 Nov5 与 Nov12 update：开权重／Tinker 可用性，不新增该页原先已报的训练数值或比较。不得把原模型首次归入周窗；具体数值机制由独立 11-13 原件承担。 |
| Prime Intellect | [Blog](https://www.primeintellect.ai/blog) 11-19、11-18→11-03；[Changelog](https://www.primeintellect.ai/changelog) 首跨 11-18→11-12、11-11 两条、11-10、11-08→11-05 | 按下列实际公开语义筛。Prime Agent 0.10.3 的正式 JSON 请求 `403 rate limit remaining=0`，未重试或变路取同一受限证据。 |
| Sakana | [Blog](https://sakana.ai/blog/) 11-17、11-11、11-02 与 [org first 30 by pushed](https://api.github.com/orgs/SakanaAI/repos?per_page=30&sort=pushed) | 11-11 顾问任命无研究；org `pushed_at` 只定位 DreamCubed、PC-ALM、treequest 三个具名在窗活动，旧于窗即停，不以 `pushed_at` 代版本公开。 |
| Recursive | [主页](https://www.recursive.com/) 正常转无 `www`，[Updates](https://recursive.com/updates)最新 10-21 共 3 条（下 09-09），独立核 [置顶 Flint](https://recursive.com/updates/introducing-recursive-flint) 正文 10-18 | 均早于窗，不把置顶或列表卡更新日作新论文。 |
| Mind Lab | [注册入口](https://macaron.im/mindlab)重定到 `mindlab.im`；[Publications](https://www.mindlab.im/publications) 首 10-16、08-15；[Updates](https://www.mindlab.im/updates)首 11-05 MoL2，后 11-02、10-29 | 已向旧停止，不重审论文。 |
| Sand.ai | [org 首页](https://github.com/SandAI-org) 可见项目；[org REST](https://api.github.com/orgs/SandAI-org/repos?per_page=100&sort=pushed) `403 rate limit remaining=0`；[MAGI-1 Releases](https://api.github.com/repos/SandAI-org/MAGI-1/releases?per_page=30)成功空数组，[MagiAttention](https://api.github.com/repos/SandAI-org/MagiAttention/releases?per_page=30)全 15 首 v1.1.8 `2026-11-07T06:55:54Z` | release 切片无当窗；org 具名项目首页非历史 ordered 楼层。仅恢复常规访问后归档 org 窗名单，未为补零翻仓或换工具绕过。 |
| EverMind | [首页](https://evermind.ai/) 研究入口与 [Blog](https://evermind.ai/blogs) 日期从 11-19 至 11-13/12/11/10/09，下一 11-06；首页所链 [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 首屏 10 个，从 1.7.1 越到 1.5.1 | 5 篇 Blog 贡献前排除；首轮漏读官网所链 EverOS release，经独立即补精确当周 v1.6.0rc1、v1.6.0、v1.7.0。仅一个 EverOS 家族；详见下，不读窗外 1.7.1。 |
| METR | [主页](https://metr.org/)、[Research](https://metr.org/research/) 11-20→08-26、[Notes](https://metr.org/notes/) 11-16→09-27、[Updates](https://metr.org/blog/) 首 11-05 | 时间序段均越窗，停止；无新比较用旧 time-horizon 站点不重开。 |

## 当窗具名判断与排除

- **XYBench**：[论文旧 v1](https://arxiv.org/html/2609.06842v1)的 8,115 问、字面/真实目标、单轮生成与二选一判断的基本证据不属于 W46。[11-13 Ai2 文](https://allenai.org/blog/xybench)复述同一基线与人口，并明确当期 release。原始[确切 launch 周代码](https://github.com/allenai/XYBench/tree/f08bc805d432866c1f55033d68df261c2d654e44)已区分生成、judge、结果汇总及参考答案的类别；[当前作者 README](https://github.com/allenai/XYBench)明确数据公开时做过附加过滤和 sanity checks，之后还在 11-15 修 `highest score` 计算，不能把这次修订倒灌进本周。[Hub](https://huggingface.co/datasets/allenai/XYBench-dataset)卡明确须接受条件才能访问文件，未接受、未绕行；无以复核精确资产逐条差额的合法快照。奖项及博客不改旧论文日期；数据资格/混用风险保留，不采用未经确证的新版效果结论。
- **Atlas**：Sep01 原文已有生成/重建和约束，Nov12 产品发布披露实际的 Viewfinder/Chisel/Relight/Splats to Mesh 与开发 API。公开 [posed cameras](https://docs.atlas.worldlabs.ai/cameras-and-posed-images)、[task operations](https://docs.atlas.worldlabs.ai/operations)、[generate/pose/edit](https://docs.atlas.worldlabs.ai/generated-world-edit-workflow)说明怎样把相机、深度、图像的共同网格与项目产物交接给后续任务。文档现版不提供历史逐字段快照；采用有限的公开接口边界，不将其中每个现有细节保证为 Nov12 即已上线，不推生成质量、真实闭环或训练模型结构。控制台登录受限不影响公开发布/文档的边界审阅。
- **Prime Intellect**：[Sandboxes lifecycle](https://docs.primeintellect.ai/sandboxes/lifecycle#gangs)实际 all-or-nothing 单节点放置（最多 12）和成员结束时整组终止，不同于把并行 jobs 同时提交；[Volumes](https://docs.primeintellect.ai/sandboxes/volumes#multiple-writers)每沙箱私有变更到显式 publish，再按完成顺序 last-writer-per-file 合并，不是共享文件系统、不能把 durable checkpoint 当 merged。Changelog 11-10/11 定该组可得性，现版文档定义行为，未实测规模、调度公平性或故障清理。Nov12 Prime Agent 概述只授已许可 transcript 读取以及 workflow Python step/指定目录；缺历史具体恢复和权限强制细节，通用脚本编排不形成新机制证据。Nov08 hosted pretrain 采用现有初始化/tokenized shards/control plane；明确 single-writer volume lock，并未发布新 optimizer、可复现速度边界。Nov11 deploy 入口是 CLI 可部署 *READY* checkpoint，不改变已有显式训练结束/暂停和卷同步才可服务的既有边界；现 docs 多出的模型/运行约束不倒推其历史。后两项不凭产品开放收为候选。
- **Sakana**：[PC-ALM Nov11 版本](https://github.com/SakanaAI/pc-alm/commit/185b1821a13dd9850939e6c835daa735d873dbed)实际仅 README/figure，非算法实质修订。treequest release 最新 0.3.3 Oct16，但 [PR26](https://github.com/SakanaAI/treequest/pull/26) BJT Nov08 合入主干，为确切修订（不是 v0.3.3 的 release）。DreamCubed [Nov14 主干合入](https://github.com/SakanaAI/DreamCubed/commit/6b4066ea1e02b6e8865675ab2a716bd3ec5c7158)吸收 camera-ready 实验代码、公开权重/数据链接和 3D extractor 工件；分支可见不等先前正式公开时点，报告只以可见默认主干合入事件为归属，不反推论文首发或整包复现。
- **EverMind**：[11-09 Memoria 对比](https://evermind.ai/blogs/evermind-vs-memoria)是厂商文档/报价并置，README 文件恢复和数据库快照不是同一验收目标，引用延迟与不同 benchmark 不构成 matched evidence；[11-10 Cursor 迁移](https://evermind.ai/blogs/migrate-claude-code-to-cursor-migrating-claude-code-memory-to-cursor)人手搬项目规则和可用偏好，无新 runtime；[11-11 版本化](https://evermind.ai/blogs/ai-memory-versioning-tracking-model-evolution)示意 Git 的 Markdown + 独立索引重建，并无新 read/commit 协议；[11-12 跨客户端](https://evermind.ai/blogs/shared-memory-across-llms-a-new-era-in-chatgpt-claude-and-gemini)为既有 shared store 与 MCP 接线；[11-13 Character AI](https://evermind.ai/blogs/how-character-ai-memory-works)转述 persona、Lorebook 与 session 分工，没有新状态机制或对照。均以全文核心作贡献前排除；不给评分。

## EverOS：官方公开版本的补核与边界

独立复核指出从 [EverMind 官网](https://evermind.ai/) 的 Open Source 跳转可直接到 EverOS 项目；因此只看五篇 Blog 不符合此源对 Agent 长期记忆的机制关注。本次增读实际 [Releases 首屏](https://github.com/EverMind-AI/EverOS/releases)（HTTP200），以页内 `datetime` 从 1.7.1 11-20 越窗，到 1.5.1 已早于窗停止；准确 rc 拼写 `v1.6.0rc1`，先前对 `v1.6.0-rc.1` 的 HTTP404 不是空 release。无仓库全史扩扫。

- [v1.6.0rc1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0rc1) `2026-11-11T06:56:26Z`，tag `d748a4b`，候选版首先公开删除与写入竞态改动；已知 profile 可能先于异步 episode index 而暂时漏，同样原始对话/已提取部分仍可读；case 正确性 gate 缺省下的有限作者反例不能称持久 case 可信。[v1.6.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0) `2026-11-11T08:08:16Z`，tag `9cd1be6`，同日正式版保该契约，不给 rc/stable 重复式评分。[精确 API 文档](https://github.com/EverMind-AI/EverOS/blob/v1.6.0/docs/api.md#post-apiv2memorydelete_by_ids) 核作用域只在请求 app/project 内查 ID、可额外核 owner，不等为端点认证；计数是实际删除的目标 episode 而非所有级联项。会话仍在处理且越过有限等待时拒绝删除而不报成功；已删 source 会使再获得 owner 锁的派生写跳过。按合并 episode ID 删除会沿已知 Reflection 派生关系处理已合并的前项、facts、cluster/index；删除一个单独 source 并不自动删除合并项。session 删除也不更新所有已经吸收的 profile、skill 或外部 trace。索引更新、旧页字节或失败历史有独立限制。
- [v1.7.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.7.0) `2026-11-13T09:11:18Z`，tag `489ac7e`，除逐记录删除另引入 root/app/project scope 的确认式 purge。[v1.7.0 API 文档](https://github.com/EverMind-AI/EverOS/blob/v1.7.0/docs/api.md#while-a-purge-runs)把 job 的 scope、状态及按 store 处理步骤分开：pre-confirm 本域待执行请求及符合入口的后台工作不继续写回；先扫，等待确认时已在飞的工作结束再扫；正常范围内新增写入被拒，读和范围外写入继续。失配和超时可部分清除且无回滚，不等持有全局快照。接口未自带认证；confirm 仅绑定这次操作的目标，不证明调用者权限。文档 `Known gaps` 明示不带 app/project 的部分后台作业、直接写 Markdown 可逃出这轮协调的覆盖，后读可能仍非零；索引旧版本、数据库页、历史和备份另计，不宣全域、全副本、安全或物理擦除保证。仅讨论防御/治理的语义，不复现误用。
- **另立证据轴，不把新 profile 当删除权限**。v1.7.0 改用 episode narrative，不依赖聚类作为抽取前提；引用须能回指输入 narrative，首次单例可进 `pending`，另见带来源的 `do_not_record` 控制 profile 再提取。它不代表删除原始对话、活动同意或全部读侧屏蔽；事件重放仍可能重抽，引语匹配只证明来源存在，不证明归人或内容为真。
- [v1.7.0 benchmark README](https://github.com/EverMind-AI/EverOS/blob/v1.7.0/benchmarks/README.md#locomo)将 99/1540 争议 gold 的**原回答**重判而非重新 retrieval/生成。agentic 94.61 是 *best of three*、step/chat-only + `prompt_only`；默认 batch + `json_schema` 是 94.35，同一作者称 0.26 pp 在其运行波动内。`gpt-4.1-mini` 提取/作答、`gpt-4o-mini` 三判，10 server ADD 口径约 4 分钟 vs 17～22 分钟；配置两处同时变动，模型/评审固定不消 best-of-three 选择偏差。不把 re-judge、ingest identity、profile 因果或产品环境 latency 混成一个结果；资源、并发细节未披露处视为 Not Disclosed。

评分只给本窗 EverOS 运行时家族一次，不把已经写入 Ch77 的旧 [v1.5.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.5.0)「已接收/原始提交/后台提取」再算新机制。受影响深入：删除对抗在飞派生写和线上清理的范围/状态，不把普通模块重构、模型配置或新 tag 当独立技术候选。书稿候选只涉及 `AGENT-MEMORY` 的可写性握手；Ch76 的索引物理清除、Ch72 的权限和参数删除，各自 owner 不改。

## DreamCubed 原件的复查位置

[确切提交](https://github.com/SakanaAI/DreamCubed/commit/6b4066ea1e02b6e8865675ab2a716bd3ec5c7158) `HTTP/2 200`，响应 `Date: Sun, 22 Nov 2026 06:01:58 GMT`，1,454,016 bytes；原 HTML `sha256=f34b28aa82905943f9c9b5b42ff4d38b11322b1895aa15071c51220d80b7897c`（不是 Git commit SHA）。HTML 原字段 `2026-11-14T11:24:03.000+09:00`、parents `84d9274`/`aebf9e5`、319 files changed。直接在 file tree 核 `README.md`、`ar_generate_eval_samples.py`、`ar_sample_timing.py`、`calc_fid.py`、`feature_extractor_best.pt`，正文 `Evaluation` 明示相同 extractor/reference data/sample counts/protocol settings 和示例不等复现。仅作为默认 main 合入的 artifact 证据，不声称读/运行全部差分或精确早期分支公开日。

## 已知 Daily 缺口定点

- Google Publications：仅请求 [年度参数入口](https://research.google/pubs/?year=2026)，实际仍给 `2026 676` facet、15 项混出版年（甚至可显示 2027 待刊等）；无 BJT 日级过滤/顺序停止依据。不逐项关闭年度目录。需取得 11-08～14 的有效日期快照/具名正文。
- Meta：仅请求 [Publications](https://ai.meta.com/research/publications/)，HTTP200，45 字节实际正文 `Sorry, this content isn't available right now`。该公开目录不构成所需历史数据，不换浏览器/私有 API 或继续扫混序档案。
- MiMo：仅恢复原 [Daily11-13 九条精确路由](../../../11/_sources/daily-20261113/NOTES.md#精确外部保留项)和 [Daily11-12 manifest](../../../11/_sources/daily-20261112/MIMO_NAV.json)中的待定入口。八个博客 URL 200，有公开 iframe `/…/index.html`，该 HTML 路由正常改写到同一文章。实际字段/页面为：

  | 题名／iframe 原件 | 原始日精度或明确范围 | W46 处置 |
  | --- | --- | --- |
  | [V2.5 ASR](https://mimo.xiaomi.com/mimo-v2-5-asr)、[V2.5 TTS](https://mimo.xiaomi.com/mimo-v2-5-tts) | `2026-04` / April 2026 | 整月已窗外，不猜日期。 |
  | [V2.5 Pro](https://mimo.xiaomi.com/mimo-v2-5-pro)、[V2.5](https://mimo.xiaomi.com/mimo-v2-5) | `2026-04-27`、`2026-04-22` | 窗外。 |
  | [V2-Flash](https://mimo.xiaomi.com/mimo-v2-flash) | `datetime=2025-12`，正文 December 16, 2025 | 仅用于判窗外，不以原字段自补日。 |
  | [V2-Omni](https://mimo.xiaomi.com/mimo-v2-omni)、[V2-Pro](https://mimo.xiaomi.com/mimo-v2-pro)、[V2-TTS](https://mimo.xiaomi.com/mimo-v2-tts) | 3 个各 `2026-03-18` | 窗外。 |
  | [`blog1` 所指 Model Description](https://mimo.xiaomi.com/htmls/mimo_v2_flash_model_description.html) | 通用旧 MiMo-V2-Flash 模型宣传，无发布日 | 核 iframe 核心仅训练/推理等定性宣传，无新机制、对照或修订信号。先排贡献、不虚构日期；外层 template/别家示例内容不作为 MiMo 正文。 |

  以上关闭 11～12 日有名字的遗留日期/内容分支（与 [11-15 的核定](../../../11/_sources/daily-20261115/RESUME_20261119.md)可比），不假设 11-13 的同期目录与当前 15/16 路由恒同；需该日可核 date-order 目录时只重开这缺额。材料科学已按范围排除；`Hunyuan` 不在本轮任何请求。
