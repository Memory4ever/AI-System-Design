# Daily Research — 2024-11-16

**规范：** V3
**窗口：** 2024-11-15 ～ 2024-11-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:10:00+08:00

## 1. 结论

- **标称窗口、实际访问和任务有效长度是三份证据。** Qwen2.5-Turbo 的 1M API、1M 单针和 100K–256K 复杂任务不是同一验收；Squeezed Attention 进一步暴露了固定前缀中索引构建、在线读取与存储容量三个独立预算。
- **稀疏模型要按真实 batch 验收。** Dense CPT 与稀疏 upcycling 在匹配追加训练 FLOP 时仍有质量差异，近似匹配单 token active compute 却不能推出服务吞吐相当；Lynx 的 batch 级复用也只有接受任务质量风险才是有效分支。Pie 和 TP 通信压缩则分别消耗计算重叠窗口和编解码时间来换容量与链路字节数。
- **先冻结测量粒度，再判断评价可以自动化到哪里。** TREC RAG 报告的系统运行排名与逐题排名给出不同的一致性；FrontierMath 的纠错和 InfiBench 新增的人工对照同样不能被旧分数替代。

完整原始公告覆盖数与实际主题筛选不同。本窗入选 36 个材料家族，26 个为新论文/发布，10 个为重要修订或既有家族的首次实质方法披露；已完成对应深度的审阅，两个 Books 增量已写入并独立核实。下表不把旧稿、交叉分类或同一家族的多个入口重复计数。外部保留项见 §5。

## 2. 来源覆盖

