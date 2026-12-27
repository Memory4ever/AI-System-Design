# 2023-07-19 Daily：来源重建与首批校准交接

报告日 2023-07-19，唯一窗口为北京时间 2023-07-18，UTC `[2023-07-17T16:00:00Z, 2023-07-18T16:00:00Z)`。当前线程为日报作者，仅持有 `07/19/README.md` 与 `daily-20230719` 的作者写入权；未动其它日期、Books、索引或 Learning State。独立复核保留给非作者。未调用 Catchup 或暂停源。

## 官方公告

CDX 分别对 `arxiv.org/list/cs/new`、`arxiv.org/list/eess/new`、`arxiv.org/list/stat/new` 查询：`from=20230717160000`、`to=20230718155959`、`filter=statuscode:200`、`fl=timestamp,original,digest`、`output=json`。每行先读回同期原页标头与上、下页范围，再按标题节点后的 `dl/dt/dd` 提取 ID、标题、分类、摘要和说明。摘要缺失的旧版要去精确版本，不用现行 vN 补历史。序列摘要为按公告顺序的裸 arXiv ID，以 LF 拼接且末尾无 LF 后的 SHA-256；不是材料证据签名。

| 原始来源 | 同期回放、实际终点 | ID 序列 SHA-256 |
| --- | --- | --- |
| [CS](https://web.archive.org/web/20230718011816id_/https://arxiv.org/list/cs/new)，复对 [01:55](https://web.archive.org/web/20230718015552id_/https://arxiv.org/list/cs/new)、[02:18](https://web.archive.org/web/20230718021803id_/https://arxiv.org/list/cs/new) | 三份均标 Tue, 18 Jul 23，New 1–539、Cross-list 540–615、Replacement 616–928；最后 `2307.07417`。三个早版本代表 [23:08](https://web.archive.org/web/20230717230834id_/https://arxiv.org/list/cs/new)、[23:14](https://web.archive.org/web/20230717231441id_/https://arxiv.org/list/cs/new)、[00:36](https://web.archive.org/web/20230718003648id_/https://arxiv.org/list/cs/new) 都仍为 Mon, 17 Jul 23，均不参与本窗。 | `c112cce9bc3d6872c5bb4f9cf8fef05a8b52893ba7ee31d9e7611c1c3cfe6940` |
| [eess](https://web.archive.org/web/20230718010413id_/https://arxiv.org/list/eess/new)，复对 [01:34](https://web.archive.org/web/20230718013427id_/https://arxiv.org/list/eess/new) | 两份均为 Tue, 18 Jul 23，57 / 45 / 45；1–147 末项 `2307.05944`。只定点补语音/多模态序列；含主榜重合 #899，其 eess 序位 #143。 | `d17d5ac09ad5219132962c906bde9cc718af4b1351ec748eec6c94a0de4f134a` |
| [stat](https://web.archive.org/web/20230718011504id_/https://arxiv.org/list/stat/new) | Tue, 18 Jul 23，28 / 30 / 62；1–120 末项 `2307.05949`。第二个标示捕获 `20230718013043` 重放为 503，不计复对；已取得整页。只定点补 `stat.ML` 优化/评估，#49 对应 CS #390。 | `1942933cbf7e3fb028ed1b31e7e62a3ef1f281924c5bede47f0cb45bcc431a85` |

CS 首轮全页按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的任意归属检索标题，在三段同时找语言/基础模型、长上下文、注意力、递归、训练循环、量化/剪枝/低秩、分布式同步、GPU/编译/融合、图谱/检索/Agent、视觉 token/生成、语音等及常见同义词。逐项查看命中中贴近主线的候选标题，读下表所列样本的完整题摘及必要原件；窄应用按标题或题摘下沉，不把 928 条变待审队列。首批交接时尚待第二轮；现已完成分类补检、带信号替换的定点比较与 eess/stat 按 ID 合并，实做范围和停止点见[后续主题与代表排除](#后续主题与代表排除)。已处理的是约定主题切片，不宣称全日、全学科召回。

## 首批校准

以下编号为 CS 三段合并后的公告序位，独核范围为本表五项及后表代表性反证，不是全日语义验收。报告 §4 有原件页锚；请独立读同期原列和精确原件，校准是否应进池、评分和哪些条件须收窄。不要把本交接当成 §6 通过。

| 公告 | 精确初读 | 请反查 |
| --- | --- | --- |
| New #86 `2307.07697v1`，Think-on-Graph，2+2+2=6 | §2.1–2.2、§3.1–3.4、Table 1。原文以多跳 CWQ 为局部条件。 | 是否超出通用“用图增强”的变体；实体/关系搜索、检索预算和原有 IO/CoT 对照能否只支持窄判断。不能套入后续版本。 |
| New #90 `2307.07705v1`，CPET，2+2+2=6 | §3.3–3.4、§4.2–4.5，Tables 3–4。 | 全底座初始化与压缩后恢复是否有分别对照；结构剪枝不等价于量化或非结构剪枝，不能通报全部无损。 |
| New #257 `2307.08072v1`，Quantized Abilities，2+1+2=5 | §3.1–3.2、Table 1、Figure 1。 | 对 4/2-bit 的任务异质性、AutoEval 裁判、单卡缺基线以及实测速度/内存是不同列；不要把“涌现”解释为已识别的机制。 |
| New #501 `2307.08621v1`，RetNet，3+2+3=8 | §2.1–2.4、§3.2–3.6；[同家族微软亚洲研究院文](https://www.microsoft.com/en-us/research/articles/retnet/) 的 `itemprop=datePublished` 为 `2023-07-18T22:35:00-07:00`，晚于本榜，不替代论文。 | 复查并行、递归、分块是真的同一 retention 定义，以及同长度、同规模时 O(1) 的自变量和吞吐条件。 |
| New #530 `2307.08691v1`，FlashAttention-2，3+2+3=8 | §3–4；[Stanford 作者文](https://crfm.stanford.edu/2023/07/17/flash2.html) 标美国 07-17，由 [作者发布帖](https://x.com/tri_dao/status/1680987577913065472) / [含三个官方文章链接的原帖抄录](https://en.rattibha.com/thread/1680987577913065472) 约束。ID 创建时间 `2023-07-17T17:07:24.470Z`，即 BJT 07-18 01:07；这是发布帖时间，不是各页首个可访问秒。同期 CS 原榜和作者发布算一个家族。 | 两个本窗事件是否可归同一材料；各对照对应内核、训练或作者另给的解码讨论，勿混用。若发现 BJT 07-18 前可见同一完整技术原件，仅重开此家族的归属。 |

| 代表性排除/保留 | 可复查判断 |
| --- | --- |
| New #6 [CephGPT-4](https://arxiv.org/abs/2307.07518v1) | 范围排除：面向牙颅测量及诊断的人机流程，标题足以作第一轮范围判断；不据此比较临床效果。 |
| New #221 [Transformer inference survey](https://arxiv.org/abs/2307.07982v1) | 贡献排除：全摘说汇集各层的剪枝、量化、模型尺寸/FLOPs 与精度结果，未提出可比的共同测量或反证。请抽查原件是否有会改变推理设计选择的受控结论。 |
| New #245 [Planting a SEED](https://arxiv.org/abs/2307.08041v1) | 既有制品核心不重复收，不是低贡献或已审：[同团队项目页](https://ailab-cvc.github.io/seed/index.html)标初版 07-16，公开核心机制并链接代码和模型；不能据此证明 arXiv PDF 在 07-16 已公开或全文等同。仅有经版本比较确认的实质新增才另行判断、记录本窗差额。此为腾讯 AI Lab/ARC 项目，不是字节跳动 Seed，也不访问暂停源。 |
| Replacement #901 [ChatGPT concise survey v2](https://arxiv.org/abs/2307.04251v2) | 官方 v2/公告的 comments 都标撤回，不做贡献评分，不把 v1 当本次替换事件证据。 |
| Replacement #899 [Decoder-only ASR v2](https://arxiv.org/abs/2307.03917v2) | 原为保留；作者以[精确 v1 PDF](https://arxiv.org/pdf/2307.03917v1#page=3) 和[精确 v2 PDF](https://arxiv.org/pdf/2307.03917v2#page=3) 逐段和对表后，升级为**受影响条件的修订项，待定点独核**。官方 v2 提交 `2023-07-14T23:37:43Z` 不是公开时间，公告注明本次替换。两版 §4.1 的 12→14 是训练数据表述变化，v2 点名 EN 和 AR；v2 §4.3 也将 CTC 预训练明确为 14 语种。Table 1 仍为同一个 12 语种、同一组系统和数值，v1/v2 E5 均为 26.0，B1/B2/D1 均为 20.7/21.4/20.3。不能拿 v2 引言的 14 语种泛称 14 个评估对，也不能证成实测扩量带来收益。文章没有据此重做方法，版本号本身不计贡献，不重复评分。 |

原定点队列已处理：[首批独立回执](./FIRST_BATCH_INDEPENDENT.md)通过上述五项准入及 #899，后续处理见下节和日报 §3–4。

## 后续主题与代表排除

CS 三段的 928 个 ID 各唯一；eess/stat 宽榜各 147/120 个 ID，合并去重为 1,002 个，eess 相对 CS 独有 29、stat 相对 CS 独有 46，二者中 1 个重复。这仍是宽榜原始事件规模。只将 `eess.AS` 语音模型接口与 `stat.ML` 相关学习/优化标题进入定点查漏。CS 第二轮将分类与别名结合：`CL/AI` 读题摘中的问答、评估、文本→约束和测量；`LG/DC` 定点图通信、模型选择、掩码与压缩；`CV/RO` 定点示例学习、视频表征、生成监督和闭环仿真；`AR/PL/OS/PF` 核缩减、attention kernel、执行及运行时的题名，分开通用硬件与实际相关系统；`IR/MA` 对稠密检索、图检索和协调学习去重；在 `Cross-list` 与 `Replacement` 重复相同主题查询，另按 comments 的撤回、修订及新实验标记回查精确版本。总体不解释为 1,002 项都做了贡献级全文审阅。

| 类型 | 原件、处置及反例 |
| --- | --- |
| 已送终核的后续 New | CS #85/#87 各为固定规则/生成约束，不同论文；#107 自监督示例；#144 合成目标的判别奖励；#147 Markov 可读跨度；#160 问卷测量；#165 多语微调；#205/#364 分别是逐步选择同步与方差/异质更新；#206 多视图；#232 多掩码权重共享；#283 一阶权重组合；#309 OOD checkpoint；#368 域内查询生成；#430 选择蒸馏时点；#439 指定预算剪枝、保榜单重叠备注；#450 图文 token；#452 视觉时间预训；#459 caption 数据；#538 生成预训判别读出；eess #28 格式化 ASR。每项精确 v1、评分与对应对照在日报 §3–4。 |
| 有实质差额的替换 | #750 v2 对 v1 新增 Loss 目标消融，读取 v2 第 7 页 Table IV 图表；#812 v2 新人工裁判样本，限 §5/App. D；#831 v3 新增重规划速率完整消融，读取 v3 第 17 页 Table 4 图表；#899 v2 训练条件口径纠正，沿用首批独核。均不重复评分。 |
| 撤回/纠错信号 | [#637 v5](https://arxiv.org/abs/2107.10998v5) 与 [#824 v2](https://arxiv.org/abs/2305.04195v2)在精确版本历史中标 withdrawn，不因合并提示或将来重投复用旧 PDF；#901 首批同理。#439 行保 arXiv 文本重叠说明，只采用其可指认的边际约束与原对照，不作首创/不当复用判决。 |
| 代表性非实质替换 | [#657](https://arxiv.org/abs/2203.16329v3) v2→v3 的叙述重排与背景补充不改变 ViT 子空间方法、主任务与可用结果；[#688](https://arxiv.org/abs/2209.00465v3) v2→v3 重排 G-PlanET 方法、重加权图和效果表，未据重排重收；[#724](https://arxiv.org/abs/2211.16198v3) v2→v3 的 ICCV 标记及说明不改变主表；[#820](https://arxiv.org/abs/2305.01879v3) v2→v3 的 LAS、原人工评估与教师/学生机制在两版均有，不将新措辞当新证据；[#841](https://arxiv.org/abs/2305.16960v2) v1→v2 主要版式、联合作者与附录文字；[#887](https://arxiv.org/abs/2307.00259v2) v1→v2 主要重排，主比较中的固定任务 gains 和“简单/人工指令”结论不变，[基准首版已处理](../../05/README.md)；[#890](https://arxiv.org/abs/2307.01097v2) v1→v2 正文唯一实差是项目 URL 说明，不重复 V1 多视角机制。以上按受影响段落与主表比较，不声称 PDF 字节相同。 |
| 主题反证抽样 | CS #14 是任务 DAG 下的传统 MARL，不扩全类；#138 流水 CNN 加速器、#400 通用 FPGA 核与 #508 many-core prefetch 不给当前项目主线的受测模型执行边界；#183 以检索神经架构作为离线资产查找，并非基础模型 RAG/运行时检索；#310 是小模型综述；#329 的事务模型管理属 vision，方法与限制章节无一致性协议的实现或比较；#390/stat #49 的有界/正则 softmax 拟合收敛不是整网梯度替代或内核执行证据；eess #56 语音 diarization 是窄任务改动，未扩成音频模型主线。越过系统安全边界的部分不纳入，不记录可运行攻防、密码分析、双用生物或暴力方法。 |
| 日期/前稿隔离 | #245 项目 07-16 已公开核心制品，不从项目日期补造 PDF 日期；官方资源只说明核心既有，若发现确版额外贡献才复看。#60 [DIGEST](https://arxiv.org/abs/2307.07652v1) 与 [ICLR 匿名前稿 §§3.3–5](https://openreview.net/references/pdf?id=pVaK12rWe)共用单流/多流、局部更新、滞后间隔与凸收敛论点，故已撤掉首次机制准入。arXiv §IV Theorem IV.1 显式新增非凸分支和 §V ResNet20 仿真相对该 ICLR 版有实际差额，但[同期工作坊 PDF](https://openreview.net/pdf?id=RgO8xtV1Qq)及[论坛](https://openreview.net/forum?id=RgO8xtV1Qq)的可核版本/公开时间未取齐，不能将前稿已存在的机制或未定日期的差额计本窗。只剩明确原件条件，§5 定点恢复。 |

## 机构边界

- [Microsoft 合作公告](https://blogs.microsoft.com/blog/2023/07/18/microsoft-and-meta-expand-their-ai-partnership-with-llama-2-on-azure-and-windows/) 的 `article:published_time`、JSON-LD `datePublished` 均为 `2023-07-18T15:45:33+00:00`，`dateModified` 为 `17:04:23+00:00`。[Meta 美国 Newsroom](https://about.fb.com/news/2023/07/llama-2/) 的同字段为 `16:00:23+00:00`，修改时间 `17:29:56+00:00`。微软的标示日期落窗；其现有正文主要为 Azure 模型目录与计划中的 Windows ONNX Runtime/DirectML 支持，未给出足以单独准入的部署机制或可比测量，也不能确认改过的段落、权重或完整报告在 16:00 前公开。[arXiv 技术文 v1](https://arxiv.org/abs/2307.09288v1) 不在本 CS 公告，页面的提交时间不是公开时间。只对 Llama 2 技术正文/权重及可能的事件实质增量保留恢复，不把一家族计三次。
- Anthropic [测量](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning) 和 [问题分解](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning) 当前页都输出 `article:published_time=2023-07-18T00:00:00.000Z`。[测量旧页 07-24 回放](https://web.archive.org/web/20230724145422id_/https://www.anthropic.com/index/measuring-faithfulness-in-chain-of-thought-reasoning) JSON-LD 却是 `datePublished=2023-07-18T00:00:00-07:00`，`dateModified=2023-07-18T09:08:02-07:00`。两代午夜字段偏移不同，编辑字段已经跨窗，均不当首次外部可见时刻。[作者合帖](https://www.alignmentforum.org/posts/BKvJNzALpxS3LafEs/measuring-and-improving-the-faithfulness-of-model-generated) `postedAt=2023-07-18T16:36:34.473Z` 仅证明可证分发已是 BJT 07-19。[作者索引](https://alignment.anthropic.com/)给两篇相同本地日期；07-15～08-01 只恢复测量旧页的同 URL 07-24 记录，问题分解旧/新入口没有同窗原始保存体，[旧 Index 07-29](https://web.archive.org/web/20230729012004id_/https://www.anthropic.com/index)仅目录壳。保留在 §5，待 16:00Z 前同版公开原件、或真实时区时间带正文；不重诉全文覆盖。
- OpenAI [RSS](https://openai.com/news/rss.xml) 按 RFC 邮件日期解析，不按页面显示时间；1,487 条的最早/最晚日期为 2015-12-11 / 2026-12-21，窗口内只见 [新闻业合作](https://openai.com/index/partnership-with-american-journalism-project-to-support-local-news)，`2023-07-18T07:00:00Z`，无本项目设计贡献。
- [Google Research 2023-07 博客索引](https://research.google/blog/2023/07/) 首屏列表逐日读到 07-06，足够跨过 07-18 与相邻日期。唯一 07-18 日期标签为 [SimPer](https://research.google/blog/simper-simple-self-supervised-learning-of-periodic-targets/)：读完整原文后与 [ICLR 2023 论文](https://research.google/pubs/simper-simple-self-supervised-learning-of-periodic-targets/) 对照，频率变换视图、软对比与相应验证是 2022 [既有论文](https://arxiv.org/abs/2210.03115) 的解读，不独立收录。不能把这个停止点写成 Google Research 论文库或 DeepMind 历史全覆盖；[官方 DeepMind RSS](https://deepmind.google/blog/rss.xml) 现有 100 条，时间下界为 `2026-03-25T16:01:39Z`。

## 机构覆盖停点

各第三方保存体只用于恢复官方页面，不将 CDX 无命中解释为官网无发布。对新旧入口做具体 URL 的 200 索引（常规 07-15～07-23、已知边界事件延至 08-01）；对 GitHub 常规 commit 查询采用 UTC `since=2023-07-17T16:00:00Z`、`until=2023-07-18T15:59:59Z`、`per_page=100`，无 `sha` 为默认分支；空数组只闭该查询，不代表分支、已删仓、论文或发布无变化。

| 范围 | 证据与停止位置 | 可接受的定点恢复材料 |
| --- | --- | --- |
| Google | [DeepMind 07-19 06:50Z 官网 Blog](https://web.archive.org/web/20230719065019id_/https://www.deepmind.com/blog)有醒目 07-17 医疗工具及 07-11 治理，与 07-20 会议合集分开；主页卡片并非完整日期列表。Google Pubs [07-15](https://web.archive.org/web/20230715205806id_/https://research.google/pubs/) 与 [07-22](https://web.archive.org/web/20230722122652id_/https://research.google/pubs/) 实际同样只有目录壳/示例论文链接及客户端分页控制，无可验证的 07-18 结果集。 | 任一机构缺失的同期已筛论文列表、目录 API 保存体，或带时间和原件的具名候选；不重查已过窗的 Research Blog。 |
| Meta / FAIR | [07-17 12:42Z](https://web.archive.org/web/20230717124253id_/https://ai.meta.com/research/)和[07-18 17:28Z](https://web.archive.org/web/20230718172812id_/https://ai.meta.com/research/)的研究首页均是导航和 featured 条目，未形成完整日期队列。Llama 2 另复用[协调方的原 PDF 收据](../daily-20230720/DISCOVERY.md)：16:06:29Z 研究页含 PDF，17:07:34Z 实取 76 页与 arXiv v1 去水印及空白的提取文字一致。微软 15:45:33Z 是发布字段，首份 200 快照 16:02:53Z，正文无论文直链；不反推权重或全文可取。 | 缺其他条目的日期索引只在新原件到达时补；Llama 2 单独停止重复搜索，仅在 16:00Z 前可公开取到同版完整作者正文时重开。 |
| Qwen / DeepSeek / Moonshot | Qwen 当前博客和早期日期已据官方 04-11、08-03 锚点夹住，Qwen 默认分支窗口空；DeepSeek 现存公开仓 15 个升序扫描至最老项 2023-10-20，DeepSeek-Coder 默认分支窗口空；Moonshot 当前博客最早页面日期标记 2024-05-29，两个 2023 年已创建仓 `.github` 和 `moonshotai.github.io` 同查询为空。同期三个当前 URL 的 CDX 均无可用记录。 | 各自早期技术索引、原机构站保存体或具名团队原帖，不由开源仓创建日补造机构历史。 |
| Z.ai / ByteDance-Seed | Z.ai 原 Research/发布说明是当前入口，定点 `ChatGLM2-6B`、`CogView`、`CogView2`、`CogVideo` 的默认分支窗口空；历史 ChatGLM 更新夹在 06-25/07-25，未见完整 Research 日级列表。Seed 读取 Research 和论文目录动态壳、升序现存 15 仓下界 2024-04-19，两类已注册目录未得 2023 同期保存。 | 含早期研究目录数据或有时区原发布时间的技术原件；与本窗腾讯 AI Lab/ARC 的 SEED 不混。 |
| ERNIE / MiniMax / MiMo | ERNIE 主站与博客缺 2023 同期 CDX，`PaddlePaddle/ERNIE` 窗口 commit 返回空；MiniMax 中英文研究入口及 Agent Tech Blog 无 2023 日期，中文 25 个 `<time>` 最早 2025-01-15，升序现存 15 仓下界 2025-01-14；MiMo 初代官方仓 2025-04-26，MiMo 注册来源不适用 2023。 | ERNIE/MiniMax 需要同期发布索引或具体首发原件；不把历史资料不足判成机构不适用。MiMo 不扩到整个小米研究。 |

`SRC-STANFORD-CRFM` 是来源合同 §按需的正式清单 ID，本次由 #530 同家族作者原页实际触发；未扫描其它 CRFM 日期或 HELM 的无关更新。
