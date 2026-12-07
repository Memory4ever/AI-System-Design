# Daily Research — 2025-02-08

**规范：** V3
**窗口：** 2025-02-07 ～ 2025-02-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:25:14+08:00

## 1. 结论

本日最清楚的两个系统增量是：分离式推理不必把传输压缩的 KV 恢复成完整浮点数组再计算；大规模训练的高速通信域也不必完全由静态 switch 拓扑定义。HACK 把 KV 表示、两端 handoff 与消费算子一起设计；InfinitePOD 让可重构光环进入 TP 放置约束，同时明确链路绕障不恢复失效 rank。两项首版均已深入核验并写入唯一 Books owner。

本日找回 CS Recent 的 446 条 New/Cross 原榜，以及 cs.CL 的 57 条 Replacements；二者的 New/Cross 先去重，不把整榜数用作初筛/候选规模。首次公开 32 个家族（2 项深入、30 项标准），另对 9 个实质修订家族深入核验受影响命题，不重复评分；共 41 个家族完成证据审阅。两处 Books 已写，预测预取一项已有覆盖；其余是局部试验或对既有规则的范围修订，不重复改书。本日数据不证明其他分类没有修订，也不为暂停的来源背书。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 日期切片和[当日巴黎峰会帖](https://openai.com/global-affairs/openai-at-the-paris-ai-action-summit/)；Deep Research 首发/系统卡分别是月初/月末 | 已检查 | 当日是峰会与治理更新，未交付新的模型机制或卡片 |
| SRC-ANTHROPIC | Research 主题/日期切片，[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)不归本窗 | 已检查 | 本次限定入口未见当日具名新事件 |
| SRC-GOOGLE-AI | DeepMind + Google Research 日期/主题切片；Gemini 2.0 [官方更新](https://blog.google/technology/google-deepmind/gemini-model-updates-february-2025/)不是当日 | 已检查 | 用户暂停的指定家族未访问；不延伸到其他 Google 家族 |
| SRC-META-AI | [FAIR 当日发布](https://ai.meta.com/blog/machine-intelligence-research-new-models/)及原件；Audiobox 计一个家族，PARTNR 旧论文和既有数据资产不重复入选 | 已检查 | 无 |
| SRC-QWEN | [官网博客](https://qwenlm.github.io/blog/)同窗关键词与邻近 [Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/) | 已检查 | 本次限定入口未见当日具名新事件 |
| SRC-DEEPSEEK | 官网 [R1](https://deepseek.com/en/news/deepseek-r1/)与 [V3](https://api-docs.deepseek.com/news/news1226/)发布记录，区分后者后续价目生效日和技术发布 | 已检查 | 未见当日具名新机制 |
| SRC-MOONSHOT | Kimi Platform Blog、MoonshotAI GitHub 与 k1.5 同窗发布线索 | 已检查 | 未见当日具名新机制 |
| SRC-TENCENT-HUNYUAN | 用户暂停，本次不访问该来源 | 受阻 | 未访问、未补证；不按零命中，也不自动重开 |
| SRC-ZAI | Research、GLM-4 仓库、发布说明同窗主题查询；未取得 Research 的历史日切片 | 受阻 | 当前目录与仓库不替代历史目录；见 §5 |
| SRC-BYTEDANCE-SEED | Research、论文目录、GitHub 同窗切片与 CTRL 官方页；其 2 月 5 日目录日不是提前公开独立正文证据 | 已检查 | CTRL 与 arXiv 按一个家族计 |
| SRC-BAIDU-ERNIE | 技术博客、ERNIE 仓库；[官方记录](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)确认 4.5/X1 发布为 3 月 | 已检查 | 未见当日具名新机制 |
| SRC-XIAOMI-MIMO | [MiMo 一代作者仓库](https://github.com/XiaomiMiMo/MiMo)及官方站首批释放链 | 不适用 | 窗口早于 MiMo 的首发 |
| SRC-MINIMAX | 英文/中文技术博客、MiniMax-AI、Agent Tech Blog 的同日切片；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)是 1 月公开 | 已检查 | 未见当日具名新机制；不以现站证明历史全覆盖 |
| SRC-ARXIV | [CS Recent](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0) 446/446 New/Cross；[cs.CL New](https://web.archive.org/web/20250207123318id_/https://arxiv.org/list/cs.CL/new) 121/121（49 New、15 Cross、57 Replacements） | 受阻 | New/Cross 已按主题处理；未取到其余类别同日 Replacements 原榜，见 §5 |

查询式、日期依据、原榜停止点、命中与排除见[来源记录](../_sources/daily-20250208/DISCOVERY.md)。只点开上述命中需要的作者项目/证据，不扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HACK: Homomorphic Acceleration via Compression of the Key-Value Cache for Disaggregated LLM Inference](https://arxiv.org/html/2502.03589v1) | 2025-02-07 | 交接用的量化状态可直接参与近似计算，代价从全量还原转到仿射修正和尾块；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |
| [InfinitePOD: Building Datacenter-Scale High-Bandwidth Domain for LLM with Optical Circuit Switching Transceivers](https://arxiv.org/html/2502.03885v1) | 2025-02-07 | 高速域由可重构光环与节点排序共同决定，变更 TP 放置和绕障；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#collective-tail-迫使网络拥有显式故障路径) |
| [AttentionPredictor](https://arxiv.org/html/2502.04077v1) | 2025-02-07 | 用近期 score 预测下步的关键 KV，提前重叠取回；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从反应式-recall-到预测式-prefetch) |
| [Identify Critical KV Cache in LLM Inference from an Output Perturbation Perspective](https://arxiv.org/html/2502.03805v1) | 2025-02-07 | KV 选位目标从 attention mass 转向顾及 V/output projection 的局部输出扰动；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Teaching Language Models to Critique via Reinforcement Learning](https://arxiv.org/html/2502.03492v1) | 2025-02-07 | 用固定生成器修订后的可验证结果训练 critic，不用单一文本判断替代可执行反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Ola](https://arxiv.org/html/2502.04328v1) | 2025-02-07 | 图文到连续图像/视频，再用视频桥接音视，ASR 初始化音频适配器；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WorldSense](https://arxiv.org/html/2502.04326v1) | 2025-02-07 | 多模态同在不等于信息相互必要；按音视耦合设计问题并验模型输入证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ConceptAttention](https://arxiv.org/html/2502.04320v1) | 2025-02-07 | 冻结 DiT 的 attention 输出空间可用作定位读出，与直接读 raw attention 图不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ChamaleonLLM](https://arxiv.org/html/2502.04315v1) | 2025-02-07 | 用批内簇的统计生成 LM head 适配更新，使其取决于 batch composition；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ScoreFlow](https://arxiv.org/html/2502.04306v1) | 2025-02-07 | 用执行分数训练工作流生成器，区分训练优化与工作流执行是否可导；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TQ-DiT](https://arxiv.org/html/2502.04056v1) | 2025-02-07 | 降位误差随迭代步和激活分区而变，校准不只按层做一套尺度；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [UniForm](https://arxiv.org/html/2502.03897v1) | 2025-02-07 | 音频/视频 latent 可走共享去噪主干，以任务条件区分联合和定向生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Rank Also Matters](https://arxiv.org/html/2502.03884v1) | 2025-02-07 | Adapter experts 的数量与 rank 都是层预算变量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [BOLT](https://arxiv.org/html/2502.03860v1) | 2025-02-07 | 用标准指令模型和少量种子启动长推理数据，再 SFT 和 online 优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Syntriever](https://arxiv.org/html/2502.03824v1) | 2025-02-07 | 黑盒生成器只需文本/排序反馈，训练阶段分离合成检索表征与偏好修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Value-Based Deep RL Scales Predictably](https://arxiv.org/html/2502.04327v1) | 2025-02-07 | 更新/数据比拉开训练计算与采样预算；两者的性能前沿不能用单轴外推；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Scaling Laws in Patchification](https://arxiv.org/html/2502.03738v1) | 2025-02-07 | 同尺寸图像的 patch 更细可保留信息，序列长度与计算代价单独计；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Action-Free Reasoning for Policy Generalization](https://arxiv.org/html/2502.03729v1) | 2025-02-07 | 人类视频供应语言推理监督；机器人示范保留 grounded action 监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Variational Control for Guidance in Diffusion Models](https://arxiv.org/html/2502.03686v1) | 2025-02-07 | 以终点误差与轨迹偏移共同控制冻结扩散模型，不只对输出后处理；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Reflection-Window Decoding](https://arxiv.org/html/2502.03678v1) | 2025-02-07 | 让解码器在高不确定时选择性重审未最终提交的段，不必整答重写；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Towards Physical Understanding in Video Generation](https://arxiv.org/html/2502.03639v1) | 2025-02-07 | 联合生成对齐的三维点轨迹并约束形变，区分外观逼真与几何一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Path Planning for Masked Diffusion Model Sampling](https://arxiv.org/html/2502.03540v1#S4.SS5) | 2025-02-07 | 在文本生成中把内容候选与何时更新位置分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Examining Two Hop Reasoning Through Information Content Scaling](https://arxiv.org/html/2502.03490v1) | 2025-02-07 | 用受控事实覆盖和容量曲线区分记住答案与复用两跳事实；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Llasa](https://arxiv.org/html/2502.04128v1) | 2025-02-07 | 统一 speech codec 与单 AR decoder 后，分开衡量模型训练扩展和验证器筛选成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiTAR](https://arxiv.org/html/2502.03930v1) | 2025-02-07 | 跨声音 patch 用因果 LM，patch 内用连续扩散；并行粒度改变生成计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PixFoundation](https://arxiv.org/html/2502.04192v1) | 2025-02-07 | 像素分割监督并不自动保持视觉问答；同样本分别测选对与定位对；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Multi-Agent Architecture Search via Agentic Supernet](https://arxiv.org/html/2502.04180v1) | 2025-02-07 | 逐查询在成本约束下抽样工作流，而不对所有查询运行同一大图；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Efficient Few-Shot Continual Learning in Vision-Language Models](https://arxiv.org/html/2502.04098v1) | 2025-02-07 | 在线序列中以结构化低秩更新选择视觉编码器局部；新任务和保留旧能力分开验；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [XAttnMark](https://arxiv.org/html/2502.04230v1) | 2025-02-07 | 音频水印是否存在与能否恢复归属码是不同指标，分别优化和验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Beyond Prompt Content](https://arxiv.org/html/2502.04295v1) | 2025-02-07 | 用 content-only、先后搜索与联合搜索分离格式影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [The Order Effect](https://arxiv.org/html/2502.04134v1) | 2025-02-07 | 相同语义的换位会改变模型评判；few-shot 不是默认消偏措施；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Meta Audiobox Aesthetics](https://ai.meta.com/research/publications/meta-audiobox-aesthetics-unified-automatic-quality-assessment-for-speech-music-and-sound/) | 2025-02-07 | 将总体听感拆为四个指标；标签相关性与用于筛选/训练的干预效果分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HMT — v3 修订](https://arxiv.org/html/2405.06067v3) | 2025-02-07 | 跨骨干与分阶段训练/检索证据，改变旧版仅是少量骨干试验的边界；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Relaxed Recursive Transformers — v2 修订](https://arxiv.org/html/2410.20672v2) | 2025-02-07 | 新 KD/uptraining 与提前退出反例；权重解绑定改善最终循环不等于改善中途出口；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [How Reliable are Causal Probing Interventions? — v3 修订](https://arxiv.org/html/2408.15510v3) | 2025-02-07 | 跨层、独立 nonlinear/linear probe 验证：目标改动强度与选择性不能合并；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [House of Cards — v2 修订](https://arxiv.org/html/2410.01866v2) | 2025-02-07 | 扩展对相同 PEFT 可保留的长上下文能力与模型内扰动的对照，区分操作鲁棒性和任务质量；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Training Bilingual LMs with Data Constraints — v2 修订](https://arxiv.org/html/2411.12986v2) | 2025-02-07 | 在受限目标语言下加入替代辅助语言对照，改变“更高质英语数据总有用”的外推；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InfAlign — v3 修订](https://arxiv.org/html/2412.19792v3) | 2025-02-07 | 把参考策略的经验分位误差与 PPO 路径明确分开，收紧何时可以采用校准；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DEFAME — v2 修订](https://arxiv.org/html/2412.10510v2) | 2025-02-07 | 新的带时间界的核查集和开放骨干对照区分检索收益、模型更换与搜索新鲜度；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PIKE-RAG — v3 修订](https://arxiv.org/html/2501.11551v3) | 2025-02-07 | 固定最终答题器，单独替换经过领域微调的分解器，实测分解是否独立影响检索/答案；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Reverse-Bottleneck — v3 修订](https://arxiv.org/html/2410.01720v3) | 2025-02-07 | 新实任务实验显示合成器的指令/格式能力是理论约束之外的开工条件；重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

首次公开的 arXiv 家族均取本日原榜与链接锁定的 v1，而非后来发表版；修订仅核对同日榜上的版本及必要的前一版作差。未运行 artifact 或复现 benchmark。没有披露完整 precision、并发、质量门或 SLO 的实验不补造这些字段。Meta 一项取官方发布页的 PDF。

### [HACK: Homomorphic Acceleration via Compression of the Key-Value Cache for Disaggregated LLM Inference](https://arxiv.org/html/2502.03589v1)

§5.2 Eq. 4 将分组量化的两输入乘积分成整数点积、尺度与偏移项；`QKᵀ` 后仍经过 softmax，再做 `PV` 的近似。§5.3/Figs. 7–8：K 沿固定 head 维，V 的组沿持续增加的序列；复用分组和、最后一个未满 V 组仍留 FP16，避免极值追加时反复重算。§6 作者把存储的 2-bit 码在 GPU 局部展开成 INT8，集成 Triton FlashAttention-2/vLLM，不是原生 2-bit 计算。§7.1–7.5 的 AWS A10G Prefill/A100 Decode 默认 Llama-3.1 70B、按容量设 Poisson 请求、改造的 DistServe/SplitWise Ethernet 对照以及 CacheGen/KVQuant 对照表明：长 Cocktail 的平均 JCT 改善与短 IMDb/HumanEval 不同，尾块、元数据、误差和原本恢复成本都能改变选择。所用质量指标和平均 JCT 不是 P95/SLO；速度不外推到另一链路、负载或精度。

已写 [Ch55 Handoff 成本](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) “接收端不一定要把压缩 KV 先恢复成整块浮点数组”，单一 owner。它补足已存在的精确编码/还原、网卡恢复和选择传输，不删除这些选择，保精确传输、兼容 codec 或同机执行回退。

### [InfinitePOD: Building Datacenter-Scale High-Bandwidth Domain for LLM with Optical Circuit Switching Transceivers](https://arxiv.org/html/2502.03885v1)

§4.1–4.3/Figs. 2、4、6：以光收发器和预留跨跳链路连接可用节点，运行时节点顺序同时受 TP 高速环可构成和 DP/PP 等流量是否跨交换机制约。§5 的光器件板缺完整 MZI；16/32 GPU 固定光模块实验只验人工重接环，不验运行中切换。§6 用 H100 参数化 Fat Tree 的模拟评估 MFU、跨 ToR、等待与不可用 GPU，涉及模型简化（Llama GQA 改 MHA）、备件和成本估计，附录 A 的 8 GPU 节点故障轨迹转 4 GPU 时有 i.i.d. 假设。§7 明列原环 All-to-All 扩展困难、快速交换并未部署，且以单作业为主；相关故障可击穿短跳绕障。光路可用不提交在途 collective，也不恢复 rank 状态。

已写 [Ch36 Collective Tail](../../../../books/part-04-training-system/36-distributed-training.md#collective-tail-迫使网络拥有显式故障路径) “故障路径也可以在分配任务之前由物理拓扑一起决定”，保留原静态拓扑、通用路由与重启语义；不把成本估算或仿真训练提升写成生产实测。

### [AttentionPredictor](https://arxiv.org/html/2502.04077v1)

§3–4 对近期 attention 的复访、顺序和周期性作观测，卷积预测下一步稀疏集合，在当前计算时异步预取。§5 Tables 1–4 将 attention recovery 代理、LongBench/CoT 的任务质量及效率分别报告；有 H2O+/Quest 但预测依赖历史与校准。少搬到 GPU 的本步缓存并不等于同样少的 host 存储；命中率不能替代逐步时间和质量。Ch45 [对应预取段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从反应式-recall-到预测式-prefetch)已明确相邻步相关性、重叠窗口、miss、PCIe contention 和反应式回退；本日的时序卷积是这个条件下的局部实现。

### [Identify Critical KV Cache in LLM Inference from an Output Perturbation Perspective](https://arxiv.org/html/2502.03805v1)

§3.3–3.6 以注意力输出向量的 L1 扰动定义目标，考察 V 和输出投影，并把最坏界约束接进 SnapKV/AdaKV。§4 在 Mistral-7B、Llama-3.1-8B 分开评估有/无问题条件的 Needle/LongBench 与 MultiNews 的 head 扰动；后者只观测少数解码位置，不是请求级保证。增加局部重要度计算与误差控制，不认定新的持久状态或服务收益，保留为证据对照。

### [Teaching Language Models to Critique via Reinforcement Learning](https://arxiv.org/html/2502.03492v1)

§3.2–3.3 用代码执行反馈筛合成反馈，之后用固定 generator 改正后的通过信号优化 critic。§4 Tables 1–3 固定生成器对比 self-critique、其他 critic 和对错判别，又换生成器/基准检查迁移；Fig. 4 单测把正确解改错的回归。修正可用性与 verdict 准确性是两个目标，也还要付额外调用与测试成本；作者代码任务的可验证信号不能代替任意 Agent 的外部事实。这是现有反思约束下的局部证据，不修改书稿。

### [Ola](https://arxiv.org/html/2502.04328v1)

§3.1–3.3 独立编码器/适配器接到同一主干：先图文、再连续图像与视频，最后用视频桥接视听，此阶段先用 ASR 初始化音频适配器，再混合文本—语音、图像与音视视频；句级流式语音生成是另一个分支。§4 Fig. 3、Tables 3–5 对照直接混合、训练阶段与跨模态数据，提示阶段安排有收益；数据规模与配方不是全部锁死的正交对照，不能推广为所有模态都必按该顺序或把句级方案称实时。

### [WorldSense](https://arxiv.org/html/2502.04326v1)

§3 用同步视频与人工构造/复查问题要求音视组合，§4/Table 2 比较模型，§4.3/Tables 3–5 则分开只输音频、加视频字幕/视频帧等输入干预。既要对照单一模态能否作答，也要与模型预处理是否真的输入了原始声音区别；闭源系统的内部行为并不由分数确定，选项题也不能推断开放环境理解。仅为评价协议的证据，不把题目数量视为可泛化验证。

### [ConceptAttention](https://arxiv.org/html/2502.04320v1)

§4 让文本概念读出图像/概念上下文，而不反向影响原生成；比较 attention output 空间与直接取 attention 权重。§5 的 Flux 零样本 segmentation 在 ImageNet-Segmentation 与单类 PascalVOC 上对照不同读出，消融层/去噪时间；单标签、选择概念及任务不代表模型真实的因果决策。保留为局部可读性证据。

### [ChamaleonLLM](https://arxiv.org/html/2502.04315v1)

§3–4 的实验先通过聚类/sampler 构造同簇批次，再依据批内聚合统计由 hypernetwork 生成 LM head 的低秩更新；内部 Transformer 层仍使用静态 LoRA。GPT-2/WikiText-2、截断 256 的固定 LoRA 等对照支持局部语言建模讨论，不测试跨请求适配隔离、可复现或尾延迟。服务中绑定 batch membership 是本项目推断，不是作者已实现的能力。

### [ScoreFlow](https://arxiv.org/html/2502.04306v1)

§3.2–3.5 每任务生成多个工作流，运行后分数既区分序也调节训练梯度；反向传播发生在 workflow generator，不穿过工具。§4 跨代码、问答和数学任务与 prompt/自动工作流等方法比较，附 score-guidance 对照；分数噪声、生成候选与执行预算仍可能左右结果。没有证明任意工作流更可靠，不写进 Books。

### [TQ-DiT](https://arxiv.org/html/2502.04056v1)

§III 依据步分组校准、用梯度敏感度加权，并分区处理非均匀激活；§IV Tables I–III 的 DiT/W8A8 与 W6A6 的生成质量和逐项消融支持保留这些自由度。Table IV 是校准开销，不是生产请求速度；低位选择受生成步骤、kernel 与质量门约束。

### [UniForm](https://arxiv.org/html/2502.03897v1)

§3/Fig. 2 分别编码声像，再让共享 DiT 对联合序列以任务 token 做联合或单向生成。§4 Tables 1–4 分开报 V2A、A2V 与联合质量/对齐，且证据显示缺文本条件会退化；对照数据、条件和骨干不完全等价。只能支持披露设置中共享去噪的可行性，不认定统一主干天然保证同步。

### [Rank Also Matters](https://arxiv.org/html/2502.03884v1)

§4 把层间可用 adapter 数、激活数以及 rank 设置分开；§5 Llama 2-7B 的常识/相关任务与 MoLA/AdaMoE 等对照，分别核 trainable/active 参数和质量，Table 3 给混合配对。不能用较少参数直接估计端到端成本，也没有证明同一 rank 策略跨模型最优。仅报告这个受限预算选择。

### [BOLT](https://arxiv.org/html/2502.03860v1)

§3 的 10 个上下文示例加 Llama-3.1-70B-Instruct 生成 bootstrapping 监督，随后做长推理 SFT 和在线改进；并非脱离数据提供者或奖励模型。§4 Fig. 6/ Tables 1–3 给初始模型、reward/在线算法对照和训练阶段曲线，能说明这一冷启动可行，不隔离更长输出/额外计算对任意 benchmark 的作用，也未证逐步推理真实。

### [Syntriever](https://arxiv.org/html/2502.03824v1)

§2 先合成正负资料与多查询并做标签核验，再以带正则的部分排序匹配黑盒文本偏好。§4 Tables 1–3、5、8 对照 BEIR 有监督/迁移、生成和排序组件、重标注；nDCG@10 与回答任务端到端不等价，教师错误会传进索引训练，API 和重训仍计费。仅为这个训练设置的证据。

### [Value-Based Deep RL Scales Predictably](https://arxiv.org/html/2502.04327v1)

§3–5 分开计环境交互与 learner compute，拟合 UTD 改变的等回报前沿，并随 UTD 校准 batch 与学习率；Fig. 1/6 提供外推到保留预算的复查。三个 value-based/off-policy 算法和 DMC、Gym、IsaacGym 不构成语言模型 RL 规律；不同超参或数据费用会让前沿换形，只保留两资源预算的案例。

### [Scaling Laws in Patchification](https://arxiv.org/html/2502.03738v1)

§3–4 以 ViT/Adventurer 按分辨率、任务和参数规模测缩小 patch；Fig. 1 和 Table 1 把 ImageNet 预测质量与输入序列增长放在一起，检测/分割再持不同头部协议。固定像素输入、相近模型并不固定 FLOPs 或预算；像素级序列的成功不授权一律替换粗 patch，后者仍可作为计算/延迟默认。

### [Action-Free Reasoning for Policy Generalization](https://arxiv.org/html/2502.03729v1)

§III–IV 的 OpenVLA/ECoT 分支把无动作标签的视频监督消化在语言步骤上，robot 轨迹仍负责 action token。比较只从人类视频见过的任务、全新组合/环境与 ECoT 基线；分轴的小规模机器人试验不能覆盖任意硬件、失败/安全或长期物理闭环。本日报保留监督职责区分，不把人类视频直接作控制器真值。

### [Variational Control for Guidance in Diffusion Models](https://arxiv.org/html/2502.03686v1)

§3 以终点损失对冻结扩散轨迹作受正则的控制，§4 Tables 1–3/Fig. 3 对照线性和非线性图像逆问题并改变优化步数/强度；随机 inpainting 在不同数据集未一概胜出，完整采样额外迭代也计入成本。结果不是新训练目标或普适 guidance 收益，保留为 bounded inference-time 选择。

### [Reflection-Window Decoding](https://arxiv.org/html/2502.03678v1)

§3 说明局部生成与固定长度的联合最优可不同；§4 半合成 sanity check 与 §5 用熵触发滑窗对比 greedy/beam/采样。联合概率不是可靠性或人类质量；阈值、窗口、额外重解码和策略分布决定局部结果，不能改写已对外提交的 token，也没有达成全局最优的承诺。

### [Towards Physical Understanding in Video Generation](https://arxiv.org/html/2502.03639v1)

§3/Fig. 2 将视频对齐三维点轨迹共同建模，施加点位置/运动约束。§4 Table 1 的有限视频、I2VGen-XL 对照与 Fig. 5 同数据消融支持对样本中的形变/连贯性有帮助；估计三维点并不等于真实物理状态，未证明动力学预测或行动安全。

### [Path Planning for Masked Diffusion Model Sampling](https://arxiv.org/html/2502.03540v1#S4.SS5)

只核 §3 文本路径与 §4.5/Table 6 所列阅读、补全、数学、故事填空、编程。分离“建议什么内容”和“哪些位置先定下”让评价涵盖不同提交顺序，而非把文本质量都归给 denoiser。部分基线沿用他作，不证明所有任务同计算公平，也不认定最终文本质量或服务成本总是更优。本报告不纳入其他应用或复现流程。

### [Examining Two Hop Reasoning Through Information Content Scaling](https://arxiv.org/html/2502.03490v1)

§2–3/Table 1、覆盖干预与训练结果：模型只见两跳中的部分事实时，保留两跳前提与是否见过整条组合分别决定测试；不提供中间链的模型在不同保留条件下呈现不同泛化。合成资料、250K–15M Llama 类小模型和专用 tokenizer 让容量曲线可控，但不识别大模型真实内部算法，且不能从拟合反推唯一因果。

### [Llasa](https://arxiv.org/html/2502.04128v1)

§2 以单层 XCodec2 speech tokenizer 和 Llama 式主干隔开 codec、模型大小和搜索；§3–4 Fig. 1–2、Tables 2–4 区分人类听感、ASR WER、说话者/情感验证器及候选重排。更大的搜索可把样本推向某个 verifier 喜好，不等价所有指标同步改善或免费。受训练语音范围、codec 和额外生成成本限制。

### [DiTAR](https://arxiv.org/html/2502.03930v1)

§3 Fig. 1 以聚合 patch 缩短跨 patch 的因果主干，LocDiT 在连续 patch 内做双向生成。§4 Tables 1–4、Figs. 3–5 比较 TTS、patch/NFE 和吞吐；patch 变大降低序列代价却增加局部预测负担，历史裁剪有无法正常停止的设置。作者的各吞吐、质量协议不能拼成统一 SLO。

### [PixFoundation](https://arxiv.org/html/2502.04192v1)

§3–4 把 PixMMVP/PixCV-Bench 的同一问答和目标掩码对齐，分别比答案、定位与用 SAM 等的 probing/oracle。已有像素监督的系统存在视觉 QA 退步或 grounding 路径变弱；oracle 点选择是上界，不是普通服务已有的正确定位。保留对照证据，不普遍否定像素监督。

### [Multi-Agent Architecture Search via Agentic Supernet](https://arxiv.org/html/2502.04180v1)

§3 将多种 operator/拓扑定义成概率超网并为每类 query 抽子图，按执行信号与成本训练。§4 Tables 1–3/Fig. 4 对照多个静态/自动工作流和 GAIA，训练/测试 API、token、墙钟分母分别列；早停/少调用不导出生产可靠性、费用或任意模型迁移。仅报告局部调度方式。

### [Efficient Few-Shot Continual Learning in Vision-Language Models](https://arxiv.org/html/2502.04098v1)

§3/Fig. 2 选图像编码器中与目标相关的结构单元再低秩更新；§4 Tables 1–4 在 LLaVA/VQA 的不同 shot 连续适配、三个 run、CLIP 与 PPL loss 下比较。旧任务保留与新任务增益需分开；低 FLOPs 不担保所有 continual workload 旧能力不退或服务更快。

### [XAttnMark](https://arxiv.org/html/2502.04230v1)

§4 共享嵌入与 cross-attention 让“有水印”和“码属于谁”不再靠同一聚合指标；§5 Table 1、Fig. 4 与 AudioSeal/WavMark 对照检测、假警、识别与作者限定音频退化，消融弱化了归因码效果。16 kHz 短音训练、编辑条件与质量评估不授鲁棒性普遍保证；水印结果不是独立来源证明。

### [Beyond Prompt Content](https://arxiv.org/html/2502.04295v1)

§3 将格式和内容视为联合搜索空间，§4 Tables 1–2 对照只改内容、先后调整和交替调整。局部开放模型的格式偏向会影响最终得分，跨模型与搜索预算需重验；不据此推出最佳通用格式。

### [The Order Effect](https://arxiv.org/html/2502.04134v1)

§3–4 在 GPT-4o/mini 对比原序/换序和 zero/few-shot 的同语义 paraphrase、偏好、检索与通用问答样本；影响方向和大小因任务而变，MRPC 的 mini 分支近似不动。少量置换不代表所有排列或模型稳定，保留为评估误差来源，不纳入领域应用结论。

### [Meta Audiobox Aesthetics](https://ai.meta.com/research/publications/meta-audiobox-aesthetics-unified-automatic-quality-assessment-for-speech-music-and-sound/)

官方 PDF §§2–4 将制作质量、制作复杂度、主观喜欢、素材可用性定义成不同标注轴；WavLM 路径做无参考、单条预测。语音、PAM 音乐与音效、AES-Natural 的人评相关分别报告，PAM 在音乐整体质量这一不同终点仍有优势。§5 Tables 8–9 的 TTS/音乐/声音统一训练设置将按分过滤与作为文本条件分开；硬过滤可使人评偏好上升、同时 WER 或音文一致性退步，部分人评区间覆盖零。分数不能代替听众、人群或用途变化下的独立验证。仅报告该任务设计，非平台验收标准。

### [HMT — v3 修订](https://arxiv.org/html/2405.06067v3)

cs.CL #71。`v2→v3` 的机制仍是边界表示、短期摘要和检索的历史记忆，不重算新机制；v3 §5/Figs. 4–7 比较更多 backbone、检索基线与窗口分布，Appendices E/F/G 给检索消融、两阶段训练和含干扰样本的读回差别。PPL、QA 和相同最大局部窗口下的内部依赖不能证明任意长度精确召回；每段制备、历史 embedding 存储和查询仍计费。是 Ch22 中“固定的局部状态不等于完整可寻址历史”之下的证据范围变化，未形成新长期机制。

### [Relaxed Recursive Transformers — v2 修订](https://arxiv.org/html/2410.20672v2)

cs.CL #88。`v1→v2` 的权重循环和 LoRA 解除硬绑定仍是旧机制；v2 Appendices I–J 对照更长 uptraining、蒸馏目标（Table I.1/2）及中间出口训练（Tables J.1/2）。冻结主干并给出口接 LoRA 不能有效对齐；松绑模型的中间循环分数还可低于未松绑模型，说明最终层质量/参数量不能替代中途退出资格。单模型与配方的 few-shot 出口证据不是端到端吞吐，在 Ch17/Ch42 的层行为和执行成本之间保留为个案。

### [How Reliable are Causal Probing Interventions? — v3 修订](https://arxiv.org/html/2408.15510v3)

cs.CL #104。`v2→v3` 不重新计干预这个框架；§5/Table 1、Fig. 3 与 Appendix D.3/Figs. 12–16 增加验证 probe 结构、层位和标准误差对照，比较在改变目标性质同时能否保持环境性质。作者语法任务中模型/层位的选择排序可以变化；替换验证器看主要趋势是有用检查，但测不到未观测的其它特征，仍不授通用因果分离。作为 Ch5“可读出不等于因果控制”的适用证据，不新增章节规则。

### [House of Cards — v2 修订](https://arxiv.org/html/2410.01866v2)

cs.CL #106。`v1→v2` 保留 BOS / 极端 FFN activation 诊断及 MacDrop；新增 §4.2/Table 2 的 LongBench 与多模型附证。短 zero-shot 任务结果不能替代长输入对照，权重扰动诊断也不直接担保泛化与安全；不同模型的激活统计、LoRA/DoRA 后训练与精度必须绑定。新增的是旧 PEFT 结论的检查范围，不另造训练机制。

### [Training Bilingual LMs with Data Constraints — v2 修订](https://arxiv.org/html/2411.12986v2)

cs.CL #90。v1 已有八语言主体分析，不把语言数误记为增量。v2 §3.3/Fig. 4 与附录给日语目标的中文/英语辅助消融，与原始分布或英语筛选对照一起看；较好英语在同族语言上的转移并不自动适用于中文/日语/韩语。译制任务、语言对应主题覆盖和语料品质混杂，不能按语言亲缘性直接给比例；仅报告有限数据选择条件。

### [InfAlign — v3 修订](https://arxiv.org/html/2412.19792v3)

cs.CL #115，原发布同家族 `2412.19792`。`v2→v3` 已有 calibrate/transform 机制不重计；§4.4 将实现写成按 prompt 对 reference rollout 分数排序的经验分位，增加有限样本校准的 DKW 界，原先用少数 anchor 的近似实现不是这个界自动覆盖的同物。§5 分开不带选择和固定 Best-of-N 的对照，Appendix E 换选择预算；指标依赖参考策略/奖励评估器，概率界不是独立安全保证或任意预算质量。仅保留为对 Ch31 的应用约束。

### [DEFAME — v2 修订](https://arxiv.org/html/2412.10510v2)

cs.CL #114。`v1→v2` 不重计六段多模态查证流程；v2 §4.1–4.4/Table 2–4 加 ClaimReview2024+ 和不同开放/闭源 backbone，并在时间受限查询中展示局部对照。新任务是检查旧数据污染解释的压力测试，访问时点、搜索结果覆盖与 ground-truth 鲜度仍共同变化；模型得分不是证据可信性的真值。现有 Agent 工作流的证据职责不因此改变。

### [PIKE-RAG — v3 修订](https://arxiv.org/html/2501.11551v3)

cs.CL #92。`v2→v3` §6.4/Algorithm 3/Table 11 新把工作流轨迹变成分解器的监督数据；固定 GPT-4o 或 Llama-3.1-70B 最终生成器，配对原模型/微调模型作为 proposer，试图区分检索提问与最后答题器。实验域内有效不支持别的知识库、成本或组合路由；人工/生成轨迹、检索覆盖与标注预算仍进总账，所以不追加通用 chapter 断言。

### [Reverse-Bottleneck — v3 修订](https://arxiv.org/html/2410.01720v3)

cs.CL #105。`v2→v3` 主要变化在 Appendix G 的非 GMM 设置：改变 ICL anchor 和辅助生成器，用 GPT-2 微调和标签/多样性代理；小模型在相同格式下甚至不能产有效样本。不同生成模型与语料固定格式是限制，不把代理统计或软化评分当作真实多样性、下游独立验收或理论的普适证明；只记可用数据必须先过格式与质量 gate。

## 5. 缺口与下一步

无可继续执行的当窗待办。以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得指定原件后才定点重开。

- **本窗外部保留：** [CS New](https://web.archive.org/web/20250207004420id_/https://arxiv.org/list/cs/new) 可取得的是 Feb6 页头，不是 Feb7；[cs.CL New](https://web.archive.org/web/20250207123318id_/https://arxiv.org/list/cs.CL/new) 只证明该类别。其余主题类别如果有明确 Feb7 原榜/官方列表中的 Replacements 分页，或有具名版本的原公告日及核心正文，按[恢复记录](../_sources/daily-20250208/DISCOVERY.md#arxiv-日期与入口)只核受影响条目。它们目前不在候选或 Books，不构成“零修订”或完整覆盖。
- **本窗外部保留：** [Z.ai Research](https://www.zhipuai.cn/zh/research) 的同日历史目录未恢复。官方发布与 GLM 仓库切片只支持已见记录，不能证明历史目录无遗漏；两条旧研究路径的有界 CDX 未返回可用捕获。仅在有能界定当日的官方目录或存档原件、或有带日期及正文的具名发布时定点恢复，不作为正面证据。
- **用户暂停边界：** 混元和指定 Google 家族不做材料恢复或证据采用；其他机构和家族照常。生物/科学应用不归本研究阶段。

## 6. 复核

复核者：主智能体（独立于本日作者）
结论：通过

复核 41 个家族的来源、日期、贡献、证据边界与 Books 处置：31 个 arXiv 首版逐项对上 CS 原榜，9 项实质修订对上 cs.CL 替换原榜，另读 Meta 同日官方首稿。对照本日 5～6 分材料的关键方法与评价，以及重要修订中实际改变的对照或假设；修正 Ola 的训练顺序、ChamaleonLLM 的动态更新位置和语音评测的表述。核对已写入 Ch55、Ch36 的实际正文及回退条件，Ch45 对预测式预取已有覆盖。分层复查有限原榜中不具新增机制的改版、既有首发和官方活动公告，重点抽查 HLE 的 checkpoint/温度变更与 DEFAME 的时间切面，不把其余未恢复分类当作已检查。V3 结构校验及 `git diff --check` 通过。
