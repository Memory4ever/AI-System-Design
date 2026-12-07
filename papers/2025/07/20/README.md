# Daily Research — 2025-07-20

**规范：** V3
**窗口：** 2025-07-19 ～ 2025-07-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:16:09+08:00

## 1. 结论

本窗按北京时间 `[2025-07-19 00:00, 2025-07-20 00:00)` 检查。OpenAI 用自然语言证明和人工判分给出一次长时推理能力边界，不是 IMO 官方参赛成绩或训练机制披露。智谱的公开增量把既有离线 GUI 判分脚本接入训练 reward 插件接口；动作得分不能代替任务终态。

4 个候选家族均完成标准审阅及独立复核。OpenAI、NVIDIA 和 T-Bank 已有对应 Books 论点；智谱新增的是可配置 verifier 的版本事实，单来源调用合同没有改变，仅报告。未修改 Books。arXiv 常规公告空档由两侧非空原榜交叉支持；非 arXiv 不按周末判零，历史入口缺段单列。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 历史档](https://web.archive.org/web/20250719145916/https://openai.com/research/index/)前两条是 07-17 Agent/卡，下一日期 06-18；[官方回链](https://openai.com/index/first-proof-submissions/)与作者原公告标识、作者仓相交，确认本窗 IMO 评估。 | 已检查 | X 原入口受限；不依赖它恢复未披露训练细节，不认定证明快照何时首次可见。 |
| SRC-ANTHROPIC | [07-19](https://web.archive.org/web/20250719033603/https://www.anthropic.com/research)与 [07-21](https://web.archive.org/web/20250721034704/https://www.anthropic.com/research) Research 原档仅恢复同一框架；窄核 07-15 Claude 4 安全边界、合作 CoT position 论文公告早于窗。 | 受阻 | 原档未恢复完整历史研究卡片列表；需能覆盖本窗的发布日期目录或公开原件替代。 |
| SRC-GOOGLE-AI | [DeepMind 07-22 原档](https://web.archive.org/web/20250722223923/https://deepmind.google/discover/blog/)和 [Google Research 2025-07 月档](https://research.google/blog/2025/07/)均查相邻事件；Deep Think 正式发表 07-21；另核 07-17 Pubs 原档与 ICML 出展目录。 | 受阻 | Google Pubs 07-17 原档只有早侧、缺日级发布字段；月度 Blog 不替论文目录。 |
| SRC-META-AI | [07-21 Research 原档](https://web.archive.org/web/20250721211030/https://ai.meta.com/research/)和 [07-19/20 Blog 原档](https://web.archive.org/web/20250719225755/https://ai.meta.com/blog/)，近邻以 Seamless Interaction 06-27、AWS 案例 07-21 标界。 | 受阻 | Blog 已核；研究原档仅展示入口与主打项目，不足以封闭完整目标主题论文分段。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)的 06-27 TTS 至 07-22 Coder 相邻；[团队 2507 checkpoint 卡历史](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/commits/main)下界 07-21。 | 已检查 | 无本窗具名相关事件。 |
| SRC-DEEPSEEK | [当期主页原档](https://web.archive.org/web/20250719082012/https://www.deepseek.com/)与[官方 release log](https://api-docs.deepseek.com/updates/)；模型条目跨窗相邻为 05-28 R1 与 08-21 V3.1。NVIDIA 蒸馏另记作者源。 | 已检查 | 无本窗 DeepSeek 自身的新发布证据。 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/blog/posts/changelog)的 07-11 K2、07-17 Playground；[K2 正式仓 07-16～23 历史](https://github.com/MoonshotAI/Kimi-K2/commits/main/?since=2025-07-16&until=2025-07-23)内技术全文 commit 在 07-22。 | 已检查 | 只判断既定主题及对应平台/研究仓；不把后续正文回填。 |
| SRC-TENCENT-HUNYUAN | [Research 官方入口](https://hunyuan.tencent.com/research)按本项目既有停止指令（Learning State）不继续访问、不尝试镜像或替代访问。 | 受阻 | 缺本窗授权可审 Research「全部」清单或本人交付的可引用当期资料。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当期目录未恢复；[Release Notes](https://docs.z.ai/release-notes/new-released)、[GLM-4.5 正式原文](https://z.ai/blog/glm-4.5)和 [GLM-V 官方仓限时历史](https://github.com/zai-org/GLM-V/commits/main/?since=2025-07-16&until=2025-07-23)代证。07-19 查到 GLM-V verifier 公开合入。 | 受阻 | 候选证据可独立使用；待恢复全主题 Research 正式历史目录，不将单仓覆盖当整源覆盖。 |
| SRC-BYTEDANCE-SEED | [Research 早侧原档](https://web.archive.org/web/20250711043953/https://seed.bytedance.com/en/research)、[论文目录晚侧原档](https://web.archive.org/web/20250817203449/https://seed.bytedance.com/en/public_papers)、[Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation)与具名 Seed-X、Seed-Prover、Triton-distributed 官方仓/原文；Seed-X 权重发布与 arXiv 正文不在同一日，均无本窗具体发布事件。 | 受阻 | 目录两快照跨越范围过宽，缺可判 07-19 首发的完整相关论文批次；不以已处理具名线索补满。 |
| SRC-BAIDU-ERNIE | [ERNIE 中文 Blog 06-30 原档](https://web.archive.org/web/20250630092452/https://ernie.baidu.com/blog/zh/)与 [ERNIE 正式 release](https://github.com/PaddlePaddle/ERNIE/releases)同证 06-30；对该仓主分支 07-16～23 的限定历史未见新提交。 | 受阻 | 首选 Blog 当前只有新目录，缺目标日技术博客后侧原档或当期可复查目录。 |
| SRC-XIAOMI-MIMO | 当前 [MiMo 首页](https://mimo.xiaomi.com/)无当期 Paper/Blog；[MiMo 主支](https://github.com/XiaomiMiMo/MiMo/commits/main/?since=2025-07-16&until=2025-07-23)和 [MiMo-VL 主支](https://github.com/XiaomiMiMo/MiMo-VL/commits/main/?since=2025-07-16&until=2025-07-23)作正向代证；后者 07-22 Gradio 更新不入。 | 受阻 | 缺独立 MiMo 研究站历史目录或同期可核验的发布渠道说明，仓库只覆盖具名两条。 |
| SRC-MINIMAX | 中英文 Blog 与 Agent Tech Blog 未找到当期目录；[07-14 M1 技术研讨](https://www.minimax.io/news/minimax-m1-technical-seminar-2)、[07-23 Together 部署](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)与 M1 release/主支当周历史作代证。 | 受阻 | 模型技术 Blog、独立 Agent 技术史的目标日段均缺，不互相替代。 |
| SRC-ARXIV | [2025 公告/假日](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) + [前榜原档](https://web.archive.org/web/20250719200436/https://arxiv.org/list/cs/new) + [后榜原档](https://web.archive.org/web/20250721060815/https://arxiv.org/list/cs/new)，核三种栏目、具名 DOI 登记及异常公告。 | 已检查 | 本窗无公告槽；两侧清单是正控，不是本窗稿件。未用 Catchup。 |
| SRC-OPENREVIEW | ICML 按需触发。读官方主会 PMLR、工作坊日程、PRAL 批次原始目录及具名 WCUA/ES-FoMo；会期不是首公开。 | 受阻 | PRAL 具名 FormulaCode 的正文首公开界仍未闭，OpenReview 批次接口受限；详见 §5。 |
| 表外：[NVIDIA](https://huggingface.co/blog/nvidia/openreasoning-nemotron) | 作者发布页显示 07-18，结构化 UTC 时间换算为北京 07-19；读正文训练及两张基准表。 | 已检查 | 权重快照、算力或预算未确认的事实不当作报告已证。 |
| 表外：[T-Bank](https://habr.com/en/companies/tbank/articles/928956/) | 作者技术原稿结构化日期 07-19，检查 HF 早卡、当期文章新增受限工程对照；12 月论文不回填。 | 已检查 | 模型交付和技术原稿是不同事件，不把早期 card commit 当首公开。 |

实际入口、非空正控、分页停点和候选边界见[本日来源记录](../_sources/daily-20250720/SOURCES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI IMO 2025 实验性推理模型评估](https://openai.com/index/first-proof-submissions/) | 2025-07-19 | 在计时、无外部工具、按完整自然语言证明由人判分的任务上，给出不能由短答正确率替代的局部能力证据；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [GLM-V Reward System：可插拔离线 verifier 更新](https://github.com/zai-org/GLM-V/blob/a9be612b45b2f2755dc979d09f162f250213ee29/glmv_reward/src/glmv_reward/verifiers/verifier_from_file.py) | 2025-07-19 | 已有单数据源 reward 调用之上，把离线提取和判分脚本变成可配置的 verifier 接口；得分限于来源与标注，不是环境完成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体插件接口变更，未改来源约束、奖励语义与任务验收 |
| [NVIDIA OpenReasoning-Nemotron](https://huggingface.co/blog/nvidia/openreasoning-nemotron) | 2025-07-19 | 以同一学生模型的大样本多数票为比较基线，GenSelect@64 的收益随题集变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MODEL-SAMPLING [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [T-Bank T-Pro 2.0 工程说明](https://habr.com/en/companies/tbank/articles/928956/) | 2025-07-19 | 内部测试的一条 EAGLE 方案随批量增大收益消失；不同模型的 tokenizer 对照不能隔离时延因果；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |

## 4. 证据与知识整合

### [OpenAI IMO 2025 实验性推理模型评估](https://openai.com/index/first-proof-submissions/)

窗内事件是能力评估公告，不是模型权重、训练配方或证明仓提交。两条公告标识分别对应 07:50:32Z 和 15:36:11Z；[作者原帖转录](https://threadreaderapp.com/thread/1946477742855532918.html)仅作当期作者陈述代证，OpenAI 官方回顾确认 35/42 并回链后一条。作者称使用同组六题、两场各 4.5 小时、无工具和联网、写自然语言证明，三名前 IMO 获奖者分别判分；这是外部阅卷，并非主办方认证或正式参赛。主办方 [2025 结果](https://www.imo-official.org/editions/2025/)只验证金牌分数线 35。现存[证明快照](https://github.com/aw31/openai-imo-2025-proofs/tree/9990fe800af66bcc312cbfe2d631e6e64f5cb1f0)含 1–5 题的完整书面作答，未公布 P6 证明；提交时间不证明当时已公开这五份文件。未自行重新判分，也不能由 P6 无证明推断模型普遍懂得何时拒答。

没有等时间、同题同模型的推理预算消融；准确 checkpoint、权重、训练数据和方法、生成次数、token、硬件、精度均为 Not Disclosed。4.5 小时是协议上限，不是推理时延或服务 SLO。Ch66「第一个不变量」要求完整被测对象身份，「抽取答案、语义匹配与再次求解是不同协议」和「Reference 的来源与支持关系必须先被审查」明确答案匹配不认证整条论证、独立 judge 需限使用范围。本项给出这一边界的具名案例，没有足以更新评估方法的对照；已有覆盖，不整合。

### [GLM-V Reward System：可插拔离线 verifier 更新](https://github.com/zai-org/GLM-V/blob/a9be612b45b2f2755dc979d09f162f250213ee29/glmv_reward/src/glmv_reward/verifiers/verifier_from_file.py)

07-19 北京时间公开主支 merge `a9be612`（#77）合入接口，`3f1cd8b`（#78）更新根 README；README 回指 07-16 已开源 reward system，并不是 07-19 首次发布该系统。论文 v1 已在[旧日报](../02/README.md)按 07-01 作者首公开处理，其 GUI reward 语义不重复采用。作者比对 07-16 `0db3a70` 与本次 merge：AndroidWorld、OSWorld 离线脚本与 reward 主驱动字节相同；新的是 file-backed 提取/判分契约、generic/具名 verifier 注册，以及 WebVoyager 判分实现的修改和具名离线测试。

主驱动按 `datasource` 查配置和 verifier；一个 `get_reward` 调用只接受同一数据源，不支持把多来源样本当成一次同尺判分。接口把 response、reference 和可选问题/图像交给对应 extractor/scorer，输出数值 reward。AndroidWorld 按参考动作字段及几何近似；OSWorld 按参考动作类别和参数相似度；WebVoyager 对抽取的动作/答案及参数作参考比较。新测试验证相近、不匹配或缺项的离线期望，无真实 GUI 环境终态。不同标签人口、短路和局部得分不能被当成跨 verifier 的可比成功率；未运行项目代码或 API，无前后版本等数据、等预算训练对照，硬件、运行费用和成功率 Not Disclosed。

[Ch31](../../../../books/part-04-training-system/31-rlhf.md) 已把奖励路由、评分信号与独立任务验收分开；Ch33 的组内比较也不能跨条件直接混比 raw reward。独立对照 07-16 与 07-19 的 `reward_system.py`，两版同样拒绝混来源调用，公开合入只增加具体插件入口，未建立新的跨来源聚合规则或真实终态检查。仅报告该入口，不把已有约束写成新知识，不保存或试用敏感配置。

### [NVIDIA OpenReasoning-Nemotron](https://huggingface.co/blog/nvidia/openreasoning-nemotron)

作者原稿的 `datePublished` 为 07-18 17:39:59Z（北京 07-19）。「Large-Scale Data Distillation」与「A Strong Foundation」说明本发布从 R1-0528 蒸馏、学生只用 SFT，不能推及教师或其他阶段。按「Combining the work of multiple agents」，选答沿用 [AIMO-2 GenSelect](https://arxiv.org/abs/2504.16891)，本发布用完整 teacher trace 代替选择摘要，但没有直接消融两种目标。32B 同一模型 64 候选的表内对照，AIME24 两种聚合均 93.3，HMMT Feb 25 多数 86.7、GenSelect 96.7；名为 Pass@1 (Avg@64) 的单次正确率均值不是 pass@64。数学 64 与代码/科学 16 不混算；增量选择调用、生成总 token、硬件、精度、实际同样本重用及端到端费用未完整披露，不主张等算力或因果收益。Ch20「从候选集合到选择状态」和「Selector 也要先证明正确性信号可读」已保留低成本多数票、付费选择器和独立验真的分界；具名持平与正差实例没有改变该决策，已有覆盖。

### [T-Bank T-Pro 2.0 工程说明](https://habr.com/en/companies/tbank/articles/928956/)

作者原稿 `datePublished=2025-07-19T17:00:50+03:00`，北京 22:00。「训练过程」章节为同尺寸词表重配，扩大西里尔覆盖，俄语聊天与数学两域报告 token 和时延；SGLang、temperature 0.9、presence penalty 1.0、最多 100 并发任务下的对比换了模型及输出长度，不能隔离 tokenizer 的时延因果。另一段报告 EAGLE1 draft + EAGLE2 式树的内部、零温度比较，batch 1 有收益、batch 8 归零；该叙述不绑定充分的硬件、精度、长度分布或尾部统计。另有[作者固定版草稿卡](https://huggingface.co/t-tech/T-pro-it-2.0-eagle/blob/c422b67bf5474d32e74a618985b831866f8d8418/README.md)：窄树、零温、2×H100 TP 内部数据在 batch 8 仍为 483 对 763 tokens/s，不能认为两者是同树配置的冲突测量，也不能给通用阈值。对照 Ch48「从 Accepted Progress 到真实成本」已写验证并行容量、硬件和工作负载约束，Ch11「Fertility 是 Language × Domain 的成本与可达性合同」已要求跨 tokenizer 用 bytes 等稳定分母，分开 token 数和质量。已有覆盖，本日只留限定证据，不把实验倍数改成通用建议。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言：

- **历史目录**：Anthropic Research、Google Pubs、Meta Research、Z.ai Research、Seed 论文目录、ERNIE Blog、MiMo 研究站以及 MiniMax 模型/Agent 两路仅具备表中局部当期原档或原件替代。只有对应日期的完整相关目录、带时间的同源可复查导出，或足以界定发布事件的官方原件到达时，定点重开相应一行。混元保持现行访问停止，需独立授权材料。
- **ICML 批次**：PRAL 展示日期不能代替正文发布日期。[FormulaCode 原稿](https://openreview.net/pdf?id=CMdtl83aZF)对应的组织者 JSON 记录 06-14 `pdate`，当期 export 的 readers 并非公开；该字段与 06-23 静态页面提交仍不能证明 PDF 在何时首次全部可读。OpenReview forum 有验证门，未绕过；需公开 note 的可读历史版本/开放时间或带公开日期的作者同核心正文。ES-FoMo/WCUA 无完整独立首公开批次，已有先稿不被重新收入。该缺口不支持确定候选、Books 或无遗漏。
- **IMO 证明版本**：评估公告已定日；只有具备独立公共记录能把当期公开与具体提交对应时，才补写证明 artifact 的首公开。该缺口不影响能力公告归属；不外推未公开模型版本或机制。

窗外恢复线索：CUDA-L1 和 Seed-X 的 arXiv 公告均为北京 07-21；Seed-X 权重官方标 07-18；K2 技术全文仓提交 07-22；DeepMind IMO 公告 07-21。仅由主会话按真实日期调度，不扩本窗，也不声明已处理这些日期。

## 6. 复核

复核者：主会话（独立于日报作者 Averroes）。

结论：通过

- 逐项核对 14 个每日源和触发批次的入口、停止点及缺口，独立回放 arXiv 07-18 与 07-21 原榜（New 391、363），核对 2025 当期规则；ICML 主会会期和正式出版日分开。对 PRAL 的具名原稿不把 `pdate` 或当前链接当作窗内公开。机构无法回溯的部分按 §5 保留，未假称全网覆盖。
- 独立复核全部 4/4 候选和 Books 处置。IMO 核到同日的两条作者公告线索、官方回链和当前证明仓，但不反推当时精确证明快照可见。GLM-V 公开 PR 合入时间原页面为 07-19 `03:32:33Z`，所增模块和离线测试只属具体实现；两版驱动的独立 SHA-256 比较相同，不是新增单来源逻辑。未运行插件或访问受限配置。
- NVIDIA 核过原始 32B 表中 AIME24 持平、HMMT 改善及 `Avg@64` 的分母；T-Bank 核过原文的 batch 8 边界，另有精确 H100 草稿卡在该 batch 条件下仍有增益，两者不能混成一条普遍规律。已有章节的评估、选择器和投机执行边界仍成立；无 Books 正文改动。两批校准和分层排除样本见[校准](../_sources/daily-20250720/CALIBRATION.md)及[来源记录](../_sources/daily-20250720/SOURCES.md)，未逐篇重扫会议目录。
