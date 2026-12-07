# 2024-02-07 Daily：作者补批准入

只检查北京时间 2024-02-06。题摘均取[当日 CS 官榜原件](https://web.archive.org/web/20240206054223id_/https://arxiv.org/list/cs/new)的具名项。New 按该榜公告作为 arXiv v1 公共日期；有更早同核心正文信号时另处理，不把新榜自动当渠道无关首发。以下是校准对象，非独立回执或正式审阅。

下文是当时的准入记录，保留原停点。末批确版差分、N821 的存储改判、N122 目录属性和 C977 的 PDF 身份以 [2026-12-04 续跑](DISCOVERY.md#末批来源与日期核查)为准；已投影项目的实际证据和 Books 处置在 [日报 §4](../../07/README.md#4-证据与知识整合)，本文件不代替局部回执或整日验收。

## A：训练、推理与检索

| 身份与拟审强度 | 原有约束 → 本文增量 → 要核的选择 |
| --- | --- |
| N195 [DEFT v1](https://arxiv.org/html/2402.01911v1)，标准 | 仅少参数更新不会自动降低 FFN 激活密度；额外密度目标与 PEFT 参数化分开，拟核同任务适配和激活目标对照，稀疏表示不自动给端到端收益。Ch30/Ch49 边界。 |
| N271 [Streaming Vector Search v1](https://arxiv.org/html/2402.02044v1)，深入 | 静态量化成功不覆盖有插删、分布漂移的索引；拟查 Turbo LVQ/多中心与普通 LVQ 在同召回、内存、维护操作及分布间的反侧。Ch76。 |
| N296 [GliDe/CaPE v1](https://arxiv.org/html/2402.02082v1)，深入 | 独立 draft 只能看自身层状态；target KV 可复用但必须隔离候选扩展与最终验证语义。核同 target、匹配的算法条件和墙钟，区分 draft 开销、被接受 token 与多候选验证成本。Ch48。 |
| N409 [Rectified Scaling Law v1](https://arxiv.org/html/2402.02314v1)，标准 | 用小预算外推微调可能落在幂律前阶段；用预学数据量等效量解释选择的错位，核真实选择与同训练目标的反侧，不把拟合参数当模型实际见过数据量。Ch7/Ch29。 |
| N413 [Instruction Subset Selection v1](https://arxiv.org/html/2402.02318v1)，标准 | 任务数不能替代选择集多样性；用归一梯度表征与 DPP 衡量、择样，拟核同预算的随机/质量与性能控制及取梯度成本。Ch27。 |
| N434 [Riemannian Preconditioned LoRA v1](https://arxiv.org/html/2402.02347v1)，深入 | 同一低秩增量的两因子可重标度却改变优化几何；rank 维预条件器有不同的优化/状态费用。区分两层 ReLU 的条件数结论与大模型有限实验，拟核 rank、学习率及开销控制。Ch30。 |
| N442 [Pruner v1](https://arxiv.org/html/2402.02361v1)，标准 | 全新硬件重搜昂贵；把静态硬件约束剪枝与模式感知代价预测、跨平台迁移分开，核调优预算、对手、核性能及迁移制备费用，不升格为服务加速。Ch49/编译轴。 |
| N490 [LQER v1](https://arxiv.org/html/2402.02446v1)，深入 | W4A8 的误差修复可用低秩支路而非稀疏高精权重的任意寻址；核质量、低秩执行和硬件资源的测量/估算区分。Ch49。 |
| N648 [KIVI v1](https://arxiv.org/html/2402.02750v1)，深入 | K/V 异常值轴不同；分开 K 按 channel、V 按 token 的尺度与仍保留的全精度尾段。核同模型的位宽/粒度反侧、缓存批量与质量，不等价于所有上下文或固定 batch 加速。Ch45/49。 |
| N684 [Shortened LLaMA v1](https://arxiv.org/html/2402.02834v1)，标准 | 减深度会去掉整个块及其 KV，减宽度不一定同样省执行；拟核相近体量、质量、适配训练和小 batch 下的设备条件，不把单负载结果升格为普遍优先减层。Ch49/Ch54。 |
| N127 [When Benchmarks are Targets v1](https://arxiv.org/html/2402.01781v1)，标准 | 题内选项重排之外，评估器和答案抽取改变跨模型排名；核同题同模型、排序统计和输入/计分扰动独立性，不重报单一 MMLU 重排。Ch66。 |
| N279 [Variance Alignment Score v1](https://arxiv.org/html/2402.02055v1)，标准 | 单样本 CLIP 相似度不约束群体覆盖；引入目标跨协方差得分和质量联合筛选，拟核数据份额、目标分布来源、基线及特征成本。Ch27。 |
| N444 [Developmental Landscape of ICL v1](https://arxiv.org/html/2402.02364v1)，深入 | 末点 ICL 分数不说明机制出现过程；用总体 loss 局部几何与函数空间断点、结合行为观测比较发展阶段。拟核实际模型规模、可重复范围及因果限度。Ch8。 |
| N653 [GenRT v1](https://arxiv.org/html/2402.02764v1)，标准；同题会务日期先核 | 固定 top-k 或先排序再截断不共享列表误差；联合估计相关性和停取位置，拟核同检索文档、阅读器、端到端 QA 与长度成本。榜明示 WWW 2024，未确认更早公开正文前不标正式当窗。Ch76。 |
| N845 [C-RAG v1](https://arxiv.org/html/2402.03181v1)，深入 | 有检索上下文不直接承诺生成风险；把验证集风险与实际查询人口、置信界及分布偏移条件绑定。核相同风险函数、可交换/偏移假设及代价，不推广到任意任务与线上事实正确性。Ch66/Ch76。 |

## B：多模态、评价与 Agent

| 身份与拟审强度 | 原有约束 → 本文增量 → 要核的选择 |
| --- | --- |
| N138 [TQSGD v1 附录 VII-D／图 5](https://arxiv.org/html/2402.01798v1#S7.SS4)，只审新增 | 与既有 [2402.01160v1](https://arxiv.org/html/2402.01160v1#S3) 的截断/非均匀梯度量化保留同一主线。新的两区间近似将有限量化级分配给两个范围并联合选分界及截断，附录 Theorem 3 给幂律与平滑目标下的界；拟核与均匀和完整非均匀方案的强弱、是否有双区间单列实测。作者名单并非完全相同，不把两 ID 当逐字重复，也不重收旧贡献。 |
| N157 [ReSLM v1](https://arxiv.org/abs/2402.01828v1)，标准 | 先做通用 ASR 会一次性决定同音实体；音频直接召回文本实体再与语音状态生成同用，拟核同语音底座、词表与不依赖 oracle 的 JGA/WER 反侧。Ch23/Ch76。 |
| N268 [EffiBench v1](https://arxiv.org/abs/2402.02037v1)，标准；仅普通算法题聚合 | 正确函数不等于可接受运行成本；将过关的普通算法解与同题人写参考的执行时空分开，拟核相同约束及存活分母，区分安全的算法效率数据与任意程序执行。Ch66。 |
| N277 [Affordable Generative Agents v1](https://arxiv.org/abs/2402.02053v1)，标准；仅封闭模拟 | 高重复度环境动作不一定需要逐步问 LLM；缓存/学得的动作策略和压缩交谈上下文分别处理，拟核同样模拟规模的成本与行为多样性反侧，不外推至真实执行。Ch81。 |
| N354 [VLGuard v1](https://arxiv.org/abs/2402.02207v1)，防御专项 | 冻结/保留底座名义不保证跨模态适配后原拒绝行为仍在；仅核普通帮助度和风险拒绝聚合分开测及测试人口边界。不展开违规实例、绕过手段、攻击评估方法或可转用训练细节。Ch66/Ch72。 |
| N595 [Promptable Representations v1](https://arxiv.org/abs/2402.02651v1)，标准 | 通用冻结视觉 embedding 不一定给任务相关证据；文字条件改变读取出的感知特征，再由 RL policy 决定动作。核同策略、通用/领域编码与仿真控制成本，不把识别当动作或现实执行。Ch26。 |
| N700 [ICL Two Towers v1](https://arxiv.org/abs/2402.02872v1)，标准 | “头有用”不等于 Q/K 相似选示例与 V/O 传标签共同被验证；拟核实际干预和投影证据，以及顺序/类别失衡的边界。Ch8。 |
| N762 [UniMem/UniMix v1](https://arxiv.org/abs/2402.03009v1)，标准 | 仅统一长上下文名词本来不足；本文另组合可检索历史与记忆接口。拟核 UniMix 相比于最强各组件的同上下文 PPL/资源对照，不把统一框架本身计作贡献。Ch22。 |
| N831 [Video-LaVIT v1](https://arxiv.org/html/2402.03161v1)，深入 | 每帧都占视觉 token 时动态与外观开销耦合；关键帧外观与动作 token 分开，再验连续解码的额外成本及理解/生成指标反侧。Ch23。 |
| N851 [MHaluBench/UNIHD v1](https://arxiv.org/abs/2402.03190v1)，标准；只取普通事实核验 | 单一判别器对所见对象与域外事实不是同一能力；可读的证据类型与工具消融共同核查，区分检测正确、答案原本正确与用户可解释性。Ch66。 |
| N856 [DSG v1](https://arxiv.org/abs/2402.03201v1)，深入 | 条件 guidance 可能需要缩步保图像质量；原文用近似球壳约束处理步长和偏离。只拟核普通图像的统计假设、质量/条件服从和采样预算反侧。Ch24。 |
| N861 [BGE-M3 v1](https://arxiv.org/html/2402.03216v1)，深入；分开旧制品 | 单一 dense 评分不能涵盖 sparse 和多向量表示；联合训练及多 scoring head 互蒸馏有同语料对照。早期权重不替代正文日期；[作者模型卡](https://huggingface.co/BAAI/bge-m3#news)另称 02-06 开放 MLDR，按论文、旧权重、新数据三个事件区分；提议同家族计一次、分别核实际时间与增量。Ch76。 |
| N887 [Uncertainty of Thoughts v1](https://arxiv.org/abs/2402.03271v1)，标准；仅普通 20 Questions | 缺证据的推理不能只产答案；在有限问答游戏中以不确定性来选择询问，核反馈预算、模拟成本和同目标对照，不采纳医疗或其它高风险流程。Ch79。 |
| N898 [InstanceDiffusion v1](https://arxiv.org/abs/2402.03290v1)，标准；仅普通物体聚合 | 整图文本控制不等实例位置和实例词语有效；核点/框/掩码的不同信息量、同对象对齐和画质指标，不涉及身份、生物特征或现实操作。Ch24。 |
| N907 [Diffusion Representations v1](https://arxiv.org/abs/2402.03305v1)，标准 | 可组合的输出不保证内部表征按因素分解；2D 高斯合成域里阶段和长尾频率不均衡仍见坐标耦合，拟核模型/合成反侧，不把探针相关性外推真实数据。Ch5/Ch24。 |

## 具名排除及早稿

- [N821 KEN v1](https://arxiv.org/abs/2402.03142v1) 完整摘要说把未选的参数恢复到预训练值、只存 adapt 子网；不是把权重删成零或确认端到端 HBM 加速。拟定点区分存储补丁与运行期结构/基底加载；尚未以稀疏推理立项。
- [N374](https://arxiv.org/abs/2402.02242v1) 视觉 PEFT 调查按摘要分类与基准表现总结，未见改变训练系统选择的新控制；[C943](https://arxiv.org/abs/2402.02279v1) 的 bosonic 量子计算编译不是当前大模型 kernel 或运行时；精确发表日不影响这两项范围排除。
- [Self-Discover](https://deepmind.google/research/publications/64816/) 的作者目录标 02-06 但只指 [arXiv 2402.03620](https://arxiv.org/abs/2402.03620v1)；在 02-06 的 1,482 榜条中无此 ID，[02-07 原榜](https://web.archive.org/web/20240207060336id_/https://arxiv.org/list/cs/new#item136)的 New #136 才有同核心全文。没有额外当窗作者正文，不收为当窗论文；仅发现可日期化且不同于目录摘要的作者正文才定点重开。
- BlackMamba 另找到 [Zyphra 02-06 发布公告](https://zyphra.webflow.io/post/zyphra-open-sources-blackmamba-a-novel-architecture-that-combines-the-mamba-ssm-with-moe-to-obtain-the-benefits-of-both)与[作者正文资产](https://static1.squarespace.com/static/658ded386c43c219ee47caba/t/65bd73200920d050ccbac40c/1706914594353/blackMamba.pdf)；公告为作者页面显示日，非附 UTC 时间，arXiv v1 的 02-06 原榜不变。PDF 同名同作者、明确描述 SSM + MoE，路径中的数字若解释为 epoch 毫秒为 02-02 22:56:34.353Z，但不是首次公开字段。02-02 权重记录同样不确认全文日期。请独立核两个不同事件边界；不以 CDN 现在可读推断历史首发。
- OpenMoE 作者当前 [README](https://github.com/XueFuzhao/OpenMoE/blob/main/README.md) 自述 2024-01 论文放出，[作者报告记录](https://xuefuzhao.github.io/talks/)也有 01 月同名报告。需要可定日的当时正文或固定发布本以比较题摘中的三项 routing 结论；历史 README commits API 返回 403，停止该入口，不用现在的版本或会务日期改候选日。

## R：已对读的实质修订

官榜 Replace 给家族而不带版本号；对照各 arXiv 提交历史中本轮版本、上一精确版本和较晚修订，不用当前 latest 替代。同窗修订不重评旧机制。以下请求独立校准。

| 榜号与原件 | 本窗差额及最低限制 |
| --- | --- |
| R1170 UniAP [v1 附录 D](https://arxiv.org/html/2307.16375v1#A4) → [v2 附录 E](https://arxiv.org/html/2307.16375v2#A5) | 2 节点 BERT-Huge 的 12 层 DP、尾 4 层 FSDP 与组内 TP 的具体映射已在 v1。v2 给同台架 MFU 对照：UniAP/Galvatron/Alpa 23.6/13.7/19.6%，拟核该算例的选型和 MFU 口径，不能当统一网络条件的普遍增益。 |
| R1256 Reward Model Divergence [v2](https://arxiv.org/html/2310.08164v2) → [v3 表 5](https://arxiv.org/html/2310.08164v3#S5.T5) | v2 已有稀疏特征提取与重建消融；v3 新增对恢复奖励相关特征的局部干预，Pythia-70m/160m 平均 reward 下移，GPT-Neo-125m 不变。拟核奖励 proxy、采样和有效反证，不把特征相关当作完整奖励因果解释。 |
| R1311 HexGen [v1 §4、§5](https://arxiv.org/html/2311.11514v1#S4) → [v2 §3.1、图 1](https://arxiv.org/html/2311.11514v2#S3.F1) | 非对称 TP/PP、leader 及全/半价 SLO 结果不是新增。v2 新增 Llama-2 70B 的三种 GPU 组合、128 入/64 出，显式展示纯/对称切分的显存可行性反侧和非对称策略；拟核各种设置及单负载成本，不把 SLO 中的旧数字当差额。 |
| R1391 LoMA [v1 表 1](https://arxiv.org/html/2401.09486v1#S4.T1) → [v2 图 2、表 1](https://arxiv.org/html/2401.09486v2#S4.T1) | GSM8K 整区/逐词准确的同列数字两版一致，严格无损仍不成立。拟只核 v2 新图中的实际单步时延曲线和新表中的 FLOPs/KV 模型量，区分短输入反侧、重复训练代价和端到端保证。 |
| R1405 Lumiere [v1 §3](https://arxiv.org/html/2401.12945v1#S3) → [v2 附录 B/C](https://arxiv.org/html/2401.12945v2#A2) | STUNet、基于时窗的 SSR 与用户评价不是新机制。v2 新增时间降/升采样近恒等初始化对随机初始化的 UCF101 训练消融，以及相邻窗口重叠对高分辨率接缝的对比；核有限训练设置及视觉证据，不能等同普适用户偏好。 |
| R1428 MoE-LLaVA [v1 附录 B](https://arxiv.org/html/2401.15947v1#A2) → [v2 表 11](https://arxiv.org/html/2401.15947v2#A2.T11) | 不重报三阶段 expert 初始化路线。新对照锁定配置比较容量 1.0/1.5、训练拥塞时丢 token 与各评价分项（不是每项同增）；另核是否有吞吐或 token drop 实测，不从平均质量反推成本。 |

版本差额的代表排除：R1117 Test-Time Training [v2 表 1、分半及成本](https://arxiv.org/html/2305.18466v2#S4)与 [v3](https://arxiv.org/html/2305.18466v3#S5)对照，分半防重叠与按邻居计时均已存在，表行数值未见实质变化，只见编排/列标签澄清；R1294 CogVLM 的[旧表 10](https://arxiv.org/html/2311.03079v1#A3.T10)与[新表 8](https://arxiv.org/html/2311.03079v2#A3.T8)计算列一致，不能当新增计算性价比；R1333 CompWoB 的[v1 图 8](https://arxiv.org/html/2311.18751v1#A10.F8)已含逐模型复杂度分析，[v2 图 8](https://arxiv.org/html/2311.18751v2#A11.F8)同证据，新增示例说明未改变部署/评价结论，不抽取操作轨迹；R1464 压缩评估的 [v1](https://arxiv.org/html/2402.00861v1#S5.T3) / [v2](https://arxiv.org/html/2402.00861v2#S5.T3) 表 3 数值相同，新表题补明两个日期集合，不能当新增评测。R1374 编辑影响的原稿已有编辑顺序和 batch 主对照；另核 v2 的 LLaMA-2 新主图是否足以修改边界，未作为本批正式候选。

## C：原榜 Cross 与按需日期

以下 Cross 条目的主类不在 CS，分别核 v1 提交、当日 CS Cross 身份及 [arXiv 公告规则](https://info.arxiv.org/help/availability.html)。这些提交都在 UTC 02-02 周五 19:00 截止之后、02-05 周一 19:00 前；纽约标准时的周一 20:00 对应北京时间 02-06 09:00（UTC 01:00），为最早名义公告界。以下同一 DOI 的 `registered` 均为 `arxiv.content/findable`，作为公告上界，联合区间全在北京时间 02-06；不是实际公开秒或全渠道首发。

| 身份和时间 | 有界准入提议 |
| --- | --- |
| C946 [v1](https://arxiv.org/abs/2402.02302v1)，02-03 23:54:03Z 提交，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.02302) 02-06 03:05:42Z 登记 | eess.AS。用音频离散单位分布筛补训供体，拟核固定总语音预算、同底座、语料距离与错误率反侧，不把语系名称当充分条件。榜示 SIGTYP 2024 录用，会议接受不等早版全文，候选的实际全球首发仍按具名发布线索核。Ch23/Ch27。 |
| C977 [v1](https://arxiv.org/abs/2402.02952v1)，02-05 12:31:18Z 提交，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.02952) 02-06 03:21:24Z 登记 | stat.ML。确定性 softmax mixture 的回归可识别性，不只是 MoE 标签；非多项式强可识别专家与多项式在过拟合混合下的估计速率不同。只核假设、估计对象与失效条件，不外推 sparse Top-k LLM 路由和负载。Ch21。 |
| C979 [v1](https://arxiv.org/abs/2402.02969v1)，02-05 12:47:19Z 提交，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.02969) 02-06 03:21:49Z 登记 | stat.ML。随机特征下单位置扰动的灵敏度随长度降低，而 softmax 随机注意力存在大扰动方向，拟核存在性、概率/尺度条件及 BERT embeddings 实验区别；不授普通语言中所有稀有事实可读。Ch14/Ch22。 |

- N653 GenRT 的精确 WWW 论文 [出版方 Crossref 记录](https://api.crossref.org/works/10.1145/3589334.3645336)同名同作者、出版字段 2024-05-13；目前无已见的更早 WWW 正文，更晚出版不能独证没有早稿。02-06 New 已证 arXiv 正文存在，具名“accepted”信号现在可与更晚的出版区分，请独立决定是否关闭首公开；尚未进入正文候选。
- N476 Uni-RLHF 的[作者项目](https://uni-rlhf.github.io/)同时链 [arXiv v1](https://arxiv.org/abs/2402.02423v1)与 [ICLR 对象 WesY0H9ghM](https://openreview.net/forum?id=WesY0H9ghM)。该论坛实际跳验证页，停止，不重试、不换受限路径；只有合法带日期的作者预稿或固定公开版本历史才用于确认更早同核心正文，当前不列本窗正面证据。作者项目与“ICLR 2024”徽标不是公开日志。
- N861 同家族的 MLDR：作者卡标 02-06，官方 [HF Dataset 对象](https://huggingface.co/api/datasets/Shitao/MLDR) `createdAt=02-02T06:32:59Z`、`lastModified=02-06T08:44:31Z`，与[固定树](https://huggingface.co/api/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a)的 13 语言目录、qrels、README 一致。仅提议系列公开说明+已核制品身份，不把 creation、上传或修订字段称具体首次可下载时刻，不重报旧权重。
- Cross 代表排除：C943 是量子编译；C985 的人类实验和网格按键映射不建立基础模型/VLA 训练或具身闭环的新机制。C945 是非线性系统一般控制，不因标题用 diffusion 自动成为世界模型条目。只定点定位，未逐篇核这些范围外项的日期。敏感榜条只做范围或防御性聚合判断，不追操作实现。
