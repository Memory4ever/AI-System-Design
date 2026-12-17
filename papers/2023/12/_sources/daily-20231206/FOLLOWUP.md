# 2023-12-06 Daily：第二批准入与修订续跑

仅 2023-12-05 BJT（UTC `[2023-12-04 16:00, 2023-12-05 16:00)`）。依据 [Tue 5 Dec 实榜](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new)；保留[前批和左右回放证据](DISCOVERY.md#日榜恢复更新上述停点)。以下是作者判断，不是独立校准或入选证据，未重作首批六项。

## 追加首批准入

按 New 榜位定当窗公告，实际读以下原榜完整题摘。仅接适用主线机制；资料缺失或早稿日期未闭不记零。

| New | 准入命题与边界 |
| --- | --- |
| #15 [Non-Cross Diffusion](https://arxiv.org/abs/2312.00820v1)，#567 [DiffiT](https://arxiv.org/abs/2312.02139v1) | 分两家族。前者拟审扩维构造与有限步语义一致性的关系；拓扑或连续 ODE 性质不等离散采样保语义。后者拟审时间条件是否进入 Q/K/V 注意力而非只改 residual，拆时间机制、U 形主干、尺度和 FID。 |
| #42 [GEM](https://arxiv.org/abs/2312.00878v1)，#347 [SCLIP](https://arxiv.org/abs/2312.01597v1) | 分两家族。前者是自相似通道的分组规则、后者为 CLIP 最后块共享原投影的 correlation 分支；拟在同 backbone 局部定位的确证对照讨论二者及旧 CLIPSurgery，不把开词表分割分数说成模型已恢复真实对象。 |
| #94 [ToFu](https://arxiv.org/abs/2312.01026v1)，#501 [SparseFormers](https://arxiv.org/abs/2312.01987v1) | 分别拟审插值敏感下的 prune/merge 选择和范数漂移、以及继承原视觉模型权重时仍需再适配的模块。少 token、低 FLOPs 与实际端到端不是同一个分母。 |
| #98 [ELK](https://arxiv.org/abs/2312.01037v1)，#267 [Myopic Methods](https://arxiv.org/abs/2312.01429v1) | 前者只取防御性评估：受控任务中内部可读性不等行为，同类/较难样本的比较不予扩到实际安全或规避机制。后者用有界 Dyck 下相同任务功能可有不同单层注意图反驳局部解释，拟限定形式条件与训练现象。 |
| #306 [SymNoise](https://arxiv.org/abs/2312.01523v1)，#323 [URIAL](https://arxiv.org/abs/2312.01552v1) | 分别拟审对称嵌入扰动与同预算基线、对齐前后 token 分布与例子替代部分风格适配。作者偏好分数不证全能力、安全保持或全面替代 SFT/RLHF。 |
| #277 [D-Bot](https://arxiv.org/abs/2312.01454v1)，#446 [EoT](https://arxiv.org/abs/2312.01823v1) | 前者仅拟审授权只读运维诊断中如何依据证据收窄根因，不提供攻击/自动执行方法或把建议当执行授权；后者拟审多模型交换拓扑与核对/费用，待折算同调用预算。EoT 的 [ACL 当年正文](https://aclanthology.org/2023.emnlp-main.936/)同家族，定点对照发行与正文。 |
| #396 [ReCaption/FGHE](https://arxiv.org/abs/2312.01701v1)，#460 [DepEdit](https://arxiv.org/abs/2312.01858v1)，#531 [Fakepedia](https://arxiv.org/abs/2312.02073v1) | 分别拟审实体与属性错误的评价分母、编辑后蕴涵/同义词与无关副作用的独立检查、上下文与参数记忆冲突下行为和激活代理的区别；不以可读性认证正确或因果。 |
| #562 [StyleAligned](https://arxiv.org/abs/2312.02133v1)，#572 [Marigold](https://arxiv.org/abs/2312.02145v1)，#576 [Readout Guidance](https://arxiv.org/abs/2312.02150v1) | 拟收跨样本风格的注意力读集合、生成先验到深度读出的仿射歧义/合成适配、以及读头受噪声步条件影响且部署需梯度回传的代价。三者分别核实际接口，不由图样外推跨域质量；当前仓/项目页不是早稿日期。 |
| #130 [Planning as In-Painting](https://arxiv.org/abs/2312.01097v1)，#514 [AIME](https://arxiv.org/abs/2312.02019v1) | 有可审设计，但保留同家族前置核：联合猜测轨迹和目标 vs 在线真实观察重规划；冻结执行体世界模型 vs 仍对目标策略作拟合。先核当期独有正文，不将仿真结果称真实操作可达或无训练。 |
| 新增独立拟准入 #262 [iPromptDiff](https://arxiv.org/abs/2312.01408v1) | 条件从演示视觉表示流向文本 token 调制，不只是更换控制图类型。待核对同视觉例子、同 ControlNet/训练成本、未见任务的划分及样例依赖。 |

代表排除：#25 去中心化训练为风险综述，只保防御性信任/验证边界，不收攻击内容；#62 将 LoRA 搜索接已有通用黑盒优化、题摘缺新的预算/迁移证据，先不入；#210 认知评价综述尚无独立新对照，不因建议录取。其余标题停点仍以 [发现记录](DISCOVERY.md#主题补检停点) 为准；未关闭 Cross 或全部主线 Replace。

## 精确 v2 归属

- Competition-Level Problems 当日 New #570 对应 [v1](https://arxiv.org/pdf/2312.02143v1)；[Wed 6 Dec 04:32:53Z](https://web.archive.org/web/20231206043253id_/https://arxiv.org/list/cs/new)与[同期右段 15:17:16Z](https://web.archive.org/web/20231206151716id_/https://arxiv.org/list/cs/new)实际标题为 Wed 6 Dec，Replace #627，链接 ID 同一且当时历史下一确版为 [v2](https://arxiv.org/pdf/2312.02143v2)。两份 PDF 各 12 页，规范词序相似 0.99755，定位明显变化是标题简化及断行。只支持 v2 是下一 BJT 来源窗公告，不能以 12-05 03:44:19Z 的提交替其公开或把后版回填。作者只留 v1；后续另窗是否使用替换事件由对应日处理，不迁表。
- **Tree of Thoughts #797，实质修订，送独核。** [v1](https://arxiv.org/pdf/2305.10601v1)→[v2](https://arxiv.org/pdf/2305.10601v2)，11→14 页。主 Tables 1–3 不是新增；App. B 新增零样例 GPT-4 在 GSM8K/StrategyQA 的几组对照、GPT-3.5 的限制及成本讨论。Table 4 中 CoT→ToT 分别 86→90、82→83，搜索有额外提案/评估预算；Table 5 的 Game of 24 采用 ToT 时 GPT-4 与 GPT-3.5 分别 74% 和 19%，不等相同推理器任意模型都有效或公平同预算。只保新增比较，不重计树搜索家族、不复现候选执行。
- **VideoGLUE #849，限说明与局部再核。** [v1](https://arxiv.org/pdf/2307.03166v1)→[v2](https://arxiv.org/pdf/2307.03166v2)，18→19 页。实际不仅错字：加局限、伦理/影响，appendix 增配置说明，主表的主任务接口保留；读到的增文没有提供另一种缓存、训练或跨模态实测。未把 0.87595 的全文词序相似度当贡献；重点只核文本重新排列与是否有独立的新受测协议。AutoRepo #944 正式撤回，持续排除且不评分。

## 机构实取及触发

| 来源 | 范围、结果与恢复点 |
| --- | --- |
| OpenAI | [新闻 RSS](https://openai.com/news/rss.xml) HTTP 200、1,451 个可解析时间，11-29 08:00Z 到 12-13 08:00Z 的邻项之间无本窗条目。Research [窗内 12-04 20:13:22Z](https://web.archive.org/web/20231204201322id_/https://openai.com/research)与右界后[邻档](https://web.archive.org/web/20231205202904id_/https://openai.com/research)都实际 200、解压后各 331,354 B，均 Research index。目录抓的是精选卡而非全发布日志；近界两次同尺寸不能证明每个载荷、原始发布时间或全集相同。 |
| Anthropic | [Research](https://www.anthropic.com/research) HTTP 200，但为现时列表；2023-12-04～06 exact CDX HTTP 200 `[]`，不证明旧研究无发。同作者新闻窄切片已见 11-21 Claude 2.1 和后到 12-06 prompting；补查限本窗具名作者稿或可枚举时点目录。 |
| Google | [DeepMind p8](https://deepmind.google/research/publications/page/8/)和 [Google 研究月档](https://research.google/blog/2023/12/)均实取。12-05 的 [RoboCat 索引](https://deepmind.google/research/publications/35829/)和 [GPP 索引](https://deepmind.google/research/publications/83506/)对应旧核心，见下方身份段；不从索引日期推新机制。实际来源切片不代 Google 旧论文全集。 |
| Meta | [Blog p8](https://ai.meta.com/blog/?page=8) HTTP 200，邻近日期标签为 12-04 和 12-07；Research exact CDX 两次命中，12-04 00:51Z 窗外前段，12-05 20:57Z 已过 BJT 右界，重放均读超时。未看到了窗中持续目录；恢复当窗技术正文或明确日级旧目录才补。 |
| Qwen | [72B-Chat 制品历史](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)与 [Qwen-Audio-Chat](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)实际共 12/7 条；72B 最邻近 `12-04 06:08:05Z`、`12-06 03:36:11Z` 夹住来源窗，Audio 由 11-30 至 12-08 的相邻提交夹住。两条制品主支本窗内没有提交，不以 commit 时间证明 release。GitHub 精确当窗默认支查询限流 403；同期技术 Blog 缺具体日级覆盖，需实存作者页面或其它确时制品。 |
| DeepSeek | LLM/Coder 官方仓当前说明已有，两个 GitHub 默认支精确当窗查询 HTTP 403 rate limit，不从中得零。补查同窗 API 释放时限、当年具名制品或获取独立仓提交证据，未获同期可枚举 Research 正文索引。 |
| Moonshot | 当前平台 Blog 可见范围无同期；`platform.kimi.com/blog` 12-04～06 exact CDX HTTP 200 `[]`。需确日技术条目/归档，无此条件不外推。 |
| Hunyuan | 用户暂停，不访问；只经授权恢复。 |
| Z.ai | Research 当前站无法承载同期目录；12-04～06 exact CDX HTTP 200 `[]`，ChatGLM3 精确主支 403 限流。需同期原目录或具名制品公开时间。 |
| Seed | [2023 原接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) page 0/count 20，实取 US/CN×paper/blog 四响应 HTTP 200、均无后页。此次 paper 声明各 12，但两份没有条目字段；blog 两份各报总量 0，限此 API。本窗缺标题/日期的 paper 不能据总量关闭；恢复具名日期或含实体的同查询响应再开。 |
| Baidu | [千帆原 2023-12 账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)在 12-05 无产品变更行，最早 12 月记录为 12-07；不迁入新裁判、SDK 或压缩模型。ERNIE 技术 Blog 的邻窗 exact CDX 实返 `[]`、GitHub 精确默认支 403；平台日志不是 Research，补查需旧研究目录或具名同窗正文。 |
| MiMo | [小米 2025 中报 PDF 第 11 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)明确首代 Xiaomi MiMo 开源推理模型于 2025-04；本来源在 2023 窗不适用，不外推小米其它团队。 |
| MiniMax | [中文新闻第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh)真实末页五项，最早 2024-10-23；英文旧路径 exact CDX 同期 `[]`。缺目标年；恢复同窗技术发布或可枚举旧目录再开。 |

## 旧正文身份与恢复办法

- **RoboCat：** [DeepMind 6 月 20 日官文](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)及直接附件 PDF（实取 50 页）已包含视觉目标条件、异构执行体和由模型反哺训练数据；同 [2306.11706v1](https://arxiv.org/abs/2306.11706v1)。12-05 索引指向 [TMLR 具体 PDF](https://openreview.net/pdf/2a72d6fcd3472bdf5725a3e011fe30f7ad1c46e0.pdf)，可见浏览检查，非可核原件；后来的 arXiv v2 是 12-22 才提交。只在恢复 12-05 实际公开的期刊版本及独立差额后回查；不将官站索引重计首发机器人方案。
- **GPP：** [arXiv 2305.18213v1](https://arxiv.org/pdf/2305.18213v1)与 [NeurIPS 正文](https://proceedings.neurips.cc/paper_files/paper/2023/file/c8b100b376a7b338c84801b699935098-Paper-Conference.pdf)均实取，21→22 页；epistemic/aleatory 分责和 Table 1 样例数值原稿早已有，会议稿重排并增加对照法文字，未证明当窗独立证据。[出版目录](https://papers.neurips.cc/paper_files/paper/2023/hash/c8b100b376a7b338c84801b699935098-Abstract-Conference.html) HTML 的 `citation_publication_date=2023-12-15` 不能用成 12-05 确版公众日；只在恢复同窗可确版本并有影响判断的实验时开。
- **ACL Compression/EoT：** 两出版 HTML 和 PDF 都实取；`citation_publication_date` 仅 `2023/12`。Crossref 两 [Compression](https://api.crossref.org/works/10.18653/v1/2023.findings-emnlp.349) / [EoT](https://api.crossref.org/works/10.18653/v1/2023.emnlp-main.936) 的 `created` 分别 12-10 21:58:19Z 和 16:58:19Z，`published-online` 缺，无更早公开钟。EoT 两份各 19 页，通信范式及 Fig.8 费用口径同族，不另计会稿首发；两项都只在更早同版可见原件或真实发行公开字段到达时重开归属，不能用 Crossref 创建日替公开日。已校准 Compression 保原证据；EoT 仍依本页第二批准入推进。

交接：上表第二批准入、代表排除及 ToT 实质修订可独立校准。余 Cross 的主题筛选、Replace 中其它主线与纠错信号仍可执行，不在校准前把候选写成已完成；机构缺档单列及只以精准原件重开，不当正面证据或无遗漏。
