# Daily Research — 2023-05-17

**规范：** V3
**窗口：** 2023-05-16 ～ 2023-05-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:49:22+08:00

## 1. 结论

Symbol Tuning 在训练时保持输入与标签配对，同时重命名类名、撤除任务说明；受测大模型更能从示例学映射，较小模型的有意义标签任务仍可能退步，不能把结果归给单一改动。视觉端更换损失不能跳过训练配方控制：部分在弱 CLIP 基线上有利的损失，在共用强配方后没有优势。MST-E 公开用于研究和人类标注员校准，不可用来训练 ML 模型。

本窗 15 个家族均经独立验收，6 项深入（包括数据制品发布及两项重要修订）、9 项标准。Parallel Context Windows 新对照显示分窗对比较题与桥接题可有反向效果；ICL 的注意力排序和显式微调有局部相似，不能据此确认同一内部学习算法。Ch29 的 Symbol Tuning 和 Ch23 的图文强基线段均已通过独立 POST。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 条按原带时区 `pubDate` 筛当窗，无条。 | 已检查 | 只覆盖现存官方新闻 RSS。 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research) 与机构日期查询，返回 [2022 旧 CAI](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback) 与 [05-09 旧公告](https://www.anthropic.com/news/claudes-constitution)，不是当日新原件。 | 受阻 | 需要本窗同期 News/Research 目录或日期可裁的具名材料。 |
| SRC-GOOGLE-AI | [Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-15T16:00:00Z&published-max=2023-05-16T16:00:00Z&max-results=50) 两条无续页，确认 MST-E 数据发布与旧 ICL 研究解说。 | 受阻 | 博客与具名论文已处理，不代表同期 Google Pubs 或 DeepMind 来源完整。 |
| SRC-META-AI | [Research 官方入口](https://ai.meta.com/research/) 与目标日域内检索未恢复可裁的当窗目录。 | 受阻 | 具名正文或同期日期索引；未将搜不到当作真实零次。 |
| SRC-QWEN | [04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 在本窗之前，官方目标日检索未给模型技术新证。 | 受阻 | 恢复同期模型/训练/推理论文或发布。 |
| SRC-DEEPSEEK | [官方 GitHub 组织](https://api.github.com/orgs/deepseek-ai) 的创建字段只界定这处托管入口，不能用于证明本窗没有研究发布。 | 受阻 | 需 05-16 BJT 可定日的模型、训练或推理技术原件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 现存入口不能覆盖该日。 | 受阻 | 当窗原始长上下文/Agent 技术公告或时间序列。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不走备选。 | 受阻 | 仅用户重新授权恢复。 |
| SRC-ZAI | [ChatGLM-6B 作者 UPDATE](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 的邻近具名条目分别为 05-15 v1.1 与 05-17 VisualGLM-6B。 | 受阻 | 不以项目日志代表机构研究目录；这些具名事件不作为本日候选。 |
| SRC-BYTEDANCE-SEED | [官方 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客 × US/CN 11/0/0/0、四份无续页，按 `PublishDate` 无本窗条目。 | 已检查 | 可见年档不等同期列表。 |
| SRC-BAIDU-ERNIE | [默认分支本窗 GitHub API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-15T16:00:00Z&until=2023-05-16T15:59:59Z&per_page=100) 403，未得到提交内容。 | 受阻 | 需要日期可裁原条目或可访问的历史分支与博客；不是空列表。 |
| SRC-XIAOMI-MIMO | [小米 2025Q1 原披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)的[港交所同稿](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记载首个开源推理模型 Xiaomi MiMo 于 2025-04 推出，晚于本窗。 | 不适用 | 只判断 MiMo 产品线，不推小米全部研究。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog) 现有入口未恢复目标日期正文。 | 受阻 | 同期发布索引或模型方法正式原文。 |
| SRC-ARXIV | [合并原榜 01:38:51 UTC](https://web.archive.org/web/20230516013851id_/https://arxiv.org/list/cs/new) 三栏皆为 `Tue, 16 May 23`，New 496 / Cross 70 / Replace 325，至 item891；按模型、训练推理、Agent、检索与多模态限域并核[相关 Cross/Replace](../_sources/daily-20230517/AUTHOR.md#同期-cross-与-replace-对比)。[DataCite 窗口与终点](../_sources/daily-20230517/AUTHOR.md#日期与实际原件)五页 1,201 项仅作辅助。 | 已检查 | 不能把 891 条当主题命中、全文量或全球首次公开。 |

## 3. 候选与判断

Google [旧 ICL 博文](https://research.google/blog/larger-language-models-do-in-context-learning-differently/)重述 [2303.03846](https://arxiv.org/abs/2303.03846)，未引入本窗 SFT 改动。另一个同名 Sudoku ToT 是独立材料，不并作之后的同名论文；匹配检查和调用的证据不足，仅在侧车留范围处置。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TinyStories: How Small Can Language Models Be and Still Speak Coherent English?](https://arxiv.org/abs/2305.07759v1) | 2023-05-16 | 控制开放语料难度为可重复的小容量训练探针；2 + 3 + 2 = 7 | 深入完成 | 仅报告：特定合成语言人口，不改变一般容量选择规则。 |
| [Symbol tuning improves in-context learning in language models](https://arxiv.org/abs/2305.08298v1) | 2023-05-16 | 监督微调一致重命名标签并撤除任务说明，削弱无需读示例的先验；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 NatInst 与模板段之间](../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么)，[独立 POST](../_sources/daily-20230517/SYMBOL_POST_INDEPENDENT.md)通过。 |
| [Improved baselines for vision-language pre-training](https://arxiv.org/abs/2305.08675v1) | 2023-05-16 | 在共用较强训练方案下重验非对比损失；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 表示目标段、Web-DINO 之前](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)，[独立 POST](../_sources/daily-20230517/STRONG_BASELINE_POST_INDEPENDENT.md)通过。 |
| [CodeT5+: Open Code Large Language Models for Code Understanding and Generation](https://arxiv.org/abs/2305.07922v1) | 2023-05-16 | 共享编码器/解码器按任务调用，与混合预训的读出配对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把 benchmark 或较少参数当协议或全链路效率。 |
| [ULIP-2: Towards Scalable Multimodal Pre-training For 3D Understanding](https://arxiv.org/abs/2305.08275v1) | 2023-05-16 | 渲染再描述以桥接 3D与图文监督，核视角预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测渲染人口有限，不导出真实扫描或无需来源。 |
| [C-Eval: A Multi-Level Multi-Discipline Chinese Evaluation Suite for Foundation Models](https://arxiv.org/abs/2305.08322v1) | 2023-05-16 | 中文学科×难度拆分揭露单一均值和 CoT 置信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：看分维度协议与反例，不固化历史排行榜。 |
| [TESS: Text-to-Text Self-Conditioned Simplex Diffusion](https://arxiv.org/abs/2305.08379v1) | 2023-05-16 | 概率单纯形与序列级自条件的非 AR 生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定文本任务质量，不授 wall-clock 结论。 |
| [On the Hidden Mystery of OCR in Large Multimodal Models](https://arxiv.org/abs/2305.07895v1) | 2023-05-16 | 把场景字符、文本问答及信息提取的量尺拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原 v1 评价结果与后来的 OCRBench 工件分开。 |
| [FactKB: Generalizable Factuality Evaluation using Language Models Enhanced with Factual Knowledge](https://arxiv.org/abs/2305.08281v1) | 2023-05-16 | 用图谱实体关系和证据上下文增强事实评价器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不能让知识库或裁判分数认证任意事实。 |
| [Small Models are Valuable Plug-ins for Large Language Models](https://arxiv.org/abs/2305.08848v1) | 2023-05-16 | 小模型预测及置信化作 LLM 推理条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限分类迁移，不将接口复用当底座更新。 |
| [NL2TL: Transforming Natural Languages to Temporal Logics using Large Language Models](https://arxiv.org/abs/2305.07766v1) | 2023-05-16 | 抽象时序结构与具体原子命题接地拆验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学式和接地的受限验证，不推执行安全。 |
| [Mode Approximation Makes Good Vision-Language Prompts](https://arxiv.org/abs/2305.08381v1) | 2023-05-16 | 用共享近似与门控查询做任务适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练参数少不等线上无额外计算。 |
| [Consensus and subjectivity of skin tone annotation for ML fairness](https://research.google/blog/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/) | 2023-05-16 | 发布人类标注校准制品，区分感知标签、环境与地域；2 + 2 + 2 = 6，按制品发布深审 | 深入完成 | 仅报告：仅可作许可内研究/标注训练，不作为训练模型或取代独立分群验收的数据。 |
| [Why Can GPT Learn In-Context? Language Models Implicitly Perform Gradient Descent as Meta-Optimizers](https://arxiv.org/abs/2212.10559v3) | 2023-05-16 | 重要修订：新增显式微调与 ICL 注意力排序相关对照；不重复评分。 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 内部算法验收](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#怎样识别一次forward内执行的算法)，表征相关不等同一算法。 |
| [Parallel Context Windows for Large Language Models](https://arxiv.org/abs/2212.10947v2) | 2023-05-16 | 重要修订：并行处理检索窗口对独立对比和依赖桥接呈反向结果；不重复评分。 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 有依赖的证据组合](../../../../books/part-07-agent/75-context.md#从独立命中到有依赖的证据组合)，跨片依赖需要保留或回读。 |

## 4. 证据与知识整合

详细定位、可比口径和限制见[作者证据](../_sources/daily-20230517/AUTHOR.md#当窗确版主体与报告限度)。

### [TinyStories: How Small Can Language Models Be and Still Speak Coherent English?](https://arxiv.org/abs/2305.07759v1)

v1 §2–4/图 4–5：限制题材、词汇与长度后，用约 1–35M 参数和 1–8 层的模型测试短故事；GPT-4 按句法、连贯、指令等评分，作者注明精选样例不代表常态。不能据此说短故事人口外的开放语言、专业事实或长推理同样只需小规模。

### [Symbol tuning improves in-context learning in language models](https://arxiv.org/abs/2305.08298v1)

v1 §3–4/表 1：训练提示内示例和目标一致重命名，不打乱原配对，并同时撤除任务说明；原比较不能单独归因。62B 没有相关自然标签时两列由 57.0→71.4、50.5→60.3；8B 保留有意义标签时两列由 63.9→57.6、61.6→54.3。任务未用于所述微调，不等于预训练时未见。[独立 POST](../_sources/daily-20230517/SYMBOL_POST_INDEPENDENT.md)核对 Ch29 实际段落及反侧；不同模型大小的对比不是生产调用省费证据。

### [Improved baselines for vision-language pre-training](https://arxiv.org/abs/2305.08675v1)

v1 §5.3 表 1 同 ViT-S/16、YFCC15M 且无 multi-caption，原配方 CLIP/BarLIP 的 ImageNet 零样本分类准确率 32.4/34.4，强配方后 43.1/42.5。可说明改变配方会反转该对照中的相对次序；不推出所有目标或所有配置都弱，也不隔离单项配方因素。完整增强、训练与消费者评价仍有成本。实际单段位于 Ch23 表示目标小节的 Web-DINO 段之前。

### [CodeT5+: Open Code Large Language Models for Code Understanding and Generation](https://arxiv.org/abs/2305.07922v1)

v1 §3–4 将单模态代码、多模态文本-代码和多种训练目标用于模块化读取。HumanEval pass@k、行补全和检索结果使用不同协议；模型大小、decode 策略和筛选预算不一，不能从一个排名推通用执行正确或效率。

### [ULIP-2: Towards Scalable Multimodal Pre-training For 3D Understanding](https://arxiv.org/abs/2305.08275v1)

v1 表 5 的 Objaverse 2/6/12 视角下 ModelNet40 top1 为 61.5/67.9/70.2，后两项 top5 同为 87.0；不是固定图文 token 下纯视角语义的收益，实际扫描迁移仍要另测。

### [C-Eval: A Multi-Level Multi-Discipline Chinese Evaluation Suite for Foundation Models](https://arxiv.org/abs/2305.08322v1)

v1 表 5 的 HARD 五示例下 ChatGLM-6B 的 AO/CoT 为 23.1/26.1，GLM-130B 30.3/21.4。不同模型和学科有相反方向；不能以英语测验或单 prompt 模式给中文能力及未污染性背书。

### [TESS: Text-to-Text Self-Conditioned Simplex Diffusion](https://arxiv.org/abs/2305.08379v1)

v1 §3–5/表 1–3 用词表 simplex 而非 learned embedding 去噪，序列自条件影响生成质量；只对所比文本任务和基线成立，迭代步数不等 kernel 数、设备吞吐或首 token latency。

### [On the Hidden Mystery of OCR in Large Multimodal Models](https://arxiv.org/abs/2305.07895v1)

v1 表 1 的包含式字符串规则与原 OCR 整词或 ANLS 评价不可直接折算。相同底座在场景读字得分和下游识别/提取的差距说明文本可见不是充分使用；不重领后来扩出的测试集合。

### [FactKB: Generalizable Factuality Evaluation using Language Models Enhanced with Factual Knowledge](https://arxiv.org/abs/2305.08281v1)

v1 表 2–3 在 FactCollect 与 FRANK 上分别对照分类与人评相关；图谱派生目标只帮助所测的裁判判断，知识库覆盖与任务人口限制依旧。不由高相关性判开放答案真实。

### [Small Models are Valuable Plug-ins for Large Language Models](https://arxiv.org/abs/2305.08848v1)

v1 表 4–5：小模型标签与置信可作为新增上下文，大模型在部分样本纠正小模型，但变更答案的准确率是覆盖子集的分母。不能据此说已校准或免小模型训练与推理成本。

### [NL2TL: Transforming Natural Languages to Temporal Logics using Large Language Models](https://arxiv.org/abs/2305.07766v1)

v1 表 2–3 明确抽象公式和领域 AP 绑定各有分母；原评估限定三类良性测试域，结构可解析与接地正确仍不等意图无歧义、环境作用或安全。

### [Mode Approximation Makes Good Vision-Language Prompts](https://arxiv.org/abs/2305.08381v1)

v1 表 1–3 的低参数适配有检索与问答对照；最少训练参数不说明相同输入可取得同样的在线延迟或模型驻留，不能由榜单把额外查询成本记为零。

### [Consensus and subjectivity of skin tone annotation for ML fairness](https://research.google/blog/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/)

官方当窗声明与[论文原摘要](https://research.google/pubs/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/)说明：19 名对象、1,515 图和 31 视频的目的是训练人类标注者及研究一致性，不用于模型训练。分地域及拍摄条件给专家参考和观测的分歧；不把感知肤色当种族、生物实测或真实流量的准确性保证。

### [Why Can GPT Learn In-Context? Language Models Implicitly Perform Gradient Descent as Meta-Optimizers](https://arxiv.org/abs/2212.10559v3)

原榜 Replace #724；对照 [v2](https://arxiv.org/pdf/2212.10559v2)，v3 §4/表 4–5 新增注意力权重次序的直接比较。六个分类数据集上 GPT-1.3B/2.7B 的 ICL–FT Kendall 均值 0.193/0.214，随机参照近 0；这只支持弱正相关，不识别唯一机制。§3 的对偶解释有放松的线性注意力假设，不能外推标准 softmax attention 或称 ICL 更新了实际模型参数。Ch8 已区分行为相似、内部状态观测、机制识别与必要干预。

### [Parallel Context Windows for Large Language Models](https://arxiv.org/abs/2212.10947v2)

原榜 Replace #726；[v1](https://arxiv.org/pdf/2212.10947v1)已有在多个受限窗口分别编码，复用位置且让任务 token 读取全部。v2 §4.1/表 3 的 HotpotQA 按任务拆开：J1-Grande 对比类 exact match 20.9→28.7，桥接类 27.1→24.0；并行条件改变能读的文档数与跨窗可见性，不能据此单独归因于 mask。Ch75 已强调桥接事实必须保留联合读取或回读路径；更多可纳入文档不等各文档可互证、等预算或更低总延迟。

## 5. 缺口与下一步

- 本窗终态保留：§2 含 DeepSeek 在内的未恢复历史机构目录只在获得当窗原始索引或可归属的具名正文后定点重开，不用于正面证据、Books 或无遗漏判断。Hunyuan 保持暂停，只经用户重新授权恢复。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日报独立回执](../_sources/daily-20230517/FINAL_INDEPENDENT.md)核对原榜 891 条的三栏划分与主题停止点、全部 15 家族、两项修订和代表性排除、MST-E 使用限制，以及 [Ch29 实际 POST](../_sources/daily-20230517/SYMBOL_POST_INDEPENDENT.md)与 [Ch23 实际 POST](../_sources/daily-20230517/STRONG_BASELINE_POST_INDEPENDENT.md)。V3 格式与一致性校验通过，不代语义验收。
