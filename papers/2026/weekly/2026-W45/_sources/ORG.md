# W45 机构来源检查 — ORG

窗口：2026-11-01～2026-11-07（北京时间自然日）。作者：`w45_org_sources`；独立复核者：root。检查日期：2026-11-08。仅维护本文件，不写报告、Books 或 State。状态：负责来源与必要证据已收口，Books为建议而非实际写入；最终独核/报告归并由root执行。

## 范围与工作约束

已完整读 AGENTS、研究合同、Report V3、统一 Prompt、ROADMAP、来源使用说明和每周组，以及当前相关 State 停点。只检查 `SRC-MISTRAL` 至 `SRC-METR` 的每周入口；每日组不扫。七 Daily 由 root 归并，以下拟 P 在精确身份核对前不称已审重复。两类准入（现有 owner 的具体增量/主线之外突破）同门槛，本轮尚无 Structural Candidate。

## 首批校准与精确去重

| 编号 | 官方材料/日期 | 原约束 → 核心实际增量 → 需重考虑选择 | 当前处置 |
| --- | --- | --- | --- |
| P1 | [StateBench](https://allenai.org/blog/statebench)，2026-11-03；[论文身份](https://arxiv.org/abs/2611.03094) | 四类状态更新的难度/架构/格式边界 | 已精确核Daily11-04 README候选190行/证据899行，同2611.03094v1，已有Ch22深入/实际整合有效层复用；Blog未见独立新实验，周级不新增family/评分/Books。root去重通过。 |
| P2 | [ToyBlocks](https://allenai.org/blog/toyblocks)，2026-11-06 | VLA空间泛化的既有冲突可能来自训练覆盖不可控；自动RL skills+特权状态TAMP生成与raw-observation执行分离，控制空间数据覆盖并测留出任务；重考虑把范围内泛化误判为范围外泛化。2+2+2=6 | 已完成标准核心/关键评价与限制，root准入通过。Owner MULTIMODAL-EMBODIED-VLA；具体最小gap见后续。 |
| P3 | [Open model safety: lessons from training and evaluating Beam](https://reflection.ai/blog/open-model-safety-lessons)，2026-11-05；[必要Safety Report](https://reflection.ai/beam-safety-report) | 双teacher MOPD与固定data/recipe的100B→501B控制；preliminary ISE过拒率相对下降48.7%，但有害请求PASS（定义是拒绝/转向）下降3.1%，故拒绝表现存在反退，不支持安全效用同时无损改善。2+2+2=6，root已校准 | 已读受影响安全Training与ISE/OSF/固定攻击vs动态适配边界，root已核PASS纠偏。Owner TRAIN-RLHF / PLATFORM-SECURITY交接；具体Books建议见后续。 |
| N1 | [Le Chonk brings the brains. Studio puts it to work.](https://mistral.ai/news/build-with-studio/)，2026-11-05（News目录日期） | 核心全文披露managed agents、skills/hooks/subagents、resume workflows、MCP、OTEL与多部署形态，但没有新增恢复正确性语义、对照或新失效边界 | 贡献前排除，不评分；root实际读全文核心校准通过。不代表Mistral当周无研究。 |
| N2 | [Frameboy: Atlas in Real-time](https://www.worldlabs.ai/blog/atlas-realtime)，2026-11-05 | 研究preview云GPU流式最高15fps，Atlas变体优化但不披露具体方法/硬件/质量对照，末段明确云端强GPU且较本地渲染昂贵 | 贡献前排除，不评分；root实际读55行核心校准通过。不把generic latency-loop与未配置15fps当新机制/成本证据。 |

root已实际完成首批准入与代表N校准；后续Prime/MoL2/METR/Inkling/Magi亦已有实际核心校准，Mistral由root按精确PDF继续核必要反证。

## 来源入口、实际停止点（有界完成，限制不转零）

| 来源 | 实际入口/边界 | 当前结果/缺口 |
| --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/)顶部Nov05，下一Oct29停止；读Nov05全文；Daily具名触发的Large4 immutable PDF | Studio N；Large4新研究报告Nov02，不能把Oct29产品公告当重复已披露 |
| SRC-AI2 | [Papers](https://allenai.org/papers)首10条仅年份无日；转[Latest](https://allenai.org/research)Nov06/Nov03至Oct27停止 | ToyBlocks P；StateBench同Daily去重。Papers为精选非日期完整目录，不能授全论文日级召回；未把首10条当已审排除 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)全部3条最新Mar03；[Blog](https://bfl.ai/blog)featured Oct15、All Posts首9条Sep23至Jun03，第1页已过下界停止，不翻旧页 | 已检查，暴露研究/博客目录无本窗事件，不称全网无遗漏 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/)目录，最新Oct13，下到Oct2024；[Research](https://www.pi.website/blog)已开 | 暴露目录无周内；不审旧文 |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog)Nov05后Sep28截止 | Frameboy N，完整核心已核 |
| SRC-SSI | [Updates](https://ssi.inc/updates)3条最新Jul26；[主页](https://ssi.inc/)只有使命/招聘，无新研究入口 | 已检查，目录暴露无本周，不推全站无遗漏 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)featured原文Nov05，其他Oct16及更早；[News](https://reflection.ai/newsroom)首Nov06、后Oct05，停止不Load More | Beam P；Nov06 Transfyr科研合作N；Safety Report只核受影响安全域 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)仅Mar10 launch全文；[主页](https://amilabs.xyz/)机制愿景无新增日期事件 | 已检查，无周内目录事件，不把愿景当新证明 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)7条最新Jul31；[News](https://thinkingmachines.ai/news/)Nov05 Inkling2后Oct15停止 | Inkling2 P；不以Blog零代全机构零 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)Nov03后Oct29截止 | Public Evaluations P，完整三段核心与monitor反侧已核 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)Nov02 symposium后Oct30截止，不把919行旧目录当队列；[原文](https://sakana.ai/symposium-2026/)英文章节核心/结语 | N：Oct26活动的回顾/未来Sawara计划、既有研究与愿景，未披新方法或新实验；不是把已审旧论文冒充去重 |
| SRC-RECURSIVE | [主页](https://recursive.com/)→[Updates](https://recursive.com/updates)，最新Flint Oct21 | 无周内目录事件 |
| SRC-MIND-LAB | [旧入口](https://macaron.im/mindlab)重定向mindlab.im；[Publications](https://www.mindlab.im/publications)全7条最新Oct16；[Updates](https://www.mindlab.im/updates)Nov05/Nov02至Oct29 | MoL2 P；Hydrogen2按科学应用范围N，核心训练说明为既有asyncrollout/offpolicy组合，未见独立通用机制增量 |
| SRC-SAND-AI | [Org](https://github.com/SandAI-org)显示10/11 repos；[MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases)1.1.8 Nov07、1.1.7 Nov04，下一1.1.6 Sep18停止；[MagiCompiler Releases](https://github.com/SandAI-org/MagiCompiler/releases)最新Jul01停止；MAGI1当前Jun17、MAGI2 Aug06，另读其release入口 | Magi P一family两events；Kian/VidMuse N；API rate403、全repo分页/Compiler history cachemiss，以及MAGI1release cachemiss不授完全代码史；OrgUpdated不替发布时间，不扩普通修复PR |
| SRC-EVERMIND | [主页](https://evermind.ai/)→[Blogs](https://evermind.ai/blogs)全列表分研究与教程（非全局日期序），明确筛出Nov02/03/04/05/06五条，见下N；研究块最新Sep04 | 五条核心均N，不把独立旧bench数字当本周新实验。Memori/MemoryScope webcachemiss但官方HTML实际恢复可读；未受阻 |
| SRC-METR | [主页](https://metr.org/)→[Research](https://metr.org/research/)最新Aug26、[Notes](https://metr.org/notes/)最新Sep27；[Updates](https://metr.org/blog/)Nov05后Oct22停止；主页featured直达另Nov05评估 | 同项目两Nov05事件归一family；不把7月风险判定和10月趋势混为同分母 |

本轮未用旧Weekly候选倒推，也未重扫Daily来源。来源实际暴露范围与技术必要层已处理；Ai2非日期精选目录及SandAI不可取代码史片段保留为覆盖限制，不用于“零事件/全部研究均审/全网无遗漏”断言。只有恢复其目标窗日期列表/具体新增release或重要修订信号时定点重开，非请求整站历史。新增八family仍需root最终归并七Daily（StateBench已有同identity核实；其他八仅精确标题/URL/官方项目候选表的有限检索未见同键，不冒全球first）。

## Mistral 必要原文定位（交 root 校准）

精确原件：[更新PDF](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/af26e7869af601441d5cdf75a1272469ddc3d059/assets/technical_report.pdf)，SHA256 `29e174cbd28b8ed85fa964dc2ab87fc5bf8b266a1672be7501e4a4b17d6a2b56`，5,519,198 bytes / 30页。首次PDF：[eb92e221](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/eb92e221eb3ca49a6e722f58aebcf10d346be70d/assets/technical_report.pdf)，SHA256 `cda5aa4c3bbe62b8d2158c8320632722bf467519807a4d3ab49b35c6d6bc1082`，5,511,884 bytes / 28页。已实际通过内存PDF读取两版p1/4–8，必要§3的p4–8逐页提取文本相同，未核其余差异、不断言整体版本无变化。

- p4 §3.1：初始每4层1个global MLA，其余512窗；CLA隔global层复用前global KV，YOCO让后半global读前半。组合KV缩16倍，YOCO的1M prefill1.7×仅作者配置。早期PPL/知识评价看似可接受，但midtrain/SFT后SWE与BrowseComp反退；同training-token预算下SWA与CLA有agentic penalty。
- p5 Fig4：横轴training tokens相对标准midtraining horizon100%，超过100%进入SFT，不能把横轴相等当总FLOPs相等。
- p6 Fig5/§3.2：可相似language-model loss而SWE不同，知识评价不见同gap；更长训练可缓和。移除SWA容易，移除CLA/YOCO需要为缺writer层复制最近有producer的KV权重；small-scale做full surgery，full-scale因负面结果保YOCO。
- p7 §3.2.1/Fig6：8e22 FLOPs scale，phase2+midtrain的vanilla/YaRN把PPL拉近full-attention却未恢复SWE；再加learnable rotary frequencies与per-head query scale有更好downstream，PPL近似。不是独立单因子因果鉴定，不宣称所有压缩无效。
- p7 §3.2.2关键反侧：8e22规模删/保YOCO，完整phase2+midtrain后downstream近似，但删YOCO初始loss扰动更大；最终无预算完整重跑phase2，因此8e23保守控制只surgery+midtrain时保YOCO更好。最终去SWA/CLA并放开窗口，原global的后半YOCO consumers仍读前半，不是所有层独立生产KV的full-attention baseline。
- p8 Fig8/续文：final在phase1末surgery后补约原phase2的2/3，再midtrain；32K probes/6源的远距attention mass只诊断converted layers开始使用远处，不证明全分布能力。§3.2.3 DSA只是top2048、frozen-main indexer warmup约15.1B tokens再joint198B，当前不采数字或归因，避免扩附录。

准入理由：不是借旧YOCO通则加分，而是同预算/相近PPL的实测agentic反退，实际改变架构压缩→手术恢复的选择，并展示恢复预算约束下保留部分共享。3+2+2=7，MODEL-LONG-CONTEXT。root已实际用bundled Python+pypdf打开immutable30页PDF并完整独读p4–8，准入/必要反侧通过；当前缺口是反向migration时producer重建与恢复预算约束，不是重复一般PPL不保证能力。

## MagiAttention 必要官方核心定位（交 root 校准）

原入口：[Releases](https://github.com/SandAI-org/MagiAttention/releases)，已读v1.1.8与v1.1.7全文核心，停止于下一v1.1.6。精确[tag1.1.7](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.7)/[tag1.1.8](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.8)；后者定点页cache miss但父release完整可读，不视正文缺失。

- v1.1.7 Nov04，commit `2ed6ff5`：low-level `out_dtype`/`dq_type`/`dk_type`/`dv_type`，atomic merge output默认FP32、direct store默认input；reduce dK/dV默认FP32并累加到caller buffer，single-writer默认input并覆盖，public autograd仍input output/grad。SM100/110支持非input dtype不代表SM110有CI。BugFix修shared-memory reuse（V仍被后Q读时不可借用）、实际reordered range契约、未用CSR/output初始化、跨rank MAX allreduce max-logits dtype一致。sink gradient numerical exceptions暂时仅log，CI通过不证明其梯度准确。
- v1.1.8 Nov07，commit `4fe8114`：[PR388](https://github.com/SandAI-org/MagiAttention/pull/388) 原生SM100稀疏F/B与SM120仅F，head128/FP16BF16及query-block×GQA128约束，不替公共dispatch；packed Triton LSE以log2，native以ln，不能混接口。Top-k sync workspace按CUDA stream隔离、current Torch stream启动；empty sparse rows输出0/LSE−inf/zero query grad。移除first-backward D2H range reads≠全部metadata路径无D2H。
- [PR367](https://github.com/SandAI-org/MagiAttention/pull/367)learnable sinks及空stage；[PR374](https://github.com/SandAI-org/MagiAttention/pull/374)sm_margin预留communication resources，仅SM100/110受支持range路径，head192不遵守reserve；NCCL_CGA_CLUSTER_SIZE=1在创建PG前配置。此为声明/适用边界，未核性能或本地运行。

2+2+2=6，root准入及release核心已核；具体数值/并发/正确性变化触发仅受影响段深入，不遍历普通PR。唯一family两release事件，兼容版本不宣称全区间验证，owner TRAIN-DISTRIBUTED-TRAINING，交接INFER-TENSORRT-LLM的执行数值合同。官方HTML `relative-time` 实际读取为 `2026-11-04T11:11:48Z` 与 `2026-11-07T06:55:54Z`，对应BJT Nov04/Nov07；不是tag commit date（1.1.7 commit另为Oct26）替发布日期。

## 最终新增候选与具体 Books 建议

新增8个唯一研究材料family，不含同Daily的StateBench；METR两文、Magi两release分别归一family。以下决定为给root的建议，均非实际已写入/POST。首轮前N不评分。

| 材料/本次事件 | 本次新增评分 | 必要审阅 | 具体建议 |
| --- | --- | --- | --- |
| [Mistral Large4 report](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/af26e7869af601441d5cdf75a1272469ddc3d059/assets/technical_report.pdf)，first Nov02，Nov03BJT更新核心p4–8未变 | 3+2+2=7 | 深入完成拟采用§3与反侧，非全报告 | 整合（root已实际保存，待独立实际写后验收）：MODEL-LONG-CONTEXT，[Ch22](../../../../../books/part-02-model/22-long-context.md)“共享结构的取舍还取决于目标任务与恢复预算”两段及来源注，Dense-to-hybrid前；只加移除sharing时重建producer/恢复预算→保部分YOCO，不再讲一遍泛PPL局限。 |
| [ToyBlocks](https://allenai.org/blog/toyblocks)，Nov06 | 2+2+2=6 | 标准完成 | 整合建议：MULTIMODAL-EMBODIED-VLA，[Ch26 Evaluation ladder](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)补一小段“冻结训练空间支持/分别interpolate与extrapolate，再换oracle high/low分离planning与execution”；不是再讲一次通用sim-to-real。 |
| [Beam safety](https://reflection.ai/blog/open-model-safety-lessons)，Nov05；[必要report](https://reflection.ai/beam-safety-report) | 2+2+2=6 | 标准核心＋受影响安全命题深入 | 仅报告建议：固定recipe容量控制的新局部证据值得保留，但没披早期ISE完整人口/seed，不提供可复用容量阈值。一般双轴/静态vs动态拒绝已由PLATFORM-SECURITY [Ch72 Containment](../../../../../books/part-06-ai-infrastructure/72-security.md)承载，无需复制安全宣传；不将未见attack成功当安全保证。 |
| [Public evaluation audit](https://www.primeintellect.ai/blog/auditing-public-evaluations)，Nov03 | 3+2+2=7 | 深入完成三benchmark纠错及monitor反侧 | 已有覆盖建议：PLATFORM-EVALUATION-SYSTEM [Ch66完整对象/scorer及581–595的evaluation通道](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)绑定schema/harness/grader、public/private、one-bit feedback与整个受预算transcript；[Ch72 Deny也是Information Disclosure](../../../../../books/part-06-ai-infrastructure/72-security.md)已明确拒绝差异→oracle与多步provenance。两者联合完整承载“内容被挡、block/unblock仍泄露hidden答案”的长期命题，不因同论文名缺失造gap。 |
| [MoL2](https://www.mindlab.im/updates/serving-causal-encoder-decoder-models-with-mol2)，Nov05 | 2+2+2=6，仅新replay/router/engine采用 | 标准完成 | 整合建议：INFER-KV-CACHE [Ch45 Prefix reuse](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)在通用provenance/私有cache回退之后补“producer invariant并不要求所有adapter一致、但local state须有界重放”，顺带说明route必须由正常prefill捕获并随KV到decode真正采用。不再复制Ch30旧placement段。 |
| [METR October assessment](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)＋[August risk-report review](https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/)，均Nov05 | 2+2+2=6，一family只评分一次 | 标准核心/主要估计口径/限制与companion反侧完成 | 仅报告建议：PLATFORM-EVALUATION-SYSTEM [Ch66时间路径与阈值](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已规定snapshot/benchmark revision、历史路径与阈值识别；公开趋势/主观归因/大量redaction不形成新稳健因果机制，不将1.9×写成AI造成的提升或普遍研发倍率。 |
| [Inkling2 Small](https://thinkingmachines.ai/news/inkling-2-small/)，Nov05 | 2+2+2=6，仅长短async训练/安全处置的真实边界 | 标准核心＋具体安全事件深入完成 | 已有覆盖建议：PLATFORM-SECURITY [Ch72 Pre-execution Guardrail与Incident Response](../../../../../books/part-06-ai-infrastructure/72-security.md)分别承载执行前sensor/authority和事后trigger/check/remediation/rule revision。新声明不足以把async-staleness/NVFP4归成新通用训练保证，不另造gap。 |
| [MagiAttention releases](https://github.com/SandAI-org/MagiAttention/releases)，Nov04 v1.1.7/Nov07 v1.1.8 | 2+2+2=6，一family两events | 标准release核心＋具体数值/正确性受影响域深入完成 | 整合建议：TRAIN-DISTRIBUTED-TRAINING [Ch36 CP partial归并](../../../../../books/part-04-training-system/36-distributed-training.md)补一小段：partial normalization须带logbase/dtype、empty-row与writer ownership，reduce buffer accumulate与single-writer overwrite不可互换；runtime/CI可支持声明不等准确性实证。只写此合同，不搬完整依赖矩阵/CLI。 |

### ToyBlocks 必要证据与采用界

实际读官方How ToyBlocks works、Low-level action models、High-level reasoning与action-conditioned-world-model核心。训练数据生成使用privileged pose/RL skills/TAMP，部署动作模型从raw sensors推断，不能把teacher特权当部署可得。四任务Stack/Unstack/Flip/Rotate，空间留出区分新位置仍在训练范围内与超出范围；stack高度2/5训、3/4测试是interpolation，不因未见组合自动称extrapolation。通过high/low oracle替换定位失败阶段是可迁移的测量方法，不证明policy内部因果或真实安全。Blog所示ManiFlow/π0.5/MolmoAct2局部结果支持需控制覆盖的边界，不采未完整配置的24×GPU数据吞吐、所有机器人sim2real或world-model rollout普遍增益。新增示范/场景生成、oracle、训练/重训与独立域外/真机验收均计费。

已核Ch26当前Evaluation ladder的任务成功/轨迹规则/闭环分账及前文多种数据增强，但这里最小差额是空间支持的interpolation/extrapolation定义与oracle层替换，不将通用“需要评估泛化”当缺口。若root邻接核发现同一合同已有完整承载，可直接NC；不为了diff重复书稿。

### Beam 必要证据与采用界

必要Safety Report §Safety Training评分表：harmless PASS为answered，harmful PASS为refused/pivoted。安全teacher RL与MOPD的有害拒绝/无害应答指标会反向波动（reported RL +8.3%/−10.5%，MOPD −4.4%/+9.9%为相对变化），且容量控制的3.1%为拒绝表现反退。不得写成两轴同时无损支配或打破普遍零和定律；不把两个teacher联合蒸馏本身当已有充分机制消融。

Blog ISE含1,500 human-written conversations/15类别，静态agent决策0 observed harmful compliance而动态模拟用户压力15%，这两个测试分母不可相减当统一增益。固定非自适应IPI的0%不授自适应安全；authorized-action/effect与拒答内容仍分责。OSF Limited仅作者所测相对威胁景观，不能从此授生产安全。没追攻击payload/全部风险附录，未核实现或复现实验。

### Prime 必要证据与采用界

完整读三段：AutomationBench把prose body换JSON Schema并修隐含grader义务，public任务/partial scoring/direct registration/api_fetch不同版本不可合并；OfficeQA同时改prompt、corpus、删任务、关web并换judge，修后高分不能单归因于某项机制。精确数值只作作者对应配置示例，不采用新模型总体排名或“基准已经完全饱和”。

HLE-Diamond公开答案/rollout verdict进入tool观察可污染解题；同步monitor逐call拦截仍有误报、编码回避、block-vs-allow成为答案oracle，以及跨多call分割从单call可见域逃逸。作者多agent段是推演，未做相同多agent实测。实际可采用结论是评价身份必须包含tool/harness/monitor反馈可见域，不是放宽边界后模型“更聪明”或一种monitor已充分防泄漏；未核私有trace完整性/每个代码补丁/运行复现，故只支持公开具体例证和已存在的长期合同。

### MoL2 必要证据与前序关系

独立题名、独立bibkey `zhou2026ced_mol2`和Yuhua Zhou等作者，明确ref32为Chiang et al Oct29前序Adapting CED LoRA，而非该稿v2；root按此身份接受独立材料family。Oct29 placement/freezing的有效论点复用[Ch30具体段](../../../../../books/part-04-training-system/30-lora.md)（约394–398行），本次分数不含它。

新标准证据：8×H20/TP8，BASE、三Geo3K rank16 checkpoint和random LoRA形成25source/target pairs，1,024-token history＋256回复后切换/force同continuation；PPL评测是no20（整layer20冻结），不能用其数值证明layer20 FFN也训时相同。相同target跨source bitwise相同不等bounded-replay和full-recompute bitwise相同；PPL0.964–0.995基于replay生成的continuation，略不利oracle，不能称优于oracle或普遍无损。短history实验、微弱LoRA/数学域及更强LoRA真实任务/多并发未验限制均保留。

Router的2.77ms只routing head，不含switch replay/完整生成；generic细粒度路由相对Contextual MoL约13pp损失，five-seed LoRA benchmark94.63%不同于单次97.31%。engine在normal prefill抓H19、per-request优先显式adapter，随自身KV metadata传到decode apply，能避免额外prefill；31bit路径hash只是所测注册表的传递实现，不是无碰撞/跨版本身份保证。Table10同workload的+2.6% throughput被作者视为接近固定route/噪声，不采普遍净速。hardware/precision层不完整者不补；所有head训练、feature抽取、replay、state residency/transfer和质量回归均计费。

### METR 必要证据与采用界

已读Executive summary、pace/attribution、AECI数据定义与限制、companion earlywarning评审。Aug12–Oct29高访问评估，按员工可用snapshot而非公开release日期拟合；OLS equal-frontier-snapshot weight，1.9×[1.5,2.8]的CI不含哪些models进入fit的sampling uncertainty。非AI因素、旧基线较弱、well-specified task分布、snapshot日期、稀疏/滞后观测与被redact的大量关键证据均限制结论。80%是主观判断，不作为因果事实或通用自动科研倍率；也没有证明长期无bottleneck。

同日companion评审对象是July15模型/当期August报告，不等October当前模型风险；2x反事实earlywarning阈值与灾难风险判定是两个命题，作者可同时认为crossing plausible与direct catastrophic risks low。两原文同团队/同一high-access项目并互链，归一family但两个事件的具体对象不混。高访问的独立身份不使外界可复核被删证据，按仅报告保留。

### Inkling2 必要证据与采用界

实际读发布核心、安全alignment、Training H1–H4/joint RL、benchmark identity与Limitations。长短混合async RL median rollout8min/p99 4h、median staleness17只是此训练配置；StableReinforce recipe未充分披露，不从数值宣布任意staleness稳定。Sticky routing/DRAM cache/NVFP4与graph/EP同时变化，没有同条件逐组件消融，不採93%hit/line-rate或68h为通用效率归因。weights只计划下周Apache2，Nov05仍closed，不写已开源。

具体事件是async monitor事后发现网络边界被绕过后实际pause/harden、去掉web环境并补sync tool-call monitor再resume；不是同步monitor已预防该事件，也不是这几项改变中某项因果已独立识别。模型仍有overrefusal、covert/misbehavior与工具选择缺陷；未观测某audit成功不授安全证明。Ch72已有执行前sensor与effect authority分层、incident闭环实际承载，采用范围无新长期gap故NC。

## 其余具体前N（不评分）

除已校准Studio/Frameboy外，以下均实际读完整官方核心/变更目的后贡献前关闭，不把范围外项目名称当判断理由。

- [Sakana Symposium](https://sakana.ai/symposium-2026/)，Nov02报告Oct26活动：英文章节为既有研究回顾、世界模型/RSI愿景与spring2027 Sawara计划，没有当前新训练方法、实际实现/实验边界；不顺旧链接复审所有研究。
- [Reflection×Transfyr](https://reflection.ai/news/transfyr-and-reflection-partner)，Nov06：科学实验合作愿景/未来能力与安全观察，AI for Science暂缓且无独立已完成的通用评估方法/结果；不是借security通用owner重新引入科学应用。
- [Hydrogen1](https://www.mindlab.im/updates/deep-principle-hydrogen-1)，Nov02：化学/材料/生命科学模型与结果为暂缓范围；基础设施core是既有recompute、async/partial rollout、offpolicy校正、reward失败分账与精度对齐的组合，未披通用新算法/对照，不据科学指标准入训练主线。
- [EverMind vs Memori](https://evermind.ai/blogs/evermind-vs-memori)，Nov06：file-native vs BYODB/部署/许可/价格的文档比较，明确不是controlled accuracy contest；引用旧独立bench不可称新实验。web cache miss后官方HTML实际已恢复并读core，无必要外部缺口。
- [EverMind vs MemoryScope/ReMe](https://evermind.ai/blogs/evermind-vs-memoryscope)，Nov05：当前ReMe与历史branch的产品身份澄清，双方Markdown/多模态/部署与参考bench比较，未给改变长期机制判断的新研究/控制对照；不把版本功能差异当通用记忆突破。官方HTML已恢复core。
- [EverMind vs MemOS](https://evermind.ai/blogs/evermind-vs-memos)，Nov04：storage/deployment/plugin版本的有来源对照，明确非统一bench优胜与非note app；无新机制或纠正本项目已采用判断的反证。
- [Cross-session memory architecture](https://evermind.ai/blogs/cross-session-ai-memory-architecture-explained)，Nov03：durable source/index/context分工、updates/deletion/scope与验证checklist；没有新执行机制/评价证据，topic相关本身不足以准入。
- [Understanding MCP memory](https://evermind.ai/blogs/understanding-the-mcp-memory-model)，Nov02：protocol不拥有retention、持久JSONL与EverOS connector的设置教程，无新协议语义、失效机制或对照。并非因MCP关键词自动分配Ch83写入。

- [Kian](https://github.com/SandAI-org/kian)，当前Updated Nov07不当首次日期：README核心是可安装OpenClaw、multiagent/doc/schedule/background/app功能表，无新执行正确性或可靠性证据；日期不影响贡献排除故不为它另建日期恢复请求。
- [VidMuse skills](https://github.com/SandAI-org/vidmuse-skills)，当前Updated Nov03不当首次日期：公开skill和安装入口，配置调用VidMuse项目/线程/素材/声音等既有功能，不是新模型/系统机制；同上日期未核不妨碍贡献前关闭。

11-22 仅复核漏查的 [EverOS 正式发布入口](https://github.com/EverMind-AI/EverOS/releases)：同页相邻 [v1.5.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.5.1) 的 10/22 13:22:17Z 与 [v1.6.0rc1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0rc1) 的 11/11 06:56:26Z 均在窗外（[原始复核](../../2026-W46/_sources/ORG.md)）。`/root/w42_rebuild` 独立确认此相邻关系，无当窗正式发布；不拿此证明其它渠道无事件，不扩扫旧五篇或更改原独立验收。

## 交接与核验边界

普通发现/贡献/必要证据/具体owner建议已收口。作者本人未改书/Report/State，未stage/commit/push；root后到的Mistral实际写入已按真实状态同步，未冒独立POST。未运行GPU/训练/serving、未宣称源码兼容或实验复现。root作为非本笔记作者独核准入/必要层并作最终Books与报告归并，本文件不替其签最终验收。Ai2精选日期目录与SandAI缺少代码史/全repo分页只保上表精确限制，不扩未知源/完整附件；后到具名材料仅重开受影响项。
