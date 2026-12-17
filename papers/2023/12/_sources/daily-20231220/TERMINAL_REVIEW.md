# 2023-12-20 独立终验：覆盖与候选边界

复核者：12-11～12-15 日期隔离作者，非本日报作者。路径、标题、窗口一致；BJT 2023-12-19 = UTC `[12-18 16:00, 12-19 16:00)`。本回执不重审主对话独占的末段七项、PowerInfer 或共享 Books；发现普通可执行尾项，暂不签 §6。

## 已核与既有回执

- 当前 §3 33 个唯一材料链接，§4 同 33 个标题/链接且顺序一致；所有候选日期 `2023-12-19`。14 个每日来源 ID 与清单一致，上海交大 IPADS 单列。未见混元旁路或周常源扩扫。以本页实际窗口复算，不用日历或提交日期代公告。
- 独立复取 [04:53:54Z 原榜](https://web.archive.org/web/20231219045354id_/https://arxiv.org/list/cs/new)，HTTP 200、2,317,185 bytes，SHA-256 `d37cc6fe7e57e9631383f5c191bc4ddd3cd6863925f249551c73252717e5cce9`，确有 `New/Cross/Replacements for Tue, 19 Dec 23`。此轮同一右缘链接与 `if_` 回放遇 429，双榜逐项一致沿用[先前实取](CALIBRATION.md)，不把本轮未读成新成功。独立复取 DataCite 正控 Cascade `registered=06:27:01Z` 与跨日反控 Look Before `05:53:41Z` 均 findable；后者只能依原榜排除过早的日程推断，不拿 1,430 全类登记代 CS 榜。
- 早批准入、窗口与安全抽样见 [CALIBRATION](CALIBRATION.md)，局部证据与两项重要修订/兼容组见 [EVIDENCE_RECHECK](EVIDENCE_RECHECK.md)，第三批及 SPT/SDEdit 返修见 [EVIDENCE_THIRD](EVIDENCE_THIRD.md) 和 [CALIBRATION_REVISIONS](CALIBRATION_REVISIONS.md)。[PowerInfer 独立主回执](POWERINFER_REVIEW.md)的 Ch54 已有覆盖和 [SPT 真实 Ch29 POST](BOOKS_POST_SPT.md)均已在当前正文消费。主对话 [末段七项独立证据](EVIDENCE_REVIEW_LAST_TOPICS.md)已落盘，当前作者据回执处理；我没有再做该七项。以上复用以回执实际检查范围为限，准入不替证据。
- 来源保留分层抽检：[DeepSeek 官网](https://www.deepseek.com/)和 [Seed 历史 Pubs](https://seed.bytedance.com/en/public_papers) 的 12-18～19 exact CDX 此轮均 200 空；百度两个官方 `develop` / `release/v1.5` ref 的窗内查询均 200 `[]`，技术博客 exact 200 空；这不能替历史目录。Moonshot 公共组织接口按建档正序可见同年 Cookbook（2023-11-10），需按下段定点核，不因当代博客空档跳过这个具名已存在的入口。Seed 最早五个当前组织仓起于 2024-04-19，不能覆盖历史组织/撤销仓，也不补 US 缺实体和 CN 空记录。OpenAI Research CDX 复见同期帧，与已回放载荷及已证 Beta 的不一致互相校正；有限栏目不能推出全域零。Graft 的 [作者 PDF](https://fangmingliu.github.io/files/TPDS23-Graft.pdf)实取 200、2,132,340 bytes，首页刊期为占位，12-01～19 exact CDX 200 `[]`；[Crossref 原记录](https://api.crossref.org/works/10.1109/TPDS.2023.3340518)为 `created=2023-12-07T19:52:26Z`、`published-online` 缺、正式 2024-02，继续隔离，不重复请求相同旧字段。

## 需作者定点补筛，不先签收

原榜用于主题检索，不全扫 1,154 条；本轮在 New/Cross 按 PEFT、对齐/融合、文档训练数据、上下文、检索/计算等同义主题补题名/题摘。当前 README 和过程稿均未见下列七个 ID 的处置。前三类不是此前七篇的证据返工；这里只给准入差额和可接受范围：

| 原榜位置与确版 | 实质信号或排除边界 |
| --- | --- |
| N41 [GSVA](https://arxiv.org/abs/2312.10103v1) | 不只是分割指标。相对仅 `[SEG]` 的接口，明确复数目标的多掩码对齐与空指代的拒绝 token；应先查 LISA/gRefCOCO 已有契约，再决定是否窄收 Ch23。不能只按垂直应用排除。 |
| N62 [Gradient-based Parameter Selection](https://arxiv.org/abs/2312.10136v1) | 以任务梯度选原位可训练参数，而非增挂低秩层；定点比较随机/固定选择和梯度获取、optimizer 状态及训练开销。仅看通用 ViT 任务，分离领域测试；不采「零训练成本」宣传，2024 会稿不是 2023 证据。 |
| N63 [FuseMix](https://arxiv.org/abs/2312.10144v1) | 冻结单模态编码器后在 latent 做成对增强并学对齐，才是可检验增量。不要把未计的编码器预训练与小 adapter 的资源直接拼作 600×；查相同冻结基底的消融和文/音检索实际评价。 |
| N77 [WordScape](https://arxiv.org/abs/2312.10188v1) | 从 Office Open XML 同源取得渲染/结构标注，可能削弱靠纯像素伪标签或人工标注的成本；须看噪声、渲染抽取、下游迁移反侧，不能只凭 40M 规模决定。 |
| N552 [Paraphrasing the original text](https://arxiv.org/abs/2312.11193v1) | 拟以语义改写训练长上下文，查与相同 32K 模型/数据量的对照、训练证据与实际可用长上下文；先看当窗同核心卡/数据出处，再决定仅试验或贡献准入，后续 v2+ 不倒填。 |
| N15 [下游图像系统偏差评估](https://arxiv.org/abs/2312.10065v1)、N247 [跨语言可靠性评估](https://arxiv.org/abs/2312.10524v1) | 属已出现的设计反证和安全信号，不漏。N15 限成对评价及模型用作编辑/分类时的条件，先查旧公开；N247 只核是否有可重复的防御分层评估结论，不查不采攻击流程、提示、攻击参数或复现。 |

其它抽样：N53 地球观测、N124 零售分类、N268 GNN 专用图计算、X717 视频编码加速只作领域/负载边界，不能用标题中的 foundation、单卡、accelerator 或 Transformer 单词触发候选；无须深查全榜。R1074 仅范围排除，不复查可操作材料；R1037 控制工具原表复用和 #617/#620 静态兼容已由既有回执覆盖。现阶段须补上表主题处置后再定案，不把它们写成外部缺件。

**Moonshot 局部尾项已实查。** [公开组织前五个仓](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=5)中本窗年内已存在的三仓是 `MoonshotAI-Cookbook`、`moonshotai.github.io`、`.github`，下一个当前所见创建于 2024-02-06。三个实际官方默认 ref 的 [Cookbook](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z&per_page=100)、[站点](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z&per_page=100)、[组织配置](https://api.github.com/repos/MoonshotAI/.github/commits?since=2023-12-18T16%3A00%3A00Z&until=2023-12-19T15%3A59%3A59Z&per_page=100)在同窗均 HTTP 200 `[]`。这闭合三个具名仓的日切；历史 Blog / 撤销仓 / 非默认 refs 不因此闭合，仍只凭具名同期原件重开。

## 返稿一：三项独立准入

已经核[作者交接 N41/N62/N63](TERMINAL_AUTHOR_ADMISSION.md)，同早榜三个身份、各版 HTML HTTP 200；同意均窄准入 `2+2+2=6`，不预填日级 §6、不做实际 Books 写入。可据此完成各正式证据：

- GSVA [T4](https://arxiv.org/html/2312.10103v1) 的 `N-acc` 是空目标样本的拒绝准确率，不是所有样本安全性；完整对去 `[REJ]` 为 56.45/30.32，`gIoU` 63.32/51.57，去掉表达但保留两个 token 为 0；另与同表系 gRefCOCO val 的已微调 LISA 比，`N-acc` 54.67 vs 56.45，不能用未适配 LISA 的 2.71 当唯一强对照。
- Gradient-based Parameter Selection [T6/Fig.4](https://arxiv.org/html/2312.10136v1) 固定筛选口径，CUB 86.86 / 87.30 / 88.07，与逐神经元随机 87.17 和 `Head+CE` 87.05 分列；Cars 逐层 90.03 vs GPS 90.10，差距小。屏蔽更新不代表减少实际前向和存入所有梯度的峰值；只核通用视觉适配，不引医学结果作系统证据。
- FuseMix [Fig.5c](https://arxiv.org/html/2312.10144v1) 无增强 80.5/66.1、RQ 82.6/67.8、FuseMix 84.8/71.2，按 Flickr30K I→T/T→I。精确版将预提取与适配合报约 5 GPU-days、单 V100，摘要与 CLIP 的比较不含原冻结编码器预训练，也非同硬件/数据的纯增强因果。正式审阅留配对系数、冻结/训练边界及音频定量另列。

## 返稿二：一项独立准入与三项排除

- N77 [WordScape v1](https://arxiv.org/html/2312.10188v1) HTTP 200；赞成 `2+2+2=6`，只收同源文档结构加渲染定位的训练数据生产接口。T4 的 200k 预训配额下，目标 1k 页 WordScape / PubLayNet / 随机是 .508/.467/.299，69k 则 .755/.745/.753；目标数据充足时差额近零，须保此反侧。文档正文、渲染失败、标注用规则及许可单独检查；链接数、估算页数与实际所处理快照分列。不把 FUNSD 字框当 OCR 或监督真值，不提共享 Books 写入。
- N552 的[原模型卡原始载荷](https://huggingface.co/yuyijiong/Qwen-14b-chat-yarn-32k/raw/8aa67aa5ed76df38613650785ba7d9f884541d41/README.md)及[仓公开日志](https://huggingface.co/api/models/yuyijiong/Qwen-14b-chat-yarn-32k/commits/main)实取 200，确版哈希时间 `12-14 07:58:25Z`，卡正文自述 12-14 发布，并给 `.94` 与该方法的任务体裁。作者附加 `.34` 旧参照不能隔离模型/位置扩展/数据：同核心不重计，真实 32K 不是这个 6K–10K 的被测人口。
- N15 [会场具名目录](https://sites.google.com/view/icbinb-2023/papers)实复见相同作者与题名，[arXiv v1](https://arxiv.org/html/2312.10065v1)实读同两任务和报告中的三格；OpenReview 当前直取 403，接受已在[作者交接](TERMINAL_AUTHOR_ADMISSION.md)实际对照的会稿，不将当前网页冒充本次取得的 PDF，更不称某个更早时刻为全球首发。没有能改变本窗处置的新增评价，排除再计。
- N247 已核精确 v1 题摘与作者范围决定，安全信号留「覆盖实际支持语种」的防御验收，不因单一已测服务把流程泛化，不采用攻击输入或方案，不声称已验证防御效果。保留安全排除，不进 Books。
