# 2023-09-15 Daily：原件与来源边界

源窗为北京 2023-09-14，UTC `[2023-09-13T16:00:00Z,2023-09-14T16:00:00Z)`。检查时间 2026-12-16 14:40 BJT。只做本报告，不用 Catchup，不访问暂停来源。

## 日期证据

- [同期公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：周二 14:00 EDT 至周三 14:00 提交最早周三 20:00 EDT（北京 09-14 08:00）。以下 DOI 各自为 `arxiv.content/findable`，对应精确 v1 的 `registered` 与此下界均落在北京 09-14；不是把投稿或登记字段称作公告。
- [DataCite 单页重取](https://api.datacite.org/dois?client-id=arxiv.content&query=doi%3A10.48550%2Farxiv.2309.%2A%20AND%20registered%3A%5B2023-09-13T16%3A00%3A00Z%20TO%202023-09-14T15%3A59%3A59Z%5D&fields%5Bdois%5D=doi%2Ctitles%2Cregistered%2Cdates&page%5Bsize%5D=700)：`meta.total=682`、一页实收 682 个唯一 DOI，登记时钟首尾 01:08:36Z/01:24:26Z，消除分段页不稳定造成的缺条疑虑。对这 682 个题名以 language model/LLM、agent、vision-and-language、prompt tuning、compiler optimization、训练扩展及预条件、continual、retrieval、基础模型、文本扩散和 reasoning 等线索筛出 35 条，再以确版原件补查具名项（含 Universal Learners 与 DP 表格模型）。这是发现切片，不是 682 篇证据审阅；不能检出本日修订或替代原始分类榜。
- [Availability](https://archive.org/wayback/available)按 20230914110000 查各路径：`cs/new` 抓取 20230913073221、`cs/recent` 20230913185629、`cs.CL/new` 20230915174838、`cs.LG/new` 20231009053540、`stat.ML/new` 20230903230401，均不是本窗原榜。后两日的列表和现行列表不能证明 09-14 无内容。

| 原始材料 | v1 投稿 UTC | 登记上界 UTC |
| --- | --- | --- |
| [Distributed Shampoo](https://arxiv.org/abs/2309.06497v1) | 09-12 18:11:10 | [09-14 01:09:51](https://api.datacite.org/dois/10.48550/arXiv.2309.06497) |
| [RT-LM](https://arxiv.org/abs/2309.06619v1) | 09-12 22:22:10 | [09-14 01:12:38](https://api.datacite.org/dois/10.48550/arXiv.2309.06619) |
| [Universal Learners](https://arxiv.org/abs/2309.06979v1) | 09-13 14:15:03 | [09-14 01:21:02](https://api.datacite.org/dois/10.48550/arXiv.2309.06979) |
| [SafetyBench](https://arxiv.org/abs/2309.07045v1) | 09-13 15:56:50 | [09-14 01:22:33](https://api.datacite.org/dois/10.48550/arXiv.2309.07045) |
| [Latent Diffusion in Offline RL](https://arxiv.org/abs/2309.06599v1) | 09-12 20:58:21 | [09-14 01:12:11](https://api.datacite.org/dois/10.48550/arXiv.2309.06599) |
| [DP-Forward](https://arxiv.org/abs/2309.06746v1) | 09-13 06:37:53 | [09-14 01:15:35](https://api.datacite.org/dois/10.48550/arXiv.2309.06746) |
| [RAIN](https://arxiv.org/abs/2309.07124v1) | 09-13 17:59:09 | [09-14 01:24:25](https://api.datacite.org/dois/10.48550/arXiv.2309.07124) |
| [Converser](https://arxiv.org/abs/2309.06748v1) | 09-13 06:40:24 | [09-14 01:15:39](https://api.datacite.org/dois/10.48550/arXiv.2309.06748) |
| [SimulMT](https://arxiv.org/abs/2309.06706v1) | 09-13 04:06:47 | [09-14 01:14:39](https://api.datacite.org/dois/10.48550/arXiv.2309.06706) |
| [自动奖励设计](https://arxiv.org/abs/2309.06687v1) | 09-13 02:56:56 | [09-14 01:14:13](https://api.datacite.org/dois/10.48550/arXiv.2309.06687) |
| [Scaled Prompt-Tuning](https://arxiv.org/abs/2309.06759v1) | 09-13 07:12:31 | [09-14 01:15:57](https://api.datacite.org/dois/10.48550/arXiv.2309.06759) |
| [DNNShifter](https://arxiv.org/abs/2309.06973v1) | 09-13 14:05:50 | [09-14 01:20:54](https://api.datacite.org/dois/10.48550/arXiv.2309.06973) |
| [VLSlice](https://arxiv.org/abs/2309.06703v1) | 09-13 04:02:38 | [09-14 01:14:35](https://api.datacite.org/dois/10.48550/arXiv.2309.06703) |
| [Contrast-Consistent Ranking](https://arxiv.org/abs/2309.06991v1) | 09-13 14:36:26 | [09-14 01:21:19](https://api.datacite.org/dois/10.48550/arXiv.2309.06991) |
| [Sight Beyond Text](https://arxiv.org/abs/2309.07120v1) | 09-13 17:57:21 | [09-14 01:24:19](https://api.datacite.org/dois/10.48550/arXiv.2309.07120) |
| [DCTTS](https://arxiv.org/abs/2309.06787v1) | 09-13 08:22:38 | [09-14 01:16:37](https://api.datacite.org/dois/10.48550/arXiv.2309.06787) |
| [Domain-Specific STS](https://arxiv.org/abs/2309.06541v1) | 09-12 19:32:45 | [09-14 01:10:52](https://api.datacite.org/dois/10.48550/arXiv.2309.06541) |

## 具名定点续做

- [Qwen-VL #75 API](https://api.github.com/repos/QwenLM/Qwen-VL/pulls/75)开帖 09-13 09:43:27Z（窗外）、合入 09-14 06:29:26Z（窗内），SHA `a0f9057d3d8c0a47d2916a7eb2f4fa387c3e0bb1`。有效 GitHub [VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-13T16%3A00%3A00Z&until=2023-09-14T16%3A00%3A00Z)和 [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-13T16%3A00%3A00Z&until=2023-09-14T16%3A00%3A00Z)分两条及一条，均无续页，其余两条北京 09-13 的 README 不是本窗技术事件。
- [Google 原博客](https://research.google/blog/on-device-content-distillation-with-graph-neural-networks/)正文：用 Android/Chrome accessibility tree 上的 GNN 标正文节点，非 teacher/student 大模型知识蒸馏。以任务边界排除，不把端侧运行等同 LLM serving。[DeepMind 论文页 9](https://deepmind.google/research/publications/page/9/)明列 09-11 Energy-Based Policies 和 09-19 AlphaMissense，中间无 09-14 项，只限该目录。[Google Research 的 VLSlice](https://research.google/pubs/vlslice-interactive-vision-and-language-slice-discovery/)署 ICCV 2023、无精确公开日，与报告 v1 去重；不是第二条本窗发布，也不填平 Research Publications 历史日档。
- [AGIBench](https://arxiv.org/abs/2309.06495v1)投稿 09-05 13:43:37Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.06495)09-14 01:09:47Z，名义最早 09-06 00:00Z，跨日。[作者仓 main 历史](https://api.github.com/repos/BenchCouncil/AGIBench/commits?sha=main&until=2023-09-14T15%3A59%3A59Z&per_page=100)有 08-24 至 08-31 的提交，但提交时间不证明当时公开，更不为九月 v1 定日；项目站、仓库和目标摘要在所查窗口都未恢复能定日的快照。不进候选，只在该 ID 的同期原榜或明确发布原件到达时重开。
- [SimulMT](https://arxiv.org/abs/2309.06706v1)和[自动奖励设计](https://arxiv.org/abs/2309.06687v1)按实际 v1 方法与比较入日报：前者可比较同底座 SFT 及组合前缀数据但不测服务时延；后者把外部策略表现用于改奖励，评价和奖励函数不是同一评分器，也没有等训练成本对照。
- 三条机构代码替代来自本窗重新查询并核有效 OID：Moonshot `4501715f7ca55f891990701e91a8bc58b37a7656`、ERNIE `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`、ChatGLM2 `cb8e8b43c0951b32614f25c03e1ab593a0603a1c`。对应入口见 [§2](../../15/README.md#2-来源覆盖)，只对仓库当前可见历史下结论。
- [Compiler Optimization](https://arxiv.org/abs/2309.07062v1)正文 §III–V 区分 LLVM 执行建议的 pass 列表与模型直接生成 IR 的诊断，指令数非运行时延。投稿 09-11 22:11:46Z，名义最早 09-13 00:00Z；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.07062)于 09-14 01:22:57Z 登记。[09-14 12:01:06Z 同期摘要](https://web.archive.org/web/20230914120106id_/https://arxiv.org/abs/2309.07062)实际读到同题名及 `og:url` 的 v1；`citation_online_date` 与页上投稿都标 09-11，不能用作首次公告。两项只证截至 09-14 已公开，不能排除 09-13；只等同期分类行或作者具名首发原件。
- HF 本窗另查 Qwen-7B/7B-Chat/VL-Chat/VL-Chat-Int4 可见 30/36/50/25 条，无窗内修订；Seed 按 `x-tt-locale: US` 查 type 1 得 11 条、无续页、无 09-14 标日，US/CN type 2 均空。

## 来源停止与代表排除

- **arXiv 档案。** [09-15 的 cs/recent](https://web.archive.org/web/20230915174903id_/https://arxiv.org/list/cs/recent)实际只渲染周五 1–25 行，导航指向周四 `skip=385`、周三 `skip=692`；差值 307 是导航跨度，不代表独立 v1 或筛完的行。对应分页 CDX 没有行，`cs/recent*` 仅两张不带查询串的近邻快照；`cs.LG/recent*`、`cs/pastweek*`、`export` 的 `cs/new`、`cs.AI/new`、`stat.ML/new` 在 09-13 至 15 的定点 CDX 未补到目标页。[09-15 cs.CL/new](https://web.archive.org/web/20230915174838id_/https://arxiv.org/list/cs.CL/new)的三部分均是周五，`cs.CL/recent*` 只取到同一周五的不带查询串快照；现行 [2023-09 月列表](https://arxiv.org/list/cs/2023-09)按 arXiv ID 排列，不给同期逐日 new/cross/replace 分类。只在出现实际周四全页/分页、分类邮件或等效的同期原始条目时重开相应分类；这些受阻分支不支撑「无修订」或「无遗漏」。
- **两个补查的日期边界。** [HPC kernels v1](https://arxiv.org/abs/2309.07103v1)投稿 09-12 01:19:54Z、[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.07103)09-14 01:23:54Z；ORNL 的[同题机构条目](https://www.ornl.gov/publication/comparing-llama-2-and-gpt-3-llms-hpc-kernels-generation)只标月。[合成句表示 v1](https://arxiv.org/abs/2309.06453v1)投稿 09-12 08:16:58Z、[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.06453)09-14 01:08:49Z；作者题录及 AAAI 后续版本不证明 v1 首日。两项名义最早均为 09-13 00:00Z，定点摘要 CDX 未找回同窗原件；只在同期分类原行或明确记载首发的作者原件到达时重开，不跨日搬订。
- **题名筛查的代表排除。** [GPT-Efficio v1](https://arxiv.org/html/2309.06589v1) §§3–4 包含已有的嵌入因式分解/跨层共享，比较不能隔离共享的质量和成本贡献；[PILOT v1](https://arxiv.org/html/2309.07117v1) §§2–5 是冻结/预训练骨干下已有 class-incremental 方法的统一实现和对比，不识别新增的更新机制。[DP Table Transformers v1](https://arxiv.org/html/2309.06526v1#S4)是现成 DP-SGD 与 PEFT 的双阶段小型表格验证；Table 2 允许比较同一组分阶段 epsilon 下的准确率，不提供跨数据同人的确认或用户级整体会计，也没有新隐私机制，故不把它与 DP-Forward 重作部署建议。这些排除不是原榜覆盖。
- **Anthropic。** [官方 News 历史条目](https://www.anthropic.com/news?subjects=alignment)在 09-07 Claude Pro 与 09-19 RSP/LTBT 间明确列 [09-14 BCG 合作](https://www.anthropic.com/news/anthropic-bcg)。正文是现有 Claude 2 的接入、咨询与采用，不发表新的对齐机制、接口合同或独立评估，排除；Research 的历史抓取只到 09-13 邻项，不由公告替代 Research 日档。出现 09-14 的 Research 原始目录或具体作者发布即定点重开。

- **独立终审补正。** [09-15 综合索引](https://web.archive.org/web/20230915233250id_/https://www.anthropic.com/index)的当窗条目仍只有上述 BCG；[09-25 Research](https://web.archive.org/web/20230925092857/https://www.anthropic.com/research)最新为 08-08。现有目录切片已查，取代上一条的旧 Research 停点，不外推所有外部发布渠道。PILOT 的排除理由落到 [v1 表 2](https://arxiv.org/html/2309.07117v1#S5)：传统方法与提示法的 exemplar 预算不同，不能隔离更新方法本身。
- **Meta。** [同期归档的出版条目](https://web.archive.org/web/20230914052532id_/https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/)是 Code Llama；按页面自身及[官方发布](https://ai.meta.com/blog/code-llama-large-language-model-coding/)的 08-24 排除，不能把抓取日记成首发。Compiler 的 Meta 家族仍走上面的确版定日；缺完整 FAIR 本窗目录或有时间证据的原件。
- **机构弱档。** 09-13 至 15 CDX 核到 DeepSeek 根页、/en、Moonshot 技术站的候选路径、MiniMax 英文/中文博客、智谱 Research 和 ERNIE 博客均无目标 200 快照。[Coder 作者仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)和 [LLM 作者仓](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM)的 GitHub 创建时间分别是 10-20、11-29，均在窗外，创建不等于发布。已有代码分支、HF、Seed 的结果按对应行保留，不据空目录、空提交组或新站反推历史无发布。重开分别需要当期官网目录、作者制品有效分支的本窗发布日期或有明确时间的原件；仅重开能补证的来源。
