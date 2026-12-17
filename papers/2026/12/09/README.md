# Daily Research — 2026-12-09

**规范：** V3
**窗口：** 2026-12-08 ～ 2026-12-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T09:34:05+08:00

## 1. 结论

12 月 8 日（北京时间）的约定来源去重后，保留 99 个材料家族：39 项标准审阅，60 项深入审阅，其中 23 项是本窗新证据、同家族修订或纠错，不重复评分。7 项写入 7 章，4 项已有覆盖，88 项仅报告。最值得保留的三个设计差额：硬件位置可以变，但要逐位重放就不能改变逻辑算术；首轮准入拒绝和已经退化的会话恢复应由不同控制处理；SQL 执行碰巧正确不等检索交付了充分证据。另关闭一项历史日报的撤回争议，未删有效书稿；没有把来源缺口写作零命中。

## 2. 来源覆盖

机构列表、逐项出处和邻窗止点见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)；其中初审意见以本报告 §3–5 的最终判断为准。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [Research Index](https://openai.com/research/index/) 上沿 11-24→11-20；[官方 RSS](https://openai.com/news/rss.xml) 读到 12-03，最近三项 12-08T18:00/08:00/05:00Z；[API changelog](https://developers.openai.com/api/docs/changelog) 12-06→12-04；[Codex Releases](https://github.com/openai/codex/releases) 补核相邻发行，12-09T01:08Z 向下越过前窗已知 `0.176.0-alpha.35`。 | 已检查 | RSS `18:00Z` 是北京 12-09；窗内两项客户或合作公告未过贡献筛选。`0.176.0-alpha.36–42` 窗内交付仅通用发行正文，不当稳定版、不外推各 alpha 改了何种机制。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 12-08→12-07→12-04，[News](https://www.anthropic.com/news) 与 [Engineering](https://www.anthropic.com/engineering) 可见近卡；[Apps changelog](https://claude.com/changelog) 12-08→12-07→12-04，配 [官方 RSS](https://claude.com/changelog/rss.xml) 至 12-02；[Platform notes](https://platform.claude.com/docs/en/release-notes/overview) 12-08→12-04；[Claude Code Releases API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=12) `2.1.340` 12-08T22:05:51Z→`2.1.337` 12-04T19:25:32Z。 | 已检查 | RSS 与网页的最新覆盖不同，网页日级项另核精确原件；`2.1.339` 落北京 12-08，`2.1.340` 落 12-09；12-07 社科工作论文是前窗已处理事件，12-08 矮行星项目属暂缓范围。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[News](https://deepmind.google/blog/)、[Publications](https://deepmind.google/research/publications/) 可见卡，[Google Research December](https://research.google/blog/2026/12/) 窗口卡 12-08→12-04→12-03；[Google Pubs](https://research.google/pubs/) 核年级条目和具名权威日期，[Gemini API changelog](https://aistudio.google.com/docs/changelog#12-08-2026) 检 12-08 节至 12-04 附近，定点核 Nano Banana 3 官方 Blog。 | 受阻 | Google Pubs/DeepMind 列表不构成连续的日级论文编年；需要目标日带可靠发布日期的官方列表或具名作者原件。Nano Banana 3 官网发布 `2026-12-08T17:00:00+00:00` 属北京 12-09；同日 API 的日级标签不用于宣称已有当窗更早服务。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/) 前 9/20 标题 12-08 Ember 1.1→11-09 Ember→11-06；[FAIR Research](https://ai.meta.com/research/) 与 [Publications](https://ai.meta.com/research/publications/) 只取前者研发页面与可读具名证据，后者返回内容不可用；核 Meta 官方文、方法、开发者页及两个 OpenRouter 具名交付 ID。 | 受阻 | 已确认 12-08 具名登记，厂商研究原文的实际首发时点不能从默认午夜、开发者标注日或社会公告反证出来。FAIR 单日覆盖需要可读带日级时间的列表或具体作者原件。 |
| SRC-QWEN | [旧站](https://qwenlm.github.io/) 指到 [Research](https://qwen.ai/research)，后者可读抽取为 0 行；[Cloud model releases](https://docs.qwencloud.com/changelog/models) 12-08→12-07，核模型/区域条目；[Qwen Code API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=12) 与具体 tag 核至前日已处理 `v0.29.5-nightly.20261206.ca374af9`。 | 受阻 | 工程发行不补全动态模型研究目录。`v0.29.6` 落窗，`v0.29.6-nightly.20261207.38f7c8bf` 亦落窗但晚于稳定版且重合；`v0.29.7`、SDK `v0.1.48` 及 12-08 nightly 均实际落北京时间 12-09。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[Research & News](https://www.deepseek.com/en/news/) 新闻上沿 09-10、论文 06-24→02-25；[API updates](https://api-docs.deepseek.com/updates/) 11-13→10-17；[Harness Releases API](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=12) 页首 alpha.4 12-05T14:16:33Z → alpha.3 11-28T12:36:49Z。 | 已检查 | 可见原始目录没有本窗模型/技术事件；不把首页轮播或近期抓取时间改作日期。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 顶部平台变更索引、[Kimi Research](https://www.kimi.com/en/blog/) 10-24→07-16、[MoonshotAI](https://github.com/MoonshotAI) 及 [Kimi Code Releases API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=12)；最新两条 desktop 1.7.0 canary 的 `published_at` 为窗内，向下至前窗 2.9.1 / 1.6.1。 | 已检查 | 两个 GitHub 工件各核固定提交；CDN 必须另行发布，不能以 canary 的 branch 名或构建串猜开通日期。 |
| SRC-TENCENT-HUNYUAN | 按[既有暂停](../_sources/daily-20261204/DISCOVERY.md)未查官网、仓库、外部替代路径。 | 受阻 | 不记为零；解除后才定点恢复该日官方 Research「全部」及具名原件。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research) 11-22 GLM-5.4→08-26；[模型发行](https://docs.z.ai/release-notes/new-released) 08-26 上沿；[ZCode Releases API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=12) 五条 11-23→09-24。 | 已检查 | 可见编年未见当日机制发布，不把第三方部署或站点更新当重发。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文列表](https://seed.bytedance.com/en/public_papers)，以 [官网 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true) 核 `publish_year=2026,page_token=0,count=20,order_desc=true`，实测 `x-tt-locale` US/CN、`article_type=1` 论文和 `2` Blog：US 论文 19/139，11-14→09-28；US/CN 技术博客首批 15/22、13/27，均从 11-30 起；停止游标均 `20`。[VeOmni Releases API](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=10) 11-26 起。 | 已检查 | 页首已经早于本窗，未翻历史；CN 论文同 API 返回 total 139 但没有 `sub_article_list`，不拿该空响应作中文完整性旁证。 |
| SRC-BAIDU-ERNIE | [中文站](https://ernie.baidu.com/blog/zh/) → [ERNIE Research](https://ernie.baidu.com/research/) 11-11 Flash Preview→11-09 ERNIE Evolve→11-05 Flash Base；[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 官方只有 2025-06-30 版本。 | 已检查 | 旧稿及托管端点不是窗内事件。 |
| SRC-XIAOMI-MIMO | [官网 Paper/Blog](https://mimo.xiaomi.com/) 看可见模型和研究卡，链接多只给年份/无发布日期；[MiMo-Code Releases API](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=12) 11-27→09-23。 | 受阻 | 无法用可见模型列表和 repo 活动替代本窗研究归档；重开材料为具名官方文章/技术报告的日期记录，或可读日级研究快照。普通开放 PR 不是具名发行证据。 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog) 和 [中文注册入口](https://www.minimaxi.com/blog)（重定向至 minimax.cn）读到 `12-07 MFlashKV → 12-05 Finance Last Exam → 12-04 M4/Forge`；[MiniMax Code Research](https://agent.minimax.io/docs/techblog) 可见 11-05→10-29；[miniMax-code Releases API](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=10) 12-07→10-31、[通用 CLI Releases API](https://api.github.com/repos/MiniMax-AI/cli/releases?per_page=12) 12-04 起。 | 已检查 | 0.8.5 的 GitHub 包归本窗，但 npm 同版本原首发已在前日受理；MFlashKV 原发布前窗、GitHub 元数据更新时间不是新发。 |
| SRC-ARXIV | Tuesday, 8 December 官方 New/Cross/Replacement 与[公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)；按主题读完整题摘后定点核精确原件，入口和止点见[模型切片](../_sources/daily-20261209/ARXIV_MODELS.md)及[系统切片](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。 | 已检查 | 宽列表仅查漏；跨类与版本分账，不使用 Catchup；个别更早同题和作者原件缺口在 §5 隔离。 |
| SRC-OPENREVIEW | [NeurIPS 正式出版入口](https://proceedings.neurips.cc/)和 [12-08 日程](https://neurips.cc/Conferences/2026/Dates)，定点与作者技术原件去重。 | 受阻 | venue API 403；2026 proceedings 仍未见可读当年卷；会期/奖项不是正文首次公开。 |

本日不扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Code v2.1.339](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) | 2026-12-08 | 客户端安全回退把后端检查失效与人工决定分开；迁移公告不能签发未知环境；2+2+2=6 | 深入完成 | 仅报告：是发行与迁移合同，不证明安全机制或端到端验收。 |
| [Claude Centralized Management GA](https://platform.claude.com/docs/en/release-notes/overview#december-8-2026) | 2026-12-08 | 中心管理 key 只能在纳管组织及所授 scope 内跨组织；2+2+2=6 | 深入完成 | 仅报告：是凭证兼容边界，不代替通用管理域与数据平面隔离。 |
| [Anthropic cryptanalysis safeguards and Usage Policy](https://claude.com/changelog/cyber-safeguards-cryptanalysis) | 2026-12-08 | 某些模型的安全使用政策实际启用，受限场景转防御并保误拦边界；2+2+1=5 | 深入完成 | 仅报告：厂商政策的适用条件与证据边界，不是实际效果或分类器白盒结论。 |
| [Claude Tag repository read-only grant](https://claude.com/changelog/claude-tag-read-only-github-access) | 2026-12-08 | 只读仓库权限与接受另一个授予的写权限必须分账；2+2+2=6 | 深入完成 | 仅报告：具体产品最小权限边界，不推平台无泄露或其他 grant 的权限并集。 |
| [Claude Workload Authorization Grant beta](https://claude.com/resources/articles/workload-authorization-grant) | 2026-12-08 | 在没有用户委托时把短期 workload 身份断言和资源端签发分开；2+2+2=6 | 深入完成 | 整合：`AGENT-MCP` [Ch83 身份与授权分责](../../../../books/part-07-agent/83-mcp.md#gateway-必须显式区分用户与服务身份)。 |
| [Qwen Code v0.29.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.6) | 2026-12-08 | 在途交换也须核 owner 是否还有效，不等待旧响应耗掉整段 TTL；2+2+2=6 | 深入完成 | 仅报告：专用实现对 Ch81 现有 owner/lease 边界的发行证据。 |
| [Kimi Code Desktop 1.7.0-canary 08327d6](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261208135902-08327d6) | 2026-12-08 | 导入冷会话调整原对象的可见性不必唤醒或复制执行；2+2+2=6 | 标准完成 | 仅报告：这版查询模型与导入行为，不改长期持久态的所有权。 |
| [Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache](https://arxiv.org/html/2612.08134v1) | 2026-12-08 | 把图像边界的 K/V、递推状态和卷积缓冲分成三种独立载荷；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [对应章节正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取)。 |
| [Causally De-duplicated On-Policy Distillation](https://arxiv.org/html/2612.08461v1) | 2026-12-08 | 学生轨迹的局部纠错位置与真正接收训练标签的状态分责；3+2+3=8 | 深入完成 | 整合：`TRAIN-RLHF` [对应章节正文](../../../../books/part-04-training-system/31-rlhf.md#distillation-credit-horizon-要与-sequence-reward-对齐)。 |
| [How Much of Post-Training Is an Input?](https://arxiv.org/html/2612.08718v1) | 2026-12-08 | 日志分布帐与任务分数分开，不用某个 prompt 提分宣布等价替代 DPO；2+2+3=7 | 深入完成 | 仅报告：不证明文本普遍不能替代后训练，也不等恢复总体能力。 |
| [Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention](https://arxiv.org/html/2612.08728v1) | 2026-12-08 | 把 gate 粒度从通道改成能按 GEMM tile 分摊的组，避免将可用衰减范围和指数算术绑定在一起；3+2+2=7 | 深入完成 | 仅报告：Ch22 已分开门控粒度、状态成本与离散窗口；这次组粒度只保匹配 checkpoint/指定参考 kernel 对照，不将实现收益归给全部架构。 |
| [Waypoint-2: A Separable Causal Video World Model for Real-Time Streaming on Consumer Devices](https://arxiv.org/html/2612.08135v1) | 2026-12-08 | 一帧固定的历史条件只编码一次，把每次去噪的计算交给小帧内解码器；3+2+2=7 | 深入完成 | 仅报告：Ch24 已分开稳定历史与帧内多步去噪，Ch25 的世界状态合同不因这个特定两段实现改写。 |
| [Sufficient Before Necessary: Redundant Visual Pathways in Vision-Language Models](https://arxiv.org/html/2612.08358v1) | 2026-12-08 | 单条视觉线路既可能早已充分，又因另一路代偿而在消融中不必要；2+2+2=6 | 标准完成 | 仅报告：因变量是单答案 token 排名、任务限物体识别，提示也影响效应；不要把充分性当所有视觉输出都需要同一层。 |
| [The Relational Geometry of Attention](https://arxiv.org/html/2612.08331v1) | 2026-12-08 | SVD 模态按强度排列不暴露交换 token 后的相对方向，对称与反对称可分解；2+2+2=6 | 标准完成 | 仅报告：v1 §§3–4 对 QK 矩阵作共享线投影及有向平面分解，交换 token 分别保持、翻转分数；视觉关系对照分开绝对重建和语义归因，局部编辑不能推出一般注意力因果或 Transformer 使用唯一电路。 |
| [Learning What to Look At: Visual-Advantage On-Policy Distillation for MLLMs](https://arxiv.org/html/2612.08163v1) | 2026-12-08 | 同教师的可见和受损视图先分离语言先验，再加强视觉依赖 token 的蒸馏权；2+2+2=6 | 标准完成 | 仅报告：多个细粒度感知任务作者证据不证明所有任务上用图或对齐到真实因果。 |
| [SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization](https://arxiv.org/html/2612.08480v1) | 2026-12-08 | 异步 rollout 下，权重的归一化和减基线必须用同一非负测度才保平移抵消；3+2+3=8 | 深入完成 | 仅报告：密集/MoE 异步试验依赖 metadata，路由差异和全局 staleness 未被一个公式消除。 |
| [Fine-Tuned or Just Prompted? Pitfalls in Evaluating Reasoning Compression for Small Language Models](https://arxiv.org/html/2612.09347v1) | 2026-12-08 | 短推理微调必须对齐未微调短提示基线，同时控制 grader 和解码种子；2+2+3=7 | 深入完成 | 仅报告：严格 grader 会偏拒绝某模型、共享种子造成聚集、composite grader/追加种子改变效应量；不推出微调无价值。 |
| [An Outdated Tokenizer Setting Overstates RMU Unlearning on Tiny Aya](https://arxiv.org/html/2612.10024v1) | 2026-12-08 | 防御验收把 tokenizer、模板和实际交付工件一起绑定，旧配置的评估分不能代签新版本；2+2+3=7 | 深入完成 | 仅报告：只采用版本绑定、配对回归和部署证据边界；不记录导致护栏失效的配置、短训恢复方案或生物材料，不称模型已安全。 |
| [Style, Not Capability: Question-Type Invariance Reveals What Distillation Transfers](https://arxiv.org/html/2612.10488v1) | 2026-12-08 | 用去格式反事实、事实名单和思考模式对照，将答案风格与能力增量分开；3+2+2=7 | 深入完成 | 仅报告：不把格式消融视为推理能力零变化。 |
| [Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention](https://arxiv.org/html/2612.09983v1) | 2026-12-08 | 保留粗块而非删块还不够；均值摘要漏算指数质量，需要协方差修正和可精确保留的罕见项；3+2+2=7 | 深入完成 | 仅报告：与前一日 LoD 同设计压力，非同论文或直接代际。 |
| [Tessera: Composing Structured Sparse Attention with Calibrated Coverage for Long-Context Prefilling](https://arxiv.org/html/2612.10092v1) | 2026-12-08 | 预填充按 head/片段组合多种结构掩码，校准选择停点而不按同一个稀疏率承诺质量；3+2+2=7 | 深入完成 | 仅报告：v1 §3–4 / 表1：共享 probe 估候选 primitive 的并集质量，以预算化 coverage 决定选择、共用 kernel；保留 mass 的风险界限以样本和假设为条件，任务正确性、任意分布漂移和端到端延迟无同一保证。 |
| [GALA: Global Amortized Latent Attention for KV Cache Compression](https://arxiv.org/html/2612.10105v1) | 2026-12-08 | 共享第一访问 base 再为每次绕回保残差，不能拿访问间相似性直接授权共用同一 KV；2+2+3=7 | 深入完成 | 仅报告：量化 KV payload 不是峰值 HBM/所有消费者性能，仍需精度和重建预算。 |
| [Same Noise, Different Step: Coupled Counterfactual Probes for Choosing Where Language Models Branch](https://arxiv.org/html/2612.10605v1) | 2026-12-08 | 候选分叉优先级用同噪声成对续写估计，小步探针只作完整续写的控制变量；3+2+2=7 | 深入完成 | 仅报告：与 CD-OPD 的训练信用共享原理，不是同方法或所有搜索的无偏保证。 |
| [Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR](https://arxiv.org/html/2612.11646v1) | 2026-12-08 | 可解析的失败输出中只在特定负优势组重分信用，格式错或成功仍保原语义；2+2+2=6 | 标准完成 | 仅报告：v1 §§3–5：冻结 reread 标注器、中心化权重保平均尺度，持出设计分离 variance 与单纯 content focus；tagger 不真是因果裁决，格式失败、同奖励组、领域漂移保均匀规则。 |
| [Δ-Plan: World-Model Planning Before the Next Frame via Differential Solution Tracking](https://arxiv.org/html/2612.08946v1) | 2026-12-08 | 把依赖新观测的反馈步骤缩短到应用预先算的局部敏感度；2+2+2=6 | 标准完成 | 仅报告：九模拟任务不等实机安全。 |
| [A Scaling Law for Injected Knowledge over Occurrence Frequency, Model Size, and Token Budget](https://arxiv.org/html/2612.10204v1) | 2026-12-08 | 重复次数和模型容量、训练 token 共同决定估计的知识获得门槛；2+2+3=7 | 深入完成 | 仅报告：只针对该 Qwen3 式预训练和四选一代理，不把参数比率当知识真值或可直接移植配方。 |
| [Depth Hybrid Attention](https://arxiv.org/html/2612.09634v1) | 2026-12-08 | 跨层混合先区分当前 layer mixer 的状态几何，不能默认所有深度共享同一 bank；2+2+2=6 | 标准完成 | 仅报告：依据是作者模型、八基准与受限 needle，对运行内存与部署吞吐无普遍保证。 |
| [BRAID: Band-Gate Routed Attention with Interleaved Detail for Affordable Video Diffusion Transformers](https://arxiv.org/html/2612.08121v1) | 2026-12-08 | 视频扩散将局部精确块与全局低成本频带补偿分责，平均块限额可按采样进度重配；2+2+2=6 | 标准完成 | 仅报告：只能支持有限 latent 尺寸和推理配置上的质量／成本折衷，不将 FLOPs 当端到端速度。 |
| [Training-Free Correlation-Aware Parallel Decoding for Diffusion Language Models](https://arxiv.org/html/2612.08309v1) | 2026-12-08 | 在一次前向得到的置信和位置间依赖信号共同选本轮交付集合；2+2+2=6 | 标准完成 | 仅报告：测试不是精确 joint sampling；贪心选择较少高耦合位置也不自动解决条件陈旧，不能替代前一日报的两本误差账。 |
| [Prediction Under Imperfect Compression: A Theory of Approximate MDL](https://arxiv.org/html/2606.04834v2) | 2026-12-08 | 重要修订：在 v1 可有限累积误差的定性边界上，给出误差上界对优化松弛和正则的依赖；不重复评分。 | 深入完成 | 仅报告：不是一般 SGD 或 LLM 泛化定律，不把它改成无代价的模型压缩。 |
| [When Is Enough Enough in Self-Evolving LLM Systems?](https://arxiv.org/html/2610.04756v2) | 2026-12-08 | 重要修订：加入实际耐心基线、复跑和噪声界定，区分警报时刻和交付哪个旧版本；不重复评分。 | 深入完成 | 仅报告：早停不必找到全局最优，有一组更晚版本更好且消耗更高；相同轨迹复放不能证明改反馈后仍到同一状态。 |
| [Written Instructions Versus Searched Prompts: Comparisons Around a Longevity-Tuned Language Model](https://arxiv.org/html/2610.05533v5) | 2026-12-08 | 重要修订：固定简短人工指令和搜索起点后，分别核语义准确与格式验收，避免把可解析性当搜索收益；不重复评分。 | 深入完成 | 仅报告：只取评估和成本设计，不纳入领域科学判断。 |
| [Divergent large language model predictions from convergent representations in ambiguous word pairs](https://arxiv.org/html/2608.01816v2) | 2026-12-08 | 重要修订：修正逐层消融的统计与描述，几何分离和输出消歧仍不可用同一读数；不重复评分。 | 深入完成 | 仅报告：未找到进入 Books 的旧统计，不在书稿复制。 |
| [BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization](https://arxiv.org/html/2611.38614v2) | 2026-12-08 | 重要修订：增加同 checkpoint 按量化配置改变的对照，划分写回数值差额与交付后的回归；不重复评分。 | 深入完成 | 仅报告：只保审核和数值机理，不给用于恢复或绕过防护的设置。 |
| [Let's Measure Information Step-by-Step: AI-Based Evaluation Beyond Vibes](https://arxiv.org/html/2508.05469v5) | 2026-12-08 | 重要修订：修正 Theorem 3.3 的有限样本证明，并未把无金标互评变成正确性证明；不重复评分。 | 深入完成 | 仅报告：已接收与更正证明不意味着相关 judge 对真实结果独立，有限样本的信息机制也不直接支撑实服务上线保证。 |
| [Explaining Grokking and Information Bottleneck through Neural Collapse Emergence](https://arxiv.org/html/2509.20829v3) | 2026-12-08 | 重要修订：修正类内经验方差如何推到人口方差的证明，拟合几何不自动等实测泛化；不重复评分。 | 深入完成 | 仅报告：未找到书稿已采用的旧定理数据。 |
| [SamePath: Full-Stack Deterministic LLM Inference Across GPU Generations and Vendors](https://arxiv.org/html/2612.11575v1) | 2026-12-08 | 按逻辑算术计划而非设备摆放定义逐位重放；3+3+3=9 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [章节论证](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先声明数值参考合法输出与可重放要求)。 |
| [SALT: Fail-Fast Session Admission for Prefix-Cached LLM Serving under Overload](https://arxiv.org/html/2612.11196v1) | 2026-12-08 | 新会话首轮无法准入尽早拒绝，已接受续轮按生命周期承诺；2+2+3=7 | 深入完成 | 整合：`INFER-SCHEDULING` [章节论证](../../../../books/part-05-inference-system/56-inference-scheduling.md#session-admission-是驻留时间上的容量承诺)。 |
| [SandWeaver: A Workload-aware Sandbox Service for Post-training Coding Agents](https://arxiv.org/html/2612.11230v1) | 2026-12-08 | 把 rollout 在线依赖的交互和可延后的终局沙箱验证分开排程；2+2+3=7 | 深入完成 | 仅报告：可用 rollout 要拿到有效 reward，不等任务回答正确。保作者沙箱对照，不从局部资源曲线改变异步 RL 合同。 |
| [MGraph: A Multi-Level Graph-Based System for Observing, Diagnosing, and Simulating Large-Scale LLM Training](https://arxiv.org/html/2612.11421v1) | 2026-12-08 | 统一静态训练图和动态 kernel 时间片，通过实际身份解释阻塞源而非观测慢点；2+2+3=7 | 深入完成 | 仅报告：预测方向不是所有 rank 执行事实或训练 SLO。 |
| [Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](https://arxiv.org/html/2612.11567v1) | 2026-12-08 | 搜索的候选不能更改自身判定基准或利用错误 incumbent 作晋级门；3+2+3=8 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [章节论证](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)。 |
| [Unison: Byzantine Fault Tolerant LLM Inference on Heterogeneous GPUs](https://arxiv.org/html/2612.08359v1) | 2026-12-08 | 执行身份和签证分责，可信参考不要求每个节点实现相同；2+2+2=6 | 标准完成 | 仅报告：签证不等正确答案/真实授权，依赖的硬件成本不进现有机制正文。 |
| [TeleServe: Serving Interactive Action-Conditioned World Models for Fast Visual Responses](https://arxiv.org/html/2612.08979v1) | 2026-12-08 | 交互视频的连续播放和最新动作可见是两个不同调度目标；2+2+3=7 | 深入完成 | 仅报告：单一作者模型的现有 beam/帧输出对照，不推一般实时 serving。 |
| [FACT: High-throughput Constrained Decoding for Agent Function Call Serving via GPU Acceleration](https://arxiv.org/html/2612.09790v1) | 2026-12-08 | 预编译可表达的 schema，把 GPU 端每请求匹配状态和掩码推进合并；2+2+2=6 | 标准完成 | 仅报告：语法有效不等工具任务正确，受限支持域也不能替代 Ch51 和 Ch78 的执行 gate。 |
| [Sillage: Fast Serving of Block-Diffusion Mixture-of-Experts Language Models](https://arxiv.org/html/2612.10463v1) | 2026-12-08 | 已提交且 KV 结算的块内 row 可以不再重复去噪，EP 优化是另一账；2+2+2=6 | 标准完成 | 仅报告：不由特定模型的吞吐增幅为更改生成分布或一般 MoE 准入签字。 |
| [PD-Flow: Turning Parallel Dataflows into Kernel Holobionts for Unified Multimodal Model Training](https://arxiv.org/html/2612.10676v1) | 2026-12-08 | 在并行数据流之间比较共驻 kernel 与串行的资源争用；2+2+3=7 | 深入完成 | 仅报告：受测形态也出现串行反超。Ch37 的并行依赖不因一次局部编译布局改写。 |
| [BitAcc: An End-to-End High-Performance Processing-Near-Memory BitNet Decoding Accelerator](https://arxiv.org/html/2612.09494v1) | 2026-12-08 | 三值权重的近存线性投影与完整 attention 的归约层级不同；2+2+2=6 | 标准完成 | 仅报告：模拟不作硬件实测，面积和读写成本都是主张边界。 |
| [RegLUT: Register-Blocked Lookup for Batched Ternary LLM Inference on Edge CPUs](https://arxiv.org/html/2612.08817v1) | 2026-12-08 | 小批查表矩阵乘若要保收益，应尽量让累加留在寄存器而非来回写局部内存；2+2+2=6 | 标准完成 | 仅报告：§3–6 绑定 tile、输入布局与设备，微核比对各形状含持平例。选择 ternary kernel 不自动产生整机效果。 |
| [GPU-Initiated CPU Expert Offload on Intel GPUs](https://arxiv.org/html/2612.10247v1) | 2026-12-08 | 映射共享地址不保证 GPU 能安全地直接同步到 CPU 专家；3+2+3=8 | 深入完成 | 仅报告：去交接后 CPU 空转降频可成为下一瓶颈，对照的 native attention 另带精度变化。保事实为平台特定而非通用实现建议。 |
| [What a Collective Trace Can Establish](https://arxiv.org/html/2612.11497v1) | 2026-12-08 | 相同通信序列、尺寸并不能唯一识别参与的梯度字节或线上的进展；3+2+3=8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [章节论证](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)。 |
| [Sieve: Adaptive Late Materialization of FP8 KV for Sparse-Attention Prefill](https://arxiv.org/html/2612.11674v1) | 2026-12-08 | FP8 cache 的转换范围由此次 prefill 实际重复使用多少决定；2+2+2=6 | 标准完成 | 仅报告：输入分布改变会变反侧，不把机器的局部 kernel 结果扩大成 SLO。 |
| [StayPut: Activation Offloading on CPU--GPU Superchips Under Write-Out, CPU and Read-Back Limits](https://arxiv.org/html/2612.11707v1) | 2026-12-08 | 卸载到近端 CPU 还要能在三个时点完成：写出、CPU 消费和及时读回；2+2+2=6 | 标准完成 | 仅报告：带宽并不消掉依赖，结果未在多卡真实训练验证。 |
| [Estimating the Energy of LLM Inference Services on Unmeasured GPUs](https://arxiv.org/html/2612.11374v1) | 2026-12-08 | 把未实测 GPU 的能耗估计与硬件、频率和负载边界绑定；2+2+2=6 | 标准完成 | 仅报告：保本报不作硬件证书。 |
| [CIVIC: Checking Tensor Index Transformations with Independent Contracts](https://arxiv.org/html/2612.08140v1) | 2026-12-08 | 形状及范围正确不能证明访问的是语义规定的索引；3+2+3=8 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [章节论证](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)。 |
| [RaBitQ Vector Search on the Arm Cores of a CXL Memory Device](https://arxiv.org/html/2612.08375v1) | 2026-12-08 | 将近内存向量检索的算子和传回候选的范围分开计费；2+2+2=6 | 标准完成 | 仅报告：CXL 上的量化、执行位置和回传是可变因素，本地 ARM 结果不批准任意向量索引或大模型 serving，保报告。 |
| [Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving](https://arxiv.org/html/2612.10091v1) | 2026-12-08 | chunked prefill 不只看当前 slack，要维护请求累计进展的剩余额度；2+2+2=6 | 标准完成 | 仅报告：保对工作负载的调度对照，不把排程得分当 deadline 证明。 |
| [SlimPrefill: Prefill Does Not Need the Full FFN](https://arxiv.org/html/2612.10178v1) | 2026-12-08 | 预填充和单步生成对 FFN 误差有不同敏感性，可分开校准趟数；2+2+2=6 | 标准完成 | 仅报告：受限稀疏/跳过的代价是 prompt 语义损失和 decode 分布复验，不能从指定模型无需满 FFN 推所有 prefill 都可剪。 |
| [SPIRIT: Speed-Driven Online Adaptation for Self-Speculative Decoding](https://arxiv.org/html/2612.08211v1) | 2026-12-08 | 自投机 online 调整草案选择须拥有效率目标而非接受率单一代理；2+2+2=6 | 标准完成 | 仅报告：算法仅在声明的模型／缓存操作可迁移，不将选择权变成对输出的校正保证。 |
| [LoopMax: Aggressive Speculative Decoding for Looped Transformers](https://arxiv.org/html/2612.11533v1) | 2026-12-08 | 循环层的中间预测只有在目标真验证后才能提交；2+2+2=6 | 标准完成 | 仅报告：v1 比较不同跳过/展开条件与验证代价，不能把全模型同输出写成所有循环近似路径都保分布。 |
| [Auditing and Extending Constant-Memory Hybrid Reasoning Models: EdgeRock-4B](https://arxiv.org/html/2612.10981v1) | 2026-12-08 | 环形缓冲、递推状态和 pending 数据写入后，只回退 token index 不能恢复状态；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [章节论证](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#recurrent-state-也需要写回与回滚协议)。 |
| [WikiSetRisk: Bounded Graph-Conditioned Evidence-Set Retrieval for LLM-Compiled Wikis](https://arxiv.org/html/2612.09466v1) | 2026-12-08 | 知识库检索若要覆盖一组依赖证据，不把单候选归为完整集；2+2+2=6 | 标准完成 | 仅报告：图条件与预算规则需验证连接与独立支持，知识图在作者检索控制内，不等答案真实或所有知识库都需改结构。 |
| [CHASE: Conformal Heuristic Search for Multi-hop Evidence Retrieval on Knowledge Graphs](https://arxiv.org/html/2612.09862v1) | 2026-12-08 | 多跳搜索保有界候选和可校准停止，不等到了可证答案；2+2+2=6 | 标准完成 | 仅报告：经验 coverage 不授漂移情况下保证。 |
| [MemRx: Different Strokes for Different Folks](https://arxiv.org/html/2612.10320v1) | 2026-12-08 | 记忆策略不能用总分掩盖不同任务需要保存或删除的信息形态；2+2+2=6 | 标准完成 | 仅报告：v1 任务和类型分层差异保留，评价口径不能外推通用记忆 policy 并终结 Ch77 的删除和权限边界。 |
| [Evaluating Query-Encoder Updates for a Fixed Image Index](https://arxiv.org/html/2612.08575v1) | 2026-12-08 | 文档索引不重建，更新 query encoder 后须核与旧向量坐标的一致性；2+2+2=6 | 标准完成 | 仅报告：局部视觉 backbone/索引结果不授任意跨版本免重建。 |
| [ReLI: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction](https://arxiv.org/html/2612.10866v1) | 2026-12-08 | 晚交互所需 token 的稠密结构可通过重建近似，仍拥有索引检索验证义务；2+2+2=6 | 标准完成 | 仅报告：v1 固定 page/token 路径的质量成本对照，用于补版式和预算的例子，不推出答案级收益。 |
| [Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL](https://arxiv.org/html/2612.11688v1) | 2026-12-08 | SQL 可执行跟检索当时给了足够的表、键和值证据是两份验收；3+2+3=8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [章节论证](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化)。 |
| [How Much of a Retrieval Gain Is Noise?](https://arxiv.org/html/2612.10224v1) | 2026-12-08 | 检索的 CI 应按共享图/视频身份重采样，而不能视多个 caption 为独立；3+2+3=8 | 深入完成 | 仅报告：保留当日 v1 项目层聚类反证，后来可读的 v2 未提供所需重算（见 §5）；仅保持不依赖 seed 修订的 item 结论。局部统计数值不扩到不同模型独立程度。 |
| [When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge](https://arxiv.org/html/2612.11523v1) | 2026-12-08 | 多个 judge 的同题共错可让多数票不及独立验证后选择的单 judge；3+2+3=8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [章节论证](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不能代替统计推断的校准)。 |
| [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/html/2612.10221v1) | 2026-12-08 | 全量互看可能减少独立探索，沟通成本和收敛质量不是一档；2+2+2=6 | 标准完成 | 仅报告：不把模拟/任务条件推广成所有多智能体协议。 |
| [Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems](https://arxiv.org/html/2612.10746v1) | 2026-12-08 | 多智能体弃权应分解为事情不可做和当前人没有能力；2+2+2=6 | 标准完成 | 仅报告：对齐角色和可见证据的对照是特定协议，不由任务成功率推下发权限或普适协调器。 |
| [Talk Is Not Coordination: Testing LLM-Collusion Detectors Against a Causal Control](https://arxiv.org/html/2612.08633v1) | 2026-12-08 | 语气相似或通信更多不能作为不当协调因果证据；3+2+2=7 | 深入完成 | 仅报告：防御性构念校准要求有无因果对照，不提供攻击、隐蔽通信复现或检测规避细节。 |
| [RouteMatrix: Do Routers Adapt to Different Model Pools in Agentic Coding?](https://arxiv.org/html/2612.09311v1) | 2026-12-08 | 路由器适应度须跨可用模型池重验，不只报告固定池的最佳分配；2+2+2=6 | 标准完成 | 仅报告：预算与质量并计，不能把同一最优策略扩到换模型后。 |
| [TraceGate: Cross-Runtime Trace Normalization and Layered Quality Gates for Local Agents](https://arxiv.org/html/2612.08011v1) | 2026-12-08 | 将跨运行时 trace 规范化只是在补齐可比证据，不直接授权下一步执行；2+2+2=6 | 标准完成 | 仅报告：版本、明示已观测事件和接受门仍需分开，无 schema 的记录不推无覆盖或任务正确。 |
| [KAIROS: An AI-Native Multi-Agent Resource Provisioning Framework](https://arxiv.org/html/2612.08643v1) | 2026-12-08 | GPU 扩容不解决 CPU/DRAM 资源请求导致的不可调度；2+2+2=6 | 标准完成 | 仅报告：只作既有多资源调度的作者结果。 |
| [EdgeVisor: Breaking the Optimization Deadlock in Collaborative LLM Inference across Mobile Devices](https://arxiv.org/html/2612.08632v1) | 2026-12-08 | 不把逻辑协作图绑死在波动的边缘执行节点，预热状态才可减少换路等待；2+2+2=6 | 标准完成 | 仅报告：§4–6 具体 INT4 端侧协作路径预维护 shadow KV 后换绑定；复本、同步及移动设施实测边界仍存，非免状态迁移或零停机。 |
| [OAK-Forge: Measuring and Mitigating Verdict Errors in AI-Infrastructure Agents](https://arxiv.org/html/2612.09760v1) | 2026-12-08 | 生成候选的搜索集不能兼任最后测量和纠错基准；3+2+3=8 | 深入完成 | 仅报告：§4–6 防御性采用同 job 成对计时、冻结独立终审样本和复查；有限场景仍需先声明判断阈值，不能推无违规或性能不降。 |
| [How to Train Your Swarm: Counterfactual Credit for Scalable Communication](https://arxiv.org/html/2612.10834v1) | 2026-12-08 | 同步条件独立时可重用群采样构造其他发送者的 counterfactual 信用基线；2+2+3=7 | 深入完成 | 仅报告：§2–4 控制同 policy 和分片任务，省重复 peer generation 的局部结构；不满足条件独立、动作未外部确定或异步时不能照搬。 |
| [Retry, Repeat or Quit: What Small Local Agents Do After a Tool Call Fails](https://arxiv.org/html/2612.08648v1) | 2026-12-08 | 把工具报错后的复诵、再次执行和退出区分，否则无法判断恢复策略；2+2+2=6 | 标准完成 | 仅报告：按模型、任务和可恢复故障作配对，换提示并不都改变真实结果；作者有限局部模型不改 Ch78 工具执行和结果验收边界。 |
| [Preserving Optimizer Updates When Experts Move in MoE Training v2](https://arxiv.org/html/2612.01222v2) | 2026-12-08 | 重要修订：新增大模型实例和写入次序、clipping 之间的配对反证；不重复评分。 | 深入完成 | 仅报告：已有 Ch36 保持 native order，实验扩展不改变其运行合同。 |
| [Where Does the Energy Go? Profiling LLM Agent Inference on Blackwell GPUs v2](https://arxiv.org/html/2609.29707v2) | 2026-12-08 | 重要修订：同设备增加模型和任务，能量分母按完成结果而非 token 记；不重复评分。 | 深入完成 | 仅报告：Ch70 已分 device 与整机、完成与每 token。 |
| [HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash v5](https://arxiv.org/html/2608.11668v5) | 2026-12-08 | 重要修订：加入 NMP、对象访问与写流对照，说明高带宽闪存性能不只看标称媒体；不重复评分。 | 深入完成 | 仅报告：§6.2/§9 用作者同模拟口径看可预测读取与写入放大反例；生产能耗、寿命和上线延迟未实测，不能根据近存表述替换 Ch54 现有 hierarchy。 |
| [Recall Without Discrimination: Multi-Agent LLM Vulnerability Detectors on Paired Code v2](https://arxiv.org/html/2602.17875v2) | 2026-12-08 | 重要修订：冻结输出重新成对评分，撤回以召回代表识别质量的强主张；不重复评分。 | 深入完成 | 仅报告：v2 精确表3 区分 recall、paired discrimination 和运行判定；方法修订不是撤回整篇，不列安全测试材料或复现路线。 |
| [Do Specialist Agents Help Code Verifiers? An Execution-Grounded Re-Evaluation v4](https://arxiv.org/html/2511.16708v4) | 2026-12-08 | 重要修订：真实执行标签令专门角色投票的早期优势不成立；不重复评分。 | 深入完成 | 仅报告：v4 §§3–7 matched pairs 大量同分；与单 judge 的公平对照没有支持稳健增量，仅是受测工具和质量合同，不把执行一次当正确性证明。 |
| [FRESH: Keeping Residual Caches Fresh to Track Full Attention in Sparse Diffusion Transformers](https://arxiv.org/pdf/2612.08694v1) | 2026-12-08 | 在作者的视频扩散分解下，缓存残差过时会累积误差；按头共享刷新预算；2+2+2=6 | 标准完成 | 仅报告：Ch24 的同类缓存已有受限分支，本次不把更好视频代理、作者 hard reset 配置或每步开销推广。 |
| [cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization over Contiguous Parallel Decoding](https://arxiv.org/pdf/2612.11346v1) | 2026-12-08 | 因果扩散的已提交前缀必须连续，训练 likelihood 也要对应实际并行提交策略；3+2+2=7 | 深入完成 | 仅报告：现有 Ch24 已分目标和 commit，本报保该具体训练合同，不默认推广到双向扩散。 |
| [TOPAS v2](https://arxiv.org/html/2608.25523v2) | 2026-12-08 | 重要修订：补首次完成、次级吞吐与超参反侧，不能把重新取得的 variant 当与旧 full arm 同次运行；不重复评分。 | 深入完成 | 仅报告：App S1–S4 重复的预算和条件只对同恢复实现比较，旧 full 缺成对对应；新增读数支持 SOP，不改已有联合调度设计。 |
| [KernelShift v2](https://arxiv.org/html/2611.29590v2) | 2026-12-08 | 重要修订：在同一 CPU 和参考 kernel 上切 ISA 级别，分开核收益与端到端 prefill；不重复评分。 | 深入完成 | 仅报告：§4.2/4.5 同 M4 测受限 ISA 阶梯，整模型对照未见相应改善；避免把整库跨机速度差分派给编译假设。 |
| [Paged-State Gated-DeltaNet Tile v2](https://arxiv.org/html/2611.18422v2) | 2026-12-08 | 重要修订：新上板定点与真实训练权重的一致性，不能把单层外推成整模型实测；不重复评分。 | 深入完成 | 仅报告：§V–IX 匹配固定点 reference 覆盖部分 layer tokens；未实现的 attention 和输入控制路径不在实测延迟内。 |
| [Language Model Teams as Distributed Systems v2](https://arxiv.org/html/2603.12229v2) | 2026-12-08 | 重要修订：先用一个 Agent 检验自领取成本，再估多人争用；不重复评分。 | 深入完成 | 仅报告：v2 T1/F5/F9 补 matched single-agent 自领取和额外模型；一与多人的差须区分 claim gate 与 contention，不对一般多 Agent 规模收益背书。 |
| [Second Opinions or Echoes? v2](https://arxiv.org/html/2612.05742v2) | 2026-12-08 | 重要修订：同一评审组拆配表明共享的既有裁决信号可能伪装成独立增量；不重复评分。 | 深入完成 | 仅报告：§3.3/App H 连续四阶段和同小组三人对照，把数量/未覆盖率与时序影响区分，保持 paper-paired bootstrap 与有限场次。 |
| [IntentTwin v2](https://arxiv.org/html/2611.12918v2) | 2026-12-08 | 重要修订：候选中是否能覆盖正确项、覆盖后的排名与实际决策分开；不重复评分。 | 深入完成 | 仅报告：§3–4 固定可提出候选的 slot，共用样本比较 oracle 资格和真实提议；条件 top-1 不可当端到端成功。 |
| [EraRAG v3](https://arxiv.org/html/2506.20963v3) | 2026-12-08 | 重要修订：补增量写入批次和构图阶段的时间，用块粒度调成本与质量而非宣称实时；不重复评分。 | 深入完成 | 仅报告：v3 F4–6/F8–9 相同 QA 数据和增量方案的局部反例；不支持任意更新峰值、删除与新鲜度保证。 |
| [Controlled Memory Interference in Continual LLM Agents v2](https://arxiv.org/html/2608.07622v2) | 2026-12-08 | 重要修订：多读对的记忆不等少错用竞争记忆，必须分别报可见和被选分母；不重复评分。 | 深入完成 | 仅报告：App J 补 target/competing exposure、MRR 与最终读出的不同人口；保持固定现存数据/读入控制和部分外部统计缺项。 |
| [OverReach v2](https://arxiv.org/html/2612.04826v2) | 2026-12-08 | 重要修订：读后过滤不能撤销已提交动作，给真实 gateway/backend 的防御对照；不重复评分。 | 深入完成 | 仅报告：§3–4 分别核独立身份、权限和结果检查，只支持在所测配置都需验证；没有一个控制同时保全部允许调用并阻止全部越界效果，不记录触发步骤。 |
| [RouteUp: Routing-Aligned Upcycling of Diffusion Transformers into Mixture-of-Experts Models for Visual Generation](https://arxiv.org/html/2612.08704v1) | 2026-12-08 | 相同激活宽度的 dense→MoE 初始化可保函数，后续采样误差仍会翻离散专家选择；2+2+2=6 | 标准完成 | 仅报告：router 对齐只早期有利，独立解绑或同时释放的对照不能替代联合效果；作者 SiT 与少量 T2I 试验不授任意 MoE 或推理速度。 |
| [OmniDeBERTa: Replacing Modality Towers with One Efficient Encoder that Embeds, Decides and Writes across Text, Images and Speech](https://arxiv.org/html/2612.11176v1) | 2026-12-08 | 共享编码主干并不等完全共享各模态消费者，教师监督按中层和顶层分责；2+2+2=6 | 标准完成 | 仅报告：非 OCR MIEB 和特定内核的速度无法隔离架构、实现与消费范围。 |
| [VLX-Decide: A System One Model for Multimodal Agents across Digital and Physical Environments](https://arxiv.org/html/2612.11416v1) | 2026-12-08 | 给定候选时一次前向做混合 readout，选择与生成、行动授权分开；2+2+2=6 | 标准完成 | 仅报告：v1 §7.1/T5 固定 0.8B 文本模型、三 seed 只比较读出差，在许多候选时效应更明显；另有多模态 MADI 不是同因果消融，选择有效不授任意行动、机器人安全或生产成本。 |
| [EvoGroup: A Self-Evolving Harness for Group Agents in Shared Contexts](https://arxiv.org/html/2611.03868v2) | 2026-12-08 | 重要修订：更正跨域读数，分开过程级消融与共享上下文访问代价；不重复评分。 | 深入完成 | 仅报告：v2 §3.3、3.6–3.8 修正 OOD 和过程配置；同输入、模型、预算和并发的 APD 与全轨迹分析限定了局部采证成本，而非所有共享工作区均能靠自演化变稳。 |
| [Polaris-Mist: Enterprise LLM Data-Loss-Prevention Gateways via Selective Bidirectional Unmasking, Decoupled Risk Calibration, and Reversible Pseudonymization](https://arxiv.org/html/2612.00074v2) | 2026-12-08 | 重要修订：补两维防御校准的反例及不同 backbone/评估族；不重复评分。 | 深入完成 | 仅报告：授权、脱敏及业务效用各自验收，不给绕过或可复制路径。 |

## 4. 证据与知识整合

### [Claude Code v2.1.339](https://github.com/anthropics/claude-code/releases/tag/v2.1.339)

精确 v2.1.339（published_at 转北京 12-08）；缺后端检查时扩大转人工而不是默认拒绝，客户端旧检查和工具改写 hook 的退役是预告，不推所有网关同日迁移。已声明的 hook allow 不覆盖 deny/ask，确认不是自动放行。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Claude Centralized Management GA](https://platform.claude.com/docs/en/release-notes/overview#december-8-2026)

官方 Dec8 GA 与 Admin keys 精确说明：中心新发凭据可跨纳管域，普通组织新发仍限单组织，旧 key 保留权限；部分成员操作仍需组织权域。同日 [Compliance Activity Feed](https://platform.claude.com/docs/en/manage-claude/compliance-activity-feed#activities-copied-to-each-organization) 逐步让组织域凭据查看影响自己的登录／登出与父级设置事件副本，父域权限不变；短页也按 has_more 判结束。未接触真实租户，不以说明证明任一租户已开启。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Anthropic cryptanalysis safeguards and Usage Policy](https://claude.com/changelog/cyber-safeguards-cryptanalysis)

官方产品稿 Dec8，不是此前联合声明，适用 Opus 5.5/Fable 5.2/Mythos 5.2 已宣布的服务；防御性维护仍可许可但有误拦可能。预计影响比例不是测量的误报率，类别标识不是已全量上线，未披露安全机制。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Claude Tag repository read-only grant](https://claude.com/changelog/claude-tag-read-only-github-access)

App RSS 12-08 00:40:41 UTC，尽管官网标签标 12-07。Claude Tag 的 repo/read grant 不授 push/PR；如果同 scope 有另一个写 grant 仍可能写。只对明示渠道生效。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Claude Workload Authorization Grant beta](https://claude.com/resources/articles/workload-authorization-grant)

官方 Dec8 已公测／私测的具名授权实现，并非 11-02 IETF -02 首发或已采标。授权服务按登记和自身策略兑换权限；共享 vault 与共享主体不同，同一 agent+credential 可跨 session 共享 token，不能冒充分实例隔离。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Qwen Code v0.29.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.6)

12-07T16:11:35Z 转北京当窗。#19302 不为失效 owner 续时，#19385 处理 queued/dispatched 及预约和非预约交换；已提交有效回复有独立竞态判断。与前日 #19289 容量门独立，不保证 exactly-once 或生产延时。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Kimi Code Desktop 1.7.0-canary 08327d6](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261208135902-08327d6)

精确 egress canary 08327d6 12-08T14:19:52Z，#5994 保原 archive 和 updatedAt，按显式目的端调整会话及项目可见范围；SQLite/cursor fallback 对照分非法与无索引。作者测试不证明已到稳定 CDN 或跨信任域可复用。 版本细节及对照见[机构来源记录](../_sources/daily-20261209/INSTITUTIONS.md)。

### [Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache](https://arxiv.org/html/2612.08134v1)

v1 §3–6、表2–3：在最后一个 image token 后作单次拟干预，再让问题与答案消费。0.8B 四任务用有图/无图准确率之差归一；删视觉 KV 后阅读增益几乎消失，清递推但留卷积仍有较高增益，清两者进一步下降。配对、matched noise、4B 小样本和 loss/大小写反例限制解释。量化是仿真 cache，不是显存/吞吐实测。

### [Causally De-duplicated On-Policy Distillation](https://arxiv.org/html/2612.08461v1)

v1 §3–5、App A：教师确定性修一步，用共享随机性成对续写和终局 verifier 定义修复差，再从学生表示训练小读出器；只在原学生状态施 reverse KL，没有拿教师修复的后缀当标签。预算匹配含校准滚动，局部排序仍有误、Qwen 与 Distill 任务边界、配对条件外不保证根因。

### [How Much of Post-Training Is an Input?](https://arxiv.org/html/2612.08718v1)

v1 §2–4 / 表1–2：用目标模型在留出提示上的自身响应定义恢复 KL 比，三 checkpoint 对照。受测文本搜索只恢复极少，软向量可恢复约三分之二的这项 KL；单句蒸馏能被文本部分恢复的正控制，与同一句子生成偏好对后 DPO 不同。不证明文本普遍不能替代后训练，也不等恢复总体能力。

### [Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention](https://arxiv.org/html/2612.08728v1)

v1 §3–5：GDN 每头同一衰减、KDA 每通道不同，SDA 将每组同衰减作为可与 GEMM 分离的结构，逐组积累，同时须维护块边界局部变换。35B 只有一训练种子，128K RULER 有反侧；与指定 FLA 参考实现的 kernel/训练速度不能归给结构全额，更不外推到其他硬件。官方项目由作者库与当窗公告佐证，不回填旧 teaser。

### [Waypoint-2: A Separable Causal Video World Model for Real-Time Streaming on Consumer Devices](https://arxiv.org/html/2612.08135v1)

v1 §4–6 / 表3–4：长历史在大 causal encoder 按帧维护，frame-local decoder 重复去噪；训练也可复用同一编码抽多个噪声，并先训 T2I decoder 再联合、最后切因果。固定模型成本对照非严格同质图像质量对照，边缘帧率是作者具体试验，延迟／显存由上下文和 codec 决定。早期产品 beta 不是技术报告首公开。

### [Sufficient Before Necessary: Redundant Visual Pathways in Vision-Language Models](https://arxiv.org/html/2612.08358v1)

v1 §3–6：真图/空白图之间补丁和遮断；同测末 token residual 与 image-token contributions，分别移除影响有限、共同移除更大。因变量是单答案 token 排名、任务限物体识别，提示也影响效应；不要把充分性当所有视觉输出都需要同一层。

### [The Relational Geometry of Attention](https://arxiv.org/html/2612.08331v1)

v1 §§3–4 对 QK 矩阵作共享线投影及有向平面分解，交换 token 分别保持、翻转分数；视觉关系对照分开绝对重建和语义归因，局部编辑不能推出一般注意力因果或 Transformer 使用唯一电路。

### [Learning What to Look At: Visual-Advantage On-Policy Distillation for MLLMs](https://arxiv.org/html/2612.08163v1)

v1 Method、表1–2 和 language-prior robustness：同学生前缀比较参考视图与受损视图 logits，再重构目标；破坏视图不总只去视觉、额外 teacher pass 计入成本。多个细粒度感知任务作者证据不证明所有任务上用图或对齐到真实因果。

### [SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization](https://arxiv.org/html/2612.08480v1)

v1 §2–4、表1–2：区分按旧策略修正、让 learner 计算造成的尾权重、和以同一桥分布同时生成 importance 与中心项的近似。前者改变目标或样本支持，后者限制偏差但不能恢复所有支持。密集/MoE 异步试验依赖 metadata，路由差异和全局 staleness 未被一个公式消除。

### [Fine-Tuned or Just Prompted? Pitfalls in Evaluating Reasoning Compression for Small Language Models](https://arxiv.org/html/2612.09347v1)

v1 §§2–5、表2：三小模型、6000 样本按作者内部预先记录的计划比较（非外部注册）；与原推理目标训练相比，改写目标的模型每道答对题用 token 较少，但改写也涉及格式和符号，且有不少改写更长，仍没有达到替换 concise prompt 的阈值。严格 grader 会偏拒绝某模型、共享种子造成聚集、composite grader/追加种子改变效应量；不推出微调无价值。

### [An Outdated Tokenizer Setting Overstates RMU Unlearning on Tiny Aya](https://arxiv.org/html/2612.10024v1)

v1 §3–5、限制：同权重换回正式 tokenizer 后，部分早期防护评价结论不成立；另有范围内的能力代价。只采用版本绑定、配对回归和部署证据边界；不记录导致护栏失效的配置、短训恢复方案或生物材料，不称模型已安全。

### [Style, Not Capability: Question-Type Invariance Reveals What Distillation Transfers](https://arxiv.org/html/2612.10488v1)

v1 §2–6：固定背景×CoT×末答案来源的析因，四个 judge 中有源同族，去 Markdown 使其中一个的大部分优势消失，其他未必；独立 IFEval/C-Eval 有较小增量和事实核验仍见局部差额。不把格式消融视为推理能力零变化。

### [Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention](https://arxiv.org/html/2612.09983v1)

v1 §3–5、表1：Gaussian tilt 按 query 改正质量和加权值，分出精确 outliers，再由误差预算决定精化块。相等预算均值方案在部分长度差于直接稀疏，模型、索引和校准域限制结果；摘要驱逐是近似状态不是原 KV 可无损还原。与前一日 LoD 同设计压力，非同论文或直接代际。

### [Tessera: Composing Structured Sparse Attention with Calibrated Coverage for Long-Context Prefilling](https://arxiv.org/html/2612.10092v1)

v1 §3–4 / 表1：共享 probe 估候选 primitive 的并集质量，以预算化 coverage 决定选择、共用 kernel；保留 mass 的风险界限以样本和假设为条件，任务正确性、任意分布漂移和端到端延迟无同一保证。

### [GALA: Global Amortized Latent Attention for KV Cache Compression](https://arxiv.org/html/2612.10105v1)

v1 §§3–5，匹配 390M-token pilot 对照不同架构、最终蒸馏/更新快照分开；loop-local 与跨访问有可测差，但数学和术语提取有降幅。量化 KV payload 不是峰值 HBM/所有消费者性能，仍需精度和重建预算。

### [Same Noise, Different Step: Coupled Counterfactual Probes for Choosing Where Language Models Branch](https://arxiv.org/html/2612.10605v1)

v1 §§3–5/表1–2：共噪声不改变单条采样分布，正相关时降低差值方差；短探针直接代替完整续写有偏，控制变量和保留直测使代价不同。与 CD-OPD 的训练信用共享原理，不是同方法或所有搜索的无偏保证。

### [Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR](https://arxiv.org/html/2612.11646v1)

v1 §§3–5：冻结 reread 标注器、中心化权重保平均尺度，持出设计分离 variance 与单纯 content focus；tagger 不真是因果裁决，格式失败、同奖励组、领域漂移保均匀规则。

### [Δ-Plan: World-Model Planning Before the Next Frame via Differential Solution Tracking](https://arxiv.org/html/2612.08946v1)

v1 §II–V：准备阶段另算局部导数和分解，反馈接收新帧后才作小修正；预测和近似对齐误差非零，大扰动或约束活动集变化不能替代重新规划。九模拟任务不等实机安全。

### [A Scaling Law for Injected Knowledge over Occurrence Frequency, Model Size, and Token Budget](https://arxiv.org/html/2612.10204v1)

v1 §§3–5、表3–4及 App D：伪词注入和多改写减少语料中已有事实的解释；拟合后检验 1T tokens、14B 与留出频率，高频曲线有可估反差，logistic 也是可行替代。只针对该 Qwen3 式预训练和四选一代理，不把参数比率当知识真值或可直接移植配方。

### [Depth Hybrid Attention](https://arxiv.org/html/2612.09634v1)

v1 §2/§3，比较 GQA/SWA、MLA/KDA 的 shared/isolated 以及 KDA scaling；同配置更易共享，独立支路的消融差异随两种 hybrid 组合而变。依据是作者模型、八基准与受限 needle，对运行内存与部署吞吐无普遍保证。

### [BRAID: Band-Gate Routed Attention with Interleaved Detail for Affordable Video Diffusion Transformers](https://arxiv.org/html/2612.08121v1)

v1 §§3–4 固定平均预算、在 800 prompts/五 seed 中对比 dense 和 sparse-linear 基线；各指标不同时追平 dense，结构 sink、路由与调度是组合变化。只能支持有限 latent 尺寸和推理配置上的质量／成本折衷，不将 FLOPs 当端到端速度。

### [Training-Free Correlation-Aware Parallel Decoding for Diffusion Language Models](https://arxiv.org/html/2612.08309v1)

v1 §3–5/表2–3：隐藏相似度只作依赖代理，有比较 attention/logit 指标和规模/并行度条件。测试不是精确 joint sampling；贪心选择较少高耦合位置也不自动解决条件陈旧，不能替代前一日报的两本误差账。

### [Prediction Under Imperfect Compression: A Theory of Approximate MDL](https://arxiv.org/html/2606.04834v2)

v2 §3、Theorem 3.1/Prop.3.1、§4：从已知包含真环境的可数加权类出发，固定加性 slack 与复杂度正则足够时有含指数项的界及接近界的反例；乘法近似即使因子接近 1 也不普遍保证。不是一般 SGD 或 LLM 泛化定律，不把它改成无代价的模型压缩。

### [When Is Enough Enough in Self-Evolving LLM Systems?](https://arxiv.org/html/2610.04756v2)

v2 §§3–4、App D–F：固定/自适应 patience 与同轨迹规则作比较，另验重复评估噪声和 SpreadsheetBench 复跑。早停不必找到全局最优，有一组更晚版本更好且消耗更高；相同轨迹复放不能证明改反馈后仍到同一状态。

### [Written Instructions Versus Searched Prompts: Comparisons Around a Longevity-Tuned Language Model](https://arxiv.org/html/2610.05533v5)

v5 §§3–8：新增预登记 FPB 对照、两类弱/强评分比较与 14B 面板；严格 scorer 可翻转 14B 相对排序，样本先前部分用于其他规模调用，不当全面持出。只取评估和成本设计，不纳入领域科学判断。

### [Divergent large language model predictions from convergent representations in ambiguous word pairs](https://arxiv.org/html/2608.01816v2)

v2 §4.3 与作者更正：定位到三模型的单层消融与多重比较范围；代表层的覆盖以原修订为准，训练前后或所有模型的同层机制不是这组证据所能证明。未找到进入 Books 的旧统计，不在书稿复制。

### [BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization](https://arxiv.org/html/2611.38614v2)

v2 §4.3/§6.2：同 checkpoint 的新对照和 fused kernel microbench 支持必须在实际产物复验；数值路径、任务模型和保留能力另验，微基准不替整体成本。只保审核和数值机理，不给用于恢复或绕过防护的设置。

### [Let's Measure Information Step-by-Step: AI-Based Evaluation Beyond Vibes](https://arxiv.org/html/2508.05469v5)

v5 §3.3、Post-Publication Changes 和 App F.2 比较同经验类型，以对均匀有限经验律的数据处理界替代错误的辅助 max-info 引理，主定理陈述没变。它使用同经验类型的可区别性限定可认证的量，结论与证明对象分开。已接收与更正证明不意味着相关 judge 对真实结果独立，有限样本的信息机制也不直接支撑实服务上线保证。

### [Explaining Grokking and Information Bottleneck through Neural Collapse Emergence](https://arxiv.org/html/2509.20829v3)

v3 §4.1/Theorem 4.1、App B.3 是 Theorem 4.1 的修订证明，B.4 是另一动态定理。定点核均匀收敛和失败概率是证据前提；监督分类/实验几何不能替代 LLM 的优化或能力因果。未找到书稿已采用的旧定理数据。

### [SamePath: Full-Stack Deterministic LLM Inference Across GPU Generations and Vendors](https://arxiv.org/html/2612.11575v1)

§4–7 按花费分 tier：同代固定逻辑归约，跨代/跨厂用不同固定算术和采样；不能比较不同 tier 或默认引擎为逐位等价。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [SALT: Fail-Fast Session Admission for Prefix-Cached LLM Serving under Overload](https://arxiv.org/html/2612.11196v1)

§3–5 按相同回放比较首轮 parking/短等/拒绝，保留 offered 人口和重试条件；不是移除已接受会话，也不证明长期 SLO。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [SandWeaver: A Workload-aware Sandbox Service for Post-training Coding Agents](https://arxiv.org/html/2612.11230v1)

§3–5/F8–10 独立验证仅在结果可封存后移出关键路径，仍占费用且必须赶 reward 交付；可用 rollout 要拿到有效 reward，不等任务回答正确。保作者沙箱对照，不从局部资源曲线改变异步 RL 合同。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [MGraph: A Multi-Level Graph-Based System for Observing, Diagnosing, and Simulating Large-Scale LLM Training](https://arxiv.org/html/2612.11421v1)

§3–5 将 pipeline/operation/kernel 多级记录按身份与时间匹配，证明限定实测问题可复跑定位；预测方向不是所有 rank 执行事实或训练 SLO。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](https://arxiv.org/html/2612.11567v1)

§4–5 同提案序列的防御性比较：聚合读数较好可能保留了错误程序，导致以后的正确修复无法晋级；保独立正确性基准，勿把任何规则视为漏洞覆盖。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Unison: Byzantine Fault Tolerant LLM Inference on Heterogeneous GPUs](https://arxiv.org/html/2612.08359v1)

§3–5 只在明确故障阈值与 canonical execution 下可比较；签证不等正确答案/真实授权，依赖的硬件成本不进现有机制正文。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [TeleServe: Serving Interactive Action-Conditioned World Models for Fast Visual Responses](https://arxiv.org/html/2612.08979v1)

§3–5 独立最新动作响应与缓存状态更新事件，更新移出当前响应但不省掉下一块依赖；单一作者模型的现有 beam/帧输出对照，不推一般实时 serving。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [FACT: High-throughput Constrained Decoding for Agent Function Call Serving via GPU Acceleration](https://arxiv.org/html/2612.09790v1)

§4–6 比较具体批量与 schema 组合；语法有效不等工具任务正确，受限支持域也不能替代 Ch51 和 Ch78 的执行 gate。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Sillage: Fast Serving of Block-Diffusion Mixture-of-Experts Language Models](https://arxiv.org/html/2612.10463v1)

§4–7 分开 commit cursor、GPU graph 与专家融合；不由特定模型的吞吐增幅为更改生成分布或一般 MoE 准入签字。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [PD-Flow: Turning Parallel Dataflows into Kernel Holobionts for Unified Multimodal Model Training](https://arxiv.org/html/2612.10676v1)

§4–7 将 CTA/warp、L2、寄存器与通信资源分开；受测形态也出现串行反超。Ch37 的并行依赖不因一次局部编译布局改写。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [BitAcc: An End-to-End High-Performance Processing-Near-Memory BitNet Decoding Accelerator](https://arxiv.org/html/2612.09494v1)

§5.2–5.4/F11 银行 PE 还处理 BF16 QK/AV，DIMM 汇集准备、归一及向量工作；模拟不作硬件实测，面积和读写成本都是主张边界。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [RegLUT: Register-Blocked Lookup for Batched Ternary LLM Inference on Edge CPUs](https://arxiv.org/html/2612.08817v1)

§3–6 绑定 tile、输入布局与设备，微核比对各形状含持平例。选择 ternary kernel 不自动产生整机效果。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [GPU-Initiated CPU Expert Offload on Intel GPUs](https://arxiv.org/html/2612.10247v1)

§4/§6–9 受限设备路径绑定写读可见性与实际 round 检查；去交接后 CPU 空转降频可成为下一瓶颈，对照的 native attention 另带精度变化。保事实为平台特定而非通用实现建议。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [What a Collective Trace Can Establish](https://arxiv.org/html/2612.11497v1)

§2–4 受限真实 trace 与合成 byte provenance 对照分开。验证 richer event 的构造不等现有捕获已经识别生产访问。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Sieve: Adaptive Late Materialization of FP8 KV for Sparse-Attention Prefill](https://arxiv.org/html/2612.11674v1)

§3–8 fresh 与短 append 不宜共用整段反量化；输入分布改变会变反侧，不把机器的局部 kernel 结果扩大成 SLO。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [StayPut: Activation Offloading on CPU--GPU Superchips Under Write-Out, CPU and Read-Back Limits](https://arxiv.org/html/2612.11707v1)

§III–VI 用模型化离散事件比较 HBM 和互连；带宽并不消掉依赖，结果未在多卡真实训练验证。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Estimating the Energy of LLM Inference Services on Unmeasured GPUs](https://arxiv.org/html/2612.11374v1)

估计式与实测校准集分开，跨 GPU 外推不能当实际功耗或普适定价；保本报不作硬件证书。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [CIVIC: Checking Tensor Index Transformations with Independent Contracts](https://arxiv.org/html/2612.08140v1)

§4–6 用独立源映射和产物 witness 进入验证，NO-CONTRACT、UNKNOWN、VALID 三态不能并成通过；保防御验收，不给故障触发或复现。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [RaBitQ Vector Search on the Arm Cores of a CXL Memory Device](https://arxiv.org/html/2612.08375v1)

CXL 上的量化、执行位置和回传是可变因素，本地 ARM 结果不批准任意向量索引或大模型 serving，保报告。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving](https://arxiv.org/html/2612.10091v1)

既有 prefix mean 的调度只与后来追加任务条件下的余量不同；保对工作负载的调度对照，不把排程得分当 deadline 证明。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [SlimPrefill: Prefill Does Not Need the Full FFN](https://arxiv.org/html/2612.10178v1)

受限稀疏/跳过的代价是 prompt 语义损失和 decode 分布复验，不能从指定模型无需满 FFN 推所有 prefill 都可剪。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [SPIRIT: Speed-Driven Online Adaptation for Self-Speculative Decoding](https://arxiv.org/html/2612.08211v1)

v1 观察目标使用的时间与验收对照；算法仅在声明的模型／缓存操作可迁移，不将选择权变成对输出的校正保证。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [LoopMax: Aggressive Speculative Decoding for Looped Transformers](https://arxiv.org/html/2612.11533v1)

v1 比较不同跳过/展开条件与验证代价，不能把全模型同输出写成所有循环近似路径都保分布。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Auditing and Extending Constant-Memory Hybrid Reasoning Models: EdgeRock-4B](https://arxiv.org/html/2612.10981v1)

§5–6 受测事务靠明确 snapshot/restore/replay 边界，额外驻留计字节。是 Ch45 已写的已提交状态一致性在单模型上的测量。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [WikiSetRisk: Bounded Graph-Conditioned Evidence-Set Retrieval for LLM-Compiled Wikis](https://arxiv.org/html/2612.09466v1)

图条件与预算规则需验证连接与独立支持，知识图在作者检索控制内，不等答案真实或所有知识库都需改结构。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [CHASE: Conformal Heuristic Search for Multi-hop Evidence Retrieval on Knowledge Graphs](https://arxiv.org/html/2612.09862v1)

局部校准与依赖证据、真实 downstream verdict 分开；经验 coverage 不授漂移情况下保证。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [MemRx: Different Strokes for Different Folks](https://arxiv.org/html/2612.10320v1)

v1 任务和类型分层差异保留，评价口径不能外推通用记忆 policy 并终结 Ch77 的删除和权限边界。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Evaluating Query-Encoder Updates for a Fixed Image Index](https://arxiv.org/html/2612.08575v1)

v1 输入固定与重新编码的对照评估兼容路径；局部视觉 backbone/索引结果不授任意跨版本免重建。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [ReLI: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction](https://arxiv.org/html/2612.10866v1)

v1 固定 page/token 路径的质量成本对照，用于补版式和预算的例子，不推出答案级收益。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL](https://arxiv.org/html/2612.11688v1)

§3–6/T3 用同问题与 schema 重映射做配对；单库/多级协议及第二验证未跑的边界，不把 GEX 当数据库授权或 universal metric。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [How Much of a Retrieval Gain Is Noise?](https://arxiv.org/html/2612.10224v1)

保留当日 v1 项目层聚类反证，随后取得的 v2 只变更摘要措辞，未给重算结果（见 §5）；仍只保持不依赖 seed 修订的 item 结论。局部统计数值不扩到不同模型独立程度。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge](https://arxiv.org/html/2612.11523v1)

§4.1–4.7/附录D：选择、测试分开；一组原始折区间含零，新轨迹与跨任务对照不是同一实验。Ch66 已把相关误差、标注分布、聚合与代价分开。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/html/2612.10221v1)

固定协议改信息可见性所得有限结论保留为反例；不把模拟/任务条件推广成所有多智能体协议。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems](https://arxiv.org/html/2612.10746v1)

对齐角色和可见证据的对照是特定协议，不由任务成功率推下发权限或普适协调器。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Talk Is Not Coordination: Testing LLM-Collusion Detectors Against a Causal Control](https://arxiv.org/html/2612.08633v1)

防御性构念校准要求有无因果对照，不提供攻击、隐蔽通信复现或检测规避细节。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [RouteMatrix: Do Routers Adapt to Different Model Pools in Agentic Coding?](https://arxiv.org/html/2612.09311v1)

实证只支撑对应候选与 Agent harness 人口；预算与质量并计，不能把同一最优策略扩到换模型后。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [TraceGate: Cross-Runtime Trace Normalization and Layered Quality Gates for Local Agents](https://arxiv.org/html/2612.08011v1)

版本、明示已观测事件和接受门仍需分开，无 schema 的记录不推无覆盖或任务正确。 作者方法、配对工作负载和限制见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [KAIROS: An AI-Native Multi-Agent Resource Provisioning Framework](https://arxiv.org/html/2612.08643v1)

§III–V 把资源估计、运行时 metrics 和节点省电分为可单独关的控制。在负载对照中省节点与最多完成数不是同一个目标。只作既有多资源调度的作者结果。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [EdgeVisor: Breaking the Optimization Deadlock in Collaborative LLM Inference across Mobile Devices](https://arxiv.org/html/2612.08632v1)

§4–6 具体 INT4 端侧协作路径预维护 shadow KV 后换绑定；复本、同步及移动设施实测边界仍存，非免状态迁移或零停机。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [OAK-Forge: Measuring and Mitigating Verdict Errors in AI-Infrastructure Agents](https://arxiv.org/html/2612.09760v1)

§4–6 防御性采用同 job 成对计时、冻结独立终审样本和复查；有限场景仍需先声明判断阈值，不能推无违规或性能不降。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [How to Train Your Swarm: Counterfactual Credit for Scalable Communication](https://arxiv.org/html/2612.10834v1)

§2–4 控制同 policy 和分片任务，省重复 peer generation 的局部结构；不满足条件独立、动作未外部确定或异步时不能照搬。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Retry, Repeat or Quit: What Small Local Agents Do After a Tool Call Fails](https://arxiv.org/html/2612.08648v1)

按模型、任务和可恢复故障作配对，换提示并不都改变真实结果；作者有限局部模型不改 Ch78 工具执行和结果验收边界。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Preserving Optimizer Updates When Experts Move in MoE Training v2](https://arxiv.org/html/2612.01222v2)

v2 §2、4–5 增 one-batch 的 DeepSeek-V2 及 matched AdamW 对照；相同路由不等同一积累或剪裁实现。已有 Ch36 保持 native order，实验扩展不改变其运行合同。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Where Does the Energy Go? Profiling LLM Agent Inference on Blackwell GPUs v2](https://arxiv.org/html/2609.29707v2)

v2 §III-D/TIV 同仪表/部署的第二模型与 Terminal-Bench 多设置；相同任务节省的点不能授予换模型/任务的普遍节省。Ch70 已分 device 与整机、完成与每 token。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash v5](https://arxiv.org/html/2608.11668v5)

§6.2/§9 用作者同模拟口径看可预测读取与写入放大反例；生产能耗、寿命和上线延迟未实测，不能根据近存表述替换 Ch54 现有 hierarchy。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Recall Without Discrimination: Multi-Agent LLM Vulnerability Detectors on Paired Code v2](https://arxiv.org/html/2602.17875v2)

v2 精确表3 区分 recall、paired discrimination 和运行判定；方法修订不是撤回整篇，不列安全测试材料或复现路线。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Do Specialist Agents Help Code Verifiers? An Execution-Grounded Re-Evaluation v4](https://arxiv.org/html/2511.16708v4)

v4 §§3–7 matched pairs 大量同分；与单 judge 的公平对照没有支持稳健增量，仅是受测工具和质量合同，不把执行一次当正确性证明。 版本及对照见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [FRESH: Keeping Residual Caches Fresh to Track Full Attention in Sparse Diffusion Transformers](https://arxiv.org/pdf/2612.08694v1)

v1 PDF §3–4/Table 3 把 full–sparse 残差缩减与每头刷新分成实用可组合控制，探针与聚类计费。Ch24 的同类缓存已有受限分支，本次不把更好视频代理、作者 hard reset 配置或每步开销推广。

### [cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization over Contiguous Parallel Decoding](https://arxiv.org/pdf/2612.11346v1)

v1 PDF §§3–5/F7–8：只提交 contiguous run 去掉 leap，不强制每次只出一 token；单次前向评的是记录完毕的连续提交轨迹 likelihood，不是单次生成或任意 mask 顺序；固定置信阈值会同时改变提交长度，另看作者等速度曲线。作者固定 TPF/后训练对照分开 next-token GRPO 与实际 rollout policy 的目标。现有 Ch24 已分目标和 commit，本报保该具体训练合同，不默认推广到双向扩散。

### [TOPAS v2](https://arxiv.org/html/2608.25523v2)

App S1–S4 重复的预算和条件只对同恢复实现比较，旧 full 缺成对对应；新增读数支持 SOP，不改已有联合调度设计。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [KernelShift v2](https://arxiv.org/html/2611.29590v2)

§4.2/4.5 同 M4 测受限 ISA 阶梯，整模型对照未见相应改善；避免把整库跨机速度差分派给编译假设。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Paged-State Gated-DeltaNet Tile v2](https://arxiv.org/html/2611.18422v2)

§V–IX 匹配固定点 reference 覆盖部分 layer tokens；未实现的 attention 和输入控制路径不在实测延迟内。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Language Model Teams as Distributed Systems v2](https://arxiv.org/html/2603.12229v2)

v2 T1/F5/F9 补 matched single-agent 自领取和额外模型；一与多人的差须区分 claim gate 与 contention，不对一般多 Agent 规模收益背书。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Second Opinions or Echoes? v2](https://arxiv.org/html/2612.05742v2)

§3.3/App H 连续四阶段和同小组三人对照，把数量/未覆盖率与时序影响区分，保持 paper-paired bootstrap 与有限场次。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [IntentTwin v2](https://arxiv.org/html/2611.12918v2)

§3–4 固定可提出候选的 slot，共用样本比较 oracle 资格和真实提议；条件 top-1 不可当端到端成功。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [EraRAG v3](https://arxiv.org/html/2506.20963v3)

v3 F4–6/F8–9 相同 QA 数据和增量方案的局部反例；不支持任意更新峰值、删除与新鲜度保证。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [Controlled Memory Interference in Continual LLM Agents v2](https://arxiv.org/html/2608.07622v2)

App J 补 target/competing exposure、MRR 与最终读出的不同人口；保持固定现存数据/读入控制和部分外部统计缺项。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [OverReach v2](https://arxiv.org/html/2612.04826v2)

§3–4 分别核独立身份、权限和结果检查，只支持在所测配置都需验证；没有一个控制同时保全部允许调用并阻止全部越界效果，不记录触发步骤。 版本细节见[系统证据](../_sources/daily-20261209/ARXIV_SYSTEMS.md)。

### [RouteUp: Routing-Aligned Upcycling of Diffusion Transformers into Mixture-of-Experts Models for Visual Generation](https://arxiv.org/html/2612.08704v1)

§3–4 固定 active 宽度，分组复用后按条件分阶段解绑。router 对齐只早期有利，独立解绑或同时释放的对照不能替代联合效果；作者 SiT 与少量 T2I 试验不授任意 MoE 或推理速度。

### [OmniDeBERTa: Replacing Modality Towers with One Efficient Encoder that Embeds, Decides and Writes across Text, Images and Speech](https://arxiv.org/html/2612.11176v1)

v1 方法与消融：固定三类模态对应 FFN 非动态路由；中层拟 patch/frame code、上层拟共用嵌入和邻居，masked 建模可提供另一个读口。非 OCR MIEB 和特定内核的速度无法隔离架构、实现与消费范围。

### [VLX-Decide: A System One Model for Multimodal Agents across Digital and Physical Environments](https://arxiv.org/html/2612.11416v1)

v1 §7.1/T5 固定 0.8B 文本模型、三 seed 只比较读出差，在许多候选时效应更明显；另有多模态 MADI 不是同因果消融，选择有效不授任意行动、机器人安全或生产成本。

### [EvoGroup: A Self-Evolving Harness for Group Agents in Shared Contexts](https://arxiv.org/html/2611.03868v2)

v2 §3.3、3.6–3.8 修正 OOD 和过程配置；同输入、模型、预算和并发的 APD 与全轨迹分析限定了局部采证成本，而非所有共享工作区均能靠自演化变稳。

### [Polaris-Mist: Enterprise LLM Data-Loss-Prevention Gateways via Selective Bidirectional Unmasking, Decoupled Risk Calibration, and Reversible Pseudonymization](https://arxiv.org/html/2612.00074v2)

v2 §III-D、V-C 同负例比单阈值和解耦读出；只有作者有限评估人口，不证明真实保密不变量。授权、脱敏及业务效用各自验收，不给绕过或可复制路径。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- 腾讯混元：延续[明确暂停](../_sources/daily-20261204/DISCOVERY.md)，不查官网或替代渠道，只有解除授权才重开；不记作零。Google/FAIR/Qwen Research 与 MiMo：已核可访问官方发布、具名原件及夹窗范围；Google Pubs 及 FAIR 未取得日序、Qwen 动态索引不给可读列表、MiMo 多条缺日期。需要具体 12-08 官方发文记录，或可连续跨窗并显示发布日期的列表快照；只补受影响目录，不重查已验证的发布。
- OpenReview NeurIPS：以 [2026 程序](https://neurips.cc/Conferences/2026/Dates)和[Agents in the Wild 公告](https://agentwild-workshop.github.io/neurips2026/#news)交叉核验；站点把题名与正文公开分开。正式 proceedings 未见 2026 可读卷；具名 OpenReview 原件/API 返回访问挑战。只在取得带公开归属的官方分页记录或具名、确切的作者材料后补回，不以会议议程、171 个题名或颁奖页证明首公开或零命中。
- [Strong Post-Training / 2612.10296v1](https://arxiv.org/abs/2612.10296v1)：11-20 [作者机构榜单](https://intue.ellis.eu/en/news/ellis-institute-tubingen-at-neurips-2026)已链接同题会议对象；[11-23 固定作者数据卡](https://huggingface.co/datasets/laion/MV-FrontLoad-Reasoning-Instruct/resolve/8096153d4639ba464eb2e3ab9787d81ce5e6dd0f/README.md)又载同核心训练及局部消融。较早确切会议正文 [MUnBsYNzes](https://openreview.net/forum?id=MUnBsYNzes) 仍不可读；不称 12-08 首发，也不能从 arXiv 较晚出现推有实质增量。只待同版较早正文、可信公众时间或明确的可验证修订差额。
- Muse Ember 1.1：[具名服务目录](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1:free/endpoints) 的 12-08 created 只说明登记字段；供应商[研究](https://research.meta.ai/blog/muse-ember-1-1)与[开发者页](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1)日期口径不同。缺该版本公开可见时刻或确切服务公告，故不把登记与技术首发/可用性拼成当日事实；取得可界定本窗的直接证据才重开。
- [2612.10224](https://arxiv.org/abs/2612.10224)：本报初查只见 v1；12 月 10 日由本期 IR Replacement 恢复 [v2 原文](https://arxiv.org/html/2612.10224v2)。同序段落、表项、表图说明比较只见摘要改字，没有提供评论所提示的 CASCADE 或运行种子重算证据。精确版本不再受阻；仍只采用不依赖重算的 v1 item 层聚类结论，不发布未证的数值更正。若另有作者具名重算结果，只定点复核受影响的读数。见[核对记录](../_sources/daily-20261210/ARXIV_SYSTEMS.md#去重未入选与恢复边界)。

窗外恢复线索，不重开本日或自动改旧日报：[MiniMax MFlashKV 原公告](https://www.minimax.io/blog/mflashkv-open) 明确北京时间 12-07（并已直链同题作者 PDF），只按前一日定位；[Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) 元数据和 [OpenAI 防御协同发布](https://openai.com/index/vulnerability-response-with-ai/) 官方 RSS 均落北京时间 12-09。官方撤回只用于纠错，见[原始排除记录](../_sources/daily-20261209/ARXIV_MODELS.md#撤回与改判)。

## 6. 复核

复核者：`/root/dec09_audit`（独立非作者）

结论：通过

独立复核逐项核对 99 个家族的日期、准入、证据和 Books 处置，核对 12 个 arXiv 分类的实际检索与止点、机构及按需来源；重点复查早期同题、重要修订、撤回及设计反证，并写后复核 7 个章节和 5 月 5 日撤回更正。8 项附件初审处置已与正文统一或明确标为终态保留。

普通排除分层抽检 8 例：arXiv 领域应用、综述等 4 例（2612.08438、2612.08044、2612.08555、2612.08284），以及 Anthropic 矮行星、Google WMO、OpenAI 客户公告、MiniMax 重复发行工件。未声称复查宽清单全部无关题摘、未公开原件或已暂停来源。外部限制留在 §5，不用于结论。

机器检查：本日报及 5 月 5 日更正的 V3 校验通过，42 项归档窗口测试通过；本日报及三份来源记录的 Markdown、本地链接和锚点检查、`git diff --check` 通过。结构通过不代表实验复现。
