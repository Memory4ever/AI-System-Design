# 2025-06-24 Daily：限定来源与恢复记录

本次只处理北京时间 2025-06-23。历史清单是发现入口；下列准入是作者提交独立复核的判断，不是正式通过记录。

## 首批公告原件与准入校准

- [arXiv `cs/new` 原始日榜回放](https://web.archive.org/web/20250623133404id_/http://arxiv.org/list/cs/new)：HTTP **原站 URI** 的存档经 HTTPS 回放获取，`Showing new listings for Monday, 23 June 2025`，New 704、Cross 84、Replacements 485，页面单页可显示 2000，实际末序 1273。原响应 SHA-256 `33cc66699e39f758ebcde47339483594d9be1f6493bff6902486bd76a0d839f9`；HTTPS 原站 URI 的同刻回放未取到，不替代已取得的版本。用途是证明条目归属和作本窗主题切片，不把 1273 条作为贡献筛选队列。
- [2025 年 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与 [Juneteenth 公告调整](https://blog.arxiv.org/2025/06/17/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays/)：假期影响的稿件转移到 06-22 周日公告（正常晚八时 EDT 对应 BJT 06-23 08:00），异于 06-23 周一晚的下一批。所取页抓存时是北京时间 06-23 21:34:04。首批精确 DOI 的 DataCite `registered` 均在 06-23 02:13–02:21 UTC，是交叉检查，不叫实际发布时间。现有受限 DataCite 名单原始元数据 `total=612`，仅佐证，不作为首发/修订池分母。
- 首批准入读原公告完整题摘；后续仅对拟采用的命题核精确正文、关键反例与当前官方变更、纠错或撤回说明。

| 公告号 | 事件 | 问题 → 实际增量 → 需要重看的选择 |
| --- | --- | --- |
| 5 | [2506.15689v1](https://arxiv.org/abs/2506.15689v1) BASE-Q | 旋转降低异常值不等于均值对齐或 clipping 失真小 → 加入偏置校正和非对称缩放、改成逐块优化 → 在同量化口径下要区分重心/截断误差和训练内存，而非一味整体学习旋转。拟入，`INFER-GPU-MEMORY`。 |
| 15 | [2506.15699v1](https://arxiv.org/abs/2506.15699v1) BLUR | 忘却与保留测试集过度分离 → 重叠条件下基线退化、方法相对表现可能反转 → 不以分离集合表现作为可靠忘却的充分证据。只评估测量边界，不收进绕过或恢复操作。拟入，`PLATFORM-EVALUATION-SYSTEM`。 |
| 20 | [2506.15704v1](https://arxiv.org/abs/2506.15704v1) LFPS | 稀疏 attention 的索引本身仍逐步扫全历史 → 跨 decode step 迁移固定及相对位置的候选 → 重新比较索引维护/数据传输与 attention 实际计算，不把索引基准写成整服务收益。拟入，`INFER-DECODE`。 |
| 23 | [2506.15707v1](https://arxiv.org/abs/2506.15707v1) DORA | 固定 rollout 预算时，按完成解排序会过于偏爱候选多的方向 → 按方向评价和分配 → 比较方向数、每方向 rollout 与评估成本，不把预算单位等同于生产延迟。拟入，`AGENT-PLANNING`。 |
| 39 | [2506.15724v1](https://arxiv.org/abs/2506.15724v1) MadaKV | 单模态池的逐头 KV 预算忽略视觉/文本竞争 → 用逐头模态偏好及层次补偿选择保留 → 在视觉信息任务评估相同容量下的 token 组合，不直接套用纯文本淘汰。拟入，`MODEL-KV-CACHE`。 |
| 42 | [2506.15733v1](https://arxiv.org/abs/2506.15733v1) SPECS | 按 FLOP/rollout 优化不直接给用户延迟 → 较小 drafts、目标/奖励引导 soft verification 和 defer 构造搜索 → 用精度/实测延迟共同比较，不把它当分布无损的 speculative decoding。拟入，`AGENT-PLANNING`。 |
| 118 | [2506.15889v1](https://arxiv.org/abs/2506.15889v1) entropy-driven BPE | 作者原拟保留局部分词证据；独核 §4.1–4.4 指出 PKU 子集只检查人工词边界一致性，未对 LM 训练/词元预算、任务质量或稳定分词建立设计差额。筛选排除，不是因为中文或实验规模小。 |
| 152 | [2506.15961v1](https://arxiv.org/abs/2506.15961v1) TrainVerify | 大规模分布式训练无法靠直接比较整图轻松发现静默错误 → 逻辑规范作基准，以 shape reduction、分阶段验证证明执行计划等价 → 区分规划器可验证语义与运行时/数值正确性。拟入，`TRAIN-DISTRIBUTED-TRAINING`。 |
| 153 | [2506.15963v1](https://arxiv.org/abs/2506.15963v1) SAE identifiability | 激活可重构不推出学到正确真实特征 → 在特定生成/稀疏/规模条件下研究何时能识别，条件不足时提出加权 → 不能从 LLM 激活低重构误差直接认定找回单义特征。拟入，`WORLDVIEW-REPRESENTATION`。 |
| 154 | [2506.15969v1](https://arxiv.org/abs/2506.15969v1) LazyEviction | 长推理里短期低注意力不等于过期 → 观测低频复现并延迟出缓存 → 在相同预算内把重要性时间轴作为淘汰参数，和独立逐步稀疏索引区分。拟入，`MODEL-KV-CACHE`。 |

代表排除（已读完整题摘）：[2506.15685v1](https://arxiv.org/abs/2506.15685v1) 在既有对抗训练前加 ERM，有局部鲁棒学习证据，但公告未建立对本项目模型族或系统边界的迁移，不采用攻击内容；[2506.15705v1](https://arxiv.org/abs/2506.15705v1) 有宏观经济 regime/shock 局部对照，不提出改变语言、多模态或系统设计的泛化证据。首批正项与上述代表排除交独立核，9 项可进入审阅，后续使用相同机制/证据门槛。

## 本窗取样范围和停止点

从同一日榜的分类字段限定 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`；跨分类与来源按 arXiv ID 和实际同一正文归并。以名词/近义词作召回而非准入：`pretrain/post-training/reasoning/rollout/DPO/GRPO`；`KV/cache/sparse/quantization/speculative/parallel/inference`；`agent/memory/RAG/retriever/tool`；`multimodal/VLM/generation/video diffusion/world model/VLA`；`compiler/accelerator/GPU/runtime`。同时用主题对应的题名浏览补检改名材料（TrainVerify、BLUR），对标题明显无关不逐项调用正文，歧义及正候选读原公告完整摘要。单页 New `#1–704`、Cross `#705–788`，修订只核事关设计/证据改变的 Replacements `#789–1273` 上的命中及指向。原始列表的分类只是命中范围，不以所有编号充当题摘要分母或待关任务；补检也不进入被停查机构渠道。

本报告首次公告家族的原榜锚点（`#编号:ID后缀`，共同前缀 `2506.`）共 37：`5:15689, 8:15692, 15:15699, 20:15704, 22:15706, 23:15707, 26:15710, 39:15724, 41:15732, 42:15733, 47:15741, 86:15841, 106:15871, 107:15872, 121:15894, 152:15961, 153:15963, 154:15969, 187:16029, 191:16042, 192:16043, 201:16055, 232:16141, 260:16211, 315:16349, 399:16552, 406:16565, 413:16584, 465:16691, 561:16895, 642:17088, 692:17202, 698:17211, 701:17218, 702:17219, 703:17220, 710:15745`；最后是跨列，不另计次。每篇核当前 arXiv 版本/撤回/纠错信号，并按报告所链接精确 v1 读直接证据。v1 的具名公告是窗口证明，不以当前版本 caption、检索返回日期或提交时刻为首次公开。

补检筛选记录（原榜读完整题摘，保留设计差额而不是近似标题）：

- `#8 MLE-STAR`：提交 `2025-05-27 18:11:25 UTC`；[DOI](https://api.datacite.org/dois/10.48550/arxiv.2506.15692) `registered=2025-06-23T02:13:27Z`、`created=2025-06-23T02:13:26Z`、`findable`，本日 New 原榜有 ID。[出版目录](https://research.google/pubs/mle-star-machine-learning-engineering-agent-via-search-and-targeted-refinement/) 与 [08-01 机构 Blog](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agents/) 是同一家族，研究页的实验数字不是 v1 对照。未识别窗前公开正文，不用 05-27 代实际公告日。
- `#46 SHADE-Arena 2506.15740`：同题和作者家族见 [Anthropic Research 06-24 原档](https://web.archive.org/web/20250624031920id_/https://www.anthropic.com/research)，正文 PDF 已在机构记录 `publishedOn=2025-06-16T20:20:00.000Z`（BJT 06-17）对应页公开。是安全评价线索，但不把 06-23 索引为首次；不纳入攻击/执行内容。
- `#17 2506.15701`：识别通用 LLVM 选 pass/IR 指令数；没有大模型图 lowering、kernel 或实测执行变化，关具体范围；`#168 2506.15993` 架构无关 IR 需动态翻译、只报告通用 migration/兼容初步对照，并未建立 AI 算子/内存/精度路径变化。不把「自有 IR 输入」写成原生 GPU 二进制跨架构可运行。
- `#189 2506.16035`：多页文档视觉切块在自建 PDF QA 上优于 vanilla，跨页上下文曾有直接系统意义，但题摘未区分切分代价/召回与多模态解析输入贡献，不把整个更丰富输入流程认作新检索算法；`#358 2506.16445` 的纲要→计划→写作代理按作品领域组织，未证跨任务的机制或稳定状态契约；`#695 2506.17208` 为榜单截面的模型/团队/方法统计，报告代际流行度不作为新机制或纠错。
- `#334 2506.16395`：新增较难竞赛题与多模型横评，未将可靠性的评价盲区与 matched 协议变化从单纯难度区别出来；`#653 2506.17114` 的证明诊断有单步失败信号，限数学证明任务的标注类别，未用等任务相同事实比较改变开放模型的训练/执行选择；不据排行榜成绩宣布内部推理正确。
- `#349 2506.16419`：MoE router 并非标题范围外，但不同结构表述和局部耗时还未建立同专家负载/同预算的路由机制差额，不能从自定义 router 自称改善全球 EP；`#362 2506.16450` 把流图像先压成文字，可支持单选择 QA 的低状态提示，所报文本存储与其他系统的全量原视频/缓存不可直接视为同等状态，范围外不作部署指标。
- `#383 2506.16499` 与 MLE-STAR 都是竞赛代理，但不视作同一家族；其选择性共享记忆、12h 对外部 24h 基线的摘要对照不足以在此边界引入可复用的因果机制增量。样本边界与最终报告新证据命题单独维护。

## 独立抽样发现的三项补查

本窗 `cs/new` New 部分的 `#200:2506.16054`、`#440:2506.16640`、`#452:2506.16659` 各在原榜确认精确身份；DataCite 快照也包含同一 DOI。按各原文 §4、§5/表格、§3/表 5–6 完成标准证据，不把这次仅三项的具体查漏变成全列表逐项审阅。报告计数为原 37 项加三项首次公布、另七项精确修订。三项正文由抽查者补写，待另一非作者复核。

## 精确修订的比较

本窗改判 7 项，原榜 `#875:2408.03291v3`, `#924:2411.19930v3`, `#964:2502.01208v3`, `#994:2502.14802v2`, `#1077:2505.07796v2`, `#1180:2506.12708v3`, `#1198:2506.13923v2`。v1 或上一版仅用于区别变化；本报告 §4 记录采纳、边界和精确证据。对 Medha [v3](https://arxiv.org/html/2409.17264v3)→[v4](https://arxiv.org/html/2409.17264v4)，标题改短、正文节奏/关键配置及结果未见改动；对 [RH-Bench v2](https://arxiv.org/html/2505.21523v2)→[v3](https://arxiv.org/html/2505.21523v3)，条件和结论未变、修改样本来源说明行及引用，未发现同一评价人口重定义；对 [LearnAlign v1](https://arxiv.org/html/2506.11480v1)→[v2](https://arxiv.org/html/2506.11480v2)，单位与排版重整未改 ablation 对照或机制。三项不因版本号加入。CloudMatrix 的 v3 不能复用 v2 的 Table 1 来补证；Guide-GRPO 不以旧版表达更强的论断覆盖 v2 的修订。

## 机构来源的原始定位与限制

- OpenAI、Anthropic、FAIR 使用报告所链 Wayback 原件 / 当期原网页；对 2025-06-23 限定模型、训练、推理、Agent 和多模态主题官方域补检，不扫历年。存档时间和页面发表时间分开。OpenAI Research 06-18、07-01 为摘要门户，07-02 Index 才有发文记录；Anthropic 原页读取 `publishedOn` 字段，Meta Blog 读明确卡片日期。
- Google DeepMind [LIA 原页](https://deepmind.google/research/publications/81986/)与 [Crossref DOI 记录](https://api.crossref.org/works/10.1145/3695053.3731092)同六作者及机制，出版方 `published=[2025,6,20]`，`created=2025-06-20T12:43:11Z`，不拿日期级字段补造时刻；06-23 机构页没有独立增量。Google Research 限定 06-22～26 的发布/题名补检及候选归并，未扩展会议目录；Veo 2 所述技术接口已经预先提供，本日仅从预览转 GA，作为次级发布事件读取不列新机制。对指定 Google OpenReview 原件和同身份替代不搜索、不访问。
- Qwen 使用官网静态第 2 页的日期夹点；DeepSeek 用官网模型时间线与 API 变更历史夹定；Kimi、ERNIE、MiMo、MiniMax 的具名 GitHub commit 请求限定 `since=2025-06-22T16:00:00Z&until=2025-06-23T15:59:59Z&per_page=20`，仓库依次 `MoonshotAI/Kimi-Researcher`、`PaddlePaddle/ERNIE`、`XiaomiMiMo/MiMo-VL`、`MiniMax-AI/MiniMax-M1`，回空列表，不能确认机构全部公开事件。限定的官方正文出处及日期见报告 §2。
- ByteDance Seed 官方 JSON `/api/get_article_list_v2` 使用 `publish_year=2025&order_desc=true&count=20&article_type=1/2&page_token=0/20/40`。按 `ArticleMeta.PublishDate` 毫秒换 BJT 日期：新闻 token 0/20/40 可见 15/18/8 行，token 20 包含 06-25、06-18 连续时间点无 06-23；论文接口 `total=94`，实际 0/1/0 可见行，token 20 唯一可见 06-12，改变 `mode` 等不能恢复分母，不外推论文零命中。以 GitHub/官网定向主题检索复核仍未获得可排序的历史对应目录。
- 智谱 Research 首屏没有 2025/07 等早期日期，Wayback availability 只给 2026-06-28 的原站快照；release-notes 与官方域定点未恢复窗口。和 Seed 一同隔离为历史目录外部缺口，不当零发布。混元全部渠道按要求保持停查；无跨入口替代。

## 独立复核交接

- 首批九正、三个代表排除与两个受用户停止渠道均已明确校准或隔离。作者按 `2506.15889v1` 的边界将其从建议正项移到排除。
- TrainVerify 的 Books 位置仅 Ch36 `先检查计划等价，再验证运行结果`（新增两段）；写前、写后确认人是主报告独立协作者 `/root`。写后读取 l161–165 并检查前后段、`2506.15961v1` 可证范围，已确认通过。写后时文件 SHA-256 `d7bc67ff76edac3f02ce121c91b0b976bffecf16da5357846e86b95a8bdbac64`。
- 以上局部独核不签整个日期；报告全文和本记录应整体送终核。
