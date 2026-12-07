# 2024-07-27 Daily：来源停点

本窗为北京时间 2024-07-26。这里只预检原始入口；没有冻结候选或独立验收。

- [arXiv 原始 CS 回放](https://web.archive.org/web/20240726015925id_/https://arxiv.org/list/cs/new)抓取于 `2024-07-26T01:59:25Z`，本地 `/private/tmp/asd-julaug24.Wfv7wY/20240726.html` 正文 SHA-1 Base32 `W77ENJQFLIIJKYB36KKOCZ4UVJO4KKVF`。三段均为 Friday, 26 July 2024，342 New、35 Cross、234 Replacement。只按实际模型与系统主题检索并做相关标题补检；不是 611 个逐项待办。
- [Google Research 07 月作者索引](https://research.google/blog/2024/07/)标 07-26 的物体材质属性图像编辑。事实定位在生成式图像编辑，不因标题的 material 误作材料科学；是否为新可迁移机制、是否与旧正文同家族，仍需按题摘和原始对照定点核。
- [Apple ICML 日程](https://machinelearning.apple.com/updates/apple-at-icml-2024)支持工作坊举行日期，不自动支持论文首次公开；PMLR v235 已标 07-08。只针对已知本窗明确首公开线索查工作坊具体全文，不扫描整届会议。

## 执行记录

执行日 2026-12-03，Asia/Shanghai。原榜回放的原响应 SHA-1 hex `b7fe46a6055a1095603bf294e16794aa5dc52aa5`；与原存件一致。以三份 `<h3>` 公告段和 New/Cross/Replacement 身份定日。各段均显示完整条数，不用现行 newest、Catchup、投稿时间或搜索索引作公告日。对首稿复核当前官方 `abs` 的版本历史/纠错/撤回标记，进正文使用精确历史版本；更早完整正文和 artifact 的事件分开处理，原报告清单按家族不重复。

- 分类条件：`cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，任一匹配；对有具体线索的交叉分类定点看同一 ID。用 title + abstract 检索 LLM/language model、foundation/Transformer/MoE、attention/sparse/quantization/KV/prefill/decode、transfer/fine-tuning/LoRA/preference/distillation/reward、communication/accelerator/kernel/pipeline/placement、multi-modal/speech/diffusion/generative/video、embodied/action/representation、Agent/tool/RAG/retrieval/evaluation/safety 等同义切片；补看未被标题词命中的相邻标题（如 Coupling Speech Encoders、StraightLine、PianoMime、Banyan、Unlocking Tokens）。训练理论与局部视觉结果同用具体设计增量门槛，不因不是 LLM 流行题名直接排。AI for Science 和用户暂停来源均不扩进候选池。
- 所有本窗主线候选的题摘/机制完整读到决定准入；正文首稿在本地 `/private/tmp/asd-jul27.bwuDQh/` 对齐 ID，不依赖临时件才能重取（§4 有原文链接）。对 Replacement，只点查已知相关机制、变更说明或标题/摘要信号；不把 234 条转成全量深审。`2407.18242` 当前元数据有技术纠错标记，定点对照 v1 的等效梯度/Sylvester 段与 v3 §2.3、§3.4；保留 v1 一阶命题，禁止把 v3 新模型、初始化实测、费用或实现填回本窗。
- 第一批独立准入校准覆盖 `2407.17678`、`2407.18121`、`2407.18242`、`2407.17773`、`2407.17954`、`2407.17686` 及四组见下方反例。确认应保留局部/负面证据、否定作为绝对保证的表述；不因没有 Books 差额而排候选。不以该校准代最后日级复核。

## 机构原始依据与停止点

- OpenAI [RSS](https://openai.com/news/rss.xml) 7 月段：`Thu, 25 Jul 2024 00:00:00 GMT` SearchGPT → 07-25 08:00 +08；`Wed, 24 Jul 2024 09:00:00 GMT` rule-based rewards → 07-24 17:00 +08；不是本窗。Anthropic 以 [Research](https://www.anthropic.com/research) 定位机制和 [Newsroom 历史段](https://www.anthropic.com/news?subjects=alignment) 07-17 / 08-01 邻接结束，未发现具名 07-26 模型与系统研究发布。
- Google Research [Jul archive](https://research.google/blog/2024/07/) 月末和 DeepMind [Publications 页 4](https://deepmind.google/research/publications/page/4/) 07-21 至 07-30 相邻项。[AlphaProof 公告](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)官方元数据 `article:published_time`、`datePublished` 都是 `2024-07-25T00:00:00+00:00`；这个字段只说明公告日期，不宣称实秒。07-26 [Alchemist 作者博文](https://research.google/blog/smoothly-editing-material-properties-of-objects-with-text-to-image-models-and-synthetic-data/)与 [2312.02970](https://arxiv.org/abs/2312.02970)、[CVPR 2024 正文](https://openaccess.thecvf.com/content/CVPR2024/html/Sharma_Alchemist_Parametric_Control_of_Material_Properties_with_Diffusion_Models_CVPR_2024_paper.html)为同一 Stable Diffusion 1.5 + synthetic 单因素对照/连续编辑强度家族；核核心说明、结果与原文，无本窗新方法或独立对照。Meta 的 [Llama 3 原报告 07-23](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/) 和 [SAM 2](https://ai.meta.com/research/publications/sam-2-segment-anything-in-images-and-videos/) 是两端邻项，不是本窗。
- Qwen [Publication](https://qwenlm.github.io/publication/) 连回 [Qwen2 报告](https://arxiv.org/abs/2407.10671) 和 06-07 [原博客](https://qwenlm.github.io/blog/qwen2/)，向后止于 [08-08 Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/)。DeepSeek [原变更记录](https://api-docs.deepseek.com/updates/) 相邻是 07-24 权限/接口说明、07-25 [新 API 功能](https://api-docs.deepseek.com/news/news0725/)、08-02 context caching；无 07-26 具名事件。Moonshot 官网历史 [平台更新](https://platform.kimi.com/blog/posts/changelog)未提供 07-26；官方 GitHub [最早八个仓库](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=8)从 04-19 `batched-benchmark` 跳到 07-30 `moonpalace`，仓库创建不作模型正文时间。Z.ai 官方 [Research](https://www.zhipuai.cn/zh/research) 与[开发者发布](https://docs.z.ai/release-notes/new-released)旧窗定位有限，针对历史相关 GLM-4 [原仓库](https://github.com/zai-org/GLM-4#project-updates) 06-05 开源及 06-18 技报；未识别 07-26 具名事件。
- Seed 原 [2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)到 token `0 → 20 → 40`（`has_more=false`），07-26 无中间项，07-29 ByteCheckpoint 在本窗外；日期以作者目录的 `PublishDate` 作定点线索，不以当前出版年倒灌。Blog 2024 英文可读项最早 10-11，中英 tech 目录分页末段未给 7 月具名技术文章；若出现已知具名露出才定点恢复。百度现有 [ERNIE 博客](https://ernie.baidu.com/blog/zh/) 不能覆盖老窗，以原 [千帆官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)追 2024-07 段及 PaddlePaddle 正式维护项目；当前未找到 07-26 机制正文。MiMo [仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) `created_at=2025-04-26T09:31:17Z`。MiniMax 中英首页只作入口，按 2024-07 及 abab/Hailuo、模型、Agent 定点查老 News，例如 [08-31 原发布](https://www.minimax.io/news/3-billion-interactions)；没有作为零遗漏历史档案使用。
- ICML [正式会刊 PMLR v235](https://proceedings.mlr.press/v235/)公布日 07-08，不把 07-26 Apple 工作坊现场举行当首发。已指认 [Utilized Rank](https://arxiv.org/abs/2407.04797)、[Diffusion Alignment](https://arxiv.org/abs/2406.00633)、[OpenELM](https://arxiv.org/abs/2404.14619) 的较早作者稿。Apple [Projected Language Models](https://machinelearning.apple.com/research/projected-language-models)只有月份（07），所述紧相关 [Plan Early!](https://arxiv.org/abs/2402.01093)已有同作者 `PN → 线性投影出小模型 → 专门化` 核心；不凭会期把它当本窗新事件。暂停 OpenReview 条目及替代链接没有访问，也不因此推断页面内容。
- [AMEX 官方 dataset 提交](https://huggingface.co/api/datasets/Yuxiang007/AMEX/commits/main)：`894e4cd` 2024-06-22 08:46:53Z README 明说是[样例](https://huggingface.co/datasets/Yuxiang007/AMEX/raw/894e4cdb42d2defe4bf683143f2f6680091d081d/README.md)。2024-07-26 有首批标注/分卷与 README 更新，7 月 28 起继续上传，故不称 07-26 已发布完整 artifact。样例无本文模型、对比实验和完整评估正文，不移除 07-26 原榜全文事件。
- [Meta SAM 2 新闻原件](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/) `article:published_time=2024-07-29T22:45:28+00:00`，即北京时间 07-30。X-CLR [Meta 页面](https://ai.meta.com/research/publications/x-sample-contrastive-loss-improving-contrastive-learning-with-sample-similarity-graphs/)现在是 07-24 条目并有 CDN 下载；当前链接和页面标签不能证明这一份全文于当日已可公开下载。以 07-26 原榜确证的正文入窗，同时保留可证更早正文才改归属的条件，不说不存在更早版本。
- 对只剩现目录或相邻露出的 Anthropic、Z.ai、ERNIE、MiniMax 按历史覆盖受阻处理。Seed 英文论文 API 三页实际 `19+18+10=47` 项，而 `total=52`，中文响应不含可读对应日期页；`has_more=false` 只说明当前分页停止。没有用外部新闻索引或仅空响应替换机构原始发布；正式报告 §5 单列可接受档件和重开位置。

## 边界与代表性关闭项

| 家族/事件 | 边界判断与检查点 |
| --- | --- |
| `2407.17535` LAMBDA / `2407.18035` RestoreAgent | 完整摘要；前者以 programmer/inspector/人工循环组合常见工具，后者是既有修复器的任务选择/排序；题摘的案例、域内质量不隔离可迁移执行机制或 failure mode。不是因为应用或 Agent 名字被排。 |
| `2407.18148` StraightLine | §II/III，选址初步规则用 Xception 比较本地、云容器及 Lambda，展示不同资源配置下的响应/失败；没有同负载调度策略基准或 LLM 主线的可靠证据，不以“端到端”“调度”准入。 |
| `2407.18003` KV Cache review；`2407.17515` QD | 前者题摘为综述，无新差额；后者已出现于 07-14～18 [GECCO 2024](https://gecco-2024.sigevo.org/HomePage) 的同题结果争论（会议/正文身份不同，非本窗新课题）；只记录题摘支持的已知小域目标条件替法。 |
| `2407.17486` Learning from Memory / `2407.17571` Multi-Task Diffusion / `2407.18175` Quasar-ViT | 同核心完整正文已在 [PMLR 235](https://proceedings.mlr.press/v235/silva24c.html)、[ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/82f0dae85424eb743017c90380e7ab9b-Abstract-Conference.html)、[ICS 2024](https://doi.org/10.1145/3650200.3656622)；不是本窗新机制。黑盒适配不同：2023 [BlackVIP](https://openaccess.thecvf.com/content/CVPR2023/html/Oh_BlackVIP_Black-Box_Visual_Prompting_for_Robust_Transfer_Learning_CVPR_2023_paper.html)不覆盖本次 BlackVIP-SE；只入选 2024 新增分支。 |
| `2407.18004` Optimal Broadcast Schedules | [当前记录](https://arxiv.org/abs/2407.18004)有与 `2312.11236` substantial text overlap 的 admin note；不误说撤回或凭 v1 另计同算法。题摘/性能定位为通用 fully-connected collective 排程，未给 LLM 通信 workload 特有边界。 |
| `2407.17532` 牙科综述、`2407.17842` 大气科学、`2407.18181` 转录组网络、`2407.17492` 光谱、多数视觉医疗/材料化学条目 | 清晰领域应用/暂缓范围，未打开无关正文，不以“foundation”字样重新归入。 |
| `2407.17915`、`2407.18039`、`2407.17797`、`2407.18251`、`2407.01599` | 安全筛选只保留防御证据及防护评估边界；不采纳以进攻/越界提升或比较为中心且无独立可复用防护增量的内容，不记录原配方。`2407.18213` 入选因用受限对照测规模与显式防御的交互，不依据模型规模发安全保证。 |
| `2407.17813` Bottleneck Adapter / `2407.17854` 多模态抽取 / `2407.17772` 情绪融合 | 题摘/针对性补检；任务特化 adapter/损失或数据指标未区分现有架构主因，没有可迁移新边界。 |
| `2407.17478` 企业流程建模、`2407.17544` 专用 MathViz-E、`2407.18008` GermanPartiesQA | 案例、专用工具组织或政治任务评分，不以模型评估常用术语当新机制。 |
| `2407.17770` BotEval、`2407.17863` factgenie | 工具与 HCI 注释流程；论文提供基准使用样例，没把独立新的评估误差、控制关系或全链条件分出来。 |
| `2407.17783` mLiT、`2407.17791` 无预训练抽象推理 | 前者将 FFN 共享、深度尺度、GQA 与小图像数据迁移一起变，当前证据不能把更少模型参数归到共享专家并移植到基础模型；后者明确在解每题时改权重，“无预训练”不意味着不学习，所测任务不能区分已有 test-time optimization 与新的可迁移推理机制。 |
| `2407.17651` skew-symmetric SpMV、`2407.17499` Sky-Tree、`2407.18110` MapTune | 通用/特定数据结构或硬件编译；未显示相关模型或典型张量执行约束，拒绝用领域名强拉至章节。 |

## 相关修订的定点关闭

| 原榜家族与检查版本 | 处置 |
| --- | --- |
| `2407.11686` CCoE `v1/v3` | [版本史](https://arxiv.org/abs/2407.11686) `v2` 是 `1 KB` 且标 `(withdrawn)`，不再恢复。对照 [v1 §4.1–4.3](https://arxiv.org/html/2407.11686v1#S4) 与 [v3 §4–5](https://arxiv.org/html/2407.11686v3#S4)，共享基座部分、任务与专家选择及组装早已有。`v3` 补训练和参数量、采 100 问的部分 TTFT；未隔离同设备、精度、负载、服务 batching/p95 与等质量专家对照，不支持有别于原 routing 的新 choice，版本修订不计候选。 |
| `2211.10526v4→v5` Castling-ViT、`2406.05981v2→v3` ShiftAddLLM、`2406.07368v1→v2` Linearized LLMs、`2407.11055v2→v3` | 精确 HTML 的核心段落/章节未变；相关设计不重列。使用 [Castling](https://arxiv.org/html/2211.10526v5)、[ShiftAdd](https://arxiv.org/html/2406.05981v3)、[Linearized](https://arxiv.org/html/2406.07368v2)、[Knowledge Boost](https://arxiv.org/html/2407.11055v3) 的当窗事件版本。 |
| [ServerlessLLM `v2`](https://arxiv.org/html/2401.14351v2)、[KIVI `v2`](https://arxiv.org/html/2402.02750v2) | 分别和早前 [OSDI 07-10 开放正文](https://www.usenix.org/conference/osdi24/technical-sessions)的 checkpoint 分层加载/迁移/启动路由，以及 [PMLR 07-08 正文](https://proceedings.mlr.press/v235/liu24bz.html) 的 K/V 不同量化轴、残余窗口、LongBench 与其附录实验对照：这些在正式可公开正文已具备，不因重投 arXiv 改归属。 |
| `2311.07052v2→v3` Capacity Gap、`2406.19146v1→v2` Compute-Optimal、`2407.06023v2→v3` System 2 Distillation、`2407.10499v1→v2` CIBench、`2407.12736v2→v3` CHOSEN、`2407.13759v1→v2` Streetscapes | 精确 HTML 做方法/设定和证据位置对照：有限文字/版本标识修订，无独立影响本窗设计命题的新证据。Streetscapes 元数据明示去重引用。`2407.05750v2` 追加 instruction-tuning 参数说明，未改既有布局对照和作用域。 |
| `2308.16884v1→v2` Belebele、`2406.12839v1→v2` Diffusion Design Space | 前者文档重排与说明补充，并未新增超出既有测试语种/协议的可迁移发现；后者改写训练和采样说明，方差爆炸、宽网络及误差项的主要适用边界与证明结构不变；不把大段文字 diff 当新的机制。 |
| `2405.09597v1→v2` When AI Eats Itself | v1 取官方 PDF，v2 取官方 HTML；两稿已有相同自消费风险和检测/标记综述分组，新增讨论不是受控递归实验。不把 `[ReDiFine]` 的机制归给综述。 |
| `2402.05981v1→v2` browser inference、`2406.17987v3→v4` 多跳推断 | 前者扩大具体浏览器后端/算子诊断，但网络是视觉分类/检测等通用小模型，当前增量不改变大模型部署方案；后者新增只针对医疗科学问题的小样本任务评价，核心通用证据链未单独验证，不借多跳 QA 重新引入暂缓范围。 |

其他实质性修订逐项进日报 §3–4；原 v1 一律不是再发表一次。安全复核仅使用能支持独立评价或缓解条件的内容。
