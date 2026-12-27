# 05-24 非作者分项证据复核

复核者：非本日报、非书稿作者。范围：北京时间 2023-05-23 资料窗；只复核作者当时已写的具名证据和相应处置。复用主协调的两个准入回执和 [Ch23/28 实际 POST](BOOKS_POST_INDEPENDENT.md)，未重签原榜或重新验收两段。本回执不是 §6 整日通过。

## 需作者收窄的表述

- [2305.12567v1 METRO](https://arxiv.org/pdf/2305.12567v1)：§4/Table 1 的确是同一个可见 source 可能对应多个“仅遮蔽词”的正确 target；改为完整目标序列供 teacher forcing、只在初始被选位置计 CLM 损失，RTD 监督放在 encoder。§6.2/Table 4 的 57.97 要直称 **METRO-T0++（base 预训练消融设置、同 T0++ Train 微调管线）**，53.20 是同一列 T0++ 比较行，53.97/49.20 是另外两种消融，不是 Table 2 的某个跨尺寸模型差值。§6.3/Fig. 4 则是 **base++** 预训练的 checkpoints 与实测预训练墙钟，不和 Table 4 共用 base 配置，也不是含微调的端到端墙钟。Ap. A.6 的辅助层数约三分之一正确。机制成立，以上两组条件应明分；不构成 Books PRE 或授权。
- [2305.12689v1 FIT](https://arxiv.org/pdf/2305.12689v1)（6 分）：§3.2 的 shift 正是从上一组读 latent、否则同组写读会提前看到未来；附录 B 有固定每组 latent 数的注意力式 `c1 L n + c2 (L/n)^2`，由分组宽取随 `L^(1/3)` 变得到长度指数 `L^(4/3)`，原 PDF 末式印成 `O(n^(4/3))`。正文可保对 `L` 的推论，但应标为由同段两项得到并指明符号误写，不能称是原式所印；不推广到固定组宽或长文本推理。Table 5 自回归图像 BPD 3.46→3.45、1.2→1.0 steps/s，Table 6 的组层对照有变化项；维持仅报告。

## 已核对的分项

- 深入：[2305.13245v1 GQA](https://arxiv.org/pdf/2305.13245v1) §§2–3/Table 1/Fig. 4：先组内均值 K/V，再继续训练，不是 inference-only；T5-XXL MHA/MQA/GQA-8 开发集均值 47.2/46.5/47.1，均值混合不同任务量尺，不能视为无损。正文的 TPUv4 各配置最大可放 batch/各自并行度不固定，因此不把单位有歧义的数字读成统一 decode 延迟。已有覆盖判断可保。
- 标准 6 分：[2305.12356v1 格式选择](https://arxiv.org/pdf/2305.12356v1) §5.1/Table 2 的 LLaMA-33B WikiText-2 perplexity 4.33→4.30 与 LAMBADA accuracy .858→.845 同时成立；§5.2 的构建时间不等于推理时延。[2305.13144v1 长度调度](https://arxiv.org/pdf/2305.13144v1) §4/Tables 4–6 确认是 10,000 个 Alpaca 离线请求、单 A100 80 GB/Vicuna-7B 及 1.22→2.27 samples/s，预测及失配重算在机制内，429 个真实收集提示不是该分母，VBS 正文公式与实验短请求算法方向相反；无需补公式。[2305.13068v1 TRICE](https://arxiv.org/pdf/2305.13068v1) §§3–4/Table 1/Fig. 3：只采用普通计算器证据，ASDiv/SVAMP 69.2/31.4→70.6/35.9；未训练 76.4% 是答错 proxy，和两个训练分支真实调用比不是同口径。
- 标准 6 分：[2305.12129v1 MiniMoE](https://arxiv.org/pdf/2305.12129v1) §4.5/Table 5 同 .68 GFLOPs、参数 17.2M→28.3M、吞吐 485.3→433.1；表内 `tokens/ms` 对正文称微秒的冲突真实，只能保同表方向。[2305.12458v1 Infor-Coef](https://arxiv.org/pdf/2305.12458v1) §4/Tables 2–3 分开 4.2× batch padding / 5.0× sequence padding 的算量估算，SST-2 93.0→91.2 不是腾出的墙钟。[2305.12816v1 ISS](https://arxiv.org/pdf/2305.12816v1) §§3/5/Tables 5/7：AGNews 开发集同 20% 时 94.40 对 94.16，60% 时几乎同分；最后层的影响估算和训练分别付费。Ch27 当前梯度选择、warmup 和独立回归段足以承载该边界。[2305.13002v1](https://arxiv.org/pdf/2305.13002v1) §§2–4/Table 2：五种子 test Macro-F1，40 标签 SST-2 的 TAPT/ADAMATCH 82.6/42.6，20 标签 IMDb 的方向反转为 86.9/94.4，维持仅报告。
- 深入：[2305.13016v1 Iterative Forward Tuning](https://arxiv.org/pdf/2305.13016v1) §§3.1–3.2/4.1–4.2：修改的是派生的演示逐层 K/V，不是模型权重或普通 prefix cache；每轮读出且报告 15 步内最大结果，不能把表格读成独立定步数的部署收益。Ch75 已写 reader 绑定、预制备/存储/消费全账和回读条件；保已有覆盖。
- 标准 6 分：[2305.13299v1](https://arxiv.org/pdf/2305.13299v1) Table 2 的两模型对 h2 指令 −2.4/+24.2、去歧义示例 +18.6/+21.1 是选择过的人口下的读数，h1/h2 不是镜像实验。[2305.13269v1 CoK](https://arxiv.org/pdf/2305.13269v1) Tables 2–3：triplet 26.1%→54.1%、SPARQL 37.0%→41.2% 属查询评价；同一小 FEVER 设置 55.0%→58.0% 才是最终答案，与其他组不混。[2305.12740v1 IKE](https://arxiv.org/pdf/2305.12740v1) Tables 2–3：GPT-J 目标 ES 99.7→100，邻域 NS 37.9→77.0，去 retain 时目标仍 100、邻域 11.5；不是持久权重编辑。[2305.12295v1 LOGIC-LM](https://arxiv.org/pdf/2305.12295v1) Table 3/Fig. 3：普通逻辑题 ProofWriter 68.11→79.33、PrOntoQA 98.79→93.60；消除执行错误不能认证自然语言翻译语义。
- 标准 6 分：[2305.13062v1 表格](https://arxiv.org/pdf/2305.13062v1) Table 1：同 HTML 去分隔时 cell lookup 44→59、合并格 76.67→70.33，不采用正文和表中容易混读的次序解释。[2305.13091v1 摘要评价](https://arxiv.org/pdf/2305.13091v1) Tables 6/7/9/10：RTS 一致性跨 1,200 例 Spearman .313 与单系统 M12/M22 −.010/−.111 正确；后者不主张显著负相关，11 个配对的 81.8%/54.5% 是另一分母。[2305.12535v1 归因](https://arxiv.org/pdf/2305.12535v1) Ap. C/Table 7：SVA-1 .641/.389 与 NPI .417/.663 是 ALTI-Logit/erasure 的标注 MRR 反向，不能解释为普遍因果。[2305.12954v1 合成蒸馏](https://arxiv.org/pdf/2305.12954v1) Tables 5/6 的两组确在 100 扩散步，代理 −.292→−.016、学生 57.22→54.78；Table 8 更换教师的反侧和 Table 9 训练曝光对照不等于合成成本配平。这些不增加 Books 写入要求。

## 补核：八项精确父子修订

- **需收窄 §3 措辞：** [2212.14815 v1](https://arxiv.org/pdf/2212.14815v1) / [v2](https://arxiv.org/pdf/2212.14815v2) 新的是 §3.3 和附录 A.1 的 stride 推导与测量协议，不是本文新增一组独立对照实验。附录复用已有 Figs. 1/4 作说明：汇总可覆盖长度，针对单个目标 token 只能按大小 k 的块读。建议将「新增按 stride 采样的探针对照」改为「新增 stride 探针协议及粒度、计算开销分析」；仍是机制限制的实质更版。
- [2304.11406 v1](https://arxiv.org/pdf/2304.11406v1) / [v2](https://arxiv.org/pdf/2304.11406v2)：v2 §3 和 Tables 1–3 确分未见用户与按时间持出；Appendix A.2 明确有单用户跨 split 的时间关系。不能把 v1 的单个主评测表作两种评测的混合对照，也不由公开历史输入推生产权限。
- [2303.04137 v2](https://arxiv.org/pdf/2303.04137v2) / [v3](https://arxiv.org/pdf/2303.04137v3)：仅核普通桌面/模拟评价。Fig. 12 的窗口消融在 v2 已有；v3 §VIII 明列示范不足和推理成本限制，Appendix G 明列每任务先取各方法组的最佳变体再算差，不能解释为上线前锁定单一策略的平均收益。
- [2212.10325 v4](https://arxiv.org/pdf/2212.10325v4) / [v5](https://arxiv.org/pdf/2212.10325v5)：父版已有 QQP/V100/batch 50 墙钟；v5 Appendix I/Fig. 9 是 QQP 样本上两位英语熟练学生盲比，没有增加同质加速或可推广人评。两项测量分开。
- [2301.10972 v3](https://arxiv.org/pdf/2301.10972v3) / [v4](https://arxiv.org/pdf/2301.10972v4)：原 PDF p. 5/Table 1，64、128 方图在固定 8×8 patch 时分别从 256×512、1024×512 改 64×512、256×512；256 及以上同原表。窄勘误，不是新的 FID、计时或调度实验。
- [2303.00807 v1](https://arxiv.org/pdf/2303.00807v1) / [v2](https://arxiv.org/pdf/2303.00807v2)：v2 §4.7/Table 6 的 BEIR nDCG@10 是真实新增，五个 reranker 各 20K 合成查询，Promptagator/GPL 的数直接来自论文；保 v1 已有的 LoTTE 延迟人口，不移给 BEIR。
- [2305.10250 v2](https://arxiv.org/pdf/2305.10250v2) / [v3](https://arxiv.org/pdf/2305.10250v3)：PDF p. 5 确为开源适配的 r 128→16，A100/三轮未变；不是记忆机制改版或重跑的证据。[2305.04091 v1](https://arxiv.org/pdf/2305.04091v1) / [v2](https://arxiv.org/pdf/2305.04091v2) 则在原错误分型分析之外新增“显式计划”判读，100 中 90；不把两处 100 样本假定独立或把计划存在当执行。

## 其他交叉核对与停点

- 深入：[2305.13048v1 RWKV](https://arxiv.org/pdf/2305.13048v1) §6/Appendices H–I、Tables 3–4、Figs. 10–11：14B 附近的 GPT-level 是插值；实际异尺寸 Pythia/GPT-NeoX 不是该行。Appendix I 开头对 Fig. 10/11 的次序写反，**图注**确为 10 内存且不计模型参数、11 时间。FP32、A100/CPU 只限原条件，不复核或重归已有架构/制品日期。[2305.13264v1 英语读口](https://arxiv.org/pdf/2305.13264v1) §§3–5/Fig. 2 的直接似然、元语言提示与 Flan-T5 反侧支持限定结论；Ch66 的分词、候选支持与归一检查已有覆盖。
- 标准 6 分：[2305.12718v1 HighLight](https://arxiv.org/pdf/2305.12718v1) §§6–7/Table 3/Fig. 15 的结构限制、1024² 合成和三个模型，以及 Sparseloop/Accelergy + 部件 65nm RTL 面积/能耗估计，都不等流片或通用 GPU 实测。[2305.13300v1](https://arxiv.org/pdf/2305.13300v1) 仅独核良性 QA 汇总 Table 5 的 52.9→59.7 和回答类别，未使用或复述诱导材料构造。
- 具名排除：[2305.13168v1 VINE](https://arxiv.org/pdf/2305.13168v1) §3.4.3 确只有十组测试、每关系两例演示，27% 不能按十组直接还原评分单位；没有用于识别真实/虚拟差额的同题对照可支撑准入的机制命题，维持排除。

复核限上述确版方法、局部比较和反侧，不把标准档升级为附件遍历。To Repeat 和视觉 tokenizer 的 Books 写入复用已通过的独立回执，不扩大其技术或版本命题。没有编辑日报、Books 或共享状态。

## 作者修正读回及 MMS 定点

- 读回 [05-24 §3–4](../../24/README.md#3-候选与判断)：METRO 的 Table 4 base 消融与 Fig. 4 base++ 预训练墙钟已确切分开，FIT 已交代末式变量，stride 改为新增测量协议。三处原纠正关闭。METRO 新段沿用主协调[实际独立 POST](METRO_POST_INDEPENDENT.md)，本回执不重签书稿。
- 对读 [带发布时点的 Newsroom](https://about.fb.com/news/2023/05/ai-massively-multilingual-speech-technology/)、[较早固定 README](https://raw.githubusercontent.com/facebookresearch/fairseq/728b947019fd186753197add48c39cbb24ea43e2/examples/mms/README.md)和[现存作者技术稿](https://ai.meta.com/blog/multilingual-model-speech-recognition/)。Newsroom 源页 `article:published_time=2023-05-22T16:15:45+00:00` 落北京 05-23 00:15:45，但其现存文本后改过；能认当窗事件，不能用它把同一时刻赋给所链作者全文或 PDF。Newsroom 所述语言覆盖规模在更早公开的配套 README 已有，不能再领同套制品；其中没有可将作者稿的 **54 语种 FLEURS/Whisper WER** 对照定到当窗的新证据。固定 README 的 BibTeX 只有同题名、作者和 arXiv 年份，不能证当时 PDF 可下载；现存 FAIR 出版页 `citation_date` 也只到 05-22 日期，无时区/时刻。支持将具时 Newsroom 作为传播记录，技术首公开仍隔离，凭同期带 dateline 的作者技术正文或可定位的同版下载证据定点重开。未下载或播放任何音频。
- 现有两批 25 个新稿已覆盖：此回执定点核 23 篇的 §§/表图与处置，另两篇沿用准入外已有的 Ch23/Ch28 独立证据及实写回执；八项重要修订均已逐对核。§5 的「第二批证据待非作者」可据此关闭至当前稿。整日仍未签：§3 自标非终表，尚待作者完成其余 New/Cross/Replace 停止边界；MMS/RWKV 不能搁成无条件待办，也不能拿缺档作新正面证据。下一轮仅复核最终新增项、真实停止点和已隔离范围。
