# Daily Research — 2024-08-06

**规范：** V3
**窗口：** 2024-08-05 ～ 2024-08-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:48:00+08:00

## 1. 结论

今天的材料从两个方向压实了系统边界。其一，**同一读取规则可以跨 token 数表达，并不意味着顺序、次数、因果可见性或运行成本都能忽略**：全可见 Attention 首版的条件定理已窄幅写进 Ch14。其二，**单个总体分数往往掩盖接口失败**：SQL 执行与填充值事实、约束逐条与整题履约、看懂缩略指称与主动建立对话约定，都应各自核验，不用同一指标替代。

本窗 arXiv 原榜 289 New / 45 Cross / 180 Replacement 是未经主题过滤及家族去重的展示量。保留 18 个唯一家族：首次公开证据 17 项、重要修订 1 项；16 项标准、2 项深入，1 处 Books 整合。未整榜全文、重扫周源或复现实验；覆盖限制和窗外版本线索见 §5。

## 2. 来源覆盖

原榜、题摘查询、排除和版本证据见[本日记录](../_sources/daily-20240806/DISCOVERY.md)。仅扫描每日组和当日实际触发的具名原件，不扫描每周入口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)按原 `pubDate` 落北京日，SearchGPT 07-25 与 Structured Outputs 08-06 分别在两侧。 | 已检查 | 当窗可见发布没有相关正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[官方 News](https://www.anthropic.com/news)及 [7 月解释性原文](https://www.anthropic.com/research/circuits-updates-july-2024)按 08-05 日期与模型/Agent/可靠性定位。 | 受阻 | 当前列表不能恢复本窗研究日档；7 月更新在窗外。 |
| SRC-GOOGLE-AI | [Research 8 月目录](https://research.google/blog/2024/08/)首个较早条目标 08-09，结合 [DeepMind 旧 Blog](https://deepmind.google/blog/page/9/)和 [Publications](https://research.google/pubs/)限模型、训练、推理、多模态。 | 已检查 | Gemma 2 的落窗 v2 只更新署名，不是新蒸馏或部署结果。 |
| SRC-META-AI | [FAIR 第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)的 2024 段末为 08-08、[第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)首为 07-29，核目标夹口及 SAM 2 同家族原发布。 | 已检查 | 目录未见本窗条目，不以索引日签发首公开。 |
| SRC-QWEN | [原 RSS](https://qwenlm.github.io/blog/index.xml)从 Qwen2 到 Qwen2-Math `08-08 +08:00`、Qwen2-Audio 08-09。 | 已检查 | 该时间区间可见 feed 无本窗发行。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/#date-2024-08-02)和[作者仓](https://github.com/deepseek-ai)限架构、缓存、API 训练/推理边界；具名缓存发布 08-02。 | 已检查 | 不把跨站推荐当本窗重发。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog) 07-31 至 08-28 段、[作者仓](https://github.com/MoonshotAI)限当日相关线索。 | 已检查 | 可见平台范围未见本窗变化，不代完整作者研究目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停该入口与不可分割材料。 | 受阻 | 只有用户明确恢复后定点重开。 |
| SRC-ZAI | [正式 Research](https://www.zhipuai.cn/zh/research)配 [GLM-4](https://github.com/zai-org/GLM-4)与 [CogVideo 作者版本记录](https://github.com/zai-org/CogVideo/blob/main/README.md)等具名对象。 | 受阻 | 未找回本窗 Research 日档；CogVideoX-2B/3D Causal VAE 官方开源标 08-06，不倒填。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)、[技术博客](https://seed.bytedance.com/en/research)按 2024 年访问英语/中文接口至最后返回的 cursor。 | 受阻 | 可见论文英语 47/52、中文无子项，博客未还原本窗分页。 |
| SRC-BAIDU-ERNIE | [官方 Blog](https://ernie.baidu.com/blog/zh/)及[千帆历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 8 月段与 [作者仓](https://github.com/PaddlePaddle/ERNIE)。 | 受阻 | 已知服务边界不代原 Research 日档。 |
| SRC-XIAOMI-MIMO | [首个项目仓](https://github.com/XiaomiMiMo/MiMo)的 2025 年时间边界。 | 不适用 | 当窗尚无该研究来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)与 [作者仓](https://github.com/MiniMax-AI)，限目标日及语言、长上下文、多模态/训练系统。 | 受阻 | 可见目录和后期自述未恢复当日技术列表。 |
| SRC-ARXIV | 恢复[原始 CS 三段](https://web.archive.org/web/20240805013308id_/https://arxiv.org/list/cs/new)，按 CL/LG/AI/CV/RO、系统分类和检索/Agent 的相关主题读取题摘；重要修订按 exact 版号局部核。 | 已检查 | 仅使用公告归属，不拿 08-02 提交日等同公开。FANNO 的代码归属和可见性另见 §5。 |
| 表外：[FANNO 作者仓](https://github.com/sustech-nlp/FANNO) | arXiv v1 触发，作者 README 的日期与[当前可见最早提交](https://github.com/sustech-nlp/FANNO/commit/ad1ed2453471dd1fb48bb111b7f3d7d0ce34ab39)仅用于归属核对。 | 受阻 | 08-02 所称代码公开没有同期可核快照，不作当窗原稿/实现的证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hybrid Querying Over Relational Databases and Large Language Models](https://arxiv.org/html/2408.00884v1) | 2024-08-05 | 将生成的未知字段与 SQL 结果各自验真，运行成功不替值源验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型基准、受限 SQL 组合与字符串真值 |
| [PERSOMA](https://arxiv.org/html/2408.00960v1) | 2024-08-05 | 先选历史，再把每项文本映射成模型可消费的表示，隔开历史长度和文本预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：MovieLens/PaLM2 实验未证通用个性化记忆 |
| [POA](https://arxiv.org/html/2408.01031v1) | 2024-08-05 | 在共享蒸馏中按步抽取弹性学生，部署导出实际窄模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像编码器、训练采样与导出能力的限定对照 |
| [Impact of Hyperparameters on LLM Inference Performance](https://arxiv.org/html/2408.01050v1) | 2024-08-05 | 硬件切换会改变批与 GPU 数配置的适用性，不能照搬旧最优点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者固定任务和旧版本，未证延迟或新硬件等价 |
| [Adaptive Contrastive Decoding](https://arxiv.org/html/2408.01084v1) | 2024-08-05 | 将检索信息的过度放大改为按有/无上下文相对不确定性调节；2 + 1 + 2 = 5 | 标准完成 | 仅报告：随机噪声实验不等事实风险校准 |
| [Dissecting Dissonance](https://arxiv.org/html/2408.01091v1) | 2024-08-05 | 把同模态和跨模态指令冲突作为独立检查面；2 + 1 + 2 = 5 | 标准完成 | 仅报告：带构造器、评价器的诊断，不归因于自我意识 |
| [Task Prompt Vectors](https://arxiv.org/html/2408.01119v1) | 2024-08-05 | 使用微调 soft prompt 相对初始化的差量作新任务起点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一底座、具体任务与初始化敏感性 |
| [CFBench](https://arxiv.org/html/2408.01122v1) | 2024-08-05 | 对同一回答分开逐条、整题和优先级判定，评价对象不是同一分母；2 + 1 + 2 = 5 | 标准完成 | 仅报告：判分模型、阈值及覆盖局限 |
| [Actra](https://arxiv.org/html/2408.01147v1) | 2024-08-05 | 同段信息充分可见但未来段封闭，用动作 query 读出同一动作的各维；2 + 2 + 2 = 6 | 标准完成 | 仅报告：行为克隆、训练消融与闭环条件 |
| [Nested Music Transformer](https://arxiv.org/html/2408.01180v1) | 2024-08-05 | 用组间主解码与组内小解码同时保留复合 token 和组内依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：codec/符号序列分解，不证通用 serving 收益 |
| [FANNO](https://arxiv.org/html/2408.01323v1) | 2024-08-05 | 文档、指令、回答分阶段；用选择次数和代理分数调节合成种子复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：种子和语料组成的局部消融，不证自动事实标注 |
| [UnifiedNN](https://arxiv.org/html/2408.01331v1) | 2024-08-05 | 以同一执行对象编排多个训练任务，分开单租户完成时间和整体完成时间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型和调度对照，不证明状态可共享或普遍训练加速 |
| [MuChoMusic](https://arxiv.org/html/2408.01337v1) | 2024-08-05 | 置换或损坏音频后测同一问答，检查文本捷径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定数据/模型/任务下的音频依赖 |
| [Hallu-PI](https://arxiv.org/html/2408.01355v1) | 2024-08-05 | 把日常图像扰动纳入幻觉验收，测干净输入总分看不到的失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部受控扰动、问题种类和评价方式 |
| [Data Debugging is NP-hard for Classifiers Trained with SGD](https://arxiv.org/html/2408.01365v1) | 2024-08-05 | 区分线性损失可分解和 hinge 类损失下子集搜索的复杂度；2 + 1 + 3 = 6 | 标准完成 | 仅报告：单指定测试点上的线性分类/精确可行性 |
| [Transformers are Universal In-context Learners](https://arxiv.org/html/2408.01367v1) | 2024-08-05 | 对 token 分布连续的目标，同一近似器可跨输入数工作；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#context-measure-approximation) |
| [Talk Less, Interact Better](https://arxiv.org/html/2408.01417v1) | 2024-08-05 | 在同一参照游戏分开测理解和自发说法压缩，识别输出能力不随输入理解自动迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参照场景与受控模型角色 |
| [Do Language Models Plan Ahead for Future Tokens? v2](https://arxiv.org/html/2404.00859v2) | 2024-08-05 | 重要修订：给原有跨位置梯度干预增加相同训练数据、一轮预算的 Pythia 尺度反事实；不重复评分 | 深入完成 | 仅报告：已预训练短上下文对照，不能证明真实规划 |

## 4. 证据与知识整合

### [Hybrid Querying Over Relational Databases and Large Language Models](https://arxiv.org/html/2408.00884v1)

§4–5、SWAN 120 问四库的 Tables 3–4：先让模型补库外字段再执行查询；GPT-4 Turbo 5-shot 的查询结果集合准确率与生成单元格字符串 F1 用不同分母，排序、筛选或 `LIMIT` 会让错误单元格不体现在最终结果里。只在受控 schema/数据上证实两个验收面不可互换，不提供可信外部数据出处或大规模数据库性能；本项目现有验证应依独立数据来源，不采用该实例替换。

### [PERSOMA](https://arxiv.org/html/2408.00960v1)

§3.1、§4.1/4.3 Tables 1–3：按采样历史选电影，把文本编码后按项映射为 soft prompts；Perceiver 可以压成固定 20 token，却不是 History50 的最佳配置，MLP 的 F1 较强，且同窗文字基线超过可用上下文。证据限 MovieLens genre、PaLM2 XXS 与所用数据分割；不支持跨用户共享缓存、可删除性或同等可读历史，新事件仍须验证状态新鲜度。

### [POA](https://arxiv.org/html/2408.01031v1)

§3 Fig.2、§4：完整/student 子网读 teacher 的跨增强目标，子网还蒸馏同视图完整学生；导出不同规模模型无需在服务时动态裁同一个网络。作者以 ViT/Swin/ResNet 的 kNN、linear probe 与下游任务分开验，有超网采样和分支蒸馏成本；截取的子模型是不同版本，视觉实验不保证任意规模、下游最优、训练算力或服务质量普遍占优。

### [Impact of Hyperparameters on LLM Inference Performance](https://arxiv.org/html/2408.01050v1)

§III–IV，RQ1/RQ4 和 Fig.5：vLLM 的批与 GPU 数吞吐面不单调；HF Pipelines 的 V100/A100 重调实验比较目标硬件内的旧配置与重新选参，不是 GPU 升级本身的倍率。模型、提示分布、版本和吞吐口径限定观察，聚合 tokens/s 不是固定并发下的时延/SLO；不照录摘要的百分比。部署时应在新目标设备及真实请求分布重新核边界。

### [Adaptive Contrastive Decoding](https://arxiv.org/html/2408.01084v1)

§2.3–§3/Table 1：对同一步的有/无检索条件各取得 logits，用两侧的 token 分布熵调上下文读出权重，比较未知答案加 gold 语料、已知答案遇 noisy 语料。代码和检索成本不替质量测量，两路前向也需要付费；低熵可能只是自信地错，TriviaQA/NQ/PopQA 的随机负例不能代表真实冲突证据。只保“上下文不是默认越放大越好”的实证边界。

### [Dissecting Dissonance](https://arxiv.org/html/2408.01091v1)

§3–5 区分语言/语言、图像/语言冲突与不同难度切片；例如语言内 GPT-4 的作者 prompting 分支不总超过 3-shot。两组比较并非同模型组、同构造过程，不可单独归因模态差；检测到不一致也没有解决冲突的权威来源选择或可执行安全判断。只采用评价必要性。

### [Task Prompt Vectors](https://arxiv.org/html/2408.01119v1)

§3.2、§4.1–4.4：单任务 prompt 的变化量用于另一次 prompt 学习的初始化，可加多个源任务的变化量后训练目标；不是在执行时无条件叠多个任务能力。T5-base 的 NLI、主题、情感分类对照有不同 few-shot、初始化和任务距离，TREC 是初始化稳健性的反侧；独立适配与源任务成本仍在。作为窄初始化备选，不改变书稿的训练状态/权重身份。

### [CFBench](https://arxiv.org/html/2408.01122v1)

评价式 1–3 将每题内部的约束比例、全约束通过、以及主要约束全满足且次项达到阈值分开。Table 2 的 GPT-4o hard 切片三者实际不同，不说明模型排序翻转。GPT-4o 也是作者判分器；次项权重、阈值及实际人员/接口验证分开，不能让高逐条分代签全题可用或验证生产策略。

### [Actra](https://arxiv.org/html/2408.01147v1)

§3/Figs.1–3/7：同段里的语言、观测或动作 token 有各自的可见性，动作 query 从已经取得的观测读出多维 action，不等待同一个动作内前一维先提交。§4 Table 3 的消融逐级移除目标和模块，不从联合差额分配唯一因果；受测仿真/机器人、视觉输入及训练数据不认证实际时序、控制稳定或真实安全。执行安全仍由低层回路单独验收。

### [Nested Music Transformer](https://arxiv.org/html/2408.01180v1)

§3、Fig.1 与 §4.4–4.6：外层读 compound 历史，内层用组条件及已经采样的子 token 自回归，不能把子 token 并行独立当真。Table 2 的 EnCodec 音频中，该模型 NLL 优于 flattening，但条件 FAD 反退；§4.6 听测是符号 MIDI，不移给 codec 音频。外层序列缩短仍有内层串行与额外 cache/训练成本，未验证等码率、等长度的服务时延。

### [FANNO](https://arxiv.org/html/2408.01323v1)

§3.2、§5.3、Table 4 与 Figs.3–4：先从有分布约束的原文产生种子，再用历史选择次数和代理分数决定新指令更常参考哪些种子，检验与随机迭代的差。作者用指令长度当反馈的一部分，不是真值；对照的下游平均改进不覆盖每一项，TruthfulQA 有反侧。开源生成模型不用专有标注 API，不等免费、独立真值或强于所有人工集。这里只用 08-05 可证的 v1 和作者实验，不存在本次代码复现。

### [UnifiedNN](https://arxiv.org/html/2408.01331v1)

实现与调度段及图 3–6：把不同模型并入同执行 job，子模型各自的优化器、loss 与 checkpoint 仍分开；优先级影响交付顺序，单独的 checkpoint 功能才支持子模型暂停和恢复。PyTorch 2.0/CUDA 11.7 上选取的小 CNN 对照中，高优先级早完与整体完成不是同一口径；另有小 Transformer/XLM‑RoBERTa 的局部对照。未认证公平、多租户资源上限、故障隔离或 LLM 收益，不把调度/内存计划认成跨模型 kernel 融合。

### [MuChoMusic](https://arxiv.org/html/2408.01337v1)

§4–5/Fig.6b 将匹配音频替换成白噪声或随机曲目，同样的问题仍有模型保持成绩；五个开源音频语言模型中只有部分通过作者依赖性测试。选择题、英文本标签和有限音乐类型均约束结论；不因音频消融变差就确认模型采取真实音乐推理或把结果外推到语音模型。

### [Hallu-PI](https://arxiv.org/html/2408.01355v1)

§3–5/Table 2、Fig.2 分别测原图、噪声/模糊等扰动与部分配对场景。替换条件后某些对象存在、属性和关系项的失败不同；不是每一类都共享相同原图反事实，目标标签在裁切后也需要对应观测。外部 Hallusionbench 和小 CIFAR-10 附加样本只是作者局部验证；不将扰动等同恶意攻击，也不代产品验收。

### [Data Debugging is NP-hard for Classifiers Trained with SGD](https://arxiv.org/html/2408.01365v1)

§3–4、Thms.3.1、4.1/4.4 关注是否存在一份训练子集，使给定 SGD 训练的线性分类器修复一个指定测试点。线性损失可以分解每样本更新，在其假设下线性时间判定；某些 hinge 类条件即便低维也不能同样处理。最坏情形、指定学习率/顺序/阈值和单点反事实不等一般数据集抽取的实测复杂度；不采用为日常清洗的全局保证。

### [Transformers are Universal In-context Learners](https://arxiv.org/html/2408.01367v1)

§2.1–2.4 式 6–10、Thm. 1 以及 §3 的构造：普通全可见 softmax 的离散加权平均能等价写成归一经验测度读出；Attention/逐 token MLP 交替，对紧集上的弱收敛连续目标实现统一近似。固定目标/误差后参数可不随 token 数重选，head 数随输出维度，不能据此固定不同精度下的 MLP/深度。v1 明示因果版留待后续；未给误差到训练资源或推理成本的可操作界。针对 Ch14 仅讲了固定输入规模构造的缺口，已写入[现有表达边界段](../../../../books/part-02-model/14-self-attention.md#context-measure-approximation)，把同一近似器、是否编码位置/次数、训练与运行预算分开；不把结论扩到所有 Attention。

### [Talk Less, Interact Better](https://arxiv.org/html/2408.01417v1)

§3–6：speaker 重复指代与 listener 解码分别跑，读出长度、重复、新词率和选择正确性各自统计。五个模型均未与人相同地自发优化 speaker 话术，特定模型可以在明确提示下缩短；listener 的 GPT-4 行为不同。重复原句导致低新词率不能算自发形成共享 convention；某些 API 不允许同样的历史反事实，不能推成所有多模态交互的上限。

### [Do Language Models Plan Ahead for Future Tokens? v2](https://arxiv.org/html/2404.00859v2)

[v1](https://arxiv.org/html/2404.00859v1) 已有 myopic 训练（隔离未来位置损失对旧 hidden 的梯度）及合成/GPT-2 对照。本次只采用 v2 新增 §5.2、Figs.7/9 与 Appendix D.2.2：同一个 Pythia 预训练 checkpoint 的普通与 myopic 路径用同一数据、学习率和 batch；14M–2.8B 在 Pile 采样的 10M 个 64-token 序列训练一轮，大模型部分验证切片的差额变大。尺寸间各用不同的起点与超参，不是从零控尺度的训练对照；差额也未确定真实前向电路、特定隐藏状态的语义或通用规模临界点，不把作者的规划解释写成事实或 Books 结论。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- Anthropic、Z.ai、Seed、ERNIE、MiniMax 的本窗原研究目录、可见分页缺口见 §2；取得带日官方快照/可判定分页或具名原件后，只重开受影响来源与家族。暂停来源和指定 OpenReview 对象不经替代路径恢复；AI for Science 仍不纳入。
- [FANNO](https://arxiv.org/abs/2408.01323v1) 08-05 原榜证明该 arXiv 正文的公开；现仓回顾的 08-02 “paper on arXiv” 对应同 ID 提交，与原公告不是不同的公开正文。08-02 所称代码存档无法证实，现仓可见初提交只能证明现仓历史，不替 2024 可用性。只保留这条代码缺口；有可核同期 artifact 或独立更早正文再分别重开实现与归属。
- 窗外：[Transformer 普适近似 v2](https://arxiv.org/abs/2408.01367) 另有 10 月提交的因果扩展线索，不倒填到 8 月 v1。未在本次重开其他月份；需要对该版本另判正式公告与贡献。

## 6. 复核

复核者：本次任务独立代理 `aug06_review`。
结论：通过

核对当窗原榜中的全部 18 个家族（17 New、1 Replacement）的实际版本、逐项证据和 Books 决定。先按题摘校准语义准入，再抽核四个代表性排除、五个未采用修订和 OpenAI、Google、Meta、DeepSeek、Moonshot、Z.ai 的具名日期边界。不把榜单显示量当候选或全文工作。独立核过 Pythia 改的是一轮的数据与对照而非 wall-clock，FANNO 代码保留也不影响可证 v1 正文的狭义采用。Ch14 的实际段落另经写后复核，明确非因果首版、位置与计数和可训练性/运行成本边界。V3 结构校验通过；历史原件和暂停范围不作正面证据。
