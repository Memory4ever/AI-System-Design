# 发现记录 — 2024-03-03 Daily

- 上海自然日窗口 `2024-03-02`，北京时间 `2026-12-03T06:40:00+08:00` 开始核查。历史 Daily 独立恢复，只查每日来源和实际触发的定点来源；不查每周组、不使用 arXiv Catchup、不回看邻日报筛选。所属接力 `ASD-DAILY-2024-0304-RELAY`。
- 暂停的 Hunyuan 与不可拆分材料、OpenReview 具名暂停材料及等价副本、AI for Science 均不恢复。Re-Align 的点名材料是不同的 OpenReview 记录，仅核它的版本和时间。

## arXiv：公告、精确登记切片、标题补检

1. [官方公告和发号日程](https://info.arxiv.org/help/availability.html)与[已存档的官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)均无美东周五／周六常规公告。纽约目标时间仍 EST：前后常规批次周四 20:00 → 北京时间 3 月 1 日 09:00，周日 20:00 → 北京时间 3 月 4 日 09:00。这只是常规日程，不能单独排除调度例外、别处原稿或重要修订。
2. [DataCite 本窗登记查询](https://api.datacite.org/dois?query=registered%3A%5B2024-03-01T16%3A00%3A00.000Z%20TO%202024-03-02T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=10)，`client-id=arxiv.content`、`state=findable`、`page[size]=10`：返回 `meta.total=0`、`totalPages=0`、`page=1`、`data=[]`，无下一页。相同字段的[前一日阳性对照](https://api.datacite.org/dois?query=registered%3A%5B2024-02-29T16%3A00%3A00.000Z%20TO%202024-03-01T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5)返回 `total=907`、`totalPages=182`、`page=1`，首个 ID `10.48550/arxiv.2402.19351`，有 `links.next`；只为确认接口可检出已知非空登记窗，不消化或纳入前一日记录。`registered` 不冒充公告精确时刻，新注册量也不涵盖旧 DOI 实质修订。
3. 官方分类月表补检使用 `https://arxiv.org/list/<category>/2024-03?skip=0&show=25`；`show=5` 返回 400 后改用有效页大小 25，未作覆盖依据。`cs.CL`、`cs.LG`、`cs.DC`、`cs.AI`、`cs.CV`、`cs.RO`、`cs.AR`、`cs.PL`、`cs.OS`、`cs.PF`、`cs.IR`、`cs.MA` 返回分类月表，补检限定第一个可见标题片段（各 25 条，`cs.OS` 只有 7）。月表是 ID 月，不是自然日公告切片，不把片段行数相加或转为逐项审阅队列。主题检索限定 foundation/language model、Transformer/MoE、CPT/SFT/alignment、context、RAG/agent/tool/planning、multimodal/generative models/world model/VLA、GPU inference/distributed training、并行、kernel/compiler、调度。用 `"March 2, 2024"`／`"2 Mar 2024"` 和 `2024-03-02` 查具名论文；只复核有项目相关信号的日期误命中（下节），不把搜索摘要当证据。月表无历史自然日版本流，本步不宣称排尽其他场所首发或所有重要修订。

## 固定机构入口的查法和边界

以来源清单官方入口为起点，检索日对用 `after:2024-02-27 before:2024-03-05`（多取相邻边，只认原文日期）、`"March 2, 2024"`／`"2024-03-02"`／`"3月2日"` 加主题词；每组仅取返回的首页，打开具名的原始发布日期、正文或版本历史核对。搜索词并不代替范围和贡献判断。动态目录或现站没有稳定的 2024 分页时，以可复查日期边界和同机构官方替代入口止，不猜来源当时不存在，不宣称完整站点归档。

| 来源切片 | 入口、查询词与停止位置 |
| --- | --- |
| OpenAI / Anthropic | [OpenAI Research](https://openai.com/research/)、[Sora](https://openai.com/index/video-generation-models-as-world-simulators/)、[Anthropic Research](https://www.anthropic.com/research)／[Models](https://www.anthropic.com/news/models)／[Claude 3](https://www.anthropic.com/news/claude-3-family)。用模型、训练、推理、多模态、Agent、可靠性；无本窗具名技术项；用原文日期关闭 02-15 Sora 与 03-04 Claude 3 的近邻命中，不扫当前日期。 |
| Google / Meta | [DeepMind](https://deepmind.google/research/)／[Google Research](https://research.google/pubs/)／[Meta Research](https://ai.meta.com/research/)；用 Gemini、深度学习、foundation models、图像表示、training、runtime、benchmark。验证了[Gemini 1.5 发布](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)与 [V-JEPA](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)的 2 月边界；定点深入 Re-Align 的检索恢复。 |
| Qwen / DeepSeek | [Qwen Blog](https://qwenlm.github.io/blog/)／[Publication](https://qwenlm.github.io/publication/)定位 2024 Qwen1.5 系列；[DeepSeek Transparency](https://deepseek.com/en/transparency/)／[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)／[DeepSeek-VL release](https://github.com/deepseek-ai/DeepSeek-VL#2-release)用于 2 月至 3 月早期相邻记录。日期限界查模型版本、MoE、多模态、训练／推理；候选线索回源到 Qwen1.5 2 月、DeepSeek-VL 03-11，未见 03-02 项。 |
| Moonshot / Z.ai | [Kimi 平台](https://platform.kimi.com/blog)／[MoonshotAI](https://github.com/MoonshotAI)查 Kimi、长上下文，平台公开目录可定位的原文偏晚；[智谱 Research](https://www.zhipuai.cn/zh/research)／[早期 GLM 组织](https://github.com/THUDM)查 GLM-4、ChatGLM、多模态/Agent，2024 正文例如 [GLM-4 家族报告](https://arxiv.org/abs/2406.12793v1)不落窗；没有具名同期技术原稿信号。 |
| Seed / ERNIE | [Seed 论文目录](https://seed.bytedance.com/en/public_papers)／[成立于 2023 年的 Seed 官方组织页](https://github.com/ByteDance-Seed) 与 [ERNIE 博客](https://ernie.baidu.com/blog/zh/)／[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)／[旧模型目录](https://github.com/PaddlePaddle/PaddleNLP/tree/develop/slm/model_zoo/ernie-3.0)；查模型、语言/多模态、训练和系统，返回偏后来发布或旧模型；只查近邻日期及相关归档线索。 |
| MiMo / MiniMax | [小米法定披露 §AI](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核 2025-04 首个 MiMo，MiMo 来源对本窗不适用。MiniMax [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)查 abab、长上下文、生成/语音/视频；同年最近返回的官方技术事件线索 [2024-08-31 partner day](https://www.minimax.io/news/3-billion-interactions)窗外，不从现目录推断历史全量。 |

## 实际触发及停止位置

### llama.cpp：主线合入，不按当日所有开发活动做队列

[GitHub 主线提交 API](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-03-01T16%3A00%3A00Z&until=2024-03-02T15%3A59%3A59Z&per_page=100) 本窗第 1 页 11 条，单页读完；[近邻官方提交档](https://github.com/ggml-org/llama.cpp/commits?after=22f281aa16f44d8f6ec2c180a0685ff27e04e714+1084)核临界日。部分后续 API 访问返回 403，重要条目用 PR 页面序列化 `mergedTime`、完整 merge SHA/patch 替代。以进入 `master` 的变化作为本窗事件，已公开过的提案不称作首次公开。

| 条目 | 合入 UTC／处置 |
| --- | --- |
| [#5829 IQ3_S](https://github.com/ggml-org/llama.cpp/pull/5829) `bbde6eb2561153aabbdfac5001c690fe00cad639` | `2024-03-02T15:00:51Z`。权重格式可读与数值解释不同；PR 原说明、CPU/CUDA/Metal patch、后来的反例讨论和独立 AVX 修正均是判断线索，不把作者预估或个例数字计为可复现倍数。 |
| [#5806 SYCL 多卡](https://github.com/ggml-org/llama.cpp/pull/5806) `715641391dda1ff9762dc5d99d9a30acce99f2c6` | `2024-03-02T11:49:31Z`（提交者时间 `11:49:30Z`，不是同一字段）。具体 layer/row 分界与设备配置迁移，进入同一候选家族。 |
| [#5820 未知架构错误路径](https://github.com/ggml-org/llama.cpp/pull/5820)、[#5813 Vulkan 检查路径](https://github.com/ggml-org/llama.cpp/pull/5813) | `2024-03-02T13:42:56Z`、`2024-03-01T17:00:00Z`。都是本窗纠错，读相应 patch；前者仅未知标识特定分支，后者仅 GPU/CPU 调试对照，随同家族记录。 |
| [#5795 StarCoder2 支持](https://github.com/ggml-org/llama.cpp/pull/5795)、[#5808 移除旧代理示例](https://github.com/ggml-org/llama.cpp/pull/5808) | `2024-03-01T19:30:47Z`、`2024-03-01T18:00:58Z`。前者增加既有模型的 GGUF 映射／图，不是新架构；后者移除代理脚本，不是新 server 调度机制，未见相关设计反证。二者不作为新事件单独评分。 |
| `ef2cd694c`、`6c32d8c7a`、`9bf297a02`、`cb5e8f7fc`、`da3b9ba2b` | pod 脚本、内部 helper 重构、常规工作流、formatter、既有模型转换依赖补齐。按官方题名/变更类型关闭，不把日切片扩大到逐个 PR 审查。 |

### DeepMind → OpenReview：精确原件未恢复，不能替用后来稿

[DeepMind 目录](https://deepmind.google/research/publications/75635/)显示 2024-03-02，HTML `datePublished` 同日、`dateModified` 在 2025 年，直链 forum/PDF `cHlKB28bjV`；[作者所在图宾根大学小组](https://uni-tuebingen.de/fakultaeten/mathematisch-naturwissenschaftliche-fakultaet/fachbereiche/informatik/lehrstuehle/neuronale-informationsverarbeitung/news/newsfullview-archive/article/new-poster-accepted-at-iclr-2024-workshop-re-align/) 03-20 通告含同一 95 模型／51 指标摘要。目录日期与通告能支持检出，不能确认同口径全文何时无读者限制。定点试 [forum](https://openreview.net/forum?id=cHlKB28bjV)、公开 API 与 [Re-Align workshop](https://representational-alignment.github.io/2024/)，forum 报浏览器验证、API 未返回 note，公开可读的精确 [附件 AmbP95ooKT](https://openreview.net/notes/edits/attachment?id=AmbP95ooKT&name=pdf#page=1)则在摘要写 88/50（且附录口径有过滤），现行链接里另见 80/69；[arXiv v1](https://arxiv.org/abs/2407.07530v1)是 7 月，不作为本窗稿。ICLR [官方日历](https://iclr.cc/Conferences/2024/Dates)的 workshop 决议节点为 3 月 4 日 UTC，会议是 5 月，均不证明该论文实际公开日期。只隔离这一个材料，既不分配候选日期，也不因相关性直接改 Ch66。

未见其他实际触发：MLCommons [v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/)结果在 03-27，官方[规则版本页](https://docs.mlcommons.org/inference/index_gh/)的 Llama 2 70B 延期是提交口径而非结果轮次；[MLSys](https://mlsys.org/Conferences/2024/Dates)通知/开会分别为 2/5 月，[USENIX NSDI](https://www.usenix.org/conference/nsdi24/glance)在 4 月；无具名正式批次落窗。按窗口补检 HELM 与 JAX、TensorRT-LLM、lm-evaluation-harness、Kubeflow、Kueue 的版本／规则／RFC，GitHub 具名 `repo:<repo> (release OR RFC) created:2024-03-02` 每 repo 首响应，均 `total_count:0`、`incomplete_results:false`，搜索不是完整版本证明；无具体重要变更信号即止，不做其他按需来源全扫。

## 窗外和排除

- [Swallow-7b-plus-hf 发行日的模型卡](https://huggingface.co/tokyotech-llm/Swallow-7b-plus-hf/blob/d6120bae983c8d02bdc13737361cef1c68563d6e/README.md)和[平台提交历史](https://huggingface.co/api/models/tokyotech-llm/Swallow-7b-plus-hf/commits/main)：权重存储提交在 2 月 29 日，不能代替当时仓库的可见性；作者卡明确写 3 月 2 日发行，卡提交 `2024-03-02T07:13:48Z`。读 `Model Details` / `Base Model Performance` / `Training Datasets`，同 7B 下有相同测试列，但没有足够训练预算、配比与学习过程的隔离。日本语 commonsense 与部分 QA 上升，其他日语任务如 JSQuAD、英日方向的反方向翻译变化并不一致；英文结果同样混合。不能授权一个 CPT 配比或 tokenizer 选择。保留可复查的发布事实，不以第四月论文替代原卡的增量。
- [LAB v1](https://arxiv.org/abs/2403.01081v1) 与 [Self-Synthesized Rehearsal v1](https://arxiv.org/abs/2403.01244v1) 的 v1 提交标签均 `2 Mar 2024`，但 [LAB DOI](https://api.datacite.org/dois/10.48550/arxiv.2403.01081) `registered=2024-03-05T10:11:36Z`、[Rehearsal DOI](https://api.datacite.org/dois/10.48550/arxiv.2403.01244) `registered=2024-03-05T10:25:38Z`，`arxiv.content`、`findable`。在日程下这两项最早可能是 3 月 4 日晚美东，即北京时间 3 月 5 日 09:00，该下界与登记上界均落北京时间 3 月 5 日；它们是 **3 月 6 日 Daily** 的 arXiv 首公开线索，仅复算归属，不代替异源早稿检查或贡献筛选。常规日程不能当准确公告时分。亦不采用外站将提交日或无关 DOI 错作公开日的引用。
- [#5834 AVX 调用中的 IQ3_S 查表修正](https://github.com/ggml-org/llama.cpp/pull/5834) (`494c87032613e31c0be99b2735e732871f2c4e4d`，`mergedTime=2024-03-02T18:00:49Z`) 和 [#5409 计算取消回调](https://github.com/ggml-org/llama.cpp/pull/5409) (`4a6e2d6142ab815c964924896891e9ab3e050632`，PR API `merged_at=2024-03-02T19:52:25Z`) 为北京时间次日；按需移交 3 月 4 日 Daily，不算本窗变化。

首批独立校准（主会话）：日期必须绑定真实主线合入而非页面标签；IQ3_S 数值兼容和 SYCL 后端执行边界可以同一家族论证；Swallow 无隔离的模型发布对照不得外推；Re-Align 仅在确切落窗／正文绑定后准入。整体复核由非作者在日报 §6 单独记录。
