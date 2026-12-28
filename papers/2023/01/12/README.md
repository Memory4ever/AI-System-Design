# Daily Research — 2023-01-12

**规范：** V3
**窗口：** 2023-01-11 ～ 2023-01-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:56:55+08:00

## 1. 结论

双索引过渡时两侧各自有序还不够，训练回放也不能把扣除未支持算子后的时间当作完整迭代。CS 当日三段共 339 条，12 类并集 210 条作主题筛选；合并机构入口后 10 个候选家族完成审阅（深入 3、标准 7）。Ch25、Ch69、Ch76 各补一处，其余 7 项仅报告。早稿及来源限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；[Forecasting Misuse](https://openai.com/index/forecasting-misuse/) 见本日筛选 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；单声道语音增强不涉及基座训练 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [当日 CS 三段公告及筛选](../_sources/daily-20230112/DISCOVERY.md)；按清单 12 类查模型、训练、推理、平台与 Agent，查完当日列表 | 已检查 | 仅限主题切片 |
| SRC-OPENREVIEW | [奖励重学早稿](https://openreview.net/pdf?id=4QYPMXcOCp)，定点核同名工作 | 已检查 | 不含其他会议材料 |
| 表外：[IEEE TNNLS](https://web.archive.org/web/20250505015107id_/https://ieeexplore.ieee.org/document/9947325/) | 核 9947325 的原刊在线日期、DOI、题摘及 2301.03953v1 的对应关系 | 已检查 | 仅核早稿归属 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Scaling Laws for Generative Mixed-Modal Language Models · 2301.03728v1](https://arxiv.org/html/2301.03728v1) | 2023-01-11 | 以单模态独训为基线，检验联合训练的竞争与协同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图注判据与比值方向冲突，不定量采用临界规模。 |
| [Cross-Model Comparative Loss for Enhancing Neuronal Utility in Language Understanding · 2301.03765v1](https://arxiv.org/html/2301.03765v1) | 2023-01-11 | 把输入消融比较扩到参数，改变多损失的加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部开发集差异不能确立神经元因果效用。 |
| [Online Backfilling with No Regret for Large-Scale Image Retrieval · 2301.03767v1](https://arxiv.org/html/2301.03767v1) | 2023-01-11 | 分路检索不能保证跨版本距离可比较；2 + 2 + 3 = 7 | 深入完成 | 整合：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md)，Embedding Upgrade。 |
| [DiffTalk: Crafting Diffusion Models for Generalized Talking Head Synthesis · 2301.03786v1](https://arxiv.org/html/2301.03786v1) | 2023-01-11 | 身份与姿态应作为不同条件输入音频驱动扩散；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖目标帧条件，不证明自由生成时也能分离。 |
| [Recommending Root-Cause and Mitigation Steps for Cloud Incidents using Large Language Models · 2301.03797v1](https://arxiv.org/html/2301.03797v1) | 2023-01-11 | 自动相似度未必检出故障建议空泛，须对照处理人判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评审选择预算不等，不能判系统选型。 |
| [UnifySpeech: A Unified Framework for Zero-shot Text-to-Speech and Voice Conversion · 2301.03801v1](https://arxiv.org/html/2301.03801v1) | 2023-01-11 | 共享合成与转换模块时，可用离散内容空间缩小分支差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分支与可用监督同时变化。 |
| [SantaCoder: don't reach for the stars! · 2301.03988v1](https://arxiv.org/html/2301.03988v1) | 2023-01-11 | 仓库流行度过滤可能损害代码补全；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阈值与语料缩减的作用未分开。 |
| [Mastering Diverse Domains through World Models · 2301.04104v1](https://arxiv.org/pdf/2301.04104v1) | 2023-01-11 | 价值预测的目标编码与策略熵权衡需要不同的尺度控制；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Imagined rollout。 |
| [Structured Case-based Reasoning for Inference-time Adaptation of Text-to-SQL parsers · 2301.04110v1](https://arxiv.org/html/2301.04110v1) | 2023-01-11 | 案例相似度在剪枝前按子树组合，改变可召回的 SQL 结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同时改变评分函数与覆盖面。 |
| [Mystique: Accurate and Scalable Production AI Benchmarks Generation · 2301.04122v1](https://arxiv.org/html/2301.04122v1) | 2023-01-11 | 重放算子序列还需恢复流与值相关访问，误差须按覆盖拆解；2 + 3 + 2 = 7 | 深入完成 | 整合：PLATFORM-TRACE [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md)，GPU 执行证据。 |

## 4. 证据与知识整合

以下为作者实验或推导，未作复现。质量对照不据以比较部署速度；未列硬件、精度、批量等不作跨配置推断，非在线负载不适用服务并发、生成长度与 SLO。

### [Scaling Laws for Generative Mixed-Modal Language Models · 2301.03728v1](https://arxiv.org/html/2301.03728v1)

§4–5 固定 decoder-only 家族和 causal masking，七种双模态配对各占一半 token。式 4 比较同规模、各自曝光量相同的独训损失均值与联合训练损失；另拟合随容量和数据量变化的竞争项及常数收益。拟合至 6.7B，语音与文本再试 30B、50B tokens，须额外支付单模态训练和外推验证。图 5 写独训均值除联合值，损失越低越好时应大于 1 才有利于联合，图注却说小于 1。保留对照设计，不据此断言实测跨过预测点，也不把聚合改善当两模态各自都赢。

### [Cross-Model Comparative Loss for Enhancing Neuronal Utility in Language Understanding · 2301.03765v1](https://arxiv.org/html/2301.03765v1)

首页扩展说明区分旧稿的反馈文档比较。图 3、§5.1 对完整模型与逐次裁剪、丢弃后的模型计算任务损失，用成对 hinge 惩罚消融更少反而更差的次序，同时保留任务训练。表 4 在 HotpotQA distractor 开发集、Longformer 同两种消融下，对比等权，F1 从 77.0 到 77.4；多次计算损失有开销，小差距不足以排除训练方差。

### [Online Backfilling with No Regret for Large-Scale Image Retrieval · 2301.03767v1](https://arxiv.org/html/2301.03767v1)

§3–5 各半库按自身编码器检索，按距离合并。逆查询映射可省旧编码器前向，但只对齐匹配对不足以控制异类距离。§6 旧模型只训一半类别、新模型训全部，按回填比例看 mAP 和首位命中。图 9 的 ImageNet、CIFAR-100、Places-365 对照里，分别校准两路的 CL-M 仍可回退，同时比较两路正负距离的 CMCL 曲线更稳。既有兼容 adapter 段未拆出合并标尺，补入中途验证与回退；有监督训练和双路服务的总成本未闭合，有限图像分组不能签发每个查询都单调的保证。

### [DiffTalk: Crafting Diffusion Models for Generalized Talking Head Synthesis · 2301.03786v1](https://arxiv.org/html/2301.03786v1)

§3–4 在 HDTF 抽 100 个视频训练。图 6 中只听音频在新身份下有错位，关键点辅助对齐；随机参考图提供嘴部外观，遮住嘴部的目标图保留姿态和身份。表 2 再比较随机参考与上帧生成结果，后者改善作者的同步指标，但引入帧间依赖。逐步去噪也要耗时；定性示例不能排除目标图提供额外信息。

### [Recommending Root-Cause and Mitigation Steps for Cloud Incidents using Large Language Models · 2301.03797v1](https://arxiv.org/html/2301.03797v1)

§IV–VI 与表 VIII：词面及语义指标让通用回答看起来有竞争力，但实际工单负责人给 RoBERTa、CodeBERT 建议的正确性打分较低。50 起近期事故中有 25 名负责人响应；部分模型可从多条建议中择优，基线只给一条。这里的正确性是人评相关和有用，不是执行修复验证；额外生成与人工挑选都要付费，自选样本不能推断普遍优劣。

### [UnifySpeech: A Unified Framework for Zero-shot Text-to-Speech and Voice Conversion · 2301.03801v1](https://arxiv.org/html/2301.03801v1)

§3 与 §4.5：VCTK 有标注语音与 LibriTTS 模拟无标注语音分别供联合训练与转换分支；后者可更新与合成共用的编码和解码参数。表 4 零样本 TTS 的基频 RMSE，单训 19.31 Hz、联合无量化 19.41、联合带量化 17.84；清浊错误率相对单训没有改善。要多训练转换分支和码本，不能认定共享本身总能提升音质。

### [SantaCoder: don't reach for the stars! · 2301.03988v1](https://arxiv.org/html/2301.03988v1)

§5–6、图 3、表 5/7/8 对比三种语言的 1.1B 解码器；基线为 FP16、全局 batch 192、300K 步。要求仓库至少 5 星会去掉六成以上数据。在 MultiPL-E 上每题采样 200 次，以温度 0.8 估计 pass@100；过滤版 HumanEval 和 MBPP 均退步，单行中间补齐的精确匹配也下降。较早分化不足以隔离有效样本量、语言比例和重复曝光；筛选还需要元数据，不据此否定全部质量过滤。

### [Mastering Diverse Domains through World Models · 2301.04104v1](https://arxiv.org/pdf/2301.04104v1)

初稿式 8–12 将想象轨迹的 λ 回报经 symlog 后作相邻两格软标签训练 critic；actor 更新则以第 95 与第 5 百分位跨度的移动平均缩放回报，分母至少为 1，避免稀疏微小回报被放大。附录 D 图 D.3、E 对照去掉下限、标准差和优势归一化，支持作者稀疏奖励任务下的选择；并非任意环境的统一最优配方。需要额外预测头、运行统计、想象和真环境验证。原章 v2 的后验/先验解释不变，另补 v1 策略消费处；正文与附录 C 对奖励头细节表述不一，不据此规定奖励头损失。

### [Structured Case-based Reasoning for Inference-time Adaptation of Text-to-SQL parsers · 2301.04110v1](https://arxiv.org/html/2301.04110v1)

§3、5 表 3：Spider 五个目标 schema 上，将剪枝后以整树相似度重打分，改为对全部候选由子树分数组合。微平均精确匹配 59.6→61.8，四个 schema 改善，dog_kenn 从 76.2 降到 70.1。免微调仍要保存和比对标注案例，不能据精确匹配保证语义或执行安全。

### [Mystique: Accurate and Scalable Production AI Benchmarks Generation · 2301.04122v1](https://arxiv.org/html/2301.04122v1)

§IV-D/E：执行图未含 stream 和 kernel，需另采 profiler 并关联；随机同形张量不能恢复 embedding 索引分布，缺失信息用经验值近似。§VI 表 III–IV，单 GPU 训练迭代（默认 A100、CUDA 11.4，ASR 精度与 batch：Not Disclosed），ASR 原始 316.3 ms、剔除不支持算子后 239.3、回放 229.1。与第二列接近只支持已覆盖部分；ResNet 回放反而更慢。原章采集开销之后补覆盖分母与回放前提；单路径不代表未采到的控制分支，需付采集、构建及真实对照成本，不主张端到端加速。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

[Forecasting Misuse](https://openai.com/index/forecasting-misuse/) 与其所链 [2301.04246](https://arxiv.org/abs/2301.04246) 同一报告；风险预测和分阶段缓解建议没有验证新的模型控制或评测机制，排除，不因后续公告再收。

窗外早稿（N111）：[IEEE 存档](https://web.archive.org/web/20250505015107id_/https://ieeexplore.ieee.org/document/9947325/) 的 `displayPublicationDate` 和 `dateOfInsertion` 均为 14 November 2022，June 2024 是卷期。[2301.03953v1 的出版记录](https://arxiv.org/abs/2301.03953v1)指向同一 DOI `10.1109/TNNLS.2022.3220047`，摘要的四路掩码和域适配机制一致。期刊稿早于本窗，未见本次公告有独立修订说明。原先核到的 [Ubuntu、ELECTRA 表 VIII](https://arxiv.org/html/2301.03953v1) 中，各掩码下加入 NSP 后回复选择指标均提高。该对照仅核到作者稿，不能倒推期刊表格逐字相同。若补原窗口，定点比较与 [2020 早稿](https://arxiv.org/abs/2009.06504) 的增量，本窗不重复计入候选或 Books。

窗外线索：Stream-K 学位论文和奖励重学 workshop 初稿应在各自 2022 年公开窗口核原事件，非本窗已审项。

## 6. 复核

复核者：主协调者（独立于 jan_b）

结论：通过

核 10 项候选及首次公开边界、对照、处置；抽核 N11、21 早稿、03771 示例、机构政策材料与扩展稿，保留 03953 日期疑点。定点查距离合并、回放算子范围和回报缩放原件及 Ch76、69、25 实际文字，未把不同版本奖励头表述合并，未逐项重读宽表。 V3 单份校验通过。

补核（2026-12-27T22:40:14+08:00）：mid_recovery 核对 9947325 的在线日期、DOI 及 2301.03953v1 表 VIII，确认 N111 的早发疑点已解除。表内 NSP 结果限作者稿。原 10 项候选与 Books 处置不变，独立复核和 V3 校验通过。
