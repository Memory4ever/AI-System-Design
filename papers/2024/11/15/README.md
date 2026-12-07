# Daily Research — 2024-11-15

**规范：** V3
**窗口：** 2024-11-14 ～ 2024-11-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:06:13+08:00

## 1. 结论

本窗最有长久价值的一项是 BPE 训练的目标区分：贪心近似地最大化省下的符号数，并不保证最终符号串的长度也近似最优。这一区分已写入 `MODEL-TOKENIZER` Ch11。工程上仍要固定预分词和合并预算，在留出语料上单独测实际长度。

另两组证据回答的是验收问题。TREC 同一批检索运行上，自动 qrels 保持了较高的跨 run 排名一致性，却不等于逐条人标或逐主题结论可替换。Llama-3-70B 继续预训练中，所测 FP8 recipe 同时出现较高记录吞吐和 loss spikes，但两组硬件、互联和并行配置都不同，不能将差异归因于 dtype 一项。

arXiv 原榜 577 条仅用于覆盖定位。范围筛查及跨源去重后保留 31 个家族：17 项标准审阅、12 项深入审阅、2 项关闭判断，含 10 项重要修订。Books 实际整合 1 项；其余在 §3–4 记录已有覆盖或仅报告。用户暂停项另行隔离。

## 2. 来源覆盖

