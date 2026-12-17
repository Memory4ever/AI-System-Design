# Daily Research — 2023-10-05

**规范：** V3
**窗口：** 2023-10-04 ～ 2023-10-04
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:28:47+08:00

## 1. 结论

首批三个具名家族已通过独立准入和局部证据复核：一项深入、两项标准。真值停止和额外采样都不等于内生纠错；逐题生成的示例可以替代外部例库，但小模型反例保留检索选择；模型不作答也可能得到零偏差分数。已有 Books 正文承载两项设计判断，另一项的局部 prompt 对照仅作日报证据，没有 Books 改动。候选尚不是全窗定稿。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 研究正文的目标日查询，定点打开同期官方 [W&B cookbook](https://developers.openai.com/cookbook/examples/third_party/gpt_finetuning_with_wandb)；既有 API 实验同步用法不入选。 | 未完成 | 研究目录历史日期边界待核。 |
| SRC-ANTHROPIC | [Societal Impacts 历史列表](https://www.anthropic.com/research/team/societal-impacts) 的 06-29～10-17 邻界与 [10-04 作者原文](https://www.anthropic.com/research/evaluating-ai-systems)；首批一项。 | 未完成 | 其他相关日源主题的 10 月历史边界待核。 |
| SRC-GOOGLE-AI | 两条 DeepMind 题录回溯同家族 arXiv 原件；当天 [Assistant with Bard](https://blog.google/products-and-platforms/products/assistant/google-assistant-bard-generative-ai/) 和 [球面 CNN](https://research.google/blog/scalable-spherical-cnns-for-scientific-applications/) 分别按未披露机制、主线范围排除。 | 未完成 | 余 DeepMind / Google Research 相关目录待查。 |
| SRC-META-AI | 待查 FAIR 历史目录及日期邻界。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-QWEN | 待查官方博客和同期项目记录。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-DEEPSEEK | 待查官方研究时间边界。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-MOONSHOT | 待查平台博客和官方项目时间边界。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-TENCENT-HUNYUAN | 批次约束：不恢复暂停源。 | 未完成 | 按授权保持暂停，本次不访问，不据此断言零命中。 |
| SRC-ZAI | 待查官方研究条目及 GLM 项目发布时间。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-BYTEDANCE-SEED | 待查源历史边界。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-BAIDU-ERNIE | 待查官博及 ERNIE 技术项目归档。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-XIAOMI-MIMO | 待核首发时间与本窗适用性。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-MINIMAX | 待查官方研究目录与项目归档。 | 未完成 | 本日原始查询尚未完成。 |
| SRC-ARXIV | [原始记录](../_sources/daily-20231005/DISCOVERY.md#当日索引与限定主题查询)：确版/DOI 核首批两篇；复原 10-04 New/Cross 的 cs.AR / cs.MA 当日段及 cs.DC 首 5 /14，cs.OS 目标日无栏；大类有日期索引但正文截在异日；DataCite 单页按 12 类和主题查漏。 | 未完成 | 缺大类当日正文分页及 Replacement；cs.PL/PF/IR 定点回放失败。后批五条组合日期到日、两条跨日材料未决；不把 850 条登记记录当候选或有公告的证明。 |
| SRC-OPENREVIEW | 两条家族精确题名定点；论坛及按 ID 路由拦截，但官方题录搜索返回相同 `odate` 2023-10-14（北京）、分别匹配论坛 ID。详见[日期回执](../_sources/daily-20231005/DISCOVERY.md#arxiv-与机构题录)。 | 已检查 | 两个 note 不是窗前公开稿；不从创建日、正式接受日或 2024 稿反推早期正文。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Large Language Models Cannot Self-Correct Reasoning Yet v1](https://arxiv.org/html/2310.01798v1) | 2023-10-04 | 分离标签停止、无标签改写和同响应数重采样，缓解把 oracle 或额外样本当成模型内生纠错的归因错误；3 + 2 + 2 = 7。 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80：Reflection 与 Retry 的区别](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别)。 |
| [Large Language Models as Analogical Reasoners v1](https://arxiv.org/html/2310.01714v1) | 2023-10-04 | 脱离人工标注或外部检索时，让模型针对当前题先生成示例再推理，增加一种可测的示例来源；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：受单次条件化、生成示例质量及基座能力限制；不能把有限收益抽象成示例来源的通用排序。 |
| [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems) | 2023-10-04 | 给出偏差分数被不作答掩盖的反例，并披露标准化接口与模型实际输入格式失配，要求把有效作答与接口条件写入验收；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：评测结果属于完整 Runtime Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity)。 |

## 4. 证据与知识整合

### [Large Language Models Cannot Self-Correct Reasoning Yet v1](https://arxiv.org/html/2310.01798v1)

精确 v1 §2、§3.1–3.3、附录 B 表 6、§7。初答、反馈、重答是不同调用；表 1 的 oracle 让真值决定停止，正确答案不会被后续轮改坏。表 2 的 CommonSenseQA（五选项）给随机选剩余选项同一停止权限：GPT-4 两轮随机达 91.0%，高于 oracle 自纠的 85.5%；GPT-3.5 的随机 87.9% 未超过 oracle 自纠的 89.7%，不是全列随机都赢。该比较拆出正向收益中选择/停止的作用，不把随机基线移到开放式答案。

去掉标签停止后，表 3 的默认温度 1、最多两轮下，GPT-3.5-Turbo-0613 的 CommonSenseQA 从 75.8% 到第二轮 41.8%（1 → 5 次调用）；GPT-4（论文记录访问 2023-08-29）的 HotpotQA 一轮 49.0% 不变、两轮 43.0%，不是每条切片每轮都降。GPT-4 的 GSM8K/CommonSenseQA 各随机 200 题，HotpotQA 100；GSM8K/HotpotQA 用 exact match，CommonSenseQA 用选项准确率。图 1 显示 GPT-3.5 可把对题改错；附录 B 表 6 几种反馈措辞不把这组 GSM8K 结果转成普遍改进。另行比较的 §3.3 表 4 使用不同的 GPT-3.5-Turbo-0301：完整 GSM8K 上，6/9 个响应的 debate 为 83.2%/83.0%，相同响应数的 self-consistency 为 85.3%/88.2%，不等实际 token、输入或延时预算。

可采用的是有边界的归因：停止是否用了真值、增加多少样本、以及允许覆盖正确旧候选必须分列；不能从有限 prompt 和基座推出模型不能自纠，也不能把有独立工具反馈的系统归为同一处理。供应端硬件、precision、总输入/输出 token、并发和 SLO 未披露，不能作成本或速度结论；本文未复现。Ch80 的 [Reflection 与 Retry](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别) 已把新样本/反馈/selector 分开，[误放行、误拒绝与允许修改的范围](../../../../books/part-07-agent/80-reflection.md#误放行误拒绝与允许修改的范围) 已要求保存旧候选、测试修订结果并保留独立真值来源。

### [Large Language Models as Analogical Reasoners v1](https://arxiv.org/html/2310.01714v1)

精确 v1 §4–5、§6 表 1/2/4 及 §6.6。一次生成先产生 (K) 条逐题问题—理由—答案，再在同一输出序列作答；部分编程题先生成有关知识。不是外部检索、参数更新或独立 verifier。作者在 GSM8K 的 GPT-3.5-turbo 以温度 0 测准确率：固定 5 例 76.7%，自生例 77.8%。表 4 的 GSM8K 小基座 text-curie-001 与 text-davinci-001 的检索分别 3%/11%，自生成 2%/9%；text-davinci-003 的 57%/61% 反转，该设置还用 in-context 演示如何生成，不能单归因于参数规模。

Codeforces 2023 A 级题，每题用温度 0.7 采 10 个程序，按全部测试通过计算 Acc@1/10，不是任选一个可部署输出。GPT-3.5-turbo-16k 只生成示例时 13%/25%，而固定 3 例 11%/27%（Acc@10 反退）；GPT-4 的 Acc@1 两者同为 17%。加知识与示例的组合有另外的增益，但改变生成文本、预算与条件。§6.6 的 50 个所选失败中既有不相关或解错的示例，也有示例正确却迁移失败，不能把错误比例当全样本分布。总 token、硬件、precision、并发和 SLO 未披露，不从省检索推出端到端更快。Ch74 的 [Instruction、Example 与 Schema](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema) 已要求校准例子质量、选择与预算；本日补一组有限的自生/检索分支证据，不建议据此改变默认选择或新增长期正文。

### [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems)

原厂说明的 [BBQ 一节](https://www.anthropic.com/research/evaluating-ai-systems#the-supposedly-simple-multiple-choice-evaluation) 披露部分模型得到 0，并经内部控制发现并未实际回答问题；因此分数必须与有效作答、题目可回答性和分母同报。这里不能断言是全部拒答、解析错误或内部偏差已降低。[HELM 一节](https://www.anthropic.com/research/evaluating-ai-systems#one-size-doesnt-fit-all-when-it-comes-to-third-party-evaluation-frameworks) 在统一协议下不使用 Anthropic 常规 `Human/Assistant` 格式，是评测条件与部署条件错位的厂内观察，不是实验量化的 HELM 普遍失准；统一协议仍可用于自身条件下的比较。没有受控模型版本、样本数、完整原始输出、比较误差、硬件或 SLO，不能给任何可迁移量值或偏差保证。Ch66 [公平目标的证据条件](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口-cue-不能代替真实群体与公平目标) 已分“有证据时正确作答”和“证据不足时正确选择 Unknown”，[Runtime Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity) 已要求把接口版本、实际配置、未响应/拒答与分母作为验收对象。

## 5. 缺口与下一步

- **可继续：** 首批三项证据及 Books 处置已局部独立复核，不再重读。后批从[七条具名题摘](../_sources/daily-20231005/DISCOVERY.md#当日索引与限定主题查询)接续：先校准已可定窗的 RAG robustness、FastGen、Ring Attention、Pause Tokens、MathVista；继续主题补检与范围内的重要修订，完成到期机构的实际历史目录范围。不把月表或 850 条登记簇变成逐项任务，不使用 arXiv Catchup，不扫 Weekly，不重开暂停的混元。
- **当前外部缺口（不替代上述普通工作）：** SRC-ARXIV 的 10-04 当日标题索引存在但大类分页正文未回放，近周 recent 默认上限为 25，不能恢复完整 New/Cross 或 Replacement。需要该日完整的相关分类公告页、同期分段存档，或足以独立确定具名版本日期的官方原件。此前先从已取回段和题摘证据继续，不用当日题头替代 ID。
- **日期仍未定的具名恢复点：** [Attention Sorting v1](https://arxiv.org/abs/2310.01427v1)、[PORTIA v1](https://arxiv.org/abs/2310.01432v1) 的正常最早槽和登记上界跨日。可继续核题录历史快照或同日官方公告中的确切 ID；取不到则明确隔离，不列作当窗候选，不作为正面证据。

## 6. 复核

局部复核者 `/root` 检查日期、首批实际查询范围、三项拟入选与两项排除（W&B 说明、状态通告），补核已知 OpenReview note 公开日期。非作者复读已落稿的 Self-Correct 确版标注停止与无反馈对照、Analogical 的检索和 Acc@10 反例及 Anthropic 原文的 BBQ／HELM 边界，分别核对 Ch80、Ch74、Ch66 对应内容。首批证据与 Books 处置通过，不将调用次数写成等 token，也不将厂商经验写成普遍评价失效。V3 机器结构校验通过。后批与全窗覆盖未验收，未签日级结论。
