# 2023-05-02 首批准入校准请求

作者停点，非独立复核。北京时间来源窗 2023-05-01，UTC 半开区间为 `[2023-04-30T16:00:00Z, 2023-05-01T16:00:00Z)`。

[arXiv 当期 CS 综合公告](https://web.archive.org/web/20230501023709id_/https://arxiv.org/list/cs/new)批次页明确标 Mon 1 May，显示 1–432，New 255 / Cross 39 / Replace 138。与 [2023 版日程](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)周日 20:00 EDT 对应 BJT 周一 08:00；不拿提交时间当公开日。以 ROADMAP 的模型训练/优化/评测、检索与 Agent、GPU 编译执行、多模态基础模型及生成和机器人行动收窄；12 类主题命中 52 条（New 37、Replace 15，未作为全文队列），另待有界标题补检、新修订信号与尾项。下列提案与代表性排除均读完存档的标题和完整摘要。

日登记查询 `20230501.datacite.json.gz`（2026-12-25T09:20:54.020743+08:00），按两个相邻 UTC 半开子窗 sort=doi，五页 603 条。列表响应精简省去工具需要的 `relationships.client`，不能给 `client_mismatch` 的条目打组合证书；已有公告直接依据。[2304.15004 精确 DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2304.15004)实核 `arxiv.content` / `findable`、v1 提交字段 `2023-04-28T17:52:11Z`、登记字段 `2023-05-01T01:01:13.000Z`；日程下界与登记上界均落在 BJT 05-01，供已阅公告交叉检查。

## 请主协调先校准

| 拟入选 v1 原件 | 约束 → 增量 → 待核的选择 | 拟归属与预核 |
| --- | --- | --- |
| [2304.15004：Emergent Abilities a Mirage?](https://arxiv.org/abs/2304.15004v1) | 指标越过阈值常当成能力突变 → 固定输出只改变 metric 可制造或消除跃迁 → 将能力形成和评价曲线的非线性分开核验。 | WORLDVIEW-LLM-INTELLIGENCE；拟 3+2+3=8。Ch8 已引用该论文，须确认正文是否实际承载固定输出/有限样本的反证，不先申请改书。 |
| [2304.14767：Dissecting Recall of Factual Associations](https://arxiv.org/abs/2304.14767v1) | 参数存储位置不解释读出 → 通过 attention 路径干预拆成 subject enrichment、关系传播与属性抽取 → 定位应分别比较写入与读出。 | WORLDVIEW-REPRESENTATION；拟 2+1+3=6，核干预、模型及提示形态。 |
| [2304.14802：ResiDual](https://arxiv.org/abs/2304.14802v1) | Pre-LN 训练性与 Post-LN 表示差异不是同个约束 → 预/后归一化独立残差通道共存 → 不把 LN 位置写成单轴二选一。 | MODEL-TRANSFORMER-LAYER；拟 2+1+2=5，核下界假设和机器翻译对照，不能外推通用 LLM。 |
| [2304.14999：PEFT Strengths and Weaknesses](https://arxiv.org/abs/2304.14999v1) | 参数更新少不能推出更少训练步 → FLAN-T5 统一基线扫样本量，低数据下报更慢收敛 → 同资源口径区分参数、步数和质量。 | TRAIN-LORA；拟 2+2+2=6，只采用实际对照支持的范围。 |
| [2304.14732：Search-in-the-Chain](https://arxiv.org/abs/2304.14732v1) | 一次检索后生成很难局部核实多跳错误 → 将中间节点变为可检索的 query/answer 对，用检索验证、补全和追踪 → 比较单次输入拼接与逐步验证的预算、证据与失败路径。 | AGENT-RAG；拟 2+2+2=6，核相同基座/对照、反查条件和可追溯性是否只展示未评估。 |
| [2304.14933：Multimodal Model Merging](https://arxiv.org/abs/2304.14933v1) | 同任务类似初始化的参数插值未必扩展到不同模态 → 系统比较初始化、合并规则与架构，再在共享架构验证 → 迁移前先检查对齐的起点与结构。 | MULTIMODAL-REPRESENTATION；拟 2+2+2=6，需区分合并与合并后训练。 |
| [2304.14698：X-RLflow](https://arxiv.org/abs/2304.14698v1) | 贪心图改写拒绝暂时变慢的中间态 → 基于图编码的 RL 序列动作允许探索改写顺序 → 执行代价应和离线搜索预算一起计算。 | INFER-TENSORRT-LLM（当前 execution plan owner）；拟 2+2+2=6，仅采用比较表支持的负载区间。 |
| [2304.15010：LLaMA-Adapter V2](https://arxiv.org/abs/2304.15010v1) | 图文对齐与语言指令联合更新可能互扰 → 视觉 token 早层注入、指令/配对数据更新不同参数组 → 区分融合位置和训练梯度归属，不把外部 OCR/Caption 增益归给单一融合机制。 | MULTIMODAL-REPRESENTATION；拟 2+2+2=6，预核早公开项目说明、消融与评测口径。 |

待定点准入：2304.14953（CCpdf，可否从公开 PDF 语料推出可复用质量/吞吐预算取舍）；2304.14721（工业 Agent，先查是否有状态、动作反馈或可比较故障边界超出 REST 原型拼装）。

## 代表性排除

- [2304.14827](https://arxiv.org/abs/2304.14827v1)：比较 13 套句间关系数据和三类提示；摘要披露显式/隐式关系与对话解析差距，但主要为单一 ChatGPT 的任务基线，没有跨模型、结构或 evaluator 对照。请审是否遗漏足以修正既有评价设计的负证据，不能仅因是 benchmark 排除。
- [DeepMind ICLR 预告](https://deepmind.google/blog/deepminds-latest-research-at-iclr-2023/)在 04-27 公开，05-01 会期开幕并不是同一内容重发。会议正式批次为按需源，另核 [OpenReview ICLR 2023](https://openreview.net/group?id=ICLR.cc/2023/Conference)的日期含义，不把单日会议日程当作各论文首公开日。
- [Google ICLR 导览](https://research.google/blog/google-at-iclr-2023/)是本窗机构发布：[Google Atom 定界查询](https://blog.research.google/feeds/posts/default?published-min=2023-04-30T16%3A00%3A00Z&published-max=2023-05-01T16%3A00%3A00Z&max-results=50)的唯一条目，`published=2023-04-30T23:37:00.005-07:00`，即 BJT 05-01 14:37。正文是会务参与、研讨会、奖项和论文链接，而非新增机制；ReAct 与 DreamFusion 可由各自的 2022 v1 检查。后续仅查 05-01 正式批次的具名第一方线索，不能由会务日程推该批首发。
- [2304.09349](https://arxiv.org/abs/2304.09349)命中 Replace；当前官方历史可见 v3 提交 04-27 且标 withdrawn，v4 也 withdrawn。本窗公告直接定位撤回批次，撤回版本不入表、不采用；不从早版本恢复论文主张。

## 后续准入补件（完整题摘已读）

- [2304.14997 ACDC](https://arxiv.org/abs/2304.14997v1)：把人工电路枚举变为基于所测行为的子图筛选；重要边能否恢复受指标和替换基线约束。拟 `WORLDVIEW-REPRESENTATION`，2+2+2=6。核小模型行为回放与反例，不外推到全面解释。
- [2304.14936 KIE 评测去模板](https://arxiv.org/abs/2304.14936v1)：KIE 文档模板重复给出的是协议可量化反证，而非单模型排行榜；重划同模板族后两个模型族的 F1 降幅不同。拟 `PLATFORM-EVALUATION-SYSTEM`，3+2+2=7，待核组切分、统计量与是否与 Ch66 重复。
- [2304.14522 多元检索表示](https://arxiv.org/abs/2304.14522v1)：均值、方差向量和非对称分布距离把相似度从点表示变成可比较的比对算子；待核近邻变换、索引成本、召回对照。拟 `AGENT-RAG`，2+2+2=6。
- [2304.14856 UGR](https://arxiv.org/abs/2304.14856v1)：用 n-gram 标识把文档/段落/句/实体异构候选统一成生成目标，再以任务提示分配行为；待核撞标、条件和索引规模。拟 `AGENT-RAG`，2+2+2=6。
- [2304.14530 SeedSelect](https://arxiv.org/abs/2304.14530v1)：长尾概念生成并不只有再训练可选，噪声初始化选择显式交换参考样本和采样成本；待核对照的预算与评价。拟 `MULTIMODAL-GENERATIVE-PARADIGMS`，2+1+2=5。
- [2304.14473 Diffusion Prior for NeRFs](https://arxiv.org/abs/2304.14473v1)：稀视图 NeRF 拟合欠约束；对 NeRF 规整网格学习生成先验后用观测引导采样，待核与从图像域蒸馏及逐场拟合的实际区别。拟 `MULTIMODAL-GENERATIVE-PARADIGMS`，2+1+2=5。
- [2304.14979 MLCopilot](https://arxiv.org/abs/2304.14979v1)：以已有任务经验协助模型给新 AutoML 任务产出方案；摘要未明确计划可比性与执行反馈，待定点核经验表是否产生可复用的归因而非提示包装。
- 其余需比对的 Replace（只能由当时的期次和精确版本共同确认）：ChatPLUG v2、Visual Planners v2、Multi-Modal DBMS v2、π-Tuning v2、TC-GNN v3、Diffsound v2。官方 [TC-GNN 历史](https://arxiv.org/abs/2112.02052)及 [Diffsound 历史](https://arxiv.org/abs/2207.09983)显示旧版与当期提交记录；版本号与文件体积不证明实质变更。只补读影响机制的差异。

请独核首批拟入选与这一近线排除。作者将同时推进后续主题与机构定日核查；§6、Books PRE/POST 仍未签署，尚无共享写入请求。

### 主协调准入结果（消息回执，非整日验收）

主协调读完首批八项与 ACDC、KIE、Multivariate Retrieval、UGR、SeedSelect、NeRF 六项精确 v1 的题摘，通过限定主张的准入。特别限制：ACDC 是有限电路而非完整解释，KIE 需核真实模板重叠及 owner，Mirage 不能否认真实机制变化，ResiDual 限假设与机器翻译，Search-in-Chain 和 X-RLflow 只采普通检索/模型执行。MLCopilot 要核同任务执行与经验消融，2304.14827 要核跨设置失败是否改变评价设计；会议和撤回按原事件判断。此回执未签证据、Books 或整日。

### 2304.15010 事件分离

- [04-28 19:01:40Z 仓快照](https://github.com/OpenGVLab/LLaMA-Adapter/blob/1d8499110d8b161075c264ada023114c83fa31c7/README.md)已经宣布 65B 代码和 checkpoint，换算 BJT 是 04-29，不能归 05-01 或把资产发布当作论文原文首发。当前 README 的回顾条目把若干资产并列；不以它覆盖同期有区别的公告。
- [首次出现该论文链接的仓提交](https://github.com/OpenGVLab/LLaMA-Adapter/commit/9ab4d8bcf678a04ae6cf43c687a516693031564b)为 05-01 02:21:24Z，文字标 04-30 并指向 arXiv；只作身份互证，论文首发日期仍取同期 arXiv 公告。
- [评测位置偏差提交](https://github.com/OpenGVLab/LLaMA-Adapter/commit/8b7758f3127b3a53696b0f1dc2249f17f5d75476)的 Git committer 时间为 05-01 07:57:57Z（BJT 15:57），原 README 标签为 04-30。作者已披露第一回答偏差，但两字段不能确定纠错独立首公开，不单列为本窗事件，也不把纠错当重做的实验。证据只采用 v1 中不依赖 Fig.5 GPT-4 偏好读数的部分。
