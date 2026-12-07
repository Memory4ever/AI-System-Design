# Discovery — Daily 2024-04-18

- 本窗：`2024-04-17` 北京时间自然日。运行日期：2026-12-03（`+08:00`）。这里只保存入口、首公开判据、差额与排除，不维护平行候选表；实际采用的版本/证据见[日报](../../18/README.md)。
- 按每日组和实际具名的原始补检执行。腾讯混元、OpenReview 及等效入口未访问；没有按周扫描、没有 arXiv Catchup。

## arXiv 原榜、范围与停止点

[04-17 `cs/new` 官方页面的原始回放](https://web.archive.org/web/20240417173052id_/https://arxiv.org/list/cs/new)，快照 `20240417173052`，原 HTML SHA-256 `996a890291f0d3cf2fefd4d7faa9aee7941b7f0f713722fe1cdfcd7fa3b3b698`。读三个日期锚定分组到 `</dl>`，按分类和 ID 还原 **New 377 / Cross 42 / Replacement 290**。这是分组行数，不是有效贡献、候选或需全文审阅数量。公开事件依原榜日期及 [arXiv 公告时间](https://info.arxiv.org/help/availability.html#announcement-schedule) 对齐，北京日期不是 PDF 封面的提交日或回放抓取时间。临时原件可用 `find-board.rb 2024-04-17` 与 `board-rows.rb` 重提；本页保留可直接访问的归档 URL，不要求已有临时缓存继续存在。

1. `cs.CL/LG/DC/AI`：围绕模型表示与规模、foundation/LLM、token/context、训练/偏好/RL、分布式/通信、量化/并行与高效 serving、工具/推理/Agent、可靠性；辅助词 `transformer|reasoning|attention|inference|quantiz|cache|fine-tun|representation|calibr|bias|runtime|optimizer|kernel` 等，随后用原榜题摘区分贡献，不按命中直接收。
2. `cs.CV/RO/AR/PL/OS/PF/IR/MA`：定点图文表征、扩散/audio latent、动作条件转移、视觉感知的资源链路、稀疏执行、检索回灌、行为回合与系统服务；标题复看包括 `chinchilla`、`context merging`、`watch your step`、`learn sparse`、`compositional`、`latent`、`speech`、`cross-modal` 及没有 LLM 术语但直接影响书中问题的主题。通用 IoT、医学/蛋白质、卫星气象、一般运筹和仅换任务的应用不成审阅队列。
3. 对可能相关/含糊的题目读完整题摘；指定候选、重要反证及修订信号打开当前身份页、精确正文或版本差分。按 arXiv 家族 ID 合并 New/Cross，并看已知同源正文、机构发布页、会议已定向的身份和版本线索。到三个分组末和下表定点查证完即停；未逐篇处理宽榜的非主题内容。

临近上下界仅为还原公开关系而查看 [04-16 原榜](https://web.archive.org/web/20240416042920id_/https://arxiv.org/list/cs/new) / [04-18 原榜](https://web.archive.org/web/20240418013637id_/https://arxiv.org/list/cs/new) 的标题日期与已知 ID 线索，不作相邻 Daily 的发现。窗口中按题域另定点查能够公开较早正文或晚公告的具名原料，以及影响推断的当前撤回、重要修订和纠错状态。

## 独立日期与同家族

| 材料 | 时间原件和本次处置 |
| --- | --- |
| [Chinchilla replication](https://epoch.ai/publications/chinchilla-scaling-a-replication-attempt) | Epoch 日期 04-17，与 [2404.10102](https://arxiv.org/abs/2404.10102) New 同一研究；v2 是 05-15 提交，不能回定原报告；二者不各计一篇。 |
| [SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) / [2404.10179](https://arxiv.org/abs/2404.10179) | DeepMind 03-13 官方公告明确发布并链接技术报告，arXiv v1 03-13 17:50:32 UTC 提交却出现在 04-17 New；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2404.10179) `registered` 为 `2024-04-17T02:08:29.000Z`。更早原报告决定内容首公开，不因此将先前候选移入本日；04-17 14:36:27 UTC 的 v2 提交不能凭这一字段进入本日。 |
| [Ambient Tweedie](https://arxiv.org/abs/2404.10177) | v1 03-20 14:22:12 UTC 提交；[同 DOI 记录](https://api.datacite.org/dois/10.48550/arXiv.2404.10177) 登记 `2024-04-17T02:08:25.000Z`，原 New 直接支持本日公告。聚合站从提交记录显示 03-20、后续 [PMLR](https://proceedings.mlr.press/v235/daras24a.html) 等不证更早公开；检查作者链接与具名早稿线索，未找到可把完整同稿移到 03-20 的原件。本次不凭日期区间凑日。 |
| [Language Model Cascades](https://arxiv.org/abs/2404.10136) 和 [HOMER](https://arxiv.org/abs/2404.10308) | 原 New；前者 [Google 源条目](https://research.google/pubs/language-model-cascades-token-level-uncertainty-and-beyond/) 只标 2024 年 ICLR、[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2404.10136) 登记 `04-17T02:07:29Z`；后者会议可定位到 [正式稿](https://proceedings.iclr.cc/paper_files/paper/2024/file/06694da057cb15fef11542270a592627-Paper-Conference.pdf)，所见会议页面和作者项目链接未提供更早同稿的公开日期，不用会期/提交日期移窗。两项均无 OpenReview 请求。 |
| [Stable Audio](https://stability.ai/news-updates/stable-audio-2-0) / [2404.10301](https://arxiv.org/abs/2404.10301) | 04-03 已有约三分钟产品、压缩器和 DiT 摘要，同时写论文待发；04-17 New 的 4m45s 原稿另披露训练扩展、评价对象与硬件设置。前者不当论文首公开，也不再收产品。 |
| [HLAT](https://arxiv.org/abs/2404.10630) | v1 是 04-16 提交、04-17 New；精确版只核 7B。当前 [Amazon Science](https://www.amazon.science/publications/hlat-high-quality-large-language-model-pre-trained-on-aws-trainium) 和 [GitHub](https://github.com/awslabs/HLAT) 描述扩大以后材料，另有 05-29 作者博客，不把后期 70B/4,096 芯片搬回。 |
| [COMBO](https://arxiv.org/abs/2404.10775) | v1 04-16 17:59:11 UTC 提交，公告 New；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2404.10775) `registered=2024-04-17T02:22:25.000Z`，项目 [作者官网](https://umass-embodied-agi.github.io/COMBO/) 与后续 ICLR 版本不重复计。 |
| [SRHM](https://arxiv.org/abs/2404.10727) | 官方 `cs/new` Cross，计同一 ID 家族；ICML 正式版非目标窗口，无更早同稿原件可改窗。 |
| [Mixtral 8x22B 官宣](https://mistral.ai/news/mixtral-8x22b/) | [社区托管仓库原 commit](https://huggingface.co/mistral-community/Mixtral-8x22B-v0.1/commit/42a1ba7ede3e491b47fc3fdc4a61b7ebff9442e1) 已于 04-10 13:00:16Z 有首批 base 权重资料；04-17 13:45Z 厂商发布 [base](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/76fa59362cd95eb633a4e419c24364c90674966c) 及 [instruct](https://huggingface.co/mistralai/Mixtral-8x22B-Instruct-v0.1/commit/796bc4393fd5e7e0c0ff1c44de2526419f163003) 确切 artifact 和 [API](https://docs.mistral.ai/resources/release-note/2024-04-17-mixtral-8x22b-release)。档案 `createdAt` 不作公开日期；本日 API/权重分发不被写成旧 MoE 架构的首次公开。总/活跃参数、模型能力与上下文规格有公告，没披露足以改变成本/路由权衡的等配置对照；04-19 HF chat template 修订不属于这一日。 |

独立复核补充：Cascades 与 HOMER 分别定位 [ICLR 正式条目](https://proceedings.iclr.cc/paper_files/paper/2024/hash/11f5520daf9132775e8604e89f53925a-Abstract-Conference.html)、[HOMER 作者仓](https://github.com/alinlab/HOMER)，历史论坛身份 `KgaBScZ4VI`、`ulaUJFd96G`（均非授权暂停条目）。[ICLR 规则](https://iclr.cc/Conferences/2024/CallForPapers)有会前公开正文的政策；精确论坛/修订只取得挑战或加载壳，不能给出最早同核心正文日期和差额。保留已读线索但移出本窗候选：Cascades v1 §§2–4、表 1、附录 A/B，FLAN-T5 的输出长度偏置、token 分位数与接管净收益分开；不把局部 FLAN-T5 deferral curve 外推为 P95。HOMER v1 §§3–4 的逐层合并与修剪、显存调度和 Llama-2 passkey/长任务也分别记录，不把保留激活少解释为没有丢失远处事实或服务加速。暂不把任一技术增量归入本窗。

## Replacement 差额筛选

以下为 24 个相关修订信号的具名抽样。以当日 Replacement 原榜和当前 submission history 识别当期版本，只在决策需要的 §§、表图及限制核上版；相同元数据/大小不是单独证明。聚焦更改机制、对照、约束、重要实验、纠错及安全；不将旧机制二次入选。

| 版本 | 查后的差额与处置 |
| --- | --- |
| [2310.19102v3](https://arxiv.org/html/2310.19102v3) | 入选；Figure 10(c) 显存预算与 Table 4 Mixtral 新质量对照，仍将估计和实测分开。 |
| [2404.00685v2](https://arxiv.org/html/2404.00685v2) | 入选；§4.2/Table 3 是跨 speech-only/文字预训/混合模型的差额，不能冒充统一算力。 |
| [2404.09956v2](https://arxiv.org/html/2404.09956v2) | 入选；新增多事件分层和阈值敏感性，旧 DPO 目标及原窗不变。 |
| [2404.08801v2](https://arxiv.org/html/2404.08801v2) | 与 [v1](https://arxiv.org/html/2404.08801v1) 的局部核心区块对照：表增 RWKV 7B 一行（各模型训练预算不同）及致谢，不改变 CEMA/跨块统计或长上下文状态结论；不搬移 04-16 论文。 |
| [2404.08495v3](https://arxiv.org/html/2404.08495v3)、[2404.09127v2](https://arxiv.org/html/2404.09127v2)、[2403.01373v3](https://arxiv.org/html/2403.01373v3)、[2307.16382v3](https://arxiv.org/html/2307.16382v3) | 对比前一精确版 Methods、评价与核心图表文本；未见改变 dataset reset、置信协商、多模态数字幻觉或隐私泄漏中心判断的增量。只关闭本次修订，不否定原方法。 |
| [2404.09894v2](https://arxiv.org/html/2404.09894v2)、[2403.18742v4](https://arxiv.org/html/2403.18742v4)、[2404.01744v5](https://arxiv.org/html/2404.01744v5) | 首者差异为相关工作定位，后两者为引言/推导引入及功能 token 的描述/引用；原 glitch 检测、偏好动力学主命题、设备端功能 token 口径均未因本次版本号改变。 |
| [2402.19481v3](https://arxiv.org/html/2402.19481v3)、[2310.17347v3](https://arxiv.org/html/2310.17347v3)、[2402.11809v2](https://arxiv.org/html/2402.11809v2) | 各核 corrected asynchronous GroupNorm / 条件退火 / 并行验证核心段及评价主表：DistriFusion v2 和 v3 既有同一 warm-up/有限 SDXL A100 速线；CADS 差额主要重述多样性与引用；并行验证没有改变候选接受语义或指标。不是本日首次机制。 |
| [2307.13854v4](https://arxiv.org/html/2307.13854v4)、[2402.16846v2](https://arxiv.org/html/2402.16846v2) | WebArena 的描述与动作表写法有变，未显现改 812 实例、实质 evaluator 或任务状态契约；Groundhog 的掩码 proposal 和训练监督未改，主表扩列外部参考不足以改设计。 |
| [2312.15685v2](https://arxiv.org/html/2312.15685v2)、[2402.11651v2](https://arxiv.org/html/2402.11651v2)、[2403.13269v3](https://arxiv.org/html/2403.13269v3) | Deita 的复杂度/质量/多样性筛选与 6K 目的不变；Learning From Failure 重写导言/格式/采样叙述，原正负标签区分不变；AFLoRA 保留自适应冻结、同 GLUE/LLM 对照和已有灵敏度反例。未找到需重开设计的变化。 |
| [2402.14866v2](https://arxiv.org/html/2402.14866v2)、[2401.15914v2](https://arxiv.org/html/2401.15914v2) | APTQ 看变更的 PPL 对照表及附带精度解释，既有分配机制和规模局限不变；VLM OOD 微调的机制/主评价没有重定。 |
| [2401.16820v2](https://arxiv.org/html/2401.16820v2)、[2306.08538v2](https://arxiv.org/html/2306.08538v2)、[2212.02687v3](https://arxiv.org/html/2212.02687v3) | 关注风险/性能边界：水印的重述与并行工作对比未证新的检测或攻防保证；MPC 本次扩写 fixed-point/testing 描述，受测架构仍为封闭图像分类并依赖该原安全模型，不把它当 foundation-model 隐私性；RDD 复核 DETR/SegFormer 的既有局部算子占比与设备单点对照，本次重排描述未把图像模型剪枝升级为大模型运行时的 SLO 规律。 |

## 新稿代表性排除与来源恢复

| 范围与材料 | 关闭依据 |
| --- | --- |
| [TEL'M `2404.10200`](https://arxiv.org/abs/2404.10200)、[DB-GPT `2404.10209`](https://arxiv.org/abs/2404.10209)、[Future LM `2404.10297`](https://arxiv.org/abs/2404.10297) | 依次是流程主张未给改变现有证据链的具体比较、现有 Text-to-SQL/Agent 工具的产品组合且没对控制/故障新增机制，以及换到时间顺序预测任务但未分离时序增益与可迁移系统约束。不是「与 roadmap 不相关」一词合并排除。 |
| [VAPAAD `2404.10096`](https://arxiv.org/abs/2404.10096)、[ReFrame `2404.10536`](https://arxiv.org/abs/2404.10536)、[cuFastTuckerPlus `2404.10087`](https://arxiv.org/abs/2404.10087) | 前者是 Moving MNIST 注意力加到下一帧，不从中取得动作/世界转移的新对照；第二个为通用 HPC/Kubernetes benchmark 适配，未显现模型训练/服务测量机制变化；后者是一般分解，无大模型 workload 边界。 |
| [MoE-TinyMed `2404.10237`](https://arxiv.org/abs/2404.10237)、[HelixFold-Multimer `2404.10260`](https://arxiv.org/abs/2404.10260)、[材料/气象类](https://arxiv.org/abs/2404.10024) | 医疗/科学应用路线暂缓，不以 MoE、foundation 等名称重开。只保留原榜身份，不提取相关双用途操作。 |
| [TabSQLify `2404.10150`](https://arxiv.org/abs/2404.10150)、[Find the Gap `2404.10226`](https://arxiv.org/abs/2404.10226) | 用 SQL 切表、知识库辅助 VQA 的任务级链路；不由准确率单点确认新检索或推理控制边界。 |
| [Google 04-17 AR Audio](https://research.google/blog/robust-speech-recognition-in-ar-through-infinite-virtual-rooms-with-acoustic-modeling/)、[MiniMax abab6.5](https://www.minimax.io/news/abab65-series) | 前者固定 Conv-TasNet/ASR 测麦克风房间脉冲和混合采样，属于特定硬件声学，不扩至多模态基础模型；后者技术披露不到可验证的架构、硬件、并发、评测和成本边界，型号/吞吐宣称不入选。 |

OpenAI RSS 解析 `item/pubDate` 后按北京 04-13～04-21 限定邻接，只见 `2024-04-14 08:00 +08` Japan 和 `2024-04-20 03:00 +08` Instruction Hierarchy，API 更新定点到 04-15 Batch。Google Blog 读完四月月档卡片，DeepMind 新闻只取跨季的第 9 页与 SIMA 具名原文，Google Publications 读候选及日期歧义条目，不扩全 ICASSP/ICLR。Meta/Qwen 止于 §2 指定历史分页与邻接原文。Anthropic、DeepSeek、Moonshot、Z.ai、ERNIE 和 MiniMax 的当前入口只确认可见发布，目标历史行的恢复条件在日报 §5，不能由今天页面反推历史无新增。

Seed [目录](https://seed.bytedance.com/en/public_papers) 的 `ArticleMeta.PublishDate` 为 epoch 毫秒，按 `+08:00` 判目录日期。`ArticleType=1` offset `0/20/40` 读到 `19/18/10`，总数声称 52；类型 `2` offset `0/20` 读到 `2/0`，总数声称 31；两者最后均 `has_more=false`，额外 offset 40 的空响应不是第六个有效分页。04-15 ID 215（HQ-Edit）、04-21 ID 152 是窗外目录标记；未把 2025 年 04-17 产品与本窗混计，未对返回缺行做零命中断言。

按素材来源的独立补检只查确切日期或已知项目：`April 17 2024`/`2024-04-17` 联同 `LLM model / GPU runtime / training / multimodal`，以及上述具名项目/论文；只读当前可见的第一批命中并追官方原件，未遍历检索结果、榜单和别的发布周期。搜索只证明发现线索，不赋予首公开、独立性能或无遗漏效力。
