# Daily Research — 2023-05-09

**规范：** V3
**窗口：** 2023-05-08 ～ 2023-05-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:53:37+08:00

## 1. 结论

同一期 arXiv 综合公告有三份实物回放，均为 456 条（269 New、45 Cross、142 Replace），不是审阅量。本窗审阅 30 个家族：27 个当窗论文 v1、两项有实质增量的论文更版、一项 ChatGLM 评估入口纠错，均只报告，未写 Books。BIRD 的正确性门限与执行时间分开，TAED 的流式延迟与离线质量分开；SALIENT++ 只采当窗论文的受控实验，不宣称仓库首发。IBM 具名答复只解释既有模拟配置，不列为候选。整日非作者终审通过，外部档案限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)1492 日期节点按 BJT 05-08 为 0；[Research](https://openai.com/research/)当窗精确 CDX 无正文。 | 受阻 | 需 Research 目录或定日原件，不拿 RSS 代研究页。 |
| SRC-ANTHROPIC | [当窗 12:36:56Z 研究页](https://web.archive.org/web/20230508123656id_/https://www.anthropic.com/research)实际最晚可读为 05-04 Composition & Superposition、其后 03-16；当窗无新增条目于该档。 | 已检查 | 限同期可见研究入口切片，不是源的全日事件流水。 |
| SRC-GOOGLE-AI | [定日 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-07T16%3A00%3A00Z&published-max=2023-05-08T16%3A00%3A00Z&max-results=50)实际 0；[当窗 Research 目录 JSON](https://web.archive.org/web/20230508151503id_/https://research.google/static/data/publications-6b671891ce3aae542da0d6bc830ef30afd77fc7b79637d1e7c01a73e6bacfbf3.json)实有 15,081 条跨年记录，2023 年 178 条无日字段。Research 目录页面、旧 DeepMind Research／Publications 精确 CDX 为空。 | 受阻 | Blog 已检；JSON 无法判日，缺定日目录、日志或具名公开正文。 |
| SRC-META-AI | [旧 FAIR Publications](https://ai.facebook.com/research/publications/)本窗精确 CDX 空；实读同期另域的 [首页](https://web.archive.org/web/20230508040157id_/https://research.facebook.com/)、[Publications 首屏](https://web.archive.org/web/20230508061624id_/https://research.facebook.com/publications/)和 [Blog](https://web.archive.org/web/20230508061826id_/https://research.facebook.com/blog/)，实际分页和相关主题 [查询停点](../_sources/daily-20230509/TAIL_SCREEN.md#机构同期实体)均无捕获。 | 受阻 | 首屏非日级发布证据，需同期后续页或具名定日研究事件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗精确 CDX 空；[阿里官方 04-11 模型公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)说明公开项目早于本窗。 | 受阻 | 缺当日期页，而不是项目不适用。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)当窗精确 CDX 空。 | 受阻 | 缺可定位至日界的研究原件。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)当窗精确 CDX 空。 | 受阻 | 缺旧目录、仓定日或当窗具名原件。 |
| SRC-TENCENT-HUNYUAN | 授权暂停，未访问。 | 受阻 | 仅用户解除暂停时重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当窗精确 CDX 空；ChatGLM 旧史 368 条，BJT committer 本日 2 条。[#954 正式合并事件](https://github.com/zai-org/ChatGLM-6B/pull/954#event-9186131972)实读为 05-08 12:18:32 BJT，另核评估生成长度的精确父提交。 | 受阻 | 已证有限公开项目变更；仍需同期研究目录，不能从合并推线上效果。 |
| SRC-BYTEDANCE-SEED | [2023 官方年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四组实取 11/0/0/0，均终页，`PublishDate` 无 05-08。 | 已检查 | 仅站点保留的已索引条目。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)当窗精确 CDX 空；[旧可达分支](https://github.com/PaddlePaddle/ERNIE/branches/all?query=legacy)计 512，BJT committer 本窗 0。 | 受阻 | 历史仓仅补查实际分支，无同期完整技术档。 |
| SRC-XIAOMI-MIMO | [小米官方业绩材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)载 MiMo 首开源推理模型于 2025-04 推出。 | 不适用 | 仅该公开项目。 |
| SRC-MINIMAX | [官方英文技术博客](https://www.minimax.io/blog)当窗精确 CDX 无正文。 | 受阻 | 缺当窗官方论文或系统说明。 |
| SRC-ARXIV | [01:20:31Z 实体](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)三段 Mon 05-08，连同两份回放有序 ID 同指纹；[主题和登记范围](../_sources/daily-20230509/ADMISSION_HANDOFF.md)限当窗约定专题，题摘用于判断可改变本项目决策的条目，确版和日期/版本去重见 §4。 | 已检查 | 不逐项审阅全榜；DataCite 只辅助发现与个别日期核对。 |
| 表外：[IBM AIHWKIT Q&A](https://github.com/IBM/aihwkit/discussions/504) | 两条答复 API 时间落 05-08 00:37 / 00:40 BJT，原帖落 05-07。实读正文说明模拟噪声和既有转换工具。 | 已检查 | 非新论文、无独立端到端对照或实际缺陷认定，不回填前窗。 |

## 3. 候选与判断

首批、八条具名补检与更版已有 [Russell 独立准入](../_sources/daily-20230509/ADMISSION_INDEPENDENT.md)，下表为 30 个已审阅候选的作者锁表。BIRD 只采用当期 v1 的正常评价条件，不重复计算项目发行；SALIENT++ 不把旧 Git 时间当已证实的公开日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hybrid Transducer and Attention based Encoder-Decoder Modeling for Speech-to-Text Tasks](https://arxiv.org/pdf/2305.03101v1) | 2023-05-08 | 语音条件 predictor 与单调流式 read/write 训练对接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 MuST-C 协议，延迟和离线精度不混。 |
| [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](https://arxiv.org/pdf/2305.03111v1) | 2023-05-08 | 把授权只读查询的结果正确、额外证据和执行效率分开验；3 + 2 + 2 = 7 | 深入完成 | 仅报告：BIRD v1 的实际配置和指标，不提供生产或安全结论。 |
| [Multimodal Understanding Through Correlation Maximization and Minimization](https://arxiv.org/pdf/2305.03125v1) | 2023-05-08 | 分开共同／个体模态表示并观察探针差别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可视相关不签唯一潜因子。 |
| [Program Synthesis for Robot Learning from Demonstrations](https://arxiv.org/pdf/2305.03129v1) | 2023-05-08 | 模型引导搜索，另以普通仿真示范一致性验候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界求解率与找到真程序的条件率分开。 |
| [Chain-of-Skills: A Configurable Model for Open-domain Question Answering](https://arxiv.org/pdf/2305.03130v1) | 2023-05-08 | 共享编码并按检索技能配置模块，区分共享预算和召回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 QA 证据链与分项对照。 |
| [Communication-Efficient Graph Neural Networks with Probabilistic Neighborhood Expansion Analysis and Caching](https://arxiv.org/pdf/2305.03152v1) | 2023-05-08 | 依据训练采样的纳入概率选远程特征缓存，分开复制与流水；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限受测 GNN 邻域采样，非 LLM KV 假设。 |
| [Understanding the Benefits of Hardware-Accelerated Communication in Model-Serving Applications](https://arxiv.org/pdf/2305.03165v1) | 2023-05-08 | 分开普通边缘模型请求的预处理、主机数据移动和进入 GPU；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原视觉 offload 与通信分段，非 LLM P/D 或生产 SLO。 |
| [VideoOFA: Two-Stage Pre-Training for Video-to-Text Generation](https://arxiv.org/pdf/2305.03204v1) | 2023-05-08 | 在图文基座与视频任务之间另加视频文本训练阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据及目标，不能签一项训练损失独立贡献。 |
| [AttentionViz: A Global View of Transformer Attention](https://arxiv.org/pdf/2305.03210v1) | 2023-05-08 | 共投影观察多样本 Q/K 模式而非逐个热图；2 + 1 + 2 = 5 | 标准完成 | 仅报告：诊断视图不等原模型注意权重或因果。 |
| [Verify-and-Edit: A Knowledge-Enhanced Chain-of-Thought Framework](https://arxiv.org/pdf/2305.03268v1) | 2023-05-08 | 先核普通问答的外证资格再改局部理由与答复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验到证据、答案正确和理由支持各自独立。 |
| [HiPool: Modeling Long Documents Using Graph Neural Networks](https://arxiv.org/pdf/2305.03319v1) | 2023-05-08 | 文档切片内编码后用图保跨片联系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文档分类，不当长上下文自回归。 |
| [A Large Cross-Modal Video Retrieval Dataset with Reading Comprehension](https://arxiv.org/pdf/2305.03347v1) | 2023-05-08 | 让文字视频检索区分可读 OCR 与普通视觉信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者文字集中任务和 OCR 成本。 |
| [MindGames: Targeting Theory of Mind in Large Language Models with Dynamic Epistemic Modal Logic](https://arxiv.org/pdf/2305.03353v1) | 2023-05-08 | 用规则明确多视角状态下可观察和可推出的命题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定形式题和评分，不认心理机制。 |
| [DisenBooth: Disentangled Parameter-Efficient Tuning for Subject-Driven Text-to-Image Generation](https://arxiv.org/pdf/2305.03374v1) | 2023-05-08 | 普通对象的共用概念和单图背景干扰分路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对象一致与提示遵从不是同一指标。 |
| [Optimized Table Tokenization for Table Structure Recognition](https://arxiv.org/pdf/2305.03393v1) | 2023-05-08 | 缩短表结构 token 串并让结构语法可局部查验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 TableFormer 协议，不等语义和总流水正确。 |
| [GPT for Semi-Automated Data Science: Introducing CAAFE for Context-Aware Automated Feature Engineering](https://arxiv.org/pdf/2305.03403v1) | 2023-05-08 | 生成普通表格特征、内部筛选和外层任务验证分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定授权数据、分类器和试验权限。 |
| [Descend: A Safe GPU Systems Programming Language](https://arxiv.org/pdf/2305.03448v1) | 2023-05-08 | 用静态所有权和执行资源限制普通并行代码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少数 kernel 的表达和成本，不当生态安全保证。 |
| [A technical note on bilinear layers for interpretability](https://arxiv.org/pdf/2305.03452v1) | 2023-05-08 | 以三阶张量解释双线性层的二次输入交互形式；2 + 2 + 2 = 6 | 标准完成 | 仅报告：架构的代数分析接口，不等真正的因果特征。 |
| [Parameter-Efficient Cross-lingual Transfer of Vision and Language Models via Translation-based Alignment](https://arxiv.org/pdf/2305.03510v1) | 2023-05-08 | 用平行翻译样本学习较小的跨语对齐增量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：翻译可得条件和语言切片，非全语言效率保证。 |
| [Black-box Prompt Tuning with Subspace Learning](https://arxiv.org/pdf/2305.03518v1) | 2023-05-08 | 用源任务训练低维连续提示子空间，再作受限搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需软输入权限及源任务覆盖，不是任意文本 API。 |
| [In-context Learning as Maintaining Coherency: A Study of On-the-fly Machine Translation Using Large Language Models](https://arxiv.org/pdf/2305.03573v1) | 2023-05-08 | 将滚动邻近窗口和同域／词面匹配分为不同供例策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通翻译数据与给定上下文权限。 |
| [Data Curation for Image Captioning with Text-to-Image Generative Models](https://arxiv.org/pdf/2305.03610v1) | 2023-05-08 | 生成替代错配图像并用回译式评分检查匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成输入与质量门限不能当真图或免费扩样。 |
| [Query Expansion by Prompting Large Language Models](https://arxiv.org/pdf/2305.03653v1) | 2023-05-08 | 生成扩 query 的召回提升可能牺牲前排准确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成不供事实、召回与排序两层必须分开。 |
| [A Suite of Generative Tasks for Multi-Level Multimodal Webpage Understanding](https://arxiv.org/pdf/2305.03668v1) | 2023-05-08 | 网页结构限定 global 输入并保留其它局部上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结章节内容及预算再测，不当通用长窗。 |
| [COLA: How to adapt vision-language models to Compose Objects Localized with Attributes?](https://arxiv.org/pdf/2305.03689v1) | 2023-05-08 | 经对象属性错配对照联合适配器与单模态适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：测试集定义与适配共变，非任意视觉理解。 |
| [Vera: A General-Purpose Plausibility Estimation Model for Commonsense Statements](https://arxiv.org/pdf/2305.03695v1) | 2023-05-08 | 使用受校准的 plausibility 打分来排序，而非验证事实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：取决于训练和持出分布，不能当证据。 |
| [LMEye: An Interactive Perception Network for Large Language Models](https://arxiv.org/pdf/2305.03701v1) | 2023-05-08 | 按请求重读视觉特征与固定映射做对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测图像问答和额外调用，不等在线可靠性。 |
| [ChatGLM-6B #954 训练评估与预测长度纠错](https://github.com/zai-org/ChatGLM-6B/pull/954#event-9186131972) | 2023-05-08 | 重要修订：固定 generation 总长替为源与目标上限加边界；不重复评分 | 深入完成 | 仅报告：指定代码消费者，非任意入口或线上修复证明。 |
| [Can In-context Learners Learn a Reasoning Concept from Demonstrations? v2](https://arxiv.org/pdf/2212.01692v2) | 2023-05-08 | 重要修订：新 FLAN 各尺寸和任务对照检验规模是否消除不稳定；不重复评分 | 深入完成 | 仅报告：新模型与模板均不同，不写普遍规模规律。 |
| [Progressive-Hint Prompting Improves Reasoning in Large Language Models v2](https://arxiv.org/pdf/2304.09797v2) | 2023-05-08 | 重要修订：新增数学难度分项，额外调用的收益另以预算衡量；不重复评分 | 深入完成 | 仅报告：原普通数学场景与额外计算，不等同费用或推理通用改善。 |

## 4. 证据与知识整合

### [Hybrid Transducer and Attention based Encoder-Decoder Modeling for Speech-to-Text Tasks](https://arxiv.org/pdf/2305.03101v1)
§§3–5/Tables 1–4 将语音条件 decoder 接入 transducer 读写训练。离线 MuST-C 与流式的质量／有效延迟分报：允许更多音频再预测可能提高 BLEU，不等同延迟下总能领先；作者匹配读写分布的目标也不是硬件服务计时。只取受测语向与条件，训练对齐策略和推理路径均须计费。

### [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](https://arxiv.org/pdf/2305.03111v1)
§§3–4/Eqs.2–4、Tables 2–3 只核授权普通只读问答。EX 以预测与参考查询的结果集匹配，VES 只给结果合格的一侧计效率，不能用速度补正确率。测试集的 ChatGPT + CoT EX 不给外部知识时为 28.95，允许给定外部证据才是 40.08；人工 92.96 同属有证据条件。受测查询引擎、数据、硬件和执行复测均是计量成本；无业务准确率、部署或安全认证。只报此测试协议的实测，不另向 Ch66 写入基准特有的 SQL 指标。早期网站 Git 对象和当窗 arXiv 正文的身份与时间分别见[定点记录](../_sources/daily-20230509/TAIL_SCREEN.md)，不宣称数据包同日首次公开。

### [Multimodal Understanding Through Correlation Maximization and Minimization](https://arxiv.org/pdf/2305.03125v1)
§§3–4/Tables 1–4 对共同、个体因素以不同相关目标约束；COCO 的 saliency AP 在无正则／加正则为 18.1／21.2，另一组共同目标与个体目标呈不同差异。视觉梯度只是可视诊断，额外正则、数据配对和探针影响结果，不能把语言与视觉独有因素称已因果识别。

### [Program Synthesis for Robot Learning from Demonstrations](https://arxiv.org/pdf/2305.03129v1)
普通仿真 §1、§5 通过示范约束验证模型排序的候选；在两分钟限额，80% 的基准返回一致解，在返回解的任务中 81% 单示范找回参考程序。两者不能相乘后宣称真实执行率，找到一致程序也可能与参考不同。整个搜索及约束检查计费，不采用现实行动细节。

### [Chain-of-Skills: A Configurable Model for Open-domain Question Answering](https://arxiv.org/pdf/2305.03130v1)
§§3–5/Tables 1、2、7 将检索、链接及重排组成不同技能配置；Table 7 在共同 BERT-base、HotpotQA 训练条件看共享／专用模块，而 zero-shot 表和共享预训另算。多跳结果依赖检索预算、分数对齐和实际证据质量，不把全部收益归专家隔离。

### [Communication-Efficient Graph Neural Networks with Probabilistic Neighborhood Expansion Analysis and Caching](https://arxiv.org/pdf/2305.03152v1)
§§5–6/Figs.4–8 对同一图的增量布局、复制和流水分步核，按节点 feature 随邻域采样进入 mini-batch 的概率优先缓存，不以度为唯一依据。复制影响总驻留，采样分布变后应重估；跨 1/8 机或与另一整套实现的相对倍率不能归因概率选择。限普通分布式 GNN 的带宽和工作集，不转写成语言模型 KV。前窗仓库记录没有证明那时公众已能读取同版论文或受控结果；[实物回放及更早线索](../_sources/daily-20230509/TAIL_SCREEN.md#两项系统提案的边界)与当窗论文分别留档，不宣称代码首发。

### [Understanding the Benefits of Hardware-Accelerated Communication in Model-Serving Applications](https://arxiv.org/pdf/2305.03165v1)
§§IV–V/Figs.5、8、12–14 的普通视觉 offload 分比较 TCP、host RDMA 与 GPUDirect。服务器处理原图与向 GPU 传客户端预处理数据不是同一条路径；上传优化也可能被预处理或 GPU 计算掩盖。计实际输入、设备和完整阶段分摊，不照搬摘要的 15–50% 到 LLM 服务或 SLO。

### [VideoOFA: Two-Stage Pre-Training for Video-to-Text Generation](https://arxiv.org/pdf/2305.03204v1)
§§3–4/Tables 2–4 分开图文初始化、中间视频文本训练和任务微调。Table 4 用受测字幕验证集 CIDEr 比多组中间目标，不能用字幕总分当普通视频 QA 时序推理效果。额外视频数据、采样和预训练均要承担，不从不同参数基线归唯一因果。

### [AttentionViz: A Global View of Transformer Attention](https://arxiv.org/pdf/2305.03210v1)
§§3–5/Figs.3、11 按头把多个输入的 query/key 共同降维，平移对齐中心改善读图。接近来自投影和调整，不能当实际 softmax 权重；后续要回到原维度和原始输入再查。仅作候选诊断，不授权机制、重要性或因果说明。

### [Verify-and-Edit: A Knowledge-Enhanced Chain-of-Thought Framework](https://arxiv.org/pdf/2305.03268v1)
§§3–5/Table 2 在普通 2WikiMultiHopQA 区分生成理由、查证与修改；同报告另有人审理由事实性、正确答案和两者不一致。检索可能找不到或找错；额外查询、证据选择及重写付费，即使原分数提高也不能证明每个改写由有效证据支持。

### [HiPool: Modeling Long Documents Using Graph Neural Networks](https://arxiv.org/pdf/2305.03319v1)
§§2–3/Tables 2–3 用分段图的传播与池化对照简单求和或低层聚合；某一层级对照 F1 为 0.648、Aggr-pna 0.633，限作者文档分类。段边与层级又改变信息可见和运算，非逐 token 长窗、生成延迟或通用质量证明。

### [A Large Cross-Modal Video Retrieval Dataset with Reading Comprehension](https://arxiv.org/pdf/2305.03347v1)
§§3–5 对含场景文字的视频检索另设文字读取分支，与视觉流对照；Table 1 区分场景文字、字幕和其它来源。Table 2 的 TextVR 文到视频 R@1 在同一 StarVR 流程中依次为无 OCR 7.4、仅 OCR 语义 13.1、语义加空间 16.5。OCR 选择、采样和文本相关性均会影响得分，不能把读字更好归通用视频理解；未评未见媒体的普遍质量，不下载示例。

### [MindGames: Targeting Theory of Mind in Large Language Models with Dynamic Epistemic Modal Logic](https://arxiv.org/pdf/2305.03353v1)
§§3–4/Figs.2–4 在规则固定的设定分显式规则、自然表述和零／少样本，模型规模和模板所得表现不全等价。标签由形式状态及观察权限定义，不能由几个条件的正确率判有心理状态或一般开放世界信念推断。

### [DisenBooth: Disentangled Parameter-Efficient Tuning for Subject-Driven Text-to-Image Generation](https://arxiv.org/pdf/2305.03374v1)
§§3–4/Table 1 在 DreamBench 分别计普通对象外观 DINO 和文字遵从 CLIP-T，背景提示与对象共享表示的分路会改变两方，不是同一个总体指标。受测参考图、附加调参及生成预算不等身份真值，不讨论真人复刻。

### [Optimized Table Tokenization for Table Structure Recognition](https://arxiv.org/pdf/2305.03393v1)
§§4–5/Table 1：同一个 TableFormer 深度设置的 OTSL/HTML 全部表 TEDS 同为 0.955；表内作者计时 2.73/5.39 秒，简单与复杂表的结构比较方向不同。语法更容易检查且序列更短，不等合并单元格、OCR 或端到端文档都正确。

### [GPT for Semi-Automated Data Science: Introducing CAAFE for Context-Aware Automated Feature Engineering](https://arxiv.org/pdf/2305.03403v1)
§§3–4/Table 2 对授权普通表格分类作特征提案和内部筛选，再在作者固定的外部切分上报 ROC AUC。特征候选的执行成功、用于选择的评价分、外层试样预算是不同信号；保原数据权限、运算和复评，不从有限分类试验签可自主执行程序或任意任务同收益。

### [Descend: A Safe GPU Systems Programming Language](https://arxiv.org/pdf/2305.03448v1)
§§3–5 在静态类型层约束资源归属和并行访问，对比的是普通 reduction、transpose、scan、GEMM 在 Tesla P100/CUDA 11.6 的实现。少量已表达程序的性能不等所有 CUDA 都受同样检查、全部故障已排除或没有迁移与编译成本。只保防御正确性的接口限界。

### [A technical note on bilinear layers for interpretability](https://arxiv.org/pdf/2305.03452v1)
§§2–4/Eqs.1–8：两个同输入线性变换的逐元素乘积可整理为三阶张量的二次交互，帮助表述某一双线性层的乘法项。参数张量可分析不等得到自然功能或真实因果电路，也不由展开形式推替代 GLU 的质量优胜。

### [Parameter-Efficient Cross-lingual Transfer of Vision and Language Models via Translation-based Alignment](https://arxiv.org/pdf/2305.03510v1)
§§3–4/Tables 1–3：对齐翻译文本空间后，用原图文任务的 Recall@1 多方向校验，翻译可用性改变低资源语言结果。适配器参数量小不代平行数据、翻译器及不同任务训练成本，也不从个别语言保证所有方向质量。

### [Black-box Prompt Tuning with Subspace Learning](https://arxiv.org/pdf/2305.03518v1)
§§3–4/Tables 1、3–5 对比从源任务学习的子空间与既有随机低维路径；实质权限是提交连续提示并以任务分数作优化，不是文本输入或可读取全模型参数。分类受益不确保生成都优；源任务适配、候选查询和真实下游评价均计。

### [In-context Learning as Maintaining Coherency: A Study of On-the-fly Machine Translation Using Large Language Models](https://arxiv.org/pdf/2305.03573v1)
§§4–5/Tables 2、4–5 分开外域检索、同域采样、同文档滚动窗口和窗口内顺序。近邻例子的主题与顺序共变，BLEU 或困惑度的局部变化不代表一般跨语言因果；限制可访问的人类译文、窗口费用和测试时上下文。

### [Data Curation for Image Captioning with Text-to-Image Generative Models](https://arxiv.org/pdf/2305.03610v1)
§§3–4/Tables 1–2 回译检验候选图能否保留原 caption 信息，生成模型和过滤器是额外新增成本。Round-trip 分是对齐代理，不证明合成原图级真实性，实际 caption finetuning 与回译指标分别报告。

### [Query Expansion by Prompting Large Language Models](https://arxiv.org/pdf/2305.03653v1)
§3/Tables 1–2 以同检索器比较原 query 和不同扩展提示；Recall@1K 增益可伴 MRR@10 或 nDCG@10 退步。生成的扩展词是搜索线索，不是可引用证据；新增模型调用和扩大检索人口均计费。

### [A Suite of Generative Tasks for Multi-Level Multimodal Webpage Understanding](https://arxiv.org/pdf/2305.03668v1)
§§3–5/Tables 4–7 以页面结构给不同序列哪些 token 能全局读取，分开近似 FLOPs 与真实任务的节选结果。输入更多段落、不同特征与初始模型会同时改变质量，不把长路由一个因素当全部证据，亦不从近似算量推线上速度。

### [COLA: How to adapt vision-language models to Compose Objects Localized with Attributes?](https://arxiv.org/pdf/2305.03689v1)
§4/Tables 1–2 在单对象、多对象和错配属性条件区分联合适配与单模态替代。MM-Adapter 在受测单对象 mAP 与双选多对象评价提供改善，但数据清洗、负例及架构配置限制迁移；不以可分辨属性证明开放世界感知。

### [Vera: A General-Purpose Plausibility Estimation Model for Commonsense Statements](https://arxiv.org/pdf/2305.03695v1)
§§3–5/Fig.6 从普通常识题组成 plausible／implausible 监督，另用温度调整输出以改善所见／未见 benchmark 的可靠度曲线。作者 ECE 和分类条件不是对某一给定事实有来源，更不能替检索授权或证据核验；分布变动需重新校准。

### [LMEye: An Interactive Perception Network for Large Language Models](https://arxiv.org/pdf/2305.03701v1)
§§3–4/Tables 1–2 的星号行只保留线性视觉映射，对照互动接口在受测多模态 benchmark 的差别。需要另核对动态访问、指令训练和视觉编码各自的消耗；不把若干问答指标解释为真实按请求看对目标或在线可靠。

### [ChatGLM-6B #954 训练评估与预测长度纠错](https://github.com/zai-org/ChatGLM-6B/pull/954#event-9186131972)
实际 GitHub 合并事件为 05-08 12:18:32 BJT；[486edfe](https://github.com/zai-org/ChatGLM-6B/commit/486edfed8144112489d620678aee2f7c2d939664.patch)只取 `ptuning/main.py` 中 evaluate/predict 的总长从固定 512 改为源上限＋目标上限＋1。不是 `max_new_tokens`、模型训练有效长度、实测故障率或在线推理修复；不采用同一合并中的其它变动。

### [Can In-context Learners Learn a Reasoning Concept from Demonstrations? v2](https://arxiv.org/pdf/2212.01692v2)
[v1](https://arxiv.org/pdf/2212.01692v1)已比较共享概念筛选与随机示例。v2 §4/Fig.3 新增多尺寸 FLAN 以及不同任务切片，但提示模板、近似概念、任务和架构仍可共同改变。只采用更大 checkpoint 未必消除该协议不稳定的受限观察，不把效果归为参数尺度的单因果。

### [Progressive-Hint Prompting Improves Reasoning in Large Language Models v2](https://arxiv.org/pdf/2304.09797v2)
[v1](https://arxiv.org/pdf/2304.09797v1)已有迭代提示和普通算术；新增 Table 9 按普通 MATH 难度分项，GPT-4 Complex CoT 贪心的作者总体比较为 50.36→53.90。迭代改了调用数和模型所见上下文；只报告同条件下收益与代价一起增加，不作同费、多模型或通用推理结论。

IBM 答复只解释普通模拟配置，不是实际设备或系统缺陷证明；不列候选。

## 5. 缺口与下一步

- 本窗无可执行的必要证据、Books 或来源待办。独立终审覆盖 30 项确版证据和仅报告处置。Otter / Deep RL 已核前稿实物，不重采；§3 的首版指当窗 arXiv 论文，BIRD 与 SALIENT++ 的公开网站、仓库及论文时标分别核验。
- 本窗终态保留项：§2 缺失的机构目录、Meta 续页及 Google/DeepMind 日级归属，仅在取得可落在北京时间 05-08 的同期目录、公开日志或具名第一方正文时重开对应项；未归属切片不用于正面证据、不进入 Books、不支持无遗漏断言。SALIENT++ 仅在取得窗前成功公开的同期回放、公开分发日志及同版论文或关键受控结果后，定点复核旧稿关系。混元只在用户解除暂停后重开。

## 6. 复核

复核者：本轮主协调，非日报作者

[整日独立终审](../_sources/daily-20230509/FINAL_INDEPENDENT.md)复用 [Russell 首批与定点准入](../_sources/daily-20230509/ADMISSION_INDEPENDENT.md)的三份公告实物，实际核对锁表 30 家族、代表排除、三个近线 Replace 父子版、Books 无改处置及终态来源限制。复核不等逐篇审阅 456 条或机构全日无遗漏。

结论：通过
