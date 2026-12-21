# Daily Research — 2023-10-14

**规范：** V3
**窗口：** 2023-10-13 ～ 2023-10-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:39:03+08:00

## 1. 结论

24 个当窗家族（含四项重要修订）完成必要证据审阅、Books 处置与整日独立复核。DistillSpec 把草稿训练分布和 target 的验证合同分开；Ring Attention v3 更改容量对照，不与旧 TP 表口径混算。OpenLEAF 的全局提示包与 LMIndexer 的索引器组合各有受限对照，均不把组合差异归因于单一组件。Qwen 补丁收录为四个脚本的评测协议变更，不是新跑分。QLLM 的等价拆分与近似合并边界已落 Ch49，通过实稿写后。历史机构目录仍有外部缺口，本结果不宣称全部原件可恢复。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,481 个日期项按 UTC 窗无命中，10-11 和 10-19 夹窗；[论坛活动](https://forum.openai.com/public/events/exploring-the-future-of-math-and-ai-with-terence-tao-and-openai-2023-10-12)标 10-13 00:00–01:30 UTC，为交流活动 | 受阻 | 现 Research 已取；缺当窗研究历史完整索引或受影响的具名原公告 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现目录；[历史原页](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research)实取，2023-10-12 15:38Z 略早于本窗 | 受阻 | 该页不能覆盖此后 24 小时；需要同期可枚举目录或本窗具名技术件 |
| SRC-GOOGLE-AI | [十月 Blog](https://research.google/blog/2023/10/) 10-13 的 [Batch Calibration](https://research.google/blog/batch-calibration-rethinking-calibration-for-in-context-learning-and-prompt-engineering/)同[旧稿 v1](https://arxiv.org/html/2309.17249v1) §3–4，机制、模型、batch 与 prompt 对照已存在；查过 [Pubs 近档](https://web.archive.org/web/20231001193915id_/http://research.google/pubs/) 与 DeepMind [p8](https://deepmind.google/research/publications/page/8/)/[p9](https://deepmind.google/research/publications/page/9/) | 受阻 | Blog 历史卡和具名项目已核，Google Pubs 旧页无完整日期题录；DeepMind 页是当前题表，不当同期抓取 |
| SRC-META-AI | [FAIR 当窗原页](https://web.archive.org/web/20231012183503id_/https://ai.meta.com/research/)实读，抓取 2023-10-12 18:35Z；是精选及主题入口 | 受阻 | 不把该首屏当当天全部发布，缺同期可枚举题录或具名原件 |
| SRC-QWEN | [旧仓公告](https://github.com/QwenLM/Qwen#news-and-updates) 09-25、10-17 夹窗；[旧 main 当窗固定补丁](https://github.com/QwenLM/Qwen/commit/f076e2fa42b92e3bf951d63b664ebf44170aa122.patch)与 [公开 PushEvent](https://data.gharchive.org/2023-10-13-3.json.gz) 同 head；[来源账](../_sources/daily-20231014/DISCOVERY.md#qwen-当窗评测协议)记已核分支、父子稿与模型配置 | 受阻 | 具名补丁和现存 main 限窗切片已处理；仍缺同期官方 Research 完整目录或能定日的其他技术件，不把单个推送当站点全覆盖 |
| SRC-DEEPSEEK | [官网 11-07 回放](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)实得 Coder 页面，晚于窗；仓 REST 限流，官方 [Coder 主支限窗历史](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-12T16%3A00%3A00Z&until=2023-10-13T15%3A59%3A59Z) HTML 的提交组为空 | 受阻 | 缺本窗官方研究页或可定日具名原件，窗后项目和具名主支不能证明站点本窗为空 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)实取现代目录，最近历史指针 2026-03-30；[Cookbook 主支限窗历史](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/?since=2023-10-12T16%3A00%3A00Z&until=2023-10-13T15%3A59%3A59Z) HTML 的提交组为空 | 受阻 | 需要覆盖本窗的旧官方目录或能定日的具名技术件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后重开，不记为无条目 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)实取现目录，历史指针 2026-06；REST 限流，[ChatGLM2 主支限窗历史](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-10-12T16%3A00%3A00Z&until=2023-10-13T15%3A59%3A59Z) HTML 的提交组为空 | 受阻 | 需同期研究目录或原始具名发布；主支切片不等完整研究源 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)实取现代页；复算留存的 [2023 年官方 API 载荷](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) 11 条，最近前后为北京 09-09、10-20，当前匿名返回空不作否证 | 受阻 | 当前可见旧条目切片无命中；须同期目录或能绑定团队与日期的具名原稿，现行 API 不证明当年完整性 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)成功取现页，近档 2025-06；REST 限流，[ERNIE release/v1.5 限窗历史](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-12T16%3A00%3A00Z&until=2023-10-13T15%3A59%3A59Z) HTML 的提交组为空 | 受阻 | 需要本窗具名发布、同期公告或确切的其他分支原件 |
| SRC-XIAOMI-MIMO | [作者项目](https://github.com/XiaomiMiMo/MiMo)明确为 2025 MiMo-7B 系列，README 实取；非泛指小米历年研究 | 不适用 | 仅限正式 MiMo 来源，不推小米其它团队 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)实取现页，目标日未得历史指针 | 受阻 | 仅以 MiniMax 当窗早期官方目录或可定日技术件重开 |
| SRC-ARXIV | [2023-10-13 官方原榜回放](https://web.archive.org/web/20231013210227id_/https://arxiv.org/list/cs/new)复原三段共 688 条；实际筛选、版本差额及具名边界见[来源记录](../_sources/daily-20231014/DISCOVERY.md) | 已检查 | 只按约定主题与定点修订闭合，不把 688 当候选数或全学科召回 |
| SRC-OPENREVIEW | [Prometheus](https://api2.openreview.net/notes/search?term=Prometheus%3A%20Inducing%20Fine-grained&content=title&limit=10)、[QLLM](https://api2.openreview.net/notes/search?term=QLLM&content=title&limit=10) 同题公开 note 的 `odate` 均为北京 10-14 00:17:52，已在窗外；[DistillSpec](https://openreview.net/forum?id=rsY6J3ZaTF) 为后发会议稿 | 已检查 | DistillSpec 单 note API 403；未见具有日期或版差证据的更早同正文，不以正式稿回投 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DistillSpec v1](https://arxiv.org/html/2310.08461v1) | 2023-10-13 | 分离草稿自采人口、蒸馏距离和服务端接受合同；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [QLLM v1](https://arxiv.org/html/2310.08041v1) | 2023-10-13 | 拆离群通道再合其他通道，将变幅、宽度和误差分账；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) 只增原宽与原函数分责，[写后通过](../_sources/daily-20231014/REVIEW-HANDOFF.md#非作者复核书稿与来源) |
| [Prometheus v1](https://arxiv.org/html/2310.08491v1) | 2023-10-13 | 在相同评分规范里分验 rubric、参考回答和批注监督；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rubric-formationcriterion-execution-与-ranking-必须分层) |
| [Self-critiquing Plans v1](https://arxiv.org/html/2310.08118v1) | 2023-10-13 | 将生成、能否判错和回传反馈粒度拆开比较；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别) |
| [Efficient Integrators v1](https://arxiv.org/html/2310.07894v1) | 2023-10-13 | 将增广扩散的 score 与可解析动力项拆开，再分别比较确定与随机数值积分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 score、模型家族和数值预算的结论不替代 Ch24 的路径与 sampler 资格 |
| [Do pretrained Transformers Really Learn In-context by Gradient Descent? v1](https://arxiv.org/html/2310.08540v1) | 2023-10-13 | 用相同示例的顺序扰动否定与顺序不变更新的等价；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [Can We Edit Multimodal Large Language Models? v1](https://arxiv.org/html/2310.08475v1) | 2023-10-13 | 把文本编辑成功、跨图像泛化和无关图像的局部性拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型、数据和 top-token 度量不足以定义通用编辑交付资格 |
| [MemGPT v1](https://arxiv.org/html/2310.08560v1) | 2023-10-13 | 将主上下文、本地工作状态、可回读历史与继续控制权分开；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#memory-粒度必须分层不能用一个-summary-同时承担证据与画像) |
| [Ring Attention v3](https://arxiv.org/pdf/2310.01889v3#page=7) | 2023-10-13 | 重要修订：把容量评估改为 FSDP 固定总 token 等批条件，重报 32×A100 的实际容量对照；不重复评分，[前版](../07/README.md) | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#把序列计算分布到多设备)，未引用被替换的绝对长度 |
| [Loose Lips Sink Ships v2](https://arxiv.org/pdf/2310.05199v2) | 2023-10-13 | 重要修订：补 TL;DR 的有／无 PPO KL 配对，分离长度和独立偏好；不重复评分，[初版](https://arxiv.org/abs/2310.05199v1) | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#长度奖励改变学习支持不只是节省输出) |
| [D² Pruning v1](https://arxiv.org/html/2310.07931v1) | 2023-10-13 | 将邻域代表性与单样本难度共同影响采样，与按难度直接截断对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部嵌入数据覆盖不等生成模型训练的有效样本 |
| [Context Compression with Sentinel Tokens v1](https://arxiv.org/pdf/2310.08152v1) | 2023-10-13 | 用压缩段边界与训练时 mask 允许后续只读摘要状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) |
| [Does Synthetic Data Make LLMs More Efficient? v1](https://arxiv.org/html/2310.07830v1) | 2023-10-13 | 同底模的合成问答在 QA 与续写上呈不同结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限添加实验并非等训练成本或真实样本替代率 |
| [Measuring Feature Sparsity v1](https://arxiv.org/pdf/2310.07837v1) | 2023-10-13 | 用可知稀疏真值的合成数据和非稀疏对照校准“有多少可解释特征”的代理；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) |
| [Visual Data-Type Understanding v1](https://arxiv.org/pdf/2310.08577v1) | 2023-10-13 | 区分视觉变换身份识别与对变换保持内容稳健，受控测域外反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同数据调优提升不批准域外泛化，更不支持规模外推 |
| [Expressive Power of Transformers with CoT v1](https://arxiv.org/pdf/2310.07923v1#page=7) | 2023-10-13 | 把生成中间 token 的串行步数当作计算资源，并在形式模型中给出与无步预算的分离；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#只是预测下一个-token少算了什么) |
| [Neural Diffusion Models v1](https://arxiv.org/pdf/2310.08337v1#page=8) | 2023-10-13 | 学习前向变换，区分少步训练和只在推理少步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同目标消融仅限图像分布与所测工作点，不迁移为通用替代 |
| [Synthetic Data Generation for Text Classification v1](https://arxiv.org/html/2310.07849v1) | 2023-10-13 | 以独立人标分歧分层检验合成数据替代，而非只看总体分类分数；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#标签的真值分歧与裁决不能合并) |
| [Debias the Training of Diffusion Models v1](https://arxiv.org/html/2310.08442v1) | 2023-10-13 | 用 clean estimate 的误差放大区分噪声回归权重与采样预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写) 已分目标权重和采样，有限对照不升级成通用 schedule |
| [SatLM v3](https://arxiv.org/pdf/2305.09656v3) | 2023-10-13 | 重要修订：新增规则推理按深度切片和跨模型的反例；不重复评分，[前版](https://arxiv.org/pdf/2305.09656v2) | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#局部验收条件与解释接口)；形式结论不为题意编译签字 |
| [Memorization Capacity of Multi-Head Attention v2](https://arxiv.org/pdf/2306.02010v2) | 2023-10-13 | 重要修订：将固定宽头和标量输出的存在性界扩到窄 head／向量输出；不重复评分，[前版](https://arxiv.org/pdf/2306.02010v1) | 深入完成 | 仅报告：理论存在性与固定预算下的真实任务不同；[Ch15](../../../../books/part-02-model/15-multi-head-attention.md#固定预算下怎样分配-head-数宽度与执行次数) 保留实测与硬件预算 |
| [Qwen-Chat 四项评测协议补丁](https://github.com/QwenLM/Qwen/commit/f076e2fa42b92e3bf951d63b664ebf44170aa122.patch) | 2023-10-13 | 不再让 greedy 评测继承模型包的重复惩罚默认值；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) 已将解码配置纳入被测对象身份；Ch20 承载 logits 机制 |
| [OpenLEAF v1](https://arxiv.org/html/2310.07749v1) | 2023-10-13 | 在逐图生成前显式共享实体外观与风格，测两种一致性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一次生成到-plan--generate--validate--retry) 已分共享计划与逐图生成；Ch66 承载评价验证 |
| [Language Models as Semantic Indexers v1](https://arxiv.org/html/2310.07815v1) | 2023-10-13 | 对齐下游生成式训练口径，比索引器组合而非单个 encoder；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#生成-document-identifier-把排序压力移到编码与解码) 已分码本、合法前缀、对象解析和下游相关性 |

## 4. 证据与知识整合

### [DistillSpec v1](https://arxiv.org/html/2310.08461v1)

§§3、4.1–4.2、5.1–5.3，Table 1、Figs. 3–5、App. D。草稿生成的前缀是训练输入，target 提供相同前缀的 logits；既不是把监督权交给草稿，也不是先接受本来会被拒的 token。试验含 LM1B 的 33M/234M decoder-only 与 T5-Small/XL 的 77M/3B；XSum、GSM8K 的 greedy 和 non-greedy 条件下，选哪种 divergence 与取样来源不固定。Fig. 3 的接受率和块进度可解释实测墙钟趋势，但前缀相关使 i.i.d. 推导不是每条轨迹的等式；Fig. 5 放宽规则属于有损，改 target 更是另一 baseline。蒸馏和 teacher logits、全部 draft/verify 及生产并发需另计。Ch48 既有独立 drafter 与 exact 目标提交，又有 draft-owned rollout、分布失配与有损规则；不重复加方案，也不把摘要倍率带到现役服务。

### [QLLM v1](https://arxiv.org/html/2310.08041v1)

§§4.1–4.3 Eqs. 3–5、§5 Tables 2/4–6，附录 B–C。拆大值通道时复制配对权重，量化前线性输出可等价；随后平均另一对近似通道、合并配对权重回到原宽度，不再普遍等价。以相同 0.07 扩展率、LLaMA-1-13B W4A4 的 EEC 配方，Table 2 仅拆 PPL 10.42、拆合 12.40、拆剪 17.54；自适应拆合 11.12，不能称同扩展率。Table 5 不带误差修复，13B W4A4 的均值从 OS+ 47.77 到仅重组 51.93；6 位却从 OS+ 64.52 到 64.37。Table 4 真计时为单 3090、8 位 7B、batch 1、L=1024：QLLM 184ms，INT8 154ms，FP 291ms；不是 W4A4 运行收益。前层线性可折叠，前层为非线性需显式运行时转换，另计校准和低秩重建。

[Ch49 写前与实际写后](../_sources/daily-20231014/REVIEW-HANDOFF.md#非作者复核书稿与来源)：仅在 FlattenQuant 后加入用近似合并换回原 GEMM 宽度，保留相邻正文。源文质量实验是 per-token activation，不是 FlattenQuant 的 per-tensor；不能把隔离的 8-bit 时点当 W4A4 执行证据。该段已独立核实稿，不代整日复核。

### [Prometheus v1](https://arxiv.org/html/2310.08491v1)

§§3–6、Tables 3–6。反馈生成包含标准、参考答案、批注和分数；它们不是同一测量。在 7B Feedback Collection 未见 rubric 上，完整/去 rubric/去反馈/去参考答案与 GPT-4 标签的 Pearson 为 0.847/0.745/0.673/0.626（Table 6）。外部 FLASK 的 13B Pearson 0.467，显式训练于该目标的 Coarse 0.517，GPT-4-0613 重采样一致性 0.835（Table 4）；同标签族训练和评估、三次抽样及另列的人评不等同。单一相关不测绝对正确、公平或放行风险，训练合成标注、人审与评测费用另计。Ch66 已分 rubric 形成、执行、排名和发布权限，不改默认 judge。

### [Self-critiquing Plans v1](https://arxiv.org/html/2310.08118v1)

§§4–5，Tables 1–3。仅取无害 Blocksworld：初次 40/100，LLM 自评并回提 55/100，外部 VAL 回提 88/100，平均轮数 1.00/3.48/4.18 不相同。LLM 检查在无效的 45 个最终候选里误放 38 个（Table 2）；分母不是开放任务的所有提案。不够资格的 verifier 即使写长反馈也不能代替判真。Table 3 的准确二元反馈 37/50，带首个错误 43/50，全部错误也是 43/50；样本和轮数不可混成等预算或证明详细反馈无用。Ch80 的失败检测/反馈/重采样和 Ch79 的条件执行仍各自验，不另推到开放工作流或具有副作用的环境。

### [Efficient Integrators v1](https://arxiv.org/html/2310.07894v1)

§§2–4、Table 1/Fig. 5：把增广扩散的可处理线性项、学习 score 和随机更新按数值职责拆开，同 PSLD 下的 Euler-Maruyama 与 splitting SDE 对照有意义。Table 1 的 50/100 NFE 两档，SPS-S 的 CIFAR-10 FID@50k 为 2.76/2.36，Euler-Maruyama 为 30.81/7.83；同表的预条件支路 2.74/2.47，较高预算时反而略差于未预条件的 SPS-S。不同 VP/VE/CLD/DDPM 的列不能全归因积分器，NFE 也不是端到端耗时。Ch24 的路径、预测与数值修正各自绑定，不由小图像分布结论签通用 sampler。

### [Do pretrained Transformers Really Learn In-context by Gradient Descent? v1](https://arxiv.org/html/2310.08540v1)

§3.2、定理 1/式 3、Fig. 2、App. B。等价定义要求同任务所有查询、同示例的预测相符，因此如果基线对示例排列不敏感，则 ICL 也须不敏感。固定 batch 求平均梯度属此类；抽换训练批、在线 SGD、带位置的算法不是同一前提。Fig. 2 在 LLaMA-7B / AGNews 比较相同八个示例的十种排列，ICL 的词表分布波动不能用顺序不变的 batch 更新解释，不证明真实模型内部从不经历任何梯度式运算或小模型理论无效。Ch8 已把权重冻结、提示顺序与识别算法的证据门分开。

### [Can We Edit Multimodal Large Language Models? v1](https://arxiv.org/html/2310.08475v1)

§§3–4、Table 2。MMEdit 将编辑可靠性、文本泛化、文本/图像局部性各测；高编辑命中不能代无关视觉样本保持。MiniGPT-4 在 VQA 编辑上，SERAC 文本局部性 100.00 而多模态 0.33，MEND 对应 98.73/71.33；图像描述编辑中，MEND 多模态局部性为 59.53，不能给单方法独立于任务的保证。指标是作者定义下预测一致性和编辑目标，不等可验证删除、语义一致或部署 SLO。Ch23 的视觉读取与 Ch27 的数据治理不该接收此榜单为默认编辑策略。

### [MemGPT v1](https://arxiv.org/html/2310.08560v1)

§2.1–2.4、§3 Tables 2–3、Fig. 7。工作状态在主上下文里显式读取/编辑，历史另存，分页读取和预算报警只发出管理事件；函数结果可触发后续事件，不代表无需等待或权限检查。会话开场 Table 3：v1 带 recall 与仅 working context 的 CSIM-1 是 0.817/0.820，仅 recall 是 0.749，不能写成外存越多就自动用于首轮；v1 的 CSIM-H 也不能错读为 v2 的结果。Doc-QA 每点随机 50 题，比较同检索器，工作区可回读不等扩大模型真实上下文或无成本检索。Ch77 已分可撤销画像、可回读原始记忆与当前可见上下文；工具流程权限与 Ch81 分工。作者站和仓的已恢复切片晚于本窗，按当窗 arXiv 正文采，不以正文中 10-11 对话日期当公开。

### [Ring Attention v3](https://arxiv.org/pdf/2310.01889v3#page=7)

精确 v2→v3 §5.1–5.3、Tables 3–4 页图：v2 的 TP 且每序列 batch 1 容量表改为 FSDP 下固定总 token 数的对照；基线 n 条各长 l，对照改为 m 条各长 nl/m，不保证序列数、注意力总配对数或 MFU 相同。32×A100/7B 的 v3 Table 3 是 BPT 128k、Ring 4,096k；v2 同卡数/模型标题的 Ring 是 32,768k，绝不能把两版绝对长度拼成等设置退化倍率。v3 §5.2 另含 TP 的训练效率条件，Table 4 可见版面列了上下文规模而未给可以引用的 MFU 数值；§5.3 的 13B ShareGPT 微调是到 512K 的另一实验。只收测量口径变化，不用未实现的 all-to-all 给性能背书。Ch22 不固化这些旧最大长度，已有容量与实际训练/检索能力分账。

### [Loose Lips Sink Ships v2](https://arxiv.org/pdf/2310.05199v2)

对照 v1 的偏好长度说明与 v2 Appendix A.3–A.4、Fig. 7/Table 6。新的 TL;DR 比较把 PPO KL 权重 β=0.05 与 β=0 单列，GPT-4 在这对配置的胜率 58%/42%，表列输出长度 51/220（不补未注明单位）。没有较长内容必然更差的定理，也不能从此隔离 reward model 的去偏模块；改变 β 同时改变策略偏离和输出分布，评分者也可能有长度偏好。Ch31 已把输出长度、真实质量与训练先验分开，保当前可审的 KL 约束、独立效用及多长度切片。

### [D² Pruning v1](https://arxiv.org/html/2310.07931v1)

§§3–5、Tables 1–2：基于表示构造邻接，把邻居难度信息汇入候选，并让已选点的覆盖回传影响后续挑选；这不是直接拿高损失样本排前。ImageNet-1K/ResNet34 去掉 80% 时随机/CCS/D² 的准确率为 62.5/64.5/65.9；去掉 90% 时为 52.3/57.3/55.6，D² 不再赶上 CCS。ImageNet-1K 依前期 CIFAR 试探为每组择优三套，不能把策略搜索当零；ANLI 用 RoBERTa 分类微调，不是 LLM 预训练。表征构建、建图/采样、复训和真实任务均是净节省条件。

### [Context Compression with Sentinel Tokens v1](https://arxiv.org/pdf/2310.08152v1)

§3.1–3.2 Fig. 1、§4 Table 1、附录 B/C。两个 sentinel 围住可压缩原 token，段结束状态作为后续可读载荷；未划入范围的 token 仍直接可见，训练 mask 与推理丢弃原段 KV 必须一致。WikiText-2 / RedPajama-3B 无压缩（比例 0）的 PPL 为 11.2；比例 .9 时，局部基线为 22.9，学习压缩为 14.0，仍不等于无压缩。Fig. 4 是生成 100 tokens 的 peak cached memory 容量案例，非全服务时延。Ch22 已有 direct→summary 接续与回读退路，不能用这份局部渐进曲线假定未来精细证据完整。

### [Does Synthetic Data Make LLMs More Efficient? v1](https://arxiv.org/html/2310.07830v1)

§4.1 Tables 1–2。950M GPT-Efficio 基座加合成问答后，表列 LAMBADA acc/PPL、StoryCloze、HellaSwag 不变（67.1/9.2/80.5/72.6），NQ 27.5→28.43，WebQ 40.6→42.12，TriviaQA 69.2→70.45。只支持这个配方把增量集中在被训练任务，不能由跨档 GPT-3 比较或同数值推通用能力保持；未配平同有效 tokens、生成过滤费用与重新训练。仅报告任务条件和反侧。

### [Measuring Feature Sparsity v1](https://arxiv.org/pdf/2310.07837v1)

§§3–4 Figs. 1–3、App. D/E/H：用已知稀疏系数的合成分布比较尺度归一重构损失和平均系数范数，两者在合成真值低于约 20 时有区分力，较高处饱和；简单非零数偏高，未归一损失受尺度影响。BERT 层激活和实际嵌入的趋势只能在稀疏/线性假设下解释，真特征数多或近似高斯时失效。Ch5 已要求字典读出与功能干预分别检验；不由拟合曲线签真实语义数目、删权重安全或机制因果。

### [Visual Data-Type Understanding v1](https://arxiv.org/pdf/2310.08577v1)

§§3–6、Figs. 3–6、Table 1。先要求分辨“是哪种视觉变换”，而不只识别内容或是否有分布漂移；27 类在合成与自然组拆测。SyntheticTypeIdent 的 CLIP ViT-B/32 全量微调切片，zero-shot 的 ID-I/OOD-I 为 0.451/0.457，仅用 TeDaTy 微调为 0.669/0.392；混合 COCO 的另行条件为 0.646/0.394。域内增益不能盖域外回落，冻结哪一侧也会改结论。有限模型上的尺度拟合仅描写已测趋势，不外推万亿参数门槛。只作视觉输入类型应单独验收的对照，不改全局规模判断。

### [Expressive Power of Transformers with CoT v1](https://arxiv.org/pdf/2310.07923v1#page=7)

§3.2–3.3 与 §§4–5。定理 1 用可分起点的位置编码与 saturated decoder，在 n+1 生成步模拟正规语言的有限状态机；与零生成步模型的严格分离仍依赖文中所述复杂度类假设。定理 2 上界计 t(n) 模拟步加输出长度，不是实际模型零样本就会学习所需状态、或同预算更准确；允许中间 token 属读写工作状态，不等训练内算法辨识。保留模型假设与串行费用，Ch8 已把额外中间计算与训练习得、可靠性分开，不重写常规模型能力结论。

### [Neural Diffusion Models v1](https://arxiv.org/pdf/2310.08337v1#page=8)

§§2–4.3、Table 4 与 App. Table 8。前向使用带时间的可学变换，不只改求解器；DDPM 分支为恒等变换、匹配训练目标/超参作比较。CIFAR-10 训采同为 10 步的 FID 为 DDPM 37.83、NDM 31.56；若两者均以 1000 步训练再只采 10 步则为 43.85/48.41，方向反转。学习似然和视觉质量不总同向，反演与重新训练均要付费，有限规模不许把固定 1000 步 checkpoint 当已匹配更粗网格。

### [Synthetic Data Generation for Text Classification v1](https://arxiv.org/html/2310.07849v1)

§§4.2–4.5、5.1–5.2、Tables 1–2、Fig. 2。用标注者对多数标签的同意比例分层，不把同意当事实真值。BERT 的 Sarcasm macro-F1 在真实、零样本合成、少样本合成下为 89.9%、51.1%、63.6%；同一列 Tweet Irony 的少样本合成却是 81.5%，高于真实数据 72.2%。少样本支路使用真实示例，不是纯合成替代；阈值变化也改变测试人口，不能因线性相关而断言主观性导致全部差距。保生成、示例选择、人标与下游训练费用；Ch27 已将真值、分歧和裁决分开，不另设自动替代阈值。

### [Debias the Training of Diffusion Models v1](https://arxiv.org/html/2310.08442v1)

§3.2 Eqs. 9–10、§4.3、§5.1–5.2 Table 1。把噪声预测转为 clean estimate 时，残差乘以 `1/sqrt(SNR(t))`；即使噪声 MSE 一样也不等各时刻 clean 误差一样。作者提高高噪声 loss 权重，非只换 sampler，也不由倍率公式推出最佳权重。在 FFHQ 256px、ADM、500k 次训练、50k 生成样本的重训对照，20 采样步的等权/P2/新权重 FID 为 41.2703/34.3992/29.3796，1000 步时 P2 和新权重为 6.5173/6.3537；P2* 原论文的预算未配平，不混作对照。目的函数、采样间距和评价人口限制迁移；重训、权重选择和采样全计，不用 FID 签分布无偏。

### [SatLM v3](https://arxiv.org/pdf/2305.09656v3)

与 v2 §§3–4 对照，模型写声明式规范、求解器负责形式求值本来已有；v3 Tables 1/6/11 新增 BOARDGAMEQA 深度切片、GPT-3.5-turbo-0613 的跨模型对照及 Fig. 4 形式化例。code-davinci-002 greedy 时 BOARDGAMEQA 深度 1/3 的 SATLM 为 87.6/69.0，CoT 为 64.7/56.5；不同深度不等在同题上只增加一层，且两者均随深度回落。GPT-3.5-turbo 的 GSM 为 PROGLM 77.9、SATLM 76.4（Table 6），求解器不能纠正错译的输入事实。采用表内各配置，不混 Table 1 的 80.7 与附表聚合 80.8。全部文字→规范、求解、候选和核验费用另计；Ch79 已分题意编译与局部检查，不添另一位最终裁决者。

### [Memorization Capacity of Multi-Head Attention v2](https://arxiv.org/pdf/2306.02010v2)

与 v1 的 Thm. 1/§5 对照：v1 固定键/query 头宽等于嵌入维度、标量输出，能拟合的样本数有 `H(n-1)+1` 的充分界。v2 Thm. 1 用 `r=min(n,d_h)` 写成 `H(r-1)+1`，允许向量输出（value 宽度至少输出维度），仍要求 `n<d`、逐样本上下文满行秩和 query 集合 Kruskal rank 至少 `n`。Fig. 2(c) 是合成数据上的局部饱和观察，不是普适上界；附录 I 的秩上界有更强前提。§5.1 的真实数据诊断只测假设是否符合，不验真实任务能力或同参数扩 head 的收益。不能由存在性跳到 SGD 收敛、实际可召回知识数或 KV/延迟；Ch15 保独立的参数、KV、训练和实测比较。

### [Qwen-Chat 四项评测协议补丁](https://github.com/QwenLM/Qwen/commit/f076e2fa42b92e3bf951d63b664ebf44170aa122.patch)

[公开 PushEvent](https://data.gharchive.org/2023-10-13-3.json.gz) `32531295668` 将官方 main 父子提交绑定到 2023-10-13 11:44:54 BJT。父版的 C-Eval、GSM8K、HumanEval、MMLU 四个 Chat 脚本均从 checkpoint 读取 `GenerationConfig`，再设 `do_sample=False`；补丁只在这四处加 `repetition_penalty=1.0`，未换 sampler、权重或判分。固定的 7B/14B Chat 模型配置差分均从未声明该字段变成 `1.1`；旧调用未另传配置时可继承该值。[Transformers 4.31.0](https://github.com/huggingface/transformers/blob/v4.31.0/src/transformers/generation/utils.py#L765-L801) 的重复惩罚是 greedy 选最大值前的 logits 处理，不是 sampling 开关。若 checkpoint 已是 `1.0`，这项覆盖不会新增行为差；非中性默认才构成已定位的协议依赖。具体模型配置、调用与时间证据见[来源账](../_sources/daily-20231014/DISCOVERY.md#qwen-当窗评测协议)。复现要绑定脚本、checkpoint/runtime 和最终生效的解码配置；只核这项覆盖，不声称其他默认也被锁定、历史榜单由此重算或分数改变。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已要求把解码配置纳入评测对象；[Ch20](../../../../books/part-02-model/20-sampling.md#logit-penalties-与约束的边界)已有 logits penalty 与采样顺序，不重复写 Books。

### [OpenLEAF v1](https://arxiv.org/html/2310.07749v1)

§3.1 的逐图提示本来就参考整篇文本；有／无 global context 开关比较的是是否再用 GPT-4 抽取共用主体、按共享外观描述重写各图提示，并前置共同风格。两项一起变化，未隔离实体改写、风格前缀或提示长度。§4.1–4.2 在作者的 30 题四任务集上使用 2023-07 text-only GPT-4 API、默认参数 SDXL v1.0；BingChat precise 模式的 Table 1 实体／风格均分由 7.84/8.00 升到 8.40/8.22。Table 2 比同一输入的两条生成图序列，加全局提示的实体／风格偏好为 64.67%/56.65%，分别是 24/29 题、167/203 票，不是独立人数；v1 未披露人数、盲法、呈现顺序或投票相关性的处理。§4.3/Table 3 另以十个同故事图对做排序相关，不复用 Table 2 的分母，也不证明自动评审可替代人评。论文未给配平的采样预算或时延；计全局提取、重写、多图生成与评审费用。保留「共享条件值得在本域做有／无对照」，不签身份或风格保证。Ch24 已承载共享文本计划与逐图生成，Ch66 已区分成对人评、自动代理与外域有效性，不另写章。

### [Language Models as Semantic Indexers v1](https://arxiv.org/html/2310.07815v1)

§§3–4 把按前缀逐位置选择离散码的 encoder-decoder、各位置码本和重建／对比训练作为一个索引器组合，再用 query→ID 监督训练并由目录解析；对照的 rq-VAE/HC 则用现成文本 encoder 后另量化或聚类。§5.2/Table 3 与 App. A.3/Table 10 的生成式商品搜索比较对齐 T5-base 基础 checkpoint、10,000 下游监督步、batch 32、beam 20，在同商品库与测试切分上比较（同学习率搜索网格，不是同选中值）。Amazon-Beauty 的 NDCG@5/MAP@5：LMIndexer 0.3187/0.2888，rq-VAE 0.2710/0.2469，HC 0.2172/0.1959。对齐下游流程不等于同自监督预训练、码本制备或初始已适配权重；只支持索引器组合的效果，不能归为 encoder 单因素。反侧是另一个任务的 Table 5：MS MARCO 1M 的 MRR@10 为 0.5485，低于 DPR 的 0.5561，不把它拼入 Table 3 的预算。计建码本、训练、beam、目录映射与更新；未核实机或线上成本。Ch76 已区别码的可区分性、生成覆盖与最终对象相关性，并保留显式索引路径，不另写章。

## 5. 缺口与下一步

- 本窗无剩余可执行候选或书稿复核。[New、Cross 与 Replacement 主题处理](../_sources/daily-20231014/DISCOVERY.md)是约定边界内的筛选，不宣称全学科无漏。
- **本窗终态保留项：** §2 所列不可枚举机构目录、具名早稿与暂停来源不用于正面证据、Books 或无遗漏保证。只有取得 §2 相应的同期可枚举官方目录、带公开日期的确版技术件，或用户恢复暂停来源时才定点重开。不扩查其他日期或 Weekly。

## 6. 复核

复核者：Codex 主对话（非报告作者；Carver 撰稿）

结论：通过

独立复核实际 §2–4、24 项确版及 Books 处置，按[具名复核入口](../_sources/daily-20231014/REVIEW-HANDOFF.md#不缩减范围的独立复核入口)检查同期原榜三段、当窗／早稿、四项修订、相关高信号排除及停止范围。代表抽检 New #20/#46/#72；前两条因确版存在受限但可比的对照而新增，TabLib 下游训练仍未验证。其余明确域外或证据门已判的条目没有逐项复读。另核 Qwen 固定补丁、公开事件、非中性模型默认；仅采评测配置依赖，不写重跑结果。Visual Data-Type Identification 改正仅 TeDaTy 和 COCO 混合的条件；[Ch49 实际写后与来源复核](../_sources/daily-20231014/REVIEW-HANDOFF.md#非作者复核书稿与来源)通过，形状恢复不等函数恢复。机构限窗仓切片与站点完整性分开，外部目录和暂停源按 §5 保留，不因此挡住整日报。
