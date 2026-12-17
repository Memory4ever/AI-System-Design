# 2023-08-11：发现和初筛

北京时间来源窗 2023-08-10，对应 UTC `[2023-08-09T16:00:00Z,2023-08-10T16:00:00Z)`。实际回读 [原始 CS 页面](https://web.archive.org/web/20230810021829id_/https://arxiv.org/list/cs/new)和[第二回放](https://web.archive.org/web/20230810010630id_/https://arxiv.org/list/cs/new)，三段标题均标 08-10，New #1–313、Cross #314–348、Replacement #349–517。较早的 00:31:25Z 与 00:33:07Z 仍显示前一批，不能以快照时间替代公告日期。不用 Catchup，不把列表原始命中当候选。

## 首批题摘

先按语言模型与学习、通用多模态/生成、Agent/评估、系统执行四方向收窄：语言、训练和提示切片为 cs.CL/LG/AI；多模态、音视频和开放操作为 cs.CV/RO；工具、评价/检索为 cs.IR/MA；推理/通信资源为 cs.DC/AR/PL/OS/PF。下表保留当时读完整题摘后的首拟条件，校准结果见下。

| 原榜 | 作为首拟的增量及约束 |
| --- | --- |
| #68 [Shepherd](https://arxiv.org/abs/2308.04592v1) | 按社区与人工反馈单独训练评语模型，比较人评偏好与 GPT-4 裁判；下一步核反馈任务定义、选样与实际修订效果，不能把好评语当最终答案可靠。 |
| #69 [Quantization Aware Factorization](https://arxiv.org/abs/2308.04595v1) | 张量因子在指定网格中直接优化，而不是先分解再取整；核相同位宽/因子秩和是否真的使用量化 kernel。 |
| #85 [Staged Speculative Decoding](https://arxiv.org/abs/2308.04623v1) | 小批用候选树并把草稿本身分级；发现 [ES-FoMO 早稿](https://openreview.net/pdf?id=RKHF3VYjLK)，先核公开时钟和大模型/小模型两级、实验差额；不先算首次。 |
| #142 [JEN-1](https://arxiv.org/abs/2308.04729v1) | 用不同条件与掩码共享生成、补全和续写的训练接口；核统一方式与计算成本，不把音质具名就泛化到任意音频。 |
| #189 [CLEVA](https://arxiv.org/abs/2308.04813v1) | 轮次抽取新子集缓解公开题污染，却会改变跨轮可比分布；核评估协议和实证分母而不收榜单。 |
| #256 [x-LLaMA](https://arxiv.org/abs/2308.04948v1) | 对比多语目标侧监督与英文适配，核任务、语言与数据量，区分分数变化和参数内部语义对齐。 |
| #281 [Diffusion Error Propagation](https://arxiv.org/abs/2308.05021v1) | 从正反过程分布错配得到训练约束，核推导假设、有无随时间的对照及训练额外开销。 |
| #310 [LayoutLLM-T2I](https://arxiv.org/abs/2308.05095v1) | 把用词提示拆出可观察的布局，再把布局交给细粒度 diffusion；需核布局对照、自动规划错时的失败压力。 |

## 排除样本、定点补查

#86 的客服余弦代理尚不证明评价效度；#195 有考试综合分数但未见权重对排名的必要消融，#254 有适配接口但未见可比性新反证；#149 只保留防御性测试范围与非操作性的风险判断，不补自动化攻击或漏洞复现；#113 #130 属既有模型用于特定科学问答或医学考试。优先差分 #381/#387（只核防御证据/边界）、#406、#466、#472 RetNet、#496/#514，后两项只复查版本差额，不重计前日 v1。

机构：两页 [Google Research 月档](https://research.google/blog/2023/08/)夹在 08-09 与 08-15；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)的日期夹点为 08-04 与 08-19，只支持当前返回列表，不代替历史独立论文发现。[Make-An-Animation](https://ai.meta.com/research/publications/make-an-animation-large-scale-text-conditional-3d-human-motion-generation/)由作者机构标 08-10；与关联论文或其它制品确认时间及增量。Anthropic [News](https://www.anthropic.com/news?subjects=alignment)的当前历史段是 08-09 与 08-15 相邻，仍需 Research/同期档案的有界核查。其它入口见当日 §2。

## 首批校准与确版日期

作者写入前的独立准入回合：七项首发准入，#85 早稿去重，#406 只收 v2 增量；复核三组代表排除（评价代理、领域改用、防御证据边界），不签整日。作者确版证据在当日 §3/4。身份同时核原榜、arXiv 历史和同一 DOI：以下 v1 的 DataCite 注册方 `arxiv.content`、状态 `findable`，`registered` 是最晚界，不是官方实际时钟。各唯一 v1 提交按公告日程的最早界都是 `2023-08-10T00:00:00Z`；整个联合区间落北京 08-10。下表 `registered` 日期均为 2023-08-10 UTC，提交保留原始时刻。

| 榜号和同一 DOI | arXiv v1 提交（UTC） | registered（UTC 时刻） | 本次处置 |
| --- | --- | --- | --- |
| #68 [2308.04592](https://api.datacite.org/dois/10.48550/arXiv.2308.04592) | 2023-08-08 21:23:23Z | 01:04:46.000Z | 标准，评语与修订分母 |
| #69 [2308.04595](https://api.datacite.org/dois/10.48550/arXiv.2308.04595) | 2023-08-08 21:38:02Z | 01:04:50.000Z | 标准，联合分解和网格 |
| #85 [2308.04623](https://api.datacite.org/dois/10.48550/arXiv.2308.04623) | 2023-08-08 23:29:55Z | 01:05:29.000Z | 首发去重，见下 |
| #142 [2308.04729](https://api.datacite.org/dois/10.48550/arXiv.2308.04729) | 2023-08-09 06:27:24Z | 01:07:55.000Z | 标准，多任务条件 |
| #189 [2308.04813](https://api.datacite.org/dois/10.48550/arXiv.2308.04813) | 2023-08-09 09:11:31Z | 01:09:51.000Z | 标准，轮换评测的限制 |
| #256 [2308.04948](https://api.datacite.org/dois/10.48550/arXiv.2308.04948) | 2023-08-09 13:32:06Z | 01:12:54.000Z | 标准，目标侧监督 |
| #281 [2308.05021](https://api.datacite.org/dois/10.48550/arXiv.2308.05021) | 2023-08-09 15:31:17Z | 01:14:33.000Z | 深入，式 11–13 与实验边界 |
| #310 [2308.05095](https://api.datacite.org/dois/10.48550/arXiv.2308.05095) | 2023-08-09 17:45:04Z | 01:16:14.000Z | 标准，布局与渲染分拆 |

## 具名差额

- #85 Staged Speculation：[ICML 07-29 研讨会](https://icml.cc/virtual/2023/workshop/21479)的同名同作者 [OpenReview 前稿](https://openreview.net/pdf?id=RKHF3VYjLK)已有候选树、两级草稿、同一 GPT-2 组合及 HumanEval 3.16×；对照 [arXiv v1](https://arxiv.org/pdf/2308.04623v1)没有足以重开的新机制/主对照。不把节目日期写作 OpenReview 上传日。
- #406 EcoOptiGen：原榜 Replacement，唯一可配的 [v2 版本历史](https://arxiv.org/abs/2303.04673v2)提交 08-08 18:04:11Z；用 Replacement 当批日期，不用 v1 DOI 的三月登记证明 v2。v2 §4.5/图 4 新增 ChatGPT 型号选择对照，计分从任一输出正确改为多数票正确；§3 的原框架不重计。
- #466 Prior Adaptation v2→v3、#496 Text-to-SQL v2→v3、#514 Cumulative Reasoning v1→v2：定点比正文差分，未见足以重开核心命题的变化。初筛对 #472 RetNet v3→v4 的排除已被[确版公式与旧代码](../../11/README.md#retnet-v4-正文式-7-纠错)推翻，作为文档纠错收入本窗。#381/#387 只保留防御证据边界，不将修订计新机制。
- #86 的余弦指标不等效度；#195 未隔离加权对排名的影响；#254 是接口适配而非评测可比性反证；#113/#130 仍属范围排除；#149 不把风险用例当作本项目新机制。
- Meta [Make-An-Animation v1](https://arxiv.org/abs/2305.09662v1)已有相同机制，五月公开；不以机构页的 08-10 日期重计。

## 来源停止点

- 2026-12-16 北京时间 10:45 批：OpenAI [产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)实读 08-03→08-09→08-21，而 08-09 是权限开放，08-03 没有可采用模型研究差额；RSS 路径未取到同期正文，Research 里程碑不等完整目录。此处停止产品分支，Research 仍打开。
- Anthropic News 实读 08-09 和 08-15 之间的历史段；具名 [influence functions](https://www.anthropic.com/research/influence-functions)原件标 08-08，当前 Research 首页未取到同期连续目录。此处停止 News 分支，Research 继续等有日期的档案。
- Qwen 初代仓里程碑已读 08-03/08-21；按 UTC 窗的 GitHub commits API 返回限流，不能据此关掉工件分支。余 §2 入口按日报状态继续；不访问暂停的混元。

## Cross 主题续查

- 2026-12-16 北京时间作者续核：本日 CS 原件 Cross #314–348 浏览 35 个题名；对 #332/#334/#343/#345/#347 回读完整题摘。#332 [GLM reparametrizing gradient flow v1](https://arxiv.org/abs/2308.04921v1) 以模型参数化连到隐式正则和收敛前提，不把连续梯度流外推离散 Adam 或深网络，建议 `2+1+2=5`，考察 §2–3 的损失、link、初始化及边界。#343 [AudioSep v1](https://arxiv.org/html/2308.05037v1) 用自然语言查询给条件分离器指定混合音中应保留的声音，可对比闭集任务与持出数据；建议 `2+2+2=6`，核 §III/V-C/V-D 的训练重合、域内外、音频信号代价及文字匹配失败。两项不因模型规模或摘要主张入选，先等独立准入，不先写 Books。#334 以已有模型为阅读/眼动预测的领域输入；#345 是特定标注域的误差定位；#347 的球箱模型题摘没有 LLM 资源/时间或服务实现，均不收。没有扩读明确范围外条目。
- [OpenAI RSS](https://openai.com/news/rss.xml)本次确实取得 XML，解析 1,470 个 `pubDate` 并换算北京时间；08-07 至 08-13 无条目，两侧为 08-01 15:00 研讨会、08-15 15:00 内容审核。停止这份索引与此前产品日志的当窗筛选；只有同日可日期化技术原件或确定的旧 Research 档会改变结果。Qwen 的日期查询另核 [主分支 HTML](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-09T16%3A00%3A00Z&until=2023-08-10T16%3A00%3A00Z)，未取得可用差分；`commits` 精确窗口和截至窗尾的分页替代均限流，不从不可达结果推出无变更。

## 08-11 有界来源复查

2026-12-16 北京时间，仍用 UTC `[2023-08-09T16:00:00Z, 2023-08-10T16:00:00Z)`；以下取代对应旧停点，不重开已关闭的首批项。

- **Anthropic / Google**：Anthropic 的现行 News 夹点不变；直接查询 [News 日期参数](https://www.anthropic.com/news?before=2023-08-11)未给可验证的同期 Research 分页。Research 精确 CDX 返回 HTTP 200 空数组，子路径窗口和 Availability 近邻请求超时，不能据此断言没有可恢复的站史。Google Research 的 [月档第 2 页](https://research.google/blog/2023/08/?page=2)与 [DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)回读仍只给旧记录中的夹窗；[Google Pubs 年份参数](https://research.google/pubs/?year=2023)未暴露可证 08-10 的公告切片，Pubs 精确 CDX 为空。两家分别等可定日的同期目录或具名原件；不以站点题名、论文提交或机构归属签发布日期。
- **FAIR / Seed**：[FAIR 公开出版第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)实读日期及对应链接，08-10 是 Make-An-Animation，下一日期是 08-06；沿用五月 [v1](https://arxiv.org/abs/2305.09662v1) 去重。限当前出版切片。[Seed 2023 目录](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0) SSR 实得 `total=11,has_more=false`，出版字段换算后为 06-13 与 08-28 夹住当日；研究目录之外的具名 #343 有 ByteDance SAMI 作者，已按论文与项目页合并，不当 Seed 官方产品发布，也不从目录无收录推出机构零成果。
- **Qwen**：REST 仍 403 限流；用 [初代仓 main](https://github.com/QwenLM/Qwen/tree/main)的实际 Git 提交历史，`git log --since-as-filter=2023-08-09T16:00:00Z --until=2023-08-10T15:59:59Z` 得 19 条（8 个合并、11 个非合并），两侧 `eea5627`、次日 `8a05d38` 等。同窗合并按第一父分辨：[\#151](https://github.com/QwenLM/Qwen/commit/c5cb874c085e25ce75ff28e3ac33499a8e482ecc) 与 [\#155](https://github.com/QwenLM/Qwen/commit/d720a6515a86f092ea11cf1f80f8eb8228f9ebc3) 是同一 LangChain notebook 的两次更新；确有额外通用本地执行能力，非纯文字，已有调工具逻辑未形成新的授权/隔离机制。只留防御性边界：示例不能证明获得授权或隔离，未运行，不收操作、触发或复现内容。[\#163](https://github.com/QwenLM/Qwen/commit/6baf48a679d1621c5346f7f5d7cf11832dbca402)改 demo 的默认监听、可选本地权重与 CPU 加载，移除了原 demo 的独立 revision 选项；说明引用的依赖文件到次日 `8a05d38` 才在主线新增，不把静态合并当新模型、固定版本或可运行发布。[\#157](https://github.com/QwenLM/Qwen/commit/867879545f333e0430c30bb0117ccc0a06d07345)及余项为 README、FAQ 或问题模板，未见新机制。Ch78 的提案/授权/执行拆分已存在；不改书。这里关闭主分支样本，不外推整个 Qwen 站点。
- **DeepSeek / Moonshot / Z.ai**：DeepSeek 按创建排序的组织 API 403；现存 [组织仓列表](https://github.com/orgs/deepseek-ai/repositories?type=all&sort=oldest)没有可枚举同期创建时间，不用于零命中。以同期作者技术发布/工件恢复。实取 [Moonshot 旧站 master](https://github.com/MoonshotAI/moonshotai.github.io/tree/master) 历史，首条 `0ea53f2` 是 10-23，目标窗为零；这不证明旧域从未部署。实取 [ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/tree/main)历史，窗内零提交，07-31 的 `80602dc` 与 08-25 的 `a4b197f` 夹住；只关闭这条分支，不用它代替 Research 或全部 GLM 作者稿。
- **百度**：用于现行 ERNIE 的 `release/v1.5` 首条在 2025 年，不是 ERNIE-3.5；[legacy/develop](https://github.com/PaddlePaddle/ERNIE/tree/legacy/develop)头停在 2022-05-19，不能代 2023。实取 [PaddleNLP develop](https://github.com/PaddlePaddle/PaddleNLP/tree/develop)目标窗 7 条：ERNIE-3.5-SE 直接命中 [\#6675](https://github.com/PaddlePaddle/PaddleNLP/commit/f59274ac8f0e4789545d15b6ab8bb09d00b99910)，移除 Trainer 额外错位评测分支，沿用对齐 labels；不写成模型结构或性能结果。[\#6678](https://github.com/PaddlePaddle/PaddleNLP/commit/8398a5f74ae29d0b854ffa0e75cec1038bc91de6)默认合并 LoRA/prefix 的 TP 保存分片，不是将 adapter 合进基座，改变保存合同但未验证重载或公开发布；[\#6673](https://github.com/PaddlePaddle/PaddleNLP/commit/40bbcb797e4c63b5ddd667f6f47f35c73165b866)是初始化计时，时间差的秒量直接标成 ms，且同步成本未独立隔离，不能当 NCCL 性能。其它四项是 OPT 接入、扩散目录搬移、ChatGLM2 prefix 修正与 packed/benchmark 字段修正，不记作 ERNIE 新模型。需有同期 ERNIE 的公开工件或发布正文，才重开发布日期与兼容范围。
- **CDX 原件范围**：使用 `from=20230809160000&to=20230810155959&filter=statuscode:200&output=json`，Anthropic Research、Google Pubs、Meta Research、Moonshot 根、Kimi Blog、Z.ai Research、Seed 目录、ERNIE Research、MiniMax 中英文博客十个精确入口实得 HTTP 200 `[]`。只证明没有取到这些 URL 的同窗回放；MiniMax 两个历史 Blog 入口均停于此，以可定日旧档或官方工件重开。同类机构结论不由空数组互相外推。混元维持暂停，未访问。

## 08-11 新增具名核验

- **原榜范围**：重解析两份 CS 回放，均为 313 New、35 Cross、169 Replacement，ID 顺序、栏目标题一致；本次下载的两份正文同字节，不把它们冒充两个独立证源。New 辅筛按多模态条件/训练负对照、压缩与执行、语言工具/检索；DC/AR/OS/PF/PL 子主题分别有 6/2/0/0/2 个带当类标签的 CS New，均按内容而非标签计候选。[stat.ML 08-11 近邻回放](https://web.archive.org/web/20230811104404id_/https://arxiv.org/list/stat.ML/recent)实际有完整 Thu 08-10 组 7 条、下一组 Wed 08-09；#297 重复，理论核检见下，额外抗体/地下能源留在暂缓应用范围。独立 DC/CV 的 Availability 近邻分别为 08-09/08-11，不算当日分类整组；实际有底的覆盖仍是 CS 主题与 stat.ML 目标组。无 Catchup。
- **日期**：直接原榜 New #25/#56/#100/#151/#153/#197/#219、Cross #332/#343，计的是 Thu 08-10 北京日，而不是提交日期。精确 DataCite DOI 的 `registered`（2023-08-10 UTC）依次是 01:01:52、01:03:48、01:06:16、01:08:29、01:08:33、01:10:11、01:11:08、01:12:17、01:14:55，均为 `arxiv.content/findable`。这组用于身份旁证，不拿 #25 较早提交的最早可能界替代实际 New 栏，也不证明各论文全球首公开。#332 v1 提交 08-09T12:39:04Z，#343 v1 为 08-09T16:09:44Z；对后者有更早内容的专门取证如下。#219 的 CS New 和 stat.ML 只计一次。
- **#343 首公开边界**：[作者项目树初版](https://github.com/Audio-AGI/Separate-Anything-You-Describe/tree/6bfbcbd)提交为 08-09T15:46:45Z，含带同一主要 §§III–V、同一表 III/IV 的 12 页 PDF，本地 PDF 元数据还更早；不能把这些时钟写成公开日期。[GH Archive 08-09 15Z 与 16Z 公共流](https://www.gharchive.org/)定点按项目/代码仓名过滤：15Z 两仓无匹配，项目仓 16Z 的 PushEvent `31008154703` 于 16:09:10Z，头 `bdddca69`、前驱 `d1ef9d97`，两者均可回到含 PDF 的初版；代码仓另在 16:35:03Z 有 PushEvent、16:57:10Z 有 PublicEvent（它们不是项目站部署）。[当窗作者站正文](https://web.archive.org/web/20230810011806id_/https://audio-agi.github.io/Separate-Anything-You-Describe/)实有论文按钮、方法与演示，PDF 的 Wayback 独立路径未见同一捕获；确版 PDF 从 Git 树取得。依可验证公开事件和 arXiv 原榜只计一次，不把初始提交当窗外发表；若取得 16:00Z 前已公开同稿的事件则重开归属。2022 [LASS-Net](https://www.isca-archive.org/interspeech_2022/liu22w_interspeech.pdf)已提出自然语言分离，2023 留跨基准、条件 encoder 与反侧，不重收任务发明。
- **范围抽样和反例**：#119 的 AST 表示对代码搜索有同任务小幅 MRR 差额，论文题摘的训练/评价仍是专门代码翻译和 CAT 任务，不当通用多查询检索证据；#153 有可观察的事件候选与跨数据集检索对照，单独进入日报。#157 轮传单一联邦模型、#208 消息均值胜注意力只在矩阵游戏、#250 离散信道梯度只验合作 MARL；不把它们写作 LLM 集体通信或工具 Agent。#231 是 FHE/NTT 芯粒而非模型 kernel；#304 是 Morello MicroPython 标准基准的指针/性能问题，对 Python LLM 运行时没有相应工况。#238 [GraphCC v1](https://arxiv.org/pdf/2308.04905v1#page=7) §§V–VI 用 24 host 起步的 ns-3 Clos 流量仿真验证动态 ECN；有 FCT/队列对照但不含模型集合通信、训练 step 或服务负载，不收成模型网路证据。#234 只核被动、历史分类的评价范围，不能替代用户授权或安全验证，不采操作性内容。
- **统计补检停止**：#297 [ICON-LM v1](https://arxiv.org/pdf/2308.05061v1) §4 有读域与段内遮盖机制，验证仍是用传感/方程推 PDE 算子，按暂缓领域隔离，不改成通用 Agent 提示证据。#219 的结构化去相关与全对照有直接优化反例，已收。[2308.04585](https://arxiv.org/abs/2308.04585v1) 依确定性结果识别不可见混杂下的因果效应，非模型表示或训练归因的普适结论；[2308.04620](https://arxiv.org/abs/2308.04620v1) 是无界标签集的在线 bandit 可学习性刻画，[2308.04561](https://arxiv.org/abs/2308.04561v1) 是核拟合优度统计检验，不转成后训练反馈或 LLM 评测。两项暂缓应用及 #297、#219 加上述三项，共为该日七条。