源入口、原始字段、筛选和停止位置见[当日来源记录](../_sources/daily-20241116/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 Research/RSS 的窄日期段；唯一落窗的 Company 项仅开设办公室 | 已检查 | 无 |
| SRC-ANTHROPIC | Research、官方日期列表与 Alignment Science 索引；11-14 前后 release 近邻，处理可见官方切片 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind 2024-11 新闻段、Google Research 官方发表入口及 arXiv 主题补检 | 受阻 | 只隔离身份尚不能证明独立的候选，见 §5；其余可分范围按目录检查 |
| SRC-META-AI | Meta publication 第 12 页、FAIR 新闻日期近邻 11-14～20 | 已检查 | 只覆盖可见相关切片，目录日期不当首公开 |
| SRC-QWEN | 官方 RSS/同文中英公告；另核 P-MMEval 版本化作者卡及原稿 | 已检查 | Turbo 具体 sparse 执行条件不完整，见 §4 |
| SRC-DEEPSEEK | 官方 API changelog/2024-11 新闻近邻，11-20 R1-Lite-Preview 窗外 | 已检查 | 只覆盖相关官方切片 |
| SRC-MOONSHOT | Kimi changelog 11-04 / 12-02 包夹，平台 Blog 和作者组织窄补检 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户授权整个来源不扫描，独立其他机构不受此限制 | 受阻 | 用户暂停；不作覆盖声明 |
| SRC-ZAI | 官方 Research、2024 官方历程、2024-11 限定发布入口与组织仓近邻，处理可见官方切片 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | 官方 2024 英文论文列表 p0，11-13/11-20 包夹；2024 Blog p0 及末页核查 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 文心技术博客、千帆 2024-11 日期窗、PaddlePaddle/ERNIE 近邻 | 已检查 | 仅官方可见档案，11-14/11-20 非本日 |
| SRC-XIAOMI-MIMO | MiMo 官方首轮技术发布为 2025 年 | 不适用 | 该指定研究源在本窗尚无 MiMo 发布档案 |
| SRC-MINIMAX | 官网中英技术 Blog/News，历史模型公告、条款变动及后续 MiniMax-01 分开；11-14 条款更新非模型发布 | 已检查 | 无 |
| SRC-ARXIV | 官方全 CS 单日快照，新稿/交叉/替换分区，以十二分类主题切片及补检为界 | 受阻 | 已完成当窗主题筛选；部分具名家族的最早公开日或独立身份不能定界，在 §5 隔离 |
| SRC-OPENREVIEW | 具名早稿信号定点回查 exact note 的公开时间与正文身份 | 已检查 | 用户指定暂停项不查；不是全站覆盖 |
| 表外：[TREC 2024 RAG](https://pages.nist.gov/trec-browser/trec33/proceedings/) | 由已命中初步报告定点核官方 track 与正式材料身份 | 已检查 | 当窗结论使用 arXiv v1，不拼接赛后评估 |
| 表外：[Apple ML Research 代码](https://github.com/apple/ml-cross-entropy) | 由 CCE 早稿触发，结合 GitHub 精确提交和 GH Archive 公共事件日志 | 已检查 | 代码仓的公开事件早于本窗；本窗公开 push 仅更新论文链接。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen2.5-Turbo：Extending the Context Length to 1M Tokens!](https://qwenlm.github.io/blog/qwen2.5-turbo/) | 2024-11-15 | 1M API/单针、较短复杂任务与 sparse TTFT 分拆为三个边界；2+2+2=6 | 标准完成 | 仅报告 |
| [Calibrated Decision-Making through LLM-Assisted Retrieval](https://arxiv.org/html/2411.08891v1) | 2024-11-15 | 把相似度排序改为下游决策校准与拒答接口；2+2+2=6 | 标准完成 | 仅报告 |
| [Aligning Visual Contrastive learning models via Preference Optimization](https://arxiv.org/html/2411.08923v1) | 2024-11-15 | 给冻结参照下的视觉对比匹配定义成对偏好更新，不只重采样；2+1+2=5 | 标准完成 | 仅报告 |
| [Dual-Head Knowledge Distillation](https://arxiv.org/html/2411.08937v1) | 2024-11-15 | CE 与 BinaryKL 的张力定位到线性头，训练信号分头、骨干共享；2+2+2=6 | 标准完成 | 仅报告 |
| [Sparse Upcycling: Inference Inefficient Finetuning](https://arxiv.org/html/2411.08968v1) | 2024-11-15 | 匹配追加 FLOP 的续训练质量不能替代匹配实际负载的 serving 验收；2+3+2=7 | 深入完成 | 仅报告 |
| [Robustness and Confounders in the Demographic Alignment of LLMs with Human Perceptions of Offensiveness](https://arxiv.org/html/2411.08977v1) | 2024-11-15 | 对照标注者敏感度、文档难度和组内一致度后再评人口差异；2+2+2=6 | 标准完成 | 仅报告 |
| [Lynx: Enabling Efficient MoE Inference through Dynamic Batch-Aware Expert Selection](https://arxiv.org/html/2411.08982v1) | 2024-11-15 | 真实批次激活并集可压缩但前向变成有损且对阶段敏感；3+2+2=7 | 深入完成 | 已有覆盖：MODEL-MOE [Ch21](../../../../books/part-02-model/21-moe.md#batch-aware-expert-sharing-只能改执行集合不能改-router-语义) |
| [DART-LLM: Dependency-Aware Multi-Robot Task Decomposition and Execution using Large Language Models](https://arxiv.org/html/2411.09022v1) | 2024-11-15 | 同一小模型有无显式依赖的对照分开测顺序满足和耗时；2+1+2=5 | 标准完成 | 仅报告 |
| [VCBench: A Controllable Benchmark for Symbolic and Abstract Challenges in Video Cognition](https://arxiv.org/html/2411.09105v1) | 2024-11-15 | 合成场景控制对象数、动作多样性或空间复杂度，不以随机视频平均代难度；2+1+2=5 | 标准完成 | 仅报告 |
| [P-MMEval: A Parallel Multilingual Multitask Benchmark for Consistent Evaluation of LLMs](https://arxiv.org/html/2411.09116v1) | 2024-11-15 | 既有数据 release 后首披露按模型系列/规模分组和同题配对检验的可审计区分度合同；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SCAN: Bootstrapping Contrastive Pre-training for Data Efficiency](https://arxiv.org/html/2411.09126v1) | 2024-11-15 | 使用模型自己的训练时评估更新 coreset，而非预先静态剔除；2+2+2=6 | 标准完成 | 仅报告 |
| [Advancing Diffusion Models: Alias-Free Resampling and Enhanced Rotational Equivariance](https://arxiv.org/html/2411.09174v1) | 2024-11-15 | 拆开采样混叠与非线性引入的新频率，再测旋转一致性；2+1+2=5 | 标准完成 | 仅报告 |
| [FluidML: Fast and Memory Efficient Inference Optimization](https://arxiv.org/html/2411.09242v1) | 2024-11-15 | 比较局部布局、冲突重排与全图峰值，给出图优化仍落后条件；2+2+2=6 | 标准完成 | 仅报告 |
| [Rethinking Weight-Averaged Model-merging](https://arxiv.org/html/2411.09263v1) | 2024-11-15 | 权重平均与功能 ensemble 随非线性深度分离；2+1+2=5 | 标准完成 | 仅报告 |
| [Cross-Modal Consistency in Multimodal Large Language Models](https://arxiv.org/html/2411.09273v1) | 2024-11-15 | 以同题跨模态和条件 OCR 一致性，拆输入提取与后续解题问题；2+2+2=6 | 标准完成 | 仅报告 |
| [StreamAdapter: Efficient Test Time Adaptation from Contextual Streams](https://arxiv.org/html/2411.09289v1) | 2024-11-15 | 把流式示例吸收到低秩权重变化，换固定生成侧状态与预处理成本；2+2+3=7 | 深入完成 | 已有覆盖：TRAIN-LORA [Ch30](../../../../books/part-04-training-system/30-lora.md#从持续改写共享权重到可检索的临时参数更新) |
| [Pie: Pooling CPU Memory for LLM Inference](https://arxiv.org/html/2411.09317v1) | 2024-11-15 | 逐层 FIFO 与在线扩张把可用 host KV 限在实际可隐藏、可利于吞吐的范围；3+2+3=8 | 深入完成 | 整合：INFER-GPU-MEMORY [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) |
| [Approximated Variational Bayesian Inverse Reinforcement Learning for Large Language Model Alignment](https://arxiv.org/html/2411.09341v1) | 2024-11-15 | 用 token 中间奖励和单条演示约束补充单一末端排序信号；2+2+2=6 | 标准完成 | 仅报告 |
| [Multi-scale Generative Modeling for Fast Sampling](https://arxiv.org/html/2411.09356v1) | 2024-11-15 | 按小波域频带分别选择 score 与 adversarial 采样机制；2+1+2=5 | 标准完成 | 仅报告 |
| [Golden Noise for Diffusion Models: A Learning Framework](https://arxiv.org/html/2411.09502v1) | 2024-11-15 | 把逐输入初噪搜索摊成离线学出的文本条件扰动，不持改原 denoiser；2+2+2=6 | 标准完成 | 仅报告 |
| [Communication Compression for Tensor Parallel LLM Inference](https://arxiv.org/html/2411.09510v1) | 2024-11-15 | TP 通信激活的表示可独立校准，互联速率决定性能回本点；3+2+2=7 | 深入完成 | 已有覆盖：TRAIN-TENSOR-PARALLEL [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#为什么-tp-偏好高速互联) |
| [Piecing It All Together: Verifying Multi-Hop Multimodal Claims](https://arxiv.org/html/2411.09547v1) | 2024-11-15 | 用跨图文表支持及多 hop 切片发现单证据评价看不到的错误；2+1+2=5 | 标准完成 | 仅报告 |
| [BabyLM Challenge: Exploring the Effect of Variation Sets on Language Model Training Efficiency](https://arxiv.org/html/2411.09587v1) | 2024-11-15 | 内容相近变体的比例、相邻性和训练轮数不是同一个数据变量；2+1+2=5 | 标准完成 | 仅报告 |
| [Initial Nugget Evaluation Results for the TREC 2024 RAG Track with the AutoNuggetizer Framework](https://arxiv.org/html/2411.09607v1) | 2024-11-15 | 在同一组回答上量化 run 排序与逐题替代资格分离；3+2+2=7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory) |
| [PTR: Precision-Driven Tool Recommendation for Large Language Models](https://arxiv.org/html/2411.09613v1) | 2024-11-15 | 从固定 top-k 转为随任务覆盖增减工具，并罚冗余；2+2+2=6 | 标准完成 | 仅报告 |
| [On the Limits of Language Generation: Trade-Offs Between Hallucination and Mode Collapse](https://arxiv.org/html/2411.09642v1) | 2024-11-15 | 正例使合法性和完整 coverage 分离，决定点是候选族可识别性与生成支持可判定性；3+1+3=7 | 深入完成 | 已有覆盖：WORLDVIEW-WHY-MODELS-LEARN [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md#观察信息与可识别性) |
| [Squeezed Attention: Accelerating Long Context Length LLM Inference](https://arxiv.org/html/2411.09688v1) | 2024-11-15 | 固定上下文用离线 key 聚类后在线查询并只精算所选原 K/V；3+2+2=7 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill) |
| [I&S-ViT: An Inclusive & Stable Method for Pushing the Limit of Post-Training ViTs Quantization（v2）](https://arxiv.org/html/2311.10126v2) | 2024-11-15 | 订正引为低精度失稳的基线与切片；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Vision Mamba: Efficient Visual Representation Learning with Bidirectional State Space Model（v3）](https://arxiv.org/html/2401.09417v3) | 2024-11-15 | 用层级架构的受限 matched-preset 对照补齐旧平坦骨干；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Verifiable by Design: Aligning Language Models to Quote from Pre-Training Data（v3）](https://arxiv.org/html/2404.03862v3) | 2024-11-15 | 加入新模型族与常规能力回归，限定逐字引用的可迁移性；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InfiBench: Evaluating the Question-Answering Capabilities of Code Large Language Models（v3）](https://arxiv.org/html/2404.07940v3) | 2024-11-15 | 人工新增配对偏好对照，为 rubric 评分校准并暴露 ties 人口问题；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Defending Large Language Models Against Attacks With Residual Stream Activation Analysis（v4）](https://arxiv.org/html/2406.03230v4) | 2024-11-15 | 受控 holdout 显示高同分布准确不等能发现未知输入族；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [IRCAN: Mitigating Knowledge Conflicts in LLM Generation via Identifying and Reweighting Context-Aware Neurons（v2）](https://arxiv.org/html/2406.18406v2) | 2024-11-15 | 新披露改参导出的离线归因支出与运行时成本分账；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VRSD: Rethinking Similarity and Diversity for Retrieval in Large Language Models（v2）](https://arxiv.org/html/2407.04573v2) | 2024-11-15 | 以新增问答结果独立检查优于目标代理的检索能否提升 consumer；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Value Residual Learning For Alleviating Attention Concentration In Transformers（v2）](https://arxiv.org/html/2410.17897v2) | 2024-11-15 | 新热区图与 baseline 参数扫描支持把注意力集中度和可比超参各验；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI（v3）](https://arxiv.org/html/2411.04872v3) | 2024-11-15 | 更正题面错误和增加主动审题义务，限定自动验答案的权力；重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Qwen2.5-Turbo：Extending the Context Length to 1M Tokens!](https://qwenlm.github.io/blog/qwen2.5-turbo/)

官方发布的 **Passkey Retrieval** 在 1M token 的干扰序列中找隐藏数字，不能表示多证据推理；**More Complex Long Text Tasks** 中 RULER 的评估上限 128K、LV-Eval 256K（匹配规则改版）、LongBench-Chat 100K，不能把这些成绩标成 1M。**Inference Speed** 的[原图](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-Turbo/inference_speed.png)标示 Qwen2.5-Turbo-1M 对 Full Attention 的 200K/600K/1M TTFT，H20 和 A100 是不同曲线，1M 处方向均向好；下面两图为另一个 Qwen2.5-7B。设备数、请求人口、batch、并发、精度和 SLO 为 Not Disclosed；TTFT 不是 TPOT，也不能独立分解 TTFT 改善归因。Ch22 已分接口容量、可访问与有效利用，Ch43 已区分 TTFT 和 kernel；只报告发布配置及披露证据，不倒灌后续开放权重或实现。

### [Calibrated Decision-Making through LLM-Assisted Retrieval](https://arxiv.org/html/2411.08891v1)

§2–4 把排序目标从 query-document 相似度改成文件能否帮助模拟决策者正确回答，合成监督学习候选的效用/置信，置信不足允许拒答；§4/Table 1–2 比较四类 QA 的正确率、拒答与不同重排，§4.3 直接给证据与先生成 guidance 的消融区分了输入接口。证据是 surrogate user，拒答不是人类知情选择，特定阈值/模型也不能变成校准保证；仅记同一 context 的可分目标，不作为真实用户行为研究。

### [Aligning Visual Contrastive learning models via Preference Optimization](https://arxiv.org/html/2411.08923v1)

方法以同一视觉条件的偏好与非偏好匹配分数为成对目标，以参考模型限制漂移。主实验同 CLIP 基线及下游任务检查目标能力增益是否挤掉常规分类；它支持把偏好监督施于对比表征而不限自回归 token likelihood。证据仅为有限的 typographic-robustness 和群体偏差设置，不采用操作性对抗样本、任何通用公平或跨域鲁棒结论，也不推出训练方法可等价替换生成模型 DPO。

### [Dual-Head Knowledge Distillation](https://arxiv.org/html/2411.08937v1)

§3.1–3.3/Fig. 3 与 Appendix B 在神经坍缩几何假设下区分线性头和 backbone 的梯度方向：二元 logit KL 可能减弱甚至逆转 classifier 的 CE 拉推，但同一分析并不要求 backbone 的类内信息坍缩，故保 CE 部署头与额外 BinaryKL-Norm 蒸馏头。§4 比较同一分类任务的单/双头及损失权重，CIFAR-100 路径还用梯度对齐，不能把全增益独归双头；不迁为通用 LLM KD，不写入其训练章。

### [Sparse Upcycling: Inference Inefficient Finetuning](https://arxiv.org/html/2411.08968v1)

§3.1–3.2/Fig. 1：在同一过预训练起点追加匹配 FLOP，用 dense CPT 对照复制 FFN 得到的固定 8 experts；收益随追加训练量与模型规模变化，不将作者的训练比例当通用阈值。§4–6/Fig. 2、Appendix B：436M/1.4B 分支用单 H100，8B dense/47B upcycle 用 4×H100 TP，vLLM v0.6.2，比较请求到达率对应的吞吐和延时；测试改用 top-1 只近似匹配 active FLOPs，不能抹掉专家权重容量、路由、执行实现。高请求率较大配置的吞吐下降与更低训练 loss 可以并存，但不是同等质量的全周期最优点。现有 Ch21 [Total / Active Parameters](../../../../books/part-02-model/21-moe.md#total--active-parameters-只是约束坐标不是架构答案)已说明参数、驻留与执行能力的分离；本例只补有限横跨训练—部署对照，不另写一个 upcycling 机制。

### [Robustness and Confounders in the Demographic Alignment of LLMs with Human Perceptions of Offensiveness](https://arxiv.org/html/2411.08977v1)

§2–4/RQ0–2 使用五个英语 offensive-language 数据源，先测试模型能否近似标注，分别以逐标签一致性和回归加入标注者敏感度、情境难度、组内一致性等变量，再与只用 demographic 的模型比较。跨库效果不一致说明单一语料或总体相关很容易混淆人群变量，回归未给变化的因果识别；任务、提示、语言与敏感定义均限制迁移，故只报告该评价诊断。

### [Lynx: Enabling Efficient MoE Inference through Dynamic Batch-Aware Expert Selection](https://arxiv.org/html/2411.08982v1)

§2/Fig. 3 的受测 MoE 到 batch 16 时已经激活全部专家，逐 token top-k 不等于整批稀疏。§3–4/Fig. 8–9：Lynx-Lat 在 decode 按 batch 投票裁剪、prefill 保全；Lynx-Acc 依据 router confidence 保留关键 token–expert 映射，重映射被裁专家。执行集合变化使前向有损；§5 用四张 A100 80GB NVLink 节点，Mixtral 8×7B TP2/DBRX TP4，比较 decode batch latency 及 GSM8K、HumanEval 等任务；Mixtral 的 8→4 Lynx-Acc 在 GSM8K 仍有报告的准确率损失，且预填充干预更敏感。不是专家普遍全开、模型等价或线上 TTFT/TPOT 尾部保证。Ch21 已把 router 打分、批次 union、phase retention 和对应质量回退分开，现有论证不重写。

### [DART-LLM: Dependency-Aware Multi-Robot Task Decomposition and Execution using Large Language Models](https://arxiv.org/html/2411.09022v1)

DAG parse 与实际 handler 分开，依赖边交给已知动作函数与视觉模块来执行；same-model 有无依赖的六个 task sets 将 DSR 与耗时分开。受测任务和技能库受限，DAG 是预计顺序而非物理 postcondition，比较也不能证明开放场景下的可靠并行调度，故只记局部对照。

### [VCBench: A Controllable Benchmark for Symbolic and Abstract Challenges in Video Cognition](https://arxiv.org/html/2411.09105v1)

§3–4 用程序产生的符号视频及配对 QA，改变 Action Arena 物体与动作、Flash Grid 网格复杂度、Maze Runner 迷宫，而不是换任意网络视频；§4.3 各难度成绩表明强模型也会随受控难度失分。画面生成与采样同时影响感知，不能独归抽象规划，主线价值限于该测试构造。

### [P-MMEval: A Parallel Multilingual Multitask Benchmark for Consistent Evaluation of LLMs](https://arxiv.org/html/2411.09116v1)

作者数据显示核心数据包与主要定性结论 11-13 已公开，本文只留当窗完整稿 §§3–6/Table 4/App. D 的不同增量：在同一任务和模型类别里做 paired-significance 分组，实际检查数据能否区分近邻模型；区分度随语言、规模和 prompt 变化，样本方向、翻译与提取失败不可合并为纯语言能力。指标阈值与模型池耦合，未知模型族不能复用同一筛选结论。11-15 数据卡的 README/展示修补不再另计家族。

### [SCAN: Bootstrapping Contrastive Pre-training for Data Efficiency](https://arxiv.org/html/2411.09126v1)

§3.2–3.4 做训练中 pruning preparation 与 dataset mutation，让样本价值随当前学习状态更新；§4 的 CLIP（CC3M+/CC12M+）和 MoCo（ImageNet）对照静态 coresets、完整训练和突变消融。论文的平均删样率和下游质量不是净墙钟同比：更新时计算样本难度和重选要支付预算，不能外推大规模通用语料；这里只采用有限对比预训练设定。

### [Advancing Diffusion Models: Alias-Free Resampling and Enhanced Rotational Equivariance](https://arxiv.org/html/2411.09174v1)

§2–3/Config A–D 把 downsampling 的抗混叠、非线性的高频分量处理和两者组合开关；§4–5 的 CIFAR-10、MNIST、MNIST-M 用 FID/KID 和旋转设置对照。新增零训练参数仍有滤波运算，旋转一致性不等真实拍摄任意几何等变，更不直接迁移较大生成架构。

### [FluidML: Fast and Memory Efficient Inference Optimization](https://arxiv.org/html/2411.09242v1)

§3–4 把 ONNX 图拆成序列，在 MLIR 编译路径优化局部 tensor layout/循环，再对依赖图的冲突 layout 做插入转换或重排，最终全图规划复用内存。§5/Table 1–3 绑定 i7-13700、5955WX、M1 Pro 和公开 CPU 模型组合；ONNX-MLIR 比较仅在 x86-64，BERT 系列更快，GPT-NeoX/VGG 仍可稍慢。峰值内存和 op 局部速度不能代替生成服务批量、混合序列或 GPU latency，故不另建执行章节。

### [Rethinking Weight-Averaged Model-merging](https://arxiv.org/html/2411.09263v1)

§4–6 先区分线性模型平均参数与平均响应，再在各层非线性下检查方差/幅值变化和 ensemble 差距（Table 1、Fig. 8）。视觉实验里 ensemble 往往更好，weight averaging 换的是单 checkpoint 执行成本，不是多分支逐步计算等价；不外推 LLM 异构 checkpoint 或对齐任意任务。

### [Cross-Modal Consistency in Multimodal Large Language Models](https://arxiv.org/html/2411.09273v1)

§4–6 在文本/图像形式共享同一题目，并在 OCR 正确子集上复算一致性，另用提示要求先抽取来探查内容访问故障；§5 基于每任务 50 条和可访问 GPT-4V，既有抄取错误也有抽取后仍不一致。预测相同不代表两者均对，selection on OCR 不识别抽取与推理的完整因果图，一款 API 不宜形成主线普遍结论。

### [StreamAdapter: Efficient Test Time Adaptation from Contextual Streams](https://arxiv.org/html/2411.09289v1)

§3.1–3.5/Fig. 2 以 chunk 内 cross-attention 与 chunk 间 gated recurrence 压状态并吸收到低秩权重修正。须区分已有 backbone、训练出的 mapper、请求内从示例写出的状态，以及生成固定权重视图；长流的读入/更新并非零成本。§4/Fig. 5 的 generation latency 在 variation prefill 长度近恒定，不能算 intake 同样恒定；PG19/synthetic ICL 与未见任务压力下仍有准确度变化，Table 1–3 也不保证原示例可回读。Ch30 已在临时参数更新小节区分请求内由输入派生的低秩状态、冻结基座与产生/恢复费用；本报告只记录采用前向而非请求中回传的实验分支，不认为 Ch30 已逐字描述此 adapter。

### [Pie: Pooling CPU Memory for LLM Inference](https://arxiv.org/html/2411.09317v1)

§3.1–3.4/Fig. 2：使用已经算完、离下一次消费较远的 layer KV 作为可换出对象；消费顺序确定时，预取和 evict 可成跨 token FIFO，最前面的需求必须有就绪状态。真实可扩容量受有效链路带宽、计算窗口、实际有用字节、两向搬运与竞争共同约束。在线控制在链路不饱和、交换耗时可遮盖且吞吐确有收益时才加扩张，未识别全局最优；低到达率未占满 KV 时的收益小（§5.4/Fig. 8）。§5 的 GH200、OPT/Llama、Alpaca/ShareGPT 和 vLLM/FlexGen 对照不可合并为跨互联倍率，FlexGen 还用其长度整形。没有从原件得到生产 SLO、异构层都等时或绝不阻塞的保证；[Ch54「扩展层级」](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) 已把消费顺序跨 token 与扩张收益不足作为分支接入既有容量/预取边界，并经独立写后核对。

### [Approximated Variational Bayesian Inverse Reinforcement Learning for Large Language Model Alignment](https://arxiv.org/html/2411.09341v1)

v1 的 Bayesian IRL/AVRIL 把 token 前缀/动作建为过程，并用变分目标和 TD 约束导入中间奖励；不是从仅一个胜负比率推出真实人类奖励。主实验与去 IRL、去偏好等消融分别比较 reward accuracy、PPO、直接优化与评判胜率，包含 T5/Flan 模型；仍是离线偏好和设定的下游 evaluator，不能断言 reward hacking 已消除。仅报告替代建模，不抢 TRAIN-RLHF 主线。

### [Multi-scale Generative Modeling for Fast Sampling](https://arxiv.org/html/2411.09356v1)

§3.2–3.3 将小波低频近良条件部分交给 score diffusion，稀疏高频使用条件 adversarial 生成；§4 的小图像集比较采样步数、FID 和高频多尺度消融。假设对频带表示/条件分布有效，生成跑得快不代表任意频率细节稳定，也不能把工作量迁成所有 latent diffusion 的端到端提速。

### [Golden Noise for Diffusion Models: A Learning Framework](https://arxiv.org/html/2411.09502v1)

§3 离线以重去噪与偏好筛选构造约 100k prompt-noise 对，再让 NPNet 在在线阶段产生小幅文本条件初始扰动；denoiser 不变但样本分布已变。§4.1–4.3/Table 2 等仅采用可分的 SDXL/DreamShaper 对照，迁移与随机种子并不消除偏好模型选择/评价耦合和训练预算；未采用暂停来源的实验或实现，不认定原采样等价。

### [Communication Compression for Tensor Parallel LLM Inference](https://arxiv.org/html/2411.09510v1)

§4–5.1 只对 TP device 间通信的激活块搜索精度/块大小，WikiText 选定/验证的困惑度与 FP16 通信对照不是权重量化或整条端上速度。§5.2/Fig. 1 的 IBM FMS Llama-2 用另一 FP4 方案分别在 L4（PCIe 4）、A100 运行，§6 明确高带宽或编解码太慢可能令收益消失；同一篇导言有将约 3.5–4.5× 的压缩率混写成 TTFT 的表述，采用 §§5.1–5.2 的分账，不拼为同一“无损 2×”点。Ch37 已说明激活组、scale、打包/解码、实际链路、训练和计算格式应独立验收。

### [Piecing It All Together: Verifying Multi-Hop Multimodal Claims](https://arxiv.org/html/2411.09547v1)

§3/5 用多跳图文表证据、支持/反驳标签和人工检查子集对照基线；模型随 hop 增加性能退化，不排除更难媒体/更长文本并发变化。LLM 辅助生成再人工校验的 16K 组样本仍非自然证据采样，不用作模型在真实开放世界的校验保证。

### [BabyLM Challenge: Exploring the Effect of Variation Sets on Language Model Training Efficiency](https://arxiv.org/html/2411.09587v1)

§4.2–4.4 与 §5.1–5.3 同时比较人工 variation set 比率、同一表达变体是否连续、3 epoch 与 1 epoch；BLiMP/GLUE 某些切片改善，EWOK 不存在一致获益。结果只覆盖小 GPT-2 与特定 child-directed 数据，不把排序干预当因果语言习得解释。正式 [ACL Anthology](https://aclanthology.org/2024.conll-babylm.23/)是会议身份；其 11-15～16 会议时段不代替已知 arXiv 公告。

### [Initial Nugget Evaluation Results for the TREC 2024 RAG Track with the AutoNuggetizer Framework](https://arxiv.org/html/2411.09607v1)

§3–5/Table 6–7/Fig. 6 同一 21 个 judged topics ×（31 个 RAG runs + 14 个 AG runs）：全自动以 UMBRELA qrels、自动生成 nuggets 和自动分派；对照用 NIST qrels、自动 nuggets 后人工编辑、人工分派。聚合后 run 排序 Kendall τ=0.783，先逐 topic 再平均为 0.518；是使用粒度反例，不知道每个部件各贡献多少，也没有验证逐回答可替代人工。301 topics 的扩展仅全自动，在那些未全量人工审议的题目不重复授同一数值。现有 Ch66 已有分母和独立权威 inventory；[Ch66「验证没有遗漏必须先建立应出现事实的 Inventory」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory) 已补相同输出在拟消费粒度上进行人审校准，明确不将差额归因于一环，独立写后核对已通过。

### [PTR: Precision-Driven Tool Recommendation for Large Language Models](https://arxiv.org/html/2411.09613v1)

§3–5 以历史使用 bundle 为起点，通过功能覆盖补全再重排，TRACC 同时看必要工具和无关工具，和只看 Recall/NDCG 的固定长度池比较。RecTools 与两公开 benchmark 的工具集合标签不等线上调用成功、授权或同义功能齐全；近期行为、工具改名、权限与端到端完成仍没有验证。仅报告有限选择器与评价，不给自动行动权限。

### [On the Limits of Language Generation: Trade-Offs Between Hallucination and Mode Collapse](https://arxiv.org/html/2411.09642v1)

§1.1、Definitions 1–6、Theorem 3.3–3.5 和 §6 对固定可数语言族、目标语言全 support 的 IID 正例、输出支持可判定这组假设成立。可生成未见且合法的串不等完整支持；若候选族在极限不可识别，不能同时达到 breadth，技术上从精确支持的 membership 能力反推可识别。逐 token 的模型是作者给出的一大类，不等任意或全部神经模型。§3.4.4/Theorem 3.11 允许完整标识域的正负抽样时消除识别障碍；少量偏好拒绝并不等能采到所有反例。Ch4 已有观察支持、可识别性和合法生成/完整覆盖分离，不把本限定反例当自然事实错误、采样多样率或任何线上保证。

### [Squeezed Attention: Accelerating Long Context Length LLM Inference](https://arxiv.org/html/2411.09688v1)

§3–4 离线按每层 key 特征做 k-means（非连续 token 可能同簇），查询与 centroid 比较支持一/两级 shortlist，保留所选原 K/V 精算；未选影响丢失，不是 dense 精确。§5–6 LongBench/RULER/PreFixQA 与 H100 NVL 的系统测试：只降低在线 reader 的 KV budget，不等把原 KV 永久删到该大小；512K 用离线 offload/逐层装载测路径，不能倒推完整模型在同显存/服务条件下稳定吞吐。批量、精度、测量边界与未披露项必须为可核配置，不用作者速度最大值表示 SLO；索引构建、KV、重复读取和分布/预算都须入账。Ch45 已有固定 key 聚类而非 query 聚类的机制，Ch43 已有层级 index 误差和重用边界。

### [I&S-ViT: An Inclusive & Stable Method for Pushing the Limit of Post-Training ViTs Quantization（v2）](https://arxiv.org/html/2311.10126v2)

只核 [v1](https://arxiv.org/html/2311.10126v1)→v2 的 §5.2/Table 1 相关解释：旧文举 QDrop/PD-Quant 在若干模型的下降，v2 的失稳示例改为 BRECQ 在 ViT-S/Swin-B 的指定低比特点，不能从“都属于 optimization-based”倒推出各基线在同模型/位宽都崩溃。新稿保留长尾 attention 表示和分期开关的旧设计，本日不重复采用指标、不把有限 PTQ 失稳升成一般 LLM 规则。

### [Vision Mamba: Efficient Visual Representation Learning with Bidirectional State Space Model（v3）](https://arxiv.org/html/2401.09417v3)

[v2](https://arxiv.org/html/2401.09417v2) 的平坦 Vim 与视觉注意力骨干实验不能说明层级 stage 本身无关；v3 Appendix C/Table 6–7 增添 Hier-Vim，在 Swin 式层级中替换 shifted-window attention 为双向 SSM 并比较 tiny/small/base 的 ImageNet-1K。收益依训练/模型配置，不能推双向流式执行、跨模态通用或吞吐可比；已有层级/序列选择论证无需因这份图像对照改写。

### [Verifiable by Design: Aligning Language Models to Quote from Pre-Training Data（v3）](https://arxiv.org/html/2404.03862v3)

[v2](https://arxiv.org/html/2404.03862v2)→v3，§4/Table 3 增 Llama3.1、Gemma2、Starling，§5/Table 6 加一般能力回归，支持“逐字匹配提升不只旧 Llama2 特例”且有限回归存在。BloomFilter 近似 membership、语料可信、对当前问题的蕴含和回答充分性是不同条件，TruthfulQA 收益也伴 informativity 反侧；不能把短片段匹配替代事实核验，更不推训练集成员身份。只更新材料的出样边界。

### [InfiBench: Evaluating the Question-Answering Capabilities of Code Large Language Models（v3）](https://arxiv.org/html/2404.07940v3)

[v2](https://arxiv.org/html/2404.07940v2)→v3 的 §2.4/App. C 才有 100 对代码问答的人工偏好校准；只有两种判分均给明确偏好的人口，InfiBench 85.1%、GPT‑4o 判分 77.8%，双方各自可比较样本和 ties 不同，评审者熟悉其定义的 criteria。该结果支持 rubric 在该使用面比较，不授总体单回答正确率或未知任务评分权限。测试也要求固定 best@10 与解码条件，和负面结果不能互换；本日只保新增校准版本。

### [Defending Large Language Models Against Attacks With Residual Stream Activation Analysis（v4）](https://arxiv.org/html/2406.03230v4)

相对于 [v3](https://arxiv.org/html/2406.03230v3)，v4 Table 9 的独立 holdout 新增直接反证：同分布检查可以很高，但完全未见家族的低召回不因换受测基模而消失。配对长度控制与随机标签诊断不能证明未知分布稳健。只采用这个非操作性的评估反证，不保留样例、操作路径或绕过内容；安全验收仍需独立切片并维持其他防护，故仅报告修订的范围。

### [IRCAN: Mitigating Knowledge Conflicts in LLM Generation via Identifying and Reweighting Context-Aware Neurons（v2）](https://arxiv.org/html/2406.18406v2)

[v1](https://arxiv.org/html/2406.18406v1)→v2 的 Appendix G 给单 A100 80GB 在给定数据集的离线识别费用；改动在推理前合入参数，意味着不新增在线算法路径，不能据此说当前引擎端到端测得同速。新版 Limitations 的跨模型识别、任务 prompt/数据与修改后的常规能力仍要核；训练/部署职责与质量回归不由“无额外推理开销”免单。

### [VRSD: Rethinking Similarity and Diversity for Retrieval in Large Language Models（v2）](https://arxiv.org/html/2407.04573v2)

[v1](https://arxiv.org/html/2407.04573v1) 的主要对照以 sum-vector 目标评价选择，天然偏向优化该目标的检索。v2 §4.2.2/Table 2 把取回样例实际给 GPT-3.5-turbo / Open-Mistral-7B 并测答案，补了检索代理与下游的连接；固定任务、示例数和评价仍不能把目标转成真实多文档 coverage 或证明其他 MMR 调参下必败。新增证据用于此受限版本，不重复讲算法。

### [Value Residual Learning For Alleviating Attention Concentration In Transformers（v2）](https://arxiv.org/html/2410.17897v2)

[v1](https://arxiv.org/html/2410.17897v1)→v2 的 Appendix A.2–A.3 增 start-token 吸引与 Value/hidden norm 跨层可视化以及 NeuTRENO 超参消融。它明确旧基线对指定文本数据的超参敏感，并能检查观测到的 concentration 是否只由某层主导；不是正文 Value residual 的全新算法，也不给出由热图到质量提升的唯一成因。

### [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI（v3）](https://arxiv.org/html/2411.04872v3)

[v2](https://arxiv.org/html/2411.04872v2)→v3 复核段把 35 题里缺题面假设的数量从 4 更正为 5，另补被动批准改用具体确认 soundness 的拟议做法；两题可能存在更便宜地猜中答案的路径也是独立限制。不能把被抽检比例泛化到全库，自动验短答案不验证证明过程；本项只作为基准构建/纠错证据，不开展数学科研与数据灰度推断。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在下列授权、可分性或原始材料条件变化时定点重开。
- 已隔离的外部限制：Google 相关候选 arXiv 2411.09018 没有足够的自有官方身份依据能证明与用户所暂停家族可分，无正面结论、Books 或覆盖担保；只允许用户解开范围或给不涉及暂停材料的独立身份依据后在本窗重开。用户暂停的整个 SRC-TENCENT-HUNYUAN 与指定 OpenReview 家族不采集、不采用，也不作覆盖保证；须用户恢复授权后才可定点开放，不能用新入口旁路。

窗外：ClevrSkills、VidMan、Direct CM 及 CCE 论文的原始归属见[首公开记录](../_sources/daily-20241116/DISCOVERY.md#非当窗首次公开的同核线索)。LLaMA-Mesh 的公开项目正文与 CCE 仓开源亦已由[作者原件和公开事件联合核查](../_sources/daily-20241116/DISCOVERY.md#特殊家族的实质证据与公开事件)约束在北京时间 11-14 或更早。本窗只是 arXiv 分发/链接更新，不重算；11-17 的权重更新也不搬入本日。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch54、Ch66 写后由独立于书稿写入者的日级作者核验。

结论：通过

核对公告边界、36 个材料家族的准入、审阅深度和处置，抽查一般 accelerator、分类与分割材料被排除的理由，并核更早 OpenReview 正文。追加只针对两个日期缺口的公开事件核验，闭合 LLaMA-Mesh 早于本窗公开正文、CCE 仓早于本窗公开及当日仅改链接，不变更其它候选日期。回读长上下文的容量与效果边界、TP 精度与延迟实测不可混账、P-MMEval 数据卡和论文实际方法差异、重要纠错样本。Ch54 跨 token KV 预取与 Ch66 排名/逐题一致性两项实际写入均由非写入者回读原文和邻段；V3 与空白检查另过。
