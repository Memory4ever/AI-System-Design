# Discovery — Daily 2025-03-26

## 窗口与实际原榜

北京时间 2025-03-25，自 UTC 03-24 16:00 至 03-25 16:00（不含）。[可用性 API](https://archive.org/wayback/available?url=arxiv.org/list/cs/new&timestamp=20250325130000)只定位，[03-25 12:52:45Z arXiv CS 原榜实档](https://web.archive.org/web/20250325125245id_/https://arxiv.org/list/cs/new) HTTP 200、解包 4,401,057 bytes、SHA-256 `6b1a4f9c41e854432f30e6f6091db6342a872e9755c0b25090611d10b5382c38`。实页日头为 Tuesday, 25 March 2025；New 785、Cross 86、Replacement 603。日期依公告而非提交，不用 Catchup。当前只完成首批准入，不声称覆盖 1474 项。

## 第一批 arXiv 拟入选

New/Cross 开首以 KV 压缩与消费、低位 kernel、推理调度、跨模态 world/action 与训练蒸馏标题发现。下表这些具名项已读原榜完整题摘，先交独立首批校准，再进入正式证据与 Books。仍要继续其他项目主题与具名必要修订；不把宽榜做成逐项任务。

| 位置与精确稿 | 准入命题与待核 |
| --- | --- |
| New #64 [Curriculum Extraction v1](https://arxiv.org/abs/2503.17494v1) | **拟 2+2+2=6。** Progressive distillation 通常要保存和选老师早期 checkpoint；原文用最终老师隐藏表示随机投影构造渐进监督，再回全模型输出。正式核 sparse parity 假设及语言模型实验是否同时改变预算、算力和收敛质量，不把“小模型也可学”当证。 |
| New #270 [WindowKV v1](https://arxiv.org/abs/2503.17922v1) | **拟 2+2+2=6。** 以连续窗口替代离散历史 token 保留，并让组内层共享被选位置索引但不共享 KV payload。须分开看窗口规律、共享索引代价、实际内存与仅名义 KV 预算；LongBench 均分不证明全可用。 |
| New #624 [Oaken v1](https://arxiv.org/abs/2503.18599v1) | **拟 3+2+2=7。** 动态 outlier 扫描使低比特 KV 代价高；离线定阈值、在线求 scale，再交专用引擎和布局消费者。核模拟／实机、A100 比较、容量和准确度非等量，勿把异构吞吐比作通用 GPU 栅栏。 |
| New #704 [BitDecoding v1](https://arxiv.org/abs/2503.18773v1) | **拟 3+2+2=7。** 缓存低位不自动减少 decode；按 Tensor Core 消费布局组织位段、细化解包流水和异步执行。核单算子、完整生成与具体长上下文的三类分母，绑 GPU/模型和精度。 |
| New #759 [xKV v1](https://arxiv.org/abs/2503.18893v1) | **拟 3+2+2=7。** 不按同 token 的 cosine 相似度合并，而用分层联合 SVD 看主方向，保层专属系数并付预处理、重构和在线状态费用。核共享/个别 rank、近似误差与不同层正确读写；不把相对另一压缩倍率当完全 KV 基数。 |
| New #776 [AdaWorld v1](https://arxiv.org/abs/2503.18938v1) | **拟 3+2+2=7。** 面对观测视频无动作标注，学习限制容量的帧间 latent action，供 AR transition 条件化及少量交互适配。核编码有没有偷带状态/几何、动作可迁移与真实执行合同，以及项目页或早期会议稿是否先公开同核心。 |
| New #782 [Aether v1](https://arxiv.org/abs/2503.18945v1) | **拟 2+2+2=6。** 重建、动作条件预测和目标条件视觉规划共同利用生成轨迹的几何表征，须验证重建监督消融和实际 action 变量；camera trajectory 不等任意机械臂指令、零样本动作成功或因果模型。只用 v1，不把 10 月版补进本窗。 |

两个代表排除（待独立抽检）：New #342 [多模型分类](https://arxiv.org/abs/2503.18076v1)的完整题摘是用多个小分类器一致/不一致触发强 judge，比较任务类别和模型一致率，不是 target 分布保持或 token 验证，但正式排除理由必须核是否真正有新分流边界，不按名称排。New #276 [量子网络数据蒸馏](https://arxiv.org/abs/2503.17935v1)标题明确为量子专用训练，项目阶段暂缓，不把一般蒸馏主题一并排出。New #1 [Constitutional AI 评估](https://arxiv.org/abs/2503.17365v1)只考虑足以归因的防御性安全评估，摘要多组模型与推理模式同时改变，不据分数复述攻击或作模型保证；定点核是否有合适单变量反侧。

## 具名机构条目

- **OpenAI：** [原始 RSS](https://openai.com/news/rss.xml)实取 872,506 B、SHA-256 `96c24d83fa132f60257b27bb6924ecf1fd484a38b44ffeba172a0f76bce6b29c`；本窗两同家族条目是 03-25 11:00Z [Addendum](https://openai.com/index/gpt-4o-image-generation-system-card-addendum/)和 11:05Z [发布原文](https://openai.com/index/introducing-4o-image-generation/)。[作者 PDF](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf)实际 370,666 B、`8b420728f228fc4f56aa3ddbf33d7e29e44d7776a63731428767643400117f29`。拟 **2+2+2=6** 的事件是原生图片生成从概括的产品能力变为正式接入，作者与 DALL·E 区分 AR／Diffusion，并在同套安全路径上分开调用前拒绝、调用后输入门控和生成后输出门控，其边际变化在作者适用的离线评价分两项结果。只能据安全卡核防御性分层与对照，未公开 AR codec、服务级边界或独立质量/安全保证；挑选的示例不视为统一测试。另 10:00Z [Hebbia 采访](https://openai.com/index/hebbia)是单个行业项目的采用声明，待短读实际核心以排贡献，百分比不代表通用工程证据。
- **Anthropic：** [Research 03-27 17:57:42Z 实档](https://web.archive.org/web/20250327175742id_/https://www.anthropic.com/research)解包 353,946 B、`0421cb6f9e568c365926f14bdd8041bbfc4e121ee5c9d003d908e00422f931ad`，初段 `publishedOn` 从 03-27 09:16Z 到 03-13 16:00Z，无本窗。News / Engineering 仍分别待核，不以 Research 页代替。
- **Google：** [Gemini 2.5 官文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)标当地 03-25；初始发布元字段 `datePublished=2025-03-25T17:00:00+00:00`、OG 精确字段一致（网页另有 date-level 03-25、后编辑 03-28）。北京时间 03-26，留 03/27 具体归属复查，不投本窗；其余日级来源未结束。
- **Qwen：** [官方 Blog p3](https://qwenlm.github.io/blog/page/3/) HTML 实档 SHA-256 `2a5b51f2297aa31c00ba3bb0b2e561a6aecdac7110055d7f06fdc14d06fea809`，页内 03-24 00:00:04+08 的 VL-32B 与 03-27 00:00:45+08 的 Omni 夹窗，无本窗卡；不从将来卡片日期改旧稿。
- **DeepSeek：** [03-25 具名发布短文](https://api-docs.deepseek.com/news/news250325/)新增公告口径，不是 [03-24 API 别名更新](https://api-docs.deepseek.com/updates/#date-2025-03-24)或权重文件首次上传。正文称更强和函数调用改善，暂未见同配置可比机制或修复细节；需要核同版卡变化和具体端点兼容说明，不重收已在先的 V3 策略。Research 目录尚未验收。
- **Ai2 表外线索：** [Ai2 32B 官方 release notes](https://docs.allenai.org/release_notes/olmo-release-notes)写 03-13，[官方 03-18 公司新闻](https://allenai.org/blog/fast-company-2025)已经回顾该发布。第三方日历的 03-25 不等新版正文；本日不列，只有具名实质差额才继续。

## 窗内主题与机构入口收尾

- **arXiv 主题二轮。** 同一 SHA 的 New #1–785、Cross #786–871 从实际标题补检训练、并行、GPU/kernel、推理、低位、模型生成、multimodal/世界模型、检索和 Agent；只把潜在命中送到全摘要及必要正文。优先沿以下具体约束找同义命名：variable-length packing/attention skew、heterogeneous model cache、residual visual quantization、modality imbalance、constrained decoding、reference grounding、image/video timestep schedule、trajectory supervision。实际读到的新增试案、两类代表排除和具名 Replacement #1200/1236/1247/1253/1288/1306/1339 版本差分见 [作者证据](EVIDENCE_NEXT.md)。不把全 603 条替换或学科宽榜变为待审队列；当前候选仍待独立回读。目录和已知近期发布不据数量填充。
- **Anthropic。** [Research 04-01 实档](https://web.archive.org/web/20250401051404id_/https://www.anthropic.com/research)和[News 03-31 实档](https://web.archive.org/web/20250331110544id_/https://www.anthropic.com/news)重解析实际 `publishedOn`：前者 03-13/03-27，后者 03-20 16:24Z 与 03-27 09:16Z 夹本窗；[Engineering 04-07 实档](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering)与 [04-25 实档](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering)的技术卡边界为 03-20 及 04-18。保三个官方切片，不称全机构无遗漏。
- **Google。** [Google Research 3 月 Blog](https://research.google/blog/2025/03/)03-21／03-31 夹本窗；[DeepMind Publications p3 原件](https://deepmind.google/research/publications/page/3/)Gensors 03-24 与 QuestBench 03-28 之间没有本窗合范围条目。Gemini 2.5 具名公告精确时标是北京 03-26，不补 03-25。[历史 Research Pubs 实页](https://web.archive.org/web/20250328094057id_/https://research.google/pubs/)按年份不能替代本日列表，缺可定位本日的对应论文卡或同期目录。
- **FAIR。** [官网 p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)出现唯一具名 03-25 [音频模型数据所有权验证刊卡](https://ai.meta.com/research/publications/targeted-data-poisoning-for-black-box-audio-datasets-ownership-verification/)，与 [2503.10269v1](https://arxiv.org/abs/2503.10269v1)同题同作者；arXiv 只有 v1，实际 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.10269) 客户 `arxiv.content`、`findable`、`registered=2025-03-14T02:19:56.000Z`，足以证 v1 已早于本窗，不重列；仅核身份和防御性应用，不展开操作手段。FAIR 主页精选及 Blog p5（03-26 卡在后）不能恢复全部历史研究目录。
- **DeepSeek。** [研究与动态展开数据](https://www.deepseek.com/news/)近窗相邻 01-20／03-25／05-28，现存具名正向为 [0324 技术公告及对应资产](EVIDENCE_NEXT.md#deepseek-v3-0324-03-25-技术公告)；现论文栏目和历史 Research 不同，近月历史回放取得挑战页，不继续该受限入口。缺同期历史目录或具名独立原件时，不以公告反推全机构覆盖。
- **Moonshot。** [官方 Blog](https://platform.kimi.com/blog)及[变更日志](https://platform.kimi.com/blog/posts/changelog)实际读取近窗 02-17 和 04-07 节点。[MoonshotAI 组织](https://github.com/MoonshotAI)与具名 Moonlight、K1.5 旧材料未出现当窗可定日的新正文；不以近期目录展示、当前仓推进或已限流的具名 API 判无新项。
- **Seed。** [官方 API](https://seed.bytedance.com/api/get_article_list_v2)升序、2025、US 本地化，论文 `article_type=1,page_token=20` 15 项、技术 `article_type=2,page_token=0` 17 项。03-24 Dora 与 03-25 RayFlow（ID 252）为实际连续技术卡；RayFlow [原 v1](https://arxiv.org/abs/2503.07699v1)同题、同核实例 flow，实际 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.07699) `arxiv.content`、`findable`、`registered=2025-03-12T02:16:46.000Z` 证早稿。03-25 卡无独立新增有实证的原文；arXiv v2 提交 03-25 06:11:23Z 且实际 Replacement 在北京 03-26 的原榜，不把提交或官方目录时标倒进本窗。技术 Blog 当窗无卡，停止在夹窗。
- **智谱、百度、MiniMax。** [智谱旧 Research](https://www.zhipuai.cn/zh/research)、[现发布说明](https://docs.z.ai/release-notes/new-released)及 [GLM-4 官仓](https://github.com/zai-org/GLM-4#project-updates)的具名 04-14 是后界；AutoGLM 03-31 另有官发，不填本窗。百度 [技术入口](https://ernie.baidu.com/blog/zh/) 现导航限历史判断，具名 [03-16 基础版](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)／[04-25 Turbo](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda) 只证两端。MiniMax [英 Blog](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)实读当前入口，近窗原件为 [01-15 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)／[04-02 Speech-02](https://www.minimax.io/news/speech-02-series)；未获三个机构本日原目录。不得用档案索引返回空、较晚创建或当前列表宣称零命中。待当日具体官文、技术历史切片或具名 release 出现再重开，不重复受限查询。
- **小米 MiMo / 混元。** 前者 Q1 实页只证明此研究线首开源在 4 月，不适用本窗；后者仍按用户要求暂停，不访问或替代，不计覆盖。未用 Catchup。
