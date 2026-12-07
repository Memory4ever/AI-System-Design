# Daily Research — 2024-08-08

**规范：** V3
**窗口：** 2024-08-07 ～ 2024-08-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:10:30+08:00

## 1. 结论

额外推理计算能否替代扩大参数，至少取决于三个量：原模型能否给出正确解、验证器能否选出来，以及一生要服务多少请求。Snell 等人在 MATH 上观察到容易题的 beam search 会因扩大搜索而掉分，更难的可解题反而可能得到较多收益；最难题的瓶颈不是再采几次。这个条件分支与生命周期同 FLOPs 比较已写入 **Ch7**，不是线上延迟或成本保证。

另一条实证警示来自多模态助手：在相同用户视频上离线预测的排名，在逐步建议、等待用户行动再重规划的条件下反转。类似地区分离线代理与实际结果，也适用于多图跨关系、知识冲突、合成偏好捷径与压缩后上下文保真度。

历史 CS 公告原榜可恢复，包含 277 条 New、32 条 Cross、225 条 Replacement（全学科原始条目，**不是**逐项待审清单）；只对约定主题及定点信号做题摘筛选。入选并完成证据审阅 34 个唯一材料家族；其中 5 个重要修订不重复评分。Books 整合 1 项，其他材料保留为受限案例或证据。未把旁路来源暂停、早稿日期或实验复现等缺口写成已核实。

## 2. 来源覆盖

