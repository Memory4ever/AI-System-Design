# 2024-12-25 Daily｜来源、日期与准入依据

执行：2026-12-02，北京时间 22:55；唯一窗口为北京时间 2024-12-24。每日来源、缺口和按需触发状态见[正文 §2](../../25/README.md#2-来源覆盖)；不复用旧 Weekly，不打开每周发现组。用户暂停的整源及不可分材料和指定 OpenReview 项均不查，不寻替代；AI for Science 领域应用按 ROADMAP 排除。

## 原榜、查询和停止位置

[arXiv CS 2024-12-24 原榜回放](https://web.archive.org/web/20241224040341id_/https://arxiv.org/list/cs/new)原题头 `Tuesday, 24 December 2024`，显示 803 New、85 Cross、466 Replacement，在同一页已到各段尾；这是三段原始列表行计数，非独立论文数、摘要数或候选数。按[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，美国东部 12-23 晚的发布落北京 12-24，回放取材时间 `20241224040341` 只证当时可见，不当作实际公告时间。不用提交日跨窗补录或重新建立 catchup 队列。

限定原榜可见分类交叉标签（CL/LG/AI、DC/AR/PL/OS/PF、CV/RO、IR/MA）：

- 模型／训练：`foundation model|Transformer|language model|MoE|linear attention|checkpoint|sparse autoencoder|RLHF|SFT|training dynamics|scaling`；再看区分参数、数据顺序和训练阶段的标题。
- 推理／系统：`KV cache|eviction|speculative|GPU|kernel|model serving|memory|distributed|scheduler|long context|parallel context|reasoning compute`；追加预取、试算、批次、节点、功率和碎片的标题浏览。硬件、编译、通信或集群只在能改变当前系统约束时深查。
- 多模态／Agent：`multimodal|world simulator|video generation|action|VLA|tool|agent|retrieval|embedding|many-shot|in-context learning`；补看视频多事件、跨模态检索和逐样本编排。一般领域模型、通用扩散求解器、纯视觉检测、科学应用和非本主线安全路径不建待办。

查询词只召回线索，不做准入阈值。标题语义清楚的范围排除停止于标题，相关或含糊项读完整摘要；重复分类用 arXiv 主 ID 归并。读到各主题在同一完整原榜中的尾行，候选和具体校验信号再打开精确版正文。本账不把跨分类和修订条目另算首次公开，不主张全部主题字词变体、全部学科或全部条目零遗漏。

| 本窗入选事件 | 原榜 New 行 | 核查锚点 |
| --- | --- | --- |
| HashEvict、StoryEval、Inference Scaling vs Reasoning、Symphony | 18、35、73、147 | `2412.16187v1`、`2412.16211v1`、`2412.16260v1`、`2412.16434v1`；DeepMind 项之外的这批临界日期依原榜，并定点检查作者／精确版的修订或纠错信号。 |
| Parallel Context Encoding、GME、CaP、Revisiting ICL、TOA | 215、369、375、408、471 | `2412.16545v1`、`2412.16855v1`、`2412.16871v1`、`2412.16926v1`、`2412.17061v1`。 |
| PWR/FGD、SAE-Track、YuLan-Mini、Latent Deliberation、ToST | 665、728、776、778、801 | `2412.17484v1`、`2412.17626v1`、`2412.17743v1`、`2412.17747v1`、`2412.17810v1`。 |

重要修订：[MemServe v3](https://arxiv.org/html/2406.17565v3)见同榜 Replacement [1048]。对照 [v2 §5.3](https://arxiv.org/html/2406.17565v2#S5.SS3) 与 v3 §5.3.1–2，旧稿已有局部 cache 成本，v3 新增全局路由的实际代价式、差量搬运决策和算子级校准对照；不是改名或版式变更。技术结论只采用本窗 v3 的相应正文与 Fig. 14，不重算分数。

日期易混点：

- [Deliberation in Latent Space 原作者机构目录](https://deepmind.google/research/publications/141788/)标 `December 23, 2024`，但是 `Venue` 为 arXiv、同页正文入口指向同一论文；没有 12-23 北京自然日已独立托管的同核心全文。arXiv v1 提交字段 `2024-12-23T18:02:25Z` 本身已是北京 12-24，且原榜 [778] 点到精确 v1。不能单凭目录 `12-23` 挪窗，也不追无具体线索的假想更早版本。
- [HashEvict v1](https://arxiv.org/abs/2412.16187v1)的 `2024-12-13T06:00:27Z` 是提交；直接公告 [18] 是更贴近首公开的证据，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2412.16187)的 `state=findable`、`registered=2024-12-24T03:44:26.000Z` 与原榜相容。v2 提交 `2024-12-24T13:04:45Z` 在该榜回放之后，见下一天 Replacements；不拿 v2 或 2025 v3 为本窗性能背书。本窗 v1 §1 的持久 KV 二次存储表述有明确数学反例，已在正文按 Ch19 shape 深复核，不当正确机制。Symphony Fig. 17 的 3.1 ms 与原百分比不兼容，原时值仍可复算，不引用原百分比。
- [Deliberative Alignment 作者发布](https://openai.com/index/deliberative-alignment/)的 RSS `Fri, 20 Dec 2024 10:00:00 GMT` 落北京 12-20，已有[对应日报](../../21/README.md#3-候选与判断)。此次原榜的同核心 `2412.16339v1`（[99]）不重复计。Anthropic 的[作者研究发布](https://www.anthropic.com/research/alignment-faking)和链接论文同核心在 12-18 的作者公开链，后入 arXiv 的版本不构成新机制首发；[历史日报定位](../../19/README.md#3-候选与判断)。
- [YuLan-Mini 官方 repo](https://github.com/RUC-GSAI/YuLan-Mini)明确标权重及其预训练资源 `2024.12.23`；不把该资源里版本名称、仓库创建或当前向 arXiv 的引用当作 12-23 已公开完整方法与消融。这里收原榜 [776] 的精确论文，不将权重发布重复列入。
- [CogAgent 作者公告](https://www.zhipuai.cn/zh/news/76)为 12-30；[作者权重提交记录](https://huggingface.co/api/models/zai-org/cogagent-9b-20241220/commits/main?limit=40)可定位 12-24 `publish` 和 12-25 后续更新，但不是历史访问日志，现有作者文件不能把较早提交证明为当时公共可下载。官方 Research／发布接口无对应历史切片，精确恢复条件置正文 §5。

## 代表性排除与修订

| 来源与材料 | 所核范围 | 不进本窗候选的具体原因 |
| --- | --- | --- |
| arXiv [InfoTech Assistant](https://arxiv.org/abs/2412.16412v1) [135] | 完整题摘 | 将常规 RAG、Llama 和界面接到单一桥梁资料门户；领域准确率没有隔离新的检索、调度或交互机制。 |
| arXiv [Agents Are Not Enough](https://arxiv.org/abs/2412.16241v1) [57] | 完整题摘 | 历史视角和 Agents／Sims／Assistants 设想有启发，但没有给出或检验改变跨组件控制权判断的运行机制。 |
| arXiv [Generative Diffusion Modeling: A Practical Handbook](https://arxiv.org/abs/2412.17162v1) [518] | 完整题摘 | 整理 notation 与 paper-to-code 的上手路径，不新增扩散、流或一致性模型的关键边界或实验反证。 |
| arXiv [OpenRFT](https://arxiv.org/abs/2412.16849v1) [367] | 完整题摘 | 本版是既有扩增、合成与 ICL 配方在专域任务的可行性说明；没有与通用 RFT 约束对应的独立机制／对照，不按“小数据”标签准入。 |
| arXiv [FLARE](https://arxiv.org/abs/2412.17288v1) [575] | 完整题摘 | 具身任务上的视觉线索接到少样本规划与修正；摘要证据仅给整体任务改善，未明确新执行状态契约或失效边界。 |
| arXiv [RoboVLMs v2](https://arxiv.org/abs/2412.14058v2) [1262] | comment、同核心题摘、当前新增限制和[已审 v1](../../20/README.md#3-候选与判断) | 背骨／动作头／跨本体主对照已在 v1；v2 的新增限制和未来工作不提供新对照或推翻原局部结论，保持机器人数据和设置限制，不重复评分。 |
| arXiv [Sloth v2](https://arxiv.org/abs/2412.06540v2) [1213] | 精确版 HTML 在去掉版本链接后比较 | 可见差异集中在作者说明，跨任务低维拟合与主要对照不改变（[v1 既有日报](../../11/README.md#3-候选与判断)）；不因版本号重复纳入。 |

## 同期来源切片的可复查边界

OpenAI／Qwen 用 RSS 的带时区字段跨窗定位；Qwen `Wed, 25 Dec 2024 00:00:03 +0800` 是 QVQ 窗外。Google 的同核心档和 12 月博客仅核项目主题。Meta 的历史分页可见范围和研究搜索的实际局限见正文；不把现代目录搜索作历史穷尽。Anthropic 仅用可访问作者正文及两侧新闻目录。Seed `x-tt-locale: US`、`publish_year=2024`、`count=20`、`page_token=0` 降序接口的 `article_type=1/2` 页首分别早至 12-19／12-12，因此不再翻找更早页。Kimi 平台和百度更新档按实际前后日期夹查。MiniMax/Z.ai 的历史档不完整；组织的零新建仓切片不代替发布目录，StoryEval 中的闭源对照也不填补 MiniMax 的一手发布历史。
