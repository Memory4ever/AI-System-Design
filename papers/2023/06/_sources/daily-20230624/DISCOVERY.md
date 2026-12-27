# 2023-06-24 Daily 来源记录

作者线程 `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261` 独占本日稿件及本目录；未写共享 Books、索引或 Learning State。实际检查日 2026-12-22，目标为北京 2023-06-23，UTC `[2023-06-22T16:00Z, 2023-06-23T16:00Z)`。本日未用 Catchup、未查周源、未访问暂停的混元。

## arXiv 日期和范围

- [同窗精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230622160000&to=20230623155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)返回 `[]`，`cs.LG/new` 同窗精确键也为空，均不代表无公告。名义边界前请求实际重定向至 [06-22 01:46:21Z](https://web.archive.org/web/20230622014621id_/https://arxiv.org/list/cs/new) 旧榜，不能误当本窗抓取。
- [相邻日期 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230622&to=20230625&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)首个 06-24 样本自 02:01:54Z；[实取 02:06:31Z 回放](https://web.archive.org/web/20230624020631id_/https://arxiv.org/list/cs/new) 的 `Memento-Datetime` 匹配，原榜标 `Fri, 23 Jun 23`，New/Cross/Replace 为 230/57/152，等同[另一回放 16:04:55Z](https://web.archive.org/web/20230624160455id_/https://arxiv.org/list/cs/new) 的三组计数和有序 ID 指纹 `e4b369ca9a9c4783`（只取每个 `dt` 主 ID，以 LF 连结、无末尾 LF）。按[当期公告说明](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，周四 20:00 EDT 是北京时间周五 08:00；此处榜面日期与登记证据互补，不把周六抓取日期当发布日，也不声称知道实际发布时间。
- [同窗 DataCite 原查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-22T16%3A00%3A00.000Z+TO+2023-06-23T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)返回 `total=668`、实列 668、无 next；按 DOI 与榜面归并。同窗 `arxiv.content` `findable` 的 `registered` 只是 v1 最晚界；修订以 Replacement 公告和精确版本记录确定。668 是所有学科的登记检索边界，不是 CS 命中数，也不用它证明修订覆盖。
- 先按清单的语言模型/推理、表征与多模态生成、训练数据/优化、系统/编译、Agent/IR 主题约束学科，再浏览 New/Cross/Replace 标题并回补相关摘要。用 language model/LLM、attention/Transformer、diffusion、vision-language/multimodal、pretrain/fine-tune、world model、GPU/compiler/cache/serving、scheduler、agent/retrieval 等词只作定位；又核标题补检发现的 CMAB、TaCA、生成检索 OOD、xSIM++、VL-CheckList、CLARA。宽榜 439 行不是都逐项审稿；期刊补录、不同分类交叉不加家族数，未扩展到非主线条目。摘要无正文不能算标准审阅。

## 机构来源及停点

同窗精确 CDX 参数：`from=20230622160000&to=20230623155959&filter=statuscode:200`，URL 键分别查，不把空键解释为网站不存在。

| 来源 | 当日原始入口、检查结果或限制 |
| --- | --- |
| OpenAI | [RSS](https://openai.com/news/rss.xml)在相关日期段截取 06-13 / 06-28，两者间无 06-23；Research 精确 CDX 得 1，同窗[确版 04:05:43Z](https://web.archive.org/web/20230623040543id_/https://openai.com/research) 实回 Research index，是补检现存策展而非正式首发列表。 |
| Anthropic | `anthropic.com/news`、`/research` 两个精确 CDX 空；[当前 News](https://www.anthropic.com/news)页面内嵌资料有 06-13 AI accountability 政策条目，不能据此界定历史研究发布。需同期研究目录或具名原件。 |
| Google AI | [六月博客](https://research.google/blog/2023/06/)12 条，[第二页](https://research.google/blog/2023/06/?page=2)4 条到末页；唯一作者标 06-23 的 [HALP 博文](https://research.google/blog/preference-learning-with-automated-feedback-for-cache-eviction/)另在下节处置。[DeepMind 新闻历史](https://deepmind.google/blog/page/11/)及 `research.google/pubs` 同窗精确键（空）不足作历史书目全覆盖；AudioPaLM 从 exact arXiv v1 核，跨源只计一次。 |
| Meta AI | `research.facebook.com/` CDX 实列 5 份。复取 [06-22 21:19:51Z](https://web.archive.org/web/20230622211951id_/https://research.facebook.com/)、[06-23 01:58:40Z](https://web.archive.org/web/20230623015840id_/https://research.facebook.com/)、[02:53:59Z](https://web.archive.org/web/20230623025359id_/https://research.facebook.com/)、[07:02:04Z](https://web.archive.org/web/20230623070204id_/https://research.facebook.com/) 均六卡同序（绘图动画、多人动作编辑、公共/私有检索、硬盘、点云、手姿）；另实取 [Publications 03:57:57Z](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/) 首屏，卡片日期 06-22/27 夹界，策展抓取不是发布日期。xSIM++ 由 arXiv exact-v1 核，不加计家族。 |
| Qwen | `qwenlm.github.io/` 同窗精确 CDX 空，Qwen、Qwen-VL 两仓日期过滤均空；不代同期书目。 |
| DeepSeek | `www.deepseek.com/` 同窗精确 CDX 空，DeepSeek-Coder 日期过滤空；不代同期书目。 |
| Moonshot | `platform.kimi.com/blog` 同窗精确 CDX 空，MoonshotAI/.github 和 moonshotai.github.io 日期过滤空；不代同期书目。 |
| Hunyuan | 用户暂停，无访问，不从其他入口规避。 |
| Z.ai | `www.zhipuai.cn/zh/research` 同窗精确 CDX 空，ChatGLM-6B 与 ChatGLM2-6B 日期过滤均空，不能据此否定其它发布渠道；已知 ChatGLM2 首发不在 06-23，不把晚发现归入本窗。 |
| Seed | [英文论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)加 `x-tt-locale: US`：第 0 页 10 项、token 10；第 10 页一项、`has_more=false`；06-13（ID 15）与 08-28（ID 29）夹界。英文 `article_type=2` 空，`/en/public_papers` 精确 CDX 空。[旧年筛回放](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)实列同 11 个 ID、声明 12、空 token；第 12 项身份与日期缺失。 |
| 百度 ERNIE | `ernie.baidu.com/blog/zh/` 同窗精确 CDX 空、PaddlePaddle/ERNIE 仓同窗提交过滤空，不能覆盖历史发布。 |
| MiMo | [发行人原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)说明第一款开放 MiMo 推理模型于 2025-04 发布；仅该模型线不适用。 |
| MiniMax | `www.minimaxi.com/blog` 同窗精确 CDX 空、MiniMax-01 仓日期过滤空；仍需当期书目或作者原件。 |

上述九个代码仓使用 [GitHub API 过滤样例](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-06-22T16:00:00Z&until=2023-06-23T15:59:59Z) 的仓默认分支，均返回 `[]`。源码时间不是公开日，空分支不代表机构零命中。

## 已有家族与范围取舍

- HALP：读了当日 Google 博文的机制、反馈训练与生产评价三段，也按需查了具名 [NSDI 2023 正文](https://www.usenix.org/conference/nsdi23/presentation/song-zhenyu)和 [§3–5](https://www.usenix.org/system/files/nsdi23-song-zhenyu.pdf)。廉价 heuristic 先提精简候选，再用 pairwise learned preference 排序；反馈来自随后观察到的对象重访。论文已给同一机制与 YouTube CDN 生产证据，博文不是首发或新实质版本；不把 CDN 末次访问/字节 miss 结论迁移到推理 KV，未触发整个 NSDI 扫描。
- FFCV `2306.12517`：训练加载机制明确相关，不以“只是工程”拒绝。其 arXiv 当窗登记不是同核心资料的第一次出现：[ICLR 2023 公开稿](https://openreview.net/pdf?id=Ew9gIwAQ7wr)已有格式、缓存、JIT、异步输入与 ImageNet 证据，[CVPR 论文页](https://openaccess.thecvf.com/content/CVPR2023/html/Leclerc_FFCV_Accelerating_Training_by_Removing_Data_Bottlenecks_CVPR_2023_paper.html)为同一系。[PyPI 1.0.2](https://pypi.org/pypi/ffcv/1.0.2/json)第一份制品 `2023-03-05T05:42:51.591603Z`，[FFCV-SSL 早稿](https://arxiv.org/pdf/2303.01986v1) §4 已实测依赖原 FFCV，复用其中的异步加载/预处理边界；制品日期不是 CVPR 正文发表日期。保留本窗镜像身份，不把 20 分钟重算成新机制。
- 明确域用法样本：`2306.12436`（流行病时空图模型）、`2306.12659`（金融情感指令微调）、`2306.12737`（SAM 医疗分割）、`2306.12802`（药物图谱）、`2306.12951`（社交平台情绪分析）、`2306.13089`（分子预测）、`2306.12670`（最优模型更新只论证指定正则 ERM，实证 SVM 与 logistic regression，非深模型低秩更新）。`2306.12643` 是已有代码生成模型在行异常标签上的应用；`2306.12654` 是既有规划代理的领域迁移；`2306.13033` 为风险梳理，无本窗系统实证。`2306.13002` §7–8 的 NAS Parallel Benchmarks/HPC 代码实验没有模型算子或相关端到端负载，不能给出本项目编译选型证据，不采用速度数。`2306.13041` 为研究议程与综述，不是新的评价对照。
- 语义边界样本：`2306.12913` 将 x-vector/wav2vec 读入已有语种分段框架，主要差异来自合成与真实 code-switch 及类不均，未给新的端到端音频模型接口；`2306.12867` 已有 stochastic regeneration 应用于风噪与指定膜非线性；`2306.12681` 扩散替代一次性深度体积回归、验证 MVS/SSC，但因果状态或跨通用生成任务的增量未证；`2306.12705` 用视觉与人工材质属性合成特定触觉域的分类特征，无下游控制验证；`2306.13076` 单个情绪分类语料上架构互有长短，不支持跨模态交互新结论。`2306.12603` 分布式覆盖博弈的信息披露定理在指定收益/均衡假设下有效，未将其均衡保证套到 LLM/工具交互；`2306.12926` 的 swarm 状态预测仅在指定集体运输验证，不当通用代理协同结论。`2306.12790` 和 `2306.12941` 不取攻击细节；后者防御侧对照是专门分割网络的鲁棒 backbone 迁移，未据此作一般模型或上线保证。跨列中的 `2306.12438`（病理专家反馈应用）与 `2306.12776`（地球物理反演）不扩展暂缓领域。

## New 日期核算与候选边界

下表 ID 均在原榜 New 段，读取对应 `/abs/<ID>v1` Submission history 和上方 DataCite 同一 `10.48550/arxiv.<ID>`（`arxiv.content`、`findable`）。每项提交都在 `06-21 18:00Z` 至 `06-22 18:00Z` 的同一截止批，最早名义界为 `06-23 00:00Z`。最晚界是各行的 `registered`，两界均落北京 06-23，不用登记字段冒充实际公告时刻。该表是原始 arXiv 日期记录，不是入选表：#91（`12691`）较早会议正文公开日不可裁；#192（`12983`）无可分离的独立防御评价，均按[日报 §5](../../24/README.md#5-缺口与下一步)隔离。两行保留原始日期，不签首发候选。

| 2306.ID | v1 提交 UTC（2023 年） | 登记 UTC（均 06-23） |
| --- | --- | --- |
| 12509 | 06-21 18:45:56 | 01:01:23 |
| 12511 | 06-21 18:49:22 | 01:01:27 |
| 12552 | 06-21 20:36:55 | 01:02:38 |
| 12554 | 06-21 20:47:23 | 01:02:41 |
| 12567 | 06-21 21:04:11 | 01:03:03 |
| 12577 | 06-21 21:26:19 | 01:03:20 |
| 12587 | 06-21 22:00:03 | 01:03:36 |
| 12599 | 06-21 22:41:58 | 01:03:56 |
| 12601 | 06-21 22:58:10 | 01:04:00 |
| 12619 | 06-22 01:14:47 | 01:04:29 |
| 12642 | 06-22 03:00:24 | 01:05:09 |
| 12672 | 06-22 05:14:00 | 01:05:59 |
| 12673 | 06-22 05:16:58 | 01:06:02 |
| 12677 | 06-22 05:48:22 | 01:06:09 |
| 12691 | 06-22 06:33:12 | 01:06:32 |
| 12725 | 06-22 07:57:19 | 01:07:32 |
| 12756 | 06-22 09:18:52 | 01:08:30 |
| 12766 | 06-22 09:42:54 | 01:08:46 |
| 12795 | 06-22 10:53:10 | 01:09:32 |
| 12816 | 06-22 11:31:11 | 01:10:07 |
| 12830 | 06-22 12:04:49 | 01:10:30 |
| 12860 | 06-22 13:14:59 | 01:11:20 |
| 12881 | 06-22 13:44:40 | 01:11:54 |
| 12907 | 06-22 14:20:15 | 01:12:36 |
| 12925 | 06-22 14:37:54 | 01:13:05 |
| 12929 | 06-22 14:39:04 | 01:13:11 |
| 12983 | 06-22 15:41:15 | 01:14:37 |
| 13063 | 06-22 17:31:44 | 01:16:50 |
| 13078 | 06-22 17:51:05 | 01:17:14 |

## Replacement 处置和非作者交接

- 当窗入选的实质修订是 [TranS4mer v2](https://arxiv.org/abs/2212.14427v2)（提交 06-21 22:44:37Z）、[ToolkenGPT v2](https://arxiv.org/abs/2305.11554v2)（06-22 07:58:56Z）和 #311 [VL-CheckList v2](https://arxiv.org/abs/2207.00221v2)。三者以当期榜 Replacement 与各自版史核定，不套 v1 DOI 登记或重计分；#384 [KG 风险 v2](https://arxiv.org/abs/2305.02383v2)（保留原提交 06-22 06:17:30Z）不入正面候选，原因见报告 §5。
- #311 [v1 表 2](https://arxiv.org/html/2207.00221v1#S5.T2) 与 [v2 表 2](https://arxiv.org/html/2207.00221v2#S4.T2)的 OSCAR/ViLT 名次反转。除了折叠或移除部分分集报表，v2 明确改变了部分数据与比较数值，不能写成重排或单一原因的效果；修改后的数据不与旧表混算。
- #389 [MAPS v1](https://arxiv.org/html/2305.04118v1)与 [v2 §4.3 表 4](https://arxiv.org/html/2305.04118v2#S4.SS3)：新增了同一中译英词义歧义子集对照，不是纯润色；既有知识生成、分路翻译和重排未变，单任务 61.5/65.5 的歧义正确率不改变跨任务适用边界，也无等总调用成本对照。按[非作者局部准入](INDEPENDENT_EVIDENCE_B.md#389-独立准入结论)不重收。
- 其它确版对照：`2304.13994` v3 补 tokenizer 与 perplexity 说明而未重估训练；`2305.04474` v3 主要致谢与排版，后来标题/版次不进本窗；`2305.14720` v2 改引用/示例文字，没改变控图和主要对照；`2306.10359` v2 排版细节，后续 v3 不移入；`2306.10376` v3 可提取正文与 v2 相同，除日期和版本标记；`2211.15359` v2 补正式论文信息，核心表数字不变；`2303.04091` v3 文本无实质差。`2306.09442` v2 红队文的差异为致谢/版式，不审或传递攻击步骤。`2305.05480` v2 明示 withdrawn，不入选、不评分；后续恢复版不归本窗。只检查具名信号与分层样本，不声称深读 152 条。
- 作者回修后的 [§3/§4](../../24/README.md#3-候选与判断)为 27 New + 3 Replace；日期、机构保留、证据和 Books 处置以非作者实际复核为准。
