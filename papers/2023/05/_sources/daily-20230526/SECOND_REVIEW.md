# 05-26 非作者分项证据复核

复核者：非本日报或书稿作者。范围：北京时间 2023-05-25 资料窗；仅看当前已写 §3–4 中原有候选、具名修订/排除及已存在的来源端点。不重做 [首批准入](ADMISSION_INDEPENDENT.md) 或 Ch17 写前/写后。不是 §6 整日通过。

## 需修改

- **MQUAKE 数值所在列错配。** [2305.14795v1](https://arxiv.org/pdf/2305.14795v1#page=6) Table 3/§4.2，GPT-J 的 Base→MEMIT **Multi-hop（非 CoT）**是 `43.4→8.1`；同表 **Multi-hop (CoT)** 是 `42.1→12.3`，edit-wise/instance-wise 为 97.4/94.0。请改 §4 的「多跳 CoT 由 43.4 到 8.1」，保已有“单编辑通过不替代依赖链读回”的结论；Table 5 又按编辑数量分列，勿合并。
- **FLAN-MOE 模型名不等总参数。** [2305.14705v1](https://arxiv.org/pdf/2305.14705v1#page=6) §3.3/Table 1：MMLU Direct 65.4/59.6、每 token 算量 32.1/91.6 GFLOPs 无误；本版同页正文把 FLAN-ST32B 写为 32B 总参数，Table 1 的 `Total # Params` 却列 259B、Appendix 部分表又按 32B 档称呼。只保具名模型和每 token 算量，不自行认 32B 是池总容量或两者参数配平；可在 §4 简记原件口径冲突。不影响 6 分标准档的有限结论。
- **DSEE 尺寸并非三任务两两不同。** [2111.00160v3](https://arxiv.org/pdf/2111.00160v3) Table 12 同行最高值：STS-B 与 QNLI 均在 16，MRPC 在 32。§4 建议「最优尺寸随任务变化（并非每项都不同）」；Table 13 的 DSEE 安排 70% 总参数、MAM/LoRA 100%，QNLI 94.4/94.7/94.8、RTE 84.9/80.4/85.2 无误，不改变重要修订判断。
- **AutoCompressors 吞吐是近似匹配。** [2305.14788v1](https://arxiv.org/pdf/2305.14788v1#page=8) Table 5：单 A100 无 batching，512-token 原文的 top-1 REPLUG 是 18 examples/s、困惑度收益 6.65%；fused 的 top-10 摘要是 17 examples/s、4.59%。§4 改「约相同吞吐」或列出原数，不能读成锁定相同 top-k、同速或线上端到端成本。Table 4 同 AutoCompressor 的 BoolQ 60.2→55.8 真是反向。
- **Gorilla 不是四格都固定同一训练分支。** [2305.15334v1](https://arxiv.org/pdf/2305.15334v1) Table 1 的三项检索 40.32/61.82/67.20 可并列；所引 59.13 是另一个**无 retriever-aware 训练**的 zero-shot 栏。按 Table 2 明示两种微调配方，别用「同一 Gorilla」把四格说成只切换测试检索；可写「检索感知模型三项对比，另报无检索训练分支基线」。AST 指标和实执行仍分开。

## 其余首发证据与处置

- 深入：[Gorilla v1](https://arxiv.org/pdf/2305.15334v1) §§3.3/4.1/Table 1 核普通模型加载 AST 子树代理，Torch Hub 40.32/61.82/67.20/59.13；注意输入检索文档的模型与无检索分支是测试配方，不把它写成固定参数下只换检索器。Ch78 的文档、调用及执行复核已覆盖。[ALCE v1](https://arxiv.org/pdf/2305.14627v1) §§3.2–3.4/5.3/6、Appendix D：被引分段联合可支持一句，边际去除法会罚部分支持；gold passages 仍落后可检索覆盖，复制段落接近高引文分仍漏答。Ch76 分开覆盖、引文支撑和来源信用，维持已有覆盖。[RAP v1](https://arxiv.org/pdf/2305.14992v1) §3/Table 2/Fig. 5 的数学题 29.4/46.8/48.6/51.6 为同题不同采样/树展开，非等调用；Ch79 的推测 transition 与真环境提交分责足以覆盖。
- 深入：[PCW v1](https://arxiv.org/pdf/2305.15262v1) §§2–3/Table 3 的 500 个 HotpotQA distractor 样本，LLaMA-7B 两示例 14.53/0.07 与六示例 20.13/19.13 是同列窗口比较、非所有示例数固定跌幅；独立投票分类不能充当跨窗 CoT。[Calibration v1](https://arxiv.org/pdf/2305.14975v1) §2/Table 1 的十次采样口径、TriviaQA .144/.096 对 .048/.049，TruthfulQA .442→.199 但 acc@50 .422→.395 均正确；ECE 不是选择性覆盖风险。沿用当前覆盖，不写入新章。
- 深入：[READ v1](https://arxiv.org/pdf/2305.15348v1) §§2–4/Tables 1–2：训练的是旁路 RNN、主干仍前向；84.97/84.89 与 2.06/10.58 kWh 分属任务分和利用率线性估计，推理内存 0.966 GB 反高于 0.948 GB。Ch30 分开旁路和主干反传；不转述为整机节能或推理缩容。[WTA-CRS v1](https://arxiv.org/pdf/2305.15265v1) §§3/5、Tables 1–2、Figs. 6/9：无偏只系于该矩阵乘积/反向权重梯度；T5-Large LoRA 87.7 vs 合用 87.4，单 A100 峰值、T5-3B 多卡可容 batch 和 Fig. 9 单卡吞吐不互换。小算子可能更慢，能跑更大 batch 不等锁同 batch 更快。
- 标准 6 分：[Barkour v1](https://arxiv.org/pdf/2305.14654v1) §VI/Table III/Fig. 8 的原平台 0.77/0.73、24.6s/25.8s 及正文 71/图注 70、另一组 19 的限制均应保；不同提示权限，不作环境安全认定。[CAD v1](https://arxiv.org/pdf/2305.14739v1) §2/Table 3 对 OPT-13B 的普通 NQ 29.2→32.2、冲突 NQ-SWAP 18.8→36.9，两路前向/状态计费；不据指定证据可信前提宣称外部事实验证。[Diffusion ODE SR v1](https://arxiv.org/html/2305.15357v1#S4.T1) §§3.3–4.1：约 36M SR3 风格、64→256 bicubic，参考集合 300 HR/LR patch 对；DIV2k 同 DDIM-50 比 LPIPS .1483→.1053/PSNR 28.55→28.65，DDPM-100 PSNR 29.16 仍高。只证此权衡。精确 DOI 的 `registered=2023-05-25T01:21:33.000Z`（findable/arxiv.content）与当年时槽组成北京时间范围，不是直接公开时间或跨列通则。

## 十二项重要修订的确版核查

- [2206.02336 v2](https://arxiv.org/pdf/2206.02336v2) / [v3](https://arxiv.org/pdf/2206.02336v3)：§6.3/Figs. 5–6 新增两组各 100 的单盲筛样；31%→20% 计出现多余步骤的路径，不是步数下降比例；错误组 17% 反侧成立，旧 Table 6 终答 82.3→81.5 不能当新实验。
- [2212.10356 v1](https://arxiv.org/pdf/2212.10356v1) / [v2](https://arxiv.org/pdf/2212.10356v2)：v1 Table 3 的 1024 训长/8192 测长，∆=6 为 39.4/169；v2 §5.2/Table 2 的 2048 训长同档为 6.2/19.9，显式窗口仍只训 1024。不改个体历史回读或等预算结论。
- [2304.09842 v1](https://arxiv.org/pdf/2304.09842v1) / [v2](https://arxiv.org/pdf/2304.09842v2)：只核良性 QA 的 Table 5；v2 在已生成程序禁用模块、ChatGPT/文中所述 500 测例，−7.8/−2.2 和 −0.2 核实。不引入重新规划、不把 Fig. 6/7 的 GPT-4 转移图当同底模同试验。
- [2305.10429 v1](https://arxiv.org/pdf/2305.10429v1) / [v2](https://arxiv.org/pdf/2305.10429v2)：父版已有 proxy 尺度及目标模型曲线；v2 Fig. 8/Table 8 的变化是观测配方及轨迹，Pile-CC .6057→.1199、OpenWebText2 .1019→.3289，EMA 只在图报告。Ch27 的 proxy/目标尺度和域内/域外分别验收已覆盖；不签 50k 早停。
- DSEE 两版核查：[v2](https://arxiv.org/pdf/2111.00160v2) 已有训练及部署剪枝定义；[v3](https://arxiv.org/pdf/2111.00160v3) 的补充 Table 12/13 是尺寸/同骨干质量对照，须按上面的最高值修正。
- [2212.09662 v1](https://arxiv.org/pdf/2212.09662v1) / [v2](https://arxiv.org/pdf/2212.09662v2)：MatCha v2 §5.2/Fig. 2 的 100 问减 7 后允许同题多类，7.5% 属图表属性且该类不及 PaLI；又抽 100 个错例减 21 不是同分母。
- [2212.10505 v1](https://arxiv.org/pdf/2212.10505v1) / [v2](https://arxiv.org/pdf/2212.10505v2)：DePlot 父版已有 RMSF1、跨基准反侧和颜色/位置局限；v2 Table 1 新增 RNSS/RMSF1 人评相关 .46/.87，Table 5 真加 FlanPaLM+Codex 配方（ChartQA 79.3、PlotQA 66.6），Table 7 为具体颜色丢失示例，不说这个失败概念第一次出现。
- [2301.13362 v2](https://arxiv.org/pdf/2301.13362v2) / [v3](https://arxiv.org/pdf/2301.13362v3)：v2 已给 SFT-PG 主结果，v3 Appendix E/Table 4 实增同 CIFAR10 固定 NFE 的 DDIM 系列比较；10 NFE 2.28/4.70、8 NFE 2.64/2.57 的顺序正确，NFE 不配平训练。
- [2305.10855 v1](https://arxiv.org/pdf/2305.10855v1) / [v2](https://arxiv.org/pdf/2305.10855v2)：TextDiffuser 的小字符/复杂字体 VAE 重建在父版已有；v2 Appendix Q 新出的多关键词布局乱序重叠是另一处，不是测得的总体频率。
- [2212.08408 v1](https://arxiv.org/pdf/2212.08408v1) / [v2](https://arxiv.org/pdf/2212.08408v2)：v2 CPM-Bee Table 6 的 61.9/82.4/85.6 是不同 shot 的五种子均分，Appendix B/Fig. 5 也只在三个人工预设的同类情感任务，保模型分数接口要求。
- [2212.10380 v1](https://arxiv.org/pdf/2212.10380v1) / [v2](https://arxiv.org/pdf/2212.10380v2)：v2 Fig. 3 的共享词投影 63%/53% 对 16%/8% 是 top-20 覆盖，不是相关文档召回；Tables 3/9 的 S-MPNet 词项增强 43.1/44.6 到 44.1/45.7 与 DPR 反例按原各基准。
- [2305.11169 v1](https://arxiv.org/pdf/2305.11169v1) / [v2](https://arxiv.org/pdf/2305.11169v2)：只核良性 Karel。原本已用替代语义训练 probe；v2 Appendix B/Figs. 8–10 的替代置换、时间两侧和深度 1 之后趋随机是探针读出，不是干预模型执行或一般程序正确性。

## 已有来源与具名尾项

- 用[01:12:53Z](https://web.archive.org/web/20230525011253id_/https://arxiv.org/list/cs/new)和[15:39:32Z](https://web.archive.org/web/20230525153932id_/http://arxiv.org/list/cs/new)的原始缓存验证：都有 `announced Thu, 25 May 23`，SHA-256 同为 `2bfb3bd25acb2d61841debc6a6dfaf92cac521eaf27df01715cd7ae22c0200d7`，独立解析 968 个唯一有序编号，New/Cross/Replace 为 614/77/277。只把整体作为定位与停止边界；未把 968 条当逐项审阅量，也未补筛未获准新题。精确本窗 DataCite 原缓存 1,060/4 页只作登记补路。
- 官方 Atom 的北京时间 05-25 切片实际 0 entry；OpenAI News RSS 1,492 项裁得唯一 [Democratic inputs to AI](https://openai.com/index/democratic-inputs-to-ai/)，07:00Z，原文是征集试验而非系统变更。Meta Newsroom 原响应 `[]`、FAIR CDX 05-24 06:05:53Z 早于窗，Google Publications 捕获 05-26 22:28:36Z 晚于窗。DeepMind 仅核 CDX 时间，最早命中 05-25 17:20:18Z 已晚于截止，不读该材料技术内容或把最早抓到当首公开。GitHub 原页面内嵌数据：ChatGLM 主支四次均为北京 05-24；ERNIE develop 的 `commitGroups=[]`。这些是具名入口的边界，不替机构全日目录；Seed 不凭年档零点认论文可读，不取音频。
- 七个具名更版尾项：[#766 Dynamic Token Pooling v1](https://arxiv.org/pdf/2211.09761v1) 的 Appendix A/Table 2 与 [v2](https://arxiv.org/pdf/2211.09761v2) 正文 Table 2 的三行 text8 BPC 同；[#785 Self-Verification v3](https://arxiv.org/pdf/2212.09561v3)/[v4](https://arxiv.org/pdf/2212.09561v4) 保同一 SC/PAL（如 GSM8K 78.32），可见删说明不证撤稿或代码撤回；[#809 REPLUG v3](https://arxiv.org/pdf/2301.12652v3)/[v4](https://arxiv.org/pdf/2301.12652v4) 加权、KL 和普通检索核心行（如 Davinci BPB .80/.77/.75）均已有。
- [#956 Grammar v1](https://arxiv.org/pdf/2305.13971v1)/[v2](https://arxiv.org/pdf/2305.13971v2) 从同核心语法/长度消融之外新增定性微调讨论，作者明确无系统比较；[#967 ChatCoT v1](https://arxiv.org/pdf/2305.14323v1)/[v2](https://arxiv.org/pdf/2305.14323v2) 的良性数学/HotpotQA 主表已在父版（后者 38.0/31.4/53.8/59.1），不重复计。[#938 Knowledge Clashes v1](https://arxiv.org/pdf/2305.13300v1)/[v2](https://arxiv.org/pdf/2305.13300v2) 仅核普通汇总 Table 5，POPQA 的 52.9/59.7 同，不重计改名。未读诱导示例的构造方法。
- [#916 UniWeb v1](https://arxiv.org/pdf/2305.10998v1)/[v2](https://arxiv.org/pdf/2305.10998v2) Tables 2–4/8 不把实时 QA 旧行（66.7/56.7）改成新结果；v2 论文声明有链接，官方[固定 tree](https://api.github.com/repos/RUCAIBox/UniWeb/git/trees/0545ae6aba56fd78b66af5b88fc5f9eca0b976d6?recursive=1)独立读取不截断且只有 README。留「本次未验证制品发布」，不凭当前状态断言从未发布。前批代表排除的 [#163](https://arxiv.org/abs/2305.14671v1) 完整题摘属综述、非新实证；[#387](https://arxiv.org/abs/2305.15005v1) 完整题摘和可见局部对照属任务特定监督小模型与少样本 LLM 的比较，保有限反侧，不当等监督预算的通用机制。

当前表头的 26 项含 Ch17 条目：此回执核 13 项首发技术证据、12 项重要修订，本窗共 25 个非 Ch17 证据行；Ch17 仅复用主协调已有记录，未作新 PRE/POST。已覆盖列明具名尾项，不宣称未知尾项或机构受阻目录已读完。待作者纠正上述事实、完成其余主题的实际停止条件并锁表后，才有整日语义判决。

作者修改读回：[§4 现文](../../26/README.md#4-证据与知识整合)已按五项校准分开 MQUAKE 的 CoT/非 CoT 列、FLAN-MOE 名称与总参数、DSEE 的并列最优、AutoCompressors 的近似吞吐和 Gorilla 的训练分支。这五处关闭；此处不读回第二组前 11。后 19+7 的准入先复用[第二组回执](SECOND_ADMISSION_INDEPENDENT.md)，须等新作者实际段落再核证据、处置和必要窄论点，不提前代签。日期来源补缺由主协调核，本回执不重复。
