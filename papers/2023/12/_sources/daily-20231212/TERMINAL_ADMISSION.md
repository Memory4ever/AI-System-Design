# 2023-12-12：原榜有界补筛送审

BJT 2023-12-11。实际复取[右界前 15:59:54Z `id_`](https://web.archive.org/web/20231211155954id_/https://arxiv.org/list/cs/new) 200、1,016,116 bytes，SHA-256 `74e8289fa3b34b9b9d292b2855b67175da0ae4b8fc8fd9d9989695a2432fa25c`；早档这一轮 `id_` 429，但 `if_` 实取 200 并看到对应序号，作者及独立前次已有两份存档。只复取具名位置、生成/视觉接口/模型工件主题及安全修订，不把全 511 条当队列。[已验六篇和三修订](CALIBRATION_LATE_PAPERS.md)不重做。

| 精确 ID | 拟准入 / 需要校准的窄判断 |
| --- | --- |
| N103 [RL Dreams v1](https://arxiv.org/abs/2312.04806v1) | `2+1+2=5`，Ch24。把美学评分放进原 2D SDS 反馈，与更新条件先验的另一方案不同。核 DDPO 增加的训练与同预算 SDS 对照，区分代理美学、人评和三维几何。 |
| N119 [HuRef v1](https://arxiv.org/abs/2312.04828v1) | `2+1+2=5`，仅防御性模型来源审计。把行为相似与底座身份判定分开，核实同系/异系对照与边界；不记录逃避、构造或削弱检测的方法，不称给定一致性证明归属/授权。 |
| N125 [Localized Symbolic Knowledge Distillation v1](https://arxiv.org/abs/2312.04837v1) | 候选 Ch23，`2+2+2=6`。区域作为输入，另有全局与局部描述生成、质量过滤；受限比较相对把表达文字送模型的间接方式。已见[同核心 NeurIPS 会刊](https://proceedings.neurips.cc/paper_files/paper/2023/hash/257be12f31dfa7cc158dda99822c6fd1-Abstract-Conference.html)，先定点查同期 OpenReview 公共 PDF/具体场次，不默认当天首发；确无可判较早同核心时才按这次实榜的版本证据进入。 |
| N146 [MVDD v1](https://arxiv.org/abs/2312.04875v1) | `2+2+2=6`，Ch24。用有限相邻视图几何读边与逐步深度融合改善一致，须与独立深度图生成和后续网格重建分别对照；不从点云密度推拓扑正确。 |
| N190 [Customizing Motion v1](https://arxiv.org/abs/2312.04966v1) | `2+2+2=6`，Ch24。把视频样例运动绑定文本条件，并改变空间/时序适配来压制外观过拟合；限合成对照、动作与外观分量，不给个人模仿、真实动作或已执行控制结论。[作者现项目](https://joaanna.github.io/customizing_motion/)已换后续题名，不拿后披露数据倒填。 |
| N289 [KBFormer v1](https://arxiv.org/abs/2312.05253v1) | `2+1+2=5`，Ch24。混合连续/离散扩散用于层级不同字段，拟查相同表格/非领域任务中比成熟混合渠道多出的层级条件与读出边界，不纳科学应用。 |

代表边界：N46 是合成器音色检索的定制工作流，缺通用模型贡献；N104 旧知识拼接用于翻译，未见可转移条件；X305 医学 MRI 不进项目主线。R433 只确认确版身份/风险评估分层，不读或采用攻击做法。R435 [2309.14348 版本记录](https://arxiv.org/abs/2309.14348)的当窗子版为 v2（不是 2024 年 v3），后续只比较安全的防御性评估边界与原有机制，弃任何非防御细节；不因精确修订候选数有余量而纳入。机构外部保留见 [当窗补核](DISCOVERY.md#当窗机构复取与隔离边界)。

## 两处定点核验追加

- N125 [正式议程 Poster 4](https://neurips.cc/Conferences/2023/Schedule?showParentSession=74072)实际定位 12-13 17:00～19:00 CST，即 BJT 12-14 07:00～09:00，晚于本窗；[OpenReview `V5eG47pyVl` 正文](https://openreview.net/pdf?id=V5eG47pyVl)直取 403，PDF/论坛 10-01～12-11 exact CDX 均 200 `[]`。现有会刊不单独给更早公开日，场次也不是正文首发。本次可独立判断的是 arXiv v1 已见时点评价，若找到窗前同核心正文再重开去重。
- **R435 防御成本的确版差额**：[v1](https://arxiv.org/pdf/2309.14348v1) 16 页与 [v2](https://arxiv.org/pdf/2309.14348v2) 18 页实际取得。旧 §4.5 已讨论计算支出；v2 Appendix H 新报两种 7B、RTX A6000、150 条受控评估中，Vicuna-7B-chat-HF 普通推理每条平均 20.97 秒，防御另加 3.93 秒，完整计算对照另加 9.26 秒；Guanaco-7B-HF 三数 30.36/+3.76/+12.84。报告应严格区分普通基线、增量支出与另一防御预算，不写配方、绕过、诱发输入、成功率或复现路径。拟作重要修订、只报告 Ch66 防御时延的单卡有限反侧，不把均值转成生产性能或安全保证。现等独立校准该增量。

## Cross 定点终处置

- **X291 `2312.04601`，代表同家族排除。** 真实右缘榜确认位置与身份；[IBM 机构条目](https://research.ibm.com/publications/estimating-frechet-bounds-for-validating-programmatic-weak-supervision)明确为 NeurIPS workshop，同题、同组、12-10 日期标签（无时区，不能证明 BJT 窗前的精确时钟）。[OpenReview 公开可读的 accepted PDF](https://openreview.net/pdf/e3c7f5d2e93b58dd8d271ca27a7522cffc9f4202.pdf#page=1)标同一个 Optimal Transport and Machine Learning Workshop；对比[精确 arXiv v1](https://arxiv.org/pdf/2312.04601v1)实取 200、30 页，首页也标此会，正文是固定 `P(X,Z)`/`P(Y,Z)` 求上下界、有限标签模型假设、同 T1 的 multinomial Wrench cases 与 T2 模型选择对照（如 agnews 0.80 同列）。未见 Cross 可独立重收的结果。同 OpenReview query URL 当前会 403，使用可读版本不宣称旧快照逐字同一；不因论文再次分发而额外计一候选，也不把后续正式稿倒填。只凭明确的新机制/新比较才重开。
- **X300 `2312.04739`，理论范围代表排除。** [确版 PDF](https://arxiv.org/pdf/2312.04739v1)实取 200、20 页。[§§3–4](https://arxiv.org/html/2312.04739v1#S4)用同一配置流形的坐标变换与梯度流定义 naturality，Adam 的梯度重缩放不是训练轨迹的坐标等变，Fisher 逆与广义 Gauss–Newton 的正例在小步长/光滑及非奇异条件下讨论。已有 [Martens 综述](https://www.jmlr.org/papers/v21/17-678.html)覆盖自然梯度的步长与坐标限界，[Ch4](../../../../../books/part-01-worldview/04-why-models-learn.md)已分相同函数和不同坐标训练轨迹。新增的是统一的理论表述和连续方程；[§5](https://arxiv.org/html/2312.04739v1#S5)明确把非可逆投影如何保训练流留为后续，没有得出非同构网络可比较的定理、有限步等变实现或实际训练决策的对照。保这一不适用边界，不以题名判纯范围外，也不当存在性/算力证据。
