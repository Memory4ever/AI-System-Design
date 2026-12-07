# 2025-08-12 Daily：Hume 独立来源与系统证据

执行：2026-11-23 12:00 +08:00。只核 2025-08-11 BJT，UTC [08-10 16:00, 08-11 16:00)。Hume 非日报／书稿作者。先读根 AGENTS、Research/Sources/Report 合同和 prompt、ROADMAP 与本日停点。**复用、不重复**[首批](CALIBRATION.md#主会话独立校准) KnapFormer、SlimInfer、GLM-4.5V 及 06297/05669 排除；同时不重复 [root 五项评价原证](INDEPENDENT_20261122_EVAL.md)：05650、06009、06047、06111、06225。未访问混元任何入口，不用 Catchup，不绕浏览验证／限流；不扫周频或邻日候选。只写本独立回执。

## §2 日频与按需的实际边界

与[日报 §2](../../12/README.md#2-来源覆盖)和[原来源账](SOURCES.md)对照：14 个日频槽及 llama.cpp、OpenReview、CCL、ISCA 触发都在表中。下列区分本次实取和作者证据复用，不把日频表的存在当目录穷举。

| 来源 | 本次独立实核／准确停点 |
| --- | --- |
| OpenAI | [官方 Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 08-11 条为既有 connector 在 ChatGPT 搜索面与套餐扩围；无新检索、隔离或训练机制，维持排除。API 与 Research 回放继续用作者分开记录的有限切片，未把本产品记录当研究目录。 |
| Anthropic | [Sonnet 4 1M 官方文](https://www.anthropic.com/news/1m-context)当前重定向官方 Claude 文章，正文仍标 08-12；不并入本窗。其余复用作者可见 Research 近窗页与 08-05 Opus 控制，不称完整历史。 |
| Google | 独立读 [2025-08 Google Research Blog](https://research.google/blog/2025/08/)目标邻段，复用 DeepMind 具名书目和 News 检查。Google Research [pubs 档案可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fresearch.google%2Fpubs%2F&timestamp=20250811155000)最近为 `20250808151340`，窗前。仍缺目标日可按日期定位的 Research pubs；只凭正常可读的具名论文条目或当期日期目录重开。 |
| Meta／Qwen | [DINOv3](https://ai.meta.com/blog/dinov3-self-supervised-vision-model/)为 08-14；[Qwen-Image](https://qwenlm.github.io/blog/qwen-image/) 08-04、[Image-Edit](https://qwenlm.github.io/blog/qwen-image-edit/) 08-19。仅确认记录中的锚点，Meta 历史首页非全论文流。 |
| DeepSeek／Kimi | 复用作者各自的正式官网/API 发布片与平台 Blog/具名仓库停点；本次开了 [Kimi 平台 Blog](https://platform.kimi.com/blog)，不由当前页或新建仓空结果扩大历史覆盖结论。无具名本窗候选需再开仓。 |
| Seed | 独立实取官方英文 API，`publish_year=2025, count=20, page_token=0,20`、`x-tt-locale: US`。[论文](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0) 18／20 条，首页夹点 08-04／13；[博客](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0) 18／18 条，首页夹点 08-01／14。四响应 HTTP 200。按站方 PublishDate 的 BJT 日粒度读，无 08-11 目录行；不穷尽作者署名论文。 |
| Z.ai | [作者日志](https://github.com/zai-org/GLM-V/blob/main/README_zh.md)确标 08-11 正式发布；不重新读首批 GLM-4.5V 证据，也不将日志倒推权重最早公开。指定历史 Research 最近存档 `20260628180638`，不打开；目录缺失与已定的发布事件分开。 |
| ERNIE／MiMo | 实取 [ERNIE 官方 Research](https://ernie.baidu.com/zh/research/)，作者的 06-30／08-14 只说明可见日切；MiMo 复用作者官方制品指定记录，不以 `2508` 月名当公开日或代码仓空输出证明历史全齐。 |
| MiniMax | 指定 08-11 的 Availability：英文 News `20250723194241`，中文 News `20250809102736`；英文／中文 Blog 仅最近 2026-06。均未开偏档作覆盖。保留缺当日中／英技术目录或具名正文，08-07、08-28 具名消息不是全源夹点。 |
| 停查 | 混元全渠道零请求，不计已覆盖或无命中，无替代或重开。 |

按需：公开 Release HTML 实见 [b6124](https://github.com/ggml-org/llama.cpp/releases/tag/b6124) 09:52:11Z、[b6133](https://github.com/ggml-org/llama.cpp/releases/tag/b6133) 15:30:41Z、[b6134](https://github.com/ggml-org/llama.cpp/releases/tag/b6134) 15:25:43Z，[b6135](https://github.com/ggml-org/llama.cpp/releases/tag/b6135) 08-12 03:01:30Z 窗外；tag 次序不是发布时序。本次只核第首尾及逆序端点，不把作者七包都写成独立实查。Rank1 的 [OpenReview forum](https://openreview.net/forum?id=Pg0PAvbhGv)转到浏览验证，立即停止，不从其他入口绕取原 forum；arXiv v2 的接收标签另有独立核实，不替确定 forum 的日。实读 [CCL 条目](https://aclanthology.org/2025.ccl-1.75/)的 August 书目及 [ISCA 条目](https://www.isca-archive.org/interspeech_2025/casanova25_interspeech.html)的 NanoCodec 后续身份；不把月份、会期或出版记录当当天首发。

## 原类时点和具名分层

- [总 CS 原档](https://web.archive.org/web/20250811120303id_/https://arxiv.org/list/cs/new) HTTP 200，Memento `2025-08-11 12:03:03Z`，页头 **Monday, 11 August 2025**，417 New／36 Cross／298 Replacement，共 751 个连续位置；2,268,884 bytes，SHA-256 `65878937167d60f6a023d8b43c3daa3e27485884d763a1c92a6d8e037c6015b0`。只解析栏目、具名身份、分类与更正/撤回字段，不逐读宽表。
- 12 个主线分类的作者主题清单和有界停止位置已读。独立问 /recent 可用性：CL/DC/IR/MA/RO/CV/AI/PL 近目标仍只回 08-08 抓取，AR 回 08-09，LG、OS 无档；没有把窗前页或 08-12 的 DC /new 充当目标日。**[cs.PF /recent](https://web.archive.org/web/20250812104323id_/https://www.arxiv.org/list/cs.PF/recent) 08-12 抓取里实际有 08-11 段，1/1，2508.01694 未列于总 CS。** 标题是传统后量子密码性能/存储与替换，不是 LLM runtime／kernel 或攻击复现，止于题名和分类。其他缺片保留明确：只有带 08-11 的正常原类日期段或具名相关材料才定点重开；总 CS 与目标探针仍用于有界查漏。
- 跨类日期正控：总 CS #444 [06133 DOI](https://api.datacite.org/dois/10.48550/arxiv.2508.06133) 与 #429 [05835 DOI](https://api.datacite.org/dois/10.48550/arxiv.2508.05835) 实读 `arxiv.content/findable`，登记分别 08-11 01:40:20Z、01:33:02Z。与当期周日 20:00 EDT 的最早公告界组合，落北京 08-11；登记不是实际发布时间，也不把会议页面或 arXiv cross 当全球首公开。
- **行政撤回覆盖差额：** #543 的 [2502.00246v2](https://arxiv.org/abs/2502.00246v2) 精确版明示撤回且作者身份有争议。原榜 Replacement 明示同一管理方理由共 **22 条**，不是只列一条：528、529、530、532、534、538、539、540、541、542、543、544、547、551、554、555、559、560、561、562、564、565。全组以当日原榜声明分层，不读旧稿、正文或风险操作，不因 arXiv 分类推断内容风险。建议在来源账把样本和 22 条资格排除分开，避免其余 21 条像未处理或从未撤回。
- **其他强信号：** #472 2404.03353 有图 6/7 订正，保为报告候选，另行核实。#490 [2409.10665](https://arxiv.org/abs/2409.10665v2) 官方写与已知技术报告重合，非新机制且不是撤回。#657 [2507.01494v3](https://arxiv.org/abs/2507.01494v3) 补遗漏作者、重排综述表及排字，农业分类综述不因格式变更新增。#711 2508.03891v2 是一般网络应用类别与时序特征澄清；#715 2508.04356v2 为流体求解器元数据排字；#746 2505.23787v2 是数理逻辑新增结果，不能说无实质修订，但不属本项目。以上只取原公告与必要元数据，不读风险操作。
- **版本／普通代表：** 独立实取 2502.18418 v1/v2、2504.07912 v1/v2、2505.11528 v1/v2；配对题摘归一化后相同，当日版加入的 CoLM、CoLM、CoRL 标签不提供新正文日证据。另实取 2503.01996 v1/v2、2504.10143 v4/v5、2508.04682 v1/v2，配对题摘同样相同；不据此签全文逐字相同。2508.00806 的 v1/v2 原题摘都含层特化压缩、MILP、动态策略和相同速度区间，不因 v2 重写题摘重收。独立读 05668、06401（综述）、05652、05664、05728（领域组合）及 06339（通用 GPU SVD）题摘；明确承认 05664 有组件反退和真实 FAQ、06339 有实际算子对照，但现有证据不足以改变项目的通用合同。两项首批排除复用原回执。05674／06059／06296 只从原榜核身份／防御证据资格，不开攻击正文、复现或操作；本次不授安全评级。

来源阶段停点：原类新核 PF 的唯一项已经范围排除；行政撤回组与新增更正信号已有具名范围裁决。该记录不等全部候选独立复核、Books POST 或 DAY/FINAL。OpenReview 的验证与历史研究页缺片孤立，不作为否定命中或扩大覆盖的证据。

## 系统／Serving：首个独立证据批

以下四项不在首批及 root 评价五项之内；只核当日精确版、机制、主对照和反侧。已有覆盖读取实际 owner 段，暂缓不代签 Books。

| 具名材料 | 独立原证、边界和处置 |
| --- | --- |
| [2404.03353 v3](https://arxiv.org/pdf/2404.03353v3) | **重要修订证据通过，已有覆盖。** 对照 [v2](https://arxiv.org/pdf/2404.03353v2) 同一 PDF 第 6 页的图内标题／纵轴和 caption 文本。v2 Fig. 6 图是功率 W、Fig. 7 图是利用率 %，与 caption 反置；v3 将两个图恢复到正文指向的顺序。工具截图 cache miss，确认的是原 PDF 提取出来的图内单位、caption 和页内顺序，不声称目测像素。OPT 125M/1.3B/2.7B、单 A100、复制数的比较没有因此成为新实验；[Ch56 目标函数](../../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐)已有吞吐、时延等服务目标与资源分账。 |
| [2508.06133 v1](https://arxiv.org/html/2508.06133v1) | **标准证据通过，已有覆盖。** §3.2 给出两批同总 KV 容量、不同完成代价的反例；固定输出长度、请求完成即释放及所述容量假设限定理论。§7/Fig. 8 是 1,600 对话＋400 摘要、LLaMA2-70B/2×A100、16,492 token KV 上限的 Vidur 拟合模拟，报平均端到端时延。local swap 较好时延、quantile greedy 较快求解，不是在线未知长度的 P99/SLO 保证。[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#当前能放下不等于未来可完成)已把当下能入队与未来驻留、进度、释放分开。 |
| [2508.06041 DP-LLM v1](https://arxiv.org/html/2508.06041v1) | **标准证据通过，Books 保暂缓。** §4 阈值从校准数据的局部误差分位数翻译，文档不宜把阈值分配同估计器的拟合混写。§6.2 Tables 4–6：固定有效位宽、与无 selector 的 LLM-MQ 比较，用 torch.compile 管线；例如 Llama-3-8B、4 bit，Jetson 的随机投影开销 5.87%、hybrid+async 3.62%，RTX 4060 Ti 对应 3.53%、0.66%。这是实现条件下的 selector 增量，不能和 FP16 TPOT 的对照拼成「在线选择带来净加速」。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有位宽与执行成本区别；需 owner 判断是否补在线误差代理、可叠加读取和同步开销的窄差额，未写书。 |
| [2508.06160 PostDiff v1](https://arxiv.org/html/2508.06160v1) | **标准证据通过，仅报告。** §§2–3/Fig. 5/T2 分别扫步数和每步成本，保留 FID 与 CLIP 分账；不把相邻 FLOPs 点叫严格相等。A5000 单图、SD1.5 20 步 mix+cache 与 8 步无 mix/cache：11.129T／1.139s 对 12.168T／1.298s、FID 16.65 对 20.60，同时 CLIP 30.25 低于 30.41。最后两者方向不同，也非并发或服务端时延。低分辨率时程、缓存驻留和骨干差异不能外推为固定质量、跨模型净收益。 |

停点：四项新增独立证据已保存；未复核其余未分配候选、DP-LLM 的实际 Books 落实或 llama.cpp 的分项 Books POST。未改日报、Books、索引、State 或 root 回执，不签 DAY/FINAL。

## 系统／Serving：第二个独立证据批

执行：2026-11-23 12:43 +08:00。复用首批、root 五项和本回执上一批，不再读同一证据。DP-LLM 的 Ch49 窄差额已经由主会话接受为候选，我仅给拟文，未改 Ch49，不记为实际写入或 POST。

| 精确 v1 | 独立核证与采用边界 |
| --- | --- |
| [2508.05835 NanoCodec](https://arxiv.org/html/2508.05835v1) | **标准证据通过，仅报告。** §§2.1–2.3、§3.2 Tables 1/3：帧率、每帧码组与总码率分开；同 1.1 kbps 的 codec 重建切片中 6.25 FPS 的可懂度退化，不写「每帧更长必然划算」。部分因果指非因果 encoder、因果 decoder，不能拿生成端首段时延签发整个输入输出链无 lookahead。Koel-TTS 用 36 名未见说话人的 180 条样本，单 RTX 6000、batch 16 的**归一化**指标：21.5 FPS 到 12.5 FPS、不同码率的同系列对照 RTF 2.47→1.06，TTFA 1.14→1.01；CER 改善而 MOS 下降。不是绝对毫秒、同质量线上加速或免去其它分支费用；仅采评价，不取声音样例、身份模仿或操作。 |
| [2508.06016 Crisp Attention](https://arxiv.org/html/2508.06016v1) | **报告定性结论成立、仅报告；精细证据需更正一处。** §§3.4、4.1–4.5：同 DistilBERT/SST-2 里 Table 1 的 dense 90.62%；固定 80% 的 `uniform_sparse` 是 91.23%（+0.61 点），目标 80% 的自适应 `aggressive_sparse` 才是 91.59%（+0.97 点）。[作者证据页](EVIDENCE.md#250806016)目前把后一行数字归给 uniform，不需改日报表中的定性判断，只更正证据页的一句配置及数字。Table 2 的注意力部分 80% 与一层理论 20% 不是同计量，也无稀疏 kernel 墙钟、跨任务或最优率保证；熵和曲线不能单独证明正则的因果解释。 |
| [2508.06038 Fourier-VLM](https://arxiv.org/html/2508.06038v1) | **标准证据通过，仅报告。** §4.3 的频域截断模块没有可训参数，但对齐阶段实际训 projector、指令阶段另适配主干；不是 training-free 或原模型无损替换。§6.2/T5 的 Fourier-LLaVA 576→36 个视觉 token 时，FLOPs 8.54T→1.38T，是 4090 上工具估算；Fig. 3 的 TTFT 和 KV 是 A100 40GB 指标，不与 FLOPs 冒作同硬件实测吞吐，也不把端到端和不同 evaluator 结果并账。低频新表示、项目适配和高频任务退化分责，保仅报告。 |
| [2508.06084 AdaptInfer](https://arxiv.org/html/2508.06084v1) | **标准证据通过，仅报告。** Method 的文本对文本注意力决定软权重，再用跨模态注意力为视觉 token 打分；剪枝层的变化点是离线观察，不能当逐请求在线选层。T1 在 64 个平均保留 token 下的 92.9% 是相对原模型的聚合比例；GQA 53.5 还低于同预算 SparseVLM 53.8。T3 单 RTX 4090 的每样本平均 CUDA 时延：原 85.3ms、AdaptInfer 33.0ms，PDrop/SparseVLM 在同 64 预算为 34.5/36.7ms。不是完整 TTFT、排队、尾延时或任何 fused attention 实现可直接接用的保证；中间 attention 的读取亦需计费。 |

另定点试取 llama.cpp [#15226 Files](https://github.com/ggml-org/llama.cpp/pull/15226/files) 与 [#15238 Files](https://github.com/ggml-org/llama.cpp/pull/15238/files)，本次 web 均返回 Internal Error，未取到独立差分，未用 API、镜像或其他入口绕取；已核查的发布时点依然有效，不代作代码 POST。

停点：本批三项证据完整通过，Crisp Attention 的定性采用可保、证据页有一项可执行纠正。DP-LLM 仅有拟文和采用方向，未写书；无 DAY／FINAL。只更新本回执，未改共享文件，未访问停查源。

**Crisp Attention 定点复验闭合（2026-11-23 12:46 +08:00）。** 只读回 [EVIDENCE 的实际更正句](EVIDENCE.md#250806016)：dense 90.62%，固定 80% 的 uniform_sparse 为 91.23%（+0.61 点），目标 80% 的自适应 aggressive_sparse 为 91.59%（+0.97 点），与前次已实核的 v1 Table 1 对应。整层理论 FLOPs 与真实内核计时仍分开。原配置归属问题关闭，保「仅报告」，不重读整篇。

## 系统／Serving：第三个独立证据批（2026-11-23 12:50 +08:00）

仅查本日三个具名 New 和一个具名 Replacement；不重复首批、主会话五项、前两批或整榜。以下四项保持「仅报告」。

| 精确版本 | 独立核证与采用边界 |
| --- | --- |
| [2508.05898v1 ETTA](https://arxiv.org/html/2508.05898v1) | **标准证据通过。** §3.3 (6)–(13) 每类递推状态为上下文向量与累计权重，本次只更新伪标签对应类，再混合 prompt ensemble；不是逐图缓存。§4 Table 1 的 ViT-B/16 跨域 GP 平均从 TDA 63.89 到 ETTA 64.38；Fig. 3 是另一骨干 ResNet-50 的有限缓存消融。不同域网格选参，不能推广为普遍准确率上界或线上收益。式 (8) 分母的权重下标与同式分子、式 (9) 不一致；prompt ensemble 可随当前输入而变，在未澄清下标、固定比较条件或给出等价证明之前，不把递推写成任意无界缓存的精确等价，也不外推顺序稳定、并发隔离或回滚。 |
| [2508.05905v1 Signed-Zero Ternary](https://arxiv.org/html/2508.05905v1#S2.SS2) | **标准证据通过。** §§2.2–2.5 的两种物理零码都解作数值零，保留区间原符号供确定性反向代理使用；式 (3) 分段本身未给恰好为零的输入归属。§3 Table 1 的死区偏差、额外方差比较依赖该文分布与反馈假设。未证既有 kernel 可直接兼容其码字，亦无同条件的 LLM 质量、墙钟或部署吞吐对照。 |
| [2508.05909v1 Spectrum Projection Score](https://arxiv.org/html/2508.05909v1#S4.SS2) | **日报定性证据成立；证据页有一处可执行纠正。** §§4.1–4.3 区分候选摘要经 reader 倒数层 max-pool 得到向量、和构造子空间的表示矩阵：§4.2 举输入嵌入或隐藏状态，§4.3 文本分支说 reader 的 embedding 参数。将[证据页](EVIDENCE.md#250805909)的「LM head 主子空间」最小改为「由 reader 的嵌入参数或隐藏表示导出的主子空间」。原式 (2) 把截断 SVD 重构矩阵称为投影；对声明的一般矩形输入，不能直接作 I−P，即使恰为方阵也不自动是正交投影。只保留报告中“用 reader 表示筛摘要”的经验判断，不代补实现或声称可按式复现。§5.2 Table 1 的 HotpotQA PCC (EM) 为 0.643 对 PPL 的 0.022，但 SPS 的 AUROC 仅 0.553；不是事实支持或已校准置信分。 |
| [2502.09891v3 ArchRAG](https://arxiv.org/abs/2502.09891v3) | **重要修订证据通过。** [官方 v2](https://arxiv.org/abs/2502.09891v2) 与 v3 两页均实取；按规范化空白比较摘要，只删去用于一家云提供商领域问答的一句，没有新增句，原题摘核心仍在。撤回的是旧摘要所能支持的上线宣称，不是已证实际下线、迁移或新生产成果；只审当日版本差额，不重复评分。 |

本批 4 项，3 项证据可闭合；SPS 的报告结论可保，证据页有一处措辞待作者更正。未作 DAY／FINAL；不写日报、Books、索引、State 或证据页，不访问停查源。

**SPS 定点复验闭合（2026-11-23 13:17 +08:00）。** [EVIDENCE 的实际更正句](EVIDENCE.md#250805909)已改用 reader 的嵌入参数或隐藏表示导出的主子空间，不再限定为 LM head；与上批实核的 v1 §§4.2–4.3 相符。只读该句，不重读论文；原式 (2) 的维度与算子疑点仍不得作为可复现结论，保「仅报告」。

## 训练与 Books：两个版本差额、两个标准项（2026-11-23 13:20 +08:00）

| 原件 | 独立证据与实际 owner 比较 |
| --- | --- |
| [Topic Over Source v3](https://arxiv.org/html/2502.16802v3#S3) | **重要修订成立，但缩小当日差额。** [v2 正文 §4、Table 2](https://arxiv.org/html/2502.16802v2#S4) 已有 RegMix 和 Temperature 的 domain/topic 双轴配对，平均数与 v3 Table 1 的对应行相同。v3 增加 PerfRe/DoReMi 同算法换轴对照和 3.3B RegMix 放大试验，不是首次拆开两轴。1.3B 平均方向为正不等所有分项：Temperature 常识切片 45.47→44.96。请把 §3–4 的当窗贡献改为扩展既有对照。实读 [Ch27 交互实验](../../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测) 与相邻 data operator：现文以给定分桶做比例响应，并区分训练配置与数据的联合作用；分桶本身是实验变量可作窄差额，但它并非 v3 首创，若纳入要分清家族旧论点与 v3 新增证据，不推 topic 通用优越。未有实际写稿可签。 |
| [SuperRL v2](https://arxiv.org/html/2506.01096v2#S4.SS2) | **重要修订证据通过，需保版本反向。** [v1 §§4.2、4.5](https://arxiv.org/html/2506.01096v1#S4) 的旧 gate 检查早期多步 reward，HiTab in-domain 为 Hybrid 64.2、SFT+RL 60.7；v2 §3.3/§4.2 改为同题 rollout 成功信号决定是否加监督，Table 2 Hitab 同域 SFT+RL 38.64、RL 30.03、SuperRL 18.47；不是同一设置跨版下降，也不是所有迁移列都输。Ch33 [可验证和可学](../../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-不等于每个样本都可学习) 已区别门槛，并有筛选和实际更新验收；没有用「一次答对不能证明已经学会」来判何时退出监督。可仅留这一监督退出反侧；如果采用，保单题 gate 条件、同域证据、训练分布和额外监督成本，不写两阶段普遍更好。未见实际拟稿、无 POST。 |
| [Noise-aware Advantage v1](https://arxiv.org/html/2508.05928v1#S3) | **标准证据通过，Ch33 窄差额可交接。** §2–3 的 group advantage 失真依赖观察比例与独立、固定率的对称二值翻转假设；重权不是重建真标签。§4 Table 1 的同设星号行比较 top-3 checkpoints，不是三次独立种子；注入噪声只支持受测条件，不是实际 verifier 错误人口。实读 Ch33 [组内耦合](../../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值) 与可学习性一节，已有共享 baseline 及多数共同误差；「观测少数可能仅由错误终评形成」是更窄的标准差放大反例，可保有关联误差时不沿用该权重、重验 verifier。不引入默认噪声率或普适矫正。 |
| [Reset Replay v1](https://arxiv.org/html/2508.06412v1#S5.SS4) | **标准证据通过，证据页机制需补一处分账，Books 建议仅报告。** §3–5 原方法同时含初始策略样本混入、周期参数 reset（不是只混入初始样本）以及 preference/SFT 联合目标；请在[证据页对应句](EVIDENCE.md#250806412)明确参数 reset。Fig. 4 的拆分不说明各组件对所有底座一样，Fig. 5 的较高复用退化是所测 DPO 数学配置；Table 3 即使样本量同为 8K，RM/轮次等仍不同，非等预算净收益。实读 Ch34「支持不足时，保守聚合也有代价」和 Ch33 [Replay](../../../../../books/part-04-training-system/33-grpo.md#replay-是成本与分布的共同选择不是越新越好)，后者已有重复消费、过拟合和全链费用；这组复合配方未分离出足以单独改写偏好学习 owner 的持久判断。 |

DP-LLM 不重复取证；Ch49 仍等主会话实际 PRE 拟稿，不把既有口头拟文或建议记作 PRE 签核、落盘或 POST。只有本回执写入。

## 追加日榜分层抽检（2026-11-23 13:23 +08:00）

只从前次独立保存的 [08-11 CS 官方榜](https://web.archive.org/web/20250811120303id_/https://arxiv.org/list/cs/new) 定点读取 11 个新位置：New 5 个、Cross 4 个、Replacement 2 个；4 项完整题摘，其余 7 项的题名与类别已足以给范围判断。这不是新的全榜扫描，复用前次具名纠错、安全资格和 22 条行政撤回结论，不重开原类回放。

| 抽样位置与分层 | 结论 |
| --- | --- |
| New #1 [05637](https://arxiv.org/abs/2508.05637v1)、#210 [06092](https://arxiv.org/abs/2508.06092v1) | 题摘：前者是已有 MLLM 用可视化实践指南出反馈，虽测图表错误敏感性，不足以补通用诊断或评价机制；后者有共享 adapter 与差帧采样比较，但试验对象是专门的视频质量评分，并无视频生成或通用多模态任务的变更证据。均不建议入池。 |
| New #119 05933、#338 06330 | 题名与类别分别为 EEG 专域辨识与传感器外参标定；后者虽说 RL，目标仍是几何标定，不是 VLA 的感知到动作主线。明确范围外，两项止于题名。 |
| New #417 [LightSwitch 06494v1](https://arxiv.org/html/2508.06494v1#S3.SS2) | **一条可执行的漏收建议，交作者定点判定。** 官方 New 末条；08-08 是提交，08-11 是公告；[ICCV 书目](https://openaccess.thecvf.com/content/ICCV2025/html/Litman_LightSwitch_Multi-view_Relighting_with_Material-guided_Diffusion_ICCV_2025_paper.html)不是这次日期证据。完整题摘及 §3.2：固定分批会把跨视图一致性隔断、一次全视图注意力太贵；推理每个去噪步重新分批，改变不同视图共享上下文的机会，而非纯材料重打光领域适配。§4.4 比的是有无多视图及材料，未独立隔离逐去噪步重分批收益；§4.3 约 2 分钟为 8×A6000，1 卡约 14 分钟，§5 明示不保证物理正确。建议在 Ch24 的生成一致性问题下做标准审阅判断，暂不更改 54 项分母、不预采速度或 Books 整合。 |
| Cross #418 01854、#436 06025、#449 06287、#453 [06490](https://arxiv.org/abs/2508.06490v1) | 前三分别为扩散方程数值分析、泛函分析算子及域内图像分类，止于题名及领域，不因 diffusion/LG/AI 收录扩大；#453 实读题摘是图像逆问题的结构化非基础模型先验，不是 MoE 或生成基础模型机制。只判范围，不替这四项做全球首公开日验证。 |
| Replacement #454 2212.06605、#751 2508.05567 | 通用距离数据结构与函数型 SVM；目标位置题名及分类没有同日报设计、纠错或发布约束信号，不取邻版或正文。 |

本批精确停点：抽中 10 项不建议入池，1 项要作者定点处置，余下 740 个原始位置不经本轮抽检，不能以样本声称整榜逐项充分筛选。前次机构和原类停点保持，混元不查。

## Agent／World Model：三个标准证据与 owner 对照（2026-11-23 13:24 +08:00）

| 原件 | 独立证据与实际 owner 比较 |
| --- | --- |
| [Ego-Graph v1](https://arxiv.org/html/2508.05888v1#S3.SS3) | **标准证据通过，已有覆盖。** §§3.2–3.3 与 §5/Fig. 3：从语义和文本入口扩取一跳的工具关系，再按 query–tool 重排；六种合成人口上 micro CompleteRecall@10 为 91.85% 对重排 hybrid 的 89.26%。衡量标注集合是否齐全，不验证调用次序、参数可用性或行动权限；catalog/build 与标注人口一起限制外推。[Ch78 工具集合](../../../../../books/part-07-agent/78-tool-calling.md#工具检索需要表达集合依赖而不只是独立相关性)实际已有集合建模、schema/dependency expansion 回退，以及检索/执行分责；不用再写一跳配方。 |
| [LogicRAG v1](https://arxiv.org/html/2508.06105v1) | **标准证据通过，已有覆盖。** 方法区分每个问题的依赖和压缩的上下文；能拓扑排程不证明前置回答正确。Table 1 HotpotQA 的严格准确略低于 HippoRAG2（54.8 对 56.7），模型判准确方向相反；Table 4 在 2WikiMQA 的 9.83s/1,777.9 tokens 分别比 VanillaRAG 和 HippoRAG2 慢但比后者少 tokens，且明确不含离线建图。可比较两种图的生命周期，不能说无任何预处理或总成本更低。[Ch76 多跳计划](../../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持)已有依赖、前置偏差、被剪分支与来源验证，不把 DAG 加成新的事实权威。 |
| [World-model Novelty v1](https://arxiv.org/html/2508.06096v1#S4) | **标准证据通过，建议仅报告。** §III-B/C、§IV-C Tables I–III：对同训练人口拟合 latent 重构，把误差作为任务代价的一项，而非环境状态或概率区间。FleX 是颗粒、绳、布三类环境，每种方法跑五个场景并平均；不是五个环境。Table III 颗粒 CD 在权重 0.125 时 0.422，反而差于不加惩罚的 0.391；0.25 时 0.362，但绳的最佳受测点不同。较大权重压制任务信号是作者对曲线的解释，不是已隔离的因果机制。[Ch25 校准与控制](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout-只有经过校准才能进入控制)已经区分风险打分和覆盖、过保守反退、重观测和短 horizon；未校准重构信号是该判断的有限仿真实例，不建议再加一段，也不推真实执行资格。 |

只推进以上三项，不重复已审系列，不作 DAY/FINAL。

## 首批准入后的必要证据与 Books 邻接（2026-11-23 13:26 +08:00）

不重做准入或 GLM-4.5V 已核的定点 release；两篇只补独立的必要方法、主对照和真实 owner。

- [KnapFormer v1 §3–4](https://arxiv.org/html/2508.06001v1#S4)：**标准证据通过；建议仅报告固定 bag 对照。** 同一成本模型下按固定袋落位、在袋内切相同原序列，样本迁移与 attention 布局交换各计费；Table 1 联合图像视频的 32×H100、FLUX 12B、FSDP2 重算设置中，无 balancer 8.05s，g1n32 8.11s，g8n4 3.44s，只是合成流的实际 forward/backward + dummy loss，不含 optimizer；不同固定 bag 改变多个组成，不是各自收益或自动发现拓扑。实际 [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)已经写二次负载估计、实 kernel 校准、通信与纯重排分责；未隔离联合落位相对顺序式分桶／固定 SP 的增量，保作受测案例，不需为这一配置扩写。
- [SlimInfer v1 §§4–5](https://arxiv.org/html/2508.06447v1#S4)：**标准证据通过；Ch43 可交接窄机制，不预签。** 活跃集相对旧集稳定时沿用，变化大才发出 KV 换入换出；FFN/QKV 尝试覆盖 I/O。Table 4 LLaMA3.1-8B-Instruct、RTX 4090，32k 相对 Full KV 的 1.60×（无 async）和 1.88×（有 async）支持原型同方案下的局部增量，8k 为 1.00×/1.02×；非线上混合流。实际 [Ch43 Hybrid Block](../../../../../books/part-05-inference-system/43-prefill.md#hybrid-block让稀疏决策穿过后续算子)是未选 hidden states 旁路后保留，另有原生稀疏模型物理读取分责；[Ch45 物理驻留](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)已有按需缓存、提前提议与可见性责任。此作限定窗的差额是：上一层 post-attention 选择同一候选集合，既决定进入后续算子的 prompt hidden state，也为下一层运行时提供提前搬运依据；释放的 hidden state 与 CPU 中可换回的 KV 不是同一资产。若作者采用，归 Ch43，从 Ch45 引用物理账；保 full KV／更宽保留预算，不引入普适稀疏度、无损、并发或时延保证。未见实写，不签 POST。
- llama.cpp 两个关键差分的此前访问停点未变化：不重新取 #15226/#15238 或绕入口，不用作者转述冒充本席独立已读差分；release 时点与差分证据分开。

以上非 DAY／FINAL。

## 生成与编辑：四项标准证据（2026-11-23 13:27 +08:00）

| 精确版本 | 证据与边界 |
| --- | --- |
| [Bifrost-1 v1](https://arxiv.org/html/2508.05954v1#S3.SS2) | **标准证据通过，仅报告。** §§3.2、5.1、5.4：冻结理解/语言原参数，新增可训视觉支路做 mask 去填补，连续 patch latent 交给已适配的 FLUX ControlNet；视觉 token 是双向 attention 下的迭代解遮罩，并非文本式固定逐 token 因果 raster 生成。Table 1 图像 FID 51.20→25.77 但 IS 157.46→98.57，相对原 FLUX 不是同预算、不是归因给单个 bridge。Table 4 的 VLM 解码时间与扩散段另计，不能写成全系统节训或理解零干扰。 |
| [InstantEdit v1](https://arxiv.org/html/2508.06033v1#S4) | **标准证据通过，仅报告。** §§4–5：沿分段轨迹反演、复用中间 latent 及独立 guidance/结构条件，是多个部件共同改变；Table 1 PIE 的 4 次迭代设置 Ours 是 8 NFE、1.37s，InfEdit 是 4 NFE、0.80s，有区域保持和编辑对齐的局部收益，不能称同迭代即同算力或已更快。不同基座与区域指标各保比较边界。 |
| [NEP v1](https://arxiv.org/html/2508.06044v1#S2) | **标准证据通过，仅报告。** §§2–3：预训练支持任意位置顺序，区域编辑实际在给定 mask 内依 raster 顺序产出要回填的 token，未编辑 token 保留不承诺解码像素不变。MagicBrush 有 target，Emu Edit 没有 target 而拆区域匹配及源图保持，不能合并成通用保真；多轮与额外 refinement 仍付费，区域编辑不等自动定位。 |
| [SwiftVideo v1](https://arxiv.org/html/2508.06082v1#S4) | **标准结论成立；证据页需区分两个帧数。** §4 的 Wan2.1-FUN 1.3B、832×480 / 61 帧是 consistency/distribution 的**训练**配置；同节 Table 1 caption 明说 FVD 使用 64 帧，请修正[证据页](EVIDENCE.md#250806082)的单一「61 帧协议」表述。Table 2 分别比较连续时间一致性、分布和轨迹对齐；Table 1 4-step FVD 118.89 对 teacher 25-step 98.06 仍差，I2V subject/background 有局部反向，不能称已全面等质。OSV 为作者实现；训练和测评不证明等质量线上净省。保仅报告。 |

四项止于必要标准证据；未追加 Books、未改作者文件。

## 检索与 Agent：四项标准证据（2026-11-23 13:29 +08:00）

| 精确版本 | 证据与边界 |
| --- | --- |
| [Query-Aware GNN v1](https://arxiv.org/pdf/2508.05647v1) | **标准证据通过，仅报告。** §§3–4 的 chunk 图同时编码邻接与语义关系，先 dense 候选再以 query-aware 图分数重排。§6 pp.5–6 的 LPM、TED 与 HotpotQA 结果属于限定检索对照；LPM 带教学组织，TED 的相关时间片与人工构造多跳复杂度也使用原分段，不能把 Recall@5 当生成正确或通用强 hybrid 的优势。建图、监督重排、参数迁移均有成本。 |
| [WebWatcher v1](https://arxiv.org/html/2508.05748v1#S4) | **标准证据通过，仅报告。** §§2–4 多模态工具轨迹冷启与闭环学习；§4 Table 1 是 HLE-VL，BrowseComp-VL、LiveVQA、MMSearch、SimpleVQA 在 Table 2，不混结果。Table 2 WebWatcher-32B 的 MMSearch 55.3，而 SimpleVQA 52.6 并非该表全局最佳。直接作答、普通 RAG、Agent 联动比较包含模型/训练/工具等差别，不能单独归因于一次搜索、过滤或 RL；在线网页与外部工具可变，不从这组题签通用浏览能力。 |
| [MCTS-OPS v1](https://arxiv.org/html/2508.05995v1#S4) | **标准证据通过，仅报告。** §§3–4 的循环在可执行的数学优化题里对逐阶段候选打分，搜索加可选失败后修订。Table 1 的难题 50 道，执行成功 70% 不等达已知最优 10%；难题平均 token 171,915 对 Self-Refine 的 4,416。§4.4 的内部消融只对其配置，不能证明同预算最优；代码执行反馈、LLM 评分和已知最优三种权限不能合并。未执行任何程序。 |
| [低资源知识注入 v1](https://arxiv.org/html/2508.06178v1#S4) | **标准证据通过，仅报告。** §§III–IV、Figs.1–3，Llama-2 新闻 117 篇／468 问，文档 top-1 的 BM25 接近 oracle，切成 top-5 chunk 较差；含 QA 合成重述的优势可能受题型相近影响。七个域外 control 中把新闻检索也拼在无关问题前，分数下降是推理时上下文干扰，不能称 RAG 导致权重遗忘；CPT 不同 token 预算也不等相同在线成本。保新事实与无关能力双测，不据小语料改一般选型。 |

## 训练目标与评价：四项标准证据（2026-11-23 13:30 +08:00）

| 精确版本 | 证据与边界 |
| --- | --- |
| [Fleeting Memory v1](https://arxiv.org/html/2508.05803v1#S4) | **标准证据通过，仅报告。** §§3–4 在约 13.7M GPT2 式模型的 softmax 后修改注意力权重。Fig. 3：只衰退时 BabyLM 验证损失反升；留最近 5–10 token 的完好窗口才见反向。Fig. 4 的读时拟合与语言建模反向，Dundee 的 10M 条件 CI 跨零；配对 seed 与两语料不等全体人群。不能作为推理 KV 实际回收或放缩部署的证据。 |
| [Temporal Self-Rewarding v1](https://arxiv.org/html/2508.06026v1#S4) | **标准证据通过，仅报告。** 方法/Alg.1 固定初始 SFT 只提供候选负例，并非所有 rejected 固定来自过去；当前模型给两批排序，取分更低的负例。临时 DPO 模型的候选也须在同一当前评分下更高才换 chosen。Table 1 的 length-controlled win、原 win 与 judge 不能合并；迭代数更少不等同额生成、评分与训练计算，且模型自评不是外部真值，保受测对比。 |
| [Selective Reflection Distillation v1](https://arxiv.org/html/2508.06135v1#S3.SS2) | **标准证据通过，仅报告。** §3.2–3.3 从学生输出对参考的 ROUGE-L 与该学生输出的 CE 排序，按档累积进 KD；不是每轮重新估计难度，也不保证最难样本无价值。Table 1 的指令指标为 ROUGE-L 等受限对照；附 C 的 4×A100 样本筛选约 14 分钟，188/914 分钟是按 baseline 乘 0.6 再加筛选时间的计算，不能声明对应端到端精确实测。学生适配与样本少见，不是独立事实质量认证。 |
| [Convention Formation v1](https://arxiv.org/html/2508.06482v1#S6) | **标准证据通过，仅报告。** §§3、5–6：同一搭档历史内，重复所指可减少表述；Fig. 2 Gemma 六轮 42.1→31.0 是字符数，随着重复识别率提高但首轮有退步，评估 listener 是 GPT-4o-mini；Table 1 GPT-4o 判文档复述且 competence 包含平局，不当真人胜率。换搭档或历史丢失可能丢掉必要语义，不把短直接等同质量、费用或通用 Agent 协作保证。 |

## 多模态训练与输出：四项标准证据（2026-11-23 13:33 +08:00）

| 精确版本 | 证据与边界 |
| --- | --- |
| [Holodeck 2.0 v1](https://arxiv.org/html/2508.05899v1) | **标准证据通过，仅报告。** Holodeck 2.0 的对象生成与约束摆放分开，编辑可改局部对象/摆放。Evaluation Tables 1–2 是统一参数、选遮挡较少视角的渲染图；同资产布局消融对比 VLM 初始布局，60 对中汇总选择偏向完整布局 67.93%，另十题 placement editing 是另一项对照。并非每角度几何一致、全场景低延迟或可执行物理仿真的验证。 |
| [SIFThinker v1](https://arxiv.org/html/2508.06259v1) | **标准证据通过，仅报告。** Method 与 Experiments Tables 1/3：把逐步区域感知和后续修正变成推理的一部分，训练需区域标注及不同奖励。Qwen2.5-VL-7B 同底座，SAT-S 65.5→72.8、CV-Bench 73.0→75.9，不能跨 7B/8B 带着变化的基座混账；检测、短题空间感知与自动发现每次错因分开。区域证据只支撑所测视觉任务，不证明行为级空间安全和整体低成本。 |
| [M2IO-R1 v1](https://arxiv.org/html/2508.06328v1#S4) | **标准证据通过，仅报告。** §3–4 分开文本生成与从给定图文材料选图/定位，非从头生成图，也不接管正文事实验收。Table 1 GPT-4o 文本生成器下，拿相同文本角色比较 3B inserter，Arxiv Recall 84.2 对单次 80.1，但其 F1 68.4 低于单次 69.1；Web Overall 与 72B Base 都是 84.4。图文质量与耗费、候选检索来源/ranking、在线外部可用性各分开。 |
| [ECD 图表数据 v1](https://arxiv.org/html/2508.06492v1#S5) | **标准证据通过，仅报告。** §§3、5 分开相关数据/样式变化/QA 过滤；CharXiv Table 7 同 LLaVA-Next-Llama3-8B 的过滤消融 46.64→47.02，不让过滤独占整套收益。Table 4 的 CharXiv 在 20k 后不单调（48.90、47.84、48.26），ReachQA 的受测合成路径继续上升；不是数据越多任何外域都好，FID/熵也不单独证明图表事实正确。 |

## 表示、具身与文本报告：四项标准证据（2026-11-23 13:36 +08:00）

| 精确版本 | 证据与边界 |
| --- | --- |
| [Affordance-R1 v1](https://arxiv.org/html/2508.06206v1#S5) | **标准证据通过，仅报告。** §§4–5 的区域接地和类别/用途信号分开；Table 2 做跨语料的区域指标，§5.3 消融加识别奖励后较高空间重叠并不使每个命中指标都增，例如 P50 从 51.55 到 50.07（再加 Box-Num 是另一行）。动作语义/图像区域是感知输出，不是可执行动作、物理安全或域外通用控制证明。 |
| [ADPro v1](https://arxiv.org/html/2508.06266v1#S4) | **标准证据通过，仅报告。** §3 的局部起始候选和后续去噪约束分开；§4 Tables 1–4 比 RLBench 模拟成功、CALVIN key pose、RealWP 录制数据上的预测与另组抓取评估，不将 RealWP 预测改写成真机执行。Table 4 同 20 步瓶类 0.019→0.025 的局部时延反侧支持引导非免费；与 120 步相比的代价为另一预算点。受测场景收益不授权通用安全或实机闭环。 |
| [CLIPin v1](https://arxiv.org/html/2508.06434v1) | **标准证据通过，仅报告。** 方法 Fig.1 /(8)–(12) 共有中间 pre-projector（图文各自），对比与非对比分支仍有各自后续映射，不是取消 contrastive loss 或图文共享所有权重。Table 1 AUC/mAP 有受限收益，Table 2 迁往 ALBEF/BLIP 的 COCO ①反退；分类、跨嵌入对齐与生成不同，额外动量路径和训练费用仍须测。 |
| [GLM-4.5 文本技术报告 v1](https://arxiv.org/html/2508.06471v1#S3) | **标准证据通过，仅报告。** 原榜 New 为本窗正文，不是 GLM-4.5V 发布，也不把文本旧模型再发布。§3 的 Figures 5–7 是受控小模型试验：难度分阶段有效与 64K 输出限额一次到位有效是两个不同实验，后者从已适应长输出的 SFT 起步；代码损失聚合曲线只支持受测设置，不能把消融认作 355B 同规模或线上结果。当前官方仓只确认文本报告身份；作者账中的固定 Hub commit 本次工具 Cache miss，未拿当前 README 倒推首发，不重复制作旧发布日期链。 |

## 防御证据与评价资格：六项定点独立核验（2026-11-23 13:37 +08:00）

只取风险范围、评价结果、必要负例与现有 owner。未读可操作攻击示例、复现材料或受限附件；不提供安全评级。

| 精确版本 | 非操作核验与处置 |
| --- | --- |
| [Governed Multi-Agent Risk v1](https://arxiv.org/html/2508.05687v1) | **标准证据通过，仅报告。** §1.4 限定有配置、流程和环境治理权的组织系统，聚焦能力不足与协调失败；§4/Fig. 7 提议从组件证据、可控环境到有限试点，指出试点高人工监督可能掩盖实际依赖失效。框架不是干预有效性的对照，也不许可从阶段通过推真实生产风险覆盖。 |
| [AURA v1](https://arxiv.org/html/2508.06124v1) | **安全约束所涉必要证据通过，仅报告。** Results Fig. 5 和 Table 6 将逐步连贯性与情境安全分开，在平衡/不平衡评价中联合更有折中；中间步骤 F1 低于首尾，不能把输出终评合格当过程完整保证。只记分类误差和双维治理，不写如何绕过判定。 |
| [SDEval v1](https://arxiv.org/html/2508.06142v1) | **防御评价边界通过，仅报告。** §4 Tables 1–3 的安全判断人口与 Table 4 MMVet/MMBench 的准确率分账；Table 3 只展示 InternVL-Chat-V1.5 的这一切片。不同输入分布下标签比例改变不等已证明训练泄漏、攻击适配或普遍排名；只留评测集版本、输入族与评分器共同绑定的结论。 |
| [In-Training Defenses v1](https://arxiv.org/html/2508.06249v1) | **防御必要证据通过，给 Ch72 窄差额意见。** 从 Table 1 和良性任务/局限段看，限制偏离基线可能妨碍需要不同输出的良性任务；缓解安全退化同时保住部分效用仍可伴连贯度退化。其安全率分母和连贯性分类受少量题与 GPT-4o-mini 评分门限约束，不能互替、不能外推安全承诺。实读 [Ch72 safety repair](../../../../../books/part-06-ai-infrastructure/72-security.md#fine-tuning-safety-repair-需要定位-update-signal而非只看领域标签)已经有独立安全/效用门与表达误伤；明确把「回答仍连贯」从「任务确有学会／安全改善」分出是可交接的验收差额。无实际 PRE/POST，不录任何诱因、设置或恢复失效步骤。 |
| [Benign Prompts 评价 v1](https://arxiv.org/html/2508.06361v1) | **标准证据通过，仅报告。** §§3、5 的方向指标与答复差异是两种不同代理，难度上升时后者变大，前者在不同模型甚至异向。低难度回答不是真实内部信念，整体能力变化可解释部分现象；只当输入层不一致和校准审计线索，不认定有隐藏意图，不采用有害生成。 |
| [GRIN Unlearning v1](https://arxiv.org/html/2508.06467v1) | **仅核良性 TOFU 及 retain 对照；已有覆盖。** §4.2 Table 1 不同 forget／retain／真实作者／World Facts 分母，按响应变化代理遗忘；对照中仍有辅助效用项目其它方法更优，不能据平均或输出下降证实际删除。实读 [Ch72 Unlearning Release](../../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-release-要测试跨语言迁移可逆性与未知-trigger-family)，已要求跨语言留出、可逆性与保留任务独立门，不把定向更新结果升级为删除保证。未取其它风险基准内容。 |

## llama.cpp 独立停点与本轮交接（2026-11-23 13:38 +08:00）

- 在原有 b6124/b6133/b6134 的发布日期正控上，新读 [b6128](https://github.com/ggml-org/llama.cpp/releases/tag/b6128) 08-11 10:16，说明是 debug 日志，维持排除；[b6129](https://github.com/ggml-org/llama.cpp/releases/tag/b6129) 08-11 11:28，release 标题与说明确认 all-sequence 清理修正及跨 stream 遍历。该层足以核发布事实，但不证明每个物理分片回收语义、普通路径不受影响或任何设备回归。
- b6131/b6132 的官方 release 这次为 Cache miss；先前官方 #15226/#15238 Files 均为 Internal Error，未再试或换入口，其他作者差分也未冒充独立实查。若作者按合同要保具体执行分支，定点提供该版本可正常访问的官方差分，或交独立复核可验证来源的当窗差分存档；否则收窄为实际可证的版本事实，再定 Books，不把整族写成已闭合。
- 实读 [Ch45 生命周期](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) 和读取不变量：owner 已区分请求引用、逻辑地址、物理页、最后读者与在途操作。Release 所证是跨分片范围的一项修复例子，尚未独立证明实现层窄差额，不能签整合。

本轮停点：实际日报仍 54 项，作者侧 44 标准／10 深入，Books 为 38 仅报告／6 已有／10 暂缓、0 实际整合。合并当日独立回执和本席各批，53 项有具名独立必要域记录（不等全部纠正／Books 完成），llama.cpp 仅部分证据。LightSwitch 尚未进入这 54 项：作者须定点核准入。SPS/Crisp 已闭；请处理 Topic Over Source 的旧版对照归因、Reset Replay 参数 reset 的分账、SwiftVideo 帧数用途，并同步 22 条行政撤回处置口径。DP-LLM 等实际 PRE，其他书稿判断继续由其 owner 决定；本轮无任何 Books POST。历史来源保留按先前精确停点，混元不查，不用 Catchup，不绕限制。尚未授权或支持 DAY／FINAL；只写本回执。


## 08-12 补差闭环：独立部分签收（2026-11-23 14:24 +08:00）

只核 2025-08-11 BJT 当窗的实际补差。沿用既有 53 项必要域回执，不重读；本轮不签任何 Books POST 或 DAY。

### 三处更正、撤回与新增标准证据

- **Topic Over Source、Reset Replay、SwiftVideo：三处关单。** 回读 [实际日报](../../12/README.md) 与 [作者证据](EVIDENCE.md)：Topic 已把主题/来源同算法换轴归到 v2 RegMix/Temperature，v3 只新增 PerfRe/DoReMi 和 3.3B RegMix；1.3B 均值不能掩去 45.47→44.96 的分项反侧。Reset 已将旧策略样本混入、周期参数重置、偏好/SFT 联合目标分别计；同为 8K 不等其余条件等同，高复用退化不外推。SwiftVideo 的训练 61 帧、Table 1 FVD 64 帧和 VBench 已分账，维持仅报告。三处只是本轮文字和证据修复，不改变原 Books 等级。
- **22 条行政撤回：资格层闭合。** 重算独立存档 `/tmp/asd-0812-hume-cs.html`（SHA-256 `65878937167d60f6a023d8b43c3daa3e27485884d763a1c92a6d8e037c6015b0`）的逐位置 admin note：528、529、530、532、534、538、539、540、541、542、543、544、547、551、554、555、559、560、561、562、564、565，与 [实际来源附件](SOURCES.md#22-条行政撤回) 一致。全组仍含在原榜 298 Replacement，不入候选、不评分；#543 是精确版样本，不代表 22 次逐稿读取。不从撤回原因推内容分类，不取正文。
- **LightSwitch：标准通过，5 分，维持仅报告。** 原榜 New #417 和实际 [证据](EVIDENCE.md#250806494) 相合；[v1 §3.2/Fig. 3](https://arxiv.org/html/2508.06494v1#S3.SS2) 的两个多视图模块均逐去噪步改变分组，同一步只在组内交互。§4 Tables 1–4 没有隔离重分组相对固定分组的独立收益（Table 4 比较去材质或改单视图）；不能签全视图注意等价、所有视图对必然相遇、物理保证或系统净加速。实读 [Ch24 现文](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#相机控制从条件支持走向几何消费者) 的生成与几何消费边界后，无需把该局部编排写成长期机制。

### llama.cpp 两份本地补丁：有限静态证据通过

- **#15226，b6129（11:28:32Z）。** `/tmp/daily-20250812/pr-15226.patch` 4340 bytes，SHA-256 `d2ebb5315d01a10d773fcda94042088499e20c14cc4b55f1138d4664f09b57bf`。独立读 `src/llama-kv-cache-unified.cpp` 两次 `seq_rm` 改动：最终通配按物理 stream 枚举，指定序列仍走自身映射，仍有位置过滤；有新空槽早于现有搜索起点时才调整该 stream 的起点。不证明底层内存释放、并发安全、取消或性能改善；[Ch45 生命周期](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) 已覆盖逻辑/物理及所有权边界，本补丁作为版本案例即可。
- **#15238，b6131（13:06:52Z）。** `/tmp/daily-20250812/pr-15238.patch` 4234519 bytes，SHA-256 `f4831b97c617458a33ef65dcb6b73735ac29da7d7d42011a164a50a79ff14391`。独立读 `common/chat.cpp` 与 `tools/server/server.cpp` 指定片段：未传值沿用配置，合法请求值覆盖本次响应提取/序列化，流式兼容路径使用解析后的有效值；未知字符串由解析拒绝，不据此推 HTTP 状态。是响应投影而非生成能力变化；Ch42 下仅作版本接口事实，不主张新书稿。
- 两个 SHA 与 [本地交接](EVIDENCE.md#llamacpp-本地原件交接) 一致，并实际核了本地 Release HTML 中的时间、PR 和合入锚：b6129 `228f724d9ce6c56e8cec75bfdabab4dd013def7f`，b6131 `53d0a1265826f40c5dbc01d06aeab9e14fcbd69b`；它们不是补丁序列的提交，SHA 验同一字节而非签名。用已保存原件闭合这两个精确片段，不重发 GitHub 请求，不应用补丁、不运行、不签设备结果或其他版本的实现层，也不把先前 Files 错误记成成功。

### DP-LLM 独立 PRE：窄范围通过

- 实读 [实际拟稿](DP_LLM_PRE_20261123.md) 与 [Ch49 两侧](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#多精度视图共享存储不共享自动验收资格)。可据此由主会话授权作者只在 `SF-2026-ARXIV-2606-23419` 段后、下一小节「变换与 Scale 范围不能独立于共享轴选择」前加一段及对应来历记录。当前段是按 input-channel 在线选择读取位片；拟稿只补基于层输入、对某层本次 decode 调用选择整层 h/l 档的控制条件。不是动态 scale，不另写格式或 TRT-LLM 集成，不传播到 Ch43/Ch45 或其他位置。
- 写时把「估计输出差」明确成「估计高低档局部输出差的大小（范数）」，并点明最高档父权重仍须驻留，估计器/矩阵、额外读位片或 gather、同步以及未隐藏的等待分账。[v1 §§4–5](https://arxiv.org/html/2508.06041v1#S4) 支持离线在内存约束下按层定目标、用差值分位数定阈值，在线估计器判档；异步仅有资格的分支可用较早残差代理，不是消除依赖。§6.2 Table 6 的固定有效位宽对照只量 selector 增量，不能与相对 FP16 的对照混为净收益，不保证服务、质量或尾延迟。失配或无净收益时回到已验证的固定精度和算子。仅签该 PRE，不是授权、写入、实现验收或 POST。

### 日级部分签收

实际候选表复算 55 = 53 arXiv + 2 机构，45 标准／10 深入；Books 处置 39 仅报告／6 已有覆盖／10 暂缓、0 实际整合。合并既有 53 项具名必要域、此次 LightSwitch 和 llama.cpp 两个限定静态片段，55 项均有具名的独立必要域记录；并不表示每项所有主张均验证。日报 §5/§6 仍写待复核，留作者同步上述状态。Google Research pubs、Z.ai Research、MiniMax 的精确历史停点延续；此轮不重试，不将其或停查的混元写成覆盖，没有使用 Catchup。剩余 Books 暂缓保持原交接；DP-LLM 由主会话协调作者，写后另验。未签 DAY／FINAL。

## 08-12 Ch49 独立 POST 与日级收口复核（2026-11-23 15:04 +08:00）

只核 2025-08-11 BJT。当次重读根合同；复用本日具名必要域，不重复取证或重扫 55 项正文。Hume 非日报或本段 Books 作者。

### DP-LLM Ch49 独立 POST：通过

实读 [Ch49 写后段及前后](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#多精度视图共享存储不共享自动验收资格) 与 [Review notes](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#review-notes)，对照 [独立 PRE](#dp-llm-独立-pre窄范围通过) 及 [精确 v1 §§4–5、§6.2 Tables 5–6](https://arxiv.org/html/2508.06041v1#S4)。正文只有一个 family 标记，位于 `SF-2026-ARXIV-2606-23419` 按 input-channel 读位片的段后、下一小节 Scale/共享轴之前；章末只有一个对应出处，日期、版本、采用边界与正文一致。无跨章传播。

两项 PRE 修改均确实落盘：离线先定受内存约束的每层最高精度和平均位宽，再按局部输出差范数的分位数定阈值；在线通过层输入估计差范数，整层每次 decode 选 h/l，而不是逐通道或动态 scale。高档父权重仍驻留，校准、打包、估计器计算及驻留、额外读取／gather、同步和等待均计费。早期残差限可交叠分支；失配回固定已验路径。同有效位宽相对无 selector 的增量和相对 FP16 的 TPOT 没有拼账。不写 TRT-LLM 实装、生产净收益或质量／尾延迟保证。**无需修改书稿机制正文；作者可将 Review notes 的历史“待非写者”替换为本 POST 链接。**

### 全 55 项最终处置：通过

从 [日报 §3](../../12/README.md#3-候选与判断) 逐行核 55 个唯一原件链接，与 §4 的 55 个小标题及 [证据](EVIDENCE.md) 的 55 个必要域段一一相合；53 arXiv＋2 机构均对到 [首批](CALIBRATION.md#主会话独立校准)、[主会话五项](INDEPENDENT_20261122_EVAL.md) 或本席具名回执。55 项日期均为 08-11；44 标准／11 深入（DP-LLM 由标准补到深入，不重评分）。实报 Books 为 **47 仅报告／7 已有覆盖／1 已整合且 POST 通过**，无暂缓。7 处实核具体承载内容：Ch36 的有界 pool 与 SP、Ch56 的目标分账和未来 KV 生命周期（两处）、Ch78 的集合依赖、Ch76 的多跳证据、Ch66 的校准与放行、Ch72 的遗忘验收。以已变材料的证据与 Books 交接为准：两个 llama.cpp 指定静态片段，其余只保正式发布事实；没有扩大到其他实现、运行或设备。不重读已核的原论文或风险操作。

### 日级：待两处覆盖表述同步，未签 DAY

[§2](../../12/README.md#2-来源覆盖) 的 14 个日频槽、实际触发及 [§5](../../12/README.md#5-缺口与下一步) 三个机构目录缺口均读回。Google Research pubs、Z.ai Research、MiniMax 已在可用入口终止：只有当日可定位的官方历史目录或具名带日期的原件才重开相应项，不支持无遗漏或未披露机制。混元继续完全停查；Seed 两个已读英文子流不代表所有作者条目。本次没有重试 denial 或限流，没有 Catchup，也没有需要继续请求的原件；但实报还有两处已知边界未写入，按 Report 合同 §3.2/§3.5 不把附件证据冒充正式覆盖声明：

1. **`SRC-ARXIV` 行及 §5：** 将「不声称全学科召回」具体化为「已查完整 08-11 总 CS 榜及 12 类有界探针；原类历史切片仅另恢复 `cs.PF` 的 08-11 段，1 条 2508.01694 为传统密码系统，与本项目无关；其余 11 个主线类未恢复精确当日原类切片，不据总 CS 断言各原类完整覆盖。仅精确 08-11 原类档案或具名主线新证重开相应范围。」连 [独立原类实核](#原类时点和具名分层)。不新增候选或访问请求。
2. **`SRC-OPENREVIEW` 行及 §5：** 写明「触发稿已做作者原件/精确版本判断；Hume 的 Rank1 `Pg0PAvbhGv` forum 出现浏览验证后停止，论坛具体公开日未核。邻版 arXiv 只支持本次不另计的判断，不代 forum 日期；只有按正常方式取得原论坛记录或官方带日期的出版记录且足以改变归属时才重开。无需重试，不影响其他版本。」连 [先前实际停点](#2-日频与按需的实际边界)；不把作者另查 PDF 写成 Hume 论坛访问成功。

作者同时用本 POST 同步日报 §1/§3/§4/§5/§6 的旧待验字样（§6 保持 DAY 未签直到回读），以及证据中的旧状态链接；无需改分母、Books 判断或正文。待上述两条正式边界实际保存，只回读相关行即可签 DAY，不重核已经闭合的部分。本回执不签 FINAL。

## 08-12 独立 DAY：通过（2026-11-23 15:19 +08:00）

非日报／书稿作者 Hume 签收 2025-08-11 BJT。本次只实读修订后 [§2](../../12/README.md#2-来源覆盖)、[§5](../../12/README.md#5-缺口与下一步) 和 [§6](../../12/README.md#6-复核) 的同步状态，不重审已签内容。先前 [两处修复要求](#日级待两处覆盖表述同步未签-day) 均实际闭合：

- `SRC-ARXIV` 与 §5 显式区分完整总 CS 榜、有界 12 类探针及独立原类档案：仅另恢复 `cs.PF` 的 08-11 段（2508.01694 范围外）；其余 11 类原类切片未恢复，不记完整覆盖。仅有确切当日原类档案或具名主线新证才局部重开。
- `SRC-OPENREVIEW` 与 §5 如实记 Rank1 `Pg0PAvbhGv` forum 遇浏览验证后停止、论坛公开日未核。邻版 arXiv 支持本次不重计，不代论坛日期；有正常可用、可能改变归属的官方新证才重开。未重试，不影响其它稿件。

合并既有独立准入、分层抽检、55 项必要域和最终处置、DP-LLM 实际 POST，无剩余可执行当窗工作。三项机构历史缺片及用户停查继续隔离，不计入正面覆盖或证据。55 项的 Books 终态为 47 仅报告、7 已覆盖、1 实际整合且独立 POST 通过；没有暂缓。**独立 DAY 通过，可据此由作者将日报写为完成／通过并更新其索引。** 本席未改日报，不冒充作者终稿保存或 FINAL；不访问混元、不绕限制、不用 Catchup。
