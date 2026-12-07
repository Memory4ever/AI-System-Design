# Daily Research — 2025-02-01

**规范：** V3
**窗口：** 2025-01-31 ～ 2025-01-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:18:52+08:00

## 1. 结论

本窗最值得保留的三条边界：同参数或同 loss 不足以决定部署形状；分布式训练降低同步频率后仍须分别控制峰值、总传输量和等待；线性 Attention 对非线性回归的限制可由 FFN 先构造特征来改变，但不能外推到真实 LLM 的内部算法。三条已分别落到 Ch7、Ch36、Ch16。

原始 cs 日榜共 602 条（含跨列和替换），按主题筛选后保留 33 个材料家族：28 项首次公开、5 项重要修订；完成 22 项标准审阅、11 项深入审阅。3 项整合、5 项已有覆盖、25 项仅报告。o3-mini 原始 Card 的首公开日期及部分历史目录无法核定，分别隔离，不计入候选或覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [官方发布](https://openai.com/index/openai-o3-mini/)、[原卡档案](https://web.archive.org/web/20250131182131id_/https://cdn.openai.com/o3-mini-system-card.pdf)和 [API 同时通告](https://community.openai.com/t/1109387.json)定点；版本说明以 01-29 事件为起点，到 01-31 美国站日期；见 §5。 | 受阻 | o3-mini 原始 Card 的公开日期跨窗口边界，隔离。API 开放证据已落窗外。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／[Alignment Science](https://alignment.anthropic.com/)按 01-31 及两侧日期定位模型、解释性与可靠性，检索止于目标日；未取得该日合格事件。 | 已检查 | 公开博客/索引范围，不涵盖未披露变更。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 和 [Google Research](https://research.google/pubs/)目标日题材定位，回落原始日榜；本日 Google DeepMind 作者稿 Streaming DiLoCo 只计一次。用户单篇排除未访问。 | 已检查 | 无于约定范围。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及公开作者发布按 01-31 有界补检。Meta 作者参与的 EvalPlanner、DivPO 从当日日榜计，不重复认作 Release。 | 已检查 | 只覆盖恢复得到的官方目录和定点作者稿。 |
| SRC-QWEN | [博客](https://qwenlm.github.io/)目标日定点；近邻 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)（原页面 01-26）、[Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/)（原页面 01-28）皆非本窗新证据。 | 已检查 | 无于约定范围。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)转 [API 更新](https://api-docs.deepseek.com/updates/)与 [Janus](https://github.com/deepseek-ai/Janus)作者记录；[R1](https://api-docs.deepseek.com/news/news250120/) 01-20，Janus-Pro 作者记录 01-27，未把同家族的检索或第三方比较写为新版本。 | 已检查 | 无于约定范围。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)与 [MoonshotAI 作者仓库](https://github.com/MoonshotAI/Kimi-k1.5)只核前后窗口相关模型；Kimi k1.5 一月早于本窗，未取得当日合格原件。 | 已检查 | 以可恢复公开项目为限。 |
| SRC-TENCENT-HUNYUAN | 按用户授权排除整个来源，未访问官方入口或替代入口。 | 不适用 | 本次明确排除，不表示零材料。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和 [CogAgent 作者仓库](https://github.com/zai-org/CogAgent)按 01-31 查 GLM、语音及 Agent；[CogAgent-9B 公告](https://www.zhipuai.cn/zh/news/76)所连为 2024-12 快照，不计为新。 | 受阻 | 历史站根快照和当前日期查询不能恢复本窗的官方 Research 发布列表，见 §5。 |
| SRC-BYTEDANCE-SEED | [公开论文](https://seed.bytedance.com/en/public_papers)＋[UI-TARS](https://github.com/bytedance/UI-TARS)按日期查基础模型与 GUI；对应首稿早于本窗，日期切片未取到窗内同类新事件。 | 受阻 | 论文页面的档案只恢复到更晚时段，缺当窗发布目录且未取得历史等价入口，见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)查 01-31 模型、训练和推理；当前博客最近目标日的可定位档案为 2025-06-30，旧文心站根未匹配。 | 受阻 | 历史文心技术发布目录无可信同时期版本，不能用后续文章或站点日期替代，见 §5。 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo)和 [项目主页](https://mimo.xiaomi.com/)，首代公开项目/技术报告在目标窗之后。 | 不适用 | 当日品牌研究源未存在，不表示对小米其他研究做全方位检查。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)与 [作者发布](https://www.minimax.io/news/minimax-01-series-2)查 01-31；MiniMax-01（01-15）与 [Image-01](https://www.minimax.io/news/image-01)（02-28）不在窗口。 | 已检查 | 限官方的语言/多模态和系统主题。 |
| SRC-ARXIV | [原始当日日榜](https://web.archive.org/web/20250131124105id_/https://arxiv.org/list/cs/new) New 288／Cross 67／Replacement 247 都显示至尾；主线相关标题补检后以精确版本核实候选和受影响修订；[主题、日榜位置和排除记录](../_sources/daily-20250201/DISCOVERY.md)。 | 已检查 | 602 是全页原始量，不是逐项审阅量；不声称全球首公开或全学科召回。 |
| SRC-OPENREVIEW | 仅对当日榜命中的作者原文及必要版本检查是否有同核心早稿/会议纠错线索；不打开用户排除材料。截至本次主题扫描未出现需另开会议批次的事件。 | 未触发 | 不将会议收录日期补写为首公开。 |

其余按需来源未触发：本窗候选已有精确作者论文／公告，没有独立系统 release、协议或会评触发。未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Shared DIFF Transformer](https://arxiv.org/html/2501.17900v1) | 2025-01-31 | 共享差分注意力 Q/K 的基矩阵，保留分支低秩增量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Think Smarter not Harder: Adaptive Reasoning with Inference Aware Optimization](https://arxiv.org/html/2501.17974v1) | 2025-01-31 | 在后训练中学会把更多推理花在难例，而不是统一延长答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [InnerThoughts: Disentangling Representations and Predictions in Large Language Models](https://arxiv.org/html/2501.17994v1) | 2025-01-31 | 冻结底模后用跨层读出分开测表示可读与最终标签可读；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SAeUron: Interpretable Concept Unlearning in Diffusion Models with Sparse Autoencoders](https://arxiv.org/html/2501.18052v1) | 2025-01-31 | 将扩散生成的活性干预与权重永久遗忘分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LLMs can see and hear without any training](https://arxiv.org/html/2501.18096v1) | 2025-01-31 | 对比冻结评分器迭代搜索与训练新多模态模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning to Plan & Reason for Evaluation with Thinking-LLM-as-a-Judge](https://arxiv.org/html/2501.18099v1) | 2025-01-31 | 评价计划与执行分解后分别学习偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Panacea: Mitigating Harmful Fine-tuning for Large Language Models via Post-fine-tuning Perturbation](https://arxiv.org/html/2501.18100v1) | 2025-01-31 | 微调前的防护不能替代微调后的质量/安全复核；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md#从数据批准到产物发布安全资格不能沿转换自动继承) |
| [Diverse Preference Optimization](https://arxiv.org/html/2501.18101v1) | 2025-01-31 | 把生成分布多样性纳入偏好对选择，而非仅看获胜率；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Scaling Inference-Efficient Language Models](https://arxiv.org/html/2501.18107v1) | 2025-01-31 | 部署时延约束、模型形状与任务质量联选；3 + 2 + 2 = 7 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [章节](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择) |
| [Mixed-Precision Graph Neural Quantization for Low Bit Large Language Models](https://arxiv.org/html/2501.18154v1) | 2025-01-31 | 在低位宽 PTQ 中按依赖关系分配每列位宽；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [In-Context Learning of Polynomial Kernel Regression in Transformers with GLU Layers](https://arxiv.org/html/2501.18187v1) | 2025-01-31 | 双线性 GLU 特征提升与线性注意力更新两者分工；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-FFN` [章节](../../../../books/part-02-model/16-feed-forward-mlp.md#相同预算也不等于相同训练行为) |
| [Statistical multi-metric evaluation and visualization of LLM system predictive performance](https://arxiv.org/html/2501.18243v1) | 2025-01-31 | 同题多指标先配对聚合，跨数据集再合并检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How to Select Datapoints for Efficient Human Evaluation of NLG Models?](https://arxiv.org/pdf/2501.18251v1) | 2025-01-31 | 先选能区分模型且可负担标注的样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Unified Perspective on the Dynamics of Deep Transformers](https://arxiv.org/html/2501.18322v1) | 2025-01-31 | 图区分注意力连续模型的有界支持适定性和高斯初值边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RbFT: Robust Fine-tuning for Retrieval-Augmented Generation against Retrieval Defects](https://arxiv.org/html/2501.18365v1) | 2025-01-31 | 检索可靠性不足时把缺陷检测及证据抽取变成生成侧训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CLoQ: Enhancing Fine-Tuning of Quantized LLMs via Calibrated LoRA Initialization](https://arxiv.org/html/2501.18475v1) | 2025-01-31 | 用校准激活而非仅权重误差初始化量化 LoRA；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GuardReasoner: Towards Reasoning-based LLM Safeguards](https://arxiv.org/html/2501.18492v1) | 2025-01-31 | 对防御模型的过程监督和困难例偏好分别做消融；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [WILDCHAT-50M: A Deep Dive Into the Role of Synthetic Data in Post-Training](https://arxiv.org/html/2501.18511v1) | 2025-01-31 | 利用相同 prompt 测 teacher 选择与样本规模作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Streaming DiLoCo with overlapping communication: Towards a Distributed Free Lunch](https://arxiv.org/html/2501.18512v1) | 2025-01-31 | 把跨地域训练的同步峰值、通信位数与阻塞分别处理；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [章节](../../../../books/part-04-training-system/36-distributed-training.md#跨地域电力约束会把全局同步改成层级且有陈旧度的聚合) |
| [Differentially Private Steering for Large Language Model Alignment](https://arxiv.org/html/2501.18532v1) | 2025-01-31 | 私有示例构建 steering 向量要有单独隐私边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rethinking Bottlenecks in Safety Fine-Tuning of Vision Language Models](https://arxiv.org/html/2501.18533v1) | 2025-01-31 | 联合多图防护要联合验识别、拒答与有用性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Can we Retrieve Everything All at Once? ARM: An Alignment-Oriented LLM-based Retrieval Method](https://arxiv.org/html/2501.18539v1) | 2025-01-31 | 检索候选按数据对象关系合并，而不是仅逐轮补问；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SAM2Act: Integrating Visual Foundation Model with A Memory Architecture for Robotic Manipulation](https://arxiv.org/html/2501.18564v1) | 2025-01-31 | 同一观测需不同动作时，用历史状态检验并训练记忆模块；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [R.I.P.: Better Models by Survival of the Fittest Prompts](https://arxiv.org/html/2501.18578v1) | 2025-01-31 | 同时考虑被拒绝回答质量和偏好差，切分提示筛选与偏好学习；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Thoughts Are All Over the Place: On the Underthinking of o1-Like LLMs](https://arxiv.org/html/2501.18585v1) | 2025-01-31 | 推理预算长短之外，另检验单条路径过早放弃；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiffusionRenderer: Neural Inverse and Forward Rendering with Video Diffusion Models](https://arxiv.org/html/2501.18590v1) | 2025-01-31 | 将可编辑几何/材质属性作为逆向和正向视频生成之间的接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Diffusion Autoencoders are Scalable Image Tokenizers](https://arxiv.org/html/2501.18593v1) | 2025-01-31 | 使用单一去噪目标训练连续视觉压缩并下游验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://arxiv.org/html/2501.18596v1) | 2025-01-31 | 用共享层权重加低秩差异取代直接删掉中间变换；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Locret: Enhancing Eviction in Long-Context LLM Inference with Trained Retaining Heads on Consumer-Grade Devices](https://arxiv.org/html/2410.01805v2) | 2025-01-31 | 重要修订 `2410.01805v2`：新增依赖将来已知 query 的缓存选择分支；不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么) |
| [Zeroth-Order Adaptive Neuron Alignment Based Pruning without Re-Training](https://arxiv.org/html/2411.07066v3) | 2025-01-31 | 重要修订 `2411.07066v3`：新增剪枝校准域/样本规模的敏感性对照；不重复评分 | 深入完成 | 仅报告 |
| [More Expressive Attention with Negative Weights](https://arxiv.org/html/2411.07176v3) | 2025-01-31 | 重要修订 `2411.07176v3`：补齐带符号归一化的实现成本与收敛边界；不重复评分 | 深入完成 | 仅报告 |
| [Sparse Autoencoders Trained on the Same Data Learn Different Features](https://arxiv.org/html/2501.16615v2) | 2025-01-31 | 重要修订 `2501.16615v2`：把跨种子可配对性与单个 feature 的解释性分开；不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#可解释标签不是-feature-identity) |
| [Critique Fine-Tuning: Learning to Critique is More Effective than Learning to Imitate](https://arxiv.org/html/2501.17703v2) | 2025-01-31 | 重要修订 `2501.17703v2`：新增与 RL 的对照、批评质量消融和自批评反证；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-SFT` [章节](../../../../books/part-04-training-system/29-sft.md) |

## 4. 证据与知识整合

证据定位按相应精确版本的节、图表记录。标准审阅止于能支持或收窄该比较的段落；修订只采用变化部分。除明确给出的实验条件外，未报告的推理精度、并发、硬件或服务 SLO 为 `Not Disclosed` 或不适用（理论界、离线指标不替代系统指标）。未运行这些实现或复现实验。仅报告项保留可验证的局部比较，不把实验装置／排名或未验证的部署迁移当作长期结论；惟有三项有明确独立的新增 Books 论点。

### [Shared DIFF Transformer](https://arxiv.org/html/2501.17900v1)

§2.2–2.4 和 §3/Tables 1、6：两分支仍产生独立 softmax 与差分权重，Q/K 共享底矩阵再加低秩更新，少的是投影自由度/参数，不等于少算一次注意力。约 1.4B/3B 的语言建模、检索、ICL 对照及共享/秩消融仅支持所测模型和配置；不据此承诺通用降噪或较低设备时延。

### [Think Smarter not Harder: Adaptive Reasoning with Inference Aware Optimization](https://arxiv.org/html/2501.17974v1)

§§2–3、5–6：将短/长输出分组并受总体推理预算约束，以加权迭代 SFT 投影受限解，不是部署时的实时 RL。Llama 3.1 8B/MATH500 的 token 预算及同预算投票曲线支持条件性分配；数据与有效验证受数学域限制，平均预算不保证逐请求成本或线上 SLO。

### [InnerThoughts: Disentangling Representations and Predictions in Large Language Models](https://arxiv.org/html/2501.17994v1)

§§3–4/Tables 2–3、§§5.2、6：固定 LLM 的最后位置，学习跨层 hidden-state 分类器并与 logits 校准、最后层 probe、SFT 等对照；结果支持多选标签可以从跨层表示解码，需额外监督、导出层状态和分类器。它不证明答案可由原模型自然生成，也不证明某层储存独立因果知识。

### [SAeUron: Interpretable Concept Unlearning in Diffusion Models with Sparse Autoencoders](https://arxiv.org/html/2501.18052v1)

§§4、5.3/Table 1、7：冻结生成器上训练 SAE，用去噪时的激活干预测试目标风格/对象及保留质量。UnlearnCanvas 五 seed 和分类器指标支持干预生效时可抑制输出；对照部分来自已有基准，须支付激活存储、SAE 训练和逐步推理开销；停用干预不会改变原权重，不能把行为抑制当永久遗忘或安全保证。

### [LLMs can see and hear without any training](https://arxiv.org/html/2501.18096v1)

§§3、4.1–4.4、4.7、5：文本 LLM 生成候选，由已训练好的相应模态评分器打分，再将分数回馈给下一轮；在 caption 与辅助生成评估中，使用同一框架。training-free 只指不新增任务训练，不是 LLM 自身获得视觉/音频编码；候选多样性与评分器失配会限制结果，迭代增加调用与时延。

### [Learning to Plan & Reason for Evaluation with Thinking-LLM-as-a-Judge](https://arxiv.org/html/2501.18099v1)

§§2.2–2.3、3.2、4/Tables 2、6：先生成任务专属评价计划，再执行并裁决，用合成偏好迭代训练；RewardBench 等及计划/执行消融支持测得分布上两部分均有用。不是每条理由都由人校验，合成计划可能继承裁决标签和模型偏差；增加步骤也增加推理成本，基准分数不代表评价过程正确。

### [Panacea: Mitigating Harmful Fine-tuning for Large Language Models via Post-fine-tuning Perturbation](https://arxiv.org/html/2501.18100v1)

§§3–5/Tables 1–3：在受控后训练条件下，论文报告微调前防护的保持不足；微调后防御性参数修正比无修正或随机变更提供更好的安全/任务指标组合。对照含 Llama2-7B、Gemma2-9B、Qwen2-7B 的有限任务；仍须对每份导出权重做独立回归，不提供跨模型、跨部署或持续安全保证。只采用防御效果与限制。Ch72 已区分数据批准与实际产物的独立行为回归、质量与回退；单方法的局部恢复不改变准入条件。

### [Diverse Preference Optimization](https://arxiv.org/html/2501.18101v1)

§§2–3、4/Tables 1–3：针对同 prompt 的多样候选，选取稀有而高质量的优选与常见而低质量的负例进行在线训练。Persona 和故事的受限对照支持多样性与评分可同时改善；度量由属性计数或模型/标注评价决定，候选生成与打分付费，不能推出客观任务质量、真实性或任意温度下的优势。

### [Scaling Inference-Efficient Language Models](https://arxiv.org/html/2501.18107v1)

§§2.2–2.3/Fig. 6、3.1–3.2/Table 1、4.2/Table 2、6：联合拟合 N、训练 tokens 与宽深形状，再用实测延迟筛选候选，留出下游任务决定同 loss 形状是否可替换。63 个拟合/评估点在小模型区间，约 1B 的 Morph 用同 30B tokens 形状变体外检；作者实验单 40GB A100、HF generate、batch 1、128/256 tokens；部署精度和生产 SLO 不由此得出。与其他架构比较还有数据/后训练差异；不采正文与图表未彼此印证的倍率。已加入 Ch7 的训练配置和部署计算合选段。

### [Mixed-Precision Graph Neural Quantization for Low Bit Large Language Models](https://arxiv.org/html/2501.18154v1)

§§III-B/C、IV/Table I：用二阶统计的列依赖构图，GNN 给分组分配混合位宽。WikiText2/C4 上的 LLaMA 系列困惑度是可复用的离线选择证据；须保留 Hessian/校准开销，混合位宽编码与运行时 kernel 是否更快未独立测得，不把低 bit 数当吞吐。

### [In-Context Learning of Polynomial Kernel Regression in Transformers with GLU Layers](https://arxiv.org/html/2501.18187v1)

§§2、3.1–3.2/Prop. 1、Thm. 2、§§4.1–4.3/Thm. 3：给定回归输入/标签模型，线性注意力只堆层也受线性估计误差限制；双线性分支在每个 token 造显式二次项，再由注意力实现特征空间里一步预条件梯度更新。单块需要容纳二次项的宽度，堆更深的分块能以串行计算和条件性替代；上下文不足仍不等价于适用的大尺度统计。不是普通 SwiGLU 真实语言任务或推理更新权重的证据。已写至 Ch16 gated FFN 函数空间段。

### [Statistical multi-metric evaluation and visualization of LLM system predictive performance](https://arxiv.org/html/2501.18243v1)

§§2.2、4、6、7.2–7.4/Table 2：在同一语言数据集上先按共同题目标准化和聚合三项指标，跨语言集合不强行伪配对。CrossCodeEval 的模型排序与简单全局平均不同，但这是一个已有评测数据的示例；相关性、选择权重及多重检验是统计条件，显著差异不会替代最小有意义收益或扩大到其他测试。

### [How to Select Datapoints for Efficient Human Evaluation of NLG Models?](https://arxiv.org/pdf/2501.18251v1)

§§2–4、5.2–5.5、6：用分数分散、输出多样性、IRT 或由模型输出蒸馏到输入的 selector 避免随机抽样浪费比较预算。WMT 和摘要的模拟标注成本/实测标签重用显示部分条件下用更少样本重建排名；自动代理质量、目标模型与难例分布影响收益，不能当成随机总体估计或普遍减半保证。

### [A Unified Perspective on the Dynamics of Deep Transformers](https://arxiv.org/html/2501.18322v1)

§§2–3 将 token 视为经验分布，通过 Wasserstein 固定点在紧支撑设置下处理不同类型，因果 mask 需保留条件结构；§4 对正定高斯与相应注意力变体得到有限时间均值、协方差与聚集分析。连续深度、初值和算子是前提；不据此选真实 LLM 的层数、预言 collapse 或推出任何 benchmark 变化。

### [RbFT: Robust Fine-tuning for Retrieval-Augmented Generation against Retrieval Defects](https://arxiv.org/html/2501.18365v1)

§§3.2、4、5、6/Tables 1–3：以受控题目/检索缺陷生成两类监督；clean、normal、hard 分开对照，两任务消融和生成耗时支持有限收益；模拟误检、数据集覆盖、同一模型设定限制外推。须独立验真实检索的来源、冲突、代价和误拒，不把防御微调当作可信来源证明。

### [CLoQ: Enhancing Fine-Tuning of Quantized LLMs via Calibrated LoRA Initialization](https://arxiv.org/html/2501.18475v1)

§§3–4/Tables 2–4：固定量化基底后以校准样本的层输出差为目标闭式计算低秩初始化，保留后续微调。Llama2/Llama3 的语言建模、算术/常识对照改善集中在较低位宽；少量校准激活的代表性与任务迁移未得到保证，离线初始化收益不是量化 kernel 提速。

### [GuardReasoner: Towards Reasoning-based LLM Safeguards](https://arxiv.org/html/2501.18492v1)

§§3.1–3.3、4.1–4.3/Tables 2–3：按输入、回复及拒绝检测分开评价，训练的过程监督和后续偏好在消融中贡献不同；仅混合已有标签数据没有提供同样增益。对同样本规模的成本比较显示推理增加，大模型更强或更低风险不由 benchmark F1 保证；阈值、误拦及延迟需另验。仅采用防护边界，不记录攻防实例或重现。Ch72 已按 sensor 的目标、policy 和成本限制防护判别权；本项仅报告，因为该组过程监督的离线对照未验证对实际 effect 边界的新保护。

### [WILDCHAT-50M: A Deep Dive Into the Role of Synthetic Data in Post-Training](https://arxiv.org/html/2501.18511v1)

§§3.1–3.3/Tables 2–4、5：共同提示上换生成模型，同基座分别比较固定样本规模、截断和混合；教师来源变化对 SFT 学生有独立信号，来源增多不保证优于单一强来源。RE-WILD/Tulu 混合差异仍有多个混杂因素，不能把 40% 样本数归为等 token 或等训练算力；LLM judge 偏好可被风格继承，不证明事实能力更强。

### [Streaming DiLoCo with overlapping communication: Towards a Distributed Free Lunch](https://arxiv.org/html/2501.18512v1)

§§2.2–2.5/Alg. 2、§3.1/Figs. 3–4、§3.2/Table 1、§3.3：完整内层训练，按固定时钟轮换片段作外层同步；传输期间内层继续，边界仍可能等待，收回后按旧基点应用外层更新再与当前片段混合；低精度发出、FP32 累加不是训练全低精度。C4 小模型至 1B、个别 4B 对照和 1B Dolma 过训练支持局部质量保持；100B 利用率和带宽场景为模拟或估计。要结算外层状态、等待/偏置、通信失败、回退和恢复语义，不批准任意 WAN 上无损或收敛。已整合到 Ch36。

### [Differentially Private Steering for Large Language Model Alignment](https://arxiv.org/html/2501.18532v1)

§§3–5：对用于推理时干预的私有示例设明邻接数据和隐私预算，合成/裁剪及加噪处理的是 steering 表示，不是整个底模训练过程。多个 0.5B–7B 模型的真假判断、通用质量与隐私效用曲线仅覆盖给定设置；重复发布、各层和多个私有通道要重新核预算，不记录攻击流程。

### [Rethinking Bottlenecks in Safety Fine-Tuning of Vision Language Models](https://arxiv.org/html/2501.18533v1)

§§2、3、4/Tables 1–3：单文本/图像安全微调的对照不能自动覆盖跨图判断；定点多图监督后，按 VLM、评估器和不同良恶切片报告变化。部分子集的安全改善/一般能力表现不能替换线上的误拦、跨模型视觉质量或对未知分布保证；不采具体攻击样例或训练可复用载荷。Ch72 的正文已要求单独测定多图/多轮联合表达，并规定安全、正常效用与权限不互相继承；此处所增是特定训练材料和评分表。

### [Can we Retrieve Everything All at Once? ARM: An Alignment-Oriented LLM-based Retrieval Method](https://arxiv.org/html/2501.18539v1)

§§3.1–3.3、4.2–4.6/Figs. 2–3：信息对齐、结构对齐与聚合逐项加入，区别仅做 query decomposition 的检索。BIRD 与 OTT-QA 的 recall、执行正确率/F1 各自证明所测关系丰富语料上的收益；维护关系索引仍付成本，且对松散文档、错误链接或权限隔离不可照搬。

### [SAM2Act: Integrating Visual Foundation Model with A Memory Architecture for Robotic Manipulation](https://arxiv.org/html/2501.18564v1)

§§3–5.4：MemoryBench 故意设计相同观察、不同先前动作导致不同正确后续的任务；SAM2Act+ 与无记忆或简记忆对照说明所测操作需历史。RLBench、Colosseum（外观/环境扰动）与 MemoryBench（历史消歧）须分开，模拟性能不说明实际机器人可靠、时序安全或真实物理泛化。

### [R.I.P.: Better Models by Survival of the Fittest Prompts](https://arxiv.org/html/2501.18578v1)

§§3–6/Tables 2、4–5：在 WildChat、HelpSteer2 和自生成提示上，将拒答侧质量、偏好差与回答长度等选择条件用于构造数据；同一模型/奖励方案下与过滤基线对照支持可能减少无效提示。仍会改变任务难度/分布且引入筛选与采样费，多个 LLM judge 分数不能证明普遍数据可删比例。

### [Thoughts Are All Over the Place: On the Underthinking of o1-Like LLMs](https://arxiv.org/html/2501.18585v1)

§§2.2–2.3、3.1–3.2：用模型裁判标记阶段和可能正确路径，DeepSeek-R1 蒸馏模型上的错误相关性非因果；单独在 QwQ-32B-Preview 上用开关式解码对照，有有限数学测试改善。任务、路径自动判断、样本及 token 成本不能和别的商业模型相比；不是更长/更少切换必然有用。

### [DiffusionRenderer: Neural Inverse and Forward Rendering with Video Diffusion Models](https://arxiv.org/html/2501.18590v1)

§§4.1–4.4、5.2–5.4、6：逆向模型从视频估计 G-buffer，正向模型由属性和环境照明条件生成；维护显式接口使分项编辑和评测可能。训练集含合成与估计真实属性，离线 Stable Video Diffusion 与受控 relighting/材质评价不能证明真实光线一致、持续世界状态、物理因果或在线时延。

### [Diffusion Autoencoders are Scalable Image Tokenizers](https://arxiv.org/html/2501.18593v1)

§§4、5.1–5.3/Table 1/Figs. 3–4：用 Flow Matching 的 L2 目标共同训练 encoder 与扩散解码器；保持 encoder 加大 decoder 时，ImageNet 的人评在 XL 才明显支持替代复合损失，单目标模型 rFID 并未一起胜出；下游生成另评不同目标及噪声设置。逐步解码、训练规模和指标不同，不能宣称所有质量或推理成本同时改善。

### [DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://arxiv.org/html/2501.18596v1)

§§3.2–3.3、4/Tables 2–4、5：渐进替换后训练差分矩阵，在 Phi/Llama 知识和推理上与剪层基线对照；参数省不等于算子少，原文侧重本地存储并明确未优化推断延迟。恢复效果依赖训练数据、rank、选层与增量计算/带宽，不以参数缩减保证真实运行时。

### [Locret: Enhancing Eviction in Long-Context LLM Inference with Trained Retaining Heads on Consumer-Grade Devices](https://arxiv.org/html/2410.01805v2)

v2 对 v1 的增量以 §4.4/Table 3、App. D 的 Locret-Q 为准：为使淘汰前看见目标，Locret-Q 将已知的 query 放到上下文开头（即使原任务把 query 放在最后），query-driven 分支与原预填充静态保留不要混合。在 RULER 128K 同组看质量、prefill、decode；补充 §4.3 的单 4090 R.PassKey 不能证明聊天或超长在线稳定。只保留局部边界，不把该分支当作普遍淘汰新规。Ch45 已区分当前 query 已知的单次读取与未来 query 未知时不可逆淘汰，并给出延后淘汰或保留可恢复副本的失败处理；本窗 RULER 补例不另改章。

### [Zeroth-Order Adaptive Neuron Alignment Based Pruning without Re-Training](https://arxiv.org/html/2411.07066v3)

§5.3/Table 8 从 v2 的 seed 变化补到 calibration source 和样本规模。多种模型 PPL 在所测变更中较稳定，但 OPT-6.7B 的扰动明显更大；免重训不免校准/分层分配，部署模型/输入有变要先重校准。所测是 pruning/calibration 质量与求配置成本，不是稀疏矩阵的端到端加速。Ch49 已要求随模型/负载变化先重校准，再用真实 kernel 验收；本项仅报告，因为 OPT 的具体局部敏感性不赋予新的执行语义。

### [More Expressive Attention with Negative Weights](https://arxiv.org/html/2411.07176v3)

v3 新增 §2.3/App. A 的等价实现分析与 §3 解释材料：负权重按绝对量归一，不能沿用正权重概率口径；符号处理额外工作，且全层替换试验早期收敛更慢（§5.1/Table 4）；首末保留普通 softmax 的结果不是端到端内核更快或训练稳健。Ch14 的带符号聚合已经区分非负概率解释、归一稳定性与执行开销；新增实现与早期收敛是这一算子的受限数据，因此不另占长期论点。

### [Sparse Autoencoders Trained on the Same Data Learn Different Features](https://arxiv.org/html/2501.16615v2)

v2 §4/Fig. 2、§5/Fig. 6 新增同模型/同数据顺序的多种子数量趋势及 orphan feature 文本解释打分。有未配对的 feature 仍可能被解释，配对越多的组平均更易解释；小规模拟合的长程趋势、Hungarian 匹配阈值和解释器评分不意味着全模型唯一真实字典。独立对照支持区分匹配稳定和可解释，不宣布因果或固定幂律。Ch5 已明确可读标签、feature identity 和独立干预为不同证据；新解释打分只增加该边界的局部反例。

### [Critique Fine-Tuning: Learning to Critique is More Effective than Learning to Imitate](https://arxiv.org/html/2501.17703v2)

v2 新增 §3.4–3.5/Tables 5–8、§4/Table 9 等；同基座下批评序列监督与部分 RL 结果持平，不代表训练 token/rollout 等预算；老师批评错误会改变改进，推理自批评在所测任务可反而退步。训练的监督目标、批评者质量、推理反馈是三件事，不能用扩充后任务平均决定把在线验证当默认。Ch29 已区分训练外部反馈与部署自评，并要求自评未校准或预算不足时保留无自评路径；此消融没有等计算预算的替换 RL 结论。

## 5. 缺口与下一步

- **本窗终态保留（日期）**：[o3-mini System Card 原始 PDF](https://web.archive.org/web/20250131182131id_/https://cdn.openai.com/o3-mini-system-card.pdf)封面写 January 31，原件创建元数据与 last-modified 都在本窗，已知公开档案最晚见证却落在北京时间 02-01；不能由文件存在推出对外可访问。当前官网[入口](https://openai.com/index/o3-mini-system-card/)所连是 Feb 10 版，不能替代 Jan 31 原版首公开。只有取得可定日的同期官方公开发布、在 01-31 截止前的真实成功公开快照，或明确在界后才公开的原始记录，才定点重开本卡。此项不支持本窗正面证据、Books 或安全保证；[原始字段与停止位置](../_sources/daily-20250201/DISCOVERY.md#openai-发布与卡片分开定日)。
- **本窗终态保留（官方目录）**：智谱 GLM/Agent、字节 Seed 基础模型与百度 ERNIE 的研究发布入口只恢复到更晚档案或不含技术目录的同时期站根；当前官方目录、定点已知项目和原始 arXiv 能核具名材料，不能证明发布层完整。要重开仅需其一：覆盖 01-31 的原站或同属机构的带有效日期/分页的研究目录、官方公告流/RSS，或具体窗口内的原始作者公告／release；只恢复命中该源和日窗的一项，不重跑其它已查源。这些目录不作覆盖通过或零命中，也不支撑任何 Books 或正面结论。[Availability 止点](../_sources/daily-20250201/DISCOVERY.md#官方来源定点与停止位置)。
- **窗外、不阻塞**：[模型上线公告](https://openai.com/index/openai-o3-mini/) US 日期 01-31，公开 rollout 的同时记录在北京时间 02-01，交由 2025-02-02 Daily 定点检查。不能用较早预告替代开放，也不以发布日期反推原版卡片的公开时刻；不将不同 scaffold、evaluation protocol 或后修订 PDF 的结果合并进本窗。
- **窗外、不阻塞**：SANA 1.5 [作者公开仓库的早稿提交](https://github.com/NVlabs/Sana/commit/d7825c47073db80e667a37884ed7789045262563)在北京时间 01-30，当时发布了可读技术报告，且 [归档页面](https://web.archive.org/web/20250130153925id_/https://github.com/NVlabs/Sana)在本窗开始前已展示该 PDF。原 arXiv v1 是同一材料的后续公示，不算本窗首公开。独立复核者持续按 2025-01-31 Daily 定点交接，不扩张本窗。
当前无剩余可执行工作。上述终态保留项不用于正面证据、Books 或无遗漏断言；只有对应原件到达才定点重开。

## 6. 复核

复核者：`/root`（独立于日报作者 `/root/feb01_author`）。
结论：通过

复算 1 月 31 日原榜快照摘要并查 33 个候选 ID 与事件段；按四批题摘和具名修订对读具体机制、实验边界与处置。抽查了领域预测、类比、无匹配预算评测、SST 的选择偏差、安全防御边界和只改文字的修订等排除层，不声称逐项深读全榜。将 SANA 1.5 的已公开作者 PDF 与后续上榜稿核为同核心；罗列窗口内 API 开放或文件元数据均不能给 o3-mini 原始卡片定首公开日。复核时落实可读的精确 PDF、Locret-Q 的 query 前置条件与机构目录覆盖缺口，未将后出版本或独立源失败写成当日零结果。Ch7、Ch16、Ch36 都由未写入书稿的作者对读精确原件、实际段落及章内交接，通过写后检查。

机器校验：V3、相对链接及标题锚、Markdown 和变更空白检查通过；机器检查不能替代独立语义复核。
