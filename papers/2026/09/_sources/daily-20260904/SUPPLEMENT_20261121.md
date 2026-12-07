# 2026-09-04 Daily 增量查漏：北京时间 2026-09-03

执行：2026-11-21 北京时间 21:18–21:34；入口和 12 个日页分组水位见[初始发现](./DISCOVERY_20261121.md)。只补 09-03 自然日，原 09-04 Daily 的 56 行及有效证据原样复用；原 09-03 Daily 只按命中家族定点去重。日报原窗口未改变，不扫描每周源。没有从宽列表的原始计数推算独立贡献数。

## SRC-ARXIV：日期证据与实际筛选范围

实际以官方 Catchup 同日列表按主题查漏：世界模型／对象状态／反馈控制，Agent belief／长程执行／记忆归因，蒸馏与 on-/off-policy 比较，多模态／推理／通信及评估。12 个日页水位是 `showing N of N` 至分组尾，并非全分类逐项题摘。对下列精确 ID 读完整题摘和当前版本/说明；同一家族 Cross 仅一次。HTTP 定点复核的原始页标题均为 `Thu, 03 Sep 2026`。日期取官方公告日，不用提交时刻：

| 官方日页 | 区段内精确事件 | 决定 |
| --- | --- | --- |
| [cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-03) | New `2609.02046`, `2609.02811`；Replacement `2608.23863` | 两个 v1 分别检验保持静态对象不变、同 H 更改校正节奏；后者不是单一机器人指标报喜。DreamLedger 本窗只审 v3 的新评价反证，不重计旧机制。 |
| [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-03) | New `2609.01861`, `2609.02074`；Cross `2609.02046`, `2609.01947`, `2609.01608`；Replacement `2608.26263`, `2609.00575` | 前两篇分别有独立的持久信念内容与归因写入对照；Cross 不重复计。后两项当前说明未显示需再评分或重审的实质变化，理由见下。 |
| [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-03) | New `2609.01608`, `2609.01947` | [WMLLM v1](https://arxiv.org/abs/2609.01608v1) 在 Predict-Then-Act 外叠加群体搜索、反思及 RL；核心比较是分子优化，摘要没有将 belief/动作分责或等预算收益隔离为 LLM 系统命题，按暂缓的 AI for Science 与组合贡献退出。该文虽提交于 06-02，官方 New 是 09-03；不把提交当公告。`01947` 的 A9 确保持学生产生的排序而改变教师监督目标，故只留这一对照。 |

- [DreamLedger abs-v3](https://arxiv.org/abs/2608.23863v3) 显示 v2 提交 `2026-08-26 20:22:12 UTC`，v3 `2026-09-02 08:30:28 UTC`，v4 `2026-09-07 20:44:12 UTC`；09-03 日页 Replacement 的动态 HTML 链接现指 v4，但 v4 尚未提交，不是历史版本。精确 v3 相对 [v2 说明](https://arxiv.org/abs/2608.23863v2) 增有等拒绝量随机对照、崩塌域反证、不同统计口径反侧；因此局部深入 v3 §V-B/Tables IV–VII，不重读全部旧版，也不把 v4 的实验回填。旧家族不作初次事件或新评分。
- [SKILL.state v3](https://arxiv.org/abs/2608.26263v3) 与[此前精确 v1 采用点](../../../08/28/README.md#skillstate)对齐：immutable procedure、mutable validated state、latest observation、丢弃中间推理链主命题未变；官方摘要/说明只有接收标签和版次，v2 同样标接收。v3 正文核心接口亦相同，未发现改变既有采用边界的明确勘误或安全更新；不据页数、文件体积或 Replacement 标签假定关键变化。
- [PARSER v2](https://arxiv.org/abs/2609.00575v2) 对照 [09-02 原 v1](../../02/README.md#residual-sparsification-via-output-importance-for-compressing-mixture-of-experts-llms)：均是以跨投影误差耦合改为 expert 输出代理目标；v2 说明是 EMNLP 接收，未显示新纠错或输出误差边界被改写。原有反例和未报告资源条件不因接收消失。只据已看摘要、官方说明及核心方法作局部判断，不宣称两个版本逐字相同。
- `02046` 的 abs-v1 措辞比 exact HTML-v1 强。标准审阅用精确正文，补看原文主动收窄的 §V/VI/VII/VIII/IX；对无动作、静态对象与实际动作对象分别辨证，不将两种原文表现并成规划已成立。

## 日频机构：实际入口、停止范围与保留项

| 来源 | 本次检查及处置 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按北京时间过滤到 5 条：Safety Overview 08:00、Astra 产品页 19:00、两项客户案例各 20:00、防御者支持计划 21:15。[Astra 发布正文](https://openai.com/index/gpt-6-astra/) 的默认开关、访问渠道、研究评测与生产不同配置是发布事实；系统卡已由 [Safety Overview](https://openai.com/index/safety-overview-gpt-6-astra/) 链出并归于[原 09-03 的同家族](../../03/README.md)。OSWorld 离线子集结果与 model+harness 合计的性能不能分辨模型、流程和验证协议的具体新增设计；附带数学证明不是本项目待收机制。客户案例与防御计划不给新的对照、实现或准入合同；无新增候选，不展开攻击能力或复现。原 Defense Factory 架构页首次公开日期缺口仍独立保留。 |
| SRC-ANTHROPIC | [日期快照](https://www.anthropic.com/news?destination=/leadership-organisations/beating-incumbents-fraction-their-budget?sort_by=created%26field_topics_target_id=All%26field_article_type_value=All%26page=41) 中可见 09-01 模型与 Enterprise Safeguards，之后谈到 09-10 透明度/风险更新；[当前 Research 目录](https://www.anthropic.com/research)及机构 `September 2/3/4 + Fable/Mythos/system card` 定点查证未识别 09-03 独立技术增量。复用原稿同家族日期，只表示这批可见材料，不宣称当前动态页完整历史。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 与 [Google Research RSS](https://research.google/blog/rss/) 各 100 条目标日定位；Gemini 3.8 / Fairwind 的 RSS 跨日，但原 [09-03 正式候选](../../03/README.md)已使用更早官方两事件，不按二次 RSS 计。[WeatherNext 3](https://deepmind.google/blog/introducing-weathernext-3-our-most-advanced-and-accurate-global-weather-ai-model/)领域预报按阶段暂缓。RSS 不是 Google Research Publications 完整历史；原报告中具名两页面的日期缺口未解。 |
| SRC-META-AI | [Research 入口](https://ai.meta.com/research/)未返回可夹住本日的日期目录；[实际可见 Research 版本](https://ai.meta.com/research/?trk=article-ssr-frontend-pulse_little-text-block) 与 `site:ai.meta.com/research` / `site:research.facebook.com`，`after:2026-09-01 before:2026-09-06`，FAIR/开放模型范围补检；只有常设目录或窗外已知说明。搜索/目录有界，不标零命中或全历史。 |
| SRC-QWEN | [Research 目录](https://qwen.ai/research)定位到 Qwen Drive 09-03 加入条目；[其 arXiv v1](https://arxiv.org/abs/2609.00111v1)已由[原 09-02 Daily](../../02/README.md)记录首公开，后发索引不另算。[Qwen Code v0.23.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0) GitHub 发布 HTML 11:03:15Z；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 11:53:52.432Z 同日分发；仅复核 [#10793](https://github.com/QwenLM/qwen-code/pull/10793) 和 [#10470](https://github.com/QwenLM/qwen-code/pull/10470) 的授权边界、兼容性及维护者回归证据。[#9895](https://github.com/QwenLM/qwen-code/pull/9895)（08-24 已公开讨论）和 [#10233](https://github.com/QwenLM/qwen-code/pull/10233)（08-27 已公开讨论）分别是旧的 scoped memory 和每次调度隔离，不能改称本日首公开；不深读整份变更清单。 |
| SRC-DEEPSEEK | [官方研究和动态](https://www.deepseek.com/en/news/)与 [API Change Log](https://api-docs.deepseek.com/updates/) 的日期水位在 08-21 / 09-10，相邻发布间无具名 09-03 机制。运营状态页不作为模型机制。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)显示当前条目但不提供完整日期；[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) `time` 字段从 0.40.1（09-02 `09:20:41.955Z`）到 0.41.0（09-04 `11:01:04.740Z`）跨过目标日，[官方版本说明](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)交叉核对，未发现 09-03 独立新版本。 |
| SRC-TENCENT-HUNYUAN | 仅复用原日报已见截图的限制；动态研究目录保留项目的平台停止界线。本次未访问、未换入口、未重试、未做替代检索；不支持零更新结论。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 可见最新为 08-26，[官方 New Released](https://docs.z.ai/release-notes/new-released)可见最新同为 08-26；在所见目录与目标日无具名 GLM 机制，不从日期截尾推全站无遗漏。 |
| SRC-BYTEDANCE-SEED | [官方 Publications](https://seed.bytedance.com/en/public_papers)在日期目录明确从 09-01 到 09-19，中间无 09-03；[Research 入口](https://seed.bytedance.com/en/research)补查同日技术文章，无确认事件。未扫描全年。 |
| SRC-BAIDU-ERNIE | [中文 Blog](https://ernie.baidu.com/blog/zh/)当前指向主页；[可见官方 Research/Blog 目录](https://ernie.baidu.com/research) 的相邻日期为 05-09、11-05。目标日没有匹配条目；目录不能证明未公开或已移除的技术文章为零。 |
| SRC-XIAOMI-MIMO | [官方 Paper/Blog](https://mimo.xiaomi.com/)可见论文分组与博客入口，目标日无可复查的完整发布分档；限定品牌官方域和 `September 3, 2026` 的技术补检没有稳定日期/原件，报告按检索受限，不用当前网页空项排除发布。原 `0.1.14` 归属口径保留，不据旧文字再记入。 |
| SRC-MINIMAX | [官方模型 Blog](https://www.minimax.io/blog)附近日期 08-13 / 10-19；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)可见到 09-19（MiniMax Code 技术页），未见 09-03 技术条目。模型目录与可见 Agent 日志只作局部覆盖，不接收无关站群结果。 |

`SRC-TENSORRT-LLM`、`SRC-LLM-D` 等按需入口仍只在原窗有明确项才触发；本次新增论文或 Qwen release 的原件按主题已定点读取，不把厂商更新推断成其他框架有新 release。外部保留项的重开必须有具名材料或获准的原始导出，不重复询问同一目录。
