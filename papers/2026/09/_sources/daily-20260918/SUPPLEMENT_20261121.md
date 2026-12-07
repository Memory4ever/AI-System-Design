# 2026-09-18 Daily：北京时间 09-17 增量补查

执行于 2026-11-21（北京时间）。[补查前报告](./baseline-before-supplement-20261121.md)的滚动窗、63 个候选及一项不重复评分的修订原样留档；本记录只处理前一自然日内新增事件及具名缺口。[发现记录](./DISCOVERY_20261121.md)的十二类展示量既非去重数也非候选分母。旧 §4 证据和旧复核只支持旧处置。

## 窗口、入口与停止点

从 arXiv Catchup 09-17 当日页的 New/Cross 分组按主题筛题名：CL/LG 关注蒸馏、注意力、稀疏与 MoE；AI/DC 关注 Agent 监控、调度、内存和 LLM 服务；CV/RO 关注动作 codec、World Model、闭环执行；AR/PL/OS/PF 只补与推理执行直接相关的 GPU、kernel、运行时；IR/MA 关注 RAG、共享记忆与协作。不把标题命中直接入池，不读整类论文，不按更改编号普扫 Replacement。结合已有发现的四篇具名条目，停在下列题摘/原文和有明确日期矛盾信号的两项早稿。与原/邻旧候选表按 arXiv ID 去重；正文或链接仅定点查看下列具名条目。

