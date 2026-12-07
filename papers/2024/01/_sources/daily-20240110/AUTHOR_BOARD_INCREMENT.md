# 2024-01-10 Daily 原榜主题补查

只处理北京时间 2024-01-09（UTC 01-08 16:00 至 01-09 16:00，右开）。在 [01-09 05:07:45Z CS 原榜](https://web.archive.org/web/20240109050745id_/https://arxiv.org/list/cs/new) 以榜号锁定具名题项；档案 SHA-256 `12e6aa5e064ebcecf02793a25f8aefd570457446b714c419d723ac3535b90591`。共 18 个具名节点（16 个用户给定榜号、两个标题命中的 Architectural）。本补检不是重扫全部 867 个家族；本文不代独立证据、共享书稿或 §6。确版原件下载临时位：`/private/tmp/asd-author0110/board-increment/`。

## 第一组：独立准入后的作者证据

复用 [首组独立准入](INDEPENDENT_TOPIC_ADMISSION.md)。六项归本窗的正式证据在日报 §4；[独立证据回执](INDEPENDENT_TOPIC_EVIDENCE.md)确认六项与 Books 处置，并确认 N178 早发去重。

| 榜号与确版 | 早发边界及关键原段 |
| --- | --- |
| N34 [SPADE v1](https://arxiv.org/html/2401.03038v1) | [2023-11-08 作者/合作方发布](https://www.langchain.com/blog/spade-automatically-digging-up-evals-based-on-prompt-refinements)已经有 prompt 修订、分类与候选断言生成。2023-12-31 Git 树已含优化器/样本标签，但 commit 对象时间不能证明当时 public；[01-09 03:34:17Z 公开仓实回放](https://web.archive.org/web/20240109033417id_/https://github.com/shreyashankar/spade-experiments)与 [arXiv DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.03038)（03:34:47Z）都在本窗。只收可核的 §3 子集筛选、§4 九管道离线检验，不重收 11 月原型；勿把输出通过等于事实正确。 |
| N178 [GSC v1](https://arxiv.org/abs/2401.03360v1) | arXiv v1 提交历史为 2023-10-13 17:52:57Z，ID 与 01-09 原榜/DOI 是较晚公告证据。 [CoRL 正文](https://proceedings.mlr.press/v229/mishra23a.html)所在[卷明确 2023-12-02 出版](https://proceedings.mlr.press/v229/)；[旧 PDF](https://proceedings.mlr.press/v229/mishra23a/mishra23a.pdf)对 [arXiv v1 PDF](https://arxiv.org/pdf/2401.03360v1) 实读 §5、表 1/2、扰动/局限、补充节。联合采样、相邻技能共享中间状态、CEM/STAP/DAF、一任务 100 次及表 2 有/无约束对照均已有。v1 将候选过滤与数据细节从附录移入正文，未找到受指派命题的新结果；并行采样不等实机同时执行或通用任务规划。先不入本窗，等独立确认日期去重；不另开 2023 日报。 |
| N238 [中文字符级 v1](https://arxiv.org/html/2401.03512v1) | [历史](https://arxiv.org/abs/2401.03512)区分 01-07 15:00:36Z 的 v1 提交、01-09 03:52:12Z 的 v2 提交；本窗原榜是 v1，[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.03512) 03:45:37Z 早于 v2 提交，不以 [后来的 ACL demo](https://aclanthology.org/2024.acl-demos.30/)替代。§4 的词表/LM head 裁切及同 Qwen-Chat-7B 诗歌微调比较，表 2 的 0.96/0.84 属有限格式合规。 |
| N282 [MAPF v1](https://arxiv.org/html/2401.03630v1) | [历史](https://arxiv.org/abs/2401.03630) v1 01-08 02:22:04Z 提交、v2 是 02-09 后续；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.03630) 03:48:18Z 与本窗原榜吻合。只查小网格；第 1 表 one-shot/step-by-step 加 checker，第 2 表的 GO/SSO 与版本变化，第 3 表表示对照，分开局部合法与整局成功。 |
| N290 [MADRAL 复现 v1](https://arxiv.org/html/2401.03648v1) | [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.03648) 03:48:43Z 与 New 位同窗，录用备注与后续 v2 不当首稿日期。原私有 Google Shopping 与未公开代码是不同重现条件；§§4–8、表 1–4 提供 MA-Amazon 商品侧属性、CLS vs OTHER、显式方面与融合隔离；不从重建推翻原私有台架。 |
| N410 [StepGame 勘误 v1](https://arxiv.org/html/2401.03991v1) | [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.03991) 03:56:34Z；AAAI camera-ready 备注本身不是早稿证据，[会议版本](https://ojs.aaai.org/index.php/AAAI/article/view/29811)不替确版。表 1/2 数模板与受影响样本，Methods/表 3–4 划分受控模板解析、GPT 关系提取、ASP 推理与端到端 GPT。若前作 SOTA 与修正集不同，不把分数用作同协议提升。 |
| N428 [BitFit/adapters/full FT v1](https://arxiv.org/html/2401.04051v1#S6) | [确版历史](https://arxiv.org/abs/2401.04051v1)、[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.04051) 03:57:55Z。原 BitFit 和 Adapter 已有；本窗命题只是 §5.3–6 的同一台 T4 上 BERT-Base 固定 data/epoch 与固定 10 分钟两种对照，仍有任务/实现混杂。 |

## 另组：正式证据已独立通过

| 榜号与确版 | 关键原段、对照及归窗界限 |
| --- | --- |
| N21 [ReFusion v1](https://arxiv.org/html/2401.02993v1) | §3–5、表 2：用近邻表示和面向下游的融合/跳过位置搜索，RoBERTa-large 的 QNLI 65.0、只 rerank 68.8、ReFusion 73.0；这些是作者同任务指标，不是部署净速。保 offline 检索库、任务搜索和在线查向量三份成本。原榜 v1 后有 [ICLR 正文](https://proceedings.iclr.cc/paper_files/paper/2024/file/67b0579a7298d9cf39c59404d867bdd7-Paper-Conference.pdf)；现未从会议版追溯到早发可用正文，若同一机制早于原榜公开，定点改归属，不偷换成后续 v2。 |
| N188 [SleIcl/Grimoire v1](https://arxiv.org/html/2401.03385v1#S4.T1) | §3 由强模型把任务样例蒸馏成文本准则，再由后端选择；表 1 的 75.15 为 HSS-PG 单准则 `r=1.0`，实际分类器 73.82 对 zero-shot 70.43。表 2 的 `Max(single grimoire)` 是事后挑最佳，不是线上指标。抽样、生成、选优和验证预算另计。01-09 榜 v1；v2 提交 01-10，不用。 |
| N423 [Multiscale AV Bottleneck v1 PDF](https://arxiv.org/pdf/2401.04023v1) | §3–4、表 2–4：多尺度音频层压缩表示，瓶颈 tokens 依次交换视频/音频信息，监督对比损失另分账；表 3 Video Only 与最终方案在 VGGSound Top-1 为 56.1/66.2，而 Kinetics-Sounds 91.6/92.3。MAT/AST 的 16.8/20.6 GB 配不同 batch 64/8（V100），不作同 batch 容量或墙钟结论。[DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.04023) 登记 03:57:17Z；WACV 原榜接收备注不是早发日期。作者另有编号 2401.04154 的不同材料，不在本榜，不纳入本次。 |
| C486 [Multichannel AV-wav2vec2 v1](https://arxiv.org/html/2401.03468v1#Sx4.T3) | 只提本窗 arXiv v1 事件：主类 eess.AS，01-07 12:27:18Z 提交、星期一 20:00 EST 名义公告下界、[DOI 03:44:37Z](https://api.datacite.org/dois/10.48550/arXiv.2401.03468) 在 CS Cross 实捕前；不声称 eess.AS 整体覆盖。表 3 同 far-audio/far-video，C4 的 CER 73.12→70.65（跨通道损失与同通道目标并用），不是另加 900 小时数据配置；表 4 匿名说话分段的 DER 单独结算，不作身份识别或安全保证。AAAI 会后版不替 v1。 |

## 另组：具名排除和日期待证

| 榜号与确版 | 初筛处置 |
| --- | --- |
| N22 [Blended v1](https://arxiv.org/html/2401.02994v1) | 建议不纳入机制主线：§3 的随机混合并非条件路由或能力合并；§5 表 1 的 Chai 30 天用户参与/留存是单平台结果，FLOP 比不是同硬件实测、模型能力或全部常驻成本。保留若有相同质量任务、实测运行成本或路由机制的反证。 |
| N170 [Tiramisu v1](https://arxiv.org/html/2401.03349v1) | 技术值得定点重开：§§3–6 的 tractable probabilistic circuit 为既有扩散模型提供条件约束，而不是扩散后验可精确求解，表 1 对 CoPaint 为 18/21 个作者数据集/掩码配置的 LPIPS 优势。v1 提交记为 2023-11-28，另有 [ICLR/OpenReview](https://openreview.net/forum?id=NSIVHTbZBR) 早稿信号，当前只读到后续[会议正文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/03df5246cc78af497940338dd3eacbaa-Abstract-Conference.html)，原论坛验证页无可审早发时点。提交日不直接排除，待有带公开日期的原稿/历史发布回执再决定是否归本窗。 |
| N190 [Robotic object disambiguation v1](https://arxiv.org/html/2401.03388v1) | 建议不纳入：§§III、V–VI 的问题数与成功在已知物体/描述的桌面任务，用最优特征分裂和枚举作参照；语义提问有例子，但没有把感知错误、答复噪声及未知对象作为同一工作负载，不能从题设推可用于任意实际场景的开放主动感知。 |
| N225 [Freetalker v1](https://arxiv.org/html/2401.03476v1) | 建议题域排除：§2–3 以语音/文本条件连接两类手势，表 1 自然度依比较对象（真值或另一生成器）变，任务各用不同参照。未见新通用条件协议、时序状态或可迁移的整链对照；不把手势自然度当环境建模或具身控制。 |
| N252 [NovelGym v1](https://arxiv.org/html/2401.03546v1) | §5 图 4/§7 表 2 的扰动前后成功、恢复速度与成本有用，但 [公开项目的 2023-10-10 PR](https://github.com/tufts-ai-robotics-group/NovelGym/pull/1)和[当时 README](https://github.com/tufts-ai-robotics-group/NovelGym/blob/36f78f5e25475a43a8a83627939a5744d0a42c0c/README.md)已经含 novelty 注入/观测/训练选择；旧 repo CDX 无捕获不是未公开。只保留论文评估协议是否最早在本窗可得这一精确问题，不收整个环境；需旧稿或当期官方评测记录定点比较。 |
| N378 [Architectural / Greenhouses v1](https://arxiv.org/pdf/2401.03888v1) | 题目命中的建筑/设施义项。PDF 的系统需求与 Dymola/Modelica 调度台架（表 2/3）针对商业温室能源和热/电设备，不是模型硬件、训练/推理系统或研究范围内的新接口；排除。 |
| R584 [Architectural / Thales v1](https://arxiv.org/html/2212.02649v1) → [v2](https://arxiv.org/html/2212.02649v2) | 这是 Replace，不是 New/Cross。原主要机制是区分 DNN 故障条件下准确率与 FIT/SDC，属偶发软错可靠性而非网络漏洞。两版所取 160 个正文段、31 个图题、34 个表行文本一致；[作者早版](https://www.cs.rochester.edu/u/ygan10/hpca23.pdf)及 2022 v1 已披露原机制，无当窗可核的主要方法/结果差额。不收硬件故障操作步骤。 |

## 原榜停止点补核

复用同一份 867 条原榜。对 New/Cross 在 12 个约定 CS 分类的既有标题视图再从三个主题入口核近义词与别名：（1）serving、decode、KV、FPGA/kernel/runtime/延迟，（2）模型、微调、上下文、稀疏/压缩，（3）RAG/检索、Agent 和多模态；剔除已落账的榜号后各 12/21/12 个标题线索，组间有重合，不能相加为唯一数。定点读相关歧义项摘要与必要方法，不对医疗、生命科学、工业预测、通用程序分析/数学、传统物理控制或攻击类逐项展开。Replace 另复对相关系统/模型词族的标题，在确切版本定位受影响表/方法。下面保留首轮线索，最终接纳与归窗见本节末；其中六项已进入 §3，R819 排除。

| 具名线索 | 待独立校准或限定排除 |
| --- | --- |
| N207 [Entity Resolution v1](https://arxiv.org/html/2401.03426v1) | 建议核 §III–IV：按预期分区熵下降挑极少配对问题，答案作为概率更新而非确定合并。预算、候选划分先验和回答准确度是不同入口；熵降不等识别个人、合并正确或取得数据访问授权。确版 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.03426) 03:43:40Z。 |
| N398 [SpeechAgents v1](https://arxiv.org/html/2401.03945v1) | 建议核 §§4–5 的语音消息状态和混合训练消融，不采合成语音身份。表 1 多角色模拟的 SpeechAgents C/Q 为 4.1/3.8，Speech-ChatGPT 4.5/4.3，SpeechGPT 基线 1.0/1.0；一般语音能力另计，任务合成数据和评价协议不能证明真人沟通或通用多 Agent 进步。 |
| N424 [IDoFew v1](https://arxiv.org/html/2401.04025v1) | 建议核 §§3–4、Tables 2–4 的双轮伪标是否改变少样本训练决定：第一轮全量未标数据，第二轮部分数据重聚类，最终人工标签预算 64，别把 5% 第二轮切片当“只看 5% 总数据”。只有同任务预算与基座下的较强定点对照可取。 |
| C460 [StreamVC v1](https://arxiv.org/html/2401.03078v1#S2.SS4) | [Google Research 原页](https://research.google/pubs/streamvc-real-time-low-latency-voice-conversion/)给作者/2024 年，[arXiv v1](https://arxiv.org/abs/2401.03078v1)提交 Fri 01-05 22:37:26Z（美东当日截止后），[DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.03078) 01-09 03:35:42Z，与原榜 Cross 一致。仅提普通端侧语音处理的延迟分解：§2.4 在 Pixel 7 区分 60ms 架构等待与 10.8ms/chunk 平均计算，不当网络通话或服务延迟。不采任意人物嗓音复刻方法、样例或隐私保证。 |
| R704 [USM-SCD v2](https://arxiv.org/html/2309.08023v2#S4.T3) → [v3](https://arxiv.org/html/2309.08023v3#S4.T3) | 重要纠错核两版表 4：CallHome 的 SCD-loss WER 57.3→33.0、USM SCD 44.2→18.6；pooled 34.3→33.5、21.6→20.7，AMI/Fisher/ICSI 对应值和其余量尺不动。暂不猜编辑勘误或同配置重跑，不与 C490/C486 的词/音频说话分段协议混账。 |
| R756 [Concept-level Spurious Correlations v1](https://arxiv.org/html/2311.08648v1) → [v2](https://arxiv.org/html/2311.08648v2) | v2 的主要微调、ICL、缓解表已有 v1 对照，不能当新实验；v2 附录 B Tables 6–7 增 Llama 2 微调和缓解结果，§2 明写按有/无概念的条件测量。建议只核新增模型和条件，不重收旧结论。 |
| R819 [BEAST v1](https://arxiv.org/html/2312.17156v1#S4.T2) → [v2](https://arxiv.org/html/2312.17156v2#S4.T2) | 已独立核排除。两版 BeatNet 与 Novel 1D 的延迟列确有 46→20ms，F1、RTF 与本方法延迟不动。不证新测量或新 kernel，不改变本项目推理系统采用边界。 |

定点排除线索：N48 是 MIE 任务按指令共用输出，N136 是图文描述作为已有分类/迁移接口，N239 只见特定文本分类防御任务的摘要声明，N243 的有限 MDP 安全连续性依赖结构/隔离条件，N321 只记防御性补丁评估的人口/度量切片、不采漏洞、复现或攻击过程；这些未示本日报主线有可采用的新系统边界。N174 是通用 AMT/HPC 库概述，N217 是两视图对应剪枝，N209/N261/N345 为综述，N315 为 DVS 专用状态，N402 为时序预测，均不因关键词入选。R605 两版 33 个表行相同，新增章节点/致谢和复现声明不改程序生成结果；R640 两版 NLGraph、表 1–4 以及 NeurIPS 2023 前件可定位，未见当窗新核心对照；R718 数值表去引文后只见表头改写，R807 方法/图表对齐，R826 三个改写段未见表或接口变更。明确不采用的题不触发新附件遍历；需非作者按合同抽查。

### 末组归窗与正式停点

- 同一份 [01-09 05:07:45Z CS 原榜](https://web.archive.org/web/20240109050745id_/https://arxiv.org/list/cs/new)中，N207=2401.03426v1、N398=2401.03945v1、N424=2401.04025v1 在 New；C460=2401.03078v1 明列 eess.AS Cross。Cross 的 v1 [提交](https://arxiv.org/abs/2401.03078v1)为 01-05 22:37:26Z，晚于美东工作日截止；下一名义公告是 01-09 01:00Z，[DataCite registered](https://api.datacite.org/dois/10.48550/arXiv.2401.03078) 03:35:42Z 先于实榜捕获。Google Research 原页年份不替代这条日级事件证据。
- R704 的 [arXiv 历史](https://arxiv.org/abs/2309.08023) v3 提交为 01-06 05:27:18Z，R756 的 [arXiv 历史](https://arxiv.org/abs/2311.08648) v2 提交为 01-06 12:59:43Z；两者由同窗 Replace 实榜结合历史确定，不用提交日或后来的 v4。R819 只排校核的 v2 修订，不抹去版本差分。
- 正式确版、对照及 Books 决定均见[日报 §4](../10/README.md#4-证据与知识整合)对应标题；此前四项和末组六项均已取得[独立投影回执](INDEPENDENT_TOPIC_FINAL.md#作者投影与来源复核)。以该回执的分层抽检代替本文件旧的“待抽查”停点，不等于日级签核。
