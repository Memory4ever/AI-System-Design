# Daily Research — 2024-07-10

**规范：** V3
**窗口：** 2024-07-09 ～ 2024-07-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:40:00+08:00

## 1. 结论

这批证据最值得保留的是三个**不能由局部成功代签的决定**：固定大小的递归状态可以在受控任务记住很远的关键记录，却不等完整历史；把计算放到手机 NPU 并不自动提速，须把固定图共享、增长的 attention 状态和 host 分工一起设计；单步能做、文本可生成或较低的毒性代理分数，均不足以证明组合任务操作正确或压缩版本更安全。

本窗入选 23 个去重家族，其中 16 个首次公开事件及 7 个重要修订；原始 CS 公告的三段计数不等于当窗候选数。已独立复核各候选的受限证据，未复现实验。Ch43 增补固定形状执行图共享的边界，已验实际写入。来源档案不完整的切片见 §5。

## 2. 来源覆盖

原始日期、档案断口和代表性排除见 [DISCOVERY](../_sources/daily-20240710/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 与[官方订阅](https://openai.com/news/rss.xml)，06-27 CriticGPT 至 07-10 相邻区间；没有本窗研究发布。 | 已检查 | 无（限可见订阅切片） |
| SRC-ANTHROPIC | Research、官方日期定点；[07-09 Console Evaluate](https://claude.com/resources/articles/evaluate-prompts)与发布日志吻合，确认用例生成和比较界面，不当作新的测量机制。 | 受阻 | 07-09 完整 Research 日期切片不可恢复 |
| SRC-GOOGLE-AI | [7 月 Research Blog](https://research.google/blog/2024/07/)至尾项 07-09 ASR 语义评估（复述 ICASSP 论文）；DeepMind/Research 出版物作日期和主题定点。Video-STaR 由 arXiv 入一次。 | 受阻 | 07-09 两侧研究出版物日期切片不足 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)与 Blog p9 相邻 06-20～07-23，主题定点；6 月开放材料不移日。 | 受阻 | 07-09 Research 完整日期切片不足 |
| SRC-QWEN | [官方订阅](https://qwenlm.github.io/blog/index.xml)覆盖 Qwen2 06-07 至 Qwen2-Math 08-08，窗内无本机构技术发布。 | 已检查 | 无（限公开订阅及具名原件） |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/) 06-28 → 07-24，官网和 DeepSeek-V2 项目定点；未定位 07-09 新技术版本。 | 已检查 | 无（限公开日志和项目） |
| SRC-MOONSHOT | [Kimi 官方日志](https://platform.kimi.com/blog/posts/changelog) 07-01 → 07-10，与作者组织相关项目定点；无窗内新技术版本。 | 已检查 | 无（限公开日志和项目） |
| SRC-TENCENT-HUNYUAN | 用户暂停整源和不可分材料，未走镜像、代码或其他替代入口。 | 受阻 | 未获恢复授权；不计零 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、发布说明与 CodeGeeX4/GLM 定点；公告回指 07-05 发布，非本窗。 | 受阻 | 07-09 Research 日期档不可恢复 |
| SRC-BYTEDANCE-SEED | Paper/Blog `publish_year=2024`，US/CN 从页标 0 至 20/40 终页；现有返回中无已核 07-09 首发，另核火山年度发布日志。 | 受阻 | 档案实际返回不足声明总数 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与千帆日志及 ERNIE repo 按 07-08～07-10 定点；07-08 回顾所述 WAIC 实际为 07-05。已检查当日产品日志边界。 | 受阻 | 未恢复能覆盖 07-09 的历史研究档 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo)首代发布于 2025 年，目标时段未有该源。 | 不适用 | 无 |
| SRC-MINIMAX | 双语技术入口、中文新闻末页与日期定点；WAIC 预告非技术发行档，未定位本窗具名发布。 | 受阻 | 无可完整复核 07-09 的技术目录切片 |
| SRC-ARXIV | [07-09 官方 CS 公告的原始回放](https://web.archive.org/web/20240709040904id_/https://arxiv.org/list/cs/new)，三段 709/92/442 全部可见；围绕合同 12 分类主题查询、补看相邻题名、读疑似相关完整题摘，对明确修订核原版本。 | 已检查 | 不宣称覆盖未纳入分类或全网首公开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Associative Recurrent Memory Transformer](https://arxiv.org/html/2407.04841v1#S2) | 2024-07-09 | 局部注意力之外显式维护可覆写的关联状态，改变固定状态的有效召回；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-LONG-CONTEXT`（[Ch22](../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)） |
| [MJ-Bench](https://arxiv.org/html/2407.04842v1#S3) | 2024-07-09 | 图像评价器对齐／质量与安全／偏差不能互代，并分开 judge 筛选和微调后人评；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定图像和评审协议 |
| [Beyond Perplexity](https://arxiv.org/html/2407.04965v1#S4) | 2024-07-09 | 裁剪后不可读样本可被误判无毒，群体和测量路径出现分歧；3 + 2 + 2 = 7 | 深入完成 | 仅报告：保留诊断例，不据此重写跨模型验收 |
| [WorkArena++](https://arxiv.org/html/2407.05291v1#S4) | 2024-07-09 | 以可自动核验的组合式企业任务测单步代理指标的失效；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`（[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化)） |
| [On the Power of Convolution Augmented Transformer](https://arxiv.org/html/2407.05591v1#S3.SS1) | 2024-07-09 | 局部卷积构造可匹配的 n-gram，再由 Attention 选择历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成保证和小模型条件探索 |
| [KITA](https://arxiv.org/html/2407.05674v1#S3.SS2) | 2024-07-09 | 以 typed worksheet 绑定程序状态与用户对话，分离语义解释和可提交动作；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-WORKFLOW`（[Ch81](../../../../books/part-07-agent/81-workflow.md#deterministic-spineagentic-nodes)） |
| [BEVWorld](https://arxiv.org/html/2407.05679v1#S3) | 2024-07-09 | 联合传感 latent 预测可由动作条件控制，再以几何反投影分别验观测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定几何表达/数据，未改长期合同 |
| [TransAct](https://arxiv.org/html/2407.05690v1#S3) | 2024-07-09 | 剪模块内中间宽度而保 residual stream，并直接影响 KV 和 FFN；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部训练和部署条件 |
| [Hecaton](https://arxiv.org/html/2407.05784v1#S4) | 2024-07-09 | 2D weight tiling 配合同拓扑 NoP 局部 collective 与 SRAM/DRAM 约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：部署证据是 ASIC/NoP 模拟 |
| [Vocabulary Expansion and Initialization](https://arxiv.org/html/2407.05841v1#S3.SS3) | 2024-07-09 | 对凸包约束证明为何保原词 top-score，给无需跨语词向量的对照；2 + 1 + 3 = 6 | 标准完成 | 仅报告：没有认证 tokenizer 重切分后无损 |
| [mllm-NPU](https://arxiv.org/html/2407.05858v1#S3.SS2) | 2024-07-09 | 固定 shape 共享部分 prefill 图、分开历史增长算子及 host 分流；3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-PREFILL`（[Ch43](../../../../books/part-05-inference-system/43-prefill.md#权重路径与状态路径为何可以分开)） |
| [GPU Tail Effect and Training-free Token Pruning](https://arxiv.org/html/2407.05941v1#S2.SS2) | 2024-07-09 | token 数减少可触发慢 kernel；用形状实测重新选择保留量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备、模型与 kernel 的专用代价曲线 |
| [Variational Best-of-N Alignment](https://arxiv.org/html/2407.06057v1#S3) | 2024-07-09 | 以反向 KL 学习 best-of-N 诱导分布，把在线多采样预算移到训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄奖励和单任务，未改变线上结算原则 |
| [From Loops to Oops](https://arxiv.org/html/2407.06071v1#S5.SS1) | 2024-07-09 | 重复／退化／幻觉之间有代际与采样策略关联，更少循环不等事实进步；3 + 1 + 2 = 6 | 标准完成 | 仅报告：诊断分布不外推到所有开放输出 |
| [On Speeding Up Language Model Evaluation](https://arxiv.org/html/2407.06172v1#S3.SS2) | 2024-07-09 | 把固定试题上的候选选择视为部分观测矩阵，替代全量运行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择和盲测发布分开，不用补分代替实测 |
| [Video-STaR](https://arxiv.org/html/2407.06189v1#S2) | 2024-07-09 | 把已有标注变成接受或拒绝生成训练例的弱证据，不只依赖 caption 问答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标签支持不等生成理由独立为真 |
| [SimPO v2](https://arxiv.org/html/2405.14734v2#S4.SS4) | 2024-07-09 | 重要修订：补多基线、强标签设置与长度／代价对照；不重复评分 | 深入完成 | 已有覆盖 `TRAIN-DPO`（[Ch34](../../../../books/part-04-training-system/34-dpo.md)） |
| [Absorbing Discrete Diffusion v2](https://arxiv.org/html/2406.03736v2#S3.SS3) | 2024-07-09 | 重要修订：同一损失的 AO-AR 分解与特定日程下的采样等价；不重复评分 | 深入完成 | 仅报告：不把目标等价当成任意路径或运行等价 |
| [Understanding and Mitigating Tokenization Bias v2](https://arxiv.org/html/2406.16829v2#A8.SS2) | 2024-07-09 | 重要修订：BPE 有效编码判定和字符概率精确求和的新分支；不重复评分 | 深入完成 | 仅报告：有限 tokenizer 与有效编码前提 |
| [Post-training Quantization for Text-to-Image Diffusion v3](https://arxiv.org/html/2311.06322v3#S13) | 2024-07-09 | 重要修订：质量比较扩展到少步采样、不同 evaluator；不重复评分 | 深入完成 | 仅报告：新覆盖不是新量化机制 |
| [Reward Steering with Evolutionary Heuristics v4](https://arxiv.org/html/2406.15193v4#A1) | 2024-07-09 | 重要修订：比较 beam 重排消融，补实际候选排名稳定性诊断；不重复评分 | 深入完成 | 仅报告：未证可安全缩减在线搜索预算 |
| [Re-ReST v2](https://arxiv.org/html/2406.01495v2#S3.SS4) | 2024-07-09 | 重要修订：新增有 oracle 的同样本数参照，校准原无标签部署主张；不重复评分 | 深入完成 | 仅报告：单评测中的校准边界 |
| [Verifiably Following Complex Robot Instructions with Foundation Models v2](https://arxiv.org/html/2402.11498v2#S6) | 2024-07-09 | 重要修订：加入同底座规划对照与分层实验，并单列符号确认；不重复评分 | 深入完成 | 仅报告：限静态地图与所测计划质量 |

## 4. 证据与知识整合

以下日期均指本窗公告中的具体事件。性能数字只用于作者配置；未列硬件、precision、batch、concurrency、输出范围或 SLO 的离线结果未披露对应端到端服务条件，不合并或外推。

### [Associative Recurrent Memory Transformer](https://arxiv.org/html/2407.04841v1#S2)

段内走自注意力，跨段以 memory token 写关联矩阵，更新先估已存 value 再写 residual，并调整归一化状态，避免反复替换后旧 key 残留。§3 图 2 比较同 recurrent float 数的 Mamba 和去掉关联块的 PRMT；FAQ 式 QA1 的 50M 是一个支持事实，图 3 不能外推为任意多跳或语言建模容量；Appendix K 指出串行段和训练记忆偏末段的问题。Ch22 已把 fixed matrix 的有效关联容量与显式回读区分，也已分别处理线性状态读写及长度验证；这里留具体历史对照。

### [MJ-Bench](https://arxiv.org/html/2407.04842v1#S3)

§2.3、§3 表 1–3 分开 pair 准确率及偏差的三种统计，并在共同 SD1.5 上使用不同 judge 得到偏好对，再按固定种子／随机种子对生成样本做人评。这确认一个 judge 的平均分不能代替某一目标的训练价值；并排输入和分别数值打分的视觉模型不只模型权重不同，阈值／并列／顺序也会改变协议。只报告测得的候选与图像分布，不认定任一厂商通用最优。

### [Beyond Perplexity](https://arxiv.org/html/2407.04965v1#S4)

§3–6、图 1/2；在 Llama-2、Tülu-2 的 7B/13B 上比较 GPTQ、AWQ、INT8 及不同剪枝率，分开生成 toxic/regard、UnQover/BBQ 表征和群体切片。Magnitude 的强剪枝可把无意义文本报成更低毒性、负面评价，不能据此称更安全；BBQ 的部分指标反向且群体方向不同。量化在本样本多保持，不能证明新模型和新群体都有相同结果；classifier 未读懂的输出先单列为不可判而不是无害，是本日报的验收建议，不是作者已发布的通用 gate。Ch49 既有逐例一致性、行为切片和 evaluator 身份门，本文保留该门内的有限反例，不改长期发布合同。

### [WorkArena++](https://arxiv.org/html/2407.05291v1#S4)

§3–4 把实际环境状态／各步是否成立和任务终态拆开。§4.4 用 98 个 L2/L3 样本、15 名受试者确认任务可以被人完成；表 1 的 Human Curriculum 人类分层均为 93.9%，对应 GPT-4o 在 L2 为 2.1%、L3 为 0%，不和完整 L2/L3（各 235 项）或来自早期评测的 L1 混算。§4.5 观察到有的操作未改变状态而模型自报推进，不能从流畅轨迹或原语单测推端到端。Ch66 已要求绑定环境、隐状态、披露时点和执行后证据；Ch81 区分 observation 与 effect commit。证据限于良性企业仿真及所测 harness，无真实系统操作或自主可靠性主张。

### [On the Power of Convolution Augmented Transformer](https://arxiv.org/html/2407.05591v1#S3.SS1)

§3.1–5 说明短时卷积让 key/query 可以编码局部 n-gram，而不是要求每个位置只表单 token；构造依赖 unit-norm/separable embeddings、特定延迟滤波与长度相关缩放，长度外推误差也随长度增长。§5 随机背景下的 Landmark CAT 用汇总筛 block 后精确读局部；它并不是 §6 的实际小模型实验。§6.2 的 Pythia-370M/SlimPajama 15B token 与 §7 明示的 K/Q 卷积收益不明显，均限制转成一般长上下文设计结论。

### [KITA](https://arxiv.org/html/2407.05674v1#S3.SS2)

§3、§6–7 将 developer 约束变成可执行 worksheet；schema、谓词和 API 触发由程序持有，模型提议语义解析和对话行为。表 2 的 62 人跨三个受控任务的对照好于单独 GPT-4 function calling；压缩状态、提示与调用方式共同改变，不能单独归因 DSL 或假设没有 parser 错误。多次模型调用带来预算与延迟。Ch81 的 deterministic spine 已明确 model 提议与 runtime 提交边界及额外验证成本。

### [BEVWorld](https://arxiv.org/html/2407.05679v1#S3)

§3、图 2–4 的融合 BEV latent 经 3D voxel 与 ray geometry 输出相机、LiDAR，并预测带历史和 ego motion/action 条件的 latent seq。§4.2 的有/无相机/激光和显式 ray vs implicit attention 对照支持几何约束用途，联合模态的 PSNR 与 FID 并非同向。§4.3 的 nuScenes/CARLA 离线或模拟轨迹并非闭环实车可用性；不把可视化未来和动作安全合并，保 `MULTIMODAL-WORLD-MODELS` 的预测—控制边界。

### [TransAct](https://arxiv.org/html/2407.05690v1#S3)

§3、§4 表 2–3、图 5：从中间 activation saliency 约束 attention/MLP 的模块内宽度，外侧高维表示保持；多轮剪枝间要完整微调。对比使用相同压缩架构重跑 LLM-Pruner，并有随着恢复 token 增长、方法差距缩小的反侧；更低 PPL 不保证 LAMBADA 或其他任务更好。不把静态基座剪枝与已对齐模型、KV 动态压缩或不同服务 latency 条件合并。

### [Hecaton](https://arxiv.org/html/2407.05784v1#S4)

§III–VI 用 2D weight tiling 把全局模式替换为行/列局部 all-gather 与 reduce-scatter；同步要求和 NoP 拓扑决定排序，DRAM 可与片上计算重叠。图 7–8 的 Llama2-70B（batch 128、seq 512、1024 dies、4096 FP32 MAC/die）中，按 Hecaton 逐层迭代时延归一化的标准封装模拟结果，相对 Megatron 式 flat-ring 1D TP 最大为 4.98×；先进封装同类比较的最大值为 2.05×。仿真的 28nm RTL、SRAM/DDR5/UCIe 参数和弱扩展前提，不能代替 GPU 集群步时、收敛或 ASIC 跑片。Ch36 保通用映射原则；不把原型的 layout 选型写成默认。

### [Vocabulary Expansion and Initialization](https://arxiv.org/html/2407.05841v1#S3.SS3)

§3.3 定理 2 给原 embedding 凸包内的额外向量一个旧得分上界；在定义下旧 top score 不被严格超过，不等 softmax 概率不变、tie-break 不变或同原字符在扩展 tokenizer 仍切成相同 token。§4–5、表 2、图 2–4 对 RoBERTa、LLaMA2-7B 的四种新增语言及任务表明简单均值或随机初始化有竞争力的切片，也有 CW2V 与 OFA 的互有胜负/CPT 不救 XNLI 的切片。与 Ch11 词表契约相接，未做部署/tokenizer 兼容性担保。

### [mllm-NPU](https://arxiv.org/html/2407.05858v1#S3.SS2)

§3.2–3.4、图 7/13：固定大小 causal chunk 保留前缀依赖，在同形状线性／Norm 间共享编译图，动态 attention 要依 chunk 的可见历史选择；host 浮点 outlier 路径和子图就绪调度是**另两步**，不能由图复用直接推数值等价。§4.1、4.6 以小米 14／Redmi K60 Pro（骁龙 8 Gen3/Gen2，16GB，Android 13）测；图 17 的 512-token/Qwen1.5-1.8B、Gemma-2B、LLaMA2-7B 对照中朴素 NPU offload 反比 CPU 慢 2.55–2.68×，chunk-sharing 是逐项加入后的局部改善；并非报告中全部速度比都只来自图共享。长短 prompt 结果、INT8／host 精度和 512-token 峰值内存要分别验；与引用的 PowerInfer-V2 不是同 harness 复测。[Ch43](../../../../books/part-05-inference-system/43-prefill.md#权重路径与状态路径为何可以分开)补充的是状态依赖图与可执行 artifact 的复用身份；Ch49 的位宽与 flash 解包不改。

### [GPU Tail Effect and Training-free Token Pruning](https://arxiv.org/html/2407.05941v1#S2.SS2)

§2–4 图 1、表 6 围绕 DeiT／DINOv2、TX2/Orin/A100，先针对设备和 model/batch 实测 token 数/延迟的台阶，再选择剪枝层和数量；在 TX2 有较小 shape 却因不同 PyTorch kernel 更慢的反例。精度是在 A100 batch 512 评而非同 edge 设备时延 runs；比较 ToMe／top-k／需训练的 DynamicViT 不能合为一套同训练预算。保留 workload/型态下的决策，不能按少 token 推一定少 latency。

### [Variational Best-of-N Alignment](https://arxiv.org/html/2407.06057v1#S3)

§3–5、图 1：无并列情形，首选分布是参考采样概率按 `N·CDF(reward)^(N−1)` 重权；反向 KL 让单次模型采样逼近该分布，仍须付奖励 CDF 的 MC 估计及微调费用。GPT2-IMDB、固定 sentiment classifier、5000 训练/512 测试 prompts 的控制场景中同看 reward/win-rate 与 KL，真实 BoN 仍优于近似；相同 N 条生成计量不等墙钟 N 倍，不保证 evaluator 改变后迁移。

### [From Loops to Oops](https://arxiv.org/html/2407.06071v1#S5.SS1)

§3、§4.4、§5.1、§6 区分 Pythia 家族不同训练/参数、知识稀有度和固定 prompt 下以温度改变生成。图 6 在 TriviaFacts 每格 5 完成，增加探索减少重复时，不可信事实可替代可见的循环；Wiki 传记及模型规模比较不是同任务的独立因果实验。分账检查 repetitiveness、可读性、可验证事实与拒答，不让任何一个代理承担全部输出质量。

### [On Speeding Up Language Model Evaluation](https://arxiv.org/html/2407.06172v1#S3.SS2)

§2.2、§3–4：目标是有限 evaluation budget 下选均值最优的 method，而不是估计最终部署品质；UCB-E 逐次选 method/example，低秩版本借用矩阵结构并有早期补分误差／近似同分的边界。图 3 基于 6 个固定评分矩阵与 50 seeds 重放，AlpacaEval 用 GPT4-turbo 注释，GSM8K/PIQA 各用 answer/choice 正则；5–15% 是特定切片的评测对数，不是线上 dollar/token/wall clock 比例。若样本难度、judge 或接近并列导致排序不稳，仍用配对全量或独立保留集。

### [Video-STaR](https://arxiv.org/html/2407.06189v1#S2)

§2.1–2.3、§4.1/4.4：先让 LVLM 对已标注视频写回答或理由，再用现有标签匹配过滤后训练；与只从 captions 构造描述问答相比，旧标签给新监督一个可核约束。评测的 general video QA 和 adaption（如动作类别、质量）要分开，消融比较生成制备分支；通过标签检查不证明其余文本、因果顺序或全轨迹都正确。保留训练数据鉴别约束，不把特定分数增益归生成理由独有。

### [SimPO v2](https://arxiv.org/html/2405.14734v2#S4.SS4)

原家族 [v1](https://arxiv.org/abs/2405.14734v1) 不重审。v2 §4.1/4.4 加 RRHF、SLiC-HF、CPO 与 length-correlation／reference/KL／resource 对照，App G 新增 ArmoRM 注释新版 Llama3-8B-Instruct 偏好集。Mistral-Instruct 的 LC 与 Arena-Hard 排序不总一致；同 setting 比算法，跨 App G 标注改变不归 SimPO 一项。Ch34 的长度归一、margin、reference 与数据演化已把这些变量分开，不重复写目标公式或裁判排名。

### [Absorbing Discrete Diffusion v2](https://arxiv.org/html/2406.03736v2#S3.SS3)

原家族 [v1](https://arxiv.org/abs/2406.03736v1) 的 clean conditional 参数化／变步数经验不重算。§3.3 Theorem 2/App C 通过重参数与可见 mask 分布，在终点总噪声趋于无穷时把 DSE 损失写成对排列平均的 AR NLL；不同顺序的所学联合分布一般不一致。App D.4 特定 log-linear 噪声日程中 Euler/Tweedie 的 unmask 概率映射才一致。训练期目标与推理执行策略要分账，不能据此说真实各分支、阶数、SLO 一样。

### [Understanding and Mitigating Tokenization Bias v2](https://arxiv.org/html/2406.16829v2#A8.SS2)

[v1](https://arxiv.org/abs/2406.16829v1) 针对 maximum-prefix；v2 App H 加 BPE 的有效 cover 枚举和支配边界。给定最后 token 起点，前缀有效编码唯一；只求和覆盖字符前缀的有效 token 事件，依赖 invalid encoding 赋零概率的显式假设。H.4 图 7 是二字符词表的三阶 Markov chain 恢复，不等 GPT-2 上 bias 已全部消除或可在服务中免费边读边修。

### [Post-training Quantization for Text-to-Image Diffusion v3](https://arxiv.org/html/2311.06322v3#S13)

相比 [v2](https://arxiv.org/abs/2311.06322v2)，App A.12–13 覆盖更多 FID 特征及少步 sampler。A.9 COCO 同一 W8A8 下 UniPC-10 相对 PTQ4DM 的 FID-to-FP32 减少，但它是与对应 FP32 输出的分布距离，不是与真实图像直接比较；LCM-5 的 W4A8 / W8A8 是不同轨。可更新部署验证的 sampler/步数矩阵，不能推端到端性能或通用新机制。

### [Reward Steering with Evolutionary Heuristics v4](https://arxiv.org/html/2406.15193v4#A1)

[v3](https://arxiv.org/abs/2406.15193v3) 已有迭代奖励/beam 替换；v4 App A 补相邻时点 Jaccard/RBO、最终胜出指令何时出现和无替换对照。图 5/6 后段候选通常更稳定、前中段排序变化显著；观察到收敛不是可从单轮 trace 取的停止证书，把后段提前删去也未等 budget 回归。不据局部 judge 胜率认证 beam 协作因果或最优停止。

### [Re-ReST v2](https://arxiv.org/html/2406.01495v2#S3.SS4)

[v1](https://arxiv.org/html/2406.01495v1#S3.SS4) 已有自一致性选样与反思，不将其作新机制。v2 表 6 把无真值 self-consistency（32.0）和有真值 oracle（36.8）放在同样的 `3 agent + 3 reflector` 预算下比较；标签权限不相等是刻意的两种评价设置，并非公平排名或成本实测。表 8 说明 FireAct/LUMOS 等外部强模型蒸馏路径的区别，不是同预算全新 benchmark。保留不依赖标签的近似和 oracle 上界参照分账，不因此改写反思 owner。

### [Verifiably Following Complex Robot Instructions with Foundation Models v2](https://arxiv.org/html/2402.11498v2#S6)

[v1](https://arxiv.org/html/2402.11498v1#S6) 在 35 条指令上比较同框架的 prompting ablation，以五次选众数；v2 §6 表 1/2 改用五个环境的 150 条多类指令，加入同 GPT-4-0613、相同空间底层的 NLMap-SayCan 与 Code-as-policies，单次结果和人审 symbol 后重试（图 6）分列。增加了逻辑约束规划对照而不是直接把 v1 百分比接成进步曲线。模型翻译／对象识别可以错；计划满足所给 co-safe LTL 不等理解用户意图，更不等动态真机运行安全（§7）。

## 5. 缺口与下一步

本窗终态保留项：Anthropic、Google/DeepMind、Meta FAIR、Z.ai、Seed、ERNIE、MiniMax 的相应用例或日志已按 §2 核到可访问边界，但缺可复查的 07-09 相关研究档案切片。不用于正面证据、Books 或无遗漏断言；仅在取得相应官方档案、具体带日期首发正文或等效版本事件原件时定点重开该源和受影响家族。腾讯混元及不可分材料、指定 OpenReview 条目维持暂停；AI for Science 仍不开展。

窗外或重复：JRT 的作者原文明确标示 `2024-07-07`（只标日期，未补造时间或时区），[07-08 日报](../08/README.md)已核其同核心首公开；本窗 arXiv 归档不是第二个技术贡献。Segmentation-Free Guidance 有 6 月同核心原文，二者不阻断此日报。

## 6. 复核

复核者：主智能体（非本日报及 Ch43 此次增量作者）

结论：通过

核对 14 个每日源、历史公告的日期与停止边界、23 个候选的贡献/主张/处置；定点复看 WorkArena++、mllm-NPU、Hecaton、SimPO、BPE、RADD、LIMP、Re-ReST 的原文和比较设置。复核 JRT 作者日期去重、Google 同核心传播及语法约束排除，纠正 RADD 需要终点累积噪声趋于无穷、WorkArena++ 人机比较限匹配分层及 Hecaton 为归一化模拟。实际 Ch43 写入前后验收：按图中共享算子及形状相关注意力的分工承载长期机制，不把静态图合并当作 KV 合并，或把图共享单独归因为端到端性能。未遍历所有宽榜附件，§5 目录缺口仍隔离。

机器检查：V3 结构、一致性及本地引用、`git diff --check` 通过；机器通过不替代独立语义复核。
