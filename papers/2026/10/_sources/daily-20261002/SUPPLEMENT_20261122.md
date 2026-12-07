# 2026-10-02 Daily：2026-10-01 自然日补查

执行：2026-11-21～22（Asia/Shanghai）。只补北京时间 2026-10-01；[发现停点](DISCOVERY_20261121.md)保留初始线索，[原 arXiv 记录](ARXIV.md)仅描述 09:00 滚动窗原运行。来源原文是本文判断依据；未运行作者代码、未重现实验。

## 官方 arXiv 批次和停止点

补查读取 [官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-10-01)，`date=2026-10-01` 且 `subject` 分别取下表十二分类。抓取原页在 `/private/tmp/daily-oct02.ad7HfJ`，各分组 `showing X of X`，停止于该日分组尾，不扫后续日期。头部为 `Thu, 01 Oct 2026`；[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)的纽约晚间发布对应北京时间次日上午，批次标签与实际 v1 提交日期可不同。原报告所见旧目录不是「空批」；其同一早间公告被前一报告的旧滚动窗覆盖过一部分，本次按授权只补未处理事件。示例：DEdit、DLFP 的 abs 显示提交日 09-29，ALR 为 09-30，三篇都在 10-01 分类 `New` 组；不用 `Submitted on` 代替公开日，也不按 HTML 页眉补造时刻。Cross-list 只供发现；若首次公开证据较早则不重计。

| 分类 | New / Cross / Replacement | 本次主题 |
| --- | --- | --- |
| cs.CL | 115 / 64 / 90 | LLM 架构、训练/蒸馏、位置/长上下文、解码、评价 |
| cs.LG | 256 / 175 / 212 | foundation model、后训练、优化、MoE、状态与长期边界 |
| cs.AI | 133 / 261 / 222 | Agent 记忆、安全/工具、规划、推理、评价 |
| cs.DC | 18 / 9 / 18 | 大模型并行、缓存状态、运行与调度 |
| cs.CV | 187 / 38 / 129 | 多模态基础模型、视频生成、World Model |
| cs.RO | 127 / 17 / 60 | VLA、动作生成与闭环规划 |
| cs.AR | 2 / 3 / 5 | LLM 硬件路径、内存/带宽、kernel |
| cs.PL | 4 / 4 / 3 | LLM 编译、推理运行契约 |
| cs.OS | 5 / 4 / 1 | Serving 运行、推理 profiling 与资源管理 |
| cs.PF | 1 / 4 / 5 | 性能、调度与评价边界 |
| cs.IR | 16 / 13 / 12 | LLM RAG、检索、记忆 |
| cs.MA | 9 / 18 / 7 | 多 Agent 交互与执行契约 |

十二类原页分组共 2,247 行（New 873、Cross 610、Replacement 764，含跨分类重复），按 canonical arXiv ID 归并观察到 1,540 个身份（New/Cross 1,037；Replacement 503）。这是**宽公告目录**的解析计数，不是相关题摘、首次公开、已审阅或候选分母。主题定位按上表在标题中使用常见术语与同义表达，并补看相关标题、显式错误信号及现有 owner 的已识别版本；只对可能相关者读完整题摘，有实质命题再转 exact HTML，ALR v1 例外取必要 PDF 页。明确领域应用或普遍无关研究不扩成逐条审阅队列。代表性判断见下方。

