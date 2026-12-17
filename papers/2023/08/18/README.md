# Daily Research — 2023-08-18

**规范：** V3
**窗口：** 2023-08-17 ～ 2023-08-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:15:01+08:00

## 1. 结论

08-17 窗口验收 20 个候选家族。追加材料分开看双文本监督的权重、视频适配的训练目标、笔划与渲染接口、跨系统滤波的失效、输入供给调优及联邦训练的上行对象。#465 只收评价口径修订；#481 只保附录图注纠错，不增家族。ggml 只签静态差异，不作运行回归。Ch36 仅采用未压缩同轮上行的单向量重建，已过独立写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗无条目，相邻日期为 08-01、08-15、08-16、08-22 内的最近条目 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [现有研究目录第 1 页](https://www.anthropic.com/listing/research/sort-oldest/1)止于 08-08、[第 2 页](https://www.anthropic.com/listing/research/sort-oldest/2)始于 10-04，均有效返回；[新闻切片](https://www.anthropic.com/news?subjects=alignment)的 [08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)在窗外 | 已检查 | 限现行可枚举的带日目录及新闻切片，不视为当年全站 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；08-17 [CHITA 博客](https://research.google/blog/neural-network-pruning-with-combinatorial-optimization/)指向较早 [2302.14623](https://arxiv.org/abs/2302.14623)；CHITA++ 在 [ICML 2023 原稿](https://proceedings.mlr.press/v202/benbaki23a/benbaki23a.pdf)已有多阶段稀疏日程，博客不重计 | 已检查 | 博客/已见出版切片不能替代遗漏的 Google 研究日档 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；第 25 页邻项 08-14 与 08-19，不见当日带日期条目 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-16T16%3A00%3A00Z&until=2023-08-17T16%3A00%3A00Z)；9 项、窗内 2 个来自同一个 [#209 补丁](https://github.com/QwenLM/Qwen/pull/209.patch)，调整 Web demo 回调与历史，仍用既有 `chat_stream` | 已检查 | 限代码主线；不把会话 UI 的重生成当解码策略 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)当前可读，双域名同期 CDX 为空；[仓库早序](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5)由早次 403 恢复为 200，最早现存 DeepSeek-Coder 创建于 10-20；[截至 08-17 的公开组织仓库查询](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A%3C%3D2023-08-17&per_page=20)为 0、非截断 | 受阻 | 组织仓库切片已核；需同期官网目录或具名带日作者原件，不推断机构无发布 |
| SRC-MOONSHOT | [早期网站仓默认分支](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-16T16%3A00%3A00Z&until=2023-08-17T16%3A00%3A00Z)有效 OID `4501715…`，无条目与续页 | 受阻 | 需当期部署、博客或带日作者原件，仓库空不是机构空 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)可访问；[ChatGLM2 主分支日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-16T16%3A00%3A00Z&until=2023-08-17T16%3A00%3A00Z) 以有效 OID `cb8e8b4…` 返回空分组，无续页 | 受阻 | 需同窗机构研究目录或带日具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)与[仓库默认分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-16T16%3A00%3A00Z&until=2023-08-17T16%3A00%3A00Z)；有效 OID `c5d8c03…`，当窗空且末页 | 受阻 | 需同期技术博客/作者研究，平台日志与后来的项目线不代替研究覆盖 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)可读取；同期中英文目录和早期 API 站的精确 CDX 有效空 | 受阻 | 缺同期博客切片或具名带日作者原件 |
| SRC-ARXIV | [窗后快照 08-18 10:07:37Z](https://web.archive.org/web/20230818100737id_/https://arxiv.org/list/cs/new)三段标 08-17、1–481/481；补读 AI/CV/DC/PL/OS/MA 可读分段，按[登记切片](../_sources/daily-20230818/DISCOVERY.md#追加批的身份与停止点)核 621 个唯一 DOI、228 个目标分类命中，其中 227 个在 CS 榜、1 个补入 | 已检查 | 仅已恢复的主题、排序切片与实际具名修订；缺失的独立分类页及其替换不可由 v1 DOI 证全 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-16T16%3A00%3A00Z&until=2023-08-17T16%3A00%3A00Z)；12 项、窗内 8 条、末页；#2639/#2615/#2627/#2538 确版及其余窄变动见 §4/来源记录 | 已检查 | 仅静态核，不签 Metal 数值、容量或性能回归 |

[发现和本日恢复记录](../_sources/daily-20230818/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AutoGen v1](https://arxiv.org/html/2308.08155v1) | 2023-08-17 | 把多 Agent 控制改成显式消息到回复并有终止与人类交接，改变控制职责落在哪里；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT`，[Ch82 拓扑的执行合同](../../../../books/part-07-agent/82-multi-agent.md#拓扑的执行合同成员工作视图与交接)；消息路由不兼授权或验收 |
| [Time Travel in LLMs v1](https://arxiv.org/html/2308.08493v1) | 2023-08-17 | 用 dataset/partition 线索相对通用补全做干预，把记忆迹象与通用生成分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 训练污染、行为记忆与运行时泄漏](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [llama.cpp #2639 measure/eval 修订](https://github.com/ggml-org/llama.cpp/pull/2639#event-10115928932) | 2023-08-17 | 测量与执行如果用不同放置决策，容量规划可能失真；调整末块优先级以维持相同布局策略；2 + 2 + 2 = 6（正确性变化） | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 数值、接口与状态分别验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；静态分派、实际布局和运行验证分开 |
| [SpecInfer v2](https://arxiv.org/abs/2305.09781v2) | 2023-08-17 | 重要修订，不重复评分：原本文机制外补分布式和卸载端到端对照，不移动 [v1](https://arxiv.org/abs/2305.09781v1) | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48 验证驻留、搬运与执行成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#验证预算还要支付驻留搬运与执行成本) |
| [Bradley–Terry 文图偏好适配 v1](https://arxiv.org/html/2308.07929v1) | 2023-08-17 | 在冻结权重的 CLIP 条件向量上比较仅正样本和成对偏好，生成阶段另以人评验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch31 的成对偏好与 Ch24 的条件接口已有；不改基座或推理默认。 |
| [F3RM v1](https://arxiv.org/html/2308.07931v1) | 2023-08-17 | 把二维基础模型特征蒸馏到场景场，位置检测和位姿估计使用有空间约束的表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已分语言指代、空间和物理动作可行性；不由桌面试验扩大安全边界。 |
| [Ext-Sub v1](https://arxiv.org/pdf/2308.08090v1) | 2023-08-17 | 从反例 adapter 中提取与目标缺陷更相关的差分再做减法，比较抑制指标与原行为；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch30 参数差分与行为回归分责不变；不宣称数据不可恢复。 |
| [MemoChat v1](https://arxiv.org/html/2308.08239v1) | 2023-08-17 | 对摘要写入、选择和消费分别造监督，分别看阶段执行与下游回答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 构建、检索与授权](../../../../books/part-07-agent/77-memory.md#memory-的构建检索与授权不能相互替代)；反馈只能约束已有评价人口。 |
| [固定宽度算术外推 v1](https://arxiv.org/pdf/2308.08268v1) | 2023-08-17 | 将精确长算术失效进一步分成无规则错误与对高位不敏感的系统性错误；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 组合外推](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验)；不反推闭源模型算法。 |
| [文档生成查询的检索预训练 v1](https://arxiv.org/html/2308.08285v1) | 2023-08-17 | 把生成 query 当双塔预训练监督而非在线检索扩增，分开零样本与微调收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留训练期查询与运行时索引两项责任；不足以改 Ch27 的弱标签或 Agent 事实引用规则。 |
| [分阶段降低毒性 v1](https://arxiv.org/pdf/2308.08295v1) | 2023-08-17 | 把检测、局部改写和续写放入多阶段监督，以原语义／流畅性与毒性代理分别验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch31 的副作用回归不变；不以生成的自我判断代安全验收。 |
| [LEICA v1](https://arxiv.org/html/2308.08525v1) | 2023-08-17 | 为条件图像 token 对数似然加感知筛选和语义权重，独立检查排序与人工计分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已分代理、排序和独立真值；图像似然不等事实证据。 |
| [Ablating Concepts v3](https://arxiv.org/html/2303.13516v3) | 2023-08-17 | 重要修订：新增替代方案比较与无关概念保留测试；不重复评分或改变 v1 日期 | 深入完成 | 仅报告：Ch24 的生成约束与训练内容取回分开；小样本与代理不证明彻底删除。 |
| [Tem-adapter v1](https://arxiv.org/html/2308.08414v1) | 2023-08-17 | 给冻结图文基座的 VideoQA 适配增加训练期帧特征预测；对照可区分保留适配器与部署预测头的职责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；任务限定的辅助目标，不把含全片条件的训练改写成在线预测。 |
| [ALIP v1](https://arxiv.org/html/2308.08428v1) | 2023-08-17 | 保留原文本与合成描述，分开样本可信权重和两路配对权重，改变统一混合或硬替换的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；取受限混合对照，不把一致性门当监督真值。 |
| [InTune v1](https://arxiv.org/html/2308.08500v1) | 2023-08-17 | 缩放后用实测反馈在线重配输入级 CPU 与预取，区分固定配置、重新启动寻优与运行中调节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27 已有输入反馈、重测及切换预算，保 DLRM 场景对照，不推广该控制器。 |
| [Painter v1](https://arxiv.org/html/2308.08520v1) | 2023-08-17 | 把生成对象从整图读出换为可渲染笔划，允许下一轮读取画布状态；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；保输出接口的可行性，不采用定性的生成质量主张。 |
| [Can Transformers Learn Optimal Filtering for Unknown Systems? v1](https://arxiv.org/pdf/2308.08536v1) | 2023-08-17 | 用同先验下的新系统看 ICL 输出预测，再分开慢混合与观测噪声分布变化两种失效；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-SELF-ATTENTION` Ch14；留系统辨识的受控反例，不把输出相近当作内部算法识别。 |
| [Metacognitive Prompting v2](https://arxiv.org/html/2308.05342v2) | 2023-08-17 | 重要修订：披露多次实验取最佳并将示例自报置信度数值化，收窄结果可比性；[v1](https://arxiv.org/pdf/2308.05342v1) 不迁日期、不重复评分 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；择优读数及自报置信度均不能代独立留出或校准。 |
| [Stochastic Controlled Averaging for Federated Learning with Communication Compression v1](https://arxiv.org/html/2308.08165v1) | 2023-08-17 | 固定本地更新规则下由一份上行增量恢复模型与控制更新，把无损消冗和有损压缩拆成两个决定；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#federated-tensor-type-定义一轮协议能表达什么)；仅 Eqs. (2)–(5) 的未压缩消冗已落稿，独立写后通过。 |

## 4. 证据与知识整合

### [AutoGen v1](https://arxiv.org/html/2308.08155v1)

§§2、4 将一个 Agent 收到消息后发回复的行为注册到不同角色；回复为空或命中停止条件时不再推进，人可以插在每轮或需要时介入。§3 A1 表 2 的自主设置仅两道 MATH 题、每题每系统三次；A5 群聊的下一发言者由管理器策选，未隔离“拓扑本身”对调用、人工时长与正确率的影响。把消息和交接显式化不保证停机、角色合规或对外授权，Ch82 已分别描述这几项。[窗前 FLAML #1165](https://github.com/microsoft/FLAML/pull/1165) 与 [#1177](https://github.com/microsoft/FLAML/pull/1177)已有消息／回复实现，本窗仅收原版系统归纳与应用对照。原榜日期不随 09-25 机构介绍变动。

### [Time Travel in LLMs v1](https://arxiv.org/html/2308.08493v1)

§3–4 每个数据集切片抽 10 条，以有数据集名/分区的提示相对通用补全做干预，分开 ROUGE-L/BLEURT 代理、GPT-4 的逐条匹配判断和人工参考；后者校准的是可见回答，不是训练语料的金标准。七个数据集、两个模型、训练及测试/验证切片共 28 组，文中分区启发阈值仅描述受测设置。提示可诱发熟悉但非原样本的补全，阴性也不能证明没见过；Ch66 已分行为记忆、血缘和运行时泄漏。

### [llama.cpp #2639 measure/eval 修订](https://github.com/ggml-org/llama.cpp/pull/2639#event-10115928932)

[确版 #2639](https://github.com/ggml-org/llama.cpp/commit/a872a2b28eaefc8d464eaa535c94deeb501666f9.patch)提交 08-17 07:35:53Z、主线公开合入事件 07:35:54Z，均非发行时钟。将末段 free block 从普通 best-fit 中移出，只在其余段不足时用它，避免测量和实配的末段大小差异改变早期选择。这是修复分配策略一致性，不证明所有计算图余量充分、无碎片或部署未复现异常。

[#2627](https://github.com/ggml-org/llama.cpp/commit/fc8ef549e50087762a0b4f901cd74b2defcc6ae3.patch)另加 allocator parse order，让生命周期推导接收 Metal 并发调度顺序；[#2615](https://github.com/ggml-org/llama.cpp/commit/bf83bff6742c0f1795b4c18695a13a34ac7adf62.patch)去掉 MPS 依赖，对符合 Apple7 和布局条件的 matmul 引入自有 kernel 并区分 GQA 映射；均不同于 #2639 的内存规划订正。未构建或复跑，不以确版改写宣称所有 Metal 形状正确或等负载更快。Ch49 已按布局、接口和依赖分别验。

### [SpecInfer v2](https://arxiv.org/abs/2305.09781v2)

[v1](https://arxiv.org/html/2305.09781v1)已讨论 token tree、批量验证和卸载；[v2 §6、图 8](https://arxiv.org/html/2305.09781v2)新增与 FasterTransformer 的分布式对照和与 FlexGen 的端到端卸载对照。图 8 用单卡 A10 24GB 跑 OPT-13B/30B，不能沿用正文一处 A100 字样；更少目标验证轮次减少权重搬运次数，不让单次 HBM 搬运变便宜。分布式和卸载口径不合算；不把固定 workload 的作者结果移到高并发共享服务。Ch48 已分开 accepted progress、verify 轮次及驻留/搬运，无须重报机制首发。

### [Bradley–Terry 文图偏好适配 v1](https://arxiv.org/html/2308.07929v1)

§§2–3、Figs. 1–2：50 对训练、2,000 答案对测试时，CLIP-L 原向量／仅正／成对为 0.548／0.695／0.754；CLIP-G 成对 0.772 低于 CLIP-H 的 0.788，不能固定规模排序。生成实验才把改后条件喂给扩散，20 个固定提示、两人偏好投票；额外 5–7 步优化并非全参数重训或免费个性化。

### [F3RM v1](https://arxiv.org/html/2308.07931v1)

§3 和 Tables 1–2：将场景扫描的几何与由二维视觉编码器蒸馏来的特征绑定，文字查询另用对应语义空间读出，再用示范检索、抓取提议与位姿优化控制下游，不从 CLIP 相似分直接产生可信动作。两示范抓取／放置表 CLIP ResNet 39/50，语言控制另表总计 31/50；关系与宽泛指令各 4/10，几何误差和误指对象均见失败。场景重建、推理优化与控制均计费；不做工业可靠性或跨机器泛化证明。

### [Ext-Sub v1](https://arxiv.org/pdf/2308.08090v1)

§§3–5、Table 3：参数差分的目的不是宣称每个方向只有一种行为；直接减法也会影响可用语言行为。200 条混合指令在给定阈值下，一组直接减为 10.0% 而提取后减为 9.0%（各用给定权重）；合成顺序影响结果且 HaluEval 摘要存在反侧。语料/原适配、系数筛选、生成回归与分类代理需付费；不是严格机器遗忘或线上内容安全承诺。

### [MemoChat v1](https://arxiv.org/html/2308.08239v1)

§§3–4、Tables 3–4：训练 memo 写、读和回复三个动作；表 3 形态／实体重合度不代答复正确性。GPT-4-4k 自动评分中 MemoChat-ChatGPT 平均 70.76 vs 2k 文本基线 51.89，不等同预算：前者有额外记忆轮次和持久状态；13B 的 10k case 在 retrospection 反低于 1k。监督例中的格式也可能被复制；偏好与事实须用原会话与独立真值查，不签跨任务一致性。

### [固定宽度算术外推 v1](https://arxiv.org/pdf/2308.08268v1)

v1 pp. 3–6：字符级数字词表、独立加乘模型和倒序输出；在固定 padding 的三位训练、较高位变化测试中探测输入等价类。例如三位余数相同的两组输入仍能读出三位规则的和，不等于能算出四位真实结果。Fig. 3 的概率扰动与实验所示等价结构是有限模型、格式和任务，不能从测试行为证明通用进位电路。

### [文档生成查询的检索预训练 v1](https://arxiv.org/html/2308.08285v1)

§§3–5、Tables 1–2/Figs. 3–4：对比式把合成 query 拉近 passage；另一目标经 CLS 瓶颈借训练时 decoder 生成 query。先用随机 span、后用少量生成 query，作者的语料计数从 8.8M 降至 0.4M，不是等量端到端计时。用于生成伪查询的模型从 7B 到 13B 的零样本 MRR 22.6→22.7，受监督微调后排序不再一致；合成查询不是原文事实证据。

### [分阶段降低毒性 v1](https://arxiv.org/pdf/2308.08295v1)

§§3–5/Tables 2、11、12：较长局部改写在所测干预中让毒性代理下降，却降低语义相似；LLaMA-13B 的报告切片里 S-Adapter 的毒性代理优于 LoRA 的相应切片、参数明显更多且 PPL 反更高。人评分相关度大量并列；只报告评估取舍，不转录有害样例或把 RTP 阈值迁到生产。

### [LEICA v1](https://arxiv.org/html/2308.08525v1)

§§3–4、Tables 1–2：固定图与文本，一次前向取得编码图像的条件 token 似然；低频视觉 code 会让无权平均被少数块拉动。噪声合成对照与 11 个模型的 100 prompts 人评协议分开；Table 2 的 base Spearman 0.9181 高于无指数权重的 0.9091，Pearson 0.8979 却低于 0.9101。既非传感真值，也不证单图判定或同域以外普适排序。

### [Ablating Concepts v3](https://arxiv.org/html/2303.13516v3)

v2 的概念分布转移本已存在；v3 Appendix C/G 补负提示、Safe Latent Diffusion 对照和非目标整体质量检验。30K 随机 MSCOCO 样本、相同 50 步 DDPM 设定下，原模型 FID 16.35，ablation 后各模型均值 16.99±0.2；不是逐概念保真，也不能排除别名或其它条件重新激发。只取新版评价差额。

### [Tem-adapter v1](https://arxiv.org/html/2308.08414v1)

原榜 New #193。[§3 / Eqs. (3)–(7)、§4 / Table 2、Fig. 4](https://arxiv.org/html/2308.08414v1#S3) 冻结 CLIP ViT-B/32 的图文编码器，在视觉时序对齐和候选答案文本对齐之外，用历史帧特征及视文条件预测目标帧特征；MSE 只用于训练，推理保留两个 aligner 而不运行预测支路。预测 decoder 的历史输入有 mask，但 memory 还含视频对齐表示和文本，不能据此称为严格只看过去的预测。去掉自回归训练项时 SUTD-TrafficQA 和 MSR-VTT-MC 为 44.9 / 92.6，完整模型为 46.0 / 94.3；与只留旧 CLIP 的大幅差额不能全归到这一项。Fig. 4 仍有复杂推理失败，作者推理仍需抽取和编码 128 帧。Ch23 的[配对范围与帧级目标](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间)继续区分训练条件和部署证据，不新增严格因果或省费结论。

### [ALIP v1](https://arxiv.org/html/2308.08428v1)

原榜 New #195。[§3.1–3.4、Table 4、§4.4](https://arxiv.org/html/2308.08428v1#S3) 用 OFA 针对同图生成另一描述，不替换原网页文本；原文与合成描述的表示一致性给样本权重，图与各描述的一致性分别给两路配对权重，训练中参照各自历史相似度。两路对比损失分别合并该样本权重及配对权重。同 YFCC15M、ViT-B/32 的 Table 4，三门全开相对全关在 MSCOCO I→T 为 45.1→46.8，但 Flickr30K T→I 的 48.9 低于只开原文本配对门的 49.4。旧网页文本与合成描述可同时漏细粒度，OFA 制备与训练均计费；不把门值当人工真值，也不从门控推出两支噪声统计独立。与 Ch23 的[对齐论证](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)一致，保留配方与反侧，不写新的默认加权。

### [InTune v1](https://arxiv.org/html/2308.08500v1)

原榜 New #231。[§4 / Table 2、Eq. (1)，§5.1 / Fig. 7](https://arxiv.org/html/2308.08500v1#S4) 把 trainer 输入各级的 CPU / 预取资源增减做成受限动作；以实测流水线反馈在线更新离线预训的 DQN，奖励为吞吐乘内存余量比例，不是硬内存上限。两种以输入处理为瓶颈的工作负载为自有推荐与 Criteo；后者使用 25B+ 参数的 DLRM，参数主要在 embedding 表，batch 为 24,096。CPU 按 32→64→128→64→32 缩放；Fig. 7A 的输入流水吞吐相对普通 AUTOTUNE 为 2.05× / 2.29×，相对需要人工干预的替代方案约多 10–20%；§5.1 的两组实验约 10 分钟才稳定。所测是输入流水吞吐，不是整次训练完成时长；不承诺任意短任务、固定资源或缓存级收益和零 OOM。Ch27 [输入流水](../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同)已有观测、重测、切换和数据顺序的不同合同；不更换其通用控制策略。

### [Painter v1](https://arxiv.org/html/2308.08520v1)

原榜 New #238。[§2.2–2.3、§3.1–3.3 / Table 3、Fig. 2、§4.2](https://arxiv.org/html/2308.08520v1#S2) 的差额不是发明笔划序列：Sketch-RNN 等已有这一表示。这里让改装的 OPT 消费图文交错输入，以普通文本词表输出笔划指令，由外部绘线器更新画布并重新编码，用于下一次提示。OPT-1.3B 的文字生图／续画仅有作者选图；Table 3 的 PSNR 是擦除与复画，分类用精确字符串匹配，这些结果不能替文本生成质量，也未隔离回看画布的净收益。外部渲染、冻结图像编码器和多次推理仍计费；不采用通用图像生成优越性或语言能力保持。Ch24 只留既有按输出单位、状态读回和预算独立验收的选择。

### [Can Transformers Learn Optimal Filtering for Unknown Systems? v1](https://arxiv.org/pdf/2308.08536v1)

原榜 New #244。v1 §III-A 以不同生成系统的历史输出序列训练 Transformer 作下一输出估计，在同一生成先验的未见实例上，与知晓目标系统参数的 Kalman 输出预测比较；两者误差相近不识别模型内部算法。§V / Figs. 3–4 给两个反侧：上三角转移矩阵幂衰减慢且有初始放大，历史依赖更长、误差比扩大；训练过程与观测噪声方差都为 0.01，改测试噪声（尤其增大）也退化。§IV 的稳定性和噪声条件下的有限样本超额风险不能代真实闭环保证。只保这两种输出预测压力，不写成通用 Kalman 替代；Ch14 的[短信息路径与学习边界](../../../../books/part-02-model/14-self-attention.md#短信息路径的表达与学习边界)仍以训练支持与具体反例判定可学性。

### [Metacognitive Prompting v2](https://arxiv.org/html/2308.05342v2)

原榜 Replacement #465。与 [v1](https://arxiv.org/pdf/2308.05342v1) 对读，v2 p.4 Experiments 新披露多次实验后报告最好结果；Table 3 的读数未换，原版已有 greedy / temperature=0，不能由此否认择优。未说明重复次数、被选单位或各方法是否使用同一择优协议，也不能倒推具体偏差量。Fig. 1 与第五步把文字置信改成明确 0–100% 的自报输出，不是外部校准或独立核验。只收评价口径和输出形式的差额，不重报五步提示机制或将 Table 3 读成稳定、可配平的提升；Ch66 的独立留出与同协议比较规则不变。

### [Stochastic Controlled Averaging for Federated Learning with Communication Compression v1](https://arxiv.org/html/2308.08165v1)

登记查漏取得的 CS 榜外原件；公告最早界与精确 DOI 的最晚界同落北京 08-17，非原榜直证。[v1 Eqs. (2)–(5)、§6、Appendix A Alg. 4](https://arxiv.org/html/2308.08165v1#S4)沿用 [SCAFFOLD Alg. 1](https://proceedings.mlr.press/v119/karimireddy20a/karimireddy20a.pdf)从本地模型差构造控制更新的 Option II，不是另算梯度的 Option I。服务器已有本轮全局控制量 `c`；共同本地步长和步数下，从控制增量 `delta` 恢复模型增量 `-eta_l K (delta + c)`，分别按实际参与数平均模型增量、按全体 client 数归约全局控制增量。只少传一份等形密集向量，未删除控制状态、下行或本地梯度。SCALLION 的无偏压缩及 SCAFCOM 容纳的受约束有偏压缩不继承未压缩等价。§6 的 MNIST/Fashion-MNIST 两隐藏层 MLP 用训练轮数画曲线，2-bit SCALLION 在作者 `alpha>0.5` 的设置不稳，且步长按最高测试准确率选；不当真实网络墙钟、LLM 质量或全生命周期费用。Ch36 只采两个逻辑更新共用一份物理上行量、但保留各自分母的构造。

### [SciRE-Solver v2 的附录图注纠错](https://arxiv.org/pdf/2308.07896v2)

原榜 Replacement #481，仅留纠错，不加候选家族。对照 [v1](https://arxiv.org/pdf/2308.07896v1)，Figs. 21/23 的三阶样例标注 20→18 NFE，Figs. 20/22 的二阶仍为 20；四页嵌入图像数据逐一相同。512×512 的二/三阶图还分别用 classifier scale 4 / 1，不能作为等条件对照；附录部分图注将 NSR 改写成 SNR，而正文的 NSR 定义不变，不能据图注认定实际执行网格已替换。只修正对附录视觉读数的引用边界，不重报求解器、不改主 FID 表解释、不把 NFE 换算成净时延。

## 5. 缺口与下一步

- **本窗终态保留项：** 见 §2 和[定点恢复](../_sources/daily-20230818/DISCOVERY.md#追加批的身份与停止点)。缺的独立分类历史页（尤其 Replacement）不由 DOI 登记补证；机构端缺的同期旧目录、发布记录或具名带日作者原件不作零命中。恢复原件后仅重开对应源或事件。保留项不用于正面证据、不进入 Books、不支持无遗漏断言。混元持续暂停。

## 6. 复核

复核者：Euler（原 13 项及来源样本）；本会话协调者（Avicenna 新增五项的非作者）；Leibniz（#465/#478/#481、来源增量、联邦训练与 Ch36 写前/实际写后）

结论：通过

[原 13 项回执](../_sources/daily-20230818/INDEPENDENT_REVIEW.md)的 AutoGen 原有实现、F3RM 蒸馏、代码时钟和模型规格窄修已落实。#3/#5 使用 Thu 17 Aug 原榜，不拿七月提交推同一下界。新增核 Tem-adapter 视频长度和表 2、ALIP 的 Flickr30K 反侧、Painter 的渲染与反馈归因、未知系统滤波的慢衰减和噪声偏移、InTune 实测吞吐的分母与资源曲线。#465 只收择优披露，#478 保留原排除，#481 只记图注。Ch36 实文保留未压缩、同轮同本地步数与步长、模型与控制各用不同分母，未把一份上行量推广到下行或有损等价。§2 的 CS、登记并集及机构切片不补证缺失分类三栏；V3 格式另验。