当日 New 页： [cs.CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-17)、[cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-17)、[cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-17)、[cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-17)、[cs.IR](https://arxiv.org/catchup?subject=cs.IR&date=2026-09-17)。不把当前列表链接指向的后续版本当当时正文。下表 exact-v1 提交时标按 UTC 原值，DOI 均由 `arxiv.content` 登记为 `findable`。除两个较早提交并有 workshop 线索的例外，2026-09-15 18:00 UTC 后且 09-16 18:00 UTC 前提交对应 [官方日程](https://info.arxiv.org/help/availability.html)最早 09-16 20:00 EDT，即北京时间 09-17 08:00；实际注册上界也未跨北京时间自然日。上界是 DOI 登记，不冒充官方实际发布时间。后续版本不回填，未见入选 exact 版本撤回/勘误。

| 主类 | exact-v1（UTC 的提交日时） | DataCite `registered`（2026-09-17 UTC） | 新增准入 |
| --- | --- | --- | --- |
| cs.LG | [2609.18321v1](https://arxiv.org/abs/2609.18321v1)，16 日 08:41:16 | [02:19:12](https://api.datacite.org/dois/10.48550/arXiv.2609.18321) | 失败 teacher 只定义粗筛，成功监督训练前后的 likelihood 差可另作低成本轨迹权重。 |
| cs.LG | [2609.18916v1](https://arxiv.org/abs/2609.18916v1)，16 日 16:55:46 | [02:32:14](https://api.datacite.org/dois/10.48550/arXiv.2609.18916) | 同时共删时，单独弱的两个 expert 可增加联合代理成本；固定 budget 以交叉项改变 mask。 |
| cs.RO | [2609.18193v1](https://arxiv.org/abs/2609.18193v1)，16 日 06:30:50 | [02:16:27](https://api.datacite.org/dois/10.48550/arXiv.2609.18193) | 同一预测器下，先限定最长候选命令前缀，再由新反馈逐步取消，避免把风险筛选做成一次性物理承诺。 |
| cs.CL | [2609.17764v1](https://arxiv.org/abs/2609.17764v1)，15 日 19:12:58 | [02:07:24](https://api.datacite.org/dois/10.48550/arXiv.2609.17764) | 固定检索候选下，null 的 prompt 内容可带入并错误减去真实相关性，可从三通道做定点选择。 |
| cs.IR | [2609.17709v1](https://arxiv.org/abs/2609.17709v1)，15 日 18:20:38 | [02:06:08](https://api.datacite.org/dois/10.48550/arXiv.2609.17709) | 旧组合框架关闭限于旧窗；跨配置 pairing 中更强 retrieval 与多花生成预算的替代/非单调收益是可检验差额。 |
| cs.LG | [2609.17888v1](https://arxiv.org/abs/2609.17888v1)，15 日 22:29:22 | [02:10:00](https://api.datacite.org/dois/10.48550/arXiv.2609.17888) | SSM 是选择示例的便宜 surrogate，保完整 Transformer 答案消费者；选择器的拟合与部署模型能力是不同验收对象。 |
| cs.AI | [2609.18283v1](https://arxiv.org/abs/2609.18283v1)，16 日 08:04:15 | [02:18:23](https://api.datacite.org/dois/10.48550/arXiv.2609.18283) | 将发消息本身的网络能耗与消息触发后续模型读取/重算拆开，有助于决定先优化推理状态而非链路；不是采信网络份额的普遍常数。 |
| cs.RO | [2609.18487v1](https://arxiv.org/abs/2609.18487v1)，16 日 11:19:54 | [02:22:43](https://api.datacite.org/dois/10.48550/arXiv.2609.18487) | 动作 codec 误差小不等近邻物理关系保真；用同一冻结 decoder 的动作距离排序，配平策略下可单独验收。 |
| cs.RO | [2609.18207v1](https://arxiv.org/abs/2609.18207v1)，16 日 06:38:36 | [02:16:45](https://api.datacite.org/dois/10.48550/arXiv.2609.18207) | 不只在线异步：慢基座继续提议，快速编辑器读新观测和延迟状态，强化学习目标须反映实际执行。 |
| cs.RO | [2609.18242v1](https://arxiv.org/abs/2609.18242v1)，16 日 07:20:10 | [02:17:29](https://api.datacite.org/dois/10.48550/arXiv.2609.18242) | 同 teacher 配对 force-conditioned/agnostic 读口构造接触改变量，独立延迟差额，训练 replay 重现低频状态陈旧性。 |
| cs.RO | [2609.19104v1](https://arxiv.org/abs/2609.19104v1)，16 日 17:34:43 | [02:36:16](https://api.datacite.org/dois/10.48550/arXiv.2609.19104) | 重复动作中，prefill 的旧视觉输出和去噪的旧神经元 mask 不是一份可共同签字的 cache；分别调失配与重算成本。 |

窗外与具名关闭：

- [PipeSwift](https://arxiv.org/abs/2609.16491v1) 是范围内 JCT × PP 命题，但 DOI 09-16 已登记、[09-16 日报](../../16/README.md#pipeswift)已有 exact-v1；[CROP](https://arxiv.org/abs/2608.13387v1) 仅在 Cross 再现，DOI 08-14 已登记，[08-15 日报](../../../08/15/README.md)有精确证据。普通跨类不重计。
- [2609.17564v1](https://arxiv.org/abs/2609.17564v1) 是 09-17 cs.LG New，DOI `registered=2026-09-17T02:03:06Z`；[SCALE 2026 官方收录 #72](https://scale-icml-2026.github.io/accepted_papers.html)（页首会议 07-10）已经公开同一 T4、KV 先耗尽与跨进程 allocator 争抢两个 failure、qasper 校准和阈值边界。不是仅按 v1 的 07-23 提交日期否决。通常新版本须改变受影响命题，此处无法以具体新差额或已定的首次全文日准入；不使用其性能值作本窗证据。名单同页也出现原保留候选 ASPIRE，只记潜在旧源线索，不改旧日期、结论或始发声明。
- [2609.18950v1](https://arxiv.org/abs/2609.18950v1) 在 09-17 cs.LG New，DOI `registered=2026-09-17T02:32:59Z`。官方 [RSS 机器人 World Models workshop](https://robot-worldmodels.github.io/papers) 列出同名同作者及 [OpenReview 正文 6GLn7p5QPX](https://openreview.net/attachment?id=6GLn7p5QPX&name=pdf)（会期 07-17）；作者站也归到该会。会期与已收录不能证明全文首次公开的时刻或内容未变化。访问正文遇到真人验证，定点停止；不绕过验证，不把 07-15 提交当公开日。
- [2609.18259](https://arxiv.org/abs/2609.18259v1) 把 product-style 多头多字典用于动作重构；摘要/§3–4 不能证明每头拥有独立物理维度，对照收益不足以改变表示侧既有多码本选择。[2609.18392](https://arxiv.org/abs/2609.18392v1) 用 kNN 表示距离替换稀疏奖励，局部 OOD 分数和控制成功率不足以把距离当实际进展/安全标签；不因有 reward module 即入选。
- [2609.18084](https://arxiv.org/abs/2609.18084v1) 比较视觉/语言/动作区域的 LoRA 分配，保留为适配配置证据线索，不改变执行状态责任；目标域评分依赖数据/参照，未识别单个域探针或标签规则的普适性。[2609.18663](https://arxiv.org/abs/2609.18663v1) 是独立本地小策略插入远端调用之间的分权变体；其§4成功 episode 的调用计数×设备测量不是全链能耗，同已知双速控制相比没有新增 runtime 授权、失败期限或 verifier 合同，不追加相似实现行。
- [2609.17921](https://arxiv.org/abs/2609.17921v1) 概括 VLM agents 共享记忆的依赖，不提供新一致性协议或可检验保证；[2609.18320](https://arxiv.org/abs/2609.18320v1) 两个 Qwen2.5 尺度上的 attention dispersion 与任务错误相关，不改变如何赋予诊断信号决策权；[2609.18662](https://arxiv.org/abs/2609.18662v1) 指令编码/decoder 面积适用于通用 GPU，未建立 LLM 执行机制差额。[2609.18512](https://arxiv.org/abs/2609.18512v1) 的 LLM 是通用 BFT 工具，非 LLM runtime；[2609.17800](https://arxiv.org/abs/2609.17800v1) 的牙科应用不重开。按既有撤回处置排除 `2605.06850`、`2608.04765`，不恢复或扩读案例。

## 每日机构切片

- [OpenAI RSS](https://openai.com/news/rss.xml) 已按发现记录限定 1421 项中的 BJT 同日四项；不从 RSS 推断 Research 完整目录。misalignment 框架官方正文显示 09-16（发布方日期口径），官方 RSS 对应 BJT 09-17 01:00，并解决旧 09-17 日报的日期线索，只在本报告入选；只查披露分类、职责、公开/补记条件，不打开或复述攻击等事件实现。[Astra for Law](https://openai.com/index/astra-for-law/)虽有同底座、同最高 reasoning setting 的 200 条法律问答比较，但同时更换领域索引、指令和工具，未区分检索机制贡献，作垂直组合关闭；[Cooley IPO 案例](https://openai.com/index/cooley-gopublic/)及[老年群体 AI 指南](https://openai.com/index/helping-older-adults-use-ai-in-everyday-life/)不改变系统机制。
- [Anthropic Research](https://www.anthropic.com/research)与 [Institute](https://www.anthropic.com/institute)的 09-17 标题把测量页绑定当日。保量化框架与附录，不把旧风险报告的监控数据当另一项新测量。生物建模按当前阶段范围关闭；没有展开非本报告安全范围的材料。
- [DeepMind Publications 第 12 页](https://deepmind.google/research/publications/?page=12)可见日期跨过 09-22/09-01，[DeepMind RSS](https://deepmind.google/blog/rss.xml)与 [Google Research RSS](https://research.google/blog/rss/)各 100 项的已存检查均未见 BJT 当日命中。[Google 教育 GenUI 官方正文](https://research.google/blog/the-future-of-practice-enabling-teachers-to-create-learning-interactives-with-generative-ui/)是既有生成器+课程约束+自动可解性测试+教师检查，实际证据是课程原型和教师评价，非通用生成模型/Agent 执行的机制证明；保旧关闭，不把 RSS 无命中覆盖该页。
- [Meta Research](https://ai.meta.com/research/)和 [facebookresearch](https://github.com/facebookresearch)按 09-16～18 的模型/训练发布定点检索；已冻结 UnStep 初始 commit，不因同日命中重记。 [DeepSeek](https://www.deepseek.com/)及[官方 Transparency Center](https://deepseek.com/en/transparency/)连同限日官方域名和仓库结果，无新可确认的该主题事件；未把可见主页当全集。
- [Qwen 官方博客](https://qwen.ai/blog)与同日 [Qwen Code npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)；精确 [tag](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.0-nightly.20260916.b8def02aad) 的 GitHub API `published_at=2026-09-16T21:57:41Z`，npm `2026-09-16T22:14:43.879Z`，均为 BJT 09-17。同版只采用 [#12018](https://github.com/QwenLM/qwen-code/pull/12018) 的状态/后台作业边界，不审无关工具或修复。
- [Kimi Platform Blog](https://platform.kimi.com/blog)可见切片与 [GitHub 作者 tag](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@2.0.0)；GitHub API `published_at=2026-09-17T05:22:40Z`，[npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) `2026-09-17T05:28:50.465Z`，同一 release event；只用 [#3778](https://github.com/MoonshotAI/kimi-code/pull/3778) 的子任务、作用域与状态差额，不与 0.43.1 混算。
- 混元动态 Research 依平台停止，不复访、不换入口、不镜像或绕行；不得用旧窗的“已查”证明补充日覆盖。
- [智谱 Research](https://www.zhipuai.cn/zh/research)与 [官方发布](https://docs.z.ai/release-notes/new-released)、[Seed 论文目录](https://seed.bytedance.com/en/public_papers/)及模型入口、[百度 ERNIE Blog](https://ernie.baidu.com/blog/zh/)与官方仓库、[MiMo](https://mimo.xiaomi.com/)官方 Paper/公开仓库、[MiniMax 英文 Research](https://www.minimax.io/blog)与中英文作者发布依模型/训练/推理/Agent 主题，搜索日期限定 `after:2026-09-16 before:2026-09-19`。只保可见入口：无新可定名的当日材料；MiMo 历史日表不可验证，单条控制台报错不是研究发布；不以次级索引无命中补齐历史日表。

仅核当前触发的两个具名 release 和两个 workshop 早稿线索，不扫每周来源。独立准入校准覆盖三篇首批论文、OpenAI/Anthropic、机构反例，第二批定点通过后仅保上述证据边界。正式日报为最终判断入口。
