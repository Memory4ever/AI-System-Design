# 2025-04-29 独立版本差分复核

复核者：主线程 Codex，非该日报和作者证据的写入者。用 [实际 Monday 官榜](https://web.archive.org/web/20250428050542id_/https://arxiv.org/list/cs/new)锁住 Replacement 栏的具名版本，窗为北京 2025-04-28；只对 [作者十一组](REVISIONS.md)的采用命题核精确对照，不重新审历版或改变已有候选日期。下列是独立决定与待修点，不代表整日通过。

| 榜位 | 精确回读与处置 |
| --- | --- |
| #431 NEST | 读 [v2](https://arxiv.org/html/2405.19325v2#S3.SS4) 与 [v3](https://arxiv.org/html/2405.19325v3#S3.SS4) 混合分布及放宽接受，实际比较 v2 后附录 Table 4 / v3 App.C Table 3 的四行，仍是 7B 校验集 Wikitext/NQ/Biography；§4.5 同 Biography/Llama-2-Chat-70B 单请求及 1.8× 口径。v3 增 checklist，确切代码公开是不同事件，不能直接从这里重计方法或实测。维持不列。 |
| #529 HALO | PDFKit 实际读取 [v1 PDF](https://arxiv.org/pdf/2502.19662v1)八页与 [v2 PDF](https://arxiv.org/pdf/2502.19662v2#page=5)九页。原稿已有 tile 的频率／时序协同；新版 p3、p5 与 p7 新明确同频 tile 成组及切频摊销。保依赖容许对应执行次序和时钟银行成本，并不证明有自由拓扑顺序或实卡切换可忽略；重要修订，仅报告。 |
| #599 COBRA、#597 TeLLMe | 对 [COBRA v1](https://arxiv.org/html/2504.16269v1)/[v2](https://arxiv.org/html/2504.16269v2) 与 [TeLLMe v1](https://arxiv.org/html/2504.16266v1)/[v2](https://arxiv.org/html/2504.16266v2) 分别解析 paragraph、caption、table。就采用范围，归一节点分别 147→146、88→87，差集各一件作者单位／联络块。RBMM、ternary LUT 路径及各自评测表不变，两者不列。 |
| #603 Skywork R1V2 | [v1 §3.3](https://arxiv.org/html/2504.16656v1#S3.SS3)低于 10% 与 [v2 §3.3](https://arxiv.org/html/2504.16656v2#S3.SS3)改动不同于两版同样的 Table 2；[新 Table 3](https://arxiv.org/html/2504.16656v2#S4.T3)有新增 SFT 12.1% 幻觉、AIME 混合 79.2→78.9；MPO 79.0 未变，混合在 OlympiadBench 优而 AIME/幻觉并非一致占优。重要修订仅报告，不外推为 SFT 应普遍删除。 |
| #615 DeepDistill | [v1](https://arxiv.org/html/2504.17565v1#S2.SS4)/[v2](https://arxiv.org/html/2504.17565v2#S2.SS4)同为 105 节点，实差为 Math-Verify 链接与 Eq.(5) 镜像处旧脚注删除。二段核验和四次蒸馏 pass 指标的分母不变，不能把脚注差说成新训练人口；不列。 |
| #434 Neural Collapse | [v2 Fig.2 与 §6](https://arxiv.org/html/2406.02105v2#S5.F2) 前者只有四个核对照，后者已有有限实验。实际 [v3 §5.4 Figs.2–3](https://arxiv.org/html/2406.02105v3#S5.SS4)把 `d_1=500` 的实训 2L-FCN 放进两图，不是 §5.3，也不移植 §5 ReLU 条件；重要经验对照，仅报告。 |
| #502 ConCCL | [v1 §VII-B2](https://arxiv.org/html/2412.14335v1#S7.SS2.SSS2)提示未可见的私有 L2 dirty 数据或需 flush；[v2 §VII-B2](https://arxiv.org/html/2412.14335v2#S7.SS2.SSS2)具体以 MI300X GPU kernel completion 的写回边界说明所测 CU→sDMA 不额外做这一动作。§VII-B 的小传输 CPU launch/sync 限制不变成跨节点结论；仍需 producer completion、共享可见域和端到端验证。重要修订仅报告。 |
| #538 FAIL-Detect | [v1 §V/VI-A/B](https://arxiv.org/html/2503.08558v1#S6.SS1)叫 `accuracy`，公式已是 `(TPR+TNR)/2`；[v2 §V/VI-A/B](https://arxiv.org/html/2503.08558v2#S6.SS1)才明确名为 balanced accuracy，并改仿真平均最佳约 75%→76%（真机仍约 74%）及部分 baseline 最佳计数。不能说结果全同或旧算普通 accuracy，不能判明重跑还是更正。建议列重要评价修订（不重评分），仅报告，保仅以已有成功轨迹校准与具体场景适用性；不争夺 Books。 |
| #549 GranQ | [v1 主机制](https://arxiv.org/html/2503.18339v1)原有分层／通道粒度和向量化；[v2 App.C、App.D.1/Fig.6](https://arxiv.org/html/2503.18339v2#A4.SS1)真正新增算法描述、3-bit AdaDFQ/CIFAR-100 上的 ResNet-20 层级相对误差（例如第 18 层），并不是 App.B 的算法或自回归 kernel 实测。重要反证，仅报告。 |
| #631 Adaptive UQ | [v1 App.B.1 Algorithm 3](https://arxiv.org/html/2408.08990v1#A2.SS1)已经给逐测试点重拟合、当前叶范围内的代用 score、原校准叶次序与不改变节点判别的解释，[v2 App.B](https://arxiv.org/html/2408.08990v2#A2.SS1)不能作为新算法申报。实质差额在 [v2 Table 1/2](https://arxiv.org/html/2408.08990v2#S4.T1)改验证协议并分别列树／森林；例如 Data 1 同表全局与树 4.29/0.92 vs 3.50/0.86（宽度／覆盖），跨版本不比较表面变化。逐点 refit 成本及条件覆盖不能嫁接到固定树或解释为每样本保证。仅报告这次评价修订。 |

最终通过前应回查以上修点在实际 §3/4 与作者记录的一致性，尤其不要把旧版已有的 Algorithm 3 标新，或把 #538 测量澄清当新 detector。

## 独立来源与排除抽检

- **日报实际查询和排除样本。** 独立解析缓存的 Monday CS 榜及 New #84、#153、#204、Cross #396、Replacement #538 榜位。#84、#396 只核主题：暂缓领域的具名工作，并不按「文章提到 agent/表示学习」进入一般系统。#153 实读原榜完整题摘，只对固定模型权重试验如何回归发音部位，不引出通用模型或运行时采用条件；#204 完整题摘只提出移植既有分配器与跨后端对照，保「移植≠新分配机制」而非否定小规模工作。#538 评价差额已向上单独核；未对全板逐篇验证。
- **Anthropic 两项。** 独立解包 [Research](https://web.archive.org/web/20250504190828id_/https://www.anthropic.com/research) 与 [News](https://web.archive.org/web/20250506061939id_/https://www.anthropic.com/news)，真实解包分别 347,070 与 591,707 B。匹配两个条目 `publishedOn=2025-04-28T09:36:00.000Z` / `12:00:00.000Z`。调查是两种产品观测到的编码对话分类，不能证明相同任务用不同工具的因果；顾问公告无项目设计增量。按具体理由排除，不说当天没有发布。
- **Google 目录修正。** [05-04 Publications 存档](https://web.archive.org/web/20250504055331id_/https://research.google/pubs/)缓存解包 251,215 B，SHA-256 `6135f3e9e35312e0e6f4d3bc3fff12ab0044d6b9c9ec0096783e06f01cb74922`。实际 `pub-list` 含 15 张带详情链接的 `row-card`，`#filter-results` 另有 86 空 `li`、0 个链接。定点打开 [Contextual Agent Security](https://research.google/pubs/context-is-key-for-agent-security/) 与 [SSDTrain](https://research.google/pubs/ssdtrain-faster-large-language-model-training-using-ssd-based-activation-offloading/)，对应早期 `2501.17070` 和 `2408.10013`；目录见题不证明本窗新发。另 Gemini 扩展稿的位置/日期与窄 PDF 不合，不能把同 URL 的晚抓件作为本窗资料。两种保留须区分：可定日的目录或具名当窗原文，以及具体扩展卡的同版入窗证据。
- **Kimi、MiMo、MiniMax。** 用 PDFKit 独立对读窗前官方 [Kimi 文档回放](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf)与 [Cross v1](https://arxiv.org/pdf/2504.18425v1)，均 26 页，p2–26 归一词序无差；首面除 arXiv 水印和 `Hz` 大小写同核，不在本窗重列。MiMo 两个精确 HF 模型 `createdAt` 实查 04-29T23:41:27Z/23:48:55Z，不能证明其它渠道、亦不能把仓创建作公开钟点。MiniMax 同名 `.13`/`.14` wheels 独立列两个 `server.py` 和 [PyPI registry](https://pypi.org/pypi/minimax-mcp/json) 的上传元数据：04-21T11:55:48Z 与 04-30T04:25:15Z，不拿 Git 提交代发行日，不再请求原 API 403。混元不访问，不借相邻结果作该来源证明。

## 整日独立验收

复核者：主线程 Codex（非日报作者），复用真实分批回执，确认 [首批及实际 Ch29 POST](INDEPENDENT_FIRST_EVIDENCE.md)、[A/B 11 项](INDEPENDENT_SECOND_AB.md)、[C 与定点 9 项](INDEPENDENT_C_AND_SPOT.md)以及本文件 11 组版本（7 入选、4 明确排除）。首批和 A/B 的 FVD、51.24 独立尺度和 Weighted-F1／PRAUC 修点都已落盘；C/定点的 #105 由有图到无图、#173 重叠 proxy、#239 表示级拆分亦已同步。实际 §3/4 已把 #538 标成评价修订，把 #631 改为新增实验而非新算法；#434 与 #549 的精确定位、Google 历史档真实卡和日粒度保留均已同步。覆盖 33 项的证据与处置（19 标准、14 深入，后者含重要修订，DREAM 仅防御局部加深），Books 1 整合、1 已有覆盖、31 仅报告。独立复核了来源的冲突范围及分层排除，不称整个宽榜逐项已读。剩余只是 §5 隔离的外部原件与用户暂停项，没有可执行的本窗审阅和 Books 待办，验收通过。
