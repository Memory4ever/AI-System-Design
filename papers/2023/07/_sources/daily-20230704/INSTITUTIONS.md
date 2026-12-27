# 2023-07-03 北京日窗：机构联查与版本查证收据

对应[日报](../../04/README.md)。统一按 `[2023-07-02T16:00:00Z,2023-07-03T16:00:00Z)` 归窗；期刊日期、榜单、作者栏、网页提交和公开服务端事件分别记录。本文件是作者侧证据，不是独立签收。

## 机构作者联查

按[当版主题表](DISCOVERY.md#主题筛选)对语言、表示、评测、系统及已知补漏中项目相关的 64 个 New/Cross 原件定向核作者；60 个从 exact-v1 HTML 检出作者块，另 4 个看 exact-v1 PDF 首页。对有直接技术相关性的 Replace 回到已读确版，不查受限主题或暂停机构。也取了 [arXiv OAI 普通格式](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXiv&from=2023-07-03&until=2023-07-03&set=cs)作交叉检查：253 条、无续页、未给 affiliation 字段，因此不拿它当机构普查。未出现的机构词也不等作者与该机构没有关系。

| 入口 | 检查到的确版事实 | 停止边界 |
| --- | --- | --- |
| Google Research | #144 PRP、#241 SPAE 已入表；#335 MAGE 当版 v2 是旧家族且可读差额只在致谢。新增署名命中 #54 ReMaX、#55 Neural Matte、#170 Sphere2Vec，见下。旧官方 Atom 窗内 0 仅指博客，不抵销这些论文。 | 只按确版署名和对应官方卡合并，不按后来的公司关系扩大归属。 |
| Google DeepMind | 实取 [06-29 09:38:35 UTC](https://web.archive.org/web/20230629093835id_/https://www.deepmind.com/blog) 与 [07-03 01:27:29 UTC](https://web.archive.org/web/20230703012729id_/https://www.deepmind.com/blog) 原始博客 HTML。对每个博客 href 取其卡片日期，两个页面都是 24 个带日期文章链接和 1 个 RSS 链接，排序后的链接/日期完全相同，最新为 [RoboCat 06-20](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)，并非只有顶部精选。 | 只关闭这些可见博客卡的窗口筛选，不能据此声明机构同期没有其他研究。 |
| Meta / FAIR | [官方博客第 5 页](https://ai.meta.com/blog/?page=5)、[第 6 页](https://ai.meta.com/blog/?page=6)、[第 7 页](https://ai.meta.com/blog/?page=7)核当窗标签：第 6 页的相邻卡为 06-29、07-13、07-14，第 7 页出现 07-18，列表混有置顶或乱序卡。作者交叉检查命中 #244 的 FAIR / Boston University 共同署名，不把合作稿当 Meta 产品公告。 | 原来 07-06 的旧论文卡是出版日视图；此处可关已查官方博客与主题池，不把它们当机构全量发布日志。 |
| ByteDance Seed | 对[官方论文 API 第 1 页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=0&order_desc=true)显式传 `x-tt-locale: en-US`，得 10/11、token 10；[第 2 页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=10&order_desc=true)得 1/11、结束。以 `ArticleMeta.PublishDate` 毫秒归窗，夹界为 #15 PolyVoice（06-13）和 #29 MagicEdit（08-28），英语博客路径已检查；无请求头与 `zh-CN` 同入口都返回 0，不覆盖或推翻 11 条英语收据。#393 [mFTI v2](https://arxiv.org/html/2305.15083v2)的原稿署名有 ByteDance，是已入表的同一修订；作者稿未说 Seed 子团队，目录 11 条也不含它，不另造 Seed 家族。 | 关闭本次明确 locale 下的作者/目录队列；旧计数差异不用于断言历史无遗漏，只有发现具名日窗条目或同参数的旧响应原文才重开局部。 |
| Z.ai / THUDM | [Research](https://www.zhipuai.cn/zh/research)和[发布说明](https://docs.z.ai/release-notes/new-released)没有可直接回放的同期日目录；用已存在的同家族作者代码和制品补查，详见[下节](#zai-确版停止点)。 | 关闭已查系列的可执行队列；不能由这些仓的公开视图推出未公开历史或所有制品。 |

### 本轮补查的边界与待复核建议

- #55 [Training-Free Neural Matte v1](https://arxiv.org/html/2306.17321v1)：v1 首页印 SIGGRAPH Asia 2022 及 ACM DOI [10.1145/3550340.3564230](https://doi.org/10.1145/3550340.3564230)，[Google 作者卡](https://research.google/pubs/training-free-neural-matte-extraction-for-visual-effects/)同列该会及一张图的 trimap 插值方式。以 2022 核心先发排除，不从 2023 arXiv 新榜重新计方法；没有证据显示当窗另有独立技术增量。
- #170 [Sphere2Vec v1](https://arxiv.org/html/2306.17624v1)：原件首页可核 Google 合作署名，§§5–6、9 的有效条件是球面坐标与有地理标签的图像分类。没有改变当前通用位置编码、视觉 token 或推理系统设计的对照；按领域证据边界排除，不把机构署名等同专项入选。
- #54 [ReMaX v1](https://arxiv.org/html/2306.17319v1)：作者建议入选、独立准入未签。不是因 Google 名义；它把训练辅助分支与部署读出拆开，并有针对性反证：§3 的 mask relaxation 改变训练梯度，§4 表 5 有 identity mapping 时保留/删除辅助头都是 52.4 PQ；无 mapping 时是 52.1/51.9。表 7 去 stop-gradient 36.6 且未良好收敛；不能推出任意辅助头可删或通用服务提速，Appendix D 限于受测 panoptic 路线。建议 `MULTIMODAL-REPRESENTATION`，2 + 1 + 2 = 5，仅供日报与独核，不提 Books 写入。
- #244 [Patch Mixing v1](https://arxiv.org/html/2306.17848v1)：作者建议入选、独立准入未签。§2.1、§4.3 和表 1 分开模型架构与训练增广；实际列序为 `IN SMD NVD ROD`。ConvNeXt-T 原版/增广在干净 ImageNet Top-1 同为 82.1，SMD Top-1 47.6→48.9，ROD Top-5 40.4→42.6；Swin-T 的 ROD Top-5 41.9→40.2，ConvNeXt-S 的 ROD Top-5 不动。补充表 3 仅对 SMD 按遮挡程度分层，仍不能抹去 Swin 原有差异；不把热图接近当实现等价，也不作为安全或泛化到任意视觉模型的证据。建议 `WORLDVIEW-REPRESENTATION`，2 + 1 + 2 = 5，仅供日报与独核。

这两笔为机构联查补发现的材料。后续[作者标准审阅](EVIDENCE.md#2-个补发现候选)后已入 §3，独立准入、证据和处置继续交非作者核验。两篇均来自当版 New 行，不按论文首页的收稿字段改归日期。

## Z.ai 确版停止点

**GitHub。** 按 07-02 至 07-05 的日期过滤读取实际默认分支，在嵌入数据读取 `commitsRefRoute` 中的 ref、时间、分页和 `timedOutMessage`。在 [ChatGLM2-6B](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-02&until=2023-07-05) 得 10 条（北京时间 07-02 三条、07-04 七条），无续页。以下默认 main 均有真实 HEAD、非超时、无续页且过滤结果空：[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-07-02&until=2023-07-05)、[VisualGLM](https://github.com/zai-org/VisualGLM-6B/commits/main/?since=2023-07-02&until=2023-07-05)、[THUDM/GLM](https://github.com/THUDM/GLM/commits/main/?since=2023-07-02&until=2023-07-05)、[CogView](https://github.com/zai-org/CogView/commits/main/?since=2023-07-02&until=2023-07-05)、[CogView2](https://github.com/zai-org/CogView2/commits/main/?since=2023-07-02&until=2023-07-05)、[CogVideo](https://github.com/zai-org/CogVideo/commits/main/?since=2023-07-02&until=2023-07-05)、[ImageReward](https://github.com/zai-org/ImageReward/commits/main/?since=2023-07-02&until=2023-07-05)。误试不存在的 master（无 HEAD/分页对象）和 `zai-org/GLM` 的 404 均不入零结果。

**Hugging Face。** 按时间戳明确换算北京时间。下表日期均为服务器展示的 commit UTC；这些字段不是首次公开证明。只检查可能改变模型或运行接口的更新。

| 作者仓 | 边界与停止点 |
| --- | --- |
| [ChatGLM2-6B main](https://huggingface.co/zai-org/chatglm2-6b/commits/main) | [公开 API](https://huggingface.co/api/models/zai-org/chatglm2-6b/commits/main)与网页首 50 一致：紧邻窗前 [c57e892](https://huggingface.co/zai-org/chatglm2-6b/commit/c57e892806dfe383cd5caf09719628788fe96379) 为 07-01 13:03:32，窗后 [31d45da](https://huggingface.co/zai-org/chatglm2-6b/commit/31d45da2d8f14e55f459e15da7e5e57e32dd1e93) 为 07-04 06:22:23；[第 2 页](https://huggingface.co/zai-org/chatglm2-6b/commits/main?p=1)余 3 条已到 06-24，范围内没有 commit。 |
| [ChatGLM2-6B-Int4](https://huggingface.co/zai-org/chatglm2-6b-int4/commits/main) | 23 条无后页，最近夹界为 06-29 03:13:26／07-04 02:48:30。 |
| [ChatGLM2-6B-32K](https://huggingface.co/zai-org/chatglm2-6b-32k/commits/main) | 9 条无后页，最早可见 07-30 14:16:43；用作版本区分，不写成整条长上下文路线首次出现时间。 |
| [ChatGLM-6B](https://huggingface.co/zai-org/chatglm-6b/commits/main)／[VisualGLM-6B](https://huggingface.co/zai-org/visualglm-6b/commits/main) | 前者首 50 已跨到 03 月，夹界为 06-29 03:32:05／07-08 03:04:30（后页更旧，不为本窗继续翻）；后者 12 条无后页，夹界 05-22／2024-08-04。 |

另取 [ChatGLM2 Community offset 50](https://huggingface.co/api/models/zai-org/chatglm2-6b/discussions?p=1)，本页跨 07-26 至 06-27。窗口附近唯一同页可见 PR 是 [#37](https://huggingface.co/zai-org/chatglm2-6b/discussions/37)，07-05T14:24:24Z 建立、关闭而非当窗合并；本窗普通社区问答不算作者技术发布。不以讨论创建时间或仓初始创建时间证明任何文件首次上线。

## 外部保留与恢复条件

| 对象 | 已实查的限定证据与重开条件 |
| --- | --- |
| Qwen | [Qwen 作者介绍](https://qwenlm.github.io/blog/qwen/)文章发布于 2024-01-23，产品表才写 Qwen-7B 2023-08-03 首次开放；[官方选定论文页](https://qwenlm.github.io/publication/)含早年同作者架构，但没有 07-03 当期目录。原站回放未给当期研究原件；PRO 作者单位有 Alibaba，但用的是 LLaMA，不算 Qwen 更新。仅收到可定日的通义作者原稿/同期目录或公开模型制品事件时重开 SRC-QWEN。 |
| DeepSeek | [透明度中心](https://www.deepseek.com/en/transparency/)只列主要已发布模型，[作者组织仓](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=10)最早一批可见项在十月，政府说明只给成立月份；不能据此把 07-03 记为“不适用”。只在具名同期技术稿、归窗的公开事件或精确启用资料出现时重开。 |
| Moonshot | [官方 Blog](https://platform.kimi.com/blog)和[作者组织公开目录](https://github.com/orgs/MoonshotAI/repositories?type=all)是现行入口，不提供可回放的 07-03 公告正文。需要 07-03 日期来源有界的作者稿、同期目录或公开发布事件；不拿后来的模型卡填补。 |
| MiniMax | [当前官方博客](https://www.minimax.io/blog)、[作者组织公开目录](https://github.com/orgs/MiniMax-AI/repositories?type=all)以及披露文件里的月级里程碑不能定位 07-03 技术公告。需要同期原稿或可确认公开日的早期版本/制品，后来的站点索引不算。 |
| OpenVINO Aquila 文章 | 精确 slug 的 [7 月至 10-04 CDX 查档](https://web.archive.org/cdx/search/cdx?url=blog.openvino.ai/blog-posts/aquilachat-7b-language-model-enabling-with-hugging-face-optimum-intel&from=20230701&to=20231004&output=json)返回 `[]`；[以 07-03 请求的 availability](https://archive.org/wayback/available?url=https%3A%2F%2Fblog.openvino.ai%2Fblog-posts%2Faquilachat-7b-language-model-enabling-with-hugging-face-optimum-intel&timestamp=20230703)只指向 2024-09-13 的回放。变体 CDX 有 503，不能把两种结果解释为原稿从未存在。只在取得 07-03 作者/厂商发布的归窗页面或带日期的原始版本时重开文章差额；[独立定日的 HF 制品](REVISIONS.md#aquilachat-7b-可定位的制品更新)仍可复核。 |
| Federated Prompting v2 | [两版表 3–4 的已见差额](REVISIONS.md#arxiv-replace)可核；缺同一运行的样本 ID、分母、正确数和模型版本，或作者公开勘误。只暂停变动原因和性能幅度，不暂停同日报其他材料。不用当前 v2 推测旧版为什么改。 |

用户暂停的腾讯混元不是外部档案遗失；按授权暂停，不查、不替代、不自动重开。
