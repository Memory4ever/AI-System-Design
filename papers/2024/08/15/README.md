# Daily Research — 2024-08-15

**规范：** V3
**窗口：** 2024-08-14 ～ 2024-08-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:31:00+08:00

## 1. 结论

本窗最可迁移的两个对照来自训练与路由。LongWriter 区分「上下文能放下多少」和「训练后愿意完整写多长」；RMoE 区分「跨层共享参数」和「同一 token 的路由依据沿深度传递」。两个差额分别写入 Ch29 和 Ch21，并完成独立写后复核。本窗按主题筛选后有 35 个经证据审阅的材料家族，其中 25 个首次正文、10 个重要修订，合计标准 22、深入 13；arXiv 原榜计数不是候选数。另隔离 EvalPerf 的首次公开日和一项机构公告日期等外部缺口。

## 2. 来源覆盖

查询、停止边界、原榜三段计数与日期证据见[当日发现记录](../_sources/daily-20240815/DISCOVERY.md)。未扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 08-06～20，检查模型、训练与评价。 | 已检查 | 08-14 博物馆应用不入选，SWE-bench Verified 为前一自然日。 |
| SRC-ANTHROPIC | [Newsroom](https://www.anthropic.com/news?subjects=alignment) 模型和缓存；缓存 beta 对 [SDK v0.34.0 PyPI](https://pypi.org/pypi/anthropic/0.34.0/json)。 | 受阻 | SDK 工件为北京时间 08-15；目前迁移的公告年份与历史索引不一致，缺首发公开日。 |
| SRC-GOOGLE-AI | [DeepMind Blog](https://deepmind.google/blog/page/9/)、[Google Research 8 月目录](https://research.google/blog/2024/08/)、原榜、Imagen 3 v1 和 [NewsPaLM 作者目录](https://research.google/pubs/introducing-the-newspalm-mbr-and-qe-dataset-llm-generated-high-quality-parallel-data-outperforms-traditional-web-crawled-data/)。 | 已检查 | 五月的产品预览不是本窗技术报告，NewsPaLM 后续会议记录不移早稿日期。 |
| SRC-META-AI | [FAIR Publications 第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13) 的相邻日期切片、[AI Engineering](https://engineering.fb.com/category/ai-research/page/3/)模型系统。 | 已检查 | 只覆盖可见条目和本窗主线，不代表站内全部历史。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)核 08-08、09、29 前后发布。 | 已检查 | 邻近 Qwen2-Math、Audio 与 VL 均在窗外。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/zh-cn/updates/) 08-02 到 09-05，[作者项目](https://github.com/deepseek-ai)相关模型/服务。 | 已检查 | 08-02 硬盘缓存与 09-05 V2.5 不重报。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 07-31 至 08-28 加[作者仓](https://github.com/MoonshotAI)，长上下文与服务。 | 已检查 | 不以当前日志证明所有旧研究目录均在。 |
| SRC-TENCENT-HUNYUAN | 用户暂停官方入口和不可分割材料。 | 受阻 | 未扫，按授权边界隔离。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4](https://github.com/zai-org/GLM-4)、[LongWriter](https://github.com/THUDM/LongWriter)具名正文/工件核对。 | 受阻 | LongWriter v1 可确认；08-14 研究全截面未恢复。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)英 0/20/40 和中文对应，[博客](https://seed.bytedance.com/en/research)英 0/20、中 0/20/40。 | 受阻 | 英论文目录部分可查，旧技术博客和缺页未恢复。 |
| SRC-BAIDU-ERNIE | [研究 Blog](https://ernie.baidu.com/blog/zh/)及[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024-08 训练/模型/服务。 | 受阻 | 当日技术归档未恢复；服务日志不能替代。 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo)首次发布在 2025 年。 | 不适用 | 未成为 2024 历史入口。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI)，限当日模型和系统。 | 受阻 | 当日技术目录未恢复。 |
| SRC-ARXIV | [08-14 CS 原榜](https://web.archive.org/web/20240814130045id_/https://arxiv.org/list/cs/new) 三段 297 New / 45 Cross / 221 Replacement，只核 12 类中相关主题。 | 已检查 | 原榜齐，不把原始命中作逐条审阅或全部网上首发。 |
| SRC-OPENREVIEW | 仅因 EvalPerf 的 [COLM 作者回链](https://openreview.net/forum?id=IBCBMeAhmC)定点检查该论文公开归属，不扫会议；未访问暂停项。 | 受阻 | 确认 arXiv 公告日，但缺可能更早公开的会议版本及其日期；见 §5。 |
| 表外：[xAI](https://x.ai/news/grok-2) | 具名 Grok-2 Beta 发版原公告，检查披露内容。 | 已检查 | 页面比较模型与宣布 beta，未给可归因的训练或部署设计增量；无需以日期歧义建候选。 |

## 3. 候选与判断

均为北京时间公开日期，不用 arXiv 稿面的提交日。首次事件与重要修订各按唯一材料家族列出；正式出版、同期模型工件与历史正文分别记账。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UniT: Unified Tactile Representation for Robot Learning](https://arxiv.org/html/2408.06481v1) | 2024-08-14 | 冻结触觉编码器跨任务复用，区分表示迁移和策略适配；2+1+2=5 | 标准完成 | 仅报告：局限于已校验视触觉装备与任务 |
| [TacSL: A Library for Visuotactile Sensor Simulation and Learning](https://arxiv.org/html/2408.06506v1) | 2024-08-14 | 并行合成接触观测，训练可用特权、执行只读可用传感；2+2+2=6 | 标准完成 | 仅报告：限定于原接触模型与装置 |
| [Does Liking Yellow Imply Driving a School Bus? Semantic Leakage in Language Models](https://arxiv.org/html/2408.06518v1) | 2024-08-14 | 控制短语配对与人评揭示无关语义会偏移生成；2+2+2=6 | 标准完成 | 仅报告：评价样本与 proxy 不给一般隐私或机制保证 |
| [Hierarchical in-Context Reinforcement Learning with Hindsight Modular Reflections for Planning](https://arxiv.org/html/2408.06520v1) | 2024-08-14 | 以局部达成子目标为反馈边界，缩短反思范围；2+1+2=5 | 标准完成 | 仅报告：仅支持重试环境中的流程选择 |
| [Introducing the NewsPaLM MBR and QE Dataset: LLM-Generated High-Quality Parallel Data Outperforms Traditional Web-Crawled Data](https://arxiv.org/html/2408.06537v1) | 2024-08-14 | 合成长段监督是否对齐段落级测试，以及重排序放在哪个训练阶段；2+2+2=6 | 标准完成 | 仅报告：双语翻译对照不建立通用数据比例 |
| [AquilaMoE: Efficient Training for MoE Models with Scale-Up and Scale-Out Strategies](https://arxiv.org/html/2408.06567v1) | 2024-08-14 | 先验证 dense 宽深扩展的权重迁移，再复用 dense 专家初始化；2+2+2=6 | 标准完成 | 仅报告：已给迁移对照，不够支撑总训练费用结论 |
| [Social Debiasing for Fair Multi-modal LLMs](https://arxiv.org/html/2408.06569v1) | 2024-08-14 | 在反事实多模态数据上拆采样与损失调整，显示偏差指标与能力不同轴；2+1+2=5 | 标准完成 | 仅报告：合成人口与分组指标不支持真实分布结论 |
| [CROME: Cross-Modal Adapters for Efficient Multimodal LLM](https://arxiv.org/html/2408.06610v1) | 2024-08-14 | 把视觉—语言交互提前到冻结 LLM 前的可训练 adapter；2+2+2=6 | 标准完成 | 仅报告：训练/分辨率异质，不作为通用替换依据 |
| [Towards Robust and Cost-Efficient Knowledge Unlearning for Large Language Models](https://arxiv.org/html/2408.06621v1) | 2024-08-14 | 把无界梯度上升改成受限目标，再按 forget 样本加权初始化 LoRA；2+2+2=6 | 标准完成 | 仅报告：只证所测遗忘代理，非删除或隐私保证 |
| [BMX: Entropy-weighted Similarity and Semantic-enhanced Lexical Search](https://arxiv.org/html/2408.06643v1) | 2024-08-14 | 词法检索增加查询熵和匹配归一，用长文测试与 dense 对照；2+1+2=5 | 标准完成 | 仅报告：仅支持因 workload 重测检索基线 |
| [Hybrid SD: Edge-Cloud Collaborative Inference for Stable Diffusion Models](https://arxiv.org/html/2408.06646v1) | 2024-08-14 | 在去噪时间轴按阶段分配大小模型，传 latent 而非每步交互；2+2+2=6 | 标准完成 | 仅报告：缺边缘全链路 SLO 的可比实测 |
| [Amuro & Char: Analyzing the Relationship between Pre-Training and Fine-Tuning of Large Language Models](https://arxiv.org/html/2408.06663v1) | 2024-08-14 | 同家族多个预训练 checkpoint 做下游适配，避免用裸模型的单点结果否定转移；2+2+2=6 | 标准完成 | 仅报告：单主模型家族，反例限原任务和模板 |
| [Response Wide Shut: Surprising Observations in Basic Vision Language Model Capabilities](https://arxiv.org/html/2408.06721v1) | 2024-08-14 | 独立比较 visual encoder、projector probe 与最终生成，定位跨层评价非等价；2+2+2=6 | 标准完成 | 仅报告：线性读出／生成协议不等价，不能下通用因果诊断 |
| [Enhancing Visual Dialog State Tracking through Iterative Object-Entity Alignment in Multi-Round Conversations](https://arxiv.org/html/2408.06725v1) | 2024-08-14 | 把一张图的视觉对象与多轮文字实体状态分别保存并对齐；2+1+2=5 | 标准完成 | 仅报告：静态图像对话不等动态世界状态 |
| [DiffLoRA: Generating Personalized Low-Rank Adaptation Weights with Diffusion](https://arxiv.org/html/2408.06740v1) | 2024-08-14 | 将每到一组参考图就再优化 adapter 改为生成权重，移开在线训练开销；2+1+2=5 | 标准完成 | 仅报告：特定模型和个性化任务，成本未全计 |
| [Layerwise Recurrent Router for Mixture-of-Experts](https://arxiv.org/html/2408.06793v1) | 2024-08-14 | 比较同一 token 的路由状态是否沿深度传递，独立于专家参数共享；2+1+2=5 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#shared-first-与-routed-residual-是另一种容量分工) |
| [Token Compensator: Altering Inference Cost of Vision Transformer without Re-Tuning](https://arxiv.org/html/2408.06798v1) | 2024-08-14 | 用训练时率与推理时率间的适配差量缓解 token 压缩的接口失配；2+2+2=6 | 标准完成 | 仅报告：限 ViT 分类与作者压缩插件 |
| [MAQA: Evaluating Uncertainty Quantification in LLMs Regarding Data Uncertainty](https://arxiv.org/html/2408.06816v1) | 2024-08-14 | 单一答案之外增设合法多答案，测试正确性与不确定性 proxy 的关系；2+1+2=5 | 标准完成 | 仅报告：用于原问答数据与 AUROC，不等校准保证 |
| [Efficient Search for Customized Activation Functions with Gradient Descent](https://arxiv.org/html/2408.06820v1) | 2024-08-14 | 基于运算原语的可微激活搜索，分开搜索成本与移植收益；2+1+2=5 | 标准完成 | 仅报告：代理模型与训练成本，不改 Transformer FFN 默认算子 |
| [LoRA²: Multi-Scale Low-Rank Approximations for Fine-Tuning Large Language Models](https://arxiv.org/html/2408.06854v1) | 2024-08-14 | 低秩增量内部再作缩放、正交与按重要性剪枝，独立核质量与训练费；2+1+2=5 | 标准完成 | 仅报告：具体参数化的 GLUE 对照，不替普通 LoRA |
| [Low-Bitwidth Floating Point Quantization for Efficient High-Quality Diffusion Models](https://arxiv.org/html/2408.06995v1) | 2024-08-14 | 同位宽允许不同码点分布，采样去噪各步校准并优化 rounding；2+2+2=6 | 标准完成 | 仅报告：证明模型输出对照，不承担低精度部署承诺 |
| [Casper: Prompt Sanitization for Protecting User Privacy in Web-Based Large Language Models](https://arxiv.org/html/2408.07004v1) | 2024-08-14 | 在请求提交前本地净化，浏览器可见边界限制防护范围；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 已规定提交前信任边界与逐次身份/权限检查 |
| [Imagen 3](https://arxiv.org/html/2408.07009v1) | 2024-08-14 | 技术报告公开人工偏好、对齐与视觉吸引力何时不支持同一排名；2+1+2=5 | 标准完成 | 仅报告：不采用未披露的训练归因或产品安全结论 |
| [LongWriter: Unleashing 10,000+ Word Generation from Long Context LLMs](https://arxiv.org/html/2408.07055v1) | 2024-08-14 | 维持 base 并改变 SFT 回答长度支持，分离可生成长文与输入容量；2+2+2=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#训练与-serving-的接口一致性) |
| [Diversity Empowers Intelligence: Integrating Expertise of Software Engineering Agents](https://arxiv.org/html/2408.07060v1) | 2024-08-14 | 普通修复时分离多候选可解集合与选择器失误；2+2+2=6 | 标准完成 | 仅报告：候选预算与 benchmark 人口不支持一般 Agent 可靠性 |
| [Fine-grained Hallucination Detection and Editing for Language Models v4](https://arxiv.org/html/2401.06855v4) | 2024-08-14 | 重要修订：细粒度定位、二元检测与编辑用各自对照；不重复评分 | 深入完成 | 仅报告：新增直接评价不给实际无幻觉保证 |
| [Can Deception Detection Go Deeper? Dataset, Evaluation, and Benchmark for Deception Reasoning v3](https://arxiv.org/html/2402.11432v3) | 2024-08-14 | 重要修订：在模拟对话的推理评分上增加人工与自动评价对照；不重复评分 | 深入完成 | 仅报告：不形成真实场景的可信判定或行为准则 |
| [How Transformers Learn Causal Structure with Gradient Descent v2](https://arxiv.org/html/2402.14735v2) | 2024-08-14 | 重要修订：MLP decoder 及多随机图定量对照扩大局部现象的检查；不重复评分 | 深入完成 | 仅报告：实际生成模型的普遍因果学习未证明 |
| [Source-Aware Training Enables Knowledge Attribution in Language Models v3](https://arxiv.org/html/2404.01019v3) | 2024-08-14 | 重要修订：文档 ID 的语义相关性影响 attribution 与 answer EM 的取舍；不重复评分 | 深入完成 | 仅报告：合成语料的 ID 选择不认证真实知识出处 |
| [FreeDiff: Progressive Frequency Truncation for Image Editing with Diffusion Models v2](https://arxiv.org/html/2404.11895v2) | 2024-08-14 | 重要修订：改正编辑指令/语义类别的评估边界；不重复评分 | 深入完成 | 仅报告：修订所用配对与评价协议，不改频域机制归属 |
| [From r to Q*: Your Language Model is Secretly a Q-Function v2](https://arxiv.org/html/2404.12358v2) | 2024-08-14 | 重要修订：PPO 检验也呈搜索强度增加后偏好退化；不重复评分 | 深入完成 | 仅报告：有限模型、judge 与摘要任务，不变化普遍定理 |
| [CEval: A Benchmark for Evaluating Counterfactual Text Generation v2](https://arxiv.org/html/2404.17475v2) | 2024-08-14 | 重要修订：对比 judge 身份与温度，划开方法排行与逐例绝对分；不重复评分 | 深入完成 | 仅报告：不把两套模型裁判的相关性认作独立人类金标 |
| [MICL: Improving In-Context Learning through Multiple-Label Words in Demonstration v3](https://arxiv.org/html/2406.10908v3) | 2024-08-14 | 重要修订：把 verbalizer 选择与标签平衡和预测词读取拆为对照；不重复评分 | 深入完成 | 仅报告：分类标签局部协议，不外推自由生成 |
| [Who's asking? User personas and the mechanics of latent misalignment v2](https://arxiv.org/html/2406.12094v2) | 2024-08-14 | 重要修订：可见拒答与内部特征的防御性诊断不等价；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 已区分内部探针、可见输出与发布门 |
| [DSLR: Document Refinement with Sentence-Level Re-ranking and Reconstruction to Enhance Retrieval-Augmented Generation v3](https://arxiv.org/html/2407.03627v3) | 2024-08-14 | 重要修订（纠错）：MonoT5 细化方案的联合 token/准确率汇总与 RankT5 去重，更正比较位置；不重复评分 | 深入完成 | 仅报告：原论文一个配置的汇总勘误，不改通用设计 |

## 4. 证据与知识整合

### [UniT: Unified Tactile Representation for Robot Learning](https://arxiv.org/html/2408.06481v1)

v1 §III、Tables I–III：先用简单物体触觉图像构造 VQ-VAE latent，再在位姿估计／不同操纵任务中冻结 encoder，只学习各自读出或 policy。USB 划分按连续 episode 隔开，减少邻帧泄漏；对手也多冻结 encoder，ResNet 是同时训练 encoder/decoder 的另一预算。结果不表示策略零样本接管，也没有验证跨传感器带来的域变化。仅采触觉读口复用的局部条件。

### [TacSL: A Library for Visuotactile Sensor Simulation and Learning](https://arxiv.org/html/2408.06506v1)

v1 §III、§IV-B、§VI/Tab. IV：GPU 模拟提供触觉图和法／剪切力；模拟器可见特权状态指导 actor–critic 训练，但真实 actor 必须读实际可获得的观测。作者以特权、视觉/触觉组合和三 seed 的模拟成功率比较，并在插接/放置实物任务定点转移。§VII 的线性接触材料模型等限制不因仿真局部加速消失；不把仿真算子相对速度当实机闭环吞吐或普适安全。

### [Does Liking Yellow Imply Driving a School Bus? Semantic Leakage in Language Models](https://arxiv.org/html/2408.06518v1)

v1 §2–5/Table 2/Fig. 5 把表达同一目标的控制提示和带无关语义的变体配对，以相似度和少量人评观察无关信息是否进入生成。受测 GPT 与 Llama 配置有差别，Llama-2-13B 的指令版差异未达同一统计阈值，部分结论受 embedding 和温度影响。这里的 leakage 是语义关联，不是秘密、成员身份或内部数据泄漏证据；GPT API 的 temperature 0 复测也未必确定。

### [Hierarchical in-Context Reinforcement Learning with Hindsight Modular Reflections for Planning](https://arxiv.org/html/2408.06520v1)

v1 §3.2–3.3 / §4.2–4.4 表 1 与 ablation：上层动态提出子目标，低层执行；失败回合可把已达到的中间目标作为较短反思段的替换目标，记忆单位不是整条失败轨迹。ALFWorld/WebShop/HotpotQA 的多回合增益依赖可重启和可观察阶段完成；新机制不证明实际环境可回滚，也不从 best-at-five 推零重试成功。

### [Introducing the NewsPaLM MBR and QE Dataset: LLM-Generated High-Quality Parallel Data Outperforms Traditional Web-Crawled Data](https://arxiv.org/html/2408.06537v1)

v1 §§3.2–4.2/Tables 4–5/Fig. 2：在同类 bilingual encoder-decoder 上对 WMT’23、单句合成与多句复合片段比较；多句训练在长段测试下更稳。同料不同生成法的对照中，greedy 构数可有更好 pretrain，偏好/质量重排后的数据更适合随后适配，不能以「合成」或「更多」单轴预测训练价值。训练与评估用 BLEURT、MetricX、COMET 的职责存在重叠，作者另看 COMET；语言对、teacher 质量和候选重排费用不能略去，不外推通用预训练。

### [AquilaMoE: Efficient Training for MoE Models with Scale-Up and Scale-Out Strategies](https://arxiv.org/html/2408.06567v1)

v1 §2.2–2.3、§3.2 Tables 1–3：把已训 dense 权重扩宽/加深，先比较堆叠与扩展初始化后的连续预训练 loss，再把 dense FFN 作为各专家的起点。早期模型和 16B 的控制规模不同，8×16B 列表的下游分数不是相同超参、总训练 budget 或同质量的全流程账；需要包括原 dense 检查点的历史训练、继续预训练与路由稳定。结论限实际迁移方案，不把所有 MoE 都从 scratch 替掉。

### [Social Debiasing for Fair Multi-modal LLMs](https://arxiv.org/html/2408.06569v1)

v1 §3–5 Tables 3–4：先构造同概念不同属性的合成反事实对，用 resampling 或调整 token loss 分别辨认来源；同训练集直接 fine-tune 是消融基线。作者报告部分偏见度量降低，但原图与合成图分布、概念覆盖及整体能力指标不同；一个平均偏差分降不能认证群体交叉切片、真实误伤率或可上线公平性。

### [CROME: Cross-Modal Adapters for Efficient Multimodal LLM](https://arxiv.org/html/2408.06610v1)

v1 §3.1、§5 Tables 1–4：gated adapter 在冻结 LLM 之前让视觉与文本表示交互，减少需要训练的语言骨干参数；比较相近骨干的分辨率和预训练/IT 数据并查看 ablation，不只对排行榜。部分任务的零样本优势不保证 task-specific 优势；AI2D 的部分基线预训练已看过测试源。冻结 LLM 不消除视觉编码、adapter 前向或任务适配的成本。

### [Towards Robust and Cost-Efficient Knowledge Unlearning for Large Language Models](https://arxiv.org/html/2408.06621v1)

v1 §3.2–3.5、§4 Fig. 2/Table 1 在 GPT-Neo 局部模型中，原梯度上升可压低目标 token，却也恶化 retain；inverted hinge 比较有限的竞争 token，Fisher 加权 LoRA 初始化改变有限 rank 的更新位置。实验用 extraction likelihood、memorization accuracy 与任务保留检查不同轴；仍只是指定 query/样本下的行为代理，无一致重训等价、攻击不可恢复或数据删除担保。

### [BMX: Entropy-weighted Similarity and Semantic-enhanced Lexical Search](https://arxiv.org/html/2408.06643v1)

v1 §3.1–3.3 与 §4 Tables 1–4：给词法打分加入查询词熵与匹配项，查询扩写和最大归一另成开关。同传统 BM25、几个 encoder 的 BEIR/LoCo/BRIGHT NDCG@10 对照有不同胜负人口，部分表值引自原基准。准确率和可维护索引仍须分别验；不用这些表断言长篇 RAG 的答案质量、任意 dense scorer 等价或生产延迟。

### [Hybrid SD: Edge-Cloud Collaborative Inference for Stable Diffusion Models](https://arxiv.org/html/2408.06646v1)

v1 §3.2–3.3、§4 Tables 1–2/质量曲线：早步云侧大 U-Net 建立结构，之后兼容的小模型和 VAE 接手 latent。MS-COCO 30K、主要 25 步 DPM-Solver 与 8 步 LCM 是不同配置；小模型需结构剪枝/训练，「免训练」仅指连接已有模型的 hybrid 路径。VAE 在 V100 上测组件时延；跨网络开销用假定带宽计算，云算量降低不等同端到端边云实测。部署必须验 latent/scheduler 兼容性、传输、两处资源驻留与失败回退。

### [Amuro & Char: Analyzing the Relationship between Pre-Training and Fine-Tuning of Large Language Models](https://arxiv.org/html/2408.06663v1)

v1 §3–4/Figs. 2–7：OLMo-1B 同一预训练轨迹均匀选 checkpoint，分别直接评价、逐任务全参 SFT 或 instruction tuning；部分下游增益仅在 SFT 后显现，有模板敏感与 OOD 反退。单基座设计消除跨架构干扰，但不是多个训练配方或规模扰动；改提示影响观测，不表示内部机制已经定位。不要把 base 分数当适配上界，实际交付需做配对回归。

### [Response Wide Shut: Surprising Observations in Basic Vision Language Model Capabilities](https://arxiv.org/html/2408.06721v1)

v1 §3/Fig. 2/Tables 1–3：在同一视觉任务同时检查 encoder、连接语言模型的 projector 与最终生成；读出仍能利用某条信息，而生成不对，可以区分表征丢失与行为失效的待检路径。识别、计数和相对位置不同；probe 有监督，输出受提示/解析影响。不是通过一个 probe 就证实信息被模型因果消费，也不是同一指标可定位所有架构错误。

### [Enhancing Visual Dialog State Tracking through Iterative Object-Entity Alignment in Multi-Round Conversations](https://arxiv.org/html/2408.06725v1)

v1 Fig. 1/Eqs. 4–5 与 Table 3：保留固定图像的对象特征和随轮次更新的文字实体状态，当前问题分别做两路对齐后组合，再分别消融 grounding/state。VisDial v1.0 的相关性排序和人评不等真实多轮正确性，额外组件与输入和训练紧耦合。该状态以同一图像为锚，不刻画环境转移或通用持久记忆。

### [DiffLoRA: Generating Personalized Low-Rank Adaptation Weights with Diffusion](https://arxiv.org/html/2408.06740v1)

v1 Figs. 2–6 / Tables 1–2：先为参考身份构造目标 adapter，训练 LAE 压缩权重，再用条件扩散模型生成 latent adapter 并回写固定 SDXL。身份相似、文本一致和生成质量分别比较，包括优化式和无在线优化式方案；免每用户梯度不免离线教师构数、生成参数和制品管理。只支持作者所测身份与模型，不支持任意底座权重空间。

### [Layerwise Recurrent Router for Mixture-of-Experts](https://arxiv.org/html/2408.06793v1)

v1 §3.2 Eq. 4–6 / Fig. 1 的 state 是同一个 token 由前层 router 传给后层 router 的向量：每层投影当前输入后合入 GRU，当前 expert 仍吃未替换的层输入。§5/Table 4 在参数量、FLOPs 相同的 Enwiki8 不传递对照观察到性能降低；Tab. 5 的 detach 干预不单独证明所有梯度因果路径。受控小实验为 Switch 架构 top-2/16、2×A100；大型对照与部署是不同预算，§8 明确预训练仍不足。Ch21 对照已有的 DeMoE 已执行 expert-residual 读口，并保独立逐层 router；不由局部质量或训练开销推出负载均衡、all-to-all 或推理 SLO。

### [Token Compensator: Altering Inference Cost of Vision Transformer without Re-Tuning](https://arxiv.org/html/2408.06798v1)

v1 §3.1–3.2、§4、§5 Tables 1–4：训练时压缩程度与部署时不同会使现有 encoder 精度掉档，先在基座上用短自蒸馏拟合压缩设置的参数差，再加到已适配的 ViT。用同一压缩率下未补偿与补偿分类效果对比，而非只比两档效率。作者图像分类/VTAB 结论不跨到语言 token 剪枝；需保插件、基座、训练率和请求率身份，不假定减少 token 就回收全部费用。

### [MAQA: Evaluating Uncertainty Quantification in LLMs Regarding Data Uncertainty](https://arxiv.org/html/2408.06816v1)

v1 §3–5/Tables 2–4 对单解、多解和混合数据上白盒、黑盒的 uncertainty ranking 分开统计。用多个人口确保「另一个合规答案」不被直接当错误，观察有些基于负对数似然的方法对数学推理更过度自信，熵/一致性在若干任务下稳定些。AUROC 给区分度而非概率校准，合法答案集合与语义匹配器不完全，不能给通用拒答阈值。

### [Efficient Search for Customized Activation Functions with Gradient Descent](https://arxiv.org/html/2408.06820v1)

v1 §3／§4 Tables 1–4：用数学原语小 cell 可微搜索，把离线发现与最终 retrain 分开；ResNet20/ViT-tiny 搜索后迁移到同族较大形状或另一图像集进行比较。搜索花费与 evaluator 成本不等于部署 FLOPs；搜索空间和算子融合限制现实选择，代理分类或局部语言实验不验证在任意较大 Transformer 的收益。

### [LoRA²: Multi-Scale Low-Rank Approximations for Fine-Tuning Large Language Models](https://arxiv.org/html/2408.06854v1)

v1 §3、§4/Tables 1–3：把低秩增量表达为多尺度相乘，把正交约束与重要性剪枝作为可独立验证的附加结构。GLUE 对照分 accuracy/F1/相关系数，表 2 仅在指定 batch 下比较每 epoch 时间；正交范围和 target weight 改变结论。不能将较少参数直接翻译成总训时或线上净延时，保普通 LoRA 作为可合并基线。

### [Low-Bitwidth Floating Point Quantization for Efficient High-Quality Diffusion Models](https://arxiv.org/html/2408.06995v1)

v1 §3–4 的 FP8/FP4 用相同存储位数下不同码本逼近数值，利用去噪各阶段校准并学 weight rounding。在 LDM 无条件生成和 Stable Diffusion 文生图，质量用 FID/precision 等，权重和激活位数分别对齐；个别指标胜不保证所有质量/配置。论文的数据类型和质量仿真不能等于硬件运行时有效吞吐，编码/scale、kernel、临时反量化、scheduler 与 batch 需另测。

### [Casper: Prompt Sanitization for Protecting User Privacy in Web-Based Large Language Models](https://arxiv.org/html/2408.07004v1)

v1 §3/5–7 的证据限用户设备、Web 文本框与已支持服务：规则、实体识别和本地模型分别覆盖不同类型隐私信号，作者在合成 PII/主题数据上报告检测结果。文中指出浏览器扩展 API 不总能在真实发送前一刻截获操作，多主题检测也退化；不能保证所有提交都先过检查，也不认证服务端/插件不再看见敏感信息。不记录可用于规避的样例。不依赖后置分类器的提交前权限检查、失败关闭与可信 payload 在 Ch72 已有覆盖。

### [Imagen 3](https://arxiv.org/html/2408.07009v1)

原作者 05-14 已有[模型预览和产品可用边界](https://blog.google/innovation-and-ai/products/google-generative-ai-veo-imagen-3/)，本窗新增技术正文 v1，而非首次推出模型。v1 §3.1–3.3 Figs. 2–7/Table 1 把人类总体偏好、图文一致和吸引力分开，多个测试集置信区间/领先模型不同；Gecko 数量题仍远非确定，自动 proxy 的排序也可能偏离人类。§4 只记录限定评估条件，不推导普遍安全或复现。模型/数据披露不足以解释架构因果；结果不扩到其它服务配置。

### [LongWriter: Unleashing 10,000+ Word Generation from Long Context LLMs](https://arxiv.org/html/2408.07055v1)

v1 §2/Fig. 2 用同一 GLM-4-9B 起点，筛去超过 500/1000/2000 词的 SFT 回答，后来观察到约 600/900/1800 词的有效生成；每组剩余 72%/98%/99.9%，不是纯长度或固定数据量试验。§4.1 用 AgentWrite 先规划、分段生成，6k 长示教补足 180k 普通示教缺的长度区间；§4.3/Fig. 8/Table 4 显示有效长度扩展，但同数量回译样本不复现，NLL/模型裁判也替不了全篇人工连贯性。Ch29 在训练—Serving 接口处新增「回答长度支持、自然结束与硬上限分验」，Ch22 仍拥有输入利用/模型上下文；不声称任意任务上只调数据即可解锁硬上限。数据和模型工件日期是独立事件。

### [Diversity Empowers Intelligence: Integrating Expertise of Software Engineering Agents](https://arxiv.org/html/2408.07060v1)

v1 §3.2–3.3 / §4 Tables 1–3，对同质重复、异质候选池和选择附解释作比较，测试普通软件修复中已有正确候选是否被选到。单 agent 与 committee 的样本、成本及模型数不同，oracle 并集与 selector 实测要分开；不从测试通过推任意仓库的可靠执行或安全。只记录评价与故障边界，不采入侵、自动漏洞利用或任何复现路径。

### [Fine-grained Hallucination Detection and Editing for Language Models v4](https://arxiv.org/html/2401.06855v4)

对 v3，v4 §4–5/Table 3–4 显式给同一研究下 binary detector 与精细 span/type，再把编辑结果作为另一任务分列；新增二元对照与检索设置评价揭示「能标出有错」不等能定位/纠正。数据合成 error 与人标评价的人口不同，judge/retrieval 可一起改变分数；保留局部评价证据，不重报 v1 的 taxonomy 或 FAVA 机制。

### [Can Deception Detection Go Deeper? Dataset, Evaluation, and Benchmark for Deception Reasoning v3](https://arxiv.org/html/2402.11432v3)

v2 的 Table 3 把自动分项与推理成本同表；v3 §§4.1–4.3/Table 3 新增人工评分与四轴相关性，把成本移到 Table 4。不以相关视为逐案例一致：人工和模型仍读同一套任务说明，原数据为合成而非独立现实真值。只采对防御性检测的审阅边界，不采编造对话、欺骗设计或实际询问流程。

### [How Transformers Learn Causal Structure with Gradient Descent v2](https://arxiv.org/html/2402.14735v2)

v2 新增 App. C Figs. 8–9：标准两注意力层 decoder 加 ReLU MLP 的合成图实验，以及另一批 20 个随机小图上的真实父边 attention mass 统计。前者是平均模式，后者是定量的简化图协议；不能拼接成大型 decoder 的 theorem。固定 embedding、已知生成图与任务长度是必要约束，未证明观察 attention 就能识别真实世界因果。

### [Source-Aware Training Enables Knowledge Attribution in Language Models v3](https://arxiv.org/html/2404.01019v3)

对 v2 的待定点，v3 §5 Table 2 显式比较语义相关 ID 与随机 8 位 ID，前者 attribution Hits@1 较高、回答 EM 较低；同姓不同查询的 top-10 ID 低 Jaccard 排除一种最简单的捷径而非所有捷径。数据为控制混杂的合成 BioCite，已有训练目标和正文旧贡献不重报。不把口头引用或生成出合法 ID 当真实读取/知识出处。

### [FreeDiff: Progressive Frequency Truncation for Image Editing with Diffusion Models v2](https://arxiv.org/html/2404.11895v2)

v2 §4 Tables 1–2 把原 PIE 的编辑类别与指令/目标不一致的测试项按修正后的语义类别另报。补读 v1 原评估，不能把修订人口的结果当相同任务上的新架构加速；比较保原输入、mask 和编辑类别，结论只及当前标签与编辑指标。尤其保持像素/背景原状与遵循语义目标是两个评价目标。

### [From r to Q*: Your Language Model is Secretly a Q-Function v2](https://arxiv.org/html/2404.12358v2)

对 v1 的 DPO 结果，v2 附录 E/Fig. 5 新增 PPO GPT-J-6B 在同 TL;DR 测试样本、top-k/温度和 GPT-4 judge 下的 beam 对照；较少 beam 有局部增益，继续加宽时样本更长且偏好回退，更宽配置在 A40 OOM。单 PPO checkpoint、256 条与长度偏好裁判不足以证明算法等价或一般最佳预算；只覆盖「搜索改了被选分布」这条反证。

### [CEval: A Benchmark for Evaluating Counterfactual Text Generation v2](https://arxiv.org/html/2404.17475v2)

v2 §§5–6/Tables 3, 5–8 把 LLAMA-2 的生成多样性温度实验与 Mistral-7B/GPT-3.5 的裁判温度实验拆开。方法级排序可以高度相关，同时 Mistral 的绝对打分偏高、逐例相关弱于排名相关。这只支持 IMDB/SNLI 上按同协议比较若干普通文本改写方法，不支持两 judge 打分阈值互换，也不保证标签翻转就是人类认定的有效反事实。单一 BERT 系列分类器是限制，不采用可能用于规避分类器的例子或程序。

### [MICL: Improving In-Context Learning through Multiple-Label Words in Demonstration v3](https://arxiv.org/html/2406.10908v3)

v3 相对 v2 加入 App. G 的读出与组成对照：Table 19 分 class name、展示用多标签词和所构建映射，Table 20 用平衡/不平衡演示分别比较。读出集合更广并不总优，标签/例子分布会共同重塑比较对象。结论用于离散分类选词，不认为换几组标签就是增加一般 ICL 学习能力。

### [Who's asking? User personas and the mechanics of latent misalignment v2](https://arxiv.org/html/2406.12094v2)

只用防御视角审 App. M 的新实验结论：在所测模型、受控输入及内部读出下，可见输出保持拒答仍不保证所有内部表示都满足同一安全判据。内部读出具有访问和评价条件，不等用户已经收到这些内容，也不证明内部特征必能导致副作用；不采可能用于解锁、规避或复现伤害的方法。与 Ch72 已有「内部探针只能作诊断，发布检查和权限边界不可省」一致，不改书。

### [DSLR: Document Refinement with Sentence-Level Re-ranking and Reconstruction to Enhance Retrieval-Augmented Generation v3](https://arxiv.org/html/2407.03627v3)

对照 v2、v3 的 Table 1，在 `Ours / Supervised Re-r. / MonoT5`、top-1 refined 条件下，AVG. 两格从另一行相同的 179 token / 43.5 accuracy 更为 211 / 44.0；各任务列及 RankT5 行未改。新对照是较多 token 下略高准确率，不是 v2 可误读的同点，不迁移到别的 reranker 或 top-N。§3.2、§4 和 Fig. 3 的句级排序、按来源顺序重组与独立开销仍是旧机制；不以平均 token 变化推相同阈值的净延迟。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- [EvalPerf arXiv v1](https://arxiv.org/html/2408.06450v1) 的 08-14 公告可证，但 [COLM](https://colmweb.org/2024/AcceptedPapers.html)确认是同家族；[CFP](https://colmweb.org/2024/cfp.html)说录用论文在决定后公开，[日程](https://colmweb.org/2024/dates.html)列 07-09 通知和 08-07 camera-ready 截止。该具体早稿信号使 arXiv 公告不能直接当首公开；论坛、两代 API 和 PDF 都未取得带公开时间的历史内容。当窗不评分、不采用。取得带可公开读取日期和正文的 OpenReview 原记录或同核心作者公开快照后，只重开此材料；若属早窗，按实际归属核其有效审阅与是否有重要修订。
- Anthropic 2024 缓存 beta 的原公告：需当年带可归属日期的官方新闻原件/作者发布或原始页面公开时间，方能区分 08-14 与 08-15 北京自然日。SDK 工件可精确定位于北京时间 08-15，是另一个事件；不将本缺口用作机制、性能、Books 或无遗漏依据。
- Z.ai、Seed、ERNIE、MiniMax 的历史档案缺口按 §2 隔离。取得 08-14 原始档/缺页或具名日期正文，只定点重开对应机构或材料。未核验全部站内旧记录。
- 根据用户暂停，混元与不可分割内容及指定 OpenReview/替代入口不扫描，到解除暂停才重开；AI for Science 不属于本窗范围。安全类仅报告防御边界；未记录可操作攻击和伤害流程。
- 本窗无其他可执行待办。LongWriter 与 Anthropic 的次日工件独立归档，不以工件日期替换原论文或公告。

## 6. 复核

复核者：/root（非报告作者）
结论：通过

核定 14 个每日来源、实际 COLM 条目触发（非暂停 ID）、官方三段榜的日期与停止范围，以及全部 35 个家族的去重、证据、审阅档和 Books 判断。抽查边缘排除 06574/06423/06810/06941/07057 和修订排除 NOPE、PeRFlow、EXAONE、Finch，未逐读全体原榜。区分 Anthropic 公告与工件、排除日期未闭的 EvalPerf；实核 NewsPaLM 的 Table 4–5、MDST 的双状态、语义泄漏非数据泄漏、CEval 的排序/绝对分和 DSLR 的两版 Table 1 更正。并已在写后独立验 Ch21 的同 token 层深路由与 Ch29 的训练长度支持/硬上限边界，不套用可推广速度或普遍 SLO。V3 与空白检查通过；未运行模型或工件。
