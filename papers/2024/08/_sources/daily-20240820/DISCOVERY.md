# 2024-08-20 Daily：发现与筛选记录

窗口是北京时间 2024-08-19；2026-12-03 04:54–05:08 +08:00 执行原件核验。研究取舍、证据及待独立验收状态在[日报正文](../../20/README.md)，不由本记录代签。

## 原榜与停止条件

[CS 官方原榜](https://web.archive.org/web/20240819022037id_/https://arxiv.org/list/cs/new)保存的公告标 Monday, 19 August，260 New / 39 Cross / 214 Replacement；归档定位 `VMIFVPYL5OOAKVA76DCEZO66KYDZO2WA`。2024-08-19 02:20:37 UTC 是归档捕获时刻，不是论文发表时刻：官方公告日程在纽约前一日晚间，和当日的自然日通过归档原件交叉确认，落在北京时间 08-19。不用 ID 大小、提交时间或后来的会议日期定归属。只用这一个公告页及 New、Cross、Replacement 的各自结尾，不跟下一日页面。`/private/tmp/asd-julaug24.Wfv7wY/20240819.html` 有原件，`browse.rb` 按分类拆三栏、取 ID/题摘；原链接可独立恢复，不依赖临时路径。只覆盖 CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 的限定主题，三栏展示量不计入候选。

- 按题摘中常见系统语汇与同义语发现：`language/foundation/multimodal model`、`training/data selection/tokenization/attention/MoE`、`KV/cache/draft/speculative/quantization/reconfigur/GPU`、`vision-language/image generation/diffusion/codec`、`agentic/routing/RAG/judge/format`；在限定分类原榜上再浏览相关标题，补出 SelectLLM、Syllogistic Reasoning、FaST、模型增长与 ABQ 等不能只由一个术语覆盖的设计。跨分类用 arXiv ID 合并。读可能相关的完整题摘，随后按必要变化看对应版本而非顺读每篇。没有给所有不相关文献建队列。
- 拟入选逐项核当前摘要页的版本记录和 Comments，对照日榜 New/Replacement。08/19 的 19 个入选 v1 只取 v1；HTML 缺失的 `2408.08541` 用 [14 页 v1 PDF](https://arxiv.org/pdf/2408.08541v1)核 §3–6、Table 1 和 Limitations，未代用 2025 后版。重要修订仅核以下精确 diff，不新增原家族评分。原稿中「无效 JPEG 字节串后处理」没有独立失败率证据；仅 v1 §3.2 稳定元数据补回有据，任意输出须验证是工程推论。
- Rubick [arXiv v1](https://arxiv.org/abs/2408.08586v1) 与 [作者关联仓库](https://github.com/AlibabaPAI/reconfigurable-dl-scheduler)是可区分工件，仓库页面嵌入 `createdAt` 为 2024-10-31T01:47:34Z；同名检索确认 [MLSys 2025 会议正文](https://proceedings.mlsys.org/paper_files/paper/2025/file/270339c997293ca2988c62f4308e389f-Paper-Conference.pdf)是后来事件，未找到早于当日原榜的完整同题报告。没有把代码或后版当 v1 实验复现证据。
- [Salesforce 项目页](https://www.salesforceairesearch.com/opensource/xGen-MM/index.html)的 05-07 模型 v1.0 卡、07-24 MINT-1T 和 08-19 的模型 v1.5、数据、微调代码是不同发布日期；完整 [xGen-MM 报告 v1](https://arxiv.org/html/2408.08872v1)由 08-19 New 归属；同家族只计一个。本日不借用后来视频项目或会议内容。

## 代表性排除和修订核对

| 分层 | 原始定位 | 处置依据 |
| --- | --- | --- |
| 论文重复及 Agent 评价边界 | [Plan with Code v1](https://arxiv.org/abs/2408.08335v1)、[前稿](https://arxiv.org/abs/2407.02742) | 当前页报 substantial text overlap；前稿已经有同一 DSL 及 RAG/微调的 700 API 测试。后稿未见 API 的指标主要是相似度；已有 compilation/syntax 相关不等真实 workflow 依赖和效果，不以题名改动或局部数字重开。 |
| 视觉压缩执行 | [PQV-Mobile v1](https://arxiv.org/html/2408.08437v1#S3) | 有设备测量，整体收益同时包含剪枝、量化、移动端导出/后端设置；现有 pruning/PTQ 组合无独立新接口或适用域的直接证据，不把总体时间当联合策略证明。 |
| GPU 工程 | [HiFuse v1](https://arxiv.org/abs/2408.08490v1) | 题摘的合并异构顶点特征和 CPU 构图专用于 mini-batch HGNN；未见其独立机制会改变本路线的训练、推理或系统决策，GPU 合并/overlap 类比不构成贡献。 |
| 评价榜单及综述 | [Domain-Specific Evaluation Sets v1](https://arxiv.org/html/2408.08808v1#S5)、[多模态 benchmark 综述](https://arxiv.org/abs/2408.08632v1) | 域采样和 separability 的指标有参考价值，但 §5 以现有整体榜单的 Arena agreement 作为主要一致性依据，并不验证各域独立人评有效性；未确定改变 rubric、测量或选择的必要差额。综述主题覆盖是索引而非新证据。 |
| 同日候选边界 | [FLEXTAF v1](https://arxiv.org/abs/2408.08841v1)、[PEDAL v1](https://arxiv.org/abs/2408.08869v1) | 前者表格格式模型选择或投票相对固定模板，未从完整题摘确定有独立于题型与更多生成预算的机制；后者重用示例多样性和自集成，未见在相同预算下新增采样/验收契约。未拿 08656 的输出格式证据替任何输入格式项。 |
| 研究边界与信号安全 | New `2408.08661`、`2408.08619`；[Rare Disease QA](https://arxiv.org/abs/2408.08422)、[Sepsis Alerts](https://arxiv.org/abs/2408.08316)、[Inverse design](https://arxiv.org/abs/2408.08526) | 安全线索只做身份、主题和边界判定，未取成员识别、可利用细节或复现；医疗和领域逆设计未建立本项目长期主线。`2408.08435` 未确认可与暂停边界安全分离，按正文 §5 隔离，未用指定 OpenReview/替代路径。 |
| 撤回及纠错信号 | [ICL prompt format 当前版本页](https://arxiv.org/abs/2408.08780)、[v3 公开撤回说明](https://arxiv.org/abs/2408.08780v3) | 提交史为 v1 08-16、v2 08-20、v3 08-22（标 withdrawn），随后为 2025 v4–v7。初步可由 v1 §2.3–2.4 的描述/随机词对照讨论格式混杂；v3 的 Comments 明示实验数据有误，未指出具体表或数据，不能证成该 v1 对照仍可信。移出候选并保留纠错重开条件；未读撤回版方法或采用后来结果。 |
| 有实质修订 | [Ada-KV v2](https://arxiv.org/html/2407.11550v2)、[v3](https://arxiv.org/html/2407.11550v3)；[DopQ-ViT v1](https://arxiv.org/html/2408.03291v1)、[v2](https://arxiv.org/html/2408.03291v2) | 第一项的主要实验和预算机制已存在；新披露是变长 heads 展平 custom CUDA 接口。第二项从中位数邻域的搜索/区间均值改为直接中位数；是算术协议改变，不能把 v2 新表当 v1 对照复现。按本窗 Replacement 录入，各家族不重评。 |
| 当窗替换非实质 | [MMAU v2](https://arxiv.org/html/2407.18961v2)/[v3](https://arxiv.org/html/2407.18961v3)、[ICL Data Generation v1](https://arxiv.org/html/2402.02212v1)/[v2](https://arxiv.org/html/2402.02212v2)、[NatLan v1](https://arxiv.org/html/2408.03544v1)/[v2](https://arxiv.org/html/2408.03544v2) | 对比去掉页面模板、参考文献后原正文的 section、段落和表行。MMAU 只剩表头/展示变化；ICL 两版的正文段与表行一致；NatLan 有图注、措辞及 Transferor 组织名称更新，没有决策、控制或结果变更证据。 |
| 机构非机制命中 | [千帆平台更新 2024-08](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)；[智谱新闻 p3](https://www.zhipuai.cn/zh/news?page=3) | 08-19 千帆 Go SDK 新覆已有模型服务/管理/调优 V2/压缩/Prompt/批量预测 API，没有新训练或压缩算法；智谱合作稿没有可复查的基座或系统设计。前后日期的相关内容不搬入本日。 |

## 机构原件停点与限制

- OpenAI 用完整 RSS 的 pubDate 转 UTC+8，停在 08-16 一条与 08-20 一组；GPT-4o fine-tuning 在 08-20，不看标题排名迁移其日期。Anthropic 研究回顾在 07-31 的「August」到 09-06 的「September」之间；平台 API 历史的精确日期 08-14/19/22 有记录。只处理 08-19 的 GA 接口差额，不重复立 07-15 事件。Google Research 月页的日期夹口是 08-16/21；DeepMind News p9 的相关八月索引原文显示 [08-02](https://deepmind.google/blog/mapping-the-misuse-of-generative-ai/)，仅用来定位日期。FAIR Publications p13 目标条之间无 08-19。各检查仅覆盖公告列，不断言研究机构没有未列工件。
- Qwen RSS 08-09/29；DeepSeek API 08-02/09-05；Kimi 官方博客 08-07/09-02，API log 07-31/08-28。只核前后公开技术条目，GitHub 组织页用于找具名早期工件，不将当前活动排序当历史完整性。
- Seed 论文接口 `article_type=1&publish_year=2024&count=20&page_token=0`、`20`、`40`：英文可见条数 19、18、10，最后明确 `has_more=false`。夹住本日的分页中，相关项目是 07-29 ByteCheckpoint 和 09-13 Seed-Music（目录日期；不移作论文首公开证明）。`article_type=2` 对应英文 token 0 返回 2 个可见技术机构条、最早 10-11，token 20 无列表且结束；中文 token 0 有 2 条，后续无列表。补看官方模型与技术入口和具名 dated artifact（如 [Seed-Music 项目](https://seed.bytedance.com/en/seed-music) 09-18），限制仍在老博客，不拿 API 总数比可见数证明本日全量零。Z.ai Research 只显示更新期条目，用 [LongWriter 官方仓库](https://github.com/THUDM/LongWriter) 08-18 vLLM 兼容公告及新闻 p3、[官方模型动态](https://www.zhipuai.cn/en/news/69) 09-12 解旧目录；不对档案缺页主张覆盖。MiMo 官方首批项目/技术报告为 2025，登记源历史不适用。MiniMax 用中英文 Blog 与 08-31 发布原文，未获历史逐日清单；限制在正文 §5。
- 日期补检四组词为“基座/预训练/报告”“推理/量化/GPU”“多模态/生成”“Agent/评估/检索”，限定机构发布域和 08-19/相邻一天来判断来源是否跨窗；搜索结果仅定位。按需只为 Rubick 的公开日期核一个 MLSys 原件。暂停来源不以网络错误重分类；没有查每周组或外推至其他日期。

初批准入已分层交给独立复核者校准；本记录仅保留实际原件与处置，不声明日级通过。
