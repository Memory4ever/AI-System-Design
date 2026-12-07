# Daily Research — 2024-11-05

**规范：** V3

**窗口：** 2024-11-04 ～ 2024-11-04

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T18:02:05+08:00

## 1. 结论

已取得北京时间 11-04 09:00 常规批次后的完整 arXiv 历史列表，与批次前的旧页分开。当前表列 **20** 个家族，均完成对应证据审阅和独立复核，其中 **2** 个是本批重要修订。确认每层训练更新能够跨宽度迁移，不代表 SAM 的临时扰动仍对每层有效；这一条已整合到 Ch28。另两项局部结论：同题模型比较与题目簇抽样要分别建模，MoE 切片流水与缓存续期均不能只按单项峰值或创建成本取舍。

## 2. 来源覆盖

窗口、实际查询、逐源停止与排除依据见[原始记录](../_sources/daily-20241105/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [News RSS](https://openai.com/news/rss.xml)，10-31 Search 至 11-13 之间无 RSS 条目 | 已检查 | 限该技术公告流 |
| SRC-ANTHROPIC | [Research 历史实页](https://web.archive.org/web/20241106134958/https://www.anthropic.com/research)、[Platform 发布记录](https://platform.claude.com/docs/en/release-notes/overview#november-4-2024)及[原始模型公告](https://www.anthropic.com/news/3-5-models-and-computer-use) | 已检查 | 当窗 Haiku 3.5 文本 API 启用不构成已披露的新模型机制 |
| SRC-GOOGLE-AI | [Research 11 月档](https://research.google/blog/2024/11/)、[DeepMind 11-09 历史 Blog](https://web.archive.org/web/20241109121602id_/https://deepmind.google/discover/blog/)、当窗具名 arXiv | 已检查 | 限可见机构目录、具名原文；用户指定论文暂停 |
| SRC-META-AI | [AI Blog 历史切片](https://web.archive.org/web/20241104104909id_/https://ai.meta.com/blog/)、[技术研究目录](https://web.archive.org/web/20241109195127id_/https://ai.meta.com/research/)和具名 PARTNR、Newsroom | 已检查 | PARTNR 有更早的官页和完整论文链接；政策说明 UTC+8 已到 11-05 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)，09-19 Qwen2.5 与 11-12 Coder 夹窗 | 已检查 | 限可见公告流 |
| SRC-DEEPSEEK | [API 更新档](https://api-docs.deepseek.com/updates/)，09-05 与 12-10 夹窗 | 已检查 | 限可见日志 |
| SRC-MOONSHOT | [Kimi 11-04 官方日志](https://platform.kimi.com/blog/posts/changelog#2024年11月4日)和[早期公测说明](https://platform.kimi.com/blog/posts/context-caching) | 已检查 | 续期费用明细与开放范围有证；内部实现、当期实测延迟未披露 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及所属/不可分离材料，未定点核验其原件或镜像 | 受阻 | 仅在用户恢复授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、具名语音模型卡历史 | 受阻 | 未恢复当期论文目录；可核语音工件时间在 10 月，不代替目录 |
| SRC-BYTEDANCE-SEED | [当期论文目录 type1](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)、[技术博客 type2](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，定点恢复 ID126 | 受阻 | ID126 著录是 11-04；仓中项目旧稿的当时公开日期仍无法确证，隔离到 §5 |
| SRC-BAIDU-ERNIE | [千帆 11 月 API 变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)和[技术博客](https://ernie.baidu.com/blog/zh/) | 受阻 | 已见当窗精调配置更新；同期技术目录未复原 |
| SRC-XIAOMI-MIMO | [具名首代官方仓](https://github.com/XiaomiMiMo/MiMo)首批模型于 2025-04 发布 | 不适用 | 仅指注册源 MiMo |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)、[中](https://www.minimaxi.com/blog)、[Agent 技术入口](https://agent.minimax.io/docs/techblog)，具名窗外发布见来源记录 | 受阻 | 现有入口不提供当期研究目录 |
| SRC-ARXIV | [11-04 批次实页](https://web.archive.org/web/20241104031651id_/https://arxiv.org/list/cs/new)及[前缘快照](https://web.archive.org/web/20241104010524id_/https://arxiv.org/list/cs/new)；全页结构恢复，按规定 12 类与主线主题筛选 | 已检查 | 两项具名纠错和四条末轮线索核毕；不把大目录当成逐项审阅队列 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi Context Caching 全量开放与续期](https://platform.kimi.com/blog/posts/changelog#2024年11月4日) | 2024-11-04 | 延长已有缓存寿命不再重新收创建费，改变在线缓存摊销选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定厂商合同，不改变本书成本模型 |
| [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1) | 2024-11-04 | 共享 passage/题译要按簇估计不确定性；同题两模型用配对差值而非独立汇总；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 同题差值与普通调用噪声](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声) |
| [MoNTA](https://arxiv.org/html/2411.00662v1) | 2024-11-04 | 按跨/内节点链路与消息工作量在重构、重叠和切片编排间选路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部配置给出选路反例，不采用固定 chunk 阈值 |
| [CORAG](https://arxiv.org/html/2411.00744v1) | 2024-11-04 | 把片段的顺序、组合非单调效用及 token budget 联合成检索树搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文章参考答案和预算约束限制实际采用，不替代原文证据核验 |
| [Understanding the Limits of Vision Language Models Through the Lens of the Binding Problem](https://arxiv.org/html/2411.00238v1) | 2024-11-04 | 用析取/合取干扰控制和同对象分图测出属性绑定失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：控制实验支持条件性测量，不鉴定黑盒学习电路 |
| [Preserving Pre-trained Representation Space (PT-PEFT)](https://arxiv.org/html/2411.00029v1) | 2024-11-04 | 把 prefix 学习与参数更新分为两步，并同时记录表示有效秩与下游质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定多模态适配路径，多阶段和长 prefix 成本不通用 |
| [LLM-Inference-Bench](https://arxiv.org/html/2411.00136v1) | 2024-11-04 | 同模型的并行设置与异框架的 GQA 排序反转，表明硬件、模型与 runtime 不能拆开从榜值归因；2 + 2 + 2 = 6 | 标准完成 | 仅报告：比对受作者硬件和软件版本限制，不作为现行部署建议 |
| [Induction-Gram](https://arxiv.org/html/2411.00066v1) | 2024-11-04 | 低匹配度回退至仅当前上下文的模糊后缀匹配，作为与常驻小模型不同的草稿开销分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：基准不覆盖批量服务和随机采样，现有 draft 选择边界不变 |
| [Mitigating Tail Narrowing in LLM Self-Improvement via Socratic-Guided Sampling](https://arxiv.org/html/2411.00750v1) | 2024-11-04 | 成功过滤迭代会挤掉难题，训练数据采集应联合核验题目覆盖和生成预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学特定监督/验证，不是通用自改进或无监督保证 |
| [Randomized Autoregressive Visual Generation](https://arxiv.org/html/2411.00776v1) | 2024-11-04 | 训练初期变换可见前缀空间，后期退火回固定生成顺序，区分训练覆盖和推理 factorization；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 tokenization 的类别条件图像证据不外推至任意 AR |
| [Constrained Diffusion Implicit Models](https://arxiv.org/html/2411.00359v1) | 2024-11-04 | 无噪声约束对齐观测，有噪声约束对齐声明的残差分布；固定算力下保真和 FID 各选不同优化配比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观测退化和已知噪声适用边界，不替换生成范式或通用约束 |
| [µP²: Effective Sharpness Aware Minimization Requires Layerwise Perturbation Scaling](https://arxiv.org/html/2411.00075v1) | 2024-11-04 | 训练更新尺度稳定不代表 SAM 实际扰动到每层；把半径与各层梯度缩放分开才能核两种旋钮如何跨宽度迁移；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Optimizer/参数化](../../../../books/part-04-training-system/28-pretraining.md#optimizer-不是与参数化无关的旋钮)，实际写后复核通过 |
| [On the Role of Attention Masks and LayerNorm in Transformers](https://arxiv.org/html/2405.18781v2) | 2024-11-04 | v2 纠正文献中的图距离用语并显式证明全行秩蕴含开半球；重要修订，不重复评分 | 深入完成 | 仅报告：纠正精确理论适用口径，不外推为完整 Transformer 的表现 |
| [Evaluating LLMs on Entity Disambiguation in Tables](https://arxiv.org/html/2408.06423v3) | 2024-11-04 | v3 更正图 6 计价切片并披露 batch=1 的单位差异；重要修订，不重复评分 | 深入完成 | 仅报告：替换原文版本的比较口径，不采旧成本图或历史 API 成本排序 |
| [Evolving Alignment via Asymmetric Self-Play](https://arxiv.org/html/2411.00062v1) | 2024-11-04 | 用 RM 估计 prompt 的可学习机会来提出下一轮变体，不固定训练提示的分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件化的自举课程，未证明可替人类验证或通用自进步 |
| [ACC-Debate](https://arxiv.org/html/2411.00053v1) | 2024-11-04 | 训练时用部分轨迹结果分配 actor/critic 的信用，改变对话角色而非仅加辩论轮次；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有明确答案的训练设置，不推广到开放或在线协议 |
| [Unified Generative and Discriminative Training for Multi-modal Large Language Models](https://arxiv.org/html/2411.00304v1) | 2024-11-04 | 交错图文序列的动态对齐关系直接监督生成模型隐藏表征，保留可单独检验的检索目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 VILA/LoRA 目标和数据配置，无法确证通用互补 |
| [ResiDual](https://arxiv.org/html/2411.00246v1) | 2024-11-04 | 同冻结视觉主干下，比较输出线性对齐与残差分支的谱重加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留读出层不应默认拥有全部有用成分的局部对照 |
| [Multilayer Dataflow based Butterfly Sparsity Orchestration](https://arxiv.org/html/2411.00734v1) | 2024-11-04 | 将结构稀疏的 stride/shuffle 成本转成跨级数据流排布与多 bank 局部存储约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定算子/器件实现，不给生产 LLM 性能 |
| [Specialized Sparse Autoencoders](https://arxiv.org/html/2411.00743v1) | 2024-11-04 | 在常宽 SAE 的 Bias in Bios 干预中分开检验稀有 token 覆盖代理和下游探针；2 + 1 + 2 = 5 | 标准完成 | 仅报告：v1 的具体新增对照，不把代理当概念真值 |

## 4. 证据与知识整合

### [Kimi Context Caching 全量开放与续期](https://platform.kimi.com/blog/posts/changelog#2024年11月4日)

11-04 官方日期的两处变化是取消用户分级门槛，以及续期不再再次收取创建费。对照[早期公测说明](https://platform.kimi.com/blog/posts/context-caching)中按创建、持有时间和调用分列的费用，以及既有的 `reset_ttl` 与非 active 回退语义，前者是可用范围，后者是活跃对象继续持有的边际收费；都不表示新建免费、存储/调用免费或过期仍能无条件续接。没有当窗 workload、硬件、精度、并发、模型内实现与 SLO 数据，不采用推广文案的降本比例。这里的历史价规不是 Books 的默认收费假设，故仅报告。

### [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1)

精确 v1 §2.2、§4.2、§5 与表 4 将题目人口的抽样误差和同题解码变异拆开：同模型跨同一 passage/题目翻译簇的题不能算独立，从独立的簇估计聚类标准误；固定同题比较两模型时则直接估计题级分差，只有跨模型题难度相关等条件成立时配对才有方差收益。表 4 的 DROP 是聚类标准误 1.34 对朴素 0.44，MGSM 是 1.62% 对 0.86%；例表中虚构模型不是实测。结论不涉及实用最小效应之外的通用置信、评分者正确性或发布门。Ch66 已有同题差值与成簇时重估的边界，本例补实证，不强改现有书稿。

### [MoNTA](https://arxiv.org/html/2411.00662v1)

精确 v1 的 Network-traffic-aware、Experiment Settings、AllToAll performance 与 End-to-End time 比较 `O1/O2/O3`，用跨节点 IB 与节点内 NVLink 带宽、当前 microbatch/序列产生的流量估候选编排，序列切片既可覆盖通信，也会重复支付 kernel 启动并争链路。两节点共 16 张 A800 80GB，8 卡/节点、NVLink 400 GB/s、IB 200 Gb/s，DeepSpeed 0.14.2、NCCL 2.19.3 等参数见原文。2×70B、8K、TP8/EP2 下 `O1/O2` 相对同文 baseline 的归一端到端训练延迟约降 13%，AllToAll 占比约 22%→10%，`O3` 反而比前两者差。单算子试验在长序列改选切片方案；不得拿算子倍率当训练吞吐、缺失的跨拓扑配置或生产稳定性。模型并行训练，不涉及推理并发/SLO；未复现。

### [CORAG](https://arxiv.org/html/2411.00744v1)

精确 v1 §2.1、§4.2、§6.1、表 3。检索预算不是越多越好：对固定候选池的片段序列估 utility，MCTS 可返回中间节点而不必耗尽输入 token 预算；配置代理另调搜索参数。表 3 的 1024-token budget 配置下，NaiveRAG 的 ROUGE-L/实际 Cost 为 .312/1024，CORAG 的是 .380/769，去配置代理为 .364/831。Cost 是送入 generator 的片段 token 数，不含搜索节点、代理训练及重复调用；以相同设置的模型生成参考答案再测 ROUGE，不能当独立事实支持，参考答案评分搜索也不自动有线上等价。只采用组合非单调的评估视角，不以本文宣布搜索必优或全链净省。

### [Understanding the Limits of Vision Language Models Through the Lens of the Binding Problem](https://arxiv.org/html/2411.00238v1)

精确 v1 §2.1～2.2、图 1；合取/析取条件分别在 2D/3D 切片做目标有/无，已测闭源 VLM 合取条件的准确率随干扰对象数下降，非合取条件近饱和。§5.2 中把相同对象对拆为不同图，对非天花板的模型改善；附录还测了性能较弱的 LLaVA-1.5。这里只判断属性联合检测与图分片两项有限测量；少数任务和闭源模型的训练数据/内部状态不可见，不证明“无法做视觉类比”、普遍串行计算不足或拆图对任意问题有效。

### [Preserving Pre-trained Representation Space (PT-PEFT)](https://arxiv.org/html/2411.00029v1)

精确 v1 §3、§4.2/表 4、§5.1 与 §7。先学 prefix，再加 Adapter/LoRA 或全参数训练；每个路径应分别看表示谱的有效秩代理和下游质量。以 VINVL-base 的 VQAv2 test-std 为例，参数全微调 74.1、prefix 73.8、prefix→全微调 76.2；这是一个局部基线，不能把两阶段效果改写成单一 LoRA 因果。模型、任务和超参手动选择限制迁移；prefix 在推理时增加序列长度，多阶段训练与额外调参均有成本，不以表示代理或单项准确率改书。

### [LLM-Inference-Bench](https://arxiv.org/html/2411.00136v1)

精确 v1 §IV-C 图 5a：同一 LLaMA-3-8B、四张 A100 的作者设置中，TP 相对 TP2×PP2 与纯 PP 有约 1.30× 和 1.94× 的性能差；它检验组内并行选路，不是多节点普遍规律。§V 的框架切片为 16-bit、卡数与 TP 相等：大 batch 的 GQA 模型在 TensorRT-LLM/vLLM 具有优势倾向，llama.cpp 的模型排序却可反转。后者比较跨 LLaMA-2、LLaMA-3 和 Mistral，混有词表、FFN、实现与软件版本，不能归成 GQA 单因果。生产 arrival、混合工作量、quality parity 与 SLO 未确立，保留配置绑定，不采用平台排行榜。

### [Induction-Gram](https://arxiv.org/html/2411.00066v1)

v1 §3.3、§4.1/4.3 表 2、附表 A1。预测由精确 corpus 后缀与当前输入匹配共同供候选；当有效匹配长度不足时用较小的蒸馏模糊匹配器。投机表实际使用只看上下文的 Induction-only (fuzzy)，不是完整大语料索引 Induction-Gram。双 H100、64 CPU 核、LLaMA2-70B、1024-token prefix、最多生成 1024、贪婪、3 次试验中，BabyLM 切片每 token 71.2 ms→31.4 ms；同设置改用完整 Induction-Gram 为 42.0 ms，额外查库可抵消部分猜中收益。A40 Pile-val 的 13B 切片小模型草稿反而更快（26.3 vs 27.8 ms/token）。精度/生产并发、SLO、长短混合流量未给出，不拿预测 token 的可读出处保证 target 所有输出可解释。

### [Mitigating Tail Narrowing in LLM Self-Improvement via Socratic-Guided Sampling](https://arxiv.org/html/2411.00750v1)

v1 §3.2、§4、§5、§6.1 与表 1。原迭代只有采到可接受轨迹的题才能进入下一轮，易题和难题不成比例；补难题可提供已知答案、示例推理或交互纠正，并不能把这些监督称为免费或无标签。作者在 8×A100-80GB、4 次迭代的数学任务设置中，Llama2-7B 的普通 `k=8` 采样为 0.24M 样本预算、52.6% 题覆盖，`k=128` 为 1.67M/80.7%；指导式 `k=8` 的不同分支约 0.34–0.38M，覆盖 82.0%～99.9%，最高覆盖不对应最高 held-out 均值。覆盖是 Generate 阶段成功解到的唯一题；采样数不等 FLOPs 或总 GPU 时。答案提前暴露、短路推理、额外指导生成和选样开销需要分别核对，不外推训练通则与生产运行时收益。

### [Randomized Autoregressive Visual Generation](https://arxiv.org/html/2411.00776v1)

v1 §3.2、§4.1/4.2 表 2～3。用每步 target-aware 位置标记把解码目标与真实图像位置绑定；训练中随机置换只改变因果可见集合，生成仍是 raster 的 single stream，不是推理时双向注意力或并行更新。在 ImageNet-1K 256×256、MaskGIT-VQGAN 的 256 离散 token、RAR-L 400 epochs 固定消融里，纯 raster FID 3.08，纯随机 3.01，前 200 epoch 随机、至 300 退火、最后 100 固定的设置为 2.18。选后日程、类条件与 tokenizer 绑定，早期预测仍没有未来完整上下文；较低 FID 不指认同一质量/成本下胜任所有生成协议。

### [Constrained Diffusion Implicit Models](https://arxiv.org/html/2411.00359v1)

v1 §4.1/4.2、§5.1/5.2 与 §6。用预训练 DDIM 的去噪估计配合线性观测，清洁可行问题逐步投影；有噪声把强制像素观测改为匹配已知噪声的残差经验分布，避免直接拟合噪声。FFHQ-1k/ImageNet-1k 256×256，单 A100、同基线预训练模型，主要比较在加性 Gaussian sigma=0.05 的线性逆问题。固定总 network passes 时，更多去噪步有利于该切片 FID，样本保真的 PSNR/LPIPS 则要分配一定约束求解预算；较早高噪声估计可能不可行，不保证真实图像唯一恢复。非线性/latent diffusion 不在该方法适用范围；precision、并发和生产 SLO 未披露。

### [µP²: Effective Sharpness Aware Minimization Requires Layerwise Perturbation Scaling](https://arxiv.org/html/2411.00075v1)

精确 v1 §3、§4.2/Theorem 11、§5 图 1、4～6 与 §6。若 fixed nominal perturbation 的动态在宽度增加时不稳，只调全局 SAM 半径可以恢复稳定，却可能让隐藏层的有效扰动消失，表现接近只扰最后一层。最大扰动参数化根据层缩放目标保持实际激活扰动；再与 µP 的 feature-learning 更新配合，同时研究一般更新的学习率 `η` 和邻域求值半径 `ρ`。理论是指定参数化和 Tensor Programs 的极限分析，不直接保证有限训练的测试最优；小型 MLP 做联合 sweep，视觉 ResNet/ViT 另验证半径迁移。部分 ResNet 在全程收敛也可显示标准参数化的迁移表现；固定 batch/训练时间的极限理论不鉴定经验泛化、深度缩放与实际 LLM。联合搜索、邻域求值、分层尺度校准和独立目标质量均计费。实际写入 [Ch28](../../../../books/part-04-training-system/28-pretraining.md#optimizer-不是与参数化无关的旋钮) 的 COMPLETEP 参数尺度和矩阵 preconditioner 之间，仅拆开“训练步可迁移”与“层内扰动实际可迁移”。

### [On the Role of Attention Masks and LayerNorm in Transformers](https://arxiv.org/html/2405.18781v2)

只与[原 v1](https://arxiv.org/html/2405.18781v1)比较本次纠错链：Definition 5、Theorem 1/2 把同一个最小中心最大距离改称 radius；新 Appendix C / Lemma 6 证明全行秩推出初始点在开半球，因而 v2 Theorem 2 不需要把后者列作一个独立假设。强连通与正交 value 等其他条件仍在；§4.3 新增正交共轭变换的等价备注，因果 mask 下存在非 rank-one 平衡的反例主体未改。无残差、MLP 或任意训练数据的结构外推；不由此提出一般 Transformer 必塌缩或规范化绝不塌缩。

### [Evaluating LLMs on Entity Disambiguation in Tables](https://arxiv.org/html/2408.06423v3)

只与[原 v2](https://arxiv.org/html/2408.06423v2)比较本次修正的 §4.4、§5.3/图 6。v2 图注用跑完 15,205 mentions 的总时间，v3 图注改为测试平均时间口径且作者更正 GPT 系列点位；不能按同一成本分母混读。新说明明确：TableLlama 及 GPT-4o/GPT-4o-mini 逐 mention 处理；TURL 的 batch=1 是逐表；Alligator 的默认配置有 8 个并行进程、每进程上限 50 rows。测试集一致不等工作单位、执行并发和硬件动态一致，平均图不作为当前 token 收费、完整在线吞吐或模型优越性证据。保留这个方法限制，不复用旧价效关系。

### [Evolving Alignment via Asymmetric Self-Play](https://arxiv.org/html/2411.00062v1)

v1 §3.2～3.3、§4.1/4.2 表 1/4、附录 A。Creator 不是直接可微训练的对手：从当前 solver 生成的回应及 reward 差估 prompt 的 informativeness，按权抽取并用 EvolInstruct 产变体，再让 solver 做常规 preference optimization。Gemma-2-9B-it 的 DPO 追加迭代（通常每轮 10K prompts）：Arena-Hard 初始 DPO 51.6%，只选原 prompt 不演化 55.3%/56.1%，演化抽样 60.1%，同第二轮新增人写 prompt 59.8%；长度控制 AlpacaEval 的 55.35% 不超过人写新题的 55.74%。评测是 gpt-4-1106(-preview) 判、相对 gpt-4-0314(-preview) 的报告口径，不是训练 reward 权重本身，也不是独立人工真值。额外迭代、强模型扩题、奖励打分和评测要计全费；不把作者设置的改善因果归给任意 prompt 进化。OpenReview 家族号与用户暂停项不同；只确认了当窗可复查的 arXiv 公告，未用会议提交标签重定首公开。

### [ACC-Debate](https://arxiv.org/html/2411.00053v1)

v1 §4.1～4.3 与 §5/表 1～2、§6。交替先训 critic 再训 actor，用从中间响应继续 rollout 后答对的信号构造 preference 对；实际用一步启发式，并以已知题解引导正、负的 off-policy 样本，并不是在部署时用在线 critic 更新模型。Llama-3 的同五轮下，BoolQ 的两角色都训练 .887、仅 actor .867、仅 critic .834，但 MMLU 单轮训练两角色 .644，不高于只训 actor .651；BBH 两轮训练 .574 低于一轮训练 .593。对照只固定辩论轮次，不固定训练/采样成本与实际输出 tokens，标签明确的 QA 是约束；角色策略、额外训练与推理开销不可写成普遍收益或行动可靠性。

### [Unified Generative and Discriminative Training for Multi-modal Large Language Models](https://arxiv.org/html/2411.00304v1)

v1 §3.2～3.3、§4.1/4.6 表 4(b)、附录 B。VILA+LoRA 下用动态序列全局对齐求输入 slice 之间的相似矩阵，再让生成模型的隐藏表示学习同样的跨样本关系，另保留生成目标；不把检索标签直接伪装为生成正确性。将 GAK 换为 slice 平均相似，VIST 46.7→33.5、Winoground 36.3→29.3，个别任务变化小；去除部分训练数据也变更预算，部分分数反向。单骨干/训练数据配置、隐藏表示结构和平均池化共同影响结果，不能保证生成与判别普遍互益或与现行多模态检索数据同质；未核部署吞吐。

### [ResiDual](https://arxiv.org/html/2411.00246v1)

v1 §4.2/Fig. 5/Table 2：以冻结模型内多个 residual units 的主成分为读口，与只修改最终编码的线性映射、同结构应用在输出编码对照。PCA 基和均值来自 ImageNet，Lin/RD 在目标数据调，作者的「零样本分类」读法不等整套方法未用目标数据。多数受测 CLIP 类条件下输出线性已接近视觉侧全参微调（文本编码冻结）；SVHN 支持最终读出未保足所需特征的解释，而非独立证明特征不在输出。仍需训练变换和估计主成分，不推成任意序列模型能用谱加权代替微调。

### [Multilayer Dataflow based Butterfly Sparsity Orchestration](https://arxiv.org/html/2411.00734v1)

v1 §§IV–VI / Fig. 12、15：稀疏运算量下降不能消除跨级交错读取。作者把蝶形阶段依赖在 PE 阵列排成多级流水，在多 bank scratchpad 整形访问、避免额外 transpose。所提 dataflow 结果来自按 RTL 校准的周期级模拟，12nm/1GHz 综合用于面积与功耗，而 Jetson Xavier NX 是运行 ViT/BERT 对应算子的实机；不能把这个比较写成制成芯片，dense tensor core 与 sparse CUDA core 也不是同硬件下只改稀疏的消融。固定布局、额外本地存储和算子受限，不能外推任意 mask、稀疏率或 LLM 端到端加速。

### [Specialized Sparse Autoencoders](https://arxiv.org/html/2411.00743v1)

v1 §2.2、§3.1–3.2、附录 E：按种子关联文本选择激活训练分析侧 SAE，比较普通重构与高误差样本加权。这组机制作为上下文；[同族工作坊稿](https://openreview.net/pdf?id=pSmYVIwrt6)已有检索/TERM，但其已见正文未含 Bias in Bios。当前新增证据是在匹配 L0 下报告 logit-lens top-10 稀有 token 覆盖代理，并另测 Bias in Bios 探针的分组变化；重训探针后最差组的差异收窄。部分稀疏度区间下重构也反退。需要种子覆盖与额外训练，平均 PPL、token 覆盖及探针行为不能互代，不推出真正概念召回或普遍公平性保证。

## 5. 缺口与下一步

- 以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只按具体外部原件或用户权限重开。
- 已隔离：Seed ID126 机构条目为当天著录，不代作者项目长正文公开。现存 11-03/04 仓对象含核心论据但部署记录失败或已替换、最早恢复的实页在窗外。仅在获得能关联公开成功时钟及同版项目正文的事件、捕获或作者声明时重开，不据此入候选或 Books。已核 arXiv 首公告属北京时间 **11-05**，供实际归属日报定点处理。
- 已隔离的外部缺口：智谱 Research、文心技术博客、MiniMax 的当期目录；只在取得可验证的日期夹窗目录或带发布日的具名官方技术原件时重开，不以现站或同机构产品消息替代。
- 混元整源及所属、不可拆分材料与指定 Google/OpenReview `FDruZlKWUb` 暂停。AI for Science 按 ROADMAP 暂缓。

## 6. 复核

复核者：主任务独立回读 `nov03_author` 原候选与边界；`day20241105_audit` 复核主任务后增的 3 项标准证据与 CLIP-RT 日期。Ch28 由非写入者 `nov03_author` 核正文与前后衔接。

结论：通过

核原榜到末页、20 个家族的实际对照与处置、两个修订的变更范围；抽查 #119/#257/#354/#358、通用综述 `2411.00005`、领域能力 `2411.00045`、单纯 API 可用性、PARTNR 旧官档及 `2410.23126` 修订备注。不扫其余非相关项和全版次。复核修正 ResiDual 的零样本术语、Butterfly 仿真与 GPU 实机的证据角色、SAE 稀有 token 代理与新的探针对照，确认 CLIP-RT 的具体早稿工件。Ch28 实写保固定训练时标以及 MLP 联合扫描、视觉仅半径迁移。V3、Markdown 及差异检查通过。
