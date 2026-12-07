# 2026-09-02 Daily 补查：初始查漏

目标 2026-09-01 北京时间自然日。原 09:00 滚动窗和原 129 个候选家族、日期、评分、证据及原终态保留不动；只补漏，邻日按精确身份对照。以下不代表候选完成或日级验收。

## arXiv 直接日页

[官方 09-01 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-01)固定日期置换 12 类；每个分组显示数等于总数。原日报 Wed Sep02 的集合与今日补窗不同，不互改日期。跨类不加总，主题查漏不重建全量候选池。

| 类别 | New / Cross / Replacement | 类别 | New / Cross / Replacement |
| --- | --- | --- | --- |
| cs.CL | 233 / 66 / 294 | cs.LG | 185 / 151 / 258 |
| cs.AI | 181 / 247 / 361 | cs.CV | 260 / 57 / 176 |
| cs.DC | 5 / 5 / 15 | cs.RO | 68 / 20 / 56 |
| cs.AR | 9 / 1 / 3 | cs.PL | 2 / 5 / 5 |
| cs.OS | 1 / — / 3 | cs.PF | 1 / 3 / 7 |
| cs.IR | 25 / 26 / 35 | cs.MA | 7 / 18 / 38 |

定点查两份已验表 09-01/02 的编号后，以 `long-context/KV、OPD、RLVR、MoE、世界模型/具身、Agent/harness` 等常见题词找线索。New 待完整题摘：`2608.29846` 样本蒸馏多样性、`29978` MoE 目标组合、`30530` 浏览器环境验证、`30632` RLVR 梯度选择、`30811` 长上下文压缩、`29029/29434/30067` 动力学、几何目标与 policy 模型、`29588` 条件图走访与蒸馏、`29322/29904/29910/30692` 视频生成/交互/隐状态、`28718/29208/29242/29749/30643` 具身测量与执行条件、`29641` Agent 工具名与参数的训练分责。明确科学方程、领域 PDE 等不纳。Replacement 先查当前实质信号，不默认见一项扫全篇：`2510.22876` ragged tensor 正确性、`2608.27128` KV 低秩纠正、`2608.16947` MoE serving、`2608.20743` 受限多模态投机、`2608.03276` KV task protection；相邻已处理的 v1 不记第二次或以当前版本物化旧结论。

## 时间源与机构线索

