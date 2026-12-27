# Daily Research — 2023-06-01

**规范：** V3
**窗口：** 2023-05-31 ～ 2023-05-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:36:11+08:00

## 1. 结论

已恢复 5 月 31 日的 arXiv 公告。本次验收范围为 52 个候选家族（40 个首次公开、12 项重要修订），不包括 §5 中两笔仅保留原日期和题录的历史记录。DIDACT 与 PRM800K 首份可核正文仍归下一窗；4 个 Cross v1 的首发区间跨窗，单独隔离，不计候选。补入 Ch24 的中断交付与随机退化下条件均值两处正文均已写后通过；整日结论见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 实取 1,459 条，检查 05-27～06-04 日期字段；05–06 月的 9 条统一为 PDT 午夜。定点恢复过程监督原稿与原站回放，两份可核正文在北京 06-01 | 已检查 | 本检查限上述日切片和具名原件；更早同内容原件尚未见 |
| SRC-ANTHROPIC | 实取 [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news)；[05-27](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)与[06-09](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research)旧 Research 列表交叠，后者最近具名条目 Circuits Updates、Interpretability Dreams 均为 05-24，目标日无新列项 | 已检查 | 限同期公开 Research 列表与相关具名入口 |
| SRC-GOOGLE-AI | [Research 5 月博客档](https://research.google/blog/2023/05/)的 DIDACT 归北京 06-01；[DeepMind 新闻第 11 页](https://deepmind.google/blog/page/11/)跨过本窗。PaLI-X 和 Gboard 与 arXiv 去重。已恢复历史出版索引壳，见[入口记录](../_sources/daily-20230601/DISCOVERY.md#机构历史入口) | 受阻 | 该历史索引的 JSON 在原站及归档重放均为 404；只有同期论文索引或精确的具日文章可补证，不以博客代论文目录 |
| SRC-META-AI | 实取 [Research](https://ai.meta.com/research/) 首页及 [06-02 FAIR 研究入口回放](https://web.archive.org/web/20230602181045id_/https://ai.facebook.com/research/)；[同期 Newsroom 检查](../_sources/daily-20230601/DISCOVERY.md#续跑机构具名恢复) 5 项均不在北京窗 | 受阻 | Newsroom 结果不能代替 FAIR 同期带日期的研究结果页 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/)、[近窗通义产品页](https://web.archive.org/web/20230601002105id_/https://tongyi.aliyun.com/)、[04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)及[作者仓 News](https://github.com/QwenLM/Qwen#news) | 受阻 | 04-11 产品与 08-03 权重/技术说明是不同事件；近窗页只得壳 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)及 [DeepSeek-Coder 作者仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)；仓创建字段为 2023-10-20 UTC，不是模型首次公开字段 | 受阻 | 缺可界定 05-31 的同期机构入口或官方成立/公开时间档案 |
| SRC-MOONSHOT | [官方里程碑](https://www.moonshot.cn/)记 2023 年春成立、同年 10 月 Kimi 亮相；另查 [Kimi Platform Blog](https://platform.kimi.com/blog) 与[变更说明](https://platform.kimi.com/blog/posts/changelog) | 受阻 | 产品首发窗外；缺 5 月机构公开研究的同期目录 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停；[既有机构记录](../_sources/daily-20230601/DISCOVERY.md#机构历史入口)保留，不新查 | 受阻 | 等用户明确解除暂停，不算已覆盖 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和 [ChatGLM-6B 原仓](https://github.com/zai-org/ChatGLM-6B)；05-27～06-04 UTC 默认分支 API 只有两条 05-28 合并，均在窗前 | 受阻 | 原仓不足以替代同期机构研究目录 |
| SRC-BYTEDANCE-SEED | [2023 目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 英文 11/12，按 token 0→10 到末页仍是相同 11 项。中文两页无实体但总量为 12；博客接口为 0。相邻可见项是 05-25 Efficient Neural Music Generation、06-13 PolyVoice | 受阻 | 当前分页已走完；缺旧目录第 12 项的可识别实体或具名同期公开原件 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[二季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)、[官方平台历史说明](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)；5 月内测口径非具日技术发布，05-27～06-04 UTC 原仓默认分支无更新，[06-26 技术演讲](https://cloud.baidu.com/news/news_a0af97bc-e5c3-4503-907e-a73b3e26a4eb)另计 | 受阻 | 需当时具日的公开技术原件，不把内测月份赋给 05-31 |
| SRC-XIAOMI-MIMO | [MiMo 发布仓](https://github.com/XiaomiMiMo/MiMo)和[小米一季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将该模型线的公开起点放在 2025 年 | 不适用 | 此判断限 MiMo 来源 |
| SRC-MINIMAX | [官网 Blog](https://www.minimax.io/blog)和[官方历史里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)，abab5.5 发布仅到 5 月，Talkie 仅到 6 月 | 受阻 | abab5.5 缺同期具日技术发布原件；签约不是正文公开 |
| SRC-ARXIV | [官方 CS 日榜原响应回放](https://web.archive.org/web/20230531010324id_/https://arxiv.org/list/cs/new)明记 05-31，单页 868 条（New 518、Cross 68、Replace 282）；窗尾回放同序。按登记主题筛 New/Cross/Replace、对读具名修订，独核抽样见 §6。 | 受阻 | 仅限已恢复的 CS 主题切片；4 个 Cross 的主分类首发日期仍跨窗。只用 §5 指定同版公告或原始公开证据重开，不外推全分类无遗漏。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ReWOO](https://arxiv.org/html/2305.18323v1) | 2023-05-31 | 计划写出待填的证据引用，执行器依次解析依赖，最后统一消费观测。2 + 2 + 3 = 7 | 深入完成 | 整合 `AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#replanning-的触发条件) |
| [Tuning Models of Code with Compiler-Generated Reinforcement Learning Feedback](https://arxiv.org/pdf/2305.18341v1) | 2023-05-31 | 用诊断位置近似限制反馈所及的生成轨迹，并以参考程序相似度约束分布。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定独立 Java 程序和编译条件 |
| [SlimFit](https://arxiv.org/html/2305.18513v1) | 2023-05-31 | 冻结计划与剩余激活的压缩、调度联合决定微调峰值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：BERT/ViT 的配置展示工程取舍 |
| [PaLI-X](https://arxiv.org/html/2305.18565v1) | 2023-05-31 | OCR 与图像分类的协同预训练增强视觉编码所保留的细粒度信息。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视觉问答消融按原评测范围保留 |
| [Diff-Instruct](https://arxiv.org/html/2305.18455v1) | 2023-05-31 | 共同加噪后比较教师与学生的边缘分布，以学生自产样本估计其 score 并蒸馏。2 + 2 + 3 = 7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [Federated Learning of Gboard Language Models with Differential Privacy](https://arxiv.org/html/2305.18465v1) | 2023-05-31 | 将设备参与上限和轮距落到实际出勤及会计，暴露规模、吞吐和隐私的依赖。2 + 2 + 3 = 7 | 深入完成 | 整合 `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#differential-privacy-先定义被保护对象再选择机制) |
| [Test-Time Training on Nearest Neighbors](https://arxiv.org/pdf/2305.18466v1) | 2023-05-31 | 检索结果用作本次参数更新的样本，下一实例开始前还原模型状态。2 + 2 + 3 = 7 | 深入完成 | 整合 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#外部知识放在哪里是-workload-dependent-branch) |
| [Contextualized World Models](https://arxiv.org/html/2305.18499v1) | 2023-05-31 | 无动作视频的上下文与动态走不同解码路径，迁移时再接入下游动作。2 + 2 + 3 = 7 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) |
| [Grammar Prompting](https://arxiv.org/html/2305.19234v1) | 2023-05-31 | 先预测任务使用的子语法，再生成程序，约束执行与子语法选择单独比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留指定 DSL 及 API 协议下的结果 |
| [Intriguing Properties of Quantization at Scale](https://arxiv.org/html/2305.19268v1) | 2023-05-31 | 量化方式固定后，未量化得分接近的模型仍可因预训练配方不同而产生不同退化。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#量化前可以训练-gauge而不改写原-objective) |
| [Likelihood-Based Diffusion Language Models](https://arxiv.org/html/2305.18619v1) | 2023-05-31 | 在可学词向量上做连续扩散，用变分界和末端词表解码比较文本似然，训练与采样预算随之分开。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [GPT4Tools](https://arxiv.org/html/2305.18752v1) | 2023-05-31 | 用合成指令训练工具选择及参数生成，保留按工具划分的泛化对照和指标代理边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具选择、参数匹配与实际执行分别验收 |
| [Emergent Modularity in Pre-trained Transformers](https://arxiv.org/html/2305.18390v1) | 2023-05-31 | 对已训练的稠密层划分功能组，实证检验组级行为及其随 checkpoint 的稳定性。2 + 1 + 3 = 6 | 标准完成 | 仅报告：保留表征观察及与原生路由的比较边界 |
| [Efficient Storage of Fine-Tuned Models via Low-Rank Approximation of Weight Residuals](https://arxiv.org/html/2305.18425v1) | 2023-05-31 | 先全量微调再压缩权重增量，成本从训练时的低秩约束转到产物压缩和恢复。2 + 2 + 3 = 7 | 深入完成 | 整合 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#merge-与动态-adapter-是两种资产策略) |
| [CrypTransformer](https://arxiv.org/html/2305.18396v1) | 2023-05-31 | 用隐私计算的非线性开销反向决定模型算子，在同一后端核通信和质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测两方协议、连接和模型的设计对照 |
| [Baselines for Identifying Watermarked Large Language Models](https://arxiv.org/html/2305.18456v1) | 2023-05-31 | 评价模型级水印存在性时，分别声明可见输出、置信度和非水印版本变化。2 + 2 + 2 = 6 | 深入完成 | 仅报告：按单一水印机制和原观测权限限定 |
| [RobTest](https://arxiv.org/html/2305.18503v1) | 2023-05-31 | 在共享测试构造下按能力比较，并分开样本有效性、平均表现和最差表现。2 + 2 + 2 = 6 | 深入完成 | 仅报告：分类器和受测扰动制度下的稳健性 |
| [MiniSUPERB](https://arxiv.org/pdf/2305.19011v1) | 2023-05-31 | 用预先计算的表征和任务子集加快比较，并同全榜验证模型排名保留程度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部任务的排名近似和额外表征存储 |
| [UniDiffuser v2](https://arxiv.org/html/2303.06555v2) | 2023-05-31 | 重要修订，新增跨范式效率对照和条件；不重复评分 | 深入完成 | 仅报告：不同任务范围且训练硬件有差异，保留局部成本对照 |
| [NaturalSpeech 2 v3](https://arxiv.org/html/2304.09116v3) | 2023-05-31 | 重要修订，新增语音转换、增强分支和 TTS 消融；不重复评分 | 深入完成 | 仅报告：新增任务限演示，量化仍限 TTS |
| [Few-shot Fine-tuning vs. In-context Learning v2](https://arxiv.org/html/2305.16938v2) | 2023-05-31 | 重要修订，正文将 Pythia 微调 checkpoint 的选择条件从域外改为域内，两种结果已在 v1；不重复评分 | 深入完成 | 仅报告：记录原有证据的正文口径调整 |
| [Do Large Language Models Know What They Don't Know? v2](https://arxiv.org/html/2305.18153v2) | 2023-05-31 | 重要修订，纠正正文中 GPT-4 结果的指标名称；不重复评分 | 深入完成 | 仅报告：本次增量限图 3 对应说明 |
| [Are You Copying My Model? v2](https://arxiv.org/html/2305.10036v2) | 2023-05-31 | 重要修订，纠正水印检验统计量的范围；不重复评分 | 深入完成 | 仅报告：范围影响解释，报告的实验数值未改 |
| [LLMs and the Abstraction and Reasoning Corpus](https://arxiv.org/html/2305.18354v1) | 2023-05-31 | 用对象表示和几何变换使表示对推理成绩的影响可测。2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部对象抽取的受限任务对照 |
| [Knowledge-Augmented Reasoning Distillation](https://arxiv.org/html/2305.18395v1) | 2023-05-31 | 让学生在训练和推理都读外部证据，比较检索语言模型与增参数。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部知识任务，不升级为规模替代律 |
| [Conformal Prediction for Multi-Choice Question Answering](https://arxiv.org/html/2305.18404v1) | 2023-05-31 | 同模型同任务协议下换校准学科，测名义预测集合覆盖失效。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#预测集合的覆盖来自构造和假设不来自分布名称) |
| [ANPL](https://arxiv.org/html/2305.18498v1) | 2023-05-31 | 将人工可编辑的数据流与模型填写的模块分离，局部重编译和追踪可单独比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告：交互成本及任务范围有限 |
| [VAST](https://arxiv.org/html/2305.18500v1) | 2023-05-31 | 分模态成文后再组合，比较不同文本与训练/测试模态子集。2 + 2 + 2 = 6 | 标准完成 | 仅报告：视听字幕数据与组合策略的局部对照 |
| [Data-free Quantization for Diffusion Models](https://arxiv.org/html/2305.18723v1) | 2023-05-31 | 按去噪时间分组校准并拆出校准样本时间选择。2 + 2 + 2 = 6 | 标准完成 | 仅报告：测量生成质量，未建立生产延迟收益 |
| [Scalable Performance Analysis for Vision-Language Models](https://arxiv.org/html/2305.18786v1) | 2023-05-31 | 在已有探针任务上量化词汇特征与错误的关联，补足只看总体准确率。2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关性线索，不是控制干预 |
| [AlphaBlock](https://arxiv.org/html/2305.18898v1) | 2023-05-31 | 固定低层控制器和步数，检验高层重规划频率的改进与延迟取舍。2 + 2 + 2 = 6 | 标准完成 | 仅报告：积木仿真，真实演示不计总体胜率 |
| [Nested Diffusion Processes for Anytime Image Generation](https://arxiv.org/html/2305.19066v1) | 2023-05-31 | 同一预训练模型将去噪拆作内外步，单独比较提前停止的可用性与终态质量。2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 中断时可交付的预览](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#跨分辨率-draft-需要显式-semantic-lock)，写后通过 |
| [Divergent Thinking through Multi-Agent Debate](https://arxiv.org/html/2305.19118v1) | 2023-05-31 | 对比自反思与有判定者的异议协议、迭代停止和角色偏置。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同预算与异构判定偏差未隔离 |
| [Generating with Confidence](https://arxiv.org/html/2305.19187v1) | 2023-05-31 | 区分输入期望性能和已生成答案的置信排序，同时比较筛选与换答案。2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结采样及语义判断协议的局部证据 |
| [Preserving Pre-trained Features Helps Calibrate Fine-tuned Language Models](https://arxiv.org/html/2305.19249v1) | 2023-05-31 | 用辅助 MLM 和其他保留预训练特征的手段对比微调后的准确性与校准。2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定分类器和迁移域，不据 ECE 证明表征因果 |
| [Scaling Data-Constrained Language Models v2](https://arxiv.org/html/2305.16264v2) | 2023-05-31 | 重要修订：新增可表示过量训练反退的备选拟合及 Galactica 外推；不重复评分 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账)，只保留实质修订边界 |
| [RLHF: Learning Dynamic Choices via Pessimism](https://arxiv.org/html/2305.18438v1) | 2023-05-31 | 在动态人类选择模型下区分奖励识别与保守离线策略改进。2 + 2 + 3 = 7 | 深入完成 | 仅报告：仅保留模型内的参考动作识别思路；同一特征的两项假设有冲突，不采策略保证 |
| [Approximation theory of transformer networks](https://arxiv.org/html/2305.18475v1) | 2023-05-31 | 用关系正则性给出可逼近率，对比注意力和循环模型归纳偏好。2 + 2 + 3 = 7 | 深入完成 | 仅报告：有限序列和指定模型族的逼近刻画，非训练或长度泛化律 |
| [Strategic Reasoning with Language Models](https://arxiv.org/html/2305.19165v1) | 2023-05-31 | 以分解的状态、价值与信念示例检验迁移到新游戏规则。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控矩阵游戏与议价协议 |
| [Ambient Diffusion](https://arxiv.org/html/2305.19256v1) | 2023-05-31 | 用额外破坏构造自监督目标，处理只有破坏观测而无干净训练样本的条件。2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 条件均值的观测资格](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先辨认-clean-端点再讨论观测后的恢复)，写后通过 |
| [Learning without Forgetting for Vision-Language Models](https://arxiv.org/html/2305.19270v1) | 2023-05-31 | 增量阶段冻结旧投影、增加新投影，联合测试旧类和零样本保留。2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务增长开销和原评估协议 |
| [LibriTTS-R](https://arxiv.org/html/2305.18802v1) | 2023-05-31 | 音质恢复不换话者和文本，提供训练数据修复的配对比较。2 + 1 + 2 = 5 | 标准完成 | 仅报告：语音自然度与恢复瑕疵分别记录 |
| [Adapting Multi-Lingual ASR Models for Handling Multiple Talkers](https://arxiv.org/html/2305.18747v1) | 2023-05-31 | 时间戳与多说者序列共同训练，使 WER 和说者计数可分别验。2 + 2 + 2 = 6 | 标准完成 | 仅报告：重叠语音和迁移协议的局部对照 |
| [Investigating model performance in language identification](https://arxiv.org/html/2305.18925v1) | 2023-05-31 | 区分语段级误差与整条录音的语言比例，验证汇总 EER 遗漏的偏差。2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定代码切换语料和聚合目标 |
| [Sample Complexity of Self-Supervised Image Reconstruction](https://arxiv.org/html/2305.19079v1) | 2023-05-31 | 在无偏梯度情形区分最优点和梯度方差带来的额外数据成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定噪声、估计器及自然图像对照 |
| [Semantic Information for Distilled Audio SSL](https://arxiv.org/html/2305.19184v1) | 2023-05-31 | 以音频层位诊断及带文字的学生对照，检验小学生失去的语义线索。2 + 1 + 2 = 5 | 标准完成 | 仅报告：情感任务、转写与语音开销不能混算 |
| [Dynamic Masking v2](https://arxiv.org/html/2203.13151v2) | 2023-05-31 | 重要修订：把在线遮盖选择扩到持续预训练并比较通用 MLM 与下游得分；不重复评分 | 深入完成 | 仅报告：选参顺序和比较指标依赖原协议 |
| [Data Level Lottery Ticket Hypothesis for Vision Transformers v3](https://arxiv.org/html/2211.01484v3) | 2023-05-31 | 重要修订：删除用于解释架构和计算外推的附录对照；不重复评分 | 深入完成 | 仅报告：缩窄确版支持，不把证据删除当实验反证 |
| [Tighter Bounds on the Expressivity of Transformer Encoders v2](https://arxiv.org/html/2301.10743v2) | 2023-05-31 | 重要修订：补表达到逻辑的转换规模与架构变种的限定；不重复评分 | 深入完成 | 仅报告：模型类和数值假设，不作实际推理性能保证 |
| [Multi-Source Diffusion Models v3](https://arxiv.org/html/2302.02257v3) | 2023-05-31 | 重要修订：弱监督和 likelihood 的新对照改变结果方向；不重复评分 | 深入完成 | 仅报告：同数据上的配置比较，不当作单因素因果结论 |
| [Feature Likelihood Score v2](https://arxiv.org/html/2302.04440v2) | 2023-05-31 | 重要修订：增加变换复制、类覆盖与样本量的受控检查；不重复评分 | 深入完成 | 仅报告：特征/样本协议内的生成评价，不作隐私证明 |
| [Hierarchical Pre-trained Language Model v2](https://arxiv.org/html/2305.14571v2) | 2023-05-31 | 重要修订：增加大规模版本及 BERTLarge 的局部结果；不重复评分 | 深入完成 | 仅报告：未训练完的 QA 对照与原评估范围 |

## 4. 证据与知识整合

### [ReWOO](https://arxiv.org/html/2305.18323v1)

[05-29 作者 GitHub 原响应](https://web.archive.org/web/20230529054706id_/https://github.com/billxbf/ReWOO)已公布实现和摘要。05-31 是本次查到的首份论文正文，本窗采用的是正文提供的实验与局限。v1 §2 的 Planner 写出结果引用，Worker 按依赖代入回执，Solver 汇总。表 2 的 1,000 道 HotpotQA 用 gpt-3.5-turbo、相同两个工具和同为六个提示示例。ReAct → ReWOO 的平均 token 为 9,795.1 → 1,986.2，Accuracy 为 40.8 → 42.4（+1.6 个百分点），Exact Match 为 32.2 → 30.4。调用时延、硬件、精度及并发在该对照中未披露。§4 用 ALFWorld 的未知物体位置说明，新观测改变可选动作时，预先枚举路径会触及边界。Ch79 据此补入依赖预排与事件触发重规划之间的条件。

### [Tuning Models of Code with Compiler-Generated Reinforcement Learning Feedback](https://arxiv.org/pdf/2305.18341v1)

v1 §3 用编译诊断近似定位受罚部分，判别器读生成和参考程序。§4–5 在 CodeGen/CodeT5 的 Java MBJP 和 MathQA 分别看编译、运行和测试通过。Fig. 6–8 中固定和联合训练判别器的差距随任务变化。训练程序无自定义依赖，静态分析耗时，编译通过后的语义正确性仍依赖执行测试。当前证据作为编译诊断进入训练的局部实现保留。

### [SlimFit](https://arxiv.org/html/2305.18513v1)

v1 §4–6 按更新幅度安排动态冻结，仍传递输入梯度，部分激活要继续保留或压缩。§7 表 3 的 SQuAD 2.0、BERT、batch 128 中，报告总显存从基线两张 V100 32 GB 上的 58.5 GB 降至 19.1 GB，指标均为 74.0。§9 表 5 的 CoLA 耗时从 251 秒变为 281 秒。显存收益和运行时间分别验收，证据限所列 BERT/ViT 设置。

### [PaLI-X](https://arxiv.org/html/2305.18565v1)

v1 §3.3 先冻结视觉编码器，在 224×224 训练，然后收窄目标并逐级提高输入分辨率。附录 B.8 表 22 的 mT5-base + ViT-22B OCR 对照中，在两侧均无 task indicator 的验证集上，ST-VQA 42.6 → 47.0，TextVQA 36.1 → 38.9。这里采用 224×224 预训练和 448×448 微调。局部消融可定位该配方的 OCR 条件，55B 主模型的整套收益仍需专门控制。

### [Diff-Instruct](https://arxiv.org/html/2305.18455v1)

v1 §3 的算法 1 交替拟合学生加噪分布的 score，并根据它和冻结教师 score 的差异更新可微生成器。两侧经同一扩散后比较各噪声时刻的边缘 KL。§4 在 CIFAR-10 的无条件 FID 仍逊于使用真实数据的 consistency distillation；表 4 的 GAN/ADA 分支 FID 改善，IS 轻微退步。Ch24 原先已有两个 score 的分工，本次补入共同加噪和积分目标的原因，以及辅助估计、最终质量和使用可用训练数据的边界。

### [Federated Learning of Gboard Language Models with Differential Privacy](https://arxiv.org/html/2305.18465v1)

v1 §2.2 图 4 和附录 A 将客户端冷却时间映射为实际观察到的最小轮距，并限制设备参与总次数。地区可用设备和达到报告目标的速度改变实际轮距，所以配置的计时器不能直接充当隐私会计量。§3 表 1 的设备级 zCDP 和线上效用绑定对应语言、基线与配置，SecAgg 只用于两项。保证覆盖遵守参与约束的客户端和单次训练，超参调试另计。Ch72 原先已解释记录和用户邻接，本次补入设备参与调度怎样进入这一会计条件。

### [Test-Time Training on Nearest Neighbors](https://arxiv.org/pdf/2305.18466v1)

v1 §3 对每个测试实例用近邻文本临时更新基座，评价后复位。原方案需要检索、梯度计算与状态隔离。§4.1 和附录用测试序列前半检索、后半评价，以减少目标信息进入检索；作者报告相对各自基线的 bits-per-byte 由未分割协议约 82% 变为拆分约 83%。§4.2 中动态评价在部分任务更好。Ch76 已有上下文、预计算 KV 和逐文权重，本次补入临时在线更新、恢复与可见性对照，效果停在似然评估。

### [Contextualized World Models](https://arxiv.org/html/2305.18499v1)

v1 §4 图 2–3 将参考帧的上下文提供给重建解码器，变化部分留给 dynamics。下游迁移加入动作标签，直接证据来自仿真控制。§5.2 图 5 比较预训练、拼接替代 cross-attention 和双奖励预测变化。Meta-world 六项中五项样本效率优于 vanilla 对照，dial-turn 两路均未解，SSv2 小子集已有接近全量的表现。Ch25 原先已有无动作视频与动作条件的阶段交接，本次补入解码侧参考帧旁路，以及迁移效果的实证边界。

### [Grammar Prompting](https://arxiv.org/html/2305.19234v1)

v1 §3 区分模型选择最小 BNF 子语法、用 Earley 限制生成与程序语义检查。§4.1 表 1 的 Codex GeoQuery 32-shot 执行为 81.5（普通提示）、87.5（语法提示）、88.9（施加约束）、96.1（真值子语法）。附录 A.1 表 7 的受限生成在作者 API 协议下增加成本；合法程序依旧可能使用不合需求的函数。结果限语义解析和该对照，保留于日报。

### [Intriguing Properties of Quantization at Scale](https://arxiv.org/html/2305.19268v1)

v1 §3–4、图 2–3 和附录表 4–5 将从头训练的配方变化与固定量化方式配对。6B、无梯度裁剪的表 5 中，weight decay 为 0.1 与 0.001 的实验在作者 W8A8 协议下分别退化 0.09% 和 1.36%。Dropout、裁剪和训练数值格式也影响结果。52B 用选出的联合配方训练，附录表 4 八项任务的平均为 FP16 77.31、W8A8 77.39、W4 73.72。引言与 §4 对 52B W8A8 的差额表述不一致，采用上述表格单元定位原指标，且 52B 未对各超参做全因子对照。训练和评测分别使用 TPU v4 与 A100，质量表不能推出运行加速。Ch28 已将预训练中的分布形成、只更换量化表示和实际低位执行分别验收，本次作为该界面的早期配方证据保留。

### [Likelihood-Based Diffusion Language Models](https://arxiv.org/html/2305.18619v1)

v1 §2–5 在学习出的词向量上施加高斯噪声，以变分下界和末端离散词表解码闭合文本似然，学习噪声日程以降低估计噪声。§6.1 表 2 使用作者重跑的滑窗与可逆反词元化流程，1B Plaid 在六个集合的报告值均优于 GPT-2 124M，但均落后于 GPT-2 345M。§5.2 的约 64 倍是等损失拟合下排除 embedding 和 projection 的训练计算比值；§6.2 展示样本采用长度 1,024 与 4,096 个采样步。Ch24 已在连续与离散文本扩散的规模对照中区分历史计算拟合、训练预算和样本质量，本次提供历史原口径，不能推出相同采样计算下的排序。

### [GPT4Tools](https://arxiv.org/html/2305.18752v1)

v1 §§3.3–4 以 gpt-3.5-turbo 为监督数据的生成器，对 Vicuna-13B 做 LoRA 微调，工具划分为 23 个已见和 8 个未见。§4 表 2 的未见工具 SR 从 26.2% 到 90.6%。判据要求工具决策和名称一致、参数匹配分数大于 0.5；参数可用路径后缀或 BLEU 打分，双步骤两次都须通过。指标是结构化调用与参考的匹配率，缺少实际工具产出、权限或交付的对照，保留于该合成监督协议。

### [Emergent Modularity in Pre-trained Transformers](https://arxiv.org/html/2305.18390v1)

v1 §§4–6、表 1 和图 4 比较 Switch 的原生稀疏专家、T5 稠密前向中的事后功能组与相关对照。T5 并未用这些组改写前向。作者以相邻 checkpoint 的可预测性分数分布之间的 Spearman 相关达到 0.9 衡量稳定时间，所测功能组约在总步数的 15% 过阈值，按神经元看约为 75%。这是特定组定义、语料及步数下的表征证据。对照没有从稠密模型取得路由、负载均衡或真实省算证据。

### [Efficient Storage of Fine-Tuned Models via Low-Rank Approximation of Weight Residuals](https://arxiv.org/html/2305.18425v1)

v1 §§4–5 从完整微调得出的 `ΔW` 分离共享基座，对残差截断分解，用低位存因子并保留高精度奇异值。表 1 的 RoBERTa-Large、GLUE 重实现中，完整微调为 1.36 GB、综合指标 89.4；rank 256 的 4-bit ERE 资产为 84 MB、89.2；rank 8 同位宽为 3.9 MB、80.3，其中 MNLI 从 90.1 降至 47.7。容量是增量文件，需要同一基座，综合指标混合不同任务度量。矩阵重构预算及文件容量不直接约束任务误差、训练峰值或在线时延。Ch30 已把这条一次付全量微调成本的路径放入基座与变体的发布比较，说明恢复所需的版本条件及逐任务质量验收。

### [CrypTransformer](https://arxiv.org/html/2305.18396v1)

v1 §2.3 给出两方私有推理的威胁假设，§3–4 把高代价的非线性算子放到训练和推理联合选择。§4.3 表 2 对 RoBERTa-base 的私有推理报告，相对同一 Iron 后端原模型，选定修改下时间约下降至原来的 1/4.8、通信量下降至约 1/5.6。图 3 的完整私有推理准确率对照使用 BERT-Tiny 和三组分类数据。模型、后端和网络条件绑定该结果，尤其不能用小模型的效用结果给其他语言模型或主动攻击者假设背书。

### [Baselines for Identifying Watermarked Large Language Models](https://arxiv.org/html/2305.18456v1)

v1 §4–5 和图 4 的实测限 Kirchenbauer 类水印，任务是审计一个模型是否表现出水印信号。支持的观察权限从概率分数到较完整 logits 不等。§4 同时观察到普通模型版本或后训练也会改变输出分布，因此应在同版本、同数据与同可见字段下校准误报。模型级信号、单条文本归属和是否获得相应许可需要不同证据。

### [RobTest](https://arxiv.org/html/2305.18503v1)

v1 §2–4 先定义能力与扰动强度，对变动后是否仍保持原任务标签进行检查，再分开汇报平均和最差表现。图 4、8、9 对受测 RoBERTa-base/large 在 SST-2、AG News、Jigsaw 做配对比较。模型排序可随能力或平均/最差口径改变。有效性仍依赖选定规则、评分器和题群，效果限分类任务。

### [MiniSUPERB](https://arxiv.org/pdf/2305.19011v1)

CS Cross 第 568 项。首公开依据由 eess.AS 精确 v1 的提交、同 DOI 的登记上界与日榜交叉印证，见[发现记录](../_sources/daily-20230601/DISCOVERY.md#待续)。v1 §5 表 2–4 把预计算的自监督表示与任务子集一起用于候选排序。两任务与 Paper 榜的排序相关是 0.954，与 Challenge 榜为 0.918，四任务与 Challenge 榜为 0.982。约 97% MAC 降幅仅适用所选任务，表征存储在较大 ASR 配置上可达 354 GB。低成本筛选适合减少尝试，最终决策仍须根据目标任务验证排名并计表征计算和保存。

### [UniDiffuser v2](https://arxiv.org/html/2303.06555v2)

对照 [v1](https://arxiv.org/html/2303.06555v1) 和 v2，后者增加附录 H 表 4。按表注的单张 A100 80 GB、10 样本、25 去噪步，UniDiffuser 为 19.77 秒和 48.30 GB，Stable Diffusion 为 25.43 秒和 67.83 GB，Versatile Diffusion 为 23.89 秒和 76.53 GB。对照来源含官方实现或论文，完整执行图、批处理和精度口径披露有限。v2 §6.1 的主质量实验使用 50 步，不能直接和 25 步延迟绑定。报告的训练小时也分别使用 A100 80 GB 和 40 GB。修订增量是资源评价，同一 Transformer 拟合边缘、条件和联合分布的机制 v1 已有。

### [NaturalSpeech 2 v3](https://arxiv.org/html/2304.09116v3)

对照 [v2](https://arxiv.org/pdf/2304.09116v2#page=13)，v3 §5.7 新增用来源信号提供初始 latent 和用目标条件重建的两类扩展。增强演示有相同背景噪声的来源与参考，并另需干净参考。这两类证据是作者演示，表 8 的新增相似度结果仍属原 16 条 TTS 样本。v3 §5.5 表 9／附录 E 新增消融，删 duration/pitch prompt 后，合成语音与提示语音的音高均值差从 10.11 增至 21.69。删除 diffusion prompt 则未收敛。附近正文混写两者，本次以表格释义为准。现有对照不足以把原 TTS 质量或可迁移性推到新增任务，因此保留于日报。

### [Few-shot Fine-tuning vs. In-context Learning v2](https://arxiv.org/html/2305.16938v2)

在 [v1 的 §4.3 与附录 C](https://arxiv.org/html/2305.16938v1#S4.SS3)，Pythia 的 RTE 16 样本、十个数据 seed 以及域内和域外两种选择协议已经存在。独立对读确认 v2 将原附录的域内选择 25 项逐格移作表 2，把原正文的域外选择移到附录。以相同规模 FT 减 ICL 的 HANS 差额为例，2.8B 的主表由 +0.08 变为四舍五入后的 −0.00，12B 由 +0.09 变为 +0.06。该修订影响读者采用的主要评价口径。两套测量与受限任务仍属于原研究。

### [Do Large Language Models Know What They Don't Know? v2](https://arxiv.org/html/2305.18153v2)

[v1](https://arxiv.org/html/2305.18153v1) 与 v2 的 §5.3 图 3 都保留 GPT-4 的 75.47% 和人的 84.93% 两个值。v2 将无补充样本条件下的 75.47% 明确为 F1，v1 的同一段误写 accuracy。本次采用修订后的指标，结论仍限作者的自知问答构造。

### [Are You Copying My Model? v2](https://arxiv.org/html/2305.10036v2)

[v1](https://arxiv.org/html/2305.10036v1) 和 v2 的 §3 对照显示，归一向量的余弦差与平方距离差的理论端点均调整。原文表中报告的比较数值不变。该修订约束检验统计量的读法，实际阈值仍需用对应模型与评价数据校准。

### [LLMs and the Abstraction and Reasoning Corpus](https://arxiv.org/html/2305.18354v1)

v1 §2.5 的旋转例把几何任务和字串分散程度分开，§4.1 另用 ARGA 产生对象及关系。表 1、3 用同一组选出的 50 个 ARC 任务，GPT-4 的 direct-grid 最佳为 13，object JSON 最佳为 23；再添加图边的变体为 16，不是结构越多越好。图 5 还给出输出正确但解释错误的例子。外部对象抽取、文本长度和输入编码一同变化，不能把结果写成纯模型推理能力提升，也不代表 ARC 全集。

### [Knowledge-Augmented Reasoning Distillation](https://arxiv.org/html/2305.18395v1)

v1 §4 先用教师理由构造学生目标，再用证据对理由的支持训练重排器；测试不能用教师理由或 oracle 文档。表 1 的 StrategyQA 中，T5 250M 的 56.57（重排 KARD）对比同规模普通微调 52.26、3B 普通微调 51.53；250M 的 BM25 版本也到 55.90，不能把全部差额归于重排。§6 将错误检索与生成器错误分开。此处的参数对比不计索引、检索、重排、教师合成及额外输入成本，不能推出端到端延迟或任意任务上用数据替代参数。

### [Conformal Prediction for Multi-Choice Question Answering](https://arxiv.org/html/2305.18404v1)

v1 §2 的承诺是同一打分器和可交换校准/测试数据下的**边际集合覆盖**；不是每题置信概率，也非集合大小条件覆盖。§4.1–4.3 对 LLaMA-13B 的 MMLU 每学科作 50/50 切分，报告 100 次随机切分；图 8 的跨学科下探约 83%，目标为 90%。图 6 的按大小比较是实测；图 7 固定 top-k 不是同一保证。Ch66 已明确要求分别声明人口与集合构造、覆盖和单题正确性，并在可交换性失效时用匹配校准或停止覆盖声明；此例增加反退读数，不新增上线规则。

### [ANPL](https://arxiv.org/html/2305.18498v1)

v1 图 1–2 把数据流 sketch、自然语言 hole、局部编译和执行追踪分层；保留已有模块降低调试时全部重生成的需要，但组合成 Python 不是语义正确的证明。用户研究从 19 名本机构 Python 程序员招募并筛选，软时限 30 分钟，按 ARC 持出输入输出判断结果。图 3–5 分别比较交互系统、随时间变化的解题与不显示源码时的界面；人选、提示和交互步骤改变，不能将 300/400 的 ANPL 数据集成绩视作无人工或任意任务成功率。

### [VAST](https://arxiv.org/html/2305.18500v1)

v1 §3–4 先用两个 captioner 生成视觉和音频文本，把它们与字幕送入 LLM 融合；训练按模态分组，不能把语言融合后的监督当作原始音画同步真值。表 6 在 MSRVTT 上，融合文字对比无 LLM 的组合，检索 53.0 对 44.4，问答仅 47.9 对 47.7；表 4 同一来源的纯视觉 caption 在其视觉任务上反而更好。表 7 另改变可见模态和目标，不把表 3 全榜差距归给文本融合。预处理、LLM caption 和跨模态预训练均是额外预算。

### [Data-free Quantization for Diffusion Models](https://arxiv.org/html/2305.18723v1)

v1 §3.2–3.3 分两项：时步按激活量化误差分组，校准样本按所选时步产生。表 1 的 W8A8 从一组到四组，FID 5.32→4.73，并同时比较标定误差；表 2 测试时步选择，表 3–4 才是 DDIM/LDM 跨配置结果。组与步的映射增加部署状态，合成校准也需额外采样；综合生成 FID 不等于固定质量下的实际 kernel 加速，原文未提供可据此签署的端到端生产时延和并发测量。

### [Scalable Performance Analysis for Vision-Language Models](https://arxiv.org/html/2305.18786v1)

v1 §3 在 SVO-Probes 的正负图上记录 CLIP 图文匹配差，再从句子抽取词频、具体性、词数等特征。§4 图 3–7 在样本间找到关联，图 4 的聚合趋势与图 5 的分布不能等同于每题判定；构词、描述长度和主题可能互相影响。可以优先挑分层回归切片，不能据此声明某个词属性是 CLIP 失败的因果机制，也不认证其他 VLM。

### [AlphaBlock](https://arxiv.org/html/2305.18898v1)

v1 §3 将图像观测回灌给高层规划，表 1 的规划器比较共用 LAVA 控制器，但同时改了信息输入和 planner。表 3 才在 CogLoop 的 150 步预算下改变重规划频率：每 5、10、15 步对应成功率 24.1%、23.5%、21.2%，平均耗时 82.9、49.3、38.2 秒。增量是闭环反馈值得在固定下游控制器下做频率测试，不是越频繁越好；§4.5 的真实部署示例不支持泛化成功率。

### [Nested Diffusion Processes for Anytime Image Generation](https://arxiv.org/html/2305.19066v1)

v1 §3 算法 2 以内层条件采样给外层步可解码的干净状态估计，不是把普通中间噪声 latent 当成最终图。§4.1 和附录 B 表 1 使用相同 DiT 与 ImageNet 256×256、50K FID；250 NFE 总预算的第 50 次评估，vanilla/嵌套 FID 为 284.13/3.57，完整 250 次则为 2.16/2.28。普通路径在同 NFE 提前停时的输出定义、总步程和 CFG 都必须固定；中间 VAE 解码另有成本，NFE 非墙钟。§4.2 的 Stable Diffusion v1.5 是定性预览。Ch24 只采已完成内环同时承担中断可交付与后续外步推进这一差额，不把它混成用于选样的预览，也不授通用服务净速。

### [Divergent Thinking through Multi-Agent Debate](https://arxiv.org/html/2305.19118v1)

v1 §2 设置两种观点和裁决者，§4 表 5 中 GPT-3.5-Turbo 的反直觉算术从 20% 到 36%，但 GPT-4 单答为 52%；表 3 的翻译质量取决于指标，§5 图 3 也不支持无限增加轮次。表 7 更换角色及裁决者时改变了选择比例，未经控制不能把全部偏差归于裁决者。对话增加额外调用和上下文，缺固定 token/时延的端到端对照。只保留局部反例：增加多样性与正确裁决是两个问题。

### [Generating with Confidence](https://arxiv.org/html/2305.19187v1)

v1 §3–4 将输入级不确定性与逐答案置信分开，后者需要当前答案和多样本间的语义关系。§5 表 1–3 各自按期望正确性、逐答案选择曲线和 AUROC 排序；表 4 则允许从三个样本另选最终答案。LLaMA 的 TriviaQA 表 4 从 61.21 到 66.95（Ecc/蕴含）；同配置的首次答案筛选不是这个分母。语义判定、额外采样和正确性代理都会影响结果，同源一致也可能共错；不把分数作校准概率或覆盖担保。

### [Preserving Pre-trained Features Helps Calibrate Fine-tuned Language Models](https://arxiv.org/html/2305.19249v1)

v1 §3 分别观察探测性 MLM 任务和下游分类；§4 的联合方法让当前 MLM 输出拟合预训练参考分布，另比 adapter 和权重正则。表 2 用五次微调比较 RoBERTa-base 指定的 ID/OOD 对，同时报告准确率和 ECE；§3 图 2 的 t-SNE 分布和 §5.3 的置信直方图不能单独识别遗忘的因果路径。训练参考与额外 MLM 计算另计。对开放式生成、未知漂移或部署放行不作保证。

### [Scaling Data-Constrained Language Models v2](https://arxiv.org/html/2305.16264v2)

[v1](https://arxiv.org/html/2305.16264v1) 已有重复训练的收益衰减及参数、语料分账。v2 附录 F 式 22 用随过量参数或 epoch 减小的指数，使预测能反退；图 12 中 100M 唯一 token 的轮廓与原拟合给出大致类似的配置方向，却对重复数据的边际收益给出偏慢的衰减，所以作者没有将备选式替换成主模型。附录 G 图 13 的 Galactica 40B/1.35T 是从 C4 拟合推到另一混合语料的反事实估计，不是训练复现。附录 P 明确超参与语料限制。Ch28 的数据受限小节已要求 unique、重复和模型容量分账，且重验拟合范围及优化器；不采用备选指数、外推数字或通用配方。

### [RLHF: Learning Dynamic Choices via Pessimism](https://arxiv.org/html/2305.18438v1)

v1 §2–3 的输入是有限期 MDP 中人的序列决策和状态转移，不是回答对。softmax 选择概率不能确定状态内统一的价值偏移；假设 3.2 用参考动作的 Q 值锚定，算法 1 再由 Bellman 关系回推当期奖励。用于具体线性模型的 §3.2 令参考动作特征为零；假设 4.1 又以同一特征线性表示任意允许的下一时刻价值。非终止时取常数价值 1，通常的转移期望是 1，零特征的内积却是 0。若不另区分特征或严格排除该动作的普通转移语义，不能照用定理 4.3 的保证。Ch31 已有奖励拟合、策略优化与行为覆盖分账；这项仅作为如何定位识别假设的反例留日报，不增加通用 RLHF 结论。

### [Approximation theory of transformer networks](https://arxiv.org/html/2305.18475v1)

v1 定理 4.1 在带可区分位置的有限序列、紧输入域上给两层模型的连续关系逼近，不是无位置的注意力自动获得顺序。定理 4.2 换成特定正则类与积分误差，分别受关系核谱衰减和 feed-forward 逼近影响；§5 图 2 和表 1 用合成关系与置换对照，不能推出 SGD 可找到该解、任意长度可外推或所有真实语言任务优于 RNN。Ch14/Ch13 分别拥有注意力和位置身份，这一专用函数族的上界不改写工程取舍。

### [Strategic Reasoning with Language Models](https://arxiv.org/html/2305.19165v1)

v1 §4 分别外推到新 payoff、目标函数和部分观测，图 2 在更大矩阵游戏报告一次性推理受 context 限制，并比较显式拆分。附录 A 的消融去掉信念时，指定 50 题最佳应答从 50/50 到 33/50；不能由此推出真实信念的测量。另一任务是 11 人、三轮六次报价的简化互动，额外拆分和较长提示付费，未测均衡或规模化协作。

### [Ambient Diffusion](https://arxiv.org/html/2305.19256v1)

v1 §3–4 只用原始可观测坐标定义误差，再进一步破坏输入以阻止直接复制；定理 4.1 把原观测 Gram 的条件期望满秩用作充分条件，识别给定进一步退化观测的干净条件均值，不是每个矩阵单独可逆或逐图真值。§5.1 图 3–4 在合成随机缺失图像比较不做进一步破坏及 AmbientGAN；模型、缺失率和采样后处理变化后要重验，不采医学应用或记忆/隐私保证。Ch24 在原高斯噪声说明的相邻处吸收这个不同的观测资格，不用均值识别推出完整分布或有限采样的正确性。

### [Learning without Forgetting for Vision-Language Models](https://arxiv.org/html/2305.19270v1)

v1 §4 保持图像、文本 encoder 与已学投影不变，新增投影并联合融合。§5 图 2 区分展开投影和融合，图 3 显示已见类、未见类要分别看；Flickr30K 表 1 的最后阶段图到文 R@1 为 85.68，MEMO 为 83.18，但任务分期和记忆使用不同。追加投影不是恒定资产或恒定推理成本，图 7 的参数比较还区分仅训练时使用的部分。

### [LibriTTS-R](https://arxiv.org/html/2305.18802v1)

v1 §3 恢复的是同源样本，不把 585 小时当成新增独立录音。§4 表 1 分开源语音自然度和并排偏好，另测 WER、话者相似度；表 2–3 以同架构同超参训练 TTS，覆盖六位测试话者，19 号在 460 小时版本 MOS 略高于 960 小时且差异未显著。作者在抽查 640 条时发现两条恢复失真，未逐份审完。恢复计算和主观听评须另计，结果不等于扩大语料、无损恢复或其他语言的可靠部署。

### [Adapting Multi-Lingual ASR Models for Handling Multiple Talkers](https://arxiv.org/html/2305.18747v1)

Cross #552 的首公开界见[同窗定位](../_sources/daily-20230601/DISCOVERY.md#cross-第二批确版)。v1 §2 将词序、边界和时间纳入同一输出，§3 表 1 的 AMI-SDM Whisper medium 实验 5→6 平均 WER 26.8%→23.6%，四说者由 62.2% 到 45.9%，一说者却略差。表 2 计数和表 3 中文迁移是另外的分母；冻结底座使用 adapter 的对照不能证明任意语言保留，不用 WER 签发正确分说者或实时性能。

### [Investigating model performance in language identification](https://arxiv.org/html/2305.18925v1)

Cross #559。v1 §3 图 1 比较八个系统对每条录音的语言份额估计与原标注；同一总 EER 也可能在录音粒度产生不同方向的偏差。§4–6 分别检查方言词、儿童导向语音及语段长度/代码切换，后两类协变量不能互作因果。该证据适用于 MERLIon CCS 的新加坡环境录音，不推出所有语言还原率；部署时先问消费的是每段标签还是整段比例。

### [Sample Complexity of Self-Supervised Image Reconstruction](https://arxiv.org/html/2305.19079v1)

Cross #572，取 2023 年 v1。§2 的无偏性需要成对退化输入/目标满足相应条件，而不是同一噪声副本天然可用。§3 定理 1 对线性子空间去噪的一轮 SGD 给最优风险以上随样本量下降的项；目标噪声提高该项常数。§4 图 2 与 §5 图 4 的自然图像随样本数变化支持趋势，不把线性结论借给 U-Net 或任意单观测恢复，也不使用医学应用为本项目举证。额外配对采集及训练成本不能因无干净标签而归零。

### [Semantic Information for Distilled Audio SSL](https://arxiv.org/html/2305.19184v1)

Cross #579，v1 §2–3 分开纯声学与音频加文本的学生；§4 图 2 报告冻结 HuBERT 各层的任务权重，表 1 分已见播客与新播客，表 2 单独换转写来源。较小训练参数量和 valence 上下文增益不等于所有情感轴或所有场景无退化，外加转写和文本 encoder 的运行成本也不能被参数压缩掩盖。

### [Dynamic Masking v2](https://arxiv.org/html/2203.13151v2)

[v1](https://arxiv.org/html/2203.13151v1) 已有 GP-TS 以 MLM loss 变化指导遮盖参数和从零预训练/GLUE 实验。v2 §4.2 图 2 后加从同一 RoBERTa checkpoint 持续预训练，§4.3 表 2 用不同选择步比较域内下游。电商 title quality 的 GP-TS 联合动作 77.8，固定比例中有 78.3；不能从较早到达 MLM loss 目标推出每项下游也最好。步数、选参、评价次数和总算力不是相同对象。项目只保留这个测量差异，不采用域应用结论。

### [Tighter Bounds on the Expressivity of Transformer Encoders v2](https://arxiv.org/html/2301.10743v2)

[v1](https://arxiv.org/html/2301.10743v1) 已有固定精度 encoder 的上界和带位置编码的逻辑表达下界，不能把 v2 重排成新定理。v2 §5.5 增加翻译后公式规模的核算，§8.1–2 增加与其他模型类、设定的比较。关键定义仍将权重及激活固定精度与位置平均先精确求值再取整分开；不能用这个抽象模型批准真实浮点内核等价、所有位置编码或任意生成模型的复杂度。书稿不采用为训练效率或能力保证。

### [Data Level Lottery Ticket Hypothesis for Vision Transformers v3](https://arxiv.org/html/2211.01484v3)

[v2](https://arxiv.org/html/2211.01484v2) 的附录表 5 比较 Swin-Tiny 的传统权重级彩票做法，表 6 用近似 MAC 对比外部 patch-sparsity 方法，另有票据可视化；v3 整个旧附录消失。同窗确版仍保有正文表 4 的若干模型对照，留存图没有变更。修订的实际影响是不能从 v3 引用已删的传统方法和近似 MAC 对照，不足以推断作者撤回整项结论，也不是新实验。保留 v2 的原件身份，不挪用其证据口径。

### [Multi-Source Diffusion Models v3](https://arxiv.org/html/2302.02257v3)

[v2](https://arxiv.org/html/2302.02257v2) 表 2 里的 Weak MSDM 单 correction 为 7.57 dB SI-SDRi；v3 表 1 的 Weakly MSDM Dirac 无 correction 为 16.30、有 correction 为 17.27，高于同表有 correction 的全监督 Dirac 16.48，但仍低于 Demucs + Gibbs 的 17.73。Gaussian 有 correction 时弱监督也是略高（14.58 对 14.54 dB），差额仅 0.04 dB，不作显著性判断。版本间训练和采样配置并不同，不把 7.57→17.27 当复现或单因素改进；§6 和附录 C/D 的训练及搜索预算、分轨汇总和用途均不能混算。

### [Feature Likelihood Score v2](https://arxiv.org/html/2302.04440v2)

[v1](https://arxiv.org/html/2302.04440v1) 已定义用已生成样本拟合 feature density 并比较 held-out 样本；v1 §4.2 表 1 也已有 CIFAR-10 聚合对照，v2 图 7 是扩展而非首个实验。确版 §4.1–4.3、4.6 分别看保真扰动、类别覆盖和测试集样本数（图 10，不是训练集或生成集大小）。受控集合中，部分变换可改善 FID；改变生成集合中的近重复成分可使部分 FLS 读数变差。两者是在问不同问题，特征提取器和 held-out 样本协议也会改变读数。该结果只作聚合诊断，不作个体训练成员认定、隐私认证或通用替换 FID。

### [Hierarchical Pre-trained Language Model v2](https://arxiv.org/html/2305.14571v2)

[v1](https://arxiv.org/html/2305.14571v1) 已有字符到词、再做词间编码。v2 附录 A.2 表 8 新对比 HLMLarge 与 BERTLarge，SQuAD 2.0 验证 F1 为 81.3 对 81.9。HLMLarge 为 370k 步，属于作者称的初步结果；这不识别同预训练 token/算力的等效质量，也不能为放大后字内长度、词边界规则或部署花费背书。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- **历史题录保留：** `2305.18462v1`（Membership Inference Attacks against Language Models via Neighbourhood Comparison）和 `2302.01316v2`（Are Diffusion Models Vulnerable to Membership Inference Attacks?）原记录日期均为 `2023-05-31`。本轮未复核技术结论，不计候选、技术证据、Books 或来源覆盖。只有独立、可采用且不依赖这些受限方法的防御证据，才按其自身公开事件另作判断；不重开旧技术审阅。
- **日级回读：** Ch24 两处已独立写后，Ch31 的 DCPPO 仅报告。#835 已独核且 Ch28 有覆盖；#858 已完成版差复核并关闭。其余见 [独立复核记录](../_sources/daily-20230601/REVIEW.md)。
- **日期保留：** Cross #524、#529、#531、#534 的首发区间跨北京 05-30/31，隔离材料见[续跑账](../_sources/daily-20230601/DISCOVERY.md#续跑newcross-与-replace)。仅取得 stat.ML/eess.AS 同期主分类 New、同版公告邮件或明确单篇公开字段后定点重开；不用于本窗候选、Books 或无遗漏结论。
- **历史目录保留：** 机构参见 §2 和[具名恢复](../_sources/daily-20230601/DISCOVERY.md#续跑机构具名恢复)。ERNIE 3.5、MiniMax abab5.5 均需当时具日的技术原件；Seed 需带历史身份的原目录或同期具名原件；Meta、Google 的官方出版目录仍不完整，不把检索缺口算作零命中。腾讯保持暂停。

窗外线索。DIDACT 由原时区时间定位到北京 06-01 01:13。PRM800K 相关论文的最早可核正文也落在北京 06-01。两项由 06-02 日报独立处理，证据范围见[发现记录](../_sources/daily-20230601/DISCOVERY.md)。

## 6. 复核

复核者：Mill（整日）；Codex 独立复核会话 `june_review`、`july_review`（既有回执）
结论：通过

Mill 对 §1–5 实际落盘回读通过：52 项候选逐项对应，旧题录不进入本轮，Ch24 两处写后复核已完成；历史来源缺口仍按 §5 隔离，不签无遗漏保证。见[最终独立回执](../_sources/daily-20230601/REVIEW.md)。

首批复核覆盖两个机构家族、四个 New 家族、三个代表性 New 排除及关联机构窗外发布。使用同期原件纠正 DIDACT 和 PRM800K 的北京日期。Ch79 已通过写后复核。第二批独立复核覆盖新增五个 New 家族的准入、方法和主要对照。独立复核会话 `july_review` 对 Ch24、Ch25、Ch72、Ch76 的实际落稿复核通过，收紧设备邻接和测试序列切分的用语。该会话复核六个重要修订、LMQL 及 GPT-2 greater-than 的排除和后批新增九个 New 与 1 个 Cross 的关键依据，确认新写入的 Ch30 及 Ch24、Ch28 的已有覆盖依据。核对表格口径纠正了将 Pythia 结果重排误作新实验的初判，并限制了 52B 量化和工具参数匹配的外推。整日的 Cross、其余 Replace、其他主题和机构来源尚待复核。

Mill 独立回读后增 22 个普通 v1（17 New、5 Cross），5 个 Cross 另核官方履历及 DOI 边界。再对读六个具名修订及对应原榜，修正 #723 的 Gaussian 对照和 #728 的测试集样本数表述，并回读修文通过。Ch24 的嵌套扩散与 Ambient Diffusion 均通过写前与实际写后（含前后邻处）；拒绝把 DCPPO 的策略保证用于 Ch31。以上仍不是整日签署。

Mill 又核 #858 两版的防御评估与对应聚合图，未见改变，维持按无实质增量排除；分层回核 New #22/#246、Cross #553、Replace #687/#689/#817，现有排除理由成立。同期宽榜两回放、DIDACT 的窗外日期与 #524/#568 的不同日期边界分别抽查通过。未将此结果延伸至未经核验的材料或全部机构覆盖。

Mill 独立复核 #835 的论文版差和 Ch28 实际已有覆盖，维持不改书，不采用跨数据的拟合外推为训练验证。
