# Daily Research — 2023-06-06

**规范：** V3
**窗口：** 2023-06-05 ～ 2023-06-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T15:44:46+08:00

## 1. 结论

本窗 50 个候选家族：33 项完成标准审阅、16 项完成深入审阅、1 项因中心主张争议隔离，不作正面证据。五处长期知识已落稿并经独立写后复核，包括 TIES 的同基座 checkpoint 合并；5 项为已有覆盖、39 项仅报告。最后三条主题补查（语料、动态温度、优化器）均已独立复核。一个仅调整展示的修订不重收；不由已筛候选推断无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条，目标窗无具日条目，两侧 Research 回放只给 05-31、05-09 可见条目。 | 已检查 | 现行 RSS 和两回放不等完整历史站。 |
| SRC-ANTHROPIC | [06-09 Research 列表](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research) 最晚可见具日条目为 05-24；同期 News 精确 CDX 无回放。 | 受阻 | 需同期 News 原目录或具日官方原件。 |
| SRC-GOOGLE-AI | Research Blog Atom 窗内 0，[DeepMind 博客 p11](https://deepmind.google/blog/page/11/)切片无 06-05；Self-Guidance 与 arXiv #592 去重；同期 Publications 壳回放匹配到 06-08 的年粒度 JSON。 | 受阻 | 14,964 卡只支持年份筛选，无法证 06-05 公开。 |
| SRC-META-AI | Meta Newsroom API 空数组；[原 Research 网关](https://web.archive.org/web/20230605163334id_/https://ai.facebook.com/research/)窗后捕获且无具日列表；两代 FAIR/Meta Publications 精确键无回放。 | 受阻 | 需 FAIR 同期具日索引或作者原件，不将新闻范围外推。 |
| SRC-QWEN | 阿里云原公告 04-11、[Qwen 作者仓](https://github.com/QwenLM/Qwen#news) Qwen-7B 开源为 08-03。 | 受阻 | 产品与公开始端工件不是同一事件，待本窗作者技术原件。 |
| SRC-DEEPSEEK | [Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)与正文可定位，正文 v1 为 2024-01-25 提交；仓 API 403。 | 受阻 | 具名后期工件不证明 2023 机构发布为空。 |
| SRC-MOONSHOT | [官方历程](https://www.moonshot.cn/)仅给 2023 春及 10 月 Kimi 节点。 | 受阻 | 缺具日的作者研究目录或原件。 |
| SRC-TENCENT-HUNYUAN | 按用户要求保持暂停，本次未恢复。 | 受阻 | 暂停，不作覆盖断言。 |
| SRC-ZAI | [ChatGLM-6B 原 patch](https://github.com/zai-org/ChatGLM-6B/commit/35122e39444a4671106ba13af1fe41729ae86c0e.patch)窗内作者提交只补生态文档。 | 受阻 | 只关闭此提交的增量判断；外链仓创建时刻不能定工件首公开。 |
| SRC-BYTEDANCE-SEED | [作者目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)中英 11/11，另验 10+1 分页；邻近 `PublishDate` 为北京 05-25 与 06-13。 | 受阻 | 现行回填目录读完，仍缺同期事件档案。 |
| SRC-BAIDU-ERNIE | ERNIE 作者仓 `develop` 窗口切片未给技术证据；百度早期资料访问遇网关/403。 | 受阻 | 需同期技术公告或原件的官方镜像。 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo)和作者模型引文均为 2025，具名模型系不在本窗 | 不适用 | 无；不外推其他小米 AI 活动 |
| SRC-MINIMAX | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)仅按月列 2023 年 5 月 abab5.5、6 月 Talkie。 | 受阻 | 缺具日发布；月份不足以定位 06-05。 |
| SRC-ARXIV | [日榜原始 HTML](../_sources/daily-20230606/ARXIV_CS_NEW_20230605010319.html.gz)与第二份回放均为 06-05 公告，346 New、48 Cross、198 Replace，同序。已核架构、训练、生成、Agent、多模态、并行/运行时和检索/协作切片；Cross #348 由 eess 当期公告确日。 | 已检查 | 只确认已实际检查的主题与具名停点；专类归档缺失按 §5 留恢复条件，不宣称全分类或全学科召回。 |

## 3. 候选与判断

New 依据当期原榜，Cross 依据直接公告或提交/登记联合日期界，Replace 依据当期修订栏与精确版史。所有事件仍归北京 2023-06-05；非作者复核与 Books 落稿见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Reimagining Retrieval Augmented Language Models for Answering Queries](https://arxiv.org/html/2306.01061v1) | 2023-06-05 | 用结构视图与简化路由测试半参数问答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：SQLite 原型不验证通用规划或溯源 |
| [Hierarchical Attention Encoder Decoder](https://arxiv.org/abs/2306.01070v1) | 2023-06-05 | 把原粒度生成器移出粗尺度预训练主路径；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-DECODER-ONLY` [Ch18](../../../../books/part-02-model/18-decoder-only.md#内部预测粒度可以不同于输出粒度) |
| [Quantization-Aware and Tensor-Compressed Training of Transformers for Natural Language Understanding](https://arxiv.org/abs/2306.01076v1) | 2023-06-05 | 联合低秩张量表示、量化与蒸馏的实际质量边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：存储/理论运算/墙钟不是同一量化工作点 |
| [Examining the Causal Effect of First Names on Language Models: The Case of Social Commonsense Reasoning](https://arxiv.org/abs/2306.01117v1) | 2023-06-05 | 用同题配对区分答案不稳定与准确率差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：姓名特定对照不能定位因果机制 |
| [Learning Transformer Programs](https://arxiv.org/html/2306.01128v1) | 2023-06-05 | 把可离散导出的程序读写约束前置到训练；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#把可解释性前移到训练仍要支付能力代价) |
| [White-Box Transformers via Sparse Rate Reduction](https://arxiv.org/abs/2306.01129v1) | 2023-06-05 | 将压低编码率与稀疏编码分别放入替代 block；2 + 2 + 3 = 7 | 深入完成 | 仅报告：受限视觉架构对照不足以改写 Ch17 通用 block 解释 |
| [Faster Causal Attention Over Large Sequences Through Sparse Flash Attention](https://arxiv.org/abs/2306.01160v1) | 2023-06-05 | 独立 Q/K 裁剪后按原时间恢复选边的因果性；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Multi-Dimensional Evaluation of Text Summarization with In-Context Learning](https://arxiv.org/abs/2306.01200v1) | 2023-06-05 | 在同池比较示例选择怎样改变多维评分器读数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：偏态样本的维度特异反例，不是新评价规则 |
| [Centered Self-Attention Layers](https://arxiv.org/abs/2306.01610v1) | 2023-06-05 | 试图改变深层注意聚合并减少表示趋同；2 + 2 + 3 = 7 | 争议 | 暂缓：算子及实验身份待 v1 可核实现/勘误，不作正面采用 |
| [Fine-Grained Human Feedback Gives Better Rewards for Language Model Training](https://arxiv.org/html/2306.01693v1) | 2023-06-05 | 区分反馈类型、评分信息和奖励落点；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#把终局反馈分解成过程信用) |
| [Evaluating Language Models for Mathematics through Interactions](https://arxiv.org/abs/2306.01694v1) | 2023-06-05 | 用互动协议分开感知帮助性和正确性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：交互标签不替独立正确性检查 |
| [The Information Pathways Hypothesis: Transformers are Dynamic Self-Ensembles](https://arxiv.org/abs/2306.01705v1) | 2023-06-05 | 分离训练随机访问和推理重归一/多路径集成；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 已分训练访问约束与部署读取/成本 |
| [LLMatic: Neural Architecture Search via Large Language Models and Quality-Diversity Optimization](https://arxiv.org/html/2306.01102v1) | 2023-06-05 | 把架构提议可训练性与预算内选择分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CIFAR-10 搜索与有限训练预算 |
| [Evaluating the Capabilities of Multi-modal Reasoning Models with Synthetic Task Data](https://arxiv.org/html/2306.01144v1) | 2023-06-05 | 用合成反事实测试视觉评分是否保留上下文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成与过滤共同决定测量人口 |
| [Consistency-guided Prompt Learning for Vision-Language Models](https://arxiv.org/html/2306.01195v1) | 2023-06-05 | 比较少样本 VLM 适配中冻结参照和双模态扰动的作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：选项及有效范围受少样本识别约束 |
| [Is Model Attention Aligned with Human Attention?](https://arxiv.org/html/2306.01220v1) | 2023-06-05 | 对齐人标与模型归因并分覆盖/一致性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 已区分 probe、行为和因果干预 |
| [MetaVL: Transferring In-Context Learning Ability From Language Models to Vision-Language Models](https://arxiv.org/html/2306.01311v1) | 2023-06-05 | 测先语言 meta-train 再冻结主干并接视觉投影的局部迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的连接器先验之外只有 VQA 局部转移证据 |
| [Data-Efficient French Language Modeling with CamemBERTa](https://arxiv.org/html/2306.01497v1) | 2023-06-05 | 分开监督目标相同 token 下的收益与架构吞吐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：替换词目标与架构共同变化 |
| [BabySLM: language-acquisition-friendly benchmark of self-supervised spoken language models](https://arxiv.org/html/2306.01506v1) | 2023-06-05 | 分开训练语音来源/单位及词汇和句法可测性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定在前端、数据和最小对协议 |
| [Towards Selection of Text-to-speech Data to Augment ASR Training](https://arxiv.org/html/2306.00998v1) | 2023-06-05 | 同样本量下合成语音选择改变 ASR 误差，词表覆盖是替代解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据选择窄对照，不改变通用数据或生成规则 |
| [Confidence Intervals for Error Rates in Matching Tasks: Critical Review and Recommendations](https://arxiv.org/html/2306.01198v1) | 2023-06-05 | 共享实体使比较对误差相关并扭曲尾部区间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限匹配评估反侧，不给通用低误报保证 |
| [Adapting an Unadaptable ASR System](https://arxiv.org/html/2306.01208v1) | 2023-06-05 | 分开封闭候选内选择与生成式改写权限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该 ASR 和语料对照不足以泛化改写规则 |
| [Convex and Non-Convex Optimization under Generalized Smoothness](https://arxiv.org/html/2306.01264v1) | 2023-06-05 | 给不显式裁剪也收敛的条件及增长反侧；2 + 1 + 3 = 6 | 标准完成 | 仅报告：理论函数类和步长不授权删除实际训练裁剪 |
| [Task-Agnostic Structured Pruning of Speech Representation Models](https://arxiv.org/html/2306.01385v1) | 2023-06-05 | 量出参数近似等量却有不同执行时长/精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组件提速未达到等质量/整链 SLO |
| [A Data-Driven Measure of Relative Uncertainty for Misclassification Detection](https://arxiv.org/html/2306.01710v1) | 2023-06-05 | 同分类器给出校准与错误检测反向的对照；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 有排序、概率校准、实际放行三分责 |
| [Streaming algorithms for evaluating noisy judges on unlabeled data - binary classification](https://arxiv.org/html/2306.01726v1) | 2023-06-05 | 用拒绝信号暴露无标签评估器的条件独立缺口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拟合可行不授独立或准确性；保留独立金标检查 |
| [Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/html/2104.06022v4) | 2023-06-05 | 重要修订 v3→v4：撤去稳定训练段并切换比较分母；不重复评分 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) 已将存参、展开计算和训练条件分账 |
| [Convergence of the Inexact Langevin Algorithm and Score-based Generative Models in KL Divergence](https://arxiv.org/html/2211.01512v2) | 2023-06-05 | 重要修订 v1→v2：MGF 度量和定理误差项重述；不重复评分 | 深入完成 | 仅报告：有条件的常数纠正不新增通用采样承诺 |
| [FedPETuning: When Federated Learning Meets the Parameter-Efficient Tuning Methods of Pre-trained Language Models](https://arxiv.org/html/2212.10025v2) | 2023-06-05 | 重要修订 v1→v2：异质性主图改按 α=1 显示相对变化，补标签分布 JS 距离标示；两组实验在 v1 已存在，不重复评分 | 深入完成 | 仅报告：评价口径变化不证明重新运行，模拟证据不足以改写实际带宽或最优本地轮次 |
| [Faith and Fate: Limits of Transformers on Compositionality](https://arxiv.org/html/2305.18654v2) | 2023-06-05 | 重要修订 v1→v2：更正 DP 热图 scratchpad 行模型归属；不重复评分 | 深入完成 | 仅报告：当前报告更正模型标签；已核 Ch8 未找到该家族的正文引用 |
| [ODIN v1](https://arxiv.org/html/2306.01679v1#S3) | 2023-06-05 | 根据最慢流水 stage 耗时变化重分段，恢复后再回配，代价包括切换期间的串行请求。2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟多位置 CNN，不改变实际 GPU 推理调度约束 |
| [KALE v3](https://arxiv.org/html/2304.01016v3#S3) | 2023-06-05 | 重要修订 v2→v3 更正召回表相对百分比，绝对读数未变；不重复评分 | 深入完成 | 仅报告：勘误不支持新检索机制或部署结论 |

| [Did You Read the Instructions? v1](https://arxiv.org/html/2306.01150v1#S3.SS2) | 2023-06-05 | 把分类的标签集合和标签释义拆成两个条件，显式看已见、未见标签。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部说明消融不改变 Ch29 的 SFT 目标 |
| [Egocentric Planning v1](https://arxiv.org/html/2306.01295v1#S5.SS2) | 2023-06-05 | 用新观测触发局部重规划，分开视觉读口、符号前置条件和执行路径。2 + 2 + 2 = 6 | 标准完成 | 仅报告：玩具环境中的重观测与失败权衡，不是新执行安全机制 |
| [PolyDiffuse v1](https://arxiv.org/html/2306.01461v1#S3) | 2023-06-05 | 对同一无序集合的不同排列，用元素级噪声引导和提案初始化把训练歧义与推理细化分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留集合扩散依赖提案的反例，不改写通用生成模式 |
| [GANs Settle Scores! v1](https://arxiv.org/html/2306.01654v1#S4) | 2023-06-05 | 判别器最优的前提下，f-GAN 的点态条件与 IPM-GAN 的核平均条件不同。2 + 2 + 2 = 6 | 标准完成 | 仅报告：明确近似/最优性条件，不改写通用 Diffusion 训练目标 |
| [TIES-Merging v1](https://arxiv.org/html/2306.01708v1#S4) | 2023-06-05 | 同基座坐标上，裁低幅差量后，先处理相反更新再平均同向量，改变 checkpoint 合并规则。2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 参数坐标与冲突代理](../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名) |
| [Video Colorization v1](https://arxiv.org/html/2306.01732v1#S4.SS4) | 2023-06-05 | 逐帧图像模型以参考帧 latent 与交替遍历作为时间一致性的额外读口。2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限视频修复对照，不作为实时生成或视频模型通用机制 |
| [DocFormerv2 v1](https://arxiv.org/html/2306.01733v1#S3.SS2) | 2023-06-05 | 给文档 encoder 局部相对位置监督，给 decoder 实际输出目标，二者不等价。2 + 1 + 2 = 5 | 标准完成 | 仅报告：OCR、版面与数据同时改变，不能做通用多模态模型比较 |
| [CoCo-CroLa v1](https://arxiv.org/html/2306.01735v1#S4) | 2023-06-05 | 对多语的同一概念分别抽样，用输出批之间一致性诊断表现，而非要求逐图配对。2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于具象词和指定读出器，不充当跨文化真值或通用裁决 |
| [Enhancing CLIP with CLIP v1](https://arxiv.org/pdf/2306.01669v1#page=4) | 2023-06-05 | 对人标和伪标签分别加权，并把更新标签与扩大训练池分开比较。2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知类别与固定图像骨干的局部结果，不改生成式 SFT |
| [OMNI v1](https://arxiv.org/html/2306.01711v1#S3) | 2023-06-05 | 对学习进度高的任务再用语言模型筛选课程，区分当前可学与是否值得分配采样预算。2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务池和趣味性由特定环境定义，不改一般训练或 Agent 机制 |
| [DDPS v1](https://arxiv.org/html/2306.01721v1#S3) | 2023-06-05 | 离散分割掩码后续步以首步预测加噪构造训练输入，补训练与推理的状态失配。2 + 1 + 2 = 5 | 标准完成 | 仅报告：语义分割的受限消融，不改通用扩散目标 |
| [A²MIM v4](https://arxiv.org/html/2205.13943v4#S5.SS2) | 2023-06-05 | 重要修订；同一掩码预训练扩到额外 CNN 骨干，引入和专用方法的受控反例；不重复评分 | 深入完成 | 仅报告：增加评测边界，未改变书中训练接口 |
| [BertNet v3](https://arxiv.org/html/2206.14268v3#S4) | 2023-06-05 | 重要修订；加入自动提名的关系集，扩提取规模的同时暴露验收与关系来源的区别；不重复评分 | 深入完成 | 仅报告：模型一致性仍不能替代事实验证 |
| [ThinkSum v2](https://arxiv.org/html/2210.01293v2#S3.SS4) | 2023-06-05 | 重要修订；增加相对逐步引导的多任务对照及反例，限定外部聚合可优于直接生成的条件；不重复评分 | 深入完成 | 仅报告：依赖模型、提示和额外调用，不能推为通用推理机制 |
| [True Detective v2](https://arxiv.org/html/2212.10114v2#S4.SS4) | 2023-06-05 | 重要修订；同一虚构推理评测加入 GPT-4，并区分自生成解释与提供原参考解的得分；不重复评分 | 深入完成 | 仅报告：固定评测反例，不是一般推理可靠性结论 |
| [RefinedWeb v1](https://arxiv.org/html/2306.01116v1#S4) | 2023-06-05 | 在匹配预训设置下区分语料启发式过滤、去重和不同原分布；给出过滤收益反转。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 去重、过滤与分布](../../../../books/part-04-training-system/27-data.md#去重为什么改变梯度而不只是节省磁盘) |
| [KL-guided Temperature v1](https://arxiv.org/html/2306.01286v1#S3) | 2023-06-05 | 对同一输出前缀比较有/无证据两条 token 分布，用差异决定温度而不直接做事实验证。2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理得分、空输入失配和双路成本，没有通用策略保证 |
| [MKOR v1](https://arxiv.org/html/2306.01685v1#S4) | 2023-06-05 | 对 Kronecker 逆因子做秩一递推，分开因子刷新成本、实际步数和一阶回退。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 BERT 任务；硬件表与正文冲突不外推 |

## 4. 证据与知识整合

证据段给可采用边界与反侧；独立回读与四项 Books 写前限定见[非作者回执](../_sources/daily-20230606/INDEPENDENT_REVIEW.md)，四处实际落稿通过写后复核。

### [Reimagining Retrieval Augmented Language Models for Answering Queries](https://arxiv.org/html/2306.01061v1)

§7 的 42 个多跳查询、三份合成日程；表 2–3 是实际对照，表 1 是文献汇总。表格 SQLite、简单 lineage 排除否定，长窗口有截断和 API 错误。Ch76 的检索、证据权限与 reader 分责不由这一原型改写。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01061-v1)。

### [Hierarchical Attention Encoder Decoder](https://arxiv.org/abs/2306.01070v1)

§3.2 IEM 用编码后的候选块训练，采样负例近似归一；§4.2 图 4 将含高频 decoder 的后阶段计入墙钟。Ch18 已有粗细时钟联合架构，差额仅是第一阶段先不运行最终所需的高频 decoder，不是最终原粒度生成器可删除。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01070-v1)。

### [Quantization-Aware and Tensor-Compressed Training of Transformers for Natural Language Understanding](https://arxiv.org/abs/2306.01076v1)

§2.1–2.3 的尺度学习与分层蒸馏改变训练表示。表 4 的秩 30/INT4 为 4.8 MB，MNLI 77.4 对原模型 423 MB/83.4；表 5 单 3090 上的实测未绑定至该位宽。Ch49 现有执行接口规则不由窄 NLU 结果改写。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01076-v1)。

### [Examining the Causal Effect of First Names on Language Models: The Case of Social Commonsense Reasoning](https://arxiv.org/abs/2306.01117v1)

§§2–3、表 1–2 按同题改名记录准确率与回答是否同一；微调后准确率差多未显著，逐题一致性并不因此相同。频率、分词与人口条件不全受控，不用作个人身份或群体推断。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01117-v1)。

### [Learning Transformer Programs](https://arxiv.org/html/2306.01128v1)

§3、图 4/6、§4.3 的等价对象是 argmax 后的硬选择模型与导出程序。Ch5 已有训练期稀疏连线再做干预，差额是逐输入可核对的程序产物；保留规模外推退步、程序行数及初始化选取，不外推任意普通 Transformer 或最优程序。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01128-v1)。

### [White-Box Transformers via Sparse Rate Reduction](https://arxiv.org/abs/2306.01129v1)

§§2.2–2.5 的 MSSA/ISTA 依赖子空间近似；图 3–4 测代理量，表 1 同量级 CRATE-B 70.8 对 ViT-S 72.4。附录 B.2 消融与步长反侧不证明目标因果或普通 Transformer 严格优化它。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01129-v1)。

### [Faster Causal Attention Over Large Sequences Through Sparse Flash Attention](https://arxiv.org/abs/2306.01160v1)

§3.1 压紧 Q/K 两侧后用原时间戳判 tile 是否跳过、全合法或局部 mask；Ch22 已有单侧 Q 压紧和非连续 K/V 加载。§4 图 6/8 的训练曲线须区分分桶与随机裁剪，且不和预给索引的随机张量测试或服务 SLO 混用。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01160-v1)。

### [Multi-Dimensional Evaluation of Text Summarization with In-Context Learning](https://arxiv.org/abs/2306.01200v1)

§§2–4、表 1 同 SummEval 划分：64 示例池、1536 meta-eval；一致性 Spearman 均匀 .486、分层 .298、UniEval .433。200 例选样实验不能保证逐题校准；同篇文档的多份摘要不当独立人口。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01200-v1)。

### [Centered Self-Attention Layers](https://arxiv.org/abs/2306.01610v1)

§3.2 的行常数放在 softmax 内不会改变归一分布，不能与放在概率外的算子等同；§3.1 共享权重也不固定跨层 attention。只留表 4 WSSS 作者所报的局部消融，不作为理论或采用证据。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01610-v1)。

### [Fine-Grained Human Feedback Gives Better Rewards for Language Model Training](https://arxiv.org/html/2306.01693v1)

§2/4 的 RM 可以读完整 `x,y`，再追记到各段末；不是流式评分或逐 token oracle。图 3/表 2 对照整体偏好，完整度平局 71%；表 4 的长度与权重同变。Ch31 已有逐句监督与终局评价，差额只在各类分段、证据/缺标权限与落点的联合合同。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01693-v1)。

### [Evaluating Language Models for Mathematics through Interactions](https://arxiv.org/abs/2306.01694v1)

§§2–3 的 25 份提交、261 次互动不是 25 个去重人或独立任务；同人同次分别标帮助与正确，自选人口不代表部署用户。只采用研究协议和聚合结果，不采用题例。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01694-v1)。

### [The Information Pathways Hypothesis: Transformers are Dynamic Self-Ensembles](https://arxiv.org/abs/2306.01705v1)

§3.3–3.5 的两个推理选项不是同预算；表 1 与表 4 中 WikiText-103 可受益、Enwik8 多项反退，50 路推理不可折入单次训练倍率。Ch22 已有 LongLoRA 与训练/部署两份 access contract，本文增加证例而非新分账规则。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#ev-2306-01705-v1)。

### [LLMatic: Neural Architecture Search via Large Language Models and Quality-Diversity Optimization](https://arxiv.org/html/2306.01102v1)

§§3–4、算法 1/图 1–3：每代 100 个生成候选不等 100 个可训练候选，候选训练配置 50 epochs、10 seeds；消融按代数，未闭合 LLM 与训练总费用。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [Evaluating the Capabilities of Multi-modal Reasoning Models with Synthetic Task Data](https://arxiv.org/html/2306.01144v1)

§§3–6 的样本由 25,204 过滤到 10,527；matching 口径下 BLIP-2 XXL 13.41%，相似度 baseline top-1 38.00%。仅对此样本与标签空间，不作自然 VQA 排名。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [Consistency-guided Prompt Learning for Vision-Language Models](https://arxiv.org/html/2306.01195v1)

§§3–4 表 3/7 完整 harmonic mean 80.48，去 adapter 80.02，去输入扰动 79.56；不是全因子独立贡献或跨任务无损，需另外计冻结参照与增强输入成本。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [Is Model Attention Aligned with Human Attention?](https://arxiv.org/html/2306.01220v1)

§§3–5 表 4，top-20 覆盖不足 50%、kappa 低于 0.2；扰动读出比自注意更接近人工词标，不意味忠实机制，也不拿人标作模型理由真值。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [MetaVL: Transferring In-Context Learning Ability From Language Models to Vision-Language Models](https://arxiv.org/html/2306.01311v1)

§§3–4 表 1：同 375M FrozenA 的 3-shot GQA 自动分数从 13.86 到 31.96，7B 比较并非全胜；人工判分与候选答案匹配分开，不签非 VQA 或少训练净收益。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [Data-Efficient French Language Modeling with CamemBERTa](https://arxiv.org/html/2306.01497v1)

§§3–5 同样本复做 MLM，NER/词性切片不单调，报告单模型约慢 30%；正文约 133B 与表 4 139B 口径未闭。Ch28 已分 loss 变更与端到端费用，不能把目标的独立贡献或 FLOPs 比例当实测。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [BabySLM: language-acquisition-friendly benchmark of self-supervised spoken language models](https://arxiv.org/html/2306.01506v1)

§§2–3 表 3/图 1–2 在 1,024h 长录音下 STELA 与随机基线近似；音素/文本不是相同前端，有声书不同于自然长录音。只保留测量与数据关系，不判能力不存在。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#new-bounded)。

### [Towards Selection of Text-to-speech Data to Augment ASR Training](https://arxiv.org/html/2306.00998v1)

§§2–4 表 1 固定 1.23M 条时，选择数据的 clean/other WER 2.97/8.09 对随机 3.21/8.63；表 4 去未见词有反退，不能把差额全归给声学质量。表 5 进一步省样本会损 WER；生成与选择费、各域回归须单算。只取数据筛选，不取合成实现。[确版证据](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)；[日期原件](../_sources/daily-20230606/DISCOVERY.md#cross-replace-sources)。

### [Confidence Intervals for Error Rates in Matching Tasks: Critical Review and Recommendations](https://arxiv.org/html/2306.01198v1)

§§3–6 图 3–5，以共享一端协方差解释朴素 Wilson 欠覆盖，稀有尾部也有 bootstrap 区间过宽；合成图 3 为 50 个实体、每个 5 个实例。只核统计协议，不用识别实施或对抗。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)。

### [Adapting an Unadaptable ASR System](https://arxiv.org/html/2306.01208v1)

§2.2、表 2–3，LibriSpeech 的自由改写有效，MGB WER 13.10→22.88；限制候选则为 12.71。把候选召回和外部 LM 成本并入，不能凭域内收益默认打开域外改写。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)。

### [Convex and Non-Convex Optimization under Generalized Smoothness](https://arxiv.org/html/2306.01264v1)

§§3/5，沿轨迹控制梯度不等算法执行 clip；定理 5.2 另需噪声矩和相应概率/步长，§5.4 有增长反侧。不从理论阶数推出实际 LLM 训练速度、学习率或数值稳定。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)。

### [Task-Agnostic Structured Pruning of Speech Representation Models](https://arxiv.org/html/2306.01385v1)

§§3–5，表 2 单 RTX3090，同 dev-clean 特征提取 91.87→46.08s；近参数量消融 67.78s。ASR 的 10.29 WER 对 dense 6.21，保留部署取舍，不称等质量。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)。

### [A Data-Driven Measure of Relative Uncertainty for Misclassification Detection](https://arxiv.org/html/2306.01710v1)

§4.2 表 2 的 ImageNet ResNet50 ECE .41→.03，FPR@95%TPR 51.7→53.0。正类为正确预测；不把统计改进当发布权限。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)。

### [Streaming algorithms for evaluating noisy judges on unlabeled data - binary classification](https://arxiv.org/html/2306.01726v1)

§§3–5、图 2 比较三个数据集，各 600 个训练样本，训练分区特征互不重合；可行代数解不等评估器独立，标签交换及同源相关不能靠输出投票消除。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#cross-bounded)。

### [Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/html/2104.06022v4)

v4 §4 表 4 Sequence 1.41×以 Universal 1.00 为分母；同表 Vanilla 2.94×。ASR/LM 已在 v3，不能称新增，不能写成较 Vanilla 快 41%。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#replace-bounded)。

### [Convergence of the Inexact Langevin Algorithm and Score-based Generative Models in KL Divergence](https://arxiv.org/html/2211.01512v2)

重置到同一 log-MGF 单位后，定理 1 公共条件的对应项相同；定理 2 的相应系数 v1 印 8/3、v2 为 8/27。仍有步长偏差与正则假设，不由分母归一推所有估计器更准。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#replace-bounded)。

### [FedPETuning: When Federated Learning Meets the Parameter-Efficient Tuning Methods of Pre-trained Language Models](https://arxiv.org/html/2212.10025v2)

对读 [v1 §4.4–4.5](https://arxiv.org/html/2212.10025v1#S4.SS4) 和 v2 §§4.5–4.6：本地轮数实验与 Dirichlet 0.1/1/10 的异质性对照在 v1 已有。v2 修改异质性主图为相对于 α=1 的变化并指出标签分布的 JS 距离，轮次图和解释更新。MNLI 与 RTE 不同向，但新图不证重跑，不给生产带宽或最佳本地轮数。以[独立版差复核](../_sources/daily-20230606/INDEPENDENT_REVIEW.md#原有-30-项逐项独立技术回执)为准，替换原「两项新增」判断。

### [Faith and Fate: Limits of Transformers on Compositionality](https://arxiv.org/html/2305.18654v2)

改图前后长度轴和读数相同，scratchpad 行 GPT4→GPT3，与 §3 的 GPT-3 fine-tune/GPT-4 few-shot 区分一致。不可写成 GPT-4 微调结果、模型间公平提升或新增实跑。 [确版证据与比较](../_sources/daily-20230606/EVIDENCE.md#replace-bounded)。

### [ODIN v1](https://arxiv.org/html/2306.01679v1#S3)

New #317。§§3–4 与图 5–8 按最慢 stage 的变动触发重切层段并回配，用单 Alder Lake 实测层耗时驱动多位置 CNN 模拟（4×8 核、4,000 请求），不是实测多节点 GPU。重平衡会序列化请求，ODIN 两设置平均 4/12 条，LLS 1 条；频繁扰动仍有长尾。只保触发、代价和恢复机制，不引用结果做 LLM SLO。

### [KALE v3](https://arxiv.org/html/2304.01016v3#S3)

Replace #512。对照 [v2](https://arxiv.org/html/2304.01016v2#S3) 表 1：NQ R@20 基线 79.86%，三条绝对召回仍是 75.04/71.69/73.32%。v2 三行错印 −8.08%，v3 更正为 −6.04/−10.23/−8.19%，是相对降幅，不是百分点。v3 明示 BERT-base；非重跑或新发，不改检索知识 owner。

### [Did You Read the Instructions? v1](https://arxiv.org/html/2306.01150v1#S3.SS2)

New #68。§3.1–3.2 在受测指令学习的开发任务中分别移除输出标签枚举和释义，另对照无定义、打乱定义及结构化元数据。Table 3 在未见标签组删枚举/删释义的变化为 −15.85/−6.09，已见组为 +0.12/−13.21；这里的“已见”按训练中出现过的整个 verbalizer 组合，并非相同任务。额外输入/输出说明删去对 T5-XL 仍约减 2 点。只据此提出应区分约束、释义和训练人口，不把文档长短写成跨模型规律；改写、元训练和未见集另验。

### [Egocentric Planning v1](https://arxiv.org/html/2306.01295v1#S5.SS2)

New #143。§§5.1–5.2 用预先声明的对象、动作前置条件/效果和感知产生的局部状态反复规划；现有符号模型不保证感知正确或真实动作可行。§8 Table 4 的 Valid Unseen 关闭故障恢复时 SR 40.11→27.31，而路径加权 SR 2.04→2.41，初始观测的成本也可能让两读数反向。感知错误与任务语言误读仍存在，只限 ALFRED 模拟和确定性动作模型；不写真实控制许可、泛化或端到端 VLA 结论。

### [PolyDiffuse v1](https://arxiv.org/html/2306.01461v1#S3)

New #230。§3 的排列歧义不会因架构可交换自动消失：去噪仍要对齐具体训练代表；按元素构造条件噪声，推理从外部提案表示出发，附录 B.3 用元素级 triplet 近似代替枚举全排列。Table 2 同一重跑 MapTR 加细化后，Chamfer mAP 59.3→59.7，带方向顺序的口径 43.8→49.0；从单阶段到双阶段多 10 次细化。机制修正已有提案而非发现全部实例，不外推实地安全、等费用或目标域外效果。

### [GANs Settle Scores! v1](https://arxiv.org/html/2306.01654v1#S4)

New #305。定理 3.2 把最优 f-GAN 生成器的条件写为分布对数分数差乘系数为零；约去系数仅在非零时成立，且数据与模型密度都需在该点为正。定理 4.1/引理 4.2 对适用核写积分或卷积形式，不是同一个逐点损失；§§5–6 的实作加入 score 估计与数值近似，不等于实际判别器最优。该读口解释理想条件下的关联，不推出有限网络训练必收敛、支持不重合时仍点态成立，或所有 GAN 都是扩散模型。

### [TIES-Merging v1](https://arxiv.org/html/2306.01708v1#S4)

New #333。§§3–4 Algorithm 1 对同一初始化形成任务向量，按绝对值裁剪，以剩余增量和的符号定方向，对符合方向的分量取均值；不是简单多数投票，也不是合并任意两个底座或因子坐标。§7.3 Figure 10 验证集 T5-base 74.5 降至省 Elect 73.1、省 Disjoint Mean 72.6、省 Scale 72.0，各部件不同；§7.4 Oracle 另用真实多任务模型的方向，不能当免训练改进。统计在有限任务/底座上，合并前的独立训练、阈值与倍率选择以及多任务回归都计费；不保最坏任务稳定或泛化。

### [Video Colorization v1](https://arxiv.org/html/2306.01732v1#S4.SS4)

New #342。§§3–4.4 把参考帧 latent 作为传播输入，在多个去噪步用不同遍历方向反复读相邻结果；另改视频解码器。Figure 5 固定旧 VQVAE 比参考传播方式，Figure 6 的双向/单向比较是定性；Table 2 的 31 人、15 条视频人评分开观感和时间一致性，不从偏好比例给单阶段因果或实时延迟。等待后帧、重复计算与额外解码皆有成本，不能当流式提交保证。

### [DocFormerv2 v1](https://arxiv.org/html/2306.01733v1#S3.SS2)

New #343。§3.2 将 encoder 的 OCR token→line 和 OCR token→grid 与 decoder 的 T5 式掩码恢复联训。Table 3 的 TabFact 83.2 对 UDOP 78.9，但预训数据 64M 对 11M；Table 10 同 small、1M 页且已有视觉和空间输入的组，加入 line 与 grid 后 DocVQA ANLS 70.5→73.0。单独的 Table 4 高分 87.84 还用了额外问答，去掉该数据是 87.2；不能用它度量局部头收益。依赖 OCR 及布局制备，不能当开放 VLM 结果。

### [CoCo-CroLa v1](https://arxiv.org/html/2306.01735v1#S4)

New #344。§§3–4 将同概念源语言与翻译语言分别生成 10 张，比较组内一致性与组间一致性；不是两个样本的像素对齐。Figure 6 组间对比的图像参考语言随模型用英语或中文，另一个 Wc 词图量始终用英语文本。Figure 6–7 读数绑定七语言、实体词筛选与 OpenAI CLIP ViT-B/32；自动翻译、词义和模板都是条件。要继续验多语生成，仍须另取人工同义、实际用途和测量不变性的证据。

### [Enhancing CLIP with CLIP v1](https://arxiv.org/pdf/2306.01669v1#page=4)

New #314。§3 把人标和伪标签按可用性分权；IFPL 迭代刷新固定数目的伪标签，GRIP 同时扩大集合。§4 表 1 同是 ViT-B/32、Flowers102 文本半监督，GRIP 83.60、CoOp 76.76；视觉无监督反低于零样本 CLIP（63.09 对 63.67）。不以这两行合成统一收益：不同设定可见的数据和评价不同，传导式设定可见未见类的未标图；重复生成标签、扩池和按类别筛选各有限制。限定为图像分类 prompt tuning 的取舍。

### [OMNI v1](https://arxiv.org/html/2306.01711v1#S3)

New #335。§3 用两种平滑时间尺度之差度量双向进展，再以语言模型过滤高进展任务；进展也可能来自遗忘回落，不等于难度。§4.2–4.3 的 Crafter 主实验均为 1 亿环境步、10 个种子，十五项作者界定的有趣任务中，按成功阈值达标的中位数分别是均匀 3、仅进展 9、联合筛选 14。附录 H 的 3,000 万步实验中，630 个有趣及无趣任务的平均成功率并未超过仅进展（0.31 对 0.32），不含另 1,023 个极难任务。目标和成功条件预先界定，语言模型只决定采样倾向，不验证生产目标、人工偏好或无界学习。

### [DDPS v1](https://arxiv.org/html/2306.01721v1#S3)

New #338。§3.2–3.4 以固定分割骨干的图像特征为条件；先训练最大噪声的首步，让后续训练使用首步预测再加噪，避免仅给真值掩码加噪。ADE20K 表 3(b) 同 DDPS-SF/MiT-B2/UNet-S 的真值加噪第 1→20 步 45.56→35.10 mIoU，自身首预测加噪 48.88→49.30；表 3(e) 在训练 100 步时用 2/20 步为 49.69/49.73。保留噪声输入失配和长迭代的边际收益，不将主表跨模型/预算差写成对通用扩散的因果结果。

### [A²MIM v4](https://arxiv.org/html/2205.13943v4#S5.SS2)

Replace #420。[v3 表 1–4](https://arxiv.org/pdf/2205.13943v3#page=7)已有 ResNet-50/ViT-S/B；v4 表 3 增加 ResNet-101/152/200 与 ConvNeXt-T/S/B，旧同号表实为 COCO/ADE20K。ImageNet-1K 的 300 epoch 指微调且两类 CNN 的配方不同；同一 ConvNeXt-T 上 A²MIM 82.5、SimMIM 82.1、SparK 82.7，并非通用机制胜过所有专用方法。只采用评价边界，不声称成效同算力或新机制首发。

### [BertNet v3](https://arxiv.org/html/2206.14268v3#S4)

Replace #430。[作者上传 v2 原稿](https://www.researchgate.net/publication/361633171_BertNet_Harvesting_Knowledge_Graphs_from_Pretrained_Language_Models)的 §4.1、表 2–4 已有 12 种人编关系与加权提示；表 3 的多提示/单一人工提示 0.73/0.60 不能记为新增。v3 §4.1、表 2 新列 487 种自动提名关系、122.2k 元组，作者报告人验接受率 65.3%，不和异协议的知识工程方法作排名；附录 E 一致性系数 0.27。由同一模型下不同提示保持一致也不等于外部真值，规模扩展不是自主事实保证。

### [ThinkSum v2](https://arxiv.org/html/2210.01293v2#S3.SS4)

Replace #439。[v1 §3 与附录 B](https://arxiv.org/pdf/2210.01293v1)已有按短语多次查询、外部概率聚合及提示附知识对照；v2 §3.4 表 4 增加两种 GPT-3 型号与逐步引导的对照。Known unknowns 在 davinci 上 CoT 0.70、ThinkSum 0.54，davinci-002 为 0.74 与 0.76；每种只有一个提示格式，且某任务因输出格式不能对齐，旧模型无 ThinkSum 分数。额外请求和汇总计算不可省略，不把该结果当通用工具或在线规划可靠性。

### [True Detective v2](https://arxiv.org/html/2212.10114v2#S4.SS4)

Replace #473。[v1 表 1](https://arxiv.org/html/2212.10114v1#S4.SS4)仅列两种 GPT-3.5；v2 增列 GPT-4，虚构推理选择题的直接答、自由逐步解释、提供作者参考解释三种条件分别为 0.27、0.38、0.83，随机 0.24。提供参考解释解决的是另一种任务；人均栏版本间由 0.43 变 0.47，不能用来判 GPT-4 追赶程度。固定题集缺足够泛化验证，不因增加预期内的高输入信息条件改书。

### [RefinedWeb v1](https://arxiv.org/html/2306.01116v1#S4)

New #50。§§3.1–3.3 将文档提取、启发过滤与模糊/精确去重分层；比较不能只看丢掉多少页。§4.3 表 5 的小型预训聚合中，OSCAR-22.01 过滤 52.7→52.3，独立去重到 55.6，合用 55.4；RefinedWeb 自身并无独立只去重的同表对照。§4.2 / 表 11 配对的 1.3B Pile 与 RW 同为 350GT，跨系列的更大模型不作同算力证明；附录 F.2 另保 Pythia 去重差值较小、补训练到同 token 数会改变重复暴露。[作者模型卡修订](https://huggingface.co/tiiuae/falcon-rw-7b/commit/c76827af3b028487a744cdee3ac62fd50e9a3932)只是关联工件，不自动是论文消融早稿。Ch27 已覆盖过滤重塑人口、去重改变训练权重与独立的污染检查，不再加一段同机制。

### [KL-guided Temperature v1](https://arxiv.org/html/2306.01286v1#S3)

New #141。§3 Fig.1/§4 Eq.3 以同一已采样前缀运行有源和无源两路，为有源 logits 提出随 KL 减小的温度；采下一 token 后同时回填两路，不是分别生成两个候选答案再择答。§6 Fig.6–7 的 PaLM-8B/62B QReCC 对照将自动 NLI attribution 与不同多样性口径分开；§7 Fig.8 的 MT5-XL XLSum 空输入未训练，KL 常偏大，Fig.9 是改训后的另一个条件，帮助较小。低 KL 也可能是基座原本已知，高 KL 不保证源为真或已采样答案由源支持。两路推理及额外协议均计费，不从作者的代理曲线批准线上事实或净速度。

### [MKOR v1](https://arxiv.org/html/2306.01685v1#S4)

New #320。§3.1–3.3 在 Kronecker 曲率近似下用秩一统计更新逆因子，MKOR-H 按损失改善速度决定转回一阶；更勤刷新以额外状态和通信换取减少陈旧因子误差，不等精确完整 Hessian。表 2 BERT-Large/SQuAD v1.1 的 LAMB／MKOR／MKOR-H 步数 1,536/1,000/600、F1 90.44/90.50/90.64；表 3 不同 GLUE 口径，MKOR 1,500 步是 7.88 小时而 LAMB 1,563 步 7.97 小时，不能沿用 600 步时的加速倍率。附录 §7.7 正文对 BERT-Large 给 A100，而表 6 的 Wikipedia 行为 V100；不补造相同硬件或推出新模型净速。Ch28 的预条件状态/刷新及收敛与成本分账足以承接，保留此实证分歧为仅报告。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- [Centered `2306.01610v1`](https://arxiv.org/html/2306.01610v1#S3.SS2)的 §3.2 两种计算不等价；表 4 只保留为所报数字，不授机制或性能结论。取得能绑定 v1 实验的实现或官方勘误，才在 §4 定点重开。
- [逐机构的已核范围与重开条件](../_sources/daily-20230606/INDEPENDENT_REVIEW.md#机构批次与恢复条件)分别区分可见 feed、年粒度目录、当前回填列表和后期具名工件。只在取得相应的同期具日目录、作者公告或可验证同版工件时定点重开。腾讯仍按用户暂停，未恢复备用入口。
- arXiv 缺少的专类原始回放不由 CS 宽榜替代；只有找到可归本窗、与约定主题相关的具名线索及当期分类页或对应公告邮件时才局部重开。Cross #348 的日期已由 eess 原榜关闭，不重复查。

## 6. 复核

复核者：Mill（整日非作者）；Wegener（仅四项非作者差额）
结论：通过

[独立整日回执](../_sources/daily-20230606/INDEPENDENT_REVIEW.md#最终整日独立验收通过)核对 14 个每日来源、50 个精确版本的 §3/4 衔接与日期、分层抽检和重要修订、5 处 Books 实际写后。最后三项的对照边界已分别校准；[#503 展示性版差的排除](../_sources/daily-20230606/INDEPENDENT_REVIEW_NEW_DELTA.md)另有非作者回执。保留项不计证据或覆盖；未见其它可执行未决项。V3 机械检查不替代此语义复核。