- [OpenAI RSS](https://openai.com/news/rss.xml)（1,421 项）本窗 3 项。21:00 +08:00 的 [Path to Astra](https://openai.com/index/path-to-astra/)已在 09-02 原窗作为同一事件审阅，不重复。20:00 的 EHR 产品接入及 09:00 的律所案例按范围/实际机制处理，不以合规宣传或用户增长作证，不接触疾病或客户原始数据。
- [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 项无本日日期命中，不能代替 Research/Blog 日录；[Google Research RSS](https://research.google/blog/rss/) 100 项有[TimesFM-3](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)一次，原时间折北京 09-01 01:19（页面标 08-31）。只按是否有可迁移至 Foundation Model 的变量接口/规模与公平对照初筛，不把专用预测指标当 LLM/Infra。Agentic Video 既有声明/时区见原 09-02 表，暂不改原归属。
- [Qwen Code npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)、[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)本窗均无分发版本。不替代模型和 Research；已归原报告的 Qwen-Drive/FlashKDA 不重算。DeepSeek Vision-Exp 08-31 的权重/卡片与 09-01 的运行配方需要当作独立发布，不把部署文档当新模型机制；同一规则在 09-01 补查中只检前日开权重。腾讯混元动态 Research 已有平台停止，本轮不复访绕行。

## 本日续查与停止位置

检查日在 2026-11-21 北京时间；[原稿快照](baseline-before-supplement-20261121.md)与补查前 Git blob `70b4cd4c4cc4d6a5190ba70297442adf8e3d11c5` 一致。现有已验材料只按精确论文号、版本与公开事件查询；不从两份相邻报告反推漏项的贡献，也不拿首份工作稿标成独立验收。

| 来源 | 实际入口、切片与处置 |
| --- | --- |
| SRC-OPENAI | 复核上列 1,421 项 RSS 的 3 个目标日 `pubDate`；[EHR](https://openai.com/index/chatgpt-connects-health-records-and-healthcare-sources)只支持接入/管理产品事实，没有新通用训练或隔离机制，[律所案例](https://openai.com/index/gilbert-tobin)的既有工具和治理应用也不准入。Astra 原稿已审，不再读其他附件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)精选和 [News](https://www.anthropic.com/news?s=09) 定点到 [EFS](https://www.anthropic.com/news/enterprise-frontier-safeguards)，官方 `datePublished=2026-09-01T00:00:00.000Z` 与展示日一致；`dateModified=2026-10-21T19:53:59.000Z` 是另字段。旧 08-31 安全声明已在原 09-01 表，未读相关攻击附件。EFS 的公开职责划分入选，不作上市或安全认证。 |
| SRC-GOOGLE-AI | 两份 RSS 各 100 项按本窗取目标日；[DeepMind Publications](https://deepmind.google/research/publications/)日期切片到 09-01 [主动写作伙伴原文题摘](https://deepmind.google/research/publications/265605/)和 08-26 *Visual General Intelligence*。前者配置角色、触发时机与本地编辑器建议，证据为 16 人一周技术探针，未改变 Agent runtime 的状态/验证合同；TimesFM-3 的多变量、因果读入和原生预测实证限时间序列，不作语言模型或多模态系统设计证据。Google Research [2026年目录](https://research.google/pubs/)只有年/会议级字段的一段未能定日；原窗两具名日期未闭项不在补查中扩搜。 |
| SRC-META-AI | 查看 [Research](https://ai.meta.com/research/)、[Blog](https://ai.meta.com/blog/)当前精选，核原定点日期边界 09-06／08-04 和站内 09-01 模型/训练/多模态线索。未恢复目标日 Research Publications 归档；已有 09-02 Muse 事件不能证成本日缺失为零。 |
| SRC-QWEN | [模型目录 JSON](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) `data.articles[].extra.date` 共 41 项，08-26 20:30 +08:00 → 09-03 08:00 +08:00；[旧 Blog](https://qwenlm.github.io/blog/)只到更早编目，不用于日界。官方 Code npm 为 [08-31 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.3-nightly.20260831.3a0c4c6108) 之后的目标日切片无制品；Qwen-Drive 的原稿身份不搬。 |
| SRC-DEEPSEEK | [API Updates](https://api-docs.deepseek.com/updates/) 08-21 → 09-10；[模型作者历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp/commits/main) 两条新增是 `31ea11185e11ccafad1c385104188a9e3b648ad6` 09-01 02:50:12 UTC 支持说明与 `6821d6ad3681a4b137b066b76094fa82ebd0a380` 09:22:10 UTC vLLM 配方。部署说明只改文档，不从文档升级为新模型、框架实现变化或实跑。 |
| SRC-MOONSHOT | [旧 Kimi Platform](https://platform.kimi.com/blog)首条边界在 2025-11-07；[现行 Research](https://www.kimi.com/en/blog/)公开相邻模型记录 10-24→07-16，[Code 作者发布](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)与 npm 时间 `0.39.1` 08-28／`0.40.0` 09-02，保留原表 FlashKDA 精确 commit；不以 GitHub 组织更新时间冒充分发时刻。 |
| SRC-TENCENT-HUNYUAN | 不访动态目录也不改渠道；原用户截图可见最新 Aug28 不是本窗全覆盖。只在用户或来源主动补到原目录可读导出后，定点核接收材料。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)首可见 08-26 → 08-14，[官方发布说明](https://docs.z.ai/release-notes/new-released) 08-26 → 08-18；目标日未见具名新事件。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)精选和 [Publications](https://seed.bytedance.com/en/public_papers)第 1 页跨 09-19→09-01→08-31→08-26，止于相邻记录。作者[联合项目页](https://self-developing-agents.github.io/)直接标 09-01，包含三独立工作的问题、协议和结果。S³Gym `2608.31100v1` 与 Aspire `2608.31111v1` 同见当日 `cs.CL New`；Seed 目录 08-31 标签无时区，也无可见更早正文。HarnessDev 的 09-01 作者核心披露与 Seed 目录 09-01 同日；次日 `cs.SE New` 的 `2609.01437v1` 只作协议证据。同项目页不把三独立任务家族合一。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)日期 11-05→05-09，再到 04-30；原 [Research](https://ernie.baidu.com/research/)技术记录与本日主题核对，未定位具名公开变化；不覆盖未经定位的仓库制品。 |
| SRC-XIAOMI-MIMO | [Paper／Blog](https://mimo.xiaomi.com/)并复用原有日期依据；Paper 可定位 06-29，[Code](https://mimo.xiaomi.com/blog/mimo-code-long-horizon) 06-10、[工具调用原文](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) 09-27，不能用相邻样本证明日录完整；未取得历史日目录。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)和[中文](https://www.minimaxi.com/blog)日期 10-19→08-13→07-31，定点 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)可日期项；未见本日具名材料，不据首页排序外推全仓库史。 |

覆盖仅限到期日频入口。本窗没有另一个新会议批次或清单内按需版本的触发；具体作者项目页、作者模型仓、精确 Changelog 均是具名候选/发布的来源佐证，不扩大为周频 release 扫描。

## 官方公告：拟入、排除与修订

十二分类的目标公告只取已记录的 New / Cross / Replacement 末尾。查询按 LLM on-policy distillation / entropy / RLVR、动态 expert、KV 或长上下文压缩，工具/工作流监督与 RAG，World Model 潜在状态／动作／计划、视频生成测试时搜索、VLA 观测与动作采样，辅以相邻主类的相关题名浏览；没有逐项关闭全列表。只按主分类的 New 归一次家族，完整阅读以下题摘再决定；`Submitted` 是日期校对，不是公开事件。实际公告日用 [Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-01) 当日标签；[官方时制](https://info.arxiv.org/help/availability.html#announcement-schedule)说明 Monday 20:00 Eastern 属该次 Tuesday 本地批次，换算仍为北京 09-01。

| 主分类事件 | 精确身份与筛选理由 |
| --- | --- |
| cs.CL New | `2608.29846v1` student 局部熵方向改变 sampled-token teacher 接口的更新取舍；`2608.30632v1` 对比回答内和跨回答排序；`2608.30530v1` 对比浏览器验收与只读自评；`2608.30811v1` 固定 500/2000 token 对照分离图传播，入选但不把某一边当必要证据。同时收 `2608.31100v1` 与 `2608.31111v1` 两种不同的独立验收实验。 |
| cs.CL New 排除 | `2608.29978v1` 完整题摘、§3.2/§4.1/§4.3：冻结底座上的分层 LoRA 聚合和 evolutionary gate 是具体分支；对照仅能区分 Pareto 评分及层级门控，未闭真实动态活跃计算或最小服务成本，也不证明伪多目标选择实际替代路由/对齐机制。限已有跨目标报表的局部质量比较，关闭。不因作者录用重开。 |
| cs.LG New | `2608.29029v1` 直接并行生成多步 latent 和确定性回归的规划边界；`2608.29434v1` 同任务替换几何传感，暴露沿射线噪声及目标编码约束；`2608.30067v1` 两训练阶段有不同投影效应和实测探索差额，三项入选。 |
| cs.AI／cs.MA New | `2608.29588v1` 图走访和事后目的地信用，等预算/保度重连；`2608.29641v1` 以会话接口重建训练轨迹而非同一扁平 log，入选。跨列同题不重复。 |
| cs.CV New | `2608.29322v1` 可修订候选与重采样有预算反转；`2608.29904v1` 外部 world-model 信号接到单个采样流程且有物理/语义反侧；`2608.30692v1` 长链不可见状态与外观表现分离后直接隔离不同状态写入形式，达到深入门槛。`2608.29910v1` 几何 patch、静态/动态记忆、训练分布与蒸馏并改，§4 主表用未蒸馏与 §4.4 实时用已蒸馏两种身份，整体表现不能单独归于可更新状态接口；既有世界模型章已覆盖几何记忆与持久状态的区别，关闭而不认证 3D 持久性或通用实时保证。 |
| cs.RO New | `2608.28718v1` 对同 pipeline 标定的真实重建测量误差留基线；`2608.29208v1` 用动态步数与启动成本/实机反例定适用域；`2608.29242v1` 校验跨本体的视觉和动作两路反事实；`2608.29749v1` 带 solver 截断与轨迹目标的受控对照；`2608.30643v1` 等步数拆历史和跨帧监督，区分遮挡后进度与单技能。均只以受测条件进入标准审阅，不全读 benchmark 附件。 |
| cs.CL Replacement | [2510.22876v4](https://arxiv.org/html/2510.22876v4) 于 08-31 04:52:47Z 提交，9/1 公告。定点比较直接前版后，v4 §4.2 新列非投机的 batch-invariant 控制，重要修订；原 v1 已在 [2025-10-29](../../../../2025/10/29/README.md)。[2608.27128v2](https://arxiv.org/html/2608.27128v2) 实际 08-31 03:59:21Z 提交，晚来的 v3/v4 分别提交于 09-26/10-06；Catchup 当前入口指向 v4，不能用它复原 09-01。只核 v2 的摘要与 §4.4：同 fixed-set membership 修复、跨架构阈值和受测结论；相对 [08-28](../../../08/28/README.md) 的 v1 无实质增量。 |
| cs.LG Replacement | [2608.16947v2](https://arxiv.org/html/2608.16947v2) 精确提交 08-29 03:08:32Z、9/1 公告，版本注记明确从随机整数上界改为确定性常数界，实际读理论模型、路径舍入/组合与验证限定。现有旧日段落称 deterministic，冻结旧文本不将该词当作 v1 的证据或当作新事件已审。 |
| cs.AI Replacement | [2608.20743v2](https://arxiv.org/html/2608.20743v2) 文本改写和作者信息变动，但旧已引用的 §4.4 高分辨率/投机 prefill 瓶颈及直接评价未改；[2608.03276v2](https://arxiv.org/html/2608.03276v2) 接收标注，摘要与 §4.2 task guide/多查询成本条件未改；均不另收。 |

明确范围外的领域方程、PDE、纯领域指标与攻击/规避题线索不扩审；没有将浏览器功能检验或文本游戏评估解释成授权、逃逸支持或真实攻击能力。
