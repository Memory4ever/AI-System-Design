# Daily Research — 2023-04-12

**规范：** V3
**窗口：** 2023-04-11 ～ 2023-04-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:56:04+08:00

## 1. 结论

本窗 arXiv 综合公告、15 个候选家族及唯一的 Ch76 实际写入均已独立复核。FlexMoE 重新分配专家副本以缓解动态热点，但达标训练成本不等每步更快；GenRet 的训练前缀也不免碰撞、合法目录和末端排序。通义千问同窗产品及 beta 公告不披露可审架构；CAPOT v2 原有结果不重复。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research index 的[早捕获](../_sources/daily-20230412/OPENAI_RESEARCH_20230411072713.html.gz)和[晚捕获](../_sources/daily-20230412/OPENAI_RESEARCH_20230411151708.html.gz)可见 Research Papers 最新日期均为 03-17；[News RSS](https://openai.com/news/rss.xml) 1492 项当窗一条防御性漏洞披露计划，按范围排除。 | 已检查 | 限两版本可见 Research 列表和 RSS 切片，不查利用细节或推全站无遗漏。 |
| SRC-ANTHROPIC | CDX 精确 `anthropic.com/research` 及 `anthropic.com/news` 本窗 200 空。 | 受阻 | CDX 空不是同期源空，缺历史 Research 与具名原件。 |
| SRC-GOOGLE-AI | [Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-10T16:00:00Z&published-max=2023-04-11T16:00:00Z&max-results=50)无本窗；CDX 精确 `research.google/pubs/`、`deepmind.com/research` 200 空。 | 受阻 | Blog 切片与 CDX 不证明历史 Publications 全集。 |
| SRC-META-AI | `ai.meta.com/research/` 与 `research.facebook.com/publications/` 本窗精确 CDX 200 空。 | 受阻 | 需同窗目录或具名 FAIR 研究原文。 |
| SRC-QWEN | [阿里 04-11 原发布](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)和当窗 `qwenlm.github.io/` CDX 200 空；官方产品线存在，beta 非公开技术报告。 | 受阻 | 有具名发布，没有同期官方研究目录；排除该公告的研究准入，不排除所有其他事件。 |
| SRC-DEEPSEEK | 注册首页本窗精确 CDX 200 空，未见同期可定位技术档。 | 受阻 | 只用对应日期的官方文字、版本或目录，不能由后续模型反推早期无发布。 |
| SRC-MOONSHOT | `platform.kimi.com/blog` 本窗精确 CDX 200 空；[现行官网](https://www.moonshot.cn/)是后来产品的入口，不给本窗原文。 | 受阻 | 不能从当前页面或空索引断品牌、产品不存在。 |
| SRC-TENCENT-HUNYUAN | 依用户暂停，不访问。 | 受阻 | 解除暂停后才重开。 |
| SRC-ZAI | [ChatGLM-6B 主仓本窗 commits](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-10T16%3A00%3A00Z&until=2023-04-11T15%3A59%3A59Z&per_page=100)四条实际补丁：LoRA 表补值与精度、批量/累积文档纠正与端口覆盖删除、项目列表。Research CDX 200 空。 | 受阻 | 无新的可采用机制或独立比较协议，只证具名仓变更内容；提交日期不代首次公开或机构同期目录。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)以 `x-tt-locale` US/CN × 论文/博客四切片复核为 11/0/0/0，无下一页；北京 `PublishDate` 当窗无，邻界 02-20、05-25。 | 已检查 | 不使用先前缺正确 locale 的零结果；仅限现行可筛年档。 |
| SRC-BAIDU-ERNIE | [develop 分支定窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-10T16%3A00%3A00Z&until=2023-04-11T15%3A59%3A59Z&per_page=100)数组为空，官方技术博客精确 CDX 200 空。 | 受阻 | 分支查询和空索引都不替同期技术发稿。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)始于 2025-04；不向其他小米模型线扩展适用性推断。 | 不适用 | 无，仅指注册 MiMo。 |
| SRC-MINIMAX | 中文官方博客本窗 CDX 200 空，英文由超时重试为 200 空。 | 受阻 | 缺同窗可按日检查的技术档或具名正文，不以空捕获宣布零发布。 |
| SRC-ARXIV | [同窗榜](../_sources/daily-20230412/20230411.arxiv.20230411010618.html.gz) 1–747，New 442、Cross 56、Replace 249；[当日筛选](../_sources/daily-20230412/SCREEN.md)含约定主题及精确修订。 | 已检查 | 仍按主题和安全范围，不宣称全榜逐篇；DataCite 当窗 980 DOI、4 页只作辅助。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlexMoE: Scaling Large-scale Sparse Pre-trained Model Training via Dynamic Device Placement](https://arxiv.org/pdf/2304.03946v1) | 2023-04-11 | 将专家路由压力映成可分配、可同步的副本迁移；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 低频 placement 与副本负载、同步及失败回退 |
| [Why think step-by-step? Reasoning emerges from the locality of experience](https://arxiv.org/pdf/2304.03843v1) | 2023-04-11 | 数据观测的局部性而非步骤数量决定部分推理收益；2+1+3=6 | 标准完成 | 仅报告：可控合成条件推断，不作开放域能力解释 |
| [Decoder-Only or Encoder-Decoder? Interpreting Language Model as a Regularized Encoder-Decoder](https://arxiv.org/pdf/2304.04052v1) | 2023-04-11 | 分离 source 与已生成 target 对归一权重的竞争；2+1+2=5 | 标准完成 | 仅报告：限定 seq2seq 模型及较小数据制度，不改 Ch18 的通用架构结论 |
| [Learning to Tokenize for Generative Retrieval](https://arxiv.org/pdf/2304.04171v1) | 2023-04-11 | 训练可生成可重构的离散文档标识，保留目录与冷启动成本；2+2+3=7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 码的可区分性](../../../../books/part-07-agent/76-rag.md#码的可区分性生成覆盖与对象曝光是三份分母)，[独立 POST 通过](../_sources/daily-20230412/BOOKS_POST_INDEPENDENT.md) |
| [ARNOLD: A Benchmark for Language-Grounded Task Learning With Continuous States in Realistic 3D Scenes](https://arxiv.org/pdf/2304.04321v1) | 2023-04-11 | 语言目标连续容差及抓取 oracle 将误差独立分账；2+1+2=5 | 标准完成 | 仅报告：保仿真测量设计、不从中选择真实控制器 |
| [Harnessing the Spatial-Temporal Attention of Diffusion Models for High-Fidelity Text-to-Image Synthesis](https://arxiv.org/pdf/2304.03869v1) | 2023-04-11 | 空间区域影响的注意力混合权随去噪步优化；2+1+2=5 | 标准完成 | 仅报告：局部控制收益以每提示优化为代价 |
| [A Cheaper and Better Diffusion Language Model with Soft-Masked Noise](https://arxiv.org/html/2304.04746v1) | 2023-04-11 | 词组扰动日程与每步 CE 改变连续状态到词表的学习接口；2+1+2=5 | 标准完成 | 仅报告：任务为短文本控制，四项还依赖采样期分类器 |
| [Reflected Diffusion Models](https://arxiv.org/pdf/2304.04740v1) | 2023-04-11 | 训练和采样显式共享反射边界，限定投影近似成立域；3+1+3=7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的边界 flux、overdamped 反射与步长限制 |
| [SwiftTron: An Efficient Hardware Accelerator for Quantized Transformers](https://arxiv.org/html/2304.03986v1) | 2023-04-11 | 对 INT8 算术与非线性一起设计流水和数据格式，避免回退浮点成为瓶颈；2+2+2=6 | 标准完成 | 仅报告：综合工具估算不是新硅的吞吐证明 |
| [WebBrain: Learning to Generate Factually Correct Articles for Queries by Grounding on Large Web Corpus](https://arxiv.org/html/2304.04358v1) | 2023-04-11 | 以段落和候选引用显式联接检索、重排、生成的对照；2+2+2=6 | 标准完成 | 仅报告：标记、真实支持、正确率与 oracle 差分别验 |
| [InCoder: A Generative Model for Code Infilling and Synthesis](https://arxiv.org/html/2204.05999v3) | 2023-04-11 | v2→v3 重要修订：普通代码 infill 新增双向可比 baseline，揭示原对照选取限制；不重复评分 | 深入完成 | 仅报告：补普通代码测量，不改训练机制或通用编程能力 |
| [SVDiff: Compact Parameter Space for Diffusion Fine-Tuning](https://arxiv.org/html/2303.11305v3) | 2023-04-11 | v2→v3 重要修订：单主体跨注意图训练正则，瞄准 token 对背景泄露；不重复评分 | 深入完成 | 仅报告：附录定性证据不足以新增适配标准 |
| [AutoQNN: An End-to-End Framework for Automatically Quantizing Neural Networks](https://arxiv.org/html/2304.03782v1) | 2023-04-11 | 拆开量化方案搜索、层位宽学习与模型生成，不把平均位宽当完整执行成本；2+2+2=6 | 标准完成 | 仅报告：旧 CNN/LSTM 与后端无端到端服务测量 |
| [EMP-SSL: Towards Self-Supervised Learning in One Training Epoch](https://arxiv.org/html/2304.03977v1) | 2023-04-11 | 数据遍数少不等实际环境计算少；比较同目标的 crop 数与墙钟；2+1+2=5 | 标准完成 | 仅报告：有限图像域与配方，不能外推每种规模速度 |
| [RESPECT: Reinforcement Learning based Edge Scheduling on Pipelined Coral Edge TPUs](https://arxiv.org/html/2304.04716v1) | 2023-04-11 | 用学习的图切分分配逼近 ILP 所选流水，同时区分求解耗时和实际推理；2+2+2=6 | 标准完成 | 仅报告：端侧固定硬件和代理代价，不作为 LLM 调度选型 |

## 4. 证据与知识整合

### [FlexMoE: Scaling Large-scale Sparse Pre-trained Model Training via Dynamic Device Placement](https://arxiv.org/pdf/2304.03946v1)

v1 §3.1–3.4 给每专家一个或多个逻辑 vExpert 单元，同卡共享权重，跨卡 Expand 复制参数和优化器状态，Shrink 回收资源，Migrate 交换位置。按最近 token 负载更新放置，再分给同一逻辑 expert 的副本；梯度需按实际副本组同步。这不是改模型的路由目标或发新专家。§5 在 8 A100/节点、NVLink 3.0 和高速节点间网络上比较 DeepSpeed/FasterMoE；DeepSpeed 部分迭代更短但容量截断使 token 利用/达标步数不同，Fig. 5 的 1.70×/1.30× 平均是作者的端到端效率比较，不能唯一归因换位。慢变化假设、状态搬运、同步和调度计算均计费；不同精度、网络与目标不外推。Ch36 已分别覆盖专家副本位置和本轮负载、权重与 optimizer 副本、失配时重建同步组和回退，实例不重复写入。

### [Why think step-by-step? Reasoning emerges from the locality of experience](https://arxiv.org/pdf/2304.03843v1)

v1 §§2–3/Table 1 控制 Bayesian net 的观测变量子集，比较直接估计、带相关/无关中间变量、自由生成。真实局部邻域训练让从未共同出现的变量可借中间变量改善条件概率 MSE；错邻域下所有估计都高误差，全观察或训练见过的对上直接估计已很接近，继续生成中间变量反而可扰动。中间变量是否 d-separate 是实验诊断，不是运行时可用的真实结构。额外自回归步骤和估计样本不是免费；限合成分布、同一训练模型和概率任务，不推出开放域 CoT 长度、自然语言解释忠实或人类思考机制。

### [Decoder-Only or Encoder-Decoder? Interpreting Language Model as a Regularized Encoder-Decoder](https://arxiv.org/pdf/2304.04052v1)

v1 §§3–4 将拼接使用的一向 self-attention 重表述成 source 编码与共享权重的 source/target 读取；在所列有界假设下分析源输入扰动的灵敏度上界，而非任意现代模型的实际信息量。PALM 部分读口把 source 权重从累计 target token 的竞争中隔开，另有 SAE。§5 Tables 1–2：IWSLT'14 的 PALM 平均 31.91 BLEU、移除 SAE 31.46，同参数；WMT'16 的 ED 21.8、PALM 21.0、去 SAE 19.0。这两组不能合为统一架构胜负；PA、可见域、预训练/辅助目标有交互，保作 seq2seq 诊断。

### [Learning to Tokenize for Generative Retrieval](https://arxiv.org/pdf/2304.04171v1)

v1 §3/Figs. 2–3：文档编码读出短离散 ID，docid→文档重构用候选检索判别，每阶段增加一位、冻结既有 prefix，query→ID 联训；码字重分配减少闲置/碰撞，不能保证目录无歧义。§5 Table 2 NQ320K 未见测试 Recall@1 为 62.5，对 NCI 54.5、用额外标注的 GTR 61.9；Tables 4–5 说明域外切片非统一改善，未见文档仍先分配合法 ID；碰撞时论文返回所有匹配文档并任意打乱，不把它当部署排序。Table 6 的索引测量不含模型训练、在线各行 Top-K 不全相同；离线编码、码本/ID 重写、beam/目录和回归都必付，不能领用无需索引的上界。渐进联合训练在 Ch76 的训练分支单段写入，保留旧目录合法性与排序约束，见[写后交接](../_sources/daily-20230412/BOOKS_SAVE.md)。

### [ARNOLD: A Benchmark for Language-Grounded Task Learning With Continuous States in Realistic 3D Scenes](https://arxiv.org/pdf/2304.04321v1)

v1 §§3–4/Table 4 把目标对象、场景、连续终值拆开，对倒半杯等动作以任务定义范围及动作结束后持续观察来验收。例如 40–60% 必须维持两秒，经过目标并不等完成。额外给第一阶段真值用于隔离抓取错误，不是生产 oracle；PerAct 同 Test 总成功率从 42.47 到 oracle 55.24，不能和普通策略结果混用。模拟范围、模板语言和很小的 Franka 转移只支持切片设计，不认证任意物理动作成功或安全边界。

### [Harnessing the Spatial-Temporal Attention of Diffusion Models for High-Fidelity Text-to-Image Synthesis](https://arxiv.org/pdf/2304.03869v1)

v1 §3/Fig. 2 从短语预测布局，按区域分别混合全 prompt 与局部对象 prompt 的 cross-attention，权重在不同 denoising 步可变。§4.3 Table 3 同 GPT-synthetic 集比较全方案对象召回/空间关系 precision 47.2%/66.7%，固定时间权重后 43.8%/61.4%，去权重优化后 41.0%/55.6%。测量依赖当前布局与识别器，不是通用几何控制；结论明确每提示优化约十分钟，冻结 diffusion 主体并不等快速生成或零开销。

### [A Cheaper and Better Diffusion Language Model with Soft-Masked Noise](https://arxiv.org/html/2304.04746v1)

v1 §§4–6：按词重要性分组安排软遮盖，去噪步读出分类分布；E2E 餐馆文本约 50K、80M Transformer、序列 64、500 步、A100 四卡训练单卡抽样。Table 4 固定 Masked-Diffuse 的语义约束任务比较 Gaussian 75.3、随机 mask 78.8、相关性+熵软 mask 81.6；Table 5 同主体 CE 81.9 对 L2 81.1。Table 2 的 50 样本 68 对 80 秒是具体 Diffusion-LM 比较，加冻结 BERT 变成 700/920 秒而非无代价。四个控制任务用每步外部分类器梯度；长度例不使用该控制器。不能外推开放文本、免分类器、同实时预算或 MLLM 服务。

### [Reflected Diffusion Models](https://arxiv.org/pdf/2304.04740v1)

v1 §§3–5 在数据支持境内正向扩散，以法向反射与无通量边界条件构建反演/score matching。Prop. 5.1 把指定投影/折返和 Euler 离散在步长趋零下联系起来，不是任意有限步 clipping 等价或会正确定常。§6 在 ImageNet 64² 比较高 guidance 下普通与反射过程，展示饱和/空白和受限 ODE 可用性；Table 1 CIFAR-10 FID 2.72 落后 EDM 1.97，IS 10.42 是不同度量。成立条件约束域、边界、扰动与求解；没有全部训练和在线费用相等的对照，也不能扩写成任意隐空间或约束推理的定理。Ch24 紧邻 kinetic 分支处已明确 overdamped 直接反射并记录 localtime、必须处理边界 flux、有限步投影仅作条件数值处理。

### [SwiftTron: An Efficient Hardware Accelerator for Quantized Transformers](https://arxiv.org/html/2304.03986v1)

v1 §§III–IV / Tables I–III：张量乘法与 softmax、GELU 等近似整数运算分别走可串接模块，减少非线性回浮点。65nm 综合表 143MHz、273.0mm²，表中 DeiT-S 79.11 Top-1、预估 1.13ms；对 RTX 2080 Ti 的倍率混有综合/设计端与 GPU 基线，非同硬件各 kernel 单独隔离，更非新芯片实测。保量化误差、带宽、功耗和部署是否实际支持。

### [WebBrain: Learning to Generate Factually Correct Articles for Queries by Grounding on Large Web Corpus](https://arxiv.org/html/2304.04358v1)

v1 §§3–5 / Tables 1–4：从网页引用与文章段落建检索和生成数据，对生成声明引入 reference mark 与显式证据读口。FiD+BART Large 与 ReGen Large 的 QAGS 39.52/40.32、TripleScore 17.36/19.43，但在全库用可运行 ReGen 检索的 TripleScore 只有 13.68，oracle 19.43。发现、真实原文支持、标记质量与答案责权独立；存档构建、读索引、重排和验证都付费，不能把引用标记当纠错完成。

### [InCoder: A Generative Model for Code Infilling and Synthesis](https://arxiv.org/html/2204.05999v3)

本窗 Replace；[v2](https://arxiv.org/html/2204.05999v2) 已有将 mask span 放后面因果生成的普通代码补全方法。v3 §4 / Table 1 加 PLBART 和可用两侧上下文的 OpenAI 比较；HumanEval 单行 CM/codex 较大可用基线 pass 69.0/63.0，多行则 38.6/37.8，和原 L-R 24.9 的差不能平移到强对手。闭源模型数据/大小、提示模式和单测范围不一致，补的是实际评测反侧，不是新训练机制或生产代码可靠。只审普通编程任务。

### [SVDiff: Compact Parameter Space for Diffusion Fine-Tuning](https://arxiv.org/html/2303.11305v3)

本窗 Replace；[v2](https://arxiv.org/html/2303.11305v2) 已有奇异值适配、多主体正则和单主体快速适配。v3 Appendix D.1 / Eq. 10 新增单主体 L2 正则：以普通类别 token 的阈值注意图允许主体位置，让特化 token 缩小到该支持。Fig. 15 是有/无 CA 正则的定性对照，微调 800 步并用 prior-preservation loss，各比较用同一随机 seed 生成；Fig. 16 是特化 token 仍关注背景的现象图，Fig. 17 为另一个负提示消融，不支持 CA 结论。类别注意图找错仍可能失效。这里没有量化质量或身份保真证明，也不给推理节省；新增训练目标和阈值成本须分账。

### [AutoQNN: An End-to-End Framework for Automatically Quantizing Neural Networks](https://arxiv.org/html/2304.03782v1)

v1 §§3–6 / Tables 4、6：自动选算子量化函数，再训练连续代理对应的层位宽，离散后生成量化模型；平均位宽不是全部格式、packing 与 kernel 成本。ResNet50 报 2.27/32 权重／激活时 74.76，BSQ 2.30/4 为 75.16（两者不能当同精度）；PTB 的 LSTM PPL 116.7 对 HitNet 110.3，不是普胜。搜索和重训练、低位后端可用性与高精度回退各自计，不作基础模型端到端证据。

### [EMP-SSL: Towards Self-Supervised Learning in One Training Epoch](https://arxiv.org/html/2304.03977v1)

v1 §§2–3 / Table 3、Fig. 6：同图切多块并以 joint embedding 对齐，减少完整遍历数据的次数，但每张图的视图片段更多。CIFAR-10 达线性探针 90% 时，20 patches 用 8 epochs / 35 min，200 patches 用 5 epochs / 142 min；较少 epoch 不代表较少训练时间。小图像、视图尺度、探针和并行配方都要记，不能从此定任何主干的最佳 patch 数。

### [RESPECT: Reinforcement Learning based Edge Scheduling on Pipelined Coral Edge TPUs](https://arxiv.org/html/2304.04716v1)

v1 §§III–IV / Figs. 4–5：用合成图学习可行的流水切分而非每次解 ILP，并在实际 Coral Edge TPU 分阶段环境执行。10 轮各 1,000 次 ImageNet 推理，四／五／六级相对商业编译器平均 1.06×/1.08×/1.65×；局部 2.5×不作通用。六级的片上/片外参数缓存代理离 ILP 均差 6.31%；ILP 代理最优不等每个模型实测吞吐最优。把训练/搜索、编译耗时、跨级内存和可替代实际硬件区分，不迁到 GPU/LLM 服务。

## 5. 缺口与下一步

- **Books 已关闭：** GenRet 单段[独立 PRE](../_sources/daily-20230412/BOOKS_PRE_INDEPENDENT.md)与实际[独立 POST](../_sources/daily-20230412/BOOKS_POST_INDEPENDENT.md)通过，已释放 Ch76 局部。FlexMoE 与反射扩散属已有覆盖，不改 Ch36 或 Ch24。
- **本窗终态保留项：** §2 未恢复日档仅在同窗可按日期检查的目录、具名技术正文或明确公开的精确版本到手后定点重开；ChatGLM 提交对象不是发布证明，若发现带协议的可核独立评测或实际公开记录只重开该项；混元仅解除暂停后定点重开。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非本日报作者，未写 GenRet 正文）
结论：通过

[整日独立回执](../_sources/daily-20230412/FINAL_INDEPENDENT.md)核路径与北京源窗、实际三段公告、15 项确版证据、两项重要修订、代表排除与 Books 实际处置；已按其勘误区分 SVDiff 的定性图，不以此推量化结果。[GenRet 的唯一实际写入 POST](../_sources/daily-20230412/BOOKS_POST_INDEPENDENT.md)通过。
