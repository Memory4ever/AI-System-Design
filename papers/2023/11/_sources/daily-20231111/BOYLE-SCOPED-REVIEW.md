# 2023-11-11 Daily | Boyle 局部复核

对象是[当日实际稿 §§3–5](../../11/README.md#3-候选与判断)及[后续八个具名主题点](DISCOVERY.md#后续八个具名主题点)。源窗为北京 `2023-11-10`，UTC `[2023-11-09 16:00, 2023-11-10 16:00)`。实解[同期原榜](raw/arxiv-cs-20231110152951.html.gz)，1,003,958 bytes，SHA-256 `cdc23ab15f1456297050002139fef280e31ca64cd3e6bf535b99d4fc29dc55ee`；512 个唯一 ID，三组同标 Fri, 10 Nov 23，276 New／40 Cross／196 Replace。只核下列具名范围，不签整日、其它入表项或来源覆盖。#52/#87 的日报成稿来自主线程，但我此前写过两项在 `DISCOVERY.md` 的主证据与拟准入，末节不算独立回执。

## #154 独立证据与 Ch20

- 原榜 **New #154** 对应 [arXiv v1](https://arxiv.org/abs/2311.05263v1)，11-10 是公告日，不拿 11-09 UTC 提交日归档。[OpenReview 同题 note](https://openreview.net/forum?id=qDUaH9xHVV)的[公开题名 API](https://api2.openreview.net/notes/search?term=Model-Based%20Minimum%20Bayes%20Risk%20Decoding%20for%20Text%20Generation&content=title&limit=15)实返 `readers=[everyone]`、`odate=1717693061799`（北京 `2024-06-07`）；[PMLR](https://proceedings.mlr.press/v235/jinnai24a.html)是 2024-07。旧 MBR 不算本窗首发；v1 §3 自述用模型概率给 beam 选出的参考加权已知，当前只收随机采样后这两种权重估计的比较。
- [v1 §§2.1、3–4，式 (5)–(8)、(10)–(12)](https://arxiv.org/pdf/2311.05263v1#page=3)，论文先给候选集及参考池，实务中可来自同批样本，但两者职责不同。对已见完整参考序列集合 `R`，经验法保留重复计数 `n(y)/N`；模型法每个唯一序列只贡献一次，以原序列概率 `P(y)/P(R)` 加权（需 `P(R)>0`）。支持之外仍为零；对同一组候选，归一因子恒定，所以式 (8) 可直接用未归一 `P(y)` 排序期望效用，不是按候选自身概率做 MAP。Table 2 为示意：原质量 0.3／0.1／0.1，经验为各 1/3，条件模型质量为 0.6／0.2／0.2。Thm 4.1 的方向是 `KL(q || P_model)`，只在同一受限支持上比较，不是对人类参考分布的保证，也不推出有限池效用单调改善。
- [v1 §5.1.1 Table 3](https://arxiv.org/pdf/2311.05263v1#page=6)确是 WMT’19 德→英、fairseq、温度 1.0 的 BLEU；名义 `|H|=16` 是采样数，不保证 16 个唯一参考。nucleus `p=0.9` 下 MBR→MBMBR 为 31.90→32.43，ancestral 为 27.75→27.43；不是 MBMBRL 行。§3 另有长度偏置，Table 3 不认证人评、同预算 Serving 或普遍加速。概率读取／累积、采样和成对评分需计账，不假设一定额外重跑模型。**准入及核心证据通过；建议作者把 §4 的「§§3–4 Eq. 2–6」校正为上述精确式号，并将 16 写成采样规模。**
- **Books：有窄差额，不是已有覆盖。** 实读 [Ch20 候选状态与计频筛支持](../../../../../books/part-02-model/20-sampling.md#从候选集合到选择状态)、[选择目标](../../../../../books/part-02-model/20-sampling.md#选择目标与选择后分布)、[预算小节及两侧正文](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算)：现有 NAR 段用伪参考的平均负 WER；ESD 段固定的是效用函数和同模型支持平均；后文改变的是扩池预算。三处都未在同一已见完整支持、候选集和效用不变时，比较经验频次与原序列概率的重归一。建议只在 `MODEL-SAMPLING` Ch20 的 NAR 段（当前第 751 行）之后接一小段，说明同一支持上的权重选择、未见质量与候选 MAP 区别，并保住真实任务反侧及全成本；不要另列 MBR 方法目录、宣布线上默认或重复 NAR／ESD。不写书，也未验任何实际写回。

## 三条早公示：隔离成立

按题名查询官方 OpenReview API，三条均实返 `readers=[everyone]`，当前 note 的 `mdate` 均晚于 11-10。逐 ID 的公开 `/pdf?id=` 与历史 `/notes/edits?noteId=` 分别均为 403，无可绑定当时的附件；已读当窗 arXiv 指定表，不以当前检索得到的会议稿回填。以下只确认早公示的身份和需比较的对象，不确认早稿有／没有同表，不用作本窗正面证据或 Books。

| 原榜 | 原件与定点重开 |
| --- | --- |
| #215 LLaVA-Plus | [OpenReview](https://openreview.net/forum?id=IB1HqbA2Pn) `odate=1697213872796`，北京 10-14；[v1 Table 5](https://arxiv.org/html/2311.05437v1#S4.T5)是四类工具辅助能力的离线评价，各类样本 10／12／12／10，不认证原生感知或执行安全。只在恢复 10-14 可读确版，或出现本窗可定日且独有的该评价配对时重开。 |
| #275 AA-Scaling | [OpenReview](https://openreview.net/forum?id=Y0AHNkVDeu) 实测 `odate=1698494383396`，北京 10-28；发现记录末三位可纠正，日界不变。[v1 Appendix B.2/Table 4](https://arxiv.org/pdf/2311.05610v1#page=15)是 LLaMA-13B／64 A100，表同时扫 checkpoint、kernel、microbatch 和并行布局；只回比能绑定早公开的同表，或本窗确证独有的匹配工况，不认全表为单变量。 |
| #276 Absolute Win | [OpenReview](https://openreview.net/forum?id=IPhm01y9a9) `odate=1697213872796`，北京 10-14；[v1 §3/Table 1](https://arxiv.org/html/2311.05613v1#S3.T1) Hiera-L/MAE 的 ImageNet-1k 两个分辨率，普通绝对嵌入 85.6→85.2，拆成全局与重复窗口 85.7→86.0。只回比能绑定早公开的同一表／确证独有本窗行，不将视觉位置插值跨写到文本长上下文。 |

## 代表排除：四项实核

- **#23、#118 维持排除。** [#23 §§4–5](https://arxiv.org/html/2311.04928v1#S5.SS2)的多轮指标用模拟参与方；人评 45 个有效回答分三组，均看同一合成会议的两个选项。先给局部偏好、再给全体偏好的问卷不等真实会议执行或可泛化的协调机制。[#118 v1](https://arxiv.org/abs/2311.05160v1)实际数据和目标是操作日志异常：冻结 PLM 与 token 级相似检索服务该应用，未提供基础模型 Serving 或通用模型监控接口。只核这两个排除理由。
- **#68 主机制与 Table 1 维持去重，但补充表不能直接判为已比。** [GCPR 9 月会期](https://www.dagm-gcpr.de/year/2023)的[会务编号 024](https://www.dagm-gcpr.de/year/2023/program/gcpr-articles)及[旧主文 Table 1](https://www.dagm-gcpr.de/fileadmin/dagm-gcpr/pictures/2023_Heidelberg/Paper_MainTrack/024.pdf#page=7)与 [arXiv v1 Table 1](https://arxiv.org/pdf/2311.05043v1#page=7)在 GQA-REX／VQA-X 的对应指标一致，作者[旧固定 README](https://github.com/ExplainableML/ZS-A2T/blob/22b2d654123969ccab853da50a85d0f68027fbc0/README.md)也只含机制、摘要和 Code coming soon，无补表。会务 16 页主文已明确引用 Supplement B/C，但该 PDF 不含附件；[arXiv Appendix B Table 6](https://arxiv.org/pdf/2311.05043v1#page=18)实见 GQA-REX 的 All／GT-conditioned／只取答对题 BLEU-4 为 10.2／11.0／12.0，第三列换了测量人口，VQA-X 的对应数为 8.5／8.3／8.5。正文已有本方法 7.2 s；Appendix C 多方法耗时有不同计时范围，不取为同条件速度证据。只保留 B 表的归属疑点：找到 9 月会务原补充件，或能证明这组协议是 11-10 独有的版本差分才重开，不重报主机制。
- **#183 的连接器排除成立，§5.1 Table 7 是不同命题。** [v1 §3.1](https://arxiv.org/html/2311.05348v1#S3.SS1)明引 LISA；不同模型的 Table 4 不隔离通用连接器收益。但 [v1 Table 7](https://arxiv.org/html/2311.05348v1#S5.T7)中 LoRA 的 DUT-OMRON cIoU，加 caption 数据在没有 salient 数据时（2→3）51.61→42.44，有该数据时（4→5）62.17→65.46；Full 同向。不把数据量、训练预算当已匹配，不据此归因连接器。这个反侧足以定点审「任务配比需共同回归」，不应用「无配对」抹去。作者[当前 README](https://github.com/OPPOMKLab/u-LLaVA#-news)把同一 arXiv 论文标为 `2023/10`；[仓库对象](https://api.github.com/repos/OPPOMKLab/u-LLaVA)创建于 12-21，截止源窗的 README 历史无记录。旧月份和当前固定 v1 不能彼此替代。建议只隔离 Table 7，待可定日期的同题旧稿或直接证明本窗新增的原件；若可采用，也只作 Ch23 共享配比的局部反例，不新增连接器通则。

#250 复用范围停止，不打开或复述受限内容；不计为已核全文。以上不外推其余 New／Cross／Replace 或机构切片。

## #52／#87：作者侧交叉检查，仍需另一位独立复核

- **#52** [v1 Table 1／§5.2–5.3](https://arxiv.org/html/2311.05014v1#S5.T1)确认 CEBaB 转换组中同架构 RoBERTa 的任务 macro-F1 为 82.64／79.29／81.91，不是准确率；概念 macro-F1 92.23／98.5 是后两组，六次独立运行均值。这是联合监督的局部结果，不认证原底座内部因果。[同作者固定旧树](https://github.com/Zhen-Tan-dmml/CBM_NLP/tree/682a83830d320f21f6e8e626c45383e2399b3972)的 Git 时钟落在 7 月，已含 `run_cebab/cbm_LLM_mix_joint.py` 和数据，README 只有标题，未见 Table 1 或固定跑分。Git 时间不证明当时公开权限；只把当窗准入限定为原榜 v1 已核表格，不说机制首次出现。[PAKDD 正式记录](https://pakdd2024.org/accepted-papers/)是 2024，不是该旧制品的公开时钟。
- **#87** [v1 §7.3/Table 4](https://arxiv.org/pdf/2311.05085v1#page=13)写明 1 次与 5 次复核的 CSQA 166／187（321 个原错项）、OBQA 102／110（155 个原错项），表中没有原答正确而拒绝解释的分母。Reviewer 是文中 GPT-3.5 `text-davinci-003`，两答不一致只隐藏解释、仍发原答；不能解读成修答案、拒答或解释忠实。[Ch66 实际放行段及相邻风险口径](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已有 score、校准、分母与产品动作分责，不需另立通则；[ACL 正式发表](https://aclanthology.org/2024.findings-acl.484/)是 2024-08。此处不签该项独立通过或本日报 §6。
