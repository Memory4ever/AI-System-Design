# 2024-12-14 Daily：来源、日期与筛选记录

执行于 2026-12-02 北京时间。独立窗口为北京时间 2024-12-13，即 UTC `[2024-12-12T16:00, 2024-12-13T16:00)`。只跑日源与实际触发的原件，无 Weekly / Catchup 反推。用户暂停腾讯混元整源、不可分材料及指明的 OpenReview 记录，不访问或换路；AI for Science 暂缓。

## 日源顺序与停止点

1. **OpenAI**：[Research](https://openai.com/research/)和[官方 RSS](https://openai.com/news/rss.xml)的 12-17 → 12-13 → 12-09 档；12-13 RSS 是机构新闻《Elon Musk wanted an OpenAI for-profit》，无研究增量。[12 Days](https://openai.com/12-days/)的[第 6 天官方视频](https://www.youtube.com/watch?v=NIQDnWlwYyQ) `liveBroadcastDetails.startTimestamp=2024-12-12T17:50:21+00:00`，`publishDate=2024-12-12T10:26:55-08:00`，均为北京 12-13。[Dec 12 Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)及[开发者复盘](https://forum.openai.com/en/public/videos/technical-success-office-hours-december-2024-2024-12-05)确认 Advanced Voice 移动端开始开放视频、屏幕及图像上传，用户层权限、席位与地区有限；语音“Santa”及新增媒体输入入口未公开新的模型训练、跨模态缓存、权限隔离或可比系统结果，不入选。随后 Projects 另属后续窗口，不混入。
2. **Anthropic**：[Research](https://www.anthropic.com/research)与[新闻 12-13 14:38:50Z 回放](https://web.archive.org/web/20241213143850/https://www.anthropic.com/news)，实际新闻载荷 `publishedOn=2024-12-12T20:06:00.000Z` 对应 [Elections and AI](https://www.anthropic.com/news/elections-ai-2024)，为北京 12-13；当前正文 JSON-LD 给当日 `00:00Z`，正文仅印 Dec 12，不用通用午夜字段压过当时的新闻记录。`id_` 的重放会跳到旧快照，不用于该时间核验。[Clio](https://www.anthropic.com/research/clio)已在北京 12-12 公布，选举稿只延伸到聚合用户使用个案、离线观察和政策流程，缺少覆盖/误判校准或方法对照，不重记 Clio 方法或由平台占比推安全增益。
3. **Google AI**：[Research 年档第一页](https://research.google/blog/2024/) 12-20、12-19 到 12-12、12-10；12-12 的太阳能估算是领域应用，不查正文。[DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)窗边和 `site:deepmind.google after:2024-12-12 before:2024-12-15 transformer model research`；没有把之前 Gemini 2、Genie 2 或 12-05 的会前综述当新发布。反向从官方 arXiv 当窗 #378 核 Google Research 的 [Spectral Image Tokenizer 机构页](https://research.google/pubs/spectral-image-tokenizer/)；该页现标 ICCV 2025，日期用 arXiv 公告，候选只列一处。
4. **Meta / FAIR**：[Research](https://ai.meta.com/research/)、[官方目录 p11](https://ai.meta.com/global_search/?page=11)与 [FAIR 综合更新](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/) Dec 12–11 切片。综合稿只印 Dec 12；[官方社交稿](https://www.linkedin.com/posts/aiatmeta_new-research-models-and-datasets-from-meta-activity-7273135794293227520-p3un)确认为发布家族线索，不拿活动 ID 衍生时间给全部子材料定首发。按下节区分当日开放事件、已公开论文和仍未定日的材料；不重计 Croissant、CLIP 旧核心、Flow Matching 教程、Watermark Anything 旧论文机制。
5. **Qwen**：[官方 RSS](https://qwenlm.github.io/blog/index.xml)从本地 12-25 QVQ 回退至 11-28 QwQ Preview，中间无条目。
6. **DeepSeek**：[API 变更档](https://api-docs.deepseek.com/updates/)及 [V2.5 权重公告](https://www.deepseek.com/news/v2-5-final/)的 12-26 V3 → 12-10 V2.5 → 09-05 边界；无已确定本窗独立研究事件，API 日志不替代全权重史。
7. **Moonshot / Kimi**：[平台变更](https://platform.kimi.com/blog/posts/changelog) 2025-01-13 → 2024-12-02 → 11-04，[官方组织](https://github.com/MoonshotAI)和 `site:platform.kimi.com OR site:github.com/MoonshotAI after:2024-12-12 before:2024-12-15 Kimi moonshot long context model` 查相关项目；无确定当窗事件，不外推到所有隐藏历史修订。
8. **腾讯混元**：用户暂停整个源和不可分材料；不访问、不以 arXiv、作者仓库、镜像或查询绕行，不判无命中。
9. **智谱**：[官方 Research](https://www.zhipuai.cn/zh/research)、[技术公告](https://www.zhipuai.cn/en/news?tab=2) 2024-12-30 与 11-29/28 边界，[发布说明](https://docs.z.ai/release-notes/new-released)及[组织](https://github.com/zai-org)目录；用 `after:2024-12-12 before:2024-12-15 GLM model research` 对官方域定点，未恢复具目标日边界的旧研究目录。
10. **Seed**：[2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)取 `x-tt-locale: US` 的 `sub_article_list`，首屏 19 个，最近为 12-19（274/241）→ 12-08（231）→ 12-03（149），止于 10-03；阈值已越窗。[2024 博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)首屏只有 12-12 系统软件联合实验室、10-11 联合研究中心公告，`page_token=20` 为空且 `has_more=false`；12-12 联合实验室是合作组织公告，未披露训练系统新机制，日期不继续追。验证不覆盖其它语区空接口。
11. **百度 ERNIE**：[技术博客](https://ernie.baidu.com/blog/zh/)、[组织项目](https://github.com/PaddlePaddle/ERNIE)与[千帆变更日志 2024 年 12 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年12月) 12-19 → 12-13 → 12-12。12-13 一条 SDK（Chat V2 已存在，Java SDK 新增接口、Python SDK 新增 function call 支持），不是新模型、推理调度或 Agent 调用语义；另一个 12-13 `flag` 属 2023，不混入。旧技术博客索引无法据此确认齐全。
12. **小米 MiMo**：[研究主页](https://mimo.xiaomi.com/)与[官方中期报告第 11 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)明确注册的 MiMo 首个开源语言模型在 2025-04；本窗不适用，不代表小米其它研究不存在。
13. **MiniMax**：[中](https://www.minimaxi.com/blog)/[英 Blog](https://www.minimax.io/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)及 `site:minimaxi.com OR site:minimax.io OR site:hailuoai.com after:2024-12-12 before:2024-12-15 MiniMax model research release`；找到前期 08-31 合作日及后续 MiniMax-01，无可界定本窗的现行旧技术档。
14. **arXiv**：[官方 CS 存档](https://web.archive.org/web/20241213024646id_/https://arxiv.org/list/cs/new)，首题 `Showing new listings for Friday, 13 December 2024`、快照 `2024-12-13T02:46:46Z`，一页标 `Total of 755 entries`、`Showing up to 2000 entries per page`，New #1–395（`2412.09627`）、Cross #396–441（`2412.09594`）、Replacement #442–755（`2412.08009`）。按[接近目标期的官方时间表](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)和[当年假日表](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)对应 12-12 20:00 EST 公告，即北京 12-13；不从 v1 单独提交日期推首公开。755 是原始宽页条目，非候选、非全文队列。

## arXiv 主线切片与代表排除

分别检查 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 主／次分类。主题为模型架构与表示（语言模型、Transformer、MoE、注意力、token/latent、position），训练（预/后训练、optimizer、LoRA、蒸馏、数据与并行）、推理（quantization、GPU/kernel、执行和延迟）、评测／Agent（reasoning、RAG、model judge、工具轨迹、workflow），多模态与生成（视频/语音、扩散/flow、world/VLA、生成编码）。用同义词查询配合相关标题跨段复看（例如只写 **Phi-4 Technical Report** 的 #83），可能相关的读完整当窗题摘，然后才按贡献准入，按 canonical ID 跨类去重。通用分布式、传统领域分类/预测、AI for Science 及操作性攻击材料不送深审；以下是代表性判断，不是全页 755 条逐项关闭。

- `#10 2412.08683` 越南语语音抑郁分类，问题和结果都是临床识别；不从其 attention 名称推基础语音表示机制。`#80 2412.08902` 在图邻接块按稀疏特征选择 CUDA/Tensor Core；摘要及其 GNN 训练对照只界定图工作量，未证明本项目关心的语言模型执行／部署设计。`#136 2412.09012` 填字题有错误分析，但只覆盖特定语言谜面和少数模型，不把难度排名当通用能力层。`#233 2412.09237` 模拟电商用户，记忆与小世界假设改变社会仿真负载，未隔离可迁移的 Agent 执行或治理机制。`#374 2412.09603` 是以人类视觉任务为题的新 benchmark，主要提供分任务得分，未把人类视觉机制与系统失效归因区分开。`#256 2412.09283` 构建视频实例级字幕及推理改写，闭合点是本协议下的字幕/生成质量，不能把多工具 data pipeline 当可验证实例归因；保留同类可控数据对照更直接的 Euclid。明显以操控/绕过为核心的安全命中不查攻击正文或实现；防御评价也只记录能力边界。
- `#51` HadaCore [IBM/Meta 作者博客](https://pytorch.org/blog/hadacore/) 12-02 已公开同一 Tensor Core FWHT、Dao 对照和 Llama3 量化准确性检查；本窗 arXiv 归档不重计同机制首发。`#40` jina-clip-v2 的[作者模型](https://jina.ai/models/jina-clip-v2/)、[作者发布](https://jina.ai/news/jina-clip-v2-multilingual-multimodal-embeddings-for-text-and-images/)已公开多语同一空间和 Matryoshka 截断；v1 §4.4/§5.2 扩展了选定模型的维度/训练分析，但不改变同模型相同归一的截断和两路消费设计，不重复同一发布。`#3` 行为树变成带数据传递/监控的 Haskell 编排 DSL，对现有控制编程有价值；仅小例和 BT 转译，未给 LLM/模型可替换组件、恢复或工具契约的直接实验，不把同名 autonomous agent 当必收。

## 重要修订定点

版本取官方回放条目自身 HTML 链接，而非当前最新 v。只在确定本次增量所需的机制、正文及证据位置比较旧版。

| 公告项 | 精确版和处置 |
| --- | --- |
| #459 | [AdaStop v3](https://arxiv.org/html/2306.10882v3) 相对 [v2](https://arxiv.org/html/2306.10882v2) 有方向判错、集中性及固定任务的适用限制；早停 v2 已有；保留修订 |
| #478 | [PowerInfer v2](https://arxiv.org/html/2312.12456v2) 首面 DOI 10.1145/3694715.3695964 同 [ACM SOSP 2024](https://doi.org/10.1145/3694715.3695964)，出版方正文早在 2024-11-15；不把已公开 camera-ready 的本窗 arXiv 同步算新结论 |
| #491 | [ProSparse v5](https://arxiv.org/html/2402.13516v5) 将 SFT/参数表重组织附录；[v4](https://arxiv.org/html/2402.13516v4) 已有稀疏模型 SFT 问题、约束与表，未据格式变化重入 |
| #501 | [Counting-Stars v4](https://arxiv.org/html/2403.11802v4) 细化双语题型证据，新增 F1 报告，影响评价读数；保留修订 |
| #539 | [PowerInfer-2 v3](https://arxiv.org/html/2406.06282v3) 从 [v2](https://arxiv.org/html/2406.06282v2) CPU-centric decode 到混合及动态比例 §4.1.2–3；保留修订，不称新框架首发 |
| #540 | [OmegaPRM v2](https://arxiv.org/html/2406.06592v2) 相对 [v1](https://arxiv.org/html/2406.06592v1) 扩展 Gemini/Gemma 延伸对照和效率边界；保留修订 |
| #545 | [RoPE Extensions v3](https://arxiv.org/html/2406.13282v3) 排除：独立终审确认 [v2](https://arxiv.org/html/2406.13282v2) 已有 MiniMA-2-3B 与 LLaMA-2-13B 的 PPL、Attention 图和 needle（App. A/B Fig. 4–9），同值 JS 表与熵/错误现象。v3 App. C 补逐生成位置的注意力熵计算并平均，及正文样本数等信息，未改变既有配置结果或设计边界；不作新修订入选。 |
| #559 | [Forecasting GPU Performance v3](https://arxiv.org/html/2407.13853v3) 已标次年 ASPLOS 接收，§4–5 的推理对照、测量口径并非因此成为新实验；对比 [v2](https://arxiv.org/html/2407.13853v2) 不因发表标记重计 |
| #583 | [Unlearning or Concealment v2](https://arxiv.org/html/2409.05668v2) 将原附录限制、分指标和对照前移并细分；两种评分和 ESD/AC/SDD 比较在 [v1](https://arxiv.org/html/2409.05668v1) 已存在，未发现新防护能力或一项新否证；只作防御评价边界，不提取规避方法 |
| #618 / #628 | [HEXA-MoE v3](https://arxiv.org/html/2411.01288v3) 并非现在可见 v4，核心执行／通信机制仍是 [v2](https://arxiv.org/html/2411.01288v2)；[ASER v2](https://arxiv.org/html/2411.07762v2) 归档接收稿，相同 W4A8/W4A6 主对照与补偿机制已在 [v1](https://arxiv.org/html/2411.07762v1)，不因接收重新计分 |
| #687 / #711 | [DriveMM v2](https://arxiv.org/html/2412.07689v2)、[Directed Scene Graph v2](https://arxiv.org/html/2412.08614v2) 核标题、核心方法与评价章节；未发现新增可归因对照或反例，保留原事件判断，不把格式/补链接当重要修订 |

## Meta 的代码开放事件与会议定点

查 [GHArchive 2024-12-12 23 时 UTC](https://data.gharchive.org/2024-12-12-23.json.gz) 与 [2024-12-13 00 时 UTC](https://data.gharchive.org/2024-12-13-0.json.gz)，按 `type=PublicEvent` 过滤对应 `repo.name`，取原记录 `id / created_at`。这是项目从私有转公开的事件，不把 repo `created_at`、私有期间 push 的原时刻、库站卡片或报告 PDF 生成日期当首发。

| 家族及事件 | GHArchive `id` / `created_at` UTC | 与正文的关系 |
| --- | --- | --- |
| [Video Seal](https://github.com/facebookresearch/videoseal) | `44746888931` / `2024-12-12T23:53:13Z` | 当窗 #334 同一方法，paper v1 与代码只列一家族 |
| [OmniSealBench](https://github.com/facebookresearch/omnisealbench) | `44746887284` / `2024-12-12T23:53:07Z` | 独立覆盖图像/视频/音频水印的联合评估入口；发布标签/榜单规模不作 Video Seal 性能证据，不另计家族 |
| [Large Concept Models](https://github.com/facebookresearch/large_concept_model) | `44747241918` / `2024-12-13T00:14:06Z` | 当窗 #48 v1；BJT 同日两个事件，不重计候选 |
| [Motivo](https://github.com/facebookresearch/metamotivo)、[HumEnv](https://github.com/facebookresearch/humenv) | `44747682350` / `2024-12-13T00:40:11Z`；`44747686772` / `00:40:26Z` | 同一家族的可核开放事件；同小时较早 WatchEvent `44747036121` `00:02:07Z` 也在本日，且不能当正式 release 精确时刻。HF `metamotivo-S-1` 的创建/末次模型 commit 早于这一批，并不证明权重何时对所有人可见 |
| [ExploreToM](https://github.com/facebookresearch/ExploreToM) | `44747822877` / `2024-12-13T00:48:22Z` | 当窗仅采用代码公开事件和官方机制概述；[arXiv v1](https://arxiv.org/abs/2412.12175v1)不是这批，不倒填版本 |
| [BLT](https://github.com/facebookresearch/blt) | `44747974739` / `2024-12-13T00:57:13Z` | 当窗为代码开放；[arXiv v1](https://arxiv.org/abs/2412.09871v1)未出现在这批官方页，后稿只作机制证据，不给首次正文虚构日期 |

[NeurIPS 2024 会期](https://neurips.cc/Conferences/2024/Dates)只触发上述已命中家族的身份核查，不扩成扫描全部会议。Motivo 的同题有会期原稿索引信号，不能以 Meta 卡片或 2025 arXiv 提交声称本窗首稿；能明确落窗的是代码及环境开放这一事件。任何无法与用户暂停项明确区分的入口均保持暂停。

以 [BLT 初始提交](https://github.com/facebookresearch/blt/commit/bcc039bb75aec70385fd5c148497d4ae86b526b5)、[Motivo 初始提交](https://github.com/facebookresearch/metamotivo/commit/387111ee7952817b64dd2abb72c5aa84e3c19b64)及 [ExploreToM 初始提交](https://github.com/facebookresearch/ExploreToM/commit/812b52f5e1f9c3bd2259090188d1282e10991e28)确认公开的不是只有 README 的壳；分别可见模型配置/执行、模拟环境评估/策略代码和故事状态跟踪测试。不以提交时间当公开时间，也不声称运行复现。[Memory Layers 官方介绍](https://ai.meta.com/research/publications/memory-layers-at-scale/)只有日期级, [仓库](https://github.com/facebookresearch/memory)首见公开观察为 `WatchEvent 2024-12-12T23:43:57Z`（只给本窗可见的上界，非源首次公开）。[12-16 官方回放](https://web.archive.org/web/20241216023601id_/https://arxiv.org/list/cs/new)出现 `2412.09764v1` 与 `2412.09871v1`，[12-18 回放](https://web.archive.org/web/20241218032741id_/https://arxiv.org/list/cs/new)出现 `2412.12175v1`；不按 arXiv 提交时间改归属。[Flow Matching Guide](https://ai.meta.com/research/publications/flow-matching-guide-and-code/)正文 12-10 早于本窗，本次综合稿无另一个新机制。

## 表外定点

- [Microsoft Research](https://www.microsoft.com/en-us/research/publication/phi-4-technical-report/)是从当窗 arXiv New #83 定点展开，不扫描机构其它工作。`2412.08905v1` 提交/报告 PDF 元数据不替代公告；官方 MSR-TR-2024-57、[Azure 发布稿](https://techcommunity.microsoft.com/blog/aiplatformblog/introducing-phi-4-microsoft%E2%80%99s-newest-small-language-model-specializing-in-comple/4357090)及 [HF 模型卡](https://huggingface.co/microsoft/phi-4)同一家族。HF `createdAt=2024-12-11T11:47:29.000Z` 不证明当时已公开，当前 Azure 稿亦更新过，不能回填当日权重许可或下载状态；本窗认定首个核实的完整技术报告，不判权重首次公开。
