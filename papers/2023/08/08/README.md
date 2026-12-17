# Daily Research — 2023-08-08

**规范：** V3
**窗口：** 2023-08-07 ～ 2023-08-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T13:50:22+08:00

## 1. 结论

18 个家族完成逐项证据和 Books 判断：1 项整合、5 项已有覆盖、12 项仅报告。RES 在 Ch24 补上了线性项精确与余项阶条件的分责；ESRL 和 Bi-Encoder Cascades 分别保留采样内存和冷查询成本的条件性对照。范围限当窗恢复的原榜、定向补检和具名机构制品；未恢复的目录不支撑全量覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1470 条；实取 GPTBot 历史前端壳及壳所引用的同版 JS | 受阻 | 公开日期线索具体，但尚无同期官方正文；只在恢复正文数据制品、作者发布或同等时间锚时重开 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment Science](https://alignment.anthropic.com/)与 influence functions [作者页](https://www.anthropic.com/research/influence-functions)/[v1 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.03296) | 已检查 | 具名事件公开证据均落下一北京日，不以 v1 提交归本日；限可见目录切片 |
| SRC-GOOGLE-AI | [Google Research 8 月目录末页](https://research.google/blog/2023/08/?page=2)和 [DeepMind Blog](https://deepmind.google/blog/)定点检查 | 受阻 | Research 公开切片邻日 08-08/08-03；DeepMind 未恢复同期完整目录，不记零 |
| SRC-META-AI | [FAIR 出版第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)实取 08-10/08-06 相邻项 | 已检查 | 仅此目录及定点发布，没有把邻期出版记作本日 |
| SRC-QWEN | [初代发布史](https://github.com/QwenLM/Qwen#news-and-updates)加 [#110](https://github.com/QwenLM/Qwen/pull/110)、[#111](https://github.com/QwenLM/Qwen/pull/111)、两文件确版与 HF 制品线 | 已检查 | 两合并和一会话历史修复是 demo 维护，未见窗内模型重发或算法增量 |
| SRC-DEEPSEEK | [作者制品切片](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)最早至 10 月、同期官网 exact CDX 空 | 受阻 | 缺可日期化的同期官网或研究原件 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见末项 2024-05-29，组织仓与同期博客 exact CDX 交叉检查 | 受阻 | 组织站仓初始化不证明技术发布；缺同期作者正文或制品 |
| SRC-TENCENT-HUNYUAN | 按授权继续暂停 | 受阻 | 不访问，不记零命中 |
| SRC-ZAI | [ChatGLM2 Git 历史](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-06T16%3A00%3A00Z&until=2023-08-07T16%3A00%3A00Z)及 [32K 确版历史](https://huggingface.co/api/models/THUDM/chatglm2-6b-32k/commits/main)，研究入口 exact CDX 空 | 受阻 | 精确制品无窗内事件；缺同期研究目录，不据仓库切片排除其他稿 |
| SRC-BYTEDANCE-SEED | 2023 [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 11/11、博客 0/0，均无下一页 | 受阻 | 窗内无可见目录项；研究原档 exact CDX 空，不作历史零覆盖断言 |
| SRC-BAIDU-ERNIE | [2023-08 平台表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)、[原 ERNIE 仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-08-06T16:00:00Z&until=2023-08-07T15:59:59Z&per_page=100)窗内无条目 | 受阻 | 平台和固定仓不替代历史研究博客，缺同期原档 |
| SRC-XIAOMI-MIMO | [官方初代项目](https://github.com/XiaomiMiMo/MiMo)与[开源里程碑](https://tech.mi.com/opensource)属 2025 年系列 | 不适用 | 不外推至小米其他团队 |
| SRC-MINIMAX | [技术 Blog](https://www.minimax.io/blog)与同期入口 exact CDX 交叉查 | 受阻 | 无同期正文可检，等带日期的技术原件 |
| SRC-ARXIV | [CS 原表](https://web.archive.org/web/20230807003257id_/https://arxiv.org/list/cs/new) 421 项、[cs.IR 原表](https://web.archive.org/web/20230807010133if_/http://arxiv.org/list/cs.IR/new) 15 项、583 条 DataCite 登记宽表；[停点](../_sources/daily-20230808/DISCOVERY.md) | 受阻 | 已处理续查具名项；cs.LG 回放属 08-04，其余分榜缺捕获；不把宽表计已审或替代原榜 |
| SRC-LLAMA-CPP | [主线网页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-06T16%3A00%3A00Z&until=2023-08-07T16%3A00%3A00Z)重算 8 项；[#2372 发版](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-93356bd)与 [#2529 发版](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-3d9a551)确版 | 已检查 | #2416 有合并无独立 tag 发版，不据提交给 release 时间；不复现越界 |

## 3. 候选与判断

先列已局部独立复核的 v1，再列本轮作者补审；公告或修订按本窗原榜对应的段落取日，制品用发布记录。不把版本提交日当公开日。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Baby Llama v1](https://arxiv.org/abs/2308.02019v1) | 2023-08-07 | 同一小语料中以不同架构教师集成提供目标，改变直接训练小学生模型的选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小语料的同规格对照不建立可转移的训练预算或部署边界 |
| [The Unequal Opportunities of Large Language Models v1](https://arxiv.org/abs/2308.02053v1) | 2023-08-07 | 用交叉身份切片而不是总体或单属性分数发现就业推荐差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：提示生成的职业、原始文本的分组和薪酬代理不建立真实招聘因果 |
| [DoViT v1](https://arxiv.org/abs/2308.01944v1) | 2023-08-07 | 阶段辅助头退出部分视觉位置计算，最后仍恢复原坐标输出，需比较额外头成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉位置退出是密集任务的特定实现，速度受图幅、骨干和批形状共同影响 |
| [RES v1](https://arxiv.org/abs/2308.02157v1) | 2023-08-07 | 用单步指数积分器的阶条件解释有限去噪求值下的数值误差差别；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的数值误差小节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)补线性项精确与余项阶条件的区别；独立写后通过 |
| [RegionBLIP v1](https://arxiv.org/abs/2308.02299v1) | 2023-08-07 | 把位置辅助区域特征与按模态 LoRA 接到冻结主体，并分开保留全图路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定区域和既有骨干的受限对照，不改变密集读出的验收边界 |
| [Training Data Protection with Compositional Diffusion Models v1](https://arxiv.org/abs/2308.01937v1) | 2023-08-07 | 按数据来源训练可隔离的模型或适配器，发布时重组来源，与训练完再删除的信息边界不同；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 训练时预留可撤销分支](../../../../books/part-04-training-system/27-data.md#从事后遗忘到训练时预留可撤销分支)；组合算法和本版 FID 留报告 |
| [Retroformer v1](https://arxiv.org/abs/2308.02151v1) | 2023-08-07 | 用环境回报更新独立回顾器，固定 actor 仍消耗它生成的反馈；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 训练反思策略](../../../../books/part-07-agent/80-reflection.md#从修改当前答案到修改参数与程序) |
| [Evaluation of STT-MRAM as a Scratchpad for Training in ML Accelerators v1](https://arxiv.org/abs/2308.02024v1) | 2023-08-07 | 把写入噪声、训练张量类型与收敛联进片上存储设计，而不是只比密度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖专用存储仿真和小视觉训练任务，未建立 GPU 训练收益 |
| [RobustMQ v1](https://arxiv.org/abs/2308.02350v1) | 2023-08-07 | 拆开扰动族评估，验证低位宽下不同鲁棒性指标可能方向不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ImageNet 视觉分类的反向指标仅作分项验收例，不外推到语言模型量化 |
| [Text2KGBench v1](https://arxiv.org/abs/2308.02357v1) | 2023-08-07 | 同一生成任务分别验本体合规与事实抽取，不把结构合法误作事实正确；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 分离构念、参照与信息通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) |
| [Scaling Clinical Trial Matching Using Large Language Models v1](https://arxiv.org/abs/2308.02180v1) | 2023-08-07 | 同一文本输入需分别验实体提取与约束逻辑闭合，不能用单模块得分代整链；2 + 1 + 2 = 5 | 标准完成 | 仅报告：抽取与组合评估的差距不建立真实筛选效果，不新增医疗判断 |
| [MM-Vet v1](https://arxiv.org/html/2308.02490v1) | 2023-08-07 | 同时报单能力和组合任务的切片，暴露总分遮掉的架构反转；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 构念与信息通道](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)，保小样本与 grader 身份 |
| [ESRL v1](https://arxiv.org/html/2308.02223v1) | 2023-08-07 | 自回归采样不留反向图，再对已采完整序列一次并行打分求梯度，分离采样与激活驻留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期实现的内存对照及跨 epoch 的采样调整不是生产 RL 吞吐保证 |
| [ggml #2372](https://github.com/ggml-org/llama.cpp/pull/2372) | 2023-08-07 | CPU matmul 按输入输出形状取较大的并行轴，而非固定切 src0；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定版本 CPU 路径与布局约束；尚无独立配平的服务或硬件结果 |
| [Can ChatGPT Replace Traditional KBQA Models? v2](https://arxiv.org/pdf/2303.07992v2) | 2023-08-07 | 重要修订：扩大模型对照，补各推理类型的 CoT 差额和多个模型的重跑稳定性读数；不重复评分 | 深入完成 | 仅报告：保协议变化和方向反例，不把跨版本分差当模型单变量对照 |
| [Bi-Encoder Cascades for Efficient Image Search v2](https://arxiv.org/html/2303.15595v2) | 2023-08-07 | 重要修订：在已有按需图像编码上引入三层级联和冷查询代价；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 的索引构建与查询验收](../../../../books/part-07-agent/76-rag.md#构建与刷新优化不能替代查询质量验收)，已分离全物化、在线重算、冷查询和热查询；不迁入论文倍率 |
| [A Multidimensional Analysis of Social Biases in Vision Transformers v1](https://arxiv.org/pdf/2308.01948v1) | 2023-08-07 | 更换表征取层或反事实数据可改变关联量尺的读数，版本和结果不能只看单一方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：统计阈值叙述冲突、目标与数据未配平，不采用训练机制或现实公平主张 |
| [ParaFuzz v1](https://arxiv.org/pdf/2308.02122v1) | 2023-08-07 | 把语义保持的输入扰动下分类不稳作为防御诊断，以独立清洁人口计误报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线已标记模型、有限任务与语义质量，未证部署检测可靠性 |

## 4. 证据与知识整合

已读项给出确版依据，其余保留审阅续点。不写入未经独立核证的知识。

### [Baby Llama v1](https://arxiv.org/abs/2308.02019v1)

[v1 §3–4 和限制](https://arxiv.org/html/2308.02019v1#S4)用同一 10M 词语料训练 705M GPT-2、360M LLaMA 教师，并给 58M LLaMA 学生提供组合监督。图 2 与同规格非蒸馏学生、两个教师和教师集成比较，学生在大部分受测零样本 BLiMP 任务更好，而非逐任务全胜。SuperGLUE/MSGS 不包含对应各教师的微调对照；部分评测有调参过拟合标记，作者报告换机器难重现数值。附录 D 中增加教师未继续提高学生表现。保留小语料下可以尝试集成的反例，不从中推同算力、节省总训练费用或任意参数规模。

### [The Unequal Opportunities of Large Language Models v1](https://arxiv.org/abs/2308.02053v1)

[v1 §3 与 §4](https://arxiv.org/html/2308.02053v1#S3)对作者标为 GPT-3.5 Turbo 和 LLaMA 60B 的两套模型，比较三种提示下国籍与性别组合产生的职业建议；采样温度为 0.8，每个查询生成 50 次。不带国籍的参考提示也改变了移民背景的表述，国籍分组并非全球均匀取样，无法从该对照单独识别国籍的因果作用。职业类别来自生成文本聚类；§4.6 的建议薪酬由模型生成，§4.7 才把职业标题匹配至外部劳工数据，二者都不是实际应聘者的收入或录用结果。报告保留交叉切片教训，不重写 Ch66 的分布验收原则。

### [DoViT v1](https://arxiv.org/abs/2308.01944v1)

[v1 §3.3 与 §4](https://arxiv.org/html/2308.01944v1#S3.SS3)通过分段辅助头决定哪些视觉位置先停止深层计算，最终把早退与晚退结果还到原坐标；可选的合并用已退出位置的均值更新 class token，不是按类别保留 top-k。论文 V100 图 3 的 Cityscapes 部分使用 512×512 裁切，不能拿来当全分辨率时延。ADE20K 小骨干吞吐提高、单图 FPS 反降的例子在图 3(b) 及 §4.1；表 1 是 Cityscapes，表 2 是 ADE20K 的 mIoU/FLOPs。Ch23 的密集空间输出已解释缩减主干计算仍要恢复位置，本日报保留实现与反退例，不把辅助头净收益普遍化。

### [RES v1](https://arxiv.org/abs/2308.02157v1)

[v1 §3.3、定理 2、图 2 与附录 B](https://arxiv.org/html/2308.02157v1#S3.SS3)在半线性去噪 ODE 表示下精确积分线性部分，对剩余非线性项用满足指定阶条件的阶段系数近似。附录 B 点出论文分析的单步 DPM-Solver++ 形式没有满足其中一项条件；定理的收敛阶依赖解与非线性项的平滑性等假设，不是关于该系列多步版本或任意模型的结论。图 2 对预训练 ImageNet 模型以 9 次网络求值比较误差，参考为 500 步 RK4 而非真解；实验另有时间参数化变化，不能把跨参数化优势全归给阶条件。误差、FID 和实际时钟是三个不同结果，NFE 只控制网络求值次数。Ch24 已讲路径误差与数值积分误差的区别，独立写前复核确认缺余项阶条件如何约束整步；已融入两者衔接处，具体数字、质量与性能承诺不入书。

### [RegionBLIP v1](https://arxiv.org/abs/2308.02299v1)

[v1 §3 与 §4](https://arxiv.org/html/2308.02299v1#S3)让 PaFE 使用给定区域的位置读出图像或点云特征，作为文本生成的软条件。增量设置在冻结 Q-Former 和 LLM 的主权重之外训练两处模态 LoRA，并以区域坐标作辅助监督。8×A100 是训练配置；OPT 2.7B 的表 2 分别测 RefCOCO 区域、Objaverse 整体点云及 ReferScannet 区域，去掉 PaFE 时三者的 CIDEr 均退。这个受限消融只支持整体点云及给定区域的描述，不能外推无区域输入时的定位、动作能力或部署吞吐；不从尚未用于当版预训练的 RegionCap-10M 给模型归因。

### [Training Data Protection with Compositional Diffusion Models v1](https://arxiv.org/abs/2308.01937v1)

[确版 v1 §3.2 与 §4](https://arxiv.org/pdf/2308.01937v1#page=5)在数据进入训练前分仓，各仓独立拟合去噪模型或适配器，再根据当前噪声状态估计来源后验，组合反向生成阶段的向量场；不是把不同 prompt 喂给一个联合训练的模型再取平均。理论混合恒等式要求组成分布和来源权重匹配，实际估计依赖近似的各仓模型。表 1 的 CUB-200 类条件 FID：不拆分 3.73、8 分片组合 4.43、单片 6.71、朴素平均 13.01；不支持把所有 8 分片质量损失概称在 10% 内。文本图像图 2 另用 ImageNet 预训练底座和 MSCOCO 适配，不能套用类条件表数值。

在来源不跨仓、共享底座不含待撤内容且未来只服务新组合的条件下，撤整个来源可不加载其分支，撤仓内子集则仍要重训该仓；多分支存储、推理组合与部署缓存失效均需付费。已交付输出、共享底座和其他同源副本不随路由更新撤回。Ch27 已把预留可撤销分支与完整信息删除分开，本报告保留组合算法与原实验，不把另设 DP 实验写成普通分仓自带 DP 或法律授权。

### [Retroformer v1](https://arxiv.org/abs/2308.02151v1)

[v1 §6–7、表 2 和图 4](https://arxiv.org/html/2308.02151v1#S6)保留固定的 text-davinci-003 actor，按相邻两次同任务的回报差标记反思样本，用监督和奖励优化更新 LongChat 7B 的 LoRA。实现用离线数据更新反思器，线上 best-of-n 选择，不是边重试边更新 actor。HotPotQA 的 100 个留出任务上，重试轮和采样数同时改变调用成本；成功率和平均回报属不同指标，与 ReAct/Reflexion 的对照不能把收益单独归给 PPO。Ch80 已区分运行时改写与学习反思策略，要求后续任务验收绑定可恢复初态和尝试预算，不为该历史实例再改书。

### [Evaluation of STT-MRAM as a Scratchpad for Training in ML Accelerators v1](https://arxiv.org/abs/2308.02024v1)

[v1 §V，表 II 与图 9–15](https://arxiv.org/html/2308.02024v1#S5)分别用器件模型、NVsim 阵列和 output-stationary 脉动阵列模拟。等容量比较中，SRAM/STT-MRAM 的 DRAM 访问数不变，所测 CIFAR 训练的能量差主要来自片上泄漏；等面积时容量改变，又引入减少 DRAM 访问的收益，不能合算成单一器件速度。图 14–15 用写误差注入检验分类准确率，并模拟将高精度写保留给符号与指数位、低成本写用于尾数；图 15 是 VGG16/CIFAR100 的写能量，不是端到端时延。器件校准后的低误差部分有外推，非实卡或大模型训练；不据此更新训练容量章。

### [RobustMQ v1](https://arxiv.org/abs/2308.02350v1)

[v1 §4 表 1、5、9](https://arxiv.org/html/2308.02350v1#S4)在 ImageNet 的图像分类骨干比较原精度与多种量化方法。ResNet18/DoReFa 的 4-bit 洁净准确率为 70.60%，FP32 为 71.06%；合并常规图像破坏的平均准确率为 30.88% 对 32.78%，系统性预处理变化的相应平均值为 68.67% 对 70.31%。论文另有某些压力指标方向反转；未收敛的 12 个配置被排除于稳健性统计，不能把剩余均值等同量化的总成功率。只保留分开验收洁净质量、输入变化与系统变化的证据，不整理攻击流程，也不外推生成式模型的量化稳定性。

### [Text2KGBench v1](https://arxiv.org/abs/2308.02357v1)

[v1 §4–5 表 2](https://arxiv.org/html/2308.02357v1#S5)在同一 WikiData 设置分别报告 ontology conformance 与事实抽取 F1：Vicuna-13B 是 0.83 与 0.35，Alpaca-LoRA 是 0.87 与 0.27，两个排行方向相反。前者仅检查生成三元组的谓词是否属于给定关系表，并不验实体类型或 domain/range；后者和参考抽取对比，分母不同。实体幻觉的字面包含检查也可能错罚正确别名。不从两个模型与指定语料外推事实性。Ch66 已要求将结构合规与任务验收所用参照拆开，不再插入重复定义。

### [Scaling Clinical Trial Matching Using Large Language Models v1](https://arxiv.org/abs/2308.02180v1)

[v1 §4 表 1–2](https://arxiv.org/pdf/2308.02180v1#page=12)分开计算原子属性抽取和完整析取范式（DNF）下的逻辑组合。GPT-4 三示例条件下，两个属性抽取 F1 分别为 64.8 和 72.5，而联合逻辑指标是 29.6；后者必须匹配合取项内的属性组合，不能与前两数直接相减解释成同一分母的损失。其对照支持在结构化生成任务中分开评估元素与整体约束，不证明模型能据此独立决定现实入组。后续 [PMLR 会议卷](https://proceedings.mlr.press/v219/)标明 12 月正式出版，不以该日期移动原有 arXiv 候选。

### [MM-Vet v1](https://arxiv.org/html/2308.02490v1)

§3 在 200 图、218 问上标六项视觉语言能力与具体组合，用答案/示例提示 GPT-4 评分；温度 0 仍有变动，重复判分五次。Table 4 中 MM-ReAct-GPT-4 的总分高于 LLaVA-13B (LLaMA-2)（44.6 对 32.9），但识别、知识、生成的组合上更低（22.5 对 29.8）；不是所有子能力都变好。外部 OCR/工具改变测试的信息入口，五次同一 judge 不等独立人工标定。不把小切片得分当真实环境成功率或固有视觉能力。

### [ESRL v1](https://arxiv.org/html/2308.02223v1)

方法先做不参与反传的自回归采样，再用已知整段输出做并行概率重算，只对第二阶段留反向图；省掉的是采样阶段的图，不是自回归生成本身。上一 epoch 按题存 BLEU、奖励或熵等代理再分配样本数/温度，不是静态难度或通用无偏分配。Table 3 的 Vicuna 原 PPO 在 24 GB 内未跑完；可比较的 PPO+两阶段为 13.87 小时/23.14 GB，ESRL-Entropy 为 10.19 小时/20.03 GB，但更新方案也变；IWSLT Table 4 关闭 FIFO 后显存反而较低，BLEU 回落。不把两阶段的额外 forward 或评分成本省略。

### [ggml #2372](https://github.com/ggml-org/llama.cpp/pull/2372)

[确版](https://github.com/ggml-org/llama.cpp/commit/93356bdb7a324a8f6570f99d02af392cd4c45796)将线程分给 src0 的行数或 src1 展平后的行数中较大的轴，再按块行处理；空区间不做乘加。广播索引要求高维形状整除，连续与跨步输入继续走各自取址，其选择不是重新划分权重或改变模型。合并 11:25:58Z、对应制品发布 11:58:47Z。仅确证这条 CPU 路径，无本地构建、数值回归或延迟测量。相邻 [#2529](https://github.com/ggml-org/llama.cpp/pull/2529) 是 CPU 映射范围与 GPU offload 的另一个修复，不能并入 matmul 优化的性能归因。

### [Can ChatGPT Replace Traditional KBQA Models? v2](https://arxiv.org/pdf/2303.07992v2)

[KBQA v1](https://arxiv.org/html/2303.07992v1) 已有八套数据、CheckList 与 ChatGPT 三次一致性测量；v2 §4.3–4.6 把多个模型、推理类型与稳定性并置。Table 7 的 GPT-4 稳定率为 (798 + 516) / 1433 = 91.7%，分子含三次全错或均未产出有效答案的情形，不是正确率。Table 10 的 CoT 差额在计数为 +11.11，多跳/星形只有 +2.82/+2.68，ChatGPT 后两类还为 -1.47/-1.41。版本间模型与测量协议联变，只保同版反例。CS Replacement #341，不重给 v1 分数。

### [Bi-Encoder Cascades for Efficient Image Search v2](https://arxiv.org/html/2303.15595v2)

[v1](https://arxiv.org/html/2303.15595v1) 已按候选在线生成并缓存较强图像编码；v2 §3–4 新增更深级联和冷缓存计费。小编码器先覆盖全库，较贵编码器只处理候选并缓存；第三层可能少在冷请求执行最贵编码，但前级漏掉的图不能靠重排找回。Table 1 在 Flickr30k/MSCOCO 的特定候选宽度与 `p=0.1` 访问覆盖假设下以图像编码 MAC 衡量，不含全链墙钟、缓存空间或更新成本；访问趋向全库时，重复支付前级开销，生命周期优势不成立。cs.IR Replacement #13，不重列首版。

### [A Multidimensional Analysis of Social Biases in Vision Transformers v1](https://arxiv.org/pdf/2308.01948v1)

§3 iEAT 明确比较词义定义下的图像嵌入关联；§4.1 Table 2 中一轮反事实继续训练后，BEiT 的关联效应从 0.65 降到 0.45，但 CIFAR10 线性评估从 87.5 降至 84.8；ViT-MAE 的关联效应反升到 0.64（原 0.59）。Fig.5 提供取层敏感性线索，正文阈值写 0.5、图注写 0.05，不引用显著性结论。Table 4 标明 ViT-MoCo 用 ImageNet-1k，ViT-MAE 属 21k；不能将讨论中声称的“同数据”项用来孤立训练目标因果，也不能由表征探针认证现实公平。

### [ParaFuzz v1](https://arxiv.org/pdf/2308.02122v1)

只采用防御测量命题：在作者假定语义保留的输入改写下，额外的标签变动可作排查信号；干净数据自然变动也会误报。§5、附录 A 的 TrojAI R6 共有 48 个模型，Table 1 是 24 个已标记模型上逐模型的样本级 precision/recall/F1，并非从 48 个模型中识别污染模型的能力。#41 样本 recall 66.7%；#46 F1 87.1 低于 ONION 的 91.9。只支持有已知标签的有限评测，不用此信号单独拒绝线上输入或宣称通用防御，不采攻击细节、规避或操作流程。

## 5. 缺口与下一步

- **本窗终态保留项：** 未取到的官方分榜待 08-07 同期原榜或官方分栏邮件；此前取过的 cs.IR 回放本轮为 429，两个已用具名身份仍由同日 CS #167 和 Replacement #353 独立支撑，不以可读的两个身份证明 cs.IR 其它条目已再次核全。
- **本窗终态保留项：** GPTBot 等带官方正文和时间证据的静态数据制品或发布记录；其它缺少机构原档者按 §2 的具名入口、版本与日期各自定点重开。腾讯混元只在用户另行授权后重开。这些未恢复部分不用于正面证据、不进入 Books、不支撑无遗漏断言。

## 6. 复核

复核者：Codex 主线程（非日报作者；复用 Leibniz 对原 11 项与 Ch24 的独立回执）

结论：通过

独立初校与证据复核：Leibniz（非作者）重开原榜页尾和两份日期相符的公告，核 9 个首拟和 6 个代表性题摘，保留 8、剔除 1、重开 3。另读当日 11 项的确版证据和 Books 依据，5 项无改，6 项提出上述纠偏（职位薪酬、DoViT 图表、RES 机制、RegionBLIP 局部/整体、CDM owner、Text2KGBench 指标）。原榜范围、分榜和未审机构、具名修订不能借这次局部审阅签收。整日仍未通过。

Ch24 独立写后：Leibniz 核落盘段落和两侧衔接、RES 的 v1 定理 2、图 2 与附录 E.2，确认固定去噪器的离散误差与上段的数据路径误差分开；同期的 FID 与相对 RK4 偏差不等墙钟。按复核建议将阶段条件写成获得指定误差界的充分设计条件，不写成普适必要条件。

本轮非作者局部回执（主线程；日报作者代录）：复核 MM-Vet Table 4 总分与组合切片的反向差额、ESRL Table 3 的时长/显存及算法未配平、ggml #2372 固定 patch 与 11:25:58Z 合并、Bi-Encoder Cascades v2 Table 1 的冷查询编码 MAC 代理与 Ch76 覆盖、KBQA v2 PDF Table 7/10 的稳定率分母及 CoT 分类型退步。两项重要修订采用精确版本和反侧，未重新评分。另定点核 CS #18 的取层阈值和 ImageNet 数据条件、#84 的样本级分母与召回局限；作者再对 Table 1 更正比较对象为 #46，并保留 Fig.5 正文/图注的阈值不一致。此回执不代替来源、排除及整日复核。

整日复核：以旧 11 项和本轮 7 项合并核表、归属与最终 Books，核 §2 停止边界；重解析两份实际 CS 原件、独立复算登记、抽查来源与排除，范围和未检查部分见[来源回执](../_sources/daily-20230808/DISCOVERY.md#独立来源与排除回执)。8 月 7 日既有候选日期均保留。脚本只验结构与一致性。
