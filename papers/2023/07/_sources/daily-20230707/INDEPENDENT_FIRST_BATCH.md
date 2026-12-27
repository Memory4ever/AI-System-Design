# 2023-07-07 首批独立复核

复核者：主协调（非 [07-07 主稿](../../07/README.md)及其首批证据作者）。本窗是北京 2023-07-06。只判首批四项的限定证据及 SDXL 具名日期纠错，不签其它来源、Books 或整日。

- **#1 Schema-learning**：[v1 §4.2、Fig. 5–6](https://arxiv.org/html/2307.01201v1#S4.SS2)确认 LIALT 的 13 类程序已出现在训练，变化的是填入的符号/例和推理条件。Fig. 6 的分隔符约束可定位至几个可行 schema，联合更新绑定和隐状态才选定例中程序；不解释为新算法发明或 Transformer 已实现 CSCG。建议 6 分标准完成，仅报告；Ch8 已区分预设可表达程序与训练、任务条件和读出，不增书。
- **#287 SDXL，发现早期同证据。** [作者当前年表](https://github.com/Stability-AI/generative-models#news)说 07-04 已有技术报告；[精确旧 README](https://raw.githubusercontent.com/Stability-AI/generative-models/ae18ba3e874c1a71152e0f0cc01b78ff61fbb59c/README.md)链接的是随仓存档的自身 PDF，不是现代 arXiv 链接。[同期公开 push 记录](https://data.gharchive.org/2023-07-04-11.json.gz)实际扫描 186,381 条，唯一该仓 PushEvent ID `30184848908`、`2023-07-04T11:21:44Z`、`refs/heads/main`，head `ae18ba3e874c1a71152e0f0cc01b78ff61fbb59c`。同 head 的[作者 PDF](https://raw.githubusercontent.com/Stability-AI/generative-models/ae18ba3e874c1a71152e0f0cc01b78ff61fbb59c/assets/sdxl_report.pdf)和 [arXiv v1](https://arxiv.org/pdf/2307.01952v1)实取各 21 页，二进制不同；双解析器比对 pp.4–6，尺寸/裁剪条件、表 2 三组数值 43.84 / 39.76 / 36.53、同预算设定与 Algorithm 1 已在仓库旧稿。Figure 3 的后期训练描述改成 multi-aspect，增加引用并修改指标措辞，不是新消融。保持现行候选日期字段不动，不作为本窗的新论文证据或 Books；由日报作者按 V3 将重复事件转入排除记录，不自动补写或重跑对应旧窗。公开有据时间与编译、git 提交、arXiv DOI 登记日分别保留，不等同。
- **#328 CAME**：[v1 §4.4–4.5 图 8–11](https://arxiv.org/html/2307.02047v1#S4.SS4)的 GPT-2 Medium 345M 与 T5-Base 常规 batch 128 曲线按训练步解释；高峰内存不能由曲线横轴推出。[5 月公开 head 上的作者目录](https://github.com/huawei-noah/Pretrained-Language-Model/tree/157c8097bd33b3fa9154576c59e195a9fa7667aa/CAME)已包含优化器与 BERT 脚手架，不重收原机制和 BERT 性能。主文表 1 的 7.07/7.00 GB 是 BERT-Large 每 GPU CAME/Adafactor，不是 GPT-2/T5；并有 §6 分解开销与 BERT-Large 大批相对 LAMB 反侧。保留 5 分标准完成，限两个模型的验证收敛，Books 仅报告。
- **#493 Reasoning or Reciting?**：[v1 §2.1、附录表 18–19](https://arxiv.org/html/2307.02477v1#A3.T18)普通加法主试每进制 1,000、理解检查 200。GPT-4 直接答的 100.0% vs 23.4% 与九进制局部规则检查 90.0% 分开，16 例的 88.4% 是另一提示条件。保留不等难、训练分布不可知和检查只看简单后继的限制。不将反例写成推理完全不存在。建议 6 分、标准完成、仅报告；Ch8 的任务分布和有效程序边界能承接。

