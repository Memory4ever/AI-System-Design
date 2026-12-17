# Daily Research — 2026-12-11

**规范：** V3
**窗口：** 2026-12-10 ～ 2026-12-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:00:01+08:00

## 1. 结论

- **训练：** 动态补采改变保留题目的人口，不一定改变相对的期望更新权重。要把保留率和保留后的梯度相乘。Ch33 已校正旧表述。
- **推理：** 分离 Prefill/Decode 的计算不等于隔离全部 KV 容量。Ch55 用同一 NVLink 域池化余量的受限例子说明新的争用；Ch49 则将旧 FP4 突发误读、当前一个稳态正例和其余仍未证实的配置分开。
- **Agent：** 团队正确率上升可以来自更完整的证据交付。Ch82 分开看发现/传播与条件推理，避免把同一团队的局部改进读成模型能力全面增长。Ch54 区分可安全覆盖的专家槽与预测下次使用后的排序。Ch28 另撤回失去资格的旧证据，不动有效相邻来源。

已归并 118 个不同家族事件（含重要修订），完成 69 项深入审阅、49 项标准审阅；不是分类宽列表原始条数。5 项更新书稿，其余 113 项仅报告；另撤一项旧采纳，不计入本窗候选。本窗独立复核通过；不能据此推断 §5 的未覆盖来源无更新。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Research Index](https://openai.com/research/index/) 与[新闻 RSS](https://openai.com/news/rss.xml) 自 12-10T15:00Z 跨过窗前 12-09T09:00Z；[API changelog](https://developers.openai.com/api/docs/changelog) 已看到 12-06→12-04；[Codex Release Atom](https://github.com/openai/codex/releases.atom) 追及 0.177.0-alpha.2，以具名 tag API 的 `published_at` 归属。 | 已检查 | 年度七月已有 [GPT-5.6 系统卡](https://deploymentsafety.openai.com/gpt-5-6/change-log)，不是本窗新模型。稳定 CLI 0.177.0 `12-11T00:32:06Z`、0.178.0-alpha.1 `12-10T17:31:44Z` 均窗后；alpha.3/4/5/6/7 与 alpha.2.1 落窗，不由 tag 数字或 Atom 更新时间推稳定版生效。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 12-10 两项→12-09 多 Agent 治理；[Apps changelog](https://claude.com/changelog) 12-10 Duet→12-09 CMEK/异步工具等，RSS 入口返回的上沿是 12-05，未用其空缺替代网页；[Platform notes](https://platform.claude.com/docs/en/release-notes/overview#december-10-2026)／[独立订阅](https://platform.claude.com/docs/en/release-notes/feed.xml) 两项具名变更→12-09；[Claude Code Releases API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=10) 从 v2.1.345 窗后跨 v2.1.341 至 v2.1.340 窗前。 | 已检查 | 平台订阅同批 `00:00Z` 只作日级发布旁证；不同产品端的生效条件分开核。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 是选编、上沿 11-29；[DeepMind RSS](https://deepmind.google/blog/rss.xml) 12-10T17:06:40/13:59:25Z→12-08T14:20:38Z，[Google RSS](https://blog.google/rss/) 12-10T23Z→12-09T17Z（本次返回止点）；[Google Research Pubs](https://research.google/pubs/) 为年度筛选，[December 博客](https://research.google/blog/2026/12/) 及 [Gemini API notes](https://aistudio.google.com/docs/changelog#12-10-2026) 12-10→12-08 另查；目标日 Google Cloud [变更索引](https://docs.cloud.google.com/release-notes#December_10_2026) 辅证。 | 受阻 | Google/DeepMind Transcribe 同族官宣跨到北京 12-11；API 日级/模型卡未核早于其公开。论文覆盖缺单日官方编年；以目标日可读原始编年或具名计时作者稿定点恢复。通用 RSS 不能证明窗首约一小时内的通用目录覆盖，DeepMind RSS 则完整跨越。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/) 9/20 可见目录自 12-08 Ember 1.1 到 11-09/11-06；[FAIR Research](https://ai.meta.com/research/) 的 [Publications](https://ai.meta.com/research/publications/) 无可读列表。对 [Muse Spark Open Evaluation Report](https://research.meta.ai/static/muse-spark-open-evaluation-report) 做具名排查。 | 受阻 | 论文索引需目标日可读原件；具名 PDF 封面 `December 9, 2026` 不是可换算的首公开时钟，不按索引抓取日期搬入本窗；要恢复需同版来源的实际公开记录。 |
| SRC-QWEN | 从[登记入口](https://qwenlm.github.io/) 到 [Research](https://qwen.ai/research)；后者抓取无条目；[同域可读快照](https://qwen.ai/research?trk=article-ssr-frontend-pulse_little-text-block) 上沿 11-16→09-20；[QwenCloud model releases](https://docs.qwencloud.com/changelog/models) 上沿 12-09，[Qwen Code API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=10) 核稳定/SDK 并查具名发行。 | 受阻 | v0.29.8 与 SDK 0.1.49 同族落窗；v0.29.9、配套桌面与 SDK 0.1.50 皆 `12-10T17:55Z` 后（北京 12-11）。Research 需目标日可读目录或具名作者原件；前窗 `qwen3.5.9` 空正文仍只在原窗定点恢复。 |
| SRC-DEEPSEEK | [官网 Research & News](https://www.deepseek.com/en/news/) 新闻上沿 09-10→04-24、论文从 06-24 向旧；[API updates](https://api-docs.deepseek.com/updates/) 与 [Harness Releases API](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=5) 上沿 12-05T14:16:33Z→11-28。 | 已检查 | 可见编年均早于本窗；不把其他厂商纳入已发权重视为 DeepSeek 新发布。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 到[更新索引](https://platform.kimi.com/blog/posts/changelog)，[研究](https://www.kimi.com/en/blog/) 及 [Kimi Releases Atom](https://github.com/MoonshotAI/kimi-code/releases.atom) 可见 12-10 多次发行后越过窗前 12-09T11:44Z；逐事件以精确 [Release API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=20) 及具名 tag 核时钟。 | 已检查 | CLI 2.10.0/桌面 1.7.0 同族作版本切片；canary 依 tag 切片，不把 `updated`、分支构建时刻或 GitHub 发布混作 CDN 上线。OpenAI 联合安全公告中的 Moonshot 是另一个机构，不属 MoonshotAI。 |
| SRC-TENCENT-HUNYUAN | 按[已有暂停](../_sources/daily-20261204/DISCOVERY.md)未访问官方、代码仓库或替代路径。 | 受阻 | 不记零；解除暂停后只恢复本窗 Research「全部」及必要具名原件。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 可用原 HTML 卡片由 11-22→08-26；[模型发布](https://docs.z.ai/release-notes/new-released) 上沿 08-26；[ZCode Release API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=5) 11-23→09-24。 | 已检查 | 网页提取失败时核原 HTML，未见本窗具名模型/系统变更，不把未注明年份的 ASR 行归入。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers) 与 [官网 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)：`publish_year=2026,page_token=0,count=20,order_desc=true`，`x-tt-locale=US/CN`、`article_type=1/2`，首批 US 论文 19/139、US 博客 15/22、CN 博客 13/27；上沿原 `PublishDate` 毫秒 `1794585600000`（北京 11-14）、`1795968000000`（11-30）、`1795968000000`（11-30），游标 20 之前已经越过目标日。 [VeOmni](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=4) 0.1.15 在窗前。 | 受阻 | 中文论文 API 报 139 但未给 `sub_article_list`，不能单独证目标日中文目录无新增；要补该语种用实际目标日条目列表或具名中国站作者稿。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[研究](https://ernie.baidu.com/research/) 11-11 Flash Preview→11-09 Evolve→11-05 Flash Base，[ERNIE Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=5) 唯一具名发行 2025-06-30。 | 已检查 | 2025 年 12 月条目不倒置到 2026 年。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) 模型、论文与体验卡无可连续复查的本窗日级记录；[MiMo-Code Release API](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=7) 11-27→09-22/23。 | 受阻 | 需可读目标日研究索引或带日期的具名作者原件；前窗论文及可能二次传播不移动日期。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog) 12-07 MFlashKV→12-05→12-04；[MiniMax Code Research](https://agent.minimax.io/docs/techblog) 上沿 11-05， [Code Release API](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=7) 12-07→10-31， [CLI Release API](https://api.github.com/repos/MiniMax-AI/cli/releases?per_page=7) 12-04→11-10。 | 已检查 | 不从曝光、再分发判断旧 MFlashKV 或 Code 0.8.5 是新事件。 |
| SRC-ARXIV | 官方 12-10 New/Cross/Replacement；[模型、学习、多模态、Agent](../_sources/daily-20261211/ARXIV_MODELS.md)与[系统七分类](../_sources/daily-20261211/ARXIV_SYSTEMS.md)分别记录主题、边界与出处。 | 已检查 | 不宣称全部学科或未公开渠道的召回；重要版本只按受影响论点定点核验。 |
| 补检：[OpenReview NeurIPS 2026](https://openreview.net/group?id=NeurIPS.cc/2026/Conference) | 仅按组委会／日程线索定点检查，不全扫会议。 | 检索受限 | 会议组网页只取到壳层，组委会日程不能证明目标日没有首发正文。若有定日版本或会议原始批次，才定点重开。 |
| 表外：[Unsloth 发布](https://github.com/unslothai/unsloth/releases) | 触发事件仅核具名 beta 与发布 API。 | 已检查 | 无。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude API：Message Batch 处理项追踪](https://platform.claude.com/docs/en/release-notes/overview#opentelemetry-message-batch-spans) | 2026-12-10 | 每次异步批处理尝试可单独追踪；启用内容模式扩大了导出边界；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Gemini Omni 1.1 Flash → 1.2 Flash 自动重路由](https://aistudio.google.com/docs/changelog#12-10-2026) | 2026-12-10 | 旧 API ID 自动转至新模型和新费率；未把新模型的早期首发迁入；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [OpenAI × Moonshot：ChatGPT 分层安全处置](https://openai.com/index/violence-interventions-in-chatgpt/) | 2026-12-10 | 官方将安全处置粒度扩至会话与账户；只核防御性效果边界；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Claude Code 2.1.341](https://github.com/anthropics/claude-code/releases/tag/v2.1.341) | 2026-12-10 | 显式管理设置的生效顺序和沙箱环境凭证边界改变；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Qwen Code 0.29.8](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.8) | 2026-12-10 | 托管 Agent 更新 opt-in 追踪、共享恢复和隔离边界；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Kimi Code 2.10.0 / Desktop 1.7.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.0) | 2026-12-10 | 实验性线程接续与稳定恢复路径分家；canary 不等 CDN 生效；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Codex 0.177.0-alpha.3：审批状态/遥测分账与交接](https://github.com/openai/codex/releases/tag/rust-v0.177.0-alpha.3) | 2026-12-10 | 审批的当前效果、持久化、遥测与 handoff 不再混作一态；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Unsloth v0.1.932-beta：Qwen4 推理路径](https://github.com/unslothai/unsloth/releases/tag/v0.1.932-beta) | 2026-12-10 | 起草输入按训练口径对齐，MTP 深度随分支和上下文调整；2+2+2=6 | 标准完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Claude Duet：接管与跨产品授权边界](https://claude.com/resources/articles/claude-duet-waitlist-lifted) | 2026-12-10 | 浏览器接管与归还、跨产品授权属于新的执行边界；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Claude Enterprise Admin API：项目标签归因](https://platform.claude.com/docs/en/release-notes/overview#admin-api-project-tags) | 2026-12-10 | 新增服务凭证私有项目写标签范围；费用按使用时标签；1+2+2=5 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Google AI Ultra 第三方推理授权试点](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) | 2026-12-10 | 用户向指定第三方仅委派有限推理额度，不转 Gmail/Drive 权限；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Gemini Notebook：多步检索与有限来源配置](https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/) | 2026-12-10 | 检索可禁外部 web；分清已发布控制与产品预告；2+2+2=6 | 深入完成 | 仅报告：当前产品、发行或有限 rollout 证据，不作跨栈长期机制承诺 |
| [Async Attention](https://arxiv.org/html/2612.13771v1) | 2026-12-10 | 让后续 token 消费较早的 attention 结果，使访 KV 的依赖退出当前 decode 关键路径；3+2+2=7 | 深入完成 | 仅报告：Ch17 仍以同一步完整 attention 为基线；延后消费需要训练新模型，研究尚未证明技术可切换到现有权重。 |
| [SeaMem](https://arxiv.org/html/2612.13756v1) | 2026-12-10 | 用原记录 scope 区分可循线索与不可见漏证据，而非只扩大向量召回；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch77），不把局部原型升级为设计默认 |
| [Which Way Does the Bias Go?](https://arxiv.org/html/2612.14065v1) | 2026-12-10 | 二元奖励下不能从 rollout 的 prompt 保留直方图推断更新偏差；3+2+3=8 | 深入完成 | 整合：`TRAIN-GRPO` → [组采样保留率和条件梯度](../../../../books/part-04-training-system/33-grpo.md) |
| [Improving the Improver](https://arxiv.org/html/2612.14010v1) | 2026-12-10 | 固定初始 harness、基座及预算逐代重测改进者，排除更强继承对象造成的“递归改进”假象；3+2+2=7 | 深入完成 | 仅报告：不改 Ch81 单轮评估不等长期增益的基线；保留对 web 工程中‘每代改进能力’的具体反证，不作所有长期循环的否定。 |
| [Learning to Share, Not to Reason](https://arxiv.org/html/2612.15369v1) | 2026-12-10 | 隐藏事实协作把“事实送到人”与“给定事实还能否正确推理”分开验；3+2+2=7 | 深入完成 | 整合：`AGENT-MULTI-AGENT` → [将事实送达与使用事实分开诊断](../../../../books/part-07-agent/82-multi-agent.md) |
| [The Factorization Was the Circuit](https://arxiv.org/html/2612.14046v1) | 2026-12-10 | 频段既是测量，也可单独干预对应 CRT 分支，检验可分解算法而非相关 probe；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch5），不把局部原型升级为设计默认 |
| [From Coupling to Adaptation](https://arxiv.org/html/2612.14222v1) | 2026-12-10 | 固定生成前缀再换“揭哪些位置”和“位置上填什么”的两部分，选点策略不再默认跨模型通用；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch20），不把局部原型升级为设计默认 |
| [Variance-Aware Sequence Policy Optimization](https://arxiv.org/html/2612.14253v1) | 2026-12-10 | 同一组 policy-ratio 的离散程度可分别控制正／负优势的裁剪，不把所有视觉题同幅裁剪；2+1+2=5 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch33），不把局部原型升级为设计默认 |
| [ReaDMi](https://arxiv.org/html/2612.14277v1) | 2026-12-10 | 推理 SFT 的领域／长度混合可按任务联合搜索，不应套同一份长链率；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch27），不把局部原型升级为设计默认 |
| [AtFree](https://arxiv.org/html/2612.14279v1) | 2026-12-10 | 把证据选择移到目标模型 prefill 前，CPU budget 和被删原文是新约束；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch43），不把局部原型升级为设计默认 |
| [Direct Mixture Optimization](https://arxiv.org/html/2612.14712v1) | 2026-12-10 | 随机退出的预测分布是深度条件预测的混合，训练应区分混合似然与各深度 CE 平均；3+2+3=8 | 深入完成 | 仅报告：Ch17 的按深度提前退出仍成立；这里改的是随机退出混合训练目标，迭代与缓存的关系以小模型验证保留。 |
| [Scaling Latent Width](https://arxiv.org/html/2612.14915v1) | 2026-12-10 | 把多假设存在并行的潜状态而不是共享相同轨迹；非单调搜索和单调任务出现相反边界；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch17），不把局部原型升级为设计默认 |
| [CoPE](https://arxiv.org/html/2612.14972v1) | 2026-12-10 | 剪枝目标随已压缩上游和同算子的配对投影改变，不能各层都复原其独立局部输入；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch49），不把局部原型升级为设计默认 |
| [Rule-Constrained On-Policy Distillation](https://arxiv.org/html/2612.15222v1) | 2026-12-10 | 当老师的总判断和自己指定的规则冲突，先投影软目标而非直接蒸馏全部概率；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch29），不把局部原型升级为设计默认 |
| [Let's Fail Step by Step](https://arxiv.org/html/2612.15491v1) | 2026-12-10 | 可用同一老师的可靠负向引导构建对比信号，先验真负向样本确实更坏；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch29），不把局部原型升级为设计默认 |
| [ANIMACT](https://arxiv.org/html/2612.13992v1) | 2026-12-10 | 把角色出现、身份维持和“谁对谁做了动作”作为不同验收轴；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch24），不把局部原型升级为设计默认 |
| [Physical-Action Distillation](https://arxiv.org/html/2612.14407v1) | 2026-12-10 | 跨 VLA 老师蒸馏先对齐物理控制量，不在两份归一化坐标直接配 velocity；3+2+2=7 | 深入完成 | 仅报告：Ch26 执行接口和模型表征的分层不变；保留具体跨老师对照，物理动作一致并不免具身和控制周期对齐。 |
| [Retained-output streaming evaluation](https://arxiv.org/html/2612.14412v1) | 2026-12-10 | 按同一视频时间轴分测“生成文本留在状态后怎样影响下一次读图”与“输出叙述质量”；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch23），不把局部原型升级为设计默认 |
| [BRIDGE](https://arxiv.org/html/2612.14355v1) | 2026-12-10 | 用动作重建训练 VLA 消费示范内的观察与指令，不只复制示范动作；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch26），不把局部原型升级为设计默认 |
| [PAD-WAM](https://arxiv.org/html/2612.14844v1) | 2026-12-10 | 把是否预测未来定为动作之前的受预算路由，而不是每块都买一次仿真；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch25），不把局部原型升级为设计默认 |
| [DAGR-WAM](https://arxiv.org/html/2612.14879v1) | 2026-12-10 | 分阶段解除 action 梯度，不等价于冻结整个视觉 backbone 后再解冻；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch26），不把局部原型升级为设计默认 |
| [Lend Me Your Hands](https://arxiv.org/html/2612.15069v1) | 2026-12-10 | 用相同预训练样本与后训练协议把来源效应与数据规模分开；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch26），不把局部原型升级为设计默认 |
| [Atom-0.5](https://arxiv.org/html/2612.15177v1) | 2026-12-10 | 当前画面不足以判定子任务进度时，历史观测附子任务并以倒带监督破除时间位置捷径；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch26），不把局部原型升级为设计默认 |
| [DejaWorld](https://arxiv.org/html/2612.15199v1) | 2026-12-10 | 同一数值动作跨相机与控制接口语义不同，先以当前装置的动作—观察例子校准预测；3+2+2=7 | 深入完成 | 仅报告：Ch25 仍以状态、动作/约定和结果建模；本方法用上下文估计接口差异，尚不足以替代校准与闭环验证。 |
| [Steer-S1](https://arxiv.org/html/2612.15277v1) | 2026-12-10 | 开放任务理解和低层快速执行之间增加可测量的子任务／目标／路径接口；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch26），不把局部原型升级为设计默认 |
| [WorldScape 3.0](https://arxiv.org/html/2612.15307v1) | 2026-12-10 | 他人或不同视角共享环境时，把确定性仿真的状态所有权和神经渲染的视图分开；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch25），不把局部原型升级为设计默认 |
| [OPSDM](https://arxiv.org/html/2612.14993v1) | 2026-12-10 | 记忆写入的监督随 student 已经写了什么变化，不能反复蒸馏陈旧 prefix；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch77），不把局部原型升级为设计默认 |
| [SearchEvo](https://arxiv.org/html/2612.15230v1) | 2026-12-10 | 把评估 gateway/judge 锁住并记录单层编辑，从而排除靠改判分赢分；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch81），不把局部原型升级为设计默认 |
| [HarnessWorld](https://arxiv.org/html/2612.15249v1) | 2026-12-10 | 学到的编辑效果用于排序多步候选，提交仍要求真实执行，模型不会自己授予验收；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch81），不把局部原型升级为设计默认 |
| [EvoHint](https://arxiv.org/html/2612.15347v1) | 2026-12-10 | 改的是条件建议的训练对象与更新节奏，不把旧提示词当长期正确监督；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch32），不把局部原型升级为设计默认 |
| [EgoExoWM](https://arxiv.org/html/2612.13857v1) | 2026-12-10 | 将可建模的自身动力学与需要学习的环境交互解耦；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch25），不把局部原型升级为设计默认 |
| [Speculative Rendering](https://arxiv.org/html/2612.13933v1) | 2026-12-10 | 并行猜下一环境状态并重用渲染，提交仍由实际状态验证；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch25），不把局部原型升级为设计默认 |
| [RubricShift](https://arxiv.org/html/2612.14003v1) | 2026-12-10 | 让生成结果帮助发现漏测需求，却不能用同一批输出验收新 rubric 的泛化；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch66），不把局部原型升级为设计默认 |
| [DEC-MEM](https://arxiv.org/html/2612.14007v1) | 2026-12-10 | 失败运行的想法和失败根因写为两个对象，避免执行错误造成有效候选永久弃用；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch77），不把局部原型升级为设计默认 |
| [QUASAR](https://arxiv.org/html/2612.14231v1) | 2026-12-10 | 稀疏视频注意力在同一分母下精算关键块、估计剩余块，而非直接丢所有低分块；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch24），不把局部原型升级为设计默认 |
| [How Many Failures Make a Problem Hard?](https://arxiv.org/html/2612.14233v1) | 2026-12-10 | 难题筛选按生成预算与新抽样的残余成功率定义，而不是参考模型只失败过一次；3+2+2=7 | 深入完成 | 仅报告：Ch66 要固定评估人口与采样协议；本条给出特定参考模型的 residual accuracy 读数，不把失败次数定为通用标准。 |
| [Remit](https://arxiv.org/html/2612.14628v1) | 2026-12-10 | 用显式适用义务区分无规则可用与只是没有读到规则；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch79），不把局部原型升级为设计默认 |
| [Finite-Sample Limits of Clone-Invariant AI Evaluation](https://arxiv.org/html/2612.14727v1) | 2026-12-10 | 无噪完整 payoff 矩阵的克隆不变性，不自动保证有限采样榜单估计稳健；3+2+2=7 | 深入完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch66），不把局部原型升级为设计默认 |
| [A2SI](https://arxiv.org/html/2612.14773v1) | 2026-12-10 | 外部效果的权威回证需由应用提供，跨轮 runtime 保 intent identity 而非把成功等同于返回 OK；2+2+2=6 | 标准完成 | 仅报告：保留该实验/理论的具体条件与反侧（Ch78），不把局部原型升级为设计默认 |
| [CATCH](https://arxiv.org/html/2612.15367v1) | 2026-12-10 | 晚来查询前先提交什么仍可读取，成对反事实把留存、找出和状态转行动三个失败面分开；3+2+2=7 | 深入完成 | 仅报告：Ch77 仍按状态可访问与按需召回分层；CATCH 补一个固定 probe 条件的评价切片，不用于给其他工具或状态签名。 |
| [MASED v2](https://arxiv.org/html/2601.03500v2) | 2026-12-10 | 重写基于视觉结构扰动的 evidence decoding，不把对比支路全称相同干预；Ch23；重要修订，不重复评分 | 深入完成 | 仅报告：保留精确修订的证据变更（Ch23）；未覆盖既有有效推导 |
| [Annotator Disagreement v3](https://arxiv.org/html/2604.26360v3) | 2026-12-10 | 纠正目标层惩罚与决策时过滤的可替代性、收敛主张；Ch31；重要修订，不重复评分 | 深入完成 | 仅报告：保留精确修订的证据变更（Ch31）；未覆盖既有有效推导 |
| [ContactFlow v2](https://arxiv.org/html/2607.26579v2) | 2026-12-10 | 增加跨具身留出数据和基线，把“视频预测表征”与“可用于行动选择”拆开核；Ch25；重要修订，不重复评分 | 深入完成 | 仅报告：保留精确修订的证据变更（Ch25）；未覆盖既有有效推导 |
| [ViLFlow v2](https://arxiv.org/html/2611.24240v2) | 2026-12-10 | 新增较大图像 captioning 与视觉反馈消融，分离模型从图像获得的 grounding 与仅改变文本读出；Ch24；重要修订，不重复评分 | 深入完成 | 仅报告：保留精确修订的证据变更（Ch24）；未覆盖既有有效推导 |
| [Two Pitfalls of Block-Replacement Search v3](https://arxiv.org/html/2611.35558v3) | 2026-12-10 | 相同候选池信号可能选好，但更大模型搜集候选的坏代理能先删掉好结构；Ch49；重要修订，不重复评分 | 深入完成 | 仅报告：保留精确修订的证据变更（Ch49）；未覆盖既有有效推导 |
| [Acceptance Rules in Local-First Prompt-Evolution v3](https://arxiv.org/html/2611.40944v3) | 2026-12-10 | 增加验证器故障不对称与低检验力的接受/回退边界；Ch81；重要修订，不重复评分 | 深入完成 | 仅报告：保留精确修订的证据变更（Ch81）；未覆盖既有有效推导 |
| [Newer Is Not Always Better v2](https://arxiv.org/html/2612.11735v2) | 2026-12-10 | 实盘检查点扩展：一阶与二阶历史的配对要验其相对覆盖，一阶更新不单调更近更好；Ch35；重要修订，不重复评分 | 深入完成 | 仅报告：Ch35 已把首步连续性、状态压缩、warm restart 和真实后续验证分开；原生写盘对照保留为新实证，不把保单 moment 设成默认。 |
| [CARTA v1](https://arxiv.org/html/2612.14381v1#S3) | 2026-12-10 | §3.2–3.5/Fig 7：harness 只提交计划并按恢复成本筛 tool result；2+3+2=7 | 深入完成 | 仅报告：Ch56 的 admission/驱逐成本仍成立；预计压缩必须过 prefix 复用检验，该结论依赖 replay 与具体引擎，先作可反驳的个案。 |
| [BiTonic v1](https://arxiv.org/html/2612.13790v1#S3) | 2026-12-10 | §III/Fig 7：动态 NVFP4 payload 和尺度按页写端协同，固定全局尺度避免回写旧项，smoothing 控 range；2+3+2=7 | 深入完成 | 仅报告：不改 Ch49 原生/软件低精度两路径判据；本实现只在给定布局、比较负载与加速器验证，不能代替到达率回归。 |
| [Uvac v1](https://arxiv.org/html/2612.13915v1#S3) | 2026-12-10 | §3：为每 node 编制预测的 CPU sandbox 内存曲线台账，用任务和工具命令提示修正预约；2+3+2=7 | 深入完成 | 仅报告：Ch84 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Analog In-Memory Computing v1](https://arxiv.org/html/2612.13774v1#S3) | 2026-12-10 | §III–V/Table I：七个 0.8–9B 未重新训练 checkpoint、五类器件、1,509 模拟 chip，主要 held-out GSM8K 819 题；2+2+2=6 | 标准完成 | 仅报告：Ch54 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Revolta v1](https://arxiv.org/html/2612.14258v1#S4) | 2026-12-10 | §3–5/Theorem 3：先将 ISA 异步事件变成可检 barrier/数据竞争的偏序图，满足 legality guards 时才从单个代表调度恢复数值表达式；2+2+3=7 | 深入完成 | 仅报告：Ch49 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [StateCake v1](https://arxiv.org/html/2612.14411v1#S3) | 2026-12-10 | §3–4：树上版本 guards 隔离分支；2+3+2=7 | 深入完成 | 仅报告：Ch22 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [UnifiedKV v1](https://arxiv.org/html/2612.15197v1#S4) | 2026-12-10 | §4.3–4.4 Fig 9：计算仍 P/D 分离，放置却共享同 NVLink 域内 P 的余量 HBM；2+3+2=7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` → [计算池物理拆分不要求隔离全部 KV 容量](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Allotrope v1](https://arxiv.org/html/2612.14202v1#S4) | 2026-12-10 | §4–5：策略面给 `(token block, layer group)` 选 format、头/KV/channel 细粒度藏在格式内；2+3+2=7 | 深入完成 | 仅报告：Ch45 保持逻辑缓存与物理表示分离；此原型的统一格式接口未提供多引擎可移植/在线等质量证据。 |
| [Tandem v1](https://arxiv.org/html/2612.14344v1#S4) | 2026-12-10 | §4：router 与实例统一按 uncached prompt 长度／class 权重排序，按完整多步 program 管承载上限、共享 write-back CPU KV 保留，目标是最慢完整 program 而非总体命中率；2+3+2=7 | 深入完成 | 仅报告：Ch56 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [PressureCache v1](https://arxiv.org/html/2612.13943v1#S5) | 2026-12-10 | §5.4–5.6/Table 11–12：检测得到外部 CPU contention、路由被改、尾时延收益是三个不同命题；3+2+2=7 | 深入完成 | 仅报告：Ch56 已区分调度观测与设备运行；此反证进一步限定 host-interference workload，不用一次观测为所有路由层签发阈值。 |
| [Yucca v1](https://arxiv.org/html/2612.14394v1#S6) | 2026-12-10 | §4–6：跨节点 CXL 2.0 pool 承载共享 snapshot，重建/CoW 保留分支隔离；2+3+2=7 | 深入完成 | 仅报告：Ch84 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [TimelyRT v1](https://arxiv.org/html/2612.14413v1#S5) | 2026-12-10 | §4–5：模型数学、带 slice/state 类型的逻辑时刻、硬件约束独立表达，再一同降低为单表 host runtime 和融合 kernel，跨 stream 事件、状态活跃区间与多批流水不再手写两套；2+3+2=7 | 深入完成 | 仅报告：Ch49 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [ShadowSched v1](https://arxiv.org/html/2612.14428v1) | 2026-12-10 | §4–6/Figs 8, 15–18：线上网关同一请求并行喂实际 GPU 和多个 CPU 影子，只有部署策略在影子与实际之间 fidelity 通过才比较候选；2+3+2=7 | 深入完成 | 仅报告：Ch56 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [LigerMoE v1](https://arxiv.org/html/2612.13720v1#S5) | 2026-12-10 | §3–5：持久 CTA 的 warp roles 放在同一执行域重叠专家通信和 GEMM，单边远程访问及预分配对称 buffer 保留 graph replay，不需为每 expert 人为定 token cap；2+3+2=7 | 深入完成 | 仅报告：Ch36 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [KTransformers-FineTune v1](https://arxiv.org/html/2612.13730v1#S3) | 2026-12-10 | CPU expert 直接计算，并用 layout-aware 内存流消除重复转排、skew-tolerant scheduling 平衡聚集负载，剩余 VRAM 可给 LoRA experts；2+3+2=7 | 深入完成 | 仅报告：Ch30 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [MoEWeaver v1](https://arxiv.org/html/2612.13719v1#S4) | 2026-12-10 | §IV–V：专家共享稠密 base 常驻/执行在 GPU；2+2+2=6 | 标准完成 | 仅报告：Ch54 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Armint v1](https://arxiv.org/html/2612.14517v1#S4) | 2026-12-10 | §III–IV/Fig 7/Table II：ARM SME fused INT8 GEMM+dequant、张量按 lifetime 分配 HBM/DDR、shared DDR 归约及跨 die 分组 pipeline；2+2+2=6 | 标准完成 | 仅报告：Ch36 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Rhapsody v1](https://arxiv.org/html/2612.14422v1#S4) | 2026-12-10 | §IV–V Fig 7–8：把 native sparse attention 的算重/状态小 indexer 放 GPU、状态大/选中计算有界 SFA 放计算存储设备，联合索引与 pipeline；2+3+2=7 | 深入完成 | 仅报告：Ch54 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Ferry v1](https://arxiv.org/html/2612.14885v1#S7) | 2026-12-10 | §4–6 把近期 demand 的保留、可被计算遮蔽的预取窗口与无损压缩传输一起估价，共用 GPU frame；2+2+2=6 | 标准完成 | 仅报告：Ch54 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Prism PD routing v1](https://arxiv.org/html/2612.14893v1) | 2026-12-10 | §III–IV/Table I：一次轻量 prefill forward 同时给语义近似与输出长度预测，前者缩小 cache-affinity 查找、后者按需求为异构 KV 容量布置 decoder，保留 aging/backpressure；2+2+2=6 | 标准完成 | 仅报告：Ch56 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Poppins v1](https://arxiv.org/html/2612.15109v1#S4) | 2026-12-10 | §4–8：page-aligned split-plane 保压缩经过 SSD/DRAM/RDMA，到了 HBM 才 GPU 重建 native BF16，serverless 冷起的三种路径由 locality/load scheduler 选择；2+3+2=7 | 深入完成 | 仅报告：Ch70 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [WattDelta v1](https://arxiv.org/html/2612.14635v1#S5) | 2026-12-10 | §2–5：同一板卡的功率控制闭环把先前算子发热/内存耗电和后续 SM clock 关联；3+2+2=7 | 深入完成 | 仅报告：Ch49 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [KFC v1](https://arxiv.org/html/2612.15049v1#S6) | 2026-12-10 | §4–6：编译按 tensor 资源/消费时刻决定异步 stage 数而不是统一加深，HBM–HBF 路径还要管 L2 outstanding/MSHR 与 NAND 持锁；2+2+2=6 | 标准完成 | 仅报告：Ch49 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [LePallas v1](https://arxiv.org/html/2612.14168v1#S7) | 2026-12-10 | §4–7：对 lowered Mosaic MLIR 证明 grid/VMEM/DMA 约束，与各自从 MLIR/JAX reference 翻进同一个 Lean value model 的数值等价分成两条 gate；2+2+2=6 | 深入完成 | 仅报告：Ch49；具体正确性反证触发定点深入，只核定支持的 lowered IR／证明义务，不把证书替代部署验收 |
| [FR-FP4 v1](https://arxiv.org/html/2612.15379v1#S6) | 2026-12-10 | §3–6：量化故障敏感取决于 scale 共享范围，给重尾行较小 group 和较高精度 scale，普通行较粗低位 scale；2+2+2=6 | 标准完成 | 仅报告：Ch49 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Expert Tiering v1](https://arxiv.org/html/2612.15161v1#S5) | 2026-12-10 | §V–VIII：底层物理共享 DRAM 时同专家只留一个驻留副本、SSD miss 读入 GPU 可直接读的注册 host slot，先算当前 resident experts，再算到达者并固定 combine 顺序；2+2+2=6 | 标准完成 | 仅报告：Ch54 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [ELIAS v1](https://arxiv.org/html/2612.13901v1#S4) | 2026-12-10 | §III–IV：边侧 draft 型号不是越大越好，按可用算力、采样接受预测和链路环境选模型，在线再按 workload/通信预算调 draft length，云端 target 批验证；2+2+2=6 | 标准完成 | 仅报告：Ch48 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [NETSTOP v1](https://arxiv.org/html/2612.14117v1#S6) | 2026-12-10 | §IV–VI/Table II：决策可以在边侧推理过程中 stop、继续或交云，代价要包含发送现有推理状态的链路，而不是把 upfront router 的网络视作常数；2+2+2=6 | 标准完成 | 仅报告：Ch56 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [BitExact LLM v1](https://arxiv.org/html/2612.14014v1#S5) | 2026-12-10 | §2–5：为跨支持设备 attestation 主动定义固定点计算、溢出前提与整数采样，再提交可重复 logits 摘要；2+3+2=7 | 深入完成 | 仅报告：Ch66 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [KVBytePack v1](https://arxiv.org/html/2612.14019v1#S3) | 2026-12-10 | §2/Table 1：模型 prefilling 前的序列化 first divergence 可解释缓存断裂，但六项是合成复现、不是生产命中；2+2+2=6 | 标准完成 | 仅报告：Ch45 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [MixLoop v1](https://arxiv.org/html/2612.15467v1#S5) | 2026-12-10 | §4–5：looped LM 把递归 depth 变成可适配的 serving 参数，单一 adapter 不足以补不同深度跳过的有效变换；2+3+2=7 | 深入完成 | 仅报告：Ch17 要分别记录不同执行深度和专化参数；不把同时改 LoRA、训练及运行时后的成绩归给单一循环设计。 |
| [Pylon v1](https://arxiv.org/pdf/2612.14823v1) | 2026-12-10 | 官方精确 PDF §3–6/Figs 14–16：视频保留 GOP/anchor 身份，使不同 QA query 找到相同表示并共用视觉编码；2+3+2=7 | 深入完成 | 仅报告：Ch23 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [ATLAS v1](https://arxiv.org/html/2612.13880v1#S4) | 2026-12-10 | §3–4：把原本针对 dot-product、matrix-vector、matrix-matrix 硬件必须手写的 instantiation/tiling/control 隔离进 native dimensions/composition/storage 的 generator；2+2+2=6 | 标准完成 | 仅报告：Ch49 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Lodger v1](https://arxiv.org/html/2612.14113v1#S6) | 2026-12-10 | §5–6/Table 3：address space 共享≠runtime 看见设备的访问；2+2+2=6 | 标准完成 | 仅报告：Ch54 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [TMerge v1](https://arxiv.org/html/2612.14219v1#S4) | 2026-12-10 | §3–4/Fig 5：agent 并行在隔离 fork 上，发布阶段顺序重放便宜 tool call 校验读视图；2+3+2=7 | 深入完成 | 仅报告：Ch81 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [AaOS v1](https://arxiv.org/html/2612.14107v1#S5) | 2026-12-10 | §3/5.5：把独立于 agent 的 effect reference monitor 做信任边界；2+2+2=6 | 深入完成 | 仅报告：Ch72 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Authorizing Agent Tool Calls on Clean Model State v1](https://arxiv.org/html/2612.15274v1#S4) | 2026-12-10 | §3–5：非可信内容可以被模型用于建议与普通 payload，外部 side effect 的权威参数必须再绑定可信用户/策略；2+2+2=6 | 深入完成 | 仅报告：Ch72 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [GAIT v1](https://arxiv.org/html/2612.14080v1#S7) | 2026-12-10 | §3–7：把承诺目标与连续观察到的行为分开，用 goal-conditioned reference 的 anytime evidence 评价阶段性偏离，而不是让单轮主观判断当硬授权；2+2+2=6 | 深入完成 | 仅报告：Ch66 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [LIRK-Bench v1](https://arxiv.org/html/2612.13986v1) | 2026-12-10 | §2/Table 1 与 held-out 测试：名为 MaxSim 的 kernel 可能在 clamping/accumulation/scale 上定义不同，应先逐实现过其契约的 float64 reference，再比同输入语义的速度和最终 ranking；3+2+2=7 | 深入完成 | 仅报告：Ch76 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Vector Search at Fixed Retrieval Quality v1](https://arxiv.org/html/2612.14076v1#S7) | 2026-12-10 | §3–7/Table 7/App A：由开发集在相同终端 MRR/nDCG 约束选择并冻结 operating point，held-out 不再优化；3+2+2=7 | 深入完成 | 仅报告：Ch76 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [SpreadRAG v1](https://arxiv.org/html/2612.14861v1) | 2026-12-10 | §3–5/Table 1：固定同 corpus/embedding，在同证据数条件按 gold 的 embedding spread 而非仅 passage count 分层；2+2+2=6 | 标准完成 | 仅报告：Ch76 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Beyond Hallucinated References v1](https://arxiv.org/html/2612.14537v1#S5) | 2026-12-10 | §5：同 FEVER/MMLongBench/Error Detection 上比较 fixed RAG 与 iterative tools，观察不可靠有时是无效工具、格式或步数耗尽，而不是检索和 reasoning 都变差；2+2+2=6 | 标准完成 | 仅报告：Ch66 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Layout Complexity Does Not Predict Extraction Loss v1](https://arxiv.org/html/2612.14284v1#S4) | 2026-12-10 | §4/Table 2：先验便宜结构复杂度并没有预测 cheap pdfplumber 相对 Docling 的 word-sequence loss；3+2+2=7 | 深入完成 | 仅报告：Ch23 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [EdgeEnergyBench v1](https://arxiv.org/html/2612.13725v1) | 2026-12-10 | §4–5/App B.2：以设备时钟对齐功耗 trace 和实际推理阶段，异构 SoC/backend 不能以 harness 的单总功耗替代同 workload 的能耗/速度归因；2+2+2=6 | 标准完成 | 仅报告：Ch70 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [GENIE v1](https://arxiv.org/html/2612.15051v1#S5) | 2026-12-10 | §4–5：反馈环在严格 shell 接口约束下产生设计，可信 deterministic scorer/私有案例与 agent 的可编辑工作区、候选代码分离；2+2+2=6 | 标准完成 | 仅报告：Ch81 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [LoRA Scope v1](https://arxiv.org/html/2612.14821v1) | 2026-12-10 | §3–5：与只看参数签名/缩略图的目录相比，匹配 base 输出与 adapter 输出的对照表征定义“adapter 改变了什么”；2+2+2=6 | 标准完成 | 仅报告：Ch59 的此实现与验证切片，不将工作点扩成通用架构结论 |
| [Hopper NVFP4 v3](https://arxiv.org/html/2611.30027v3#S7) | 2026-12-10 | §3/App C.2：旧 BitDecoding 对照 K 反量化只填 32/128 维（其中一段位置不对），故旧计数/速度不能当正确基线实测，作者报告剩余差额属于推断；重要修订，不重复评分 | 深入完成 | 整合：`INFER-TENSORRT-LLM` → [纠正早期比较；引入严格限定的稳态正例](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [DeepInfer-Mac v2](https://arxiv.org/html/2610.36564v2#S6) | 2026-12-10 | §6 Fig 4/Table 4：层循环容量小于 sweep 工作集，LRU 可在下一次复用前逐层淘汰；重要修订，不重复评分 | 深入完成 | 整合：`INFER-GPU-MEMORY` → [区分可淘汰的安全边界与下次访问的排序](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Octopus（Swarm）v2](https://arxiv.org/html/2603.17803v2#S8) | 2026-12-10 | 11 月 15–18 ATC 同题同作者稿，12-10 是 arXiv 的重要 replacement 而非该内容首次出现；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [CodecSight v5](https://arxiv.org/html/2604.06036v5#S6) | 2026-12-10 | 三 VLM、GOP refresh/RoPE 与 joint sparse prefill 已有；重要修订，不重复评分 | 深入完成 | 仅报告：统一 Ch43：固定选择决策的消融检验 prefill 执行收益；不改 Ch23 的视觉表示职责，不重收家族。 |
| [MosaicKV v2](https://arxiv.org/html/2607.00760v2#S6) | 2026-12-10 | v1 已有按 segment 的 two-axis compression/channel+token；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [Justitia v3](https://arxiv.org/html/2510.17015v3#A5) | 2026-12-10 | v2 已有 LLaMA-13B 的 V100 TP 和其他模型的 A100/H800，并不能单独隔离相同模型的 hardware；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [AdaMX v2](https://arxiv.org/html/2608.03867v2#S5) | 2026-12-10 | v1 已有 Llama-3.1-8B 8K/32K RULER KV4 对照，不重列为新增；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [DMI-Lib v2](https://arxiv.org/html/2605.11093v2#S5) | 2026-12-10 | v1 已披露 hook 物化可破 fusion，v2 Appendix A/Table 3 提供同模型 BF16/FP32 逐 hook 的 Q/K 数值隔离、与不被访问的 attention probs 区别；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [CAPMAS v2](https://arxiv.org/html/2609.06500v2) | 2026-12-10 | §VIII/X 比只谈 symmetric attenuation 新增明确 public-key delegation 与 verification 位置的替代模型和开销；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [.OG v2](https://arxiv.org/html/2604.27820v2#S7) | 2026-12-10 | §7/7.9/Table 11 扩展 observable resolver contract，节点/hash/实际送达可在消耗后排查证据；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [vla-hip v2](https://arxiv.org/html/2612.13120v2#S2) | 2026-12-10 | §1–2 修正 FlashRT 并非只有 CUDA：已有 CDNA/RDNA 的 ROCm，稿件列 gfx1151 等适用范围；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [Cartridges at Scale v2](https://arxiv.org/html/2606.04557v2#S4) | 2026-12-10 | §4 Model Scale/Table 5/App J：v1 全试验单模型尺寸；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |
| [Proxifield v2](https://arxiv.org/html/2609.20889v2#S5) | 2026-12-10 | §5 RQ3 提供纠正后的对照数值（同 q=.8、25个 agents 的 DSSE 仿真，Proxifield/Shared Context 每100次搜索的独立格由 v1 52/9 改为 v2 53/6），叙事从其余方法“collapse”收窄为较低；重要修订，不重复评分 | 深入完成 | 仅报告：以本修订的精确验证配置收窄证据；保持章节基线 |

## 4. 证据与知识整合

机构发布只证明所披露的产品/版本行为；论文数据是作者实验或给定假设下的推导，不是项目复现。书稿只采用足以更改具体设计判断的证据，版本事实和不能独立归因的局部增益留在本节。

### [Claude API：Message Batch 处理项追踪](https://platform.claude.com/docs/en/release-notes/overview#opentelemetry-message-batch-spans)

每次异步批处理尝试可单独追踪；启用内容模式扩大了导出边界。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（已有 Full content 配置的提示词、最终回复和工具内容进入新增批处理导出面）

### [Gemini Omni 1.1 Flash → 1.2 Flash 自动重路由](https://aistudio.google.com/docs/changelog#12-10-2026)

旧 API ID 自动转至新模型和新费率；未把新模型的早期首发迁入。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（旧 ID 仍可请求但模型、费率变更）

### [OpenAI × Moonshot：ChatGPT 分层安全处置](https://openai.com/index/violence-interventions-in-chatgpt/)

官方将安全处置粒度扩至会话与账户；只核防御性效果边界。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（实际安全处置粒度新增）

### [Claude Code 2.1.341](https://github.com/anthropics/claude-code/releases/tag/v2.1.341)

显式管理设置的生效顺序和沙箱环境凭证边界改变。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（管理默认模式和沙箱凭证范围变化）

### [Qwen Code 0.29.8](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.8)

托管 Agent 更新 opt-in 追踪、共享恢复和隔离边界。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（Hosted 运行新增内容遥测面、共享 daemon 恢复和隔离正确性）

### [Kimi Code 2.10.0 / Desktop 1.7.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.0)

实验性线程接续与稳定恢复路径分家；canary 不等 CDN 生效。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（实验工具接口和稳定 session 查找合同变化）

### [Codex 0.177.0-alpha.3：审批状态/遥测分账与交接](https://github.com/openai/codex/releases/tag/rust-v0.177.0-alpha.3)

审批的当前效果、持久化、遥测与 handoff 不再混作一态。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（网络批准决策与持久策略/遥测的正确性变化）

### [Unsloth v0.1.932-beta：Qwen4 推理路径](https://github.com/unslothai/unsloth/releases/tag/v0.1.932-beta)

起草输入按训练口径对齐，MTP 深度随分支和上下文调整。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。局部运行策略调整，不外推作者测试。

### [Claude Duet：接管与跨产品授权边界](https://claude.com/resources/articles/claude-duet-waitlist-lifted)

浏览器接管与归还、跨产品授权属于新的执行边界。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（审批路径和人机控制范围变更，不因退出 preview 本身）

### [Claude Enterprise Admin API：项目标签归因](https://platform.claude.com/docs/en/release-notes/overview#admin-api-project-tags)

新增服务凭证私有项目写标签范围；费用按使用时标签。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（新增 org 级服务凭证对私有项目标签的具体写域，不把普通报表功能升级为安全例外）

### [Google AI Ultra 第三方推理授权试点](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)

用户向指定第三方仅委派有限推理额度，不转 Gmail/Drive 权限。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。深入（个人订阅授权给外部运行时的新资源和权限边界）

### [Gemini Notebook：多步检索与有限来源配置](https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/)

检索可禁外部 web；分清已发布控制与产品预告。原件位置、版本时钟、取舍及限制见[机构与工程证据](../_sources/daily-20261211/INSTITUTIONS.md)。只核对应控制或兼容边界。

### [Async Attention](https://arxiv.org/html/2612.13771v1)

§§3.1–3.6 将同步层依赖改写为跨步缓冲，GPU 上可并行或跨相邻 token 合批，也可卸载 CPU 稀疏检索。同一 token 的结果不能原样延后替换既有权重：需要按新架构训练，并复核层选择、采用迟到结果的质量和 CPU/OFFLOAD 预算。§4 B200/双 EPYC 下有实测与分析模型两类读数，核心结论是 attention 子路径、不是线上 E2E；不加速 prefill、索引、序列并行训练，未建多租户结论。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [SeaMem](https://arxiv.org/html/2612.13756v1)

Fig 2–3 预划 Owner 为只读证据域，Planner 追踪显式跨域线索，无线索时用固定范围扫描补洞；记录不被摘要替代。Tables 2–5 同 backbone/题目对比原历史、RAG、消融，优势主要在事实合并任务，未证明对开放记忆全面胜出；scope 划分及分配仍费构建与读预算。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Which Way Does the Bias Go?](https://arxiv.org/html/2612.14065v1)

Methods 与 Implied objectives：在当前策略独立生成、组均值中心化且动态补采样的假设下，非同奖组的保留概率与其条件梯度相乘，原估计器只差全局系数；不等价于宣称原估计器无偏。Stopped-sum 等正负均出现并使用可预测 baseline，无 cap 的对应目标是 `logit(p)-p`；有限 cap 弱化极端任务，避免无界成本。Qwen2.5-Math-1.5B 等 rollout 预算和固定组消融显示 baseline 本身贡献不小；不能推广到任意奖励或 replay。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Improving the Improver](https://arxiv.org/html/2612.14010v1)

§3.4/§5 将 creator 从共享的起点再派生 executor，和只看长期继承 executor 的终点分数分别计；三组搜索任务与三基座中可过起点但跨代不稳定。关键限制是网站任务及可编辑 harness 选择；不外推其它任务不存在递归增益。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Learning to Share, Not to Reason](https://arxiv.org/html/2612.15369v1)

§§3–5/附录 B：4B + LoRA，两条独立训练谱系、四代，按可用事实量分解群体命中；同域 hidden-profile 小题上读到事实的分布持续变，固定事实量的准确率未检出同样变化。旧轨迹训练对照主要丢失传播表现；不要将分层相关当固定事实身份的因果，更不能认定任意 agent 的推理不变。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [The Factorization Was the Circuit](https://arxiv.org/html/2612.14046v1)

§§3–6 在 25 个单层无 LN 小 Transformer 的模幂任务验证：残数流在 MLP 分开、unembedding 合成，对预期频带消融和旋转得到可预测的局部作用。仅此可算数设置，不能由频谱读数推出任意语言任务机制。普通方法检查止于干预与对照。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [From Coupling to Adaptation](https://arxiv.org/html/2612.14222v1)

Table 1–2 / Fig 2–3：6 schedulers、3 masked diffusion LMs、4任务、多个步数下名次不稳定；语法用真值误差验证代理，真实任务比较共享轨迹的机制干预。先读少数轨迹再择一仍会花预算，结果限测试任务和最多 512 生成 token，不是 factuality 指标。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Variance-Aware Sequence Policy Optimization](https://arxiv.org/html/2612.14253v1)

Method 1–3 与 Ablations：按组估计 ratio dispersion，高方差时放宽正优势上限并收窄负优势侧的裁剪宽度；在 Qwen3-VL 2B/8B 数学视觉任务对静态 GRPO/DAPO/GSPO 做配置比较。估计器噪声和裁剪超参本身有成本，未证明离散程度等同可解难度或普适安全界。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [ReaDMi](https://arxiv.org/html/2612.14277v1)

§4 Tables 1–3 / Fig 4：离散属性因子化、代理训练后回归验证 loss、面向目标选配比；在 OpenThoughts-3/Qwen 7B→14B/32B 有部分迁移，回归需要大量代理训练与可靠 tag；不支持任一新数据源或评估集的最佳全局配方。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [AtFree](https://arxiv.org/html/2612.14279v1)

§3 Fig 2–3/Table 2–3：先高召回 chunk 池，再根据已选证据选互补 span 并按原序送入模型；对同质量区间报告 E2E TTFT（含 CPU），另外测试固定 token budget 消融。依赖证据局部性、任务不需要逐字完整原文，不等同 KV pruning 或跨负载 SLA。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Direct Mixture Optimization](https://arxiv.org/html/2612.14712v1)

Fig 1、Tables 1–3 与确切 cache completion：混合似然对目标 token 概率先求和再取负对数，不是先各取负对数再加权；浅层抽样退出后异步补齐历次 KV 才保原分布，提前复用近似不保证一致。80M/135M 两类小模型对照支持目标差别，未证明大规模与通用调度性能。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Scaling Latent Width](https://arxiv.org/html/2612.14915v1)

§§3–5 Tables 2–3/Fig 3：共享块更新隔离 slots，跨 slot workspace 才通信，局部读出求解。小型合成 CSP 同算力分布下可优于加深；PathStar 能用单轨持续推进时增加 slots 可能塌到同态，不能外推通用 CoT 或线上成本。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [CoPE](https://arxiv.org/html/2612.14972v1)

Tables 1–3 与局限：dense/逐步剪枝双流估残差，先剪配对一端后给另一端改目标与曲率；用同稀疏率 OPT/LLaMA 和三 solver 对照校准输出损失。QK 用未 mask 的 softmax 前代理、校准增量成本非零；未实测相同引擎服务加速。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Rule-Constrained On-Policy Distillation](https://arxiv.org/html/2612.15222v1)

Fig 2–3/Table 3 区分直接混标签、全都预测规则与只修冲突的投影；训练时教师另作规则探针，服务时 student 看原题；多 seed 三任务的结果不保证规则正确、解释可靠或安全授权。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Let's Fail Step by Step](https://arxiv.org/html/2612.15491v1)

§2–4：base teacher 与负向变体的 log-prob 差替代额外任务 RL 老师，学生仍做优化。数学任务与引导消融只支持局部好处，SSR 关联收敛胜率有 margin、支持集/KL 假设；推理误差与可靠性需分别测。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [ANIMACT](https://arxiv.org/html/2612.13992v1)

§§2–4：同故事六系统与人工角色／交互标注对读，多参考下出现不等于绑定保持；AI judge 聚合层与单样本一致性差异明显，不能替代人工逐条验收，不把对特定动画风格的排名推广。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Physical-Action Distillation](https://arxiv.org/html/2612.14407v1)

§§3.2–3.3/§4：在混合访问分布查老师实际动作，由 student 自己定义坐标和 flow target；相同行为策略在不同归一化中中间向量不同。LIBERO-Long 和表 2 转移条件下有效，需执行口径/自由度与时序可对齐，并另用通用 demo 保旧能力；非安全验证或任意机器人迁移。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Retained-output streaming evaluation](https://arxiv.org/html/2612.14412v1)

§§3–5：临时 probe 后恢复查询前状态，和原始叙述不交叉写入；同 token 的人工 transcript 对照排除文本量唯一解释，ROCD 限制过度依赖 retained output 的候选。只测试 COIN 与选定 streaming 模型，不等同真实世界记忆擦除。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [BRIDGE](https://arxiv.org/html/2612.14355v1)

§§3–5：DARE 禁掉对目标动作 token 的直接读取；保留 query，依次破坏示范观察、指令、动作，同任务划分比较适配新任务。比参数微调少单任务更新，但在线要提供可用演示，识别绑定不证明通用闭环安全。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [PAD-WAM](https://arxiv.org/html/2612.14844v1)

§§3–4：按当前特征先分 predictive/direct，混合轨迹共用回报并由 predictive 蒸馏 direct；和 always-predict Fast-WAM-IDM 比验证延迟与同框架成功率。门控可因视野或新任务误开误关；模拟和两实物场景不等安全控制结论。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [DAGR-WAM](https://arxiv.org/html/2612.14879v1)

§§3、5–6：早期视觉预测仍可适应环境，阻止 action loss 改 backbone，但允许训练 action policy；再放开 joint。与完全冻结、缩放和 ramp 的对照显示时序重要；结果限多项 ImageWAM 实验，不能指定所有 WAM 的固定等待步数。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Lend Me Your Hands](https://arxiv.org/html/2612.15069v1)

§§3–5：对照动作参考系、手到机器人关节监督、仅视频及相机因素，然后按相同样本数对比人类第一视角和 robot pretrain；双方都接同类机器人后训练，不能写成无需机器人数据。耗时、样本与小时不能互换。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Atom-0.5](https://arxiv.org/html/2612.15177v1)

§§4–6：持续训练混合历史数据；独立视频/动作专家以 masked joint attention 交换；显式历史记忆与 Progress Head/动作分支的神经历史分开，倒带仅监督进度。模拟和部分真机差异受数据筛选/训练整体组合影响，倒带不是环境真正可逆，进度估计不就是可授权动作。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [DejaWorld](https://arxiv.org/html/2612.15199v1)

§§3–4 学会选择与查询有关的 grounding 片段，部署积累后仅改变输入上下文；视觉策略用预测比较候选动作，并不是控制器绕过实时观测。数据相关性与反馈延迟仍限制到新具身环境，不能由预测好推断控制安全。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Steer-S1](https://arxiv.org/html/2612.15277v1)

§§3.1–3.5/§4：用指令、框及末端路径把异构 demo 对齐，VLM 只供 guidance、WAM 联合预测轨迹及进度并执行。和直接 VLM 控制有指标对照，但需检查指导错误、规划时延和失败恢复，局部真机不证明任意环境。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [WorldScape 3.0](https://arxiv.org/html/2612.15307v1)

§§3–5：可版本化白盒场景更新守门，统一 simulation 底层状态，视图并行渲染。演示与系统链路只证明可做的一类场景；没有开放世界物理一致性和交易语义保证，不把视频像真当编辑生效。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [OPSDM](https://arxiv.org/html/2612.14993v1)

Method: Online Student Replay/Privileged Information：离线 teacher 利用历史冲突与后续问题合成逐 chunk 反馈；训练以 student 当前 causal prefix 回放。对照个性化记忆集合，后续真查询在部署不可见、训练回放有额外预算，不等于线上有未来信息。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [SearchEvo](https://arxiv.org/html/2612.15230v1)

§§4–6：只在练习题改 harness 执行层，逐个改动、验证门和账本；冻结基座与不更换 harness 迁移检验相结合。开放搜索 benchmark 的对比仍受实际网站、预算、judge 可复现性限制，不能说明逐代改进者能力提高。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [HarnessWorld](https://arxiv.org/html/2612.15249v1)

§§3.2–3.4/§4：模拟后续编辑路径，但只实测首编辑，按真实接受／拒绝轨迹更新预测器。AppWorld 与 ScienceWorld 是 harness 编辑实验环境，结论不是 AI for Science 应用进展；历史分布变化及漏探索是真实限制，GPU 小时收益不能脱离整链路配置。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [EvoHint](https://arxiv.org/html/2612.15347v1)

§§3–5：从同题 fresh rollouts 回传给生成器，提示记忆按结果更新，agent 与生成器交替学习。对照去掉记忆/不看尝试，仍消耗多轮 rollouts 并依赖局部奖励，不能宣称线上自动验证或普遍泛化。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [EgoExoWM](https://arxiv.org/html/2612.13857v1)

§3–4：显式 ego model 预测控制后的本体状态，交互模型以其为条件，MPC 消费两者的预测；OGBench Cube/Scene 和控制器变化对照支持该设备下的划分。不保证复杂本体可由小模型准确描述，也不免部署时的环境状态误差。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Speculative Rendering](https://arxiv.org/html/2612.13933v1)

§§3–4/Fig 5 旧路径逐步 planner→render 串行；新路径先渲染、实态偏差超过阈值改回原路径。WorldEngine/AutoVLA 作者实验区分延迟和策略回报；不是像素严格等价，剧烈动作／长期外推时回退增多，也不授真实驾驶安全。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [RubricShift](https://arxiv.org/html/2612.14003v1)

§§2–4 限同一任务输出盲 rubric 后加 criteria，观察人工最终排序多是打破平手。没有花相同时间但保持盲态的人工补写对照；看过的 A/B 上的改进要与未见的样本 C 分开，C 不是新提示。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [DEC-MEM](https://arxiv.org/html/2612.14007v1)

§§4–5 用有限 counterfactual probes 产生可追查的原因才写、读取时恢复疑似混杂项；对照的是机器学习工程 Agent 记忆机制，不把定位标签视作正式因果证明。额外试验消耗预算，失败归因和再试条件仍需外部验证。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [QUASAR](https://arxiv.org/html/2612.14231v1)

§3.1–3.3 与对照：按当前 query 选块、用 K/V 摘要恢复近似贡献；条件候选域未涵盖的块不受“默认恢复”保护。Wan 等工作点有局部质量／成本比较，误差界仍依赖统计离散和近似质量，不授所有 mask 或视频分布。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [How Many Failures Make a Problem Hard?](https://arxiv.org/html/2612.14233v1)

§§2–4：残余成功率等同 pass 曲线的离散 hazard；对同温度、输出预算和独立 attempts 复验，缩短筛选生成长度会放过预算增加后变易的题。规则必须随模型/题池重标定，小目标受罕见可解题与截断影响；不提供普适尝试数。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Remit](https://arxiv.org/html/2612.14628v1)

§§III–V：静态分析/人工复核对技能交互和规则建立 evidence links，“不受管”要求每条已提取规则均不适用。20 个技能阅答评价不证明模型抽取完整，手工建模用例不保证真实 runtime 安全。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Finite-Sample Limits of Clone-Invariant AI Evaluation](https://arxiv.org/html/2612.14727v1)

§3 三固定模型也有非一致连续情形；§4 划分同一真实对战日志为 disjoint aliases 检验评级敏感性。限制是采样条件、相似博弈和低信噪；不把 Elo 解释成普遍稳健，不等同证明所有评级失效。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [A2SI](https://arxiv.org/html/2612.14773v1)

§§3–5 API Provider/ledger/admission/readback 分工；六应用的可用性和受控故障证据，完整控制面拒绝任务带来明确成本。孤立脚本并非等价事务；不保证未适配资源、并发编辑和所有未知结果。仅防御视角。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [CATCH](https://arxiv.org/html/2612.15367v1)

The CATCH-Compose Construct / Access Envelopes：成对改变一份必要事件，两个变体的状态和动作都对才计分；晚来查询和访问权限是比较条件，不把预知 query 后原文检索和纯压缩混合。局部任务材料及来源分层，不证明所有在线工具行动。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [MASED v2](https://arxiv.org/html/2601.03500v2)

§3–4 读取多尺度结构对比与特定 VLM 的 hallucination 对照，负支路削弱结构可能同时删真实细节；证据限视觉判别/对象评估集。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Annotator Disagreement v3](https://arxiv.org/html/2604.26360v3)

§§4–5 与预注册回归：传播进 Bellman backup 才让早前的状态重估未来陷阱；决策层过滤只改当前动作。在有信息量的模型上能成立，预注册有失败、实际比较中加权收益未达可检条件，旧 MuJoCo 移除。不是通用 RLHF 安全。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [ContactFlow v2](https://arxiv.org/html/2607.26579v2)

§§3.2/4.1–4.2 接触／物体权重表征及 OSCAR、ATI 等对照，新增 ContactFlow-335K、留出与动作 rank；不把接触描述当具身无关执行接口或长期真实控制保证。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [ViLFlow v2](https://arxiv.org/html/2611.24240v2)

§§4.5/5.2 动态视觉条件、text feedback 与 retrieval-based draft 分开验证，受限模型、任务与长度；并行 latent 不直接等同自回归同分布。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Two Pitfalls of Block-Replacement Search v3](https://arxiv.org/html/2611.35558v3)

§§4.4–4.6 与 Tables 6/8：Llama-3.2-3B 预注册、较大模型对照及 clipped surrogate 分开考察池生成和池内排名。不同超参或指标相近并不证明同预算可选到同解，不能把寻找候选的缩池损失归给终选。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Acceptance Rules in Local-First Prompt-Evolution v3](https://arxiv.org/html/2611.40944v3)

§4 与 §6 预注册对照：同 fixture 配对可帮助对比，candidate-only 故障可造成反向结论；异质任务中严格逐轮统计门可能拒绝真实但不均匀改进。小样本本地实验与充分条件不能充自动上线许可。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [Newer Is Not Always Better v2](https://arxiv.org/html/2612.11735v2)

§§2–5/Table 1/Fig 6：固定权重／时钟对照历史错配，另用原生 OLMo-2 1B/7B 真实写盘及反复恢复验证保 v 重建 m 的局部代价；闭环损失不由一步共享梯度界推出，不能用短程 NLL 代训练轨迹或所有优化器。 见[ARXIV_MODELS](../_sources/daily-20261211/ARXIV_MODELS.md)。

### [CARTA v1](https://arxiv.org/html/2612.14381v1#S3)

§3.2–3.5/Fig 7：harness 只提交计划并按恢复成本筛 tool result；runtime 在真正 lookup 时才批准不损失可复用 prefix 的编辑，队列中掉 cache 时以实际边界重判。调度对 idle 用预计压缩量、对 queued/running 用全量，eviction 排序则取预计长期释放量/需重 prefill 的 token。§5/Figs 9–12：同一改造 vLLM 上，RTX PRO 6000 96GB、Qwen3.5-9B/27B、119条 SWE 轨迹的五个配对 seeds；相较 Concur，在紧 KV pool 提升 14–32% request throughput，9B 23.6GiB 时只剩 3%。另 49 个 SWE-bench Verified task 的 106 continuations（不是独立全任务 rollout）测得累计上下文 token -36%，resolution 71.7% 对 72.6%。分支共用的工具结果可能阻止计划兑现，相关回放用独立合成 token，不能承诺共享前缀负载、模型质量或生产 SLO。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [BiTonic v1](https://arxiv.org/html/2612.13790v1#S3)

§III/Fig 7：动态 NVFP4 payload 和尺度按页写端协同，固定全局尺度避免回写旧项，smoothing 控 range；寄存器近似重建后在 FP8 Tensor Core 路径消费，列式 softmax/warpgroup 布局处理 GQA 的 M tile 空位。§IV-C: H100 PCIe 80GB、vLLM、固定 2048 input/6144 output、五次重复，B=256 时对相同 NVFP4 存储的 FlashInfer FA2 峰值输出吞吐 1.36–1.53×，比 BF16 storage 更高的对照同时混入容量差；不是同 workload 的持续到达率 SLO。§IV-D 六任务均值相对 BF16 有模型退化（Qwen3-8B −0.29 pp、Qwen3-30B-A3B −0.60 pp）。不从近似重建或平均分推出任意长上下文与服务等价。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Uvac v1](https://arxiv.org/html/2612.13915v1#S3)

§3：为每 node 编制预测的 CPU sandbox 内存曲线台账，用任务和工具命令提示修正预约；超过即时安全余量先 hold 命令，turn 之间可释放 sandbox 内存，deadline/slack 还同时管 CPU 争抢。§5 Fig 9/10/14：5 workloads 的 5× turn deadline 条件，相对 Task-P95+Suspend+SLO 平均 +43% under-SLO 吞吐；P99 在 ADE/Terminal-Bench 仍更高，超过十 worker 是模拟。Fig 10(c)/Table 2：注入 25% 预测误差时 safeguards 将 OOM kill 从 1,233 降至 46，而非零；不能外推生产节点资源保证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Analog In-Memory Computing v1](https://arxiv.org/html/2612.13774v1#S3)

§III–V/Table I：七个 0.8–9B 未重新训练 checkpoint、五类器件、1,509 模拟 chip，主要 held-out GSM8K 819 题；将预注册 per-access noise 剂量曲线与相同量化的数字 twin 区分，充分 converter 精度后 ≥2B 模型出现陡降，但同规模阈值不同、0.8B 首先撞 fixed-point 边界；PCM 漂移即使修平均导电量仍可能噪声越界；流畅终止也可能答错。跨器件阈值判别一部分属探索，真实 silicon 接口、电能、泛化需另证，仅报告模拟边界。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Revolta v1](https://arxiv.org/html/2612.14258v1#S4)

§3–5/Theorem 3：先将 ISA 异步事件变成可检 barrier/数据竞争的偏序图，满足 legality guards 时才从单个代表调度恢复数值表达式；fast canonicalization 证精确同一，适用的近似式另由 Lean 给误差界。§7 用 PTX/Blackwell、CDNA4 gfx950、Trainium NKI.ISA 的 841 个作者所选 kernel，fused GEMM 72/72 验证；不要把通过率、检测出的 kernel 問题或检查模型覆盖外推为全库认证。落点是执行合法性证据与数值证据分开，任何 ISA guard 或 shape 变更均触发重新验证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [StateCake v1](https://arxiv.org/html/2612.14411v1#S3)

§3–4：树上版本 guards 隔离分支；稀疏更新用行级 COW/overlay，dense recurrence 改成 append transition log、公共前缀折叠成 checkpoint，由已校准 planner 选时间/内存方案。§6/Table 2：单 RTX 4090 24GB 为主、H100 NVL 94GB复验，稀疏 SDM/FwPKM 的 synthetic/NIAH trace、dense GDN/GLA 与 PG-19；SDM 相比原 kernel bitwise，但 dense 只对 FP64 reference 在相对误差内。与 full copy、单层 COW 或特化 dense 实现分开；不能从最大 branch-state 下降外推任意模型的端到端吞吐。建议核现有 fork/rollback 论点。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [UnifiedKV v1](https://arxiv.org/html/2612.15197v1#S4)

§4.3–4.4 Fig 9：计算仍 P/D 分离，放置却共享同 NVLink 域内 P 的余量 HBM。热 page 留 D、冷 miss token 逐条回拉并进小 token buffer，热度稳定后才提升整页；本地 partial attention 遮蔽拉取，合并时复用归一统计，TP MLA 再用 multicast 降重复出口流量。§6/Figs 10–13：32 H20-3e，DeepSeek-V3.2/GLM-5.1/Mistral-Large-4 的 native sparse FP8 KV 和作者长轨迹，峰值 SLO goodput 对同拓扑无池化 TP4 1.62–2.22×、对 DP8 1.49–1.77×、对 HiSparse 1.51–1.70×；远端延迟仍必须被本地窗口覆盖，池化也受 prefill 同时争用/调度准入限制，不证跨 RoCE 等价或 dense 通用。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Allotrope v1](https://arxiv.org/html/2612.14202v1#S4)

§4–5：策略面给 `(token block, layer group)` 选 format、头/KV/channel 细粒度藏在格式内；`observe/convert` 异步，源绑定仍有效时在 step 边界发布已准备的映射；格式 DAG 只能向不增精度的一侧，释放源页后不能反向复原。§7/Figs 8–9/Table 3：vLLM/SGLang，4× H100 80GB Llama-3.3-70B TP4、RTX PRO 6000 Qwen3-32B-FP8，610 个长 Codex 轨迹回放与独立 BFCL/LongBench greedy；不是任意混精组合的质量等价。建议区分异步准备、发布、旧读者释放，不把格式族注册误当成实际可组合性保证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Tandem v1](https://arxiv.org/html/2612.14344v1#S4)

§4：router 与实例统一按 uncached prompt 长度／class 权重排序，按完整多步 program 管承载上限、共享 write-back CPU KV 保留，目标是最慢完整 program 而非总体命中率。§6 两个 coding agent 轨迹、Llama-3.1-8B/Qwen3-30B-A3B、2× H100 NVL，按相同 CPU KV budget 对照 vLLM/ThunderAgent/MORI；高并发 max completion 时间相对各最佳基线下降 1.8–4.9×；不将有限 cohort 的最大值当在线通用尾延迟 SLO，premium 不是严格优先。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [PressureCache v1](https://arxiv.org/html/2612.13943v1#S5)

§5.4–5.6/Table 11–12：检测得到外部 CPU contention、路由被改、尾时延收益是三个不同命题。320 runs、169,908 requests；CPU 压力影响 16.7–30.0% 选择，但四个主比较仅一个按预设判据确认 P95 改善。关闭门控的等价策略即使用同 seed，Qwen2.5-7B/Mistral-7B P95 相对 SD 3.6%/12.5%。仅同一 node 两实例与 synthetic repeated-prefix，未隔离每种变异来源，不证 GPU/多节点；可用作先估仪器/策略同配置噪声再声称小收益的设计反例。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Yucca v1](https://arxiv.org/html/2612.14394v1#S6)

§4–6：跨节点 CXL 2.0 pool 承载共享 snapshot，重建/CoW 保留分支隔离；dirty 线刷写和并行恢复 KVM/EPT 竞争仍需支付。Fig 12：两台 Xeon/CXL shared pool，8 个 SWE-bench task、每任务 25 个 best-of-four，固定同一 immutable action tree 回放且各方法加同一 model path，E2E 对 CXL diff snapshot 几何均值 1.29×（对 E2B diff storage 2.46×）；不推出主动分支搜索质量、一般网络/硬件收益或隔离认证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [TimelyRT v1](https://arxiv.org/html/2612.14413v1#S5)

§4–5：模型数学、带 slice/state 类型的逻辑时刻、硬件约束独立表达，再一同降低为单表 host runtime 和融合 kernel，跨 stream 事件、状态活跃区间与多批流水不再手写两套；静态 readiness/slice 规则只在形式化接口和支持操作域内成立。§7/Table 2：H100/A100/4090，BF16 dense/MoE/Qwen3.5 hybrid、ShareGPT/Prefix-Agent；有明显 hybrid 首字收益，但 dense 与成熟后端差异小（dense 8B / ShareGPT TPOT 是 latency 比，vLLM 对照慢 18%，SGLang 对照低 9%），说明可移植选项而不是普遍提速。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [ShadowSched v1](https://arxiv.org/html/2612.14428v1)

§4–6/Figs 8, 15–18：线上网关同一请求并行喂实际 GPU 和多个 CPU 影子，只有部署策略在影子与实际之间 fidelity 通过才比较候选；作者该运行用六小时内 5min mean TTFT MAPE≤8% 检验拟合，候选上线仍经过真实 canary（不是通用阈值），而不是用模拟结果发生产承诺。百炼四代表集群每组7–12日、GPU规模数百至数千；Qwen3.8-Max 某日 P99误差约18%，短 burst 排队与升级后模型漂移须重校；候选影子效应和真实 canary 降幅不是同一指标。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [LigerMoE v1](https://arxiv.org/html/2612.13720v1#S5)

§3–5：持久 CTA 的 warp roles 放在同一执行域重叠专家通信和 GEMM，单边远程访问及预分配对称 buffer 保留 graph replay，不需为每 expert 人为定 token cap。Qwen3-30B-A3B 相同环境对 Comet/TE/FlashMoE；8×H100 BF16/OpenWebText/4K/global batch 512 的 500 step，较 Megatron default step −57%，较 TE 约 −17%；融合路径保留 FP32 中间值，跨基线训练失配不能全归到重叠，短程 loss 非最终质量。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [KTransformers-FineTune v1](https://arxiv.org/html/2612.13730v1#S3)

§3–5：CPU 不只是显存外仓库；CPU expert 直接计算，并用 layout-aware 内存流消除重复转排、skew-tolerant scheduling 平衡聚集负载，剩余 VRAM 可给 LoRA experts。评价中的大模型/长上下文通过 host DRAM/CPU 带宽换降低显存门槛；“671B + 10GB”特指约 2K context 和宿主参与，不能类推 128K 同配置或通用吞吐/质量。调度与 LoRA expert 的质量收益分别验收。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [MoEWeaver v1](https://arxiv.org/html/2612.13719v1#S4)

§IV–V：专家共享稠密 base 常驻/执行在 GPU；按路由稀疏激活、低到中秩的 delta 可走 CPU，较高秩可在 GPU，rank-space 划分与跨 expert stage fusion 摊薄激活传输。delta 是低秩近似，不是权重逐元素稀疏；运行时依 workload 切路径/缓存 delta。RTX4090 24GB+i9/PCIe3 典型对照 Mixtral-8x7B/Qwen3-30B-A3B，压缩质量和 offload 加速取自不同基线；不等同 lossless weight movement 或一般资源分配建议。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Armint v1](https://arxiv.org/html/2612.14517v1#S4)

§III–IV/Fig 7/Table II：ARM SME fused INT8 GEMM+dequant、张量按 lifetime 分配 HBM/DDR、shared DDR 归约及跨 die 分组 pipeline。LineShine LX2 的 GPT/ViT/DiT 比 ordinary BF16 下单 die 四 rank 1.98–2.55×，已优化 BF16 自身亦快 1.21–1.40×；固定 local batch 的 1024 ranks weak scaling，不是 strong scaling 或 GPU 对照。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Rhapsody v1](https://arxiv.org/html/2612.14422v1#S4)

§IV–V Fig 7–8：把 native sparse attention 的算重/状态小 indexer 放 GPU、状态大/选中计算有界 SFA 放计算存储设备，联合索引与 pipeline。8×A100/FPGA testbed 的 Rhapsody-HW 与扩展设备的 Rhapsody-EM 结果分开：1M context HW 对 GPU-only 2.3–2.4×，EM 才有 4.3–5.8×，使用各配置可装下的最大 batch；128K–256K 时 HW 与 GPU-only 接近。不把这组结果写成固定 batch 普遍吞吐或全栈 GPU/CPU 替换。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Ferry v1](https://arxiv.org/html/2612.14885v1#S7)

§4–6 把近期 demand 的保留、可被计算遮蔽的预取窗口与无损压缩传输一起估价，共用 GPU frame；压缩/解包与传输并进，不为错误猜测无限预取。§7 RTX4090D 24GB/A40 48GB、PCIe4×16、100GB host 限额，Switch/Qwen3-30B-A3B/Mixtral、B1–32；批加大更可能换来不同 expert 并集而非 dense weight 摊薄；对多个引擎最快参考的收益受命中率/预测与 GPU 解包机会约束，无生产并发保证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Prism PD routing v1](https://arxiv.org/html/2612.14893v1)

§III–IV/Table I：一次轻量 prefill forward 同时给语义近似与输出长度预测，前者缩小 cache-affinity 查找、后者按需求为异构 KV 容量布置 decoder，保留 aging/backpressure；语义相似只是路由信号，不证明 token prefix 相同。8×A100 80GB（4P/4D、decode 容量4:2:2:1）、Llama3.1-8B/Qwen3-14B、ToolBench/APPS 反复前缀的 Poisson 到达；模型、模板和高负载特定，不据极端 P99 相对降幅签 SLA。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Poppins v1](https://arxiv.org/html/2612.15109v1#S4)

§4–8：page-aligned split-plane 保压缩经过 SSD/DRAM/RDMA，到了 HBM 才 GPU 重建 native BF16，serverless 冷起的三种路径由 locality/load scheduler 选择。5 node×8 H100、34 个 BF16 模型/7B–74B，两真实 trace 重映射到本模型池，serverless 对照共用预热 worker、预 materialize KV 和 graph。模型池 2.30→1.56 TB 是文件大小；cold load 受 copy/解包和 topology bottleneck 决定，不保证纯热切换、低位 artifact 或任意 serverless trace 收益。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [WattDelta v1](https://arxiv.org/html/2612.14635v1#S5)

§2–5：同一板卡的功率控制闭环把先前算子发热/内存耗电和后续 SM clock 关联；锁频下相近的单 kernel，降频后可能排序反转，controller 取样相位也会让局部更快但系统不快。跨两代 GPU 的方向检查不等于完全闭环可迁移，后者限主要架构/一驱动、需每机每卡校准，尚未验证多 stream autograd 和多节点 collective。与 Hopper v3 短测/频率的实测相互印证但不混用百分比。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [KFC v1](https://arxiv.org/html/2612.15049v1#S6)

§4–6：编译按 tensor 资源/消费时刻决定异步 stage 数而不是统一加深，HBM–HBF 路径还要管 L2 outstanding/MSHR 与 NAND 持锁。§6.1–2 的物理 A100 只校准 HBM timing/occupancy 和 SMEM/HBM ring；HBF/六 stack serving 与慢 I/O 部分为 Accel-Sim/HBF-Sim/TokenSim，看到深读 prefetch 可在 MSHR 满反而掉速，不是已售 HBF 板卡实测。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [LePallas v1](https://arxiv.org/html/2612.14168v1#S7)

§4–7：对 lowered Mosaic MLIR 证明 grid/VMEM/DMA 约束，与各自从 MLIR/JAX reference 翻进同一个 Lean value model 的数值等价分成两条 gate。六源码库离线 CPU，执行安全覆盖 138/202、其中剩项26已认定违规；JAX等价 155/240、剩项39已认定违规。其余未证不是违例也不是可发布，证据只含支持的 TPU 语义/前提，并非 Revolta 三 ISA 实证或生产认证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [FR-FP4 v1](https://arxiv.org/html/2612.15379v1#S6)

§3–6：量化故障敏感取决于 scale 共享范围，给重尾行较小 group 和较高精度 scale，普通行较粗低位 scale；对 Qwen/视觉模型应用同输入/evaluator 的 controlled operand-fault study。基线 E4M3-scaled E2M1 和摘要所列 native 格式清楚分开，零故障也并非每任务更好；故障抽象与范围、随机假设和 ECC 口径不转成硬件可靠性/安全承诺。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Expert Tiering v1](https://arxiv.org/html/2612.15161v1#S5)

§V–VIII：底层物理共享 DRAM 时同专家只留一个驻留副本、SSD miss 读入 GPU 可直接读的注册 host slot，先算当前 resident experts，再算到达者并固定 combine 顺序；比较同 RAM 和同 MTP 开关的 Strata。DGX Spark 单平台、Q8_0 188GB checkpoint，六 prompt 各两次字符串一致不等于全任务/全模式正确性。此 trace 上保持 LRU 与 DeepInfer-Mac 局部换算法并非冲突：先定容量/循环复用条件，再判断首要瓶颈是命中还是暴露读延迟。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [ELIAS v1](https://arxiv.org/html/2612.13901v1#S4)

§III–IV：边侧 draft 型号不是越大越好，按可用算力、采样接受预测和链路环境选模型，在线再按 workload/通信预算调 draft length，云端 target 批验证。Blackwell 主机上的 MIG 限速模拟不同 edge GPU、10–80Mbps/20–320ms 模拟无线、SQuAD 与 Qwen2.5-32B target；不当作实际 Jetson/广域网或任意采样策略保证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [NETSTOP v1](https://arxiv.org/html/2612.14117v1#S6)

§IV–VI/Table II：决策可以在边侧推理过程中 stop、继续或交云，代价要包含发送现有推理状态的链路，而不是把 upfront router 的网络视作常数。GSM8K 的六 seeds、1/10/100 Mbps 条件下，以联合 correctness/cost utility 衡量；作者所定义的效用增量不是准确率增量或生产 SLA。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [BitExact LLM v1](https://arxiv.org/html/2612.14014v1#S5)

§2–5：为跨支持设备 attestation 主动定义固定点计算、溢出前提与整数采样，再提交可重复 logits 摘要；验证合同首先固定相同 constants hash 和实现域，不能从 BF16 checkpoint 未改跳到“与普通 BF16 数值等价”。支持单 GPU 1B–8B/CPU、最多4096位置、NVIDIA sm89/sm90，模型形状有部分隐含 bounds；较快离线插件不生成 receipts、不含 HTTP serve/some sampling，不把签名和账本默认启用当强制特性。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [KVBytePack v1](https://arxiv.org/html/2612.14019v1#S3)

§2/Table 1：模型 prefilling 前的序列化 first divergence 可解释缓存断裂，但六项是合成复现、不是生产命中。§3/Fig 3：对 96 个高度相关的 Qwen2.5-0.5B 记录和12配对 round，要用完整带 envelope 处理时间做 break-even；只有约0.054/0.100 GB/s 的串行 link 才支付得起 CPU codec（128/512 token 组，bare Zstd 对照），快本地 PCIe/NVMe 不自行获益，缺真实 GPU overlap 验证；不将 byte exact 当整模型行为证明。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [MixLoop v1](https://arxiv.org/html/2612.15467v1#S5)

§4–5：looped LM 把递归 depth 变成可适配的 serving 参数，单一 adapter 不足以补不同深度跳过的有效变换；每深度的 adapter 与混深 batch 的状态管理共同工作。证据将固定深度质量、相同 budget/吞吐与分层机制消融分开；低深度不是完整递归等价，理论足够条件依赖局部线性化/指定目标，系统只证作者实现与该配置的可行性。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Pylon v1](https://arxiv.org/pdf/2612.14823v1)

官方精确 PDF §3–6/Figs 14–16：视频保留 GOP/anchor 身份，使不同 QA query 找到相同表示并共用视觉编码；优化不是把 query state 混为一体，也不同于 CodecSight 固定窗口跨邻窗刷新。仅按 keyframe 持久保留再按位置信号/残差有损恢复其他帧；Qwen3-VL、VideoMME/LVBench/InfiniBench 逐项消融中，共用阶段保留各 query evidence 并提高效率，而恢复阶段额外延迟降 9.9–44.4%、准确率降 0.6–0.7 pp。不能从重叠帧池化推跨查询任意 KV 等价。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [ATLAS v1](https://arxiv.org/html/2612.13880v1#S4)

§3–4：把原本针对 dot-product、matrix-vector、matrix-matrix 硬件必须手写的 instantiation/tiling/control 隔离进 native dimensions/composition/storage 的 generator；模型 frontend 与 HLS 非 GEMM 层不随 target 改动。含作者有限 Transformer/MLP/CNN，hls4ml 本身没有使用相同硬块、手写 RTL 才是同硬件参照；不能把资源效率解释为吞吐普适或实际大模型端侧部署。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Lodger v1](https://arxiv.org/html/2612.14113v1#S6)

§5–6/Table 3：address space 共享≠runtime 看见设备的访问；用 IOMMU per-page 记录把 invalidation/page aging 绑定真实 device use，而非所有 host mapping 缺省都等设备。Intel 服务器软模式实测和 GH200 的 presence-bit emulation 性质不同；后者含 Qwen3-14B ZeRO-Offload migration CPU time 与 Transformers 静态 cache 触发的首次编译，不能把该模型局部阶段当训练 step 或生成吞吐。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [TMerge v1](https://arxiv.org/html/2612.14219v1#S4)

§3–4/Fig 5：agent 并行在隔离 fork 上，发布阶段顺序重放便宜 tool call 校验读视图；仅复用重建完整 model request 完全相同的录制响应，不要求 LLM 决定性。不确定/重放失败禁止发布，外部效果须交有权提交层。不把文件 diff 能 merge 写成在线工具的事务。40 task groups、五 benchmark、2 commercial harness/4 models，在其可重放应用中平均比 serial 快32%，并不消除不可回放外部副作用、任意故障或授权问题。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [AaOS v1](https://arxiv.org/html/2612.14107v1#S5)

仅限防御和权限合同核对。§3/5.5：把独立于 agent 的 effect reference monitor 做信任边界；事务化本地状态和实际不可逆外部 effect 分开，确定性 policy 在 agent 文字之外执行。模型证明不连接 Rust 实现；作者一 host/一 operator、共同 sandbox 的进程约束与外部日志锚定限制仍在。仅采用防御边界，不采用攻击分析细节或端到端无绕过保证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Authorizing Agent Tool Calls on Clean Model State v1](https://arxiv.org/html/2612.15274v1#S4)

仅限防御和权限合同核对。§3–5：非可信内容可以被模型用于建议与普通 payload，外部 side effect 的权威参数必须再绑定可信用户/策略；授权 monitor 使用单独保留的 clean model state 生成独立确认，读看到的文本不因进入模型状态就升主体权限。采用 clean state 与 effect authority 的分离，不视整个文本输出安全；依赖可信 serving engine、引用 monitor、工具声明和用户渠道，不证所有供给链行为受控。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [GAIT v1](https://arxiv.org/html/2612.14080v1#S7)

仅限防御和权限合同核对。§3–7：把承诺目标与连续观察到的行为分开，用 goal-conditioned reference 的 anytime evidence 评价阶段性偏离，而不是让单轮主观判断当硬授权。统计界对真实密度模型才严格；拟合模型须独立 calibration 且新工作负载重标，实验多为 simulator 或 scripted agent，不证 live LLM 防御可靠性。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [LIRK-Bench v1](https://arxiv.org/html/2612.13986v1)

§2/Table 1 与 held-out 测试：名为 MaxSim 的 kernel 可能在 clamping/accumulation/scale 上定义不同，应先逐实现过其契约的 float64 reference，再比同输入语义的速度和最终 ranking；在五 CPU、fresh BEIR 上 ColBERTv2 的 int4 margin 0.01 nDCG@10 预设测试通过，answerai-colbert-small 上近分数碰撞可掉约21%，Intel 对照还发现无效打分。作者同时开发其中实现；旧 coding-agent 轨迹是提前看过的，不能合并为预注册泛化，不能外推一般 int4 embedding。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Vector Search at Fixed Retrieval Quality v1](https://arxiv.org/html/2612.14076v1#S7)

§3–7/Table 7/App A：由开发集在相同终端 MRR/nDCG 约束选择并冻结 operating point，held-out 不再优化；质量非劣和达到 99% exact 各自报，不用 recall 代替。各系统在 0.99 dev 配置本身过阈，held-out 只有作者方案 45% 与库 60% 的点通过置信界；12/13 预设 pair 的质量非劣不表示全继续达 exact 的 99%。单线程 warm index、延迟聚合统计事后选择，只是描述，不引用其全局加速作为结论。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [SpreadRAG v1](https://arxiv.org/html/2612.14861v1)

§3–5/Table 1：固定同 corpus/embedding，在同证据数条件按 gold 的 embedding spread 而非仅 passage count 分层；7 sub-query 阶段高 spread recall@20 0.628 对单向量0.236，但低 spread 0.818 对0.938，rerank 反而把 7-query 高 spread 压到0.554。不是同成本，多次全库检索； RAG evidence recall、answer coverage、推理能力分别验收。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Beyond Hallucinated References v1](https://arxiv.org/html/2612.14537v1#S5)

§5：同 FEVER/MMLongBench/Error Detection 上比较 fixed RAG 与 iterative tools，观察不可靠有时是无效工具、格式或步数耗尽，而不是检索和 reasoning 都变差。GPT-OSS-120B 在 agent 条件约11%无预测；模型之间失败类别不同，资源账要分 input/output token 与调用；不是所有模型 agent 化更准，也不能外推对应用/证据库独立。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Layout Complexity Does Not Predict Extraction Loss v1](https://arxiv.org/html/2612.14284v1#S4)

§4/Table 2：先验便宜结构复杂度并没有预测 cheap pdfplumber 相对 Docling 的 word-sequence loss；90 documents，预注册 Spearman −0.22，47 arXiv 样本的 glyph spacing 是具体失效模式，复杂 10-K 反而经常可提取。作者披露 Docling markup 混入标签导致分子偏差；清理后为非预注册 −0.21且CI跨零。结论只能排除这组 proxy 的可靠性，不证明所有质量路由不可做，不把 Docling 当 ground truth。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [EdgeEnergyBench v1](https://arxiv.org/html/2612.13725v1)

§4–5/App B.2：以设备时钟对齐功耗 trace 和实际推理阶段，异构 SoC/backend 不能以 harness 的单总功耗替代同 workload 的能耗/速度归因；硬件和框架的 GPU/NPU backends 不统一，kernel-level 亚毫秒 PMC 曲线由重复运行拟合而不是原始采样，只报告该评价条件。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [GENIE v1](https://arxiv.org/html/2612.15051v1#S5)

§4–5：反馈环在严格 shell 接口约束下产生设计，可信 deterministic scorer/私有案例与 agent 的可编辑工作区、候选代码分离；同一执行接口分别返回 correctness/资源/时序/吞吐，而不是单一分数。四种数据中心 task/75 Claude sessions 仍是工程小样、开源模型只复验部分任务，移除反馈的消融不独立证明各控制等强，不能外推通用 chip design。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [LoRA Scope v1](https://arxiv.org/html/2612.14821v1)

§3–5：与只看参数签名/缩略图的目录相比，匹配 base 输出与 adapter 输出的对照表征定义“adapter 改变了什么”；用稳定性/方向集中度/幅度提取可比较 profile，再学对齐从 weights 检索，避免 query-time diffusion。只限实验的图像 diffusion LoRA 和 CLIP 表征/人评范围；相近 profile 不保证 backend compatibility、质量或权重可替换。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Hopper NVFP4 v3](https://arxiv.org/html/2611.30027v3#S7)

§3/App C.2：旧 BitDecoding 对照 K 反量化只填 32/128 维（其中一段位置不对），故旧计数/速度不能当正确基线实测，作者报告剩余差额属于推断。§7/App B Table 8：第一预设三模型设计测试均未证实持续优势；事后挑出的 Qwen3-32B 另用三个新 seeds、预设规则/到达率复验。单 H200 SXM、Poisson 到达、1K in/8K out（长度 ±50%）、TTFT≤2s 且 TPOT≤100ms、每 run ≥99% 请求达标；NVFP4 0.330 req/s 三次达标，FP8 XQA 0.275 三次均未达标（前者 0.360 未确证），所以该设置支持持续率至少 1.20×，不宣称另外两模型已证。App E 的短测/频率和功耗对照也不能代替服务 SLO。建议 Ch49 保留旧短测纠错，新增这个严格限定的反例，而非把 v2 三模型整体换成“NVFP4 更好”。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [DeepInfer-Mac v2](https://arxiv.org/html/2610.36564v2#S6)

§6 Fig 4/Table 4：层循环容量小于 sweep 工作集，LRU 可在下一次复用前逐层淘汰；在旧 lease/pin 协议选出的 evictable 集合内，按层间隔与衰减的概率估计下一次访问，淘汰最晚者，不改变谁可被覆盖。M3 第二台机器使用同 prompt、四 token LRU warmup、16 teacher-forced tokens 和固定 speculation；三个 prompt × 三轮配对，4.495GiB 1.33→1.41 token/s，2.989GiB 0.94→1.28，前者读取 bytes −10%。限一个转换模型、单序列、少量匹配段，没有全天 SLO、广泛质量或容量证明变化。建议 Ch54 在现有 v1 lifetime 之后区分安全边界与性能替换策略。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Octopus（Swarm）v2](https://arxiv.org/html/2603.17803v2#S8)

11 月 15–18 ATC 同题同作者稿，12-10 是 arXiv 的重要 replacement 而非该内容首次出现。§6.3 把旧稿已有 next-layer/pinned host IO 路径单独陈述；§8 的 8×H20、BF16/GQA、1TB DRAM、至多八 NVMe 多任务加入明确 128K 可复用 prefix /512-token query/平均 10s replay，Table 6 给相对 no-balancing 的 128K P99 提取/TPOT，Fig 14 分开转移量和尾时延，§9 online path 是讨论与 future integration，非 vLLM 生产实证。保留 Ch54 v1 的 placement/并行取回逻辑，不改成无损 full KV、不宣称精确阈值已完全消歧。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [CodecSight v5](https://arxiv.org/html/2604.06036v5#S6)

三 VLM、GOP refresh/RoPE 与 joint sparse prefill 已有；新证据是同 retained visual tokens、同框架的 CPVL 对照，把 pruning 与 refresh 分账（最多 1.6× TTFT，流容量 1.3/1.5/1.4×；部分 Qwen3-VL workload CPVL 准确率高）；另 Fig 12 同 refresh 选择但无 JSE 串行计算对照隔离 joint 执行收益。最高质量下降 4.64 pp 不是每模型均值。建议仅采比较口径和质量边界（Ch23），不要重记机制首发或与 Pylon 跨 query merge。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [MosaicKV v2](https://arxiv.org/html/2607.00760v2#S6)

v1 已有按 segment 的 two-axis compression/channel+token；v2 §4–6 描述 per-vector channel selection、CUDA-core packed sparse attention、CPU 异步双缓冲/增量更新作为一个系统，以及实际加长 GPU-resident 试验。Fig 14 在该测试条件 384K 仍驻留，vLLM 的测试点160K容量界与 MLA 正确性无关；§6.6/Table 1 多模型 RULER/LongBench 有平均与切片失分，结尾明确不加速 prefill、不支持 compute-bound MLA。仅更新 dual-axis 机制证据边界（Ch45）；不能用名义 context 支持取代任务能力或保证。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Justitia v3](https://arxiv.org/html/2510.17015v3#A5)

v2 已有 LLaMA-13B 的 V100 TP 和其他模型的 A100/H800，并不能单独隔离相同模型的 hardware。v3 Appendix E 给同 LLaMA-7B 的 V100 复验、P90 JCT、其他预测器的 fairness robustness；Fig 18 支持有限同方向端侧结果，不把作者“hardware-agnostic”推成未知环境 guarantee，Theorem 仍以预测/虚拟排队条件为界；Ch56 的现有 virtual-time 分支不要求重写。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [AdaMX v2](https://arxiv.org/html/2608.03867v2#S5)

v1 已有 Llama-3.1-8B 8K/32K RULER KV4 对照，不重列为新增。§IV-D/V-B 新把 weight-side 每块格式选择用于 KV 写入链，并给 DeepSeek-V2-Lite MLA latent/独立 RoPE key 均量化的 WikiText-2 测试：同 4.5 EBW，BF16/PPL 7.28，AdaMX16 7.68，NVFP4 7.80。仅小模型/单评价和作者 22nm 非普适硬件证据，不和 Hopper GPU 的实际吞吐相加。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [DMI-Lib v2](https://arxiv.org/html/2605.11093v2#S5)

v1 已披露 hook 物化可破 fusion，v2 Appendix A/Table 3 提供同模型 BF16/FP32 逐 hook 的 Q/K 数值隔离、与不被访问的 attention probs 区别；v2 §5.5 另给 vLLM 上 206 条 WildGuard subset 的 online observer goodput，不是 observer 的安全保证；§5.6/5.7 固定 policy 和 overload/导出模型。Ch67 将“观测不阻塞”与“数值等价、收集完整、授权/正确测量”分别签验；不把部署输出效用外推。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [CAPMAS v2](https://arxiv.org/html/2609.06500v2)

§VIII/X 比只谈 symmetric attenuation 新增明确 public-key delegation 与 verification 位置的替代模型和开销。公开密钥版的接收服务不必最终向 IAM validate（仍信任密钥管理），以更大 token 和 verification cost 换去该网络交互；表 I 的授权 microbenchmark 与线性 1–25 hop、固定20ms往返惩罚的模拟不等同生产网络，更没证明 LLM 检索的 scope 最小/充分。Ch72 仅采用防御设计判断，不采用攻击步骤。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [.OG v2](https://arxiv.org/html/2604.27820v2#S7)

§7/7.9/Table 11 扩展 observable resolver contract，节点/hash/实际送达可在消耗后排查证据；914 既有 questions 下报新增九条件，但多数结果只量 completeness/read share 或用已拟合关系预测，不能算实时吞吐/全量重新评分或安全证明。v1 关于“旧格式强制 full-read/格式代替授权”的反证仍有效；可考虑 Ch75 的接口收窄，不采用通用格式最优或外部 ACL 可删的主张。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [vla-hip v2](https://arxiv.org/html/2612.13120v2#S2)

§1–2 修正 FlashRT 并非只有 CUDA：已有 CDNA/RDNA 的 ROCm，稿件列 gfx1151 等适用范围。与 v1 同一套数值受限实验不因 related-work 改稿自动重新跑；任何既有“竞品无 AMD 后端、因而 vla-hip 唯一”的叙述需撤掉；该更正不推出所有模型相同精度和性能。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Cartridges at Scale v2](https://arxiv.org/html/2606.04557v2#S4)

§4 Model Scale/Table 5/App J：v1 全试验单模型尺寸；v2 把 Qwen3-8B 的 synth data 和 targets 用于同 tokenizer 的 1.7B/4B。oracle cartridge 的 50× 使用和原文 oracle context 比值，4B/8B 为80%/81%，1.7B仅75%；不说明跨 family、非 oracle retrieval、作者未跑的小模型 Cartridge RAG 或显存/SLO，已覆盖 Ch45 的 resident pool/mixed visibility 不变。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

### [Proxifield v2](https://arxiv.org/html/2609.20889v2#S5)

§5 RQ3 提供纠正后的对照数值（同 q=.8、25个 agents 的 DSSE 仿真，Proxifield/Shared Context 每100次搜索的独立格由 v1 52/9 改为 v2 53/6），叙事从其余方法“collapse”收窄为较低；App A–B 的核心决策和不对称开销仍在。保留 Ch82 的机制及同一仿真假设；不声称 rerun、外部验证或真实 network/Byzantine 可靠性。 见[ARXIV_SYSTEMS](../_sources/daily-20261211/ARXIV_SYSTEMS.md)。

## 5. 缺口与下一步

**终态保留项的定点重开条件**（不用于正面证据、Books 或无遗漏断言）：

- Google/DeepMind、Meta FAIR、Qwen、MiMo：缺可复查目标日的正式论文目录（不把已审发行等同论文全覆盖），Seed 中文独立论文列表未恢复；只在取得相应官方日级目录或带日期的具名原件时补受影响来源。Google 通用博客本次取回停点覆盖不足的前一小时只以同窗口原始 RSS 档案重开。
- 腾讯混元按暂停未访问，不记零；用户恢复权限后只查本窗「全部」及具名原件。
- Gemini Transcribe 同一家族：Google 已核面向公众的作者文本时钟落入北京 12-11；卡片只有日级，若取得独立的更早首公开原件，只重该家族。Muse Spark Open PDF 封面不是公开时钟；缺同版上线记录，不纳选。
- OpenReview 补检仅取得会议页壳，不支持新正文有无判断；收到带可复查公开日期的原始批次或具名版本时才重开此项。

窗外：Pokee-Isaac 的早期原件已核，不重评分或改入选时钟；TRL v1.20.0 及 Gemini Transcribe 的具体日期和证据分别见[机构记录](../_sources/daily-20261211/INSTITUTIONS.md)，不另开历史范围。

## 6. 复核

复核者：独立智能体 `d11_audit`。

结论：通过

核对了主题查询停点、118 个候选的精确版本、日期与去重、贡献和证据边界、5 项书稿改动与撤回写后结果。普通 5～6 分仅核机制、关键对照与边界；适用的具体权限、兼容性或正确性变更才深入。抽查了机构来源时钟与窗外项（Gemini Transcribe、Anthropic 工作论文）、模型侧范围排除与早稿（FineSum、Field-to-LLM、Pokee）、系统侧范围排除（JSIR、通用运行时监测、定价 Agent）；另复核官方撤回、修订及其直接依赖。首轮发现的重复归属、产品对照过强、错误章节映射、深度标签和书稿因果表述均已按原件收窄。

验收仅涵盖实际入口和本窗候选；未独立复现实验或证明生产 SLO，§5 保留项不是已验来源。V3、Markdown 链接与结构、窗口回归和 Git 空白检查分别验证，不代替上述语义复核。
