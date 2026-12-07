# Daily Research — 2025-06-27

**规范：** V3
**窗口：** 2025-06-26 ～ 2025-06-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T16:44:44+08:00

## 1. 结论

本窗 **38 个唯一家族**：34 项标准审阅、4 项深入审阅（PAT 知识缺口、RLIF 条件纠错、DTX/Gemma 3n 发布或实现接口变化），均完成精确证据、Books 处置和整日独立复核。原榜 327 New / 51 Cross / 262 Replacement 是全 CS 发现入口，不是初筛数或候选数；明确排除与修订差额示例见 [来源记录](../_sources/daily-20250627/DISCOVERY.md)。

受限端侧 Decode 与磁盘分层 KV 分别暴露功耗和状态搬运瓶颈，不能仅看算力峰值；AO-GPT 和 DiffuCoder 则分别拆开训练目标、模型结构及 masked rollout 的估计预算。PAT 的缓冲上限与网络轮次／端点工作的分责已写入 Ch36 并实际写后通过独立复核；论文不是 NCCL PAT 的首次发布。部署制品不等于可运行发布、更不等于权限授权；机构的日期保留项不支持本窗候选、Books 或覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 及 API／官方开发者公告有界日期查询；论坛首帖 UTC 06-26 22:57 为北京 06-27 | 受阻 | 当窗无独立完整研究原件；API 最早开放日不能从论坛或名称倒推，见 §5 |
| SRC-ANTHROPIC | [Engineering](https://www.anthropic.com/engineering) 06-13 至 06-26 研究段和 [Desktop Extensions](https://www.anthropic.com/research/desktop-extensions)，核 [原 npm release](https://registry.npmjs.org/@anthropic-ai%2fdxt) | 已检查 | 现网页后改名，不并入首版 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)、[Research](https://research.google/pubs/) 的六月模型/系统、官方 Gemma 页面与公开代码 | 受阻 | Gemma 3n 合并实现确在本窗；全量权重公开日期仅锁日历标签及窗后证据，见 §5 |
| SRC-META-AI | [Blog 第 4 页](https://ai.meta.com/blog/?page=4) 中 06-18 与 06-27 相邻窗口，V-JEPA 2 06-11，Seamless 06-27 | 已检查 | 无具名当窗独立候选；不推全发布渠道 |
| SRC-QWEN | [Blog 第 2 页](https://qwenlm.github.io/page/2/) 06-27 TTS 到 06-05 Embedding；核 [VLo 作者页](https://qwenlm.github.io/blog/qwen-vlo/) 及原仓库发布 | 受阻 | VLo 日期字段与实际原档/提交相差一日，见 §5 |
| SRC-DEEPSEEK | Research、官方 GitHub 日期查漏及 [API 列表](https://api-docs.deepseek.com/news/news250528) 从 R1-0528 到 V3.1 08-21 | 已检查 | 本窗具名原始模型披露未命中；不是仓库全历史 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 2025-05-06 至 07-11 相邻、[Kimi-Researcher](https://github.com/MoonshotAI/Kimi-Researcher/tree/project_page) 06-20 | 已检查 | 未由 API 价格或搜索日期生成候选 |
| SRC-TENCENT-HUNYUAN | 遵用户直接停止，不查官方或替代来源 | 受阻 | 用户明确停止；不是零命中，也不待主动恢复 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research)、官方 GitHub 与 [release notes](https://docs.z.ai/release-notes/new-released) 日期切片 | 受阻 | 当前动态/近期目录非 2025-06-26 历史快照；定点条目未返回新主线原件 |
| SRC-BYTEDANCE-SEED | [技术 Blog](https://seed.bytedance.com/en/blog_list/foundation)、主题论文及模型目录；06-25 Seed1.6／06-28 POV 双端 | 已检查 | 06-26 ARM 目录条目与 `2502.04354v1` 同核心，不重入 |
| SRC-BAIDU-ERNIE | [中文官方 Blog](https://ernie.baidu.com/blog/zh/) 与 4.5 具名 [原件](https://ernie.baidu.com/blog/zh/posts/ernie4.5/)；正文扉页 06-29、开源公告 06-30 | 已检查 | 无具名在窗正文；不采用后日技术报告 |
| SRC-XIAOMI-MIMO | [官方项目页](https://mimo.xiaomi.com/) 05-12、06-04、09-19 相邻公开主题条目；[官方仓库](https://github.com/XiaomiMiMo) 定点补查 | 已检查 | 仅此模型/报告切片 |
| SRC-MINIMAX | [国际](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)、Agent 与 GitHub 06-23～29；M1、Agent、Hailuo Video Agent 均先于本窗 | 受阻 | 现行目录不能回放全 2025 发布流，不能以未命中断言不存在其它发布 |
| SRC-ARXIV | [Thursday 26 June 原始日榜](https://web.archive.org/web/20250626135813id_/https://arxiv.org/list/cs/new) 327/327、51/51、262/262；[12 类主题切片、去重和 9 项具名修订差额](../_sources/daily-20250627/DISCOVERY.md) | 已检查 | 只覆盖主线切片、不做全 CS 项目队列，遵用户停查边界 |
| 补检：[Hugging Face Papers](https://huggingface.co/api/daily_papers?date=2025-06-26) | 日期列表补特定主题；FineWeb2 和 Thought Anchors 非本窗首次公告，回主榜/版本核验 | 已检查 | 编辑日期不证明发布时间，不单独计入 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MNN-AECS](https://arxiv.org/html/2506.19884v1) | 2025-06-26 | 在端侧内存受限 Decode 以速度约束搜索核心配置并计量能耗，改变默认全核选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备与搜索空间相关对照 |
| [Any-Order GPT](https://arxiv.org/html/2506.19935v1) | 2025-06-26 | 固定 decoder-only 对比目标，另做 diffusion 下架构/KV 对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限语言模型反例与实现对照 |
| [CRUX](https://arxiv.org/html/2506.20051v1) | 2025-06-26 | 用可答子问题控制证据范围，诊断长文 RAG 的候选上下文是否完整而非仅相关；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限诊断协议 |
| [LeoAM](https://arxiv.org/html/2506.20187v1) | 2025-06-26 | 将重要性打分移到轻量摘要并用动态 KV 块管理三级缓存，避免每步全盘读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单机有限预算实例 |
| [PAT: a new algorithm for all-gather and reduce-scatter operations at scale](https://arxiv.org/html/2506.20252v1) | 2025-06-26 | 显式中间缓冲预算决定聚合深度，网络轮次与本地处理成本需分开；2 + 2 + 2 = 6，具体知识缺口加深 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#当网络开始执行-reductionsharp-与-collnet) |
| [Context Attribution with Multi-Armed Bandit Optimization](https://arxiv.org/html/2506.19977v1) | 2025-06-26 | 用模型调用预算内的组合 bandit 选扰动子集，而不对上下文均匀采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限归因代理对照 |
| [Cross-Layer Discrete Concept Discovery](https://arxiv.org/html/2506.20040v1) | 2025-06-26 | 用跨层离散码重建后层表示，检验消融后的归因而非只测单层相关性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BERT 表示的局部解释工具 |
| [Universal pre-training by iterated random computation](https://arxiv.org/html/2506.20057v1) | 2025-06-26 | 以计算先验生成纯合成序列，测真实数据出现前预训练能否换取后续样本效率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未配平合成总训练费 |
| [Open-Ended Instruction Relabeling](https://arxiv.org/html/2506.20061v1) | 2025-06-26 | 由可观察历史事后重标实际完成的子任务，改变失败轨迹的训练价值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Craftax 的局部构造 |
| [ToSA: Token Merging with Spatial Awareness](https://arxiv.org/html/2506.20066v1) | 2025-06-26 | 弱早层语义下用深度补令牌合并判据，改变压缩时保留的空间证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：附加深度输入受限 |
| [PSALM-V](https://arxiv.org/html/2506.20097v1) | 2025-06-26 | 用视觉执行反馈修订候选动作前/后条件，将不确定动作模型显式入状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离散可观察任务成立域 |
| [AALC](https://arxiv.org/html/2506.20160v1) | 2025-06-26 | 以留出正确率触发长度罚项，避免开始即牺牲正确率换短输出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数学与奖励门槛的对照 |
| [Seeing is Believing? Mitigating OCR Hallucinations](https://arxiv.org/html/2506.20168v1) | 2025-06-26 | 将部分不可读与完全可读分验，奖励对模糊局部保留未知而非按文本先验填空；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具名文档切片与合成退化 |
| [COIN](https://arxiv.org/html/2506.20178v1) | 2025-06-26 | 以校准置信上界选择保留单答案的阈值，区分已放行错误率与可答留存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限校准构造和匹配假设 |
| [DuoGPT](https://arxiv.org/html/2506.20194v1) | 2025-06-26 | 剪权重与激活稀疏联合整形成 GPU decode 负载，以密集残差校准而非独立叠加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定稀疏 kernel 与对照 |
| [UniCode²](https://arxiv.org/html/2506.20214v1) | 2025-06-26 | 冻结视觉语义大码本并接可训练精炼码本，分离码本容量和训练漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉 tokenizer 实现 |
| [Mobile-R1](https://arxiv.org/html/2506.20332v1) | 2025-06-26 | 区分点击动作正确与任务最终完成，在线轨迹奖励覆盖单步监督未量到的恢复路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模移动环境增量 |
| [DipSVD](https://arxiv.org/html/2506.20353v1) | 2025-06-26 | 局部输入加权外再保护层误差向输出的传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低秩压缩质量局部对照 |
| [GPTailor](https://arxiv.org/html/2506.20480v1) | 2025-06-26 | 扩大剪层搜索为同源候选选层、合并及删除的联合空间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：候选同源与搜索预算敏感 |
| [ReCode](https://arxiv.org/html/2506.20495v1) | 2025-06-26 | 评估已训练代码模型对新 API 版本的适配，并比较语法与文本正确性代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 API 更新及训练代理 |
| [OctoThinker](https://arxiv.org/html/2506.20512v1) | 2025-06-26 | 用可控 mid-training 比较语料格式、长度和预算怎样改变后续 RL，而不只比较最终模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 checkpoint 族对照 |
| [Asymmetric REINFORCE](https://arxiv.org/html/2506.20520v1) | 2025-06-26 | 行为策略数据的正负更新权重可由基线改变；低基线定理的条件不同于 on-policy 对称使用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限定理与延迟采样实验 |
| [When Life Gives You Samples](https://arxiv.org/html/2506.20544v1) | 2025-06-26 | 语言/任务切片揭示英语采样与择优规则不能直接搬到各语言；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采样、择优与裁判协议局部 |
| [The kernel of graph indices for vector search](https://arxiv.org/html/2506.20584v1) | 2025-06-26 | 对内积等非度量检索建图时，把可导航条件与出边访问/内存预算一同约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：索引性质未证 RAG 端到端 |
| [PLoP](https://arxiv.org/html/2506.20629v1) | 2025-06-26 | LoRA 位置由同层真实/随机输入响应的归一评分决定，不预设只改 Attention 或 MLP；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限规模与任务放置对照 |
| [DiffuCoder](https://arxiv.org/html/2506.20639v1) | 2025-06-26 | 配对互补 completion masks 对抗同预算估计缺覆盖，改变 masked diffusion 的 GRPO 计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与温度相关的估计对照 |
| [Memento](https://arxiv.org/html/2506.20642v1) | 2025-06-26 | 将动态抽取的任务内事实和逻辑执行计划分开，测试检索和推理互相放大错误的分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短期派生状态并非持久内存 |
| [Decrypto](https://arxiv.org/html/2506.20664v1) | 2025-06-26 | 用同伴/对手互换及受控 ToM 任务分离交互协调和总体能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：游戏内评价反例 |
| [DemoDiffusion](https://arxiv.org/html/2506.20668v1) | 2025-06-26 | 将人示范重定向作中间动作先验，按去噪起点在先验与闭环机器人策略之间选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名机器人和环境；未证安全 |
| [MMSearch-R1](https://arxiv.org/html/2506.20670v1) | 2025-06-26 | 同时设置无需搜与必须搜的人口并计调用代价，评估何时搜而非只增加搜索能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界多模态问答训练协议 |
| [Prover Agent](https://arxiv.org/html/2506.19923v1) | 2025-06-26 | 区分生成子引理候选和 Lean 验证再合成，比较工具反馈与纯多采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可形式核验环境分支 |
| [BrokenVideos](https://arxiv.org/html/2506.20103v1) | 2025-06-26 | 从整段/帧级标签转到面向生成失败类型的像素级定位，诊断粗标签看不到的局部错误；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据与分割器局部评价 |
| [EAR](https://arxiv.org/html/2506.20151v1) | 2025-06-26 | 将概念擦除损失适配 AR patch 顺序，独立测擦除与全图效用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型、图像代理未证安全 |
| [Language Modeling by Language Models (Genesys)](https://arxiv.org/html/2506.20249v1) | 2025-06-26 | 设计者用受约束模块产生可验证候选，训练预算沿参数规模分档收缩而非直接全规模试错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限算子空间及规模选择 |
| [HiWave](https://arxiv.org/html/2506.20452v1) | 2025-06-26 | 高频补细节、低频保全局结构，在超出训练分辨率时处理 patch 拼接失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定图像模型推理分支 |
| [No Free Lunch: Rethinking Internal Feedback v2](https://arxiv.org/html/2506.17219v2) | 2025-06-26 | 重要修订：Lemma 3.1 显式对访问状态分布加权，不再使用逐状态式作为全局策略结论；不重复评分 | 深入完成 | 仅报告：修订的定理条件，不采任意 GRPO 保证 |
| [Desktop Extensions: One-click MCP installs](https://www.anthropic.com/research/desktop-extensions) | 2025-06-26 | 以归档包把本地 server + 依赖 + manifest 交给 host 的安装/启动目标；2 + 2 + 2 = 6，发布契约变化加深 | 深入完成 | 仅报告：产品打包，不是 wire 新版或新的权限语义 |
| [Gemma 3n Transformers support](https://github.com/huggingface/transformers/pull/39059) | 2025-06-26 | 公开架构集成显式绑定共享 K/V 层、MatFormer/PLE 及多模态编码接口；2 + 2 + 2 = 6，发布契约变化加深 | 深入完成 | 仅报告：精确代码产物，不推权重首公开/端侧 SLA |

## 4. 证据与知识整合

### [MNN-AECS](https://arxiv.org/html/2506.19884v1)

§3.1–3.3 将能量（实测功耗×时间）置于相对最快配置的 Decode 速度门槛下：先贪心找快配置，再移除或替换核心并验证速度，以实测和功耗启发式排序；Android 能设 affinity，iOS 主要以线程数控制，不能混当任意绑核。§5.1、5.3–5.5 在 5 Android/2 iOS、4-bit Qwen2.5/Llama3.2 与 8-bit Gemma2、固定 64–1024 输入/128–512 输出或四任务子集下，匹配同 MNN baseline，记录能量与速度。停充、预冷和电量条件是实验约束；8% 是搜索参数而非全局吞吐或用户感知保证，贪心不证明全局最优。式(7) 的最优速度不能直接换成部署 SLO；不采跨引擎倍率，无生产测量，不改 Ch44 以可测瓶颈解释 Decode 的主线。

### [Any-Order GPT](https://arxiv.org/html/2506.19935v1)

§2.3、§3/Figs 1–2：OpenWebText、相同 GPT-2 Small 规模 decoder-only、1024 context 下比较 L2R 和均匀 Any-Order，后者初期收敛慢；固定随机、块内重排及掺 10% L2R 对照区分了顺序结构与目标，不等任意排列必然低质。§4.3/Fig4、Table2 是另一对照：AO-GPT-Medium 的 KV 路径对比 encoder-only SEDD-Medium，长度 1024、batch 32，在给定步数与不同 top-p/温度下用 GPT-2-Large perplexity 测生成。在温度收紧下才有较可比的代理质量，无权把两个实验并成“扩散比 AR 快 25×”或把复杂度变结论签给服务端。作为 Ch24 分开 factorization、模型结构和 cache reuse 的局部对照保留，不写成替代。

### [CRUX](https://arxiv.org/html/2506.20051v1)

§3.2–3.3 用 Multi-News／DUC 人写多文档摘要界定参考信息，构造相关段落及问题；先按 oracle scope、同等上下文段落数和生成长限制，分测 context 特定问题覆盖、排序覆盖、密度与最终答案。§4.2/Table1 比无检索、oracle 与 BM25/dense/rerank 分支；§4.3–4.4 验 judge 与小样本人审、排序相关及 k 敏感性。中间与最终覆盖排序相关可帮助定位召回遗漏，但 k=20 时相关会波动，摘要限制范围并引入偏差，判分也依赖子问题及评委；不是因果归因或开放语料全事实覆盖许可。与 Ch76 的检索/生成分责一致，将此固定参考集合诊断留日报。

### [LeoAM](https://arxiv.org/html/2506.20187v1)

§4.2–4.4/Figs10–13：以重要性范围分裂/合并候选块；SSD 每块存逐维 min/max Key 摘要，先在 CPU 用当步 query 估边界，选中的块仍需回读完整 KV，抽象不是最终 attention 输入。早层保留较稠密的两级路径，流水压缩减少总搬运但新增解压与调度。§6.1–6.3/Figs14–17：RTX4090 24GB、120GB RAM、PCIe 4.0/SSD；FP16 KV，传输压缩 INT4；与 H2O-like、定长块和预取对照。端到端 latency 含 prefill+decode 的实验限 LongChat-7B、OPT-6.7B、PG-19/LongBench、128 输出与 batch 1/4/8；降低 KV 比例可劣化质量，不能用此替代 FullKV。摘要用 `LongInfer` 名称，正文命名及实验为 LeoAM；§4.3 `0.1 + 2/32` 与印出的例值不一致，不采用该例值。仅采用定性局部差额，不把磁盘近似读变成无损或 SLO 结论。

### [PAT: a new algorithm for all-gather and reduce-scatter operations at scale](https://arxiv.org/html/2506.20252v1)

精确 v1 [PAT/Figs5–10](https://arxiv.org/html/2506.20252v1#the-pat-algorithm)、[转换](https://arxiv.org/html/2506.20252v1#conversion-to-reduce-scatter-operations)、[Performance](https://arxiv.org/html/2506.20252v1#performance)：当合并可放进中间缓冲才采用反向维度 Bruck 式聚合，对数步高层下按可装数据量分子树；消息大时可退化成线性。一部分线性工作只是本地切分、装填与计算调度，不可由网络轮数代替。NCCL 2.23 当时实现限每节点一 rank 的跨节点路径；[NVIDIA 2025-01-31 Blog](https://developer.nvidia.com/blog/?p=95412) 已披露 PAT，本次是论文可核机制而非 release 或首次发明，不引厂商倍率。Ch36 原文区分 operation/algorithm 但只列 PAT 名称，已补实际缓冲约束和环形回退；独立 PRE/实际 POST 均由 `/root` 通过，源标记 `SF-2025-ARXIV-2506-20252`。

### [Context Attribution with Multi-Armed Bandit Optimization](https://arxiv.org/html/2506.19977v1)

§3 用 Thompson 抽样选输入片段子集，原输出的归一化 token likelihood 作回报；§4/Tables1–2 在 A100 80GB 上控制各归因器的 LLM 调用数，比较 ContextCite 等方法的 top-k 删除效应和 BERTScore，非每个模型/数据集都占优（例如小模型 SST2）。重复构造片段、无法取得 token 概率或重要性强相互作用均改变可行性，不能将响应归因当事实来源或授权。Ch76 只取作预算/代理质量实例，不新增一般因果结论。

### [Cross-Layer Discrete Concept Discovery](https://arxiv.org/html/2506.20040v1)

§2/Fig1 将下层激活经自适应残差编码后量化、用离散码重建高层，温度采样与 EMA 维护码本；§4.1/Table1，ERASER-Movie/Jigsaw 上删对应码并测 BERT／RoBERTa 决策变化，和聚类等对照；Table4 人评仅 19 例。比单层相似对照多了干预测量，但重构和删除均为模型内代理，不证码的概念唯一性、开放生成或 causal circuit，留于 Ch5 局部证据。

### [Universal pre-training by iterated random computation](https://arxiv.org/html/2506.20057v1)

§4 的有限模型族/先验预测界不等有界 Transformer 学到了 Solomonoff 最优；§6/Fig5 固定 512 长度、小型模型，先以迭代随机程序生成序列训练，再对 Wikipedia/Linux 比同架构重新初始化。预训练条件更早收敛到相近最优，但约两千万合成实例未计入该比较；§6.4 的重采样结果也不是数据免费或任意域改善。该局部交换支持分别记迁移样本与摊销成本，不据此改 Ch28。

### [Open-Ended Instruction Relabeling](https://arxiv.org/html/2506.20061v1)

§4 将失败轨迹里实际发生的动作/成就重标成可学目标，并使用环境规则监督及指令筛选；§5/Fig3 用 Craftax 原指令与简单/复杂变体、三随机种子比较条件回报与成就。增加的是已有轨迹的正信号，不是凭 LLM 描述制造真实成功；噪声标签、原轨迹可信范围及少见指令在有限 buffer 中遗忘是代价。只说明此可核验游戏条件，不推广到物理任务或任意 RLHF。

### [ToSA: Token Merging with Spatial Awareness](https://arxiv.org/html/2506.20066v1)

§III/Figs2–3 将 patch 深度映成空间 token，与语义 token 一起参与合并匹配；§IV/Tables I–III 在空间问答与 embodied QA 对照不合并和视觉特征合并，压缩下仍需比较计数/关系切片而不能只看平均准确率。§VI 明列依赖辅助深度图，RGB-only 的深度估计成本和漂移不能从 ViT 局部时间消去。此结果只限定 Ch23 的空间信息保留分支，不等任意 VLM 端到端提速。

### [PSALM-V](https://arxiv.org/html/2506.20097v1)

§3/Figs2–3 由视觉观察初始化符号状态，执行结果作为证据更新假设树，再交符号规划器验证计划；§4/§5 分开 ALFRED 等模拟成功与真实 BlocksWorld 的域恢复 F1/任务完成率，机器人局部失败仍可暴露状态假设错误。PDDL 不表达连续力学、视觉误识和随机执行也不自动可辨识；不把提出动作条件当作验证控制或执行授权。此受限 Ch79 规划反馈实例留报告。

### [AALC](https://arxiv.org/html/2506.20160v1)

§3 以留出准确率调度长度罚项而非固定罚项；§4/Table1 比 Qwen2.5-Math-7B、DeepSeek-R1-Distill-Qwen-7B 原模型、仅正确奖励及本法，Table2 和 Fig4 报跨数学测试与验证间隔/权重敏感性。缩短输出不是相同长度截断，正确率在若干测法并不都占优，解释性文字减少，评委可能偏长。只支持该训练评估的质量/长度取舍，不直接换算吞吐或普遍收益。

### [Seeing is Believing? Mitigating OCR Hallucinations](https://arxiv.org/html/2506.20168v1)

§3.3/Fig2 拆清晰字符、模糊区域与全局答题，§4 的 SFT/GRPO 奖励在缺视觉证据时不过度作答；§5/Tables1–3 对 Qwen2.5-VL-7B 的对照含标准 OCR 与奖励消融，判分受合成退化、标签范围及不同商用模型的接口限制。不能用模糊处拒答提升推导全部字正确或同分布外稳定；该视觉证据切片只保留报告。

### [COIN](https://arxiv.org/html/2506.20178v1)

§3/Fig2 对固定生成/打分与独立校准分集，用有限样本置信上界和阈值搜索控制被接受答案的条件错误；§4/Figs3、5 比 CommonsenseQA、TriviaQA 等多模型上的实测错误和保留正确项的能力。开放问答的默认 admissibility 由语义相似阈值定义，不等事实真值；需要同分布、校准单元独立及搜索控制，不能解释为单条回答已获保证。Ch66 已区分阈值、覆盖和放行风险，本论文只是受限实现对照。

### [DuoGPT](https://arxiv.org/html/2506.20194v1)

§4/Fig2 为稀疏乘稀疏向量的 decode 设计权重、激活和 fused kernel；用密集输出残差保护剪枝校准，非再训。§5/Tables1–4 将 LLaMA-2/3 的稀疏度、近似同 GPU 加速比较和 SRAM 取数匹配比较分开；GSM8K 表的 iso-fetch 不等完整墙钟。稀疏 index/调度及校准有实际代价，模型维度、input 与硬件未配平不能外推 serving。仅保受限 Ch49 工程分支。

### [UniCode²](https://arxiv.org/html/2506.20214v1)

§3.3–3.6/Fig2 用 SigLIP 聚类的 500K 冻结语义码本为锚，可训练级再精炼；AR token 与冻结扩散 decoder 各担不同职责。§4/Tables1–3 同报理解、生成与规模消融/利用率，跨方法的 backbone、数据和 decoder 并不配平，不能由更大码本直接推稳定性或全成本低。只保 Ch23 相关窄例，不把生成能力归给单一码本。

### [Mobile-R1](https://arxiv.org/html/2506.20332v1)

Stage2/3 和 Table3/Fig5 比 Qwen2.5-VL-3B 上单步 action 奖励与加入环境在线反馈后的整轨任务完成；后段相对 Stage1+2 任务率增量仅约 1.4 个百分点，不能用全模型对外 17 点差归因给 Stage3。环境重置、奖励、步数上限及状态可观测性是条件，在线训练有波动及交互预算，不等真实设备可靠性或权限。只保该动作/任务指标分责。

### [DipSVD](https://arxiv.org/html/2506.20353v1)

§3 将局部激活重要性与层对后续输出的敏感度分别入 SVD 保护；§4/Tables2、3、6 用 LLaMA、Vicuna 等在同名压缩比例下比既有 SVD 及两步消融，报告语言困惑度和任务平均。重要性需额外校准/搜索，不同层权重预算不能推以同硬件、同 token 延迟；仅保存压缩质量受层间传播影响的有限对照。

### [GPTailor](https://arxiv.org/html/2506.20480v1)

§3/Fig2 从同源但不同任务微调的 Llama 候选中选层、合并、删层；§4/Tables2–4 比不同搜索空间、剪枝比例与同源先剪/先合后剪。只在可拼接 checkpoint、指定校准准确率与分档试验预算下，不能宣称任意不同 architecture 层接口相容；Pareto 解受目标选择影响，搜索成本与部署延迟不可互代。留作模型压缩设计的受限报告证据。

### [ReCode](https://arxiv.org/html/2506.20495v1)

§3/Fig4 用约 2K 版本变动实例和组合正确性代理，文本 exact/edit 与语法通过分开；§4/Table2 固定 Qwen2.5-Coder 比各 GRPO 奖励并用 CodeUpdateArena/HumanEval+ 核对，非纯语法代理保证业务语义。7B DoRA、Python 数据科学 API 与小批多 API 测试不支持任意环境自动迁移。作为过期知识更新和执行验证之间的差距实例留报告。

### [OctoThinker](https://arxiv.org/html/2506.20512v1)

§3/Figs3、10–11 在同族 Llama 3.2 级模型比较数学语料、QA/指令格式、CoT 长度和预算，再看后续 RL 曲线；§4/Tables3–6 将稳定 LR 的约 200B tokens 与衰减阶段约 20B 的分支区分。长 CoT 带来深度也可能拉长输出和不稳，课程和 tokenizer/模型族不能外推到任意 base。固定优先记录训练 token 与下游 RL 成本，不从终点能力推统一缩放规律。

### [Asymmetric REINFORCE](https://arxiv.org/html/2506.20520v1)

§4/Theorems4.2–4.3 对给定行为策略的形式化设置区分基线在其期望奖励之下和之上；在无重要性修正的条件下条件改进不等最优收敛。§5/Figs1–3 与延迟更新 MATH、每 prompt 8 样本的对照说明离策略负奖励不同于 on-policy 跨样本抵消；近似基线、支持缺失、历史长 staleness 和预算并未获通用保证。保作训练判断的窄例，不把低基线当任何 GRPO 的配方。

### [When Life Gives You Samples](https://arxiv.org/html/2506.20544v1)

§2–3/Table1/Figs2、5–6 把温度采样与选择器分开，比较不同语言的 Arena、MGSM、WMT；同为五样本的 Table3 用多语言 evidence 的 MBR、判分器及单样本贪心对照，优势随语言/任务而异。裁判、语言证据池与生成/复评分调用次数是实验变量，win-rate 不是无新增延迟或所有低资源语种能力提升。留作 Ch20 采样策略的小批对照。

### [The kernel of graph indices for vector search](https://arxiv.org/html/2506.20584v1)

§3–5 由 kernel 邻接表示非 Euclidean 内积等去向，放宽为条件近似可导航；稀疏约束直接控出度，而非事后裁边。§6/Figs12–13 比不同数据、出度与截断图，评估 recall@1/有限回溯；kernel 拟合、内积尺度、图构建、长尾 recall 与更新未证明与主流 RAG 负载同预算更优。只记录向量检索索引设计边界，不引入 Ch76 的通用新索引。

### [PLoP](https://arxiv.org/html/2506.20629v1)

§2–3 对模块使用任务样本响应范数除随机基线，减少尺度混入；§4/Tables1–3 在 Qwen3-0.6B/1.7B（另有 Gemma3-1B 附录）比较 Attention、MLP 和评分选模块，GRPO 的一项比较匹配 Attention 的可训参数数而非只匹配 rank。范数是代理，受任务样本和预算影响，不是量化模型或大模型层的重要性保证；仅留 Ch30 的局部构造。

### [DiffuCoder](https://arxiv.org/html/2506.20639v1)

§4.2、§5/Figs2、7 和 Table2：对同一个 completion 成对采样互补 mask，使每个位置均被估计，比较 full-mask、随机不互补的同样本数以及不同 rollout temperature；并用不同生成顺序统计区分 AR 式单步与偏序解码。7B 代码模型上耦合对照更稳但对温度敏感，表选有限温度最佳，不证明 likelihood 严格无偏、其他领域或端到端加速。作为 masked diffusion 的优化计算实例留报告。

### [Memento](https://arxiv.org/html/2506.20642v1)

§3–4/Fig1 规划以符号子查询形成任务内事实表，逐步取证而后执行；§5–7/Tables1–2 固定 Llama-3.3-70B 贪心，在提供上下文、BM25 访问与合成多跳难例分别比较 CoT、IRCoT、ReAct 及回退。多跳可获益，但开域取证误差、计划生成、更多工具预算和合成任务优势不能从平均 F1 消去；事实表不是永久记忆或源事实，留作 Ch75/76 的临时状态对照。

### [Decrypto](https://arxiv.org/html/2506.20664v1)

§4–5 交换同伴/对手、与 GloVe/Word2Vec 专用基线和人类协作比较，并用小型 ToM 干预分开猜线索、揣测共享信息和互动。部分强推理模型在这些变体退步，总胜率也不是能分清各故障的代理；因此不能用一般推理榜单替交互 eval。规则、语言、提示和专用基线信息并非真实多 Agent 组织，留作有限负面证据。

### [DemoDiffusion](https://arxiv.org/html/2506.20668v1)

§3.3 将单个人类手轨迹重定向，在预训练机器人策略的扩散深度中取中间点再闭环去噪；§4/Table1、Figs3、5 对比开环与不看示范的同一机器人策略，模拟抓取含三种子及中间深度消融，另有具名实机任务。该对照表明噪声深度选择决定保留示范还是回归机器人动作分布；代价是姿态误差、额外去噪、预训练分布与实机反馈，非任意示范泛化、无配对数据成本或安全证明。

### [MMSearch-R1](https://arxiv.org/html/2506.20670v1)

§2–3/Figs2–3 将图／文搜索纳入真实网站依赖的轨迹，按是否需要搜索平衡样本并惩罚调用；§4/Table1 及 finding 5 将 GPT-4o 裁判的答对率、搜索调用相对上限、获客数据与奖励消融分开。正文与表对 search ratio 的分母表述不同，不能换算成延迟或付费 API 节省；索引时变、评委和定义改变须重测。有限证据支持训练策略学何时搜，不是通用可靠性或任意部署费用免除。

### [Prover Agent](https://arxiv.org/html/2506.19923v1)

§3 将自然语言的辅助引理、形式证明和 Lean 检查分别赋责；§4/Tables1–2 MiniF2F-test 对比直接尝试、迭代修订以及既有 prover，论文在 sample budget 中合计各阶段尝试。可接受的证明是 verifier 对给定形式规格的证据，不等规格正确；模型、搜索策略及尝试总量并不都同预算，也未测跨领域 Agent 通用任意工具可靠性。此可形式核验的工作流留报告。

### [BrokenVideos](https://arxiv.org/html/2506.20103v1)

§3/Table1 将生成视频的局部错误类型与掩码位置绑定；§4/Table2、Fig4 对 GLUS、SAMWISE、VideoLISA 训练前后测位置与边界质量，分开 artifact、正常、混合切片。可定位缺陷有助于反馈质检，但没有同训练费用的替代监督或对新视频生成器的质量证据；分割改善不等物理一致或来源鉴定，不作 Books 更新。

### [EAR](https://arxiv.org/html/2506.20151v1)

§3–4 说明扩散擦除目标不能原样迁移到 AR 顺序，采用窗口累计及选择性 loss；§6/Tables1、Figs5–7 在 Janus-Pro 上比较概念分类与 COCO-30K 的通用视觉代理，窗口消融和反复模板暴露分类分数可能错判。只支持限模型图像分支的目标/效用取舍，不证遗忘、理解能力不跌或安全部署；不记录可操作的规避步骤。

### [Language Modeling by Language Models (Genesys)](https://arxiv.org/html/2506.20249v1)

§3–5/Tables1、3–4 用受约束 causal block 接口和静态/执行检查先淘汰无效实现，再由较小规模训练带入下一档；评审、实现、验证和按尺度晋级各有成本。对照包括直接 prompt、去掉单位生成和验证器；125M/350M 的终项固定 25B/50B 训练 tokens，比 GPT2/Mamba2 等种子设计，选过的任务不是独立新分布。有效性的量纲不同于新架构最好、长序列显存更低或广泛泛化。新设计中间物与输入契约有实际价值，但此次不把有限研究算子空间写成平台规则。

### [HiWave](https://arxiv.org/html/2506.20452v1)

§4–5、4096² 对照和 Figs11–12：以低分辨率 SDXL 生成的全局结构和 DDIM 反演作为起点，对 patch 使用低/高频分责的引导。图像质量对照是作者在 RTX4090 24GB、同 prompt/seed 下生成并比较 Pixelsmith、HiDiffusion；无反演例出现明显接缝，低频替代消融仍出现重复。Table 2 另载 RTX3090 的运行时间且部分基线取自前文，不与质量对照拼作同硬件/同工作量的提速。作为 Ch24 的受限采样实例，不保证所有图像无伪影。

### [No Free Lunch: Rethinking Internal Feedback v2](https://arxiv.org/html/2506.17219v2)

本窗处理修订而非重收家族。§3.4 Lemma 3.1 的显示式从给定状态的局部协方差，变为依访问状态分布加权的近似策略熵变化；原文字仍提给定状态，判断以实际算式的聚合范围与条件为准，不替作者把两者识别为同一式。Propositions3.2–3.4 必须区分 token entropy 的目标等价和轨迹熵推导所需 tabular softmax/NPG 条件，不能外推到一般神经 GRPO。§4/Table4 效果依 Qwen 家族、MATH、VeRL 配置和训练阶段：部分 base 可先升后降甚至坍塌，Math 变体是反例，低熵并非更正确。更正只限定使用理论，不产生新的通用 Books 结论。

### [Desktop Extensions: One-click MCP installs](https://www.anthropic.com/research/desktop-extensions)

原始 [@anthropic-ai/dxt 0.1.0](https://registry.npmjs.org/@anthropic-ai%2fdxt/0.1.0) 在北京时间 06-26 发布，tarball 核包身份/文档存在，未执行安装；文章的 What's in a Desktop Extension／For Developers 说明 zip 内 server、依赖和 manifest 由 host 解释，替换逐机手填配置。这使安装凭据、兼容 runtime/系统及发布来源成为制品状态，不能由打包器存在推出一切平台可运行，亦不授工具的 effect-time 权限；没有匹配安装故障率或性能对照。网页 09-11 才将扩展名改为 `.mcpb`，本次只论 `.dxt`。Ch83 的 `stdio` 同机进程、package provenance 与 effect-time 授权已分责；具体包装采用只留报告，不改 MCP wire 语义。

### [Gemma 3n Transformers support](https://github.com/huggingface/transformers/pull/39059)

只采用 06-26 的 [精确合并源码 c63cfd6](https://github.com/huggingface/transformers/blob/c63cfd6a833d629a74c098933017c61dd755969d/src/transformers/models/gemma3n/modular_gemma3n.py#L1734)：后段选同 attention type 的早层 producer，按当前索引读取该层 KV；每层输入 embedding 门/投影和配置化 MLP width 明确了模型构造，音频/视觉处理独立出入。这里共享的是训练架构指定的缓存值，不是模型部署时任意替换层、跨请求复用或把局部量化的有效内存当权重总参数。[官方 release guide](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) 用于解释接口，没有把未定日期的 full weights 加入本窗。未运行 tests 或设备 benchmark；Ch45 已区分训练时共享与运行时压缩，不用一个集成版本改普遍性能判断。

## 5. 缺口与下一步

本窗终态保留项（不计候选、不用于正面证据、不进入 Books、不支撑无遗漏或性能/安全保证）：

- [Qwen VLo](https://qwenlm.github.io/blog/qwen-vlo/)：网页标签与 `article:published_time` 是 06-26T22:00:04+08，但[原仓库 PR](https://api.github.com/repos/QwenLM/qwenlm.github.io/pulls/51) 06-27 13:57:59Z 合并；[可读原档](https://web.archive.org/web/20250627144440id_/https://qwenlm.github.io/blog/qwen-vlo/) 捕获亦在北京 06-27（点查 06-26 档被重定向至该快照）。首个找到的[作者社媒公告](https://x.com/Alibaba_Qwen/status/1938604105909600466) 原页 403，身份线索不拿来证明首次公开。知道栏目日期不等知道稿件公开日；取得 06-26 已公开的原始作者发布/发布流水凭证或可靠的精确源时，仅重开 VLo；已验证的 06-27 仓库事件只作为相邻日线索。
- Gemma 3n 全量权重：[官方 full release](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) 页面日期级 06-26；[原档](https://web.archive.org/web/20250626165317id_/https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) 为 16:53:17Z，即北京 06-27，Hugging Face 合作方发布稿 commit 16:39:44Z 同样在次日。本日验证的是先公开的代码，不是可下载权重；需要权重首次公开时区明确的 author release 或模型仓库公开切换记录方重开。
- OpenAI [Deep Research API](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919)：具时区论坛公告属于北京时间 06-27，名为 `...-2025-06-26` 的 API snapshot 与 06-25 cookbook 日期无法确认第一次可调用；以后有 API 原始 release 事件或可合并的可信日期边界再恢复。06-27 论坛事件只路由，不在本窗重收。
- Z.ai 和 MiniMax：现存官方可读方向已定点查，历史完整日期目录不可复原；需官方原始本日目录快照或能定位的同日原件再定点重开相应一家，不将有界检索当历史完整性。用户要求保持停止的材料无主动重开条件，不作访问失败、零命中或候选。

窗外路由：Google [Performance Prediction](https://deepmind.google/research/publications/187733/) 页的目录日不替论文事件。对同 [arXiv DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2506.21718) 和当时 cutoff 联合核到 06-30 BJT，精确 v1 证据只交真实归属日独立审阅；不因目录显示 06-26 抢收。本窗没有尚可执行的待办。

## 6. 复核

复核者：`/root`（非日报作者，独立首批准入、PAT 实际写后和日级验收）
结论：通过

对回同日原始列表、36 个 arXiv 精确版本、1 个 Anthropic 初始包和 1 个 Transformers 合并版本，按各自主张复看决定性方法、主要对照、适用边界和 Books 处置。额外检查 RLIF v2 的状态分布条件、Thought Anchors 编号修订、LiteGD 的原有带宽边界，以及其余具名替换件；HiWave 已在本节复核中区分 RTX4090 图像质量与 RTX3090 单列测时。普通排除抽检 8 个，涉及 2D→3D Cognition、BIM Code Compliance、CycleDistill、Inference Scaled GraphRAG、WattsOnAI、SuperSONIC、Doc2Agent、Enterprise Benchmark；不据此声明原榜所有分类均逐篇审阅。原 npm、Gemma 代码的北京时间事件与三项隔离日期分读；未查用户已停止项目。

`TRAIN-DISTRIBUTED-TRAINING` Ch36 第 409 行实读原稿 §PAT、反向归约与前后论证：分开缓冲条件、轮次、本地工作和实现支持，未把旧算法写成被淘汰，未承诺性能。写后哈希 `0f3e6ab22055ec4102f8952a89d5e4c0dd95199002100d2b819399d4329bfab2`。V3 机器校验只确认结构与一致性。
