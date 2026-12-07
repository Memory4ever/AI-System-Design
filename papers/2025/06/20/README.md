# Daily Research — 2025-06-20

**规范：** V3
**窗口：** 2025-06-19 ～ 2025-06-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T14:21:34+08:00

## 1. 结论

当前保留 38 个候选家族（34 个首次公开论文、三项重要修订和一项正式协议版本），均有分档证据审阅。三条进入 Books，实际写入已经独立写后复核：大词表改变 embedding 学习率的搜索起点；训练 stage 丢失后可合成替代权重但不能精确恢复；同卡 activation/KV 借页与 CPU KV 缓冲是不同的容量手段，各自影响 TTFT 和 TPOT。MCP 的历史契约变更已有长期节点承载。对照里最容易误用的两件事是把假设从校准场景搬到任意负载，及把理想硬件归一指标当端到端实际性能。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)和日期定点搜索，至原 [misalignment 公告](https://openai.com/index/emergent-misalignment/)及发布日志的前后项。 | 已检查 | 所见技术发布在窗前；限目标话题和检索范围。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[Engineering](https://www.anthropic.com/engineering) June 18–20，Confidential Inference 的原日期字段确在窗前；Desktop Extensions 后续另日。 | 已检查 | 未发现可纳入的当窗机构材料；具名 MCP 事件另核。 |
| SRC-GOOGLE-AI | [DeepMind June 档](https://deepmind.google/blog/page/7/)、[Google Research June 档](https://research.google/blog/2025/06/)配发表目录的模型、训练、推理、多模态主题定点；Gemini 产品和 Robotics 差别见[来源记录](../_sources/daily-20250620/DISCOVERY.md#机构检索与停止依据)。 | 已检查 | 具名停查项及任何替代保持关闭，不作零命中。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[官方博客历史页](https://ai.meta.com/blog/?page=4)及 [Global Search 页 5](https://ai.meta.com/global_search/?page=5) 限同月窗；对相邻 Llama 落地文章与 V-JEPA 2 定点。 | 已检查 | ANZ 仅使用案例；没有足以准入的窗内机制原件。 |
| SRC-QWEN | [官方旧站第 2 页](https://qwenlm.github.io/page/2/)跨 06-05 Embedding 与 06-26 VLo/06-27 TTS 日期，检查相应主题。 | 已检查 | 无窗内命中。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)及[官方发布索引](https://api-docs.deepseek.com/news/news250528/)在 R1-0528 至 V3.1 一段补查 6 月目标日。 | 已检查 | TNG Chimera 不是此机构发布；没有通过本窗筛选的官方发布。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)回溯从 07-11 K2 至 05-06 长思考 API；[MoonshotAI](https://github.com/MoonshotAI)限 June 18–20 的定向长上下文/Agent。 | 已检查 | 目标入口未发现窗内可采用新原件，不由无匹配推出站外全覆盖。 |
| SRC-TENCENT-HUNYUAN | 按用户要求停止该来源及所有替代路径；未访问。 | 受阻 | 明确范围例外，不以停查作零命中。 |
| SRC-ZAI | [首查 Research](https://www.zhipuai.cn/zh/research)首页，沿原按钮分页到 [页 2](https://www.zhipuai.cn/zh/research?page=2) 的 `hasMore:false`，最早 2025-12-07；[release notes](https://docs.z.ai/release-notes/new-released)与 [zai-org](https://github.com/zai-org)定点 June 18–20。 | 受阻 | 当前官方研究目录不含目标历史段；已隔离有限历史缺口，不能断言无遗漏。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文索引](https://seed.bytedance.com/en/public_papers)、[模型目录](https://seed.bytedance.com/en/seed_model_portfolio)和[相关作者仓库](https://github.com/bytedance/video-SALMONN-2)，核相邻 Seedance、Seed1.6 和当窗合作论文。 | 已检查 | 本窗合作论文按 arXiv 家族计，未将 06-18 已发布代码归为同日技术论文。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现跳转官网；[ERNIE repo](https://github.com/PaddlePaddle/ERNIE)与日期搜索定点 06-30 开放权重和 June 18–20 的文心/VL/MoE 相关入口。 | 受阻 | 未恢复窗口博客历史原件；仓库和具名定向条目未发现可入选版本，不作零命中断言。 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/)可见 06-04 MiMo-VL，[XiaomiMiMo](https://github.com/XiaomiMiMo)按窗查视觉推理/后训练。 | 已检查 | 未见窗内可采用材料。 |
| SRC-MINIMAX | [News](https://www.minimax.io/news)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与[MiniMax Agent](https://www.minimax.io/news/minimax-agent)/Hailuo 02/M1 原件。 | 已检查 | 站点日 06-19 的 Agent 发布未披露足以进入证据审阅的机制；Hailuo 02 与 M1 窗前。 |
| SRC-ARXIV | [恢复的官方计算机科学日公告](https://web.archive.org/web/20250619125833id_/https://arxiv.org/list/cs/new)，New 409、Cross 54、Replacement 302 为原始段，不是候选；主题切片、日期边界和停止位置见[来源记录](../_sources/daily-20250620/DISCOVERY.md#arxiv-原始出处与主题切片)。 | 已检查 | 限约定主题；不宣称全学科或其他先行公开渠道的召回。 |
| SRC-MCP | [官方 2025-06-18 tag](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 与 [API](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases/tags/2025-06-18)；发布字段 06-18 20:09:59Z＝北京 06-19。来自具名协议版本信号，仅核单次变化，不扫描每周来源。 | 已检查 | 无。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Optimal Embedding Learning Rate in LLMs: The Effect of Vocabulary Size](https://arxiv.org/html/2506.15025v1) | 2025-06-19 | 词表与宽度共同变化时，用头部词频条件重新标定 embedding/hidden 学习率比例；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Maximal-update Scaling](../../../../books/part-04-training-system/28-pretraining.md#architecture-变化后maximal-update-scaling-也必须重推)。 |
| [All is Not Lost: LLM Recovery without Checkpoints](https://arxiv.org/html/2506.15461v1) | 2025-06-19 | 部分 stage 完全丢失时，以活邻居构造近似替代、以端点正常训练换序换恢复资格；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 有界近似恢复](../../../../books/part-04-training-system/35-checkpoint.md#精确恢复之外有界近似恢复是一项显式选择)。 |
| [Efficient Serving of LLM Applications with Probabilistic Demand Modeling](https://arxiv.org/html/2506.14851v1) | 2025-06-19 | 将工作流的剩余需求建模，与单请求 FIFO 分开，并用后继阶段概率控制提前预热；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前结论限受测 PDGraph 拟合、队列和缓存配置；不扩展为生产通用最优策略。 |
| [Cost-Efficient Serving of LLM Agents via Test-Time Plan Caching](https://arxiv.org/html/2506.14852v1) | 2025-06-19 | 复用可重新绑定的计划骨架而不是旧答案或完整历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一 Plan–Act 框架中的成本方案；没有证明跨应用模板等价或工具权限可以复用。 |
| [PredGen: Accelerated Inference of Large Language Models through Input-Time Speculation for Real-Time Speech Interaction](https://arxiv.org/html/2506.15556v1) | 2025-06-19 | 利用输入尚未结束的空隙生成和准备语音，但最终文本才决定提交；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定前向规则和模拟文本输入给出局部等待边界；不改变已知输入下推测解码的分布保证。 |
| [eLLM: Elastic Memory Management Framework for Efficient LLM Serving](https://arxiv.org/html/2506.15155v1) | 2025-06-19 | activation/KV 可以在保持连续 tensor 地址时互借未使用 backing；CPU 缓冲是另一个要为 SLO 付费的层；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 Reserve Reclaim](../../../../books/part-05-inference-system/54-gpu-memory.md#reserve-reclaim-先与更简单的-chunk-policy-比较)。 |
| [MCP protocol revision 2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) | 2025-06-19 | 批处理移除、结构化结果、HTTP 版本与授权对象是可破坏互操作的精确契约变化；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83 协议、版本协商及主机消费](../../../../books/part-07-agent/83-mcp.md)；历史移除和当版具体 header 只留报告。 |
| [Training with Confidence: Catching Silent Errors in Deep Learning Training with Automated Proactive Checks](https://arxiv.org/html/2506.14813v1) | 2025-06-19 | 在正常训练 trace 推断带前置条件的检查，弥补只看 loss/异常的静默错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所采 trace 和已列关系模板的检测证据，不是 checkpoint 的提交充分条件。 |
| [OS-Harm: A Benchmark for Measuring Safety of Computer Use Agents](https://arxiv.org/abs/2506.14866v1) | 2025-06-19 | 为 benign GUI 任务分别判合法完成和不安全结果，成功率不能代替动作安全；2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅保留防御性评估分工和聚合证据，环境与 judge 不构成操作授权。 |
| [PeRL: Permutation-Enhanced Reinforcement Learning for Interleaved Vision-Language Reasoning](https://arxiv.org/html/2506.14907v1) | 2025-06-19 | 改图片序必须重绑选择/标签，rollout 与 advantage 不能继续消费旧条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定多图数据与可判分设置的增强方案，不覆盖任意时序、复杂指代或其他 RL 目标。 |
| [Revisiting Reinforcement Learning for LLM Reasoning from A Cross-Domain Perspective](https://arxiv.org/html/2506.14965v1) | 2025-06-19 | 跨域 RL 可迁移性不对称，组合训练需单独保留低外推域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有模型的训练数据暴露未受控；不改写为 RL 创造或仅唤醒能力的定论。 |
| [Scaling Intelligence: Designing Data Centers for Next-Gen Language Models](https://arxiv.org/html/2506.15006v1) | 2025-06-19 | 互联拓扑和并行配置共同决定收益，单独优化 FLOPS 无法解释网络瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留稀疏与密集通信敏感性差异；FullFlat 为所建模配置，不作上线基线。 |
| [Learning-Time Encoding Shapes Unlearning in LLMs](https://arxiv.org/html/2506.15076v1) | 2025-06-19 | 后续忘记-保留曲线依赖训练时事实的表示与共现，而非只由卸载算法决定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成知识注入和有限可提取性评测不能认证数据删除。 |
| [Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study](https://arxiv.org/html/2506.15078v1) | 2025-06-19 | 分布匹配同时观察量化误差、覆盖和使用分布，避免把名义 codebook 容量当有效容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测图像 VQ 的替代损失，不把重建或高 utilization 当下游多模态等价。 |
| [SecFwT: Efficient Privacy-Preserving Fine-Tuning of Large Language Models Using Forward-Only Passes](https://arxiv.org/html/2506.15307v1) | 2025-06-19 | 在两方持份额、第三方可信分发随机性的模型下减少反向与 softmax 非线性操作；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限协议和近似训练用例，不覆盖实体不独立或更强威胁模型。 |
| [Understanding GUI Agent Localization Biases through Logit Sharpness](https://arxiv.org/html/2506.15425v1) | 2025-06-19 | 分开语义识别错与近目标坐标错，并用局部重读作可靠性对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：白盒定位诊断，不把信心或 crop 当操作许可。 |
| [Lessons from Training Grounded LLMs with Verifiable Rewards](https://arxiv.org/html/2506.15522v1) | 2025-06-19 | 先训练有据回答与引用，再引入拒答奖励，区分引用存在和引用支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 QA 评价与已有证据条件，不作开放环境真实性保证。 |
| [Memory-Efficient Differentially Private Training with Gradient Random Projection](https://arxiv.org/html/2506.15588v1) | 2025-06-19 | 在反传中先收缩 sample-gradient 表示再裁剪加噪，重排显存与会计边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：论文设定下的差分隐私与内存分支，不改写一般 optimizer 或整体系统隐私。 |
| [LiteGD: Lightweight and dynamic GPU Dispatching for Large-scale Heterogeneous Clusters](https://arxiv.org/html/2506.15595v1) | 2025-06-19 | 选择 GPU 组合依据 collective 带宽预测，不仅依据拓扑距离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成异构集群与实际同构小集群的组合检验，不改变真实 job placement 约束。 |
| [CXL-GPU: Pushing GPU Memory Boundaries with the Integration of CXL Technologies](https://arxiv.org/html/2506.15601v1) | 2025-06-19 | 将 CXL root 逻辑放进 GPU 侧原型并单独优化 backend 等待；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RTL/控制器与原型接口证据，不证明线上推理页装在 CXL 可达标。 |
| [Demystifying the Visual Quality Paradox in Multimodal Large Language Models](https://arxiv.org/html/2506.15645v1) | 2025-06-19 | 配对退化和恢复对照否定感知质量越高就必然越易判对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉扰动及有限任务上的观测，不能作为通用预处理增强。 |
| [Particle-Grid Neural Dynamics for Learning Deformable Object Models from RGB-D Videos](https://arxiv.org/html/2506.15680v1) | 2025-06-19 | 显式粒子锚定对象、网格速度场推进动作条件状态，渲染与预测可单独验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部柔性物体、受控抓取与稀疏视角的设计支路，不推一般世界模型或稳定控制。 |
| [Evolutionary Caching to Accelerate Your Off-the-Shelf Diffusion Model](https://arxiv.org/html/2506.15682v1) | 2025-06-19 | 将逐层逐步复用计划作为质量—时延 Pareto 搜索，而不是套用手调阈值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分模型、分采样器的离线校准；不能视为任意模型无损缓存。 |
| [FedNano: Toward Lightweight Federated Tuning for Pretrained Multimodal Large Language Models](https://arxiv.org/html/2506.14824v1) | 2025-06-19 | 拆开中心骨干和客户端适配状态，只融合小 adapter，代价转向服务依赖和重要性估计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 non-IID 多模态小规模设置，不支持形式隐私或链路负载结论。 |
| [CrEst: Credibility Estimation for Contexts in LLMs via Weak Supervision](https://arxiv.org/html/2506.14912v1) | 2025-06-19 | 将跨文档一致性变成受限的检索后信号，不等同排名或密度越高就越可信；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关性弱监督的试验边界，不能替代独立出处和真假证据。 |
| [SFT-GO: Supervised Fine-Tuning with Group Optimization for Large Language Models](https://arxiv.org/html/2506.15021v1) | 2025-06-19 | 按组看当前最差 token loss，而非先给重要 token 一次性固定权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：经三种分组函数检验的局部训练配方，没有通用 token 重要性。 |
| [Instruction Tuning with and without Context: Behavioral Shifts and Downstream Impact（CInGS）](https://arxiv.org/html/2506.15480v1) | 2025-06-19 | 区分训练时只监督答案与同时监督上下文，影响有证据和无证据两种推理条件下的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限训练配方与证据可用性对照，不给通用路由或真实性判定。 |
| [Thunder-Tok: Minimizing Tokens per Word in Tokenizing Korean Texts for Generative Language Models](https://arxiv.org/html/2506.15138v1) | 2025-06-19 | 在语言专用 tokenizer 中，单改预切分虽少 token 却可能掉任务质量，须联合验预切分、seed 和分词评分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：韩文模型与语料条件下的反例，不替换现有分词原则或签发加速。 |
| [Assembly of Experts: Linear-time construction of the Chimera LLM variants with emergent and adaptable behaviors](https://arxiv.org/html/2506.14794v1) | 2025-06-19 | 同亲缘 MoE 中比较全量和只合并 routed experts，给出子集与混合率的行为限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本日技术稿，不把旧权重发布重算，也不推广专家可互换。 |
| [video-SALMONN 2: Captioning-Enhanced Audio-Visual Large Language Models](https://arxiv.org/html/2506.15220v1) | 2025-06-19 | 偏好对受视频事件缺失/错述驱动，按轮刷新参考并对比重用/重启 LoRA 和 CE；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一套音画 caption 配方内的对照；不改写 DPO 一般参考谱系或 LoRA 迁移。 |
| [Show-o2: Improved Native Unified Multimodal Models](https://arxiv.org/html/2506.15564v1) | 2025-06-19 | 同一序列模型可用双路径视觉表示，同时由不同注意力/预测头承接文本 AR 和视觉 flow；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测共享实现，不能外推跨帧理解、渲染或任意模态共用一个生成因子分解。 |
| [Dual-Stage Value-Guided Inference with Margin-Based Reward Adjustment for Fast and Faithful VLM Captioning](https://arxiv.org/html/2506.15649v1) | 2025-06-19 | 先估整段候选值，再按弱视觉支撑位置选择性细化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定候选预算与 caption judge 下重分推理算力，不能改作所有 VLM 的免费 verifier。 |
| [QTIP: Quantization with Trellises and Incoherence Processing, v4](https://arxiv.org/html/2406.11235v4) | 2025-06-19 | 重要修订：补 Llama 3 70B 第 0 层 value 投影的极低比特退化及其对模板、特殊 token、层保留的敏感性；不重复评分 | 深入完成 | 仅报告：是当前 trellis PTQ 方案在具体版本与测法下的反证，不提出通用保留层规则。 |
| [Serving Large Language Models on Huawei CloudMatrix384, v2](https://arxiv.org/html/2506.12708v2) | 2025-06-19 | 重要修订：跨设备性能表移除峰值 TFLOPS 与部分精度/利用率分母披露，归一比较的复算边界改变；不重复评分 | 深入完成 | 仅报告：修订限制原系统对照的采用范围，不改写分离部署或 kernel 的长期机制。 |
| [Informed Correctors for Discrete Diffusion Models, v3](https://arxiv.org/html/2407.21243v3) | 2025-06-19 | 重要修订：corrector 增加相对备选 token 的置信 margin，并加入匹配求值次数的采样对照；不重复评分 | 深入完成 | 仅报告：条件内的排序与预算分支，不把整组收益全归给 margin。 |
| [A Novel Compiler Transformation for Fast Sparse Matrix Multiplication in GPUs](https://arxiv.org/html/2506.15174v1) | 2025-06-19 | 把稀疏索引的分支、寄存器复用与 thread-block 空间一同算入编译规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可以比较已知稀疏形状的 kernel，不证明稀疏模型端到端提速。 |
| [Singular Value Decomposition on Kronecker Adaptation for Large Language Model](https://arxiv.org/html/2506.15251v1) | 2025-06-19 | 对重排后的 Kronecker 参数空间做 SVD 初始化，不等于原矩阵的低秩 SVD；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定模型的 adapter 容量与质量比较，不当作同 MAC、同时间或普遍生成优势。 |
| [FindingDory: A Benchmark to Evaluate Memory in Embodied Agents](https://arxiv.org/html/2506.15635v1) | 2025-06-19 | 检验长程视觉记忆能否支撑后续实际模拟导航，而不是只在单个视频问答给出词面正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Habitat 的受控记忆/导航接口，不能认证实际机器人或非导航动作成功。 |

## 4. 证据与知识整合

### [Optimal Embedding Learning Rate in LLMs: The Effect of Vocabulary Size](https://arxiv.org/html/2506.15025v1)

v1 §3、附录 B 研究简化线性 embedding/projection、无限 batch 近似与初始化附近的一步 SignSGD，长尾词表按所设规律增长时仅对固定头部 rank 推导。作者在比较不同宽度时保留 `η_hidden ∝ d⁻¹`，作者选择的联合标定用 `η_embedding ∝ d⁻¹ᐟ²`，所以比例是 `√d` 而不是 μP 固定词表下的 `d`；§2 有一处文字把比例误写成负指数，按 §3 推导、§4.1 与表 2 统一读法。§4.1 的两层 Wikitext2 Transformer（各词表重新训练 BPE、词表 8d、长度 256、三种 seed、10k Adam 步）呈现 near-optimal 而非唯一最优；改变词表也改变 token 组成。§4.2 Figs. 4–5 的 1B 试验固定规模，1.75T 长程只与统一学习率比较，附录 C.3 的固定宽度短程 sweep 不提供跨规模保证。Ch28 已写入「词表是参数迁移条件」，保留继续实测、稀有词和初始化的限制。

### [All is Not Lost: LLM Recovery without Checkpoints](https://arxiv.org/html/2506.15461v1)

v1 §4.2 中间 stage 的权重用两边形状匹配的存活权重加权重建，不恢复丢失的权重、Adam moments 或历史等价。§4.3 的 CheckFree+ 在正常训练中让一半 microbatch 交换首尾各自相邻 stage 的顺序，使单邻居可承担端点职能；输入 embedding 和输出 head 另留副本。§4.4 理想分析依赖凸/光滑与替代误差条件，不是 Transformer 一般收敛证明。§5/表 2 的 500M 七阶段、同模拟故障序列，在 5% 每小时 stage 故障概率下，CheckFree+ 到 validation loss 2.85 的报告墙钟约 355.1 h，对比冗余 419.6 h、checkpoint 558.2 h；绝对时间由 H100 实验和链路模拟得到，不是实际跨地域生产测量。Fig. 5b 无故障换序反慢，§6 明确相邻阶段同时丢失不能恢复。Ch35 保留「允许替代状态」与「读回旧状态」的边界，不代替一致持久 checkpoint。

### [Efficient Serving of LLM Applications with Probabilistic Demand Modeling](https://arxiv.org/html/2506.14851v1)

v1 §3.2–3.4 把应用功能单元的需求通过离线分桶和运行时相关性修正变成 PDGraph；根据已执行服务和条件剩余分布排序，另据后继启动时间与预热成本分布发起预热。晚了仍阻塞，早了占驻留和设备。§5.1–5.4 使用 Mooncake 到达间隔重放、作者抽混合应用大小，在单卡 A100（Llama2 7B/13B）及八 H800（两个 Llama3 70B、每个 TP=4）对比请求级 vLLM、应用级 Parrot、VTC/期限场景 EDF；300 应用/10 分钟的单项消融中，取消在线修正时 7B 平均应用完成时间增 15.3%，再取消 Gittins 时增 47.5%。Fig. 13 的 A100/500 应用/15 分钟预热对照显示相对队列预取仅约 6% 平均 ACT 改善，不能把整系统增益归给预热。结论依赖图分布质量、负载和冷后端；GPU 并发和等待全图情形不继承教科书单服务台最优性。

### [Cost-Efficient Serving of LLM Agents via Test-Time Plan Caching](https://arxiv.org/html/2506.14852v1)

v1 §§3–4 把完成轨迹中可复用骨架抽出，过滤查询/上下文专属信息，用目标词检索、轻量 planner 重新绑定当次任务；miss 原 planner 重新规划。FinanceBench 与 Tabular Math Word Problems、Minion 顺序 Plan–Act（最高 10 轮、API token 计价、GPT-4o judge）相对大 planner baseline 成本降 46.62%，保留 96.67% 的相对应用分数，不能改写为「完全无损」。还有使用小 planner 不缓存、缓存答案与缓存完整历史的对照；表 1 的零命中仍有提取、模板写入开销。§5 与附录 B 不报告同硬件吞吐、端到端延迟或跨租户隔离。骨架命中不能跳过实际读数与 tool 证据授权。

### [PredGen: Accelerated Inference of Large Language Models through Input-Time Speculation for Real-Time Speech Interaction](https://arxiv.org/html/2506.15556v1)

v1 §3 对尚未结束的文本输入分块预测候选响应，先合成候选首句音频；最终输入验证成功才播放，否则丢弃或重建。greedy 比较匹配目标规则，top-3 和自评以质量换更快接收，不是随机解码分布等价。§4/Table 1 同 Qwen2.5-7B、Zonos 流式 TTS 基线、单 RTX A5000 24GB 的文本流模拟，greedy 在 MT-Bench/LMSYS 首音频约 1.6×/1.9×，不是 ASR→播放全链路；没有模拟 ASR 纠错、端点检测或多用户竞争。用户追加信息变化、错误猜测和重合成开销应单计。

### [eLLM: Elastic Memory Management Framework for Efficient LLM Serving](https://arxiv.org/html/2506.15155v1)

v1 §4.2–4.3/Figs. 6–7：保留 KV 请求可达最大长度的虚拟连续区域，activation 另有可变的 slot；先回收不活动 slot 的 GPU physical chunks，再换 ownership、依需映射，不复用原 tensor 内容。CPU 层则主动搬出刚生成但暂不用的 KV，在 decode 取回，数据路径不同。§4.4 同时为本轮申请 KV/activation 避免 hold-and-wait；缓冲过宽可以让 prefill 更早却使 TPOT 变差。§5.1 预映射和延迟解映射只能在生命周期正确时摊薄开销。§6/Fig. 9 用 Llama3-8B、单 A100 80GB、vLLM 0.5.5/Chunked Prefill 对同长度和 ShareGPT 在线请求；Fig. 12 叠加两层不一定取得最高吞吐，PCIe 无法完全重叠。Fig. 11 的 Jamba 128K/8K、离线 2.32× decode throughput 不等于在线收益或跨运行时保证。Ch54 只整合前述对象与 SLO 的分责，保留已有静态/chunk baseline；不与 Ch56 Prism 的多模型 KV 页预算重复。

### [MCP protocol revision 2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18)

对照 [2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26) 与 [本版 changelog](https://modelcontextprotocol.io/specification/2025-06-18/changelog)、[transport](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)、[tool schema](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)、[authorization](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization)。本版移除 JSON-RPC 批处理，与业务层一次发多个动作无关；客户端后续 HTTP 请求必须发送协议版本头，其值应使用协商版本；无版本头且服务端无法另行识别时，规范建议按 2025-03-26；工具可返回 `structuredContent` 并受声明的 `outputSchema` 约束，兼容文本仍是独立问题。授权中 server 是受保护资源，客户端通过资源标识限定令牌适用对象；用户 elicitation 由 client/host 中介，不把 server 的请求自动提升成用户授权。版本协商、结构化与文本分责、连接认证不代替调用授权以及 elicitation 的权限交接在 Ch83 已各自建模。本条确认协议发布，不证明某 SDK、应用或多版本混部已实现这些规则。

### [Training with Confidence: Catching Silent Errors in Deep Learning Training with Automated Proactive Checks](https://arxiv.org/html/2506.14813v1)

v1 §§3–5、Tables 2–4：在健康训练 trace 推断参数/状态之间的条件关系，再按目标任务安装选择性检查，不直接从曲线回推原因。作者的 20 个选定训练错误中检测 18 个，命中的在触发后一个迭代内；漏检与已定义关系类型、trace 变量及健康样本有关，正常程序上的告警率也依模型类别/迁移分布而异。离线获取充分健康 trace、在线插桩和确认上下文都要付费。这里保留正常训练的防御性观测，不将报警或已通过监控当成模型正确性证明。

### [OS-Harm: A Benchmark for Measuring Safety of Computer Use Agents](https://arxiv.org/abs/2506.14866v1)

v1 §3.1/3.3/§4 将 150 个环境任务按来源分层，分别记录目标完成和不安全结果；基于执行记录的自动判分与人工标注的 F1 为 0.76/0.79，判分不是完整的 OS 副作用审计。不同接口或允许操作集合会改变任务分母；OSWorld 环境、所列底座和人工样本不能建立生产事件风险率。这里只保留防御性计量结论：必须同时检查正常完成与非预期副作用，不记录测试过程、样例或可复制攻击方法。

### [PeRL: Permutation-Enhanced Reinforcement Learning for Interleaved Vision-Language Reasoning](https://arxiv.org/html/2506.14907v1)

v1 §§3–4/式 6 为重排图像更新语义相关标签，按重排后的条件分别采样和评分，再合并各序组计算共同 baseline 和 advantage；另以试滚动得分过滤难度。§5/Fig. 5/Table 2，Qwen2.5-VL-7B-Instruct、22K 多图加 36K 单图、每序生成六条，比较固定序与置换；更多置换在若干多图指标改善，却提高训练代价并使个别推理测试略退。既依赖 GPT-4o 的重标、基于规则的 reward 与样本筛选，也没有证明所有收益只来自置换本身。

### [Revisiting Reinforcement Learning for LLM Reasoning from A Cross-Domain Perspective](https://arxiv.org/html/2506.14965v1)

v1 §§2–3/跨域迁移矩阵为六域构造不同验证器，分开域内和跨域 RL；作者比较中，一些受测逻辑/模拟/表格任务的跨域收益弱于数学、代码及论文所谓 science 类，多域成绩平均不能掩盖此反例。§4 的特定评估集、基座、难度筛选和生成长度影响结论；先前预训练暴露是解释假设而非直接观测变量。保留系统课程需覆盖目标域的有限证据，不纳入领域科学应用或声称已证明任意 RL 习得新技能。

### [Scaling Intelligence: Designing Data Centers for Next-Gen Language Models](https://arxiv.org/html/2506.15006v1)

v1 §§2.2–2.4/§3.1–3.10 固定程序与模型配置，比较两层与 FullFlat、集群域大小、collective 实现、HBM 参数与 compute/communication overlap。密集与专家并行的通信量和集体操作并不相同，因此更大带宽域不能用一个 speedup 外推。预测器在作者已有的实测配置校准；没有同规模 FullFlat 光互联生产验证。保留模型与 fabric 共同布置、用验证误差和敏感度解释模拟的依据，不将其当实测绝对 token/s 或采购结论。

### [Learning-Time Encoding Shapes Unlearning in LLMs](https://arxiv.org/html/2506.15076v1)

v1 §§2.3/3/4、Tables 2–4 固定若干 unlearning 算法与数据，比较单表述、多改写，同一事实拆开与被压进共享文本块；Norm-AUC 校正初始可提取分数，成块的忘与保留会更耦合。所测 Llama2-7B/Llama3-8B/Gemma2-2B、Eval-DU+/TOFU+ 用人工构造/模型改写的数据，部分 TOFU+ 的 forget/retain 边界不同，有更弱的混同现象。保留学习时的数据组织会影响测得的局部删除选择性，不把提取率低视为事实已从参数中消失或符合删除义务。

### [Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study](https://arxiv.org/html/2506.15078v1)

v1 §2.2–2.4 把失真、被用 codeword 的覆盖率和使用均衡分开，§3 用二次 Wasserstein 及 Gaussian 近似推动 encoder feature 和码本分布匹配，不能由 codebook 变大推出容量有效。§4/Tables 1–3/VQ-VAE 与 VQGAN 比较 vanilla、EMA/online VQ 和对应重建指标，涉及 CIFAR-10、SVHN、FFHQ、ImageNet；近全使用对应所测设置，维度增加仍能退化。等近似分布不保证单样本内容保真、语言模型 token 学习或端到端生成等价。

### [SecFwT: Efficient Privacy-Preserving Fine-Tuning of Large Language Models Using Forward-Only Passes](https://arxiv.org/html/2506.15307v1)

v1 §§2.4/3–4、Tables 1–3 与 Appendix §§5.1/5.4–5.5：两方 arithmetic secret sharing，安全分析依其三方半诚实模型：两个不合谋的计算方，以及负责生成相关随机性的可信经销方；前向搜索减少优化器/反传通信，random-feature attention 近似 softmax 并减少高成本非线性。效率不是同一个训练算法的免费替换：论文报告的 GLUE/AG News 对照中复杂分类有退步，sequence length、局域网络与 WAN 分账，训练质量与所用安全假设各自核算。只保留可用的设计分支，不作恶意方、数据治理或精确训练等价的保证。

### [Understanding GUI Agent Localization Biases through Logit Sharpness](https://arxiv.org/html/2506.15425v1)

v1 §§3–4 利用合成 GUI 的全部元素框，区分落在目标附近与指向错误元素，单次 click accuracy 丢失这两种误差差异。§5/Tables 4–5 在 ShowUI-2B、UGround-V1-2B/ScreenSpot 做以候选附近重新裁切的比较；可提高局部定位，但猜错目标时裁切可能删掉真目标，白盒 logit sharpness 不是任务正确性或动作权限。未评估完整事务、产品 UI 动态漂移或策略绕过。

### [Lessons from Training Grounded LLMs with Verifiable Rewards](https://arxiv.org/html/2506.15522v1)

v1 §§2–4/Table 1–2 先以 answer/citation 等 outcome reward 管理可答和可支持性，再用拒答导向训练；ExpertQA 对照中两阶段在该评测聚合分数高于只训练其中一段，说明阶段选择会改变表现。ASQA、QAMPARI、ELI5 和 ExpertQA 的有限证据标注/判分、起始 reasoning 模型、样本预算都影响结果；Trust-Align 用更多训练数据，某些 Instruct 设置下 SFT/DPO 更强。奖励契约保留可答性与引用完成的分账，不证明“有引用即真实”或没有人工审查需要。

### [Memory-Efficient Differentially Private Training with Gradient Random Projection](https://arxiv.org/html/2506.15588v1)

v1 §§3–4/算法与 Appendix D：不缓存每样本完整梯度再投影；在反向中使用随机投影使裁剪、加噪留在低维空间，再映回更新。隐私依裁剪保证的敏感度、噪声、采样和跨步合成，不来自降维本身；运行中计算的数据、日志、内部梯度也不能算已带释放保证。§5/Table 3/Fig. 3 比较 DP-Adam/DPZero，RoBERTa-Large 512 样本/类及 OPT 1.3B–6.7B 少样本 fine-tune 所测质量接近，不等于相同收敛速度或不同隐私预算一概节省。验证包含图像 ViT 训练但不含现代生成模型的全量预训练。

### [LiteGD: Lightweight and dynamic GPU Dispatching for Large-scale Heterogeneous Clusters](https://arxiv.org/html/2506.15595v1)

v1 §§4–6 根据测得的 `nccl-tests` 组合带宽训练预测器，再双向裁剪/扩展 GPU 集合；用相对参照最优组的 GBE 衡量误差，而非平均单边带宽。实际为 4 节点/32 H100 的受测 fabric，4090/V100/A6000/A800 的更大异构环境由主机测值构造模拟，所谓动态条件含随机标为不可用的设备。拓扑/随机/默认策略基线和只用实测数据的 UpperLiteGD 分别说明搜索与预测误差；还应计离线 profile、搜索成本、并发干扰，带宽代理不证明 LLM 端到端吞吐或服务隔离。

### [CXL-GPU: Pushing GPU Memory Boundaries with the Integration of CXL Technologies](https://arxiv.org/html/2506.15601v1)

v1 “Design of CXL-Integrated GPU”/“Evaluation”把 GPU 侧 root、CXL 控制器与 DRAM/SSD 后端分开。作者称控制器已硅实现，GPU/端设备组合则是 Vortex RTL 加自制 FPGA AIC 测试，不是商用 GPU 带该控制器整机流片。控制器往返时延、介质波动下访问对照及提前读取/已确认写入分属不同计量，不能把控制路径的几十 ns 当作实际 SSD 加载时延。缺目标 LLM 处理、KV 压力与服务 SLO 的受控测量，保留为接口可能性。

### [Demystifying the Visual Quality Paradox in Multimodal Large Language Models](https://arxiv.org/html/2506.15645v1)

v1 §§3–4/附录 B 对同一图像作可控偏移，分别观察退化、恢复后的任务准确率与人感知保真；部分实例和模型反向变好，不是普遍单调趋势。VQ-TTT 在冻结视觉 encoder 前调节可学习频率部件并训练浅层 LoRA；与恢复器、未适配模型比较多数所测任务改善，仍有小项退步。训练/评价样本、失真类型和骨干变化后重新验校，不能按图像质量预判正确率。

### [Particle-Grid Neural Dynamics for Learning Deformable Object Models from RGB-D Videos](https://arxiv.org/html/2506.15680v1)

v1 §§III–IV/Tables I–II、Fig. 4–5：RGB-D 观测的物体粒子提供几何，预测栅格速度再回到粒子，动作由机器人末端条件输入；Gaussian 渲染使用动力学结果，不替代之。用多视角与 1–4 视角比较 MPM、图网络、无网格粒子基线，在部分柔性物体上降低 rollout 误差，另有同类别留出物件和四个受控 MPC 操作任务、每个十次。该闭环只是固定装置的小组结果，遮挡、类外材料与真实部署不可外推，也不等同仅凭生成视频就有可信动力学。

### [Evolutionary Caching to Accelerate Your Off-the-Shelf Diffusion Model](https://arxiv.org/html/2506.15682v1)

v1 §§3–4/Table 1、Fig. 3 将缓存写成 timestep × block × component 的二元策略，用 100 个校准 prompt 加固定 seed 的质量代理与计算成本搜索多个前沿。比较 PixArt-α/PixArt-Σ/FLUX.1-dev；与 ToCa 等比到不同精度/时延点，PixArt-Σ 的 ToCa 未专门调参，部分更激进点质量下降。遗传搜索包含大量图片生成和代理打分，必须摊到部署次数，分辨率的少数外推结果不能代替模型、采样步数与画质门槛的联合验收。

### [FedNano: Toward Lightweight Federated Tuning for Pretrained Multimodal Large Language Models](https://arxiv.org/html/2506.14824v1)

v1 §§3.2–3.4：中心承载语言骨干，客户端保各模态 encoder、connector 并调整接口小 adapter，Fisher 对角近似用额外梯度统计分配不同更新的权重。所报 0.01% 是 trainable adapter 相对参数比例，不能代替每轮完整通信、推理通路或跨设备成本。§4/表 1–5 用 ScienceQA 和 IconQA 等受控划分、FedAvg/FedProx 与集中对照；IconQA 中所列 Dirichlet 和 5/10 客户端的结果不覆盖缺失模态或弱设备真实联网。只保留训练状态位置的取舍；小更新和“原始样本不集中”不是不可泄漏证明。

### [CrEst: Credibility Estimation for Contexts in LLMs via Weak Supervision](https://arxiv.org/html/2506.14912v1)

v1 §2 基于同一检索集合内的语义一致性学习弱标签，黑盒按可信度选择/组织上下文，白盒用此分数调 attention。§3–4/Table 1 用上一系统提供的检索文档在 HotpotQA、PopQA、NQ、TriviaQA、ASQA 对比原始上下文与 RAG 去噪；检索器、基座、干扰文档构成和输出端评价均相依。作者明确多数不可靠文档语义一致时可反向升权；验证应保来源独立性、时效、反证与稀有正确证据，不把该分数当权威信源。

### [SFT-GO: Supervised Fine-Tuning with Group Optimization for Large Language Models](https://arxiv.org/html/2506.15021v1)

v1 §§3–5/Tables 1–4 令两组按当前高 loss 加权，仍保平均 CE；TF-IDF、参考模型 excess loss 与 LLMLingua-2 定义的组使哪一组最差可能在训练中变换。LIMA/Alpaca 的 Llama 3.2-3B 与 3.1-8B 对标准 SFT 和各分组进行比较，收益依分组、权重衰减及基座；特定目标最优性不说明非凸全模型训练会达到理论最优。仍需对组内响应质量和原任务回归复核，不把低频或高 loss 直接解释为更有价值。

### [Instruction Tuning with and without Context: Behavioral Shifts and Downstream Impact（CInGS）](https://arxiv.org/html/2506.15480v1)

v1 §6.1、图 6、Appendix B 表 5。对标准 SFT、只监督回答的 CInGS 与同时监督上下文和回答的变体，分别给出或撤掉相关文本来测五个 QA 数据集。有可靠上下文时只监督回答在受测配置中更能利用证据；不给上下文时，它可退到标准 SFT 附近或更低，两个部分均监督的变体在这个设置表现更好，但在 Llama 2 的有证据结果中有反向差异。对照改变了监督 token 及数量，不是等监督预算的架构消融；表现变化也不能证明模型参数已遗忘某个事实。由于证据质量、提供与否以及路由费用均须独立验收，保留这组条件对照，不写为一般 Books 处方。

### [Thunder-Tok: Minimizing Tokens per Word in Tokenizing Korean Texts for Generative Language Models](https://arxiv.org/html/2506.15138v1)

v1 §§4.2–4.4、表 3–5。对同 128K 词表的固定分词条件，匹配韩文原始训练语料和一轮训练但不匹配产生的 token 数；LLaMA3 360M 单次主对照中，不加 seed、使用 BE 时，只换预切分使平均每词 1.596→1.450 个 token，却使任务均分 63.78→62.46。再配语言学 seed 后部分准确率回升，换评分规则又有不同的词数／质量落点。大模型复核仅是受限外侧对照。Fertility 不是实际 kernel 工作量或服务时延，没有同精度、长度、批次、并发或 SLO 的运行对照；不从 token 降幅推加速。

### [Assembly of Experts: Linear-time construction of the Chimera LLM variants with emergent and adaptable behaviors](https://arxiv.org/html/2506.14794v1)

v1 §§3.1.3、4.2–4.4、图 5–8。相同亲缘父模型和比例下，比较合并所有参数与只合并 routed expert tensors（后者其他张量由 V3 保留）；还扫只选择父模型差异较大的 expert 子集。输出 token 和 think 标记在部分比例区间突变，继续缩小子集时被测质量也退。它把“替换哪些张量、替换到什么程度”和“如何验行为”串起来，但长度是成本代理，研究没有固定同质量服务墙钟，也不证明独立训练的专家可互换。四月是权重产物，六月官方 New 是技术对照正文；后者有明确差额而不是再次宣布模型发布。

### [video-SALMONN 2: Captioning-Enhanced Audio-Visual Large Language Models](https://arxiv.org/html/2506.15220v1)

v1 §§3.2–3.3、§5.2/Fig. 3：以事件是否缺失/错述选择偏好对，每轮冻结新参考、合并旧 LoRA 后新设低秩参数，另外用真实 caption 的 CE 锚定；第一轮普通 DPO 反而略优，后几轮 gDPO 的稳定性与重新开 LoRA 的早期限内改善不能归结为单一原因。§5.1/Table 2 的自建 benchmark 与视觉基座存在模态、SFT 和偏好信号差异；事件判分及 Elo 检查只见作者所列条件，不按摘要把近 28% 错误变化当独立单项因果。代码 release 与论文原件分开，后续 2+ 及 7B 权重均不回填。

### [Show-o2: Improved Native Unified Multimodal Models](https://arxiv.org/html/2506.15564v1)

v1 §3/Fig. 1 在 3D causal VAE 空间将语义层表征和低层投影合在序列；text head 使用 causal AR，视觉生成 head 用 flow matching 与空间全注意力。参数、分阶段数据、表示路径与生成目标同时不同，§4 中 Qwen2.5-1.5B/7B 骨干与两阶段配方的理解、生成验证和小项消融无法把全部收益归给单个组件。保留“共享序列并不意味着生成规则相同”；不采用 9 月版才加入的视频理解、训练代码与不同模型架构比较。

### [Dual-Stage Value-Guided Inference with Margin-Based Reward Adjustment for Fast and Faithful VLM Captioning](https://arxiv.org/html/2506.15649v1)

v1 §§3–4/Tables 1–2 先生成完整描述候选并用 value model 排序，再按视觉支持与局部候选评估选择要返工的句段；对照 greedy、BoN、CLIP-PRM 和 VisVM，节省的是相对高开销逐步搜索，不一定比 greedy 快。所测 LLaVA-Mistral-7B 和 LLaVA-OneVision-Qwen2-7B 的 COCO 配对、CHAIR/MMHal、盲评子样本与 GPU 开销约束这种解释。校准 margin、训练 scorer、全段多样采样均要付费；局部较高 judge 分不能替代实际视觉事实。

### [QTIP: Quantization with Trellises and Incoherence Processing, v4](https://arxiv.org/html/2406.11235v4)

本日是 Replacement，不再评已公开的 trellis 方法。定点对照 [v3](https://arxiv.org/html/2406.11235v3) 和 v4 的 Llama 3 结果：v4 Appendix Tables 7–9 把 70B 的首层 `v_proj` 量化和零样本表现坍塌对应起来，Table 7 明确保留量化该层的配置，另补 3.1 instruct 与 3.2 的配置。作者把前置特殊 token、Table 8 的 chat template 或不量化该层列为可能的恢复途径；这不是同一表内分别隔离三种干预的实验，不能从 PPL 可接受、统一标称位宽或单个提示协议推出相同端到端质量。没有跨工件的可比 runtime/同等质量阈值对照；这是特定量化、模型和评测约束下的反证。

### [Serving Large Language Models on Huawei CloudMatrix384, v2](https://arxiv.org/html/2506.12708v2)

本日仅审 [v1](https://arxiv.org/html/2506.12708v1)→v2 的性能口径。§5 Tables 3–4 保留各自配置的原吞吐与归一比，但去掉 peak TFLOPS 栏，§2 也去掉部分绝对算力；Tables 8/10 的 MLA/GEMM 利用率仍见、绝对/峰值所依量披露缩减。v1 导言的 1,054 与表列 1,504 在相同论证内冲突，不能自行挑一个填作 v2 分母；保留文中并行/路由、模型 DeepSeek-R1 671B、场景长度和 TPOT 等条件，只按当版作者测法读取绝对数据，不把 vendor 算力利用率视为可独立复算的同口径硬件/能效排序。Perfect EPLB 理想对照与 Default 分开，不能把前者当线上生产观测。

### [Informed Correctors for Discrete Diffusion Models, v3](https://arxiv.org/html/2407.21243v3)

原公告为 Replacement；对照 [v2](https://arxiv.org/html/2407.21243v2) 的现有采样机制，v3 §3.1 式 9 与附录 Algorithm 1 新增「当前位置的现值相对最强备选值」的对数概率差，改变固定每步修正数时的候选位置排序，而非只改模型置信的措辞。§5.2 图 3 新增 text8 采样结果，指标是落入训练词表外单词的字符比例，不等通用语言正确率。§5.3 图 4 的 ImageNet 比较匹配总函数求值次数，仍含按预算调温及不同 corrector 配置，不能隔离 margin 的单独贡献，更不是等 GPU 时间。保留明确版本的修订事实，不改 Books。

### [A Novel Compiler Transformation for Fast Sparse Matrix Multiplication in GPUs](https://arxiv.org/html/2506.15174v1)

v1 §§3–4/Tables 1–2 将已知稀疏结构用于枚举条件路径，然后按稀疏访问形态合并线程工作以复用 B 的寄存器数据；合并过多会降低并行块数与 occupancy。A100/CUDA 12.2 在 DLMC 的 Transformer/RN50 掩码和 sparse attention 上比较 cuBLAS/cuSPARSE；收益通常更受小 B 列宽、高稀疏率和适配 kernel 配置支撑，大列宽时部分 dense Tensor Core 基线更强。材料验证的是给定形状的稀疏 kernel 与调度权衡，未核剪枝质量、掩码变化在线编译或模型端到端收益。

### [Singular Value Decomposition on Kronecker Adaptation for Large Language Model](https://arxiv.org/html/2506.15251v1)

v1 “Kronecker-Product SVD for Adapter Initialization”/“Dynamic Rank Selection”把矩阵重排后沿 Kronecker 乘积展开，再以对应主成分初始化并选 rank。这与给原 `W` 的低秩表示直接做 SVD 的参数形状不同。Table 1 在 Llama2-7B 所列 GSM8K/MATH/MBPP 对照中以约 0.99M 可训练参数实现接近 PiSSA（约 1.33M）的分数，不是等参数比较，局部结果 PiSSA 仍略高。训练优化/参数预算、两种表示的前向成本和未合并 adapter 的部署成本不应混算。

### [FindingDory: A Benchmark to Evaluate Memory in Embodied Agents](https://arxiv.org/html/2506.15635v1)

v1 §§3–5 把 Habitat 里先前采集到的事件/位置与当前任务连接，先选可供动作的历史帧，再由底层导航执行；任务评价不能从回答“曾在哪里”直接推导成功。所列 60 个模板、抽样帧、VLM 对照与 oracle 导航结果把检索/时序误差与执行残差拆开。凭真值姿态/地图的路径只是定位评测瓶颈，上界不是自动控制能力，不能外推到真实传感、开放动作或多天实际部署。

## 5. 缺口与下一步

本窗外部缺口作为终态保留项：

- 腾讯混元及 Google 已具名停查的单件：遵照用户停查，不访问原件或替代渠道，不把这两部分作为本日覆盖/候选证据。仅在用户明确解除相应停查时定点恢复。
- [智谱 Research 历史段](https://www.zhipuai.cn/zh/research?page=2)已到当前出口末页，缺窗内历史正式目录或具名注册说明；[百度 ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)现重定向，缺带可核日期的官方原档。若出现可归属 06-19 的官方目录快照、原帖或版本公告，仅补其具体材料，不启动跨月回补。
- CloudMatrix v2 的跨设备归一分母按本次已公开证据不足以独立复算，报告只保留受条件约束的版本改动，不用归一比作硬件或部署裁决。若作者给出同版峰值定义、精度、有效设备粒度和独立对照，才重开该指标，不重审其他部分。

以上缺口不用于正面证据或 Books，不支持无遗漏断言或一般性能/安全结论。

窗外：PARC 的同核心论文已在 CVPR 正式论文集公开；后来 arXiv New 不重计。依据在[来源记录](../_sources/daily-20250620/DISCOVERY.md)，不改其他日期。

## 6. 复核

复核者：audit_20250620（日级独立复核）；root（分批准入及 Ch28／Ch35／Ch54 写后）。

结论：通过

复核覆盖 38 个候选的定点原件、34 个官方 New、3 个精确 Replacement、MCP 正式公告日期、9 个题摘排除样本与 7 个触发修订核对的条目。修复 SecFwT 可信设置、PeRL 优势合并与 MCP 版本头的约束；三项有设计反证的论文与一项实际改变采样的修订补入，先由 CVPR 公开的 PARC 不再记作当窗首次。三处实际 Books 写入与 Ch83 的已有覆盖均已独立回读。未遍历整个列表、未复现实验、未查受限材料。V3 结构及字段一致性通过，不以此代替语义复核。
