# 2024-04-06 Daily 来源发现

检查时间：2026-12-03T10:50:15+08:00。只处理 2024-04-05 北京日，即 UTC `[2024-04-04 16:00, 2024-04-05 16:00)`；不使用 arXiv Catchup，不恢复腾讯混元或用户暂停的 OpenReview 路径及其不可分等价材料，不扫每周来源，不改变已有候选的日期。

## 公告、范围和停止点

[arXiv CS 原始列表归档](https://web.archive.org/web/20240405043353id_/https://arxiv.org/list/cs/new)捕获 UTC 2024-04-05 04:33:53（北京时间 12:33:53），三组均为 Fri, 5 Apr 24：New 339、Cross-list 39、Replacement 235。原 HTML SHA-256 `2defd92f6878d5a6a89e0f9d408a2c2bef1c5d05ec39e853cc6684d572d694b2`；终止于第三组页尾。按 [官方公告日程](https://info.arxiv.org/help/availability.html)纽约周四晚的批次与北京周五同日；捕获时刻与论文提交时刻都不冒充逐篇公告时刻。

从同一 CS 榜三组按 subjects 和语义题族投影，不将 613 行视为待逐项闭环。`cs.CL/LG/AI` 用 language/foundation model、Transformer、attention、PEFT、表示和编辑、train/quantize、校准、推理和数据混合；`cs.DC/AR/PL/OS/PF` 用 accelerator、memory、compiler/kernel、throughput、replication、runtime 等；`cs.CV/RO` 用 vision-language、视频/点云表征和生成、diffusion、world model、VLA/场景规划；`cs.IR/MA` 用 RAG、retrieval、memory、Agent/协作。按同义标题补看硬件/CXL、MCU、有限 theory 和时序生成等不写 LLM 的具体命中。标题相近或不明就读完整题摘；候选才按精确 HTML/PDF 读取方法/关键对照；按 ID 和家族折叠，不用搜到的提交日期重新排候选。如需按原榜回放，可用项目运行缓存中 `find-board.rb 2024-04-05` 取得上述公开 URL、散列与分组计数，`board-rows.rb <快照> <arXiv ID…>` 还原特定条目的完整官方题摘。

首批 PiSSA、ReFT、Equal-Info、W4A4、单卡复制、MCU、RCE、CEF、ReaLMistake 连同来源/范围排项由非作者校准；补批只扩大到题摘所得的具体主线机制。安全、医疗/科学应用与版权/隐私关联材料只记录筛选身份或可分的防御证据边界，不保存攻击、复现或可操作资产。作者冻结为 23 个 New 独立正文家族及 9 个重要修订家族；不重数作者仓、机构卡、会议状态、同一论文跨分类及更新后的机构目录。

## 代表性排除与首公开复查

| 身份/分层 | 本次处置和限界 |
| --- | --- |
| New `2404.02929/02937/02944/03023/03208/03618` | telecom/交通/结构监测、健康、临床模型主要是领域应用或 AI for Science 暂缓；不经多模态或评估节点重新纳入。 |
| New `2404.02947/03019/03085/03226/03245` | 逐通道 PTQ 证据主要用 ResNet，GeoT 针对图网络流，Talaria 主要评估通用调优 UI 使用，INSPIRIT 与 CXL 面向通用 HPC DAG/共享内存而无本窗大模型运行机制增量；不同于明确测试小型 Transformer live-set 的 02945。 |
| New `2404.02928/03027/03411`；Replacement `2403.03149` | 有安全/攻击信号到具名识别为止；不采用攻击方法、资产或数据提取细节。未给现有项目新增而可独立采用的防御结论；同平台或指标的相关内容不绕开边界。 |
| New `2404.03192/03543/03622` | TREC rank、公榜编辑和 2D 网格 prompt 切片主要增加某类比较。未确认独立改变模型/运行系统设计的协议、混杂纠正或推理机制；不据局部名次或可视化暗示理解。与 03471 的模板构造误读反例不同。 |
| New `2404.03336/03398/03413/03414` | PBRL 集中于传统控制任务/搜索；video summarization 的字幕教师和 regression 证据限剪辑任务；MiniGPT4-Video 是帧映射/字幕支持的扩展，表中外部基线训练量不同；LM-guided CoT 以小模型生产 rationale 的两 QA 结果尚未分离生成/消费者预算，不外推黑盒总体节省。 |
| New `2404.03565/03623` | 个性化 LoRA/贝叶斯搜索或用图接口汇总事实探针，题摘未见足以改变跨任务 adapter 门槛或从表示关联提升为行为因果的证据。 |
| Cross-list `2404.02254` | 同 ID 已在 [4 月 4 日公告](https://web.archive.org/web/20240404213247id_/https://arxiv.org/list/cs/new) 可见；再出现不是首公开。只核原事件，不移归属。 |
| Cross-list `2404.03204/03541/03647` | 局部语音生成/医疗影像/控制工程问答不把评估或安全表扩大为所有模型/控制机制。语音身份相关技术与数据不采用。若内容明见窗外或无具体主线增量，不追不改变处置的日期。 |
| OpenAI [Klarna](https://openai.com/index/klarna/) | 04-05 RSS 的客户案例，实际内容为产品应用与业务量，未提供可比模型训练/架构或可归因的后台系统数据，不计候选。 |
| [Sailor released model](https://sail.sea.com/blog/articles/54) 与 [03-04 旧模型卡](https://huggingface.co/sail/Sailor-0.5B/blob/a64acc585e8f76bb055eeb2ebbda6dab03db7159/README.md) | 04-01 作者公告与更早卡片说明 regional CPT 及 token 量，未披露入选命题的代理拟合方法和对照。本窗只收 [2404.03608v1](https://arxiv.org/html/2404.03608v1) 首次可核的 §2.3/§3.2 具体设计；[本窗卡片](https://huggingface.co/sail/Sailor-0.5B/blob/8699e471d81452807741f896baa12c57ddbc207f/README.md) 附同 ID，不另计一项，也不以 Git 提交确仓库权限。 |

## 有界版本差分

只重核已经命中主线且有具体设计变化可能的精确 revision；日期以三区公告为主，具体 [arXiv versions](https://arxiv.org/abs/2311.08252) 栏只辨修订编号。重要差分见主文 §4，不重评分或重记首版；转换 HTML 的目录/页脚/引用变化不当论文内容。

| Replacement | 对应原件与本次处置 |
| --- | --- |
| [2302.01925v2](https://arxiv.org/html/2302.01925v2)、[2311.03301v2](https://arxiv.org/html/2311.03301v2) | 分别定点比较旧版文本任务配置与质量数据段，接受新序长/峰内存证据和数据属性/损失探索。旧谱编码和 Ziya2 续训机制不重入，不采科学任务。 |
| [2311.05698v3](https://arxiv.org/html/2311.05698v3)、[2311.08252v2](https://arxiv.org/html/2311.08252v2) | 原版已含基本路径。只处理同总 combiner 宽度消融和 REST 新 draft LM/数据预算对照；单场景明显反例须保留。 |
| [2311.09579v2](https://arxiv.org/html/2311.09579v2)、[2312.01037v3](https://arxiv.org/html/2312.01037v3) | 只处理新增 RTE/SNLI 与 PGR 的弱/强基线和配对读出，保不同设备/位置/人口不能拼同一指标。 |
| [2404.02132v2](https://arxiv.org/html/2404.02132v2)、[2310.00492v3](https://arxiv.org/pdf/2310.00492v3) | ViTamin v2 仅新增骨干/GeGLU/宽度与 norm 消融；2310.00492 exact v3 p. 6/Table 3 比 [旧表](https://arxiv.org/html/2310.00492v2#S5.SS1) 新加 Mistral 并收窄被支持的显著层段。 |
| [2401.18079v3](https://arxiv.org/pdf/2401.18079v3)、[2403.01216v2](https://arxiv.org/html/2403.01216v2) | KVQuant 的 per-matrix/per-vector Q-Norm、Table 11 口径和有限长文困惑度诊断在 [v2](https://arxiv.org/pdf/2401.18079v2)已有，不能当该日实测 10M 质量；conformal 原理不变，显式写开的经验频率区间/熵条件未出新保证。 |
| [2404.01616v2](https://arxiv.org/html/2404.01616v2)、[2404.02060v2](https://arxiv.org/html/2404.02060v2)、[2404.02421v2](https://arxiv.org/html/2404.02421v2) | 分别核 FLEURS/翻译题名与表的口径、极端标签 shot 任务/提示表以及附缀词分词方法和表，未发现超出原方法或受测人口的新的采用依据。不是重做较早日报。 |
| [2404.01663v2](https://arxiv.org/pdf/2404.01663v2)、[2401.17377v3](https://arxiv.org/html/2401.17377v3)、[2402.13729v4](https://arxiv.org/html/2402.13729v4)、[2306.08103v4](https://arxiv.org/html/2306.08103v4) | CMAT 精确两 PDF 对照主要是仓与脚注指针，非受测能力/反馈更改；Infini-gram 增网站/API 地址，未见同版性能合同变化；两生成项关键方法/评价没有新结论。 |
| [2403.18802v3](https://arxiv.org/pdf/2403.18802v3)、[2403.07648v2](https://arxiv.org/html/2403.07648v2) | SAFE 仍不把众包分歧子集说成总体，原始基准和评估者用途已在 [前一版本 / 前一日](../../04/README.md) 限定；数据中心分析的核心表/图未因版注变化成为新增 workload。 |
| [2311.09783v2](https://arxiv.org/html/2311.09783v2)、[2312.15166v3](https://arxiv.org/html/2312.15166v3)、[2403.04182v2](https://arxiv.org/html/2403.04182v2) | 污染对照重排已有统计，未独立认证真实成员；Solar SFT ablation 局部单项更改不改变已有深度扩展判断；Metric-aware decoding 改写损失与计量说明，有限 MBR 核心结果既有，未新增系统约束。 |
| [2007.06257v2](https://arxiv.org/html/2007.06257v2)、[2304.07235v4](https://arxiv.org/html/2304.07235v4)、[2309.04077v4](https://arxiv.org/html/2309.04077v4) | 看了对应深度 LSTM 的 WMT、掩码 Potts 模型结论、室内导航图与 planner 人口；重排/发表样式不等新可复用验证，未把局部理论直接重写成通用机制。 |
| [2312.01987v2](https://arxiv.org/html/2312.01987v2)、[2312.10170v3](https://arxiv.org/html/2312.10170v3)、[2403.13433v2](https://arxiv.org/html/2403.13433v2) | SparseFormer 段落拆分、分割与 CLIP 结果表已有主要对照；UINav 新显式 limitations 不采攻击/跨权限路径；AgentGroupChat 在角色模拟分层的指标不足以重写一般生产 Agent，拓展人口不等机制。 |
| `2308.11432v5/2310.04621v2` | 相关综述和使用者访谈修订，没用成新机制。停止于版注/变化的相关章节，不做完整旧本重评。 |
| [2310.02003v4](https://arxiv.org/html/2310.02003v4) | 本地 PDF 提取不全后用返回正文的两份精确 HTML；与 [v3](https://arxiv.org/html/2310.02003v3) 对比，仅 v4 新增 HumanEval pass@1 结果。几组长代码库测试、人工对照等已见于 v3 附录，不能将整个近版评价归于本日；只处理良性、隔离的评估差分。 |

## 每日机构与具名补检

| 来源 | 原日期口径、查到哪与停止理由 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 按 `pubDate` 转 UTC+8，04-04 `08:00` fine-tuning API，04-05 `08:00` Klarna。阅读个案核心；没技术机制或对照，不作实验。 |
| Anthropic | [Research/News](https://www.anthropic.com/research)、[Alignment](https://www.anthropic.com/news?subjects=alignment) 按可见历史卡片定界并具名 04-02 Claude 可靠性内容；目标日前后限定公开研究帖查询未取得额外项。未从演示页或安全材料反推发布。 |
| Google | [DeepMind p8](https://deepmind.google/blog/page/8/) 与 [p9](https://deepmind.google/blog/page/9/)；[Google Research Blog](https://research.google/blog/) 3 月末/4 月首的缓存，以及 DeepMind 论文 p5 定点日期标题。04-05 的量子力场/生物分子主题仅按未启动的 AI for Science 排除；Mirasol3B 的准确修订证据用 arXiv，不按 Google 项目之后的索引日重计。 |
| Meta | [Research](https://ai.meta.com/research/) 与 [Blog p8](https://ai.meta.com/blog/?page=8) 的 SceneScript/OpenEQA 邻界；具名模型、表示和训练题族用本窗原榜并核论文作者身份，不把跨域目录查询当全量档案。 |
| Qwen | [32B 原帖](https://qwenlm.github.io/blog/qwen1.5-32b/) `2024-04-02T13:33:00+08:00`。Hub 按两个确定 ID 查：Base LICENSE `5e391800…` 04-05 18:36:46 BJT、README `cefef80d…` 19:30:24；Chat LICENSE `9e33d6ae…` 18:36:02、README `0b1785d8…` 19:33:49，当日更早的 `12ff7e0…` 是 01:06:27 的 README。Base 旧 `3ec1676c…`/新卡仍写 research，Chat 前后均写 `tongyi-qianwen`；用 `resolve` 核精确 LICENSE，而非 `/main` 当前文字。未证明实际有效或访问改变，见 §5。 |
| DeepSeek | [更新日志](https://api-docs.deepseek.com/updates/)、[DeepSeek-Math](https://github.com/deepseek-ai/DeepSeek-Math) 与[V2](https://github.com/deepseek-ai/DeepSeek-V2) 名称和历史前后界；04-05 目录不在可恢复切片，不能填“无论文”。 |
| Moonshot | [Platform](https://platform.kimi.com/blog)近端不够；[组织查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A%3C%3D2024-04-05&per_page=10) 返回 6 个，通过 `since=2024-04-04T16:00:00Z&until=2024-04-05T15:59:59Z&per_page=10` 依次对 Cookbook、API、两个 Koishi 仓和项目站查提交端点，未得到有效列表，不能将空回包标作零。 |
| Z.ai | [研究目录](https://www.zhipuai.cn/zh/research)与[平台更新](https://docs.z.ai/release-notes/new-released)可见旧端不足，GLM-4 / CogView3 边界；原榜的 AutoWebGLM 是同窗论文，不据后到实现仓的日期倒排。 |
| Seed | [2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) `x-tt-locale: US` 实返 19/18/10（tokens 0/20/40，`next_page_token` 终止，total 52）；[博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 2/0（0/20，total 31）。`ArticleMeta.PublishDate` 13 位毫秒字段明确转 UTC+8，论文末页卡 75（03-20）与 74（04-09）邻接目标日；已回包零窗卡，不推回包缺失零条，也不将卡日当论文公开日。 |
| Baidu ERNIE / MiMo / MiniMax | 分别以 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)＋[2024 Q1 原件](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)、[MiMo 首代报告](https://arxiv.org/abs/2505.07608)、[MiniMax 英文博客](https://www.minimax.io/blog)＋[官方仓](https://github.com/MiniMax-AI) 定点比对。ERNIE 和 MiniMax 仍缺该窗目录；MiMo 是 2025 新世代，不以入口响应失败作为不适用。 |
| 补检 Cohere / llamafile | [Cohere 官方 blog](https://cohere.com/blog/command-r-plus-microsoft-azure)公开日期 04-04，品牌首帖 [X](https://x.com/cohere/status/1775878850699808928) 的 ID 时间核在北京 04-04 21:31，故窗外，模型文件上传或之后报道不重写。具名 [llamafile 0.7](https://github.com/Mozilla-Ocho/llamafile/releases/tag/0.7) 为 03-31，后来 [4 月进度稿](https://hacks.mozilla.org/2024/04/llamafiles-progress-four-months-in/)不是本窗 CPU kernel 新发布。 |

不按推荐和学术搜索全站横扫，只用命中官网和定点作者仓核对归属。可恢复原件和终态限制见 [本日日报](../../06/README.md) §2/§5。