已有效处理、只去重的同批身份：`2609.38201` TomasuLLM、`2609.39334` SpecScale、`2609.38706` KV provenance、`2609.38981` Vosti、`2609.39819` KVTether、`2609.39131` HBF、`2609.39235` Planning Limits、`2609.39350` HAPMoE，均核到 [10-01 原候选表与证据](../../01/README.md#3-候选与判断)。不平移日期、重评分或把已采家族计成今天新增。

## 官方工程及机构来源差额

- OpenAI [News RSS](https://openai.com/news/rss.xml) 滚动快照按北京时间日期核 1 个同日事件，不把 1,421 项历史总量当作本窗命中；[The Den](https://openai.com/index/the-den-family-social)正式正文是零售/内部工作采用案例，工时来自使用方陈述、没有可分离机制或匹配系统评价，贡献前关闭。原 `The eternal complement` 与 `Albertsons` 两项继续由原窗口记录支持。
- [DeepMind Blog RSS](https://deepmind.google/blog/rss.xml) 100 项中对应 1 个同日家族：Gemini 4 Argon。沿用 [10-01 已有候选](../../01/README.md)及原案的首公开 UTC → BJT 定点证据，RSS/Blog 并非另一项发布；没有把 `dateModified` 或转载当重要修订。 [Google Research Blog RSS](https://research.google/blog/rss/)同批 100 项按北京时间无日内条目；Research pubs 目录的首公开定位仍受限，两个分组不能相互替代。
- [Qwen Code 发行](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260930.57e720bc97) `published_at=2026-09-30T22:19:59Z`，即北京时间 10-01 06:19:59；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)的 `2026-09-30T22:35:03.417Z` 是后续包登记，不作为首公开时间。先对前一只读 nightly 变更目录去除已出现项；诸如 [#12851](https://github.com/QwenLM/qwen-code/pull/12851) 已出现，不混入新增。真正的相关变化集中于 [#13064](https://github.com/QwenLM/qwen-code/pull/13064)、[#13069](https://github.com/QwenLM/qwen-code/pull/13069)、[#13071](https://github.com/QwenLM/qwen-code/pull/13071)、[#13101](https://github.com/QwenLM/qwen-code/pull/13101)、[#13088](https://github.com/QwenLM/qwen-code/pull/13088) 的变更说明与测试覆盖。其它普通维护没有进入深审队列。工程可读入口不补全 Qwen 动态 Research。
- [Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 只核当日 `time` 登记，无命中；不是全站零研究。其他日频沿用明确未变化的原证据；混元动态入口按用户指示停止，不复访、不重试、不替代，原记录不外推至补充窗口。未触发每周入口。

## 当日筛选和关键更正

- 防御性工具授权条目 ActionGuard 在常规切片显示为 AI Cross；定点核 [作者 primary 类别 cs.CR 的同日 New](https://arxiv.org/catchup?subject=cs.CR&date=2026-10-01#2609.39450)，不把 Cross 当首发，也不扫 cs.CR 整类。只保独立授权判定与拒绝边界。

- [EHR2Trace](https://arxiv.org/abs/2609.38193v1) 完整题摘明确是临床患者事件、处方语义及 EHR 转换/时间泄漏；日期仍不需扩查，按领域范围关闭。不把这种关闭理由套到通用表示/学习理论。
- [Intrinsic Sequence-Likelihood Confidence v2](https://arxiv.org/abs/2609.19942v2) 公告只是校正作者名、邮件与致谢，不增加实验命题；[RICE-Alpha v2](https://arxiv.org/abs/2609.34004v2) 为对应作者字段，不恢复领域投资研究；[Privacy-Preserving Full-Body Meshing](https://arxiv.org/abs/2609.34768) 的公告为作者撤回，不采用、不评分；另有金融 LLM 稿 [2608.12283](https://arxiv.org/abs/2608.12283) 的错误撤回信号，非项目范围且不以旧稿支撑正面结论。上述只核信号，不展开与判断无关的版本历史。
- [Detectable Only Where It Is Confounded v2](https://arxiv.org/html/2609.10830v2) 上一有效采用见 [09-11](../../../09/11/README.md)。本次核 §3.3、§6–7、App. B：校正中段 non-member 构成、13B edit-gap、组合控制方向；原件明确 v1 实测结果未变化。Ch72 实际采用的是 duplication / 对照身份与可识别性边界，不依赖此次更正的方向、单点差值或构成枚举。不重评分，不改原记录。
- [Three Ways Classical Test Theory Can Mislead About LLM Judges v2](https://arxiv.org/html/2609.29709v2) 上一有效采用见 [09-25](../../../09/25/README.md)。核三项 gold-computed null、Livingston–Lewis 差值解读及 Brennan 的 Φ(λ) 估计替换；不得继续引用旧差值作准确性证据。Ch66 已采用的是先声明 scorer facet 和 estimand、把一致与准确分开，不依赖被纠正的单值。不重评分，不改既有评分。
- [FlashForward v2](https://arxiv.org/html/2609.32540v2) 定点对 [09-30 原审](../../../09/30/README.md)：官方评论补项目页，v2 的两时间尺度、共享 renderer history 的复用与清洁 anchor 的分工仍支持原命题；未将版本号或新增项目链接当重要机制事件，也未替换旧计时。
- [Agent Error Dataset](https://arxiv.org/abs/2609.40111v1) 把错误/诊断扩成训练集合；单凭题摘的 corpus scale 或加入训练的改善不能替换真实状态级归因。此处不把其样本总数当有效因果验收分母。[IronMind](https://arxiv.org/abs/2609.39403v1) 为特定手部平台与相机坐标迁移，在工具部署要求外不采用为通用 VLA 表示或闭环保证。[Multi-Link Safety Filtering](https://arxiv.org/html/2609.40007v1) 仅留已有 runtime shield 的受控机械臂工作点，不把防碰监测结果当开域安全或 agent 权限机制。

以下是有明确长期关系但不改变本日报告所采用判定的代表性题摘要点，留作将来确有新对照时的查找入口，不作候选得分或正面证据：

- [MotionWeave](https://arxiv.org/html/2609.39324v1) 以动作相关预测、token 复用与条件适配组成受测 pipeline；MetaWorld 同种子和逐步增加模块支持配方而非可单独依赖的 transition oracle，当前正文不将其重复作为 World Model 的常设论点。[LOCI](https://arxiv.org/html/2609.40222v1) 则实际改变显式稀疏历史与 recurrent state 的预算分工并有同配方对照，作为区别样本入选。
- [Uncertainty-Aware Consistency Distillation](https://arxiv.org/html/2609.39132v1) 以多路扰动与估计的 teacher 不确定性加权一致性目标，四步视频对照不能区分所有组件对真实不确定性的贡献，单步未成立；留局部配方，不增设一条发布期生成机制。[PARK](https://arxiv.org/html/2609.38978v1) 的取证质量和完整延迟可分测，故保留不同工作点。
