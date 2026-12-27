# 2023-05-17 Daily 首批接力（北京时间 2023-05-16）

## 日期与实际原件

- [本窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230516010000&to=20230516155959&filter=statuscode:200&fl=timestamp,original&limit=10)；[01:38:51 UTC](https://web.archive.org/web/20230516013851id_/https://arxiv.org/list/cs/new) 原回放 HTTP 200，三段 `Tue, 16 May 23`，New 496、Cross 70、Replace 325，停 item891；另 02:27:48 和 02:36:16 UTC 回放都是 1,716,068 bytes，可复查所用榜。北京周二对应纽约周一晚公告。全 CS 宽榜仅作按限定分类及模型、训推、检索、Agent、多模态主题的发现，不计 891 次审阅。[同窗 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-15T16%3A00%3A00Z+TO+2023-05-16T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 缓存 5 页、1,201 全学科登记项，采于 `2026-12-25T09:18:50.314964+08:00`。只作题名/分类辅证，不从登记推 Replace。
- [日期 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-15T16:00:00Z&published-max=2023-05-16T16:00:00Z&max-results=50) 两项无续页。`2023-05-15T13:59:00.001-07:00` [Larger language models do in-context learning differently](https://research.google/blog/larger-language-models-do-in-context-learning-differently/) 对照的是同一 [2303.03846](https://arxiv.org/abs/2303.03846) 的 flipped-label / semantically unrelated-ICL 观测；不是这一天以随机标签数据微调的 Symbol Tuning，更不是新论文。另一项 `2023-05-15T10:16:00.004-07:00` [MST-E 博客](https://research.google/blog/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/) 明示发布用于训练标注者的数据，与去年发布十级尺度是不同事件。读取标注一致性、地域感知差异及建议；不从可见肤色约定种族身份。该 blog 不是 Google Pubs/DeepMind 日级全覆盖。OpenAI News RSS 按有时区日期转北京无匹配。

## 首批准入提案

| 精确源 | 可检验的新增取舍（完整题摘已读） | 拟评分与 owner |
| --- | --- | --- |
| [TinyStories](https://arxiv.org/abs/2305.07759v1) | 将输出分布与词汇控制在合成儿童短故事，削弱随机 Web 文本所需容量；对照极小/浅网络能写连贯短文不能据此说通常语言能力同样小，GPT-4 grader 不是人类标注。 | 2+3+2=7，`TRAIN-DATA` Ch27。 |
| [Symbol tuning](https://arxiv.org/abs/2305.08298v1) | 把自然标签先验从监督中扣掉逼模型从示例学映射；区分训练转换、评测时标签翻转、标准任务能力。与本窗的旧研究博文不同家族、不同贡献。 | 2+2+3=7，`TRAIN-SFT` Ch29。 |
| [Improved baselines for vision-language pre-training](https://arxiv.org/abs/2305.08675v1) | 提升可能来自共享的增强／训练配方而非新 loss；用强 CLIP baseline 控制训练后新增非对比损失的优势会消失。 | 3+2+2=7，`MULTIMODAL-REPRESENTATION` Ch23；设计反证，待核配方/算量。 |
| [CodeT5+](https://arxiv.org/abs/2305.07922v1) | 允许 encoder 和 decoder 按代码表示、生成、检索任务组成不同路径，由混合目标训练一组模块而非每项单练。只研究普通代码任务及架构，不涉漏洞和利用。 | 2+2+2=6，`TRAIN-PRETRAINING` Ch28。 |
| [ULIP-2](https://arxiv.org/abs/2305.08275v1) | 从 3D 渲染多视图再合成描述，三模态预训练不依赖人工逐件标注；仍须核视角预算、生成偏差与真实扫描迁移。 | 2+2+2=6，`MULTIMODAL-REPRESENTATION`。 |
| [C-Eval](https://arxiv.org/abs/2305.08322v1) | 中文原生难度和学科的多尺度切片，可检查英文分数不能表示欠覆盖任务；核按学科与难度下结果是否翻转及考数据泄漏。作者 [仓库](https://github.com/hkust-nlp/ceval) 的后续测试标签 release 不倒推到 v1。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| [TESS](https://arxiv.org/abs/2305.08379v1) | 不在 learned embedding 中扩散而用词表 simplex、整段 self-conditioning，核生成质量和迭代成本的区别。 | 2+2+2=6，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。 |
| [OCRBench / On the Hidden Mystery of OCR in Large Multimodal Models](https://arxiv.org/abs/2305.07895v1) | 固定视觉读字任务留出字符形状、字体和细粒度布局，暴露整词语义填充与实际读到字符不是同一能力；从 v1 原标题和受测模型区分后来的 OCRBench 集合。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`。 |
| [FactKB](https://arxiv.org/abs/2305.08281v1) | 裁判训练加入 KB 中实体、关系和组合证据，而不是把新闻文本摘要度量直接迁到新域；限常规事实一致性对照，不展开科学应用。 | 2+1+2=5，`PLATFORM-EVALUATION-SYSTEM`。 |
| [SuperICL](https://arxiv.org/abs/2305.08848v1) | 闭源 LLM 不能更新时，将小模型监督训练得到的标签/置信度作为 prompt 信息，因此改动接口而不是声称更新底座。 | 2+2+2=6，`AGENT-PROMPT` Ch74。 |
| [NL2TL](https://arxiv.org/abs/2305.07766v1) | 将动作/对象 AP 槽与时序结构分开，跨域只学 lifted 公式；执行前仍要验证接地与真实意图，不用形式语法认证安全。 | 2+2+2=6，`AGENT-PLANNING` Ch79。 |
| [Aurora](https://arxiv.org/abs/2305.08381v1) | 低参数跨模态提示的核心是多路共享参数近似及 gated query 对齐，不等零额外前向；比较各模态任务与 full tuning 的持续性。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION`。 |
| [MST-E：Consensus and subjectivity of skin tone annotation for ML fairness](https://research.google/blog/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/) | 发布用于训练标注员的参考图，并说明观察条件与地域差异影响标签；比较标注控制，而不是将被感知肤色当唯一确定的真值。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`。 |

代表性排除/待确认：Google 较早 ICL 解说已作家族去重；[Large Language Model Guided Tree-of-Thought](https://arxiv.org/abs/2305.08291v1) 是独立于其他同名论文的 Sudoku 方案，不能先与后来的 ToT 合并；需定点核其外部 checker / 回退相对同预算基线是否真给通用规划增量，不能用一项解题率代表机制。词汇替换和内容推荐的明确应用增强项不以语汇相邻入选；双用途题材不打开实现细节。

## 恢复点

15 个家族、两个重要修订及代表性排除已通过[整日独立复核](FINAL_INDEPENDENT.md)。Symbol Tuning Ch29 的[实际 POST](SYMBOL_POST_INDEPENDENT.md)与图文强基线 Ch23 的[实际 POST](STRONG_BASELINE_POST_INDEPENDENT.md)均通过。同期机构素材限域和外部恢复点以正文 §2/§5 为准。

## 当窗确版主体与报告限度

- **TinyStories v1** [§2–4/图 4–5](https://arxiv.org/pdf/2305.07759v1#page=5)：合成故事受限词汇、故事指令组合与文体；模型仍用 GPT-Neo tokenizer 裁至常见 10k 词项，window 256/context 512；普通大小比较约 1–35M、1–8 层、作者单张 V100 至多约 30 小时。续写的人可发现反例，句法、指令符合与情节由 GPT-4 评分，不是人类或实际儿童研究。不把正确短故事外推含稀有实体、开放语言推理。Ch27 [数据目标与清洗](../../../../../books/part-04-training-system/27-data.md)规定数据人口、独立测试与上下文目标；本项缺等数据/算力的开放人口比较，作为受控架构探针仅报告，不改通用容量配方。
- **Symbol Tuning v1** [§3–4/表 1](https://arxiv.org/pdf/2305.08298v1#page=5)：在多任务监督微调中把自然类名换为任意符号；同组示例与查询沿用一致映射，跨任务样本组可另采符号，不是给同一组的各个示例独立换码。11 项 ICL 任务中，Flan-PaLM-62B 在没有相关自然标签的两列 57.0→71.4、50.5→60.3；62B 以上所测有自然标签的设置只有小幅改善，8B 有自然标签时反退。测试 flipped labels 不是训练策略的直接副本；参数约 10 倍的跨模型对照不等净 token/墙钟或任意域泛化。已有 Ch29 的 NatInst 提示/监督对照不是一致随机编码的类名控制，见下方窄幅 PRE。
- **Improved baselines v1** [§5.3/表 1、图 4](https://arxiv.org/pdf/2305.08675v1#page=9)：作者在 YFCC15M 的无 multi-caption 对照，ViT-S/16 上 base recipe 的 CLIP/BarLIP 为 32.4/34.4，升级共同 recipe 后为 43.1/42.5；ResNet50 对应改良后的 43.2/42.6。多个损失的原边际优势没有普遍保留，不宣布所有非对比目标无效；增强、算量、投影与训练时长依然付费，图 4 的受测效率 on 8×V100-SMX2 32GB 不是所有设定。Ch23 [全局匹配、预测目标与真实消费者](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者)的机制比较可以保留强基线负面例；待独立确认该反证是否已由相邻同机制实验具体覆盖。
- **CodeT5+ v1** [§3–4](https://arxiv.org/pdf/2305.07922v1#page=7)：混合 span、causal LM、对比与 text-code matching；encoder-only / decoder-only / seq2seq 走不同模块的任务读取。表 2 的 HumanEval pass@k 多种模型、decode 与参数规模不同，表 5 又是代码行完成，不以小参数证明单一目标好或普适工具采用，只做普通代码生成/检索证据。
- **ULIP-2 v1** [§3 与表 5](https://arxiv.org/pdf/2305.08275v1#page=9)：渲染不同视角并作语言说明，与同物件的三维表示绑定训练；Point-BERT 的 Objaverse 2/6/12 视图重训在 ModelNet40 top1 61.5/67.9/70.2，top5 后两项均 87.0。此对照改了视觉/描述曝光量；不同原型视图分布及真实扫描仍需独立验，不叫无来源监督或无附加预算。
- **C-Eval v1** [§2–4 表 3/5](https://arxiv.org/pdf/2305.08322v1#page=9)：52 科目按学科与难度拆，五样本与输出格式绑定；HARD 的 ChatGLM 23.1→26.1、GLM-130B 30.3→21.4（answer-only vs CoT）。同套基准多维动作选择不能由英语榜平均直接移植；部分模型名称由作者交互 API 定义，未知训练过程和题目曝光不允许签无污染；当前仓库 API 的 403 也不证明精确工件发布时间。
- **TESS v1** [§3–5 表 1–3](https://arxiv.org/pdf/2305.08379v1#page=6)：在词表概率的 simplex 扩散、整输出自条件，受测 paraphrase/simplification 有明显局部非 AR 改善，任务指标（BLEU/BLEURT/SARI 等）不在一个量尺。去噪步数、序列和算子不同，不能从离线质量推出低延迟；保留局部任务比较。
- **On the Hidden Mystery of OCR in LMMs v1** [§2 表 1](https://arxiv.org/pdf/2305.07895v1#page=3)：场景字符识别、TextVQA 与 KIE 分验。场景以输出包含真值字符串计，不等专用 OCR 的整词准确率；开放文档对话前缀改变了 ANLS 的适用性。v1 报同一 BLIP2-FlanT5xxL 的场景平均 76.1、TextVQA/KIE 混合平均 14.60，二者分母不同，能力边界而非可相减指标。保留确版原题，不称本次已验证后出的 OCRBench。
- **FactKB v1** [§3 表 2–3](https://arxiv.org/pdf/2305.08281v1#page=4)：以实体/关系/行走上下文的遮盖目标训练事实性评价器，后用 FactCollect 任务监督；作者报告总体相关性和部分可迁移，但知识库覆盖、模态和人评量尺皆有限。统计五次是受测训练/微调，不用 KB 近邻或更高相关系数确认任意答案真实性。
- **SuperICL v1** [§3/4 表 4–5](https://arxiv.org/pdf/2305.08848v1#page=6)：把小模型自己的预测与置信输入示例和新查询，大模型只推理能覆盖部分模型错误；GLUE 受测三个消融列中全方法为 89.31/96.79/86.03，最后一列只小模型 83.09。覆盖旧预测的分母是覆盖子集，不能据之认证全部校准；小模型的数据与推理、追加 tokens 与大模型推理全付费。
- **NL2TL v1** [§3–4 表 2–3](https://arxiv.org/pdf/2305.07766v1#page=7)：先剥离领域原子词义成为抽象槽，再翻译到时序公式，最后由已定义 AP 绑定回域；T5-large 同 GPT-3 AP 选择的 95.13/95.03/96.73 跨表三个任务域，抽象公式或 AP 单项准确率都非真正目标语义认证。只评授权的良性数式测试，不把形式通过当执行许可或物理安全。
- **Aurora v1** [§3/4 表 1–3](https://arxiv.org/pdf/2305.08381v1#page=6)：共享低秩/低参数跨模态适配器、低训练参数不等低 FLOPs；同模型比较图-文和视频-文检索与问答，额外门控和历史特征仍运行，不用与冻结或全量微调的单指标外推全面效率。
- **MST-E 数据发布/人类校准**：[官方博文](https://research.google/blog/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/)和[原论文摘要记录](https://research.google/pubs/consensus-and-subjectivity-of-skin-tone-annotation-for-ml-fairness/)公布 19 位对象的 1,515 图、31 视频，分光照/姿态；5 地域的标注差异不能当成种族或生物量测，训练标注员后的某些照明条件比较不等任意图像都稳。数据条款仅研究 / 人类标注师校准，本协议明确不许拿图训练 ML 模型。有限人数与专家参考支持校准试验，不支持人群普遍“金标准”。相对既有尺度，是一个有采用限制的制品发布，深入审查其发生日期、用途与许可；不下载受版权保护图或视频。

## Symbol Tuning Ch29 窄幅 PRE 提案（只提交，不写）

[Ch29 Demonstration 数据定义了什么](../../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么)已区分训练监督和推理示例、随机猜测与错配示例，只需在既有 NatInst 段后补一条正交干预：**重命名标签但保持配对一致**，既不是随机错标，也不是只在推理改模板。

> 要测模型学到类别名称的旧语义，还是从示例学会了当前映射，可以一致地把同组输入和输出中的类名换成任意符号，保持原分类配对不变；这不等于打乱正确监督。[Symbol Tuning v1](https://arxiv.org/pdf/2305.08298v1#page=5)在 SFT 使用这种任务，并分别测有意义与无意义标签的 ICL：较大受测模型在没有类名线索时改善更明显，8B 的有意义标签一侧仍会退。解释时把标签空间、示例预算和原任务回归共同保存，不能由这种映射泛化推可懂任务、所有模型尺度都获益或线上推理省费。

## 代表性排除追加

独立 [Sudoku ToT v1](https://arxiv.org/pdf/2305.08291v1#page=8) 的三个各约十题小集合，在自定义规则 checker 与上限的多轮对比下确有改善，而 prompt-only 并未匹配相同检查次数、外部状态和调用预算。原文还把控制器和 checker 的可泛化设计列未来工作。当前项目只比较能转移的机制而不根据玩具解题率重收；不与 Yao 后来的同名研究合并。只做其公开玩具证据范围，未运行。

## 同期 Cross 与 Replace 对比

- 原榜 Cross #497–566 限模型系统主题作标题查漏。[Network-GIANT #514](https://arxiv.org/abs/2305.07898v1) 摘要收敛前提是强凸且光滑并在邻接网络上做共识，不提供大模型训练或其系统并行的对照；[OffCEM #525](https://arxiv.org/abs/2305.08062v1) 摘要研究上下文 bandit 的簇内局部正确性下 OPE，不涉及本项目模型本体或系统的多步 Agent 验收，代表性排除。非相关领域不扩列。
- Replace #664 [What Makes Pre-trained Language Models Better Zero-shot Learners? v2](https://arxiv.org/pdf/2209.15206v2)→[v3](https://arxiv.org/pdf/2209.15206v3)，14/14 页；正规化文字只出现作者机构与首页版本日期变化，不重列。
- #696 [PipeFisher v1](https://arxiv.org/pdf/2211.14133v1)→[v2](https://arxiv.org/pdf/2211.14133v2)，20/20 页。复核附 A–B 和 §4：旧版已有 P100/V100/3090 的 BERT/T5/OPT 曲线与沟通成本剔除、32/128 GPU 3.74/1.23 秒的非线性对照；新版重排/补写说明与计算资源，不是首次给出这些成本边界。预训练时长仍由步数与步时合成，不改变既有机制或预算决策。
- #724 [Why Can GPT Learn In-Context? v2](https://arxiv.org/pdf/2212.10559v2)→[v3](https://arxiv.org/pdf/2212.10559v3)，10/13 页。v3 表 5 新增 Kendall 排序对照，并分列两种诊断；原核心推导仍依赖放松的线性注意力。实际关联离同序很远，重要修订只采「关联支持相似，不证明内部执行相同学习规则」。
- #726 [Parallel Context Windows v1](https://arxiv.org/pdf/2212.10947v1)→[v2](https://arxiv.org/pdf/2212.10947v2)，14/18 页。v2 §4.1/表 3 增 HotpotQA 按对比和桥接问题的反向结果，及附 A 的不等长窗和训练样例规格；改变对分窗可用性的判断，重要修订。
- #797 [DDP v1](https://arxiv.org/pdf/2303.17559v1)→[v2](https://arxiv.org/pdf/2303.17559v2)，17/19 页。新附录 E.1/图 10 将两个现有分割图用于同一生成管线作少量示例，未给可比生成/约束成功率或改变原扩散机制，排除重要修订。只核文本实验设置，未提取示例图。
- #813 [Behavior Retrieval v1](https://arxiv.org/pdf/2304.08742v1)→[v2](https://arxiv.org/pdf/2304.08742v2)，15/15 页。主流程仍同状态/动作输入分布的相似轨迹检索、再拟合少量专家例。当前窗变动主要是相关工作和段落调整，未核出新受控比较或改变部署条件；不列重要修订，不读或采用非良性实现。
- ERNIE 本窗同一默认分支 API 重试实际 403（rate limit），未补出 Git 内容；只在能访问的同期官方分支或博客原件重开。
