# Discovery — Daily 2025-03-19

本日窗口：北京时间 2025-03-18；执行：2026-12-02T17:15:59+08:00。只处理本窗，引用其他日报仅用于具名去重和日期。

## arXiv 原榜与首批题摘

[arXiv CS 原榜存档](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)读到完整页面（4,822,614 bytes）；标题为 Tuesday, 18 March 2025，881 New、81 Cross、655 Replacement。序号以下指榜单原序，不是候选排名。首批从 #1–#90 的相关题名以及具名 #795 恢复；完整题摘筛下拟入五项，并把两条明确非增量作为代表性排除。其余相关主题仍待检查。不使用 Catchup、提交日反推或旧 Weekly 作为数据入口。

| 位置 | 材料及日期依据 | 初筛 |
| --- | --- | --- |
| #4 | [Truth Decay v1](https://arxiv.org/abs/2503.11656v1)，榜单与 [DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2503.11656) 03-18 03:26:31Z 同窗；页面 02-04 是提交，不按提交日改归属 | 拟入。单轮无迎合不保证多轮保持；四类多轮反馈和尝试的缓解检验要求把持久性作为独立评价切片；核是否使用真实连贯历史、测了什么，不能把测试表现推广为部署保证。拟 2 + 2 + 2 = 6。 |
| #10 | [MEADOW v1](https://arxiv.org/abs/2503.11663v1)，榜单与 [DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2503.11663) 03-18 03:26:41Z 同窗；02-14 是提交；[Yale 学位目录](https://elischolar.library.yale.edu/gsas_dissertations/1913/)的学位日期不是同核心可读稿日期，[MLSys 列表](https://mlsys.org/Conferences/2025/AcceptedPapers)不另充发布时间 | 拟入。低功耗边缘的主要预算是 off-chip 访存；作者按 token/head 重排访问并对权重打包；可能改变边缘加速器优先优化 dataflow 还是 MAC 的选择。拟 2 + 2 + 2 = 6，不承诺 GPU 收益。 |
| #58 | [reWordBench v1](https://arxiv.org/abs/2503.11751v1)， New；[Meta 官卡](https://ai.meta.com/research/publications/rewordbench-benchmarking-and-improving-the-robustness-of-reward-models-with-transformed-inputs/)目前标 03-17 日期级、无快照可证明当时有可读正文。保留更早正文线索，不把其摘要或当前 PDF 链接当成历史可读证明 | 拟入。基于原题的排序保持变换，分开辨识评分正确与对等价输入稳健，训练时加入一致性再看未见变换；RM 的后训练验收不能只看原题平均分。拟 2 + 2 + 3 = 7。 |
| #90 | [Test-Time Training v1](https://arxiv.org/abs/2503.11842v1)，New；[DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2503.11842) 03-18 03:30:55Z；最新 v2 在窗外，不用将其结论倒灌 | 拟入。冻结 ICL 与按题做一步更新的区别不能只由得分解释；线性 Transformer 的分析把预训练/目标分布对齐与样本数变成适用条件，并以 TabPFN 作不同证据类型的对照。拟 2 + 2 + 3 = 7，不把表格样本结果扩到通用 LLM。 |
| #795 | [FlexWorld v1](https://arxiv.org/abs/2503.13265v1)，New；[Seed 官卡](https://seed.bytedance.com/en/public_papers/flexworld-progressively-expanding-3d-scenes-for-flexiable-view-synthesis) 标 03-17 但其链接正是 arXiv；[作者仓的公式讨论](https://api.github.com/repos/ML-GSAI/FlexWorld/issues/1) 03-18 10:37:46Z 证明当日已有正文读者，仓 `created_at` 03-17 09:02:50Z 不等同仓公开或提供论文 | 拟入。单视角扩展如果只继续改图，不显式维护三维一致性；V2V 补新视图后做几何状态融合，下一轮再从该状态渲染。可能改变生成模块与持久几何地图的责任边界，不是 action/physics 模拟。拟 2 + 2 + 2 = 6。 |
| #3 | [DeepSeek-R1 sentiment study](https://arxiv.org/abs/2503.11655)，读完整题摘 | 代表排除（范围与贡献）。把通用模型用于情感分类、few-shot 扩到 50 并把可读推理当解释性信号；题摘未提供可迁移的机制或独立的推理忠实性证据。无需先求其全球首公开。 |
| Blog | [Google Research 03 月归档](https://research.google/blog/2025/03/)首尾 03-04～03-31；[03-18 DP synthetic data 官文](https://research.google/blog/generating-synthetic-data-with-differentially-private-llm-inference/)全文；[2024 原论文](https://aclanthology.org/2024.findings-emnlp.425/) | 代表排除（旧事件）。并行 private prompt、用 exponential mechanism 作 token selection、public drafter/sparse vector 和固定 batch 隐私分析是 2024 的研究。官文的供给量/训练取舍为研究解说，暂未识别改变旧结论的新机制或更正；Google DeepMind/Publications 覆盖另待核。 |

另外已读 #27 DPO Survey、#42 Diffusion Rich Preference Optimization、#70 SEMCLIP、#77 KV compression 对照的完整榜单题摘：#27 与 #77 摘要都声称额外实证，不能只凭“综述”排除，需定位一个决定是否准入的等预算/反例对照；#42 与 #70 待核与现有批评-修订构造、条件化选择的具体差额。这四条及源组剩余内容尚未关闭。中文来源按每日分组继续；腾讯混元仍暂停、未访问。当前没有正式证据或 Books 修改。

## 四项具名补读

本次重新实取同一原榜并核到 4,822,614 bytes 和四行身份，确保不是附近另一份 CS 日榜。#27 [DPO Survey v1 §IV-B](https://arxiv.org/html/2503.11701v1#S4.SS2) 是作者自己跑的变体对照且有不同起点下的反侧，保窄证据；#42 [Rich Preference v1 §§3–4](https://arxiv.org/html/2503.11720v1#S3) 用评分器决定编辑前后顺序，#70 [SemClip v1 §§2–3](https://arxiv.org/html/2503.11794v1#S2) 用 query-based 区域排序、全局视图及同一视觉信息的对照，保候选。#77 [Key, Value, Compress v1 §5.2/5.4、Table 4 与 §6](https://arxiv.org/pdf/2503.11816v1#page=6) 明写结果采自各原论文；不同模型、GPU、batch、输入输出长度，不同列甚至是 Prefill、TTFT、End-to-End 和 next-token 的不同分母。作者留出未来统一基线，没有本稿新跨方法受控结果；不把汇编的原论文数字抄成独立验证。该项不准入，不从宽榜减少任何其他证据要求。

## 机构范围回查

对公开渠道重新套本日日窗北京时间 03-18（UTC `[03-17 16:00Z, 03-18 16:00Z)`），以下不是邻日结果复用。

- **OpenAI：** [03-20 21:52Z 的 Research 原目录重放](https://web.archive.org/web/20250320215242id_/https://openai.com/research/index/)实际列表可见 03-20 音频发布 → 03-10 的 frontier reasoning，之间无本窗分类条目。[官方 RSS](https://openai.com/news/rss.xml)将已读 1,434 条按 UTC 窗筛出两条：03-18 10:00Z [EliseAI](https://openai.com/index/eliseai-minna-song/)是行业产品采访，未给模型或平台机制；03-18 00:00Z [ChatGPT Business March Updates](https://openai.com/business/learn/new-in-chatgpt-for-work-march-updates-2025/)是使用端产品复盘录像/范例，不是新训练或推理设计。代表范围排除，不评分，不声称 RSS 以外所有文章均无。
- **Anthropic：** [03-19 16:19Z 官方旧 Research 快照](https://web.archive.org/web/20250319161904id_/https://www.anthropic.com/research)实取解包 342,784 bytes，原始 `publishedOn` 最新为 03-13 16:00Z [Auditing hidden objectives](https://www.anthropic.com/research/auditing-hidden-objectives)，已在窗前，历史原件没有本窗 Research 条目。News 与当时未完整合并的 Engineering 等入口仍待确认，不以该快照替代。
- **Qwen：** [官方 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)完整 13,438 bytes，03-24 Qwen2.5-VL-32B 和 03-06 QwQ-32B 两卡夹住目标日，无此切片的入选。
- **DeepSeek：** [官方 API 日志](https://api-docs.deepseek.com/updates/)日期区间 01-20 → 03-24 没有本窗条目；其 Research 及具名工程公开日另核，不用 API 日志代替。
- **Moonshot：** [官方技术 Blog](https://platform.kimi.com/blog)实际历史卡片在 04-07 及 03-03 Muon 技术报告间无当窗；[官方 GitHub](https://github.com/MoonshotAI)的公开旧仓发布索引尚待核，Blog 排除不代表所有仓库没有 release。
- **MiMo：** [小米 Q1 官方文件第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)把第一支 MiMo 开源推理模型及名称归于 4 月，当窗该来源技术线不适用。

## DAPO 具名早公开线索

[作者原始 PDF 的历史全文](https://web.archive.org/web/20250317170615id_/https://dapo-sia.github.io/static/pdf/dapo_paper.pdf) 在北京 03-18 01:06:15 已可读；实际全文 15 页、SHA-256 `6a105a0576a41a73e31eb050434ef07562e1c99b6a12be8e0cd0129174532cee`。据 [同家族定点对照](../daily-20250320/INDEPENDENT.md#dapo-在先正文与同核心去重)，与 03-19 arXiv 事件核心四机制和实验相同，排除 03-19 再报论文首发。这里仅定点借用同一个材料核日期，不拿邻日内容代本日筛选：作者封面 03-17、文件生成字段 03-17 14:10:28Z，不给北京时间 03-17/18 的确切首次公开归属。03-17 日期级第三方解说仅是寻找同期原始公开入口的线索，不作定日证据。待找到可定位到北京时间日的官方原始发布/捕获，仅重开本家族；不提前记作本窗候选或搬动既有日期。

## 同日机构目录与准确停止范围

- **Google：** [Research Blog 2025-03 归档](https://research.google/blog/2025/03/)正文日期卡为 03-31、21、20、18、06、04；03-18 命中是上文已比较的 2024 DP 论文解说。[DeepMind News 第 8 页](https://deepmind.google/blog/page/8/)逐卡看到 Gemini 2.5（03-25）与 Gemma 3 / Gemini Robotics（03-12）夹窗；[DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)实际显示 269 条中的 2024-12-10 至 2025-04-22 切片，最近相关卡为 03-24 Gensors、03-11 Gemini Embedding。Google Research 与 DeepMind Publications 不同，Research 的 [2025 查询](https://research.google/pubs/?type=publications&year=2025) HTTP 200，但输出未形成可定位 03-18 的日期级完整轮次；仍不能证明该目录无相关题目。
- **Meta：** [官方目录第 6–9 页](https://ai.meta.com/global_search/?page=8)实际到约 03-05/04 月至 05 月的卡片区，按卡自身日期判断，不假设全页按日严格排序。第 8 页明确 03-18 的 [SXSW](https://ai.meta.com/blog/sxsw-meta-llama-open-source-innovation/) 是政策与应用演示，[开发者案例](https://ai.meta.com/blog/built-with-llama-writesea-fynopsis-srimoyee-mukhopadhyay-united-states-economy/)是使用既有 Llama 的项目采访，二者核心说明不提供新机制或受控反例，排除贡献。第 9 页 reWordBench 卡是 03-17 日期级，仍不能证更早正文可访问；只保已有候选公告日，不另计事件。
- **DeepSeek：** API 日志夹窗如上。Research 主页的 [官方入口](https://www.deepseek.com/) 返回 HTTP 429（跟随规范跳转）；未绕过或重试被限入口，具名技术 release 需独立核其官方记录。
- **Seed：** [Research](https://seed.bytedance.com/en/research)、[Blog](https://seed.bytedance.com/en/blog)、[Publications](https://seed.bytedance.com/en/public_papers) HTTP 200，HTML 分别 303,083、11,018、369,853 bytes，不能仅凭返回页面壳确认日级历史分页。具名 [Seedream 项目](https://seed.bytedance.com/en/seedream2_0)标 03-11，[同核技术解说](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)标 03-12，均窗前；当前 FlexWorld 项目卡和 DAPO 原稿依上文，不以目录/搜索日期替代更早正文时间。继续核技术历史档和触发的具名工程事件。
- **智谱、百度、MiniMax：** [智谱 Research](https://www.zhipuai.cn/zh/research)当前页实际显示技术卡但未以这份可读页恢复当日区间，仍需具名 release 路径；[百度 Research](https://ernie.baidu.com/research/)与[中文博客](https://ernie.baidu.com/blog/zh/)读到后期 ERNIE 开源和推理研发卡，[Baidu 原发布](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)和[官方发布视频](https://www.youtube.com/watch?v=9JlySFEOVEk)将 ERNIE 4.5/X1 放在 03-16，不能因 03-18 转述重复入选。MiniMax 官方[中](https://www.minimax.cn/blog)/[英](https://www.minimax.io/blog)和 [Agent 技术页](https://code.minimax.io/docs/techblog)已访问；可核[语言 01](https://www.minimax.io/news/minimax-01-series-2) 01-15 与[语音 02](https://www.minimax.io/news/speech-02-series) 04-02，不能把两条不同产品线夹住日期当整个机构零命中，旧仓/目录必要边界仍待核。

## arXiv 第二轮主题查漏

对同一公告的 New/Cross #91–962、Replacement #963–1617 分开做有界标题补检，词组含 KV/cache、基础模型/跨模态、训练和推理并行、编译/通信、偏好与测试时计算、Agent/RAG/工具和 VLA；不以该命中决定准入，也不展开全榜。下列定点实读完整摘要，再核决定准入的正文；作者拟项待非作者核。

- **#404 [CAKE v1](https://arxiv.org/html/2503.12491v1#S4.SS2)，拟 3+2+2=7。** 分层权重很晚才齐；每新增层即重分预算与丢弃旧层尾项，将前缀层选择从「全层生成后再裁」变成分段处理。App. D 的同集是固定可比较排序、单调预算、相同最终分配下的 Top-k 等价，不是任意在线重打分可恢复已丢项。独立准入后核 attention 捕获及工作区、质量反侧和 owner 中已经有的预算层。
- **#532 [RAG-RL v1](https://arxiv.org/html/2503.12759v1#S3.SS2)，拟 2+2+2=6。** 固定每题 gold passages，控制训练中干扰文档数量，分开检验 difficulty 排序与样本混合；Table 2 中 MuSiQue gold-only 的 citation/joint F1，min-max shuffled 89.89/77.87 高于有序 86.81/77.37，不采作者「全面最好」。不证明检索缺 gold 时可补、可直接降低真实 retriever SLO。
- **#645 [Video NeMo v1](https://arxiv.org/html/2503.12964v1#S3.SS2)，拟 2+2+2=6。** 相同训练样本身份下，一组 rank 可各取不同云存储 shard 后 all-gather，替代各 rank 重复下载；Fig. 10 的短序列 FSDP 与长视频 TP/CP/FSDP 不是同取舍。核跨机搬运、batch 语义和峰值显存，不把全文栈的一组峰值归给 I/O。
- **#458 [MoECollab v1 §5.1](https://arxiv.org/html/2503.12592v1#S5.SS1)，拟排除。** 宣称协作专家可省通用 LLM 计算；公布的 forward 则逐个运行分类专家的 encoder 后 pad 并加权类别 logits，而非 top-k 稀疏语言模型路径。不能把分类对照作为跨机构、每 token 稀疏训练/服务的贡献。#167 完整摘要为领域 feature generation 的现有推理方法综述，未提供链路改动；#183 为视频物体像素关联、分割与关键点，摘要未建立生成基础模型或闭环世界状态贡献。
- 仍需定点继续：New #319 只判断不涉及攻击机制的偏好噪声对照是否有独立证据；#489 的结构事实与推导对照、#502 的运动/主体评分混杂、#860 的 edge 网络仿真适用性、#880 的路径可行性与真机范围；所列 Replacement #1070/#1341/#1363/#1424/#1473/#1528 须先查确切版本差，不当新首发。明确范围外的遥感/医疗等只记主题边界，不建全文队列。

## 官方可读范围增补

- **Seed：** [2025 论文目录 token=20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)及[类型 2 技术目录首块](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0)用公开页面同款 `x-tt-locale: en` 实得数组 15/17 条，40,489/33,757 bytes，SHA-256 `4065107a17b3b9e47bfd513dcc004c373d86b2d321a5b4a45d2300e41e4c938e` / `ea0f0d9840d82dee4de9adae0cab02b3c448a18d1b5fb09564e3ca45901d9ba7`。`ArticleMeta` 明示 ID 186 Hyper-Connections 为 `1742227200000`（北京 03-18），ID 200 FlexWorld 卡标北京 03-17；有序技术列表 03-12／04-14 间无本窗卡。ID 186 指向 [既有论文](https://arxiv.org/abs/2409.19606)，不是同窗新文章机制；v3 的 03-18 UTC 提交不能替代次日官方榜的公开归属。DAPO 最早正文边界仍按上节，不用现行站卡日期填空。
- **Moonshot：** [Moonlight Releases](https://github.com/MoonshotAI/Moonlight/releases)实际无正式条目，结合上文当日博客切片停止；不声称所有主支历史；没有新具名触发。
- **DeepSeek：** [DeepSeek-V3 正式 release 列表](https://github.com/deepseek-ai/DeepSeek-V3/releases)的唯一 `v1.0.0` 说明目的为 archive/DOI，非本窗；可查范围仅此与 API 日志，Research 429 不重试，不以直接 release 路径替代 Research 覆盖。
- **Anthropic：** [官方 News 的同期可读列表](https://www.anthropic.com/news?subjects=alignment)正文在 03-19 两条政策/评测与 03-13 Token-saving API 之间无 03-18 文章；本报告仍以实际历史 Research 快照为主。[当前 Engineering](https://www.anthropic.com/engineering)目录默认首段不覆盖目标日；保留需要当期原件的边界，不能从现代目录首页推零。
- **智谱：** [当前 GLM-4 具名官方 Releases](https://github.com/zai-org/GLM-4/releases)不显示本窗发布；[官方 API 新发布](https://docs.z.ai/release-notes/new-released)可读日期最早 2025-09-30，不能代 3 月 Research。聚焦 GLM 家族的当期检索仍未取得可复查的 03-18 官方日级目录，不据标题命中声称无发布。
- **百度：** [PaddlePaddle/ERNIE 的正式发布](https://github.com/PaddlePaddle/ERNIE/releases)目前唯一显示 06-30 的 ERNIE 4.5 开源正文；官方仓的当期里程碑为 6 月，和上文 03-16 服务端发布不是同一事件。没有 03-18 固定公开原文，不将 06-30 的 MoE 细节前置给 3 月官宣。
- **MiniMax：** [中文研究列表](https://www.minimaxi.com/blog)实际重定向至中文 Research，展示的知识卡跳转从 2025-01-15 直接到 10-27（显示卡切片，不声称完整）；[MiniMax-01 正式 Releases](https://github.com/MiniMax-AI/MiniMax-01/releases)当前明确无正式条目。近窗定向检查未找到新技术原件，不把当前列表或无 release 作为所有语言/语音/视频渠道的零命中。

## 第二轮主题补查和六个版本差

以下是主题范围内的具名跟进，须独立校准；只为命题确定必要原件，不扩大全榜。

- New #319 [CNRPO exact-v1](https://arxiv.org/html/2503.12301v1#S6)：仅拟核防御性评价中的偏好噪声混杂、可观测标签与真实人评差异。作者结果基于合成/代理标签，不能支持普遍去偏；不采用其操作性做法或复现实验。拟 2+2+2=6，仅限可独立审阅的安全评价命题。
- New #489 [Logic-RAG exact-v1 §III–IV](https://arxiv.org/html/2503.12663v1#S4)：同场景只给模板事实仍比无外部事实高，给显式推导又改变响应；C2 大模型与独立推导结果相同，不据此分给 reader 一份额外因果收益。C3 的 0.69/0.72 是一组合成问答，只支持事实 producer/规则 consumer 分开验，非车辆控制。拟 2+2+2=6。
- New #502 [MagicID exact-v1 Tables 2–3、§5](https://arxiv.org/html/2503.12689v1#S4.SS3)：从安全评价角度只看在视频自动评价中主体一致与运动代理并非同一量尺；混用训练相关代理、有限单主体且不提供真实人物复制、授权或检测的独立保证。仅据任务和代理对照不能增加项目的可迁移知识，本轮拟范围/贡献排除；不采用身份复现机制。
- New #860 [Wireless DMoE exact-v1 §IV–VII](https://arxiv.org/html/2503.13421v1#S7)：将 gate relevance 与无线 channel/allocatable bandwidth 一起纳入选路，区别于固定链路上只看 gate；论文的 QoS 是 gate 条件，能耗使用 8 设备及指定无线衰落模型，不能当实机 GPU collective 性能。第一组是完整 8B 模型间选择，第二组 Mixtral 8×7B 才是内部专家，须分别读。拟 2+2+2=6。
- New #880 [MoManipVLA exact-v1 §3/4](https://arxiv.org/html/2503.13446v1#S4)：固定基座 VLA 的 waypoint 不直接成为移动机械臂的执行动作，另由路径层根据观测与关节约束协调车体位置。受控仿真有事实 mask 对照，真机 Table 4 每任务仅 10 次且开门为 1/10，另需示范微调，不把该结果称零样本部署或安全认证。拟 2+2+2=6。

本日六个 Replacement 在 [官方日榜快照](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)直接提取精确 HTML 链接，分别读受影响方法、实验及限制，对照紧邻旧版。不使用更晚版本，也不为证明无变化读无关附件：

| 原位置／精确新旧版 | 差额及拟处理 |
| --- | --- |
| #1070 [DSI v5](https://arxiv.org/html/2405.14105v5) / [v4](https://arxiv.org/html/2405.14105v4) | §2–6 和相关附录的抽取差额为感谢与机构归属更新，调度证明和模拟数字未变，不重开；不由此替代原事件审阅。 |
| #1341 [Adaptive Batch v2](https://arxiv.org/html/2412.21124v2#S4) / [v1](https://arxiv.org/html/2412.21124v1#S4) | v2 把省略 Adam bias correction 提到更新式介绍，v1 紧接公式已有完全相同限制；DDP 结果搬位、文中设想扩到 JAX 不是新增实现，未发现改变现有理论范围和 FSDP 实验结论的必要差额。不重开。 |
| #1363 [Journey v2](https://arxiv.org/html/2501.12486v2#S5.SS2) / [v1](https://arxiv.org/html/2501.12486v1#S5.SS2) | 独立复核纠正初筛：v1 已有 §5.2/Fig. 2、近似 Taylor 与固定 tokens/step 等条件。v2 更新部分累计量和索引记法，两版主要命题与证据一致；没有新增的界或实质更正，不重开。 |
| #1424 [Drop-Upcycling v2](https://arxiv.org/html/2502.19261v2) / [v1](https://arxiv.org/html/2502.19261v1) | §2–6/App. A、B 增可追溯性链接；`moe-recipes` 1.0.0 旧版已有。未见重初始化流程或评估/实验主张变更；未宣称运行这些实现，不重开。 |
| #1473 [PLADIS v2](https://arxiv.org/html/2503.07677v2) / [v1](https://arxiv.org/html/2503.07677v1) | 确切 HTML 中 §§2–6、App. A 开头的实质方法和实验可见文本相同。不能用 7 月 v3 的 camera-ready 更新倒推；本窗未识别机制、事实纠错或新增实验证据，不重开。 |
| #1528 [HybridVLA v2](https://arxiv.org/html/2503.10631v2) / [v1](https://arxiv.org/html/2503.10631v1) | 主要展开 related work 与重编号，v1 已有 2.7B CLIP/Phi-2 和两种生成；Methods/Experiments 的这两个技术主体和 RLBench 作业未变。保 v1 原归属，不由本次重发重复进入候选；若有改变安全/实验解释的确切段落再定点开。 |

## 后界原件及终止范围

- **Anthropic：** 改用 [03-19 12:46:35Z News 实档](https://web.archive.org/web/20250319124635id_/https://www.anthropic.com/news)（HTTP 200、101,325 bytes、SHA-256 `bc1862e89a37be7bb645bb42421ef26d4f51ce92fca93d9fe6acc69fb40ea34b`）和 [03-19 12:15:22Z Engineering 实档](https://web.archive.org/web/20250319121522id_/https://www.anthropic.com/engineering)（200、71,115 B、`93be27018c4888e189b267d1276bea06daff064ca1eac2aa4485273c5a64c7d9`），两者已跨北京时间收窗。News 的实际卡片 date 最新为 03-13 API token-saving，往下为 03-06 Console 与旧文章；不取标日期缺失的 featured 作为窗内。Engineering 的 `publishedOn` 卡为 2025-01-06 SWE-bench、2024-12-19 Building Effective Agents 和 2024-09-19 Contextual Retrieval，区分 2025-03 编辑时间与 `publishedOn`。与上文可复原的 Research 档一起覆盖实际原目录；不声称站外文章无遗漏。
- **Google Research Publications：** [窗内 03-18 09:37:40Z 快照](https://web.archive.org/web/20250318093740id_/https://research.google/pubs/)和[窗后 03-20 20:01:51Z](https://web.archive.org/web/20250320200151id_/https://research.google/pubs/)均实际取得首页，33,523/34,888 bytes、SHA-256 `a29cfcf689b02fd8cab8463bf9c77ea7f189dea09b09dd8fc555576aba5f0208`/`f7b96ddcdb1eafc76c17dc5c52cfa6c7eee3343270116fc6a6f453f1eb5fe5ae`，各 15 个具名 href。窗内目录里的 [Sufficient Context](https://arxiv.org/abs/2411.06037v1)原稿先于本窗；晚档出现的 [BRIDGE](https://arxiv.org/abs/2502.00330v1)、[TokenFormer](https://arxiv.org/abs/2410.23168v1)、[Keep Guessing](https://arxiv.org/abs/2410.15466v1)、[SSDTrain](https://arxiv.org/abs/2408.10013v2)也已有更早精确正文；翻看新增标题未当论文发布。医疗、XR 和广告审核局部应用等不作为本项目通用设计突破。首页为展示轮次而不是逐日顺序；只能复核实际两个首页、Blog 和 DeepMind Publications 切片。若可取得 Research 本日完整列表或已具名新正文，仅重开本源受影响项。
- **NeMo Curator 具名查重：** [NVIDIA 作者官方文章](https://developer.nvidia.com/blog/?p=97031)网页肉眼标 Mar 18，但原 `article:published_time` / `datePublished` 均为 `2025-03-18T19:22:51+00:00`，即北京 **03-19 03:22:51**。不入本日 03-18 窗；这是 Curator 的 CPU/GPU 批流对照，和本日报已核 NeMo 论文的 DiT 结构不同。下一授权窗口以原文章/同作者早稿核差额，不改既有候选。
