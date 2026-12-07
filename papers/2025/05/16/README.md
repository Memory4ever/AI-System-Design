# Daily Research — 2025-05-16

**规范：** V3
**窗口：** 2025-05-15 ～ 2025-05-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T11:05:42+08:00

## 1. 结论

最直接的系统增量是 AMoE：以逐层就绪队列替代某些 MoE 计算的跨设备同步；移除屏障又使 token 批次容易碎片化，必须衡量等待和轻载的逐 token 时延。这与决定专家放在哪张卡是两回事，已写进 Ch56 并独立复核；原 GQA 路径在受测配置下未显示相同吞吐优势。

另两组值得保留的反例：纯文本 GRPO 也能提高音频选择题分数，因此音频 benchmark 准确率不等于声学理解增量；同样地，给机器人策略更长历史并不能保证它使用历史，训练时显式预测过去动作能改善一组确实依赖历史的任务，但不解除闭环反应时间的约束。

本窗验收 31 个家族，30 项标准审阅、1 项深入审阅；1 项已整合、1 项已有覆盖、29 项仅报告。独立复核隔离 1 项误入的跨日材料，并从原有主题切片补入 6 项。Qwen3、DeepSeek 分别只评价新公开的训练细节和硬件反馈，Marigold 只评价跨目标增量。不把候选数当作当日论文总量，也不声称复现。

## 2. 来源覆盖

