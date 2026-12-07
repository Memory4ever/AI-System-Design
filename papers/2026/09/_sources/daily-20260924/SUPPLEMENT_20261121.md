# 2026-09-24 Daily 增量补查：原件与筛选记录

补窗为北京时间 2026-09-23。原滚动窗及 35 个候选的日期、评分、URL 与历史证据见[逐字基线](./baseline-before-supplement-20261121.md)（写入前两份 SHA-256 均为 `672c36bc5973c0fb25da33098f91eb03e0315b04297ff27bc2df058de78333d3`）。仅处理[初始发现](./DISCOVERY_20261121.md)里的具名线索和原窗口内恢复的 PAC 原件。核查发生在 2026-11-21 23:20～23:30（+08:00）；不重筛原候选、不以目录大小计算候选数、不扫周频。

## OpenAI：两个同家族发布事件与其他 RSS 命中

官方 [News RSS](https://openai.com/news/rss.xml) 解析全部 1,421 个当前可见 item，只筛 `pubDate` 换算后的前一北京时间自然日，得 11 条。以下两条均落在旧滚动窗开始前；产品页的美方显示日、后来的页面更新及模型快照标识不取代原公告的时间。

- [Introducing GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/)：`Tue, 22 Sep 2026 18:00:00 GMT` → 09-23 02:00 北京时间。已读首发正文的定价表、专业/编码评估说明、缓存和可用性；官方明确是扩展先发 [GPT-6 Astra](https://openai.com/index/gpt-6-astra/) 的家族。该公告证实两个型号、产品入口与卖方测量；「训练采用相似方法」未披露针对两者的新训练方法、模型结构或缓存实现。不同 effort、选定任务、部分参考的 fallback 成本未计入，不能以价格变化认证可比的系统效率或架构贡献。
- [Better prompt caching for GPT-6](https://openai.com/index/better-prompt-caching-for-gpt-6/)：`Tue, 22 Sep 2026 21:00:00 GMT` → 09-23 05:00 北京时间。Sol/Luna 公告的 Caching 小节已公布相同的诊断、断点与保前缀控制，稍后的技术说明进一步解释 30 分钟资格、跨轮 reasoning effort 的 append 控制与预热；不计作两次缓存首发。官方当前 [Prompt caching 指南](https://developers.openai.com/api/docs/guides/prompt-caching) 的 “How caching works” 将显式断点列为 GPT-5.6 及之后模型的可用语义，[Diagnostics 限制](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics#limitations) 亦不是 GPT-6 独享；当前文档仅核语义，不能反证 5.6 在哪天首开。Ch75 已讲[追加可信控制且保持旧前缀](../../../../../books/part-07-agent/75-context.md)，Ch47 已定义[相同前缀的计算与隔离身份](../../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write)。新版 API 让应用选择或观测已有机制的行为，不公布底层 KV 布局、复用路由或缓存生命周期算法；缓存折扣资格不等于任何请求实际命中，客户案例亦不是受控机制对照。

两条均复用 [09-23 日报 §2 的既有去重/排除判断](../../23/README.md#2-来源覆盖)，不因进入补窗重复列为候选。其余 9 条按 [DISCOVERY 的官方链接](./DISCOVERY_20261121.md)保持在候选前：Ringg、invideo、Harvey 是客户应用数据；Airbnb 与乌克兰公告是访问范围变化（未追踪任何攻击、操作或实现内容）；UN 安理会发言是政策，Grab 是教育推广，ChatGPT Ads 是区域产品发布，MentalHealthBench 是领域评估，均不作本项目长期机制证据。

## 其他机构与定点版本

- DeepMind [RSS](https://deepmind.google/blog/rss.xml) 当前可读 100 项，补窗一项：Gemini 3.8 TTS `Wed, 23 Sep 2026 15:25:14 +0000` → 09-23 23:25:14 北京时间。[产品原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech/) “Direct the performance, line by line” 与 “Get expressive high-quality speech generation” 说明多说话人/逐句控制与偏好评价；[模型卡](https://deepmind.google/models/model-cards/gemini-3-8-audio/) “Architecture” 仅回指共同基座 Gemini 3 Pro。这不揭示如何实现音频生成分解或说话人状态，不以榜单名次推系统机制，更不采用产品声称的安全保证。Google Research Blog [RSS](https://research.google/blog/rss/) 原日期扫描无命中不等同于 Google Publications 全目录无新增。PAC 原公告在北京时间次日零点后，仍是原窗口候选。
- Qwen Code：[preview.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5-preview.0) 与 [nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4-nightly.20260922.99bf4ce86b) 的 “What's Changed” 与 npm 时间按原[日期记录](./DISCOVERY_20261121.md)对照。前者 tag 显示 `2026-09-22T17:47:13Z`（北京时间 09-23），两版重叠的是延迟工具接桥后的文档/测试补充、把提示编写指南移入随包 skill 及打包；nightly 另有失效 dispatch owner 的局部正确性修复。识别这两版的交集和差额，不将两个分发渠道或 stale-ownership 局部修正写成一个新 Agent 协议。
- Kimi Code：[2.1.0 原 release](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai/kimi-code@2.1.0) 与 npm `2026-09-23T12:39:56.279Z` 都落补窗。TUI、生命周期与会话修正是产品细节；安全信号不能以“界面更新”略过。发布说明有工作区信任边界修复，与 [作者公开 PR #3964](https://github.com/MoonshotAI/kimi-code/pull/3964) 同一修复，PR 原页面时间为 09-21，不是该修复在补窗首次公开。本次只证明早公开修复已进入 2.1.0，不核攻击/复现、未运行实现、不推完全隔离。其余版本项未显示指导新的长期设计。
- 混元动态 Research 严格停在既有记录，不访问任何入口、替代入口或镜像；旧版历史查询保留，不能把它算作补窗已覆盖。

## arXiv：有限主题校准

复用 DISCOVERY 的官方 Catchup 十二类分组，只对八个具名题摘线索做语义对读；定点用 [CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-23)、[AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-23)、[CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-09-23) 和 [RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-23) 的 New 段定位，八个 ID 至少在其中一类 New，跨类不重复。按精确题名和 ID 检查原 09-24、09-23 候选表与既有证据索引；只在前一份的宽身份清单出现不等于处理过。未重审列表中其他论文，未把 submitted 字段用作公告日。

- **TSS** [2609.26100v1](https://arxiv.org/html/2609.26100v1)：正样本。保持草稿、accept/reject 机制，替换目标验证器的执行路径是明确设计增量；独立首批校准通过。补窗 arXiv 公告日期由官方 CL New（80/80，本 ID 位于段内）确认；v1 的 08-15 是提交日，具名同题检查未见更早官方正文。标准证据、反侧及 Ch48 决定见本日报 §4。
- **GravityOCR** [2609.26638v1](https://arxiv.org/html/2609.26638v1)：独立准入校准认为其同一 checkpoint 并行扩散提案与 causal AR 接受、对共享参数做 AR-path GRPO 的组合具有可核验增量。具体日期保留：作者 HF [commit 日志](https://huggingface.co/api/models/trillionlabs/GravityOCR/commits/main) 标记 `a9d63d17de2c3638a0bfa7904ebe8ce4e7b8b745` 在 `2026-09-21T06:56:12Z`；[该时点 SHA 的模型卡原件](https://huggingface.co/trillionlabs/GravityOCR/raw/a9d63d17de2c3638a0bfa7904ebe8ce4e7b8b745/README.md) “Use/Model details/Training” 已含同核心双路径、AR GRPO 与 benchmark。当前可以按 SHA 访问不证明当时已公开，commit/API 的 createdAt 也不记录可见性迁移；09-23 的官方 CL New 只证 arXiv 公开。取得作者带日期的首发公告、同期可访问快照或可核公开状态历史后只重开该 family；不评分、不计候选、不改 Books。在版本对照中读到 v1 §4.1–4.3 的 region 与全页计时是不同人口，不相乘也不外推。
- **GameDirector** [2609.25652v1](https://arxiv.org/abs/2609.25652v1) 与 **CoDeR** [2609.26458v1](https://arxiv.org/abs/2609.26458v1)：读完整摘要并各定位核心架构。两项都是显式/可执行规则约束视觉生成的实例，但前者以场景视觉为输入让中间 Agent 管游戏状态和规则，后者由代码定义持续状态和渲染条件；不把二者当同一论文。已有 Ch25 [显式规则引擎与渲染分离](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 说明状态归规则、视觉不认证规则。此两摘要未给出超越已有责任分离、足以修改取舍的普遍性反例；只凭可配置游戏演示、不同框架拼接或指标不足以入池。
- **TriWorldBench** [2609.26314v1](https://arxiv.org/html/2609.26314v1)：摘要及 §3–5。头部与腕部同步视频和 phase-aware 规则是合理评价采样；正文主要定义参考动作阶段、VLM/运动指标与汇总，没有提供能区分“新指标确实识别原评价会系统性错判哪些样本”的受控反例或闭环影响。未把单一 benchmark 的较多维度与聚合项当新机制。
- **ForeDrive** [2609.26299v1](https://arxiv.org/abs/2609.26299v1)：原题摘称 planner 梯度更新共享 encoder 而不更新 predictor，当前观测仍是主要锚。NAVSIM 的工作点仅支持作者组合；本轮只以该摘要校准“辅助监督和运行时预测不是同一项”，不采趋于只谈性能的部署推断，不因存在后续 v2 自动计为重要事件。
- **Skytopia** [2609.26007v1](https://arxiv.org/abs/2609.26007v1)：原题摘的预测器训练后不用，不等于在线已解决状态观测或在动态环境里不需要未来预测；训练表征与运行时显式预测的差别是查漏关注点，不采用无人机控制或部署操作。此条与 ForeDrive 的题摘原始线索保留，不用主题样本声称全覆盖。
- **Dual-Frontier** [2609.26293v1](https://arxiv.org/html/2609.26293v1)：具名正侧。官方 cs.AI New 09-23；v2 提交为 09-24，非补窗修订。深入读 §3–5 及附录 E.2/G/H 后，采用限定的反事实诊断与比较误差门；Ch25 已实际写入，非作者写后复核通过。证据、范围及具体章节见 [本日报 §4](../../24/README.md#4-证据与知识整合)。
