# 2023-07-04 北京日窗：换榜与首批定点判断

对应 [2023-07-05 Daily](../../05/README.md)。目标窗 `[2023-07-03T16:00:00Z,2023-07-04T16:00:00Z)`。本文件只记录已取得的原件与当前停点，不是整日覆盖回执。

## 同期公告

按 [2023 年官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L41)，美东 07-03 周一 20:00 对应北京时间周二 07-04 08:00。该名义时间不代公告原件、页换版时钟和单篇首发。实际用[本窗 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230703160000&to=20230704155959&output=json&filter=statuscode:200&collapse=digest)定位，并从 `itemN` 提取十进制序号，逐对取 `N<TAB>ID<LF>`。

| 原回放（UTC） | 结果 |
| --- | --- |
| [07-04 00:58:35](https://web.archive.org/web/20230704005835id_/https://arxiv.org/list/cs/new) | 版头仍为 Mon, 3 Jul 23，423 条，顺序散列 `8bed3974e3814de0f763e9317499d6761c6c1923f906c62682daa14b6f8ea0e8`，与前窗一致。 |
| [07-04 02:57:52](https://web.archive.org/web/20230704025752id_/https://arxiv.org/list/cs/new) | 版头 Tue, 4 Jul 23；总 930、显示 1–930、上限 2000，New 1–480，Cross 481–551，Replace 552–930。 |
| [07-04 15:33:37](https://web.archive.org/web/20230704153337id_/https://arxiv.org/list/cs/new) | 相同版头及 930 个唯一 ID；与上一回放顺序散列均为 `29af3a1c76a7b835d18b4c487bd771d4ab3884be712c4328228bf76600283c4c`。 |

从现有实物只能确定北京 08:58:35 仍见旧榜、10:57:52 可读新榜。不使用 Catchup，不由这三个样本推算公开分钟，也不声称 CDX 所有回放均已检查。

## 首批定点判断

- **Conformer LLMs，New #195。** 同期公告及 [arXiv 唯一 v1](https://arxiv.org/abs/2307.00461)确认 arXiv 归属为北京时间 07-04；首页 07-02 是作者提交日。v1 §3.1 在 decoder 层间增设短核因果卷积，Table 1 的 text8 对照参数 5.58M 与 5.61M、NLL 1.03 与 0.99，窗口仅 256；音频两行标签相同，不据此定量归因。作者的 [较早上传全文](https://www.researchgate.net/publication/371983870_CONFORMER_LLMS_-CONVOLUTION_AUGMENTED_LARGE_LANGUAGE_MODELS)同版上传字段为 07-02，但不是带时区的公开时钟。与 [07-03 日报保留项](../../03/README.md#5-缺口与下一步)定点交叉，仍不判断首公开落某一日。
- **ERNIE-Lite-4K-0704。** [厂商官方模型历史表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)明确说 2023-07-04，版本仍为 4K；判定模型号、笼统优化和修复并未提供机制、兼容性变化或可比对照，不把它入候选或当作净加速。同表 0725 是独立接口演进，未进入本窗。
- **LLM-Blender，Replace #848。** 同期 Replace 与 [版本履历](https://arxiv.org/abs/2306.02561)将本次事件唯一绑定为 v2→v3（06-30 21:39:54Z 提交，07-04 当日公告）。同论文 [v2 §3.2](https://arxiv.org/html/2306.02561v2#S3.SS2) 和 [v3 §3.2](https://arxiv.org/html/2306.02561v3#S3.SS2) 的两候选标签仍然互斥，但第二项的系数从 `1-z_j` 改为 `z_j`，不只是排版：旧印刷式在第二候选胜出时可使两个系数同为零，新式才依照这对标签选对应胜者项。Fig. 3 同步改候选符号；主结果 Tables 2–3、GenFuser §4 与附录 A–E 的规范化文本相同，§5 的差别是拼写。首批非作者回执只准入公式纠错且仅报告，不给原模型/基准再次评分，不从印刷差异推断训练实现、其他论文的 pairwise loss 或新实验。[v1 的证据](../../../06/07/README.md#3-候选与判断)仍归原窗。该回执不签全文版本差分或整日。
- **OpenAI 与 Google 期刊式入口。** OpenAI RSS 转换 1,481 个 `pubDate`，07-01～08 只见 07-06 Frontier AI Regulation 和 07-07 Viable；Google 旧 Atom 历史窗返回零正文、总数零。不将上述两个订阅边界当独立 Research/DeepMind 无新材料证明。

## 本次作者增补

续写者按存本的 HTML `dt` 序号和首个 arXiv abs 链接重算，清单实际使用十进制序号而非 `itemN` 字面拼写，两份 07-04 的散列、分段和 423 项 07-03 旧页与上表相符。增补是作者筛选、确版审阅和只读 owner 判断；不扩大首批三项的非作者复核。

### 机构入口回读

- **OpenAI：** [06-27](https://web.archive.org/web/20230627055419id_/https://openai.com/research) 与 [07-05](https://web.archive.org/web/20230705203511id_/https://openai.com/research) 两次 CDX 确切回放跨窗。解压并提取带标题的 `/research/` 卡片（去导航项 /overview），各 20 条，路径同序，首项均标 05-31。目标窗未发现新的目录条目。[Superalignment 官方叶](https://openai.com/index/introducing-superalignment/)标 07-05，是窗外组织和研究计划，未在 RSS 切片出现。目录与 RSS 均不外推全站。
- **Google：** [Research Blog 7 月月档](https://research.google/blog/2023/07/)最早为 06 日 Pic2Word，下一日为 07 日；[07-06 Research Publications 历史回放](https://web.archive.org/web/20230706195727id_/https://research.google/pubs/)给分类入口而无目标日发布清单。复查 [06-28 DeepMind](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications)与[07-06 15:24Z DeepMind 备用回放](https://web.archive.org/web/20230706152430if_/https://www.deepmind.com/research/publications)的 `.c_card_list__item__publication`：各 25 条可枚举，按卡片 slug 顺序的 SHA-256 同为 `c795eda7936cc6a67e443726d06b3b1bb7f4d89956237b828aa7c5203f217381`，日期单调降序 05-29 至 01-25，均有 `?a9786241_page=2` 的下一页。更正初读的目录壳判断：首屏有旧正文入口但无 07-04 记录；不替代未恢复的日级 RSS/完整出版登记。07-06 的 `id_` 回放 500 与 `if_` 200 区分。
- **Meta / FAIR：** [官方 Publications](https://ai.meta.com/research/publications/)返回内容不可用，2023-06-26 至 07-12 对该 URL 和 `ai.facebook.com/research/publications` 的精确 200 CDX 都无记录。#37 的作者名单含 Meta AI，论文只计 arXiv 家族，不能由单件倒推 FAIR 清单。
- **Qwen：** [原厂版本账](https://qwenlm.github.io/zh/blog/qwen/)列 Qwen-7B 08-03；[Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-07-03T16:00:00Z&until=2023-07-04T15:59:59Z) 和 [Qwen-VL](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-07-03T16:00:00Z&until=2023-07-04T15:59:59Z) 当前默认主支在本窗过滤均返回 200 空数组。默认主支和后发模型表不证明早期其它公告不存在。
- **DeepSeek / Moonshot：** [DeepSeek Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-07-03T16:00:00Z&until=2023-07-04T15:59:59Z) 与 [DeepSeek LLM](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2023-07-03T16:00:00Z&until=2023-07-04T15:59:59Z) 默认主支窗口过滤为 200 空数组；现行官网首页不含历史技术账。现行 [Kimi Blog](https://platform.kimi.com/blog)目录不跨本窗；[云厂商同期后续公告](https://docs.volcengine.com/docs/Informationdynamics/MoonshotAIlargemodelserviceKimiChatbeginsinternaltestingVolcanoEngineprovidestraininginferenceaccele?lang=zh)10-16 发布、回述 10-09 Kimi Chat，只约束具名产品事件。两源仍缺本窗的历史发布枚举。
- **Z.ai：** [现行 Research](https://www.zhipuai.cn/zh/research)首页不跨 2023；默认主支时间过滤中 ChatGLM-6B、GLM-130B 无行，ChatGLM2-6B 有七个提交对象。公开事件及选用范围见下，不把 `committer.date` 当公开时钟。
- **Seed：** [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) / [博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true) 带 `x-tt-locale: US`；前者 11 个唯一 ID、无下一页，按 `PublishDate` 北京 06-13（ID 15）与 08-28（ID 29）之间无条目。后者在该请求口径下业务成功、总量为零；不能代同期研究首发档或中文内容。
- **ERNIE / MiniMax：** ERNIE 现行技术入口不跨目标窗，[默认主支按时间过滤](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-07-03T16:00:00Z&until=2023-07-04T15:59:59Z)返回 200 空数组，0704 留前述版本判断。[MiniMax Research](https://www.minimax.io/blog)和[发行人模型历史图](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=12)不能定日枚举 2023 研究条目，只保留具名确版或同期日期目录的重开条件。
- **OpenReview 定点触发：** TinT `7mEOK0EnbY`、Squeezing `GoVYplr6b7` 的 forum/notes 有挑战或 403，未取得可读 `odate`；[TinT 会议 PDF](https://openreview.net/pdf?id=7mEOK0EnbY)能确认 NeurIPS 2023 Workshop 身份，但不拿会期替代公开钟。Variation-aware ViT 和 MissDiff 的确名线索单列于下方，未取公开钟。另核 [InstructEval](https://aclanthology.org/2024.findings-naacl.270/)正式记录 2024；[示例检索](https://aclanthology.org/2023.findings-acl.376/)正式记录为 ACL 2023（会期 07-09 起）；[ProbVLM](https://openaccess.thecvf.com/content/ICCV2023/papers/Upadhyay_ProbVLM_Probabilistic_Adapter_for_Frozen_Vision-Language_Models_ICCV_2023_paper.pdf)正式记录 ICCV 2023。这些不覆盖其它入口，也不以表外索引替代本窗原榜与 v1。

### ChatGLM2 公开制品

[官方主支按时间过滤](https://api.github.com/repos/THUDM/ChatGLM2-6B/commits?since=2023-07-03T16:00:00Z&until=2023-07-04T15:59:59Z)给对象身份；[GH Archive 03 UTC](https://data.gharchive.org/2023-07-04-3.json.gz) 完整解压并过滤 `THUDM/ChatGLM2-6B`、`refs/heads/main`：`30175494538` 发生于 03:57:39Z，head 为 [3be48aa](https://github.com/THUDM/ChatGLM2-6B/commit/3be48aa44a023b622b3e9fefa3df3494acc99761)。同次 push 带前置合并，非新家族。另从 [04 UTC](https://data.gharchive.org/2023-07-04-4.json.gz) 读到 `30175689541` 04:15:44Z，绑定 [b99e3d7](https://github.com/THUDM/ChatGLM2-6B/commit/b99e3d74c965d3f3d24cb420d6690c870b25d8ca) 的 API/依赖合并；08 UTC 的 `30180743548`/`30180743739` 指向只改 README 的同一合并。12–15 UTC 这四个完整小时未在所过滤的主支事件中找到 [a33cb4f](https://github.com/THUDM/ChatGLM2-6B/commit/a33cb4f8b96f8b10061c082802ac4bd8539f61b7)，其 12:57:14Z 是提交字段。[该 SHA 的官方关联 PR 查询](https://api.github.com/repos/THUDM/ChatGLM2-6B/commits/a33cb4f8b96f8b10061c082802ac4bd8539f61b7/pulls)返回 200 空数组，也没有可交叉核验的确版合并事件。暂不采用该 padding 补丁，也不借旧次日结果；只按精确公开 push 或同版带钟直接原件重开。

### 有界题名查漏

两份完整宽榜以一份同序榜执行。New/Cross 及窄 Replace 同义簇覆盖 LLM/ICL、Transformer/attention、instruction/reward/retrieval、训练/并行、GPU/内存/推理、量化/剪枝以及 VLM/扩散；标题之外只打开登记主题的相关或含糊材料。明示受限方向不打开正文，未列清单及详情。不是 930 篇逐项实审。

- 窄分类补检用 [CDX 模板](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&from=20230703160000&to=20230704155959&output=json&filter=statuscode%3A200)，替换为 `CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，本窗 12 次均返回 JSON 空结果。宽榜可读的 `.list-subjects` 有 930 项，同序按 `cs.*` 去每条内重复后，这 12 类标签分别有 94/349/19/203/234/66/2/5/1/1/24/12 项，互相重叠；均用于登记主题过滤，不宣称与每个失档窄榜相同。
- 原批 14 篇新论文的源榜锚为 **#36 2307.00117、#37 2307.00119、#105 2307.00259、#142 2307.00329、#146 2307.00337、#147 2307.00342、#174 2307.00398、#223 2307.00526、#335 2307.00811、#362 2307.00862、#376 2307.00910、#412 2307.01003、#475 2307.01189、#476 2307.01193**；独核差额处理另补 #242 2307.00569、#465 2307.01163，合计 16 篇。另有独立制品 1 项、重要修订 6 项。会务和复发时钟不覆盖 arXiv 日期。#147 [TACL 版首页](https://aclanthology.org/2023.tacl-1.68.pdf)标注 2023-09 公开，更早提交批次不当作对外公开。#335 公开日取原榜，不用[官方履历](https://arxiv.org/abs/2307.00811)的提交日或后续子版填证据。
- 代表排除：#1 [2307.00008 v1](https://arxiv.org/abs/2307.00008v1) 的题摘为既有 MLM 填补做增强，未给新的监督支持或训练机制；#458 [2307.01142 v1](https://arxiv.org/abs/2307.01142v1) 以写作反馈界面映射几种 prompt 模板，未改变模型或工作流执行契约；#221 [2307.00524 v1](https://arxiv.org/abs/2307.00524v1) 将已有 LLM 用作文本聚类特征/成对条件，保领域任务方法，不作为模型训练、评估或平台新机制。#195 的确版公告与首公开缺口保留在先前回执。
- #476 [Squeezing Mobile Diffusion v1](https://arxiv.org/html/2307.01193v1#S3) 与[作者更早演示发布](https://www.businesswire.com/news/home/20230421005299/en/SqueezeBits-Demonstrates-Worlds-Fastest-On-device-Image-Generation-AI-for-Mobile-Devices)分开。04 月已公开移动演示；[作者项目页](https://dongwonjo.github.io/portfolio/mobile_stable_diffusion/)回述 S22、定制 GPU 委派、解码器预取及 <8s，页标 May 2023 但现页更新更晚，不锁定正文首次出现。v1 §3 用 stock TFLite 的图重写、顺序驻留与压缩，§4 Table 1 的 S23/SD2.1 约 7s 和 12s/15s 对照跨型号、模型、engine；只保 stock 路径与具名真机工作点，不做同机净倍率，不重收早期演示和异步阶段管理原理。有可定日且含同路径、同工作点的早期原件才重开。
- #172 [MobileViG v1](https://arxiv.org/html/2307.00395v1) 的稀疏邻接与 iPhone 13 Mini/CoreML 的 0.78ms/75.7%、2.30ms/82.6% 已见 [CVPR Workshop 官方同稿表 3](https://openaccess.thecvf.com/content/CVPR2023W/MobileAI/papers/Munir_MobileViG_Graph-Based_Sparse_Attention_for_Mobile_Vision_Applications_CVPRW_2023_paper.pdf#page=6)；[会议日程](https://cvpr.thecvf.com/Conferences/2023/Dates)说明六月会务归属，不给附件上传分钟。未见本窗可分离的工作点，按重复关闭。
- #430 [Flex-V v1](https://arxiv.org/html/2307.01056v1#S5) 确为本榜，但[官方议程](https://www.ufrgs.br/isvlsi2023/program.php)把同题、同作者放在 06-22 17:00 的 Session 6；[项目组公告](https://pulp-platform.org/latestnews.html)明确链接实际所用报告。对读 [现场 slides](https://pulp-platform.org/docs/isvlsi2023/flex-v_isvlsi2023.pdf#page=40)：已有融合 Mac&Load 与 a2w2 91.5 MAC/cycle、3.26 TOPS/W，整网 8b4b 的 5.8/2.7 MAC/cycle、69.3%→66.0% 亦同 v1 表 III–IV。保留能效不是流片测量的限制；按先前公开报告的同证据排除，不挪日期。[大学获奖页](https://centri.unibo.it/arces/en/news/2023-ieee-computer-society-annual-symposium-on-vlsi-isvlsi-best-paper-award-to-alessandro-nadalini)与项目新闻只标 07-03，07-01～10 对两页及幻灯片两 host 的精确 200 CDX 均空；不用这两个日级新闻或会议日期声称得知 PDF 上传钟。
- #211 [DF-MPC v1](https://arxiv.org/html/2307.00498v1) 与 [作者站保存的期刊正文](https://april.zju.edu.cn/wp-content/papercite-data/pdf/chen2023dfq.pdf) 实读同一 Algorithm 1/表 1，后者明确 `Available online 26 June 2023`；ResNet18 的等 2/6 位补偿 10.78→89.12 在刊稿已有。07-04 只是 arXiv 事件，不重收算法或这个对照，不改其它日期。
- #198 [MissDiff v1](https://arxiv.org/html/2307.00467v1#S4) 只看通用掩码 score 目标、每维可观测的总体极小化条件与合成缺失验证，不外推实际缺失机制。[ICML SPIGM 确名 forum](https://openreview.net/forum?id=S435pkeAdT)的[原作者短稿首页](https://openreview.net/pdf?id=S435pkeAdT#page=1)可从公开索引分页面回读，已包含同一掩码目标；直开 PDF/notes 受挑战或 403、未取得完整短稿公开元数据。[官方 workshop](https://spigmworkshop.github.io/)只说接收后才公开（计划通知 06-19、camera-ready 07-01、会期 07-28），三个日子均不能代确版公开，06-15 至 07-05 的同论坛 URL CDX 也无命中；需带 `odate` 的确版或同期可读正文及公开时戳，才把重叠证据与 arXiv v1 分开归属。当前不入表。
- #143 [Variation-aware ViT Quantization v1](https://arxiv.org/html/2307.00331v1#S4) 有明确分析信号。§3.3 的预制多裁剪教师监督、模块尺度及抑振正则分开；表 4 的 4-bit DeiT-T 完整 74.71，去掉 module-dependent quantization 为 73.79，首尾层仍固定 8-bit，无端到端部署证据。[同题 TMLR 匿名 PDF](https://openreview.net/pdf?id=yVytaiJzkq) 有此对照，但其 public `odate` 未取回，06-15 至 07-05 的 [确切 PDF URL CDX](https://web.archive.org/cdx/search/cdx?url=openreview.net%2Fpdf%3Fid%3DyVytaiJzkq&matchType=exact&from=20230615&to=20230705&output=json&filter=statuscode%3A200) 空。需要核可定日的匿名公开正文，未当作早稿已证，也未从缺记录推全渠道首发。
- #200 [PatternGPT v1](https://arxiv.org/pdf/2307.00470v1) §§3–4 实为模式生成、筛选/用作 prompt 的框架及例子，未读到匹配预算的任务对照或可复验筛选增量；关闭，不借后版正文。#453 [Iterative KG v1](https://arxiv.org/html/2307.01128v1#S5.SS2) 对短文本抽取做人工核对，但 §5.2 给实体才补 recall/F1，关系没有漏边标注；标签缺失评估从模型提出的类型及其实体出发，不签图完整性或通用 RAG 收益。本窗只记录这个评价边界，不收为新检索机制。
- #155 [BatGPT v1](https://arxiv.org/html/2307.00360v1#S4)：§4 表 1 只有异模型的 CMMLU 五样例结果，无同配方去掉双向训练或参数扩张的对照；模型平均也并非表中第一。不采单项配置的因果归因或部署主张。#117 [FELT v1](https://arxiv.org/html/2307.00279v1#S6)：反馈维度的教学法分类有助于描述案例，但单英语闭源模型的探针不建立可重复的训练、选择或外部判定合同；不把分类法当新学习机制。

### 具名 Replace 对读

用当日 Replace 行和每篇官方版本履历绑定子版；首批 #848 沿原回执。下面是实际读到的限定差异，不把整篇方法重复计入。

| 原榜 | 处置与依据 |
| --- | --- |
| #606 [VSA v1](https://arxiv.org/html/2204.08446v1)→[v2](https://arxiv.org/html/2204.08446v2) | 旧 v1 已有窗口回归与吞吐/显存；[ECCV 2022 确版](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136850460.pdf)也有同方法。v1 表 17 与 v2 表 12 的 A100 1557/1297、V100 679/595、显存 15.8/16.1 同值，旧版也已交代修改归一化；未见可分离运行增量，关闭。 |
| #615 [PromptRank v2](https://arxiv.org/html/2205.12650v2)→[v3](https://arxiv.org/html/2205.12650v3#A4.SS1) | v2 已有 HotpotQA 主实验、次序和最大显存 batch 成本。v3 仅收 App. D.1 表 A2 的新数据集检索对照。 |
| #617 [NIPQ v1](https://arxiv.org/html/2206.00820v1)→[v2](https://arxiv.org/html/2206.00820v2) | v2 S6 COCO 3/3-bit NIPQ 0.284、LSQ 0.235 已在 [CVPR 2023 附件表 6](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Shin_NIPQ_Noise_Proxy-Based_CVPR_2023_supplemental.pdf#page=3)；随机舍入和 late-stage 比较也见该附件。不能把 arXiv 版差当新增实证，同组数字不再次评级。 |
| #667 [CAB v2](https://arxiv.org/html/2210.07661v2)→[v3](https://arxiv.org/html/2210.07661v3#S4) | 保表 3 新增 FlashAttention 与 causal-self S4D 结果；旧四类模式、旧 adapter 不重收。 |
| #668 [Budget-Aware v1](https://arxiv.org/html/2210.08101v1)→[v2](https://arxiv.org/html/2210.08101v2) | v1 已有共享掩码与预算目标；v2 新加入 ImageNet-to-Sketch 表 2，不能视为同一规模下只改了算法；当前核的是新数据集的可迁移边界，不重收掩码设计。 |
| #701 [When Not to Trust v3](https://arxiv.org/html/2212.10511v3)→[v4](https://arxiv.org/html/2212.10511v4) | 实读变动集中在 related work 和 Figure 4 的文字/关系呈现；v3 已有流行度与检索的主要对照及 adaptive retrieval。无足够新机制或验证人口，关闭。 |
| #723 [Skill Localization v1](https://arxiv.org/html/2302.06600v1)→[v2](https://arxiv.org/html/2302.06600v2#A2.SS3) | 保 App. B.3 的 LoRA/adapter 对照，不把事后移植等同相同总训练费的 PEFT。 |
| #830 [Scan and Snap v2](https://arxiv.org/html/2305.16380v2)→[v3](https://arxiv.org/html/2305.16380v3) | v3 App. E Figure 11–12 用 Syn-Medium、10 seeds 给阈值诊断；v2 已有相同学习率方向、熵及合成图的结论。这是新增代理读法，不是新训练原则或稀疏执行，保窄排除。 |
| #889 [MME v1](https://arxiv.org/html/2306.13394v1)→[v2](https://arxiv.org/html/2306.13394v2) | 14 个子任务、同图一正一反及两问全对的 accuracy+ 在 v1 已有，v2 由 10 增至 12 个模型（ImageBind-LLM、LaVIN），未新增评价协议或独立归因设计。 |
| #901 [Shikra v1](https://arxiv.org/html/2306.15195v1#S6)→[v2](https://arxiv.org/html/2306.15195v2#S6) | 重点是表 6 拆 VQAv2 split，及同名 OK-VQA 单格改报；未解释是否同次运行。坐标机制、原表 7 的同组值不重收。 |
| #906 [SparseOptimizer v1](https://arxiv.org/html/2306.15656v1)→[v2](https://arxiv.org/html/2306.15656v2) | 两版 Fig. 2/§4 已有 AVX2 与通用编译的最优块尺寸差异、非单调和交叉。文本与引用更正，不是新运行条件或新计时。 |
| #929 [Statler v1](https://arxiv.org/html/2306.17840v1)→[v2](https://arxiv.org/html/2306.17840v2) | 两版可见方法、实验段与表图文字未见证据差额；只关闭修订，不改 v1 归属。 |
| #930 [SPAE v1](https://arxiv.org/html/2306.17842v1)→[v2](https://arxiv.org/html/2306.17842v2) | 表 4 的代表行（RQ 11.94/89.01、6 层 SAQ 4.41/133.03）已在 v1，附录 dilation/SAQ 图重编号和示例解释不构成新 tokenizer 证据；不动原 v1。 |

### 非作者复核提案

以下是交付原 21 项时的历史范围，已由 [Averroes 回执](INDEPENDENT_REVIEW.md)响应。当前只复核下节的差额，不按原整批提案重复执行。

1. 复算两份 930 项存本与 423 项旧榜边界；按 §2 追读原榜分类、机构恢复入口和实际停止点。空 CDX、现代页或见到单项不代历史全覆盖。暂停来源不打开，不读安全范围外题目。
2. 首批 LLM-Blender 公式勘误、ERNIE 版号排除、Conformer 公告与早上传边界沿用未变化回执；其余 20 个入表家族定点读 §4 的决定性原件及直接反证：14 个新论文、1 个制品、5 个精确版差。核日期、采用界线和 9 个已有覆盖的实际 owner；其余 12 个仅报告。无 Books 写后验收。勿重读全附件或复现实验。
3. 具名强化复核：Flex-V、MobileViG、DF-MPC 和 NIPQ 的同证据去重；全部已对读而不入表的具名 Replace；Variation-aware ViT、MissDiff 的会务时钟；TinT、Squeezing、ChatGLM2 的采用边界。普通排除建议按机制增量不足、评价反证不足、应用映射分层抽取 BatGPT/FELT、PatternGPT/Iterative KG、写作界面/文本聚类，登记实际样本与未检范围。共因错误只重开受影响组，不重扫 930 项或相邻日报。

### 独核差额处理

- [ProbVLM v1 表 1](https://arxiv.org/html/2307.00398v1#S4.T1)：BLIP `-SR²` image→text 同协议的 COCO/FLO 是 0.80/0.50，0.22/0.14 是 text→image；[UniFine v1 表 3](https://arxiv.org/html/2307.00862v1#S4.T3) CLIP-Large/SNLI-VE 中 `All (Generation)` 50.16、`All (GT)` 52.84。两处已更正正文，旧采用范围和 Books 判断不变。
- **#465 Active Forgetting：入表。** [exact v1](https://arxiv.org/html/2307.01163v1)的 §3 Algorithm 1、§4/Table 1 实读见正文。v1 的提交时刻早于榜单，但公告由本窗 New 直接确认；[作者自述](https://yihong-chen.github.io/)只到 07 月，[原厂代码仓](https://api.github.com/repos/facebookresearch/language-model-plasticity)创建字段为 10-26，[NeurIPS 正式稿](https://papers.nips.cc/paper_files/paper/2023/hash/6450ea28ebbc8437bc38775157818172-Abstract-Conference.html)为后续事件，没有可定日的更早同证据。只采适配与回退，不采删除知识主张；仅报告。
- **#445 MVDiffusion：同证据不重收。** [06-29 18 UTC GitHub 公共事件原档](https://data.gharchive.org/2023-06-29-18.json.gz)完整解析 161,175 行，`30099480757` 发生于 18:14:50Z（北京 06-30 02:14:50），绑定作者仓 head `e197b4d030abb05a2a090de1884952a538598534`；随后 `30099504535` 上 README 链接，`30099631884` 在作者项目站代码仓加稿件链接。读取 [该 head 的原 PDF](https://raw.githubusercontent.com/Tangshitao/MVDiffusion/e197b4d030abb05a2a090de1884952a538598534/MVDIffusion.pdf) 的 §4 和表 3–4：既有对应注意力和生成、插值、超分三阶段；表 4 的 GM 10.6/25.6、完整系统 28.3/31.0、GT 37.7 与 [07-04 v1](https://arxiv.org/html/2307.01097v1#S5.SS3)一致。不是仅凭早期演示或提交字段，不主张确定全球首发；没见本次采用命题有新差额。Ch24 的几何对应条件和 Ch25 的重投影非真值仍是适用边界，不写书，不改其它日报。
- **#242 SSP：入表。** [原榜 v1](https://arxiv.org/html/2307.00569v1#S6.SS2)与 [ACL PDF 表 3](https://aclanthology.org/2023.findings-acl.837.pdf#page=7)的 0.526／0.513／0.515／0.512 实为 MRR，不是旧回执写的 NDCG@3；后一列实际 0.365／0.355／0.351／0.357。五月仓对象 [93a1929 README](https://raw.githubusercontent.com/morecry/SSP/93a1929136ca148167f2315ac3fc99c894a05426/README.md)只有标题，不是正文。完整读取 [07-04 06 UTC 公共事件档](https://data.gharchive.org/2023-07-04-6.json.gz) 162,646 行，`30177089517` 于 06:02:25Z 确认作者 `refs/heads/main` 的 [411ff98 训练脚手架](https://github.com/morecry/SSP/tree/411ff981a8937bafb86f2fe0f41aee10953d96af)，同一北京窗且同家族；[ACL XML 导入 991c259](https://github.com/acl-org/acl-anthology/commit/991c2599e653)对象在 07-09 且确含 `837`，会期、导入钟不当 PDF 精确上线钟。未取得更早已公开的同表；只收 CAsT 局部训练对照，不签答案正确性或成本，不写 Ch76。
- **独立收口范围：** 两处表列、两个新增实稿、一个更早同稿排除；另核 §2 已更正的 DeepMind 首屏可读但不代整站的表述。复用原回执中未变化的 19 个入表及其来源、Books 处置和原抽样。主协调指定非作者读当前文本后方可签 §6。
