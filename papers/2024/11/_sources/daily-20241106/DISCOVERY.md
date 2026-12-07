# 2024-11-06 Daily · 发现与口径

窗口：北京时间 2024-11-05 自然日。检查：2026-12-02T17:55:44+08:00。只复核本日，没有读取其他 Daily 或 Weekly。正文的候选表是本次最终的家族清单。

## arXiv：原始入口及停止边界

- 原件：[Wayback 20241105041750id_ 回放的官方 CS 新列表](https://web.archive.org/web/20241105041750id_/https://arxiv.org/list/cs/new)。HTTP 正文页首 `Showing new listings for Tuesday, 5 November 2024`；三段分别 757/757 new、107/107 cross、598/598 replacement，总 1462；页脚到完整闭合列表和 HTML，显示上限 2000，`more`/`all` 为不可点；ordinal **#1–757 / #758–864 / #865–1462**。该数字只是 CS 全榜的完整性，不是本项目筛选或候选数。
- 用条目的 subject 与标题收窄：主检 `cs.CL/cs.LG/cs.DC/cs.AI`（LLM、Transformer、训练与并行、KV、MoE、量化、上下文、对齐、推理和规划）；多模态 `cs.CV/cs.RO`（VLM、视觉 token、DiT/视频生成、世界状态、VLA）；系统 `cs.AR/cs.PL/cs.OS/cs.PF`（GPU、kernel、拓扑、编译、offload、队列与运行时）；`cs.IR/cs.MA`（RAG、证据定位、用户交互、Agent 协作）。交叉分类只去一次；补看这些主题的弱命名标题（如 hidden structure、noise scale、offloading、arena）。缩窄后以榜面完整摘要/清楚的范围标题作语义判断；不扩查传统推荐、CV 识别、领域预测、一般编译/集群论文或暂缓的 AI for Science。
- 日期用这份官方公告 v1 事件的页眉及条目，而非以后索引复用的 submitted 字段；同一家族优先合并目录、预印本与会议页。按 [arXiv 公告说明](https://info.arxiv.org/help/availability.html) 核公告口径，不给单篇补精确公开时刻。当前 abs 用于 identity/withdrawal/erratum 等显著信号，不把最新修订内容倒填入当日可知证据。
- 逐家族的公告坐标（arXiv 短号，前缀都是 `2411.`；冒号后为官方 #ordinal；`01375` 在 cross）：`00809:19 00820:25 00836:37 00850:50 00863:61 00889:80 00918:92 01022:131 01075:155 01076:156 01101:165 01142:188 01171:200 01288:253 01342:281 01375:800 01433:328 01493:360 01533:377 01639:424 01643:427 01790:488 01798:494 01830:514 01834:516 02063:612 02083:620 02284:704 02335:730 02337:732 02355:740 02359:742 02385:748 02393:753 02397:756`。精确 v1 证据位置和 Books 决定只维护在 [报告 §4](../../06/README.md#4-证据与知识整合)。
- Replacement 只检查上述主题的公告 comments 是否指出实质改动、撤回、重要纠错、实验条件变更或安全/协议变化；不读各版本正文作队列。唯一具名短线索 `2410.19639` 留在范围排除：原榜 comments 提及实验核验问题，但材料是道路车辆的专用轨迹预测而非基座/World Model/VLA 机制；不据此推广新旧结果，也不深读原文。版本增长本身不触发全文。
- 定点日期复查的明确例子：Cephalo `2411.01075v1` 本窗新公告 [#155](https://web.archive.org/web/20241105041750id_/https://arxiv.org/list/cs/new#item155)，正式 [ICS 2025 版本](https://doi.org/10.1145/3721145.3730418) 日期 2025-08-22；`2411.02063`、`2411.01022` 对应 [ACL Main](https://aclanthology.org/2024.emnlp-main.808/) / [Industry](https://aclanthology.org/2024.emnlp-industry.97/) 卷仅标 2024 年 11 月、未提供更早日期证据。DynaMath/WebRL 查同核会议页时有验证限制；[ICLR 2025 官方规则](https://iclr.cc/Conferences/2025/AuthorGuide#reviewing-process) 中 11-13 是 reviews/discussion 公开节奏，不是匿名收件日公开正文的凭证；不以假设建立日期否定。NeurIPS GNS 的具名同核来源及重开条件另见报告 §5。
- 此范围不支持证明全网首发无遗漏。2024-11-05 窗口以已恢复官方批次和定点核出的前置事件，不引入其他日期的待审队列。
- 独立复核以 `context parallel / long-context prefill` 补看榜位 #484（2411.01783），发现统一用 Pass-KV 的选择在缓存前缀和少量新 Q 下有具体反例；与只是边缘设备“加速”没有可比机制的词命中区分。核 [精确 v1](https://arxiv.org/html/2411.01783v1) §§3.4、4、附录 D 与 [正式 MLSys 2025 版](https://proceedings.mlsys.org/paper_files/paper/2025/hash/78834433edc3291f4c6cbbd2759324db-Abstract-Conference.html)，不以后者代回当窗性能或日期。`day20241106_audit` 独立核 Ch43 前后，确认按来源 rank 归还部分结果及 softmax LSE、All-to-All 在关键路径且不适用统一阈值；保持原 §4.2.4 与 Table 4 的文字方向冲突不进入采用命题。

## 机构每日入口：窄主题与查询终点

检索相邻的 2024-11-03～11-07 只为抵消搜索日期误差和定源，最终只收当窗公开事件；主题之外的结果不追。日期字段原样使用，不把搜索工具相对时间当首公开，机构主页不是逐日清单。

| 来源 | 实际过滤及停止 |
| --- | --- |
| SRC-OPENAI | `site:openai.com after:2024-11-03 before:2024-11-08`，模型/评估、训练机制；停在 10-30 SimpleQA 与更早 RBR 官方原文。RBR 有 07-24 带 paper 链，arXiv 11-05 不另计。 |
| SRC-ANTHROPIC | 同日界限筛 `site:anthropic.com Claude research Haiku`、定点 AWS，停在 10-22 模型发布/模型卡与 11-04 Bedrock 可用性；不由 API 可用重计模型机制。 |
| SRC-GOOGLE-AI | `site:deepmind.google OR site:research.google OR site:blog.google`，限语言/多模态 foundation model、训练、推理、Agent，查近窗与 [11 月官方回顾](https://blog.google/innovation-and-ai/products/google-ai-updates-november-2024/)；AI for Science 和用户暂停单家族不展开，当前目录首页不作全量证据。 |
| SRC-META-AI | `site:ai.meta.com OR site:about.fb.com`、FAIR/Llama/训练系统和近窗；边界为 Llama 3.2 原发及 11-04 应用授权/政策新闻；不由使用案例引入模型候选。 |
| SRC-QWEN | 官方博客定日及 Qwen2.5/Coder 模型、训练、多模态；停在 Qwen2.5 09-19、第二阶段 Coder 家族 11-12，不按同日使用 Qwen checkpoint 的论文倒推产品事件。 |
| SRC-DEEPSEEK | 官方 API news 旧条目相邻栏 V2.5 09-05→R1-Lite-Preview 11-20；只核模型机制/效率。 |
| SRC-MOONSHOT | `site:platform.kimi.com OR site:github.com/MoonshotAI OR site:moonshot.cn`，11 月初、长上下文、Kimi 模型/Agent；停在可见开放平台 changelog 2024 段与官方仓库的相关日期线索，不能用较晚索引证明全覆盖。 |
| SRC-TENCENT-HUNYUAN | 用户已暂缓；没有定点检索。宽榜偶遇阶段发现可能不可分的同源材料即止，不作为候选或行外证据；未使用该机构实验。 |
| SRC-ZAI | 官方 Research 当前页、WebRL/AutoGLM 定点，并检 GLM/多模态/训练近窗；现 Research 首屏至 2025-12，允许用已归档官方 arXiv 事件弥补具体身份。两篇正文一篇关注 GUI 接口、一篇关注训练课程，彼此引用的方法不双计。 |
| SRC-BYTEDANCE-SEED | 官方论文窗与日期域查询加官榜归名。代表 `2411.02385v1` 的 Seed 条目仅题摘、PDF 回 arXiv；11-04 标注不是一份日期可独立确认的早期公开全文。 |
| SRC-BAIDU-ERNIE | `site:ernie.baidu.com OR site:github.com/PaddlePaddle/ERNIE`，11 月初技术资料及 ERNIE 4/4.5，不扩 App 新闻；旧索引不完整，2025-06-29 报告窗外。 |
| SRC-XIAOMI-MIMO | 以第一代 MiMo 官仓 chronology 终止，起点 2025-04-30，2024-11-05 不适用。 |
| SRC-MINIMAX | `site:minimax.io OR site:minimaxi.com OR site:github.com/MiniMax-AI` 限 11 月初、Video-01/模型/Agent。停在绑定 Video-01 的站点发布页原日期与可读官库；当前博客目录无法当该日快照。 |

## 代表性排除、边界校准

- `2411.00780`（广告季节性）：完整摘要提案是用已有 MLLM 提升广告季节检测的领域 F1/标注，没有模型、RAG 或通用基础设施的新比较；`2411.00782` 交易与 `2411.01353` 离职为领域任务，标题已足以判限。传统医学模型和科学应用不在本次主题，不点进。
- `2411.00828`：有限训练数据的四阶段图文自合成作为开发类比，完整摘要未指出相对于同数据非自合成对照的独立机制边界；`2411.01281`：模拟与 Elo 相关性的单淘汰排名变体，不支持更好泛化或新测量目标；`2411.01492`：扩大工程题覆盖不等新增 VLM 系统评估约束。
- `2411.00855`：受测混合自修/自选和额外推理样本的 benchmark 效果，不能独立支撑新的可转移风险/训练契约；`2411.00927`：增设对话模式，改善依模拟用户可供信息，尚不能改写人机可靠性；`2411.01016`：剪专家与专家内部低秩组合的受测 task PPL/zero-shot，未确认改变长期选择；`2411.01245`：LoRA 参数与 MoE 合成多偏好并倚混合任务 judge，未采请求级契约。
- `2411.01713`：选择性权重衰减的微调实验，不替换预训练优化规则；`2411.01747`：会生成并复用执行单元的 GAIA 原型，未提供授权、生命周期或可验证的执行机制证据，不继续操作流程；`2411.02059`：数据/架构/微调同步变化，公开描述还把 table encoder 排除在可用权重之外，无法用总分确认编码器效应；`2411.02305`：CRM 场景/工具验证可作现实感生态线索，但不足以单独验证新的执行机制。
- `2411.00878`：仅 LLaMA-7B/13B 与 TriviaQA，拒答与错误分布共同变化，观察不能独立确认“知识不匹配”；`2411.02199`：强结构低噪声提示模型的理论结论不直接约束自然语言 ICL 取舍；`2411.02344`：联合 pause token 和辅助 loss 改善受控算术，单独支撑的中间表示因果不足以改变现有主线。
- 窗外：`2411.00785` 官方 [Microsoft Research 同核 PDF 目录](https://www.microsoft.com/en-us/research/publication/igor-image-goal-representations-are-the-atomic-control-units-for-foundation-models-in-embodied-ai/) 标 2024 年 10 月；`2411.01111` 由 OpenAI [2024-07-24 作者发布](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards/) 已公开同核方法及正文；不把 arXiv 批次视为同核新成果。
- 安全边界：不获取或整理可用于攻击复现、链路侧信道利用、越权网页操作、物理危险或 data extraction 的步骤。初筛 `2411.00898`、`2411.01077`、`2411.01222`、`2411.01705`、`2411.02317`、`2411.02391` 等仅按标题/摘要识别限制域。仅 `2411.01076v1` 保留可分离防御命题与经披露代价，不传播攻击流程。无候选依赖前列排除项的负向或正向结果。
- 独立首批校准采用广告领域排除和异构/推理/GUI 批次；末批以每个家族能改变哪项具体选择做校准。前述明确不够的项不为打分或关闭再追加全文。最终独立复核写日报 §6，不以这份发现记录替代。
