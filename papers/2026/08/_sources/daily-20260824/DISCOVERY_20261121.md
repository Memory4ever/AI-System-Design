# 2026-08-24 Daily：08-23 自然日增量补查

执行：2026-11-21 20:22–20:31（Asia/Shanghai）。只补北京时间 08-23 自然日内首公开或实质修订；原 09:00 滚动窗、26 行和 §4 证据复用。同日[补查前档案](baseline-before-supplement-20261121.md)只重新定位了相对 Books 链接，原候选日期、标题、原文 URL、评分、处置与证据未改。未触发按需源，未扫周频源；目录和元数据只限定各自的可见切片。

## arXiv：直接公告日期与注册日期交叉

- 定点打开 [arXiv 日期回溯](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-23)，仅置换 `subject` 为 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，固定 `date=2026-08-23`。12 个请求均返回 HTTP 200，页标题为相应分类的 `Sun, 23 Aug 2026`，无 New/Cross/Replacement 小节或当月 ID；未进入其它列表或分页。相同 `cs.CL` 入口 08-22 无小节，08-24 有 70 new、17 cross、52 replacements；**邻日仅对照，不当作补窗题摘队列**。
- [官方公告/发号规则](https://info.arxiv.org/help/availability.html)在纽约周五、周六无例行公告；周日 20:00（EDT）对应北京时间周一 08:00。月档 [cs.CL](https://arxiv.org/list/cs.CL/2026-08) 首屏是月份 ID 清单，不作日公告证明，不扫 2539 条。API 对 `cat:cs.CL AND submittedDate:[202608221600 TO 202608231559]`、`start=0`、`max_results=1` 报 56 条提交；只用作“周末仍可提交”的反例，未用 API 提交当公告，未扩扫提交清单。
- [DataCite REST](https://api.datacite.org/dois)用 `client-id=arxiv.content`，`query=registered:[YYYY-MM-DDT16:00:00Z TO 下一日T16:00:00Z}`，`page[size]=3`、`sort=registered`。用返回的总数核边界：北京时间 08-22=0、08-23=0、08-24=1,021、08-25=2,205。两相邻正对照只看首批字段，不穷举页面；总数是全学科登记记录，不是论文数量、实际公告时间或首公开量。
- 只核现有同日身份 [XPerf v1](https://arxiv.org/abs/2608.20370v1)作为具名对照：唯一 v1 原提交 `Fri, 19 Jun 2026 17:17:04 UTC`；[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2608.20370)同名、客户 `arxiv.content`、`findable`，`created=2026-08-24T01:37:47.000Z`、`registered=2026-08-24T01:37:48.000Z`。早提交到登记区间本身跨多日，不能据此独立限定首公开；与周末日期回溯、公告时段与相邻批次一起说明为何不从原材料搬来补窗。

上述支撑本窗指定分类的常规 arXiv 新告及修订未见结果；不排除作者独立渠道、非例行的变更或没有日期标记的更改。

## 日频入口与停止位置

| 清单源 | 实际检查与停点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)对应[官方新闻 RSS](https://openai.com/news/rss.xml)实际解析 1,421 项 `pubDate`，只按北京时间筛选 08-23；前界 Intelligence Age 08-20，后界 [GPT‑5.6 in Kiro](https://openai.com/index/gpt-5-6-in-kiro) 08-24，窗内无 RSS 项。不是对未进 RSS 的材料或静默修订作否定。 |
| SRC-ANTHROPIC | [Research Publications 日期列表](https://www.anthropic.com/research?hsLang=en) 08-26 → 08-18 夹逼，未见 08-23；浏览至 08-18 即停，领域材料不展开。 |
| SRC-GOOGLE-AI | [DeepMind Publications 首屏](https://deepmind.google/research/publications/) 08-26 → 08-05；[News 第 2 页](https://deepmind.google/blog/page/2/)看 8 月切片，日粒度目录与正文分开。Google Research [公开目录](https://research.google/pubs/)及 NLP、Machine Intelligence 主题切片不能按 08-23 首公开分日；以官方域、`after:2026-08-22 before:2026-08-25` 和 LLM／multimodal／Agent／training／evaluation 定点补检第一批结果，日期型搜索未给当日可核的原始项，未扩大到全年目录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 [Blog 可见首屏](https://ai.meta.com/blog/)（最新日期项至 07-27，非完整 8 月目录）；[Publications 索引](https://ai.meta.com/research/publications/)返回不可用提示。用官方域 `after:2026-08-22 before:2026-08-25`，FAIR／model／publication／infrastructure 定点补检首页，未恢复当日目录；不写全覆盖。 |
| SRC-QWEN | [原博客入口](https://qwenlm.github.io/)停在 2025 并链接新站；[新 Blog](https://qwen.ai/blog)无可读日期索引，官方域精确 `2026/08/23` 补检未给落窗的技术博文；[Qwen3.8-Max 官方原文](https://qwen.ai/blog?id=qwen3.8)为 08-03。对有明确事件线索的 Qwen Code 只核 npm 前后日与精确 GitHub release，进入一项，见下。 |
| SRC-DEEPSEEK | [官网研究入口](https://www.deepseek.com/)及[官方 API News 侧栏](https://api-docs.deepseek.com/news/news251201/)的 09-10 → 08-21 日期夹逼；08-21 V4-Flash-Vision-Exp 不移入本窗。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)首条日期是 2025-11-07；[MoonshotAI 公开仓库目录](https://github.com/orgs/MoonshotAI/repositories?type=all)与 [Kimi Code Releases 首屏](https://github.com/MoonshotAI/kimi-code/releases)为可见快照。对 Kimi 模型及 Agent 的 08-23 官方域定点检索未给当日原件；未把当前仓库更新时间或当前 Release 首屏当历史全覆盖。 |
| SRC-TENCENT-HUNYUAN | 动态 [Research](https://hunyuan.tencent.com/research)平台已有明确停止访问；本轮未执行访问、未绕开。不见材料不是零结果。仅如平台主动恢复并允许查看本日原目录，或用户提供该日官方清单原件，定点重开。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research)前两条 08-26 → 08-14；[New Released](https://docs.z.ai/release-notes/new-released)08-26 → 08-18。两个栏目日期是各自公告口径，不互相替换；没有 08-23 条目。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)选题页和 [Publications](https://seed.bytedance.com/en/public_papers)默认日期降序首屏；页面公开初始数据 `loaderData` 返回 19 条，末条 08-06、`has_more=true`。08-26 → 08-18 跨过补窗，至此停止，不把目录 278 条作当天命中；`?page=2` 静态响应仍同首屏。 |
| SRC-BAIDU-ERNIE | [原技术博入口](https://ernie.baidu.com/blog/zh/)与其 [Research / All](https://ernie.baidu.com/research/) 的 11-05 → 05-09 日期夹逼；[ERNIE Release 页面](https://github.com/PaddlePaddle/ERNIE/releases)只查公开切片，官方域 08-23 窄检索未给具名发布。 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/)及 [XiaomiMiMo 官方仓库目录](https://github.com/orgs/XiaomiMiMo/repositories?type=all)，可见 Paper 日期至 06-29，查日期索引与已知 Agent 仓库，不扩审普通修复。[MiMo-Code #2218](https://github.com/XiaomiMiMo/MiMo-Code/issues/2218) 是 08-23 页面日期的 Windows 语音输入检测故障报告，未披露可核机制或修复，不入选。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文研究博客](https://www.minimax.cn/blog)列表均可见 10-19 → 08-13 日期夹逼；[Code Tech Blog](https://code.minimax.io/docs/techblog)目前可见历史到 09-19；[官方仓库目录](https://github.com/orgs/MiniMax-AI/repositories?type=all)仅做 08-23 可见日期切片，不把更新时间当 release。 |

## 准入与证据：Qwen Code 精确夜版

1. **实际公开口径。** [npm 官方 registry packument](https://registry.npmjs.org/%40qwen-code%2Fqwen-code)读取 `time` 的相邻日期：`0.22.0` 是 `2026-08-22T14:56:59.352Z`；`0.22.0-nightly.20260823.1007bcacfc` 是 `2026-08-23T00:45:54.429Z`（北京时间 08-23），`gitHead=d3cf1d699b880c0346c6660d6d0106891b976027`。精确[夜版 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0-nightly.20260823.1007bcacfc)的 `datetime=2026-08-23T00:47:06Z` 与 npm 是两个事件字段、同一北京时间自然日；release tag 指向同一头，下面比较的是精确 tag 发布内容，不宣称 CI workflow 在 npm CLI 内执行。[稳定 v0.22.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0) `datetime=2026-08-22T14:58:36Z`，其基线 npm `gitHead=1c3a385d9bc83e0b2a1ce5a24454ce1d090595fb`；[前一夜版](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.14-nightly.20260822.7a4566cb3b)和稳定记录都未列下述三 PR，当前夜版明确以稳定 tag 为差分起点。08-24 夜版在窗外。源 PR 先公开，不能说本日首披露实现思路；本次是精确交付发布事件。
2. **贡献准入。** 两个原先混同的边界在发布中实际改变：读取声明不再取得求值能力；能看到同一代码版本的旧运行不再因此有资格发布兜底评论。局部、但可复用的工作流安全/正确性合同，`2 + 2 + 2 = 6`，受影响范围深入。15 个变更说明已浏览，PR 不另计家族。相对 artifact URL 兼容、界面状态调整等未改变上述机制，不单列；未遍历其余差分。
3. **声明读取。** [#9325](https://github.com/QwenLM/qwen-code/pull/9325) **What this PR does / What this narrows**：把元数据的求值移到不执行声明的受限字面量解析路径。代价是拒绝曾被接受的计算式元数据，不是透明重构。作者对现有测试中的 42 个元数据例做旧新差分：19 相同、13 同拒、10 新拒旧收，没有同收却取不同值；这不是任意输入兼容、无限资源保护或整个 workflow runtime 安全的证明。
4. **评论提交。** [#9716](https://github.com/QwenLM/qwen-code/pull/9716) **Why it's needed / Evidence**：同一 head 的并发运行被替代时，head 身份检查不足；整条 run 取消且上游一起被取消不应发布兜底，单 review 超时仍保留提示。作者证据为修前 PR 评论、验证矩阵与静态 workflow 校验，未给修后在线重复试验。[#9634](https://github.com/QwenLM/qwen-code/pull/9634) **What this PR does / Evidence / Risk & Scope**：Aone 写路径另在评论提交前按本次抓取的 diff 验证定位；证据缺失拒绝发布，不可定位的严重发现降级为带出处的摘要，建议丢弃并计数。代价是要留存并验证 diff；该 gate 不改 GitHub 写路径。作者报告实测限 scratch 合并请求、macOS、a1 CLI v0.2.51 与受控夹具，不证明所有 provider、竞争窗口或跨平台效果。只采防御与正确性边界，未运行包、验证线上行为或复现作者结果。
5. **Books。** [Ch81](../../../../../books/part-07-agent/81-workflow.md) 的 “从 Digital Workflow 到 Governed Materialization” 已要求无须动态表达时用静态模板并将物化置于 gate 后；“Cancellation 必须由 Scope Owner 发出”已区分子操作结束与父 scope 取消，“Verifier Evidence 必须绑定生成它的 exact code state”要求核对证据与具体版本/生命周期。相邻 [Ch72 的 Effect-time Authorization](../../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)还将解析/提案能力与真实提交资格分开。此夜版补充具体局部反例，未改变 owner 已有的三条设计判断。已有覆盖，不写 Books。

首批周末边界/代表排除经 `/root` 校准；独立批准进入的仅上述精确夜版。报告级终审是另一步，不把准入视作通过。
