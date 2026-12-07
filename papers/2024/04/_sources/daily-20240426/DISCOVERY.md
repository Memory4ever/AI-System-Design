# 2024-04-26 Daily 来源和筛选记录

[返回日报](../../26/README.md) · 归属窗口：北京时间 2024-04-25 自然日。历史补跑，只用当天规则及公开记录，不把预提交、搜索索引收录或后续正式发表当首公开。

## arXiv 窗口与主题

[原始 CS 公告](https://web.archive.org/web/20240425235400id_/https://arxiv.org/list/cs/new) 页眉为 Thursday, 25 April 2024。抓取时间 2024-04-25 23:54 UTC；不以镜像抓取时钟代替公告日。New 317、Cross 86、Replacements 213，合计 616 行，完整到三个分组尾；镜像正文 SHA-256 `3a7e2350007969f8eedfba070f58c93f12f857c493eeac8cb7622be3b178d7a9`。这些数字不表示逐篇审阅了 616 篇，也不表示全分类召回。

| 主题切片与检索词例 | 读取范围与查漏 |
| --- | --- |
| `context conditioning, KV, eviction, long context, speculative sampling, decode, GPU, resource, reduce` | `cs.CL/LG/DC/AR/PL/OS/PF` 主题命中，核相邻系统与硬件标题；找到 XC-Cache、CORM、BASS、MalleTrain 与 WSE Reduce，普通 ASIC / 图计算不自动纳入。 |
| `in-context, probing, hidden computation, gating, alignment, datasets, preference, faithfulness, constraints` | `cs.CL/AI/LG` 与相关 `cs.HC` 主/交叉标题，题摘按训练机制与可验证性、评价定义和用户人口补检；Gated SAE 从 Google 官方 Publications 定点反查同一 arXiv ID。 |
| `retrieval, knowledge conflict, evidence, tool selection, intent, planning, symbolic executor` | `cs.IR/AI/CL/MA` 对证据构造、系统责任和工具成本的相关题摘；地理等专用任务只看是否有独立的通用机制，不沿领域应用展开。 |
| `caption, categorical learning, diffusion, visual grounding, generation, storyboard, embodiment, policy` | `cs.CV/LG/RO` 及关联的 `cs.SD/MM` 标题补检，纳入生成路径、表示目标与可执行动作，排除普通修复、视觉识别应用及 AI for Science。 |
| 替换/交叉 | 以 ID 合并重复行，不以最近更新时间定归属。优先对 AWQ、长上下文、生成与评价相关家族点查官方 [版本历史](https://arxiv.org/abs/2306.00978) 和相邻 exact HTML；对最接近的边界看受影响主段/主表，不顺读整个旧版。 |

New 中的 2404.15420、15574、15653、15668、15758、15766、15778、15888、15949、16014、16019、16032 等按同一公告日入窗；官方摘要页 04-24 v1 记录是提交，不是板的公开日。补查 DeepMind 官方 Gated SAE、作者 04-19 一般 SAE 进展和 Apple CatLIP 页面；“April 2024”的月份页不构成更早精确公开。PRISM 项目后续介绍、BASS 后续 ACL、BFN 后续 PMLR 未作新家族。已查历史报告仅作 ID/版本去重，没有移日。

独立查漏在同一主题 New 中读出 `2404.15721v1` SPARO；逐槽聚合对比全局池化，和泛化到所有视觉识别技巧不是同一增量。[Sony AI 作者索引](https://ai.sony/publications/17fd47ca10cfc63628b197859e42dddd64781075?hsLang=en)只标 2024，不能提前首发。

## 代表性关闭与复刊差额

| 身份 | 关闭 / 重开依据 |
| --- | --- |
| [RoleLLM v2](https://arxiv.org/html/2310.00746v2)、[Never Train From Scratch v3](https://arxiv.org/html/2310.02980v3)、[SAAS v3](https://arxiv.org/html/2404.03887v3) | 邻版受影响主文分别是贡献署名、致谢、资助，不改变机制或评价。 |
| [AWQ v4](https://arxiv.org/html/2306.00978v4)、[Swap Attention v4](https://arxiv.org/html/2305.10874v4)、[Synthetic Data v2](https://arxiv.org/html/2404.14361v2)、[Smaller Decoders v2](https://arxiv.org/html/2404.14462v2) | 相邻精确 HTML 主文及表列对比未见技术内容增量；AWQ 是成熟量化机制，不能以复刊或会议标签重算家族。 |
| [CFMM v2](https://arxiv.org/html/2404.12966v2)、[MA-LMM v2](https://arxiv.org/html/2404.05726v2)、[FlashSpeech v2](https://arxiv.org/html/2404.14700v2) | CFMM 的同图反事实协议已在 [04-23](../../23/README.md) 保留，v1→v2 受检主文不变；MA-LMM 的双 memory bank/邻帧合并与 EpicKitchens-100 在线预测表 v1 已有，v2 未给新合同；FlashSpeech v2 涉及相关工作/表达整理，未核得本次可采的新合成协议。 |
| [DEFT-UCS v4](https://arxiv.org/html/2310.16776v4)、[KDA v2](https://arxiv.org/html/2311.12268v2)、[LLMCheckup v2](https://arxiv.org/html/2401.12576v2) | DEFT-UCS 改写框架名和描述，旧版已有 seed+核心集、hard/random 对照与文本编辑人评；KDA 主/分类特征及损失消融口径仍在同组任务，不以重排后的表升级声称跨模态空间兼容；LLMCheckup 将支持操作表移到前面，GUIDED vs Multi-Prompt 解析对照 v1 即有，不把表号变化当新执行语义。 |
| [Mamba ICL v2](https://arxiv.org/html/2402.03170v2) | 保留原家族；v2 §3.1、Fig. 2 区分各函数类与示例数，Fig. 1 增加三种子/低维子空间读法，§3.2、Fig. 4 固定训练示例数看层间 probe，改变原先泛化解释的支撑，实质修订。 |
| [Federated Foundation Models Survey](https://arxiv.org/abs/2404.15381v1)、[Beyond CoT Survey](https://arxiv.org/abs/2404.15676v1) | 框架归类和挑战清单不足以选训练 aggregation 或验证推理新机制；未找到决定性新证据。 |
| [BattleAgent](https://arxiv.org/abs/2404.15532v1)、[GeoLLM-Engine](https://arxiv.org/abs/2404.15500v1)、[Telco-RAG](https://arxiv.org/abs/2404.15939v1) | 领域模拟/垂直工具或语料组合，未作其领域工作流展开；只对表内 GeckOpt 的工具 schema 裁剪作系统成本对照。 |
| [Low-Bandwidth Matrix Multiplication](https://arxiv.org/abs/2404.15559v1)、[NeuraChip](https://arxiv.org/abs/2404.15510v1)、[Mobile QA Port](https://arxiv.org/abs/2404.15851v1) | 分布式稀疏乘理论的低带宽消息模型不是本窗 foundation workload 直接机制；GNN 定制芯片不当作 Transformer kernel；Orca/llama.cpp 手机端口未改执行合同。 |
| [Clinical Trial Matching PRISM](https://arxiv.org/abs/2404.15549v1)、[Pharma Investigations](https://arxiv.org/abs/2404.15578v1)、[Protein Embeddings](https://arxiv.org/abs/2404.15805v1) | 名称碰撞/临床制药与蛋白研究，不是人类偏好 PRISM；科学应用不进入本次主线。 |
| [DreamCraft](https://arxiv.org/abs/2404.15538v1)、[HybridVC](https://arxiv.org/abs/2404.15637v1)、[CodeIP](https://arxiv.org/abs/2404.15639v1) | 游戏资产离散几何输出不构成环境状态转移；固定声线风格转换、代码水印未核得相对于现有对齐/来源验收的通用分工变化；不扩读可被滥用的实现细节。 |

## 机构覆盖边界

OpenAI RSS 命中相邻 04-24、04-29，无 04-25 条目；两个 04-24 产品条目的页面真实年份另于日报说明。Google April Research Blog 停在 04-30 与 04-23 邻段，DeepMind [Publications p5](https://deepmind.google/research/publications/page/5/) 定点命中 Gated SAE，与 arXiv 合并。Qwen [发布页](https://qwenlm.github.io/blog/qwen1.5-110b/) 标注 04-25；[base 权重仓历史](https://huggingface.co/Qwen/Qwen1.5-110B/commits/main) 可见 `b9e387ab1d31170d4eca609205fc1c4f50dbad12` 04-25 12:32:31 UTC；[Chat 权重仓](https://huggingface.co/Qwen/Qwen1.5-110B-Chat/commits/main) 可见 `4d1f33adcd5a41001d03322d4222194e8362c536` 04-25 17:48:14 UTC，已是北京时间 04-26。两个仓可见 LICENSE 文件提交均在 04-26 UTC；不把最新版文件状态回填到 04-25，也不以空 initial commit 当模型 payload。

Seed 官方论文 offset 0/20/40 返回 19/18/10（展示总数 52），博客返回 2/0/0（展示总数 31），终页 `has_more=false`；实际返回条目用 `PublishDate` 转 UTC+08 查窗，未见 04-25，不等全库零命中。其余机构能查到的档与具体历史恢复条件见日报 §2、§5。无周扫、Catchup 或暂停来源复开。
