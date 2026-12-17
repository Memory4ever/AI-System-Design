# 2023-11-30 Daily 发现与首批校准

来源窗 BJT 2023-11-29，即 UTC [11-28 16:00, 11-29 16:00)。查阅始于 2026-12-11（北京时间）；启动无本日文件。不使用 Catchup，不恢复混元。

## CS 发现范围

[Exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231129&to=20231129&output=json&filter=statuscode%3A200) HTTP 200，100 个索引行。实际完整 [05:06:46Z 回放](https://web.archive.org/web/20231129050646id_/https://arxiv.org/list/cs/new) 1,440,574 bytes，SHA-256 `d646a31c6960511af1245680f583e267273f6c9211937da4794e6f09049f0075`；[15:59:42Z](https://web.archive.org/web/20231129155942id_/https://arxiv.org/list/cs/new) 1,440,513 bytes，SHA-256 `fc703fd3adc66d6781bb556855461cc3aa2b4395edb11474be5e2abb86b7bc68`。三栏均 Wed 29 Nov，New #1–411、Cross #412–472、Replacement #473–711；末条 #711=2311.16103。原榜「Mon 27 Nov 到 Tue 28 Nov 来稿，announced Wed 29 Nov」与[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)的 11-28 20:00 EST → BJT 11-29 09:00 一致，不以作者提交日当首公开。

CL/LG 模型结构、长序列、后训练、蒸馏与数据；DC/AR/PL/OS/PF 并行/GPU/压缩/执行；AI/IR/MA 检索/Agent；CV/RO 多模态/扩散/世界模型。标题筛加摘要补词 MoE、speculative、GPU kernel、pipeline parallel、KV cache、RAG、VLM。结构化读到 #711，不把全 CS 变成审阅队列。

## 首批准入校准

| 本窗材料 | 完整题摘或发布说明后的校准问题 |
| --- | --- |
| #67 [Pre-trained Language Models Do Not Help Autoregressive T2I](https://arxiv.org/abs/2311.16201v1) | 权重迁移与 tokenizer 兼容不同：相同 AR 因子分解不足以从语言初始化得到图像增益。保留实验规模和词表控制，不推广到所有视觉模型。 |
| #69 [Continual Instruction Tuning](https://arxiv.org/abs/2311.16206v1) | 多任务联合预适配改变后续遗忘与正则效果，不能把参数增量或复训数据是否可回放混成一个结论。 |
| #85 [Influence Scores at Scale](https://arxiv.org/abs/2311.16298v1) | 影响分数与随机抽样应在语言 encoder、噪声与少数类条件下比较，核 VoG 额外 checkpoint/梯度成本。 |
| #129 [Fast 2-bit LLM on GPUs](https://arxiv.org/html/2311.16442v1) | 真正瓶颈跨表示、读带宽与反量化，分清格式精度、kernel 和端到端速度；不从极低位宽推无损。 |
| #171 [MMMU](https://arxiv.org/abs/2311.16502v1) | 开放式跨学科感知与识别不同图像载体的评价设计；只采用评价分层结论，不展开安全边界外的例题。作者项目当前榜的 11-27 是部分被测条目标签，不是正文公开日。 |
| #172 [TFMQ-DM](https://arxiv.org/abs/2311.16503v1) | 时间步条件模块与数据无关，有单独可枚举验证域；一般激活标定不能直接吞掉时间语义。 |
| #209 [MobileDiffusion](https://arxiv.org/abs/2311.16567v1) | 手机端架构降冗、少步蒸馏和单步微调是不同成本轴；按实际分辨率、加速器、质量、可部署模型配对。 |
| #238 [Long Range Abilities of Transformers](https://arxiv.org/abs/2311.16620v1) | 平滑和局部性对 LRA 的作用是结构反证，不把 LRA 结果当长文生成或普遍改良。 |
| #307 [Self-Consuming Training Loop](https://arxiv.org/abs/2311.16822v1) | 合成数据迭代早期可改善，长期多样性退化随真实/生成样本比例变化；需核合成比例、谱系和指标，不外推互联网训练。 |
| #332 [Falcon 论文](https://arxiv.org/abs/2311.16867v1) | 已有 [2023-09 180B 权重许可](https://falconllm.tii.ae/terms-and-conditions.html)，本窗只考虑论文新增的受限互联分布式训练及数据证据，需对照在先作者技术披露。 |
| #352 [Visual Contrastive Decoding](https://arxiv.org/abs/2311.16922v1) | 另加受扰视觉条件构成 logits 差异，不改训练，核栅格评价及两次推理额外成本。 |
| #399 [ADD / SDXL Turbo](https://arxiv.org/html/2311.17042v1) | 蒸馏教师保条件生成，加入判别监督补低步数分布；与 [Stability 官方发布正文](https://stability.ai/news-updates/stability-ai-sdxl-turbo)同一家族。后者 HTML time/JSON-LD (datePublished=2023-11-28T19:07:00+0000)，BJT 11-29 03:07。发布和技术稿分开约束，不重计。 |
| #400 [LLaMA-VID](https://arxiv.org/html/2311.17043v1) | 每帧固定 context/content 两 token 约束长度，问句条件和帧级内容分工；长视频结果还受字幕、采样率及长视频训练影响。 |
| #402 [MobileCLIP](https://arxiv.org/html/2311.17049v1) | 将教师与合成 caption 成本前移到数据制备，且端侧测速和蒸馏因果须各核。 |
| [DeepSeek LLM 7B/67B 权重](https://huggingface.co/deepseek-ai/deepseek-llm-67b-chat/raw/79648bef7658bb824e4630740f6e1484c1b0620b/README.md) | 11-29 的发布证据：同一天提供两规模 Base/Chat 和公开消费接口；须校准这是有界制品研究还是仅有发布。暂不把后来的训练机制反填。 |
| [AWS Trainium2](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips) | 官文 JSON-LD `datePublished=2023-11-28T16:25:00Z`，BJT 11-29 00:25；[现场报道](https://www.aboutamazon.com/news/aws/aws-reinvent-2023-live?p=AWS-chip)为 16:38:48Z。两份均是同一公告事件，披露芯片和 UltraCluster 设计目标，尚无在窗独立结果或实测配置。校准是否仅报告发布事实，不用目标数换算任何真实收益。 |

DeepSeek 日期原件：[官方公告](https://twitter.com/deepseek_ai/status/1729881611234431456)的发布标识推得 UTC 11-29 15:14:50.421；同时核原分发 [7B Base](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-7b-base/commits/main)、[7B Chat](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-7b-chat/commits/main)、[67B Base](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-base/commits/main)、[67B Chat](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-chat/commits/main)，权重工件上传各在 03:22:34Z、03:29:05Z、04:51:45Z、05:08:15Z。67B Chat 固定模型卡说明从同规模 Base 通过额外 instruction data 微调，并描述双语 2T token；未给全套数据/算力或对照，不宣称复现。该公开公告、模型卡与版本履历组合证明这组工件在 BJT 11-29 发布，不把 Git 历史单独当公开日期。[2024 年技术稿](https://arxiv.org/abs/2401.02954)是另一个事件。

代表排除：OpenAI [官宣董事会/CEO 公告](https://openai.com/index/sam-altman-returns-as-ceo-openai-has-a-new-initial-board/)是本日 RSS 的唯一匹配，不是技术进展；Google DeepMind [GNoME 新闻](https://deepmind.google/blog/millions-of-new-materials-discovered-with-deep-learning/)标当日，为材料筛选领域研究，AI for Science 暂缓。Google [Universal Self-Consistency](https://deepmind.google/research/publications/50879/)和 [SODA](https://deepmind.google/research/publications/44213/)展示日期线索，须分辨页面入库、正式日期和实际首稿，不能单用标签建候选。#15/#20/#41/#49/#394 等风险条目只留身份与防御/非操作性排除范围；不保存攻击复现或危险步骤。

## 机构补查与首公开反证

- **Google / DeepMind：** USC 和 SODA 官方出版卡当天标签均对应序列化的 00:00 UTC，正文链接分别指向 [2311.17311](https://arxiv.org/abs/2311.17311v1) 和 [2311.17901](https://arxiv.org/abs/2311.17901v1)；两件都不在本窗的 711 原榜中。官方 v1 提交分别为 11-29T02:07:09Z、18:53:34Z，按同期常规公告最早均为 11-30T01:00Z；[USC DOI](https://api.datacite.org/dois/10.48550/arxiv.2311.17311)和 [SODA DOI](https://api.datacite.org/dois/10.48550/arxiv.2311.17901)分别登记 11-30T02:28:27Z 和 02:41:56Z，均 `findable`。因此不把当前出版卡标签当作 arXiv 公告日或当时正文已上线的证明；只有能证明 11-29 BJT 已有正文的同期作者页或带日期精确 PDF 才重开本窗。Publications exact CDX 在 UTC 11-29 无索引行，不等零。
- **Anthropic：** [Bedrock Claude 2.1 官文](https://aws.amazon.com/blogs/aws/amazon-bedrock-now-provides-access-to-anthropics-latest-model-claude-2-1/)虽显示 11-29，正文 `<time datetime="2023-11-29T08:43:55-08:00">` 折为 BJT 11-30 00:43:55；是云分发事件，不能回作模型首发或本窗增量。Research exact CDX 11-29 空，缺实际目录。
- **Qwen：** [72B Chat 官方工件履历](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main) 11-29T10:43:59Z 有 `init upload`，但[作者正式时间线](https://qwenlm.github.io/blog/qwen/)把 72B 和 1.8B release 均标 11-30；只认为工程上传早于正式发布，不证明当日可下载。[Qwen-Audio-Chat](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)首件 11-30T09:38:14Z，默认支 GitHub date-slice 403。当前仍缺精确本窗对外可用依据，不搬移发布日。
- **其余源：** Meta Research exact CDX 11-29 空，当前官方域名线索仅显示窗外 FAIR 周年。Kimi Platform Blog、Z.ai Research、MiniMax Blog 当前 200 不能恢复 2023-11-29 历史实体；ChatGLM3 与 PaddlePaddle/ERNIE 的默认分支 BJT 当窗 GitHub 查询 403。恢复点均为本窗具日期和题名的原始历史目录或同期作者文章。
- **Seed 目录与旧家族：** [2023 年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 `x-tt-locale: US`、无 locale query 实返 11 个 `sub_article_list` 实体，`total=12`、`has_more=false`、`next_page_token=""`。逐项转 BJT，11-28 无实体标签，非同期零发布；11-29 仅 ID 13 Diffusion Glancing Transformer（`PublishDate=1701187200000`，更新时钟为 2026-04-02）。此家族 v1→v2 确版差分与次日榜归属见 [REVISIONS](REVISIONS.md#seed-id13-diffusion-glancing-transformer-窗外重要修订)；缺失的 1 条是独立覆盖保留。
- **MagicAnimate #167，窗前已公开的同证据：** [GH Archive 原档](https://data.gharchive.org/2023-11-23-3.json.gz)的 PushEvent `33562605728` 为 2023-11-23 03:14:35 UTC（BJT 11:14:35），仓 ID `721522144`、`refs/heads/main` 的 head `c0682319ff979f97fc8e028f841a041f0e2bee9c` 已含[预印 PDF](https://raw.githubusercontent.com/magic-research/magic-animate/c0682319ff979f97fc8e028f841a041f0e2bee9c/assets/preprint/MagicAnimate.pdf)。与 [arXiv v1](https://arxiv.org/pdf/2311.16498v1) 都是 10 页，PDF 的 SHA-256 分别为 `37403051fc1641680adea3a2b16007b41a7b75bcc55eece346bf3956b558a491` 和 `fcecbafffe2ddb81ef10d872e2e59adadfb36142e9b7b924de01dbbfabe5b6be`，不是同一字节；但 p.7 表 2 的同／异噪声 L1 3.13／3.03 与 FID-FVD 21.75／22.50 完全相同，足以撤下原采用理由，不声称全文完全一致。Seed BJT 11-27 标签、arXiv 投稿时钟和本窗 arXiv 公告皆不推翻该较早公开证据。

## 版本定位进度

- 高信号原榜与官方历史已联接：#512 DSI++ v1→v2、#555 Cross Entropy Difference v1→v2、#557 DINO+Diffusion v1→v2、#569 Efficient Adapter v1→v2、#570 Masked Diffusion v3→v4、#619 FELM v1→v2、#634 Reward SAE v1→v2、#637 LoftQ v3→v4、#687 ShareGPT4V v1→v2、#696 Griffon v1→v2、#711 Video-Bench v1→v2；提交时刻不直接做公开日期。#601 只搜允许的防御证据，不收攻击复现。
- [ShareGPT4V v1](https://arxiv.org/html/2311.12793v1)／[v2](https://arxiv.org/html/2311.12793v2)已核 §5.4/Table 4–6：同图不同 caption 的 558K 对照在 v1 已有，两版 Table 5 的 1539.8 与正文 1549.8 冲突均已存在，v2 没有为该具体命题新增纠错或扩展；不能用改大 PDF 或图例编号记重新发现。已定为仅采用附录 A–D 的谱系与审计差额；不采用冲突值，不重算 MME Perception 增益。
- [LoftQ v3](https://arxiv.org/html/2310.08659v3)／[v4](https://arxiv.org/html/2310.08659v4)已核 Table 2 的 2-bit uniform/seed 中位数关键数值一致；指标抬头误简称从 `Mcc` 到 `Matt` 未改变实质。不要再次收 v3 已有的低秩初始化收益。仍需检 v4 新增小节、附录与 artifact 支持变化。
- 进一步完整差分结果见 [REVISIONS](REVISIONS.md)：#637 新增 footprint 与卷积构造；#687 新增数据谱系、词法分析与示例/提示附录；#711 修订 C-UniVi 的若干基准值，部分名次改变。已完成作者定点核稿，三项待独立校准；不能用它们替其它 Replacement 检查。

## 第二批完整题摘筛选

新增拟入，逐项独立校准；以下全部为本窗 New 栏、非旧稿覆盖：

| 榜位 | 新的具体设计选择 |
| --- | --- |
| #90 [Sparsified VideoQA inputs](https://arxiv.org/abs/2311.16311v1) | 用可学习选择分开输入稀疏度与视觉/文本互补；核在固定输入预算时字幕是否让偏静态的任务看似不需视频。 |
| #124 [Manifold Preserving Guided Diffusion](https://arxiv.org/abs/2311.16424v1) | 采样梯度沿潜流形近似的更低成本分支；同 NFE 的单步费用与保持画质是两个不同对照。 |
| #159 [Partially Shared U-Net](https://arxiv.org/abs/2311.16488v1) | 私有高分辨率路径保留模态细节、共享层部分合并分布，另以联合 infilling 选择条件/生成对象。 |
| #174 [StraightFM](https://arxiv.org/abs/2311.16507v1) | 来自整个教师分布的两向配对代替微批近似耦合；端到端账应计建配对、学生训练与减少的迭代。 |
| #226 [Accelerator monitor placement](https://arxiv.org/abs/2311.16594v1) | 有限探针下定位单 PE 与保证定位多个并非一回事；依赖故障模型、信息传播与面积约束，防御性可观测性。 |
| #274 [EMMA](https://arxiv.org/abs/2311.16714v1) | 平行文本/视觉世界把教师反思的动作指导迁入视觉 agent；要求任务有共享映射，仅模拟环境。 |
| #355 [SparseCtrl](https://arxiv.org/abs/2311.16933v1) | 将稠密控制观测替换为带缺帧条件编码、保底模型不变，核控制点数与时序质量，不当世界模型。 |
| #379 [MVBench](https://arxiv.org/abs/2311.17005v1) | 从静态任务构造须用时间线索的任务，需抽核 frame-only 和语言先验基线，不把增榜当贡献。 |
| #398 [EILEV](https://arxiv.org/abs/2311.17041v1) | 把上下文示例的动词/名词簇及长尾改为训练构造变量，核对 VLM interleaving 与数据分布两者，不外推所有视频。 |

代表不收：#10 情绪识别单领域 VAE，无一般缺失模态边界证据；#261、#300 为技术梳理；#374 汇总声称达到 ChatGPT 的条目而非受控模型比较。#199 的层级计划/自评暂未显示超过已知流程组合的可复验增量，定点看等预算对照前不入表。#110 的小规模接触任务不扩展为通用 VLA 或物理安全结论。#13/#54/#104/#131/#163/#169/#277/#287/#305/#321/#350/#358/#378/#389 尚需按可判命题逐件收窄；没有把完整题摘阅读等同证据审阅。

## 恢复点

待独立校准本批、继续其余题摘与机构目录。#26/#141/#151/#159/#167/#200/#313/#355/#378/#379/#398 已读完整题摘，未逐个关闭；优先按当窗同主题比较候选而不按关键词或同厂牌归并。定点修订队列 #512 DSI++、#555 演示选择、#557 DINO+Diffusion、#569 adapter、#570 masked diffusion、#601 防御、#619 FELM、#634 reward SAE、#637 LoftQ、#687 ShareGPT4V、#696 Griffon、#711 Video-Bench；只做实际变化核验，危险项不得转为操作性证据。作者不签 §6。

## 追加局部证据与待决

- 智谱关联 #313 [CharacterGLM v1](https://arxiv.org/html/2311.16832v1) 窄候选：服务反馈选择不仅是收集一般聊天，还要明确同一角色的属性/行为与人的定点更正。§3 使用人工角色对话、带人工口语改写的合成数据、文学双人片段和用户修订；§4.1 独立测量维度，10 位标注者各建两个角色跨 11 模型，至少 20 轮。§4.2 是逐轮选择的轨迹，不是每模型各自完整独立会话，66B 对 GPT-4 的四类方向不一致。未看到等预算的部署反馈消融可单独归因，全盘“超过 GPT”不采。只用原榜确认论文公告和 v1 实验，不把计划发布或机构白皮书的后续开源当此日；建议局部人评证据，独立方校准是否改变长期判断。
- #26 [CPU Diffusion 量化](https://arxiv.org/abs/2311.16133v1)：现有 QAT 与蒸馏的组合要看到各自消融、相同分辨率/步数及端到端 CPU 速度才有准入理由；摘要不足以判为真正边界，不靠题名录取。#141 [TextDiffuser-2](https://arxiv.org/abs/2311.16465v1) 与 #378 [Ranni](https://arxiv.org/abs/2311.17002v1) 分别用行级文本布局/语义面板作为明确中间表达，不能只因都加 LLM 而并组；各自需核控制粒度、错误传递及人评/自动分离。
- #151 [Visual Supervision](https://arxiv.org/abs/2311.16479v1)：关系细粒度指令和分割辅助损失可分别消融，应与 #352 推理期对照方法分开；+8.4% 先核其指标、基数和模型再用。#167 已依早期公开确版转入本页具名排除，不在 §3／§4。#200 [RTLFixer](https://arxiv.org/abs/2311.16543v1)：正常 HDL 的编译错误反馈不是逻辑正确性，若保留只核编译通过与功能通过的差距及工具预算，不涉及漏洞复现。
- [追加修订记录](REVISIONS.md#追加确版差分)已补 #512/#555/#557/#569/#570/#619/#634/#696 八组 exact HTML 对照。索引与检索、扩容预算、单独训练的瓶颈层、训练和推理资源、GPU-days、评价版本、探针重构、框协议各自分开。另有 #637/#687/#711 三项先前证据。#601 仅允许防御边界，未打开或保留可复现操作，不能以这十一项作为来源完成。
- #332 [Falcon v1 §5.3](https://arxiv.org/html/2311.16867v1) 日期与真实增量收窄：[作者参与的 09-06 发布](https://huggingface.co/blog/falcon-180b)已披露 180B、3.5T 和多查询；[云方 09-11 文章](https://aws.amazon.com/blogs/machine-learning/falcon-180b-foundation-model-from-tii-is-now-available-via-amazon-sagemaker-jumpstart/)已披露约 4K A100、Gigatron 的 3D＋ZeRO、Triton 与 S3。11-29 只保留 v1 报告新增的具体拓扑/条件：p4d 每节点 8×A100 40GB、50 Gbps/GPU，组内 TP 与跨节点流水的延迟压力不同；作者观察 interleaved 1F1B 在每 replica 约少于 64 个 microbatch 时更有用，batch ramp-up 后未见加速。不是最优通用阈值，需核比较的吞吐和并行条件；[v2 官方历史](https://arxiv.org/abs/2311.16867v1)显示提交 11-29T19:45:10Z，已晚于本窗闭合，不能借后版图表替代 v1。

## Cross 栏题摘抽核

按原榜 #412–472 的实际主题筛：#414 多模态量子架构完整题摘要为概念设想、未给主线可比结果；#431 为临床纵向统计；#441 为光场 SR 专用角度/空间分解，摘要没有大模型约束或跨任务的支持；#450 物理约束仅一个玩具动力系统；#466 是计数分布应用，不收领域结果。#415/#416/#419/#427 等只按用户的生物安全与 AI for Science 范围从题名排除，不深入应排操作。

- #464 [光子 Tensor Core v1](https://arxiv.org/abs/2311.16896v1) 高信号代表排除：`cs.ET` 交叉，整层器件反馈支持点积及小型图像实验，但 65 GOPS 是每神经元口径，没有大模型输入/批量、跨层迁移、精度与系统级成本比较。不能由点积宽度 131,072 推断可用的 LLM 加速。
- #467 [预条件 SGD 步长 v1](https://arxiv.org/abs/2311.16956v1) 拟校准一项训练理论边界：把局部方差同曲率代理分开用于步长，而严格收敛声称限二次目标；曾在经典图像分类验证不等于预训练结果。核对预条件下假设与估计额外开销，未证实长程 SGD 可代主流优化器。
- #463 [空间 Nonlinear ICA v1](https://arxiv.org/abs/2311.16849v1) 主类 `stat.ML`，本窗 CS Cross 实见；拟检查 `WORLDVIEW-REPRESENTATION` 能否承载“时空依赖提供识别条件，Gaussian 极限要求不同协方差核”的反例边界。若与主线只有数学类比则排除，若保留只作假设明确的表示理论，不把该结果读成 Transformer 学到真实潜因子。

## 终核入口

- [日报 §4](../../30/README.md#4-证据与知识整合)与 §3 的作者交接包括 44 个 arXiv 新证据家族、18 个 Replacement 实质增量、3 个表外发布或接口事件。首批 16 项、高信号排除、全表及 [确版差分](REVISIONS.md#末轮确版核验)（含 Seed ID 13 与 MagicAnimate 的归属改判）须非作者复核。旧恢复点仅保存发现过程，不代当前游标。 [独立版本回执](REVISIONS-CALIBRATION.md)已核原 19 项；#626 改列排除，#570／#695 已修定位，#601／#650 各自按安全范围记录，待核实际更正。
- 已闭的来源切片：CS 同时期三栏至 #711；[OpenAI RSS](https://openai.com/news/rss.xml) 复读 1,457 条，BJT 11-29 当日仅 16:00 的人事公告，不作技术证据；DeepSeek 确认的四套权重、卡和公开事件；Stability 厂方公告/论文；Trainium2 和 Bedrock GA 的官方日期及其公开范围。Amazon Q 的原文时间为 11-28 09:39:26 PST，即 BJT 11-29 01:39:26，是产品预览，不给可核机制或对照。Bedrock GA 11-29 01:01:11 的两种公开接口不同于九月预览，纳入有界的检索/生成分层。AWS 宣布未来集群的目标不计已实现/已部署。
- [DeepMind Publications 第 8 页](https://deepmind.google/research/publications/page/8/) 11-29 实列四篇：上文已核 USC、SODA，另有 [Keypoints](https://deepmind.google/research/publications/61281/) 与 [Soft Mining](https://deepmind.google/research/publications/61180/)。同作者 [2312.00065 v1](https://arxiv.org/abs/2312.00065v1)、[2312.00075 v1](https://arxiv.org/abs/2312.00075v1) 的提交是 11-29 19:43:38Z、23:48:46Z（均已在 BJT 下一日）。各自 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.00065) 与 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.00075) 的 v1 更新为 12-04 01:01:05/01:01:18Z，登记为随后 02:20:20/02:20:34Z；两个项目仓 API 403。只支持 arXiv/DOI 时钟，不从政府/机构入库日反推正文首发。`SRC-GOOGLE-AI` 仍保留同期技术正文缺口。Meta 两个具名近邻 [Ego-Exo4D](https://ai.meta.com/blog/ego-exo4d-video-learning-perception) 与 [Audiobox](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/) 明示 11-30，未搬入本窗。
- 其余代表排除：#199 OKR 更偏主观故事连续性比较，文中 3.34/2.875 那组无等提示调用/不同生成器隔离，无法推出独立编排机制增益；#287 只给特定 BEV 在合成天气上的感知适配，不作为跨域协作通信和真实控制 evidence；#463 非线性 ICA 的空间依赖识别要特定过程/协方差结构，实际处理是领域遥感时间序列，不插入通用 Transformer 可识别性结论；#404 物理软机器人形状模拟不进入 VLA/训练服务主线。#15/#20/#41/#49/#268/#394 只作安全范围排除或非操作性防御抽核；#601 v2 新增经验防御主张但证据不足，#650 只有题摘一致可证，两项均不采用，见[确版排除](REVISIONS.md#末轮确版核验)。不记录复现或攻击细节。其它局部领域应用、综述和未受控名次不充主线候选。

## Books 具体比对

- `INFER-TENSORRT-LLM`：[Ch49「量化为什么不自动带来加速」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有读取量、scale/对齐、反量化执行路径与端到端设备测量的区分。Fast 2-bit 是当日作者的旧配置实数和同显卡反侧，没证明新的普遍量化轴，拟已有覆盖。
- `TRAIN-PIPELINE-PARALLEL`：[Ch38 的 stage balance](../../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)已按 stage 算时、驻留和链路费用共同择分区。Falcon 的互联和交错微批使用结果是设备/阶段例外，不能变成通用阈值，拟仅报告。
- `MULTIMODAL-GENERATIVE-PARADIGMS`：[Ch24 的迭代状态](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)与[一次求值的压缩](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)已有迭代语义和设备成本两类。ADD/MobileDiffusion 的小步数成绩和不同训练预算只增强特定配置的历史例，不写固定 FID、手机时延或统一少步方法。
- `TRAIN-DATA`：[Ch27 的数据质量验收](../../../../../books/part-04-training-system/27-data.md#数据质量不能只看-validation-loss)与[谱系](../../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本)可容纳 MobileCLIP 的合成资料与教师开销分账，局部量不改长期规则。Bedrock GA [Ch76](../../../../../books/part-07-agent/76-rag.md#先沿一条证据走完检索与生成)已有来源片段与生成器角色划分，只保留接口发布历史。没有共享写入。
