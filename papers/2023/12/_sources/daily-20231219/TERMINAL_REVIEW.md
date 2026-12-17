# 2023-12-19 独立终验停点：Replace 实质差分

- 非作者：负责本日终验的独立复核聊天，与日报作者 Nearest 分离。检查日期：2026-12-10（北京时间）。此回执是终验发现及追加准入校准，不是 §6 签收。
- 正文归属：`papers/2023/12/19/README.md`，来源窗为 BJT 2023-12-18 全天，即 UTC 2023-12-17 16:00（含）至 2023-12-18 16:00（不含）。复比 [05:19:49Z 实榜](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new)和[15:36:51Z 实榜](https://web.archive.org/web/20231218153651id_/https://arxiv.org/list/cs/new)，逐条题名、摘要和分类相同，三栏 324/63/204；下表是 Restore 之后的聚焦 Replace 核对，不是所有替换完审。arXiv 的版本提交时间只作交叉核对，归窗依据是实榜。

## 已通过的复核差额

原 [证据回执](EVIDENCE_RECHECK.md)的三条返修已经逐一确认：TL;DR 的 71.34% 是另训偏好模型预测人类评分准确率；Missing U 的前向 400/50 噪声时刻与反向指标各自峰值不能合成同一步；ReST 的候选动作重排与完成轨迹抽取逐状态监督是两步。Ch66 CCS 已按[真实写后回执](BOOKS_POST.md)闭合；Faster Diffusion 只报告，不存在 Ch24 写入或写后任务。上述部分无需重做。

## Replace 追加校准

| 原榜位置、精确版本 | 独立判定与边界 |
| --- | --- |
| R392 Mava [v1](https://arxiv.org/pdf/2107.01460v1) → [v2](https://arxiv.org/html/2107.01460v2) | **实质修订，条件窄入。** v1 的多进程执行器框架不等同于 v2 §3.2 的在线生产、持久轨迹存储、离线消费。v2 的 RWARE 示例以 Mava PPO 产出轨迹，Flashbax Vault 持久化时间切片，OG-MARL MAICQ 将离线数据载入显存；作者比较 10 seeds 的均值和标准误。仅审可迁移的在线到离线数据交接，剥离多智能体环境与排行榜；先核当窗修订新增，勿推全家族首发或 LLM 的端到端吞吐。 |
| R503 MODPO [v2](https://arxiv.org/pdf/2310.03708v2) → [v3](https://arxiv.org/html/2310.03708v3#A2) | **实质修订，准入新实验。** v3 附录 B 加三目标长问答 Pareto 实验：比较相关性、事实性、完整性三个规则奖励，与用偏好奖励替换完整性的配置。保留代理奖励、训练中点和选定的三个目标，不当真实事实正确率，不泛化到任意多目标；原方法不重计。优先核 TRAIN-DPO owner。 |
| R524 AnyText [v3](https://arxiv.org/pdf/2311.03054v3) → [v4](https://arxiv.org/html/2311.03054v4) | **实质修订，准入新数据/监督和对照。** v4 §5.2、附录 A.7/T7–8 增加 OCR 数据再生成、语种和采样调整、无效文本标注区域不计损失；训练数据 3.03M → 3.53M，T2 增 AnyText v1.1 行。用于多语种视觉文字及区域监督；数据、掩码与再微调同变，不能从整组结果给单因子因果；不能把 arXiv v4 等同于模型 v1.1 的全局首发。 |
| R497 C-Pack [v1](https://arxiv.org/pdf/2309.07597v1) → [v2](https://arxiv.org/pdf/2309.07597v2) | **待定点判定。** 数据源名称/链接变化涉及 CMedQA-v2、Multi-CPR 与 CMNLI/OCNLI 等条目；只证明写法变动。核作者数据卡或版本工件能否判明是文档纠正还是实际训练数据变化；不能写成新检索结果或同一数据已证。若历史工件不可得，记缺的精确版本与消歧条件。 |
| R537 DemoFusion [v1](https://arxiv.org/pdf/2311.16973v1) → [v2](https://arxiv.org/pdf/2311.16973v2) | 精确 PDF 同 18 页，本次定点有公式符号及行序变化，未见新 benchmark。不要把 PDF 序列变化当机制变化；如有实质候选信号，只续比受影响公式的生成步索引、权重和伪码，而非重录全篇。 |
| R457 Encrypted Prompt [v2](https://arxiv.org/pdf/2305.18396v2) → [v3](https://arxiv.org/pdf/2305.18396v3)；R533 TGDoc [v1](https://arxiv.org/pdf/2311.13194v1) → [v2](https://arxiv.org/pdf/2311.13194v2) | R457 线性差分大主要因已有算法、表和附录换页/浮动，未见独立新增对照；R533 实见增加作者代码链接，未见论文新实验。若将 R533 作为工件公开事件，须查官方仓确切公开时钟，不由论文新链接倒推。 |
| R559 AI Control [版本履历](https://arxiv.org/abs/2312.06942) | v1/v2 PDF 均 46 页，定点筛查未得新的可采防御实验。只核防御假设、保证边界和汇总指标的语义差；不采攻击实现、复现或绕过。 |

## 外部恢复边界

- OpenAI [Research](https://openai.com/research) 的 exact CDX 有两条当窗捕获记录：[00:32:21Z](https://web.archive.org/web/20231218003221id_/https://openai.com/research)和[15:06:03Z](https://web.archive.org/web/20231218150603id_/https://openai.com/research)。本次两个 `id_` 实取均 HTTP 429，未读到正文标题，CDX 不能代目录载荷。等相同捕获可回放，或有同期可枚举官方 Research 目录后再恢复；不改变已核的 Beta 官方发布在右窗外。
- Anthropic Research、Meta AI Research、Kimi 平台博客、MiniMax 两域博客、ERNIE 技术博客的 exact CDX 在 UTC 12-17～19 本次返回 HTTP 200、无匹配记录，仅说明这组档案查询没给正文。它们与 §5 已具名的 CogAgent、Challenges、N53 恢复条件分开，不能写零。

## 继续点

先由作者消费 R392/R503/R524 实质差分并处理 R497 的窄查询，按实际评分决定初读或深入及 Books，不把本次条目当新增名额。新稿/跨列 N149、N183、Cross367 来自作者独立补筛，另行校准；本回执未消费。完成剩余可执行主题/重要修订、补充 §2/§5 后再作非作者终验；未得档案可保留恢复条件，不能用它们掩盖上述可执行项。未写正式 §6，未更改日报状态。
