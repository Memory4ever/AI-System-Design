# 2023-06-07 Daily：#684／#1035／#1124 定点复核

复核者：Codex 本会话（先前参与来源发现，未撰写本次三项 §3/§4 最终证据段与处置；此次重取原件，不复核自己的来源账本）。

结论：**通过，仅限三项实际正文的归属、证据与采用决定。** #684 归当窗 v1、已有覆盖；#1035、#1124 均为实质纠错的 v2，不是首次公开、不重复评分、仅报告。复核不涵盖另外 21 项、机构覆盖、Books 写入或整日。

## 原榜及归属

重取 [2023-06-06 13:05:59Z 的 cs/new](https://web.archive.org/web/20230606130559id_/https://arxiv.org/list/cs/new) HTTP 200。目标为北京时间 06-06、UTC `[2023-06-05T16:00:00Z, 2023-06-06T16:00:00Z)`。按三个实际列表段复算 655 / 86 / 442，累计编号与精确 ID 如下；1,183 个唯一 ID 的有序「编号、Tab、ID、LF」SHA-256 为 `d8193471a6f2e979c7eb25e57d09132f1ecd974a0a112b9d73f76549511e93b0`。

| 榜位 | 当窗身份与早期版本 |
| --- | --- |
| Cross #684 `2306.02174` | [arXiv v1](https://arxiv.org/abs/2306.02174v1) 是唯一提交，主类 stat.ML，06-03 18:36:12Z 是提交不是发布。[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.02174) 由 `arxiv.content` 登记为 `findable`，`registered=2023-06-06T01:26:42.000Z`。Cross 原榜加登记支持首次 arXiv 公告落窗，不把登记秒称作公告时刻；不是另一次发布。[作者项目](https://zheng-dai.github.io/GenEns/)现链回同一 arXiv PDF，本次没有更早可定日的同版正文。 |
| Replace #1035 `2304.02721` | [官方版史](https://arxiv.org/abs/2304.02721v2)中 v2 提交 06-03 02:01:21Z，下一 v3 提交已在 06-12；本窗 Replace 绑定 v2。[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2304.02721)早在 04-07 00:47:58Z 已登记，v1 不挪入本窗。 |
| Replace #1124 `2305.16380` | [官方版史](https://arxiv.org/abs/2305.16380)中 v2 提交 06-04 04:24:01Z，下一 v3 提交 07-03；本窗 Replace 绑定 v2。[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.16380)早在 05-29 00:57:21Z 已登记，v1 不挪入本窗。 |

## 实际证据与改判

- **#684 TDA：** [v1 §2.2–2.4](https://arxiv.org/html/2306.02174v1#S2.SS2)的编码重叠、移除所有见过目标数据的 ensemble 成员，以及控制采样随机量，是同一个干预协议；没有删原单模型数据再等预算重训。[§3.1 / Figure 2](https://arxiv.org/html/2306.02174v1#S3.F2)是 7 模型的 MNIST ensemble，3,000 个原始输出、每个各 7 个类别消融反事实；CNN 判定 93%（消融预测类）与 43%（消融其他类）改变类别，后者不能排除只剩 4 个模型造成的混杂。[Figure 5](https://arxiv.org/html/2306.02174v1#S3.F5)的 Jacobian 测的是对同一消融反事实的近似，不是 Figure 2 人口的另一报告口径；[§4.1](https://arxiv.org/html/2306.02174v1#S4.SS1)的 10～50 倍仅是可能额外训练和采样资源，不是服务实测。[Ch27 实际相邻正文](../../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)已经分开目标行为、数据干预与匹配 reference，并明确近似和重训费用，支持「已有覆盖」；不采用生产遗忘或全分布保证。
- **#1035 Structured Pruning：** [v1 PDF 第 4 页](https://arxiv.org/pdf/2304.02721v1#page=4)长摘要侧写 QIWS 和 XSUM，[v2 同页](https://arxiv.org/pdf/2304.02721v2#page=4)改为 QIWS 和 CNNDM，短摘要侧仍是 XSUM。逐单元检查两版 Table 2、10、13、14、15（分别 36 / 60 / 44 / 44 / 44 单元）均一致；人口以[附录 Table 14](https://arxiv.org/html/2304.02721v2#A1.T14)的 CNNDM 17.55→21.15（+20.51%）与 [Table 15](https://arxiv.org/html/2304.02721v2#A1.T15)的 XSUM 11.09→16.34（+47.36%）为准。**保留原件内部冲突：**两版 [Table 2](https://arxiv.org/html/2304.02721v2#S3.T2)表题仍写 XSUM，而该表 R-2 行逐值与 CNNDM Table 14 一致，不能用 Table 2 表题给人群定名，也不据此改动其测时归属。[Table 10](https://arxiv.org/html/2304.02721v2#S4.T10)的 1/1 层相对 ROUGE-2 损失仍为 26.68%；A10、1024/256 和 batch 1/8/16 已在父版，v2 增的是选这三个档位的动机，不是新的测时或 SLO。这一改判影响比较对象，支持实质纠错／仅报告。
- **#1124 Scan and Snap：** [v1 PDF 第 6 页](https://arxiv.org/pdf/2305.16380v1#page=6)定理 2(b) 的陈述只写单一 common token；[v1 附录 C 的证明](https://arxiv.org/html/2305.16380v1#A3.p5.3)已用另一个 distinct token 的正归一分量排除共同 token 独占归一质量，父版 PDF 第 28 页亦读到这一条件。[v2 定理 2(b)](https://arxiv.org/html/2305.16380v2#Thmtheorem2)才把至少一个 `n ∈ ψ⁻¹(m)` 含 distinct token 写入陈述；[v2 附录 C](https://arxiv.org/html/2305.16380v2#A3.p5.3)沿用该严格性理由。没有这个前提时归一分量可为 1，证明不再给训练时间导数严格负。保留单层、合成条件分布、无位置编码、长序列极限、decoder 相对更快学习的假设；这是补足定理适用条件，不是新注意力机制或真实深层结论。

本次不签 Tutel 或 APA：在当日 §6 与 sidecars 未找到它们的非作者通过回执，现有证据是作者侧 §4／发现账本，不代独立审阅或主协调的 Books 判断。
