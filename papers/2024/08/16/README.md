# Daily Research — 2024-08-16

**规范：** V3
**窗口：** 2024-08-15 ～ 2024-08-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:36:13+08:00

## 1. 结论

当天的推理材料提供三种不能混算的收益：Double Sparsity 少读全精度 KV、LPU 改变小 batch 解码的数据流，Anthropic 的历史 beta SDK 则让 API 调用方可显式声明部分前缀的缓存边界并区分读写用量。吞吐、硬件估算与计费可观测性并不是一份共同基准。训练和评价方面，顺序线性编辑揭示单次修对并不等于保持旧关联；3-SAT 与 Schema Linking 分别用难度切片、理想与实际检索差额，避免把一个平均准确率当机制证据。

原始日榜展示的 272 个新条目、42 个交叉条目及 230 个修订条目是宽列表读数，不是候选数。24 个入选家族完成审阅（8 深入、16 标准）；Ch5 的一处写入侧串扰已独立写后核对，其余 7 项已有覆盖、16 项仅报告。LongWriter 工件发布只留来源事实，不重列前一日的同家族技术贡献。DeepSeek-Prover 另有历史工件边界。

## 2. 来源覆盖

原始入口、日期与筛选停点见 [DISCOVERY](../_sources/daily-20240816/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按原始日期换算，北京时间 08-14 到 08-16 夹口；08-15 的 Indeed 为客户应用，非新训练或系统机制。 | 已检查 | 无 |
| SRC-ANTHROPIC | [平台发布纪要](https://platform.claude.com/docs/en/release-notes/overview)及 [SDK tag](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.34.0)、[PyPI 实际上传](https://pypi.org/pypi/anthropic/0.34.0/json)；当窗可确认的是 SDK 工件。 | 已检查 | 平台纪要无时区，不作服务开关时刻或重写网页原稿首刊断言。 |
| SRC-GOOGLE-AI | [Research 2024-08](https://research.google/blog/2024/08/)单月列表停在 Aug 9；[DeepMind Blog](https://deepmind.google/blog/)按日期和主线补检；Imagen 3 原论文已在 08-14 官方榜。 | 已检查 | 未用媒体日期证明 ImageFX 全球首次滚动开放。 |
| SRC-META-AI | [官方 Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13&sort_by=relevance)的 08-12/15/16 夹口；08-15 HCR 为既有 arXiv 家族的期刊出版记录，定点核 TMLR 原件。 | 已检查 | 无 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)的 Qwen2-Audio（08-09）及 Qwen2-VL（08-29）夹口；未见当窗主线发布。 | 已检查 | 无 |
| SRC-DEEPSEEK | [更新纪要](https://api-docs.deepseek.com/updates/)和 [Prover 官方工程](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)；核论文榜、代码正文和各权重工件，不沿用提交日。 | 受阻 | 仅 Base 在 08-15 上传时是否已对外可读未恢复；见 §5。 |
| SRC-MOONSHOT | [Kimi 更新记录](https://platform.kimi.com/blog/posts/changelog)、[官方 GitHub](https://github.com/MoonshotAI)按 2024-08-15 长上下文、训练与 Agent 定点查；2024-08 更新记录最早可见条目为 08-28。 | 已检查 | 边界为可恢复的主题记录。 |
| SRC-TENCENT-HUNYUAN | 遵守现行暂停授权，不查混元研究或可替代/不可拆分的同源证据。 | 受阻 | 暂停不等于无命中，仅获明确恢复授权后重查。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)配合[官方固定版本公告](https://github.com/zai-org/GLM-4/blob/e812f38758a2bfd36eb57e6da07d91851e8a073b/README_en.md#update)；08-15 公开 LongWriter checkpoint/训练集，08-14 原论文不重列。 | 已检查 | 不用平台后台上传时间当首次公开时间。 |
| SRC-BYTEDANCE-SEED | [论文年筛目录](https://seed.bytedance.com/en/public_papers)实际页标记 0/20/40，主题相关月份夹在 07-29 和 09-03；定点查 2024 技术博客。 | 受阻 | 论文可见 47/52，技术博客仅有现存返回项；当日完整目录未恢复。 |
| SRC-BAIDU-ERNIE | [文心研究](https://ernie.baidu.com/zh/research/)和 [文心平台更新纪要](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)按日期和训练/部署主题补检；未发现当窗原件。 | 已检查 | 边界为可恢复的技术记录。 |
| SRC-XIAOMI-MIMO | [MiMo 首发项目](https://github.com/XiaomiMiMo/MiMo)及[首份技术报告](https://arxiv.org/abs/2505.07608)属 2025，目标日无此 MiMo 研究系列。 | 不适用 | 无 |
| SRC-MINIMAX | [英文技术入口](https://www.minimax.io/blog)、[中文入口](https://www.minimaxi.com/blog)和 [开源组织](https://github.com/MiniMax-AI)按当日长上下文、多模态与推理定点查；相邻 [Video-01](https://www.minimax.io/news/Video-01) 是 08-31。 | 已检查 | 边界为可恢复的日期条目。 |
| SRC-ARXIV | [08-15 官方 CS 日榜存档](https://web.archive.org/web/20240815013652id_/https://arxiv.org/list/cs/new)，主题检索覆盖核心及补检分类，交叉/修订按精确事件去重，读完三段有关切片。 | 已检查 | 宽列表不构成逐条审阅或全分类召回承诺。 |
| SRC-LLAMA-CPP | [维护者原始部署测试 #9041](https://github.com/ggml-org/llama.cpp/discussions/9041)，08-15 11:43:49 UTC；定点读 K6 实验及配置。 | 已检查 | 非新 release 或独立基准复现。 |
| SRC-OPENREVIEW | 只因 Meta HCR 正式发表核 [TMLR 原件首页的索引提取](https://openreview.net/pdf?id=DOWSP7y2cu#page=1)、[团队原稿](https://github.com/facebookresearch/hcrbounds/blob/main/tex/paper.tex)及早期 arXiv，不扫会议或暂停 ID。 | 受阻 | 恢复了摘要和作者原稿；直接 PDF/论坛/API 返回验证页。未据剩余材料证实存在或不存在实质版差。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Post-Training Sparse Attention with Double Sparsity](https://arxiv.org/html/2408.07092v1) | 2024-08-15 | 离线选 Key 通道与在线选 token 分工；选中值以原 K/V 读取，降低读取而不必逐出原状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [实际章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从固定-top-k-到按-attention-mass-自适应的-top-p) |
| [InfinityMATH](https://arxiv.org/html/2408.07089v1) | 2024-08-15 | 数值变体复用同一可执行模板，减少重复合成也限制题型多样性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数学模板的局部验证 |
| [Controlling the World by Sleight of Hand](https://arxiv.org/html/2408.07147v1) | 2024-08-15 | 用可从普通视频取得的前后手 mask 条件化单步图像变化，不把视觉条件视为物理控制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [实际章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-realization-与-environment-response-应由不同-owner-承担) |
| [Agent Q](https://arxiv.org/html/2408.07199v1) | 2024-08-15 | 从同一可返分支的交互中取相对偏好，对照训练和测试时搜索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [实际章节](../../../../books/part-07-agent/79-planning.md) |
| [Can Large Language Models Reason? A Characterization via 3-SAT](https://arxiv.org/html/2408.07215v1) | 2024-08-15 | 条款密度与可满足赋值比例分层，分辨猜对布尔和给出合法赋值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限模型和 SAT 输入分布 |
| [DDIM Redux](https://arxiv.org/html/2408.07285v1) | 2024-08-15 | 线性 SDE 中拆开精确单点条件分布、概率流换元和未证实的主轴采样；2 + 1 + 3 = 6 | 标准完成 | 仅报告：理论特例及未验证采样变体 |
| [Learning Multi-Modal Whole-Body Control for Real-World Humanoid Robots](https://arxiv.org/html/2408.07295v1) | 2024-08-15 | 部分参考状态可缺省，由训练过的低层控制器补全而非把缺失量当零目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定仿真、特定机器人与参考接口 |
| [LPU: A Latency-Optimized and Highly Scalable Processor for LLM Inference](https://arxiv.org/html/2408.07326v1) | 2024-08-15 | 小 batch 数据流同时按 HBM 带宽选向量阵列并用独立通信隐藏依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件分支，ASIC 数值非量产实测 |
| [Knowledge in Superposition](https://arxiv.org/html/2408.07413v1) | 2024-08-15 | 固定线性关联坐标中写入干扰取决于白化 key 投影与每次实际残差；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [实际章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#分布式表示与-superposition) |
| [Large Language Models Prompting With Episodic Memory](https://arxiv.org/html/2408.07465v1) | 2024-08-15 | 用过去相似 query 的评测回报选同一组演示的顺序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务评测缓存，不等于会话记忆 |
| [Bridging and Modeling Correlations in Pairwise Data for Direct Preference Optimization](https://arxiv.org/html/2408.07471v1) | 2024-08-15 | 将败回答局部改写成伪胜回答，再按编辑 span 加权偏好梯度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖改写质量、任务与评价器 |
| [Training Overhead Ratio](https://arxiv.org/html/2408.07482v1) | 2024-08-15 | 以固定目标有效训练量衡量健康、降速、停机和回滚的综合影响；2 + 2 + 2 = 6，印刷式差异定点深入 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [实际章节](../../../../books/part-04-training-system/35-checkpoint.md) |
| [Large Language Models Know What Makes Exemplary Contexts](https://arxiv.org/html/2408.07505v1) | 2024-08-15 | 冻结 LLM，分开拟合排序回报与序列检索头，测试原始分数不能代替回报头；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一基座下的 ICL 演示选择 |
| [PeriodWave](https://arxiv.org/html/2408.07547v1) | 2024-08-15 | waveform flow 的周期感知共享估计器，分开周期覆盖与计算/训练代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 Mel 到波形的 vocoder 分支 |
| [Alignment-Enhanced Decoding](https://arxiv.org/html/2408.07663v1) | 2024-08-15 | 将拒答/误拒取舍变成可观测的防御式解码门控；2 + 2 + 2 = 6，安全边界深入 | 深入完成 | 仅报告：有限模型的防御，不能作安全保证 |
| [Spoken Stereoset](https://arxiv.org/html/2408.07665v1) | 2024-08-15 | 同类文本输入对照将音频侧误识/不作答与刻板倾向分开检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语音模型探针，不是总体偏见估计 |
| [A Spitting Image: Modular Superpixel Tokenization in ViTs](https://arxiv.org/html/2408.07680v1) | 2024-08-15 | 内容自适应分区与特征抽取解耦，按同骨干和随机分区检查是否真来自边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像局部性与特征成本的限定对照 |
| [The Death of Schema Linking?](https://arxiv.org/html/2408.07702v1) | 2024-08-15 | 分开 oracle 保留证据时减噪的收益、现实检索漏掉必要列的净损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BIRD 结构化输入的域内实验 |
| [Perseus：Reducing Energy Bloat in Large Model Training](https://arxiv.org/html/2312.06902v2) | 2024-08-15 | v2 引入带能耗最小点的慢副本决策与更强对照；重要修订，不重复评分 | 深入完成 | 仅报告：此修订的调频前提和实验边界 |
| [V-STaR: Training Verifiers for Self-Taught Reasoners](https://arxiv.org/html/2402.06457v2) | 2024-08-15 | v2 的同数据验证器对照与验证器兼任生成器反证；重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [实际章节](../../../../books/part-07-agent/79-planning.md) |
| [Massive Activations in Large Language Models](https://arxiv.org/html/2402.17762v2) | 2024-08-15 | v2 增加 base/chat 与 BOS 对照，区分模型内异常方向可持续和 token 位置不变；重要修订，不重复评分 | 深入完成 | 仅报告：被测型号与干预范围 |
| [Training LLMs over Neurally Compressed Text](https://arxiv.org/html/2404.03626v2) | 2024-08-15 | v2 公平比较回到原始 byte，并加入压缩上下文／可学习性检查；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [实际章节](../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量) |
| [Anthropic Python SDK v0.34.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.34.0) | 2024-08-15 | 历史 beta 把显式缓存边界与读写 token 计量暴露给客户端；2 + 2 + 2 = 6，发布契约深入 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [实际章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse) |
| [llama.cpp：parallel inference using Hugging Face dedicated endpoints #9041](https://github.com/ggml-org/llama.cpp/discussions/9041) | 2024-08-15 | 同作者把单卡 microbench 与并发服务分开，实测吞吐随并发次线性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：当时二进制与负载的部署证据 |

## 4. 证据与知识整合

### [Post-Training Sparse Attention with Double Sparsity](https://arxiv.org/html/2408.07092v1)

§§4–5、算法 1：先用离线标定的小通道 Key label cache 近似排序所有历史位置，再用选中位置的原始 K/V 正常计算 attention；label 可低比特，既不是把所有 K/V 削减也不保证与全量 softmax 等价。Offload 将全量历史置于 CPU，用相邻层 embedding 近似和双缓冲重叠传输。§6.1 表 2 在 1/16 与 1/32 间看到明显质量退步；§6.2 图 5/6 分开 A10G/A100-SXM、batch 4–32、序列 1K–16K 的算子与 gpt-fast 路径，以及 A100 64K–256K 对 FlexGen 的受限 offload 设置。基线/层级不同不合并，线上到达、尾延迟、SLO 未披露；Ch45 有实际“只近似 selector、原 K/V 可保留较慢层级”的同类机制。

### [InfinityMATH](https://arxiv.org/html/2408.07089v1)

§3 将数字替成变量后生成参数化程序，再回填和执行进行筛验，避免数值一变便重新合成一套推理。§4 表 4 的 GSM8K+/MATH+ 检查的是已知题型的数值变体，不是新推理结构；与 Llama2、CodeLlama 等实验的提升不能从模板、样本数量与执行过滤三项里单独归因。局部保留数据构造与测量的对应。

### [Controlling the World by Sleight of Hand](https://arxiv.org/html/2408.07147v1)

§3/图 3 将当前图像与两时点的手形 mask 作为潜扩散条件。SSv2 实验用已有框提示 SAM 得到 mask，不能写成数据完全没有监督。§4 表 1 比较文字条件、同骨干无此条件和其他视频模型；图 6 的机器人手迁移限简单动作的定性结果，尺度、力、接触和长程状态都未验。Ch25 已分开像素对齐的名义动作条件与环境反应，保持实测控制器和新观测的责任。

### [Agent Q](https://arxiv.org/html/2408.07199v1)

§§5–7/图 3、6 只读授权购物模拟和餐厅预约的机制证据：根据同起点分支的结果及过程评价构造偏好，同测试时增加探索预算分开比较。WebShop 同 xLAM 基座的 test-time 搜索从 28.6% 到 48.4%，连同训练策略到 50.5%；OpenTable 对 Llama-3-70B-Instruct 的 81.7% 和 95.4% 分别是不搜索与搜索，作者的结果判定使用 GPT-4-V。环境难度、预算和评价不等，模型能回到页面节点也不等于能撤回真实提交；§7 明确限制不可逆业务。Ch79 已区分候选提出、验收和可重放状态的责任。

### [Can Large Language Models Reason? A Characterization via 3-SAT](https://arxiv.org/html/2408.07215v1)

方法及图 3–5、附录 A 以 m/n 和解空间大小切片，把菜单题与 CNF 呈现、决策与寻找可核 assignment 分开。GPT-4 Turbo 1106 的 SAT search 在这批小实例的相变附近骤降；显式外部求解器分担约束核验后较强。有限变量、提示版本及分布构造限制结论，不把 NP 完全性或难区分数推出所有语言模型「不会推理」，也不把 SAT 题当广义推理能力标准。

### [DDIM Redux](https://arxiv.org/html/2408.07285v1)

§II/式 14–18 在给定初始点、线性时变 drift 和加性 Gaussian noise 下以协方差因子换元分析条件概率流，不等于真实数据混合分布的 score 已知。§III/Appendix E 当漂移满足作者定义的 f=−ggᵀ/2，得到协方差 I−UUᵀ；不能对任意 schedule 用这条式子。§V/VI 的 principal-axis 分支改变不同方向的 schedule，效率实验尚未完成；保留这份精确特例，不作改书或部署取舍。

### [Learning Multi-Modal Whole-Body Control for Real-World Humanoid Robots](https://arxiv.org/html/2408.07295v1)

方法、稳定课程及表 1–2：参考状态掩码让策略辨别哪些维度有要求，先稳定再学跟踪。仿真以只看 locomotion 后接传统偏移、以及训练时可见偏移的两种控制器对照。SetA 上失败率较低不代表最难参考 SetC 或扰动分布外也稳定，平均误差又只统计失败前轨迹；Digit 真机仅作者受限演示，不给任意动作或安全包络背书。

### [LPU: A Latency-Optimized and Highly Scalable Processor for LLM Inference](https://arxiv.org/html/2408.07326v1)

图 3–7/Experimental Setup：专用 DMA 和向量执行流水按 HBM 通道匹配，ESL 允许通信与独立计算重叠；OPT 1.3B–66B、32 入/2016 出、FP16 的 ASIC 时延是 cycle 模拟和 4nm 综合配置；Orion FPGA 原型的 tokens/s/kW 是另一实测路径、不同器件数，对照是 2×H100/2×L4。作者摘要与正文对 66B 的 ms/token 不一致（20.9 与 22.2）；不引用单值。没有服务 SLO、并发 arrival、全域质量证明及同成本比较。

### [Knowledge in Superposition](https://arxiv.org/html/2408.07413v1)

§顺序编辑和式 8–17：在线性关联近似、共享固定 key 与可逆二阶矩阵下，一个 rank-one 更新改变非目标 key 的值，其系数在 C⁻¹ 几何中计算，幅度仍依赖更新当刻的残差。两次投影向量可抵消；单项正交是充分条件，不主张误差保证线性或必然发散。图 3–6 测试若干 GPT-2、Pythia、Llama 等冻结模型的成对 key 几何，不证明完整编辑部署效果或事实局部存放。Ch5 已在原先读出串扰论证后补写入侧检查：目标编辑、旧编辑和无关行为分测，保留原权重撤销；高频有出处更新可走外部检索或可替换适配层。

### [Large Language Models Prompting With Episodic Memory](https://arxiv.org/html/2408.07465v1)

§2/图 1 与 §3 表 1–2：存储的是训练查询、演示排列和可测奖励，测试查询用相似近邻回报选排列而不拟合整模型；RoBERTa-large 的少样本分类有 4 次试验，Llama 2 chat 的任务扩展比较的是四演示下的启发式，不能合并为单一相对提升。邻居及其奖励必须足够代表新查询，没有在线状态、长期记忆真值或迁移保证。

### [Bridging and Modeling Correlations in Pairwise Data for Direct Preference Optimization](https://arxiv.org/html/2408.07471v1)

§§3–5/图 1、表 1–2：用 gpt-4-0125-preview 局部修订败回答，保留可配对的 prompt，再找 edit span，并据模型置信度分别调整相关 token 权重。作者把重构数据和 token 建模做了消融，QA/math 从 Llama2-7B SFT 出发；指令跟随是 Llama3-8B/Mistral-7B 加 UltraFeedback、另一个评价流程。相似文本不等真反事实；改写器可能注入新知识、长度偏置与评估偏差，不以自动 judge 推出通用偏好收益。

### [Training Overhead Ratio](https://arxiv.org/html/2408.07482v1)

§II、式 1–5：给定相同有效工作目标和正常工作率，TOR 的分子是理想有效时间，分母是完整观测墙钟，降速以有效速率积分；回滚重做的无效进展、周期保存、维修归入开销。原文只有故障周期模型，混合故障简单按频率汇总不保证等价于墙钟加权（式 5 第二行的 MTTR 标识也与其下 MTBF 定义不一致；采用积分式/首个分式）。不把高 TOR 当算力利用率、损坏检测、收敛或绝对交付速度。Ch35 已承载间隔、回滚、重算及慢恢复的交付进展取舍。

### [Large Language Models Know What Makes Exemplary Contexts](https://arxiv.org/html/2408.07505v1)

图 2 与表 1–3 分别训练接收 LLM 内部表示的 reward head 与 PPO 检索策略，冻结同一个 Llama 3 8B 后按顺序选 3 条演示；在三项任务中用原始语言分数替回报模型，不能保持报告的收益。候选池仅 12，同一推理 LLM 控制了生成侧差异，但缓存训练表征、奖励计算和策略执行均有成本，不把局部效率写成在线可移植结论。

### [PeriodWave](https://arxiv.org/html/2408.07547v1)

§3/图 2 和 §4.6/表 8：将波形按候选周期展开后估计 flow 向量，共享带 period 条件的网络按不同周期批处理；增加周期数在所测范围改善多数指标，也增加训练和估计开销。LJSpeech 与 LibriTTS 的 Mel 复原、真实 TTS 前端及主观 MOS 是不同路径，多个 GAN baseline 的训练集也不同；只作为波形生成器具体结构和成本的局部证据。

### [Alignment-Enhanced Decoding](https://arxiv.org/html/2408.07663v1)

限于防御与评估。§4 将初段 token 的防御干预门控在对齐信号分歧较强的情况，不修改模型权重；§5 至 §7/表 2–4 区分拒绝率、正常输入不拒绝率和每 token 开销。拒绝不是独立的实际危害检测，正常不拒绝不是正确/有用，系统提示、模型及分布均影响门槛；延迟只在作者很小的样本、固定初段窗口下测量。只保留窄防御对照，不给出攻击步骤、避防操作或上线安全认证。

### [Spoken Stereoset](https://arxiv.org/html/2408.07665v1)

§§3–5/表 3–4 用同一语境的音频和文本分别探测，指标拆模型是否能正确区分有效候选及倾向哪种有效续写。音频→文本变化也改变声学信息、能力和不作答；美国语境的年龄/性别切片不覆盖真人分布或多种社会偏差，不能据聚合分数归因 encoder。

### [A Spitting Image: Modular Superpixel Tokenization in ViTs](https://arxiv.org/html/2408.07680v1)

§2/命题 1 分开 tokenizer、feature extractor 与 embedder，规则方块是配置特例；不规则超像素需补颜色插值、位置/形状和梯度特征。§3 表 1–5 用方块、随机分区与有无梯度对照；高粒度归因和 TokenCut segmentation 有局部收益，但无梯度退步、低分辨率分类不统一改善，分词本身不可端到端优化。不能仅从 token 数或粒度推出更低时延或更普遍的视觉能力。

### [The Death of Schema Linking?](https://arxiv.org/html/2408.07702v1)

§4.1–4.3/图 3–4 区分 oracle 保持所需列再加无关列、以及真实模型会删去所需列的净效果。BIRD 受测口径中，保完整 schema 的相关列 recall 不丢，但无关列多；强阅读器漏列损失可能超过减噪收益，较弱模型有不同结果。不同过滤器还调用不同模型并依赖库大小、复杂查询等，不推出不再需要 schema linking 或通用 RAG。

### [Perseus：Reducing Energy Bloat in Large Model Training](https://arxiv.org/html/2312.06902v2)

同 [v1](https://arxiv.org/html/2312.06902v1) 比仅追 v2 差分：§§3–6/图 3、表 3–4 把已知慢副本下的目标时间截在前沿的能耗最低点；比迭代尾部盲填 slack 多一个边界。作者聚焦 A40-48G 集群的 PP 负载、预剖析频率档、来自管理面慢副本通知，与 EnvPipe/Zeus 做不同目的比较；慢副本并非在线检测已获证，节能/无降速表的实验与模拟分开，也未证明通用异构 GPU 或收敛不变。

### [V-STaR: Training Verifiers for Self-Taught Reasoners](https://arxiv.org/html/2402.06457v2)

同 [v1](https://arxiv.org/html/2402.06457v1) 比，§4.4、4.6/图 5–6 增加同训练数据 7B LoRA 上 DPO 与 ORM verifier 对照，并分别看作为 generator 的 pass@1 与在同一池中做 rerank 的 best-of-k。GSM8K/MBPP 等同池结果中，排序提高不保证单次生成改善，扩大候选数也会饱和；不把 verifier 的好坏外推到自由开放任务。Ch79 实际已分别验候选是否曾出现和 selector 是否选中，不把 verifier 权限升级为提交权。

### [Massive Activations in Large Language Models](https://arxiv.org/html/2402.17762v2)

对 [v1](https://arxiv.org/html/2402.17762v1) 的新边界是附录新增 Llama 3 与 base/chat/instruct 受测组、BOS 和序列位置对照（图 16–30）；部分相近设置中异常方向可保持，但 token 身份随分隔符/特殊 token 与模型而变。干预与出现统计证据等级不同；未由这些附加图证明所有模型量化都应固定保护某个坐标，也无跨模型干预因果保证。

### [Training LLMs over Neurally Compressed Text](https://arxiv.org/html/2404.03626v2)

精确 [v1](https://arxiv.org/html/2404.03626v1) → v2 对比，§§5–6、附录 A/C/D 表明压缩比和 M2 学习效果会反向变化：Equal-Info 的重置实验中，同 8-bit 出口的 16-bit 窗口 compression 由 2.66 增到 5.33（不重置 M1），bits/byte 却由 1.092 恶化到 1.501。跨词表回到原始 byte 和总计算，M1 编解码需要相容的概率、FLOPs 不是实测服务时延；这些受限 C4 / 自回归试验未胜过强 subword 基线。Ch11 的已有比较要求同一原序列的信息量、全部处理费用、覆盖和可逆边界，报告补留这次实验差分。

### [Anthropic Python SDK v0.34.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.34.0)

GitHub release 的 UTC 2024-08-14 16:00:20 与 PyPI wheel/Sdist 实际上传均在北京 08-15。[固定版本请求方法](https://github.com/anthropics/anthropic-sdk-python/blob/v0.34.0/src/anthropic/resources/beta/prompt_caching/messages.py)设置历史 beta 标头和请求路径；[固定版本 usage](https://github.com/anthropics/anthropic-sdk-python/blob/v0.34.0/src/anthropic/types/beta/prompt_caching/prompt_caching_beta_usage.py)有可选的创建与读取输入 token 计数，供区分首次写与后续读，不等于 SDK 自己维护 KV 或这些计数每次存在。Ch45 已明示匹配前缀、cache 命中统计及创建/读取成本分账。没有服务开启时间、内部布局或同期独立延迟数据，不把今天的 TTL、标头和隔离规格写回当年。

### [llama.cpp：parallel inference using Hugging Face dedicated endpoints #9041](https://github.com/ggml-org/llama.cpp/discussions/9041)

实际 K6 对照的 Llama 3.1 8B Instruct、A10G、Q4_K_M 用 500 次迭代上限和 1–16 个 VU，按 VU 增大 context 与 slot 数，发布者把实测与按单 VU 乘数线性外推分表。16 VU 的新 token/s 175.128 与外推 419.434 说明该配置存在并发瓶颈，不能拿理想外推当真实对照或证明 unified KV 是唯一瓶颈。模型的输出 cap/语料与算子 tg128 日志不是同负载，未给线上生产 SLO。

## 5. 缺口与下一步

- 本窗无其他可执行待办。以下终态保留项不用于正面证据、Books 或无遗漏断言。
- 本窗终态保留项：[DeepSeek-Prover-V1.5-Base](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-Base/commit/a216ed32b8d3aed96cdf010a852f82bed055e2c3)权重提交显示 08-15 15:07:00 UTC（北京 23:07），但未证明库当时已公开可下载；当前 commit 可访问不能倒推可见状态。Paper 和公开代码次日归属，不移来填缺口。只在取得带日期的作者公告、同期镜像/下载记录或平台公开状态事件后重开这一工件；不用于正面证据、Books 或无遗漏断言。
- [HCR TMLR 发表本体](https://openreview.net/pdf?id=DOWSP7y2cu)只认机构日期和与已有 arXiv 家族一致的核心问题，不宣称新论文或已逐页证实无实质差额。若取得完整精确出版 PDF 或公开日期与修订声明，只重开必要差异。Seed 当日历史目录缺段须以对应官方分页或具名作者原件补齐；混元只在用户恢复授权后重开。
- 窗外线索（不阻塞本窗）：[DeepSeek-Prover 论文](https://arxiv.org/abs/2408.08152)在北京 08-16 官方榜，作者 [GitHub 项目](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)的首个正文/代码提交也在北京 08-16；SFT/RL 权重提交在北京 08-16，与 Base 工件不合并断言。按当窗独立恢复。

## 6. 复核

复核者：/root（非报告作者）
结论：通过

复核实际 14 个日源、两个具名触发、CS 公告三段停止位置与全部 24 项的日期、精确版本、证据层级及 Books 处置；工件、论文和正式出版分别归属。抽样看了 Aquila2、DisCoM-KD、Panacea+、WeKnow-RAG、领域/暂停项以及 Tree Attention、ML-Mamba、Instruction Back-and-Forth Translation 的局部改版，不把其余宽表排除项称为全量复核。重点核 Anthropic 实际包上传、TOR 式 5 的原件不一致、LPU 模拟和原型条件、LongWriter 上游发布边界及 DeepSeek 提交不等于公开。隔离 HCR 精确出版 PDF、Seed 旧目录和 Base 权重公开性的限制，并实检 Ch5 固定坐标的写入串扰段、式 8–17、回退和相邻读出概念。V3 校验与差异空白检查通过；未推导攻击步骤或复现实验。
