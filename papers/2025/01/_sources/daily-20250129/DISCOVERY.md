# 2025-01-29 Daily：发现记录

- 窗口：北京时间 `2025-01-28`；等价 UTC `[2025-01-27 16:00, 2025-01-28 16:00)`。不读旧 Weekly；AI for Science 暂缓。历史复查启动于 `2026-12-02 12:41 +0800`。
- 用户排除腾讯混元整组及 Google/OpenReview 的指定单一材料家族：不打开这些原始入口，也不从镜像或共同作者处补查。未将 Google 其余研究或其他有明确触发的作者投稿排除。

## 公告原件

[Wayback availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250128120500) 的 `closest.timestamp=20250128122607`，`available=true`、`status=200`；索引仅定位。[官方 `cs/new` 原始重放](https://web.archive.org/web/20250128122607id_/https://arxiv.org/list/cs/new) 首次 HTTP 503、同一 URL 重试 HTTP 200；原始字节数 `3942697`，SHA-256 `f3750a97ba5335926aebe7b5c433bd90a37c81b81de2b481a3aad8e8a16f956a`。普通重放超时，没有用它代替原文。原 HTML 头写 `Showing new listings for Tuesday, 28 January 2025`，`skip=0`、每页上限 `2000`，原始 New `760/760`、Cross `94/94`、Replacement `498/498`，合计 `1352` 条，从 `#item1` 到 `#item1352` 并见 `</html>`。这些是频道三段原始条数，**不是**语义初筛量、独立家族数或候选数。

按 [2025 年初官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，该 Tuesday 榜常规在美国东部周一 20:00 EST 公告，折合北京时间周二；日期依据是带日标题且包含精确条目的原始榜，不是快照抓取精确时刻、提交历史或 DataCite 推算。榜内 v1 仍需排除同核心早稿，Cross 仍需定点判定身份，Replacement 不因版本号变化就自动入选。

## 已执行的窄主题入口

在三段的条目号/标题/主类+交叉类/摘要中按 arXiv ID 归并；窗口分类 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`。初步定位同义主题：语言模型本体/Transformer/MoE，后训练/蒸馏/PEFT，模型状态和序列扩展，批处理/解耦/异构设备/加速算子，跨模态表示/生成/世界模型/VLA，以及 Agent 工具、上下文、记忆和 RAG。`agent`、`attention`、`memory`、`benchmark` 等宽词仅作定位，明确领域应用不成为全文或逐项关闭队列。仅对可能改变设计选择或含明确纠错/安全边界的题名读完整摘要；不按 CS 整榜逐项审阅。下表保存首批准入校准时点，不是最终候选列表；下文三段闭合记录包含后续日期和版本改判。

| 公告号与精确版本 | 独立校准输入：原约束 → 拟核验增量 → 受影响的判断 |
| --- | --- |
| New #13 [KVDirect](https://arxiv.org/abs/2501.14743v1) | 跨机 PD 不只受 KV 字节数制约；张量粒度的点对点传输与 decode 侧拉取若成立，会改变计算与通信、等待位置及资源可用时间。拟 `2+3+2=7`。 |
| New #54 [HeteroLLM](https://arxiv.org/abs/2501.14794v1) | 单加速器不能同时用足端侧计算/带宽；统一内存地址的同步与分 phase 切分会改变 GPU/NPU 的分工。拟 `2+2+2=6`。 |
| New #58 [HyGen](https://arxiv.org/abs/2501.14808v1) | 离线填空会干扰在线 SLO；延迟预测、干扰 profile 与防饥饿机制将离线合批变成有条件选择。拟 `2+3+2=7`。 |
| New #153 [AKVQ-VL](https://arxiv.org/abs/2501.15021v1) | 统一分配 KV 位宽可能放大跨模态质量损失；按注意力特征分配预算并缓解异常值，对比较极低比特 KV 存储设计有意义。拟 `2+2+2=6`。 |
| New #204 [SMoRA](https://arxiv.org/abs/2501.15103v1) | 按整个 LoRA 选择专家比较粗；改成在单个 LoRA 内路由 rank，并让对照预算一致，检验细粒度共享和激活量的取舍。拟 `2+2+2=6`。 |
| New #307 [ToMoE](https://arxiv.org/abs/2501.15316v1) | 永久删除参数与每 token 只激活子集不是同一目标；密集 MLP 动态转专家，检验固定激活预算下的质量，不能直接推定存储或在线时延获益。拟 `2+2+2=6`。 |
| New #1 [代码解释](https://arxiv.org/abs/2501.14731v1)；New #68 [电商购买意图](https://arxiv.org/abs/2501.14826v1) | 代表性排除：前者是 prompt、自查、工具和多 Agent 组合用于代码解释，题摘无独立控制机制或失效证据；后者是领域行为预测，非通用模型机制。 |
| New #75 [Wormhole Memory](https://arxiv.org/abs/2501.14846v1) | 读完整摘要后的代表性排除：以人为划定的对话屏障和 CoQA 做 Python 仿真，不比对真实 LLM 跨会话状态模型，缺可采用控制或一致性增量。当前官方事件页未见撤回标记。 |
| New #148 `2501.15007v1` | 代表性范围排除：蛋白序列生成属于暂缓范围，未读操作材料；不借后训练方法名纳入。 |

## 原始发布：早期定点结果

| 来源 | 原件、窗口依据及当前处置 |
| --- | --- |
| SRC-QWEN | [Qwen2.5-Max 作者发布](https://qwenlm.github.io/blog/qwen2.5-max/) HTML `datePublished=2025-01-28T23:00:04+08:00`。窗内 API/模型发布；博客给出训练规模量级、MoE 类型、SFT/RLHF 和评测，但没有具体路由、训练系统或可分离的评测增量。留作版本背景，不评分。 |
| 表外 Hugging Face：Open-R1 | [原始项目介绍](https://huggingface.co/blog/open-r1#open-r1-the-missing-pieces) 页面 `Published January 28, 2025`；列蒸馏、纯 RL、多阶段三个计划，作者同日澄清没有声称完成复现。[2/2 Update #1](https://huggingface.co/blog/open-r1/update-1) 是单独发布，不回填本窗。计划、占位仓与引用 DeepSeek 已披露的机制均不是新验证。 |
| 表外 Hugging Face：Inference Providers | [作者发布](https://huggingface.co/blog/inference-providers#how-it-works) HTML `datePublished=2025-01-28T00:00:00.518Z`；[SDK v0.28.0 release](https://github.com/huggingface/huggingface_hub/releases/tag/v0.28.0) HTML `relative-time=2025-01-28T11:26:51Z`；[PyPI 版本 JSON](https://pypi.org/pypi/huggingface-hub/0.28.0/json) wheel `upload_time_iso_8601=2025-01-28T13:58:43.626018Z`，三次均落窗。独立 PRE `2+2+2=6`，同一模型入口挂接提供方，客户端指定提供方时可 BYOK 直连或走 Hub 的认证与账单。后续自动路由不属于此次证据。 |
| SRC-DEEPSEEK：Janus-Pro | [首份 PDF 的 commit](https://github.com/deepseek-ai/Janus/commit/a42ad6dab3e4515c4cf57487498fefb399b541e8) 两个原字段 `authoredDate`、`committedDate` 均为 `2025-01-28T00:43:10.000+08:00`。固定 [PDF 原件](https://raw.githubusercontent.com/deepseek-ai/Janus/a42ad6dab3e4515c4cf57487498fefb399b541e8/janus_pro_tech_report.pdf) 恢复完整 `2845875` bytes，SHA-256 `c3db9d7bc43f6fc08485c36ee7bf9b351e1920ced2fa91a30c7bc573a47af3f4`，全 13 页；提取 §§2.2–3.3、渲染核 pp.4–5。在原 PDF 不见后来的 arXiv §3.1 提前停止补注，未倒填；[更早模型卡](https://huggingface.co/deepseek-ai/Janus-Pro-1B/blob/8da01dfc86587b12bd1d931104ee0860ef841e3f/README.md)只采用发布事实，不作为下日训练披露。 |

## 首公开、同家族与边界

档案时间字段均保持原义。论坛 `cdate/tcdate` 是提交或创建时间，不直接当首次公开；公开存档截图时刻可证明已公开的最晚界，但不补造更早的某个北京时间日。以下均是具名题摘触发；未按会议扫投稿。

| 材料 | 原件与处置 |
| --- | --- |
| KVDirect `2501.14743v1`、HyGen `2501.14808v1`、DeServe `2501.14784v1` | 都是本日 New；官方摘要页更早的提交记录不足以反驳公告。KVDirect [作者后来维护的条目](https://halfrost.me/publication/kvdirect-disaggregated-llm-inference/)标 Jan 1，却只有一句简介及同一 arXiv 链，最近更新时间 2026-06；没有更早可取的同核心正文。HyGen 在前期日报仅是日期停点而非候选；新直接公告解决，不搬日期。DeServe 的摘要 1/4 是提交口径；查精确题与首作者未见另一个早期原文。 |
| [HeteroLLM](https://www.preprints.org/manuscript/202501.0901) | `DOI:10.20944/preprints202501.0901.v1`，作者原稿 `Posted 13 January 2025`。与 New #54 `2501.14794v1` 的分 phase tensor/layer 切分、端侧统一内存同步及主要实验证据同核，未见可独立改变结论的 1/28 修订，不评分。 |
| [Data-Juicer 2.0](https://datajuicer.github.io/data-juicer/en/v1.4.4/index.html) | 作者发布史在 `2025-01-11` 指向[同题作者预览 PDF](https://dail-wlcb.oss-cn-wulanchabu.aliyuncs.com/data_juicer/DJ2.0_arXiv_preview.pdf)，不是摘要转述。已有双层 runtime、算子重排与调度、消融的核心；本日 New #23 `2501.14755v1` 不重计同一论文。 |
| [Eagle2 的早期作者卡](https://huggingface.co/nvidia/Eagle2-9B/blob/a322f176fc96125fcddc50f46054995e50e3e52d/README.md) | 仓库 [commit 历史](https://huggingface.co/api/models/nvidia/Eagle2-9B/commits/main)给原 `add report` `2025-01-20T13:28:29.000Z`，已链同题 NVIDIA 技术稿；[本日 `3f112192...` 卡](https://huggingface.co/nvidia/Eagle2-9B/blob/3f112192f66ff02baa104e45963594f1e0adbc8b/README.md)与前卡正文只变 PDF 链接到 `2501.14818`。卡片本身早于论文上榜，历史 GitHub PDF 的现行 `main` 已 404，不由早卡的链单独声称逐字相同。暂无本窗实际新增的课程或数据消融证据需重新计；若恢复该历史 commit 的原件，只比较 §2.2–2.3 和表 5–6。 |
| [CASE-Bench 早稿存档](https://web.archive.org/web/20250112164335id_/https://openreview.net/forum?id=y9tQNJ2n1y) | `20250112164335` 的官方旧页面公开同核心匿名稿，元数据有 `tcdate=1727288073717`、`tmdate=1733172059547`，无 `pdate`；只以存档确认 1/12 已有配对情境、非单句拒答盲区和人群标签证据，不据 `tcdate` 选新归属日。New #117 `2501.14940v1` 未证本日独立变化，不重新评分。 |
| [Provence 论坛原站存档](https://web.archive.org/web/20250213033311id_/https://openreview.net/forum?id=TDy5Ih78b4) | 根 `pdate=1737562729549`=`2025-01-22T16:18:49.549Z`（北京 1/23）。[前期完整稿](https://openreview.net/notes/edits/attachment?id=vt3bcAzyQb&name=pdf)已阐明删文与 reranking 共用一个 encoder 前向。New #710 `2501.16214v1` 不是这项贡献的首公开，未见需为本日重走的独立结果。 |
| [PolaFormer 论坛原站存档](https://web.archive.org/web/20250716184745id_/https://openreview.net/forum?id=kN6MFmKUSK) | 根 `pdate=1737562269442`=`2025-01-22T16:11:09.442Z`（北京 1/23），论坛同题与同作者。[ICLR 原文](https://proceedings.iclr.cc/paper_files/paper/2025/file/7d2b770c3ccd35b41c9453ef6f8765a3-Paper-Conference.pdf)和 New #177 `2501.15061v1` 共用同/反符号分支与注意力锐化；1/28 未找到改变核心效果或外推资格的新增项。 |
| [ToMoE TMLR 存档](https://web.archive.org/web/20250928184619id_/https://openreview.net/forum?id=RFHq46pjb6) | 根 `tcdate=1758480741302`（2025-09）、`pdate=1767674996220`（2026-01）；即使以创建时刻也在本窗之后，不能把正式稿的实现回溯。首次可核本日 New #307 `2501.15316v1`。 |
| [Parametric RAG](https://arxiv.org/html/2501.15915v1) | New #589。精确题与作者查 [PRAG 仓库](https://github.com/oneal2000/PRAG)、后来的 SIGIR 论文线索及作者展示，没见比原公告更早的同核心正文；不把两处不同时期的代码/论文混在一个评测结论。 |
| [Data-adaptive Safety Rules 的后续 OpenReview 记录](https://web.archive.org/web/20260308142510id_/https://openreview.net/forum?id=qu6wD91UIO) | 原始论坛 `tcdate=1738457318377`、`pdate=1741229905565`，即创建于北京时间 2/2、公开 3/6，晚于 New #385 `2501.15453v1`。1/25 RewardBench 排名不是公开同核心选择算法的证据，不据排行榜提前论文归属。 |
| [T2I detector 审计](https://arxiv.org/html/2501.15775v1) | New #528；具名作者和后续 ACM 2025-10 正式文未形成窗前同核心正文信号。最后两项补审只检查清晰题摘增量：.15453 是规则预算与监督可辨性；.15775 是七种 detector 对同一批人工三级标注图片的覆盖分母，不扩张到一般排行榜或偏见政策。 |
| [StagFormer v1](https://arxiv.org/html/2501.15665v1) | New #482 是 arXiv 日期的正证。已发现 [ICLR 同核心匿名稿](https://openreview.net/pdf/60ecfc1e9a442a4b3208ef478624fffea1214859.pdf)，并有后来的 [COLM 正式稿](https://openreview.net/pdf?id=gOKTe1KI8K)；匿名稿无可核论坛公开字段，不能把原榜自动变成全球首发。两版的关键机制都是用 `i-1` 的跨段依赖换并行。arXiv v1 §3/图 1–2、表 1–2：质量与 latency 分开，模拟用两倍左右芯片、不算跨芯片通信；§4.4 多段独立权重质量下降。所需重开材料：带明确公开字段且能把匿名稿绑定为精确版本的 forum/修订原件，或更早可证可下载的作者稿。不入日报候选，不入 Books。 |

## 三段窄主题闭合依据

定位用标题与主/交叉类正则初切（仅线索，New 218、Cross 16、Replacement 154 命中宽词），再在相邻主题近义别名补漏：模型状态与可解释 gradient dynamics、质量/部署预算的解耦、跨设备 KV、定向参数与训练监督、时序生成、可验证的工具/检索/评价条件。先判断题名是否明显只改变领域，可能改变设计的读完整题摘；通过准入才取精确正文。初切计数不能当完整逐项评审，原始编号覆盖到 1352，跨分类按材料家族计。复核应重看“题名宽词排除”、“题摘未改设计”、“旧稿/修订日期”和“只用防御结果”各层；材料在正文中保留时以对应原件为证据，不重复计一手和后续摘要。

| 分层或区段 | 具名判定样本 |
| --- | --- |
| New · 领域、组合与测试边界 | #1 代码解释、#68 电商、#75 玩具记忆仿真记录见前；#105 `2501.14917v1` 用哲学辩证阶段改写自反流程，题摘未证新控制/可靠性机制。#426 `2501.15544v1` 是电动车需求侧管理，不借生成工具名纳入。#148 蛋白生成、#443 医疗 CLIP、#614 药物设计均按 AI for Science 暂缓，不追操作性资料。 |
| Cross · 主题边界 | #766 `2501.14822v1` 的假设及验证主要在气象下尺度和区域风场校准；#779 `2501.15128v1` 是以预训练 score 配 MAP guidance 的图像恢复（超分/修复/去噪），没有本次生成/模型系统主线的训练或系统设计增量。#849 `2501.16226` 完整题摘为噪声 Gaussian-mixture 二元分类的多轮自蒸馏，说明局部 hard-label 去噪机制，但未把可区分边界联系到本次序列学习、teacher/student 设计；不按关键词扩成所有自蒸馏理论。眼病、医疗 CT/MRI/分子、西风极端预测方向均范围外。 |
| 安全/信任边界 | `2501.15269v1` 题摘留不可信视觉输入可以影响模型事实陈述的风险提醒，不提取操作性构造与复现细节。保留可改变防御设计的高层证据（如 TOPLOC 的数值容忍/有限实证），不采模型攻击工作流。Replacement #923 `2312.14197v4` 公布 KDD 录用，用作具名防护主题查漏，标题和题摘所述分离内容/指令的既有主张不重复入选；本日不采用攻击材料。 |
| Replacement · 实质变化 | #1027 Ada-KV v4 的 GQA 兼容与问句条件、#1075 SOS v3 的 judge 样本扩充、#1252 MoE scaling v2 删除一个旧推论所需证据、#1278 DeepFlow v2 混合并行架构披露均已按精确版本记录在正文，只入本日修订事件。 |
| Replacement · 非机制修订抽检 | #1255 [EchoLM v2](https://arxiv.org/html/2501.12689v2)相对 [v1](https://arxiv.org/html/2501.12689v1) 核心正文段落相同，未见新的机制或结论；#1139 [Rethinking Bradley–Terry v2](https://arxiv.org/html/2411.04991v2) 相对 [v1](https://arxiv.org/html/2411.04991v1) 核心差分只在贡献脚注及图 3 标题文字，未改正文对选择模型的判断。#985 BiMix v4 公告只标澄清；#1108 CycleQD v3、#1133 WebRL v3、#1257 Online Preference Alignment v2 录用标签不单独为新事件。未逐条重读无实质变化线索的 498 条旧稿。 |

## 官方入口停止位置

- 2025-01-27～29 官方域定点查询窄主题，原始目录相邻段只用来界定可见范围。OpenAI 看 Research 和 API Changelog 2025-01 到 `o1` 1/21、Operator/系统卡 1/23、`o3-mini` 1/31；Anthropic 看现行 Research 及 `20250129024440` raw gzip 存档（已解压读原页，唯一窗邻原始日期 `2025-01-21`），不以新站首页作为当日清单。Google DeepMind publications 第 3 页定位到 `2025-02-02`/`2025-01-22` 两侧，Google Research 主线定点查新架构；Meta `20250127055408` raw 已解压看 `Research - AI at Meta` 原页（窗前），补官方 FAIR 2/7 等相邻原件止。限指定主题、不宣称对目录外工作无遗漏。
- Qwen 历史 Blog 第 4 页到 Max/1M/VL；DeepSeek 的新模型、精确 Janus 首发正文与 R1 旧家族；Moonshot Blog 最邻条目从 `2025-02-17` 跳至 `2024-09-02`，并定点 Kimi-k1.5 原仓；Seed 官方 Research、论文入口依 `2025-01-27～29` 查 1/20 Realtime Voice、UI-TARS、当日 KVDirect，舆情报道不作发布。小米 MiMo `2505.07608v1` 作者技术报告及项目均是窗口以后的来源。停在已定点日期，不补扫周频项目。
- `SRC-ZAI`、`SRC-BAIDU-ERNIE`、`SRC-MINIMAX` 的现今登记入口、官方仓/现存相邻发布可读，但 [Z.ai](https://archive.org/wayback/available?url=www.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250128120000)、[ERNIE](https://archive.org/wayback/available?url=ernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20250128120000)、[MiniMax](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20250128120000) 的 availability 近邻分别是 `20260628180638`、`20250630092452`、`20260601015052`，不能作为本窗可检索旧档；保留实际缺口而非零。重开条件是在目标自然日附近提供可界定覆盖的原站目录、官方回执或具名技术原件，限这个日期与主题。
