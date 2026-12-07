# 2025-03-13 Daily：来源和作者交接

窗口：北京时间 2025-03-12。本文只记录作者实查，非独立回执。

## 日期入口

实取 [CS 原榜](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new)（显示 Wednesday, 12 March 2025；3,078,802 bytes；SHA-256 `d45f48770ddc1666eed13a93b615275965542aaa2f7d695e85356c8289cf7d97`），New #1–570、Cross #571–622、Replacement #623–1022。另实取 [cs.LG 原榜](https://web.archive.org/web/20250312195854id_/https://arxiv.org/list/cs.LG/new)（1,028,469 bytes；108/77/158），只核身份/跨榜不重复计；进入证据用带版本 HTML，不以提交时间代公告。初次主题定位用题名加学科，检索 speculative/draft、KV/serving、sequence/parallel/packing、MoE、embedding/retrieval、agent、world model、multimodal/diffusion、量化/kernel；不测宽榜全量完成率。

## 首批独立准入切片

| 当日身份 | 拟保留选择及停点 |
| --- | --- |
| New #47 [HBP v1](https://arxiv.org/html/2503.07680v1) | 7。单一 pack 长度容易多付 SP；需比高低 SP 的可行性与 GC 的重算。核 §3 Tables 3–4、§4 Table 5 的 32K/236B 配置、8B LongBench 反退。 |
| New #94 [Domain Draft Models v1](https://arxiv.org/html/2503.07807v1) | 6。需要在新 target 域比较离线/在线和取得 logits 的资格，不从通用 draft 的高接受率继承。核函数调用与中文 Tables 2–3 的分母、学习率和域差异。 |
| New #45 [PLADIS v1](https://arxiv.org/html/2503.07677v1) | 6。不再多跑一次 denoiser 但同层要算 entmax，选择是加条件引导而非稀疏加速。核 Eq.15、self-attention 反例、SDXL/COCO Table 2 与时间。 |
| New #429 [TokenSim v1](https://arxiv.org/html/2503.08415v1) | 6。为可配置调度/容量的仿真先锚在真正 engine 观测，再把未测硬件反事实隔离。核 §III-C/III-D 的实机角色与 §IV–V 的模拟角色。 |
| New #134 [Gemini Embedding 精确 v1](https://arxiv.org/html/2503.07891v1) | 6。采用训练正文新增配方和反侧，不重记 03-07 模型 API。独立核 §3.2–3.3、Tables 6/8，确认 v1 只指定多个训练宽度而没有逐宽度性能表。[03-11 官方卡](https://deepmind.google/research/publications/157741/)只摘要链接 arXiv；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.07891) 提交 03-10 22:16:45Z、登记 03-12 02:21:22Z、findable，同日原榜直证优先。 |
| New #25 [TS-RAG v1](https://arxiv.org/html/2503.07649v1) | 代表范围/贡献排除：读完整题摘及 Tables 2–3；有检索时序历史及 MoE 融合贡献，但受测是数值预测及窗口，不提供迁移到本项目文本证据、查证或基础设施选择的直接支持。 |
| New #30 [GraphT5 v1](https://arxiv.org/html/2503.07655v1) | 代表排除：读完整题摘；SMILES/分子图对齐的实验是分子 caption/命名，未建立可跨任务的通用表示或训练/推理取舍。保领域研究价值，按 ROADMAP 暂缓 AI for Science。 |

## 具名待推进

