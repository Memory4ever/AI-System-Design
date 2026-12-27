# 2023-05-31：首批 15 家族与六个修订的非作者复核

复核者：Popper，非 05-31 日报作者、非本日 Ch31/49 写稿人。窗口仅北京时间 2023-05-30（UTC `[2023-05-29T16:00:00Z, 2023-05-30T16:00:00Z)`）。这是分项采用证据，不代 Lovelace 日报 §6 的整日签收，也不代主协调负责的后 11 个 v1、其余新增候选及 DMPS/DSBM 两个另列修订。

## 实际范围与判定

读 [作者日报 §3–4](../../31/README.md#3-候选与判断)、[接任前准入](ADMISSION_INDEPENDENT.md)和[作者原始发现](DISCOVERY.md)，独立解析 [02:01:39Z 实体](https://web.archive.org/web/20230530020139id_/https://arxiv.org/list/cs/new)与 [15:10:14Z 实体](https://web.archive.org/web/20230530151014id_/http://arxiv.org/list/cs/new)缓存原文。两份的三栏日期都是 Tue 30 May，逐栏有序 ID 相同（555/64/420）：本票 15 个 v1 都在 New，六个版本家族都在 Replace。只按官方见榜证明当期 arXiv 事件，不用提交或 DataCite 登记推站外首发。15 篇读精确 v1 的方法和受采用的对照、指标及边界；六项只比较与本次采用有关的父子版本，不把列表总数当审阅量。未运行模型、代码或媒体；仅良性功能测试和聚合仿真读数，不采用风险题或复述触发材料。

**分项结论：15 项 v1 可采用；六个修订中四项按原受限命题通过，一项须换成真实差额后才可采用（Vcc），一项保留日期与技术实物、暂不签本窗新增采用（Composable Primitive Concepts）。** 05-31 作者与主协调须按下表处理两项例外后再汇总，候选事件日期不移动。

## 首批 v1

| 原件 | 实际证据与采用限定 |
| --- | --- |
| #552 [DPO v1](https://arxiv.org/pdf/2305.18290v1) | §§3–5/Eqs.3–7：固定参考受支持空间里的 KL 最优解可代入同题偏好差，划掉的是同题归一项和显式 RM/偏好训练时在线 rollout，非偏好数据、参考或训练支出。§6/Fig.2 的约 61/57 是策略采样温度 0 的摘要由 GPT-4 对参考摘要评分，建议把日报“温度 0 的 GPT-4 评估”改成“策略以温度 0 生成、由 GPT-4 评分”，温度不是评审调用设定。Table 1 才是 DPO 0.25 对 PPO 0 的人评 58%（两 GPT-4 口径 47/54）；单轮对话不能报同条件 PPO。实读 [Ch34](../../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略)已保参考支持与受限策略类的不同最优解，已有覆盖。 |
| #98 [MeZO v1](https://arxiv.org/pdf/2305.17333v1) | §2/Algo.1 在同一批用同一随机种子重建成对扰动，恢复后再原地更新，因此不存反传图或独立全尺寸梯度；两次前向、参数驻留与工作区仍要付。Figs.3–4 的 MultiRC 平均约 400 token、单 80GB A100 的 FT/Prefix/MeZO 上限 2.7/6.7/30B；8 卡 175B 标投影。Table 1 的 OPT-13B/1,000 样本 CB 是 67.9/83.9，Table 3 非可微目标可用但并非更强。实读 [Ch28](../../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算)已区分 optimizer 的种子/更新责任与执行方，含估计噪声、多前向、同步与一阶回退。 |
| #385 [LLM-QAT v1](https://arxiv.org/pdf/2305.17888v1) | §2/式 4 的自产序列给前缀，同前缀教师完整分布才是交叉熵监督；不要把生成 token 当硬标签。Table 1 的 W4/A8/KV4 均值 60.7/SmoothQuant 43.2/全精 66.2；Table 3 的 W4/A6 另行控制，策略 60.6/62.9/63.1，WikiText-2 的低域内 PPL 与 58.1 的常识均分同时成立。无低位硬件加速实测，四位激活仍缺证，不免生成、教师/学生前向训练与导出验证。 |
| #400 [FairEval v1](https://arxiv.org/pdf/2305.17926v1) | §§2–4/Tables 2–4：80 个具名回答对做换位对照，BPC 是把身份映射回来再合并评分；MEC 的模板/先证据和三链采样本身改变信号与成本。Table 4 对人工投票基准的 GPT-4 52.7/58.7/62.5 与 κ .24/.30/.37 对应 Ans-exp/MEC/MEC+BPC，不量事实正确、不把联合增益全归换位。 |
| #247 [Reward Collapse v1](https://arxiv.org/pdf/2305.17608v1) | §2.1/式 1–2 在相同候选数、完整比较、共享效用、分数有界且逐题可达到最优时，分布可同形而非每个候选得同分。§3/Figs.3–4 的 8,192/16、八候选是 DeBERTa V3 对词数代理的构造；按题类换目标改变分布，不认证真实偏好绝对尺度或 DPO/PPO 效果。 |
| #40 [GILL v1](https://arxiv.org/pdf/2305.17216v1) | §§3–5 将冻结 LM 读口映射给外部图像生成器，检索/生成选择独立。p8 **Table 1 VIST** 单/五 caption 的 0.581/0.592 与 0.612/0.598、五随机种子正确；后加历史图像的行不能当同输入。Table 2 是另一 VisDial，p9 Table 3 的 CC3M FID 是 15.31/13.94。上下文匹配、质量、路由和各阶段费用不相互代签。 |
| #58 [Lazy Learners v1](https://arxiv.org/pdf/2305.17256v1) | §§3–4/Tables 2–3 只核诊断意义。OPT-13B 在 SST-2 清洁基线 96.03，与构造反侧的下滑同存；改变示例文本的额外控制不是相同幅度退化，尺寸/任务交互也存在。可用来界定一般分类/抽取的回归，不输出触发示例或启用方式，不声称自然发生率。 |
| #156 [FISEdit v1](https://arxiv.org/pdf/2305.17423v1) | §3/Fig.2 的编辑区与历史特征复用是条件路径。§4.1/Table 2 的 768²、5% 编辑是 TITAN RTX 1.83→8.14 次/s（4.4×）、A100 PCIe 3.86→13.1（3.4×），摘要两者互换，以表为准。较大编辑/低分辨率及约 1 GB 每迭代额外存储是反侧；分离差异掩码、搬运及输出验收，速度只属 U-Net 迭代。 |
| #96 [AAR v1](https://arxiv.org/pdf/2305.17331v1) | §§3–5/Table 1/Fig.4 的来源 LM 读入偏好与人工正例共同训练检索器，再供未联合训练的目标读者。InstructGPT 175B 无检索→AAR-ANCE：MMLU 60.2→62.2、PopQA 34.7→52.0、STEM 65.7→62.0；更强的原 ANCE 参照另在附表，不是只换索引。训练、证据人口、搜索和消费 token 都要计。 |
| #169 [Tiny Subspaces v1](https://arxiv.org/pdf/2305.17446v1) | §§3–4/Table 1：同任务轨迹构造方向，BERT GLUE 82.13（全参）/72.54（随机）/81.21（实际轨迹空间），多数 32 维、MNLI 64。Fig.2 把跨任务源与目标分开，有退步；产轨迹、拟合和保存投影都付费，不是免费子空间或 LoRA 等价。 |
| #530 [Hallucinating References v1](https://arxiv.org/pdf/2305.18248v1) | §§3–4/Fig.5：200 个 ACM 子题各 5 个题名，搜索代理加 120 条人工核查；ChatGPT 独立会话字段一致性的 ROC AUC .782，相同评价人口的直接查询各是另一统计（DQ1 .540、DQ2 .610）。搜索匹配、重复请求及字段一致性不取代原出处。 |
| #84 [NeQA v1](https://arxiv.org/pdf/2305.17311v1) | §3.2/Fig.2 的平衡二选随机基线 50%，四家族有三家零样本反向，改 few-shot CoT 后还改变回答生成/提取。§4/Fig.4 分测问答能力与否定理解；曲线叠加是解释而不是同因素的规模识别，不能推广到所有理解任务。 |
| #487 [SelfAware v1](https://arxiv.org/pdf/2305.18153v1) | §§2–4/App.A.2 的可答对照约束一律拒答；SimCSE 阈值 .75 与 5 词滑窗测的是回答中不确定表述。GPT-4 及两名志愿者的评价均限 100 条规格，其余模型是全套；原文不支持把 GPT-4 与人工的采样集合必认作同一集合。保误拒、真值和校准分责。 |
| #138 [SwiftSage v1](https://arxiv.org/pdf/2305.17390v1) | §§3–4/Table 1/App.D 只核快速动作/按需慢计划和缓冲的消费分工，以及全基准聚合 84.68/36.43、附录 757.07/1971.03 token/action 的统计。后者不含快模型训练、环境费用或完整墙钟；并非等预算或另抽出来的“普通子集”实测。只报模拟器受测总体，不采用领域操作示例或现实执行。 |
| #63 [Honey v1](https://arxiv.org/pdf/2305.17266v1) | §§4–5/Figs.1、3 与 Table 3。约 2.2e15 是该窄 MLM 拟合的失配区，不是大型自回归阈值。两组 1.25M 各自按“过滤 GLUE，有预训/无预训”是 48.22/47.98、47.20/48.69，确与正文的全形状改善表述冲突，按表保留反侧；词表/架构/评测过滤都不外推。 |

## 六个 Replace 的关键差额

| 原件 | 判定 |
| --- | --- |
| #668 REx [v2](https://arxiv.org/pdf/2203.14645v2)→[v3](https://arxiv.org/pdf/2203.14645v3) | **通过。** v2 已有量化余量展开、BERT/视觉对照；v3 新 Table 3 是 OPT-13B W4/A16，SQuant 51.33→53.91、FP 54.61，PowerQuant 的 BoolQ 70.43→69.45。App.E/Tables 6–7 为归约运算开销估计，并非 OPT kernel 墙钟；额外余量不免费，不能报同字节或服务吞吐。 |
| #671 Concepts [v2](https://arxiv.org/pdf/2203.17271v2)→[v3](https://arxiv.org/pdf/2203.17271v3) | **确版差额已证，跨来源采用暂缓。** v2 已有人工原语干预，v3 App.A.5/Table A8 的 ViT-B/32 与 ViT-L/14-336px Test AUC@1（Prim 6.9/8.0、Partial 32.6/11.1）确是两份 arXiv PDF 的差额，不是参数量纯因果。然而 [05-28 OpenReview 论坛回放](https://web.archive.org/web/20230528031553id_/https://openreview.net/forum?id=YwNrPLjHSL)实体显示 Published/Last Modified 均 05-02，内嵌公开 note 的 `pdate=1683006554070`、`mdate=1683006554110`，指向固定 `ad208a50a9a436c444442d1dc384cbd48709f5a2.pdf`。可供检索的 [TMLR 官方正文](https://openreview.net/pdf?id=YwNrPLjHSL#page=21)同样有 A.5/A8 和上述精确数列；固定路径直取 403、05-28 回放该固定路径 404，另 [06-01 PDF回放](https://web.archive.org/web/20230601081142id_/https://openreview.net/pdf?id=YwNrPLjHSL)截断到 1 MiB，不用它补全历史版本。不把当前正文章节或印刷 04/2023 倒填发布日期；先隔离“本窗新采用”，只在取得 05-02 绑定稿的可读 A.5/A8 或明确版本关系后重开。若早稿已有该表，不重采；若无，方可采 arXiv 本期差额，不更改公告原日期。 |
| #738 VIMA [v1](https://arxiv.org/pdf/2210.03094v1)→[v2](https://arxiv.org/pdf/2210.03094v2) | **通过。** v1 已有原控制器、数据和 prompt 尺度；v2 App.E.3.3/Table 12 对普通仿真 L4 的 VIMA-Gato 预训/从头，10% 轨迹是 10.8/5.8、全量反向 12.2/13.5。E.5/Table 14 固定 200M 决策模型多一个干扰对象，L3 78.7→72.9、L4 48.6→47.8，不按单切片签泛化或实机安全。 |
| #804 Parsel [v2](https://arxiv.org/pdf/2212.10561v2)→[v3](https://arxiv.org/pdf/2212.10561v3) | **通过。** v2 已有分解及测试约束合成；v3 §3.1/Fig.5 增加普通 HumanEval 的 GPT-4 对照，按同一套生成测试选解 85.1/81.1，平均约 3.5 个分解各 8 个实现 vs 32 直接样本，生成、组合和执行费用未配平。pass@any 不是选中正确的概率，不读取利用或自动侵入题，不外推代码安全。 |
| #941 Vcc [v1](https://arxiv.org/pdf/2305.04241v1)→[v2](https://arxiv.org/pdf/2305.04241v2) | **改判：不通过现稿的“新增 MultiNews”；替换后通过。** v1 App.6.6/Table 4 与 v2 Table 7 的 MultiNews 全行结果一致，且 v1 已写 enc-dec 只压缩 encoder。真正新增的是 v2 §4/Table 1 的 **MRA Attention base 4K** 对照：HotpotQA MRA 203.5 ms、F1 77.0 vs Vcc base 114.6 ms、74.6；QuALITY 200.5 ms、38.7 vs 126.4 ms、39.6；WikiHop 199.2 ms、76.1 vs 108.0 ms、75.9。改 §3/4 为同 4K 单序列的新参照揭示速度/任务质量非共赢；保各模型训练预算与 A100/PyTorch 条件，旧 MultiNews 不计入差额、非线上解码；不重评分、不写 Books。 |
| #1014 Optimal Boundary Conditions [v1](https://arxiv.org/pdf/2305.15357v1)→[v2](https://arxiv.org/pdf/2305.15357v2) | **通过为证明修订记录，不采用理论结论。** 精确 diff 中 v2 App.A 给 A.1/A.3/A.7–A.9 加低清条件先验权重；A.3 转联合，A.4 借反向唯一性消条件。但固定噪声/条件的确定正向映射并不证明条件可逆，A.2 也已把近零异条件项视为零。原图像超分实验未新增且不补这两处假设，保论文的实验范围而不授最优性或书稿写入。 |

两处实际稿与 [Ch31/49 的独立写后回执](BOOKS_POST_INDEPENDENT.md)相符，各有唯一源标记。Ch31 保同题排序与跨题分布/尺度的分工，Ch49 保自产前缀与软目标以及格式复验，未发现需重开书稿的错述。本次只写此回执；报告、Books、共享进度均未修改。
