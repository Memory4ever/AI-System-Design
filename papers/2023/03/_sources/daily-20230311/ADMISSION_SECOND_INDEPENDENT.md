# 2023-03-11 Daily：第二批后段独立准入

复核者：Zeno，非 03-11 日报作者。补 [首批回执](ADMISSION_INDEPENDENT.md)，只核指定 13 项与出现的具名早稿。唯一窗为北京时间 2023-03-10；[实际 Fri, 10 Mar 公告](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)的 New 分段逐个对到编号和原 ID，并读各精确 v1 完整题摘。回放时间和当前 abs 的提交时间均非报告日期。未审攻击、加密、武器或其它受限材料；不把准入当证据、Books 或日级验收。

## 十一项可进入证据

| 原榜和确版 | 准入增量及必须保持的边界 |
| --- | --- |
| #116 [Dynamic Token Halting](https://arxiv.org/abs/2303.05078v1) | 候选 token 何时不再更新可学；被停 token 还可回用于预测，不是直接删掉所有信息。核动停的代理 FLOPs、实际时延与扩大模型容量的三个因素，在普通 3D 检测的指定设备和输入条件做区分；不能从检测结果推实体安全。 |
| #133 [SLCA](https://arxiv.org/abs/2303.05118v1) | 区分较小表示学习率保预训练特征、用类分布后校准分类头两项设计。核顺序、原域信息/存储要求、分类头与表示消融；不能用均值保证每个阶段不遗忘或说不消费旧类信息。 |
| #134 [R-Tuning](https://arxiv.org/abs/2303.05122v1) | 在视觉语言提示训练引入 WordNet 开放词，另以分组挑选子提示抵消大标签集的假阳性。核闭集准确与未知召回、候选分组和可见开放词的预算；不是后来另一个同名 LLM 拒答训练，不能外推开放集误判总会下降。 |
| #136 [Cones](https://arxiv.org/abs/2303.05125v1) | 梯度统计选择稀疏权重位置、多个簇的组合及进一步微调不是同一个开关；只核普通图像条件组合与存储差异。位置索引缩减不等全模型/显存或端到端降本，合成具有效果也不证知识地址唯一。不取原图片、媒体或作品本身。 |
| #207 [Replacement as Self-supervision](https://arxiv.org/abs/2303.05313v1) | 粗粒度图文对经过文本替换产生定位到 token 的弱标签，再分替换对比与替换预测。核替换策略、负例有效性和对应消融；从不用对象标注不能推零语言先验、等同有位置监督或学到因果对齐。 |
| #219 [MMCosine](https://arxiv.org/abs/2303.05338v1) | 区分分类头靠权重/特征范数偏向一模态与表征本身不能区分类别，逐模态归一化改变竞争方式。核融合类型、受测普通细粒度分类数据及单模态反侧；不获取音视频，不把分类改善当任意多模态模型通则。 |
| #232 [3DGen](https://arxiv.org/abs/2303.05371v1) | 窄准入：重点是外观及几何共享的可解码三平面潜表示如何作为条件扩散的输出合同，而不是领域内拼接两个流行模块。分别核有/无条件输出、纹理与曲面质量及端到端速度是否以相同质量预算计。不能推可交互世界模型或任意新类别的实时生成；不采样具体资产。 |
| #233 [Quantizing Code Models](https://arxiv.org/abs/2303.05378v1) | 资源–普通代码能力对照可继续，核明确模型、位宽、实际 laptop/server、token 规模、部署时延与质量，区分估算碳耗和运行测量；不纳入攻击、安全规避或相关鲁棒性方法，只消费善意任务的汇总。摘要本身不证明低位一定变快。 |
| #245 [MathPrompter](https://arxiv.org/abs/2303.05398v1) | 窄准入为普通算术评价：生成不同表达形态再一致性检查，与一次采样后只读答案分开。核 MultiArith 上是否同模型、同样本及求解预算，检查两个形式共错及检查器限制；不是形式正确性证明，也不对受限数学任务应用。 |
| #257 [Restoration based Generative Models](https://arxiv.org/abs/2303.05456v1) | 以 MAP 恢复目标组织更广的图像前向退化方式，多尺度训练独立于反向有限求值。核相等保真、采样求值数和训练成本，区分合成与 inverse-task，不把可以替换 forward 理解成任意过程都有有效模型或全场景实测更省。 |
| #267 [Cal-QL](https://arxiv.org/abs/2303.05479v1) | 区分值估计保守和值尺度适合进入在线探索：目标下界针对已学策略而参考策略是另一条界，不等值全局准确。核离线初始化和固定在线交互预算、反退任务、参考策略料源；限善意模拟/普通物理基准，不给实体操作或安全保证。 |

## 两项不按 arXiv 新首发列入

- #144 [Frozen LM Retrieval v1](https://arxiv.org/abs/2303.05153v1)的机制对本项目相关，但 [AAAI KnowledgeNLP 官方日程](https://knowledge-nlp.github.io/aaai2023/schedule.html)给出 02-13、[接收海报名单](https://knowledge-nlp.github.io/aaai2023/publications.html)同题同作者并指向[主办方论文 PDF](https://knowledge-nlp.github.io/aaai2023/papers/011-Zeroner-poster.pdf)。实际对到 PDF §分析、Table 2 的 67.1/77.5 及多 key 对照，已是 [arXiv v1 同表](https://arxiv.org/html/2303.05153v1#Sx5.T2)的核心。该 PDF 的 02-01 至 03-10 精确 CDX 回 `[]`，不能把当前可读当成 02-13 上传时刻；海报身份及同核心早稿已是具体归属疑点。先移入早稿保留，不用 03-10 作首次；只在出现带日原件或 v1 相比 Workshop 文稿的具体新贡献时恢复。
- #283 [PG-TD v1](https://arxiv.org/abs/2303.05510v1)确在本窗 New，但 [ICLR 投稿全文](https://openreview.net/references/pdf?id=VcVbYO9u8z6)已含相同的普通代码候选测试反馈、PG-TD、Table 2 的缓存检查与 APPS 主协议，[正式论坛](https://openreview.net/forum?id=Lr8cOOtYbfL)同核心。结合 [ICLR 2023 主会公开规则](https://iclr.cc/Conferences/2023/CallForPapers)及[通知日限](https://iclr.cc/Conferences/2023/Dates)判为具体早稿线索，不另称单篇有精确早期公开戳；论坛验证、API 403 和 [正式 PDF 的精确 CDX](https://web.archive.org/cdx/search/cdx?url=openreview.net%2Fpdf%3Fid%3DLr8cOOtYbfL&from=20221001&to=20230310&output=json&fl=timestamp,original,statuscode)空不推无早稿。按同核心不重收 New 机制，若需要只核公开版本字段或真实新增对照。只查普通 benchmark 的身份和必要表名，不复现工具、程序或操作。

其余候选、修订或机构未在本回执重审。无作者正文、Books 或其他日期改动。
