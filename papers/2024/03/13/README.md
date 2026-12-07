# Daily Research — 2024-03-13

**规范：** V3
**窗口：** 2024-03-12 ～ 2024-03-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:04:03+08:00

## 1. 结论

本窗最值得保留的差别是：**提前取回数据，不等于仍用最新查询决定读什么。** PipeRAG 直接让滞后的查询决定下个生成块所读内容，因此能把检索藏在生成后面，但可能改变证据集合；已把这条近似路径与保持最终查询的预取分支并列写入 Ch76。另两项反证分别提醒：视觉 token 的后层冗余不等于整条服务可无损缩短，标准 teacher forcing 的损失可在第一步学错，不能只归因于生成时的误差累积。

25 个家族（22 个首公开、3 个重要修订）完成证据审阅，其中 19 项标准、6 项深入；1 项已整合、4 项已有覆盖、20 项仅报告。未复现实验。来源范围、早稿去重及外部限制见 §2、§5 与[来源记录](../_sources/daily-20240313/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/)／[Milestone](https://openai.com/research/index/milestone/)；模型、架构与训练定日期补检，回看 [Sora 技术报告（02-15）](https://openai.com/index/video-generation-models-as-world-simulators/) | 已检查 | 未见本窗具名主线发布；当前里程碑是选编，不是历史全量索引 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 定日期核 Claude [家族报告（03-04）](https://www.anthropic.com/news/claude-3-family) 与 [Haiku（03-13）](https://www.anthropic.com/news/claude-3-haiku)，扫描主题限模型、系统及可靠性 | 已检查 | 相邻两篇不计入本窗 |
| SRC-GOOGLE-AI | [Google Research 三月原始 Blog 目录](https://research.google/blog/2024/03/)、[Publications](https://research.google/pubs/)、[DeepMind Research](https://deepmind.google/research/)；03-12 [Graph Encoding](https://research.google/blog/talk-like-a-graph-encoding-graphs-for-large-language-models/) 是[原稿](https://arxiv.org/abs/2310.04560v1)的解说；DeepMind [SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) 标 03-13。FrameQuant、Diffusion Lens、Multistep Consistency 与 arXiv 原件归并 | 已检查 | 仅所列主题与可见作者材料；日博客不证明论文零命中 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 的 FAIR 模型/训练主题定日期查找，[V-JEPA（02-15）](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)／[Llama 3（04-18）](https://ai.meta.com/blog/meta-llama-3/) 核日期；榜中合著成果不重复计数 | 已检查 | 没有可复查的历史总目录，不用当前主页替代 2024 榜 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/page/8/)；核 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 与 [MoE（03-28）](https://qwenlm.github.io/blog/qwen-moe/)，不把作为 FastV 的受测模型算作同日 release | 已检查 | 只覆盖可见原始发布与本窗主题 |
| SRC-DEEPSEEK | [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 作者仓、[官方 Change Log](https://api-docs.deepseek.com/updates/)；[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL) 03-11 首发不搬日，本窗 v2 新评价归并 arXiv | 已检查 | 早期具名仓日级接口 403，不作无遗漏声明，见 §5 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI) 可见目录，定点检索 Kimi 长上下文／Agent | 受阻 | 平台页可见条目晚于目标窗，未恢复 2024 原始目录，见 §5 |
| SRC-TENCENT-HUNYUAN | 本轮暂停来源；不打开官方入口及等价镜像 | 受阻 | 授权范围，见 §5；不作为历史上不存在的来源 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 未返回可读原件，核 [ChatGLM3](https://github.com/THUDM/ChatGLM3)／[GLM-4](https://github.com/zai-org/GLM-4) 作者仓可见公告 | 受阻 | 日级提交接口亦 403；早期目录未恢复，见 §5 |
| SRC-BYTEDANCE-SEED | [Seed 官方目录](https://seed.bytedance.com/en/public_papers) 英语区 API；论文 token 0/20/40 共实见 47 条（服务计数 52），博客 0/20 实见 2 条（服务计数 31），均到 `has_more=false`，详见[分页记录](../_sources/daily-20240313/DISCOVERY.md) | 已检查 | 未见 03-12 目录日期，不能将 47/2 或服务计数当作当天总数；返回差额见 §5 |
| SRC-BAIDU-ERNIE | [官方 Blog](https://ernie.baidu.com/blog/zh/) 当前展示非历史榜，核 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 与作者域日期主题；具名仓日级接口 403 | 受阻 | 未恢复 2024-03-12 的原始研究目录，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo) 与 [MiMo Research](https://mimo.xiaomi.com/) 首个开源模型发生于 2025 年；属后来设立的 MiMo 入口 | 不适用 | 不倒填 2025 首发至 2024 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文 Blog](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI) 可见内容；[公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=204) 给出 abab6 的 2024 年 1 月时间边界 | 受阻 | 当窗历史正文未恢复；公司时间线只证明所列里程碑，见 §5 |
| SRC-ARXIV | [完整官方 CS 公告快照](https://web.archive.org/web/20240312223215id_/https://arxiv.org/list/cs/new) 的 Tue 12 Mar 24：New 734、Cross 84、Replacement 531；定位 `#item1–1349` 的主题路线与保留信号，查漏及关闭位置见[记录](../_sources/daily-20240313/DISCOVERY.md) | 已检查 | 上述系宽榜条数，不是题摘筛选数，不作全 CS 召回保证 |
| SRC-OPENREVIEW | 按需，只核 [NeurIPS 2023 Workshop 论文](https://openreview.net/pdf?id=l1u7jA60wT)、[MEND](https://openreview.net/forum?id=2Y5kBPtU0o)、[ICEE](https://openreview.net/forum?id=uIKZSStON3) 的首公开；会议原件能确定身份，后两项根帖时间受限 | 受阻 | 不扫描会议全站，不访问暂停条目；日期恢复见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-VL: Towards Real-World Vision-Language Understanding](https://arxiv.org/abs/2403.05525v2) | 2024-03-12 | 重要修订：对人评用途的样本补 GPT-4V 成对偏好，不改变原架构；[原 v1](https://arxiv.org/abs/2403.05525v1)，不重复评分 | 深入完成 | 仅报告：局部 evaluator 结果，不当作独立人评验证 |
| [Unfamiliar Finetuning Examples Control How Language Models Hallucinate](https://arxiv.org/abs/2403.05612v1) | 2024-03-12 | 用陌生输入的监督改变回退回答，并分别检验保守奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留局部诊断，陌生度代理不是部署真值 |
| [PipeRAG: Fast Retrieval-Augmented Generation via Algorithm-System Co-design](https://arxiv.org/abs/2403.05676v1) | 2024-03-12 | 以滞后查询改写分块依赖，再按重叠窗口配检索深度；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 预测检索](../../../../books/part-07-agent/76-rag.md#retrieval-可以预测未来需求但必须允许取消与过期) |
| [FLAP: Flow Adhering Planning with Constrained Decoding in LLMs](https://arxiv.org/abs/2403.05766v1) | 2024-03-12 | 将可变流程依赖变为解码时的可达约束和前瞻；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部对话基准，不是运行时权限或执行验证 |
| [Algorithmic progress in language models](https://arxiv.org/abs/2403.05812v1) | 2024-03-12 | 固定 loss 门槛的历史拟合区分资源扩张与等效效率变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 适用边界](../../../../books/part-01-worldview/07-scaling-law.md#scaling-的适用边界)，历史斜率仅在报告引用 |
| [Optimizing LLM Queries in Relational Workloads](https://arxiv.org/abs/2403.05821v1) | 2024-03-12 | 在解析层改变共享前缀的呈现和请求顺序，分离结果去重与 KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 工作流与 KV 联合调度](../../../../books/part-05-inference-system/56-inference-scheduling.md#workflow-critical-path-与-prefix-residency-必须联合决策)，SQL 字段启发式只留报告 |
| [Diffusion Lens: Interpreting Text Encoders in Text-to-Image Pipelines](https://arxiv.org/abs/2403.05846v1) | 2024-03-12 | 把 text encoder 分层读出转为同一生成消费者可比较的 probe；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受生成器和样本口径制约的探针 |
| [DeepVM: Integrating Spot and On-Demand VMs for Cost-Efficient Deep Learning Clusters in the Cloud](https://arxiv.org/abs/2403.05861v1) | 2024-03-12 | 把 checkpoint 分片落到常驻 CPU 节点，按写入拥塞和中断配置临时 GPU ranks；2 + 2 + 2 = 6 | 标准完成 | 仅报告：2023 AWS 的训练配置与费用数据，不平移 LLM 规模 |
| [Calibrating Large Language Models Using Their Generations Only](https://arxiv.org/abs/2403.05973v1) | 2024-03-12 | 黑盒接口用同簇经验正确率训练外置的文本校准器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：额外标签、模型和域稳定性的局部校准实例 |
| [FrameQuant: Flexible Low-Bit Quantization for Transformers](https://arxiv.org/abs/2403.06082v1) | 2024-03-12 | 在冗余 fusion frame 内量化，以额外系数换低比特表示的鲁棒性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线表示取舍，未证明可部署加速 |
| [RESTORE: Towards Feature Shift for Vision-Language Prompt Learning](https://arxiv.org/abs/2403.06136v1) | 2024-03-12 | 区分两模态漂移量接近与保留原对齐，并用残差适配控制共同偏离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结 CLIP 的局部 base/novel 取舍 |
| [A Comprehensive Overhaul of Multimodal Assistant with Small Language Models](https://arxiv.org/abs/2403.06199v1) | 2024-03-12 | 同一小模型方案中，分辨率提升和冻结原语在不同任务的收益可能反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：底座、任务与训练配方绑定，非普遍规模或推理结论 |
| [TRAD: Enhancing LLM Agents with Step-Wise Thought Retrieval and Aligned Decision](https://arxiv.org/abs/2403.06221v1) | 2024-03-12 | 逐步检索轨迹片段并以邻接步对冲中间表述误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短期示例选择依赖 thought 质量，不是持久执行凭据 |
| [Editing Conceptual Knowledge for Large Language Models](https://arxiv.org/abs/2403.06259v1) | 2024-03-12 | 将概念定义改写与实例适配、关联事实及自由生成分开验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型、合成样本与 evaluator 限定的失效反例 |
| [Unpacking Tokenization: Evaluating Text Compression and its Correlation with Model Performance](https://arxiv.org/abs/2403.06265v1) | 2024-03-12 | 改变 BPE 训练语料支持，检验压缩代理随模型规模和任务而变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关性不能单独归因于压缩 |
| [FastVideoEdit: Leveraging Consistency Models for Efficient Text-to-Video Editing](https://arxiv.org/abs/2403.06269v1) | 2024-03-12 | 同步源与目标 latent 去噪，以一致性采样省去单独反演；2 + 1 + 2 = 5 | 标准完成 | 仅报告：编辑器组合的有效范围，非任意视频保真保证 |
| [From Instructions to Constraints: Language Model Alignment with Automatic Constraint Verification](https://arxiv.org/abs/2403.06326v1) | 2024-03-12 | 可验证子约束合成排名监督，而非为整条定制指令取得偏好标注；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可验证性与可迁移性仅限实测约束 |
| [What Makes Quantization for Large Language Models Hard? An Empirical Study from the Lens of Perturbation](https://arxiv.org/abs/2403.06408v1) | 2024-03-12 | 等方差扰动揭示误差分配和稀有裁剪并不等价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受模型族、位宽和量化实现限制的校准启发 |
| [QuantTune: Optimizing Model Quantization with Adaptive Outlier-Driven Fine Tuning](https://arxiv.org/abs/2403.06497v1) | 2024-03-12 | 将范围放大造成的舍入与削顶分账，通过训练期 observer 压激活 outlier；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部微调适用条件，不推广单一误差比例 |
| [An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models](https://arxiv.org/abs/2403.06764v1) | 2024-03-12 | 浅层保留完整视觉交互，按注意力在深层实际减少 token；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 原有浅层交互与深层裁剪](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#先定义选择信号及其可得时点) |
| [Multistep Consistency Models](https://arxiv.org/abs/2403.06807v1) | 2024-03-12 | 把全轨一致映射拆为分段端点，训练目标和采样步数一起改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限步数、teacher 和 sampler 实验不能变成通用 recipe |
| [The pitfalls of next-token prediction](https://arxiv.org/abs/2403.06963v1) | 2024-03-12 | 把未学会第一步与推理误差累积拆开，有同任务的反向输出和 teacherless 对照；3 + 1 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 teacher-forced 局部线索与未来 token 监督](../../../../books/part-04-training-system/28-pretraining.md#future-token-辅助目标改变的是学习路径不只是标签数量) |
| [VideoMamba: State Space Model for Efficient Video Understanding](https://arxiv.org/abs/2403.06977v1) | 2024-03-12 | 明确视频时空 token 的扫描布局取舍，不能仅从线性状态成本得出理解效果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非因果的视频 encoder 和特定分类/检索比较 |
| [Learning with Noisy Foundation Models](https://arxiv.org/abs/2403.06869v1) | 2024-03-12 | 重要修订：与旧稿 [2309.17002v2](https://arxiv.org/abs/2309.17002v2) 同日，核心 ID/OOD 结论已出现；扩展稿验证新的骨干和合成噪声数据，不重复评分 | 深入完成 | 仅报告：仅保留对更多拟合条件的加固，不把旧结论改记为当日首发 |
| [Understanding the Multi-modal Prompts of the Pre-trained Vision-Language Model](https://arxiv.org/abs/2312.11570v2) | 2024-03-12 | 重要修订：v2 补图 2 缺失的起始 token 并重定样本条件；[原 v1](https://arxiv.org/abs/2312.11570v1)，不重复评分 | 深入完成 | 仅报告：订正原图读取口径，不转载全局 prompt 因果结论 |

## 4. 证据与知识整合

### [DeepSeek-VL: Towards Real-World Vision-Language Understanding](https://arxiv.org/abs/2403.05525v2)

[v2 §4.3 图 6–7](https://arxiv.org/html/2403.05525v2#S4.SS3) 对 [v1 §4.3](https://arxiv.org/html/2403.05525v1#S4.SS3) 的实际增量：原手工评估含 100 题，v2 在供人评使用的 99 个样本上另用 GPT-4V 作成对偏好判定，也让 GPT-4V 成为被比较答题者。图 7 反映这一裁判协议下与 Fuyu／CogVLM／InternLM-XComposer2 等的局部排序，不是新独立任务、不同评委一致性或真实人群偏好；图 8–10 的训练与 encoder 对照大体是 v1 的图 7–9 重编号。模型的双分辨率 encoder 与分阶段训练不作为当天的新机制，不搬 03-11 首发。

### [Unfamiliar Finetuning Examples Control How Language Models Hallucinate](https://arxiv.org/abs/2403.05612v1)

v1 §4.2 图 3 在改变不熟悉样本标签分布后，保留真标签分桶观察选择倾向，§5 TriviaQA 换用拒答标签；不熟悉输入的默认行为不是固定能力。§6.1–6.2 图 5–8 用同底座生成受熟悉度影响的奖励训练样本，比较标准与保守 reward model 的外推。长文真假判据、陌生度代理以及少作断言的行为需分开，不能把正确比例当作完整答案能力。

### [PipeRAG: Fast Retrieval-Augmented Generation via Algorithm-System Co-design](https://arxiv.org/abs/2403.05676v1)

v1 §3.2、图 3：默认同时使用 64-token 查询与切块；放松后，较早结束的等长窗口可先查库，返回文本左移以对齐未来块，初次检索仍用首块。检索间隔每次生成内固定，可与查询窗口分离；按当前生成窗口估计延迟再设 IVF 探测数并不保证按时。§4.1–4.4 在 582M Retro、3B 个 C4 索引块、ONNX/A100 40 GB 与 Xeon CPU Faiss IVF-PQ、Wiki/RealNews/C4 上，用 Retro、可变间隔 Retro+ 和无检索作不同对照。图 6 的最高 2.6× 是该 PPL–延迟前沿的局部比较，图 8 的同间隔比较另证重叠作用；不是问答事实、相同召回、并发尾延迟或服务 SLO。部署精度、并发和 SLO 未披露，不据此搬倍数。

Ch76 已补一段：把改变实际证据人口的 stale query 与相邻 TeleRAG 保持最终新查询的搬运优化分开；强调主题突变、证据与最新条件必须对齐、重叠不足时用同步路径。[正文](../../../../books/part-07-agent/76-rag.md#retrieval-可以预测未来需求但必须允许取消与过期) 与原 §3–4 已完成写后核对。

### [FLAP: Flow Adhering Planning with Constrained Decoding in LLMs](https://arxiv.org/abs/2403.05766v1)

v1 §2.2–2.4、§4 图 2、表 3、§5：将给定 flow 和 API 依赖映射到结构、步骤和 API 的合法扩展，遇到未闭步骤时用 lookahead 估计继续生成的质量。比较同任务的 prompting／greedy、若干消融与不同规模模型；优势出现在提供流程说明并以离线 plan 指标验收时。约束本身需维护与传入，生成合法不等于工具实际成功或任意动态流程都可迁移。

### [Algorithmic progress in language models](https://arxiv.org/abs/2403.05812v1)

v1 §2 方法与样本、§3.1 图 3、§3.2 表 1、§4.2：231 个历史模型、2012–2023、WikiText 与 Penn Treebank，以可比困惑度和训练 FLOP 估计拟合数据/参数/时间效应；首选模型的等效算力倍增时间中位 8.4 个月、95% CI 4.5–14.3 个月，不是算法实现的因果测速。表 1 的 Shapley 分配依赖拟合和配对；公开样本、tokenization、未披露训练细节及模型形态混杂。Ch7 已明确模型族、数据、训练定义与范围改变即须重新拟合；不将历史斜率当预测。

### [Optimizing LLM Queries in Relational Workloads](https://arxiv.org/abs/2403.05821v1)

v1 §3.2–3.3、§4.1、§6、§7 图 3/5/8：独立字段以统一模板把高重复字段移到前面，同前缀行相邻执行；全相同且任务允许复用输出时，exact dedup 减少整个调用，非精确复用留未来工作。作者在 PySpark＋自加 FIFO 驱逐的 vLLM、GCP L4、Llama 2-7B 的电影／商品批查询测试中，4.4× 是部分查询的组合相对无缓存，不能全归排序；不同查询有更早过滤、重复较少、输入后缀长等差异。排序、分布式 shuffle、内存和真正输出复用都付费。结构相同不证明 prompt 列换序等价；带语义顺序、采样或副作用时要独立检查。Ch56 已把可确定的结果复用与 KV 分账，并要求模板和身份约束；不写入某数据集启发式。

### [Diffusion Lens: Interpreting Text Encoders in Text-to-Image Pipelines](https://arxiv.org/abs/2403.05846v1)

v1 §2–5、图 1–3 与 Limitations：把中间层通过最终 layer norm 后交给同一冻结 decoder，以 Stable Diffusion 2.1／DeepFloyd IF 比较简单与复合概念、常见与罕见概念的出图层位。只说明该 reader 在选定样本上能读到哪些关系；晚层更好不证明早层没有编码，也不证明剪掉早层/晚层无损。生成、种子和自动判读都是 probe 成本。

### [DeepVM: Integrating Spot and On-Demand VMs for Cost-Efficient Deep Learning Clusters in the Cloud](https://arxiv.org/abs/2403.05861v1)

v1 §III 图 3、表 V 与 §V 图 5–7：常驻节点保存分片与承接重启，中断 GPU worker 不持有唯一恢复状态；多 worker 同写至一台 CPU 会饱和，作者在 32 台 g4dn.xlarge、调整常驻 CPU 数的对照中观察到从低节点数增加的收益趋缓。训练速度拟合主要用 ResNet 等视觉任务，AWS 日时段与预占统计是局部样本；文中小集群近似误差可较大。它检验的是 checkpoint 分片放置与恢复费用，不是 LLM checkpoint 可在相同吞吐或风险下迁移。

### [Calibrating Large Language Models Using Their Generations Only](https://arxiv.org/abs/2403.05973v1)

v1 §3.2–3.3、图 2、§4.1–4.2 表 2–3：聚类是基于问题的 embedding，不是从单个回答直接得到真置信；按同簇经验正确率构造监督，随后外置模型只读输入和生成，且比较 binary targets 与 verbalized confidence。Vicuna v1.5／GPT-3.5 上的 TriviaQA、CoQA 对照支持某些 calibration 工作点，不证明开放域逐条为真。开发期仍要收集回答和正确性标签，目标版本、prompt 或人群变了须重校准。

### [FrameQuant: Flexible Low-Bit Quantization for Transformers](https://arxiv.org/abs/2403.06082v1)

v1 §3.1–3.2、§4.1、§4.3–4.4 表 3–4、§5：线性层在紧 fusion frame 中变换并量化，以冗余系数/可选恢复换抗噪性；r=1 与 r=1.1 不能都称净 2 位。ImageNet 多规模 ViT、WikiText2 的 Llama2/OPT 对照表明部分 2/2.2-bit 配置改善既有量化基线，不等同 FP 质量。求值要经过相关变换，scale 元数据和编码成本不能省；披露不证明低位专用 kernel 的实测在线净加速。

### [RESTORE: Towards Feature Shift for Vision-Language Prompt Learning](https://arxiv.org/abs/2403.06136v1)

v1 §3.3–3.5 图 3 与 §4 表 1、5：从冻结 CLIP 锚点看视觉和文字的层内 shift，约束差额以免某一模态独走；两个漂移的范数相近仍可能共同远离先验，另在两路加可调轻量残差 adapter。表 1 使用同 10 epoch 比较 frozen-backbone prompt 基线；表 5 的正则系数加强时 base 可退、novel 可进，说明原对齐与适配需分验。配方不能认证任意开放域都保住原语义。

### [A Comprehensive Overhaul of Multimodal Assistant with Small Language Models](https://arxiv.org/abs/2403.06199v1)

v1 §4.1–4.3 图 4–5：小规模语言模型的多模态配方中，固定其他训练口径、比较 CLIP 视觉输入分辨率，224/336 的排序随任务变，高分辨率对细字 OCR 较有帮助；冻结语言侧与更新它、全量调整与 LoRA 也要分开测。不同视觉／语言 backbone 自带预训练语料，模型之间的总体榜分不能唯一归因于参数量或分辨率；保留这些具体配置与证据，不外推通用视觉 token 预算和服务净速。

### [TRAD: Enhancing LLM Agents with Step-Wise Thought Retrieval and Aligned Decision](https://arxiv.org/abs/2403.06221v1)

v1 §3.1–3.3、§4.1–4.4、§6.1：先以当前中间 thought 匹配演示中的一步，再附一定数量的邻步；相较整轨迹检索减少不相干上下文，但 thought 错误会把后续决策带向错误示例。在 ALFWorld 与 Mind2Web 比较有无检索，Mind2Web 消融用 GPT-3.5-turbo、3 条 ICL 例，不能把作者另报的部署片段当公开同口径运行数据。检索、增强步长度、额外生成和失败动作都需评估。

### [Editing Conceptual Knowledge for Large Language Models](https://arxiv.org/abs/2403.06259v1)

v1 §3.2、§5.1–5.3 表 1／图 3–4：区分定义 edit reliability、作用域内实例、邻居和生成一致性；FT、ROME、MEMIT 等在受测 GPT2-XL／LLaMA2-7B-Chat 可出现定义强而关联或自由生成弱。提示与样本由 ontology/辅助模型构成，生成一致性含 GPT-4 相对评价。需将原任务及关联实例作为独立回归，不能以表内 definition 分数替生产知识编辑认证。

### [Unpacking Tokenization: Evaluating Text Compression and its Correlation with Model Performance](https://arxiv.org/abs/2403.06265v1)

v1 §3、§4、§5 表 1–4、§8：同类 BPE 以不同训练文档量得到从字粒度到完整词表的不同压缩工作点，用小到大模型与生成／分类任务分别求相关，土耳其仅重跑部分条件。生成和更小模型的趋势更强；字表覆盖、UNK、分解及每样本 loss 项也随 tokenizer 改变，不是纯压缩因果效应或总体吞吐实测。

### [FastVideoEdit: Leveraging Consistency Models for Efficient Text-to-Video Editing](https://arxiv.org/abs/2403.06269v1)

v1 §4.1–4.5 图 2、§5 表 1–2、§6 限制：以源、待编辑与辅助分支共用一致性去噪步，背景在选定区域以源 latent 替换，无须单独对源视频完整 DDIM inversion。表 1 同列编辑质量代理与耗时，表 2 分开观察替换/注意力等组件；仍有来源编码、三路执行、TokenFlow 和逐视频参数选择，不能把局部提前停止写成实时时限或在所有动作/视角下一致。

### [From Instructions to Constraints: Language Model Alignment with Automatic Constraint Verification](https://arxiv.org/abs/2403.06326v1)

v1 §2.1–2.5、§3.2–3.4 与 Limitations：对候选回复用可实现的 verifier 计算约束满足率，自动形成偏好排位再训练；比较输入速查、输入－输出关系与多答关系等限制，以及部分任务的 warmup。比较的是核定的约束和指定输出评价，限制抽取、验证器覆盖、采样和有标签启动均有成本，不能把局部迁移当任意开放指令可验证。

### [What Makes Quantization for Large Language Models Hard? An Empirical Study from the Lens of Perturbation](https://arxiv.org/abs/2403.06408v1)

v1 §Preliminaries、§Looking into… 图 4–6、§Improving… 表 1–3：同方差的人工扰动控制了大小但改变噪声位置和形状；权重／激活中极少数削顶会在受测模型导致不同程度退化，故非均匀变换向小值分配更密的 bins。BLOOM 与 LLaMA 的敏感性不相同，WikiText2/C4 的表 1 PPL 只取各前 2000 样本。实验支持质量取舍而非 native W4A8 核吞吐、延迟或业务 SLO。

### [QuantTune: Optimizing Model Quantization with Adaptive Outlier-Driven Fine Tuning](https://arxiv.org/abs/2403.06497v1)

v1 §3 图 3、§4.1、§5 表 1/3/4：把削顶导致的 saturation 与离散间距造成的 precision loss 分开；训练期 observer 以激活绝对峰与中位数的归一差额抑制极端值，推理仍走均匀量化。ViT／DeiT／Swin、BERT/GLUE 与 OPT/LAMBADA 是不同人群，局部约 65% 的误差拆分不能当全模型常数；多一次微调和下游回归也不能从部署成本账里消失。

### [An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models](https://arxiv.org/abs/2403.06764v1)

v1 §3、§4 图 5、§5 表 1–5：用浅层注意力排视觉 token 重要性，后层丢低分位置，节省 self-attention 之外的 FFN；不等于低分 token 在任何 query 中无用。K=2/R=50% 的约 45% 是理论 FLOP 变化；表 2 实际计时另用 K=0/R=50%，单 A40、A-OKVQA 只输出一个选项，不能当长输出/KV 总量、批处理与在线收益，精度/并发 SLO 未给。表 5 用训练时池化降低视觉分辨率及浅层去除方式做区分，OCR 工作点对剪枝层与比例仍敏感。Ch23 已明确先读图再剪、低显著性仍可能承载稀有内容，以及质量/KV/真实执行成本分账。

### [Multistep Consistency Models](https://arxiv.org/abs/2403.06807v1)

v1 §3.1–3.2、§5.1–5.2 表 1–3：整条去噪积分分段，只学习跳到本段端点，端点的非退化目标约束常数坍缩；单段和细分极限对应不同估计对象，aDDIM 的调幅是启发式。ImageNet 64/128、预训练扩散权重初始化、作者 200k steps/2048 batch 的受限对照显示从一步到少数步明显改善 FID；不同 sampler 或 CFG 不得直接拼数字，20B 文生图是定性样本对照。保留已验多步 solver，并把 teacher 训练与所有 NFE 分账。

### [The pitfalls of next-token prediction](https://arxiv.org/abs/2403.06963v1)

v1 §2–5、图 1–3 与附录表 1–4：path-star 合成图中，真实前驱一旦给定，后续一跳容易拟合，但第一个分岔必须利用尚未输出的目标方向。Transformer 和 Mamba 的标准训练在首分岔约为 1/d，不是已学到正确单步后才暴露偏差。反向输出使任务目标次序变容易；teacherless 在只见输入与占位符时预测整弧，是不同训练目标，不等部署 speculative decoding。小图分布、有监督路径与表征假设限定结果，不能推广到通用自然语言。Ch28 已分别说明表达、局部 shortcut、辅助未来监督和推理成本的关系。

### [VideoMamba: State Space Model for Efficient Video Understanding](https://arxiv.org/abs/2403.06977v1)

v1 §3.2 图 3–4、§4.1–4.4 图 1、表 3–7：视频 patch 可按空间或时间顺序交给双向 SSM；主要比较下空间优先更好，较大模型还需蒸馏且 Base 不纳主配置。短动作、超长视频与视频–语言任务不混分，A100 80G 的图像分辨率/Mamba–TimeSformer 测量不证明多用户长视频 SLO 或 causal streaming；输入分辨率、扫描与预训练配套均有代价。

### [Learning with Noisy Foundation Models](https://arxiv.org/abs/2403.06869v1)

比较同窗 Replacement [2309.17002v2](https://arxiv.org/html/2309.17002v2) §2–4 与扩展稿 §IV–VI 图 2–7：前稿已有 ResNet-50、ImageNet/YFCC 及同域／跨域和奇异谱正则化；扩展在 CC12M、ViT-B/16、FS 与 CLIP 条件中复核，不把概念或 NMTune 作为新首发。局部合成噪声条件下 ID 和 OOD 可能方向不同，不能从人工噪声推所有现实标注质量，也不能把漂移代理当因果机制。

### [Understanding the Multi-modal Prompts of the Pre-trained Vision-Language Model](https://arxiv.org/abs/2312.11570v2)

本窗 Replacement 的 v2 [版本说明](https://arxiv.org/abs/2312.11570v2) 与 §3 图 2–3 可核：OxfordPet 文字图应包含 tSOS；样本改为 zero-shot CLIP 错、独立 prompt CLIP 对的子集。子集适合解释一类错误纠正，不代表所有样本或 token 效用；补图后不是新算法。后续 v3 [admin note](https://arxiv.org/abs/2312.11570v3) 增加与他文重叠提示，不回填为当窗的新统计或独立证据；本报告只保留订正身份和限制，不使用机制或图数值入 Books。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 用户暂停的腾讯混元来源及不可分同源材料、指定 OpenReview 条目 `FDruZlKWUb` 及等价材料：只有用户明确恢复相应授权时才定点重开；不使用其他入口替查。
- 本窗隔离：`SRC-MOONSHOT`、`SRC-ZAI`、`SRC-BAIDU-ERNIE`、`SRC-MINIMAX` 当前入口没有可读的 2024-03-12 原始定日技术列表；`SRC-DEEPSEEK` 早期具名作者仓日级接口受限；`SRC-BYTEDANCE-SEED` 英文 API 返回条目少于总计。具名入口、已试替代与差额见[来源记录](../_sources/daily-20240313/DISCOVERY.md)。出现目标日作者技术帖、作者仓的真实 release 事件或同日官方目录快照只重开对应来源/材料，不把不可见部分计为零或证明无遗漏。
- 本窗隔离：[MEND](https://arxiv.org/abs/2403.06914v1)、[ICEE](https://arxiv.org/abs/2403.06826v1) 有具体设计线索，也各有 [ICLR 会议原件](https://iclr.cc/Downloads/2024)；[MEND 根帖](https://openreview.net/forum?id=2Y5kBPtU0o)／[ICEE 根帖](https://openreview.net/forum?id=uIKZSStON3) 公开时间未从当前可读入口核定，不能以接收年份断言更早/当窗。取得带公开日期的根帖、作者首次正文或同日期可复查的正式记录后，各定点复核首公开与是否存在当窗实质新增；在此之前不进入候选、Books 或此日覆盖断言。
- 窗外线索：Claude 3 Haiku、SIMA 的作者日标为 03-13，归其后续相应自然日的检查；本窗不采纳，也不调整既有候选归属。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对完整原榜的主题查找和停止范围、最终 25 个家族的日期、准入、证据与处置。分层复查早稿、普通领域排除和版本纠错，DeepSeek-VL 只保留 v2 的新增成对评估，不重计首发；MEND、ICEE 尚不可定日，仍在 §5。PipeRAG 的 Ch76 写入由非写入者 `mar13` 对照 §3–4、相邻 TeleRAG 路径及唯一标识后通过。未运行实现或复现实验。V3 单份与修改范围内空白检查通过。
