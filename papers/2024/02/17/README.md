# Daily Research — 2024-02-17

**规范：** V3
**窗口：** 2024-02-16 ～ 2024-02-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T12:07:41+08:00

## 1. 结论

本窗纳入 30 个家族：22 个 New 和 8 个重要 Replace；其中 11 项深入、19 项标准审阅。QUICK 与 128K 数据工程各有一处 Books 更新，分别说明量化布局须匹配实际矩阵核，以及训练的域份额和域内长度分布须分开验。Gemini 1.5 早稿确证窗前可见；FVT 为 2022 同家族正式稿，未发现本窗技术增量。Sora、V-JEPA 等日期缺口只作 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,444 项；恢复 [Sora 当窗公告](https://web.archive.org/web/20240215181732id_/https://openai.com/sora) 与 [技术正文](https://web.archive.org/web/20240216004954id_/https://openai.com/research/video-generation-models-as-world-simulators) | 受阻 | 当窗可见性成立；RSS 日期落北京 02-15，技术稿首公开下界仍待与邻日归属协调 |
| SRC-ANTHROPIC | [Research 回放](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)实际止于 02-10，首卡 01-14；具名 [02-16 政策说明](https://www.anthropic.com/news/preparing-for-global-elections-in-2024)描述风险评估和拟逐步上线的权威信息转介 | 受阻 | 政策披露不等机制新发、部署效果或历史研究目录覆盖，缺跨窗正式 Research 截面 |
| SRC-GOOGLE-AI | [Google Research 二月博客](https://research.google/blog/2024/02/) 02-21→14 跨窗；[Pubs 原回放](https://web.archive.org/web/20240216035518id_/https://research.google/pubs/)无逐日清点；[Gemini 1.5 早报告 PDF](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)已在北京 02-15 23:34:30 可见 | 受阻 | Gemini 1.5 不能重复归本窗；缺正式论文档，以及对当窗新增独立事件的具名证据 |
| SRC-META-AI | [FAIR Publications p19](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=19) 02-21→15→14→13→12；[工程博客二月](https://engineering.fb.com/2024/02/) 02-20→12；[V-JEPA 论文入口](https://ai.meta.com/research/publications/revisiting-feature-prediction-for-learning-visual-representations-from-video/)只给 02-15 墙历日期 | 受阻 | V-JEPA 原稿与博客同家族，arXiv 提交不证明 02-16 公告；需首公开的可校时记录 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml) 44 项，02-04 Qwen1.5→03-28 Qwen1.5-MoE 跨窗 | 已检查 | 指官方发行博客索引，不作仓库或全团队无发布断言 |
| SRC-DEEPSEEK | [API 更新档](https://api-docs.deepseek.com/updates/)最早 2024-05-17 | 受阻 | 仅证现档不覆盖，需 02-16 同期研究目录或具名原件 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/docs/changelog)已到正文，无可定位的 2024-02-16 切片 | 受阻 | 需能覆盖当窗的历史发布档或具名作者材料 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问 | 受阻 | 仅用户授权恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页只见当前目录，未见可定位当窗档 | 受阻 | 需 02-16 历史切片或绑定公开日期的原稿 |
| SRC-BYTEDANCE-SEED | [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)按降序参数与游标 0→20→40，末页 `has_more=false`，三页均未返回实体字段但标称 52 | 受阻 | 返回游标不代表读到 52 篇；需可见记录或同期公开原件 |
| SRC-BAIDU-ERNIE | [千帆 2024 年 2 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B42%E6%9C%88)的月表从 02-18 跳到 02-06 | 受阻 | SDK/API 月表内未见本窗技术项，不能替文心历史研究目录 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 官方公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)显示 MiMo 首个开源推理模型于 2025 年 4 月公开 | 不适用 | 只限指定发布线 |
| SRC-MINIMAX | [中文博客 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)末页 `hasMore=false`，最早 2024-10-23 | 受阻 | 需 02-16 技术原文或同期发布档，不能由现档断零 |
| SRC-ARXIV | [当日全 CS 原榜](https://web.archive.org/web/20240216054815id_/https://arxiv.org/list/cs/new)实际 1–692，New 366、Cross 84、Replace 242；覆盖主题及定点点检见[发现账](../_sources/daily-20240217/DISCOVERY.md#有界筛选和版本处置) | 已检查 | 作者侧有界检查，不是逐项或全学科覆盖；GRIT、Social Reward 的早期发布线另列 |
| SRC-OPENREVIEW | 因 Social Reward、GRIT 的会务同家族信号定点查两条论坛，均跳浏览器验证 | 受阻 | 可用正式论文核机制，但不能据终稿反推首次公开；不绕过验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [QuRating v1](https://arxiv.org/html/2402.09739v1) | 2024-02-16 | 用评分塑造采样分布而非硬门槛，固定训练预算考察多样性和课程；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 Quality filtering](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)，有限早期证据留本报 |
| [QUICK v1](https://arxiv.org/html/2402.10076v1) | 2024-02-16 | 用消费者约束的离线 interleave 避免 DQ 后共享内存写回；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 解码消费](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先解码再乘与直接查表是不同算术路径)只取布局与寄存器消费差额，不推 TensorRT 支持；写后复核通过 |
| [Data Engineering for Scaling Language Models to 128K Context v1](https://arxiv.org/html/2402.10171v1) | 2024-02-16 | 保持域份额时再上采样各域长样本，以相似 loss 下的检索反侧验收；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 长上下文利用率](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)只取训练分布与单针检索对照；写后复核通过 |
| [The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse v1](https://arxiv.org/html/2402.09656v1) | 2024-02-16 | 对照单次及连续编辑，发现局部命中与独立能力一起评测的必要性；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 模型编辑必须同时测 Target Effect 与 Control Survival](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型编辑必须同时测-target-effect-与-control-survival)，不把 PPL 变发布门 |
| [How to Train Data-Efficient LLMs v1](https://arxiv.org/html/2402.09668v1) | 2024-02-16 | 固定训练 token 下分别试质量打分、覆盖采样及重见次数；2+2+2=6 | 标准完成 | 仅报告：与 Ch27 过滤、留存和训练读取分责一致，保留计算口径反侧 |
| [Do LLMs Know about Hallucination? An Empirical Investigation of LLM's Hidden States v1](https://arxiv.org/html/2402.09733v1) | 2024-02-16 | 比较正确及幻觉答案条件下的状态变化与参考证据的影响；2+1+2=5 | 标准完成 | 仅报告：配对读数及少量干预不能作开放真值、上线检测或置信校准 |
| [Grounding Language Model with Chunking-Free In-Context Retrieval v1](https://arxiv.org/html/2402.09760v1) | 2024-02-16 | 从已检索文档以句首索引决定起点，评分终点后取原文跨度；2+2+2=6 | 标准完成 | 仅报告：不预切 chunk 是 reader 路径，未省句界定位和全篇编码 |
| [RS-DPO: A Hybrid Rejection Sampling and Direct Preference Optimization Method for Alignment of Large Language Models v1](https://arxiv.org/html/2402.10038v1) | 2024-02-16 | 用同题当前生成候选的差距筛离线偏好对，明确样本数与区分度取舍；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 刷新候选](../../../../books/part-04-training-system/34-dpo.md#刷新候选不等于已经补齐-coverage)，不固化阈值 |
| [Rewards-in-Context: Multi-objective Alignment of Foundation Models with Dynamic Preference Adjustment v1](https://arxiv.org/html/2402.10207v1) | 2024-02-16 | 将目标 reward 向量作为单策略条件，并为弱覆盖的经验前沿补样；2+2+2=6 | 标准完成 | 仅报告：条件控制不是硬可行性，不把经验前沿授为真实目标最优 |
| [Enhancing Large Language Model with Self-Controlled Memory Framework v2](https://arxiv.org/html/2304.13343v2) | 2024-02-16 | 对已有记忆激活、检索、摘要分支增加对话与摘要定量对照；重要修订，不重复评分 | 深入完成 | 仅报告：有限 retrieval recall、答对和摘要偏好分开，不签长期记忆容量 |
| [Fewer is More: Boosting LLM Reasoning with Reinforced Context Pruning v3](https://arxiv.org/html/2312.08901v3) | 2024-02-16 | 给已有两级 CoT 裁剪补奖励组件、长度超参与 Chat 版本对照；重要修订，不重复评分 | 深入完成 | 仅报告：不重收裁剪机制，不把示例数、token 和多次答案采样成本混算 |
| [Zero-Shot Position Debiasing for Large Language Models v2](https://arxiv.org/html/2401.01218v2) | 2024-02-16 | 指定分类对齐目标并更新偏置/非偏置主表；重要修订，不重复评分 | 深入完成 | 仅报告：不重收原去偏框架，不由训练样本重排推出无位置偏差 |
| [Are self-explanations from Large Language Models faithful? v3](https://arxiv.org/html/2401.07927v3) | 2024-02-16 | 补明推断采样配置、任务样本、分项 TGI 工作量和硬件口径；重要修订，不重复评分 | 深入完成 | 仅报告：不把原有干预当新增，更不把服务计时汇总当墙钟 |
| [Fourier Circuits in Neural Networks: Unlocking the Potential of Large Language Models in Mathematical Reasoning and Modular Arithmetic v1](https://arxiv.org/html/2402.09469v1) | 2024-02-16 | 将特定模加任务最大间隔解与 Fourier 频率分配关联；2+1+2=5 | 标准完成 | 仅报告：受限定理与模拟不证明任意实际模型的推理电路 |
| [Why Does Differential Privacy with Large Epsilon Defend Against Practical Membership Inference Attacks? v1](https://arxiv.org/html/2402.09540v1) | 2024-02-16 | 区分最坏 DP 保证与限定先验知识下的成员隐私评估；2+1+2=5 | 标准完成 | 仅报告：用作防御评估口径，不据条件实验提高生产隐私预算 |
| [CodeMind: A Framework to Challenge Large Language Models for Code Reasoning v1](https://arxiv.org/html/2402.09664v1) | 2024-02-16 | 把生成通过测试和预测执行结果拆成不同评价合同；2+2+2=6 | 标准完成 | 仅报告：代码能力评价反例，不授依靠模型跳过真实测试 |
| [NutePrune: Efficient Progressive Pruning with Numerous Teachers for Large Language Models v1](https://arxiv.org/html/2402.09773v1) | 2024-02-16 | 共用冻结权重，通过按阶段切换 mask/LoRA 让教师靠近学生容量；2+2+2=6 | 标准完成 | 仅报告：训练驻留机制与部署剪枝消费者不能混算 |
| [Jack of All Trades, Master of Some, a Multi-Purpose Transformer Agent v1](https://arxiv.org/html/2402.09844v1) | 2024-02-16 | 用共享序列骨干与模态读口做跨任务行为克隆，单列观测损失；2+2+2=6 | 标准完成 | 仅报告：专家数据/模拟器与真实行动能力分离 |
| [Why are Sensitive Functions Hard for Transformers? v1](https://arxiv.org/html/2402.09963v1) | 2024-02-16 | 用给定架构中输入敏感度与参数邻域尖锐性的联系约束可学性解释；2+1+2=5 | 标准完成 | 仅报告：有限宽深、长度和扰动极限不等一般不可表示 |
| [Selective Reflection-Tuning: Student-Selected Data Recycling for LLM Instruction-Tuning v1](https://arxiv.org/html/2402.10110v1) | 2024-02-16 | 教师提改写，学生按条件损失选择是否采纳，保留已有样本对照；2+2+2=6 | 标准完成 | 仅报告：读数衡量学生兼容性，不能决定标签真值 |
| [Reusing Softmax Hardware Unit for GELU Computation in Transformers v1](https://arxiv.org/html/2402.10118v1) | 2024-02-16 | 复用向量指数/归一数据通路计算近似 GELU 并核硬件成本；2+1+2=5 | 标准完成 | 仅报告：比较特定综合设计，不外推通用 GPU kernel 或整芯片面积 |
| [Uncertainty Decomposition and Quantification for In-Context Learning of Large Language Models v1](https://arxiv.org/html/2402.10189v1) | 2024-02-16 | 对示例选择与模型/解码配置变化做条件熵分账；2+1+2=5 | 标准完成 | 仅报告：受限 NLU 得分不能替自由生成的事实置信度 |
| [ChartAssisstant: A Universal Chart Multimodal Language Model via Chart-to-Table Pre-training and Multitask Instruction Tuning v3](https://arxiv.org/html/2401.02384v3) | 2024-02-16 | 加入与任务微调 UniChart 的定点对照并更新图表任务基线；重要修订，不重复评分 | 深入完成 | 仅报告：分开任务微调与零样本，不把旧图表预训重记 |
| [SWEA: Changing Factual Knowledge in Large Language Models via Subject Word Embedding Altering v2](https://arxiv.org/html/2401.17809v2) | 2024-02-16 | 增加 RippleEdits 去掉抑制项的消融与 CPU 匹配延迟；重要修订，不重复评分 | 深入完成 | 仅报告：检查编辑依赖与读取开销，不申全局事实替换 |
| [Policy Improvement using Language Feedback Models v2](https://arxiv.org/html/2402.07876v2) | 2024-02-16 | 明确 Touchdown 只评寻找目的场景，不含停驻与视角定位；重要修订，不重复评分 | 深入完成 | 仅报告：结论限定到子任务，既不重收训练机制也不重解为全任务成功 |
| [Rationality Report Cards: Assessing the Economic Rationality of Large Language Models v1](https://arxiv.org/html/2402.09552v1) | 2024-02-16 | 用按决策设置拆分的要素和可指定权重的量表暴露平均分反侧；2+1+2=5 | 标准完成 | 仅报告：是限定测试分布而非完整 Agent 选择或权限证明 |
| [Domain Adaptation for Contrastive Audio-Language Models v1](https://arxiv.org/html/2402.09585v1) | 2024-02-16 | 冻结音频语言主干，用未标注音频多视角学习域向量并观察跨域反侧；2+2+2=6 | 标准完成 | 仅报告：短时适配不保证其它域能力稳定 |
| [Probabilistic Reasoning in Generative Large Language Models v1](https://arxiv.org/html/2402.09614v1) | 2024-02-16 | 用具名数值抽取、图恢复和概率求解拆开端到端推理错误；2+2+2=6 | 标准完成 | 仅报告：外部求解器不验证输入语义或图结构真值 |
| [EFUF: Efficient Fine-grained Unlearning Framework for Mitigating Hallucinations in Multimodal Large Language Models v1](https://arxiv.org/html/2402.09801v1) | 2024-02-16 | 用对象级匹配代理标注，分别压低幻觉局部与保留句子质量；2+2+2=6 | 标准完成 | 仅报告：物体支持代理不是真值，不作删除保证或安全泛化 |
| [Simultaneous Machine Translation with Large Language Models v2](https://arxiv.org/html/2309.06706v2) | 2024-02-16 | 对已有增量翻译和前缀协议新增带 ASR 噪声的对照、语言覆盖和每输出 token 成本；重要修订，不重复评分 | 深入完成 | 仅报告：别把离线转录输入、算法延迟与真实流式端到端延迟混算 |

## 4. 证据与知识整合

### [QuRating v1](https://arxiv.org/html/2402.09739v1)

§§3–5、表 1–3。用双序比较生成成对标签，以四个评分头蒸馏成可复用文档分数；评分是采样倾向而不是准入真值。固定 30B token、1.3B 模型，Edu top-k 平均 ICL 40.2，温度 2.0 取样 46.7。保持域配比不能固定域内来源/人口留存；表 3 的 AboutMe 分类只是来源代理，不签模型公平。课程是在既定数据上的曝光顺序，不能将其增益记作选样改进；标注、全池评分和重训分账。

### [QUICK v1](https://arxiv.org/html/2402.10076v1)

§§3.2–5、图 7–8、表 1。离线改 packed weights 的交错布局，使低位载入对齐后续 MMA 所需的寄存器片段，DQ 后不再按基线先写回 shared memory 来重排；不等完全不走 shared memory。图 7 是 `M×8192×8192` 单 GEMM，最高 1.91× 对 AutoAWQ kernel；图 8 最高 1.94× 是 RTX 4090 Mistral-7B Decode token/s，单 A6000 的 vLLM 表 1 是另一口径。超大 batch（>512）仍可落后 FP16；不能倒推当时 TensorRT 支持、省去全部搬运、TTFT 或线上尾延迟。

### [Data Engineering for Scaling Language Models to 128K Context v1](https://arxiv.org/html/2402.10171v1)

§§3–5、表 4/5、图 3/4。保持 SlimPajama 原域份额，在各域内提高长样本比例，与整库偏向 Books 等长数据域不同。7B 以 80K 续训，该训练轨迹的单针检索在约 500M–1B token 时已在 80K 有效，第 5B 配置才展示该协议下 128K 外推，10B 的外推还有局部退步；不把 5B 当成其他配置的下限。近似 loss 下，per-source 与全局长度上采样的检索仍明显不同；须另验目标域和多证据任务。RoPE、packing 与实际训练长度随对照保存；作者关于长能力已在 4K 预训练时形成的解释不是此消融的证明。

### [The Butterfly Effect of Model Editing: Few Edits Can Trigger Large Language Models Collapse v1](https://arxiv.org/html/2402.09656v1)

§§3–6、图 2–5、表 1/3/4。§4 的 GPT-J/CounterFact 逐条独立编辑有高 PPL 异常；§5 表 1 则是 GPT-2-XL 的两个 ROME 单编辑个案：locality 1 / PPL 6274.74 / PIQA 0.5462，对 locality 0 / 68.38 / 0.7078。不把两处混作同模型或同分母。连续编辑以 normal/hard cases 分层跨三模型四方法；挑出的异常不能外推自然编辑事故率。ME-PPL 是受限语料上的报警代理，不是上线阈值，不能替无关能力、迁移和连续编辑的独立回归。

### [How to Train Data-Efficient LLMs v1](https://arxiv.org/html/2402.09668v1)

§§3–5、图 2/4/5、表 1。Ask-LLM 优先质量，Density 按表示空间覆盖减少冗余；后者更能保持原分布验证困惑度，但低密度可能是噪声而非罕见能力。T5 Small/Large 的主实验固定 524B 训练 token，缩小独立样本池会增加重复次数；不能把固定算力质量差、较早达到目标代理曲线、及全流程少付计算写成同一证明。需计入全池评分/表示统计，并检查替换模型、语料与采样比例后的反侧。

### [Do LLMs Know about Hallucination? An Empirical Investigation of LLM's Hidden States v1](https://arxiv.org/html/2402.09733v1)

§§3–5、图 2–6、表 1–2。用已知正误答案形成两份条件输入，分别与基准状态做余弦比较；TruthfulQA/HaluEval 的排序和外部参考条件是配对效应，不等单条未知回复的无标签置信度。所报方向与有限输出干预不证明模型“知道”外部事实，也不将原文支持或人工核验交给 probe。

### [Grounding Language Model with Chunking-Free In-Context Retrieval v1](https://arxiv.org/html/2402.09760v1)

§§3–4、表 3–4、局限。搜索先给文章，模型对全文 Prefill；在原文句首约束候选起点，再通过位置处的终止评分选择原文 span，重叠可合并。避免的是预切固定块和逐 token 输出证据，不是索引、全篇读取或原文回读。表 3 中 NarrativeQA 有 Full Article 18.7 高于 CFIC-7B 的 18.3 的切片；去掉 SFT 的较大反退也不能单归 span 选择。不以合法边界替句义支持或端到端延迟。

### [RS-DPO: A Hybrid Rejection Sampling and Direct Preference Optimization Method for Alignment of Large Language Models v1](https://arxiv.org/html/2402.10038v1)

§§2–4、表 1–3、图 2。同一 SFT policy 先生成多份回复，再用 RM 对同题打分，按间距筛对后跑离线 DPO；阈值过松有近似平局，过紧减少覆盖。表 3 固定阈值 0.85，列内 MT-Bench 最高在温度 0.9（5.51），AlpacaEval 最高在 0.8（77.33），不是一档通吃。Anthropic HH/WebGPT 上的 Llama-2-7B 对照依赖指定政策、标注者和评估协议，不以自动排序替代人类真值。

### [Rewards-in-Context: Multi-objective Alignment of Foundation Models with Dynamic Preference Adjustment v1](https://arxiv.org/html/2402.10207v1)

§§3–4、图 2–5、表 2。把 reward 向量加入 SFT 条件，另以多目标拒绝采样补稀疏的经验前沿，推断时按偏好设请求目标；并非每种偏好都训练一套模型。表 2 的 GPU-hours 只对应 Helpful Assistant 两个 reward、五个偏好设置，不能拼成图 5 的三目标结果或全流程成本。条件相关性不保证硬约束或样本外权衡；须把排序器、补样和独立回归记账。

### [Enhancing Large Language Model with Self-Controlled Memory Framework v2](https://arxiv.org/html/2304.13343v2)

点比 [v1](https://arxiv.org/html/2304.13343v1) 与 v2 §3、表 1–2、图 8。v1 的控制器、是否启用摘要及长文本示意不属新增。v2 加了 105 条中英探针（49 单轮、56 跨轮），分别测召回和命中后的回答，并在人审书籍/会议摘要上与 RecursiveSum 比较。召回与答案正确不同；有限标注和摘要偏好无法授无界对话记忆、真实应用时延或长期事实保真。保留本文新增评价，不重复写控制器。

### [Fewer is More: Boosting LLM Reasoning with Reinforced Context Pruning v3](https://arxiv.org/html/2312.08901v3)

点比 [v2](https://arxiv.org/html/2312.08901v2) 与 v3 §5、附录表 10–12。先按例、后按 token 的强化裁剪和部分组合 prompting 对照早已存在；新增证据限 Chat 基座/比较及奖励组件、token 目标与惩罚系数的独立消融。保 GSM8K 与所测 Llama 系列限制，短 prompts 不等所有依赖删除无损，短例省下的输入不抵全部裁剪器训练、prefill 与多次采答预算；不能推通用推理加速。

### [Zero-Shot Position Debiasing for Large Language Models v2](https://arxiv.org/html/2401.01218v2)

点比 [v1](https://arxiv.org/html/2401.01218v1) 与 v2 §3 式 7–9、§5 表 1–3、附录 C。软对齐伪响应与保有监督的双目标已有，目标加权/低资源分析也已在 v1。v2 将分类对齐明确为按置信加权的类标签项，与生成 token NLL 分开，并更新主表与案例。位置偏差切片按预定义数据划分，不能把近邻数据上的收益外推任意长度、位置/任务迁移或无偏证明；此处核论文目标和表，不核代码。

### [Are self-explanations from Large Language Models faithful? v3](https://arxiv.org/html/2401.07927v3)

点比 [v2](https://arxiv.org/html/2401.07927v2) 与 v3 §§4–5、附录表 1–5。MCTest、反事实/重要性/遮盖和 persona 对照已在 v2，不能再称新。v3 明列模型/数据、TGI 配置与各评价工作量；50 条并行的累计时长不是单请求或完整墙钟。行为变更是可检的必要证据，但任务/模型变化后阈值、替代解释与合法反事实仍要独立检查；一致不等真实内部因果。

### [Fourier Circuits in Neural Networks: Unlocking the Potential of Large Language Models in Mathematical Reasoning and Modular Arithmetic v1](https://arxiv.org/html/2402.09469v1)

§§3–5、定理 4.1、图 1–4。指定的单隐藏层网络、奇数模数和足够宽度下，最大间隔的解可用 Fourier 频率对齐解释；Transformer 部分另有特定注意力结构与合成实验。所报不同输入项数的 grokking 对照还改变模数以控制数据规模，不是单独改变难度的因果试验。最优解的性质更不是 SGD 从任意初始化会到达的保证。

### [Why Does Differential Privacy with Large Epsilon Defend Against Practical Membership Inference Attacks? v1](https://arxiv.org/html/2402.09540v1)

正文定义及指数/高斯机制分析。PMP 在已知父集合、指定抽样先验下讨论成员隐私，与逐一相邻数据集的最坏 DP 不同；图 1–4 的有限机制/数据配置只能解释为何部分经验审计比最坏界宽松，不能把一种保证折算成通用预算，也不能认为高 epsilon 本身安全。不采用攻击检测实现、复现或规避细节。

### [CodeMind: A Framework to Challenge Large Language Models for Code Reasoning v1](https://arxiv.org/html/2402.09664v1)

§§3–5、表 1–3。分别考给定现成程序预测输出（IER）、在模型写对的程序子集预测行为（DER）、按规格写出符合目标的程序（SR）；DER 的分母已由模型自身正确生成筛选，不能与 IER 平均作单任务因果。不同复杂度/API 切片的相对表现会变，结果不支持部署时由模型代替执行与测试。

### [NutePrune: Efficient Progressive Pruning with Numerous Teachers for Large Language Models v1](https://arxiv.org/html/2402.09773v1)

§3、图 2–3、§4 表 1/2。达到目标稀疏前，让学生追逐相近稀疏率的历史模型；目标处再分阶段读过去不同容量的教师。底座权重冻结并共享，切换的是快照的 mask/LoRA，不是两个模型在一次前向中免费完成。LLaMA zero-shot/PPL 的保留率属指定评估，同名 sparsity 不自动决定实际打包、kernel 或时延。

### [Jack of All Trades, Master of Some, a Multi-Purpose Transformer Agent v1](https://arxiv.org/html/2402.09844v1)

§§3–4、图 1/4、附录任务表。将观测、奖励与动作交错进 causal 主干并按模态解码，行为克隆另权衡观测预测与动作损失。Atari 等不同域按各自专家/随机参照归一，模拟任务和图文演示不是共同能力分母，不用专家归一均值证明真实闭环或替代安全授权。

### [Why are Sensitive Functions Hard for Transformers? v1](https://arxiv.org/html/2402.09963v1)

Corollary 5、Thm. 6、图 1–4。为给定的有界输出 Transformer 将均匀布尔输入下的平均敏感度连接到局部参数扰动损失；定理有 `d≥12L`、长度趋无穷和扰动半径极限的次序限制。此为首版陈述；[02-28 日报](../28/README.md)的 v2 修订排除等号端点，不以后版替本窗原文。PARITY/MAJORITY 的实验区分损失几何与表达能力，不证明任意优化器失败、任意短序列无法学习或 CoT 运行时特性。

### [Selective Reflection-Tuning: Student-Selected Data Recycling for LLM Instruction-Tuning v1](https://arxiv.org/html/2402.10110v1)

§§3–5、表 1–3。从已有指令/回复出发由教师分别改写，学生条件分数决定采用或保留原候选；这与无条件消费更强教师内容不同。Alpaca/WizardLM 对照同时受候选池、教师生成和自动评审影响；兼容性不等事实支持，不从较少训练样本推造数或完整训练费用降低。

### [Reusing Softmax Hardware Unit for GELU Computation in Transformers v1](https://arxiv.org/html/2402.10118v1)

正文方法、表 I/II。将近似 GELU 需要的归一运算放到原 softmax 单元的数据通路，结合近似指数并允许向量化计算。仅比较 45 nm、500 MHz 目标的 HLS/逻辑综合及功耗估计；限定 NLP 质量与近似误差不能签任意算子融合、实测芯片功耗或 LLM 服务加速。

### [Uncertainty Decomposition and Quantification for In-Context Learning of Large Language Models v1](https://arxiv.org/html/2402.10189v1)

§§3–4、图 2–4、表 1–3、Limitations。以指定潜变量模型和生成采样拆示例与配置带来的不确定性，抽取承载答案的 token 概率再聚合。不同域示例、语义 OOD 和错分检测的人口与 AUC 不等同；自由生成难界定关键 token，不能拿短分类任务熵值给开放事实校准或阈值。

### [ChartAssisstant: A Universal Chart Multimodal Language Model via Chart-to-Table Pre-training and Multitask Instruction Tuning v3](https://arxiv.org/html/2401.02384v3)

[v2](https://arxiv.org/html/2401.02384v2)已含 chart-to-table 和多任务 SFT、去 arXiv 语料的对照。v3 表 9 增加任务专用微调的 UniChart 比较，表 4–6 也更新基线及零样本条件；它测试目标监督变化时结论能否保留，不能把微调表充当零样本实绩。图表类型、参考表与数据构造仍有限制；不重报旧对齐方法或把局部 QA 改善误认为任意图表上的数值一致。

### [SWEA: Changing Factual Knowledge in Large Language Models via Subject Word Embedding Altering v2](https://arxiv.org/html/2401.17809v2)

[v1](https://arxiv.org/html/2401.17809v1)已有输入侧融合、抑制、CounterFact/zsRE 和 RippleEdits。v2 表 4 定点移除抑制项，RippleEdits 指标多数变差但有不变及反向，样本还先按模型可处理的事实筛选；附录 C/图 4 补 CPU 匹配增加平均延迟，不能把 GPU 没多载权重写成推理零成本。保留上述新反证，不把键匹配或局部改写签为全局一致、真正遗忘或服务 SLO。

### [Policy Improvement using Language Feedback Models v2](https://arxiv.org/html/2402.07876v2)

点比 [v1](https://arxiv.org/html/2402.07876v1) 与 v2 的评测设置、表 3 和附录 Touchdown 说明。v2 明确该结果只测是否找到正确场景，不含在正确位置停住以及面向指定对象；表格未据此加入一次新全任务实验。此前用宽泛 task completion 概括会误解分母，应保留此限定，不能据同一表宣称完整地图导航或真实部署成功。只记评价范围更正。

### [Rationality Report Cards: Assessing the Economic Rationality of Large Language Models v1](https://arxiv.org/html/2402.09552v1)

§§3–5、图 1–4、表 1–2。按单方/多方等设置拆要素，固定可以判分的题型实例后才依用户 rubric 聚合，以免总分隐藏依赖关系或不同效用。14 个模型的零温度测试含模板化生成与表示变体，不能把模型排序当未经建模的真实人类效用或多轮执行可靠性。

### [Domain Adaptation for Contrastive Audio-Language Models v1](https://arxiv.org/html/2402.09585v1)

§3、§5、表 1–3。对同一未标注音频取增强视图，用熵相关目标优化域向量，保原 CLAP 主干与类别读口；一与五样本分账。作者的 12 个分类任务和跨域迁移表只支持相应适配人口，匹配错误的域仍需用原零样本路径回退；模型冻结不等运行时无迭代或跨域零退化。

### [Probabilistic Reasoning in Generative Large Language Models v1](https://arxiv.org/html/2402.09614v1)

§§4–6、表 1–6。BLInD 用已知生成网络定义题与参考解，数值/边的抽取错误与给定图上的求解各自计分，并在改造的 CLADDER 上看外推。程序或逻辑求解器在正确输入上能消除一部分算术错，但不证明文字映射对、现实数据符合生成结构或下游可脱离人工验证。

### [EFUF: Efficient Fine-grained Unlearning Framework for Mitigating Hallucinations in Multimodal Large Language Models v1](https://arxiv.org/html/2402.09801v1)

§§3–5、图 2–3、表 2–3。先从生成字幕提取对象，用图文相关分数构造正/负对象和句级数据，区分对象局部调整与句级保留。CHAIR、MHumanEval 与 BLEU/流利度是不同指标，移除组件的对照证明取舍而非 CLIP 已逐物体验证；相关度噪声、漏标和语用偏差均需人工/原图回核。不得引申为训练数据永久删除或真实视觉安全。

### [Simultaneous Machine Translation with Large Language Models v2](https://arxiv.org/html/2309.06706v2)

点比 [v1](https://arxiv.org/html/2309.06706v1) 与 v2 §§3–4、表 2、图 4–5。read-n 增量翻译与基于放宽 beam 同意的可提交前缀在 v1 已有；v2 新比较九语言对、预先离线取得的带错 ASR 转录（作者报告平均 WER 17.31）及每个目标 token 生成时间。固定输入转录有助于对照 MT 抗噪，不是流式 ASR+MT 系统联测。BLEU/COMET、LAAL 和计算耗时各归其口径；投票一致不授内容已正确，新增只作为评价证据。

## 5. 缺口与下一步

- **本窗终态保留项。** 以下外部缺口不用于正面证据、Books 或无遗漏断言，只在取得列明的同期原件时定点重开。
- **邻窗日期：** Sora 原榜外的公告及技术正文在本窗可见，但 OpenAI RSS 的公开日期字段落北京 02-15；只在可核首公开的唯一窗口记一次，不据回放重复。V-JEPA 仅作具名邻窗对齐，需对应发布页或原稿的可校时时间。Gemini 1.5 已以实际早 PDF 回放确证窗前，不把后版拼回当窗。
- **早稿及会议保留：** GRIT / Social Reward 只重开早稿与本榜版本的日期/内容归属，有可校时的早期作者页、可读论坛历史或与当时工件绑定的见证时复核，不以晚存档或会务接收充当日期。见发现账，不据它们作本窗正面结论。
- **历史机构缺口：** 只在能夹住本窗的同期索引或具名原件到达时重开 §2 的对应切片。保存真实 403 和返回无实体的停止点，不记为零材料；混元保持暂停。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复算同期原榜 692 个唯一 ID、三栏 366/84/242 及实际尾项，核 30 个拟入选项的准入、确版关键证据、反侧和 Books 处置，并把 8 项修订与其前版定点对照。排除复核覆盖 N40、N152、N208、C428，N234/N249 的同家族正式先发，R498/R536/R597/R640/R643/R644/R648/R650/R654/R658/R680 的版差和六个安全排除身份；不把宽榜抽检说成逐项审阅。Gemini 用实际 58 页早版 PDF 响应和正文确认窗前；Sora、V-JEPA、GRIT、Social Reward 不以回放、迟到目录或验证页给首公开补证。对 Ch49 和 Ch22 逐字写前复核后，重读实际写入与两侧内容；Ch49 删除不带形状的峰值，Ch22 明确继续训练 token 口径，二者均未改相邻机制的边界。V3 结构与一致性校验通过，未做源码复现或扩大来源范围。
