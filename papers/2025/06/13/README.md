# Daily Research — 2025-06-13

**规范：** V3
**窗口：** 2025-06-12 ～ 2025-06-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T11:43:09+08:00

## 1. 结论

本窗保留 13 个 arXiv 材料家族，完成一项深入、十二项标准审阅与独立复核。最值得保留的反例是：greedy 解码关闭的是采样随机性，不是执行路径差异；实际评测即使冻结 prompt、权重和种子，也不能忽略 batch、GPU 和精度。该结论已写入 Ch66，并通过独立写后复核。其他研究分别限定了静默训练错误的诊断、视频/语言生成的并行边界，以及 VLA 意图和闭环执行不能互相代签的条件。未复现实验或核验产品能力。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究入口](https://openai.com/research/)、[o3/o4-mini 公告](https://openai.com/index/introducing-o3-and-o4-mini/)及 [ChatGPT 发布记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 6 月 10–13 日 | 已检查 | o3-pro 署名 06-10；6 月 12 日产品记录不等于新机制论文 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) 临窗核对 | 已检查 | 多 Agent 技术报告标为 06-13，不挪入当窗；按署名日期 |
| SRC-GOOGLE-AI | [DeepMind 六月新闻历史页](https://deepmind.google/blog/page/7/)、[Google Research publications](https://research.google/pubs/) 及[CVPR 项目页](https://research.google/conferences-and-events/google-at-cvpr-2025/)，限邻近日的模型、多模态与系统主题 | 已检查 | 场次日期不等于首次正文；已指定停止的 OpenReview 原件隔离，不据其判断有无命中 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)及 [V-JEPA 2 作者公告](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)临窗核对 | 已检查 | 作者公告已提供模型、代码和论文入口，原标 06-11，不以随后索引计新 |
| SRC-QWEN | [Qwen 官方博客历史页第 2 页](https://qwenlm.github.io/page/2/)的 6 月档期 | 已检查 | 6 月上旬 embedding、月底 VLo 与技术报告为不同事件；不外推至全站 |
| SRC-DEEPSEEK | [官方发布列表](https://api-docs.deepseek.com/news/)核 0528 至六月模型/系统更新 | 已检查 | R1-0528 临窗前、不重复计入 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[Kimi-Dev 官方仓库](https://github.com/MoonshotAI/Kimi-Dev)和[作者模型卡提交记录](https://huggingface.co/moonshotai/Kimi-Dev-72B/commits/main)临窗限定补检 | 已检查 | 模型库 06-16 建立、卡片 06-17 首次提交，此证据限 artifact 本身，不反推全球首公开 |
| SRC-TENCENT-HUNYUAN | 依已有明确停止范围，不访问原件或替代入口 | 受阻 | 本窗不据此声明零命中，不计划擅自重开 |
| SRC-ZAI | [官方研究入口](https://www.zhipuai.cn/zh/research)、[变更说明](https://docs.z.ai/release-notes/new-released)和 [GLM-4 作者历史](https://github.com/THUDM/GLM-4) | 受阻 | 现有入口未还原六月中旬可分页的原始研究目录；能核到作者 07-02 的版本记录，不推断 06-12 零命中 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Seedance 1.0 中文公告](https://seed.bytedance.com/zh/blog/tech-report-of-seedance-1-0-is-now-publicly-available)、[Seed1.6 技术页](https://seed.bytedance.com/zh/seed1_6)和[AAPT 作者项目](https://seaweed-apt.com/) | 已检查 | Seedance 原发 06-11；Seed1.6 技术正文署 06-25；AAPT 未发现更早署日期作者正文，以 exact-v1 公告约束入窗 |
| SRC-BAIDU-ERNIE | [官方 Blog](https://ernie.baidu.com/blog/zh/)及[官方 ERNIE 4.5 原文](https://ernie.baidu.com/blog/posts/ernie4.5/)，限临窗模型和系统主题 | 已检查 | 开源正文标 06-30，不倒推至本窗；当前博客索引不当历史全表 |
| SRC-XIAOMI-MIMO | [官方主页 Paper](https://mimo.xiaomi.com/)及 [MiMo-VL 官方仓库](https://github.com/XiaomiMiMo/MiMo-VL)临窗限定补检 | 已检查 | MiMo-VL 技术报告署 06-04；不作重新发现 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)及 06-11 至 06-18 的[创作者活动](https://www.minimax.io/news/minimax-empowering-koreas-digital-creators)、[M1](https://www.minimax.io/news/minimaxm1)、[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) | 已检查 | 06-11 为活动，M1 和 Hailuo 02 分别为 06-16、06-18，不算本窗新研究 |
| SRC-ARXIV | [查询、停止点及日期原始记录](../_sources/daily-20250613/RESEARCH_20261123.md)，限定系统推理、训练、生成和 Agent；精确 v1 原文、月页定点与 DataCite | 受阻 | 到期入口的有界结果已处理；历史日页未恢复，窄训练/多模态/Agent API 超时或 429，TaskCraft 暂不能限定到一天；不宣称源无遗漏 |
| SRC-OPENREVIEW | 定点核 D2O ICML [作者 PDF](https://openreview.net/pdf?id=dUq579lefp) 线索；另按停查约束不请求指定 Google 原件 | 受阻 | D2O 未取回具体公开日，但作者两版原件已足以关闭机制归属；停查原件不视为零命中 |
| 表外：[CVF](https://openaccess.thecvf.com/CVPR2025) | CVPR 2025 官方目录与 Google 当届主题场次，定点辨别目标日首次公开，不全扫会议 | 已检查 | 未以会期或展示日替代已有作者正文日期 |
| 表外：[AMD](https://ir.amd.com/news-events/press-releases/detail/1243/amd-announces-advancing-ai-2025) | Advancing AI 2025 的活动起点与[ROCm 7 公告](https://www.amd.com/en/blogs/2025/enabling-the-future-of-ai-introducing-amd-rocm-7-and-the-amd-developer-cloud.html) | 已检查 | 06-12 09:30 PT 直播为北京时间 06-13 00:30，不将本地会期误算入窗或把预览当精确版本 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SLED: A Speculative LLM Decoding Framework for Efficient Edge Serving](https://arxiv.org/html/2506.09397v1) | 2025-06-12 | 端侧异构草拟与共享验证，新增网络和提交边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：位置论文的超时与部署可行性，不能授权无损边缘路径 |
| [Give Me FP32 or Give Me Death? Challenges and Solutions for Reproducible Reasoning](https://arxiv.org/html/2506.09501v1) | 2025-06-12 | greedy 推理在不同数值路径下改变输出与评测判断；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66：执行身份与重放](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#bit-exact-replay-可以脱离同型硬件但不能脱离数值路径身份) 前一段，已独立写后复核 |
| [DIVE into MoE: Diversity-Enhanced Reconstruction of Large Language Models from Dense into Mixture-of-Experts](https://arxiv.org/html/2506.09351v1) | 2025-06-12 | 用校准语料亲和性约束 dense-to-MoE 专家初始化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体剪枝/重训条件的对照，未支持通用专家路由或服务收益 |
| [Query-Focused Retrieval Heads Improve Long-Context Reasoning and Re-ranking](https://arxiv.org/html/2506.09944v1) | 2025-06-12 | 实际任务的 query 到文档注意力标定与重排；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限任务与模型的 head 标定，不改通用检索接口 |
| [On-the-Fly Adaptive Distillation of Transformer to Dual-State Linear Attention for Long-Context LLM Serving](https://arxiv.org/html/2506.09316v1) | 2025-06-12 | 由长期/近期两个状态和兼容训练的替换序列形成质量–资源档位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测场景的变体切换策略，不承诺任意请求中透明切换 |
| [VerIF: Verification Engineering for Reinforcement Learning in Instruction Following](https://arxiv.org/html/2506.09942v1) | 2025-06-12 | 规则硬谓词与语义 judge 的奖励分派；2 + 1 + 2 = 5 | 标准完成 | 仅报告：五类条件的混合 verifier 对照，不改变 verifier 真值边界 |
| [TTrace: Lightweight Error Checking and Diagnosis for Distributed Training](https://arxiv.org/html/2506.09280v1) | 2025-06-12 | 按逻辑张量对齐与扰动标定容差诊断分布式训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：原型阈值和参考能力局部；Ch36 已保留独立参考与阈值须校准的通则 |
| [Autoregressive Adversarial Post-Training for Real-Time Interactive Video Generation](https://arxiv.org/html/2506.09350v1) | 2025-06-12 | 因果 KV 与自用预测历史共同支持逐帧交互生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限视频模型比较，非单次调用的端到端承诺 |
| [From Intention to Execution: Probing the Generalization Boundaries of Vision-Language-Action Models](https://arxiv.org/html/2506.09930v1) | 2025-06-12 | 成对控制观察与语言，拆开任务意图和执行失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真意图代理与动作终态的有限对照 |
| [SAFE: Multitask Failure Detection for Vision-Language-Action Models](https://arxiv.org/html/2506.09937v1) | 2025-06-12 | 从策略特征读失败分数、由成功轨迹标定告警时间边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限校准/新任务结果，不批准自动停止或物理安全 |
| [Multiverse: Your Language Models Secretly Decide How to Parallelize and Merge Generation](https://arxiv.org/html/2506.09991v1) | 2025-06-12 | 模型控制标签定义可并发分支和合并依赖，执行由调度器承接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定训练及 SGLang 调度原型，不承诺语义等价 |
| [HadaNorm: Diffusion Transformer Quantization through Mean-Centered Transformations](https://arxiv.org/html/2506.09932v1) | 2025-06-12 | 旋转前动态去均值，量化线性层补回均值项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 DiT 量化质量证据，不等于部署收益 |
| [Adding simple structure at inference improves Vision-Language Compositionality](https://arxiv.org/html/2506.09691v1) | 2025-06-12 | 用对比和消融区分属性绑定、关系表达与多 crop 成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定双编码器的局部对齐，不批准通用组合推理 |

## 4. 证据与知识整合

### [SLED: A Speculative LLM Decoding Framework for Efficient Edge Serving](https://arxiv.org/html/2506.09397v1)

v1 §III-A/B、图 3、§IV 图 4–9。端设备以小模型草拟，依据置信度决定发送；服务器把异构请求排队到固定 batch 大小后补齐验证，对照是集中式推理，以及图 7 的全本地小模型场景。原文混用仿真与实测，列 Jetson Orin Nano、Raspberry Pi 5 与 RTX 6000 端侧/服务端语境；主要实验未完整绑定统一模型/精度、请求输入输出长度、并发、网络条件和等质量 SLO，不采用通用速度、能耗或准确率数字。关键反侧是 §III-A 允许连续超时后直接发布本地草拟 token，原文标签虽作 verified，却没有经过 target 验证；fail-open 下不可声称目标分布或同质量。若以云边分置为候选，须同时计算网络往返、排队、padding、端上能耗与失败降级。

### [Give Me FP32 or Give Me Death? Challenges and Solutions for Reproducible Reasoning](https://arxiv.org/html/2506.09501v1)

v1 §2.2、§3.1–3.4、表 3–5、图 4–6、§4 图 7。有限精度下，操作顺序不同可改变高分 token 的排序；首个分歧进入后续自回归输入，固定 seed 对此无能为力。作者用 vLLM 对比同一任务的精度与 12 个配置（A100/L40S、2/4 GPU、batch 8/16/32），包括两个 7B/8B reasoning 模型和两个同量级 instruct 模型，reasoning 输出上限 32,768、其他 2,048。对 DeepSeek-R1-Distill-Qwen-7B 在 MATH500 的 greedy 轨迹，FP32 明显减少分歧但仍有 2.2% 样本跨配置分歧（图 5）。采样实验表 5 是跨 6 个配置的 Pass@1 波动，不是同配置重跑方差；小规模 AIME 有不遵循总体趋势的条件。LayerCast 用 BF16 存放权重、转 FP32 执行，不消除 BF16 存储误差或保证跨栈确定性；额外转换和 FP32 计算不是无开销的。未核生产 SLO、统一并发与更广 GPU/内核矩阵，不将此当作部署升级建议。

整合归属 `PLATFORM-EVALUATION-SYSTEM`，[Ch66：执行身份与重放](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#bit-exact-replay-可以脱离同型硬件但不能脱离数值路径身份) 前一段，`SF-2025-ARXIV-2506-09501`。既有 kernel 级批次不变性门禁不能替整个模型承诺 token 一致；新段说明「同模型、同 seed 也须绑定推理执行身份」，同时区分首 token 分歧、最终指标及 FP32 计算的有限作用，已经独立写后复核。

### [DIVE into MoE: Diversity-Enhanced Reconstruction of Large Language Models from Dense into Mixture-of-Experts](https://arxiv.org/html/2506.09351v1)

v1 图 3、算法 1、表 2/3、附录 B。把分别在 24 个校准集剪枝的性能关系用于聚类，按组对 dense FFN 中间维度做结构剪枝，再组合成专家并重训 router、专家与 norm。TinyLlama-1.1B 的同活跃 FFN 预算对照中，DIVE 1/8 多任务均值表现较好，DIVE 2/8 的均值却不及 DIVE 1/8 和 FLAP，不能解释成开更多专家必然更好。表 3 在 1B token 下对照随机校准，支持领域亲和性的局部收益；主重训披露 4×A800-80GB、BF16、global batch 512、5B token。校准扫描、剪枝和重训均收费，未给跨系统 serving、SLO 或更大 MoE 全网通信结论。

### [Query-Focused Retrieval Heads Improve Long-Context Reasoning and Re-ranking](https://arxiv.org/html/2506.09944v1)

v1 §3、表 1–5。先用真实 QA 的 query-to-context attention 选 heads，再累积被选 head 的注意力给候选段落打分；表 3–5 与随机／原 Needle-style heads、全 heads、短到长迁移和不同标定任务比较。表 1 的 LongMemEval/CLIPPER 不等于任务通用：CLIPPER 上 3B 与 70B 的 Recall@10 接近（86.1/88.3），最终分数仍相差明显（24.0/76.7），说明排对 evidence 不代表模型能据之回答。表 2 的 BEIR 上 70B 相比 RankGPT Bubble 仍有质量–调用成本取舍。该方法仍需要读候选上下文取 attention，不能直接替代全库第一阶段；不以分数认证证据 provenance。未采用跨平台吞吐或低成本声明。

### [On-the-Fly Adaptive Distillation of Transformer to Dual-State Linear Attention for Long-Context LLM Serving](https://arxiv.org/html/2506.09316v1)

v1 §4.2–4.4、图 3、§5.2–5.5、图 4、表 4–6及附录 A/D。DSLA 按不同衰减维护历史与近期状态；离线按低敏感层优先链式微调，使后继替换在已转换前缀下训练，在线按长度/压力选择转换程度，不是服务时重新拟合权重。在作者所测服务 trace，四档 prompt 长度对应最高转换比例 12.5%、25%、37.5%、50%，这些是上限而非实际转换率；v1 图 4 在短于 2K 的 prefill 仍是 full Transformer 好，长输入与逐步解码更有利于 DSLA。表 5 的状态数消融只覆盖 Llama-3.2-1B 的 CoLA 任务，不证明两个状态普适最优；长窗表 6 也不能外推任意缓存切换、回退或 SLO。正文不采用单一速度数字为部署承诺。

### [VerIF: Verification Engineering for Reinforcement Learning in Instruction Following](https://arxiv.org/html/2506.09942v1)

v1 §2.2 表 1、§3.1–3.3、§4.2–4.6 表 2/4/5及 Limitations。代码校验组内全部硬约束，QwQ-32B 组内判断全部软约束，两个二值结果取平均作为 GRPO 奖励；不是逐条等权计数。以 TULU 3 SFT 和 DeepSeek-R1-Distill-Qwen-7B 为基座，16 rollouts/prompt；与仅代码、仅语义及全约束给单一 LLM 对照，支持在所测任务组合使用互补信号。在线 judge 明显付费：TULU 3 SFT 设置 8×H800、batch 32、16 rollouts，原文的奖励调用平均约 180 秒，约占训练 step 的 80%。英语训练集、judge 偏差与跨任务分布变化限制外推；软约束只是估计，不是可执行真值，小 verifier 也需重新测能力与成本。

### [TTrace: Lightweight Error Checking and Diagnosis for Distributed Training](https://arxiv.org/html/2506.09280v1)

v1 §§3–5、§6 表 1、图 7–9、§7。用相同逻辑张量的初始化和输入比较单设备参考／分布式候选，先用模块注解及 shard map 拼合对应张量；依据在参考输入施加机器 epsilon 量级扰动的传播曲线设局部容差，不用整个训练一个阈值。作者在 Megatron-LM / TransformerEngine 命中 11 个选定历史故障和 3 个新发现，校验包含 BF16 及一种披露的 FP8 recipe；这不是自然故障率或 bug 覆盖率。需要可信可执行参考、正确注解和额外追踪，不能以有限阈值门禁证明长期训练完全等价。对应 [Ch36 静默错误](../../../../books/part-04-training-system/36-distributed-training.md#silent-corruption-需要按-forwardbackward-与-update-分开防护) 已区分 loss proxy 与参考对照，具体校准只沿所测原型保留，不作生产断言。

### [Autoregressive Adversarial Post-Training for Real-Time Interactive Video Generation](https://arxiv.org/html/2506.09350v1)

v1 §§2.1–2.2、图 1–2、§§3–4 表 1/4/5。把双向 8B DiT 改为 block-causal，缓存文本、首帧和有界最近帧；回灌自己的上一 latent frame 替代 teacher-forcing，判别器再同时评估整段。1NFE 是一次 latent-frame generator evaluation，不包含 tokenizer/VAE、跨卡或外部交互延迟。消融直接比较 teacher-/student-forcing 及训练时长，对长时生成有局部价值；短片时间质量相较原 diffusion baseline 仍略退。H100 上的低／高分辨率是不同 GPU 数，跨系统比较未统一模型、分辨率、并发及 SLO，不能报通用实时倍数。

### [From Intention to Execution: Probing the Generalization Boundaries of Vision-Language-Action Models](https://arxiv.org/html/2506.09930v1)

v1 §§3–4.2、表 1–2、图 3–5与附录 C/D。给相同技能构造对象替换、指令变化、视觉干扰，分别读代理意图和最终任务成功。例：改变目标物，仍可能尝试抓对源物但未能放到新目标；两种变化同时出现时，错误物体尝试也可能增加，不能把所有失败都归给下游控制。Intention Correctness 用经验 5 cm 接近阈值，衡量可观察行为而非内部计划。对照含 `π0-finetune`/`π0-scratch` 和其他平台架构，限定在 SimplerEnv/BridgeV2，不能推断真实环境或所有微调的方法因果。

### [SAFE: Multitask Failure Detection for Vision-Language-Action Models](https://arxiv.org/html/2506.09937v1)

v1 §§3–6、表 1、图 3/5/8。训练 MLP/LSTM 从 VLA 隐状态预测失败分数，以成功 rollout 的曲线做单侧随时间变化的 conformal band。既对比 AUC，也量阈值决策后的误报、错过与报警时间，避免只在轨迹结束称“会检出”。OpenVLA/`π0`/`π0-FAST`、仿真及有限实机用未见任务分割；作者发现图 8 五个场景中三组在若干阈值的 TNR 低于标称曲线。可交换性不能由任务切分保证，ROC 分离也不等于停止／恢复逻辑可靠，更不构成物理安全保证。

### [Multiverse: Your Language Models Secretly Decide How to Parallelize and Merge Generation](https://arxiv.org/html/2506.09991v1)

v1 §§4.2–5.3、§§6–7 表 2、图 10/14/17、§9。Map 阶段生成控制标记，Process 允许共享前缀而限制并行支间注意，Reduce 在所有分支结束后重组 radix KV 索引写结论。对照含 Qwen2.5-32B 原模型和同任务数据、移除控制标记与额外 Map/Reduce 的自回归 SFT；效果随是否显式提示并行及任务生成长度改变。效率图固定输出长度/批量或对比分支度，只检验所测 SGLang 分支，不同于固定总 token/FLOPs 的生产调度；最慢支、融合及其他请求争用都要付费。称“lossless”只可理解为显式汇总依赖，不是复现自回归 token 轨迹或保证答案正确。

### [HadaNorm: Diffusion Transformer Quantization through Mean-Centered Transformations](https://arxiv.org/html/2506.09932v1)

v1 §§3–4、式 1、图 2/4、表 1–2。Hadamard 的通道混合遇到不同均值和尺度，先按样本在序列维估通道均值，再结合对角缩放、旋转；逆变换折入权重，输出端用量化后的权重补回均值偏置项。PixArt-Sigma 在 W4A4 对比 SmoothQuant、QuaRot、SDCB，分项 SQNR 和 COCO 子集 CLIP 指标支持局部质量改善；文本量化器是改进例外。在线均值、变换、bias 修正和校准都付费，论文不足以给出含这些工作的 kernel 或端到端速度；W6A6 结果也不代表任意模型/分布。

### [Adding simple structure at inference improves Vision-Language Compositionality](https://arxiv.org/html/2506.09691v1)

v1 §§3–5、表 2–4及附录 D.4。固定 CLIP／SigLIP 编码器，比整图文字相似和 crop—短语逐对匹配；文本分段去掉 crop 的消融限制了归因。控制数据的属性绑定增益最清楚，Winoground 关系短句可能无法继续拆分，CLIP 还有轻微下降；不是把关系推理分解为属性匹配即可。附录一张 A100-SXM4-80GB 的 BiVLC/Winoground 运行，SigLIP 2-Giant 由约 35 秒到 2 小时，反例足以要求在实际任务先验成本；跨 batch、并发与生产 SLO 未验证。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；获得列出的原件后，定点重开对应项。

- arXiv：历史目标日公告未恢复；初始宽 API 的已读部分、窄请求失效和可用月页分开处理。若可取回该日主题分页或在窗官方日公告，只重开该范围，不全扫六月。另 [TaskCraft](https://arxiv.org/abs/2506.10055v1) 的 v1 提交与登记联合区间跨 06-12/06-13；需要绑定精确 v1 的官方公告或署日期作者正文，才能恢复其候选判断。
- Z.ai：需要能核六月中旬首发的官方研究目录快照或带原始公开日的作者发布；不把现行历史视图当作完整材料。
- [Orin 量化与功耗对照](https://arxiv.org/html/2506.09554v1)：自述扩写同名 PAISE 短稿，现有会期及出版登记不能证明新增了哪些对照。取得 [IEEE 精确短稿](https://ieeexplore.ieee.org/document/11105796/)或可核的原时点报告正文后，只核量化和功耗的证据差额；不将此保留项当作新的实验依据。
- 依指示停止的腾讯来源及 Google 指定原件：不访问替代站；仅在明确恢复授权且有原始材料时定点重开。

## 6. 复核

复核者：`/root/audit_20250613`（与作者独立的日级及 Books 写后复核）；`/root`（分批准入校准）

结论：通过

复核原稿 14 项精确 v1 的日期、必要证据和处置，检查实际查询边界；抽验 QR、领域应用、Seedance 早发，以及 Ming、Orin、D2O 的同族线索，另核 TaskCraft 跨日与 Meta、AMD、Anthropic 具名来源。D2O 原有机制已于 2024 年公开，新稿没有改变原判断，移出当日候选；修正 DSLA 标题及转换上限。回读 Ch66 实际写入和 Ch36 已有通则。没有重扫原始宽目录、停查来源或全文附件。V3 及限定文件空白检查通过。
