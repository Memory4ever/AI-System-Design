# 2025-01-17 Daily：发现与筛选

- 执行：2026-12-02 11:09 起（+08:00）；窗口：北京时间 2025-01-16，独立重建，不读取旧 Weekly 候选。
- 范围：14 个每日 ID 与实际触发。腾讯混元整源及 Google/OpenReview 指定家族按当前授权不查询、不重试、不找替代；其他许可内入口仍查。安全材料只保留防御评价与保护条件。

## arXiv：专题发现及实际停点

`export.arxiv.org/api/query` 对 `cat:cs.CL AND submittedDate:[202501142000 TO 202501152000]`（`max_results=2`）返回 403，不能用提交时间界限关闭公告窗口。[arXiv 官方分类目录](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=500)可读月标题而非直接日告；`2501.08618` 在该页可见，只用身份。

[DataCite 查询](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20created%3A%5B2025-01-16%20TO%202025-01-16%5D&page%5Bsize%5D=500)使用 `prefix:10.48550 AND created:[2025-01-DD TO 2025-01-DD]`，分别代入 UTC 15、16 日，500/页。15 日 2 页（500+256=756），16 日 2 页（500+187=687），按 `meta.totalPages` 停；以本窗 UTC `[01-15T16:00Z,01-16T16:00Z)` 过滤 `arxiv.content / findable / registered`，去重 687 个身份，不是 687 篇项目命中，也不是逐篇审阅队列。仅在 12 个约定分类用语言模型训练/后训练/长上下文、并行/内存/推理、视觉语言/视频生成/具身、检索与 Agent 等主题及同义术语浏览相关标题；代表性非惯用标题也看摘要。只对范围含糊或有候选潜力的身份看完整精确题摘。

用[同期 arXiv 公告与发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)和 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。周二 14:00 EST 至周三 14:00 EST 的唯一 v1 提交，对应最早公告周三 20:00 EST（2025-01-16 01:00 UTC / 09:00 北京）；登记是最晚界。下表同 DOI `10.48550/arxiv.<ID>` 均为 `arxiv.content / findable`，并用 v1 abs Submission history 核对字段。整段都落在本窗才限定公告日；不使用 `created` 单独断日，也不宣称证明全球最早。

### PRE-1：已读完整 v1 题摘，待独立校准

