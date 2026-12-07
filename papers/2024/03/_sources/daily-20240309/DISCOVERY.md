# 2024-03-09 Daily：发现、事件日期与筛选

默认覆盖北京时间 `2024-03-08`；2026-12-03 北京时间按当日范围恢复、核查。仅保存来源与筛选，不替正文证据或独立复核；非当日记录仅用于事件消歧。

## 每日机构来源

| 来源 | 查询边界和原始依据 | 筛选结果 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 的主题入口和 [OpenAI 官方 RSS](https://openai.com/news/rss.xml) 的 03-07～03-09 日期切片。RSS 实返 1437 条延伸至 2015-12-11，用 `pubDate` 转北京时间 | 本窗两条为 [管理层审查](https://openai.com/index/review-completed-altman-brockman-to-continue-to-lead-openai)及[董事会增员](https://openai.com/index/openai-announces-new-members-to-board-of-directors)，正文不改变模型训练、推理或评估接口；不作技术候选。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news)；用官方域 `model/Claude/research after:2024-03-05 before:2024-03-11` 定点，回原文核家族公告 | [Claude 3](https://www.anthropic.com/news/claude-3-family)日期 03-04，[Claude 3 Haiku](https://www.anthropic.com/news/claude-3-haiku) 03-13；在可见模型、Agent、可靠性与系统发布切片未找到 03-08 的另一份技术正文。 |
| SRC-GOOGLE-AI | [DeepMind 博客第 9 页](https://deepmind.google/blog/page/9/)的 02～03 月历史段、[Google Research 2024 年目录](https://research.google/pubs/?category=2024)、[3 月博客](https://research.google/blog/2024/03/)窗口邻近段及官方域 `March 8, 2024 model research transformer generative` | 博客切片覆盖 03-08 成文的 [Health-specific embeddings](https://research.google/blog/health-specific-embedding-tools-for-dermatology-and-pathology/)（面向皮肤及病理图像的专用嵌入 release，不新增可采用的通用融合或基础模型机制）；[Social Learning](https://research.google/blog/social-learning-collaborative-learning-with-large-language-models/)标 03-07，[Chain-of-table blog](https://research.google/blog/chain-of-table-evolving-tables-in-the-reasoning-chain-for-table-understanding/)标 03-11，均不当作窗内事件。原榜 2403.04182、2403.04547 为具名 Google 作者正文，按 arXiv 公告并入同族。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Meta AI 归档第 8 页](https://ai.meta.com/blog/?page=8)跨 02～03 月，及 `site:ai.meta.com generative FAIR model after:2024-03-06 before:2024-03-11` | 滚动入口未作为完整旧表；原榜 2403.04642 可回指 Meta 作者正文且已在 arXiv 去重，无另外同族当日 Blog 发布。 |
| SRC-QWEN | [官方博客第 8 页](https://qwenlm.github.io/page/8/)的最近两侧 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)（02-04）和 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/)（03-28），以页内 `datetime` 判断停点 | 未见跨过 03-08 的可见发布；TextMonkey 区分独立作者与借用 Qwen-VL 的模型关系。 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)近邻新闻定点与 [DeepSeek-VL 工件发布日志](https://github.com/deepseek-ai/DeepSeek-VL#2-release)，核 [2403.05525](https://arxiv.org/abs/2403.05525v1)与 [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2403.05525) | `v1` 提交 `2024-03-08 18:46Z` 已是北京时间 03-09；DataCite `registered=2024-03-11T01:48:11.000Z`、模型工件 03-11。提交不等公开，正式 release 不归此窗；现行新闻/文档的可见范围不证明历史全量（API 菜单 `/news/` 未返回有效历史）。 |
| SRC-MOONSHOT | [Kimi 平台技术博客](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog)、[原组织项目](https://github.com/orgs/MoonshotAI/repositories)，定点 `site:platform.kimi.com OR site:moonshot.cn March 2024 Kimi 3月8 发布 Moonshot` | 可回指的模型/长上下文/Agent 入口未见可定在本窗的独立技术正文；现行平台博客可见条目晚于窗口，不据此证明整段无发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可拆分的等价来源 | 未进入执行范围，不作零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[原组织](https://github.com/orgs/zai-org/repositories)和[发布说明](https://docs.z.ai/release-notes/new-released)按 GLM 架构、训练、推理、多模态定点，近邻以 [GLM-4 项目的模型日志](https://github.com/zai-org/GLM-4)交叉 | 未见可回指 03-08 的独立机制稿；现行 release notes 的可见段不当作 2024 年完整公告档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[原组织](https://github.com/orgs/ByteDance-Seed/repositories)和下述年筛 | 所返切片没有北京时间 03-08 目录日；少返的原始差额不能作「无稿」。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[原仓](https://github.com/PaddlePaddle/ERNIE)及[百度署名的 ERNIE 4.0 原发稿](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)附近按历史版本/架构/训练与推理查 | 官网当代入口偏后续迭代，原始稿仅作定点身份和日期核对，不把现行可见列表解释成完整 2024 历史；未有合格窗内命中。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)和[首代原项目](https://github.com/XiaomiMiMo/MiMo)，与 [首代论文](https://arxiv.org/abs/2505.07608v1)交叉 | 2025 年才发布该系列，本窗不适用。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[组织项目](https://github.com/orgs/MiniMax-AI/repositories)；按复用长上下文/模型架构/多模态主题定点，核 [abab6.5](https://www.minimax.io/news/abab65-series) 近邻 | 后设博客当前可见部分和 abab6.5（04-17）均不能作当窗技术事件；在可核的一方入口未定位 03-08 正文。 |

### Seed 年筛

[论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)与[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)发 `x-tt-locale: US`；`count=20`、按时间倒序，论文 token `0→20→40` 分别有 `19/18/10` 个实返 `sub_article_list`，`total=52`，40 页明确 `has_more=false`；博客 `0→20` 实返 `2/0`，声明 `total=31`，20 页结束，40 页复测为零。以 `ArticleMeta.ArticleID` 去重，`PublishDate` 毫秒转换北京时间；本窗两侧论文 ID26 为 03-02、ID220 为 03-10、ID75 为 03-20。03-10 目录条目回链 2025 年 arXiv，故目录字段不当作论文首公开。实返差额 `5/29` 隔离，仅在取得带被漏条目标题、公开日期与原文的官方材料时定点重开。

## arXiv

- [当期官方 cs/new 回放](https://web.archive.org/web/20240308171719id_/https://arxiv.org/list/cs/new)，CDX digest `D3ZZAJFZ3ATGZL4EZXQV7Z4TQZ5C6DR6`，SHA-256 `61117259560577f9b5807dfa2b77628fb4d88b5d5b9e475f703e30da33f4a114`。原页三个分组名标 `Fri, 8 Mar 24`，并给出从 `Wed 6 Mar` 至 `Thu 7 Mar` 接收并于 `Fri, 8 Mar` 公告；表头 `1–664`，逐 DT 恢复值 New 359 / Cross 37 / Replacement 268（未按家族去重，不是候选数）。Wayback `17:17:19Z` 已是北京时间 03-09，仅是捕获时刻；不能用它挪窗。[官方适用日程](https://info.arxiv.org/help/availability.html)的 Thursday 20:00 EST 公告（北京时间 Friday 09:00）及具名 DOI `registered` 印证日期，例如 [ALTO](https://api.datacite.org/dois/10.48550/arxiv.2403.04311) `02:34:59Z`、[QAQ](https://api.datacite.org/dois/10.48550/arxiv.2403.04643) `02:43:01Z`；仍不把登记当时刻或全球首发证书。
- 只用当日列表限定主题：cs.CL/LG/AI 看语言基础模型、ICL/translation、解码/后训练/偏好、Math、评估和模型可靠性；cs.DC/AR/PL/OS/PF 查 GPU/并行训练、计算、量化/KV、推理、编排、通信与 compiler；cs.CV/RO 看图文/音视频、多模态预训练与生成、世界状态、语言条件动作；cs.IR/MA 看 RAG/记忆/检索、人与 Agent 的工具/协作和代理执行（不扫描通用搜索、博弈、推荐等宽别）。先按类别和术语/同义表达定位（LLM/foundation model、diffusion/latent/token、world model/robot policy、parallel/distributed/GPU、search/retrieval、agent/tool/eval），再按标题与完整题摘解释实际作用；另检查相关分类中更通用的标题（如 Inference via Interpolation），不把关键词是否命中当贡献判断。单页到 664 就停止，不翻新版本大榜或扫 Catchup。
- 新投稿、cross 列表与替换均以 arXiv ID 去重，确认原榜条目、版本页 notes 与具名更早原件（有具体信号才查）。首批向 `root` 独立校准 ALTO、R2I、QAQ、RL 对照、7B 数学和推荐/综述/SLU、机构范围排除；后续按同规则补查。R2I 更早原件改变的是准入日期判断，不删除已经核过的确切 v1 证据。

### 代表性排除、重叠或保留线索

实际读榜内可疑题摘后按主题与理由记录代表性处置。后续期刊/正式发表可确认身份，不重算同一正文；只有读到具体修订差异才开启新事件。

| 项目 | 本窗区别和排除依据 |
| --- | --- |
| `2403.04253` R2I | [当日 v1](https://arxiv.org/html/2403.04253v1) §§3–4 与 2023 ALOE accepted 原稿 §3–4 已有同一 SSM/S3M 世界模型、并行训练与顺序想象、延迟奖励/重记忆/Memory Maze/经典 RL 案例，旧稿还报 DreamerV3 比较与 wall-time 信号。ICLR 格式、详扩附录和身份现状不把这些同核心变成本窗首次公开；无新增足以改变该决定的机制/主要对照。不将 2023 会议日期当精确首公开，不调旧报告。 |
| `2403.04121` Can Large Language Models Reason and Plan? | [arXiv 现行 notes](https://arxiv.org/abs/2403.04121) 显示实质正文重叠；[v1](https://arxiv.org/html/2403.04121v1) 的观点以已用的案例和已有 plan 验证作为主论据，本窗没有新增能单独归因的独立计划对照或失败机制。 |
| `2403.04256` / `2403.04260` | 联邦推荐以混合 ID/文本检索接 GPT 重排，或用小模型推理推荐序列，题摘落在具体推荐方案与榜单，不证通用 RAG/隐私或模型机制。 |
| `2403.04279` / `2403.04080` | 文生图控制和表单 OCR 两篇综述是入口/分类，没有具名新机制或可改变主线的负证据。 |
| `2403.04481` / `2403.04483` / `2403.03962` | spoken 多意图工作重编 benchmark 槽位与全项正确率，未呈现语言建模或不同推理执行边界；图指令/关键节点工作改的是各专项任务目标或输入格式。 |
| `2403.04031` / `2403.04666` | Sports 分段统计是以切题计分和 prompt 组合为主，未把上下文长度、信息量或模型变化控制成可复用机制；Telecom 切片只证特定行业样本上的模型选型。 |
| `2403.04222` / `2403.04307` / `2403.04306` | 分别是内部 softmax/参考特征拟合的 self-score、筛选难 prompt 和合成参考的幻觉套件、视觉专业/通用题盘点。所测人口和 reference 改变显著，未得到能独立修正已有置信或评估准则的对照；本窗反而由 CCP 直接分解同一 claim 的不确定性来源。 |
| `2403.04529` / `2403.04430` / `2403.04348` | 分别是联邦样本打分/阈值组合、端侧生成用于网络资源情景、强凸情形结合无偏压缩和局部训练的通信复杂度；题摘未形成当前 LLM 数据管线、KV 量化或真实大模型并行控制的可比证据。GRAWA 保留不同目的：局部 worker 更新、中心与通信这一明确的同步替代。 |
| `2403.04014` / `2403.04634` / `2403.04640` / `2403.04650` | 提示交互工具、GIF 专项扩散、CAT 的特定音视频问答、CBMF 的专用融合分别检查。CAT [v1](https://arxiv.org/html/2403.04640v1) §§3–4/Tables 6–8 含现成编码拼接、query 相关线索及 DPO；收益分落在不同数据/任务和自动评价人口，未结合能排替代解释的受控时序干预证明新的跨模态绑定规则。其余是任务与已有组件适配，不等对扩散主线、交互控制或统一编码的新证据。 |
| `2403.04303` / `2403.04200` / `2403.04539` / `2403.04714` | 低秩层共享只测检测 decoder，空洞卷积只证特定视觉路径，PUMA 与 Parendi 为存内计算管理和 RTL 仿真；摘要未把约束或对照实际连至本项目 LLM/基础多模态关键执行，不按 `efficient` 或 `parallel` 自动扩大。 |
| `2403.04651` / `2403.04370` / `2403.04359` / `2403.04205` | 通用 Cedar 授权引擎、传统协作优化、对称目标的低层 RL 与传统机器人控制，均非本窗 Agent 模型/工具执行或语言条件策略贡献。Cedar 的 ACL/SAT 等机制并非被判无价值，缺本窗 LLM/Agent 约束对应。 |
| `2403.04197` / `2403.04187` / `2403.03542` | 分子、蛋白和 PDE 为暂缓 AI for Science，不引用正文方法或结果。 |

### 新旧版本分离

官方榜的 `Replacements` 不是全部新论文。本次看目标日期可对应的 `vN`、旧中心机制的变更说明及必要 §§/图表；不会因 2026 年页面显示更高版本就把它归本日。

- 深入收录 `2311.00176v4`（从旧 v3 的域适配主线新增 70B 下问答、检索命中及脚本/摘要切片，§3）、`2311.04235v2`（v1 已有程序化规则和压力测试，新增 v2 §§3–4 的 base/IT 与常规榜的反例）、`2305.13733v2`（保留 v1 方法身份，收 §§3.4、4.2/Table 1 的人工与自动核对增量）。只审已列的防御性及测量结论，不保留攻击步骤或样例。
- `2403.00858v2` 在同 tokenizer 要求中澄清同一或子词表；方法、KLD 目标、接受率图和有限实测配置无新验证。`2403.02781v2`、`2403.03167v2`、`2403.03883v2` 去版式/交叉引用后的方法与实验实质一致。`2403.01432v2` 定点核 Fig. 3/Table 2：文字明确 rare-knowledge 检索切片和 ideal retrieval，原结论本已基于理想检索，同组结果仍不推出非理想检索下 RAG 普遍优越。`2402.19481v2` 的通信口径/相关引用变化没有新增延迟比较或上一去噪步状态机制；[原 v1 已有记录](../../02/README.md)。`2402.12226v3` 主要澄清图像 tokenizer 表达；`2402.14860v2` 补明确 50% 是模拟顶体现有模型条件，不是实际准确率/新测量。均不重算。
- `2403.03853v2` BI 定义、删除顺序和 §§3–5 反例（特别长输入的影响）仍在 v1 已可比较，主要补图注、格式和叙述；`2403.00986v2` 澄清同头 Q/K 匹配与校准语料，目标/预测和 GLUE 表未实质改判；`2403.03186v2` 加入少量实现和措辞说明，核心视觉/动作环和受限游戏评价并未变更。`2306.09251v3` 的 §3 关键四类 sampler 和 Theorems 1–4 对 score/Jacobian 误差与离散化假设的条件性结论仍在，证明叙述与排版增补不作为新算法。`2305.16344v2` 已有 v1 的表格/段落切分、检索、摘要和抽取流水线；重命名与近域评估不能支持新编排。`2309.05196v2` 同一受控写作研究，仍是模型撰写段贡献同质化的结论，不新增拟采用的基础系统命题。
- `2310.03400` 在 arXiv 替换信号中见到腾讯 AI Lab 联合署名，无法把该论文与暂停的腾讯材料边界可靠分开；不走替代入口、不采用、不记覆盖。`2402.16896` 等可疑安全主题只记录公告身份，不保留可用于漏洞、攻击或规避的操作信息；在本日未得其替换包含独立无害机制或证据变更的信号，不进入证据/Books。

## 具名按需入口

- `SRC-LLAMA-CPP`：[原项目合并列表](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-07&until=2024-03-09)的 `commitsRefRoute.commitGroups` 夹住北京日窗，以各 PR `MERGED` 和 `mergeCommitSha` 对这一组列表的 `committedDate`，不采用 patch 上的作者日期。目标日为 [#5824/e457fb3](https://github.com/ggml-org/llama.cpp/commit/e457fb3540e0aaec47cfde0abf784c213f9216ee) `18:41:50+08:00`、[#5944/515f7d0](https://github.com/ggml-org/llama.cpp/commit/515f7d0d4fce41c752fc253acf30707c3be2531e) `23:53:37+08:00`、[#5937/76e8688](https://github.com/ggml-org/llama.cpp/commit/76e868821a94072fbc87cb1fcca291694319eae8) `19:25:04+08:00`、[#5938/af37fd8](https://github.com/ggml-org/llama.cpp/commit/af37fd8b30e37ccbffdd82e6f48559e2fb7ce7dd) `18:40:02+08:00`；[MSVC 宏构建修复 #5643](https://github.com/ggml-org/llama.cpp/pull/5643)仅修日志兼容，没有改变模型执行或公共服务机制。[Mamba 支持 #5328](https://github.com/ggml-org/llama.cpp/pull/5328)虽然 PR 界面显示 Mar 8，merge commit `c2101a2e909ac7c08976d414e64e96c90ee5fa9e` 的 `committedDate` 为 `2024-03-08T17:31:00-05:00`，即北京时间 `2024-03-09T06:31:00+08:00`。前后相关日期只用作停止边界。
- `SRC-OPENREVIEW`：按 R2I 明确信号只查独立的 ICLR [1vDArHJ68h](https://openreview.net/forum?id=1vDArHJ68h)、ALOE [dWiYbyqfJP](https://openreview.net/forum?id=dWiYbyqfJP)，不扫会议。ICLR forum/API 进验证或 403，等价核心前稿由 [ALOE 2023 主办方接受表](https://sites.google.com/view/aloe2023/accepted-papers)、[日程](https://sites.google.com/view/aloe2023/home)与[2023 会议原文](https://openreview.net/pdf/dca5c44673bed14161deb34adddf10cdb83afc1e.pdf#page=2)限定；不会猜具体 OpenReview 上线时刻。对暂停的 `FDruZlKWUb` 在范围确认前的初始探测只返回验证/拒绝或无结果，未取得或使用任何题名、日期或正文；确认后不再请求该 ID 或等价入口。
