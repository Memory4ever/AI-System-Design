# 2023-03-04 Daily：独立准入校准

主线程为非作者，核北京时间 03-03 的候选门槛，不替代整日报告终审。独立从 [03-05 存档的原榜](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)缓存解析 1–598 及头 `announced Fri, 3 Mar 23`；初筛依主题和变更信号，不把宽原榜或 753 个登记当候选。检索结果网站的提交日期不覆盖实际公告头。

## 首批具体裁决

以下均读了原榜题摘，并只在判断必要的地方读确版正文。通过准入仍须按评分处理直接实验、反侧和 Books。

| 案例 | 可以采信的准入范围 |
| --- | --- |
| #8 [Functional Diffusion v1](https://arxiv.org/abs/2303.00800v1) | 保函数空间建模、观测到分布的成立条件及有限采样实现，不将 Girsanov 或采样结论外推到任意无限维信号。作者正式会议稿是后续证据，不覆盖首稿。 |
| #10 [UDAPDR v1](https://arxiv.org/abs/2303.00807v1) | 保生成查询预算与在线 reranking 费用的迁移，昂贵模型提供种子、便宜模型扩写、多个 reranker 的监督蒸馏给单一检索器分别验证；不能从一种 zero-shot 采样直接推域外普适性。 |
| #20 [Weighted Diffusion ELBO v1](https://arxiv.org/abs/2303.00848v1) | 保有条件的单调权 → 噪声增广 ELBO；一般加权积分表示不等任意权均能解释为合法噪声增强分布，也不证明与非单调同质量。03-24 后续更版不能补证明到 v1。 |
| #23 [Grounded Decoding v1](https://arxiv.org/abs/2303.00855v1)、#47 [MOO v1](https://arxiv.org/abs/2303.00905v1) | 分开准入：前者组合语言与可行性候选评分，后者用静态图文表征为操作策略标识未见类对象；只看普通环境目标/对照，不能写成稳健安全控制、获取动作权限或任意环境成功。作者现行工程页非确版时只用 v1。 |
| #51 [Neuro-Modulated Hebbian Learning v1](https://arxiv.org/abs/2303.00914v1) | 保 test-time 更新路径与反馈层、纯前馈对照；不能把反馈由高层反传产生的变化写成全路径无反传，也不等多租户可在线更新。 |
| #63 [UniDexGrasp v1](https://arxiv.org/abs/2303.00938v1)、#236 [Canonical Mapping v1](https://arxiv.org/abs/2303.01331v1) | 区分普通桌面场景 pose proposal→闭环执行的训练/部署状态权，以及使多种感知任务共用坐标的别种机制；真实效果须核具体环境，不从口径改变证物理安全。 |
| #95 [X&Fuse v1](https://arxiv.org/abs/2303.01000v1) | 保不同输入条件经同一生成消费者的比较，安排含检索图、局部 crop、oracle 场景的三种权限和费用，不混合它们的 FID。 |
| #139 [Visual Atoms v1](https://arxiv.org/abs/2303.01112v1) | 保受控轮廓变化作为数据设计因素，不把公开表中的不同数据量、算力或任务当同预算因果，不把作者的合规宣传当法律结论。 |
| #171 [RPRS v1](https://arxiv.org/abs/2303.01200v1) | 保离线句表征、候选内比例相关性、长读入开销分账，预先索引并非零成本；不将 candidate corpus 的局部复杂度称全链复杂度。 |
| #189 [FlowFormer++ v1](https://arxiv.org/abs/2303.01237v1) | 暂准入的不只是光流成绩：约束是同源 cost map 强相关时独立 mask 泄露目标，通过组内共享 mask 与重构目标隔离；如正文直接对照不能支持，则只报告局部。 |
| #197 [Universal Adapter v1](https://arxiv.org/abs/2303.01249v1)、#202 [ParrotTTS v1](https://arxiv.org/abs/2303.01261v1) | 保训练专有语言模块是否能在部署删去、或先分离语音到语音与文本接口训练；核真实标签需求、语言 ID 和比较条件。纯语音方法与普通合理文字对照，不需获取音频资产。 |
| #274 [SeMem v1](https://arxiv.org/abs/2303.01421v1) | 保参数模型的困难度决定何时写非参数层，而非所有流数据全量进存储；先验、准确率、memory 费用及真实延迟分别核，不能称容量不再增长。 |
| #302 [MEDAL++ v1](https://arxiv.org/abs/2303.01488v1)、#305 [FISH v1](https://arxiv.org/abs/2303.01497v1) | 区分复位预算与动作适配/在线 residual 的不同问题；只看普通实验条件、已有演示、手工复位和控制外推边界，不授操作保证。 |
| [Google 分布式差分隐私部署说明](https://research.google/blog/distributed-differential-privacy-for-federated-learning/) | Atom 原发布字段复算北京 03-03 05:14。准入只取生产部署如何把输出指标与更新的发布边界一起考虑、可用性与正式隐私保证的证据分责；不重复收 2021 算法，不读取或描述弱化安全保护的材料。 |

## 重要修订及分层排除

- [PrOntoQA v4 §4](https://arxiv.org/html/2210.01240v4#S4)明确从前提到结论的路径可成立而旁支仍有错误，且区分 strict / skip / broad / valid 的路径规则；[v3](https://arxiv.org/html/2210.01240v3#S4)也已报告错误后恢复。纳入只纠正指标解释，不声称代码、分值或 trace 可靠性**新增实证**。
- [InternImage v3 §4.4、Fig.4/Table 6](https://arxiv.org/html/2211.05778v3#S4.SS4)可归因范围是同配置 tiny 权重共享 ablation；H 的 Fig.4 是 224×224、batch 32 的资源对照，不能把 tiny 的近质量结论带到 H。现版正式影响析账，适合只审修订、不重计。
- [DiT v2 App.A](https://arxiv.org/html/2212.09748v2#A1)明确原实验只对前三个 latent channels 应用 CFG，作者后续四通道在调强度后有相近 FID；这是直接影响复现的修订，不是四通道输出逐点等价或新模型架构。
- 同榜 #372 官方是撤回版本，按状态退出，不读取或引用正文。#420 的主要结果表及图注保留，#448 的 Responsible AI 声明确为新增但不是可验证的新测量，#477 的修文删减与定点主实验未变；允许按这些实际差异不入选，不声称 v2/v3 全像素、全文完全一样。
- 范围分层抽 #12 一般最短路、#147 普通数字数据库索引，不把跨 GPU 或可索引当模型相关；#13 是已有技术迁移到情绪标签且缺分离数据监督的通用新作用；#66 特征匹配、#159 单个点云识别可进一步核题摘所示复杂度/表示是否可迁移，不能按“Transformer 字样”保或删。早稿 #74 Preference Transformer、#87 LiGO、#134 ArCL 有具名 OpenReview 公告记录；除非发现确版明确增量，不重复把 arXiv v1 当首发。未检查其余宽列表或模型不相关的分支。