检查依据、查询、分页停止点、代表性排除及日期原始字段见[本日记录](../_sources/daily-20241115/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 Research/RSS 到 11-15 与 11-13 邻项；11-14 macOS 版本说明有 Work with Apps 初期 beta | 已检查 | 只证明发布和读取边界；未披露性能或内部实现 |
| SRC-ANTHROPIC | Research、News 与 Claude/computer use/Agent 定点查，10-22、11-25 官文夹窗，未恢复本窗相关项 | 已检查 | 现存目录不是当日冻结副本 |
| SRC-GOOGLE-AI | DeepMind、Google Research 2024、Gemini 官方 API 11-14；区分 11-21 别名变动与当日 iPhone 发布 | 已检查 | 与之可分的来源已查；具名暂停家族见 §5 |
| SRC-META-AI | 研究及官方目录页 12，11-14 定点对应 4 月已有 theorem-proving survey | 已检查 | 不以目录日期冒充首次正文 |
| SRC-QWEN | 官方 Blog RSS 对 11-12 Coder 与 11-15 Turbo 1M 精确时区 | 已检查 | 1M 的准确公开时刻在窗外 |
| SRC-DEEPSEEK | API 更新记录 9-05→12-10 邻项及官方 R1-Lite 11-20 | 已检查 | 不用邻日模型填充本窗 |
| SRC-MOONSHOT | Kimi Blog 和 Changelog 11-04→12-02、历史仓库窄查 | 已检查 | 未命中当窗相关官方原件；历史完整性以可访问范围为限 |
| SRC-TENCENT-HUNYUAN | 按用户要求停止；不打开、恢复或使用不可分的源项 | 受阻 | 用户恢复后才重开，见 §5 |
| SRC-ZAI | 官方 Research、Release Notes、GLM-4-Voice 仓库与日期定点 | 已检查 | 现存研究目录历史不完整，未证实本窗相关原件 |
| SRC-BYTEDANCE-SEED | 2024 年论文及博客 page token 0/20；11-13 LSH-MoE 对照更早 OpenReview | 已检查 | 目录及首稿日期不混用 |
| SRC-BAIDU-ERNIE | 博客、官方仓库、千帆 2024 年 11 月 changelog 14 日三行 | 已检查 | 有可用性/接口记录，无机制披露 |
| SRC-XIAOMI-MIMO | 官方首代报告/仓库身份，时间晚于目标历史窗 | 不适用 | 无 |
| SRC-MINIMAX | 中英文与 Agent Tech 技术入口、历史日期定点；11-14 的站点条款变更非研究 | 已检查 | 现存目录未提供完整 2024 日档 |
| SRC-ARXIV | Wayback 官方榜 New 317/317、Cross 45/45、Replacement 215/215；以登记主题补检并核候选公开版本 | 已检查 | 未将范围外条目计入覆盖通过；修订及具体材料限制见 §5 |
| SRC-OPENREVIEW | 仅由 LSH-MoE、PERFT、DST、SAE 等首稿线索触发原站 title search 核正文权限与 `odate` | 已检查 | 暂停 family 不查、不采用，见 §5 |
| 表外：[ACL Anthology](https://aclanthology.org/events/emnlp-2024/) | EMNLP 2024 由两条榜内候选触发：11-08 摄取提交中的 PDF 及定点正式稿去重 | 已检查 | 未以会期批量插入其他论文 |
| 补检：[GitHub Search API](https://docs.github.com/en/rest/search/search) | 定点查相关组织截至 11-14 北京窗口的仓库及明确仓库活动，回官方仓库核 | 已检查 | 仓库创建不代表模型/版次发布 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Theoretical Analysis of Byte-Pair Encoding](https://arxiv.org/html/2411.08671v1) | 2024-11-14 | 区分 greedy 的省符号保证与最终长度无常数保证；3+1+3=7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 BPE](../../../../books/part-02-model/11-tokenizer.md#bpe从最小单元逐步合并) |
| [Balancing Speed and Stability: The Trade-offs of FP8 vs. BF16 Training in LLMs](https://arxiv.org/html/2411.08719v1) | 2024-11-14 | 70B 继续预训练中局部精度 recipe 的稳定性反例；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#低比特-training-graph无偏不等于免费)，保留硬件混杂 |
| [A Large-Scale Study of Relevance Assessments with Large Language Models: An Initial Look](https://arxiv.org/html/2411.08275v1) | 2024-11-14 | 同 runs 替换 qrels，检验系统排名、单题与单条标签为何不能互换；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66，qrel 与排序](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#跨-query-的共同尺度与参考重标不能静默改写旧人口) |
| [A Comparative Study of Discrete Speech Tokens for Semantic-Related Tasks with Large Language Models](https://arxiv.org/html/2411.08742v1) | 2024-11-14 | 同轻量 LLM 比较离散码与连续输入，拆出粒度与层选择的任务损失；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 连续/离散](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |
| [Open-World Task and Motion Planning via Vision-Language Model Inferred Constraints](https://arxiv.org/html/2411.08253v1) | 2024-11-14 | 由 VLM 提候选离散/连续约束，几何求解和可执行性另验；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，语义动作和可执行性分责 |
| [Can sparse autoencoders be used to decompose and interpret steering vectors?](https://arxiv.org/html/2411.08790v1) | 2024-11-14 | SAE 激活重建域与干预向量域不同，正系数限制可能误导解释；3+1+2=6 | 标准完成 | 仅报告：所测 SAE/方向的反例，不建立干预机制的通用分解方法 |
| [Evaluating World Models with LLM for Decision Making](https://arxiv.org/html/2411.08794v1) | 2024-11-14 | 将 transition 的决策用途拆成验证、动作候选与规划，暴露 horizon 和组合误差；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，按行动用途和 rollout 评估 |
| [Hopfield-Fenchel-Young Networks: A Unified Framework for Associative Memory Retrieval](https://arxiv.org/html/2411.08590v1) | 2024-11-14 | 重要修订（早稿扩展）：一般后变换和结构化关联精确检索的能量、margin 条件；不重复评分 | 深入完成 | 仅报告：补充关联记忆理论分支，不视为 Transformer/Agent memory 的替换 |
| [Latent Space Disentanglement in Diffusion Transformers Enables Precise Zero-shot Semantic Editing](https://arxiv.org/html/2411.08196v1) | 2024-11-14 | 重要修订（早稿扩展）：EIM 将启发式文本差改为 HSDS 的目标编辑方向，并新增解耦诊断；不重复评分 | 深入完成 | 仅报告：受限模型、编辑族与诊断；不声称通用潜空间解耦 |
| [Beyond the Safety Bundle: Auditing the Helpful and Harmless Dataset](https://arxiv.org/html/2411.08243v1) | 2024-11-14 | 数据治理反证：内容选择改变安全拒答与人口切片，平均行为不能代替切片；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，偏好标签目标与分布分责 |
| [Dynamic Subset Tuning: Expanding the Operational Range of Parameter-Efficient Training for Large Language Models](https://arxiv.org/html/2411.08610v1) | 2024-11-14 | 在训练中更换可训练的原坐标，给 rank adapter 外的可分发差值分支；2+2+2=6 | 标准完成 | 仅报告：证据限同参数预算的训练及单请求覆盖写测量 |
| [Enhancing Multimodal Query Representation via Visual Dialogues for End-to-End Knowledge Retrieval](https://arxiv.org/html/2411.08334v1) | 2024-11-14 | 文字条件下选视觉 patch，而非先用 caption 丢掉查询相关信号；2+1+2=5 | 标准完成 | 仅报告：局部检索表示和训练数据共同变化，不另立 RAG 节点 |
| [On the Role of Speech Data in Reducing Toxicity Detection Bias](https://arxiv.org/html/2411.08135v1) | 2024-11-14 | ASR 渠道的错误与纯文字 classifier 的人口偏差可分开比较；2+1+2=5 | 标准完成 | 仅报告：两语种 MuTox 切片，不是语音可消除偏差的保证 |
| [Joint Diffusion models in Continual Learning](https://arxiv.org/html/2411.08224v1) | 2024-11-14 | 分类和扩散回放共享参数，联合蒸馏检验新任务/旧任务退化；2+1+2=5 | 标准完成 | 仅报告：小型图像课题，未验证大模型持续更新条件 |
| [NVCiM-PT: An NVCiM-assisted Prompt Tuning Framework for Edge LLMs](https://arxiv.org/html/2411.08244v1) | 2024-11-14 | 在资源受限的 prompt bank 路径中将 store/retrieve 与复训分离，核子系统代价；2+2+1=5 | 标准完成 | 仅报告：硬件建模与局部检索条件，不证明真实边端全链路 |
| [VALTEST: Automated Validation of Language Model Generated Test Cases](https://arxiv.org/html/2411.08254v1) | 2024-11-14 | token likelihood 可过滤部分无 oracle 测试，但要另计 mutation/覆盖率；2+1+2=5 | 标准完成 | 仅报告：限具有 logprobs 及离线标注的 Python 任务 |
| [EgoVid-5M: A Large-Scale Video-Action Dataset for Egocentric Video Generation](https://arxiv.org/html/2411.08380v1) | 2024-11-14 | 同时标相机运动与文本动作，清洗策略对动作对齐提供可变设计；2+2+2=6 | 标准完成 | 仅报告：检验 action-conditioned 视频而非有因果验证的环境模型 |
| [Separating Tongue from Thought: Activation Patching Reveals Language-Agnostic Concept Representations in Transformers](https://arxiv.org/html/2411.08745v1) | 2024-11-14 | 用激活替换区分输出语言和被翻译词，反证同一位置同一阶段绑定二者；2+1+3=6 | 标准完成 | 仅报告：简单词语翻译局部干预，不泛化语言无关推理 |
| [Measuring similarity between embedding spaces using induced neighborhood graphs](https://arxiv.org/html/2411.08687v1) | 2024-11-14 | 用对齐样本邻近关系量化局部同构，不把单个全局 embedding 相似度当成任务等价；2+1+2=5 | 标准完成 | 仅报告：有对应点且任务相似度匹配的两组例子 |
| [TIPO: Text to Image with Text Presampling for Prompt Optimization](https://arxiv.org/html/2411.08127v1) | 2024-11-14 | 小 LM 在图像生成之前按目标 prompt 分布扩展，代替每张反馈优化的一条条件分支；2+1+2=5 | 标准完成 | 仅报告：特定 prompt 数据/生成器评估，不等价于更忠实的用户意图 |
| [ChatGPT macOS — Work with Apps](https://help.openai.com/en/articles/9703738-chatgpt-macos-app-release-notes) | 2024-11-14 | 早期 beta 把应用内内容接到对话上下文；可读不等于可写；2+2+1=5 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)，上下文接入与动作由不同边界管理 |
| [Gemini API `gemini-exp-1114`](https://aistudio.google.com/docs/changelog#11-14-24) | 2024-11-14 | 实验模型 ID 可单列与固定；1+1+1=3 | 已关闭 | 仅报告：发布事实，无模型或系统机制资料 |
| [千帆模型精调 2024-11-14 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/om5aq2brc#2024%E5%B9%B411%E6%9C%88) | 2024-11-14 | RLHF 增量与多图 SFT 更新兼容集合；1+1+1=3 | 已关闭 | 仅报告：发布与适用范围，不证明继承状态/质量 |
| [Uncertainty of Thoughts: Uncertainty-Aware Planning Enhances Information Seeking in Large Language Models](https://arxiv.org/html/2402.03271v3) | 2024-11-14 | 重要修订：替换/增加模型对照并补闭集重复评估，明确信息增益的集合假设；不重复评分 | 深入完成 | 仅报告：本窗扩大证据，不改通用规划原则 |
| [Quantifying and Mitigating Unimodal Biases in Multimodal Large Language Models: A Causal Perspective](https://arxiv.org/html/2403.18346v4) | 2024-11-14 | 重要修订：补交替干预、CAVE 工作流和评估比较的证据；不重复评分 | 深入完成 | 仅报告：数据构造和干预只支持局部模态捷径诊断 |
| [CoBL-Diffusion: Diffusion-Based Conditional Robot Planning in Dynamic Environments Using Control Barrier and Lyapunov Functions](https://arxiv.org/html/2406.05309v2) | 2024-11-14 | 重要修订：更新动力学一致性、离散安全性和回退的证据边界；不重复评分 | 深入完成 | 仅报告：有限场景低碰撞不等于真实执行安全证书 |
| [A Single Transformer for Scalable Vision-Language Modeling](https://arxiv.org/html/2407.06438v2) | 2024-11-14 | 重要修订：增加速度、外推和极端图像分辨率的对照；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，视觉入口与统一骨干条件 |
| [Data-Prep-Kit: getting your data ready for LLM application development](https://arxiv.org/pdf/2409.18164v2) | 2024-11-14 | 重要修订：补齐 Ray 处理单元和可序列化/重初始化的限制；不重复评分 | 深入完成 | 仅报告：具体 artifact 路径，无跨集群或端到端成本验证 |
| [LoTLIP: Improving Language-Image Pre-training for Long Text Understanding](https://arxiv.org/html/2410.05249v5) | 2024-11-14 | 重要修订：改长文图对照及明确 token 上限和限制；不重复评分 | 深入完成 | 仅报告：离线召回修订不证明其他 encoder 或服务收益 |
| [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI](https://arxiv.org/html/2411.04872v2) | 2024-11-14 | 重要修订：加入高难自动验题的二次人工复核误差；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，gold 与评分器均需复核 |
| [Chinese SimpleQA: A Chinese Factuality Evaluation for Large Language Models](https://arxiv.org/html/2411.07140v2) | 2024-11-14 | 重要修订：调整主结果拒答/错误率及衍生结论；不重复评分 | 深入完成 | 仅报告：更正本题库评价，不把拒答与正确事实率合并 |

## 4. 证据与知识整合

### [Theoretical Analysis of Byte-Pair Encoding](https://arxiv.org/html/2411.08671v1)

v1 §1 定义 OMS 的全替换与 OPE 的部分替换；每步按实际可执行非重叠替换数贪心。Thm 1.1 在 merge 步数 `k` 是输入时两者 APX-complete；§3/Thm 1.2 将 OPE utility 的实际最坏逼近比例夹在 `0.333 < α ≤ 0.625`，不是说每个输入都至多达到 0.625；§4/Thm 1.3 对最小化剩余长度给出 `Ω(n)` 比值反例。目标在精确优化时等价、比值分母却不同。该结论是离线符号串搜索，不涉及已部署 token ID、跨不可合并的预分词边界、实用语料平均或 LM 性能。[Ch11 已实际写入](../../../../books/part-02-model/11-tokenizer.md#bpe从最小单元逐步合并)：示例之后、固定编码之前；实际写后核原文与两侧，保留工程上按真实长度验收的独立条件。

### [Balancing Speed and Stability: The Trade-offs of FP8 vs. BF16 Training in LLMs](https://arxiv.org/html/2411.08719v1)

v1 表 1、图 1–3、附 A–B：70B Llama-3 继续预训练约 100B 多语/代码 token，Megatron-Core 0.6.0、TransformerEngine 1.6、FP8 hybrid 与 `most_recent` amax/history 1。BF16 为 A100 40GB/HDR，DP2/TP8/PP16；FP8 为 H100 SXM5 94GB/NDR200，DP4/TP4/PP8；共同 global batch=1024。415 与最高 570 TFLOPS 不是同设备消融，不等于达同等质量的 wall time。图中有 FP8 loss spikes 及日语代码/数学较明显退步、QA 较稳，英语趋势更不分明；独立重复/不确定性与服务并发/SLO不适用或未披露。证据只支持把 recipe、并行/硬件和分任务质量一起验，不能判任一格式普适。Ch28 已把训练的 precision policy 和收敛/端到端成本分开。

### [A Large-Scale Study of Relevance Assessments with Large Language Models: An Initial Look](https://arxiv.org/html/2411.08275v1)

v1 §3.1–3.3、§4 表 1–3/图 3：TREC 2024 RAG 19 队/77 runs，按共同题集比较全人工、LLM 过滤后人判、人改机器标注和全 UMBRELA。nDCG@20/100、Recall@100 的 Kendall 是 **run 级**跨题排序，§4.2 还单列 per-topic 平均，并用不同 topic subsample 做区间；§4.3 单条混淆矩阵仍显示人工较严，且不同人工流程不是同一批判分员/题集上的完全 factorial 替换。得到的是局部 ranking 资格，人机组合未显示明显改善，不是标注准确度真值、成本 TCO 或普遍无需人工。Ch66 已明确同年 qrel 替换也要分别看 label agreement 与 rank correlation，并在高分歧处重审。

### [A Comparative Study of Discrete Speech Tokens for Semantic-Related Tasks with Large Language Models](https://arxiv.org/html/2411.08742v1)

v1 §II–IV、表 I–V/图 2：Qwen1.5-0.5B 比较 HuBERT-Large/WavLM-Large 最后一层特征上的连续 adapter 和 K-means/BPE，覆盖 ASR、音素、keyword、意图及语音翻译。连续输入多项更强，但音素例外，离散配方在作者设定训练至收敛更短；不能把训练时间等同上线延迟。两组词表/adapter/序列不同，差值不证明单一离散化因果；表 I 只说明 ASR 码本大小的边际取舍，亦未验大模型生成。Ch23 已要求表示域、容量与下游 consumer 独立验收。

### [Open-World Task and Motion Planning via Vision-Language Model Inferred Constraints](https://arxiv.org/html/2411.08253v1)

v1 §3–4 定义 open-world predicate、部分计划和求解器调用的语言约束；VLM 补物体/空间语义，两类候选仍由 TAMP 绑定 primitive、场景几何与约束。§5 图 3、附 A 给 GPT-4o 仿真 RAVENS-YCB 的 3 任务×5 初始种子，仿真向各法提供正确任务计划，隔离的是连续参数求解，不是完整长程自主规划；真机为双 Kinova 演示。去掉反复修正并非全退化，但翻杯场景较差；VLM 生成约束语法是主要失败。Ch26 已把语言/动作提案、可执行控制和真实环境安全包络分别验收；未声称模型代码满足安全保证。

### [Can sparse autoencoders be used to decompose and interpret steering vectors?](https://arxiv.org/html/2411.08790v1)

v1 §3.1–3.2、图 2–4、附 B–C：Gemma 2 2B 指令版 layer 14 以 Gemma Scope SAE 直接解释 CAA 差量；原向量与零向量得到相近 top feature，显示 bias 可主导，单调缩放范数不能修复方向分布。被试 SAE 限非负组合，语义相关但负向 projection 无法忠实承载。附 C 有其他所测行为但无多模型/训练模式的机制穷尽。这里仅是在干预向量域使用激活重建器时需检查干预与重建的 functional equivalence，不证明 SAE 都不能用于干预解释。

### [Evaluating World Models with LLM for Decision Making](https://arxiv.org/html/2411.08794v1)

v1 §4–6 与环境附录：在 31 个环境中规定了 rule-based policy 和分离的 policy verification、action proposal、policy planning 指标，以 GPT-4o/mini 对比知识依赖、horizon 和各角色串接。长程或组合的稳定性较低，不等于隐藏的 LLM state 就是环境状态；规则可验证任务覆盖不等于物理控制域或所有策略，结果限制在两模型及所测协议。Ch25 已按 rollout horizon、行动条件、真实执行/状态反馈约束这一判断。

### [Hopfield-Fenchel-Young Networks: A Unified Framework for Associative Memory Retrieval](https://arxiv.org/html/2411.08590v1)

精确新版 §3.1–3.3/§4.6/§5 对照[较早稿](https://arxiv.org/html/2402.13725v1)：不再限 post-transform 为基本平方范数，由两个 Fenchel–Young loss 构造能量，使用额外变换并将 sparse margin 扩到结构化 SparseMAP 内的关联检索。精确检索须分数满足 margin、记忆候选和结构假设；不是任何 embedding 近邻、标准注意力一个因素或 Agent 长期事实记忆可靠。辅以模拟与图像等小型任务，未测通用 serving；作为理论分支留本报告。

### [Latent Space Disentanglement in Diffusion Transformers Enables Precise Zero-shot Semantic Editing](https://arxiv.org/html/2411.08196v1)

精确新版 §2–5 与附 A 相关假设，对照旧 [EMS](https://arxiv.org/html/2408.13335v1)：共享图文 latent 的观察早已有；新增 EIM/HSDS 取得针对所给语义的方向及量化编辑相关/非相关变化的评价。消融检查仅文字、仅图像和联合 latent、编辑强度及双向编辑障碍；依赖源图/描述、模型的目标语义与优化预算，不证线性独立语义基或无差别无损。主线依然是 Ch24 的条件生成/修正；这个特定估方向方法及小数据证据不扩展为教材定律。

### [Beyond the Safety Bundle: Auditing the Helpful and Harmless Dataset](https://arxiv.org/html/2411.08243v1)

v1 §3–5/表 1/图 2/§7：对 HH 讨论标签含义及数据构成，用 GPT-2 large、Pythia 2.8B、OPT 2.7B 做 SFT/DPO，学到的安全拒答由数据子集与身份用语切片而异。XSTest/XS-ID 的字符串拒绝检测、旧小模型、有条件的训练样本量变化和较短生成上限，不允许把结果写成所有对齐模型的全面安全性。拒绝、正确回应和不同子群必须分账；Ch27 已有数据治理与偏好标签不能被单一平均目标代替。

### [Dynamic Subset Tuning: Expanding the Operational Range of Parameter-Efficient Training for Large Language Models](https://arxiv.org/html/2411.08610v1)

v1 §2/§4 与附 A–E：对预训练权重与当前参数的差异打分、按分区限制可训练坐标并轮换；导出是本来参数的稀疏替代差值，不是叠一个低秩支路。Gecko/Otter 与 T5 的 QA/MT/超级基准验证相同可训练参数比例，不代表训练期间显存槽位/梯度计算相同；图 3 的慢速来自每请求覆盖写的局部实现，不是任意多租户 engine 的吞吐。需要按坐标身份管理 optimizer 及 checkpoint，不把参数量等同运行成本。

### [Enhancing Multimodal Query Representation via Visual Dialogues for End-to-End Knowledge Retrieval](https://arxiv.org/html/2411.08334v1)

v1 Our Approach/图 2–3、实验表 1、3–5：对文本条件有用的视觉局部做 partial convolution 聚合，同时 ViD2R 把视觉对话重制成检索数据。将 end-to-end RAG 收窄为多模态 query→文本证据检索；零样本、微调、带 caption 配方分别列，消融才支持视觉信息参与而不仅是更强训练数据，仍无完整回答质量/线上成本证明。

### [On the Role of Speech Data in Reducing Toxicity Detection Bias](https://arxiv.org/html/2411.08135v1)

v1 表 2、§4、7–8/图 2–6：相同来源按组别/歧义标注与复核，比较文字/原始 ASR/纠正 ASR/消费音频；英西两语中部分 false-positive 偏差随访问音频而减小，纠正转写没有同步消除偏差。分类器训练是否见语音也不同，不能用该组对照断言任意语音模型都有更公平决策；标注者不一致和片段缺背景都保留。

### [Joint Diffusion models in Continual Learning](https://arxiv.org/html/2411.08224v1)

v1 §4/§5 表 1–3：局部新类模型、旧全局模型各供样本，由共享 diffusion/classifier 训练并蒸馏到全局。CIFAR10/100 类增量与半监督配置、五/十任务及三个 seeds 分离；去掉蒸馏与 joint 表示各有损失。比较的是小图像分类/forgetting，不是可不保留原数据的普遍质量保证；再生成、两模型训练和真实任务复核仍需预算。

### [NVCiM-PT: An NVCiM-assisted Prompt Tuning Framework for Edge LLMs](https://arxiv.org/html/2411.08244v1)

v1 §III.A–D、§IV/表 II 和图 5：把多个用户/任务的已优化 virtual tokens 放到 NVM 并以多尺度点积分数查询，不是将完整 LM 微调塞进存储阵列。作者区分搜索与噪声感知阶段；RRAM、FeFET 与 CPU 的延迟/能耗取自设备因素与指定实验设置，不是端到端同硬件量产测试。新域找不到匹配 prompt 时仍需训练/回退，用户数据保存、设备老化、更新事务均不能从矩阵速度推出。

### [VALTEST: Automated Validation of Language Model Generated Test Cases](https://arxiv.org/html/2411.08254v1)

v1 §3–5/表 1、2、5、6：以测试输入/期望输出 token 概率的统计量训练过滤器，在 HumanEval、MBPP、LeetCode 的三个生成源上，对留存比例和 validity、line coverage、mutation score 分账。MBPP 文档较弱、部分错误漏检，阈值配方会随测试题族变化；正确性监督来自评价所用 oracle 而非概率本身。过滤后纠错还要追加生成，不等于上线自动验证正确性。

### [EgoVid-5M: A Large-Scale Video-Action Dataset for Egocentric Video Generation](https://arxiv.org/html/2411.08380v1)

v1 §3–5/图 2、4、5、6/表 2–3：并存连续视角轨迹与动作文字，统一对齐后驱动生成；光流等过滤会选择可见运动人口，作者在 DynamiCrafter 等基线上试不同数据策略与部件。视频一致性、文本对齐、镜头控制不等于经过干预验证的世界状态、跨任务物理规律或可执行 VLA。仅采用为动作条件数据的一条构造证据。

### [Separating Tongue from Thought: Activation Patching Reveals Language-Agnostic Concept Representations in Transformers](https://arxiv.org/html/2411.08745v1)

v1 §2–4、图 3–6、附 B–C/Limitations：以 Llama 2 7B 为主要对照，固定译词模板，交换目标语言和概念的残差流，比较多语言平均与随机源/空模板；有可分的层区间和平均的局部表现提升。额外模型在附 C，不是独立复现。probe 与词级模板定义可见现象，不能外推所有抽象推理或所有 token 的语义坐标。

### [Measuring similarity between embedding spaces using induced neighborhood graphs](https://arxiv.org/html/2411.08687v1)

v1 §3.2–3.3、4.1–4.2：配对样本各自建 kNN，再比较邻接重叠并做随机基线校准；变化 k 可区分局部/全局一致度。GloVe analogy 与 CLIP/CIFAR-100 仅是两个共变 case，不证明相似度能预测迁移部署、任意距离或错配身份。需要先验明确配对及目标距离；报告保留度量与结果的范围。

### [TIPO: Text to Image with Text Presampling for Prompt Optimization](https://arxiv.org/html/2411.08127v1)

v1 §3–6/表 1–2：TIPO-200M 根据 tag/caption 模式扩展输入来接近 T2I 训练提示形式，比较直接输入、其他扩写及不同短/长提示情形；DINO 分布距离、审美与腐败代理评不同现象。训练 prompt 风格与底座绑定，扩写可能自行引入内容或移动分布、无法替用户确认忠实，推理期仍有额外 LM 成本，不能用代理分数宣称更少真实失误。

### [ChatGPT macOS — Work with Apps](https://help.openai.com/en/articles/9703738-chatgpt-macos-app-release-notes)

精确 11-14 发布段只承诺面向 Plus/Teams 的初期读应用内容 beta。10-22 的 Anthropic computer use 是不同产品机制，12 月语音/更多 app 及次年直接写 IDE 不能回填此事件；本日可采的事实是外部工作状态可进入 context，不因此证明写权限、所有 app、自动步进、模型训练变化或准确性。Ch75 继续拥有 context assembly 与其访问范围，Ch78/81 接动作而非从读权推写权。

### [Gemini API `gemini-exp-1114`](https://aistudio.google.com/docs/changelog#11-14-24)

精确 11-14 日志新增实验模型标识。发布源没有 11-21 的 alias/参数变更于此日发生的证据，也没有训练、解码、质量、资源或 GA/stability 披露。仅保存以具体模型 ID 区分实验事件的发布事实，不写 Books。

### [千帆模型精调 2024-11-14 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/om5aq2brc#2024%E5%B9%B411%E6%9C%88)

年段正确的 11 月 14 日三行：多图 SFT 限现列模型、RLHF 可选基础模型增量训练，另有精调 API 和模型/批量配置改动。只确认产品接口和支持表变化；无 optimizer/奖励/训练数据续接保证，不把“增量训练”误作可恢复 checkpoint 协议，不写 Books。

### [Uncertainty of Thoughts: Uncertainty-Aware Planning Enhances Information Seeking in Large Language Models](https://arxiv.org/html/2402.03271v3)

11-14 Replacement v3，相对 [v2](https://arxiv.org/html/2402.03271v2) 核 §3–5/附 H：补不同模型的闭集问题及三次重复对照和统计限制，写明应答分支可能重叠、问题未必完全排除一个假设等信息增益假设。有限树深与候选生成/排序均付费，新增对照不能替真实开放世界覆盖，也非 query 数降低就有等价质量。

### [Quantifying and Mitigating Unimodal Biases in Multimodal Large Language Models: A Causal Perspective](https://arxiv.org/html/2403.18346v4)

11-14 Replacement v4 对 [v3](https://arxiv.org/html/2403.18346v3)，集中核 §3.4/§4–5 和附录示例：仍以 MORE 的语言/视觉偏置为题，补全 CAVE 怎样按改写问题/换图验证分解子问题及后续消融，显示多步骤系统在构造的 MCQ 上可降一些模态捷径。替换的图像与语言不是实际世界随机干预，代理可能引入别的偏差；没有说明所有大模型的内部因果图，额外分解/检索有成本。

### [CoBL-Diffusion: Diffusion-Based Conditional Robot Planning in Dynamic Environments Using Control Barrier and Lyapunov Functions](https://arxiv.org/html/2406.05309v2)

11-14 Replacement v2 与 [v1](https://arxiv.org/html/2406.05309v1) 对读控制→状态的动力学一致性条件及 §V。新版强调在去噪迭代按动力学恢复状态，又报告为离散仿真更改 reward 后，安全/碰撞指标不一定改善。其合成场景和行人数据上的规划实验必须区分连续理论假设、离散滚动及真实部署，不能由低碰撞率推出始终满足安全包络。

### [A Single Transformer for Scalable Vision-Language Modeling](https://arxiv.org/html/2407.06438v2)

11-14 Replacement v2 与 [v1](https://arxiv.org/html/2407.06438v1)：新增 §6 表 3–5 比较时延、不同图像分辨率和以训练预算预测增量，§7 讨论看似相同 instruction loss 与下游表现差异。比较的是 SOLO 与异构视觉编码路径在受测规格/图像预处理中的局部表现，非单纯视觉 encoder 移除的匹配实验。Ch23 现有正文已区分裸输入/统一骨干与 encoders 的预训练数据、分辨率和消费方，不另写架构名录。

### [Data-Prep-Kit: getting your data ready for LLM application development](https://arxiv.org/pdf/2409.18164v2)

11-14 Replacement v2，对 [v1 PDF](https://arxiv.org/pdf/2409.18164v1) 的 pipeline/运行时段：将 transform 生命周期分开，Ray actor 内初始化体积较大或不可 pickle 对象，并复用到 actor 后续处理；这与在每个文件任务随调用序列化和重复加载的代价不同。新版说明的是框架支持与执行约束；没有新的匹配集群、真实对象规模及错误恢复/持久性对照，不能把复用实现等同吞吐保证。

### [LoTLIP: Improving Language-Image Pre-training for Long Text Understanding](https://arxiv.org/html/2410.05249v5)

11-14 Replacement v5 相对 [v4](https://arxiv.org/html/2410.05249v4) 的主表、token 上限讨论和 §8.4：变更长 caption 的召回对照，仍比较候选 encoder 的摘要/长文能力及适应约束；训练文本长度分布、评估切分和 encoder 预算应一起读。长文图召回增益非支持任意长的 context，也不签发更强生成或服务质量。

### [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI](https://arxiv.org/html/2411.04872v2)

11-14 Replacement v2 与 [v1](https://arxiv.org/html/2411.04872v1)：本次只采新增 §3 的第二次审核，35 题中后审发现两道初审未查出的作者答案错误，另有题面假设遗漏。样本小，估率假设第二评审能找出全部错误，不能发布全库已严格正确；可执行 verifier 仅检查指定输出，不等同证明路径，主结果也不能换成后来版本。Ch66 已要求题面/参考/评分器按来源和失效切片验收。

### [Chinese SimpleQA: A Chinese Factuality Evaluation for Large Language Models](https://arxiv.org/html/2411.07140v2)

11-14 Replacement v2 对 [v1](https://arxiv.org/html/2411.07140v1)，检查 §2.5 及 §3 表 3 的数值与解释改动。正确、错误与未答是在同一协议下计数；本次实际改了部分未答值（例如新版 o1-preview 为 12.2），不能把相对更愿作答/拒答混入 factuality。答题条件、中文题集和评分模型留在本记录，不由某个模型变化重写通用评估原则。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在相应授权、可分性或原件实际变化时定点重开。
- 用户暂停：`SRC-TENCENT-HUNYUAN` 整源及无法分开的候选（`2411.08147` 未确认笼统 Tencent affiliation 可分；`2406.19972v2` 有明示的 Tencent Robotics X 联合署名，暂不推进；两项均不用于正面证据），及独立的 Google/OpenReview family `FDruZlKWUb`。不恢复、引用为证据、评分或写 Books，也不以不存在/无遗漏关闭。仅授权恢复或确认无所属混元关系时按 ID 局部重开；不会自行索取暂停 Google family 标题/镜像正文。
- 恢复不足：固定站点的现代 Research 索引不能反证 2024 当日所有内容；现有真实日期旁证见 §2。若出现确切同期页、具名原始 release 或可验证正文，定点重开该源/家族。

窗外恢复：Qwen Turbo 1M 属北京时间 11 月 15 日；LSH-MoE、PERFT、MMJamba、Daily Oracle 有更早公开正文，R3HF 另有撤回版本；CorrSynth、DRPO、SynthesizRR 按正式 Anthology 身份去重。此处不是这些日子的审阅状态。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch11 写后复核由独立于书稿写入者的日级作者完成。

结论：通过

核查 577 条原始公告的适用切片、31 个家族的日期、证据梯度和处置。首批抽核 LSH-MoE、TREC 与语音 token，以及建筑评价和 AI for Science 排除；扩查同核早稿，剔除 LSH-MoE、MMJamba、Daily Oracle 等误计，并保留只核实质差异的修订。将初稿中以可复用局部观察作最高耐久度的项目改回标准审阅，确认 Work with Apps 的读取边界仅按当期官方变更记载。抽查 FrontierMath 人工复检与 Chinese SimpleQA 指标口径、FP8 硬件与并行度混杂、自动 qrels 只证比较粒度。确认 Ch11 实际新增及两侧衔接，写后校正非重叠位置计数，不把理论压缩保证扩张到留出语料。V3 与空白检查另行通过。
