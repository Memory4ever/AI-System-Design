# 2023-05-31 日报作者停点

当前：[整日复核完成](../../31/README.md#6-复核)。历史候选措辞、早期恢复顺序和旧提案只用于溯源；最终边界见[尾批及来源停止点](TAIL_EVIDENCE.md)，两处 Books 已[实际 POST](BOOKS_POST_INDEPENDENT.md)通过。

## 窗口、公告与停止范围

- 北京 05-30 为 UTC `[2023-05-29T16:00:00Z, 2023-05-30T16:00:00Z)`。[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230530&to=20230530&filter=statuscode%3A200&output=json&fl=timestamp,digest)定位 [02:01:39Z](https://web.archive.org/web/20230530020139id_/https://arxiv.org/list/cs/new)和 [15:10:14Z](https://web.archive.org/web/20230530151014id_/http://arxiv.org/list/cs/new)真实回放。两份实际 dateline 均为 `Tue, 30 May 23`，New 1–555、Cross 556–619、Replace 620–1039；2000 页限内实际合计 1039 个 `/abs/` ID 且同序，原件 SHA-256 分别为 `e80679e24bb232f5eb4bc93deacce31dc84cd91d50c640232a62f83a9a70e868`、`18f0fdb4791251bcb29f66637b28c45f3199678019b1208dc1cefe98d3f56aae`。摘要候选以证实的 New 属本窗，不以初次提交时刻判定。
- 协调缓存为 [前半段 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-29T16%3A00%3A00Z+TO+2023-05-30T08%3A00%3A00Z%7D&sort=doi&page%5Bsize%5D=180&page%5Bnumber%5D=1) 7 页及[后半段 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-30T08%3A00%3A00Z+TO+2023-05-30T16%3A00%3A00Z%7D&sort=doi&page%5Bsize%5D=180&page%5Bnumber%5D=1) 1 页，`sort=doi`、页大小 180。实读 `20230530.datacite.json.gz`，`registered_beijing_day=2023-05-30`、整查询 1161 唯一 DOI/8 页，登记时刻 `2023-05-30T01:13:44Z`～`01:41:06Z`；619 个 ID 与 New/Cross/Replace 合集相交，不作 619 次首发判断。需要用于日期推断时另取精确 DOI client/状态/时刻，不把横跨 arXiv 分类的注册集合当作官方上市榜或必须审阅的队列。
- CL/LG/AI 查基础语言模型、模型压缩、指令/偏好后训练、推理可靠性；CV/RO 查跨模态表示、生成及受控 Agent；IR/MA 查 RAG、上下文知识与多步规划；DC/AR/PL/OS/PF 查优化器内存、执行、调度和通信。此文件保留首轮已读确版题摘及历史停点；后续 Cross、相关 Replace 和定向标题扫查以[尾批记录](TAIL_EVIDENCE.md)为准，不把宽榜扩为普查整类。

## 首批准入校准请求

均已读作者精确 v1 的完整题目和摘要，并对上两份实际 New 公告。首次证据结论和准确数字尚不在本表；拟评分只描述要核验的命题。

| 顺序及原版 | 拟纳入理由及最低深度 | 证据与 Books 拟边界 |
| --- | --- | --- |
| #552 [Direct Preference Optimization](https://arxiv.org/abs/2305.18290v1) | 将显式奖励模型/策略优化的分段做法转为以参考策略为中心的成对比较；3+3+3=9 | 精确读目标推导的假设、表/图对照及固定 reference；`TRAIN-DPO` Ch34 已有公式、训练分工和选择约束，确认 v1 内容后判断已有覆盖，不为经典名声重复写入。 |
| #98 [Fine-Tuning Language Models with Just Forward Passes](https://arxiv.org/abs/2305.17333v1) | 无法容纳反向激活时以成对前向估计更新方向；3+2+2=7 | 核显存、训练步数/墙钟、目标可微性、随机扰动及实际大模型设置；前向微调与 LoRA 的参数子空间不是一件事，owner 拟 `TRAIN-PRETRAINING` Ch28，并确认与学习目标及系统限额的衔接。 |
| #385 [LLM-QAT](https://arxiv.org/abs/2305.17888v1) | 缺原训练语料时用模型自产数据做 QAT，开始同时测权重、激活与 KV；3+2+2=7 | 只看对应精度/模型条件、质量和成本；`INFER-TENSORRT-LLM` Ch49 比较 QAT 与可执行后端，不能把模拟低位误差当真实 kernel 加速。 |
| #400 [FairEval](https://arxiv.org/abs/2305.17926v1) 与 #247 [Reward Collapse](https://arxiv.org/abs/2305.17608v1) | 分别测答案交换顺序对模型评分的影响，以及排名损失下不同 prompt 奖励分布的坍缩；两项各 2+2+2=6，系统判据不同 | `PLATFORM-EVALUATION-SYSTEM` Ch66 / `TRAIN-RLHF` Ch31；核 position balance 或 reward model 的 prompt-aware 训练对照，不把后者写成 PPO 实验或普遍偏好真值。 |
| #40 [Generating Images with Multimodal Language Models](https://arxiv.org/abs/2305.17216v1)、#58 [Lazy Learners](https://arxiv.org/abs/2305.17256v1)、#156 [FISEdit](https://arxiv.org/abs/2305.17423v1) | 分别核将语言表示映到现有生成器、few-shot prompt 的虚假特征与大小模型差异、局部图像编辑的复用计算。2+2+2=6、2+1+2=5、2+2+2=6 | 必须将文字接口与像素生成、分类/抽取中的捷径反例与真实任务技能、局部稀疏步骤与实际部署成本分别对照；不读取或生成非所需媒体。 |
| #96 [AAR Plug-In Retriever](https://arxiv.org/abs/2305.17331v1) 与 #169 [Fine-Tuning in Tiny Subspaces](https://arxiv.org/abs/2305.17446v1) | 接收端可消费的证据与一般相似度不同；子空间更新能控制训练可达方向又不等任意小表示。各 2+2+2=6 | `AGENT-RAG` Ch76 / `TRAIN-LORA` Ch30，分别核跨模型迁移与不同参数预算，配平完整适配及推理代价。 |
| #530 [Hallucinating References](https://arxiv.org/abs/2305.18248v1)、#84 [Beyond Positive Scaling](https://arxiv.org/abs/2305.17311v1) 与 #487 [Do Models Know What They Don't Know?](https://arxiv.org/abs/2305.18153v1) | 分别用引用可查性、否定语义负向切片与自识别未知纠正单总分解释。各 2+1+2=5 | 跨模型/任务的协议单列；不把合成或受筛总体估计成自然发生率，也不把自报不确定性当校准本身。 |
| #138 [SwiftSage](https://arxiv.org/abs/2305.17390v1) 与 #63 [Honey, I Shrunk the Language](https://arxiv.org/abs/2305.17266v1) | 分别把快速动作候选与昂贵规划交替，或在减小词表、百万级参数的 MLM 预训练中检验幂律失配。各 2+2+2=6 | 前者只核良性互动模拟器中的调度和代价，不做真实科学应用；后者要分开词表、模型形状和 FLOPs，不将低预算弯折点外推到现代 decoder。 |

#469 [综述中的综述](https://arxiv.org/abs/2305.18086v1)完整题摘聚合跨领域 ChatGPT 应用综述和文献计量，不提供评价干预或训练实现对照，不作为技术候选。

后续已完整读取精确 v1 题摘，核同一榜的 New 步骤；仍是作者拟判断，不计标准证据审阅：

- #5 [GITM](https://arxiv.org/abs/2305.17144v1)：同 Minecraft 沙箱内固定动作接口，比较长程计划执行与文本状态/记忆支持；不能外推开放世界或把所用语言模型计算成本写成无需 GPU。
- #19 [Multilingual Tokenization](https://arxiv.org/abs/2305.17179v1)：共享词表词项对词级/句级任务的影响方向不同，须拆语言覆盖、重叠指标及模型/语料规模，不能由共享词项数预测跨语回归。
- #210 [PuMer](https://arxiv.org/abs/2305.17530v1)与 #428 [DiffRate](https://arxiv.org/abs/2305.17997v1)：前者用文本条件筛图 token 并按模态合并，后者在视觉 Transformer 学各层压缩率；独立核固定质量、被省的是中间 token 还是线上 padding/推理时间、硬件及输入形状。不是重复家族。
- #219 [CounterFact+](https://arxiv.org/abs/2305.17553v1)：编辑权重后，固定预编辑邻居题会漏局部副作用；对照动态测试与分布级 KL 度量，限良性事实更新和防御性独立评估。
- #285 [Plug-and-Play Knowledge Injection](https://arxiv.org/abs/2305.17691v1)：冻结现有下游模型，拟合外部知识映射以输入 embedding 的方式使用；没有在线外部索引刷新结论，不把插件与改权重当一件事。#524 [Weak Teacher Distillation](https://arxiv.org/abs/2305.18239v1)需核学生初始化、蒸馏系数和教师强度是否配平。
- #553 [Mix-of-Show](https://arxiv.org/abs/2305.18292v1)有独立 LoRA 的融合及多概念相互冲突控制；不引用「无限概念」为已测。#555 [RAPHAEL](https://arxiv.org/abs/2305.18295v1)的空间/步数路由有架构增量，须独立查训练和路由预算及同配消融，不能把整模型在更多 A100 训练后的最终 FID 归给 MoE。
- #320 [Pragmatic Speaker](https://arxiv.org/abs/2305.17760v1)不因类比快与慢而准入，现为定点判定：有无可独立验证的模型行为反证，以及该概率刻画是否提出与原模型不等价的预测。#212 [PFNs for BO](https://arxiv.org/abs/2305.17535v1)为有意义的后验替代，但本窗看见的是通用黑盒优化/HPO 测试集，没有基础模型训练、推理或扩规模设计的实际新边界，不收为大模型优化器变更。

## 当窗机构原件

- [OpenAI News RSS](https://openai.com/news/rss.xml) 的现行 1492 项中，逐项按原 GMT 过滤本窗为 0；相邻 Process Supervision 为 05-31 07:00 UTC，出窗，不另建日期报告。这只证可见 feed 的时间切片。
- [Google Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-29T16%3A00%3A00Z&published-max=2023-05-30T16%3A00%3A00Z&max-results=50)解析为零 entry。[Research Publications UTC 05-30 20:36 邻档](https://web.archive.org/web/20230530203634id_/https://research.google/pubs/)在北京时间已出窗，真页面仅提供脚本壳；其原 JSON `publications-9b0a415399d386eaca03d72b30f94733865268f1e39873e00a9373685b185739.json` 定点回放为 404。[DeepMind Research 同日回放](https://web.archive.org/web/20230530075627id_/https://www.deepmind.com/research)的 DOM 25 条；独立 [Publications 02:11:51Z](https://web.archive.org/web/20230530021151id_/https://www.deepmind.com/research/publications)完整 148,928 字节，实际也是 25 条，最新同是 05-29 AAMAS 通用博弈 RL，最早 01-25。[目录次页](https://web.archive.org/web/20230529095400id_/https://www.deepmind.com/research/publications?a9786241_page=2)实际回放为前日、在 01-20 及更早处继续，形成局部停止依据。从数据库卡片日期不能还原所有材料的首次发布；Atom 零不替代 Google Publications 日期层或未来未收录材料。
- [Meta Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-29T00:00:00&before=2023-05-31T23:59:59&per_page=100&_fields=link,date,date_gmt,title)共 3 条；两条 GMT 05-31 16:XX 皆出窗，唯一窗内 [Meta Spark Garden](https://about.fb.com/news/2023/05/using-spark-ar-to-power-the-rare-space-garden-experience/) `2023-05-30T12:41:22Z` 已读正文，为 AR 展示应用，无新增基础模型、训练机制或推理系统证据。新闻切片不代表 FAIR 研究目录完整。
- [Seed 年档接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文学术/博客（`1/2`）按 `x-tt-locale: US/CN` 四份实际原件分别为 11/0/0/0，`has_more=false`，`ArticleMeta.PublishDate` 时间戳换成北京时间后 05-30 各为零。不等同期作者发布全量，也不是从后续博客年月标签倒推。
- 先前 [ChatGLM](https://github.com/THUDM/ChatGLM-6B/commits/main/?since=2023-05-29&until=2023-05-31)与 [ERNIE](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-29&until=2023-05-31)两日期入口返回 429；本轮实际读到两 HTML 200 嵌入 `commitGroups=[]`，两严格 UTC 日期 API 也 200 `[]`，链接见[§2](../../31/README.md#2-来源覆盖)。仅可证明该分支和可达历史，不代机构级研究。混元保持暂停，未查询。
- Wayback 精确 `www.anthropic.com/research` 的 05-28～06-02 CDX 为 `[]`；[06-09 03:15:42Z 真回放](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research)读取 19 个具日期链接，五月两项为 05-24、邻近另有 05-04，未见 05-30 标签。仅限后邻可见研究索引，不是 05-30 当天机构零研究。
- FAIR 新域精确 CDX 为 `[]`，旧 [Meta 出版目录 05-30 06:47:24Z](https://web.archive.org/web/20230530064724id_/https://research.facebook.com/publications/)真回放有 10 个带日期技术卡，标签为 06-19 至 08-06，可能是会议日期。实际 [Load More 回放](https://web.archive.org/web/20230609171601id_/https://research.facebook.com/publications/page/1/?s)被重定向到 06-09，只重复晚期标签区间，05-30 的 page/2 为 404。Newsroom 与此根目录不能补出技术项目的历史发布日；若得生成日期或 May 页再定点重开。
- 本窗使用 [Qwen 官方仓 README](https://github.com/QwenLM/Qwen)的已显示 2023 技术发布序列、[DeepSeek-Coder 仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建时间 `2023-10-20T06:38:01Z`、[Moonshot 官网](https://www.moonshot.cn/)现有产品线、[MiniMax 官方 Blog](https://www.minimax.io/blog)当前研究切片，均不能裁成北京 05-30 的技术档案；仅 MiMo [官方目录](https://mimo.xiaomi.com/)明确所列模型线从 2025 开始。共用身份记录不作当日正面或零结果证据。
- 定范围的 CDX 复取使用 `matchType=exact&from=20230529160000&to=20230530155959&filter=statuscode:200&output=json&fl=timestamp,original,digest`。`www.anthropic.com/research`、`research.google/pubs/`、`ai.meta.com/research/`、`qwenlm.github.io/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.minimax.io/blog`、`www.zhipuai.cn/zh/research`、`ernie.baidu.com/blog/zh/` 均为 HTTP 200 的空 CDX；`www.deepmind.com/research` 以同口径返回 01:41:54Z、07:56:27Z 两条，实读后一个根目录及已恢复的具体 publications 分页。未读前一个根实体，不把定位等同证据。

## 版本对恢复

初版的六项重要差额经[首批独立复核](FIRST_FINAL_INDEPENDENT.md)，采用 #668 REx、#738 VIMA、#804 Parsel、#941 Vcc、#1014 Optimal Boundary Conditions。#941 采用新增 MRA base 4K，不重计旧 MultiNews；#671 Composable Primitive Concepts v2→v3 的 arXiv 正文差额已证实，但隔离跨来源采用，不计入本窗，[恢复条件见日报 §5](../../31/README.md#5-缺口与下一步)。原榜仅证明当窗发布该修订事件，版本史按提交窗及更晚提交的排除识别版本，不能用提交时间替代公告时刻。

- #797 Training Trajectories [v1](https://arxiv.org/pdf/2212.09803v1)→[v2](https://arxiv.org/pdf/2212.09803v2)：v2 §5.4 写出终点跨度与轨迹相异的讨论，但 v1 §5.3 末已经说明该结论且 App.D.4/Figs 17/18 已有按任务轨迹；图中代表切片及 Table 9 分组可对回，未发现足以重计的修订。v3 提交 `05-30T03:33:27Z` 晚于本日首回放 `02:01:39Z`，不是首份回放事件的可用版本。
- #801 When Not to Trust Language Models [v1](https://arxiv.org/pdf/2212.10511v1)→[v2](https://arxiv.org/pdf/2212.10511v2)：新稿整理论证，既有 POPQA 成败四格反例（仅检索后失败 10%，recall@1 .14）及示例附表在 v1 已有。先保留为定点候选排除，非作者可重开实际新增检索器/模型的差额；不把章节重排或后续 v3 当新实验。
- #988 Response Length Perception [v1](https://arxiv.org/pdf/2305.13144v1)→[v2](https://arxiv.org/pdf/2305.13144v2)：原已有估长独立调用、失败收集重算、变 batch、指令负载数据与 KV offload 的局限。v2 可见提交加代码入口及编辑，不以链接推断代码同日首次发布；本次未见同条件试验的新设计结果。
- #1019 Dynamic Context Pruning [v1](https://arxiv.org/pdf/2305.15805v1)→[v2](https://arxiv.org/pdf/2305.15805v2)：对读机制、稀疏反侧和正文差异，仅通讯/作者注与版面印记，不重计。
- #810 Context Length Probing [v2](https://arxiv.org/pdf/2212.14815v2)→[v3](https://arxiv.org/pdf/2212.14815v3)：Appendix A.1 的历史索引从 `x[n-c]` 改为 `x[n-c+1]`，与给定 `c` 个 token 的 Fig.7 口径相符，保留纠错；前版已有 stride、降采样仅保全局长度切片及换取局部细节损失的说明，未见新的算法或统计实证，不把纠字写成新结论。
- #814 InPars-v2 [v3](https://arxiv.org/pdf/2301.01820v3)→[v4](https://arxiv.org/pdf/2301.01820v4)：实际差异限若干署名机构前缀和版本印记，PDF 四页正文和排名评价不变。
- #972 AMPLIFY [v1](https://arxiv.org/pdf/2305.11426v1)→[v2](https://arxiv.org/pdf/2305.11426v2)：原虚拟底座归因、选反例、提示合成已经在 [05-23 的原稿](../../23/README.md#4-证据与知识整合)核过。逐比 v1/v2 §4 和 Table 5，GPT-2/BERT 的微调对照及结果均已在 v1，正文主要编辑文字与参考来源；不重计，不改变归因不等忠实说明的原界限。
- #1002 LoReTTa [精确 v2](https://arxiv.org/abs/2305.14243v2)版史实际标为 `(withdrawn)`，评论说明将修订；PDF/HTML 没有可用 v2，按明确撤回而非访问故障隔离，不评分、不用别版重构或计入本日。v1 是另一事件、后来 v3 又是另一版，不因 v2 撤回推断整家族各版本同一状态。
- #1038 NavGPT [v1](https://arxiv.org/pdf/2305.16986v1)→[v2](https://arxiv.org/pdf/2305.16986v2)：§4.2 把原本已是 GPT-4 的 R2R 零样本比较写明，Table 1 不变；普通室内路线的附录场景文本替换是示例厘清，不是机器人实测或新消融。
- 另外五个精确版本对 #779、#906、#922、#987、#1017 已在[尾批](TAIL_EVIDENCE.md)闭合作者证据：前两项拟纳入，后三项排除。#1017 限防御性运维，未采用操作性细节。

## Cross 定点去留

- #618 [Learning Two-Layer Neural Networks, One (Giant) Step at a Time](https://arxiv.org/abs/2305.18270v1)原榜及 memento 完整题摘要已读。大 batch 能一次观察的 Hermite 方向与少量更新后能逐步出现的新特征不是同一预算，拟核 `WORLDVIEW-WHY-MODELS-LEARN` Ch4，2+2+2=6。只检验其两层网络、假设分布、迭代数和样本量量级，不推真实 decoder 收敛或通用 batch 处方。精确 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.18270) `arxiv.content/findable`，唯一 v1 提交 `2023-05-29T17:43:44Z`；官方日程下界 `05-30T00:00:00Z`，`registered` 上界 `05-30T01:40:29.000Z`，均属北京 05-30；仅限 arXiv 首次公告日。采用证据已有[分组独立复核](TAIL_FINAL_INDEPENDENT.md)。
- #585 [On Neural Networks as Infinite Tree-Structured Probabilistic Graphical Models](https://arxiv.org/abs/2305.17583v1)原榜与精确 v1 题摘已读：无穷树概率视图解读一般网络近似推断；潜在合并 PGM/DNN 算法未在题摘提出具名训练/表示或推理设计对照，暂作代表排除。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.17583) `arxiv.content/findable`；唯一 v1 提交 `2023-05-27T21:32:28Z`，日程下界 `05-30T00:00:00Z`，登记上界 `05-30T01:24:22.000Z`，同一北京 05-30。#606 只作标题层范围排除，不继续审读；#610/#617 按原榜题目是领域分类应用，不列作基础模型机制。

**历史停点（已续完）：** 初版从 DPO/MeZO/LLM-QAT 的确版定位续至 26 个 v1 及 6 个修订。尾批与异源隔离后为 34 个 v1 和 7 个采用修订，作者来源工作、Books 和[整日独立复核](../../31/README.md#6-复核)均结束。

## 05-31 作者交接

主协调收回原作者本日写入权，由 05-11～05-19 切片作者独占续写。保留 [26 项准入记录](ADMISSION_INDEPENDENT.md)及其形成时身份；接任作者未据以前的复核身份自签。原公告和来源窗口不动。[Ch49](LLM_QAT_BOOKS_PROPOSAL.md)和 [Ch31](REWARD_COLLAPSE_BOOKS_PROPOSAL.md)两处取得独立 [PRE](BOOKS_PRE_INDEPENDENT.md)及共享位置授权，已实写并通过独立 [POST](BOOKS_POST_INDEPENDENT.md)，书位释放。三份采用、修订、来源回执汇总见[日报 §6](../../31/README.md#6-复核)，不重复打开本日。
