# Daily Research — 2023-06-07

**规范：** V3
**窗口：** 2023-06-06 ～ 2023-06-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T12:23:02+08:00

## 1. 结论

本窗 44 个唯一候选家族（原 24 项、补查 20 项）均完成独立审阅与 Books 处置。#45 的五月海报已披露联合调频与卸载，六月长稿只新增带宽和权重敏感性边界。值得保留的区分包括答案缓存与路由的联合机会成本、树门控有界稀疏与设备实际执行、图文盲基线与配对评价、扩散误差时段及早退训练的梯度责任。补查落实八处 Books 段落并通过实际写后复核；历史目录缺口与未采用的推导按 §5 保留，不作覆盖或能力保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)解析 1,481 项，北京 06-06 无日期匹配，近邻研究与产品发布见[账本](../_sources/daily-20230607/DISCOVERY.md) | 已检查 | 限 RSS 中的公开条目 |
| SRC-ANTHROPIC | [旧官方 News 目录](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)可见相邻 05-24、06-13；本窗无列项 | 已检查 | 历史目录未收录的研究不在断言内 |
| SRC-GOOGLE-AI | [官方月档末页](https://www.research.google/blog/2023/06/?page=2)的 Visual Captions 为旧论文续报；[05-25 公开仓库](https://web.archive.org/web/20230525173646id_/http://github.com/google/archat)与确切树证明 VC1.5K 已存在。Publications NLP 读到第 9/9 页，perception 到第 2/2 页，日期抽核见[第三轮账本](../_sources/daily-20230607/DISCOVERY.md#第三轮机构与具名版差) | 受阻 | 同期旧 Publications、DeepMind Blog/Research 精确 CDX 无捕获；缺带日锚的旧目录或作者原件，不以现行目录卡当日级覆盖 |
| SRC-META-AI | [FAIR 来源处置](../_sources/daily-20230607/FAIR.md)：当窗旧 Publications 107 条、旧 Blog 73 条归并为 69 路径；按研究主题选读 75 个路径，74 份旧回放及 1 个迁移后同名官方页均核为窗外。另实查 [当窗 Research 首页](https://web.archive.org/web/20230605163334id_/https://ai.facebook.com/research/) 6 张精选卡，无当窗候选 | 受阻 | 可恢复样本已查；缺同期可分页的 Blog/FAIR Publications 或能定日的同期作者原件，不以精选首页和捕获样本代逐日目录 |
| SRC-QWEN | [Qwen 官方发布入口](https://qwenlm.github.io/)的模型发布线从 08-03 起；近窗具名的通义听悟公开测试属 06-01，不移入本窗 | 已检查 | 限 Qwen 官方公开模型线及近窗具名核对，非阿里全站 |
| SRC-DEEPSEEK | 核对[官方入口](https://www.deepseek.com/)及作者模型项目记录，现有原件不能定位 06-06 的模型事件 | 受阻 | 无同期可回放的官方发布索引；需原索引或具名发布原件 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[作者仓](https://github.com/MoonshotAI)及公司公开里程碑；春季公司节点与 10 月 Kimi 节点均不能定为 06-06 技术发布 | 受阻 | 缺同期技术目录或具名原件，现存里程碑不是 6 月逐日档 |
| SRC-TENCENT-HUNYUAN | 用户授权暂停，无主站或备用入口扫描 | 受阻 | 仅明确解除暂停才重开 |
| SRC-ZAI | [ChatGLM-6B 近窗原仓](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-06-05&until=2023-06-07)只见 06-05 的 lyraChatGLM 记录；[官方 05-24 说明](https://www.zhipuai.cn/en/news/72)已称 ChatGLM-6B 为开源模型，ChatGLM2-6B 按作者为 06-25，WebGLM v1 亦不在窗。旧 Research 精确 CDX 200 无捕获 | 受阻 | 缺带公开日期的同期目录或具名早期技术原件 |
| SRC-BYTEDANCE-SEED | [PolyVoice v1](https://arxiv.org/abs/2306.02982v1)与本窗 arXiv 原榜按家族归并；现行 2023 论文目录翻到 10+1、无下一页，技术博客无 2023 条目 | 受阻 | 旧目录声明 12 但仅见 11 个可辨实体，缺失条目不可归日；现行索引不能补证旧目录覆盖 |
| SRC-BAIDU-ERNIE | [官方研发入口](https://ernie.baidu.com/blog/zh/)精确 CDX HTTP 200 无捕获，并核 [作者原仓](https://github.com/PaddlePaddle/ERNIE)近窗；[公司披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)中 ERNIE 3.5 为 5 月，Titan 作者稿为 2021 | 受阻 | 缺可定日的同期旧技术目录或具名作者正文，不把原仓范围当全量 |
| SRC-XIAOMI-MIMO | [公司发布回顾](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)把第一款 MiMo 模型归在 2025-04，[作者 v1](https://arxiv.org/abs/2505.07608v1)同为 2025 | 不适用 | 仅限 MiMo 模型线 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)和[公司发布回顾](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)：abab 5.5 属 5 月，Talkie 只有 6 月产品级节点 | 受阻 | Talkie 没有当窗精确日期与可审技术正文，需同期官方稿或具名作者材料，不进入候选 |
| SRC-ARXIV | [06-06 13:05:59 UTC 原榜](https://web.archive.org/web/20230606130559id_/https://arxiv.org/list/cs/new)，New 655 / Cross-lists 86 / Replace 442。复用[四路主题窄检与代表排除](../_sources/daily-20230607/SOURCE_SCOPE_REVIEW.md#实际来源范围)，两轮定点至 #1091/#1043；[非作者逐锚核 20 项](../_sources/daily-20230607/NAMED_EVIDENCE_INDEPENDENT.md)，19 项标准/深入证据已复核，#45 范围纠偏已补长稿及早海报的事件差额 | 已检查 | 指约定主题和已查停点，不等 1,183 篇逐读或全学科召回；具名差额及限制见 §4、§5 |
| SRC-MLSYS | [现行官方 Accepted Papers 目录接口](https://mlsys.org/api/q/search_papers?slug=mlsys&calendar_year=2023&limit=50&offset=0) 46/46，定位 AutoScratch、Tutel；[AutoScratch 会议页回放](https://web.archive.org/web/20230606091720id_/https://proceedings.mlsys.org/paper_files/paper/2023/hash/627b5f83ffa130fb33cb03dafb47a630-Abstract-mlsys2023.html)仍只给可见上界 | 受阻 | 已恢复目录，仍缺能界定具名论文首公开的同期证据；见 §5 |

## 3. 候选与判断

下表审阅状态指作者侧，独立范围和待协调事项见 §5–6。沿用既有事件日期和准入分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SpQR v1](https://arxiv.org/html/2306.03078v1) | 2023-06-06 | 用二阶敏感度保护稀疏权重元素，其余分组低比特，两路读取；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) |
| [OWQ v1](https://arxiv.org/html/2306.02272v1) | 2023-06-06 | 用敏感的输入列作为高精度保护单位，改变量化校准和解码格式；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) |
| [Video-LLaMA v1](https://arxiv.org/html/2306.02858v1) | 2023-06-06 | 两路时序查询接入冻结 LLM，声音连接器利用公共嵌入空间迁移视觉文本监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：缺两路贡献和时间模态的对照 |
| [PolyVoice v1](https://arxiv.org/html/2306.02982v1) | 2023-06-06 | 用无监督离散语音单位连接翻译与合成，并用 oracle units 分离误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 因子分责](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#语义声学细节与因子流如何分责) |
| [LLM-Blender v1](https://arxiv.org/html/2306.02561v1) | 2023-06-06 | 区分候选两两比较与有新答案空间的生成式融合，二者的评价与成本不同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 候选与选择](../../../../books/part-02-model/20-sampling.md#从候选集合到选择状态) |
| [TDQ v1](https://arxiv.org/html/2306.02316v1) | 2023-06-06 | 用采样时间索引生成 activation scale，而非每步读激活重测或为每步换权重；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) |
| [Tutel v2](https://arxiv.org/html/2206.03382v2) | 2023-06-06 | 重要修订：在既有可切换布局内扩展混合并行度与离线容量配置；[原 v1](https://arxiv.org/abs/2206.03382v1)，不重复评分 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Token Dispatch Contract](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)，[实际写后通过](../_sources/daily-20230607/TUTEL_PRE.md#实际写后通过) |
| [APA v1](https://arxiv.org/html/2306.02231v1) | 2023-06-06 | 用相对初始策略的目标 log-probability 直接回归，区分固定参照正则与旧策略可采样支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31；保留直接概率回归的对照，不采用归一化近似下的精确等价或通用替代结论 |
| [InstructZero v1](https://arxiv.org/html/2306.03082v1) | 2023-06-06 | 用辅助模型把连续搜索点生成成可读指令，再用下游 API 验证，不需目标模型梯度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 自动 Prompt 优化](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声) |
| [MHA Memorization Capacity v1](https://arxiv.org/pdf/2306.02010v1) | 2023-06-06 | 给定输入秩的单层记忆下界同时依赖 head 数与上下文，而非只看参数量；2 + 1 + 3 = 6 | 标准完成 | 仅报告：构造不固定总参数预算 |
| [Modular Transformers v1](https://arxiv.org/pdf/2306.02379v1) | 2023-06-06 | 用冻结教师的局部替代层一次训练、按 encoder/decoder 不同预算装配，而非每档单训；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 离线装配与 early exit](../../../../books/part-02-model/17-transformer-layer.md#dropoutprecision-与训练推理差异) |
| [SMC Steering v1](https://arxiv.org/html/2306.03081v1) | 2023-06-06 | 普通文本约束下区分后验采样与逐 token 合法/beam 最优化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 有限状态条件化](../../../../books/part-02-model/20-sampling.md#stateful-exact-conditioning-是有限状态约束的条件分支)及有限粒子分支 |
| [Extracting Reward Functions from Diffusion Models v1](https://arxiv.org/html/2306.01804v1) | 2023-06-06 | 比较高低行为分布来辨识相对奖励，替代先给定奖励再引导的路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所核模拟导航/控制不授权恢复绝对奖励或在线采用 |
| [Conditional Generation from Unconditional Diffusion v1](https://arxiv.org/pdf/2306.01900v1) | 2023-06-06 | 复用无条件去噪器中间表征建立额外条件读口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只增补有限条件接口例证，费用和混合路径未分离 |
| [VLM Adaptation Robustness v1](https://arxiv.org/pdf/2306.02080v1) | 2023-06-06 | 比较干净性能与跨模态自然扰动保持率，足以改变适配器验收指标；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 干净排名与故障切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#clean-ranking故障切片与可信度任务必须分账) |
| [ProTeCt v1](https://arxiv.org/pdf/2306.02240v1) | 2023-06-06 | 把同一分类器在祖先/树切面上的一致性用作独立任务 Gate；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 层级分类评价](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签) |
| [APET v1](https://arxiv.org/pdf/2306.02320v1) | 2023-06-06 | 在尺度与可训练预算变化下对比模块结构，而非把单个 PEFT 胜者当普遍排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：规模、任务与经验阈值绑定，不改通用 rank 或训练费用判断 |
| [Parallel Score Matching v1](https://arxiv.org/pdf/2306.02658v1) | 2023-06-06 | 分时域 score 网络使训练工作可独立调度，但采样仍串行；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 阶段专家后的资源分账](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹) |
| [Representational Strengths and Limitations of Transformers v1](https://arxiv.org/pdf/2306.02896v1) | 2023-06-06 | 用有限精度的稀疏平均任务隔离宽度与表示能力，不把序列长等同有效模型宽度；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 固定预算与读出](../../../../books/part-02-model/15-multi-head-attention.md#固定预算下怎样分配-head-数宽度与执行次数)，本稿保留精度乘积的定理限定 |
| [MAMO v2](https://arxiv.org/html/2210.04183v2#S4) | 2023-06-06 | 重要修订：同骨干主结果换用更高训练预算，增加具名比较行；不重复评分 | 深入完成 | 仅报告：不把版间数字变化归因于新目标，也不计作等算力 |
| [Discriminator Guidance v4](https://arxiv.org/html/2211.17091v4#S3.F5) | 2023-06-06 | 重要修订：Figure 5 由 precision/recall 换成 FID-10k/recall-10k，且改变扫描范围；不重复评分 | 深入完成 | 仅报告：只更新该图的解释，不改既有引导机制 |
| [Training Data Attribution for Diffusion Models v1](https://arxiv.org/html/2306.02174v1#S3) | 2023-06-06 | 事先编码重叠数据子集以识别需移除的成员，拆开同噪声消融生成与近似排名；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 反事实规约与匹配参照](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)，不作生产遗忘证据 |
| [Structured Pruning v2](https://arxiv.org/pdf/2304.02721v2#page=4) | 2023-06-06 | 重要修订：纠正长摘要的比较人口，并明确三档 batch 的理由；[v1](https://arxiv.org/pdf/2304.02721v1#page=4)，不重复评分 | 深入完成 | 仅报告：无新实测或剪枝机制，不推普适序列长度或 SLO |
| [Scan and Snap v2](https://arxiv.org/html/2305.16380v2#S5) | 2023-06-06 | 重要修订：单一 common token 严格衰减补上至少一个 distinct token 的前提；[v1](https://arxiv.org/pdf/2305.16380v1#page=6)，不重复评分 | 深入完成 | 仅报告：定理更正限单层合成分布，不重写 Attention 的通用训练机制 |
| [Unifying (Machine) Vision via Counterfactual World Modeling v1](https://arxiv.org/pdf/2306.01828v1) | 2023-06-06 | 不对称时序遮挡使少量后帧 patch 成为可干预的视觉读口；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 Next-observation generation](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#next-observation-generation) |
| [On Optimal Caching and Model Multiplexing for Large Model Inference v1](https://arxiv.org/pdf/2306.02003v1) | 2023-06-06 | 精确响应缓存按可避免的最小期望未命中代价择驻留，与模型路由共同决定成本；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GATEWAY` [Ch62 学习式路由](../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用) |
| [COMET v1](https://arxiv.org/pdf/2306.02824v1) | 2023-06-06 | 用有精确零分支的可微树学稀疏支持，另以早期置换探索选择；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-MOE` [Ch21 路由条件与打分几何](../../../../books/part-02-model/21-moe.md#路由条件与打分几何改变匹配依据) |
| [LUMEN v2](https://arxiv.org/pdf/2301.10448v2) | 2023-06-06 | 重要修订：重列在线 FLOPs 和驻留字节，实测活层与计时；[v1](https://arxiv.org/pdf/2301.10448v1)，不重复评分 | 深入完成 | 整合：`AGENT-RAG` [Ch76 Reranking 与 Context Packing](../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) |
| [An Evaluation of Memory Optimization Methods for Training Neural Networks v2](https://arxiv.org/pdf/2303.14633v2) | 2023-06-06 | 重要修订：新增固定设备/吞吐地板下的模型容量与固定任务的卡数/逐步租赁成本比较；[v1](https://arxiv.org/pdf/2303.14633v1)，不重复评分 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Training Memory Contract](../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值) |
| [Token-wise Decomposition of Autoregressive Language Model Hidden States for Analyzing Model Predictions v2](https://arxiv.org/pdf/2305.10614v2) | 2023-06-06 | 重要修订：补全末端归一化与输出投影的分项，对照数并非新增；[v1](https://arxiv.org/pdf/2305.10614v1)，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 重建与干预分验](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重建解释预测与干预效度分别验收) |
| [Training Priors Predict Text-To-Image Model Performance v1](https://arxiv.org/pdf/2306.01755v1) | 2023-06-06 | 区分主体–动词–客体的原向与逆向语料频数，改按方向与支持量验组合生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语料频数是实证代理，不能恢复训练因果 |
| [DVFO: Dynamic Voltage, Frequency Scaling and Workload Offloading for DNN Edge Inference v1](https://arxiv.org/pdf/2306.01811v1) | 2023-06-06 | 长稿重要扩展：在早期联合调频/卸载上补带宽及权重扫描，揭示端云延迟、能耗和准确率的局部取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同配置的组合方案证据，不外推到 LLM |
| [VisualGPTScore v1](https://arxiv.org/pdf/2306.01879v1) | 2023-06-06 | 拆开文本边缘先验与图像提供的额外证据，改变负例配平和盲基线；3 + 1 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Calibration 隐藏 Regime](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#calibration-必须寻找隐藏-regime) |
| [Provable Dynamic Fusion for Low-Quality Multimodal Data v1](https://arxiv.org/pdf/2306.02050v1) | 2023-06-06 | 动态融合的收益取决于权重与该模态误差的关系，而非仅能对输入变权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：二元界及人造退化，不移植为通用融合门控 |
| [Exploring the Optimal Choice for Generative Processes in Diffusion Models v1](https://arxiv.org/pdf/2306.02063v1) | 2023-06-06 | 按误差在反向过程中的发生时段区分随机采样的纠错机会；2 + 1 + 3 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 终点与逐步反馈](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标) |
| [Finding the SWEET Spot v1](https://arxiv.org/pdf/2306.02307v1) | 2023-06-06 | 共享早退前向、分派各段参数的梯度给一个出口；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 停止器训练与部署](../../../../books/part-02-model/17-transformer-layer.md#停止器需要训练与部署两份信息边界) |
| [Efficient GPT Model Pre-training using Tensor Train Matrix Representation v1](https://arxiv.org/pdf/2306.02697v1) | 2023-06-06 | 从头训练约束为张量列车的线性层，单独选择收缩及反向路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留实测反证，不用参数数批准训练省费 |
| [Benchmarking Middle-Trained Language Models for Neural Search v1](https://arxiv.org/pdf/2306.02867v1) | 2023-06-06 | 按微调负例和蒸馏协议重新比较检索中训，同域/跨域与稀疏/稠密不能合并；2 + 1 + 2 = 5 | 标准完成 | 仅报告：跨库实测和监督曲线未证明统一中训收益 |
| [On Scientific Debt in NLP v1](https://arxiv.org/pdf/2306.02870v1) | 2023-06-06 | 匹配旧预训练基线后，区分目标函数差异与数据/骨干/预算差异；3 + 1 + 2 = 6 | 标准完成 | 仅报告：保留具体 GLUE 和步数反证，不改通用预训路线 |
| [DecompX v1](https://arxiv.org/pdf/2306.02873v1) | 2023-06-06 | 将 token 分项穿过 FFN 和分类头，再以输入遮盖验指定类别读出；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 重建与干预分验](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重建解释预测与干预效度分别验收) |
| [SelfEvolve v1](https://arxiv.org/pdf/2306.02907v1) | 2023-06-06 | 普通编程题中把语法反馈和隐藏测试行为结果分开比较；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 重试与修订](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别) |
| [In-context Example Selection with Influences v2](https://arxiv.org/pdf/2302.11042v2) | 2023-06-06 | 重要修订：加入 LLaMA 与具名负选择对照，限制跨模型示例迁移；[v1](https://arxiv.org/pdf/2302.11042v1)，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 示例与顺序](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema)；确版人口反证留日报 |
| [Reduce, Reuse, Recycle v2](https://arxiv.org/pdf/2302.11552v2) | 2023-06-06 | 重要修订：主文反向索引和 (A7) 右侧 MSE 写法有更改，但 (A7) 左侧 KL 条件仍错、势梯度号未统一；[v1](https://arxiv.org/pdf/2302.11552v1)，不重复评分 | 深入完成 | 仅报告：只登记差额和残留冲突，不采用推导、配方或性能 |
| [TeAAL v5](https://arxiv.org/pdf/2304.07931v5) | 2023-06-06 | 重要修订：修正 SIGMA 输出时序 rank；§5 的 Einsum cascade 已见 v4，本次仅搬页；[v4](https://arxiv.org/pdf/2304.07931v4)，不重复评分 | 深入完成 | 仅报告：示例修正，不改编译器知识节点或重新认定结果 |

## 4. 证据与知识整合

### [SpQR v1](https://arxiv.org/html/2306.03078v1)

§3–4 用输出重建敏感度识别元素；[§4.2 图 3](https://arxiv.org/html/2306.03078v1#S4.F3)展示分组低比特值、量化 scale/zero 与 CSR 索引和 FP16 校正，原 GPU 路径仍保留离群位置在 dense 侧的码，两次乘法未融合。[§5 表 3](https://arxiv.org/html/2306.03078v1#S5)才是 LLaMA（较接近 FP16 的点为 4.63–4.71 有效 bit），表 6 是 Falcon。表 3 LLaMA-7B 3.94 bit 的 WikiText-2 PPL 5.87、FP16 5.68，不是同一近无损点。[表 10](https://arxiv.org/html/2306.03078v1#S5.T10)的单 A100、batch=1、空前缀生成 100 token 对照中，30B FP16/通用稀疏/作者优化为 19/8.8/22 tok/s；65B FP16 OOM 不是速度比。生成质量、并发 TTFT/SLO 未披露。建议在 `INFER-TENSORRT-LLM` [Ch49 量化粒度与校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)并列元素 CSR、整列保护和重标定后的纯 dense，核算有效 bit、索引与执行路径，不当作 TensorRT-LLM 原生支持。

### [OWQ v1](https://arxiv.org/html/2306.02272v1)

§3–4、[图 2](https://arxiv.org/html/2306.02272v1#S4.F2)以层输出重建的 Hessian 和量化误差代理选择完整输入列；高激活只是动机，不是唯一排序依据。剩余列另做范围处理，不能把全量收益归给列选择一个因素。[表 2](https://arxiv.org/html/2306.02272v1#S5.T2)中 LLaMA-7B WikiText-2 PPL 为 OPTQ 3b 18.07、OWQ 3.01b 6.65、OPTQ 4b 6.84；13B 则 OWQ 3.01b 5.65 不及 OPTQ 4b 5.34。[附录 B.3](https://arxiv.org/html/2306.02272v1#Sx2.SSx3)核有效位宽，[§5.4](https://arxiv.org/html/2306.02272v1#S5.SS4)核零填充低比特矩阵加 FP16 分支的执行：在单 A100、OPT-175B 上 OWQ 3.1b 对 3-bit OPTQ 的 kernel 延迟增加 3.79%，不是服务加速或与 SpQR 的头对头；端到端长度、并发和 SLO 未披露。建议与 SpQR 共用 Ch49 对照，保留较高位宽 dense 回退。

### [Video-LLaMA v1](https://arxiv.org/html/2306.02858v1)

§2、图 1 中视觉与音频串各自加入时序位置、用固定数量的 Q-Former 查询压缩并投影到冻结 LLM；音频连接器用视觉文本监督训练，是依赖预训练 ImageBind 的模态对齐，不是消除上游音频训练。§4–5 是定性样例及长视频、幻觉等限制，缺视觉单路/音频单路/乱序的受控消融和服务成本。作者[项目仓](https://github.com/DAMO-NLP-SG/Video-LLaMA)的 06-08 音频 checkpoint 不算本窗交付。[Ch23 专用编码器与连接器](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器)已有接口设计；保留为历史迁移原型，暂不把演示变成跨模态监督的书稿结论。

### [PolyVoice v1](https://arxiv.org/html/2306.02982v1)

[总览图 1](https://arxiv.org/html/2306.02982v1#S1.F1)及 §3 分开跨语语义单位翻译、单位到声学表示、时长预测分开。[§4.4.2 表 4](https://arxiv.org/html/2306.02982v1#S4.T4)英译西不使用西语转写是对非书写场景的代理，不是真实无书写语言验证；同表译出语音 ASR-BLEU 18.3，对照 oracle units 为 70.8，故全链失真不能归咎于解码器。[§5.3 表 7](https://arxiv.org/html/2306.02982v1#S5.T7) 去掉时长条件后 U2S WER 从 6.40 升至 31.93，仍属 ASR 代理而非人评或交互延迟。[Ch23 因子分责](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#语义声学细节与因子流如何分责)及[时长接口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#沿时间压缩还必须传递-duration)已经解释两条约束；若后续需加诊断例，选真值单位对照分离翻译和解码，不移植为非书写语种成绩。

### [LLM-Blender v1](https://arxiv.org/html/2306.02561v1)

§2–5 的 PairRanker 默认全对比较，随 N 二次增长；线性近似减少比较但引入顺序影响。GenFuser 再读 top-3 生成新答案，不是单纯选择。MixInstruct 表 2 的 GPT-Rank（越低越好）为最佳单一来源 3.90、排序 3.20、融合 3.01（分别读取对应行）；表 3 相关性不等独立人类效用。无等总预算单模型对照，也未披露整链延迟。[Ch20 候选与选择](../../../../books/part-02-model/20-sampling.md#从候选集合到选择状态)和[生成、筛选与选择预算](../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算)已有比较图、顺序、相关性和费用边界；以本论文作历史例，不把融合收益记为排序器本身的收益。

### [TDQ v1](https://arxiv.org/html/2306.02316v1)

§3–4 以 diffusion timestep 驱动各层激活量化间隔，不是在线扫描 activation 后做 min/max；量化的不是 LDM 的 VAE，PTQ 的 LDM 也未量化注意力矩阵激活。[§5.1 表 1](https://arxiv.org/html/2306.02316v1#S5.T1)同 CIFAR-10/DDIM/W4A4 的 LSQ QAT FID 7.30，接 TDQ 后 4.80；[表 2](https://arxiv.org/html/2306.02316v1#S5.T2)同 CIFAR-10/DDIM/W8A6 的 PTQ4DM 22.43、TDQ 5.71、FP 5.59。限作者的两个模型/数据集、量化位形；QAT 与 PTQ 采样步数不同，QAT 还选取 checkpoint；未见整数 kernel 端到端时延或通用大模型质量证据。建议 `INFER-TENSORRT-LLM` [Ch49 从表示到执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)下的扩散补偿附近区分“变更量化 scale”与“修正低精度预测轨迹”，明确加入每步 scale 的生成/读取费用。

### [Tutel v2](https://arxiv.org/html/2206.03382v2)

[v1 §3.2–3.4](https://arxiv.org/html/2206.03382v1)已有同一参数布局下的 EP+DP / EP+MP 切换、在线容量分桶试配和 2DH All-to-All。v2 [表 4 及随后的 §3.1](https://arxiv.org/html/2206.03382v2#S3.T4) 在本地计算等价的假设下比较通信，保留 DP 与 EP+DP+MP 两族，并允许端点之间的并行度；[§3.3](https://arxiv.org/html/2206.03382v2#S3.SS3)以预建容量区间字典联合选择并行度、流水深度和 All-to-All 算法。[§5.1.1 图 12](https://arxiv.org/html/2206.03382v2#S5.F12) 显示最优配置随容量和模型形状变化；保留论文内 16 experts / 64 GPU 配置，不从互不一致的测试文字推断节点拓扑。旧版已有 2DH 和 Fairseq 对照，不视为 v2 新收益，也不外推到在线单 token 服务。`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Dispatch Contract](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)已整合中间并行度及容量分档联合预调，限同一常驻分片与本步已接纳的 token 分配；上限改变接纳集合时属于语义变更。通信量模型、试配开销和整步测量分开，[独立 POST 通过](../_sources/daily-20230607/TUTEL_PRE.md#实际写后通过)。

### [APA v1](https://arxiv.org/html/2306.02231v1)

§3.3 式 (8)–(9) 的目标是初始策略的 log-probability 加上由旧策略估计的 advantage／正则系数；旧策略还决定样本的状态—动作占用，不充当 KL 锚或 PPO 式当前／旧策略比率。定理只讨论可表示目标与旧策略采样支持，且 [附录 E](https://arxiv.org/html/2306.02231v1#A5) 把残差置零时省略了归一项：将式 (3) 的归一目标代回式 (8)，残差为 `−log Z(s)`。因此不能把 `Z(s)≈1` 视作 `Z(s)=1`，也不从概率下界、有界优势与 Lipschitz 等条件下的样本界推出 GAE 噪声下的迭代收敛。§4 图 1 的 Pythia 125M／1B／6B 对照为 3 个种子、只更新末两层、每轮 64 条响应与 2 个 epoch，使用同类奖励模型读数；6B 组 PPO 的 KL 略优，附录 D.3 直接离线使用未奏效。仍付 rollout、critic、奖励与回归成本，未作等墙钟或独立人评验收。

独立核对 `TRAIN-RLHF` [Ch31 的概率残差与支持](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径)和 Ch32 的 ratio／advantage 更新。Ch31 已将 reference、目标、实际 behavior、归一状态与可用支持分开；APA 的具体回归仍是不同实现，但现有证据没有改变本章的长期设计选择。保留这个反例和精确边界在日报，不修改 Books。

### [InstructZero v1](https://arxiv.org/html/2306.03082v1)

§3–4 用连续低维点驱动 Vicuna 生成离散指令，目标 ChatGPT API 的验证准确率回给贝叶斯搜索；目标只收文本。32 个任务上用任务内 5 个 exemplars、20 个验证样本，候选每批 25，最终报告持出样本；Uniform 与方法用相同模型及相同采样数，APE 的辅助模型不同，不是单因素对照。图 4 简单任务可打平，表 1 例如 formality 仅 0.59→0.63（人工对照），不能用大分差代表全部。成本含辅助生成、API 上每候选验证、搜索与重验；未给等美元、API 迁移或跨任务泛化。[Ch74 自动优化](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声)已有连续提案、离散还原、目标测试和成本的分工，不另写一个机制。

### [MHA Memorization Capacity v1](https://arxiv.org/pdf/2306.02010v1)

§4 定理 1、引理 1 在 `n<d`、`d_e=d_h=d`、value head 维度为 1、每例 context 满行秩及 query 集 Kruskal 秩至少为 `n` 时，给单层拟合任意标注的 `H(n-1)+1` 存在性下界；§4.2 命题 1 的匹配上界是共享 context 下的特征矩阵秩，不是任意架构上界。§5.1 表 1 用 2,000 张图、5,000 次 query 子集抽查，初始共同 CLS 未通过，混合后通过是抽样诊断，不是普遍证明。§5.2 图 2 固定 `d=64` 在合成数据分别扫 `H`、`n`，附录 E.1 非共享 context 下对 `n` 的线性趋势减弱。增 head 时参数量随 `H` 变动；没有固定总宽度的配置建议、泛化或训练成本保证。与 Ch15 固定预算对照并读，作为定理边界保留在日报。

### [Modular Transformers v1](https://arxiv.org/pdf/2306.02379v1)

§3 冻结教师 stack，以多粒度单层模块替代连续层组，随机/课程装配训练并蒸馏中间表示与注意力；部署前按大小或延迟目标选固定组装。§4 表 2 在 T5-large 同 24–6 层数下，WMT BLEU 与 KD 同为 30.3，CNN/DM ROUGE-L 39.25 vs 38.94；图 2 的 T5-base/CNN-DM 跨六档比较，KD 逐档训练。图 3 的启发式在低压缩接近穷举，在激进压缩仍有差额；表 3 的单项消融不是所有贡献正交。训练覆盖多个组装、储存教师与模块、每套重新评测均计费；推理计时硬件、输入输出长度/并发/SLO 未充分披露，保留质量对照，不采用本文速度倍数作部署预期。已将“部署前蒸馏重组固定 stack，不同于按输入早退或逐档从头蒸馏”融入 `MODEL-TRANSFORMER-LAYER` [Ch17 训练/推理差异](../../../../books/part-02-model/17-transformer-layer.md#dropoutprecision-与训练推理差异)，保留逐装配验收、版本身份与原 stack 回退；独立写后通过。

### [SMC Steering v1](https://arxiv.org/html/2306.03081v1)

只核普通文本。§2.1–2.2 区分目标条件分布、局部 mask 与最可能序列，§3 用权重和重采样调整候选路径、共享 prefix/KV trie 复用已见状态。[图 4](https://arxiv.org/html/2306.03081v1#S3.F4)只比较同一普通语句条件目标下的两个 proposal：限定一句终止、扩展因子 3、10 次重复，变粒子数时多提示提案的平均 log-Z 估计更好；是估计与方差对照，不是有限粒子精确后验、语义正确率或等前向预算的 beam 测试。更多 proposal 前向、KV 驻留与无放回重采样均付费；吞吐/尾延迟未披露。Ch20 已分开合法性与整串条件化，并在同章 Power-SMC 段按 prefix/KV/权重/终止状态核算有限粒子，故不另加历史同机制。

### [Extracting Reward Functions from Diffusion Models v1](https://arxiv.org/html/2306.01804v1)

只核普通模拟导航与控制。[定理 4.1](https://arxiv.org/html/2306.01804v1#S4.SS1)在共享初值与布朗路径、同连续有界噪声系数、Lipschitz 漂移下约束两条耦合去噪路径的匹配；§4.2–4.3 理想 score 可积时只能辨识相对标势，空间常数不由梯度确定，拟合模型的向量场则未必可积。§5.1 图 3 与附录 E 的 4 个迷宫、8 目标、5 seeds，以平滑后峰值落一格内为条件，命中 78.12%；不是每步外部奖励已经恢复。[§5.2 表 1](https://arxiv.org/html/2306.01804v1#S5.T1)的 D4RL 三环境平均 27.75（不引导）/27.84（判别器）/32.36（相对奖励），提升随环境不同，原论文 P40 上还需训练扩散器/奖励模型并跑各 512 条评估轨迹，未见真机对照或相同端到端预算。只报告，不把两种行为分布的差异当人类偏好、绝对任务奖励或已验闭环。

### [Conditional Generation from Unconditional Diffusion v1](https://arxiv.org/pdf/2306.01900v1)

§4 划分固定去噪器上的 feature guidance、条件微调及拒绝采样；验证在 §5 而非方法节。§5.1 表 1 为 CelebA-64 属性、每属性 50 正/50 负，比较 D2C、DiffAE 与 clean-image classifier，不能假定 backbone/拒绝开销相同。§5.2 表 2 用 FFHQ 去噪器、20 对监督及 500 张 CelebA-Mask 测试，由独立分割模型打分；mIoU/FID 为 DDIM-I 0.28/106.90、DiffAE 0.23/87.68、本文 0.31/74.74。步数、后验与推断费用须分开。§5.3 表 3 另做条件微调和拒绝过滤，Tiny-ImageNet 上合成数据训 ResNet-18 得 45.09%，真数据 52.24%，不归因于冻结特征一种因素。与 Ch24 冻结先验仍需实际求 guidance 的段落相比只增一个受限实现例，标注、读特征/反传及失败重采样未给等端到端预算，故只报告。

### [VLM Adaptation Robustness v1](https://arxiv.org/pdf/2306.02080v1)

PDF §4.2 定义 RR 为扰动分数/各模型自己的干净分数；§5 两类 CLIP 文本解码骨干和四任务，§6.1 表 2 是按扰动族聚合，不是跨模态等强度。表 2 的 CLIP-BART / GQA 文本组，Full FT 与 Single Adapter 干净 55.04/54.14、RR 66.92%/67.47%；乘回分母的聚合扰动分约 36.83/36.53，相对序和绝对序可以不同（不是显著性声明）。§6.3 图 4/5 的数据子集/提示长/参数变化不保证 RR 单调，且不是等计算；受测合成扰动、可改变问题含义的样本和低干净分的空格都不代表自然事故率或零分。Ch66 已分账 clean、故障切片、适配器与阈值；本例只作分母说明，不建议新增书稿。

### [ProTeCt v1](https://arxiv.org/pdf/2306.02240v1)

§3.3 式 (8)–(9) 的目标是初始策略的 log-probability 加上由旧策略估计的 advantage／正则系数；旧策略还决定样本的状态—动作占用，不充当 KL 锚或 PPO 式当前／旧策略比率。定理只讨论可表示目标与旧策略采样支持，且 [附录 E](https://arxiv.org/html/2306.02231v1#A5) 把残差置零时省略了归一项：将式 (3) 的归一目标代回式 (8)，残差为 `−log Z(s)`。因此不能把 `Z(s)≈1` 视作 `Z(s)=1`，也不从概率下界、有界优势与 Lipschitz 等条件下的样本界推出 GAE 噪声下的迭代收敛。§4 图 1 的 Pythia 125M／1B／6B 对照为 3 个种子、只更新末两层、每轮 64 条响应与 2 个 epoch，使用同类奖励模型读数；6B 组 PPO 的 KL 略优，附录 D.3 直接离线使用未奏效。仍付 rollout、critic、奖励与回归成本，未作等墙钟或独立人评验收。

独立核对 `TRAIN-RLHF` [Ch31 的概率残差与支持](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径)和 Ch32 的 ratio／advantage 更新。Ch31 已将 reference、目标、实际 behavior、归一状态与可用支持分开；APA 的具体回归仍是不同实现，但现有证据没有改变本章的长期设计选择。保留这个反例和精确边界在日报，不修改 Books。

### [APET v1](https://arxiv.org/pdf/2306.02320v1)

§4.1–4.2 图 3 用 T5 Small/Base/XXL、BERT Small/Base/Large 的 11 项任务，代表方法 3 seeds；§5.1、图 4 指定冻结底座上的可训增量权重，在其上做相邻/离散二值掩码，而非解冻原权重的任意子集。§5.2 图 5 才把 APET 与 Prompt、BitFit、LoRA、Adapter 分组按可训参数数目匹配，不是所有方法同预算，更非同算力。T5-XXL 所测平均差距缩小，较小底座仍依赖结构；§5.3 图 7 的两个参照是随机猜测和 full FT，极低可训预算下大模型也可跌回随机。掩码选择、实际增量结构、前反向和额外搜索均要付费；已有 Ch30 更新空间与完整 step 区分，本例不支持普适阈值或任意替换，只报告。

### [Parallel Score Matching v1](https://arxiv.org/pdf/2306.02658v1)

§3 把独立噪声时间区间分配不同 U-Net，独立训练后由同一条采样轨迹依次消费；区间边界与求解器共同定义产物。§4.2 表 3 的 CIFAR-10 同 800k 名义总更新，SA-DPM 1×72h、3.13 bits/dim，TPSM0 2×36h、3.12，墙钟与 GPU 小时不等；表 4 的 TPSM2 100×4.5h 不能称更省算，同一表的 10 段在 CelebA 2.07 不及共享网络 2.06。§5、附录 B 表 10 的 CIFAR-10 SDE 生成 38.3s vs TPSM0 38.5s，DPSM 95.2s；ODE/likelihood 是另一列，推理硬件型号、服务负载和 SLO 未披露。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 训练路径与反向主干](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)已区分区间专家的训练分工与反向状态的串行依赖，分报墙钟、GPU·h、多模型驻留及共享模型回退；独立写后通过，不外推采样提速。

### [Representational Strengths and Limitations of Transformers v1](https://arxiv.org/pdf/2306.02896v1)

§3 令输入直接带待取的 `q` 个地址，在指定数据族做逐位置稀疏平均。定理 2 的单个 self-attention 构造需要足够的宽度（随 `d' + q log N`）和 `p` 精度；定理 4 固定单层单头、`N≥2q+1` 且要求统一 `1/(2q)` 近似，排除太小的 `m·p`，不是任何精度、任何深模型上的纯宽度下界。图 2 的 `q=3` 只示训练后的合成路由相似；§3.1 的无限精度构造另有条件，不能当作低精度实现或训练/运行费用。Ch15 固定预算段之前已说明显式地址、单头可做普通稀疏平均、位置编码和执行预算分别验收；定理细界留本报告，不写成生产模型所需 head 数。

### [MAMO v2](https://arxiv.org/html/2210.04183v2#S4)

同期 Replace #863。[父版 §3–4](https://arxiv.org/html/2210.04183v1#S3) 已有无掩码 EMA 表征、图像及语言显式重建，v2 不是三项新目标。v1 表 1 与 v2 表 2 的 MSCOCO 5k 文本检索 R@1 为 77.1→79.1，但 BERT-base/ViT-B/16 的预训练从 30 epochs、batch 1,536、16 张 A100 改为 40 epochs、batch 2,048、32 张 A100。表新增如 VLMo、METER-Swin、MaskVLM 的比较行；不能由这两份摘要或表格识别多出的增益来自目标、数据还是训练资源。保留主结果修订及费用变化，不在 Ch23 重写既有隐式/显式目标分工。

### [Discriminator Guidance v4](https://arxiv.org/html/2211.17091v4#S3.F5)

同期 Replace #906。直接打开并核对两个实际矢量图：[v3 Figure 5](https://arxiv.org/html/2211.17091v3#S3.F5)画的是 precision、recall 对 guidance scale 的变化（0 到 5），v4 图改为分别标注 FID-10k 与 recall-10k（0 到 3），不能视为同图改字或把旧 precision 读成质量 FID。v4 的 FID 在中间强度较低，但较强时变差；受测范围内 recall 仍上升。该图不是主结果表的 FID 读口，不从不同样本数量或不同尺度扫描倒推改进，也不构成引导强度的通用最优阈值。冻结分数模型后另训判别器并在采样时计算引导仍有费用；仅留图表解释更正。

### [Training Data Attribution for Diffusion Models v1](https://arxiv.org/html/2306.02174v1#S3)

同期 Cross #684，[同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.02174) 为 `arxiv.content` / `findable`，登记 06-06 01:26:42Z，与同期榜同一公告窗。§2.2–2.4 用预编码的重叠子集训练多份降噪器，比较时排除见过目标样本的成员，并复用同一采样随机量。§3.1 图 2 的 7 模型、3,000 次 MNIST 类别实验，移除目标类使输出类别改变约 93%，移除其他类仍约 43%，其中可能有 ensemble 缩小的混杂。§3.3 图 5 的 Jacobian 打分近似的是这份 ensemble 的子模型消融，不是等预算的原模型删数重训；各数据集的样本、反事实数与基线也不同。§4.1 的 10～50 倍是可能的训练和采样额外费用，非服务实测。Ch27 已解释归因目标、干预、匹配反事实和费用；该例不把不见样本扩大为全分布或部署遗忘证明。

### [Structured Pruning v2](https://arxiv.org/pdf/2304.02721v2#page=4)

同期 Replace #1035。逐版核第 4 页 §3 的短/长摘要对照：v1 错把 XSUM 写在两边，v2 将长摘要侧改为 QIWS 与 CNN/DailyMail。附录 Tables 13–15 的各任务指标和相对变化关键行未变；例如 XSUM large 相对 small 的 ROUGE-2 提升 47.36%，CNN/DailyMail 为 20.51%。两版 Table 2 表题仍写 XSUM，却与附录 Table 14 的 CNN/DailyMail 质量行逐值同，不能用 Table 2 表题给测时另定人口。原有 A10、最大输入 1024／输出 256、batch 1/8/16 未变，v2 只说明选择三档的动机；Table 10 的 1/1 层组合虽快，却同时有 26.68% ROUGE-2 损失。本次不宣称新增实测、同 SLO 或新剪枝机制。

### [Scan and Snap v2](https://arxiv.org/html/2305.16380v2#S5)

同期 Replace #1124。实读[父版 §5/Theorem 2(b)](https://arxiv.org/pdf/2305.16380v1#page=6)与两版附录 C（PDF 页 27–28）：父版定理陈述只要求单个 common token，父版证明本身已调用另一个 distinct token 贡献正归一分量；v2 将该前提写入陈述。在单层、作者指定的合成数据模型及长上下文极限下，缺该前提时证明中的归一分量可以等于 1，不再支持共同 token 的 logit 导数必然严格小于零。这是适用条件的更正，不是新路由机制，也不推广到真实深层语言模型、任意上下文或具体剪枝策略。

### [Unifying (Machine) Vision via Counterfactual World Modeling v1](https://arxiv.org/pdf/2306.01828v1)

New #57，§2/Figs. 2–3 与 App. A.3：TMP 用完整前帧和极少后帧 patch（主文约 1% 可见）训练短时补全。§3.1/Fig. 5 固定已知后帧 patch，在前帧加外观示踪扰动，比较两次补全的差值估计光流或遮挡；DAVIS 图示没有真值光流，不是与专用估计器的等条件排名。§3.2/Figs. 6–7 则保持前帧，把一个 patch 放到假设的后帧新位置，再从补全后的光流读取共动；拥挤时会带动邻物体，多解时可能模糊，多点约束仍是探针。要付补全和光流读出成本；不当实物动作、长期状态或控制证据。Ch25 已在同场景干预验收后补这两种探针机制，实际写后通过见 §5。

### [On Optimal Caching and Model Multiplexing for Large Model Inference v1](https://arxiv.org/pdf/2306.02003v1)

New #149，§§2/4：固定有限请求分布、等槽位精确请求/响应缓存，命中视为零成本且不再产生代价观测。驻留价值按频率乘给定请求的最小期望未命中成本，路由器变了就不能沿用固定大模型的代价；这是完整答案复用，不是 prefix/KV cache。§5.2/Table 1 在 LAMBADA、OPT-1.3B/13B 的 FLOPs 成本实验中，小模型错了会回退；`α=0.8`、表列 80% selector 下 LEC+selector `4.76` 仍高于同表 LEC+cascade `4.09`（累计成本乘 `10³` 的表值）。Table 2 的 OpenAssistant / FastChat-T5-3B、Vicuna-13B 用各路径延迟作累计代价，不能写作服务尾延迟；并发、尾部 SLO 不适用，精度/硬件/服务批量未披露。只采用合资格命中与未命中机会成本耦合，不能省路由、淘汰、核验、重试和排队验收。Ch62 已在 AutoMix 与 Cache & Distil 之间整合，实际写后通过见 §5。

### [COMET v1](https://arxiv.org/pdf/2306.02824v1)

New #535，§3/Prop. 3.1 与 §4.3：区别平坦 Top-k，smooth-step 树可令未达子树的概率精确为零。每棵树落到单叶，且共享的叶到专家置换也硬化后，`k` 棵树才保证至多 `k` 个不同专家；树可选择同一专家，并非恰好 `k`。软门控或软置换阶段均无此保证。§4.4/Table 1 的 200k MovieLens、16 experts、100 种初始化上，同 gate 加局部搜索的 COMET 误差改善很小，也能改善 Hash/Top-k，不把成果全归树。§5.2/Table 4 的等 66M 有效参数 BERT 蒸馏在 SST-2 上 93.0 对 MoEBERT 93.2；App. D/Table 6 的 Books 推理每样本 FLOPs 为 COMET 326K、Top-k 402K、DSelect-k 214K，不是训练或 wall-clock，不能签更快 dispatch。Ch21 已补两类硬化和实际执行的区别，实际写后通过见 §5。

### [LUMEN v2](https://arxiv.org/pdf/2301.10448v2)

Replace #938，对比 [v1](https://arxiv.org/pdf/2301.10448v1) §§2.3/3 与 v2 Fig. 2/§3.1、Table 1 / App. A–B。混合 reader v1 已有：主实验的 memory encoder 冻结，检索后加载逐 token passage 表示而非检索 key embedding；问题编码分别拼接到每个 passage，再过活 encoder。v2 以每层 FLOPs、每 token 字节列账，内存表示由旧式 `corpus × n_p × d` 改为 `corpus × 2n_p × d` 字节；随活层比例变化的是在线 encoder 项，不会去掉驻留或 decoder cross-attention。Figs. 11–12 新增 LUMEN-XXL 按活层比例的逐样本时延及 Natural Questions EM–时间对照；推理用 MQA 的 T5，正文主结果不是该 MQA checkpoint，单样本时间不作并发/尾部 SLO，也不含全流程在库更新。Ch76 已在 LAIT 重排段后补生成 reader 的成本取舍，实际写后通过见 §5。

### [An Evaluation of Memory Optimization Methods for Training Neural Networks v2](https://arxiv.org/pdf/2303.14633v2)

Replace #1019。[v1](https://arxiv.org/pdf/2303.14633v1) 已按最大吞吐测显存优化并以 Papaya 预测；其 Fig. 11 已有单机 1/2/4/8 V100 的 BERT-Large/Swin-Large 对照，v2 Fig. 6 重列不算新增。v2 §3 与 §4.2/Fig. 2 在单 V100、固定 batch（BERT 24、ResNet 64）按深宽扫「达到最低吞吐的最大模型」；该容量/吞吐扫描是选档方法，未证明固定质量。§4.4/Fig. 7 另以 GPT 6.7B 和同一张量并行设置，在单 GCP A2 节点内比较 A100 档逐步时间与估算租赁成本。普通 checkpointing 可装进 4 张 A100、却比 8 张 A100 的无该优化基线每步更贵。单步估计不等训练到同一质量的总成本、跨节点扩展或任意租价，Ch36 已补可行硬件档位的比较口径，实际写后通过见 §5。

### [Token-wise Decomposition of Autoregressive Language Model Hidden States for Analyzing Model Predictions v2](https://arxiv.org/pdf/2305.10614v2)

Replace #1091。对比 [v1](https://arxiv.org/pdf/2305.10614v1) 与 v2 §2 Eq. (4)、§3.1 Eqs. (6)–(7)/(16)–(17)：v1 把末层残差分项直接送词表矩阵；v2 显式先按同一次完整前向的尺度做末端 layer norm，把归一化偏置并入 bias 项再投影，并补出块内分项的归一化与 FFN 写法。这使重建对象与真实 logits 对齐，不让减去某项后的 `ΔLP`（§3.2）等同删 token 重跑（原 attention 和归一化上下文会变）。两版 §6 都描述随机词/最近同 POS，Tables 2–3 数值一致；CoNLL-2012 的 personal pronoun `26.55 vs 36.80` 和 possessive pronoun `23.29 vs 36.45` 都低于最近同 POS 基线，非 v2 新试验。Ch66 已明确把重建、解释预测和真实任务干预分开，保留修订在日报，不重写书稿。

### [Training Priors Predict Text-To-Image Model Performance v1](https://arxiv.org/pdf/2306.01755v1)

New #13。§3 从 LAION caption 解析 SVO 三元组，反向 OVS 与单词位置频数分开；用 Stable Diffusion 2.1、每种关系一条 prompt/一个样本和人评对照。§4 Table 1 原向频数正相关；Table 3 双向都有数据的 default 子集是 `SVO +0.25`、`OVS −0.40` 的回归系数，反向子集效应较弱；Table 2 原向未见时 OVS 的负效应不显著。语料解析频数与可画性筛选都不是实际训练 exposure 的干预，不能证明抽象组合机制缺失。仅报告按角色方向和训练支持分桶的局部反证，不改训练配方。

### [DVFO: Dynamic Voltage, Frequency Scaling and Workload Offloading for DNN Edge Inference v1](https://arxiv.org/pdf/2306.01811v1)

New #45 是同家族长稿的重要扩展，不是 DVFO 机制首公开。ACM 的 [IPSN 双页海报](https://ziyangzhang96.github.io/assets/pdf/DVFO_IPSN.pdf#page=2)（[出版元数据](https://api.crossref.org/works/10.1145/3583120.3589819)，2023-05-09）已有 CPU/GPU/内存联合调频、部分特征图卸载、Xavier NX 上的频率曲线及 5 Mbps 初步比较。六月 arXiv v1 §§IV、VI-B–E 使用端侧 Xavier NX、云侧 RTX 3080、batch 1，Fig. 7–8 分报端到端时延、端侧能耗与准确率；不将与海报重叠的固定 5 Mbps 结果作新增。实际新增边界是 Fig. 9 的 0.5–4 Mbps：端云组合的时延优势随链路改变，在作者扫点中低带宽侧更明显；Fig. 10 的 EfficientNet-B0 扫 `λ`，权重过低对应准确率退步、过高能耗上升。Fig. 11 的 `η` 区分能耗/时延目标，但正文同一句把时延写成既下降又上升，不采用具体百分数。特征选取、量化/压缩、分流和多频率控制是组合比较，不能单独归因；仍要计入 §VI-E 的训练和运行开销。按 [ROADMAP Edge](../../../../ROADMAP.md#边缘--端侧-aiedge--on-device-ai) 纳入这个局部选档证据，不换算为 LLM 解码、队列或线上 SLO，也不写 Books。

### [VisualGPTScore v1](https://arxiv.org/pdf/2306.01879v1)

New #80。§§4–5 将条件字幕概率和文本边缘概率分项。Table 2(a) 不读图的模型能对一些打乱词序的负例得高分；(b) 的 Winoground/EqBen 文本角色成对互换，成对 Text Score 要求每张图都要各自选对字幕，不含由字幕选图；不随图变的排序不能满足同组互换的严格条件。作者将条件分改为 PMI 式分后 Winoground 27.0→33.0、EqBen 9.6→19.8（表中 Text Score），不代表所有检索指标更优。用少量空噪声图估计文本边缘需额外前向，§7 明确只是近似；训练先验也可能是合法信号。Ch66 已补配平组和盲基线，不将近似分数当通用无偏指标，实际写后通过见 §5。

### [Provable Dynamic Fusion for Low-Quality Multimodal Data v1](https://arxiv.org/pdf/2306.02050v1)

New #172。§3 Theorems 1–2 对二元 late-fusion 的泛化误差上界分出模态损失、复杂度与权重/损失协方差；当平均权重匹配静态权重、各模态权重与其损失不正相关，并在该设置比较损失与复杂度时，动态界才不松。不是每例都更好或实际风险必然下降。§5 Table 1 的 NYU Depth V2 人造高斯退化显示 QMF 在高噪声时获益（方差 10 的平均准确率 55.60 对 TMC 53.36），无噪声则 70.09 对 71.06。§6 的质量/置信 proxy 本身不可靠时不能继承理论条件；只报告归因与正反对照，不移植到开放生成。

### [Exploring the Optimal Choice for Generative Processes in Diffusion Models v1](https://arxiv.org/pdf/2306.02063v1)

New #178。§3 Prop. 3.2 展开小 score 扰动的终点 KL；Props. 3.4–3.5 在 Assumptions 3.1/3.3 的 VP 设定、强凸势及常数扩散系数下，对早段注入与临近干净终点注入分开。较强随机性可在指定早段扰动后衰减影响，强扩散在受测反例中会放大末段失配；上界不是普遍变坏的证明。§4 的二维混合、Swiss roll 和小网络 MNIST 对照是有限补证；Fig. 5 还通过训练 loss 权重改变 score 质量，非同 checkpoint 的任意采样器排名。Ch24 已补误差注入时刻的边界：有可核参考时定点做分段扰动，否则检验结果对各段的敏感性；仍需比较离散求值和最终质量。实际写后通过见 §5。

### [Finding the SWEET Spot v1](https://arxiv.org/pdf/2306.02307v1)

New #295。§4.1 切断深分类头越过前一个出口的 loss 梯度，但前向仍共享；§3 的梯度余弦只是干扰线索，正反证来自同任务的训练对照。Table 1 受测低数据 BERTBASE 的平均首出口从 Early-Exit 57.3 到 SWEET 60.9，末出口 78.7→77.4；§4.2/Fig. 5 横轴以经过层数作为计算代理，省不了真实队列、各档批处理与门控的代价。§8 的较多数据情形不能沿用该工作点；与前稿离线装配不同，Ch17 已整合早退的反向参数责任，实际写后通过见 §5。

### [Efficient GPT Model Pre-training using Tensor Train Matrix Representation v1](https://arxiv.org/pdf/2306.02697v1)

New #484。§§3–5 从头在 TTM 参数族内训练，限制因子形状/秩，不把它说成对既有 dense GPT 权重的无损压缩；逐核收缩与反向选择会改驻留。Tables 2–3 的单层测试中，Einsum 前向由自动求导改为作者 Full Matrix 反向，报内存 `1008→192`、耗时 `23.6→17.5 ms`；同表单位印为 `Mb`，不擅自换算，该数字不是全训练吞吐。Table 1 的 rank-16 全模型峰值仍 `48.7 GB`、dense `48.37 GB`；Table 4 的 Wikitext-103 同域 GPT-2 small perplexity `17.55` 对 TTM-64 `18.08`，更低 rank 还有退步。§8 未证 few-shot 与通用训练费，报告取舍而不写固定收益进书。

### [Benchmarking Middle-Trained Language Models for Neural Search v1](https://arxiv.org/pdf/2306.02867v1)

New #556。§§2–3/Tables 1–5 对同一微调格里的相同教师和负例来源比较 BERT、简单同域中训及公开检索专用中训；不同格有无蒸馏和负例数不同。Table 4 的蒸馏/32 negatives 在 MS MARCO dense MRR@10 中 RetroMAE-MS 39.2、BERT 37.4，但该表的 SPLADE 在 BEIR 平均 40.6 对 45.7（受文档截断配置限制），不能把 dense 同域上升转记为 sparse 跨域收益。中训 checkpoint 的语料暴露/架构不完全等量，不能独归某个目标。仅报告这组检索器与监督工作点，不外推到所有 RAG reader。

### [On Scientific Debt in NLP v1](https://arxiv.org/pdf/2306.02870v1)

New #559，§3/Tables 1–2 重跑较可比的预训练，复用训练数据、骨干设计基准、微调与步数，而改比较目标和方向。1M steps 的 GLUE 平均 BERT 重跑 78.0、现代化双向 ELMo variant 76.8，明显小于跨原论文 BERT 79.1、BiLSTM+ELMo 70.3 的差，但 variant 不是原模型只改一个开关。200k steps 时单向 74.3 对 BERT 74.8；L2R+R2L 两模型集成 75.9，不是同部署成本。保留对比口径的反证与规模限制，§7 未覆盖新一代模型，不改预训练默认方案。

### [DecompX v1](https://arxiv.org/pdf/2306.02873v1)

New #561，§3 保持 token 向量分项贯穿 attention、FFN、归一化及分类头，并把 bias 与词贡献分账；通过指定类别读出避免把任意类别的贡献冒充当前决策。§4/Table 1 在 SST2 的高重要词遮盖 AOPC 为 0.627、集成梯度 0.340；删除低重要词后的预测保持是另一读数，均是不同遮盖比例上的平均，不是无扰动因果证明。§5 的拆件用 norm 聚合、不能扰动特殊 token，也限制了与完整分类头的直接比较。不同于 #1091 的自回归 next-token logits；[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重建解释预测与干预效度分别验收)已分别验 activation 重建、输出扰动与任务干预，特定归因方法只留报告。

### [SelfEvolve v1](https://arxiv.org/pdf/2306.02907v1)

New #575，仅一般数据科学编程。§4.2/Table 1 的 DS-1000 greedy pass@1：ChatGPT 49.30，作者去 refinement 50.60、加入语法类反馈 57.10。执行信号只说明特定运行问题；独立测试通过才是此题的行为读数，额外轮次也付调用与执行成本，没有等总费的归因或生产语义授权。§5 的生成知识和手写提示有任务依赖。[Ch80](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别)已要求分开诊断、重试、修订与候选选择；只收普通测试证据，不记录越权、攻防或自动部署方法。

### [In-context Example Selection with Influences v2](https://arxiv.org/pdf/2302.11042v2)

Replace #980。[v1](https://arxiv.org/pdf/2302.11042v1) 已比较正负 influence 分位；v2 §3.2/Table 2 加 LLaMA 的负选择 baseline，§4.2/Fig. 3 新比跨家族重叠。固定示例池和 validation 协议估计的影响不移植为跨模型标签；如 Table 2 LLaMA-13B OpenBookQA random 35.70，负 influence 22.90，而 PIQA 的相应绝对差很小。v1 的 `22.2` 是 OPT-30B/WSC 分位差，v2 的 `16.3` 是 LLaMA-13B/OpenBookQA，非一项性能降幅；v2 引言写 8 模型而 Table 5/§4.2 可辨 7，不补未知人口。代价是开发集上的多组示例调用；Ch74 已要求将示例集合、排列、任务人口及独立测试分开，留确版反证不写新机制。

### [Reduce, Reuse, Recycle v2](https://arxiv.org/pdf/2302.11552v2)

Replace #981。[v1](https://arxiv.org/pdf/2302.11552v1) 已有多模型组成与对中间密度采样；v2 §2.1 把反向条件索引写为 `q(x_{t-1} | x_t)`。[v2 PDF p12 附录 B](https://arxiv.org/pdf/2302.11552v2#page=12) Eq. (A7) 改成期望 KL 与右侧正 MSE 的写法，但 (A7) 左侧 KL 的第二个参数仍印为 `p(x_t || x_{t-1})`：条件索引仍是正向次序，且双竖线残留于参数内部，不能与主文的反向核对齐。(A3)/(A4) 也仍有索引/符号不一致，§4.2 又同时保留噪声为负势梯度和正势梯度的两种写法。因此不能保证推导完整一致；不拼接公式、不采用复现配方，Tables 1–2 的对读数也不算本窗新实测。仅登记已确认的文字/符号差额与未闭项；须有可对齐这些公式、条件方向和实现的官方勘误或作者原件才重开公式采用。

### [TeAAL v5](https://arxiv.org/pdf/2304.07931v5)

Replace #1043。[v4 p9](https://arxiv.org/pdf/2304.07931v4#page=9) 与 [v5 p9](https://arxiv.org/pdf/2304.07931v5#page=9) 的 Fig. 7(c) **SIGMA** 第 30 行 `Z.time` 末项由 `M` 改为 `N`，非 (a) Gamma；`M` 与 `K0` 已扁平后分块，`N` 是 `Z` 的独立循环维度。这是局部映射纠错。正文 §5 确在 [v5 p8](https://arxiv.org/pdf/2304.07931v5#page=8) 明写 Einsum cascade：先去掉 `B` 对应行为空的 `A` 的 `K` 纤维（第 8 行），再相乘（第 9 行）。对齐 [v4 p9](https://arxiv.org/pdf/2304.07931v4#page=9) 的整段原文后无文字差额，且两版图中第 8–9 行一致；正文只是从 p9 移到 p8，不算另一个机制或修订证据。不从示例更正推加速器模型重做、Fig. 8–9 变化或新实测。

## 5. 缺口与下一步

本窗无待执行项。原 24 项、补查 20 项及其证据位置见[终稿对账](../_sources/daily-20230607/DISCOVERY.md#终稿证据回执对账)。#1035 保留原件内表题冲突，#912/#1143 复用[父子版排除依据](../_sources/daily-20230607/DISCOVERY.md#第三轮机构与具名版差)。
- **本窗终态保留项：** 可用入口与[外部原件独立补查](../_sources/daily-20230607/EXTERNAL_REVIEW.md#其余历史目录没有恢复覆盖不再重扫)已读到对应停止点；缺项不用于正面证据、Books、无遗漏断言或性能结论。Google 旧 Publications/DeepMind、智谱 Research、百度文心技术博客只在取得可裁到北京 06-06 的历史目录或具名作者原件后定点重开；Meta 同理，需要[同期可分页目录或具名日期原件](../_sources/daily-20230607/FAIR.md#查询和处置)。VC1.5K 已取得 05-25 公开上界，不在保留项。
- **其余终态恢复条件：** Seed 仅缺旧目录第 12 个实体，需原分页或独立同期实体记录，已有 PolyVoice 不回退；MLSys AutoScratch 的 06-06 捕获只给上界，需会议方论文级公开时间或前后夹定的确版原件，目录、会程或 Tutel 的 arXiv 事件不代证据。DeepSeek、Moonshot 只在找到可复核的完整旧索引或具日作者发布时重开；MiniMax Talkie 要同窗可定日技术原稿，产品记录不代证。腾讯混元按授权暂停，未扫描，仅明确解除才重开。
- **已有写后回执：** Ch36 Tutel 已由单独作者落盘，[主协调实际 POST 通过并释放写权限](../_sources/daily-20230607/TUTEL_PRE.md#实际写后通过)。Ch49 的 SpQR、OWQ、TDQ 已通过[独立写后](../_sources/daily-20230607/BOOKS_POST.md#修订后复核通过)；Ch17、Ch24、Ch66 复用[实际写后复核](../_sources/daily-20230607/BOOKS_POST_EXTRA.md)，不重复打开。
- **已闭环子项 · APA #250：** `hist0607_apa_audit` 独立核对 v1 式 (3)/(8)/(9)、附录 E、实验及 Ch31/Ch32，确认「仅报告」及归一项限制。只签该项，不代整日报验收。
- **非作者定点回读 · Tutel #815：** 会话 `01a29bc9-7c6c-7493-a400-9378388a720c` 未撰写现有 §3/§4 或 Books，仅记录复核停点。重新解析[同期 cs/new 原榜](https://web.archive.org/web/20230606130559id_/https://arxiv.org/list/cs/new#item815)，三段 655/86/442；§3 的 24 个唯一家族均有榜位（18 New、1 Cross、5 Replace）。#815 明列 `2206.03382` Replace，与[版史](https://arxiv.org/abs/2206.03382v2)合证 v2，而非把 06-05 15:05:24Z 的提交或会议稿当作当窗首公开。
- **版差与反证：** [v1 §§3.2–3.4](https://arxiv.org/html/2206.03382v1#S3.SS2)已有同一常驻参数分片下的 EP+DP / EP+MP 两端，以通信代价函数择路；流水深度与 Linear/2DH 在运行时按容量因子分桶试配并回填计时。v2 [表 4、§3.1](https://arxiv.org/html/2206.03382v2#S3.T4)把两端纳入中间度 `r` 可选的混合族，另保留 `r=0` 的 DP；中间度在 token repeat 的 `O(C_g·r)` 与参数聚合的 `O(P/(E·r))` 间取舍。这是同等本地计算假设下的通信量模型，不是延迟预测。v2 [§3.3](https://arxiv.org/html/2206.03382v2#S3.SS3)离线按 `floor(c/R)` 联合试配 `(r, 流水深度, All-to-All 算法)`，运行时查表；每个容量档的试配仍付费。实看 [图 12](https://arxiv.org/html/2206.03382v2#S5.F12)：Base 在 `f=1/2` 时 `r=1` 胜出、在 `f=4/8` 时 `r=0` 胜出；Large 在 `f=1/2/4/8` 时分别是 `r=4/2/1/1`。这是所测 MoE 层配置的归一化吞吐，不是字典全量调优成本、完整训练加速或线上服务保证；正文的单节点与 64 GPU 描述不一致，不据此认定拓扑。2DH 和 Fairseq 对照不是新项。
- **Ch36 已闭环：** 非作者回读确认新增单段在联合并行配置与 tile readiness 之间，不覆盖任一旧段；固定该步 router 输出和已接纳 token 是执行变更的前提。没有把 [v2 §4.1](https://arxiv.org/html/2206.03382v2#S4.SS1) 的容量上限变更写成无损切换，也没有从数学等价推出逐 bit、零成本或全配置最优。
- **其他定点回读：** #570 实读[确版 §3 定义 4、定理 2/4 与图 2 说明](https://arxiv.org/html/2306.02896v1#S3)：`m·p` 下界限单层单头的指定均匀近似，不是现实模型最少 head 数；[Ch15 实文](../../../../books/part-02-model/15-multi-head-attention.md#独立归一化与多矩阵读出)已承载显式地址、单头稀疏平均与执行费用分责，精确界留日报。另按原榜抽核 5 个排除样本：New [#1](https://arxiv.org/abs/2306.01739v1)是单司法数据集的既有模型/激活比较，不按提交日期排除；New [#11](https://arxiv.org/html/2306.01753v1#S4) 的人审 261 样本和 rationale gold/生成对照不支持可复用机制；Cross [#690](https://arxiv.org/pdf/2306.02207v1#page=8) 的 28.61% 是 ASR 代理且无另一修复方法对照，不因 Cross 身份排除。Replace [#912 v1](https://arxiv.org/html/2212.08153v1#A2.T6)/[v2](https://arxiv.org/html/2212.08153v2#S5.T6) 的两张表数据一致，v2 明写 checkpoint 限制而从头训练已见于 v1。Replace [#1143 v1](https://arxiv.org/pdf/2305.17553v1#page=7)/[v2](https://arxiv.org/pdf/2305.17553v2#page=7) PDF 第 7–8 页实比图 3–6；图 6 v2 明标 `e-05`，v1 量级以表 3 核实而非把 `3.0` 刻度当绝对 NKL，两版表 3 的 GPT-2 XL/ROME/CounterFact+ 仍为 `3.3e-05`。两项 Replace 无足以重收的机制或评价差额；此处不声明全榜排除均已独核。
- **首批 Books 已闭环：** #57/#149/#535/#938/#1019 五段的确版、实际新增正文及两侧均由非写入者核过，[独立 POST](../_sources/daily-20230607/NAMED_BOOKS_REVIEW.md#首批精确写前与实际写后均通过)通过，五处写入范围已释放。#1091 独立确认 Ch66 已有覆盖，不写入。这里只签上述 Books 处置，不代整日。
- **公式保留：** #981 只登记勘误，不采用公式、不支撑 Books；只有取得能对齐 §2.1、§4.2、附录 B (A3)/(A4)/(A7) 与实现的作者勘误或原件才定点重开公式采用。

## 6. 复核

复核者：本轮主协调对话（非候选研究、§§3–4 或 Books 正文作者）
结论：通过

- **范围与证据：** 实核北京 2023-06-06 原榜的 655 / 86 / 442，同序 ID 重算，共 1,183；这不是逐篇全文审阅数。复用[四路主题查漏与分层样本](../_sources/daily-20230607/SOURCE_SCOPE_REVIEW.md#实际来源范围)和[已独核机构/会议](../_sources/daily-20230607/EXTERNAL_REVIEW.md)，包含 New、Cross、Replace 的代表性排除及有明确变更信号的确版。以前 24 家族的回执按[逐项对账](../_sources/daily-20230607/DISCOVERY.md#终稿证据回执对账)复用，不重签旧正文；20 项新增均有独立核查，44 个确版表与证据同组。#45 的作者海报与六月长稿、#981 的残留公式与恢复边界、#1043 的 SIGMA 图例均经[终稿定点回读](../_sources/daily-20230607/NAMED_EVIDENCE_INDEPENDENT.md#终稿复核)。保留原候选日期及来源尾部限制，不将 §5 缺档记成全覆盖或零命中。
- **Books：** 实际写后的 Ch49 三处、Ch36 Tutel 一处、早期 Ch17/24/66 三处均有独立通过回执。后补八处按[独立写后](../_sources/daily-20230607/NAMED_BOOKS_REVIEW.md)逐段及两侧验过；#1091 等已有覆盖保原正文，#981 不采用未对齐推导。
- **检查：** `scripts/validate_research.py --report` 的结构/一致性、42 项窗口测试、目标范围与 `git diff --check` 通过。机器校验不替代上述独立判断。
