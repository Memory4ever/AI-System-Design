# 08-23 后批作者必要证据

唯一窗口 2025-08-22 BJT。入口以 [独立尾批回执](INDEPENDENT_TAIL_ENTRY_20261123.md) 为准；不重跑首批、旧日报或整版本。只使用已授权且独立 POST 的三处书稿，不新建 Books。以下为作者实际取证，非独立 Evidence 或 DAY。

### New #128 SemToken v1｜标准完成

[§§3.2–3.5](https://arxiv.org/html/2508.15190v1#S3.SS2) 区分冻结语义编码器、相邻 span 合并与预算；生成时还有一条按当前 query 判断既有 span 的路径。§3.5 声称 offset 支持以原词表解码，未说明压后嵌入如何进入不同 LM、逻辑位置与 KV 消费/重建、续生成对原词表和训练适配的完整关系。因此只采输入表示可压缩而输出词表身份不必随之变化；offset 不是上下文等价或无训练兼容凭据。

[§4.1／表 1–2](https://arxiv.org/html/2508.15190v1#S4.SS1) 列 LLaMA-2-7B、GPT-J、GPT-NeoX 与 FlashAttention2、可选 H2O；主表按压缩法汇总，没有逐行绑定模型、量测长度/batch 与完整 encoder/恢复开销。表 2 内完整方法 PPL 17.0、去 AR-budget 为 18.1；原表 latency 格 30.4 对 36.2 ms，但只保该表方向，不从 §4.1 `ms/token` 一句补端到端闭合，也不采用摘要倍率或跨词元分母的 PPL 等效。Ch11 仅报告：没有可落为兼容合同的消费者证据。

### New #383 Dissecting Tool-Integrated Reasoning v1｜标准完成

[§§4.1、4.3](https://arxiv.org/html/2508.15754v1#S4.SS3) 对最终答对和生成 token 预算分账；按预算的性能曲线再积分为 AUC-PCC，不是达到准确率的真实费用。PAC 文字称找满足目标的最低平均 cost，但式子在 `1−平均归一 cost` 外求最小，方向相反；不采用其最佳子集解释或把 m-PAC 搬作成本规则。[§5.3/表 3](https://arxiv.org/html/2508.15754v1#S5.T3) 同底座 Qwen3-32B 比较 38.31→39.62；Qwen3-8B 32.92 和 33.30 两端与印刷 `+0.08` 不合，不采该增量。受测低预算处另有反退，不能用积分提升声称每一预算更好。工具执行、等待及真实服务费用没有随 token 代理计量；也不将另有后训练的模型和开关对照归为同一因果。只取良性汇总，Ch44 仅报告，不改预算控制合同。

### Cross #425 Bayesian inference for nonlinear dynamical systems v1｜标准完成

[§3.1、§4.1–4.2](https://arxiv.org/html/2508.15345v1#S4)：把已知转移/观测与以基函数展开、条件高斯噪声描述的未知部件通过独立接口量相接。给定状态及接口轨迹，已知转移对参数后验不添依赖，共轭先验使参数可用充分统计量递推，在线滤波据此边缘化该参数；状态和接口轨迹本身仍按粒子近似，不是完整 posterior 可闭式解。未知部件不能这样拆分或噪声/共轭不合时，不继承该闭式资格；数据覆盖不足则没有实用的辨识保证。

[§6.2、§6.4](https://arxiv.org/html/2508.15345v1#S6.SS2) 单质量模拟可以比较已知目标函数的 RMSE；实际观测基准的目标函数未知，比较测得状态，不互代。稀疏覆盖区函数近似更差、不确定性增大；不由数据拟合认定因果或任意先验可辨识。不读具体控制。Ch25 仅报告局部理论与观察，不新增可部署动力学原则。

### Cross #429 GOAT v1｜标准完成

[§3.1–3.2](https://arxiv.org/html/2508.15442v1#S3.SS2) 作用是以后训练目标改变语音 token 轨迹的分布，区别于只在推理时改采样。[v1 §4.3–4.4/表 1](https://arxiv.org/html/2508.15442v1#S4.T1) 同 RMS、baseline→中文 CV2-GOAT 1500 步，`test-zh` CER 4.61→0.94，`test-hard` 13.72→6.61；难集 UTMOS 2.849→3.254，是分开的自然度代理。同表 RAS 触发较小差距（难集 CER 8.16→6.28），原模型仅降温的 RMS 为 9.82，并不解释全部收益。保 ASR 转录误差依赖与中文测试集，不作身份保真/仿冒推断，不读相关技术和样例；同采样比较不代表真实端到端成本已实测。Ch24 仅报告训练和采样的实证分账。

### Replacement #557 MuSeD v1 → v2｜重要评价修订，深入完成，不重复评分

原榜 #557 是 08-22 的 Replacement；[arXiv v2 的 08-21 11:32:08 UTC](https://arxiv.org/abs/2504.11169v2)是提交版本戳，不替当日公告。实际对读 [v1 表 3](https://arxiv.org/html/2504.11169v1#S4.T3)、[v2 表 3](https://arxiv.org/html/2504.11169v2#S4.T3) 和新增 [v2 表 4](https://arxiv.org/html/2504.11169v2#S4.T4)，不用后版重报模型。v1/v2 表 3 都标文本与多模态两种人评标签；多模态 GPT-4o 两列由 82.00/83.50 变 83.50/82.00，Claude 同样互换 82.00 与 82.50，Gemini 视频行也互换。只记录印刷列数变化与 v2 表内口径，不猜勘误原因，更不解释为性能升降。

新增表 4 用同一西语台架、同模型在两种定义条件下比较；多模态标签列 GPT-4o 82.00→85.00，Claude 82.00→86.75，文本评判和不同输入组不能混用。明确判定定义确实能改变评价结果；不能由此解决低人评一致性的样本或推跨语言自动审核。仅看聚合条件与表格，不读/复写提示或例子。仅报告，不增书或新计家族。

### ERNIE #1165｜重要恢复纠错，深入完成

[公开合并事件](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1165) `merged_at=2025-08-22T11:28:32Z`＝19:28:32 BJT，`develop`，SHA `d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e`。[第一父到实际合并](https://github.com/PaddlePaddle/ERNIE/compare/1120087cbf99e15254e7e279f2248796a56b75a8...d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e) 与 [PR 四文件](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1165/files?per_page=35) 固定这次变更；不是开 PR 的日期，也不合并于 #1164。2+1+2=5 只评恢复纠错，不重评已有模型家族。

- [固定 trainer](https://github.com/PaddlePaddle/ERNIE/blob/d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e/examples/post-training/vl_sft/trainer.py#L426) 以 checkpoint 的 global step 和当前 epoch 的更新数得该 epoch 已消费更新数，再乘 gradient accumulation 映射批次；默认跳过或显式 `ignore_data_skip` 是两条已有合同。这次修的是进度函数导入、以及[仍在跳批时不再重启 read-data timer](https://github.com/PaddlePaddle/ERNIE/blob/d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e/examples/post-training/vl_sft/trainer.py#L554)，不是新算法；最后已消费批次后的 RNG load 与跳批计数仍在。
- [固定 loader](https://github.com/PaddlePaddle/ERNIE/blob/d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e/ernie/dataset/dist_data_loader.py#L469) 的 `DistDataLoader` 在 `dataset is None` 时保 DummyDataset，不再给这条路注入 `DistributedBatchSampler`；同文件 `MMDataloader` 的另一占位分支未改。无法由两个邻近修复推所有 rank 同一运行分支、状态逐值一致或容错验证。模板异常拼写及 tokenizer I/O 测试容忍变更分账。Ch35 仅报告明确 bug 边界，恢复合同已有，不开书；不运行。

### New #105 Sorald v1｜标准完成，仅防御性质量验证

[§III-B/E](https://arxiv.org/html/2508.15135v1#S3.SS5) 最终对象是 2,393 个可编译、含受测规则问题的 Java 片段；受测静态违反 3,529，不是文件数；生成测试 8,274，先保留原代码上能通过的 8,212 再在修后执行。[§IV-A/C](https://arxiv.org/html/2508.15135v1#S4.SS3) 规则消除 3,423/3,529（97.0%）；原通过测试修后 1,962/8,212 未通过，分类图排除 1 个模拟误差后为 1,961。大量为访问、编译/类装载兼容性，断言失败 78，不把 24% 全当语义算法错误或线上发生率。工具是静态规则修复，不是 LLM；只采防御性验收反证及分母，不读用例或复现。Ch73 仅报告，不添新修复机制。

### New #161 CARE v1｜标准完成，仅防御性检索评价

[§5.2／表 3](https://arxiv.org/html/2508.15253v1#S5.SS2) 将原来答对的保持（Resilience）与原来答错的改进（Boost）分开；评价两个人口分别 6,058 和 2,734，不当作相同样本的总分或依检索内容作恶意判定。NQ 验证消融中完整分支 Res. 0.766 / Boost 0.291；去预训练基线 Res. 0.804 / Boost 0.140。即便总对照有改善，求得更多纠错仍可牺牲已有正确答案。[§5.5/表 4](https://arxiv.org/html/2508.15253v1#S5.T4) 单 A100、最多 30 输出 token、禁用 FlashAttention 的普通 RAG 1.07 s、CARE 1.19 s，不能略去预处理费用或外推广域可靠性。只取聚合测量，不读构造或示例；Ch76 仅报告，不给评价代理自主裁定真值的权限。

### New #347 SurGE v1｜标准完成

[§3.1–3.3](https://arxiv.org/html/2508.15658v1#S3.SS3) 的 205 篇 2020–2024 综述通过人工可用性筛，Cohen κ=0.792 是该标注一致性，不是生成评分器和专家一致。引用集合用于覆盖 gold，并用可取的 gold 引用加综述标题/关键词种入 1,086,992 条 arXiv 元数据池；约 30% gold 引用未取到。原文未展示严格按综述时间截断、从搜索池排除目标综述、或排除测试引用的独立校验；这既不证明已泄漏，也不支持无泄漏的开放检索成绩。

[§4／表 2](https://arxiv.org/html/2508.15658v1#S6.T2) 的文档/章节/句级引用分数主要从元数据 NLI 得出，结构另有 judge/标题召回。AutoSurvey 对 StepSurvey，引用覆盖 0.0351→0.0630，而句级相关性 0.4870→0.4636、结构 SQS 1.3902→1.1951，故覆盖不能代逐论点支持或组织质量。两种生成流程不是单变量受控替换，不用自动评分替专业阅读。Ch76 仅报告有界台架及证据分账，不新增 Books。

### Cross #447 Weather v1｜范围关闭

沿[独立尾批回执](INDEPENDENT_TAIL_ENTRY_20261123.md)保留天气专域反侧身份，不计入候选。不读论文全文、后版或后续期刊；当前证据没有本项目的通用 dynamics、通用状态消费或新分层评价机制，不扩到暂缓的 AI for Science 支路。
