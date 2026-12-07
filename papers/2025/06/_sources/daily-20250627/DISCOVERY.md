# 2025-06-27 Daily：来源与筛选

窗口：北京时间 2025-06-26；执行日期 2026-11-23（UTC+08:00）。本日没有可复用的旧报告，不借用 Weekly 候选。

## arXiv 公告与检索边界

- [原始日榜快照](https://web.archive.org/web/20250626135813id_/https://arxiv.org/list/cs/new) 和 [同日第二份快照](https://web.archive.org/web/20250626180708id_/https://arxiv.org/list/cs/new) 均 HTTP 200，标题 `Showing new listings for Thursday, 26 June 2025`，1,923,137 字节，SHA-256 `5c38a6368ba265805dd7c50d16e512ed1318449b266661874a3528beac06bcc5`。原档自带停止位置：327/327 New、51/51 Cross、262/262 Replacement，无后续页。这是全 CS 源列表容量，不是本项目候选分母。
- [当时的 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：周三 20:00 EDT（2025 年 6 月实行夏令时）对应北京周四 08:00；榜头 Thu 26 对应此批。快照时间只证明该快照已可见，不当作论文实际发稿时刻。New 与 Cross 依论文 ID 合并；Replacement 只检查存在贡献差额／明确更正的具名版本，不能把更换日期当首公开。
- 主题切片：`CL/LG/AI` 的 LLM/dLLM 模型、排序/长度/采样、基础训练/后训练与模型评价；`DC/OS/PF/AR/PL` 的 KV、GPU/CPU/磁盘、稀疏 kernel、低比特、collective、SLO/能效；`CV/RO` 的多模态表征、生成、VLA/模仿、环境状态；`IR/MA` 的 RAG 证据搜索、分责、记忆和交互式 agent 评估。查 12 个登记类的相关主类及交叉类；标题同义检索后对可能漏项以本页摘要主题切片补检，阅读进入范围／贡献判断的完整题摘；医学、材料等明确领域应用只作排除，不以关键词结论替代语义筛选。
- [HF 日页 API](https://huggingface.co/api/daily_papers?date=2025-06-26) 返回 200；只补漏和路由版本，不以编辑日期替代公告。该页例如 FineWeb2 `2506.20920` 不在本日原榜，Thought Anchors `2506.19143` 在 Replacement 段而非本窗 New，均不得因 HF 6/26 标签当作首次公告。
- 交叉验证原始字段而非采用提交日：[MNN-AECS](https://api.datacite.org/dois/10.48550/arXiv.2506.19884) `registered=2025-06-26T01:29:36.000Z`、[PAT](https://api.datacite.org/dois/10.48550/arXiv.2506.20252) `01:40:42.000Z`、[MMSearch-R1](https://api.datacite.org/dois/10.48550/arXiv.2506.20670) `01:50:35.000Z`（均 `findable`），与同北京自然日的原榜一致。这里原榜即主证；`registered` 并非论文发稿时刻。

## 独立准入与范围对照

首批独立校准由 `/root` 完成：逐一核对 `2506.19884 / .19935 / .20051 / .20187 / .20252` 精确 v1 题摘及以下两项反例；前四项准入，PAT 初为条件准入，后由原文 Figs 5–10 和旧 NVIDIA 披露厘清新增算法边界，转准入。不采用 LeoAM 摘要异名的 headline 作为独立指标证据，也不把 AO-GPT 两类对照混算。后批按同一贡献尺度展开。

| 原件 | 初筛结果 |
| --- | --- |
| [2506.20134](https://arxiv.org/abs/2506.20134v1) From 2D to 3D Cognition | 同主线但题摘主要贡献是分类框架与议程；没有新增机制或检验 3D 能力边界的数据，不以综述位置准入。 |
| [2506.20551](https://arxiv.org/abs/2506.20551v1) LLM Code Compliance Checking | 两个 BIM/Revit 工程案例将现有 LLM 与规则处理接合；没有控制比较新的 LLM 系统机制。 |
| [2506.19952](https://arxiv.org/abs/2506.19952v1) CycleDistill | 低资源 MT 语料循环自训练，三语种增分但没有分离循环相对于一次合成/预算差的通用机制增量，不能从此替换一般蒸馏路径。 |
| [2506.19967](https://arxiv.org/abs/2506.19967v1) Inference Scaled GraphRAG | 在既有图遍历上串行加深和并行投票；没有超出组合与 GRBench 指标的独立系统边界。 |
| [2506.20535](https://arxiv.org/abs/2506.20535v1) WattsOnAI | 整合功耗与碳报告、时间序列接口，不是新的能耗归因或可靠性约束；不将碳估算当实测。 |
| [2506.20657](https://arxiv.org/abs/2506.20657v1) SuperSONIC | 以 Triton/Kubernetes 服务实验物理和天文模型，明确应用价值；项目暂缓该领域，题摘未显示新的通用 serving 或硬件调度机制。 |
| [2506.19998](https://arxiv.org/html/2506.19998v1) Doc2Agent | 核 Fig3、§4/WebArena、Table2–3、§7：离线生成和测试 wrapper、再交工具服务使用，测试是该样例业务回路，不建立独立的 effect、作用域或失败合同；单位任务成功与 token 费用还同时改变接口/可见环境。无证据把自动包装当成可迁移可靠性或新的执行机制，不入池，不展开任何外部操作细节。 |
| [2506.19993](https://arxiv.org/abs/2506.19993v1) CoVE | 特定推荐词表加入物品 ID 并压缩 embedding，结果测排序；没有可替换语言 tokenizer 或平台缓存的独立证据。 |
| [2506.20128](https://arxiv.org/abs/2506.20128v1) CCRS | 在单 BioASQ 基准以通用 judge 组合证据/密度/正确性评分，题摘的分布、区分效度与模型排序只限这批配置；不是可迁移的独立正确性保障。 |
| [2506.20152](https://arxiv.org/abs/2506.20152v1) LAASP | 用训练集子样本 loss 在固定规则池挑 CNN 裁剪策略，VGG/ResNet 的 FLOPs/精度没有基础模型或系统执行证据。 |
| [2506.20241](https://arxiv.org/abs/2506.20241v1) Structured Reasoning | 将显式步骤标注、SFT 与两种图/序列匹配代理组合；题摘只给单小模型的综合增益，无足够分离机制或约束，不能把监督可结构化等价于真实推理更正确。 |
| [2506.20274](https://arxiv.org/abs/2506.20274v1) Enterprise LLM Benchmark | 按学习目标分类并叠加通用生成标注、judge、纠正检索；未显示新增可独立验证的评估盲区或控制变量，模型对任务排名不单独准入。 |

## 可定位的 Replacement 差额

只对有具体机制、反证、质量或潜在重大修订的 entries 定点恢复确切版本。HTML 先对齐主文方法、评价与结论；空归一化差额不等附件逐字相同，也不把更晚版本倒灌。

| 本窗档案记录（原件） | 正文差额与判断 |
| --- | --- |
| [Attention Entropy v2](https://arxiv.org/html/2412.16545v2) vs v1 | §2 补熵的定义、Table1 描述和解释；选择注意力公式/实验条件未变，ICL/合成检索的差异是原消融的解说，非独立新增结果。 |
| [Position Generalization v3](https://arxiv.org/html/2503.13305v3) vs v2 | 主文变动 4 块，主要是文案与讨论的长度扩展引用，未改变机制、定理或结果。 |
| [SMAR v2](https://arxiv.org/html/2506.06406v2) vs v1 | 主文只改背景开场，压缩/调度/评价不变；不算实质修订。 |
| [No Free Lunch v2](https://arxiv.org/html/2506.17219v2) vs v1 | §3.4 Lemma 3.1 从给定状态的熵变化写为访问状态分布加权的策略熵变化，并明确引用归属；会影响局部结论外推，因此准入并按更正深入，而非把数学初稿直接复用。 |
| [Morse v2](https://arxiv.org/html/2506.18251v2)、[What Matters in LLM-generated Data v2](https://arxiv.org/html/2506.19262v2)、[VLN-R1 v2](https://arxiv.org/html/2506.17221v2) | 各与自身 v1 对齐的正文题摘/机制/评价表未见变化，保持原事件归属。 |
| [Thought Anchors v2](https://arxiv.org/html/2506.19143v2) vs v1 | Fig6 例题的复查句编号与解释表述更新，未改干预或结论。不沿用 HF 的发现日。 |
| [LiteGD v2](https://arxiv.org/html/2506.15595v2) vs v1 | 初步信号是结论新增提到 H100 `80% / 92%`；回查 v1 已在同 Fig11、同预测/实测带宽分组报告该对照，v2 是把边界带进摘要/结论，未按新实验重入。 |

### 机构日期与边界核查

- OpenAI：官方 [Research](https://openai.com/research/index/) 与 `site:openai.com/index`、开发者公告／changelog 以 06-23～29 限定模型、Agent、系统研究；[论坛原始公告](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919) 的 [JSON](https://community.openai.com/t/1299919.json) 首帖 `2025-06-26T22:57:26.610Z`，北京 06-27；June26 模型 snapshot 后缀与 June25 cookbook 日期不独立证明 API 开放时刻。不同事件保持分开。
- Anthropic：[工程目录](https://www.anthropic.com/engineering) 回看 06-13 多 Agent 研究与 06-26 [Desktop Extensions](https://www.anthropic.com/research/desktop-extensions)。[原 npm 记录](https://registry.npmjs.org/@anthropic-ai%2fdxt) `time.0.1.0=2025-06-26T15:53:20.037Z`，北京 06-26；对前一代手工配置而言这次披露形成 artifact/安装契约。现网页有 09-11 rename 提示；[归档 repo release](https://api.github.com/repos/modelcontextprotocol/mcpb/releases/tags/v0.1.0) 是 `2025-06-28T23:43:01Z`，不拿 later GitHub release 代替初版包，也不当 MCP wire protocol 改版。
- Google：[DeepMind Publications page 2](https://deepmind.google/research/publications/page/2/) 以及 [Google Research](https://research.google/pubs/) 的六月模型／系统切片，核 [Performance Prediction](https://deepmind.google/research/publications/187733/) 仅链接 arXiv，没有独立在窗内正文。`2506.21718v1` 19:10:08Z Thu 26 提交，过 14:00 EDT cutoff；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2506.21718) `findable`、`registered=2025-06-30T01:25:17.000Z`，与最早可能公告 06-29 20:00 EDT 合为 BJT 06-30。目录日期不替论文日期。Gemma 3n [merged PR](https://github.com/huggingface/transformers/pull/39059) 公开时段 14:51:14Z 与 15:55:47Z 都在 BJT 06-26；[代码 commit](https://github.com/huggingface/transformers/commit/c63cfd6a833d629a74c098933017c61dd755969d) 与 [full-release guide](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) 具体事件需分开。后者的 `datePublished=2025-06-26` 不带时区，[合作伙伴博客精确 commit](https://github.com/huggingface/blog/commit/56f846179bebc220d6615d98300e92b5966fad03) 时间已经是 BJT 06-27；不能倒证各权重首次下载可用的 06-26 日期。
- Meta：[Blog 第 4 页](https://ai.meta.com/blog/?page=4) 穿过 06-18 与 06-27，后者为 Seamless Interaction，另有 06-11 V-JEPA 2、非时窗；类别定点搜机制及研究目录，不把 Llama 推广或榜次当模型贡献。
- Qwen：[旧博文列表第 2 页](https://qwenlm.github.io/page/2/) 从 06-27 TTS 到 06-05 Embedding 穿过本窗；[VLo 作者页](https://qwenlm.github.io/zh/blog/qwen-vlo/) 时间字段与仓库现实进入主分支日期冲突，见报告保留项。
- DeepSeek：[API release 列表](https://api-docs.deepseek.com/news/news250528) 两侧最近相关为 05-28 R1-0528、08-21 V3.1；Research/GitHub 定点检索 06-23～29 无新原始模型技术事件。当前仓库首页不作为完整的历史变更记录。
- Moonshot：[平台 Blog](https://platform.kimi.com/blog) 05-06 到 07-11；作者 [Kimi-Researcher](https://github.com/MoonshotAI/Kimi-Researcher/tree/project_page) 项目正文 06-20 及 K2 07-11 不在窗内。未扫无关联组织仓库。
- Z.ai：[Research](https://www.zhipuai.cn/zh/research) 首查，[release notes](https://docs.z.ai/release-notes/new-released) 和 GitHub `zai-org` 以日期和项目限定返回的公开原页不足恢复 2025-06 此日动态目录的完整切片；不是零结果断言。
- Seed：[foundation 技术页](https://seed.bytedance.com/en/blog_list/foundation) 06-25 Seed1.6 与 06-28 Seed1.6 POV 双侧；[06-26 Active Reward Modeling 托管条目](https://seed.bytedance.com/en/public_papers/active-reward-modeling-adaptive-preference-labeling-for-large-language-model-alignment) 与 [2502.04354v1](https://arxiv.org/abs/2502.04354v1) 相同作者、末层 Fisher 设计及训练主题，PMLR [正式卷](https://proceedings.mlr.press/v267/shen25c.html) 为 07-13～19；未获新修订差额，故不以机构再上架作首次。无同期 ICML 批量公开触发。
- ERNIE：[中文官方技术博客](https://ernie.baidu.com/blog/zh/) 和 [官方 4.5 发布](https://ernie.baidu.com/blog/zh/posts/ernie4.5/) 06-30；PDF 扉页 06-29 也晚于本窗，不以文心早期产品记录替报告。
- 小米：[MiMo 官方项目页](https://mimo.xiaomi.com/) 2025 年条目核至 05-12、06-04、09-19、10-21；[GitHub](https://github.com/XiaomiMiMo) 对具体模型补查，未找到本窗改动模型知识的原始发布。
- MiniMax：[国际技术/新闻](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)、GitHub 以 06-23～29 定点；M1 和 [MiniMax Agent](https://www.minimax.io/news/minimax-agent) 属 06-17/19，[Hailuo Video Agent](https://www.minimax.io/news/video-agent) 06-20；新旧 Blog 并非完整 2025 历史索引，本窗不由搜索未命中推全覆盖。
- 按需只检查具名的 DXT 打包产物与 PAT 既有实现背景；不存在由本窗材料可见信号触发的**新** MCP wire spec、正式会议批次或独立框架大版本发布。依赖材料的定点读取不扩扫每周列表。

腾讯混元及用户指定停查原件遵守停止边界：不发起请求，不尝试镜像、转换标识或替代路径，不计为已检查或零命中。
