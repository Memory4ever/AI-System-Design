# 2023-07-14 Daily：来源和首批准入交接

报告日前一北京时间自然日 2023-07-13，UTC `[07-12 16:00, 07-13 16:00)`。当前对话负责报告稿和本目录，非作者另行校准和验收。不使用 arXiv Catchup；不借 07-13 日报或 Weekly 候选替代当前筛选。

## arXiv 同期公告

[实取 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230712160000&to=20230713155959&filter=statuscode%3A200&collapse=digest&fl=timestamp%2Coriginal%2Cdigest) 有 57 行，首 `20230712161839`，末 `20230713150315`。[前界回放](https://web.archive.org/web/20230712161839id_/https://arxiv.org/list/cs/new) 标为 Wed 12 Jul，三个分组 257/55/161；[窗内晚端官方页](https://web.archive.org/web/20230713150315id_/https://arxiv.org/list/cs/new) 标为 Thu 13 Jul，326 New、50 Cross、226 Replace，共 602 个事件槽/601 个 distinct ID。实际按每分组 DL 中每条第一个 abs ID 解析至末项，区分空白、同 ID 引用与额外格式链接；同一 ID 保留事件角色，核重要版本但不重复计家族。尝试最早不同 CDX 摘要 00:36:15Z 的回放超时；不补造切换秒数。07-13 提交记录只辅助判精确版本，不代公告日期。

主题切片：在 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 中按语料与训练/适配、生成和表示、精确 decode、计算预算、视觉打包、规划/执行、评测鲁棒等主题浏览标题，并在匹配与不明确线索读完整摘要。例：#3 `2307.05493` 文本教育任务中使用 ChatGPT，没有模型/系统自治机制；#70 `2307.05643` 水库调度领域结果，不因使用 Transformer 或 RL 扩入。602 是榜面事件槽，不作全文审阅数或候选分母；主题补检实际停止点见下。

### 首批候选

| 榜位/原件 | 约束 → 实际差额 → 设计理由 |
| --- | --- |
| #161 [PPD v1](https://arxiv.org/html/2307.05908v1#S3) | Greedy 当前 token 常要等最后一层；中间层候选可在其它单元预跑下一 token 的前半段，最终 argmax 独占提交；额外分支工作与缩短关键路径不能混算。实证 Table 1 是 Vicuna-13B top-k match，Fig. 2 是代入同层时长和独立命中假设的估算，绝非实机；§4.3 正文写首层 15，表列 10，采用对齐的层 20，不替作者修订。 |
| #264 [SayPlan v1](https://arxiv.org/html/2307.06135v1#S4) | 全图提示消耗上下文，单 LLM 不能靠合法自然语言保证机器人可达；层级展开任务相关子图，路径交给传统求解器，图模拟器反驳不可执行步骤再重规划。图上正确率与机器人执行分开，不能把静态图通过当真实传感或动作保证。 |
| #315 [NaViT v1](https://arxiv.org/html/2307.06304v1#S2) | 固定正方形会损变长宽比，原形状 patch 可拼到整批且以 attention 和 pooling 两个 mask 保独立，额外核对 per-example contrastive consumer。匹配算量时更多图像还同时来自 resolution 和 token drop；不把 mask 当已消除所有密集二次计算。 |
| [Meta Fair-Speech 制品](https://ai.meta.com/datasets/speech-fairness-dataset) | 仅总 WER 会漏掉不同使用人口的误差，发布具自报分组、转录和 7 类数字助手任务的独立测试资产；不复用 [06-07 ICASSP](https://rc.signalprocessingsociety.org/conferences/icassp-2023/spsicassp23vid2187)已有聚类模型或其不同测试人口的收益。 |

需先经独立准入校准；上述证据范围不是全天验收或 Books 写前意见。后批具名 New #90、#134、#165、#195、#198（只看安全过滤评价）、#210、#214、#238、#279、#303（仅检测防御评价）、#310；重点 Replace #435 Contrastive Decoding、#510 DataComp、#557 指令鲁棒性、#577 Distilled Pruning、#590 VampNet，需按实际公告和版本反证处置，不能按名字重收。

### 后批已读线索

- #90 [MoP-CLIP v1](https://arxiv.org/html/2307.05707v1)入选：先核样本是否落在已见域再决定单 prompt 或多 prompt 混合，区别「总选最近已知域」；DomainNet Table 2 的 seen 平均 88.54 对 S-liPrompts 88.65，unseen CA 82.02 对 76.79。不能将 seen AA 与 unseen CA 并成同指标，也不拿未见域的识别当开集置信保证。
- #165 [PGT v1](https://arxiv.org/pdf/2307.05915v1)不入选。独立核 v1 pp. 5–9 的合成监督、偏好和置信级联，未见分离三阶段的匹配对照，概率也未实证校准；定点停止，不以 RAG+RL 词收。
- #210 [ViT fine-tuning invariances v1](https://arxiv.org/pdf/2307.06006v1#page=5)入选：§3.1–3.3 的 STIR 正反比较固定参考模型与层条件，Figure 1 表明早层 CKA 很高但不能推出不变性相同；Figure 4 发现不同任务两种方向的层映射。此为优化合成视角的统计探针，不是信息物理迁移、模型解释完备或 LLM 普遍分层因果。
- #279 [Self-Adaptive LLM-Agent v1](https://arxiv.org/html/2307.06187v1)不准入：把语言模型接到现有 MAPE-K，在小型买卖模拟中实例化，V 节明确只为简单场景、非共享模型与人机干预仍是后续。没有对不同运行时决策或权限边界提供控制对照；不存在“共享 API 凭证必导致 agent 相互读状态”的证据。
- #303 [SeDID v1](https://arxiv.org/html/2307.06272v1#S4)入选，限防御检测的评估边界：依赖可访问的参考模型与生成分布，§4 Tables 1–3 的 AUC/准确率、阈值选择及不同参考情况不能合并为通用真伪检验；不研究检测规避。
- #310 [Instruction Mining v1](https://arxiv.org/html/2307.06290v1#S4)入选：用真实微调验证损失回归选择多维数据代理而非单看大小/主观质量；Fig. 2 是相关性，Table 3 是 OLS 系数、显著性和拟合指标，都不是单样本内在质量标签；留实际小样本再验。

末五确版：#134 [经验共享](https://arxiv.org/html/2307.05834v1#S3) 核任务可分假设与目标奖励达到时的帧数，未等总采样；#195 [量化](https://arxiv.org/html/2307.05972v1#S3) 核训练模拟、实际动态 INT8 和假低比特对照；#198 [防御评价](https://arxiv.org/html/2307.05977v1#S4.T1) 只用分类器代理和普通图像对照；#214 [PolyLM](https://arxiv.org/html/2307.06018v1#S6.SS3) 核增训/语言比例/语料共变，资产用确切提交另核；#238 [VELMA](https://arxiv.org/html/2307.06082v1#S6) 核开发集两个环境和分支另训，不发真实执行保证。[逐项独立回执](INDEPENDENT_DRAFT_REVIEW.md#末五逐项定点结论)保留审阅停止点。

### 具名 Replace 的精确版本

- #435 [Contrastive Decoding v2](https://arxiv.org/pdf/2210.15097v2)与 [v1](https://arxiv.org/pdf/2210.15097v1)：两版均用 expert 和 amateur 条件分布，搜索与采样旧对照不重收（v1 §7.3/App. C 与 v2 §7.3/App. K）；v2 [Appendix H](https://arxiv.org/html/2210.15097v2#A8) 实增 GPT-J/GPT-2 small 共享 tokenizer 的跨家族存在例，只纳入该重要修订，不外推跨 tokenizer。附录 E 是风险声明，无独立安全保证。
- #510 [DataComp v3](https://arxiv.org/pdf/2304.14108v3)与 [v2](https://arxiv.org/pdf/2304.14108v2)：保留固定训练协议比较数据筛选是旧机制。v3 Appendix L、Tables 10–11 新加比较 batch size、等 MAC 的 ViT-B/32 与 ConvNeXt，以及基于共同池/筛选器比较排序；这检查了排序对评价协议敏感性，不是重收 1B 主结果。另见 Appendix H 去重/Fig. 5。作为重要修订候选送审，不重复给家族打分。
- #557 [指令鲁棒性 v2](https://arxiv.org/pdf/2306.11270v2)对 [v1](https://arxiv.org/pdf/2306.11270v1)：四组 held-out 指令退化和 Table 6 软前缀的数值保留，表图移位；新代码/指令链接不改变观察到的结果和安全/兼容边界。复用 [06-22 原始审阅](../../../06/22/README.md#evaluating-the-zero-shot-robustness-of-instruction-tuned-language-models-v1)，不重收该论文；不按日期移动 v1。
- #577 [Distilled Pruning v2](https://arxiv.org/pdf/2307.03364v2)对 [v1](https://arxiv.org/pdf/2307.03364v1)：可提取正文差异为附录 C 投稿 checklist 删除，正文、主图结果和已明写限制无实质增量。
- #590 [VampNet v2](https://arxiv.org/pdf/2307.04686v2)对 [v1](https://arxiv.org/pdf/2307.04686v1)：v1 摘要页和 PDF 首页已列 Rithesh Kumar，v2 只更正版权/推荐引文两处，不是正文作者表更改。masked acoustic token 方法及可提取实验文本不变，不入工程修订。

## 机构窗口的已得原件

- [OpenAI 新闻 RSS](https://openai.com/news/rss.xml)实际按 UTC 解析 `pubDate`，目标窗为空，最近后项是 07-18 07:00Z 的新闻合作；没有同期旧 Research 日档，不以 RSS 空切片替代技术目录。
- Anthropic [历史 News 策展页](https://www.anthropic.com/news?subjects=alignment)在目标日两侧列 [07-11 Claude 2](https://www.anthropic.com/news/claude-2) 与 [07-25 Frontier model security](https://www.anthropic.com/news/frontier-model-security)，不能替代同期 Research 全目录。搜索中提及 07-13 文件的长上下文文章实际为九月发布，排除出日期窗。
- [Google Research 七月末页](https://research.google/blog/2023/07/)目标叶是 [Symbol tuning 说明](https://research.google/blog/symbol-tuning-improves-in-context-learning-in-language-models/)。它把 [2305.08298v1](https://arxiv.org/abs/2305.08298v1) 已公开的符号标签干预再作介绍，不重复收论文机制。[Bard 官方产品说明](https://blog.google/products-and-platforms/products/gemini/google-bard-new-features-update-july-2023/)披露地区、语言和 Lens 的能力开放，不披露新模型机制、切片对照或可靠性证据，不准入。
- [Meta Blog 索引](https://ai.meta.com/blog/?page=6)历史条目夹在 06-29 和 07-14。07-13 [ASR Blog](https://ai.meta.com/blog/improving-fairness-and-robustness-in-speech-recognition/)与 [数据卡](https://ai.meta.com/datasets/speech-fairness-dataset)原件均到手；同期首次数据制品和 06-07 的技术报告不是同一首发事件。卡内是 US 593 位受试者 26,471 条，不等博客算法说的另一个 867 人实验集。FAIR 另按下列窄范围处理。
- [Meta Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-12T16:00:00&before=2023-07-13T15:59:59&per_page=100&_fields=link,date_gmt,title)同 UTC 窗的结构化数组为空，不能否定已确证的 AI Blog 专站数据卡或替代 FAIR 论文。
- [Anthropic Alignment 官方旧文章列表](https://alignment.anthropic.com/)在 2023 七月仅列 07-18 两篇（CoT 干预与问题拆解），不是目标日。该子组与 News 日期夹界均不能替代完整的当期 Research 目录。

### 机构历史入口停止点

以同一 UTC 窗查询研究主页 200 回放；CDX 仅代表捕获索引，不代表机构没有发布。OpenAI/Anthropic 两条实取保存体与正式新闻夹界交叉查；后者继续保留队列覆盖限制。

- OpenAI [07-14 04:35Z 邻窗研究首页](https://web.archive.org/web/20230714043541id_/https://openai.com/research)实际返回旧 Research index，可裁的最后 7 月条目只有 07-06；和上列 RSS 日切共同止于日期夹界。Anthropic [07-11 19:13Z 历史研究页](https://web.archive.org/web/20230711191335id_/https://www.anthropic.com/research)实际正文最后具日研究为 06-29。后者没有可复核的目标窗研究索引；取得同期可裁窗正文或具日作者原件才定点重开。
- Google Research [07-15 回放](https://web.archive.org/web/20230715082624id_/https://research.google/pubs/)返回 Publications 框/筛选，无可裁到 07-13 的论文项；[DeepMind 07-19 回放](https://web.archive.org/web/20230719070251id_/https://www.deepmind.com/research)有策展及旧出版卡片，不是 07-13 日期目录；Blog 的 Symbol tuning 与 Bard 具名稿按上列已闭。恢复条件为有日期、可枚举的同期论文列表或具名原始技术发布。
- Meta [FAIR 07-13 10:03Z 回放](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/)返回有内容的 Publications 首页，当月近期可见卡止于 06-29，另有未来会议日期；首屏不是整站分页，也不能用前半日快照替整日。语音制品已确证，缺的是可裁窗的 FAIR 研究分页或具日同主题原件。
- [Qwen 官方模型表](https://qwenlm.github.io/zh/blog/qwen/)明确开放 Qwen-7B 为 08-03；这只给具名模型线边界，不推断其他内测或阿里术语相近的 PolyLM。DeepSeek 的[作者存档发布表](https://github.com/deepseek-ai/DeepSeek-LLM)为年末、Kimi 的[官方开发者变更史](https://platform.kimi.com/blog/posts/changelog)起于 2024；两旧主页无该窗 200 回放，现代入表最早日期不代历史全部覆盖。各需同期技术原件或可枚举索引，不用创建日证明模型发布。
- [智谱窗口两侧作者提交](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-11&until=2023-07-15)实读六条可见记录：一条是北京时间 07-12 16:52 的 Web Demo 更新，其余 07-14 19:03–19:15；Research 窗内 CDX 空，提交页不代历史研究档。百度同期 [ERNIE develop 提交切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-12&until=2023-07-14)未列可见提交，[自家产品沿革](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)把 ERNIE 3.5 归 05 月，技术博客窗内 CDX 空；仍缺可裁窗的两个历史技术目录，或具日期和机制的作者原件。
- Seed [英语论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实际加 `x-tt-locale: US` 后 `total=11, has_more=false`，其中 ID 15 为北京时间 06-13、ID 29 为 08-28，无窗内条目；[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)同条件 `total=0, has_more=false`。现行回填目录只支持这个查询结果，不代论文初公开。MiMo [发行人原文](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)证明具名线为 2025-04。MiniMax [发行人发布时间表](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)只定 Talkie App 为 6 月、Web 为 12 月，历史技术入口无同期回放。缺 07-13 作者正文/版本，不能按公司或产品月记成果。
- Tencent/Hunyuan 按用户要求未访问，不恢复任何备用入口。

### 本窗有界主题补检

沿 CS 榜叠加 [eess 同期榜](https://web.archive.org/web/20230713155259id_/https://arxiv.org/list/eess/new)的声学模型/离散表示与 [stat 同期榜](https://web.archive.org/web/20230713154519id_/https://arxiv.org/list/stat/new)的校准线索。前者 New/Cross/Replace 为 32/28/34，后者 30/18/38；只取相关主题与具名模糊候选，不逐篇审核整榜。eess Cross #14 LR-MoE 与 #17 语音标注回到 CS New #189/#242，不计两次；eess Replace #33 VampNet 已验上节 CS #590。排除 New `2307.05637` 的 GMM 专用语音前处理、Cross `2307.05527` 的一般生成音频伦理综述和 stat New #15 [多变量校准](https://arxiv.org/abs/2307.05846v1)中仅以天气预报与空间场说明新统计量、无模型/系统主题实证。主题窗口已到这些原始页实际末端；无扩成一般音频或统计论文队列。其余具信号修订按上节父子确版；无以检索服务或 RSS 声称全互联网召回。

原始 CS/eess/stat 页按该顺序 SHA-256：`6944cbb9ae2c584c03828b8b53f49030a0df1fb881b5e771d7164296ad724518`、`69daa57cf41b3cb22c46f569ffe16379cde05d803a2d3b49f879355ee850358c`、`a297c91c6f0ce64e5de61f2ea5458a77bd2a6bdd21f68c4e7d73f7197f837f55`。机构停点与补检新增项单独提交独立回读。
