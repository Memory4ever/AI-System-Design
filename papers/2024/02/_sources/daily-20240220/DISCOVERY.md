# 发现记录 — 2024-02-20 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`；本日独立加载合同与 ROADMAP，无既有报告。来源窗北京时间 2024-02-19，对应 UTC 02-18 16:00～02-19 16:00（不含末端）。核查时点 2026-12-03T13:23:04+08:00。混元保持暂停，不使用 Catchup。

## 原榜与有界首批

作者续跑另核共享 [06:23:03 UTC 同日回放](https://web.archive.org/web/20240219062303id_/https://arxiv.org/list/cs/new)，文件 `20240219-20240219062303.html`，SHA-256 `f08432b9c4609eddea17c315f879a427c52aaa5cbdae8af4df73d7ad6ca0a76f`，三段均标 02-19，单页 1–604；与原 05:12 回放分开记，不作为第二批。

[cs/new 实际回放](https://web.archive.org/web/20240219051243id_/https://arxiv.org/list/cs/new)，CDX `N6HMMZIFFH4MO2S6MNG7CD3ETORRPT37`，回放体 SHA-256 `6f8421dcb8098c0402ab18e7ac827ea78952955fdcb8c25d63e2776481fa7069`；HTTP 200，`memento-datetime=Mon, 19 Feb 2024 05:12:43 GMT`，源 `date=05:12:44 GMT`。H1 `Computer Science`，H2 `New submissions`，New/Cross/Replace h3 均是 `Mon, 19 Feb 24`，实际 306/46/252 条，合 604，单页 1–604；604 不是题摘阅读数量。首轮跨三段用语言模型、Transformer、线性 Attention、多模态/生成/世界模型、预训练/后训练、GPU/编译/张量、分布式、解码、Agent 和检索等同义词取标题线索，题摘判断不由关键词决定。各分类漏检和版本检查尚未收口。[DataCite 本窗登记](https://api.datacite.org/dois?query=registered%3A%5B2024-02-18T16%3A00%3A00.000Z%20TO%202024-02-19T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5) 第 1 页 `total=687,totalPages=138`，首条 `10.48550/arxiv.2402.10301`；不同口径，不用它和总 CS 数相减，不遍历 138 页。

首批拟入选（已读题摘，待非作者校准；先核依据再决定 5/6 或 7+ 深度）：

| 原始材料 | 原有问题 → 原文增量 → 需重新考虑的判断 |
| --- | --- |
| [2402.10430v1 跨模型大小的数据筛选](https://arxiv.org/abs/2402.10430v1) | 完整指令集训练成本高 → 作者按学习信号选样，并用小模型难度估计迁移大模型 SFT → 比较同预算下样本质量、分布与难度能否跨大小迁移；拟归 TRAIN-DATA。v1 提交 `2024-02-16T03:39:37Z`，[登记](https://api.datacite.org/dois/10.48550/arxiv.2402.10430) `2024-02-19T02:28:51.000Z`（`arxiv.content/findable`），结合最早常规公告 02-19 01:00Z 与原榜均落窗。 |
| [2402.10462v1 QDyLoRA](https://arxiv.org/abs/2402.10462v1) | 固定 rank 的 QLoRA 切 rank 不能保证质量 → 作者兼容量化基座与一次训练覆盖预选 rank → 比较是否可将 rank 选择后移而不按每个 rank 单独训练；拟归 TRAIN-LORA。v1 提交 `2024-02-16T05:42:17Z`，[登记](https://api.datacite.org/dois/10.48550/arxiv.2402.10462) `2024-02-19T02:29:37.000Z`（同身份/状态），组合落窗；奖项评论另核，不据此证明更早全文日期。 |
| [2402.10644v1 Learnable Kernel](https://arxiv.org/abs/2402.10644v1) | 线性状态难以保持全部检索质量 → 在 Based 核修改可学习映射，以 MQAR 与 Pile 对照 → 验证增量是否真实来自映射而非换容量或预算；拟归 MODEL-LONG-CONTEXT。原榜 New；[登记](https://api.datacite.org/dois/10.48550/arxiv.2402.10644) `2024-02-19T02:33:54.000Z`，同身份/状态。 |
| [2402.10524v1 LLM Comparator](https://arxiv.org/abs/2402.10524v1) | 比较评测总分不解释差异 → 作者工具里用可交互的局部比较和定性检查，附观察性用户研究 → 只待核是否产生可复用的评估审查机制或仅为界面；拟归 PLATFORM-EVALUATION-SYSTEM。原榜 New，[登记](https://api.datacite.org/dois/10.48550/arxiv.2402.10524) `2024-02-19T02:31:07.000Z`，同身份/状态。 |
| [2402.10612v1 Rowen](https://arxiv.org/abs/2402.10612v1) | 全部查检索可能注入无关证据 → 根据多语言答案不一致选择性检索 → 待核选择器能否实际降低错误、外部材料成本，且不把一致性当正确性；拟归 AGENT-RAG。原榜 New。 |
| [2402.10884v1 多模态偏好对齐](https://arxiv.org/abs/2402.10884v1) | 视觉 SFT 有语言退化风险 → 用有限的多维偏好标签比较 DPO/重采样、微调等 → 核验原语言能力和视觉能力能否在同一评价条件下兼顾；拟归 TRAIN-DPO。原榜 New。 |

代表性排除：[2402.10409v1](https://arxiv.org/abs/2402.10409v1) 读完整题摘，研究对象是给 144 篇 LLM 综述分门别类，图结构改善该分类不证明通用弱到强训练机制；[2402.10350v1](https://arxiv.org/abs/2402.10350v1) 题摘为预测/异常检测既有工作的综述与常规挑战，不给出新控制对照；[2402.10511v1](https://arxiv.org/abs/2402.10511v1) 做汽车振动预测的领域适配，合成序列表现不能支撑模型基础设施主线。[Cross 段的 2402.10456v1](https://arxiv.org/abs/2402.10456v1) 读题摘，识别工作是结构化表格样本分布的 GAN 变体，目前未呈现要改变主线系统决策的证据。不同的是 [Cross 段 2402.10642v1](https://arxiv.org/abs/2402.10642v1) 用小波域更换语音扩散的建模目标，拟入选检查表示、训练、推理三者的费用是不是节省；提交 `2024-02-16T12:43:01Z`、[DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2402.10642) `2024-02-19T02:33:52.000Z`（`arxiv.content/findable`），按 02-19 01:00Z 下界同日，Cross 计同一家族不是第二次首发。

日期及重要修订信号：

- [2402.10877v1](https://arxiv.org/abs/2402.10877v1) New 段，因 [OpenReview ICLR 记录](https://openreview.net/forum?id=pOoKI3ouv1)和 DeepMind 目录早稿信号，先核实际可读首版及本窗 arXiv 是否仅镜像；不以首次 arXiv 公告替代全球早稿，暂未定为本窗候选。
- [2312.06635v4](https://arxiv.org/abs/2312.06635v4) Replace 段，榜上作者 comments 是 `major update`；官方版本列表唯一相邻新版本是 `2024-02-15T23:30:24Z` 提交的 v4，v3 是 2023-12-24，v5 是 2024-06-05。[v3](https://arxiv.org/abs/2312.06635v3) 和 v4 官方摘要焦点改变，v3 突出稳定的 gated 分块并行，v4 突出 I/O 感知基础运算及向 GLA 推广；不能仅凭摘要重写断定机制新出。首批非作者应校准需要比较的具体节、性能对照与原首版记录。Replace 段 CRITIC、FLASK 只见 ICLR/Spotlight 的作者 comments，尚不可直接关闭为非重要修订，续核精确版本变化。
- 未拓展双用/攻击题项及暂缓的 AI for Science；不从原榜起步搜攻击或双用实现，也不录相关可操作细节。

## 按需入口首批

[llama.cpp 主线提交](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-18T16%3A00%3A00Z&until=2024-02-19T15%3A59%3A59Z&per_page=100) 第 1 页共 32 条；本轮以实质推理/可信行为变化取样：

- **拟入选 #5453**：[官方 PR](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5453) 合入 `2024-02-18T16:16:55Z` 即北京时间 02-19，SHA `bd2d4e393b2b7d2a1b2e201058e26017c9728ead`。作者给出 IQ1_S 索引空间与尺度预算，意在同一低位权重格式内适配约束；要按精确 patch 核区块真实 bpw、不同后端消费路径与混合权重/文件内存之区别。PR 的不同时间表格、别论文的 PPL 与单机演示不能直接拼成跨条件比较。
- **拟入选重要纠错 #5574，归上窗 #5488 的 ALiBi 家族，不归 #5453。** [官方 PR 字段](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5574)合入 `2024-02-19T08:04:45Z`，SHA `3a9cb4ca6408c29423373dd6cd7aa78a58286c00`；[实际 patch](https://github.com/ggml-org/llama.cpp/commit/3a9cb4ca6408c29423373dd6cd7aa78a58286c00.patch) SHA-256 `6754e14522ecf9f6d09252eabd91e86070823ebfabd263bdbf921c47c83c7600` 同时修改 `ggml-cuda.cu` 和 `ggml-metal.metal`。CUDA 把缺席位置张量显式留空，Metal 标量/向量各在求最大值及指数归一化位置跳过缺席项；纠错范围不含输入本身的 NaN，也没有运行后端回归。保留为本窗独立候选行且不重复家族评分。
- **同仓库的其他待审触发：** #5555 纠正具体宏、#5039 转换器的数组上下界、#5538 聊天模板、#5550/#5548 槽位与健康信号。各按实际机制/兼容事件判断，不因同仓库就并入 #5453 或 #5488。#5353 README 拼写与一般 CI 风格修正不计候选。

着手校准的原始记录；目前只留发现，不把首批写成整日扫描完成。续点：CROSS 及 Replace 的主题补检、上表具名原件日期和独立校准，再查每日机构范围。

## 当日机构首批

官方域名日期查询使用 `"February 19, 2024"` / `"2024-02-19"` / `"2024年2月19日"` 加 LLM、模型训练、生成、多模态等词，另用邻近边界 02-17～02-22，结果截首批。当前可实证的定点排除：

- DeepMind [Simulacra as Conscious Exotica](https://deepmind.google/research/publications/79663/) 目录 02-19；完整摘要是基于语言哲学讨论模拟行为是否可称为意识，没有模型、训练、执行或评价的可验证新机制，范围排除。Google 作者的 LLM Comparator 已在当日榜中，未另计机构家族。
- OpenAI [微调讨论](https://community.openai.com/t/training-loss-good-validation-loss-good/641113) 是用户问题而非官方实验；[官方 release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)可定位近邻 02-13 Memory，不当作研究目录全覆盖。其余机构只做日期线索首查，尚未关闭对应入口。

## 端侧推理其余具名合入

对主线第 1 页已有触发逐项取精确 patch，均落北京时间 02-19，不从 PR 正文的本地标签推日期。以下是作者向非作者提交的定点材料，不是测试或独立复核回执：

| 事件和原件 | 合入所改变的判断 |
| --- | --- |
| [#5555 f3f28c5](https://github.com/ggml-org/llama.cpp/commit/f3f28c5395cd25b371617981b341616dbdd31e85.patch) | Patch 日期 `02-18 17:17:00Z`，CMake 的 SYCL 条件从错误宏名修到实际编译分支使用的宏名；范围是构建定义正确性，不给 SYCL 数值等价、构建通过或 #5488 全路径支持。 |
| [#5039 9d679f0](https://api.github.com/repos/ggml-org/llama.cpp/commits/9d679f0fccd4030779ed3c7684a40122fe41806c) | PR `merged_at=02-19 14:14:07Z`。GitHub commit API 200，精确 JSON SHA-256 `d00b4dd9e241bc17f6c241d41938e80dbf4352d963e216ff43b6cbcb95e79dfc`，`examples/json-schema-to-grammar.py` +15/-1。实际有 `items` 的数组 grammar 路径消费项数边界，不是字符串长度或全 schema；限防御性兼容回归。 |
| [#5538 11b12de](https://github.com/ggml-org/llama.cpp/commit/11b12de39bd787c0494da0cd405958fdfedc29c4.patch) | PR `merged_at=02-19 08:23:37Z`；patch SHA-256 `fc8e2fc3f33cb82997f0b0333c4b64551854d01a30d3ba3696f9d9b1a5bb98b1`。同 SHA 的 C 接口及模型元数据字符串 helper 直接核对：默认分支传未填充模板长度，没有把已分配缓冲区容量传到底层，不能保证正确读取元数据；显式模板也是已知模板子集。 |
| [#5548 e75c627](https://github.com/ggml-org/llama.cpp/commit/e75c6279d1c8e7abb82a331f5de7124eed402de2.patch) | PR `merged_at=02-18 16:31:28Z`；patch SHA-256 `769c1ec69f7ace2e9445fd8cb8e3cdc079c903a2c1ac66dd9b1d4dd88a145aeb`。已就绪分支里统计可用槽位，区分容量饱和与未就绪；不改变调度算法或证明可用率。 |
| [#5550 c145f8a](https://github.com/ggml-org/llama.cpp/commit/c145f8a132b2fe1d1e65987faddbd9a40bef7a12.patch) | PR `merged_at=02-18 17:39:58Z`（patch 作者时刻为前一秒）；patch SHA-256 `bda4672abd6a8418cf42f3d2e6ee8dd2c6a9b0ab35d2d6eb822ba55015109afa`。独立改变槽位观测及用户数据的可见范围，历史默认开启，可关闭；开关不是访问控制，仅记录防御约束。 |

首批[非作者准入](INDEPENDENT_FIRST.md)未签日级结论。作者把四项分别归到模板兼容、数组约束、健康容量和观测隐私，均未运行服务或复现；#5548/#5550 的作者分值仍待确认。#5555 保留为定点排除样本，不附会 #5488 数值修复。

## 作者补检：正式来源

日期仍为北京时间 02-19；Wayback 对应条目实际取正文，临近日取证只用于确定目录能力或定点去重，不是本窗“无命中”。2026-12-03 的当前官方目录只检查本窗所需切片，未按当前首页反推历史事实。

| 来源 | 实取和停止位置 | 具体复开条件 |
| --- | --- | --- |
| OpenAI | [02-18 14:55:10Z Research](https://web.archive.org/web/20240218145510id_/https://openai.com/research) 200，解压为原 Research Index，日期止于 02-15；[Sora 原始技术说明](https://openai.com/index/video-generation-models-as-world-simulators/)现列 02-15，标签也见历史索引。首批用户论坛不是作者发布。 | 缺本窗或可跨本窗复算的发布日期索引，或可证本窗的具名官方机制原件。 |
| Anthropic | [02-10 05:47:36Z Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research) 200，可读研究列表与四类主题，但早于本窗；官网 News 的 year=2024 返回实际条目最早 05-20，不是 2 月全集；正式域限定日期和训练/可靠性无新增具名正文。 | 可读同期 Research/News 日期切片或当日模型/系统原件。 |
| Google | [Google Research 月档](https://research.google/blog/2024/02/) 200，七项日期中 02-14→02-21 无 02-19；[DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/) 200，跨 02-19，仅此日条目 Simulacra 已按完整题摘排除。LLM Comparator 不重复计机构事件。 | Google Research 普通论文入口不是按日档；恢复本窗有序 publication 片段，或具名材料。Robust agents 另见下。 |
| Meta | [02-20 09:52:48Z Research](https://web.archive.org/web/20240220095248id_/https://ai.meta.com/research/) 200，解出专题入口和精选旧稿，包括 LLaMA、No Language Left Behind；不是按日发布流。 | 同期 FAIR 日期列表或 02-19 原始研究公告。 |
| Qwen | [02-20 05:08:52Z 官方博客](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/) 200，实际五条，最新 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 02-04；[旧 Qwen 仓 Releases](https://api.github.com/repos/QwenLM/Qwen/releases?per_page=50) 200 空数组；博客范围可交核，不能据此说所有权重没改。 | 若到新线索，补同日精确 artifact/发布记录，不重扫已检博客。 |
| DeepSeek | [02-22 01:39:28Z 主站](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/) 200，解压为项目入口，未见 02-19 日期列表；定点原始 DeepSeekMath / DeepSeek LLM v1 均在窗外。 | 同期 Research 日级列表或可落本窗独立发布。 |
| Moonshot | [02-21 18:30:57Z Kimi](https://web.archive.org/web/20240221183057id_/https://kimi.moonshot.cn/) 200，只是产品入口；[组织仓按创建时间正序](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=5) 200，第 4 个 awesome-moonshot-api 02-06，第 5 个在 03-08，创建不是现有仓提交史，也不是技术博客。 | 同期 Kimi Platform 技术档或带本窗日期的原始模型机制。 |
| Z.ai | [当前 Research](https://www.zhipuai.cn/zh/research) 200，Wayback 对 02-19 查询最近为 2026-06-28；[发布说明](https://docs.z.ai/release-notes/new-released)是后来的服务口，[具名 ChatGLM-Math 仓](https://api.github.com/repos/THUDM/ChatGLM-Math)创建 2024-04-04。 | 可读 2024-02 的 Research 日期段或本窗具名 GLM 原件。 |
| Seed | 公开论文/博客 [列表 API](https://seed.bytedance.com/api/get_article_list_v2)：`publish_year=2024`、`article_type=1/2`、地区 US/CN，从初页按返回 token 到末页 `has_more=false`（论文 US 三页实返 19/18/10）。英语论文 47/52 个唯一实体，日期 01-19～12-19 BJT；中文论文实体为空。两种语言博客各两项，均 10 月以后；具体 02-19 可读实体为零，不填补 5 个未返或年代缺档。 | 缺历史完整主题目录、未返实体或可验证具名本窗技术报告。 |
| ERNIE | [历史动态](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt) 200，AppBuilder 历史正文最早具名节 02-28；[官方 02-01 更新](https://qianfan.cloud.baidu.com/qianfandev/topic/268475)不落窗；[官方仓 Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=50) 200，实际 1 条（2025-06-30）。这些不是 2024-02-19 文心研究档。 | 缺同期 ERNIE 论文/博客发布切片或准确落窗的机制正文。 |
| MiniMax | 当前[中文新闻](https://www.minimax.cn/news)和[英文技术入口](https://www.minimax.io/blog)响应 200，客户端外壳没有同期日期正文；英文入口历史定位最近为 2026-06-01。正式域的具名 abab 线索未找到本窗技术报告。 | 同期中/英文技术档、Agent 技术发布原件或可核的本窗模型描述。 |

## 作者补检：具名版本和主题筛选

- 原始 06:23:03Z 完整榜用于按主题补检 New/Cross/Replace，不作 604 项全审。再核精确摘要或全文：N63 [DataDreamer](https://arxiv.org/pdf/2402.10379v1) §4/Table 3 说明链式 fingerprint；[02-14 发布的 0.12.0](https://github.com/datadreamer-dev/DataDreamer/releases/tag/0.12.0) [实际 Step](https://raw.githubusercontent.com/datadreamer-dev/DataDreamer/0.12.0/src/steps/step.py)已有指纹/同指纹续跑与字段筛选；[0.12.0→0.18.0](https://api.github.com/repos/datadreamer-dev/DataDreamer/compare/0.12.0...0.18.0)六次提交止于源日，修改文档、版本和测试，未改实现。论文不另计同机制，指纹不保证远端重算。N128、N179、N243、N252、N254、N301、N306 已按本窗 v1 写成作者证据；各主题独立，不把两篇 QAT 或不同预算对照拼为通用加速。N53/80/165 的综述、综述分类和特定临床用例不扩大为通用设计结论；安全操作性、暂缓范围不扩读。
- **R407 CRITIC：** 实取 [v2](https://arxiv.org/pdf/2305.11738v2)／[v3](https://arxiv.org/pdf/2305.11738v3) 两份 PDF 200；v3 提交 02-16 08:17:39Z，02-19 源榜 Replace #407，对的是 v2→v3，不是后来 v3→v4。v3 App. D.2 的 Tables 6–7 是实质新增，见日报。较早 [ALOE workshop](https://openreview.net/pdf?id=WSrRF5Wy6v#page=1)确认核心机制是旧贡献；[ICLR 附件](https://openreview.net/notes/edits/attachment?id=2obldDZSzy&name=pdf)可见 D.2，但官方论坛当前挑战页，[02-24 回放](https://web.archive.org/web/20240224161122id_/https://openreview.net/forum?id=Sx038qxjek) 200，note 对全员开放时间为 2023-10-13 UTC，采集所载附件经历 02-23 修改；无法用会录标签证明附件在当窗之前可见。若找到含该错误切片的有日期早期附件或公开回应，只重开该切片去重。
- **R428 FLASK：** 实取 [v2](https://arxiv.org/pdf/2307.10928v2)／[v3](https://arxiv.org/pdf/2307.10928v3) PDF 200。v2 §3 和 App. E 已选 top-3、每例洗牌应对位置偏差，FLASK-HARD 也是同 89 例；v3 App. E 补为什么不无限标技能和元认知例示，不见新受控比较或更新评分规约。按解释性修订排除，不按 Spotlight 标签排除。
- **N293 Robust agents：** [论坛 03-18 回放](https://web.archive.org/web/20240318222844id_/https://openreview.net/forum?id=pOoKI3ouv1) 200。原件 `forumNote` 为 `readers:["everyone"]`，`odate=2023-10-13T16:17:52.796Z`，`pdate=2024-01-16T13:14:10.319Z`，`tmdate=2024-03-15T10:09:32.223Z`；同家族 [DeepMind 日期目录](https://deepmind.google/research/publications/49666/) 标 02-01，原始摘要和当窗 arXiv 的强分布偏移/低 regret 命题一致；当前回放链接不证明该 PDF 十月逐字公开。未见窗内独立机制，先不列候选。恢复窗前公开附件与受影响定理，或证实本榜 v1 独立实质改动再定点重开。
