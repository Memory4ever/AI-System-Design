# 2025-03-08 Daily：发现记录

执行 2026-12-02 北京时间。仅对应北京时间 2025-03-07 自然日，不加载相邻候选、不运行 Weekly 或 Catchup。混元继续用户停查，不访问、不替代。本文记录发现与首批拟准入，不是已完成日报。

## arXiv 原榜与第一轮范围

由 [单日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250307&to=20250307&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest) 定位原始 CS 页面；实际获取 [2025-03-07 03:07:41Z 的官方 CS /new 全页](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)，完整大小 2,537,235 bytes。页头为 Friday, 7 March 2025，New 450/450、Cross 57/57、Replacement 337/337，解析 844 个条目，与分段对齐，最后条目 #844。按同期 arXiv EST 周四晚发布算法，纽约 03-06 20:00EST 是北京 03-07 09:00；历史页面标题与捕获时刻互证日窗，不把提交日或 capture 时刻当实际发布时间。只把当次 New 区的实例作为 v1 归属证据；Cross 和 Replacement 单独核当次实际事件，不能拿现在默认版倒填。

第一次按清单 12 个分类及 Transformer/LM inference、GPU/cache/并行、RL/对齐、Agent、多模态与 diffusion 标题切片定位了 230 个不同公告位置（包含不同类型的主题误命中及重复）；未逐项完成语义处理，也不把它当作候选规模。接下来只查实际范围材料，补标题未含这些词的具名机制和有纠错、修订、反证信号的条目。

### 首批拟入选和代表排除

下列已经读原榜完整题摘；尚无独立首批准入意见，未标审阅完成。没有据此自动定稿任何已公开早稿。

| 事件（原榜位置 / v1 原件） | 当前准入与下一步 |
| --- | --- |
| #16 [FlexInfer v1](https://arxiv.org/abs/2503.03777v1) | **拟入 2+2+2=6。** 端侧卸载若只能固定层比例，很难同时控制 pageable/pinned 内存、I/O 和 HBM；其直接增量是按资源约束选择异步预取、锁页与 tensor 保留，改变卸载对象和调优空间。标准审阅实际 I/O 介质、锁页额度、异步依赖、12.5× 的条件与对照，不先采用收益。 |
| #37 [Not-Just-Scaling Laws v1](https://arxiv.org/abs/2503.03862v1) | **拟入 2+2+3=7。** 只用参数与 token 数预测下游表现可能遗漏架构和数据混杂；在 92 个开放模型加入可观测设计项改善部分预测。深入区分相关、模型家族分割、泛化和因果；不能直接采用通用 code 配比。 |
| #72 [A Little Depth Goes a Long Way v1](https://arxiv.org/abs/2503.03961v1) | **拟入 2+2+3=7。** 固定深度结论不自动涵盖深度随长度增长；uniform 对数深度构造在正则语言和图连通上提供表达反例。须核精度/宽度假设、复杂度条件、深度 vs CoT 的分母，以及训练实证不等于表达性证明。 |
| #305 [Speculative MoE v1](https://arxiv.org/abs/2503.04398v1) | **拟入 3+2+2=7。** EP 的激活通信不必总等真实路由得出后才能组织；预测 token/专家路径用于预调度，需核错误回退与真实路由是否保持、两个 engine 的对照和跨链路开销。不得从题摘的 lossless 推生产等价。 |
| #436 [L1 v1](https://arxiv.org/abs/2503.04697v1) | **拟入 2+2+2=6。** 训练期把正确性和指定目标长度纳入反馈，改变纯运行时停止/追加 token 的控制接口。标准审阅长度目标与上限的区别、非匹配预算和任务范围。 |
| #443 [Predictable Scale Part I v1](https://arxiv.org/abs/2503.04715v1) | **拟入 2+2+3=7。** 最优 LR/全局 batch 可以是规模及数据量的函数，而非所有规模共享固定数值；深审网格范围、平坦谷和拟合范围、0.07% 的分母、数据与 MoE 外推。 |
| #5 [Dimensional Speech Emotion Recognition](https://arxiv.org/abs/2503.03756v1) | 代表排除，证据是任务内在常规冻结/微调/cache/LoRA/混合精度组合之间的权衡；未增通用训练机制或显示足以修正现有缓存训练方案的失败边界。不因语音题材排除。 |
| #75 [All-atom Diffusion Transformers](https://arxiv.org/abs/2503.03965v1) | 代表排除，增量是原子表示和周期/非周期结构的共同生成，实证是分子/材料数据，属于 ROADMAP 暂缓的 AI for Science，不把 Transformer 关键词当作准入。 |

