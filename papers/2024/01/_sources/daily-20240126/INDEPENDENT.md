# 2024-01-26 Daily：来源、准入与候选证据独立回执

复核者：Aquinas（非作者）；作者：Nash。只核[日报 §§2–5](../../26/README.md#2-来源覆盖)及[发现记录](DISCOVERY.md)，未动正文或书稿。Ch63 写入不在本回执的 POST 职责内，交主协调者的独立 [POST](INDEPENDENT_BOOKS_POST.md)。北京时间来源窗 2024-01-25，UTC `[2024-01-24T16:00Z, 2024-01-25T16:00Z)`。未使用 Catchup，未访问暂停的混元。

## 来源与日期

- 实析[同日 CS 原榜](https://web.archive.org/web/20240125050116id_/https://arxiv.org/list/cs/new)本地原件，1,017,566 B、SHA-256 `07e18582c93e1a039c17e86253516d5eecf1e776a2a72f96fda76e7d8de7a2a2`，三个栏头均 Thu, 25 Jan 24；285 New、31 Cross、200 Replace，页尾 #516。与[本窗原档](https://web.archive.org/web/20240125121822id_/https://arxiv.org/list/cs/new)的边界一致。按 §3 精确 ID 回定位 17 New、7 Replace，外加 1 家官方发布；未按 516 个位置重开全文队列。七个 v2 另核官方版本史，均与本窗 Replacement 条目相合，提交时刻不冒充公告；Peering、Batch Calibration、CALM 不用后续 v3 回填。现可见事件页未见拟入版撤回标记。
- 14 个每日来源逐项对照实际入口、窗口和停止理由。独立复算 OpenAI RSS 的 1,441 项，本窗唯一条为 [01-25 官方发布](https://openai.com/index/new-embedding-models-and-api-updates/)，RSS 08:00Z 不等上线精确时钟。[Anthropic Research 回放](https://web.archive.org/web/20240128223818id_/https://www.anthropic.com/research)重得 98,272 B，最近可定日条目为 01-14；只认该索引。Google 01-24 普通目录原件有 15 个论文详情路径、无日级目录；Meta 01-29 是精选页，开放评测只沿具名 LRR 到会议原件。Qwen [01-25 原公告](https://qwenlm.github.io/blog/qwen-vl/)支持 Plus/Max 产品与作者评测，不给可独立辨识的分辨率成本、视觉 token 或结构机制，维持排除。DeepSeek-Coder 的 01-25 是提交，实核[下一日原榜 #215](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new#item215)才列 New；不挪窗或把 DeepSeek 历史 API 403 当零。
- Seed 仅使用有返回实体的年度分组及日过滤：US 实返 47/52、相邻可见日期为 01-19/02-23，博客按实际两个 locale 的可见项，不由分页完成推未返实体为零。Google、FAIR、DeepSeek、智谱、文心、Moonshot、Seed、MiniMax 的不可按日覆盖部分各保自己的恢复条件：同期定日原件/可枚举技术目录，Seed 另需补未返实体；Moonshot 01-31 公测、MiniMax 仅月级回顾、MiMo 2025-04 的公司披露均不回填。未浏览其他日期的候选或每周来源。没有可用的同任务、同模型和评分配置的早期 AgentBoard 定版榜单导出；这只限制性能新增判断，不阻塞下文标注质检证据。没有把外部缺口折算成通过或无遗漏结论。

## A 批：首发/机构发布与重要修订（1–11）

| §3 顺序与精确原件 | 直接核验及采用边界 |
| --- | --- |
| 1 · [MambaByte v1 §§2–4 / Tables 2, 4](https://arxiv.org/html/2401.13660v1#S4.T2) | 字节状态经 selective SSM 递推，非任意历史 KV 回读。Table 2 同量级每字节 FLOPs，353M/30B 对 MegaByte 758M+262M/80B、PG19 0.930/1.000，并未配平训练总预算。Table 4 的 36/93s 不是同机，而 265s 是同机的另一实现；972M 29→58s 是滑窗字节量增加、0.883→0.863，不是后版 tokenizer 草稿。Ch11/22 的粒度总成本与状态语义处置不变。 |
| 2 · [VisualWebArena v1 §6 / Table 4](https://arxiv.org/html/2401.13649v1#S6.T4) | 910 个测试任务；困难视觉子集的 4.8/8.0/12.4% 同时改变模型与视觉表征。OCR 切片 13.4/16.9% 不是难度匹配人群；证据改进不能替代独立环境终态，实际有完成后撤销的受限失败例。只采用授权环境/评测聚合，不把真实站点安全接入结论；Ch66 维持已有覆盖。 |
| 3 · [GPU API Remoting v1 §§2–5 / Table 5](https://arxiv.org/html/2401.13354v1#S5.T5.fig1) | GPU-centric、CPU 顺序发调用的分析区分同步必要响应、异步、可重叠计算及序列化，不能自动迁到并发的 GPU collective 或 P/D。A100 GPT-2 b1 本地/RDMA/RDMA-opt 83.7/368.3/71.3 ms，b512 为 385.4/625.3/393.4，符号反转；Fig. 10 为固定 200 Gbps 的网络延迟敏感性，非负载下实测尾延迟。原稿的受限证据支持送 Ch63，书稿 POST 由协调者单独负责。 |
| 4 · [OpenAI 原始发布](https://openai.com/index/new-embedding-models-and-api-updates/#native-support-for-shortening-embeddings) | Large 至 3072 维，256 维在作者 MTEB 汇总胜 1536 维 ada-002；不证明同模型截短无损或 ANN 端到端省 12 倍。公告确分开当日 4-preview UTF-8 修正、次周 3.5 预告、moderation alias 到固定 007、按端点 key 权限与须启用的追踪。只核公开版本/权限事实，不授实现、隔离或安全保证。Ch76 维持已有覆盖。 |
| 5 · [Peering v2 App. M–O](https://arxiv.org/html/2308.15812v2#A15.T11) | v1 已见同题 1–7 分和成对偏好，旧胜率不分开评审人口与训练目标。v2 追加 RSFT 以及 RoBERTa-Large、pairwise NLL、Best-of-64 的对照：排序评审 47.3/45%，评分评审 42/46%，均对同参考而非两方法配对对决；转换后还有大量平局。支持评审反转与分账，不普推人类偏好，维持仅报告。 |
| 6 · [Batch Calibration v2 App. E / Table 7](https://arxiv.org/html/2309.17249v2#A5.T7) | v1 同批估计的偏置与先验分不开，且 v1 Table 7 仅模板定义。v2 的 PaLM 2-S RTE 1-shot 模板 #6/#8 各 83.4→81.2、82.7→82.3，实际反例，不读成各模板总改善；不推广到标签漂移或开放生成。 |
| 7 · [CLIPSelf v2 §4.4 / Table 8](https://arxiv.org/html/2310.01403v2#S4.T8.fig3) | v1 已有冻结整图 encoder 对裁块的监督和整图 student 局部特征。v2 追加 CC3M 一 epoch、ViT-B/16 EVA-CLIP，另有窗口比较；只支持特定配方不用下游 COCO 图也能自蒸馏，不证明跨域视觉推理或区域免费监督。 |
| 8 · [Stack Attention v2 Table 1](https://arxiv.org/html/2310.01749v2#S5.T1) | v1 已有可微栈、PTB 和重启挑选。v2 ND 行实际实现跨度 O(n²)、并行 CKY O(n log n)、理论 O(log² n)；Table 6 的 TITAN Xp 实测训练吞吐不是理论方案，未来 token 尚不可见时不能套训练全序列并行界。 |
| 9 · [WAKER v2 App. B.2 / Tables 4–5](https://arxiv.org/html/2306.09205v2#A2.T4) | v1 已有 Clean Up 100 回合平均/CVaR 及 OOD 曲线；v2 主要增加分任务/域列与扩展平均性能比较，不能写成首次引入 OOD 或均值。Fig. 9 的平均性能 WAKER-R 未显著胜 DR，与采用 Plan2Explore 时 OOD 的提升是不同协议；随机探索 Hopper 未学到有意义策略。只用有限模拟器、5 seeds、最差 10/100 的 CVaR，维持仅报告。 |
| 10 · [VELMA v2 §6 / Table 2](https://arxiv.org/html/2307.06082v2#S6.T2) | v1 已有视觉地标文字化与既定动作/终态；v2 增同环境 ORAR-OpenCLIP，Touchdown dev 22.6/21.5/23.4，test 19.1/20.0/23.5 为三行 TC。视觉主干相同不等文本化与融合、训练和语言模型相同，不授实路安全。 |
| 11 · [CALM v2 §4 / Table 5](https://arxiv.org/html/2308.12539v2#S4.T5) | v1 已有模板扰动和较大比例抽样；v2 表 4–5 将随机比例降到 75/50/25，聚合 Llama-2-7B 为 26.7±1.7，不是三个比例各自的误差条或与 v1 同协议差值。仅采评测切片稳定性和扰动分账，不推出公平性。 |

## B 批：其余精确 v1（12–25）

| §3 顺序与精确原件 | 直接核验及采用边界 |
| --- | --- |
| 12 · [TempRALM §§3–5 / Tables 1–2](https://arxiv.org/html/2401.13222v1#S5.T2) | 两套各 128 题复用 2019 事件而改变题时，未来文件硬排除加时间/语义排序；64-shot EM 40.93→68.44 与 74.68→75.78。表 2 的 recall 是近均值单次，不是五次均值；不能分别归给两条改动或以接近度取代真实有效期。已有 Ch76。 |
| 13 · [MaLA-500 §2.3 / Table 1](https://arxiv.org/html/2401.13303v1#S2.SS3) | 同 Glot500-c 输入英语约缩 8%、Oriya 88%，并词表 260,164，resize 7B→8.6B。SIB-200 41.94→54.10 比的是词表、数据和 LoRA 继续训练组合，不是纯 tokenizer 收益；已有 Ch11。 |
| 14 · [Prompt Weight §§3–4 / Tables 1–3](https://arxiv.org/html/2401.13586v1#S4.T3) | 短完成配方比约 .082、拟合 p=.045，另两长组无相同显著结论；数据配方不同、固定 seed，不能归因长度或批准全局默认。 |
| 15 · [SEER §3.4 / Table 6](https://arxiv.org/html/2401.13246v1#S5.T6) | Eq. 5 线性时间折扣与依赖结构回报分开；Task 3 Overall 12.9/11.1/10.0 分别为完整、无结构回报、无 RL。限 T5/EntailmentBank 的树形匹配和取证协议，不证明开放推理或每步事实正确。 |
| 16 · [UniMS-RAG §§4、7 / Tables 6–7](https://arxiv.org/html/2401.13256v1#S7.T6) | SAFARI 已有 source planner，新增 evidence 评分、mask、受限重选。DuLeMon 一条替换时 P.C. 63.96→66.50 而 BLEU-1 18.78→18.28；KBP mask 对照与真值证据是不同验收资格。已有 Ch76。 |
| 17 · [UNIMO-G §§2、4 / Table 3](https://arxiv.org/html/2401.13388v1#S4.T3) | 从标题定位实体并用局部图形成交错条件；MultiBench 2,300 prompts 每题四图，DINO/CLIP-T 改善同时 CLIP-I 0.671→0.665，不是预算配平或逐实体身份认证。 |
| 18 · [Losse-FTL §§3、5–6 / Figs. 5–6](https://arxiv.org/html/2401.13034v1#S5.F6.fig1) | 局部稀疏随机特征加线性增量拟合减少 replay 依赖；多环境学习曲线与仅 Gridworld 的墙钟分开，无高维图像/Humanoid 闭环。 |
| 19 · [Contractive Diffusion §§3–4 / Theorems 3.2/3.5](https://arxiv.org/html/2401.13115v1#S3) | 连续收缩界与小步长离散误差是两层，常数不依赖步长或时长不等不依赖 regularity。实践用弱条件且 CDPM/VE 的 CIFAR-10 FID 都 2.47；模型和权重来源未配平，不推通用 ODE 或在线速度。 |
| 20 · [The Language Barrier v1 的防御聚合](https://arxiv.org/html/2401.13136v1#S7) | 只采用有害输出和正常请求遵从两个分母、翻译/标签及自动评审警戒。未采用任何输入、脆弱切片名单或规避方法；不能将自动分数当真实流量风险。 |
| 21 · [AgentBoard v1 §4.5 / App. E Table 10](https://arxiv.org/html/2401.13178v1#A5.T10) | [固定旧 README](https://github.com/hkust-nlp/AgentBoard/blob/842e95fd92404a872aaeac0505843f3d467e155d/README.md)已见子目标和榜单，[旧 W&B 作者页面](https://wandb.ai/agentboard/llm-agent-eval-gpt-35-turbo-all/reports/Using-Wandb-to-Launch-AgentBoard--Vmlldzo2MTg1Njc4)可读进度和终态并存，[早期上传](https://huggingface.co/datasets/hkust-nlp/agentboard/commit/6f69719765bf7755a0ed71b60465500259977bc0)不是定版跑分。只采 v1 第二轮两人每任务抽 5–10 个条目后纠标的具体增量；Jericho 25%/AlfWorld 10% 不等总体、修后或部署错误率。 |
| 22 · [TAT-LLM §§3.2.4、4 / Tables 6–7](https://arxiv.org/html/2401.13223v1#S4.T6) | 同一已训模型的执行器对照，7B FinQA EM 48.47→65.13，70B 70.10→76.81；错误证据 48% 仅抽 100 个失败样本。计算执行正确不签输入事实。 |
| 23 · [ChatterBox §3.2 / Table 3](https://arxiv.org/html/2401.13307v1#S4.T3) | 文本与绑定分轮，第三轮区域 0.306/0.137；LLaVA 首轮文本 0.9353 略高，区域空项不记零；不能从选定链条外推长历史可靠。 |
| 24 · [ConTextual §§2–3 / Fig. 1](https://arxiv.org/html/2401.13311v1#S0.F1) | 506 静态输入、随机 280 人评，GPT-4V/人类 49.3/80.1%；另有自动判分，OCR/布局/图注路径不隔离像素单因素。不是线上执行或安全证据。 |
| 25 · [GExp §§3.3、4.2–4.3 / Table 2](https://arxiv.org/html/2401.13462v1#S4.T2) | 两个 RLBench 回退对照 0.55/0.20→0.85/0.45；表题的 real-solution 联系 §4.2，§4.3 实机迁移另列，不能把该数值当真实部署或重复尝试自动幂等。 |

## 重要排除与分层抽样

- 重要替换精确相邻 HTML 配对复算：#373、#378、#414、#439、#446、#497、#505 的 `article` 中 p/math alttext/图题/表行串等同（分别 276/453/185/218/391/711/220 个结构节点；不作图片字节同一断言）。#382 DVMP 图题/标识校正；#453 核式与 Fig. 2 见符号、索引与措辞调整，实验表未增对照；#456 v2 收窄叙述、移去若干旧版表/分节，Figs. 2–5 仍是同类任务对照，不据删除材料填更多实证；#464 Table III 的批量归一化标注用于 DVS 手势，不改语言负载量测；#494 表格改空格/标签、实际数字相同。没有新增可采用长效证据，不把这些修订称作逐字节同版。#452 两版在合规防御/结论的窄域未见配对防护评估；#478 v1/v2 的防御聚合和相关配置/结论重算落同一摘取摘要，继续隔离，不采构造或样本。
- 主题边界抽样：实读 #4 力学教育、#117 VLSI 规范、#239 马来语延训、#258 手机物流的整段原榜题摘，分别是领域测验、领域生成/审阅、既有模型区域适配和移动传感应用；不据领域局部结果推共用基础设施。#60 陈述可见性治理方案，未给运行时验证；#196 为足球模拟策略诊断；#255 的收益限文档关系抽取和合成标注，未独立验证通用搜索/生成机制；#127 只留任务级安全分类而无通用防护证据。没有重跑无关类别。
- #23 [CCA v1 §4.2](https://arxiv.org/html/2401.13011v1#S4.SS2)实为 20 个需求上的平均 20→12 次工具调用，须把发现记录「只是个案」改成这组局部证据；仍无独立质量等价或跨任务稳健证据，维持排除。#42 [精确 v1 PDF](https://arxiv.org/pdf/2401.13086v1#page=22)第 22 页结论和第 10 页 scaling 为整理与建议，不给组合评价反事实。LRR 仅用 [ICLR 论文首页](https://proceedings.iclr.cc/paper_files/paper/2024/file/4cd1d0d9892e4136fe86c97b89f77c6b-Paper-Conference.pdf#page=1)确认特定跟踪设置，不收具体风险方法或宣称会议全覆盖。

**复核结论：**25 项原证与准入可签收，未发现需增删候选或改分；WAKER 建议将 §4 的历史差额明确为扩展分任务/域验证，并将 OOD 与 100 回合平均的结论分开。#23 的排除措辞需修，排除结论不变。主协调者已有 Ch63 独立 POST，§1/§3–6 的「未改 Books／待 PRE/POST」等旧投影应由有权签收者同步。本回执只签证据范围，未替日级 §6 签收；终态缺档仍隔离。没有复现论文实验或跑生产系统。