其它代表排除、剩余来源和整日独核不在此次。SDXL 需作者实际修订后复核，不改任何旧候选日期。

## 实际 SDXL 改判与五项标准审阅

复核者：主协调，仍非 07-07 日报作者。沿用本窗两份同序原榜，按日报与 `DISCOVERY` 的对应 ID，未重开首批三个采用项。

- **SDXL #287 实际改判通过。** [主稿 §3](../../07/README.md#3-候选与判断)不再列其为候选，[§4](../../07/README.md#4-证据与知识整合)亦未保留正面整合或实验引用；[原档排除](DISCOVERY.md#首批待校准)仍保留 07-06 New 身份和 07-04 公开 PDF 的边界。没有移动已验收其它日期的候选或把旧家族登记当首次公开。Non-duplicate 当前行仍实核。
- **#61 SAR，6 分，仅报告。** [§4、Table 1、§5.1](https://arxiv.org/html/2307.01379v1#S5.T1)证实 token/sentence 两种相关性权重和 CoQA 的 0.723/0.723/0.748；同 OPT-30B 的 SciQ 为 sent 0.616、组合 0.612。表头称每问 10 个生成，正文称 5 个，主稿未把冲突口径绑定具体成本。AUROC 此处按 ROUGE-L 代理，不是概率校准、事实真值或跨题固定阈值；主稿通过。
- **#62 Implicit Memory，6 分，仅报告。** [§3 式 4–6、§5](https://arxiv.org/html/2307.01381v1#S3)是上一段局部输出作下一段左侧 K/V 的输入，而非缓存已经投影的 K/V。英文到德文的 Figure 1 为单次训练对照，左/中/右 32/64/32，简单无 bank 平均退 4.48 BLEU；Figure 4 是双 Intel Xeon Gold 5120、每点 10 次、中心/右 64/32 的编码器单段延迟，理论 attention 仍依赖左窗长度。主稿区分 BLEU/lag 与这次计时，不误写作常数复杂度或用途不限的 KV Cache；通过。
- **#92 ProPS，5 分，仅报告。** [§§3.1–3.2、Table 4](https://arxiv.org/html/2307.01446v1#S4.T4)的规则是可学习神经函数，用条件控制稀疏选择；相同名义 10% 可训练参数的 ProPS/s-trsf-p 法译英 38.17/36.76，同组 100% 微调 40.10，绝不是全面替代。该组每方向训练 100 万、测试 10 万，和少样本图分开，比例也不反映上下文、显存或总运行量；主稿通过。
- **#96 RefPyDST，6 分，仅报告。** [§§3.2–3.3、Table 4](https://arxiv.org/html/2307.01453v1#S6.T4)先训练示例检索，再按目标状态表达去冗余，另有 PMI 打分；200 个开发集对话、5% 训练三次，完整 57.9 JGA、top-k 54.6，IC-DST 52.4。零样本表没有同一去 diverse 行，不把 3.3 分推广。主稿只解释普通对话状态，不把其表示当真实数据库操作或外部事实；通过。
- **#107 PIMCOMP，5 分，仅报告。** [§IV-C/D、§V-A/B](https://arxiv.org/html/2307.01475v1#S5)确认映射、权重复制和两种流水粒度在 ReRAM/PUMA 模型上做周期模拟，输入输出和权重为 16-bit 定点，2-bit 是 cell 精度。五个 CNN 不是 LLM；作者替 PUMA 实现的 LL 不能当作老产品实机。图 8 的收益随同时活动阵列组数增加而减少，GoogLeNet/SqueezeNet 部分配置受全局存储和向量操作限制。主稿保留反侧、编译时间与生成工作量区分；通过。

七个未核 New、七个 Replace、机构与排除分层仍需独核，不签整日报。

## 其余七个 New 的必要证据

同一复核者。只按实际主稿工作点及各源反侧，所有七项维持仅报告。

