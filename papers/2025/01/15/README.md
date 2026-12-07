# Daily Research — 2025-01-15

**规范：** V3
**窗口：** 2025-01-14 ～ 2025-01-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:09:22+08:00

## 1. 结论

这一天的明确增量不只是发布新模型：Qwen 的数学 PRM 对照表明，固定候选池上选对终答，与识别首个错误步骤是两项不同验收。续写采样能估计给定策略还有多少机会答对，但增加样本数不会把这个量变成当前步骤正确性。

另外，两种 KV 缓存工作解决不同代价：Mell 在 GPU 间选择搬完整状态还是用 token 重算，目标是避免增长中的 KV 把单个 worker 撑满；MPCache 在既定半诚实威胁模型下要先算清密态状态选择自身的延迟和通信，不能照搬明文路径的裁剪收益。二者均不支持无成本地省下缓存。

13 个具名材料家族已确认落在本窗并完成独立复核：1 项深入审阅、12 项标准审阅。仅 Qwen PRM 的估计对象与双重验收进入 Ch31，并通过写后复核；其余保留在日报。缺失的历史来源及无法确定归属的条目已隔离，不算零命中。

## 2. 来源覆盖

原始查询、实际停止与时区换算见[发现记录](../_sources/daily-20250115/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 和 [历史发布日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)；1 月 14 日 Scheduled Tasks beta 是产品功能，未披露本次研究所需的执行协议或失效证据。 | 已检查 | 现行帮助页的限制不倒归至历史 beta。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment Science Blog 的 January 2025 段](https://alignment.anthropic.com/) 的 1 月 10 → 21 日两侧原文，补官方域的日期/主题。 | 已检查 | 现行 Research 首页不是完整历史日记录。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 相关条目日期 1 月 8 日 → 17 日，[Blog 第 8 页](https://deepmind.google/blog/page/8/) 跨 2024 年 12 月至 2025 年 2 月；[Google Research 一月 Blog](https://research.google/blog/2025/01/) 最早 1 月 16 日，[Publications](https://research.google/pubs/) 补官方域日期/主题检索。 | 受阻 | 其余目录和日期主题已检查，指定家族按授权停查；可见出版目录不是历史快照。 |
| SRC-META-AI | [Meta AI Research](https://ai.meta.com/research/) 和 [Meta AI Blog 第 12 页](https://ai.meta.com/blog/?page=12) 主栏 1 月 8 → 14 → 22 日；14 日是用既有 Llama 的临床场景案例，按范围排除。 | 受阻 | 当前页与日期补检不恢复 FAIR 当期论文目录，Blog 范围仍有效。 |
| SRC-QWEN | [Blog 第 4 页](https://qwenlm.github.io/blog/page/4/) 尾部 1 月 14 日 [PRM 首发](https://qwenlm.github.io/zh/blog/qwen2.5-math-prm/)；与 [Lessons v1](https://arxiv.org/abs/2501.07301v1) 联合，旧 ProcessBench 判重。 | 已检查 | 模型仓库 `createdAt` 不等于对外开放时分。 |
| SRC-DEEPSEEK | [API Changelog](https://api-docs.deepseek.com/updates/) V3（12 月 26 日）→ R1（1 月 20 日）；[App 官方公告](https://www.deepseek.com/news/deepseek-app/) 1 月 15 日不代独立应用商店上架记录。 | 已检查 | 没有把产品上架线索当模型机制更新。 |
| SRC-MOONSHOT | [Kimi 开放平台变更](https://platform.kimi.com/blog/posts/changelog) 1 月 13 日 vision-preview → 2 月 17 日，结合 [研究 Blog](https://www.kimi.com/blog/) 的 1 月 20 日 k1.5、[MoonshotAI](https://github.com/MoonshotAI) 及目标日研究补检。 | 已检查 | 未取得本窗新增模型/系统机制的证据。 |
| SRC-TENCENT-HUNYUAN | 用户要求整源停查，未访问门户、仓库及镜像。 | 受阻 | 授权边界，非空命中。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 实际可见历史最早分别 2025-12-09、2025-09-30；[官方历程](https://www.zhipuai.cn/zh/about) 和限日 GLM/训练/推理/Agent 补检。 | 受阻 | 未恢复 1 月 14 日相应历史论文/发布目录；没有将现行入口可读等同本窗没有事件。 |
| SRC-BYTEDANCE-SEED | [研究目录](https://seed.bytedance.com/en/research) 及论文/博客按 2025 正序的第 1 页；APT 目录归属 1 月 14 日但链接的同核心 arXiv v1 在 1 月 15 日公告。 | 已检查 | 论文接口有不返回列表的空壳变体；用同请求的保存原响应确定地跨过目标日。未找到 1 月 14 日独立全文，详见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 和 [研究目录](https://ernie.baidu.com/zh/research/)，补官方域模型、训练、推理主题。 | 已检查 | 现存官方页不提供逐日历史目录。 |
| SRC-XIAOMI-MIMO | [MiMo 初代仓库](https://github.com/XiaomiMiMo/MiMo) 和[初代原报告 v1](https://arxiv.org/abs/2505.07608v1)；春季发布晚于本窗。 | 不适用 | 本窗早于该研究源。 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog) 与 1 月 12 日 [I2V-01-Live](https://www.minimax.io/news/i2v-01-live-release)、1 月 15 日 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 前后日期锚点。 | 已检查 | 前后发布均不作为本窗证据。 |
| SRC-ARXIV | 同期官方公告排期 + DataCite 四组题域页均到第 1/1 页，再按 cs.CL/cs.CV/cs.DC/cs.IR 月列表与具名标题校验；具名论文重开 arXiv v1 与 DOI，不用后改稿替代。 | 受阻 | 当期历史日列表过 90 天不可还原；月列表、首登记不覆盖旧 ID 的修订/撤回与三个跨日边界，见 §5。 |

按需：已查 [ICLR 2025 官方时间表](https://iclr.cc/Conferences/2025/CallForPapers)（录用决定 1 月 22 日），不把论文后来的会议信息当本日发布。只根据确有线索的版本或项目定点恢复，不扫描每周源或全会投稿。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The Lessons of Developing Process Reward Models in Mathematical Reasoning v1](https://arxiv.org/html/2501.07301v1) | 2025-01-14 | 区分续写终值和当前步正确性，以续写终值信号与逐步评审在错误位置上的共识筛标签并用双指标验收；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31：Process Reward 证据强度](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) |
| [Mell v1](https://arxiv.org/html/2501.06709v1) | 2025-01-14 | 按链路与接收端重算成本选择 KV 或 token 迁移，并联合在线放置和迁移次数；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MPCache v1](https://arxiv.org/html/2501.06807v1) | 2025-01-14 | 在密态选择昂贵时把静态淘汰、查询感知动态选择和跨层复用联选；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Ultra Memory-Efficient On-FPGA Training of Transformers via Tensor-Compressed Optimization v1](https://arxiv.org/html/2501.06663v1) | 2025-01-14 | 双向张量收缩和片上状态布局共同显著改变端侧训练可行性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Breaking Memory Limits: Gradient Wavelet Transform Enhances LLMs Training v1](https://arxiv.org/html/2501.07237v1) | 2025-01-14 | 以固定小波压缩 Adam 状态、保留细节旁路并实测压缩等级与吞吐相反的压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LEO v1](https://arxiv.org/html/2501.06986v1) | 2025-01-14 | 先做各视觉嵌入的适配，再按 tile 交错融合，区分通道组合与 token 布局；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Can Vision-Language Models Evaluate Handwritten Math? v1](https://arxiv.org/html/2501.07244v1) | 2025-01-14 | 同题换媒介对照将手写感知与定位、修正推导错误分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RoboHorizon v1](https://arxiv.org/html/2501.06605v1) | 2025-01-14 | 将语言生成的子任务稠密奖励与多视角关键帧表征分工，改变稀疏长程控制的训练信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MiniRAG v1](https://arxiv.org/html/2501.06713v1) | 2025-01-14 | 用实体与原片段构成异构索引，让较小生成模型通过可导航拓扑补足语义排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Imagine while Reasoning in Space: Multimodal Visualization-of-Thought v1](https://arxiv.org/html/2501.07542v1) | 2025-01-14 | 把离散视觉 token 放入可复用的中间状态，引入码本邻域损失以降低滚动图像劣化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Training-Free Motion-Guided Video Generation with Enhanced Temporal Consistency Using Motion Consistency Loss v1](https://arxiv.org/html/2501.07563v1) | 2025-01-14 | 在指定采样步用帧间中间特征相关损失改 latent，替代部分场景的专门训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Audio-CoT: Exploring Chain-of-Thought Reasoning in Large Audio Language Model v1](https://arxiv.org/html/2501.07246v1) | 2025-01-14 | 把音频链式推理按难度分层，指出简单样本的增益不能代表难题；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Enhancing Image Generation Fidelity via Progressive Prompts v1](https://arxiv.org/html/2501.07070v1) | 2025-01-14 | 让全局与局部描述走不同深度的条件注入，比较区域条件模块对位置与语义控制的作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [The Lessons of Developing Process Reward Models in Mathematical Reasoning v1](https://arxiv.org/html/2501.07301v1)

精确 v1 的 §2 / 表 1–2 对 Qwen2.5-Math-7B-Instruct 生成的固定每题 8 候选，比较由 MC 硬/软标签和人标 PRM800K 训练的 PRM。Best-of-8 选优没有跨过多数投票，首错定位则拉出明确差距：ProcessBench 报告的平均 F1 为 MC 40.2 / 40.2、人标 PRM800K 56.5；不能由这些不同训练集对照估计人标的纯因果增量。§3.1.3 用同批约 860K 轨迹的 MC 与 LLM 评审首错位置做一致过滤，保留约 40%，留下的集合表现比原 MC 更好，接近 LLM judge 的 ProcessBench 表现；BoN 的变化较小。一致既不是独立监督，也可能过滤掉难例，成本包括生成续写、外部打分、丢弃覆盖和独立抽查。

§3.2 图 6–9 提供两个易混淆分层：正确终答中仍有错误推导；部分 PRM 的最低步分集中于末步，末步分或其他聚合得分相近时不能推定它确实读懂了正确的推理。固定候选里的终答选优仍是有用的服务目标，但想采用逐步判错必须独立验收首错、无错与终答正确却过程错误的人口，不能用同一终值兼任标签与证书。§4 及 [Qwen 1 月 14 日发布](https://qwenlm.github.io/zh/blog/qwen2.5-math-prm/)只支持其数学题集、模型与评测设置；不证明换 task/selector 也成立、真实在线 RL 收益或严格证明。没有核权重执行或复现。

只在 [`TRAIN-RLHF` Ch31](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) 原有有限样本证据强度和后续多准则段之间加入构念、筛选、双验收；Ch32 的 prefix value 定义及 Ch66 已有验证器评估不重复写。

### [Mell v1](https://arxiv.org/html/2501.06709v1)

§III–VI：同一模型在多个 GPU worker 上，KV 占用随 token 增长；接收端压入新请求之前要考虑已有/未来 cache。搬完整 KV 省重算但按 cache 大小支付传输；移动 token 后重建可降低链路字节，但会在接收端消耗 prefill 算力并影响同批解码。算法用 profile 比较两路，并在线装箱、控制迁移次数。§VIII 为 vLLM + Ray/Gloo 原型；LLaMA2 7B/13B，LMSYS-Chat-1M/WildChat 对话长度放大 10 倍，Poisson 及 Azure trace 到达。用 8 张 RTX 4090 24 GB 和 4 张 A100 40 GB、节点内 PCIe 4.0/节点间 10 Gbps 采迹后，较大集群部分是由 trace 驱动模拟；省 GPU 与提高利用率的结果不是实测生产容量。精度与跨场景并行配置不全披露，不能外推迁移正确性或尾 SLO。仅作历史方案与成本敏感性对照，不由该原型新增通用 Books 合同。

### [MPCache v1](https://arxiv.org/html/2501.06807v1)

§3–4：静态阶段一次删低重要度 token；解码时查询感知地选保留状态，使用近似相似度、层级 KV 聚类及跨层索引复用摊销昂贵的密态选取。§5.1–5.4 的精度以 LongChat-7B-V1.5-32K / 多个 LongBench 任务在 A100 80 GB 上评估，并有其他模型的小范围对照；效率在 SecretFlow SPU v0.9.1、PUMA 协议和 LAN、缩到 1024 embedding 的结构代理上比较。明文动态裁剪策略在该协议下直接移植可能反增延迟及通信，解释了为何静态+动态而非仅减全量注意力；两套质量与效率试验不是同一个全尺寸 7B 端到端协议。安全范围是作者声明的半诚实设定且参与方预知模型结构和裁剪数；不证明恶意参与方安全、零泄露、所有工作负载同精度。局部私密部署取舍仅报告，不外推为一般明文 KV 裁剪策略。

### [Ultra Memory-Efficient On-FPGA Training of Transformers via Tensor-Compressed Optimization v1](https://arxiv.org/html/2501.06663v1)

§III–V 先把大表和权重表示成 tensor train，再改变两个方向的收缩顺序和中间量驻留；前向/反向/更新的可行性由训练全程哪些中间量和梯度能放片上决定。同一个小 Transformer 阶段重排能让并行流水复用状态，不只是缩模型文件。§VI 表 II–III 的 ATIS 输入 32、batch=1、SGD、FP32、2–6 encoder blocks，在 Alveo U50 / Vitis HLS 2023.2 / 100 MHz 上对照未压缩 PyTorch；RTX 3090 的未压缩显存基线与张量训练能耗比较是两个不同参照。§VII 明确这是先导研究；高 rank/长序列、片上容量、接口、重构执行时间和稠密 GPU 的不同优化均收费，没有证明训练大模型或跨批规模的可行性。保端侧硬件例证，仅报告。

### [Breaking Memory Limits: Gradient Wavelet Transform Enhances LLMs Training v1](https://arxiv.org/html/2501.07237v1)

§3.3、§4.1–4.3：将梯度用固定小波分成近似与细节系数，Adam 一阶、二阶状态只在近似空间维护，再用本步细节系数补回更新；这不是冻结权重，也不是给全尺寸 Adam moments 做无损压缩。主要取舍是少持久状态 vs. 每步变换和临时状态。§2/C4 LLaMA 60M–1B，在 1B 的按表同一 13.1B-token 设置，Haar-2 与全秩 Adam 验证困惑度分别 13.50/16.10，括号内 4.38G/7.80G 是作者估计内存；与 GaLore-1/4 的估计配置相同但不能概括到所有优化器。表 4 的 350M 从 Haar-1 到 Haar-5 的估计 optimizer 内存下降而单 GPU token 吞吐也下降，不能用少状态保证更快；部分外部基线为文献引用，理论收敛、硬件泛化和任意参数顺序未证明。早期预算对照仅报告。

### [LEO v1](https://arxiv.org/html/2501.06986v1)

§3.2–3.3：每个视觉 encoder 先各自对齐语言 token 空间，再对每个自适应 tile 交错各编码器 token，与未对齐就混合或沿通道压在一起不同。§4.4 表 5–7 的 InternViT-300M 与 SAM-ViT-Large 消融在每 encoder 256 视觉 token 的配置比较冻结/解冻、单/双编码与序列/通道融合；该设定序列融合胜出，且在固定两帧的 LingoQA 加 tiling 提升指标，但多编码器和多 tile 会增加 token 或算力，不能断言在等上下文/等 FLOPs 或别的融合方案都更优。§4.6 对单图除全局图之最多六块以及多图输入资源有限。仅作为多编码器布局和分辨率的负担对照。

### [Can Vision-Language Models Evaluate Handwritten Math? v1](https://arxiv.org/html/2501.07244v1)

§3 基于 609 个中学数学题构造逾 2200 个受扰动轨迹，横跨计算、概念、符号、书写四类；§4–5 将发现、定位、修正分别测试，且在同一题/解对中比较手写图片、LaTeX 排印图和 LaTeX 文本。图 4 的定位结果随视觉负担减轻而整体改善，换成文本增量最大，排印相对手写是较小的平均改善。这个对照识别了输入媒介是混杂来源，不从三个处理组估计模型内部 OCR 模块贡献，也不证明一切错误都是感知导致。学校题、人工扰动、单/双调用、图像清晰度及表现工具与真实应用并不等价。只作评价构造的局部证据，不从评分较优推导替代教师或普遍符号推理安全。

### [RoboHorizon v1](https://arxiv.org/html/2501.06605v1)

§III–IV：语言模型提出分阶段密集奖励，多视图带关键帧发现的 MAE 支持世界模型；规划和控制并不使用语言输出代替反馈。§V 表 1/图 6：RLBench 4 短 6 长、FurnitureBench 3 长，每视角 50 个专家示范、5 个种子，训练可有多视图、控制只消费前向视图，FurnitureBench 低随机初始化。SPA 基线用语言奖励也改善，联合方案的长程均值更好，但消融在一些物品稀疏或干扰高的具体任务上反而更好，两分支不能在所有场景都被当作有效；短程比较的摘要和正文给出的数字还不同，不采用倍率。不能推实物部署、实时安全或语言奖励能替代环境验证。仅报告受限训练信号和相称反例。

### [MiniRAG v1](https://arxiv.org/html/2501.06713v1)

§2 让 text chunks 和实体共同成图，先做轻量 query/entity 匹配，再按拓扑路径找到支持片段，保留原始文本给生成器。§3 表 1–2 对比 NaiveRAG/LightRAG/GraphRAG 与自身描述索引、去边、去 chunk 节点变体；chunk 1200 token、overlap 100、top-k 5、6000-token 预算，作者数据含面向端侧短文档的 LiHua。替换成依赖更强语义生成的索引或丢边/片段会伤害部分质量，不能泛化到任意图构建、所有数据或在线并发；图抽取和维护、检索以及生成均仍付费。这里的存储量不是显存或总开销，本日仅报告该局部索引取舍。

### [Imagine while Reasoning in Space: Multimodal Visualization-of-Thought v1](https://arxiv.org/html/2501.07542v1)

§2 把文本行动描述与预测的下一步图像状态交错生成；两种 tokenizer 固定，词表交叉熵之外，对图像预测加上以视觉码本相似度衡量的 token 损失，避免邻近图像 token 被当作同样远的错误。§4–5 对 Chameleon 系的 Anole-7B 以 LoRA 训练，在 Maze/MiniBehavior/FrozenLake 等构造任务比较 CoT 与 MVoT、加入/移除 discrepancy loss；表 3 的去损失消融使视觉状态质量和部分任务准确度下降，但 FrozenLake 视觉精确性没有同口径自动度量。表 4 两方法取并集是事后 oracle 上界，并非实现可部署的 selector；视觉状态依旧可能漂移且需要编码、生成和验证预算。仅报告离散图像中间态的窄证据，不把它当真实环境或模型内在推理过程的验证。

### [Training-Free Motion-Guided Video Generation with Enhanced Temporal Consistency Using Motion Consistency Loss v1](https://arxiv.org/html/2501.07563v1)

§3 / 算法 1 从参考视频的扩散中间特征提取帧间位置相关图，当作可软匹配的运动表示；在指定的 denoising 步向 latent 对该相关图的偏差反传，不更新生成器参数。§4 将轨迹任务的 VideoCrafter 与参考视频任务的 ZeroScope 分开，分别用相应同源基线；同 prompt 的轨迹指标、CLIP 域指标和 25 人成对偏好不是同一质量目标。原文默认轨迹/参考视频分别用 50/30 个 guidance 步，默认覆盖对应运行的去噪步；算法并不要求所有配置这样做。初噪准备、提参考特征和运行期梯度都付费，省训练并不代表实测总成本低，也不证明遮挡时软视觉相似度是物理运动真值。仅保留局部无新训练的生成控制结果。

### [Audio-CoT: Exploring Chain-of-Thought Reasoning in Large Audio Language Model v1](https://arxiv.org/html/2501.07246v1)

§3–4 的对照使用 Qwen2-Audio-7B-Instruct、MMAU 公开 1000 道多选，分声音、音乐和语音，除 self-consistency 组外采用贪心解码；表 1 区分原评测答案解析和作者 baseline，图 2 对信息抽取与推理分别按难度划分。有些提示方法在简单与中等组受益，却不能改善或损伤困难组；图 3 按方法/音频域的长度相关性不是在保持题目、提示和解码预算不变时增加长度的因果效应，语音组也有反例。只有单模型、任务选择和评估协议的条件反证，不据此决定普遍 test-time scaling 或模型退出准则。

### [Enhancing Image Generation Fidelity via Progressive Prompts v1](https://arxiv.org/html/2501.07070v1)

§II 在一个 DiT 管线先用语言模型拆出全局场景和局部细节描述，再把分区域的条件注入不同深度的注意力。新增选择是“哪个位置/层消费哪种粒度的条件”，并非单纯把提示变长。§III 图 5–6 用双区域 Couple 参照，并将区域注意力逐渐从零替换到全部 39 层；示例支持该管线能改善多物体摆放及颜色—对象匹配，但与替换数量、提示拆分和模型一起变化，不能证明所有 DiT 的浅层/深层分别必然只负责细节/布局，或已在相同条件成本下普遍获益。LLM 生成区域提示、分区与推理注意力仍付费；只作为局部条件注入选型的例证，不作 Books 中的一般层功能定律。

## 5. 缺口与下一步

以下为本窗终态保留项，均不用于正面证据、Books 或无遗漏断言；没有未完成的可执行项。
- 腾讯混元整源与 Google/OpenReview `FDruZlKWUb` 家族按用户指示停查；不请求指定 OpenReview 记录、门户或镜像，也不以其它渠道定点恢复。只有用户恢复相应授权后才按本窗重开。Meta FAIR、智谱未取得当期论文/发布目录；只有出现目标日的官方列表、快照或具体作者正文，再重核受影响主题。
- arXiv 日列表只保留近 90 天，本次替代材料只约束首登记。具名潜在入选稿 [Transformer²](https://arxiv.org/abs/2501.06252v1)、[MinMo](https://arxiv.org/abs/2501.06282v1)、[Utility-inspired Reward Transformations](https://arxiv.org/abs/2501.06248v1) 的官方排期最早界与登记最晚界跨日。需要历史报告主题公告、含 arXiv 身份的同期官方记录，或带足以落北京自然日的同核心作者正文才能重开。Sakana 官方 1 月 15 日文章是独立事件，不能缩小 1 月 14 日 arXiv 的跨日区间。

窗外交接：[Seed APT v1](https://arxiv.org/abs/2501.08316v1) 的已证 arXiv 公告归属北京时间 1 月 15 日，交报告日期 1 月 16 日；Sakana 的 [Transformer² 官方说明](https://sakana.ai/transformer-squared/) 同样标 1 月 15 日（是否有另一个更早的完整论文事件仍按上项）。Seed 目录仅有摘要和 arXiv 链接，只有取得明确带本窗公开日期的独立全文才重开本日 APT 先发问题；不阻塞已证窗外事件。

## 6. 复核

复核者：`/root`（独立于报告作者；分批准入、证据与整日验收）。
结论：通过

核对 14 个每日源实际范围：原始官方目录、可信存档、窄查和未获授权部分未混作同一种覆盖。核 13 个材料家族的精确 v1/DOI、主要证据和处置；Qwen 官方发布及论文只计一族，旧 ProcessBench 不重复；MiniRAG 的公开议题限为项目公开上界。MPCache 的代理开销、Mell 的小集群采迹与扩规模模拟、首错评估与终值选优、渐进提示的条件消融和音频难题反例均保留各自对照。独立抽检三项代表性排除的必要原证：TiEBe 的地区/时段人口与同源裁判、RAG Best Practices 的同评测人口构库、Guided Code 的调用预算失配；另核 ProcessBench 与 APT 的归并或窗外边界；抽检不意味着全月宽索引逐项确认。三项首公开日期跨界及当期论文目录缺失只按 §5 保留。V3 报告和本地引用检查通过，不代替上述语义复核。

Books 写后复核：Ch31 由 `/root` 写入；日报作者独立读回新增两段、紧邻的样本强度与多准则段、章末来源及 Ch30/Ch32 邻接职责。新增仅把既有估计精度与这次构念/覆盖边界接起来，没有把末步统计、共识或 PRM 泛化为过程正确保证，也不替换 LoRA 的参数适配及 PPO 的优势估计责任。
