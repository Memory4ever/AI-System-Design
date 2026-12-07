# 2024-02-13 Daily：来源与筛选

窗口：北京时间 2024-02-12（UTC 02-11 16:00 至 02-12 16:00 前）。执行于 2026-12-03 +08:00。首批校准材料而非最终候选或验收。

## arXiv 官榜

[当窗全 CS 初始回放](https://web.archive.org/web/20240212050047id_/https://arxiv.org/list/cs/new)，CDX `3TSMLIU74QP76TNHGL3KZJVIT42L3QMO`，HTTP 200，解压 1,102,383 bytes，SHA-256 `709be1dcb3080a175cdc424e55525694a66518e689dac761ac6f1d4b3b023881`。H1 Computer Science；三个 h3 为 Mon, 12 Feb 24；页首尾 1–559；解析 New 321（#1–321）、Cross 45（#322–366）、Replace 193（#367–559）。用注册表 12 分类交集与模型、训练、长上下文、KV、生成、Agent、检索、推理 kernel 等词群初筛；不扩大到整榜审阅，无 Catchup，暂停混元不访问。

| 身份（榜号） | 初筛 | 具体理由 |
| --- | --- | --- |
| [Learn to be Efficient](https://arxiv.org/abs/2402.06126v1) #109 | 拟入选深入 | 天然激活稀疏可被 kernel 消费，但 mask 分布不一定对执行友好；训练额外形成结构激活稀疏并含软激活模型。核生成质量、预测/执行开销、FLOPs 与端到端时延的不同口径。 |
| [RoCo KV eviction](https://arxiv.org/abs/2402.06262v1) #169 | 拟入选深入 | 保留预算不独自决定质量，淘汰时需要区分重要度统计与候选淘汰范围；原文引入时间注意力和稳定性去约束误删。核 prefill／decode 是否各自有支持，而非搬用另一阶段结论。 |
| [V-STaR](https://arxiv.org/abs/2402.06457v1) #250 | 拟入选 | 自训练仅收成功样本会抛弃生成的反例；用对错样本训练 verifier 并在推理选候选，需核 verifier 判断、采样数和 reasoner 迭代是否分离，计入候选开销。 |
| [Calibrating Long-form Generations](https://arxiv.org/abs/2402.06544v1) #285 | 拟入选深入 | 长答正确性可分级；用分布而非整答真／假匹配置信度，对指标随人口、部分正确评分与 verifier／API 预算的取舍作具体检验。 |
| [Large Language Models: A Survey](https://arxiv.org/abs/2402.06196v1) #145 | 代表排除 | 完整榜摘要为模型、训练、数据和评测整理；未给能修正现有系统解释的新原始对照。 |
| [LLaVA-Docent](https://arxiv.org/abs/2402.06264v1) #171 | 代表排除 | 完整榜摘要是艺术教育领域数据与适配，六位研究者的局部评审不建立基础模型机制或更广的任务失效条件。 |

Replace #463 Sorted LLaMA 与 #521 SliceGPT 尚待精确版本检查；不因标题相关或换版重新评估整篇。潜在安全信号只审防御、汇总范围，不记录双用操作。

## 机构定点日期信号

[DeepMind PIVOT 目录](https://deepmind.google/research/publications/72495/)标 02-12，但 [arXiv 精确记录](https://arxiv.org/abs/2402.07872v1)显示 v1 UTC 02-12 18:33:47 提交（北京 02-13，纽约周一截止前，名义最早北京时间 02-13 09:00），02-12 当窗榜不见 ID。要列本窗必须有可复核的作者网页或正文早发；目录自身不足以证全文。OpenAI [Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 02-13 Memory 不据公司使用的日期口径提前。用英中日期和模型主题限定固定域名查找；其余机构的实际历史切片尚待核。

## 实际触发：llama.cpp

[官方主线记录](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-11&until=2024-02-13)按 UTC 02-11 16:00 和 02-12 16:00 切分，前沿从上窗 Nix 锁文件后开始；先核两项具体接口。

- [BERT embedding #5423](https://github.com/ggml-org/llama.cpp/pull/5423#event-11767492567)合入 `2024-02-11T16:21:38Z`，北京时间 02-12。[精确补丁](https://github.com/ggml-org/llama.cpp/commit/2891c8aa9af17f4ff636ff3868bc34ff72b56e25.patch)把模型种类、GGUF `attention.causal` flag、runtime loader 与 graph routing 同时接通。不表示在 decoder LM 上关 causal flag 就变成双向编码器；也不认证所有 pooling/tokenizer、跨模型权重或任务质量。具体格式及可执行边界列深入候选，同家族后续核实。
- [CUDA 量化 mat-vec #5434](https://github.com/ggml-org/llama.cpp/pull/5434)同窗的主线记录 UTC 02-11 18:08:39，[精确补丁](https://github.com/ggml-org/llama.cpp/commit/3bdc4cd0f595a6096cca4a64aa75ffa8a3503465.patch)按右侧列数实例化多个 warp/tile 与归约布局，并按是否有 DP4A 与 dtype 派发 dequant、MMVQ、MMQ 或 cuBLAS。需对照 PR 的合入事实与作者基准的配置，未宣告所有量化核或端到端提速。

恢复点：先给非作者核首批，再核精确原文、余主题、日期冲突与相关按需变更。没有实盘运行或共享 Books 写入。

## 续跑：共享原榜和 PIVOT 正文

本地 `/private/tmp/asd240102-boards/20240212-20240212020022.html` 的 SHA-256 实测与上方 05:00:47Z 捕获相同。页首与末尾均为 1–559，三个标题都是 Mon 02-12；New/Cross/Replacements 分别 321/45/193。复算榜号 #109、#169、#250、#285 的精确 ID 及 #463、#521 的 replaced 标记。不把 559 条作候选分母。

PIVOT 有新的具名一手证据，不再只是 DeepMind 目录。作者站 [Git 历史](https://github.com/pivot-prompt/pivot-prompt.github.io/commits/main/) 的 `049786d`（UTC 02-11 21:51:27）有题名、作者、完整摘要和机制图文，但相应提交未附论文 PDF；更早 `c1bb814` 属窗外并无该标题。[`e7cb1d2` 的 index](https://raw.githubusercontent.com/pivot-prompt/pivot-prompt.github.io/e7cb1d28cce9cf0a4917dd42a29f7692d25d65fd/index.html)链接同一提交的[完整 PDF](https://raw.githubusercontent.com/pivot-prompt/pivot-prompt.github.io/e7cb1d28cce9cf0a4917dd42a29f7692d25d65fd/assets/pivot.pdf)（HTTP 200，10,853,991 bytes，27 页，SHA-256 `3278c28a078b80178abec6c27a5fefdfc933b2ca3620055b297cca7449fbe338`）。PDF 内部 `CreationDate=20240212050624Z` 只用于身份，非发布时间。

[GitHub Pages 公开部署 API](https://api.github.com/repos/pivot-prompt/pivot-prompt.github.io/deployments?environment=github-pages&per_page=30) 的首次结果含 `049786d` 部署创建 UTC 02-11 21:52:41、`e7cb1d2` 部署创建 02-12 05:54:03，均落在北京时间 02-12；复取时公共 API 限流，未见对应 deploy 的成功状态。作者站部署提交、真实 PDF 与 DeepMind 日期一起显著加强当窗信号，但不能将部署创建直接改写成成功公开。定点核同 SHA 的 Pages deployment status 或该日公开站/PDF 快照；保留 arXiv 时间为独立事件：[DataCite 登记](https://api.datacite.org/dois/10.48550/arxiv.2402.07872) `arxiv.content/findable`、registered UTC 02-13 03:38:39，和档案日程把该 arXiv 公告限定北京 02-13。未移动既有候选。

精确项目 PDF §3：在同一观测图上标注一组离散动作候选，让 VLM 做视觉选择，重采样收窄提议集；其输出仍需几何映射和下层执行，不能把 VLM 排名当安全或全局最优证明。§4.2 T1 中移动导航有相反结果（例如 bench 的 3 parallel 从 75% 到 50%，而 darker room 从 75% 到 100%）；T2 多次调用也不能在所有操作都提高 reach。§4.6 中深度标记未使受测 VLM 可靠区分深度；模型/标记、串行轮数与并行调用都支付预算。范围仅受测 VLM 和有限试验。若日期恢复，按 `MULTIMODAL-EMBODIED-VLA` 优先比较“外部任务候选由 VLM 在视觉标注上排序”的替代路径与低层控制边界。

## 续跑：首批精确版本证据

以下为作者取证，非独立准入或 Books 写前收据。评分为待校准判断。

| 精确版本与提议分 | 可支持的机制、对照和反侧 | Books 比较与下一步 |
| --- | --- | --- |
| [LTE v1](https://arxiv.org/html/2402.06126v1) 2+2+2=6，具体跨训练—执行边界需要深入 | §4.2/Alg.1：32-neuron FFN group，先软 sigmoid 加权且计算所有 group，用效率/阈值可分开销促分离；再冻结 router、硬阈值选组并微调主干。§5.2/T1，LLaMA-7B 的 XSum/E2E/WikiText-103，在 ROUGE-L 最多降 0.05/PPL 最多升 0.5 前提下，12.06 GFLOPs/token 对 5.38/4.65/6.59，含路由 FLOPs；KLA 是无成本 oracle，MoEfication 有不同 ReLU/训练条件。Fig.7 随机 router 对照使用 fixed top-k 而非同阈值，不能隔离所有因果；Fig.6 的分层稀疏变化也不是通用策略。不把 FLOPs 当 kernel/端到端速度，真实打包、负载、精度、硬件和服务延迟没有相应测量。 | `MODEL-MOE` 的 DS-MoE 段落已区分软训练、硬部署和可变 k 的负载；LTE 的 dense FFN 改组/冻结后硬适配与其非同一，尚须和 `MODEL-FFN` 的现文核唯一 owner、是否需采新历史分支；不写共享文件。 |
| [RoCo v1](https://arxiv.org/html/2402.06262v1) 2+2+3=7 | §4.3 先用已观察均值消除累加随驻留变长的偏置，再将波动最大的 top-r 从淘汰域排除；对其余按最小均值淘汰，统计项是每 head/token 的 sum、sum-square、count，方差是代理，不能预测未来。Fig.4 控制同 MAS、只比近期窗口与标准差 scope；测 LLaMA2-7B-Chat 的 CNN/DM，prefill-only 比完整输出，预算 0.5。T2 同预算摘要、T3/T5 则是 250/200 token decode/AlpacaEval，不合并两阶段；T5 GPT-4 偏好是相对 text-davincci-003。App.B T8 条件为 13B-Chat 摘要，b=16 的 “16x” 随 block 直接增长，未见独立计时配置支持线上 TTFT，且 BLEU/ROUGE-2 有反退。合并 GQA 仅见 Zephyr-7B 摘要；批量、精度、可观测注意力及端到端开销需另验。 | `INFER-KV-CACHE` 现有“读取、保留与淘汰”谈未来不可知和读取分数成本，也有历史 max 与均值比较；待独立校准的差量是“独立的波动保护集合 + 候选内均值排名”而非另加通用驱逐原则。若书稿采用须与共享 owner 协调。 |
| [V-STaR v1](https://arxiv.org/html/2402.06457v1) 2+2+2=6 | §3/T1 区分 generator 的成功解 SFT 与 verifier 的同题正/负候选比较；测试时生成再重排，verifier 不必进默认训练循环。§4.2–4.7 每轮每题 16、三轮；同生成预算一轮采 48 的消融可比，128 测试候选用于估计 Verifier@64，不能拿该数与单样本 Pass@1 当同成本。GSM8K 答案核对与 MBPP 单测提供弱标签，外部 MATH 子集/HumanEval 绝对分更低；MBPP 把 verifier 放进训练循环未见明显增益且预算不同，GSM8K/MBPP 曲线有饱和。LoRA、任务标签、verifier 额外计算不外推开放回答、推理 SLO 或运行复现。 | `MODEL-SAMPLING` 只拥有部署的候选生成/选择，训练数据的正/负用途需要与 `TRAIN-DPO` 对照；最终取舍待非作者确认，不重复开 owner。 |
| [长文校准 v1](https://arxiv.org/html/2402.06544v1) 2+2+3=7 | §3–5 把固定答案的部分正确分 (G) 和自评/多样本一致性的分布 (C) 放在同一 0–1 量尺，分别比较逐项相关、分布距离与双阈值 selective F1。§6.1 GPT-4 在 ASQA/ELI5/CNNDM 实际只判一次，正确性在本实验为 point mass；QAMPARI 是实体 F1-5。T1 ASQA Llama2-13b 自一致相关 48.0 高于自评 18.1，但 selective F1@0.8 从 51.0 到 3.6；不能写单一方法支配或“内部自知”。T2/T3 LoRA、随机/真相关文档也使指标异向，不能把 oracle retrieval 当线上结果。独立 scorer/人口、重复生成和评审均计费。 | `PLATFORM-EVALUATION-SYSTEM`「排序、概率校准与放行阈值承担不同责任」有二元事件分责；待核应否补长文 graded correctness、群体分布与实例决策区别，不能用笼统相似结掉。 |
| [llama.cpp #5423](https://github.com/ggml-org/llama.cpp/pull/5423) 与同家族 [#5434](https://github.com/ggml-org/llama.cpp/pull/5434)，深审接口/纠错 | PR API 核 #5423 `2891c8a`、UTC 02-11 16:21:38；新增 WordPiece、BERT 模型身份/graph、attention flag 和 pooling，原 PR 明说池化覆盖整个 batch 而非单 sequence；作者只定性对照 MiniLM 和若干 BGE v1.5，没验证 bge-m3。#5434 `3bdc4cd`、UTC 18:08:39；按右侧列数配 tile/warp/编译特化，增加 CUBLAS dispatch 判定同时修 P100 资格，作者明说部分更高 batch 仍会因 occupancy 反退、有约 1% 下滑个例，编译观察 13.443s→18.691s 是一次构建对照，非推理收益。 | 接着核精确补丁下 loader/graph 约束及 CUDA 对照评论，补当窗主线页停止与 Books 具体路径；GitHub REST 当前限流时先用 HTML 和补丁定点。 |

新原榜标题主题补检（不是全榜入队）：#29 Transformer 对称性、#102 ViGoR、#119 DeAL、#203 InternLM-Math、#278 Introspective Planning、#307 AndroidArena、#309 MLLM OOD、#321 feedback-loop 风险已定位到 v1 题摘；还需结合近邻（例如 #1 代码分布迁移和 #60 社会推理评测）核准入或具体排除，必要时检查主方法。不记录攻击实现、复现步骤、双用工程或检测规避，仅讨论安全与评价的聚合认识。#463/#521 仍需精确 v1→v2 差异作为再准入依据，不能因为在 Replace 就排除；未做的工作继续列可执行。

## 续跑：重要修订与实际主线停点

- **#463 Sorted LLaMA 重要修订，不重复评分。** [v1](https://arxiv.org/html/2309.08968v1) 已有共享 head 的嵌套深度 SFT 和 PandaLM；[v2](https://arxiv.org/html/2309.08968v2) 增 §4.2 TriviaQA 与 §4.3 T2，同主干的浅层 draft/完整目标与逐 token 置信早退两种做法分开。LLaMA2-13B、作者用 8×V100 32GB、greedy、最多 TriviaQA 50/PandaLM 256 output tokens；12 层 draft 在 PandaLM 94.07→80.86 ms/token，在 TriviaQA 91.27→110.50，后者拒绝率 0.72；动态早退 69.91/81.01 ms/token，却不是 full-target 等价且 TriviaQA 为 36.53 vs 37.95 准确率。原文提到自适应 KV，但没有足以重建混合深度下 KV 填充/回退的详细接口；不据共享权重声称目标状态免费复用。App.A 同训练时间比较下 SoFT 内存升 99,168→125,682 MB，不能只报“同成本”。[Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md) 同模型 LayerSkip 的浅层 draft 与验证所有权已有正文，[Ch44](../../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state)拥有逐 token 深度状态；新增反侧可作为限定证据，不把置信退出当 exact speculation。
- **#521 SliceGPT 重要修订，不重复评分。** 比 [精确 v1](https://arxiv.org/html/2401.15024v1) 与 [v2](https://arxiv.org/html/2401.15024v2) 的文章段落、表和小节；不是纯排版。§4.1/T1 与 App.A.3 改主校准人口：v1 附录列 OPT 512/2048、Llama2 1024/4096；v2 列统一 1024/2048。WikiText2 Llama2-70B T1 dense 3.11→3.32，25% 4.35→4.60，基线也变，不把差值纯归因于校准长度。§3 的正交换基不自动认证删维后无损；A.2 T4 FP32 校准的 70B 25% PPL 7.01，相比双精度主表的配置另有校准条数差异。A.6 重排和去掉吞吐表的 PPL 列不允许跨表把最优质量与不同 batch/卡数的吞吐拼接；v2 OPT 66B 2 GPU/16 batch 的 25% 项可与同配置 dense 局部比，50% 档更换卡数/batch，非同配置速度。保留 A.4 的 OPT 与 Llama2 按层变切片反侧；[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 正文已区分满秩换基、降维后回归、校准人群与部署配置，具体新版数值不直接改写机制。
- **llama.cpp 官方主线覆盖恢复。** 日期 query 的第 1 页嵌入 `payload.commitsRefRoute.commitGroups` 30 条，覆盖窗前的 `97a3365` UTC 02-11 15:50:41 至窗后的 #5460 UTC 02-12 17:29:57，按 ISO offset 换算后当窗恰 5 条；无需下页。除 #5423、#5434 外：`3b16944` #5452 UTC 02-12 07:16:06 为有实质后端改动的 ggml 同步，不能仅按标题排除。[上游 #727](https://github.com/ggml-org/ggml/pull/727) 嵌入 `mergedTime=2024-02-11T12:37:59Z` 属前窗，本窗是 llama.cpp 适配。其 [commit](https://github.com/ggml-org/llama.cpp/commit/3b169441dfe8e420f88d1592708cc2a871daadb9.patch) 把图预算与 backend buffer 类型结合，保 reserve/alloc 的双阶段，并加 GGUF/mmap 对齐 32 字节的纠错（非通用页粒度）。#5457 UTC 08:38:44 只改变 LLaVA converter 的 argparse 与 lint；#5458 UTC 14:52:05 把 SYCL tensor locals 提到现有宏，不改变计算/派发。
- **接口边界。** #5423 精确补丁 converter 默认 BERT 非因果、架构专门建图、mask 仍按 sequence；新 avg-pool 输入对整个 batch 所有 token 等权，不能把 batched prompt 直接当独立的多条向量。后续 batched embeddings commit 是下一窗，不倒灌此版。#5434 精确补丁按 `ncols_y` 定形（MMVQ 上限 8），小/大 batch 走不同 warps/rows，DP4A、量化格式和慢 FP16 Pascal 的条件不混在一起。源码只证明分派/构建边界；#5452/#5434 纠错可验范围、相邻来源及当前 Ch42/49/54 owner 一并待非作者。

## 续跑：PIVOT 公众可见性与机构定点

- 2026-12-03 复取部署列表，精确版本 `e7cb1d28cce9cf0a4917dd42a29f7692d25d65fd` 对应 ID `1323761120`，创建 UTC 02-12 05:54:03；其[官方状态](https://api.github.com/repos/pivot-prompt/pivot-prompt.github.io/deployments/1323761120/statuses)仅有 `inactive`（02-12 16:56:34Z，已出窗），无 `success` 或 environment URL。较早 `049786d0d4d7763e4b4cb4a933ae395c4c30f080` 的[状态](https://api.github.com/repos/pivot-prompt/pivot-prompt.github.io/deployments/1323399326/statuses)亦仅 `inactive`（02-12 01:56:37Z），该提交本身没有论文 PDF。两条状态内的 Actions run/jobs API 均 404，精确 e7cb1d2 的 commit status/check-runs 无记录。不能把部署创建或失活当带全文的成功公开时间。
- 项目站根路径 02-11～02-13 的 CDX 200 筛选只得 [02-13 02:24:56Z 回放](https://web.archive.org/web/20240213022456id_/https://pivot-prompt.github.io/)（CDX `SYWDW6VO3M2OJLZJEMWEYURL2RATUTCY`），读到 19,830 bytes、PIVOT 标题及 `assets/pivot.pdf` 链接。[PDF 回放](https://web.archive.org/web/20240213022423id_/https://pivot-prompt.github.io/assets/pivot.pdf)可读 PDF，捕获 UTC 02:24:23，对应北京时间 02-13 10:24:23；下载字节 SHA-256 `a135a6654aeb3c6e2e19c35090a900548f840139583d5764ca8d96293eb8aaf5`，不是上列 `e7cb1d2` 固定 PDF 哈希。这些只支持后窗已有公开原件；当窗无带全文公开的可靠时间上界，日期隔离。未改候选日期，不据此给 PIVOT 反向补当日 Books。
- [DeepMind 第二项目](https://deepmind.google/research/publications/70372/)指向 [Near-Minimax v1](https://arxiv.org/html/2402.07598v1)。原文摘要与 §§2.1–2.2 的 generative model 指从任意给定状态取独立转移样本的环境采样模型；贡献是固定过程的回报分布样本复杂度及 categorical Bellman 估计，不是基础生成模型，也未提供 LLM 后训练、Agent 执行或反馈可靠性的证据。按主题排除，不把 02-12 提交戳当公开日。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)实解析 1,441 个日期转北京时间，02-12 零，前后 01-31 和 02-13（Memory）。[Qwen 官方 RSS](https://qwenlm.github.io/blog/index.xml)同方法 44 项，窗内零，邻接 02-04 及 03-28。只关闭所核可见发布，不代其他渠道；其他机构和原榜余主题仍按 README §5 推进。

- 机构补查：左栏日期以目标日为准。[Anthropic 02-12 News](https://web.archive.org/web/20240212052424id_/https://www.anthropic.com/news)解压 206,007 B，[02-10 Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)98,298 B，两份可读研究最近项 01-14，不把档案缺失当无发布。[Meta 02-17](https://web.archive.org/web/20240217053129id_/https://ai.meta.com/research/)210,268 B 是精选页；[Google 02-10 Pubs](https://web.archive.org/web/20240210045957id_/https://research.google/pubs/)190,371 B 有界面/正文无当日可定日目录，而二月博客当日前后为 02-06、02-13。要恢复的是具名当日研究对象或相应日级入口，不是再翻全年博客。
- 工件与产品切片：DeepSeek-Math 主线 3 条，窗前最近北京时间 02-11 22:45:44、窗后最后 02-13 05:30:24，当窗 0。ChatGLM3 近窗的官方主线为空；智谱 Research 近档为 2026，指定仓不替机构档案。Kimi [02-14 UTC 回放](https://web.archive.org/web/20240214200505id_/https://kimi.moonshot.cn/)4,890 B 为产品容器，非科技稿。MiniMax API 的 9 页尾为五条、无下一页、最早 10-23；千帆 2 月产品表 02-05/02-27 邻接。Seed 方舟由官方页面 `MDContent` 解出 28 个日期标题，02-02/02-22 夹住本窗，02-12 无日期段；结论只到产品表，论文实体与技术博客仍需定点覆盖。

## 续跑：原榜余主题精确边界

共享 559 条原榜中，按来源清单 12 类的主/交叉标注取并集 422；对标题用模型、Transformer、推理/量化/kernel、Agent、检索、强化学习反馈与多模态等同义群，连同前批指定榜号，共定位 88 个优先标题。不把这个数字当已读题摘、候选或排除数，也不因此漏掉有明确线索的同义近邻。以下只记录本次定点结论和精确停点。

| 身份 | 作者侧已核与边界 |
| --- | --- |
| #1 [代码分布迁移 v1](https://arxiv.org/html/2402.05939v1) | 新拟入评估方向，2+2+2=6。§3 的多种代码迁移与分级、§4.2–5.1/Fig.7/Table 4 对开源 CodeLlama 的校准、判错、选择性输出和 OOD 检测分开；Table 4 的 DS 在标定 ECE 不胜基线而在拒选和判错较强，不能用 OOD 排名代校准或通用代码质量。Fig.7 正文对剔除方向有措辞歧义，暂不搬用精确阈值；后续优先核对引用的评分口径、相同比例保留人口与各方法采样成本。 |
| #29 [Transformer 对称性 v1](https://arxiv.org/html/2402.05969v1) | §4 置换结论限无显式位置表示且无因果掩码，保持最后输入位置。因果结构可破对称并非首创；§5–6 新的 residual 消融与层间激活相关仅是 6 层小模型三位加法上的证据，相关性不解释所有 NoPE 能力，也不能排除一般优化困难。先保留为备选，按理论证明与实验证据分责，与 Ch13 的现文差异未定。 |
| #60 [OpenToM v1 PDF](https://arxiv.org/pdf/2402.06044v1) | 已取当窗精确 29 页稿，不拿后来的 ACL 正式稿反填。§2.4/§3 与 Table 2 区分可见性、位置推理和态度推理，按问题类型报告 macro-F1，并做人评分歧核验；拟审具体盲区，不能把作者构造的叙事代理当真人心智或 Agent 运行成功。这一项与 #307 的执行后状态评估不合并。 |
| #102 [ViGoR v1](https://arxiv.org/html/2402.06118v1) | 新拟入，2+2+2=6。§§3.2–3.4 把逐片段人的偏好奖励和视觉检测信号分工，在训练数据准备时打分、选描述、过滤含被判不存在对象的句子，再做 SFT，非推理时的动态 guard。Table 4 同 MMViG 口径 AT/RM/All 总分 536.59/544.96/575.31，个别维度并非联合最佳；自动检测不代属性/关系评价，作者的自由文本评审还有外部评判器限制。需区分收益与数据预算、筛选和精炼的一起变化。 |
| #119 [DeAL v1](https://arxiv.org/html/2402.06147v1#S3.SS1) | 新拟入，但仅核非敏感可验证长度约束：解码搜索按可插拔的输出评价重排，与训练阶段固定目标不同。§3.1 在 XSUM 的受限子集里，给出限制的提示与解码联合较好；不给长度信息时，忠实性等指标反退，有限候选树并非硬约束保证。分开同候选预算、搜索时延和严格后验校验；不读取攻击样例或采取对抗复现。 |
| #203 [InternLM-Math v1](https://arxiv.org/abs/2402.06332v1) | 有统一数学求解、判分与形式证明的潜在证据，但先分事件：[作者仓](https://github.com/InternLM/InternLM-Math)列 01-23 基座/聊天工件，02-10 添加技术报告引用。近日期的公开仓档回到 02-06 且早于声称加报告；按日期请求 README 历史未返回相应精确提交，不从日志单独断言早稿已公开。要定点核 02-10 引用是否当时通向完整相同研究稿；不可把工件当 02-12 首发，也不因先有权重直接删论文的独立贡献。 |
| #278 [Introspective Planning v1](https://arxiv.org/html/2402.06529v1) | 新拟入，2+2+2=6；安全相关采用需深审。§§3–5 用历史任务和理由作为检索证据，配合经校准的候选集决定请求澄清；独立采样的校准/测试条件支持的是集合边际覆盖，不是物理安全。App.C Table 3 的 GPT-4 Turbo 移动操作中，原始人口的 help rate 68.5 对 KnowNo 的 72.0，但全歧义人口 90.5 对 85.5；高目标覆盖时选项集膨胀。不能只报均值或许诺总能少问，成本含人工标注、检索与额外选择。 |
| #307 [AndroidArena v1](https://arxiv.org/html/2402.06596v1) | 新拟入评估方向，只审合法测试中的聚合结果：跨 app 的多路径验收看完成状态与约束，不把一条示范动作序列当唯一正确输出。§§3–4 的跨 app 成功率不到 60% 为作者该测集聚合，不是安全承诺；待补各子集分母、成本与实际状态判分反侧，不采用控制或规避细节。 |
| #309 [MLLM OOD v1](https://arxiv.org/html/2402.06599v1) | 确认是多人口评估，而非单一新模型。继续只核通用视觉域的 zero/few-shot 与 ID/OOD 指标拆分；不同模态或域不合并，也不展开科学/敏感任务。尚不能用总体排名推导普适 OOD 结论。 |
| #316 [Aya Dataset v1](https://arxiv.org/html/2402.06619v1) | 拟保留数据来源分层的候选信号。原榜直接列 v1；当代 [Cohere 汇总页](https://cohere.com/research/aya)的目录日期不是早稿首发证据，也不混同 Aya Model 论文。§§2–3/Table 2 的 204,114 条/65 语是收集和复注释后的 Aya Dataset；513M/114 语属另一个由模板/翻译扩展的 Aya Collection，不是 513M 条原生人工标注。再核去重、语言分布与测试污染、对照同训练预算的真实差异，未经独立校准不计最终。 |
| #321 [Feedback Loops v1](https://arxiv.org/html/2402.06627v1) | 仅留防御性诊断命题：在线反馈中的代理分数抬升与独立用户约束满足可以背离，评测需分别记录外部约束和循环中反馈。只看汇总限制，不采用样例、操作方式、规避或系统细节；更细泛化待独审。 |

未关闭的其余新作重点为 #157 辅助训练因果解释、#159 多模态对比可辨性；Replace #462/#466/#467/#485/#507/#539 先看确版差分，不以标题或换版自动准入。#449 和 #535 只考虑合法防御评估边界，不恢复攻击/入侵操作。#145 综述与 #171 垂域教学初筛定位仍有效，不跳成完整候选。首批已成形的证据单独送独立校准，不等上述全完。

## 续跑：第二批 Replace 差分与 Seed 目录停止

- [Seed 2024 官方论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)按公开页 US locale 沿 token 0/20/40 实返 19+18+10 个实体，声明 52；02-12 无实返条目，邻接 01-19 ID 28 和 02-23 ID 21，CN 首页未返实体。[技术博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)按 US 0/20 返 2/0、CN 0/20/40 返 2/0/0，依官方 token 停在 `has_more=false`；四条可见项都不在窗，声明总量 US 31/CN 43 与可见不同。加上前述方舟日期目录，只关闭这些可核实体，不推断未返回的内容，也不扫全年机构项目。
- #462 [KBQA grounding v2](https://arxiv.org/html/2309.08345v2)→[v3](https://arxiv.org/html/2309.08345v3)：保留 v2 已有 paraphrase、unseen relation、WebQSP 转移与 schema 证据；v3 重组 §5，Appendix Table 11 的 127,329 logical forms 曾暂作新披露线索；第三批已核 v2 T2–3，属旧证据迁位，见下表。
- #466 [TS-LLM v1](https://arxiv.org/html/2309.17179v1)→[v2](https://arxiv.org/html/2309.17179v2)：旧版已有 value-guided tree search 和策略迭代；v2 明列 Equal-token（Table 3）和分任务 Wall-time（Tables 11–13），足以反查“多搜索就更优”是否由额外预算解释。拟按旧家族的重要评估修订独立核验，不把总 token、壁钟或作者成本互换。续跑定位到相同 backbone、预算与搜索宽度的行。
- #467 [Mixture of Thoughts v2](https://arxiv.org/pdf/2310.03094v2)→[v3](https://arxiv.org/pdf/2310.03094v3)：确版 PDF 33→38 页。agreement score 和方法的部分段落重排，0.929 对 0.931 及 40% 的旧主结果仍出现，不作为当窗新增。需要最后区分附录/讨论增加中的实证条件与扩写，未按正式会议版头直接结案。
- #485 [AutoPlanBench v1](https://arxiv.org/html/2311.09830v1)→[v2](https://arxiv.org/html/2311.09830v2)：PDDL 到自然语言再由状态校验的主设定已有；v1 域表为九个，v2 Table 3 为十二个，v2 Table 2 更换汇总人口。保留为评估范围修订信号；对齐共同域、协议与 Acc/Acc0/LF 的分母前，不作新旧涨跌或一般 Agent 能力结论。
- #507 [AST-T5 v1](https://arxiv.org/html/2401.03003v1)→[v2](https://arxiv.org/html/2401.03003v2)：AST 分段和子树 mask 已在 v1。v1 报 BigQuery 408GB code 加 Wikipedia/OpenWebText 64GB；v2 报 The Stack Dedup 子集 588GB、93M files。至少是训练人口/制品证据的实质变更，不把新旧分数当同预算；仍需核 v2 是更换实际训练制品还是纠正旧版记录。保留为需拆解的修订信号，不据版本差推算法增益。
- #539 [轨迹噪声 v1](https://arxiv.org/html/2402.04004v1)→[v2](https://arxiv.org/html/2402.04004v2)：动态/静态噪声的同表实验没有发现新增；正文把“可能出现更长、非终止轨迹”收窄为“明显更长”，另删泛化影响声明。只登记受影响的结论措辞，不复述“非终止已验证”，不另计新训练机制；留作非作者的实质边界校准样本。

## 续跑：确版修订结论与代表排除

以上是初始筛查，以下确版结论取代未确认的差分推测。通过准入的重要修订不重新计算家族分。

| 原榜与身份 | 确版对照与处理 |
| --- | --- |
| #462 [KBQA v2](https://arxiv.org/html/2309.08345v2)→[v3](https://arxiv.org/html/2309.08345v3) | 维持排除。v2 T2–3 已公开 127,329 logical forms、162,557 triples，v3 App. T11–12 是迁位，不是新披露。v2 T6/T11 对 v3 T4/T9 的 GAIN unseen Hits@1 89.1、GrailQA relation overall recall 93.0 均未变；GraphQuestions 也非新迁移人口。 |
| #466 [TS-LLM v1](https://arxiv.org/html/2309.17179v1)→[v2](https://arxiv.org/html/2309.17179v2) | 重要修订。v1 T2 已作 token 规模匹配，Game24 CoT-SC ORM 50.6%/684 token 为旧点。v2 单列 T3，补 MCTS ORM 69.34%/649 token；PrOntoQA 273/182 不紧匹配，GSM8K 该组为空。T11–13 壁钟是另一套设置，T12 的 0.29/0.27 秒不对应 T3 行。 |
| #467 [MoT v2 PDF](https://arxiv.org/pdf/2310.03094v2)→[v3 PDF](https://arxiv.org/pdf/2310.03094v3) | 重要修订。v3 App.H/T13 是 MoT-1D-Verify 四题合批，每题独立验证和升级，不是投票；相对费用 0.401→0.325、准确率 0.947→0.924，未打包点已在 v2。App.I/Fig.8 的 0.060/0.035 属另一 Vote 校准对照，右图未固定覆盖、不由点值推显著；App.J 是 StrategyQA dev。 |
| #485 [AutoPlanBench v1 PDF](https://arxiv.org/pdf/2311.09830v1)→[v2](https://arxiv.org/html/2311.09830v2) | 修订类型纠正：v1 pp.8,14–15 的确版 PDF 已有 12 域；不再称 9→12。共同 Ferry 的 ReAct Acc/Acc0/LF 仍为 1.00/1.00/1.14。v2 §4.4/T2 新对照给适用动作随机与 BFS，约束、预算及状态信息优势不相同；只能作试验难度定位，非同费用效率比较。 |
| #507 [AST-T5 v1](https://arxiv.org/html/2401.03003v1)→[v2](https://arxiv.org/html/2401.03003v2) | 重要修订。§4 语料记录变化见上；两版 nominal 都为 524B tokens。AST-T5 25% masking 的 HumanEval v1 T1 / v2 T2 从 12.8 到 14.0，但 Concode 22.9 等多列相同；文档无法判断是否重训整套制品，不把变化归因于语料或 AST 算法。 |
| #539 [轨迹噪声 v2](https://arxiv.org/html/2402.04004v2) | 维持上节的具体排除：样本内动态/静态对照未新增，“非终止”表述删除；不另计家族，也不把被删除的结论用为正证。 |

另外两项重读精确 v1 后的纠正：

- #307 [AndroidArena v1](https://arxiv.org/html/2402.06596v1) §5/Tables 2–3：LCS 及相关读数仍锚定人工示范并容许额外路径，SR 另由 GPT-4 看轨迹和观测作二元判分，不是确定性终态查询。表列 164 单应用、22 跨应用、35 有约束任务（后者从单应用任务构造，不当成 221 个独立任务）。GPT-4 的 75.9% 单应用、57.1% 跨应用是有限分母；§6.2 与共用轨迹的另两指标相关 0.87/0.91，不验证真人评分或运行安全。这修正前节将 SR 概括为“验收看完成状态”的过强说法。
- #316 [Aya Dataset v1](https://arxiv.org/html/2402.06619v1) §2.3/T2：204,114 内含 138,844 原创和 65,270 复注释，不是 204,114 条从零原创；只收字符编辑距离至少 5 的复注、发布语言至少 50 次贡献。该规则只去掉变化小的复注释，不验证语义去重、译文原生性、测试去污染或等训练预算收益；513M/114 语言另属汇集资源。语种原生工件的评价也与从英文选译的评价切片不同。

## 续跑：补检范围与日期核对

继续用同一份官榜，逐条按 `dt/dd` 关联标题、原榜号及主/交叉分类，数字仍是 559/422。为查先前 88 个优先标题以外的命名词差，放宽标题至 neural network、in-browser inference、meta/reinforcement learner、distillation、kernel、parallel STL、benchmark、generative、pretraining、structurally quantized、signal/compiler、retrieval/IR 等主题附近；机械命中 149 个标题（与前次有重叠），人工从中拣有可信骨架的条目点查，包括原榜直接给但标题未命中的 #109/#250/#316。不将 149 个标题或 422 分类并集转成逐篇审阅任务。本次查到原榜末号 #559，不设下一页。

新证据与停点：

- #203 [论文 v1](https://arxiv.org/abs/2402.06332v1) 的 Fri 02-09 11:22:08Z 是提交，直接日期依据仍是 Mon 02-12 原榜。补查[官方 README 历史 API](https://api.github.com/repos/InternLM/InternLM-Math/commits?path=README.md&per_page=100) 实返 59 条；精确前后是 [`f30b9d9`](https://github.com/InternLM/InternLM-Math/blob/f30b9d9f1e5649f6f1d592d33424b5e015469767/README.md)（UTC 01-31 16:43:55）和 [`144a7ef`](https://github.com/InternLM/InternLM-Math/commit/144a7efdf6469ec5c098f1d3400caa3be233d767)（02-14 04:51:26）。前者已有模型、MiniF2F 7B/20B 的 30.3/29.5 和引用章节而无该论文链接，后者一起新增回填的「02-10」日志、arXiv 论文链接和 eprint；同仓 releases API 零。日志不是独立的同期全文原件，早权重和旧成绩不重报，当前准入仅采用直接当窗公告的技术协议与独立任务对照。如果恢复更早且同正文的公开原件，只重开论文归属，不改权重日期。
- #29 [NoPE 对称性 v1](https://arxiv.org/html/2402.05969v1) 排除独立采用：无 mask 无位置的置换条件和因果遮罩影响有明确理论界，见 [Ch13 现论点](../../../../../books/part-02-model/13-position-encoding.md#数学对称与数值位置泄漏)；加入的 residual 与小模型三位加法比较不支持修改训练/位置接口或将层间相关当因果读出。#104 [群性质 v1](https://arxiv.org/abs/2402.06120v1) 的封闭性/逆元试题属于人工群运算特定人口，不等价于 Transformer 算子对称性，也不支持新的位置机制。
- 应用及系统路径排除例：#51 [隐规则搜索 v1](https://arxiv.org/abs/2402.06025v1) 用概率假设解释 Zendo 人类行为，没有基础模型训练/运行机制；#215 [CoSearchAgent v1](https://arxiv.org/abs/2402.06360v1) 的 Slack/Search API 演示不单独验证多人状态、工具权限或消歧决策；#225 [pSTL-Bench v1](https://arxiv.org/abs/2402.06384v1) 为通用并行 STL 微基准，不能代模型训练/推理 kernel 或运行时，未作为项目候选；#230 [Hierarchical Meta-RL v1](https://arxiv.org/abs/2402.06402v1) 的 Meta-World 元训练不等同 LLM 工具规划或基础 VLA 的跨数据机制。
- 评估/视觉排除例：#156 [推荐对照 v1](https://arxiv.org/abs/2402.06216v1) 的 next-item 交叉熵一致性纠正的是推荐三基准的排序基线，不转作生成式模型质量保证；#309 [多模态 OOD v1](https://arxiv.org/html/2402.06599v1) 只看通用视觉切片，§2/T1 的 PACS 各受测模型高分不能独立定位训练集外，§4 预设 domain/label 变化也不是同一人口。保留为多模态分层排除件：不采用其“主因”或给特域反推，未复核任何敏感域操作。#145/#171 的综述/垂域教学理由不变。
- 新文正向精确版落 [日报 §3–§4](../../13/README.md#3-候选与判断)：#1、#39、#60、#89、#102、#119、#139、#150、#157、#159、#203、#262、#278、#307、#311、#316。重要修订已落四份，原本独审九项不重跑。#38/#108/#146/#163/#205/#233/#252/#321 及高信号 Replace 补检的当日状态在续跑阶段继续收敛，未用它们支撑完成。

## 续跑：有信号的替换稿与撤稿

从上节补检标题里按变更可能影响运行、迁移、质量判断的线索定点查看；版本以当窗 Replace 与官方提交序列合取，不拿当前最新版本。下列是可复看的实际判据，不代表逐篇审阅 193 个替换稿。

- #505 [LLaVA-Phi v3 官方记录](https://arxiv.org/abs/2401.02330v3)：1 KB，明示 withdrawn，作者给出的原因为数据集缺少必要版权；[v2](https://arxiv.org/pdf/2401.02330v2) 有完整 PDF，v3 的 PDF、HTML、源包和 export PDF 都 404 是该撤稿身份的结果。它是需要独审的撤稿，不是未恢复技术全文，也不是本窗模型/适配发布；不沿用 v2 或后窗结论作本窗证据。
- #556 [Rocks Coding v2 官方记录](https://arxiv.org/abs/2402.05650v2)：1 KB，明示 withdrawn，作者说明尚在修改；[v1](https://arxiv.org/pdf/2402.05650v1) 可取但不替当窗撤稿。PDF、HTML、源包和 export PDF 都 404，与撤稿记录吻合。v3 为后窗，不迁候选时间。
- #496 [LayerCollapse v1](https://arxiv.org/html/2311.17943v1)→[v2](https://arxiv.org/html/2311.17943v2) 的 GPT-2/T2 为实质新增，视觉已有的对照只作反侧（如 v1 T2 / v2 T4 的 ViT-T/16 三层）。#510 [PLUTO v2](https://arxiv.org/html/2401.04130v2)→[v3](https://arxiv.org/html/2401.04130v3) 的测试时目标变化不能拼入旧 severity 2 对照；两项仍保留旧家族与日期。
- **#544 具名版本排除。** [PaDeLLM-NER v1](https://arxiv.org/pdf/2402.04838v1) 和 [v2](https://arxiv.org/pdf/2402.04838v2) 的 App.E/Fig.4 均已有 ACE2005 人工抽查的 50 个错例、三个原因类别与约 56.8% 的计数不符。这是错例条件下的作者读数，不是全体请求失败率，也不是服务吞吐证据。[第三批回执](INDEPENDENT_BATCH_3.md)核两版 App.E 正文与 T1–11：相关表单元无实质变动，文字重排和子标题不构成新证据。撤销本窗 R544 重要修订，不评分、不采用、不动旧候选日期。只有发现可指向确版受影响段和新旧差分的实质增量，才重开本窗该版本。
- #423 [PCT v1](https://arxiv.org/html/2305.13179v1) §4.3/T8 已有带概率约束的迁移；[v2](https://arxiv.org/html/2305.13179v2) §6.3/T6、§6.4/T7 不只是重排，另有 GPT-3.5/GPT-4 对人工概率规则的模型追加。D1 对训练 RoBERTa 的 CA1 为 41/44，D4 为 17/27；不把 v1 的 GPT-3 结论套到新模型。窄试题、非同训练/提示对照不足以建立通用形式验证接口，维持该机制排除。#509 [MAPF v1](https://arxiv.org/pdf/2401.03630v1) 与 [v2](https://arxiv.org/html/2401.03630v2) 都有 Room 地图输入方法 T3：图像差于文本不是新增结果，保五场景局部负例，不从受测规划失败泛化算力扩展规律。
- #476 [Redco v1](https://arxiv.org/pdf/2310.16355v1) 已有按指定 shard 自动张量分配、三函数接口、4×A100 的 FSDP/Alpa 对照与 FP32 AdamW 模型表；[v2](https://arxiv.org/html/2310.16355v2) 仍用这些机制和实验模型，重排及吞吐图不当作新的训练分片机制。#477 [StochGradAdam v1](https://arxiv.org/pdf/2310.17042v1)→[v2](https://arxiv.org/pdf/2310.17042v2)、#494 [DNN accelerator fault localization v1](https://arxiv.org/pdf/2311.16594v1)→[v2](https://arxiv.org/pdf/2311.16594v2) 读同位表和标题：前者无新训练成本对照，后者同为故障定位监视器放置，不推出模型服务错误隔离机制。另有 v3 提交在后面，不能提前。#532 [Factuality v1](https://arxiv.org/pdf/2402.02420v1)→[v2](https://arxiv.org/pdf/2402.02420v2) 主问题与篇章证据未显示新实验，不把综合梳理算作新机制。
- #432 [CAMMARL v2](https://arxiv.org/html/2306.11128v2) 新版重点是环境回报和覆盖的传统 MARL 行为建模；各 agent 各自共形集合，不能证 LLM 规划、跨参与者联合保证或高层执行。#446 [SciBench v2](https://arxiv.org/pdf/2307.10635v2) 确有基准/实验变更，定位到学科题面、外部解法和答题评分；仅建立题库上成绩，不采用任务内容或扩展到训练架构、科学能力担保。#449/#535 只就题摘信号作范围判断：不采用攻击、渗透、规避或复现，未把没有安全可用证据当作真实攻击为零。

## 作者侧原榜停止

- 原始来源止点是 Mon 12 Feb 24 的 321 New / 45 Cross / 193 Replace，末号 559；沿同一官榜主题补检，无 Catchup。下列判断替代前节尚未完成的停点；未入所约主题的宽列表不声称逐项审读。
- 尚有正向信号的 #38、#108、#146、#205、#233、#252 和 #321 已分别落入[日报 §3–§4](../../13/README.md#3-候选与判断)。#309 不采用 §2 的宏观归因或敏感人口；只采用 §4.2/T7 的通用视觉示例关联消融，不把 T6 的标签配比作为同一证据，因此从前节的“整体主因不采用”调整为仅准入这个窄命题。#163 [模态偏好 v1](https://arxiv.org/html/2402.06244v1) 只核 §3 理论范围及 §4 汇总：模态可靠性和理论证书要绑定到受测融合分类器、假设及数据条件，普通样本准确与稳健条件也不同；这不是通用多模态基础模型的任务级/交互级防御保证，且没有可与本项目基础模型比较的实际证据，按族排除，不保攻击设置。#428 [视频伪造检测 v2](https://arxiv.org/abs/2306.06881v2) 为专用下游检测器与受测压缩切片；不能由检测基准倒推生成/视觉基础模型机制，亦不保可用于规避的参数。
- 后到的重要修订：#461 [v2](https://arxiv.org/html/2309.06358v2) T3 是新消融，当窗采用较窄的“同一受测设置仅加合成问题可能不如加上下文”，不是旧混合结果；#426 [v2](https://arxiv.org/html/2305.18582v2) Fig.3 增两类 replay 对照，[v1](https://arxiv.org/pdf/2305.18582v1) 的旧未更新人口评价不能授新重放结论。日期在原榜 Replace，版本历史的 Fri 日期只用于确定先后，未当公告日。
- 推荐独审样本：必须核后续准入 33 件及其精确版本，并重点检查 #462/#539/#423/#476/#509 的旧家族边界、#505/#556 的撤稿身份、#163/#449/#535 的安全排除与两项 llama.cpp 主线排除；普通排除再按主题分别从调查/域适配 #145/#171、架构 #29/#104、Agent #51/#215/#230、评估与系统 #156/#225 中分层抽检。此处是作者提供的定位与停止建议，不是非作者实际抽查收据。
- 该阶段临时投影为 42 项（未纳 #5458、尚未撤 R544），不是现行 42 项。当前口径和复核分工见末节。

## 续跑：确版核查和验收入口

本段覆盖前文的 #5458 暂定排除和 42 家族旧停点；首批非作者回执不变、不重审。没有运行其他日或访问暂停源。

- **#5457 维持排除。** [官方 PR API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5457) 的合入 UTC 02-12 08:38:44（北京时间 16:38:44），[主线补丁](https://github.com/ggml-org/llama.cpp/commit/4a46d2b7923be83d6019251671ee63aa1fa0d6bc.patch)改动两个文件：示例 argparse 的 `prog` 回到脚本名，不改参数配置或转换语义；CI 忽略 flake8 W503。不再泛称“参数变化”，以确切用法文案和 lint 排除。
- **#5458 改判为本窗重要修订。** [官方 PR API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5458) 的合入 UTC 02-12 14:52:06（北京时间 22:52:06），[提交者字段](https://api.github.com/repos/ggml-org/llama.cpp/commits/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0)为 14:52:05Z，两字段都在窗。[确版主线补丁](https://github.com/ggml-org/llama.cpp/commit/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0.patch)的唯一父版即 #5457。本版一般形状/步长声明不独立采用；但 copy 路径调用的 [二元宏](https://github.com/ggml-org/llama.cpp/blob/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0/ggml.h#L284-L312)隐式新增目的张量字段读取，[既有调用端](https://github.com/ggml-org/llama.cpp/blob/43fe07c1a4f3a58612e1d9543f7c6b556710f5d0/ggml-sycl.cpp#L13903-L13959)仍将该参数视为可选。静态源码足以否定“只改声明、参数前提不变”；没有运行或移植结果，不报告可复现故障、频率或性能。仅报告已存在 SYCL 路径的兼容性变化，不计新计算机制。
- **归属对账。** 共享原榜三段标题、559 条编号及论文 ID 原对账仍有效。作者初版的 39 项 arXiv 均匹配原榜，其中 R544 的 Replace 身份仍成立，但贡献准入被撤销。现行保留 38 项 arXiv：New/Cross 的 v1 为 28 项，重要 Replace 10 项为 R426/R461/R463/R466/R467/R485/R496/R507/R510/R521；加 llama.cpp 主线 4 项共 42。R505/R556 是撤稿，不进入候选。榜内归属不单独证明版本、原文增量或全球首次公开。对 Anthropic、Google、Meta 按 2024-02-12／February 12 和研究主题具名查漏未获新的可靠一手件；不等于日级目录完整或零命中。
- **两处 Books 写后已通过。** [写前回执](INDEPENDENT_BOOKS_PRE.md)限定的两处窄增量已落地，[写后独立回执](INDEPENDENT_BOOKS_POST.md)核 Ch45 的动态保护域、域内均值、预算与 prefill 边界，以及 Ch66 的分级读数、ASQA 逆序和只对确知单评切片的限制。正文 [§3–§4](../../13/README.md#3-候选与判断)已同步，不再挂起这两条。
## 续跑：独立批次更正与剩余验收停点

- **独立回执与作者更正。** 复用[首批](INDEPENDENT_FIRST.md) 9 项。按[第二批](INDEPENDENT_BATCH_2.md)原序 10/11/14/20/22 和[第三批](INDEPENDENT_BATCH_3.md)原序 28/29/30/32/35/36/40/41 更正[正文](../../13/README.md#4-证据与知识整合)。原序 34（R544）仅记具名排除；原序 35–43 在现表变为 34–42。#5458 在第二批单列、第三批复用，只计一次。后两批覆盖原有 34 个不同条目，33 个保留、1 个排除；未新增条目或改其余发布日期。
- **复用已核边界。** arXiv 两份回执均直接对同一原榜日期、页尾与相关榜位；复用第三批关于 R505/R556、R462/R423/R539、N163/R428 及 R449/R535 隔离的实际范围，不声称全榜排除已核。主线第 1 页 30 条，无下一页，窗内 5 条（4 收、#5457 排）；复用首批与第二批。安全边界仅采防御性汇总、任务或证据分母，不扩读操作。
- **机构停点。** [机构定点](#续跑pivot-公众可见性与机构定点)和 [Seed 目录](#续跑第二批-replace-差分与-seed-目录停止)记录实际结果。Anthropic、Google、Meta 尚缺该日可定日目录；DeepSeek、Moonshot、智谱、文心、MiniMax 的切片不足以推出研究渠道无命中；Seed 论文 US 实返 47/声明 52、技术博客 US/CN 分别只实返 2 项，需缺失实体的确切身份和发布日期。取得同期官方日级索引或具名可定日技术原文才重开对应行。PIVOT 单独隔离，只收同 SHA 的当窗成功公开凭据、带全文快照或等效作者发布记录；当前均不支持正向采用或零命中。混元仍按用户暂停，不尝试恢复。
- **整日验收停点。** 非作者只回查改动投影（含 R544、R462/R423 的排除口径）、核机构停点及真实扫描范围；适用的高信号未核样本如 R476/R509，普通排除可按综述/垂域 #145/#171、模型 #29/#104、Agent #51/#215/#230、评估与系统 #156/#225 分层抽检。样本是定位建议，不预记为完成。通过后由非作者在[日报 §6](../../13/README.md#6-复核)按实际范围盖章，本作者不签。
