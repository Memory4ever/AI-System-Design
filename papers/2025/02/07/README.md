# Daily Research — 2025-02-07

**规范：** V3
**窗口：** 2025-02-06 ～ 2025-02-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:49:00+08:00

## 1. 结论

本日最有用的反例是蒸馏的教师距离与真实任务距离可以反向：再切一份同源验证集不能识别这个差额，Ch29 已加入独立质量锚和停训判断。系统侧的三个分离同样重要：缓存存得更少、解码每步读得更少、主模型预填充算得更少是不同优化；检查点已存在时的边际扩容费用不等从零开始的总费用；低位权重能装下不等同一机器的端到端收益。

本窗共 38 个候选家族，其中 5 个为重要修订、1 个为精确 API 发布。已完成 24 项标准审阅、14 项深入审阅；1 项整合、7 项已有覆盖，其余保留在报告。未把历史宽榜条数当作初筛分母；来源的终态保留项见 §5。未独立复现实验、kernel、模型部署或线上性能。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[发布日志](https://help.openai.com/en/articles/9624314-model-release-notes)作相邻事件核验；[Deep Research](https://openai.com/index/introducing-deep-research/)的 2/5 附记仅为地区/账户可用性扩展 | 已检查 | 不把产品可用性或后出的 system card 当新方法 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)的模型、Agent、防御切片；[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)的 2/5 变更为公开评估活动规则，2/13 才发布实际评估结果 | 已检查 | 只保留防御和评价结论，不复述攻击做法；不把激励变更当防御机制改版 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)与[Research Publications](https://research.google/pubs/)定点查模型、训练、推理和多模态；[Gemini 2.0](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)官方结构化时间落窗，[开发者发布说明](https://developers.googleblog.com/en/gemini-2-family-expands/)与 [API 日志](https://ai.google.dev/gemini-api/docs/changelog#02-05-2025)同事件合并；论文按 arXiv 唯一 ID 归并 | 已检查 | 指定 Google 家族停查，不影响其他 Google 材料；开发者与平台日志无发布时间时区 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)相关主题定点检索；[博客第 10 页](https://ai.meta.com/blog/?page=10)的相邻 Llama 介绍和 2/12 FAIR 批次；[前沿框架](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/)首发早于本窗；ParetoQ 等按原稿合并 | 已检查 | 现行机构索引不等当日完整历史清单 |
| SRC-QWEN | [官方发布流](https://qwenlm.github.io/)及相邻 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[1M](https://qwenlm.github.io/blog/qwen2.5-1m/)、[Max](https://qwenlm.github.io/blog/qwen2.5-max/)的技术正文，未核得本窗新原件 | 已检查 | 以 Qwen 为实验底座的外部工作不重记厂商事件 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)和[API 日志](https://api-docs.deepseek.com/updates/)定点核架构、训练和推理；公开 R1 技术和 API 公告早于本窗 | 已检查 | 不涵盖第三方上架或复现 R1 |
| SRC-MOONSHOT | [Kimi 平台发布记录](https://platform.kimi.com/blog/posts/changelog)与 [Kimi k1.5](https://github.com/MoonshotAI/Kimi-k1.5)公告，限定长上下文、模型和 Agent | 已检查 | 未找到本窗具名新技术正文；公开记录不证明内部无发布 |
| SRC-TENCENT-HUNYUAN | 用户排除整源及关联材料；未访问、未重试、未找替代来源 | 受阻 | 授权范围，不是检索故障或零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[GLM-4 仓](https://github.com/zai-org/GLM-4)及[发布说明](https://docs.z.ai/release-notes/new-released)定位历史 GLM 技术和 Agent 线索 | 受阻 | 未恢复能覆盖该日的原 Research 日期切片或等价公告；不记零命中 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与 [BFS-Prover](https://seed.bytedance.com/en/public_papers/bfs-prover-scalable-best-first-tree-search-for-llm-based-automatic-theorem-proving)、[CTRL](https://seed.bytedance.com/en/public_papers/teaching-language-models-to-critique-via-reinforcement-learning)的时间定点核对；按实际 arXiv 公告分别归属 | 已检查 | 目录的日期级摘要不是独立较早全文，CTRL 属窗外线索 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)及 [ERNIE 作者仓](https://github.com/PaddlePaddle/ERNIE)限定文心模型、MoE、训练与部署，已公开 4.5 技术资产为窗后 | 已检查 | 当前目录未提供 2/6 新技术原件或每日目录全集 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo)确认首批 MiMo 专项官方技术发布始于 2025 年 4 月 | 不适用 | MiMo 指定来源尚未开始正式发布 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog)及 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)作者正文；长上下文、模型、多模态和系统限定时间检索，01 技术稿早于本窗 | 已检查 | 未核得本窗新作者材料；不以今日日志断言历史无其他活动 |
| SRC-ARXIV | [同期 New/Cross/Replacement 全页](https://web.archive.org/web/20250207004420id_/https://arxiv.org/list/cs/new)与 [recent 目标段](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0)按 12 类主题筛选，到各自目标段结束止；[发现记录](../_sources/daily-20250207/DISCOVERY.md)保留清单差异、具体入口和事件差额 | 已检查 | 宽榜不是逐条审阅队列，也不证明全学科召回 |
| SRC-OPENREVIEW | 仅定点查 [Analytic-Precond](https://openreview.net/forum?id=55pCDKiS8B)的早稿时间及同族，不做会议扫描；不访问用户排除家族 | 受阻 | 论坛挑战页和 API 403；缺其同核心正文第一可见时间，见 §5 |
| 表外：[Hugging Face 作者材料](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | 只核 SmolLM2 首版模型卡与 GAIR 作者的 LIMO 数据/权重提交，区分资产发布与论文 | 已检查 | 资产提交时间不独证另一站点的完整技术正文可见 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemini 2.0 API 模型更新](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/) | 2025-02-06 | 多模态输入不是多模态输出 GA；稳定版、预览版与实验版成为不同部署依赖；2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [SEAL](https://arxiv.org/html/2502.02603v1) | 2025-02-06 | 统一语音查询与文本库检索接口，不经 ASR 文本传递；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PolarQuant: Quantizing KV Caches with Polar Transformation](https://arxiv.org/html/2502.02617v1) | 2025-02-06 | 随机预调节和递归角度量化减少按块高精度元数据，仍留半径和实际解码成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ParetoQ](https://arxiv.org/html/2502.02631v1) | 2025-02-06 | 极低位宽改变训练恢复量和表示，且 CPU 和 GPU 的 bit–latency 前沿可不同；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) |
| [GALI](https://arxiv.org/html/2502.02659v1) | 2025-02-06 | 只改超窗部分的相对距离及插值 logit，保受保护的局部位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On Teacher Hacking in Language Model Distillation](https://arxiv.org/html/2502.02671v1) | 2025-02-06 | 留出教师距离仍改善时，独立 oracle 距离也可能退化；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-SFT` [章节](../../../../books/part-04-training-system/29-sft.md#distillation-不是teacher-越强越好) |
| [CoVoGAN](https://arxiv.org/html/2502.02690v1) | 2025-02-06 | 分开时间不变内容和会变化的运动分量，可辨识性依赖显式变化条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dobi-SVD](https://arxiv.org/html/2502.02723v1) | 2025-02-06 | 先选激活保留子空间而非仅最小化权重误差，再按层分配保留秩；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Peri-LN](https://arxiv.org/html/2502.02732v1) | 2025-02-06 | 已见于实践的子层两侧归一化在同配方扫点中拆出梯度与残差激活约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SmolLM2 技术报告](https://arxiv.org/html/2502.02737v1) | 2025-02-06 | 新技术正文公开了阶段混合、固定起点退火和按能力缺口调整曝光的对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Vision-Language Model Dialog Games for Self-Improvement](https://arxiv.org/html/2502.02740v1) | 2025-02-06 | 以图像辨别任务的可核结果筛合成图文对话，而非让同源模型直接自判优质；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLM Bandit](https://arxiv.org/html/2502.02743v1) | 2025-02-06 | 路由以在线价格偏好为输入，并用模型标识表示迁移到新候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Twilight](https://arxiv.org/html/2502.02770v1) | 2025-02-06 | 将固定稀疏 token 数换成预选集上的累计注意力质量阈值，分开选位与后端；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Speculative Prefill](https://arxiv.org/html/2502.02789v1) | 2025-02-06 | 小模型估重要性后保留原位置，让主模型连未选 token 的 MLP 也不执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Leveraging the true depth of LLMs](https://arxiv.org/html/2502.02790v1) | 2025-02-06 | 把可近似解耦的相邻层改为同入口并行求值，不等丢层或精确等价 TP；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Upweighting Easy Samples in Fine-Tuning Mitigates Forgetting](https://arxiv.org/html/2502.02797v1) | 2025-02-06 | 无预训练数据回放时，用基座损失在样本空间约束适配漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Accessible and Portable LLM Inference by Compiling Computational Graphs into SQL](https://arxiv.org/html/2502.02818v1) | 2025-02-06 | 让低内存 CPU 上的数据库缓冲与外存成为 LLM 图执行分支，而非扩大 GPU 方案；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rethinking Latent Representations in Behavior Cloning](https://arxiv.org/html/2502.02853v1) | 2025-02-06 | 策略状态的压缩目标对齐动作，不把观测中的所有信息当控制必要输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OmniRL](https://arxiv.org/html/2502.02869v1) | 2025-02-06 | 长轨迹和行为策略多样性改变的是上下文适应，而不只是更快识别任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Direct Distributional Optimization for Provable Alignment of Diffusion Models](https://arxiv.org/html/2502.02954v1) | 2025-02-06 | 分布优化目标与带基座 score 误差的采样保证分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Themis](https://arxiv.org/html/2502.02988v1) | 2025-02-06 | 蒸馏评审偏差随评价场景、参考答案和训练数据分布而变，并非模型够大就解决；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先核局部比较的来源顺序与质量差额) |
| [Scaling Laws for Upcycling Mixture-of-Experts Language Models](https://arxiv.org/html/2502.03009v1) | 2025-02-06 | 固定已存在的 dense checkpoint 与纳入全阶段 FLOPs 时，MoE 训练选择会反转；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-MOE` [章节](../../../../books/part-02-model/21-moe.md#expert-pool-可以扩展但-expansion-也属于-checkpoint-identity) |
| [Metis](https://arxiv.org/html/2502.03128v1) | 2025-02-06 | 通用语音语义建模与波形相关的声学 token 消费分开出版本和适配合同；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Token Assorted](https://arxiv.org/html/2502.03275v1) | 2025-02-06 | 推理序列只以离散潜 token 替换部分步骤，保留末段文字与终点回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [When Pre-trained Visual Representations Fall Short](https://arxiv.org/html/2502.03270v1) | 2025-02-06 | 冻结视觉表示的语义迁移不能推出状态可用于时序动作或应对环境轻扰动；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者) |
| [DiZO](https://arxiv.org/html/2502.03304v1) | 2025-02-06 | 零阶更新的层间尺度与一阶轨迹不同，可在无激活反传的路径增加投影搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Minerva](https://arxiv.org/html/2502.03358v1) | 2025-02-06 | 通过可编程检索、比较及复合状态操作暴露短上下文内也存在的消费失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Demystifying Long Chain-of-Thought Reasoning in LLMs](https://arxiv.org/html/2502.03373v1) | 2025-02-06 | 长输出既可能反映有效搜索也可能是奖励塑形退化，SFT 暖启和直接 RL 的比较受模型/解码约束；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#长度奖励改变学习支持不只是节省输出) |
| [LIMO](https://arxiv.org/html/2502.03387v1) | 2025-02-06 | 固定强底座下，高质量少量轨迹与盲目增加题数不是同一条后训练轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BFS-Prover](https://arxiv.org/html/2502.03438v1) | 2025-02-06 | 外部确定性验证环境下，选择/扩展预算、分支优先级与策略更新可分开控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Masked Autoencoders Are Effective Tokenizers for Diffusion Models](https://arxiv.org/html/2502.03444v1) | 2025-02-06 | 相同 latent token 数下，重建分数与生成可学性可分离，KL 结构非该设置必要条件；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Adapt-Pruner](https://arxiv.org/html/2502.03460v1) | 2025-02-06 | 层敏感度、剪枝幅度及恢复训练交替，让下一阶段针对当前模型而非初始化的 proxy；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Do Large Language Model Benchmarks Test Reliability?](https://arxiv.org/html/2502.03461v1) | 2025-02-06 | 剩余错误要对题意/标签与模型行为分别裁定，纠正后仍有稳定错误簇；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Data-Juicer Sandbox v2](https://arxiv.org/html/2407.11784v2) | 2025-02-06 | 重要修订把高分小池的重复消费与逐级加入去重多样性拆开，增加跨规模证据；不重复评分 | 深入完成 | 仅报告 |
| [Bridging and Modeling Correlations in Pairwise Data for DPO v3](https://arxiv.org/html/2408.07471v3) | 2025-02-06 | 重要修订补充成本、留出 KL 与较大底座对照；不重复评分 | 深入完成 | 仅报告 |
| [A Systematic Study of Cross-Layer KV Sharing v2](https://arxiv.org/html/2410.14442v2) | 2025-02-06 | 重要修订补充已有检查点初始化与 batch sweep，少 KV 层时相对最优位置会反转；不重复评分 | 深入完成 | 仅报告 |
| [Meta-Learning Objectives for Preference Optimization v2](https://arxiv.org/html/2411.06568v2) | 2025-02-06 | 重要修订替换受控降低回答质量的 LLM 验证，增加 preferred-response 约束；不重复评分 | 深入完成 | 仅报告 |
| [Sloth v4](https://arxiv.org/html/2412.06540v4) | 2025-02-06 | 重要修订用预训练拟合的技能量预测推理多采样 pass@k，新增不可与 pretraining axes 混账的假设；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Gemini 2.0 API 模型更新](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)

官方 [Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog#02-05-2025)和 [Vertex 记录](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#February_05_2025)确认 `gemini-2.0-flash-001` 的 GA 只承诺文本**输出**；支持多模态输入，也不意味着面向所有调用者开放原生音频/图像输出。2.0 Pro 是 experimental，Flash-Lite 是 preview；1M/2M 是厂商接口上限，不是任意长度的业务正确率或尾延迟保证。生产环境须绑定模型 ID、端点、输入/输出模态和可用性阶段，不能从产品家族名继承。博客宣称 Flash-Lite 的成本/速度对照缺同量尺服务配置、并发、SLO 与外部验证；不采用为性能证据，不据开放接口反推架构。事件时间及为何不由日期级开发日志前移见发现记录，Books 仅报告版本事实。

### [SEAL](https://arxiv.org/html/2502.02603v1)

v1 §3–4、图 2：Whisper 编码器和中文文本嵌入分别保留，先对齐，再用对应语音—文本候选做对比检索训练；上线检索读声学输入嵌入而不是转写字符串。和两种转写后检索基线的准确率/时间比较只支持本中文数据、语音合成查询构造和所测流程，不能推所有口音/语言、长音频、原样可读转写或问答 SLO。检索证据与生成答案需分验；省 ASR decode 不消除音频编码或文档库索引。仅报告模态接口选择。

### [PolarQuant: Quantizing KV Caches with Polar Transformation](https://arxiv.org/html/2502.02617v1)

v1 §3–4：对 KV 向量随机正交预调节；在 2 的幂维度上每次配对转极坐标、向上合并半径，最终仍存一份半径，其余角度利用集中分布安排量化网格。节省的是分块 zero point/scale 一类高精度元数据，不是取消全部元数据或省 KV 读。论文用长上下文任务比较约 4× 压缩附近质量，但不能从存储比推出线上净带宽、kernel 速度或原始 attention 无损；真实端到端并发/SLO 为 Not Disclosed。与 2/4 所见 Li 等 `2502.00527` 的 Post-RoPE key 分对编码是不同作者、不同变换和实验，不互换数字。

### [ParetoQ](https://arxiv.org/html/2502.02631v1)

v1 §2–5、图 2–3、附录 A.3–A.5。MobileLLM-125M 的 100B 固定 token 扫描中，先全精度训练、再做末段 QAT 的中后期操作点优于两端；2 bit 及以下往往要更多恢复 token，且初始到最终权重的变化较大。每个 bit 的网格并不相同，论文的 SEQ、LSQ 等按位宽分别优化；不能把图上的跨 bit 差额都归于位数，或把 2–3 bit 观察升为所有模型的相变定律。代表性硬件反例：Apple M1（6 CPU 线程，5 prompt + 122 output，MobileLLM，head/embedding 为 8bit）作者测得 2bit 的速度—质量点可优于 4bit；单张 H100 NVL 94GB、context 2048、CUTLASS W2A16 对 Machete W4A16 中，小模型端到端提速很小，而最大单矩阵核才明显受益。输入负载批量/服务并发和 SLO 并未统一披露；不是服务承诺。Ch49「量化为什么不自动带来加速」及其「Post-quantization Recovery」已分别以目标硬件执行路径、质量恢复与部署 gate 承载，不因局部操作点改写。

### [GALI](https://arxiv.org/html/2502.02659v1)

v1 §3–4：训练窗内不全部重新映射；超出部分在 prefill 分块处理，decode 逐步维护相对距离，必要位置用相邻整数距离的 attention logit 插值，并保局部窗口。Llama2/3 上与 NTK、YaRN 等训练免改权方案的长上下文比较，支持距离误差和 logit 不稳定应分开控制；不同预训练窗口和任务的支持域不等，不保证位置等效、同常数计算或线上加速。

### [On Teacher Hacking in Language Model Distillation](https://arxiv.org/html/2502.02671v1)

v1 §2–4、图 2、3、6–7 及附录 A.1–A.4。用 oracle 生成目标分布和初始数据，再让 T5 学生只跟随其不完美教师；同一个 held-out prompt 上估教师代理距离与独立 oracle 距离。固定离线教师数据反复消费时，前者下降/停滞、后者可转坏，和教师留出距离同时退化的经典过拟合不同。XSum 固定生成量时删 prompt 多样性更易出现反向；固定题目加回答或在训练时刷新采样可缓解。翻译切片中 prompt diversity 效果很弱；T5-large→small 在部分设置反而像标准过拟合。Oracle 是实验构造，不是生产可直接读取的真值；无独立标签时不能从代理曲线偏离幂律直接签出质量。实际已写入 Ch29 [`TRAIN-SFT`](../../../../books/part-04-training-system/29-sft.md#distillation-不是teacher-越强越好)，保原学生、可信下游锚与离线/在线的费用；非写者检查了实际段落、前后 prefix/目标/KL 章节。

### [CoVoGAN](https://arxiv.org/html/2502.02690v1)

v1 §3 的生成假设与两个辨识定义、§4–5。时间不变内容和持续变化风格先做块级区分；单个运动因素可辨认到置换和逐分量可逆变换，还需要时间上的 sufficient change、条件独立及相应可逆/维度假设。Temporal Transition Module 接到 GAN；FaceForensics/SkyTimelapse 等对照含背景、内容/运动调节，支持该表征选择的局部价值。相关属性同动、持续遮挡、任意动作条件或现实世界不同因果变量时不能继承全局辨识；不将视频可控生成写成 world dynamics 已建立。

### [Dobi-SVD](https://arxiv.org/html/2502.02723v1)

v1 §3–4：先以稀疏可微的截断位置搜索确定各层预算，再通过校准激活子空间回推低秩因子并做补偿；区分截断激活与在权重上用激活加权原重构误差。Llama-7B/2-7B/3.1-8B 同压缩率的困惑度及 commonsense、再结合实际 kernel 设备对照；低秩节省由两个矩阵形状、校准及运行资源共同决定，不等参数少就按比例快。仅报告压缩分支与校准代价。

### [Peri-LN](https://arxiv.org/html/2502.02732v1)

v1 §3–4、图 3、附录 C/F/G。模块输入和输出都归一但仍保直通 residual；区别于每层对 residual 和模块输出总和做 Post-LN，以及只规范模块输入的 Pre-LN。作者比较约 0.4/1.5/3.2B 非 embedding 参数、各 30B token、5 个种子与学习率网格；Post-LN 另扫其偏好的更低学习率。观察到的方差与梯度区别绑定初始化、统计与被测深度，不等所有 RMSNorm 变体或配方的收敛保证，也不把已有架构中早见放置等同本文分析已公开。仅报告这一有条件的对照。

### [SmolLM2 技术报告](https://arxiv.org/html/2502.02737v1)

v1 §§3–4、T1 与 Fig2。新处不在 2024 年已开放的 1.7B 模型或 11T 宣称，而在相同模型、token 与训练设置下比较 Web mixture，从同一 3T 检查点以受控退火比较数学/代码数据，再用分阶段能力读数分配后面曝光。固定开始的短试验比全程一次只改一个数据源便宜，但不能独立确定 11T 混合策略每次调整的因果收益；全程为单一主要配方且用多种专门数据。记录报告首公开，不重计模型资产，具体原卡见发现记录。

### [Vision-Language Model Dialog Games for Self-Improvement](https://arxiv.org/html/2502.02740v1)

v1 §3–4，Gemini 1.5 Flash 看目标与干扰图不同视域，选择正确图片形成外部可查的成功条件；最多三轮的成功对话再作 SFT，DOCCI/OpenImages 区分图像人口、目标任务和迭代。相对只用原标注或不按成功筛对话，本文增量是可执行筛选带来的轨迹信号，不是任意 VLM 都能无标签提高。在选中样本上顺利达到目标也不独证每句描述可靠；用合成数据、图像资产、双模型角色采样/筛选及微调均要计费。

### [LLM Bandit](https://arxiv.org/html/2502.02743v1)

v1 §3–5，显式把质量对价格的偏好交给路由器，并用候选的性能身份表示估计换到新模型的收益。五个榜的切分及 GPT-4/Mixtral 受限 RouteLLM 对照支持其中一段 cost–accuracy 前沿，不把多模型设置中的缺对照当全面胜出。记录的是离线已测答案和相对成本读数；未证明变化的 token 价格、并发及实时反馈系统的持续稳定性。

### [Twilight](https://arxiv.org/html/2502.02770v1)

v1 §§2–4，式 2、图 4 与后端效率：原 selector 在较松预算给索引，pruner 用选中项的注意力质量阈值减量，sparse kernel 才执行。平/尖分布在相同阈值不同读量；两级法只对预选支持内近似，不保证找回第一层漏掉的 token，也不做持久 KV 逐出。Llama2-7B-Chat、Llama3.1-8B-Instruct 的 LongBench 与解码单时间步的速度对照支持条件性收益；kernel 峰值不是同质量真实流量 SLO，选择/排序和非均匀稀疏仍付费。

### [Speculative Prefill](https://arxiv.org/html/2502.02789v1)

v1 §3–4、附录 D。轻模型少量 look-ahead 的注意力估重要度，分组保留下游所需 prompt token 的原位置；主模型未收到的位点不执行 attention **也**不执行 FFN，因而区别于仅改 attention read 或事后缓存压缩。作者在 vLLM、TP8，8 张 H100 或 H200，含 Llama-3.1-405B-Instruct-FP8，对 LongBench/RULER、其他生成任务与在线负载做质量、TTFT/QPS 对照。信息密集输入不适合强剪；不给所有原输入的逐 token logit，不等精确 attention 或无损生成。选择器本身、批处理与额外模型驻留计费；不报脱离输入长度、生成任务和 SLO 的峰值倍率。

### [Leveraging the true depth of LLMs](https://arxiv.org/html/2502.02790v1)

v1 §3–5、图 4–5、表 1–2。用 shuffle、merge、drop 和两相邻层共用输入的近似 parallel 四个干预寻找弱耦合段；在两 GPU 里真正给并行支路，最后合并，不等在原串行图换 TP kernel。中间层较宽容不是前后层可删保证；5-shot 任务有退步、少量恢复训练又改变预算，吞吐收益依赖硬件、实际通信和模型。仅报告可用近似执行分支。

### [Upweighting Easy Samples in Fine-Tuning Mitigates Forgetting](https://arxiv.org/html/2502.02797v1)

v1 §3–4：FLOW 用预训练模型对**拟微调样本**的一次 loss 赋权，不需原预训练集；和普通 FT、L2 约束、WiSE-FT、LoRA 等按所测设置比较。Gemma 2 2B 的 MetaMathQA 和 GSM8K 与其它通用任务区分目标学习和保留；用更小权重限制高 loss 并非这些样本已知为噪声，困难/新域有效样本也可能被压。原文线性分析解释部分机制非全网络保证；需重新测适配、旧任务、打分和训练成本。

### [Accessible and Portable LLM Inference by Compiling Computational Graphs into SQL](https://arxiv.org/html/2502.02818v1)

v1 §§3–5：从 ONNX 形状和依赖映到关系投影、连接及聚合，用分块表管理权重/KV，DuckDB memory 与 disk+memory 执行；有 PyTorch 和 CPU llama.cpp 比较。该分支回答内存装不下普通 CPU 推理时如何重用成熟换页/缓存路径，并非让业务 SQL 担任 Agent，也不把 SQL 连接当 GPU tensor operator 的一般更快替代。模型大小、dtype、可用 RAM、数据库缓存和序列长度必须同口径；报告速度优势主要依赖限定内存压力场景。

### [Rethinking Latent Representations in Behavior Cloning](https://arxiv.org/html/2502.02853v1)

v1 §§3–4，互信息估计在观测→动作的行为克隆中检验输入—表征冗余；加入动作目标的瓶颈不是粗暴减全部信息。CortexBench/LIBERO 上跨融合和 backbone 的对照比单个任务的胜点更支持选择动作消费者特征的原则；估计依赖采样和神经判别器，仿真 expert action 分布不代表真机动作充足或安全。仅报告受限状态通路。

### [OmniRL](https://arxiv.org/html/2502.02869v1)

v1 §§3–5、图 3–4。程序生成随机 MDP 的转移、奖励与支持域，训练消费长互动轨迹和行为策略先验；把参考策略作为目标与产生历史的 behavior policy 分开，多样性主要出现在后者，参考策略愈多并未显示相同收益。AnyMDP 范围、held-out 任务与 Gymnasium 改接接口支持『适应反馈』而非仅辨认任务，条件仍是全可观、离散人口，部分可观、真实动态或训练总量迁移未证，不由不更新权重推出低延迟。

### [Direct Distributional Optimization for Provable Alignment of Diffusion Models](https://arxiv.org/html/2502.02954v1)

v1 §§3–5。KL 正则下对目标分布做 dual averaging，在基准 score 上经 Doob h-transform 近似抽样，分开求目标与实现目标的误差。凸/非凸假设和总变差误差界的条件不同；结论依 base score 近似质量、势函数与采样估计，局部 synthetic/image DPO 对照不证明任意 preference、任意底座评分误差，额外势函数估计与采样仍计费。

### [Themis](https://arxiv.org/html/2502.02988v1)

v1 §3–5、表 4 与实务对照。依场景修改评分协议，人工使用不同 rubric 的 meta-evaluation 说明 open writing 与封闭题并非同样可靠；有/无参考响应在不同技能上差异也不是总可用的统一提升。一个早期训练集高峰在 4 分，重平衡改善相应偏差；该段明示它不是最新基准设置，不能把与 §4 的结果拼成一个因果对照。WWW'25 标注为 extended，但未定位早于本次精确正文的同核心公开原件；后续正式会议不再计。Ch66 的局部来源/顺序及质量差额、按能力切片和独立人评已承载共同边界；不替代独立评审。

### [Scaling Laws for Upcycling Mixture-of-Experts Language Models](https://arxiv.org/html/2502.03009v1)

v1 §§2–5、附录 A/E。把已有 Dense FFN 复制成初始完全相同的 experts、归一门权下 `D2=0` 保持函数；初始 loss 更低与继续训练可得较少边际收益可以共存，拟合项用 `D1` 改变 `D2` 的有效指数。固定 8 experts/top-2、有非嵌入 15M–1B Dense 及 WSD 检查点分支：§5.1 的 `8×1B`、约 4B 第二阶段 token 是本拟合/成本定义下的局部 crossover，§5.2 把无现成 base 的成本全部纳入时，最优路线可改为直接训练；不是普遍部署阈值，也不含全部墙钟、通信和质量门。Ch21 扩容章节已分账沉没/复制/继续训练，Ch7 的两阶段曝光段已明确有效指数及更好初值不等边际更优，故不重复写。

### [Metis](https://arxiv.org/html/2502.03128v1)

v1 §§3–4、图 1。SSL 语义 token 的大规模无条件 masked 预训练和按条件适配，使通用先验与实际波形/声学 token 后段分开：小适配参数不能免去全部语音主干或声学解码。TTS、VC、增强/提取和唇到语音协议、不同输入信号与评价者不可混成同一准确率或麦克风 SLO。300K 小时为作者的预训练量，不是每个任务成本；不以语义得分替音色、韵律和真实性。

### [When Pre-trained Visual Representations Fall Short](https://arxiv.org/html/2502.03270v1)

v1 §§3–5、图 4–7、App.C/D。MetaWorld 冻结 ResNet/ViT PVR，policy 五种子报告 IQM；比较无时序、最近三帧/差分和显式时间进度；又在训练集不变时改桌面纹理和光照，以局部 cross-attention 聚合检验上下文证据。VC-1/iBOT 和部分任务不普遍受益；参数匹配的更深 MLP 对照仅两任务。模拟演示多数共享完成时标，显式时钟也可能消费任务进度共变量；不推出全部真实任务可依赖相对时间。Ch26「感知与本体接口」与「Streaming VLA 必须版本化 Observation、Buffer 与 Control Deadline」已分离可观测状态、时钟与动作消费，并要求真实任务回归；此处保具体渗漏/扰动对照，不添加新机制。

### [Token Assorted](https://arxiv.org/html/2502.03275v1)

v1 §§3–4、图 3.1。VQ-VAE 在完整序列学 code，再将推理部分的部分开头块压成离散 latent token，剩余推理/终答可写成文本；训练混入未压缩样本以兼容扩展词表。合成迷宫/逻辑和 Llama 系列小模型数学比较支持这条接口，不说明任意压缩比例维持正确率，也不能把可解码 latent 写成忠实解释。额外 codec、特殊 token 及适配、文本残留和真正输出长度一起算，不由序列变短直接宣布服务收益。

### [DiZO](https://arxiv.org/html/2502.03304v1)

v1 §3–4、算法 1、表 2–3。先做零阶扰动，再按层投影控制最近更新相对基座的权重偏离；直接用一阶搜投影会重新缓存 activation，作者的无反传分支不等仅按层改 LR。RoBERTa、OPT 和 Llama 任务局部收敛与时间对照不能外推到全面优于一阶微调；增加投影试算，模型、设备、选层和任务变化须测真实 GPU 时间与最终质量。

### [Minerva](https://arxiv.org/html/2502.03358v1)

v1 §2–4。可参数化的数据块和操作轨迹，分离 locate/compare/edit 等原子任务与复合状态维护；9 模型、1110 生成测试例，多数 4k context，状态任务以 100/200 步定义约 1.5k 上下文。读到检索关键词不等能在上下文更新数值或集合；程序化人口只在声明的规则范围可再采样，不能由低模型分数推通用长记忆失败。独立报告任务生成器、受控长度与分项结果，不升为新服务标准。

### [Demystifying Long Chain-of-Thought Reasoning in LLMs](https://arxiv.org/html/2502.03373v1)

v1 §§3–6、表 1/4、App.E。相同 Llama-3.1-8B 与约 200k 样本的对照中，现成较长推理轨迹蒸馏与人工动作拼装更长轨迹在 MATH/OOD 上并不等同（生成教师也不同，不能唯一归因语料形态）。以答对优先再考虑长度的奖励可改变 PPO rollout 时长；延续训练也观察到长度奖励的退化。直接在 Qwen2.5-Math-7B 上 RL 有提升，但与长 SFT 后 RL 使用不同最优 decode 规则，不能由表 4 推同推理预算下必要或无需 SFT。部分 web 线索只说明早期存在类似反思，不溯源到模型内部；32B 扩展未完成、rollout stragglers 和验证器工作量是真成本。Ch31「长度奖励改变学习支持，不只是节省输出」已分开长度、真实成功和验证预算，不重复造一条普适 CoT 规律。

### [LIMO](https://arxiv.org/html/2502.03387v1)

v1 §§3–5：817 题/轨迹不仅是拿更多候选的子集；固定强的 Qwen2.5-32B-Instruct、长序列全量 SFT 下，题目来源、解答规范和 16k 输出空间共同决定条件。T3 的 57.1/94.8 是作者 AIME/MATH 设置，不是同后训练算力、生成预算或评审器的普遍基线上限；§5.3 的筛题/链质量和更弱底座反侧更适合做条件判断。不能把底座原训练数据未知当成所有能力只靠这 817 项获得。论文首次可核的公告在本窗；更早作者准备和可公开界限见 §5/发现记录。

### [BFS-Prover](https://arxiv.org/html/2502.03438v1)

v1 §§3–4、图 1，有限采用的不是 Lean 领域成果，而是结果可由独立环境核验时的系统资源选择：先把浅且已解决的训练任务剥离，优先队列按路径分数配置扩展预算，反馈再训练 policy；这是不同于同时依赖 value estimator、复杂 tree search 的可比较分支。MiniF2F、Qwen2.5-Math-7B、实际状态机及探索预算随测试变；没有同预算任意任务中优于 MCTS 或任意 Agent 的证据。目录 2/5 未证更早原文，后出的代码发布另计。

### [Masked Autoencoders Are Effective Tokenizers for Diffusion Models](https://arxiv.org/html/2502.03444v1)

v1 §2–4、表 1、5、附录 A/B；以固定 128 latent、SiT-L 比 AE/VAE 与 masked 辅助目标，HOG/语义教师的差额说明聚合表示可学性和像素恢复是不同目标；固定 encoder 再训 decoder 可恢复部分 rFID 而不需要换 latent。Theorem 2.1 在等权 Gaussian 混合和分离/有界假设下把 mode 与估计困难关联，不证明真实 latent 是 GMM，probe 或估计 mode 数也不是因果证书。作者在不同长度下计算量和 A100 采样吞吐差异含 token 数、模型配置和 512×512 ImageNet；控制 latent shape 的消融不直接授端到端 76×。Ch23 的「容量相同，latent 的分布仍可能不同」和重建/生成两门已覆盖所采边界；不另写一个 codec 胜负。

### [Adapt-Pruner](https://arxiv.org/html/2502.03460v1)

v1 §§3–4。以各层 preserve mapping 难度选择剪量，并与恢复训练交错，下一次 sensitivity 对当前 checkpoint 重新估计。Llama3.1-8B 的结构剪与 MobileLLM 小模型从已有资产的恢复，不能用后一对照的训练 token 差冒充无资产的全阶段支出；末段更难剪/需要更多恢复是本方案观察。是否更快还须实机矩阵形状与服务对照，仅报告。

### [Do Large Language Model Benchmarks Test Reliability?](https://arxiv.org/html/2502.03461v1)

v1 §§2–3/T3–4/§5.1、App.B/C。对 15 个已有基准，先核多模型疑错条目，改纠正得了的标签，剔除题意含混或条件不充分的条目，再人工确认保留集中模型的错误。SVAMP 原平均错数 18.8、清理后 4.3；MMLU High School Math 20.5→19.5，因此不能将剩余错误差额都归错标，更不能把选样后的错数推全库误标率。少数可程序生成的出错变体支持局部模式而非普遍机理。~100 条或主测试模型的错误驱动筛选、题集未涵盖代码/工具、VQA 原无单标签，意味着 0 样本错误也不授服务可靠。Ch66 已要求保留原题、修订理由、被排除人口、金标裁定和新旧结果分报；参照「选项合同冻结以后」的题目修复段与可靠性章节，仅补本文残余错分布而不重复书写。

### [Data-Juicer Sandbox v2](https://arxiv.org/html/2407.11784v2)

对照 [v1](https://arxiv.org/html/2407.11784v1) §5.1–5.2 与 v2 §3.2.3/§4.3–4.5、图 3、表 2/3、App.C/E：等规模单算子评分与高分组合不单调在 v1 已有；新增在相同曝光扩展轴比较重复较高质量池与逐层加入更多去重样本，随后扩大到 MGM-2B 的具体数据/计算折中。MGM 的 637k 总暴露约为原规模一半，却来自约十分之一 distinct 样本；控制同配方能支持局部训练路线，不能证明重复四次在任意模型/任务获益或赢已调满全部基线。VBench leaderboard 与其他生成分支不当等预算因果；此为 Sandbox 修订，不是 Data-Juicer 2.0 的 DAG 执行机制或二次首发。

### [Bridging and Modeling Correlations in Pairwise Data for DPO v3](https://arxiv.org/html/2408.07471v3)

比较 [v2](https://arxiv.org/html/2408.07471v2) 与 v3 App.B/D/E：主桥接/依赖建模在 v2 已在；本次新增生成桥接样本的实际耗费分解，留出 UltraFeedback **chosen** 的 policy/reference KL 曲线，以及 Qwen2.5-14B-Base 受限分支。KL 此处不是完整回答分布或好坏样本均覆盖；同表局部收益不能断定随模型单调扩大，人工偏好和额外生成预算不能省。作为修订证据留存，不重算论文首发或更改 Books 通用 DPO 解释。

### [A Systematic Study of Cross-Layer KV Sharing v2](https://arxiv.org/html/2410.14442v2)

比较 [v1](https://arxiv.org/html/2410.14442v1) 与 v2 App.B/D/E。新加 TinyLlama 2.5T checkpoint 初始化：按所分配 query consumer 层的权重平均 K/V 再训练，7/11 层时 bottom 分支持优，到 3 层部分 top/middle 反超；后两种会失去 token 对自身 attention，不能当同架构仅移动 KV 储位。RTX 3090 24GB、1.1B、5 输入/2043 输出的 batch sweep 是生成吞吐，不能代替单请求长 prefill、真实负载 SLO 或开箱兼容性；只用于明确此次修订的初始化依赖和相对排序反例。

### [Meta-Learning Objectives for Preference Optimization v2](https://arxiv.org/html/2411.06568v2)

比较 [v1](https://arxiv.org/html/2411.06568v1) 的 `LLM tuning` 与 v2 §5/MuJoCo→LLM transfer、App.J。v1 已有 Gemma-7B 人为替换一半回答的验证；v2 改为未做该替换的 dpo-mix-7k，并给 CoLPO 加 preferred log-prob 限制，避免差值改善却同时把两个真实回答都压低。在 Gemma-7B、3 epoch 和 AlpacaEval GPT-4 中检验，未控制完整地证明 MuJoCo 元学习目标在所有任务迁移，也不能由 chosen 约束推出偏好真值。不是另计新家族；报告修正的目标与评价条件。

### [Sloth v4](https://arxiv.org/html/2412.06540v4)

与 [v3](https://arxiv.org/html/2412.06540v3) 比，v4 §4.5 新增跨预训模型的技能拟合→逐 MATH 题 logistic 概率→重复采样 pass@k；训练/验证拆开 7 个已有规模和 Llama 3 Instruct、Gemma、Pythia 各一 held-out 较大模型。公式依赖固定题目的近似独立采样及逐题校准；并非测树搜索、相关候选、verifier 或时延。新增可供核的方案，不能把重复 sample 的推理预算纳入同一 pretrain 幂律，不重评全篇或改书。

## 5. 缺口与下一步

无尚可执行的本窗工作。本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得指定材料或授权才定点重开。LIMO 项以下仅保留首公开追溯限制，不改变已核实的 arXiv 公告日期。

- 终态保留：Analytic-Precond（`2502.02922`）。精确 [arXiv v1](https://arxiv.org/html/2502.02922v1)与正式 [ICLR 论文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/98cb5d260ca8fc6a5520540343734273-Abstract-Conference.html)都支持同核心，作者指向 [OpenReview 同族](https://openreview.net/forum?id=55pCDKiS8B)。宣为已接收不能代替带第一公开时间的同核心 forum 原件；原帖、附件与 API 返回 challenge。须取得匿名早稿 `pdate`/公开帖快照及其同版正文，或作者先前有明确时标的公开全文；仅重开该家族。此项不进候选、Books 或覆盖断言。
- 终态保留：智谱旧 Research 日期切片未恢复，缺当时官方目录、作者仓同窗可查原始纪录或具名发布的同等证据；取得后只重查当日 GLM 主题。腾讯混元全源及指定 Google/OpenReview 家族仅待用户明确恢复许可，不再请求或找替代，也不记零命中。
- LIMO：当前较早证据显示作者写出了同核心 README，但其 git 提交日期未独证同期的**公开可见性**。已有最早可核论文公告用于本窗；如取得 2/5 北京时间的 repo public/Push 档或同时代公开作者页面，按首发改变该一家族的所属，不重审其它论文。一份先公开训练数据不等论文正文或完整结果先发布。

窗外线索：CTRL `2502.03492` 在 `Fri, 7 Feb 2025` 原榜段，不随 Seed 目录 `2025-02-05` 标签归属本窗；转 2025-02-08 Daily 按具名精确正文恢复。

## 6. 复核

复核者：`/root`（独立于日报作者 `/root/feb07_author`）。

结论：通过

独立核对 14 项每日来源、具名触发范围及 arXiv 原榜的 New/Cross/Replacement 分节，核候选 ID、精确版本、主题准入、主要证据边界和 Books 决定。对照同名 PolarQuant 的不同家族、后来目录日期、只改论文元数据的修订、明确撤回及范围外应用；以 Gemini GA 文本输出约束及五项重要修订作有针对性的反证检查，不把样本当全榜复核。Ch29 的新增机制由非写入者按实际正文、邻文和精确版本通过写后核对。剩余历史时间或目录缺口已明确隔离。V3 校验通过。
