# 2023-12-12：末轮补筛独立准入校准

校准者：Goodall（非该日报作者）。仅校准 [作者末轮候选和代表边界](TERMINAL_ADMISSION.md)，不重做先前六篇、三项 Replace 或 Books，不代 §6。北京时间来源日 12-11，UTC `[2023-12-10T16:00:00Z, 2023-12-11T16:00:00Z)`。

## 公告与准入

[早榜 04:59:47Z](https://web.archive.org/web/20231211045947id_/https://arxiv.org/list/cs/new)已留的真实 HTML 中重新定位六个 New 序号与 ID，不把总页当审阅范围；独立逐条 DataCite 实得下列 12-11 UTC 登记，状态均为 findable，N125 另复关系字段 `arxiv.content`。登记是阳性对照，主证是当期实榜。N190 v1 的投稿字段为 12-07 18:59:03Z、早于周四常规截止，不按常规推为已经公开：12-08 [04:48:49Z](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new)和 [15:58:41Z](https://web.archive.org/web/20231208155841id_/https://arxiv.org/list/cs/new)两份实际 Fri 原榜的条目全栏均没有该 ID，12-11 确有 New #190 及登记。只认本次 arXiv 公告，不宣称站外首次公开。

| 位置与登记 | 独立结论 |
| --- | --- |
| N103 RL Dreams｜[02:21:43](https://api.datacite.org/dois/10.48550/arXiv.2312.04806) | **准入，标准。** 既有二维 DDPO 美学信号，本文考察它如何介入基于 2D 先验与多视角渲染的 **3D SDS**；不能把直接美学指导和另行策略更新二维先验混成一次变更。审阅须区分额外训练、代理评分和多视角／几何验收，不由图样或评分授权几何改善。 |
| N119 HuRef｜[02:22:15](https://api.datacite.org/dois/10.48550/arXiv.2312.04828) | **仅防御评价边界准入，标准。** 来源一致性信号和行为相似是不同的判断，要求同家族／异家族以及可用制品范围；不据分组成功宣称归属、恶意或授权，不读写或采用可操作的规避与构造。仅保防御报告，不增 Books。 |
| N125 LSKD｜[02:22:27](https://api.datacite.org/dois/10.48550/arXiv.2312.04837) | **排除为已披露核心的再归档，不重评。** 微软作者机构页有早期发布日期且当前具体原件与会刊、v1 的主文相符；单独比 12 月补充并未发现可采净增量。见下节，保留精确早稿附件的可见时钟限制。 |
| N146 MVDD｜[02:23:23](https://api.datacite.org/dois/10.48550/arXiv.2312.04875) | **准入，标准。** [v1 §§3.1/3.3, T6](https://arxiv.org/html/2312.04875v1#S3)把来自其它相机的读操作限定在预测深度所定的线段，不是注意全图或整条极线。区分线段注意、深度拼接/筛除与去噪中深度融合。原文 §3.1 概述称在各步可融合，实测 §3.3 只开 **最后 20 步**，不能宣称全 1,000 步统一启用；T6 为特定 Chair 分布，点云密度也不证 mesh 拓扑。 |
| N190 Customizing Motion｜[02:25:50](https://api.datacite.org/dois/10.48550/arXiv.2312.04966) | **准入，标准。** [v1 §§3–4/T2](https://arxiv.org/html/2312.04966v1#S4)实质在空间 K/V、时间层、粗噪声和视频正则的运动读出与外观复制取舍。摘要说给指定 token，不能因此说最佳配置还训练该 token embedding；T2(c) 勾选训练为 75.5 / 22.7，不训练的采用点为 70.6 / 8.7（动作分类器／复制代理，均非真实动作）。变动训练预算、示例范围与分类器域时须重验。 |
| N289 KBFormer｜[02:32:51](https://api.datacite.org/dois/10.48550/arXiv.2312.05253) | **准入，标准。** [v1 层级编码与架构](https://arxiv.org/html/2312.05253v1)证实主线增量不是把普通扩散移到一项科学数据：路径编码在缺值时保留字段身份，只有掩码字段交各类型解码器，注意力汇聚其它字段。证据阶段限一般结构化、非科学数据；TabDDPM 比较同时变扩散核及结构，不能归因层级编码一项。 |

## N125：排除依据与恢复条件

- [Microsoft Research 作者机构页](https://www.microsoft.com/en-us/research/publication/localized-symbolic-knowledge-distillation-for-visual-commonsense-models/)现页原 JSON-LD `datePublished=2023-10-11T14:47:23+00:00`、`dateModified=2024-03-18T10:03:10+00:00`；当前摘要已描述框选输入、全局／局部描述、critic 和与间接文字的比较。实取同页 [15 页 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/10/localized_symbolic_knowledge_d.pdf) HTTP 200 / 1,571,130 字节，内嵌创建时间为 10-28，晚于页面发布日期；**不**说 PDF 于 10-11 可下载，也不把元数据当逐字存档。目标日前对页面、PDF 的精确 CDX 各 HTTP 200 空数组。
- 实取 [arXiv 精确 v1](https://arxiv.org/pdf/2312.04837v1) HTTP 200 / 28 页。机构 PDF 和 arXiv pp.1–10 逐页归一词序相似度 0.951–1.000，首页含 arXiv 标头差异；关键机制图、T1–5（包含 critic、描述消融、零样本和人工评价）两份均有。另实得 [NeurIPS 补充 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/257be12f31dfa7cc158dda99822c6fd1-Supplemental-Conference.pdf) HTTP 200 / 15 页，其 pp.1–13 与 arXiv pp.16–28 对上，同有数据统计、错误条、评估模板和示例；两个低文本相似页只改模板图号/页码，含正文页最低约 0.978。补充 PDF 内嵌 10-28 创建只用于辨认版本，不把它当公开日。没有找到 12 月 arXiv 可独立采取的结果，故不把 arXiv 公告当新机制事件或写入 Books。重开只凭可见的具体新比较或足以改变归属的当期附件，不为精确到天继续无限找旧档。
- [正式会刊](https://proceedings.neurips.cc/paper_files/paper/2023/hash/257be12f31dfa7cc158dda99822c6fd1-Abstract-Conference.html)及 [官方 poster 71475](https://neurips.cc/virtual/2023/poster/71475)确认会议家族，不代初次公开时钟；[OpenReview V5eG47pyVl](https://openreview.net/forum?id=V5eG47pyVl)只有挑战页，API v1/v2 和 PDF 返回 403，未假定公开时间。

代表抽核：N46 的任务是合成器音色定制检索，现命题不改通用模型；N104 是领域机器翻译知识检索，仍未见可迁移控制；X305 医学 MRI 应用范围外。R433/R435 不采可操作攻击细节；后者的确切防御增量与父子版本处置仍待独立证据，不因本次准入把它计为已审或拒绝。其余日期与整日机构、引文、证据、Books 由后续分项收口。
