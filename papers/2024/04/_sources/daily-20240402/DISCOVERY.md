# 2024-04-02 Daily：发现、归属与筛选依据

报告窗：北京时间 `2024-04-01 ～ 2024-04-01`。复核原件：2026-12-03（+08:00）。这是单日历史恢复，不扫 Weekly、Catchup 或任何暂停源。

## 原公告与停止位置

- [arXiv CS 官方 New 的回放原件](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new)，捕获 `2024-04-02T02:00:25Z`，正文标明收稿 `Thu 28 Mar 24 to Fri 29 Mar 24`、公告 `Mon, 1 Apr 24`。捕获时钟、提交时钟与公告日期不是同一个字段。原件 SHA-256 `3bd3d23cb624c0ac57c35b7643ce6f09e916cae0f468965dbfa1808e33110c55`。
- 页首 `total of 533 entries: 1-533`、`showing up to 2000 entries per page`；三组分别 New 287、Cross 36、Replacement 210（Replacement 从第 324 条起），在同页页尾停。统计的是原公告行，不是工作量、论文家族数或候选数。精确文本来自该快照条目的 abstract；后续证据只引用 arXiv exact 版本或具名作者原件，不读相邻全日以代替日期证据。
- 实际主题窗：CL/LG 查 `language model/LLM, foundation, Transformer, Mamba/state-space, pretrain/distill, LoRA, alignment, long context, embedding`；DC/AR/PL/OS/PF 查 `serve/inference, KV reuse/cache, accelerator, GEMV/PIM, GPU/CPU, quantization, parallelism, energy/latency`；AI/IR/MA 查 `agent, RAG/retrieval, reasoning, uncertainty, layout, ranking`；CV/RO 以 `vision-language, multimodal, (video/image) diffusion, visual prompt, world/simulator, language-action, visual controller` 对原榜主题标题补检。从前述词和语义邻接拿题目，只对相关且不清楚的条目读完整题摘；词命中不是批准。C 组按稳定 arXiv ID 和主题去重，不把其他首选学科都纳入；R 组只核实质修订、警示或设计反证线索，不将每条替换视为新论文。
- Gecko、ReALM 在同一原榜 New；两者 `abs` 的 03-29 是提交行。[Gecko](https://api.datacite.org/dois/10.48550/arXiv.2403.20327) `registered=2024-04-01T02:11:17.000Z`，[ReALM](https://api.datacite.org/dois/10.48550/arXiv.2403.20329) `registered=2024-04-01T02:11:20.000Z`（登记方 `arxiv.content`、状态 `findable`）；用纽约公告/发号规则联合核对的自然日与原榜一致。Day-level 日期取原榜，Google 索引及 8 月正式公开未替代当日正文。对跨工作日只向这些具体材料做日期关联。

## 机构与触发原件

| ID / 线索 | 实际入口、停止点与复查边界 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 与 `site:openai.com` 04-01 近窗定点。唯一明确具名近窗披露为 [免账号使用](https://openai.com/index/start-using-chatgpt-instantly/)，官网标 04-01；产品可达性和启用设置，不见支撑采用的训练/推理/服务或安全实验证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／[News](https://www.anthropic.com/news?subjects=alignment) 时间带：03-25 第三方测试、04-02 研究条目、[04-26 Circuits](https://www.anthropic.com/news/circuits-updates-april-2024)；均不归 04-01。只用于日期定位，不采用进攻性机制。 |
| SRC-GOOGLE-AI | [DeepMind p8](https://deepmind.google/blog/?page=8)/[p9](https://deepmind.google/blog/?page=9) 切到 3 月 SIMA 与 4 月助手相关研究间的历史段，[Google Research 3 月](https://research.google/blog/2024/03/)／[4 月](https://research.google/blog/2024/04/)归档只查邻近条目，4 月早端到 04-09。论文入口只作具名补检；[Gecko 索引](https://deepmind.google/research/publications/85521/)的两个正文出口都指同一 arXiv ID。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Meta Blog 历史段](https://ai.meta.com/blog/?page=8) 和同域近窗主题查询；具名 04-18 [Llama 3](https://ai.meta.com/blog/meta-llama-3/) 不落窗。没有以模型库后来上线的时间替搜索。 |
| SRC-QWEN | [Blog 历史页第 8 页](https://qwenlm.github.io/blog/page/8/)的 03-28 MoE 至 04-02 32B；[32B Blog](https://qwenlm.github.io/blog/qwen1.5-32b/)时间 `2024-04-02 13:33 +0800`。定点核 [base 初始树](https://huggingface.co/Qwen/Qwen1.5-32B/tree/cc39bee3cac5afabfbdcb43b0d1a98c87b409c33)/[Chat 初始树](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/tree/56109b9640fed8747f3fe0e0efa1382d4cd037ab) 的 `initial commit` `2024-04-01T06:19:21Z`/`06:18:43Z`，二者均只列 `.gitattributes`。[base](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main)／[Chat](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main) 后续 `Upload files` 和 README 显示 04-03 UTC，不能以当前模型卡反推 04-01 公网可取。范围限这两仓，不排其他分发工件的另事件。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[VL](https://github.com/deepseek-ai/DeepSeek-VL)/[V2](https://github.com/deepseek-ai/DeepSeek-V2) 作者工件与 [API 更新](https://api-docs.deepseek.com/updates/)早端。VL 的 3 月报告与 V2 5 月公开为两侧具名原件；现行 API 记录早端不抵作完整 4 月目录，仅查所列技术家族。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)可见历史早端 05-29；[官方组织](https://github.com/MoonshotAI)及 `site:platform.kimi.com`/`site:moonshot.cn` 04-01 长上下文/Agent 原件定点无恢复。继续条件：覆盖当窗的可核实原列表或具名同期官方技术文和日期。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问或回填。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方组织](https://github.com/zai-org)和 [发布说明](https://docs.z.ai/release-notes/new-released)的 GLM 架构、工具/推理、训练与多模态相关公开项。当前目录未覆盖 04-01；需要当日同主题索引或具名报告原件，不用现行页面反证。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)和当年作者工件。复查 [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 与 [2024 博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)，请求 `x-tt-locale: US`。论文游标 0/20/40 实返 19/18/10、声明 52；博客 0/20 实返 2/0、声明 31，末页均 `has_more=false`。按 `ArticleMeta.PublishDate` 毫秒换北京时间，49 条可见记录没有 04-01，不能定位其余 5/29 条身份日期；仅实际差额隔离。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)可见段为新发布，[官方仓](https://github.com/PaddlePaddle/ERNIE)当前 README 以 ERNIE 4.5/工具覆盖。定点查 04-01 文心技术条目，并用 [百度年报](https://ir.baidu.com/static-files/aa26913e-2e09-4ca2-be14-ce655b68adac)核 4.0 Turbo 6 月不落窗；当日作者原目录未恢复。 |
| SRC-XIAOMI-MIMO | [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo) `createdAt=2025-04-26T09:31:17.000Z` 与 [官网](https://mimo.xiaomi.com/) 同项目，2024-04-01 不适用。 |
| SRC-MINIMAX | [中文技术博客](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)、[GitHub](https://github.com/MiniMax-AI) 和 [Agent 技术日志](https://agent.minimax.io/docs/techblog)；辨认 04-17 [abab6.5 官方原件](https://www.minimax.io/news/abab65-series)，未恢复 04-01 合同主题的历史目录或具名机制。 |
| SRC-MLCOMMONS | 4 月 1 日报道触发 [主办方 4.0 原件](https://mlcommons.org/2024/03/mlperf-inference-v4/)；其日期 03-27 早于本窗，Llama 2/SDXL 工作负载属于当次 v4.0，不重算。 |
| AI21 Jamba | [03-28 作者公告](https://www.ai21.com/blog/announcing-jamba/) 与 [首发模型卡](https://huggingface.co/ai21labs/Jamba-v0.1/blob/a7db71f55ba79f32933279e54442ee7dd5a258aa/README.md)对应已经发布的架构/权重；仅采用 [当日 exact v1 §6](https://arxiv.org/html/2403.19887v1#S6) 的新实证比较，不重计架构首披露。 |
| Shallow Cross-Encoders | [出版社](https://doi.org/10.1007/978-3-031-56063-7_10)和[作者机构库](https://eprints.gla.ac.uk/312856/)的正式在线首发是 03-22；当窗 [arXiv v1](https://arxiv.org/abs/2403.20222v1) 无独立新对照。 |
| MMStar、Latxa | [MMStar 项目 News](https://github.com/MMStar-Benchmark/MMStar#news) 区分 04-01 论文与 04-02 artifact；[HiTZ 的 01-26 消息](https://www.hitz.eus/en/node/340) 是 Latxa 模型早期披露（1.72M 文档），4 月的 exact-v1 又给 4.3M 文档及新增实验／评价，保留为文本新增证据。 |
| NII | 主题补检找到 [LLMC 04-01 成立公告](https://www.nii.ac.jp/en/news/upload/nii_newsrelease_20240401_en.pdf)；读原说明，175B 是计划，无公开训练、评估或发行实证，不作为候选。 |

没有根据相似新版本号扩大按需入口。OpenReview 的指定暂停材料及不可分等价形式不复核；校准和复核都不采用其结论。

## 分层排除与未采范围

| 身份（原公告组） | 区分能力贡献、主题范围或重复事件的理由 |
| --- | --- |
| 2403.19786、2403.19790、2403.19839、2403.20288、2403.20324 (N) | 医疗/农业具体领域工作；以既有模型做医生建议、手术分类、作物知识等，不作现阶段通用模型/基础设施证据。 |
| 2403.19512、2403.19783、2403.19880、2403.20168、2403.20261 (C) | 量子物理、合金分子、医学成像或分子对接按 AI for Science 范围暂缓；不以跨列 cs.LG/cs.CV 当作准入。 |
| 2403.19792、2403.19841、2403.19930、2403.20005、2403.20014、2403.20134 (N) | 联合小模型训练、推荐补模态、短文本匹配、语言学习、专用 NL2SQL、个性指导各以狭域效果为主。PURPLE 的按 SQL 算子检索演示支持其问题类型，不能由其 Spider 成绩归纳通用检索架构；User Modeling 是用途/问题陈列，无新增状态或执行验证。 |
| 2403.19795、2403.19925、2403.19962、2403.20097 (N) | HRI 的软约束偏好只在模拟用户选择中验特定任务；Decision Mamba 替换 offline RL 序列骨干，未建立语言动作／实体交互结论；小模型 Agent 一项组合 GPT-4 产 SFT 与既有分支/分解，指标不足以区分能力与提示/数据预算；ITCMA 同时组合状态、记忆与交互，未从摘要的 seen/验证跑分识别新增执行契约。 |
| 2403.20047、2403.20230、2403.20287 (N) | 检查通用 OOD 和硬件题目，以稀疏分类的 AUROC 报告、专用 EfficientViT FPGA 和合成因果图像框架为主，不能由题材外推 foundation workload；它们的范围关闭不取决于取得准确首发时刻。 |
| 2403.19805、2403.19833、2403.19868、2403.20016、2403.20109、2403.20142 (N) | 不纳入漏洞攻击/追踪实操、通信对抗、隐蔽行动、分子设计或隐写规避；不转述方法、配方、能力放大或攻击验证。 |
| 2403.20222 (N)；AI21 Jamba 权重 | 早期直接材料见上表。Shallow Cross-Encoders 虽有清晰设计边界，但本次 arXiv 不是首公开；Jamba 权重和技术实验是不同事件。 |
| 2304.14178v3、2310.05737v3、2311.16714v2、2312.10144v3、2402.00786v4、2403.09488v2、2403.12931v2、2403.19591v2 (R) | 按原公告核对应版本；重点看架构图、关键比较、实验人口及纠错说明。MAGVIT-v2 v2→v3 和 YOSO v1→v2 关键图表一致；EMMA 算法标题强调既有 DAgger-DPO，原视觉策略图仍在，未重计新机制。mPLUG-Owl / Croissant / Data-Efficient / Rectifying / Genetic Quantization 的本次信号不足以建立新的设计或纠错命题，不遍历版本史。 |
| 2307.02477v3 (R) | v2 到 v3 的题目/核心比较仍是默认 vs 反事实任务，图注阐明视觉翻转，附录删去若干原细表；不以删节声称新的泛化结果；结论复用仍应留原 v2 对应细表，不将缺表的 v3 当完整替代。 |

三个正向修订对照均在 R 组：LeMa `v3→v4` 同样本数和同训练 token 不混（GSM8K 等 token 表新）；HallE `v2→v3` 不是随名重收（A.8/Table 16 的 LLaVA 1.5 新）；NeuPIMs `v2→v3` 只增基线和边界（实测 A100 和 cycle-level 原型必须分开）。对其余非关切修订不将归档遍历当成必要待办。本窗拟采的 New 项均按 arXiv `v1` 读取；轻查现行官方记录的撤回/纠错与出版角色，不以新版本覆盖本窗结果。

清单之外的大批非关注分类与窄领域条目没有逐份研究；三组记录只作约定主题窗口、定点查漏和去重的支持，不保证全领域召回来。候选文章的正式度、复现、性能和 Books 单独在日报 §3–4 判断；仅以日期／索引失败而不能排出贡献的，仍在 §5 留重开条件。
