# Daily Research — 2023-03-04

**规范：** V3
**窗口：** 2023-03-03 ～ 2023-03-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:45:32+08:00

## 1. 结论

全 CS 恢复原公告 `announced Fri, 3 Mar 23`，按 ROADMAP 主题筛选，不将宽榜计作候选。23 个家族（19 个首发、3 项重要修订、1 件部署发布）均有当窗证据和 Books 判断，整日独立复核通过。Ch24 增补有限 log-SNR 下目标权等价于噪声增广分布的边界并通过实际写后复核；ParaFormer 和 Google USM 只采用原 v1 的匹配与语音结果。各机构档案限制已隔离，未作全覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 条按带时区日期独立裁窗为 0，旧 Research 精确窗 CDX 空 | 受阻 | RSS 和索引不补全同期 Research 目录 |
| SRC-ANTHROPIC | Research 同窗 CDX 空；现行入口与[后发 Claude](https://www.anthropic.com/news/introducing-claude) 03-14 仅可作范围交叉 | 受阻 | 缺同期日期列表/具名技术原发 |
| SRC-GOOGLE-AI | [BJT 裁窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-02T16%3A00%3A00Z&published-max=2023-03-03T16%3A00%3A00Z&max-results=50)实返 1 项，原始字段和[部署公告](https://research.google/blog/distributed-differential-privacy-for-federated-learning/)支持当窗部署事件；Pubs 与 DeepMind 旧 Research 当窗 CDX 空 | 受阻 | Atom 不能代出版和 DeepMind 各自同期日期 |
| SRC-META-AI | [放宽 Newsroom 日标查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-02T00%3A00%3A00&before=2023-03-04T23%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title)只返 1 项，按 `date_gmt` 换算北京 03-04 且为非研究；FAIR Publications 历史日 CDX 空 | 受阻 | Newsroom 不当 FAIR 研究目录 |
| SRC-QWEN | [Qwen 具名官方产品发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 限该公开模型线，不及阿里其它研究 |
| SRC-DEEPSEEK | 当前官网历史精确窗 CDX 空；现知 DeepSeek-Coder 公开线晚于本窗 | 受阻 | 缺同期目录或带原始公开日的具名材料 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)企业 2023-04 成立 | 不适用 | 限 Moonshot/Kimi |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除暂停才重开 |
| SRC-ZAI | 旧 Research 精确窗 CDX 空；现行 GLM 公开目录晚于目标窗口或无法按当天读出 | 受阻 | 缺同期研究题录或可定日的具名发布 |
| SRC-BYTEDANCE-SEED | 同窗历史入口 CDX 空；[研究年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的当前可见回填不能证明历史窗口 | 受阻 | 需同窗原始目录或具体论文/技术博客日期 |
| SRC-BAIDU-ERNIE | 同期 Tech Blog 精确窗 CDX 空、当前题录不覆盖目标时期 | 受阻 | 需要 ERNIE 当日题录或具名原发 |
| SRC-XIAOMI-MIMO | [小米发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代公开 MiMo 2025-04 | 不适用 | 不外推集团其它研究 |
| SRC-MINIMAX | 英文 Blog 历史精确日 CDX 空，现页不是同期题录 | 受阻 | 需 03-03 的技术目录或可定日的具名发布 |
| SRC-ARXIV | [同期全 CS 原榜](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)有 Thu 02 Mar 投稿分隔和 Fri 03 Mar 公告头；New #1–309/Cross #310–363/Replace #364–598，DataCite 3 页 753 个独立 DOI 主题补检；定点追 #66、#111、#159 及 7 个具名更版 | 已检查 | 仅本窗约定主题，捕获日、提交日和 DataCite 补线索不代公告 |
| SRC-OPENREVIEW | [定点查 3 个具名公开早稿](../_sources/daily-20230304/DISCOVERY.md#排除历史复现及下一步)，以原论坛的公开字段和同核心正文核重 | 已检查 | 不扫描投稿、私审记录或未触发的历史会议批次 |

## 3. 候选与判断

[首批准入](../_sources/daily-20230304/ADMISSION_COORDINATOR.md)及[两条补检准入](../_sources/daily-20230304/ADMISSION_SUPPLEMENT.md)已收到；原榜、原始分层与恢复条件见[发现记录](../_sources/daily-20230304/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Continuous-Time Functional Diffusion Processes](https://arxiv.org/abs/2303.00800v1) | 2023-03-03 | 将扩散定义在函数数据空间，用采样与离散近似对接有限观测；2+2+2=6 | 标准完成 | 仅报告：限定函数带宽、离散近似和初步图像示例 |
| [UDAPDR](https://arxiv.org/abs/2303.00807v1) | 2023-03-03 | 将目标域改造和多路重排的主要成本从在线转到离线；2+2+2=6 | 标准完成 | 仅报告：离线预算、域与单请求时延证据有限 |
| [Understanding the Diffusion Objective as a Weighted Integral of ELBOs](https://arxiv.org/abs/2303.00848v1) | 2023-03-03 | 将噪声步的目标权、训练抽样分布和合法增广的条件分开；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 训练权重与采样支持](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写) |
| [Grounded Decoding](https://arxiv.org/abs/2303.00855v1) | 2023-03-03 | 在候选生成时结合观察约束，改变预枚举与低层执行的边界；2+2+2=6 | 标准完成 | 仅报告：特定普通任务的预算与反侧 |
| [MOO](https://arxiv.org/abs/2303.00905v1) | 2023-03-03 | 采用冻结视觉语言标识，让既有策略处理未示教目标类别；2+2+2=6 | 标准完成 | 仅报告：台面环境、检测权限与示教人口受限 |
| [Neuro-Modulated Hebbian Learning](https://arxiv.org/abs/2303.00914v1) | 2023-03-03 | 将早层局部适配和全局反馈的更新路径分开；2+2+2=6 | 标准完成 | 仅报告：腐蚀基准和反传深度对照 |
| [UniDexGrasp](https://arxiv.org/abs/2303.00938v1) | 2023-03-03 | 将多样抓取提案、训练特权状态和只读普通观察的学生控制分开；2+2+2=6 | 标准完成 | 仅报告：特定普通模拟抓取数据 |
| [ParaFormer](https://arxiv.org/abs/2303.00941v1) | 2023-03-03 | 图像匹配以转置重用跨两组特征的一向预归一打分；2+1+2=5 | 标准完成 | 仅报告：图像匹配的近似及受测预算，不改通用注意力实现 |
| [X&Fuse](https://arxiv.org/abs/2303.01000v1) | 2023-03-03 | 用共同融合接口对比检索图、目标 crop 与场景条件；2+2+2=6 | 标准完成 | 仅报告：数据权限和索引预算不同的局部比较 |
| [Google USM](https://arxiv.org/abs/2303.01037v1) | 2023-03-03 | 区分语音与文本共同训练、适配时的可训练参数和长音频窗口；2+2+2=6 | 标准完成 | 仅报告：特定语音数据、解码器和分块边界，不更改 Ch23 |
| [Visual Atoms](https://arxiv.org/abs/2303.01112v1) | 2023-03-03 | 用受控轮廓因子检验视觉预训练对形状多样性的依赖；2+2+2=6 | 标准完成 | 仅报告：合成分类迁移及预算约束 |
| [RPRS](https://arxiv.org/abs/2303.01200v1) | 2023-03-03 | 用离线句子表征和候选内比例相关性重排极长查询/文档；2+2+2=6 | 标准完成 | 仅报告：固定召回切片和端到端成本未闭 |
| [FlowFormer++](https://arxiv.org/abs/2303.01237v1) | 2023-03-03 | 对相邻 cost map 共享遮盖，限制由强相关邻居复制目标；2+2+2=6 | 标准完成 | 仅报告：光流预训练中的受控反侧 |
| [Language-Universal Adapter Learning](https://arxiv.org/abs/2303.01249v1) | 2023-03-03 | 多语言语音教师只用于训练，部署使用蒸馏来的统一 adapter；2+2+2=6 | 标准完成 | 仅报告：所用语言、LID 依赖和参数预算 |
| [ParrotTTS](https://arxiv.org/abs/2303.01261v1) | 2023-03-03 | 让可解码语音空间先从无转写数据获得，文本接口另学；2+2+2=6 | 标准完成 | 仅报告：配对数据仍不可省，比较限所用语音语料 |
| [Canonical Mapping](https://arxiv.org/abs/2303.01331v1) | 2023-03-03 | 共享像素到规范表面的坐标，避免用一个全物体刚性位姿承载所有可变几何任务；2+2+2=6 | 标准完成 | 仅报告：依赖扫描模板、渲染监督和任务设置 |
| [SeMem](https://arxiv.org/abs/2303.01421v1) | 2023-03-03 | 用冻结参数模型的置信度选择非参数写入，在线消费由另一模型校准；2+2+2=6 | 标准完成 | 仅报告：流式 token 对照不是 Agent 经验写入或通用容量保证 |
| [MEDAL++](https://arxiv.org/abs/2303.01488v1) | 2023-03-03 | 分开学习前进和返回策略，用示范提供少量成功监督，减少人工复位依赖；2+2+2=6 | 标准完成 | 仅报告：普通环境的复位、奖励和失败观测 |
| [FISH](https://arxiv.org/abs/2303.01497v1) | 2023-03-03 | 将少量演示的基策略与用交互拟合的执行 residual 分开；2+2+2=6 | 标准完成 | 仅报告：短演示及在线交互的普通任务有限对照 |
| [PrOntoQA v4](https://arxiv.org/abs/2210.01240v4) | 2023-03-03 | 路径有效与生成全程有效须分开；重要修订，不重复评分 | 深入完成 | 仅报告：修订是该指标的路径规则，不是新的验证器 |
| [InternImage v3](https://arxiv.org/abs/2211.05778v3) | 2023-03-03 | 加入同规模权重共享代价/质量对照并区分大模型资源比较；重要修订，不重复评分 | 深入完成 | 仅报告：质量比较限 tiny，不能随模型放大外推 |
| [DiT v2](https://arxiv.org/abs/2212.09748v2) | 2023-03-03 | 澄清原 CFG 的实际执行在四个潜变量通道中的三个；重要修订，不重复评分 | 深入完成 | 仅报告：本实验配置及复现口径，不是新的架构机制 |
| [Google 分布式差分隐私部署](https://research.google/blog/distributed-differential-privacy-for-federated-learning/) | 2023-03-03 | 生产端同时约束模型更新和训练指标的发布，与质量证据分别核算；2+2+2=6 | 深入完成 | 仅报告：产品披露说明该部署边界，不增加算法或新的保证 |

## 4. 证据与知识整合

以下为精确版本证据与 Books 判断。首批 21 项与两件补检均已独立回读，仅 Ch24 一段已有实际书稿改动。

### [Continuous-Time Functional Diffusion Processes](https://arxiv.org/abs/2303.00800v1)

[v1 §§2–5](https://arxiv.org/html/2303.00800v1#S2)先要求可分实 Hilbert 空间与可定义的噪声，再用带限情形的采样定理从计数格点重建所研究子空间，数值上实际用有限格点插值和隐式坐标网络。§6 用合成二次曲线与 32×32 MNIST；图像比较将约 10⁵ 参数的坐标 MLP 与约 10⁸ 参数的注意力 U-Net 比，不是同架构/训练预算的因果对照，不能由视觉示例推出任意跨分辨率或任意无限维信号的采样保证。Ch24 的生成空间、训练目标和实际采样分工不变，特定数学子空间例子仅报告。

### [UDAPDR](https://arxiv.org/abs/2303.00807v1)

[v1 §§3–4.4](https://arxiv.org/html/2303.00807v1#S3) 用 text-davinci-002 造少量种子、Flan-T5 XXL 扩写、多个 DeBERTaV3-Large 教师监督一个 ColBERTv2；在线不再跑交叉 reranker。Table 1 固定每域合成查询总预算 100K，在 LoTTe Lifestyle dev，零样本 64.5，五教师各 20K 时为 74.8 Success@5；教师数更多不必更好。Table 2 只计单请求从编码到最后一段检索，不能外推吞吐/尾延迟，生成、教师训练、蒸馏和索引需要另计。Ch76 的检索和重排责任仍成立，这组离线蒸馏是特定域与服务预算的样例。

### [Understanding the Diffusion Objective as a Weighted Integral of ELBOs](https://arxiv.org/abs/2303.00848v1)

[v1 §§3.3–3.6](https://arxiv.org/html/2303.00848v1#S3.SS4) 将目标权与训练时重要性抽样区分：固定目标及合法补偿时，更换抽样会改变估计方差而不改期望。Eq. 10 在有限 log-SNR 窗 `[a,b]`（高端 `b` 更洁净）对绝对连续、非负、非增且 `w(a)>0` 的权，可归一为内部 `-w′/w(a)` 与端点质量 `w(b)/w(a)`，常数权会把质量全留给端点；非单调权可能有负内部权，不能作同种增广解释。同 ImageNet 64×64 U-Net 的 §5.2/Table 2 中，ϵ 预测的一种单调权在 DDPM sampler 下 1.85→1.68 FID，EDM 重实现则 1.42→1.44，未证明单调权普遍更优。端点是从 v1 Eq. 10 的有限窗推出，不把后版表述当成本窗变更。

已在 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 反向核、训练权重与采样支持的局部改写](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写)的时间抽样段与辅助 head 段之间补入唯一一段（`SF-2023-ARXIV-2303-00848`）。[写前](../_sources/daily-20230304/ELBO_PRE_INDEPENDENT.md)与[实际写后](../_sources/daily-20230304/ELBO_POST_INDEPENDENT.md)均已通过；未替换原采样或训练公式，未处理另一日报的修订事件。

### [Grounded Decoding](https://arxiv.org/abs/2303.00855v1)

[v1 §§3–5](https://arxiv.org/html/2303.00855v1#S3) 的候选文本每步同时受语言概率和随观察评分的 grounded model 约束，不必在生成前枚举全部技能。普通桌面 Table 1 以每任务 20 episodes 计成功，Fig. 6 区分计划和共享低层策略失败。§5.1/Table 4 在对应普通厨房测试，greedy/beam/SayCan 成功率为 50%/60%/64%，报告的 LLM token 开销相对为 1×/4.3×/113.7×，不是墙钟或硬件比较。Ch26 已区分方案评分、动作状态和最后执行，论文权衡只作为报告，不作真实安全保证。

### [MOO](https://arxiv.org/abs/2303.00905v1)

[v1 §§4–5](https://arxiv.org/html/2303.00905v1#S4) 把目标对象的冻结视觉语言标记与本地观察拼入 RT-1 式策略，而不是增加物体类的运动示教。台面训练含 106 个对象类型；§5.2/Table 1 未见物体抓取，追加同数据的 RT-1 为 25%，改写的 VIMA-like 为 50%，MOO 为 75%。§5.3 换家具/背景的测试另计，不能由单一已见结构推任意环境成功；高层检测质量、语义指代和低层控制各自需要验证。Ch26 的闭环不变量无需随此局部实现而改。

### [Neuro-Modulated Hebbian Learning](https://arxiv.org/abs/2303.00914v1)

[v1 §§3–4](https://arxiv.org/html/2303.00914v1#S3) 早层用同批无标签表示的局部 Hebbian 更新，较高调制层仍有基于输出熵的反传。ImageNet-C 最重腐蚀、ResNet-18 的 Table 5 中源模型误差 85.7，Hebbian Conv1 为 67.2，加入第一块调制为 60.5，四块为 64.8；反馈增加并非单调改善。耗时/显存和多客户端状态隔离没有对应部署测量，不能称全路径无反传或可跨用户在线更新。此处是普通视觉基准中的局部参数适配证据，仅报告。

### [UniDexGrasp](https://arxiv.org/abs/2303.00938v1)

[v1 §§3–4](https://arxiv.org/html/2303.00938v1#S4) 将目标生成与目标条件执行拆开，分别对旋转建模、提案多样度及执行的 teacher/student 独立评价。Table 1 的接触稳定性代理与姿态多样度不是执行成败；Table 2 在共同普通模拟环境有 PPO/DAPG 比较，teacher 读的特权状态不由部署学生消费，学生不能按 teacher 的成功率报。Ch26 已区分动作提议、消费观察和实际闭环；这个具体生成器、仿真配置与对象测试保留在报告，不发布实体任务保证。

### [ParaFormer](https://arxiv.org/abs/2303.00941v1)

[v1 §IV-D](https://arxiv.org/html/2303.00941v1#Sx4.SSx4) 依据图像匹配中两向分数相关，直接将一份预 Softmax 矩阵转置并用作另一向的分数，不是声称两个方向本来代数等价，也非转置归一后的权重。Table 5 同一构型开关打分共享时，108.72→99.05 GFLOPs，同表 F1 89.98→90.02；Table 3 的并行块和位置编码另有对照。Table 7 在 2048 descriptors 的整模型 26.99/24.99/20.23 ms 含并行计算、投影权重与下采样等变化，不能归因给这个开关，更不是通用 LLM kernel 或服务 SLO。仅留该匹配目标的受限质量/计算权衡。

### [X&Fuse](https://arxiv.org/abs/2303.01000v1)

[v1 §§3–6](https://arxiv.org/html/2303.01000v1#S3) 用图像条件支路和文本条件驱动同一类去噪消费者。§4/Table 2 对齐额外训练的 SD (Cont) 和另两种条件设计，Retrieve&Fuse 相对 SD (Cont) 的 FID 改善约 0.6，在训练 2M 图像索引、测试用 35M 的设置下并未同等改善每种指标。§5 的 subject crop 与 §6 的场景/可用标注是不同权限，Table 3 没有真值条件时的差额和 SubGen 人评不得并入通用零样本 FID。Ch24 的条件来源分账不变；部署还需计算检索、库维护和新增条件网络，原文不授免费提升。

### [Google USM](https://arxiv.org/abs/2303.01037v1)

[v1 §§2.2–2.5、4.1–4.3](https://arxiv.org/html/2303.01037v1#S2) 先用 BEST-RQ 学未标注语音，再用 MOST 的多目标监督让语音与文本共享表示；冻结 MOST encoder 的残差 adapter 增约 2% 参数，是一支适配路径，不是总驻留或服务计算的降幅。YouTube 对 Whisper 的跨语结果是先筛后剩的 18 语言，FLEURS 有无域内微调分开。另在 [v1 §5.4/Table 7](https://arxiv.org/html/2303.01037v1#S5.T7) 的 0.6B 24 层 Conformer，8 秒分块对 128 帧局部注意在四个特定 YouTube 长音频语种改善 WER，例如 en-US 16.2→12.5、uk-UA 15.5→15.3；块内约束的一次对照不混入 CTC/LAS 的解码结果，也非流式延迟保证。少用配对标注不等于总训练便宜；Ch23 只保一般表示接口，不采用此数据切片的质量数值。后发博客不作 v1 依据。

### [Visual Atoms](https://arxiv.org/abs/2303.01112v1)

[v1 §§3–4](https://arxiv.org/html/2303.01112v1#S4) 基于轮廓生成可分解变化，用百万图级 VisualAtom、ExFractalDB 和 RCDB 等的迁移及受控频率/轨道/量化 ablation 观察形状分布；幅值的某些变化没有带来同样收益。Table 7 的 ViT-T 百万与 ViT-B 千万规模不是匹配架构或总预算的单因素对照，不能据此说真实图像已可替。Ch27 的数据组成和下游分布原则不变，仅保留该生成因子的局部实验。

### [RPRS](https://arxiv.org/abs/2303.01200v1)

[v1 §§3、5–7](https://arxiv.org/html/2303.01200v1#S3) 用离线句向量表示，把查询句到候选文档句的相似度按相关证据比例聚合，并可加频次，避开完整长文 token 级直接交互。Tables 2–5 把同一 BM25 第一段后的重排和各语料有效结果区分；COLIEE 调参转其它语料的结果属于有限迁移，专利语料缺同类 Transformer 对照。报告只采用候选内打分机制与长文本约束，不把局部复杂度当全流程延迟，不把法律文档排序当法律判断。Ch76 的分段重排、索引费用和覆盖边界不变。

### [FlowFormer++](https://arxiv.org/abs/2303.01237v1)

[v1 §§3.2–3.4、4.3](https://arxiv.org/html/2303.01237v1#S3.SS2) 让同一源像素区块的各 cost map 共用 mask，并在 tokenization 时阻断被遮代价进入下层。Table 2 同 C+T 后微调，随机 mask 有三项改善，block-sharing 再改善，但 §4.3 的 50% 是测试的优选比而非通用比例。不同 cost map 的关联使被遮内容可从邻居泄漏，是监督目标的隔离问题；本证据只到 Sintel/KITTI 流量指标，不证明其它模态遮盖一定受益。Ch23 留一般设计约束，这组光流结构只报告。

### [Language-Universal Adapter Learning](https://arxiv.org/abs/2303.01249v1)

[v1 §§2–4](https://arxiv.org/html/2303.01249v1#S2) 在 wav2vec 2.0 的注意力/FFN 旁用每语种 adapter 教师蒸馏到通用 adapter，解码丢每语种训练 adapter；LID 前缀是另一个可选择条件，不等于所有部署都无语言 ID。BABEL 六语种以 dev 作测试、训练数据划出另一验证片；Tables 2–5 分别比 CER、参数和 distillation/sum/LID 的条件，不从训练模块减少推 ASR 普遍提速，也不放出声音资产。Ch23 此处不新增跨语种对齐定律，局部接口分账仅报告。

### [ParrotTTS](https://arxiv.org/abs/2303.01261v1)

[v1 §§3–5](https://arxiv.org/html/2303.01261v1#S3) 先形成可由 SS-ETS 消费的语音表征，后用实际成对的音频和文本训练 TTE 预测这个表示。Table 1 的单说话人 LJSpeech 中，NAR-TTE 转写配对减半但同用 SS-ETS，MOS 3.86→3.81，WER 4.58→6.14；不是配对样本零成本或减半无损。不同语言/说话人条件非同一组数据对照；仅使用论文文字，未获取声音资产。Ch23 的证据到一种训练分工，不对真实说话人质量或通用数据量作判断。

### [Canonical Mapping](https://arxiv.org/abs/2303.01331v1)

[v1 §§III–IV](https://arxiv.org/html/2303.01331v1#S3) 用手机扫描的对象表面和 10K 合成训练样本监督像素到表面顶点的连续嵌入。任务种子和语义由使用者确定，坐标对应能把局部任务部位与刚性位姿估计连接起来，不要求全对象形状在同一刚性位姿下。实验分别检验感知、姿态与具体任务，不能从单个室内设置推未知变形种类、未知对象模板或实际运行可靠性。Ch26 的状态估计与低层闭环仍分离，仅报告这类几何接口。

### [SeMem](https://arxiv.org/abs/2303.01421v1)

[v1 §§3–4/Tables 3–5](https://arxiv.org/html/2303.01421v1#S3) 冻结 GPT-2，基于其预测置信度决定是否写 token 记录，另学检索插值的校准器；不是停止增长的固定容量存储。Table 5 的本地语料对照，以同一骨干 FullMem 为参照，small 的 PPL 9.0→8.6、写入 53%；medium 7.0→7.2、48%；large 6.2→6.3、42%。因此较大模型在这些预算下能少写，但 PPL 并非一律改善；参数开销、索引增长和检索运行成本不能从写入比例注销。Ch77 的写策略和读策略一般分离；这里是模型内 token 不确定性，不作为跨调用业务记忆的采用证据。

### [MEDAL++](https://arxiv.org/abs/2303.01488v1)

[v1 §§IV–V](https://arxiv.org/html/2303.01488v1#S4) 用前进/返回两种策略改变复位责任，物理实验奖励分类器由演示中靠近成功的样本提供监督。模拟 EARL 中使用真实奖励的比较与普通实体布置的学习奖励实验分开；Fig. 7 把两类组件消融，减少人工复位的局部结果不能视为已证明无需干预或能恢复任意失败。仅报告在特定设置的交互监督和复位成本分账，不提供实体操作流程，不改 Ch26。

### [FISH](https://arxiv.org/abs/2303.01497v1)

[v1 §§III–IV](https://arxiv.org/html/2303.01497v1#S3) 以约一分钟的 1–3 条演示给出非参数基策略；在线 residual 从轨迹匹配反馈学习，不需要外部任务奖励，但仍有演示监督。§IV-A 每任务在线学习最多 20 分钟；Fig. 6/§IV-F 有普通任务的基策略本来成功率非零，未训练 residual 初期反将其降为零，保守过滤亦可能把 residual 压得无效。不能把交互训练耗时当推理，也不能从局部适应推任意初始状态可恢复。仅作 Ch26 训练适配对照，不外推实体安全。

### [PrOntoQA v4](https://arxiv.org/abs/2210.01240v4)

[v4 §4](https://arxiv.org/html/2210.01240v4#S4) 将 strict、skip、broad 和 valid 的路径规则说清：从前提到结论的合法路径不要求所有生成旁支有效，按步骤跳过和使用更宽推导规则也不是同一项容错。[v3 §4](https://arxiv.org/html/2210.01240v3#S4) 已允许观察额外步骤与恢复；本窗影响既有路径指标的解释，不宣称新的实测分值、核验代码变化或可靠 trace 新证据。只报告该口径，不改评价章节。

### [InternImage v3](https://arxiv.org/abs/2211.05778v3)

[v3 §4.4/Table 6](https://arxiv.org/html/2211.05778v3#S4.SS4) 将 DCNv3 tiny 的共享与不共享区分：不共享参数多 66.1%，ImageNet top-1 为 83.6 对 83.5，COCO box AP 为 47.4 对 47.2；[Fig. 4](https://arxiv.org/html/2211.05778v3#S4.F4) 的 H 级资源对照在 224×224、batch 32，不提供对应 H 级质量等价性。[v2](https://arxiv.org/html/2211.05778v2) 已有共享设计，采用的只是本版补实同规模成本与近质量的适用范围，不当作新的算子或跨尺度结论。

### [DiT v2](https://arxiv.org/abs/2212.09748v2)

[v2 App. A](https://arxiv.org/html/2212.09748v2#A1) 澄清原实验对四个 VAE latent channels 中前三个做 CFG；作者在四通道重新调整 guidance 强度后观察到相近 FID，并不表示逐点等价。[v1](https://arxiv.org/html/2212.09748v1) 的采样计算量比较已存在；v2 App. C 的额外诊断也不是新 DiT 架构。仅保留原配置与替代复现口径，不把三通道写成通用生成机制。

### [Google 分布式差分隐私部署](https://research.google/blog/distributed-differential-privacy-for-federated-learning/)

[Google 原发布](https://research.google/blog/distributed-differential-privacy-for-federated-learning/) 将训练更新和训练指标都纳入聚合边界；TFF 静态检查和 Android Private Compute Core 本地执行是作者披露，非独立实现核验。文中以仅安全聚合的设置对照其分布式 DP 聚合，经验指标报告特定审计样本的 rank 超过基线两倍；它不是泄漏概率或正式隐私强度。面向遵守协议的协调方，作者报告这个部署的 ε 仍达数百，不能把经验改进或模型质量另证写成强保证。[2021 论文](https://proceedings.mlr.press/v139/kairouz21a.html)表明算法不是本窗首发。仅报告生产公告对输出边界和证据分工的当期说明。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- [OpenAI Research](https://openai.com/research/) 与 [Anthropic Research](https://www.anthropic.com/research)：同期目录 CDX 无命中，OpenAI 新闻 RSS 裁窗和 Anthropic 后发 Claude 均不能替代。收到有公开日期的该日历史 Research 分页，或具名的当期模型/技术报告正文及原始公开日，才重开对应机构行。
- [Google Pubs](https://research.google/pubs/) 与 [DeepMind Research](https://deepmind.google/research/)、[FAIR Publications](https://research.facebook.com/publications/)：原日期目录缺失，已实读的 Atom 部署公告和 arXiv 原榜只对其原件有效；Meta Newsroom 窗外非研究项不能补 FAIR。需要同期的论文/技术目录原件，或可定日的具名出版原件，只补相应来源，不扩大现有公告的证据。
- [DeepSeek](https://www.deepseek.com/)、[Z.ai](https://www.zhipuai.cn/zh/research)、[Seed](https://seed.bytedance.com/en/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimax.io/blog)：现行归档、后发模型、回填年档与当窗 CDX 空均无法证明 03-03 当日研究覆盖。获得对应机构的同期目录分页，或具名原报告/技术博客及独立可核的公开日，按[发现记录](../_sources/daily-20230304/DISCOVERY.md#机构原件与四条补充校准)定点重开；不补扫其它日期。
- 腾讯混元按用户暂停，未访问。解除暂停后仅恢复本窗历史研究路线；不可按当前 Research 倒推 2023 年当日。

窗外：USM 博文的官方 Atom 字段转为北京时间 03-07（归 03-08 报告）；该访问申请与 03-03 已公开的技术稿分开，不把博客发布、后版内容或访问承诺带回本窗。

## 6. 复核

复核者：本对话协调者（非当日报告或 Ch24 新段作者）。

结论：通过

[整日独立终审](../_sources/daily-20230304/FINAL_INDEPENDENT.md)复用[首批 21 项证据与分层排除](../_sources/daily-20230304/EVIDENCE_FIRST_21_INDEPENDENT.md)、[补检准入](../_sources/daily-20230304/ADMISSION_SUPPLEMENT.md)和 Ch24 [实际写后](../_sources/daily-20230304/ELBO_POST_INDEPENDENT.md)，实核两项 v1 补检、窗口和来源范围、各机构保留与最终书稿处置。原榜三段只作约定主题检查，不把分层抽样当全榜逐项验证。V3 格式与一致性检查通过，非语义验收依据。
