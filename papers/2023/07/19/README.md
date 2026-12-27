# Daily Research — 2023-07-19

**规范：** V3
**窗口：** 2023-07-18 ～ 2023-07-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T13:47:41+08:00

## 1. 结论

同期 arXiv CS 公告恢复 539 条 New、76 条 Cross-lists、313 条 Replacements，是宽榜三个区段的原始条数。按主题去重、取原件后纳入 **30 个家族**（26 个首次或当窗技术发布家族、4 个实质修订家族），作者审阅 22 项标准、8 项深入；不以宽榜条数作审阅数。FA2 把前向输出分工与反向梯度归并分开；RetNet 则把同一算子的分块计算与有限状态解码两种成本分开，不能用前者的核速或后者的常数状态替代部署评估。

首批与后续候选、覆盖停止点及重要排除已通过[整日独立复核](../_sources/daily-20230719/FINAL_INDEPENDENT.md)。Ch30/Ch49 各一段通过[独立写后核验](../_sources/daily-20230719/BOOKS_POST_INDEPENDENT.md)；RetNet 已有覆盖。机构历史索引与有冲突的材料归属按 §5 隔离，Llama 2 同版全文已证于窗外，未入本日报。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,487 条，按 UTC 半开区间筛出 1 条：[新闻业合作](https://openai.com/index/partnership-with-american-journalism-project-to-support-local-news)，无项目机制 | 已检查 | RSS 窗内可见范围，不外推至未收录文章 |
| SRC-ANTHROPIC | [Alignment Blog 作者索引](https://alignment.anthropic.com/) 与 [2023-07-24 原旧页](https://web.archive.org/web/20230724145422id_/https://www.anthropic.com/index/measuring-faithfulness-in-chain-of-thought-reasoning) 找到两篇 CoT 忠实度材料和原分发界 | 受阻 | 官网午夜字段不锁发布时间，作者合帖已跨窗；§5 定点恢复 |
| SRC-GOOGLE-AI | [Google Research 7 月 Blog](https://research.google/blog/2023/07/) 到 07-06，唯一 07-18 标签 SimPer 是旧研究解读；[DeepMind 同期首页](https://web.archive.org/web/20230719065019id_/https://www.deepmind.com/blog)首屏醒目条目至 07-17，7 月 ICML 回顾为 07-20；[Google Pubs 两侧旧版](../_sources/daily-20230719/DISCOVERY.md#机构覆盖停点)仅有静态壳 | 受阻 | 可见官方页面不足以复原两个机构的逐日技术论文索引 |
| SRC-META-AI | [FAIR 窗两侧研究首页、合作原稿与论文页](../_sources/daily-20230719/DISCOVERY.md#机构覆盖停点)分开核对；Llama 2 同版技术正文只证于窗外 BJT 07-19，未把伙伴稿当全文或权重证据 | 受阻 | 两侧首页不是日期筛选结果；技术正文按 §5 定点隔离，不重复查找 |
| SRC-QWEN | [通义早期官方发布](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)为 04-11；[Qwen 总览](https://qwenlm.github.io/zh/blog/qwen/)明列开源 7B 08-03，GitHub 本窗定点无 commit | 受阻 | 现代博客不足以复原既已存在的通义技术渠道，不记本窗零命中 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)无同期索引；[官方组织公开仓库按创建升序前 15](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=15)下界 2023-10-20 DeepSeek-Coder | 受阻 | 只收窄现有公开仓库，未取得 2023-07 初期 Research 档 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)现有 26 条日期标记，最早 2024-05-29；[官方组织现存最早两仓](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=15)本窗默认分支无 commit | 受阻 | 不能由博客留存下界判机构在 2023 不适用；未取得同期研究索引 |
| SRC-TENCENT-HUNYUAN | 受阻：用户暂停；本窗未查询 | 受阻 | 不替换入口、不恢复暂停来源 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[发布说明](https://docs.z.ai/release-notes/new-released)取到现行目录；[历史 GLM 项目日志](https://github.com/zai-org/ChatGLM-6B)两侧为 06-25 ChatGLM2、07-25 CodeGeeX2；当窗查四个在世仓默认分支无 commit | 受阻 | 仅覆盖可见发布和指名仓库；欠同期 Research 目录 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)为现行客户端入口；[代码组织按创建升序](https://api.github.com/orgs/ByteDance-Seed/repos?sort=created&direction=asc&per_page=15)下界 2024-04-19 | 受阻 | 未取得 2023 可审目录；arXiv #245 不是此来源，不拿现存仓库下界代替首发 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)当前列表未回到当年；[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)本窗默认分支无 commit；[官方历史公告](https://ir.baidu.com/static-files/57040d53-594b-43af-b885-8362db120c05#page=6)佐证 2023 年早已有发布 | 受阻 | 尚缺本窗官方技术索引，不能把旧发布或现行博客当作零命中 |
| SRC-XIAOMI-MIMO | [MiMo 初代官方项目](https://github.com/XiaomiMiMo/MiMo) 的[仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 标 2025-04-26 创建；注册来源是 MiMo 公开项目，不是小米全机构 | 不适用 | 本窗早于 MiMo 项目，不外推其它小米研究 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)、[中文研究](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及[公开仓按时间](https://api.github.com/orgs/MiniMax-AI/repos?sort=created&direction=asc&per_page=15)；中文可见日戳下界 2025-01-15 | 受阻 | 未取得 2023 技术索引，不将品牌或 2025 起现存仓库判作不适用 |
| SRC-STANFORD-CRFM | [作者 FlashAttention-2 原发](https://crfm.stanford.edu/2023/07/17/flash2.html)切入当窗，机制对照至正文基准及代码链接，与 arXiv #530 同家族 | 已检查 | 不另计一篇；不把分发帖秒级时间当各页面精确首发 |
| SRC-ARXIV | [同期官方 CS 榜和 eess/stat 定点补表](../_sources/daily-20230719/DISCOVERY.md#官方公告)：三段至末项，按 12 类主题与同义词补检，去重核题摘、原件和有实质信号的版本差 | 已检查 | 不是宽榜逐篇复审或全学科召回；#60 前稿差额单列 §5 |
| SRC-OPENREVIEW | 由 #60 DIGEST 同名早稿触发，读取 [ICLR 前稿](https://openreview.net/references/pdf?id=pVaK12rWe)的多流机制、收敛前提和测试范围；会议 workshop 的 [原记录入口](https://openreview.net/forum?id=RgO8xtV1Qq)及 PDF 均实测访问受限 | 受阻 | workshop 公开确版或可核工作坊日期字段不足以确认后稿的真正窗内增量，不把摘要当全文 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Think-on-Graph](https://arxiv.org/abs/2307.07697v1) | 2023-07-18 | 把一次性检索改成按问题迭代扩展和筛选知识图路径，让检索路径进入推理条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持) |
| [CPET](https://arxiv.org/abs/2307.07705v1) | 2023-07-18 | 压缩底座不一定该从零训练任务模块；未压缩的冻结底座上训练同任务 adapter，再分别检验继承初值与压缩后恢复；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，已落盘，[独立 POST 通过](../_sources/daily-20230719/BOOKS_POST_INDEPENDENT.md) |
| [Coupling Large Language Models with Logic Programming](https://arxiv.org/abs/2307.07696v1) | 2023-07-18 | 将文本落地为符号事实，再由可复用规则和求解器推断，区分解析错误与求解错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对纯文本提示的局部外部求解对照，不新增执行契约 |
| [Leveraging Large Language Models to Generate Answer Set Programs](https://arxiv.org/abs/2307.07699v1) | 2023-07-18 | 与固定规则外置不同，生成待核的部分约束本身，并把可执行与语义正确分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：逻辑题上按阶段的误差诊断，不授通用自动验证 |
| [SINC](https://arxiv.org/abs/2307.07742v1) | 2023-07-18 | 把对图文示例的适应变成可直接训练的目标，不必等待大语言底座自然获得该能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限示例构造和预训练预算的验证 |
| [Can Pre-Trained Text-to-Image Models Generate Visual Goals for Reinforcement Learning?](https://arxiv.org/abs/2307.07837v1) | 2023-07-18 | 将编辑的目标图作为训练判别奖励的样例，经同一策略框架对比图像制备质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三个任务的目标监督代理，不声称完成真实机器人闭环验证 |
| [Transformers are Universal Predictors](https://arxiv.org/abs/2307.07843v1) | 2023-07-18 | 将注意跨度不足与数据不足区分：在受限 Markov 源中，超过可读跨度的条件信息不能用更多同源数据恢复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是二元受限问题的定量下界，不泛化到全部 Transformer 或语言分布 |
| [Large Language Models as Superpositions of Cultural Perspectives](https://arxiv.org/abs/2307.07870v1) | 2023-07-18 | 问卷得分受上下文与题项测量共同影响，应比较条件分布而非单次得分归人格属性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史问卷测量边界，不据此报告安全绕过或内在价值 |
| [Is Prompt-Based Finetuning Always Better than Vanilla Finetuning?](https://arxiv.org/abs/2307.07880v1) | 2023-07-18 | 将源语言标注预算与目标语言零样本迁移分开，对照提示式与普通微调的任务条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定多语 encoder/任务的选型依据 |
| [SelSync](https://arxiv.org/abs/2307.07950v1) | 2023-07-18 | 以更新显著性触发全局同步，并把局部模型漂移后的参数聚合与逐步的梯度聚合分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阈值策略和配套分片的有限实例，不把梯度范数认证为普适触发器 |
| [MinT](https://arxiv.org/abs/2307.07951v1) | 2023-07-18 | 用可指定的推导表示训练补充监督，区分有视图的异构数据混合和简单拼接；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小学应用题数据下的监督格式对照 |
| [Revisiting Implicit Models](https://arxiv.org/abs/2307.08013v1) | 2023-07-18 | 将重复使用同一组权重与求解平衡点分开；不同深度的固定掩码让同一物理权重产生不同视图；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部视觉对照，不拿有条件的稀疏率认证硬件速度 |
| [Do Emergent Abilities Exist in Quantized Large Language Models?](https://arxiv.org/abs/2307.08072v1) | 2023-07-18 | 在同族 LLaMA 的多种任务下，比较位宽变化是否同时保留数项行为，不以显存或困惑度代替；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化发布必须按语言与任务切片) |
| [Tangent Transformers](https://arxiv.org/abs/2307.08122v1) | 2023-07-18 | 在共同基点的一阶输出空间里训练参数差额，允许比较权重组合与 logit 集成，代价是远域适配损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限同基点、线性输出组合与 vision 证据 |
| [Empirical Investigation of Pre-trained Model Selection](https://arxiv.org/abs/2307.08187v1) | 2023-07-18 | 把预训练 checkpoint 与下游算法看成两条可改变的轴，校准误差和准确率都按 OOD 切片检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单 GPU 图像域迁移的受限反证 |
| [Adapting Large Language Model with Speech](https://arxiv.org/abs/2307.08234v1) | 2023-07-18 | 比较预训练文本模型接入直接格式化 ASR 与仅替换 tokenizer，后者不等同迁移模型行为；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语语音格式化的局部反证，不重写语音前缀接口 |
| [DSE-MVR](https://arxiv.org/abs/2307.08299v1) | 2023-07-18 | 将跨节点的慢校正和本地随机梯度噪声分开处理，改变只用局部步数或一阶动量的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：环形小模型和有假设的优化结论，不作实际训练通信保证 |
| [Soft Prompt Tuning for Augmenting Dense Retrieval](https://arxiv.org/abs/2307.08303v1) | 2023-07-18 | 将少量域内真配对用于生成训练查询，不让生成器成为在线索引依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部生成器与过滤消融，不给所有域的合成标签质量保证 |
| [Not All Steps are Created Equal](https://arxiv.org/abs/2307.08448v1) | 2023-07-18 | 把扩散时间步当蒸馏监督的选择变量，报告编辑响应与参考分布之间可分开的反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：编辑蒸馏的局部消融，非通用采样策略 |
| [Differentiable Transportation Pruning](https://arxiv.org/abs/2307.08483v1) | 2023-07-18 | 把目标保留数量设为分配约束，训练时软化选择且部署时才确定硬掩码；2 + 1 + 2 = 5 | 深入完成 | 仅报告：保留报告可证增量，原榜重叠备注与前作分开、无首创断言 |
| [BUS](https://arxiv.org/abs/2307.08504v1) | 2023-07-18 | 分离 vision backbone 内粗筛和顶层文本引导摘要，用独立留存比检查提前丢 token 与后置压缩的代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部图文基准，不能将不同层缩减与端到端训练速率合并 |
| [Does Visual Pretraining Help End-to-End Reasoning?](https://arxiv.org/abs/2307.08506v1) | 2023-07-18 | 以压缩过的时间上下文重建后续帧，实证仅在所测视觉组合任务检验是否必须依赖显式检测监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留视觉预训对照，不扩展为通用物理推理 |
| [Image Captions are Natural Prompts for Text-to-Image Models](https://arxiv.org/abs/2307.08526v1) | 2023-07-18 | 把生成输入是否含真实图像给予的上下文作为数据质量因素，以无真实图像的循环合成反查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测合成分类样本的有条件增益 |
| [Retentive Network](https://arxiv.org/abs/2307.08621v1) | 2023-07-18 | 用一条 retention 定义分别实现并行训练、递归解码和分块执行，改变显式历史与定长递归状态的选择；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用) |
| [FlashAttention-2](https://arxiv.org/abs/2307.08691v1) | 2023-07-18 | 不改变精确注意力，重配序列维 thread block 与 warp 分工，分别处理占用率、非矩阵计算及共享内存交换；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分)，已落盘，[独立 POST 通过](../_sources/daily-20230719/BOOKS_POST_INDEPENDENT.md) |
| [Diffusion Models Beat GANs on Image Classification](https://arxiv.org/abs/2307.08702v1) | 2023-07-18 | 用不同噪声时点与层的冻结特征验生成预训作为判别表征的条件，而不是默认末层或去噪能力即可；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限扩散 checkpoint 与生成/判别基线条件不齐 |
| [Unifying Structure Reasoning and Language Model Pre-training](https://arxiv.org/abs/2301.08913v2) | 2023-07-18 | v2 对照[原 v1](https://arxiv.org/abs/2301.08913v1)：新增结构推理损失与 MLM 单独/组合的对照；重要修订，不重复评分 | 深入完成 | 仅报告：只保留本次目标消融，不重述旧结构机制 |
| [Learning to Compress Prompts with Gist Tokens](https://arxiv.org/abs/2304.08467v2) | 2023-07-18 | v2 对照[原 v1](https://arxiv.org/abs/2304.08467v1)：新增人工与 GPT 裁判在人写指令上的同样本比较；重要修订，不重复评分 | 深入完成 | 仅报告：新增裁判证据和跨模型反例，不重写旧压缩机制 |
| [The Waymo Open Sim Agents Challenge](https://arxiv.org/abs/2305.12032v3) | 2023-07-18 | v3 对照[原 v2](https://arxiv.org/abs/2305.12032v2)：新增 Wayformer 在闭环仿真下改变重规划频率的消融；重要修订，不重复评分 | 深入完成 | 仅报告：有限仿真评分与策略刷新频率，不外推真车表现 |
| [On decoder-only architecture for speech-to-text and large language model integration](https://arxiv.org/abs/2307.03917v2) | 2023-07-18 | v2 对照[原 v1](https://arxiv.org/abs/2307.03917v1)：训练语种口径 12→14，Table 1 的 12 语种评估与数值未扩展；重要修订，不重复评分 | 深入完成 | 仅报告：修正试验口径，原机制与对照不变 |

## 4. 证据与知识整合

### [Think-on-Graph](https://arxiv.org/abs/2307.07697v1)

v1 [§2–3、Table 1](https://arxiv.org/pdf/2307.07697v1#page=3) 区分实体、关系扩展。在 Freebase 上的 CWQ，先从抽出的 1,000 题排除 5 个查询失败或缺 `name` 的样本；Azure GPT-3.5-turbo，宽/深均 3，IO/CoT 分别为 31.43/42.63 EM，ToG(E)/(R) 为 57.49/60.10。对照没有相同图权限与搜索调用预算，不能归因为关系排序单因，也不能把路径留存当忠实性认证。Ch76 “原生知识图谱”及多跳计划已将具体边、下一跳绑定、回读和有限预算分开；保留本论文的早期定量对照于日报，不重复写。

### [CPET](https://arxiv.org/abs/2307.07705v1)

v1 [§3.2–3.4、§4.2–4.6](https://arxiv.org/pdf/2307.07705v1#page=4) 在未压缩的冻结 T5-3B 底座上训练同任务 adapter，参数兼容时用作压缩底座的初值。为拟整合的兼容性差额，补读 §3.2 脚注和 Eqs. 3–5：原设置保 adapter 插入位置与数量；另加的 bottleneck MLP 修正线性层输出，两种模块共同优化，未压缩底座加已训练 adapter 的输出作教师，平方误差另加到任务损失，默认系数 0.05。Table 3 混合压缩对比 `CLM+PET`/`CLM+CPET`，SQuAD EM 79.9→81.3，但 F1 90.6→90.5；Table 4 非结构剪枝的 BoolQ 准确率，恢复模块为 88.1，再加蒸馏为 87.6。Fig. 3 的结构剪枝初点不像量化或 MoE 化可直接复用，高质量收敛不等全过程壁钟。Table 2 的 20M/120M 是可训练参数，不能替代实际部署吞吐或端到端成本。按[独立 PRE](../_sources/daily-20230719/BOOKS_PRE_INDEPENDENT.md)只在 Ch30 QST 后、Rank 前落一段，明确兼容条件与分段费用，[独立 POST](../_sources/daily-20230719/BOOKS_POST_INDEPENDENT.md)已实际读回新增段及相邻正文并通过，窄写入权已释放。

### [Coupling Large Language Models with Logic Programming](https://arxiv.org/abs/2307.07696v1)

[§3–4、Tables 1–4](https://arxiv.org/pdf/2307.07696v1#page=3) 让 GPT-3 少样本产生事实/逻辑表示，ASP 消费人工提供的任务规则，故识别错误、规则覆盖和求解是三处不同故障。StepGame 的多步测试与作者定点发现的标注错误分开；bAbI 另有标签与任务假设，不把有领域规则系统与纯文本基线当同输入、同工程成本。证明的是在规则明确时可把逻辑执行外置的任务实例，不认证自然语言解析或开放世界规划。

### [Leveraging Large Language Models to Generate Answer Set Programs](https://arxiv.org/abs/2307.07699v1)

[v1 §§3–5、Tables 1–2](https://arxiv.org/pdf/2307.07699v1#page=6) 与同日 #85 分开：#85 是语义事实配人工可复用规则，这篇的生成物包括题目的 ASP 约束，再交独立求解器。50 个训练题用于设计提示，100 个测试题的 GPT-4 直接零样本精度 21%，走该流程为 92%；题库给常量，规则生成后的语义错仍会通过语法检查。不能把求解器执行正确变成输入约束真实或零人工设计成本。

### [SINC](https://arxiv.org/abs/2307.07742v1)

[§3–4、Tables 1–5](https://arxiv.org/pdf/2307.07742v1#page=4) 用不同示例来源形成训练提示并训练独立 meta-model；验证把标签改为随机别名，识别出至少部分表现需依赖本次示例。Table 4 无相关示例选择时 VQAv2 44.42→42.80，说明检索输入是条件，不是免费中性步骤。图文特征含既有模型，预训练 500K 步；Table 5 列特征推理成本，不能据 meta-model FLOPs 宣布完整训练/线上请求折算。与先依赖大型语言模型的对照支持报告内的替代分工。

### [Can Pre-Trained Text-to-Image Models Generate Visual Goals for Reinforcement Learning?](https://arxiv.org/abs/2307.07837v1)

[§3、§4.2、Table 2、Figs. 6–7](https://arxiv.org/pdf/2307.07837v1#page=8)：目标图用于训练判别奖励，不直接作为已观察的成功状态。仿真有语言 CLIP、常规 IP2P 改图及人工真实目标对照；例如擦除模拟污渍，生成目标 21.3±5.8 块、IP2P 1.7±1.9、真实目标 22.0±5.8。真机只在每题五条成功轨迹检查判别器奖励曲线，不是学习得到的真机策略成功率；编辑、判别训练和仿真交互均要付费，不凭示例质量签发现场控制保证。

### [Transformers are Universal Predictors](https://arxiv.org/abs/2307.07843v1)

[§3.1–3.3，Theorems 3.1–3.2](https://arxiv.org/pdf/2307.07843v1#page=4) 在二元、平稳设定区分真实 Markov 阶 `l` 与估计器可读跨度 `k`。指定充分状态和渐近条件时，`k<l` 的最优交叉熵受限于可见窗口的条件熵；`k≥l` 可接近真实条件熵。这不是任意优化器或任意语料的普适训练定律，固定观察再加样本与改变可读历史是两类干预。只保留报告内形式化案例。

### [Large Language Models as Superpositions of Cultural Perspectives](https://arxiv.org/abs/2307.07870v1)

[v1 §§3–5.5、Tables 1–2](https://arxiv.org/pdf/2307.07870v1#page=7) 对 PVQ、VSM、IPIP 分开测问卷反应并置换选项，跨模型和问卷的相关性不同；GPT-4 仅 5 种置换，GPT-3.5 有 5 和 50 可观察预算影响。应按输入条件和评估流程解读问卷，不把多数简述等同稳定价值、人物属性或真因果；不采用实践性操控流程。

### [Is Prompt-Based Finetuning Always Better than Vanilla Finetuning?](https://arxiv.org/abs/2307.07880v1)

[v1 §4–5、Table 1/Fig. 2、App. Tables 9–11](https://arxiv.org/pdf/2307.07880v1#page=5) 在 XLM-R 等 encoder 的情感、释义、NLI 比较把任务转成掩码预测与普通分类头。这里 few-shot 是源语言训练样本，目标语言仍零样本；全数据 XLM-R 总平均 70.22→70.40，有限源数据时优势形状随任务变化。语言相似和预训语料不是正交干预，不能从相关性推断因果或外推到 decoder-only ICL。

### [SelSync](https://arxiv.org/abs/2307.07950v1)

[§III–IV、Eq. 2、Table I](https://arxiv.org/pdf/2307.07950v1#page=4) 用平滑梯度范数相对变化决定是否同步；若任一 worker 过阈值则同步，否则走本地步。已有漂移时同步状态参数与只让各副本用相同聚合梯度更新有别；论文还改变数据排列，不能把全部收益归给阈值单因。WikiText-103 Transformer、δ=0.3 行，BSP PPL 90.02 对 89.91，作者报告整体 2.42×，BSP 28K 步对 38.6K 步；不是逐步算得更快或摘要的 14× 泛化。Ch36 已有局部步与聚合改变优化路径；保留历史阈值对照，不泛化到大模型或任意拓扑。

### [MinT](https://arxiv.org/abs/2307.07951v1)

[v1 §§3、4.4、Tables 2–3](https://arxiv.org/pdf/2307.07951v1#page=7) 将文字解题、等式序列和树表示以不同提示训练。LLaMA-7B、GSM8K 的 CoTclean 同视图 35.4→36.5；四套数据直接拼接 35.3，对四套多视图 38.8。表示变化也改变监督序列长度和训练实例/目标，不证明净样本效率或推理轨迹更忠实；限定为异构数学标注不必硬并成同格式的局部对照。

### [Revisiting Implicit Models](https://arxiv.org/abs/2307.08013v1)

[v1 §§3–5、Table 1/Figs. 2、5](https://arxiv.org/pdf/2307.08013v1#page=5) 给同结构、同超参与显式有限深的 tied 模型和 DEQ 对照，只有各 DEQ 与配对实例可同比，DEQ 变体之间超参不同。多 mask 对单 mask 在固定深度或密度的 CIFAR-10 对照有价值，但掩码固定并依层变化，逻辑网络重复计算不消失；作者记录的视觉运行时间不能外推长序列、所有求解器或稀疏执行。

### [Do Emergent Abilities Exist in Quantized Large Language Models?](https://arxiv.org/abs/2307.08072v1)

v1 [§3、Table 1、Figure 1](https://arxiv.org/pdf/2307.08072v1#page=4) 在所测 LLaMA 与 GPTQ 实现下分别看零/少样本、CoT、指令跟随和 WikiText。按 13B 的 16/4/2-bit 顺序，MMLU **zero-shot** 为 41.4/39.0/4.9，另列的 **5-shot** 为 47.0/45.9/14.8；36.6/36.6/18.1 属于 **BBH 3-shot**。GSM8K (CoT) 独立列为 16.4/15.6/0.0，原表不标 5-shot。这些结果不支持共享无损阈值。65B 无 16/8-bit 同件对照，AutoEval 为 GPT-3.5 的成对评估且实际分母会变；参数位数、设备显存和 tokens/s 是不同列，不能合成通用速度收益。Ch49 已有按任务切片、量化器/运行时同版和独立性能验收要求，保留这些历史实验为局部先例。

### [Tangent Transformers](https://arxiv.org/abs/2307.08122v1)

[v1 §3.1–3.2、Tables 1–2](https://arxiv.org/pdf/2307.08122v1#page=4) 固定预训练点 `w`、只学一阶增量 `Δw`；线性合并是相同基点、线性读出的性质，不是任意非线性模型的权重平均或 softmax 概率集成。表 2 比相同分片的 Model Soup，表 1 反例是 FGVC-Aircrafts 最后七块 77.7（非线性）对 60.5（一阶）；不能据接近 ImageNet 的表现普遍承诺远域无退化。需要额外的切向计算和共享基点，本文不从此推导隐私保证。

### [Empirical Investigation of Pre-trained Model Selection](https://arxiv.org/abs/2307.08187v1)

[v1 §§2–4、Figs. 1–4](https://arxiv.org/pdf/2307.08187v1#page=3) 对已有 image checkpoints 改下游方法，或在固定下游方法下改初始模型，分别看 OOD accuracy 和 ECE；作者还用相近参数量的 ViT-Base、ConvNeXt-Base 对比分开架构与容量。VLCS 不符普遍“更大更好”；不同来源 checkpoint 的预训流程、数据成分和容量未完全正交，非算法总排序，也不外推到 LLM 对齐或单模型校准保证。

### [Adapting Large Language Model with Speech](https://arxiv.org/abs/2307.08234v1)

[v1 §§3–4、Tables 1–2](https://arxiv.org/pdf/2307.08234v1#page=4)，eess New #28。用带大小写、标点的 TER 检查英语 11 个测试切片，两条接入路线 GPT2-XL/Z-Code++ 的表列均值为 12.56%/12.62%，内部基线 13.00%。只换 Z-Code++ tokenizer 在消融中反而 13.35%；并非 tokenizer 即可继承语言能力，也非所有切片都胜 Whisper。外部模型的预训练与参数预算不对齐，不把观察归为 decoder-only 单因。

### [DSE-MVR](https://arxiv.org/abs/2307.08299v1)

[v1 §3–5、Theorems 1–2、Table 2/Figs. 1–3](https://arxiv.org/pdf/2307.08299v1#page=4)用慢校正追踪跨节点累计更新、用本地动量方差缩减对付采样噪声；只看携带校正的 DSE-SGD 对无校正的 DLSGD、再看 DSE-MVR 的附加项。试验为 20/40 节点环形 MNIST/CIFAR-10（后一 ResNet-20-BN），IID/分区非 IID 随机种子对照；步长与谱隙、批和本地间隔的条件限定理论结论。最优阶和部分领先项不是网络计时、吞吐或所有异质性均被消除。

### [Soft Prompt Tuning for Augmenting Dense Retrieval](https://arxiv.org/abs/2307.08303v1)

[v1 §§3.1–3.6、4、5.1–5.2、Tables 3/6](https://arxiv.org/pdf/2307.08303v1#page=4) 在 MS MARCO/FiQA 以少量真文档-查询学习软提示，生成弱查询、再训练检索端；提示样本过滤与生成后的训练数据过滤为不同操作。BM25、无增强与 InPairs 是不同对照，按同一检索器和分割读 NDCG/MAP/Recall，不取平均相对变化当纯提示学习收益。§5.2 的小弱数据集不加后过滤来观察生成质量；t-SNE 是描述，不证明域知识。训练/离线生成和过滤有额外成本，不能外推在线生成更快或未测试域。

### [Not All Steps are Created Equal](https://arxiv.org/abs/2307.08448v1)

[v1 §§3–5、Table 3/Fig. 8](https://arxiv.org/pdf/2307.08448v1#page=8) 用冻结扩散教师的选定时间步蒸馏独立编辑器，不等于把原扩散 sampler 每次执行的步数剪掉。选择消融保持其他配置，最高评分策略比随机时间步造成更明显的编辑，但 FID 由 3.288 升到 9.154；过少编辑也可看似更贴原分布。不能把 FID 和编辑语义揉成单向质量，更不外推所有域、总训练费或逐图身份保持。

### [Differentiable Transportation Pruning](https://arxiv.org/abs/2307.08483v1)

[v1 §3.1–3.3、§4、Tables 1/4](https://arxiv.org/pdf/2307.08483v1#page=4)把每层给定保留量写进二列边际约束，用熵正则得到可微软分配，末端再真剪。软训练不是稀疏执行，结构化与非结构化实验不同；Table 4 的 Speedup 明说是 FLOPs 缩减，不采实机吞吐。同期榜的重叠提示指向 [HRank v1](https://arxiv.org/pdf/2002.10179v1#page=3)；后者的选择信号是特征图秩，不是这份边际约束。只区分两条实际机制、保留前作和备注，不推测重叠范围或认证新颖性。

### [BUS](https://arxiv.org/abs/2307.08504v1)

[v1 §§3、4.3–4.6、Tables 4–7](https://arxiv.org/pdf/2307.08504v1#page=7) 把 backbone 内文本相关粗筛与后置可学习摘要分开；在位置 6、后置留存 20% 的 Table 5 组，粗筛保留 40→70% 时 VQA 76.87→77.89、FLOPs 17.24→19.03G，是信息与执行权衡。Table 4 的 V100 对照固定 197 图块和 40 文本 token，吞吐/延迟不是所有分辨率下的训练壁钟。比较带文本提示模型，别把摘要 token 数或较好的 VQA 当所有任务保持。

### [Does Visual Pretraining Help End-to-End Reasoning?](https://arxiv.org/abs/2307.08506v1)

[v1 §§3–4.3、Tables 1–3](https://arxiv.org/pdf/2307.08506v1#page=7) 将帧压成少量 slots，从压缩时间上下文重建未见帧，然后对比分类和检测式预训练。CATER/ACRE 的组合测试中 IV-CL 优于受测监督方案，检测预训又优于分类；换 COCO 的额外检测实验帮助分开数据域和检测目标，但没有完全等算力控制。结果反驳“在这两种视觉任务上必须有显式检测标签”，不证明无对象归纳偏置或开放场景的充分条件。

### [Image Captions are Natural Prompts for Text-to-Image Models](https://arxiv.org/abs/2307.08526v1)

[v1 §§4–5、Tables 2–3](https://arxiv.org/pdf/2307.08526v1#page=7) 以真实图像自动说明和类别名条件化 Stable Diffusion v1.5，再用合成图训练 ResNet 等；与类别模板同指导强度比较，并额外扫 guidance scale。只给模型生成基础图再循环做 caption 的 zero-shot 变体，在高 `gs≥4` 可胜低表现模板，但在适当 `gs` 下不胜模板；作者的主结果依赖可用的真实源图，不承诺无源数据、无泄漏或全域改进。生成、caption 与训练的成本分开。

### [Retentive Network](https://arxiv.org/abs/2307.08621v1)

v1 [§2.1 Eqs. 4–7、§2.2](https://arxiv.org/pdf/2307.08621v1#page=3) 的因果距离衰减可展开为并行矩阵，或用每头状态 `S_t = γ S_(t−1) + k_t^T v_t` 逐 token 更新；分块把同一算子拆成块内因果矩阵和传入边界状态的衰减贡献。等价指算子定义，不是低精度逐位一致，也不是标准 softmax 的另一实现。O(1) 固定头数、状态维度，指单 token 对历史长度的开销。§3.3/Table 4 是 8×A100 80GB、8K、RetNet chunk=512，6.7B/13B 使用 TP；6.7B 的 51.4→48.0 GB、16,230.1→17,458.6 words/s 对比含第一代 FlashAttention 的 Transformer，不是 FA2，也不是 MI200 的语言模型训练。Fig. 6 为单独 6.7B 推理对照。§3.2/3.6 的语言任务和消融不能证明固定状态保留任意远距离细节。Ch22 的 SSD 段已完整拆解标量衰减连乘、块内零初态、跨块状态和读出，因此 RetNet 在此保留为历史实例，不另写数学机制。

### [FlashAttention-2](https://arxiv.org/abs/2307.08691v1)

v1 [§3.1–3.3、Figs. 2–3](https://arxiv.org/pdf/2307.08691v1#page=4) 分开三个改动：在线重标减少非矩阵算术；前向让不同 thread block 各管独立 Q 行块，提高 batch×heads 不足时的占用率；块内 warp 从切 K/V 改成切 Q，各算自己的输出行，去除前向中间结果的跨 warp 归并。反向仍须同步，按 K/V 列块分工时 `dQ` 跨 block 用原子加。更大 tile 也会增加寄存器和共享内存压力。§4.1 A100 内核批 16K tokens、head dims 64/128 的结果，不和 §4.2 8×A100 80GB SXM 训练口径混用：[Table 1](https://arxiv.org/pdf/2307.08691v1#page=11) 的 2.7B、8K 行是 FA2 225 vs **FA1 175** TFLOPs/s/GPU，不沿用正文重复写的 FA2；H100 的同实现内核不使用 TMA，不能当解码或服务 SLO。按[独立 PRE](../_sources/daily-20230719/BOOKS_PRE_INDEPENDENT.md)在 Ch49 工作划分引入后、相对位置例前只写 v1 列块共享 `dQ` 的多写者约束，不重写前向、不归因加速，[独立 POST](../_sources/daily-20230719/BOOKS_POST_INDEPENDENT.md)已实际读回新增段及相邻正文并通过，窄写入权已释放。

### [Diffusion Models Beat GANs on Image Classification](https://arxiv.org/abs/2307.08702v1)

[v1 §§3.2–3.3、4.1–4.3、Tables 1–4](https://arxiv.org/pdf/2307.08702v1#page=5) 在冻结 256×256 ADM U-Net 选层和噪声时点，空间池化后训练线性头；只比较选定表示时可胜受测 BigBiGAN，仍落后强监督或 MAGE 参照。作者明说未能匹配其他线性探针资源，BigBiGAN 最佳生成 FID 还使用不同输出分辨率。结论是生成预训中存在可用表征且要挑读出位置，不是 GAN 与 diffusion 的一般排序。

### [Unifying Structure Reasoning and Language Model Pre-training](https://arxiv.org/abs/2301.08913v2)

Replacement #750。[v2 §IV.C(b)/Table IV](https://arxiv.org/pdf/2301.08913v2#page=7) 对 [v1 §3.3](https://arxiv.org/pdf/2301.08913v1#page=7) 新增在 2WikiMultiHopQA 上拆开结构推理损失和 MLM 的对照；测试联合 EM 为单 MLM 57.25、单结构损失 57.52、组合 59.00（联合 F1 65.90/66.74/67.32）。v1 已经报告按图结构模体的消融以及 10%/100% 下游数据对照，不把表号移动计作新增；单数据集与既有数据制备限制仍在，不据此认定所有结构监督都有独立收益。

### [Learning to Compress Prompts with Gist Tokens](https://arxiv.org/abs/2304.08467v2)

Replacement #812。[v2 §5/Table 2、App. D](https://arxiv.org/pdf/2304.08467v2#page=7) 对照 [v1](https://arxiv.org/pdf/2304.08467v1)：新增随机抽取的 100/252 人写指令，3 位人工评审比较单 gist token 和保留原指令的 positive control。LLaMA-7B 人工平均胜率 52.3%、ChatGPT 48.0%；FLAN-T5-XXL 分别 40.6% 和 42.0%。人工彼此的平均 κ 仅 .24/.33；接近总体胜率不证明逐项一致或可以普遍用模型替代人。只收裁判证据差额；不再收 v1 已有的 mask、缓存和效率机制。

### [The Waymo Open Sim Agents Challenge](https://arxiv.org/abs/2305.12032v3)

Replacement #831。[v3 App. A.4/Table 4/Fig. 6](https://arxiv.org/pdf/2305.12032v3#page=17) 对 [v2 App. A.3–4](https://arxiv.org/pdf/2305.12032v2#page=16) 新增对 open-loop 训练的 Wayformer sim-agent 在闭环模拟中的刷新频率实测。重复同一样本的 32 rollouts，10 Hz 对 2 Hz 的 composite 是 0.291 对 0.425；多样 rollout 为 0.365 对 0.472。v2 已讲区分开闭环并提到这个现象，不重收任务定义；v3 的新增仅使这个频率-评分反例可核，不认证真车性能或所有闭环策略的最优频率。

### [On decoder-only architecture for speech-to-text and large language model integration](https://arxiv.org/abs/2307.03917v2)

CS Replacement #899 与 eess Replacement #143 同一 v2 事件。[v1 §4、Table 1](https://arxiv.org/pdf/2307.03917v1#page=5) 对 [v2 §4.1、§4.3 和 Table 1](https://arxiv.org/pdf/2307.03917v2#page=5)：v2 的每语种 1,000 小时仍为内部数据的描述，清单补入 EN、AR；Table 1 列同一套 12 语种与 B1/B2/D1/E0–E5 比较，平均及逐语种 BLEU 不变。它改变如何描述训练条件，不证明增加两种测试语种、凭新增数据使 BLEU 提升或改动声学接口。[独立回执](../_sources/daily-20230719/FIRST_BATCH_INDEPENDENT.md)已逐版确认此边界；不重新采用 v1 已有机制。

## 5. 缺口与下一步

- **当前可执行：** 无。全部 30 个家族、重要排除、覆盖停止点和两处实际 Books 改动已核。
- **本窗终态保留项：** 下列外部缺口及暂停源不用于正面证据、Books 或无遗漏断言；只到各自所列原件或授权条件才定点重开。
- **窗外已取证，停止重复搜索：** Llama 2 的 [Meta 研究页 16:06:29Z 回放](https://web.archive.org/web/20230718160629id_/https://ai.meta.com/research/publications/llama-2-open-foundation-and-fine-tuned-chat-models/)已含明确 FB CDN PDF，17:07:34Z 实取 76 页，[协调方取证记录](../_sources/daily-20230720/DISCOVERY.md)对照 arXiv v1 后，去水印和空白的 76 页提取文字一致，不承诺字节或图片一致。两者都晚于本窗 16:00Z 截止。[微软伙伴稿](https://blogs.microsoft.com/blog/2023/07/18/microsoft-and-meta-expand-their-ai-partnership-with-llama-2-on-azure-and-windows/)标 15:45:33Z，现有首份 [HTTP 200 保存体](https://web.archive.org/web/20230718160253id_/https://blogs.microsoft.com/blog/2023/07/18/microsoft-and-meta-expand-their-ai-partnership-with-llama-2-on-azure-and-windows/)在 16:02:53Z，只有合作声明与模型访问申请入口，不能证明同日权重可下载或技术正文先发。本日候选不变；仅取得 **2023-07-18 16:00:00Z 前可验证公开的同版完整作者正文** 时定点重开归属，不把可能的更早日期当已排除。
- **Anthropic 外部保留：** [Measuring Faithfulness](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning) 和 [Question Decomposition](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning) 的旧/新站发布字段均为午夜，但一版为 `-07:00`、另一版为 `Z`；[旧测量页](https://web.archive.org/web/20230724145422id_/https://www.anthropic.com/index/measuring-faithfulness-in-chain-of-thought-reasoning)编辑时间及作者合帖已晚于 16:00Z。既不判本窗首发，也不判旧页更早不存在。仅凭带日时区的真实发布字段或同版完整公开正文，在两篇归属处分别重开；本次不计候选或 Books。
- **精确前稿保留：** [DIGEST `2307.07652v1`](https://arxiv.org/abs/2307.07652v1) 的单/多流局部学习已有 [ICLR 2023 前稿](https://openreview.net/references/pdf?id=pVaK12rWe)。现版相对此稿有非凸收敛分析与 ResNet20 仿真差额，但尚不能与 [同团队 2023 workshop](https://openreview.net/forum?id=RgO8xtV1Qq)可证的公开确版和时点比较。只在获得 workshop 精确公开原件、可信版本/日期字段可定位差额时重启 #60，不采旧机制或未定差额。
- **机构索引外部保留：** Google Research 论文库/DeepMind、Meta FAIR、通义早期、DeepSeek、Moonshot、智谱、ByteDance Seed、Baidu ERNIE、MiniMax 的同期完整可读技术入口仍有缺失。[入口、取值/停点与可接受替代](../_sources/daily-20230719/DISCOVERY.md#机构覆盖停点)逐源记录；这些缺口不支持“本窗没有遗漏”。仅获同期官方网站目录、API 保存体或具名原件时重开该来源，不重跑三份 arXiv 公告。
- **用户暂停：** SRC-TENCENT-HUNYUAN 未查询、未用替代入口；只在用户重新授权时恢复。

## 6. 复核

复核者：本轮主协调（非 07-19 日报与 Books 改动作者）
结论：通过

[整日非作者复核](../_sources/daily-20230719/FINAL_INDEPENDENT.md)逐组核对 30 个唯一家族、重要修订与代表排除，复用首批原榜和写前/写后回执。量化的 MMLU、BBH 与 GSM8K 已按原表分开；机构缺口只留在 §5。机器校验通过，仅检查报告结构与一致性。