| 身份与 v1 摘要 | 唯一 v1 Submitted UTC | 同 DOI registered UTC | 准入或排除理由 |
| --- | --- | --- | --- |
| [2501.08570 — Information Entropy Invariance](https://arxiv.org/abs/2501.08570v1) | 01-15 04:32:41 | [01-16 02:33:31](https://api.datacite.org/dois/10.48550/arxiv.2501.08570) | 拟入，`2+1+2=5`：更长序列会稀释 softmax 注意力；分别从点积与余弦分数控制熵，值得核对温度能独立缓解哪类外推失效；不把摘要的 64× 当通用长上下文能力。 |
| [2501.08648 — MAGNET](https://arxiv.org/abs/2501.08648v1) | 01-15 08:24:03 | [01-16 02:35:26](https://api.datacite.org/dois/10.48550/arxiv.2501.08648) | 拟入，`2+2+2=6`：生成与表示通常分训；三种自监督目标配混合因果/双向可见性，同一 decoder 有可能保留续写并支持表示和填空；重新评估多模式共享权重还是独立 encoder。 |
| [2501.08582 — LoRS](https://arxiv.org/abs/2501.08582v1) | 01-15 05:07:06 | [01-16 02:33:49](https://api.datacite.org/dois/10.48550/arxiv.2501.08582) | 拟入，`2+2+2=6`：直接合并低秩增量会填满稀疏权重；保持 mask 的路径用重算与计算图重排改变训练内存与计算成本，需核对从适配更新到稀疏产物的开销。 |
| [2501.08537 — Complexity Control](https://arxiv.org/abs/2501.08537v1) | 01-15 02:54:52 | [01-16 02:32:42](https://api.datacite.org/dois/10.48550/arxiv.2501.08537) | 拟入，`2+1+2=5`：训练集可同时支持记忆或组合规则；复杂度控制加上 circuit masking 试图区分解，值得核对同一组合任务的 OOD 变化是否只是数据泄漏或一般正则化。 |
| [2501.08828 — MMDocIR](https://arxiv.org/abs/2501.08828v1) | 01-15 14:30:13 | [01-16 02:39:50](https://api.datacite.org/dois/10.48550/arxiv.2501.08828) | 拟入，`2+2+2=6`：页命中不等于页内证据可取；拆分 page/layout 标签并比较直接图像、VLM 文本和 OCR 文本，改变是否用文本管线和用何粒度验收的判断。 |
| [2501.09004 — Aegis2.0](https://arxiv.org/abs/2501.09004v1) | 01-15 18:37:08 | [01-16 02:44:10](https://api.datacite.org/dois/10.48550/arxiv.2501.09004) | 拟入，`2+2+2=6`：固定分类表难复用到运行时新策略；分层风险标注与安全/主题跟随混训，拟限定未知分类的防御守门能力，不采用攻击方法或安全保证。 |
| [2501.08457 — Large Language Models For Text Classification](https://arxiv.org/abs/2501.08457v1) | 01-14 22:02:38 | — | 代表排除：工作地与假新闻分类对照不同 LLM、提示及传统模型；局部 F1/响应时间比较没有控制推理协议来改变通用设计。日期无需进一步核验。 |
| [2501.08455 — Keras Sig](https://arxiv.org/abs/2501.08455v1) | 01-14 22:00:01 | — | 代表排除：路径 signature 的张量化主要优化特定算子，未连接 foundation model 表示、训练关键路径或其合同边界；不把任意 GPU 算子性能视为 LLM kernel。日期无需进一步核验。 |

PRE-1 已由独立复核者校准通过；随后才阅读对应正文。Aegis 的更早同核心材料见下，不能继承初筛日期判断。

### PRE-2：补充候选与代表检查

下列条目均已读完整 v1 题摘；日期字段同 PRE-1，各链接指向原件。09:00 北京为下界；尾列时间是 DataCite 登记上界，不是实际精确公告时刻。

| 身份与 v1 摘要 | Submitted UTC（01-14 或 01-15） | registered UTC（01-16） | 判断 |
| --- | --- | --- | --- |
| [2501.08425 — SGD: A PDE Perspective](https://arxiv.org/abs/2501.08425v1) | 01-14 20:33:30 | [02:29:53](https://api.datacite.org/dois/10.48550/arxiv.2501.08425) | `2+1+2=5`：在退化扩散/非凸条件下分开局部聚集、离开坏极小点和长期行为；需审明随机微分近似和假设，不能把扩散界直接当 AdamW/LLM 的训练建议。 |
| [2501.08496 — Quantifying Data Alignment](https://arxiv.org/abs/2501.08496v1) | 01-14 23:59:23 | [02:31:41](https://api.datacite.org/dois/10.48550/arxiv.2501.08496) | `2+2+2=6`：同样数据规模不同目标覆盖；用 Task2Vec 对齐及受控数据干预分测预训/微调，检验配比目标是否可比纯量优先更有信息。 |
| [2501.08563 — Adaptive Sampled Softmax](https://arxiv.org/abs/2501.08563v1) | 01-15 04:09:21 | [02:33:21](https://api.datacite.org/dois/10.48550/arxiv.2501.08563) | `2+2+2=6`：全词表计算贵、简单采样偏；倒排量化码字的自适应 proposal 使采样效率、偏差、优化速度得以同账比较；只采训练目标，不外推 decode。另核可能早期同机制。 |
| [2501.08603 — MCTS-AHD](https://arxiv.org/abs/2501.08603v1) | 01-15 06:00:50 | [02:34:20](https://api.datacite.org/dois/10.48550/arxiv.2501.08603) | `2+1+2=5`：LLM 生成启发式常只保 top population；评估器可执行时保树历史并平衡新分支与高分区域，核相同调用预算而非只看末分。 |
| [2501.08615 — Twin Machine Unlearning](https://arxiv.org/abs/2501.08615v1) | 01-15 06:30:26 | [02:34:38](https://api.datacite.org/dois/10.48550/arxiv.2501.08615) | `2+2+2=6`：真正重训也能答部分删除样本；用匹配重训而不把零准确率当目标、从双生代理问题学习目标，检验遗忘与泛化能否区分；不承诺可证明删除。 |
| [2501.08617 — RLHS](https://arxiv.org/abs/2501.08617v1) | 01-15 06:33:15 | [02:34:41](https://api.datacite.org/dois/10.48550/arxiv.2501.08617) | `3+2+2=7`：评价者预估下游效果的误差会进奖励；让反馈看到结果或模拟结果，理论与 PPO/DPO 实验分开验证即期评价何时应改为事后评价。已有不同 OpenReview 线索不靠未知链接绕查停查家族。 |
| [2501.08618 — Hierarchical vs. Linear Grammars](https://arxiv.org/abs/2501.08618v1) | 01-15 06:34:34 | [02:34:42](https://api.datacite.org/dois/10.48550/arxiv.2501.08618) | `2+1+2=5`：词汇相同不是任务算法相同；层级/线性对照与组件消融可区分用怎样的计算解同表面任务，未知词控制语义干扰。 |
| [2501.08716 — The Inherent Limits of Pretrained LLMs](https://arxiv.org/abs/2501.08716v1) | 01-15 10:57:55 | [02:37:06](https://api.datacite.org/dois/10.48550/arxiv.2501.08716) | `2+2+3=7`：SFT 成功可能是提取原有能力；90 个受控适配与 base+ICL 对照值得用于区分训练新增与读出，但相关不等能力上界定理。 |
| [2501.08727 — Transformed Low-rank Adaptation](https://arxiv.org/abs/2501.08727v1) | 01-15 11:10:37 | [02:37:22](https://api.datacite.org/dois/10.48550/arxiv.2501.08727) | `2+1+2=5`：低秩残差存在近似差；先扩展可表达的基座变换，再拟合低秩残差，核参数预算与实际物化成本。 |
| [2501.08771 — Admitting Ignorance](https://arxiv.org/abs/2501.08771v1) | 01-15 12:44:52 | [02:38:28](https://api.datacite.org/dois/10.48550/arxiv.2501.08771) | `2+1+2=5`：VideoQA 正常答题分数可由问答捷径取得；用缺失证据/扰动题的拒答监督对照，判断是不是较少依赖语言先验。 |
| [2501.08841 — Task-Level Optimal Prompts](https://arxiv.org/abs/2501.08841v1) | 01-15 14:52:20 | [02:40:10](https://api.datacite.org/dois/10.48550/arxiv.2501.08841) | `2+1+2=5`：逐样本筛示例昂贵；受测任务提示可复用，拟检验迁移/异质输入变更后，是否仍应离线找任务级示例。 |
| [2501.08883 — Increasing Batch Size with SGDM](https://arxiv.org/abs/2501.08883v1) | 01-15 15:53:27 | [02:41:12](https://api.datacite.org/dois/10.48550/arxiv.2501.08883) | `2+1+2=5`：固定 LR/momentum 下比较梯度噪声预算能否随时间移到更大 batch；查梯度界按步还是按样本，不把收敛推成 GPU 加速。 |
| [2501.08925 — Disentangling Exploration](https://arxiv.org/abs/2501.08925v1) | 01-15 16:30:29 | [02:42:14](https://api.datacite.org/dois/10.48550/arxiv.2501.08925) | `2+2+2=6`：总回报混淆找到路径与利用已找路径；以已探索状态上的 oracle 分解误差，能判断该优化探索还是决策，而不是规模和回报的单相关。 |
| [2501.08946 — General Turn-taking Models](https://arxiv.org/abs/2501.08946v1) | 01-15 16:49:22 | [02:42:46](https://api.datacite.org/dois/10.48550/arxiv.2501.08946) | `2+2+2=6`：等待静音才串行准备回应有固定时延；词级轮次和语音活动预测分别触发准备与发言、对照 39 人交互；需区别准备状态与输出提交。 |
| [2501.08970 — Trusted Capable Model Environments](https://arxiv.org/abs/2501.08970v1) | 01-15 17:28:53 | [02:43:20](https://api.datacite.org/dois/10.48550/arxiv.2501.08970) | `2+2+2=6`：把中介从密码学协议替换为受显式流控和无状态制约的模型，重新画信任边界；只审隔离/披露条件、局部证据，不采用攻击。 |
| [2501.08983 — CityDreamer4D](https://arxiv.org/abs/2501.08983v1) | 01-15 17:59:56 | [02:43:38](https://api.datacite.org/dois/10.48550/arxiv.2501.08983) | `2+2+2=6`：同一网格对街道与车辆用同样持久性会混淆控制；BEV 中分静态布局、动态交通与对象场，核其生成和编辑边界，不作可行动动力学。 |
| [2501.08994 — RepVideo](https://arxiv.org/abs/2501.08994v1) | 01-15 18:20:37 | [02:43:55](https://api.datacite.org/dois/10.48550/arxiv.2501.08994) | `2+1+2=5`：同一 denoiser 层间语义不稳定；用相邻层融合形成 attention 输入，核消融与帧间一致性代价。 |
| [2501.09019 — Ouroboros-Diffusion](https://arxiv.org/abs/2501.09019v1) | 01-15 18:59:15 | [02:44:34](https://api.datacite.org/dois/10.48550/arxiv.2501.09019) | `2+2+2=6`：FIFO 滚动产生视频但失去远端身份约束；queue tail 的结构先验与跨帧条件分别处理一致性。核已测窗口、成本与何时退回原 FIFO。 |
| [2501.08579 — LLM-based Human Simulations](https://arxiv.org/abs/2501.08579v1) | 01-15 04:59:49 | — | 代表排除：外部人群模拟的缺陷和改进议程，摘要无新增可独立测的模型/环境契约，不因有负面措辞就入选。 |
| [2501.08944 — Physical AI Agents](https://arxiv.org/abs/2501.08944v1) | 01-15 16:46:32 | — | 代表排除：感知/认知/执行三块和案例命名未给新的闭环状态、时钟或可比较验证；不否定能落到控制边界的具身原件。 |
| [2501.09020 — Octopus](https://arxiv.org/abs/2501.09020v1) | 01-15 18:59:39 | — | 代表排除：是可核的 CXL pooled-memory 设计，但摘要只给通用 pod 规模/成本权衡，未建立大模型工作集、状态访问与实际迁移的关系。 |

### 日期、版本与安全纠错

- **Aegis2.0 / 2501.09004**：arXiv v1 的公告区间仍成立，却不是该核心的首公开。更早的 [NeurIPS 2024 官方家族页](https://neurips.cc/virtual/2024/106339)与 [Poster Session 会务目录](https://neurips.cc/virtual/2024/workshop/84705)同作者题目，[组织方日期](https://safegenaiworkshop.github.io/)为 2024-12-15 温哥华 09:00–17:00（北京时间 12-16 01:00–09:00，整个窗前），[海报](https://neurips.cc/media/neurips-2024/Slides/106339.pdf)已有标注、PEFT 与 topic-following 新类别的同核对照。另有 [NVIDIA 官方数据提交](https://huggingface.co/api/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0/commits/main)（1 月 10 日 UTC 已上传数据，11 日 00:15 UTC README），是不同 artifact，不能独自证明论文日期。v1 §4–6/Table 3–5 细化相同弱监督与防御分类结果；新增精度/数量记录未显示独立的新机制、纠错或反证。Table 5 只是四个限定类的合成提示 F1，不表示未知真实风险或生产保证。改判为窗外同核心，无入选或 Books，不抄攻击样本或步骤。
- **Vchitect 2.0 / 2501.08453**：[项目记录](https://github.com/Vchitect/Vchitect-2.0)注明 2024-09-14 已发 inference code/checkpoint、2025-01-25 发布论文消息；读取截至窗口前 [2024-09-18 的精确 README 快照](https://github.com/Vchitect/Vchitect-2.0/blob/299618fe2051fc12c0c83e70a69dcf6f9746702a/README.md)，其原文仍宣称技术报告稍后发布，现有内容是样例、inference code/checkpoint 与推理配置，无论文 §V/§VI-D 的组内 SP、分模态切分、DP-VAE/FSDP 和多组正反对照。分别保留早期工件、1/16 arXiv 论文和 1/25 消息；本窗只入训练正文。

### PRE-3：多模态与部署专题余项

| 身份与 v1 摘要 | Submitted UTC（01-14 或 01-15） | registered UTC（01-16） | 判断 |
| --- | --- | --- | --- |
| [2501.08421 — SEAL](https://arxiv.org/abs/2501.08421v1) | 01-14 20:24:12 | [02:29:46](https://api.datacite.org/dois/10.48550/arxiv.2501.08421) | `2+2+2=6`：词语上下文不足以区分说话者；将上游声学证据真正接给二次 LLM 校正，保持词序/解码约束，与词语-only 和声学首遍分对照。 |
| [2501.08453 — Vchitect-2.0](https://arxiv.org/abs/2501.08453v1) | 01-14 21:53:11 | [02:30:35](https://api.datacite.org/dois/10.48550/arxiv.2501.08453) | `2+2+2=6`：视频 token 序列的内存压力需要和训练并行轴一起权衡；该技术正文的混合并行和数据机制有独立审读价值，不重新计早期推理发布。 |
| [2501.08504 — SuperSAM](https://arxiv.org/abs/2501.08504v1) | 01-15 00:54:12 | [02:31:53](https://api.datacite.org/dois/10.48550/arxiv.2501.08504) | `2+2+2=6`：一次性剪枝难同时适配选择及部署资源；SAM/ViT 的层删除与 MLP 重排/截断共同定义 weight-sharing 可训练搜索空间，再在目标软硬件上挑子网。 |
| [2501.08549 — VRS-HQ](https://arxiv.org/abs/2501.08549v1) | 01-15 03:17:24 | [02:32:59](https://api.datacite.org/dois/10.48550/arxiv.2501.08549) | `2+1+2=5`：单分割 token 同时承担局部与时间语义；区分帧/时间 token、动态选帧再传播，核遮挡失败/两阶段续传与特定 benchmark 作用。 |
| [2501.08631 — SWSC](https://arxiv.org/abs/2501.08631v1) | 01-15 07:36:19 | [02:35:01](https://api.datacite.org/dois/10.48550/arxiv.2501.08631) | `2+2+1=5`：权重矢量共享减少独立表示，叠加 SVD 残差弥补聚类误差；核产物大小计算和真实解码成本是否受益，避免把共享当可直接省算。 |
| [2501.08712 — Self-supervised Transformation Learning](https://arxiv.org/abs/2501.08712v1) | 01-15 10:54:21 | [02:37:00](https://api.datacite.org/dois/10.48550/arxiv.2501.08712) | `2+1+2=5`：只求增强不变会丢空间变动信息；在未标变换类型的图像对上学习变换表示，同时限制内容泄漏，区别可迁移几何与分类相似。 |
| [2501.08558 — LAMS](https://arxiv.org/abs/2501.08558v1) | 01-15 03:49:08 | — | 代表排除：10 人固定手柄高低自由度映射模式 UI 的偏好/切换次数局部证据，不支持 VLA 动作生成、物理安全或 controller 能力增量；LLM 只替人提议模式。 |
| [2501.08837 — MANTA](https://arxiv.org/abs/2501.08837v1) | 01-15 14:46:44 | — | 代表排除：以 Mamba 替代视频动作类别预测的混合网络，在预定义动作集改善任务表现，不新增 foundation 模型训练/生成控制或可验证交互环境。 |
| [2501.08889 — Karatsuba Matrix Multiplication](https://arxiv.org/abs/2501.08889v1) | 01-15 16:00:43 | — | 代表排除：对固定整数实现的面积/时延是有效算术研究，但摘要未给 LLM 张量精度、模型分布或 serving 端净收益的可核联系。 |

去重补充：MIDX 的 exact 分解和桶内均匀/频率 proposal 已见 [2022 WWW 作者版 §3.2](https://zheng-kai.com/paper/www_2022_chen_a.pdf#page=3)及 [HKUST 条目](https://researchportal.hkust.edu.hk/en/publications/fast-variational-autoencoder-with-inverted-multi-index-for-collab/)；`2501.08563` 可审且只拟采用新增梯度偏差/收敛论证与受限语言建模比较，不重复认定核心方法首创。

## 延迟登记补检与日期停点

发现层验证：DataCite 的 `dates.date:` 完整 RFC3339 等值探针能找回 `2501.08570`，但日期前缀、范围、wildcard 探针对已知样本返回空，不能证明无延迟登记。因此用日期、标题专题和本地 v1 字段两层：`prefix:10.48550 AND created:[2025-01-16 TO 2025-04-16] AND titles.title:(<下表词组>)`，字段限 DOI、title、subjects、state、created、registered、dates；500/页，无正文下载。标点短语在查询中加双引号，词项间为 `OR`。去重后只把唯一 `Submitted/v1` 落当次公告可提交段 `(01-14T19:00Z, 01-15T19:00Z]` 且 `registered >= 01-16T16:00Z` 的身份提回当日视野，而不是重新初筛全季度。

| 主题 | 本次 titles.title 词项 | DataCite 到达页 / 返回行 |
| --- | --- | --- |
| 模型/训练 | LLM, "language model", "large language models", Transformer, Attention, "Mixture of Experts", MoE, LoRA, "instruction tuning", "sampled softmax", RLHF | 1–10 / 4,669 |
| 部署/训练系统 | "LLM serving", "inference serving", "parallel training", "speculative decoding", "continuous batching", "KV cache", "GPU kernel", "distributed inference", "expert parallelism", quantization | 1 / 272 |
| 多模态/生成 | "text-to-video", "video generation", "vision-language", "multimodal retrieval", "visual language", embodied, "world model", "vision language action" | 1–2 / 796 |
| Agent/检索 | Agent, Agents, RAG, "retrieval-augmented", "tool use", "function calling", exploration, "multi-agent", agentic | 1–4 / 1,829 |

按各主题 `meta.totalPages` 停，总 17 页；这些返回行相互重叠且跨时间，不是本窗候选。标题抓漏字段随版本更新，不能宣称绝对召回；真正用于日期判断时另读精确 DOI 与 v1 摘要。具名 6 个晚登记身份：`2501.09039` 的主要增量是攻击性诱导/试验，不移植方法；只得到“图文输入需要单独验防护”的非采用警示，未给新防御设计或稳定保证；`2501.09768` 是阿语司法领域指标/适配、`2503.15497` 是 AgentVerse 中社会人格模拟，均无通用系统机制；其余三项仅下列日期待定，不作窗内候选。

| 候选线索 | 同家族日期记录与当前判定 | 精确定点恢复 |
| --- | --- | --- |
| [SCOT 2501.08347v1](https://arxiv.org/abs/2501.08347v1) | `v1 Submitted 2025-01-12T07:23:49Z`，[registered `2025-01-16T02:27:54Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.08347)，最早 `01-14T01:00Z`，跨日。[WACV 正式稿](https://openaccess.thecvf.com/content/WACV2025/papers/Jawade_SCOT_Self-Supervised_Contrastive_Pretraining_for_Zero-Shot_Compositional_Retrieval_WACV_2025_paper.pdf)支持材料身份，非 v1 实时公开记录。文本嵌入代替目标图像可作对比预训练监督，可能是长期证据，不猜日期。 | 原公告/带首次公开日期的作者旧稿，只重开 SCOT。 |
| [Instruction-Guided Multi-Layer Features 2501.08443v1](https://arxiv.org/abs/2501.08443v1) | `v1 Submitted 2024-12-26T05:41:31Z`，[registered `2025-01-16T02:30:20Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.08443)，最早 `2024-12-27T01:00Z`，跨日。`Updated 01-16T01:05:52Z` 不定义首公开；[项目](https://github.com/YiZheng-zy/IGVA)创建于 03-02 UTC 且 citation 年份不作公开日期。固定 token 数的指令驱动分层融合具潜在增量。 | 同一精确 v1 的原公告或作者带公开日期的正文；不要用 v2 提交当 1/16 公告。 |
| [Decompose-ToM 2501.09056v1](https://arxiv.org/abs/2501.09056v1) | `v1 Submitted 2025-01-15T18:44:01Z`，[registered `2025-01-17T02:31:39Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.09056)，包络 1/16–17。递归模拟不同角色知识的边界是具名方法线索，不复写为已审机制。 | 能确定该 v1 的同期公告或作者发布。 |
| [iTool 2501.09766v1](https://arxiv.org/abs/2501.09766v1) | `v1 Submitted 2025-01-15T04:52:34Z`，[registered `2025-01-20T02:25:37Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.09766)，包络 1/16–20。v1 的受控偏好样本以策略实际弱点为条件，标题在现版变更；现版与登记都不独证首公开。 | 精确 v1 同期公告/可验证带日期作者发布；后续重要修订单列事件。 |
| [HyGen 2501.14808v1](https://arxiv.org/abs/2501.14808v1) | `v1 Submitted 2025-01-15T16:32:27Z`，[registered `2025-01-28T03:46:39Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.14808)，包络 1/16–28。首版题摘的线上/离线混排、预测时延及避免离线饥饿可影响设计；[作者项目](https://github.com/UIUC-MLSys/HyGen)创建于 10-21 UTC，只证后续工件。 | 只接受该 v1 的同期公告或同核心日期确证，不能用项目创建、索引日期或 `Updated` 代替。 |
| [RLHS 2501.08617v1](https://arxiv.org/abs/2501.08617v1) | arXiv 包络可定 1/16；[同题旧附件](https://openreview.net/notes/edits/attachment?id=xQ9MhJCTaW&name=pdf)与[论坛](https://openreview.net/forum?id=Io0ECcgFkh)覆盖同 assisted-POMDP、事后摘要、PPO/DPO 与购买场景证据。正式 API `notes?id=Io0ECcgFkh`、`notes/edits?noteId=Io0ECcgFkh`、`notes?id=xQ9MhJCTaW` 都只见 challenge，没有可验证的初次对公众 reader/pdate。v1 §3–6 的原文证据仅暂存：延迟反馈理论依赖有限时域尾界与评价选择假设，受控购物模拟/人工评价不因模型生成的结果就成为真实用户效用。身份已知，日期与当窗资格仍未定。 | 同家族的无冲突公开版本日期/对所有人 visibility 历史或带日期作者原文；不以附件索引年龄定日。 |

为跨日条目定点试 [arXiv Advanced Search](https://arxiv.org/search/advanced)（其表单明确 announcement filter 只有月精度）、旧日 `list/cs.CV/YYYY-MM-DD`（400）、[当天限定的官方列表存档索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs.CV/new&from=20250115&to=20250117&output=json&filter=statuscode:200)（返回空数组）及上述具名原始作者/出版入口；缺可用旧日原件的止于这些条件。第三方日推与索引不单独给公开日期。`python3 -B scripts/arxiv_publication_date.py` 复算了所存 exact DataCite 大小界，本日的可限定项及 08443 等跨日边界与人工判断一致；工具不认证全球首发。

## 其余题摘与代表排除

以下 arXiv 裸编号统一是 `2501.<五位编号>v1`，可用 `https://arxiv.org/abs/<版本>` 复查；仅列从约定专题得到且需要完整题摘判断的记录。结论为不入池，不为无关的日期另建待办：

| 身份 | 原摘要展示的增量与关闭理由 |
| --- | --- |
| `08335` MERaLiON；`08506` MAML diversity | 前者是已有 Llama 的地区语言继续训练与权重合并、词语表现局部；后者是 Task2Vec 变化与小视觉任务相关初证，不在相同条件下独立识别训练数据多样性。 |
| `08365` Open Datasets；`08413` Labeling Free-text | 前者是数据权利与开放数据建设的立场/议程，无新独立数据构建或质量评估；后者是本地现成模型给心理学自由文本贴既定标签，局部模型集成不能证明通用标注上游改进。 |
| `08415` Video Quality；`08454` Tag&Tab | 关注自动视频评分受扰与预训成员探测，两者主要提出攻击或测试原型，不采用流程、输入构造或实现；不将局部风险测量升级为新的防御机制或部署验收，也不把判断写成无风险。 |
| `08441` Religious Bias；`08951` Ethical Logic；`09012` Aesthetics | 宗教/道德/审美任务的特定分数或提示方式不单独定义可迁移的系统评价。艺术题集的判断结果受主观标签与领域任务限定；不由方向性结果推出一般对齐或视觉推理。 |
| `08460` Video Description；`08468` SA Merge；`08566` lightweight TTS | 事件图接视频字幕属于特定描述组合，未证通用时序状态；选择性 attention 权重合并仅在儿童 ASR 的迁移对照，未解对其他 support 的适用；轻量 TTS 摘要在说话人/内容自蒸馏和部署数字间无独立一致条件，不采用语音克隆步骤或一般成本推断。 |
| `08484` CORD；`08547` Reforge/OMEGA；`08591` OpenMLDB；`08695` Streaming VQ | 多核实时 DAG 共享资源模型、GNN 图邻域缓存、通用在线特征及推荐索引均有自己的系统价值；给出的负载分别不承担大模型的状态/KV 语义、训练或 AI 主线的检索证据需求，没有可直接改变采用结论的实验连接，不通过类比引入。 |
| `08523` Doc-Guided Sent2Sent++；`08540` Knowledge Prompt Chaining；`08597` Dynamic Knowledge Integration；`08686` KG-RAG4SM | 句段摘要/机器翻译、串行提示注入、常见检索+编码+适配及 schema 匹配，是已知路线在指定任务的组合；不是一般记忆更新、取证权限或可迁移模型设计证据。 |
| `08545` T2VEval；`08838` ToMATO；`08913` RAID shared task | 主要是新任务样本、自动评分与分数；首项和 ToM 都依赖各自评估定义（如综合视频质量、角色模型自述），还不能分离普遍评价盲区。`08913` 已知域/生成模型上的分数也不授权未知域，非新的部署分布证据。 |
| `08598` LlamaRestTest；`08600` AutoRestTest；`08814` SAIF | 以用例/缺陷搜索或对抗输入流水线为核心，不复述实施策略。没有本项目防守系统机制的新证据；保留边界：防御验证必须人工确认授权范围及独立验收，不从所测覆盖推通用安全。 |
| `08604` Gaussian Shading/EDICT；`08760` INTA | 前者对固定水印逆过程作替换仅报该协议的小幅恢复提升，不改变身份/检测保证；后者是网络配置专用翻译/语义验证，未与可迁移、独立的 Agent 权限或执行提交对照。 |
| `08641` CoT sentiment；`08669` SPEQ；`08717` InfoHier；`08778` DNA-MARL | 单类情感任务的 CoT 消融不支持一般推理边界；连续控制的高 UTD 调度、静态层次聚类方案和网络化奖励博弈都未建立与目标 LLM/Agent 服务链的可核证据。 |
| `08821` OOD Learnability；`08861` GPVL；`08885` Heterogeneous Distillation | 前者针对 PAC OOD 普通判别假设，未连接大模型支持与部署判决；GPVL 有 3D/语言与轨迹方案，但摘要给的是 nuScenes 任务管线组合与指标，未确立可复用闭环／动作提交；后者是特定跨视觉 backbone 的特征蒸馏设计，未证可泛化训练/部署边界。 |

以上和 PRE 代表排除按来源/主题抽样复核；不是分类目录其余条目的全量判断。实际原始范围是当前 687 个登记身份中的主题相关标题与 75 个精确摘要，另加按需/官方发布及延迟线索。家族计数只用报告候选，Aegis 与日期保留项不计。
