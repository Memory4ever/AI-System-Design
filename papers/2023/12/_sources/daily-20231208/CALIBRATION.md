# 2023-12-08 Daily：非作者首批准入校准

复核者：12-02/03/05 日期隔离作者（非 12-08 作者）。仅审 [DISCOVERY.md](DISCOVERY.md) 所列首批和代表例，不签整日。

**确窗与实榜。** 12-07 BJT 等于 UTC `[2023-12-06T16:00Z, 2023-12-07T16:00Z)`。独立重放 [05:01:04Z](https://web.archive.org/web/20231207050104id_/https://arxiv.org/list/cs/new) 和 [14:52:25Z](https://web.archive.org/web/20231207145225id_/https://arxiv.org/list/cs/new)，两次均 HTTP 200，1109144/1109145 bytes，SHA-256 `3c360298b355d4bda6bf42120f3eee59ee8da5cbefdcd4422d70c3e7b2121e7d` / `ba47dc60045fd0f029ccdf7de0c18e8a251874752317327e606eff0c1d8ed19f`。三栏均 Thu 7 Dec，309/47/205，双快照序列相同直到 #561。名义日程不代替 New/Cross/Replace 事件，DataCite 前缀不扩大覆盖；确认首批主题方法可用，未签收其余标题、替换和每日机构。

| 项 | 准入校准 |
| --- | --- |
| #12 Abrupt ICL | 留。进度变量与嵌套非线性给出最小归因测试；把最小网现象和大模型外推分开。 |
| #47 Visual Program Distillation | 留。把经过检查的工具结果移为离线训练信号；区分多个程序的生成/核验和学生使用时的费用；不将正确程序的文本描述视为学生内部证明。 |
| #70 LLMCompass | 留。真实设备校准与 mapper 反事实搜索不是同一论证；模拟改善不能当实际工具链或新硬件的端到端结果。 |
| #97 Block Caching | 留。观察块级输出变化并安排复用，改变的是每步实际执行的块；与不同 NFE、基座和 solver 分开，核有无预训练或离线调度费用。 |
| #127 VLFM | 留。语义价值用于几何 frontier 选择，不替代 map/控制器；仅核正常对象导航和仿真/现实实例，不推道路、物理安全或普适框架。 |
| #190 Compressed Context Memory | 留。压缩向量与生成用历史不是一份可随机访问的原始日志；核特定保留边界、训练开销和完整逐步成本。 |
| #233 FRDiff | 留。把减少 NFE 和减少每步计算并列比较，需看同质等时 Pareto；别将块复用说成等价或把不同工作负载倍率相乘。与 #97 是独立家族，不因同主题重复否决。 |
| #300 Discrim-Eval | 留。人口字段干预和独立方向的模型差异构成评估增量；合成情境、原始人群与模型响应的区分要保留，不授权现实自动决策。arXiv 和 Anthropic 原文是一家族。 |
| Purple Llama | 留防御性机制。另实读 [Meta Newsroom 原稿](https://about.fb.com/news/2023/12/purple-llama-safe-responsible-ai-development/) 的原始 `article:published_time=2023-12-07T14:30:02+00:00`，即 22:30:02 BJT，后有 12-12 修改。证公告归属，不证所有工件同一时间公开；分别核首版角色/策略分类和防御性测量，不能回填后续论文或模型，不提取攻击或复现步骤。 |
| #73 FlexModel（由边界恢复拟准入） | [v1 §3、§4.3、附 B/C](https://arxiv.org/html/2312.03140v1) 给出实质执行路径：按 3D mesh 定位张量，沿 TP/DP gather、在完整激活上一次干预、逆序 scatter，不沿 PP 伪造同一激活；另有通信和 CPU offload 的对照。值得按并行观测职责评审，不当零成本工具或支持所有 layout 的证明。 |

**排除与恢复。** #20 天气与气候综述越过当前范围；Cross #342 是专科诊断效果，题摘新增诊断 token/模块仍没有通用代表性证据。Meta Imagine 如作者列明从 12-06 17:00:14Z 落本窗：核实际通知、上线或计划的对象，不能重收早期 Emu/Stable Signature。Dynamic Eval 已找到 [同作者 2023 会稿 forum](https://openreview.net/forum?id=iRz8qi7QB8)（作者书目指向）及同核心标题的 [2023 会稿 PDF](https://openreview.net/pdf/f8d96925f8afcb0fb1a8c97e5ccb64012b62abfa.pdf) 线索，故不能只按 2024 arXiv 判无前身；本地尝试 forum 被阅读挑战、API 403，未能取得原始公开日期。请定点恢复 `pdate`/原始公开时钟或带日期的当时正文链接，勿用 workshop 开会时间替代。暂不入正面当窗候选，不阻其他独立工作。

## TPU v5p 补充准入

准入仅限 [Google Cloud 当期技术公布](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer)：重取 HTML 的 `published_time=2023-12-06T15:00:03-0800` 即 12-07 07:00:03 BJT；另一个无时区的后台字段不替换它。[Gemini 发布原文](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/#scalable-and-efficient) 已具名宣布 v5p，且明确 Gemini 1.0 的训练使用 v4/v5e；此处不是 v5p 首次被提及，也不能把技术公告当 Gemini 训练实证。

当期增量是单 pod 的 8,960 芯片、三维 torus 与公告所报 4,800 Gbps/chip ICI，及对照 v4 的 HBM/算力约束。物理 pod 不是一个用户任务或可分配 slice，ICI 规格不是应用实效。性能只看所列模型、序列和测量口径，不把内部每芯片数据与 v5e 的 MLPerf 或价格性能比较拼成通用倍数，不用当前文档倒填当时的可用配置或 GA。本回执仅为新增项准入，不签证据或全日报。
