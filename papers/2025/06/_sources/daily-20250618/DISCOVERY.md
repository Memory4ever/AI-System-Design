# 2025-06-18 Daily：来源和分层筛选

执行：2026-11-23，Asia/Shanghai；观察窗口只为 2025-06-17 北京时间自然日。索引日期、提交、发布、抓取及复核的角色分开。已暂停的来源不查询，宽公告不把范围外项目带入筛选。

## arXiv

- [2025-06-17 arXiv CS 公告的 Internet Archive 副本](https://web.archive.org/web/20250617131712id_/https://arxiv.org/list/cs/new)：先用 [availability API](https://archive.org/wayback/available?url=arxiv.org/list/cs/new&timestamp=20250617130000) 定位 `20250617131712`，CDX 返回 503，第一次回放 25 秒只读到 3.94 MB；随后重新完整获取并检查头、尾及栏目。官方标题 `Showing new listings for Tuesday, 17 June 2025`，实际显示 New 910/910、Cross 104/104、Replacement 596/596，共 1,610 条目录记录。归档获取时刻 13:17:12Z 落北京时间当天；日期使用公告日，不把抓取时刻当首公开。原件 [ARXIV_CS_ANNOUNCEMENT.html](ARXIV_CS_ANNOUNCEMENT.html)。
- 分类并集：`cs.CL/LG/DC/AI`（模型、位置/注意力/容量、长上下文、训练后训练、推理控制和 Agent），`cs.CV/RO`（视觉/语音表示、生成、VLA/环境模型），`cs.AR/PL/OS/PF`（kernel、量化、EP、环节资源、KV、调度和 fabric），`cs.IR/MA`（检索、评价、记忆和协作）。按分类与题目中的语义簇定位，通读命中项目的原公告摘要；遇近义项用底层机制同义词回看同日期标题。只对实质候选、撤回/勘误或关键反证定点核 exact 记录。不把上述 1,610 条宽数据称作当天本项目候选数或逐项审阅完成数。
- [DataCite](https://api.datacite.org/dois) 登记窗口补检：`doi:10.48550/arxiv.2506.* AND registered:[2025-06-16T16:00:00Z TO 2025-06-17T15:59:59Z]`，`page[size]=1000`，页 1/2，两个响应共 1,751 条且按 DOI 去重仍是 1,751；含跨学科、晚交稿和先于实际 arXiv 公告的不一致登记样本。它只用来对照 exact identity、核单项区间、查漏，不以时间戳代替官方公告；例如索引命中的非候选 2506.13686 v1 合同计算最早 6/17 20:00 EDT（BJT 6/18），早于该时点的 `registered` 不能产生 6/17 公开结论。两份查询的本地原件：[1](DATACITE_PAGE1.json)、[2](DATACITE_PAGE2.json)。公告载明的 `2506.12035`、`2506.12044` 虽在 5 月提交，6/17 列在 New；不能只用普通提交窗口或 HF Papers 的 publishedAt 排除。
- 当日辅助 [HF Papers API](https://huggingface.co/api/daily_papers?date=2025-06-17) 只用来补名称；从第 1 页到 API 返回末尾，不以收录日或 `paper.publishedAt` 判公开。宽搜索限定 6/15–6/18 邻界及模型档案输入，只恢复本窗具名原件；没有把后续网络文章日期或 benchmark 榜当原证。

## 每日机构入口与停止位置

| ID | 查法和停止位置 | 日期、去重或范围结果 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → index；官方域限定 6/16–6/18 模型/推理/Agent，另核 [API changelog](https://developers.openai.com/api/docs/changelog/) 六月段 6/13 到 6/24。 | 找到的临界研究原公告标 6/18，开发者 changelog 在本窗无对应技术变更；未取全量历史研究目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)，官方域 6/16–6/18 限模型、可靠性与工程；按两端作者日期停。 | [SHADE 作者公告](https://www.anthropic.com/research/shade-arena-sabotage-monitoring) 日期为 6/16，同族不重复；[Confidential Inference](https://www.anthropic.com/research/confidential-inference-trusted-vms) 官方 6/18，非本窗。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/)、官方域日期限定补回 Gemini 模型与 API 原公告。 | [开发者稿](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/) 只标 `2025-06-17`；[Google 主公告](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/) 的结构化 `datePublished` 和 `article:published_time` 为 `2025-06-17T16:00:00+00:00`，按北京时间已是 6/18；开发者作者社媒同步公告 ID `1935005571016544332` 的编码时刻也在 BJT 6/18。Flash/Pro GA 不变自已有 preview，Flash-Lite 公开 API thinking budget 及默认关闭但不披露内部机制。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)，[机构历史搜索第 5 页](https://ai.meta.com/global_search/?page=5) 对照 V-JEPA 2 与相关六月内容。 | V-JEPA 2 首作者公告 6/11；6/17 邻界的 Llama Startup Program 推广不含模型机制。范围止于目标日期附近模型/研究结果。 |
| SRC-QWEN | [博客归档](https://qwenlm.github.io/blog/) 内查 2025 年六月，辅以官方域日期截断。 | 定位 Qwen3 Embedding 等相邻 6 月发布，未见当窗新正文；并非全组织代码和分支提交扫描。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)、[官方代码目录](https://github.com/orgs/deepseek-ai/repositories)、[R1](https://github.com/deepseek-ai/DeepSeek-R1) 及发布说明附近版本。 | 0528 是较早事件；本窗 CloudMatrix384 是 Huawei 的服务实现，不算 DeepSeek 原始发布。 |
| SRC-MOONSHOT | [Kimi 公告目录](https://platform.kimi.com/blog)、[作者组织](https://github.com/MoonshotAI)、[Kimi-Dev 项目](https://github.com/MoonshotAI/Kimi-Dev)，定点核作者 blog、HF discussions 与固定 tree。 | Kimi-Dev 早期制品和发布日期分开。见下节；该局部缺口不以别源替证。 |
| SRC-TENCENT-HUNYUAN | 按用户授权停止。 | 不访问、不替代、不以零命中结案。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查；[官方模型更新](https://github.com/zai-org/GLM-4) 从 04/14 到 07/02，补 [Release Notes](https://docs.z.ai/release-notes/new-released)。 | 无可验证当窗命中；首查目录的公开接口非历史快照，允许有未索引项。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[模型目录](https://seed.bytedance.com/en/seed_model_portfolio) 以公开日期回溯；SeedVR2 命中定点到作者模型仓 artifact history。 | Seed1.6 技术材料标 6/25；不能从 API model ID 后缀回填 6/15。SeedVR2 另见版本小节。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方 repo](https://github.com/PaddlePaddle/ERNIE) 与 [开放权重公告](https://ernie.baidu.com/blog/zh/posts/ernie4.5/)。 | ERNIE 4.5 作者公告 6/30，不能挪入 6/17。 |
| SRC-XIAOMI-MIMO | [MiMo 官方入口](https://mimo.xiaomi.com/)、[MiMo-VL 官方 repo](https://github.com/XiaomiMiMo/MiMo-VL) 的发布/更新段，补具名论文记录。 | 未见本窗新研究。作者 repo 的更晚更新不是 v1 公告。 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)、[中文入口](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 6/16–6/18 定点原文。 | MiniMax-M1 首发与同稿 arXiv 事件分开；[Hailuo 02 正式长公告](https://www.minimax.io/news/minimax-hailuo-02) 标 6/18。 |
| SRC-OPENREVIEW（按需） | Min-p 反证触发，仅查 [ICLR 原论文入口](https://proceedings.iclr.cc/paper_files/paper/2025/hash/afa5f124e36bed5cc2125067005d43f5-Abstract-Conference.html) 对应的原人评、修订来源；不扫描会议批次和其他投稿。 | 只补同家族正反证，不把 ICLR 评审时间作本窗事件；已暂停的指定原件不涉及。 |

## 去重、版本和样本排除

首批的综述、框架和产品 GA 样本见 [CALIBRATION](CALIBRATION.md)。首批准入由主 Agent 独立核 exact-v1 五项及三项代表排除，结果为通过窄门槛；这不是日级验收。

- 独立 DAY 用本窗官方历史清单的 New 定点找回 [2506.13727v1](https://arxiv.org/abs/2506.13727v1)；原稿 06-16 提交不替代 06-17 当日公开清单。全题摘与 v1 §§4–5 支持分开比较压缩质量与归因任务，已补入仅报告的标准候选。没有重扫宽清单或跟进后续版本。

- [AlphaEvolve 作者公告](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) 和 [6/17 arXiv v1](https://arxiv.org/abs/2506.13131v1) 是同核心机制的日期去重线索，作者于 5/14 公告已链接白皮书；不重计同机制。科学应用部分也未纳入。
- [HarMoEny](https://arxiv.org/abs/2506.12417v1) 显示 v2 6/17 UTC 提交，非该日的第二次公告，候选只审 v1。
- 撤回信号：[2506.01438](https://arxiv.org/abs/2506.01438) 的替换公告明确作者因与他人工作可能重叠而撤回；[2506.00259](https://arxiv.org/abs/2506.00259) 为范围外预测任务且该替换有撤回信号。皆无评分或采纳链。
- [FlexRAG v1](https://arxiv.org/abs/2506.12494v1)：摘要贡献为检索组件工具箱、异步和持久缓存工程，不把本次原型集成称新的 RAG/状态协议。[AgentOrchestra v1](https://arxiv.org/abs/2506.12508v1)：v1 仅支持在所评任务的集中拆分与专业角色组合；不把后版题名中的 TEA 协议倒填，也不从任务分数推出通用可执行/可恢复委派契约。
- [Xiaomi MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL)、[Qwen Embedding](https://qwenlm.github.io/blog/qwen3-embedding/)、[Baidu ERNIE 4.5](https://ernie.baidu.com/blog/zh/posts/ernie4.5/) 等较早/较晚产品身份未在本窗重审。仅限当窗的查询不保证互联网绝无遗漏。

### Moonshot Kimi-Dev：作者技术页、历史制品、可见时点

1. [作者技术页](https://moonshotai.github.io/Kimi-Dev/) 标 `June 16, 2025`，日期单独不足。现在可用 [GitHub 官方部署列表](https://api.github.com/repos/MoonshotAI/Kimi-Dev/deployments?environment=github-pages&per_page=10) 与 [部署 2628751874 状态](https://api.github.com/repos/MoonshotAI/Kimi-Dev/deployments/2628751874/statuses) 核定：提交 `fde7bfe7fb1224b3af4d9e976303011f0ebcd1f6` 的 GitHub Pages 部署状态 `success`，`created_at=2025-06-16T15:53:05Z`，公开 `environment_url=https://moonshotai.github.io/Kimi-Dev/`，对应 [作者 Actions job](https://github.com/MoonshotAI/Kimi-Dev/actions/runs/15685606668/job/44187897844)。[固定根 index.html](https://raw.githubusercontent.com/MoonshotAI/Kimi-Dev/fde7bfe7fb1224b3af4d9e976303011f0ebcd1f6/index.html) 的 blob `8cb41e1bbd696859356a7c3c94d5c8e1a98fdc68` 实含 6/16 日期、核心技术与权重链接。由此核定技术页北京时间 6/16 的公开部署；先前那个部署状态 inactive 不作为正证。页面所链接 HF 权重的可访问时点仍是另一件事，也不补虚构 full technical report。
2. [HF 模型 repo 元数据](https://huggingface.co/api/models/moonshotai/Kimi-Dev-72B) 的 `createdAt=2025-06-16T11:40:59.000Z` 也是创建而非 public。旧链恢复自 [公开 PR #3 API](https://huggingface.co/api/models/moonshotai/Kimi-Dev-72B/discussions/3)；[固定旧树 193ce9ec…](https://huggingface.co/api/models/moonshotai/Kimi-Dev-72B/tree/193ce9ecbdc14d5e023cee2adce4d29611464325) 对应 commit `2025-06-16T14:37:51Z`（北京时间 6/16），已含完整 80 权重 shard、config、index。main 现存最早提交 [ce89329…](https://huggingface.co/api/models/moonshotai/Kimi-Dev-72B/tree/ce89329a260f30272dc6dd3788484ead3ba7f2de) commit 为 `2025-06-17T04:12:01Z`（北京时间 6/17），不能靠改写 Git 历史制造第二个制品事件。
3. 两个固定树用 `jq -Sc '[.[]|select(.path|test("safetensors$|safetensors.index.json$|^config.json$"))|[.path,(.lfs.oid//.oid)]]'` 比较 80 个权重 LFS OID、config 与 index 文件 OID；相同 SHA-256 `e2a1638ce6cd6f836a1aa91f331fd64221eb6fc30df7f667bbc78f2a3bc746f3`。这是公开树清单的字节身份对照，未下载 80 权重做 runtime 复现，也不说明模型卡的两版逐字相同。
4. [HF 公开讨论 #1](https://huggingface.co/api/models/moonshotai/Kimi-Dev-72B/discussions/1) 的第一条在 `2025-06-16T16:01:04Z`，只在本窗开始后 64 秒；当日稍后用户报告衍生 GGUF，说明具名模型已被观察，不给原权重首次公开时刻，也不把衍生量化当官方新制品。首次可公开取用横跨 6/16–17，需取原发布/可访问权重历史快照或精确公告才可归日；日报不移归、不评分、不用作能力或 Books 证据。

### MiniMax M1 与 Hailuo 02

- M1 [作者首公告](https://www.minimax.io/news/minimaxm1) 显示 6/16，链接技术报告和模型；[固定 HF PDF](https://huggingface.co/MiniMaxAI/MiniMax-M1-80k/resolve/6da552b5842f6a88fa98b109140d0e4859133640/MiniMax_M1_tech_report.pdf) 对应 `2025-06-16T10:26:58Z`，与本次下载的作者 GitHub PDF SHA-256 相同（`a159321f78136a4d411a6eb121fba6dda790f2810e62445f48c15fc245e11df0`）。官方 6/17 公告含 [arXiv 2506.13585v1](https://arxiv.org/pdf/2506.13585v1)。用全文 pdftotext 对齐后差额为 arXiv 页边标记／图文摆放／换行，不改变 §3 CISPO、§3.2 train/rollout 数值、§5 扩展及评价；不为同一报告另加候选/评分，也不继承前日报研究是否已经通过验收。
- Hailuo 02 [正式长公告](https://www.minimax.io/news/minimax-hailuo-02) 的作者元数据 `2025-06-18T00:00:00.000Z`；同一宣布内容的 [品牌早期简讯](https://twitter.com/Hailuo_AI/status/1935024444285796561) 帖子 ID 推得 `2025-06-17T17:19:13.190Z`，同属北京时间 6/18，按窗外线索保留。

### SeedVR2 差额

[作者 3B repo 提交历史](https://huggingface.co/api/models/ByteDance-Seed/SeedVR2-3B/commits/main) 中 `6ac90f6…` 仅 Python 3.9 Apex wheel（`2025-06-17T16:19:41Z`，BJT 6/18）。当窗 `2025-06-16T17:10:58Z` 的 [固定树 ecbb9a6…](https://huggingface.co/api/models/ByteDance-Seed/SeedVR2-3B/tree/ecbb9a6fd54ff1a0ad38928b737a4fa722e2b52c) 与 [上一可见固定树](https://huggingface.co/api/models/ByteDance-Seed/SeedVR2-3B/tree/0e66b7b0c6ce123e3f4e3aaad3b130d34bead442) 对照仅增 `pos_emb.pt`、`neg_emb.pt` 条件资产；主模型/EMA VAE LFS OID、README/资产树均不变。它补齐分发依赖，未改变模型计算图、条件格式或训练/采样算法；留 artifact delta，不重计作者较早的模型/论文，不声称已运行验证。

### 替换公告精确版分层

- 深入：`2502.04557v2` 新的跨资料 verifier 与多法对照；`2410.09426v3` 新的输入/KV 长度矩阵与 affine 作用范围。两条由 Replacement 行正文固定 HTML 版号确认，进入候选并只核差额。
- [POET v2](https://arxiv.org/html/2506.08001v2) 对比 [v1](https://arxiv.org/html/2506.08001v1)：保谱、固定左右变换预算、C4 60M/130M/350M/1.3B、长预算 AdamW 对照和奇异值图均已在 v1；v2 在假设文字、min hyperspherical energy 证明阐释和附录顺序上变化，未见足以改动实际采纳命题的谱保证或可扩展训练对照。6/17 UTC 提交的 v3 不是公告当日替换。
- [Scaling Laws for Upcycling v2](https://arxiv.org/html/2502.03009v2) 的日文/代码迁移、早晚 upcycling 与数据/架构坐标也已有 [v1](https://arxiv.org/html/2502.03009v1)；不把附录重排与 ICML 标签当新发现。[Upcycling v2](https://arxiv.org/html/2410.07524v2) 以措辞/引文整理为主；[PARD v3](https://arxiv.org/html/2504.18583v3) 相对于 v2 只修改已有同系列 target 选择的说明/引用，不引入另一实证对象。
- [G-Memory v2](https://arxiv.org/html/2506.07398v2) 的简化三层图、bidirectional 检索、原基线和实验资格在 v1 已存在；[VideoDeepResearch v2](https://arxiv.org/html/2506.10821v2) v1→2 的若干正文变更不改变方法/评价；后见另题的 v6 不是 6/17 修订。
- [Semantic Scheduling](https://arxiv.org/abs/2506.12204v1) 与名称索引相邻的 [CentroidKV](https://arxiv.org/abs/2506.11418v1) 不是同家族。前者摘要的语义紧急度先验与既有优先级调度结合，只示例单领域应用，不采用该结果作通用 LLM serving scheduler 证据。
