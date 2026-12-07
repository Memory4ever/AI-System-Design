# 2026-09-23 Daily：09-22 北京自然日补查

仅补遗漏，原滚动窗与 40 行候选原封保留。目标日期过滤为 `[2026-09-21T16:00Z, 2026-09-22T16:00Z)`；原日的机构记录、日期恢复与有效证据只按具体命题复用。作者 `sep23_author`；此记录不是独立终签。未访问混元动态 Research、任何替代、周频入口或无触发的按需来源。

## 官方入口与停止点

- **arXiv**：实取 [Tue22 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-22) 十二个 `subject=cs.<分类>` 的单日完整批次；每段止于下一标题或表尾，`showing n of n` 均与[初见记录](DISCOVERY_20261121.md)一致，OS 无 New 段。结合[公告时间规则](https://info.arxiv.org/help/availability.html)与既有 Tue22 批标签交叉印证，公告归北京 09-22，Submitted 时间不作首公开推断。仅用题目定位 on-policy distillation/teacher、KV/prefix/cache、speculative decoding、P/D/scheduling/GPU kernel、world model/VLA、Agent runtime/检索；再读相关题摘、精确版本与当前页可见修订/纠错信号。不是对完整批次逐项关闭，不遍历所有 Replacement。按 ID 定点剔除相邻报告的 TreeSpark `22098`、共享 LR `22109`、WaveFront `23033`、SPLASH `23816`、H-Spec `24197`、SPECTRA `24847`，不重审已有效的机制与评分。
- **OpenAI / Google AI**：[OpenAI RSS](https://openai.com/news/rss.xml)两个目标日条目为第三方评估 `00:00Z` 与 Parallel `12:00Z`，区间外 Sol/Luna 和 prompt caching 仍仅原滚动窗处理；[DeepMind RSS](https://deepmind.google/blog/rss.xml)及 [Google Research RSS](https://research.google/blog/rss/)各100条，时间分别跨 2025-12-16 至 2026-11-18 UTC、2025-12-12 至 2026-11-20 UTC，目标日均无 `pubDate`。旧 Research 年级目录无法证明日级论文覆盖。
- **余下日频入口**：复用原始[机构账本](../../../_sources/daily-20260923/institution-screening.md)实际能覆盖 09-22 自然日的停止点，分别是 Meta Results 首项 09-07、DeepSeek news 09-10、Seed 原始 Research/Papers 可见旧列表及其目标日核验、ERNIE 倒序博客首项 05-09/指定仓 06-30、MiniMax 中英模型 Blog 08-13。只拓展下文具名机构日期／版本，不把旧的 org 样本、年级目录或空 SPA 当当天全组织零更新。Qwen 和 Z.ai 动态研究目录仍隔离；未复访混元。
- **Kimi / MiMo**：Kimi Code [官方 npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) `time` 零目标日版本；另一项目 Kimi CLI 1.51.0/1.52.0、MiMo-Code 0.1.15 沿用旧 release 及必要 PR 处置，不按不同的制品再计已有机制。
- **Qwen Code**：官方 npm 命中四项。Release HTML 分别给出 [第一夜版](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.3-nightly.20260921.2800e9bb4f) `2026-09-21T21:57:24Z`、[第二夜版](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.3-nightly.20260922.c5920f479b) `2026-09-22T04:37:12Z`、[正式版](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4) `2026-09-22T15:15:06Z`，均早于对应 npm 的 `22:13:24.307Z`、`04:55:49.746Z`、`15:32:25.511Z`。另一个 `0.24.1-test.notes-compaction.1` 只有 `09-21T16:17:09.637Z` 测试制品，没有独立技术披露。不把四个制品算四个家族；只对可改变 correctness 或接口边界的实际 PR 核变更。

## 代表性排除、重复与修订

| 事件 | 判断与停止点 |
| --- | --- |
| [OpenAI 第三方评估原则](https://openai.com/index/priorities-principles-third-party-assessments/) | 规定独立、审阅范围与公开沟通，不是新检测手段、风险评估结果或可验证部署保证；[相邻旧窗已关闭同事件](../../22/README.md#2-来源覆盖)，复用。 |
| [Parallel / Astra 客户案例](https://openai.com/index/parallel-cuts-time-and-cost-with-astra) | 并联网络检索与分析应用，节约时间/成本是客户自报，更换底座和工作流的贡献未隔离，不是独立基准或新验证机制。不是 Astra card 勘误。 |
| [Omics TA-OPD 23435v1](https://arxiv.org/abs/2609.23435v1) | 完整题摘的新增任务、评估与证据链绑定暂缓的生物序列应用；不因 OPD 关键词挪入通用训练。 |
| [MaskVLA 23565v1](https://arxiv.org/abs/2609.23565v1) | 主相机少量遮挡鼓励用腕部相机；完整题摘的可承接贡献限这种遮挡配方与指定 RoboTwin/ALOHA 指标；没有区分其特有的因果作用与已有模态依赖训练/数据增强，也不新建闭环接口。代表性负项，不把 VLA 主题一律排除。 |
| [γOPD 16937v2](https://arxiv.org/html/2609.16937v2) | LG/AI/PL Tue22 Replacement；[旧 v1 已采用](../../17/README.md#4-证据与知识整合)。对精确版本定点比较 §3 方法、§4.1–4.3 的主对照：v2 增一张 γ、mix、norm 的 AIME24/25 组件表，平均 53.65→57.56 属组合臂，另有独立分项；不证明各项差额相加。可见其余对应段主要为引文/版式；未发现修订推翻原采用的有界折扣、奖励与归一化分责。只是旧机制的附加消融，不重计家族、不替换采用版本。 |
| [PAGE v2](https://arxiv.org/abs/2609.22157v2)、[StepKV v2](https://arxiv.org/abs/2609.22158v2) | [LG Wed23 Catchup](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-23) 同在 Replacement（PAGE 另见 CL）；Tue22 New 采用精确 v1，不能把 Tue22 修订提交时间或 current 摘要倒灌本日证据，不在本补窗深审 v2。 |
| Qwen 版本包装 | 夜版与正式版重复的是同一制品推进。Review [#12369](https://github.com/QwenLM/qwen-code/pull/12369) / [#12370](https://github.com/QwenLM/qwen-code/pull/12370) 首发 09-21 `01:02:09Z` / `01:09:01Z`：digest drift 只提示不判 outcome；分母改由批准的计划确定，未计划声明仍令原 gate 失败，不称发布日出现新验收逻辑。CLI monitor 指南、[旧 batch catalog](https://github.com/QwenLM/qwen-code/pull/12254) 和[工具执行隔离](https://github.com/QwenLM/qwen-code/pull/12267) 先于补窗，不因进入 0.24.4 再计；未被标成已证生产保证。 |

## 具名机构时点与限制

- **Astra card**：[官方修订列表与相应表](https://deploymentsafety.openai.com/gpt-6-astra/protocolqa-open-ended)确为 HealthBench 配置更正、主文对新一版 alignment 评价追加说明并分别列新结果，并非旧页静默 editorial 差异；旧协议与新协议结果必须分开，不把同日附录或新闻 RSS 当成该更正的实际发布时间。还无法确定该事件是否落在 09-22 的北京自然日，故隔离，不补发无日期的新候选。
- **Opus 5.5**：[官方公告](https://www.anthropic.com/claude-opus-5-5)与[完整卡片](https://www.anthropic.com/claude-opus-5-5-system-card)仍只有日级；官方文档区分风险评估／fallback 与当前模型本体，时点不明不把约 16:24–16:31Z 的外部见证当最早发布原件，也不用 X 搜索的邻近帖子 ID 改写发布日期。
- **ZCode**：[官方英文 Changelog](https://zcode.z.ai/en/changelog) 3.14.0 标 09-19 有仓库 Wiki 异常上传修正，3.14.1 标 09-22 列草稿/配置身份/启动等修复，[当前公开仓库](https://github.com/zai-org/ZCode)的 3.14.3 历史行标 09-23（另有 GitHub release 制品时间）；不要合并事件。[当时采访](https://news.ifeng.com/c/8wcYtsn9u88)在 09-22 08:55 北京已记更早说明与 09-21 开源，作为“此前已发生”的旁证，不用报道代替源码或独立审计。3.14.1 未披露新的上传边界；未核到历史版与云端留存的独立可验对照，不宣称全修安全。现行动态研究目录的外部限制仍在。
- **MiMo V2.6**：[作者官方公告](https://mimo.mi.com/docs/en-US/news/latest/v2-6)明确于 09-22 开源权重、报告和训练资源；[官方 Pro-RL commit 历史](https://huggingface.co/api/models/XiaomiMiMo/MiMo-V2.6-Pro-RL/commits/main) `7b08b5a503deef319e6b371fd5b701526cd05a03` 在 `2026-09-21T19:58:58Z` 增加带文件哈希和大小的 [PDF 工件指针](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/commit/7b08b5a503deef319e6b371fd5b701526cd05a03)，北京 09-22 03:58:58，较前日空仓 `15:39:33Z` 不同。[当日同步报道](https://www.ithome.com/0/100/5496.htm)标北京 07:05:45 并记当日凌晨已发布，作公开上界的旁证。取同一天、同技术披露，不宣称上传秒数等于放开 access 或精确全球首发；固定 PDF 本次字节抓取超时，不声称与后来的 arXiv 正文字节相同。模型同题的异步混合 RL、统一 trajectory 和训练/采样分工已有 [2610.11959v1 的实际技术采用](../../../10/10/README.md#4-证据与知识整合)；不重列或改变邻外已验报告。MiMo-Code 制品与该模型报告不同。
- **MiniMax Testbed**：[官方 Agent Tech Blog](https://agent.minimax.io/docs/techblog#2026-09-22)按日分组在 09-22 下首发题名；[正文原始 Markdown](https://agent.minimax.io/docs/techblog/coding-agent-eval.md) §01–08 与结尾明确原仓 `14053355f39c` 的 CLI、事件和 reporter seam，Runner、评估任务协议与同状态 fork 是拟议工作。评估提案与更早 [09-19 harness 说明](https://agent.minimax.io/docs/techblog/minimax-code-harness)是不同事件，既无新测试实际运行，也不是 Code 0.5.2 安装制品。
- **论文具名归属**：正侧初版来自 CL New：`23697/24635`；LG New：`22156/22157/22158/22471/22254/24432`；DC New：`24639/24991`；AR New：`22335`；RO New：`23252`；CV New：`22293`。Cross 不重复。[KerColle 的 PACT 场次](https://pact2026.github.io/program/)正式会议在10月，未发现更早正文线索；[unalloc 的 Zenodo](https://api.datacite.org/dois/10.5281/zenodo.22761012) `registered=2026-09-15T03:02:17.000Z` 的类型是 Software、title 为 unalloc 工具，和本轮 `24991v1` 论文不是同一事件。精确评审见[日报§4](../../23/README.md#4-证据与知识整合)。

## 书稿差额

新增标准审阅保留可审证据和限制，尤其不把作者测量作本地复现。Ch29 已有共同 base 下 token 级教师分权与尺度边界（[多 Teacher 段](../../../../../books/part-04-training-system/29-sft.md#多-teacher-debate-把-supervision-变成版本化的集体状态)）；Ch70 已有 [按可审计资源与明确 policy 分摊](../../../../../books/part-06-ai-infrastructure/70-cost.md#共享-batch边际贡献与分摊政策要分开)。唯一书稿变更是 [Ch25 Action 接口](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-接口从命令条件到可验证后果)的一段和一条 Review note：原论证要求动作单位、坐标和时长，新段并不更改接口，只补充给定状态下的信息等价仍需跨编码验证输出与尾部的反例。root 独立 PRE/POST 已通过；无其他 Books、State 或索引变更。
