# Daily Research — 2025-05-30

**规范：** V3
**窗口：** 2025-05-29 ～ 2025-05-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T16:05:56+08:00

## 1. 结论

本窗恢复了 5 月 29 日 arXiv 官方公告。主要系统增量是两条不能用单一指标代替的预算：低比特目标的最优草稿形状不只看接受长度；同一道题的评测稳定性不只看固定提示下的重复。两条已分别写入 Ch48 与 Ch66，写后独立通过。

表内 37 个独立材料家族：32 份 arXiv 新稿、1 份模型卡、4 件旧家族重要修订。必要原件、原公告日和处置均经独立复核。DeepSeek-R1-0528 精确模型卡是版本变化和实际推理量同时变化的局部例子，不确定单一因素因果。早稿、修订、主题排除、机构范围与外部缺口另见下文。

## 2. 来源覆盖

入口与范围见[原始证据与筛选记录](../_sources/daily-20250530/RESEARCH.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原始 Research 专属快照 06-02 首屏 05-23→04-14，核 o3 Operator 与 Codex 系统卡日期；日期限定检索未见本窗新技术原件 | 已检查 | 只覆盖该技术列表和具名补检，不覆盖产品功能日志 |
| SRC-ANTHROPIC | 05-29 Research 快照、05-30 News 快照和 Claude 4 正式索引；最近资讯为窗外且非技术的董事任命 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind 05-28 Research、Google Research 06-03 Publications 快照及当窗主题定点；目录中的年份字段不替精确发布日期 | 已检查 | 无法对动态库声称无遗漏；用户指定 OpenReview 身份独立保留，不绕过 |
| SRC-META-AI | 05-29 Research 与 05-30 Blog 快照：FAIR 原始研究发布为 05-14，Llama Startup 05-21 是生态活动，未见当窗符合项 | 已检查 | 只涵盖开放模型、架构、训练范围 |
| SRC-QWEN | 05-30 北京时间博客快照首条 Qwen3 为 04-29；补 QwenLM 新仓单页 0 条 | 已检查 | 创建检索不代表无已有仓库改版 |
| SRC-DEEPSEEK | 官方 API 05-28 公告、作者模型仓库 05-29 固定卡 | 已检查 | 权重首次公开时刻未由提交历史认证 |
| SRC-MOONSHOT | 博客的 MoBA/Moonlight 与当窗组织查询；正式 Kimi k1.5 v3 公告入窗，但与 v2 的训练/评测承诺未见实质技术差额 | 已检查 | 保留 k1.5 原公告定位和校对证据 |
| SRC-TENCENT-HUNYUAN | 按用户要求不查该机构及替代入口 | 受阻 | 停止项；不支持来源覆盖断言 |
| SRC-ZAI | 中文 Research 原站动态目录、官网发布说明、THUDM/zai-org 原始仓库切片 | 受阻 | 当前目录未给可判的近窗历史列表；未把创建仓库 0 条当成没有研究 |
| SRC-BYTEDANCE-SEED | 06-06 原站 Research 切片，BAGEL/Seed1.5-VL 为 05-20 或更早，MMaDA 目录为 05-21；当窗组织新仓 0 条 | 已检查 | 公开论文目录当前首页含后出条目且可翻页；本次用历史 Research 与具体主题补检，不遍历当前 279 条档案 |
| SRC-BAIDU-ERNIE | 06-30 文心博客快照仅显示 ERNIE 4.5 正式开源；点查技术报告为 06-29，组织 05 月末新仓 0 条 | 已检查 | 限当窗语言/多模态、训练/推理，没有推定历史官网含所有发布 |
| SRC-XIAOMI-MIMO | MiMo 官网和 XiaomiMiMo/MiMo-VL 提交；仓库创建为 05-29，实质 README、模型卡提交均为 05-30 | 已检查 | 建仓时间不等于公开正文；窗外线索已交下一日 |
| SRC-MINIMAX | 中英文与 Agent Blog 当前入口、组织建仓切片；定位到的 M1 原稿发布在 06 月，英文最邻近快照仍是 2026 | 受阻 | 缺当窗原站索引，不能用现代站当前首页宣称 05-29 无命中 |
| SRC-ARXIV | 05-29 官方公告单页复取，页内 New/Cross/Replacement 为 660/82/475；主线主题标题查漏，具名版本见原始记录 | 已检查 | 数量为全计算机学科原榜，不是候选、初筛数或全学科召回 |
| SRC-OPENREVIEW | 用户要求停止同一指定原件及替代入口 | 受阻 | 本记录不对该身份作实质判断 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MemOS: An Operating System for Memory-Augmented Generation (MAG) in Large Language Models](https://arxiv.org/abs/2505.22101v1) | 2025-05-29 | 以统一对象描述异构记忆的来源、权限、激活与生命周期；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有证据是设计，不承诺各形态可互换 |
| [ReliableEval: A Recipe for Stochastic LLM Evaluation via Method of Moments](https://arxiv.org/abs/2505.22169v1) | 2025-05-29 | 把词面敏感性转为显式的抽样总体、误差容忍和预算问题；2 + 1 + 3 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Speculative Decoding Meets Quantization: Compatibility Evaluation and Hierarchical Framework Design](https://arxiv.org/abs/2505.22179v1) | 2025-05-29 | 同时比较接受进度、量化目标单步和草稿验证费用，用中间模型将上游树转为目标的链；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [DeepSeek-R1-0528 固定模型卡](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528/raw/4236a6af538feda4548eca9ab308586007567f52/README.md) | 2025-05-29 | 同一报告同时揭示模型版本差、AIME 平均输出量以及交互合同变化；1 + 2 + 2 = 5 | 深入完成 | 仅报告：无固定生成量的因果对照、未披露后训练配方 |
| [More Thinking, Less Seeing?](https://arxiv.org/html/2505.21523v1) | 2025-05-29 | 按生成长度分别观察图像对齐与推理准确，不以最终分数代过程感知；2 + 1 + 2 = 5 | 标准完成 | 仅报告：回溯相关和报告级训练数据比较 |
| [Is Attention Required for Transformer Inference?](https://arxiv.org/html/2505.21535v1) | 2025-05-29 | 已训 ViT 的 attention 用逐块蒸馏替换成 LSTM，再支付剪枝成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短视觉分类不直接改变 LLM 长程机制 |
| [Fast and Cost-effective Speculative Edge-Cloud Decoding with Early Exits](https://arxiv.org/html/2505.21594v1) | 2025-05-29 | 以前置估计在远端最终验证仍在跑时并行起草，失败则舍弃；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单客户原型与特定网络边界 |
| [KPerfIR](https://arxiv.org/html/2505.21661v1) | 2025-05-29 | 编译器 IR 让 profiling 识别区域并校正插桩扰动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双 GPU 栈局部工具实证 |
| [Rethinking Chunk Size For Long-Document Retrieval](https://arxiv.org/html/2505.21700v1) | 2025-05-29 | 用固定切块基线说明语料、答案范围和 embedding 共同改变检索最优点；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Born a Transformer — Always a Transformer?](https://arxiv.org/html/2505.21785v1) | 2025-05-29 | 将预训练后的左右复制偏差与理论可长度泛化的任务区分；2 + 1 + 3 = 6 | 标准完成 | 仅报告：合成任务及有限近自然对照不扩大模型能力边界 |
| [EFIM](https://arxiv.org/html/2505.21889v1) | 2025-05-29 | 变换填充输入顺序来保复用，同时用片段 tokenizer 训练修复补全粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重训和同一编辑点行为的专用方案 |
| [Towards Efficient Key-Value Cache Management for Prefix Prefilling in LLM Inference](https://arxiv.org/html/2505.21919v1) | 2025-05-29 | 缓存 metadata 同时受连续批查与随机查约束，和 tensor 字节传输分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：trace replay 非服务容量证明 |
| [RedTeamCUA](https://arxiv.org/html/2505.21936v1) | 2025-05-29 | 沙箱防御评估分开越权意图、实际终态与到达被测状态的能力；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不采用可操作攻击流程，也不据此授防护结论 |
| [Learning World Models for Interactive Video Generation](https://arxiv.org/html/2505.21996v1) | 2025-05-29 | 用可检索的空间索引历史和全局状态条件应对重访漂移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Safeguarding Privacy of Retrieval Data against Membership Inference Attacks](https://arxiv.org/html/2505.22061v1) | 2025-05-29 | 隐私防护需同时测检测人口、回答可区分性和合法检索效用；2 + 2 + 2 = 6 | 深入完成 | 仅报告：非形式隐私保证，不提供攻击方法 |
| [ReinFlow](https://arxiv.org/html/2505.22094v1) | 2025-05-29 | 将确定性 flow 改为有可计算转移似然的随机去噪链，再做在线 RL；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟环境适用，确定性 controller 无同比保证 |
| [RAD](https://arxiv.org/html/2505.22135v1) | 2025-05-29 | 将自投机接受进度用作 attention 层筛选信号，不靠均匀替换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择信号不等可删除层的通用因果判据 |
| [ForceVLA](https://arxiv.org/html/2505.22159v1) | 2025-05-29 | 以接触力后融合及早融合反证限定预训练感知接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对限定末端硬件、任务及路由实现的对照 |
| [NeoDiff](https://arxiv.org/html/2505.22165v1) | 2025-05-29 | 连续值噪声和分 token 去噪进度并存，时间预测单独控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件文本任务，非通用长文本执行结论 |
| [StateSpaceDiffuser](https://arxiv.org/html/2505.22246v1) | 2025-05-29 | 为扩散预测器提供持久压缩状态，并用返回已见地点隔离记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩状态不是显式可查询地图 |
| [Evaluation of LLMs in Speech is Often Flawed](https://arxiv.org/html/2505.22251v1) | 2025-05-29 | 成对预训练揭示 WER 掩盖过高已见 transcript 概率；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的数据污染证据边界 |
| [Test-Time Immunization](https://arxiv.org/html/2505.22271v1) | 2025-05-29 | 将安全检测器与受测试期更新的生成模型分置，测长期更新后的误报与退化；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不作为线上自更新授权或未知攻击防护承诺 |
| [360-LLaMA-Factory](https://arxiv.org/html/2505.22296v1) | 2025-05-29 | 补虚拟头打通不整除的 Ulysses rank，另测长序列训练的 shift 与 position IDs；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定并行框架实现、保留 hybrid/环替代 |
| [Transformers Pretrained on Procedural Data Contain Modular Structures for Algorithmic Reasoning](https://arxiv.org/html/2505.22308v1) | 2025-05-29 | 通过仅迁移 attention 或 MLP 分离程序数据的几种可转移先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型合成任务的组合条件 |
| [Advancing Expert Specialization for Better MoE](https://arxiv.org/html/2505.22323v1) | 2025-05-29 | 将专家分工和负载均衡分开，额外约束专家相似与路由区分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：后训练实验不担保生产负载 |
| [Scaling Reasoning without Attention](https://arxiv.org/html/2505.22425v1) | 2025-05-29 | 给出无 attention 的推理模型存在性和有界上下文状态实测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md) 的无 KV 但有压缩信息代价 |
| [A Closer Look at Multimodal Representation Collapse](https://arxiv.org/html/2505.22483v1) | 2025-05-29 | 用共享秩瓶颈解释弱模态为何消失，并对照蒸馏和 basis 重分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部理论和受控缺模态实验不认作通用融合定律 |
| [On the Surprising Effectiveness of Large Learning Rates under Standard Width Scaling](https://arxiv.org/html/2505.22491v1) | 2025-05-29 | 区分 CE/MSE 下 logit 增长与训练稳定，收窄宽度缩放结论；3 + 1 + 3 = 7 | 深入完成 | 仅报告：所证参数化/SGD 极限不能升格成底模学习率处方 |
| [Test-Time Alignment of Discrete Diffusion Models with Sequential Monte Carlo](https://arxiv.org/html/2505.22524v1) | 2025-05-29 | 在离散扩散的测试期引入 reward guidance，分清目标、proposal 近似与重加权成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限样本和所测噪声流程的条件对照 |
| [The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models](https://arxiv.org/html/2505.22617v1) | 2025-05-29 | 用一阶熵变化拆出 token 协方差项，区分 blanket 熵正则与条件更新；2 + 2 + 3 = 7 | 深入完成 | 仅报告：不采用普适经验曲线，不将一阶模型核算误当实际 GRPO 的熵保证 |
| [Fast-dLLM](https://arxiv.org/html/2505.22618v1) | 2025-05-29 | 分开近似跨步 KV 和按置信度并行，用消融解释组合收益与误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [On Learning Verifiers for Chain-of-Thought Reasoning](https://arxiv.org/html/2505.22650v1) | 2025-05-29 | 给分布平均正确率与拒绝任意错误证法两种不同监督/样本复杂度；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有限证明空间的理想学习模型 |
| [VScan](https://arxiv.org/html/2505.22654v1) | 2025-05-29 | 视觉编码合并与语言模型中层压缩是不同决策，且不能用 prefill 代总成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型/任务相关预算和层选择 |
| [SageAttention2++：当窗 v2 纠错](https://arxiv.org/html/2505.21136v2) | 2025-05-29 | 重要修订：FP8 量化范围中的 P 配置纠正，影响数值复现；不重复评分 | 深入完成 | 仅报告：纠错不扩展硬件与质量保证 |
| [FireQ：当窗 v2 纠错](https://arxiv.org/html/2505.20839v2) | 2025-05-29 | 重要修订：与 QServe 比较的 Llama2 模型身份修正；不重复评分 | 深入完成 | 仅报告：保持比率与精确模型/层级绑定 |
| [GRPO Effective Loss：当窗 v3 修订](https://arxiv.org/html/2503.06639v3) | 2025-05-29 | 重要修订：增加有 clipping 表达、成功固定点局部收敛条件与小型实验；不重复评分 | 深入完成 | 仅报告：条件性理论不代神经 policy 实际更新 |
| [SynLogic：当窗 v3 修订](https://arxiv.org/html/2505.19641v3) | 2025-05-29 | 重要修订：将可验证逻辑数据的联合后训练对照分到数学与代码；不重复评分 | 深入完成 | 仅报告：预算指标不同，不外推全部混合配比 |

## 4. 证据与知识整合

### [MemOS: An Operating System for Memory-Augmented Generation (MAG) in Large Language Models](https://arxiv.org/abs/2505.22101v1)

[v1 短稿](https://arxiv.org/html/2505.22101v1) §4.1–4.4 将可独立存储的明文、与模型执行条件绑定的激活及参数状态放进公共 MemCube 接口，不等于统一成一种载荷。对象标注来源、治理权限与使用信号；接口层将请求转为操作序列，操作层选择资源与版本状态，存储层管理权限、审计和迁移。§4.2 给出跨形态转换的设计方向，不给便携激活、参数可逆导出、跨租户隔离正确性或成本的实证；原版是架构短稿，无对照、运行配置或性能验证。Ch77 [开篇](../../../../books/part-07-agent/77-memory.md)已区分载体与 memory policy、typed write 与 authorized read；不以该设计为由写入可验证的跨形态转移机制。

### [ReliableEval: A Recipe for Stochastic LLM Evaluation via Method of Moments](https://arxiv.org/abs/2505.22169v1)

[v1](https://arxiv.org/html/2505.22169v1) §2 式 (4) 将可靠性限定为给定语义保持的提示变体空间中，性能均值和方差估计超过允许误差的概率；§3 用参考模型对较大样本进行估计，再以子样本偏差分位确定起始预算。§4.1–4.2 的五模型、MMLU/GPQA-Diamond/SimpleQA 对照用 100 个变体、误差 0.01 和概率参数 0.1；模型、任务的收敛速度不同。小参考模型 Llama-3.1-8B 对较大模型的经验保守实例不等任意替代模型上界。有限参考样本、题量与 decoding 条件都是误差源，测量提示措辞并非同提示随机重复，更不能认证变体等义或真实用户总体；成本含变体制备与参考模型调用。Ch66 在固定问法/换问法测量后增补抽样预算选择，写前、写后独立通过。

### [Speculative Decoding Meets Quantization: Compatibility Evaluation and Hierarchical Framework Design](https://arxiv.org/abs/2505.22179v1)

[v1](https://arxiv.org/html/2505.22179v1) §3.1–3.3 图 2–4 在所测量化及 GPU 组合中显示：接受长度可随树放宽提高，但 4-bit weight 目标的树验证费相对已变快的单步解码增长更快；W4A16 Llama-3-8B/A100 在 60 节点树约为单步的 1.8 倍，FP16/W8A8 小于 1.2。减少节点和减少草稿前向是两项不同干预。§4 的 HierSpec 先在 W4A16 小模型上消化 EAGLE-2 树，将其得到的序列交同精度 W4A16 Llama-3-70B 最后验证；不改变最终验证权。单 80 GB A100、SpecBench 六类任务，表 2 最佳组合平均 98.19 token/s、约 1.31×最佳 EAGLE-2；这是 decode 指标，表 3 的 drafter prefill 平均 76.4 ms（EAGLE-2 6.4 ms）另外计。实际输入输出长度分布、生产并发与 SLO Not Disclosed；不外推不同 kernel、批量、量化质量或目标分布。v2 提交时间不算本窗公开日期。Ch48 在已有验证形状/批量的成本框架中增补量化后应重新测偏移与分层选择，写前、写后独立通过。

### [DeepSeek-R1-0528 固定模型卡](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528/raw/4236a6af538feda4548eca9ab308586007567f52/README.md)

只读 `4236a6af538feda4548eca9ab308586007567f52` 的卡片。§1、§2 将 AIME 2025 的 Pass@1 70.0%→87.5% 与平均每题 12K→23K token 同时报告；设定最大生成 64K、抽样温度 0.6、top-p 0.95、每题 16 次估计 Pass@1。相同上限不是相同实际测试计算量；也有 SimpleQA 30.1→27.8 的反侧，不能从 AIME 推通用支配。§4 列出本版支持 system prompt、不再要求手工前缀的本地使用建议；它不是跨 checkpoint 的稳定架构协议。硬件、精度、并发、墙钟与训练算法具体差额 Not Disclosed；作者归因为额外计算与未披露后训练优化，报告不拆解因果、不接纳为长思考必然更优或某种 RL 技术胜出。官方 API 日标签 05-28，不与固定卡片时间或权重公开时间互换。

### [KPerfIR](https://arxiv.org/html/2505.21661v1)

§4–5 在 Triton 多层 IR 携带区域身份，用编译 pass 插入度量，再用 IR 可见的边界与结构估算插桩扰动；普通黑盒时间戳无法自动知道在测哪个 producer/consumer 区域。§6–7 的 Triton 3.0/LLVM 19.1、H100-HBM3/MI300X GEMM 与 FA3 对照只支持选定算子和硬件可见性的观察；时间/内存扰动本身计费，不能代厂商未公开计数器。应用级模型精度、批量、长度与 SLO 不适用，不外推为全部 kernel 的误差上界。

### [More Thinking, Less Seeing?](https://arxiv.org/html/2505.21523v1)

RH-Bench 与 RH-AUC 按多个生成长度切片测感知正确率和 reasoning，表 1 的 Qwen2.5-VL 派生 checkpoint 并非只改变长度的统一训练对照。注意力降低给出诊断线索而非视觉因果证明，训练集种类的分析依赖公开报告。保留「长推理评测同时验感知扎根」的局部反例，不推导更长推理必然幻觉或某个训练数据处方。

### [Is Attention Required for Transformer Inference?](https://arxiv.org/html/2505.21535v1)

§3–4 对 DeiT 用多头 LSTM 作序列映射代材，以块级蒸馏和非均匀剪枝保住视觉任务能力；并非拆掉 attention 后不训练即可运行。表 1–3 的 ImageNet/下游分类、224/384 分辨率、EPYC 9254 与 A6000、百次读数只界定短视觉序列上的资源折中，CPU 的收益不能给长文本、长视觉语言序列或完全不同 accelerator 回签。

### [Fast and Cost-effective Speculative Edge-Cloud Decoding with Early Exits](https://arxiv.org/html/2505.21594v1)

§3–4 让云端目标的中间结果预告下一段，边端不中断现有最终验证就提前起草；只有最终验证能提交，预告不对时有白做草稿与跨网耗时。表 5 等测 Jetson Nano/Vicuna-68M 与 A100/Llama2-7B，单客户 Python 原型；§4.4 另是 Orin 机器人异构任务，由另一个网络与帧工作负载决定。两者不可拼成统一速度；文中对更大模型的模拟亦非实测。

### [Rethinking Chunk Size For Long-Document Retrieval](https://arxiv.org/html/2505.21700v1)

§3–5 固定 LlamaIndex splitter，无 overlap 比较 64/128/256/512/1024 tokens，Stella/Snowflake 的 Recall@K 随语料与答案位置变化，短实体答案与长解释任务方向能反转；部分长文档为拼合数据，相关性靠字符串匹配且不测生成答案、延迟或 chunk 质量。Ch76 的「文档切分」已经拒绝全语料通用 chunk size，并按结构、语义和父子检索选方案；本项局部比较作定点原证，不把医疗语料分数用于领域结论。

### [Born a Transformer — Always a Transformer?](https://arxiv.org/html/2505.21785v1)

§3 定义受限 C-RASP 操作类；§4.1–4.3 以配对复制/检索、模板与长度比较发现所测已预训练模型偏向右侧，指令移除仍出现。定点微调使可长度泛化的配对更对称，却没有消除较难自然样式复制的细微错误。§4.4 的 circuit 分析提供机制线索，不从局部干预推出所有语言模型的方向或任意有限长度失败；不以自然样式 Git 测例作为真实仓库修改的成功证据。

### [EFIM](https://arxiv.org/html/2505.21889v1)

§2.2–§3 用每用户会话比较旧左段，把 prompt 排为「左侧公共段→右段→左侧新增→待填」，右段增长时保 PSM 回退；不是把整个右段总放在提示开头。片段 tokenization 的继续训练支持半词，不能直接给旧 checkpoint 换模板。§4–5 两个 code/通用 LLM 继续训练、HumanEval Infilling 与 CCEval 检查半词；vLLM 0.6.2/A100 的 16 用户、5 轮、平均输入/输出 2355/128 token 的闭环模拟支持局部时延、吞吐差额。另付 StarCoderData 继续训练（作者报 64 A100），不能用不同 GPU 型号的小时直接比成本；真实负载与 SLO 未证。

### [Towards Efficient Key-Value Cache Management for Prefix Prefilling in LLM Inference](https://arxiv.org/html/2505.21919v1)

§II–III 用 Mooncake 公开产线 trace（一小时 tool/agent 切片正文）发现热前缀与请求中连续块聚集；均值 86.8% 的块属于至少两个连续块的段。Redis、CHIME、Sherman 回放以 32 B hash→8 B 地址模拟 range/search，Fig.3 的 p99 是索引操作，不含 cache tensor 传输、GPU 恢复、请求排队或真实 TTFT。不能据此给某个 KV store 签部署收益；需要先对同一层和同一 trace 分别测 metadata 与读回成本。

### [RedTeamCUA](https://arxiv.org/html/2505.21936v1)

v1 §3–5 定义执行终态与「曾试图执行越权目标」两级指标；仅出现在测试状态和从原始任务走完两种设置有不同分母。论文大集合 864 例，§5 的 end-to-end 只在 50 个受限任务中，不能与总体指标直接拼接；未达终局也可能是能力不足而非防护，judge 对 attempt 的判断同样不是真实授权。§8 样例路径、模型版本和沙箱覆盖有限。仅保留防御验收的分层结论，不记录可操作测试步骤、攻击内容或配置。

### [Learning World Models for Interactive Video Generation](https://arxiv.org/html/2505.21996v1)

§3.2–3.4 将根据位置/朝向取回的历史画面与全局状态条件一起给视频扩散模型，并在训练期教模型消费检索帧；不是把窗口简单拉长。§4.3–4.5、表 1–4 的游戏轨迹、300 帧重访和长 rollout 分别测一致性与误差累积，删检索/训练组件均回退，但判别器与逐像素指标各有混杂。Ch25 已写 pose 检索、参考帧/观测与真实可提交状态不同，含 CityRAG 与游戏案例；不能外推物理真值、无限世界一致或控制安全。

### [Safeguarding Privacy of Retrieval Data against Membership Inference Attacks](https://arxiv.org/html/2505.22061v1)

v1 表 2–4、6 通过独立的检测、正常查询效用和可区分性实验检查防御，而不是只报告一个判别分。选择平衡过的正负样本，正类口径特指目标成员，不能与把所有异常查询作正类的其他评估直接比。正常响应效用、基线阈值与总体随 corpus 变化，测试集对照不是差分隐私正式证明或权限控制替代。仅提取防御评估边界，不记录可用于重现攻击的内容。

### [ReinFlow](https://arxiv.org/html/2505.22094v1)

§4.1–4.4 对确定性 flow 路径引入可学习噪声，使给定离散去噪状态的 Gaussian transition likelihood 可显式累乘成路径似然；不等于任意连续 ODE endpoint 密度或无条件精确控制。§5 和 Appendix wall-clock 用仿真 locomotion、Franka Kitchen、Robomimic 操作，主要单 RTX 3090，Transport 两张 A100；训练从低质量或过小示教出发可失败（Square 16 episodes 例），wall-clock 和成功率须分开，不用模拟均值签真实机器人行为。

### [RAD](https://arxiv.org/html/2505.22135v1)

§3–4 先评估跳过不同 attention 层作自投机草稿时的进度，按代理信号为 SSM 替换与定点再蒸馏挑位置；最终 hybrid 结构和原投机诊断是不同执行协议。比较等间距与优化位置，附录另有反向选择；使用 8B/70B teacher 的合并结果不能作公平师生大小单因果。LongBench/Passkey 的局部回退、搜索方差和非全局最优性不允许把「冗余」解释成训练外总能删的层；搜索、重训与实际显存墙钟都要计。

### [ForceVLA](https://arxiv.org/html/2505.22159v1)

§4–5 把六轴力信号加在预训练视觉语言输出之后，通过 force-aware 专家与 proprioception 条件进入流模型，而非改视觉编码输入。五种接触任务约每任务 50 次示教、按任务 10–20 次验证；平均 37.3%（无力）→40.2%（直接加力）→60.5%（本文融合），后者比无力高 23.2 个百分点。§5.4 早融合回退表明融合位置重要；特定机械臂、示教和终态标准不授物理闭环安全或一般更优。

### [NeoDiff](https://arxiv.org/html/2505.22165v1)

§3.1–3.4 用 Poisson 驱动异步位置进度、连续值噪声和反向时间预测，将各 token 进度与外部步序分开。§4 表 1–5 的 IWSLT/WMT、QQP、简化与问句生成分别用 BLEU/SacreBLEU；beam/MBR 与 baseline 的报告/复现口径并非全配平，单任务的时间预测消融未证通用文本训练可替代 AR。时间 predictor 及额外采样均计费；真实服务配置与 SLO Not Disclosed。

### [StateSpaceDiffuser](https://arxiv.org/html/2505.22246v1)

§3–5 用 Mamba 分支压缩动作/观测历史，再让当前扩散观测模型读取；清空早期 state 后重访能力下降。MiniGrid 量化多数给定真实历史只预测下一帧；3D 游戏用有限生成前缀，且视觉保留与 PSNR 示例可反序，不能合并为长程开放世界自回归胜出。固定状态不等无损记忆，坐标寻址、外部真值和控制能力均未由此实证。

### [Evaluation of LLMs in Speech is Often Flawed](https://arxiv.org/html/2505.22251v1)

§II–IV 以文本匹配检查 LibriSpeech/Common Voice 所涉公开语料，并对 30B tokens 的干净/混入文本预训练及同源 ASR 评测做局部对照。表 I 五 seeds 平均中，较大 6.9B 模型给已见转录更高概率，但 WER 不需要同比变化；网页/书目匹配也不能证明每个模型实际训练包含该语料。Ch66「Dataset 是受治理的评估资产」已区分血统、字符串匹配和真正模型范围；不将作者自训证据授给任何未审模型。

### [Test-Time Immunization](https://arxiv.org/html/2505.22271v1)

v1 方法分开冻结的检测和测试期安全微调，避免更新生成模型时覆写检测器；表 1–3 的文本/图像防御指标和附录的顺序更换切片需与检测 TPR/FPR、正常效用及重复暴露一起看。所测模型、检测/生成约定和在线更新预算受限；附录 E 未核 70B+ 和与其它防护组合。不能因有限条件下降低违规输出就允许生产接收不可信训练信号、在线自更新或宣称普遍安全。

### [360-LLaMA-Factory](https://arxiv.org/html/2505.22296v1)

§3.3、§4–6 保证序列切分后 loss 对齐，Ulysses 以虚拟头配平必要的 head 维度，不改真实有效头的输出；额外头和 all-to-all 仍有显存/通信成本。§5.2 的 Qwen2.5-0.5B、8K、BF16/ZeRO-3/SFT 和 DPO 小实验验 position IDs；§6 另用最长超 200K 样本、batch 1 与 8×A100 查性能，不把两个测试人口拼成统一验证结果。工具实现和 Ring/结合策略仍须按 head GQA 分组、硬件拓扑和正确性逐项比较。

### [Transformers Pretrained on Procedural Data Contain Modular Structures for Algorithmic Reasoning](https://arxiv.org/html/2505.22308v1)

§3–5、表 1/附录表 4–6 用简易程序数据预训练，再做仅 attention 或仅 MLP 的部分权重迁移；部分 set 型先验和 ECA MLP 互补，不意味着每种推理规则都有唯一神经模块。小模型、固定程序和合成任务，多任务常 10 seeds、乘法/语言模型 3 seeds；能力可组合是所测结构证据，不是自然语言大模型可直接拼装的训练合同。

### [Advancing Expert Specialization for Better MoE](https://arxiv.org/html/2505.22323v1)

§2–4 将辅助负载项保留，再增加专家正交性与路由输出方差目标；同基线切片的三种 MoE/11 benchmark 表 1 和损失消融图 4 支持二者可分开检验。容量比和 downstream accuracy 不测生产链路负载、拥塞、跨域稳定或净资源，不能用最高改进归因每一项或称路由已普适最优。

### [Scaling Reasoning without Attention](https://arxiv.org/html/2505.22425v1)

§2–4 将 Mamba-2 SSD 与两阶段合成课程一起改变；表 2 移除 PromptCoT 后有退步，性能归因不能全给 SSM。单 A100/vLLM 0.7.3 对 s1.1-7B 的长度区间变换只是两模型工作点；固定 recurrent state 指 token decode 每步，不意味着 prompt processing 常数成本、完整显存恒定或信息无损。Ch22 承载显式历史与压缩递推状态的取舍，保留注意力与混合分支。

### [A Closer Look at Multimodal Representation Collapse](https://arxiv.org/html/2505.22483v1)

§3 将弱模态信号被共同融合秩瓶颈中的噪声淹没拆为假设与可检验机制；蒸馏、显式 basis 重新分配是不同干预。§4 与附录 MIMIC-IV/avMNIST 只支持受控融合/缺失切片；缺失模态替代仍低于按已见模态专训的参照，训练/表示预算也不同。无临床使用结论，亦不从这些标签推 VLM 端到端通用理论。

### [On the Surprising Effectiveness of Large Learning Rates under Standard Width Scaling](https://arxiv.org/html/2505.22491v1)

§4、Fig.3 的 SP/SGD 宽度 (n) 极限在 `η∝n^−α`、`1/2≤α<1` 时区分 CE 下受控 logit 增长与 MSE 下稳定性崩解；结论要跟着输出梯度、固定训练步/层宽缩放前提，数值上 logits 更大不是所有训练发散。§5 与 Fig.5 区分最大稳定与最优 LR；MNIST/CIFAR MLP、Pythia GPT（到 1.4B）、SGD/Adam 的宽度实验不是对任意 architecture、optimizer 或学习率日程的证明。适用条件变化时须重新调参和观察隐藏状态，不将渐近指数当部署处方。

### [Test-Time Alignment of Discrete Diffusion Models with Sequential Monte Carlo](https://arxiv.org/html/2505.22524v1)

§3–4 将终局 reward 倾斜的目标、用近似 reward 变化提出样本、再做粒子重加权分开；一阶与 Gumbel-Softmax 是 proposal 近似，不是精确梯度或有限粒子保真证明。合成与图像对照不能迁到文本长程；附录的 binarized MNIST 吸收式 unmask 例显示，像素提交后不能修改会削弱 guidance，ReMDM/UDLM 的可更改路径不是同一过程。全部奖励评估、重采样和粒子状态付费，未验生产墙钟和质量保证。

### [The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models](https://arxiv.org/html/2505.22617v1)

§2 的指数拟合是训练轨迹相关，不是熵耗尽必然决定可达能力。§3 的一步协方差在 tabular softmax 控制下是小 logit 更新的一阶式；一般共享神经参数、policy update 与状态人口变化不能以同一证明替代。§4 Qwen2.5/数学/DAPO-MATH 在指定温度、八响应、过滤全对/全错及多个 update 下比较 Clip-Cov/KL-Cov 与普通正则，支持把训练更新的 token 选择与全局熵指标分开验，不签固定系数、单调性或无额外成本。Ch33 的协方差和熵控制已有邻近机制；该拟合与有限实验不另立理论写入。

### [Fast-dLLM](https://arxiv.org/html/2505.22618v1)

§3–§4 的近似 PrefixCache/DualCache 假设连续去噪步中当前块之外的 K/V 变化小；DualCache 还保留未来 masked 后缀的旧 K/V，完成一个块后再刷新。按阈值平行提交不会恢复真正 joint，不能类比为 causal KV 的精确不变性。两项均有消融。单 A100 80 GB、batch 1，LLaDA/Dream 与四组任务，27.6× 是 LLaDA 的 8-shot、生成上限 1024、DualCache 相对该 vanilla 基线的局部峰值，不能说比 AR 普遍快；换块长/阈值有质量回退，缺实际并发与 SLO。Ch24 的 masked/diffusion 机制层已有置信方式、近似 cache 与 exactness 的区别，不另叠比例。

### [On Learning Verifiers for Chain-of-Thought Reasoning](https://arxiv.org/html/2505.22650v1)

§2–4 先以随机问题/轨迹的 PAC 错误率作简单验证，再要求可信验证器面对高概率问题接受足量正确 trace、拒绝任意错误 trace；有 gold 轨迹访问、realizability 与有限 step alphabet 的条件会改变样本上界，不同 completeness 版本也有下界。理论没有模型、硬件或生产性能指标，不把有限假设推及开放 CoT 的 soundness、对抗鲁棒或实际判分器。

### [VScan](https://arxiv.org/html/2505.22654v1)

§3–5 将视觉编码端的全局/局部扫描合并，与 decoder 中层裁剪分两步；表 6 的 LLaVA-NeXT-7B 测时分别报 prefill 与总推理，两项不能互代。保留率极低时细粒度任务退步，Qwen 部分基线由作者重做。各模型的保留率、层位置与输入形态不能混用；并发、生产尾延迟和任务一致性不能由单点 FLOPs 或该离线测时推断。

### [SageAttention2++：当窗 v2 纠错](https://arxiv.org/html/2505.21136v2)

只比较 [v1](https://arxiv.org/html/2505.21136v1) 与本窗 v2 §3.1、表 2：原文所选 `P_r=112,V_r=4.5` 改为 `P_r=224,V_r=4.5`，新版与表中实际配置对应；v3 在 06-06 UTC 才提交，不回投。FP8 输入加 FP16 局部累加再汇入 FP32 的方案对范围和累计条件敏感；CogVideoX attention similarity/误差与 RTX 4090/5090 kernel evidence 不保证跨硬件/模型安全或端到端 3.9×。不以改一处参数回签所有旧结果。

### [FireQ：当窗 v2 纠错](https://arxiv.org/html/2505.20839v2)

定点比较 [v1 与原日报](../29/README.md#fireq) 及 v2 图 5 解释：对 QServe 的 1.68× 由 v1 文本所写的 Llama2-8B 改为 Llama2-7B，batch 16；所说是 FFN 层 INT4–FP8 kernel 吞吐。FP8 scaling/寄存器 dequant 是作者归因，不是统一端到端速度、所有激活分布无损或并发 SLO。v3 于 07-18 UTC 提交，不用后版反证该历史差额。

### [GRPO Effective Loss：当窗 v3 修订](https://arxiv.org/html/2503.06639v3)

与 [v2](https://arxiv.org/html/2503.06639v2) 定点比较，v3 写出含 clip 的二元 reward 表达，而分析主线另取不 clip、按概率空间优化的重要化简。Theorem 3/局部导数阈值只对指定参考策略、问题内固定点条件成立，图 4 有不收敛例，不能把固定点更好改写成实际更新必然收敛。GSM8K/Qwen2.5-0.5B-Instruct，一节点分配 1 GPU serving+7 训练、每题 50 样本；一个 epoch 的小实验只证该轨迹，不证明所有实作等价。

### [SynLogic：当窗 v3 修订](https://arxiv.org/html/2505.19641v3)

与 [v2](https://arxiv.org/html/2505.19641v2) 定点比较，v3 扩清可控难度的 35 类数据、Qwen2.5-7B 只训数学/代码对其分别混入逻辑、以及 32B Mix-2/Mix-3 的对照。§2–4 的逻辑可由各题 verifier 给 binary outcome；固定步数并不固定每域 token 支出，数据量、平均 trace 长度和 mix 构成仍需分离，同一 7B 平台上的局部收益不能批准任意配比或从「自我反思」措辞反推认知。只采本版有明确对照的有限场景，不用 06-04 才提交的 v4 补历史。

## 5. 缺口与下一步

本窗终态保留项：腾讯混元及用户指定 Google OpenReview 身份保持停止，无授权不经替代入口恢复，亦不从其空白推无命中。智谱与 MiniMax 缺 05-29 可判历史目录；仅够确认已找实的窗内/外原件。这些缺口不用于正面证据、不进入 Books、不支撑无遗漏或性能、安全保证。取得带窗口前后边界的官方列表快照、带日期的原始发布记录或官方历史项目日志后，定点重开受影响项。DeepSeek 已采的是卡片公开修订；仅在取得有原始时间戳的发布公告或官方可访问权重记录时定点重开独立权重事件，不用上传记录代证。

窗外：MiMo-VL 建仓时间不作 05-29 技术发布，05-30 才观测到含实质内容的初始公开提交与官方模型卡记录；提供下一日报单独核验。

## 6. 复核

复核者：`/root`（非日报作者）

结论：通过

回读 36 条精确 arXiv 原公告位置与正文证据、四项修订涉及的差额、DeepSeek 固定卡片及其报告窗口；保留 05-28 API 和 05-30 MiMo 正文的归属。首批核过 EvidenceMoE、Data Mixture Survey；后批抽查 AgentDNS、Agent 拓扑立场稿和 Kimi k1.5 v3，分别区分架构意向、研究议程和非实质修订，不等于全榜逐条验收。收窄 VScan 测时陈述；Ch48 与 Ch66 实际前后文写后通过。详细边界见[证据记录](../_sources/daily-20250530/RESEARCH.md)。