查询、停止点、去重及代表性排除见[发现记录](../_sources/daily-20240808/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按 GMT 字段转北京时间，仅对照 08-06～08-08 邻界；Rakuten 合作案例按北京时间也在窗外 | 已检查 | 08-08 Card 窗外，不读其技术正文 |
| SRC-ANTHROPIC | [研究](https://www.anthropic.com/research)及[官方历史新闻条目](https://www.anthropic.com/news?subjects=alignment)到 08-01/08-08 前后记录，补精确日期主题查询 | 已检查 | 未找到本窗相应研究原件；日期索引不证未索引条目 |
| SRC-GOOGLE-AI | [Research 8 月目录](https://research.google/blog/2024/08/)及 [DeepMind publications](https://deepmind.google/research/publications/)按作者和题名；Snell、CoverBench 并入 arXiv 家族 | 已检查 | 未把研究目录重收录算作新的公开事件 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)的 Llama、SAM、模型与多模态切片，定点 Meta 共著的 03160 与 21770 | 已检查 | 未把现行官网卡片当 2024 完整目录 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 查 8 月条目；Qwen2-Math 明确为 08-08 00:00 UTC+08 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)、[发布组织](https://github.com/deepseek-ai)，查模型、cache 与 serving 的本窗事件/临界条目 | 已检查 | 目录不证明全部历史记录可回放 |
| SRC-MOONSHOT | [官方 changelog](https://platform.kimi.com/blog/posts/changelog) 07-31～08-28 段及[组织发布](https://github.com/MoonshotAI)；08-07 Cache 调价仅作查漏线索 | 已检查 | 调价的独立原始公告未保留在 changelog，同步报道不证明机制有变 |
| SRC-TENCENT-HUNYUAN | 用户暂停该来源及不可分割替代入口；本次未访问 | 受阻 | 不证历史覆盖或无命中，只按用户恢复授权定点重开 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research)、[发布](https://docs.z.ai/release-notes/new-released)，限定 2024-08-07 的 GLM / 多模态 / 推理与 Agent；目录元数据不等于首发 | 已检查 | 未恢复能证明 2024 逐日完备的版本目录 |
| SRC-BYTEDANCE-SEED | [官方 2024 论文目录](https://seed.bytedance.com/en/public_papers)英文 API 页标 0、20、40 至末页（可见 47/目录标示 52），[研究/博客](https://seed.bytedance.com/en/research)英文 0、20 到末页；同作者 LLaVA 去重 | 受阻 | 已查可见切片；英文终页仍差 5 条未映射，中文同页标未恢复补口；不声称 2024 历史完整，见 §5 |
| SRC-BAIDU-ERNIE | 对照[技术博客](https://ernie.baidu.com/blog/zh/)、[文心 API 按年更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)和[官方仓库](https://github.com/PaddlePaddle/ERNIE)的历史模型/训练事件 | 已检查 | 当前导航不是 2024 完整历史档 |
| SRC-XIAOMI-MIMO | [MiMo 官方路线](https://mimo.xiaomi.com/)与[发布组织](https://github.com/XiaomiMiMo)核对专门来源出现时间 | 不适用 | 2024-08-07 尚无该系列来源；不代表同期无小米其他工作 |
| SRC-MINIMAX | [英语博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)及按日期主题定位 abab 6.5 / 合作伙伴日，查架构发布的相邻信息 | 已检查 | 未把后来的 Agent 技术博客倒投到 2024 |
| SRC-ARXIV | [8 月 7 日 CS new 官方快照](https://web.archive.org/web/20240807013344id_/https://arxiv.org/list/cs/new)三分区一次终页；12 分类主题查询与定点原件都在本窗，按家族去重 | 已检查 | 只对约定切片负责；早稿不清家族见 §5 |
| 表外：[CoLLAs](https://lifelong-ml.cc/Conferences/2024/acceptedpapersandvideos/conf-2024-22) | 只在 03219 具名早稿线索核对组织方会议页及 PMLR，不扫描会议库 | 受阻 | 该稿的会前/会议期间精确全文公开时间未恢复，见 §5 |
| 表外：[LLaVA 作者发布](https://llava-vl.github.io/blog/2024-08-05-llava-onevision/) | 仅 03326 按作者项目、数据上传与精确 v1 比对 | 已检查 | 核心机制与 artifact 先发；不将 08-07 arXiv 重列首发 |
| 表外：[Google CoverBench 数据卡](https://huggingface.co/datasets/google/coverbench) | 定点核 03325 的 09-05 勘误；对读 v1/v2 的评价范围 | 已检查 | 没有将 v1 分数自动迁移到修订后的数据 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/html/2408.03314v1) | 2024-08-07 | 难度和部署负载共同决定搜索或修订能否替代更大基座；3 + 2 + 3 = 8 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择) |
| [Distribution-Level Memory Recall for Continual Learning: Preserving Knowledge and Avoiding Confusion](https://arxiv.org/html/2408.02695v1) | 2024-08-07 | 旧类特征非各向同性时，分布级回放与混合数量成为独立选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [MMIU: Multimodal Multi-image Understanding for Evaluating Large Vision-Language Models](https://arxiv.org/html/2408.02718v1) | 2024-08-07 | 把空间关系和跨图像关联从单图感知成绩中分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [A Framework for Fine-Tuning LLMs using Heterogeneous Feedback](https://arxiv.org/html/2408.02861v1) | 2024-08-07 | 统一监督格式和子集筛选分别改变可用数据与训练取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Body of Her: A Preliminary Study on End-to-End Humanoid Agent](https://arxiv.org/html/2408.02879v1) | 2024-08-07 | 观察与音画输出放进同一时间流，双工化引入逐帧生成约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Leveraging Inter-Chunk Interactions for Enhanced Retrieval in Large Language Model-Based Question Answering](https://arxiv.org/html/2408.02907v1) | 2024-08-07 | 从独立候选改为沿块间关系补全证据，需检验扩展范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [KOI: Accelerating Online Imitation Learning via Hybrid Key-state Guidance](https://arxiv.org/html/2408.02912v1) | 2024-08-07 | 模仿奖励区分语义里程碑和段内运动关键状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Data Checklist: On Unit-Testing Datasets with Usable Information](https://arxiv.org/html/2408.02919v1) | 2024-08-07 | 用受限输入探测偏好标签捷径，并验证调节选样对训练的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Intermediate direct preference optimization](https://arxiv.org/html/2408.02923v1) | 2024-08-07 | 偏好损失可以在中间层施加，训练监督位置与解码出口分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [A Real-Time Adaptive Multi-Stream GPU System for Online Approximate Nearest Neighborhood Search](https://arxiv.org/html/2408.02937v1) | 2024-08-07 | 在线 GPU 索引要在同一资源和新鲜度预算下编排插入及查询；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [DreamLCM: Towards High-Quality Text-to-3D Generation via Latent Consistency Model](https://arxiv.org/html/2408.02993v1) | 2024-08-07 | 替换得分蒸馏的单步引导器并区分全局几何和局部细节优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [LLMs as Probabilistic Minimally Adequate Teachers for DFA Learning](https://arxiv.org/html/2408.02999v1) | 2024-08-07 | 成员查询持续错时，分离近似教师、可靠反例和一致性修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Multitask and Multimodal Neural Tuning for Large Models](https://arxiv.org/html/2408.03001v1) | 2024-08-07 | 冻结同一主干时用任务稀疏路径调节多种输出的相互干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [Integrating Controllable Motion Skills from Demonstrations](https://arxiv.org/html/2408.03018v1) | 2024-08-07 | 语言选技能与低层动作策略解耦，需分别评估路由和切换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [Comb, Prune, Distill: Towards Unified Pruning for Vision Model Compression](https://arxiv.org/html/2408.03046v1) | 2024-08-07 | 结构化剪枝先处理跨层通道依赖，再结合蒸馏保留任务质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [Extend Model Merging from Fine-Tuned to Pre-Trained Large Language Models via Weight Disentanglement](https://arxiv.org/html/2408.03092v1) | 2024-08-07 | 同源预训练与微调分支的权重偏移尺度不一，需要验证独立融合量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [500xCompressor: Generalized Prompt Compression for Large Language Models](https://arxiv.org/html/2408.03094v1) | 2024-08-07 | 压缩槽的 embedding 与逐层 KV 具有不同信息带宽，极高压缩需校验损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [User-in-the-loop Evaluation of Multimodal LLMs for Activity Assistance](https://arxiv.org/html/2408.03160v1) | 2024-08-07 | 同一批用户视频离线预测和闭环任务中的模型排序可以反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [An Object is Worth 64x64 Pixels: Generating 3D Object via Image Diffusion](https://arxiv.org/html/2408.03178v1) | 2024-08-07 | 把 UV 图块、几何和材质映入可用二维扩散的表示，代价是缝和密度限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Making Long-Context Language Models Better Multi-Hop Reasoners](https://arxiv.org/html/2408.03246v1) | 2024-08-07 | 噪声上下文下要求每步出处，可以分别测答案与证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Unveiling Factual Recall Behaviors of Large Language Models through Knowledge Neurons](https://arxiv.org/html/2408.03247v1) | 2024-08-07 | 用成对干预检测记得两个事实与计算合成结果之间的断点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [Synthesizing Text-to-SQL Data from Weak and Strong LLMs](https://arxiv.org/html/2408.03256v1) | 2024-08-07 | 区分强模型补域、弱模型暴露错误和执行器筛选，检验正负数据分工；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [StructEval: Deepen and Broaden Large Language Model Assessment via Structured Evaluation](https://arxiv.org/html/2408.03281v1) | 2024-08-07 | 围绕同一目标设计相互关联的测试项，显露孤立题命中与能力稳定性的差别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [SARA: Singular-Value Based Adaptive Low-Rank Adaption](https://arxiv.org/html/2408.03290v1) | 2024-08-07 | 以预训练谱分配层级秩，改变定秩与受限更新基之间的比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [DopQ-ViT: Towards Distribution-Friendly and Outlier-Aware Post-Training Quantization for Vision Transformers](https://arxiv.org/html/2408.03291v1) | 2024-08-07 | 分别处理 Softmax 后概率的分布与 LayerNorm 后缩放离群；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [KaPO: Knowledge-aware Preference Optimization for Controllable Knowledge Selection in Retrieval-Augmented Language Models](https://arxiv.org/html/2408.03297v1) | 2024-08-07 | 显式对比采信冲突证据、忽略噪声和正确依从等行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [Pre-training and in-context learning IS Bayesian inference a la De Finetti](https://arxiv.org/html/2408.03307v1) | 2024-08-07 | 交换性把序列预测与潜变量后验联起来，也限定何时可用样本化不确定性；2 + 1 + 3 = 6 | 标准完成 | 仅报告：采用边界见 §4 |
| [MDT-A2G: Exploring Masked Diffusion Transformers for Co-Speech Gesture Generation](https://arxiv.org/html/2408.03312v1) | 2024-08-07 | 掩码训练与重复去噪计算的复用分开控制时序一致性和成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用边界见 §4 |
| [CoverBench: A Challenging Benchmark for Complex Claim Verification](https://arxiv.org/html/2408.03325v1) | 2024-08-07 | 拆分合成难负例、证据组织和模型验证表现，避免用 QA 分数替代验真；2 + 1 + 2 = 5（后续数据勘误触发补读） | 深入完成 | 仅报告：采用边界见 §4 |
| [From Static Benchmarks to Adaptive Testing: Psychometrics in AI Evaluation](https://arxiv.org/html/2306.10512v3) | 2024-08-07 | 从具体静态校准框架改写成支持校准人口、题目不确定性与自适应施测的证据边界；重要修订，不重复评分 | 深入完成 | 仅报告：采用边界见 §4 |
| [Accelerating Multilingual Language Model for Excessively Tokenized Languages](https://arxiv.org/html/2401.10660v2) | 2024-08-07 | 增加受限同数据微调对照，区分换输出词表与指令微调的收益；重要修订，不重复评分 | 深入完成 | 仅报告：采用边界见 §4 |
| [ColorSwap: A Color and Word Order Dataset for Multimodal Evaluation](https://arxiv.org/html/2402.04492v2) | 2024-08-07 | 随机错配与置信区间新增，区分颜色绑定任务和对合成域一般识别；重要修订，不重复评分 | 深入完成 | 仅报告：采用边界见 §4 |
| [Unveiling LLMs: The Evolution of Latent Representations in a Dynamic Knowledge Graph](https://arxiv.org/html/2404.03623v2) | 2024-08-07 | 新增跨模型 reader 与输入 token 子集检查，限制潜表征恢复的解释；重要修订，不重复评分 | 深入完成 | 仅报告：采用边界见 §4 |
| [MMRA: A Benchmark for Evaluating Multi-Granularity and Multi-Image Relational Association Capabilities in Large Visual Language Models](https://arxiv.org/html/2407.17379v2) | 2024-08-07 | 题目文本基线和图像顺序扰动隔离跨图关系与无需看图的捷径；重要修订，不重复评分 | 深入完成 | 仅报告：采用边界见 §4 |

## 4. 证据与知识整合

本节逐项记录审阅；除明确写出的作者条件外，实际部署 precision、输入输出长度、batch、concurrency、SLO 及统计不确定性按 `Not Disclosed` 处理，不能把生成数、QA 指标、动作分类率或训练参数量换算成端到端收益。未运行作者代码或复现实验。仅报告意味着书稿不采用该材料的局部主张，不是省略判断。

### [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/html/2408.03314v1)

§3.2、§4–7 / Figs. 3、4、7–9：PaLM 2-S* 在 MATH（训练约 12k，测试 500）用同 PRM 对照 best-of-N、beam 和 lookahead，并把历史回答作为下一轮修订条件。小预算 beam 有利；加大预算时容易题的代理过优化可掉分，中等题仍可能获益，最难组基本不动。修订组里串行改善一个候选与并行探索不同路径需要配比，并且把正确解修错的情况说明不能只取最后一步。对照约 14× 参数模型的 greedy；Fig. 9 按生成／训练 token 比 `R = 0.16 / 0.79 / 22` 映射近似总 FLOPs，不是新训练三套模型或部署成本实测。估难用每题 2048 个样本；PRM 版不需真值，但试验未计其估难成本。仅把代理过优化、请求难度及全周期预算的交互写入 Ch7，不采用“在线 4×”或大小模型可普遍交换的结论。

### [Distribution-Level Memory Recall for Continual Learning: Preserving Knowledge and Avoiding Confusion](https://arxiv.org/html/2408.02695v1)

§IV-C–E / Figs. 7、10：CIFAR100 与 UESTC-MMEA-CL 的 replay 用每类高斯混合代替单中心加噪，在表示层分别测旧类及新旧类混淆。组件扫描显示由 1 到 2 的收益最明显，继续增多有趋平和波动；还要保留分布拟合状态，并付出融合和回放样本成本。仅报告分类增量实验，不把它外推到 LLM 保留知识、更新后模型一致性或 Agent memory。

### [MMIU: Multimodal Multi-image Understanding for Evaluating Large Vision-Language Models](https://arxiv.org/html/2408.02718v1)

§3.1–3.2、§4.1–4.3 / Table 3、Figs. 3、6：用七类图间关系、52 项任务、11,698 道选择题抽查 24 个模型，并含不可答项。空间关系比部分语义联想更难，连能接多图的模型也不保证理解顺序或关系。多图训练数据、图像输入支持、提示和性能都不同，横比不隔离 encoder 或语言推理的因果；仅报告评估切片，不把整体排名当统一视觉能力。

### [A Framework for Fine-Tuning LLMs using Heterogeneous Feedback](https://arxiv.org/html/2408.02861v1)

§2、§3.1–3.4、§4 / Table 1、App. A.3：将 WinoGrande 与 OASST 映成可做 SFT / RLHF 的监督，基于 OASST 的 toxicity 差与多样性过滤，WinoGrande 不过滤。LLaMA-7B、各训练阶段 8×A100；与单源及未过滤混合相比，部分子集取得较好的 bias 与 accuracy 组合，但过滤比例也改变更新量，作者没有隔离等量随机重采样、配比和训练预算；instruction-following 是定性例子。仅记录异构监督与选样的局部实证。

### [Body of Her: A Preliminary Study on End-to-End Humanoid Agent](https://arxiv.org/html/2408.02879v1)

§3–5、§6：真人历史观察与虚拟角色的音画输出放入连续生成时序，使轮次不必固定在一句结束，并受每帧计算预算约束。约 8B、同步视频演示按 24 fps 设计；两位演员的配套对话、改脸改声后的定性示例，没有独立的中断时延分布、组件对照或物理控制成功率。作者仍报告空间和物理不一致。仅报告交互生成原型，不把虚拟物体操作等同 VLA 或已达真实通话 SLO。

### [Leveraging Inter-Chunk Interactions for Enhanced Retrieval in Large Language Model-Based Question Answering](https://arxiv.org/html/2408.02907v1)

§3、§4 / Tables 1、3、Fig. 3：结构、关键词、语义建立块图，从多个 seed 连经评分器扩展的路径；gpt-3.5-turbo 与同模板检索对照，覆盖 HotpotQA、2WikiMQA、IIRC、MuSiQue。较短证据链增加长度有益、再扩不一定有效；准确率更好不保证 EM/F1 同时更好。邻接边质量、索引构建/维护及额外 token 成本未做同成本线上对照；仅报告证据召回分支。

### [KOI: Accelerating Online Imitation Learning via Hybrid Key-state Guidance](https://arxiv.org/html/2408.02912v1)

§3、§4.1–4.5 / Figs. 2、3、5：语义子目标和两个子目标间的运动关键状态共同重加权轨迹匹配奖励。Meta-World 6 项/LIBERO 3 项；各消融三种种子，移除任一信号在复杂任务损失探索效率。Xarm 三项各五演示只能支持有限实机可行性，无同任务大样本对照和安全包络。仅报告测得的在线模仿边界，不把相似奖励当真实执行成功。

### [Data Checklist: On Unit-Testing Datasets with Usable Information](https://arxiv.org/html/2408.02919v1)

§2–5 / Tables 1–3、Fig. 3：可用信息依赖被允许的输入视图与可学习的模型族；用长度差的单特征、同长控制与全特征区别可预测性。SHP/HH-helpful 的长度可用而不充分，PVI 在 HH-harmless 的过滤优于随机和未过滤，UltraFeedback 改善边际且非单调。只保留局部筛查及负结果；约束住某个信号不说明所有标注捷径消失，也不证明低 PVI 一律应丢弃。

### [Intermediate direct preference optimization](https://arxiv.org/html/2408.02923v1)

§3–4 / Fig. 2、Tables 2–4：以选定中间层 logits 加权补充末层 DPO，服务仍从末层解码。Mistral-7B-Instruct-v0.1 LoRA、UltraFeedback 训练和 40 个测试 prompt 的 GPT-4 判分；双层配置对 DPO 获胜 52.5%，单层深度表则只对 SFT，不能混计。附加层增加训练损失计算，未提供跨 judge/模型规模或等预算稳定性；仅报告。

### [A Real-Time Adaptive Multi-Stream GPU System for Online Approximate Nearest Neighborhood Search](https://arxiv.org/html/2408.02937v1)

§3–4 / Figs. 3–4、Table 1：批量插入用预留块和整理，多个 GPU stream 分开搜索等操作但争 SM，整理和块预留并非免费。A10＋28 核 AMD Milan，search batch 上限 10；在 SIFT1M/DSSMRT40M 回放、搜索 1000/5000/10000 QPS、 varying 插入下与 Faiss、Raft、RT-CPU 比较。论文指标是起始 10s 的搜索和插入平均延迟相加，不能视为请求端到端 p95 或真实持续负载，召回/新鲜度/超时不能省。仅报告动态 ANN backend，不外推到 RAG 答题质量。

### [DreamLCM: Towards High-Quality Text-to-3D Generation via Latent Consistency Model](https://arxiv.org/html/2408.02993v1)

§4、§6.4 / Figs. 5、9：LCM 代替 SDS 的单步扩散引导，双阶段时间步和校准用于由几何到细节优化。相同文本示例支持局部质量变化，图中 SDS 对照 CFG 100、LCM 用 7.5，组件消融多为定性，不能分离 guidance、CFG 与表示其他改动。仅报告受限 3D 优化分支，资源时延与跨资产稳健性无可采结论。

### [LLMs as Probabilistic Minimally Adequate Teachers for DFA Learning](https://arxiv.org/html/2408.02999v1)

§3–5 / Tables 1–2、Fig. 4：成员查询可能持续地返回不一致标签，保留可信等价反例并结合被动学习修复缓存。DFA 测试中 TTT / LStar 对 oracle 类型和反例长度敏感，LAPR 也要额外查询和可信反例；给定假设下的有限形式语言结果不等同任意 LLM 输出可被验证，更不证明无真值也能自动修正。仅报告形式任务对照。

### [Multitask and Multimodal Neural Tuning for Large Models](https://arxiv.org/html/2408.03001v1)

§3、§5 / Tables 1–3：同一冻结 LLM 按任务触发学习出的稀疏路径，并调用分割／生成头；MMUD 与若干外部评估分开比较，添加任务会改变指标，向量更新/稀疏消融检验组件而非等服务资源对照。数据含模型辅助生成、多个任务头仍需训练或部署；不从参数减少推出生产吞吐或所有任务无干扰，仅报告。

### [Integrating Controllable Motion Skills from Demonstrations](https://arxiv.org/html/2408.03018v1)

§III–IV / Fig. 1 与多技能、消融实验：技能标签条件化底层模仿策略，高层 NLI 在预定义技能范围内选标签，能分别检查错误选择和动作执行。仿真/实机演示支持有限技能内切换，依赖示范动作和离散技能库，未证明自由语言能组合出未见技能、未知环境有可靠性或安全保证。仅报告分层控制分支。

### [Comb, Prune, Distill: Towards Unified Pruning for Vision Model Compression](https://arxiv.org/html/2408.03046v1)

§III–IV / Tables I–IV：先把耦合的 filter/channel 成组，再用 Hessian 重要性进行结构剪枝并在训练中蒸馏。RTX 2080 Ti 观察 ImageNet 上 CNN 及 ADE20K 中 ViT/SeaFormer，降低时延同时付出 accuracy/mIoU 和蒸馏训练；消融显示教师及 KD 类型影响质量。没有同等精度的通用架构结论，不迁移到 LLM kernel，保留视觉压缩案例。

### [Extend Model Merging from Fine-Tuned to Pre-Trained Large Language Models via Weight Disentanglement](https://arxiv.org/html/2408.03092v1)

§3–4 / Tables 2–5、Fig. 2：Qwen1.5 共同基座各接 Chat 微调与 Sailor 续训练，先比七类已有方案，再对权重列的幅度和方向偏移分别计算排名并融合。7B/14B 的东南亚语言与通用榜单揭示出部分基线被不同偏移量拖累，另有同源 Llama-2 13B 微调分支反查；CPU 融合、单 A100 80GB 评价。具体语言/模型/网格搜索控制不证明可跨未对齐架构、无共同祖先或保留所有能力；仅报告。

### [500xCompressor: Generalized Prompt Compression for Large Language Models](https://arxiv.org/html/2408.03094v1)

§2、§3–5 / Table 2、Fig. 4：从 LoRA encoder 取压缩槽逐层 KV 放进冻结 decoder；ICAE 对照为压缩槽 embedding。ArxivQA/SQuAD/HotpotQA 等局部对照说明在槽位很少时保存信息较好，但两方案并非在完整训练/表示容量上只替换一种张量，且都损信息。论文不做推理速度对照：另付 encoder prefill、KV 驻留与可能的复用成本，不能把压缩倍率当提速。仅报告有损表示实验。

### [User-in-the-loop Evaluation of Multimodal LLMs for Activity Assistance](https://arxiv.org/html/2408.03160v1)

§4–5 / Table 4、Fig. 4：18 人、三种烹饪活动的头戴相机试验，Socratic 13B（文本历史）和 VCLM 13B（视觉＋文本）离线同一批记录的 mIoU 为 40.3/44.0，在线为 30.4/23.0，在线活动完成率为 27.8%/16.7%。离线一次预测多步，在线提一步、等待动作、再规划；排序反转不能只归因于多了视觉模态，也不能从 mIoU 读取完成率。仅报告受限评价反例，保留用户依从、反馈、结束判据。

### [An Object is Worth 64x64 Pixels: Generating 3D Object via Image Diffusion](https://arxiv.org/html/2408.03178v1)

§3–5 / Table 1、Figs. 6–8：把单值 UV patch 投影为可训练 2D 网格，分阶段生成坐标与材质，训练用 ABO 四类约 3800 网格、DiT-B/1、4×3090、混合 16 位。p-FID/p-KID 只评价无色点云，不保证拓扑、贴图或水密；图块太少丢大部件，太多损采样密度并放大缝，个例错误接边。仅报告二维先验复用，不把 64×64 当重建规格保证。

### [Making Long-Context Language Models Better Multi-Hop Reasoners](https://arxiv.org/html/2408.03246v1)

§2–4 / Tables 2、3、5、Figs. 2–3：CoC 引用或 CoQ 逐步引用原文，比较同 benchmark 的 direct answer/CoT，另训 AttrLoRA；在 MuSiQue、2Wiki、HotpotQA 加入随机无关文档，CoC 多数可比情形改善但非所有。同一引文 ID、答对和原句蕴涵不同，合成干扰不是乱序恶意材料，专用适配可损其他指令任务。仅报告出处接口与受限对照。

### [Unveiling Factual Recall Behaviors of Large Language Models through Knowledge Neurons](https://arxiv.org/html/2408.03247v1)

§4–7 / Tables 1–3、App. B：先用单跳题选择能回忆基本三元组的子集，再在两跳问题增强或抑制不同 FFN 神经元，观察 Mistral 等三模型的准确率与不同干预条件。测量说明选定激活对选定任务有局部因果影响，且 CoT 下效果变化；原已答对与已答错分组、选定神经元和人工增幅不等于穷尽真实机制，也不证明自然 CoT 忠实。仅报告解释性实验。

### [Synthesizing Text-to-SQL Data from Weak and Strong LLMs](https://arxiv.org/html/2408.03256v1)

§3–4 / Fig. 1、Tables 2、5：用强模型补 SQL 领域覆盖、弱模型产生错误候选、执行过滤后合成偏好对；用 CodeLLaMA 与部分 Qwen 规模在 Spider/BIRD 和稳健性切片测执行。删强/弱数据的效果不同，取决于域覆盖、执行器及错误分布；比较不等同其他语言或所有下游偏好，不从 SQL 执行指标推断工具 Agent 安全可靠。仅报告。

### [StructEval: Deepen and Broaden Large Language Model Assessment via Structured Evaluation](https://arxiv.org/html/2408.03281v1)

§2–4 / Tables 3–5、Fig. 3：围绕种子题扩认知层级和相关概念；在三个多选 benchmark（含 MMLU）构造扰动，明确比较注入原题的干净/污染 IFT 与跨学科子采样排名。变化比随机/表面增广更稳定，但题目由共同模型生成，相关并非 i.i.d.，不能排除广泛污染、覆盖开放输出或把造题后的排名当能力真值。仅报告该评测压力测试。

### [SARA: Singular-Value Based Adaptive Low-Rank Adaption](https://arxiv.org/html/2408.03290v1)

§4–5、§7 / Table 4、Figs. 3–5：在基座矩阵做 SVD，用奇异值占比阈值近似选择层级秩，Mo-SARA 进一步限制可训练谱，并增加 router。LLaMA-7B 的数学推理扫 LoRA 与不同阈值/参数量，扫描改善不是逐任务最优秩证明；预处理 SVD、路由和可优化子空间仍有代价，部分比较用历史基线。仅报告局部效率曲线。

### [DopQ-ViT: Towards Distribution-Friendly and Outlier-Aware Post-Training Quantization for Vision Transformers](https://arxiv.org/html/2408.03291v1)

§3–4 / Tables 1–5、Fig. 3：对 ViT 的 Softmax 后概率用 TanQ，对 LayerNorm 后重参数化挑选较少受离群值干扰的尺度。ImageNet/COCO 低比特与 DeiT-B 3-bit 消融分别显示作用；位宽、量化位置、校准、任务不同不能合并，生成 LLM 或硬件实际内核无相同条件证据。仅报告 ViT 的 PTQ 设计点。

### [KaPO: Knowledge-aware Preference Optimization for Controllable Knowledge Selection in Retrieval-Augmented Language Models](https://arxiv.org/html/2408.03297v1)

§III–IV / Tables 1–2：使用合成相关、冲突、不相关检索段制造多种负例，再 DPO 并调答案长度/样本配比。Baichuan2-7B 等在 SQuAD2.0-Eval/RGB/KNOT 与 KAFT、SFT 等及数据设置消融有更好依从和鲁棒结果；合成偏好、长度控制、目标行为共同改变，不能由一个相对提升数推出任意冲突上下文可解，更不授证据权威。仅报告行为合约对照。

### [Pre-training and in-context learning IS Bayesian inference a la De Finetti](https://arxiv.org/html/2408.03307v1)

§2.3、§§3–5 / Theorems 1–2、Figs. 2–6：无限交换性提供混合 i.i.d. 的预测解释；Theorem 1 要求渐近预测、矩正则及支配条件；后验误差的第二个结论还设有限维潜参。合成回归检验更长序列、augmentation/regularization/特定 mask 的作用；顺序敏感的真实语言或结构失配不属于结论。仅报告一条有假设的 ICL 理论切片，不采“所有 LLM 都在正确做 Bayes”。

### [MDT-A2G: Exploring Masked Diffusion Transformers for Co-Speech Gesture Generation](https://arxiv.org/html/2408.03312v1)

§4–5 / Tables 1–3、5、Fig. 4：在手势序列做掩码学习，并在采样的部分步复用已算的结果。语音与动作 benchmark 的同步、FGD 等比较，以及加速配置/不同 mask 的消融，支持设定范围内的速度–运动质量选择；不同基线模型、步数和 GPU 不能把比例外推为端到端口播延迟或能实时打断。仅报告。

### [CoverBench: A Challenging Benchmark for Complex Claim Verification](https://arxiv.org/html/2408.03325v1)

v1 §§2–4 / Table 2、App. D：从异构 QA 等变换成给定证据的真／假验真；验证模型误答能构造难负例，却也会富集原标注错误，所以再做人工检查并用 macro-F1 区分偏置。对读 v2 的构造及实验段和[作者数据卡的 2024-09-05 勘误](https://huggingface.co/datasets/google/coverbench)：约 40–50 个样例修正，未取得足以把 v1 区分度或名次映射到修复版的配对复测。只采通用构造与评价局限，既不读展开受影响领域内容，也不采用旧分数作当前结论；仅报告。

### [From Static Benchmarks to Adaptive Testing: Psychometrics in AI Evaluation](https://arxiv.org/html/2306.10512v3)

v2→v3：原版的评价框架在本次重构为 IRT 校准和自适应施测的 perspective；§关于 Item Response Theory、Fig. 3 与 Supplementary Fig. 4 将题目难度、区分度、猜测率同估分、校准模型人口和按题选择关联。原版已有 IRT 试验，不能把它重报为新发明；此次有价值的是把可比较性和污染代理的必要条件单列。模型反应历史、题库维度、 calibration drift 与成本选择都影响结论；仅报告重构后真正新增的约束，不采通用排行榜承诺。

### [Accelerating Multilingual Language Model for Excessively Tokenized Languages](https://arxiv.org/html/2401.10660v2)

v1→v2：§4.1–4.3、Table 3 附近把同一 44M 指令 token 的 Korean vanilla FT 和替换/验证输出词表纳入对照；词表扩张另受额外逾 60B 预训练 token，不能当等预算。靠目标词减少碎片化并在原词表验证的机制早已公开，不重报。速度来自所测语言、模型和任务的作者设置，不支持跨 tokenizer 通用加速；仅报告补出的对照。

### [ColorSwap: A Color and Word Order Dataset for Multimodal Evaluation](https://arxiv.org/html/2402.04492v2)

v1→v2：§5、App. E–F、Tables 6–7 增加随机非匹配和置信区间，有助于区分模型能否认出合成图文对与能否辨别重排后的颜色绑定。随机构造的负例与最小对比不是同分布难度；有模型过前者却未稳过后者，微调在 Winoground 的变化仍有限（Table 4）。样本来自扩散不能排除 OOD 原因，不将颜色、全部组合推理或生成模型性能混为一谈；仅报告修订证据。

### [Unveiling LLMs: The Evolution of Latent Representations in a Dynamic Knowledge Graph](https://arxiv.org/html/2404.03623v2)

v1→v2：§3.1–3.3、§4.3–4.4 与追加 Tables 3–4 比较变更读取模型和用于摘要的 token 子集；同一个 patch 能否转写成可解析谓词取决于 reader 和保留输入，并见别名/任务引入的错误。同版本核心还是 claim verification 中的 activation patching，不意味着解码出的图等于原 forward 原生图结构；仅报告干预依赖。

### [MMRA: A Benchmark for Evaluating Multi-Granularity and Multi-Image Relational Association Capabilities in Large Visual Language Models](https://arxiv.org/html/2407.17379v2)

v1→v2：§§3.2–3.3、4.2–4.4、Tables 2–3 比较先只读题干、再读图和题干；顺序诊断的四个子任务交换输入图并允许“无正确选项”。选项和文本捷径可以抵消图像排序的影响，能看到图不等于使用了图间关系；基线 LLM 与带图 LVLM 的训练条件不同，变化不能全部归因于是否看图。仅报告修订后的评价协议。

## 5. 缺口与下一步

以下为本窗终态保留项：隔离，不支持正面证据、Books 或无遗漏断言；只按各项条件定点重开。

- [03219 arXiv v1](https://arxiv.org/abs/2408.03219v1) 在 08-07 原榜 New；[同题 CoLLAs 2024 会议页](https://lifelong-ml.cc/Conferences/2024/acceptedpapersandvideos/conf-2024-22)已有论文/演示线索，会议为 07-29～08-01 而 [PMLR](https://proceedings.mlr.press/v274/vettoruzzo25a.html)为后出的 2025 proceedings，不能据会议名或收录日期推定全文首公开。待有时间锚定的会议附件、可审的官方作者早稿公告或可核验的存档发布时间，只定点核该家族。
- [Seed 2024 目录](https://seed.bytedance.com/en/public_papers)英文三页只返回 47 条而接口标示 52；中文等价页未恢复日期切片，无法核对五条身份及是否落窗。Blog 英文过滤结果只恢复 10 月和 12 月；取得对应官方逐页旧目录或 2024-08-07 检索的时间锚定官方投递时，只核未映射集合及该日归属，不重跑整个站。
- Hunyuan 和用户明确暂停的 OpenReview 条目及不可分割的旁路不查；只在明确恢复授权后重开，不以历史报告完成状态恢复来源。
- **窗外：** [GPT-4o System Card](https://openai.com/index/gpt-4o-system-card/)与[Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/)按官方数据均属北京时间 08-08；仅提示归属，不替下一份 Daily 审阅。

## 6. 复核

复核者：本次补跑主代理（与 08-08 日报作者相互独立）

结论：通过

先分批复核首发及修订的准入和代表性排除；写后复核实际来源范围、日期、34 个唯一家族的精确版本表项与证据绑定、全部报告/Books 处置。定点复核 Snell §§3.2、5.3、7 及 Ch7 实际段落，活动辅助 Table 4 的排序反转，CoverBench 的勘误边界、LLaVA 早发与 StructEval 后续版本；排除抽查覆盖分类梳理、通用云调度／编译、领域用例与工具、机构历史缺口，未宣称逐读 534 条或复现实验。来源行和时间戳格式问题已修；Seed、CoLLAs 及暂停入口的隔离不支持覆盖无遗漏。V3 结构检查、42 项窗口测试及变更空白检查通过。
