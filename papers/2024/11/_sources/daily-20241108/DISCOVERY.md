# 2024-11-08 Daily：发现与语义筛选

窗口：北京时间 2024-11-07。检查启动：2026-12-02 18:03 CST (UTC+08:00)。

独立定点复核 [千帆长页](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)，只取 `2024年11月` 到 `2024年10月` 标题之间。当日 4 行：新增 Role 对话数据、蒸馏样板、支持更多模型版本的 SimPO，以及包含任务 ID 删除批量预测作业的接口更新。日志可证明所列平台入口，不给数据兼容的精确边界、删除与取消的状态机或 SFT/SimPO 新效果；不准入为可迁移设计证据，不抵销文心研究目录历史缺段。

## arXiv

- [Computer Science 原始公告镜像](https://web.archive.org/web/20241107024620id_/https://arxiv.org/list/cs/new)：原页标题 `Showing new listings for Thursday, 7 November 2024`；分页为最多 2,000 条，公告页眉 `Total of 663 entries`，新稿 336、跨列 48、替换 279。Wayback `Memento-Datetime: Thu, 07 Nov 2024 02:46:20 GMT`，是快照时间而非论文公开时刻。首个 GET 中途观测止于 `item518`；HEAD 声明 1,973,938 bytes，复取同一快照 Range `0–899999`、`900000–1699999`、`1700000–1973937`，实收 900,000+800,000+273,938，拼接按原序 `item1`–`item663` 连续且有 `</html>`。直接公告定日期，arXiv abs 的 submission 早于该日不构成冲突；不将快照或 DOI 登记时刻称为首次公开实际秒数。
- 主题：`cs.CL/LG/AI` 的模型结构、数据/训练/后训练、上下文、推理、评估和 Agent；`cs.CV/RO` 的多模态流式/生成及世界模型与动作；`cs.AR/DC/PL/OS/PF` 的加速、训练执行和 serving；`cs.IR/MA` 的检索、状态和协作。使用同义标题路由，再读相关/含糊命中完整题摘。宽榜和替换组都不是逐篇队列。当前不采用 AI for Science；用户暂停的来源/材料隔离，不查转引或镜像。

## 首批题摘校准

独立复核者 `/root` 同意以下六个命题进入相应证据审阅，须分别限保护传输净费、模拟依赖正确性、草稿覆盖与核验成本、效果校准、可比代理、因果时刻与接口。

| arXiv v1 | 约束 → 原文增量 → 被改变的选择 |
| --- | --- |
| `2411.03357` | 机密 GPU 传输开销未必只能串行承担 → 提前计算预计需要的加密传输并在误判时保守回退 → 区分保护合同与可流水的开销。只研究防御性保护与调度。 |
| `2411.03519` | 全局 tick 屏障制造无关等待 → 动态追踪真实代理依赖后乱序运行 → 核什么条件下可改变同步成本而不改模拟语义。 |
| `2411.03786` | 无训练 n-gram 的 top-1 候选通常弱 → 模型权重估计与上下文两路候选用并行分支验证 → 单命中与受预算限制的 top-k 覆盖要分开。 |
| `2411.03923` | 表面 n-gram 重叠不足以解释指标膨胀 → 根据候选划分中的实测下游表现校准指标 → 污染 detector 不宜共用固定阈值或匹配统计量。 |
| `2411.03934` | 单块局部重构默认忽略下游传播和跨块权重耦合 → 分开对照联合块与下游激活目标 → 重构窗口/损失不能只凭块内误差决定。 |
| `2411.03628` | 离线全视频 QA 允许使用未来观察 → 时间戳处截到可见前缀并拆视觉、视听和交互记忆 → 不按离线视频分数验收同一流式接口。 |

代表排除：`2411.03417` 自愿投稿者的 Checklist Assistant 使用体验，作者不能将修订效果归因于助手；无主线执行或评估机制增量，不核潜在操弄复现。`2411.03562` Kaggle 竞赛闭环的成果不能将增益归因于通用 Agent 的嵌套经验或跨任务持久记忆，不采奖牌为机制。`2411.03644` 标题中的 online server 并非调度机制，题摘仅通过筛除任务和分阶段训练整合多任务，不提供可独立识别的新 serving 机制/假设边界。均按完整题摘停，无须为排除补读日期。

## 日期纠正、替换与排除

- 当窗 13 个唯一 v1 的日期来自原榜 New 分段与现行 exact v1/abs 身份，不用 submission 当公告。定点复算 DataCite 关联 DOI 的 `registered` 时，原字段也都在 2024-11-07 UTC（换算后仍是该北京时间自然日）；已持直接榜单，未把登记值当成另一份正式公开时刻保证。
- `2411.03538` 在 arXiv v1 前已有同作者 [Part 1（08-12）](https://www.databricks.com/blog/long-context-rag-performance-llms) 与 [Part 2（10-08）](https://www.databricks.com/blog/long-context-rag-capabilities-openai-o1-and-google-gemini)：同三任务、固定检索后增大长度的曲线、长窗反退和拒答/错答分项；[Workshop 版致谢](https://openreview.net/pdf?id=Le9anH3kv1#page=6)也明确这是较早版本。不因汇成 arXiv 稿而把核心再次入选；未见本文据以采用的判断独立新增。
- 论文有公开议程的具体线索时，用 [OpenReview 精确题名 API](https://api2.openreview.net/notes/search?term=StreamingBench&content=title&limit=6) 匹配会议根记录（不是 DBLP 镜像）。[字段说明](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)将 `odate` 定义为公开日，不用 `cdate` 或代表接受的 `pdate`。读取根记录的对应题名/摘要、目标 arXiv v1 的同核心命题，与 [ICLR 2025 公开评审安排](https://iclr.cc/Conferences/2025/AuthorGuide) 做有限交叉核。个别历史 edit 接口返回挑战，未声称更早全文与 v1 逐字相同；只处理可判别的重现核心，不凭日期字段判版本全文相同。

| arXiv | 已公开会议根记录 | 日期（BJT）与共同核心 |
| --- | --- | --- |
| `2411.03628` | [ICLR `qnAZqlMGTB`](https://openreview.net/forum?id=qnAZqlMGTB) | 10-04；StreamingBench 的有时刻前缀与实时/全源/上下文三分，不按 arXiv 再收 |
| `2411.03766` | [ICLR `BWS5gVjgeY`](https://openreview.net/forum?id=BWS5gVjgeY) | 10-04；数字表示×任务、从头训练与已有模型微调对比 |
| `2411.03855` | [ICLR `UAKnJMIBwf`](https://openreview.net/forum?id=UAKnJMIBwf) | 10-04；搬 Transformer PEFT 与 Mamba 特定状态的对照 |
| `2411.03884` | [ICLR `CbpWPbYHuv`](https://openreview.net/forum?id=CbpWPbYHuv) | 10-04；PolyCom 组合表达率及密集/MoE 训练对照 |
| `2411.03990` | [ICLR `OheAR2xrtb`](https://openreview.net/forum?id=OheAR2xrtb) | 10-04；弱化逐步等变而保持轨迹级等变 |
| `2411.03993` | [ICLR `fmWVPbRGC4`](https://openreview.net/forum?id=fmWVPbRGC4) | 10-04；人类知觉比较单元轴/稀疏字典与功能性证据分离 |
| `2411.04013` | [ICLR `49v8meXjHS`](https://openreview.net/forum?id=49v8meXjHS) | 10-04；softmax 期望、lazy Gumbel/近邻和梯度估计 |
| `2411.04097` | [NeurIPS `UFRZHFYW8e`](https://openreview.net/forum?id=UFRZHFYW8e) | 11-06；用局部区域检测 VLM 伪关系并以区域损失抑制 |

前七条的 `odate` 值是 `1728008565725`（UTC 2024-10-04 02:22:45.725），末条 `1730873935380`（UTC 2024-11-06 06:18:55.380）。含现有 arXiv 对照内容不代表本窗采用；[部分精确 v1 笔记](./EVIDENCE.md)保留已读的实证边界供其日期归档时定点对照。

- 替换组不复查普通修文。具名信号：[ELASTIC v3](https://arxiv.org/abs/2408.09380v3) 在本窗公告列入，作者以实验不足撤回；该版本无候选、评分或 Books 使用，不作访问失败。之后可能有其他版本，不能拿来回填本窗撤回版。[OpenFactCheck v2](https://arxiv.org/abs/2408.11832v2) 与 [v1](https://arxiv.org/abs/2408.11832v1) 同名作者、三模块摘要与同一 arXiv overlap notice；当窗可见变化是 demo 的 submitting→accepted 与页数；没有明确新增机制，不因 overlap 做全版对照。SimpleFSDP `2411.00284`、HOBBIT `2411.01433`、SuperClass `2411.03313` 只有替换/既有机制题摘，没有具名修复、兼容性、反证或实质变化信号，不重审既有机制。可明确归为攻击/侵入或科学应用的项目按安全/阶段边界停止，不寻实现复现；候选 PipeLLM 只核防御性传输排程对照。
- 其他代表性题摘：`2411.03350` SLM 调研/命名分类，不带改变选型的可比结果；`2411.03356` 是企业表推荐的相似度数据合成，例证限表推荐；`2411.03397` 的参与 Agent 在社交讨论中自行选择发言时刻，示例没有给出并发状态一致性或稳定运行条件；`2411.03455` 以自动代码改进单例展示可观测性框架，无可迁移诊断机制/边界证据；`2411.03540` 从既有室内扫描及启发式描述扩大 3D 引用样本，当前贡献是任务资源，不证明闭环动作机制；`2411.03572` 组合图检索/GNN 与生成，只报告任务指标而不能说明哪类图结构新约束改变；`2411.03686` 是用 EXP3/DQN 的通信网络切片优化，不是模型推理/训练调度；`2411.04077` 把 POPE 扩为存在/属性问题，题摘未提供足以改变一般评估干预的对照，不为任务覆盖数量入选。另按题名跳过明确的医疗、分子、气候等任务；不做无关题摘或全修订扫描。

## 官方来源查询与停止点

- 本次主题杆：官方域、`2024-11-06…09` 作发布日期的邻段（不把搜索日期当窗口），分别加训练/模型/推理/长上下文、多模态生成、Agent；返回现时结果时不扩扫，只找 2024 邻项、原始正文或特定日期目录。日报 §2 给出核到的实际原件和未恢复范围。Google 具名在窗 Blog 的输入是 schema.org Web dataset 元数据、人工标记的数据关系、GBDT/T5 对照；改变的是搜索表的去重/版本关系识别，不是模型架构、训练语料版本或可泛化 RAG 链路。OpenAI Windows 记要的相机输入 UI/快捷键不是多模态感知模型、训练或推理机制。
- [旧 ERNIE 技术博客的邻近快照查询](https://archive.org/wayback/available?url=https%3A%2F%2Fernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20241107) 返回最近档 2025-06-30，无目标日。MiniMax [英文](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fblog&timestamp=20241107) 与 [中文](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimaxi.com%2Fblog&timestamp=20241107) 各只回 2026-06 邻近快照；已查今日可公开技术入口、域名日期查询与现有 Hailuo 线索，不能凭缺档签发当日确定性覆盖。
- [SVDQuant 作者项目](https://hanlab.mit.edu/projects/svdquant) 与 [Nunchux README](https://github.com/nunchux-ai/nunchaku#news) 的 `[2024-11-07]` 项是有意义的非 arXiv 发布线索。该条没有时区，论文提交和次日公榜不能反推作者发布的北京时间。[ICLR 根稿 `vWR3KuiQur`](https://openreview.net/forum?id=vWR3KuiQur) 的 `odate=1728008565725` 是 10-04 的更早论文公开证据，不是 Nunchaku artifact；[模型仓库 dev](https://huggingface.co/api/models/mit-han-lab/svdq-int4-flux.1-dev) 与 [schnell](https://huggingface.co/api/models/mit-han-lab/svdq-int4-flux.1-schnell) 的创建均为 11-25 UTC，也不证明 11-07 的 release。仅直接带时区的作者/提交托管发布原件或明确 BJT 日期恢复此项；源码提交日期、仓库当前文本或后来的复刻不等于当时公开见证。
