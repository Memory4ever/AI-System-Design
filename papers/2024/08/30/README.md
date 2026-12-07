# Daily Research — 2024-08-30

**规范：** V3
**窗口：** 2024-08-29 ～ 2024-08-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:45:03+08:00

## 1. 结论

今天最值得留住的是三个设计边界。第一，MoE 的负载控制可以只改 Top-K 选择，不混入专家输出权重；同样，LLM 调度可以只学相对工作顺序，不必首先精确预测每个输出长度。两者都必须另外观察局部拥塞或长请求等待。第二，LLaMA3/3.1-70B 的受限 W8A8 对照反驳了只诊断激活的做法，只有少数权重矩阵需要更细粒度；它不是 INT8 实核或端到端收益的证明。第三，S²-Attention v2 把稀疏读集推进到共享 KV 组：按组统一远区 mask 可避免组内并集放大；这个差额已补到 Ch22，保留 v1 的头间分片与长文质量边界。

arXiv 原榜有 New / Cross / Replacement **325 / 47 / 214** 个原显示项，只按主线做主题查找、按 ID 归并，并非 586 个研究候选。进入证据与 Books 判断的 **27 个唯一家族**（21 个 arXiv 首稿、3 个重要修订、3 个官方披露），全部完成相应正文审阅；3 个修订不重评分。Books 整合 1 处、已有覆盖 4 项，其余仅报告。部分机构历史目录不完整，见 §5。本日未运行代码或复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)的 08-28～30 邻界；[API changelog](https://developers.openai.com/api/docs/changelog#august-2024)核到 August 段前后。 | 已检查 | 日期只采用 API 簿载日期；SDK 自身不是同一天的发布证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)与 08-29 邻界的领域词定点检索；未见窗内机制稿。 | 受阻 | 现站无完整可定位的历史当日目录。 |
| SRC-GOOGLE-AI | [Google Research 08 月档](https://research.google/blog/2024/08/)到底、[DeepMind News 第 9 页](https://deepmind.google/blog/page/9/)相邻日期；[Gemini 产品 rollout](https://blog.google/products-and-platforms/products/gemini/google-gemini-update-august-2024/)日期换算落窗，但不是机制首公开。 | 受阻 | 已查月度 Blog，但年度论文目录不是逐日公告，DeepMind 历史档未完整。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及[Blog 第 10 页](https://ai.meta.com/blog/?page=10)到 08-28～09-18；08-29 Llama 采用披露不属技术发布。 | 受阻 | 不外推至未回放的 FAIR 当日研究页面。 |
| SRC-QWEN | [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 08-25～09-02 北京邻界及[作者发布](https://qwenlm.github.io/blog/qwen2-vl/)；命中一个当窗技术发布。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/)与[作者项目](https://github.com/deepseek-ai)，定点早期 2024-08 路由并交叉本日题名；Loss-Free Balancing 归 arXiv，不重复记披露。 | 受阻 | 组织现页非 2024 技术逐日存档。 |
| SRC-MOONSHOT | [Kimi 更新日志](https://platform.kimi.com/blog/posts/changelog)、[作者项目](https://github.com/MoonshotAI)及目标准确日期的定点检索。 | 受阻 | 较新的更新日志不足以恢复 2024 同日项目发版。 |
| SRC-TENCENT-HUNYUAN | 用户暂停。 | 受阻 | 授权范围排除；不发请求、不采旁路，不作补检待办。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)“全部”先查，[官方发布说明](https://docs.z.ai/release-notes/new-released)及 [KDD 发布原件](https://www.zhipuai.cn/zh/news/69)；GLM-4-Plus 只披露技术类别和产品表现，不足以归因。 | 受阻 | 当前研究/发布目录不能当作完整 2024 当日存档。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)2024 英文页 token 0/20/40，Blog 0/20 到结束标记；可见部分无符合贡献的独立同窗披露。 | 受阻 | 论文目录自报 52，实取 47，中文请求未补齐差额。 |
| SRC-BAIDU-ERNIE | [文心技术入口](https://ernie.baidu.com/blog/zh/)、[ERNIE 作者项目](https://github.com/PaddlePaddle/ERNIE)与[千帆历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，定点到 2024-08 邻界。 | 受阻 | 技术博客历史目录未完整回放。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)与[首代项目](https://github.com/XiaomiMiMo/MiMo)均晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[项目组织](https://github.com/MiniMax-AI)与 Agent Blog，2024-08 端点与相关主题定点。 | 受阻 | 较新目录不证明 2024-08-29 完整性。 |
| SRC-ARXIV | [CS 官方原榜回放](https://web.archive.org/web/20240829014811id_/https://arxiv.org/list/cs/new) Thu 29 三段均到页末；按 12 个指定分类主题扫查，范围、替换版及理由见[发现记录](../_sources/daily-20240830/DISCOVERY.md)。 | 已检查 | 不以主题筛查为全学科召回，也不以更晚公开版本倒填。 |
| SRC-TENSORRT-LLM | 实际触发：[0.12.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.12.0)原发布与讨论，核到改变执行兼容的命名功能，不遍历无关修复。 | 已检查 | 未运行 tag 实现或性能回归。 |
| SRC-MLCOMMONS | 定点核 [Inference v4.1](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)和新增 Mixtral 说明，时间原字段换算均为 08-28 BJT。 | 未触发 | 窗外，不扩收。 |
| SRC-OPENREVIEW | 用户暂停项不查，不从其他入口替代该暂停范围。 | 未触发 | 无本窗待恢复任务。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen2-VL 原技术发布](https://qwenlm.github.io/blog/qwen2-vl/) | 2024-08-29 | 固定视觉输入让出分辨率选择 → 动态 token 数与时空位置规则成为接入合同；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 分辨率与容量](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#representation-artifact-必须携带分辨率与下游容量合同) |
| [TensorRT-LLM 0.12.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.12.0) | 2024-08-29 | 只会导入权重不保证执行路径可用 → 增加具体模型、精度与 draft 兼容分支；2 + 2 + 1 = 5 | 深入完成 | 仅报告：tag 级兼容声明 |
| [Assistants File Search 更新](https://developers.openai.com/api/docs/changelog#august-2024) | 2024-08-29 | 托管检索仅凭引用难调试 → run step 允许显式观察结果并控制 ranking；2 + 2 + 1 = 5 | 深入完成 | 仅报告：旧 API 的观察与配置边界 |
| [Auxiliary-Loss-Free Load Balancing](https://arxiv.org/pdf/2408.15664v1) | 2024-08-29 | 负载与任务竞争梯度 → 历史负载通过选择偏置调节，输出权重不掺此偏置；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 组内反馈](../../../../books/part-02-model/21-moe.md#global-balance局部负载与训练动态分别观测) |
| [LLaMA3-70B 的 Per-Channel Quantization 边界](https://arxiv.org/pdf/2408.15301v1) | 2024-08-29 | 统一 W8A8 粒度无法解释家族差异 → 分离 W/A 并只收紧少数敏感矩阵；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化分布诊断](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [Efficient LLM Scheduling by Learning to Rank](https://arxiv.org/pdf/2408.15792v1) | 2024-08-29 | 精确输出长度难先验 → 相对排序配合 aging 可近似先短后长；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限队列目标与负载对照，不能用分数给容量或租户 SLA 签字 |
| [Harmonized Speculative Sampling](https://arxiv.org/pdf/2408.15766v1) | 2024-08-29 | 教师前缀上的回归未见 draft 自身历史 → 交叉使用自身多步特征并重视目标高概率项；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 可达前缀](../../../../books/part-05-inference-system/48-speculative-decoding.md#训练信号要对齐可达前缀而不是只压低平均-loss) |
| [FSPAD](https://arxiv.org/pdf/2408.15562v1) | 2024-08-29 | 单输出同时承担目标特征拟合及选词 → 拆开递推/词元读出并添加 token-conditioned connector；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 draft 接口和成本点 |
| [Implicit Geometry of Next-token Prediction](https://arxiv.org/pdf/2408.15417v1) | 2024-08-29 | NTP 几何不能只看经验训练曲线 → 在自由特征近似下区分频率与支集决定的方向；3 + 1 + 3 = 7 | 深入完成 | 仅报告：理论条件与小模型证据不能替换一般表示论证 |
| [Eagle：Mixture of Visual Encoders](https://arxiv.org/pdf/2408.15998v1) | 2024-08-29 | 拼接多编码器不一定要拉长序列 → 对齐网格后按 channel 拼接并比较 pre-alignment；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限 encoder／数据组的受控经验，不把优胜配方固化成架构准则 |
| [ReMamba](https://arxiv.org/pdf/2408.15496v1) | 2024-08-29 | 固定递归状态不等长程问答充分 → 选择压缩前段再前向，由吞吐换取关键记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 SSM QA 适配 |
| [Dolphin](https://arxiv.org/pdf/2408.15518v1) | 2024-08-29 | 原 decoder 全读昂贵 → 另一小 decoder 写 memory embedding，再由主模型结合问题读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用显式双模型负载的局部证据 |
| [Statistical Framework for Data-dependent Retrieval-Augmented Models](https://arxiv.org/pdf/2408.15399v1) | 2024-08-29 | 只看检索召回或生成准确难归因 → 在训练目标和风险界内分开 retriever 与 predictor；2 + 2 + 2 = 6 | 标准完成 | 仅报告：假设下的任务结论，无通用 RAG 界 |
| [Measuring the Reliability of Causal Probing Methods](https://arxiv.org/pdf/2408.15510v1) | 2024-08-29 | 删去探针读出不等于改写属性 → completeness 与 selectivity 分测并观察相互牵制；2 + 1 + 3 = 6 | 标准完成 | 仅报告：BERT 单一语法任务的检验协议 |
| [Language Adaptation on a Tight Academic Compute Budget](https://arxiv.org/pdf/2408.15793v1) | 2024-08-29 | tokenizer 缩短序列与纯 BF16 节存不等于统一提质 → 同设定与各自最优实现分别比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Mistral-7B 两语言和受限设备比较 |
| [VLM 替代 OCR 实务评测](https://arxiv.org/pdf/2408.15626v1) | 2024-08-29 | 端到端名字识别好不能签发各栏目可靠 → 同一图群按字段验失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本负例，不泛化到 OCR 全流程 |
| [Nexus: Training Mixture of Experts](https://arxiv.org/pdf/2408.15901v1) | 2024-08-29 | 固定线性 router 难扩已训练专家 → 领域 embedding 条件化专家身份投影，再做有限回训；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同架构 upcycling 的有限扩域 |
| [GIFT-SW](https://arxiv.org/pdf/2408.15300v1) | 2024-08-29 | 所有参数一起适配的预算过高 → 只更新显著列，其他列前向承受模拟量化扰动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：量化步幅与任务共同决定适用性 |
| [UNA](https://arxiv.org/pdf/2408.15339v1) | 2024-08-29 | 偏好数据未必都成对 → KL 正则目标下拟合将 reference 和 policy 联系的隐式奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标等价不推出优化轨迹或在线 RLHF 可替换 |
| [Bi-Factorial Preference Optimization](https://arxiv.org/pdf/2408.15313v1) | 2024-08-29 | 单一偏好标签可能掩盖有用/无害冲突 → 两个判断产生合成偏好训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对偏好配方和评估切片，非安全保证 |
| [WildFeedback](https://arxiv.org/pdf/2408.15549v1) | 2024-08-29 | 泛化偏好标签不见当前用户纠正 → 将真实对话的反馈和模型生成改答分开，对比复用同条件判分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能把代理评委的改进写成人群偏好验证 |
| [Divide, Conquer and Combine](https://arxiv.org/pdf/2408.15556v1) | 2024-08-29 | 整图缩放抹掉细节 → 递归裁片生成带区域身份的文字记忆，再按当前问题选取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限图像读取的吞吐/细节权衡 |
| [LLaVA-MoD](https://arxiv.org/pdf/2408.15881v1) | 2024-08-29 | 模仿教师不能定向纠正幻觉 → 用同教师作偏好 reference 增加第二阶段监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分开验幻觉和理解，未验证部署净速 |
| [Distribution Backtracking](https://arxiv.org/html/2408.15991v1) | 2024-08-29 | 一步学生初始分布与终点 teacher 差过远 → 记录退化轨迹，再逆序蒸馏中间目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：迭代数非总训练成本，暂不扩充书稿 |
| [S²-Attention v2](https://arxiv.org/pdf/2407.17678v2) | 2024-08-29 | 重要修订：固定窗口比较远区跨步，及共享 KV 组内的同 mask 设计，原[首稿日](../../07/27/README.md)；不重复评分 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 稀疏读集与共享组](../../../../books/part-02-model/22-long-context.md) |
| [RecurrentGemma v2](https://arxiv.org/pdf/2404.07839v2) | 2024-08-29 | 重要修订：新增 9B 及独立 TPU 对照，不能用 2B 芯片口径外推；不重复评分 | 深入完成 | 仅报告：特定模型和优化的 Flax/Pallas 结果 |
| [Affordable Generative Agents v2](https://arxiv.org/pdf/2402.02053v2) | 2024-08-29 | 重要修订：在原流程上补三人环境的输入/输出与模型切片，澄清成本主要受哪里驱动；不重复评分 | 深入完成 | 仅报告：有限模拟成本分解，不重写 Agent 执行机制 |

## 4. 证据与知识整合

### [Qwen2-VL 原技术发布](https://qwenlm.github.io/blog/qwen2-vl/)

只采用 08-29 原帖 `Model Architecture` 和发布范围：Naive Dynamic Resolution 按输入尺寸产生可变量的视觉 token，M-RoPE 则为时间、高、宽拆分位置轴，使文字、图像和视频以不同维度解释位置。这不是一个保证固定 token 数的 tokenizer；阅读增益也不能由未隔离两项改动的产品排行归因。当天公开的是 2B/7B 权重和 72B API，不是后来报告的实验。Ch23 已把分辨率、网格、位置与下游 token 预算共同界定；原帖补史实，不再次写机制。

### [TensorRT-LLM 0.12.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.12.0)

精确 tag 的 Key Features 声明支持 ReDrafter、Ada 上的 FP8 FMHA、MoE LoRA 与特定 FP8 MoE；ModelWeightsLoader 对 LLaMA 族标为 experimental。它们是分别陈列的兼容路径，不能推出各项任意叠加、跨 GPU 支持或任何延迟结果。量化 artifact/模型/设备/执行分支仍要同测；tag 无目标负载的性能对照，不把它当作 ReDrafter 发明日或 INT8 研究的实测旁证。

### [Assistants File Search 更新](https://developers.openai.com/api/docs/changelog#august-2024)

08-29 changelog 写明可包含工具实际使用的检索结果并自定义排序。06-03 已有 File Search customization，不把所有参数称为本次首发；[SDK v1.43.0](https://github.com/openai/openai-python/releases/tag/v1.43.0)只补证 run-step result details，稍后的[官方示例](https://developers.openai.com/cookbook/examples/assistants_api_overview_python)可见 `ranking_options` 的 ranker 和 score threshold。SDK 的发布时刻 `2024-08-29T18:00:39Z` 为次日 BJT，不能证明 API 首发时刻。可观察结果有利于区分前级检索缺失和生成器未用证据，但结果列表、服务评分与引用都不是相关性/忠实性证明；生成质量、索引与排序内部实现未因该接口公开。

### [Auxiliary-Loss-Free Load Balancing](https://arxiv.org/pdf/2408.15664v1)

v1 §3 Eq.3/Alg.1：前一 batch 被分配的 token 数相对均值偏多就下调该 expert bias，偏少就上调。用加过 bias 的分数决定 Top-K，选中后输出权重仍来自未偏置 router scores；这改变支持集，仍会间接影响训练轨迹，不是任务梯度不变。§4 Table 2：DeepSeekMoE 1B/100B token、3B/200B token，以 sigmoid、aux 系数 0.001 为基线；3B 的 validation PPL 7.97→7.92、全验证集 MaxVio 0.52→0.04。Fig.3 的 batch 口径另报，Fig.4 反馈过慢或过快均有反侧。均衡 proxy 不等于 EP 通信、服务吞吐或容量零溢出，Ch21 已明确区分局部与全局而且保留 aux 退路。

### [LLaMA3-70B 的 Per-Channel Quantization 边界](https://arxiv.org/pdf/2408.15301v1)

v1 §3/Figs.1、3、9–12 比较关闭激活量化的 W8A16，LLaMA3/3.1-70B 的族内反例仍出现，权重 outlier 和较大量化误差集中在早层。§4–5/Figs.13–15 只给 Block 0/1/3 的 Q/K/V/Up/Gate 15/560 个矩阵改 group size 1024；作者报告八个 reasoning 数据集平均精度 45.5%→73.4%，接近该 FP16 对照。8×A100 80GB、PyTorch 与 lm-evaluation-harness 是质量验证条件；并发、SLO 与针对混粒度的生产 kernel 收益未披露。405B 只做了权重分布检查，不能称和 FP16 的任务准确率对照。Ch49 已要求权重/激活分开、粒度/敏感层/实核分别验收；数字是历史实例。

### [Efficient LLM Scheduling by Learning to Rank](https://arxiv.org/pdf/2408.15792v1)

v1 §4 用小 OPT 在 prompt 上学请求的输出长度顺序，把排序给 vLLM 0.4.1；等待计数够大则推进优先级。§5 Tables 1–4 含 ShareGPT/LMSYS-Chat-1M 与 FP16/BF16 Llama-3 8B 单 A100 40GB、70B 八卡 TP；预先划分约 10K prompts 各用于训练与 serving，温度 1。2K 突发的 P90 改善是 `每请求时延 / 输出长度`，不是独立 TTFT 或每步 TPOT；偏短样本时更快完成前 1K 请求，不是处理同一全集的吞吐。§6 的同 Kendall τ、不同错误区域反例说明不能用 rank 指标保证时延，也未建立 PD 分离或跨租户公平。相对次序是优先级信号，不是该留下多少 KV 的长度估计。

### [Harmonized Speculative Sampling](https://arxiv.org/pdf/2408.15766v1)

v1 §3 用 target Top-K 的概率加权 CE，并让 draft 训练看到自身前几步生成的特征；仍由 target 按原条件验证。§4 Tables 1–3：Llama2-Chat 7B/13B、Llama3-Instruct 8B，单 H800、batch 1、MT-Bench/HumanEval/GSM8K，固定 draft tree 60 tokens、深度 6；没有更改 target 权重，代价是展开多次训练。Top-K 并非越小越好，换成 target 生成的训练数据又有增益；不能承诺任意基准上的同等 speedup。Ch48 已区分可达 draft history、训练损失与验证不变量。

### [FSPAD](https://arxiv.org/pdf/2408.15562v1)

v1 Figs.4–6：把上一步特征和前移一个 token 的 embedding 经较宽的门控特征采样输入 draft，并将递推 feature 与交给 LM head 的 feature 分开，减少严格 feature loss 与 logit 置信学习相互牵制。Table 3 在 Vicuna 7B 的消融分别移去 FS/PAD，保留完整方法的接受长度及净速优势；全案 Table 1 测 Vicuna 7B/33B 和 Llama3 8B/70B、温度 0/1，A100 80GB（70B 两卡）。加宽投影不是零成本，未针对多并发/跨引擎作保证。它改变特征接口；HASS 改的是曝光上下文和蒸馏目标，不混报其收益。

### [Implicit Geometry of Next-token Prediction](https://arxiv.org/pdf/2408.15417v1)

v1 §3.2–4.3 Lemma 1、Theorems 1–2 对 sparse soft-label NTP 采用每个 context embedding 可独立选择的近似。logit `L = WH` 的 ridge 因子写成 rank 约束＋nuclear norm；核心路径令 `d ≥ V` 且正则系数趋零，支集内频率与支集外间隔方向分开，才有同 next-token 支集的投影塌缩论证。§4.5 和 §5 的合成数据和 TinyStories 子集 TF 是几何旁证，正则化路径不是实网 SGD 恒等式，embedding 低于词表维度时也不能沿用证明。它提供受限的可检验模型，不把所有训练表示的语义几何化约为支集。

### [Eagle：Mixture of Visual Encoders](https://arxiv.org/pdf/2408.15998v1)

v1 §2.3–2.6/Figs.2–3/Tables 4–6：先用双线性插值对齐各视觉 encoder 的 feature grid，沿 channel 拼同位置而非延长 token 序列；这可避免 LLM 接口 token 数按 encoder 数倍增，但更宽通道和每个 encoder 的前向仍计费。Table 4 在所测融合设计的平均指标／吞吐有相对优势；Table 5 单 encoder 对同一冻结 LM 的预对齐有多项 OCR 改善，但部分 TextVQA 下降，且不是等训练成本比较。Table 6 全添一个 encoder 不保证单调改善。更强数据配方的整机成绩不能归给拼接。

### [ReMamba](https://arxiv.org/pdf/2408.15496v1)

v1 方法段的两次前向先从序列早段抽取较重要隐状态，再把压缩代表与余下原序列喂入第二次前向并重新适配读写。Tables 1–3 的 Mamba-2.8B 与 ReMamba 用同 LoRA 和长数据，LongBench-E/L-Eval 局部受益，Llama 参考含不同截断限制；Fig.6 只在 A100 80GB、batch 1、1–8K 输入和固定 1K 输出测 tok/s。第二次前向仍收费，早段错误选择可永久丢失细节；没有验证任意长程推理都可重压缩。

### [Dolphin](https://arxiv.org/pdf/2408.15518v1)

v1 §3.1–3.3 划分写入与消费：Qwen2-0.5B 写 memory tokens，经适配后让 Qwen2-7B 同问题读出；训练依次含还原、继续训练、指令适配。§4.3 Tables 4–6（以表题为准）在单 A100 80GB 对全长 Qwen2-7B 比较，测得作者负载的平均推理更短；GPT-4 成对评分约三分之一的比较更偏好基线，并非绝对失败率，也不能证明两者质量持平。没有真机能耗或端侧吞吐/SLO 对照；同义复原案例也不认证数字或引用逐字保持。

### [Statistical Framework for Data-dependent Retrieval-Augmented Models](https://arxiv.org/pdf/2408.15399v1)

v1 §3.1–3.4 将检索分布下的预测风险拆成泛化和 retriever/predictor 的逼近项；前提是其函数族、局部光滑与损失约束，不是对任意黑盒 BM25+API 的 bound。§4 Tables 1–2 在 Wikipedia 2018、GTR+T5、NQOpen/TriviaQA 的无检索、冻结一端和 joint training 对照显示组合容量及损失选择影响 EM；附录 answer-string recall 与 EM 并不相同。全库梯度用 Top-K 或采样近似，检索成本和其他域未由风险分解消除。

### [Measuring the Reliability of Causal Probing Methods](https://arxiv.org/pdf/2408.15510v1)

v1 §3–6/Table 3 用近似 oracle probes 分开测目标属性改写完成度和其他属性保留度。BERT 的主谓一致任务上，仅置空类方法在此更难改变完整属性；提高 completeness 常使 selectivity 下滑。该 oracle 经训练近似，读出可见性不等真实中间因果变量，未测其他 LLM 家族、属性或层间因果结构；报告不包含攻击样例或操作步骤。

### [Language Adaptation on a Tight Academic Compute Budget](https://arxiv.org/pdf/2408.15793v1)

v1 §3–4/Tables 2–3 在 Mistral-7B 德/阿继续预训练中用 word-normalized NLL 分开 tokenizer 令序列变短与语言损失；德语更省 token 却未显著提质，阿语的收益不构成别的语种承诺。H100 80GB 的纯 BF16 比较很大部分来自避免激活重算或同步；相同配置下降幅不同，且 warmup/anneal 早尾的 loss 有反例。需分别验峰内存、训练步/总墙钟和模型回归；这里不推广为任意 optimizer 混精可省。

### [VLM 替代 OCR 实务评测](https://arxiv.org/pdf/2408.15626v1)

v1 §3–4/Table 3 是 Retail-786k 的 50 张图切片、人工按语义可接受性判分；OCR→GPT-3.5 文本管线只测 brand，不是所有字段的公平 baseline。品牌、价格成绩不能代替折扣、划线价及单位重量，细小字体、字段语义和错误传递均可能交叠。只采字段不可由总体成绩替换的负例，不采作者对成因的猜测或普遍的商业/开源比较。

### [Nexus: Training Mixture of Experts](https://arxiv.org/pdf/2408.15901v1)

v1 §3–5.2：聚合已单独续训的同构模型，FFN 作专家，非 FFN 参数平均；用领域表示转成专家 embedding 而不是固定只输出已有专家数的线性分类标识。Tables 2–3 中，470M／2.8B seeds 对照同活跃参数的 linear-router 版本，并非每个任务更强；扩代码专家只在 2.8B seed 且继续训练至 1B tokens、混原域回放，不能称热插拔或零成本新增专家。

### [GIFT-SW](https://arxiv.org/pdf/2408.15300v1)

v1 §3/Fig.2 将可能量化误差与输入敏感性结合选列，更新显著列；其余冻结，但在前向以各层量化步长缩放高斯噪声。§4 Table 1 的 TÜLU-V2-mix/OpenOrca 与 Llama2/3 对照存在反例：Llama3-8B OpenOrca 的全参结果高于该法。Table 2 量化位宽与方法的胜负也各有条件，未证明噪声是真实量化误差分布或部署 kernel 更快。

### [UNA](https://arxiv.org/pdf/2408.15339v1)

v1 §3 在参考策略及 KL 正则的最优策略条件下推导隐式奖励映射，§4 Tables 1–4 比较 pair/binary/scalar 的选定配方；Mistral-7B LoRA 用 UltraFeedback（GPT-4 打分），在线对照换为 Phi-1.5 与 Gemma reward model，仍需生成、取显式 reward，不能宣称免 rollout。测试挑选各方法最佳超参，且在线方案并非全面胜过初始 base；不同模型/数据的提升不能当成统一替代定理。

### [Bi-Factorial Preference Optimization](https://arxiv.org/pdf/2408.15313v1)

v1 §3.1–3.3 用 helpfulness/safety 的标签组合构造强弱偏好，再以监督式目标更新；Table 4 的 shifting/buffer 消融显示两类指标未沿同方向简单改善。§4 Mistral-7B 对照使用 AlpacaEval 2 和作者的多个 harmlessness 切片；Table 3 资源比较跨数据规模、迭代和来源，不是隔离 wall-clock 或通用安全证明。机制只说明有用性与偏好约束可以分层进入目标。

### [WildFeedback](https://arxiv.org/pdf/2408.15549v1)

v1 §3.1–3.3 从真实用户上下文中抽取反馈，再用 policy 或 GPT-4 生成偏好对的候选答复。§4–5 Table 3 的 checklist 有/无以及两种生成器对照发现 on-policy 版本非一致提升，Mistral 的 Arena-Hard 和 MT-Bench 有反侧；GPT-4 同时参与产出和判分，不能用此流程证明真实人口因果或用户独立验收。原始反馈是证据来源，合成答案仍是另一层 artifact。

### [Divide, Conquer and Combine](https://arxiv.org/pdf/2408.15556v1)

v1 方法/Fig.5/Tables 3–4 在原 MLLM 外递归 crop、生成带位置信息的文字条目并依问题筛选；删除 crop 或 filter 时 LLaVA 1.5 7B 的 V*/HR-Bench 8K 退步。增加裁片深度有收益递减，某类粗粒度题还退；合并阈值提高吞吐（样本/分钟）也可降低精度。生成的中间说明不是原图像素真值，遮挡、误述或总延迟超限时，应保整图和原区域核验。

### [LLaVA-MoD](https://arxiv.org/pdf/2408.15881v1)

v1 §3.2/§4.3 Tables 4–5 先用教师分布作 mimic distillation，随后用大模型 reference 作小模型 pairwise preference 对照；默认消融用 Qwen1.5 1.8B/7B 与 CLIP ViT-L/14。所报训练样本与 active 参数不是同成本测量；偏好阶段的对象幻觉指标改善，但理解平均从 60.2 变为 59.9（非处处改善），不能以低幻觉等同理解或服务均过线。

### [Distribution Backtracking](https://arxiv.org/html/2408.15991v1)

v1 §4 Algo.1–2 从 teacher 往未训 student 分布拟合并保存中途 checkpoints，再反向逐段给学生 score 对照；这是人工构造的替代轨迹，不是找回教师真实训练史。§5 的 EDM/CD 初始化、Fig.1 收敛对照及 Table 1 的 FID/NFE 支持这些数据集的一步终端质量与迭代路径。退化记录和每阶段 score 学习都需计入；同 FID 或一步 NFE 不足以签训练或部署净速。

### [S²-Attention v2](https://arxiv.org/pdf/2407.17678v2)

原 [v1](https://arxiv.org/pdf/2407.17678v1) 已涵盖 head-wise context shards；08-29 公告的 v2 新增 §5.1.1/5.1.2 Fig.7。在固定 128-token local window／block 16 的实验加 stride 16 远区读取，验证损失改善；另一实验使用 block 64/local 512，组内共用远区 mask 可避免共享 KV 的未来读取并集膨胀。图 7b 比较在接近缓存预算的更粗 GQA 与 S²+GQA，后者 PPL 较低，未证所有 mask、长距质量或部署速度。[Ch22](../../../../books/part-02-model/22-long-context.md) 已在原 v1 两段之后补这一组内设计，不改 Ch45 的动态选择/实际驻留知识边界。

### [RecurrentGemma v2](https://arxiv.org/pdf/2404.07839v2)

08-29 Replacement 对 [v1](https://arxiv.org/pdf/2404.07839v1)：v2 Model Architecture／Tables 1–2/Fig.1 新增 9B；9B 对 Gemma-7B 在同一 TPUv4 上做最大 tokens/s 对照，2B 对照在单 TPUv5e，不能跨图称硬件无关改进。decode 用 2K prompt 并随生成长度变化，prompt processing 另测；作者说明 Flax 有专门 Pallas kernel，GPU 与 PyTorch 另验。训练数据/有效参数也不完全配平。复现时需匹配精确 checkpoint、硬件和阶段，不能把上界写进在线 SLO。

### [Affordable Generative Agents v2](https://arxiv.org/pdf/2402.02053v2)

08-29 Replacement 对 [v1](https://arxiv.org/pdf/2402.02053v1)：生活策略、关系记忆与 VirtualHome 对照不是新机制；新增 §5.1 Table 2 的三人镇 GPT-3.5-Turbo/GPT-4 输入输出分账及 Fig.4 时间轨迹。GPT-3.5-Turbo 输入 4.212M→1.329M、输出 0.313M→0.092M；这是模拟 token 用量，不是实际延迟、成本账单或代理可靠性。§5.1 大人口下的非线性事件/反思成本反例仍在，不能以三人模拟宣称可任意扩人数。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。混元及不可分材料按用户暂停，仅在恢复授权后重开。
- 本窗隔离保留：§2 所列 Anthropic、Google/DeepMind、Meta/FAIR、DeepSeek、Moonshot、Z.ai、Baidu、MiniMax 现入口不能恢复完整的 2024-08-29 正文目录。各自现页与同窗题名已定向查找，没有把目录缺失改成零命中。只有取得这些机构日期可定位的当日目录/RSS 快照，或具名作者稿加可归属本窗的发布证据时，重开对应来源。Seed 在 `has_more=false` 后仍比目录总数少 5，凭带身份的返回差额或可定位当日作者原文重开。llama.cpp 历史 API 403 只限辅助查询；若取得本窗具体、确实影响端侧量化或执行正确性的 release/PR 原件，再定点核，不从一般 CI tags 构造触发。
- 窗外不阻塞：MLPerf v4.1 属 08-28；[OpenAI SDK v1.43.0](https://github.com/openai/openai-python/releases/tag/v1.43.0) 版本发出属 08-30 北京时间，仅作为本窗 API 字段旁证；[Qwen2-VL 论文](https://arxiv.org/abs/2409.12191)是 9 月材料，不算本日报首稿或论证。

## 6. 复核

复核者：`root`（未撰写该日报的独立复核角色）
结论：通过

核对 14 个每日来源及具名触发、27 个家族及去重账、24 个官方日榜的 arXiv 条目与 3 个官方披露。复核 W8A8 权重与激活隔离、排序调度的时延分母、文件搜索 SDK 旁证的日期、三组 Replacement 精确新内容，以及发现记录内窄任务、弱贡献、发布日期和版本修订的排除样本。所保留的局部 OCR 错误只用于字段级负例，不代表通用 OCR 替代。Ch22 写后实读了实际新增句、v1 两段与 Local/Global 邻接，对照图 7 的读集边界和 Ch45 的动态驻留 owner；没有把接近缓存预算的困惑度对照扩成部署收益。部分官方历史文档不完整与已证实候选分开。V3 格式及一致性校验通过。
