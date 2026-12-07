# 2025-W52 独立验收

复核者：`/root/week_acceptance`，未撰写 W52 正本、来源侧记或 Ch36 改动。

结论：通过。北京时间 2025-12-21～27 按本次合同验收。§5 的停项按相应权限或材料条件重开，本周无剩余可执行工作。

## 来源、公开日期与去重

- 在七个实际 Daily 正本逐一确认自然日补充窗口、完成、独立通过及 §3 计数。12-22 至 12-28 报告各 3/58/85/39/69/1/0 行，实际 255 个不同原链接。旧时间戳窗口和其中已独立验收的内容维持原处置。[Daily 复用](./DAILY_REUSE.md)
- 核完整 60 个注册 ID 的实际处置或按需触发及本周表外入口。检查公开项目版本和制品各自夹窗，特别区分 Ray GitHub 的 12-20 与 PyPI 的 12-21，TensorRT-LLM rc6 的 12-23 与不同分支的 1.1.0，FlashInfer 夜版与 GA，NCCL tag 的 12-24 与 2026-01-07 的 CUDA12 wheel。机构分层抽检 Mistral、Ai2、Mind Lab、Sakana、BFL、PF 和 METR 的实际邻接及停止；原历史目录和精确 SpecForge 源码标签限制保持隔离。Sakana 原 machine time 换算为北京时间 12-22 23:00，AtCoder 榜跳转登录，因此只用作者公布的过程与成本，名次明确为作者自报。[机构回执](./WEEKLY_ORG.md) · [工程回执](./WEEKLY_PROJECTS.md)
- 独立复算原始 12-22～27 六份捕获的字节哈希，26/27 与 25 日逐字节相同。直接重解析 14 篇本窗论文在 22/25 日 New 区的 item anchor、ID 及 v1 href，核作者稿和日期字段。53 个已匹配具名身份与 7 个未匹配线索只覆盖既有日期保留，未把整页 New/Cross/Replacement 或日级题摘库存变成审阅队列。12-28 起另属已验收的 2026-W01。Git 旧稿复算对象与原对象同为 `c6cbc2ccbcaef5a311109b1515bfad8f8a02d4fe`。[日期与差额](./PAPER_DELTA.md) · [原件索引](./EXACT_SOURCE_INDEX.json)

## 候选证据、反侧与书稿

- §3 与 §4 的 20 项逐一相符。核 14 个精确论文和 6 个工程/机构项的结论、对照、运行限制及 W52 的 Books 处置，13 项深入和 7 项标准。两项重要工程修订保原家族，未另评分。核了 SpecForge 的目标专属 checkpoint 和后端数据责任，TensorRT-LLM 可序列化 PP 调度及逐 rank 本地重试、FlashInfer query stride 与零本地 token 的不同改动、Gateway UUID 与指标迁移的来源。缺少全部当期源码或真实生产运行的部分按范围表达。
- 审阅中移除 21309 的候选身份。2024 原期刊正文已有同意图分类、计划替换和同组结果，12-25 arXiv New 只是英文版本的公开事件。Eidoku 已分开 §§3–5 提案与实际 RGD 的小图连通性检查，MoAS 保普通 MHA 更低 loss 和较短单步训练时间的直接反侧，PHOTON 限 v1 已实际出现的层级与训练目标。修订视角核 18725 的两处纯文字变化、19025 旧独立保留条件和 19682 已有资格停止，未把 Replacement 授成新的机制采用。[论文差额](./PAPER_DELTA.md)
- 排除分层样本涵盖 18809/18932 的领域实验及已有机制、17900/18634/18725/18736/19879/20856/21309 的同族早稿、18060/18196/18934/19682/20745 的必要早稿或权限停点、16962/20677 的仅书目风险、20660/20688 的机制与验证缺口。20629、20662 已另取公开精确 v1 PDF 并读方法和关键对照，前者只在指定交互环境观测 50 次更新，后者的提示/温度与同分布似然对照不闭，均关闭本次采用。混元全源及已有验证停止保持，未访问其替代入口。其余明确排除没有无差别复读附件。
- 实际 Books 的写前及写后独立复核通过。Ch36 原 revoke 与后续 MoE 正文仍在，L2311 仅新增 NCCL 2.29.2 grow 的一段，精确 header、实现和归档 API 支持父组就绪、协调者 UID、加入者位置及应用状态恢复的责任。实际索引对象 `76918289ed2c663b33dadd083e9b39e02bdd8ceb` 保持。其余 Books 16 项已有覆盖、3 项仅报告；未运行 GPU 或模型基准。[Ch36 实际正文](../../../../../books/part-04-training-system/36-distributed-training.md#collective-故障诊断与-moe-资源计划必须进入-runtime-owner)

正式报告通过 V3 结构校验，42 项窗口测试与工作树、缓存区 diff 检查通过。机器校验不替代上述实质证据。

## 补充复核 · Nemotron 3 家族白皮书

复核者：`/root/weekly_projects`，未撰写 W52 正本、原来源记录或相关 Books 段落。结论：通过。范围限正本 §3–4 与来源侧记补入的第 21 项。前轮验收中将 20856 归为早期同族的判断仍适用于模型和核心架构。

- 直接重解析恢复的原 CS 榜。内页标题为 2025-12-25，归档解压后 1,662,803 字节，SHA-256 `88c3dbdb1d4b93cf4345fcadeef7263df733d4b744cb4b3ebcca897dd9db5166`，与来源索引相同。`#item108` 对应 `2512.20856`，位于 New 区，在 Cross 和 Replacement 之前。v1 页首的 12-24 是稿件戳。 [12-25 原榜](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item108)
- 12-15 技术博客实际正文已有 Super/Ultra 的 LatentMoE 示意图、较窄表示、增加 routed experts 的设计方向、MTP 和 NVFP4；其 Nano 榜单不是本次对照。固定 HF commit `cda2b16…` 于 12-17 20:48:02 UTC（北京时间 12-18 04:48:02）已列 Nano 模型结构、25T 训练，并同时链接 Nano 技术报告和家族白皮书。这两份早期可核材料未直接列出本次 Table 1，指向的早期 PDF 原字节没有恢复，故仅认定当前 exact v1 增加可核证据，不宣称这张表首次公开。 [原技术博客](https://developer.nvidia.com/blog/inside-nvidia-nemotron-3-techniques-tools-and-data-that-make-it-efficient-and-accurate/) · [固定 Nano 模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/cda2b16bfd56d8cbf8f2ed1b6dbde9c220f0051d/README.md)
- v1 §2.2 Figure 3 与 Table 1 核实了 4096 维、128 选 6 对比 1024 维、512 选 22，gate 和 shared experts 仍用全宽。表列 8.09B/72.6B 对 8.02B/72.8B active/total 参数，两边按作者说明同训 1T token、用相同超参。MMLU-Pro 48.30→52.87 是组合设计的任务准确率，表内没有匹配的传输、投影、拓扑或墙钟实测，也未隔离改变宽度、expert 数与 top-k 各自贡献。采用同族定量证据增量、不重复评分。 [精确 v1 §2.2](https://arxiv.org/html/2512.20856v1#S2.SS2)
- Ch21 原有论述已覆盖缩小 routed state、全宽 gate/shared 分支、投影代价和扩容下的通信边界；书稿处置为已有覆盖。合并前轮与此次单项复核后，正本为 21 项，14 项深入、7 项标准，其中 3 项同族重要修订。 [Ch21](../../../../../books/part-02-model/21-moe.md#先改变通信坐标再扩大稀疏容量)
