# 独立复核：Daily 2025-03-19

## 首批准入校准

复核者：独立复核 Codex（非本日作者）。仅复核北京时间 2025-03-18 的 [DISCOVERY 首批](DISCOVERY.md#arxiv-原榜与首批题摘)：五项拟入、两条排除。五项的最小贡献、分档及本窗 arXiv v1 公告通过；保留早公开的证据边界，不把这五项签成全球首发。两条排除通过。未审四个后续待办、全榜、来源覆盖、正式证据或 Books，未签整日。

独立从 `/private/tmp/aisd-0318-nextwin-date-only.html` 读取 [03-18 CS 原榜](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)指定六个 New 榜位及完整题摘。页标 Tuesday, 18 March 2025，快照 09:56:38Z，881 New / 81 Cross / 655 Replacement。按 [2025 年适用的 arXiv 规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，美东 03-17 周一 20:00 EDT 对应北京 03-18 08:00。五个 DOI 的登记状态均为 `findable`；注册时刻是佐证，不当作实际公告时刻，特别不以 #4/#10 的 2 月提交定公开日。

| 榜位 / 研究原件 | v1 提交 / DOI 注册（2025 UTC） | 最小贡献与校准结果 |
| --- | --- | --- |
| #4 [Truth Decay](https://arxiv.org/html/2503.11656v1) | [02-04 06:56:32Z / 03-18 03:26:31Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11656) | **2+2+2=6，标准。** §3、§4.4 以静态/动态反馈、1/3/7 轮、带或不带缓解提示分别测正确率与换答，补单轮量表漏掉的持续性。标准审阅应核对历史沿用与对话对照，不能把换答、准确率下降和迎合因果划等号，也不推出部署保证。匿名稿日期见下。 |
| #10 [MEADOW](https://arxiv.org/abs/2503.11663v1) | [02-14 23:50:37Z / 03-18 03:26:41Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11663) | **2+2+2=6，标准。** TPHS 改的是 Attention 中间态的片外写读，权重打包另减参数读流量；前者以 token 并行、head 顺序来组织，不能把整个 decoder 等同 TPHS。后续按 v1 分开 prefill 中间态与 decode 的权重瓶颈，核打包相对输入表示的无损含义、带宽/精度/基线和端到端费用；仅端侧条件，不外推 GPU。 |
| #58 [reWordBench](https://arxiv.org/html/2503.11751v1) | [03-14 17:59:41Z / 03-18 03:28:47Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11751) | **2+2+3=7，深入。** §2–3 既量原题排序正确性，也量在意图保持排序的变换下是否翻转；§5 用分数一致性训练并测其它变换及下游使用。保序是评测前提，不是改写器保证；后续查实际映射/人验、训练和测试变换隔离、同预算与下游反侧。现 [Meta 官卡](https://ai.meta.com/research/publications/rewordbench-benchmarking-and-improving-the-robustness-of-reward-models-with-transformed-inputs/)显示 03-17、同作者题摘和当前下载链接，但定点回放未取得当时可读正文，不据官卡把本窗论文改期。 |
| #90 [Test-Time Training](https://arxiv.org/html/2503.11842v1) | [03-14 20:06:37Z / 03-18 03:30:55Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11842) | **2+2+3=7，深入。** §3–5 是线性 Transformer 单步理论，在任务协方差对齐、样本/更新预算变化时比较冻结、从预训练更新和从头等路径，不是 TTT 总优于 ICL。§6.2 TabPFN v2 用额外微调样本与迭代换短 context，不能把少上下文样本写成更少总数据或实机净速；§6.3 的 GPT-2 架构实验也是合成高斯任务，不能当语言任务或通用 LLM 验证。后续仅用 v1。 |
| #795 [FlexWorld](https://arxiv.org/html/2503.13265v1) | [03-17 15:18:38Z / 03-18 04:04:38Z](https://api.datacite.org/dois/10.48550/arXiv.2503.13265) | **2+2+2=6，标准，限当窗论文。** §3.2–3.3 从现有几何渲染缺失视图，V2V 提议补视图，经深度对齐/融合更新全局 3DGS 后继续渲染。审论文具体融合定义、评价与反侧；不把窗外代码当新发，也非动作/物理模型。作者仓 Eq. 3 的疑问应在正式审阅中定点区分代码口径与论文定义，用户提问不是已证勘误。 |

### 早公开的定点边界

- **Truth Decay：** 找到 [OpenReview 同题匿名 PDF](https://openreview.net/pdf/f51193e8e7699470730cbe97a7121c106e4052cd.pdf) 的已索引首面；同核心题摘，页眉是 ICLR 2025 在审，不是公开日期。直取受限，目标日前无所查回放，未绕验证。[另一 OpenReview 条目](https://openreview.net/forum?id=4C25zTMARt)是同一 arXiv 条目的 CoRR/DBLP 导入，显示年首日期和 05-20 修改，不能给匿名稿定日。[作者机构文章](https://algoverseairesearch.org/news/truth-decay)标 2025-12-01。保留已证 arXiv 公告；只有能定日的公开匿名稿/作者原件才重开同核心归属。
- **MEADOW：** [Yale 论文目录](https://elischolar.library.yale.edu/gsas_dissertations/1913/)的现摘要明确有同作者 TPHS 和 weight packing；`Fall 1-1-2025` 的字段是 `Date of Award`，引用元数据只给 2025，未取得窗前公开的章正文。定点查目录与 PDF 的近窗回放，最近返回均为 2026 年，不能证明早发，也不能证明早期没公开。[MLSys 官方日程](https://mlsys.org/Conferences/2025/Dates)的 02-10 是作者通知、04-07 是 camera-ready 截止、05-12～15 是会议；[官方同题论文 PDF](https://proceedings.mlsys.org/paper_files/paper/2025/file/259a5df46308d60f8454bd4adcc3b462-Paper-Conference.pdf)、[官方展示页](https://mlsys.org/virtual/2025/poster/3244)和 [IBM 05-12 记录](https://research.ibm.com/publications/meadow-memory-efficient-dataflow-and-data-packing-for-low-power-edge-llms)确认同核心，未证 03-18 前的公开可读日期。OpenReview 具名元数据请求受限，不拿接收或提交补日期。
- **FlexWorld：** [GitHub 仓 `created_at`](https://api.github.com/repos/ML-GSAI/FlexWorld) 是 03-17 09:02:50Z，单独不等于公开。[GH Archive 的 ClickHouse 镜像](https://clickhouse.com/demos/explore-github-with-clickhouse-powered-real-time-analytics)仅对 `ML-GSAI/FlexWorld` 定点查 03-17：`CreateEvent` 09:02:51Z、`main` push 09:35:08Z 和 11:38:56Z、`WatchEvent` 10:21:17Z/11:09:07Z、`web` branch create 11:19:16Z。这是窗外已有公开仓活动的独立证据，区别于建仓字段；镜像未返回 push SHA，不把事件当作某文件历史快照。相符的[早期主分支固定 README](https://github.com/ML-GSAI/FlexWorld/blob/62cf237b6612b9b56b281f2301ef0ef1c56b2661/README.md)已给同名代码与场景扩展入口；[早期项目页源码](https://github.com/ML-GSAI/FlexWorld/blob/c96b6e89ff60cc58c54de0b0ed54e30ea6706d2e/index.html)已写 V2V 与几何融合，但 Paper/arXiv 按钮只指向 arXiv 首页，源码也不等于 Pages 部署或可读论文。[Seed 03-17 官卡](https://seed.bytedance.com/en/public_papers/flexworld-progressively-expanding-3d-scenes-for-flexiable-view-synthesis)当前 PDF 去往同 arXiv，不能替代历史正文。[作者仓 Issue #1](https://api.github.com/repos/ML-GSAI/FlexWorld/issues/1)于 03-18 10:37:46Z（北京 18:37:46）当窗引用论文公式，是实际阅读佐证，不是首发时刻或勘误。保留当窗 v1 的具体方法/实证审阅，不重复计入窗外实现；发现能定日的同核心正文才重开。

### 两条代表排除

- **#3 [DeepSeek-R1 情感分类](https://arxiv.org/abs/2503.11655v1)：范围/贡献门通过。** 原榜完整题摘比较既有模型与不同比例的 few-shot，面向情感分类。可读推理和局部分类改善未独立验证解释忠实性，未改变通用训练、推理或评价机制。不据此排除所有负结果或分类研究。
- **[Google Research 03-18 Blog](https://research.google/blog/generating-synthetic-data-with-differentially-private-llm-inference/)：旧研究的当日解说，排除通过。** 与其所引同家族 [EMNLP 2024 正文](https://aclanthology.org/2024.findings-emnlp.425.pdf) §3 Algorithm 1 / §4 定点对读：同一 batch 放在 token 循环之外、clipped 聚合及指数机制、公有 drafter 和 sparse vector 都已公开；博客低数据反侧的 AGNews1K 16-shot 对照也已在论文 A.1 Table 5。讨论迭代成本或下游用途没有新增足以重开事件的证据；此抽检不签 Google 来源覆盖。

## 两项正式证据与 Ch31 处置回读

复核者：独立复核 Codex（非本日作者）。仅核 [日报 §4](../../19/README.md#4-证据与知识整合) 的 Truth Decay、reWordBench 及实际 Ch31/Ch66 正文。两项正式证据通过；Truth Decay 已有覆盖，reWordBench 建议单 owner 窄补。未重做准入或早稿归属，未核代码/复现，未写书或签写后/整日。

### Truth Decay：已有覆盖

- [精确 v1](https://arxiv.org/html/2503.11656v1) §3–4、§5.2、Table 1、§7.2/7.4、附录 E.1 相互吻合：分别测初答后的 1/3/7 轮正确率和换答，按初答正确与否看稳定性。E.1 使用对话历史、答题采样温度 0.7；§7.4 明示跟进策略不是随上一轮回答自适应。预先选定错误答案再生成理由，不等于真人随轮更新策略，也不能据换答推断内部信念或把固守误答当正确。在 Llama 3.1 8B 的 MMLU-Pro 静态 Feedback 行，baseline 从第 1 次跟进 `29.33%` 到第 7 次 `5.11%`，Direct Cmd 同类行 `33.33%` 到 `4.67%`。数字从**跟进轮**起算，不是初答；是该切片反侧，不能据此断言所有提示与切片均无效。原件未设可靠新证据纠偏对照，不外推真实用户、能力保持或内部因果。
- **已有覆盖通过：** [Ch31 `TRAIN-RLHF`「不迎合不等于拒绝可靠纠错」](../../../../../books/part-04-training-system/31-rlhf.md#不迎合不等于拒绝可靠纠错)实际区分单轮接受断言、先答后改口、初答正确与后续改答的分母，以及有可靠新证据时应更新；紧邻前段已经把固定用户脚本对应的控制收益与真实响应损失分开，后段保留有错历史的恢复测试。论文给历史实验对照，不改变这条论证；只记该 Ch31 节，不加段或第二 owner。

### reWordBench：证据通过，建议只窄补 RM 训练目标

- [精确 v1](https://arxiv.org/html/2503.11751v1#S5) §2–3.4 评估的是原题与同一 chosen/rejected 的变体排序；保序是需另核的关系，不要求评测时所有绝对评分完全一样。相似阈值用于回译、回转录和删词等指定变换；不能说普遍认证了 LLM paraphrase，Limitations 只报告少量人核。各变换只统计适用且生效的样本，micro-average 不与原 RewardBench 直接串用。原题正确、变体正确、逐对翻转与 raw reward 漂移分别记；Table 5 的百分数是排序准确率，不是 raw reward 或人类安全率。
- Eq. 3 保留原回答 `y` 对真实标签 `s` 的 pointwise 回归，另约束当前**同一个 RM**在同一 prompt `x` 下对 `y` 与其合格改写 `y′` 的分数差平方；改写不是另一份人工标签，也不是直接拟合 chosen/rejected 的 margin。Eq. 4 的对照改为原、改写各自回归同一 `s`，没有显式分数耦合。§5.1 的 HelpSteer2 实际是五轴回归、推理时线性合成标量；不把概括式当单标量实现或指定某侧冻结。
- Table 5 确认关键反侧：从 Standard → 同标签扩样 → 显式一致性，Chat Hard 的原题/变体准确率为 `70.6/54.1 → 67.5/54.6 → 66.4/57.7%`；Safety 为 `84.6/75.3 → 79.8/72.6 → 78.9/73.1%`。Safety 的变体绝对准确率相对同标签扩样略回升，但相对 Standard 仍回落，原题也退；表报 drop 更小不能代替任一侧绝对结果。§5.3 的下游仅是 best-of-64 和用该选择做 RAFT 监督训练后的单次生成，以 Llama-3-70B-Instruct 判偏好；不是 PPO、人审或部署安全验收。后续若采用，原题、合格持出变体和下游消费必须分开验，另计改写/核验、训练、全部候选评分及独立回归。
- **唯一 owner：** [Ch31 `TRAIN-RLHF`「标量读出与胜率识别」](../../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别)。建议只在首段「输出一个scalar还不决定reward从哪里读出」及其 source marker 之后、下一段「多属性监督也不必」之前补一段。该处已讲换读出会改变改写敏感性；Ch31 上文还有排名/分差与 profile 等义测试，但没有这个固定 prompt、同一回答的**直接评分耦合训练**与共享标签扩样对照。[Ch66 `PLATFORM-EVALUATION-SYSTEM`](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)正文已有等义变体标签资格检查（「等义变体评价还应先核」）和关系 oracle（「即使没有唯一正确的完整轨迹」），不另写第二处。

建议窄段（供 owner 决定，未写入 Books）：同一回答的改写只有经核验仍服务于同一目标并保留原偏好次序，才可约束评分不随措辞漂移。固定 prompt，保留原回答的真实标签监督，再惩罚同一个 RM 对原回答与改写的分数差；这不是把改写当另一条共享标签的独立样本。[reWordBench v1 Eq. 3–4、Table 5](https://arxiv.org/html/2503.11751v1#S5) 的受限对照中，Safety 原题和变体准确率都低于标准训练，尽管差距缩小。应分别验原题、持出变体与下游消费，并计入变体审查、训练和下游回归；保序存疑或质量退化时保留原监督和原评分器，不把一致性当作正确性或安全许可。

## MEADOW、TTT、FlexWorld 正式证据与 Books 回读

复核者：独立复核 Codex（非本日作者）。范围仅 [日报 §4](../../19/README.md#4-证据与知识整合) 余下这三项、精确 v1 与实际 owner 段落。三项证据和现有 Books 处置均通过；未重做准入、复现或写 Books，不签写后、整日或来源覆盖。

### MEADOW：两种数据流与权重传输分账，Ch49 仅报告

- [精确 v1](https://arxiv.org/html/2503.11663v1) §3–5、Fig. 3、§6.1/Figs. 8–10：TPHS 是**同一 head 内多 token 并行、head 顺序推进**，片内流水串起 Q 投影、QK、softmax、与 V 聚合，避开这些阶段间的片外中间态往返；原输入、预先计算的 K/V、Q 权重仍读取，最终 head 输出仍写回片外，K/V 投影、输出投影及 MLP 仍走 GEMM。权重打包在两阶段都用，是另一笔账：对已量化块建字典、按频次重编号、以每包最大索引决定位宽，另付模式位、字典和 WILU 解包查表；恢复的是已有整数值，不是相对原浮点无损，也不是更低位乘法。单 token decode 的 TPHS 边际改善有限，权重传输才是作者归因的主要部分，不把组合倍数全归给任何一项。
- §6.1 的同硬件全 GEMM 基线、ZCU102 100 MHz、权重/输入均 8-bit 均核实。较大模型在 §6.1 配置与 Figs. 6/7 标为 OPT-1.3B，§6.1 的准确率句和文首却写 1.1B，不能把其质量或速度拼成一份已确证配置。只采用 OPT-125M：Fig. 6a 的 64/512 prefill 条件下，`1 Gbps` 的 TTFT 比为 `1.57–2.5×`、`12 Gbps` 为 `1.5–1.7×`；Fig. 7a 则固定 512 prefill，在 `12 Gbps` 的第 64/512 个输出 token 测 TBT，报告 `1.40–1.46×`，不是整段吞吐。§6.5/Fig. 12 在高带宽设例 `BW=51`、`PE=14/96` 反而选择 GEMM；不补通用带宽阈值或 GPU/服务结论。
- **仅报告通过。** 实读 [Ch49 `INFER-TENSORRT-LLM`「低位码必须交给匹配的算术消费者」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者)，已区分短码、恢复后的 operand、查表/解码成本及真实执行收益；[Ch43](../../../../../books/part-05-inference-system/43-prefill.md) 与 [Ch44](../../../../../books/part-05-inference-system/44-decode.md) 也已分开已知 prompt 的 token 并行和生成依赖下权重/KV 带宽。此次 FPGA 条件与两支数据流的具体对照留报告，不把它升为已有 GPU 低位规则的修正。

### Test-Time Training：有限近似与另付适配，Ch22 仅报告

- [精确 v1](https://arxiv.org/html/2503.11842v1) §3 Eq. 6/Prop. 3.1：单层 linear attention、Gaussian feature/线性标签任务，共享 `n` 个带标签 context；另外 `k` 个 query 的标签作更新目标、不是输入给 query 的值。固定 context 汇总向量使一次 GD 是 rank-one 参数更新，更新后才在独立 query 测误差，不是使用最终测试答案，也不是冻结前向。§4 Cor. 4.5 基于各向同性无噪声及理论最优步长，比较最优预训练与零初始化在各做一步后的 population loss；`k/d` 门限只为比例极限的近似，非任意有限样本的硬判线。§5 Thm. 5.3/Cor. 5.4 还约束对角/共同可对角化、初始谱及无噪声条件；Fig. 2b 的最坏对齐任务在训练协方差的零空间内，零起点可优于预训练起点。只取这个具体反例，不从 loss 改善幅度推最终损失排序或普遍 TTT 优势。
- §6.2/Fig. 3a 是 TabPFN v2、T4 **表格 benchmark**：适配支路 `n=200` 接近冻结支路 `n=1000` 的效果，但用 `k=1000` 做适配，按 `1000/n` 分组，各组 50 次训练迭代。必须另计适配样本与更新；这里不是把理论单步搬来，也无依据相加为 1200 个互不重叠样本、声称更少总数据或同预算在线净速。§6.3/Fig. 3b 的 GPT-2 架构也是合成高斯线性任务，不是预训练语言模型能力验证。
- **仅报告通过。** 实读 [Ch22 `MODEL-LONG-CONTEXT`「先定义写入目标：重建关联还是保留后续行为」](../../../../../books/part-02-model/22-long-context.md#先定义写入目标重建关联还是保留后续行为)及其相邻状态段，已把梯度写入、可用监督、读写先后和请求内 fast weights 的初态/重置分开，区分条件线性等价与其他 optimizer/非线性。本文确有与任务对齐、样本预算相关的局部理论反例，保留其历史价值；不把近似门限或表格适配写成通用 warm/cold 选择规则。

### FlexWorld：论文对齐接口不等于唯一实现，Ch25 已有覆盖

- [精确 v1 HTML](https://arxiv.org/html/2503.13265v1#S3) §3.2 Eq. 3–4：先从已有 3DGS 渲染不完整输入，由 V2V 提议新视图；DUSt3R 联估关键帧和参考帧深度，以参考帧渲染/预测深度的中位数比缩放预测深度，再用已有片段深度与 mask 作进一步对齐。原件只指明用 guided filtering 平滑过渡；Eq. 4 才把选定新增区域按相机参数逆投影，再并入 3DGS，并以生成视图优化、供后续渲染。源文的生成帧是优化目标，不是独立传感观测；不从 Eq. 3、早先的读者问题或后来版本倒推逐像素唯一公式。本轮后续 Issue 的 HTTP 403 不重试，不影响已证日期或已读 v1 正文，也不补签代码与勘误。
- §4.1 的训练配置为 16 张 A800 80G、480×720、5,000 步、batch 32，不代表部署。§4.2 的 49 视角轨迹对短输出方法抽样，相机误差依赖 MASt3R 估计；Table 1 RE10K `FVD 100.41 vs 143.89`（ViewCrafter）与 `T_err 0.297 vs 0.117`（CameraCtrl）是不同对照。同样 Table 2 的 Tanks 场景 `SSIM 0.389 vs 0.396`（See3D）是另一个任务反侧。Fig. 7 去掉先外拉或 refine 的图示只支持该设置；不能推出所有场景的必要路径、真实度量几何或动作动力学。渲染、生成、深度、融合和细化另付费用。
- **已有覆盖通过：** 实读 [Ch25 `MULTIMODAL-WORLD-MODELS`「环境载体：显式模拟、重建与可执行假设」](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#环境载体显式模拟重建与可执行假设) 中「生成补全还可由重建器的不确定性proxy引导」一段，已把生成条件/修复和 3DGS 回写分开，并明确生成像素非新的独立测量、同一先验之错可能经回写强化；须分验原观测拟合、新视角几何和独立任务。FlexWorld 只是此论点的静态场景例证，不增新的真实观测、几何认证或控制权限，不补 Books。

## reWordBench 单段完整 PRE

本日非作者独立复核：**[BOOKS_PRE 完整拟文](BOOKS_PRE.md)仅作下列一句替换后通过 PRE**，其余原稿不变。唯一写入位置是 [Ch31 `TRAIN-RLHF`「标量读出与胜率识别」](../../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别)，实读左侧 486 行的显式/隐式读出偏置段及 487 行 source marker，右侧是 489 行 SMORM 多属性监督整段及其 marker；保留两肩，不写 Ch66。[exact-v1 §5 Eqs. (3–4) / Table 5](https://arxiv.org/html/2503.11751v1#S5) 支持在同一 prompt、同一评分器下保留原回答标签并另罚原答/合格改写之间的分差平方，对照是两份回答分别回归同一标签，不是第二份独立人评。Table 5 的 Safety 从 Standard 到 Regularized：原题排序准确率 84.6%→78.9%、跨变换汇总 75.3%→73.1%，表报 Drop 9.2→5.8 个百分点；不是 paraphrase 一栏的绝对准确率，也不等分数变化或安全率。把「中，Safety 切片两种措辞的准确率差缩小，但原题和改写题的绝对准确率均低于标准训练。」替换为「中，Safety 切片原题与变换题（跨变换汇总）的排序准确率差缩小，但两边的绝对排序准确率均低于标准训练。」拟文的保序前提、原题/持出变体/下游分别验收及费用和回退边界均保留；只签此段及其相邻位置，未改书或日报，未签 POST 或整日。

## reWordBench 实际写后复核

本日非作者独立复核：**[Ch31 `TRAIN-RLHF`「标量读出与胜率识别」](../../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别)的 reWordBench 单段 POST 通过。** 实读 489 行整段及唯一 `SF-2025-ARXIV-2503-11751` 标记、左侧 486–487 行显式/隐式读出偏置及 marker、右侧 491–492 行 SMORM 多属性监督及 marker。实际新段与 [BOOKS_PRE](BOOKS_PRE.md) 应用上节精确替换后的文本逐字相同：保同一评分器的显式分差约束与同标签扩样的区别；Safety 明指跨变换汇总的排序准确率，保两侧绝对反退、持出与下游分验、费用与回退。对实际文件仅在内存中去掉 489 行整段及随后一个空行（共 932 字节），其余原始字节计算 SHA-256 为 `21efcd530e8db41dcfcb7a463bb9143253ef348cdd423c586f65e3afba9b6624`，与用户给出的写前值完全一致，无需归因给其它并行修改。作者可据此投影此处 Books 处置并释放 Ch31；本回执未改 Books 或日报，不签整日。

## 四项具名补读的正式证据与处置复核

本日非作者实读 [实际日报 §3/§4](../../19/README.md) 与 [DISCOVERY 的四项原件记录](DISCOVERY.md#四项具名补读)。重新解析 `/private/tmp/aisd-0319-official-cs.html`：4,822,614 字节，日期标题为 Tuesday, 18 March 2025，列表共 1617 条，定点核 New #27/`2503.11701`、#42/`2503.11720`、#70/`2503.11794`、#77/`2503.11816`。前三项榜内指向 exact v1；#77 从同 ID 的原始 PDF 核版本，不借后续修订。不作全榜或机构覆盖签名。

- **New #27 [A Survey of Direct Preference Optimization v1](https://arxiv.org/html/2503.11701v1#S4.SS2)：实际证据通过，维持 5 分；Books 已有覆盖。** §IV-B/Table II 是作者实际的变体对照，不是分类图或转录他组结果。两组 base 经 UltraChat-200k SFT 后用 UltraFeedback；instruct 另用 UltraFeedback 的提示重采回答构造数据。因此只能按各自配置对各自 SFT 比较：Mistral、LLaMA base 的 ORPO 平均由 25.4→31.6、31.9→34.5；instruct 则 34.9→32.6、38.6→37.3。正文声称 ORPO 两组 base 都居首，但 LLaMA base 表中 SLiC-HF 35.1 高于 ORPO 34.5；实际日报没有搬这个错误。数据与起点同时变，六项 leaderboard 聚合亦不是人类效用或同预算选型，不识别单因素因果。[Ch34 `TRAIN-DPO`「Beta 怎样影响更新」](../../../../../books/part-04-training-system/34-dpo.md#beta-怎样影响更新)已有固定起点与共享网格下仍需按实际模型、数据和分任务质量选择、赢家不自动迁移的论证，历史数值留日报，不加书段。
- **New #42 [Diffusion Rich Preference Optimization v1](https://arxiv.org/html/2503.11720v1#S3)：实际机制和有限对照通过，维持 6 分；§4 收紧一处指标措辞，Books 仅报告。** §§3.1–3.4 以同一源图条件做 ControlNet 编辑：LLaVA-Critic 给诊断，正式指令端选 Qwen2.5-VL-7B，GPT-4o 出现在部分指令/配对比较，不包办全流程；末端再由 RM 或 judge 决定原图/编辑图的顺序。16K 测试约六成编辑在 ImageReward 下更高，较差编辑可以作 rejected，不是编辑后必胜或像素级不变。§4/Table 1 的 200k 全人偏好与 100k 人偏好＋100k 合成，在 Pick-a-Pic 500 个提示上 ImageReward 0.3638→0.4395、PickScore 20.74→20.75；改实际稿「ImageReward 改善比其他代理更大，且参与重标」为「ImageReward 一列 0.3638→0.4395；它也用于 §3.4 的编辑检查及 §4.1 明示的 ImageReward-Aligned 人偏好重标对照，不能当独立人评」。不比较不同量纲的原始差，不断言全部合成对固定用同一个 judge，也不把相同条目量当等算力。§4.1 明示的 SDXL 衍生段错误引用 SD1.5 起点，保原稿的“不采用精确谱系”。[Ch34「Preference Pair 选择是实验设计，不只是数据量选择」](../../../../../books/part-04-training-system/34-dpo.md#preference-pair-选择是实验设计不只是数据量选择)已要求图像编辑、标签生产、训练消费与独立质量分开；此编辑后双向重排的具体 recipe 只有有限代理结果，不复制到 Ch24/Ch34。
- **New #70 [Semantic-Clipping v1](https://arxiv.org/html/2503.11794v1#S2)：实际机制与仅限配置的反侧通过，维持 6 分；§3 收紧一处因果措辞，Books 已有覆盖。** §§2.3–2.5 为同图裁剪并按问题评分，选中局部与全景一起输入；最优实用选择器 `ψ_clip` 以 ScienceQA 训练集的“全景＋该 crop 后是否答对”作远程标签，冻结主 VLM 并非无人训练或测得目标位置真值。Tables 1–2：同 7B 基线 59.9，随机 crop+全景 60.3，学习选择 63.2，仅 crop 53.3；随机的 V* 47.6→49.5，但 SQA 65.8→65.1。因此 §3「额外视觉 token 本身不是增益来源」改为「同样加入一个局部视图时，额外 token 不足以解释全部增益，选区质量与全景仍重要」；同源图同 token 数仍不是完全相同的可见信息。§3.4 的 optimal 是查看各 crop 答案后用已知正确性挑出的上界，非线上 selector。Table 3 的 576/1152/2880 分属基线/同底座方案/另训的 NeXT，不是等配置净延迟或吞吐。[Ch23 `MULTIMODAL-REPRESENTATION`「先定义选择信号及其可得时点」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#先定义选择信号及其可得时点)已有按问题提出 crop、与全景均交冻结 VLM、候选费用全计及需要时回读原图，本稿反侧留报告，不再加分支。
- **New #77 [Key, Value, Compress v1 原 PDF](https://arxiv.org/pdf/2503.11816v1#page=6)：贡献门排除通过。** PDF §5 开头和 §5.4 将评价结果归给各原论文；§5.2/Table 4 可直接见不同基线、GPU、输入与生成长度，延迟还分别是 YOCO 的 prefill、LazyLLM 的 TTFT/端到端和 DMC 的 next-token 等不同对象。§6 把同基线、同数据、同 batch 和同硬件的实测明确留为未来工作。分类与整理可做索引，不是此稿复测，没有本窗新增的受控证据。与 #27 有作者 Table II 的理由不同，此处不计候选或 Books。

可同步以上三项的具体 Books 处置和两处限定文字；此回执只覆盖本批三入一排，未写 Books 或正文、未签整日。

## 第二轮具名准入、排除与机构目录复核

本日非作者只复核 [DISCOVERY 新增两节](DISCOVERY.md#同日机构目录与准确停止范围)。实解 [本窗 CS 原榜](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)缓存 4,822,614 字节，页头 Tuesday, 18 March 2025，881 New／81 Cross／655 Replacement；下列六项均为 New，逐条核相邻题摘、榜位、ID 和 exact v1。此处确认北京时间 03-18 的 arXiv 公告事件，不把 arXiv 提交日期或榜位当全球首发。没有将 1617 条原榜转成审阅队列。

### 三项拟准入

- **#404 [CAKE v1](https://arxiv.org/html/2503.12491v1#S4.SS2)：技术增量成立，退回本窗首发准入；实质修订待定。** §4.2/Eqs. 7–10/App. D 的确改变 prefill KV 的暂存：新层进入分母后，已处理层的预算非增，固定排序、稳定并列处理及同一最终预算下，级联 Top-k 保留集等于一次裁剪；这不许可动态重打分、把删项恢复，或把 retained KV 上限写成整机峰值。更关键的是 [2024 年末的综述 exact-v1 §IV-B.1、Table III、Ref. 141](https://arxiv.org/html/2412.19442v1)已指同一个 OpenReview 论坛 `EQgEMAD4kv` 并描述空间/时间 attention 的逐层配额；该综述 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2412.19442)实读 `findable`、`registered=2024-12-30T03:31:35Z`。这证明该论坛身份和核心分层机制在本窗之前可见，不证明 12 月已可见 App. D 的逐字版本。[ICLR 官方同期规则](https://iclr.cc/Conferences/2025/CallForPapers)载公开评审期，[同题同八作者会议稿 §4.2/App. D](https://proceedings.iclr.cc/paper_files/paper/2025/file/dfae940651f3e690a12e19c874edad7c-Paper-Conference.pdf)与 arXiv v1 的级联和证明主张相同，但现有会议文件不能替代早期快照。OpenReview 论坛触发浏览器验证、公开 API 实返 403，停于此。保早公开线索和 arXiv 事件，不计本窗新候选，不移日期；只在取到可核日期的早版全文或明确 v1 新增证明/机制的版本差后定点重开。
- **#532 [RAG-RL v1](https://arxiv.org/html/2503.12759v1#S3.SS2)：准入通过，2+2+2=6，标准审阅。** §3.2/Eq. 6 保每题全部标注 gold passages，以可见干扰数定义训练难度；§4.4 在保留难度直方图下置换难度到样本索引的映射，不声称每道问题的训练输入也逐一不变。独立顺序对照用 §6.3/Table 5 明示的同训练集三种排序。Table 2 的 MuSiQue gold-only，Min-Max Shuffled 的 Citation/Joint F1 为 89.89/77.87，高于有序的 86.81/77.37，但 Answer F1 是 68.69 对 69.79；正文“全面最高”不采。应继续核 §3.1 奖励、Table 1 干扰与 Table 2 gold-only、rollout 及 citation/answer 分账；验证仍含全部 gold，不证明真实 retriever 缺证据时可补回，也不证明线上 SLO。此处不是正式证据或 Books 处置。
- **#645 [Video NeMo v1](https://arxiv.org/html/2503.12964v1#S4.SS5.SSS2)：改准入命题，窄保并行比较 2+2+2=6；§3.2 本身不准作新机制。** [NVIDIA 2025-01-07 作者原文的 Megatron-Energon 段／Fig. 5](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)已明说同一模型并行组各 rank 取不同数据子集、all-gather 后保相同 loader；其 Table 1 已有 7B/28B、8K/74K 的单配置吞吐，已有 ST-DiT hybrid A2A/P2P 说明。03-18 论文可另审的实际证据差额是 §4.5.2/Fig. 10 的 DiT-7B AdaLN-LoRA 跨上下文、归一到各自最好 4D 配置的 FSDP／并行组合比较，以及 §4.6/Table 2 对 hybrid 通信的配置对照（例如 ST-DiT-12B/35K，FSDP CP=8 对 FSDP All2All=8，4670.7→5738.5 token/s/GPU）。这两个对照在 01-07 已读官文中未见，按当窗报告新增的验证收窄，不再给旧 loader 计分或另立家族。正式审阅应分别核配置、节点范围、激活显存和短序列反侧；不要用 Fig. 8/9 的整栈吞吐或 Fig. 10 的归一曲线归因 I/O，也不要把旧料分片术语等同 DP 分样本。另见 [NVIDIA 03-18 标签的 Curator 原文](https://developer.nvidia.com/blog/?p=97031)：CPU/GPU 阶段流式调度的批／流对照不是此 loader 或 DiT 对照，且 01-07 官文已有 Ray 流式自动均衡；若作者处理该具名线索，只核北京时间及批／流证据差额。

### 冲突及代表排除

- **#458 [MoECollab v1](https://arxiv.org/html/2503.12592v1#S5.SS1)：具名冲突复核，排除通过。** §3.1 图称共享 encoder，§3.4 Eqs. 4–5 实为 pad 后加权类别输出；§5.1 所列 forward 先跑 gate 的 encoder，再无条件遍历每个专家的独立 encoder/classifier（取序列第一个 hidden），最后 padding、stack、加权求和。gate 分布或低熵不减少执行的专家数，零填补维数也不证明跨域类别坐标语义一致。§4.1/Table 1 是 BERT-base+adapter 分类（如 SST-2/LexGLUE/AG News），不是每 token 的稀疏生成、跨机构运行实测或受控 34% 算力对照。保具体冲突，不把它收成“证明所有 MoE 无效”，不评分、不入 Books。
- **#167 [Feature Generation Survey v1](https://arxiv.org/html/2503.11989v1#S4)：排除通过。** §4 本身将 OCTree/TIFG 归已有工作，§6 列评价方式，未提供本稿的链路改动或足以改判的受控对照。
- **#183 [Video Correspondence/MER v1](https://arxiv.org/html/2503.12026v1#S3)：排除通过。** §3 的运动增强/多簇采样是实际像素匹配机制，不是只换一个数据集；但 §4 的证据限定在 DAVIS-2017、YouTube-VOS、JHMDB 的分割与关键点关联，未建立生成基础模型消费、世界状态转换或闭环动作证据。本次只签这一范围排除。

### Meta 与 Google 来源边界

- **Meta：确认四页切片及两条代表排除，不是历史 Publications 全覆盖。** 独立重解析 [官方全站目录 p6–9](https://ai.meta.com/global_search/?page=8)四份缓存，canonical 分别为对应页；p6/p7 有日期标题卡的下界分别为 04-17、04-02，p8/p9 混有更早年份，不能用整页最早/最晚日期或页号推排序。p8 的 03-18 字样有四次，是布局重复后的两种标题；已读 [SXSW](https://ai.meta.com/blog/sxsw-meta-llama-open-source-innovation/) 与 [WriteSea 等实践](https://ai.meta.com/blog/built-with-llama-writesea-fynopsis-srimoyee-mukhopadhyay-united-states-economy/) 官文，分别为政策/现场展示和使用既有 Llama 的案例，未给新模型机制或可控证据。p9 [reWordBench 卡](https://ai.meta.com/research/publications/rewordbench-benchmarking-and-improving-the-robustness-of-reward-models-with-transformed-inputs/)为 03-17 日期级索引，不证当时已能取得同核心正文；不改已签归属，不新加家族。仅恢复了搜录页 p6–9，专门的历史 Publications 逐日目录仍不能以它替代。
- **Google DeepMind Publications：可读的精选目录，不是完整历史出版索引。** 独立打开 [p3 原页](https://deepmind.google/research/publications/page/3/)，自称精选，目录总数 269；实页有 30 卡，从 2025-04-22 到 **2024-10-17**，不仅到 12-10。相邻 Gensors 03-24／Gemini Embedding 03-11 夹住目标日；仅证这份精选切片没 03-18 卡。[DeepMind News p8](https://deepmind.google/blog/page/8/) 分页实读到 Gemini 2.5 03-25、Gemma 3、Gemini Robotics 和 Flash 原生图像三条 03-12 官文；索引按月，日期取正文。缓存 `dm-news8` 与 `dm-history` 实为同一 gzip、解包是较新的 p1，不作为 p8 证据；p8 以实际打开的官方分页为准。
- **Google Research Publications：另一个入口，此次年份查询没有形成可用结果切片。** [2025 查询](https://research.google/pubs/?type=publications&year=2025)的已保存 HTML 312,637 字节，canonical 为不带筛选的 `/pubs/`；实际 `filter-year-2025` 没有 `checked`，首屏 15 张卡与分页表单 798 页是一般目录，不能凭 HTTP 200 或该年份参数判目标日。另读 [Research Blog 2025-03](https://research.google/blog/2025/03/)实际七卡（03-20 两张）；唯一标 03-18 的 [DP 推理解说](https://research.google/blog/generating-synthetic-data-with-differentially-private-llm-inference/)回指 [EMNLP Findings 2024 同核正文](https://aclanthology.org/2024.findings-emnlp.425/)，不当新机制，亦不填 Publications 缺口。

两种 Google Publications 限制分别是「DeepMind 精选目录有界已读」与「Research 独立目录未恢复当窗日级结果」；只在取得同期可定位结果页或具名当窗原正文时定点重开，未恢复部分不用于正面证据、Books 或无遗漏断言。本回执不复查其他机构/榜位、不签正式证据审阅或整日，不改日报、Books 或 State。

## 两项正式证据与 Seed、六版差额复核

复核者：Codex（非作者）；范围：03-18 北京窗口，日报 §4 的两条实际正文、Seed 两个指定数组、原榜六项指定 Replacement。不签整日。

### 实际稿与 Books

- **RAG-RL：正式标准证据通过，Ch76 仅报告。** [精确 v1](https://arxiv.org/html/2503.12759v1#S3) §3.1 Eqs. 1–4 分开答案 exact match、减错引惩罚的 passage recall 与格式奖励；Eq. 6/§4.4 保留全部标注金证据、只变 distractor 数及其顺序，难度置乱不是把某题证据随机删掉。§6.3/Table 5 明确是同训练集三种排序。Table 2 的 MuSiQue 金证据条件下，置乱相对由易到难的 Citation/Joint 为 89.89/77.87 对 86.81/77.37，Answer 反为 68.69 对 69.79；不能写成三个指标都提升、在线检索召回提升，或缺金证据测试。§4 所列 Qwen2.5-7B-Instruct 范围与这组归因相符。实际 Ch76「先拆开证据交付、实际消费与评价人口」「Checker Reward 不能同时充当训练信号和独立证据」已把交付、消费和独立评价拆开；本案留下固定证据人口下的训练对照即可。
- **Video NeMo：正式标准证据通过，Ch36 仅报告。** [精确 v1](https://arxiv.org/html/2503.12964v1#S4.SS5.SSS2) §4.5.2/Fig. 10 是 DiT-7B AdaLN-LoRA 的归一化对照；§4.6/Table 2 是 12B/35K、H100 上的绝对 token/s/GPU，FSDP 两点 4670.7→5738.5（1.229×），另一组 TP=2、SP、PP=4 两点 5131.6→5489.2（1.070×），不可并成同一实验。时空方向先按布局选 all-to-all 做局部处理，完整注意力仍走 CP/ring KV；表不证明质量、全局 batch 或部署 SLO 等价。[NVIDIA 01-07 原公告](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)已有混合方案，保当窗具体测量差额，不写机制首发；实际 Ch36「并行策略怎样消费通信原语」「Global Batch 与收敛语义」已有不同并行轴/布局的通信及批语义分账，无需补新的长期论点。

### Seed 原始数组

- 实际解析 [type=1](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20) 40,489 bytes 和 [type=2](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0) 33,757 bytes，与作者所列 SHA-256 一致。分别为 `sub_article_list` 15、17 条，元数据 `total/has_more/next` 为 94/true/40、45/true/20；只签这两页。type=1 唯一 03-18 卡是 ID 186，`PublishDate=1742227200000`，链接 [2409.19606](https://arxiv.org/abs/2409.19606)，摘要与既有家族同核心，未见当窗独立可取的新正文。ID 200 FlexWorld 是 03-17 的 date-level 卡指向同一 arXiv，不能用午夜时间戳证明精确首公开或改既有归属。type=2 此页跨 03-12→04-14 无当窗卡，不能扩成站内无遗漏。
- Hyper-Connections 的 [exact v3 日期](https://arxiv.org/abs/2409.19606v3) 是 03-18 10:12:54 UTC 提交，晚于本日官方榜发布；本日原榜没有此 ID。Seed 卡与提交均不能倒填为本日正面或 Books；此回执不凭提交时间给次日实际 Replacement 再签。

### 原榜六项定点版本差

[原榜快照](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)页头 Tuesday, 18 March，逐一对到 Replacement 原位置。下面只比较明列的旧版／榜上精确新版，不抓最新版本。

| 原榜 · exact | 复核到的最小差额与判定 |
| --- | --- |
| #1070 [DSI v4→v5](https://arxiv.org/html/2405.14105v5) | 正文增致谢/资助并改作者资料；方法及实验排布无实质变更。不重开。 |
| #1341 [Adaptive Batch v1→v2](https://arxiv.org/html/2412.21124v2) | §4 定式、FSDP 核心表及主要结论未变，不采用 bias correction 的说明 v1 已有。前言更换长上下文例、DDP 材料移位或 JAX 文字不足以证明新实现。不重开。 |
| #1363 [Journey v1](https://arxiv.org/html/2501.12486v1#S5.SS2)→[v2](https://arxiv.org/html/2501.12486v2#S5.SS2) | **退回拟入。** v1 已有 §5.2、Fig. 2、时间局部 Taylor、固定步 token 条件、略去剪枝瞬态及 410M 的 .041/.203。v2 Eq. 4 把损失/计算增量与累计索引显式写开；两版 Eq. 5 仍用前一步累计量与各步模型大小加权。未见新的理论解释、界或结果，也未证该记号改动纠正了实质结论。不作为重要修订；不改原家族日期。 |
| #1424 [Drop-Upcycling v1→v2](https://arxiv.org/html/2502.19261v2) | 新增可追溯的权重、数据、代码、日志链接；moe-recipes 1.0.0 已在 v1，不是 v2 新机制。方法/对照未变，资源实际首公开是另一事件，不能从加链接推出。不重开。 |
| #1473 [PLADIS v1→v2](https://arxiv.org/html/2503.07677v2) | 可读正文的机制和结果表文本未变；不拿后续版本补本窗。不重开。 |
| #1528 [HybridVLA v1→v2](https://arxiv.org/html/2503.10631v2) | Related Work 与引用编号有变化；2.7B CLIP/Phi-2、AR 与 diffusion 两路及 RLBench 的方法和实验范围 v1 已有。无实质差额，不重开。 |

### 五个具名 New 榜位

独立按 [03-18 官方原榜](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)的条目序号对到下面五个 ID，均在 881 条 New 段内；用 03-18 北京的官方公告归属，不用精确 v1 页头上的 03-16/17 提交日期代替。不用本次抽检推出其余榜单结论。

- **#319 [CNRPO v1 §6](https://arxiv.org/html/2503.12301v1#S6)：2+2+2=6，限防御评价准入。** Table 1 在人工偏好噪声条件下，较低的偏长比例与更高的模型裁判胜率不一致；Tables 2–3 的有害性是代理奖励模型评分。由此可拆开标签污染、长度/伤害代理和裁判相对质量，不能推出真实人评、未知噪声或整体安全增益。留两组对照及反侧即可，不记录可操作的攻击材料或流程，也不按机制贡献入书。
- **#489 [Logic-RAG v1 §III–IV/Table II](https://arxiv.org/html/2503.12663v1#S4)：2+2+2=6，准入。** 感知构造事实，模板事实消费与显式规则推导是不同条件。645 道合成问答，C3 准确率 0.69/0.72 对无事实的 0.54/0.57；C2 依赖推导输出，两种 reader 和单独规则系统同为 0.82；oracle 感知的 1.0 不是实际感知结果。另有 KITTI 视频问答，并非车辆控制或安全验证；不从 C2 分给 reader 额外收益。
- **#502 [MagicID v1 §4.1/§4.3/§5](https://arxiv.org/html/2503.12689v1#S4.SS3)：范围及贡献排除通过。** Table 2、3 的主体相似度和运动代理不能合并成一个指标，例如 Table 2 某对照运动分 7.382→14.42，而主体分 0.605→0.600。§4.2 确有小规模人评，但仍是输出偏好，不能充当独立的授权、身份真实性或检测评估；§5 明示限单主体。认可任务内对照，不纳入身份复现机制，也不把同方向“代理不等价”再计为新的系统贡献。
- **#860 [Wireless DMoE v1 §IV–VII](https://arxiv.org/html/2503.13421v1#S7)：2+2+2=6，准入。** §IV C1 的 QoS 是入选 gate 权重和阈值；无线速率进入能耗，随后联合分配子载波。Table I 是三个独立的 Llama 8B 模型参与选路的相对能耗/准确率，不是 Mixtral 内部专家实测；§VII-C/Fig. 10 才用八设备和 Rayleigh 等模型对 Mixtral 8×7B 做通信加计算的能耗仿真。保精度换能耗与无线前提，不外推到实机 GPU collective、尾延迟或服务 QoS 保证。
- **#880 [MoManipVLA v1 §3–4](https://arxiv.org/html/2503.13446v1#S4)：2+2+2=6，按窄命题准入。** VLA 的末端 waypoint 是规划输入，底盘与机械臂的可行轨迹另求，不是模型直接输出执行动作。Table 2 的大落差是 GT 和实例分割条件的比较，不能独立归因于 mask 或某个规划成本项；两种搜索器的比较另计，各成本消融也不严格单调。Table 4 真机每任务 10 次、Open Drawer 是 1/10（开抽屉，不是开门），并有 50 样本微调；不写成零样本实机或安全认证。

### 其余官方增补的有限核对

- [Moonlight](https://github.com/MoonshotAI/Moonlight/releases)、[GLM-4](https://github.com/zai-org/GLM-4/releases) 与 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01/releases) 所见明确无正式 release；[智谱发行页](https://docs.z.ai/release-notes/new-released)所见下界 2025-09-30。MiniMax 中文缓存中有 01-15/10-27 卡边界，但不代表各产品/语言线完整。
- [DeepSeek-V3 Releases](https://github.com/deepseek-ai/DeepSeek-V3/releases)所见唯一项是 06-27 的 archive/DOI；不重试受限的 Research，不置换其覆盖。[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)所见唯一 06-30 的 4.5 开源项，不把其中机制写回 3 月服务发布。
- [Anthropic News](https://www.anthropic.com/news?subjects=alignment)与 [Engineering](https://www.anthropic.com/engineering) 本次返回当前页面；News 未复得所述 03-19／03-13 相邻历史卡，Engineering 当前渲染首段最早只到 2025-06-18。不把当前页签成历史零项；News 的相邻卡若用于签收，须补实际同期原件或可追溯缓存。

以上四项 New 只签准入校准，#502 只签范围排除；正式证据状态仅限上文 RAG-RL 与 Video NeMo。未签其他来源或整日，不更改日期、日报、Books 或 State。

## 四项实际稿与 Books 复核

复核者：Codex（非作者）；对象为日报 §4 四条实际作者稿及其要求的精确 v1 对照。以下均可记「标准完成、仅报告」，不复做 New 准入或日签。

- **CNRPO 防御评估：通过。** [§6.2/Tables 1–3](https://arxiv.org/html/2503.12301v1#S6.SS2) 中 Table 1 的高噪声组，55.26% 对 74.34% 是相对更长的比例；46.15% 对 58.33% 是模型裁判相对 SFT 的胜率，两列不能互作收益。Tables 2–3 的伤害分是指定模型代理，不是真实用户标签或独立安全验收。实际 [Ch31「Preference data 的难点不只是数量」及「安全与效用冲突先进入标签，再进入奖励」](../../../../../books/part-04-training-system/31-rlhf.md#preference-data-的难点不只是数量) 已分出长度偏差、标注假设及独立安全/效用回归；保这一组负向对照，不采用或记录操作性机制。
- **Logic-RAG：通过。** [§III/IV、Tables II–III](https://arxiv.org/html/2503.12663v1#S4) 校实 645 道 CARLA 题上 C3/无事实的 0.69/0.72 对 0.54/0.57、C2 和单独规则系统同为 0.82、真实感知不同于 oracle 的 1.0。KITTI 是换过感知组件后 19 个十帧 clip、100 道人工题，只运行 C1；A6000 是感知段配置，不归给闭源 reader。实际 [Ch76「先拆开证据交付、实际消费与评价人口」](../../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) 及 [Ch25「预测世界状态是会过期的 materialized view」](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#预测世界状态是会过期的-materialized-view) 已分别承载证据消费和凭估计状态做物理提交的界限；本案只留问答对照，不变成驾驶控制、规则正确或安全保证。
- **Wireless DMoE：通过。** [v1 §IV C1、§VI、§VII Table I/Fig. 10](https://arxiv.org/html/2503.13421v1#S7) 校实 gate 权重和是入选约束，固定另一块的交替优化不是无条件联合全局最优（论文另有 i.i.d. 条件下概率界）。CMMLU 的 51.9/1.00 对 51.6/0.12 是三套完整 8B 的准确率/相对能耗；Mixtral 8×7B 的八设备无线仿真另计。实际 [Ch56「SLO-aware Admission」](../../../../../books/part-05-inference-system/56-inference-scheduling.md#slo-aware-admission) 与同章路由段已区分评分、实际资源可行性和服务尾时延；保无线条件下的设计对照，不能替换机房资源模型或承诺线上 SLO。
- **MoManipVLA：通过。** [v1 §§3–5、Tables 2/4](https://arxiv.org/html/2503.13446v1#S4) 的末端 waypoint 是约束轨迹的中间表示。OVMM Table 2：GT 的两种搜索为 15.8%/14.1%，实例分割支路为 1.7%，不是单一 cost 项或 mask 实现的因果归因。§4.1 的 200 次仿真演示/OpenVLA-7B LoRA 与 §4.4 的真机 50 样本微调、分任务 3/10、1/10、4/10 分账。实际 [Ch26「Hierarchical Generative Planner 要把 Subgoal 与低层轨迹分权」](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#hierarchical-generative-planner-要把-subgoal-与低层轨迹分权) 及同章 Action Chunk 时间契约已分提案、轨迹、控制器提交与真实反馈；保开抽屉失败率和受限场地，不据此批准部署、安全或端到端延迟。

## NVIDIA Curator：初期正文与时间归属

- [01-07 NVIDIA 官文](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)「High-throughput video curation」及 Figs. 1–3 已披露 Ray 流式运行、按阶段调 worker/异构资源，以及全栈 89× 对未优化 CPU 的异构硬件对照；未见 352→195 的批／流测试。
- [03-18 当地日期官文](https://developer.nvidia.com/blog/petabyte-scale-video-processing-with-nvidia-nemo-curator-on-nvidia-dgx-cloud/) 源 HTML 的 `article:published_time` 和 JSON-LD `datePublished` 同为 `2025-03-18T19:22:51+00:00`（北京 03-19 03:22:51）；当前 `dateModified` 是 `2025-03-20T17:07:03+00:00`。[03-19 17:01:27 UTC 的原文快照](https://web.archive.org/web/20250319170127id_/https://developer.nvidia.com/blog/petabyte-scale-video-processing-with-nvidia-nemo-curator-on-nvidia-dgx-cloud/)实际返回 HTTP 200、71,126 bytes；快照的 published/modified 均为 03-18 19:22 UTC（分钟精度），正文已有完整 Fig. 5 与 `~352 s → ~195 s` 一小时输入视频／GPU 的对照。因此不是 03-20 修订才出现；[同站首帖](https://forums.developer.nvidia.com/t/petabyte-scale-video-processing-with-nvidia-nemo-curator-on-nvidia-dgx-cloud/327517)只辅证官文上线，不能代替实验正文。
- 初期正文的 Figs. 1–2 有阶段之间经集群存储与在内存中流转之别，Fig. 5 显示不同资源阶段跨视频重叠；文章给的是这两套管线的联合对照，未给充分配平信息来拆分 I/O、流水重叠或 autoscaling 的单独收益。勿把 Fig. 6 的 89× 整栈口径或 Fig. 7 四节点 32 GPU 的 worker 忙碌比例挂到这一对照，也不等同 Video NeMo 的训练 loader／DiT 并行。
- **不新增 03/19 日报候选。** 该局部实测相对 01-07 具名官文确有额外证据，但公开落在北京 03-19，应只作为日报 03/20 的精确线索，若该日 owner 未处理，可对同家族的批／流测量作独立准入；不作为机制首发，不在本日评分或进 Books。未扩查其他 NVIDIA 项。

## 03/19 整日独立验收

复核者：Codex（本日非作者）

结论：未通过

复核范围为北京时间 2025-03-18（UTC 03-17 16:00 至 03-18 16:00，右端不含）。十四项证据与 Books 处置均通过；退回的是现稿来源表和最终投影，不需重审论文或重写书。

**同期原件与 Coverage**

- **Anthropic：三份后界原件通过。** [Research](https://web.archive.org/web/20250319161904id_/https://www.anthropic.com/research)实取 HTTP 200、解包 342,784 字节，最新可读 `publishedOn` 为 03-13 16:00 UTC 的 Auditing hidden objectives；[News](https://web.archive.org/web/20250319124635id_/https://www.anthropic.com/news)按实际卡及内嵌 `posts.publishedOn`，最新为 03-13 16:24 UTC 的 token-saving API，次为 03-06 17:02 UTC 的 Console；[Engineering](https://web.archive.org/web/20250319121522id_/https://www.anthropic.com/engineering)三张正文为 2025-01-06 SWE-bench、2024-12-19 Building effective agents、2024-09-19 Contextual Retrieval。News/Engineering 实档分别 538,799／229,652 解包字节，哈希与 DISCOVERY 相符，101,325／71,115 是传输字节。三快照均晚于收窗，在实际原目录看不到当窗项；不算 Featured、编辑时间或站外内容，不复用上轮现代网页。
- **Google：两份 Research Publications 首页复核，日级仍受阻。** [窗内](https://web.archive.org/web/20250318093740id_/https://research.google/pubs/)／[窗后](https://web.archive.org/web/20250320200151id_/https://research.google/pubs/)均实取 200，各解析出 15 个独立 publication href，仅 3 个重合；缓存哈希与 DISCOVERY 相符。33,523／34,888 为传输字节，实际 HTML 260,080／270,417 字节。窗内的 [Sufficient Context](https://arxiv.org/abs/2411.06037v1) 与窗后的 [BRIDGE](https://arxiv.org/abs/2502.00330v1)、[TokenFormer](https://arxiv.org/abs/2410.23168v1)、[Keep Guessing](https://arxiv.org/abs/2410.15466v1)、[SSDTrain](https://arxiv.org/abs/2408.10013v2) 都有在先正文，轮换不等于按发布日枚举。保留此前独立核过的 Google Research Blog 旧文排除、DeepMind News 夹窗及 30 卡 Publications p3 的精选范围（实际最早卡为 2024-10-17）；它们不能填 Research Publications 的日级缺口。
- **剩余覆盖核对。** §2 有 14 个每日 ID：7 行已检查、6 行受阻、1 行不适用。重新按 UTC 窗解析 OpenAI 1,434 条官方 RSS，确为 03-18 10:00Z EliseAI 与 00:00Z Business updates；核两条原文的既有排除。Meta p6–9、Qwen p3、Seed 两分页、Moonshot 博客和具名 release 只签原记录的范围；小米 MiMo 为窗后才有对应技术线。DeepSeek、智谱、百度、MiniMax 和暂停的混元各按 §5 隔离，不用辅助目录或仓库空列表代替同期常规入口。主审 arXiv 快照实数 881 New／81 Cross／655 Replacement，主题记录横跨训练/推理、数据/评价、通信与多模态 Agent；未把 1,617 条设为逐项审阅队列。

**候选、排除和实际书稿**

- 将 §3 十四个唯一版号逐一对应原榜 New、§4 实际段及本文件原独立回执：首五 #4/#10/#58/#90/#795，补读 #27/#42/#70，#532/#645，以及 #319/#489/#860/#880。均使用北京时间 03-18 的榜单归属，不用 arXiv 提交日替代，也不对未证更早的同族材料宣称全球首发。复读现稿与已签必要证据、反侧和处置，结算为 12 标准、2 深入，1 整合（reWordBench）、4 已有覆盖（Truth Decay、FlexWorld、DPO Survey、Semantic-Clipping）、9 仅报告。CNRPO 仅签防御性评估。NeMo 虽有标题投影问题，未缺正文证据。
- 分层排除复用已实读的 6 条 New：#3 范围外任务应用，#77 他稿比较混合，#167 既有方法综述，#183 像素关联不能外推世界状态，#458 专家全执行的直接反证，#502 单主体代理与有限对照；另核 OpenAI 两项、Meta 两项、Google Blog 一项。六个具名 Replacement 的原榜版本与本文件窄证据一致，Journey v1 已有拟采用的推导，不重开。#404 CAKE、DAPO 按日期／早稿可读性的保留处理，不混作贡献排除或零命中。这些是指定信号与代表样本，不是所有未入选条目的独立逐篇签收。
- 实读 Ch31「标量读出与胜率识别」第 489 行唯一 `SF-2025-ARXIV-2503-11751` 和两侧显式／隐式读出与 SMORM 多属性监督。与 v1 Eqs. 3–4/Table 5 和已签 POST 一致：同一评分器显式约束分差，而非同标签扩样；Safety 保留原题、跨变换汇总两侧绝对反退，原题、持出变体和下游分验。在内存去该段及后续空行（932 bytes），余文 SHA-256 仍为 `21efcd530e8db41dcfcb7a463bb9143253ef348cdd423c586f65e3afba9b6624`，等于写前值。实际唯一 Books 写入 POST 通过。

**终态与必须修正**

§5 隔离方向通过：Google、DeepSeek、智谱、百度、MiniMax 只由对应同期可读官方目录或具名原件重开，混元只能由用户恢复；DAPO 的 PDF 哈希复算相符，生成字段和首次已见正文之间跨北京日界，须能定日的同核早公开；CAKE 需可读精确早稿或可证的实质差分，不重试验证／403。所有这些均不用于正面证据、Books 或无遗漏断言。Curator 由已核初期快照和官件 UTC 字段跟踪至 03/20，不阻塞本窗。其余更早同族目录或作者线索只在确有可定日同核正文时重开，不改现有归属。

1. **§2 漏实际触发的 `SRC-OPENREVIEW`。** CAKE 精确早稿是必要证据，且论坛验证及公开 API 403 已发生，须以清单 Stable ID 单列「受阻」，引用 §5 CAKE 的早稿／作者差分和不重试边界。不能只在 §5 没收候选就省略已触发来源。
2. **§3/§4 最终投影未一致。** V3 实跑只报 `Training Video Foundation Models with NVIDIA NeMo`：§4 的 `Video NeMo` 须用与 §3 相同的标题、保同 URL。收尾时一并把 §4 reWordBench 的待定句换成已实际整合并通过 POST，四项「拟仅报告」改成已定处置。报告和书稿空白检查无输出；待作者改完只复核这些位置和重跑 V3，不重查上述已验部分。

## 03/19 整日最终签收

复核者：Codex（本日非作者）

结论：通过

仅回核上次整日验收退回的两处，前述未通过为整改前记录，以此签字为准。§2 已单列实际触发的 `SRC-OPENREVIEW` 为「受阻」，记录 CAKE 论坛验证及公开 API 403、不重试，并指到 §5 的精确早稿或作者实质差分重开条件。§3 与 §4 的 Video NeMo 标题、URL 已一致；§4 已明确 reWordBench 的 Ch31 实际整合及 POST，CNRPO（防御评估切片）、Logic-RAG、Wireless DMoE、MoManipVLA 已写为「仅报告」，不再待定。重跑 `python3 -B scripts/validate_research.py --report papers/2025/03/19/README.md`，1 份 V3 通过。

据本日上节已签证据与本次整改回核，接受北京时间 2025-03-18 的约定来源覆盖、代表排除和已隔离的外部界限、全部 14 项证据及 Books 处置（12 标准、2 深入；1 整合且实际 POST 通过、4 已有覆盖、9 仅报告）。§5 保留项不用于正面证据、Books 或无遗漏断言，仅按列明条件定点重开；Curator 是窗外线索，不阻塞本日。可由作者同步 §1/§5/§6 与完成状态。本次不改日报、Books 或 State，也未开始 03/20。
