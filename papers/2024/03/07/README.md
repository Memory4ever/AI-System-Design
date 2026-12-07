# Daily Research — 2024-03-07

**规范：** V3
**窗口：** 2024-03-06 ～ 2024-03-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:30:34+08:00

## 1. 结论

三个取舍最值得保留：共享图文注意力的读域不等于共享生产 Q/K/V 和消费结果的参数；同一组题上，多数投票的 calls 越多不必然越准；同一种评分协议中训练出来的 judge 不经新协议验收，不能直接接手发布门槛。Ch24 已加入第一条与共享权重、单向 cross-attention 的具体比较；后两条按实际 owner 的已有机制保留。

原榜的 684 行是全 CS 的发现背景（非去重、非筛选分母）。本窗依相关主题查 New/Cross/Replacement、具名机构和 HF 查漏，仅把有机制、设计反例或测量差额者纳入。表中 41 个唯一家族：30 项标准审阅、11 项深入审阅（其中 8 项只核对修订差额、不重复评分）。实际整合 1 项、已有覆盖 4 项（投票、judge、工具评估、Qwen 模板），余为报告证据；不把限定实验当复现或生产结论。已隔离的外部原件及授权限制见 §5。

## 2. 来源覆盖

[当日发现依据、查询和筛选](../_sources/daily-20240307/DISCOVERY.md)；以下只断言约定切片，未扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 研究目录及 2024-03-04～07 模型/训练/系统具名检索；[03-05 公司说明](https://openai.com/index/openai-elon-musk/)非技术，[Sora 技术报告](https://openai.com/index/video-generation-models-as-world-simulators/)窗外 | 已检查 | 本窗约定切片未见新增 |
| SRC-ANTHROPIC | [档案](https://www.anthropic.com/news?subjects=alignment)与 03-04 Claude 3、03-13 Haiku 原页夹住窗口，检查模型与可靠性 | 已检查 | 本窗未见独立新技术事件 |
| SRC-GOOGLE-AI | [Google Research 2024-03](https://research.google/blog/2024/03/)、DeepMind 原始项目及当天原榜；RT-Sketch 同族已分早期正文和本窗评价修订 | 已检查 | 仅覆盖具名项目及主题 |
| SRC-META-AI | [官方 Blog 第 8 页](https://ai.meta.com/blog/?page=8)及 [DP-Cap 正式项目](https://github.com/facebookresearch/dpcap)回对当天原稿；Wukong 范围外 | 已检查 | 旧 Publications 页不可用，用具体作者原文与 Blog 切片，不断言其档案完整 |
| SRC-QWEN | [旧博客与 Publication](https://qwenlm.github.io/)；Qwen1.5、Qwen-VL 具名主分支本窗复算；实际 LlamaIndex 模板修订 1 项 | 已检查 | 只代表具名范围 |
| SRC-DEEPSEEK | 官网与早期 LLM/Coder/MoE/Math/VL 的主分支窗口、论文/发行边界 | 已检查 | 仅具名范围，未见合格新事件 |
| SRC-MOONSHOT | 官方平台 Blog、Moonshot-v1 回溯、GitHub 具名历史及中英文长上下文/系统查询 | 受阻 | 当前入口未能复原 2024 年 3 月对应官方发布条目；见 §5 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不读官方入口及不可分割或完全等价材料 | 受阻 | 授权范围排除，不记零；见 §5 |
| SRC-ZAI | 研究首查页、官方发布说明；ChatGLM3/CogVLM/CogAgent 和 THUDM/LongAlign 暂定范围准确到 BJT commits | 已检查 | 历史官网目录不完整；具名仓库未见窗内实质变化 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers) 的 `publish_year=2024`，US locale `0→20→40` 到无下一页；47 行实际可见，末页跨窗；官方 Blog 补查 | 已检查 | 后端 total=52 与实际显示数不同，只对可见出版目录作判断 |
| SRC-BAIDU-ERNIE | 官方技术 Blog、ERNIE Releases 和代码 `develop` 主支精确日窗、官方历史文档 | 已检查 | 当前页面不能证明所有 2024 Blog 历史，具名技术切片未见 |
| SRC-XIAOMI-MIMO | [MiMo 正式研究项目](https://github.com/XiaomiMiMo/MiMo)及官网；该来源对象 2025 年起 | 不适用 | 无 |
| SRC-MINIMAX | 官方中英 Blog、Agent Tech Blog、MiniMax-01 日窗及 2024 abab 技术定点 | 受阻 | 官方 2024 年 3 月存档没有在现有入口复原；见 §5 |
| SRC-ARXIV | [原始公告回放](https://web.archive.org/web/20240306021411id_/https://arxiv.org/list/cs/new)，New 363、Cross 51、Replacement 270；仅主线主题、12 个分类切片与边界标题补检 | 已检查 | §5 的个别归属未定材料不支持正面结论 |
| SRC-OPENREVIEW | RT-Sketch：早期 ICLR 来源只为定点判先公开和同族修订；MaskDiT 仅定点核对 TMLR 关系；其他会议全站未触发 | 已检查 | 暂停的指定入口及完全等价材料未查；见 §5 |
| 补检：[Hugging Face Daily Papers](https://huggingface.co/papers/date/2024-03-06) | 当日索引 10 行回原榜，核身份/补题名，不作首公开来源 | 已检查 | 非完整候选集 |
| 表外：[Stability AI](https://stability.ai/research/scaling-rectified-flow-transformers-for-high-resolution-image-synthesis) | SD3 02-22 预告、03-05 博客与 landing、03-06 公开榜与 exact v1 的同族不同事件 | 已检查 | 作者 landing 通向 arXiv，不证明更早有完整 PDF；详见发现记录 |
| 表外：[Center for AI Safety](https://safe.ai/blog/wmdp-benchmark) | WMDP 具名技术说明和 arXiv 的版本归属定点 | 受阻 | 原始首发时间界/同正文可取得性见 §5；不作正面证据 |

没有当窗新会议批次、规则/评测轮次或明确的外部代码发布触发；具名按需判断见发现记录。以上不递归扩扫机构全年研究。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ATP: Enabling Fast LLM Serving via Attention on Top Principal Keys](https://arxiv.org/html/2403.02352v1) | 2024-03-06 | 用输入序列的主成分代替 token 级 K/V，必须重验秩、重构与实际解码成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems](https://arxiv.org/html/2403.02419v1) | 2024-03-06 | 异质题目混合可让同一多数投票策略随采样预算非单调；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#selector-也要先证明正确性信号可读) |
| [How does Architecture Influence the Base Capabilities of Pre-trained Language Models? A Case Study Based on FFN-Wider Transformer Models](https://arxiv.org/html/2403.02436v1) | 2024-03-06 | 预训练同分不保证拓宽 FFN 后的分布外与 few-shot 能力不变；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [On Latency Predictors for Neural Architecture Search](https://arxiv.org/html/2403.02446v1) | 2024-03-06 | 按已知设备/新设备的操作时延相似性难度定义迁移分层，不用手拣设备代表泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Enhancing LLM Safety via Constrained Direct Preference Optimization](https://arxiv.org/html/2403.02475v1) | 2024-03-06 | 用显式代理成本上界区分固定加权的偏好优化与带反馈控制的约束优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Trial and Error: Exploration-Based Trajectory Optimization for LLM Agents](https://arxiv.org/html/2403.02502v1) | 2024-03-06 | 以同任务的失败轨迹给成功示教增加对比监督，改变只模仿成功的采集策略；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Differentially Private Representation Learning via Image Captioning](https://arxiv.org/html/2403.02506v1) | 2024-03-06 | 同隐私预算下比较 caption 目标和原视觉表示目标、数据规模与批量，而非把低可用性视为必然；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SPUQ: Perturbation-Based Uncertainty Quantification for Large Language Models](https://arxiv.org/html/2403.02509v1) | 2024-03-06 | 问题等价扰动可揭示同 prompt 重采样看不到的过度置信；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Geometric Dynamics of Signal Propagation Predict Trainability of Transformers](https://arxiv.org/html/2403.02579v1) | 2024-03-06 | 将前向 token 几何塌缩和反向梯度失稳拆成两个初始化可测条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Finetuned Multimodal Language Models Are High-Quality Image-Text Data Filters](https://arxiv.org/html/2403.02677v1) | 2024-03-06 | 用分项监督替代单一 CLIPScore，筛选应按下游再训练收益与成本验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](https://arxiv.org/html/2403.02691v1) | 2024-03-06 | 防御评价要分开拟议工具行为、调用有效性与真实执行效果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从运行证据到逐项声明先证明支持再估计置信) |
| [Privacy-Aware Semantic Cache for Large Language Models](https://arxiv.org/html/2403.02694v1) | 2024-03-06 | 对语义复用，用户隔离与错命中要单独计，不把相似度当等价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CURATRON: Complete Robust Preference Data for Robust Alignment of Large Language Models](https://arxiv.org/html/2403.02745v1) | 2024-03-06 | 把偏好比较图缺边、污染和恢复误差显式化，避免直接进 DPO；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [In-Memory Learning: A Declarative Learning Framework for Large Language Models](https://arxiv.org/html/2403.02757v1) | 2024-03-06 | 区分写入可修订自然语言经验与持久权重学习，测试跨 episode 的真实复用；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EasyQuant: An Efficient Data-free Quantization Algorithm for LLMs](https://arxiv.org/html/2403.02775v1) | 2024-03-06 | 无校准样本时分别处理权重离群值和普通值重构区间，不能只最小化误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PromptKD: Unsupervised Prompt Distillation for Vision-Language Models](https://arxiv.org/html/2403.02781v1) | 2024-03-06 | 共享冻结文字类别向量，使学生只对齐视觉侧 logits，却依赖目标域无标样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [An Empirical Study of LLM-as-a-Judge for LLM Evaluation: Fine-tuned Judge Models are Task-specific Classifiers](https://arxiv.org/html/2403.02839v1) | 2024-03-06 | 同评审协议高准确不授跨 pointwise/pairwise 或多轮的判分许可；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rubric-冻结词面证据门与校准不是同一保证) |
| [Enhancing Conceptual Understanding in Multimodal Contrastive Learning through Hard Negative Samples](https://arxiv.org/html/2403.02875v1) | 2024-03-06 | 与随机错误对不同，近邻文本扰动提高细粒度可辨性且可能损一般检索；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MathScale: Scaling Instruction Tuning for Mathematical Reasoning](https://arxiv.org/html/2403.02884v1) | 2024-03-06 | 先抽取概念图再重组训练题，评估规模和内容控制是否分别有效；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TaylorShift: Shifting the Complexity of Self-Attention from Squared to Linear (and Back) using Taylor-Softmax](https://arxiv.org/html/2403.02920v1) | 2024-03-06 | 同一近似核可按序列与 head 维度选择两种收缩顺序，交叉点依实现；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On the Asymptotic Mean Square Error Optimality of Diffusion Probabilistic Models](https://arxiv.org/html/2403.02957v1) | 2024-03-06 | 区分反向条件均值的点估计与给每一步重新采样的生成分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MADTP: Multimodal Alignment-Guided Dynamic Token Pruning for Accelerating Vision-Language Transformer](https://arxiv.org/html/2403.02991v1) | 2024-03-06 | 拿跨模态一致性参与分层剪 token，不能由单路注意力决定双方是否还需该证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Feast Your Eyes: Mixture-of-Resolution Adaptation for Multimodal Large Language Models](https://arxiv.org/html/2403.03003v1) | 2024-03-06 | 把高分辨率细节装进低分辨率流而不把全部高分辨率 token 送入 LLM；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Case for Evaluating Multimodal Translation Models on Text Datasets](https://arxiv.org/html/2403.03014v1) | 2024-03-06 | 图注翻译高分与真实使用视觉、复杂文本翻译是三种测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [OPEx: A Component-Wise Analysis of LLM-Centric Agents in Embodied Instruction Following](https://arxiv.org/html/2403.03017v1) | 2024-03-06 | 用替换/真值组件定位感知与低层执行，而不从最终失败直接归咎 planner；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [NaturalSpeech 3: Zero-Shot Speech Synthesis with Factorized Codec and Diffusion Models](https://arxiv.org/html/2403.03100v1) | 2024-03-06 | 将内容、韵律、音色、声学细节的表示和条件注入分开，区分 codec 得益与生成范式得益；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoGenesis: A Framework Collaborating Large and Small Language Models for Secure Context-Aware Instruction Following](https://arxiv.org/html/2403.03129v1) | 2024-03-06 | 端云分工改变哪些上下文跨边界，须验草稿/概率接口和隐私声明；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Design2Code: How Far Are We From Automating Front-End Engineering?](https://arxiv.org/html/2403.03163v1) | 2024-03-06 | 视觉近似、元素召回、布局与验收可替代性需分开衡量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MOKA: Open-Vocabulary Robotic Manipulation through Mark-Based Visual Prompting](https://arxiv.org/html/2403.03174v1) | 2024-03-06 | 把 VLM 的图像空间 affordance 变成控制器可验证的局部约束，而非直接端到端动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Behavior Generation with Latent Actions](https://arxiv.org/html/2403.03181v1) | 2024-03-06 | 由固定 k-means 类切换到分级可学动作码本再预测残差，区别捕获模式和控制预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How Well Can Transformers Emulate In-context Newton's Method?](https://arxiv.org/html/2403.03183v1) | 2024-03-06 | 区分 Transformer 可表达二阶求解迭代与常规模型从数据实际学到该算法；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Scaling Rectified Flow Transformers for High-Resolution Image Synthesis](https://arxiv.org/html/2403.03206v1) | 2024-03-06 | 本次全文事件证实模态专用权重与共享 attention 读域可分离；以及时间采样不是推理步数；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#多通道统一后条件角色与输出角色仍需声明) |
| [RT-Sketch: Goal-Conditioned Imitation Learning from Hand-Drawn Sketches](https://arxiv.org/html/2403.02709v1) | 2024-03-06 | 同族早稿后的重要修订；新增异人画草图与独立对齐评分，不重复评分 | 深入完成 | 仅报告 |
| [Fast Training of Diffusion Models with Masked Transformers](https://arxiv.org/html/2306.09305v2) | 2024-03-06 | 重要修订；新增 512² 以及训练速度/显存和质量固定对照，不重复评分 | 深入完成 | 仅报告 |
| [VILA: On Pre-training for Visual Language Models](https://arxiv.org/html/2312.07533v3) | 2024-03-06 | 重要修订；新增 full FT 与 LoRA 适配差额评估，不重复评分 | 深入完成 | 仅报告 |
| [LoRAMoE: Alleviate World Knowledge Forgetting in Large Language Models via MoE-Style Plugin](https://arxiv.org/html/2312.09979v3) | 2024-03-06 | 重要修订；新增局部平衡约束强度的敏感性实验，不重复评分 | 深入完成 | 仅报告 |
| [Can It Edit? Evaluating the Ability of Large Language Models to Follow Code Editing Instructions](https://arxiv.org/html/2312.12450v4) | 2024-03-06 | 重要修订；补 Commits2023FT 训练比较并分开任务通过与多写代码，不重复评分 | 深入完成 | 仅报告 |
| [GroundingGPT: Language Enhanced Multi-modal Grounding Model](https://arxiv.org/html/2401.06071v5) | 2024-03-06 | 重要修订；新增粗到细三阶段拆分与数据臂比较，不重复评分 | 深入完成 | 仅报告 |
| [Making Flow-Matching-Based Zero-Shot Text-to-Speech Laugh as You Like](https://arxiv.org/html/2402.07383v2) | 2024-03-06 | 重要修订；加入细粒度控制与 30 样本人评，不重复评分 | 深入完成 | 仅报告 |
| [Recursive Speculative Decoding: Accelerating LLM Inference via Sampling Without Replacement](https://arxiv.org/html/2402.14160v2) | 2024-03-06 | 重要修订；附录补低 budget 下新旧方案反转，不重复评分 | 深入完成 | 仅报告 |
| [Qwen1.5 LlamaIndex 使用说明：ChatML framing 修正](https://github.com/QwenLM/Qwen3/commit/98f2d25b54b2716c11dce1b461974732b20f3cd6) | 2024-03-06 | 已存在模型的序列化示例改正，调用者应绑定模型模板而不是复用其他模型的 role 标记；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md) |

## 4. 证据与知识整合

除注明精确修订或官方 patch，判断只限当时的 v1。时延/训练数为作者特定对照；不把本次文本审阅当作模型运行或实验复现。

### [ATP: Enabling Fast LLM Serving via Attention on Top Principal Keys](https://arxiv.org/html/2403.02352v1)

v1 §3–5、Fig. 2–4、Table 4、§7。对每层输入作低秩分解，得主表示后投影得到主 K、V，查询仍对应原位置（重构 Q）；这是换 attention 对象，不是删去一部分原 token 的等价缓存。Fig. 4 固定主秩 128 对照长度 512–8192 的 attention 计时；秩若随序列增长，不能承诺线性。BERT 全参适配，Llama2-7B/13B 做 Q/K/V LoRA，BoolQ 7B 原模型 0.795、1/2 0.791、1/4 0.763；MMLU/BoolQ 只读首答选项分数。没有同质量下逐 token 增量 SVD/因果缓存更新协议、持续多轮输出、服务 p95 或端到端对照；硬件、精度、batch/concurrency/SLO 对所引 attention 图 Not Disclosed。章节不采用为缓存替代或 serving 性能。

### [Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems](https://arxiv.org/html/2403.02419v1)

v1 §3.1–3.3、§4.1–4.4、§5.1–5.5、Figs. 1–2/5–7。每题固定正确率、i.i.d. 重复时，二元简单多数会分别放大高于和低于阈值者的原方向；混合难度在不同票数下速率不同，可形成倒 U、反向或单调。合成 bi-level 是可解近似；GPT-3.5-turbo-0125 在 MMLU 三切片上变化不同，college math 和 business ethics 有内部最优，不是所有题随票数变差；随机 few-shot 以重复采样条件为前提。重采同一题不是独立任务数量，不能读作真实请求 P95；单次调用 token/时延与部署负载未披露。Ch20 已有正确 mode 支持与困难题 modal-wrong、独立 verifier 的回退；Ch66 已另承载整条 odd-budget 评价曲线，不重复写。

### [How does Architecture Influence the Base Capabilities of Pre-trained Language Models? A Case Study Based on FFN-Wider Transformer Models](https://arxiv.org/html/2403.02436v1)

v1 §§2.2–2.3、3/5–7、Figs. 3/8、Tables 1–3。按预训练步数与预训练成绩分别对齐，BERT/GPT 的 FFN 更宽分支仍可在 OOD、迁移或 few-shot 退；CAA 改内外 FFN 及 MHA 直通以调分工，再取 CEA，在有限 MoE 对照也有缓解。贡献率是 MI/token-prediction 的读出，不是可任意设计时直接指定的因果量；同预训练 loss 不等同训练总 FLOPs、同算力或 scaling 定律。所测模型尺度内的反例，正文保留供比较，不从中采固定宽度比。

### [On Latency Predictors for Neural Architecture Search](https://arxiv.org/html/2403.02446v1)

v1 §§3–6、Tables 1/2/6–8、App. Tables 23–26：从跨设备排名相关性构造困难迁移，使用 operation-conditioned device embedding、目标硬件少量实测和样本选择。NB201/FBNet 的 11/12 改善指 Spearman 排名相关；MetaD2A 例的墙钟是 CIFAR-100 网络搜索而非推理请求，batch 改变也被当成不同设备配置。训练/目标设备标定都付费；没有 LLM 调度或端到端 SLO 保证。

### [Enhancing LLM Safety via Constrained Direct Preference Optimization](https://arxiv.org/html/2403.02475v1)

v1 §3/Alg. 1、§4 Table 1、附录和局限：DPO 更新与非负乘子的成本反馈分开，仍依赖两个预训练 preference 预测器，更新需采样。Llama-2-7B LoRA、单 A100 40GB；BeaverTails 评估 2,000 prompts 每题 5 生成、同评价预测器读 reward/cost；Beaver 发布模型的出身/训练预算并非等臂。作者所约束的是此代理的期望，成本方差大，不是逐回答或部署安全保证。

### [Trial and Error: Exploration-Based Trajectory Optimization for LLM Agents](https://arxiv.org/html/2403.02502v1)

v1 §§2–4，Tables 2/4/5：行为克隆先解决冷启动，再用自身 rollout 产生的失败和同任务成功形成偏好对，按轮离线 DPO；WebShop/ALFWorld 的回报协议不同，主底座 Llama-2-7B-Chat，另有 13B/Mistral。与 SFT/BoN/RFT/PPO 的作者对照及 pairing 消融支持该局部路径；未匹配全采样/交互成本，self-play 仍需可评分的成功信号。不把模拟环境分数当真实执行能力，也不用其科学模拟任务外推。

### [Differentially Private Representation Learning via Image Captioning](https://arxiv.org/html/2403.02506v1)

v1 §§3.1–3.2/4、Figs. 1–4、Tables 2/4/9。相同 233M 子集/隐私预算下 caption 监督给学习到的视觉特征更丰富梯度；DP-SGD 仍逐样本裁剪并核算噪声，较大逻辑批、工程减少逐样本梯度成本、合成初始化都与任务一起影响结果。随机初始化和等预算 ViP 对比、线性探针/数据量/隐私预算消融只支持此协议；ImageNet 探针不是对单个用户、全下游或发布全链的 DP 声明。

### [SPUQ: Perturbation-Based Uncertainty Quantification for Large Language Models](https://arxiv.org/html/2403.02509v1)

v1 §§2–4 Fig. 2、Table 3、Limitations。对原提示的释义和温度改变采样，用答案相似度和 prompt 相似度聚合，目标是校准原问的正确概率。GPT/PaLM 五个 API 模型、四个 QA 数据集的 ECE 对照中常优于仅重采样；开放式的相似/评分规则与二分类不同；超参需要有标开发集，改写与采样、聚合均费，不将 prompt 敏感性等同可识别的 epistemic uncertainty 或事实验证。

### [Geometric Dynamics of Signal Propagation Predict Trainability of Transformers](https://arxiv.org/html/2403.02579v1)

v1 §§2–5、Figs. 2/4–7。对随机初始化深 Transformer 的对称 token 几何和大宽度近似做前向角度、反向梯度两个 Lyapunov 指标；有/无因果 mask 的数值相界不同，不能共享临界值。Food-101 的 16 层模型、15 epochs 的测试 loss 边界支持联合诊断，而单个指数近零并不足够；图像分类实际训练和理论简化适用域不同。不把作者条件当所有 LLM 的充要定理、默认初始化或跨 scale 预测。

### [Finetuned Multimodal Language Models Are High-Quality Image-Text Data Filters](https://arxiv.org/html/2403.02677v1)

v1 §§3–4、Tables 1–5、Fig. 4：以图文匹配、物体细节等不同评分监督微调 MLM；选取策略和筛选比例分别可变。DataComp 中训练算力约定固定，Medium/Large CLIP、BLIP2 下游对照和有限人工评分支持数据过滤作用；教师标注、筛库前向为新增账项，等训练 budget 不是等全链预算，评价标签也不是真实数据权利证据。不采用通用模型打分替代筛选规范。

### [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](https://arxiv.org/html/2403.02691v1)

v1 §§2.1/2.3、§3.1–3.2 Table 3、附录有效率图（仅防御评价）。1,054 基准格/30 个不同模型或配置在特定受控接口测的是拟议动作和判别，对照受格式有效率、角色消息与模拟工具条件影响；不会启动真实动作，未见生产授权控制、权限隔离或实际损失。章节已有明示无调用基线、有效分母、调用前/后分别测量，不重复写；不传播攻击负载、示例、复现或操作路径。

### [Privacy-Aware Semantic Cache for Large Language Models](https://arxiv.org/html/2403.02694v1)

v1 §§3–4，Figs. 5–8、Table 1。MeanCache 把答案表放用户侧，联邦训练相似度表示，再用 PCA 缩短向量；1,000 查询（700 unique/300 duplicate）上 MPNet variant precision 0.72 对 GPTCache 0.52，不能把该构成下 F1 外推为线上可用率。另有 100 请求延迟观测与搜索压缩成本；模型、阈值和本地存储、全局更新泄漏/隐私威胁模型不同，不能从 FL 得到 DP 或跨用户安全。不是 KV Cache，性能缺生产负载、SLO。

### [CURATRON: Complete Robust Preference Data for Robust Alignment of Large Language Models](https://arxiv.org/html/2403.02745v1)

v1 §§3–5 定义及 §§7.2–7.4 Table 1：低秩/BTL、incoherence、每项受损比较数有界等假设下恢复排序；构造缺边和噪声用于五次重建对照，MT-Bench preference 的小范围 DPO 实验只表示部分恢复原排序和作者判分，不证明无伪标签、无系统标注偏差或偏好是客观真值；收集比较数据和补估都付费。

### [In-Memory Learning: A Declarative Learning Framework for Large Language Models](https://arxiv.org/html/2403.02757v1)

v1 §§3.2–3.3/4、HotpotQA 误差附录。用诱导、修订和合并 notes 更新特定任务的经验，不修改底座权重；有限任务用多轮更新对照，作者同时发现注入当前题的格式偏差/复用条件和 notes 难更新。仅证可复用的环境经验可能改善部分任务，不给任意非平稳环境的长期学习保证；完整历史刷新和生成开销存在。

### [EasyQuant: An Efficient Data-free Quantization Algorithm for LLMs](https://arxiv.org/html/2403.02775v1)

v1 §§3–5、Fig. 2、Tables 1–4、§7。少量高精权重保留索引/值，剩余权重拟合量化区间；仅剪区间或仅分出离群点都不是同等替代。LLaMA 家族/BLOOM perplexity 与零样本对 RTN/GPTQ，另用 A100 计离群处理开销，不同模型/bit 有退化。数据无关并非泛化保证，离群索引、反量化 kernel、激活精度和全请求吞吐必须分账，作者制备速度不等 serving 提速。

### [PromptKD: Unsupervised Prompt Distillation for Vision-Language Models](https://arxiv.org/html/2403.02781v1)

v1 §3.2 Fig. 3、§4 Tables 1–7、Limitations。教师用少量域标签训练，大 CLIP 的文字类向量预计算后双方共享，以 logits KL 教学生视觉编码和 prompt；推理沿用文字类向量。11 数据集 base→novel、跨数据集是可看目标域无标数据的 transductive 设置，域外会受训练样本支持限制；另有 teacher 成本，不能写为全程无标签或任意文本检索蒸馏。

### [An Empirical Study of LLM-as-a-Judge for LLM Evaluation: Fine-tuned Judge Models are Task-specific Classifiers](https://arxiv.org/html/2403.02839v1)

v1 §2.1–2.3 Tables 1–6、App. A 与 Limitations。四组公开评审训练集上的 Vicuna-7B 生成头和分类/回归头，另比较 DeBERTaV3-large，固定训练人口时分类头能力可相近；Auto-J 的长输入使 DeBERTa 512 窗受限。pairwise↔pointwise 转换、MT-Bench 多轮迁移与 LLMBar 表面质量干扰是三种不同评价；GPT-4-0613 在所测多协议中更稳，但只是对照，不是通用真值。章节已要求冻结角色、证据与 rubric，跨协议/域要独立验证后才能放行，保留本文分类头与生成头证据供报告。

### [Enhancing Conceptual Understanding in Multimodal Contrastive Learning through Hard Negative Samples](https://arxiv.org/html/2403.02875v1)

v1 §§3–6、Fig. 4、Tables 3–5。合成词项置换作为 InfoNCE 难负例，另造视觉反事实 InpaintCOCO。训练中的颜色、对象等切片与普通 COCO 检索有不同 trade-off；生成器可能引入伪影或不真实属性，重写文本也可误伤真同义。判断采用同一原 CLIP 继续训练的细粒度/粗粒度双评，不外推为通用理解提升。

### [MathScale: Scaling Instruction Tuning for Mathematical Reasoning](https://arxiv.org/html/2403.02884v1)

v1 §§3–5、Fig. 3、Tables 5–8。seed 题抽取 topic/知识点、按图采样组合 GPT 生成，LLaMA-2/Mistral 训；25K 对照检概念抽取、5K 对照检答案验证，另有 Fresh-GaokaoMath。生成数据含重复/验证器误判风险；2M 对多数基线训练数据来源和预算不齐，不能将榜单差全归概念图，更不能保证全量去污染或跨领域 scaling。

### [TaylorShift: Shifting the Complexity of Self-Attention from Squared to Linear (and Back) using Taylor-Softmax](https://arxiv.org/html/2403.02920v1)

v1 §3、§4 Figs. 1–2、Tables 2–4/6。二阶 Taylor-softmax 不等指数 softmax；线性形式先做 expanded features 的 K/V 聚合，feature 维数取决于 head 宽，短序列可用普通二次收缩。作者图像/分类和合成长序列条件显示长度的显存与时间 crossover 不同；不能把约 800/1700 当现代 serving 的固定阈值，或用其替代普通 softmax 的 decoder/KV 证据。

### [On the Asymptotic Mean Square Error Optimality of Diffusion Probabilistic Models](https://arxiv.org/html/2403.02957v1)

v1 反向均值方案、渐近定理、Figs. 2–6。固定观测与理论假设下，所分析确定性反向估计器在扩散步数增加时逼近 MSE 最优条件均值；合成 GMM 和 MNIST 拟合 GMM 只是数值验证。并不说明有限步、近似网络或一般条件模型达标；去重采样有助点估计不等保生成多样性，也不能覆盖任意 sampler。

### [MADTP: Multimodal Alignment-Guided Dynamic Token Pruning for Accelerating Vision-Language Transformer](https://arxiv.org/html/2403.02991v1)

v1 方法 Fig. 2、BLIP/NLVR2 Tables 2–4、检索/问答 Tables 5–7。先学习两模态一致性的表示，再每输入/层决定保留比例；等 target GFLOPs 对照显示较单路固定策略更保局部质量，激进剪枝仍损精度。可变序列需计索引/堆叠/调度费用，不把 80% GFLOPs 降幅当实测延迟、所有图文模型通用或无损。

### [Feast Your Eyes: Mixture-of-Resolution Adaptation for Multimodal Large Language Models](https://arxiv.org/html/2403.03003v1)

v1 Figs. 2–4、Tables 1–3：双视路，高分辨率特征经混合 adapter 并到低分辨率路径，控制 LLM 序列。固定约 760² 的模型变体及 TextVQA 的分辨率对照支持识细节与输入 token 的取舍；保留额外视觉 encoder 及融合开销，训练时长/零样本速度不可无视分辨率、设备、采样和端到端负载。不是高频细节全保或迁移到任意 encoder。

### [The Case for Evaluating Multimodal Translation Models on Text Datasets](https://arxiv.org/html/2403.03014v1)

v1 Fig. 1、Table 1：CoMMuTE 的视觉歧义对照、Multi30k 短图注和 WMT news 长句用于不同判断；Gated Fusion/RMMT 在传统图注上可接近，但文本域和同范式区别扩大，说明一类得分不能授另一类能力。仅限所测翻译任务与语对，不将其榜分外推为 MLLM 能力；按适用处境才采用这种分账。

### [OPEx: A Component-Wise Analysis of LLM-Centric Agents in Embodied Instruction Following](https://arxiv.org/html/2403.03017v1)

v1 Fig. 1、Tables 1–4 及 Limitations。Observer/Planner/Executor 的可换接口支持 stronger perception、GT segmentation/depth、低层技能等消融，ALFRED unseen 的失效分布不是三个组件互相独立的因果量；额外训练匹配对照和 TextWorld 协作是不同实验。局部模拟结果有诊断价值但不证真实机器人安全或任意模块可替换。

### [NaturalSpeech 3: Zero-Shot Speech Synthesis with Factorized Codec and Diffusion Models](https://arxiv.org/html/2403.03100v1)

v1 Figs. 1–3、Tables 1–6：FACodec 分组量化/残差信息，生成器先持续时长，再依序生成韵律、内容与细节，音色由提示条件给入。LibriSpeech/RAVDESS 的多指标、factorization/CFG 消融和 AR 版 VALL-E+F 对照支持不只有 diffusion 的收益；条件泄漏、次序错误和内测 1B/200K 小时配方不外推语言覆盖或净时延。

### [CoGenesis: A Framework Collaborating Large and Small Language Models for Secure Context-Aware Instruction Following](https://arxiv.org/html/2403.03129v1)

v1 Fig. 3、Tables 1–2、Figs. 4–6 及 Limitations：端上模型保留私有上下文，把不含原文输入的大模型草拟和本地补写、或同一词表的 logits 融合区分；合成个性化指令及两个公开集的质量对照，不是泄漏测量。脱敏原文不等生成元数据无泄漏，logit 兼容/端云通信和本地模型费用未作为生产 SLO 认证，不采用“secure”作保证。

### [Design2Code: How Far Are We From Automating Front-End Engineering?](https://arxiv.org/html/2403.03163v1)

v1 benchmark 与评价条款、Fig. 3–5、Tables 1–4：484 页面截图→渲染以 block 指标、人审可替代性/偏好分别评；强模型仍可漏元素或布局，另一个人评偏好生成也不等与参考功能等价。不同模型、prompt/输入文本的对照并非匹配生成预算，不从静态截图实验批准交互、响应式或前端工程自动化。

### [MOKA: Open-Vocabulary Robotic Manipulation through Mark-Based Visual Prompting](https://arxiv.org/html/2403.03174v1)

v1 §§IV–V、Table I、Figs. 2/4–5 及局限：分子任务后让 VLM 在标记空间提操作点和路点，controller 再把可见点映射为动作；作者四个桌面任务每子任务 10 trials，与 Code-as-Policies/VoxPoser 对照，另分 reasoning/control failures。4-DoF、相机/坐标支持和 10 次切片不证明 6-DoF 泛化或物理安全；不把视觉提示当低层运动权限。

### [Behavior Generation with Latent Actions](https://arxiv.org/html/2403.03181v1)

v1 §3、§4 Tables 1–3/5–7、Fig. 5：先训练残差 VQ-VAE，再用 Transformer 预测离散码和连续修正，和 BeT/BC/迭代 diffusion 比较；条件/无条件成绩、行为模式熵与最终成功不等价。Table 3 的 kitchen 计时是特定 10 步 DiffusionPolicy，真实机器人另表、CPU/GPU 配置不能并合，不取 headline 速度。2024-02-28 的仓库代码与作者回填元数据不是先公开同核心论文全文的证据，见来源记录。

### [How Well Can Transformers Emulate In-context Newton's Method?](https://arxiv.org/html/2403.03183v1)

v1 §3–5 与 Figs. 1/3–6。在线性注意力/ReLU、规定数据及初始条件下构造 logistic regression Newton 近似，两层矩阵逆迭代是子算法而非一步完整求解。与已训练浅/深网络的局部拟合实验对照，分布外非线性偏差仍明显；架构可表达不证实际 Transformer 内部必跑 Newton，也不证明大模型 in-context 通用。

### [Scaling Rectified Flow Transformers for High-Resolution Image Synthesis](https://arxiv.org/html/2403.03206v1)

v1 §§3.1/4/5.1/5.2.3，Figs. 2–4、Table 2。以相同训练环境比较路径/时间采样：较少步有限 RF 占优，25+ 步不是各 RF 采样法都优于 eps/linear；校准训练 t 密度与推理 solver 两套接口。CC12M backbone 比较单组拼接 DiT、文字 CrossDiT、UViT、两/三套 MMDiT：独立 Q/K/V 投影和 MLP，拼接共同注意力再分回；条件 text 不作为图像去噪的输出，更多投影增加 VRAM。Ch24 在 SAT 共享投影与 UniVidX 角色条件之间只吸收中央路径；整套 SD3 最大模型/人评包含 VAE、caption、训练规模等变化，不归到单一块。不从 02-22 预告或 03-05 作者摘要回填 exact-v1 的比较，来源见记录。

### [RT-Sketch: Goal-Conditioned Imitation Learning from Hand-Drawn Sketches](https://arxiv.org/html/2403.02709v1)

v1 §IV、Fig. 4 的 move-near 切片对照 [2023 作者原件](https://rt-sketch.github.io/assets/rt_sketch.pdf) pp. 7–10：旧 H3/H4 已有干扰、歧义对照，且明确未检不同画者；新 v1 由 6 位未参与训练的画者提供线稿，并让 22 名评价者给空间对齐 Likert 分。论文没有说明两组人员是否互斥。只增同类任务/有参考线描的人群鲁棒性证据；不是 22 个控制器独立试验，也不补成自由画风、机器人部署或通用物理可靠性保证。旧论文时间不迁移；无通用新 3D/动作接口，故只保实验记录。

### [Fast Training of Diffusion Models with Masked Transformers](https://arxiv.org/html/2306.09305v2)

v2 §§3–4、Figs. 4–6、Tables 2–3 对 v1 的 256² 主比较：保留 50% mask encoder、decoder 补全和重建辅助目标；新实验增加 ImageNet 512² 栏和 8×A100 80GB 训练同节点的 step/s、显存及匹配 FID 曲线（256 / 1024 batch）。未遮挡调优、CFG、不同 256²/512² steps 和全部采样另计；相同质量下训练费新证据不是部署延迟。此前方法不重复写。

### [VILA: On Pre-training for Visual Language Models](https://arxiv.org/html/2312.07533v3)

v3 附录 Table 9 新增 7B 模型 rank 64 LoRA 与 full FT 对照；v2 已有冻结/视觉接入机制、MMC4-core 对照及视觉专家比较，不能重复计入。作者在所测适配与视觉评测配置下给出全参微调优势，不推导任意 LoRA rank、token/数据等价或巨大模型全参最优。

### [LoRAMoE: Alleviate World Knowledge Forgetting in Large Language Models via MoE-Style Plugin](https://arxiv.org/html/2312.09979v3)

v3 §4.3、Fig. 5 新增对局部平衡约束强度的敏感性比较；χ 为零时只按语言建模目标训练，提供了不用该约束的参照。v2 已有冻结底座、分组 LoRA 专家及对负载的分析，不重复归为本日新机制。局部路由和评测是所用任务下的代理，不能证明知识独立存储、跨域零遗忘或 MoE serving 加速。

### [Can It Edit? Evaluating the Ability of Large Language Models to Follow Code Editing Instructions](https://arxiv.org/html/2312.12450v4)

v4 Tables 2–4 与 EditCoder 数据消融，对 v3 的 benchmark：改动不止格式，新增原训练集与 Commits2023FT/混合的数据量、pass@1、ExcessCode 成对对照。通过测试不等只改必要代码；描述/隐含指令、训练 token 不齐，混合更高不能直接归因某一数据源的样本质量。只保本基准的验收差额。

### [GroundingGPT: Language Enhanced Multi-modal Grounding Model](https://arxiv.org/html/2401.06071v5)

v5 §3.2、§4.2–4.3 Tables 2–8 对 v4。更新其粗到细 S1–S3 的训练说明、视频/目标定位对照和冻结/更新切片；Table 7 的 RefCOCO 对照支持部分参数/训练人口对定位的作用，不能由 7B 参数同阶、POPE/定位指标推广到真实具身指令或通用事实。训练阶段、输入模态和检查点作为整体比较。

### [Making Flow-Matching-Based Zero-Shot Text-to-Speech Laugh as You Like](https://arxiv.org/html/2402.07383v2)

v2 §IV-E/G、Figs. 4–5：在作者中间控制变量上更改时序并加入 DiariST-AliMeeting 切片 30 小样本的 naturalness、similarity、laughter 主观评估；旧稿已有 flow 架构与客观设定。声音分析 proxy 与人评不是一份真值，数据与少数组合限制控制面；不写入通用 flow 主线。

### [Recursive Speculative Decoding: Accelerating LLM Inference via Sampling Without Replacement](https://arxiv.org/html/2402.14160v2)

v2 附录对 RSD-S/RSD-C 与 SD/SpecTr 的 block efficiency/MBSU 同一组表做更正解释：在 Llama2-70B/XSum 与 Chat-70B/Dolly 低 budget，简单 SD 能超过 RSD-C；这是旧阈值的适用反侧，不是改 verifier 正确性或整个方法。依赖 draft 质量、候选 budget 与原模型；MBSU 非实测端到端、没有负载 SLO 保证。

### [Qwen1.5 LlamaIndex 使用说明：ChatML framing 修正](https://github.com/QwenLM/Qwen3/commit/98f2d25b54b2716c11dce1b461974732b20f3cd6)

官方 commit 与 [精确 patch](https://github.com/QwenLM/Qwen3/commit/98f2d25b54b2716c11dce1b461974732b20f3cd6.patch)：仅 1 个 `LlamaIndex.rst`，`completion_to_prompt` 与 `messages_to_prompt` 由通用 role/EOS 拼法改为 Qwen1.5 聊天边界，另有使用说明重排；模型/服务引擎运行代码无改。这证明指南纠正而非回归的效果；未执行旧/新 prompt，不声称线上故障、效果或速度。Ch74 已把模型/tokenizer/chat template 的实际消息序列化作为接口，不另写品牌示例。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- `SRC-TENCENT-HUNYUAN` 与指定 OpenReview 条目 `FDruZlKWUb` 的用户范围不包括；没有访问其官方、镜像、或完全等价材料，没有拿此限制否定其他不相干来源与精确稿。仅在用户显式恢复对应入口后定点重开本站/该 ID，不重跑全天。
- `SRC-MOONSHOT`、`SRC-MINIMAX`：可见官方平台、具名项目和定点检索不能还原本窗完整历史发布列表。恢复对象是各机构 2024-03-06 BJT 的官网历史 feed、Wayback 原页或有精确公开日期的具名官方技术公告；取得后只检查所新增切片。当前不支持“两个来源零命中”或无遗漏。
- [WMDP `2403.03218`](https://arxiv.org/abs/2403.03218v1)：arXiv v1 在本文窗列出；[作者发布](https://safe.ai/blog/wmdp-benchmark)同时显示 03-05 日期及同家族发布表述，但在所见入口没能独立确定时区、当时是否已提供可读同核心全文/测量材料。若取得带 offset 的原发布时间及实际链接原件，或有日期界的独立全文，重开该事件；只允许报告防御测量代理与保留集的适用边界，不采用样本、流程或安全保证。当前不计候选或 Books。

上窗链接仍保留原归属：SD3 02-22 预告及 03-05 技术博客／摘要 landing 不当本日完整稿；RT-Sketch 2023 同核心正文不移入本文，表中仅处理新画者评估差额。两项日期线索不重跑其他日期。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对原榜覆盖、机构限界、41 个最终家族的准入与证据处置、重点修订及代表性排除。终审去除四处把旧版结果误作本日新增的记录，VILA、LoRAMoE 限至新版可定位的新增对照；细目见[发现记录](../_sources/daily-20240307/DISCOVERY.md#替换版只比较影响判断的局部)。Ch24 写后核对实际段落、相邻 SAT/UniVidX 和 v1 §4/§5.2.3；无实现运行或实验复现。V3 单份报告校验和范围内 `git diff --check` 通过；§5 隔离项不作无遗漏承诺。
