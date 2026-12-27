# Daily Research — 2023-05-27

**规范：** V3
**窗口：** 2023-05-26 ～ 2023-05-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T13:53:06+08:00

## 1. 结论

本窗来源、56 个确版候选与实际 Books 已通过独立整日复核：39 个 New、1 个凭联合时界确认的 Cross、16 项重要修订。单样本并行去噪以更多求值换低延迟；张量并行训练则须分开避免重复 collective 与遮蔽其余通信。Ch24、Ch37 的实际段均过独立 POST；机构历史档案缺口按 §5 隔离，不扩张来源覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)当前 1,492 项按 `pubDate` 折算北京时间，本窗零 | 已检查 | 仅可见 News 范围 |
| SRC-ANTHROPIC | [Research 05-27 后邻原页](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见 05-24/05-04，非本窗 | 受阻 | 缺同期研究目录，后邻不证零 |
| SRC-GOOGLE-AI | [当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-25T16%3A00%3A00Z&published-max=2023-05-26T16%3A00%3A00Z&max-results=50)两条：I/O 回顾、通用 DP 聚类；已读核心说明。DeepMind 风险预警 [窗内原档](https://web.archive.org/web/20230525172018id_/https://www.deepmind.com/blog/an-early-warning-system-for-novel-ai-risks)仅记非操作性的研究评估方向，未延伸限制主题。Google Publications 后邻捕获已超窗 | 受阻 | Atom 和单篇 DeepMind 原档不能覆盖两个研究目录；危险主题不逐项跟进 |
| SRC-META-AI | [Newsroom 相邻日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-25T00:00:00&before=2023-05-27T23:59:59&per_page=100&_fields=link,date,date_gmt,title)空、旧 FAIR Research 精确 CDX 空 | 受阻 | 缺具日期的实际技术发布目录 |
| SRC-QWEN | [官方 Qwen 博客](https://qwenlm.github.io/)精确日期 CDX 空 | 受阻 | 缺具日期的官方技术原件 |
| SRC-DEEPSEEK | [官方 DeepSeek](https://www.deepseek.com/)精确日期 CDX 空 | 受阻 | 缺本窗实际技术档案 |
| SRC-MOONSHOT | [官方 Kimi Blog](https://platform.kimi.com/blog)精确日期 CDX 空 | 受阻 | 缺本窗实际技术档案 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，不访问 | 受阻 | 待用户明确解除暂停 |
| SRC-ZAI | [ChatGLM-6B 日期分支](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-25&until=2023-05-27)真正 HTML 200，`commitGroups=[]` | 受阻 | 单分支可判，缺机构目录 |
| SRC-BYTEDANCE-SEED | [2023 年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客按 US/CN 四组 11/0/0/0 至终页，`PublishDate` 精确过滤为零 | 已检查 | 当前目录切片，不改变 #125 的原榜事件 |
| SRC-BAIDU-ERNIE | [ERNIE develop 日期分支](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-25&until=2023-05-27)真正 HTML 200，`commitGroups=[]` | 受阻 | 单分支可判，缺机构目录 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://mimo.xiaomi.com/)可见 MiMo 模型线从 2025 开始 | 不适用 | 仅该模型线 |
| SRC-MINIMAX | [官方 Research Blog](https://www.minimax.io/blog)精确日期 CDX 空 | 受阻 | 缺该窗机构技术档案 |
| SRC-ARXIV | 真实公告 `announced Fri, 26 May 23` 两档同序 760 ID（414/62/284）；辅助注册 914、四页，已按类查漏。初批及具名 24 New、Cross #426 和全部具名 Replace 已裁，真实[作者停止点](../_sources/daily-20230527/DISCOVERY.md#作者范围收口)在单页尾 | 已检查 | 仅项目主题与具名更版，未逐篇通扫全榜，不断言无遗漏 |

## 3. 候选与判断

本窗有界候选表：39 个 New、1 个可联合归窗的 Cross v1、16 项重要修订。56 个家族及相应证据小节已逐项对应，后 24 个 New 分项指出的七处更正已由整日复核者读回。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HyperMixer: An MLP-based Low Cost Alternative to Transformers v2](https://arxiv.org/pdf/2203.03691v2) | 2023-05-26 | 重要修订：新增长度/层归一化与残差布局的交叉对照；不重复评分 | 深入完成 | 仅报告：有限 NLU 验证与调参网格，不宣称一个布局适合所有架构 |
| [Data Curation Alone Can Stabilize In-context Learning v2](https://arxiv.org/pdf/2212.10378v2) | 2023-05-26 | 重要修订：新增域外测试及示例筛选前置耗费；不重复评分 | 深入完成 | 仅报告：两组任务迁移与一次校准过程，不把无需改权重当成无需训练数据或低成本 |
| [TinyStories: How Small Can Language Models Be and Still Speak Coherent English? v2](https://arxiv.org/pdf/2305.07759v2) | 2023-05-26 | 重要修订：固定组合留出做生成实例检验；不重复评分 | 深入完成 | 仅报告：存在性示例，不是组合泛化率或排除记忆的普遍证据 |
| [Late-Constraint Diffusion Guidance for Controllable Image Synthesis v2](https://arxiv.org/pdf/2305.11520v2) | 2023-05-26 | 重要修订：同硬件同解码步数比较实际条件开销、阈值和近似加速；不重复评分 | 深入完成 | 仅报告：测量限所述图像条件和采样器，未证等质量或生产 SLO |
| [FIT: Far-reaching Interleaved Transformers v2](https://arxiv.org/pdf/2305.12689v2) | 2023-05-26 | 重要修订：披露高分辨率示例的实际 patch token 与单测容量口径；不重复评分 | 深入完成 | 仅报告：量尺澄清不改局部/全局计算机制，前日首发不重计 |
| [UniControl: A Unified Diffusion Model for Controllable Visual Generation In the Wild v2](https://arxiv.org/pdf/2305.11147v2) | 2023-05-26 | 重要修订：更明确任务调制何时不改变零初始输出，披露人评协议与反例；不重复评分 | 深入完成 | 仅报告：局部结构与实例的证据，未证明每任务梯度、联合条件或新域鲁棒 |
| [VisionLLM: Large Language Model is also an Open-Ended Decoder for Vision-Centric Tasks v2](https://arxiv.org/pdf/2305.11175v2) | 2023-05-26 | 重要修订：指令及输出条件随机化、新任务训练节奏与 LoRA 的局部对照；不重复评分 | 深入完成 | 仅报告：有限 COCO/ResNet-50 消融，不把低秩适配变成所有开放视觉任务的必要条件 |
| [Investigating the Role of Feed-Forward Networks in Transformers Using Parallel Attention and Feed-Forward Net Design v2](https://arxiv.org/pdf/2305.13297v2) | 2023-05-26 | 重要修订：加入 token 表征聚集与 Attention 残差量级诊断，结果不是新增 GLUE/计时；不重复评分 | 深入完成 | 仅报告：所测编码器的诊断支持，不证明小残差充分或 FFN 只承担一个功能 |
| [Scaling Data-Constrained Language Models v1](https://arxiv.org/pdf/2305.16264v1) | 2023-05-26 | 有限语料下分别核重复、扩参数的边际收益；3+2+3=8 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 区分 Unique Data 与 Repetition](../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账)已处理资源与外推边界 |
| [Voyager: An Open-Ended Embodied Agent with Large Language Models v1](https://arxiv.org/pdf/2305.16291v1) | 2023-05-26 | 在沙盒根据环境反馈写外置可执行技能，重用不等参数更新；3+2+3=8 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 程序记忆的写入责任](../../../../books/part-07-agent/77-memory.md#失败反思先是待审候选不是可直接复用的程序记忆) |
| [Landmark Attention: Random-Access Infinite Context Length for Transformers v1](https://arxiv.org/pdf/2305.16300v1) | 2023-05-26 | 学习块入口筛选再回取 K/V，选择与搬运分别计；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 保留可寻址历史](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)已说明块级代表、回取与可见性 |
| [Parallel Sampling of Diffusion Models v1](https://arxiv.org/pdf/2305.16317v1) | 2023-05-26 | 并发修正同一去噪轨迹而非删步，用额外求值换单样本等待；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Scheduling](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#scheduling并行机会也需要被分配)，实际段已过独立 POST |
| [The False Promise of Imitating Proprietary LLMs v1](https://arxiv.org/pdf/2305.15717v1) | 2023-05-26 | 模仿风格的偏好与未覆盖任务能力不同，窄任务监督仍可增加局部收益；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 Distillation 目标与 Prefix](../../../../books/part-04-training-system/29-sft.md#distillation-不是teacher-越强越好)，保原底座及可信任务验收 |
| [On the Planning Abilities of Large Language Models - A Critical Investigation v1](https://arxiv.org/pdf/2305.15771v1) | 2023-05-26 | 直接生成与经符号搜索、外部检查后的计划表现分开；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 候选与真实提交分责](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实) |
| [Dynamic Context Pruning for Efficient and Interpretable Autoregressive Transformers v1](https://arxiv.org/pdf/2305.15805v1) | 2023-05-26 | 学习何时不可逆移除未来可见 KV，余下缓存与实际吞吐分账；3+2+2=7 | 深入完成 | 仅报告：训练过的 GPT-2 与可扩 batch 的局部对照，不证冻结模型可即插或真实 SLO |
| [Asking Before Action: Gather Information in Embodied Decision Making with Language Models v1](https://arxiv.org/pdf/2305.15695v1) | 2023-05-26 | 通过问询补未观测状态，答复器与轨迹训练均参与结果；2+2+2=6 | 标准完成 | 仅报告：ALFWorld 的指定信息源，不证真实外部信息质量或可执行性 |
| [SPRING: GPT-4 Out-performs RL Algorithms by Studying Papers and Reasoning v1](https://arxiv.org/pdf/2305.15486v1) | 2023-05-26 | 规则文档和问题 DAG 改善沙盒控制，与纯 reward 的基线不共享信息；2+2+2=6 | 标准完成 | 仅报告：有作者问题结构和沙盒文字状态，未证无人工规则或开放环境能力 |
| [Language Model Tokenizers Introduce Unfairness Between Languages v1](https://arxiv.org/pdf/2305.15425v1) | 2023-05-26 | 同内容的 token 比率随词表和脚本变化，字节覆盖亦不等字节数公平；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 多语言中的隐藏不公平](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平) |
| [The Larger They Are, the Harder They Fail: Language Models do not Recognize Identifier Swaps in Python v1](https://arxiv.org/pdf/2305.15507v1) | 2023-05-26 | 用善意代码的改名对照查模型依赖常见符号而非语义；2+2+2=6 | 标准完成 | 仅报告：静态重命名也不是全语义证明，条件似然不等自由执行 |
| [On Architectural Compression of Text-to-Image Diffusion Models v1](https://arxiv.org/pdf/2305.15798v1) | 2023-05-26 | 删除 block 后重蒸馏去噪网络以减每步成本，而非减少步数；2+2+2=6 | 标准完成 | 仅报告：分辨率、训练与完整测量分开，不证等质量或免再训 |
| [Efficient Neural Music Generation v1](https://arxiv.org/pdf/2305.15719v1) | 2023-05-26 | 保留高层顺序建模，再以条件扩散合并部分声学路径；2+2+2=6 | 标准完成 | 仅报告：不同网络求值不可直接换算墙钟；只读论文文字与表格，不获取音频 |
| [Alleviating Exposure Bias in Diffusion Models through Sampling with Shifted Time Steps v1](https://arxiv.org/pdf/2305.15583v1) | 2023-05-26 | 保留更新日程，单独调整去噪器的时间条件；2+2+2=6 | 标准完成 | 仅报告：噪声条件和求解器相互依赖，有限 FID 对照不证无成本通用替换 |
| [Self-contradictory Hallucinations of Large Language Models: Evaluation, Detection and Mitigation v1](https://arxiv.org/pdf/2305.15852v1) | 2023-05-26 | 同上下文两次生成的不相容命题暴露至少一处错误，却不判哪条真；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 检查独立性与可见信息](../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息) |

| [RAND: Robustness Aware Norm Decay For Quantized Seq2seq Models v1](https://arxiv.org/pdf/2305.15536v1) | 2023-05-26 | 权重范数同时进量化尺度和训练约束，实测收益不等部署加速；2+2+2=6 | 标准完成 | 仅报告：同模型语音/翻译小范围及训练出发点 |
| [Q-learning Decision Transformer: Leveraging Dynamic Programming for Conditional Sequence Modelling in Offline RL v4](https://arxiv.org/pdf/2209.03993v4) | 2023-05-26 | 重要修订：一致性重标在不同轨迹任务可能反向，不重复评分 | 深入完成 | 仅报告：普通离线轨迹对照，非偏好训练保证 |
| [Towards Parameter-Efficient Integration of Pre-Trained Language Models In Temporal Video Grounding v2](https://arxiv.org/pdf/2209.13359v2) | 2023-05-26 | 重要修订：追加不同底座及实际训练/评估耗时，两口径分算，不重复评分 | 深入完成 | 仅报告：定位任务独立配置，不以可训参数数推出时延 |
| [A Logic for Expressing Log-Precision Transformers v4](https://arxiv.org/pdf/2210.02671v4) | 2023-05-26 | 重要修订：新增特定浮点表示及最近舍入下的可表示数值边界，不重复评分 | 深入完成 | 仅报告：数学表示与模型假设，不推部署长度 |
| [Improving Zero-shot Generalization and Robustness of Multi-modal Models v2](https://arxiv.org/pdf/2212.01758v2) | 2023-05-26 | 重要修订：层级标签引导的多域比较出现反向，不重复评分 | 深入完成 | 仅报告：同评价族跨域反例，不批准普适提高 |
| [BLOOM+1: Adding Language Support to BLOOM for Zero-Shot Prompting v2](https://arxiv.org/pdf/2212.09535v2) | 2023-05-26 | 重要修订：随机起点和已有预训练的跨语条件拆对照，不重复评分 | 深入完成 | 仅报告：限定语言、训练和不同评价切片 |
| [Minimizing Trajectory Curvature of ODE-based Generative Models v3](https://arxiv.org/pdf/2301.12003v3) | 2023-05-26 | 重要修订：补同配置耦合对照，按 solver 分看 NFE 和 FID，不重复评分 | 深入完成 | 仅报告：小图像协议，步数/评估量/延时不互换 |
| [Cross-domain Compositing with Pretrained Diffusion Models v2](https://arxiv.org/pdf/2302.10167v2) | 2023-05-26 | 重要修订：多对象与更多视角检验合成背景，披露失败边界，不重复评分 | 深入完成 | 仅报告：相机估计和轮廓代理，不代 3D 真值 |
| [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment v2](https://arxiv.org/pdf/2304.06767v2) | 2023-05-26 | 重要修订：同 SFT 起点补 HH-RLHF 的在线/筛选对照，不重复评分 | 深入完成 | 仅报告：不同候选、长度和预算，不将代理分作显著性或真实偏好 |
| [Deriving Language Models from Masked Language Models v1](https://arxiv.org/pdf/2305.15501v1) | 2023-05-26 | 不相容的单点条件分布用双槽 joint 折中，再各自测忠实与拟合；2+2+2=6 | 标准完成 | 仅报告：双 token 联合空间，不外推全句 |
| [Unsupervised Semantic Correspondence Using Stable Diffusion v1](https://arxiv.org/pdf/2305.15581v1) | 2023-05-26 | 逐参考点优化提示嵌入作为另一幅图的读出查询，不训练专用对应网络；2+1+2=5 | 标准完成 | 仅报告：迭代、裁图和对称歧义限制 |
| [RewriteLM: An Instruction-Tuned Large Language Model for Text Rewriting v1](https://arxiv.org/pdf/2305.15685v1) | 2023-05-26 | 区分双向内容保持、编辑幅度与接受指令，合成偏好出现指标反退；2+1+2=5 | 标准完成 | 仅报告：特定 rewrite 人口和代理，不称独立事实 |
| [Score-Based Multimodal Autoencoders v1](https://arxiv.org/pdf/2305.15708v1) | 2023-05-26 | 单模态编码器独立、联合潜变量 score 建模关联，缺少输入会扩大采样；2+2+2=6 | 标准完成 | 仅报告：合成缺模态条件和 score 推理预算 |
| [Knowledge Diffusion for Distillation v1](https://arxiv.org/pdf/2305.15712v1) | 2023-05-26 | 对学生表示做学习型去噪再蒸馏，辅助模块的预算和特征压缩有反侧；2+2+2=6 | 标准完成 | 仅报告：局部视觉训练对照，不泛化至所有 teacher/student |
| [Empowering Practical Root Cause Analysis by Large Language Models for Cloud Incidents v1](https://arxiv.org/pdf/2305.15778v1) | 2023-05-26 | 区分采集 handler、历史根因类别的提案与持出事件的事实验证；2+2+2=6 | 标准完成 | 仅报告：普通防御诊断、一项内部服务和受限标签 |
| [VanillaKD: Revisit the Power of Vanilla Knowledge Distillation from Small Scale to Large Scale v1](https://arxiv.org/pdf/2305.15781v1) | 2023-05-26 | 分数据规模与增强/训练长度看简单方法与复杂蒸馏的反侧；2+2+2=6 | 标准完成 | 仅报告：受测视觉任务和预算，不作大语言模型结论 |
| [Automated Tensor Model Parallelism with Overlapped Communication for Efficient Foundation Model Training v1](https://arxiv.org/pdf/2305.16121v1) | 2023-05-26 | 独立子批遮蔽通信，按输出 collective 截断重算作另一条边界；3+2+3=8 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37 参数、Activation 与 Communication](../../../../books/part-04-training-system/37-tensor-parallel.md#参数activation-与-communication)，实际 POST 通过 |
| [Language Models Implement Simple Word2Vec-style Vector Arithmetic v1](https://arxiv.org/pdf/2305.16130v1) | 2023-05-26 | 以另一个上下文提取的向量替换选中 FFN 输出再接入残差，并用上下文查找作反测；2+2+2=6 | 标准完成 | 仅报告：受测关系、层和模型，不称全网算法 |
| [Surface-Based Retrieval Reduces Perplexity of Retrieval-Augmented Language Models v1](https://arxiv.org/pdf/2305.16243v1) | 2023-05-26 | 固定读者换 dense/BM25 与重排，揭示词面重合可能主导 PPL；2+2+2=6 | 标准完成 | 仅报告：RETRO 似然，不是事实或搜索延迟 |
| [Deep Reinforcement Learning with Plasticity Injection v1](https://arxiv.org/pdf/2305.15555v1) | 2023-05-26 | 冻结旧头并加入初始相消的可训旁路，用普通学习轨迹诊断可塑性；2+2+2=6 | 标准完成 | 仅报告：初始化相等不保随后策略、优化或端到端算力 |
| [Zero-shot Approach to Overcome Perturbation Sensitivity of Prompts v1](https://arxiv.org/pdf/2305.15689v1) | 2023-05-26 | 先生成候选模板，再用标签词反转/等价替换检验预测一致性；2+1+2=5 | 标准完成 | 仅报告：受测 BERT 情感类别与同义词资源 |
| [On the Impact of Knowledge Distillation for Model Interpretability v1](https://arxiv.org/pdf/2305.15734v1) | 2023-05-26 | 把软类别关系的解释代理与准确率分开，温度产生相反方向；2+1+2=5 | 标准完成 | 仅报告：图像概念检测不是因果模型解释 |
| [Concept-Centric Transformers: Concept Transformers with Object-Centric Concept Learning for Interpretability v1](https://arxiv.org/pdf/2305.15775v1) | 2023-05-26 | 换从对象而非类别共享 patch 提取概念；2+1+2=5 | 标准完成 | 仅报告：限定图像任务、概念监督与测度 |
| [Sequential Integrated Gradients: a simple but effective method for explaining language models v1](https://arxiv.org/pdf/2305.15853v1) | 2023-05-26 | 单词逐路径保其余词，改变解释代理也破坏全局完备读数；2+2+2=6 | 标准完成 | 仅报告：受测遮蔽评价及成本，非自然因果 |
| [ChatBridge: Bridging Modalities with Large Language Model as a Language Catalyst v1](https://arxiv.org/pdf/2305.16103v1) | 2023-05-26 | 语言作为各模态共用对齐轴，再以多模态指令调优；2+2+2=6 | 标准完成 | 仅报告：有监督资料和模态消融，不推出全模态泛化 |
| [Unifying GANs and Score-Based Diffusion as Generative Particle Models v1](https://arxiv.org/pdf/2305.16150v1) | 2023-05-26 | 将粒子直接更新或由生成器摊销分成可替换分支，保混合实测退步；2+2+2=6 | 标准完成 | 仅报告：理论统一不等训练成本或图像质量等价 |
| [Understanding the Capabilities of Large Language Models for Automated Planning v1](https://arxiv.org/pdf/2305.16151v1) | 2023-05-26 | 将新实例、长计划、换名字与新域各自压测；2+2+2=6 | 标准完成 | 仅报告：普通符号规划的词表与真值验收 |
| [ProlificDreamer: High-Fidelity and Diverse Text-to-3D Generation with Variational Score Distillation v1](https://arxiv.org/pdf/2305.16213v1) | 2023-05-26 | 以粒子近似场景参数分布，让学习的渲染分布 score 参与蒸馏；2+2+2=6 | 标准完成 | 仅报告：2D 机制控制和 3D pipeline 定性证据不同 |
| [Prompt-Free Diffusion: Taking "Text" out of Text-to-Image Diffusion Models v1](https://arxiv.org/pdf/2305.16223v1) | 2023-05-26 | 可训练视觉编码器替代文字读口，额外结构条件独立；2+1+2=5 | 标准完成 | 仅报告：兼容底模族与定性结果，不称通用可移植 |
| [Diversify Your Vision Datasets with Automatic Diffusion-Based Augmentation v1](https://arxiv.org/pdf/2305.16289v1) | 2023-05-26 | 把提示选择、编辑和过滤人口拆开，分验偏移与标签保留；2+1+2=5 | 标准完成 | 仅报告：特定编辑模型、窄视觉人口和过滤偏差 |
| [Imitating Task and Motion Planning with Visuomotor Transformers v1](https://arxiv.org/pdf/2305.16309v1) | 2023-05-26 | 规划器用特权仿真状态造示范，策略推理读多视角图像与本体感知；2+2+2=6 | 标准完成 | 仅报告：普通仿真任务与训练数据成本，不推真机 |
| [Making Vision Transformers Truly Shift-Equivariant v1](https://arxiv.org/pdf/2305.16316v1) | 2023-05-26 | 对齐 tokenization、窗和位置的平移等变，循环与真实边界分开；2+2+2=6 | 标准完成 | 仅报告：测试算子/精度与循环假设不授任意平移 |
| [Uni-ControlNet: All-in-One Control to Text-to-Image Diffusion Models v1](https://arxiv.org/pdf/2305.16322v1) | 2023-05-26 | 分固定局部控制接口和全局图像条件，数量不等组合效果可任意扩；2+2+2=6 | 标准完成 | 仅报告：独立单条件量化与多条件定性对照 |

## 4. 证据与知识整合

### [HyperMixer: An MLP-based Low Cost Alternative to Transformers v2](https://arxiv.org/pdf/2203.03691v2)

Replace #498。[v1](https://arxiv.org/pdf/2203.03691v1) 已有输入相关 token mixing、10% 子样本分析和共享向量消融。[v2 附录 F 表 6](https://arxiv.org/pdf/2203.03691v2#page=21) 新横跨归一化与串行、平行及残差设置；HyperMixing 的 ReZero 行在长度归一化与 LayerNorm 下验证均分为 51.38 与 77.26，普通串行两行则为 78.43 与 78.36。均是在受测 NLU 学习率网格内选最佳，非盲固定共同学习率，不能由个例指定通用训练配方或线上速度。保留布局选择依赖实际归一化的强交互。

### [Data Curation Alone Can Stabilize In-context Learning v2](https://arxiv.org/pdf/2212.10378v2)

Replace #588。[v1](https://arxiv.org/pdf/2212.10378v1) 有稳定选例和错误标签修正对照；v2 §5.3 表 3 新把 SST-2 所选示例用于 IMDb，把 BoolQ 所选示例用于 BoolQ Contrast Set，均在来源任务挑选后抽 50 个 prompt。GPT-J-6B 在 IMDb 的平均准确率从随机全池的 86.5% 到两策略的 90.5%/91.6%；BoolQ 的幅度和相对排序不同。Limitations 报告最贵一组 OPT-13B/BoolQ 在 RTX A6000 超过 500 GPU 小时，估选例的多次运行并没有因免更新模型而消失。只取两个有分布差的受测条件。

### [TinyStories: How Small Can Language Models Be and Still Speak Coherent English? v2](https://arxiv.org/pdf/2305.07759v2)

Replace #689。[v1](https://arxiv.org/pdf/2305.07759v1) 的合成语料小模型/简单故事结论不重计；v2 在 TinyStories-Instruct-OOD 中让「摘要」和「必须使用的词」不在同一训练指令出现，图 13 展示 33M 配置上的一次组合成功。新问题是分别见过两种条件但没共同见过；它不排除训练故事内容或抽象模板重合，没有给联合测试总体的固定分母和误差。

### [Late-Constraint Diffusion Guidance for Controllable Image Synthesis v2](https://arxiv.org/pdf/2305.11520v2)

Replace #709。[v1](https://arxiv.org/pdf/2305.11520v1) 已有控制阈值与延后施加的基本机制。v2 附录表 4/5 在单 NVIDIA 3090、HED 边缘条件、50 步 DDIM 下给采样时间：LCDG 最大截断幅度 14.11 秒，ControlNet 14.69、T2I-Adapter 6.44，纯文字 SD（非同控制任务）5.31。把阈值 500 换 900，作者测得 14.11→7.02 秒，不可据此认定条件匹配、细节和质量不降；后文调色板另为一组条件，不能混并。服务并发及 SLO 未披露。

### [FIT: Far-reaching Interleaved Transformers v2](https://arxiv.org/pdf/2305.12689v2)

Replace #728。[v1](https://arxiv.org/pdf/2305.12689v1) 已有 >300M FIT 在 TPUv3 的 6400² 图像训练；v2 摘要和 §4.1 明确以 16×16 patch 形成 400×400 或 160K 个模型输入位置，并声明该例的 16GB 容量。不能把 6400² 像素或其颜色位数当作逐像素 token，也不采用正文的 raw size 字节量措辞作显存结论。不同分辨率的 steps/s 另表绑定任务、设备和样本数，不外推任意文本上下文。

### [UniControl: A Unified Diffusion Model for Controllable Visual Generation In the Wild v2](https://arxiv.org/pdf/2305.11147v2)

Replace #703。[v1](https://arxiv.org/pdf/2305.11147v1) 已有控制分支、任务调制与人评主图；v2 App. B 式 1 的外层零卷积保证初始输出等于冻结扩散块，无须假设 hypernet 输出为零。式 2 在起点将 hypernet 的梯度项乘零，但其参数非全零不证明各任务输出非零，更不保证首次更新幅度。App. D 新说明三人多数、允许平票和合计 7,035 票（不是独立图像数），App. E 按输入条件对齐仍可有失真/模糊，均非自然失效率。该修订不改服务保证或证明新条件可自动泛化。

### [VisionLLM: Large Language Model is also an Open-Ended Decoder for Vision-Centric Tasks v2](https://arxiv.org/pdf/2305.11175v2)

Replace #704。[v1](https://arxiv.org/pdf/2305.11175v1) 的语言条件 tokenizer 和指定输出格式已存在；v2 App. B–D 的 Fig. 5/Table 4 加了分阶段训练及必要反侧。固定该组 COCO 检测/ResNet-50，LoRA 与随机条件均无时 45.2 box AP，有随机条件但无 LoRA 为 1.2，二者均有 44.8；缺「仅 LoRA」格，不能导出完整交互或通用必要性，且 AP 是标准输出任务而非所有自定义格式。份额、格式协议、适配与训练成本应独验，不用这个对照批准开放类别或其他解码器必用 LoRA。

### [Investigating the Role of Feed-Forward Networks in Transformers Using Parallel Attention and Feed-Forward Net Design v2](https://arxiv.org/pdf/2305.13297v2)

Replace #732。[v1](https://arxiv.org/pdf/2305.13297v1) 已有 PAF 并行分支、GLUE Table 1 与组件计时；v2 §3/Fig. 2 变成 token 对齐趋势与 Attention 残差范数诊断。作者命名的 isotropy 是平均归一化点积，越接近 1 在此表示越趋同，不等一般统计各向同性；残差大小相对输入小也不证明可以安全更换顺序。两版 GLUE 均分同为 BERT 89.6/89.5、RoBERTa 92.8/92.2（SAF/PAF）；后者训练数据不配平，v2 表注称十分之一、正文 20GB/160GB 不同，不采用单倍率。保留局部诊断，不把 v1 的组件时间算作 v2 新实测。

### [Scaling Data-Constrained Language Models v1](https://arxiv.org/pdf/2305.16264v1)

New #382。§3 用衰减的有效 unique data/参数建立拟合；§6/Fig. 4 在 8.7B 同总训练 token 配置对比 44B unique 的约四轮与 178B unique 的单轮，前者末端验证 loss 仍高约 0.5%。App. K 的 2.8B/C4/55B 总 token 是另一组、五种子与 0–5-shot 下游读数；不能由约四轮结果给统一配额。Fig. 5 的拟合对 44 epochs 等后期损失上升的失败低估严重；Appendix O 也不证明只重复部分数据或其他语种同效。Ch28 已分账数据量、重复、计算与规模并要求重验，把该历史数值限在报告。

### [Voyager: An Open-Ended Embodied Agent with Large Language Models v1](https://arxiv.org/pdf/2305.16291v1)

New #391。§2–3 用探索课程选任务，借环境反馈反复调整普通 Minecraft 游戏技能，成功候选存为外置可调用程序，未更新底座参数。Table 2 三次试验中受测浅层目标常可不靠库达到，最深一项有库 1/3，无库 0/3；成功率、不同目标、提示次数和迁移预算不能混。§4 有不存在的游戏物品和反馈误判反例，库内容/版本、原环境与独立验收不可省，不推现实执行。Ch77 已把程序候选、任务上下文和环境证据分责。

### [Landmark Attention: Random-Access Infinite Context Length for Transformers v1](https://arxiv.org/pdf/2305.16300v1)

New #396。§3 的每块 landmark 先参与选择，选中才读取原块 K/V；不等固定压缩记忆，也不是免适配删除历史。Appendix G 的 LLaMA-7B 约 32,070 token 合成 passkey 50 次查回率 98%，GPU 保留 landmarks，其余 cache 放 CPU、同 head 跨 token 共用 top-5，已改变检索灵活性，并有传输费用。Table 1 的训练策略、PG19 困惑度与上述合成回读各自绑定。不能推任意长度或真实跨块推理、无损、每步净加速；Ch22 已有可寻址分块、selector 与下载原始状态的分责。

### [Parallel Sampling of Diffusion Models v1](https://arxiv.org/pdf/2305.16317v1)

New #410。§3/Fig. 3 用上一轮估计并行求当前窗口多个时间点的更新，再用前缀和重建状态；只有通过容差的前缀前移，后缀继续修正。不是减少原始 solver 网格步数，也不是独立样本的 batch 配方。§4.2.1 Table 4 在 Stable Diffusion v2/A100/COCO2017 captions 1,000 个样本，DDPM 1,000→2,040 次模型求值、44 个并行轮次、50.0→16.2 秒，CLIP 同为 32.1 仅限这一代理（容差 0.1、引导 7.5）。Fig. 4 另示并行批 80 跨八卡的运行点；LSUN Church 的 FID 是另一对照。额外 GPU、轨迹 workspace、停止误差与质量都计费；改善单样本时延不证明等资源吞吐或严格等分布。已实际整合到 Ch24 Scheduling 开头后、预算清单前，[独立 POST](../_sources/daily-20230527/PARADIGMS_POST_INDEPENDENT.md)核了正文、选用证据与相邻衔接。

### [The False Promise of Imitating Proprietary LLMs v1](https://arxiv.org/pdf/2305.15717v1)

New #123。§4 以广覆盖混合与特定 NQ 类合成数据分别微调，Table 1 同 7B 底座 NQ 为未调 17、ShareGPT-Mix 10、NQ-Synthetic 22；13B 为 20/15/27，教师为 31。风格读数与答题读数不同，Table 2 的例子只是模仿列表、长度等；人评的易题偏好不能替代知识、任务覆盖或模型公平配平。训练底座、teacher、目标题型及数据预算一同影响结果。Ch29 已把教师信号、原学生和真实持出验收拆开；保该窄对照于日报。

### [On the Planning Abilities of Large Language Models - A Critical Investigation v1](https://arxiv.org/pdf/2305.15771v1)

New #157。只取普通积木/物流。Table 1 的 GPT-4 普通积木 one-shot 206/600 正确，改成同规则的不透明命名后明显退化。Table 3 中普通积木 LPG 的空 seed、随机、GPT-4 seed 搜索步数为 15.8/20.07/8.9，但 GPT-4 seed 的最终计划更长（10.76 vs 8.45）；不透明任务中空 seed 15.8、GPT-4 16.09。生成输入、外部 validator、搜索步、终局正确及模型调用不共用预算，不能给独立计划执行权。Ch79 已分离模型候选、安全检查和真实提交。

### [Dynamic Context Pruning for Efficient and Interpretable Autoregressive Transformers v1](https://arxiv.org/pdf/2305.15805v1)

New #178。§3.1–3.3 用 learned interaction 在因果 mask 下约束一旦删除的位置在该层今后仍不可见；训练作可导门，部署硬移除，额外 interaction keys 仍缓存。§4.1/Fig. 4 的约 1,000 token 局部切片测到 80.35% sparsity、平均困惑度相对 dense 差 -0.085，并不测任意题句对删除事实的精确回读。Fig. 6/7 区分算子 FLOPs、显存及 RTX A5000 上各设定最优 batch 的吞吐，不能算固定 batch/尾时延；不向未训练的模型外推，不扩大为可逆机制。

### [Asking Before Action: Gather Information in Embodied Decision Making with Language Models v1](https://arxiv.org/pdf/2305.15695v1)

New #110。§3–4 在 ALFWorld 引入能答询问的特定信息源，示范策略见示例轨迹并用含噪动作的离线轨迹训练。Table 1 同 Vicuna-7B 的全部任务 ID/OOD，ReAct 7±3/6±1，ABA 56±3/48±2，均五种子；BUTLER 则是八种子最佳，不能和前者按配平处理。测试以模型模拟答复者，问询、训练与信息权限同时变化；部分加热/冷藏子项未占优。保留能在行动前请求缺失状态的研究观察，不给真实答复质量或净成本结论。

### [SPRING: GPT-4 Out-performs RL Algorithms by Studying Papers and Reasoning v1](https://arxiv.org/pdf/2305.15486v1)

New #15。§2–3 先从 Crafter 论文文本提取游戏知识，再按人工定义问题 DAG 用当前文字状态提出动作。Table 3 固定完整文档的五次测试，SPRING、去 DAG 及无 QA 的 reward 为 12.3±0.7、4.3±3.9、2.4±1.3；不从一组消融删除顺序、提示和显式先验的交互因素。Table 2 的 RL 步数不是前向 token 费，语言模型已有预训练且有显式任务/状态访问，§5 保视觉接地缺口，不推独立通用执行。

### [Language Model Tokenizers Introduce Unfairness Between Languages v1](https://arxiv.org/pdf/2305.15425v1)

New #3。§4–5/Table 1 用 FLORES-200 人工平行文本按同内容折算 token 比，英语中心和其他中心词表对重叠脚本及低支持语种差别明显；有 UNK 的 tokenizer 不计超过 10% 输入字符映成 UNK 的语言，因此不能把短切分当覆盖更好。字节/字符方案仍受 Unicode 表示的长度和不同正字法影响。计数不是等能力、实际 API 合同或同用户请求；Ch11 已有同文本口径、字节回退与长度代价，不重复写。

### [The Larger They Are, the Harder They Fail: Language Models do not Recognize Identifier Swaps in Python v1](https://arxiv.org/pdf/2305.15507v1)

New #23。§2–3.1/Table 1 用善意 Python 顶层函数的标识符变化比较正确与错误 completion 的条件似然；所测 OPT 和部分 GPT-3 系列随参数增大反更偏向原名称暗示的错误，CodeGen-mono 和 Flan-T5 没有同样稳定趋势。§3.2 的聊天询问不是同一 likelihood 测量；Limitations 指改写是语法层操作，动态名称消费可能使预定等价不成立，未覆盖类方法/开放代码。仅保值约束、控制混同和置信度的评价反证，不生成附加测试。

### [On Architectural Compression of Text-to-Image Diffusion Models v1](https://arxiv.org/pdf/2305.15798v1)

New #174。§4–5 删除 U-Net 部件再以教师去噪与特征信号重新蒸馏，保持条件接口及采样器；不是较窄位宽或减少步数。Table 3 对单张 512²/25 步，RTX 3090 的 SDM-v1.4 全路径 1.41 秒，BK-SDM-Base 0.96 秒；同表 CPU 路径独立。Table 2 的 256² MS-COCO 质量试验与此计时不共享分辨率，也不能说所有压缩档质量相同。蒸馏、训练数据、文本编码、VAE 与独立质量回归须计费；服务并发未披露。

### [Efficient Neural Music Generation v1](https://arxiv.org/pdf/2305.15719v1)

New #125。仅核论文文字。§4 把高层语义 LM、粗细联合声学扩散与最终表示解码分开。§5/Table 2 的 V100、5/20 步生成速率 181.1/56.9 kHz，FAD 7.23/5.41；CPU 同步配置无法到同速。Table 3 跨网络 NFE 的每次算量不同，FAD 和听评样本亦依训练偏非人声、对照语料中有人声。不能借较早厂商年档字段重归确版，也不能把作者条件推更低端到端墙钟及普遍质量。未获取、播放或重建任何音频。

### [Alleviating Exposure Bias in Diffusion Models through Sampling with Shifted Time Steps v1](https://arxiv.org/pdf/2305.15583v1)

New #54。§4–6 调整传给冻结去噪器的 time 条件，再将预测交原更新路径，和重新训练底座、修改整套步数日程相区分。Table 1 的 CIFAR-10/10 步 uniform DDIM FID 18.71→12.21；相同表的 ImageNet/50 步 20.17→20.26，训练噪声日程也与 CIFAR 不同。§6.2 的 shift 窗口并非越宽越好，cutoff、求解器和步数须联合核；表无端到端墙钟和逐输入保真。后续 v2 是另一版事件，不从 v2 或其日期回填当前首次结果。

### [Self-contradictory Hallucinations of Large Language Models: Evaluation, Detection and Mitigation v1](https://arxiv.org/pdf/2305.15852v1)

New #196。§3–6/Table 2 在人工标注的 Main Test Set，ChatGPT 生成与检测的已触发矛盾对上 P/R/F1 91.0/80.5/85.4；单句事实可否判定是 App. A 的另一人工标注任务，F1 14.2 不能相减为同题准确提升。200 组自相矛盾中 133 组两句均错误，删除预测矛盾仍留漏检，较大集合也未全面人评。作者记检测/缓解约为一次文本生成 token 的 79/90 倍，非当前报价或服务耗时。保矛盾作为可用诊断，不由一致认证真实、完整性或自然流量错误率；外部验收仍不可替换。

### [RAND: Robustness Aware Norm Decay For Quantized Seq2seq Models v1](https://arxiv.org/pdf/2305.15536v1)

Cross #426，公开日由 [唯一 v1](https://arxiv.org/abs/2305.15536v1) 和[精确登记](https://api.datacite.org/dois/10.48550/arXiv.2305.15536)合定，见[日期停点](../_sources/daily-20230527/DISCOVERY.md#尾部首批处置)。§§3–5 把权重通道范数用作尺度并在训练中约束；App. §7.1/Table 8 的 WMT14 EN→FR、约 65M Transformer base、对称 per-channel INT4 权重，固定 STE 无/有 norm 约束为 39.9/40.1 BLEU，全精 40.5；PQN 的收益也并非每行出现。只读语音/窄翻译作者研究，不访问媒体；训练、量化和推理 kernel 三重预算，不把质量恢复一小部分写成 serving 加速。

### [Q-learning Decision Transformer: Leveraging Dynamic Programming for Conditional Sequence Modelling in Offline RL v4](https://arxiv.org/pdf/2209.03993v4)

Replace #534。[v3](https://arxiv.org/pdf/2209.03993v3)已有动态规划重标和 Alg.2。v4 Table 15 直接移除一致性重标：普通简单环境原/移除 42.2±6.3/29.7±13.8，walker2d-medium 则 71.3±2.4/80.2±10.8，复杂对照仅三种子。Table 5 的折扣和任务视野另看；步、轨迹数据和超参不要合并，局部模拟对照不代 LLM 偏好学习或现实控制保证。

### [Towards Parameter-Efficient Integration of Pre-Trained Language Models In Temporal Video Grounding v2](https://arxiv.org/pdf/2209.13359v2)

Replace #540。[v1](https://arxiv.org/pdf/2209.13359v1)已有 BERT/adapter/全调；v2 新列 RoBERTa、DeBERTa 与 Table 7 的实际训练和评估耗时。普通 ActivityNet 的 DORi+Adapter 对全调训练 6,704/7,415 秒，评估 1,040/1,405.75 秒；不同数据/训练配置不都同向。可训练参数、墙钟训练和读出耗时要分开，不从此推任意视频/LLM 请求成本。

### [A Logic for Expressing Log-Precision Transformers v4](https://arxiv.org/pdf/2210.02671v4)

Replace #541。[v3](https://arxiv.org/pdf/2210.02671v3)已给 uniform circuit 到 FO(M) 主构造；v4 §3.2 Proposition 1 新给所定义浮点和最近可表示值下、均匀概率向量的精度界，§4 Theorem 2 的固定参数与常深度条件仍须保留。只能据它区分理论表示与抽象归约；不能以这一定义为任意硬件数值路径、最大序列长度或实测行为定界。

### [Improving Zero-shot Generalization and Robustness of Multi-modal Models v2](https://arxiv.org/pdf/2212.01758v2)

Replace #577。[v1](https://arxiv.org/pdf/2212.01758v1)已有层级编辑及 ImageNet 68.48→68.86。v2 Table 4 把同 ensemble 对照扩到其它域：ImageNet-R full 60.21→60.62、Sketch full 48.52→48.26、ImageNet-v2 full 62.02→62.00。采用局部迁移反例，不用选择过的正向域掩盖反退，也不推通用语义特征改善。

### [BLOOM+1: Adding Language Support to BLOOM for Zero-Shot Prompting v2](https://arxiv.org/pdf/2212.09535v2)

Replace #583。[v1](https://arxiv.org/pdf/2212.09535v1)已有俄语适配和多任务结果；v2 App. L/Fig.17 新将随机 BLOOM 起点与保留预训的 continued pretraining、MAD-X 分开，随机起点在受测俄语 XNLI 接近随机。Fig.19 的泰语/希腊语适配长度是不同切片。只保初始 checkpoint 依赖与不同语言的条件，不将续训数据与初始训练算成等成本，或推广至所有语种。

### [Minimizing Trajectory Curvature of ODE-based Generative Models v3](https://arxiv.org/pdf/2301.12003v3)

Replace #603。[v2](https://arxiv.org/pdf/2301.12003v2)已有改前向耦合降曲率。v3 Table 4 的普通 CIFAR-10 同配置 B 重实现 Rectified Flow 对照，RK45 132→118 NFE、FID 2.66→2.45；同为 5 NFE 的 Heun 是另一行，FID 37.19→24.40。不把 NFE、真实墙钟及不同数值 solver 融成一个倍率；耦合/训练以及对质量的独立验证还须计。

### [Cross-domain Compositing with Pretrained Diffusion Models v2](https://arxiv.org/pdf/2302.10167v2)

Replace #630。[v1](https://arxiv.org/pdf/2302.10167v1)已有生成背景辅助单视图训练、2D IoU 代理。v2 App. H–J/Table 5 扩到多对象／视角压力：普通椅子 20 个方向，原数据、直接粘贴、扩散增强的读数 0.416/0.491/0.581；仍有薄部件恢复困难。预测相机姿态和二维轮廓重合不是三维真值，增强及新场景几何分析独立计费。

### [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment v2](https://arxiv.org/pdf/2304.06767v2)

Replace #663。[v1](https://arxiv.org/pdf/2304.06767v1)已有代理打分筛样并监督更新。v2 §3.1/App. A Table 6 才加 HH-RLHF 同 SFT 起点的 PPO、RAFT 及 RAFT-LoRA；所取代表检查点 RAFT/PPO reward 3.458±.023/3.448±.024，长度 70.1/55.5，不判显著领先。训练预算、候选和多样性约束另计；不拿代理代人类偏好或内容安全，不采用风险样例。

### [Deriving Language Models from Masked Language Models v1](https://arxiv.org/pdf/2305.15501v1)

New #21。§§2–4 把单点 MLM 条件不相容与选联合目标分开，在双遮蔽位置上构造与原条件接近的 joint。Table 1 上半 BERTbase/XSum 的相邻双槽，AG 的 P-PPL 8.42，而 MRF 47.62；AG 派生 U-PPL 5.27 仍高于原 MLM 4.91。不同评分不是一个概率模型的自动优越性。作者每例可能须 28,000 次 MLM 评估；这是可枚举双槽的受限证据，不是整句无代价采样。

### [Unsupervised Semantic Correspondence Using Stable Diffusion v1](https://arxiv.org/pdf/2305.15581v1)

New #52。§§3–4 固定图像生成模型，针对参考点优化文本嵌入以得到注意力读口，再投到另一幅图。按 §4 Ablations 末段，在优化嵌入时去掉随机裁图，PF-Willow PCK@.05 从 53.0 降到 45.5；Fig.9(c) 另验推理时裁图数量。Table 1 的阈值与数据集分开，强对称物体仍差。多层、每图优化及推理裁图都计费，无专用模型训练不等零测试适配或得到实际几何。

### [RewriteLM: An Instruction-Tuned Large Language Model for Text Rewriting v1](https://arxiv.org/pdf/2305.15685v1)

New #104。§§3–5 按保留内容与编辑指令构造额外合成偏好，OpenRewriteEval Table 2 在同 PaLM 2 M 调优系列中，含合成偏好/不含的两个 RL 模型 NLI p→s 为 .87/.81、Update-R 40.10/39.36，但 SARI 40.66/40.97 反向。NLI 方向分别衡量两种违背，Table 4 是自动成对评价、非人评全真。制备监督、奖励和独立复核均计费，不担保原意或事实。

### [Score-Based Multimodal Autoencoders v1](https://arxiv.org/pdf/2305.15708v1)

New #119。§§3–4 用单模态编码器定义潜变量，再估计联合 score 并采缺失模态；不假设每个分支的独立生成已一致。Extended PolyMNIST Figs.4–5 在见到更多模态时条件结果改善，但只见一或两路时其条件分类准确率低于基线。Fig.6 的九模态 SBM-RAE 无条件一致率 84.5% 是同一预训练分类器标签一致，不是各条件精度或真实语义。另付联合 score 训练及验证集调多步采样。

### [Knowledge Diffusion for Distillation v1](https://arxiv.org/pdf/2305.15712v1)

New #122。§§3–4 以教师特征训练去噪器再用来校准学生特征；线性 autoencoder 降低的是该辅助扩散路径成本。ImageNet 同 MobileNetV1/R50 的 Table 7，only features/logits/两者为 73.16/72.89/73.62；Table 8 的压缩到 128 对不压是 72.84/73.47，辅助 FLOPs .04/1.41G，不能把辅助 FLOPs 当整网加速或泛化到 LLM。

### [Empowering Practical Root Cause Analysis by Large Language Models for Cloud Incidents v1](https://arxiv.org/pdf/2305.15778v1)

New #162。只用良性运维诊断和汇总，跳过事件中的不适用细节。§§3、5/Tables 2–3 中现有采集 handler 与根因类别/叙述的模型提案分开；企业一个邮件服务的留出事件 GPT-4 配方 micro/macro F1 .766/.533，摘要诊断对未摘要 .689/.510；额外上下文并不单调。多年运行的是采集模块，不把分类器原型和全部流程当多年上线。日志权限、标签长尾、源数据制备与工程师核因须单列。

### [VanillaKD: Revisit the Power of Vanilla Knowledge Distillation from Small Scale to Large Scale v1](https://arxiv.org/pdf/2305.15781v1)

New #165。§§2–4/Tables 1、3 在 ImageNet 与 CIFAR-100 分开比较加强训练/增广后 vanilla KD 和设计方法的差额；CIFAR-100 的 R56/R20 差额在所配方下反从 1.31 点到 2.17 点。ImageNet A2 同 ResNet50/BEiTv2-L，vanilla KD/DKD 为 80.89/80.77 top-1，264/265 GPU h（单机 8×V100）。不要把不同数据集、教师和增强同时改写为一种数据规模单因果；不推出大语言模型必用简单蒸馏。

### [Automated Tensor Model Parallelism with Overlapped Communication for Efficient Foundation Model Training v1](https://arxiv.org/pdf/2305.16121v1)

New #315。§§3.1–3.2/Fig.3/Eq.1/Alg.2 把两条优化分开：穿插独立子批遮蔽仍要做的通信；或把原前向 sum collective 输出作为保存边界，让下一段重算使用。在相同 TP group 和同一已正确汇聚的逻辑上游梯度下，若本段反向只需局部状态，不必在重算中重跑段尾求和；不能跳过原前向、其它仍依赖该结果的消费者或必要反向梯度聚合。§5 同步 32×RTX3090，吞吐取 100 步末 20 步，较浅 decoder 形状隔离 TP；相对各集群的最佳其他实现，NVLink 3090 为 1.01–1.31×、3090 集群为 1.20–1.48×。Table 3 的调度、细重算与 planner 差额分别报告，拓扑、驻留、次序、精度和完整收敛另验。Ch37 实际段只保上述机制边界及回退，[独立 POST](../_sources/daily-20230527/OASES_POST_INDEPENDENT.md)通过，不采书稿内速度倍率。

### [Language Models Implement Simple Word2Vec-style Vector Arithmetic v1](https://arxiv.org/pdf/2305.16130v1)

New #320。§3 的残差读出提示小关系任务先形成参数再变换。§4/Figs.4–5 在 GPT2-medium 人工选层，以另一上下文提取的向量**替换该 FFN 原输出**，再经正常残差连接加回；相对未干预前向，受测目标 token 的 reciprocal rank 提高，不是在原 FFN 输出上再叠加向量。§5 的上下文内查找另测；GPT-J 用同一干预思路时大写反应强、首都/过去式较弱，176B 档不等同手工干预。需计选层和对照成本，不推所有关系都是固定线性更新。

### [Surface-Based Retrieval Reduces Perplexity of Retrieval-Augmented Language Models v1](https://arxiv.org/pdf/2305.16243v1)

New #372。§4/Table 2 固定同 RETRO，关检索、dense ST、ST 后词面重排、全 BM25 的验证 PPL 为 21.44/15.30/14.62/12.55；索引与推理读出不同，重排仅在 FAISS top-1000 候选内且放弃未找到的词面近邻。收益可由原句重合或近重复解释，PPL 不当事实正确、检索权限或服务 SLO；全词面和重排成本另算。

### [Deep Reinforcement Learning with Plasticity Injection v1](https://arxiv.org/pdf/2305.15555v1)

New #42。§4 Eq.(1)/Fig.2 的旧头冻结，再加两个同初始头之差，仅训其中一个；初始化才相消，共用 encoder 仍收各路梯度，总参数与前向不保持。§5 的 Double DQN 三种子，Fig.4 从三个注入时点事后取最大；既不是固定策略收益，也不能把扩探索或观测不充分一律归因可塑性。只读普通仿真学习诊断和 aggregate，不涉现实执行，另计多头运行与回放。

### [Zero-shot Approach to Overcome Perturbation Sensitivity of Prompts v1](https://arxiv.org/pdf/2305.15689v1)

New #106。§§3.3–3.4 先用模板句前/句后的位置、连词和 MLM 措辞生成候选；再在无标签句子内，将标签词换成反极性词或同义词，分别按预测应翻转或保持给模板排名。Table 2 的 BERTbase 星号模板在 SST-2 从 63.22 到 top-1 72.18 accuracy；另一模板在 CR 则 74.90→73.36。Fig.5 的 BERT-large 聚合不随 k 在所有任务单调改善。仍消费同义词资源、无标签句和重复前向，不由零目标标签推出鲁棒或净省。

### [On the Impact of Knowledge Distillation for Model Interpretability v1](https://arxiv.org/pdf/2305.15734v1)

New #136。§4/Table 1 用 network dissection 的局部概念探测器，而非语言解释来对照 logits 蒸馏和均匀标签平滑。Fig.4 在标签平滑教师的温度变动下，所测学生准确率下降而概念代理提高；Table 2 的类内/全类熵是不同读数且取共同判对的样本。要计教师训练与人定概念/阈值；不推更多探测器证明模型理由、跨域可靠或社会公平。

### [Concept-Centric Transformers: Concept Transformers with Object-Centric Concept Learning for Interpretability v1](https://arxiv.org/pdf/2305.15775v1)

New #160。§§3–4 从图像对象而非假定类别中同位置 patch 贡献提取可解释概念。CIFAR100 Super-class Table 1 的 CT/CCT class accuracy 73.3±2.9/80.3±.4，super-class 92.1±.2/92.6±.1，不能混成同任务收益。Fig.2 少标数据的解释损失也不是因果，概念标签、对象路径及独立解释验收仍花费。只保局部架构替代，不称注意力一定忠实。

### [Sequential Integrated Gradients: a simple but effective method for explaining language models v1](https://arxiv.org/pdf/2305.15853v1)

New #197。§2 固定其它词做每词单独插值，并区分 mask/pad baseline。§3/Table 4 同 BERT/SST2 以约相同计算量比较：IG (10×N) 与 SIG 每词 10 步的 comprehensiveness .351/.373，而对全输入的 completeness 残差 .066/4.93；增加路径及批次开销不能藏。局部遮蔽扰动不是自然语言因果，不能把更好的代理当满足全局完备。

### [ChatBridge: Bridging Modalities with Large Language Model as a Language Catalyst v1](https://arxiv.org/pdf/2305.16103v1)

New #306。§3 各模态先与语言对齐，再做 MULTIS 指令训练；§3.3 的任务模板经人工筛修，多模态对话则由描述和手工种子辅助合成，原件未显示逐条人工审查对话。Table 1 的 `w/o MULTIS`/完整在零样本 OKVQA 为 41.4/45.2、MSVD QA 为 23.5/45.3 accuracy，不混 caption CIDEr。Table 2 是输入模态消融，Table 3 的评审器只读文本。只看文字和指标，不取媒体，不把数据制备与任务边界说成任意模态对齐。

### [Unifying GANs and Score-Based Diffusion as Generative Particle Models v1](https://arxiv.org/pdf/2305.16150v1)

New #330。§§2–4 将粒子直接迭代与训练生成器预测这条更新区别，score 可能来自固定数据估计与跟随生成分布的另一估计。普通 MNIST Table 3 EDM、直接 discriminative flow、GAN、score GAN 的 FID 为 3/4/3/15；理论映射不保证两个替代分支实测等强。生成分布估计、训练 schedule 与生成器更新时间均计，限 proof of concept。

### [Understanding the Capabilities of Large Language Models for Automated Planning v1](https://arxiv.org/pdf/2305.16151v1)

New #331。§§4.3–5.2 只核普通符号任务；把域内 held-out、长短计划分布外、改名与未见域分开。Table 5 同微调 CodeT5、无名字映射的 hard 组，改名 V2 的 satisficing 55.17%，V3 .17%；给符号表另改变接口。长短外推每难度十题，正确度比 few-shot 高亦未达到论文的泛化阈值。监督、原域模型及 validator 决定结论范围，不把标签换名视作真实执行。

### [ProlificDreamer: High-Fidelity and Diverse Text-to-3D Generation with Variational Score Distillation v1](https://arxiv.org/pdf/2305.16213v1)

New #360。§3 Eq.(7–9)/Fig.2 优化一个场景参数粒子分布，用冻结图像模型与从当前渲染拟合的 LoRA score 共同形成更新。Fig.3 是独立 2D 无场景变量控制，7.5 与 100 guidance 的比较不是 3D 整条链同预算。§4/Table 1 另改变图像分辨率、时段与初始化，mesh 优化是可选阶段，不能把最终形态全归粒子；渲染、LoRA、视点覆盖、粒子及几何验收分付。

### [Prompt-Free Diffusion: Taking "Text" out of Text-to-Image Diffusion Models v1](https://arxiv.org/pdf/2305.16223v1)

New #366。§§3.3、4.2 以参考图的 SeeCoder 条件替代文字读口，结构 ControlNet 为可选另一路。训练冻结原 diffuser、VAE 和视觉 backbone，只更新 decoder 与 query transformer；位置感知版另训，不是所有配置必经阶段。§4.4/Fig.8 七个展示含原训练用底模，只有另外六个是用同一 SeeCoder 不重训直接替换。主要是定性迁移，非任意底模、同协议质量或算力保证。

### [Diversify Your Vision Datasets with Automatic Diffusion-Based Augmentation v1](https://arxiv.org/pdf/2305.16289v1)

New #390。§§3.1–3.3 将生成领域描述、图像编辑、CLIP 语义过滤与原数据分类器的置信过滤分开。§§5.2、5.4/Table 1 中普通 CUB 的 balanced accuracy 在手写提示、自产提示、自产再过滤下为 71.02/71.25/72.70，其它任务不共量尺；增加真实数据的对照仍更好。编辑失败、过滤成本与所选人群另验，不把合成图当真实稀有分布。

### [Imitating Task and Motion Planning with Visuomotor Transformers v1](https://arxiv.org/pdf/2305.16309v1)

New #403。§§IV–V/Fig.4 的普通仿真，TAMP 教师能读特权仿真状态造轨迹，运行策略只读多视角图像与机器人本体感知，不读那些特权状态。§VII/Table II 中 PickPlace-19/72 是单步任务、不同物体集合，不是连续 19/72 步；OPTIMUS 对同表最佳 BC-MLP 的成功率分别为 85%/61% 和 75%/50%。多步任务另列，示范、拟合与观测条件独立计费，不外推真机或安全保证。

### [Making Vision Transformers Truly Shift-Equivariant v1](https://arxiv.org/pdf/2305.16316v1)

New #409。§§4–5 令 patch 采样、窗、合并和位置跟踪共守循环平移，不能只改一项。Table 1 的 ImageNet A-Swin-T/Swin-T 循环一致率 99.98/86.68；Table 2 的标准非循环平移是 93.24/92.41，边界内容发生变化。Table 5 在循环 CIFAR-10 删 adaptive tokenization 可能分类略升而一致性降低。路径、数值误差与 real padding 分验，不称对任意移动或裁切严格等变。

### [Uni-ControlNet: All-in-One Control to Text-to-Image Diffusion Models v1](https://arxiv.org/pdf/2305.16322v1)

New #414。§3/Fig.3 将空间条件送共享局部 adapter，图像语义走全局 adapter；冻结生成底模不免训练两路或准备条件。§4.2/Table 2 的 5,000 幅 COCO 是逐一**单条件** FID，Canny 相对 ControlNet 17.79/18.90，seg 则 23.40/23.08 反向。多条件是 Fig.6 的另一维度，不能由同等 adapter 数推等资源、无冲突或任意新条件可以接入。

## 5. 缺口与下一步

**本窗终态保留项（当前查档限制）：** Anthropic、Google Publications、DeepMind 工作目录、FAIR、Qwen、DeepSeek、Moonshot、MiniMax 缺本窗可裁日档；智谱和百度各仅能判一个分支。缺档与暂停不用于正面证据、Books 或无遗漏断言，取得同期有日期的官方原页/目录或用户恢复暂停时，按[机构端点](../_sources/daily-20230527/DISCOVERY.md#google-与近窗机构证据)定点重开。

## 6. 复核

复核者：本轮主协调（非日报及关联 Books 正文作者）

结论：通过

[独立整日回执](../_sources/daily-20230527/FINAL_INDEPENDENT.md)验收了双原榜边界、机构实际停止及隔离条件、56 个候选与 §4 对应、具名版本与分层排除及实际两处 Books。V3 结构与一致性验证另行记录，不充当语义证据。

[首批非作者准入回执](../_sources/daily-20230527/ADMISSION_INDEPENDENT.md)核过实际原榜、完整题摘与代表排除，含 #54 与条件准入的 #196；不代最终证据、Books 或整日验收。

[非作者分项读回](../_sources/daily-20230527/SECOND_REVIEW.md)覆盖现有 23 个候选家族，HyperMixer v2 Table 6 的 LayerNorm ReZero 已按原格改为 77.26。[Ch24 PRE](../_sources/daily-20230527/PARADIGMS_PRE_INDEPENDENT.md)和[独立 POST](../_sources/daily-20230527/PARADIGMS_POST_INDEPENDENT.md)分别核准并验收选择的书段；写入点已释放。这些回执不代整日结论。

[第一份尾部独核](../_sources/daily-20230527/TAIL_VERSIONS_INDEPENDENT.md)覆盖 RAND 及七对具名 Replace，采用 1 个首版和 4 个重要差额、保留 3 个不重计决定；RAND 以 14:00 ET 截止对正窗口。[第二份尾部独核](../_sources/daily-20230527/TAIL2_VERSIONS_INDEPENDENT.md)覆盖末八个具名 Replace，另采 4 个重要差额、4 项不重计。Ch37 的[独立 PRE](../_sources/daily-20230527/OASES_PRE_INDEPENDENT.md)及[实际 POST](../_sources/daily-20230527/OASES_POST_INDEPENDENT.md)均通过，核了受限导数、边界保存、必要原通信与相邻章节，章位已释放。

[New 前十项独立复核](../_sources/daily-20230527/TAIL_NEW_FIRST10_INDEPENDENT.md)核双榜身份与相应确版，作者更正了 #52 优化期/推理期裁图的出处与 #320 的 FFN 输出替换。[New 后十四项独立复核](../_sources/daily-20230527/TAIL_LAST14_NEW_INDEPENDENT.md)指出的五处也已读回：#106 候选生成与无标签评分、#306 模板人工筛修与合成对话、#366 外部迁移六个及冻结设置、#390 证据定位、#403 观测接口和任务分母。

校验：`python3 scripts/validate_research.py --report papers/2023/05/27/README.md`，V3 结构与一致性通过。
