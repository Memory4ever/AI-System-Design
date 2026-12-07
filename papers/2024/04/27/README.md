# Daily Research — 2024-04-27

**规范：** V3
**窗口：** 2024-04-26 ～ 2024-04-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:32:16+08:00

## 1. 结论

本窗的三个关键边界：LayerSkip 用同一次浅层计算兼顾提案和验证的前半段，但验证权仍属于训练后的全深模型；Andes 说明按用户可消费进度分配算力与优化平均出词速度不是一回事；GraphRAG v1 新增的是全语料问答的对照证据，不是图＋社区摘要架构的首发，覆盖性与直接性也不是同一个目标。Anthropic 的 SAE 更新给出小模型下代理损失的尺度实验，不能直接代替特征的因果证据。

arXiv 原始列表含 387 条 New、44 条 Cross、194 条 Replacement；625 是宽板面条目数，不是逐条全文审阅或有效贡献数。按项目主题完成题目筛选、疑似项完整题摘和必要修订差额检查；30 个独立家族完成证据审阅，其中 11 深入、19 标准。6 个 Replacement 与 GraphRAG 的跨渠道实质证据增补均不重复评分。Books 整合 1、已有覆盖 7、仅报告 22。[发现记录](../_sources/daily-20240427/DISCOVERY.md)保留入口、反例、停止范围和排除理由；未覆盖的历史档案见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 查北京时间 4/24～29，另核 Apr 26 [Forum 记录](https://forum.openai.com/public/videos/practices-for-governing-agentic-systems-2024)所讨论的[原项目](https://openai.com/index/practices-for-governing-agentic-ai-systems/)；活动不是新的技术文档 | 已检查 | RSS 是当前可见档案，不用活动日替换文档日期 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 对同日公告定点核验：[正式公告](https://www.anthropic.com/research/circuits-updates-april-2024)结构化日期为 4/26，进入作者全文的相关段 | 已检查 | 公告和作者文档归一，不将 CMS 午夜当实际发布分钟 |
| SRC-GOOGLE-AI | [Research 2024-04](https://research.google/blog/2024/04/) 查到旧端 4/23；[DeepMind Blog 第 8 页](https://deepmind.google/blog/?page=8)与第 9 页交接的 4 月条目及具名原文 | 已检查 | 机构目录是可见边界；arXiv 的作者论文另按论文事件处理 |
| SRC-META-AI | [Meta AI Blog 的 2024 年归档页](https://ai.meta.com/blog/?page=8)检查 4/26 前后及 4/25 Llama 3 公告；LayerSkip 的首版日期用 arXiv 榜单闭合 | 已检查 | 不用随后 ACL 出版或现有 GitHub 页面回填 v1 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/) 的第 7–8 页交接，核 4/25 的 [Qwen1.5-110B](https://qwenlm.github.io/blog/qwen1.5-110b/) 和相邻发布日期 | 已检查 | 4/25 官网公开日不移至本窗 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/) 与 [官方 GitHub](https://github.com/deepseek-ai)；精确自然日的公开仓库创建搜索及 2024 年近邻论文入口核对 | 受阻 | 未找到可覆盖原日的官方完整历史研究目录；仓库创建只是补证 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 可见最早 2024-05-29；[官方 GitHub](https://github.com/MoonshotAI) 精确日仓库创建搜索 | 受阻 | 缺 4/26 历史公开研究目录 |
| SRC-TENCENT-HUNYUAN | 按本批暂停，不打开机构及替代入口；不将 arXiv 作者论文当成机构扫描 | 受阻 | 本窗不恢复该来源 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 [GitHub](https://github.com/zai-org) 精确日创建搜索，只核可见历史与具名材料 | 受阻 | 未能覆盖当日研究发布和旧组织的历史版本 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)与 [Research](https://seed.bytedance.com/en/research) 的 2024 年分页回执：论文 47/52、博客 2/31，终页均无更多，日界近邻未见该窗 | 受阻 | 目录计数和有效回执不一致，不作零新增断言；不把 SEED-Bench 计作该机构命中 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 只核可见 2024 年入口与日界线索 | 受阻 | 当日机构研究归档未恢复 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[官方 GitHub](https://github.com/XiaomiMiMo)及[小米投资者材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核实 MiMo 2025 年 4 月才发布 | 不适用 | 不引入晚于窗口的产品 |
| SRC-MINIMAX | [研究 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)和 [GitHub](https://github.com/MiniMax-AI) 精确日创建搜索 | 受阻 | 可见范围不是 2024-04-26 的历史完整档案 |
| SRC-ARXIV | [首版历史榜单](https://web.archive.org/web/20240426024426id_/https://arxiv.org/list/cs/new)；主四分类和补检四组各按主题，New/Cross 同 ID 去重，Replacement 只核具体差额与风险信号；详见[发现记录](../_sources/daily-20240427/DISCOVERY.md) | 已检查 | 625 条为清单原始统计；没有使用 Catchup、没有按全文队列遍历 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/) | 由 GraphRAG v1 触发；核对 2 月原始架构公告、精确首版的新评测以及之后开源的事件边界 | 已检查 | 只认正文新证据，不重新收录原架构 |
| 表外：[Swallow 课题组](https://swallow-llm.github.io/swallow-llama.en.html) | 由窗口的开放模型线索定点查 4/26 模型卡/日志，并查 [Mistral 系列说明](https://swallow-llm.github.io/swallow-mistral.en.html) | 已检查 | 可核版本不自动构成新机制，未扩展至历史所有开放模型 |
| 表外：[TheWebConf](https://www.youtube.com/watch?v=npOmsVSgqio) | 仅按 OmniSearchSage 标题与 [ACM DOI](https://doi.org/10.1145/3589335.3648309)、[作者原件镜像](https://zenodo.org/records/10807698)交叉核实更早公开信号 | 已检查 | 不以 arXiv 收录日替代已有机制的较早公开 |
| 表外：[OpenGVLab](https://github.com/OpenGVLab/InternVL#news) | 由 InternVL 1.5 首版论文触发，核模型与视觉 encoder 的早期发布日志，仅评价论文的额外证据 | 已检查 | 不将模型权重和报告都当 4/26 首发 |

本窗未发现其他按需来源的独立到期事件；只做具名原件定位，不遍历周度或暂停来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Circuits Updates — April 2024](https://transformer-circuits.pub/2024/april-update/index.html) | 2024-04-26 | SAE 字典大小–训练步数等损失曲线与扰动对照分开；2+2+2=6 | 标准完成 | 仅报告：实验结论依赖训练配方与小模型 |
| [Layer Skip: Enabling Early Exit Inference and Self-Speculative Decoding](https://arxiv.org/html/2404.16710v1) | 2024-04-26 | 同头多深度训练，提案浅层计算交接给剩余深层验证；3+2+2=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 Drafter 的演进](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/html/2404.16130v1) | 2024-04-26 | 重要修订（同家族证据增补）：首次可复查全局问答对照，比较覆盖、直接性和读入预算；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 层级导航](../../../../books/part-07-agent/76-rag.md#层级导航扩大的是可读范围不是单个命中的证据权威) |
| [Andes: Defining and Enhancing Quality-of-Experience in LLM-Based Text Streaming Services](https://arxiv.org/html/2404.16283v1) | 2024-04-26 | 将消费者交付曲线和单位资源的边际体验联到调度；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 目标函数](../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐) |
| [zkLLM: Zero Knowledge Proofs for Large Language Models](https://arxiv.org/html/2404.16109v1) | 2024-04-26 | 将非算术查表及量化 Attention 纳入模型推理的可验证关系；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 内容来源证据](../../../../books/part-06-ai-infrastructure/72-security.md#内容来源证据声明统计与归属分别负责) |
| [Online Personalizing White-box LLMs Generation with Neural Bandits](https://arxiv.org/html/2404.16115v1) | 2024-04-26 | 按请求反馈选择个性化可调用策略而不在线改主干；2+1+2=5 | 标准完成 | 仅报告：离线代理不足以确认在线闭环 |
| [FairDeDup: Detecting and Mitigating Vision-Language Fairness Disparities in Semantic Dataset Deduplication](https://arxiv.org/html/2404.16123v1) | 2024-04-26 | 对照语义去重代表样本选择如何改变群体学习信号；2+2+2=6 | 标准完成 | 仅报告：分布和子组定义受 encoder 与数据限制 |
| [The Feasibility of Implementing Large-Scale Transformers on Multi-FPGA Platforms](https://arxiv.org/html/2404.16158v1) | 2024-04-26 | 把分级 FPGA 图拓扑和应用集体操作放在同一部署成本分解；2+1+2=5 | 标准完成 | 仅报告：BERT 映射和设备约束不是通用扩展上限 |
| [Towards a Holistic Evaluation of LLMs on Factual Knowledge Recall](https://arxiv.org/html/2404.16164v1) | 2024-04-26 | 反事实示例分辨参数记忆与上下文服从，按知识人气和类型诊断；2+1+2=5 | 标准完成 | 仅报告：闭卷事实任务的受限对照 |
| [Can Increasing the Hit Ratio Hurt Cache Throughput?](https://arxiv.org/html/2404.16219v1) | 2024-04-26 | 命中路径自己的串行更新可让更高命中率牺牲吞吐；2+2+2=6 | 标准完成 | 仅报告：磁盘型缓存的性能反例，不迁移数值到 KV |
| [NeRF-XL: Scaling NeRFs with Multiple GPUs](https://arxiv.org/html/2404.16221v1) | 2024-04-26 | 比较同一个渲染损失跨空间分块与独立训练后拼接；2+2+2=6 | 标准完成 | 仅报告：渲染内部选择，不是任意场景可扩展保证 |
| [SECO: Secure Inference With Model Splitting Across Multi-Server Hierarchy](https://arxiv.org/html/2404.16232v1) | 2024-04-26 | 分层同态密钥参与方随网络切分变化；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 明文边界](../../../../books/part-06-ai-infrastructure/72-security.md#隐私不是一个开关而是明文边界的重新分配) |
| [Investigating the prompt leakage effect and black-box defenses for multi-turn LLM interactions](https://arxiv.org/html/2404.16251v1) | 2024-04-26 | 单轮泄漏监测不能替代多轮会话的跨轮复核；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 RAG 与 Memory](../../../../books/part-06-ai-infrastructure/72-security.md#rag-与-memory-的成员隐私沿真实读出路径计量) |
| [TI2V-Zero: Zero-Shot Image Conditioning for Text-to-Video Diffusion Models](https://arxiv.org/html/2404.16306v1) | 2024-04-26 | 已训练视频扩散用起始图像反演条件做零样本转移；2+1+2=5 | 标准完成 | 仅报告：按帧复用不等于长程运动一致 |
| [List Items One by One: A New Data Source and Learning Paradigm for Multimodal LLMs](https://arxiv.org/html/2404.16375v1) | 2024-04-26 | 标记枚举数据是独立的可评测能力输入，不能从原 LLaVA 提示假设涌现；2+1+2=5 | 标准完成 | 仅报告：所测训练任务与基准范围内 |
| [Instruction Matters, a Simple yet Effective Task Selection Approach in Instruction Tuning for Specific Tasks](https://arxiv.org/html/2404.16418v1) | 2024-04-26 | 任务定义选择与样本相似选择在迁移时可给不同排序；2+1+2=5 | 标准完成 | 仅报告：需可用任务说明和已知训练池 |
| [Understanding Privacy Risks of Embeddings Induced by Large Language Models](https://arxiv.org/html/2404.16587v1) | 2024-04-26 | 从原文移除不等于 embedding 解除隐私约束；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 RAG 与 Memory](../../../../books/part-06-ai-infrastructure/72-security.md#rag-与-memory-的成员隐私沿真实读出路径计量) |
| [Implementing and Optimizing the Scaled Dot-Product Attention on Streaming Dataflow](https://arxiv.org/html/2404.16629v1) | 2024-04-26 | 在线归一化改变专用数据流的长 FIFO 驻留与同步；2+2+2=6 | 标准完成 | 仅报告：抽象流加速器的映射约束 |
| [Tele-FLM Technical Report](https://arxiv.org/html/2404.16645v1) | 2024-04-26 | 给出小规模调参迁移到 52B/2T 的特定训练配方与 bits-per-byte 度量；2+2+2=6 | 标准完成 | 仅报告：未控制全部训练配方，不把单次训练当通用规模定律 |
| [SEED-Bench-2-Plus: Benchmarking Multimodal Large Language Models with Text-Rich Visual Comprehension](https://arxiv.org/html/2404.16790v1) | 2024-04-26 | 图表、地图和网页的文本可读性不消除结构判断误差；2+1+2=5 | 标准完成 | 仅报告：多选、分类型题的定向视觉评价 |
| [Make Your LLM Fully Utilize the Context](https://arxiv.org/html/2404.16811v1) | 2024-04-26 | 多位置及多来源训练/测试把上下文有效性与最大窗口分开；2+2+2=6 | 标准完成 | 仅报告：合成检索与指定模型的实验设计 |
| [ESG: Pipeline-Conscious Efficient Scheduling of DNN Workflows on Serverless Platforms with Shareable GPUs](https://arxiv.org/html/2404.16812v1) | 2024-04-26 | 在可共享 GPU 上把 DAG 路径和函数级并发配置联立；2+2+2=6 | 标准完成 | 仅报告：所测 serverless DAG，非自回归调度结论 |
| [IndicGenBench: A Multilingual Benchmark to Evaluate Generation Capabilities of LLMs on Indic Languages](https://arxiv.org/html/2404.16816v1) | 2024-04-26 | 把语言资源量、示例语言和生成任务拆开以暴露评测盲点；2+1+2=5 | 标准完成 | 仅报告：所测任务与语言的评测协议证据 |
| [How Far Are We to GPT-4V? Closing the Gap to Commercial Multimodal Models with Open-Source Suites](https://arxiv.org/html/2404.16821v1) | 2024-04-26 | InternVL 1.5 论文补同模型的图块数量/任务表现曲线，显示提高分辨率并非单调改善；2+2+2=6 | 标准完成 | 仅报告：保留该模型和所测任务的对照，不重复计算权重/架构发布 |
| [A Generative Framework for Low-Cost Result Validation of Machine Learning-as-a-Service Inference](https://arxiv.org/html/2304.00083v4) | 2024-04-26 | 重要修订，榜单 Replacement v3→v4 的检测结果在条件分类上实质变化；不重复评分 | 深入完成 | 仅报告：统计验证器结果版本绑定，不是完整性证书 |
| [Discffusion: Discriminative Diffusion Models as Few-shot Vision and Language Learners](https://arxiv.org/html/2305.10722v3) | 2024-04-26 | 重要修订，榜单 Replacement v2→v3 增补注意力读数、分辨率和时间/步数对照；不重复评分 | 深入完成 | 仅报告：详细化此方法的少样本运行边界 |
| [Large Language Models can Learn Rules](https://arxiv.org/html/2310.07064v2) | 2024-04-26 | 重要修订，榜单 Replacement v1→v2 新增符号规则到文本任务迁移及随机规则对照；不重复评分 | 深入完成 | 仅报告：由规则与模型适配共同支持、非无条件归纳 |
| [Eyes Wide Shut? Exploring the Visual Shortcomings of Multimodal LLMs](https://arxiv.org/html/2401.06209v2) | 2024-04-26 | 重要修订，榜单 Replacement v1→v2 增加不同视觉 encoder 与任务的附录对照；不重复评分 | 深入完成 | 仅报告：扩大混合视觉特征的反例覆盖，不改知识分层 |
| [Benchmarking LLMs via Uncertainty Quantification](https://arxiv.org/html/2401.12794v2) | 2024-04-26 | 重要修订，榜单 Replacement v1→v2 增加模型和采样/校准协议比较；不重复评分 | 深入完成 | 仅报告：所测校准群体，不能外推条件覆盖 |
| [Can Mamba Learn How to Learn? A Comparative Study on In-Context Learning Tasks](https://arxiv.org/html/2402.04248v2) | 2024-04-26 | 重要修订，榜单 Replacement v1→v2 用向量 MQAR 增补关联信息容量对照；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |

## 4. 证据与知识整合

### [Circuits Updates — April 2024](https://transformer-circuits.pub/2024/april-update/index.html)

作者原文 *Scaling Laws for Dictionary Learning*：四层 Transformer 的第三层之后取 residual stream，固定优化协议扫 SAE 字典宽度与训练步数。在同一代理目标（主实验为 MSE + 5 × L1）下，最优配比随计算预算变化，有限实验区间内近似幂律；更换系数、层或模型后不能直接比较损失。另一个 *How Strongly …* 实验比较真实特征的移除／放大与两种等幅随机对照，改变量对下游损失确实不同。小模型局部扰动与“更可解释”、因果图完整或跨模型规则是独立命题；配方更新未逐项消融，报告不宣称各变化均必要。

### [Layer Skip: Enabling Early Exit Inference and Self-Speculative Decoding](https://arxiv.org/html/2404.16710v1)

v1 §4.1–4.3、图 5–7：训练时逐深度增加 layer dropout，多个退出位置用同一个 LM head 和 early-exit CE；没有为每层另配 LM head。图 6 是单独早退，允许质量差异；图 7 是自投机：浅层串行产生草稿，保留共用 KV 与切分点出口状态（作者称 exit query cache），其余深层用一次前向验证块。附录 A.4 的算法在首个不匹配处输出 verifier 的 token，只继续已认可前缀并整理投机 cache。§5–6 比较全深 AR、直接早退和自投机；出口深度和草稿长按模型/任务影响接受率和耗时；§8 明示要再训练或从头采用其方案。不能从作者所测任务的 greedy 结果推出旧 checkpoint 不变、任意采样/运行时逐位一致，或普遍时延提升。

已整合到 [Ch48 Drafter 的演进](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)，以已有 VLM 冻结主干＋小 imitation 网络与末层薄层读取深 KV 的分支为相邻对照，新增的是同训练 checkpoint 的浅前向续算合同。共享写入后由非书稿作者以 v1 §4.3、图 6–7、附录 A.4 对实际落盘段及相邻段复核；正确保留重训和 greedy 限制、共享算力/缓存与目标验证责任之别。无代码复现。

### [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/html/2404.16130v1)

[Microsoft Research 2 月公告](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)已公开 LLM 建图、层级分群/社区摘要和全局查询的主线；本窗计入 v1 §3 图 4、表 1–3 的两套语料（新闻和播客）评价，不重算架构首发。图摘要能覆盖多个主题；不同社区层和文本摘要路径在读入 token、评价的覆盖性/多样性、直接性间取舍，论文中的全局题来自模型生成，胜负是模型成对评判，不是真值，也无点式局部查询无条件优势。需计索引抽取、摘要及维护成本；[Ch76 层级导航](../../../../books/part-07-agent/76-rag.md#层级导航扩大的是可读范围不是单个命中的证据权威)已拆开阅读覆盖和事实支持。

### [Andes: Defining and Enhancing Quality-of-Experience in LLM-Based Text Streaming Services](https://arxiv.org/html/2404.16283v1)

v1 §2–4、图 3–5：用户有首 token 期望及可消费速度；缓冲已生成 token 在消费前可掩蔽短暂停顿，故突发发出更多 token 不必然增加当前体验。曲线对比期望和实际生效进度，使用累积面积而非只用均值 TPOT；调度在各候选请求上估计边际 QoE 再按资源归一并决定保留/抢占。§6 的轨迹和开源服务对照支持所测负载下该目标不同于仅最大化吞吐或 TTFT；读取速度/首 token 期望是输入假设，暂停与 KV 恢复同样付费。不能据代理 QoE 保证实际满意率或用其抹掉尾部 SLO。[Ch56 目标函数](../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐)已有进度包络、可消费速度及最大迟到与累计迟到的合同。

### [zkLLM: Zero Knowledge Proofs for Large Language Models](https://arxiv.org/html/2404.16109v1)

v1 §§4–7 把离散非算术运算放到可验证查表，把 Attention 数值约束绑定到量化计算关系和承诺；承诺认证的是指定关系，不是模型牌号的全部行为、浮点推理等价、答案正确性或部署保密。§8 表 1 对 OPT/LLaMA-2 测量证明器和验证器的不同开销，图 4 中 OOM 项的估计不作实测；生成每一步、请求流水线和多租户资源不能只看一次验证耗时。[Ch72 内容来源证据](../../../../books/part-06-ai-infrastructure/72-security.md#内容来源证据声明统计与归属分别负责)已有计算证明、声明与运行时身份/行为的职责区分。

### [Online Personalizing White-box LLMs Generation with Neural Bandits](https://arxiv.org/html/2404.16115v1)

v1 §2 图 2 把原模型与请求侧个性化策略分开；反馈用来在不同候选生成策略间更新神经 contextual bandit，不重训主干。§3 表 1、图 3–4 对照 NeuralUCB、NeuralTS 与随机，在 LaMP 子任务以自动指标及模型偏好近似反馈。处置只保“在线学习可在策略层”的分支；隐私、探索开销、非平稳用户人群及真实线上质量未验证。

### [FairDeDup: Detecting and Mitigating Vision-Language Fairness Disparities in Semantic Dataset Deduplication](https://arxiv.org/html/2404.16123v1)

v1 §3 图 2–4 根据嵌入簇与概念原型改变每个近重复集合保留的样本，从而把去重率和子组信号分开。§§4–6 表 1–4 同看训练后的 CLIP 任务、FACET 差距、FairFace 偏斜与保留量；总体指标可相近，子组仍受代表项规则影响。原型、标注、embedding 与去重强度定义可见的群体；不是通用公平承诺，不能把保留比例当结果。

### [The Feasibility of Implementing Large-Scale Transformers on Multi-FPGA Platforms](https://arxiv.org/html/2404.16158v1)

v1 §§4–6 图 4–7 将多级 FPGA cluster、GMI 消息操作和中间缓冲映射到 BERT 部署，显式区分跨 cluster 传输、设备内流水与逻辑资源；后续成本对照说明能否布下权重与能否对齐流水并非同一可行性问题。GMI 支持若干集体模式，但扩展场景的映射/估计不是生产设备的测量；不向 GPU 集群或 decoder 请求外推。

### [Towards a Holistic Evaluation of LLMs on Factual Knowledge Recall](https://arxiv.org/html/2404.16164v1)

v1 §§2–4 Premium2k 和图 1–7：固定题池后分别按事实人气、关系与答案类型看 exact match，再换反事实 few-shot 示例区分已知事实召回与上下文模式。反事实设置可压低某些模型的准确率，但并不证明参数记忆被移除；分层频次、别名和 exact match 本身也影响结论。

### [Can Increasing the Hit Ratio Hurt Cache Throughput?](https://arxiv.org/html/2404.16219v1)

v1 §§1–4 图 1–2 与表 1 对照命中率、磁盘延迟和并行度；命中请求在 LRU 类策略本身可能触发共享元数据变动，并发下该写路径会成为瓶颈，故存在命中更高而吞吐更低的区域。须在目标读写比与并行度下测锁、更新和完整服务代价；不是说所有缓存应减少命中，更不把该磁盘配置的数字搬到 GPU KV。

### [NeRF-XL: Scaling NeRFs with Multiple GPUs](https://arxiv.org/html/2404.16221v1)

v1 §§3–5 图 2–6：独立训各子场景再 blend 要协调交界与相机优化；联合方法让分块仍属各 GPU，却把同一光线的贡献连到同一个渲染损失。跨分块的联合渲染和通信是成本的一部分，实拍数据的视图一致性不是任何场景、任意 GPU 数的扩展保证；该结果留在 3D 表示/训练范围。

### [SECO: Secure Inference With Model Splitting Across Multi-Server Hierarchy](https://arxiv.org/html/2404.16232v1)

v1 §§IV–VI 图 1–5 区分客户端、附近节点和私有后段节点，将不同阶段绑定到不同参与方/共同解密责任，并与两方 DELPHI 在 ResNet 工作负载比通信和执行时间。切分不是“接入边缘即无明文”；保密结论依赖论文的参与方、合谋与协议假设，不覆盖元数据、侧信道或部署所有泄漏。[Ch72 明文边界](../../../../books/part-06-ai-infrastructure/72-security.md#隐私不是一个开关而是明文边界的重新分配)已有按角色与明文/密钥域拆解的合同。

### [Investigating the prompt leakage effect and black-box defenses for multi-turn LLM interactions](https://arxiv.org/html/2404.16251v1)

v1 §§5–6 表 2、6 将多轮泄漏评估与黑盒防护对照分开，评分器的判定方式改变检出，受测过滤配置与模型间也非同一结果。仅采用防守判断：把多轮会话当评价单位，权限/密钥边界不能由输出过滤代理；同时测漏拦及合法业务误拦，不复述攻击方法。[Ch72 RAG 与 Memory](../../../../books/part-06-ai-infrastructure/72-security.md#rag-与-memory-的成员隐私沿真实读出路径计量)已有沿实际读出链的隐私约束。

### [TI2V-Zero: Zero-Shot Image Conditioning for Text-to-Video Diffusion Models](https://arxiv.org/html/2404.16306v1)

v1 §3 图 2–4 与表 1–3 用已训练 T2V 模型保留给定首帧，通过反演和调整采样的相近消融看一致性与视频生成质量；简单替换首帧的对照不足以维持相邻帧。零样本不等于无额外计算；依赖 backbone，逐帧条件传递不保证长时动力学。

### [List Items One by One: A New Data Source and Learning Paradigm for Multimodal LLMs](https://arxiv.org/html/2404.16375v1)

v1 §§3–5 图 3、表 3 在同类 LLaVA 配置上改变 tag listing 数据来源、大小与混合，独立测枚举和下游任务；比直接提示现有 LLaVA 更能读出图中有标记对象，但注意力图只是诊断，不能证明每个回答均指向正确原图。不同训练数据/模型的整体结果不自动支持任意标记风格。

### [Instruction Matters, a Simple yet Effective Task Selection Approach in Instruction Tuning for Specific Tasks](https://arxiv.org/html/2404.16418v1)

v1 §3 将任务选择输入改为指令级表示，避免逐样本高相似等同任务有用；§§4–6 表 2–5 对 P3、BIG-Bench/NIV2 和 sample-based selector 进行比较。效果取决于任务池和说明质量；教师生成说明也改变信息预算，不能断定任务级永远优于样本级。

### [Understanding Privacy Risks of Embeddings Induced by Large Language Models](https://arxiv.org/html/2404.16587v1)

v1 §2 表 2–4 与 §3 限制显示，对不同语料、encoder、受测配置，embedding 仍可能保留部分原文或敏感属性信号；不是所有向量均可等精度恢复。仅采用防守结论：持久向量作为可能敏感的派生状态，选择访问控制、保留策略和隐私回归时不把“看不见原文”当匿名化；不描述复现途径。[Ch72 RAG 与 Memory](../../../../books/part-06-ai-infrastructure/72-security.md#rag-与-memory-的成员隐私沿真实读出路径计量)已覆盖读出状态边界。

### [Implementing and Optimizing the Scaled Dot-Product Attention on Streaming Dataflow](https://arxiv.org/html/2404.16629v1)

v1 §§2–4 图 2–3 先在抽象 streaming accelerator 明示标准 SDPA 需要长期缓冲，再把归一化拆进流水，减少长 FIFO 驻留但重排规约/并行依赖。其分析是专用设备模型和图映射，不把“memory-free”读成零缓冲、零状态或 GPU kernel 的测量。

### [Tele-FLM Technical Report](https://arxiv.org/html/2404.16645v1)

v1 §§2–4 表 1–4、图 1–2 给出 52B dense 模型在 2T tokens 的预训练方案，展示小规模 μP 网格的损失/梯度比较并迁移超参。bits-per-byte 对不同 tokenizer 的文本开销提供更可比口径，但不去掉语言分布、语料或架构混杂，也没有大规模完整配方的成组对照；不能用一次成功 run 证明外推定律。

### [SEED-Bench-2-Plus: Benchmarking Multimodal Large Language Models with Text-Rich Visual Comprehension](https://arxiv.org/html/2404.16790v1)

v1 §3、表 1–3 和图 4 把富文本图表、地图和网页分题型，看读到文字后仍需布局、刻度和对象关系的题。不同类别的相对排序不是同一能力，采用多选协议的优势也不直接证明开放式输出正确。作者单位见 v1 首页，不将名称中的 SEED 算作 ByteDance 联发。

### [Make Your LLM Fully Utilize the Context](https://arxiv.org/html/2404.16811v1)

v1 §§2–4 图 3–5、表 3：In2 改变证据在较长输入的摆放及多来源组织；VaL 将检索关键词与证据的相对位置拆到三种检索型任务，再独立测原来的短任务与 RoPE 参数。测试覆盖约 32K，不等同任意长文推理；合成任务、滑窗/长程实施与数据训练各自影响适用边界，不能由更大窗口元数据签发全域上下文可用。

### [ESG: Pipeline-Conscious Efficient Scheduling of DNN Workflows on Serverless Platforms with Shareable GPUs](https://arxiv.org/html/2404.16812v1)

v1 §§3–5 图 2–4、表 2–3 将应用函数的队列、可选部署并发配置与 DAG 路径共同考虑，经 dominator 分摊子 SLO，对照不同到达图样。局部函数速度、全路径瓶颈和共享 GPU 干扰是不同约束，性能受设备和 workflow 组合影响；这个 DAG 到达实验不是 LLM 在线 token SLO。

### [IndicGenBench: A Multilingual Benchmark to Evaluate Generation Capabilities of LLMs on Indic Languages](https://arxiv.org/html/2404.16816v1)

v1 §§2–3 表 1–6，跨语摘要、翻译和 QA 等任务按低/高资源语言拆表，另改变示例数量与语言。不同训练和语言资源混杂不支持“某一种语言的模型能力先天较弱”；示例英语与本语结论需按任务读，评价并非仅某个总体分数。

### [How Far Are We to GPT-4V? Closing the Gap to Commercial Multimodal Models with Open-Source Suites](https://arxiv.org/html/2404.16821v1)

作者 [release 日志](https://github.com/OpenGVLab/InternVL/blob/main/README.md?plain=1) 记 4/18 Chat 权重、4/20 视觉 encoder；本窗只采用 v1 §§3.2–3.3、4.3 图 4、6 的对照。按宽高比分块并保全图缩略图时，增加图块在部分 OCR 题上有益，而普通视觉推理的一些曲线不增反降；模型前向要消耗更多视觉 token，不能把 4K 能读入当成所有任务都应提高预算。不同 encoder 参数量的模型比较同时换配方，不能归因为分辨率或 encoder 单因子。

### [A Generative Framework for Low-Cost Result Validation of Machine Learning-as-a-Service Inference](https://arxiv.org/html/2304.00083v4)

[v3](https://arxiv.org/html/2304.00083v3) 已有辅助模型分数、统计比较和低开销验证框架；v4 §6 表 1 的常规模型准确度主体相同，但表 2 相对 v3 表 II 的检测结果有实质变化，部分条件提高、其他条件下降；不是一次换排版或普遍改善。修订论文的对照范围内才可用这些数，缺独立复现和等条件成对消融；统计拒绝器须独立复核误报漏报与测试人群，不能替代完整性/授权位。只保防守判断，不介绍攻击过程。

### [Discffusion: Discriminative Diffusion Models as Few-shot Vision and Language Learners](https://arxiv.org/html/2305.10722v3)

[v2](https://arxiv.org/html/2305.10722v2) 已有扩散 U-Net 注意力读判别分数的方法。4/26 的 v3 图 4–6 和附录 A/B 对 head、attention 读出、分辨率以及 RefCOCOg 步数/推理时间扩展消融。只采用运行选择有可见代价一条；少样本设定、GPU 条件、读法和任务约束使首图并不等于泛化或普遍比 CLIP 更快。

### [Large Language Models can Learn Rules](https://arxiv.org/html/2310.07064v2)

[v1](https://arxiv.org/html/2310.07064v1) 已有 Hypotheses-to-Theories 的规则学习主线；v2 §3–4、表 5–6 加入符号 CLUTRR 习得规则转用文本版本和 learned vs random 对照。结果要求文本模型能使用这些规则，符号表示/规则检索、示例和模型能力未充分解耦；随机规则反证了“给任意长度规则都一样”，并不认证规则正确性。

### [Eyes Wide Shut? Exploring the Visual Shortcomings of Multimodal LLMs](https://arxiv.org/html/2401.06209v2)

[v1](https://arxiv.org/html/2401.06209v1) 已有 CLIP 与 vision-only 混合视觉特征的主设计。v2 附录表 6 更换自监督视觉 encoder，表 7 加 6 个基准与 LLaVA-1.5 对照；互补性依容量、视觉任务、特征拼接口径和训练，不由总体持平等价证明各细分视觉能力相同。保留修订证据，不重收架构。

### [Benchmarking LLMs via Uncertainty Quantification](https://arxiv.org/html/2401.12794v2)

[v1](https://arxiv.org/html/2401.12794v1) 已介绍以 conformal 方式构造预测集合。v2 表 3–5 增加模型对比与和 perplexity 的对照；还需一起看覆盖率、集合大小和正确率，过大的集合可以改善覆盖却损害可用度。交换性/分布等假设和边际覆盖的适用范围不因更宽的测试模型而放松，也不推到条件覆盖。

### [Can Mamba Learn How to Learn? A Comparative Study on In-Context Learning Tasks](https://arxiv.org/html/2402.04248v2)

[v1](https://arxiv.org/html/2402.04248v1) 已比较 gated SSM、Attention 与混合模型的一组 ICL 任务。v2 §4、表 2–3 与相关附录中的向量 MQAR 将按 ID 多重绑定的关联检索和回归类任务区分，比较模型在指定任务、训练长与宽度下的损失。有限向量输入与合成分布不测任意真实长上下文；[Ch22](../../../../books/part-02-model/22-long-context.md)已比较压缩递推状态与显式可寻址历史的不同读取能力。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- DeepSeek、Moonshot、Z.ai、Baidu、MiniMax：只恢复 §2 对应入口的 2024-04-26 官方可见档案、发布索引快照或此前未取得的带日期原始发布，届时只核该入口主题上的新增事件。当前目录、组织零仓库和相邻晚博客不能补齐；不扩大到整月。
- ByteDance Seed：记录的 2024 年三页到尾，但有 5 条论文、29 条博客的回执差额。可用同版本 API 完整拆页、官方历史索引快照或来自原站的可对账条目清单补齐；只重开本日匹配条目的日期与贡献，不把差额当 34 篇当日材料。
- 腾讯机构源暂停，OpenReview 不接入；须等待用户改变暂停条件，不因 arXiv 中同单位作者材料自动重开机构路径。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。

结论：通过

核定同窗 30 个家族的日期、唯一性、各自准入命题、证据范围和 Books；原榜回查了 New、Cross 和 Replacement 的归属，Anthropic 以作者公告日期独立定界。重点重读 LayerSkip 精确 v1 §4 和附录 A.4、GraphRAG 首版 §3 与 2 月作者公告、Andes 和现有 Ch56 的调度目标。Ch48 改动由报告作者以非书稿作者角色写后复核，明确只对训练后的全深 target 保留 greedy 提交权。防御性 6 分材料仅在改变证明关系或明文边界时触发深入，普通局部评价按标准审阅。分层抽查了世界模型论文汇编、Swallow 权重、普通领域及风险类材料和 Prompt Cache 邻版，未把抽检叫全文检查或所有机构全覆盖。V3 结构、引用和空白校验通过。
