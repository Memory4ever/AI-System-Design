# 2023-07-12：后批筛选、确版差额与定点证据

作者记录，不代独立复核。New 所列 # 均为 [07-11 原榜](https://web.archive.org/web/20230711010237id_/https://arxiv.org/list/cs/new) 的序号。当前记录保留具名初筛、准入和撤出依据，不把原榜所有条目变成审阅队列。

## 具名 New 题摘与原文定点

| 材料 | 实读位置 | 作者处置和证据边界 |
| --- | --- | --- |
| #4 [CODAG v1](https://arxiv.org/abs/2307.03760v1) | 全题摘 | 范围排除：RLE v1/v2 与 Deflate 的 GPU 解码专门工作；不是浮点权重排布/反量化。没有大模型执行或共同压缩接口的关联证据，不用笼统 GPU 负载相似引入。 |
| #78 [Rosko v1](https://arxiv.org/abs/2307.03930v1) | 全题摘 | 入选：稀疏 outer-product 通过 packing 消除整行无效工作，系统命题是稀疏表示与循环顺序共同决定 CPU 是否省访存，不只是稀疏率。Intel/ARM 数字与高度稀疏 NN 矩阵绑定；下一步读 exact-v1 packing、实际硬件、分稀疏区间对照、可复用打包费用。 |
| #104 [A Stitch in Time Saves Nine v1](https://arxiv.org/html/2307.03987v1) | §§2.2–2.4、3.1–3.3、Tables 1–2、Figs. 5–8/A3 | 入选且深入：概念 token 最低概率用于挑选核验对象，随后检索核验与改写不是同一个 sensor。正文 Table 2 的 57.6% 明确是正确检出组改好；误报组有 3.06% 恶化，反驳摘要的绝对措辞。GPT-3 text-davinci-003 / temperature 0 文章生成，不把其错改率或样本内总体改进当线上风险率。 |
| #153 [SVIT v1](https://arxiv.org/html/2307.04087v1) | 全题摘、§3.1 Fig. 1、§3.4 Fig. 3、§4 Figs. 4–7 | 入选但收窄：让文字教师只读富标注，产出对话/推理/描述监督，是构建数据的可替代接口。首版效果主要是例图和定性对照，不能从增量样例或题摘推出 3.2M 的独立规模收益或更强视觉推理。 |
| #195 [ASR Error Correction v1](https://arxiv.org/html/2307.04172v1) | §§3–4、Tables 2–7 | 入选：同一 N-best 下比较自由改写和选择式约束；Table 3 显示零样本自由改写更易删词，Whisper 在 TED-LIUM3 有反退，候选差异不是正确字幕已包含的保证。选择输出和可生成的改写须分验；具体口径保留 ASR 源、N 值与 WER 的 S/D/I。 |
| #266 [One-Shot Pruning v1](https://arxiv.org/html/2307.04365v1) | §§3–4、Figs. 2–4、Tables 4–6 | 入选：已有任务的掩码按任务相似性组成新任务的筛选起点，再做少量训练；相似任务池是先决资产，受限设备不是不付预计算成本。表 6 比不同 mask，Fig. 4 分任务相似度；没有任意预训练 LLM 的部署加速。 |
| #282 [TIM v1](https://arxiv.org/html/2307.04408v1) | §§3.1–3.2、4.3、5.3 Fig. 7 | 入选：比较正确译文与带明确错误的备选，并用偏好损失对照标准指令训练；不等所有评分提升来自单一损失，字典引导与错误比较数据也是变量。零样本迁移、BLEU 与 MQM 相关各有不同对象；不由一个翻译族推广预训练 LLM 的普遍偏好学习。 |
| #360 [InPars Toolkit v1](https://arxiv.org/html/2307.04601v1) | §§3–4 Tables 1–3 | 入选：真实复现既有生成器/提示的条件限制，且用同一合成数据核 PyTorch/GPU 与 Mesh-TensorFlow/TPU 的 monoT5 重排；不是给统一工具 API 本身加分。Promptagator 不完整复现，其闭源生成器/原训练条件不能用模板替代，不能从跨栈 nDCG 接近推出完全等价。 |
| #376 [TRAC v1](https://arxiv.org/html/2307.04642v1) | §§3–4、Appendices A/B/C/D/E | 入选深入：分别校准检索/生成并按 global test 构造最终集合。Bonferroni 误差预算和 HMP 合并 p 值不是同一有限样本保证；HMP 的弱 FWER 依据是渐近口径。原实验排除最相关检索项不在 DPR top-20 的问题，并非要求每个参考段都在；516 校准 / 811 优化 / 812 测试、10 seeds 为筛后口径。语义置信、参考命中和 ROUGE 去重依赖预定代理；不推出单回答真、原始流量无条件覆盖或任意人口迁移。Ch66 已有覆盖，不写。 |
| #404 [LLMs as General Pattern Machines v1](https://arxiv.org/html/2307.04721v1) | §§2–5、7 限制 | 入选：PCFG/ASCII 模式保留结构却部分替换 token 身份，给纯熟悉文本的解释一个受控反侧；能续写和简单闭环试验不等可在线实现低层控制，逐分量逐时间查 LLM 的预算是真实限制，实验没有孤立内部学习机制。 |
| #407 [Diffusion Policies for OOD Generalization v1](https://arxiv.org/html/2307.04726v1) | §4.2、§5 Fig. 2/Table 1 | 入选：额外重建状态后用于扩散策略，与更宽 decoder/MLP 对照，给 OOD state 不是只靠多模态动作表达的反例。5 seeds 结果仍有 AntMaze medium-play 反退，D4RL 选择流程允许定时少量线上评价，不称纯无线上访问的选参。 |
| #410 [RoCo v1](https://arxiv.org/html/2307.04738v1) | §§3、5.1–5.4 Table 2 / Fig. 4 / Table 3、§7 | 入选：把语言提议、环境拒绝反馈、实际运动解算分开，§5.2 还与线性路点和固定自上而下模板作对照；20 次/任务的仿真指标和小规模实机任务不能证明物理安全或普适控制。只采此分工，不使用执行路径复刻或部署动作序列。 |

