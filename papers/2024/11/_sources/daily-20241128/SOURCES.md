# 2024-11-28 Daily：来源与准入

本次只检查北京时间 2024-11-27 日期窗。执行：2026-12-02 +0800。未读旧日报、周报或 Catchup 反推池；检索不用于给原件定日或证明全网召回。

## 日期锚点与停止点

- [arXiv 原始 cs/new 页面，Wayback 20241127030628](https://web.archive.org/web/20241127030628id_/https://arxiv.org/list/cs/new)：HTTP 200；`rel=original` 为 `https://arxiv.org/list/cs/new`，`Memento-Datetime: Wed, 27 Nov 2024 03:06:28 GMT`，页面原 bytes SHA-256 `ca90fda95b03b41e6095d11ca537f6450fa22297c431070516df3e459aec1d5b`。页眉 Wednesday, 27 November 2024；New 462（#1–462），Cross 53（#463–515），Replacement 270（#516–785），均显示完整。785 是宽目录原始位置数，不是项目题摘池。
- 按[公告日程历史版本](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，11-26 美东晚的公告对应 11-27 新列表；EST 20:00 换算北京时间翌日 09:00。归属依据是公告页、段位和日期规则，不是提交日、快照抓取时刻或假定精确上线时间。美国假期相关的下一批不移入本窗。
- 在原页按 ID 去重，以 `cs.CL/LG/AI` 的语言模型/预训练、PEFT、上下文、MoE、生成、验证器与 Agent，`cs.DC/AR/PL/OS/PF` 的 LLM serving、GPU/内存、权重与 KV、通信、并行、调度，`cs.CV/RO` 的跨模态表示、音视频生成、世界状态与动作，以及 `cs.IR/MA` 的 RAG 与协作为主题切片。以 `large language / foundation / vision-language / attention / Transformer / inference / quantization / diffusion / flow matching / world model / retrieval / parallelism / token reduction / distill / scaling` 等同义表达做题摘线索，同时浏览相关标题补 `Attamba / VAE / Transducer / GEMM / PIM` 等异名。到各段最后一项停止；其他学科、具体视觉应用、泛 Transformer 与传统学习不形成全文队列。对 Replacement 只查题名、可见评价/纠错/修订信号与具体线索，不视为 270 篇新文章。
- 拟入选均以 New 或 Cross 原位置、精确 v1 HTML 及官方当前 abstract/history 对身份和勘误信号；文章标题以 v1 为准，不回填改名后的性能结论。模型可用、GitHub 首次提交、索引收录与论文公开分开。

## 固定源原始入口与日期证据

| 清单 | 实际检查与停止 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [News RSS](https://openai.com/news/rss.xml) 共解析 1,434 个带 item 容器的条目；只判断覆盖日期的 11-25～29 日期切片，无落本窗研究项。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 的 2024-11-25 至 28 限域历史检索，核 [MCP](https://www.anthropic.com/news/model-context-protocol) 原文为 Nov 25，非 27 北京；当前新闻流不能单独证明历史召回。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/) / [Publications](https://deepmind.google/research/publications/) 与 [Google Research Publications](https://research.google/pubs/) 做 11-25～28 模型、训练、推理与多模态原文补检；[Attamba v1](https://arxiv.org/html/2411.17685v1) 有 Google 共同作者，作为可分 arXiv 家族处理。具名 OpenReview FDruZlKWUb 按用户边界暂停，未查素材或镜像，不外推为整个 Google 源暂停。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [Meta AI Blog](https://ai.meta.com/blog/) 11-25～28 领域限域补检，命中当前目录及其他日期文章；当前入口没有该日期可分页历史切片，未据此断言零发布。 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 44 items；11-25～29 日期切片只见 [QwQ-32B-Preview](https://qwenlm.github.io/blog/qwq-32b-preview/)，RSS `Thu, 28 Nov 2024 00:00:03 +0800`，非本窗。 |
| SRC-DEEPSEEK | [官方 API News](https://api-docs.deepseek.com/news/news1120/) 2024 年 11-20 R1-Lite 与 12-10 V2.5-1210 之间无新日期；11-25～28 官方域/仓库补检只有 [Janus #27](https://github.com/deepseek-ai/Janus/issues/27) 之类用户提问，未见官方机制发布。 |
| SRC-MOONSHOT | [Kimi API 发布记录](https://platform.kimi.com/docs/changelog) 日期夹在 11-04 和 12-02；GitHub 公开仓库 scoped search `org:MoonshotAI created:2024-11-26..2024-11-28` 返回 0 新建，不能代表旧仓所有 commit 或文章。 |
| SRC-TENCENT-HUNYUAN | 整源及明确不可分项按用户范围暂停；不请求入口、同题名或镜像，不作为零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) / [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) 与本窗题摘联合定位 [Scaling Speech-Text v1](https://arxiv.org/html/2411.17607v1)；产品/项目存在不能代替本文首次完整披露的公开日。 |
| SRC-BYTEDANCE-SEED | [公开论文](https://seed.bytedance.com/en/public_papers) 与 [博客](https://seed.bytedance.com/en/research) 的 `get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true`，请求头 `x-tt-locale: US`。按时间降序首批实返 19 条，跨 12-18 到 10-02，到 11-25 条目即越过本窗；后页 token 20 实返 18 条，首条 10-02。type=2 同参数首批两条（12-11、10-10），token 20 空且 `has_more=false`；`total` 不当实际逐语言返回数。旧家族 DSTC 另见修订记录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 目标日限定与[千帆更新记录](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Dlfmc9dxj) 2024 年 11 月表，11-28→11-27→11-26。11-27 记录新增 Node.js 客户端对话 API V2 与删除批推理任务 API；只见客户端能力接入，未见调度或服务语义改变，不纳候选。 |
| SRC-XIAOMI-MIMO | [小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 明载 MiMo 首次推出为 2025 年 4 月，指定研究源在 2024 年不适用。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[公开仓库](https://github.com/MiniMax-AI) 以 11-25～28 限定相关研究；公开新建仓检索 `org:MiniMax-AI created:2024-11-26..2024-11-28` 为 0；未取到当时的历史研究/海螺日期归档，当前页和仓库创建不能排除技术首发。 |

## 单项身份与排除

以下是首批及主题补检中的代表性处置；不是从宽榜建立全学科逐篇台账。本日候选的题摘贡献、采用版和进一步证据见[报告 §3–4](../../28/README.md#3-候选与判断)。

| 身份 / 段位 | 本日判断 |
| --- | --- |
| [2411.16786v1](https://arxiv.org/html/2411.16786v1) #68、[2411.17089v1](https://arxiv.org/html/2411.17089v1) #202 | 首批拟入复核通过范围：只以原 MoE 轨迹对照限制旧激活压力；只以同一模型同层原激活重建已定义 K/V，不声称任意平台或 bitwise 等价。 |
| [2411.16723](https://arxiv.org/abs/2411.16723) #23 | 比较 HRI 协作架构得到 agent 数量无单调趋势，但题摘中正面证据是代码或抽象题；不据此推出真实控制可靠性与同预算可迁移机制。 |
| [2411.16737](https://arxiv.org/abs/2411.16737) #34、[2411.16955](https://arxiv.org/abs/2411.16955) #143、[2411.16793](https://arxiv.org/abs/2411.16793) #75 | 化工联邦学习现有技术教程、化学材料能力评价及转录组图像表示均是暂缓的领域切片；不沿用领域数字为一般模型系统结论。 |
| [2411.16725](https://arxiv.org/abs/2411.16725) #25 | 已读题摘；用 k-SAE 显化扩散特征并用轻分类器测 transfer，可观察到表征，但不以 feature 可读代替生成的必要机制或可归因干预。 |
| [2411.16815](https://arxiv.org/abs/2411.16815) #92、[2411.16856](https://arxiv.org/abs/2411.16856) #105 | 前者在一组权重合并框架里增加频域过滤和任务补偿专家，题摘要未区分达到同能力时的串联与静态合并全费，不采用宽泛净收益；后者将已有跨尺度 AR 预测移植到 3D VQVAE，局部生成/描述收益未改变尺度预测合同。 |
| [2411.16914](https://arxiv.org/abs/2411.16914) #121、[2411.16954](https://arxiv.org/abs/2411.16954) #142 | 前者以 ReLU 极小邻域的跨面梯度刻画提出二阶修正，有新理论线索但未把适用条件交到本日处理的基础模型优化选择；后者是 RTX 4070 的 GEMM 局部配置回归，无同精度的 LLM workload 或可移植映射。 |
| [2411.17027](https://arxiv.org/abs/2411.17027) #173 | CVPR 2024 Predictive World Model Challenge 的比赛解法报告；静态位姿变换/动态 voxel warp 可解释特定感知预测，不含 action-conditioned transition 与循环控制验证，不把早期赛果看成本窗通用世界模型突破。 |
| [2411.17116v1](https://arxiv.org/html/2411.17116v1) #210、[2411.16991v1](https://arxiv.org/html/2411.16991v1) #159 | 先前公开根稿 [Star PDF](https://openreview.net/pdf/0688da7bd8e4d6ad05040d648910023c5e029da1.pdf)、[DynSDPB PDF](https://openreview.net/pdf/c11b2891bef51a4f75dfeceb41725686c47b2c44.pdf)；OpenReview API2 题名检索命中 `KVLnLKjymq`、`Wv9Gl1bFbc`，均 `everyone, odate=1728008565725`（北京时间 2024-10-04）。前者双阶段/anchor 局部前缀 + 全局 query/output，后者前批 logits + 温度/权重策略均已出现；未见改变本日采用命题的机制新增。 |
| [2411.17077](https://arxiv.org/abs/2411.17077) #197、[2411.17178](https://arxiv.org/abs/2411.17178) #237 | 负向条件对比损失及 VAR 的稀疏/CFG/低比特组合在各作者局部设置有效；分别未支持更一般的负条件施加合同或跨配置、独立可归因的净收益，保留为有限生成方法线索，不收成通用设计结论。 |
| [2411.17265](https://arxiv.org/abs/2411.17265) #277、[2411.17401](https://arxiv.org/abs/2411.17401) #332 | 前者用本模型构造主题级偏好对，指标依赖同源回复与题集，摘要未区分改善是话题配对还是数据分布；后者多语言同义 query 改善定位稳定度，但不以 cloze attribution 签跨语言“知识神经元”事实所有权。 |
| [2411.17367](https://arxiv.org/abs/2411.17367) #319、[2411.17385](https://arxiv.org/abs/2411.17385) #327 | 数字 adapter 补模拟约束只见 MobileBERT 的受限原型，不采替代部署路线；DepthCues 的单目 probe 可测编码可读性与有限微调，不据此归因基础模型形成物理状态或闭环能力。 |
| [2411.17472](https://arxiv.org/abs/2411.17472) #368、[2411.17679](https://arxiv.org/abs/2411.17679) #452 | 前者以局部 attention loss 改善属性对象绑定但评估仍是有限模板/视觉相似，未验 PAC 工程泛化；后者增加词内字符位置诊断任务，主要在字级位置/中文拼写上验证，不替代分词器或推导通用文本能力。 |
| [2411.17636](https://arxiv.org/abs/2411.17636) #435、[2411.17637](https://arxiv.org/abs/2411.17637) #436、[2411.17666](https://arxiv.org/abs/2411.17666) #444 | 分工+监督者读 RLBench 反馈不等新可迁移执行合同；Marathi 分类评估显示一组提示化 LLM 不等本地训练分类器，但没有迁移或标注 pipeline 消融；文本语音层相似度支持局部诊断，不支持共享表示的实际替换或生成保持。 |
| [2411.17693v1](https://arxiv.org/html/2411.17693v1) #459 | 同一标题 OpenReview `keu6sxrPWn` 显示 `everyone, odate=1728008565725`，早于本窗；[原作者稿](https://openreview.net/pdf/adaf142b9721b5c2d47fdca39d580b679abb714c.pdf) 与 v1 均有自适应部署/局部与全局安全层边界；不记录攻击构造，不采用作者评测数作为生产保证。 |
| #458 | 不可分的暂停源关联条目，未追正文或替代入口，不进入覆盖、候选和 Books。 |
| [2411.13611v2](https://arxiv.org/html/2411.13611v2) #709 | 与 [v1](https://arxiv.org/html/2411.13611v1) 对照正文，页面文本差异只有版本字段及作者列表（v2 移除三位 ByteDance 署名）；核心方法、评价和采用边界未发生本窗实质变化。不回填旧署名、不以替换当首发。 |
| [2411.16730](https://arxiv.org/abs/2411.16730)、[2411.16746](https://arxiv.org/abs/2411.16746)、[2411.16769](https://arxiv.org/abs/2411.16769)、[2411.17283](https://arxiv.org/abs/2411.17283)、[2411.17569](https://arxiv.org/abs/2411.17569) | 本窗安全信号按非操作边界处理；不读出构造、复制或攻击配方。不把攻击主题、实验成功或模型可用性当防护有效证据。 |

OpenReview 仅以确切题名校验可能的早稿，并以原根稿的 `odate`／`readers` 和正文身份判断；不存在以 `cdate` 或搜索日期代公开。辅助接口有 429，已被校验的正例不受影响。没有具体更早正文线索的材料，不把同题搜索无回包当外部阻塞，也不作“全球首公开已穷尽”承诺。
