# Daily Research — 2023-06-03

**规范：** V3
**窗口：** 2023-06-02 ～ 2023-06-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:33:00+08:00

## 1. 结论

恢复的 arXiv 宽公告含 817 个唯一 ID（New 450、Cross 68、Replace 299），不是逐项审阅分母。12 个具名 New/Cross 线索有 11 个入选，TOTO 的主要基准和数据消融均见 2022 年先行材料，不重复计入。后批 Replace 独立抽查恢复 #629 的蒸馏结论修订。本次验收范围为 38 个候选家族，其中 15 个重要修订；不包括 §5 中两笔仅保留题录和原日期的历史记录。

Ch49 的 AWQ 整合已独立核查；SnapFusion、Würstchen 的长期判断已有 Ch24 实际正文承载。StableRep 的同提示跨图弱正例已融入 Ch27，写后复核通过。Google REVEAL 博文复述 2022 原稿；Meta Hiera 论文与初版 artifact 是同一材料家族的两个事件。其余来源边界和复核依赖见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实取 1,459 条并检查北京时间 05-30～06-05；PRM 已按 06-01 窗去重，资助公告不含研究贡献。官方域主题补检无额外原件。 | 受阻 | 需同期 Research 日期索引才能补证 RSS 覆盖的边界。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 定点定位邻窗公告；官方域主题补检未定位 06-02 技术原件。 | 受阻 | 当期目录/索引未恢复，不报零命中。 |
| SRC-GOOGLE-AI | [旧博客 Atom](../_sources/daily-20230603/GOOGLE_RESEARCH_BLOG_ATOM_20230602.xml.gz) 当窗 1 条，REVEAL 去重；Pubs/DeepMind 按生成、语言后训练和多模态检索查漏，RLEF、SQL-PaLM 与 StyleDrop 的官方索引不新增家族。 | 受阻 | 仍缺可按同期日期检索的 Pubs/DeepMind 发布记录；不影响已定位家族。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 定点核 Hiera，[原生 release API](https://api.github.com/repos/facebookresearch/hiera/releases/tags/v0.1.0) 确认初版落窗，同家族不重计。 | 受阻 | 已闭具名事件；同期 FAIR Research 日期目录仍未恢复。 |
| SRC-QWEN | [通义首发公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 是 04-11，现行 Qwen Blog 和原仓不提供 06-02 技术正文。 | 受阻 | 要当期技术发布目录，不能把开源较晚当成不适用。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与作者 Coder、LLM 索引校验，后来的模型记录不落窗。 | 受阻 | 需当期发布索引或官方历史起点证据。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)现行目录从 2024 年开始，结合 Moonshot 官网查早期技术发布。 | 受阻 | 需同期页面或明确覆盖目标窗口的官方时序。 |
| SRC-TENCENT-HUNYUAN | 保留前次 [Research](https://hunyuan.tencent.com/research) 页面壳记录；本次依指令不恢复。 | 受阻 | 只有解除暂停且可访问同期“全部”索引才重开，不视为零命中。 |
| SRC-ZAI | 现行 [Research](https://www.zhipuai.cn/zh/research) 与 ChatGLM-6B 原仓；当窗默认历史 API 空，06-25 升级在窗外。 | 受阻 | 当期 Research 技术索引缺失，原仓提交不等机构发布覆盖。 |
| SRC-BYTEDANCE-SEED | [原生 API 两页及博客响应](../_sources/daily-20230603/RESUME.md#机构复点) 限 2023、US locale，论文 10+1 后无后页，博客 0 后无后页。 | 已检查 | 仅现行回填索引的实际范围，无 06-02 目录字段；不能证明未入目录实体不存在。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与官方 ERNIE 时间线；当窗默认历史提交为空，3.5 内测在 5 月。 | 受阻 | 当期技术发布目录或带日期原件仍缺。 |
| SRC-XIAOMI-MIMO | [小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 与作者仓定位该项目 2025-04 才推出。 | 不适用 | 无；仅指注册的 MiMo 项目。 |
| SRC-MINIMAX | 复点 [英](https://www.minimax.io/blog)/[中文技术博客](https://www.minimaxi.com/blog)；[机构披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=347) 的 Abab 备案落在 08-31，不能代替 06-02 技术公开日期。 | 受阻 | 需同窗官方模型、研究或服务技术发布目录。 |
| SRC-ARXIV | [公告回放](https://web.archive.org/web/20230602013024id_/https://arxiv.org/list/cs/new) 1–817/817；[具名 Replace 筛选及停止点](../_sources/daily-20230603/RESUME.md#本轮余项与停止点)连同此前 New/Cross 和主题检查已落盘。 | 已检查 | 指登记主题和具名队列，不声称全部 Replace 逐篇审阅；整日独立复核见 §6。 |
| SRC-OPENREVIEW | 按需核 TOTO 的 [DistShift 2022 作者稿](https://openreview.net/pdf?id=VMspd1RnI_0#page=1)与 [Deep RL 2022 Workshop 作者稿](https://openreview.net/pdf?id=eqrVnNgkYWZ#page=8)：依次核对 2023 v1 的基线表和数据消融表。 | 已检查 | 两份早稿已证明所提新意重复，不需用会期或 DOI 登记日倒推正文发布时间。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/html/2306.00978v1) | 2023-06-02 | 用输入活跃度分配权重通道的相对量化精度，保留规则分组与可消费布局。2 + 3 + 3 = 8 | 深入完成 | 整合 `INFER-TENSORRT-LLM` [Ch49 校准人口与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)。 |
| [SnapFusion: Text-to-Image Diffusion Model on Mobile Devices within Two Seconds](https://arxiv.org/html/2306.00980v1) | 2023-06-02 | 在低算力推理中把去噪次数、单步网络和末端解码作为可单独调优和计时的成本。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 成本分账](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。 |
| [Würstchen: Efficient Pretraining of Text-to-Image Models](https://arxiv.org/html/2306.00637v1) | 2023-06-02 | 将文本条件主生成与高分辨率恢复拆为不同潜空间，把一部分计算移至后段重建。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 生成式重建与预算 Gate](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#pixel-diffusion-decoder-需要独立的重建与预算-gate)。 |
| [Exposing Attention Glitches with Flip-Flop Language Modeling](https://arxiv.org/html/2306.00946v1) | 2023-06-02 | 控制对最后一次写入的读取和干扰密度，将平均拟合与稀疏、密集外推错误分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控合成任务能分离评价条件，错误机制尚未在自然语言模型中确证。 |
| [PreQuant: A Task-agnostic Quantization Approach for Pre-trained Language Models](https://arxiv.org/pdf/2306.00014v1) | 2023-06-02 | 将共用预训练模型量化与任务侧高精度局部纠偏分开，限制每个任务重新制备的范围。2 + 2 + 2 = 6 | 标准完成 | 仅报告：原对照是编码器任务和参数数量，低位训练/推理成本仍需独立实测。 |
| [Toward Understanding Why Adam Converges Faster Than SGD for Transformers](https://arxiv.org/html/2306.00204v1) | 2023-06-02 | 固定方向长度后量局部曲率，并检验逐坐标裁剪如何改变方向与优化进程。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留局部曲率解释及其受测设置。 |
| [Transformers learn to implement preconditioned gradient descent for in-context learning](https://arxiv.org/html/2306.00297v1) | 2023-06-02 | 在线性回归任务族上说明预训练目标最优解如何对样本分布和样本量做预条件。2 + 1 + 3 = 6 | 标准完成 | 仅报告：结果限线性注意力、特定参数与任务分布，不能推及真实语言上下文。 |
| [FlexRound: Learnable Rounding based on Element-wise Division for Post-Training Quantization](https://arxiv.org/html/2306.00317v1) | 2023-06-02 | 让离线每权重除数调整舍入而共用最终网格，分开校准自由度和产物格式。2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验证明确切方案的任务质量，未给相同硬件的运行性能对照。 |
| [Make Your Pre-trained Model Reversible: From Parameter to Memory Efficient Fine-Tuning](https://arxiv.org/pdf/2306.00477v1) | 2023-06-02 | 将参数高效适配设计为可逆结构，用训练重算减少激活保留，并保留接近基座的初始化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测激活收益伴随数值精度、重算和任务质量条件。 |
| [StyleDrop: Text-to-Image Generation in Any Style](https://arxiv.org/html/2306.00983v1) | 2023-06-02 | 以不同内容的合成样本反复训练风格适配器，分开风格保持和参考内容泄漏。2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照限 Muse 的风格适配、评审与任务，风格相似度存在混杂。 |
| [StableRep: Synthetic Images from Text-to-Image Models Make Strong Visual Representation Learners](https://arxiv.org/pdf/2306.00984v1) | 2023-06-02 | 用同一提示的多张合成图建立跨图正样本，并验证生成指导强度和下游特征质量的关系。2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 同生成条件的跨图弱正例](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)，写后通过 |
| [Hiera: A Hierarchical Vision Transformer without the Bells-and-Whistles](https://arxiv.org/html/2306.00989v1) | 2023-06-02 | 使 MAE 保留单元同时成为局部注意力单元，逐项去掉需要填充和重叠的数据流。2 + 2 + 2 = 6 | 标准完成 | 仅报告：效率、准确率与掩码机制绑定该视觉预训练及实现。 |
| [Diffusion Policy v4](https://arxiv.org/html/2303.04137v4) | 2023-06-02 | 重要修订，不重复评分。robomimic 实际环境初始条件从一般描述的 50 个收窄到 22 个。 | 深入完成 | 仅报告：修订影响原评测的样本分母，方法与表格未改。 |
| [Emergent and Predictable Memorization in Large Language Models v2](https://arxiv.org/html/2304.11158v2) | 2023-06-02 | 重要修订，不重复评分。分析代码错误曾大幅高估早期 checkpoint 对最终模型记忆样本的召回。 | 深入完成 | 仅报告：纠正特定 Pythia 实验的风险解读，未定位依赖旧数值的 Books 正文。 |
| [Factually Consistent Summarization via Reinforcement Learning with Textual Entailment Feedback](https://arxiv.org/html/2306.00186v1) | 2023-06-02 | 用相对于来源的蕴含信号作为后训练奖励，并比较参考策略约束下的属性变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：事实性结果是受测来源归因，不转成开放问答真实性保证。 |
| [Addressing Negative Transfer in Diffusion Models](https://arxiv.org/html/2306.00354v1) | 2023-06-02 | 以连续噪声时步分簇降低多任务训练需要分别计量的任务数。2 + 1 + 2 = 5 | 标准完成 | 仅报告：结果不足以建立通用的噪声级拆分或等时间优势。 |
| [Adapting Pre-trained Language Models to Vision-Language Tasks via Dynamic Visual Prompting](https://arxiv.org/html/2306.00409v1) | 2023-06-02 | 分离图像 token 压缩和任务所选的注入层，改变视觉条件读取成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：效用受 BERT/T5、任务和搜索范围约束。 |
| [End-to-end Knowledge Retrieval with Multi-modal Queries](https://arxiv.org/html/2306.00424v1) | 2023-06-02 | 独立建模图文查询到知识索引的接口，而非把图像先交给 caption 通道。2 + 2 + 2 = 6 | 标准完成 | 仅报告：适用性随语料和指标变化，未核验生成链成本与答案质量。 |
| [ReFACT: Updating Text-to-Image Models by Editing the Text Encoder](https://arxiv.org/html/2306.00738v1) | 2023-06-02 | 在独立文本编码器上改变局部生成语义，分别检验改写泛化与非目标退步。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模型和有限代理评价，不采用无副作用的知识编辑结论。 |
| [SQL-PaLM: Improved Large Language Model Adaptation for Text-to-SQL](https://arxiv.org/html/2306.00739v1) | 2023-06-02 | 在受限 SQL 环境用执行信号过滤、按结果而非文本聚合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：执行通过和输出相同不等价于任意数据库上的逻辑正确；不引入后续版结果。 |
| [UniDiff: Advancing Vision-Language Models with Generative and Discriminative Learning](https://arxiv.org/html/2306.00813v1) | 2023-06-02 | 加入判别和生成视觉表示间的互相约束，并以去除约束的对照核效果。2 + 1 + 2 = 5 | 标准完成 | 仅报告：三组窄域适配与单域消融，不支持普遍生成/判别互益。 |
| [OpenPI-C: A Better Benchmark and Stronger Baseline for Open-Vocabulary State Tracking](https://arxiv.org/html/2306.00887v1) | 2023-06-02 | 修正重复预测的评价偏差，再区分显式实体与可更新状态对读出的影响。2 + 1 + 2 = 5 | 标准完成 | 仅报告：文字标注状态不等环境观测，组合也未稳定优于单分支。 |
| [Minding Language Models' (Lack of) Theory of Mind: A Plug-and-Play Multi-Character Belief Tracker](https://arxiv.org/html/2306.00924v1) | 2023-06-02 | 将同一叙述对不同角色的可观察范围显式状态化，同时检验模板变体。2 + 1 + 2 = 5 | 标准完成 | 仅报告：限模板化阅读理解，未核真实多 Agent 的状态可靠性。 |
| [Speech Self-Supervised Representation Benchmarking: Are We Doing it Right?](https://arxiv.org/html/2306.00452v1) | 2023-06-02 | 固定 encoder 改下游探针，显示相对排序可能是探针和任务的联合产物。3 + 1 + 2 = 6 | 标准完成 | 仅报告：仅比较冻结语音表示与有限适配头，不外推任意基座或训练预算。 |
| [Birth of a Transformer: A Memory Viewpoint](https://arxiv.org/html/2306.00802v1) | 2023-06-02 | 用已知合成任务拆出全局统计记忆与上下文临时记忆的学习先后及机制。2 + 1 + 3 = 6 | 标准完成 | 仅报告：简化双层干预与理论条件不认证自然语言模型同样学习。 |
| [Arithmetic Sampling: Parallel Diverse Decoding for Large Language Models v2](https://arxiv.org/html/2210.15458v2) | 2023-06-02 | 重要修订：新增部署约束分析，分别处理每步跨 beam 同步与跨设备独立样本的放置边界。不重复评分 | 深入完成 | 仅报告：新的成本分析不等实测新硬件或净服务收益。 |
| [Grounding Language Models to Images for Multimodal Inputs and Outputs v3](https://arxiv.org/html/2301.13823v3) | 2023-06-02 | 重要修订：更正上游语言模型的张量宽度，区分其与检索投影维度。不重复评分 | 深入完成 | 仅报告：特定模型配置修正，不是新表示或训练效果。 |
| [Oscillation-free Quantization for Low-bit Vision Transformers v2](https://arxiv.org/html/2302.02210v2) | 2023-06-02 | 重要修订：补 Swin-T，给原低位 QAT 干预增加另一视觉架构的对照。不重复评分 | 深入完成 | 仅报告：支持指定训练条件下的分类质量，不等内核或部署性能。 |
| [Improved Techniques for Maximum Likelihood Estimation for Diffusion ODEs v2](https://arxiv.org/html/2305.03935v2) | 2023-06-02 | 重要修订：区分同名 ImageNet-32 的生成口径并报告旧版 likelihood，改变可比结论。不重复评分 | 深入完成 | 仅报告：保留受测数据和计算量的比较边界，不抽成普遍最优目标。 |
| [An Empirical Study of End-to-End Video-Language Transformers with Masked Visual Modeling v5](https://arxiv.org/html/2209.01540v5) | 2023-06-02 | 重要修订：更正掩码监督目标在检索评价中的相对基线差额。不重复评分 | 深入完成 | 仅报告：修复这张表的效应量，机制、绝对结果和排名未改变。 |
| [Temporally Consistent Transformers for Video Generation v2](https://arxiv.org/html/2210.02396v2) | 2023-06-02 | 重要修订：补充重建与生成分开的压缩对照，展示更低 FVD 伴逐帧保真下降。不重复评分 | 深入完成 | 仅报告：受测模型的分辨率/指标选择，不采普遍压缩率或时序一致性保证。 |
| [Pattern Attention Transformer with Doughnut Kernel v4](https://arxiv.org/html/2211.16961v4) | 2023-06-02 | 重要修订：补同层数及基础通道的 Swin 对照，减少原架构深度比较的混杂。不重复评分 | 深入完成 | 仅报告：附加的是分类准确率对照，不支持同预算、同参数或部署吞吐结论。 |
| [DISCO: Distilling Counterfactuals with Large Language Models v2](https://arxiv.org/html/2212.10534v2) | 2023-06-02 | 重要修订：加入 HANS 可看到反事实增强依赖原数据来源，平均收益可掩盖反退。不重复评分 | 深入完成 | 仅报告：所测 NLI 数据和分类器上的受限反证，不批准普遍增强配方。 |
| [Large Language Models Are State-of-the-Art Evaluators of Translation Quality v2](https://arxiv.org/html/2302.14520v2) | 2023-06-02 | 重要修订：新增 evaluator 版本与协议暴露系统判断、句级评分和无效响应是不同问题。不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66 逐例判分与系统排序分验](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)。 |
| [Instruct-NeRF2NeRF: Editing 3D Scenes with Instructions v2](https://arxiv.org/html/2303.12789v2) | 2023-06-02 | 重要修订：把单视图编辑失效和跨视图合并失效落到新增/删除物体的具体边界。不重复评分 | 深入完成 | 仅报告：作者直接披露的定性限制，不用示例给任意场景的几何保持定量背书。 |
| [Rethinking Local Perception in Lightweight Vision Transformer v5](https://arxiv.org/html/2303.17803v5) | 2023-06-02 | 重要修订：在 CPU 时延之外增加 GPU 吞吐与峰值内存，改变轻量模型的比较维度。不重复评分 | 深入完成 | 仅报告：小型 ImageNet 模型在指定 batch 和设备上的代价，不推至 LLM serving。 |
| [Goal-Conditioned Imitation Learning using Score-based Diffusion Policies v2](https://arxiv.org/html/2304.02532v2) | 2023-06-02 | 重要修订：改评测种子分母并补同去噪步数的日程与噪声对照，约束少步结论。不重复评分 | 深入完成 | 仅报告：只覆盖本版模拟器与动作任务，不支持实机 deadline 或通用日程。 |
| [Teaching Small Language Models to Reason v3](https://arxiv.org/html/2212.08410v3#S5.T1) | 2023-06-02 | 重要修订：MAWPS 的蒸馏训练数与学生、教师相对结论改变，不重复评分 | 深入完成 | 仅报告：特定模型和数据行勘误，不建立一般的蒸馏规模规律 |

## 4. 证据与知识整合

11 个追加 v1 的机制、对照、反侧及各自的精确正文位置集中在[具名 New 和 Cross 证据表](../_sources/daily-20230603/RESUME.md#具名-new-和-cross)；未核实现或复现实验，不把出版社的后续版本或机构索引当成本次证据。

### [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/html/2306.00978v1)

New #443。v1 §2.2 按输入通道搜索互逆缩放，先用通道尺度扩大重要权重再做统一分组量化，配对缩放作用于激活。激活均值提供主要信号，v1 式 (2) 同时允许权重幅值指标，表 2 单加权重信号的增益有限。表 3 的 LLaMA-7B、INT4 g128 下，AWQ 的 MMLU 5-shot 为 37.71%，RTN 为 37.37%，带重排 GPTQ-R 为 36.72%。同表的常识 QA 平均则是 GPTQ-R 67.05%，高于 AWQ 的 66.62%。§3.3 Fig. 6(a) 的单张 A100 80 GB 端到端 1.45× 对比的是 AWQ INT4 与当时官方 GPTQ INT3 内核，不能从中归因同位宽算法速度。Fig. 6(b) 定点改变尺度和零点读址，说明该 CUDA 内核的间接寻址成本，线上 batch、并发和 SLO 不沿用。Ch49 原有校准人口与输出目标的划分，本次在该处补入影响分辨率分配的互逆缩放及对应执行条件。[作者仓历史](https://github.com/mit-han-lab/llm-awq)标出 2023 年 7 月 TinyChat 发布，[MLSys 2024 正文](https://proceedings.mlsys.org/paper_files/paper/2024/hash/42a452cbafa9dd64e9ba4aa95cc1ef21-Abstract-Conference.html)的端侧框架与速度属于后续证据。

### [SnapFusion: Text-to-Image Diffusion Model on Mobile Devices within Two Seconds](https://arxiv.org/html/2306.00980v1)

New #445。v1 §§2–3 测出 UNet 单步瓶颈，再沿实际设备时延替换冗余块。较小的图像解码器使用教师生成成对训练样本。§4.2 对条件与无条件预测组合后的指导轨迹增加蒸馏目标。§2.2 表 1 在 iPhone 14 Pro、512×512 图片设置中分列 8 ms 文本编码、1,840 ms 的 8 次潜空间去噪和 116 ms 解码，三项相加为 1,964 ms。该和数是披露组件总计，冷启动、宿主集成、并发及完整应用开销未披露。§5 在 MS-COCO 上的 8 步对照限作者的采样与质量协议。附录的 A100 40 GB TensorRT 单精度结果另有运行配置，不能用来补手机端精度或测速细节。

Ch24 已明写编码、生成、修正、解码与实际关键路径分账，以及独立 decoder 的优化、最终质量和失效回退。现有论点见[书稿比较](../_sources/daily-20230603/RESUME.md#books-实际比较与交接)，不为历史示例重复落段。

### [Würstchen: Efficient Pretraining of Text-to-Image Models](https://arxiv.org/html/2306.00637v1)

New #291。v1 §3 与 Fig. 2–3 让 Stage C 在 16×12×12 的连续表示上做文本条件生成，Stage B 以该表示和文本为条件在较大 VQ latent 上迭代重建，Stage A 恢复图像。§4 在 512×512 的 COCO-30k 报告 FID 11.32，作者复测 SD 1.4 得 8.27。表 1 的 9,200 个 A100 GPU 小时明确只对应 Stage C，150,000 来自 SD 1.4 model card，训练范围、数据、预算和生成质量没有配平。Stage C 的 60 步之外还需 Stage B 8 步和像素解码。Fig. 7 显示 Stage B 在未见分辨率上出现重复图案，解释了高压缩方案为何仍须独立验收重建与实际生成总成本。

Ch24 已承接低维上游状态提案、高分辨率生成式重建和完整流程成本分别验收的原则。此稿的 Stage B 生成中间 latent，不等于 Ch24 例子的像素 decoder；具体历史架构和实证留在日报。

### [Exposing Attention Glitches with Flip-Flop Language Modeling](https://arxiv.org/html/2306.00946v1)

New #426。v1 §3 用写入、读出和忽略指令构造可验证序列，正确输出取最近写入。§§4–5 分开考察更稀和更密的分布外测试。Fig. 4 汇总 10,625 个 Transformer 模型在合成任务上的结果，测试不同位置编码、dropout 和注意力正则，部分改善在两种分布间存在取舍。除把外推数据直接用于训练的不同设置外，作者所测方案仍留错误长尾。小型注意力模型和合成序列可以支持这一诊断，但没有排除真实语言幻觉的其他机制。

### [PreQuant: A Task-agnostic Quantization Approach for Pre-trained Language Models](https://arxiv.org/pdf/2306.00014v1)

New #12。v1 §4 先量化未适配的预训练基座，再冻结多数权重，只为任务学习异常权重所在维度及所选激活尺度等少量参数。§5.1 的 4-bit 指权重，激活与 embedding 用 8-bit。表 1 开发集的 RoBERTa-Large 中，4-bit PreQuant 为 1.47M 可训练参数、GLUE 平均 87.6，同表 4-bit 权重 QAT 为 302M、87.9。参数不计 embedding。该结果说明复用量化基座可以改变多任务产物制备成本，参数数量不能替代训练显存和同硬件完整延迟。

### [Toward Understanding Why Adam Converges Faster Than SGD for Transformers](https://arxiv.org/html/2306.00204v1)

New #88。v1 §§2–4 在同一点用给定优化器更新方向的归一化二次型诊断曲率，区分方向本身与步长。机器翻译的表 1 中 SGD 为 8.674583，裁剪较大 10% 梯度坐标后为 0.527104，Adam 为 0.252707。图 6 的训练曲线在机器翻译和自回归任务上给出对照。自适应方案只将裁剪值用于分子一阶矩，分母仍读取原梯度。局部 Hessian 读数和受测收敛曲线不能证明一个机制解释所有优化器或模型。

### [Transformers learn to implement preconditioned gradient descent for in-context learning](https://arxiv.org/html/2306.00297v1)

New #137。v1 §4 定理 1 的单层线性注意力、Gaussian 回归样本和参数化条件下，有全局最小值实现一步预条件梯度更新。高样本量时正的预条件因子近协方差逆，有限样本时有与协方差迹除以样本数相关的正则项。§5 的多层结论针对特定临界点，§7 也明确存在多个临界点。证据说明从任务分布学习的更新可以受统计约束，不能据此认定一般 Transformer 或自然语言上下文在执行同一优化器。

### [FlexRound: Learnable Rounding based on Element-wise Division for Post-Training Quantization](https://arxiv.org/html/2306.00317v1)

New #149。v1 §3 将逐元素的离线可学除数与公共量化格点分开，由块级重构决定每个权重应该落入的格点。§4.3 表 7 中 LLaMA-33B 的 WikiText-2 PPL 是 FP16 6.35、QDrop 设定下 AdaRound 10.39、FlexRound 6.82。该实验使用非对称逐通道权重和逐张量输入激活的 8-bit 设置，例外如 softmax/归一化的输入仍高精度。块级重构还消耗离线样本和反传，现有数字只支持质量比较。

### [Make Your Pre-trained Model Reversible: From Parameter to Memory Efficient Fine-Tuning](https://arxiv.org/pdf/2306.00477v1)

New #218。v1 §3–4 从适配器与近身份初始化构造可逆层，反传时重算中间激活。表 2 的 RoBERTa-Large、batch 32、seq 128、同为 FP16 时，常规反传 MEFT1 峰值 6.19 GB、激活 4.81 GB、GLUE 平均 89.6，可逆反传为 3.11 GB、1.73 GB、87.8。FP32 可逆设置为 3.63 GB、2.25 GB、88.9，改善部分质量但改了精度口径。报表不把激活节约当作峰值节约或训练加速，也不将重算视为数值无损。

### [StyleDrop: Text-to-Image Generation in Any Style](https://arxiv.org/html/2306.00983v1)

New #446。v1 §§3–4 让 Muse 的风格适配器先从参考图学习，随后生成并选择不同内容的图做第二轮适配。Fig. 8 的有限消融里，从单轮到 CLIP 反馈迭代，文本分数由 0.303 到 0.339，风格分数由 0.560 到 0.542。图像相似度会奖励参考图的内容泄漏，故两项指标要结合内容抽检，跨底座对照不能隔离迭代筛选本身。精确纸稿和[作者项目](https://styledrop.github.io/)按同家族处理。

### [StableRep: Synthetic Images from Text-to-Image Models Make Strong Visual Representation Learners](https://arxiv.org/pdf/2306.00984v1)

New #447。v1 §3 用同一文本提示采样多个图像，作为不同图之间的对比正样本。§4 表 5(a) 中 ViT-B/16 在 CC12M/35 epochs 的引导强度对照，较低 guidance 的 ImageNet linear probe 为 72.8，较高 guidance 为 70.8。相同生成器的引导选择会影响表征学习，单张图提示遵循度不能代替该指标。图像往往继承源生成模型的人口偏差；多样本生成成本和训练轮数需要计入，20M 合成对 50M 真实图像的样本数并非完整成本对照。

Ch27 原先已拆开生成条件、监督资格与覆盖，本次新增同提示的独立生成图可作跨图弱正例。表 4(a) 让每提示生成数与入批数同时变，表 4(b) 固定生成池改变入批数也会改变每批提示数；不从它们单独归因或推通用最优。保留提示覆盖、生成成本与语义噪声的回退，不转写成合成必然优于真实。

### [Hiera: A Hierarchical Vision Transformer without the Bells-and-Whistles](https://arxiv.org/html/2306.00989v1)

New #450。v1 §3.2 令空间池化核与步幅一致，并在 MAE 的有效掩码单元内做注意力，减少要填充的窗口。表 1 在 A100 FP16 上，分步消融由保留 `KV` pooling 的 374.3 img/s、85.6% 转为 mask-unit attention 的 531.4 img/s、85.6%。MViTv2 的首对照使用监督训练，整体差距含训练配方变化；局部核替换的耗时取决于 PyTorch 实现和输入配置。作者 [FAIR 仓](https://github.com/facebookresearch/hiera)及后续 ICML 条目与 arXiv 正文按同家族处理。

### [Diffusion Policy v4](https://arxiv.org/html/2303.04137v4)

Replace #688。与[直接父版 v3](https://arxiv.org/html/2303.04137v3)比较，v4 §V-B 新增脚注披露：代码错误令 robomimic 任务仅使用 22 个环境初始条件。一般评价描述中的 50 和 1,500 不能作为这些任务的样本规模。当前版本未更改主表。作者称基线采用同样口径，但正文亦列出部分基线来自已有论文，因此保留此次分母更正及证据归属，不把相对排序写成使用 50 个初始条件复现的结果。

### [Emergent and Predictable Memorization in Large Language Models v2](https://arxiv.org/html/2304.11158v2)

Replace #712。对照[直接父版 v1](https://arxiv.org/html/2304.11158v1) §4 表 3 与 v2 §§4、6 表 2(b)，同一 Pythia-12B 的最早 2,300 万序列 checkpoint 对最终记忆集合，召回率从 v1 的 0.918 改为 0.500，精确率从 0.500 改为 0.918。v2 将原因标为分析代码错误，并把“早期可可靠预测”改为大体负面。v2 Fig. 2 中，完全训练的 70M 模型预测 12B 的精确率 0.956、召回率 0.197，也说明高精确率不能作为未发现数据不会被记忆的依据。结论限给定 Pythia 数据、样本匹配与阈值，不能代替实际模型上的隐私保障。

### [Arithmetic Sampling: Parallel Diverse Decoding for Large Language Models v2](https://arxiv.org/html/2210.15458v2)

Replace #602。与[直接父版 v1](https://arxiv.org/html/2210.15458v1)相比，v2 新增附录 A，将 beam 内各项可并行求值与每步仍需做全局 beam 选择并广播分开。跨设备可独自生成各条预分配样本，省掉这类逐步跨样本同步，不等于单样本 Transformer 内无需通信，也不改变每条序列的自回归依赖。该附录没有同模型、同质量、同硬件和并发/SLO 的跨平台墙时验证，调度可行性不能换算成净加速。仅保留修订引入的放置/同步解释，不重复计 v1 方法。

### [Factually Consistent Summarization via Reinforcement Learning with Textual Entailment Feedback](https://arxiv.org/html/2306.00186v1)

New #77，v1 §§2–5、表 3。用文章对摘要的蕴含信号与参考策略约束作训练，人工评测另测归因和显著性。XSum 100 条、每条三名评阅者的 T5-XXL 样本中，较弱/较强约束分支的归因读数为 56.6%/39.0%，普通监督为 27.3%。两条 RL 分支同时改了正则权重和采样温度，不能将差额归因于其中一项；参考策略、来源域和奖励模型也限制跨任务结论。

### [Addressing Negative Transfer in Diffusion Models](https://arxiv.org/html/2306.00354v1)

New #163，v1 §§3–5、表 1/3。按连续噪声级聚簇，再在簇级施加多任务训练方法；SNR 分簇配合 UW 的一处改动让 FID 变好但 recall 退步。不同簇数不单调，不以少簇证明等训练预算下必然更高效。

### [Adapting Pre-trained Language Models to Vision-Language Tasks via Dynamic Visual Prompting](https://arxiv.org/html/2306.00409v1)

New #192，v1 §§3–4、表 1–3。以文本压缩视觉 prompt，再独立选插入层。在 BERT 上，多层 DVP 相对 `[CLS]` 提示的 VQAv2 上升（66.35 对 65.50），GQA 与 SNLI-VE 反降，FLOPs 列也为 44.8G 对 34.2G；单层与不同插入位置又会换方向。须固定模型、任务和提示预算比较，不把搜索结果或 FLOPs 当实测延迟。

### [End-to-end Knowledge Retrieval with Multi-modal Queries](https://arxiv.org/html/2306.00424v1)

New #201，v1 §§3–6、表 2/3。让联合图文查询直接检索文本语料，不先把图像转成 caption。表 2 的零样本 ReViz+VL-ICT 与 caption-DPR 在 OKVQA 是 P@5 33.18 对 27.72，在只有一个真值条目的 ReMuQ 是 P@1 29.52 对 35.79；表 3 又是任务内微调，不能混用。这里测检索关联，不推最终 QA 答对或已节省整条调用成本。

### [ReFACT: Updating Text-to-Image Models by Editing the Text Encoder](https://arxiv.org/html/2306.00738v1)

New #338，v1 表 1/2 与附录 F。文本编码器侧局部修改和去噪器侧修改可各验目标、改写和非目标提示。相对同域对照有所改善，但非目标保持低于未编辑模型，最优层也因数据集而变。

### [SQL-PaLM: Improved Large Language Model Adaptation for Text-to-SQL](https://arxiv.org/html/2306.00739v1)

New #339，v1 §§2–5、表 1/6。将执行过滤和输出一致性拆开消融，两者都影响 Spider 的 TS；有限测试数据上的相同输出不是语义证明。只读 v1 对照，不回填 2024 版本。

### [UniDiff: Advancing Vision-Language Models with Generative and Discriminative Learning](https://arxiv.org/html/2306.00813v1)

New #370，v1 §§4–5、表 5。对比与生成的双路不是简单共同训练，跨两侧视觉特征的约束有独立消融。Fashion-man 的生成分布指标变化大，部分检索指标不变，不外推到任意图文分布。

### [OpenPI-C: A Better Benchmark and Stronger Baseline for Open-Vocabulary State Tracking](https://arxiv.org/html/2306.00887v1)

New #401，v1 §§3–5、表 2/3。以语义聚类配对控制重复预测在评分中的影响；实体条件与历史记忆不总是互补。文字中的变化标注不是外部环境真值。

### [Minding Language Models' (Lack of) Theory of Mind: A Plug-and-Play Multi-Character Belief Tracker](https://arxiv.org/html/2306.00924v1)

New #414，v1 §§3–5。显式维护每个角色可以观察到的叙事事件。表 2 中 Flan-T5-XL 加 SymbolicToM 后在 D1 精度为 86→76，D2 为 51→96，两个问题集合不能合并成全胜；§5 的改写另看从 ToMi 到 ParaphrasedToMi 的迁移。规则可用性、角色事件抽取和实际文本对照分别验证，不证明通用社会推理。

### [Speech Self-Supervised Representation Benchmarking: Are We Doing it Right?](https://arxiv.org/html/2306.00452v1)

Cross #483，v1 §§2–3、表 2/3。冻结语音 encoder 后更换监督读出架构，LibriSpeech 排名稳定与 Basque/IEMOCAP 排名变化是同协议下的反侧；不能只看下游平均性能来批准 encoder 排序。

### [Birth of a Transformer: A Memory Viewpoint](https://arxiv.org/html/2306.00802v1)

Cross #507，v1 §§3–7。在合成 bigram 任务中隔离长期的全局转移与序列内的临时映射，检验两层简化模型中的学习时间与参数机制；理论只解释受限分布及模型路径。

### [Grounding Language Models to Images for Multimodal Inputs and Outputs v3](https://arxiv.org/html/2301.13823v3)

Replace #655。对照[直接父版 v2](https://arxiv.org/html/2301.13823v2)，§3.4 单独把继承 OPT-6.7B 的 embedding 宽度从 1024 改到 4096；检索 embedding 仍为 256。原版混用会错配投影两端的形状，但这一修订未替换模型或报告新实验，不能从尺寸勘误推出新性能。

### [Oscillation-free Quantization for Low-bit Vision Transformers v2](https://arxiv.org/html/2302.02210v2)

Replace #658。相对[直接父版 v1](https://arxiv.org/html/2302.02210v1)，§6 和表 2 增添 Swin-T，ImageNet-1K W2A2 标称配置下 OFQ 78.52、LSQ 70.40、作者重跑的 QViT* 73.88、全精度 81.2。v2 §6.1 明确保留首尾层高于标称位宽，量化精度不是整网所有算子位宽。模型初始化、蒸馏和训练调整绑原协议；不是与 PTQ 或语言模型推理作同预算比较，未有端到端硬件延迟。

### [Improved Techniques for Maximum Likelihood Estimation for Diffusion ODEs v2](https://arxiv.org/html/2305.03935v2)

Replace #722。与[直接父版 v1](https://arxiv.org/html/2305.03935v1) 比，v2 §6.1 表 1 将两种 ImageNet-32 区分并新增旧版 BPD，SP 新/旧各 3.44/3.69，VP 3.43/3.70；FID/NFE 并未为旧版重复报告。新版含抗锯齿且作者认为更易拟合；而附录披露旧版用 8 张 A100 40 GB，新版用 8 张 A40，batch 与微调迭代也不同，因此差额不能单归因于抗锯齿。不能把同名数据、非等预算数字并成 likelihood 或训练效率的优胜结论。

### [An Empirical Study of End-to-End Video-Language Transformers with Masked Visual Modeling v5](https://arxiv.org/html/2209.01540v5)

Replace #587。对照[直接父版 v4](https://arxiv.org/html/2209.01540v4)，§3.3 表 1 的 DiDeMo R5/R10 基线仍为 57.0/69.7；Swin-B 图像特征目标仍为 62.4/74.9，因此差值是 +5.4/+5.2，不是 +5.2/+6.3。RAFT-L 和 DALL-E 两行的 R10 括号也据同一分母更正。WebVid 五个 epoch 的同表条件、绝对值和目标名次未改；没有多跑模型或证明其他模态/预算同样最优。

### [Temporally Consistent Transformers for Video Generation v2](https://arxiv.org/html/2210.02396v2)

Replace #591。[父版 v1](https://arxiv.org/html/2210.02396v1) 已有潜变量方法及主要结果；v2 附录 H 表 H.1 另按等离散码数比重建 FVD（DMLab 7 vs 54，Minecraft 53 vs 226，对 TATS），不是生成分布结果。附录 I 表 I.1 增大进入时间 Transformer 前的下采样（1×1 到 4×4），FVD 44→33，但 PSNR 20.4→17.7、LPIPS 0.170→0.242。FVD 不能隔离时间依赖因果，等码数也没有配平计算；不从这两个读数推普遍压缩率或速度。

### [Pattern Attention Transformer with Doughnut Kernel v4](https://arxiv.org/html/2211.16961v4)

Replace #621。[父版 v3](https://arxiv.org/html/2211.16961v3) 没有该配置。v4 §3.3 表 3 用同样 96 基础通道、2-2-18-2 层、batch 32 和单 RTX 3080 训练，ImageNet top-1 是 PAT 83.84、Swin 82.93；参数分别为 50.5M、49.6M。在降低层数混杂后仍保留局部分类差额；同表没有延迟/吞吐，不能沿用另一表的吞吐口径或宣布同复杂度胜出。

### [DISCO: Distilling Counterfactuals with Large Language Models v2](https://arxiv.org/html/2212.10534v2)

Replace #632。[父版 v1](https://arxiv.org/html/2212.10534v1) 表 3 没有 HANS 列，也采用另一套数值与汇总口径；v2 表 3 中 HANS 的 SNLI 子集从 65.8 到 70.1，而 WANLI 从 89.4 到 87.4，后者的常见 OOD 总体方向未必同向。增强样本数和基础数据来自各自实验，v2 的 SNLI 增强训练数 165,418，不是 v1 的 175,000；因此不跨版合并，也不由平均收益推每个压力切片改善。

### [Large Language Models Are State-of-the-Art Evaluators of Translation Quality v2](https://arxiv.org/html/2302.14520v2)

Replace #681。[父版 v1](https://arxiv.org/html/2302.14520v1) 表 2 顶部是 Davinci-003 的 88.0% 系统 pairwise accuracy，表 6 已有 ChatGPT。v2 §§2/4 新增 GPT-4，表 2/4 中 GPT-4 DA 的系统指标为 89.8%，但其 en-ru/zh-en 句级 Kendall τ 0.36/0.38 低于 MetricX XXL 的 0.42/0.43。表 6 的统计说明有排除限制，但仍列 Chat 的 565/935，不能解释成整列未统计或格式稳定性一起变好。结论只对 WMT22 及所用模型版本和提示成立。Ch66 已有[逐文档标签与系统排序分验的具体对照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)，译文案例留报告。

### [Instruct-NeRF2NeRF: Editing 3D Scenes with Instructions v2](https://arxiv.org/html/2303.12789v2)

Replace #693。[父版 v1](https://arxiv.org/html/2303.12789v1) §4.3 已说明 2D 编辑失败与多视角结果不能合并是两类问题。v2 同节新增的具体边界是逐图成功添加内容仍可能在不同视图放置不同位置；删除也可能被显著但不一致的内容取代。故针对新增/删除这一需求，应单独测跨视角空间一致性而非只验逐图编辑。原表 1 不提供新的定量对照，不能由限制反向证明任意编辑必失败，或由 2D 改善推出 3D 结果。

### [Rethinking Local Perception in Lightweight Vision Transformer v5](https://arxiv.org/html/2303.17803v5)

Replace #697。[父版 v4](https://arxiv.org/html/2303.17803v4) 附录 C 的 CloFormer-XXS 只报 CPU 50.6 ms；v5 §4 表 2 改用 CPU 单样本（Intel Core i9）44.1 ms，并新增 V100 32 GB、batch 64 的 2,425 img/s 和峰值 3.4 GB。在相同 v5 表内，ShuffleNetV2 2× 为 36.2 ms、3,855 img/s，但 top-1 75.4% 低于 CloFormer-XXS 的 77.0%。不把两个版本的 CPU 变动当受控提速，也不把批量吞吐当单次时延。精度和完整服务并发/SLO 未披露。

### [Goal-Conditioned Imitation Learning using Score-based Diffusion Policies v2](https://arxiv.org/html/2304.02532v2)

Replace #699。[父版 v1](https://arxiv.org/html/2304.02532v1) 表 I 的 Block-Push 和 Relay-Kitchen 为 20 seeds × 100 rollouts，v2 改报 10 × 100；§V 对 CALVIN 另限 3 seeds。v2 表 IV 在同为三步 DDIM 下，Block-Push Result 的 linear 0.94 ± 0.01，VP 0.61 ± 0.16，说明步数相同还须核时间日程。表 II 的两种采样汇总中，噪声对 Relay-Kitchen Result 和 CALVIN Hard 的方向相反。只采本版模拟器协议和任务指标，不用较少步数批准实机时钟或通用最优。

### [Teaching Small Language Models to Reason v3](https://arxiv.org/html/2212.08410v3#S5.T1)

同期 Replace #629 及[官方履历](https://arxiv.org/abs/2212.08410v3)绑定该修订。[父版 v2 表 1](https://arxiv.org/html/2212.08410v2#S5.T1)与 v3 同表比较：MAWPS 蒸馏学生训练数为 433→1,590，准确率 94.50→70.41，接计算器时 93.69→88.22；8-shot PaLM 基线仍为 93.00/93.66。旧稿中少样本学生超过教师的该项结论不能沿用。两版都报告五折验证，不把差额单归因训练样本数；GSM8K 行及其他未变的实验不重收，也不外推为一般蒸馏规律。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- 历史题录 #598 `2210.10750v2`（Canary in a Coalmine）及 #813 `2305.20030v2`（Tree-Ring Watermarks）的原记录日期均为 `2023-06-02`。本轮未复核技术结论，不计候选、技术证据、Books 或来源覆盖。只有独立、可采用且不依赖这些受限方法的防御证据，才按其自身公开事件另作判断；不重开旧技术审阅。

- §2 尚不能恢复的历史机构来源分别见[实际入口及边界](../_sources/daily-20230603/RESUME.md#机构复点)。只接受本窗可定位的官方发布原件或同期完整主题/日期索引；重新检查受影响来源，不重跑已核候选。现有索引与空仓提交响应不作无遗漏依据。腾讯保持暂停。

§6 和[独立复核记录](../_sources/daily-20230603/INDEPENDENT_REVIEW.md)保留 #629 实际落稿、#779/#780/#750/#675 排除及其他分层抽查；不再将这些已处理的条目列作待办。

## 6. 复核

复核者：Averroes（整日）；主协调会话（非本日报作者，分批）
结论：通过

Averroes 对 §1–5 实际落盘回读通过：38 个家族逐项对应，#629 的表 1 修订只作报告保留，两个未核技术的旧题录及历史目录缺口按 §5 隔离；无待入书或需重读的本窗材料。见[最终独立回执](../_sources/daily-20230603/INDEPENDENT_REVIEW.md)。

首批准入独立校准已通过，覆盖四项拟入选和微控制器应用、固定模型地理评价、临床预测三个排除样本。独立复核已对读 AWQ v1 式 (2)、Figure 6 的位宽边界及 Ch49 校准段实际落稿与相邻内容。SnapFusion 的 iPhone 分阶段计时、Würstchen 的单阶段费用与整体质量、Flip-Flop 的合成外推条件均已通过证据复核。

主协调会话另独立回读 17 项确版 v1 的必要方法和对照，核对 SQL-PaLM v1 与 2024 TMLR 不混用、Hiera 论文与模型制品不重计，以及 Seed 英文目录两页停止位置。正文按确版收窄了 PreQuant 位宽、RLEF 温度与 KL 同时变化、Dynamic Visual Prompting 的 BERT 反例、ReViz 的 P@1/P@5 及 MindGames 的任务条件。Averroes 独立对读 StableRep 确版 §§3–4、Tables 4–5、Ch27 前后段与本日报 §3/4，写后通过。以上不替代剩余修订的独立复核，也不签整日。

Averroes 另核 14 个候选的重要修订，复点四个排除样本和多个纠错边界；#681 补准确模型行和格式分母，#587 纠正表节。TOTO 的 [Deep RL Workshop §6.3 Table 4](https://openreview.net/pdf?id=eqrVnNgkYWZ#page=8)已经含 arXiv 新榜所见全部五个数据子集行，[官方议程](https://sites.google.com/view/deep-rl-workshop-neurips-2022)绑定早稿 ID；不因 DistShift 稿少一张表就采为 06-02 增量。未把 IEEE 的会议或登记时钟当公开日。该非作者回执不扩到未复核的条目或整日签署。

Averroes 进一步实读 13 个此前排除的普通修订：#629 的 MAWPS 行改写原结论已入表，#694 实际新增代码链接但不能定仓库首公开日，其余 11 项依具体正文/表格/图注维持排除。复点 OpenAI 订阅、Anthropic 及 Meta 快照、Google 当窗 Atom 和多个机构历史档，缺同期完整目录的仍按 §5 隔离，不把空仓库查询作零发布。

本次机器校验：`python3 scripts/validate_research.py --report papers/2023/06/03/README.md`（1 份 V3），仅验证结构与可判定一致性；语义复核及覆盖止点以非作者实际复核结论为准。