## Cross 与 Replacement

- **Speech-LLaMA `2307.03917v1`**：cs Cross #432 在同期 [eess 主分类公告](https://web.archive.org/web/20230711012937id_/https://arxiv.org/list/eess/new) 的 **New #8**（[保留原版快照](ARXIV_EESS_NEW_20230711012937.html.gz)），同日 [abs 回放](https://web.archive.org/web/20230711150749id_/https://arxiv.org/abs/2307.03917) 指向 v1。两条线索合为一个 07-11 家族，非拿提交时间定日。exact-v1 §§2.2–2.3、4.2、5.1–5.6：用 CTC blank 压缩并将仍保有声学信息的向量映入 LLaMA 输入，优于只用已解码文本重排的分支；局部消融要分开 CTC、mask、LoRA。Table 1 的 D1 从头训练 decoder-only 低于 Seq2Seq 0.4 BLEU；D1 与带 LLaMA 的线路不是同一训练比较。Ch23 比对见报告 §4。
- **SeqBoat `2306.11197v1→v2` (#739)**：[旧候选](../../../06/22/README.md) 保持 06-21；本窗为 07-09 提交且 07-11 作为 Replacement 公告的 v2，不是 07-11 19:51Z 才提交的 v3。已逐段比对 [v1](https://arxiv.org/html/2306.11197v1) / [v2](https://arxiv.org/html/2306.11197v2)：§3 的逐 token SSM→选择→压紧→注意力→回填未改；v2 Appendix A.4 增补 Retrieval 中 NLI 式编码特征融合，§4.2 Table 1 的 Retrieval 配置不能沿用 v1；新增 Appendix C.1 Table 5 在同 batch 的 8×V100-32GB 主机报告最佳 checkpoint 的 LRA 验证推理吞吐，不等现代在线服务。该实验是实质新增，不吞回原候选；`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) 已明确压紧/回填成本与训练时间不能冒充吞吐，表本身暂仅报告，无需改原段。
- **DragDiffusion `2306.14435v2→v3` (#743)**：对比 [v2](https://arxiv.org/html/2306.14435v2) 与 [v3](https://arxiv.org/html/2306.14435v3) 的论文段落、图注和表格，归一文本唯一变动是摘要加作者仓址。[当窗仓库回放](https://web.archive.org/web/20230710233421id_/https://github.com/Yujun-Shi/DragDiffusion)（UTC 07-10 23:34，北京已 07-11）已能看到项目 pipeline 文件和 README 安装说明。只证明当时制品可见，不推断首公开时分秒、不声称执行；此次制品链接未给出独立的机制、能力或结果差异。不按重要修订入选。
- **ITA `2307.03493v1→v2` (#792)**：对比 [v1](https://arxiv.org/html/2307.03493v1) 与 [v2](https://arxiv.org/html/2307.03493v2)，抽取的论文段落、公式行、图注与表行归一文本一致；v2 arXiv comments 寄存会议录用信息。没有新量化流程或测量，保持 [原候选](../../11/README.md) 归属，不重复入选。

## 有界主题补检

| 材料 | 本批判断 |
| --- | --- |
| #21 [URL v1](https://arxiv.org/html/2307.03810v1) | 入选：§4 Figs. 1–4 分开 embedding retrieval 与 uncertainty 排序转移；同一 backbone 的好下游表示不等好风险读出。 |
| #24 [LLMs for Embedded System Development v1](https://arxiv.org/html/2307.03817v1) | 入选：仅普通环境传感器的稳定性、编译与实物读数验收；§§2–3 Fig. 3(c) 的编译成功但实物读数失败为分关口证据，不使用任意网络/设备的攻防、访问或规避流程。 |
| #51 [OptiGuide v1](https://arxiv.org/html/2307.03875v1) | 入选：§§2–4 的业务反事实由可执行求解器决定，生成器不拥有求解结果，私有数据在外部解释链路不必发送给模型的设计承诺不等形式验证；只采此权限、求解与结果核验分工。 |
| #55 [On Regularization and Inference with Label Constraints v1](https://arxiv.org/html/2307.03886v1) | 入选：§§3–5 明分训练规则偏差与推理执行的风险影响，需核假设，不能把 label constraint 结论当任意 LLM 语法解码的保证。 |
| #60 [AmbigPrompt v1](https://arxiv.org/html/2307.03897v1) | 实际读 §§3–5 Table 2/3 与附录单答案反侧：用前一答案条件化后续回答有贡献，且部分对照性能由随机初始化估计。原榜 New 在本窗，但同一 [ACL 正式稿](https://aclanthology.org/2023.acl-long.424/)的核心主张和正式标识已有 07-09 的公开导入证据；完整正文是否当日可下载仍无同期正证。[日期保留细目](#ambigprompt-正式正文日期保留)。不计入 27，不把同稿重复入选。 |
| #143 [Bidirectional Attention as a Mixture of Continuous Word Experts v1](https://arxiv.org/html/2307.04057v1) | 入选：§2 的受限重参数化检验位置/词条件与简单上下文模型的差异；非稀疏专家路由、负载和通信的新实现。§4 Table 3 保留 GloVe 在部分词类比指标可胜 BERT 的作者反例。 |
| #172 [FILM v1](https://arxiv.org/html/2307.04114v1) | 关闭：全题摘及方法聚焦在已有预训编码器上为少样本类名对比增加任务自适应度量；不以少样本图像分类提分当作预训练或通用视语接口变化。 |
| #238 [CT-BERT v1](https://arxiv.org/html/2307.04308v1) | 入选：跨 schema 编码让异构表共享训练路径；§5 Table 1 含无预训练/有监督/自监督对照，需区分字段支持与任务收益。 |
| #379 [Can ChatGPT's Responses Boost Traditional NLP? v1](https://arxiv.org/abs/2307.04648v1) | 关闭：全题摘中早/晚融合与目标领域监督共变；情感和人格等任务的指标不改变本项目通用融合、训练或评估契约。 |
| #382 [BeaverTails v1](https://arxiv.org/html/2307.04657v1#S3.SS1) | 入选限防御性量尺：§§3.1/3.2.2 单列 QA 元标签与两种独立偏好排序，数量和对象不同。未调取数据集风险场景或示例，不采训练免疫或防护保证。 |
| #389 [CORE-GPT v1](https://arxiv.org/html/2307.04683v1) | 关闭：§§3–5 的 100 个问题、两名标注者评资料相关性和答案评分；对裸模型虚构出处与新流程的分项比较不足以隔离新的检索机制或可信度校准，保留 as-is 评测信息，不以给出可查链接等于证实每个 claim。 |
| #411 [Divide, Evaluate, and Refine v1](https://arxiv.org/html/2307.04749v1) | 入选：§§3–4 用断言级 VQA 判断给迭代修正提供位置；Fig. 6 与 Table 1 分人评相关、迭代输出质量、单图时间，不把 judge 回路当独立真实支持。 |
| #412 [RPDiff v1](https://arxiv.org/html/2307.04751v1) | 入选：§§2–4 对家庭物件摆放用关系相容的多模态 pose proposal 与局部几何，保留多个目标而不是回归其均值；几何 proposal、碰撞可行与执行成功不互代。Mug/EasyRack 的 Table 1 数值只支持部分基线较高：R-NDF-base 0.75、NSM-base 0.83，C2F Q-attn 0.31，RPDiff 0.92。 |

Replacement 最后定点比对：

- #687 [硬件加速通信 v1](https://arxiv.org/html/2305.03165v1) / [v2](https://arxiv.org/html/2305.03165v2)：归一段落、公式/图表行比较，仅标题从延迟字样改写并修引言一句，未认出新系统对照。
- #707 [MCQA 共形预测 v2](https://arxiv.org/html/2305.18404v2) / [v3](https://arxiv.org/html/2305.18404v3)：§§2–4.3 选择性分类、分桶覆盖与跨学科漂移、Figs. 5–8 在 v2 已有；v3 的修订说法不改变这些对照或适用性，不重算 [06-01 已读 v1](../../../06/01/README.md)。
- #711 [QAT 张量压缩 v1](https://arxiv.org/html/2306.01076v1) / [v2](https://arxiv.org/html/2306.01076v2)：确版标记分别核过，归一正文、表行和图注一致；两个 PDF 文件大小不同不能证明方法或结果变化。限比较到的正文，不宣称原制品二进制相同。
- #713 [Speech pruning v1](https://arxiv.org/html/2306.01385v1) / [v2](https://arxiv.org/html/2306.01385v2)：§5 归一化指标段把 1000/0 的端点符号从单任务指标改为 SUPERB 聚合符号，与表尺度一致；未见实验数字、剪枝配置或数值边界变化。留纠错抽检，不拿它当新对照。
- #762 [AdAM v2](https://arxiv.org/abs/2307.01465v2)：确版明确被作者撤回且无 PDF，无撤回理由。记录这次 07-11 撤回，不能使用当次为正面支持，也不能用 11 月 v3 倒填；若需恢复具体技术主张，须取得当时理由或明确替代意见。本处为纠错信号，不是新技术家族。

正常发现扫描停止于登记的模型/训练、评估、推理系统、Agent、生成/语音主题和上述具名线索，未对 794 条逐项建账。继续只针对拟入选/必要纠错的证据、明确的候选日期/版本疑点和独立复核指出的具体漏项。

## AmbigPrompt 正式正文日期保留

- **已证实的前窗公开**：[ACL PR #2600](https://github.com/acl-org/acl-anthology/pull/2600) 于 2023-07-09 12:59:26Z 合并（北京时间同日 20:59）。[正式导入提交](https://github.com/acl-org/acl-anthology/commit/991c2599e65354457b94100d3de63b2a02703191)及其 [XML L5183–5195](https://github.com/acl-org/acl-anthology/blob/991c2599e65354457b94100d3de63b2a02703191/data/xml/2023.acl.xml#L5183-L5195)公开了作者、7669–7683 页、摘要中的迭代 prompting 核心主张、正式 ID `2023.acl-long.424` 与 PDF 校验值 `0983ee5c`。这说明上述元数据最迟在合并日已公开，不断言更早没有预览，也不是 PDF 当日下载记录。
- **同期链接不等同期文件回执**：[PR 预览回执](https://github.com/acl-org/acl-anthology/pull/2600#issuecomment-1613995404)于 07-09 更新，给出 Long Papers 卷预览并说明合并后会移除；当前指定卷/论文/PDF 预览 URL 都返回 404。实际取回 [07-11 07:35Z 作者仓快照](https://web.archive.org/web/20230711073544id_/https://github.com/sunnweiwei/AmbigPrompt)，其 README 链接 ACL 论文落地页，不证明链接目标当时能下载。现行 [ACL 虚拟会场 papers.json](https://virtual2023.aclweb.org/papers.json) 的 P5057 确实含官方 `paper_pdf` URL，但未取到同期该条目的回放。
- **文件核验与停止范围**：Wayback CDX 按精确路径、状态 200、06-01 至 08-10 查 ACL 正式落地页、单篇/整卷 PDF、预览页/PDF、虚拟会议目录及作者 PDF 镜像，均未找到同期 PDF 正证。[官方 PDF](https://aclanthology.org/2023.acl-long.424.pdf) 与 [10-17 01:55Z 实取的 PDF 回放](https://web.archive.org/web/20231017015502id_/https://aclanthology.org/2023.acl-long.424.pdf) 逐字节相同，CRC-32 均为 `0983ee5c`；这只确认版本和较晚的可访问事实。Common Crawl 两次定点接口返回 504，不计为无命中。保持全文日期受阻；可接受的是能回放相同完整 PDF 的同期成功记录，或有公开日期、绑定到该 PDF 并证实当时已可下载的同期原发；摘要、校验值、会议日或单独链接都不能补这个缺口。