- **#245 MAD，6 分。** [v1 §4 Fig. 8–9 和 §5](https://arxiv.org/html/2307.01850v1#S4)的 StyleGAN2/FFHQ 128² 是一直保有同一 70k 真实集并累积历代生成图；不是固定合成占比。普通 MNIST 有采样偏置时，精度改善可能伴召回变差。§5 改为每代获取新的真实数据，不能把两个图组写成同配方单变量因果。主稿保固定池、补新真实样本与评价读数，不定文本数据配比，过。
- **#274 KnowNo，6 分。** [v1 §3.3、§4.2/Table 1](https://arxiv.org/html/2307.01928v1#S4.T1)比较整任务候选校准，对多候选请求澄清。在普通分拣中先于模拟调对照，实机共同比较值 Plan Succ .76；KnowNo/Simple Set 的每步求助 .58/.72，实际任务成功 .74/.72，不调成同等名义覆盖。额外候选、标注和人参与不可免费；不能从计划成功推实际安全，主稿过。
- **#321 Galvatron-BMW，6 分。** [v1 §V 与 Table IV](https://arxiv.org/html/2307.02031v1#S7.T4)是高性能集群 16 A100 的受限训练分区：8G 内存预算，BERT-Huge-32 双目标 162.52、内存目标 139.27 样本每秒，共 batch 96；只时间目标 104.17 时 batch 24。16G 双目标与时间目标同为 226.73、batch 192；不扩大成可证明的 Pareto 前沿、端到端迁移或必增吞吐。主稿保原 Galvatron 搜索区别；§3 的「Pareto 工作点」只是此处约束比较，建议改成「约束比较工作点」避免暗示计算了前沿。
- **#338 S4WM，6 分。** [v1 Table 1、Appendix B.2/Table 5](https://arxiv.org/html/2307.02064v1#A2.SS2)按非传送 Four Rooms/501→500：基线两项 219.4/224.4，S4WM 为 44.0，TSSM-XL cache 512 又达 38.4 并增成本。上下文切片改到 Ten Rooms 时三者均明显退，传送后历史召回不并入 generation MSE；不外推行动，主稿过。
- **#475 DragonDiffusion，5 分。** [v1 §§3.3–3.4](https://arxiv.org/html/2307.02421v1#S3.SS4)的普通物体示例：编辑梯度来自跨特征对齐，去噪器 decoder 的另一路保编辑 Q、用源 K/V，图 5 作有无模块的定性消融。不能据选图、先验或后出代码推任意保真与交互时延，主稿过。
- **#476 FOCUS，5 分。** [v1 §3、Table 2](https://arxiv.org/html/2307.02427v1#S4.T2)只取三个种子的普通桌面仿真。对象 ID 和掩码分开提供定位与消费监督，近邻探索仍依赖模型的想象轨迹。红方块 .67 对零，以及红绿方块 0 对 APT 2.0 是找到稀疏奖励的次数而非训练后成功率；未将对象表示声明为独立转移或真实传感器证据，主稿过。
- **#490 Lynx，5 分。** [v1 §3.3/Table 3](https://arxiv.org/html/2307.02469v1#S3.T3)是同图像集 73.51→76.16 的工作点；颜色 25/30→21/30、动作 19/20→17/20。冻结或训练 LLM 的跨注意力不同组不能归因到单一融合选项；视频表与图像表不可合报，主稿过。

未签七件修订、余下日期/机构覆盖或整日。

## 七条重要修订的确版核验

复核者：主协调，非上述条目的作者。只核各条影响主张的位置与真正的父版差额，明确不按新家族首发重复打分。

