# Daily Research — 2025-05-13

**规范：** V3
**窗口：** 2025-05-12 ～ 2025-05-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T22:29:23+08:00

## 1. 结论

首批有两项已定到当天官方发布：HealthBench 的评价增量是把开放式回答拆成可核对的评分项，再实际检验评分器与领域专家的分歧；Seed1.5-Embedding 的技术说明将检索训练的数据构造与固定的文档向量口分离。不能从这些结果推出医疗部署能力、完整 RAG 的答案质量或生产性能。

23 个候选家族：22 项标准审阅、1 项深入审阅；3 个事件依据机构日期，20 项依据 arXiv 精确 v1 联合日期。Ch26 补入小样本场景下以最近示教为对照、独立验收动作轨迹和任务结果的论点；2 项已有覆盖，其余 20 项仅报告。两个日期不能锁定的 World Model 家族及不可恢复的来源历史切片均已隔离，不计入候选，不支持覆盖完整性或 Books 结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [HealthBench 发布](https://openai.com/index/healthbench/)及原文；当窗模型/评价检索 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)可见摘要及官方域 05-12 摘要查漏，限 Claude 机制/可靠性/Agent | 受阻 | 可见主目录未给 2025-05 切片；无具名原文待判 |
| SRC-GOOGLE-AI | [Google Research 2025-05](https://research.google/blog/2025/05/)看 05-12 条目与紧邻边界，DeepMind Research、Google Publications 当日定点查漏 | 已检查 | Google Labs 当日具名材料可核；不把当前入口的无匹配外推成全库无遗漏 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)现有主页及官方域日期限定，限 Llama/开放模型与训练机制 | 受阻 | 历史日标签未在主目录恢复；无具名原文待判 |
| SRC-QWEN | [Qwen Blog 第 2 页](https://qwenlm.github.io/blog/page/2/)直接覆盖日期边界：04-29 Qwen3 后紧邻 06-05 Qwen3 Embedding | 已检查 | 当窗在这一档案切片未命中，不以其它日期的发布代替 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[API 变更日志](https://api-docs.deepseek.com/updates/)和当日仓定位；DeepSeek-V3 #802 是自动关闭旧 issue，R1-0528 不属于本窗 | 已检查 | 无已定位的其它在窗技术报告；不全扫 issue |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)看 05-06 长思考 API 与下条 07-11 的边界，并用作者仓限日期查漏 | 已检查 | 可见档案无区间内条目，未定位其他本窗研究正文 |
| SRC-TENCENT-HUNYUAN | 既有访问停止约束；本次未请求，不尝试替代路线 | 受阻 | 需用户解除限制或提供授权的当日官方切片 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)独立检查序列化目录止于 2025-12-07、已无后页；[发布说明](https://docs.z.ai/release-notes/new-released)最早条目至 2025-09 | 受阻 | 两个历史边界都未达到 05-12；无当日具体原文待判断 |
| SRC-BYTEDANCE-SEED | [Embedding](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled) §1–4；[Seed1.5-VL 技术页](https://seed.bytedance.com/en/seed1_5_vl)、首披露公告和 v1 公告边界 | 已检查 | VL 没有证明在本窗首公开的原件；不是同一 Embedding 家族 |
| SRC-BAIDU-ERNIE | [ERNIE 官方技术博客](https://ernie.baidu.com/blog/zh/)可取页与[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)定点，限 05-12 技术稿 | 受阻 | 博客提取未见历史日期；未确认本日具名技术原文 |
| SRC-XIAOMI-MIMO | [官方 Paper #08](https://mimo.xiaomi.com/)标 05-12；[04-30 作者卡原始提交](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-Zero/commit/f26fd3bb1209eff7d9181d65f7b221f211df9f83)已索引同报告，[arXiv v1](https://arxiv.org/abs/2505.07608v1)是窗后公告 | 已检查 | 目录日期不确证相对于 4 月的实质修订；不纳入 |
| SRC-MINIMAX | [英文研究页](https://www.minimax.io/blog)、[中文技术页](https://www.minimaxi.com/blog)与官方域日期查漏 | 受阻 | 可见博客未达 05-12；无具名研究原文待判 |
| SRC-ARXIV | [日期、两轮主题切片与逐篇原件](../_sources/daily-20250513/RESEARCH_20261122.md#arxiv-日期与主题范围)；每个入选条目核精确 v1、注册者与注册日期 | 受阻 | 两篇提前提交的 World Model 题摘，公告上下界跨日；仅作隔离保留，不当零命中或日期通过 |
| SRC-MLSYS | [会议日程](https://mlsys.org/Conferences/2025/Dates)和 [2025 正式论文集](https://proceedings.mlsys.org/paper_files/paper/2025)按 LLM serving/pipeline 定点查；LServe、FlashInfer 是已有正文的会议亮相，不重计 | 已检查 | 会议页日期是活动日期，不能证明卷中其余论文当天自身公开；virtual 入口限制不绕行 |
| SRC-TENSORRT-LLM | [#4218](https://github.com/NVIDIA/TensorRT-LLM/issues/4218) 05-12 发帖与维护者后续分诊，限 0.19.0 某路径的功能正确性 | 已检查 | 维护者建议分诊至上游，不是已验证的版本修复或新发布；未给普遍兼容性结论 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HealthBench](https://openai.com/index/healthbench/) | 2025-05-12 | 将逐项专家 rubric 的自动判断与专家间一致性比较，并分开观察重复采样下的最差分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部重标及尾部协议，不改变评审器误差的通用约束 |
| [Seed1.5-Embedding 技术说明](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled) | 2025-05-12 | 给出双塔检索中难负例和批内负例的错误梯度来源及过滤消融，影响负例池设计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者局部消融，缺独立迁移与部署证据 |
| [Bringing 3D shoppable products online with generative AI](https://research.google/blog/bringing-3d-shoppable-products-online-with-generative-ai/) | 2025-05-12 | 把商品 360° 展示从逐物体拟合场景换为条件视频生成，区分多视图展示与显式几何控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：厂商工作流，无可比数量对照 |
| [LiteLMGuard](https://arxiv.org/html/2505.05619v1) | 2025-05-12 | 在量化 SLM 前独立加入离线 prompt 分类器，局部度量拦截与误拒绝/端上延迟；2 + 1 + 2 = 5 | 标准完成 | 仅报告：防御侧评价不能替模型或应用安全验收 |
| [A Preliminary Study for GPT-4o on Image Restoration](https://arxiv.org/html/2505.05621v1) | 2025-05-12 | 把视觉好看的重绘移成受原图约束的修复先验，分辨感知分数与像素结构一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限图像任务对照 |
| [Looking Beyond Language Priors](https://arxiv.org/html/2505.05626v1) | 2025-05-12 | 用依赖视觉的 token 测开环生成对图像信号的利用，给出支路和监督的累加对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：诊断代理而非忠实 grounding 检验 |
| [Privacy-Preserving Transformers: SwiftKey’s Differential Privacy Implementation](https://arxiv.org/html/2505.05648v1) | 2025-05-12 | 对比分层 DP 训练与键盘端侧 rollout，显示离线预测收益可能被个性化路径掩盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：键盘负载及作者 flight 的局部反例 |
| [Adaptive Stress Testing Black-Box LLM Planners](https://arxiv.org/html/2505.05665v1) | 2025-05-12 | 把观测数据和措辞变化分开作防御性模拟评价，不将搜索所见故障当自然事故率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限模拟诊断，未验证在线处置 |
| [InstanceGen](https://arxiv.org/html/2505.05678v1) | 2025-05-12 | 为同类实例显式附着结构与属性，不让按类布局代替实例绑定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定提示与组件/搜索捆绑的有限对照 |
| [Assessing Robustness to Spurious Correlations in Post-Training Language Models](https://arxiv.org/html/2505.05704v1) | 2025-05-12 | 控制伪相关比例与类型，展示 SFT、DPO、KTO 的相对优势依赖任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留指定训练/分布条件的反例 |
| [Insertion Language Models](https://arxiv.org/html/2505.05755v1) | 2025-05-12 | 将位置与待插 token 联合决定，在不用预知缺口长度时允许生成、保留单步串行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 text infilling 对照 |
| [APOLLO](https://arxiv.org/html/2505.05758v1) | 2025-05-12 | 可信形式编译诊断把全样本重试缩为失败子目标，再验证重组 proof；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION`，[局部修复](../../../../books/part-07-agent/80-reflection.md#局部修复从证据差额定位到可恢复步骤) |
| [Sparse Attention Remapping with Clustering for Efficient LLM Decoding on PIM](https://arxiv.org/html/2505.05772v1) | 2025-05-12 | 将逻辑稀疏选择与 KV 的物理分簇、bank 排列一起设计，改变近存聚合的瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真配置的绑定结果，非通用 PIM 体系或延迟结论 |
| [Demystifying Diffusion Policies](https://arxiv.org/html/2505.05787v1) | 2025-05-12 | 指出小样本下扩散生成成功不充分证明学到新动作，须加最近示教对照并分开检验匹配与任务成功；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26 Demonstration 对照](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#demonstration-既是-context也可能成为-task-contract) |
| [MxMoE](https://arxiv.org/html/2505.05799v1) | 2025-05-12 | 在量化误差与专家调用频次约束下分配线性块精度，用 mixed GroupGEMM 才兑现局部加速；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 kernel 条件，不改写量化 artifact 验收 |
| [3D-CAVLA](https://arxiv.org/html/2505.05800v1) | 2025-05-12 | 深度表征与裁剪输入的组合对已见/未见任务有不同证据，约束 VLA 感知验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：v1 仿真与有限组件对照，不采用后版实机宣称 |
| [Increment-Calibrated Caching](https://arxiv.org/html/2505.05829v1) | 2025-05-12 | 复用去噪中间状态时补上估计低秩增量，明确近似等计算预算下的质量差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个 DiT 模型/采样器的作者对照 |
| [Elastic Weight Consolidation for Full-Parameter Continual Pre-Training of Gemma2](https://arxiv.org/html/2505.05946v1) | 2025-05-12 | 同一小模型续训上观察约束旧参数时的新语言/旧任务取舍，检验旧方法在 LLM 的条件边界；1 + 2 + 2 = 5 | 标准完成 | 仅报告：单模型/语料膨胀和超参选择限制 |
| [FloE](https://arxiv.org/html/2505.05950v1) | 2025-05-12 | 在受限 HBM 下以 expert 内/间压缩与预测预取同时减少搬运字节、提高重叠，并付质量成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定配置的单 GPU 实验，不展开成负载通用选择 |
| [Towards Developmentally Plausible Rewards](https://arxiv.org/html/2505.05970v1) | 2025-05-12 | 将交流任务回报与实际语言能力拆开，保留预训练前后不同的未迁移结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄游戏反例，非交互学习否定结论 |
| [Unilogit](https://arxiv.org/html/2505.06027v1) | 2025-05-12 | 用模型当前分布形成忘却目标，测忘却与邻域/普通效用的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可观测行为变化不是可证明删除 |
| [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/html/2505.06120v1) | 2025-05-12 | 保持同题拆分信息披露，再按重复轨迹分解能力上尾与稳定性，排查单轮均分看不到的交互失败；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[交互任务披露](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化) |
| [MonetGPT](https://arxiv.org/html/2505.06176v1) | 2025-05-12 | 将生成器的像素重绘换为有参数、可覆写的编辑操作，比较技能监督和直接参数回归；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定编辑工具与数据支持，不推通用计划有效 |

## 4. 证据与知识整合

### [HealthBench](https://openai.com/index/healthbench/)

开放式回复不宜只判断与单条参考答案的相似：05-12 首披露已经给出按会话定义的有正、负权重的二元评分项，以及自动评分和专家互评的对照，正文链接官方 PDF；后续 [arXiv v1](https://arxiv.org/html/2505.08775v1) §2、§6.4、§8.1（Table 5）用于核方法细节，不把 arXiv 日期回填为首披露日。

整体量尺有 5,000 段会话、48,562 个不同评分项；真正用于标定模型评审器的是 34 个共识 rubric 项的子集，产生 60,896 条逐项专家判定实例，不是 60,896 段独立会话。GPT-4.1 与专家核对、专家之间在重叠标注上互评；每项二分类用 macro F1，七个主题中模型五个高于作者加权后的专家平均、两个没有，作者还为该裁判搜索提示和微调规则表述。§6.4 的 worst-at-`k` 对同一输入的 `N` 条独立回复取所有 `k` 子集的最低分再均值，图 7 只到 `k=16`；它是该答复采样条件下的期望最差分，不是部署事故概率或单次均分。独立重复生成、专家重标、自动判分都要计成本；硬件、精度、并发和 SLO 不用于该评价结论。

`PLATFORM-EVALUATION-SYSTEM` 的[评审器误差分母与外推边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计)仍适用。此处仅保留共识子集与尾部的具体观测，不能推出专业人员可被替换、其他群体可迁移或任何医疗部署结论。

### [Seed1.5-Embedding 技术说明](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)

官方 05-12 技术说明 §1–3：同权重双塔中 query 带任务提示而文档不带提示，故可在任务间复用这一个模型产生的文档向量，不是旧/新编码器的索引互通。第二阶段同时用挖掘和批内负例，两条路径都会将实际上相关的文本误当负例，作者对过度接近正例的候选做过滤。§4 最后一幅检索消融及正文结论对比是否使用第一阶段、迭代挖掘、过滤、合成数据：作者报告过滤对英文通用检索尤其有影响，并指出中文没有使用合成数据，不能把英文与中文结果当成同一配方对照。精确阈值、种子、服务硬件/精度、并发和 SLO 未确认；不采用排名、时延或成本收益，把挖掘与重编码仍视为成本。没有证据说所有高相似负例都是错标；过度过滤可能删有用的区分样本，是需要本地验证的工程推断。

只记录该设计的作者消融；`AGENT-RAG` 的[条件表示与索引兼容边界](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)仍成立。不以该厂商技术样例替代目标 query、负例噪声和下游支持性验收。

### [Bringing 3D shoppable products online with generative AI](https://research.google/blog/bringing-3d-shoppable-products-online-with-generative-ai/)

发布当日的三代对照给出明确的信息接口差异：逐商品 NeRF 需要从少视图估姿并拟合场景；第二代还拟合场景，以视角条件扩散 prior 帮助外推；第三代用合成 3D 资产渲染的图片–360° 视频对监督 Veo，消费给定照片直接生成转台帧，不需要逐商品估精确相机姿态。减少的是这条展示路径的每件对象准备，不是零训练或已恢复可查询 3D state；背面无观测需要猜，产品页动画不能证明几何/材质准确。来源没有公开配平的成本、量化质量、硬件/并发或 SLO，不能把三代叙事当 benchmark。仅保 `MULTIMODAL-GENERATIVE-PARADIGMS` 条件化实例，不据此改写三维表示的定义。

下面 arXiv 条目的 05-12 为[精确 v1 提交＋公告最早界＋DataCite findable 的 registered 最晚界](../_sources/daily-20250513/RESEARCH_20261122.md#精确-v1-与日期的首批联合核验)的日级推断，不是拿提交日作公开日；其它版本不替换本窗结果。

### [LiteLMGuard](https://arxiv.org/html/2505.05619v1)

v1 §4.4、§5 Table 2，限防御性读法。小分类器在端侧生成前作独立的可答性判断，比较同一受测模型开启/关闭过滤器的评审分布；适用于部署不能调用云端防护的场景。负面代价包括 benign 误拒、额外延迟与防护分布漂移，评审器给的 unsafe 响应比例不能评出真实用户下风险，也不能从这组数据识别所有量化方法的因果影响。未提供本项目实际模型/设备的校准，保留 `PLATFORM-SECURITY` 的独立管控，未采纳攻击样例或测试执行细节。

### [A Preliminary Study for GPT-4o on Image Restoration](https://arxiv.org/html/2505.05621v1)

v1 §3–4、Figure 5、Table 1。直接重绘在三个数据集上可能视觉自然但结构错位；对照原图驱动的 Restormer 与加入 GPT-4o 生成结果作为特征先验的 Restore 路径。例 O-Haze 只有 5 张测试图，单独生成的 CLIP-IQA 0.757、SSIM 0.133，说明感知指标好与几何恢复一致不是一个命题；两者均不授权替换原像素。先验分支另付模型调用、融合训练与图像处理费用，不以本作者的 RTX 4090 训练设置推导远端生成延迟。只作 `MULTIMODAL-GENERATIVE-PARADIGMS` 局部条件对照。

### [Looking Beyond Language Priors](https://arxiv.org/html/2505.05626v1)

v1 §3–4 Tables 1–2。若长回答大部分 token 只靠语言先验可猜，整体 CE 难测视觉信号有没有被消费。作者用刻意视觉相关的 SpatialMM token loss 探针、在 LLaVA/Llama 3.1 8B 添加视觉监督与额外读出；Table 1 的 NTP 3.59→3.54（单加 VisualLoss）→3.48（再加 BlankTokens），再用不同图像编码器的 2.96 不是单机制效果。新增视觉数据、分支、编码器成本分开，累加对照不证明完全因果；相关 token 损失不等图像事实对齐和真实场景泛化。仅保 `MULTIMODAL-REPRESENTATION` 的局部诊断证据。

### [Privacy-Preserving Transformers: SwiftKey’s Differential Privacy Implementation](https://arxiv.org/html/2505.05648v1)

v1 §3.4–3.6 Figures 3–5、Tables 2–4。用通用语料先训、键盘输入数据做用户级 DP 微调的 4 层 4 头 Transformer，相对生产 GRU 需付模型体积与无状态缓存时的尾时延；作者离线 630 条输入样本逐词测时延，另做两周真实键盘 flight（每模型抽百万条输入事件）。Table 4 早期年龄切片 edit rate 7.34→7.21，后续切片近乎相同，不能把离线改善归为线上整体改善；作者提出个性化层可能覆盖静态模型增量，并无干预消融完全隔离此解释。词表、训练数据量不全相同，不推架构因果；隐私适用的用户/采样单位不能扩为整产品认证。只记录 `PLATFORM-SECURITY` 的有界案例。原稿署 2024-07 是文内稿件日期，不作更早公开证据。

### [Adaptive Stress Testing Black-Box LLM Planners](https://arxiv.org/html/2505.05665v1)

v1 §3–6。固定已有控制环境，分别检查数据观测退化与表述变化所造成的决策不稳；受限模拟说明这两类因素不能互相替代。评估者主动产生的困难条件不是自然部署分布，发现不稳的比例不能读成实际风险发生概率；适用性依赖模拟器代表性与策略在干净条件下可用。只留 `PLATFORM-EVALUATION-SYSTEM` 的防御性评价设计，不保存危险操作场景、提示或自动触发路径。

### [InstanceGen](https://arxiv.org/html/2505.05678v1)

v1 §3、§4 Table 3。以现成生成图作为结构初始化，用实例级约束在多物体间绑定属性，对照去掉检测器、改变初值选择等变体。CompoundPrompts 子集，Table 3 的去 seed search 行有分项占优，整体指标并不逐项改善；额外生成/检测/seed 选择与成图质量须分账。不采用“确保所有约束”结论，不把属性绑定当真实几何或服务收益；仅保 `MULTIMODAL-GENERATIVE-PARADIGMS` 的任务选择样例。

### [Assessing Robustness to Spurious Correlations in Post-Training Language Models](https://arxiv.org/html/2505.05704v1)

§3、§4、附录 A.3 Table 2。在同一任务设置下分别引入可诱导到错误规则的表面特征，或缩窄训练域，再改变 10%/90% 的伪相关比例；对照的是 LLaMA 3B、8B、70B 派生版在数学、受限遵循、文档问答上的 SFT、DPO、KTO。受限整数范围数学中 DPO/KTO 可比 SFT 更能泛化；复杂文档、指令的相对结果并不一致。对选择训练方案有意义的是任务、诱导类型和损伤方向的交互，而非方法排名；几种目标使用的监督形式也不同，不是充分等价的预算或任意自然域。各受限训练/偏好样本和按反事实切片回归都付费。相对于 `TRAIN-DPO` 的[偏好对事实校验](../../../../books/part-04-training-system/34-dpo.md#preference-pair-需要先验证事实关系)，这里只保留任务交互反例。

### [Insertion Language Models](https://arxiv.org/html/2505.05755v1)

§4、§5.2–5.4 Tables 2–3。常规 AR 固定追加路径，masked diffusion 可并行填已知槽；ILM 每轮联合决定插入空位与 token，以共享主干的二元停止头决定是否继续插入，不预先固定终局长度。作者分别从 LM1B 测试集删一段或多段（3,500 条测试序列）、TinyStories 删中句（3,300 条）测插补，只和普通 MDM 对比，未给专门训练的 AR-FIM 作基线。Llama-3.2-3B 作为 NLL 代理，LM1B 多段报告相对原文 NLL 差 +23.52 对 MDM +25.64；熵和输出长度分布同时改变，无条件 LM1B 的 NLL 仍落后 AR（4.67 对 3.94）。训练报告 4 张 A100；串行位置决策与状态重编码仍有成本，没有等服务 SLO 计时。该文本对照只补充 `MULTIMODAL-GENERATIVE-PARADIGMS` 的 Length/Commit 选择，不替代现有可编辑状态或固定长度分支。

### [APOLLO](https://arxiv.org/html/2505.05758v1)

§3–4、Figure 3、Table 1。先对整份 Lean 草稿验证，隔离失败子目标后才投给生成器或求解器，拼回后用同一个验证器重新检查。作者 miniF2F 的 Goedel-Prover-SFT：完整 proof sampling 的 25,600 预算 64.7%，局部 APOLLO 平均生成 362 条样本时是 65.6%；这是两种采样计数定义，不等于平均 token 或墙钟同口径，有 parser/求解器/重复重组成本。验证器只保证给定形式命题，不判断它是否正确编码了需求。在 [Ch80 局部修复](../../../../books/part-07-agent/80-reflection.md#局部修复从证据差额定位到可恢复步骤)已有“先定位证据差额，重开受影响状态，再由原 verifier 复验”的具体责任划分；这里是可信编译器提供局部失败的实例，不重复写章。

### [Sparse Attention Remapping with Clustering for Efficient LLM Decoding on PIM](https://arxiv.org/html/2505.05772v1)

§V–VI。token 级稀疏不等物理规律访问。按 KV 语义相似性成簇，在 near-memory 端将访问布局对齐到物理 bank，按 query 对簇中心选取实际参与 attention 的 KV；重聚类、写入和过粗选择的误差仍要计。LongChat-7B-v1.5-32K (LongBench 八个任务及 PG-19) 在同 token 预算对 Quest、InfiniGen、SparQ，前两层保留全 KV，每 128 decode steps 重聚类；性能独立用 DGX+AttAcc 的 HBM3/PIM 仿真。19–31% 是相对 token-wise sparsity 的 attention 层低延迟，不是生成服务或真实芯片验证，精度/并发/SLO 无法迁移。与 [Ch54 近存分支](../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)并列保留这份受限仿真，不从中签发部署方案。

### [Demystifying Diffusion Policies](https://arxiv.org/html/2505.05787v1)

v1 §3.2–3.4 Fig. 4、§4.1–4.3 Fig. 5 / Table 1、§6。先在少量示教下比生成动作分别到最近与次近训练轨迹的距离，不能只用其中一条相似来断言查表。再让查表示例用固定 encoder 在同一示教库找动作作为独立基线，对照扩散策略和简单 K-D tree，逐列保留分布内轨迹命中、实机闭环和分布外复现/拒绝。Table 1 中简单近邻与扩散均 100% 轨迹 Recall，却是 63.3% 和 100% 的分布内任务成功；一个被测的 ALT 配置也报告 100% 任务成功，不代表各种阈值或新任务均如此。Fig. 4 的一些分布外观测仍得到极近的回放，近不代表对；表中其它切片的检测/OOD 标签不要和完整闭环成功率合并。

这改变的是如何判断学到了新动作：在稀疏、重复的演示库里必须先问只回放最近轨迹会怎样，不能由成功单独读出模型的内部机制。更大示教库、多本体与真实安全性都未建立；真实感知变化、独立控制器及任务达成分别验收，不采用比速或通用安全结论。已在 [Ch26 Demonstration](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#demonstration-既是-context也可能成为-task-contract)补入一个基线段，位置在既有示教检索方法之后，未改变动作执行权。

### [MxMoE](https://arxiv.org/html/2505.05799v1)

§3–5、Figure 5、Table 3。为不同线性块的敏感度、激活频率及硬件吞吐同时分配精度；混合 GroupGEMM 必须消化不同数据类型。作者 RTX-4090 实验 only MoE block，attention 全精度，Wikitext-2 取 512/8,192 tokens 分析负载反转。短序列 W8A8 可能反输 W4A16；长序列 W5A5 相对 W8A8 在作者 expert-compute profile 最多 +29.4%，不含 gating、top-k、sort，不是阶段吞吐或线上 SLO。不同均值 bits 不等完全相同质量或全模型驻留；需要付 profile、搜索、校准、packing 和净服务回归。此证据补充 [Ch49 的 expert activation 校准责任](../../../../books/part-05-inference-system/49-tensorrt-llm.md#moe-的-calibration-identity-必须覆盖-expert-activation-distribution)，不把该分配器写成通用策略。

### [3D-CAVLA](https://arxiv.org/html/2505.05800v1)

v1 §3–4、Table 2，OpenVLA-OFT 加 depth 分支、叙述式指令与任务区域。已见 LIBERO 组件比较中去 depth 的 Long 从 96.1 降到 95.2，启用 TA-ROI 也只得 94.2，尽管联合方案在作者未见任务切片报告提高；两种人口不能合成“ROI 和深度总有益”。深度读取/校准、裁剪可能丢上下文、额外监督与动作回归是代价；不以窗后 v2 的实机和收敛声明补 v1。仅保 `MULTIMODAL-EMBODIED-VLA` 的仿真支持。

### [Increment-Calibrated Caching](https://arxiv.org/html/2505.05829v1)

§3–4、Tables 1–2。简单缓存复用近邻步中间激活，但误差会穿过迭代；ICC 用模型本身估计跳步增量的低秩校正，并针对 outlier channel 改变分解。以 PixArt-α、DPM、cfg=4.5 为例：naive cache（30 步、4.17T MACs）FID-30K 10.39，CA-SVD（26 步、3.94T MACs）9.29；步数和成本没有完全对齐，另有同 26 步、3.94T MACs 的 SVD 9.80，才是分解变体的就地比较。DiT-XL/2 使用另一采样/目标尺，不合并。采样器、分解校准、缓存重读、实际 wall time 与完整成本不由 MACs 代证。作为 `MULTIMODAL-GENERATIVE-PARADIGMS` 条件样例，不把少算等同推理交付。

### [Elastic Weight Consolidation for Full-Parameter Continual Pre-Training of Gemma2](https://arxiv.org/html/2505.05946v1)

v1 §3–4、Figures 2–4。Gemma2 2B 在 CulturaX 立陶宛语片段做全参续训，以权重重要性约束对照无/弱约束和不同强度；在作者语料上保留英语 perplexity 与测试数学能力，并在部分区间改善所测新语言指标。强约束又可能拖累新域答案困惑度。只有一个 LLM 与目标语言设置；度量及改写的语料、权重估计和搜索资源都需绑定，不能由相同 EWC 名称推出低成本或全域抗忘却。仅作 `TRAIN-PRETRAINING` 条件验证，而非新方法。

### [FloE](https://arxiv.org/html/2505.05950v1)

§3、§4.1 Figure 6、§4.2。对按需 offload 同时压缩专家块、预测即将调用的专家及块内可省部分，再用稀疏运算和异步搬运；命中、误预测重取与被截参数带来的质量损失须合算。作者 Mixtral-8×7B、RTX 3090（24GB 卡，Figure 6 约束 12GB）、64 核 CPU / PCIe4、ShareGPT、batch 1，五次重复的平均输出 TPS：相对 FP16 offload 的 DeepSpeed-MII 48.7×，相对 Mixtral-Offloading 2.60×，但仅达 HQQ INT2 GPU 全驻留分支约 91%。质量均值退化 4.4–7.6% 不是同质量对照；输入/输出多组长度须见 Figure 6，典型 64/256 属另一受控显存 Figure 8，不能贴到全部数字。无到达过程和服务 SLO，不能推广到等容量-质量-预算或多租户。对应 [Ch54 expert staging 已有的预测、带宽和误取责任](../../../../books/part-05-inference-system/54-gpu-memory.md#moe-expert-staging-可以消费时序与跨层激活相关性)；仅报告特定复合实现。

### [Towards Developmentally Plausible Rewards](https://arxiv.org/html/2505.05970v1)

v1 §5–7、Figure 3、Table 2。交流成功能作为局部信号，不等语言能力净改进。作者从随机模型开始的四个训练 run 没见该回报成功优化；微调预训练模型、改变通道惩罚强度（每配置三 seed）能改变回报和输出冗长，但在 LanguageTool 错误率和 BLiMP 未见改善，后者初始接近随机也限制检测力。显式语言监督、实际任务成功和预算须分验，不推出所有交互 RL 都无效。留作 `WORLDVIEW-WHY-MODELS-LEARN` 对奖励代理的反例。

### [Unilogit](https://arxiv.org/html/2505.06027v1)

v1 §3–4.5、App. D.2 Table 1。忘却样本的目标 token 被移向词表均匀水平，其它 token 仍继承当前模型的相对分布，再以自蒸馏对照其它忘却方案；重点是同一忘却强度附近，原有任务与相邻知识保留能否更高。MUSE-News Llama 2 7B 超参表展示随学习率变化的 Forget–Retain 组合，不是保留、忘却、回复流畅三者同时免费提高；其它数据、访问方式或重新学习有自己的验证负担。保存 `PLATFORM-SECURITY` 的可见行为取舍，不作为训练数据或权重中的记忆已删除的证明。

### [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/html/2505.06120v1)

§3–4、Table 1。Full 直接给全文，Concat 一次给澄清拆片而不混入助手的历史回答，Sharded 逐段揭示、有运行中的交互历史；这些是同源任务，不是等 token 或等对话成本。v1 研究六种生成任务、15 个 LLM；每题重复模拟，分别看均值、上尾 P90（作者的 aptitude）、P90−P10（不可靠度）。大幅退化主要出现于交互轨迹，Concat 的结果支持不能全归因于改写；过早输出方案、沿用已生成内容是作者诊断，不是每份真实对话的因果。模拟用户、任务筛选、终局评分与重复采样仍计费；版本内概述百分比口径不完全一致，保 Table 1 原对照，不拼汇总百分比。[Ch66 的披露时点与状态变化](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化)已经明确要求同一需求的完整参照、实际可见状态及独立检查，不需把模拟证据另写成通用规律。

### [MonetGPT](https://arxiv.org/html/2505.06176v1)

v1 §3–4、Table 1。将编辑操作限制为外部工具提供的可参数化变换，训练模型从改变后的图像理解操作，再产生可人工覆写的动作序列。PPR10K 的训练、Adobe5k 的外推对比中，同架构直接回归参数对照 SSIM 0.84，原方案为 0.90；直方图项反而 82.05 对 79.50，黑盒对照也在 LPIPS/PSNR 更优。不能把工具约束被执行、像素原物不被重新生成、图像效果更好视为一件事。新增操作库、生成监督、调用和真实用户回归有成本；仅保 `AGENT-TOOL-CALLING` 限定应用证据，不建立通用编辑策略。

## 5. 缺口与下一步

本窗可执行的来源、筛选与写入工作已处理。以下为终态保留项，不用于正面证据、Books 或无遗漏断言：

- 外部保留：[2505.05495](https://arxiv.org/abs/2505.05495v1) 与 [2505.05512](https://arxiv.org/abs/2505.05512v1) 的作者元数据证明稿件身份与注册上界，但提交/日程最早界分别为 05-06、05-08，北京时间区间延续至 05-12。重开只需可核的 arXiv 当日公告档、官方带日期作品页或可绑定精确正文的等效公共发布记录；不将上界当实发日，不从有效方法反推归属。
- 外部保留：腾讯混元访问仍受既有停止约束。需用户解除限制或提供已授权可读的本日官方材料，不视为无命中，不用于覆盖或 Books 判断。
- 外部保留：Anthropic、Meta、Z.ai、Baidu ERNIE、MiniMax 的可见官方目录不能判定 2025-05-12 切片，日期限定补检无已定位具名原件，不视为来源完整覆盖。若取得历史官方日/月目录或同窗有日期的原文，只重开相应来源与主题。
- 机构索引与会议范围限制见 §2 及[原始记录](../_sources/daily-20250513/RESEARCH_20261122.md#机构来源与首公开分线)。Seed1.5-VL 已核官方 05-13 技术披露与同日 arXiv 可能区间，仅保存给对应档口的窗外线索；不按 README 新闻日迁入本窗。MiMo 04-30 作者卡已指向同名报告，05-12 目录不构成独立的增量证据，见来源记录。若有可定位、带日期的实质修订，按实际事件重开，不重复整份旧核心。

## 6. 复核

复核者：独立复核者 `/root`
结论：通过

首批准入与代表性排除经 PRE 校准；DAY 实际检查 23 个候选、具名排除与覆盖停止点，要求补 Qwen 历史分页、定位 Z.ai 真正的末页、将必查来源切片不可恢复标为受阻。已落实，不能把对指定样本及来源的检查称为无遗漏。Ch26 POST 确认实际写入前后衔接，并区分轨迹命中、分布内实机成功和分布外匹配。

作者保存完成稿、全文自读后，同一复核者 FINAL 实际读回日报、证据记录和 Ch26，结论通过；独立重查 20 个入选 arXiv DOI 及日期区间，均落在 05-12，不包含两篇隔离的 World Model 稿。V3 与差异空白检查通过，机械结果不替独立语义复核。
