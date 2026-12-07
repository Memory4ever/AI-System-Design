# 2024-03-08 Daily：来源恢复起点

窗口为北京时间 `2024-03-07`。这里只保存已核到的原始入口、日期边界和待校准线索；不代表覆盖、候选、证据或 Books 已验收。恢复时依当前合同检查其余每日与实际触发来源；不纳入已暂停的来源、阶段与身份，不使用 Catchup。

## arXiv 公告原件

- [arXiv 原公告回放](https://web.archive.org/web/20240307020256id_/https://arxiv.org/list/cs/new)，CDX digest `DLDAHS76HBYISV73FLZHCMIHWBJGQSPB`，原响应 SHA-256 `469b0ecaa7cab6244f6140577ce5590a084097e532b3c9c6f2782cfa516f3437`。页面三组标题均为 `Thu, 7 Mar 24`，全页 New 315、Cross-lists 60、Replacements 214。抓取时刻不是公告时刻。
- [DataCite 登记对照](https://api.datacite.org/dois?query=registered%3A%5B2024-03-06T16%3A00%3A00.000Z%20TO%202024-03-07T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=1) 的 `meta.total=736` 是 arXiv 登记入口的宽数量，非 CS 公告计数或候选。约定按本日实际主题筛标题、可能相关再读题摘，不逐条处理 589 个公告身份。
- 优先核验的题摘线索：`2403.03507` 低秩梯度投影与全参数更新、`2403.03867` 线性表示涌现的受限模型、`2403.03853` 层删减判据、`2403.03870` token 级生成模型路由。另复查多模态的 `2403.03431`、训练数据的 `2403.03894`、泛化反例的 `2403.03942` 是否实际跨过本项目准入。未为这些线索打分或作 Books 决定。

## 具名来源定位

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml) 实返 1,437 条至 2015-12-11，按发布日期换算北京，2024-03-06 的近邻条目为客户案例，03-08 为公司治理公告，所返列表内无 03-07 原件。机构实际覆盖仍按日报来源表作有界说明。
- [Anthropic Claude 3 家族](https://www.anthropic.com/news/claude-3-family)为 03-04，[Haiku 上线](https://www.anthropic.com/news/claude-3-haiku)为 03-13；二者不能作为 03-07 发布。此处只是同家族时间夹界，不替其他近邻研究入口核查。
- [Google Research Social Learning](https://research.google/blog/social-learning-collaborative-learning-with-large-language-models/)确实标 03-07，但其所链接的 [2312.11441](https://arxiv.org/abs/2312.11441v1) 原稿与相同教学机制在 2023 年已有 v1，2024-02-08 已提交 v2。必须区分博客解说与新技术证据；还需对照影响准入的实际增量。DeepMind [博客第 9 页](https://deepmind.google/blog/page/9/)的 Gemini 1.5、Gemma 和 SIMA 只是日期边界。
- [DeepSeek-VL 官方 release log](https://github.com/deepseek-ai/DeepSeek-VL#2-release)核模型家族工件为 03-11；[该论文 DOI](https://api.datacite.org/dois/10.48550/arxiv.2403.05525) v1 提交 03-08 18:46Z、登记 03-11 01:48:11Z，不能提前归到 03-07。

以上为预检原始记录。下面是本日作者侧的后续核查与停止点；不替代日报 §6 的独立终审。

## 公告切片与身份

执行窗口：北京时间 `2024-03-07`（对应 UTC `[2024-03-06T16:00:00Z, 2024-03-07T16:00:00Z)`）；检查于 `2026-12-03T07:31:00+08:00` 记录。官方原榜页面总范围 `1–589`，New 至 #315 / Cross-lists 至 #375 / Replacements 至 #589；整页宽榜只作为一个已恢复的标题发现入口。

- 先在 CS 相关分类/交叉类别中切语言模型训练（投影优化、偏好数据、蒸馏、适配）、层与表示、推理生成和长上下文；再看跨模态生成、点云/运动学/动作、Agent 工具与评估；以 cs.DC/AR/PL/OS/PF 的系统语义找 GPU/并行/内核/编译/执行计划，以 cs.IR/MA 核检索目标和协作。实际标题检索使用 `attention / language model / Transformer / token / pruning / quant / embedding / diffusion / multimodal / world model / motion / GPU / kernel / compile / parallel / agent / prompt / distill / reward / retrieval / optimization` 等词根后做标题补检，不将关键词匹配等于贡献。Cross-lists 的医学、领域模拟与一般优化不扩大审阅池；同 ID 跨分类只读一份原稿。
- 独立首批准入校准覆盖 GaLore、Linear Representations、ShortGPT、Co-LLM、Heuristic Core、Stable Diffusion 编辑六项；同时抽核 Social Learning 旧正文、DeepSeek-VL 窗外及领域应用排除。每项的约束、机制和反侧据 exact-v1 下沉。进一步看完整题摘、决定性正文和许可范围；末批（IRCoder、MoA、Backtracing、NoiseCollage、CoT 蒸馏）以具体设计变化留给终审核准，不假称已独立复核。
- 16 个 v1 家族均在 New：#30 `03329`，#38 `03348`，#69 `03419`，#74 `03431`，#75 `03432`，#101 `03485`，#114 `03507`，#261 `03852`，#262 `03853`，#272 `03867`，#274 `03870`，#286 `03890`，#288 `03894`，#308 `03942`，#314 `03954`，#315 `03956`（均前缀 `2403.`）。以同日榜头和作者精确 v1 链绑定，不把 abstract 的提交时间改成公开时间；可见选中条目的状态与记录未指向撤回或纠错。本日报没有依现行版本把 v2/v3 回投 v1：例如 ShortGPT v2 提交 `2024-03-07 16:21:09Z` 已在本窗后；D²O 的 v1 与晚期版本标题不同。

### 代表性筛出，不是另一个候选表

| 原件 | 检查深度 | 具体理由 |
| --- | --- | --- |
| [2403.03442](https://arxiv.org/abs/2403.03442)、[2403.03377](https://arxiv.org/abs/2403.03377) | 系统词标题、目标明确时停 | CAM 仿真、通用 FaaS kernel-bypass；不能把系统词或相似部署瓶颈当 LLM 推训机制。 |
| [2403.03699](https://arxiv.org/abs/2403.03699) | 题摘 | 模型并行综述与既有案例，不提出需重选 collective、执行计划、状态责任或新可比数据。 |
| [2403.03514](https://arxiv.org/abs/2403.03514)、[2403.03864](https://arxiv.org/abs/2403.03864) | 完整题摘 | 中文长上下文题库/规模、自动生成的多模态 puzzles 有任务证据；窗口长度或选择题近随机不足以识别可迁移的上下文/视觉机制。 |
| [2403.03558](https://arxiv.org/abs/2403.03558) | 完整题摘 | 算术题不可回答分类与拒答的局部基线可作评价线索，但文本匹配/公式检查与跨模型对比没有分解改变模型回答性的机制，不把它立为通用幻觉方案。 |
| [2403.03636](https://arxiv.org/abs/2403.03636)、[2403.03788](https://arxiv.org/abs/2403.03788) | 完整题摘 | 表格 Planner/Informer/Retriever、PPT 多扰动/版本设置，未识别可迁移的提交/恢复或软件接口机制；组合退化的局部观察不写成普适稳定性阶次。 |
| [2403.03893](https://arxiv.org/abs/2403.03893) | 完整题摘，防御层面 | 翻译出的九语种数据下比较已有微调与检索成分，提示低资源与翻译质量混杂；不据此对生产防御或跨语安全给保证，不扩写操作细节。 |
| [2403.03900](https://arxiv.org/abs/2403.03900)、[2403.03883](https://arxiv.org/abs/2403.03883) | 题名与主题 | 推荐或法律垂域适用，不由使用 Mamba/LLM 升格为主线通用机制。 |
| [2403.03542](https://arxiv.org/abs/2403.03542) | 标题/范围 | PDE 求解为暂缓领域，不借训练/生成通用节点重新纳入。其他生物、医学、科研应用同理；不读取或转述受限操作。 |
| `2403.03792`、`2403.03897`、`2403.03945` | 公告身份/安全信号；不展开 | 不采用攻击、利用或复现路径；良性证据仅在另外符合边界的独立防御评估项中审阅。 |

### 本日修订差额

从原榜相关标题定位 Replacement，再据对应历史版本、决定性章节/表格核差，未用当前版顶替：

- #440 [2308.01154 v2](https://arxiv.org/html/2308.01154v2) → [v3](https://arxiv.org/html/2308.01154v3)：随机标签控制已在 v2 图 1 和 §4.2，v3 将其拆图；追加文献背景、图题及更详尽解释不新增训练结论。v3 之外的后续稿未用。
- #499 [2311.14479 v1](https://arxiv.org/html/2311.14479v1) → [v2](https://arxiv.org/html/2311.14479v2)：公式、组合/投机推理主路径和决定性表 5–7 已有，修改展示和行文，并未改变采用判断。
- #556 [2402.17766 v1](https://arxiv.org/html/2402.17766v1) → [v2](https://arxiv.org/html/2402.17766v2)：主要方法及绝大多数正文相同；图 4、表 5 的描述/引用差额不改变几何编码或 grounding 对照结论。
- #576 [2403.02332 v2](https://arxiv.org/html/2403.02332v2) → [v3](https://arxiv.org/html/2403.02332v3)：比较图 2–5、表 1–2；首帧 K/V、运动查询及同步三支均已有，修改表达和图注，并未增加该技巧的应用支撑。#582 [2403.02781 v1](https://arxiv.org/html/2403.02781v1) → [v2](https://arxiv.org/html/2403.02781v2)，对比正文章节、表注和方法，未发现本窗实质变化。
- #511 `2312.14197v2` 有不同评测及消融信号，不能写成仅排版。其安全与可能等价身份已隔离，未用于候选、覆盖或书稿，不查询任何用户暂停 ID，也不输出攻击细节；按日报 §5 恢复条件处理。

## 一方目录、定点程序与触发边界

- OpenAI RSS 03-06 相邻含客户使用报道，03-08 为治理。Anthropic [Newsroom 旧日期视图](https://www.anthropic.com/news?subjects=alignment) 定点读到 02-29 prompt 与 03-04/03-13 模型边界，到此停止。03-07 [Google 博文](https://research.google/blog/social-learning-collaborative-learning-with-large-language-models/) 与 [2312.11441 v1](https://arxiv.org/html/2312.11441v1)、[v2](https://arxiv.org/html/2312.11441v2) 核心教学/同伴消息、准确性/隐私评估已相同，未发现新增技术试验；Google [3 月档](https://research.google/blog/2024/03/) 的 Croissant 日期是 03-06，DeepMind [页 9](https://deepmind.google/blog/page/9/) 的 Gemini/Gemma、SIMA 为相邻线索。公平起见，不依据单页没有新条目推演整个机构。
- Meta [历史第 8 页](https://ai.meta.com/blog/?page=8) 可见 02-15 V-JEPA、03-20 SceneScript，页 9 复核夹界；[IWM](https://arxiv.org/abs/2403.00504v1) 不是此日新身份。GaLore 为具名稿同家族，机构署名不新增事件。Qwen [1.5](https://qwenlm.github.io/blog/qwen1.5/) 的日期字段是 02-04，[1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 是 03-28；旧项目版本日志与 Blog 给同系列边界。DeepSeek 定点核 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[VL 日志](https://github.com/deepseek-ai/DeepSeek-VL#2-release) 与上面的 DOI，止于具名主线。
- Moonshot [现有 Blog](https://platform.kimi.com/blog) 可见 2024 dated 项止于 05-29，组织仓 [入口](https://github.com/orgs/MoonshotAI/repositories) 本代具名长上下文检索未补历史档。智谱 [Research](https://www.zhipuai.cn/zh/research)、[ChatGLM3](https://github.com/zai-org/ChatGLM3)、[发布说明](https://docs.z.ai/release-notes/new-released) 与 [CogView 工件](https://github.com/zai-org/CogView4) 可见型号不能给 03-07 的目录快照。ERNIE [现站](https://ernie.baidu.com/blog/zh/) 与 [现仓](https://github.com/PaddlePaddle/ERNIE) 不回补全窗；[一方财报](https://ir.baidu.com/static-files/f4006310-1a98-4d86-89a1-edfea1ef5d0e?os=a#page=1) 只确认 ERNIE 4.0 已在 2023-11 之前上线的身份边界。MiniMax [中/英研究](https://www.minimax.io/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[01 稿](https://arxiv.org/abs/2501.08313v1)、[abab 公开新闻](https://www.minimax.io/news/3-billion-interactions) 日期离窗较远。先保留各自断档及恢复条件，不虚写零项。MiMo [项目](https://mimo.xiaomi.com/) 与 [2025-05 v1](https://arxiv.org/abs/2505.07608v1) 核出是未来项目，不适用。腾讯混元停用入口无调用。
- Seed 一方 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) / [文章](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 同查询换 `page_token=0/20/40`，头字段 `x-tt-locale: US`。论文页 19/18/10、`total=52`，40 终页；博客页 2/0/0、`total=31`，20 已终页，40 为同语法空行对照。按 ArticleID 和日期原字段换北京时，临界论文卡 `26=1709308800000`（03-02，[2402.13929](https://arxiv.org/abs/2402.13929)），`220=1710000000000`（03-10，回链 [2503.07906](https://arxiv.org/abs/2503.07906)，说明目录会回填），`75=1710864000000`（03-20，[2402.09368](https://arxiv.org/abs/2402.09368)）。可见集合无 03-07；差额 5/29 不外推。
- llama.cpp [提交 REST](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-03-06T16:00:00Z&until=2024-03-07T16:00:00Z) 实返六项，另核 [HTML 邻界](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-06&until=2024-03-08)。[#5914 源码差](https://github.com/ggml-org/llama.cpp/pull/5914/files) 10:42:39Z 为已有 handler 增两个别名（含 `/v1/completions`），不是已有 OpenAI chat API 的新协议/完整兼容；[#5882](https://github.com/ggml-org/llama.cpp/pull/5882) 09:41:53Z 整理 reuse cache token 列表与处理计数/slot 账务，未改变已有缓存调度路线；[#5901](https://github.com/ggml-org/llama.cpp/pull/5901) 08:34:32Z 放置修复同窗 [#5918](https://github.com/ggml-org/llama.cpp/pull/5918) 回退，不授修复结果；[#5924](https://github.com/ggml-org/llama.cpp/pull/5924) 14:32:38Z 增 embeddings benchmark 入口，无算法或性能结论；[#5906](https://github.com/ggml-org/llama.cpp/pull/5906) 前一 UTC 日 20:42:23Z 为 glibc syscall 名兼容，算在本窗。邻段 [#5328](https://github.com/ggml-org/llama.cpp/pull/5328) `merged_at=2024-03-08T22:31:00Z`（北京 03-09），不将分支提交时间当合入。未运行。
- LM Evaluation Harness [HTML 历史](https://github.com/EleutherAI/lm-evaluation-harness/commits/main/?since=2024-03-06&until=2024-03-08) 按时区归组，重点原件 [#1533 差异](https://github.com/EleutherAI/lm-evaluation-harness/pull/1533/files) `2024-03-06T18:09:33Z`：配置取值/reporting 约束、校验和未用 decontamination 字段清理，未形成新评分口径；[#1536](https://github.com/EleutherAI/lm-evaluation-harness/pull/1536) `2024-03-06T20:58:07Z` 为安装说明。真会影响 KMMLU few-shot 的 [#1502](https://github.com/EleutherAI/lm-evaluation-harness/pull/1502) `2024-03-06T15:10:09Z` 在北京当日零点之前，不漏算为本窗。此处只查明相关 PR，不遍历其他仓。
- 按需未形成窗内发布触发：用具名 [MLPerf v4.0 结果](https://mlcommons.org/2024/03/mlperf-inference-v4/) 03-27、[JAX change log](https://docs.jax.dev/en/latest/changelog.html) 0.4.25/26 02-26/04-03、[TRT-LLM v0.8.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.8.0) 02-29/[v0.9.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.9.0) 04-16 作定点日期界限；一般 TensorRT 归档手册的维护日期不代表 TRT-LLM 实现发布。会议仅看当年时间边界（[ICLR](https://iclr.cc/Conferences/2024/Dates)、[MLSys proceedings](https://proceedings.mlsys.org/)、[NSDI](https://www.usenix.org/conference/nsdi24/technical-sessions)），不扫描投稿旧史或暂停身份。未使用每周入口或 Catchup。