- Seedream 2.0：03-10 目录内嵌 `PublishDate=1741536000000`（北京 03-10 日标），03-11 项目页独立披露，03-12 博文和 [v1 #64](https://arxiv.org/html/2503.07703v1)并证；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.07703) 同日登记 02:16:52Z、不是提交时刻。拟 6 分，只取 §4.3.2 条件启用文字渲染 RM 及 §4.3.3 轮间用更新生成器失败样本修订 RM；旧项目页已提 RLHF 布局、奖励模型和曲线，未发现精确选择条件，不能把整个后训练当新。独立请核三奖励角色、条件的人口层、DiT/encoder 更新、Fig. 12 不能单独验 gate；不重记 Glyph-Aligned ByT5 / Scaled RoPE。
- [具名 Replacement 逐项停点](REVISIONS.md)，版本号和接受标签不等贡献。

## 第二批独立证据切片

| 身份 | 独立定位与反侧 |
| --- | --- |
| New #64 [Seedream 精确 v1](https://arxiv.org/html/2503.07703v1) | §4.3.2–4.3.3 条件启用文字奖励和失败分布刷新；与 03-11 项目页分开，未单证相对 always-on 的收益。 |
| New #103 [Magnet v1](https://arxiv.org/html/2503.07826v1) | §3.3–3.6/Table 4：核路径操作与正负提示；明确反侧末两列 Relevant / Irrelevant，不借一列作另一列；见 BFCL 后端重合附录。 |
| New #358 [OminiControl2 v1](https://arxiv.org/html/2503.08280v1) | §3.3/Fig. 5 的箭头方向、训练前提，Table 1 时间/FID 差与 Fig. 7 的另一个设定。 |
| New #375 [Mind the Memory Gap v1](https://arxiv.org/html/2503.08311v1) | §V kernel trace、§VI Table IV batch96/副本 1→2 的 ITL 反侧与 Llama-2 容量约束。 |
| Replacement #786 [CCE v2](https://arxiv.org/html/2411.09009v2) | §5.3/Table 1/Fig. 5 vs v1，预训练反例、两个修正、显存及时间分账；不重复评分。 |

## 第三批独立证据切片

| 身份 | 独立定位与反侧 |
| --- | --- |
| Google 03-12 [Gemma 3 早期 PDF](https://web.archive.org/web/20250315211541id_/https://storage.googleapis.com/deepmind-media/gemma/Gemma3Report.pdf) | 官方发布页存档的 07:30Z 和报告链接；03-15 原 PDF SHA-256 `9e889e22b139ffb3449bf95058fde625ab08b50988779acd29201503cf39afd9`，无后来的 arXiv 水印。核 §2/2.3、Table 3，分开权重、KV 精度和 context；§5.2 Figs. 3–5 有纯文本对照，非 27B 多模态和生产 SLO。 |
| New #563 [CoT in the Wild v1](https://arxiv.org/html/2503.08679v1) | §2/Fig. 2 问对翻转、歧义和 thought 预算，§3/附录判分代理反侧；书稿只谈阅读解释不能等同因果认证。 |
| New #132 [RoboGuard v1](https://arxiv.org/html/2503.07885v1) | §IV–VI、Table I 防护范围，核规则、合成、感知错误和 continuous 动力学的责任界，仅防御，不审攻击材料。 |
| New #270 [Toward Stable World Models v1](https://arxiv.org/html/2503.08122v1) | §3–5、Table 1，实看 DMLab Base 无训练分支的 LPIPS 反退、MEt3R 改善和 refinement 成本；Ch25 已覆盖回环，不加书。 |
| New #107 [RefactorBench v1](https://arxiv.org/html/2503.07832v1) | §3–6、Table 2/Fig. 5，核 43.9% 是相对均值，表/正文基线和模型标记冲突，保受控 repo 而不复算。 |

## 第四批及有界主题停止

下表原排除留作追溯；**#586/#595/#454/#141 已被下方独立改判替代，#32/#364 经窄复查和独立回执改判**。

| 当日身份 | 证据／处置 |
| --- | --- |
| New #449 [FastCache v1](https://arxiv.org/html/2503.08461v1) | §3.2–3.3/Figs. 9–10/Table 1，保动静批对照，拆开最高吞吐、TTFT 与 full-KV 输出重合代理。 |
| New #486 [D³ v1](https://arxiv.org/html/2503.08524v1) | §3.2–3.4/Table 7，对比实际墙钟与操作量、V100/A100 与 batch 合同，Ch45 已有未来读状态完整。 |
| Google 03-12 [Gemini Robotics 早期 PDF](https://web.archive.org/web/20250312210129id_/https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf) | 作者已实读；独立核原件 §3.1/Fig. 14 三时钟、§2.3/Table 6 的两个输出接口和试验数、§5 低层控制边界。只用旧档日期组合，不借后续 arXiv 正文。 |
| New #454 [MoEShard v1](https://arxiv.org/html/2503.08467v1) | 代表不保：四 A100 单节点、encoder 模型；对照路由 capacity factor 开始丢 token，6.45× 峰值不能视为同工作量；tensor sharding 没有提供可移植到 decoder 动态路由的新部署选择。 |
| New #32 [SplitQuantV2 v1](https://arxiv.org/html/2503.07657v1) | 代表不保：k-means 把层拆为三路可量化设置，所测为 Llama 3.2 1B/ARC 和单 M4 CPU 预处理；不提供实际端侧多路执行器代价及额外内存的比较，不转成部署选择。 |
| New #141 [MemReasoner v1](https://arxiv.org/html/2503.07903v1) | 代表不保：有多跳读写与少量 supporting-fact 监督，但证据只在两套合成环境的事实支持，不用它证明开放记忆系统的检索或 provenance。 |
| Cross #586 [Autoregressive Chain of Thought v1](https://arxiv.org/abs/2503.07932v1) | 理论范围排除：time-invariant base-class 条件的可学性是实质贡献，但不能据它选择通用 LLM 的推理监督、训练预算或 serving 方案。精确题摘确认边界。 |
| Cross #595 [Computational bottlenecks for denoising diffusions v1](https://arxiv.org/abs/2503.08028v1) | 理论范围排除：构造 tractable sampling 但 diffusion drift 在统计猜想下难求，是机制反例，不直接改变受测 DiT 训练、步数或采样系统选择。已读精确题摘，不泛化为扩散都难。 |
| New #93 [Reward Model Group Fairness v1](https://arxiv.org/html/2503.07806v1) | §4.1–4.3 的分组按文章学科，不是得到独立真实用户身份；单学科、互斥 prompt 假设和近零均值的归一边界不能将总体 ANOVA 差异当真实用户公平性，也不足选部署阈值。 |
| New #364 [D3PO v1](https://arxiv.org/html/2503.08295v1) | §3、§4 有 CTMC absorbing mask 下的有效目标；实测止于特制二值奇偶序列，不把奇数比例和样例结构合法推广到文字/图像偏好或把 objective 当普适保持。 |

原榜 New、Cross 和 Replacement 分开使用；覆盖按模型/训练、推理/并行、生成与世界模型、Agent/检索及保真/安全五路。直接改变主线解释的理论边界、可改变有条件选择的局部反例，与实际部署取舍均可计入；不要求无条件外推。非本项目应用、专域生物、一般系统与无可定位机制的数学不扩张。无需触发额外会议审稿页、基准规范或框架 release 本体：本窗没有已确认影响当前判断的对应新版本事件；表中框架只指材料实际用来测的版本，不运行 Weekly。排除行只作可复核的样例与具名停点，不做全部 1,022 项的结案证明。

## 受影响排除与独立改判

原排除将「无生产实测」或「仅理论／局部任务」当成范围外，违反研究合同 §3；原设置只限外推，必须另外判断是否存在有条件的系统选择或解释增量。按[独立回执](INDEPENDENT.md#分层抽检后的四项准入纠正)改判，不重新拉日期或复做四项证据：

| 原榜位 | 改判依据和处置 |
| --- | --- |
| Cross #586 | 样本数、每样本标签量、训练可解性并非一项；7 分深入，Ch4 实际 POST 通过。 |
| Cross #595 | 已知低维生成规则时直接采样易，不等原坐标去噪 drift 易估；7 分深入，Ch24 实际 POST 通过。 |
| New #454 | encoder 单节点也给出专家热点与输入复制／输出归约的有条件选择；6 分，仅报告。 |
| New #141 | 合成任务不妨碍发现多跳证据索引监督在部分干扰设置改变有效读取；6 分，仅报告。 |

**同理由扩查停点：**只回看本窗具名排除中的 #32/#364/#93，并核 #25/#30 是否同属旧理由；不重新扫原榜、不重读四条已独立改判原件。[回执](INDEPENDENT.md#同理由扩查的两项标准证据与三项排除)确认 #32 为 6 分、仅报告：三支路来自 [SplitQuant v1](https://arxiv.org/abs/2501.12428v1)，只计取消 activation split、无校准数据的 LLM 路径及受测 INT4/INT2 边界。#364 的转移率偏好代理、absorbing mask 限定和结构合法率反侧确认 6 分、仅报告。#93 在范围内但不入池：学科与 prompt/文本内容同时变化，组均值无法识别群体效果；分母接近零或为负时跨模型比较也不可靠。#25/#30 因专项任务无本项目可采用差额或暂缓范围维持排除，不因缺部署。不把窄复查扩大为原榜逐项销账。

**终验定点纠正 New #15。** [CS 原榜第 15 项](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new#item15)的 arXiv id、题目与 [MoE-X v1](https://arxiv.org/html/2503.07639v1)一致；03-05 是提交而非本次公开。原筛漏取的是权重列统计到 token 级稀疏路由的具体机制，不是棋局任务大小决定取舍。独立准入通过；作者按 §4.3.2、§5.1–5.3 的必要切片完成 6 分标准审阅，Table 3 的两组分开，Table 2 的 PPL 反退保留。Ch21 已有专家参数参与打分及分数不等贡献，Ch5 已有检测与独立干预的边界；仅报告，待独立读回实稿。只补该具名漏项，不重扫全榜。

## 机构来源与窗口

- Google Research [03 月完整博客索引](https://research.google/blog/2025/03/)的相邻档为 03-06 与 03-18；[DeepMind 发布目录](https://deepmind.google/research/publications/page/3/)的 03-11 Gemini Embedding 卡不是正文首发。目录以外按具名官方发布核。Gemma 3 [03-16 发布页存档](https://web.archive.org/web/20250316083055id_/https://blog.google/technology/developers/gemma-3/)（解压后 360,171 bytes）明确含短链 `goo.gle/Gemma3Report` 与 03-12 07:30Z；03-15 PDF 为 3,612,859 bytes，实际读取 25 页中必要 §2/2.3/5.2，不用 03-27 上传替换后的同 URL 当前件。
- Gemini Robotics：[Google 官发 feed](https://blog.google/feed/gemini-robotics/)内含 03-12 15:05Z（北京 23:05）。[03-14 的 DeepMind 官方旧发布页](https://web.archive.org/web/20250314015202id_/https://deepmind.google/discover/blog/gemini-robotics-brings-ai-into-the-physical-world/)直挂 GCS；[Wayback 原响应](https://web.archive.org/web/20250312210129id_/https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf)定位 generation 与 `Last-Modified=Wed, 12 Mar 2025 14:27:05 GMT`（北京 22:27:05），其 9,958,503-byte 留存前缀与完整件逐字节一致；抓取时钟北京 03-13 05:01 不作首公开。独立复核的完整件按[原 GCS generation](https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf?generation=1741789625937910)核取，不把存档前缀说成完整件。完整 101,344,895 bytes、64 页，MD5 `b6cdbef175e0e61c9778398e3c09ffab` 与 GCS ETag 相同，SHA-256 `0a326fa9a810fa5c187ec0391a7608fd33c81e9fb29f645cfebc667123d4bbbe`。正文只取 §2.3、§3.1、§5，当前所链 [arXiv v1](https://arxiv.org/abs/2503.20020v1)提交 03-25Z，不回填。
- ShieldGemma 2 [同日官方开发文](https://developers.googleblog.com/en/safer-and-multimodal-responsible-ai-with-gemma/)确认把既有分类接口扩到图像；当日只有类别、接口与内部比较，后续独立评估和所见 03-24 模型卡不回填。维持已有规则与独立阈值验收，不入池；确属本窗的新对照或行为约束才重开。本项[独立排除](INDEPENDENT.md#具名修订和一处机构排除)不代 Google 来源整日验收。
- OpenAI 与 Anthropic 的[独立附加边界](INDEPENDENT.md#两个日源的附加边界复核)分别为官方 News RSS 的 1,434 项和带时区的 Research/News/Engineering 夹档；限本窗和实际可读入口，不据此承诺官网外、未归档或已删页面无遗漏。
- Meta 03-13 [Subobject](https://ai.meta.com/research/publications/subobject-level-image-tokenization/)是另一日期标题；在当日 CS 原榜未见同题，不从只有日期的后侧卡推前一日正文。另据[独立补核](INDEPENDENT.md#终验前补核的本窗来源和具名漏项)，03-11/03-14 Blog 夹档后侧命中 [Smartly 官文](https://ai.meta.com/blog/smartly-improving-customer-service-llama/)，明标 03-12、时区不详。现有 Llama 3、私有 Kubernetes、few-shot 工单/回复应用，没有独立的条件匹配质量或服务成本对照，不入候选。限所读 publication 与 Blog 切片。
- Seed Research 旧档 160,890 bytes；精确 03-12 主题按正文 v1＋官博并证，未用今版目录替旧日期。独立按北京时间重算论文页 19/15 项与博客页 17 项，仅命中已候选的 Seedream 技术报告博文；目录 03-10、项目页 03-11 保持分账。
- Google Research 出版目录前后两个官方历史首屏各 15 卡；独立核后档的三个相关条目已存在较早正文，不重计。不从首屏推未载入分页或全站无遗漏。
- Z.ai 可读历史页为较晚首页/前列，官方发布说明未补 03-12 精确应用研究。Baidu 技术博客 06-30 档只有开源后量，发布者 03-16 具名材料明确排开窗口。MiniMax 旧档请求没有返回能夹住 03-12 的 News/Research 列表；可见官方 01 系列和 M1 已读各自日期。上述限制不能支持零遗漏；仅有缺口对应原始入口或具名正文真实可得后重开。混元用户停查，不访问、不重试。
