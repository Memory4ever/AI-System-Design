# Daily Research — 2023-03-02

**规范：** V3
**窗口：** 2023-03-01 ～ 2023-03-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:22:47+08:00

## 1. 结论

13 个当窗材料家族已独立验收，12 项标准、1 项因评估粒度的设计反证深入。811 个唯一登记 DOI 只用于主题发现，不代原榜或更版覆盖。句段评分不随系统排序同向，双向编码不等可流式，模型化稀疏吞吐不等芯片测量。Books 2 项已有覆盖、11 项仅报告，未改书。Meta-mapper 核心已由早稿排重；只保留具体扩展实验的日期与来源覆盖缺口。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方新闻 RSS 已读 1,492 项，裁窗 0 | 已检查 | 仅现行 RSS 日期回填 |
| SRC-ANTHROPIC | 精确 Research CDX TLS，Availability 03-09 17:15:57Z 在窗外 | 受阻 | 无本窗原目录或具名原发 |
| SRC-GOOGLE-AI | Atom 有搜索数据集展示和年度交流回顾，无入围；[Pubs 同窗 02-28 17:03:09Z HTML](https://web.archive.org/web/20230228170309/https://research.google/pubs/) 已实取，页面指的精确题录 JSON 归档与现站均 404；DeepMind 近邻为窗外 03-12 | 受阻 | 缺原题录数据、日期字段和 DeepMind 同期档，不从页面外壳认定无条目 |
| SRC-META-AI | Newsroom 当窗数组空；FAIR 精确 CDX TLS，近邻 02-28 05:57:31Z 在窗外 | 受阻 | 缺本日真实 FAIR 目录与分页 |
| SRC-QWEN | 具名官方通义千问发布在 04-11 | 不适用 | 限 Qwen 公开路线 |
| SRC-DEEPSEEK | 官网定窗原 CDX 返空 | 受阻 | 无同期可读题录，不称零发布 |
| SRC-MOONSHOT | 官方 MoonshotAI 公开 org 创建于 03-28 | 不适用 | Kimi 具名路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停未访问 | 受阻 | 仅用户解除后恢复 |
| SRC-ZAI | Research 精确 CDX TLS；GLM-130B 具名仓查询实返 403 | 受阻 | 缺本日 Research 或带日技术原发，不作零 |
| SRC-BYTEDANCE-SEED | 已读当前 2023 英语四类 11/0/0/0，按声明日期裁窗为零 | 已检查 | 仅现行归档切片 |
| SRC-BAIDU-ERNIE | 官方 Blog 精确 CDX TLS；官方 develop 定点 API 403 | 受阻 | 缺同期原发或目录，不作零 |
| SRC-XIAOMI-MIMO | 官方披露的首代为 2025 年 4 月 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | 中文官方 Blog 同窗历史查询 TLS，未获实际目录 | 受阻 | 缺同期目录或具名技术发布 |
| SRC-ARXIV | CS/CL/LG/CV 定窗 CDX 重试实返空；最近实页 Mon 27 Feb；DataCite 两页 650+161，共 811 个唯一 DOI；按主线题摘核 exact v1 | 受阻 | 缺 Wed 1 Mar 原始公告和更版切片；索引空不代表无发布 |

查询、原件和实际停止点见[发现记录](../_sources/daily-20230302/DISCOVERY.md#实取来源与边界)。

## 3. 候选与判断

见[独立准入](../_sources/daily-20230302/ADMISSION_COORDINATOR.md)和[分层排除](../_sources/daily-20230302/DISCOVERY.md)。日期为已限定的北京公开日，不当作精确公开时分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Vid2Seq](https://arxiv.org/html/2302.14115v1) | 2023-03-01 | 伪事件边界用于预训练，时间 token 成为输出接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多模态视频字幕与定位的特定测量 |
| [DSSformer](https://arxiv.org/html/2302.14120v1) | 2023-03-01 | 保留注意力，以对角状态空间替换局部卷积分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：双向电话语音编码配置，非实时证据 |
| [Weighted MLM](https://arxiv.org/html/2302.14225v1) | 2023-03-01 | 频率或学习中的损失决定遮盖哪些 token；2 + 1 + 2 = 5 | 标准完成 | 仅报告：该 BERT 延训的表示影响，不立稀有词通用最优规则 |
| [Incremental Adapters](https://arxiv.org/html/2302.14314v1) | 2023-03-01 | 任务独立 adapter 与频时注意力的两条成本轴；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知任务身份和固定 AST 的分类实验 |
| [Linear Spaces in VLMs](https://arxiv.org/html/2302.14383v1) | 2023-03-01 | 比较拟合的概念因子、真实词基线与随机编码反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定语料约束下的表示诊断，不立通用因果概念 |
| [CoDraw-iCR](https://arxiv.org/html/2302.14406v1) | 2023-03-01 | 把需提出澄清与收到后识别问题拆成不同任务；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通协同绘图标签和协议 |
| [SMoA](https://arxiv.org/html/2302.14413v1) | 2023-03-01 | 以防御性的稀疏适配比较域内外偏差表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：偏差基准与系统费用，不授专家因果专门化 |
| [GEMBA](https://arxiv.org/html/2302.14520v1) | 2023-03-01 | 翻译系统排序与句段级人评一致性可分离；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评估对象与可支持声明](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估对象有四个层次) |
| [In-Context Instruction Learning](https://arxiv.org/html/2302.14691v1) | 2023-03-01 | 跨任务示例传递指令结构，不等目标任务示例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测端点、标签重叠及长度预算 |
| [AccelTran](https://arxiv.org/html/2302.14705v1) | 2023-03-01 | 动态稀疏性与硬件能读取的压缩布局共设计；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏地址与执行合同](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel) |
| [Mask3D](https://arxiv.org/html/2302.14746v1) | 2023-03-01 | 同帧 RGB-D 掩码监督替代须配准的多视图目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：RGB-D 预训练与普通下游几何对照 |
| [DepthGen](https://arxiv.org/html/2302.14816v1) | 2023-03-01 | 用观测掩码与回喂模型一步处理训练/采样失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限数据中深度误差与采样费用 |
| [EvoPrompting](https://arxiv.org/html/2302.14838v1) | 2023-03-01 | 把候选提案与验证过的架构性能分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：普通搜索候选预算，不报告代码执行方法 |

## 4. 证据与知识整合

### [Vid2Seq](https://arxiv.org/html/2302.14115v1)

§3 把转录话语时间用作预训练的伪边界，输出时事件边界与描述进入同一序列，不是有真值的人工事件标签。表 2 双输入且有生成预训练，加入去噪目标后 YouCook2 CIDEr 10.3→47.1、定位 F1 15.9→27.3；表 3 的 ActivityNet 无预训练联合描述对比只定位却是 49.2 对 52.0。输入转录、两路编码及自回归输出付费，不把代理边界、字幕和定位作为同一个指标；不取媒体。

### [DSSformer](https://arxiv.org/html/2302.14120v1)

§2.5/图 1 的 DSS 层替换局部卷积组件，保留 MHSA；表 1 另一个去 MHSA 换 DSS 的变体不能当同方案。Switchboard 300h 同定 24 epoch、不用 external LM，Hub5’00 平均 WER 原 Conformer 11.2、去 MHSA 12.0、所列最佳初始化的 DSSformer 10.5；§3.1 的 DSS 双向核，模型约 73M 对 63M。复杂度推导不认证端到端费用或因果流式，无音频下载。

### [Weighted MLM](https://arxiv.org/html/2302.14225v1)

§2.2 用频率下限抑制极稀 token 或按当前 MLM 损失刷新词的采样权，而非重标最终标签。表 1 用继续预训练 BERT-CP 的 STS 平均 Spearman 57.65，频率 59.18，动态 63.24；加 whitening 后 STS-B 61.91 反低于其 BERT 对照 62.23，且该 whitening 用目标集全划分，不当干净的无监督持出对照。训练费及词权重状态另付，近邻变化不签因果。

### [Incremental Adapters](https://arxiv.org/html/2302.14314v1)

§3 冻结 AST 主干，每任务独立轻量组件，学习和选对任务组件是不同责任。表 3 全模型逐任务/adapter 逐任务可训练 86.5M/3.5M，总参数 259.63M/96.6M，所报额外/共享存储口径不能当完整进程显存。表 1 的 ESC-50 频时分解复杂度因子 0.105，表 4 对相同任务 GSA/FTA 为 85.25/83.0%，其他两项也下降。计算计数不能代墙钟；不取音频。

### [Linear Spaces in VLMs](https://arxiv.org/html/2302.14383v1)

§6 表 1 复合文本的拟合向量 IW 与真实单词 RW 分开；MIT-States 标签组合，IW 重建相似 0.96、相应识别 0.98，RW 0.89/0.50，但随机初始化 encoder 也可得 0.99/1.00，拟合好不证明学出语义空间。表 3 的真实图分类，MIT-States pair 7.7% 对 IW 11.5%，UT Zappos pair 12.4% 对 IW 10.8%；参数拟合、数据支持及消费者分验。

### [CoDraw-iCR](https://arxiv.org/html/2302.14406v1)

§3.2 Task 1 预测指令跟随者是否会问，Task 2 从收到的发言识别是否已问。表 4 测试 iCR 约 11.28%；表 5 主模型 Task 1/2 测试 AP 0.347/0.988，输入可见信息不同，不能拿高识别分作为已学会必要时提问。场景更新时间未保留，部分时序为假设；从现有人类发问标签也不能判所有需要澄清者已问。人标与对话/场景输入预算保留。

### [SMoA](https://arxiv.org/html/2302.14413v1)

仅用 §3 防御性汇总。表 1 两阶段 RoBERTa 基线/SMoA 的压力集均值 77.93→81.44、域内 MNLI 87.44→85.15；同两阶段普通 adapter 为 80.88/86.50，ST 切片 71.05 对 SMoA 70.11。表 3 五个 sub-adapter 可训练参数量约为基线 3.7%，单 A100 实验前向 0.2356s 对 0.0863s，少训练参数不是更快、也非真实公平已证；不采用压力测试样例。

### [GEMBA](https://arxiv.org/html/2302.14520v1)

§2–4 对翻译输出评分，比较有/无 reference 与 GPT 端点；WMT22 人工 MQM 参照上表 2 Dav3-DA 系统成对 88.0%、无参考 86.1%，MetricX XXL 85.0%。表 4 的英德段级 Kendall τ 却为 0.31 对 MetricX 的 0.36；无参考 0.18。表 6 另计无效输出和重提示，例如 Dav3-DA 有参考 0、无参考 53（106,758 次）。比较单位、随机重试与参考资格变了，整体排序不能签单句准确；Ch66 已要求按声明粒度做独立证据。

### [In-Context Instruction Learning](https://arxiv.org/html/2302.14691v1)

§2 默认用八个不同训练任务示范，目标是留出的 SuperNI 任务。表 1 完整 44.24，随机替换指令 31.18，换输入 44.27；表 2 有标签重叠的分类 35.14 高于不重叠 33.86，而生成 52.32 低于 58.77。§3 初步的 OPT-IML/FLAN-T5 也可能退步；样本因长度筛除，示例的预填充开销、目标任务与端点不能混计。

### [AccelTran](https://arxiv.org/html/2302.14705v1)

§III/IV 运行时删减和硬件的 mask/压缩 buffer 是独立工作，跳算依赖相同逻辑地址。表 IV 的 BERT-Tiny Server（设计 batch32、700MHz）模型化 172,180 seq/s 与无稀疏模块 90,410，能量 0.1396/0.2701 mJ/seq；去 DynaTran 功率反降 24.04→14.03W。§V-E 的 Edge 指标在 30%→34% 稀疏时吞吐 +5%、准确率降约 3%（作者口径）。模拟及代价权衡不签实芯片；Ch49 已明确质量选择与实际寻址/搬运须分验。

### [Mask3D](https://arxiv.org/html/2302.14746v1)

§3.1 训练取同帧 RGB-D 对，不需跨视图注册仍需要深度目标；部署任务读 RGB 表示不能说训练无深度。表 1 ScanNet 的 ViT/ImageNet+ScanNet，MAE 63.3 mIoU、Mask3D(MAE) 66.7；表 10 同作者预测深度为 66.7，加 RGB 重建为 65.6。RGB-D 配对制备、预训规模和任务 fine-tune 另付，不外推标定误差或无需几何监督。

### [DepthGen](https://arxiv.org/html/2302.14816v1)

§3.3 先填洞形成可加噪的条件状态，但 loss 不把填洞深度当真值；另用模型自身一步输出构训练输入、该步不反传。表 4 KITTI AbsRel 为原 0.115、仅填洞 0.066、合用 0.064，NYU 对应 0.079/0.077/0.075；评价是一份样本和特定标注人口，不认证其不确定性已校准。需要 RGB-D 数据、附加训练前向与测试采样，不推出真实测距或物理控制。

### [EvoPrompting](https://arxiv.org/html/2302.14838v1)

只采用 v1 §4 的普通架构结果和样本预算。表 1 是挑选出的 CLRS 任务，Insertion Sort 的 OOD 准确率 89.47±2.57% 对文献基线 78.14±4.64%，参数 523,445 对 524,477；Bubble Sort 档参数反增 8.40%。图 5 的入图任务有预选，横轴是子候选数，按 100 次 bootstrap/每次 20 估算，不是全部实算开销。必须计所有提案、候选训练和验证，现结果不作完整等算力比较；不读实施或执行路线。

确版定位与未采用边界见[作者证据](../_sources/daily-20230302/EVIDENCE.md)。无 Books 写入。

## 5. 缺口与下一步

- 无内部待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏判断。
- arXiv：需 Wed 1 Mar 实际 New/Cross/Replace 或同期公告邮件；精确 CDX 空与旧榜不否定更版，只重开受影响的主题及更版。
- Meta-mapper：[NeurIPS 2022 Workshop 官方接收目录](https://meta-learn.github.io/2022/#accepted-papers)和[同作者早稿](https://openreview.net/pdf?id=7HPmTa_FdY#page=1)已证实冻结视觉/语言两端、逐 episode 更新的视觉前缀与已有结果早于本窗。Workshop 表 2 的 VQA 与 [arXiv v1 表 3](https://arxiv.org/html/2302.14794v1#S4.T3)相同，miniImageNet 的 48.2/72.3 和 58.7/65.8 也不是新增。只保留对 arXiv v1 表 2、表 4–6 与更新步数图的时间判断：[ICLR 同家族稿](https://openreview.net/forum?id=3oWo92cQyxL)须有能绑定这些具体内容的可核公开时钟、确版历史回放或原发记录，才能判这些差额是否已在本窗前公开。现不加候选、不移日期、不改书。
- 机构外部隔离：Google Pubs 同窗外壳已回读，原绑定题录 JSON 的归档与现站都 404；只接受同哈希题录、同窗可读日期级数据或具名原发。DeepMind、FAIR、Anthropic、DeepSeek、Z.ai、ERNIE 与 MiniMax 只接受对应来源同窗真实目录或具名带日正文；Hunyuan 仅用户解除暂停后开启。

## 6. 复核

复核者：主线程协调者（非本日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230302/FINAL_INDEPENDENT.md)核 13 份确版、两处 Books 已有覆盖、Workshop 与 arXiv 的定点差额，以及原榜和机构缺口；复用[逐项独立准入](../_sources/daily-20230302/ADMISSION_COORDINATOR.md)。无 Books 写后待办；V3 结构校验通过，不代语义终审。
