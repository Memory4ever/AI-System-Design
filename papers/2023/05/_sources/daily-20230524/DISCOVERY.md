# 2023-05-24 日报：首批准入及来源停点

## 当窗公告依据

- 北京 05-23，UTC `[2023-05-22T16:00:00Z, 2023-05-23T16:00:00Z)`。[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230523&to=20230523&filter=statuscode%3A200&output=json&fl=timestamp,digest)定位 [01:22:54 UTC](https://web.archive.org/web/20230523012254id_/https://arxiv.org/list/cs/new)（01:13:10 请求实际的回放目标）和 [15:49:55 UTC](https://web.archive.org/web/20230523154955id_/http://arxiv.org/list/cs/new) 两份官方原榜。原页 `announced Tue, 23 May 23`，按页面三栏及真实 `/abs/` ID 比较完全相同，New 序号 1–750，Cross 751–850，Replace 851–1250，1,250 个唯一 ID、单页容量 2,000。两份 SHA-256 为 `0efecaa58a12aafd5a0e788a9af528042c5233000c5deb13b9816b140aa7b2f5`、`24c97c749ddc9c3cd0a2d315d75aa56d79dc508c999985f3432dd5eff6812e45`。
- [DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-22T16%3A00%3A00Z%20TO%202023-05-23T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)协调缓存 1,442 项、5 页，按分类及标题做补线索，缺单 DOI client 关系时不由 bulk 注册数推公告。相关候选回到公告确版；公告内 Cross/Replace 不当首次公开。
- 主题入口按 CL/LG/AI 的语言/基础模型、长序列、训练、后训练、推理和评价；DC/AR/PL/OS/PF 的 shape、执行、压缩和调度；CV/RO 的多模态、生成、视觉 token 与动作；IR/MA 的检索和 Agent 协作。已读第一组精确 v1 完整题摘，不把宽榜全量或关键词阴性作为零漏证明。

## 首批拟入选与排除校准

| 公告序号及精确材料 | 实际增量或边界 | 拟审阅评分与 owner |
| --- | --- | --- |
| #707 [GQA](https://arxiv.org/abs/2305.13245v1) | MQA 只一 KV 头推理代价低但质量可退，实测从 MHA checkpoint 聚合并继续训练、以中间 KV 组数改变质量/带宽前沿。核 v1 的 T5、实际设备/解码条件，不将 5% 代价或 MQA 近似速度普遍化。 | 3+3+3=9，`MODEL-MULTI-HEAD-ATTENTION` Ch15；现有正文已承载投影聚合、继续训练与非无损约束，优先已有覆盖。 |
| #602 [RWKV](https://arxiv.org/abs/2305.13048v1) | 固定维度递推低内存、不天然具备 Transformer 训练规模；同一参数化的并行训练和递推解码、加 14B 级对比。先核早期公开代码、权重或同核心正文，区分实现历史与该版本新增证据；状态不能无损保留任意历史。 | 3+3+3=9，`MODEL-LONG-CONTEXT` Ch22。 |
| #699 [To Repeat or Not To Repeat](https://arxiv.org/abs/2305.13230v1) | 数据枯竭时重复 token 并非等价增加独特数据；规模、重复与 dropout 的对照可能改变数据/计算预算分配。比对 v1 中实验变量及 MoE 超参向密集模型迁移的约束。 | 3+2+3=8，`TRAIN-PRETRAINING` Ch28。 |
| #230 [Integer or Floating Point?](https://arxiv.org/abs/2305.12356v1) | 固定位宽逐层选择 INT/FP 的 MoFQ，意在消除单格式对局部范围的错误假设；区分数值误差、量化工具耗时和实际线上 kernel 开销。 | 2+2+2=6，`INFER-TENSORRT-LLM` Ch49。 |
| #658 [Response Length Perception and Sequence Scheduling](https://arxiv.org/abs/2305.13144v1) | 先估输出长度再组相近 micro-batch，用估计误差换 padding/等待收益；要看请求是否全量离线可见、基线是否静态 batch、预测和预先扫描是否计费。 | 2+2+2=6，`INFER-SCHEDULING` Ch56。 |
| #428 [HighLight](https://arxiv.org/abs/2305.12718v1) | 用多个简单稀疏层级共同表达多档密度，重新分割灵活结构与硬件成本；核 v1 芯片建模基线和模型训练准确度，不直接引用跨论文硬件广告数字。 | 2+2+2=6，`INFER-TENSORRT-LLM` Ch49。 |
| #617 [Making Language Models Better Tool Learners with Execution Feedback](https://arxiv.org/abs/2305.13068v1) | 将实际工具反馈加入何时调用/如何调用的训练，而非把所有例题变成调用；限定普通算术等善意任务，比较调用率、正确性、工具故障/耗费，不把少调用解释为已获授权。 | 2+2+2=6，`AGENT-TOOL-CALLING` Ch78。 |
| #718 [Prompt-based methods may underestimate large language models' linguistic generalizations](https://arxiv.org/abs/2305.13264v1) | 同模型以直接概率与元语言提示比较，分开能力和测量读口，防止提示负结果代证能力缺失。读同题语义、模型 API 可读条件及趋势反侧。 | 3+2+2=7，`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #167 [What Makes for Good Visual Tokenizers for Large Language Models?](https://arxiv.org/abs/2305.12223v1) | 语义级视觉对齐和局部精细感知的监督不同；固定接入评估，拆预训练/冻结视觉 tokenizer 与小数据指令调优；重要 v2 在另窗，先只审 v1。 | 3+2+2=7，`MULTIMODAL-REPRESENTATION` Ch23。 |
| #408 [FIT](https://arxiv.org/abs/2305.12689v1) | 局部数据组与低密度全局 latent 交替，回读跨组传播、全局瓶颈和高分辨率显存/稀疏化证据。 | 2+2+2=6，`MODEL-LONG-CONTEXT` Ch22。 |

代表性排除/保留：#639 [Telecom domain](https://arxiv.org/abs/2305.13102v1)完整 v1 仅给 Cradlepoint 的问答与术语域应用比较，未见通用 LLM 机制；#668 [KG capabilities](https://arxiv.org/abs/2305.13168v1)先不关闭，读完整摘要后需窄查 AutoKG 是可比较的协调机制还是未来展望，不能只按领域排除；#291 [GAOKAO Bench](https://arxiv.org/abs/2305.12474v1)对客观/主观题分别评分，是否新增跨域可复用评价约束待点读，不能只因新 benchmark 收录。#169 `2305.12228v1` 为边界排除，不继续读或记录相关攻击细节。

## Meta 和其他来源待恢复

- [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-22T00:00:00&before=2023-05-24T23:59:59&per_page=100&_fields=link,date,date_gmt,title)三条中的 MMS 新闻 `2023-05-22T16:15:45Z`，即北京 05-23 00:15:45；其余两个在北京时间 05-22。[FAIR 作者技术页](https://ai.meta.com/research/publications/scaling-speech-technology-to-1000-languages/)显示 May 22 并链接 CDN 正文，尚无具时区的原页面时点；[fairseq 目录历史](https://github.com/facebookresearch/fairseq/commits/main/examples/mms/?since=2023-05-20&until=2023-05-25)的 `728b947019fd` release commit 为 `2023-05-21T21:15:50-07:00`（北京 05-22），提交时戳与实际公开不是一回事，后续读 PR 合并时点和同版 artifact；在北京 05-23 窗内还能看到三个 `05-22T12:29:19/12:40:22/14:16:36-07:00` 文档改动，须对读而不计全都为实质修订。单 DOI 2305.13516 登记方 `arxiv.content`、`findable`、原注册 `2023-05-24T01:04:53.000Z`，精确 arXiv v1 提交 `2023-05-22T22:09:41Z`，已过纽约 14:00 cutoff；同一原件与日程给出北京 05-24 的公告包络，不决定机构稿或 artifact 首公开。
- [Google 北京当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-22T16%3A00%3A00Z&published-max=2023-05-23T16%3A00%3A00Z&max-results=50) `totalResults=0`，不等 Google Publications 或 DeepMind 研究集无发布。

- **MMS 续查供校准**：[公开原 PR #5110](https://github.com/facebookresearch/fairseq/pull/5110)原 `createdTime=2023-05-22T00:23:13Z`, `mergedTime=2023-05-22T04:15:50Z`，目标为公开主支，不再只依赖 git 提交字段。合并版 [MMS 发布说明](https://raw.githubusercontent.com/facebookresearch/fairseq/728b947019fd186753197add48c39cbb24ea43e2/examples/mms/README.md)和[对齐工具目录](https://raw.githubusercontent.com/facebookresearch/fairseq/728b947019fd186753197add48c39cbb24ea43e2/examples/mms/data_prep/README.md)已存在。同日候选三份实际差分：[aec128cb](https://github.com/facebookresearch/fairseq/commit/aec128cb707fe08b553deb9e1043532ae857b9f9)添加索引和更正 Blog URL；[c7bfa9bb](https://github.com/facebookresearch/fairseq/commit/c7bfa9bbc3048af5f652e38a2c5c46e403273292)加 README 章节指到之前已公开的强制对齐目录；[af12c9c6](https://github.com/facebookresearch/fairseq/commit/af12c9c6407bbcf2bca0b2f1923cf78f3db8857c)改现有教程链接。无同窗新代码机制。原 [MMS 作者博客](https://ai.meta.com/blog/multilingual-model-speech-recognition/)说明自监督表示训练、语料对齐、ASR/语言识别/语音合成分开的角色及 FLEURS 对照。原 [Newsroom](https://about.fb.com/news/2023/05/ai-massively-multilingual-speech-technology/)是发布传播，也有独立可信窗内 GMT，但不证明链接的论文正文当然与该新闻同时可下载。FAIR 论文页、作者 Blog、CDN 的 05-22～24 直接档案查询未得可核时点，现存 PDF 链接有签名参数，未用现存链接补造历史时点。把确定较早的 artifact 交回真实日的已有恢复点（05-23 日报对应 05-22 窗），本日不另计首发 artifact；若找到具时的 FAIR 同篇正文，按日窗处理实质证据，不拿后一天 arXiv 时间覆盖它。
- **RWKV 较早材料**：作者仓在 [05-18 固定 README](https://raw.githubusercontent.com/BlinkDL/RWKV-LM/a8a6809b52a14151e2489d1229687aa813a4ada9/README.md)已经陈述可并行训练、递推、14B、存储状态和公开权重入口。首批准入命题限定为本日产出的确版论文评估/复杂度界限，不将技术架构、14B 权重或并行递推设计列作本日首次公开；对照要解释其相对既有 README 的新增可比证据。
- **智谱窄查**：[主分支日期页](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-22&until=2023-05-24)北京日期含 `0de717ba` 合并与其父提交 `1e807650`；检查[合并 diff](https://github.com/zai-org/ChatGLM-6B/commit/0de717ba9a1be6691ae89739b26ed056907815b2)仅把社区 InferLLM 纳入 README，不是模型或推理仓改动，不能採用宣传资源数字。05-24 可见许可证提交位于窗外，不作为空漏处理。

## 第二组题摘停点

完整读 v1 题摘后的待校准集合（均 `2305.`，每项仍需回原榜的类别和序号）：`12567` 用有难度的生成器替换重做 text-to-text 预训练；`13300` 固定知识/背景冲突实验拆模型盲从与确认偏误；`13269` 把对结构化知识库的 query generator 与冻结模型分开；`13016` 反复前向处理示例并改 K/V 中间状态，而不是直接把原示例拼到每条 query；`13299` 以两种同样拟合示例的特征诊断 ICL 对其中哪一种先验更强；`12458` 联合动态序列下采样与静态结构化减宽且有 FLOP/质量边界；`12129` 用专家提高 student 蒸馏容量而不等价增加 active FLOPs；`12394` 逐渐变稀疏的自正则化替代；`12816` 用任务梯度筛预训练数据，评价需个别检查下游特权；`12535` 模块层级归因与反事实语言对照；`12171` 普通搬运协作的扩散动作分布；`13122` 扩散参数化策略适用于在线控制的假设、理论及基线；`12740` 以不更改权重的示例实现局部暂时知识编辑；`12295` LLM 翻译→普通符号求解→错误反馈的分工；`13282` 从域变化限定 pretrained encoder 的 OOD 识别与微调可能拉坏距离；`13002` 公平比较使用无标签数据的伪标签与继续预训练；`12907` 以递归 ICL 改任务先验但只证回归/多臂老虎机；`13292` 普通视频理解的多信号输入读口；`13160` 先答对再在讨论中检查是否被错误说法诱导的对照（只关注善意普通推理可靠性，不采样对抗实现）；`12620` 的偏差审计要先分开一般鲁棒性，经人审构造子集；`12001` 解释收益随 finetuning 与提示共同改变；`12392` 校验器可独立迭代图输出且训练/推理成本分离。不得仅按关键词、后续索引改名或版本序号取舍。

另已读 `12272` 的普通形态屈折/推理小模型结论，为训练架构假设与额外计算局部反证，非推测解码；`13091` 的 v1 title 是 *Are Large Language Models Good Evaluators for Abstractive Summarization?*，实测评价能力随摘要质量分层，不能后贴新版标题；`12954` 合成图像的得失与教师、保真度和预算耦合；`13062` Table Meets LLM 家族的 v1 标题是 *Evaluating and Enhancing Structural Understanding Capabilities of Large Language Models on Tables via Input Designs*，需检同表不同表达反事实和直接行列扫描基线，不能只看分数。当前无全日候选总数。

## 等待首批校准时已执行的工作

- 已实际过滤 [OpenAI Research 的 News RSS](https://openai.com/news/rss.xml) 1492 项的原 GMT，精确北京 05-23 为 0；相邻为 05-22 07:00Z 的治理文章和 05-25 07:00Z 的民主输入。只指公开 feed，非机构作品无遗漏。Google 同窗 Atom 再解析 XML 是 0 entry。[DeepMind 研究目录精确 CDX](https://web.archive.org/cdx/search/cdx?url=www.deepmind.com%2Fresearch%2Fpublications&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json) 05-23～25 无记录；同窗博客目录和研究根目录的指定请求也返回空数组，不能从缺 capture 记零发布。
- [Seed 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四组 `article_type=1/2`、`x-tt-locale=US/CN` 返回 11/0/0/0，均没有下一页；逐条 `ArticleMeta.PublishDate` 的毫秒时间戳转换北京时间后本窗 0。只闭合现行年档切片，不替代同期目录。[ERNIE 主分支日期 HTML](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-22&until=2023-05-24)实际嵌入 `commitsRefRoute.commitGroups=[]`；GLM 同口径只有已读普通社区链接合并，另四条在北京 05-24 属窗外；两个单仓都不替各自机构日档。
- [FAIR 旧域 05-23～24 精确目录 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2F&matchType=exact&from=20230523&to=20230524&filter=statuscode%3A200&output=json)「无捕获」只记档案缺口。MMS 较早合并产物、当窗 Newsroom 和日后 arXiv 归属按上段区分。当前不将媒体复述、说明链接改动或当天现存 CDN 下载变成一个新模型发布。
- 先沿真实两档 Replace 851–1250 扫标题的生成、文本预训练、参数化检索、长期状态、扩散去噪及普通动作主题，并按现页提交历史定位精确待比较版本：#988 DiffusionDB `2210.14896v2→v3`；#1034 SeqDiffuSeq `2212.10325v4→v5`；#1038 context probing `2212.14815v1→v2`；#1050 noise schedule `2301.10972v3→v4`；#1092 UDAPDR `2303.00807v1→v2`；#1099 Diffusion Policy `2303.04137v2→v3`；#1147 LaMP `2304.11406v1→v2`；#1156 Mirage `2304.15004v1→v2`；#1173 Plan-and-Solve `2305.04091v1→v2`；#1174 X-LLM `2305.04160v2→v3`；#1186 Script Knowledge `2305.05252v3→v4`；#1187 foundation systems `2305.05352v2→v3`；#1199 CodeT5+ `2305.07922v1→v2`；#1219 MemoryBank `2305.10250v2→v3`；#1231 Paxion `2305.10683v1→v2`；#1235 LDM3D `2305.10853v1→v2`；#1245 Debate `2305.11595v1→v2`。这里只是版本身份和主题范围，还不是实质修订结论；当前未使用提交时间覆盖公告，精确地把 Paxion v2 与 05-20 的 v1、Debate v2 与 05-23 的 v1 区分。

- [Anthropic 05-27 实际回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)是本窗后邻，已读五月可见标签 05-04、05-24 两篇；05-23 指定 CDX 没有捕获，不能以邻档宣称完整覆盖。Google Research Publications 与 DeepMind 非 www 域同窗精确 CDX 也无捕获，和可靠 Atom 零结果分别记录。

## 具名重要修订拟核差额

方位/表号均从确版 PDF 对读所得，需纳入当日校准；这里不等已写报告或终审：

- #1147 [LaMP v1](https://arxiv.org/pdf/2304.11406v1)→[v2](https://arxiv.org/pdf/2304.11406v2)：v1 只有一套主分割结果；v2 表 1–3 与附录明确拆按用户留出的个人历史、按时间的历史快照，另给样本与模型结果，值得保留身份与未来资料泄漏的评价差额。只比较获许可或评估集提供的 profile，不从该结果推生产用户隐私或跨时间授权。拟 `AGENT-RAG` Ch76 或 `PLATFORM-EVALUATION-SYSTEM` Ch66，按最终用于哪条论点择一，不安排 Books 重复 owner。
- #1099 [Diffusion Policy v2](https://arxiv.org/pdf/2303.04137v2)→[v3](https://arxiv.org/pdf/2303.04137v3)：经父版复核，v2 PDF p.14 已有图 12 的观测窗口消融，不能算新增实验。v3 真正补充 §VIII 的示教覆盖和推理耗时限制、以及附录 G 的成绩计算：对同一任务分别挑各方法组的最高值再算相对差，跨任务平均。这一披露不支持“部署前固定选一个算法变体就能达到同一均值”，也不支持等算力或高频控制时的净收益。只取良性桌面/模拟证据，拟 `MULTIMODAL-EMBODIED-VLA` Ch26 的受限评价修订。
- #1156 [Emergence Mirage v1](https://arxiv.org/pdf/2304.15004v1)→[v2](https://arxiv.org/pdf/2304.15004v2)：v2 重排并收窄为指标非线性及有限样本的两条反证；图 3–6 的主机制和算术/BIG-Bench 对照 v1 已有；v1 的独立 MNIST CNN 构造在 v2 删除，不能引用为精确 v2 材料。暂不重复把同一理论列作首次贡献，须判断删除是否足以改变前次结论方列重要修订。
- #1231 [Paxion v1](https://arxiv.org/pdf/2305.10683v1)→[v2](https://arxiv.org/pdf/2305.10683v2)：方法、ActionBench 和主表 1–3 保留；附录 Patcher 与 Transformer/Fuser 内容有重排，补 LAVIS 实现归属。暂未找到新的关键任务/代价对照，若正文数值未改不列重要修订。
- #1245 [Debate v1](https://arxiv.org/pdf/2305.11595v1)→[v2](https://arxiv.org/pdf/2305.11595v2)：v1 本文 p.7–8 及附录已有更强裁判和 GPT-4 Table 11，v2 相应段仅换布局/归纳位置；没有找到同条件下新增裁判或结论修正，不重收同日家的既有公平/强弱配对与 e-CARE/PIQA 比较。
- #1034 [SeqDiffuSeq v4](https://arxiv.org/pdf/2212.10325v4)→[v5](https://arxiv.org/pdf/2212.10325v5)：v5 附录 I、图 9 新增两位标注者针对生成质量的盲比；v4 的 V100、batch 50 的生成墙钟不是新增对照。盲比绑定所抽任务与评价人口，在同版各自交代人评和自动评价，不能从两位评价者外推通用语义质量，也不与旧实测时延合成新上线承诺。拟仅报告。
- #1050 [Noise Scheduling v3](https://arxiv.org/pdf/2301.10972v3#page=5)→[v4](https://arxiv.org/pdf/2301.10972v4#page=5)：表 1 的 64、128 分辨率对应 Tokens 从 `256×512`、`1024×512` 改为 `64×512`、`256×512`，与同表 8×8 patch 布局相符；此处是复现序列尺寸纠错，256 及以上相应行和噪声日程不变，不声称重跑了质量或时延。拟仅报告。
- #1092 [UDAPDR v1](https://arxiv.org/pdf/2303.00807v1)→[v2](https://arxiv.org/pdf/2303.00807v2#page=8)：LoTTE 已有，v2 §4/表 6 新增 BEIR 的 nDCG@10 扩展，固定该比较的五组 reranker、各 20K 合成查询；普通 wire latency 的口径是 §4.4 LoTTE Lifestyle 单请求总召回，不混同 BEIR。Promptagator/GPL 数字由作者引用原文，不是同一代码栈一次重跑。拟仅报告，不宣传生成查询训练成本与推理净成本等价。
- #1219 [MemoryBank v2](https://arxiv.org/pdf/2305.10250v2#page=5)→[v3](https://arxiv.org/pdf/2305.10250v3#page=5)：逐词复核，唯一实质配置差是开源模型适配下的 LoRA rank 128→16，三轮和 A100 条件保留。记录复现发现的训参差额，不把它写成新的时间遗忘机制、已经证实的质量变化或其他模型都用 r=16。拟仅报告。
- #1231 Paxion 主表与早稿内容筛查无新贡献；#1199 [CodeT5+ v1](https://arxiv.org/pdf/2305.07922v1)→[v2](https://arxiv.org/pdf/2305.07922v2)同核心训练、HumanEval 54.5% pass@10 与普通生成基准表，重点收益不是新增结果，目前限主表复用；#1174 X-LLM 原两版相关表与数据说明已取，在当窗尚未判 v3 增量，不对潜在安全相关样例深入。
- #1038 [Context Length Probing v1](https://arxiv.org/pdf/2212.14815v1)→[v2](https://arxiv.org/pdf/2212.14815v2)附录 A.1 新增 stride/k 的测量开销和块级粒度划分，不意味着任意单 token 因果；#1173 [Plan-and-Solve v1](https://arxiv.org/pdf/2305.04091v1)→[v2](https://arxiv.org/pdf/2305.04091v2)区别两类抽查：v1 已有 100 个错误类别样本，v2 新标 100 个输出是否出现计划，90 个出现，不等正确率，见当前报告。
- #1186 [Distilling Script Knowledge v3](https://arxiv.org/pdf/2305.05252v3)→[v4](https://arxiv.org/pdf/2305.05252v4)提取正文仅见版记；#1235 [LDM3D v1](https://arxiv.org/pdf/2305.10853v1)→[v2](https://arxiv.org/pdf/2305.10853v2)主要是换行/措辞，架构与表无新对照；#1187 [Foundation Systems v2](https://arxiv.org/pdf/2305.05352v2)→[v3](https://arxiv.org/pdf/2305.05352v3)补充图例层级和命名，未增加可判定工程机制。三项不重列。#1174 [X-LLM v2](https://arxiv.org/pdf/2305.04160v2)→[v3](https://arxiv.org/pdf/2305.04160v3)在同题方位比较，语音 CER 表 4 关键行及训练表 7 已见于 v2；v3 挪动训练数据与采录说明，不因此计为独立方法发布。
- 首批排除边界补读：#668 [AutoKG/VINE v1](https://arxiv.org/pdf/2305.13168v1) §3.4/图 5 的 VINE 用替换实体/关系构造未见词的抽取对照，可单独按基础模型评估候选；§4 的 AutoKG 是未来系统，不收为已比较的多 Agent 实施。#291 [GAOKAO v1](https://arxiv.org/pdf/2305.12474v1)的客观题使用规则判分、主观题由学校教师评分；两种分母和模式不可合并推通用能力。原文仅 GPT-3.5 Turbo 主实验，本窗代表性判断待校准，不从试题集合规模推出新的通用评估机制。

## 第三组完整 v1 题摘补检

- #119 [Edge foundation-model caching](https://arxiv.org/abs/2305.12130v1)：把上下文的新鲜度与相似度作为边缘模型缓存决策输入；模型缓存、历史示例、输出结果和 KV 是不同资产。只给数值模拟的题摘需要核可用 workload、过期/授权假设，以及是否真正测质量而不是用代价函数代理。
- #154 [GraVAC](https://arxiv.org/abs/2305.12201v1)：按梯度信息损失和训练进度动态选择压缩率，防止只追通信字节；DDP 负载和固定/自适应压缩对照可改变决策。原证据只提 ResNet/VGG/LSTM，需核具体链路、梯度形状、步数、质量和压解时间，不能外推现代 LLM collective。
- #216 [InstructVid2Vid](https://arxiv.org/abs/2305.12328v1)与 #623 [ControlVideo](https://arxiv.org/abs/2305.13077v1)：前者将逐样本编辑训练迁到带指令的合成视频监督，并加 frame-difference 目标；后者在不单训底座的条件使用跨帧 attention、插帧平滑和分段采样，仍要算推理及条件动作来源费用。任务一个是编辑、一个是给结构条件的视频生成，不共享实验人口，不看或生成非必要媒体。
- #299 [Autotelic Agents](https://arxiv.org/abs/2305.12487v1)：在良性文本环境让语言模型生成、拆分和重标探索目标，区别阶段目标、奖励与实际执行；测试训练/留出目标及额外标注成本，不把文本探索扩至现实自主工作流。
- #341 [AuT-Few](https://arxiv.org/abs/2305.12576v1)：从指令库检索任务提示及以本任务验证数据选类描述；和手写提示、同基础数据协议及失配任务做比较，不能说无人工提示就没有已有监督或自动消除标签语义差异。
- #461 [ICL as Kernel Regression](https://arxiv.org/abs/2305.12766v1)：贝叶斯推断渐近式和实测 attention/特征相似是理论假设与行为对应这两层，不当作已证明所有预训练 Transformer 在内部运行同一算法；若对相似样例检索与格式的预测得证，拟保留普通学习机制的设计分支。
- #729 [Cross-lingual data sharing](https://arxiv.org/abs/2305.13286v1)：用 TracIn 与跨语言效果对照研究监督来源，分开归因捷径与实际增删训练语言的反事实，不能把归因因果直接写进 Books。
- #53 [闭卷问答比较](https://arxiv.org/abs/2305.11991v1) 的峰值将多个模型事后挑出的答案与单个 ChatGPT 比较，不能用来支持规模结论；题摘尚未显示配平选择后有机制增量。#131 [LogiCoT](https://arxiv.org/abs/2305.12147v1)公开理由数据，题摘未给独立于题型、教师和目标长度的技术对照；两条按首批校准进行代表性排除/定点核验，不把实验数据本身作否定。

## 第二批准入送审

[首批非作者回执](ADMISSION_INDEPENDENT.md)已确认十项准入判断（RWKV 限论文明示差额），并单列 VINE 定点及 AutoKG 排除，不代表本组通过。以下各项为此前读过的 exact-v1 完整题摘，在同一份双存档 New 匹配实际序号后，按可改变的选择提炼。目前只请求准入，不声称已完成表格证据或书稿。

| 原位 / exact-v1 | 具体增量与审阅边界 |
| --- | --- |
| #338 [Model-Generated Pretraining Signals](https://arxiv.org/abs/2305.12567v1) | 对文本到文本预训练，比较语言模型生成的更难替换和普通替换；需控制生成器额外资源及零样本评价。 |
| #118 [Capacity Gap](https://arxiv.org/abs/2305.12129v1) | 稀疏专家学生将总容量与 active FLOPs 分开，检验在蒸馏中是容量还是训练配方限制学生；不能由 active FLOPs 断同吞吐。 |
| #284 [Infor-Coef](https://arxiv.org/abs/2305.12458v1) | 动态删 token 与静态减模型宽度分别影响输入计算和权重，需实查质量/成本对照是否解耦。 |
| #486 [Influential Subset Selection](https://arxiv.org/abs/2305.12816v1) | 用目标任务梯度为继续预训练挑样本替代盲增数据；是否持有目标监督及筛选本身成本决定可否使用。 |
| #580 [Rethinking Semi-supervised Learning](https://arxiv.org/abs/2305.13002v1) | 同一无标注数据可作伪标签或继续预训练；核标注数量、模型和无标注数据预算配平，而非把所有半监督做法并列。 |
| #585 [Iterative Forward Tuning](https://arxiv.org/abs/2305.13016v1) | 反复读示例改变中间 K/V 状态，区别继续在每条 query 重拼样例和权重更新；核示例预算、上下文/状态迁移条件。 |
| #739 [Underspecified Demonstrations](https://arxiv.org/abs/2305.13299v1) | 同一演示可被两种特征规则同时拟合，以不一致测试诊断 ICL 依赖的哪种先验；不能由有限任务外推通用归纳。 |
| #740 [Knowledge Conflicts](https://arxiv.org/abs/2305.13300v1) | 用背景与既有知识冲突区分盲从和抵拒；按原先是否知识已知和上下文是否足够分层，避免合并相关率。 |
| #720 [Chain of Knowledge](https://arxiv.org/abs/2305.13269v1) | 冻结模型与结构化知识扩展的 query/校验角色不同；继续的门槛是实际可比较的接地机制，而不是流程重命名。 |
| #446 [In-context Knowledge Editing](https://arxiv.org/abs/2305.12740v1) | 不改权重，将事实编辑挂到输入示例；需核触发关系、邻域副作用、移除语境后是否仍有效。 |
| #201 [Logic-LM](https://arxiv.org/abs/2305.12295v1) | LLM 翻译与普通符号求解分工，按求解器反馈重试；区分可执行和忠实翻译，限定普通良性逻辑。 |
| #611 [Structural Understanding on Tables](https://arxiv.org/abs/2305.13062v1) | 同表结构变表达时不同读法影响单元/行列访问，用受控表达换法辨表格能力和输入契约。 |
| #633 [Summarization Evaluator](https://arxiv.org/abs/2305.13091v1) | 按摘要质量分层，检验总的高评价相关是否掩盖高质摘要内判别失效；采用原 v1 标题。 |
| #323 [Context Attribution](https://arxiv.org/abs/2305.12535v1) | 层级归因与输入反事实分开，检验跨 token 的有用上下文；不能把归因分数本身当因果。 |
| #553 [Synthetic Data Distillation](https://arxiv.org/abs/2305.12954v1) | 分开教师、合成图像保真和预算，判何时生成数据可服务蒸馏，不能由一次合成强基线外推替代真实集。 |

VINE 定点续核虚拟实体/关系是否改变评分口径及模型排序，只看其实际评价；AutoKG 仍排除。#60、#141、#193、#244、#246、#364、#527、#650、#726、#734 与第三组各条仍保留各自停点，不用精简送审覆盖未裁条目；只按普通 ML / 良性环境读证据，不延伸到涉及使能的研究。

## 首批准入后证据与 Books 写前请求

- [RWKV 较早正文](https://raw.githubusercontent.com/BlinkDL/RWKV-LM/a8a6809b52a14151e2489d1229687aa813a4ada9/README.md)的 [RWKV-ctxlen.png](https://github.com/BlinkDL/RWKV-LM/blob/a8a6809b52a14151e2489d1229687aa813a4ada9/RWKV-ctxlen.png)已实看：四个规模/训练上下文、10,000 个 Pile 长文档的按位置 loss 曲线。因此不把论文 Fig. 5 的相近趋势当新；[同 commit 的旧 benchmark 图](https://github.com/BlinkDL/RWKV-LM/blob/a8a6809b52a14151e2489d1229687aa813a4ada9/RWKV-eval2.png)的 raw 返回 503、Contents API 403，未声明论文里的每个指标都首次出现。日报仅保正式版本 §§5–6、9 与附录 H/I 表 3/4 的有分母比较、资源测量范围和作者限制。
- #668 [VINE exact-v1](https://arxiv.org/pdf/2305.13168v1) §3.4.1–3 的测试只抽十句、每个关系有两个示例；没有同题保持原实体/关系再替换的配对差额，论文报告的 27% 也没有与十句唯一对应的评分分母解释。它能示意如何构造虚拟实体，不足以切清记忆与推断或支持通用评价选择。作者改判排除（请在最终复核复查），不采用第 4 节未来 AutoKG。
- 请求主协调核 [Ch28 `TRAIN-PRETRAINING` · Dropout Schedule 也是 Training State](../../../../../books/part-04-training-system/28-pretraining.md#dropout-schedule-也是-training-state) 一个段落落点：现有主体解释前强后弱扰动与恢复身份；[2305.13230v1](https://arxiv.org/pdf/2305.13230v1) §4 图 8–9 与附录 C 给具体反向条件，T5.1.1/C4 限 unique data 时比较无、从头开、后开 dropout，后开保留早期进度且最终与从头开接近；更大配置仍有后期衰减。不是通用最佳 rate/时钟、同价 MoE→dense 外推或新的恢复机制。若通过请明确写入 owner 与 PRE。
- 请求主协调核 [Ch23 `MULTIMODAL-REPRESENTATION` · 表示生产者的目标与来源](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) 一个段落落点：现有 Web-DINO 对照将目标与变数据分开，此 [2305.12223v1](https://arxiv.org/pdf/2305.12223v1) 表 1–3、§3.2 的新增判断是同一 CLIP 编码器在下游小数据联合更新与冻结之间，VQA/描述和局部计数可相反；单独的 GVT 路线先做未掩码 patch 特征蒸馏再冻结 encoder 与 LM、只训连接器。不要把跨模型的预训练差异写成监督形式净因果，或把冻结当所有细节/语义无损。若通过请明确写入 owner 与 PRE。
- Ch66 已有「从标签或数字读出概率时，先固定完整候选事件」处理候选事件与 API 支持；[2305.13264v1](https://arxiv.org/pdf/2305.13264v1)只作为普通英文零样本的交叉验证，不能由 prompt 读口直接判底座能力，暂不提额外书稿。

## Books 实际写入及独立 POST

[独立 PRE](BOOKS_PRE_INDEPENDENT.md)通过两段；用户先授权 Ch28，后确认其它切片已释放 Ch23 并授权。按此顺序实写和读回两个局部：

- [`TRAIN-PRETRAINING` Ch28 · Dropout Schedule 也是 Training State](../../../../../books/part-04-training-system/28-pretraining.md#dropout-schedule-也是-training-state)，当前第 1643 行，`SF-2023-ARXIV-2305-13230`。保留早强后弱前段，接到随后按样本调强度的分支；HTML v1 图 10/11 与 PDF v1 图 8/9 指同两处试验。没有将 XL 的固定率写成延迟开启实验，没有移动其它 Ch28 段。
- [`MULTIMODAL-REPRESENTATION` Ch23 · 表示生产者的目标与来源](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)，写入时第 98 行，`SF-2023-ARXIV-2305-12223`。紧接 Web-DINO，接回 Parrot 配对筛选；HTML v1 Table 1 和 §3.2 分开固定 CLIP 下游对照、GVT 蒸馏后冻结。其它 Ch23 已有改动保持。

[独立 POST](BOOKS_POST_INDEPENDENT.md)已读回通过并释放两处写入点。

恢复：八项已据精确父子版写入 [进行中日报](../../24/README.md)，十项首批的证据及相应处置已同步。Ch28/23 两段已独立验收，不代整日 §6。第二批[独立准入](SECOND_ADMISSION_INDEPENDENT.md)已确认 15 项；作者已按该范围定点读完 15 个 exact-v1 的方法、主对照与限定，进入 §3/§4；共 33 个有作者证据的项并非最终全集。第二批需要独立确认 §4 的证据与 Books 判断，不重新复读无变化的原始清单。

## 第二批 Books 写前请求

- 只提议 `TRAIN-PRETRAINING` [Ch28「目标扩展与训练计算路径」](../../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)开头通用定义段之后、词表投影段之前的一段（不同于已有 dropout 位置；暂不写）。实际相邻正文说明可见条件、预测事件和梯度支持分别改变学习/计算，后文有同一共享参数上的轮换 mask 和 metadata，未说明模型生成替换后的可见输入可能与真实遮蔽标记脱钩，使「只输出被遮蔽片段」这个 decoder 目标对同一输入多值。
- [METRO-T0 exact-v1](https://arxiv.org/pdf/2305.12567v1) §4.1/Table 1、§6.2/Table 4、App.A.9：单段只保「全位置对齐的解码目标 vs 仅在真实被遮蔽位置归约」与编码器替换检测的分工；辅助替换可以采回原词，不把 encoder RTD 决策当原遮蔽标记。base T0++ 的 57.97 对全部位置计 CLM loss 的 53.97，是固定作者微调管线的受限比较；不能把删目标位置或使用连续 span 的同设置词依赖写成通用标签泄漏定律。保正确词碰撞反例、校准/数据/辅助生成器与微调成本（§6.3/App.A.6），不给任何服务加速、普适最优或事实能力保证。建议标记 `SF-2023-ARXIV-2305-12567`；未获独立 PRE 和 owner 许可前不写 Books。
- 后到：[独立 PRE](METRO_PRE_INDEPENDENT.md) 后实际落一段，主协调[独立 POST](METRO_POST_INDEPENDENT.md)已通过，写权释放；作者稿已同步，不待新的 Books 工作。

## 旧 RWKV 附件及机构停点复核

- [固定 commit 的 Git tree](https://api.github.com/repos/BlinkDL/RWKV-LM/git/trees/a8a6809b52a14151e2489d1229687aa813a4ada9) 为 `truncated:false`，[RWKV-eval2.png 对应 blob](https://api.github.com/repos/BlinkDL/RWKV-LM/git/blobs/2dddc4553ecc0fae8ea8b3066fce86f7e58b43cc) 的 base64 实体已解码读图：70,306 bytes，1174×198，SHA-256 `1677e01505e99e9359f99ef695e094e974f990bc995554886149473531b40a7c`。与 2305.13048v1 附录 H 核对，14.2B 的 LAMBADA acc 70.83、PIQA 77.48、TriviaQA 24.58，以及插值 GPT-level 的 70.94/76.49/22.37、7.4B 对应行均早已出现。旧图不作今日新证据，未检更早所有渠道。确版所保是 §6 与附录 I Fig.10/11 的生成资源测量及限制：x86 AMD EPYC 30 核/200 GiB 与 NVIDIA A100 80GB，FP32，Fig.10 不含模型参数，Fig.11 是时间。候选公开日不变；只按剩余实测命题重算为 2+2+2=6，已经深入读了归属纠偏和附录，尚需独立读回该差额。历史容量机制不重写 Ch22。
- 将 CDX 放宽到 UTC 05-22～24，再按北京窗裁日；均是精确地址、HTTP 200 过滤。`research.facebook.com/publications/` 有两捕获，05-22 08:11:28Z 在窗前，05-22 18:42:27Z 在窗中。[后者原回放](https://web.archive.org/web/20230522184227id_/https://research.facebook.com/publications/) SHA-256（gzip 原载荷）`0b325e96bf3ef7bae8b074a2c5287187c76715efd61447e6169c3f1a16595a51`，实际为 Publications 目录首页，时间标记含 2023-08-06、06-22 等窗后内容，有 Load More，页面无 MMS 条目且不能裁当窗。旧 `ai.facebook.com/research/` 只在 05-24 06:05:53Z 捕获，非窗内。此查档不改变上面的 MMS 新闻、PR 和确版日期证据，只修正「UTC 05-23～24 空」不能覆盖北京窗起点的问题。
- 同参数 CDX 回原始空数组的地址：`qwenlm.github.io/`、`alibabacloud.com/en/press-room/`；`deepseek.com/`、`github.com/deepseek-ai/DeepSeek-LLM`；`platform.kimi.com/blog`、`platform.moonshot.cn/blog`、`github.com/MoonshotAI`；`minimax.io/blog`、`minimaxi.com/blog`、`minimax.chat/`。仅这些端点在查询内无 HTTP 200 归档；不是零发布。保留同期版技术目录或具日期一方正文作为重新裁日的接点；Hunyuan 不访问。

## 第三组确版与尾部恢复点

- 第三组完整历史题摘及所需 exact-v1 已回读。17 项写 [§3–4](../../24/README.md#3-候选与判断)：#60、#141、#154、#193、#216、#244、#246、#299、#341、#364、#461、#527、#623、#650、#726、#729、#734。优先独立核 GraVAC Table II 的 ResNet101 与 VGG16 反例、KNN 在两种域移的反向、当前次任务的先验调整而非权重更新、以及耦合动作/离线三元组两项不同的执行边界。#119 [作者 v1](https://arxiv.org/pdf/2305.12130v1) §II–IV 的模型/历史示例联合缓存是提案；100 时隙 Poisson 模拟按假定衰减、切换和云边费率代入，不运行被列的模型或实测真实质量/切换，对已知缓存与时效政策没有独立效益差额，本轮代表排除。三批证据都只用当窗 New 的唯一家族。
- 对账 1,442 条当日注册数据与 1,250 个公告 ID：847 个相交，595 个额外 ID 的原字段没有 `cs.CL/LG/AI/CV/RO/DC/AR/PL/OS/PF/IR/MA` 标签。只补项目主题查漏，不用注册数据推来源完备或公告日期。
- 尾部检查停点：对相同原榜 New #1–750、Cross #751–850、Replace #851–1250 用模型/基础模型、提示/上下文、稀疏/量化/缓存、调度/编译/GPU/并行、生成/多模态/视觉语言、蒸馏/Agent 及同义线索查标题。一次宽词线索为 151/11/66，不等实际题摘数或候选数；不读不相关领域及越过限制的材料。Cross 仍需定点裁 #819、#832、#841；Replace 已判对象见此前版本段，需继续核 #861、#919、#988、#1007、#1078、#1122、#1130、#1133、#1138、#1146、#1154、#1185、#1193、#1194、#1226、#1233、#1246、#1248 的窗内版本号和实际差额，不因此把余下 400 条任意扩成确版阅读队列。还不能称主题覆盖或日级终审完成。

### 余九个 Replace 交接

[第三组非作者复核](THIRD_INDEPENDENT.md)的六处更正已同步，RWKV 旧图和机构停点通过分项；[尾部原件票](TAIL_CROSS_REPLACE_INDEPENDENT.md)的三 Cross / 首九 Replace 已裁（两首版、四重要修订已入稿）。Cross 三篇的唯一 v1 提交字段实际为 `2023-05-22 04:37:41Z / 10:10:35Z / 15:27:20Z`，均在纽约 14:00（18:00Z）截止之前，结合独立票的精确注册与名义最早界核归窗。勿再重开这些已裁项。

余九项交 Beauvoir 独立读原件，作者接回实际处置；版本由当日原榜与官方历史定位：#1146 `2304.10573v1→v2`、#1154 `2304.14732v3→v4`、#1185 `2305.05084v3→v4`、#1193 `2305.07185v1→v2`、#1194 `2305.07402v1→v2`、#1226 `2305.10431v1→v2`、#1233 `2305.10769v1→v2`、#1246 `2305.11747v1→v2`、#1248 `2305.11790v1→v2`。两版原件均取回，临时缓存 `/private/tmp/asd-may21-31.cgc63X/<id>v<n>.may24-tail.pdf`，同 stem 的 `.txt` 只辅助定位。特留 #1154 的新增 Table 6（效率）与 #1194 的新增 Table 2（BEIR）作精读线索，未提前判精确差额；禁止延伸受限制细节。

## 作者收口与独立终审入口

- 先用两份逐序一致、实际 dateline 为 Tue, 23 May 的原榜，在一页结束处停止：New 1–750，Cross 751–850，Replace 851–1250。以[此侧车的标题主题/停止点](#第三组确版与尾部恢复点)结合合同 12 类，完整读入选与有疑义的相关题摘、关具名三 Cross 与已识别技术版差。注册对账只补同窗类目线索（1442/847/595），不拿与榜重合或各宽查询计数冒充全量精读。机构按 §2 的日期/入口检查，非裁日史料、MMS 正文时点和暂停项仅保终态重开。
- 原始范围内 25＋17 New 与 2 Cross、8＋4＋2 重要修订，合计 58 个唯一家族。首两批与八个早修订用 [SECOND_REVIEW](SECOND_REVIEW.md) 及其引用的书稿证据，第三组与源/旧图用 [THIRD_INDEPENDENT](THIRD_INDEPENDENT.md)；MMS 新闻、早 artifact 和后 arXiv 独立处理。尾部 3 Cross / 18 Replace 以[首票](TAIL_CROSS_REPLACE_INDEPENDENT.md)和[后九票](TAIL_LAST9_REPLACE_INDEPENDENT.md)复用；后二者的 #1154/#1194 已纳入，#1185/#1193/#1226/#1233/#1246/#1248 保留原有机制/对照的排除，#1146 是确实的图注纠错而非新实验：v1 p.19 Fig.8 的 batch 曲线图注改作 v2 p.17 Fig.6，在线曲线从已有正文迁入附录。深入读图后仅保过程与 §6，不重计或开邻日、Books。
- 代表排除核查入口：电信问答 #639（领域应用）、AutoKG/VINE #668（未来展望、评价无配对与小样本分母）、仿真缓存 #119（假设效益未测真实质量/成本）、#53（事后多模型最大值不能支持规模或设计对照）、#131（现有题型/教师/输出长度不可拆的新数据，无可归属机制增量）、#832（交叉列专用手势任务），以及各确版票的重复与纠错。范围外/限制类不深挖，保直连理由，不把分层抽查写成整站或全表审阅。
- 三个 Books 实写位点和独立回执都在报告 §6，未向第三组、Cross 或尾部 Replace 加书。作者部分结束；整日复核者只需挟现有分项票验证最终范围与实际落盘，必要时抽查、跟正源，不重复读 1250 个榜条。
