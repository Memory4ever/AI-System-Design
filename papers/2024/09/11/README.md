# Daily Research — 2024-09-11

**规范：** V3
**窗口：** 2024-09-10 ～ 2024-09-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:57:46+08:00

## 1. 结论

北京时间 09-10 的 arXiv 原榜有 578 New、79 Cross、442 Replacement，按 ID 归并为 1,099 个宽入口条目。按主题和版本信号筛选后，本窗 56 个材料家族已完成作者处置，其中 34 个本窗首次正文、20 个实质替换、1 个既有项目的新技术报告、1 个厂商家族。31 个深入完成，24 个标准完成，1 个关闭。独立复核已按最终候选表完成。

InstInfer 把粗筛、精读和追加写分别绑定 NAND 的粒度，补入 Ch54；小 batch 的 host DRAM 对照保留优势。代码语料研究显示等训练 token 和等自然语言不是同一干预，受限结构化、算术与普通语言任务方向可相反。CogVideo 修正了多卡 offload 的兼容说明。Workspaces 的北京时间归属仍待原件限定。历史目录、停止项与未知的草稿实际公开日见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [RSS](https://openai.com/news/rss.xml) 09-05 到 09-12，API 08-29 到 09-12。 | 已检查 | 09-10 仅落地 webinar。 |
| SRC-ANTHROPIC | [09-10 API 日志](https://platform.claude.com/docs/en/release-notes/overview#september-10-2024)、[当期新闻目录](https://web.archive.org/web/20240910090730id_/https://www.anthropic.com/news)与 [Workspaces 原正文](https://web.archive.org/web/20240910180134id_/https://www.anthropic.com/news/workspaces)。 | 受阻 | 发布日标没有时区，现有回放未能限定北京时间归属。 |
| SRC-GOOGLE-AI | [DeepMind publications p4](https://deepmind.google/research/publications/page/4/) 09-07～19、Research 2024 年/主题路由、Studio 日志。 | 受阻 | Google Research 无可回放的当日发布目录；已停止 OpenReview。 |
| SRC-META-AI | [AI Blog p10–11](https://ai.meta.com/blog/?page=10) 08-29～09-18 与 9 月工程档。 | 受阻 | FAIR 当日研究目录缺失；SIMRL cooling 精确时点落次日且范围外。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/) 08-29～09-19、2VL 主线 09-10 差分及 72B 卡史。 | 已检查 | 两个 README 仅钉依赖、配置和 fork，72B 工件窗外。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 09-05 V2.5 至邻项，V2/Coder V2 主线限日和 V2.5 卡。 | 已检查 | 当前切片没有 09-10 新机制。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog) 08-28～09-30、官方 Blog 与 Mooncake 主仓限日。 | 已检查 | 当前切片没有 09-10 新机制。 |
| SRC-TENCENT-HUNYUAN | 整个来源及已知同身份按用户指示停止。 | 受阻 | 用户明确恢复后重开限定日。 |
| SRC-ZAI | [Research p2](https://www.zhipuai.cn/zh/research?page=2) 至 2025-12-07、官方发布日志、GLM-4/CogVideo 主线及两个 PR。 | 受阻 | 历史 Research 缺当日目录。I2V b43951a 缺当日实际公开，另见 §5。 |
| SRC-BYTEDANCE-SEED | [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) US 0/20/40/60 为 19/18/10/0，Blog 0/20 为 2/0；另查 CN。 | 受阻 | US 47/52、博客 2/31，CN 不完整，不能称当窗全覆盖。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、旧 release/v1.5 限日及官网历史 CDX。 | 受阻 | 未取得当日官方技术档。 |
| SRC-XIAOMI-MIMO | [仓库初始界](https://github.com/XiaomiMiMo/MiMo/commits/main/?until=2025-04-30) 及 2025-05 技术稿。 | 不适用 | 目标历史窗口尚无此系列。 |
| SRC-MINIMAX | 中文英文 News API p9–10 与 org/带原文的技术博客。 | 受阻 | 中英末页最早 2024-10-23/2025-02-10，缺当日目录。 |
| SRC-ARXIV | [09-10 原榜](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new) 三段完整 578/79/442；cs.AI 副榜和 DataCite 确认批界，按主题读潜在题摘及版本。 | 已检查 | 仅来源约定主题；角色、排除和保留见来源附件。 |
| 表外：[Apple](https://podcasts.apple.com/na/podcast/apple-event-september-9/id1473854035?i=1000668923190) | 09-09 PT 当期发布录像与 09-10 BJT 日期边界，定点对照 A18、Apple Intelligence 分期与已披 6/7 月端侧分工。 | 已检查 | 硬件/产品公告，无新可核模型机制。 |

原始入口、时间和实际停止位置见[发现记录](../_sources/daily-20240911/DISCOVERY.md)。各精确版本及代表性排除见[筛选记录](../_sources/daily-20240911/SCREEN.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX 多卡 offload 文档修正与短视频步长补丁](https://github.com/zai-org/CogVideo/pull/259) | 2024-09-10 | 更正多卡说明中必须关闭的 offload 路径，另保同日失败的 SAT 短视频抽样修补。1 + 1 + 1 = 3 | 已关闭 | 仅报告 两事件同家族不另计，纠错均定点深入。 |
| [How Does Code Pretraining Affect Language Model Task Performance?](https://arxiv.org/html/2409.04556v1) | 2024-09-10 | 用等总 token 的替换与等自然语言的追加拆开代码语料对非代码任务的效果。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-DATA` [Ch27 数据分布就是优化权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [Sparse Rewards Can Self-Train Dialogue Agents](https://arxiv.org/html/2409.04617v1) | 2024-09-10 | 用受控工具环境的回传结果，在离线树状模拟中筛正负对话作训练监督。2 + 2 + 2 = 6 | 标准完成 | 仅报告 人写 goal、工具合约和模拟器持续存在，收益含搜索和训练费，只限良性沙盒。 |
| [MuAP: Multi-step Adaptive Prompt Learning for Vision-Language Model with Missing Modality](https://arxiv.org/html/2409.04693v1) | 2024-09-10 | 在视觉/语言缺失时显式用可见模态生成提示，并分阶段对齐再适配完整输入。2 + 1 + 2 = 5 | 标准完成 | 仅报告 受控分类不授生成模型不退化。 |
| [LMGT: Optimizing Exploration-Exploitation Balance in Reinforcement Learning through Language Model Guided Trade-offs](https://arxiv.org/html/2409.04744v1) | 2024-09-10 | 将 LLM 建议变成现有 RL 策略的探索—利用额外信号，而非改奖励定义。2 + 1 + 2 = 5 | 标准完成 | 仅报告 训练/推理费用及动作可用范围须沿用原约束。 |
| [Untie the Knots: An Efficient Data Augmentation Strategy for Long-Context Pre-Training in Language Models](https://arxiv.org/html/2409.04774v1) | 2024-09-10 | 交错文档 chunk 并监督回索前块，使续训长距离依赖无需重采长文语料。2 + 2 + 2 = 6 | 标准完成 | 仅报告 UtK 分支需要跨文档全 attention，与其常规 inter-doc mask 分开；Qwen2 7B/72B RULER/LV-Eval 各配置及短任务轻微反退，不保证任意超长上下文或端到端训练省费。 |
| [Leveraging LLMs, Graphs and Object Hierarchies for Task Planning in Large-Scale Environments](https://arxiv.org/html/2409.04775v1) | 2024-09-10 | 先用类别层级和环境关系缩小任务规划状态，再让独立搜索器执行。2 + 2 + 2 = 6 | 标准完成 | 仅报告 速度含前置模型调用，图/搜索有自身验收边界。 |
| [Optimization Hyper-parameter Laws for Large Language Models](https://arxiv.org/html/2409.04777v1) | 2024-09-10 | 把 LR schedule 的阶段形状、数据量与模型规模放入可校准的训练 loss 外推。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28 Scaling 与 Learning-rate schedule](../../../../books/part-04-training-system/28-pretraining.md#scaling-不是只增加参数) |
| [LoCa: Logit Calibration for Knowledge Distillation](https://arxiv.org/html/2409.04778v1) | 2024-09-10 | 对教师预测错误样本用真标签校准 logits，保留可用暗知识用于蒸馏。2 + 1 + 2 = 5 | 标准完成 | 仅报告 CIFAR/ImageNet 的分类指标与 Dolly/NI 五次 ROUGE-L 试验属不同度量；标签可靠与目标 token 对齐前仍须核对，不能推广全部领域。 |
| [Selective Self-Rehearsal: A Fine-Tuning Approach to Improve Generalization in Large Language Models](https://arxiv.org/html/2409.04787v1) | 2024-09-10 | 在正确性检查后可用底座自己偏好的答案代替单一标准写法，保留其他金答案。2 + 1 + 2 = 5 | 标准完成 | 仅报告 原标准回答和不确定出口保留，证据不足以授通用防遗忘。 |
| [POINTS: Improving Your Vision-language Model with Affordable Strategies](https://arxiv.org/html/2409.04828v1) | 2024-09-10 | 用同起点 instruction 分支及 weight soup 比较扩数据与直接加算力的收益。2 + 2 + 2 = 6 | 标准完成 | 仅报告 只保各 ablation 的归因，不把整套曲线当新视觉架构的独立收益。 |
| [MILE: A Mutation Testing Framework of In-Context Learning Systems](https://arxiv.org/html/2409.04831v1) | 2024-09-10 | 用示例级和 prompt 级变更测 ICL 结论对输入设计的小扰动是否稳定。2 + 1 + 2 = 5 | 标准完成 | 仅报告 非语义保持变更与原语义扰动要区分，不用单一 mutation score 给模型普适敏感度或安全证书。 |
| [Reward-Directed Score-Based Diffusion Models via q-Learning](https://arxiv.org/html/2409.04832v1) | 2024-09-10 | 用连续时间熵正则控制同时拟合数据分布与目标奖励，条件化噪声观测使其可训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 采样和方差控制仍付费。 |
| [Just ASR + LLM? A Study on Speech Large Language Models' Ability to Identify and Understand Speaker in Spoken Dialogue](https://arxiv.org/html/2409.04927v1) | 2024-09-10 | 显式验证问题是否真的依赖说话人绑定，再判音频模型是否利用声学角色。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23 模态的生产者与消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) |
| [An Analog and Digital Hybrid Attention Accelerator for Transformers with Charge-based In-memory Computing](https://arxiv.org/html/2409.04940v1) | 2024-09-10 | 把候选 token 的阈值筛选置于模拟 SRAM 近存，再用数字 datapath 计算保留贡献。2 + 2 + 2 = 6 | 标准完成 | 仅报告 模拟阈值、读取粒度、误筛和重复 token 仍须算总价，不是通用长序列 LLM 吞吐。 |
| [InstInfer: In-Storage Attention Offloading for Cost-Effective Long-Context LLM Inference](https://arxiv.org/html/2409.04992v1) | 2024-09-10 | NAND 两轮访问用特征维和 token 两份 K 布局，使选择与 attention 更贴近介质读取。3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-GPU-MEMORY` [Ch54 近存 Attention 布局](../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态) |
| [Visual Grounding with Multi-modal Conditional Adaptation](https://arxiv.org/html/2409.04999v1) | 2024-09-10 | 用当前图文联合表示动态调视觉 adapter，减少与表达无关的特征更新。2 + 1 + 2 = 5 | 标准完成 | 仅报告 条件尺度/门控与全局固定 adapter 或超过一类 CLIP baseline 比较，RefCOCO 多组结果同源，有限训练质量提升不等全 VLM grounding 或跨任务成本成立。 |
| [A Pair Programming Framework for Code Generation via Multi-Plan Exploration and Feedback-Driven Refinement](https://arxiv.org/html/2409.05001v1) | 2024-09-10 | 保留多个代码计划候选，把单测反馈用于选择修复或另试计划。2 + 2 + 2 = 6 | 标准完成 | 仅报告 正确需独立的隐藏或完整需求测试。 |
| [OneGen: Efficient One-Pass Unified Generation and Retrieval for LLMs](https://arxiv.org/html/2409.05152v1) | 2024-09-10 | 在生成中发出受训检索标记，用该位置的内部表示查同骨干离线索引并续写。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76 共享 Backbone / 在线检索](../../../../books/part-07-agent/76-rag.md#共享-backbone-不等于共享同一份检索状态) |
| [Insights from Benchmarking Frontier Language Models on Web App Code Generation](https://arxiv.org/html/2409.05177v1) | 2024-09-10 | 把可编译的代码、测试通过率与交互性页面失败类型分别验收。2 + 1 + 2 = 5 | 标准完成 | 仅报告 不以应用榜排名外推 agent 软件生产能力。 |
| [Seemingly Plausible Distractors in Multi-Hop Reasoning: Are Large Language Models Attentive Readers?](https://arxiv.org/html/2409.05197v1) | 2024-09-10 | 通过替换相似证据并保留原问题，测多跳模型是否走捷径或被伪路径影响。2 + 1 + 3 = 6 | 深入完成 | 仅报告 报告只保诊断性结论。 |
| [Exploring Intrinsic Language-specific Subspaces in Fine-tuning Multilingual Neural Machine Translation](https://arxiv.org/html/2409.05224v1) | 2024-09-10 | 用分稀疏度的 LoRA 适配/裁剪估计互译共享参数与语言特定子空间。2 + 1 + 2 = 5 | 标准完成 | 仅报告 同一多语言 NMT 管线对 lang12/lang30 比较，有限容量及低/高资源组反应有别；mask 去掉权重不单独证明语义因果，已知语言 identity 与 spBLEU 人口不延伸开放端通用知识。 |
| [Resource-Efficient Generative AI Model Deployment in Mobile Edge Networks](https://arxiv.org/html/2409.05303v1) | 2024-09-10 | 按换入模型的 I/O 代价、容量与请求预测共同决定边缘驻留。2 + 1 + 2 = 5 | 标准完成 | 仅报告 模型换入代价和部署选择是具体资源变量；优化评估主要按设定资源/到达模型对比，不能给真实负载策略、tail latency 或任意移位预测常数。 |
| [IndicVoices-R: Unlocking a Massive Multilingual Multi-speaker Speech Corpus for Scaling Indian TTS](https://arxiv.org/html/2409.05356v1) | 2024-09-10 | 将 ASR 读料经音质/片段/覆盖过滤重编成语音合成训练集，另设说话人分布评测。2 + 1 + 2 = 5 | 标准完成 | 仅报告 仅保一般数据构造与群体覆盖，不采用复现特定声音的操作。 |
| [BigCodec: Pushing the Limits of Low-Bitrate Neural Speech Codec](https://arxiv.org/html/2409.05377v1) | 2024-09-10 | 把单码本利用率、时间依赖与模型容量分开检查低码率重建。2 + 1 + 2 = 5 | 标准完成 | 仅报告 单层向量量化、前后时序网络和参数扩展，1kbps 左右的语音重建与若干更高码率 codec 局部可比；听感与客观失真量表、LibriSpeech 与 MLS、不等模型算量分开，不承诺音乐和语言模型端到端推理收益。 |
| [Shaking Up VLMs: Comparing Transformers and Structured State Space Models for Vision & Language Modeling](https://arxiv.org/html/2409.05395v1) | 2024-09-10 | 在统一视觉编码/训练家族逐步比较语义读出和精细定位，区分 SSM 的视觉工作点。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23 模态的生产者与消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) |
| [DFabric: Scaling Out Data Parallel Applications with CXL-Ethernet Hybrid Interconnects](https://arxiv.org/html/2409.05404v1) | 2024-09-10 | 机架内以共享池引用交付数据，并借共享 NIC 池调度机架间带宽。2 + 2 + 2 = 6 | 标准完成 | 仅报告 引用需缓存/回收/可达，NIC 带宽比例和延迟按模型注入，实际 CXL3、生产 GPU/大集群端到端未证明。 |
| [CipherDM: Secure Three-Party Inference for Diffusion Model Sampling](https://arxiv.org/pdf/2409.05414v1) | 2024-09-10 | 在三方诚实多数、半诚实假设下重写扩散模型热点非线性，换取加密采样效率。2 + 2 + 2 = 6 | 标准完成 | 仅报告 Stable Diffusion 只在 U-Net 子段，未端到端验证完整 SD；CPU 明文、端到端和单次算子费用各记。 |
| [CustomContrast: A Multilevel Contrastive Perspective For Subject-Driven Text-to-Image Customization](https://arxiv.org/html/2409.05606v1) | 2024-09-10 | 训练并验证跨模态语义和多尺度外观两种监督对主体保持的独立贡献。2 + 1 + 2 = 5 | 标准完成 | 仅报告 文本一致性与指定主体保持放在两套指标，额外 Q-former/训练是实费。 |
| [Forward KL Regularized Preference Optimization for Aligning Diffusion Policies](https://arxiv.org/html/2409.05622v1) | 2024-09-10 | 在离线 preference 更新中以近似 forward KL 保持扩散策略参考动作分布的覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 MetaWorld 与 D4RL 有条件改善，短动作/离线工件不授权真实机器人、无分布漂移或安全保证。 |
| [Unlearning or Concealment? A Critical Analysis and Evaluation Metrics for Unlearning in Diffusion Models](https://arxiv.org/html/2409.05668v1) | 2024-09-10 | 解耦对公开行为的有限抑制与真实遗忘，把反侧验证作为防御验收前置。2 + 2 + 2 = 6 | 深入完成 | 仅报告 原研究仅若干图片生成 unlearning 方法、有限概念及其局部性质，无可推广删除保证；不保留复现绕过的条件、提示或步骤。 |
| [Breaking Neural Network Scaling Laws with Modularity](https://arxiv.org/html/2409.05780v1) | 2024-09-10 | 当任务确有可分低维模块时，分析单体与模块模型不同的样本复杂度。2 + 2 + 3 = 7 | 深入完成 | 仅报告 合成正弦/不同映射有限，不把任务稀疏、训练学出真模块或 MoE 普遍效率混成一个结论。 |
| [Unified Neural Network Scaling Laws and Scale-time Equivalence](https://arxiv.org/html/2409.05782v1) | 2024-09-10 | 将模型可训练子空间和完成的训练进度一起比较，限定 scale-time 等价及 double descent。2 + 2 + 3 = 7 | 深入完成 | 仅报告 只保在该群体里用早期曲线估计幅度的研究假设，不能写成大模型等训练预算规律。 |
| [Improving Pretraining Data Using Perplexity Correlations](https://arxiv.org/html/2409.05816v1) | 2024-09-10 | 用多个既有模型的域 PPL—目标成绩秩关系选择新的预训练数据域。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-DATA` [Ch27 数据分布就是优化权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [MMEvol: Empowering Multimodal Large Language Models with Evol-Instruct](https://arxiv.org/html/2409.05840v1) | 2024-09-10 | 把多模态指令复杂化分成感知细粒度、认知推理和交互三路，再独立筛除低质样本。2 + 2 + 2 = 6 | 标准完成 | 仅报告 部分基准收益无法拆成所有阶段等预算的边际效果；保训练/评价管线边界，不批准自生成数据代替视觉原证。 |
| [PointLLM: Empowering Large Language Models to Understand Point Clouds v3](https://arxiv.org/html/2308.16911v3) | 2024-09-10 | PointLLM 补同模型在限制回答长度后的 caption 指标对照。重要修订，不重复评分 | 深入完成 | 仅报告 图注与版式合并不另计；限定所列两个 3D 人口，新旧取样/措辞不同的列不拼。 |
| [MQuAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions v3](https://arxiv.org/html/2305.14795v3) | 2024-09-10 | MQuAKE 为无冲突的 3,000 样本生成单列可复核评价。重要修订，不重复评分 | 深入完成 | 仅报告 GPT-J/Vicuna/GPT3.5 的报告只及这类人工构造编辑和特定预测分母。 |
| [HowToCaption: Prompting LLMs to Transform Video Annotations at Scale v2](https://arxiv.org/html/2310.04900v2) | 2024-09-10 | HowToCaption 补视频 caption 自动指标、参考片段集合及过滤档位。重要修订，不重复评分 | 深入完成 | 仅报告 视频/文本/音频检索和 caption 指标分开，合成字幕对齐不授权成为视频事件真值。 |
| [X-InstructBLIP: A Framework for aligning X-Modal instruction-aware representations to LLMs and Emergent Cross-modal Reasoning v2](https://arxiv.org/html/2311.18799v2) | 2024-09-10 | X-InstructBLIP 的跨模态基线和附表重新限定早稿的单模态迁移证据。重要修订，不重复评分 | 深入完成 | 仅报告 部分因正则/上采样和训练设置改变，合并表字面不等系统全面增强。 |
| [Diffusion Cocktail: Mixing Domain-Specific Diffusion Models for Diversified Image Generations v2](https://arxiv.org/html/2312.08873v2) | 2024-09-10 | Diffusion Cocktail 将模型交换的风格与内容证据移到受限量化对照。重要修订，不重复评分 | 深入完成 | 仅报告 部分旧表/数据被压缩，采用新表明确保留的实验范围，不能把轴/采样的改版当更强定理或模型全域互换。 |
| [Fact-and-Reflection (FaR) Improves Confidence Calibration of Large Language Models v2](https://arxiv.org/html/2402.17124v2) | 2024-09-10 | FaR 对事实—反思式自报置信补不同模型和参照条件。重要修订，不重复评分 | 深入完成 | 仅报告 人标事实、自动输出和直接答案是不同干预；分桶、任务/模型条件、可见置信与知识正确仍分别核。 |
| [Keypoint Action Tokens Enable In-Context Imitation Learning in Robotics v2](https://arxiv.org/html/2403.19578v2) | 2024-09-10 | KAT 增真实机器人比较和不同关键点/动作读出条件。重要修订，不重复评分 | 深入完成 | 仅报告 读取原演示的时间轴、比较的机器人和目标物与离线训练预算各限原设置。 |
| [DeliGrasp: Inferring Object Properties with LLMs for Adaptive Grasp Policies v3](https://arxiv.org/html/2403.07832v3) | 2024-09-10 | DeliGrasp 扩充物性估计与先验失配下的夹取对照。重要修订，不重复评分 | 深入完成 | 仅报告 LLM 的物性是初始猜测，adaptive gripper 的观测与控制独立，有限样本/固定工具接触物体不变成普适的安全施力、公差保证或中心控制器迁移。 |
| [FakeBench: Probing Explainable Fake Image Detection via Large Multimodal Models v2](https://arxiv.org/html/2404.13306v2) | 2024-09-10 | FakeBench 新对照区分真假判断、局部证据解释与 reasoning 提示。重要修订，不重复评分 | 深入完成 | 仅报告 修订后显式推理有任务差异，探针分数不支持通用生成内容归因或独立事实自动发现；只采评价方法，避开生成规避细节。 |
| [LTOS: Layout-controllable Text-Object Synthesis via Adaptive Cross-attention Fusions v2](https://arxiv.org/html/2404.13579v2) | 2024-09-10 | LTOS 以更明确的融合层消融区分文字、位置和主体的一致性。重要修订，不重复评分 | 深入完成 | 仅报告 不同文字布局和图像质量的人口保留，未证开放文本渲染质量或将 OCR 分当几何一致。 |
| [Large Language Models Synergize with Automated Machine Learning v3](https://arxiv.org/html/2405.03727v3) | 2024-09-10 | AML 代码生成增加 tests-only 与辅助反馈逐轮迭代的可解释成本。重要修订，不重复评分 | 深入完成 | 仅报告 仅良性 ML 任务和作者确定的测试边界，更多反馈同时增加信息、运行和监督费用，不能推出实际代码任务通用自动修复或执行授权。 |
| [Distributed Speculative Inference of Large Language Models is Provably Faster v3](https://arxiv.org/html/2405.14105v3) | 2024-09-10 | 分布式 speculative inference 扩写多资源交错验证，并补 TTFT/TPOT 基线。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48 speculative decoding](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Comet: A Communication-efficient and Performant Approximation for Private Transformer Inference v2](https://arxiv.org/html/2405.17485v2) | 2024-09-10 | Comet 补近似切换代价，显示私有推理基线与 GELU 替换的局部影响。重要修订，不重复评分 | 深入完成 | 仅报告 保诚实模型和安全范围，精度、近似校准与加密通信同步算；同一 BERT 子模型的局部变化不等全模型通用差额。 |
| [Evaluating the design space of diffusion-based generative models v3](https://arxiv.org/html/2406.12839v3) | 2024-09-10 | 扩散误差分析补优化、统计、估计和近似误差的分解。重要修订，不重复评分 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 扩散与生成](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AriGraph: Learning Knowledge Graph World Models with Episodic Memory for LLM Agents v2](https://arxiv.org/html/2407.04363v2) | 2024-09-10 | AriGraph 在 TextWorld 之外新增多跳 QA 读出比较，暴露图记忆的任务边界。重要修订，不重复评分 | 深入完成 | 已有覆盖 `AGENT-MEMORY` [Ch77 Agent Memory](../../../../books/part-07-agent/77-memory.md) |
| [Animate3D: Animating Any 3D Model with Multi-view Video Diffusion v2](https://arxiv.org/html/2407.11398v2) | 2024-09-10 | Animate3D 新增 mesh animation 路径的定性对照。重要修订，不重复评分 | 深入完成 | 仅报告 v1→v2 §3.3、§4.4 新 Fig.6；Fig.7 多视角消融已见 v1 Appendix B/Fig.6，主体从 3D 高斯/视图到了 mesh 方法，原三张主表数字相同；用受限 mesh qualitative 佐证可支持适配条件，不给几何真值或 3D 全任务指标。 |
| [Invariant Causal Knowledge Distillation in Neural Networks v2](https://arxiv.org/html/2407.11802v2) | 2024-09-10 | 知识蒸馏的共享性主张补形式化推导和 ImageNet 评价。重要修订，不重复评分 | 深入完成 | 仅报告 新版把对比不变量写成特定假设的目标，多骨干同域精度与下游转移是不同证据，本窗的新增证据指 §3.2 推导与 Table 3 ImageNet；旧版已有异构 CIFAR 和 Table 4 迁移。相关矩阵不支持标签或环境干预的因果推断。 |
| [ChatQA 2: Bridging the Gap to Proprietary LLMs in Long Context and RAG Capabilities v2](https://arxiv.org/html/2407.14482v2) | 2024-09-10 | ChatQA 2 补 Llama3.1 对照与 passkey 版本的定点报告。重要修订，不重复评分 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76 共享 Backbone / 在线检索](../../../../books/part-07-agent/76-rag.md#共享-backbone-不等于共享同一份检索状态) |
| [MegaFusion: Extend Diffusion Models towards Higher-resolution Image Generation without Further Tuning v2](https://arxiv.org/html/2408.11001v2) | 2024-09-10 | MegaFusion 补 SD3、CUB 与引导强度扫描，限定不同底座与生成分辨率。重要修订，不重复评分 | 深入完成 | 仅报告 逐级 relay 与更大像素数的资源量不同，局部 crop 指标不能证明整图构图如原大小，且目标分辨率/噪声比例须重新验收。 |
| [AttentionX: Exploiting Consensus Discrepancy In Attention from A Distributed Optimization Perspective v2](https://arxiv.org/html/2409.04275v2) | 2024-09-10 | AttentionX 将残差信号的系数从局部 V 改到 attention 聚合项，并分自对角 mask。重要修订，不重复评分 | 深入完成 | 仅报告 v2 小型 ViT 和 nano-GPT2 为局部反证条件，v2 的严格范数不等式需非零差值及一致其他权重重归一，不能当任意 mask 或训练稳定性证明。 |
| [MemoRAG 技术报告（同一家族）](https://arxiv.org/html/2409.05591v1) | 2024-09-10 | 新增 UltraDomain 与跨域 QA 的可核检索对照，早期项目已公布记忆线索—检索—Reader 路径。同家族重要修订，新技术证据，不重复评分 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76 共享 Backbone / 在线检索](../../../../books/part-07-agent/76-rag.md#共享-backbone-不等于共享同一份检索状态) |

## 4. 证据与知识整合

### [CogVideoX 多卡 offload 文档修正与短视频步长补丁](https://github.com/zai-org/CogVideo/pull/259)

更正多卡说明中必须关闭的 offload 路径，另保同日失败的 SAT 短视频抽样修补。 #259 打开 09-09 23:16:14Z，合并 23:16:20Z，均属 09-10 BJT。exact [f4273a7](https://github.com/zai-org/CogVideo/commit/f4273a73915b5a368c0127042bfb4646bbf6a85d.patch) 删 README 可关闭列表中的 model CPU offload，将在多卡时须关的一项从 model 改成 sequential。SAT 转换器只改最低 Diffusers 版本 docstring。另 [#261](https://github.com/zai-org/CogVideo/pull/261) 同日打开，试图修短视频步长归零，实把 1 写成 arange 另一实参而 max 收一个整数，静态调用没有修好。下一日合入不改变事实，09-12 [09ac69e](https://github.com/zai-org/CogVideo/commit/09ac69ecb60af4cc2e9dea1ab9490f4d2af51874.patch) 切分到后窗。两事件同家族不另计，纠错均定点深入。

### [How Does Code Pretraining Affect Language Model Task Performance?](https://arxiv.org/html/2409.04556v1)

用等总 token 的替换与等自然语言的追加拆开代码语料对非代码任务的效果。 [New #32](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item32)。 §3 Fig.1、§4.1、§5 Figs.2–8、§6.1。正文和图才是口径：competitive 固定总 132B 并替换部分 C4，additive 固定 C4 132B 并加 GitHub 代码到最多总 264B。摘要相反。374M decoder 中结构化 COGS/COGS-vf 泛化与部分算术可改善，英文被动转换与部分语言/常识任务下降，BigBench 合计异质性不能代理单项能力。配比、训练成本与任务输出形态须分别验，不外推多十亿参数、instruction 或等 FLOPs 的追加收益。
Ch27「数据分布就是优化权重」代码权重与自然语言交付段承载上述配比预算取舍，本原件补有界非代码任务反例。

### [Sparse Rewards Can Self-Train Dialogue Agents](https://arxiv.org/html/2409.04617v1)

用受控工具环境的回传结果，在离线树状模拟中筛正负对话作训练监督。 [New #58](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item58)。 §2.1–2.2 Fig.1/Alg.1、§§3–5 Tabs.2–5。共享前缀后比较分支，SFT 消费成功路径，KTO 也消费失败续写。450 份 ToolWOZ 测试、goal/guide simulator 和未在 τ-bench 上训练的迁移对照 另列；作者报告 API 格式失败下降，完整成功的定义与平均子目标奖励分开。人写 goal、工具合约和模拟器持续存在，收益含搜索和训练费，只限良性沙盒。

### [MuAP: Multi-step Adaptive Prompt Learning for Vision-Language Model with Missing Modality](https://arxiv.org/html/2409.04693v1)

在视觉/语言缺失时显式用可见模态生成提示，并分阶段对齐再适配完整输入。 [New #85](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item85)。 §3.4–3.6 及 §4 Tables 1–4。ViLT 上固定缺失模式比较静态/可学习 prompt 与 head/cross-fusion 变体，半可见观测的权重选取和训练 mask 与测试人口绑定。被补的是模型所用提示；缺失信号或事实仍未经观测。受控分类不授生成模型不退化。

### [LMGT: Optimizing Exploration-Exploitation Balance in Reinforcement Learning through Language Model Guided Trade-offs](https://arxiv.org/html/2409.04744v1)

将 LLM 建议变成现有 RL 策略的探索—利用额外信号，而非改奖励定义。 [New #110](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item110)。 §II Fig.1、§III Tables II–IV。评估将 prompt 建议与原动作/探索规则联合，Blackjack 等可控环境及模拟推荐跨策略，但先验、额外 LLM 调用与历史状态同时变化，性能不能拆为通用自然语言先验收益。训练/推理费用及动作可用范围须沿用原约束。

### [Untie the Knots: An Efficient Data Augmentation Strategy for Long-Context Pre-Training in Language Models](https://arxiv.org/html/2409.04774v1)

交错文档 chunk 并监督回索前块，使续训长距离依赖无需重采长文语料。 [New #122](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item122)。 §§3.1–3.4 Fig.2、§§4–5 Tables 1–3。保 chunk ID、knot 和只用于触发的 sentinel mask，训练先在交织序列定位匹配边界再消费正文。UtK 分支需要跨文档全 attention，与其常规 inter-doc mask 分开；Qwen2 7B/72B RULER/LV-Eval 各配置及短任务轻微反退，不保证任意超长上下文或端到端训练省费。

### [Leveraging LLMs, Graphs and Object Hierarchies for Task Planning in Large-Scale Environments](https://arxiv.org/html/2409.04775v1)

先用类别层级和环境关系缩小任务规划状态，再让独立搜索器执行。 [New #123](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item123)。 §V-A–D Algorithms 1–2、§VI 仿真和机械臂。筛选使用任务 description、taxonomy 和邻接图，减少有限环境中的规划对象，预选漏项会移除本可行状态；实机验证限原传感、场景和动作集。速度含前置模型调用，图/搜索有自身验收边界。

### [Optimization Hyper-parameter Laws for Large Language Models](https://arxiv.org/html/2409.04777v1)

把 LR schedule 的阶段形状、数据量与模型规模放入可校准的训练 loss 外推。 [New #124](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item124)。 §3 Eqs.1–4、§4 Figs.2–4、§5 与 §6。SDE 给收敛/逸出项的启发，有限 loss fit 与散度阈值另需训练验证；不同 warmup/cooldown/plateau 不能只比峰值 LR。小中规模预训/续训/微调与同族插值有限，光滑/噪声假设和拟合误差不推出任意优化器最优。
Ch28「Learning-rate schedule 为什么决定训练轨迹」与「换规模时，学习率外推也需要适用域」承载曲线、稳定性及工作域，原 SDE 拟合只保报告实例。

### [LoCa: Logit Calibration for Knowledge Distillation](https://arxiv.org/html/2409.04778v1)

对教师预测错误样本用真标签校准 logits，保留可用暗知识用于蒸馏。 [New #125](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item125)。 §§2.2、3.1–3.2 Fig.3、§4 Tables 2–3/Fig.4、§5。使真标签成为该样本的概率最大类，并约束非目标类的概率比，直接与丢错样本及普通 KD 比较。CIFAR/ImageNet 的分类指标与 Dolly/NI 五次 ROUGE-L 试验属不同度量；标签可靠与目标 token 对齐前仍须核对，不能推广全部领域。

### [Selective Self-Rehearsal: A Fine-Tuning Approach to Improve Generalization in Large Language Models](https://arxiv.org/html/2409.04787v1)

在正确性检查后可用底座自己偏好的答案代替单一标准写法，保留其他金答案。 [New #130](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item130)。 §2 Fig.2、§§3–4 Tables 3–6。LLM judge 先裁认候选，才对 MD2D 等任务做 SFT；人核和 MuSiQue 等出域比较显示部分收益与基准反退，且正确性筛选、数据变换及用户标签混杂。原标准回答和不确定出口保留，证据不足以授通用防遗忘。

### [POINTS: Improving Your Vision-language Model with Affordable Strategies](https://arxiv.org/html/2409.04828v1)

用同起点 instruction 分支及 weight soup 比较扩数据与直接加算力的收益。 [New #151](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item151)。 §3.1–3.3、§4.4 Tables 1–4。高分辨率 tile/长宽、通用和 OCR encoders、PPL 筛选及分数据微调后 soup 是四个条件。5M→20M 对部分指标下降，分域模型合并有局部收益但训练多个 checkpoint 要付费。只保各 ablation 的归因，不把整套曲线当新视觉架构的独立收益。

### [MILE: A Mutation Testing Framework of In-Context Learning Systems](https://arxiv.org/html/2409.04831v1)

用示例级和 prompt 级变更测 ICL 结论对输入设计的小扰动是否稳定。 [New #154](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item154)。 §3.1–3.3 Alg.1、§4 Tables 1–2 与后续 Mutation score。5 个有限分类集、3 模型、20-shot 口径分基线错误和扰动触发变化。非语义保持变更与原语义扰动要区分，不用单一 mutation score 给模型普适敏感度或安全证书。

### [Reward-Directed Score-Based Diffusion Models via q-Learning](https://arxiv.org/html/2409.04832v1)

用连续时间熵正则控制同时拟合数据分布与目标奖励，条件化噪声观测使其可训练。 [New #155](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item155)。 §3–5 Alg.1、§6 Tables 1–3。理论高斯 policy 的协方差已指定，实际学习均值与 critic。在 1D mixture/2D Swiss roll 与预训后调分支分别对比奖励/KL，未评价大型图像生成真实成本。采样和方差控制仍付费。

### [Just ASR + LLM? A Study on Speech Large Language Models' Ability to Identify and Understand Speaker in Spoken Dialogue](https://arxiv.org/html/2409.04927v1)

显式验证问题是否真的依赖说话人绑定，再判音频模型是否利用声学角色。 [New #195](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item195)。 §§3.1–4.2 Fig.1–2、§5.1–5.3。Gaokao 919 含角色词的题，经 diarization 和替换问法区别依赖身份与可由内容猜答。合成 1000 二人题把语音角色随机化并变换候选；Whisper-v3+文本系统、WavLLM 与 Qwen-Audio 比较，Qwen 解析还用 GPT-4。仅 2 人、有限英文选项与条件，不等声纹识别或真实多人长对话能力。
Ch23「选择读出层时必须保留训练轨迹」已分别验声学语义与 speaker consumer，本原件给受限换问法与只文本负对照。

### [An Analog and Digital Hybrid Attention Accelerator for Transformers with Charge-based In-memory Computing](https://arxiv.org/html/2409.04940v1)

把候选 token 的阈值筛选置于模拟 SRAM 近存，再用数字 datapath 计算保留贡献。 [New #201](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item201)。 §II Fig.1–4、§III Fig.5–9/Table I–II。65nm 实片测量模拟比较器与数字缓存，精度对照用 INT8/3 个指定任务，能耗是设计局部口径且部分跨工艺缩放。模拟阈值、读取粒度、误筛和重复 token 仍须算总价，不是通用长序列 LLM 吞吐。

### [InstInfer: In-Storage Attention Offloading for Cost-Effective Long-Context LLM Inference](https://arxiv.org/html/2409.04992v1)

NAND 两轮访问用特征维和 token 两份 K 布局，使选择与 attention 更贴近介质读取。 [New #229](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item229)。 §IV-B–D Alg.1/Figs.8–9，§V-A Daisyplus FPGA/OpenSSD 原型，§V-B 实机校准 NVMeVirt 扩展，两者分开。K 双存，逐步新增 KV 进 device DRAM 聚合回写，筛选后复算完整入选向量，质量仍受稀疏选择。§VI A6000+Xeon 5320/96GB、OPT-13B、FP16、输入输出各 1024；Figure 12 的 DeepSpeed-MII/ZeRO-Inference host DRAM 小 batch 4–16 胜过其他 dense 对照，超容量和稀疏配置另列。只离线吞吐，无服务 SLO。
在 Ch54「从单设备 HBM 到异构近数据与池化状态」近存 attention 一般分工和 GPU partial 之间，已写入两种 K 布局、NAND 页内筛选和回写费用。独立 POST 已通过。

### [Visual Grounding with Multi-modal Conditional Adaptation](https://arxiv.org/html/2409.04999v1)

用当前图文联合表示动态调视觉 adapter，减少与表达无关的特征更新。 [New #230](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item230)。 §§3.1–3.3 Fig.3–4、§4 Tables 1–4。条件尺度/门控与全局固定 adapter 或超过一类 CLIP baseline 比较，RefCOCO 多组结果同源，有限训练质量提升不等全 VLM grounding 或跨任务成本成立。

### [A Pair Programming Framework for Code Generation via Multi-Plan Exploration and Feedback-Driven Refinement](https://arxiv.org/html/2409.05001v1)

保留多个代码计划候选，把单测反馈用于选择修复或另试计划。 [New #231](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item231)。 §3 Alg.1、§4 Tables 1–4。用良性编程题和 sandbox 单测，Navigator 提案/选择和 Driver 生成/执行各有边界，多计划和反馈的 ablation 未把测试执行成本、调用数、任务覆盖合成一个硬保证。正确需独立的隐藏或完整需求测试。

### [OneGen: Efficient One-Pass Unified Generation and Retrieval for LLMs](https://arxiv.org/html/2409.05152v1)

在生成中发出受训检索标记，用该位置的内部表示查同骨干离线索引并续写。 [New #297](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item297)。 §3.1–3.3 Fig.2 和相应目标，训练 CE 加位置限定的对比项，单步生成前缀需要时再交外部向量检索。在文档处预编码 RD，在线 RQ 向量来自 LM head 前的隐藏表示，§3.1 表述写 logits 要由损失式与 §3.3 限定。单跳/多跳/链接分别训练，§4 Tables 2–7 明确有受限反例。Fig.3 固定 Mistral-v0.1-7B/vLLM、RAG 文档 30 输出 10 token，对照未授任意索引、完整策略、单次物理 forward 或生产延迟。
Ch76「共享 Backbone 不等于共享同一份检索状态」及在线证据刷新段已经分开模型表示、索引、证据与续写状态。这里的专用标记只是窄实现。

### [Insights from Benchmarking Frontier Language Models on Web App Code Generation](https://arxiv.org/html/2409.05177v1)

把可编译的代码、测试通过率与交互性页面失败类型分别验收。 [New #305](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item305)。 §2.1–2.2、§3、§4 Tables 3–6。WebApp1K 的 pass@k、构建与 UI 行为是不同分母；短代码或编译成功不能解释全部错误，作者 prompt 适配的局部回归/收益依监督提示和出题分布。不以应用榜排名外推 agent 软件生产能力。

### [Seemingly Plausible Distractors in Multi-Hop Reasoning: Are Large Language Models Attentive Readers?](https://arxiv.org/html/2409.05197v1)

通过替换相似证据并保留原问题，测多跳模型是否走捷径或被伪路径影响。 [New #308](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item308)。 §3–5 Tables 1–5。原 HotpotQA 对比、切 subquestion 与多种干扰程度各是独立实验，不以答案正确就承认证据推理；扰动生成/评审与有意构建的题形限制普适性。报告只保诊断性结论。

### [Exploring Intrinsic Language-specific Subspaces in Fine-tuning Multilingual Neural Machine Translation](https://arxiv.org/html/2409.05224v1)

用分稀疏度的 LoRA 适配/裁剪估计互译共享参数与语言特定子空间。 [New #320](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item320)。 §3–4、§5–6 Tables 1–2。同一多语言 NMT 管线对 lang12/lang30 比较，有限容量及低/高资源组反应有别；mask 去掉权重不单独证明语义因果，已知语言 identity 与 spBLEU 人口不延伸开放端通用知识。

### [Resource-Efficient Generative AI Model Deployment in Mobile Edge Networks](https://arxiv.org/html/2409.05303v1)

按换入模型的 I/O 代价、容量与请求预测共同决定边缘驻留。 [New #356](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item356)。 §II/§III-C–E、§IV Table I。模型换入代价和部署选择是具体资源变量；优化评估主要按设定资源/到达模型对比，不能给真实负载策略、tail latency 或任意移位预测常数。

### [IndicVoices-R: Unlocking a Massive Multilingual Multi-speaker Speech Corpus for Scaling Indian TTS](https://arxiv.org/html/2409.05356v1)

将 ASR 读料经音质/片段/覆盖过滤重编成语音合成训练集，另设说话人分布评测。 [New #379](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item379)。 §3.1–3.4 Tables 1–3、§4 Table 4、§5 Table 5、§6。VoiceCraft 与旧 IndicTTS 在项目语言、年龄、性别和可获得音频范围比较；数据密度、清洗与相似度指标同时变化。仅保一般数据构造与群体覆盖，不采用复现特定声音的操作。

### [BigCodec: Pushing the Limits of Low-Bitrate Neural Speech Codec](https://arxiv.org/html/2409.05377v1)

把单码本利用率、时间依赖与模型容量分开检查低码率重建。 [Cross #633](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item633)。 §III-A–C、§IV Tables I–III。单层向量量化、前后时序网络和参数扩展，1kbps 左右的语音重建与若干更高码率 codec 局部可比；听感与客观失真量表、LibriSpeech 与 MLS、不等模型算量分开，不承诺音乐和语言模型端到端推理收益。

### [Shaking Up VLMs: Comparing Transformers and Structured State Space Models for Vision & Language Modeling](https://arxiv.org/html/2409.05395v1)

在统一视觉编码/训练家族逐步比较语义读出和精细定位，区分 SSM 的视觉工作点。 [New #399](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item399)。 §3.2、§5.1–5.3 Tables 1–3/Figs.6–7、限制。Pythia-VL 与 Mamba-VL 匹配配方中，Mamba 在部分 caption/VQA 较好而 grounding 弱；task-aware encoder 的有限补益与合成多模态检索短板是诊断，不单独证明 SSM 状态对所有定位任务的因果定律。未覆盖现设计 hybrid/大视觉任务和实际服务。
Ch23「按消费者分配信息与容量」和视觉细粒度读出段已分别验语义与位置，本研究仅作 matched SSM/Pythia 的受限取舍实例。

### [DFabric: Scaling Out Data Parallel Applications with CXL-Ethernet Hybrid Interconnects](https://arxiv.org/html/2409.05404v1)

机架内以共享池引用交付数据，并借共享 NIC 池调度机架间带宽。 [New #404](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item404)。 §§3–4.7、§§5–6 Figures 8–12/Table 3。受控 4 FPGA/软件可配 CXL-like 互连，对比 ToR 及 Gloo DDP，在 TinyStories 约 1M、ResNet18 和非模型负载分别测。引用需缓存/回收/可达，NIC 带宽比例和延迟按模型注入，实际 CXL3、生产 GPU/大集群端到端未证明。

### [CipherDM: Secure Three-Party Inference for Diffusion Model Sampling](https://arxiv.org/pdf/2409.05414v1)

在三方诚实多数、半诚实假设下重写扩散模型热点非线性，换取加密采样效率。 [New #408](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item408)。 原 PDF §§3.3–5 Tabs.3–6：三方至多一方被动被攻破的模型，不推广主动攻击韧性。MNIST 28×28/batch1/FP32，DDPM 1000 与 DDIM 50 各自和 SPU 比；模拟 LAN RTT 0.1ms/1Gbps。Stable Diffusion 只在 U-Net 子段，未端到端验证完整 SD；CPU 明文、端到端和单次算子费用各记。

### [CustomContrast: A Multilevel Contrastive Perspective For Subject-Driven Text-to-Image Customization](https://arxiv.org/html/2409.05606v1)

训练并验证跨模态语义和多尺度外观两种监督对主体保持的独立贡献。 [New #488](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item488)。 §3.2–3.4、§4 Tables 1–4。条件映射、语义对比、局部 appearance 对比和随步定位各自分账；SD-v1.5 上冻结设置作有限 ablation，其他骨干和更大组合不是同条件。文本一致性与指定主体保持放在两套指标，额外 Q-former/训练是实费。

### [Forward KL Regularized Preference Optimization for Aligning Diffusion Policies](https://arxiv.org/html/2409.05622v1)

在离线 preference 更新中以近似 forward KL 保持扩散策略参考动作分布的覆盖。 [New #495](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item495)。 §Method Eqs.3–9 与蒸馏近似，§Experiments Tables 1–3/Fig.3。参考采样用可取得离线数据代替，概率用去噪噪声误差代理。MetaWorld 与 D4RL 有条件改善，短动作/离线工件不授权真实机器人、无分布漂移或安全保证。

### [Unlearning or Concealment? A Critical Analysis and Evaluation Metrics for Unlearning in Diffusion Models](https://arxiv.org/html/2409.05668v1)

解耦对公开行为的有限抑制与真实遗忘，把反侧验证作为防御验收前置。 [New #508](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item508)。 §2–4 Tables 1–3。只保防御性结论：按输入/评价域控制和核正常效用，选定指标上的低出现不能证明依赖信息已移除。原研究仅若干图片生成 unlearning 方法、有限概念及其局部性质，无可推广删除保证；不保留复现绕过的条件、提示或步骤。

### [Breaking Neural Network Scaling Laws with Modularity](https://arxiv.org/html/2409.05780v1)

当任务确有可分低维模块时，分析单体与模块模型不同的样本复杂度。 [New #544](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item544)。 §3、§4.1–4.3 Eqs.3–8/Theorems 2–3 与 Tables 1–2。理论假设目标是低维投影的模块和、特征协方差遵设定谱；模型线性化与模块相容才改变数据指数。合成正弦/不同映射有限，不把任务稀疏、训练学出真模块或 MoE 普遍效率混成一个结论。

### [Unified Neural Network Scaling Laws and Scale-time Equivalence](https://arxiv.org/html/2409.05782v1)

将模型可训练子空间和完成的训练进度一起比较，限定 scale-time 等价及 double descent。 [New #545](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item545)。 §3.1–3.2/§4–5 Figs.1–5。随机子空间和线性动力学特定阶段有近比例关系，大规模/进度饱和会破坏；CNN/MLP 图像分类校准还采用轴定义和不同噪声强度。只保在该群体里用早期曲线估计幅度的研究假设，不能写成大模型等训练预算规律。

### [Improving Pretraining Data Using Perplexity Correlations](https://arxiv.org/html/2409.05816v1)

用多个既有模型的域 PPL—目标成绩秩关系选择新的预训练数据域。 [New #561](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item561)。 §4.1–4.2 Alg.1、§5.1–5.3 和 §6。训练代理和域 loss 矩阵区别，模型身份、任务及数据互相污染均可能制造相关。实际从头训练为 Pythia 160M 参数、3.2B token；1B-1x 只是预注册；数据分布、基线筛选与预算不支持 PPL 相关性的因果真值。
Ch27「Data Selection 要从单点评分演进为 Recipe Search」要求域样本/模型/真实训练重新验收代理，此处 PPL rank 相关是有小规模实证的代理实例。

### [MMEvol: Empowering Multimodal Large Language Models with Evol-Instruct](https://arxiv.org/html/2409.05840v1)

把多模态指令复杂化分成感知细粒度、认知推理和交互三路，再独立筛除低质样本。 [New #569](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item569)。 §2.1–2.2、§3.2–3.5 Tables 2–3。指令演化与 elimination 分别有 ablation，训练材料、模型和生成 judge 有指定依赖。部分基准收益无法拆成所有阶段等预算的边际效果；保训练/评价管线边界，不批准自生成数据代替视觉原证。

### [PointLLM: Empowering Large Language Models to Understand Point Clouds v3](https://arxiv.org/html/2308.16911v3)

PointLLM 补同模型在限制回答长度后的 caption 指标对照。 [Replacement #708](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item708)。 v2→v3 对读 §4 Tables 2–4、§5。相同点云编码/两段投影训练已有；v3 Table 3 将同模型加上至多 20 词的回答提示，再报传统 caption 指标。Table 4 的 jet-engine 语义反例在 v2 已有；说明格式变化可影响自动评价。图注与版式合并不另计；限定所列两个 3D 人口，新旧取样/措辞不同的列不拼。

### [MQuAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions v3](https://arxiv.org/html/2305.14795v3)

MQuAKE 为无冲突的 3,000 样本生成单列可复核评价。 [Replacement #693](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item693)。 v2→v3 对照 §§4–5、Tables 3/5 与 Appendix B/D/E Tables 9–12。v3 新证据是 Appendix B/Table 9 细化无冲突人口的构造；检索实验已见 v2 Appendix H/Table 14。区分不同跳数与已编辑事实取回，单步命中无法证明整条链一致。GPT-J/Vicuna/GPT3.5 的报告只及这类人工构造编辑和特定预测分母。

### [HowToCaption: Prompting LLMs to Transform Video Annotations at Scale v2](https://arxiv.org/html/2310.04900v2)

HowToCaption 补视频 caption 自动指标、参考片段集合及过滤档位。 [Replacement #724](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item724)。 v1→v2 比 §3.3/§4 Tables 1–7 与评估附表。v1 Tables 1–4 已有用较长 ASR 上下文生成 caption、对齐／过滤和训练池的机制。v2 的 Table 7、Appendix B.1 新增 caption 指标，对 423 组双侧时间 IoU 大于 0.5 的 HIREST 片段以原标注为参考计算 BLEU／METEOR，并补记重排序／过滤档位。视频/文本/音频检索和 caption 指标分开，合成字幕对齐不授权成为视频事件真值。

### [X-InstructBLIP: A Framework for aligning X-Modal instruction-aware representations to LLMs and Emergent Cross-modal Reasoning v2](https://arxiv.org/html/2311.18799v2)

X-InstructBLIP 的跨模态基线和附表重新限定早稿的单模态迁移证据。 [Replacement #741](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item741)。 v1→v2 标题只明列模态，方法仍通过 modality-specific encoder/projector 对接 LLM。§§4–5 与 Tables 1–7、Appendix 读到真表差异，本次差额取 §5 无 prefix 对照、视频投影和域内表；DisCRn、音视频和上采样支路在 v1 已有。部分因正则/上采样和训练设置改变，合并表字面不等系统全面增强。

### [Diffusion Cocktail: Mixing Domain-Specific Diffusion Models for Diversified Image Generations v2](https://arxiv.org/html/2312.08873v2)

Diffusion Cocktail 将模型交换的风格与内容证据移到受限量化对照。 [Replacement #746](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item746)。 v1→v2 对读 §3.2–3.5、§4 Tables 1–2/Figs.3–4，保 inversion 多骨干与 model-centric style transfer 的不同信息稳定性。部分旧表/数据被压缩，采用新表明确保留的实验范围，不能把轴/采样的改版当更强定理或模型全域互换。

### [Fact-and-Reflection (FaR) Improves Confidence Calibration of Large Language Models v2](https://arxiv.org/html/2402.17124v2)

FaR 对事实—反思式自报置信补不同模型和参照条件。 [Replacement #786](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item786)。 v1→v2 §3.4、新 Table 5 及相邻 Appendix，对比 ECE/MacroCE 及适用模型；同一置信度提取的局部改善不等泛化。人标事实、自动输出和直接答案是不同干预；分桶、任务/模型条件、可见置信与知识正确仍分别核。

### [Keypoint Action Tokens Enable In-Context Imitation Learning in Robotics v2](https://arxiv.org/html/2403.19578v2)

KAT 增真实机器人比较和不同关键点/动作读出条件。 [Replacement #806](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item806)。 v1→v2 §IV-E–I Tables III–V、Figs.7–11。本次新增 RVT/RoboTAP 基线和 §IV-H Table V 的插值／外推对照。旧版 Figures 8–9 已有 action token 数与末端姿态消融，不重复作为差额。读取原演示的时间轴、比较的机器人和目标物与离线训练预算各限原设置。

### [DeliGrasp: Inferring Object Properties with LLMs for Adaptive Grasp Policies v3](https://arxiv.org/html/2403.07832v3)

DeliGrasp 扩充物性估计与先验失配下的夹取对照。 [Replacement #795](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item795)。 v2→v3 对读 §§2–4.3、质量估计 Table 7 与模型/经典基线。LLM 的物性是初始猜测，adaptive gripper 的观测与控制独立，有限样本/固定工具接触物体不变成普适的安全施力、公差保证或中心控制器迁移。

### [FakeBench: Probing Explainable Fake Image Detection via Large Multimodal Models v2](https://arxiv.org/html/2404.13306v2)

FakeBench 新对照区分真假判断、局部证据解释与 reasoning 提示。 [Replacement #826](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item826)。 v1→v2 §III–IV Tables V–IX。生成图来源、不同 tasks 的真值和 VLM evaluator 框定作者结果。修订后显式推理有任务差异，探针分数不支持通用生成内容归因或独立事实自动发现；只采评价方法，避开生成规避细节。

### [LTOS: Layout-controllable Text-Object Synthesis via Adaptive Cross-attention Fusions v2](https://arxiv.org/html/2404.13579v2)

LTOS 以更明确的融合层消融区分文字、位置和主体的一致性。 [Replacement #827](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item827)。 v1→v2 §II-C–E、§III Tables I–II。原 glyph/位置控制未换，新版对 fusion cross-attention 层及基线数据有真实表变化。不同文字布局和图像质量的人口保留，未证开放文本渲染质量或将 OCR 分当几何一致。

### [Large Language Models Synergize with Automated Machine Learning v3](https://arxiv.org/html/2405.03727v3)

AML 代码生成增加 tests-only 与辅助反馈逐轮迭代的可解释成本。 [Replacement #852](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item852)。 v2→v3 正文方法保原分段合成，Appendix F 新 Table 8 区分仅测试反馈和加入反思的迭代次数，其分母是已失败且可在强制 reset 前被纠正的样本。仅良性 ML 任务和作者确定的测试边界，更多反馈同时增加信息、运行和监督费用，不能推出实际代码任务通用自动修复或执行授权。

### [Distributed Speculative Inference of Large Language Models is Provably Faster v3](https://arxiv.org/html/2405.14105v3)

分布式 speculative inference 扩写多资源交错验证，并补 TTFT/TPOT 基线。 [Replacement #862](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item862)。 v2→v3 §3.2、Fig.1 新 Table 1、§4 及 Appendix A Table 3。命题基于可并行且 target/drafter 资源有余额，TTFT／TPOT 分开实测，再构造等待时延；Appendix A 单节点至多 8 GPU 的等待由 time.sleep 模拟。估计速度把可见 wall 与 prefill/decode 模型组合，排除分词并另有忽略开销的 Fig.2；不会因此证明多机链路、跨用户 SLO、总 GPU 成本或所有 acceptance 都改善。
Ch48「云边 Speculation 把网络消息纳入 Exact Verification」已有额外副本开销与验证消息的端到端结算；本修订作为约束内的分布式比较。

### [Comet: A Communication-efficient and Performant Approximation for Private Transformer Inference v2](https://arxiv.org/html/2405.17485v2)

Comet 补近似切换代价，显示私有推理基线与 GELU 替换的局部影响。 [Replacement #867](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item867)。 v1→v2 新 Appendix H/I Tables 6–8 比较 flooding、Comet/PUMA/Bumblebee 与特定非线性次数。保诚实模型和安全范围，精度、近似校准与加密通信同步算；同一 BERT 子模型的局部变化不等全模型通用差额。

### [Evaluating the design space of diffusion-based generative models v3](https://arxiv.org/html/2406.12839v3)

扩散误差分析补优化、统计、估计和近似误差的分解。 [Replacement #892](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item892)。 v3 §3.3 Theorem 3 新分解四项误差，并明确分解上界可能不紧。旧版 §§4.1–4.2 已有 noise weighting 及指数、幂律 schedule 的受限结果；它们仍只在 variance-exploding 构造与所列简化条件下成立。新版理论补充不授权实际大型模型任何加速或质量最优。
Ch24 扩散训练与离散求解各自分账已承载这条噪声区间选择原则，有限假设下的 schedule 不写成通用决策。

### [AriGraph: Learning Knowledge Graph World Models with Episodic Memory for LLM Agents v2](https://arxiv.org/html/2407.04363v2)

AriGraph 在 TextWorld 之外新增多跳 QA 读出比较，暴露图记忆的任务边界。 [Replacement #907](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item907)。 v1→v2 §§4–5 的 Multi-hop Q&A 和 Table 1 实际新增。语义查询携 episodic/graph provenance，但记忆关系正确和回答正确分账；未额外适配的有限 QA 结果不替交互游戏的动作和内存伸缩评价，不让边 auto-update 验证事实。
Ch77「Episodic Memory 不能只保留相关片段集合」与「Memory IR 把事实、来源与用途分开」已承载事件—关系带证据的检索；本表只给跨两类评价证据。

### [Animate3D: Animating Any 3D Model with Multi-view Video Diffusion v2](https://arxiv.org/html/2407.11398v2)

Animate3D 新增 mesh animation 路径的定性对照。 [Replacement #922](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item922)。 v1→v2 §3.3、§4.4 新 Fig.6；Fig.7 多视角消融已见 v1 Appendix B/Fig.6，主体从 3D 高斯/视图到了 mesh 方法，原三张主表数字相同；用受限 mesh qualitative 佐证可支持适配条件，不给几何真值或 3D 全任务指标。

### [Invariant Causal Knowledge Distillation in Neural Networks v2](https://arxiv.org/html/2407.11802v2)

知识蒸馏的共享性主张补形式化推导和 ImageNet 评价。 [Replacement #925](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item925)。 v1→v2 §§3.2–3.3、§4.1–4.5 Tables 1–4。新版把对比不变量写成特定假设的目标，多骨干同域精度与下游转移是不同证据，本窗的新增证据指 §3.2 推导与 Table 3 ImageNet；旧版已有异构 CIFAR 和 Table 4 迁移。相关矩阵不支持标签或环境干预的因果推断。

### [ChatQA 2: Bridging the Gap to Proprietary LLMs in Long Context and RAG Capabilities v2](https://arxiv.org/html/2407.14482v2)

ChatQA 2 补 Llama3.1 对照与 passkey 版本的定点报告。 [Replacement #931](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item931)。 v1→v2 §§4.1–5.4、Tables 1–3/5 和 Fig.2；新增 Llama3.1 参照和 Fig.3 额外 passkey 版本。v1 已扫描不同检索规模和直接长窗口；比较仍固定 reader 与 E5 检索开销（如 top-k 5×1,200）。作者在 >100K 与 ≤32K 部分对照优劣不同，不能用排行榜判 RAG 普遍代替长窗口或模型首次发布。
Ch76「扩库与缩库都必须回到指定 Reader 的净收益」已有同 Reader、数据和输入长度的实测合同；更新对照作为实例。

### [MegaFusion: Extend Diffusion Models towards Higher-resolution Image Generation without Further Tuning v2](https://arxiv.org/html/2408.11001v2)

MegaFusion 补 SD3、CUB 与引导强度扫描，限定不同底座与生成分辨率。 [Replacement #965](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item965)。 v1→v2 §§4.2–4.3、§5 Tables 1/3、Appendix B.1–B.4，含新 SD3/CUB 与 CFG 扫描；Floyd 和局部裁剪早见 v1。逐级 relay 与更大像素数的资源量不同，局部 crop 指标不能证明整图构图如原大小，且目标分辨率/噪声比例须重新验收。

### [AttentionX: Exploiting Consensus Discrepancy In Attention from A Distributed Optimization Perspective v2](https://arxiv.org/html/2409.04275v2)

AttentionX 将残差信号的系数从局部 V 改到 attention 聚合项，并分自对角 mask。 [Replacement #1035](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item1035)。 v1 Eq.10 与 v2 Eqs.11–14 对照：两式的系数倒数只在不另约束输出幅度时相关，训练中的 residual/FFN 接收量变且 mask 会改正常化。v2 小型 ViT 和 nano-GPT2 为局部反证条件，v2 的严格范数不等式需非零差值及一致其他权重重归一，不能当任意 mask 或训练稳定性证明。

### [MemoRAG 技术报告（同一家族）](https://arxiv.org/html/2409.05591v1)

新增 UltraDomain 与跨域 QA 的可核检索对照，早期项目已公布记忆线索—检索—Reader 路径。 [New #483](https://web.archive.org/web/20240910025141id_/https://arxiv.org/list/cs/new#item483)。 作者项目 changelog 把 09-01 项目、09-03 Mistral 记忆模型、09-09 笔记本与 09-10 技术报告分列。[作者记录](https://github.com/VectorSpaceLab/MemoRAG/blob/main/README.md)。本次只取 arXiv New #483 的 exact v1 §2.1–2.3、§3.1–3.4 Tables 6–7：长上下文记忆生成线索，原语料 retriever 独立读证，最终模型再答。有限同生成器 UltraDomain 对照和跨域 QA 各验，记忆写入/线索/向量索引与 Reader 全路径费用未按任意服务测量。v2 是 [09-11 原榜 Replacement #628](https://web.archive.org/web/20240911015727id_/https://arxiv.org/list/cs/new#item628)，不反写当前结果。
Ch76「表示目标可以来自生成，但生成文本不成为检索事实」及 online pipeline 已分开 query 提案与证据，保本报告为先读全局记忆的功能实例。

## 5. 缺口与下一步

- 已隔离的历史目录缺口见 §2 及 [发现记录](../_sources/daily-20240911/DISCOVERY.md)。Google Research、FAIR、Z.ai、Seed、ERNIE、MiniMax 如补到 2024-09-10 官方日期切片或具名原件，按各源所在行重开。停用的 Hunyuan 全来源和已知身份，保持用户指示，单独需用户明确恢复；同一已停 OpenReview 身份保持停止。
- **本窗终态保留项**。Workspaces [官方 API 日志](https://platform.claude.com/docs/en/release-notes/overview#september-10-2024)只有 09-10 日期；09:07:30Z 官方目录回放未显示，18:01:34Z 正文可见，现有正证跨过本窗 16:00Z 截止时刻。迁移正文日期和内部编辑字段也无法限定发布归属。只有带时区的官方同期公开记录，或在边界前已稳定可读的官方正文，才能在 §2 定点重开；较迟的精确证据落其他日则只向对应日交接。本项和以下已隔离来源不用于正面证据、Books 或无遗漏断言。
- CogVideo I2V 草稿 [b43951a](https://github.com/zai-org/CogVideo/commit/b43951addd04040f33b2ac7536b3d1f0db876638) 现可读但没有当日发布证据，原提交时间不能替代公开日期。可接受精确同 SHA 的公开推送、PR、档案或当期作者发布；单独定点重开。09-19 权重不是本日替代证据。
- 窗外归属：Meta 冷却页公开时间字段落 09-11 BJT 且为 HVAC 外域，CogVideo #261 09-11 合并及 09-12 括号修正各自为次窗事件，MemoRAG v2 见 09-11 第 628 位。只在对应日报核有无需要恢复的实质差额。

## 6. 复核

复核者：Codex 主会话（非作者）与 Codex `weekly_org`（非作者，重要修订）。

结论：通过

核对目标日原榜和相邻快照的 578／79／442、来源的实际停止点及 34 个首次正文、MemoRAG 技术报告、CogVideo 的原 PR 和兼容说明。复核者另读 22 个拟收修订的相邻精确版本，确认保留 20 项，收窄 PointLLM、MQuAKE、HowToCaption、Animate3D、扩散误差分解、ChatQA 2 等差额，移出无实质变更的成对题偏差评价与视频时段定位。修正了语料对照的训练预算、LoCa 的概率条件以及 DSI 实测与模拟的边界。Workspaces 改入日期保留项，旧 Late Chunking 同核证据不重复。

排除抽核包括撤回的 Binding、Diffusion-Occ 与另一 ID 的信息抽取、无差额的 MiniCache／Seq1F1B／OD-VAE／RAGLAB，以及按来源查了 OpenAI 落地活动、Meta 冷却、Qwen 文档与 Apple 产品边界。受控题摘与排除记录补核 #9、#17、#39、#78、#268、#408/#438、#492；其余宽入口未逐项验收。已停止入口和当期日期缺口保持 §5 隔离。

Ch54 由非作者读 exact §IV/V/VI 并核写前及实际落盘；工作树快照只新增一段及空行，查回原有近存论证和 GPU partial 衔接，index 保持 `a9db98d3`。最终 V3、4 个 Markdown 文件的 33 个本地引用、工作树与 index diff 空白检查通过。
