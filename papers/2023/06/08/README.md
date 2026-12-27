# Daily Research — 2023-06-08

**规范：** V3
**窗口：** 2023-06-07 ～ 2023-06-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T15:42:58+08:00

## 1. 结论

两份同期 arXiv 综合公告均包含 689 个唯一 ID，不等于候选数。28 个家族已完成审阅和独立复核；GPU 权重换入与驱逐已融入 Ch56 并通过写后，其余仅报告。尾批补充了合成视图的评价反向、受限历史表示的训练读口、保留监督来源的工作点，以及蒸馏、微调近似和语音数据选择三项确版差额。未恢复的机构和窄类目录不支持无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条，本窗筛中零；[旧档窗前回放](https://web.archive.org/web/20230606073838id_/https://openai.com/research)，过程监督与 API 公开具名条目在窗外。 | 已检查 | 只关闭 RSS 和已恢复的旧档切片；恢复同期 Research 原目录时定点重开。 |
| SRC-ANTHROPIC | [现行 News](https://www.anthropic.com/news)与 Research 原叶定位，100K 窗和 Claude 2 位于前后；最近 News 快照跨年。 | 受阻 | 恢复当期官方 Research/News 索引，或可确定日期的正文。 |
| SRC-GOOGLE-AI | SQuId 07 日博文沿用 2022 v1，AlphaDev 具名条目的本窗原页已核，只作日期线索；[同窗 Publications 壳及其 14,964 条 JSON](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)有年无日。 | 受阻 | 缺同期带日锚的已公开论文目录或具名原件。 |
| SRC-META-AI | [FAIR 旧根四份可读快照](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)的唯一题名替换已定位较早正文；I-JEPA 官方发布在窗外。 | 受阻 | 不能由根页签全目录，待可定日的 Publications 或具名作者正文。 |
| SRC-QWEN | [旧入口和作者仓](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)：无同窗精确回放，默认分支当窗过滤为空。 | 受阻 | 待当窗作者公开材料或日级旧目录。 |
| SRC-DEEPSEEK | [旧根和 DeepSeek-Coder 作者仓](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)无回放、默认分支过滤为空。 | 受阻 | 需要同期技术原件，不由现代仓反推。 |
| SRC-MOONSHOT | [旧博客和 Kimi-K2 作者仓](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)无回放、默认分支过滤为空。 | 受阻 | 缺当窗日级研究页或作者发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅在用户解除暂停后恢复。 |
| SRC-ZAI | [旧 Research 与 ChatGLM-6B 作者仓](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)无回放、默认分支过滤为空。 | 受阻 | 缺同期 Research 日锚或可定日 GLM 技术公告。 |
| SRC-BYTEDANCE-SEED | [双 locale 的 2023 年目录](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)英文论文 11，中文论文和两博客 0，均到底；Cross #396 已按 arXiv 事件去重。 | 受阻 | 只覆盖现行回填；缺同期完整日级目录或具名官方原件。 |
| SRC-BAIDU-ERNIE | [旧博客与 ERNIE 作者仓](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)无回放、默认分支过滤为空。 | 受阻 | 缺同期具公开日期的技术原件。 |
| SRC-XIAOMI-MIMO | [发行人一季报](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记首个 MiMo 开放推理模型为 2025-04。 | 不适用 | 只限 MiMo 模型线。 |
| SRC-MINIMAX | [旧英文博客与 MiniMax-01 作者仓](../_sources/daily-20230608/DISCOVERY.md#每日机构入口补齐)无回放、默认分支过滤为空。 | 受阻 | 待恢复同期目录或可定日作者正文。 |
| SRC-ARXIV | [两份同期综合榜](../_sources/daily-20230608/DISCOVERY.md) New 361、Cross 50、Replace 278；[同期 eess 公告](../_sources/daily-20230608/DISCOVERY.md#eess-原榜恢复与具名处置)单独校对跨类首发与修订，[主题止点](../_sources/daily-20230608/INDEPENDENT_REVIEW.md#主题读法和具体余项)独立回读。 | 已检查 | 限恢复的综合榜、eess 公告和登记主题；窄目录缺口按 §5 定点恢复。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Early Weight Averaging v1](https://arxiv.org/html/2306.03241v1#S3) | 2023-06-07 | 将未收敛时快照的平均产物与实际在线训练分开，可检验更早交付是否达质。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch35 和 Ch28 覆盖产物与训练状态分责，未获原轨迹优化加速证据 |
| [Inference-Time Intervention v1](https://arxiv.org/pdf/2306.03341v1#page=5) | 2023-06-07 | 用留出探针选注意力头再干预，分别测答案性质和行为偏移。2 + 1 + 3 = 6 | 标准完成 | 仅报告：只保受测任务的探索性干预及反向指标，不认证真实性 |
| [FaaSwap v1](https://arxiv.org/html/2306.03622v1#S4.SS3) | 2023-06-07 | 从按函数预驻留改成请求触发换入，调度必须同时考虑访问顺序、准备屏障及 PCIe 争用。2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 请求放置与权重副本驱逐](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag) |
| [Deductive Verification of Chain-of-Thought Reasoning v1](https://arxiv.org/html/2306.03872v1#S4) | 2023-06-07 | 以分步前提引用和局部校验替代对完整推理一次评判，分离验链和选答案。2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留实际反例，既有评价章节不把模型自检当严格证明 |
| [ChatDB v1](https://arxiv.org/html/2306.03901v1#S3) | 2023-06-07 | 使用户输入、生成的状态操作、执行回执和响应分开可核，区别于纯文本召回。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch77 已区分可变派生状态与可追溯观察；实验未验证权限与错误写恢复 |
| [ReContriever v1](https://arxiv.org/html/2306.03166v1#S2.SS2) | 2023-06-07 | 伪正例的构造和用于相对相关度重权的比较集合必须一起设计。2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有多正例的权重边界不变，保留此处归一化反例 |
| [Static Evaluation of Code Completion v1](https://arxiv.org/pdf/2306.03203v1.pdf#page=3) | 2023-06-07 | 将前缀原有语法问题与补全新增的静态问题分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告：不替代功能测试、真实执行或安全判定 |
| [MuZero exploration v1](https://arxiv.org/html/2306.03408v1#S6.SS1) | 2023-06-07 | 让探索前缀扩大经验支持，但不把整段探索轨迹的实得回报当普通策略价值目标。2 + 1 + 3 = 6 | 标准完成 | 仅报告：井字棋实验为行为覆盖对照，不推广到通用 Agent 或 World Model |
| [Joint Vision-Language Tokenization v1](https://arxiv.org/html/2306.03421v1#S3.SS2) | 2023-06-07 | 同样 token 数下约束视觉语言 token 的空间读取重叠，不需要把省 token 当目标。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测条件下并不总改善，不把空间注意力差异写成语义解耦 |
| [SmoothQuant v5](https://arxiv.org/html/2211.10438v5#S5) | 2023-06-07 | 重要修订 v4→v5：新增不同模型的质量与单独 Decode 对照，不重复评分 | 深入完成 | 仅报告：新增测点不改变 Ch49 的表示与执行分账 |
| [AutoPEFT v2](https://arxiv.org/pdf/2301.12132v2#page=7) | 2023-06-07 | 重要修订 v1→v2：新增固定来源任务配置向 SuperGLUE 任务迁移的对照，不重复评分 | 深入完成 | 仅报告：是配置迁移的受测范围，不略去目标适配开销 |
| [f-DPG v2](https://arxiv.org/html/2302.08215v2#S4.SS5) | 2023-06-07 | 重要修订 v1→v2：新增情绪偏好下模型尺寸与散度目标的交叉比较，不重复评分 | 深入完成 | 仅报告：Ch31 已分奖励和回复分布覆盖，熵不是实际语义覆盖 |
| [Mega-TTS v1](https://arxiv.org/html/2306.03509v1#S3) | 2023-06-07 | 只决定韵律的自回归路径，文本条件、频谱解码和波形生成分责。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测材料不分离训练规模与表示设计的因果 |
| [Iterative Translation Refinement v1](https://arxiv.org/pdf/2306.03856v1.pdf#page=2) | 2023-06-07 | 改写时保留原句，并用不同指标检验更自然与更忠实是否同向。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80 已要求回到原始证据，保留该任务的有界评估反例 |

| [跨云与洲际训练实验 v1](https://arxiv.org/pdf/2306.03163v1#page=11) | 2023-06-07 | 区分便宜 GPU 与每轮有多少本地计算能摊薄平均开销；相同候选配置对不同负载排序翻转。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定工作量与历史价格，未证明等质成本 |
| [Generate-then-Retrieve v1](https://arxiv.org/html/2306.03411v1#S5) | 2023-06-07 | 先选择哪些流量做检索，再区分查询改写与排序，说明整体效率读数受未接纳人口影响。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 FAQ 数据与分布，不证明答案质量或线上尾时延 |
| [RLPG v3](https://arxiv.org/html/2206.12839v3#A4.SS6) | 2023-06-07 | 重要修订；给仓库级补全增加两路上下文各自和共同截断的诊断；不重复评分 | 深入完成 | 仅报告：单行文本匹配与截断口径，不是功能或安全验证 |
| [LipVoicer v1](https://arxiv.org/html/2306.03258v1#S5.SS2) | 2023-06-07 | 在视觉条件之外加入文字侧引导，发现语音可懂度和同步代理可能反向。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部语音生成对照不验证真实说话内容、身份或源完整性 |
| [Streaming Speech-to-Confusion Network v1](https://arxiv.org/html/2306.03778v1#S3) | 2023-06-07 | 先按声学片段保留候选，再用语言模型重排，将流式可见性与候选覆盖分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已分候选读口与最终提交，ASR 工作点不证明其它运行时最优 |
| [Query Reformulation for Moment Localization v1](https://arxiv.org/pdf/2306.03422v1#page=3) | 2023-06-07 | 同一单向量定位读口比较问句与 LLM 分步改写，提供表达增加但定位不改善的反例。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 已分表示与实际消费者；没有能独立确认改写失败原因的对照 |
| [Essential Sparsity v1](https://arxiv.org/pdf/2306.03805v1#page=6) | 2023-06-07 | 将微调前固定幅值掩码与多轮选择任务掩码分开，检验同一预训练产物如何支撑适配。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 服务能力和已训模型可稀疏性不同，未测真实加速 |
| [Distracted by Irrelevant Context v3](https://arxiv.org/html/2302.00093v3#S5.SS5) | 2023-06-07 | 重要修订：相对 [v2](https://arxiv.org/html/2302.00093v2#S5)增加自然长段落的对照，非仅人工拼入干扰文本；不重复评分 | 深入完成 | 仅报告：不改 Ch75 的证据位置、干扰与读出区别 |
| [Visual Foundation Models of Physical Scenes v1](https://arxiv.org/html/2306.03727v1#S5) | 2023-06-07 | 用渲染约束生成细节，展示分布逼真与单画面保真可以反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch26 已把生成视图与观测真值分开，静态渲染不是环境反馈 |
| [Learning with a Mole v1](https://arxiv.org/html/2306.03857v1#S5) | 2023-06-07 | 去掉辅助策略的实时视觉捷径，让它从主策略历史状态派生新的训练监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限导航试验不新增世界状态真值或安全保证 |
| [Label-free Scene Understanding v1](https://arxiv.org/html/2306.03899v1#S4) | 2023-06-07 | 2D/3D 互训时保留固定来源约束，消融区分互相一致与不失去来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：派生标签仍是带噪监督，不当作新的环境真值链 |
| [TED v3](https://arxiv.org/html/2210.01351v3#S6.SS1) | 2023-06-07 | 重要修订：相对 [v2](https://arxiv.org/html/2210.01351v2#S6)增加再选两种任务过滤器后的对照；不重复评分 | 深入完成 | 仅报告：Ch29 的蒸馏目标和条件仍须明确，排序不是换源许可证 |
| [Kernel-Based View of Language Model Fine-Tuning v4](https://arxiv.org/html/2210.05643v4#A2.T10) | 2023-06-07 | 重要修订：相对 [v3](https://arxiv.org/html/2210.05643v3#A2)补实际微调与对应核近似分列；不重复评分 | 深入完成 | 仅报告：Ch4 的局部线性不是全程动力学，未形成可替换优化器的证据 |
| [DITTO v4](https://arxiv.org/html/2110.04908v4#S6) | 2023-06-07 | 重要修订：相对 [v3](https://arxiv.org/html/2110.04908v3#S6)增加 L2-Arctic 与双目标固定预算对照；不重复评分 | 深入完成 | 仅报告：Ch27 区分选择目标与实际 held-out 消费效果，不用命中比例代答案质量 |

## 4. 证据与知识整合

### [Early Weight Averaging v1](https://arxiv.org/html/2306.03241v1#S3)

New #51。§§3–5 取同一次运行中间的权重快照作滑窗平均，比较早期平均产物和未平均产物，而非把平均权重写回 optimizer 后重训。Table 2 的 Pythia-1B 24k 步一行中 Lambada 42.60→46.96，而 SciQ 82.9→82.5；两处 Pythia-6.9B 的评估尖峰减弱，不说明训练本身稳定。作者不能重训 Pythia 做全面的 batch/LR 消融；省 GPU 小时为按快照达标步数估算。保存、读取、平均和独立评估仍付费。对应 [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 同轨迹产物和 Ch28 的交付权重身份。

### [Inference-Time Intervention v1](https://arxiv.org/pdf/2306.03341v1#page=5)

New #98。§3.3 按探针在留出数据的表现选择头，在每个生成步对头输出加尺度化方向；同层可合并为常向量，不等于重新训练权重或对事实做检索。§4 Table 2 的 Alpaca 32.5→65.1 指 TruthfulQA 上 truthfulness 与 informativeness 的组合分，不是任意事实正确率；同一行 CE 2.56→2.92，且有非零的 next-token KL。选择探针、搜强度和分任务回归仍付费；有限域外试验是两候选的条件打分，不能替生成质量。不是内部唯一「真值坐标」证明，也未验证服务净开销。

### [FaaSwap v1](https://arxiv.org/html/2306.03622v1#S4.SS3)

New #243。§4.3 用首次运行得到的权重访问顺序，从 host 上的保留副本按组换入；已准备部分先算，未到部分必须等。组大减少同步但缩短重叠；干净且保有 host 副本的权重可直接失效，不适用于丢弃独有可变状态。§5 Table 3 的并发传输对不同模型不等幅；§7 Table 4 在 32 GB V100、作者已预热的 Bert-qa 中，异步 remoting 45 ms，流水 PCIe 149 ms、NVLink 48 ms（输入长度和该表并发未披露）。这不是大模型 Decode 的 TPOT 或 KV 迁移证据。还应计主存副本、pinned buffer、profile 以及持续链路争用；对照 [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 与 [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，Ch56 已补逐请求放置与最后一份高代价 GPU 权重副本的驱逐，并获[独立写后通过](../_sources/daily-20230608/INDEPENDENT_REVIEW.md#faaswap-独立-post通过)。

### [Deductive Verification of Chain-of-Thought Reasoning v1](https://arxiv.org/html/2306.03872v1#S4)

New #344。§4 以编号步骤引用所需前提，另调用模型核局部推理后再投票；不是形式证明器。§5 Table 4 固定每题先生成十条链，作者表中完整核验版的六个答题指标均低于无核验的同格式分支；GSM8K 从 87.05% 到 86.01%。§6 有含糊问题的误读未被局部验证发现。校验调用与判分均付费，不能将更可解释的验证读口直接当答题增益。仅报告。

### [ChatDB v1](https://arxiv.org/html/2306.03901v1#S3)

New #357。§3 先由模型提出操作，再根据真实执行回执决定后续操作，最后总结，不只把相似片段塞回 prompt。§4 Table 2 在 50 道合成商店账目题中，外部状态方案为 41/50，纯文本基线 11/50；同时改了记忆、可调用的计算与输入组织，且基线会遇生成截断，不能把收益归于数据库单一因素。执行费用、写入校验和恢复必须单独考虑；不推出真实权限、事务正确性或多租户隔离。对照 [Ch77](../../../../books/part-07-agent/77-memory.md)，留日报。

### [ReContriever v1](https://arxiv.org/html/2306.03166v1#S2.SS2)

New #17。§2.2 固定同文档中的 query，当前检索器为共享该 query 的伪正例估分并归一。Table 5 的 100k 步、八集均值 NDCG@10：基线 31.6、仅相关度损失 9.5、仅同文档多对 32.0、两者并用 33.5。仅损失的分母是跨文档批，不是一次只改同公式中的开关；目标域再预训练前四个专业集有三个不及 BM25。相关度是弱监督，不是人工相关真值；构对、重权评分、再训和检索回归仍付费。[Ch76](../../../../books/part-07-agent/76-rag.md) 已分多正例权重、弱标签资格和最终答案支持，本例仅保早期选组反例。

### [Static Evaluation of Code Completion v1](https://arxiv.org/pdf/2306.03203v1.pdf#page=3)

New #34。§4 在同一个上下文对比补全前／后的静态结果，不把旧语法错误归因给模型；linter 对照限两次均可解析的样本。表 2 CodeGen-16B、temperature 0.4、256 最大生成 token 的 AST 错误总率 7.330%，其中 EOF 为 7.236%，截断与语法能力不能由总数拆出因果。不同规模的错误种类也不都同向。只采用良性静态质量诊断，不采代码样例或把解析视为跨文件功能测试、安全性或实际执行结果。

### [MuZero exploration v1](https://arxiv.org/html/2306.03408v1#S6.SS1)

New #132。§6.1 式 (1)/(5) 的前缀为了扩展访问，切回普通策略后才用实得终局奖励；切换前的 value target 取当时行动版本的初始价值，而非整段探索实际回报。§7.1 Figure 5 的 10 次样本、1,000 epoch 井字棋坏决策约 340±80 到 0.8±0.3（原文 99% 区间），Figure 6 是事后挑的机理例子。保经验支持与价值目标的区分；额外探索、规划和训练仍付费，不从该实验采通用 Agent、环境安全或迁移倍率。

### [Joint Vision-Language Tokenization v1](https://arxiv.org/html/2306.03421v1#S3.SS2)

New #140。§3.2 用训练惩罚压低不同视觉语言 token 的空间 attention 重叠；表 1 同超参和 token 数的预训分支，MSRVTT-QA 31.78→33.05，表 4 无预训 GQA exact-match 68.14→67.98。表 2 相对 Co-tokenization 的 41 对 67 GFLOPs 同时有深度和预训数据差异，且两个 VideoQA 分数更低。不把注意力可视化当语义解耦证明、不同配置当等质提速或有限 VQA 当通用表示充分性。

### [SmoothQuant v5](https://arxiv.org/html/2211.10438v5#S5)

Replace #506。与 [v4](https://arxiv.org/html/2211.10438v4) 对比，W8A8 算子重参数化和原 OPT/BLOOM/GLM/530B 对照已有；v5 §§5.2–5.3 新增 OPT-IML/LLaMA 和 Decode 对照。表 6 的 per-token activation、`α=0.8` 在 WikiText-2 并非同量化/浮点读数；表 7 OPT-30B 单 A100 80 GB、BS16、SeqLen512：表列 FP16 2488 ms 对量化 1753 ms，SeqLen1024 对应 FP16 OOM 不能算倍率。不能把表内 ms 当每个输出 token 的间隔；未单独证实请求端到端并发、SLO 或后端移植。既有机制与执行依据仍归 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。

### [AutoPEFT v2](https://arxiv.org/pdf/2301.12132v2#page=7)

Replace #541。[v1](https://arxiv.org/pdf/2301.12132v1)已做 GLUE 转移；v2 表 3 的 BERTbase 用 RTE 选结构，再适配 CB/COPA/WiC/BoolQ，不是免费共享已经训练好的任务参数。五随机种子、训练集 10% 作新验证，四项均值 66.80、全参 66.01、LoRA 65.15，BoolQ 却为 70.86 对全参 72.17。来源搜索和每目标任务的适配及回归仍付费，不从可训练参数比例推统一墙钟或跨模型迁移。

### [f-DPG v2](https://arxiv.org/html/2302.08215v2#S4.SS5)

Replace #558。[v1](https://arxiv.org/html/2302.08215v1#S4.SS5)已有散度选择和同架构容量对照；v2 §4.5 / Figure 6 对 GPT-2 small 至 1.5B 多尺寸重新训练，分类器偏好分总体提高，但不同目标的分数及熵取舍未消失。熵不等语义覆盖，含不同规模/rollout，不能假设等算力。原同架构试验中 reverse KL 熵可先降后回，不写成必然坍缩；[Ch31](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径) 已分奖励/覆盖、接受条件及验证，本次不改书。

### [Mega-TTS v1](https://arxiv.org/html/2306.03509v1#S3)

Cross #396，同期榜与同 ID 首发依据见[来源账](../_sources/daily-20230608/DISCOVERY.md#目标主题补检与来源增量)。§§3.1–3.2 的序列预测只涵盖韵律码，另输入文本条件，由声学解码器消费、vocoder 生成波形；这不证明各因子统计独立。§4.1–4.2 在每个数据集抽 50 条、每段至少 20 位听者；VCTK 表 2 的韵律 MOS 4.18±0.09、4.32±0.11、真人 4.48±0.10（作者 95% 区间），训练语音规模 1k 和 20k 小时并不匹配；表 3 另用其他系统的少量演示，不能当完整同设定评测。强混响/背景音乐限制重构；分支、训练及评估都付费，不提供实时收益或个人声音复刻结论。

### [Iterative Translation Refinement v1](https://arxiv.org/pdf/2306.03856v1.pdf#page=2)

New #338。§§2–3.3 分开读原句和当前稿的 Refine、只看当前输出的 Paraphrase，以及随机起稿对照。表 2 WMT21 新闻德→英 Translate 到 RefineContrast：BLEU 30.90→22.88、COMET-DA .8606→.8452、COMET-QE .1128→.1162；迭代选择使用 QE，再报它不能当独立改进。人评不看源句，只有自然度证据；§3.5 的 Yakut→俄分组还不在该 COMET 语种支持内。重写与评分都增加串行调用，用 [Ch80](../../../../books/part-07-agent/80-reflection.md#用原始依据重查而不是只评价表达) 的证据分责解读，不把自然度或某个代理分当翻译可信性保证。

### [跨云与洲际训练实验 v1](https://arxiv.org/pdf/2306.03163v1#page=11)

New #16。§§2.1、3 按目标样本数形成一轮，各 peer 本地累计梯度、互相平均后再更新，分别计本地计算与通信等待。§7 图 1 的 ConvNeXt-L/ImageNet-1K 中 8×A10 与 spot DGX-2 是 621/413 样本每秒，成本按当时报价为 2.15/4.24 美元每百万样本；图 16 的 RoBERTaXLM 则在 8×A10 上更慢且单位样本更贵。价格和出网是假设计算，未模拟中断，不是质量归一化总训练费。Ch70 已分开模型质量、失败与可恢复成本，不把这一工作点写成通用跨云选型。

### [Generate-then-Retrieve v1](https://arxiv.org/html/2306.03411v1#S5)

New #135。作者先用微调的意图二分类器筛选 FAQ 流量，再把通过的短查询改成问题；§4.4 的验证集调阈值只用于 BM25/SentTrans 对照。表 2 同 BERT-rerank top-10 的原查询和 T5 改写对 BM25 原查询的 Hit@1 差值为 +0.07/+0.20；表 3 的 T5 路径归一耗时 0.0461 来自单台 p3.8xlarge、batch 16、含未接纳查询的 FAQ 流量，且 1.0 基线不含 T5 改写。不能把均值优势写成接纳后额外模型免费、整个商品搜索更快或 P99 加速。§6 用户可选反馈只覆盖展示过的结果，不能验拒检损失或端到端正确率。只保这组门控与表达变化需分别计的证据。

### [RLPG v3](https://arxiv.org/html/2206.12839v3#A4.SS6)

Replace #456。[v2 D.4](https://arxiv.org/html/2206.12839v2#A4.SS4) 已有缩短窗口及候选提议评价，不作首发。v3 D.6 表 12 首次分开统计 RLPG-H 的默认上下文截断 26.95%、提议上下文 30.95%、有任一截断 39.22%、两路同时 18.68%；表 12 的成功率是单行缺口字符串 exact match，仓库级无清楚相关不推「截断无害」。没有功能、安全或依赖闭合证据，不将这个口径写作新选择算法。

### [LipVoicer v1](https://arxiv.org/html/2306.03258v1#S5.SS2)

Cross #375，见[同期 eess New #2 及组合回证](../_sources/daily-20230608/DISCOVERY.md#eess-原榜恢复与具名处置)。§4 的视觉条件之外还有来自预测文字的识别引导；这一路不是外部采集到的真实音轨。§5 Table 3 同一 LRS3 数据的去除引导/完整工作点，独立 ASR 评估的 WER 为 84.9%/24.1%，同步 LSE-C 为 6.318/6.239，方向不全同；未报告 LRS2 同步指标。§5.4、§6 讨论文本预测偏差会使同步退步，生成声不能当原话的凭证。额外引导与生成开销不能从该实验推成实时。只保该多目标反例，不增加真实身份、录音恢复或生产职责的书稿结论。

### [Streaming Speech-to-Confusion Network v1](https://arxiv.org/html/2306.03778v1#S3)

Cross #408 由[同期 eess New #25](../_sources/daily-20230608/DISCOVERY.md#eess-原榜恢复与具名处置)确认，不使用跨日的登记界倒推。§§3–4 先检测段界，声学表示提供段间条件，每段 AR 候选可交第二遍 LM；不是逐个音频帧把首选当最终文字。§5 Table 2 的 LibriSpeech test-other 同 beam 8 下，RNN-T/S2CN 的 1-best WER 为 14.3/14.6，8-best 重排是 12.6/12.4。Table 3 streaming 重排为 10.9 WER、平均 18.6 候选，100-best 是 11.5 和 100 候选；候选预算不是端到端时延。远场低频词的 1-best 还相对 RNN-T 退 2.2%，不能混用其重排预算。段界前瞻等待和第二遍 LM 都计成本；只报告专用语音中间表示的反例。

### [Query Reformulation for Moment Localization v1](https://arxiv.org/pdf/2306.03422v1#page=3)

New #141。§§3.1–3.3 把改写后的问题仍送入给出整句一个向量的 2D-TAN；没有新增执行各条步骤的定位机制。Ego4D NLQ 验证集 Table 1，平均词数 7.56→14.91，R@1@IoU 0.5 为 2.86→2.51%，R@5@0.3 为 12.88→12.90%。不能从前一个差额分离表达长度与改写语义，也没比较其他定位器。额外生成和更长输入都需计费；不称增加步骤必然退化。

### [Essential Sparsity v1](https://arxiv.org/pdf/2306.03805v1#page=6)

New #315。§§3–4 先以预训练权重的幅值选掩码，微调时掩码固定，只训练存活权重，不是动态稀疏路由。RTE 比较的陡降约在 BERT-base 60% 和 OPT-1.3B 40%；两个家族配方不同，不把参数量当解释。§6 在 BERT-base、ViT-base 的较低稀疏条件下，直接幅值掩码与迭代训练剪枝未见显著微调性能差，较高稀疏度掩码相似性会下降。微调、迭代搜索、编码与实际 kernel 仍付成本，不由零值比例推延迟。

### [Distracted by Irrelevant Context v3](https://arxiv.org/html/2302.00093v3#S5.SS5)

Replace #545，只取新增 §5.5，[v2](https://arxiv.org/html/2302.00093v2#S5) 的既有 GSM-IC 不再重收。Table 7 的 DROP 足球切片，同一提示族加入忽略无关内容的说明以后，code-davinci-002/text-davinci-003 的 CoT 为 67.4→68.9 / 68.2→69.9，分步提示为 73.4→74.4 / 70.2→72.8。长段落中无关内容本来就存在，没有同题干净/加噪配对；不能把这组数当去噪因果或所有语料的改善。额外推理长度及输出核验仍付费。

### [Visual Foundation Models of Physical Scenes v1](https://arxiv.org/html/2306.03727v1#S5)

New #289。§4 以现有场景辐射场给出的图像约束扩散生成，生成器补出的面材和纹理不是新传感器记录。§5 Table 2 对 Mip-NeRF 360 的七个公开场景取平均，Nerfacto 到其同渲染输入经扩散处理后，FID 70.72→25.97，SSIM 0.79→0.62；FID 比对样本分布，SSIM 对同视图，不能混成一个“保真度”。额外生成迭代和跨视角检查计成本，未证明真实几何、长期状态或控制收益。

### [Learning with a Mole v1](https://arxiv.org/html/2306.03857v1#S5)

New #339。§§3–4 的训练辅助策略接收主策略沿原轨迹积累的表示和目标条件，不给辅助策略新的现场视觉；来自模拟器的监督回传主表示，部署不运行这个辅助分支。§5 Table 1 同一办公室 11 个 Locobot episode 里 BC 与 Navigability+BC 的成功率为 72.7/81.8、SPL 为 36.3/45.6。成功率仅相差一次成功，Table 4 状态消费方式还随模拟环境条件换排序。短轨迹、模拟监督和训练回传均有开销，等环境步数未证等总体成本；不承诺零碰撞或跨场景迁移。

### [Label-free Scene Understanding v1](https://arxiv.org/html/2306.03899v1#S4)

New #355。§3 以固定 CLIP 伪标和 SAM 掩码/特征作为派生来源，让另训的二维和三维网络交互校正；第二阶段仍保留 CLIP 训练目标，不把消费者相互同意视作真值。ScanNet 验证 Table 2 的完整设置为 28.4/33.5 mIoU，去第二阶段 CLIP 约束为 4.7/5.1，去交叉训练为 27.7/31.0。该小组消融不把全部差额归 SAM；投影、独立分支、训练与效果复核仍须成本。是真值不可由互训产生的局部对照，不提升为任意环境的观测接口。

### [TED v3](https://arxiv.org/html/2210.01351v3#S6.SS1)

Replace #484。[v2 §6.1/Table 5](https://arxiv.org/html/2210.01351v2#S6.SS1)已比较 MNLI 与目标任务过滤器；v3 新增 QNLI、SST-2 两个源。DeBERTaV3-base 教师和 xsmall 学生的 RTE 验证，MNLI/QNLI/SST-2 的过滤器分别 80.5/81.6/79.7，目标过滤器 81.8、无任务过滤器 LWD 80.2。过滤器复用不必然改善；未隔离任务距离或训练费用，不推成压层净速，v2 的 BERT 12→6 和 capacity gap 不重收。

### [Kernel-Based View of Language Model Fine-Tuning v4](https://arxiv.org/html/2210.05643v4#A2.T10)

Replace #488。相对 [v3](https://arxiv.org/html/2210.05643v3#A2)，v4 附录 B Table 10 增加实际无动量 SignGD、Adam 微调与两种核近似分列。LM-BFF TREC 每类 64-shot、经五个划分平均，实际两法 93.7/92.6，两种核类比 82.0/21.0。实际优化和在固定局部特征上的近似有不同工作条件；以同网格搜索也不保证同耗时或同收敛。只采新增反侧，不重收旧核推导或声称可以替代 Adam。

### [DITTO v4](https://arxiv.org/html/2110.04908v4#S6)

eess Replace #58。[v3 §6](https://arxiv.org/html/2110.04908v3#S6)已有音频子集选择；v4 加 L2-Arctic 及双目标同预算。用少量目标示例构造采集口径，选中目标的占比与微调后独立 WER 分开。Table 2 越南口音、预算 1230 秒下，GCMI/FLMI 的目标比例 97.1/100%，WER 却是 31.2/31.6，选择纯度不直接等于适配质量。配选特征、目标样本、标注及后续独立评估均计成本，不泛化到任意语言、多群体公平或非语音语料。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- 未恢复的机构和窄类公告须有 §2 对应日锚或具名原件才定点重开；腾讯仅在解除暂停后重开。#375/#408 的原日期缺口已由同期 New 关闭，不再请求替代日证。

## 6. 复核

复核者：Wegener（非报告和书稿作者）
结论：通过

[独立回执](../_sources/daily-20230608/INDEPENDENT_REVIEW.md)核对两份综合公告、具名 eess 差额、前 22 项、14 行来源、代表排除和 FaaSwap 写后；[尾批实稿复核](../_sources/daily-20230608/INDEPENDENT_REVIEW.md#尾批六项合稿回读)确认 28/28，其中 #289 表 2 改为七个公开场景。外部保留项不计为研究证据或全源覆盖。