- **#635 SOFT v2。** [v1 §§3–4](https://arxiv.org/pdf/2207.03341v1#page=6)已经有高斯核、近似逆及对称归一，[v2 §3.4、Table V](https://arxiv.org/pdf/2207.03341v2#page=9)新增/量化输入长度敏感性。用 PDFKit 与 pypdf 针对表的数字回验，224²、3,136 token 为 82.5/82.6，512²、16,384 token 为 .14/80.2；这是特定训练、分辨率、注意力与图像分类指标，不是重收归一化机制或承诺更长 LLM 上下文。正文通过。
- **#663 UniTune v4。** [v3](https://arxiv.org/html/2210.09477v3)已说明单图训练与保真需求；[v4 §5.2 及附录 D](https://arxiv.org/html/2210.09477v4#S5.SS2)新增 SDEdit 人评：不需保原位置和需保原位置的多数偏好分别 83/17 与 60/40；后组文本一致 4.12/4.11。每法先选样，正文和附录分桶总数不同。只报有选择的评价，不构造错误样本总数或外推单次延迟。正文通过。
- **#678 DriftRec v2。** [v1 §§III–IV](https://arxiv.org/pdf/2211.06757v1#page=5)有扩散恢复机制，[v2 §IV-E Fig. 7](https://arxiv.org/html/2211.06757v2#S4.SS5)才明确 LIVE1 QF=10 的同一 OUVE 独立样本均值曲线：PSNR-B 可升而 2 次以后的 LPIPS 变差，表 IV 的叠加压缩不是这条消融。重复生成成本不可消去，保像素和感知口径，不重收旧算法。正文通过。
- **#706 EmbedDistill v2。** [v1 §6.3/Table 6](https://arxiv.org/html/2301.12005v1#S6.SS3)已有双池化 CE 与嵌入匹配，[v2 §5.3/Table 5](https://arxiv.org/html/2301.12005v2#S5.T5)用空查询让双池化 SimLM 教师预制文档表示，11.3M 查询端沿叠加的三行 MRR@10 为 28.6→30.2→31.7，教师 40.0。固定 MSMARCO dev 初筛 top-1000，是重排口径，不等全库召回或可直接换索引。正文通过。
- **#759 Distilling Step-by-Step v2。** [v1 结果](https://arxiv.org/html/2305.02301v1)无 v2 两条对应消融。[v2 §4.4/Tables 1–2](https://arxiv.org/html/2305.02301v2#S4.SS4)相同 220M T5 的 ANLI，标准标注 43.58、20B GPT-NeoX 解释 48.15、540B PaLM 解释 49.58；同段另一对照串联为 43.50，不把教师家族与容量拆成独立效应，监督构造和生成成本仍占预算，也不推广到解释的忠实度。正文通过。
- **#780 Flan-MoE v2。** [v1 Table 1](https://arxiv.org/html/2305.14705v1#S3.T1)已经有指令后 T5/EC 行及模型比较，[v2 Table 1](https://arxiv.org/html/2305.14705v2#S3.T1)新给训练前基准，T5-Base 26.2→33.9、EC-Base 18.5→40.3。这是归一平均、0.3G 标称 FLOPs/token；总参数 250M/1.3B 和推理通信没有等配，不把性能差归为等硬件成本。正文通过。
- **#782 Surface-Based Retrieval v3。** [v2 PDF §4.3/Table 2](https://arxiv.org/pdf/2305.16243v2#page=4)四个困惑度为 21.44/15.30/14.62/12.55，[v3 Table 2](https://arxiv.org/html/2305.16243v3#S4.T2)为 14.00/10.87/10.46/8.95。排序不变，不猜跨版重报原因，也不将 PPL 作为事实检索充分性或成本指标。正文通过。

报告尚待有实际依据的筛选止点、机构与排除对照复核；此回执不代整日。

## 尾检与整日签收

复核者：主协调，非本日报的研究主稿作者。以下闭合上面的未签范围，不重开已验证的 22 个采用项或相邻已验收日。

