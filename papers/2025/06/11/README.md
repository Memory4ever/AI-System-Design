# Daily Research — 2025-06-11

**规范：** V3
**窗口：** 2025-06-10 ～ 2025-06-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T10:51:02+08:00

## 1. 结论

已确认 27 个窗内候选家族，26 项完成作者标准审阅、1 项完成作者深入审阅。3 项 Books 已有覆盖、23 项仅报告，Canonical BPE 支持的“支持约束不等同于保相对概率”已写入 Ch11。RPT、Through the Valley 和 ReLIFT 把生成推理的监督路径、冷启动以及零成功 rollout 的教师介入分开；不能据此推断推理能力或训练成本普遍改善。TERAIO 说明可重复训练图的张量寿命可以指导跨 SSD/host 的迁移，带宽不足时仍可能等待。推理与闭环评估的各项对照仍受模拟、模型、工作负载和评价条件限制。来源与日级复核状态见 §2、§5–6。

## 2. 来源覆盖

[原始查询、日期和筛选记录](../_sources/daily-20250611/RESEARCH_20261122.md)；[续跑日期、主题查询与机构切片](../_sources/daily-20250611/CONTINUATION_20261123.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的 1,422 条结构化时间转北京时间，06-09～11 只于 06-09 18:00 列一个窗外事项；另读 06-10 [o3-pro 公告更新](https://openai.com/index/introducing-o3-and-o4-mini/)与[发布说明](https://help.openai.com/en/articles/9624314-model-release-notes)，不收仅发布声明 | 已检查 | 限 RSS 所覆盖的首发和另查的更新，RSS 本身不证明页面无更新 |
| SRC-ANTHROPIC | [Research 历史页 6](https://www.anthropic.com/listing/research/default/6) 24 项相邻 06-13 / 05-29；Engineering、Alignment、Interpretability 的实际历史主题分页复查；[Alignment 公开索引](https://alignment.anthropic.com/)另核三条六月材料 | 已检查 | 目录不等于所有早稿均可定日；`cheap-monitors` 的发布时间须取得具名原始字段，单列保留 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)本窗夹在 06-20 至 06-01；[Research 六月 Blog 目录](https://research.google/blog/2025/06/)相关条目 06-25、06-06；另核 [DeepMind Blog p7](https://deepmind.google/blog/page/7/) 模型/多模态切片 | 已检查 | 仅限可恢复的官方切片；用户停止的具名 OpenReview 原稿单列保留，不作零命中 |
| SRC-META-AI | [FAIR Publications 第 8 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8)标 06-10 的 V-JEPA 2/MVP 与单篇 [V-JEPA 2](https://ai.meta.com/research/publications/v-jepa-2-self-supervised-video-models-enable-understanding-prediction-and-planning/)、[MVP](https://ai.meta.com/research/publications/a-shortcut-aware-video-qa-benchmark-for-physical-understanding-via-minimal-video-pairs/) 页面及 [FAIR 06-11 同次发布](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)逐项比对，未拿索引日替代首公开 | 已检查 | 只留窗外发布与可能更早记录的定点重开条件，不声称无更早正文 |
| SRC-QWEN | [官方旧站 p2](https://qwenlm.github.io/page/2/)可读历史：相邻 06-05 Embedding、06-26 Qwen-VLo 中无此日报窗记录 | 已检查 | 无；结论限该站实际可读发布切片 |
| SRC-DEEPSEEK | [模型披露](https://deepseek.com/en/transparency/)及 [API 更新史](https://api-docs.deepseek.com/updates/) 05-28/08-21 间无新模型；[R1](https://api.github.com/repos/deepseek-ai/DeepSeek-R1/releases?per_page=100) / [V3](https://api.github.com/repos/deepseek-ai/DeepSeek-V3/releases?per_page=100) 同期 GitHub 发行明细 | 已检查 | 限主要模型及相关发布，未逐 commit 当作研究事件 |
| SRC-MOONSHOT | [Kimi Research](https://www.kimi.com/en/blog/) 04-26 后接 06-17/20；[平台 Blog](https://platform.kimi.com/blog)、[Kimi-VL release](https://api.github.com/repos/MoonshotAI/Kimi-VL/releases?per_page=100) 和 GitHub org 创建窗口 | 已检查 | 限实际模型、Agent 公布切片；已建仓库创建时间不是 release |
| SRC-TENCENT-HUNYUAN | 按用户指示停止，不开官方源、替代入口或委派 | 受阻 | 用户明确解除限制后仅重开当窗；不作零命中或覆盖断言 |
| SRC-ZAI | [Research 页 2](https://www.zhipuai.cn/zh/research?page=2) `hasMore=false`、历史底 2025-12-07，页 3 无更早条目；[发布页](https://docs.z.ai/release-notes/new-released)仅近期，[GLM-V](https://github.com/zai-org/GLM-V) 记 07-01 初代 Thinking | 受阻 | 缺覆盖 06-10 的官方历史研究索引或对应日期的官方发布档；创建切片不能代替，不宣布零命中 |
| SRC-BYTEDANCE-SEED | 官方论文/Blog [历史 JSON 切片](../_sources/daily-20250611/CONTINUATION_20261123.md#每日机构切片)。当窗 [CVPR 汇总](https://seed.bytedance.com/en/blog/meet-seed-at-cvpr-2025-12-papers-accepted-and-2-talks) 是已公开成果简介，SeedVR2 稿为 06-06，Seedance 博文为 06-11 | 已检查 | HTTP JSON 日期取原字段，GitHub 创建不当成公开 release |
| SRC-BAIDU-ERNIE | [中文 Blog p2](https://ernie.baidu.com/blog/zh/page/2/)历史底至 06-30，[官方 ERNIE GitHub releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)在 05-27～07-01 仅 06-30 4.5 项 | 已检查 | 只限可用官方 Blog/发行切片，不能替代早于博客历史底的非目录正文 |
| SRC-XIAOMI-MIMO | [MiMo 官方页](https://mimo.xiaomi.com/)邻近 06-04 MiMo-VL，GitHub [MiMo](https://api.github.com/repos/XiaomiMiMo/MiMo/releases?per_page=100)和 [MiMo-VL](https://api.github.com/repos/XiaomiMiMo/MiMo-VL/releases?per_page=100) 邻窗无发行、org 邻窗无新仓记录 | 已检查 | 只限相关模型与实际检查的 release |
| SRC-MINIMAX | [M1](https://www.minimax.io/news/minimaxm1) 06-16、[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 06-18、[Agent](https://www.minimax.io/news/minimax-agent) 06-19；中英文 Research/News 页 2 不增加更早记录、sitemap 无当窗档，中文 Blog 直接从 10-27 跳至 01-15 | 受阻 | 缺可定本窗的官方历史目录或具名原件；不从产品发布时间的邻近记录宣布零命中 |
| SRC-ARXIV | [当月官方分类目录](https://arxiv.org/list/cs/2025-06)定位身份，四主题 DataCite 原始题名记录 88/31/2/4（重叠、不等日公开计数）；Atom 系统查询无响应，改用 [cs.DC/AR/OS/PF/PL 月页 ID 包络](../_sources/daily-20250611/CONTINUATION_20261123.md#arxiv-分主题补检与停止位置) 逐页定向标题；入选 TERAIO、排除多 LLM 路由综述 | 已检查 | 只证明约定主题的有界检查，并非恢复全部日公告；未决首公开单列，不把宽目录转成逐项待办 |
| SRC-OPENREVIEW | 按需定点核 Diffuse Everything 早稿信号；不访问已停止的 Google `FDruZlKWUb` | 受阻 | `AjbiIcRt6q` 公开根稿和两 API 均 challenge；缺根稿首次公开记录，或相同核心的带时标作者早稿 |
| 表外：[Apple Developer WWDC25](https://developer.apple.com/videos/wwdc2025/) | 主题演讲及同次框架发布证据，Apple 中国大陆列北京时间 6 月 10 日 | 已检查 | 仅限此框架事件，不声明整场大会都归本窗 |
| 表外：[Mistral Magistral](https://mistral.ai/news/magistral) | 定点核 [发布](https://mistral.ai/news/magistral/)的结构化日期、[初始卡](https://huggingface.co/mistralai/Magistral-Small-2506/commit/87bf497ed11f0b1ef6a0aebaa6744ddbe325a65a)和 arXiv 独立事件，不扫描每周机构目录 | 已检查 | 窗内发布没有可审的独立机制变化；精确 arXiv 技术稿事件在 BJT 6 月 13 日 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepVideo-R1: Video Reinforcement Fine-Tuning via Difficulty-aware Regressive GRPO](https://arxiv.org/abs/2506.07464v1) | 2025-06-10 | 由 clipped policy surrogate 切到组相对 advantage 回归、另在输入侧生成当前策略可解样本，改变视频 RL 更新信号和数据选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给出视频局部比较，不改 [TRAIN-GRPO](../../../../books/part-04-training-system/33-grpo.md#比较人口baseline-与尺度必须分开检查) 对比较人口和 policy 约束的通用推理 |
| [WWDC25 Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/286/) | 2025-06-10 | 端侧模型不再只经系统内建界面，应用能将 Swift 类型作为生成约束，并消费流式结构化快照及工具参数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SGLANG` 的[结构化生成](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state)已解释生成期间的合法输出约束；`AGENT-TOOL-CALLING` 的 [Tool Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-contract)已分开 schema、参数语义与执行，Apple 是这两条机制在端侧 Swift 接口中的实例 |
| [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982v1) | 2025-06-10 | 将用户从被动消息来源变成能观测并改变环境的独立执行方，用同一电信任务的控制变体暴露协作负担；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留这个作用域明确的 benchmark 实例；不是把模拟人或 oracle 变体作为 `PLATFORM-EVALUATION-SYSTEM` 下真人团队因果估计的替代 |
| [Reinforcement Pre-Training](https://arxiv.org/abs/2506.08007v1) | 2025-06-10 | 将语料的可见后续 token 作为生成推理后所交预测的验证标签，改变普通 next-token 训练的监督路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` 的训练目标选择新增一个续训局部证据，但不是原论文标题所能暗示的从随机初始化预训练配方 |
| [Through the Valley: Path to Effective Long CoT Training for Small Language Models](https://arxiv.org/abs/2506.07712v1) | 2025-06-10 | 小模型有限长 CoT SFT 可出现先降再恢复的路径，并改变后续 RL 的起点，增加冷启验收条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：为 `TRAIN-SFT` 的示范质量及冷启验收提供有限数学对照，不写入跨模型统一数据量或可靠恢复门槛 |
| [BitVLA: 1-bit Vision-Language-Action Models for Robotics Manipulation](https://arxiv.org/abs/2506.07530v1) | 2025-06-10 | 在已有低比特语言骨干上，把视觉编码器也纳入低比特蒸馏，并保留闭环仿真对照，暴露整条模型而非只压语言权重的收益与代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 的视觉误差与真实动作验收边界不因仿真显存/性能而改变 |
| [Rethinking Cross-Modal Interaction in Multimodal Diffusion Transformers](https://arxiv.org/abs/2506.07986v1) | 2025-06-10 | 为 MM-DiT 的跨模态注意力引入温度及 denoising timestep 条件，对联合注意力视觉/文字竞争提供可控替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 下的有限对齐/退化对照，不改通用扩散 factorization 或推理性能结论 |
| [MiniCPM4: Ultra-Efficient LLMs on End Devices](https://arxiv.org/abs/2506.07900v1) | 2025-06-10 | 技术报告新增有对照的分块 rollout 及跨策略版本 log-prob 路径，显示生成长尾代价可转移到训练计算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` 的[Partial Rollout](../../../../books/part-04-training-system/33-grpo.md#partial-rollout减少-straggler也把-trajectory-变成持久状态)已分开长尾调度、真实逐段行为概率和更新资格，不因这个模型已有发布再改章节 |
| [OneIG-Bench: Omni-dimensional Nuanced Evaluation for Image Generation](https://arxiv.org/abs/2506.07977v1) | 2025-06-10 | 给图像生成的知识/推理相似度及渲染文字单列量尺；同 BAGEL 的 CoT 变体在两轴反向，暴露只看一个图像质量分数的盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 下的单模型配置反例，不把代理分数当求解正确率或图像产品验收 |
| [MoE-GPS: Guidlines for Prediction Strategy for Dynamic Expert Duplication in MoE Load Balancing](https://arxiv.org/abs/2506.07366v1) | 2025-06-10 | 为副本分配比较总负载预测与逐 token 目的预测，表明网络瓶颈能改变两者取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-MOE` 下的单层模拟证据，不作为 GPU 集群布局或端到端 SLO 建议 |
| [MoQAE: Mixed-Precision Quantization for Long-Context LLM Inference via Mixture of Quantization-Aware Experts](https://arxiv.org/abs/2506.07533v1) | 2025-06-10 | 将 KV cache 精度作为分块路由策略，考察共享决策带来的开销与质量变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-GPU-MEMORY` 的局部显存、质量与 decode 代价对照，不把选择比特数等同真实部署吞吐 |
| [Graph-KV: Breaking Sequence via Injecting Structural Biases into Large Language Models](https://arxiv.org/abs/2506.07334v1) | 2025-06-10 | 为独立编码的块加显式有向依赖与共享位置，使局部证据在生成前聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 下的组合证据，任务需要可用依赖；不改造一般 RAG 的检索器或承诺 cache 收益 |
| [G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems](https://arxiv.org/abs/2506.07398v1) | 2025-06-10 | 用历史问题连接团队经验和细粒度协作轨迹，再按角色过滤注入，测试两类记忆是否互补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-MEMORY` 下的组件消融与成本反侧；未单独识别角色路由的净效应 |
| [Language Models over Canonical Byte-Pair Encodings](https://arxiv.org/abs/2506.07956v1) | 2025-06-10 | 把确定性编码与生成分布支持分开，用全局条件化和局部屏蔽对比仅保支持与相对概率不变；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` 的[分词路径与模型概率](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)补全局条件化、局部限制和构造式训练三者的分工 |
| [Pre-trained Large Language Models Learn Hidden Markov Models In-context](https://arxiv.org/abs/2506.07298v1) | 2025-06-10 | 合成序列中改变隐状态与发射特性，检验增加上下文与短历史统计基线何时改变预测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可控的 ICL 预测证据，不将输出预测逼近认作模型恢复了真实状态转移 |
| [Learning What Reinforcement Learning Can't: Interleaved Online Fine-Tuning for Hardest Questions](https://arxiv.org/abs/2506.07527v1) | 2025-06-10 | 以当前策略零成功的题进入教师示范缓冲区并触发 SFT，改变固定冷启再 RL 的调度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-GRPO` 已覆盖全错组与教师监督分流；保留这个批缓冲调度和有限频率对照，不外推为必要规则 |
| [Play to Generalize: Learning to Reason Through Game Play](https://arxiv.org/abs/2506.08011v1) | 2025-06-10 | 以规则可验证的视觉游戏作后训练信号，由未在这个 RL 阶段见过的视觉题检验迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 下的底座与基准条件实例，不得由跨题集改善判断独立获得通用推理 |
| [LLM-Enhanced Rapid-Reflex Async-Reflect Embodied Agent for Real-Time Decision-Making in Dynamically Changing Environments](https://arxiv.org/abs/2506.07223v1) | 2025-06-10 | 将推理等待计成环境继续演化的帧，比较阻塞决策与快策略先执行、慢模型异步反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 下的闭环仿真对照，不认证设备安全、速度或可中断性 |
| [SpatialLM: Training Large Language Models for Structured Indoor Modeling](https://arxiv.org/abs/2506.07491v1) | 2025-06-10 | 技术报告新增点云分辨率及编码器训练策略的同任务对照，出现更多视觉 token 但 F1 反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 下的感知带宽与模型预算反例，不重复计三月模型发布或改写统一最优分辨率 |
| [Fixing It in Post: A Comparative Study of LLM Post-Training Data Quality and Model Performance](https://arxiv.org/abs/2506.06522v1) | 2025-06-10 | 发现单轮与多轮评分分布不可直接同阈过滤；按 turn 类型分层，再在欠覆盖任务上受控放宽阈值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA` 的有限混料证据，judge 与样本预算是当前协议的一部分，不改标准阈值 |
| [Canonical Autoregressive Generation](https://arxiv.org/abs/2506.06446v1) | 2025-06-10 | 独立给出形式化 BPE 的前缀封闭性、局部采样规则和 token 序列 KL 改善的条件，明确不保字符串边缘距离；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` 的[分词路径与模型概率](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)已由本日另一独立材料落实支持与概率分离，不重复改书 |
| [Mimicking or Reasoning: Rethinking Multi-Modal In-Context Learning in Vision-Language Models](https://arxiv.org/abs/2506.07936v1) | 2025-06-10 | 将示范题分布和答案格式分开干预，揭示检索更多多模态示范或加入推理文字不总是提高目标题表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 下的配对切片证据，不把少样本准确率变化等同机制存废 |
| [Frame Guidance: Training-Free Guidance for Frame-Level Control in Video Diffusion Models](https://arxiv.org/abs/2506.07177v1) | 2025-06-10 | 利用因果视频 VAE 的时间局部性限制引导损失的解码范围，再单独处理布局和时间一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的受限采样途径，不批准任意视频 VAE、时长或净加速 |
| [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962v1) | 2025-06-10 | 把双方都答错时的错误一致率单独计量，并在答案作为裁判时检验同错造成的偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 下的选择题共错检验，不把 provider 不同视为独立，也不外推开放式人评 |
| [Curriculum Reinforcement Learning from Easy to Hard Tasks Improves LLM Reasoning](https://arxiv.org/abs/2506.06632v1) | 2025-06-10 | 比较均匀混合、硬切换与连续移走易题的课程采样，显示稀疏奖励下简单题的退场速度会改变收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-GRPO` 的课程调度局部证据；不采用配比为生产默认，不从近似策略迭代证明现有 LLM 达到该条件 |
| [FREE: Fast and Robust Vision Language Models with Early Exits](https://arxiv.org/abs/2506.06884v1) | 2025-06-10 | 固定最后输出头、训练中间适配层去接近最终特征，比较能否缓解朴素多出口的中层精度谷；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 下的局部层深/预测接口对照，参数量代理不代表实际推理速度 |
| [Cost-Efficient LLM Training with Lifetime-Aware Tensor Offloading via GPUDirect Storage](https://arxiv.org/abs/2506.06472v1) | 2025-06-10 | 用可重复训练图的张量非活跃时段与剩余 I/O 带宽共同确定 SSD 和 host 迁移/预取次序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-ZERO` 下更细的编译期 offload 路径；不改 Ch39 的层级延迟与版本可用性约束 |

## 4. 证据与知识整合

### [DeepVideo-R1: Video Reinforcement Fine-Tuning via Difficulty-aware Regressive GRPO](https://arxiv.org/abs/2506.07464v1)

仅采用 [v1 正文](https://arxiv.org/html/2506.07464v1)。§3.2 用当前/旧策略的序列 log-ratio 经同组标准化构造预测 advantage，对组内 reward 计算的目标做回归；推导以相对旧策略的 KL 正则目标开始，不能把去掉 `clip/min` 读成取消所有约束或证明实际训练始终在固定 trust region 内。回归换了更新目标，并不会凭空把同分样本变成可区分奖励；§3.3 另用降低或提高难度的增广改变输入人口。§4.1、§4.3 表 5–6 的 Qwen2.5-VL-3B / SEED-Bench-R1 对照支持这两条可分别试验的设计：例如 L1 由 GRPO 的 39.56，分别到仅加难度增广的 41.71、仅切换回归目标的 44.20、两者并用的 48.05。此为作者准确/格式奖励与数据条件下的局部对照，不是任意视频、奖励或训练预算下的普遍收益。没有直接核验硬件、精度、完整训练加生成预算与跨种子稳定性；不推断训练净加速。旧版本后续修订不进入本窗。[日期与限制](../_sources/daily-20250611/RESEARCH_20261122.md#deepvideo-r1)。

### [WWDC25 Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/286/)

日期归 WWDC25 公开主题演讲发布；用官方同次大会的开发讲解解释该发布，不把讲解内每个细节另定首次公开日期。官方 session 286 的 05:20、07:45、11:28、16:11 演示了把 Swift 类型变成 guided generation 约束，怎样将生成过程中逐步补全的内容作为快照交给界面，以及应用注册工具后由框架生成结构化参数、调用实现并将输出交回带 transcript 的会话。部分对象不是最终业务判断；结构合法不等于生成值正确，客户端配置也不代替执行前权限判断。官方给出适用设备/区域检查及 guardrail、语言或上下文限制；示例不是负载对照，也不能证明端到端延迟、全功能离线或设备普适性。此处只采用实际宣布的接口与官方说明，不把七月技术报告和七月修改的对比图倒填六月。[日期与限制](../_sources/daily-20250611/RESEARCH_20261122.md#apple-wwdc25)。

### [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982v1)

[v1](https://arxiv.org/html/2506.07982v1) §3.1–3.3 将总状态分成 Agent 侧、用户侧以及共享交互记录；双方分别看到本方观察和对方消息，工具可修改相应状态，评价依靠运行后的状态/轨迹与任务要求，不靠两边模型自述。§4.2 图 4 的电信仿真对比 Default、No-User（改给单 Agent 全部工具和工单/成功标准）、Oracle Plan（提供标准动作序列）。gpt-4.1、o4-mini 的原 policy 下，Default 的 pass^1 均低于 No-User，而 workflow 提示在 Oracle Plan 下反而退步。它支持单方成功率不能代替双控制测试，但角色、信息与工具权限一起变化，不是纯粹沟通代价的因果测量。用户是受限工具/指令下的 LLM simulator，不是真人，也不能代表生产负载。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#humanagent-team-必须成为独立-evaluation-object)已要求人、任务、工具、轨迹和结果绑定，保留真实人类评价；这里仅报告如何为双执行方构建可控实验。

### [Reinforcement Pre-Training](https://arxiv.org/abs/2506.08007v1)

[v1](https://arxiv.org/html/2506.08007v1) §3.1–3.3 在固定前缀上采样推理轨迹，再从输出解析所猜 token，用语料中的真实下一个 token 判分；从已有 DeepSeek-R1-Distill-Qwen-14B 用 GRPO 续训，训练位点由 1.5B 代理的高熵筛选，非随机初始化或全语料直接 RL。§4.1 表 1 在 200 个留出 OmniMATH 样本、同家族 14B 的比较中，hard 切片 RPT 为 23.75%，直接 top-1 为 20.43%，未专门训练的推理后猜测为 1.41%。hard 难度由指定模型熵定义，不说明真实语义难度；模型模仿的真实 token 也不是唯一正确文本或推理证明。续训和额外生成明显是不同预算，§4.2 的局部 compute 曲线不证明固定计算/延迟下优于标准交叉熵。作为训练目标替代的有限实例留在日报，不改变 [Ch28 的训练目标路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)。

### [Through the Valley: Path to Effective Long CoT Training for Small Language Models](https://arxiv.org/abs/2506.07712v1)

[v1](https://arxiv.org/html/2506.07712v1) §2.2–2.3 对 Qwen2.5、Llama3、Gemma3 的小模型按数据量训练长 CoT，从原指令模型与不同数据量检查准确率和回答长度；有限监督时出现长而退分，后续更多示范在较大者恢复得更快，部分最小模型即使在作者 220k 臂也未完全恢复。§4 对作者所测冷启动比较展示初期退化可能传到 RL，更多 SFT 能改善这套续训结果；附录 B.2 的不同数据量臂 epoch 和 batch 也变了，不能读成固定 token/步数下只改变样本数的因果。作者对错误累积的检查支持一种解释，不识别长 CoT 长度、示范内容和早期反思风格的独立效应，亦不外推代码/其他领域。不写入 [Ch29](../../../../books/part-04-training-system/29-sft.md) 的普适冷启阈值，保留按小模型自身准确率与长度联合验收的证据。

### [BitVLA: 1-bit Vision-Language-Action Models for Robotics Manipulation](https://arxiv.org/abs/2506.07530v1)

[v1](https://arxiv.org/html/2506.07530v1) §3.1–3.3 先保留全精度视觉编码器以与 BitNet b1.58 语言骨干训练对接，再固定其余组件，仅训练待压缩视觉编码器以全精度教师做表示对齐（三值权重、8-bit 激活），随后做机器人适配。§4 表 1–2 比较 LIBERO 仿真原版和 bitsandbytes INT4/INT8 backbone 版本；表 3–5 区分视觉编码器占用和表示对齐消融，表示对齐对五项 VQA 的均值改善大过作者所示部分 LIBERO 数值。报告的 1.4 GB 是论文设定下占用，不覆盖全部硬件/kernel/runtime；原全精度大模型在 LIBERO-Long 仍更强，机器人预训练与架构均不同，不能单归因于位宽。未做实机闭环、延迟、控制周期或安全验收。保留为 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 附近的有限压缩分支证据，不重写环境反馈与动作验收边界。

### [Rethinking Cross-Modal Interaction in Multimodal Diffusion Transformers](https://arxiv.org/abs/2506.07986v1)

[v1](https://arxiv.org/html/2506.07986v1) §3.2–3.3 诊断 joint softmax 对两模态 token 数量及时间阶段敏感，TACA 对跨模态交互引入温度系数和时间调度，再用 LoRA 适配。§4.1–4.3 表 4 固定同数据及训练超参的 FLUX.1-Dev LoRA-only 对照：T2I-CompBench 逐属性抽 100 prompt 的 Spatial 由 0.187 到 γ₀=1.2 的 0.207；γ₀=1.3 可再提高 Spatial 却降低 Color/Texture。表 5 比较两个骨干对阈值和温度的敏感度，不证明单一最优阈值或固定掩码跨模型通用；复杂 prompt、视觉评价及所测用户偏好也仅在作者样本。未核对部署 latency/吞吐或等端到端成本，不能把此控制参数的局部增益升级成 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的通用采样理论。

### [MiniCPM4: Ultra-Efficient LLMs on End Devices](https://arxiv.org/abs/2506.07900v1)

模型系列在作者发行历史中为 6 月 6 日；这里采用的是 [v1 技术报告](https://arxiv.org/html/2506.07900v1)披露的 §3.2 Algorithm 1、§3.2.3–4 和表 2。每轮给采样一个 chunk 长度上限，未完前缀和原策略 log-prob 跨轮保留、续写后按该段行为策略构造重要性比；这确实引入了部分 off-policy，原报告为此还叠加 dual-clip、KL/reference 更新和异常样本过滤。作者在 DeepSeek-R1-Distill-Qwen-1.5B、DAPO、64 A800、150 步、每题 8 rollout 比较完整和分块采样；由 8k 到 4k，sampling 时间读数下降，但整步读数变化很小。对照完整采样，4k 臂 AIME24 略退而 AIME25 上升。论文对时量归一化描述与表格没有统一可复核计时单位，这里不用绝对秒数；没有隔离所有稳定化组件或兑现 8B/MiniCPM4 交付 SLO。Books 已说明逐段行为概率、调度和长期分布偏差之间的区别，保留现有表述。

### [OneIG-Bench: Omni-dimensional Nuanced Evaluation for Image Generation](https://arxiv.org/abs/2506.07977v1)

[v1](https://arxiv.org/html/2506.07977v1) §4.1、表 2–3 及附录生成配置。作者将 VLM 识别图片文字后的编辑距离、完整率和词准确率合成文字分；另以 GPT-4o 出参考、LLM2CLIP 算图文相似度作为知识/推理代理。BAGEL 7B 与 CoT 变体设定相同 CFG 4、1024² 图像、50 去噪步；英文表的文字分 0.244→0.020，知识/推理分 0.173→0.206，中文分表同方向。两轴使用各自的输入人口和评分器，不得把分数差解释成同题的权衡曲线；生成配置相同也不等总推理成本。保留这个可复查的反向表现，用于说明 [Ch66 的多维评价原则](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#为什么选一个分数不是评估系统)为何需要分别守住文字与知识代理读数，不外推到全模型和真实用户。

### [MoE-GPS: Guidlines for Prediction Strategy for Dynamic Expert Duplication in MoE Load Balancing](https://arxiv.org/abs/2506.07366v1)

[v1](https://arxiv.org/html/2506.07366v1) §3.1–3.4、§4 图 6–7 比较只预测每位专家的总 token 量、再按真实 router 分发，与预先预测每个 token 去向、试图省通信的路径。前者负担较轻但不消除实际 dispatch；后者在预测失准时还要为重新分发付费。Mixtral 8×7B、MMLU、batch 1、输入长度 512、4 张全连接 A100 的单层 LLMCompass 模拟中，图 7 的高带宽或低偏斜设置偏向总负载策略；模仿低带宽互联且高偏斜时，逐 token 策略有胜例。总负载预测开销在这个比较中取近零，并且模拟没有 FlashAttention，副本搬运不是完整实机 trace。因而只保留“优先估能改变瓶颈的变量”这一局部对照，不引用摘要百分比作端到端收益，不定义实际 placement 周期。

### [MoQAE: Mixed-Precision Quantization for Long-Context LLM Inference via Mixture of Quantization-Aware Experts](https://arxiv.org/abs/2506.07533v1)

[v1](https://arxiv.org/html/2506.07533v1) §3.2–3.4：在 KV cache 写入时由 router 选择该 chunk 的精度配置，而不是改变 MoE FFN；冻结块首精度、组内多层复用决策以减少额外运算。§4.1–4.3 的通用实验环境是 H20 96 GB、32-token chunk、共享组大小 3，覆盖 Llama/Mistral 等设置。表 2 LongBench 的 MoQAE/FP16 并非各轴全胜；表 5 关闭共享反而增加 decode latency，默认臂仍比 FP16 慢，数值不支持正文对去共享的“改善”措辞。表 4 高 λ 的平均 bits 上升，内存也不是单调下降，不采信正文对应的单调描述。证据只支持存在精度、显存、质量和路由费的折中；没有按统一吞吐/SLO 扫并发，亦不把测到的 decode 指标换算端到端加速。

### [Graph-KV: Breaking Sequence via Injecting Structural Biases into Large Language Models](https://arxiv.org/abs/2506.07334v1)

[v1](https://arxiv.org/html/2506.07334v1) §3.1 让 target 文本段在更新其表示时只读指定 source 的 KV，各自复用一个位置区间，最后 query/answer 可以读 source 和更新后 target。作者只做一轮结构传播。§4.1 表 2 与附录 A.1.1 比较同一 8B-Block 的 Sequential、Block-RAG 和 Graph-KV；以 10 个文本块、预测中出现正确答案计准确度，Full 对所测 Multihop-RAG 平均准确率 46.41，高于 Block-RAG 的 43.32，但若干直接问题切片不是越多边越好。§4.2 图 3 相关文本前后顺序和 distractor 对照说明扁平序列可能受位置影响；图结构选择、位置变化与注意力规则一起变，不能把结果单归因为 KV 复用或 sparse kernel，也没有证明检索器能自动提供可靠图边。

### [G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems](https://arxiv.org/abs/2506.07398v1)

v1 §4.1–4.3 由相似历史问题上行取洞见、下行精简历史协作轨迹，按角色筛入各 Agent 的 context；完成任务后再存轨迹和反馈。§5.4 表 2 的 Qwen2.5-14B / AutoGen 中，PDDL 双路 55.24，单取轨迹 54.46、单取洞见 50.00；FEVER 两类信号的单路次序反转。图 4 更大的扩展范围可引入无关经验；§5.3 也报告图维护与提示的额外 token 成本。不同组件不保证等 token 或等调用预算，角色过滤、图结构和分配政策未全独立隔离；不证明可迁移到真实团队或允许跳过原轨迹证据。

### [Language Models over Canonical Byte-Pair Encodings](https://arxiv.org/abs/2506.07956v1)

v1 §2.6 定义规范 token 序列集合 D 为编码器的像，先 decode 再 encode 仍为同一 token 序列才算规范；任一可见文本路径与规范路径不是同一事件。§3.1 Prop. 1：把原分布条件化在 D 上，若 Z=p(D)>0，则保 D 中序列的相对概率；在真实目标分布全位于 D 的前提下，forward KL 下降 −log Z。§3.2.1 拒绝采样约需 1/Z 次提议，精确逐步采样需未来后缀的规范质量；§3.2.2 Prop. 2–3 的逐步屏蔽虽保 D 的支持约束，但路径上各次归一因子不同，不保持 D 内原相对概率。§4 将约束纳入训练又是不同方案；不能把它写成热替换。附录 B Theorem 1 / Lemma 3 的相邻 token 检查只针对形式化 BPE；§5.1 实际 pretokenizer 边界、附录 A 的 UTF-8 字节前缀与 EOS 仍需单独验证。§5 的 GPT-2/Llama、PTB/WikiText 只评价 held-out log-loss，局部/全局估计大小次序也并非所有行一致，不保证采样任务表现或推理提速。Books 的拟补处仅是“支持约束与保相对概率的选择”，不重复解释跨 tokenizer 的概率聚合。

### [Pre-trained Large Language Models Learn Hidden Markov Models In-context](https://arxiv.org/abs/2506.07298v1)

v1 §2.2–2.3、§3.1–3.3、图 3–5 与附录 D 的合成序列控制。随观察序列变长，部分设置中 next-observation accuracy 和预测分布 Hellinger 距离逼近使用真实生成参数的对照；改变转移和发射熵或混合特性时，收敛速度及缺口不恒定。截断历史的条件统计对照在较快混合设定也可接近 oracle，不能只比 unigram 得出必须使用 LLM。正文与图 4 对 “mixing rate” 快慢命名有不一致，此处以附录给出的参数定义为准，不另报固定阈值。谱学习的界不是 LLM 参数恢复定理；不纳入动物行为应用。

### [Learning What Reinforcement Learning Can't: Interleaved Online Fine-Tuning for Hardest Questions](https://arxiv.org/abs/2506.07527v1)

v1 §2.2 用指定采样组内全错触发外部示范请求或读取预先生成的示范，验证终值、缓冲至一批后才插入 SFT 更新，其他组继续按 RL 路径。§3.1–3.4 表 2 的 Qwen2.5-Math-7B-Base 对照中，作者匹配示范数的固定间隔臂 overall 49.1，动态 ReLIFT 51.1；固定间隔在 MATH-500 单项 86.0 高于 85.2。对每步插入和随机挑题亦有反侧，但这不是同 teacher 生成、总 rollout token 或 wall time 的全面对照。有限组零成功不等真实成功率为零，终值验证不保证示范每步正确，也不证明 RL 永远学不出新能力。

### [Play to Generalize: Learning to Reason Through Game Play](https://arxiv.org/abs/2506.08011v1)

v1 §2、§3 表 2–4 的 Qwen2.5-VL-7B 以 Snake 行为、物体旋转标签作可验证后训练，训练为作者默认的 MM-Eureka 配置、6 张 A100 80 GB。在表 3，相对作者测试的 Qwen 基线，混合游戏臂 CLEVR+ 均值 54.9→81.7、MMMU validation 54.3→58.0，而 MMMU-Pro 37.0→37.4，单 Snake 臂为 36.6。作者也检验奖励、提示和 RL/SFT 变体；这些对照不等多训练域、等算力及无底座污染。允许说这套合成奖励对部分未用作本次 RL 训练的基准有迁移信号，不证明游戏就是推理的通用训练来源。

### [LLM-Enhanced Rapid-Reflex Async-Reflect Embodied Agent for Real-Time Decision-Making in Dynamically Changing Environments](https://arxiv.org/abs/2506.07223v1)

v1 §2–4 明确把推理等待按 `秒 × FPS` 计为环境继续推进，并让快速规则先动、GPT-3.5 反思并行，之后可改动作。HAZARD 所测火情仿真为 30 FPS，作者机器为 i7-11700/RTX 3090；表 1 中 Greedy 的价值率/损害率 0.22/0.24，RRARA (Greedy) 0.29/0.23。对同步等待与规则分支的对照支持闭环评价把响应滞后计入，而异步臂阻塞时间读数 0 不等推理成本/风险消失。没有实际机器人、中断安全、网络时延或推理提供方部署的可控复验。

### [SpatialLM: Training Large Language Models for Structured Indoor Modeling](https://arxiv.org/abs/2506.07491v1)

v1 §2.2 表 3 在作者同一室内建模协议下，2× 到 4× 的均值视觉 token 数从 510 到 2,000，layout IoU@0.5 的 F1 81.4→79.3、object IoU@0.5 的 F1 61.1→58.9；2.5× 对象一侧仍略升，并非两轴共享同一最优。文中“过长序列”是解释，不是固定点云证据量后只控 token 长度的因果。§2.3 表 4 的联合单阶段与冻结/阶段解冻亦报告不同结果，不把单任务取舍推广成所有编码器默认。三月项目/权重早于窗口，仅报告六月正文对照；当期 v0.1.1 tag 的发布实际晚于本窗。

### [Fixing It in Post: A Comparative Study of LLM Post-Training Data Quality and Model Performance](https://arxiv.org/abs/2506.06522v1)

[v1](https://arxiv.org/html/2506.06522v1) §3、§4.1–4.2 表 2 和附录 D。Magpie 筛选中单轮评分变化较多，多轮打分集中在高位；文章随后对单轮和多轮各用自己的条件，并为欠覆盖类别补回适当放宽门槛的样本。在作者 Llama-3.1-8B 由 80k 混料改为 83k 的比较中，GSM8K 66.64→69.45，HumanEval 48.76→51.22；SmolLM2-1.7B 的效果不能用同样的排序概括，且标签、任务比例与样本数同时变化，不是同训练预算下仅改变组成的因果。可将分轮次、分任务查偏差作为试验方法，不能把阈值或数据集配比当通用配方。

### [Canonical Autoregressive Generation](https://arxiv.org/abs/2506.06446v1)

[v1](https://arxiv.org/html/2506.06446v1) §3.1 Theorem 1：在作者定义的 BPE 机制中，不规范的生成前缀不能靠后续加 token 修复，局部逐步测试由此有意义。§3.2 按原本权重在合法后继中局部归一；§3.3 Theorem 2 的 forward KL 只对目标支持全为规范序列、原模型覆盖目标且确有相应质量可重分配的条件，正文绝对连续性的措辞与脚注定义方向不一致，此处采用明示的 `d(s)=0 ⇒ p(s)=0`。该结果不蕴含 decoded-string 的边缘 KL 改善，也未证明与全局条件化同分布。用作独立的理论证据，不借用 v2 的价格、运行时或下游实验；Ch11 同日整合段已覆盖选择与限制。

### [Mimicking or Reasoning: Rethinking Multi-Modal In-Context Learning in Vision-Language Models](https://arxiv.org/abs/2506.07936v1)

[v1](https://arxiv.org/html/2506.07936v1) §4 图 1 用相同 OK-VQA query，分别从 OK-VQA 和 TextVQA 供示范，考察同域与移域、检索条件和格式，区分题面本可独立求解与必须借示范才能定义的任务。§5–6 表 1 保留同 support 输入，比只给答案与自生 rationale 加答案，8-shot LLaVA-CoT 在 M³CoT 42.28→50.99，但 VL-Rethinker-7B 在 A-OKVQA 的 1-shot 85.76→85.50。表 2 的 Qwen2.5-VL-7B-Instruct 对 TextVQA 的最佳 few-shot 仍低于 zero-shot、在 OK-VQA 方向不同。示范额外占用上下文且评价有基准自身匹配规则或 judge；不能将示范利用率劣化一概归为复制行为，也不能外推整个视觉 ICL 失效。

### [Frame Guidance: Training-Free Guidance for Frame-Level Control in Video Diffusion Models](https://arxiv.org/abs/2506.07177v1)

[v1](https://arxiv.org/html/2506.07177v1) §4.1–4.3 图 4 先把引导所需的目标帧映射到相关 latent 时间片段，只为该损失解码局部，并明确在所测近似局部的 CausalVAE 上比较；空间降采样另引入信号损失。§5.5 表 1 把随机回噪更新、确定性更新与组合型 VLO 作 FID/FVD 对照，组合在作者该对照两个指标更低；不把这一结果归因于局部解码，也不把 FVD 当成人类判断。测试 CogVideoX、Wan 等与附录 B 的视频集、长度及预处理，不足以推出通用时序保证；反向计算、更新和重采样仍付费，无需重新训练不等推理净省费。

### [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962v1)

[v1](https://arxiv.org/html/2506.07962v1) §3 区分题目上两个模型都错时错误选项一致，与一方错的条件；Hugging Face/HELM 提供 349/71 个模型的选择题答案，不是两份不重叠的人数。表 1 的 provider、架构、准确率只是在所测模型的相关变量；不同 provider 不保证误差独立，也不能把共同错误证明为同训练数据。§4 图 2 将裁判模型的预答当对照答案，报告与原 gold 的偏移：裁判与被评模型同错可虚增分，被评模型对而裁判错可压低分。这是特定参考答案规则的检验，不代表任意自然语言 judge 或现实招聘结果。应保留具有独立来源的 gold 与误差诊断，不从多个模型投票推出可靠性。

### [Curriculum Reinforcement Learning from Easy to Hard Tasks Improves LLM Reasoning](https://arxiv.org/abs/2506.06632v1)

[v1](https://arxiv.org/html/2506.06632v1) §3.2 定义平衡采样、不重叠阶段的传统课程与连续改变混合的 E2H-C/G。§4.1、§4.3 表 2 的 Qwen-2.5 1.5B Instruct 比较中，Blocksworld 的 hard 切片平衡 26.3、传统课程 5.8、Gaussian `(0.25,0.75)` 32.9，但另一 Gaussian 配置 `(0.75,0.25)` 只有 2.0，E2H-C 为 0；Countdown 则有传统课程优于这组 Gaussian 的反侧。实际同时改变各难度曝光、分布与重叠，不能称只改变退出时点的因果，也未排除超参挑选成本。附录的理论是带任务分解和近似策略迭代条件的界，不证明任意 LLM 或任务都会受益。

### [FREE: Fast and Robust Vision Language Models with Early Exits](https://arxiv.org/abs/2506.06884v1)

[v1](https://arxiv.org/html/2506.06884v1) §3.1–3.3 图 3 对照普通出口与带最终层特征约束的出口，在 BLIP-2 ViT-g/FlanT5-XL 的 VQAv2 评价观察中层跌落可以缓解。方法让各出口用单层可训练变换接已固定的最终分类器；§4 表 2–3 区分半监督与无监督标签条件。论文把 `Spd` 定义为平均使用参数比例的倒数，出口触发分布、实际 kernel、batch 或端侧 latency 不能从该读数获得；输出头复用、特征匹配与训练方式共同改变，不宣称任何一个单因果或任意中层可安全退出。

### [Cost-Efficient LLM Training with Lifetime-Aware Tensor Offloading via GPUDirect Storage](https://arxiv.org/abs/2506.06472v1)

[v1](https://arxiv.org/html/2506.06472v1) §3.1–3.3 在初始训练迭代记录执行图、kernel 时间和 tensor 非活跃区间，按显存压力与可用 I/O 选迁移，将计划嵌回 PyTorch 编译训练图。SSD 走 GPUDirect Storage，估计 SSD 带宽不足可用有界 host 内存；来不及恢复消费所需的张量仍要 stall。这依赖迭代图和活动模式基本稳定，未验证动态 shape 或 execution graph 变化；遇到变化应重测、改用保守路径，这是部署验收推断，不冒称作者实现动态回退。§4.1–4.4 图 7–9 的环境为 2 张 H100、每 GPU 一个含 4 SSD 的 RAID-0，full precision，关闭 activation checkpointing，比较 TERAIO SSD-only/SSD+host 与 ZeRO-Offload/Infinity；Granite-8B 中 SSD-only 与 ZeRO 近似，混用 host 才改善这一臂，容量也不自动换来理想吞吐。训练并行与搬运粒度等配置不同，不把收益归给 GDS 单因素、不采设备价格比为通用成本。已有 [Ch39 分层 offload](../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级)的前提不变，局部实例留日报。

## 5. 缺口与下一步

本窗没有尚可执行的待办。以下为本窗终态保留项：仅按条件定点重开，缺失部分不支持正面证据、Books 或无遗漏断言。

外部保留：`SRC-TENCENT-HUNYUAN` 和 Google OpenReview `FDruZlKWUb` 按用户要求停止；未访问、未用替代入口、未委派，解除停止后仅定点重开。另见[首公开与原件限制](../_sources/daily-20250611/CONTINUATION_20261123.md#日期前史和代表性排除)：Diffuse Everything 需可定日的 ICML 根稿或作者同核心早稿；Z.ai 与 MiniMax 需能覆盖本窗的官方历史档或具名原件；Anthropic `cheap-monitors` 需能将原文的月份缩到具体公开日。这些保留项均不计入候选，不支持 Books、正面证据或无遗漏判断。窗外线索（Apple The Illusion of Thinking、Meta V-JEPA 2/MVP、Seedance、SpatialLM 发行 tag）按各自原件归属，不代下一窗生成报告。

## 6. 复核

复核者：`june11_day_final`（独立日级、写后复核）；`root`（独立分项证据）。

结论：通过

逐一核对 27 个家族与 27 段证据：复用 26 项未变化的独立分项记录，直接回读 TERAIO 精确 v1、DOI 公告界、训练硬件与显存/SSD 迁移边界和仅报告边界。核对全部 14 个每日来源、1 个实际触发的按需入口和 2 个具名发布的查询边界；分层抽查 Meta 两个单篇日期、Seed 的两条、Apple 的已存档 PDF、Anthropic `cheap-monitors` 与 arXiv `06579` 综述。Apple 至迟在 06-06 的快照已公开同文，不在本窗重计；未用日期不明或停查原件支持结论。抽查不等于重扫全年。Ch11 写后另核规范支持、全局相对概率与局部解码边界，并读回前后衔接。V3、项目内链接与空白检查通过，具体证据见[续跑记录](../_sources/daily-20250611/CONTINUATION_20261123.md#独立回查事实)。
