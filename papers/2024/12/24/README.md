# Daily Research — 2024-12-24

**规范：** V3
**窗口：** 2024-12-23 ～ 2024-12-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:53+08:00

## 1. 结论

本窗完成 20 个材料家族的证据审阅：17 项 v1 论文及 3 项重要修订。新增书稿一处：MoEtion 为训练 checkpoint 增加一种按路由暴露量分配快照预算的近似恢复分支，不能当精确续训。其余证据留日报：RAG 不能只优化最近邻检索时间，还要同时量端到端准确率及生成器读取的文档数；Best-of-N 训练则不能只看候选集合的覆盖率，还要验部署所用选择器能否找到正确候选。两者的共同点是局部代理指标不能替代完整链路，作者实测也不外推为生产保证。

来源缺口、用户暂停与窗外归属见 §5，未把宽榜大小视为候选数。[来源原件、筛选与停止界](../_sources/daily-20241224/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)的 12-20→12-27 段、[Day 12 回放](https://www.youtube.com/watch?v=SKBG1sqdyIU)和 Deliberative Alignment 原件/下一批 arXiv 公告。 | 已检查 | Day 12 属北京 12-21、Deliberative Alignment 原公开属北京 12-20；无本窗新增可核项。 |
| SRC-ANTHROPIC | [同期新闻回放](https://web.archive.org/web/20241221164515/https://www.anthropic.com/news)到[12-26 回放](https://web.archive.org/web/20241226114908/https://www.anthropic.com/news)夹窗，并定点核[研究原页](https://www.anthropic.com/research/alignment-faking)与后来 arXiv 版本。 | 已检查 | Alignment Faking 已归北京 12-18；本窗标题命中不作为一个新安全事件。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2024/12/)12-20 到月末、[DeepMind 出版档 p3](https://deepmind.google/research/publications/page/3/)及[具名条目](https://deepmind.google/research/publications/141788/)；BoN 论文另经 arXiv 公告核窗。 | 已检查 | Latent Deliberation 作者目录标 12-23，但正文链接的首个可证公告在北京 12-24。 |
| SRC-META-AI | 官方目录 [p9](https://ai.meta.com/global_search/?page=9)／[p10](https://ai.meta.com/global_search/?page=10)近窗切片和[12-19 Llama 回顾](https://ai.meta.com/blog/future-of-ai-built-with-llama/)。 | 已检查 | 可核原页未给本窗新发布；索引/博客不覆盖所有历史仓库操作。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)的 QwQ 11-28 → QVQ 12-25 两端，原日期带 +0800。 | 已检查 | QVQ 非本窗。 |
| SRC-DEEPSEEK | [官方更新史](https://api-docs.deepseek.com/updates/) 12-10 V2.5-1210 到 12-26 V3 的模型更新。 | 已检查 | 无本窗可见发布，不挪用后续 V3。 |
| SRC-MOONSHOT | [官方平台日志](https://platform.kimi.com/blog/posts/changelog) 12-02→2025-01-13 以及[组织建仓查漏](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-23..2024-12-24)。 | 已检查 | 无本窗具名发布，空建仓结果不替代技术日志。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源和不可分材料；未访问或改走其他入口。 | 受阻 | 待恢复授权。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)及[CogAgent 具名轨迹](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)夹窗。 | 受阻 | 未取得本日研究目录或可确认首次公开的同核心正文；模型名、上传/提交日期均非公开日期。 |
| SRC-BYTEDANCE-SEED | 2024 年降序[英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)／[英文博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，第 0 页首条已是 12-19／12-12，无需翻看更早页。 | 已检查 | 目录日只作切片，候选原文仍另核版本归属。 |
| SRC-BAIDU-ERNIE | [现存技术博客](https://ernie.baidu.com/blog/zh/)和[千帆更新档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 12-19→12-26 模型与运行时切片。 | 已检查 | 仅核实可恢复官方切片；未把现存页面解释为历史全集。 |
| SRC-XIAOMI-MIMO | [小米半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认 MiMo 推理模型首次发布为 2025-04。 | 不适用 | 仅指当前清单中的 MiMo 源。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)、[Agent 技术档](https://agent.minimax.io/docs/techblog)和[组织建仓查漏](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-23..2024-12-24)。 | 受阻 | 未恢复本窗研究目录；最早可见同主题报告在 2025，不能替代 2024 切片。 |
| SRC-ARXIV | [当日官方榜](https://web.archive.org/web/20241223030844id_/https://arxiv.org/list/cs/new)的目标多分类主题截面；New/Cross 取首稿，Replacement 定点比对重要事件。 | 已检查 | 宽榜原始 428／51／288 项，不能解读为当窗候选数或学科全覆盖。 |
| SRC-OPENREVIEW | [NeurIPS 2024 当年会议日程](https://neurips.cc/Conferences/2024/Dates)活动至 12-15；未发现本窗新的正式批次触发。 | 未触发 | 不扫描会议全集或暂停单项。 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers?date=2024-12-23) | 仅对当页具名相关标题做原件去重和漏项检查。 | 已检查 | 推荐日期不支持归属、性能或覆盖。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OG-RAG](https://arxiv.org/html/2412.15235v1) | 2024-12-23 | 检索单位从向量片段换成能配合覆盖事实的本体超边；2 + 1 + 2 = 5 | 标准完成 | 仅报告：强依赖手工领域本体及任务协议。 |
| [Quantifying Positional Biases in Text Embedding Models](https://arxiv.org/html/2412.15241v1) | 2024-12-23 | 同文做句位和扰动对照，检验 bidirectional embedding 是否真对位置等敏感；2 + 1 + 2 = 5 | 标准完成 | 仅报告：向量余弦不代替检索排序或最终回答。 |
| [Accelerating Retrieval-Augmented Generation](https://arxiv.org/html/2412.15246v1) | 2024-12-23 | 精确搜索变慢仍可能在同一质量目标下因 prompt 缩短而使链路更快，区分实际 profiling 与 CXL 模拟；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ENNS 和硬件选择的边界受测试索引、生成器及评估约束。 |
| [Data Laundering](https://arxiv.org/html/2412.15255v1) | 2024-12-23 | 测试集污染可由教师传到学生，审计范围不能止于学生直接训练文档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控完整性反例，不从有限模型定部署污染率或检测能力。 |
| [Context-DPO](https://arxiv.org/html/2412.15280v1) | 2024-12-23 | 在知识冲突里把遵循给定文档而非内部记忆写入偏好对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅反事实跟随指标，不代表真实可信度。 |
| [Two-Phase Pretraining](https://arxiv.org/html/2412.15285v1) | 2024-12-23 | 控制总体配比下单测顺序，并区分扩大语料与重复同一语料；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定数据清洗评分和 mixture 的对照。 |
| [Inference-Aware Fine-Tuning for Best-of-N](https://arxiv.org/html/2412.15287v1) | 2024-12-23 | 训练时把生成器和选择器的联合决策纳入目标，分离候选覆盖与最终命中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知架构接口的特定训练方法对照，受 verifier 与任务约束。 |
| [MMAudio](https://arxiv.org/html/2412.15322v1) | 2024-12-23 | 把音画时间条件与可由文本音频数据补足的语义生成分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限音频数据和同步评价，不外推任意视频。 |
| [MoEtion](https://arxiv.org/html/2412.15411v1) | 2024-12-23 | 同步完整状态转为按路由暴露量选存稀疏专家，并以混龄近似恢复换故障开销；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 有界近似恢复](../../../../books/part-04-training-system/35-checkpoint.md#精确恢复之外有界近似恢复是一项显式选择)。 |
| [HREF](https://arxiv.org/html/2412.15524v1) | 2024-12-23 | 人类回答作条件信息而非真值，按任务选择裁判协议；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不普适指定 judge 或指令跟随总分。 |
| [Collaborative Gym](https://arxiv.org/html/2412.15701v1) | 2024-12-23 | 用私有与共享状态、异步事件衡量协作过程和交付，保留真实人类对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原实验任务及基础 agent，不能授权提高自主性。 |
| [Align Anything](https://arxiv.org/html/2412.15838v1) | 2024-12-23 | 跨模态二元偏好外额外记录错误维度和语言反馈，测试各模态遵循；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限训练配置及反馈任务，非统一模态选择契约。 |
| [What Are Step-Level Reward Models Rewarding?](https://arxiv.org/html/2412.15904v1) | 2024-12-23 | 数学式与自然语言分解消融，削弱 MCTS 步奖等于解释质量的假设；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部数学任务反侧，不否定自然语言推理。 |
| [CLEAR](https://arxiv.org/html/2412.16112v1) | 2024-12-23 | 固定空间邻域的局部 softmax 及教师蒸馏重用预训练 DiT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同系列和固定高分辨率生成计划。 |
| [PruneVid](https://arxiv.org/html/2412.16117v1) | 2024-12-23 | 无问题的时空合并与有问题的视觉挑选分责，分验 TTFT 与答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：长视频问答、有限端到端测试。 |
| [OREO](https://arxiv.org/html/2412.16145v1) | 2024-12-23 | 用离线轨迹的 soft Bellman 一致性共同训练 policy 和显式 prefix value，替代配对偏好数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定轨迹分布、可判分奖励及受限搜索。 |
| [HoVLE](https://arxiv.org/html/2412.16158v1) | 2024-12-23 | 把异构视觉/词 embedding 教师蒸入同一表示模块，移除推理时独立视觉主干；2 + 2 + 2 = 6 | 标准完成 | 仅报告：约 2B 的对照不足以批准替代复合 VLM。 |
| [HippoRAG v2](https://arxiv.org/html/2405.14831v2) | 2024-12-23 | 重要修订：独立量抽取质量、段长混杂与离线索引成本，不重复评分。 | 深入完成 | 仅报告：小样本的辅助部件验收，不证明规模上限。 |
| [MLE-bench v5](https://arxiv.org/html/2410.07095v5) | 2024-12-23 | 重要修订：按赛题复杂度、领域及年代拆开 medal，暴露汇总评估的混杂，不重复评分。 | 深入完成 | 仅报告：旧试验拆分，不能归因题龄或泄漏。 |
| [Scaling up Masked Diffusion Models on Text v2](https://arxiv.org/html/2410.18514v2) | 2024-12-23 | 重要修订：补 GSM8K 微调和改报 zero-shot 模型比较，不能与计算匹配结论混读；不重复评分。 | 深入完成 | 仅报告：新增证据不改变现有的训练/采样预算分责。 |

## 4. 证据与知识整合

### [OG-RAG](https://arxiv.org/html/2412.15235v1)

v1 §4.1–4.3 把多个共享实体的事实绑定到本体超边，先匹配节点，再用贪心覆盖选上下文；没有 schema 时仍须承担本体定义、抽取失真和更新成本。§5–6 Tables 1–3 在少数领域 QA 比较普通 RAG 与图式检索，区分检索上下文质量和回答正确性；检索集合结构由领域 schema 提供，模型评估和人工归因试验都不能单独推广为所有开放域任务的因果收益。

### [Quantifying Positional Biases in Text Embedding Models](https://arxiv.org/html/2412.15241v1)

v1 §3、§4.2–4.3/Table 1 与 App. C–E：对同一文档在开头、中间、末尾插入干扰句或删去固定比例的句子，按新旧 embedding 的余弦并与打乱原句次序的回归对照；不同编码设置下首段扰动经常使向量变化更大，幅度并不一致。该诊断支持上线前单独验段落/分块的位次稳定性，训练截断机制只是解释假设，不能从余弦推出文档 top-k 翻转率、线上召回或最终答案变化。

### [Accelerating Retrieval-Augmented Generation](https://arxiv.org/html/2412.15246v1)

v1 §3.3–3.5 Fig. 2：50GB 向量库、batch 16，给 HNSW 改 `efSearch` 并各扫文档数 K，和 CPU/GPU 侧精确搜索同图对照；NQ 的精确搜索在较高回答质量区域可用较少文档、更快完成生成，不意味着扫描本身更快。FiD-T5 是 exact match，Llama-8B/70B 是 ROUGE-L recall，各用自己的质量线，不横向合并。§5–7/App. A 的 IKS 用 type-2 CXL 后侧 LPDDR 近存执行点积/top-k，CPU 汇并，原文性能来自 trace、RTL/时序参数的周期近似模型及服务器端仿真/上下游测量，不是量产 CXL 卡证据。真实服务还要量乱序到达、索引更新、CPU 汇聚、P95/SLO 与检索前后 batch；论文未建立这些部署保证。

### [Data Laundering](https://arxiv.org/html/2412.15255v1)

v1 §4.1、§5.1 和 §5.5 将小型 BERT/GPT-2 受控学生的成绩与无此教师流转的训练对照并列，在 GPQA、MMLU-Redux 等测试上显示：学生不直接接触测试材料，并不能排除教师传递造成的分数虚高。这支持审计时查教师数据来源和评测的独立留出、用从未供给教师的题衡量迁移，不能估计真实线上模型污染率、说明所有蒸馏都有问题，或以测试分数归因泄露。

### [Context-DPO](https://arxiv.org/html/2412.15280v1)

v1 §2–4/Tables 3–4 区分检索文档中的反事实、干扰段和模型自身记忆，构造响应采信文档 vs 坚持参数答案的两类偏好。ConFiQA 及反事实 NQ 的同基座 SFT/提示分支允许比较训练路径；对通常任务另测退化，不是“与检索形同就对”。§5 和 Limitations 的证据只支持受控上下文冲突条件，真实来源信任、失效时间和真实性仍需从检索/来源治理另行约束。

### [Two-Phase Pretraining](https://arxiv.org/html/2412.15285v1)

v1 §2–4/Tables 4–6 的 BASE-RO 保持整体配比、打散顺序，BASE-ND 同时改变资源占比，不能拿后者差额独自归因课程顺序。§4.2、§5 和 App. B 在约 1T 的下采样库存上确定混合方案，独立做 8B/15T 完整库存、较长 1.7T（同库存下重复压力变化）与 25B 的检查；不是一个 25B/15T 组合。后段持有高质量语言/代码的收益会随质量打分方法、语种和重复次数变化，不授通用配方或最优切换点。

### [Inference-Aware Fine-Tuning for Best-of-N](https://arxiv.org/html/2412.15287v1)

v1 §2–5/Figs. 5–7/App. D 把 BoN 视为先独立采样、再按 verifier 排序的复合分布，以代理梯度做 SFT/RL。Gemma 2B/9B 的 MATH 与 MBPP→HumanEval 区分候选池有无正确解（pass@N）和真实验证器选中的正确率：Gemma 2B 的训练中在 MATH，BoN-RL-V 提升使用 verifier 的 BoN，却未明显提 pass@N；优化环境真值的 BoN-RL-S 才在该对照中提高 pass@32。MATH 用从原测试集合划走的 4,500 题辅助训练、剩余 500 测评；另给 9B 的 held-out 实验和高 N／高 temperature 下 verifier 过优化反侧。不能称为每次减时延，部署还要计算所有序列生成、等待与打分代价。

### [MMAudio](https://arxiv.org/html/2412.15322v1)

v1 §3.2–3.5 用 flow matching 在 audio latent 上统一视频/文本条件，文本–音频扩展可用语义配对；跨模态注意力并不足以精确授时，另用同步专家提高帧率视觉特征，对齐 audio latent 帧后用 adaLN 注入。§4.2–4.4 的 VGGSound 对照、仅视频与加入文本数据、移除或替换 sync 条件的对照分开读：语义/声音质量与起音时刻不同，不把对齐得分改写为音频质量总分，也不授长段视频或 OOD 声源保证。

### [MoEtion](https://arxiv.org/html/2412.15411v1)

v1 §§4.1–4.4、§5–6：每步保存公共非专家状态，分别按本地复制和跨节点预算，把上次保存以来路由 token 的累积计数当可能丢失的更新量代理，分层选专家。恢复使用未入选专家历史 checkpoint，而非重造同版专家；对受影响专家暂补容量偿还 token 处理量，不是原语料、优化器与 RNG 的精确重放。内存/跨节点副本均失效仍需 durable fallback。§7.1–7.3/Figs. 4–8 在 Azure 64×A100 80GB，DeepSpeed-MoE/ZeRO-1、WikiText、top-1、batch 16、microbatch 1、长度 2048，与 Gemini/CheckFreq/no-checkpoint 分开比。验证 loss 的对照特指 MoE-GPT-2.9B-16（论文列全稀疏参数为 30.1B）10k 步/四次注入，短暂升高后约 200 步回到无故障轨迹附近；不把该曲线当 bitwise、真实集群灾难恢复或通用 RTO 证书。[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#精确恢复之外有界近似恢复是一项显式选择)已把专家路由量代理放在层级混龄和合成替代权重之间，对照仍保同一步持久快照。

### [HREF](https://arxiv.org/html/2412.15524v1)

v1 §2.1–2.3、§3 Table 2/Fig. 3、§4–5：人的参考回答不由一致性标注员读取，裁判的输出与四个独立偏好标注做留一一致率。人类回答作额外上下文改善较强 LLM judge 的若干题类，但与取 embedding 相似度的用途不同，在弱 judge／若干开放题不稳定。按题类分配的组合协议由这批观察选择，不能把平均一致率当外部行为正确、任意分布稳健或跨 judge 不变；仍需另验对照样本与协议身份。

### [Collaborative Gym](https://arxiv.org/html/2412.15701v1)

v1 §3.2–3.4 区分环境公共状态与人/代理私有观察，异步动作可编辑共享产物、通知或等待，不强制轮次。§4.2、§5 Tables 2–3 和 §6 在旅行、表分析、文献整理中分模拟用户同步工具替身及真人条件，并将是否交付、质量、initiative 与人类控制审计分开。模拟用户不是人的代理真值；真人所见为该研究接口/参与任务，表分析中无主动沟通和未及时接人输入仍会触发干预。只供异步协作基线设计，不由胜率授自主执行权限。

### [Align Anything](https://arxiv.org/html/2412.15838v1)

v1 §2.1–2.3 Table 1、§3.2–3.3、§4 区分模态无关遵循与 modality-specific 维度，再记录自然语言批评解释同一二元偏好的原因；训练消费细粒度反馈不是简单新建排行榜。对照检查特定底模/模态和指定基准下的标注一致性、输出形态及质量，不说明任意输入输出组合均能统一覆盖，也不把较高 judge 分归因单一反馈维度；额外标注和训练都要记账。

### [What Are Step-Level Reward Models Rewarding?](https://arxiv.org/html/2412.15904v1)

v1 “Step-level Reward Modeling”、Table 1 与后续 beam 对照：同为 MCTS 产出的偏好和 Llama-3-8B-Instruct 生成协议，在两类 7B 步奖底模上用完整上下文、数学式序列、单数学步、只重下一步想法分别评分。单数学步不如有历史的数学式，完整和仅数学式近似，而只重想法没有同样改善。它支持这些代理在 GSM8K/MATH 对数学式历史更敏感，不支持删掉生成器的语言思考、声称 SRM 验证了所有逻辑或用这套偏好解释人的思考。

### [CLEAR](https://arxiv.org/html/2412.16112v1)

v1 §2–4 Tables 1–3/App. A、C 不是以核近似改写 softmax：在有限空间半径内保留局部真实 softmax，对文本及图像读取另作联合处理，并让 student 对匹配生成教师的中间/输出信号做蒸馏。FLUX-1.dev 的局部半径与高分辨率下视觉质量/算量有明确交换；跨分辨率部分还用粗到细生成、位置编码调整等配方，§4.3 的同系列及插件测试不是模型间可任意替换。算法成本、分布扩展效果、FLOPs 与端到端时延分开判断。

### [PruneVid](https://arxiv.org/html/2412.16117v1)

v1 §3.2–3.3 先合并时空重复，再按问题有关的注意力挑选视觉 token，将压缩结果交给后续 decode/KV。§4.1–4.5 Tables 1–2 在 PLLaVA、LLaVA-OneVision、ST-LLM 上对照 FastV 等；一方面测 retained tokens 和 FLOPs，另一方面测长视频问答／首 token 和显存，后两者不自动随压缩量同比下降。诊断的架构失配与层选择都限制推广；问题未涉及但未来可能会问的片段，不由单问题测试担保仍可回溯。

### [OREO](https://arxiv.org/html/2412.16145v1)

v1 §3–4 把文本/行动前缀当状态，长序列终奖下为相邻 prefix 写 soft Bellman 一致性残差，同时学习 policy 与显式 value；不用正负偏好对，不等于无需发生过的轨迹、奖励或参考策略。§5 Tables 1–2、Fig. 5 检验 GSM8K/MATH、TextWorld ALFWorld 与不同 credit 粒度，显式 value 也能作为搜索评分器。§7 说明多项消融、迭代和搜索只用 1.5B；分布外的价值估计、一般长程控制及上线成本均不能从这些带终奖的实验认定。

### [HoVLE](https://arxiv.org/html/2412.16158v1)

v1 §3.1–3.3 将独立视觉教师和词 embedding 的目标先蒸入共用模块，再经多模态 next-token 对齐和指令微调；“monolithic”指消费端不常驻独立视觉 backbone，不是没有视觉教师或 patch/输入处理。§4.2–4.4 Tables 1–5 同比较单体与复合 VLM，并用蒸馏深度、是否对齐及文本蒸馏消融说明视觉/语言不是同项能力。约 2B、有限数据和 benchmark 不证明能替代大型同预算的成熟复合系统。

### [HippoRAG v2](https://arxiv.org/html/2405.14831v2)

相对 [v1](https://arxiv.org/html/2405.14831v1)，v2 增 §D 的 20 个标注段落 CaRB intrinsic OpenIE 比较、§F.4 最长与最短各十段，以及不同 OpenIE 模型离线索引开销。抽取端长段的召回与 F1 退步是图检索之前的可观察损失，不能由下游 QA 成绩掩盖；这不是控制长度其他变量后的因果结论，也不把当前图大小外推。机制仍是抽取/链接后图传播，新增只是评估边界。

### [MLE-bench v5](https://arxiv.org/html/2410.07095v5)

相对 [v4](https://arxiv.org/html/2410.07095v4)，新增 App. A.9 Tables 9–10 和 Fig. 9，分别按赛题人工难度、类别、结束年份拆开 any-medal。较新的比赛与较难比赛可能重合，且均复用原有模型、代理 scaffold、资源和参照 leaderboard；它让总体比例不掩盖测试人口变化，不能证明题龄造成能力下降或训练污染。仅采用通用 Agent 评估分层，不延伸到领域科学问题。

### [Scaling up Masked Diffusion Models on Text v2](https://arxiv.org/html/2410.18514v2)

相对 [v1](https://arxiv.org/html/2410.18514v1)，v2 §5/Table 2 加 GSM8K 让约 1.1B MDM 与外部约 7B AR 微调结果出现接近比较，同时改报同规模/同预训练 FLOPs TinyLlama 及更大 GPT-2 的零样本子任务。GSM8K 不是同数据、FLOPs、规模或零样本对照，不能用此点洗掉 §3 IsoFLOP 中研究范围内的训练计算差距；§6 对有 KV-cache 的 AR 采样速度比较亦依赖设定步数与质量目标。新增结果保留为任务异质性，不改两种生成机制的共存边界。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [智谱官方研究](https://www.zhipuai.cn/zh/research)及 [MiniMax 研究](https://www.minimax.io/blog)的同期目录缺失。只能在取得覆盖北京时间 2024-12-23 的旧官方目录回放，或带明确公开日期的非暂停具名作者正文时重开对应源；发布/提交标签不够。
- 用户暂停的腾讯混元整源及不可分材料、指定 OpenReview 单项不访问、不走替代入口，待明确恢复授权。AI for Science 继续暂缓。

窗外线索，不阻塞本窗：DeepMind [Latent Deliberation v1](https://arxiv.org/abs/2412.17747v1)在[北京时间 12-24 官方原榜](https://web.archive.org/web/20241224040341id_/https://arxiv.org/list/cs/new)；目录当地 12-23 不改正文归属，如有更早同核心的作者原始正文再定点纠正。

## 6. 复核

复核者：`root`（非日报作者；Ch35 由非写入者 `day20241224` 独立做写后核验）。

结论：通过

核 17 个首稿和 3 个重要修订均在北京时间 12-23 原榜相应分段；逐项看贡献、证据和结论边界。定点复核 MoEtion 专家状态年龄和恢复费用、MLE-bench 的分层表、HippoRAG 抽取与下游分账和文本扩散补试的比较口径；排除项按工程重复、测量及修订抽查，例如 WebLLM 既有栈、DroidSpeak/FrontierMath 无实质结果变化。实际 Ch35 段落保留精确快照基线，新分支只刻画故障时的受限近似恢复。V3、链接、差异和空白检查通过；保留 §5 原件限制。
