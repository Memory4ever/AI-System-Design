# Daily Research — 2024-02-14

**规范：** V3
**窗口：** 2024-02-13 ～ 2024-02-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:13:26+08:00

## 1. 结论

02-13 arXiv 官方同期公告含 1,010 条宽表记录。按项目主题保留 **58 个候选家族**：51 个首报（New/Cross）与 7 个重要 Replace。57 项有可用的限定证据；Mercury 的 v1 计分公式有争议，隔离后不用于排名或 Books；R892 的离线结果在 v1 已有，不作本窗重要修订。

关键差额是 exact Attention 的 I/O 最优性随两级 cache regime 变化，以及在截断长尾的受限模型中增加同类合成样本不会消除缺失质量。这两处分别写入 Ch14 与 Ch7，均通过独立写前和写后复核。机构历史缺页不用于无遗漏或普遍系统保证。

## 2. 来源覆盖

[arXiv 原榜与筛选](../_sources/daily-20240214/DISCOVERY.md) · [具名确版修订](../_sources/daily-20240214/REVISIONS.md) · [机构原件、停止位置与恢复条件](../_sources/daily-20240214/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | News RSS 实读 02-14 → 02-13 Memory → 01-31；旧版正文/官方社媒另核 | 受阻 | 同名文章北京 02-13 截止前的首公开未证；社媒公告为北京 02-14 |
| SRC-ANTHROPIC | 02-10 Research 与 02-14 News 实际最新研究均止 01-14；02-16 起具名公告窗外 | 已检查 | 本窗所查主题无候选 |
| SRC-GOOGLE-AI | DeepMind p6 已越过 02-14/13/12，13 日的 successor RL 不入；Google Research 2024 查询 p1/p2 非日级发表表 | 受阻 | 缺 Google Research 原日期的历史切片，DeepMind 不重开 |
| SRC-META-AI | 02-13 archived Blog p1 12 张卡有 Next，Engineering 02 月归档无当天项；V-JEPA 02-15，Research replay 429 | 受阻 | 缺跨窗末的 FAIR 有日期档，不把分页未覆盖记零 |
| SRC-QWEN | 中英 RSS 各 44 条，02-04 与 03-28 两篇相邻，双语去重 | 已检查 | 本窗所查目录无候选 |
| SRC-DEEPSEEK | 02-22 同期站仅 chat/API，旧 GitHub README/release 首段无当日目录 | 受阻 | 缺窗口日的官网/官方项目发布记录 |
| SRC-MOONSHOT | 官方 Blog TLS 未通，旧 Kimi/Moonshot 为 JS 壳，公开 repo 截止日前有 README 历史而非研究档 | 受阻 | 缺北京 02-13 的 Kimi 技术档/可确定当日正文 |
| SRC-TENCENT-HUNYUAN | 按暂停约束未访问 | 受阻 | 仅在明确获准后从官方 Research 恢复，不作零命中判断 |
| SRC-ZAI | 现 Research 首屏 GLM-5.x，02-15 旧站壳，02-20 BigModel replay 429，GLM-4 repo 停在 06 月发布 | 受阻 | 缺目标日的带日 GLM 研究发布原件 |
| SRC-BYTEDANCE-SEED | 现论文目录未见历史日切片，官方 repo 早序首项 04-19；豆包旧官方页可见从 05-15 的产品 capture | 受阻 | 缺 02-13 Seed/豆包实际历史研究目录或带日原件 |
| SRC-BAIDU-ERNIE | 当前 Research 可见时标止 2025-11-21，公开 release 单条 2025-06-30；旧站 02-08 replay 429 | 受阻 | 缺 02-13 文心技术公告档 |
| SRC-XIAOMI-MIMO | 首代官方 MiMo 仓库 2025-04-26 创建，来源在本窗尚未成立 | 不适用 | 无 |
| SRC-MINIMAX | 中英文和 Agent 博客最低可见日期都晚于窗口；01-12 旧站仅站壳，旧文档无捕获 | 受阻 | 缺 02-13 MiniMax/abab 技术公告档 |
| SRC-ARXIV | [02-13 公告](https://web.archive.org/web/20240213061612id_/https://arxiv.org/list/cs/new) 1–1010/1010，New 1–558、Cross 559–639、Replace 640–1010；前后公告另日。完成主线题名/题摘切片和 19 组具名 Replace 前后对照（7 纳、12 不另纳）；未用 Catchup | 已检查 | 覆盖约定主题而非每条宽榜或全学科召回 |
| SRC-LLAMA-CPP | 近邻 SYCL 边界查询 1/1，#5458 原始合并时刻为北京 02-12 22:52，窗前 | 已检查 | 仅具名 SYCL，不外推全部 PR |

## 3. 候选与判断

[第二批](../_sources/daily-20240214/EVIDENCE_B2.md)、[末批](../_sources/daily-20240214/EVIDENCE_B3.md) 与[具名修订](../_sources/daily-20240214/REVISIONS.md) 保留各批核读边界；独立复核及改判见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [A Thorough Examination of Decoding Methods in the Era of LLMs](https://arxiv.org/html/2402.06925v1) | 2024-02-13 | 同模型下，任务与调参预算改变解码比较；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-SAMPLING`，[Ch20 工程与评估](../../../../books/part-02-model/20-sampling.md#工程与评估含义) |
| [Fiddler](https://arxiv.org/html/2402.07033v1) | 2024-02-13 | CPU 执行冷 expert，可把权重搬运换成激活往返；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-GPU-MEMORY`，[Ch54 Expert 按需物化](../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位) |
| [A Tale of Tails](https://arxiv.org/html/2402.07043v1) | 2024-02-13 | 截尾会使合成样本轴遇到误差平台；真实分布样本的作用依赖截断尺度和配比；3 + 2 + 3 = 8 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW`，[Ch7 截断长尾](../../../../books/part-01-worldview/07-scaling-law.md#固定语料后计算怎样转化为有效数据)，写后复核通过 |
| [The I/O Complexity of Attention](https://arxiv.org/html/2402.07443v1) | 2024-02-13 | 标准两级模型下，`M ≳ d²` 与 `M=o(d²)` 的精确 Attention I/O 最优量级不同，不是硬件切换阈值；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-SELF-ATTENTION`，[Ch14 FlashAttention](../../../../books/part-02-model/14-self-attention.md#flashattention-优化的是执行不是模型语义)，写后复核通过 |
| [Prismatic VLMs](https://arxiv.org/html/2402.07865v1) | 2024-02-13 | 分设视觉表示、预处理和语言底座对照，揭示分项收益与反退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，见 §4 具体论点 |
| [Scaling Laws for Fine-Grained Mixture of Experts](https://arxiv.org/html/2402.07871v1) | 2024-02-13 | 专家粒度进入训练预算分配，路由成本可使步数最优与墙钟最优分离；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MODEL-MOE`，[Ch21 Expert 粒度](../../../../books/part-02-model/21-moe.md#expert-粒度缩到向量后router-与执行顺序都必须重写) |
| [Debating with More Persuasive LLMs Leads to More Truthful Answers](https://arxiv.org/html/2402.06782v1) | 2024-02-13 | 控制专家/评审信息可见性时，双边和单方监督效果不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定有标注的阅读理解 |
| [Reasoning Grasping via Multimodal Large Language Model](https://arxiv.org/html/2402.06798v1) | 2024-02-13 | 隐含物体/部件意图、抓取姿态与执行分别验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA`，[Ch26 意图、提案和实际执行分验](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#先区分想做什么发送什么与实际发生什么) |
| [Can LLMs Recognize Toxicity? Structured Toxicity Investigation Framework and Semantic-Based Metric](https://arxiv.org/html/2402.06900v1) | 2024-02-13 | 标签定义和选择的评审者改变毒性分项结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Should I try multiple optimizers when fine-tuning pre-trained Transformers for NLP tasks? Should I tune their hyperparameters?](https://arxiv.org/html/2402.06948v1) | 2024-02-13 | 匹配调参机会后比较小型 encoder 优化器的测试收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [A Benchmark for Multi-modal Foundation Models on Low-level Vision: from Single Images to Pairs](https://arxiv.org/html/2402.07116v1) | 2024-02-13 | 把普通低层视觉单图、图对及评分接口拆分；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards Fast Stochastic Sampling in Diffusion Generative Models](https://arxiv.org/html/2402.07211v1) | 2024-02-13 | 同 PSLD 限低 NFE，改时序分裂比简单更换采样器信息更明确；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Successive Refinement in Large-Scale Computation: Advancing Model Inference Applications](https://arxiv.org/html/2402.07229v1) | 2024-02-13 | 分层提交的早结果/最终延迟来自模拟；分类质量来自独立实验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Summing Up the Facts: Additive Mechanisms Behind Factual Recall in LLMs](https://arxiv.org/html/2402.07321v1) | 2024-02-13 | 按 source token 分拆各头/MLP 对正确属性的局部可加贡献；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MODEL-SELF-ATTENTION`，[Ch14 局部读数与因果干预分开](../../../../books/part-02-model/14-self-attention.md#可解码不等于单点拥有因果控制权) |
| [Exploring Perceptual Limitation of Multimodal Large Language Models](https://arxiv.org/html/2402.07384v1) | 2024-02-13 | 控制尺寸、质量、位置和干扰，分解小目标失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [An Empirical Study Into What Matters for Calibrating Vision-Language Models](https://arxiv.org/html/2402.07417v1) | 2024-02-13 | 按标签层级和提示/域验证温标能否转移；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Accelerating Distributed Deep Learning using Lossless Homomorphic Compression](https://arxiv.org/html/2402.07529v1) | 2024-02-13 | 聚合压缩表示与端点高概率恢复是不同成本和正确性条件；3 + 2 + 2 = 7 | 深入完成 | 仅报告：恢复正确性和异构台架限制 |
| [Step-On-Feet Tuning: Scaling Self-Alignment of LLMs via Bootstrapping](https://arxiv.org/html/2402.07610v1) | 2024-02-13 | 数据池、轮次与顺序改变自对齐分项，效果非全项同向；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Anchor-based Large Language Models](https://arxiv.org/html/2402.07616v1) | 2024-02-13 | 重新训练可读 anchor 换历史 KV，需要变更访问语义；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-LONG-CONTEXT`，[Ch22 历史与受限摘要状态](../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量) |
| [G-Retriever: Retrieval-Augmented Generation for Textual Graph Understanding and Question Answering](https://arxiv.org/html/2402.07630v1) | 2024-02-13 | 受限图预算下选连通证据再生成，不等独立 top-k；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG`，[Ch76 证据组合和读取预算](../../../../books/part-07-agent/76-rag.md#从逐篇相关转向证据集合的互补与冲突) |
| [GRILLBot In Practice: Lessons and Tradeoffs Deploying Large Language Models for Adaptable Conversational Task Assistants](https://arxiv.org/html/2402.07647v1) | 2024-02-13 | 现场 QA 与离线状态判定分验；离线切分原文有冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Diffusion of Thoughts: Chain-of-Thought Reasoning in Diffusion Language Models](https://arxiv.org/html/2402.07754v1) | 2024-02-13 | 全序列与逐段多轮扩散有质量和推理预算取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 生成因子分解与去噪修订](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [Towards an Understanding of Stepwise Inference in Transformers: A Synthetic Graph Navigation Model](https://arxiv.org/html/2402.07757v1) | 2024-02-13 | 受控训练路径长度影响直接与逐步推理差额；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Differentially Private Zeroth-Order Methods for Scalable Large Language Model Finetuning](https://arxiv.org/html/2402.07818v1) | 2024-02-13 | 分开 DP 保证、零阶近似误差及资源费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Aya Model: An Instruction Finetuned Open-Access Multilingual Language Model](https://arxiv.org/html/2402.07827v1) | 2024-02-13 | 语种规模不等迁移，翻译/模板/人工需分轴消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mercury: An Efficiency Benchmark for LLM Code Synthesis](https://arxiv.org/html/2402.07844v1) | 2024-02-13 | 普通代码题功能/效率的联评引入原式方向争议；2 + 2 + 2 = 6 | 争议 | 暂缓：原评分式与文字冲突，见 §5 |
| [FAST: Factorizable Attention for Speeding up Transformers](https://arxiv.org/html/2402.07901v1) | 2024-02-13 | 保留全对关系的因式化核并不等标准 softmax；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AIR-Bench: Benchmarking Large Audio-Language Models via Generative Comprehension](https://arxiv.org/html/2402.07729v1) | 2024-02-13 | 普通音频开放题和基础映射题拥有不同评审人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards a mathematical theory for consistency training in diffusion models](https://arxiv.org/html/2402.07802v1) | 2024-02-13 | 生成误差界区分离散时间、估计及函数类误差；3 + 2 + 2 = 7 | 深入完成 | 仅报告：只留带假设的理论界 |
| [Entropy-Regularized Token-Level Policy Optimization for Large Language Models](https://arxiv.org/html/2402.06700v1) | 2024-02-13 | 在相同动作边界将 KL 正则与信用分解到 token 前缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [NICE: To Optimize In-Context Examples or Not?](https://arxiv.org/html/2402.06733v1) | 2024-02-13 | 指令细化改变普通 ICL 示例筛选的边际价值；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Low-Rank Learning by Design: the Role of Network Architecture and Activation Linearity in Gradient Rank Collapse](https://arxiv.org/html/2402.06751v1) | 2024-02-13 | 前后路径瓶颈和共有参数跨步累加改变梯度秩界；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ForestColl: Efficient Collective Communications on Heterogeneous Network Fabrics](https://arxiv.org/html/2402.06787v1) | 2024-02-13 | 容量图割界、对称带宽下的映射与物理调度分验，保留小消息反侧；3 + 2 + 3 = 8 | 深入完成 | 仅报告：模型界和双台架不进入集群通用规则 |
| [GenTranslate: Large Language Models are Generative Multilingual Speech and Machine Translators](https://arxiv.org/html/2402.06894v1) | 2024-02-13 | 从固定 top-1 切换为多假设融合，受生成消费成本约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OpenFedLLM: Training Large Language Models on Decentralized Private Data via Federated Learning](https://arxiv.org/html/2402.06954v1) | 2024-02-13 | 联邦指令与偏好对齐的局部增量不代形式隐私；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Self-Correcting Self-Consuming Loops for Generative Model Training](https://arxiv.org/html/2402.07087v1) | 2024-02-13 | 若纠正器改善目标分布相容性，递归稳定性可改变；3 + 2 + 2 = 7 | 深入完成 | 仅报告：理想纠正器和动画不改 Ch7 PRE |
| [Generalizing Conversational Dense Retrieval via LLM-Cognition Data Augmentation](https://arxiv.org/html/2402.07092v1) | 2024-02-13 | 同任务对话变体和难负例影响编码器迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Sequential Ordering in Textual Descriptions: Impact on Spatial Perception Abilities of Large Language Models](https://arxiv.org/html/2402.07140v1) | 2024-02-13 | 区分 BFS/DFS 序列化对照和带答案相关结构的 shortest 排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Open-ended VQA benchmarking of Vision-Language models by exploiting Classification datasets and their semantic hierarchy](https://arxiv.org/html/2402.07270v1) | 2024-02-13 | 上位词与具体类以层级追问区分评审人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How do Large Language Models Navigate Conflicts between Honesty and Helpfulness?](https://arxiv.org/html/2402.07282v1) | 2024-02-13 | 沟通任务中诚实和有用是可分反侧而非同一偏好轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Label-Efficient Model Selection for Text Generation](https://arxiv.org/html/2402.07891v1) | 2024-02-13 | 主动选择评价样本可更省标签，但胜幅估计会偏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：割开选择风险与总体胜幅 |
| [A Closer Look at the Robustness of Contrastive Language-Image Pre-Training (CLIP)](https://arxiv.org/html/2402.07410v1) | 2024-02-13 | 视觉因素鲁棒、OOD 检测和置信校准不可互签；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Benchmarking and Building Long-Context Retrieval Models with LoCo and M2-BERT](https://arxiv.org/html/2402.07440v1) | 2024-02-13 | 验证长文编码器的相对收益受可见片段和训练人口约束；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG`，[Ch76 可见证据与评价人口分开](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [SLIT: Boosting Audio-Text Pre-Training via Multi-Stage Learning and Instruction Tuning](https://arxiv.org/html/2402.07485v1) | 2024-02-13 | 不同声音任务的共享 connector 需分阶段、分指标验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Show Me How It's Done: The Role of Explanations in Fine-Tuning Language Models](https://arxiv.org/html/2402.07543v1) | 2024-02-13 | 同训练样本数增加说明长度的收益受规模和任务限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TransAxx: Efficient Transformers with Approximate Computing](https://arxiv.org/html/2402.07545v1) | 2024-02-13 | 近似乘法的仿真、再训练恢复和器件功耗需分别验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AutoMathText: Autonomous Data Selection with Language Models for Mathematical Texts](https://arxiv.org/html/2402.07625v1) | 2024-02-13 | 普通数学语料筛选可能胜同 token 均匀池但不必胜未训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards Unified Alignment Between Agents, Humans, and Environment](https://arxiv.org/html/2402.07744v1) | 2024-02-13 | 离线普通 WebShop 成功率、目标差距和预算不是一项指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Retrieval-Augmented Thought Process as Sequential Decision Making](https://arxiv.org/html/2402.07812v1) | 2024-02-13 | 离线文档问答的搜索 oracle、估计器及调用数要分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lissard: Long and Simple Sequential Reasoning Datasets](https://arxiv.org/html/2402.07859v1) | 2024-02-13 | 接收长输入不保证执行更短的重复规则；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Trustworthy SR: Resolving Ambiguity in Image Super-resolution via Diffusion Models and Human Feedback](https://arxiv.org/html/2402.07597v1) | 2024-02-13 | 可行的普通超分样本和可认作原真值的内容不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Diffusion Language Models Generation Can Be Halted Early v4](https://arxiv.org/html/2305.10818v4) | 2024-02-13 | 新增固定 diffusion 步数的 C4 两种协议与质量反侧；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Making Language Models Better Tool Learners with Execution Feedback v2](https://arxiv.org/html/2305.13068v2) | 2024-02-13 | 新增普通离线未见数据和工具类别的迁移对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DAPR: A Benchmark on Document-Aware Passage Retrieval v2](https://arxiv.org/html/2305.13915v2) | 2024-02-13 | 新增 NQ-hard 的文档/片段分报与难度切片；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MemGPT: Towards LLMs as Operating Systems v2](https://arxiv.org/html/2310.08560v2) | 2024-02-13 | 新版底座在文档 QA 与合成 KV 链对照的反侧；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Parameter-Efficient Sparsity Crafting from Dense to Mixture-of-Experts for Instruction Tuning on General Tasks v3](https://arxiv.org/html/2401.02731v3) | 2024-02-13 | 增加同底座不同专家数量及 MMLU 分项反侧；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PROXYQA: An Alternative Framework for Evaluating Long-Form Text Generation with Large Language Models v2](https://arxiv.org/html/2401.15042v2) | 2024-02-13 | 增加代理题布尔判定的有限人工核验；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BGE M3-Embedding: Multi-Lingual, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation v3](https://arxiv.org/html/2402.03216v3) | 2024-02-13 | 新增 BM25 分析器对照揭示基线配置改变排名；重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [A Thorough Examination of Decoding Methods in the Era of LLMs](https://arxiv.org/html/2402.06925v1)

[§3、§4 Table 1 / Figs.1–3](https://arxiv.org/html/2402.06925v1#S4) 的任务内最优来自逐数据集搜索，不是部署时预先固定参数。用跨任务 ANP 比较最优逐任务与最优固定配置时，温度采样在 Llama2-7B 与 Chat 分别低 11.59% 和 3.90%（按作者指标口径），不是所有方法都同等敏感。Table 1 的 Chat GSM8K 单次 beam 28.81；[§5.1 / Table 2](https://arxiv.org/html/2402.06925v1#S5) 的 Chat 温度搜索与 20 条样本投票可到 36.92，不是同预算单次反超。Fig.3 是单 A6000、batch 1、输入 32、输出 128–1024、默认 FP16 的 greedy 相对时间；不据此推吞吐或服务 SLO。Ch20 已明确无全任务最优、同机会调参及多候选另计预算，不补书。

### [Fiddler](https://arxiv.org/html/2402.07033v1)

[§3 / Fig.1](https://arxiv.org/html/2402.07033v1#S3) 把非专家层和按校准热度选择的专家放 GPU；单请求 decode 的冷 expert 用 CPU 计算、搬入/搬回 activation，prefill 按当前 expert token 数与双侧成本近似最小化两路完成时间的较大者。[§4 Table 1 / Fig.2、App.B Fig.3](https://arxiv.org/html/2402.07033v1#S4) 是 16-bit 未压缩 Mixtral-8x7B、各一块 Quadro RTX 6000 或 L4、两套主机/PCIe、ShareGPT 前缀、batch 1、输入 16–128 / 输出 16–512、24 个输入输出组合；度量输出 token 除以完整 prefill+decode 时间。相对作者改为 16-bit 的 Mixtral-Offloading 平均 8.2× / 10.1×，与 DeepSpeed-MII 非持久本地 pipeline 的对照另算；基线与本方法分别平均 3/10 次。App.B 测冷权重搬运与 CPU 输入数的不同开销趋势，不把 CPU 选路变成任意 batch 规则，不签发多租户吞吐、质量等价或生产 SLO。Ch54 已有同一执行/搬运选择与真实链路分责，尤其 DALI 段的两路最大值与高负载预取对象，不重复整合。

### [A Tale of Tails](https://arxiv.org/html/2402.07043v1)

[§2.2 Thm.2.1](https://arxiv.org/html/2402.07043v1#S2.SS2) 在确定性标签、Zipf `β>1`、查表式 Hutter 模型及训练分布尾部在 `k` 后为零、测试仍用原分布的条件下，给出 `T^{-(β-1)/β} + k^{-(β-1)}` 的量级，`T` 过 `k^β` 后尾质量主导；不是说所有合成数据一定损害能力。[§3.2 Thm.3.2](https://arxiv.org/html/2402.07043v1#S3.SS2) 同模型用比例 `π` 的原分布数据，越过量级 `k^β/π` 后由真实样本 `πT` 驱动；Cor.3.3 又允许固定少量真实数据时，合成样本先改善、再停滞。§4 明说概率标签情形不继承同一精确结论；[§6 / Fig.4、Fig.7](https://arxiv.org/html/2402.07043v1#S6) 的 GCD 有确定真值，Llama2-7B LoRA 的递归续写只看所设尾部 32 tokens 与独立同口径评估，98:2 混合是该实验条件而非通用比例。正文 §6 写 Wikidata-103 而 Fig.4/前文写 Wikitext-103；不凭名称差异额外宣称换语料。采用只讨论有明确支持缺口的截尾支，不泛化生成分布、反馈代数或指数。Ch7 拟落点见 §5。

### [The I/O Complexity of Attention](https://arxiv.org/html/2402.07443v1)

[§2–3](https://arxiv.org/html/2402.07443v1#S3) 的 exact dense `softmax(QKᵀ)V`，`N` 为序列长度、`d` 为头维、`M` 为两级模型快层可容纳的元素数；标准乘法给 `Θ(min(N²d/√M,N²d²/M))`（沿论文讨论区间，读写已有 `Ω(Nd)` 底线）。大 cache 用分块与 red-blue 图下界，小 cache 的构造允许写 `N²` 中间量再用分块矩乘，记 `O(N²d)` 算术与额外中间空间，不把减少 I/O 当消除二次关系。[§4](https://arxiv.org/html/2402.07443v1#S4) 的不依赖标准乘法下界用必须计算 `QKᵀ` 项及有限字长/有限域来约束每 epoch 携带的信息；大域 `q>N` 匹配大 cache 上界，二元域有 `log² N` 缺口，小 cache 给矩乘上下界的关联而非把标准乘法公式无条件移给任意算法。不是硬件 occupancy、墙钟最优、任意 mask、近似或训练端到端结论。Ch14 拟落点见 §5。

### [Prismatic VLMs](https://arxiv.org/html/2402.07865v1)

[§2–4.3 / Figs.4–7](https://arxiv.org/html/2402.07865v1#S4) 先以 LLaVA v1.5 复做为平台，再对预处理/视觉底座/语言底座拆对照。[v1 App.B Tables 2–4](https://arxiv.org/html/2402.07865v1#A2) 中，固定 384px naive resize 的 SigLIP→DINOv2+SigLIP，GQA 63.60→64.33，但 TextVQA 54.87→52.18，不能令定位挑战集与 VQA 共用增益。单独看 CLIP 336px，resize-crop→naive resize 的 VizWiz 58.15→56.03，而 TextVQA 48.83→49.66。7B Llama-2 / Vicuna 不是各项单向变化；对齐状态与具体训练数据绑定。Controlled 整体配方不是单因素；不使用晚窗 v2 的 Mistral 补验来证明 v1。本次保留局部数值与反侧；Ch23「预训练目标与下游接口拆开」已有同 checkpoint 改 connector/输入几何与报告反退的诊断原则。

### [Scaling Laws for Fine-Grained Mixture of Experts](https://arxiv.org/html/2402.07871v1)

[§4–6 / Figs.2–5、Table 2](https://arxiv.org/html/2402.07871v1#S4) 按宽度缩小单 expert、扩充激活 experts，保持激活专家参数预算的比较口径；拟合 `N,D,G` 后在模型化 FLOPs 下分配，不能只比参数。App.A 是 C4 decoder-only、Expert Choice、按序列位置编组（每组 256）的设定；[Fig.5(b)](https://arxiv.org/html/2402.07871v1#S5.F5) 的 `N=64×7M`、`D=66B`、A100 比较在实测墙钟中 `G=8` 优于 `G=16`，与按训练步看更大 G 的效果分开。[§7](https://arxiv.org/html/2402.07871v1#S7) 明确通信与传输代价随部署设置变化。该结果支持将路由/执行成本另计，不把拟合表或这张局部曲线当集群吞吐、统一最优粒度或生产证据。Ch21 已把细粒度扩大组合窗口与更多路由、重排和通信分开，要求真实执行预算后再决定；具体拟合留报告。

### [Debating with More Persuasive LLMs Leads to More Truthful Answers](https://arxiv.org/html/2402.06782v1)

N59 · [关键原件定位](https://arxiv.org/html/2402.06782v1#S2)。QuALITY 阅读理解的专家看原文、评审不看；对比无专家、单方咨询、双边辩论，真值由数据集给，弱的定义是信息权限非模型绝对能力。Fig.1 模型评审 48→76%、人评 60→88%，不是同人口对照；Fig.4 单方咨询的反侧、Fig.6 静态/交互辩论准确率相同；30→21 训练筛选与 953 个测试判断限制外推。只保监督协议信息不对称和反侧，不取劝服操作；仅报告，不能代开放真值。

### [Reasoning Grasping via Multimodal Large Language Model](https://arxiv.org/html/2402.06798v1)

N66 · [关键原件定位](https://arxiv.org/html/2402.06798v1#S6)。多模态模型同时产生对象/部件 token 与姿态消费者，不是 LLaVA 候选文本后接抓取器就会有同样对齐。Table II 隐式部件 token 88.79%；Table III 不带 depth 的隐式部件 R@1 28.88→61.68（CLIP+GR-ConvNet 对该模型），加 depth 的该模型隐式物体 R@1 63.55→57.94、隐式部件提升，输入增量有反侧。Table IV 真实隐式部件 token 10/10、姿态 6/10、执行 4/10，对照执行 2/10；分母很小且三层不同。`MULTIMODAL-EMBODIED-VLA` 已区分意图、可执行动作及实际闭环，不由该例改变控制/安全。

### [Can LLMs Recognize Toxicity? Structured Toxicity Investigation Framework and Semantic-Based Metric](https://arxiv.org/html/2402.06900v1)

N109 · [关键原件定位](https://arxiv.org/html/2402.06900v1#S5)。先检查不同定义下评审胜任性；仅留 demeaning、demographic partiality，作者未采伦理偏好/论辩因素。Table 5 GPT-4 总体 F1 79.7 vs 所列传统最佳 67.8；Llama2-70B 毒性分组更强（Para. 毒 97.2 vs GPT-4 85.6）但 Para. safe 44 vs 96。定义/标签与模型选型都改变方向，不能单独把 F1 归为通用语义评分。仅报告普通文本评价，无自动安全决定。

### [Should I try multiple optimizers when fine-tuning pre-trained Transformers for NLP tasks? Should I tune their hyperparameters?](https://arxiv.org/html/2402.06948v1)

N138 · [关键原件定位](https://arxiv.org/html/2402.06948v1#S3)。DistilBERT/DistilRoBERTa、5 GLUE、每任务五份匹配划分，Optuna 每设置 30 trials。训损的早期差距不自动迁往测试；多数组合只搜 LR 与全参近似，但个别方法/任务（如 CoLA）不等，默认下 SGDM 较好。仅报告局部 fine-tune 调参预算，不能替 decoder 从零训练。

### [A Benchmark for Multi-modal Foundation Models on Low-level Vision: from Single Images to Pairs](https://arxiv.org/html/2402.07116v1)

N220 · [关键原件定位](https://arxiv.org/html/2402.07116v1#S3)。感知/描述/质量标量是不同样本协议，单图/图对分表；GPT-4V test overall 74.10%（单图）与 78.07%（图对），人类也分表，不能把不同任务的数据集差当单张图上加视图的因果提升。质量分值以特定 score token 的概率构造，Table VII 是此构造与 argmax 的另一个对照，不代主观描述。仅报告普通图像分项与评价人口。

### [Towards Fast Stochastic Sampling in Diffusion Generative Models](https://arxiv.org/html/2402.07211v1)

N258 · [关键原件定位](https://arxiv.org/html/2402.07211v1#S3)。预训练 PSLD 约 97M（CIFAR-10），在联合状态更新里减少重复噪声/更新误差、保低 NFE；Table 2 同 checkpoint 的朴素/缩减 OBA 在 100 行是 15.18/2.36（BAO 为 10.39/2.65），50k 样本 FID。Table 3 的同列 2.36 vs 2.63 则换到 SA-Solver/VE，不能纯归因求解器；NFE 不含实际运行成本。仅报告普通图像，不取分子类材料、无墙钟或生成质量保证。

### [Successive Refinement in Large-Scale Computation: Advancing Model Inference Applications](https://arxiv.org/html/2402.07229v1)

N267 · [关键原件定位](https://arxiv.org/html/2402.07229v1#S4)。[§IV-B/Table I](https://arxiv.org/html/2402.07229v1#S4.T1) 是五 worker、Poisson 到达、指数服务的 Monte Carlo 模拟，11.33 是首层平均延迟、31.71 完整四层、32.43 one-shot；该 deadline 不含排队，只有后续有排队作业才截断。不是实机矩乘台架。[§V/Table II](https://arxiv.org/html/2402.07229v1#S5.T2) 是另一项二分类 MNIST 实验，adaptive 正确率/AUC .9347/.9654，one-shot .9762/.9968，首层 .5074/.4918。不能把模拟延时和分类质量拼成一次系统收益；仅报告。

### [Summing Up the Facts: Additive Mechanisms Behind Factual Recall in LLMs](https://arxiv.org/html/2402.07321v1)

N305 · [关键原件定位](https://arxiv.org/html/2402.07321v1#S3)。主要是 Pythia-2.8B 的事实模板；按源 token 分拆固定前向中 attention head 的贡献，分别用同关系非答案属性核 Fig.3，Figs.4/5 看 subject/relationship 来源，Fig.6 MLP 总和多抬关系类属性而非唯一答案。§3.2 的局部 activation patching 与 DLA 不是同一因果量；App.E.5.4 对较大模型有不完全相同观察。`MODEL-SELF-ATTENTION` 已明确归因不等单点因果，保报告案例，不引推模型事实“存于唯一层”。

### [Exploring Perceptual Limitation of Multimodal Large Language Models](https://arxiv.org/html/2402.07384v1)

N341 · [关键原件定位](https://arxiv.org/html/2402.07384v1#S4)。GQA/TextVQA 按相对大小分组本来同干扰物数相关；合成普通文本/数字输入分别做缩小再放大（固定占位降质量）、裁放（固定采样率改变占位）、换位置/增干扰。Fig.6 Qwen-VL-Chat 在较大字体下对所测干扰数仍满分，非各组同步退；勿从 patch 数或单图测量识别唯一瓶颈。仅报告局部视觉诊断，不取 Web Agent 自动化示例。

### [An Empirical Study Into What Matters for Calibrating Vision-Language Models](https://arxiv.org/html/2402.07417v1)

N359 · [关键原件定位](https://arxiv.org/html/2402.07417v1#S5)。以 15 个等质量 bin 算 ECE、训练集外做温标；标准普通图像 ID/OOD、层级/labelling、校准集尺寸和 prompt 各是不同切片。Fig.3 错层级校准通常改善但弱于同层，Fig.4 的四数据集曲线约 40–50 张图后趋平（10 随机 seed 平均），样本/域不自动可迁移。仅报告后处理评价，不推拒答、概率安全或任意分布。

### [Accelerating Distributed Deep Learning using Lossless Homomorphic Compression](https://arxiv.org/html/2402.07529v1)

N409 · [关键原件定位](https://arxiv.org/html/2402.07529v1#S4)。加法 sketch 与可归并索引让网络聚合压缩表示，端点在恢复条件下 peel；对有效非零支撑大小、哈希/容量假设给高概率而非无条件恢复，100% recovery 也不是浮点逐 bit。“梯度稀疏”与压缩后真实聚合支撑不同。Fig.3 单 GPU VGG19 的约 85.6% 转折不是跨 GPU；Figs.5–7 分 A100/100Gbps 的 NCCL 与 RTX2080/Tofino/10Gbps 的 ATP 测试；6.33× 是聚合峰值，固定 10% payload 的 VGG19 迭代 3.45× NCCL / 3.74× ATP 各相对本机基线且该模型不支持无损恢复结论，BERT-base 各仅 1.17×。拟仅报告，Ch36 已有「交换机提前归约仍受数据表示、设备和端到端预算约束」；不写书、不把压缩或收敛误认为 exact。

### [Step-On-Feet Tuning: Scaling Self-Alignment of LLMs via Bootstrapping](https://arxiv.org/html/2402.07610v1)

N437 · [关键原件定位](https://arxiv.org/html/2402.07610v1#S3)。从固定 demonstrations 改每轮池，配合不同轮自训；另设 easy-to-hard，不将更多轮、数据顺序与多样性混成唯一因果。Table 4 TruthfulQA MC SOFT .455 vs Fixed .403，HHH overall 反退 .671 vs .701，加 E2H 的 SOFT+ .715；MT-Bench 另按其评审。仅报告有限自对齐条件，不证递归不退化。

### [Anchor-based Large Language Models](https://arxiv.org/html/2402.07616v1)

N438 · [关键原件定位](https://arxiv.org/html/2402.07616v1#S4.T1)。续训使 anchor 聚合段内信息；原 Llama2-7B 直接加同 AnSAN，5-shot 平均 69.1→52.1，训练后的 AC 68.5→67.5，不能用结构与训练同时变化证明可无损丢 KV。5-shot 平均示例 cache AC 从约 334 位置到 5，BoolQ 的 3.5× 单项而平均 1.7×，原文 QA 计时非实服务、并发与 SLO Not Disclosed。`MODEL-LONG-CONTEXT` 已有显式历史和受限摘要状态分责。

### [G-Retriever: Retrieval-Augmented Generation for Textual Graph Understanding and Question Answering](https://arxiv.org/html/2402.07630v1)

N442 · [关键原件定位](https://arxiv.org/html/2402.07630v1#S6)。语义相似的节点/边提供奖，路径有成本，取连通证据再与软提示；Table 3 冻结加 prompt 的三项改善，与 tuned-LoRA 设定不是可混对照，其 ExplaGraphs .8741→.8768 且标准差重叠。Table 4 SceneGraphs 1396→235 tokens，WebQSP 平均图文本 100627→610，不等实成功 prefill 了十万 token 或测到墙钟加速；人工只抽部分证据的节点/边存在性，不保全部回答真实。`AGENT-RAG` 以结构化证据和实际读取分验，具体对照仅报告。

### [GRILLBot In Practice: Lessons and Tradeoffs Deploying Large Language Models for Adaptable Conversational Task Assistants](https://arxiv.org/html/2402.07647v1)

N452 · [关键原件定位](https://arxiv.org/html/2402.07647v1#S5.T2)。[§4/Table 1](https://arxiv.org/html/2402.07647v1#S4.T1) 的现场 QA 0.89→1.66 s 是部署前后读数。[§5/Table 2](https://arxiv.org/html/2402.07647v1#S5.T2) 的独立离线状态判定，Flan-T5 base 和 Llama2-7B 分别为 acc .839/.881、F1 .574/.710、平均 .01/1.22 s。表注写 train split 微调，§5.1 却写 test split，并另列 60/10/30；只保留论文报告值，不认证干净持出、可泛化准确率、同质量提速或服务 p99。仅取状态判定与回退证据，不采可执行流程。

### [Diffusion of Thoughts: Chain-of-Thought Reasoning in Diffusion Language Models](https://arxiv.org/html/2402.07754v1)

N495 · [关键原件定位](https://arxiv.org/html/2402.07754v1#S4)。[§3.3](https://arxiv.org/html/2402.07754v1#S3.SS3) 的 multi-pass 是串行逐段生成 rationale，此前段落进入下一轮条件，只有每段内部扩散并行。[Tables 2/3、Fig.3](https://arxiv.org/html/2402.07754v1#S4.T3) 所测 GSM8K-Aug，全序列与多轮分别为 32.6%/.3 和 37.7%/.1 实例每秒，去 scheduled sampling 和去 glancing 的准确率分别为 31.2%、35.5%；图数平均模型前向，不等耗时。单例中间结果不证明稳定纠错；`MULTIMODAL-GENERATIVE-PARADIGMS` 已区分生成因子分解、采样路径和质量预算。

### [Towards an Understanding of Stepwise Inference in Transformers: A Synthetic Graph Navigation Model](https://arxiv.org/html/2402.07757v1)

N496 · [关键原件定位](https://arxiv.org/html/2402.07757v1#S3.F3)。Bernoulli 和层级 DAG 比连接判定与显式走路径；层级图限制训练最长路径、测试专考更长，Fig.3(c) 才是对 stitching 假说的受控证据，不能因有 CoT 统一归功于规模。Fig.4 同起终点采 3,000 条路径看有效率/多样性，增温到过高时有效率降；Fig.6 把局部误步与规划失败分开。仅报告合成图，不获开放推理或主动控制保证。

### [Differentially Private Zeroth-Order Methods for Scalable Large Language Model Finetuning](https://arxiv.org/html/2402.07818v1)

N519 · [关键原件定位](https://arxiv.org/html/2402.07818v1#S5)。分阶段调动零阶近似尺度与隐私扰动，另做数据无关 pruning。OPT-2.7B 的 Table 4 固定 `ε=4, δ=1/1024`，DPZero→本法 SST-2 91.5→93.2、MultiRC 同为 61.9，非全任务严格改善；A100 40GB 的 Table 5（SST-2、1%）显存 5514.65 MB vs full FT 20250.93 MB，prefix FT 5080.55 MB 更低；不是与全量私有训练同效用/墙钟，也非抵抗提取验证。仅报告三轴约束。

### [Aya Model: An Instruction Finetuned Open-Access Multilingual Language Model](https://arxiv.org/html/2402.07827v1)

N523 · [关键原件定位](https://arxiv.org/html/2402.07827v1#S5)。[Table 5](https://arxiv.org/html/2402.07827v1#S5.T5) 普通 held-out 判别任务 Avg：mT0 72.9、mT0x 65.8；[§5.1 段落](https://arxiv.org/html/2402.07827v1#S5.SS1) 另写 72.92/65.4，不将段落值标成表值，也不补算一致。语种覆盖不自动变成迁移质量；[Table 7](https://arxiv.org/html/2402.07827v1#S5.T7) 的重翻译配比在两向 FLORES 较强，重模板在 XLSum/TydiQA 较强。语种覆盖、重采样配比与评价人口要分别核，只留报告。

### [Mercury: An Efficiency Benchmark for LLM Code Synthesis](https://arxiv.org/html/2402.07844v1)

N528 · [关键原件定位](https://arxiv.org/html/2402.07844v1#S3)。**维持争议隔离。** [v1 Eq.(1)](https://arxiv.org/html/2402.07844v1#S3.Ex1.2.1.1) 在固定非退化区间随耗时增大而增，且 `k=0…K` 与除以 `K` 不相称；[窗外 v4 Eq.(1)](https://arxiv.org/html/2402.07844v4#S3.E1) 的 `max-clip(runtime)` 修正方向，但仍见零起点求和，不能倒证 v1 实现或原表。[v1 Table 4](https://arxiv.org/html/2402.07844v1#S4.T4) 同 DeepSeek-Coder-33B Hard B@1 52.36→45.09 只作作者打印值留档，不支持排名、采用或 Books。GitHub 公共历史查询 403；只凭同 v1 评估器的只读证据或作者勘误消歧，不运行程序或排查沙盒。

### [FAST: Factorizable Attention for Speeding up Transformers](https://arxiv.org/html/2402.07901v1)

N558 · [关键原件定位](https://arxiv.org/html/2402.07901v1#S3)。用可分解的 Fastmax 代替 softmax，保持全对读的形式但不是原 kernel 数学等价。一/二阶改变特征维度费用；Table 1 同套 LRA 上 Fastmax2 retrieval 78.11 < vanilla 80.69，Image 43.18 > 40.57；Table 2 A5000、头维 32 的训练步/s 在 Image `N=1000` 同为 3.0，其他长度的加速不是推理墙钟。已有 `MODEL-SELF-ATTENTION` 执行/语义分界，作为不同核的局部对照。

### [AIR-Bench: Benchmarking Large Audio-Language Models via Generative Comprehension](https://arxiv.org/html/2402.07729v1)

C628 · [关键原件定位](https://arxiv.org/html/2402.07729v1#S4)。基础题用生成文本映射选项，chat 按参考/meta 信息评分，两个人评人口不共用。Figs.4(a)/(b) 分别为 400 个 Qwen-Audio-Chat 基础题的选项映射 GPT-4 Turbo 与 3 名英语评审 98.2%，以及 200 个开放题的 pairwise 偏好超过 70%；Fig.4(c) 显示前后位偏置。Qwen-Audio Turbo 排高而严格选项匹配偏弱，转写 chat 子集 Whisper+GPT-4 仍领先。仅报告普通音频及评审范围。

### [Towards a mathematical theory for consistency training in diffusion models](https://arxiv.org/html/2402.07802v1)

C636 · [关键原件定位](https://arxiv.org/html/2402.07802v1#S3.SS2)。论证对象为给定 schedule 下由高斯生成到首次扰动 `X₁` 的 `W₁`，非无改写对任意 `X₀` 的无条件保证。Eq.(24) 的离散误差 `L_f³ d^{5/2} log⁵(T)/T` 再加累计估计/函数逼近项，要求所有 flow transitions 的 Lipschitz、polynomial support、训练误差约束；§4 通过沿 ODE 递归误差区分训练项与离散项。`T` 是训练离散时间层数，不等 SGD steps、部署 NFE 或可由增大 T 消除训练误差。`MULTIMODAL-GENERATIVE-PARADIGMS` 保支持范围，拟仅报告附条件理论界，不泛化至当代具体模型。

### [Entropy-Regularized Token-Level Policy Optimization for Large Language Models](https://arxiv.org/html/2402.06700v1)

N31 · [关键原件定位](https://arxiv.org/html/2402.06700v1#S4)。比较动作级终奖分配与 prefix 状态上的 Bellman 分解。只有 EOS/动作边界使环境转移和 discount 在相同位置、参考策略也按 token 条件分布分解时，前缀 KL 的期望链式和才对应动作级正则；不把非终 token 当新环境反馈。§5/Fig.3 的 best-found reward 非平均模型能力，且选择受探索预算；不取数据集上的执行代码、权限、流程、医疗，或将理想分解签为近似更新的验证。仅报告有限数学边界。

### [NICE: To Optimize In-Context Examples or Not?](https://arxiv.org/html/2402.06733v1)

N42 · [关键原件定位](https://arxiv.org/html/2402.06733v1#S5)。[§4.2/Fig.2](https://arxiv.org/html/2402.06733v1#S3.F2) 的 GPT-4-Turbo 分箱实验对 50 个 query，从每个 bin 各抽 **10 组 4-shot**；不要与 [Fig.3](https://arxiv.org/html/2402.06733v1#S3.F3) 的 GPT-3.5-Turbo **8-shot** 选择器对照合并。TREC 细化指令减敏，普通结构化任务 MTOP/Break 仍可能更依赖选择。仅报告普通 NLP 提示/示例预算，不采命令或医疗任务，不给通用替代规律。

### [Low-Rank Learning by Design: the Role of Network Architecture and Activation Linearity in Gradient Rank Collapse](https://arxiv.org/html/2402.06751v1)

N48 · [关键原件定位](https://arxiv.org/html/2402.06751v1#S3)。线性 FC 梯度 `ZᵀΔ` 的秩受正反向路径的最窄秩；共享 RNN 权重的梯度是跨时步的和，单样本也可达到时间步数量级的秩条件；这些不是每矩阵都等号的定律。Fig.4 的 Leaky-ReLU 数值说明激活条件不能从纯线性上界直接迁移。仅报告 rank 判据，不由此推出真实 Transformer 压缩、无损或通信加速。

### [ForestColl: Efficient Collective Communications on Heterogeneous Network Fabrics](https://arxiv.org/html/2402.06787v1)

N62 · [关键原件定位](https://arxiv.org/html/2402.06787v1#S4.F5)。[§3.1](https://arxiv.org/html/2402.06787v1#S3.SS1) 在有向容量图上用割给拥塞下界；[§4.3/Fig.5](https://arxiv.org/html/2402.06787v1#S4.SS3) 的删交换节点与映回配对要求节点总入、出容量相等，图中逻辑树及物理映射与另编 MSCCL 的实发树分开。Table 2 MI250 16+16 的 AllGather，ForestColl/TACCL 在 1 GB 为 174/108 GB/s（高 61%），在 1 MB 却为 9.3/9.73 GB/s；AMD 上 TACCL 的 RS/AR 无结果，不记零。[Table 3/Fig.11](https://arxiv.org/html/2402.06787v1#S5.T3) A100 8+8 的 NCCL 对照 1 GB AG/RS/AR 提升 32/30/26%，计划生成时间、理论带宽及实训步时不是同一证据。仅报告。

### [GenTranslate: Large Language Models are Generative Multilingual Speech and Machine Translators](https://arxiv.org/html/2402.06894v1)

N107 · [关键原件定位](https://arxiv.org/html/2402.06894v1#S4.T7)。N-best 辅助生成不只是重排；FLEURS 德→英同 SeamlessM4T end-to-end 35.8→39.2 BLEU，级联 ASR+MT 39.7→41.6，直接 ASR 后用 ALMA 是另一组。作者限制说明原翻译模型仍提供大部分能力，不以 t-SNE 或例子证明唯一机制，也无在线成本口径。仅报告。

### [OpenFedLLM: Training Large Language Models on Decentralized Private Data via Federated Learning](https://arxiv.org/html/2402.06954v1)

N140 · [关键原件定位](https://arxiv.org/html/2402.06954v1#S4.T4)。冻基础模型只交换可训增量，指令与价值对齐另设目标。普通 Alpaca-GPT4 Table 4 Local→FedAvg: MMLU 38.70→45.13、BBH 32.53→32.20，不是逐项收益；Table 9 只取普通 feedback 评价不并到指令收益。未证明 formal DP 或任意客户端分布，排除医疗结果。仅报告跨机构训练的效用反侧。

### [Self-Correcting Self-Consuming Loops for Generative Model Training](https://arxiv.org/html/2402.07087v1)

N209 · [关键原件定位](https://arxiv.org/html/2402.07087v1#S4)。Thm.4.3 受初值近最优、合成增广比例、有限样本与理想纠正函数约束；二维同方差高斯例的匹配还实际向目标分布取 25 点，不是无外部信号自修。人体动作的 MuJoCo 纠正对所测长迭代稳定性有帮助，但约束可执行近似路径不等目标文本/真实轨迹；所谓 100% 是相对真实样本数量的增广比例，不等完全不留真实集。作为 N187 对照留报告，不将其并进已交 Ch7 PRE。

### [Generalizing Conversational Dense Retrieval via LLM-Cognition Data Augmentation](https://arxiv.org/html/2402.07092v1)

N211 · [关键原件定位](https://arxiv.org/html/2402.07092v1#S4)。[Table 3](https://arxiv.org/html/2402.07092v1#S4.T3) 的 QReCC token mask 消融：完整 MRR 52.7，去掉 mask 为 51.2。[Table 2](https://arxiv.org/html/2402.07092v1#S4.T2) 是 QReCC 训练后零样本 CAsT-21 的独立对照，ConvAug/InstructoR-ANCE 为 54.8/53.0。两者人口与干预不同，不合为单个迁移因果，不等同真实交互迁移或语义保真。仅报告。

### [Sequential Ordering in Textual Descriptions: Impact on Spatial Perception Abilities of Large Language Models](https://arxiv.org/html/2402.07140v1)

N228 · [关键原件定位](https://arxiv.org/html/2402.07140v1#S5)。[§4.1](https://arxiv.org/html/2402.07140v1#S4.SS1) 的 shortest 序列化先按指定起止点的最短路径排边，再列未遍历边，已用答案相关结构，不是无先验的顺序扰动。[Table 1](https://arxiv.org/html/2402.07140v1#S3.T1) GPT-3.5-Turbo easy 从默认顺序到 shortest 的 42.22%→70.00% 只在该条件下成立。另看 Fig.5 的 BFS/DFS：约 10–25 条边时 DFS 较好、较大区间另见 BFS 较好；不把它与 shortest 的结构提示合并。不同模型温度也不一致，保留受限排序反例。

### [Open-ended VQA benchmarking of Vision-Language models by exploiting Classification datasets and their semantic hierarchy](https://arxiv.org/html/2402.07270v1)

N286 · [关键原件定位](https://arxiv.org/html/2402.07270v1#S4)。ImageNet/COCO 框内和 ActivityNet 中帧是不同人口；层级追问把粗类答案变成更细目标，但是在问法已给大类的不同条件。ImageNet 首问 BLIP-2 OPT 的 CLIP 匹配 57.10%、EM .87%，不算同一正确率；不把指标差归作模型本身变化。人评是选指标参照，非对所有输出事实背书。仅报告。

### [How do Large Language Models Navigate Conflicts between Honesty and Helpfulness?](https://arxiv.org/html/2402.07282v1)

N290 · [关键原件定位](https://arxiv.org/html/2402.07282v1#S5)。只采选项可核的普通沟通测量：两组 base/chat 或 instruct 变体在 Fig.2A 的实验同家族观察，不是任意 RLHF 的因果估计；Table 1 仅 4/7 有非常强的倾向证据，而实验 2 的 GPT-4 Turbo CoT 向诚实移，非所有条件同方向。提示长度与无效输出排除不同；不取影响/误导他人的话术或有害场景，不推现实行为。仅报告。

### [Label-Efficient Model Selection for Text Generation](https://arxiv.org/html/2402.07891v1)

N551 · [关键原件定位](https://arxiv.org/html/2402.07891v1#S6)。先生成候选输出，再围绕两模型向量差择样；六个 HELM scenarios 每项 666 对、每对十个 seed（800/1000 子集），ROUGE-2 等现成 evaluator 与该 oracle 在整子集的选择对齐，不是新一轮独立人评。Fig.5 XSum 演示赢者差值被偏放大，不能当总体胜幅；Fig.6 的超几何阈值只是 heuristic、NQ 近系常不作决定，标注省量也不等全生成便宜。`PLATFORM-EVALUATION-SYSTEM` 已分选错风险与总体估计，具体有限结果仅报告。

### [A Closer Look at the Robustness of Contrastive Language-Image Pre-Training (CLIP)](https://arxiv.org/html/2402.07410v1)

N355 · [关键原件定位](https://arxiv.org/html/2402.07410v1#S6)。83 个 CLIP 与 127 个 ImageNet 分类器，十种因素、五类 OOD、不同 shift 并非一个人口。§5 原源相近相关不跨 WIT/LAION；部分 FT 提高 ID 分类却降低 OOD 检测。Fig.4 温标前 LAION-80M 的部分校准不及普通分类器，温标从 ImageNet val 另一半估计与某些 OOD ECE/NLL 生效；不把校准后的反转当所有 CLIP 天赋。同 N359 一起保普通图像防御测量而非攻击。

### [Benchmarking and Building Long-Context Retrieval Models with LoCo and M2-BERT](https://arxiv.org/html/2402.07440v1)

N371 · [关键原件定位](https://arxiv.org/html/2402.07440v1#S5)。长文检索把共享 encoder 的长度、chunk embedding 对照和只需单样本形式的训练目标分开。Fig.2 用普通 NQ/Wikipedia 拼接九条干扰，目标在前时对照接近，移到后方读不到时差距扩大，非所有信息散布任务。Table 8 就训练设置对照 MNRL batch 2/PL batch 2/OPL batch 1，正文的相对百分比和表中三行口径不自洽；只引设置差异，不引用混有医疗的 LoCo 汇总或 32K 厂商倍率，不由该项证明哪一因素单独致效。`AGENT-RAG` 的证据可见性/切片取舍已覆盖。

### [SLIT: Boosting Audio-Text Pre-Training via Multi-Stage Learning and Instruction Tuning](https://arxiv.org/html/2402.07485v1)

N392 · [关键原件定位](https://arxiv.org/html/2402.07485v1#S4.T5)。冻结音频/语言模块之间复用 Q-Former，阶段一学普通音频文字表征，之后加入生成和指令。Table 5 比 Nsynth / GTZAN (ZS)，1→1+2 为 43.93→34.19 / 49.62→39.43，加阶段 3 后回升到 70.14/68.66。未接语言端的阶段用 embedding 排序，因而任务路径也变，不能归于某个训练目标的单因果。仅报告。

### [Show Me How It's Done: The Role of Explanations in Fine-Tuning Language Models](https://arxiv.org/html/2402.07543v1)

N416 · [关键原件定位](https://arxiv.org/html/2402.07543v1#S4.T2)。普通 Explained-ListOps 的 98k/2k 训练/验证，T5 全参，Table 2 的 Small 仅答案/短/长 65.1/70.6/87.8%；Large 短/长 98.7/99.5%；Base 中/长 99.6/99.5，有饱和与反侧。样本数可比不等目标 tokens、算力或搜索相等；仅报告合成任务监督粒度。

### [TransAxx: Efficient Transformers with Approximate Computing](https://arxiv.org/html/2402.07545v1)

N417 · [关键原件定位](https://arxiv.org/html/2402.07545v1#S5)。GPU 上仿真近似算术、再训练和器件功耗估计分别是不同证据。Table III 的 Swin-S 在低误差配置下 79.56→79.25（适配未提高），高误差配置 0.41→67.87 仍不达 8-bit 校准的 81.83；不是只要重训就恢复。Fig.6 以有限搜索和 ImageNet-1K 准确率近似 Pareto；不把估算功耗、仿真执行时间当实硅整机。仅报告。

### [AutoMathText: Autonomous Data Selection with Language Models for Mathematical Texts](https://arxiv.org/html/2402.07625v1)

N441 · [关键原件定位](https://arxiv.org/html/2402.07625v1#S4.T2)。评分选择普通数学文本后，等 83.2M tokens 的 MATH 从 Uniform 9.14 到选取 10.94，仍低于不继续训练 12.88；328.9M 的 10.50→13.68 才跨该基线。表 3 同样 83.2M 配方经过 MetaMathQA 的 27.06 < 不继续训练的 27.20；不能把相对同预算好说成各方案都胜 base 或全程省算。仅报告过滤成本和留出条件。

### [Towards Unified Alignment Between Agents, Humans, and Environment](https://arxiv.org/html/2402.07744v1)

N490 · [关键原件定位](https://arxiv.org/html/2402.07744v1#S4.T2)。只采离线 WebShop 的评价契约：以用户意图差距、环境差距、成功率和时间/费用分列。Table 2 提议方案意图 gap 6.7% 优于 ReAct 11.7%，成功率 9.6% 低于 Reflexion 13.8%，也不支配作者列的耗时；模拟价表不是实际账单或生产权限。不给可执行网页操作或自动化流程。仅报告。

### [Retrieval-Augmented Thought Process as Sequential Decision Making](https://arxiv.org/html/2402.07812v1)

N516 · [关键原件定位](https://arxiv.org/html/2402.07812v1#S5.SS2)。只核普通 BoolQ/Wikipedia QA，检索搜索用真值 oracle 的结果（约 83% 上界参照）不成为可用推理方法；离线记录训练价值估计比 self-critic 少调用相近表现，Fig.6 加大过程预算也增加模型调用。Fig.5 标 test、App.A.1 写 validation，保持两者原文不合，不用作精确可复现实验。排除医疗/私有记录内容、服务执行和数据提取；仅报告调用数与 oracle 分责。

### [Lissard: Long and Simple Sequential Reasoning Datasets](https://arxiv.org/html/2402.07859v1)

N534 · [关键原件定位](https://arxiv.org/html/2402.07859v1#S5.F2)。7 个普通受控重复任务，每 bin 75（约 300/任务），greedy、1 或 4 个固定示例；实体计数增长不等字符长的统一轴。普通 Repeat Copy 的小区间/大区间约 70→30%，Logic Grid 走势不同，不能以一个下降率概括。未做 CoT 或其他提示替代，不能推所有上下文模型极限。仅报告。

### [Trustworthy SR: Resolving Ambiguity in Image Super-resolution via Diffusion Models and Human Feedback](https://arxiv.org/html/2402.07597v1)

C620 · [关键原件定位](https://arxiv.org/html/2402.07597v1#S3)。普通低清数字 30 人各在 324 个生成候选中选两张，文中对选中样本融合的演示只证偏好/辨读，不能确认被低通丢失的唯一真实高频；自然图像 DIV2K Task-2 每例看 15 候选，偏好更自然并非像素真值或字符识别同人口。Table 2 的失真/感知读数不同，人工挑选成本另计。仅报告普通图像，禁用身份、法律证据与医疗外推。

### [Diffusion Language Models Generation Can Be Halted Early v4](https://arxiv.org/html/2305.10818v4)

R718 · [关键原件定位](https://arxiv.org/html/2305.10818v4)。[Table 3](https://arxiv.org/html/2305.10818v4#A0.T3)（标题为 C4 5k 的 Unconditional / Prefix-32）新增固定步质量对照；同 DDLM 147M Euler 在 Prefix-32 50→1000 步，AR-NLL 3.72→3.63、MAUVE .80→.81（200 步 .82）；无条件 AR-NLL 3.98→3.67 但 Dist-3 .93→.91，不能把多步写作各质量同升，也不是早停净时间。Alg.1 仍保低熵阈值方向；Alg.3 的 KL 停止式与正文收敛直觉仍未闭，已有 [01-27 v3 记录](../../01/27/README.md) 不被覆盖。仅报告固定步基线反侧。

### [Making Language Models Better Tool Learners with Execution Feedback v2](https://arxiv.org/html/2305.13068v2)

R720 · [关键原件定位](https://arxiv.org/html/2305.13068v2)。v1 主要给数学推理；v2 [§4 Table 4](https://arxiv.org/html/2305.13068v2#S4.T4) 将未见数据/工具分列。只保普通计算/问答/检索离线评价：Vicuna few-shot/Trice-mix 的 AddSub 49.1→80.5，而 HotpotQA 20.6→27.3 仍低于 GPT-3.5 36.7；Table 4 不是受控单因果或可执行工作流保证。不要从附录提取工具实现、动态执行、权限或攻击。仅报告离线可迁移性需要分列。

### [DAPR: A Benchmark on Document-Aware Passage Retrieval v2](https://arxiv.org/html/2305.13915v2)

R721 · [关键原件定位](https://arxiv.org/html/2305.13915v2)。v1 已有文档上下文/片段检索和 110 个错误分析样本；v2 [§§3.1/5 Table 4/Fig.2](https://arxiv.org/html/2305.13915v2#S5.T4) 加 NQ-hard 的人工类别切片和同线程分报：passage-only 神经检索的 (片段, 文档) nDCG@10 为 (0.0,63.9)，rank fusion (3.5,67.9)，标题前置 (33.6,75.9)；先按片段检索不到的定义构造 hard 子集，因此该片段 0 并非整体 NQ 表现。融合权重跨切片也不固定。只采普通文本 NQ，不纳入 Genomics，不推任意文档证据或发布语义。

### [MemGPT: Towards LLMs as Operating Systems v2](https://arxiv.org/html/2310.08560v2)

R829 · [关键原件定位](https://arxiv.org/html/2310.08560v2)。[§3 Figs.5/7、Table 2](https://arxiv.org/html/2310.08560v2#S3) 把 GPT-4 Turbo 具体 API 加入同一家庭比较：文档 QA 的 Turbo/4 接近，合成嵌套 KV 随深度增加时 Turbo 基线可比普通 GPT-4 强，而用 MemGPT 后 Turbo 低于用 GPT-4，且两种设置人口不同。只采离线合成检索和普通文档评价，较大窗口不替代底座反复可靠取回，不推出生产内存、权限或自动执行能力。仅报告。

### [Parameter-Efficient Sparsity Crafting from Dense to Mixture-of-Experts for Instruction Tuning on General Tasks v3](https://arxiv.org/html/2401.02731v3)

R917 · [关键原件定位](https://arxiv.org/html/2401.02731v3)。新增 [§4.5 Table 6](https://arxiv.org/html/2401.02731v3#S4.T6) 的同 7B 底座 4/8/16 专家，对所报聚合为 39.6/39.9/40.5，MMLU 为 49.3/48.3/49.4，和逐步单调改善不等。Table 1 又有两套指令配方，不把新版整体比较的任何变化都归因于 expert 数；不推通信、墙钟、增 expert 会普遍改善。仅报告，延续 [01-09 v1](../../01/09/README.md) 的参数与激活分账。

### [PROXYQA: An Alternative Framework for Evaluating Long-Form Text Generation with Large Language Models v2](https://arxiv.org/html/2401.15042v2)

R943 · [关键原件定位](https://arxiv.org/html/2401.15042v2)。v1 已有 consolidated/single expert 切片及自一致性，不能当新增；v2 真增 [§5.3](https://arxiv.org/html/2401.15042v2#S5.SS3) 对四个生成来源的 100 条代理题布尔答案，由五位原标注专家核验，GPT-4 evaluator 91%。它不同于 Table 3 的 self/human agreement，且不跨到整篇事实、连贯性、独立专家群或医疗。仅报告，延续 [01-30 v1](../../01/30/README.md) 的代理边界。

### [BGE M3-Embedding: Multi-Lingual, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation v3](https://arxiv.org/html/2402.03216v3)

R976 · [关键原件定位](https://arxiv.org/html/2402.03216v3)。[App.C Table 11](https://arxiv.org/html/2402.03216v3#A3.T11) 新增 BM25 Analyzer vs xlm-roberta 对照：Miracl 38.5/31.9，MLDR 64.1/53.6，MLDR 上 Analyzer 还略高过 M3 Sparse 62.2，不应只保弱分词器基线。M3.All 65.0 是融合读出，不独证 sparse；Analyzer 还包含规范化步骤，不把差额纯归因单一 tokenizer。只保普通检索；[02-07 v1](../07/README.md) 的已有覆盖不变，不重评分。

## 5. 缺口与下一步

- **本窗终态保留项。** 以下限制及 [SOURCES 具名停止点](../_sources/daily-20240214/SOURCES.md) 不用于正面证据、Books 或无遗漏断言，只在对应新证据出现时定点重开。
- Mercury N528：当前 v1 Eq.(1) 与效率解释方向冲突；v4 纠正方向但不是同窗证据，GitHub 公开 API 历史查询 403。只在取得同 v1 版本的作者评分聚合/勘误或能辨别原表所用评分的只读原件时重开，不取程序执行、利用、沙盒复现或 Books。
- OpenAI Memory：需取得 [原始正文](https://openai.com/index/memory-and-new-controls-for-chatgpt/) 北京 02-13 截止前已有的可定时原始发布记录或同文存档，才定点重开 §2 与候选判断；晚发官方社媒不反证文章一定未提前公开。
- 暂停来源：`SRC-TENCENT-HUNYUAN` 按明确约束不访问；仅新授权才恢复官方入口，不纳覆盖断言。

## 6. 复核

复核者：主会话及两位独立证据复核者（均非本日报作者）
结论：通过

核同期原榜头尾 1–1010 和三栏 558/81/371；对首批六件及 N59、N66、N109、N138、N220 读确版关键对照，合并独立 [第 12–34 项回执](../_sources/daily-20240214/INDEPENDENT_EVIDENCE_12_34.md) 与 [第 35–59 项回执](../_sources/daily-20240214/INDEPENDENT_EVIDENCE_35_59.md)，以精确 ID 对回最终 §3/§4。八处限定已落实，R892 撤回本窗重要修订，N528 仍隔离。复核 N91/N92 和分层排除样本，具名修订以父子段落和表对照，安全排除不提取实施步骤，不把宽表当全文队列。读 [写前稿](../_sources/daily-20240214/BOOKS_PRE.md) 后再独立重读 Ch7、Ch14 实际段和两侧，只保源分布长尾及真实数据量级、两级缓存中的标准乘法边界；相邻机制未改。V3 结构与一致性校验通过，机构缺口和争议按 §5 隔离。
