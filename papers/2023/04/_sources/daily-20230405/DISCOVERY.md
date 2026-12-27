# 2023-04-05 Daily：北京 04-04 首批校准交接

- [官方 arXiv cs/new 日榜 UTC 04-04 01:03:38](https://web.archive.org/web/20230404010338id_/https://arxiv.org/list/cs/new)，[同目录保存原件](20230404.arxiv.20230404010338.html.gz)解压 SHA-256 `e8c54f7af714eb7ce69e641fd97260f3b484166a444620f0cf872bdab91f590a`；实际原页写 Tue 4 Apr、1–890 全页，New 1–486、Cross 487–541、Replace 542–890。窗口为北京 04-04，即 UTC 04-03 16:00 到 04-04 16:00（右端不含），日期不取提交字段。论文身份先按唯一 arXiv ID。
- [DataCite 辅助精确日界](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-04-03T16%3A00%3A00Z+TO+2023-04-04T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)缓存 3 页共 796。没有用它替代日榜或假定 bulk 的 client 字段齐全。[Google Research Atom 日窗](https://blog.research.google/feeds/posts/default?published-min=2023-04-03T16%3A00%3A00Z&published-max=2023-04-04T16%3A00%3A00Z&max-results=50)实读本地共享 `2023-04-04.google.atom.xml` 无 entry。未扩扫 DeepMind/Google Pubs，不访问混元。

## 已读完整题摘的首批

标题按 Transformer、语言模型量化/上下文/评估、GPU/分布式训练/通信与检索双编码、多模态表示/具身等主题收窄，再读下列完整题摘。以下为独立准入请求，不是评测结论。

| 材料 | 建议与边界 |
| --- | --- |
| New #47 [Dense Sparse Retrieval](https://arxiv.org/abs/2304.00114v1) | 拟入选，AGENT-RAG。稀疏的是两塔参数/算子，不等稀疏倒排索引；对照同一检索指标、端到端延迟与模型前向预算，不能把最高速倍率推广。 |
| New #120 [Vision Transformers with Mixed-Resolution Tokenization](https://arxiv.org/abs/2304.00287v1) | 拟入选，MULTIMODAL-REPRESENTATION。用显著性与 quadtree 分配尺度，相对固定网格用同算力比较 patch 人口；待核分区开销、位置身份、模型任务和真实时间。 |
| New #150 [Contrasting Behaviour Summaries](https://arxiv.org/abs/2304.00367v1) | 拟入选，MULTIMODAL-EMBODIED-VLA。选反差轨迹辅助人类识别能力差异、而非单时刻解释；核连续动作实验、人评时限和任务范围，绝不外推真实部署安全。 |
| New #192 [LLMMaps](https://arxiv.org/abs/2304.00457v1) | 待局部校准，PLATFORM-EVALUATION-SYSTEM。亚域分层需要明确标签/分母；若只换可视化、没有丢失结论或实证复核就排除，不把交互好用等同新评价机制。 |
| New #199 [Querying Large Language Models with SQL](https://arxiv.org/abs/2304.00472v1) | 拟入选，AGENT-RAG。以 LLM 作一个物理算子返回待查询关系；区别传统 SQL 保证与生成关系缺失/伪值，核常规只读数据查询的原型边界，不读不采用任何安全攻击用途。 |
| New #284 [Reference-free Text Quality Evaluation](https://arxiv.org/abs/2304.00723v1) | 拟入选，PLATFORM-EVALUATION-SYSTEM。显式打分与直接成对比较不是同一测量；查可比模型、数据集、人类参考及提示/级别条件，不转成模型评估通用排名。 |
| New #290 [SparDL](https://arxiv.org/abs/2304.00737v1) | 拟入选，TRAIN-DISTRIBUTED-TRAINING。top-k 稀疏可能累积恢复稠密，多处分片通信量需一起计费；核 ReduceScatter 的残差延迟/收敛、非二次幂规模与真机端到端，非理论带宽峰值。 |
| New #292 [Measuring and Manipulating Knowledge Representations in Language Models](https://arxiv.org/abs/2304.00740v1) | 拟入选，MODEL-EMBEDDING。把事实读取与隐状态干预作两路验证，检查结构探针不等唯一本体/解释、实际作用域与编辑副作用。 |
| New #412 [KALE](https://arxiv.org/abs/2304.01016v1) | 拟入选，AGENT-RAG。保持离线向量库、只压在线查询塔并重新对齐；与 #47 的稀疏计算不同。待核保持旧索引的条件、在线/离线分账和比较一致性。 |
| New #442 [RPTQ](https://arxiv.org/abs/2304.01089v1) | 拟入选，INFER-TENSORRT-LLM。按激活动态范围重排列入量化簇、可把置换折叠入邻接执行；查不同低比特格式的元数据、舍入误差和真正可运行部分，不宣称普适 3-bit 部署。 |
| New #480 [Baize](https://arxiv.org/abs/2304.01196v1) | 拟入选，TRAIN-SFT。用同一教师在不同对话角色中生成多轮监督再做适配，需查原数据规模、真实多轮持出和复用前提；不采用护栏标签推出安全保证。 |
| Cross #494 [Abstractors](https://arxiv.org/abs/2304.00195v1) | 拟入选，MODEL-SELF-ATTENTION。关系注意力有意分开内容与关系状态，需核结构绑定和受控泛化条件；跨类入口不重复记。 |
| New #245 [Eight Things](https://arxiv.org/abs/2304.00612v1) | 代表性排除：综述已有行为观察，完整摘要无本窗新增机制、配方或独立新试验。 |

其余主题、同源版本和相关 Replace 尚待继续。ASC New #171 有明确较早机构公开线索，仅作跨日同家族去重点，不从新榜移动已有事件。恢复：独立核校准后从 exact-v1 对照与现有 owner 进入审阅，其他入口先做日期和贡献筛选。

## 机构日期与上下游排除

- [OpenAI 同窗 Research index](https://web.archive.org/web/20230404114916id_/https://openai.com/research)实际回放实体为 gzip HTML，解压后题头 `Research index`，20 张带日标签研究卡；最上是 03-17 劳动力研究、03-14 GPT-4，尾项 2022-01-27，未见本窗发布。[News RSS](https://openai.com/news/rss.xml) 1,492 item 过滤北京 04-04 为 0。两者分开列，只覆盖所见同期索引与所见 News，不证明其他发布入口无遗漏。
- 统一以 `from=20230403160000&to=20230404155959&output=json&filter=statuscode:200&limit=6` 对 12 个精确目录查 CDX。OpenAI 有上述实取快照，Anthropic Research、Google Pubs、DeepMind Research、旧 FAIR Publications、Qwen Blog、DeepSeek 主页、Kimi Platform Blog、Z.ai Research、ERNIE Blog 与 MiniMax EN/CN 均返回 HTTP 200 `[]`。Google Atom 本窗无 entry 不代论文档。另取 [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-03T00:00:00&before=2023-04-05T23:59:59&per_page=100&_fields=link,date_gmt,title)实际 2 条，04-05 UTC 8:06:47 的资讯超窗；04-04 UTC 11:00:56 北京 19:00:56 的 Meta Spark 是 AR 文化故事应用，不是已核模型或系统机制发表。Seed 年档四分组 11/0/0/0，均无分页，按 `ArticleMeta.PublishDate` 本窗 0。MiMo 官方 [集团披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)仅限证明此模型线 2025-04 开始，不代表其他小米研究。混元暂停，不扫替代源。
- Google Pubs 按独立目录补判：[官方目录的底层 JSON](https://research.google/static/data/publications-baaf3d823d29bbd536f4d0f0c7d8dc8d76c6b1329d89cb37b093815ee6bcd59c.json)实取 15,042 行、年为 2023 的 152 行。仅在此切片用 Transformer、language model、diffusion、retrieval、distributed training、ViT 搜到 18 个标题线索；schema 只有 `year`，当年 BibTeX 未能以 `2023-04-04`、常见英语或斜线日期表达定到该日。这份现行数据不能覆盖北京自然日、确定榜外不存在或替代 DeepMind 同期目录；不逐查其余年份或主题。
- 当窗 `[1680537600,1680624000)` 本地实读捕获 Git 图 `GIT_NO_LAZY_FETCH=1`，ChatGLM 4 项，ERNIE legacy 0。ChatGLM [#373 原 PR](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/373)标题是 Markdown fenced-block 显示修正，`merged_at=2023-04-04T02:29:14Z` 到 `dev`；不能把它扩成模型运行语义，不挪合并前公开 PR 日期。[#378 原 PR](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/378)于 05:46:50Z 到 `main`，只增加 JittorLLMs 支持链接及 typo，第三方工件另需自身版本与公开链，不从链接替该库确认功能或首发。未把 Git 侧证代机构研究全目录。

## 补充题摘独立校准

同一真实三栏榜已读完整题摘，下面仅为局部准入请求。精确 evidence 待查，不引用标题倍率。

| 当窗 ID | 拟判断 |
| --- | --- |
| [#107 Q-DETR](https://arxiv.org/abs/2304.00253v1) | 拟入选；低位 DETR 先检查 learned query 的分布失真，再核匹配教师前景特征是否独立改善。理论位操作速度不代实机检测。 |
| [#131 Supertoken Video Transformer](https://arxiv.org/abs/2304.00325v1) | 拟入选；中间 video token 按语义合并与固定池化不同，需同 backbone 和数据的匹配效果、实际合并开销。 |
| [#180 SAVC](https://arxiv.org/abs/2304.00426v1) | 拟入选；用预定变化生成虚拟类为后续少样本类留下表示区，需同骨干隔离增强、监督式对比、增量课表的作用。 |
| [#231 DropMAE](https://arxiv.org/abs/2304.00571v1) | 拟入选；抑制同帧 attention 后强迫跨帧匹配，需核等数据、冻结/微调协议以及运动多样性和场景多样性的配对控制。 |
| [#237 Scene Graph Similarity](https://arxiv.org/abs/2304.00590v1) / [#243 Constructive Assimilation](https://arxiv.org/abs/2304.00601v1) | 分开拟入选：图像检索分数不能替 triplet 对错，结构编码是否提供受控增量；教师/生成视图能否补专家变换而非替代，需查等视图和全部额外成本。 |
| [#332 AUDIT](https://arxiv.org/abs/2304.00830v1) | 拟入选；给源音频与编辑指令，以输入/输出差监督保留未编辑区域，查语音/非音乐声效条件、对照和区域保持指标，不取示例音频或生成音乐。 |
| [#373 RePAST](https://arxiv.org/abs/2304.00947v1) / [#385 RegionPLC](https://arxiv.org/abs/2304.00962v1) | 分开拟入选：相对姿态进入 pair attention，目标是参考坐标规约不变而非几何真值；3D 分割用 2D 区域文字做点级对比，需查定位与教师先验消融。 |
| [#405 QUADRo](https://arxiv.org/abs/2304.01003v1) | 拟入选；已有答案作为索引/rerank 上下文的稳定差额需与相同语料的 question-only 对照；不能从检索命中推出生成答案事实可靠。 |
| [#456 ReMoDiffuse](https://arxiv.org/abs/2304.01116v1) / [Cross #529 IDBM](https://arxiv.org/abs/2304.00917v1) | 分开拟入选：运动检索的运动学/语言相似与去噪消费分开，查无检索/仅一种检索及引导尺度；桥混合训练目标允许不同参考动态，有限数据和步数比较不代所有离散精度或算力。 |
| [#413 CLIR baseline](https://arxiv.org/abs/2304.01019v1) | 代表排除：公开可复现的基线整理与工具移植有用，但全文题摘没有指明新排序机制、失败边界或实际推翻既有解释的测量。 |

主协调非作者实读首批，核准 #47/120/150/199/284/290/292/412/442/480，并确认 #245 排除。前九项的 exact-v1 证据落[日报 §4](../../05/README.md#4-证据与知识整合)；#480 Baize 日期先定点回查，未把 arXiv 公告冒作全球首发。补充候选及更版资格尚待非作者校准；机构限可见目录，以同窗第一方原件或可归属发布事件定点重开。

## 具名补读和更版差额

- **#192 LLMMaps** [exact-v1 §§3.1–3.2、6、7.1–7.2](https://arxiv.org/html/2304.00457v1#S3)实际先生成固定领域树，再把问题分派至叶类，保留小分母和空叶与答题正确率；三名领域使用者从结果察觉原题集多个相关子域缺少或偏少，四名开发者访谈评价细分和显示能否理解。不是单换 GUI：分层与计数暴露了总体分数不能代表的覆盖盲区；但没有独立验证标签精度、没有下游错误减少实验，恰当结论是**覆盖诊断**，作者也明确把自评难度加权的所谓 hallucination score 限为演示。不把专家访谈当临床证据。拟 `2 + 1 + 2 = 5`，待非作者核这一窄命题。
- **Cross #494 Abstractors** [exact-v1 §§2.1、3.2、5.1–5.2](https://arxiv.org/html/2304.00195v1#S3.SS2)有实际关系计算：Q/K 来自对象嵌入、V 来自训练可学但不随输入对象内容变化的符号，并把读取限定在变换后内积和 softmax；下游 cross-attention 再消费关系符号。随机 8D 对象 argsort、相同宽度/头数的 Transformer 对照，按训练样本数 10 次试验；另有 SET cards 关系任务。额外 abstractor 层和受控合成对象不能证明任意推理、同成本或唯一关系抽象。拟 `2 + 2 + 2 = 6`，补足榜单短摘后复核，不把这一条当跨类新家族。
- **#480 Baize 归属补查**：[GitHub 仓创建字段](https://api.github.com/repos/project-baize/baize-chatbot)为 `2023-03-31T17:56:03Z`；[精确早期 README](https://github.com/project-baize/baize-chatbot/blob/7b6540971fce98e116ad5b4f618904bae4e290ba/README.md)本身已列 ChatGPT self-chat、LoRA、Quora/StackOverflow 对话语料与 7/13/30B 制品，但该 commit 的时间不单独用于判公开。匿名可见的 HF [7B](https://huggingface.co/api/models/project-baize/baize-lora-7B)、[13B](https://huggingface.co/api/models/project-baize/baize-lora-13B)、[30B](https://huggingface.co/api/models/project-baize/baize-lora-30B)各 `createdAt` 位于 UTC 04-01 10:11 至 12:30，仅作工件存在近界；[GitHub 公共小时流](https://data.gharchive.org/2023-04-01-14.json.gz)实读未匹配当前 repo/已知别名，不是早于本日无公开的证据。exact-v1 [§§3–7](https://arxiv.org/html/2304.01196v1#S3)明确普通数据 111.5k 对话、两类来源与 Alpaca 混用，在指定基模用 LoRA；定性示例含挑选样本，没有受控多轮持出或独立安全保证。保留当窗 arXiv 文档事件为可能的可审计配方公开，不称核心架构/制品首次发布；只在独核确认本次新增披露能改变设计判断时入表，或取得更早明确公开的同机制版本作去重。不采用医疗或不当用途部分。
- **Baize 追加定界**：[原 patch](https://github.com/project-baize/baize-chatbot/commit/7b6540971fce98e116ad5b4f618904bae4e290ba.patch)作者时戳为 `2023-04-01 22:42:11 +0800`；按仓创建与 README 更改的线索，另直接解压到 EOF 的 GHArchive UTC [03-31 17Z](https://data.gharchive.org/2023-03-31-17.json.gz)、[03-31 18Z](https://data.gharchive.org/2023-03-31-18.json.gz)、[04-01 15Z](https://data.gharchive.org/2023-04-01-15.json.gz)、[04-01 16Z](https://data.gharchive.org/2023-04-01-16.json.gz)对两个已知仓别名无记录；不扩为整天或历史不可见断言。[仓议题 #1](https://github.com/project-baize/baize-chatbot/issues/1)原 HTML `datePublished=2023-04-04T04:18:31Z`，只证明当窗公开讨论、且晚于 arXiv 当窗快照，不证制品先公开。精确 README 已分列约 54k/57k、Alpaca 与训练脚本，故不能把同数目和基础配方的正式文档自动算新贡献。剩余独核问题限于 v1 明列配方或定性比较是否增加可行动的独立证据；如不能，拟仅留归属保留项，避免把未经证明的「窗外首发」写成定论。
- **Baize 已确认同期公开仓事实**：[2023-04-04 UTC 01Z GHArchive](https://data.gharchive.org/2023-04-04-1.json.gz)实读到 EOF，按不随改名变化的 repo ID `621934144` 找到 17 条；公共 `WatchEvent 28180120485` UTC `01:18:21Z`，`ForkEvent 28180159531` UTC `01:21:02Z`，[公开 fork](https://api.github.com/repos/LericDax/baizeiken)的仓创建原字段 `01:21:01Z`。`public=true`、`refs/heads/main` 的 `PushEvent 28180220789` UTC `01:25:24Z`（北京 09:25:24）。[绑定的 5872e96](https://github.com/project-baize/baize-chatbot/commit/5872e969c87634fe4c3522b60bcd8846333f082e)只在现成 self-chat、LoRA、Alpaca、三尺寸说明后补一条 arXiv 链接，未改代码/训练路径。原榜抓取已早至 `01:03:38Z`。所以可证同一天的仓可见与论文链路；既不能因此判权重当日首发，也不能认为同日仓推送证实多轮质量。作者建议同家族不重复收两次，只有脚本与确版论文可检验的区别才改变处置。
- **ASC #171 非重复的新实证线索**：北京 03-31 [Meta 官方博客](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/)已披露三段架构、两处实机与 59/60 对 73%；[Meta 论文卡片](https://ai.meta.com/research/publications/adaptive-skill-coordination-for-robotic-mobile-manipulation/)标 March 29，仅见同一摘要附 PDF 链接，当前链接 HTTP 403，卡片标签／当前项目页不能证明全文在该日可读。[本窗 v1 §VI-B](https://arxiv.org/html/2304.00410v1#S6.SS2)新增可审阅的同组模拟反侧：1,500 次整理 episode 摘述完整 ASC 94.9% 对 No-corrective 92.3%，以相同奖励微调技能的分支 43.9%；这组差额不在上述博客、卡片或项目页正文。拟仅核**已有技能是否应直接微调，还是把改变隔离到协调/纠错层**的模拟证据，分数建议 `2 + 2 + 2 = 6`，不重记三段机制、实机 59/60 或安全；若定点恢复较早可公开全文且含同表，则顺延为重复而不动旧日报。待非作者核这一具体增量。
- **Replace #658 LASP v2** [§§3.3–3.5/Table 2](https://arxiv.org/html/2210.01115v2#S4.T2)对 [v1](https://arxiv.org/html/2210.01115v1#S3)：文字到文字的损失与虚拟类在 v1 已有；v2 新增按模板分组的提示、LN 微调后的共享嵌入偏移，并给同协议顺序增量对照。作者用更大的词表测试 distractors 时，只有 LASP-V 训练阶段已经消费那些名字，不是未知类公平零样本收益。建议重要修订仅采组/偏移在受限数据的对照，不重复计原家族分数。
- **典型实际更版排除**：#572 `2110.01709v1→v2` 主正文定位差分为致谢；#663 `2210.03117v2→v3` 主方法和关键表未变；#767 `2301.12865v1→v2` 改写 SMDP 等候代价与背景说明，无新政策或对照；#840 `2303.12748v2→v3`、#883 `2303.17803v1→v2` 主方法与关键表未见变化；#847 `2303.14184v1→v2` 是引用和链接修整；#823 `2303.09184v2` 官方标撤回，不入选、不评分。#839 `2303.12570v1→v2` 迭代检索机制和评价已有，v2 加了 [具名代码仓链接](https://github.com/microsoft/CodeT/tree/main/RepoCoder)，未由链接推可执行实现始发。

| 其他更版原件 | 作者定点结论，待非作者校准 |
| --- | --- |
| #667 [Self-Guided Diffusion v1](https://arxiv.org/html/2210.06462v1) → [v2 §4.1](https://arxiv.org/html/2210.06462v2#S4.SS1) | **拟重要修订。** 旧稿已公开图级簇、框和掩码三路，不重复算方法；新稿 Fig.3 固定 CIFAR100 的 400 个自监督簇并扰乱 25%–100% 的簇归属，另新增 Table 3 的 256² latent 方案：ImageNet-100 自标簇 FID 16.1，GT 类 21.2、无条件 42.1；LSUN-Churches 15.2 对 19.2 无条件，没有可比 GT 类。低分辨率旧 Table 2 的真实标签 FID `10.2`→`9.2` 另有数值变动，不当机制收益。只用新扰动和有限分辨率对照区分「更密条件」与「随意换标签」，外部特征提取、聚类和 tokenizer 全费仍需独立算，不能推自生成框/掩码全面优于真标签。 |
| #696 [Castling-ViT v1](https://arxiv.org/html/2211.10526v1) → [v2 §§3–4](https://arxiv.org/html/2211.10526v2) | **拟排除。** 两版均在训练用稀疏 softmax 辅支补充线性–角度注意力，推理去该支并保局部支；分类、检测和同 backbone 替换注意力的表格核心行同，例如 LCNet-ViT 的 S-320 Lin.-Angular 为 27.0 mAP。新增引用/措辞不是新的上线约束，不由 MACs 承诺实际推理净速。 |
| #701 [MuE v1](https://arxiv.org/html/2211.11152v1) → [v2 §§3–4](https://arxiv.org/html/2211.11152v2) | **拟排除。** 两版均拆编码器的视觉/文字提前退出、用相邻层相似性及解码层损失训练；SNLI-VE/COCO 的消融和期望计算量结果保留。没有看到规则或实施的实质修订，不能将「expected time reduction」或重写的标题变为新墙钟证据。 |
| #733 [ReVeaL v1](https://arxiv.org/html/2212.05221v1) → [v2 Table 3](https://arxiv.org/html/2212.05221v2#S4.T3) | **拟重要修订。** OK-VQA/NoCaps 的核心结果和压缩检索值早已公开；Table 3 把原来的参数量改成按 bf16 假设的三层内存账。最大 ReVeaL 的原 `2.1B` 参数变为 `4.2 GB` 可训练设备参数、`10 GB` 冻结设备参数、`993 GB` CPU/磁盘，而准确率仍 59.1。仅采用设备可训练权重少不等整个检索状态小的受限对照；标红部分非计算路径驻留，不算单卡显存、不能证明访问代价或端到端速度，表也不是现场内存遥测。 |
| #734 [RVT v1 Table 6](https://arxiv.org/html/2212.05598v1#S4.T6) → [v2 Table 6](https://arxiv.org/html/2212.05598v2#S4.T6) | **拟重要修订。** 同一表的括号定义由「仅 backbone、无检测头」变成「`torch.compile` JIT 整个 forward」，原 `4.4` 绝不可和现 `3.7` 当同一指标。v2 内部 T4/batch 1 的 RVT-B Gen1 eager/JIT 10.2/3.7 ms、1 Mpx 11.9/6.1 ms；另增加中间 9.9M 变体，旧 4.4M 标 S、现标 T，训练/质量也变化。只采用同一 v2 模型的执行时差，既不拿作者跨卡基线归因算法，也不把冷启动编译、输入事件到帧或真实控制计入这组 forward。 |

## 书稿写前提案

三段的[独立 PRE 已通过](ADMISSION_AND_PRE_INDEPENDENT.md)。Ch36 SparDL、Ch76 KALE 已按主协调单段授权实际保存；04-20 的 Ch49 POST 通过、释放后，Ch49 RPTQ 也已按指定范围保存，未改变 04-20 的平移段。三段均待本日实际 POST。下列 owner 与相邻正文已读。

**Ch36 `TRAIN-DISTRIBUTED-TRAINING`**：在 `通信压缩必须把编解码写进 Critical Path` 第一段之后、`低精度传输不要求低精度逐跳归约` 之前。现有段讲 payload 与量化误差；补稀疏加和中重新膨胀的 support 及中途误差的实际所有者。

> 每台机器只送 top-k 并不限制它们相加后的支持集：各机选择的位置可以不同，分片的下一个发送者仍可能见到更密的部分和。[SparDL 的有界做法](https://arxiv.org/html/2304.00737v1#S3)在分片规约的中间发送边界重新裁剪，没发出的部分可由执行这次裁剪的 worker 继续保存，而不是另发回最初生产者。这个状态需和分片、轮次及压缩顺序一起恢复；不同汇聚顺序若分别重做 top-k，可能破坏副本一致性。论文的六节点 GbE 比较只验证所设密度与模型；全账还要计坐标、重复选择、残差驻留和到给定质量的累计时间。残差或副本状态不能验证时，保完整规约或已核实的较弱压缩，而不由首跳字节判断收敛与净提速。<!-- source-family:SF-2023-ARXIV-2304-00737 -->

**Ch76 `AGENT-RAG`**：`条件表示随消费者变化，旧对象向量不自动兼容` 下，CAPOT 段之后、L²R 跨代文档段之前。CAPOT 对付输入噪声，KALE 的变化来源是线上编码器结构压缩，L²R 则允许索引混入新旧对象。保留这个区别。

> 也可能是线上查询塔本身过慢，而不是查询语义变了。若离线文档塔和索引已经验收，可以先冻结它们，只剪短查询塔，再让新查询表示在旧空间跟随原查询表示。[KALE 的受限对照](https://arxiv.org/html/2304.01016v1#S4)表明该步骤比直接剪枝能救回一部分召回，收益在小候选集和浅塔较明显；不同语料压缩余量不同，直接联合训练同尺寸双塔仍可能更好。应将原索引、文档编码器、查询学生与对照查询人口一起版本化，分开验目标 top-k 和尾部，以及查询编码、索引访问、校准训练和重新建库全费。不满足质量时回退旧查询塔或重新联合训练，不把能查询同一向量空间当成相同排序或已测服务加速。<!-- source-family:SF-2023-ARXIV-2304-01016 -->

**Ch49 `INFER-TENSORRT-LLM`**：`粒度与校准决定谁共享同一份误差预算` 基础分组段之后、`若只有少数权重拉宽了普通组的范围` 之前。不是对权重例外另开高精度分支，而是改激活分组成员并同时改物理布局。

> 相邻通道不一定具有相近范围，直接按连续下标分组可能让单个大范围通道吃掉整组的精度。[RPTQ](https://arxiv.org/html/2304.01089v1#S4)先按校准的通道范围聚类，再让归一化按该顺序写入、让线性层按相同次序读写对应的权重轴。若 Q/K 使用不同置换，点积就会配错坐标；残差两支也必须回到相同次序。静态预处理只在生产者和消费者同时支持时才省独立重排；校准人口、组尺度/零点、张量布局及额外 workspace 都属同一合约。OPT 的低位 KV 对照和全激活量化是不同路径，不能外推通用 3-bit 执行或服务净提速。若兼容性、误差或全费不合，保普通连续分组或较高精度。<!-- source-family:SF-2023-ARXIV-2304-01089 -->
