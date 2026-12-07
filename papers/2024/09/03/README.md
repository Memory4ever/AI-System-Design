# Daily Research — 2024-09-03

**规范：** V3
**窗口：** 2024-09-02 ～ 2024-09-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:01:50+08:00

## 1. 结论

本窗的训练系统增量来自 FPDT。Context Parallel 的换位只是计算开始前的布局转换。单层仍放不下整段序列时，可以按因果顺序复用设备工作集，把跨块还会使用的 K/V 留到主存。反向仍要把梯度送回原分片，块越短时也更难盖住传输。该条件已写入 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)，以原论文配置为限。

arXiv 同期 CS 官方榜原始记录为 288 次 New、40 次 Cross、205 次 Replacement，含范围外分类和修订。22 个独立家族完成证据审阅，其中 15 项深入、7 项标准。重要修订在原家族内审阅。CogVideoX 主干合并是已纳行为的后到工件。Books 整合 1 项，其余 21 项已有覆盖。源目录缺口与停点见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [08-26 Research 同期目录](https://web.archive.org/web/20240826110517id_/https://openai.com/research/)与 [09-04 News 同期目录](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)，再定点查 [API Changelog](https://developers.openai.com/api/docs/changelog) 08-29 的文件检索与 09-12 的 o1。 | 已检查 | 可见官方研究/发布与 API 条目，未见本窗新增。 |
| SRC-ANTHROPIC | [09-05 News 同期目录](https://web.archive.org/web/20240905025012id_/https://www.anthropic.com/news)及产品原件。08-27 Artifacts 与 09-03 Salesforce、09-04 Enterprise 是邻接条目。 | 已检查 | 邻接公开事件均在窗外；没有用现行目录的空命中替代历史范围。 |
| SRC-GOOGLE-AI | [DeepMind publications 第 4 页](https://deepmind.google/research/publications/page/4/)与[博客第 9 页](https://deepmind.google/blog/page/9/)的相邻日期。再按 [Google Research 2024 官方目录](https://research.google/pubs/?category=2024)核定主题与 Gemini 具名原件，官方日期和已证的 08-31 北京时间发布分开。 | 受阻 | 年度目录 730 条、49 页，条目常无月日，主题检查不能补足日级范围。具名证据和日级缺口见 §5。 |
| SRC-META-AI | [09-01 FAIR Research 同期目录](https://web.archive.org/web/20240901044154id_/https://ai.meta.com/research/)和[官方博客第 10 页](https://ai.meta.com/blog/?page=10) 08-28/29 至 09-18 的公开主题。 | 受阻 | 同期 Research 是精选；完整历史论文目录返回错误，不能用博客证明全机构无遗漏。 |
| SRC-QWEN | [官方博客第 6 页](https://qwenlm.github.io/page/6/)与 [Qwen2-VL 原项目](https://qwenlm.github.io/blog/qwen2-vl/)。08-29 正式说明、08-30 首批工件与 09-19 后续 72B/量化工件单列。 | 已检查 | 可见官方相邻产品事件没有 09-02 首发。 |
| SRC-DEEPSEEK | [API 历史公告](https://api-docs.deepseek.com/news)的 08-02 至 09-05 位置，与 [V2.5 原发布](https://www.deepseek.com/en/news/deepseek-v2-5/)和既有 V2 家族。 | 受阻 | 具名模型同族可校正；更早仓库时间切片查询受 GitHub 403 限流，无法用公告代替技术提交覆盖。 |
| SRC-MOONSHOT | [09-02 Unreal Engine 接入原文](https://platform.kimi.com/blog/posts/enpower-your-own-ai-agent-inside-unreal5-with-kimi)、[变更日志](https://platform.kimi.com/blog/posts/changelog) 08-28 至 09-30、[官方仓库目录](https://github.com/MoonshotAI)。 | 已检查 | 接入示例演示既有 chat 调用，无新模型、运行时安全或环境状态契约。 |
| SRC-TENCENT-HUNYUAN | 循已有整源停止，本日未请求入口、同身份材料或替代发现。 | 受阻 | 已隔离，恢复须有明确授权与可正常访问的原材料。 |
| SRC-ZAI | [Research 入口](https://www.zhipuai.cn/zh/research)现有第 2 页止于 2025-12-07，旧回放只有壳。官方 [CogVideo #224 原补丁](https://github.com/zai-org/CogVideo/pull/224.patch)的 [09-02 main 合并](https://github.com/zai-org/CogVideo/pull/224#event-14096655544)和公开 dev push 分开，后者确证北京时间 09-01 已有同一 SHA，08-27 5B 与 09-19 I2V 在窗外。 | 受阻 | CogVideo 具名变动已定点关闭；GLM Research 历史正文和代码清单不可补足。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)2024 年筛选，第 1/2/3 页实际 19/18/10 项，47/52；07-29 ByteCheckpoint 与 09-13 Seed-Music 之间可见的 09-03 记录属于本项目暂缓方向。[官方博客](https://seed.bytedance.com/en/blog)两种语言目录也只给后期截面。 | 受阻 | 5 个计数差没有可审日期／项目方向，且没有窗口两侧的完整旧博客。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)可见 7 项均为 2026 年，旧索引恢复仍无目标期；核 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)的旧家族和 08-31 千帆同一具名方案。 | 受阻 | 保留不可恢复的历史文心技术博客范围；千帆获奖不对应 09-02 新版。 |
| SRC-XIAOMI-MIMO | [官方 GitHub 组织记录](https://api.github.com/orgs/XiaomiMiMo)建立于 2025-04-19，MiMo 模型公开从 2025 年起。 | 不适用 | 无。 |
| SRC-MINIMAX | [中文 09-02 合作伙伴日回顾](https://www.minimax.cn/news/minimax%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%AF%8F%E6%97%A5%E4%B8%8E%E4%B8%96%E7%95%8C%E7%9A%8430%E4%BA%BF%E6%AC%A1%E4%BA%A4%E4%BA%92-3)、[08-31 英文同主题](https://www.minimax.io/news/3-billion-interactions)，并查官方双语新闻第 9 页、第 10 页为空及现有 API 原件回放。 | 受阻 | 回顾指向早场，且没有同期原件给出 09-02 具体 API 可用性；迁移页日期不能证明上线。 |
| SRC-ARXIV | [09-02 原榜内页](https://web.archive.org/web/20240902072750id_/https://arxiv.org/list/cs/new)三段 288/40/205 条与主题范围合查；[当年公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)和 [Labor Day 官方公告](https://blog.arxiv.org/2024/08/29/attention-authors-temporary-changes-to-announcement-schedule-due-to-labor-day-holiday/)确定 BJT 锚点。照原榜编号精查 v1 与版本边界。 | 已检查 | DataCite 注册日仅为公告轮次正控，不当逐篇公开时间。安全排除保身份。详见[原始筛选记录](../_sources/daily-20240903/SOURCE_EVIDENCE.md)。 |
| 表外：[BMVC 2024](https://bmvc2024.org/proceedings/218/) | RISSOLE 的正式 11 月原件与 09-02 arXiv exact v1 同族，只做日期定点复核。 | 已检查 | 无。 |
| SRC-OPENREVIEW | 定点核 [ICML 2024 会程](https://fm-wild-community.github.io/index_2024.html)和 [MoRe 作者代码](https://github.com/SprocketLab/sparse_matrix_fine_tuning)所指同题原稿，本窗不重列该机制。 | 已检查 | 仅该具名论文，已停身份未访问。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Multimodal VAE with Diffusion Decoders](https://arxiv.org/html/2408.16883v1) | 2024-09-02 | 单独给难建模的图像模态换成条件扩散读出，可重新分配共享 latent 承担的细节和跨模态信息。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。共享表示的重构负担和跨模态可查询身份分别验收。 |
| [FlowRetrieval](https://arxiv.org/html/2408.16944v1) | 2024-09-02 | 用动作相关的局部运动表征从跨任务演示找可用样本，检索不只看外观和语言语义。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。动作表征的支持、历史交互的相似性与真实闭环执行分开。 |
| [An Empirical Study of Scaling Laws for Transfer](https://arxiv.org/html/2408.16947v1) | 2024-09-02 | 拟合目标域 token 与预训练量的等损失曲线时，显式保留源域到目标域的 transfer gap。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义)。语料曝光不天然等价，共享目标、参数族与留出设置再估有效贡献。 |
| [MemLong](https://arxiv.org/html/2408.16967v1) | 2024-09-02 | 少数层通过外置历史块检索把候选 KV 交给 attention，更新表示与历史写入/读取分开。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)。历史访问图、供给表示、位置身份与容量可各自变化。 |
| [Fully Pipelined Distributed Transformer](https://arxiv.org/html/2408.16978v1) | 2024-09-02 | 在 Context Parallel 的 head/sequence 换位之后按序列块复用 GPU 工作集，保留主存上的跨块依赖以推迟反向取回。 2 + 3 + 2 = 7。 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)。在 Untied Ulysses 后插入同层序列分块、主存生命周期及整步验收，衔接已有跨层 ALST。 |
| [Reasoning-Aware Self-Consistency](https://arxiv.org/html/2408.17017v1) | 2024-09-02 | 让路径质量的置信代理与回答的一致性共同决定是否继续采样和最终加权。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md)。自洽、候选验证、提前停止及追加生成的预算记在不同项。 |
| [Vote&Mix](https://arxiv.org/html/2408.17062v1) | 2024-09-02 | 用层内 token 相似性投票找同质候选，再混入保留集合，给固定 ViT 主干另一条视觉 token 预算路径。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。视觉表示的压缩、原特征覆盖与下游任务精度分别核。 |
| [MaFeRw](https://arxiv.org/html/2408.17072v1) | 2024-09-02 | 以多个可观测子目标替代只看最终回答的稀疏奖励，提高 RAG 对话改写的训练信号密度。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。改写、召回及证据支持各有不同失败域，局部代理需要独立回归。 |
| [ShuffleMamba](https://arxiv.org/html/2408.17081v1) | 2024-09-02 | 将视觉序列的层间扫描次序改成训练期随机选择，检验规模增大时是否过度依赖固定像素排列。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。二维位置、序列编码与任务所需邻域由模型设计同时决定。 |
| [RISSOLE](https://arxiv.org/html/2408.17095v1) | 2024-09-02 | 以相应位置的检索块给块级扩散补充全局条件，换取较小生成器但引入检索依赖。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。更小去噪域改变可读条件，采样与排序/索引成本须联合验收。 |
| [VQ4DiT](https://arxiv.org/html/2408.17131v1) | 2024-09-02 | 把权重量化的向量码本中心与码字索引选择一起校准，避免同一错误索引固定后只能挪中心。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#减少-bytes表示流量与数值资格)。权重表示、解码/访存和下游数值资格分别验证。 |
| [Multi-View Multi-Path Reasoning](https://arxiv.org/html/2408.17150v1) | 2024-09-02 | 对同一图像生成互补粒度的描述并分路径评分，试图补充单一描述及单次解码的误差。 2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。图像可见输入、派生解释与结果置信的资格分别核。 |
| [Iterative Optimal Brain Surgeon](https://arxiv.org/html/2408.17163v1) | 2024-09-02 | 用受限二阶曲率改写稀疏支持投影，连接稀疏线性恢复和逐层模型剪枝。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#减少-bytes表示流量与数值资格)。稀疏数值损失和 kernel/布局的硬件有效性分别验收。 |
| [X-Codec](https://arxiv.org/html/2408.17175v1) | 2024-09-02 | 用语义特征和语义重建一起塑造音频 token，避免只为声学压缩训练的码本丢失下游词义线索。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输出语义、音质、声学时钟与下游接口不由一项 codec 评分互相代证。 |
| [Geometry of Lightning Self-Attention](https://arxiv.org/html/2408.17221v1) | 2024-09-02 | 把函数不可辨识与更多参数分开，描述不归一化 attention 中多层等效参数的泛型纤维。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)。注意力形式和归一化改变数学对象，表征结论需绑定其假设。 |
| [Mixing Language Models into Domain Experts](https://arxiv.org/html/2408.17280v1) | 2024-09-02 | 在同一 backbone 产出的细调模型间替换原 FFN 为专家集合，检验已有专家可否用弱路由或无需增量训练。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)。专家来源、激活比例与路由训练各自产生效果。 |
| [Bidirectional Decoding for Action Chunking](https://arxiv.org/html/2408.17355v1) | 2024-09-02 | 重新观察时从新动作块候选选较符合上一段仍有效计划的序列，调和闭环刷新和动作连续性。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。计划状态、可执行动作时域和现场反馈应分开验。 |
| [Next Distribution Prediction](https://arxiv.org/html/2408.17377v1) | 2024-09-02 | 用训练语料内 n-gram 经验支持集合给下一词 soft target，区别随机 label smoothing 和另起 teacher。 2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。原模型单一硬标签与概率软目标对应不同监督和验收。 |
| [CFMM v3](https://arxiv.org/html/2404.12966v3) | 2024-09-02 | 重要修订。新增同图片的题组对照，改变反事实基准的测量人口。不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。基准题组、同基础观测与统计分母需绑定版本。 |
| [Atomic Question Retrieval v2](https://arxiv.org/html/2405.12363v2) | 2024-09-02 | 重要修订。另加语料和 embedding 对照，独立检查合成问题检索增益对语料与底座的依赖。不重复评分。 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。召回的粒度、文本查询角色与生成可用性独立。 |
| [TaSL v2](https://arxiv.org/html/2408.05200v2) | 2024-09-02 | 重要修订。固定技能定位方案再改变旧任务 replay 规模，验证何时历史数据比参数隔离更能改变效果。不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)。PEFT 持续适配应分开维护新旧模型影响方向与回放数据预算。 |
| [ConCodeEval v2](https://arxiv.org/html/2407.03387v2) | 2024-09-02 | 重要修订。加入原稿未评的 Llama3 70B，在相同合成题族直接分开比较约束理解的生成与判决任务。不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。合成题族的任务方向、模型规模、输出表示和指标各自属于评估身份。 |

## 4. 证据与知识整合

### [Multimodal VAE with Diffusion Decoders](https://arxiv.org/html/2408.16883v1)

§§3.1–3.4 将共享 latent 作为扩散图像读出的条件，其它分支仍用原读出。§4 的 CUB 与 CelebAMask-HQ 分别比较条件生成与复合模态一致性，辅助 score 模型改变无条件采样，不能将其收益全部归给换 decoder。图像 FID、文本/分割读出与新增采样成本分别核。

已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。共享表示的重构负担和跨模态可查询身份分别验收。

### [FlowRetrieval](https://arxiv.org/html/2408.16944v1)

§§4.1–4.3 把视频观测前后的光流压入动作相关 latent，再以目标少样本为查询做离线检索与策略训练。§5 把数据检索与光流辅助训练拆开，附录 C/D 保留单独消融；近似等量的逐目标 KNN 在三个原任务中不及全局阈值，动作表征相似仍不保证取样规则适合。未来帧用于离线演示配对和训练监督，部署策略从当前观测消费已学表示。检索、光流和训练成本并计，所测模拟和拾放成功不证明实机安全。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。动作表征的支持、历史交互的相似性与真实闭环执行分开。

### [An Empirical Study of Scaling Laws for Transfer](https://arxiv.org/html/2408.16947v1)

§3 将目标域 loss 写成预训练贡献与带 transfer gap 的微调项，§§4–5 的多语料和合成百科改变域和数据量，图中相同 loss 的数据预算曲线体现低 gap 时迁移在所测区间更省。§6 说明没有估计不同模型规模如何改变 gap，目标域质量、重复和数据采集成本须独立核。拟合项不是域的固定属性或能力门槛。

已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义)。语料曝光不天然等价，共享目标、参数族与留出设置再估有效贡献。

### [MemLong](https://arxiv.org/html/2408.16967v1)

§§3.2–3.4 用外部检索器找固定历史块，保留块频使用与缓存预算，取回 KV 与局部注意力在指明层融合。冻结底部写入模型有助控制旧状态漂移，但历史块使用不同位置处理，未保持原 dense 的位置语义。§§4.2/5.2 的长文和单卡长度受该检索、块长、模型和显存所限。未测的命题包括任意长历史逐字忠实、可迁移带宽或 token 级 exact cache。

已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)。历史访问图、供给表示、位置身份与容量可各自变化。

### [Fully Pipelined Distributed Transformer](https://arxiv.org/html/2408.16978v1)

§3.2 中 ZeRO 分参数/优化器，序列并行分 activation。§§4.1–4.2 的在线 attention、换位后缓存、反向嵌套和双缓冲支持显存边界，dQ/dK/dV 仍归原分片，因果 token/labels 需一并重排。§§5.1–5.4 的 A100 80GB、ZeRO-3、activation checkpoint、BS1 原长度曲线和块粒度对照给条件；短块传输盖不住、FFN 不卸载。§5.6 的有限收敛检查不支持所有自然语言任务或新拓扑赢家。

整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#context-parallel-的-buffer-也有容量上限)。在 Untied Ulysses 后插入同层序列分块、主存生命周期及整步验收，衔接已有跨层 ALST。

### [Reasoning-Aware Self-Consistency](https://arxiv.org/html/2408.17017v1)

§§3.1–3.2 由推理路径的结构/一致性等代理打分，置信样本累积到阈值后停，最终用分数加权投票。§4 和预算附录分常规自洽、已有早停与特定 QA 集；额外路径质量检查、批量采样和 wall time 均要分账。路径评分仍由生成/评分模型估计，错误路径相互支持时，高置信也可能保留同错。

已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md)。自洽、候选验证、提前停止及追加生成的预算记在不同项。

### [Vote&Mix](https://arxiv.org/html/2408.17062v1)

Method 的 Vote/Mix 两步区分 token 筛选与保留组混合，§Experiments 的不同分辨率、模型及 ImageNet/Kinetics/SSv2 对照保体量和评估批次。同质性不等于可无损删除，细节任务、投票和 gather 的成本及桌面/端侧吞吐须另验。

已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。视觉表示的压缩、原特征覆盖与下游任务精度分别核。

### [MaFeRw](https://arxiv.org/html/2408.17072v1)

原方法中 gold 文档相似、检索排名与生成质量回馈经各自打分，再和改写约束共同训练。作者 MRR/ROUGE 及人写 query 对照只能比较原对话语料、奖励模型和检索器的联动，ROUGE 非事实核查，替换索引、语料或下游答案必须重新验。训练打分及检索调用都计成本。

已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。改写、召回及证据支持各有不同失败域，局部代理需要独立回归。

### [ShuffleMamba](https://arxiv.org/html/2408.17081v1)

§§3.1–3.2 的不同视觉扫描顺序在层间引入扰动。§§4.1–4.3 在 ImageNet 及后续检测/分割设置比较原扫描与循环/随机选择，训练和验证 loss 方向支持正则作用。不同输入分辨率、Mamba 实现、训练配方和模型尺寸分开，不从分类提高推出视频/语音通用。

已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。二维位置、序列编码与任务所需邻域由模型设计同时决定。

### [RISSOLE](https://arxiv.org/html/2408.17095v1)

§§4.1–4.2 对同一位置取得示例图像的相应块并作为条件，训练和采样仍要区分位置、已有块和检索数据库。§5.4 对 positional、previous block 和去掉 RAG 的不同消融，FID 只支持受测 CelebA/ImageNet 与原参数配方。更小模型不等无需维护库或全局语义永真。BMVC 11 月出版独立于本窗 v1。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。更小去噪域改变可读条件，采样与排序/索引成本须联合验收。

### [VQ4DiT](https://arxiv.org/html/2408.17131v1)

§§3.1–4.2 按距离筛候选索引，软加权代理使 assignment 与 codebook 可在原 replay block 目标下共同优化，最后仍选离散码字。§5.3 和附录以固定 DiT-XL/2 主干分别测固定索引、码本与相应消融。2-bit 是权重表示，不包括全部 activation 或索引开销；校准在 A100 的实际配置、采样步数和 CUDA VQ kernel 要分开，局部质量/时间不足外推视频或其它后端。

已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#减少-bytes表示流量与数值资格)。权重表示、解码/访存和下游数值资格分别验证。

### [Multi-View Multi-Path Reasoning](https://arxiv.org/html/2408.17150v1)

§§2.3–2.4 用同一 LVLM 从全局到局部生成多份描述，再按路径置信汇总候选。§§3.3–3.5 的 POPE/CHAIR 与分组消融属于原受测 LVLM 和 prompt 任务。生成描述共享同一像素证据及模型，不能视作独立传感视角；置信不是校准概率，还须记多次生成、合并和整体延迟。

已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。图像可见输入、派生解释与结果置信的资格分别核。

### [Iterative Optimal Brain Surgeon](https://arxiv.org/html/2408.17163v1)

§§3.2–3.6 把迭代硬阈值步解释为近端问题，根据受限局部曲率构造 I-OBS 与 top-k 近似。在给定稀疏约束和光滑性条件下的局部恢复分析，不等 LLM 的全局剪枝求解。§4.2 在 OPT/Phi 逐层近似与固定校准集合做准确性报告，结构、全模型收敛和完整加速另验。

已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#减少-bytes表示流量与数值资格)。稀疏数值损失和 kernel/布局的硬件有效性分别验收。

### [X-Codec](https://arxiv.org/html/2408.17175v1)

同日 CS Cross #309；精确 v1 提交周五且当日最早公告落本窗，Cross 原榜证明此窗已公开。Method 将预训练语义编码器特征与声学编码送入单一 codec，并增加语义重建项。表 1–3 保原重建、词错误率与其他音频任务的分侧比较。仅采用音频 token 的表示缺陷和正当 ASR/语义评价，词错误率的降低不证明所有说话人与条件；额外语义分支、训练和码率需一起核。

已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输出语义、音质、声学时钟与下游接口不由一项 codec 评分互相代证。

### [Geometry of Lightning Self-Attention](https://arxiv.org/html/2408.17221v1)

§2 的试验对象是无归一化的多项式 self-attention。§3.1–3.3 的单层几何与深层纤维分别有对称性及 generic 条件，相关维数是函数类维数。§3.4 归一化扩张只证明单层，深层在 v1 为数值核验的猜想；不能由此授实际训练可辨识、任意 softmax 堆叠或速率。

已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)。注意力形式和归一化改变数学对象，表征结论需绑定其假设。

### [Mixing Language Models into Domain Experts](https://arxiv.org/html/2408.17280v1)

§3 依赖可组合的共同主干与 FFN，§§4.2–4.3 对 Merlinite 2/4X 的 noisy 基线、训练 router、附带 embedding 的分支区分。加训练降 loss 未保证下游更好，数学等子集在 router-only 改善。表 1–2 指定 A100-80GB 和 top-k，常驻专家内存在不同行为间仍相同，激活减少不等能合并任意模型或突破显存。

已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)。专家来源、激活比例与路由训练各自产生效果。

### [Bidirectional Decoding for Action Chunking](https://arxiv.org/html/2408.17355v1)

§§3.2/4.1–4.3 从新观测下采样多组计划，backward coherence 对照上轮计划尚未执行的重叠段，forward contrast 以强弱策略输出给当前候选排序。§5.1 的一维诊断有显式噪声和状态假设，§§5.2–5.5 的有限模拟、动态拾放台架支持所测策略。增加样本或刷新频率会增加计算和执行等待，当前效果不支持任何真实控制安全或上线兜底。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。计划状态、可执行动作时域和现场反馈应分开验。

### [Next Distribution Prediction](https://arxiv.org/html/2408.17377v1)

Method 的离线 n-gram 查询表从训练语料估计下一项分布，并比较不同 n、与 one-hot/NTP 与若干同任务设置。表 1–3 的翻译、语言任务及训练目标差分只覆盖所测规模、语料和 tokenizer。概率由词表和邻域统计支持，不等自然语言真实目标；离线制表、数据重复与尾部 n-gram 缺失单独计。

已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。原模型单一硬标签与概率软目标对应不同监督和验收。

### [CFMM v3](https://arxiv.org/html/2404.12966v3)

同 [v2](https://arxiv.org/html/2404.12966v2) 已有反事实假设与当前图像分离。v2 附录为 1200 图，一基础问和一反事实问；本窗 v3 附录/题型统计变为一基础问和四反事实问，共 6,000 题，图像数量相同，新增题部分由 GPT-4 生成后经人工校验。§评估比较用作者明确题型和模型，在有限题组里某些模型偏图像原事实；复算或移植跨版本结果必须区分图像和问题数、基础问和反事实问，有限题目不认证通用因果。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。基准题组、同基础观测与统计分母需绑定版本。

### [Atomic Question Retrieval v2](https://arxiv.org/html/2405.12363v2)

同 [v1](https://arxiv.org/html/2405.12363v1) 已有 atomic statements 与生成问句检索。v2 Results 及 Appendix 的 BiPaR、CLAPNQ 和 e5-base-v2 显示不同强 baseline、小说域和公开知识域对 HyDE 与 atomic retrieval 不同；原 R@1/2/5 使用可回答的单 chunk 假设。较多候选不是答案正确，索引体积、查询费用和跨文档证据另验。

已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。召回的粒度、文本查询角色与生成可用性独立。

### [TaSL v2](https://arxiv.org/html/2408.05200v2)

同 [v1](https://arxiv.org/html/2408.05200v1) 已有 TaSL-M 与 2% replay 实验。v2 ablation 的 Memory Size 对 2/5/10/50% 与对照 Replay、TaSL-M、TasLoRA-M 的边际变化给更细条件；主实验还有 T5/LLaMA 受测规模。样本分布、LoRA rank/冻结区、AP 与 BWT、旧任务和新任务需同协议，不能推任意长期适配零忘。

已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)。PEFT 持续适配应分开维护新旧模型影响方向与回放数据预算。

### [ConCodeEval v2](https://arxiv.org/html/2407.03387v2)

[v1](https://arxiv.org/html/2407.03387v1) §§3–4 已有 602 schema、五种输入表示、生成和二元验证与 macro F1，未纳入 70B。v2 §2–3 和零样本结果表加入 Llama3 70B；相同模型上自然语言表示在生成较好，但原验证任务中对其不占优。保留原合成 schema、序列化表示、生成有效率与二元验证阈值的分别比较，不把跨模型差异归因于参数量，也不代证真实业务规则或独立验证器。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。合成题族的任务方向、模型规模、输出表示和指标各自属于评估身份。

**CogVideoX 同家族渠道。** [GitHub 09-02 主干合并](https://github.com/zai-org/CogVideo/pull/224#event-14096655544)的 SHA 为 `dcb82ae30b454ab898aeced0633172d75dbd55b8`。[官方补丁](https://github.com/zai-org/CogVideo/pull/224.patch)的子提交 `24ea0e9417a11f45242f33ecab5e7d47cce66d14` 已由北京时间 09-01 的公共 dev push 确证，见 [09-02 日报](../02/README.md)。main 合并未在已核行为之上增加新的条件或运行证据，本窗不重新列候选或评分。

## 5. 缺口与下一步

以下为本窗终态保留项。它们不支持正面证据、Books、无遗漏断言或性能与安全结论。

- **Google Research、FAIR 的旧目录。** Google 2024 年目录没有可靠日分布，FAIR 的同期 Research 只是精选而完整出版目录不可用。保留检到的已证邻接事件，不补推全量。可接受带原始条目日期和正文链接的机构历史目录或同期发行原件。只重开对应行。Google Flash 结构化输出有独立 08-31 证据，9 月 3 日 PT 技术博客在本窗以后，本项无 09-02 新增。
- **DeepSeek、Z.ai、Seed 和 ERNIE 旧史。** 旧代码接口限流、GLM Research 旧回放缺正文、Seed 47/52 计数缺 5 项且博客截面不完整、ERNIE 目录断代。各自只关闭已定位的具名事件，缺口不支持“本窗没有其他材料”。恢复接受具时且可读的官方发布/提交原件，或 Seed 完整目标年分页/当期博客与 ERNIE 目标期原文目录。只重开对应源及条目。
- **MiniMax Video-01 API。** 08-31 发布与 09-02 中文回顾可确认较早视频及音乐产品叙述。现行 API 页上的 2024-08-31 字段缺同期能证明提交任务、随后获取文件的技术原件，旧文档仅应用壳。接受 09-02 当期正文、可追溯的 SDK/API 发行快照或同级官方时点材料。恢复时只查 API 的可用性与接口边界，回顾不进入候选。
- **混元整源和具名 OpenReview 停点。** 保留原身份与停止；不再尝试同身份正文或替代入口。混元须明确授权恢复并具正常可访问原件。已停 OpenReview 如有责任方提供已授权的必要材料，才评估受影响条目；不把日榜其他可独立核证的身份移入停点。

## 6. 复核

复核者：`/root`（非作者）

结论：通过

核对 14 个登记日源及实际触发的具名会议材料，复算 arXiv 本期三栏、原稿归属与 22 个候选的原榜位置和精确版本。核对 18 个新稿与四个实质修订的采用范围，保留固定受测条件。分层复查具名排除，包括 MoRe 早版、Meta/Google 日期界、Kimi 与 MiniMax 的披露角色、CogVideoX 同一代码的渠道去重、安全类题目与官方撤回标记，并核对 TDPO、Etalon、APO、Mini-Omni 的未采用修订；未扩大为 533 项宽榜的无差别全文队列。

FPDT 写前复核 v1 §§4.1–4.2、5.1–5.6 和相应图表，写后读取 Ch36 工作区实际两段及前后 Untied Ulysses 与 ALST，原暂存对象 `76918289ed2c663b33dadd083e9b39e02bdd8ceb` 保持。其余候选核其对应章节所承载的现有论点。§5 保留项有明确重开条件，本窗无剩余可执行事项。

V3、42 项窗口测试、Markdown 内链及工作区与暂存区 `git diff --check` 通过。
