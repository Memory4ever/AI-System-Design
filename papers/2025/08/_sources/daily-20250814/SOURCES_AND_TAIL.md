# 08-14 · 机构时间切片与公告后批

只核 2025-08-13 BJT。各项是来源/版本可核边界，不将材料发现时间改作公开日；未请求混元，不用 Catchup。

## 两条具名时间冲突

- **OpenAI GPT-5 System Card**：[8/7 发布页](https://openai.com/index/gpt-5-system-card/)的早版 PDF 直接链接现在是[官方替代通知](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/openai-system-card-update-notice.pdf)，落款 8/13，明确指向[当前 canonical PDF](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/openai-system-card-aug13.pdf)，也是 8/13 日期标识。为早版比对查 canonical URL 的 Wayback availability（目标 20250807000000）只得到 08-23 07:59:19Z 的后档；官方通知不列修订清单，拟核的 8/7 正文没有恢复。不由当前 PDF 内容倒推当时差额，不将 8/13 的标签改成 BJT 精确公开时刻；恢复可定日的旧版或官方逐项更改记录时才核技术差额。Help 连接器产品说明不入研究候选。
- **Seed M3-Agent**：官方[原条目](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/seed-m3-agent.html)与[论文档首批](seed-type1.json)都标 08-13（CMS 是日期粒度），匹配作者身份，目前均链向 arXiv。独立的 08-14 官方 CS 原榜却在 New #314 首列该 ID；[目前项目页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/m3-agent-project.html)有可读机制解释但无该历史日发布时间。[Control](m3-control-history.json)和[Memorization](m3-memorization-history.json)作者制品历史表明两个初始/上传提交都是 08-12 BJT，README 更新均在 08-14 BJT；[当前库元数据](m3-control-card.json)的访问状态不能回溯历史。目标官方条目的 Wayback 请求无快照，按当窗上限查 GitHub 官方作者提交史得到 403 后停止。现有证据不能定 08-13 已经公开完整相同正文；不把 8/12 上传当公开、不拿今天的链接倒填、不双收。只有可定日公开的早期同核心正文/作者实例，或明确标注差额的官方归属证据才重开。此处只保日期判断，不做模型权重下载。

## 已实查的日期切片

- [Seed 英文论文](seed-type1.json)和[英文博客](seed-type2.json)各为 2025 首面 18 项、next token 20；非置顶论文跨 Robix 09-01 → M3-Agent 08-13 → 08-04，博客跨 VeOmni 08-14 → 08-01。上下游发布日期角色已分列，月份不替论文首见时分；不扩大其它频道。
- [Anthropic 当窗 Research 回放](https://web.archive.org/web/20250813133434id_/https://www.anthropic.com/research)实取 [压缩原响应](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/anthropic-20250813-window.html.gz)，解压 284,133 bytes，对应 21:34:34 BJT。能复核站点和内嵌目录字段，但没有直接可定日的 08-13 研究条目；窗尾与实际日期化论文流仍须本日目录或具名原件，不把目录壳说成零命中。
- [Meta Engineering 第二页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/ai-meta-engineering.html)正常取得，历史标题切片尚不替 FAIR；FAIR Publications 以 20250813120000 定位返回 2026-10-06 滞后档，拒用。需要本窗日期化目录或具名当日材料。Google 八月 Blog 的 08-12/14 边界实际可读，不替 Google Pubs 和 DeepMind 的论文时序。
- [DeepSeek Research News](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/deepseek-research.html)与 [API Notes](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/deepseek-api.html)均实取，其所见 2025-08-21、05-28 为相邻带日记录；只签可见公司公告与 API 片段，不将它们代替所有学术论文或普通开发提交。
- [Z.ai Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/zai-research.html)与[发布说明](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/zai-release.html)实取，可见研究与产品入口，但未恢复 08-13 历史日期列表；08-11 具名 GLM-4.5V 模型发布不属于这一日。只有带窗内日期的原件或历史列表重开。
- [MiniMax News p6](minimax-news-en-p6.json)按原 UTC 时间转 BJT 为 08-22 → 08-11 → 08-05；[Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/minimax-research.html)与 [Agent Tech](../../../07/_sources/daily-20250719/minimax-agent-tech.html)实际响应没有该日可复查的技术时序。News 不能补这条缺片。

## 撤回与精确尾批

- Replacement 内 #157 [2507.17659v2 正式撤回](https://arxiv.org/abs/2507.17659v2)说明错误导致系统漏数据，Table 2 与中心结论无效；不取失效结果、不去问题脚本。08-14 公告另有 [v3](https://arxiv.org/abs/2507.17659v3)，同为撤回但备注是另一个事件，不倒填当前窗。
- Replacement 内 #167 [DynaSwarm v2](https://arxiv.org/abs/2507.23261v2)明确撤回、备注为 content error。本窗只作撤回资格处理，不能以标题重收 v1，不打开不必要的操作材料。
- New #133 [视频配音对齐](https://arxiv.org/abs/2508.08550v1)带 ACL2025 具名先后线索；先查论文集公开正文和当窗版本的共同机制，不从会期提前分配，亦不取声音识别或仿真教程。New #153 [DocThinker](https://arxiv.org/abs/2508.08589v1)与 #175 [Classifier Language Models](https://arxiv.org/abs/2508.08635v1)有可判机制信号，留待独立后批准入（布局/答案核验与分类标签段介入分别核实），不在此先判必要审阅完成。

对原榜补查容易漏过的控制、监督和分配措辞，实际读了指定 New #21/#90/#153/#169/#175/#293/#346 的题摘。追加到独立首批之外的技术提议：

| New / 原件 | 只拟核的实质选择 |
| --- | --- |
| #21 [MinionsLLM](https://arxiv.org/abs/2508.08283v1) | 将可执行行为树语法与环境动作支持用于生成训练数据，比较两种数据生产方案的语法合法性和任务成功，不能把语法树准入代结果正确。先核环境/任务、数据量和可迁移条件，不运行作者系统。 |
| #90 [Margin-Sigmoid / APO-hinge](https://arxiv.org/abs/2508.08466v1) | 改的是偏好对中哪些样本还有更新信号，而非简单扩大 margin；提议对照 APO-zero 同基座、长度控制及不利切片，确认各形式引入的监督方向。 |
| #153 [DocThinker](https://arxiv.org/abs/2508.08589v1) | 把区域定位等中间产物与最终答分开判，需确认哪一个奖励实际有隔离消融及未见文档边界，不评医疗、金融场景或“忠实推理”宣传。 |
| #169 [Dynamic Rank Adjustment](https://arxiv.org/abs/2508.08625v1) | 冻低秩不等动态混合全秩时期。检查模型和训练人口是否能支持 rank 恢复的跨规模结论；若只给不相关任务或没有可移用的设计对照则降为范围线索。 |
| #175 [Classifier Language Models](https://arxiv.org/abs/2508.08635v1) | 选择任务相关 token 和训练参数，推理不新增 adapter，不能由冻结多推性价比；查拆分 token 选择与稀疏更新的对照。 |
| #293 [Reasoning/Code Agent separation](https://arxiv.org/abs/2508.08882v1) | 对工具数学求解拆角色和监督，并提供一体/分工对照；只核预算、输出正确与任务边界，不采可复现的风险工具流程。 |
| #346 [Multi-scale Motion Tokens](https://arxiv.org/abs/2508.08991v1) | 时空分尺度量化可改变动作生成接口，先看是否有内容编辑与同预算的编解码对照，而非领域样例的主观效果。 |

Cross 窄主题补检的三条候选词命中为 #437 分布式天线上行、#444 金融订单簿生成和 #454 通用瞬态噪声补洞；前两者不映射项目主线，第三条仅主旨语音恢复，需核是否涉及可迁移基础声学模型或只是修复流程。这里仅点查三条，不宣称 50 条全审或跨分类无漏。

## 第二次具名补漏

沿同一原榜，标题筛选增加 distillation、reward model、retrieval drafter、辅助计算和 selective sharing；只围绕实际会改变评价或设计的命题补全文必要域，不把训练、推理、医疗或安全词命中变成全文队列。当前另求独立准入：

| 位置／精确版本 | 窄增量与必要反侧 |
| --- | --- |
| New #384 [READER](https://arxiv.org/html/2508.09072v1) | 检索草拟分支与已有神经草拟合树，仍由目标核验。更深获准分支与批对齐的 KV 传输成本互相独立（§4.5）；Table 3 速度不能脱离模型、草拟器和负载，先核第48章是否已覆盖检索分支＋状态费用。 |
| New #232 [SARM](https://arxiv.org/html/2508.08746v1) | 序列级稀疏读出让奖励模型的中间决策可诊断；Table 2 同参数随机映射 68.4、token 级预训 71.5、作者序列版 73.6，止于 RewardBench 2 分数和可读出不能证明忠实；不取操纵方向、样例或运行步骤。 |
| New #179 [AME](https://arxiv.org/html/2508.08644v1) | 用对齐后的图文空间组织边界样本来做蒸馏；Table 4 的平均与 EuroSAT 幅度不同，需区分共享投影、重组和两视图不确定性的实际对照。只判受测视觉分类/迁移，不推通用 VLM。 |
| New #71 [ReLSum](https://arxiv.org/html/2508.08404v1) | 将压缩放到索引侧而非让每次 rerank 读完整文案，回报直接问下游排序；Table 3 离线尾部与 Table 4 线上 14 天生产对照是两种人口。需分离文档、查询与评分器输入，不能从摘要分质或点击推生成时延。 |
| New #79 [Selective KV-Cache Sharing](https://arxiv.org/abs/2508.08438v1) | 仅保防御/隔离策略的安全与吞吐权衡和误判代价，不读取、记录或重现实验中攻击、时序探针或输入推断方法。按精确 v1 区分全共享、租户隔离和论文限定的要害内容不共享；不把作者实验当保密保证。 |

Replacement 榜位下列写全榜序号。只对读有机制、评价、可靠性或纠错信号的精确一对版本，不重算家族分：

- **#530 [AdEval v5](https://arxiv.org/abs/2501.13983v5)**：08-13 原榜与精确 v5 从提交记录绑定，原始作者评论自述数据/方法有严重学术问题。v5 的当前状态不标正式撤回；v2、v4 才标 withdrawn。作为明确可信度告警隔离中心证据，不能再用其主张支撑数据污染评价，亦不据原站评论裁决超出论文的指控。
- **#652 Echo [v2](https://arxiv.org/html/2508.05387v2)→[v3](https://arxiv.org/html/2508.05387v3)**：比对正文，v3 加 Qwen3-30B-A3B-Thinking-2507 的 Sokoban 与对应结果，补异构部署的一个受测 MoE 点，不是新的同步协议。版本内仍区分逐轮顺序路径和异步提案，后者不可借用前者的收敛。作为当窗有实质反侧的修订候选。
- **#641 Dynamic Mask Sparse Attention [v1](https://arxiv.org/html/2508.02124v1)→[v2](https://arxiv.org/html/2508.02124v2)**：Table 2 的 SDPA backend 比较口径在 v2 明示；v2 §6 把 Discussion 改成 Analysis 并新增 Fig. 8/头分工分析。RTX 4090 的 kernel profile 与 Qwen3-1.7B 架构训练和热图是不同证据。把分工现象留在描述性范围，不把加图当普适机制。
- **#685 Klear-Reasoner [v1](https://arxiv.org/html/2508.07629v1)→[v2](https://arxiv.org/html/2508.07629v2)**：规范化可读正文差分仅新增作者行，无本窗新 clipping 机制、任务或结果。2026 v3/v4 不开。
- **#686 Semantic Caching [v1](https://arxiv.org/html/2508.07675v1)→[v2](https://arxiv.org/html/2508.07675v2)**：规范化对照为 affiliation 与一处重复的公式渲染，保留量的同一上界不变；未见本窗新的 admission/online 学习证据。2026 v3 不开。
