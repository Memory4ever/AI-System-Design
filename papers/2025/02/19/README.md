# Daily Research — 2025-02-19

**规范：** V3
**窗口：** 2025-02-18 ～ 2025-02-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:35:41+08:00

## 1. 结论

本窗最值得保留的是三项分责：**视觉剪枝不能把高注意力当作互补信息**，应与同保留量的随机/池化对照；**流式推理换模型不等于迁移 KV**，先绑定交接前缀和单一提交权；**评价不能把分母、验收门与代理分数混成一个数字**，SWE-Lancer 的工作量与支付加权、KernelBench 的正确且较快、以及人类偏好估计分别有各自的定义。前两项分别进入 Ch23、Ch56；其余按现有覆盖或仅报告处理。

MoBA 补上模型架构的一处分责：参数无关的动态选块改变的是本次可读支集，并不需要另训门控网络，也不等于压缩 KV 驻留；Ch22 将它作为固定连接与可训练选择器之间的另一设计分支。

原始 arXiv 宽榜有 966 New、72 Cross、726 Replacements（原榜计数，未作跨类去重，不是本项目初筛分母）；只沿 12 类的主题线索有界筛选。候选为 22 个唯一家族，全部完成相应证据审阅，其中 SWE-Lancer 的官方公告与 arXiv v1、DART 与同期配套分析分别只计一个家族。MoBA 以作者仓库同核心报告的 02-18 公开证据归属，不按后来的博客和 arXiv 日重复记录。§5 保留历史目录限制和一项未闭首公开日期；不把它们算入候选或用于覆盖保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 与日期/主题限定索引；命中 02-18 [SWE-Lancer 原公告](https://openai.com/index/swe-lancer/)，与同批 v1 合并；07-28 后注不作当日数据。 | 已检查 | 无；仅采用日内版本 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 及官方域 02-17～19 日期/主题检索；回读 02-03 防御研究与 02-24 extended thinking 作为窗外边界。 | 受阻 | 当前档案非当日索引，未见可核实窗内新项 |
| SRC-GOOGLE-AI | [DeepMind Blog](https://deepmind.google/blog/) 与 [Google Research Publications](https://research.google/pubs/) 两入口、日期/训练推理多模态检索，并收同批独立 PASTA 的 v1。 | 受阻 | 未恢复两目录完整日级索引；不屏蔽独立 Google 材料 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 当前目录及官方 Blog 日期/模型训练切片；仅核目标窗及近邻返回。 | 受阻 | 当前展页非日级历史目录 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 回读 01-26～02-25；01-28 与 02-25 是相邻返回，目标日无独立 Blog 发布。 | 已检查 | 结论限可核 Blog，不把提交日混入 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/) 和 [API Changelog](https://api-docs.deepseek.com/updates/) 1–3 月摘记（01-20、03-24），官方域另作 02-18 架构/发布检索；同日作者新论文 Native Sparse Attention 取 exact v1。 | 已检查 | 只覆盖实际检索的架构与 Changelog 切片，不用后者代表全部研究 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/blog/posts/changelog) 的 02-17 与 04-07 相邻标题；官方 GitHub 长上下文切片命中 [MoBA 作者仓库原件](https://github.com/MoonshotAI/MoBA/tree/28458cc7909e1f15f4a66e7112b9123a63002e7d) 与当日公开使用记录。 | 已检查 | 02-19 博客与 02-20 arXiv 不重复记同核心报告 |
| SRC-TENCENT-HUNYUAN | 按用户指示，整源、关联或不可隔离材料均不访问、不核镜像、不采用。 | 受阻 | 用户暂停，见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查；[GLM-4 项目活动](https://github.com/zai-org/GLM-4/activity) 及官方域日期/机制检索，只见窗外近邻活动。 | 受阻 | 未见原 02-18 日级研究发布目录 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)及 2025 年 API `type=1/page=60,80`、`type=2/page=20`；论文条目从 02-25 跳至 02-17（后者所在页 `has_more=false`），Blog 从 02-25 跳至 02-12，均越过窗口。 | 已检查 | 范围限官方目录日期与记录，不用目录日改 arXiv 归属 |
| SRC-BAIDU-ERNIE | [文心中文 Blog](https://ernie.baidu.com/blog/zh/) 和 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 域内技术发布检索；所见 4.5 公开技术报告属 06-29。 | 受阻 | 无当日可核技术目录，不用后来的 4.5 版本覆盖 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与[首代项目](https://github.com/XiaomiMiMo/MiMo) 的公开项目起点核对，首代公开晚于目标窗。 | 不适用 | 限 MiMo 项目，不推及小米全部 AI 研究 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog) 与中英文官方域模型架构/长上下文检索；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 是 01-15，不挪入目标窗。 | 受阻 | 02-18 旧目录未恢复，未见可核新事件 |
| SRC-ARXIV | [2 月 18 日官方 `cs/new` 公告快照](https://web.archive.org/web/20250219001940id_/https://arxiv.org/list/cs/new)；12 类按主题及同义词检索，按题义补看系统分类和 replacement 线索，查到当批列表末端而非逐读整榜。见[筛选与原件定位](../_sources/daily-20250219/SOURCES.md)。 | 已检查 | 仅约定的主题切片；一条首公开日期外部保留单列 |
| SRC-OPENREVIEW | 仅对题摘明确标 ICLR 2025 的独立 `2502.10709` 定点核同核心根稿 `J4xLuCt2kg`；不查会议全表或暂停家族。 | 受阻 | 根 note 可见版本不足以封闭最早公开日期，见 §5 |
| SRC-STANFORD-CRFM | KernelBench 早期发布信号触发：作者[回顾](https://crfm.stanford.edu/2025/05/28/fast-kernels.html)与[作者论文/Blog](https://scalingintelligence.stanford.edu/blogs/kernelbench/)，对比 12 月 repo artifact；不扫 CRFM 其他论文。 | 已检查 | 仅此家族 |
| 表外：[DATE 2025](https://past.date-conference.com/proceedings-archive/2025/START.pdf) | 定点回读 `2502.10659` 的会议接收身份；会期原件不证明日内以前已公开正文，使用当批 arXiv v1。 | 已检查 | 不据接收日期提前归属 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SWE-Lancer](https://openai.com/index/swe-lancer/) | 2025-02-18 | 测实际软件执行与经理选择需分别绑定验收人与支付分母；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [MoBA](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/MoBA_Tech_Report.pdf) | 2025-02-18 | 固定 mask 不能逐 query 选择远程块；参数无关的因果选块允许训练、Prefill 和模型参数兼容地混用稀疏与完整 attention；2 + 3 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件) |
| [QuantSpec](https://arxiv.org/html/2502.10424v1) | 2025-02-18 | 用分层历史 KV 共享 draft/target 缓存对象，区分 draft 读取与 target 验证精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体缓存分级，不把量化 target 等同 FP16 |
| [VLM-Guard](https://arxiv.org/html/2502.10486v1) | 2025-02-18 | 文本安全对齐不能直接继承到视觉输入，需独立安全/可用性复测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限防御验证不改权限与发布标准 |
| [Fast Proxies for LLM Robustness Evaluation](https://arxiv.org/html/2502.10487v1) | 2025-02-18 | 用廉价诊断排序分配昂贵防御评估，仍须核真实评估目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定模拟评价，不认证生产防御 |
| [KernelBench](https://arxiv.org/html/2502.10517v1) | 2025-02-18 | 论文新增的阈值曲线与失败拆分区分正确而慢、错误及命名基线；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据) |
| [Accelerating Unbiased LLM Evaluation via Synthetic Feedback](https://arxiv.org/html/2502.10563v1) | 2025-02-18 | 有偏 proxy 在匹配人口中作控制变量而非直接替代人类 win-rate；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自动-metric-不必冒充人工判断也可以用来减少人工样本) |
| [Do We Need to Verify Step by Step?](https://arxiv.org/html/2502.10581v1) | 2025-02-18 | 在可实现的逐步回报与覆盖假设下，反驳 outcome feedback 有普遍指数级统计劣势；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#长度奖励改变学习支持不只是节省输出) |
| [Embedded FPGA LLM Decoding](https://arxiv.org/html/2502.10659v1) | 2025-02-18 | bare-metal 预算与总线布局共同决定能否在 4 GB 边缘设备落地；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md#端侧融合必须围绕真实-tile--dataflow-contract) |
| [CoLA](https://arxiv.org/html/2502.10940v1) | 2025-02-18 | 在低秩因子中插入非线性并选择性重算，需联合核容量、算费与激活；2 + 2 + 2 = 6 | 标准完成 | 仅报告：全量预训练特定参数化，不等同 LoRA 或可部署通用算子 |
| [GRIFFIN](https://arxiv.org/html/2502.11018v1) | 2025-02-18 | 训练 mask 对齐 tree 预测分支并单独修正 token 特征；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#训练信号要对齐可达前缀而不是只压低平均-loss) |
| [AdaGC](https://arxiv.org/html/2502.11034v1) | 2025-02-18 | 用逐参数梯度历史为局部异常设动态阈值，避免同一 global norm 统一压制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测稳定性配方，不作通用默认 |
| [DreamDDP](https://arxiv.org/html/2502.11058v1) | 2025-02-18 | 层参数错峰同步恢复 local SGD 与反传重叠的机会；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#跨地域电力约束会把全局同步改成层级且有陈旧度的聚合) |
| [Native Sparse Attention](https://arxiv.org/html/2502.11089v1) | 2025-02-18 | 让压缩、选择、滑窗共同训练，并使选块粒度匹配连续访存与 GQA；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件) |
| [G-Safeguard](https://arxiv.org/html/2502.11127v1) | 2025-02-18 | 按轮按拓扑识别异常消息传播，可定点隔离而非只审单体输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测防御不替代运行时权限 |
| [DiSCo](https://arxiv.org/html/2502.11417v1) | 2025-02-18 | 初始末端选择与生成中的异模型流接管分离，交接前缀不是 KV；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length) |
| [RetroLM](https://arxiv.org/html/2502.11444v1) | 2025-02-18 | 学习检索 decoder 的 KV 页而非删原文 chunk，改动选择位置与部署成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测可训练页筛选，不将 LongBench 分数当 PagedAttention 语义 |
| [Towards Efficient Pre-training: Exploring FP4 Precision in Large Language Models](https://arxiv.org/html/2502.11458v1) | 2025-02-18 | 分模块与训练阶段调整 FP4/更高精度，数值可行性与实际后端分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟低精度不确定硬件净收益 |
| [DART 与同期剪枝诊断](https://arxiv.org/html/2502.11494v1) | 2025-02-18 | 等保留预算下随机/池化反例加锚点去重，挑战只按 attention 重要性删 token；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#先定义选择信号及其可得时点) |
| [PASTA](https://arxiv.org/html/2502.11517v1) | 2025-02-18 | 训练模型用标记提出独立分支，由解释器在推理时 fork/join；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md#为什么不能并行写出未来-token) |
| [M³](https://arxiv.org/html/2502.11537v1) | 2025-02-18 | 让各模态各自 token 化、经共享 transition 建模，再用模态对应读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟环境内组合证据，非真实控制可泛化证明 |
| [Scaling Test-Time Compute Without Verification or RL is Suboptimal](https://arxiv.org/html/2502.12118v1) | 2025-02-18 | 在异质基策略且优质路径有充分支持时，将验证式训练的条件优势与轨迹克隆区分；3 + 2 + 2 = 7 | 深入完成 | 仅报告：理论条件及有限数学人口，非所有 SFT/RL 的普遍次序 |

## 4. 证据与知识整合

### [SWE-Lancer](https://openai.com/index/swe-lancer/)

官方 02-18 公告及[首版论文](https://arxiv.org/html/2502.12115v1) §2.1、§3.1–3.2/Table 1、Figs. 1–2。IC jobs 以人类三重核验的端到端测试验实际交付，Manager jobs 是对已给方案作选择、以原招聘经理为参照，并非同一个 verifier。公开 Diamond：237 项 IC（$236,300）与 265 项 Manager（$264,500），合计 502 项、$500,800；全套为 764 IC（$414,775）与 724 Manager（$585,225），合计 1,488 项、$1m。`pass@1` 计题，`payout` 按历史支出加权；不得用一项换算另一项，也不能当生产收入、实际完整工程成本或所有软件任务成功率。本文完全不用 07-17 更新。Ch66 已将工具、harness、预算、环境与 task population 分开绑定，首版实例足以留在报告。

### [MoBA](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/MoBA_Tech_Report.pdf)

作者初始公开树中的 15 页报告 §2.2 Eq. (2)–(6)、Alg. 1：当前 query 与已结束块的平均 key 点积并排序，未来块不参加；当前块单独应用 causal mask。选中前缀块和当前块采用同一个 softmax 分母，所以只对**选中支集**精确。Full 与 MoBA 同参数，可以在训练阶段或层之间混合，不意味着无需训练适配就可替换所有模型。§3.1–3.2 Fig. 3–4 的 568M–2.1B 匹配训练中 8K 验证损失接近、32K 长尾仍略劣；1.5B/32K 固定稀疏率的粒度对照支持细块减少质量损失，不支持任意粒度最优。§2.3 Fig. 2 是 attention kernel 对照，不能签发 KV 驻留、下游生成质量或服务 SLO。Ch22 补入无需独立 router 参数的动态选择分支，承接固定访问图与共同训练的 NSA。

本窗身份：外部用户 [GitHub #1](https://github.com/MoonshotAI/MoBA/issues/1) 在 02-18 北京时间已报告与[初始提交代码](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/moba/moba_efficient.py#L37)一致的实际运行行为，初始同树 README 直接链接此原件。与后续 [arXiv v1](https://arxiv.org/pdf/2502.13189v1) 核对核心机制一致；提交时间本身不承担公开日证明。

### [QuantSpec](https://arxiv.org/html/2502.10424v1)

§4.1–4.3/Fig. 3、§5 核到同架构 draft/target 的分层 INT8 KV：历史缓存拆两片，draft 只读高 4 bit，target 合读两片复成 INT8；近期保高精度缓冲，避免反复临时重量化。层内 kernel 对比和长文 decode 对照不能相互替代，低精度 draft 权重也参与提速。验证合同仅相对该目标（包括量化 KV），不是原 FP16 cache 的等价证明。端到端收益需同 workload 检查接受长度、各阶段重带宽、驻留、缓冲更新及拒绝重工，不照抄摘要倍率。

### [VLM-Guard](https://arxiv.org/html/2502.10486v1)

§2、§3.2–3.4 以及 Limitations。作者把文本对齐产生的信号用作推理期处理视觉融合后安全退化的约束，在所测 VLM 与防御评价中有改善。结论只到“同 backbone 的文本判定不够”；不把表征关联当唯一因果，不把所测拒绝当持续防御保证，真实可用性和不同模态/场景须另验。不复现或转述攻击材料，不改 Ch72 执行授权或安全门。

### [Fast Proxies for LLM Robustness Evaluation](https://arxiv.org/html/2502.10487v1)

§4.1–4.5/Figs. 1–4。分开看同家族/跨家族及训练阶段，便宜诊断有时能预筛后续昂贵防御评估；线性校准与排序相关不同，样本数与模型人口变动会改变排名可信度。参照是作者的有限模拟评价集合，不是现实攻击频率或各家族安全证书；筛选省下的实验必须用持出高保真防御评价回补，不转述复现细节。

### [KernelBench](https://arxiv.org/html/2502.10517v1)

§3.2–3.3、§4.1–4.4/Figs. 2–4、§5.1。`fast_p` 的分母是全部任务，成功需同时在随机输入上匹配参考并超过指定性能阈值；应分别说 compile/runtime failures、数值/形状失败、正确而不够快。Fig. 2 使用 L40S 的 PyTorch Eager 和默认 `torch.compile` 对照，换编译基线、硬件或输入会改结论，有限随机输入也不是等价证明。12 月套件已有正确性/计时工作流，本窗是精确论文的阈值曲线、失效分解与硬件敏感性证据。Ch66 已有独立可信正确性、性能分母与设备条件，不把这些 forward 微基准等同集成部署。

### [Accelerating Unbiased LLM Evaluation via Synthetic Feedback](https://arxiv.org/html/2502.10563v1)

§3–4、Alg. 1/Prop. 4.1、§5/Table 1、Fig. 3。人类 head-to-head 胜率仍是目标；以同目标人口上便宜 judge 的总体均值与带真人标签子样本上的 judge 结果之差，校正人工均值。固定系数与足够代表性的成对/未标注样本下可无偏，理想方差节约与相关平方有关；在线估计 proxy 均值/系数、样本漂移、对新模型对调参须单独考察，不能按理想式给固定减标注比例。实验是 Chatbot Arena 与 MT Bench 等作者评价的估计误差/样本节约，不是单条回答置信度。Ch66 的 prediction-powered estimation 段已有同人口、目标、抽样与区间的分责。

### [Do We Need to Verify Step by Step?](https://arxiv.org/html/2502.10581v1)

§2.2–2.3、§3.1–3.3/Theorem 1/Lemma 3、§4、附录单策略覆盖。原文 outcome 标签是逐步奖励之和，不包括任意“全轨成功才给 1”的不可加结构。离线设定下利用轨迹回报拟合可实现的 step reward class；trajectory-measure 变化关联 state-action coverage，在明确参照策略、集中性、horizon 与误差界内支持“统计差距不是必然指数”。主式 all-policy 与附录 single-policy 不可互换；优势作等价目标的解释依赖对应 verifier/rollout 条件，不直接给逐步标注真值、实际优化难度和算法通用等价。Ch31 已把加法反馈与整条成功目标及覆盖反例分开；此处作为有限正侧。

### [Embedded FPGA LLM Decoding](https://arxiv.org/html/2502.10659v1)

§IV–VII/Figs. 3–5、Tables II–III。4 GB DDR4 的 KV260 用 bare-metal 留出内存，LLaMA2-7B W4A16/KV8、1024-token 上限的案例把 weights、scale、zero points 作面向总线的排列并跨阶段融合，约束同时来自容量、总线利用和算子/控制数据流。嵌入式 CPU/GPU 的引用对照不等于统一端到端 benchmark；不外推其他机器/上下文、生产可运维性或沿用论文近带宽峰值。Ch44 已将平台、布局、数值及实际 dataflow 绑定到端侧 decode 设计。

### [CoLA](https://arxiv.org/html/2502.10940v1)

§3.2–3.3/Fig. 4、§4.1–4.2、§5.1–5.2。不是仅把训练梯度降秩，也不是冻结基座 adapter：两个较窄矩阵间的非线性改变训练模型表达；额外中间量由 CoLA-M 选择重算。受限 C4/LLaMA 参数规模与作者配置比较中，参数/FLOPs、吞吐和峰值由不同对照支持，不能把多个条件的最佳值相乘或当相同质量上限。切换需重新核模型家族、训练/重算、实际 kernel 与下游能力；仅报告。

### [GRIFFIN](https://arxiv.org/html/2502.11018v1)

§3、§4.1–4.2、§5/Table 1–3。相对 EAGLE 系列的 rollout，按真实 token 是否落在同一预测 top-k 支持来 mask 训练位置，同时在 draft 层的特征融合中再次使用 token embedding。图中“对齐”不是 target 接受概率或更改 verify 的许可证；单 A100，LLaMA2/3、Vicuna 与披露温度的作者对照，消融只比较其训练/系统组合。Ch48 已明确训练监督人口应对齐可达前缀、接受长不等实际 goodput。保留特定实现证据，不另添普遍规则。

### [AdaGC](https://arxiv.org/html/2502.11034v1)

§3–4/Alg. 1、§5.1–5.3。对逐参数历史梯度范数安排 EMA 和当前相对阈值，而非让局部 spike 引起全局统一缩放；初始化/warmup、阈值与优化器都影响作用，局部异常也可能是正常 regime shift。受测 Llama-2/CLIP 的 loss 曲线和有限收敛假设不认证所有数据切换或训练并行配置。报告保留局部范数诊断与稳定阈值对照，不给默认超参或生产恢复保证。

### [DreamDDP](https://arxiv.org/html/2502.11058v1)

§2.4、§3.1–3.3/Alg. 1/Fig. 4、评价和适用限制。全模型隔多步强同步会造成突发等待；把每层参数安排到不同局部迭代，利用层级 profile 按反传依赖重叠。理论与作者 32 GPU、给定受控链路、模型/优化器对照不能令非 IID 数据与故障恢复仍一致；收敛不等每步同步 SGD 轨迹。同一结论链在 Ch36 已通过分片错位的跨地域同步和更新代次/在途状态展开；DreamDDP 的选择对象是层参数与反传交叠，不混为 Streaming DiLoCo 的外优化器。

### [Native Sparse Attention](https://arxiv.org/html/2502.11089v1)

§2–3/Figs. 2–3、§4.1–4.3/Tables 1–3、§5.1–5.2/Fig. 6 与 §6.1。三条可训练分支分别承担粗粒度远程、按 query 的细粒度远程与局部连续模式；压缩路的分数辅助选连续 KV block，GQA 同组聚合使这些头共享选块，减少仅逐 token 稀疏导致的非连续访存。预训练能力与指定 Triton kernel 的前向、反向和 decode 分开测，不能把单算子倍率当端到端或任意设备保证；少选远程块可能永久漏真值，选择/训练与专用 kernel 都计费。Ch22 已承载上述分责；v1 三分支机制可以引用，v1 selector 下标不是可照抄实现，Ch22 已另记窗口外修订的纠错与边界，不把 v2 当作本窗证据。

### [G-Safeguard](https://arxiv.org/html/2502.11127v1)

§3.1–3.3、§4.1–4.3。作者把每轮消息、节点与边关系纳入防御诊断，将疑似失效的出边隔离；与仅给每条回答打分相比，能观察传播路径，但误封会改变可达拓扑、任务完成率和后续参与者。作者受限拓扑/模型对照不能授生产安全、端到端授权或未见动力学的普适迁移。不复现攻击，仅保留本例的监测和隔离边界。

### [DiSCo](https://arxiv.org/html/2502.11417v1)

§4.1–4.3/Fig. 4、§5.1–5.3/Fig. 8、Appendix D。端/云谁先启动与后续流谁继续是两次选择，目标准备期间源继续产生并用尚未交付的 token 缓冲掩盖切换。原文明示词表相同时可传 IDs、不同架构不传 KV；按目标模型重建可表示的文本前缀是迁移工程约束，不是由论文已证的通用 API。必须保持已交付进度和唯一提交者，不能把两端后续分布或任意网络条件下连续交付当等价。A40 testbed、移动设备与商业 trace 比较，翻译 ROUGE 及 instruction 多 judge 不证明普遍无损；不采用附录的无条件保质量读法。Ch56 在同模型 KV 迁移后写入异模型续接及总费用/回退。

### [RetroLM](https://arxiv.org/html/2502.11444v1)

§3.1–3.4/Fig. 1、§4.1–4.4。改动的是 decoder 已形成的页表示：用可训练 page retriever 对页内 bookmark 等信号求分，逐层消费选中 KV，可避免先裁文本后丢碎上下文，但不是把 paged allocator 本身当检索语义。LongBench/InfiniteBench/RULER 的不同子任务和质量-延迟对照需同模型、长度、页大小/预算绑定；预先获得 KV、页筛选、训练/额外索引都付费，尤其无明确查询或漏召回时要保全上下文基线。现证据不推出任意 RAG 都应改为 KV 页。

### [Towards Efficient Pre-training: Exploring FP4 Precision in Large Language Models](https://arxiv.org/html/2502.11458v1)

§3.1–3.3、§4、§6。对 attention 邻接线性、FFN 的前/反向及不同训练阶段分开选精度；低动态范围、梯度误差和中后期数值需求不能由“FP4”单一标签表示。原报告在模拟路径比较验证损失和数值可行性，推算算力不等于实际支持的 kernel、通信、吞吐或可靠大模型训练；缺真实硬件与大规模外推，只报告该比较，不给倍率。

### [DART 与同期剪枝诊断](https://arxiv.org/html/2502.11494v1)

DART §3.2–3.4/Figs. 2–3、§4–5/Table 1 与[同期原稿 §3–4](https://arxiv.org/html/2502.11501v1#S4) Tables 1–2。共享问题、作者和实证对照按一个家族：DART 负责少量 pivots 对其余 token 的 cosine 去重，配套稿负责随机/池化与 position bias 诊断（不是把两稿指标叠加）。LLaVA 配置中若只挑 attention 靠前的 token，可能输给同保留量的简单基线；空间匀布也不保证语义完整，不能用单一平均质量和局部 prefill 给跨模型生产承诺。理论界靠模型范数和平滑等假设，不证明任意 token 组合等值；成本上应包含选择/gather 与实际 fused kernel。Ch23 已在 map-free 接口与空间配额之间写入 pivot-only 互补证据、同保留量的对照及回退。

### [PASTA](https://arxiv.org/html/2502.11517v1)

§2–4、Fig. 2、§5.1–5.2、§6.2。模型经两阶段适配学会 promise/兑现标签，解释器生成支路、分配可见域与 KV，合流时等待依赖或组回有序输出。分支内还是自回归；这不是在同一个未修改目标分布下投机验证未来 token。对照为 805 AlpacaEval 提示、H100、greedy、batch 1、预热不含编译与长度控制 judge；更强质量约束可交换掉速度，也不能从该设置推出多并发时能耗或 Tail SLO。Ch44 已在 ASPD 一段实质覆盖分支可见性和合流/重算合同，故不复述同类示例。

### [M³](https://arxiv.org/html/2502.11537v1)

§2.1–2.3、§3.1–3.3、§5。各输入经独立表示模块固定长度 token 化，时序状态由共享 transition 消费，多个 head 分别生成 observation/modalities、reward/终止等；连续向量量化的表示误差与 dynamics rollout 误差并非同一层。Atari 100K、DMControl、Craftax 和作者组件消融支持低交互预算的局部行为，不能签真实物理控制、长程预测或跨模态零样本。仅报告这一模块合同。

### [Scaling Test-Time Compute Without Verification or RL is Suboptimal](https://arxiv.org/html/2502.12118v1)

§4–5/Properties 5.2、5.6、Theorems 5.4、5.7–5.8、§6、§8。固定标注预算下，长短/样式异质的正确轨迹使仅复制 expert traces 难以从同为正确的路径中辨认更高回报者；若基策略给高回报路径足够的概率质量（anti-concentration），另有奖励标注的训练器可利用这部分支持。比较是特定目标与假设下的 upper/lower-bound 及受控算例，不是保证所有 RL 算法更优；S1/数学实验定向且验证/采样都是额外成本，不能由相同标注数宣称通用算力等价。Ch31 的不同监督、覆盖与可核验反馈前提保持不变。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅在相应原件到达时定点重开。

- `2502.10709` 的 arXiv v1 在本批，但同核心官方 ICLR PDF/根 note 有更早稿信号。[根 note](https://openreview.net/forum?id=J4xLuCt2kg) 与 [revisions](https://openreview.net/revisions?id=J4xLuCt2kg) 的可见元数据未给足首个同核心公开版本的有证日；一次定点补查 API 未返回可用正文/日期字段。不要把论坛创建、正式会议年份或 arXiv 提交日期当首公开；需恢复带公开读者权限与明确 revision 日的原 PDF/根 note 或有日期的作者同核心正文，只重开本条及真实归属日。此条不计候选或 Books。
- 用户暂停：腾讯混元整源、关联/不可隔离材料以及指明的单一 OpenReview 家族不访问、不补镜像、不作为发现或覆盖证据。仅在用户明确解除时按原窗定点恢复。
- §2 标明的机构级旧目录或索引缺失不用于证明当天无遗漏。若取得 02-18 当日已公开的官方日级目录、冻结版本或带可靠发布日期的作者正文，按机构与受影响条目补查；现存滚动目录的空检索不能替代它们。

## 6. 复核

复核者：主会话（非本日报作者）；书稿均由非写入者进行写后核对。

结论：通过

对照约定的 14 个到期来源、实际触发来源和原始公告的主题边界，复核 22 个拟入选家族、关键旧稿及修订信号；对领域错位、单一对照、非实质版本和安全边界分层抽样，不把宽榜算成全读。独立核对 SWE-Lancer 子集分母、KernelBench 早期套件与论文新增实验、NSA exact v1 和 MoBA 作者原报告的原始公开事件。位于 §5 的原件缺口独立隔离。实际回读 Ch22、Ch23、Ch56，确认选块限制、等预算剪枝反证和跨模型流的提交边界已落实。V3 结构与一致性校验通过。
