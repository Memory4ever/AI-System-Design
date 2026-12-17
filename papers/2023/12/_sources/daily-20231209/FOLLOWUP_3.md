# 2023-12-09 Daily：第三轮筛选与修订信号

仅 2023-12-08 BJT。同 [Fri 8 Dec 原榜](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new) 与 [近右界原榜](https://web.archive.org/web/20231208155841id_/https://arxiv.org/list/cs/new)；读取 #425–636 的实际替换栏标题和 comments，按项目范围、纠错和发表前后证据信号收窄。前两批另见 [FOLLOWUP.md](FOLLOWUP.md)，不重新判或代独核。

## New 栏三个待歧义项

| 原榜/UTC 登记时间 | 作者拟判与边界 |
| --- | --- |
| #101 [FoMo Rewards v1](https://arxiv.org/abs/2312.03881v1), [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2312.03881) `02:34:31Z` | **暂不拟收，送代表排除。** 冻结视觉/语言模型对描述与已观测轨迹打分，可支持有限开环 reward proxy。题摘只证明给定轨迹有排序信号，未证明闭环优化会改进策略或避免利用代理；本批不把单纯可行性提升成 RL 设计结论。若非作者从摘要和同期版识别可转移的测量反例，再定点复核。 |
| #127 [PECANN v1](https://arxiv.org/abs/2312.03940v1), [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2312.03940) `02:36:02Z` | **拟 6。** 谓词约束下的图 ANN 候选翻倍，仍要找到满足谓词的近邻；候选数和分工改变拥塞/尾部，不能把相对串行密度聚类的倍率当在线向量检索收益。可供 Ch76 核候选过滤与并行成本的交界，先查选择性、最坏情况回退、近似对聚类质量的影响。 |
| #356 [LLM for HPO v1](https://arxiv.org/abs/2312.04528v1), [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2312.04528) `02:50:28Z` | **拟 6，限小试验预算。** 通用搜索器消耗的是候选试验预算，不只有生成 token；用历史验证结果选择下一配置，且代码候选与定长参数空间不是同一对照。先同旧 OPRO 问题/目标分开，核同预算随机/贝叶斯控制与只使用已有评估的可比性，不展开任意代码执行。 |

三个 DOI 均直取 HTTP 200，`arxiv.content` / `findable`；登记支持本窗 New 公告，不作全球首公开。#101 和 #356 已定位同题 [FoMo workshop 正文](https://openreview.net/pdf?id=nQp1FURyua#page=1)、[HPO workshop 正文](https://openreview.net/pdf?id=FUdZ6HEOre#page=1)，当前索引可见首页且直开的 forum 走挑战，两条精确 ID 各试 API v1/v2 均 HTTP 403。只证同家族，不以 workshop 会期或索引发布时间倒推。若有早于本窗的 `pdate`、公开快照或同期作者正文，才重新判断确切正文归属及差额。

## Replacements 第二组定点父子版

以下均从榜位和 arXiv 版本记录对号；正文实取得 PDF magic，有差额不自动变新候选或重打总分。

| 榜位 / 精确稿 | 拟处置 |
| --- | --- |
| #439 [6G 论文 v5](https://arxiv.org/abs/2205.09944v5) 与 #479 [目标检测 v2](https://arxiv.org/abs/2302.11196v2) | 原榜 comments 和精确记录均有撤回。后者明确分析错误；两者不采用、不评分、不进入 Books，不是访问缺档。 |
| #466 MAUVE [v1](https://arxiv.org/pdf/2212.14578v1)→[v2](https://arxiv.org/pdf/2212.14578v2) | **拟重要修订。** 78→93 页。§7.7.2 补图像架构/规模代理对照；§7.8/Fig.21 对文本和图像的 frontier integral 估计分别固定支持集 `k` 扫样本数 `n`、固定 `n` 扫 `k`。图像小样本时分布相关的 oracle 界较贴近 Monte Carlo 估计，大样本分布无关界反而较贴斜率；另两子图均不贴，界成立不等实际斜率预测。不能当通用样本数处方、或把分布指标和估计噪声混写。 |
| #469 Fine-tuning stability [v1](https://arxiv.org/pdf/2301.09820v1)→[v2](https://arxiv.org/pdf/2301.09820v2) | v2 App. A.7 补训练后参数到原模型的距离、Taylor 近似检查，既有主理论已用受限局部模型。保为前提证据，不把这段推广成所有微调/实测曲率或新优化器，暂不单列重要修订。 |
| #500 AMPLIFY [v2](https://arxiv.org/pdf/2305.11426v2)→[v3](https://arxiv.org/pdf/2305.11426v3) | **拟重要修订。** 复读主 Table 1–4，模型列、主对照和总体结果仍同；不是新 GPT-4 结果。v3 App. B/C 新增例数/候选池和代理模型对照；C 的 Table 9 在 GSM8K 给 AO / CoT / AMPLIFY(gpt2-small) 22.7/43.5/27.4%，说明该归因代理有些任务不及 CoT，不能从原七任务均值泛化。Table 8 的换更大代理亦有 Coin Flip OOD 59.6<CoT 61.0；不把 proxy 摘要叫忠实解释或因果发现。 |
| #523 Low-rank Transformer [v1](https://arxiv.org/pdf/2307.14023v1)→[v2](https://arxiv.org/pdf/2307.14023v2) | **拟重要修订。** rank-1 contextual mapping 与通用逼近命题 v1 已有；v2 新增 §5 小实验，实际标准 softmax 与构造 proof 的条件须分开。只能报告对应受控模型的记忆/拟合表现，不能以此说单层低秩可等效任意 LLM。 |
| #528 Grounded VSR [v1](https://arxiv.org/pdf/2308.09778v1)→[v2](https://arxiv.org/pdf/2308.09778v2) | **拟重要修订。** 重现 LXMERT 的新增 Table 1 对照仅训分类头 vs 端到端，VSR zero-shot/random 分列 54.0/60.0 对 65.6/74.1；zero-shot 是概念拆分，不是模型没被微调，不能推普遍空间 grounding。 |
| #530 Co-Tuning [v1](https://arxiv.org/pdf/2309.00269v1)→[v2](https://arxiv.org/pdf/2309.00269v2)；#538 Sudden Drops [v3](https://arxiv.org/pdf/2309.07311v3)→[v4](https://arxiv.org/pdf/2309.07311v4) | 前者主要加云使用背景/引用，未见重新计价或新算法；后者重排 complexity/phase 图文，长程句法迹象和分任务处理在两版都有；不把新排版当新阈值定义或更强因果。 |
| #551 Auto-J [v1](https://arxiv.org/pdf/2310.05470v1)→[v2](https://export.arxiv.org/pdf/2310.05470v2) | **纠正数值，送独核。** 不是只改拼字：Table 1 `AUTO-J` overall 54.8→55.0，Code 列 59.2→47.5；GPT-4 overall 61.9→62.3；这是偏好 agreement、不是准确率，不能以改后表宣称模型训练或协议改变。后续引用只用 v2 更正具体列，不重评分。 |
| #552 VQA ensemble [v1](https://arxiv.org/pdf/2310.06641v1)→[v2](https://arxiv.org/pdf/2310.06641v2) | **拟重要修订。** v2 额外比较对序列概率做长度归一，Table 5 中三模型未重校准 ECE 都变差（如 PaLI 0.081→0.121）；实验是校准/组合基线，不保证长度校正跨分布坏或好。 |
| #561 SILC [v1](https://arxiv.org/pdf/2310.13355v1)→[v2](https://arxiv.org/pdf/2310.13355v2) | **拟重要修订。** v2 §4.5/Table 4 实加 OWLv2 开放词汇检测，另有 LiT-Decoder 多任务读出。OWL 配方用 WebLI pseudo boxes，COCO/LVIS zero-shot 不是整个系统没用检测信号；不同读出不能当统一模型质量。 |
| #563 Acoustic BPE [v2](https://arxiv.org/pdf/2310.14580v2)→[v3](https://arxiv.org/pdf/2310.14580v3)；#579 RNN 稀疏 [v1](https://arxiv.org/pdf/2311.07625v1)→[v2](https://arxiv.org/pdf/2311.07625v2)；#613 模型排名 [v1](https://arxiv.org/pdf/2312.01619v1)→[v2](https://arxiv.org/pdf/2312.01619v2)；#636 PROMISE [v1](https://arxiv.org/pdf/2312.03699v1)→[v2](https://arxiv.org/pdf/2312.03699v2) | 比的是准确修订而非当下最新版本。Acoustic BPE 只见断词；RNN 增引用/相关 FPGA 说明，未加实测；#613 实含排版重排/表述，核心表不变；PROMISE 局部用语和断词，不证状态模型改动。 |
| #606 Watermarks [v1](https://arxiv.org/pdf/2312.00273v1)→[v2](https://arxiv.org/pdf/2312.00273v2) | 两版主体评价职责同；v2 重新组织控制条件与例子。只留可告知验证方的误报/文本质量/统计分母边界，不提规避方法或阈值操作。现有证据不支持更广验证或重新准入。 |
| #631 Holmes [v1](https://arxiv.org/pdf/2312.03549v1)→[v2](https://arxiv.org/pdf/2312.03549v2) | **独立核后不重计。** [v1 Fig.3 与 v2 Fig.5 的两份实际版面](../daily-20231208/EVIDENCE_REVIEW_FINAL_EIGHT.md#holmes-跨日版本去重)都包含 4/8 节点、参数组 1–4 的 grads reduce-scatter；系列、柱高趋势及误差线可见相同，原先拟「新增计时」的依据撤回。v2 Fig.4 加同类 NIC 的 DP 建组示意，v1 §3.2 早已有机制和 NCCL/Megatron 修改文字。仅图版重排与已有机制说明，没找到足以重计的独立差额，保 12-08 v1。 |

作者停点：第三轮 New 准入、已列重要修订和撤回边界请非作者复核。替换栏其余范围外、仅会稿/页数或无相关信号条目不逐篇深化；后续只对未明确的新测量/纠错补证。未出准入的内容不写 §3 评分，不进入 Books。

## 作者制品恢复：Qwen-Audio-Chat

- [作者主支 API](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)本次实取七条，窗内两个确切对象：[373d137](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/373d137e440655a9a5d7c593d7babf62f7c22c75.diff) `2023-12-08T02:51:34Z` 与 [a52fffad](https://huggingface.co/Qwen/Qwen-Audio-Chat/commit/a52fffad1964a463791eb6a10d354b6de31a069d.diff) `02:52:30Z`，均 BJT 12-08 上午，作为同一制品变更判断，不重复旧 Qwen-Audio 方法或首次权重。
- **拟准入：版本相容性。** 首补丁真正改 `config.json`、`tokenization_qwen.py` 及加载代码：`audio_start_id` 由 155164 改 155163，特符号表/解析改动，不再把图像符号与音频符号一同允许；配置字段另有上下文容量值 `8192→2048`、FlashAttention `true→auto`。这不是通用 token 分配或真实可用窗口实验。第二提交只删旧 `configuration.json` 和 `pytorch_model.bin.index.json`；[前树](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/tree/373d137e440655a9a5d7c593d7babf62f7c22c75)与[后树](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/tree/a52fffad1964a463791eb6a10d354b6de31a069d)均有九个同名同尺寸 safetensors 和其索引，没有上传权重变更的对应补丁。只拟核 tokenizer/config/加载入口一致性；不执行模型，不认证权重或兼容、性能及有效长上下文。先送独立准入，再复核 token 表与配置一致性的窄命题，不作 Books 或站外发布时间判断。
- [72B-Chat 作者主支 API](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)现有 12 条，12-07 03:10:18Z 的已知补丁落前一 BJT 窗，不入本日。DeepSeek 的 [67B-Chat](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-chat/commits/main) / [Coder 33B Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-instruct/commits/main)现各实返 7/27 条、均无本窗提交；Coder 邻近变更 12-10T11:00:31Z 在窗外。这些是指定作者制品主支的范围，不替博客、研究目录或其它模型。
