# 2023-11-07 Daily：续查与独立复核范围

仅 2023-11-06 北京时间。复算 [归档榜单](raw/arxiv-cs-20231106151404.html.gz)解压 SHA-256，仍为 `5a25725a31207d01911a73f179c49aeb6d562db4bda51045e830d9d397fe924f`。按名称和同义线索定点补查 compiler、memory、scheduler、量化、并行、生成、路由、基础模型、指令与推理等标题，覆盖 New/Cross/Replace 的相关命中，不按全榜逐篇审阅。无 Catchup。

## 新增作者证据，交非作者复核

- **Replace #337 UniDA。** [v1 §5.1](https://arxiv.org/html/2305.11092v1#S5.SS1)已蒸馏 CLIP 的目标域 logit，并自己设定温度；[v2 §§5.1–5.2、Tables 5–6](https://arxiv.org/html/2305.11092v2#S5.SS2)新增从已标注来源域按类别拆两组、留一组模拟未知类来学习温度，后再用于目标域的置信度。保留 Table 6 的反例：VisDA (6/3) 去 OOD calibration 的 H-score 78.86、完整方案 84.73；Office (10/10) 则 53.55 与 87.46，该表不同列是不同目标类别配置，不可合并为实测置信误差。平均 UCR 两个去项分别与完整法同为 87.28，也不能由平均 H-score 宣告每个指标变好。该 proxy 只模拟类别不重合，不是真实目标域未知类或任务分布的标签。纯分类的校准/拒识预算，仅报告；不改 Ch66 的部署校准条件。同期 Replace #337 与提交史绑定 v2，不以 11-03 提交时钟定公开；公开题名索引未检出更早的同稿候选，不作全球首发断言。
- **Replace #348 Distill Gold。** [v1 §§3–5](https://arxiv.org/html/2305.18381v1)已经有按数据价值挑选后再蒸馏，[v2 Appendix B.2](https://arxiv.org/html/2305.18381v2#A2.SS2)才加 CIFAR-10/DC 的 loss 排序与 GradMatch、GLISTER 同留存比例对比；例如 IPC=1、3% 时 GradMatch 28.0 而 loss 29.7，IPC=50、30% 时是 49.0 与 54.1，不能混成一个固定阈值。邮箱或仓建档不是首公开证据；[ICLR 具名 note](https://openreview.net/forum?id=YNmnGzttMJ)在官方题名 API 的 `readers=["everyone"], odate=1697213872796, mdate=1711385467527` 表明 note 窗前可见，但当前关联附件明显后改且重取论坛 PDF 返回 403。当前后刊不能解决这一对照是不是早已可读。只等能绑定开放日期的 B.2 确版历史附件或同期同对照；不计候选、正面证据或 Books。
- **其他高信号排除。** [#338 v1 §3.2.3](https://arxiv.org/html/2305.13112v1#S3.SS2.SSS3) 已有两组各 100 项、51% 含糊与 36% 主动澄清及对应标注一致度；[v2 §3.3](https://arxiv.org/html/2305.13112v2#S3.SS3)改为独立段不是新增诊断。#424 [v1 §3.4、E.3](https://arxiv.org/html/2310.17274v1) 已有具体碰撞语义和限制；[v2 E.3/Fig. 42](https://arxiv.org/html/2310.17274v2)是已有几何模块说明图，不是新 World Model、感知对齐或执行证书。#344 只作为语言生成分类器的防御范围抽查，不采绕过或归因方法；#425 限特定生成图像检测，未发现改变通用可控生成系统决策的新增；#197 [v1 摘要](https://arxiv.org/abs/2311.01989v1)是已有二维视觉模型和几何投影适配 ScanNet 的分割案例，不采用为 VLA 或学习世界动力学。

## 非本日作者的已有稿件复核

- 八项首批曾以候选回执核准入，再对正文核确版必要元素：FAITHSCORE Tables 2–3，ComVint Tables 2、4 与 §5 反侧，Divergent Token Metrics §3.4–3.5、4.1，Instruction Distillation §3 与 Table 2（重排 100 段而非端到端），FLAP Table 3，MARRS §2.3/Table 2，SAC³ Tables 2–4 与拒答分母，ProSG §§3–4/Table 2。Benchmark Leakage 只核评价人口和防御性结论；排除操作性材料。重复证据不无限重读。
- MetaReVision、DFKD-T³、CaRot、Proto-lm、CoPriv、TinyFormer、HICL、Language of Prompting 与 Yi-34B-200K 九项正文对照 [已有第二批回执](CALIBRATION.md#第二批确版校准)。其中 Language of Prompting 采用更窄评分，CoPriv 仅为离线通信占主导的测量反例，不采用密码机制；Yi 的判定用[具名制品回执](CALIBRATION.md#日期与家族改判)，没有替 6B 或有效长度签字。
- 六项原修订复核按 [原相邻稿回执](CALIBRATION.md#replace-与-books-写前判断)的限定范围验收现稿。Blame Game 独取 [v3 Table 9](https://arxiv.org/html/2212.09146v3#A4.T9)核 54/290 与 17/50 的条件统计，公开题名 API 重新取到 `1RVUxlrFJZ` 的 `odate=1701459768456` 而非 `pdate=1696709286311`，确认具名论坛 note 不早于当窗；MixAlign 复取 [v1 §4](https://arxiv.org/html/2305.13669v1#S4)及 [v2 PDF](https://arxiv.org/pdf/2305.13669v2) 页 6、8，1,173 属只作验证的 FuzzyQA 样本，1.08–1.19 为触发后条件均数；同 reader、实际澄清和真人时间不互换。Ch74/76 对应处只复用已有机制，未写新段。
- #115 的 [窗前公开 GitHub 事件](https://data.gharchive.org/2023-10-30-5.json.gz)原小时重新解包，唯一 ID `32937107519`、`public=true`、对应主线 head `5d56c1681cc621fbc78454756369e6e416d967aa`，因此支持窗前机制排除；保留未绑定的单一评测差额。[AFPQ 独立写后](BOOKS-REVIEW.md#125-afpq独立-post-通过)验证实际 Ch49；[RTP 回执](BOOKS-REVIEW.md#58-rtpch37-有窄增量保留具名早稿时钟)仅保留日期与采用边界，不当写后或入书依据。

本页把已复核旧稿与本轮新发现分开；#337 入选、#348 等新增排除仍须另一复核者检验，未签整日。

## 主对话新增项独立回执

复核者：本对话，非上述七项新增判断的作者。只核原榜 New #197、Replace #337/#338/#344/#348/#424/#425 及所列必要原件；北京时间 2023-11-06，原榜解压 SHA-256 与页首一致。下列结论仅覆盖具名项，不审主线程负责的旧作者稿分层抽检，不签整日。

- **#337 UniDA：入选通过，仅报告。** 对读 [v1 §5.1](https://arxiv.org/html/2305.11092v1#S5.SS1) 与 [v2 §5.2](https://arxiv.org/html/2305.11092v2#S5.SS2)：旧 v1 已有目标 CLIP logit 蒸馏与温度超参，v2 按来源域的类别拆组，一组模拟 IID、另一组模拟未知类以拟合温度，不使用真实目标域未知类标签。[v2 Table 6](https://arxiv.org/html/2305.11092v2#S6.T6) 去 OOD 项 vs 完整法：VisDA (6/3) H-score 78.86→84.73，Office (10/10) 53.55→87.46；去 IID、去 NLL 和完整三行的平均 UCR 同为 87.28（表列精度）。不同类别配置和指标不能互证；不是目标域 ECE 或上线拒识保证。原榜 Replace 与 v2 提交史一致（11-03 03:34:13Z 为提交，不作公告时钟）。公开题名查询未见更早同版信号。实读 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已分开排序、概率拟合、目标人口阈值；有限分类对照不触发 Books 改动。
- **#348 Distill Gold：归属保留，不入选。** [v1 §§3–5](https://arxiv.org/html/2305.18381v1)已有按样本价值筛选；[v2 Appendix B.2](https://arxiv.org/html/2305.18381v2#A2.SS2) 对读确认新增 CIFAR-10/DC 下 loss、GradMatch 与 GLISTER 相同留存比例的对照。IPC=1/3% 的 GradMatch vs loss 为 28.0/29.7；IPC=50/30% 为 49.0/54.1，是两个不同工作点。OpenReview 公开题名索引独立返回 [YNmnGzttMJ](https://openreview.net/forum?id=YNmnGzttMJ)、`readers=["everyone"]`、`odate=1697213872796`（北京 10-14 00:17:52）、`mdate=1711385467527`（北京 2024-03-26）；现指针为 `/pdf/9a170c08c85cf013d4147b3e0af5b6fb6d2f3316.pdf`。具名 PDF 与官方编辑列表均返回 403。收窄上段“附件明显后改”：字段只证明 **note** 后改，不能证明附件何时换过或 B.2 在何时可读。仅用绑定可见日期的当时附件或含同一对照的同期原件重开；不计候选、正面证据或 Books。
- **#338：重复排除通过。** [v1 §3.2.3](https://arxiv.org/html/2305.13112v1#S3.SS2.SSS3) 与 [v2 §3.3](https://arxiv.org/html/2305.13112v2#S3.SS3) 分别重开：51/100 来自少于三轮的失败样本、偏好含糊标注（κ=0.75）；36/100 来自另一组失败样本的澄清响应标注（κ=0.81）。两组计数与协议已在 v1；v2 分节变化不形成当日增量，也不能把失败样本比例当全流量发生率。
- **#424 cuRobo：排除通过。** 对读 [v1 §3.4](https://arxiv.org/html/2310.17274v1#S3.SS4)、[v1 E.3](https://arxiv.org/html/2310.17274v1#A5.SS3) 与 [v2 E.3/Fig. 42](https://arxiv.org/html/2310.17274v2#A5.SS3)。v1 已有离散检测与相邻路径段检查的区分，并明确旋转关节不满足线性近似；v2 的新图示对应同一几何模块，未改变所核的假设或验收边界，不是新的环境动力学、传感闭环或实机安全证书。只核这段及图注，不扩到控制实现。
- **#344 LLMDet：维持排除，补记 Table 3 耗时变动。** 本窗相邻版是 [v2](https://arxiv.org/html/2305.15004v2#S5.T3)→[v3](https://arxiv.org/html/2305.15004v3#S5.T3)，不是 v1→v2。两版 §5.2、Tables 1–3 的所核检测评价仍限指定类别和样本；Table 3 的 1,000 文本 LLMDet 准确率同为 88.19%，耗时从 321.90 s 变为 224.53 s，不能说只是排版。必要段没有将变动绑定到明确实现差量或同构型重测，不采新版倍率为可归因提速，也不把分类分数作作者身份或事实证明。只核防御评价与费用结果；未读或验证攻击、逃避检测或归因操作。若出现同配置的首方重测和明确版本变更，仅重开防御侧效率。
- **#425 AntifakePrompt：排除通过。** 对读 [v1 §§3–4](https://arxiv.org/html/2310.17419v1#S3) 与 [v2 §§3–4](https://arxiv.org/html/2310.17419v2#S3)：将图像真伪检测写成 VQA、以前两类指定生成器及 COCO 图训练、另在未用于训练的生成器及 Flickr30k 真图测试，两版已有。定点核检测端对照与真/假类分列，相关消融重排未建立新的通用生成控制、来源鉴证或部署可靠性结论。未进入规避、反制或攻击实验条件。
- **#197 代表性排除通过。** [v1 完整摘要](https://arxiv.org/abs/2311.01989v1) 与 [§4、Tables I–II](https://arxiv.org/html/2311.01989v1#S4)确证 RGB-D 的静态二维语义 mask 投影、跨视角融合和 ScanNet-v2 点云标签；Table I 评伪标签、Table II 评独立训练后的分割结果，不混为同一收益。证据只覆盖该室内标注适配，不以几何投影推断动作条件的状态演化或 VLA 接口。原榜只见本次 New，未把后续 v2 提交当本窗替换。

处置：七项窄复核结束；#337 可保原入表，#348 保留局部外部缺口，其余不入候选。未改日报正本、Books、索引或 Learning State。
