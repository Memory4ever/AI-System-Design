# Daily Research — 2023-10-12

**规范：** V3
**窗口：** 2023-10-11 ～ 2023-10-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:09:46+08:00

## 1. 结论

压缩输入、剪小模型和提高软件修复率，都需要防止一个便于测量的信号替代真正的验收条件。LongLLMLingua 的位置对照说明同长度输入也会因保留内容与顺序而不同；Sheared LLaMA 的规则形状在同一 A100 点上较快，但不经恢复训练时困惑度较差；SWE-bench 显示能应用的补丁远多于能通过要求测试的补丁。RLHF 对照则提示同一输入重复采样的多样性，不能用跨不同输入聚合的多样性代替。

20 个有逐篇日期依据的家族已独立验收（3 项深入、17 项标准）。已按实际证据收窄正文；Books 只在 Ch31 增加同题与跨题多样性的分开验收，并通过独立写后。没有 10-11 的精确 arXiv 原榜，具名旧稿的实际版本公告与部分机构历史目录仍未恢复，不能将登记覆盖视为整日覆盖。

## 2. 来源覆盖

[同日发现与原件记录](../_sources/daily-20231012/DISCOVERY.md)给出实际入口、逐篇日期、筛选范围及重开点；[独立回执](../_sources/daily-20231012/CALIBRATION-PASCAL.md)记录新增查证以及已缩小的缺口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 现索引、定日官方域查漏；旧 blog 快照回放失败。 | 受阻 | 10-11 历史研究索引或具名官方技术发布。 |
| SRC-ANTHROPIC | Research 现索引、旧站索引键及日期邻条；Claude 2 是旧公告，10-12 旧目录回放超时、未取载荷。 | 受阻 | 可实际定位北京 10-11 条目的旧目录，或标时第一方研究原件。 |
| SRC-GOOGLE-AI | DeepMind 日期邻条锁定 Step-Back 同家族，已与确版分辨；两条旧 Blog 快照及 Google Research 原目录未实得。 | 受阻 | Google 双入口同期目录；Step-Back 仅在可核更早正文出现时重开。 |
| SRC-META-AI | 现 Blog、旧 Research CDX 及 Meta 联合作者稿；10-12 旧目录回放超时，RLHF 对照仍与 arXiv 同一家族。 | 受阻 | 北京 10-11 的机构旧目录或标时第一方技术制品，不用单篇代覆盖。 |
| SRC-QWEN | 博客 exact CDX 为空；[四个官方 HF 模型仓](../_sources/daily-20231012/CALIBRATION-PASCAL.md#机构可复用回执)的现存 main 提交时间切片均已取到确版 diff：两条仅 JSON 格式，两条为同一视觉张量复制修正。未见权重、训练或评测增量，提交时钟不作首公开证明。 | 受阻 | 仅缺当日历史目录或其它标时技术制品，不再请求这四个仓的切片。 |
| SRC-DEEPSEEK | 官网 exact CDX 为空，DeepSeek-Coder 历史切片限流。 | 受阻 | 同日旧新闻/技术目录或具名发布。 |
| SRC-MOONSHOT | Kimi Blog exact CDX 为空，Cookbook 查询限流。 | 受阻 | 同日旧站研究列表或官方版本。 |
| SRC-TENCENT-HUNYUAN | 来源继续按用户要求暂停，未访问。 | 受阻 | 用户授权边界；仅用户明确恢复时检查，不据此断言无发布。 |
| SRC-ZAI | Research exact CDX 为空，ChatGLM2/CogVLM 切片限流。 | 受阻 | 10-11 原研究目录、实际仓差量或标时制品。 |
| SRC-BYTEDANCE-SEED | 官方论文目录 exact CDX 为空；现官方论文接口按 2023 年筛出 11 条，无后页。按北京时间，10-11 前后最近的条目为 09-09 和 10-20。只覆盖当前接口所保留的论文目录。 | 受阻 | 同期 Seed/豆包技术原件或发布目录。 |
| SRC-BAIDU-ERNIE | 旧博客 exact CDX 为空，仓限流；首方开发者记录把 ERNIE 4.0 固定在 10-17。 | 受阻 | 10-11 其它机构技术原件，非 4.0。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700617_c.pdf#page=2)将首款 MiMo 开源推理大模型发布锁在 2025-04。 | 不适用 | 只针对 MiMo 来源，不代表小米其他研究。 |
| SRC-MINIMAX | 中文技术 Blog exact CDX 为空，现代入口非历史索引。 | 受阻 | 同日旧博客、正式报告或首方版本。 |
| SRC-ARXIV | [DataCite 登记](../_sources/daily-20231012/DISCOVERY.md#arxiv-日期与实际覆盖) 917 个 ID，目标类别 352 个登记线索；官方 OAI 433 记录。按项目主题筛，具名新稿、17 对相邻版原件已做定点处置。 | 受阻 | 原榜缺 New/Cross/Replace；部分新稿首公开或重要相邻版的归属未闭，不影响日期明确的 20 个家族。 |
| 补检：[OpenReview](https://openreview.net/) | 只核有会议时钟疑点的同题 note；9 个定点公开字段为北京 10-14，另有晚发会务原件及无日期索引副本。 | 已检查 | 不用现存后版推断更早公开。 |
| 表外：[Microsoft LLMLingua](https://github.com/microsoft/LLMLingua) | 作者仓、HF 新增论文链接、作者讨论定点去重。 | 已检查 | 不把链接更新当实现制品。 |
| 表外：[Princeton NLP](https://github.com/princeton-nlp/LLM-Shearing) | 作者仓、公开宣讲状态与作者博客定点去重。 | 已检查 | 不把仓的无时区日期当权重首公开证明。 |
| 表外：[SWE-bench](https://www.swebench.com/original.html) | 作者项目页、定点仓活动和论坛日期。 | 已检查 | 不以提交日期决定代码公开或论文首发。 |
| 表外：[ICCV VLAR](https://wvlar.github.io/iccv23/) | 10 月 3 日会务议程与 C-VQA 旧 Table 1；不从后来 arXiv 当作首次采用。 | 已检查 | 无未决本窗贡献。 |
| 表外：[CodeFuse](https://huggingface.co/codefuse-ai/CodeFuse-13B) | 九月许可、权重修订和固定 README，旧 Python headline 与新跨语言分项区分。 | 已检查 | 不用现模型替代 v1 的跨语结果。 |
| 表外：[Motion Memory 作者录像](https://www.youtube.com/watch?v=jIXWw5R4w2E) | 09-27 的同题发布信号，不足以确认其中公开的实验配置。 | 受阻 | 恢复同期录像/讲稿具体对照片段，或独立证明 v1 新增了本窗可采用证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LongLLMLingua v1](https://arxiv.org/html/2310.06839v1#S5.T2) | 2023-10-11 | 问题条件改变压缩预算与证据顺序，固定位置比较代替只看长度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制)已要求固定消费者并实测保真与预算。 |
| [Sheared LLaMA v1](https://arxiv.org/html/2310.06694v1#S4.T4) | 2023-10-11 | 目标规则形状的硬件收益与剪枝后质量相反，恢复训练是独立预算；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#结构化剪枝后的恢复不能只依赖短程-fine-tuning)已分结构、恢复及部署实测。 |
| [SWE-bench v1](https://arxiv.org/html/2310.06770v1#S5.T5) | 2023-10-11 | 同一仓快照把补丁适用性、目标测试和旧行为分开，检索供给不能代替修复；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数)已有目标/回归行为双门。 |
| [Selective Context v1](https://arxiv.org/html/2310.06201v1#S5.T2) | 2023-10-11 | 以自信息选取片段并与同删减率随机对照，保极限压缩退化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#抽取结构化与改写各自保住什么)明确 surprise 不是证据。 |
| [Step-Back v1](https://arxiv.org/html/2310.06117v1#S4.T2) | 2023-10-11 | 把原题与高层抽象先分路，再共同约束作答，保留跨任务反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：附加调用、检索并入和任务分布一起影响结果，无通用提升。 |
| [RLHF Generalisation v1](https://arxiv.org/html/2310.06452v1#S6) | 2023-10-11 | 条件和边际多样性分开，比较改 policy 还是推理时选样；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 目标扩展](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)的 BOND 成本段之后、Q-sharp 前，仅补同题与跨题多样性，已独立写后复核。 |
| [TRACE v1](https://arxiv.org/html/2310.06762v1#S4.T1) | 2023-10-11 | 按阶段留旧任务分，检验最终任务均值与反向迁移是否同向；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#早期回退还要区分暂态欠优化与持续遗忘)要求在训练轨迹上分别验新任务和旧能力。 |
| [SynTra v1](https://arxiv.org/html/2310.06827v1#S3.T1) | 2023-10-11 | 把同一合成监督交给不同训练接口，目标移植出现相反结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型/代理与参考样本，不能充当任意真实任务防幻觉保证。 |
| [Geometry of Truth v1](https://arxiv.org/html/2310.06824v1#S5.T2) | 2023-10-11 | 对线性读出同时测试跨集合迁移与有限下游干预；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)不把探针准确当因果或外部事实。 |
| [JointNet v1](https://arxiv.org/html/2310.06347v1#S5.T1) | 2023-10-11 | 通过新旧分支双向交换而共同生成 RGB/Dense，初始兼容不等后期保真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 RGBD 指标和冻结范围不证明几何真实性或无干扰。 |
| [LEGO v1](https://arxiv.org/html/2310.06389v1#S4) | 2023-10-11 | 不减少 solver 时步也能按时刻删去空间精修计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：FLOPs、图像分辨率与步内质量是实测工作点，不直接推出 GPU SLO。 |
| [ARC v1](https://arxiv.org/html/2310.06234v1#S4.T5) | 2023-10-11 | 共享对称投影，以各层重标定系数组成不同 adapter；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ViT 的窄 PEFT 折中，不把参数量代实测时延或其它模型能力。 |
| [REVO-LION v1](https://arxiv.org/html/2310.06594v1#S4.T5) | 2023-10-11 | 训练集价值从对其他集合的迁移矩阵估计，同配额比较选样方式；2 + 2 + 2 = 6 | 标准完成 | 仅报告：caption 代理、架构和切分改变排序，不建立通用选样器。 |
| [Lemur v1](https://arxiv.org/html/2310.06830v1#S4.SS1) | 2023-10-11 | 同规模语言与普通代码得分有反向项，不拿横跨两域的平均遮掩；2 + 1 + 2 = 5 | 标准完成 | 仅报告：该表只比较 base 续训，SFT 另评；未单独识别配比、来源或训练量的效果。 |
| [PHD Reverse Validation v1](https://arxiv.org/html/2310.06498v1#S6.T3) | 2023-10-11 | 段落生成内容经另行提问与复核可发现部分错误，切片性能仍退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：无外证据的反问是一种报警，不是验证事实。 |
| [FTFT v1](https://arxiv.org/html/2310.06588v1#S5.T4) | 2023-10-11 | 将选样参考与最终学习模型解耦，跨模型可省算量但需实测参考失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定文本分类与理论算量，不以选样代理签同质量或墙钟收益。 |
| [Repeating Text v1](https://arxiv.org/html/2310.06408v1#S5.F4) | 2023-10-11 | 人机相似性在首次阅读后与重复回忆分岔，局部干预有反向代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：100 人、五段短刺激与 GPT-2，不移植为通用位置策略。 |
| [OptiMUS v1](https://arxiv.org/html/2310.06116v1#S5.F5) | 2023-10-11 | 能执行不等于求解正确，弱模型的错误自生成测试反而拖低求解表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型数学优化任务，仅印证执行和规格验证分责。 |
| [CDF v1](https://arxiv.org/html/2310.06450v1#S4.T2) | 2023-10-11 | 分层配反馈的组合优于部分单反馈基线，保人类平局与任务差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：反馈形态、标注量和任务难度未配成析因对照。 |
| [CodeFuse-13B v1](https://arxiv.org/html/2310.06266v1#S4.T4) | 2023-10-11 | 只收论文跨语言分项：同家族 SFT 的 Python 与 C++ 方向相反；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不重收已公开权重/单语言指标，不把分项差额归单一训练机制。 |

## 4. 证据与知识整合

### [LongLLMLingua v1](https://arxiv.org/html/2310.06839v1#S5.T2)

§4 用问题做粗粒度相关性排序，再以问题条件的对比困惑度和动态预算做段内 token 压缩。输出后处理可将匹配的压缩子序列还原为相应原文，不是找回任意遗漏证据。Table 2 固定 NaturalQuestions 的 20 文档、约 2x 和 GPT-3.5-Turbo，真证据放第 10 位时完整方法 70.8、粗排改用 LLMLingua 的熵打分 39.7、改用 SBERT 65.7；不是撤掉整步粗排。Table 1 的 LongChat-13B 在同位置为 57.3，不外推给另一消费者。§5 的端到端延迟另测 LongBench，平均约 10k 输入 token，压缩端为 V100-32G，API 响应长度设为 200；闭源 reader 的硬件、精度、并发和 SLO 未披露（Not Disclosed）。不能把该延迟与前表精度拼成部署承诺；Ch75 已要求保留原文、计完整成本、核实际消费者。

### [Sheared LLaMA v1](https://arxiv.org/html/2310.06694v1#S4.T4)

§3 用受约束 mask 从 Llama 2 7B 剪层、头及中间维，输出目标规格，而不是让每层沿不同宽度自由稀疏；剪后继续预训练时按域的 observed/reference loss 差更新批配比。Table 4 限于未继续训练的 1.3B 与 3B 对照：1.3B 规则形状为 58 tok/s、PPL 10.3，CoFi 非规则形状为 51 tok/s、9.1；3B 为 43/7.7 对 37/7.0。环境 A100 80GB、batch 1、序列 512，精度、生产并发、SLO 不作为已验证项。Table 5 在总 4.8B token 的小预算切片把剪枝/恢复从 0.2B/4.6B 移至 1.6B/3.2B，恢复后 PPL 7.46→7.08，不能把全部收益归动态采样、更不能把既有 7B 的训练费算零。Table 3 的 C4 配比 15.0%→49.2% 只描述该采样运行。Ch28 已把模型形状、恢复任务、实际硬件效率分开，Ch27 的动态采样边界不改写。

### [SWE-bench v1](https://arxiv.org/html/2310.06770v1#S5.T5)

§3 以冻结的旧仓库快照、历史问题/PR、能从 fail 变 pass 的需求测试和已有 pass-to-pass 测试构建 12 个 Python 仓、2,294 项的任务。§4 的 oracle 只供真实修复所涉文件，不供解法也不是正常检索；§5 Table 5 的 Claude 2 在 BM25 下 resolve/apply 为 1.96%/29.86%，oracle 为 4.80%/47.00%，当时的 GPT-4 oracle 是 1.74% 且只测随机 25% 子集。文件供给、补丁格式和能修对是三种故障；Table 3 的 BM25 文件召回还随 13k/27k/50k 截断而变。历史 PR 筛选和测试不证明所有行为，更不是不同工具、现代多轮 Agent 或现场生产成功率。本文不取漏洞或可执行案例，仅采用普通软件修复范围的评价方法与聚合结果，支持 Ch66 的语义与回归双门。

### [Selective Context v1](https://arxiv.org/html/2310.06201v1#S5.T2)

§3 用自回归概率计算自信息，并在 token、短语或句子粒度排序后保留原字词；这衡量可预测程度，不知道未来问题需要哪一条低惊奇证据。Table 2 用 greedy，在同一 50% 删除率下 BERTScore F1 随机为 0.873、方法为 0.900。另在 Table 1 的 temperature 0.7，完整输入 0.909、删半后 0.887；两张表不拼成同配置的三方对照。Table 3 的 GPT-3.5-Turbo 在 80% 删除下，200 对问答中有 27 次拒答；拒答不算入不保真，另报基于参考答案蕴含判定的 0.086，并非外部事实核验或生产流行率。Ch75 已覆盖原文回读、关键字段保留和压缩器全费，不把摘要的显存或延迟比例外推。

### [Step-Back v1](https://arxiv.org/html/2310.06117v1#S4.T2)

§§2–5 先构造高层次问题，再用原题和抽象问题引出的信息作答；并非把原题改写后丢掉。Table 2 同 PaLM-2L 的 TimeQA 普通 RAG 57.4%、无 RAG 的 Step-Back 66.0%、合用 68.7%；SituatedQA 不合用时 57.5% 反低于普通 RAG 59.3%。Table 3 中 StrategyQA 单独 Step-Back 82.7%，并未胜普通 PaLM-2L 82.8%，合用 86.4%。多一轮问题构造及检索不等算力、等延迟或证明推理忠实；证据仅支持在该输入条件下分别验收抽象信息与原题事实。

### [RLHF Generalisation v1](https://arxiv.org/html/2310.06452v1#S6)

§§3–6 将 SFT、以 reward model 优化的 RL 策略与用 SFT 候选做 Best-of-16 的在线路径分开；摘要任务 Fig.2 的 7B 上 Bo16、RL、SFT 顺序在原域/外域都相同，但 Bo16 把完整采样和打分预算留在推理端，不是同费用替代。Eqs.2–3 用 500 个输入、每题 16 次生成测同题差异，另取各题第一份测跨题差异；这是估计协议，不是全评估费用。Figs.5–6 的摘要主对照中 EAD 和 Sentence-BERT 的 SFT/RL 差距在题内较大、跨题较小，NLI 没有相同的差异；输出长度会混杂读数，指令跟随初试未见明确差异。不能从跨题读数否认题内收缩，不把代理当有效答案计数，也不把观察单独归因于 reward model。Appendix D 的 GPT-4 与人类逐例一致约 69–74%，不作独立偏好真值；KL 扫描不作通用处方。Ch31 只增加两种多样性不可互代的验收边界，已落于 BOND 与 Q-sharp 之间，待独立写后。

### [TRACE v1](https://arxiv.org/html/2310.06762v1#S4.T1)

八阶段统一接口不把阶段后的新任务能力和旧任务遗忘压成一个分数。Table 1 固定 Llama-2-13B-chat，SeqFT 的 OP/BWT 是 49.9/−7.0%，LoRA-SeqFT 28.0/−36.5%，Replay 56.6/+0.4%；不同方法可能用不同旧任务访问权和累计数据，不能由此断言 LoRA 更易忘或 replay 等预算必胜。Table 3 的 0.5k 对照与 5k 的 SeqFT 另报，不能用较大训练集为任一方法的独立效应背书。Ch29 的写入、取用及旧能力回归已覆盖。

### [SynTra v1](https://arxiv.org/html/2310.06827v1#S3.T1)

先用可验证的合成检索题训练，再把同一监督给 full model 或连续 system-message 参数。Table 1 的通用 QMSum（GPT-4 评估）Orca 原模型 18.1% 幻觉，合成数据调消息为 16.2%、全参为 24.8%；Vicuna 是 31.4%、35.7%、56.9%，即只调消息也不一定改善。加入 reference 会再改变分布，附加长度、格式偏移与人工质量仍需独立检查；不能把模型评分或合成任务准确度当真实源证核验。本次不采用临床任务示例或领域操作。

### [Geometry of Truth v1](https://arxiv.org/html/2310.06824v1#S5.T2)

§4 按数据集分别训练与转移线性探针，区分类均值差方向与逻辑回归读出。Fig.5 的跨集合准确、Table 2 选定层干预后的真假 token 概率差，是可读性和干预两个检验。在 `cities+neg_cities` 学方向，同一判词任务 true→false 的优势值从不干预 −0.55 变为 LR 0.18、MM 0.79，但各方向步长分别选择（17、9），不能照表宣布同干预强度；改变输出判词也不证明内在真假判决唯一或外部事实。Ch5 正文保留读出与受控干预两步，本日报不把模型内部量当生产真值。

### [JointNet v1](https://arxiv.org/html/2310.06347v1#S5.T1)

§4 复制 RGB 网络作为密集模态分支，在多个块前加入零初始化跨支适配；冻结 RGB 原权重并不冻结新跨支输入，因此初始化时独立预测不等训练后 RGB 原分布恒等。Table 1 的 RGB FID 是 SD v2.1 16.15、Direct Extend 14.15、JointNet Depth 14.38；联合模型并非在该指标胜每个基线，FID/CLIP 更不能认证深度是物理真值。两支求值、密集配对数据和额外读口都付费，只有这类输出耦合的设计意义，不写通用控制原则。

### [LEGO v1](https://arxiv.org/html/2310.06389v1#S4)

§3.3 在一个 diffusion 时刻内逐级运行覆盖不同尺度的砖块，输出仍在同一分辨率；训练开放前缀预测，采样可按噪声状况跳空间砖，不等删掉时间积分步。CelebA 64×64 Table 1 同为 Transformer 骨架，DiT-S/2 为 33M、0.4G FLOPs、FID 2.52，LEGO-S-PR 为 35M、0.2G、2.09，但训练和块实现不同，不能从这张表归因单一跳砖收益。Appendix C.1 在同模型跳顶砖的比例曲线才检验跳过本身，效果依 PG/PR 和比例；大分辨率画例不替代目标分辨率的统计质量或延迟界。Ch24 的 solver 和步内计算不互代。

### [ARC v1](https://arxiv.org/html/2310.06234v1#S4.T5)

§3 对各层共享对称降/升投影，只学习 channel 重标定系数形成不同的低秩增量；原本逐层独立参数的容量换成共享。Table 5 同 ViT-B/16 的 VTAB-1k，当 bottleneck 50 时均分 73.4、计入约 0.13M trainable params；200 时为 71.4、约 0.36M。固定切片的大 rank 不保证更好；线性位置允许合并也不是实测服务延迟，亦不泛化到所有 LLM adapter。

### [REVO-LION v1](https://arxiv.org/html/2310.06594v1#S4.T5)

§3 从在一个指令集调模型、到其它集评价的有向矩阵推 dataset/sample 分数，不由样本长度或单域榜单直接选样。Table 5 同为 Q-Former + SPLIT1、50%（464115 个样本），S1/S2 的 Eval600 CIDEr 175.13/172.82；100% 为 175.49。同策略 70% 的 194.70 在 80% 又退至 177.16，SPLIT2 的 70% 也只为 178.87。相同配额可检验选法，不能把某切分峰值当全局最优；多个 fine-tune/eval、代理与切分成本均不可忽略。

### [Lemur v1](https://arxiv.org/html/2310.06830v1#S4.SS1)

§2 从 Llama 2 70B 开始增加代码比重较高的 90B token 续训，再另做指令调整。§4.1 Table 3 同尺寸 base 版在 HumanEval 为 30.5→35.4、DS-1000 11.3→30.7，但 MMLU 68.9→64.5、GSM8K 56.8→54.9；平均上涨不等普通语言能力不退。不是代码比例的单变量预算曲线，不采用实机/Agent 能力的综合宣传；审阅仅限普通语言及代码质量，本次未打开攻防实例或操作配置。

### [PHD Reverse Validation v1](https://arxiv.org/html/2310.06498v1#S6.T3)

§§3–6 将段落拆成可检查的问题，重新求答后比较是否支持原段；输入是同类模型生成的段落与人工判注，不是开放世界真值。Table 3 中 RV-EM 的整体 F1 59.1、precision 48.0、recall 76.9；PHD-High 为 41.9/31.0/64.3。SelfCheckGPT 各指标取舍也不同（全体 recall 97.4，但 precision 26.0），不应被一个 F1 掩掉。模型复问、生成和阈值都有成本；两个模型或问题能同错，检索/外部佐证与独立人审仍是放行门。

### [FTFT v1](https://arxiv.org/html/2310.06588v1#S5.T4)

§4 把训练中对正确标签的置信度波动用来选样，先用参考模型制备 data map，再让实际模型从该子集学习；较小参考模型能否迁移是独立问题。Table 4 同 DeBERTaV3 Large 的原始 ERM、同规模 DM、小参考 FTFT 算量是 32/64/15.2，单位为 ELECTRA-Small 在该 NLI 任务的 ERM 微调计算；MultiNLI 91.06/90.75/90.12，ANLI R1 58.17/59.75/60.30。FTFT 同时换小参考和训练步数，不归为参考大小的单变量收益。Table 1 的 ELECTRA Small 参考在 WANLI 62.09，低于随机选样 65.31。两张 A100 是作者训练环境，Appendix A.2 的 PFLOPs 表只算单 epoch 前向，不是完整混精、通信或墙钟。准备 data map、主模型优化和域内回归都要付费。

### [Repeating Text v1](https://arxiv.org/html/2310.06408v1#S5.F4)

§§3–6 用五段真实文本重复呈现给 100 人，把首次预测、重复后按内容回忆、以及停用词影响分开。作者用不含刺激原故事的非重复文本微调 GPT-2 Small，将 BPE 转成按空白分隔的词级切词，不是仅替换运行时 tokenizer；模型在后续重复中可近乎复制。第 6 层调整相对距离偏好后，Fig.4 的留出提示拟合损失下降 40.4%（五刺激、五初始条件联合），非重复文本困惑度却升逾 40%，改第 9 层也仍升约 15%。人类逐词阅读，到作答时提示前十词；模型读全前缀。拟合人类和普通预测是两个量尺，不证明人脑采用相同回路，也不能把干预当长上下文通用改进。

### [OptiMUS v1](https://arxiv.org/html/2310.06116v1#S5.F5)

§§3–5 在 32 个 LP + 8 个 MILP 教材问题上，先从文本产生数学约束，再交 solver 程序；报错和测试失败可触发有限重试。Fig.5 将“能执行并有返回”与“满足约束并达到参考最优”分开。作者报告的 GPT-4 完整组合相对直接提示提高 67% 的求解成功率（相对量）：测试经专家修订，每题五个改写独立尝试、至少一个解出才记该题成功；不是纯自动测试或等费用对照。GPT-3.5 加入未经专家修订的自动测试后反而掉分。程序可执行、求解器对当前模型判最优、模型符合原需求是三件事；自产测试不构成独立证据，Fig.6 的多重改写和多次尝试也要计费。

### [CDF v1](https://arxiv.org/html/2310.06450v1#S4.T2)

§3 用初始模型输出的 perplexity 将样本分桶，对低/中/高三组分别供 critique、refinement、preference，再用统一 post-training 比较混合与单反馈方案。Table 1 在 GPT-4 评价下 CDF-RLHF 对单 preference 的平均为 4.10 对 3.82，但对话同为 3.99。Table 2 的人评对 RLHF Prefer 平均胜/和/负为 29.7%/54.5%/15.9%，表列平均胜负差 +13.8 个百分点；+30.0 只属于摘要任务，问答 +9.0、对话 +4.0。反馈形态还改变采集费用和标签内容，不能把组合收益唯一归于桶对应关系，或宣称安全和人工成本普遍改善。

### [CodeFuse-13B v1](https://arxiv.org/html/2310.06266v1#S4.T4)

只采用 Table 4 的同家族 base/SFT 分项：HumanEval-x 的 Python 24.83→37.10，JavaScript 19.62→31.71，C++ 22.08→19.51；广义改进不等每个语言都不劣。旧 [9 月模型卡](https://huggingface.co/codefuse-ai/CodeFuse-13B/raw/00744121fdf8bb0b13bba826ab4065e267b9778f/README.md) 已披露 Python 37.1% 且注明 beam size 3；不把权重、语料 headline 或既有成绩当作本窗新贡献，也不替缺少同解码、同训练预算的外部模型比较做因果。无普通软件全任务覆盖或部署时延声明。

## 5. 缺口与下一步

- **外部材料：** 需 10-11 的 arXiv 主题原榜/等价公告载荷（包括 Cross/Replace），或对[具名重要差额](../_sources/daily-20231012/DISCOVERY.md#替换事件恢复)的同期发布原证；现有自洽 v1 日期不替整个榜。PaRO 归属区间跨日、Motion Memory 有早发录像待核，同在[日期保留项](../_sources/daily-20231012/DISCOVERY.md#代表排除与第三批处置)；不用于正面候选或覆盖声明。机构历史列表需取得原载荷才定点更新，来源和复开要求见[查缺记录](../_sources/daily-20231012/DISCOVERY.md#机构来源与可恢复材料)，不重扫无关月份。
- **版本保留：** DatasetDM 的 Cityscapes 与附录三组核心结果为旧证据；只保留 VOC 全量标注另加合成的新增对照（mIoU 84.3→85.4）及其版本归属缺口。对 HaELM 与 Constrained RLHF，只在发现时间与载荷明确且有实质差额的公开制品时重开；新仓链接不等仓公开日期。
- **本窗终态保留项：** 上述无法取得的原榜、旧附件、确版公开依据或机构目录不支持本窗新增正面证据、Books 或无遗漏断言；只按具名恢复条件定点重开。没有待处理的可执行事项。

## 6. 复核

复核者：Pascal（原始 20 项，非原稿作者）、主对话（改后正文与 Books 的非作者）。

[20 项确版及代表排除](../_sources/daily-20231012/CALIBRATION-PASCAL.md)与[实际改动和写后终核](../_sources/daily-20231012/AUTHOR-FOLLOWUP.md#独立实稿与日级复核)分别覆盖证据层、补正范围、日级来源及唯一书稿。保有日期不变；外部缺档不认作范围覆盖。V3 结构校验通过，不代语义复核。

结论：通过