查证原字段、查询式、停止点、筛选与抽核见[原始研究记录](../_sources/daily-20250516/RESEARCH_20261123.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按原时间转北京时间；过 05-14 夕至 05-16 Codex 发布。 | 已检查 | 本窗 feed 无研究新项，不穷举未收录正文。 |
| SRC-ANTHROPIC | [Research 第 6 页](https://www.anthropic.com/listing/research/default/6)夹住本窗；官方 webinar 日历有用现有 Claude 的 NBIM 案例。 | 已检查 | 无可改变主线的本窗研究原件。 |
| SRC-GOOGLE-AI | [Google Research 五月 Blog](https://www.research.google/blog/2025/05/) 05-14→05-22；按 DeepMind Research/Publications 补当天模型、推理、多模态。 | 已检查 | 用户叫停的 Google OpenReview 记录未访问；不据此作零命中断言。 |
| SRC-META-AI | [Publications 第 8 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8)与官方域当窗 FAIR/Llama/VLM。 | 已检查 | 未定位该日新研究正文。 |
| SRC-QWEN | [博客第 2 页](https://qwenlm.github.io/page/2/) 04-29→06-05 与[报告](https://arxiv.org/abs/2505.09388v1)作者原件核对。 | 已检查 | 同家族技术披露 1，非 05-15 新发模型。 |
| SRC-DEEPSEEK | [Research Index](https://www.deepseek.com/en/news/) 硬件报告条目及五月 [API 更新](https://api-docs.deepseek.com/updates/)。 | 已检查 | May 14 是目录与 v1 提交相合的原口径；同一文本条件公告日在 05-15。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 05-06 长思考→07-11 K2，组织的当日长上下文/Agent 线索。 | 已检查 | 该覆盖段无新原件。 |
| SRC-TENCENT-HUNYUAN | 用户要求停止；未访问任何直接或替代入口。 | 受阻 | 仅用户授权或提供已授权历史档案方重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research?page=2)、[发布说明](https://docs.z.ai/release-notes/new-released)和组织的当窗技术切片。 | 受阻 | 当前目录只到 2025-12；缺本窗历史原始切片。 |
| SRC-BYTEDANCE-SEED | [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation) 05-13 Seed1.5-VL→05-19 Seed-Coder，[论文目录](https://seed.bytedance.com/en/public_papers)补查。 | 已检查 | 不移动邻日技术报告日期。 |
| SRC-BAIDU-ERNIE | [官方研究目录](https://ernie.baidu.com/zh/research/) 只到 06-30，技术博客与作者仓库点查当天模型、系统。 | 受阻 | 缺本窗历史原始切片。 |
| SRC-XIAOMI-MIMO | [官方论文列表](https://mimo.xiaomi.com/)及作者组织，05-12 起的初期技术披露。 | 已检查 | 该切片未见 05-15 新正文。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)及 05-15 [中文 Speech-02 发布](https://www.minimax.cn/news/minimax-speech-02)，定点复查同技术族。 | 受阻 | 找到中文发布稿以及较早的同族技术稿；无覆盖本窗的固定历史目录。 |
| SRC-ARXIV | 本窗日期路由与精确 DOI 复算；12 类题名/主题补检、官方月页单页、补一次 HF 日页；证据、边界见[原始记录](../_sources/daily-20250516/RESEARCH_20261123.md)。 | 受阻 | 旧日公告未恢复，08803、08827、08849 跨日夹界不进候选；同一主题切片的六条独立发现已核原证。 |
| SRC-MLSYS | 当窗触发：[2025 日程](https://mlsys.org/virtual/2025/calendar)与[论文卷](https://proceedings.mlsys.org/paper_files/paper/2025)；训练、稀疏/Serving 与当窗相交并行场次。 | 已检查 | 会议展示不等首发；卷未给本窗批次的日戳。 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-05-15) | 05-15 日页 17 项，至 Previous/Next，回查作者原件；相关广播/音频语言模型来自具名线索。 | 已检查 | 推荐日不是首公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Grounding Synthetic Data Evaluations of Language Models in Unsupervised Document Corpora](https://arxiv.org/html/2505.08905v1) | 2025-05-15 | 在共享语料上对齐人工/合成题目排序，并暴露试题长度混杂；2+1+2=5 | 标准完成 | 仅报告 |
| [Toward Cost-Efficient Serving of Mixture-of-Experts with Asynchrony](https://arxiv.org/html/2505.08944v1) | 2025-05-15 | 以逐层异步队列换掉同步等待，运行时另做批次重组；2+3+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#moe-调度从事后搬运到预测性-working-set-control) AFORE 后 |
| [Prioritizing Image-Related Tokens Enhances Vision-Language Pre-Training](https://arxiv.org/html/2505.08971v1) | 2025-05-15 | 用无图参考模型难度重权图文预训练损失，区分视觉相关监督与标题中易猜的文本；2+2+2=6 | 标准完成 | 仅报告 |
| [ITERA-LLM: Boosting Sub-8-Bit Large Language Model Inference via Iterative Tensor Decomposition](https://arxiv.org/html/2505.08981v1) | 2025-05-15 | 联合搜索量化/低秩误差补偿与 FPGA 资源，改变单选低比特控制项；2+2+2=6 | 标准完成 | 仅报告 |
| [Atomic Consistency Preference Optimization for Long-Form Question Answering](https://arxiv.org/html/2505.09039v1) | 2025-05-15 | 用原子事实在多份回答间的一致率构造 preference，事实评估留外部；2+1+2=5 | 标准完成 | 仅报告 |
| [RT-cache: Efficient Robot Trajectory Retrieval System](https://arxiv.org/html/2505.09040v1) | 2025-05-15 | 用观测检索和多步回放替代逐步解码，把代价移到轨迹库和时序反馈；2+2+2=6 | 标准完成 | 仅报告 |
| [ELIS: Efficient LLM Iterative Scheduling System with Response Length Predictor](https://arxiv.org/html/2505.09142v1) | 2025-05-15 | prompt 加生成进度更新剩余 token 优先级，量化抢占与均值收益的冲突；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#iteration-scheduling) |
| [Focus, Merge, Rank: Improved Question Answering Based on Semi-structured Knowledge Bases](https://arxiv.org/html/2505.09246v1) | 2025-05-15 | 先传播关系约束，再把未确定槽位交给向量召回，区分图约束与召回补全；2+1+2=5 | 标准完成 | 仅报告 |
| [Scent of Knowledge: Optimizing Search-Enhanced Reasoning with Information Foraging](https://arxiv.org/html/2505.09316v1) | 2025-05-15 | 把中间检索信息增益加入终局 QA reward，改变搜索 credit assignment；2+2+2=6 | 标准完成 | 仅报告 |
| [Statistical Modeling and Uncertainty Estimation of LLM Inference Systems](https://arxiv.org/html/2505.09319v1) | 2025-05-15 | 预测未测吞吐配置时将基函数、残差预测和覆盖距离分开；2+2+2=6 | 标准完成 | 仅报告 |
| [Llama See, Llama Do: A Mechanistic Perspective on Contextual Entrainment and Distraction in LLMs](https://arxiv.org/html/2505.09338v1) | 2025-05-15 | 用随机干扰 token 与头输出置零干预，拆分内容相关性与 token 重见效应；2+2+2=6 | 标准完成 | 仅报告 |
| [Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures](https://arxiv.org/html/2505.09343v1) | 2025-05-15 | 公开低精度通信格式到算卡支持的失败路径、计算与网卡资源耦合；2+2+2=6 | 标准完成 | 仅报告 |
| [Marigold: Affordable Adaptation of Diffusion-Based Image Generators for Image Analysis](https://arxiv.org/html/2505.09358v1) | 2025-05-15 | 沿已发布单目深度分支研究同一 latent 先验对法线/材质和照明目标的适配条件；2+1+2=5 | 标准完成 | 仅报告 |
| [Qwen3 Technical Report](https://arxiv.org/html/2505.09388v1) | 2025-05-15 | 已发模型的新证据：双模式训练阶段因果不可由部署接口反推，报告明确给出顺序与蒸馏分支；2+2+2=6 | 标准完成 | 仅报告 |
| [Mini Diffuser: Train a Multi-Task Diffusion Policy on RLBench-18 in One Day with One GPU](https://arxiv.org/html/2505.09430v1) | 2025-05-15 | 一份昂贵视觉条件配多份独立低维动作噪声，改变同预算采样密度；2+2+2=6 | 标准完成 | 仅报告 |
| [Omni-R1: Do You Really Need Audio to Fine-Tune Your Audio LLM?](https://arxiv.org/html/2505.09439v1) | 2025-05-15 | 同时对训练和测评开关音频，测出音频问答中语言能力成分；2+2+2=6 | 标准完成 | 仅报告 |
| [Preserving Plasticity in Continual Learning with Adaptive Linearity Injection](https://arxiv.org/html/2505.09486v1) | 2025-05-15 | 激活的可学习线性支路缓解非平稳任务下梯度流失；2+1+2=5 | 标准完成 | 仅报告 |
| [Flash-VL 2B: Optimizing Vision-Language Model Performance for Ultra-Low Latency and High Throughput](https://arxiv.org/html/2505.09498v1) | 2025-05-15 | 比较图像 overlap stitching、视觉 token 数与保留细节的取舍；2+1+2=5 | 标准完成 | 仅报告 |
| [WavReward: Spoken Dialogue Models With Generalist Reward Evaluators](https://arxiv.org/html/2505.09558v1) | 2025-05-15 | 将对话内容、声学指令、隐含风格评价拆开，用语音输入恢复待评价的信息；2+2+2=6 | 标准完成 | 仅报告 |
| [Learning Long-Context Diffusion Policies via Past-Token Prediction](https://arxiv.org/html/2505.09561v1) | 2025-05-15 | 对 action head 增加历史动作预测监督，并区分缓存训练和测试期一致性重排；2+2+2=6 | 标准完成 | 仅报告 |
| [BLIP3-o: A Family of Fully Open Unified Multimodal Models-Architecture, Training and Dataset](https://arxiv.org/html/2505.09568v1) | 2025-05-15 | 连续语义特征的匹配方式和分段训练可改变统一理解/生成模型的画质与理解取舍；2+2+2=6 | 标准完成 | 仅报告 |
| [VTLA: Vision-Tactile-Language-Action Model with Preference Learning for Insertion Manipulation](https://arxiv.org/html/2505.09577v1) | 2025-05-15 | 用连续动作偏差构造离散动作语言的 preference 对，检验接触时的精度条件；2+1+2=5 | 标准完成 | 仅报告 |
| [Real2Render2Real: Scaling Robot Data Without Dynamics Simulation or Robot Hardware](https://arxiv.org/html/2505.09601v1) | 2025-05-15 | 从真实物体运动中抽样并渲染，区分替代遥操作采集和替代物理动力学；2+2+2=6 | 标准完成 | 仅报告 |
| [DataMIL: Selecting Data for Robot Imitation Learning with Datamodels](https://arxiv.org/html/2505.09603v1) | 2025-05-15 | 用目标任务持出损失估先验轨迹的贡献/负迁移，实机成败另验；2+2+2=6 | 标准完成 | 仅报告 |
| [LightLab: Controlling Light Sources in Images with Diffusion Models](https://arxiv.org/html/2505.09608v1) | 2025-05-15 | 用线性 RAW 光源干预制对偶训练配对，再对比实拍、渲染与混合，分开控制和真实域的证据；2+1+2=5 | 标准完成 | 仅报告 |
| [Optimized Couplings for Watermarking Large Language Models](https://arxiv.org/html/2505.08878v1) | 2025-05-15 | 在最小熵约束下评价耦合水印的最坏检出率，区分检测能力与分布保真；2+2+2=6 | 标准完成 | 仅报告 |
| [Block-Biased Mamba for Long-Range Sequence Processing](https://arxiv.org/html/2505.09022v1) | 2025-05-15 | 把全输入共享选择改为分块选择并加入通道偏置，分开长程表达和优化稳定性；2+2+2=6 | 标准完成 | 仅报告 |
| [The Larger the Merrier? Efficient Large AI Model Inference in Wireless Edge Networks](https://arxiv.org/html/2505.09214v1) | 2025-05-15 | 将模型剪枝的失真放进边缘切分分配目标，而非只压本地时延；2+2+2=6 | 标准完成 | 仅报告 |
| [A 2D Semantic-Aware Position Encoding for Vision Transformers](https://arxiv.org/html/2505.09466v1) | 2025-05-15 | 用局部内容调节二维位置表达，并检查 Q/K 路径选择；2+1+2=5 | 标准完成 | 仅报告 |
| [Adversarial Suffix Filtering: a Defense Pipeline for LLMs](https://arxiv.org/html/2505.09602v1) | 2025-05-15 | 将针对限定末尾干扰的预处理与模型放行分开评估；2+1+2=5 | 标准完成 | 仅报告 |
| [Language Agents Mirror Human Causal Reasoning Biases. How Can We Help Them Think Like Scientists?](https://arxiv.org/html/2505.09614v1) | 2025-05-15 | 在可枚举合成环境区分干预选取、候选解释和最终归因；2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Grounding Synthetic Data Evaluations of Language Models in Unsupervised Document Corpora](https://arxiv.org/html/2505.08905v1)

v1 Fig.1–5 将原文生题与模型答题分开，在同一批人工问题来源上对合成题比较排名和绝对正确率。合成题可与人工题排序接近，却往往更长并改变绝对得分；不同题型与评审模型不能混成同一人群，两个知识截止后文档也不能证明完全排除污染。没有把相关系数当作代理测评的通用替代规则。

### [Toward Cost-Efficient Serving of Mixture-of-Experts with Asynchrony](https://arxiv.org/html/2505.08944v1)

v1 §§2.4、3.1–3.5 与 Alg.1：attention 或 expert 分放不同 worker，一个 worker 内维护各目标层的 µ-queue。接收端按 `LayerID` 入队；top-k 结果先按 `<RequestID, LayerID>` 等齐，再按原路由权重合并，当前 token 由自回归顺序限定。原 collective 屏障也隐式聚合流量；换成点对点传输后，仍须等消息完成，但不同 token 不必跟着整个原 batch 推进。defrag scheduler 用本层队列量和后续层衰减的 lookahead 平衡聚合及推进，消息重排、缓冲和等待仍有成本，不是全局最优调度。

§5.1 Fig.9 与 Table 3：单机 8×A100 80GB/NVSwitch，Mixtral 8×7B 的两套实现均改用 MQA，以模拟 KV 跳过 Prefill，并用拟合的随机路由测试偏斜。AMoE 的 4 卡 attention-DP + 4 卡 expert-EP 不同于 SGLang 的全 8 卡共驻。2.7× 对应 top-1 短请求（输入 30–70、输出 70–130 tokens）的最大解码吞吐，并非同尾时延的 SLO 比较；低载下 SGLang 的 ITL 更好。原 GQA 配置仍受 KV 容量限制，作者观察到两套实现近似持平。精度、生产并发和尾部 SLO 不由该实验给出，联合原型收益也不能只归因于队列。Ch56 写入 AFORE 后、Expert Mapping 前，增量是**推进单位与队列状态**，未把运行方式当作新的 top-k 语义或 placement。

### [Prioritizing Image-Related Tokens Enhances Vision-Language Pre-Training](https://arxiv.org/html/2505.08971v1)

v1 损失、两类 LVLM 实验、Fig.6/10：用仅看 caption 的参考模型概率估计 token 在无视觉输入时的难度，用其权重而不改基础 NTP。与原监督在有视觉编码器及用线性投影直读像素的两类骨干上比较。罕见词、长尾表达和噪声也可能低概率，权重不是 grounding 标签；另一个参考模型和预计算打分有成本，局部拟合斜率不当作跨规模 scaling law。只保留“额外对照无图难度”的设计实验。

### [ITERA-LLM: Boosting Sub-8-Bit Large Language Model Inference via Iterative Tensor Decomposition](https://arxiv.org/html/2505.08981v1)

v1 Fig.2 和 DSE/评价段把量化后的残差逐次低秩补偿，并以准确度、资源和延时约束选择位宽/秩；OPUS-MT 的 BLEU 与 ZCU111 资源下 linear MatMul 对照表明不能只选一个 bit width。文中 12.1%～41.1% 是基于该 FPGA 资源模型的线性层延时估算，不是板上实测、在线 GPU 或整个 decoder 的端到端收益；小型翻译模型的质量预算也不能替代实际目标模型校准。

### [Atomic Consistency Preference Optimization for Long-Form Question Answering](https://arxiv.org/html/2505.09039v1)

v1 Fig.1 及主实验以随机采样答案、事实拆分和聚类来形成高/低一致的 DPO 训练对；对 Phi-3/Llama3 的 LongFact、BioGen 外部评价检验这种自监督能否改变事实正确率。共享训练偏差也会得到一致错误，事实拆分与聚类还会错配；未建立从 agreement 到 truth 的普遍保证。仅报告受限偏好构造。

### [RT-cache: Efficient Robot Trajectory Retrieval System](https://arxiv.org/html/2505.09040v1)

v1 Fig.2 将不同来源的图像/动作序列统一表征，以分层近邻返回多步 action snippet，不必对每帧分别决策。Tables II–III 的实机对照是不同物体与相机设置下，末端执行器到达可抓取区域的单一任务，不是完成抓取或通用操作。回放时域会同时改变完成时间和成功率；命中相似画面不保证在新几何/接触态仍可执行，应按轨迹库覆盖、回放长度、重新观测与恢复成本评估，不能把到达指标当成可靠闭环证明。

### [ELIS: Efficient LLM Iterative Scheduling System with Response Length Predictor](https://arxiv.org/html/2505.09142v1)

v1 §§3.2–4.2、6、附录 A：以 BGE 特征和读出估计剩余长度，按生成进度周期更新，再据此安排迭代批次；基线编码器的冻结设定不代指所有原型路径。作者在改造的 vLLM/A100 原型上执行拟合工业轨迹的 Gamma 合成到达流，较 FCFS 的平均完成时间改善不代表真实流量或尾部 SLO。Fig.2 还须考虑剩余长度本身缩短；抢占有上下文/KV 代价。Ch56「当前能放下，不等于未来可完成」和「Iteration Scheduling」已解释生成进度更新、短任务优先的饥饿和保守回退，不重复加入特定预测器。

### [Focus, Merge, Rank: Improved Question Answering Based on Semi-structured Knowledge Bases](https://arxiv.org/html/2505.09246v1)

v1 §3 Algorithms 1–2 比较严格与宽松两种解析策略；对三元组双向传播并收紧候选过滤，再把仍未确定的槽位分别交给向量相似检索，做结点类型过滤与去重。它不是在一条查询内逐步放宽关系。§4 Table 4 使用 STaRK 合成测试的 10% 子集，Table 8 另列人工题结果；比较支持该半结构知识条件下的设计，不能把跨系统差额归给一个扩域步骤。事实图缺边、解析与重排误差、向量候选费用仍要分别检验，不外推到通用长上下文或全文检索。

### [Scent of Knowledge: Optimizing Search-Enhanced Reasoning with Information Foraging](https://arxiv.org/html/2505.09316v1)

v1 Fig.1、Table 1、Fig.2：在终局答对奖励前增加检索信息质量信号；Qwen2.5-3B-Instruct 主比较统一 top-k=3，作者同法消融信息增益奖励及训练阶段，支持动作过程监督在该数据有益。人工引导的轨迹、检索 provider 与训练集合也影响效果；现成 7B RQRAG/Self-RAG 非同规模，top-k 相同也不等总工具调用、搜索时延和净预算相同。

### [Statistical Modeling and Uncertainty Estimation of LLM Inference Systems](https://arxiv.org/html/2505.09319v1)

v1 Alg.3/8、Figs.5–8 与 Table I：从已测点拟合有解释性的吞吐曲线再用学习模型扩展系数，另估误差并以到测过的配置距离作信号。作者用多种数据切分与线性/纯 XGBoost 等比较；同基准未测点是否可插值，不等换模型、网络、批策略的校准置信度。距离与预测误差是辅助规划量，不成为真实资源承诺或 P99 保证。

### [Llama See, Llama Do: A Mechanistic Perspective on Contextual Entrainment and Distraction in LLMs](https://arxiv.org/html/2505.09338v1)

v1 Table 1/2/3、Figs.2–6：以空上下文为对照，改变 related/irrelevant/random/counterfactual 的填充；即使随机 token 也能抬高该 token 的概率，相关内容则有时有益。在 Llama-3.1-8B 的指定事实关系上，用可微 mask 找出一组注意力头并将其输出置零，观察 logits 与排名变动。不能据此推断删除任何注意力头都改善生成、长上下文/RAG 正确性或注入防御。

### [Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures](https://arxiv.org/html/2505.09343v1)

v1 的硬件反馈以 LogFMT 在激活传输和非线性附近的转换为例：进入 Hopper 的 Tensor Core 路径前还需回到可计算格式，对数/指数转换和寄存器费用可抵销通信收益。这不是经验证的存储替代，也未成为该配置的常规路径。通信占 SM、跨域互联与多平面拓扑是另有假设的实现判断，不将其解释为新芯片或普遍集群收益。[既有 V3 报告](https://arxiv.org/abs/2412.19437)中 MLA/FP8/MoE 已经公开，不再计本窗增量。

### [Marigold: Affordable Adaptation of Diffusion-Based Image Generators for Image Analysis](https://arxiv.org/html/2505.09358v1)

v1 §§IV–V、Table IV 等把 Stable Diffusion 的同一种 VAE 运行空间用于不同的图像级目标，依赖逐像素完整、干净而语义明确的合成标签，并分别微调法线、表面材质/照明等条件输出。§§VI–VII 展示少步蒸馏及高分辨率代价分支。法线多个测试集合与专门估计器比较，但训练语料、标签语义和额外信息并不恒定；支持避免每项从零训练的受限选择，不等所有致密物理量唯一可解或一个 checkpoint 通吃。只计新任务适配/对照，不把较早单目估计和早期 LCM 当新发。

### [Qwen3 Technical Report](https://arxiv.org/html/2505.09388v1)

v1 §4.1–4.2 区分长 CoT 冷启动、reasoning RL、融合思考/非思考数据的 SFT、通用 RL，以及小模型的离线/在线蒸馏。§评价按模型及模式对比，支持作者已做到的组合，而训练阶段成套变化不能识别哪个步骤必要或最低成本。仅保留报告的实现分支；04-29 的双模式与思考预算不再算新产品。

### [Mini Diffuser: Train a Multi-Task Diffusion Policy on RLBench-18 in One Day with One GPU](https://arxiv.org/html/2505.09430v1)

v1 方法/两级 minibatch 与 Table 1：同一视觉语言条件下并置多个独立加噪 action 样本，mask、按样本归一和局部算子避免样本间读串；主要付费单位变为视觉编码次数与 action denoising 次数两项。RLBench PerAct-18 中约保留 3D Diffuser Actor 的 95% 成功率，作者设备换算训练时间与显存配置不同，兼有 backbone 变化；是真实预算选项的局部比较，不是等配置纯 batching 消融或更快闭环推理。

### [Omni-R1: Do You Really Need Audio to Fine-Tune Your Audio LLM?](https://arxiv.org/html/2505.09439v1)

精确 v1 的 MMAU 实验：Qwen2.5-Omni-7B 用无音频 ARC-Easy GRPO 之后，带音频的 Test-mini 准确率由 65.9% 到 68.2%，有音频 AVQA 路径为 68.6%；另切去测试音频观测文本推理份额。对照支持部分可迁移的是选择题语言推理，不说明新声学能力，也不说明没有听力的信息损失。训练固定简短单选回答、48GB 卡的资源限制，不将该数外推到后续版本新增评估或开放对话。

### [Preserving Plasticity in Continual Learning with Adaptive Linearity Injection](https://arxiv.org/html/2505.09486v1)

v1 Figs.1–5、§3.4 对每个神经元加入可学习线性部分并和固定/普通激活对照，减少非平稳学习中因激活导数接近零引起的更新阻塞；训练适配与 held-out 泛化分开。支持来自 MNIST、CIFAR-10/100、ResNet-18 和所用 off-policy 任务，不外推为 Transformer 大规模 online-continual 训练的稳定性。额外可学习门及适应性在典型算子的实现成本未作生产证明。

### [Flash-VL 2B: Optimizing Vision-Language Model Performance for Ultra-Low Latency and High Throughput](https://arxiv.org/html/2505.09498v1)

v1 Figs.3–4、Table 2、附录 A.3：对动态切片的重叠区域作 implicit semantic stitching，并比较固定图像和动态分辨率变体；附录说明动态分辨率配 SigLIP2 反而见负面效果。细节、重复视觉 token 与 encoder 开销须同时纳入，不从成套训练或不同骨干的榜单推单独 stitching 的收益。局部 2B 的吞吐与准确率不能替代对应服务形状、并发和 tail SLO。

### [WavReward: Spoken Dialogue Models With Generalist Reward Evaluators](https://arxiv.org/html/2505.09558v1)

v1 Fig.2、Table 1–3：直接听语音对话，把同指令多份不同档次的回复同时给训练信号；ChatReward-test 与 RealDialogue 等区分文本内容、显式声学指令和含蓄风格。对满足音高、语速等要求，单看 transcript 不保留被打分的信号。作者结果仍由其标注和采样协议定义，不能用整体分数证明偏好公平、面向所有口音、或该评价反馈已提升真实对话系统。

### [Learning Long-Context Diffusion Policies via Past-Token Prediction](https://arxiv.org/html/2505.09561v1)

v1 §§3–5、Fig.6 与 §7：同 head 预测过去和未来动作，比较 no-history/no-PTP，解决“给了历史但 action head 不用”；以短窗训练视觉 encoder、冻结后缓存长窗帧特征是训练路径，推理仍走视觉编码。推理候选可用历史动作重建一致性重排，仍需多次采样且一致不表示动作物理可行。6 个模拟、4 个实机任务的受限观察；§7 承认下采样/延长 action chunk 换推理费用会损反应性，不能作安全或硬实时证据。

### [BLIP3-o: A Family of Fully Open Unified Multimodal Models-Architecture, Training and Dataset](https://arxiv.org/html/2505.09568v1)

v1 §§3.1–3.3 比较 CLIP/VAE latent 与 MSE/flow matching 的两条轴；不能推断两种 latent 保留同等细节、同计算量或各场景必胜。§§4–5.1 的成品直接复用冻结的 Qwen2.5-VL，仅训练生成分支，4B 与 8B 的数据获得条件也不同。作者把充分的 joint training 留待后续，没有等数据/算力直接证明 sequential 普遍更好。这里只读首版比较，未消费后续 NEXT 分支/GRPO 代码。

### [VTLA: Vision-Tactile-Language-Action Model with Preference Learning for Insertion Manipulation](https://arxiv.org/html/2505.09577v1)

v1 §3.3、Fig.3、Tables 1–2/4：对同一输入从已 SFT 策略采样候选动作，按接近连续参考动作的误差形成 preferred/rejected，再对动作 token 用 DPO，不只奖励 exact token。训练数据来自仿真，Table 4 另比较 DPO 与相应基线；实机 peg-in-hole 验收仍限所测摩擦、配合公差和动作离散法。误差代理小并非接触安全，也未给出通用连续最优控制结论。

### [Real2Render2Real: Scaling Robot Data Without Dynamics Simulation or Robot Hardware](https://arxiv.org/html/2505.09601v1)

v1 Fig.5 与物理实验：扫描重建资产、取真实视频的物体运动、插值与重定向后渲染 RGB+动作，不运行接触动力学。ABB YuMi 的 5 项操控、1,050 次评估，π0-FAST 和 Diffusion Policy 的受测平均量可与 150 次遥操作量级相近。输入仍来自真实扫描/演示，遮挡、需新增接触动力学的变化与渲染域差非可自动产生的新技能；这是扩大训练覆盖手段，不把无仿真解释为无真实数据或部署安全。

### [DataMIL: Selecting Data for Robot Imitation Learning with Datamodels](https://arxiv.org/html/2505.09603v1)

v1 §§4.1–4.3、5–7：datamodel 学估计某先验轨迹子集对目标 held-out 示范 imitation loss 的影响，meta-gradient 代理无需逐子集上机。仿真 MetaWorld/LIBERO 和 OXE 来源的实机评估检查 rollout 成功能否随选择提升，视觉相近样本可能对应相反动作贡献。作者承认估计成本是全量训练的数倍，多数目标单任务；代理损失、采集及验证人群与部署 success 必须分开。

### [LightLab: Controlling Light Sources in Images with Diffusion Models](https://arxiv.org/html/2505.09608v1)

v1 §§3–4、Table 1/Fig.7：在实拍开关光源配对中取线性域差分，分离目标灯和环境光，控制后成套 tone map，作为单图编辑的 paired supervision。固定 base/procedure 比较实拍-only、渲染-only、混合；渲染-only 对真实图像退化，混合相对实拍的 PSNR 平均提升仅 2.2%，全图指标又可能淡化局部反光/阴影。说明可控数据的跨域混合条件，而不是像素物理唯一解、通用 relighting 或任意几何无漂移。

### [Optimized Couplings for Watermarking Large Language Models](https://arxiv.org/html/2505.08878v1)

v1 §2、Theorems 1、3–4 把共享辅助信息与生成符号的耦合放进单次假设检验，控制无水印误报和边际分布失真；对满足最大 token 概率上界的最坏分布推导检测界，§5 的模拟和 WaterBench 另给对照。单次最小熵假设不保证自回归各步独立，§4 的独立序列扩展另有假设；分布失真也不是人类感知质量，不能据此判断任意文本的作者或持久抗改写。仅留检测—保真的评价合同。


### [Block-Biased Mamba for Long-Range Sequence Processing](https://arxiv.org/html/2505.09022v1)

v1 §§3–6/Theorems 1–5 与 Fig.7：S6 的反例限于给定单层、输入和 parameterization；分块限制选择信号跨子空间，输入无关的通道偏置另补表达，训练还单独降低间隔参数的学习率。LRA 结果不等语言模型的同幅提升，SlimPajama 子集只显示受测规模下困惑度与 S6 大致可比。保留有限长序列取舍，不推导普遍 SSM 或 Transformer 的能力顺序。


### [The Larger the Merrier? Efficient Large AI Model Inference in Wireless Edge Networks](https://arxiv.org/html/2505.09214v1)

v1 §§II–VI/Figs.3–5：在输入归一化、激活 1-Lipschitz 等条件下给全连接网输出误差的条件界，扩到 BERT/BART 是代理近似。无线仿真对比全部边缘/本地与固定第 4 层切分下的联合剪枝、上行功率及计算频率，代理与实效间差距可增大；不是硬件部署实测，也不验证传输量化、下行或普遍任务误差上界。仅留资源和失真共同验收的受限证据。


### [A 2D Semantic-Aware Position Encoding for Vision Transformers](https://arxiv.org/html/2505.09466v1)

v1 Methods/Tables 1–2 用局部内容决定二维 patch 的位置表示，比较 APE、2D RoPE 与变更 Q/K 注入的重训对照。证据是 CIFAR-10/100 的 ViT 分类，不验证同一 checkpoint 跨分辨率泛化、开放视觉基础模型或严格平移等变。额外映射和重新训练也计入选择，不把精度改变量归为已证通用位置机制。


### [Adversarial Suffix Filtering: a Defense Pipeline for LLMs](https://arxiv.org/html/2505.09602v1)

v1 §§2–4：在原用户请求被视为良性、目标干扰位于末尾的假设下，用独立预处理比较过滤前后的受测防护和普通任务效用。作者合成配对人口仅支持该威胁设置；误删、额外推理和误判原意仍要独立测。它不替代权限检查或支撑任意输入安全。仅保留防御适用边界，不记录攻击实现、绕过步骤或样本。


### [Language Agents Mirror Human Causal Reasoning Biases. How Can We Help Them Think Like Scientists?](https://arxiv.org/html/2505.09614v1)

v1 §§3.2–3.4/Figs.4–5：Blicket 已知规则空间允许检查选取的试验排除了多少假设，并用固定提供的试验轨迹分开评价探索和推断。§5 Figs.8–9、Fig.15 的测试时假设采样在给定对象组及受测模型下改善部分结果；明确的 GPT‑4o 对照不验证所有模型，增加候选或调用也不保证采到正确假设。已知候选空间和有限预算限制外推；只留实验设计和验收分责，不从合成任务推真人认知或真实科学发现。

## 5. 缺口与下一步

以下外部保留项不用于正面证据、Books 或无遗漏断言。

- 本窗终态保留项：[2505.08803](https://arxiv.org/abs/2505.08803v1)、[2505.08827](https://arxiv.org/abs/2505.08827v1) 和 [2505.08849](https://arxiv.org/abs/2505.08849v1) 的提交下界与 DOI 上界跨日，分别落在 05-13～15、05-14～15、05-14～15。旧日公告未取得；08849 早于周二截点，原路由不能把它锁定为 05-15。不计候选、不评分、不入 Books，也不支持无遗漏判断。只有具名历史公开列表或带可验证公开日期的作者正文可收紧到单日再重开。
- 本窗终态保留项：Hunyuan 停止访问，Google 被停止记录仍未动；仅获得授权方能重开。Z.ai、ERNIE、MiniMax 缺目标日完整的官方历史切片；如有当日官方页面、具名历史提交或原始技术公告，仅恢复相应实体和切片。源缺口不支持“没有其他论文”。
- MLSys 的官方时程不证明会议批次首次公开；新取得带本日公开日期的论文原件，才重开具名事件。

窗外线索：[ServeGen](https://arxiv.org/abs/2505.09999v1) 的 v1 公告夹界落在 05-16 BJT，归 05-17 Daily；本日报不采用其技术或绩效结论。

## 6. 复核

复核者：`/root/audit_may16`（独立日级与 Books 写后复核）；`/root`（分批准入）
结论：通过

复核了 31 个家族的日期、精确 v1、必要证据与处置，重算了原候选和 6 个补入项的公告界；抽核既有主题切片的普通排除项，并追查撤回、修订或安全信号。修正了 08849 的跨日误入、3 条后版题名、半结构检索的 v1 方法和 AMoE 的 GQA/MQA 比较边界。回读 Ch56 实际段落及相邻内容；报告 V3 校验与本次范围空白检查通过。抽核不是全学科召回保证，外部保留项不用于证据或 Books。
