# Daily Research — 2025-02-21

**规范：** V3
**窗口：** 2025-02-20 ～ 2025-02-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:53:05+08:00

## 1. 结论

Autellix 改变了排队的计量单位：短的单次调用未必属于短程序。用串行累积服务或并行关键路径的近似把一项任务中的多次模型调用关联起来，但这既不预测剩余时间，也不判定分支就绪。这个差额已进入 Ch56。长上下文研究要分开**缓存配额、逐出资格与回取选择**；主线评估则要把**答得对、用到了证据、在可接受风险下愿意回答**拆成不同问题。

已处理 40 个唯一候选家族：37 个首次论文事件、1 个同模型的新技术披露、2 个重要修订。已完成 37 项标准、3 项深入审阅，Books 整合 1 项、已有覆盖 1 项、其余仅报告。官方宽榜计数不是贡献候选数；未恢复的目录及精确日期单独限制覆盖。

## 2. 来源覆盖

详见[发现、停止位置和原始筛选记录](../_sources/daily-20250221/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官网 Research 与官方 RSS 的 02-18～21 条目 | 已检查 | 02-20 Uber 客户应用不是新机制；02-21 安全公告窗外 |
| SRC-ANTHROPIC | Research、Sitemap、News 定点查模型、Agent、可靠性；02-24 Sonnet 3.7 官宣窗外 | 受阻 | 有日期的当期 Research 历史目录待恢复，见 §5 |
| SRC-GOOGLE-AI | DeepMind Blog p8 读过 02 月主线标题，另查 Research Publications 和 Google Research Blog | 受阻 | Google Research 当期研究目录未覆盖；不是全集团排除 |
| SRC-META-AI | Research/Blog 检索，02-20 DINOv2 医疗应用范围外；MLGym PR #1 与精确 base README 已核 | 受阻 | 历史 Research 切片和 MLGym 公开时点，见 §5 |
| SRC-QWEN | 官博、Blog GitHub 02-15～25 提交，01-26 旧公告与技术报告 New #382 差分 | 已检查 | 02-20 Blog 提交是修复 404；只收技术报告新增配方 |
| SRC-DEEPSEEK | 官方主页与 API Docs 有界回查，日期入口 404，官方域近邻查询未见必要原件 | 受阻 | 当前动态主页不是历史日目录，见 §5 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 与 [MoBA 仓库](https://github.com/MoonshotAI/MoBA) 02-16～21 提交、arXiv New #23 | 已检查 | 同核心机制已公开，非新家族；窗内未定位实质变更 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不访问官方、GitHub 或镜像，不处理相关或无法隔离内容 | 受阻 | 仅在用户解锁时按明确范围重开 |
| SRC-ZAI | 首查官方 Research 与发布说明，日期/题材检索 | 受阻 | 没有可核本窗日期的历史目录，见 §5 |
| SRC-BYTEDANCE-SEED | 官方 Research、Public Papers，英文 API 年 2025：论文 p60→80、技术 Blog p20 | 已检查 | 论文日期 02-25→02-17、Blog 02-25→02-12；接口切片无目标日条目 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客与官方 release 版次，定点核到 06-30 开源 | 受阻 | 不能从当前公开版本表推断老目录全覆盖，见 §5 |
| SRC-XIAOMI-MIMO | 官方主页和 XiaomiMiMo 公开仓库最早记录 | 不适用 | 首个 MiMo 工件 2025-04，窗口早于该来源 |
| SRC-MINIMAX | 英文、中文技术博客，01-15 MiniMax-01 官宣已核 | 受阻 | 重整后的 Blog 未恢复本日历史日期切片，见 §5 |
| SRC-ARXIV | [官方历史公开列表](https://web.archive.org/web/20250221001126id_/https://arxiv.org/list/cs/new)；12 类主题切片、当批 New/Cross/Replacement 定点差分 | 已检查 | 首公开待定的 MMTEB 在 §5 隔离；不是全榜普查 |
| SRC-OPENREVIEW | 仅跟进 MMTEB 和 MATS 同稿公开日；用户暂停的单项不访问 | 受阻 | MATS 已区分投稿与公开；MMTEB 更早稿日期未闭 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Bi-Fact: A Bidirectional Factorization-based Evaluation of Intent Extraction from UI Trajectories](https://arxiv.org/html/2502.13149v1) | 2025-02-20 | 轨迹意图拆成双向的可核事实，区分遗漏约束与添加无依据事项；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：UI 人标切片只验度量，不认证任务完成/授权。 |
| [Thinking Preference Optimization](https://arxiv.org/html/2502.13173v1) | 2025-02-20 | 把已有长解与同题短解配成 post-SFT 偏好，显式改变长度—正确率取舍；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：同题长短解仍混有来源与输出成本。 |
| [BaKlaVa — Budgeted Allocation of KV cache for Long-context Inference](https://arxiv.org/html/2502.13176v1) | 2025-02-20 | 在相同缓存总预算下从均匀逐出扩展到 layer/KV group 的异质配额；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：逻辑 KV 配额不验证实际 HBM/墙钟。 |
| [KL Penalty Control via Perturbation for Direct Preference Optimization](https://arxiv.org/html/2502.13177v1) | 2025-02-20 | 把全局 KL 系数变为逐 preference pair 的局部约束；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：逐对 β 仅在所测对齐协议。 |
| [Benchmarking Post-Training Quantization in LLMs: Comprehensive Taxonomy, Unified Evaluation, and Comparative Analysis](https://arxiv.org/html/2502.13178v1) | 2025-02-20 | 把高 bit 小模型对低 bit 大模型的选型按家族、任务和等位宽拆开对照；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：质量表不是部署性能。 |
| [PTQ1.61: Push the Real Limit of Extremely Low-Bit Post-Training Quantization Methods for Large Language Models](https://arxiv.org/html/2502.13179v1) | 2025-02-20 | 把显著通道组织成低开销结构化掩码，再分配混精和分块标度；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：极低位布局未验服务成本。 |
| [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://arxiv.org/html/2502.13181v1) | 2025-02-20 | 复用同一层权重时，让每轮有依赖输入的低秩层级信号；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：共享参数不等少算，证据限小模型。 |
| [Neural Attention Search](https://arxiv.org/html/2502.13251v1) | 2025-02-20 | 训练模型判定 token 的缓存生命周期，不让所有 token 使用同一固定 window；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：未验证所学缓存生命周期的部署收益。 |
| [Multilingual Language Model Pretraining using Machine-translated Data](https://arxiv.org/html/2502.13252v1) | 2025-02-20 | 把高质单语网页翻译作为多语言预训练的一路可调语料，而不是把规模当质量；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：所测译文份额不能替代原生语料。 |
| [Stepwise Perplexity-Guided Refinement for Efficient Chain-of-Thought Reasoning in Large Language Models](https://arxiv.org/html/2502.13260v1) | 2025-02-20 | 用模型困惑度的变化筛除可裁剪推理步骤，按准确率和生成长度验收；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：PPL 代理和步对齐限制外推。 |
| [Revisiting Privacy, Utility, and Efficiency Trade-offs when Fine-Tuning Large Language Models](https://arxiv.org/html/2502.13313v1) | 2025-02-20 | 分开敏感训练 token 与非敏感测试 token，检验 PEFT 的经验隐私权衡；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：经验隐私不替代形式 DP。 |
| [Language Models Can Predict Their Own Behavior](https://arxiv.org/html/2502.13329v1) | 2025-02-20 | 在有可验证输出空间时从 prefill 预测最终行为，低信心走原生成路径；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：探针/门限证据不迁移开放生成。 |
| [Craw4LLM: Efficient Web Crawling for LLM Pretraining](https://arxiv.org/html/2502.13347v1) | 2025-02-20 | 将预训练质量打分前移到链接前沿，而非只用于采集后筛选；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：固定网页图不等线上爬取。 |
| [MM-Verify: Enhancing Multimodal Reasoning with Chain-of-Thought Verification](https://arxiv.org/html/2502.13383v1) | 2025-02-20 | 对图文推理额外训练 verifier，让候选生成质量和校验采样预算分别考察；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：未等配 rollout，限所测视觉题。 |
| [Generative Predictive Control: Flow Matching Policies for Dynamic and Difficult-to-Demonstrate Tasks](https://arxiv.org/html/2502.13406v1) | 2025-02-20 | 用模拟预测控制产生动作分布，再以 flow policy warm start 提高反馈节奏；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：仿真和控制时钟限制动态任务外推。 |
| [The Self-Improvement Paradox: Can Language Models Bootstrap Reasoning Capabilities without External Scaffolding?](https://arxiv.org/html/2502.13441v1) | 2025-02-20 | 自采问答加入多样性与投票门槛，再对照原模型和提示改动；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：投票与模型先验无法隔离。 |
| [Astra: Efficient and Money-saving Automatic Parallel Strategies Search on Heterogeneous GPUs](https://arxiv.org/html/2502.13480v1) | 2025-02-20 | 联合筛异构设备与训练并行可行配置，再比较训练时间与租用成本；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：价格、设备和模拟配置限定结论。 |
| [VLAS: Vision-Language-Action Model With Speech Instructions For Customized Robot Manipulation](https://arxiv.org/html/2502.13508v1) | 2025-02-20 | 语音中的说话人线索与文本命令分开作为动作策略条件；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：说话人线索不做身份授权。 |
| [Train Small, Infer Large: Memory-Efficient LoRA Training for Large Language Models](https://arxiv.org/html/2502.13533v1) | 2025-02-20 | 训练期用裁剪骨架，推理期按对应空间恢复 adapter 接完整模型；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：训练省驻留不改变线上骨架。 |
| [Activation-aware Probe-Query: Effective Key-Value Retrieval for Long-Context LLMs Inference](https://arxiv.org/html/2502.13542v1) | 2025-02-20 | 用窗口中的激活锚向量检索，再按相似度分布的熵动态定回取量；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：回取质量未测成完整 serving 成本。 |
| [BeamLoRA: Beam-Constraint Low-Rank Adaptation](https://arxiv.org/html/2502.13604v1) | 2025-02-20 | 保持 adapter 的总 rank 容量，训练中移动容量到高贡献 rank；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：坐标依赖与任务范围限定。 |
| [Reliability Across Parametric and External Knowledge: Understanding Knowledge Handling in LLMs](https://arxiv.org/html/2502.13648v1) | 2025-02-20 | 评价拆成内部知/未知和外部证据可用/不可用两轴，独立判冲突与拒答；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：内部知识代理仍须另验。 |
| [C2T: A Classifier-Based Tree Construction Method in Speculative Decoding](https://arxiv.org/html/2502.13652v1) | 2025-02-20 | 在 EAGLE-2 基线上把 draft 节点路径概率、熵和深度变成受校准的提案预算；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的 draft tree、预算、target 验证分权；此稿仅作分类器的局部对照。 |
| [From Tools to Teammates: Evaluating LLMs in Multi-Session Coding Interactions](https://arxiv.org/html/2502.13791v1) | 2025-02-20 | 把孤立指令对照扩到跨 session 依赖链，分开记忆检索与执行；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：合成会话不等真实长期协作。 |
| [LESA: Learnable LLM Layer Scaling-Up](https://arxiv.org/html/2502.13794v1) | 2025-02-20 | 用层间参数模式拟合插入层初值，而不只复制造成同一初值；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：插层训练的全流程成本未等配。 |
| [Scoring Verifiers: Evaluating Synthetic Verification in Code and Reasoning](https://arxiv.org/html/2502.13820v1) | 2025-02-20 | 用候选程序排名而非单个通过判定比较不同 synthetic verifier；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：测试人口共同限制候选排序。 |
| [Quantifying Memorization and Retriever Performance in Retrieval-Augmented Vision-Language Models](https://arxiv.org/html/2502.13836v1) | 2025-02-20 | 把答对、检索命中与标注来源集拆开，用不支持的正确率暴露对照失效；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：金标漏注限制 memorization 解释。 |
| [Inner Thinking Transformer: Leveraging Dynamic Depth Scaling to Foster Adaptive Internal Thinking](https://arxiv.org/html/2502.13842v1) | 2025-02-20 | token 级路由把有限模型宽度与更深的迭代计算分开；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：小模型路由不证明在线性能。 |
| [How Do LLMs Perform Two-Hop Reasoning in Context?](https://arxiv.org/html/2502.13913v1) | 2025-02-20 | 用显式干扰前提与训练动力学核两跳组合，不把答对等于组合机制；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：toy 内部机制不可归因到大模型。 |
| [TESS 2: A Large-Scale Generalist Diffusion Language Model](https://arxiv.org/html/2502.13917v1) | 2025-02-20 | 把预训练 AR 权重迁移到全双向 simplex 去噪，定点比较模型与任务适用性；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：迁移实证与采样局部，不证明 AR 替代。 |
| [LongPO: Long Context Self-Evolution of Large Language Models through Short-to-Long Preference Optimization](https://arxiv.org/html/2502.13922v1) | 2025-02-20 | 同一问题用压缩版与长版产生偏好，再约束短上下文能力不被对齐耗损；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：长短协议与采样不能移植为无回归。 |
| [Symmetrical Visual Contrastive Optimization: Aligning Vision-Language Models with Minimal Contrastive Images](https://arxiv.org/html/2502.13928v1) | 2025-02-20 | 最小视觉反事实同时约束换图与换文的偏好，压测语言先验；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：配对反事实不能保证真实图证支持。 |
| [RAG-Gym: Optimizing Reasoning and Search Agents with Process Supervision](https://arxiv.org/html/2502.13957v1) | 2025-02-20 | 对多步检索在状态—动作粒度评分，而不是只拿最终答案判路径；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：过程 judge 与检索均可错。 |
| [Is That Your Final Answer? Test-Time Scaling Improves Selective Question Answering](https://arxiv.org/html/2502.13962v1) | 2025-02-20 | 同时量测推理预算、拒答阈值、覆盖率和有代价的错误；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：风险曲面依赖阈值与回答抽取。 |
| [MuDAF: Long-Context Multi-Document Attention Focusing through Contrastive Learning on Attention Heads](https://arxiv.org/html/2502.13963v1) | 2025-02-20 | 先识别可定位检索的头，再训练对比聚焦相关文档而不只增窗口；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：attention 集中不等证据因果。 |
| [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](https://arxiv.org/html/2502.13965v1) | 2025-02-20 | 把调用优先级从每请求局部时间改为程序已获服务量，按串并结构区别累计；2 + 2 + 2 = 6。 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#llm-program-把-workflowkv-与-tool-state-变成联合调度对象)。 |
| [MATS: An Audio Language Model under Text-only Supervision](https://arxiv.org/html/2502.13433v1) | 2025-02-20 | 冻结跨模态编码器，训练接文本、推理接音频，测量两种嵌入的分布差；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：所测 CLAP 表示与短音频任务限定结果。 |
| [Qwen2.5-VL Technical Report](https://arxiv.org/html/2502.13923v1) | 2025-02-20 | 首次技术报告拆开多模态训练阶段人口与后训练筛选机制，不重算模型首发；1 + 2 + 2 = 5。 | 标准完成 | 仅报告：阶段配方披露不带足以归因的消融。 |
| [The Impact of Inference Acceleration on Bias of LLMs](https://arxiv.org/html/2410.22118v2) | 2025-02-20 | 重要修订补权重/KV 量化组合与两种生成策略下的群体差异对照；不重复评分。 | 深入完成 | 仅报告：保配置交互证据，不推出一般公平性结论。 |
| [CRVQ: Channel-Relaxed Vector Quantization for Extreme Compression of LLMs](https://arxiv.org/html/2412.09282v2) | 2025-02-20 | 重要修订增加基础码本位宽扫参与跨模型家族的低位失真对照；不重复评分。 | 深入完成 | 仅报告：补强有限对照，不给整套执行的时延保证。 |

## 4. 证据与知识整合

精确版本见各链接，只有两个修订报告使用 v2。未运行作者 artifact 或复现实验。质量、逻辑容量、训练预算和墙钟按各自口径读；未披露的 serving precision、batch/concurrency、SLO 等记为 Not Disclosed，不补性能倍率。

### [Bi-Fact: A Bidirectional Factorization-based Evaluation of Intent Extraction from UI Trajectories](https://arxiv.org/html/2502.13149v1)

§2.1–2.3 与 Table 1 比较轨迹条件 atomic facts 的双向标注和 NLI、AutoRater、文本重合。NLI 在所选人标切片高 precision、低 recall；事实双向的判法改变了部分人标错误属于遗漏还是错加，而不是同义字符串差。小规模 UI 提取判断依赖分解器、LLM 判和人工抽检，不等任务完成或真实用户授权，仍只报告。

### [Thinking Preference Optimization](https://arxiv.org/html/2502.13173v1)

§2、§3、§4 / Tables 1–2；Qwen2.5-7B 系和推理蒸馏学生上的部分数学任务改善伴生成 token 增长。chosen/rejected 来源与推导质量并不只差长度；结论限于所测数据、SFT checkpoint 和 DPO 超参，不能以偏好收益认证长推理因果或等成本改善。

### [BaKlaVa — Budgeted Allocation of KV cache for Long-context Inference](https://arxiv.org/html/2502.13176v1)

§3.1–3.3 的一次校准以 attention 头输入/输出余弦变化估重要性，GQA 把共享同一 KV 的 query heads 先聚成一组；配额和组内逐出是两个控制点。§4.1/Fig.3 在 Llama3-8B 和 Qwen2.5-7B 用相同 StreamingLLM 逐出骨架对比均匀/逐层/逐组，在 LongBench 不同截断上限下有不同质量曲线。一次 profile、选择与非均匀布局仍有成本，所测 token 保留率不等 HBM 实占或服务提速。

### [KL Penalty Control via Perturbation for Direct Preference Optimization](https://arxiv.org/html/2502.13177v1)

§3 的小范围 β 扰动复用当前/参考 policy 的比较 logits 判断每一对的惩罚方向；§4–5/Tables 1–2 以 UltraFeedback 和 AlpacaEval 2、Arena-Hard、MT-Bench 验证特定 chatbot 设定。它仍需参考策略和超参，不能把隐式 logistic margin 当成对每个样本、每个分布都满足的实测 KL 保证。

### [Benchmarking Post-Training Quantization in LLMs: Comprehensive Taxonomy, Unified Evaluation, and Comparative Analysis](https://arxiv.org/html/2502.13178v1)

§3 的受控比较及 §3.5 区分大小、精度、预训练充足程度与结构；perplexity、任务 accuracy 和名义权重预算对模型选择可给不同排序。多个家族一起观察不等跨家族算法普遍排序，质量表不构成混合精度 kernel、真实 HBM 或吞吐测量；生产取舍仍按 artifact/硬件测。

### [PTQ1.61: Push the Real Limit of Extremely Low-Bit Post-Training Quantization Methods for Large Language Models](https://arxiv.org/html/2502.13179v1)

§3.2–3.4、§4.1–4.5/Table 3 以通道掩码保留部分 4-bit 权重，其他通道二值化并优化 block scale，另做量化前权重变换；LLaMA-13B 消融显示只直接二值化不够。bit/weight 要同时计 mask、scale 与高精度份额；量化 preprocessing 另计时间，文本质量表不验证低位 kernel 的净时延或硬件普适。

### [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://arxiv.org/html/2502.13181v1)

§3.1–3.2、§4.2–4.3/Limitations；低秩 step-dependent 修正改变共享层每次调用的有效变换，翻译和视觉小模型结果对照普通 Transformer 与 recurrent sharing，翻译消融在更小配置。参数省并非少迭代或少计算，不能把低秩信号本身推广为大规模语言预训练结论。

### [Neural Attention Search](https://arxiv.org/html/2502.13251v1)

§3.1–3.3 对每个 token 学全局保留、至下个全局标记或固定滑窗的生存规则，训练时用可学习 mask；§4/Table 1 在从头训练及 Llama-3-8B 长上下文微调上对比同期缓存基线，附 Mistral。省逻辑 KV 数不等低开销部署，需付 mask 学习、运行时索引与随机读写，所测预算下各子任务不保证一起提升。

### [Multilingual Language Model Pretraining using Machine-translated Data](https://arxiv.org/html/2502.13252v1)

§3–4 以 1.3B TransWebLLM、FineWeb-Edu 的九语言机器译文和公开任务分别看英语/非英语与小份额混合；定点对照有数据重配，同时不同外部模型的 tokenizer、训练量和语料不同。翻译及校验成本、域/文化/原生语言表达仍是独立约束，不把现有结果解释成翻译普遍取代原生数据。

### [Stepwise Perplexity-Guided Refinement for Efficient Chain-of-Thought Reasoning in Large Language Models](https://arxiv.org/html/2502.13260v1)

§4 与 App.A/Figs.6–7 同任务对照裁剪、只合并及阈值去除：在短输出点只合并有质量下滑，去阈值需要更多预处理计算。困惑度是模型依赖代理（更强代理模型有时更好），few-shot 设定依赖对应步对齐；少生成 tokens 不计数据评分/训练成本，不能当墙钟或逻辑必要性的证明。

### [Revisiting Privacy, Utility, and Efficiency Trade-offs when Fine-Tuning Large Language Models](https://arxiv.org/html/2502.13313v1)

§3–5 在 Pythia、Gemma、Llama 的所测敏感实体设定比较 full FT、DP、LoRA，分母是敏感训练 token loss 与非敏感测试 loss，效率是估计 FLOPs。LoRA 在部分条件取得近似经验曲线，不是差分隐私的邻接定义或上界，不得替代正式合规、删除能力或访问控制。

### [Language Models Can Predict Their Own Behavior](https://arxiv.org/html/2502.13329v1)

§3.1、§4–6 从输入隐藏状态训练 probe+conformal gate，分类场景比较生成完整 CoT 和有条件跳过生成，另外探测拒答/格式行为。probe 复现的是模型最终行为而非直接知识真值；标签空间可枚举、校准/测试条件及错误分母不能省；分布漂移或开放生成仍保原模型，省输出 token 不等服务端净收益。

### [Craw4LLM: Efficient Web Crawling for LLM Pretraining](https://arxiv.org/html/2502.13347v1)

§2/Alg.1 与 §3–4/Table 1、Fig.3：先读取未访问 outlink 的页面内容算 scorer，再决定采纳并扩展哪些页面；visited/scored 不等 collected/trained。ClueWeb22 固定图上对照随机、indegree、先抓两倍后选及 oracle；各路在受控训练数据量比较，显示排序改变采集分布和训练质量。没有真实网络的礼貌策略、重访、并行和 fetch 全成本，不能把模拟采纳数当 IO 或线上节费。

### [MM-Verify: Enhancing Multimodal Reasoning with Chain-of-Thought Verification](https://arxiv.org/html/2502.13383v1)

§3–4 / MathCheck、MathVista、MathVerse；搜索产出正负轨迹，另训 verifier 与 reasoner，组合结果用 12 条 rollout。更大模型单输出与多条采样不等计算；题型及视觉接口局限、生成器和 verifier 可能共错，不能以较高准确率称过程 proof 或净加速。

### [Generative Predictive Control: Flow Matching Policies for Dynamic and Difficult-to-Demonstrate Tasks](https://arxiv.org/html/2502.13406v1)

§III–VIII 的方法/动态控制实验和 humanoid standup 反侧：teacher 不必须来自可现场演示轨迹，重规划沿上一步的动作序列启动以便少做部分去噪。上游仿真、teacher 采样和控制器时钟都要匹配，复杂人形任务仍是明显边界；不是通用 VLA 实机安全或跨 dynamics 保证。

### [The Self-Improvement Paradox: Can Language Models Bootstrap Reasoning Capabilities without External Scaffolding?](https://arxiv.org/html/2502.13441v1)

§2–4/Table 1、Fig.4；Llama2-7B-Chat、Llama3-8B-Instruct 的数学设定对比未训练、去投票/多样化和提示方法，作者还检查答案格式/解析变化。少用外部标签不等从零学会推理；base prior、采样量、投票共同错误和题目覆盖仍约束结论。

### [Astra: Efficient and Money-saving Automatic Parallel Strategies Search on Heterogeneous GPUs](https://arxiv.org/html/2502.13480v1)

§3.2–3.6/§5 的 MegatronLM 分支先过滤不合法或显存不足的 DP/TP/PP 与分层方案，再把异构 stage compute/communication/bubble 建模为不同长度，最后按吞吐和租金找非支配点。A800/H100/H800 切片的 profile/模拟、搜索开销、云价和 solver 约束各自独立；不从估计最优推出实机任何卡型最优。

### [VLAS: Vision-Language-Action Model With Speech Instructions For Customized Robot Manipulation](https://arxiv.org/html/2502.13508v1)

§3 的 speech-text 对齐、语音个体检索和分阶段训练；§4 用 CALVIN 与定制任务比较转录链路和语音接入。仅支持所测说话人、任务和模型；个体嵌入的检索效果不是身份认证、同意或真实操作安全，语音噪声和检索错配仍需回退。

### [Train Small, Infer Large: Memory-Efficient LoRA Training for Large Language Models](https://arxiv.org/html/2502.13533v1)

§2.2 / Fig.2、§3.1–3.5/Tables 1–3，区分裁剪小模型训练、publisher 对齐与恢复到原骨架使用；Llama-2/3.1 不同结构裁剪、量化和 sparse-zero 对存储口径不同。可减少训练驻留不等降低完整推理显存，publisher 继续预训练、映射和独立下游回归另付，不通用到任意模型权重或 adapter。

### [Activation-aware Probe-Query: Effective Key-Value Retrieval for Long-Context LLMs Inference](https://arxiv.org/html/2502.13542v1)

§4.1–4.2、§5/Tables 1–3；对比均值池化与等方法不同 cut-off，Llama3-8B-instruct LongBench/∞Bench 的回取质量有条件改善。长历史仍需要连续保存或可读索引，扫描 key、相似度与预填再回取额外占用；相关度不等因果证据，所测质量和复杂度不认证磁盘/PCIe 或整服务时延。

### [BeamLoRA: Beam-Constraint Low-Rank Adaptation](https://arxiv.org/html/2502.13604v1)

§2.2–3、§4.4/Table 3 以评估向量定期评分，在同总 rank 下剪及扩；Llama2-7B/Mistral-7B 的少量任务比较只剪、随机剪扩与完整方法。打分、改写和继续训练有开销，低秩坐标选择不是对参数贡献的唯一可识别分解，不能外推到全量模型训练。

### [Reliability Across Parametric and External Knowledge: Understanding Knowledge Handling in LLMs](https://arxiv.org/html/2502.13648v1)

§5.5、§6.2/Fig.3、§7.2；在知识问答切片比较直接回答、拒答指令和训练后的策略，拒答总分不能解释模型在外证与内部知识冲突时的选择。无上下文能否作答只是 parametric knowledge 的代理，按标注、检索相关及可答性分母阅读；未采用生物医学切片。

### [C2T: A Classifier-Based Tree Construction Method in Speculative Decoding](https://arxiv.org/html/2502.13652v1)

§4.1–4.2、§5.1–5.5/Table 2、Limitations：轻量 classifier 阈值剪枝和每层 TopK 不改变 target verify；所测 Llama2/Vicuna 的同族可迁移性强于换族情况。树模式原实现限制 batch=1，链模式不同；较少候选节点、接近的接受长度和单设备墙钟是不同证据，不能推出并发吞吐。

### [From Tools to Teammates: Evaluating LLMs in Multi-Session Coding Interactions](https://arxiv.org/html/2502.13791v1)

§3–6/Fig.3，MemoryCode 合成短/长历史，按 Instruction、Session、History 区分测试支持可见性，当前步骤能做不保证跨会话整合。内容与 distractor 均合成，不等长期真实协作、部署成本或 agent memory 必须用某特定方案。

### [LESA: Learnable LLM Layer Scaling-Up](https://arxiv.org/html/2502.13794v1)

§3–5/Fig.4、Tables 1–3，拼层参数的 SVD 坐标中预测插层，再做持续预训练；Llama3 32→48 层与 Pro/SOLAR 的起始 loss、持续训练和下游指标分别读。插值模块拟合和模型展开本身有成本，所测持续预训练墙钟不能当成等质量全管线训练节费，也不证明所有 drop-in 插层都可取。

### [Scoring Verifiers: Evaluating Synthetic Verification in Code and Reasoning](https://arxiv.org/html/2502.13820v1)

§2–5/Tables 2–3；由 HumanEval/MBPP 与扩展 test case 的通过份额建立相对顺序，对照生成测试、reward 模型与排名指标；有较高 Top-1 却较低 Spearman/Kendall 的实测反侧。题库短、真实测试与生成候选共同限定覆盖，不使用单数值宣称测试 oracle 或生产代码正确性。

### [Quantifying Memorization and Retriever Performance in Retrieval-Augmented Vision-Language Models](https://arxiv.org/html/2502.13836v1)

§5–7/Table 2 在 WebQA 的 retriever–VLM 组合中，较高标注召回不单调保证较低 UCR，提示没有命中金标也可能检到语义上支持答案的来源。PPR/UCR 是条件代理，需验 annotation completeness 和可替代证据；不能由这一反例把任一 VLM 定性为训练记忆、复用率低或不需微调。

### [Inner Thinking Transformer: Leveraging Dynamic Depth Scaling to Foster Adaptive Internal Thinking](https://arxiv.org/html/2502.13842v1)

§3–4/Figs.3–4、Tables 1、3，路由 token 给迭代层，添加 step encoding 与 residual；162–466M 小模型在与普通/循环层对照及 50B-token 实验中分别看 PPL 和训练 FLOPs。固定训练路由、重复执行与激活时长限制更大模型和在线 savings 的结论；‘thinking’不是语义能力的独立量尺。

### [How Do LLMs Perform Two-Hop Reasoning in Context?](https://arxiv.org/html/2502.13913v1)

§3/Figs.4–8 的三层 toy Transformer、跳过 MLP 消融及低维代理区分早期猜选与后期过滤干扰；§4 大模型实验只是同类干扰行为/长度边界，不等在大模型内复现实验线路或相变。此局部反例可检验解释，不泛化到任意推理。

### [TESS 2: A Large-Scale Generalist Diffusion Language Model](https://arxiv.org/html/2502.13917v1)

§3.1–3.4、§4/Tables 1–3、§5/Fig.3。UL2 mask、label shift 和双向 attention 用于适配；所测 Mistral 比所测 Llama 迁移更顺，部分短 QA 接近 AR，但通用推理和采样速度未统一占优；域内额外微调不能与零样本合并。步数、全序列去噪、重训练及 reward guidance 计成本，不授通用 AR 替代或 KV 复用承诺。

### [LongPO: Long Context Self-Evolution of Large Language Models through Short-to-Long Preference Optimization](https://arxiv.org/html/2502.13922v1)

§3–5/Table 1、Fig.3 在 Mistral-7B/Qwen2.5-7B 范围，重点比较同初始模型、同合成样本的 naive SFT/DPO；另列不可完全匹配的大模型。压缩输入和 PRM/数据选择改变信息与预算，短到长 KL 只约束目标而非完全无退；须报长短任务、采样和 context 长度，不由最长窗外推。

### [Symmetrical Visual Contrastive Optimization: Aligning Vision-Language Models with Minimal Contrastive Images](https://arxiv.org/html/2502.13928v1)

§3–5/Tables 1–2、Fig.6。双向优化需要配对的最小视觉反事实图文；在两个 VLM 环境分原始/过滤增强数据与 DPO/mDPO，比只按文本偏好更能体现图像依赖任务。CLIP 筛选、合成对和评价条件并非通用真实 grounding，也不能承诺任意来源、多图或视频。

### [RAG-Gym: Optimizing Reasoning and Search Agents with Process Supervision](https://arxiv.org/html/2502.13957v1)

§2–5/Table 1、Figs.3–4，把历史总结、回答推理和查询生成联合在 ReSearch Agent，以过程偏好/PRM 比零样本及其他 agent；通用知识问答切片支持局部改进，评估区分训练采样与测试搜索候选数。judge、语料、计算和检索环境的耦合未消失，过程分数不授事实真值；未采用医学切片。

### [Is That Your Final Answer? Test-Time Scaling Improves Selective Question Answering](https://arxiv.org/html/2502.13962v1)

§2–4/Figs.1–5，比较 R1-32B 与 s1-32B 不同推理预算和置信门；较多 compute 在全答点有的设置不升准确，给阈值后覆盖率、已答正确率与 Jeopardy 风险效用又是另一曲面。logit threshold 校准依赖所测模型、任务和回答抽取，不能把更高选择性准确率说成总体能力或无条件降错。

### [MuDAF: Long-Context Multi-Document Attention Focusing through Contrastive Learning on Attention Heads](https://arxiv.org/html/2502.13963v1)

§3–4/Figs.3–4/Table 2；随机 mask 对照和检索头定位、训练后的 LongBench 多文档问答，显示头级监督对特定干扰人口有影响。受文档支持标注、合成正负例及任务构成约束；注意力集中不证明模型使用那条证据完成推理，也未验证 serving budget。

### [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](https://arxiv.org/html/2502.13965v1)

§4.2.1–2、Figs.9–10、§6.2–3/Fig.12、§6.5.4/Fig.19、§7。PLAS 累计串行已完成调用的 executor 时间；ATLAS 的最长依赖路径是目标，实际对新调用继承同一 program scalar，随完成更新，不跟踪完整依赖。低 attained service 优先配离散队列、aging 和抢占，代价是 KV 换入换出。A100/NVLink 上 Llama3.1 8B/70B、Falcon 180B 比 vLLM 0.6.1、vLLM-opt、MLFQ，max batch 相同；原基线无 prefix caching，报告的 latency 是程序级秒数/token（并行用关键路径时间除所有线程 token），不是尾延迟/硬公平证明。历史计量差额已写入 Ch56，Ch81 仍拥有 DAG ready/commit，独立非写入 POST 已通过。

### [MATS: An Audio Language Model under Text-only Supervision](https://arxiv.org/html/2502.13433v1)

§3.2–3.5、§4.1–4.3/Tables 1–4。CLAP 文本和音频两路提供预先配对的空间，训练 mapper 与 LoRA 使用合成文本—指令—答案，推理换到音频端口；Santa 缩小两种嵌入的实测差异。GPT-2 小模型在闭式任务可近于 LLaMA-7B，但开放问答明显较弱。没有新增配对训练数据不等全系统从未使用音频，CLAP 上游配对、7 秒裁剪和数据合成仍是约束。ICML 2025 当届 [规则](https://icml.cc/Conferences/2025/AuthorInstructions) 规定评审期间投稿不向公众开放，不把同稿投稿当作更早公开。

### [Qwen2.5-VL Technical Report](https://arxiv.org/html/2502.13923v1)

与 01-26 [发布原件](https://qwenlm.github.io/blog/qwen2.5-vl/#model-architecture)对读：窗口注意力、四层全局、动态 FPS/绝对时间编码和 RMSNorm/SwiGLU 非本窗新增。v1 §2.2/Table 2 披露 ViT-only 对齐、全参数混训、较长序列阶段及各自人口，§2.3.2–4 区分按域筛选和终答一致的拒采。它解释更新对象与输入组成，不因终答正确认证 CoT，亦无支撑各阶段独立贡献的消融；不回填旧 VideoMME 版本。

### [The Impact of Inference Acceleration on Bias of LLMs](https://arxiv.org/html/2410.22118v2)

对读 [v1](https://arxiv.org/html/2410.22118v1) 与 v2，仅采新 Table 3 及邻段。Llama-3.1 分 INT4 权重、KV4 和组合，并把 greedy 与 sampling 分开；组合在不同 DiscrimEval 切片更接近不同单项的 bias 结果，不能用单项表现叠加估计。任务、群体标签和生成协议必须绑定，不认证生产公平或安全，也未运行 artifact。

### [CRVQ: Channel-Relaxed Vector Quantization for Extreme Compression of LLMs](https://arxiv.org/html/2412.09282v2)

与 [v1](https://arxiv.org/html/2412.09282v1) 对读，重要通道的 residual codebooks 是原方法。v2 §6 位宽扫参与附录 Tables 4–5 扩至 Llama3/Qwen2 和 Mistral/Mixtral，说明扩基础码本容量会同时增加普通通道的索引负担。AQLM/CRVQ 的质量项包含端到端微调，不给等训练预算因果；附录 Table 7 的 A100 单 gate_proj FP16 matvec 是 v1 已有的算子级切片，不能当本窗新增整模型时延或 SLO。

## 5. 缺口与下一步

本窗终态保留项（仅定点重开）：下列来源或材料未能取得可裁定的日期/范围，**不用于正面证据、Books 或无遗漏断言**。

- 历史目录：Anthropic Research、DeepMind Publications/Google Research、Meta Research、DeepSeek、Z.ai Research、ERNIE 技术博客、MiniMax 技术博客；具体入口、所见边界与现存版本见[原始记录](../_sources/daily-20250221/DISCOVERY.md#官方来源入口边界与停止)。缺能覆盖北京时间 02-20 的官方分页/快照或日期名单，当前相邻发布、404、现有动态目录不能证明同日完整覆盖；接受官方可校验档案或带原始公开日期的当期主线论文/公告，获证只恢复对应源与事件。
- [MMTEB](https://arxiv.org/abs/2502.13595v1)：arXiv 当批 New #223，已找到 [2024-03 原作者仓同项目工件](https://github.com/embeddings-benchmark/mteb/pull/275)、OpenReview 审稿版线索和 [ICLR 正式记录](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fc0e3f908a2116ba529ad0a1530a3675-Abstract-Conference.html)，但未取得同核心早稿的公众可见日期。工件开发、评审和会议出版不是同一事件；暂不把 02-20 arXiv 公告登记为首公开。待精确早稿公众日期、同稿作者公开链接或可确定日期的官方快照，仅重开本家族归属。
- [MLGym](https://github.com/facebookresearch/MLGym/pull/1)：北京时间 02-20 有 PR 创建字段和当前可见的任务配置入口，未证当时对公众可见的同核心评估工件或论文发布日。PR 的维护变动不单立候选。接受可界定当日仓可见性与实质工件的官方事件/快照、或同稿作者公告，定点重开该事件；不回填后日论文证据。
- 用户暂停的腾讯混元整源、实际关联或不能隔离的材料、及单一 OpenReview 条目：未访问，不因不可得自行恢复。只有用户解除明确暂停才重开其授权范围。

窗外事实：据 [vLLM tag API](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.7.3)，v0.7.3 的 `published_at=2025-02-20T17:08:41Z` 属北京时间 02-21，留对应日期处理，不扩张本日。MoBA 本窗 arXiv 与更早官方公开同核心，不搬移。Palisade [作者发布](https://palisaderesearch.org/research/specification-gaming) 标为 02-19，规格投机作为较早事件排除；不使用其复现、实例或操作素材。

## 6. 复核

复核者：主会话（非本日报作者）；书稿写后由日报作者（非写入者）独立核对。

结论：通过

对照公告原件、各来源实际停止点、40 个候选的日期与证据依据；分层核对未准入的使用场景、同核心二次发布、重要修订、安全信号及边界身份，不把整批公告当作全文审阅。定点复核 Qwen 新训练披露、MATS 训练阶段与上游配对条件、两处重要修订及 MMTEB/MLGym 的归属限制；实际回读 Ch56 新的已获服务量计量，确认不接管 Ch81 就绪、提交或未来依赖判断。V3 校验通过。§5 终态保留不构成正面证据或完整性保证。
