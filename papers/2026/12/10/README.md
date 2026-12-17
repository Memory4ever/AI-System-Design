# Daily Research — 2026-12-10

**规范：** V3
**窗口：** 2026-12-09 ～ 2026-12-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T09:42:59+08:00

## 1. 结论

覆盖 12 月 9 日（北京时间）。主题筛选和跨来源去重后保留 98 个材料家族：29 项标准审阅、69 项深入审阅（含 15 项本窗重要修订或恢复，不重复评分）。9 项写入 8 章，其余 89 项只报告。证据、实际书稿和定点纠错都通过独立复核；外部目录与日期缺口不算零命中。

今天可复用的三个判断：**状态存下了，不等于之后仍能读取。** 固定维记忆即便恢复逻辑值，重复写入也可能丢掉旁边未编辑的事实；而 CPU 里前缀命中省历史重算，未必省后缀重复读取。**同一输出目标可以走不同算术路径。** 固定运算顺序与认证正确舍入是不同的确定性合同。**局部计量不能代替整体账。** GPU 读数不等于含空闲、机房与电网的每次交互分摊；并行 Agent 的总额度也不说明稀缺写通路会留下多少容量。

## 2. 来源覆盖

完整机构证据、精确发行和代表排除见[机构切片](../_sources/daily-20261210/INSTITUTIONS.md)；模型/训练/多模态和系统分片仅查当期主题，未扫 Weekly 注册项。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 和 [Research Index](https://openai.com/research/index/)，[官方 RSS](https://openai.com/news/rss.xml) 从 12-09T18/16/09Z 看到 12-08T18/08/05Z，止于首个目标日前段；[API changelog](https://developers.openai.com/api/docs/changelog) 12-06→12-04；[Codex Releases API](https://api.github.com/repos/openai/codex/releases?per_page=15) 向下越过窗前 `0.176.0-alpha.42`，按 API `published_at` 单项转换。 | 已检查 | 当窗明示技术报告和稳定 CLI 发行，另有只作防御处置考察的案例。12-09T16:00Z 已是北京 12-10；`0.177.0-alpha.1–2`、`0.176.0-alpha.43–45` 和 `0.175.0-alpha.28.1` 的通用正文不能作独立机制证据；不是按版本号推先后。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 最新 12-09 多 Agent 治理→12-08→12-07；[Apps changelog](https://claude.com/changelog) 与 [RSS](https://claude.com/changelog/rss.xml) 分读；RSS 由 12-08T18:26Z 跨到 T00:40Z，网页另列 12-09 M365、Security Center、Explore；[Platform notes](https://platform.claude.com/docs/en/release-notes/overview#december-9-2026) 12-09→12-08，并以[独立平台订阅](https://platform.claude.com/docs/en/release-notes/feed.xml) 核 12-09 具名事件锚；[Claude Code Releases API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=12) 12-09T20:25Z→12-08T22:05Z→12-07T21:23Z。 | 已检查 | 版本 2.1.340 落窗，2.1.341 已是北京 12-10；平台订阅同批 `00:00Z` 仅辅助日级归属，不作精确上线时刻。App 以更早且已核的同事件原件去重，不能把 RSS 入列当成重复首公开，也不得从逐步 rollout 推出特定租户已开。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Publications](https://deepmind.google/research/publications/)、[DeepMind RSS](https://deepmind.google/blog/rss.xml) 自 Nano Banana 3 `12-08T14:20:38Z` 至 12-01；[Google Pubs](https://research.google/pubs/) 年级目录、[Google Research December](https://research.google/blog/2026/12/) 与 [Google RSS](https://blog.google/rss/) 的 12-09T23:00Z→12-08T17:00Z；另核 [Gemini API notes](https://aistudio.google.com/docs/changelog#12-08-2026)、[Google Cloud 日级更新](https://docs.cloud.google.com/release-notes#December_09_2026)、[Classic notes](https://docs.cloud.google.com/gemini/enterprise/docs/release-notes)。 | 受阻 | DeepMind 早本文归北京 12-08，Google 团队同文 17:00Z 归本窗但不是新机制；未得可连贯证实单日论文覆盖的官方计时编年，恢复需可读目标日列表或具名作者原始版本。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/) 前 9/20 由 12-08 Ember 1.1→11-09→11-06；[FAIR Research](https://ai.meta.com/research/) 可见入口但 [Publications](https://ai.meta.com/research/publications/) 仅内容不可用。核 Ember 1.1 [研究原件](https://research.meta.ai/blog/muse-ember-1-1)、作者账号 [具名社媒](https://x.com/AIatMeta/status/2130332900449001661) 与前窗具名交付审阅。 | 受阻 | 社媒分发 12-08T16:05:17.795Z 落本窗。[OpenRouter 具名路由](https://openrouter.ai/meta/muse-ember-1.1:free)可复查的首个非 N/A 可用性桶从 12-08T16:00Z（北京时间 12-09 00:00）起；只证该小时观测到具名服务，不证准确首启分钟或全球首发。[Vercel 发行说明](https://vercel.com/changelog/muse-ember-1-1-now-available-on-ai-gateway-for-free)关联先前匿名同模型，本次命名与路由观测无新披露的模型机制。恢复 FAIR 需可读日级索引或带日期的具名原始版本。 |
| SRC-QWEN | [旧站](https://qwenlm.github.io/)→[Research](https://qwen.ai/research) 可读抽取无条目，原 HTML 是客户端壳；[可读的同域查询参数索引](https://qwen.ai/research?trk=article-ssr-frontend-pulse_little-text-block) 列头 11-16→09-20，但不能把一个抽取快照当实时完整目录。[QwenCloud model releases](https://docs.qwencloud.com/changelog/models) 12-09→12-08；[Qwen Code API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=12) 核到前窗 v0.29.6，含稳定版、preview、nightly、SDK。 | 受阻 | [具名 `qwen3.5.9` 原 URL](https://qwen.ai/blog?id=qwen3.5.9) 抽取仅有 12/09 和 0 words、无明确题名/正文，英中文参数打开均不可用，不从 slug 推断身份或贡献。重开需带实际题名和技术正文的原版或其可读、带日期作者镜像；当前不作为候选、无遗漏或 Books 证据。`0.29.8` 与 `0.1.49` 分别 12-09T17:04:10/17:45:50Z，属北京次日。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) → [Research & News](https://www.deepseek.com/en/news/) 近期新闻 09-10→04-24、论文上沿 06-24；[API updates](https://api-docs.deepseek.com/updates/) 和 [Harness Releases API](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=12) `0.2.3-alpha.4` 12-05T14:16:33Z→alpha.3 11-28。 | 已检查 | 可见编年早于本窗；VeOmni 增加已发布 DeepSeek 权重的训练支持不是 DeepSeek 新版。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)→[具名更新索引](https://platform.kimi.com/blog/posts/changelog)，[Kimi Research](https://www.kimi.com/en/blog/) 10-24→07-16，[MoonshotAI](https://github.com/MoonshotAI) 与 [Kimi Code API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=40) 核 12-09T11:44→12-08T14:19 及交错的 CLI canary `12-09T02:18:51Z`；九个本窗桌面工件归一后用具名 SHA 比较。 | 已检查 | GitHub `published_at` 是包发布日期，不证明另有 CDN/稳定版；两次由同一 `6a0e400` 构建不重复。 |
| SRC-TENCENT-HUNYUAN | 按[既有暂停](../_sources/daily-20261204/DISCOVERY.md)未访问任何官网、仓库或替代路径。 | 受阻 | 不记零；解除后仅恢复本日 Research「全部」与具名原件。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research) 11-22→08-26；[官方发行](https://docs.z.ai/release-notes/new-released) 上沿 08-26；[ZCode API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=12) 五条 11-23→09-24。 | 已检查 | 未见窗内模型/系统事件；`2025/12/09` ASR 条目是去年，并非当日。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers) 及 [官网 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true) 以 `publish_year=2026,page_token=0,count=20,order_desc=true` 查 `x-tt-locale=US/CN`、`article_type=1/2`。首批 US 论文 19/139、US 博客 15/22、CN 博客 13/27；停止游标 20，首批分别最高到 11-14、11-30。再核 [VeOmni Releases API](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=10) v0.1.15→前版 v0.1.14。 | 已检查 | v0.1.15 12-09T04:07:06Z 入窗；`PublishDate` 不混 `UpdateTime`。CN 论文同接口报 total 139 但无 `sub_article_list`，不能独立覆盖中文目录，不由空回应推零。 |
| SRC-BAIDU-ERNIE | [中文注册入口](https://ernie.baidu.com/blog/zh/) 与 [ERNIE Research](https://ernie.baidu.com/research/) 的 11-11 Flash Preview→11-09 Evolve→11-05 Flash Base；[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 只有 2025-06-30 的 ERNIE 4.5。 | 已检查 | 可见同日年号为 2025 的历史条目不能当本窗新发。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) 可见模型/研究卡，[MiMo-Code release API](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=12) 11-27→09-23。点查作者题名 `Scaling Looped Language Models: Regularization and Efficiency in Depth`、`MiMiMo`；直接学术原件 [2612.13385v1](https://arxiv.org/html/2612.13385v1) 同时署名 Xiaomi LLM-Core / LUMIA Lab，由学术切片核精确版本及公开日期，仅计一次。 | 受阻 | 搜索聚合、署名及次日媒体提及作者社媒不是更早的正文证据；未核官方另行模型/权重首发。恢复日级目录或具名官方/作者发布原件；若只是同纸转发仍去重。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog) 与[中文](https://www.minimax.cn/blog)（注册域重定向），中文列表核 12-07 MFlashKV→12-05→12-04；[MiniMax Code Tech Blog](https://agent.minimax.io/docs/techblog)、[Code Releases](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=10) 12-07→10-31、[CLI Releases](https://api.github.com/repos/MiniMax-AI/cli/releases?per_page=12) 12-04 起。 | 已检查 | 未见窗内独立事件；MFlashKV 或 Code 0.8.5 不按展示更新或二次分发重收。 |
| SRC-ARXIV | [官方公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)及 Wednesday 9 December New/Cross/Replacement：[模型片](../_sources/daily-20261210/ARXIV_MODELS.md)、[系统片](../_sources/daily-20261210/ARXIV_SYSTEMS.md)列 12 分类的主题检索、同日末条及排除。见 [TileKV 原件](https://arxiv.org/abs/2612.12029v1)与 [DataCite 登记事件](https://api.datacite.org/dois/10.48550/arXiv.2612.12029)的同日区间校验，另核 REMEDY 和 12939；无 Catchup。 | 已检查 | issue 日与北京时间是此期检查结论，不把 RSS 名义时刻或提交日期作发布时刻。更早可得材料与版差疑点见 §5。 |
| SRC-OPENREVIEW | 只为 [SLM-Agents 已接受正文目录](https://slmw2026.github.io/accepted-papers/)中与本窗 arXiv 同名的 `txu99R4QRd` 定点查 [论坛](https://openreview.net/forum?id=txu99R4QRd)、PDF 和 metadata API；不扫全部 89 项或 12 月 13 日会议。 | 受阻 | 论坛/PDF 浏览器验证，API 403；2026-11-23 是目录标注的更新时间，不能单独作为单篇正文首公开时点。此同名论文不当本窗首发。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Inference Water and Energy Use](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf) | 2026-12-09 | 用查询和 engine-hour 分摊 GPU 能耗，再与机房用电水耗分项对账；3+2+3=8 | 深入完成 | 整合：`PLATFORM-COST` [章节论证](../../../../books/part-06-ai-infrastructure/70-cost.md#agent-能耗的分母应是-successful-goal)。 |
| [Codex CLI rust-v0.175.0](https://github.com/openai/codex/releases/tag/rust-v0.175.0) | 2026-12-09 | 将启动会话一次性审批覆盖与后续会话常规设置分开；2+2+2=6 | 深入完成 | 仅报告：版本事实，不能外推到其余审批路径 |
| [Claude Messages / Managed Agents：异步工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools) | 2026-12-09 | 工具进行中跨请求有同一身份，外部任务仍由应用或托管循环负责；2+2+3=7 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [章节论证](../../../../books/part-07-agent/78-tool-calling.md#异步交互可以隐藏等待但-speculative-effect-必须延迟提交)。 |
| [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) | 2026-12-09 | 读写用途区分可缓解共享速率限制，固定额度可能牺牲审阅；3+2+2=7 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [章节论证](../../../../books/part-07-agent/82-multi-agent.md#collective-risk-来自局部-utility-与交互规则的组合)。 |
| [Claude Managed Agents self-hosted：暂停控制面](https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent) | 2026-12-09 | 暂停工作节点与永久停止任务、静默续租分开；2+2+2=6 | 深入完成 | 仅报告：这是特定 self-hosted control-plane 状态 |
| [Claude Managed Agents：应用自定义工具的权限策略](https://platform.claude.com/docs/en/managed-agents/permission-policies#custom-tools) | 2026-12-09 | 评估自定义工具权限并不代替应用落实 allow/ask/deny；2+2+2=6 | 深入完成 | 仅报告：落到具名 SDK/runner 的发行权限合同，不增普遍机制 |
| [Claude M365 connector：默认写工具迁移](https://claude.com/changelog/microsoft-365-write-tools-turning-on) | 2026-12-09 | 逐步启用可写连接器须经明确同意，旧设置与迁移语义分开；2+2+2=6 | 深入完成 | 仅报告：不能把 default UI 迁移当无条件写权限 |
| [Claude 企业安全控制和审计 API](https://platform.claude.com/docs/en/release-notes/overview#december-9-2026) | 2026-12-09 | 可读审计和实际的 Agent 政策接管为不同权域；2+2+2=6 | 深入完成 | 仅报告：产品权限作用域，不提供通用互操作或威胁覆盖 |
| [Claude Code v2.1.340](https://github.com/anthropics/claude-code/releases/tag/v2.1.340) | 2026-12-09 | 保留候选许可与防护策略优先级、账户切换身份边界；2+2+2=6 | 深入完成 | 仅报告：具名修正不外推为客户端总是不可误用 |
| [Qwen Code v0.29.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.7) | 2026-12-09 | Hook 的大输入存储、恢复清单与执行许可各有约束；2+2+2=6 | 深入完成 | 仅报告：单版本内联/引用正确性，Ch78 不增持久机制 |
| [VeOmni v0.1.15](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.15) | 2026-12-09 | FSDP2 scaler 的规约顺序及缺版本能力时应显式阻断；2+2+2=6 | 深入完成 | 仅报告：特定 ExtraParallel BF16 组形状，实现纠错非通用 SUM 建议 |
| [Kimi Code Desktop 1.7.0-canary：已发布会话索引读取](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261209060000-6a0e400) | 2026-12-09 | 用已发布的读代降低前台等待，但与新鲜度分账；2+2+2=6 | 标准完成 | 仅报告：canary 的特定已发布索引，不代表 stable 或真实同步 SLO |
| [The Statistical Complexity of Selective State-Space Models](https://arxiv.org/html/2612.11727v1) | 2026-12-09 | §§3、6、9：固定状态的一层非选择性线性递推及线性读出的 Lévy area 风险有下界；选择性同状态构造可表达该项。 2+2+3=7 | 深入完成 | 仅报告：选择性的受控统计边界；不改 Ch22 的长序列结论 |
| [Seeing Is Not Using: Revisiting Visually Grounded Reasoning in Multimodal Reasoning Models](https://arxiv.org/html/2612.11792v1) | 2026-12-09 | §§3–5/T3–4 用同样题目、训练配方和 trace 来源比较留下或删掉坐标的版本，再做坐标编辑影响后续理由的检验。 3+2+3=8 | 深入完成 | 仅报告：Ch23 已区分可见证据和实际消费，反例不支持废掉所有显式 grounding |
| [WorldTruth: Benchmarking Failure Fidelity in Robotic World Models](https://arxiv.org/html/2612.11851v1) | 2026-12-09 | §4/App E–G：有对应失败参考视频，单列同一操作阶段的失败事件是否保留；文本和动作条件分轨。 2+2+3=7 | 深入完成 | 仅报告：Ch25 的失败证据增加受控样本而非生产闭环结论 |
| [Task Vector Reuse Along Pre-Training Trajectories: Predicting and Accelerating Post-Training Evaluation](https://arxiv.org/html/2612.11879v1) | 2026-12-09 | 同轨迁移锚点 SFT 的差向量可降低筛选费用，但离锚越远代理偏差越大，再训练另计。 2+2+2=6 | 标准完成 | 仅报告：训练轨迹代理用于筛选，不替代 Ch29 的真实后训练比较 |
| [Remember, but Drop the Clocks: Training-Free Denoising Residuals for Multimodal Diffusion Language Models](https://arxiv.org/html/2612.11920v1) | 2026-12-09 | §§3.2–3.4、4.2–4.5：对 masked/decoded 各估去噪阶段方向，从前步 attention 输出去除再递交；比较原模型和全残差。 2+2+2=6 | 标准完成 | 仅报告：Ch24 跨阶段重用的另一种成本／状态假设 |
| [Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning](https://arxiv.org/html/2612.11922v1) | 2026-12-09 | §§3–4：组内支配体积更看重低排名项；可加 Lagrange 约束，文本到图像和语言代理分开。 2+2+2=6 | 标准完成 | 仅报告：Ch31 的多目标仍需选评价人口及最低门槛 |
| [One Touch, Two Futures: Counterfactual Evaluation and Calibration for Contact World Models](https://arxiv.org/html/2612.11970v1) | 2026-12-09 | §§3–6 保持总体力学与目标动作，只复用或重采局部接触场，测先前触摸导致的告知量。 2+2+3=7 | 深入完成 | 仅报告：受控接触的局部反事实，不推任意物理闭环 |
| [Acting on an Observational Log: Offline Reinforcement Learning Agents Cannot Identify What Their Actions Cause from the Log Alone](https://arxiv.org/html/2612.12016v1) | 2026-12-09 | §3构造同观测核、异干预转移的两个有限模型，含两步。 2+2+3=7 | 深入完成 | 仅报告：无额外假设时历史转移与真实干预分账，保护可辨识例外 |
| [Plan2Stream: Real-Time Long Audio-Video Generation with Continuous Planning](https://arxiv.org/html/2612.12018v1) | 2026-12-09 | §§3、5–6：取短窗口的 ahead plan 对齐短 synthesis chunk；离线训练和线上 planning/synthesis/decode pipeline 分开。 2+2+3=7 | 深入完成 | 仅报告：Ch24/25 已分时间一致性和首块生产时延，不由一组分布式结果改通用合同 |
| [Spartan: An IO-Aware Block-Sparse Kernel for Transformer MLP Inference on A100 and H100](https://arxiv.org/html/2612.12081v1) | 2026-12-09 | §§3–5/App D 在 A100/H100 的 Qwen3 batch-1 decode 等用连续 kept blocks 并融合投影，比较 cuBLAS、2:4 与 reduced-width dense。 2+2+3=7 | 深入完成 | 仅报告：已有 Ch44 稳态带宽框架，特定 MLP 稀疏实现不形成普遍替代 |
| [Bicameral: Memory-Efficient Transformer via Latent Tensor Rematerialization](https://arxiv.org/html/2612.12167v1) | 2026-12-09 | §§3、4.2–4.4、6：对被重参数化的矩阵，训练的主权重与优化器状态属于 code 和生成器；物化矩阵仍可有临时 FP32 梯度累加；完整矩阵按更新复用或重计算。 2+3+3=8 | 深入完成 | 整合：`TRAIN-ZERO` [章节论证](../../../../books/part-04-training-system/39-zero.md#改变每份状态的表示而不只减少副本)。 |
| [Content Clipping: Stabilizing Language-Model Training at the Data Source](https://arxiv.org/html/2612.12169v1) | 2026-12-09 | §§3–5 把异常梯度步对应的样本交给诊断后过滤／重写，并在 SFT 和 RL 比较。 2+2+2=6 | 标准完成 | 仅报告：数据诊断的受限枝，不替代 Ch27 的来源规则或优化器裁剪 |
| [ARMem: Autoregressive Latent Memory for Streaming Video Generation](https://arxiv.org/html/2612.12341v1) | 2026-12-09 | §§3.2–3.4、4：双分支与有显式历史监督 的有限状态可共同训练；去掉状态时画质和对齐的方向并不相同 2+2+3=7 | 深入完成 | 仅报告：Ch25 的有界压缩状态多一种维护方法，不承诺由状态复原历史 |
| [StripeAttn: Continuous Temporal Stripes for Training-Free Sparse Attention in Joint Audio-Video Generation](https://arxiv.org/html/2612.12344v1) | 2026-12-09 | §§3–4/App A.3 只稀疏视频间注意力，涉及音频和文本的路径保留，再通过分页直接访问避免 gather。 2+2+2=6 | 标准完成 | 仅报告：MiniMax-H3 单路径的空间/时间假设，不改一般视频推理规则 |
| [LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models](https://arxiv.org/html/2612.12385v1) | 2026-12-09 | §§3.3–3.5、4 用 selected depth 的学生 rollout 重写/验证目标，再以末轮梯度作对齐；Ouro-2.6B、两教师和指定任务，另付生成和验证成本不当免费能力。 2+2+2=6 | 标准完成 | 仅报告：同一 LoopLM 学生不同回环深度的监督配方 |
| [FactorRoute: Cost-Aware Conformal Routing of Large Language Models](https://arxiv.org/html/2612.12473v1) | 2026-12-09 | §§3–5/App A：条件难度因子描述模型相关失败，排序后按代价与风险停在某个深度。 2+2+3=7 | 深入完成 | 仅报告：排序和范围变化下边际 calibrate 的边界，不能当逐场景 SLO |
| [VideoFS: Agentic Long-Form Video Understanding via File-System Workspaces](https://arxiv.org/html/2612.12509v1) | 2026-12-09 | §§3–4 离线描述并构建带时址的 workspace，在线尽量只查低费文本但能回看源帧；同 backbone/tool 对比。 2+2+3=7 | 深入完成 | 仅报告：Ch76 的轻索引到真原件检索在视频上的具体替代路径 |
| [Do Mixture-of-Experts Transformers Repair Routing Errors?](https://arxiv.org/html/2612.12529v1) | 2026-12-09 | §§3–4/T2–3/App I：同 token 同层同初扰范数的随机方向作 null，分别冻结 downstream router、归一化与共享专家。 受控诊断。 3+2+3=8 | 深入完成 | 整合：`MODEL-MOE` [章节论证](../../../../books/part-02-model/21-moe.md#用反事实路径审计-router而不把分数当贡献)。 |
| [Match While Alive: A Survival View of On-Policy Trajectory Distillation](https://arxiv.org/html/2612.12553v1) | 2026-12-09 | §§3–5，累计 hazard 让原学生前缀越过预计可恢复期时减小 teacher matching 权重；零 hazard 回到常规 OPD。 2+2+2=6 | 标准完成 | 仅报告：Ch31 已区分有教师答复和实际教学价值 |
| [LLM Memory After Source Revocation: Claim Persistence and Targeted Invalidation in RAG](https://arxiv.org/html/2612.12564v1) | 2026-12-09 | §§IV–VI 同离线存档对比全传递失效、仅筛有血缘载体和重生成；按原输入与写入配对标人审。 3+2+3=8 | 深入完成 | 仅报告：复核已有血缘 owner，保留撤源三策略实际反例，不采攻击方法 |
| [LiTe: A Linear Probe Is Enough to Stop Latent Reasoning](https://arxiv.org/html/2612.12575v1) | 2026-12-09 | §§4–7/App C 冻结 backbone 用参考解步数拟合独立门；同一门各步使用，验证准确率容差不满足则不提前停。 2+2+2=6 | 标准完成 | 仅报告：局部潜在推理退出门，不替代 Ch20 的原 sampler 合同 |
| [Same Text, Different Bindings: Relational Memory in Contextualized KV States](https://arxiv.org/html/2612.12618v1) | 2026-12-09 | §§3–5/T4，两段历史压成相同文本，在原历史缓存内容供体/受体做成对交换，含重定位 key、固定 KV 位置预算和不同查询。 3+2+3=8 | 深入完成 | 仅报告：冻结模型与原文时间坐标下的证据，不把这项验证等同跨模型 KV 合同 |
| [Bigger Is Not Better: Inverse Scaling and Arbitration Failure in Counterfactual Visual Grounding](https://arxiv.org/html/2612.12852v1) | 2026-12-09 | §§3–5：用违反常识图像诊断，分开跨同族模型尺寸和插入 SAE 的指定 VLM 对照。 2+2+2=6 | 标准完成 | 仅报告：视觉证据被编码不等压过语言先验，已有 Ch23 主线 |
| [Depth Is Not Enough: Compositional Generalization in Looped Transformers](https://arxiv.org/html/2612.12889v1) | 2026-12-09 | §§2–4 冻结已训 LoopLM，一次只给真实 operand 位置或只增迭代；固定偏移能外推，语法需查址时额外深度不能代替访问，树任务的 oracle 修复仍局部。 3+2+3=8 | 深入完成 | 仅报告：当前深度与操作数可达性的实验性分解，合成任务不是泛化定律 |
| [When Solver Progress Outruns Selection in Self-Evolving Agents](https://arxiv.org/html/2612.12902v1) | 2026-12-09 | 固定 solver 重放同候选池，仅按可审计的动作后验事实蒸馏、single-use gate。 2+2+3=7 | 深入完成 | 仅报告：Ch80/81 的独立核对终态，作为 verifier 排序反侧 |
| [Embodied Veto for Vision-Language-Action Policies: Training-Free Runtime Subtask Selection via Low-Level Trajectory Previews](https://arxiv.org/html/2612.12911v1) | 2026-12-09 | §§III–V，对同 veto 后盲选和较大 VLM 切换，候选由同一低层 VLA 的预测轨迹比较。 2+2+2=6 | 标准完成 | 仅报告：Ch26 的子任务预览与低级执行职责没有改变 |
| [Poisson-Kernel Attention Initialization for Sparse MoE Pretraining](https://arxiv.org/html/2612.12933v1) | 2026-12-09 | §§2–4/F4：多尺度 RoPE 位置初值加 head 方差配平，与标准、局部卷积、辅助 loss 对照，测浅专家联合移除的损失。 2+2+3=7 | 深入完成 | 仅报告：浅层训练信号不足的机制在特定稀 MoE、AdamW 情形，暂不足改一般初始化 |
| [Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention](https://arxiv.org/html/2612.12939v1) | 2026-12-09 | §§3.2–3.4、4.2–4.6，估每头衰减时长补短校准漏掉远期 Fisher 的比例，只改跨头预算而不改头内排名。 3+2+3=8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [章节论证](../../../../books/part-02-model/22-long-context.md#固定矩阵状态的-rank-是可寻址关联容量)。 |
| [Trajectory-Aware Precision Scheduling for FP4 Attention in Video Diffusion Transformers](https://arxiv.org/html/2612.13017v1) | 2026-12-09 | §§3–5：等高精度调用预算下按两段式候选与 BF16 完整终点误差选 timestep，比较瞬时误差和等条件样本。 2+2+2=6 | 标准完成 | 仅报告：Ch24 的量化精度分配，尚不改普适推理配置 |
| [RayMem: Ray-Indexed Memory for Consistent Video World Models](https://arxiv.org/html/2612.13043v1) | 2026-12-09 | §§2–4：相机命令位姿得射线不需要估深度；近射线与 latent 相似共同控制合并，读目标视域条目。 2+2+2=6 | 标准完成 | 仅报告：Ch25 的寻址存储可替代分支，不更改三维几何结论 |
| [Temporal Causal Observability: Separating Persistent Causal State from Perceptual Access](https://arxiv.org/html/2612.13053v1) | 2026-12-09 | §§3–5 同潜状态轨只换视图可达性；一帧条件替代不可辨识，正交时同步线索估计总体校正收益而非逐帧判定；RME 边缘化失真状态。 2+2+3=7 | 深入完成 | 仅报告：Ch25 现有预测状态和观测所有权，保留受控状态估计反侧 |
| [vla-hip: Real-Time Vision-Language-Action Inference on an AMD APU with HIP Kernels and Reference-Gated Numerics](https://arxiv.org/html/2612.13120v1) | 2026-12-09 | §§3–8 AMD APU 少行 GEMM/attention，把数值 reference、release 回归、仿真行动、CPU 核预算分开。 2+2+3=7 | 深入完成 | 仅报告：特定 APU 条件的执行和 reference gate，不能替代真机验证 |
| [GraphGit: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling](https://arxiv.org/html/2612.13192v1) | 2026-12-09 | §§II–V，持久 scene node ID 保存观测变化，世界模型预测 typed diff，再与真实传感器读取比较后判进度。 2+2+3=7 | 深入完成 | 仅报告：显式预测与已观察 scene commit 的另一实验接口，不改 Ch26 执行门 |
| [How Predictable Is Expert Routing in MoE Models?](https://arxiv.org/html/2612.13265v1) | 2026-12-09 | §§2、4–6 同前缀分叉，区别未来方差上界、可训练预测器实得与采样未知 token；窗口专家集合和每 token 路由不同。 2+2+3=7 | 深入完成 | 仅报告：缓存部署的适用边界，16 模型 fork 和慢链接模拟不替代 TPS/SLO 验证 |
| [Why Edits Erase Untouched Facts: Capacity Separation in Delta-Rule Memory](https://arxiv.org/html/2612.13272v1) | 2026-12-09 | §§2、3.1、4–5：两条历史只改同一未编辑事实，反复编辑另一事实并精确恢复字典，再测未编辑事实。 3+2+3=8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [章节论证](../../../../books/part-02-model/22-long-context.md#fixed-state-recall-要分解-transitionconvolution-与-interference)。 |
| [Scaling Looped Language Models: Regularization and Efficiency in Depth](https://arxiv.org/html/2612.13385v1) | 2026-12-09 | §§2–5/App C–E：HySparse2 对照三种 loop 和独立增深，最佳只共享 routed experts，注意力/router/norm 分轮；同轨迹 SFT 和小模型 from-scratch 分开。 2+2+3=7 | 深入完成 | 仅报告：当前 Ch21 的专家共享和串行深度已有边界，保留 700B 尺度证据 |
| [AgentBlackBox: Learning Counterfactual World Models for Debugging and Repairing Language Agents](https://arxiv.org/html/2612.13437v1) | 2026-12-09 | §§3–5 只从可验重起点生成反事实标签；同失败中的候选排序与独立试错，区分有可行候选的失败和全保留失败。 2+2+3=7 | 深入完成 | 仅报告：Ch80 的可核对恢复，作者仅证明固定池回放条件 |
| [What Memory Do World Models Need?](https://arxiv.org/html/2612.13504v1) | 2026-12-09 | §§3–4 freeze 主干，按 full-history attention response 校准分配 summary/exemplar/两者，注意摘要槽代表条数对归一化的影响。 2+2+3=7 | 深入完成 | 仅报告：Ch25 的有限状态多表示分配，不据单一任务扩大结构 |
| [Why Does Deep Learning Generalize? Coherent Fitting](https://arxiv.org/html/2612.13660v1) | 2026-12-09 | §§2.1–2.3 用有限步 CE-SGD、局部稳定限制、标签和谱间隙数据结构解释共享模式先于细节。 2+2+2=6 | 标准完成 | 仅报告：Ch4 的条件化解释，不主张一般大模型学习定律 |
| [FlashMEM: Bridging Agent Memory and Efficient LLM Inference](https://arxiv.org/html/2612.11982v1) | 2026-12-09 | §§4–6/App B：分精简记忆+证据回取与 serving 端跨组合局部 KV 重用，匹配相同原段/不同问题和重计算预算。 2+2+3=7 | 深入完成 | 仅报告：历史证据指针和片段 KV 再利用是两层，非通用缓存替代 |
| [How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination](https://arxiv.org/html/2612.11997v1) | 2026-12-09 | §§3–8：同轨迹延长窗口、强制答案、重复前缀接续三种控制。 受控诊断。 3+2+3=8 | 深入完成 | 仅报告：Ch20 的压缩后停止诊断需要区分循环与慢推演，不将恢复策略写成通用阈值 |
| [REVIVE: REVisable Inference-time Visual Event Memory for Streaming Video Understanding](https://arxiv.org/html/2612.12422v1) | 2026-12-09 | §§3–4：不确定边界用 provisional ledger 和 source-linked witnesses，旧事件按可版本化 subspace 限定拆合，预算倾向高修订风险事件。 2+2+3=7 | 深入完成 | 仅报告：Ch23/77 延迟固化的有界记忆个例，还没有跨设置回放保证 |
| [Recoverable Context Compression for Long-Horizon LLM Agents](https://arxiv.org/html/2612.12493v1) | 2026-12-09 | 方法 Context Bookmarking、实验 RQ1–3：按语义成本级联遮蔽，保确定指针把旧观察恢复到当前分支。 2+2+3=7 | 深入完成 | 仅报告：可确定回取的原始记录与工作上下文分开是 Ch75 既有原则，本次补受控工具任务 |
| [MADE: Pre-Generation Auditing of Directional Exposure in Agent Memory](https://arxiv.org/html/2612.12621v1) | 2026-12-09 | §§3–5 对固定词数、来源和相关度的 pack 分开相关与目标方向，再测单目标响应。 2+2+2=6 | 标准完成 | 仅报告：精确选中 pack 可量化偏向，但不是普适安全代理 |
| [JanusWorld: Your World Generator is Also a World Memorizer](https://arxiv.org/html/2612.13205v1) | 2026-12-09 | §§3–4：同一 DiT 做写入和生成，两遍训先独立并行编码后联合消费；推理末次去噪共产视频和记忆。 2+2+2=6 | 标准完成 | 仅报告：保留同视觉域冻结外的共享训练的另一实作，不选为世界模型通用存储 |
| [EnMem: Experience as Intuitive Encoder Memory](https://arxiv.org/html/2612.13219v1) | 2026-12-09 | §§3、4.2–4.6 将活动历史定期编译进分类器，标失效的条件记录不作新训练样本，结合独立快门评估。 2+2+2=6 | 标准完成 | 仅报告：快门近似慢目录，权威状态在显式可审计记录 |
| [PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies](https://arxiv.org/html/2612.12919v1) | 2026-12-09 | §§3.1–3.5、4.3–4.4/App I：接口绑定对象、阶段、动作索引；matched seeded 重启改变介入时刻/强度，对照返回 native 的恢复。 2+2+3=7 | 深入完成 | 仅报告：工具定位能够改变固定 VLA 轨迹，但在线何时应干预不是事后 oracle 能证明的 |
| [SALMUBench: A Benchmark for Sensitive Association-Level Multimodal Unlearning v2](https://arxiv.org/html/2603.26316v2) | 2026-12-09 | 五个 CLIP 比较基线从正确 Compromised checkpoint 重新运行；重要修订，不重复评分 | 深入完成 | 仅报告：同一任务的五个运行基线纠错，不能反推其他数据和模型的擦除能力。 |
| [Recall Before You Rank: Similarity-Guided Top-$K$ Reuse for Efficient Long-Context Attention v2](https://arxiv.org/html/2607.27692v2) | 2026-12-09 | 重测带 input norm 的真实 Q/K 支持复用并区分 GQA 共享粒度；重要修订，不重复评分 | 深入完成 | 仅报告：不同选择粒度下的同条件实验扩充，仍需单独验证实际端到端费用。 |
| [What pass@k Cannot Measure: Evaluating Diversity and Capability Retention after RL Post-Training v2](https://arxiv.org/html/2610.07405v2) | 2026-12-09 | 增加语义推理模式多样性，隔离只比较词形和多样解法；重要修订，不重复评分 | 深入完成 | 仅报告：说明词形收缩不等机制分布收缩，不把样本内一致性当普遍模式保持。 |
| [Beyond Routing Flips: Asymmetric Silencing in MoE Reinforcement Learning v2](https://arxiv.org/html/2612.02954v2) | 2026-12-09 | 沿因果前缀和 expert grouping 按相同分母分解 mismatch；重要修订，不重复评分 | 深入完成 | 仅报告：受测的对照收窄不一致的解释，不把固定参考或阈值移成训练通用配置。 |
| [Agentic Scaling of Embodied Tasks in Simulation for Synthetic Data Collection and Policy Evaluation v3](https://arxiv.org/html/2611.26046v3) | 2026-12-09 | 公开完整修订与分步 accounting，区分构建成功和策略可执行；重要修订，不重复评分 | 深入完成 | 仅报告：保留构建、修复、执行三阶段的受限证据，无真机或可解性保证。 |
| [TileKV: Rearchitecting the KV Cache for On-CPU LLM Serving](https://arxiv.org/html/2612.12029v1) | 2026-12-09 | 缓存命中仍受前缀反复读取，按预计读时长做 step admission；2+2+3=7 | 深入完成 | 整合：`INFER-KV-CACHE` [章节论证](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)。 |
| [REMEDY-RAG: Not Every Workflow Helps](https://arxiv.org/html/2612.11788v1) | 2026-12-09 | 同题同证据比较历史 workflow 是否比不附加该 workflow 有收益；2+2+3=7 | 深入完成 | 仅报告：两阶段 evidence region 校验局部成立，暂不改 Ch76 的策略 |
| [FacetMoE: Rethinking MoE Training for Fine-Grained Experts](https://arxiv.org/html/2612.12992v1) | 2026-12-09 | 高专家覆盖时，稀疏 dispatch 的中间通信可能比共享 gather 更贵；3+2+3=8 | 深入完成 | 仅报告：同 MXFP8 的架构对照不能与引入 MXFP8 相对 BF16 的联合收益合并；依布局重新测 |
| [dLLMSlice: Elastic SM Partitioning and Layer-Preemptible Refresh](https://arxiv.org/html/2612.13541v1) | 2026-12-09 | 分层保存 Refresh/Reuse 进度，避免长刷新阻塞短请求；2+2+3=7 | 深入完成 | 仅报告：是 dLLM 特定层边界和折衷，p99 与 goodput 不会共同单调 |
| [TraCT: Rack-Scale CXL Shared Memory KV Cache](https://arxiv.org/html/2612.13607v1) | 2026-12-09 | 让非一致 CXL 池同时支撑 KV handoff 和跨机 prefix reuse；2+2+3=7 | 深入完成 | 仅报告：Ch55 的跨机就绪义务已成立，下沉共享池的厂商行为限受测平台 |
| [OmniCXL: Streaming Speech Generation over CXL Shared Memory](https://arxiv.org/html/2612.13683v1) | 2026-12-09 | 把 CXL 共享池扩展成语音流有确认的分块传递；2+2+2=6 | 标准完成 | 仅报告：语音流的代次回收并非单次 KV handoff |
| [THiS: Tile-Based Sparse Grouped-Query Attention Accelerator](https://arxiv.org/html/2612.12722v1) | 2026-12-09 | 在 GQA 内把各 query 选择和共享读分开，复用子检查量；2+1+2=5 | 标准完成 | 仅报告：局部硬件模型与稀疏质量，不保证 GPU 端到端 |
| [Architecture-aware Kimi Delta Attention Inference on AMX CPUs](https://arxiv.org/html/2612.12960v1) | 2026-12-09 | Kimi Delta Attention 的 GPU 优先分块换到 AMX 时需改变执行路径；2+1+3=6 | 标准完成 | 仅报告：受测 CPU 及批准的模型精度，不改线性注意力算法所有权 |
| [Making Sense of NCCL: An Operational Semantics](https://arxiv.org/html/2612.12035v1) | 2026-12-09 | 命令对上、host group 提交和 CUDA stream 消费是三层正确性；3+2+3=8 | 深入完成 | 仅报告：受控 NCCL executable semantics 不代替现场版本与运行时验收 |
| [Certunda: Certified Rounding for Bit-Identical LLM Inference](https://arxiv.org/html/2612.12468v1) | 2026-12-09 | 确定性也可以认证正确舍入值，不必钉死并行计算计划；3+3+3=9 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节论证](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先声明数值参考合法输出与可重放要求)。 |
| [ResRound: Improving Native NVFP4 Training](https://arxiv.org/html/2612.11732v1) | 2026-12-09 | NVFP4 用低比例残差及调舍入处理两种 operand 噪声；2+2+3=7 | 深入完成 | 仅报告：训练损失和大 GEMM 速度来自不同测试，不能互证 |
| [OverDrive: Fast and Fresh Serving of Vision-Language Driving Programs](https://arxiv.org/html/2612.13518v1) | 2026-12-09 | 控制每帧 state 与轨迹发布频率分开，新鲜度须测闭环；2+2+3=7 | 深入完成 | 仅报告：仿真 pipeline 的局部收益不等真机控制安全 |
| [Blaze: Portable ML Compilation From Plain Loops](https://arxiv.org/html/2612.13627v1) | 2026-12-09 | 先声明标量循环，再把优化计划与执行证据分别下放；2+2+2=6 | 标准完成 | 仅报告：同类后端合约验证，未证任意算子编译行为 |
| [Three Million Models Are Not Three Million Compilation Problems](https://arxiv.org/html/2612.12042v1) | 2026-12-09 | 模型衍生名数不等后端架构专用类数，尾部由执行语义决定；1+2+2=5 | 标准完成 | 仅报告：只分类给定版本及 18 个基础族，不解释整个生态 |
| [FPGAI: Executable Tensor Contracts for Architecture-Aware FPGA Compilation](https://arxiv.org/html/2612.13340v1) | 2026-12-09 | 由相同 refinement 导出 HLS 与可执行张量时序约束；2+2+2=6 | 标准完成 | 仅报告：FPGA 小算子支持独立验收，不推全模型通用 |
| [TraceAssist: Let Code Measure, Let the LLM Explain](https://arxiv.org/html/2612.12143v1) | 2026-12-09 | 程序从 trace 算事实与证据，模型只解释而不添事实；2+2+2=6 | 标准完成 | 仅报告：这是 Ch69 的证据边界在构造 trace 的局部对照 |
| [Permission-Aware Answer Caching for the Agentic Web](https://arxiv.org/html/2612.11779v1) | 2026-12-09 | 相似答案可提议复用，当前请求权域必须按全源谱系独立验；2+2+3=7 | 深入完成 | 仅报告：依赖完整 lineage 和权限快照，作者模拟不替代真实隔离验收 |
| [Encode Alone, Compose Together](https://arxiv.org/html/2612.13022v1) | 2026-12-09 | 能读对各自 KV 的必要事实也可能组合失败；2+2+3=7 | 深入完成 | 仅报告：受控分隔深度和浅层重连，不把更长推理当通用修补 |
| [LEAF: Beyond Correctness in Multi-Agent Failure Attribution](https://arxiv.org/html/2612.12514v1) | 2026-12-09 | 责任标签看似正确不等证据链正确，可监督依据改写；2+1+2=5 | 标准完成 | 仅报告：共用任务和 harness，非未见系统因果诊断 |
| [LatentShield: Composable Latent Multi-Agent Systems](https://arxiv.org/abs/2612.12681v1) | 2026-12-09 | 潜在通信后仍需在对外决定前保可观察防御边界；2+2+2=6 | 标准完成 | 仅报告：受限代理评估，不当隔离或防护保证 |
| [Tool-Prune: Calibrated Schema Pruning and Confidence-Gated Routing](https://arxiv.org/html/2612.12523v1) | 2026-12-09 | 缩工具 schema 可省单次 token，却可能损伤真会话缓存；2+2+2=6 | 标准完成 | 仅报告：只用当期具名 live-cache 对照，不把先公开引擎再次当发布 |
| [A Write-Path Reconciliation Leak in Shared Agent Memory](https://arxiv.org/abs/2612.12108v1) | 2026-12-09 | 读取路径授权不等维护和持久派生写入已授权；3+2+3=8 | 深入完成 | 仅报告：作者自定义共享池的防御问题，现有平台隔离不能从受限模拟推广 |
| [Biolab at TREC 2026 RAG Track](https://arxiv.org/pdf/2612.12984v1) | 2026-12-09 | 同一检索池做生成器和证据组合两因子配对；2+1+2=5 | 标准完成 | 仅报告：所测证据与输出长度的差异，不能只从裁判偏好宣布可迁移 |
| [Noesis: Enterprise Knowledge Retrieval Without Confabulation](https://arxiv.org/html/2612.13449v1) | 2026-12-09 | 结构化桥接证据的收益可能被模型容量抵消；2+1+2=5 | 标准完成 | 仅报告：固定库、匹配对照的局部作用，不推通用 RAG 策略 |
| [Lazy-Pulling Cache v3](https://arxiv.org/html/2611.11739v3) | 2026-12-09 | 将平台不可能性收窄为有界失败，并单独测共享盘争用；重要修订，不重复评分 | 深入完成 | 仅报告：Ch61 已区分 accounting 与 read path，额外共享盘失败只在受测配置 |
| [EdgePace v2](https://arxiv.org/html/2610.37307v2) | 2026-12-09 | 补相同目标模型的对照，尾时延与产量可反向排序；重要修订，不重复评分 | 深入完成 | 仅报告：不把配不同 draft 的调度合成普遍改进 |
| [DynamICCL v2](https://arxiv.org/html/2611.10984v2) | 2026-12-09 | 将 AutoCCL 调参窗口与收敛后持续负载分开；重要修订，不重复评分 | 深入完成 | 仅报告：公平对照改均值解释，不证明更省方差或线上 SLO |
| [Cnuas v2](https://arxiv.org/html/2609.15889v2) | 2026-12-09 | 补公开 artifact 与两 guest 独立 RDMA 功能检查；重要修订，不重复评分 | 深入完成 | 仅报告：不能等同宿主机整个硬件矩阵的 RDMA 性能已测 |
| [Query-Encoder Updates for a Fixed Image Index v2](https://arxiv.org/html/2612.08575v2) | 2026-12-09 | 追加固定图索引的后端和人审边界，原配对界非新；重要修订，不重复评分 | 深入完成 | 仅报告：原界不改，补 cross-label 与索引限制 |
| [HetRL v3](https://arxiv.org/html/2512.12476v3) | 2026-12-09 | 新增多厂商权重同步与训练 PP transport 分项；重要修订，不重复评分 | 深入完成 | 仅报告：重量化同步与正反方向通信分别计费 |
| [HeteroVDiff v2](https://arxiv.org/html/2610.16244v2) | 2026-12-09 | 补单专家 Neodragon 与旧双专家跨设备对照；重要修订，不重复评分 | 深入完成 | 仅报告：新增布局残余能耗与延迟取舍，不推跨 NPU 通用 |
| [LLM-based Embeddings v3](https://arxiv.org/html/2602.01572v3) | 2026-12-09 | 在同 prompt 和 backbone 拆投影效应，留负向任务；重要修订，不重复评分 | 深入完成 | 仅报告：特定样本的 embedding 收益不代检索验收 |
| [PrivacyGuard v2](https://arxiv.org/abs/2610.16778v2) | 2026-12-09 | 把可信侧变换与已交付的多轮视图分开；重要修订，不重复评分 | 深入完成 | 仅报告：仅保留防御边界，不能给跨轮隐私保证 |
| [TAMAS v2](https://arxiv.org/abs/2511.05269v2) | 2026-12-09 | 补不同拓扑的防御负结果、覆盖范围和不确定性；重要修订，不重复评分 | 深入完成 | 仅报告：只给防御性评估，不推稳健全域策略 |

## 4. 证据与知识整合

### [Inference Water and Energy Use](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)

方法依赖固定流量、特定云容量和地区系数，区分直接与间接用水，不是边际成本。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Codex CLI rust-v0.175.0](https://github.com/openai/codex/releases/tag/rust-v0.175.0)

官方稳定发行与 PR 核作用域；发布兼容/批准约束强制深审。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Claude Messages / Managed Agents：异步工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools)

官方两接口分开，等待语义不代替实际取消、幂等和权限。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance)

同共享上限模拟比较只读副本、紧急写和额度；角色说明不是强制配额，不能保证生产。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Claude Managed Agents self-hosted：暂停控制面](https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent)

核明确边界、runner 版本、已开始工具的真实副作用，不能把暂停写成事务回滚。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Claude Managed Agents：应用自定义工具的权限策略](https://platform.claude.com/docs/en/managed-agents/permission-policies#custom-tools)

许可结果、应用执行和副作用判据三份，旧 runner 兼容必须检查；安全约束强制深审。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Claude M365 connector：默认写工具迁移](https://claude.com/changelog/microsoft-365-write-tools-turning-on)

管理员边界、是否进入 Ask 和已发布效果分开；发布权限变动，限本功能。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Claude 企业安全控制和审计 API](https://platform.claude.com/docs/en/release-notes/overview#december-9-2026)

已发布能力及租户配置有界，不从目录存在推及所有企业。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Claude Code v2.1.340](https://github.com/anthropics/claude-code/releases/tag/v2.1.340)

精确发行审最小权限及已存在否定路径，纠错触发深审。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Qwen Code v0.29.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.7)

按发布 PR 的负对照核验恢复；未验证本机运行，release 持久化正确性深审。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [VeOmni v0.1.15](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.15)

仅在声明组与旧精度路径触发，精确 PR/发行源核对，非跨设备证明。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [Kimi Code Desktop 1.7.0-canary：已发布会话索引读取](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261209060000-6a0e400)

有同版本读代先读，否则降级；锁争用及半成品隔离是作者测试。 [原始发行／研究证据](../_sources/daily-20261210/INSTITUTIONS.md)。

### [The Statistical Complexity of Selective State-Space Models](https://arxiv.org/html/2612.11727v1)

§§3、6、9：固定状态的一层非选择性线性递推及线性读出的 Lévy area 风险有下界；选择性同状态构造可表达该项。允许两层不对称非线性可突破一层下界。分开 fBm oracle 与训练样本，模型未达到 oracle 速率；非通用 SSM 优势。

### [Seeing Is Not Using: Revisiting Visually Grounded Reasoning in Multimodal Reasoning Models](https://arxiv.org/html/2612.11792v1)

§§3–5/T3–4 用同样题目、训练配方和 trace 来源比较留下或删掉坐标的版本，再做坐标编辑影响后续理由的检验。宏观成绩置信区间跨零，合成计数等子组不同。IoU 高不证明推理用框；模型/训练分布有限。

### [WorldTruth: Benchmarking Failure Fidelity in Robotic World Models](https://arxiv.org/html/2612.11851v1)

§4/App E–G：有对应失败参考视频，单列同一操作阶段的失败事件是否保留；文本和动作条件分轨。遮挡/判不清分母不同，细接触出现人评分歧，逐项给上下界；不能把 VLM 判分等同真实失控率。

### [Task Vector Reuse Along Pre-Training Trajectories: Predicting and Accelerating Post-Training Evaluation](https://arxiv.org/html/2612.11879v1)

§§3–5：同一预训练轨以锚点 SFT 差向量估各 checkpoint；四条 2.5B 训练轨比较直接迁移与距离效应，PC1 校正只比 S1/S4，继续 SFT 只评 S1 的九对，锚点训练成本另算；离锚越远代理差变大，再 SFT 是另一训练预算。不把分数秩相关当部署候选真实排序。

### [Remember, but Drop the Clocks: Training-Free Denoising Residuals for Multimodal Diffusion Language Models](https://arxiv.org/html/2612.11920v1)

§§3.2–3.4、4.2–4.5：对 masked/decoded 各估去噪阶段方向，从前步 attention 输出去除再递交；比较原模型和全残差。方向不是可证明的完整解耦，仍需驻留过去激活；不套用到视频步调度。

### [Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning](https://arxiv.org/html/2612.11922v1)

§§3–4：组内支配体积更看重低排名项；可加 Lagrange 约束，文本到图像和语言代理分开。无需手调统一权重不等不用选择组分布或目标阈值，不是任意指标同时提升的证明。

### [One Touch, Two Futures: Counterfactual Evaluation and Calibration for Contact World Models](https://arxiv.org/html/2612.11970v1)

§§3–6 保持总体力学与目标动作，只复用或重采局部接触场，测先前触摸导致的告知量。有信号仍会过度更新；似然／几何门在分组对照改善，但迁移差且持续力学信念依赖先验监督。

### [Acting on an Observational Log: Offline Reinforcement Learning Agents Cannot Identify What Their Actions Cause from the Log Alone](https://arxiv.org/html/2612.12016v1)

§3构造同观测核、异干预转移的两个有限模型，含两步。结论是纯日志不能识别，不推已知机制或满足因果调整前提的离线方案也无能，更不是 RL 不能交付策略。

### [Plan2Stream: Real-Time Long Audio-Video Generation with Continuous Planning](https://arxiv.org/html/2612.12018v1)

§§3、5–6：取短窗口的 ahead plan 对齐短 synthesis chunk；离线训练和线上 planning/synthesis/decode pipeline 分开。长生成的平均可维持并不证明每刻 deadline，专用对齐和蒸馏也变化。

### [Spartan: An IO-Aware Block-Sparse Kernel for Transformer MLP Inference on A100 and H100](https://arxiv.org/html/2612.12081v1)

§§3–5/App D 在 A100/H100 的 Qwen3 batch-1 decode 等用连续 kept blocks 并融合投影，比较 cuBLAS、2:4 与 reduced-width dense。短 prefill、恢复质量和端到端不同；另一小模型材料里密集裁剪的质量保持反而较好。

### [Bicameral: Memory-Efficient Transformer via Latent Tensor Rematerialization](https://arxiv.org/html/2612.12167v1)

§§3、4.2–4.4、6：对被重参数化的矩阵，训练的主权重与优化器状态属于 code 和生成器；物化矩阵仍可有临时 FP32 梯度累加；完整矩阵按更新复用或重计算。相同有效 shape 与相同存储量不是一个对照；2B 形状、10B/40B tokens 不证明任意规模，长 prefill 另需物化；量化降低位宽，分片移动驻留，这里改训练状态所有权。

### [Content Clipping: Stabilizing Language-Model Training at the Data Source](https://arxiv.org/html/2612.12169v1)

§§3–5 把异常梯度步对应的样本交给诊断后过滤／重写，并在 SFT 和 RL 比较。范数联动是代理，不能把同批各样本归为根因；judge 再写入改变分布，不能只按 loss spike 认可收益。

### [ARMem: Autoregressive Latent Memory for Streaming Video Generation](https://arxiv.org/html/2612.12341v1)

§§3.2–3.4、4：前一 latent memory 引导下一块，双 LoRA 分开生成与写入、历史 readout 做监督。LTX 未做 Streaming Long Tuning 的消融里，去掉记忆让 30 秒生成的对齐总分退步，画面质量代理反而略好（表 4）；Wan 共享/双 LoRA 是另一对照（表 6）。状态只留所学任务的信息，回读不是完整档案。

### [StripeAttn: Continuous Temporal Stripes for Training-Free Sparse Attention in Joint Audio-Video Generation](https://arxiv.org/html/2612.12344v1)

§§3–4/App A.3 只稀疏视频间注意力，涉及音频和文本的路径保留，再通过分页直接访问避免 gather。固定四张 H100、BF16、TP2/Ulysses2、49 步和 768p 的 JavisBench-mini 上，作者显示相对 Dense H3 延时下降却报告 DeSync 变差（表 1/App B）。局部耗时不等任意工作负载表现，pattern 稀疏率也不能替真实搬运。

### [LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models](https://arxiv.org/html/2612.12385v1)

§§3.3–3.5、4 用 selected depth 的学生 rollout 重写/验证目标，再以末轮梯度作对齐；Ouro-2.6B、两教师和指定任务，另付生成和验证成本不当免费能力。

### [FactorRoute: Cost-Aware Conformal Routing of Large Language Models](https://arxiv.org/html/2612.12473v1)

§§3–5/App A：条件难度因子描述模型相关失败，排序后按代价与风险停在某个深度。保证要求交换性且边际；停止最优只针对给定序列，运行分布 drift 要另验。

### [VideoFS: Agentic Long-Form Video Understanding via File-System Workspaces](https://arxiv.org/html/2612.12509v1)

§§3–4 离线描述并构建带时址的 workspace，在线尽量只查低费文本但能回看源帧；同 backbone/tool 的消融（表 2：GPT-5-mini，Video-MME v2 无字幕至少 15 分钟）中，撤源帧复核既掉准确率也增加了搜索时延；去掉在线 loop 会大幅减少时间，却另有质量损失。线上时间排除离线材料化，不能用文本预先覆盖所有未来问题。

### [Do Mixture-of-Experts Transformers Repair Routing Errors?](https://arxiv.org/html/2612.12529v1)

§§3–4/T2–3/App I：同 token 同层同初扰范数的随机方向作 null，分别冻结 downstream router、归一化与共享专家。三家族单点对照不支持普遍主动自修；重复扰动的 DeepSeek 子组可反向。共享专家的输出分布分数和 residual 幅度不总一致；INT8 不变专家也可变 gate。

### [Match While Alive: A Survival View of On-Policy Trajectory Distillation](https://arxiv.org/html/2612.12553v1)

§§3–5，累计 hazard 让原学生前缀越过预计可恢复期时减小 teacher matching 权重；零 hazard 回到常规 OPD。受测教师恢复率是代理相关，不能确定真实首次错误或对任意教师有效。

### [LLM Memory After Source Revocation: Claim Persistence and Targeted Invalidation in RAG](https://arxiv.org/html/2612.12564v1)

§§IV–VI 同离线存档对比全传递失效、仅筛有血缘载体和重生成；按原输入与写入配对标人审。清除必须覆盖真实消费者，重生可失去原正确内容；未登记载体、并发和线上范围不在验证。

### [LiTe: A Linear Probe Is Enough to Stop Latent Reasoning](https://arxiv.org/html/2612.12575v1)

§§4–7/App C 冻结 backbone 用参考解步数拟合独立门；同一门各步使用，验证准确率容差不满足则不提前停。部分模型确实走满，样本外阈值、服务 SLO 没有保证。

### [Same Text, Different Bindings: Relational Memory in Contextualized KV States](https://arxiv.org/html/2612.12618v1)

§§3–5/T4，两段历史压成相同文本，在原历史缓存内容供体/受体做成对交换，含重定位 key、固定 KV 位置预算和不同查询。键改变可重定向已上下文化状态，不能让只凭文本重新构造的 values 一样工作；不保证唯一电路。

### [Bigger Is Not Better: Inverse Scaling and Arbitration Failure in Counterfactual Visual Grounding](https://arxiv.org/html/2612.12852v1)

§§3–5：用违反常识图像诊断，分开跨同族模型尺寸和插入 SAE 的指定 VLM 对照。放大未必普遍变差；探针诊断、局部介入和架构推广不能混证。

### [Depth Is Not Enough: Compositional Generalization in Looped Transformers](https://arxiv.org/html/2612.12889v1)

§§2–4 冻结已训 LoopLM，一次只给真实 operand 位置或只增迭代；固定偏移能外推，语法需查址时额外深度不能代替访问，树任务的 oracle 修复仍局部。领域／强制已知操作数局限明确。

### [When Solver Progress Outruns Selection in Self-Evolving Agents](https://arxiv.org/html/2612.12902v1)

固定 solver 重放同候选池，仅按可审计的动作后验事实蒸馏、single-use gate。可恢复幅度取决于池里正确候选和标签可得，不能把 oracle 移植线上或宣传为 solver 改进。

### [Embodied Veto for Vision-Language-Action Policies: Training-Free Runtime Subtask Selection via Low-Level Trajectory Previews](https://arxiv.org/html/2612.12911v1)

§§III–V，对同 veto 后盲选和较大 VLM 切换，候选由同一低层 VLA 的预测轨迹比较。受相机估框误差与障碍密度影响；仿真三项对照不证明避免真实碰撞。

### [Poisson-Kernel Attention Initialization for Sparse MoE Pretraining](https://arxiv.org/html/2612.12933v1)

§§2–4/F4：多尺度 RoPE 位置初值加 head 方差配平，与标准、局部卷积、辅助 loss 对照，测浅专家联合移除的损失。诊断是上游信息不足而非只看路由速度；特定 5B 形状和训练安排。

### [Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention](https://arxiv.org/html/2612.12939v1)

§§3.2–3.4、4.2–4.6，估每头衰减时长补短校准漏掉远期 Fisher 的比例，只改跨头预算而不改头内排名。Gated DeltaNet 与 Qwen 混合实验检索敏感而 PPL 可遮住；不同 keep 与吞吐配置分开，衰减模型错配需重校。

### [Trajectory-Aware Precision Scheduling for FP4 Attention in Video Diffusion Transformers](https://arxiv.org/html/2612.13017v1)

§§3–5：等高精度调用预算下按两段式候选与 BF16 完整终点误差选 timestep，比较瞬时误差和等条件样本。离线需要多次去噪，不是自适应每 prompt，跨架构重新搜。

### [RayMem: Ray-Indexed Memory for Consistent Video World Models](https://arxiv.org/html/2612.13043v1)

§§2–4：相机命令位姿得射线不需要估深度；近射线与 latent 相似共同控制合并，读目标视域条目。不能解决一般新视角融合、遮挡后重访或真几何表示。

### [Temporal Causal Observability: Separating Persistent Causal State from Perceptual Access](https://arxiv.org/html/2612.13053v1)

§§3–5 同潜状态轨只换视图可达性；一帧条件替代不可辨识，正交时同步线索估计总体校正收益而非逐帧判定；RME 边缘化失真状态。多视图共享误差、都不可见时仍失败。

### [vla-hip: Real-Time Vision-Language-Action Inference on an AMD APU with HIP Kernels and Reference-Gated Numerics](https://arxiv.org/html/2612.13120v1)

§§3–8 AMD APU 少行 GEMM/attention，把数值 reference、release 回归、仿真行动、CPU 核预算分开。论文的独立 C++ reference 只覆盖具对应实现的模型；定位交接及时性不能从纯模型耗时推出。

### [GraphGit: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling](https://arxiv.org/html/2612.13192v1)

§§II–V，持久 scene node ID 保存观测变化，世界模型预测 typed diff，再与真实传感器读取比较后判进度。full history 还多计数和最近子目标，不把测得差只归因于变更日志；可漏检错判。

### [How Predictable Is Expert Routing in MoE Models?](https://arxiv.org/html/2612.13265v1)

§§2、4–6 同前缀分叉，区别未来方差上界、可训练预测器实得与采样未知 token；窗口专家集合和每 token 路由不同。受限单用户慢链路模拟与线上多租户无关。

### [Why Edits Erase Untouched Facts: Capacity Separation in Delta-Rule Memory](https://arxiv.org/html/2612.13272v1)

§§2、3.1、4–5：两条历史只改同一未编辑事实，反复编辑另一事实并精确恢复字典，再测未编辑事实。Exact-Diff 需要显式旧值及稳定地址抵消写入；耦合/非扩张条件的界不覆盖任意独立 erase/write 或真实长记忆全形态。

### [Scaling Looped Language Models: Regularization and Efficiency in Depth](https://arxiv.org/html/2612.13385v1)

§§2–5/App C–E：HySparse2 对照三种 loop 和独立增深，最佳只共享 routed experts，注意力/router/norm 分轮；同轨迹 SFT 和小模型 from-scratch 分开。参数增量小、生成少不等每步执行不增或线上延迟价。

### [AgentBlackBox: Learning Counterfactual World Models for Debugging and Repairing Language Agents](https://arxiv.org/html/2612.13437v1)

§§3–5 只从可验重起点生成反事实标签；同失败中的候选排序与独立试错，区分有可行候选的失败和全保留失败。没有可靠初态不会产生可信标签，不保证真实管理工具可回滚。

### [What Memory Do World Models Need?](https://arxiv.org/html/2612.13504v1)

§§3–4 freeze 主干，按 full-history attention response 校准分配 summary/exemplar/两者，注意摘要槽代表条数对归一化的影响。目标用总 KV 预算和受测 WBench 图像；不支持无损或没有重新校准的迁移。

### [Why Does Deep Learning Generalize? Coherent Fitting](https://arxiv.org/html/2612.13660v1)

§§2.1–2.3 用有限步 CE-SGD、局部稳定限制、标签和谱间隙数据结构解释共享模式先于细节。作者报告多段机器核验，不等核验自然数据假设成立；不把该覆盖扩到 AdamW 的通用 LLM。

### [FlashMEM: Bridging Agent Memory and Efficient LLM Inference](https://arxiv.org/html/2612.11982v1)

§§4–6/App B：分精简记忆+证据回取与 serving 端跨组合局部 KV 重用，匹配相同原段/不同问题和重计算预算。构建、读取和终端 TTFT 的分母不同，别把数据集成本和净线上费用相加。

### [How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination](https://arxiv.org/html/2612.11997v1)

§§3–8：同轨迹延长窗口、强制答案、重复前缀接续三种控制。周期重复与无循环拖长对加预算反应不同；大部分压缩先模拟、部分做真 kernel，不能从某低位格式推普遍不终止或高位无风险。

### [REVIVE: REVisable Inference-time Visual Event Memory for Streaming Video Understanding](https://arxiv.org/html/2612.12422v1)

§§3–4：不确定边界用 provisional ledger 和 source-linked witnesses，旧事件按可版本化 subspace 限定拆合，预算倾向高修订风险事件。不同冻结 backbone 对照仍依事件证据和账簿大小；过窗丢证据不能真正重开。

### [Recoverable Context Compression for Long-Horizon LLM Agents](https://arxiv.org/html/2612.12493v1)

方法 Context Bookmarking、实验 RQ1–3：按语义成本级联遮蔽，保确定指针把旧观察恢复到当前分支。不等召回起来后自动可用，备份存在、权限、额外 token 和路径选择须另验；对最接近的 Context-Folding 是不训 RL 的同模型重实现。

### [MADE: Pre-Generation Auditing of Directional Exposure in Agent Memory](https://arxiv.org/html/2612.12621v1)

§§3–5 对固定词数、来源和相关度的 pack 分开相关与目标方向，再测单目标响应。方向标签、外置价值以及 judge 的口径限制结果；实际暴露不替换真实性或授权判断。

### [JanusWorld: Your World Generator is Also a World Memorizer](https://arxiv.org/html/2612.13205v1)

§§3–4：同一 DiT 做写入和生成，两遍训先独立并行编码后联合消费；推理末次去噪共产视频和记忆。作者完整重训 Wan2.2 视觉路径，协议仅依 MBench/MIND，不能视为附加任意冻结模型的无费记忆。

### [EnMem: Experience as Intuitive Encoder Memory](https://arxiv.org/html/2612.13219v1)

§§3、4.2–4.6 将活动历史定期编译进分类器，标失效的条件记录不作新训练样本，结合独立快门评估。不由 EDA 成绩支撑通用 Agent；新策略尚未编译、分布漂移和 false accept 时仍要权威执行授权。

### [PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies](https://arxiv.org/html/2612.12919v1)

§§3.1–3.5、4.3–4.4/App I：接口绑定对象、阶段、动作索引；matched seeded 重启改变介入时刻/强度，对照返回 native 的恢复。不确定何时介入、同条件重复的性能波动和 hindsight 上界必须分列，不普遍声称上线上升。

### [SALMUBench: A Benchmark for Sensitive Association-Level Multimodal Unlearning v2](https://arxiv.org/html/2603.26316v2)

§5/T3/T5 与末补充说明：前版衔接从基础 OpenAI CLIP 错起步，预算与措施的参数保持而由有敏感训练暴露的模型重测；剩余跨数据/容灾能力不据此背书。

### [Recall Before You Rank: Similarity-Guided Top-$K$ Reuse for Efficient Long-Context Attention v2](https://arxiv.org/html/2607.27692v2)

新原件 Methodology/Group ReTopK 与表 A2 比 per-head/per-group。旧回顾漏 input-layer norm，App B.4 以每模型四段 16K PG19 修正 native 投影；主图 2–3 仍沿原提取，不用校正结果替代全部结果。在线 FIFO short-support 和回顾访问不同，读集合与存全 KV 不混。原 [8 月 1 日](../../08/01/README.md)保留 v1 时间；不重计。

### [What pass@k Cannot Measure: Evaluating Diversity and Capability Retention after RL Post-Training v2](https://arxiv.org/html/2610.07405v2)

§4/App C–D：沿旧 rollout、训练和已有标签，增加对解法类型的核对统计，并列未识别样本；matched depths 较硬题的熵区间跨零，不由词形收缩宣称推理模式减少。不是新训练、rollout 或重新收集标注。

### [Beyond Routing Flips: Asymmetric Silencing in MoE Reinforcement Learning v2](https://arxiv.org/html/2612.02954v2)

§6.1/App H：replay 固定焦点样本专家顺序、logprob、advantage 和有效 token 分母，只改同组其它样本，选定案例可改变焦点梯度是否为零。保 paired clip threshold 与 optimizer 历史的独立解释；这些是有界 GRPO 反事实，不把小样本方向结果当出现频率或把翻转数当唯一机制。原 [12 月 4 日](../04/README.md)的候选日期不改。

### [Agentic Scaling of Embodied Tasks in Simulation for Synthetic Data Collection and Policy Evaluation v3](https://arxiv.org/html/2611.26046v3)

§§3、4/App A.1–3：分层实体绑定、初态和目标对齐旧框架仍在；新稿给成对修复及诊断账本，区分构建尝试、保存记录且不以 task/version 帐充当独立任务数。只采用作者公开的 v3，v1 的授权撤回不回填成正证据，不由仿真检查推出每任务可解。

### [TileKV: Rearchitecting the KV Cache for On-CPU LLM Serving](https://arxiv.org/html/2612.12029v1)

§3.2–3.4、§5/T2/F7/F10/F13–17：缓存命中省前缀重算，不省后缀 attention 访问。合并同 GQA group 的 query head 和新 token tile，分段共享 cached prefix 在 core L2 中的读取，F15 的外部 DRAM 读仍各约一次；INT8 逐 token/head scale 供 AMX 短 query 原生乘，很多 row 则按 range 一次转 BF16 再复用。step budget 拟合“读了多久”而非只数新 token，有 TTFT 到期例外。28c Xeon Gold 5512U/26 inference cores、DDR5、vLLM CPU 0.32；主 Qwen3-8B W8A8、对照 BF16 KV/修复后的 FP8 KV、统一 80 GB（其余模型另设）；TPOT 100 ms、TTFT 共同未加载 prefill 基准的 3×（下限 0.5s），goodput 是 90% 双 SLO 的 offered load，不是每 token 快 48.3×。LooGLE 8K/12 token 48.3× 主要是 BF16 cache 整体不容纳文档而驱逐重算；Warm 4K–16K/10 token 双方全命中时 1.85–4.12×。F11 局部问答精度非全任务等价，跨 CPU/模型校准另计。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [REMEDY-RAG: Not Every Workflow Helps](https://arxiv.org/html/2612.11788v1)

§3–5/T2/App B.2 T11–13：旧执行成功不等于给当前 evidence 加 workflow 有益；从同题同初始 passages 得到对 bare full-registry 的配对 utility 增量，tree-growing 拟定 evidence region，disjoint NQ/HotpotQA certification 用八项单侧同时近似 95% 下界，未过回退为 no intervention。冻结 Qwen3-8B、温度 .2/top-p .95、共用 retrieval/候选库/预算的三数据集路由对照隔离准入；重点是同工作流库，非把所有收益归因于认证。T1 五维 Wikipedia QA 的宏 F1 是首个预先构建 map/首运行，App B.3 三重建、C.1 波动与对照；跨 executor/OTT-QA/MedHop 是有限 transfer，离线 GPU 小时排除索引、共享训练和复核开销，非线上 latency 降幅。不把区域平均增量当每请求保证。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [FacetMoE: Rethinking MoE Training for Fine-Grained Experts](https://arxiv.org/html/2612.12992v1)

§§2–4/F6–8、App C.5：固定 expert FLOPs 不能固定 Top-K 激活跨 rank 的覆盖、router 和中间张量流量；高覆盖时可把 activation AllGather 提前与高精度 router 重叠，按结果分组，combine 用 ReduceScatter；router windowed accumulation/FP32 merge 和 MXFP8 SwiGLU/activation replay on-chip 是独立层级贡献。F6 的 sparse GPU dispatcher 在低 K 胜出（不是总通信量下降），matched layer 共用 MXFP8、EP=8/TP=1。8 GPU FG-OLMoE 从零、64 GPU Nemotron 3 Super 120B-A12B continued pretraining、FineWeb-Edu 1.05B tokens；相对 MXFP8 HybridEP 两项约 1.38×、peak memory 低 22–54%，验证 loss 类似。相对 BF16 All-to-All 的固定预算速度为 1.94×/1.34×，2.00× 是 FG-OLMoE 达指定 BF16 最终验证损失的时间比；两指标均混入精度差，非机制单独收益，也非收敛至大模型全程证明。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [dLLMSlice: Elastic SM Partitioning and Layer-Preemptible Refresh](https://arxiv.org/html/2612.13541v1)

§§3–6/T2–4/F8–10、§8：block KV cache 的长全上下文 Refresh 和轻量 Reuse 周期共置；层边界保存完成进度，弹性重分空闲 SM 并按剩余工作/等待时长排 Refresh，不是 CUDA 任意时刻中断。与 Sangam 及相同 work-aware policy 的 Sangam-WA 区分调度与空间执行；A100 LLaDA-8B/Dream-7B，L40S LLaDA-8B，Azure/LongBench QA/arXiv 三负载、三到达序列，2× isolated latency SLO 下 80% 达标的 capacity A100 +7–30% 对 Sangam。重载长输出 arXiv p99 反增 11–19%；提高老请求优先级以少部分 goodput 换 tail，轻载近似 baseline。bitwise 对齐只验作者选定的同模型路径，不是任意 attention/cache 语义。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [TraCT: Rack-Scale CXL Shared Memory KV Cache](https://arxiv.org/html/2612.13607v1)

§4.2–4.5、§5.1–5.4/F4–10：同一 non-coherent Type-3 memory 既做 P→D handoff 又做 rack prefix store；本机/跨机两级锁，单 writer/cacheline 隔离和 flush/fence 再发布，offset 目录不传进程指针；GPU→CXL 和 CXL→GPU 的 DMA 仍要执行，不是完全 zero-copy。2/4 台 A6000、100 Gb RDMA、128 GB Niagara 2.0、Dynamo/vLLM 0.10.1.1、逐字节同 trace、统一 load-only router；1P1D 500 ShareGPT 对话、c=100，TTFT≤400ms/ITL≤100ms 的 goodput 约 4 req/s（LMCache 1.9×），平均 TTFT 422/1086ms，ITL 与完成吞吐近似；NIXL 配置有 host staging，不是 GPU-direct 上限。2P2D 严格另列 c=16 agentic throughput（1.4× MooncakeStore），非同一 SLO 实验。不外推 crash recovery、任意 rack 扩展或生产隔离。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [OmniCXL: Streaming Speech Generation over CXL Shared Memory](https://arxiv.org/html/2612.13683v1)

§§III–V/TII/F6：语音 pipeline 不只有初始化，消费者按 request 找 streaming chunk 并确认后独立复用；producer/consumer 各写一代标志，无跨 host RMW。init 只占 Thinker→Talker 2.39% 次数但 88.18% 字节，16 KiB/4 MiB 两类 slot 对比等数量统一 4 MiB，减少 94.63% provisioned payload（非总内存实测降幅）。三 H200/三 host、100Gb NIC、Niagara 2.0、vLLM-Omni，c=60、每配置 300 requests，默认 Mooncake RDMA 1.312→2.608 req/s、TTFA 2.532→1.580s；均值 RTF 仍 1.018，108/300 请求各自满足 RTF≤1，不是实时保证。DRAM 对照共置在一台主机，不是纯介质 A/B；不外推慢消费者和其他模型/配置。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [THiS: Tile-Based Sparse Grouped-Query Attention Accelerator](https://arxiv.org/html/2612.12722v1)

§§III–V/F5：GQA 共享 K head 不自动共享实际取数，tile-major 对各 query head 独立剪枝后按需共享 K，复用高 bit 部分和而非为剪枝与完整评分分别访存。ChatGLM3-6B-32K、七 LongBench 任务，QKV INT8 两者、匹配 quality-loss/面积/工艺/SRAM/HBM；28nm 800 MHz RTL 综合+cycle/DRAM 模拟的 attention 相对 Sanger 10.91× 加速、17.26× 能效，不是完整模型或芯片实测，压缩掩码/任务和内存设计依赖。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Architecture-aware Kimi Delta Attention Inference on AMX CPUs](https://arxiv.org/html/2612.12960v1)

§§3–5/F2–5：向量化 GPU-flow CPU 对照给出 expanded inter-chunk work（显式逆）、跨 chunk staging 和 intra-head barrier 三个成本；prefill head-owned L2 局部递推、必要时沿 value 轴并行，decode 融合整 head；不是“CPU 快于 GPU”的实验。单 NUMA Xeon 6982P-C/64 物理核心、Kimi Linear 48B-A3B 单 rank BF16、SGLang 同权重/投影/MoE、1K–32K 单请求，2.66–3.21× KDA kernel 只转为 1.11–1.18× TTFT；decode batch 1–16。所测输出 token parity 不是中间全 bit 或长序列稳定性；并行收益取决于独立 head 数和 cache 容量。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Making Sense of NCCL: An Operational Semantics](https://arxiv.org/html/2612.12035v1)

§§3–5/F11：把 rank command matching、host group 作用域和 CUDA stream execution order 分离。组给出共同 launch/进展约束，不自动等价于所有调用合成一个 collective 或任意跨流可并发；归约签名一致包括 op 和 root，某个配置“能跑”不证明错配受支持。147 个 litmus 每项至多一百万次或一小时，案例覆盖 matching/ordering/sync/alias，不是性能基准、穷尽状态或 NVIDIA 已通过的新规范；User Guide 修订及测试上游只是提出。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Certunda: Certified Rounding for Bit-Identical LLM Inference](https://arxiv.org/html/2612.12468v1)

§§3–5、§7–9、App B/D：钉住每个中间舍入点的正确结果而非钉死执行次序；先用硬件模型给误差区间，若仅覆盖一个 BF16 舍入值即可保留快路径，否则用精确/更高精度证据回填。整数 base-2 running max 固化 attention 的 probability rounding；不能把一般 FlashAttention 当已满足。Llama-3.1-8B-Instruct H100/MI300X reference，作者所测 batch/TP/decode bit 一致，RL 只核 20 responses 的跨机 log-probs；整模型仍参考速度、attention 无 fast kernel。2–8% linear 输出重算、1.6–2.2× small-batch 成本是模块口径，不能作整模型上线成本或形式化证明任意设备。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [ResRound: Improving Native NVFP4 Training](https://arxiv.org/html/2612.11732v1)

§§3–5/F2–7、App B/F/G：逐 operand 恢复 BF16 把激活/权重的前向失真分开；动态大偏差 activation 走稀疏 BF16 残差并和主 NVFP4 GEMM 同步累加，AWR 只改少量临时 E2M1 上下取整、不改 native scale/backward graph，受样本 guard、密度/overflow 和构建摊销限制。质量 GPT-2 345M 到 9B tokens、Llama 1.24B 25B tokens，补近 TE-NVFP4/BF16 最终 5% 训练进度的平均验证 loss gap 30.7%/40.0%；100M 才有三 seed 对照。效率另用 8 Blackwell 的 Llama 2 7B/Llama 3.1 8B、完整 step warmup 后 40 steps median，保留 96.6%/96.3% TE-NVFP4 throughput；不可合成“规模大且完全 BF16 质量”的结果。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [OverDrive: Fast and Fresh Serving of Vision-Language Driving Programs](https://arxiv.org/html/2612.13518v1)

§§3–5、§7/F12–16：声明 stage 持久状态和输出依赖，显式分每帧更新历史与按计划发布轨迹；只降低发表频度，不任意扔掉状态更新。离线搜索看开发数据，qualifier 用 held-out 全保真/有容差条件分开；RTX 4090，5 个不同 driving program，CARLA/Bench2Drive、nuScenes、BDD-X、PhysicalAI clips；在所测 age budget 定义下，原系统≤3% 的 freshness coverage 到 49–63%，是 held-output 的时间占比，不是模型识别率或道路安全。定理覆盖声明规则的状态/发布语义，不覆盖启用低比特/缓存后的全部输入；至少 SafeAuto 最快 FP4 路径因偏差淘汰，部署失效/驱动和尾部须另验。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Blaze: Portable ML Compilation From Plain Loops](https://arxiv.org/html/2612.13627v1)

§§2–3、§6/T1–3、§7.1/App G：标量数学循环与 target schedule 分源，pre-fusion 自动微分进共同 tile IR 后落到各 ABI；checkpoint schema、已证明的部分重写、每次编译 SMT/IR 检查、运行时 FP64 shadow 分别对不同错误负责，不是全编译器端到端正确。T2 固定驱动/peer 与 T5–7 各硬件和模型，kernel/完整模型与不同量化不可拼成单总比；有不支持的 kernel/edge target，仓库 release 尚计划中，作者结果非复现。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Three Million Models Are Not Three Million Compilation Problems](https://arxiv.org/html/2612.12042v1)

§§3–5/T7–8：定性区分模型衍生名/权重/尺寸与 execution kernel 类，作者用 18 个 decoder-only family 及 vLLM v0.9 定义 Dense、Dense+MoE、MLA+MoE、Hybrid（Jamba 的 SSM scan）四类；前 3 类由 attention 和 FFN 区分，Hybrid 是额外类别。kernel 变体仍因 prefill/decode、精度和后端分叉。三个实现深挖示例和静态分类不是性能对照、总体覆盖统计或有限类的普遍定理；不能外推未列的新架构或多模态。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [FPGAI: Executable Tensor Contracts for Architecture-Aware FPGA Compilation](https://arxiv.org/html/2612.13340v1)

§§2–5/F1：同一 operator refinement 生成 HLS source 和可执行 tensor contract，生产/消费时序、scratch lifetime 于是可在优化 mapping 后独立验。选定的小矩阵乘与有 fan-out tensor 图通过生成 C++ trace 检查；语义/状态生存期测试和综合的资源/时序口径明确分开，不是任意训练/LLM 图、bitstream 物理时序或 runtime 性能证明。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [TraceAssist: Let Code Measure, Let the LLM Explain](https://arxiv.org/html/2612.12143v1)

§§3–5/T7、§6.2：全 trace 的程序 analyzer 做事实和证据链接，LLM 在受约束的选择和解释面执行；不能从显示诊断中反推“已观测全部事件”。9 程序/56 条 30s 合成 LTTng traces，同作者 benchmark 构造，特意区分 symptom absent 与缺事件而 not visible。相同解释模型另一 agent 能看全 trace 但缺同受限接口，比较端到端设计而非只隔离 analyzer；内容抽样 60/148 present answers、两模型预审+作者裁定，不能作为生产诊断或任意故障的资格认证。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Permission-Aware Answer Caching for the Agentic Web](https://arxiv.org/html/2612.11779v1)

§§2.3–2.4、§3、Prop.2：语义近似只决定复用候选，缓存中的生成答案已混入多个输入，复用前必须按完整 provenance 与消费方当前权限取交集，不通过则回 fresh path。缓存的是按权限版本可失效的判定，不是复用作者 entitlement。模拟用真实协作拓扑和 query traces，但 ACL/来源遗漏注入合成；正确 gate 的零违规属于构造，不是经验安全保证。并发授权/撤销线性化和版本规则只提出未测；源级授权/GPU prefix hit/重验 generation correctness 不等价。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Encode Alone, Compose Together](https://arxiv.org/html/2612.13022v1)

§§3–6、限制/App B/D：独立编码按 private layer depth 控制在哪层重新获得 joint attention；区分必要事实回忆与正确组合，deep independent KV 即便 recall 正确也可推错，观察瓶颈后补测的较长 reasoning budget 未总能补回。Qwen3-4B BF16、batch=1、三 workers，HotpotQA matched bridge/comparison；第二模型只在少数深度复核，CUDA/ROCm 有差异。配对合成算术显示有限 private depth 与全独立在事后推理修复不同；不把非文本通道称隐私，浅层 residual 仍有输入信息，worker 额外计算及流量未证更快。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [LEAF: Beyond Correctness in Multi-Agent Failure Attribution](https://arxiv.org/html/2612.12514v1)

§§3.4–3.6、§4/T1–2、§5.3：正确责任标签不能证明分析依据可靠；将初版/证据审查后的分析对齐，让“最终标签不变但理由被改”也可产生经原案例验证的指导。TraceElephant/Who&When；Trace2Skill 与 LEAF 共训练案例、初始 guide、truth，matched ablation 固定 investigations/reviews；两模型家族，按 trajectory 而非整个 harness holdout，有系统重叠。所报道 joint/exact-step 提升不推出新的错误源估计一般成立。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [LatentShield: Composable Latent Multi-Agent Systems](https://arxiv.org/abs/2612.12681v1)

§§2–3、§5/F4–6、App A/E.2：latent 通信藏掉传统中间文本接口，限定在内部 decision unit，跨单元仍只传 token 文本；在公开决定生成前读 contributor trajectory，经 pooling/冻结 guard 做风险判定。与无 guard 及其他 monitor 对照；阈值固定于 benign validation 的目标误报，三个训练 seed，六个新拓扑测试由四节点 Qwen3-4B source 同阈值转移，其他骨干分别训练。安全与误拒/良性 utility 都要看，不保证任意拓扑、骨干或权限，边界模型检测不是 sandbox。只保留防御性内容。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Tool-Prune: Calibrated Schema Pruning and Confidence-Gated Routing](https://arxiv.org/html/2612.12523v1)

§4、§5.1–5.3/T1–4、§6：先筛 shortlist 能省 schemas，不代表每轮改 schema 省钱；stateful Claude Code 2.1.325（真实 harness、stub MCP）测试分别覆盖 60 工具/79 queries 与 443 工具/100 queries，在 1,610 sessions 中 upfront per-query 破坏 provider prefix cache，deferred shortlist 在 443 工具条件降低每 task cost。direct dispatch 只判 tool name，不能把不生成参数的 latency 与完整 tool call 等价；不据此改 provider API 合同。原 [v0.4.0 发布](https://github.com/hemanth/tool-prune/releases/tag/v0.4.0) 已于 10-31 22:36:46 UTC 发布 offline engine/旧 BFCL，绝不重归本窗；本次只收原 release 未给出的 live harness/缓存对照。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [A Write-Path Reconciliation Leak in Shared Agent Memory](https://arxiv.org/abs/2612.12108v1)

§§6–7、T1 防御结果：保护终端读不等于维护 service 生成的新记录已授权；持久化派生记录应继承所消费输入中最严格权限，安全基线是把维护读取/写入都锁进当前受权范围。作者所测共享池刻意 **不启用原生 per-user id**、自己加读 gate，不是 Mem0 默认个人隔离失效；受限模拟与真实库确认分开，T1 对照 owner-scoped maintenance vs prompt-only，前者保有本人变更记录，后者依模型服从且改变效用；撤销后重新授权未验证。仅保留证据边界及防御设计，不提供触发、样例、数据或复现流程。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Biolab at TREC 2026 RAG Track](https://arxiv.org/pdf/2612.12984v1)

PDF §§4.2、5.1–5.3/F2：固定 retrieval/reranking 的 2×2 generator × evidence 提供识别力；Gemma 4 31B 提取 claims 共用，119 narratives 双向 judge，用 narrative bootstrap 而非按 238 battles 独立，强 generator 在 docs 上仍胜弱模型 on claims（116–0–3）。输出长度、提取能读的文档深度、同家族 judge 仍混杂，所以不能断言普遍 scaling 或精确归因于去噪；官方 25 人工 nugget 样例与此受控实验口径不同。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Noesis: Enterprise Knowledge Retrieval Without Confabulation](https://arxiv.org/html/2612.13449v1)

§8.5/T7 与 §8.7/T9：同 KB/router/model 的 flat retrieval 对照支持结构化中间证据对小模型的局部补偿，GPT-4o 同协议下 bridge 优势近零/略负；另有公开 FinanceBench/论文 87 题同 4B 的 held-out A/B，人判 C+P 和严格正确不能互换，两次 run、bare 一次，问集偏单值提取。私有部署 cert 不能外推；此稿无实现新增、跨论文 baseline 与“任何模型无虚构”不采用。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Lazy-Pulling Cache v3](https://arxiv.org/html/2611.11739v3)

摘要、§§II/V/VI/VIII 明确用有界的失败实测替换 v2 的平台“不可能”强命题；固定哨兵全绿却不代表已延迟读取的远端范围可读，当前 CRI/ImageFsInfo 看不到 snapshotter cache 填满也不代表所有 probe/GC 方案都失败。v3 §V-F 加共用分区：索引无漏记原则上不计邻居字节，丢消息时以实际 fs 压力兜底，rescan 冷却带来过度回收/利用率损失；§V-G 的 Safetensors 真实权重，Campaign X 事先定义的空分区 precondition 没通过（upstream 13/17）；较大分区 17/17 是变更前提、已看 X 后定的 Campaign XI，不是独立确认原设定。两台 AWS i4i.2xlarge、K8s/containerd/stargz 单实验，cache tree 限额与物理 partition peak 仍不同。`PLATFORM-KSERVE` Ch61 已区分 cache persist/caller read、advisory index/fs pressure 支持边界并排除普遍不可能性，本次仅报告新对照。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [EdgePace v2](https://arxiv.org/html/2610.37307v2)

§4.1/4.3–4.5/F7–10 与 App E 增同 Llama-3.1-8B 目标的 Sereno reconstruction、其他 class scheduler 替换和 output freshness；对比需各自用 unmanaged AR 与 uncontrolled spec（draft 是 Llama-3.2-1B），不能混合归因。Thor robotics 至少有反向取舍，额外吞吐损失也依前台 workload、SoC 与 deadline，不作普适支配。Ch56 已有边界时间/transport state 与 PMU 新鲜度逻辑；本版本仅报告新增对照、不搬旧核心或引用成 Sereno 原机器复现。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [DynamICCL v2](https://arxiv.org/html/2611.10984v2)

§4.3/F7、§5.1.1–5.1.2/F11–13/T2 新实质对照：把冷启动 AutoCCL 尚在 search 的窗与事先调参完成、随后持续 80% 注入分开。后者三轮、每轮 38 paired iterations，对 Chameleon P100、2 GB AllReduce，DynamICCL 报低于 NCCL 35% 和 AutoCCL 30% 的 latency；不是 114 轮独立重复或实际训练 time-to-quality。短 spike 单次演示没有误换配置，不抵消 held-out 19.3% spike 误分类；暂停调参有控制动作成本。与旧定态/冷启动证据不混用。`TRAIN-DISTRIBUTED-TRAINING` Ch36，仅报告新增反证/对照。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Cnuas v2](https://arxiv.org/html/2609.15889v2)

§§3.2.1、7.2/T4、8/软件可用性：新增公开 artifact、vfio-user 后端和独立两 guest network/RDMA 功能 smoke check。全矩阵 host 本轮未跑两节点 RDMA，记录则为 skipped；两 guest 的 basic transfer 只证接口接通，不是 concurrent 16-blade、集体通信性能、规模或物理机等价。`PLATFORM-EVALUATION-SYSTEM` Ch66，仅报告。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [Query-Encoder Updates for a Fixed Image Index v2](https://arxiv.org/html/2612.08575v2)

V-B/D/E、附录 S-I/II/IV：固定 embeddings 不保证浅排名回归安全；v1 已有 centering 干扰、rank depth、positive-preserving pooling（v1 Cor.3.2）与 source-only LoRA sizing，不重算。v2 增 154 配对/103 Fashion200K queries 的两名不知道处理条件的评审者进行 relevance 判定，分歧另交复核，权重 κ=.181 是有限一致性，split exact-ID vs human relevance；增加 index backend 现象的核查，不能把 HNSW/IVF-PQ cheap proxy 或仅有一侧的 bound 当非回归验收。原试验四模型和四 catalog，三训练种子，持定 gallery，数据点到 542,246 图。`AGENT-RAG` Ch76，仅报告评测边界。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [HetRL v3](https://arxiv.org/html/2512.12476v3)

§4.2.4/§5.6.3/F14–15、App A 具体给 mixed-vendor weight handoff 和训练 PP 的分项 transport controls：Ray/Gloo 与优化到 pinned memory/RDMA 等不同层级，不能用最弱 Ray 与最强 DMA 的比宣称全来自调度；H100–Trainium2、Qwen3 4/8/14B、BF16 PP microbatch 16×2048 单方向 activation/gradient 成本分别测。设备/网络只 AWS EFA 两组合，host initiates；无在线重排或任意 vendor 数据面。`TRAIN-RLHF` Ch31，仅报告新增验证。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [HeteroVDiff v2](https://arxiv.org/html/2610.16244v2)

§§3–5/T1–3：新增单专家 Neodragon，对照旧双专家 DCM-Wan2.1；两个设备按受限 NPU 布局共享 INT8 存储，按相对速度在 DiT block 边界交接，跨请求流水不等于把同算子并行。Galaxy S25/Snapdragon 8 Elite、49 帧 DCM 832×480/Neodragon 512×320、统一 INT8 和作者 kernels，饱和对 NPU-only 为 1.20×/1.21×，与 v1 不同版本配置不可纵向直接比较。VBench 的 paired bootstrap CI 包含 0 只证未检出质量差，不能判等价；饱和同一实验的每视频能耗增加（Neodragon 约 2%，DCM-Wan2.1 约 44%），不把吞吐改善当能效改善；handoff/低负载不足另验。`INFER-SCHEDULING` Ch56，仅报告负载边界。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [LLM-based Embeddings v3](https://arxiv.org/html/2602.01572v3)

§6.1–6.2/T2 把 prompt effect 与输出投影效应拆开，在相同 prompt/backbone 的四对中投影有正宏均值，Qwen3 的分类/重排子集仍可能退步；作者 14 个 selected MTEB tasks、Llama-2/Qwen3，不能支持 v2 宽泛 superiority 对所有嵌入任务。仅一趟前向并不能推相同成本，App J 固定 H20/SciDocsRR batch 1 同时量编码/显存，不能外推海量检索。`MODEL-EMBEDDING` Ch12，仅报告修订后有界证据。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [PrivacyGuard v2](https://arxiv.org/abs/2610.16778v2)

§§2.2、5.1.1、5.3.3/App B：受信本地解析、多轮风险 v1 已有；v2 T8(b) / App B.2 按同一会话目标集合去重独立单上传，再与五轮共同观察配对，鉴别聚合效应与重复计数；区分同 renderer 的多轮结果和不同厂家配置。固定 protocol-conforming planner/有限读者和 Android 场景，不能声称覆盖主动探测、设备失陷或真实生产权限。只采用防御性的本地解析与不必要元数据最小化，`PLATFORM-SECURITY` Ch72，仅报告。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

### [TAMAS v2](https://arxiv.org/abs/2511.05269v2)

v2 的 §5.3、§6/App D.4 新增不同 topology 的 defense 反侧，自助法不确定性口径在 v1 已有；保部署路由/跨 Agent evidence visibility 会改变 guard 的稳健性，不能把有限模型/编排/固定判别器的值作安全保证，也不把该 benchmark 当攻击能力通用排名。只报告防御证据限度，不收策略、样本、操作或 artifact 细节。`PLATFORM-SECURITY` Ch72，仅报告。 [精确版本选择与覆盖](../_sources/daily-20261210/ARXIV_SYSTEMS.md)。

## 5. 缺口与下一步

以下为本窗明确隔离的外部终态保留项，不用于正面证据、Books 或无遗漏断言。各条注明定点重开条件；当前没有剩余可执行的当窗待办。

- 腾讯混元延续[既有暂停](../_sources/daily-20261204/DISCOVERY.md)，未查询官方站、仓库或替代入口；解除暂停后仅恢复 12 月 9 日 Research「全部」列表及相关原件。Google、FAIR、Qwen 与小米可读分片不能还原连续日级研究目录；须带日期的官方条目或可夹窗的发布目录。Qwen 具名页面 qwen3.5.9 的可读原文仍缺，不能按 URL 片段认定模型身份或日期。各源具体覆盖与失败见 §2。
- [When the Loop Closes](https://arxiv.org/abs/2612.11854v1)：作者 arXiv v1 方法显示单轮目标无法看到跨轮工具失败，但 [SLM-Agents 作者会议同名条目](https://slmw2026.github.io/accepted-papers/)已链接 camera-ready，目录标 11-23 更新。具名 [OpenReview 原件](https://openreview.net/forum?id=txu99R4QRd)、PDF 和官方 API 均无可读公开字段；先不认定 12-09 是首公开或实质版差，也不用于本窗 Books。取得 OpenReview 的公开时间及精确正文（或同版作者公告）后，仅恢复此材料。
- 真实归属在前窗或更早：[Nano Banana 3 DeepMind 作者稿](https://deepmind.google/blog/nano-banana-3-brings-precise-creative-control-to-your-images/)同族先由 RSS 12-08 14:20:38Z 公布（北京 12-08），不是 Google 的 17:00Z 转发；[RSI-Exam 1.0 作者发布](https://rsi-exam.ai/blog-rsi-exam-1.0.html)已在 12-07 公布同一 1.0 方法与结果，晚一期 arXiv 不再评分。它们只作真实归属日的定点线索，不重跑其他日或把原候选改日期。
- 两处旧报告只修当前查实的依赖：[1 月 27 日](../../01/27/README.md)补充候选撤回后移除采用链，无 Books 改动；[12 月 9 日](../09/README.md)对 `2612.10224v2` 的原件不可得已经解除，纸面只改摘要措辞，仍不采用未见的 seeds/CASCADE 重算，保持原候选日期及受限结论。模型和系统附件留原始依据。

## 6. 复核

复核者：`/root/d10_reader`（独立非作者）

结论：通过

逐项核对 98 个家族的当前证据与处置（模型及多模态 52、系统 34、机构 12）；核对 12 个分类止点和 86 个 arXiv 精确 GUID、事件类型及版本。单独复查较早正文、撤回、有实质变化的修订及防御性问题。实际写后顺读 Ch21／22／39／45／49／70／78／82 及相关段落，核 1 月 27 日的撤回去除和 12 月 9 日的原件恢复两笔依赖；保留全部既有不相关改动。纠正过接近摘要的代理结论、部分未匹配的实验对照、报告首发和版本边界。

普通排除分层抽检：推荐信息流 OPERA、EEG 增强、表格 warmup、纵向临床／表格模型、单语料探针、PETSc 稀疏算子、LSQR 数值方案、Google 同稿分发、Meta 同模型上线标签。较早的 RSI-Exam 和日期受阻的 SLM-Agents 同题另核。未声称人工重读宽清单或所有附件，也没有复现实验、安全测试、或解除暂停来源。自动运行未另做跨模型复核。

机器校验：本日报及两处被更正的旧日报 V3 通过，42 项窗口测试通过；Markdown、本地引用与锚点、Git 空白检查通过。校验只证明结构可判定的一致性，不替代以上语义复核。