- **#552 DiffFlow v1。** 两份宽榜实核 #552 均是 Cross。其 [唯一 v1](https://arxiv.org/abs/2307.02159v1) 提交 `2023-07-05 10:00:53 UTC`，按同期日程不早于 `2023-07-06 00:00 UTC`；[精确 DOI 数据](https://api.datacite.org/dois/10.48550/arXiv.2307.02159) 的 client `arxiv.content`、状态 `findable`、`registered=2023-07-06T02:08:09.000Z`。整个可能区间在北京 07-06，结合 Cross 不冒充主类 New。按 [§3.4.5 命题 2/式 31](https://arxiv.org/html/2307.02159v1#S3.SS4.SSS5)，固定初始分布及其余系数，按真实边缘的 score 补偿噪声变化给出同边缘；不说明路径、可学习误差、有限步积分或速度相等。5 分、仅报告通过。
- **#697 CACR v2。** 宽榜 Replace。查 [v2 §4](https://arxiv.org/html/2212.10549v2#S4) 和 [v1 §4](https://arxiv.org/html/2212.10549v1#S4)，冻结首 12 层的 37.5/18.75/15.75 并非原 IAIS-Large 表的 42.50/19.75/16.00。Flickr 反退是旧 CACR-Base 证据；不能压成与冻结版相同。另确认 [ACL 刊稿第 6 页](https://aclanthology.org/2023.acl-long.298.pdf#page=6)含同一增量，但 [单篇只有月精度](https://aclanthology.org/2023.acl-long.298/)，[会议首页](https://2023.aclweb.org/)六月已贴录用名录不是这份正文的公开证据；无更早的具日同版原件，保留宽榜可证修订事件。计时口径未独立配对，不签 20% 为实测通用倍率。不重打分、仅报告通过。
- **来源与主题。** 重算两份宽榜各 858 唯一 ID、同序散列 `09c8632c1eb491f2bff5c1ca12c8e3b279a9fdef495fd58e6c536c890a7497c4`。同期 cs.CL 113 ID 的额外 Cross `2307.00165` 在上一期实物的 New #65 已出现，只留原始差别。回读 [主题记录](DISCOVERY.md#主题与排除止点) New/Cross/Replace 的最后覆盖及命中组，未将宽榜编号视为逐项待办或漏斗分母。逐行对照 §2 的 14 项与调取范围：实际抽核 [Anthropic 旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)中 06-29/07-11 带钟端点、DeepMind 首屏 25 论文卡、FAIR 两实页仅替换较早论文卡及末页登录壳；机构历史切片、无正文的壳页与有效文章覆盖未混列。Qwen/DeepSeek 明列主支，不代全目录；Kimi、MiniMax、Seed、ERNIE 分开写现行目录边界；MiMo 只判项目未成立，腾讯仍暂停。不外推未恢复的 11 个登记窄目录或同期机构 Publications。
- **排除实核。** 日期与重复对照含 #287、#711（[PMLR 正式稿](https://proceedings.mlr.press/v202/tomani23a.html) `citation_publication_date=2023/07/03`，确有相同成本/域移证据）、cs.CL-only、[Pic2Word 机构博客](https://research.google/blog/pic2word-mapping-pictures-to-words-for-zero-shot-composed-image-retrieval/)相对二月稿、[ChatGLM.cpp #11](https://github.com/li-plus/chatglm.cpp/pull/11)相对当日文档引链、[Code Interpreter 官方发帖](https://community.openai.com/t/289520.json)真实北京时间次日。重要修订/纠错对照核 #674 两确版共五页的正文实差仅第 4 页表号，#737 两确版 15 页 §4 增任务操作化表述而无新增对照协议，#786 两确版 15 个公式/表的归一对比仅式 1、5、6 变，无新增实验表数值。#776 核实旧/新 roster 和 FP16/4-bit 小差不能确立压缩不降质的长效机制。Cross #545/#558 是发音练习 App/LTE 调度，标题已清楚范围外。该分层只覆盖这些实例和具名采纳/反例，不将其当作其它宽榜条目的逐项复核。

**结论：通过。** 24 项采用和相应排除均有原始界限；无 Books 写入、无剩余具名可执行待办。未恢复的直接目录或新实物只按 §5 条件定点重开，不作为正面证据、覆盖或无遗漏结论。