后续具名线索：Audio Flamingo 2 有 NVIDIA 项目页且数据/音频长度需要分开；ADOR 核硬件模拟条件；FuseChat 3.0 到处理教师跨分布的实际 data protocol 才决定；#566 Helix、#620 HELMET、#629 SWIFT、#633 LoLCATs、#682 Maze causal world model、#715 Masked Diffusions、#777 ChunkFlow、#781 Union of Experts 仅在该次实际修订改变原判断时纳入，不使用这个窗外推旧候选日期。

后续定点结果：官方 CS New 中的 FuseChat-3.0 `2503.04222v1`、ADOR `2503.04253v1` 和最后一条 L²M `2503.04725v1` 已按精确版本审完，结果见[当日日报](../../08/README.md#4-证据与知识整合)，待独立核对。[NVIDIA 的 Audio Flamingo 2 项目页](https://research.nvidia.com/labs/adlr/AF2/)署 2025-02-13，已披露同一作者家族、AudioSkills、LongAudio 及五分钟音频主张；[原榜所链 v1 的 §3–6](https://arxiv.org/html/2503.03983v1#S3)是三月 PDF 公告，尚未找到必须在本窗单独计分的具名机制差额。官方项目页现有模型链接不作所有 checkpoint 已在二月公开的证明。

## 机构先导查询

- [Google DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 已读到 03-10 TIPS / 03-05 KiVA 的直接相邻条目，当前列表没有 03-07 条目；Google Research 的独立月档及技术主题切片还需继续，不算全源覆盖。
- [Anthropic 官方新闻历史页](https://www.anthropic.com/news?subjects=alignment) 实读跨 03-06 Console 到 03-13 API 节省 token 的邻条。[Research 第 7 批](https://www.anthropic.com/listing/research/default/7)、[Alignment 第 2 批](https://www.anthropic.com/listing/team-alignment/default/2)、[News 第 8/9 批](https://www.anthropic.com/listing/news/default/9) 各 24 项，按各条 `publishedOn` 检查完整结果；Research 与 Alignment 在 03-04～14 仅有 03-13 hidden objectives，News 第 9 批为 02-28～07-14，窗附近只见 03-06 OSTP。工程子目录猜测路径返回 404，不能假称已扫完；继续直接 Engineering 和 API release notes 的时间层。
- [DeepSeek 官方 API 日志](https://api-docs.deepseek.com/updates/) 已见 03-24 与前一次公告夹住本窗；仓库及发布近邻仍待核。
- [OpenAI News RSS](https://openai.com/news/rss.xml) 完整解析 1434 条，转北京日期后只有 [Nubank 案例](https://openai.com/index/nubank/) 在 03-07（16:00），两侧为 03-06 Factory 与 03-10 reasoning monitoring。实际阅读案例的 RAG、在线辅助、自动处理及转人工部分；可确认部署用了既有机制，未披露能归因的质量或系统新增机制，且页内两种一线解决率口径并不一致，不入选也不采百分比。后直接读到 [Research Index 2025-03-16 官方原页快照](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/) 的 dated cards（240,941 bytes）：03-10 推理监控后即为 02-27 GPT-4.5 system card 和 release，两侧均在窗外。两目录分开核，未把现行索引或 RSS 当成全历史研究目录。
- [Google Research 3 月 Blog](https://research.google/blog/2025/03/) 当月列表读到末端，共 7 篇，窗界 03-18/03-06；无 03-07 正文。Google Research 年目录前页的词切片分别显示 language model 38、agent 40、multimodal 14、inference 11，计数本身不等已经读完分页或完成日级覆盖。
- [Meta 官方 Publication 搜索 p9](https://ai.meta.com/global_search/?content_types%5B0%5D=publication&page=9) 下载完整页，列表中 03-13 与 02-28 直接跨窗；[Blog p5](https://ai.meta.com/blog/?page=5) 完整页把 03-12/06/05 等条目混排，目标日期不在该页。[Engineering AI Research p2](https://engineering.fb.com/category/ai-research/page/2/) 可见 03-04 Ray-Ban 相关旧条目，无 03-07。仍核官方下一页边界和发布日期，不能把混排序列当全档。
- [Qwen Blog p3](https://qwenlm.github.io/blog/page/3/) 的 03-24 VL-32B 与 03-06 QwQ-32B 跨窗。定点看 [QwQ 官方模型历史](https://huggingface.co/Qwen/QwQ-32B/commits/main)，精确 [b6306e1](https://huggingface.co/Qwen/QwQ-32B/commit/b6306e1ddff8bc0d2cd2b50011968d6257039e13) 时间 `2025-03-07T04:36:48Z`。实读全部 diff，仅改引用标题及由 Qwen2 换成 Qwen2.5 技术报告 BibTeX；无 weights/tokenizer、运行约束或新实验。这个具名引用更正不改变发布的技术贡献，不另入候选。
- [Moonshot 官方 Blog](https://platform.kimi.com/blog) 的 04-07 API 定价与 03-03 Muon 条目相邻，窗内无该页项目，目录末条 2024-05-29。作者官仓仍需定点核。[MiniMax Director](https://www.minimax.io/news/01-director) 为 03-03 窗外，只作近界。
- 其余每日来源尚需真实入口和停止点。若发现文献机构早稿，按具体实体定点核，不扫 Weekly 源。

### 追加来源实核

- Anthropic [Engineering 研究条目](https://www.anthropic.com/engineering?type=research)的可见列表由 03-20 Think Tool 接到 01-06 SWE-bench；[Claude Platform 更新记录](https://platform.claude.com/docs/en/release-notes/overview#march-31-2025)由 03-31 SDK 接到 02-27 文件/工具 API，两个可见段均无本窗条目。[03-11 的 Engineering 原列表快照](https://web.archive.org/web/20250311095247id_/https://www.anthropic.com/engineering)重放 18 秒超时、0 字节，不称已读快照。结合上方 Research/News 邻条，只关闭这些范围的定点查证。
- DeepSeek [开源周官方总览](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)给出自 02-24 起的 FlashMLA、DeepEP、DeepGEMM、并行/文件系统与推理概览，不是 03-07 的新发布。查 [DeepEP #51](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383) 本窗邻接反馈：仓库 collaborator 的确认 `2025-03-06T13:56:38Z` 为北京时间 03-06 21:56；03-07 只有提问者复述，不另计。把该精确证据交到对应日报，不调整任何已有候选日期。另见 [DeepGEMM #46](https://github.com/deepseek-ai/DeepGEMM/issues/46)为 Nsight 权限/编译器排错，未在当窗形成新的作者修订。无性能复现，未用常规 issue 数量代表 release。
- Seed [官网论文实际分页](https://seed.bytedance.com/en/public_papers?order_desc=true&offset=200)的 March 卡片由 03-10 Seedream 2.0 接至 03-04 LLaVA-Critic、03-03 Babel Tower、03-01 TC-MoE，没有 03-07 卡；[Frontier Research](https://seed.bytedance.com/en/blog_list/frontier-research)由 04-14 Multi-SWE-bench 接至 03-04 SuperGPQA。本窗不采用 Seedream 2.0 的 03-11 项目页或 03-12 正式技术披露，不按目录条目推全文先公开。
- Meta [Blog 续页](https://ai.meta.com/blog/?page=6)直接读取触发验证页，不能越过；只保留已读 p5 与 Engineering 范围。该已知历史页缺口仅在可取得可读的同窗档案或具名原件时重开，不从屏障推零命中。
- Moonshot：实际读取 [Moonlight 官仓主分支历史](https://github.com/MoonshotAI/Moonlight/commits/master/)的 02-28、03-28 相邻段，以及 [Moonlight-Instruct 模型历史](https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct/commits/main)由 03-03 向后接后年更新；Kimi-k1.5、Moonlight 和 MoBA 的 public Releases 均无条目，故另看 [MoBA 主分支具名提交](https://github.com/MoonshotAI/MoBA/commits/master/)而未以空 Releases 结案。03-07 的 [cb93b48 原始补丁](https://github.com/MoonshotAI/MoBA/commit/cb93b4825ba276b3d3d27a8f8e55532e689de102.patch)只新增对随机 BF16 Q/K/V 的 forward+backward 局部计时脚本，比较 varlen causal FlashAttention 和 sparse MoBA；脚本无实测结果，docstring 的版本对照说法也不符代码。其后 [61e456b 原始补丁](https://github.com/MoonshotAI/MoBA/commit/61e456bc956c5a25fd9c84e5496b661329cb1b72.patch)在函数内部同时删重复返回值和对应解包槽；没有改变索引值、路由、mask 或公开入口。两条各按实际 diff 排除，不当新增机制，不引用性能。两个 patch 的提交元数据只用于核此次具名变动，不外推所有代码的首次公开日；compare API 回 403，停止，不另从 API 推新事实。

### 本窗具名修订停止点

源仍为上方同一官方 CS 历史原榜，03-07 是实际公告日，不采用抽象页的提交日换算。#566 Helix、#620 HELMET、#629 Swift、#633 LoLCATs 的精确修订差额进入[本日报证据](../../08/README.md#4-证据与知识整合)，不把旧版本重评分；其余具名修订如下：

| 原榜线索 | 实际比差和处置 |
| --- | --- |
| #682 [Maze world models v2](https://arxiv.org/html/2412.11867v2) | 对读 [v1](https://arxiv.org/html/2412.11867v1) 与 v2 的干预小节、Appendix D.1：置零或按小样本所见最大值激活，以及在分隔符位置施加操作，已存在于 v1。新增背景与用语澄清未改变这里的干预、可见结果或可推广边界；不另入选。 |
| #715 [Masked Diffusion v2](https://arxiv.org/html/2502.06768v2) | [v1](https://arxiv.org/html/2502.06768v1) 和 v2 §4.1 均已给最大概率和头两项概率差的 Top-K 选位置公式；此项措辞/引用变化不改变选位置规则、任务或结果，不另入选。 |
| #777 [ChunkFlow v2](https://arxiv.org/html/2503.02356v2) | 对 [v1](https://arxiv.org/html/2503.02356v1) 与 v2 的主文段落、机制与实验所述结果，均未看到能改变已有判断的差额；[原事件在 03-06 报告](../../06/README.md)已处理，不重复候选。 |
| #781 [Union of Experts v2](https://arxiv.org/pdf/2503.02495v2) | HTML 不存在，两版原始 PDF 可读。对 [v1](https://arxiv.org/pdf/2503.02495v1) 和 v2，摘要将“three”更正为“four”，但 v1 已枚举这四项；Table I 表头的排序箭头被去掉，表内 PPL/TFLOPs 数值不变。设计、对照与结论不因此变化；不另入选。 |

这些比差只用于关闭有理由怀疑实质变化的具名事件；不是全榜 337 个替换项的全文比较，也不否定未触发、未入索引的其他事件。

### 四个机构来源的历史限制

- Google：[论文目录的实际年份筛选](https://research.google/pubs/?category=2025&search=language+model)用站点 2025 选项的 `category=2025`，逐页检查四组标题：language model 三页 15/15/8；agent 三页 15/15/10；multimodal 一页 14；inference 一页 11。重叠标题不重复计候选；这些是现存目录记录数，不是当日材料量。卡片和定点打开的 [SSDTrain](https://research.google/pubs/ssdtrain-faster-large-language-model-training-using-ssd-based-activation-offloading/)、[PlanGEN](https://research.google/pubs/plangen-a-framework-utilizing-inference-time-algorithms-with-llm-agents-for-planning-and-reasoning/)、[Keep Guessing](https://research.google/pubs/keep-guessing-when-considering-inference-scaling-mind-the-baselines/)等只有年／会议信息。已核官方指向的 [PlanGEN](https://arxiv.org/abs/2502.16111)、[梯度匹配](https://arxiv.org/abs/2502.17607)、[数据选择相似度](https://arxiv.org/abs/2502.02494)、[SSDTrain](https://arxiv.org/abs/2408.10013)、[Keep Guessing](https://arxiv.org/abs/2410.15466)、[Best-of-N 训练](https://arxiv.org/abs/2412.15287)精确提交/修订与当期原榜的具名差分；未识别到这些家族的 03-07 榜内事件，也不把提交时间当首公开时间。[Landscape of Thoughts](https://arxiv.org/abs/2503.22165) v1 在本窗之后提交，Google 卡片无本窗独立事件。深度技术博客和 DeepMind 的发布邻窗已有实际记录；Google Research 的历史论文目录日级字段仍缺，承认不能据年卡得到 03-07 的全覆盖。只在拿到同期日级官方目录或具名带日期原件时重开，不重查整个年份。
- 智谱：当前 [Research](https://www.zhipuai.cn/zh/research)可读旧端仍是 2025 年 12 月，Release 当前档不含该日，年表的 AutoGLM 不给当日正文。以 [原 Research 路径的快照查询](https://web.archive.org/cdx/search/cdx?url=www.zhipuai.cn%2Fzh%2Fresearch&from=20250220&to=20250317&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=8)检查历史索引，返回无条目，不推出未发生。另在 [非作者原件复核](INDEPENDENT.md#机构来源独立定点复核北京时间-2025-03-07)中核过 CogView4 的相邻发布；GLM-4 本窗的格式修正无机制增量，merge 中评测截取修订有 [02-21 同 blob 的公开提交](https://github.com/zai-org/GLM-4/pull/719)，不重复首发或勘误。仅在可取得该旧目录或具名技术发布原件时重开。
- 百度：旧 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)的 [历史快照查询](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&from=20250220&to=20250317&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=8)没有返回近窗成功快照；当前 Research 回溯到 06-30 开源，不能涵盖 03-07。当日没有取得技术原件；[百度署名的 03-16 发布](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)明确 4.5/X1 窗外，IR 季报只到月级，均不替代该日目录。恢复条件是本窗旧日目录或具名官方技术原件。
- MiniMax：[英文 Research 原路线的快照查询](https://web.archive.org/cdx/search/cdx?url=www.minimax.io%2Fblog&from=20250220&to=20250325&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=8)无近窗成功记录。当前中英文精选 Research 未覆盖日期，Agent Tech Blog 可见旧端仅 2026 年；[03-03 Director](https://www.minimax.io/news/01-director)、[04-14 MCP](https://www.minimax.io/news/minimax-mcp)是两个独立具名原件，不是中间无发布的证明。只在有 03-07 同窗日档、技术公告正文或官方发布日志时重开，不重复整个 Agent Blog。
