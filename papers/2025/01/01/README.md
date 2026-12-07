# Daily Research — 2025-01-01

**规范：** V3
**窗口：** 2024-12-31 ～ 2024-12-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:42:00+08:00

## 1. 结论

北京时间 12 月 31 日不是 arXiv 无公告日。33 个首版家族在本窗完成并通过独立复核：4 项深入、29 项标准。主题登记索引的 181 次命中合并为 145 个发现身份，不等于候选。实验性撤回版本已排除；后出 v2 撤回和换稿不被当作本窗新事件。Slow Perception 已有更早作者公开，SWE-Gym 的首公开尚待证实，不按当日 arXiv 登记重收。

四条分工已经写入现有 Books 并通过写后复核：Ch22 区分分布式 Attention 的驻留与通信；Ch56 分开整题请求调度和可错的搜索预算信号；Ch76 区分初次构建、持久物化和查询重算；Ch49 用选出的权重残差校正活跃通道，而非整体换精度。保留既有路径的适用条件，未测生产性能。历史证据限制见 §5，不声称无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)、[官方 RSS](https://openai.com/news/rss.xml) 1,434 条，按 pubDate 转北京时间，最近相邻为 12-27 机构治理及 01-14 董事会；[o1 System Card](https://openai.com/index/openai-o1-system-card/)原页 12-05。 | 已检查 | 可枚举 RSS 无目标日发布，不推到未挂目录的正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[历史时段的官方 Newsroom](https://www.anthropic.com/news?subjects=alignment)跨 12-18 至 01-13；[Alignment Faking](https://www.anthropic.com/research/alignment-faking) 12-18 发布、12-20 补档。 | 已检查 | 可见编年与模型/系统检索无本窗公开条目，不把旧文章更新移入本窗。 |
| SRC-GOOGLE-AI | [Google Research 2024-12](https://research.google/blog/2024/12/)日期从 12-20 到 12-04；[DeepMind 新闻](https://deepmind.google/blog/)与 [Pubs](https://research.google/pubs/)查历史窗。 | 受阻 | 月博客不替代论文日切片；用户停查的 Google/OpenReview 特定家族及替代入口未访问，不判该家族是否落窗。 |
| SRC-META-AI | [官方索引第 10 页](https://ai.meta.com/global_search/?page=10)跨窗，可见 01-04、01-02、12-18、12-17、12-12；[第 11 页](https://ai.meta.com/global_search/?page=11)接至具名 LCM 的 12-11。 | 已检查 | 限可见编年目录的语言/系统切片；未挂目录的作者发布不由索引证明。 |
| SRC-QWEN | [归档第 4 页](https://qwenlm.github.io/page/4/)下沿 01-14，[第 5 页](https://qwenlm.github.io/page/5/)上沿 12-25。 | 已检查 | 两相邻页无目标日发布；视觉推理预览属前窗。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)与[带日期更新](https://api-docs.deepseek.com/updates/)；后者 2025-01-20 的下一条是 2024-12-26 V3。 | 已检查 | 不把 V3 前窗发布移入本窗；后续索引与已公开事件分开。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)与[官方变更记录](https://platform.kimi.com/blog/posts/changelog)层约束；前近端 12-02 资源管理，具名 [Kimi k1.5](https://github.com/MoonshotAI/Kimi-k1.5)项目及 arXiv v1 已属翌年一月。 | 已检查 | 限可见历史变更与模型家族，不把后来材料放回本窗。 |
| SRC-TENCENT-HUNYUAN | 按用户停查要求，未访问本组、镜像或替代入口。 | 受阻 | 不作零命中、覆盖或技术结论。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)；[Z.ai 公司里程碑](https://z.ai/company)标 GLM-Zero-Preview 12-20，[智谱介绍](https://www.zhipuai.cn/en/about)只标 12 月；另有年末最后一天线索。 | 受阻 | 年末历史目录的日级边界未恢复。该具名线索当前也未显示可改变判断的训练机制或可比反证，不仅因日期冲突排除。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与年筛接口；论文 12-19→01-14、博客 12-12→01-06，均停于已跨窗的首个排序页。 | 已检查 | [查询参数及分页](../_sources/daily-20250101/DISCOVERY.md)。Seedream 2.0 12 月初产品使用与 03-12 首次技术披露不同。 |
| SRC-BAIDU-ERNIE | [中文博客](https://ernie.baidu.com/blog/zh/)及[千帆 2024-12 官方变更历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年12月)，精确核目标日与 12-26、01-02 相邻变更。 | 已检查 | 12-31「查询服务调用情况」新增请求参数 protocolVersion 选择服务版本；没有披露模型、推理执行或路由变化。01-02 定制服务列表/详情的版本与 deploymentConfig 属下一窗口。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)与[首代模型仓库](https://github.com/XiaomiMiMo/MiMo)；[官方报告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将首个开放 MiMo 推理模型发布定于 2025 年 4 月。 | 不适用 | 仅指注册表中的 MiMo 具名研究流，不外推成小米此前无 LLM。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文目录](https://www.minimaxi.com/blog)；具名核到 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 2025-01-15。 | 受阻 | 不是本窗发布；未恢复可闭的 2024 年末切片。 |
| SRC-ARXIV | [历史日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)、[12 分类题名查漏与带日 DOI 主题查询](../_sources/daily-20250101/DISCOVERY.md)、[当日 OAI 元数据](https://arxiv.org/oai2?verb=ListRecords&from=2024-12-31&until=2024-12-31&metadataPrefix=arXivRaw&set=cs)。 | 受阻 | 限可恢复 v1 日期与具名修订检查；OAI 不能恢复后续变更覆盖的公告，跨日 v1、实质修订和部分原始日列表仍须原件。 |
| SRC-OPENREVIEW | 已知特定材料线索按用户停查；未访问论文、评审、镜像或替代入口。 | 受阻 | 不作其日期、内容或贡献判断；不扫全站与全会议投稿。 |
| 补检：[Hugging Face Papers](https://huggingface.co/api/daily_papers?date=2024-12-31) | 当日推荐作为身份线索，按 [来源记录](../_sources/daily-20250101/DISCOVERY.md)回原件。 | 已检查 | 推荐日、摘要服务日期和提交时间都不替代首公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TokenRing: An Efficient Parallelism Framework for Infinite-Context LLMs via Bidirectional Communication](https://arxiv.org/abs/2412.20501v1) | 2024-12-31 | 从循环传 K/V 改为 K/V 驻留、Q 与局部输出统计分路传输。2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 分布式 Attention](../../../../books/part-02-model/22-long-context.md#把序列计算分布到多设备)，已写入并复核。 |
| [Efficiently Serving LLM Reasoning Programs with Certaindex](https://arxiv.org/abs/2412.20993v1) | 2024-12-31 | 用已完成答案的分歧校准计算预算，另外按 program 给同题请求调度优先级。2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 搜索预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#搜索预算不仅能在找到好答案时退出)，已写入并复核。 |
| [EdgeRAG: Online-Indexed RAG for Edge Devices](https://arxiv.org/abs/2412.21023v1) | 2024-12-31 | 以簇级选择性物化转移 embedding 成本，预计算重算尾部并缓存高复用簇。2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 索引构建与查询验收](../../../../books/part-07-agent/76-rag.md#构建与刷新优化不能替代查询质量验收)，已写入并复核。 |
| [LoL-PIM: Long-Context LLM Decoding with Scalable DRAM-PIM System](https://arxiv.org/abs/2412.20166v1) | 2024-12-31 | 固定地址 PIM 操作不足以按增长的历史分配 KV；联合 token 分片、动态访问与设备内分派。2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 的 PIM 指令/编译器模拟方案不授通用硬件收益。 |
| [GreenLLM: Disaggregating Large Language Model Serving on Heterogeneous GPUs for Lower Carbon Emissions](https://arxiv.org/abs/2412.20322v1) | 2024-12-31 | 分离 P/D 或 draft/target 再选新旧 GPU；SLO 与生命周期共同限定可用配置。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70 环境影响的功能单位与配置翻转](../../../../books/part-06-ai-infrastructure/70-cost.md)。 |
| [Adaptive Batch Size Schedules for Distributed Training of Language Models with Data and Model Parallelism](https://arxiv.org/abs/2412.21124v1) | 2024-12-31 | 梯度估计精度驱动 batch 增长，把范数比较适配到梯度分片。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限并行配置与统计量，不以此替换预训练 batch 规则。 |
| [Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs](https://arxiv.org/abs/2412.21187v1) | 2024-12-31 | 将首次正确答案与后续解法有无新策略分开，再用自采轨迹构造长度偏好。2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体指标依赖输出分段与判答，不授部署期停止资格。 |
| [No Preference Left Behind: Group Distributional Preference Optimization](https://arxiv.org/abs/2412.20299v1) | 2024-12-31 | 分开校准群体信念分布与给定信念时的 pair 优化。2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留两个指定任务的目标分工，不推广为真实群体代表性。 |
| [On the Compositional Generalization of Multimodal LLMs for Medical Imaging](https://arxiv.org/abs/2412.20070v1) | 2024-12-31 | 通过冻结模态、部位、任务交叉轴来区分共享成分和无关混训。2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用受控评估设计，不纳入医学应用或泛化机制结论。 |
| [Bringing Objects to Life: 4D generation from 3D objects](https://arxiv.org/abs/2412.20422v1) | 2024-12-31 | 固定输入对象身份，再通过视点进度与区域蒸馏将 2D 视频先验引入动态 3D。2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限物体动画与生成模型，非动作条件世界状态。 |
| [Improving Vision-Language-Action Models via Chain-of-Affordance](https://arxiv.org/abs/2412.20451v1) | 2024-12-31 | 对动作预测显式组织对象、抓取、空间和移动 affordance。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 语义提案到控制提交](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。 |
| [TangoFlux: Super Fast and Faithful Text to Audio Generation with Flow Matching and Clap-Ranked Preference Optimization](https://arxiv.org/abs/2412.21037v1) | 2024-12-31 | 按当前 audio policy 批量采候选、用 CLAP 重新排序后再训练偏好。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限代理标注/人评，不作跨模态通用目标。 |
| [E2EDiff: Direct Mapping from Noise to Data for Enhanced Diffusion Models](https://arxiv.org/abs/2412.21044v1) | 2024-12-31 | 将终点重建及感知损失反传到完整去噪路径，而不是只拟合抽样单步。2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练、数据与步数改变，不能分离所有收益。 |
| [VisionReward: Fine-Grained Multi-Dimensional Human Preference Learning for Image and Video Generation](https://arxiv.org/abs/2412.21059v1) | 2024-12-31 | 将视像偏好拆为问答维度，构造对比以控制其他维度的混杂。2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体人评问题、权重和生成任务口径。 |
| [Prometheus: 3D-Aware Latent Diffusion Models for Feed-Forward Text-to-3D Scene Generation](https://arxiv.org/abs/2412.21117v1) | 2024-12-31 | 将多视 RGB-D 编码/几何生成分责后在共享空间扩散。2 + 1 + 2 = 5 | 标准完成 | 仅报告：多视重建与生成的局部证据，不把图像生成当世界状态更新。 |
| [ST3: Accelerating Multimodal Large Language Model by Spatial-Temporal Visual Token Trimming](https://arxiv.org/abs/2412.20105v1) | 2024-12-31 | 将分层视觉 token 剪除与长答期间的 KV annealing 分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测固定裁剪节奏与模型，不能证明删项不再有用。 |
| [Pushing the Envelope of Low-Bit LLM via Dynamic Error Compensation](https://arxiv.org/abs/2412.20185v1) | 2024-12-31 | 低比特 GPU 主路径叠加按当前激活选择的 host 权重残差。2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 活跃通道误差校正](../../../../books/part-05-inference-system/49-tensorrt-llm.md#硬件链路限制下只校正活跃通道的误差)，已写入并复核。 |
| [IMSSA: Deploying modern state-space models on memristive in-memory compute hardware](https://arxiv.org/abs/2412.20215v1) | 2024-12-31 | 用硬件感知量化约束离线 S4D 运算，使递归核能部署至忆阻阵列。2 + 1 + 2 = 5 | 标准完成 | 仅报告：小任务和器件实验不外推到训练或大模型部署。 |
| [PTQ4VM: Post-Training Quantization for Visual Mamba](https://arxiv.org/abs/2412.20386v1) | 2024-12-31 | 固定视觉 token 访问次序允许位置级静态校准，连同尺度平滑对付 outlier。2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定输入几何与 Visual Mamba 线性层布置。 |
| [Hallucinogen: A Benchmark for Evaluating Object Hallucination in Large Visual-Language Models](https://arxiv.org/abs/2412.20622v1) | 2024-12-31 | 对同一视觉内容改变问题的推理要求，检查单一直接识别分数是否漏测。2 + 1 + 2 = 5 | 标准完成 | 仅报告：该套模型/任务下的视觉评价边界，不作实际安全保证。 |
| [Disentangling Preference Representation and Text Generation for Efficient Individual Preference Alignment](https://arxiv.org/abs/2412.20834v1) | 2024-12-31 | 以共享 decoder 消费个体 latent，用 latent DPO 代替每位用户重训生成器。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限代理偏好与共享表示，未证真实用户长期偏好。 |
| [Towards Compatible Fine-tuning for Vision-Language Model Updates](https://arxiv.org/abs/2412.20895v1) | 2024-12-31 | 用固定模块迁移反例说明适配器不能仅凭接口形状跨底座升级。2 + 2 + 2 = 6 | 标准完成 | 仅报告：CLIP 受测兼容条件和条件化提示分支。 |
| [Plancraft: an evaluation dataset for planning with LLM agents](https://arxiv.org/abs/2412.21033v1) | 2024-12-31 | 将 oracle 检索/规划与不可解样本拆开，分别测试依赖和退出判断。2 + 2 + 2 = 6 | 标准完成 | 仅报告：环境规格与 oracle 控制提供诊断，不是通用规划能力证明。 |
| [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036v1) | 2024-12-31 | 用符号场景生成可核几何问题，隔离自然图像语义对评价的遮蔽。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控几何切片，不授真实场景感知。 |
| [HumanEval Pro and MBPP Pro: Evaluating Large Language Models on Self-invoking Code Generation](https://arxiv.org/abs/2412.21199v1) | 2024-12-31 | 用同源基础题和必须组合其逻辑的扩展题区分独立生成与组合。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Python 生成任务的诊断，不以扩展难度差直接推实际项目成功率。 |
| [HADES: Hardware Accelerated Decoding for Efficient Speculation in Large Language Models](https://arxiv.org/abs/2412.19925v1) | 2024-12-31 | 将只消费 token/logit 的验收步骤下沉到可缓存、流水的逻辑，不改主模型。2 + 1 + 2 = 5 | 标准完成 | 仅报告：验收 RTL 局部对照，不是完整模型 FPGA 推理。 |
| [SyncDiff: Synchronized Motion Diffusion for Multi-Body Human-Object Interaction Synthesis](https://arxiv.org/abs/2412.20104v1) | 2024-12-31 | 同时保存各体轨迹与两体相对运动；去噪时显式对齐多个视图的几何关系。2 + 1 + 2 = 5 | 标准完成 | 仅报告：人－物联合动作生成证据，不证实时闭环控制。 |
| [Multimodal Variational Autoencoder: a Barycentric View](https://arxiv.org/abs/2412.20487v1) | 2024-12-31 | 将缺模态时的后验聚合表述为几何重心，区分 KL 方向及 Wasserstein 选择。2 + 1 + 3 = 6 | 标准完成 | 仅报告：受限变分分布与任务，不替换通用跨模态表示。 |
| [Enhancing Table Recognition with Vision LLMs: A Benchmark and Neighbor-Guided Toolchain Reasoner](https://arxiv.org/abs/2412.20662v1) | 2024-12-31 | 给质量不足的表图检索同类工具路线并重新选链，同时测结构与内容。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部表识别诊断，不批准泛用工具编排。 |
| [Exploring and Controlling Diversity in LLM-Agent Conversation](https://arxiv.org/abs/2412.21102v1) | 2024-12-31 | 分开在生成前裁剪约束以增加多样性、生成后核省略信息一致性。2 + 1 + 2 = 5 | 标准完成 | 仅报告：对话模拟控制，不涉及事实/授权状态变更。 |
| [Distributed Mixture-of-Agents for Edge Inference with Large Language Models](https://arxiv.org/abs/2412.21200v1) | 2024-12-31 | 假设边缘节点允许去中心化互传，排队稳定必须计入协作放大的负载。2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件排队公式与独立回答评价，不证线上 SLO。 |
| [Plug-and-Play Training Framework for Preference Optimization](https://arxiv.org/abs/2412.20996v1) | 2024-12-31 | 用当前模型多次试答的分布给偏好样本设权重，而非所有任务等价入梯度。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受试数学模型和采样定义，不以估计难度写通用课程。 |
| [Maintain Plasticity in Long-timescale Continual Test-time Adaptation](https://arxiv.org/abs/2412.20034v1) | 2024-12-31 | 用标签翻转变化触发轻度恢复源参数，处理连续在线适配下的可塑性退化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：非平稳图像污染流的适配证据，不外推语言模型线上权重更新。 |

## 4. 证据与知识整合

### [TokenRing: An Efficient Parallelism Framework for Infinite-Context LLMs via Bidirectional Communication](https://arxiv.org/abs/2412.20501v1)

[v1 §3、Fig.3、Algorithm 1、§4](https://arxiv.org/html/2412.20501v1)：传统 Ring 固定本地 Q、沿环转 K/V；这里固定 K/V 节点，Q 块经过各节点，局部 Attention 输出和 log-sum-exp 走反向通路并归并。Q–K 配对没有减少；能重叠的是指定拓扑上的方向和阶段，不能由步数断言任意 link 的总字节、梯度等价或拥塞收益。§4.1 的单节点四张 A10 经 PIX/PXB，明确不是理想 full mesh；Fig.6 是指定长度的 attention profile，部分 PXB 阶段更难重叠。`MODEL-LONG-CONTEXT` 已补驻留侧可换和输出归并代价，不替代原 Ring 或二维 tile。

### [Efficiently Serving LLM Reasoning Programs with Certaindex](https://arxiv.org/abs/2412.20993v1)

[v1 §3/5/6](https://arxiv.org/html/2412.20993v1)让 self-consistency 从已产生答案的聚类分布估计熵；其他程序的 reward 或迭代信号不是可互换的阈值。Profiler 按设置校准预算与停止门，低分歧不等正确；跨 program 的调度另优先同题请求来减少慢支拖尾，不是原子 gang 启动。Fig.3 的 oracle 只分析所需步数；§6.1 明述用测试集调阈值，不是独立留出校准；Fig.8 离线 token 与正确率对照和 §6.3 在线 SLO 负载不能混作同一工作点。§6.4 还显示频繁检查会压缩并行度而增加延迟。Ch56 已补可错的预算信号与 program 调度分工，保留原有 verifier 得分和上界早停。

### [EdgeRAG: Online-Indexed RAG for Edge Devices](https://arxiv.org/abs/2412.21023v1)

[v1 §4–6、Fig.5–6、10–13、Tables 2–4](https://arxiv.org/html/2412.21023v1)：§5.2 先编码全部块拟合中心，再以预计重算费用选择持久保留的簇；丢弃其余向量，查询命中才重算并按代价与复用缓存。只采用代价感知设计，原伪代码与阈值叙述不支持逐条件的正确性保证。作者以 Jetson Orin Nano（8 GiB LPDDR5、512 GB SD）、六个 BEIR workload、gte-base-en-v1.5 与 Sheared-LLaMA-2.7B 对照 Flat、物化 IVF 和在线路径，调检索参数贴近 Flat 的 recall，另用模型评生成质量。能驻内存的小库反例及冷读/重算长尾不支持普遍 SLO。Ch76 保留首次全编码和现有预取，新增的是持久物化的取舍。

### [LoL-PIM: Long-Context LLM Decoding with Scalable DRAM-PIM System](https://arxiv.org/abs/2412.20166v1)

[v1 §4–8、Fig.5、Table 4](https://arxiv.org/html/2412.20166v1)：固定命令写死数量/地址，按最大长度静态留 KV 容量会浪费长短混合批；DPA 把运行长度和地址交给设备循环、间接寻址与命令分派，并按 K/V 各自的计算输出维度布局。作者扩展 MLIR 编译链并模拟硬件变更；选定 LongBench 负载与 7B–72B、2K–32K 范围支持该共设计路线，不证明商用硬件、长文质量或生产 SLO。不把后续 PIMphony 的标题、1M 与新增结果回填。

### [GreenLLM: Disaggregating Large Language Model Serving on Heterogeneous GPUs for Lower Carbon Emissions](https://arxiv.org/abs/2412.20322v1)

[v1 §3–6、Fig.2/6/7](https://arxiv.org/html/2412.20322v1)：P/D 分离把 decode 移旧卡，speculative 分离则只移 draft；KV 转移或 draft/verify 往返各自计费。A100/V100/T4 的测试绑定模型和 token 长度、到达负载与 TTFT/TPOT；部分用匹配长度的随机文本。制造排放与运行碳是模型估算，依赖寿命、利用率、电网强度与同 SLO 可行性，不是现场碳实测。[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)已经有同功能单位、operational/embodied 差额翻转与路由、采购分账：此为受限例证。

### [Adaptive Batch Size Schedules for Distributed Training of Language Models with Data and Model Parallelism](https://arxiv.org/abs/2412.21124v1)

[v1 §3.1–3.3、§4、§5](https://arxiv.org/html/2412.21124v1)：用本地 minibatch 梯度离散程度与全局平均梯度范数判断估计质量，不足则扩大 batch；FSDP-Norm 用可归约的分片统计近似这一测试，不长期保留所有 worker 的满梯度。C4 的 MicroLlama 300M、TinyLlama 1.1B、OpenLLaMA 3B 对照常量或分段 warmup，保留训练 token、步数和验证 loss 的不同口径。§4 Adam + 平滑非凸目标的条件不能变成 AdamW 所测模型的无条件加速；Ch28 已解释动态控制与预算，不凭限制更窄的 norm-test 重写规则。

### [Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs](https://arxiv.org/abs/2412.21187v1)

[v1 §2.1–2.4、§3](https://arxiv.org/html/2412.21187v1)：对成功回答，以首次出现正确答案的位置估计 outcome 贡献，并另估新解法的多样性。用模型自产轨迹构造较短但保留部分反思的正例，区别于一律截断或只保最短。受测数学/科学问答的 token–accuracy 只说明指定评价口径下的冗余；分段、参考答案、后续修正和难题质量仍是限制，不推知闭源 o1 的内部机制。

### [No Preference Left Behind: Group Distributional Preference Optimization](https://arxiv.org/abs/2412.20299v1)

[v1 Fig.1、§4–6](https://arxiv.org/html/2412.20299v1)：组合分布校准 loss 和 belief-conditioned pair loss；采样先出 belief 再出文本。意见生成的分布可控且数据为合成，电影评论另外验证；结果依赖 belief 分类、样本与评价器，不证明真实群体信念可被无偏估计或部署时自动有代表性。保留两种目标分工的受限证据。

### [On the Compositional Generalization of Multimodal LLMs for Medical Imaging](https://arxiv.org/abs/2412.20070v1)

[v1 §2–3、Tables 3–4、Limitations](https://arxiv.org/html/2412.20070v1)把各数据集表示为模态、部位、任务三元组，固定一维后比较相关组合、无关组合、未训练基线；有些组合打散后仍保留一部分泛化。这不是笼统地声称多任务好，也不是临床证据。这里仅保留“可控成分交叉比任务平均更能区分迁移来源”的评价思路；不同任务的样本、标签和基线异质，不能证明组合性是唯一泛化机制或能迁移到通用 VLM。

### [Bringing Objects to Life: 4D generation from 3D objects](https://arxiv.org/abs/2412.20422v1)

[v1 §3–6、Tables 1–2](https://arxiv.org/html/2412.20422v1)从给定网格初始化静态 4D NeRF，再把文本控制的图生视频先验蒸馏进去；增加视点采样进度与注意图 mask，避免在无关区域一并改写。20 个 GSO 物体、62 条所选提示的对照支持保身份和受限运动效果；LPIPS 不代表动力学，作者也报告肢体混乱、缺物体部位和视频长度限制。保留为内容生成而非持续世界状态。

### [Improving Vision-Language-Action Models via Chain-of-Affordance](https://arxiv.org/abs/2412.20451v1)

[v1 §4–5、Table 1 与附录评测](https://arxiv.org/html/2412.20451v1)将可操作对象、可抓位置、可放空间、移动路径编成文字或视觉轨迹再条件化策略。七个 Franka 任务和 LIBERO 四个切片与作者实现的 OpenVLA/Octo 对照；附加自动标签、轨迹和模型模块的费用尚不能只归为“推理更有效”。原场景成功不能证明无碰撞或跨平台实时性。Ch26 已把语义提案、具型 affordance、控制器与物理提交分开，并说明感知/坐标错沿链传播；这里提供受限例证，不另造 owner。

### [TangoFlux: Super Fast and Faithful Text to Audio Generation with Flow Matching and Clap-Ranked Preference Optimization](https://arxiv.org/abs/2412.21037v1)

[v1 §2.5、§3–4、Tables 1–2/5](https://arxiv.org/html/2412.21037v1)由当前模型批量生成同提示音频，将 CLAP 排名高低作为偏好对，再更新 flow 模型；排名目标是文本相关性代理，不是人评。AudioCaps、客观对照与独立人听的总体质量/相关性分账。不同模型的采样设置与训练数据不保证同费用，人评有限且 CLAP 同时被用于打标和部分评价，不由 CLAP 提升断言音频质量或机制优越。

### [E2EDiff: Direct Mapping from Noise to Data for Enhanced Diffusion Models](https://arxiv.org/abs/2412.21044v1)

[v1 §3.2、Fig.1、Tables 1–2](https://arxiv.org/html/2412.21044v1)以多步轨迹的终点 latent 为优化目标，再加终点感知/对抗项，与随机时间步的局部噪声预测区分。§3.2 也描述随机 t 构造带噪输入，因此这里不从摘要推断训练链总从纯高斯开始。COCO30k、HW30k 和 CLIP 的受限比较以及 Table 2 的 loss 对照不能控制全部数据、训练成本与 sampler；不认定所有单步训练都有泄漏。

### [VisionReward: Fine-Grained Multi-Dimensional Human Preference Learning for Image and Video Generation](https://arxiv.org/abs/2412.21059v1)

[v1 §2–3、Table 1、Fig.2](https://arxiv.org/html/2412.21059v1)：将显式判断问题组织成维度，再以加权结果评分；MPO 选偏好数据时约束其他维度的混杂，避免把与获胜同现的属性也当优化目的。图像/视频各自的人评和模型评估支持有限目标分工，但其他维度相等只由现有代理判断，线性权重、标注覆盖与跨内容泛化未从局部对照建立。

### [Prometheus: 3D-Aware Latent Diffusion Models for Feed-Forward Text-to-3D Scene Generation](https://arxiv.org/abs/2412.21117v1)

[v1 §3–4、Tables 2–3、App.B](https://arxiv.org/html/2412.21117v1)先训带相机位姿的多视 GS-VAE，用 RGB-D latent 接像素对齐的 3D Gaussian decoder，再训跨视点去噪。Tartanair 重建和 T3Bench 生成不是同一指标；多视数据及伪深度带来条件，高频结构和文本对齐仍失败。生成一个可渲染场景不同于能执行动作、保持物理状态或在反馈下纠错。

### [ST3: Accelerating Multimodal Large Language Model by Spatial-Temporal Visual Token Trimming](https://arxiv.org/abs/2412.20105v1)

[v1 Methodology、Fig.5、Tables 1–2 和 Limitation](https://arxiv.org/html/2412.20105v1)：层内根据注意力逐步删视觉项，后续生成则随位置减少保留的视觉 K/V，避免把短答首 token 的加速口径移到长答。LLaVA 系列的单 token benchmark 与图注生成分别评价；部分 KV 内存按首 token 后的测点取，不是总显存或生产 P99。弱注意力只是在所测输入模型下的裁剪信号，不提供晚用视觉证据时的充分性。

### [Pushing the Envelope of Low-Bit LLM via Dynamic Error Compensation](https://arxiv.org/abs/2412.20185v1)

[v1 §3–5、Fig.2/6/7、§5.4](https://arxiv.org/html/2412.20185v1)：在同一线性算子的量化主路径外，把权重误差作低比特残差放 host；decode 每步按输入激活选逻辑输入通道，只取对应残差到 GPU 做校正 GEMV。zero-copy、近似 top-k 与融合不能保证开销总被遮盖；RTX 4090 的 4096×4096 算子是反例，Fig.18 的 OOM 配置未进入同组时延比较。§5.4 的桌面/笔记本 RTX 测试不外推并发、训练或 SLO。Ch49 已补 host 残差旁路的取舍，保留不补偿或其他固定精度路径；这不是 TensorRT-LLM 版本能力断言。

### [IMSSA: Deploying modern state-space models on memristive in-memory compute hardware](https://arxiv.org/abs/2412.20215v1)

[v1 §II–III、Fig.1/2/4](https://arxiv.org/html/2412.20215v1)以固定动态范围和 QAT 约束 S4D 向量乘，交给忆阻 crossbar 实验，分别看设备写噪声、kernel 参数量化和任务输出。递归核可在受限测定范围运行，不等整个训练/推理堆栈搬到近存，也不证明现代大模型或长任务在同质量下提速。

### [PTQ4VM: Post-Training Quantization for Visual Mamba](https://arxiv.org/abs/2412.20386v1)

[v1 §3–6、Tables 1–2、App.B.2](https://arxiv.org/html/2412.20386v1)：固定分辨率/扫描让相同位置可离线校准，避免逐次运行计算 scale；再联合校准平滑与量化步长。作者有精度对照及 W8A8 在线性层路径的 RTX3090/batch32 中位延迟，不等动态长序列各位置可用同一尺度，也不等 SSM 递归、全模型与其他设备都用 int8。

### [Hallucinogen: A Benchmark for Evaluating Object Hallucination in Large Visual-Language Models](https://arxiv.org/abs/2412.20622v1)

[v1 §3–4/6](https://arxiv.org/html/2412.20622v1)设计多类问题改变视觉基础任务之外的上下文推理需求，再分别比较所测模型与缓解方法。作者还做独立医学子集，但这里只采用通用评测盲区：直接识别分数不能代理同视觉证据在不同问题形式下的提取。语言和图像标注、评价样本与模板都会影响差值，不授部署安全或临床准确。

### [Disentangling Preference Representation and Text Generation for Efficient Individual Preference Alignment](https://arxiv.org/abs/2412.20834v1)

[v1 §3–4](https://arxiv.org/html/2412.20834v1)先训能消费 preference latent 的条件生成器，再为给定用户只训 prompt→latent，目标在 latent 上用偏好数据，生成器共享不重复拟合。作者在三个开放生成任务比较模型质量以及增加各新偏好的训练费用，固定的一次预训与在线生成不是零成本；训练集的模拟偏好、latent 表达损失和用户变动不是已解决。

### [Towards Compatible Fine-tuning for Vision-Language Model Updates](https://arxiv.org/abs/2412.20895v1)

[v1 §3–4、Fig.2、Table 2](https://arxiv.org/html/2412.20895v1)将 16-shot 学来的 CLIP 模块直接挂到对应的新底座，受测多种方法会退化；ContCoOp 以类别 embedding 调节 learnable context，减轻受测漂移。既有模块可加载仍不等语义兼容；这里只比较所测 CLIP 转换及其评价集，不保证不同架构、tokenizer 或预处理升级可安全替换。

### [Plancraft: an evaluation dataset for planning with LLM agents](https://arxiv.org/abs/2412.21033v1)

[v1 §3.1–3.3、§5、Tables 2–3](https://arxiv.org/html/2412.21033v1)用已知 crafting 规则建最短路径对照，并将 oracle 检索与规划能力分开；一部分样例故意缺关键材料，让系统还要判断是否能完成。模型在文字/视觉观察、工具和中止权各设置下分别计分，打开中止选项会让较小模型的总成功率反退。诊断只依赖固定规则与工具可用性，不把 oracle 提升外推成一般搜索、RAG 因果或真实规划保证。

### [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036v1)

[v1 §3–4/Limitations](https://arxiv.org/html/2412.21036v1)用结构描述、可编程图形渲染、任务生成把几何属性与问题绑定，在 21 个所测多模态模型上看不同切片，再检验以所生成数据训练的有限迁移。符号场景空间、渲染和题型分布受构造控制；保留为对评价变量有控制的诊断，而不是所有视觉问题都能以此排序。

### [HumanEval Pro and MBPP Pro: Evaluating Large Language Models on Self-invoking Code Generation](https://arxiv.org/abs/2412.21199v1)

[v1 §3–5、Tables 1–2、App.D](https://arxiv.org/html/2412.21199v1)按基础题构造要求重用基础逻辑的扩展题，迭代生成参考实现/test 并人工核验。主结果表 2 比较多模型 pass@1，但新题的测试、难度及长度也变化，不能全归因于模型“不懂复用”；范围是作者的 Python 题型。没有把分数直接用于任意仓库可靠性。

### [HADES: Hardware Accelerated Decoding for Efficient Speculation in Large Language Models](https://arxiv.org/abs/2412.19925v1)

[v1 PDF §III–VI、Fig.1–3、Table I](https://arxiv.org/pdf/2412.19925v1)在小规模 draft/target 取得 logits 后，以片上缓冲和流水逻辑完成验收部分；编译整模型到 RTL 的尝试未实现。Table I 是既有软件路径中多种 draft 长度的吞吐，Fig.2–3 是 GPT-2 124M/XL 组合的验证阶段吞吐、仿真或工具估算的功率，与实测通用设备功率口径不同；不合并倍率。§VI 明确只有解码过程的子阶段被测试。不以局部逻辑速度批准整机加速、ASIC 交付、任意采样分布或市场规模。

### [SyncDiff: Synchronized Motion Diffusion for Multi-Body Human-Object Interaction Synthesis](https://arxiv.org/abs/2412.20104v1)

[v1 §3–5、Fig.1、App.A.3](https://arxiv.org/html/2412.20104v1)：个体轨迹是节点、相对轨迹是边，并按频率表示运动；每隔指定去噪步加入显式同步，不能从训练分布自动保证采样中相对位置一致。§5 的四类数据与相应同步消融支持受限生成质量/配合改善，推理更新时间、全体几何冲突及未见组合都需再验。它生成拟合的动作序列，不负责物理提交。

### [Multimodal Variational Autoencoder: a Barycentric View](https://arxiv.org/abs/2412.20487v1)

[v1 Method、Prop.1、App.A/B](https://arxiv.org/html/2412.20487v1)将聚合各可见模态的近似后验写成加权重心目标；正反 KL 对应已有混合/乘积专家，2-Wasserstein 则提供保留分布几何的不同选择。有效 ELBO 的结论受正文凸性等条件限制；MNIST-SVHN-TEXT 等多模态对照只支持所测生成一致与表示，不表示不可靠模态、任意缺失分布或大模型都已解决。

### [Enhancing Table Recognition with Vision LLMs: A Benchmark and Neighbor-Guided Toolchain Reasoner](https://arxiv.org/abs/2412.20662v1)

[v1 §3.4、§4–5、Table 5](https://arxiv.org/html/2412.20662v1)先在低质图像对照定位识别瓶颈，再按相似输入检索使用轻量视觉工具的轨迹，供规划、反思与路由；同一类输入过去选得好不是本次链一定可用。PubTabNet、SciTSR 与 WTW 不同任务/标签口径，WTW 仍有专门轻量基线取胜，其余项不拼通用平均。只保“相似度可提出工具候选，专用视觉基线仍必要”的局部验证。

### [Exploring and Controlling Diversity in LLM-Agent Conversation](https://arxiv.org/abs/2412.21102v1)

[v1 §2–4、Tables 2–3](https://arxiv.org/html/2412.21102v1)在生成前从分块 prompt 减少所提供信息，与温度/采样拆开测试；先产生不同轨迹，再用未提供信息检查一致性。删 Memory 有较强的多样性影响，但相似度分数、模拟场景和纠正器受同类模型/数据限制；额外校验调用计费，不能用更不同的对话声明合作完成率或记忆一致性已保证。

### [Distributed Mixture-of-Agents for Edge Inference with Large Language Models](https://arxiv.org/abs/2412.21200v1)

[v1 §II–IV](https://arxiv.org/html/2412.21200v1)把请求本地队列与协作节点的 gossip 分开建模。别人附带的任务会改变本地到达工作量，故参与者、通信/服务时钟与转接策略都进入稳定条件。数值队列例与 AlpacaEval 2.0 的回答评价是两部分，回答偏好不能证明队列尾界；结果不覆盖异构网络抖动、隐私、拥塞时的负载或部署 SLO。

### [Plug-and-Play Training Framework for Preference Optimization](https://arxiv.org/abs/2412.20996v1)

[v1 §3–4、Tables 1–2](https://arxiv.org/html/2412.20996v1)先用模型多次答同题估计答题分布，用难度相关权重乘入偏好训练；还要为生成偏好对和真值判断付费。GSM8K、MATH/MetaMath 的模型选择与生成正确/错误样本率会改变权重，所测对照支持一种受限工作点，既不证明难题更有价值，也不把 pass@k 当学到了稳定的课程机制。

### [Maintain Plasticity in Long-timescale Continual Test-time Adaptation](https://arxiv.org/abs/2412.20034v1)

[v1 §3.2.1–3.2.4、§4、Tables 1–3](https://arxiv.org/html/2412.20034v1)观察连续无标签适配下的输出翻转变化，超过设门才衰减当前参数并混入源初始化，而不是固定频率或完全清空历史。CIN-C、CIN-3DCC、CCC 的污染流与消融支持可塑性下降及退化切片；label flip 是代理而非真实漂移。后出的 [v2](https://arxiv.org/abs/2412.20034v2) 于 2026 年撤回该版本并指向 [新版稿](https://arxiv.org/abs/2602.06328)，通知没有指出 v1 实验失效；新版摘要仍描述翻转信号和自适应重置，不继承其协议及结果。只记录可取得的历史 v1 证据，不收撤回的 v2、不另计新版、不写 Books。

## 5. 缺口与下一步

以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言；取得对应原件后才定点重开。
- **SWE-Gym 首公开：** [arXiv v1](https://arxiv.org/abs/2412.21139v1)可限本窗，但 12-27 的[作者快照](https://github.com/SWE-Gym/SWE-Gym/blob/e7580c5ecb8006f890b711db677c5ebb00b59db7/README.md)已有可取得的同核心正文，[作者发表页](https://xwang.dev/publications/)又指向更早发布讨论。提交时间及今日可访问不是当日已公开；待日期可核的作者首发或快照公开凭据，不重列该 arXiv 事件为首发。
- **arXiv 历史公告：** 待恢复本窗日期标签明确的官方列表/寄送件或可界定特定事件的原件，以补 v1 跨日及后续变更覆盖的修订。不能用当前 OAI/DOI 条数作无遗漏断言。
- **具名 arXiv 日期保留：** GFormer/NxFP/GaLore+/Vitron 的 v1 公告区间跨日；[2408.09503v2](https://arxiv.org/abs/2408.09503v2)新增 Pythia 规模消融及数学 CoT 切片，[2412.12544v2](https://arxiv.org/abs/2412.12544v2)改变 P-UCB Eq.5 分母并补实验预算，两者 OAI 是 UTC 日级更新，不能直接当北京时间公告日。定点重开需官方 New/Replacements 原件、寄送件或已确证的同一正文作者发布；未用它们做正面证据或 Books。
- **机构历史切片：** Google 公开论文目录、Z.ai 研究页及 MiniMax 年末编年的日级边界未恢复。只在对应年末索引、带时间的具名研究入口或足以界定的发布原件出现时定点补，不使用搜索排序或后续版本反推。Z.ai 的 GLM-Zero-Preview 可见说明不足准入，已有日期分歧不构成其自身的材料请求。
- **用户停查：** 腾讯混元整组及 Google/OpenReview 特定家族不访问、不恢复替代件；仅用户解除后定点重开，不作为正面证据、Books 或覆盖依据。

## 6. 复核

复核者：`/root/jan01_independent`（非日报及 Books 作者）。

结论：通过

复查 33/33 个候选的官方 v1 历史与 DataCite 日期链，读回 32 个 v1 HTML 与 HADES v1 PDF 的必要章节；复现 4 查询的 181 次命中与去重后的 145 个发现身份，抽查范围外、旧稿、撤回与具名重要修订的排除及日期边界。纠正 TokenRing 拓扑、Certaindex 测试集调门、EdgeRAG 首次全编码、QDEC 反例及三项证据定位；复核了 Maintain Plasticity 仅保留历史 v1、不采用撤回版与新稿的处理。写后核完 Ch22、Ch56、Ch76、Ch49 的对应段及前后衔接。未复现实验、未重扫全部历史目录或接触停止项；保留 §5 的时间和档案限制。V3 结构及 `git diff --check` 通过。
