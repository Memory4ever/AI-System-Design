# 2023-10-18 来源记录

本日作者稿由 Carver 负责；主对话单独复核。日窗为北京 2023-10-17 独立自然日，即 UTC `[2023-10-16T16:00:00Z, 2023-10-17T16:00:00Z)`。无共享写入，无 Catchup，不访问暂停来源。

## arXiv 原榜与日期

- [同窗官方页面回放](https://web.archive.org/web/20231017150248id_/https://arxiv.org/list/cs/new) 页头 Tue 17，原始捕获 UTC 15:02:48。用户提供且作者复算 `/private/tmp/asd-oct18-cs.html`：2,241,987 B，SHA-256 `80fbd804b5c503d34d7c009b0c0c2b102c67fddfcefb46282f053247fc26ddf6`。以实际条目标签切分：New #1–630，Cross #631–702，Replacement #703–1138。路径和指纹只作重开入口，不把捕获时间当实际首发时间。
- [2023 年时段的官方日历说明](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 对应星期一美东 20:00 名义公告，即 10-17 00:00Z、北京 08:00；同窗原榜确认这些 ID 当期出现。公示周期不代替更早项目／论坛证据；Replacement 列表的未带版本 ID 不足以确定今日侧版本。
- 主题标题筛查：#1–265 与 #266–1138 分段读，从语言／基础模型、训练、GPU、系统、多模态、推理与检索缩到具名检查，不将宽榜当作逐项全文队列。首批原题录 #27/#41/#43/#53/#72/#82/#83/#143/#211/#229/#237/#265 实读；第二层实读或筛选 #8/#12/#61/#67/#98/#184/#187/#198/#207/#226/#240/#272/#316/#322/#362/#368/#382/#385/#437/#487/#496/#504/#543/#556/#558/#586/#606/#614/#620/#625/#700。已纳入项以 §3/§4 精确版本为准。
- 补检将 language model/LLM/Transformer、KV/quantization/LoRA/MoE、GPU/parallel/accelerator/checkpoint、world model/multimodal/speech、generation/diffusion/sampling、reasoning/alignment/factual/retrieval/memory 等同族词用于第一遍定位；New/Cross/Replacement 的标题信号分别为 158/14/119，仅标题命中，不是 291 篇要逐项关闭。以原榜上已知机制、作者发布和排序边缘的具名项补词回读，跨类按 ID。最后再查第二批 Replacement #723/#903/#909/#911/#995/#996/#1052/#1058/#1095，版次看独立账。安全和非主题类不扩成全文检查。
- 代表排除：#35 综述与 #147 领域综述不提供拟改变项目设计的原始对照；#107 车内问答、#111 古汉语窄域测试、#220 垂直金融后训练、#233 人体姿态情绪、#243 客户意图应用没有独立近因机制或跨场景协议；不是因为未看到原日期。#93/#345/#1127 只按榜上题录做范围排除，不展开攻击机制；#615/#880 仅题录范围排除，不进入双用途生物或密码研究；#625 不采用现实环境可执行规划，#700 保留一般数据治理视角，不研究可操作复现／抽取。这些是复核样本，不代替余下具名高信号项。

## 具名早稿与本窗差额

| 原榜 | 早稿与公开归属 | 本窗处置／重开 |
| --- | --- | --- |
| #72 MiniGPT-v2 | [10-15 日报原记录](../../15/README.md)、[同窗前固定原 PDF](https://raw.githubusercontent.com/Vision-CAIR/MiniGPT-4/bf36d7fb89f966e92fdd46a4d7a59c8dfaf461b4/MiniGPTv2.pdf)、[ICLR note](https://openreview.net/forum?id=nKvGCUoiuW) | 与 [arXiv v1](https://arxiv.org/pdf/2310.09478v1) 做全文 PDF 文本连续 7 词片段，早版 7,635 个全包含在新稿，新增 6 个仅版眉；定点复对任务 tag、三阶段、Table 5 的 49.8/48.6 与 4×A100/24h，未发现机制或结果增量。排除重发。 |
| #143 STORM | [OpenReview 题名搜索](https://api2.openreview.net/notes/search?term=Efficient%20Stochastic%20Transformer%20based%20World%20Models&content=title&limit=8) 同题 `WxnrX42rnS` 的 `cdate` 05-09 10:15:45Z、`pdate` 09-21 19:50:59Z、`odate` 11-02 18:28:42Z；[会议规则](https://nips.cc/Conferences/2023/CallForPapers) 说接收后公开但未绑定该正文何时发放。[GitHub archive](https://data.gharchive.org/2023-10-13-21.json.gz) 公开 CreateEvent `32553737674` 21:04:57Z、`32553740580` 21:05:07Z（北京 10-14）；[初始固定树](https://api.github.com/repos/weipu-zhang/STORM/git/trees/8643d5edd3315298e186927fcdee4ac3ed53dfa7?recursive=1)、[初始说明](https://raw.githubusercontent.com/weipu-zhang/STORM/8643d5edd3315298e186927fcdee4ac3ed53dfa7/readme.md)实取，有速度测试配置、实验种子及预采轨迹消融的早期实现，不含同期 PDF。 | [arXiv v1](https://arxiv.org/pdf/2310.09615v1) §§3/5、Tables 1/2 有单随机 latent 对 IRIS 多 tokens 的差异，良性模拟 Pong 的 STORM 11 而 IRIS 15，不能由聚合确认全游戏改善。OpenReview note 直取、历史 edits 与 PDF 均 403；早代码不证明论文已公开，也不证明首次技术贡献。仅当找到冻结的 9–10 月公开正文或历史 ACL/timestamp＋固定稿，再判此窗 §3 的首篇报告或实质修订；不把模拟向真实控制推广。 |
| #211 KGQuiz | [OpenReview 题名结果](https://api2.openreview.net/notes/search?term=KGQuiz&content=title&limit=15) 中 `ykk9WsLia5` 的创建 2023-10-05 16:31:54Z，但 `pdate` 2024-01-23 06:43:59Z、`odate` 2024-05-23 01:44:23Z；其他两个同题结果也是 2024。这里的创建不是公众可见。 | 未见早日公开正文，当窗 arXiv 取证用于普通知识读出，不采专业领域内容。 |
| #229 Abstract Symbols | [ICLR 同题公开 note](https://openreview.net/forum?id=STUGfUz8ob) `odate` 2023-10-13 16:17:52Z，即北京时间 10-14 00:17:52；非 09-22 的私下提交。 | [exact v1](https://arxiv.org/html/2310.09753v1) 4.4/5.1/5.2 和 §6 已读：实值标签的随机特征极限不等新词复制；同题早版冻结文件与 edits 403。早首发不收；只在获旧稿 §4–6 后核是否有新假设或结果改动，本窗不先评分。 |
| #614 Llemma | [ICLR 同题公开 note](https://openreview.net/forum?id=4WnqRR915j) 同为上述北京 10-14 公告批；另一 Math-AI note 10-28。`cdate` 不是早发日期。 | 不能将 [arXiv v1](https://arxiv.org/html/2310.10631v1) 当新论文；只在旧稿或同时发布的冻结模型卡有独立新增说明时重开。只考虑良性数学训练和评价。 |
| #620 In-context Pretraining | [ICLR 同题公开 note](https://openreview.net/forum?id=LXVswInHOo) `odate` 同为北京 10-14，后发 ACL/ICLR 汇集不是这一天首发。 | [v1](https://arxiv.org/html/2310.10638v1) 的相关文档拼接和随机／近邻基线不能再次作为首发；旧原件和 edits 403，恢复需当时 PDF 的算法与主表。 |
| #8 Compositional Abilities | [OpenReview 同题早稿](https://openreview.net/forum?id=ZXH8KUgFx3) 的 `odate=pdate` 2023-06-23 20:34Z；NeurIPS 终稿不是 6 月版本替身。 | 核 arXiv §§3–4 仍为受控概念图；恢复须早稿真实实验与限制。没有版差证据不作本窗新。 |
| #67 Timestep Aligner、#316 FiLM、#385 Step-level Reward、#606 ICL representations | [Aligner](https://openreview.net/forum?id=7gUmlgc9q0)、[FiLM](https://openreview.net/forum?id=UbOzNf6hGq)、[Step-level Reward](https://openreview.net/forum?id=RSQL6xvUYW)、[ICL representations](https://openreview.net/forum?id=ikwEDva1JZ) 的同题记录 `odate` 都是北京 10-14 00:17:52。 | 不以当窗 arXiv 充首发。复核只比较旧固定稿与 arXiv：Aligner §3/4 的采样时间与同 NFE FID 表、FiLM Tables 1–2 的掩码与解码顺序、PRM 只取良性数学 Tables 1/3 的追加代价和终答、ICL 只核表示迁移实验。当前没有同期冻结旧稿的版本差额证据。 |
| #12 iRank、#504 RankC | [iRank](https://openreview.net/forum?id=R7f5euZ9RA)、[RankC](https://openreview.net/forum?id=MLKLYoXypN) 同为 EMNLP 同题 note，`pdate` 2023-10-07 约 20:08Z，`odate` 12-01 约 19:42Z。 | 可得的 iRank 会议 PDF 与 arXiv Tables 1/2 实例相称（验证次数降低不保证嵌入费用后更快）；RankC 的候选必须跨语言逐一对齐，规模增大时事实正确率涨而一致性近似不变。OpenReview 当前跳验证页，旧公开下载或同期 ACL 记录未得；不凭接收时间判早公开，也不以当前 PDF 回投。应只重开早稿正文与权限，并据此定本窗是否有真正新增。 |
| #368 NASH | [OpenReview 同题检索](https://api2.openreview.net/notes/search?term=NASH%20A%20Simple%20Unified%20Framework%20of%20Structured%20Pruning&content=title&limit=12)实得 `dwGKBFXiy2`，同作者、摘要已写 decoder 层数及收窄 encoder；`cdate=2023-06-16T06:28:40.000Z`，`pdate=2023-10-07T20:07:44.676Z`，`odate=2023-12-01T19:42:23.759Z`。当前 `readers=everyone` 不证明 10 月初正文可读；note 直取、附件或索引 PDF 不可取，12 月 [ACL 终稿](https://aclanthology.org/2023.findings-emnlp.404/) 不回填。 | 原记 [arXiv v1](https://arxiv.org/html/2310.10054v1) 公告日期仍为 2023-10-17。定点核同期公开权限／可见时间与冻结 §§3–5/Table 2，或取得本窗首次公开具体差额的原件。此前工作点保留下述，不计为本窗首发、正证或 Books 改变。 |
| #496 Tabular Representation | [OpenReview 同题 note](https://openreview.net/forum?id=Ld5UCpiT07) 创建 10-03 21:13:15Z，`pdate=odate` 为 10-28 14:37:47Z。 | 没有发现早于目标窗的公开正文；当窗原榜 v1 可采。 |
| #556 NeMo Guardrails | [厂商早期技术发布](https://developer.nvidia.com/blog/?p=63745) 明定 2023-04-25，已有 canonical form、对话 flow、独立执行 rail；[论文目录](https://research.nvidia.com/publication/2023-10_nemo-guardrails-toolkit-controllable-and-safe-llm-applications-programmable) 印 10-16 未披露时区，Paper 只转同一 arXiv。 | 只检查良性 Banking 意图与非可答样本的防御结果，不采用绕过或攻击性细节。实验决策是小规模工作点、默认三阶段同时分配 prompt／调用，且把同模型一致性当有限 proxy，不足以新增系统护栏资格；旧分责不重计。 |

## 到期机构补检

NASH 隔离证据：arXiv §§3–5/Fig. 2/Tables 1–3 先均匀挑 decoder 层，对 encoder 目标结构稀疏并继续蒸馏／微调。T5-Base、Dolly Table 2 的 NASH-2 报 5.15×，GPT Eval 41.28 低于 T5-Small 的 47.03；NASH-4 为 56.85、2.67×，原 T5-Base 61.32、1.00×。验证人口、生成长度、剪后训练和普通小模型基线须分账；不能外推 decoder-only。此项依据仅保找早稿时需比的数值和设计，未作本窗证据或修改 Ch49。

- [百度原公告](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html) 页签署 Baidu Inc.，10-17 05:22 EDT 即 09:22Z。该页是当窗发布与邀请资格的原证，不是 model card；公告所附[讲稿入口](https://drive.google.com/file/d/1yIzFzX00mL2KbpzYgIEOUmgL5_lWHnLF/view)未取得可解析技术正文。缺同次模型结构、训练或复测协议，仅关闭产品发布技术准入，不宣称完整目录为空。
- Google Research 十月官方页第 1 页按降序跨过 Oct 18→16→13；第 2 页响应亦取得，但不靠现代站点每条都保留初版。DeepMind p9 显式说是精选。FAIR [博客 p14](https://ai.meta.com/blog/?page=14) 历史卡并非日期顺序、仅看到 Oct18 具名无关窗后。复核于已恢复的[同期 Research 原响应](https://web.archive.org/web/20231016175912id_/https://ai.meta.com/research/)中数得六个 `research.facebook.com/publications` 链接（含 NLLB、Llama 和大规模图像检索需求回填）及分类入口，无按日清单／日戳；该正文恢复推翻初稿未获回放，不关闭全站缺口。
- Seed 的[官方 US locale 回填接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)保存的 `total=11`、`has_more=false`；本窗前后最近 `PublishDate` 为 `1694188800000` 和 `1697731200000`，分别是 UTC 2023-09-08 16:00、10-19 16:00，即北京 09-09、10-20。只核本窗实际目录切片，不以空响应断言当年零发布。其他机构见日报 §2。

## 替换版差

版本是实取 arXiv submission history、精确父子 PDF 和当日原榜结合的结果；以下日期列是上传 UTC，仅用于区分版本，实际公开日用本窗公告，不改旧日报日期。旧 PDF 上的日期戳也不是公告时分。

| 原榜 | 父子与上传 UTC | 处置／证据边界 |
| --- | --- | --- |
| #808 | [2301.04213 v2](https://arxiv.org/pdf/2301.04213v2)，10-16 17:42:58，前 v1 | 重要：v2 Table 8 新 ZSRE，§4 已处理。 |
| #866 | [2304.14767 v3](https://arxiv.org/pdf/2304.14767v3)，10-13 19:01:20，前 v2 | 同题 Table 1/2/5、主要干预和按层统计仍在旧版；正文次序与符号说明扩写，不把摘要措辞反代已存在的证据。 |
| #893 | [2305.12599 v2](https://arxiv.org/pdf/2305.12599v2)，10-14 09:44:32，前 v1 | 重要：§4 已处理新增生成端提示比较，不重复 AMR 训练机制。 |
| #917 | [2305.16317 v3](https://arxiv.org/pdf/2305.16317v3)，10-16 01:51:04，前 v2 | 重要：v3 Table 6 容差曲线；只审良性图像分支。 |
| #927 | [2306.00980 v3](https://arxiv.org/pdf/2306.00980v3)，10-16 08:17:04，前 v2 | 重要：移动跨设备 Table 4，A100 旧表继承。 |
| #934 | [2306.04488 v2](https://arxiv.org/pdf/2306.04488v2)，10-16 13:53:14，前 v1 | 重要：captioning Fig. 5 的基线和系数选择；旧 multi-objective 不重计。 |
| #935 | [2306.05685 v3](https://arxiv.org/pdf/2306.05685v3)，10-15 06:42:51，前 v2 | Tables 2/4–9 及 reference／CoT 数学诊断已有相应表、§3/4；前言和 baseline 分组扩写不另算新的 judge 协议，未展开不安全材料。 |
| #937 | [2306.07967 v2](https://arxiv.org/pdf/2306.07967v2)，10-16 15:52:20，前 v1 | 重要：新 LLaMA attention-only 而非旧视觉时延。 |
| #983 | [2308.04813 v2](https://arxiv.org/pdf/2308.04813v2)，10-16 11:32:14，前 v1 | 重要：除界面改写外，翻译附录公开 SacreBLEU、数据来源及评分身份，不假定原实验重跑。 |
| #1045 | [2309.15701 v2](https://arxiv.org/pdf/2309.15701v2)，10-16 05:47:42，前 v1 | 重要：新 Table 8 的中文与混说，旧 ATIS 移表。 |
| #1057 | [2310.00426 v2](https://arxiv.org/pdf/2310.00426v2)，10-16 14:57:05，前 v1 | 主要文本差是参考、背景与 Fig. 16 风格／物件示例；定性几张图不构成控制、成本或质量对照。 |
| #1064 | [2310.01852 v3](https://arxiv.org/pdf/2310.01852v3)，10-14 07:49:37，前 v2 | 重要：v3 Table 2/4 的具体新条件，旧 CLIP4Clip 迁表不重计。 |
| #1097 | [2310.05793 v2](https://arxiv.org/pdf/2310.05793v2)，10-16 09:56:02，前 v1 | soft absorbing state + Gaussian noise 和 DPM-Solver++ 在 v1 已有；两版 Table 1 QQP 的 BLEU、ROUGE、BERTScore、it/s 及 Table 2 五行去噪对照相同，v2 方法阐明不是新对照。 |
| #1117 | [2310.07837 v2](https://arxiv.org/pdf/2310.07837v2)，10-13 18:19:04，前 [v1 已验](../../14/README.md) | v1 PDF 尾另拼接匿名稿，v2 精确正文的 6,580 个 8-词片段中 6,577 个已在 v1；核方法与 Figs. 1–3 及 Ch5 既有对照，去匿名附版不是删实验。 |
| #1118 | [2310.07923 v2](https://arxiv.org/pdf/2310.07923v2)，10-16 16:30:21，前 [v1 已验](../../14/README.md) | §3.2–3.3/§§4–5 核必要定理，增致谢及分页，串行步数和理论前提未变。 |
| #1122 | [2310.08152 v2](https://arxiv.org/pdf/2310.08152v2)，10-15 09:15:02，前 [v1 已验](../../14/README.md) | v2 Table 2 WritingPrompts 源为 v1 附录的 23.1/25.2/29.5 对 21.8/22.0/22.5；WikiText-2 Table 1/核心 mask 不以移表重计。 |
| #1130 | [2310.08577 v2](https://arxiv.org/pdf/2310.08577v2)，10-16 14:37:02，前 [v1 已验](../../14/README.md) | Fig. 3–5 排版、图例顺序与 affiliation，关键 ID/OOD Table 1 对照未显示改动；不重复评分。 |
| #723 | [2112.12938 v2](https://arxiv.org/pdf/2112.12938v2)，10-13 22:16:41，前 v1 | 重要：新增 §4.1 Fig. 2 的域和分母切片；只采防御性数据审计，不采可定位的原样本与生成。 |
| #903 | [2305.14045 v2](https://arxiv.org/pdf/2305.14045v2)，10-14 10:46:55，前 v1 | 重要：Figs. 3–4 的任务／实例 scale 与域内对照；旧 few-shot 主表不重复。 |
| #909 | [2305.14380 v2](https://arxiv.org/pdf/2305.14380v2)，10-15 04:10:13，前 v1 | 原 Grouped Head Attention、独立的 GHT-PS、Tables 1–6（含语言建模）与组数图仍同；改呈现不证明另行新增对照。 |
| #911 | [2305.14838 v2](https://arxiv.org/pdf/2305.14838v2)，10-14 08:47:43，前 v1 | 新写明路径只验 speech-to-text translation；不是发布 ASR 实验或给语音生成能力认证。保这条范围澄清，不重复机制。 |
| #995 | [2308.10335 v3](https://arxiv.org/pdf/2308.10335v3)，10-15 21:44:10，前 v2 | 父子 PDF 文本仅四条增改（版眉／措辞）；后 v4 上传 10-17 05:48:29Z 在本榜公告后，不投回，也不展开安全攻击。 |
| #996 | [2308.10633 v2](https://arxiv.org/pdf/2308.10633v2)，10-16 09:41:13，前 v1 | 重要：同章 Tables 2/5 的 Identity 归因及相关数值变化；非重训/换索引证明。 |
| #1052 | [2309.17288 v2](https://arxiv.org/pdf/2309.17288v2)，10-15 13:36:06，前 v1 | 增比较框架与讨论，角色起草／同伴交互、Tables 2–3 和良性问答、写作对照已有。不展开实际自动化执行，不因新增产品对比收作新授权机制。 |
| #1058 | [2310.00867 v2](https://arxiv.org/pdf/2310.00867v2)，10-14 05:12:54，前 v1 | Fig. 1 的 GPTQ 55.29 等读数只是重新放置，Figs. 2–7 与 Tables 1–3 设计沿用；原 3bit/50% 不能换成新部署证据。 |
| #1095 | [2310.05719 v2](https://arxiv.org/pdf/2310.05719v2)，10-15 18:57:31，前 v1 | PDF 文本 diff 只改三条，核心模型融合与主对照不形成新结论。 |

范围外特殊项：#61/#184/#625 的现实任务规划或执行不是本次采用对象，不将演示或场景扩大为通用资格；#543 不采用生成有害样本的配方或可复现机制；#700 只看公开治理意义，不展开训练样本复现途径。#12/#504 早稿、以及上面的日期与确版外部缺口进入 §5；独立复核抽取不同理由，不能用一个批次通过替代其余。

## Qwen 当窗发布

- [旧 main 限窗口历史](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-16T16%3A00%3A00Z&until=2023-10-17T15%3A59%3A59Z) 的页面实际含 GitHub 本地日期分组、还夹带 10-16 北京下午的结果，所以以 UTC public event 截断。实读 [GH Archive 2023-10-17 12Z](https://data.gharchive.org/2023-10-17-12.json.gz) 的 `QwenLM/Qwen`：公开 PushEvent `32623436262` 12:35:05Z、`refs/heads/main`、head `2e0612cec3fae566ccf455f448aed4a6bfd4a3dc`；其当天主支历史带[基准补丁 93963f8](https://github.com/QwenLM/Qwen/commit/93963f8d1f060030c1629c7dfcd96d95a5a7db12.patch)。[发布子稿 899bc5b](https://github.com/QwenLM/Qwen/commit/899bc5bb98b786c9dc946ecf3949d09b1444b463.patch) 首次已证 12:50:47Z public event `32623927995`，main 合入 public event `32624012414` 12:53:26Z HEAD `3885918ab1c2d5694674bba70c1199b256a9b86b`。公告称当天发布；不用更早 Hugging Face 私有或公开状态未证的上传时刻替代。
- [7B 配置](https://huggingface.co/Qwen/Qwen-7B-Chat-Int8/raw/7a7e29cd41638d6e56b81c23602e1a32a7ac248f/config.json) 与 [14B 配置](https://huggingface.co/Qwen/Qwen-14B-Chat-Int8/raw/a71f91bd22611796554e02b2dd90093ee3c410ec/config.json) 实取：`quant_method=gptq`，`bits=8`，`group_size=128`。对应存储提交时间 12:26:25Z、12:33:32Z，只用于版本；提交历史已有 10-11/12 上传，不能把公告称为能够确证文件首次可下载。
- `67b3f94` 加 `low_cpu_mem_usage=True` 及默认 `device_map="auto"`；作者与提交时间 2023-10-16 16:13:10+08:00（早于窗），当前此小项不是新增机制，未把 GitHub 限窗错误分组当公开证明。

## 独立落稿复核

主对话不是本日作者。复算原榜指纹及三段 `dt` 数为 630/72/436，并按实际内容核首批后重新检查受归属影响的材料。核原榜停止范围、输入窗和后续证据分批；未遍历所有原始学科全文，也未运行研究制品。较早提交不当公开；后续回填题录和精选页面不当原当日发布全集。NASH 的日期判定不取 `pdate` 单字段，已从正文移至外部保留，保留原日期、版本与实验依据。Meta／Seed 的实际恢复范围已经同步。

| 按 §3/§4 的证据组 | 非作者复核点和采用边界 |
| --- | --- |
| 9 项系统：PIM-GPT、G10、Setwise、mixed sparsity、Qwen、Chameleon、TRANSOM、ReMax、AdaLomo | PIM 与 G10 的模拟证据不当芯片或部署实测；Setwise 的 Flan-T5-large 和 XL、DL19/20 反侧都保留，不能把少调用当任意批形状更快。mixed sparsity 的 PPL 与理论 8× 分开。Qwen 实读 GH 12Z 公开子支 `32623927995`、main `32624012414` 和固定配置，两份 `gptq/8/128`，旧 BF16／Int4 值也改；公告内混合 encode/generate 不能称纯 decode。Chameleon Fig. 9 的两个倍率范围是不同配置对 CPU 全部搜索基线，不是 GPU→FPGA 模块迁移单独倍率，亦非整请求。TRANSOM §VI-B 的实际配对写 A800，不混该节提要的 A100；Fig. 8 为 checkpoint 微测，118→85 天保整系统。ReMax v1 Fig. 6／Table 1 的训练代数和 OPT 反侧保持；AdaLomo Table 6 核配对环境、8 GPU/microbatch 4 及内存与吞吐反向。各项在 Ch31/35/39/49/54/76 已有职责或只保有限工作点，不需写书。 |
| 8 项语言与评价：OOD、KGQuiz、OMoE、MONITOR、Verbosity、Tabular、Position Bias、Curriculum | OOD Table 4 的正解替换不当位置；KGQuiz Table 2 的 T1→T3 名次变化不当统一能力；OMoE 的 8.98e-5→3.11e-4 是参数方差读数，不当严格正交，也不与专家负载混；MONITOR 表的分数排序与平均正确率确能反向，但正锚筛选改变人口。Verbosity 的位置交换不证明长度因果；Tabular 两种格式各有胜负，不能迁移平均排名；汇总任务首尾切片不单独证明注意力因果；Curriculum Table 2 的 LAMBADA 反侧不支持更改单一默认。Ch5/21/29/31/66/76 的已有边界不变。 |
| 9 项语音、多模态与生成：SALM、Merging Experts、PERQA、Informative Query Rewriting、VLIS、ASR lattice、LLM-aware ICL、Reversal Curse、ConsistNet | SALM 同行热词的 precision-recall 方向相反；ASR Table 3 加权 WER 直接报绝对率，不改用作者百分比。MEO 的 28.6G 与旧 72.0G 是所列 FLOP 估计，task- 和 seq-level 个别项反退。PERQA Table 6 的 F1 与召回不能代 precision 或原文支持；改写换 GTR 后 MRR 排名反转。VLIS Table 2/6 对比跨任务代理而非一律胜；LLM-aware Table 2 核同 CodeGen/MBPP，训练有用度标签不是线上真答案；反向补问与是非读出分别核，未采用编辑配方。ConsistNet Table 1 的 0° 优势与 30° 反侧只适用于受控物体。保相邻 Ch5/21/23/24/74/76 的回退与证据接口。 |
| 12 项修订 | SnapFusion 新表补两部设备而非新增旧 A100；Rewarded Soups 只取新增同指标的输出集成与插值比较；GLoRA 新的是 LLaMA 适配比较，不引用视觉路径作为 LLM 墙钟；Localization 新 ZSRE 人口不是知识位置证明；AMR-LDA Fig. 3/Table 5 追加提示侧和反侧，不重收训练增强；Parallel Diffusion Table 6 限 A100/200 步与容差；HyPoradise 新增 CER/MER 不能相加；LanguageBind 的 3M 与 12.8M 不价比；CLEVA 补计分实现不当重跑；Counterfactual 只取防御性审计分母，不采复现路径；CoT Collection 的宽度与数量共变；RaLLe 同张 Table 2 有普通 EM 与 KILT-EM，文中 45.5 属后者而非前者 45.6，Identity 不评生成器。没有足够差额改动对应章节。 |

具名日期、可能纠错或反例的排除沿前两表复查：MiniGPT 本窗前固定 PDF 与新稿没有实质新增；#8/#67/#229/#316/#385/#606/#614/#620 早公开并保缺可对照确版的条件；STORM 的仓事件只确证代码，iRank、RankC、NASH 的会议字段不确证旧稿。Replacement 非入选回读 #866/#935/#1057/#1097/#1117/#1118/#1122/#1130/#909/#911/#995/#1052/#1058/#1095 的具体版差理由；不把 Corrigendum 式的错报、改写和主结果更新混为一类。代表性其余排除取 #35/#147（综述）、#107/#111/#220/#243（垂直应用或狭窄题集）、百度公告（产品发布但无合格技术测量）、#93/#615/#625/#700（范围/安全边界，只做范围或治理层核对）。这些抽样不证明无遗漏。§2 和 §5 的隔离项不作正证或 Books 输入。
