# Daily Research — 2025-02-05

**规范：** V3
**窗口：** 2025-02-04 ～ 2025-02-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:30:51+08:00

## 1. 结论

本窗完成 31 个唯一论文家族的证据审阅与 Books 判断：30 个首发、1 个有实质新增对照的修订；26 项标准审阅、5 项深入审阅。扩大搜索预算不能自动补偿被验证器误剪的正确分支；按题去重也不能排除同源合成训练与评审之间的偏好依赖。固定聚合器也不能由模型数量推断协作增益。内存优化分别改变缓存保留单位、预填充所算的位置、Key 的编码坐标或输入嵌入的存储层级，不能合称同一种 KV 加速。

实际整合 3 个 owner：Ch12 输入表物化、Ch66 合成数据血缘、Ch82 同模型重采样对照。验证器剪枝反例由 Ch79 既有论述承载；其余材料保留具名任务、理论或工程条件，不把局部结果写成通用替代。用户排除、不可恢复的历史切片与未获首发日的候选线索见 §5；不主张该日全学科召回。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与正文日期定点回查；[Deep research](https://openai.com/index/introducing-deep-research/) 的首发、2/3 安全附记及 2/25 system card 分为不同事件 | 已检查 | 只限相关主题与公开原件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 模型/Agent/防御主题；[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) 原页标 2/3，后续修订从 2/5 起 | 已检查 | 不从当前索引反推全站历史 |
| SRC-GOOGLE-AI | DeepMind 模型/系统和 Research 相关切片；[Responsible AI 年度报告公告](https://blog.google/innovation-and-ai/products/responsible-ai-2024-report-ongoing-work/)结构化首发 2/4 17:15 UTC，转北京时间已是 2/5；[Gemini 2.0 更新](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)原页标 2/5。按用户要求不访问指定排除项 | 已检查 | 不含用户明确排除项 |
| SRC-META-AI | [Meta Frontier AI Framework 首发公告](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/)结构化首发 2/3 20:00:51 UTC = 2/4 北京时间；其现行政策 PDF 链接已跳到 Version 2 | 受阻 | 首发说明已核；2025 首版政策全文缺失，不得用 Version 2 补写 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/) 模型/多模态/长上下文与相邻官方 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[1M](https://qwenlm.github.io/blog/qwen2.5-1m/)、[Max](https://qwenlm.github.io/blog/qwen2.5-max/) 的 1/26–28 条目回查 | 已检查 | 无核实到本窗新增官方技术发布；不把第三方 Qwen 应用记为 Qwen 首发 |
| SRC-DEEPSEEK | [DeepSeek 新闻](https://deepseek.com/en/news/) 与[API 发布日志](https://api-docs.deepseek.com/updates/)；[R1](https://deepseek.com/en/news/deepseek-r1/) 1/20 与本窗区分 | 已检查 | 不等于第三方部署公告穷举 |
| SRC-MOONSHOT | [Kimi 平台更新](https://platform.kimi.com/blog/posts/changelog) 和 [Kimi k1.5 技术仓](https://github.com/MoonshotAI/Kimi-k1.5) 长上下文、Agent 主题；未定位本窗新技术正文 | 已检查 | 公开更新记录不能证明未披露活动 |
| SRC-TENCENT-HUNYUAN | 全来源按用户要求不访问、不用镜像替代，不进入本窗计数或覆盖断言 | 受阻 | 用户排除范围，不是零命中 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research) 与 [GLM-4 官方仓](https://github.com/zai-org/GLM-4) 架构、训练、推理、Agent 主题及版本记录 | 受阻 | 当前官网与版本记录未定位本窗技术发布，缺该日原始目录或等价官方公告 |
| SRC-BYTEDANCE-SEED | [公开论文目录](https://seed.bytedance.com/en/public_papers) 与 ByteDance 作者 [OmniHuman-1 项目页](https://omnihuman-lab.github.io/)、同期公告联合恢复 | 已检查 | 区分项目预备提交、公开网页与公开论文 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 和 [官方仓](https://github.com/PaddlePaddle/ERNIE) 查文心模型/训练系统，4.5 技术稿属于 2025 年 6 月 | 已检查 | 未定位本窗有原文的新增事件 |
| SRC-XIAOMI-MIMO | [MiMo 官方模型仓](https://github.com/XiaomiMiMo/MiMo) 公告从 2025 年 4 月的首次模型开放开始 | 不适用 | MiMo 模型发布尚未开始 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog) 和 [MiniMax-01 作者仓](https://github.com/MiniMax-AI/MiniMax-01) 模型/长上下文主题 | 已检查 | 定点核对窗外 MiniMax-01 首发；无核实到窗内技术原件 |
| SRC-ARXIV | [2/4 历史官方 cs/recent 切片](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0)；十二类主题与 DataCite 精确 ID 边界补检，OAI 修订信号结合原始快照确认 DINO-WM v2；详见[发现记录](../_sources/daily-20250205/DISCOVERY.md) | 受阻 | 本窗主题扫描和 31 家族日期已核；官方切片只露前 575/962，无法确认个别精确首稿公告日，见 §5 |
| SRC-OPENREVIEW | 具名首公开补查，不扫描会议或用户排除帖；[RandLoRA 官方根帖存档](https://web.archive.org/web/20250321160205id_/https://openreview.net/forum?id=Hn5eoTunHN)同核心正文早于本窗 arXiv | 已检查 | 排除 2/4 重复；不从此重建 OpenReview 全站或更早日期 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Understanding Why Adam Outperforms SGD: Gradient Heterogeneity in Transformers](https://arxiv.org/html/2502.00213v1) | 2025-02-04 | 给自适应优化与 SGD 的差异增加梯度异质性这条解释轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fast Solvers for Discrete Diffusion Models](https://arxiv.org/html/2502.00234v1) | 2025-02-04 | 离散状态的跳跃强度可先估中间状态再校正，实现有条件的二阶离散化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Beyond the Permutation Symmetry of Transformers](https://arxiv.org/html/2502.00264v1) | 2025-02-04 | Attention 的协同旋转扩展合并前可保持函数不变的匹配空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Scaling Flaws of Verifier-Guided Search in Mathematical Reasoning](https://arxiv.org/html/2502.00271v1) | 2025-02-04 | 正确分支可在中间剪枝全部丢失，大预算下覆盖反落后于重复采样；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79 搜索式规划的边界](../../../../books/part-07-agent/79-planning.md#search-based-planning-的边界) |
| [ChunkKV](https://arxiv.org/html/2502.00299v1) | 2025-02-04 | 连续块作逐出单位、跨层借用位置选择而非 KV 值；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Collider](https://arxiv.org/html/2502.00340v1) | 2025-02-04 | 从损失掩码走到可执行的反向行压缩，梯度支持也随之变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Masked Generative Nested Transformers with Decode Time Scaling](https://arxiv.org/html/2502.00382v1) | 2025-02-04 | 掩码生成迭代按阶段使用共享嵌套宽度与已提交 token 缓存；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MQuant](https://arxiv.org/html/2502.00425v1) | 2025-02-04 | 模态异质激活使用静态量化尺度，以注意力语义不变的重排减少切换成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PolarQuant](https://arxiv.org/html/2502.00527v1) | 2025-02-04 | Post-RoPE 成对 Key 改用极坐标编码，查询内积可合并角度查表；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [M+: Extending MemoryLLM with Scalable Long-Term Memory](https://arxiv.org/html/2502.00592v1) | 2025-02-04 | 固定模型活跃记忆容量，超出的潜在记忆可由共训检索器选回；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Strengthening Generative Robot Policies through Predictive World Modeling](https://arxiv.org/html/2502.00622v1) | 2025-02-04 | 把行为克隆动作提议与用探索数据训练的后果模型分开，在线再选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CollabLLM](https://arxiv.org/html/2502.00640v1) | 2025-02-04 | 将当前回复的学习信号改为多轮任务和交互结果而不只评下一轮；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Avoiding exponential reward-scale dependence in RLHF](https://arxiv.org/html/2502.00666v1) | 2025-02-04 | 在给定在线偏好模型下探索比较概率而非难估的极端奖励差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rethinking Mixture-of-Agents](https://arxiv.org/html/2502.00674v1) | 2025-02-04 | 同聚合器、同提案数下，多模型混合不稳定胜过最强 proposer 多次采样；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-MULTI-AGENT`，[Ch82 先建立单 Agent 基线](../../../../books/part-07-agent/82-multi-agent.md#先建立单-agent-baseline) |
| [How Contaminated Is Your Benchmark?](https://arxiv.org/html/2502.00678v1) | 2025-02-04 | 对固定样本比较微调前后的成对表示结构，诊断已控污染比例而不对单题下判定；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Huff-LLM](https://arxiv.org/html/2502.00922v1) | 2025-02-04 | FP16 权重通道内保持无损压缩，靠近计算单元解码来换内存层级带宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OmniHuman-1](https://arxiv.org/html/2502.01061v1) | 2025-02-04 | 条件强度和有效配对覆盖约束不同，弱可用样本仍可进入同一视频生成训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FastKV](https://arxiv.org/html/2502.01068v1) | 2025-02-04 | 浅层全量计算、深层位置选择与持久缓存预算独立；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GFM-RAG](https://arxiv.org/html/2502.01113v1) | 2025-02-04 | 将可迁移的查询条件图检索器与每个语料独有的图索引分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DeepRAG](https://arxiv.org/html/2502.01142v1) | 2025-02-04 | 在子问题层比较检索与参数回答，并把最少检索的可答路径蒸馏为在线决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoRA-One](https://arxiv.org/html/2502.01235v1) | 2025-02-04 | 首轮全梯度的谱子空间作为低秩初始化，预条件化的收益随秩与任务而变；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Trajectory World Models for Heterogeneous Environments](https://arxiv.org/html/2502.01366v1) | 2025-02-04 | 分开时间轴和可变传感/动作变量轴建模，以混合轨迹学习可迁移的转移先验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Explaining Context Length Scaling and Bounds for Language Models](https://arxiv.org/html/2502.01481v1) | 2025-02-04 | 分解长上下文降低的 Bayes 风险与有限数据学习更多特征的代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Preference Leakage](https://arxiv.org/html/2502.01534v1) | 2025-02-04 | 即便不同学生 checkpoint，裁判可偏好由相关生成器训练出的答案形式；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 先核局部比较](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先核局部比较的来源顺序与质量差额) |
| [ReGLA](https://arxiv.org/html/2502.01578v1) | 2025-02-04 | 受控偏置揭示遗忘门的饱和问题，refining gate 与归一化可缓解而非取代 softmax；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SubTrack-Grad](https://arxiv.org/html/2502.01586v1) | 2025-02-04 | 用残差的一阶方向更新投影子空间，替代每次重做整个梯度谱分解；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Improving Transformer World Models for Data-Efficient RL](https://arxiv.org/html/2502.01591v1) | 2025-02-04 | 用真实经验暖启再消费想象样本，并改为各时间步联合预测整块空间表征；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Reinforcement Learning for Long-Horizon Interactive LLM Agents](https://arxiv.org/html/2502.01600v1) | 2025-02-04 | 状态化交互训练的 completed rollout 用同题 leave-one-out baseline，减少额外 value 网络；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Probabilistic Inference Approach to Inference-Time Scaling](https://arxiv.org/html/2502.01618v1) | 2025-02-04 | 按近似似然随机重采样分支而非每步最大化验证分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Scaling Embedding Layers in Language Models](https://arxiv.org/html/2502.01637v1) | 2025-02-04 | 训练共享辅助生成器、部署物化最长因果后缀 embedding，将容量移到主干 FLOPs 之外；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-EMBEDDING`，[Ch12 组合输入表示](../../../../books/part-02-model/12-embedding.md#从-token-row-到-hashed-n-gram-capacity) |
| [DINO-WM: World Models on Pre-trained Visual Features Enable Zero-shot Planning v2](https://arxiv.org/html/2411.04983v2) | 2025-02-04 | 重要修订：新增 Reach 环境及 Push-T 训练/可见性消融；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Scaling Flaws of Verifier-Guided Search in Mathematical Reasoning](https://arxiv.org/html/2502.00271v1)

v1 [§4.1–4.2](https://arxiv.org/html/2502.00271v1#S4) 在 GSM8K、MATH500 及留出难度上比较 DeepSeekMath-7B/Mistral-7B 的 outcome/process verifier 束搜索和重复采样，三次运行按**完成轨迹数**对齐。小样本搜索占优；增大样本时重复采样可反超。同一个完成轨迹数并不对齐所有生成 token、验证成本或时间，coverage 是至少一条正确，不是系统最后选中正确答案的比例。[§5.1–5.3](https://arxiv.org/html/2502.00271v1#S5) 在失败 OVM 束搜索中区分“没有候选可延伸到正确答案”和“有候选但全剪掉”；表 2 后者约占 77–89%。部分路径标签来自 4/16 条后续样本，可能漏标；不等真实可行域的 oracle，亦不支持一切 verifier 或一切任务会失效。[§7](https://arxiv.org/html/2502.00271v1#S7) 未测试更大的验证器与验证数据。Ch79 的剪枝、预算与验证器质量，以及错误剪枝可丢唯一有效路径，已覆盖这一设计边界；Ch7 另解释 pass@k 和最后选中率差异。

### [ChunkKV](https://arxiv.org/html/2502.00299v1)

v1 [§3.2–3.3](https://arxiv.org/html/2502.00299v1#S3.SS2) 由近端 query 的注意力分数聚合固定连续块，并保留近端窗口；“语义块”在实现上不是句法/语义解析。相邻层选取位置较相似时复用标号，本层仍读取各自 KV。[§4.2–4.3、§5.1](https://arxiv.org/html/2502.00299v1#S4.SS2) 的 LongBench 相同缓存预算比较与块长变化支持块保留可行，但不是所有分项都超过完整缓存。性能只在 Llama-3-8B-Instruct、A40、FlashAttention 2、batch 1、每配置十次平均测得；缓存索引构造、gather、复用失配与并发下的净延迟仍需另验。这一 v1 的固定块方案只作 Ch45 工程例，不新增长期规则。

### [Collider](https://arxiv.org/html/2502.00340v1)

v1 [§3.1–3.2](https://arxiv.org/html/2502.00340v1#S3) 指出移除预测位置的 loss 不阻止后续保留位置经因果 Attention 反传到较早位置；通过反向时切断部分注意力梯度及沿序列维压紧保留行，常见梯度矩阵可改为更小的 dense GEMM。此处是**近似训练更新**而非相同 loss mask 的精确加速，前向仍完整且依赖保存变量和图改写。[§4.1、§6](https://arxiv.org/html/2502.00340v1#S6) 对比 Rho 类 token 筛选与普通训练，在 TinyLlama-1.1B、Qwen2.5-1.5B 与 Phi-1.5-1.4B 上有限成立；最优训练超参会改变，不把等任务质量普遍化。Ch28 已区别 loss mask 与注意力连接；这份特定反向图实现留在报告。

### [PolarQuant](https://arxiv.org/html/2502.00527v1)

v1 [§3.1–3.3](https://arxiv.org/html/2502.00527v1#S3) 用 RoPE 同转的两个 post-RoPE Key 分量组成二维向量，分别量化半径和角度；内积再将 query 分量与少量角度原型的值预置为 lookup，融合入块内计算。它仍是有损 Key 表示，不等同于对 Value 或任意头做无损旋转。[§4.1–4.2](https://arxiv.org/html/2502.00527v1#S4) 在 Llama-3.1-8B-Instruct 的 LongBench 及短上下文任务核查质量与有效位宽；A800-SXM4-80GB 的 QK 微基准不是服务端到端，3-bit 切片也不保证各任务无损。只记录这一有专用核的编码选择，不把结果写进 Ch45/Ch49 的通用能力声明。

### [Strengthening Generative Robot Policies through Predictive World Modeling](https://arxiv.org/html/2502.00622v1)

v1 [§II–III](https://arxiv.org/html/2502.00622v1#S2) 的模仿策略只提出 action chunk；单独训练的动力学模型另读演示及离开专家轨迹的探索，按预测后果给提议排序或作局部优化。[§IV、附录 C](https://arxiv.org/html/2502.00622v1#S4) 的模拟和有限实物平面推物，有条件地胜过行为克隆；模拟状态、视觉 rollout 和真实执行不能合并，更长 horizon 或候选数还会增加误差和计算。原实验没有语言控制，也没有真实环境安全保证，作为 Ch26 已有“提议→预测→真环境确认”路线的任务级实例留档。

### [CollabLLM](https://arxiv.org/html/2502.00640v1)

v1 [§3–5](https://arxiv.org/html/2502.00640v1#S3) 从固定交互前缀发散模拟后续几轮，将末端任务、交互与 token 代价聚合成当前响应学习信号；用户模拟器拥有隐含目标，线上 assistant 并不因此读到真目标。对照包含原始与显式主动提示的 baseline、以及缺少多轮奖励的配置；[§6](https://arxiv.org/html/2502.00640v1#S6) 另有 201 位参与者的所选短任务实验，和训练中的模拟/LLM judge 不是同一人口。支持所测任务中的协作变化，不能认证任意用户偏好、长周期体验或“多问一步”一定更有效；模拟分支、评估、奖励与训练各要付费。不扩展 Ch31 现有泛化结论。

### [FastKV](https://arxiv.org/html/2502.01068v1)

v1 [§3.1–3.2、§3.6–3.7](https://arxiv.org/html/2502.01068v1#S3) 把写入缓存时的 GQA 分组逐出与中层按注意力选择活跃 hidden rows 解耦；浅层仍传播全上下文，深层只运算所选行。它不把中层选出的 2048 位置与每组最多缓存的 512 项混为一谈，也不从首层重做全 prefill。[§4.1–4.3](https://arxiv.org/html/2502.01068v1#S4) 的 Llama-3.1-8B/Mistral-Nemo 长文质量及 Llama-3.1-8B-Instruct 单 A100 性能是各自的对照；深层被删位置不能以后再恢复，精度随层位和预算而变，较低 TTFT 不是多并发 SLO。仅留特定 TSP 版本及对照，未改 Ch45。

### [DeepRAG](https://arxiv.org/html/2502.01142v1)

v1 [§3.1–3.4](https://arxiv.org/html/2502.01142v1#S3) 分开停止、分题和每题是否查证据；离线分支树计算有正确末答且查找次数较少的轨迹，模仿并用 calibration pairs 强化决策，线上不是每步现跑二叉树。[§4.2–4.4、§5.1、§5.5](https://arxiv.org/html/2502.01142v1#S4) 比较固定检索、无检索及较强 adaptive baselines，兼顾所测问答质量与检索次数。次数未计全链延迟、索引成本或误检索风险；末答正确和检索少也不能证明中间取证充分。保留为 Ch76 的策略蒸馏实例，避免与实际取证或可信索引选型混作一个门。

### [Preference Leakage](https://arxiv.org/html/2502.01534v1)

v1 [§3.2、§4.1–4.2](https://arxiv.org/html/2502.01534v1#S4) 固定 30,000 条指令及 Mistral-7B/Qwen-2.5-14B 两类学生底座，分别用 GPT-4o、Gemini-1.5-flash、Llama-3.3 的合成答案 SFT，再用不同 judge 交叉评价 Arena-Hard 和 AlpacaEval 2.0；保留 100 个 AlpacaEval 问题的独立三人标注。差分测的是这批学生/评委的相对偏好，不是绝对质量或偏好成因识别。表 1 GPT–Gemini 的正差额较大，GPT–Llama 组合可接近零或反向；[§5.1、§5.4](https://arxiv.org/html/2502.01534v1#S5) 进一步测试继承/同系列及对学生身份的识别，后者表现不支持把泄漏都归为显式识别。不能证明所有训练题都不重合，或换不同厂商就自动无偏。Ch66 在 self-PIR 旁新增数据生成链—学生—裁判的分开登记及独立质量参照。

### [Scaling Embedding Layers in Language Models](https://arxiv.org/html/2502.01637v1)

v1 [§3.1–3.3、Algorithm 2](https://arxiv.org/html/2502.01637v1#S3) 令在每个 token 位置命中最长已收录因果后缀，训练共享辅助 Transformer 与主干一起学习，推理把已知后缀输出物化到 CPU/NVMe，未命中仍读普通 token 行；不改基础分词和输出词表，也不同于把每个命中短组合相加。[§4.2 表 2](https://arxiv.org/html/2502.01637v1#S4.SS2) 200B token 训练下，带 1B 后缀及 1.8B 辅助模型的 1B 主干与 1.9B 基线平均 PPL 14.581/14.598，非等训练计算、非下游任务保证。§3.3 的 2048 维 16-bit、1B 项 NVMe 表约占 7.7 TB；取回 GPU 的微基准不支持真实并发或服务 SLO。Ch12 已新增最长后缀/训练物化分支与普通 embedding 回退。

### [MQuant](https://arxiv.org/html/2502.00425v1)

v1 [§3](https://arxiv.org/html/2502.00425v1#S3) 以视觉/文本分开静态标定，在计算布局中使同模态 token 连续，保存原 Attention 的位置与可见关系，再处理旋转造成的权重异常值；不是任意重排因果序列。§4 表 2–4 的五个 MLLM、OCR 与问答质量，以及单独 Qwen2-VL-7B BF16/AWQ/W4A8 和 MSQ+AIFS 测试，支持校准粒度与执行布局联合设计，不能把不同原生实现的总差额归给某个组件。仅报告该联合量化配置，不以 2025 W4A8 数据证明当前部署硬件性能。

### [M+: Extending MemoryLLM with Scalable Long-Term Memory](https://arxiv.org/html/2502.00592v1)

v1 [§3.2](https://arxiv.org/html/2502.00592v1#S3.SS2) 将溢出 MemoryLLM 短期池的 latent 另存，推理为各层检索少量相关潜在向量，查询和记忆投影器与记忆状态兼容地训练；它不直接延长基础 checkpoint 的完整 attention context。[§4.1–4.5](https://arxiv.org/html/2502.00592v1#S4) 的 LongBook QA、长期记忆注入、GPU 容量表与检索消融，绑定 Llama-3.1-8B、固定活跃 12,800 memory tokens 与 2,048 生成窗；SnapKV、另尺寸长窗与继续训练基线也不是统一算力实验。长时保留不证明准确复原全部原文，不省去训练、后备存储和检索成本；仅作 Ch22 的模型内部潜在记忆实例。

### [Rethinking Mixture-of-Agents](https://arxiv.org/html/2502.00674v1)

v1 [§3、表 1/3](https://arxiv.org/html/2502.00674v1#S3) 固定六候选、聚合器和任务，比较领域内最强 proposer 的六次输出和异构模型的混合输出。AlpacaEval 2.0 以 Qwen1.5-110B-Chat 聚合，基于 LLM 裁判的长度调整胜率，非人工真值；MMLU、CRUX、MATH 的 task-best 又依该任务上能选对模型。[§4.2、表 6/7](https://arxiv.org/html/2502.00674v1#S4.SS2) 保留混合任务里质量相近但专长互补时的小幅异构优势，也有相近质量混合仍不占优的 MMLU 反侧。质量与候选多样性变化不能独立归因；候选数相同不保证实际 tokens/QPS/费用相同。Ch82 补入同一最强模型重采样的配对基线，而不规定总是单模型获胜。

### [OmniHuman-1](https://arxiv.org/html/2502.01061v1)

[作者同日公开项目页](https://web.archive.org/web/20250204104017id_/https://omnihuman-lab.github.io/)保留 2/4 的技术摘要及该论文链接；v1 [§3.3、§4.1、§4.3](https://arxiv.org/html/2502.01061v1#S3.SS3) 的可用音画/姿态配对只有全部人像视频的一部分，较弱条件使其余视频仍能训练共享生成器，强条件过多反而使弱条件分支缺少练习。条件配比比较、公开视频以及 FID/FVD/口型代理只支持所测数据和人像动画设置；不与独立人核、任意风格质量或生成真实性混用，也不提供身份冒用的操作方法。Ch24 按具体生成条件解释，本文比例与数据集实例仅报告。

### [GFM-RAG](https://arxiv.org/html/2502.01113v1)

v1 [§3.1–3.3](https://arxiv.org/html/2502.01113v1#S3) 用同一语义编码器对齐问句、实体和关系， query-dependent 消息传递先给实体打分再连到段落；训练先做图补全再做有标签支持文档检索。三份 multi-hop QA 与 [§4.6](https://arxiv.org/html/2502.01113v1#S4.SS6) 七份新域的无微调 R@5 对照支持**迁移检索权重，不迁移新域索引**。仍须每域生成并维护 KG，噪声、覆盖、建图调用/储存和运行成本不能由 8M 参数或 R@5 证明。仅报告这组检索器与图构建绑定的对照，不改 Ch76。

### [LoRA-One](https://arxiv.org/html/2502.01235v1)

v1 [§2.1、§3–4](https://arxiv.org/html/2502.01235v1#S3) 在低秩目标、输入集中性及所列预训练假设下，把一步全梯度的领先奇异子空间用作初始化；非线性的 GLM 另有支持条件，不能说任意深网只更新一步便训练完成。[§5](https://arxiv.org/html/2502.01235v1#S5) GLUE、Llama-2-7B 的 GSM8K/HumanEval 与 LoRA/LoRA-GA 等对照，有低秩不用预条件器相当或更好的反侧。一次完整梯度、谱分解和训练状态开销不因 adapter 小消失；这是可选初始化的实证，不重写 Ch30 的通用 LoRA 保证。

### [Trajectory World Models for Heterogeneous Environments](https://arxiv.org/html/2502.01366v1)

v1 [§2–4](https://arxiv.org/html/2502.01366v1#S4) 拆开两类关系：每个变量沿时间因果聚合历史，同一时刻在变量间传播，再联合预测下一状态；相较在固定向量里填零或顺序预测每个变量，能让传感/动作个数不同的轨迹共用模型。[§5.1–5.3](https://arxiv.org/html/2502.01366v1#S5) 有小规模未见重力/杆数的零样本例、三个环境共 75 组同环境跨策略分布的转移对照，以及 DOPE OPE；混合轨迹预训练对 MLP 可负迁移，TrajWorld 在 Regret@1 也未全胜。绑定低维状态和被测 schema，不证明跨任意真实机器或物理安全。作为 Ch25 下的混合 schema 方案报告，不改通用论述。

### [ReGLA](https://arxiv.org/html/2502.01578v1)

v1 [§3.1–3.3](https://arxiv.org/html/2502.01578v1#S3) 分别调特征映射、方差归一与额外 refining gate；后者针对普通 sigmoid 遗忘门在极端区间的梯度饱和。[§4.1、§5.1/5.3](https://arxiv.org/html/2502.01578v1#S4) 用 Pythia-160M 类架构的 WikiText 预训练/继续训练、极端初始化和消融检验，有限缩小与 softmax 差距，scratch 仍总体有差距，继续训练 PIQA/HellaSwag 也非全胜。只把此作为 Ch22 有界的 recurrent gate 设计对照，不外推长窗通用能力。

### [Improving Transformer World Models for Data-Efficient RL](https://arxiv.org/html/2502.01591v1)

v1 [§3.3–3.6](https://arxiv.org/html/2502.01591v1#S3.SS3) 用真实数据暖启 policy，再从真实和想象经验训练；按 timestep 联合预测下一空间 token block，改变下一帧内部的信息可见性，而不让预测读取未来真帧。[§4.1/4.3/4.5](https://arxiv.org/html/2502.01591v1#S4) 逐步加 Dyna warmup、图块 tokenizer 和 block teacher forcing；有限 Craftax-classic 样本效率与消融不能唯一归因于其中一项，规模和计算预算也有变。保留 Craftax Full 的外推边界；只报告有条件地减少逐空间 token 自回归预测压力的实例。

### [Reinforcement Learning for Long-Horizon Interactive LLM Agents](https://arxiv.org/html/2502.01600v1)

v1 摘要称 M-PPO，正文 [§4.2](https://arxiv.org/html/2502.01600v1#S4.SS2) 称 LOOP；同一题的多条完整轨迹用其他轨迹回报均值作基线，按旧策略概率设每 token/turn/trajectory 权重并测试不同配置，减少独立 value model，不消除 rollout、环境和旧 logprob 开销。[§5.2–5.4](https://arxiv.org/html/2502.01600v1#S5.SS2) 的 AppWorld benign 测试对比 SFT、DPO、GRPO、RLOO 和 learned-critic PPO，后者还需另调参；五次评估复用已选开发集 checkpoint，不是五次独立训练。仅是 Ch32 下的确定仿真和叶端回报经验，不给真实环境操作能力、安全或权限保证。

### [A Probabilistic Inference Approach to Inference-Time Scaling](https://arxiv.org/html/2502.01618v1)

v1 [§4.1–4.2](https://arxiv.org/html/2502.01618v1#S4) 将过程评分作为近似似然，分段生成、按权值随机重采样粒子，区别于持续取最高分分支；没有真后验保证，也会因错误打分集中。[§5.1–5.4](https://arxiv.org/html/2502.01618v1#S5) 比较 WBoN、DVTS 的模型生成数预算，含 MATH500/AIME 切片；不同 PRM、权值聚合和预算会改变曲线。论文没有把普通 beam search 作同设置直接对照；“同生成数”也没对齐实际 token、所有评分和延迟。只报告数学题上的可比较候选策略，不将其与前述 beam 反例硬配对或推作通用替代。

### [Understanding Why Adam Outperforms SGD: Gradient Heterogeneity in Transformers](https://arxiv.org/html/2502.00213v1)

v1 [§4.1–4.6、§5](https://arxiv.org/html/2502.00213v1#S4) 在局部微调区间、Hessian Lipschitz 且近似块对角条件下，将各块梯度量级不均与曲率不均分开讨论，并以对应范数比较梯度与符号方向的界；实验是经过学习率搜索、启用 momentum 的 Adam/SGD/SignSGD/RMSProp，在 RoBERTa、ViT、ResNet 等有限任务上检验。用来理解何时固定全局步长不合，不证明梯度异质性是 Adam 在任意预训练中占优的唯一因果；本窗不改 Ch28。

### [Fast Solvers for Discrete Diffusion Models](https://arxiv.org/html/2502.00234v1)

v1 [§4–5](https://arxiv.org/html/2502.00234v1#S4) 将跳跃过程的步内预测与校正分开；其中 θ-trapezoidal 的二阶 KL 项依赖正向过程收敛、强度光滑有界及估计误差条件，不能替代完整学得分布的误差。θ-RK-2 的结论另有条件。[§6.2–6.3](https://arxiv.org/html/2502.00234v1#S6) 在固定 RADD/MaskGIT score 和函数查询数下对比 Euler/τ-leaping 等，极少查询时普通并行 MaskGIT 仍有优势；查询数不是同壁钟、GPU 占用或质量级别。只报告离散采样器的条件对照，未改 Ch24。

### [Beyond the Permutation Symmetry of Transformers](https://arxiv.org/html/2502.00264v1)

v1 [§3.2、§4.2](https://arxiv.org/html/2502.00264v1#S3.SS2) 的可用自由度是各头内 Q/K 协同旋转保持内积，V 与输出投影反向配对；不是任意旋转整个残差流、不同位置编码或任意 checkpoint。先在等价空间降低参数距离再融合。[§5、表 1/2](https://arxiv.org/html/2502.00264v1#S5) 比较 RoBERTa/DeBERTa 的任务融合及 ViT，保留原任务分类头的条件不能改称共享全部功能，参数距离与下游质量也不是同一指标。保留作 Ch15 参数等价的有限应用，不写普适合并结论。

### [Masked Generative Nested Transformers with Decode Time Scaling](https://arxiv.org/html/2502.00382v1)

v1 [§4、§5](https://arxiv.org/html/2502.00382v1#S4) 将共享子网分给粗到细的掩码迭代，已解除掩码且不会再改的 token 进入缓存；不同宽度的通道可见性与承诺条件限定复用，它不能迁移到会重采已提交 token 的去噪器。同数据/相近训练设置的 ImageNet 256、UCF101、Kinetics600 对照和调度消融支持少量大网步骤可用，宽度、蒸馏、tokenizer、CFG 与缓存开销须分开。仅报告该版本的生成动作与计算分配，不新增 Ch24 的普遍优胜规则。

### [Avoiding exponential reward-scale dependence in RLHF](https://arxiv.org/html/2502.00666v1)

v1 [§4.1–4.3](https://arxiv.org/html/2502.00666v1#S4) 指出 Bradley–Terry 极端奖励差下比较概率会饱和，最弱对手并不自动构成高信息对照。SE-POPO 在可实现偏好类、覆盖和 KL 约束等条件下，以比较空间探索给出非指数依赖的界；[§4.4、§5](https://arxiv.org/html/2502.00666v1#S5) 的轻量实现、有限 synthetic/benchmark 比较不能验证现实标注满足同一人群与可实现性。采样、标注和可用参考策略仍有成本；本窗不把样本界改成通用 RLHF 收敛或训练加速。

### [How Contaminated Is Your Benchmark?](https://arxiv.org/html/2502.00678v1)

v1 [§2–4、表 1](https://arxiv.org/html/2502.00678v1#S3) 固定评估样本，比较针对这批样本微调前后 hidden embedding 的 kernel 相似矩阵，对已知 seen/unseen 比例人工混合，检验随比例单调、同比分组稳定，并与 PPL、Min-K、FSD 等聚合比较。依赖可更新 checkpoint、可取 hidden、同分布参考和带宽/优化条件；分布变化或模型反应也会改变矩阵。不能将相关或排序反演成未知训练语料的真实污染比例、识别每个样本或代替血缘去重。仅报告控制实验与诊断代价，未扩 Ch66。

### [Huff-LLM](https://arxiv.org/html/2502.00922v1)

v1 [§3.1–3.2](https://arxiv.org/html/2502.00922v1#S3) 将 FP16 权重拆成窄位字段并按熵编码，符号位直存，压缩布局穿过多级存储，在流水计算前解回原权重位模式。[§4–5](https://arxiv.org/html/2502.00922v1#S5) 有多 checkpoint 压缩率比较和带/不带 decoder 的两类加速器模拟；并行 decoder 的 CAM 面积、字流对齐与带宽压力改变结论。保的是权重位，不认证端到端执行的浮点位级复现，也不是普通 GPU 上的实测。只报告硬件这一有损量化之外的具体选择。

### [Explaining Context Length Scaling and Bounds for Language Models](https://arxiv.org/html/2502.01481v1)

v1 [§2–3](https://arxiv.org/html/2502.01481v1#S3) 分开更多相关上下文可降低的 Bayes 误差与有限训练样本下估计更多特征的代价；在内在特征规模、拟合/过拟合等假设下，验证损失可出现数据量相关的最优截断。[§4.3/4.5](https://arxiv.org/html/2502.01481v1#S4) 的加权稀疏奇偶任务、固定样本规模及非重合验证支持条件反例，不给任意真实语料、Transformer 或线上检索选择一个解析长度，部署时新增无关上下文是另一个问题。只报告该有界理论与设计警示。

### [SubTrack-Grad](https://arxiv.org/html/2502.01586v1)

v1 [§3–4](https://arxiv.org/html/2502.01586v1#S3) 用未被低秩梯度投影解释的残差信息构造秩一方向，平滑更新 basis，优化器状态保持在投影坐标而不是将模型参数冻结成固定 adapter；收敛分析仍有简化条件。[§5](https://arxiv.org/html/2502.01586v1#S5) 的 RoBERTa/GLUE 与 60M–3B Llama 训练切片，对 GaLore、BAdam、full-rank 等分别核质量/内存/时间；3B 有相对 GaLore 节约但仍慢于 full-rank。低秩更新的求解、重投影、不同时钟和未计评估有费；只报告该 optimizer 实现，未改 LoRA 或分布式训练通则。

### [DINO-WM: World Models on Pre-trained Visual Features Enable Zero-shot Planning v2](https://arxiv.org/html/2411.04983v2)

仅审本窗修订。2024 年 [v1 §4.1、图 3/表 1](https://arxiv.org/html/2411.04983v1#S4) 已有冻结 DINOv2 空间 patch 特征上的动作条件预测、视觉目标规划和五套环境；并非 v2 重新首发。2/4 [官方 abs 原页存档](https://web.archive.org/web/20250204040815id_/https://arxiv.org/abs/2411.04983)已显示精确 v2 和六环境摘要，联合适用的 replacement 日程限定北京时间 2/4。[v2 §4.1、表 1](https://arxiv.org/html/2411.04983v2#S4) 新增 Reach，仍有 Maze/Wall 上 DreamerV3 高于本法的反侧；Reach 的成功率不能与 Rope/Granular 的距离指标直接合并。新增 [附录 A.4 表 5–7](https://arxiv.org/html/2411.04983v2#A1.SS4) 的 Push-T 训练数据量、因果 mask 和 decoder loss 对照中，单步历史 mask 结果相同，却在较长历史出现明显差距。它支持在多步训练中检查目标观察的可见性，不证明所有无重建方法均支配像素损失、模型可迁移到真实执行或不同任务同等提高。修订增加的是特定环境/消融证据，未提出与 v1 不同的长期机制，留在报告。

## 5. 缺口与下一步

无尚可执行的本窗工作。以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言；取得具体原件或许可才定点重开：

- **arXiv 原榜覆盖。** 同期原榜只保有 Tuesday 575/962 条；主题补检和精确 DOI 日期包络恢复了本窗中的具名材料，但不替代其余原榜位置或原始 Replacements。后续如取得同期余页或带精确版本的作者发布，只筛与本项目主线相关的新增或修订信号，不重跑已验收材料。
- **[Pushing the Limits of BFP on Narrow Precision LLM Inference](https://arxiv.org/abs/2502.00026v1)**：正文可读，精确 v1 提交与登记的允许区间却跨 1/22～2/4，北京日期不能限定。需找到带此 ID 的历史官方公告条目，或带同核心完整正文、精确公开日期的作者材料；会议信息的标题排期不够。只重开该题的日期归属。
- **[Meta Frontier AI Framework](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/)**：首发公告已定窗；目前取得的是 2025 公告和后来 Version 2，缺原年度精确版本的详细发布门/缓解判据。不把后版治理条款或风险分类当首发披露。仅在找到同期官方原件或有日期的原 PDF 存档时，定点复核 2025 年规范的实际变化，不将治理公告当技术验证。
- **[智谱研究目录](https://www.zhipuai.cn/zh/research)**：现有官方原件未恢复可枚举的 2/4 目录，未定位到有关的可取原文；需要这一自然日的 Research 内容存档或等价的日期明确官方论文/发布。只恢复受影响的来源，不重复 arXiv 或其他机构工作。
- **用户限制**：腾讯混元来源及指定单一家族保持排除，不补抓原文、镜像或替代论证。只有用户调整范围才重新核查，不把缺失写成零条结果；AI for Science 按 ROADMAP 暂缓。

## 6. 复核

复核者：`/root`（独立于日报作者 `/root/feb05_author`）。

结论：通过

独立核对每日源、查询停止点及原榜标题；21 个首发在原榜切片复现，另 9 个用精确 DOI 原件与同期公告日程独立复算。DINO-WM 用带 v2 正文标识及六环境摘要的同日原始存档闭合；复现 RandLoRA 早期官方根帖和公开字段。按窄题摘范围审查 31 个候选的技术贡献、关键反侧及 Books 处置，并抽检学科专用、目录/治理声明、危险操作、安全修订与期外同稿等排除或隔离项；不替未恢复的榜段签全覆盖。Ch12、Ch66、Ch82 三处实际写入已由非写入者逐项核原文及邻段，Ch79 为既有覆盖。V3 校验通过。
