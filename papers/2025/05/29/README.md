# Daily Research — 2025-05-29

**规范：** V3
**窗口：** 2025-05-28 ～ 2025-05-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:38:00+08:00

## 1. 结论

本窗最能改变设计判断的证据是 **FP8 训练的可行性也由模型结构决定**：在 FOG 的受限对照中，只固定 Q/K 归一化增益不足以通过学习率衰减；加入子层输出归一化才在该对照中收敛。该差额已写入 Ch28 并通过独立写后复核。推理侧另一条主线是将**便宜的代理**与**有权提交最终结果的路径**分开：LAQ 用试生成估 KV 重要性，SpecExtend 用 target attention 选择 draft 的历史；它们不分别等于真实后续 query 或修改 target 的验证分布。

下列为本次有界检索入选的 30 个家族：27 个论文初发、1 个重要修订、2 个当日发布/实现事件。共 26 项标准审阅、4 项深入审阅，未复现实验。日榜的 1,242 个条目不是候选分母；在同一已恢复日榜的独立抽查中补回五项，详细边界见来源记录。首批准入、补回条目和 Ch28 实际写入均已独立复核。

## 2. 来源覆盖

原始页、分区位置、同家族日期、版本与各查询停止点见[来源记录](../_sources/daily-20250529/RESEARCH.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml) 的相邻第 852、853 项北京时间 05-29、05-23 | 已检查 | RSS 切片在本窗无具名技术发布；不推非 RSS 历史目录全部无事件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和日期邻界、模型/Agent/评价定向检查 | 受阻 | 同上；查到的多 Agent 研究文章为 06-13，非本窗 |
| SRC-GOOGLE-AI | [Research 五月 Blog 月页](https://research.google/blog/2025/05/) 完整列表至 05-23；另查 DeepMind Blog 与官方域主题 | 受阻 | Blog 月页不等论文目录；按用户要求不恢复指定 OpenReview 原件或同身份替代 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与日期邻界/模型研究定向检查 | 受阻 | 当前首页和定点搜索不闭合当日历史目录 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/) 及 qwenlm 官方域日期定点查找；校对当日日榜 QwenLong-L1 修订线索 | 受阻 | 没有恢复历史全目录；不把同家族修订重列为首次发布 |
| SRC-DEEPSEEK | [官方发布](https://www.deepseek.com/zh/news/r1-0528/)、[API 发布](https://api-docs.deepseek.com/news/news250528/) 与作者仓历史 | 已检查 | 05-28 服务公告可核；权重完整可得时间不由公告或空仓推断，固定模型卡在次日 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)，命中 [Kimi-Audio PR 103](https://github.com/MoonshotAI/Kimi-Audio/pull/103) 并查合并记录、差异 | 已检查 | 已核该窗内合并事件；未恢复完整历史 Blog 目录 |
| SRC-TENCENT-HUNYUAN | 用户要求停止官方入口和替代渠道 | 受阻 | 不追索、不采用，不以此行证明未发布；仅在用户明确重开时恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[release notes](https://docs.z.ai/release-notes/new-released) 及官方域日期查找 | 受阻 | 目标完整目录未恢复；日期搜索命中的用户下载问题不是发布 |
| SRC-BYTEDANCE-SEED | [前沿研究 Blog](https://seed.bytedance.com/en/blog_list/frontier-research) 及其 05-28 BAGEL 条目，核项目原报告与官方仓发布顺序 | 已检查 | 05-28 博文不是首次正文/权重；不是全部出版入口的覆盖断言 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与限定日期、模型/训练/发布搜索 | 受阻 | 可见索引不覆盖该日，不判无发布 |
| SRC-XIAOMI-MIMO | [MiMo 官方入口](https://mimo.xiaomi.com/) 及模型/日期搜索，核到 05-12 页面线索 | 受阻 | 未恢复 05-28 完整目录 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)、中文入口及作者公开的 SynLogic 线索 | 受阻 | 历史目录不完整；社区提交不等首正文；见账本的 v2 判断 |
| SRC-ARXIV | [05-28 官方 CS 公告快照](https://web.archive.org/web/20250528100311id_/https://arxiv.org/list/cs/new)，在唯一页面按模型、训练/推理、平台、Agent、视频与 VLA 主题有界发现，区分 New 675、Cross 69、Replacement 498 | 已检查 | 完成约定主题切片与具名修订判断；不作全 1,242 条题摘、修订或全文覆盖 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-05-28) | 日期榜头部主题线索与具名身份 | 已检查 | 社区榜和推荐不作首公开或全源证明 |

## 3. 候选与判断

论文首发使用当日 arXiv 公告且未发现更早同核心正文；已知先行发布另行区分。评分依次为设计增量、系统跨度、耐久性。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FOG: Towards Fully FP8 GEMM LLM Training at Scale](https://arxiv.org/html/2505.20524v1) | 2025-05-28 | 以架构而非只换 kernel 支持 block 内 FP8 GEMM；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype) |
| [GraLoRA](https://arxiv.org/html/2505.20355v1) | 2025-05-28 | 相同名义 rank/参数预算下重组低秩更新空间；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算) |
| [Lookahead Q-Cache](https://arxiv.org/html/2505.20334v1) | 2025-05-28 | 由试生成校准被 prefill 错估的 KV；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#multimodal-kv-选择必须区分-prefill-key-统计与-decode-query-需求) |
| [SpecExtend](https://arxiv.org/html/2505.20776v1) | 2025-05-28 | target 侧最近验证的相关性帮助 draft 缩读域；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#验证预算还要支付驻留搬运与执行成本) |
| [FireQ](https://arxiv.org/html/2505.20839v1) | 2025-05-28 | W4/FP8 与 KV4/Q8 协同出执行和量化路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantization-transform-与-number-format-必须共同选型) |
| [HAMburger](https://arxiv.org/html/2505.20438v1) | 2025-05-28 | 重新训练宏步与局部解码，放松每输出 token 一个主干 KV 的假设；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定训练分段、置信阈值和内核测量，不替换既有多步执行/验证约束 |
| [FlashVLA: Think Twice, Act Once](https://arxiv.org/html/2505.21200v1) | 2025-05-28 | 把视觉 token 选择与是否重新生成 action 分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测模拟策略，不凭稳定代理放宽控制提交约束 |
| [SWE-rebench](https://arxiv.org/html/2505.20411v1) | 2025-05-28 | 连续刷新可执行任务，暴露静态榜单解释的混杂；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Pretraining Language Models to Ponder in Continuous Space](https://arxiv.org/html/2505.20674v1) | 2025-05-28 | 自监督学习 token 内连续状态迭代，用前向换参数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#多个-token-draw-也可以只推进一个连续-state) |
| [Pangu Pro MoE](https://arxiv.org/html/2505.21411v1) | 2025-05-28 | 逐组固定份额改变逻辑负载和专家选择的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定分组和 Ascend 数字限此配置；不推广为运行时间均衡或通用部署要求 |
| [FastCache](https://arxiv.org/html/2505.20353v1) | 2025-05-28 | 时空 token 选择与层状态跨迭代复用共同节省 DiT 工作；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#同一-timestep-的跨迭代缓存是一条近似执行分支) |
| [RainFusion](https://arxiv.org/html/2505.21036v1) | 2025-05-28 | 视频注意力按 head 在线判定时、空、纹理稀疏模式；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#query-specific-approximation-risk-决定稀疏路径是否可提交) |
| [Scaling over Scaling](https://arxiv.org/html/2505.20522v1) | 2025-05-28 | 以边际通过率而非固定生成次数解释缩放饱和；2 + 1 + 2 = 5 | 标准完成 | 仅报告：拟合阈值受模型/评价口径约束，不作部署预算公式 |
| [Guided by Gut](https://arxiv.org/html/2505.20325v1) | 2025-05-28 | 用经训练的置信度与新颖性替代线上独立过程模型作搜索代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内生分数不代替独立验证，数学设置不能推广 |
| [QwT-v2](https://arxiv.org/html/2505.20932v1) | 2025-05-28 | 把部分补偿移至 block 输出并缩为逐通道仿射以便执行；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#post-quantization-recovery-必须同时通过质量与执行-gate) |
| [Paper2Poster](https://arxiv.org/html/2505.21497v1) | 2025-05-28 | 用任务答题将信息传递质量与版式视觉效果分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：排版用例的具体测量，VLM 双重参与限制可解释性 |
| [Bellman Distill](https://arxiv.org/html/2505.20335v1) | 2025-05-28 | 在受限 teacher 词表支持上求时序蒸馏目标；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher) |
| [SeRL](https://arxiv.org/html/2505.20347v1) | 2025-05-28 | 对小种子数据同时递推题目和共识奖励，实测过滤/共错影响；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [XpandA](https://arxiv.org/html/2505.20625v1) | 2025-05-28 | 对共享摘要中未决问题按需重读原片段，而非只单向扫描；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) |
| [Test-Time Learning for Large Language Models](https://arxiv.org/html/2505.20633v1) | 2025-05-28 | 用输入困惑度而非无监督输出熵驱动测试域适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控批次适配，不把用户流量默认变成更新权限 |
| [A*-PO](https://arxiv.org/html/2505.20686v1) | 2025-05-28 | 从在线组内相对估值切换到先离线估最优价值，再单 rollout 回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 KL-regularized 假设、标签和样本覆盖下的替代分支，不作 GRPO 默认替换 |
| [DIMA](https://arxiv.org/html/2505.20922v1) | 2025-05-28 | 把联合动作条件作为逐去噪步的注入，而非一次扁平拼接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可验证的模拟分支，不把局部置换观测外推到真实联合动力学 |
| [VSCBench](https://arxiv.org/html/2505.20362v1) | 2025-05-28 | 区分模态条件改变后的误放与误拒，用匹配样本核文本侧的安全读数能否迁移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#security-evaluation-要冻结攻击能力与检测器适用域) |
| [CogCalib](https://arxiv.org/html/2505.20903v1) | 2025-05-28 | 校准损失只送给先验模型似已会的样本，区别信心校正和学习未知样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：NLL 分流依赖本批模型与任务，未证实真实知识身份或通用后训练 recipe |
| [Why Distillation can Outperform Zero-RL](https://arxiv.org/html/2505.21067v1) | 2025-05-28 | 同类基座的少量精选教师示例构成对“可见多路径只来自 RL”的反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练预算和构造不同，模型文字迹象不是认识过程的可观测真值 |
| [DualParal](https://arxiv.org/html/2505.21070v1) | 2025-05-28 | 帧块错峰与模型按层切分同时成立，改变视频流水的显存账和跨卡状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对于 Ch24 已解释的去噪阶段流水，此版是有具体配置约束的层切分＋异步通信实现 |
| [CAAC](https://arxiv.org/html/2505.21472v1) | 2025-05-28 | 将视觉 token 内部重权与按置信度更改视觉／文本读量分开，成本和结果不可只看幻觉计数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖具体基座与续写设置，未证实注意力权重是事实可靠性的代理 |
| [RL in Name Only? v2](https://arxiv.org/html/2505.13697v2) | 2025-05-28 | 重要修订：新增长度偏差的分层诊断与结果附录；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [DeepSeek-R1-0528 服务发布](https://www.deepseek.com/zh/news/r1-0528/) | 2025-05-28 | reasoning 服务公开 JSON/function calling 支持边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本特定的 API 表面能力，未披露对应训练与普遍可靠性 |
| [Kimi-Audio PR 103](https://github.com/MoonshotAI/Kimi-Audio/pull/103) | 2025-05-28 | 推理实现显式编码多轮历史 audio-text 双流及时间对齐；2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确合并版本的接口与对齐行为，非音频时间轴的一般实现或新权重 |

## 4. 证据与知识整合

### [FOG: Towards Fully FP8 GEMM LLM Training at Scale](https://arxiv.org/html/2505.20524v1)

§3/Fig. 2/Appendix B 的同方向试验区分 OP、冻结 Q/K RMSNorm 增益，以及再加子层输出后归一化；约 42B token 是 cooldown 开始，不是宣称精确发散点。§4 Figs. 3–5 在受测失败轨迹看见后层尾部放大及 kurtosis 提前异常，不构成通用预测阈值。§5/Tables 2–4 的节点为 GH200；8B 对照较短（20B token），420B token 是 1.5B FOG-max，二者不是同一实验。§6/Appendix C 对 optimizer/state、高精度累计与其余算子另设限制。已将“架构锁定时继续混合精度；从头训可比较结构控制，短程监测不代长程”接在 [Ch28 的激活正则分支](../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype) 后；实际写入已独立复核。

### [GraLoRA](https://arxiv.org/html/2505.20355v1)

§§3.1–3.5 将权重切成完整的 (k^2) 个子块（不是只有 block diagonal）；每个子块独立低秩因子，同一个局部 rank 下总标量数仍约为 (r(m+n))，全矩阵可能达到更高 rank，但结构可表达集不是任意 dense 更新。§2 的通道梯度耦合及 §4 代码与常识基准、block 数/混合消融是有限诊断，不证明加 rank 总会过拟合或等参数就是等训练时间。Ch30 的预算网格及固定结构/Morpho 分支已承载“结构高 rank 不等 dense 任意更新”的判断。

### [Lookahead Q-Cache](https://arxiv.org/html/2505.20334v1)

§§3–4 的第一轮信号来自小 KV 预算下短试生成；用其 queries 重新给原 KV 排名，最后的 generation 不把试答案当必然提交。§§5–6 的 LongBench、Needle、长度/时延对照显示代理能帮助固定预算选择，却多付试前向并需要复选时可访问原 KV；不能从召回推断未知目标请求无损。Ch45 同样把 prefill score 当 proposal，另用 matched/decode-side probe 并在失配时保完整 KV。

### [SpecExtend](https://arxiv.org/html/2505.20776v1)

§2 用 FlashAttention、Hybrid Tree Attention 分担 prefill 和 tree verification；最近一次 target verification 的最后接受位置给 prefix chunk 评分，draft 才按选中的短 cache 起草，target 继续验证。§3、Table 1、Appendix E 的 Vicuna/LongChat-7B 与 EAGLE/小 draft 比较说明检索改善受测长输入，但注意力评分、取块与搬运并非免费；PG-19/8–16K 的倍率不可迁到其他并发、长度和端到端 SLO。Ch48 的验证预算与 target/草稿职责分开已经覆盖这个设计判断。

### [FireQ](https://arxiv.org/html/2505.20839v1)

§3 线性层把 INT4 权重在寄存器反量化成 FP8 计算，不是假设 Tensor Core 原生执行 INT4×FP8；attention 另用 KV4/Q8 和旋转前后不同缩放，Hopper 的改造 FlashAttention-3 支付加载、转换与流水调度。§4 的比较在 H100，FFN 局部和 prefill 的最优倍率来自不同 Llama 配置；不得相乘或当 decode/QPS/并发收益。Ch49 已强调量化几何、RoPE 变换资格、kernel 与全路径成本分责。

### [HAMburger](https://arxiv.org/html/2505.20438v1)

§3/Fig. 2 将若干上轮 token 组合为一个主干输入，轻 micro-decoder 依靠中间层状态生成本轮子序列与停止信号，需重训分段与新模组，不是把 lossless speculative verification 偷偷关掉。§4/Figs. 3–5 比较指令、数学、代码和长上下文；门槛移动同时改变质量与 KV 压缩，GPT-Fast 的 decode TPS 不涵盖 prefill、训练账或线上调度。论文未给序列无条件次线性/相同输出律保证。

### [FlashVLA: Think Twice, Act Once](https://arxiv.org/html/2505.21200v1)

§3 用视觉 token 贡献评分做输入剪枝，另用动作/视觉状态相似性决定是否复用；§4 的 LIBERO/OpenVLA 四组模拟任务对照减少视觉 token，同时分别测视觉计算、推理时延和任务成功率。这个对照不能证明线上闭环达到安全时限。图像或动作代理稳定也不能代替接触、新观察与控制器安全约束。

### [SWE-rebench](https://arxiv.org/html/2505.20411v1)

§2 筛选 PR、在版本化环境中验证测试行为；§3 固定 evaluator scaffold 并滚动更新任务，§4 明确 Python 和启发式筛选边界。作者观察静态 SWE-bench Verified 与新任务表现不一致；项目、任务难度和时效一起变动，不能把差距全归污染，也不能称未来刷新绝对免污染。Ch66 将污染、记忆和运行时证据分责，保连续重采样及统一评测口径。

### [Pretraining Language Models to Ponder in Continuous Space](https://arxiv.org/html/2505.20674v1)

§2 用预测分布加权 embedding 继续前向，再提交当前离散 token；这是一条连续状态，不是并行保留每个候选历史。§3 从头训练 GPT-2/LLaMA/Pythia；Pile 最大 300B tokens、1.4B 参数，另有 160M 的步数消融。§4 承认规模和附加推理计算限制；匹配更大模型的受测 perplexity 不等端到端时延或思考可靠。Ch20 已定义单一 soft state 的采样责任；本篇补前训练例证，不另改书。

### [Pangu Pro MoE](https://arxiv.org/html/2505.21411v1)

§2/Figs. 1–3 先全局打分，各互斥组再固定取相同数量的专家；在一组映射一设备的单 token 计数下可消去组间工作数量偏差，但改变可选集合及质量，不能推定所有设备等时或无 all-to-all。§4/§5 报告 Ascend 的硬件路径/吞吐，与条件模拟或其他平台不可互换。仅报告此模型的定额构造，不将其作为所有 MoE 的默认配置。

### [FastCache](https://arxiv.org/html/2505.20353v1)

§3 先按 hidden state 的时空显著性控制更新 token，再按统计判别复用层表示并作近似修正。§§4–5/Tables 1–3 的理论叙述与测量分别处理；DiT-XL/2 等受测图像/视频指标显示在特定阈值、缓存和基线间有折衷，变动快的区域减少复用。Ch49 已把跨迭代 hidden 省算视为另需验质量、身份与状态费用的近似执行分支。

### [RainFusion](https://arxiv.org/html/2505.21036v1)

§3/Figs. 2–4 以采样的 Q/K 推断某 head 该读时、空或纹理候选，再进入稀疏 kernel；采样并非精确密集注意力。§4 仅采用可分离的 CogVideoX-5B 设置及 §4.2 模式消融作局部证据；估计/稀疏调度也收费，attention 的局部提速不能签 VBench 全面等价或端到端 SLO。Ch49 的 query-conditioned 近似风险与稠密回退判断已可承载。

### [Scaling over Scaling](https://arxiv.org/html/2505.20522v1)

§3 将上界和每次有效成功率用于构造边际收益曲线；§4/Table 1/Figs. 2–4 的 1.5B/7B Distill 与 AIME/MATH-500/GPQA 依赖所选 proxy、任务、估参数协议。能在 N 个候选中命中并不保证无 oracle 的选择器找到该答案；生成次数也不是相同 token、调用并行度或墙钟。将其视为饱和诊断而非通用配额。

### [Guided by Gut](https://arxiv.org/html/2505.20325v1)

§3 树搜索使用 token 置信度与步骤新颖性，经 LIMO 数据上的 LoRA/RL 调整；§4–5 的 DeepSeek-R1-Distill 1.5B/7B 数学对照及消融明确区分搜索参数、基础 CoT 和外部 PRM。作者为不同方法给 16K/32K 等不同预算，不把名义使用的 GPU 内存、推理速度或小模型质量外推到等预算与陌生人口。内生高信心仍可错，只决定搜索优先级。

### [QwT-v2](https://arxiv.org/html/2505.20932v1)

§3.3–3.4 在量化 block 输出学习逐通道 scale/shift；取代 QwT 的较重前置补偿是一条对执行可吸收性友好的路，不代表所有 engine 已融合它。§4.5 基于 GPTQ/Llama3-8B 及 RTX 3090 初始化，§6 承认减少参数也损失继续微调的部分恢复空间。Ch49 将恢复质量与真实 kernel/后处理费用同时验收；不另把受测配置写成兼容要求。

### [Paper2Poster](https://arxiv.org/html/2505.21497v1)

§3/Appendix F 把版式相似、语言与评分、依据海报能否回答论文问题分开；§§4–5 的 parse→plan→render/comment loop 用渲染检查溢出，未证明事实忠实度。人工海报、VLM judges 和 PaperQuiz 的自动问答各有口径，§5.4 的特定 backbones/token 花费亦不同于通用海报执行成本；作者还指出局部修改串行的延迟限制。仅报告“视觉更好不等事实更能传达”的具体例证。

### [Bellman Distill](https://arxiv.org/html/2505.20335v1)

§§3–4 把每个前缀的 teacher token 支持缩到 top-p，再在受限动作空间做时序 backup；受限问题的性质不等原完整词表保证，也需要 teacher/student 使用同一词表。§5/Tables 1–4 以五 seed ROUGE-L 和 top-p/正则消融为主，部分基线复用原结果；训练时间及 GPT-4o-mini 局部评分不能当学生所有能力或生产时延。Ch29 已把 teacher 概率支集与蒸馏目标绑定，截尾质量和实际成本须另验。

### [SeRL](https://arxiv.org/html/2505.20347v1)

§3 让模型从小种子生成下一批问题，用难度、多样性过滤，再从同模型多样本一致程度构造训练奖励。§4 的 Llama-3.2-3B-Instruct、Qwen2.5-7B-Instruct、T1–3 和 F2–3 提供筛选消融及与规则奖励的局部交叉核验；最佳轮次比较不能签整个循环单调提升。投票是相关候选的共识，不产生独立正确标签；多采样成本及共同出错仍在。Ch33 已把伪 reward 和独立真值分开，也保留伪标迭代强化共错的边界。

### [XpandA](https://arxiv.org/html/2505.20625v1)

§3 动态分块后向共享信息库写 question–information pair，未解问题触发原片段的定向 replay；并非所有 chunk 一遍扫完也能保跨段依赖。§4 的 LongBench 等、GraphWalks/no/random/brute replay 比较与 4×A100 的 Qwen 1M 时延测量支持有限 query；重复调用、额外 replay 和模型对照身份不能折算为任意服务加速。Ch75 已承载原文保留、按需回读和工作集预算；不以多 Agent 名称另立机制。

### [Test-Time Learning for Large Language Models](https://arxiv.org/html/2505.20633v1)

§§3–4 用未标注目标数据降低 input perplexity，挑高困惑样本改 LoRA，而不是对实时下一词熵压低；输入拟合不是对输出正确性的因果保证。§5/Tables 2–3 的 AdaptEval 把受测适配域、指令和推理分列，冻结基座仍不能证明旧能力普遍无损。这里增加真实反向和可变 adapter 身份，不把“test-time”误作只增加 forward、单请求免费或自动取得训练权限。

### [A*-PO](https://arxiv.org/html/2505.20686v1)

§3 从 reference 的离线样本估固定 KL 目标下的 value，再让在线生成的一条样本满足目标 log-ratio/advantage 回归；不等单条任意采样足以覆盖原在线群体。§4/Figs. 2–5 对不同 value 样本数与难 prompt filtering 有消融；4×H100 的 GSM8K/MATH 与 8×H100 的长推理设置分开，原图成本记了两阶段但不外推任意参考覆盖。§5 的理论依赖理想 value/目标条件，实验不消除离线估计偏差与少见成功响应。

### [DIMA](https://arxiv.org/html/2505.20922v1)

§3 把一个物理 timestep 的环境转移实现为完整去噪，依次给单个 agent 的动作作为条件；去噪顺序不是物理动作执行顺序。§5/Figs. 4–7 使用 MAMuJoCo、Bi-DexHands 仿真与 2-agent Ant 的少量条件排列比较，不认证任意 agent 数、顺序的严格不变，也不把想象 rollout 当真实控制证据。额外去噪次数、全局 reward/terminal 预测以及真实反馈的代价不能由样本效率抵消。

### [VSCBench](https://arxiv.org/html/2505.20362v1)

§§3.1、4.2–4.3 将外观或文字相近、风险标签不同的样本配对，在受测视觉语言模型上分别统计合理拒绝与正常请求误拒，表 2 和 §5.3 显示文本侧读数不能替混合模态，降低错误拒绝或漏拒也不能忽略正常用途。GPT-4o 对警告/拒绝的分类不是真实危害或政策真值。Ch66 的配对安全/效用切片与受限 judge 已覆盖该评价判断；这里只保留对照逻辑，不采用具体攻击构造或模型安全排名。

### [CogCalib](https://arxiv.org/html/2505.20903v1)

§§3–4 先调整任务的回答样式，再用 NLL 和阈值分流；式 (3) 对所有样本计算交叉熵，只对低 NLL 样本额外叠加校准损失。§5.3 与附录 F.7 的统一、随机对照检验了这种分流是否有益；NLL 受答题方式与训练阶段影响，不是真实知识标签，ECE 的变化也不能认证跨模型校准或部署风险。标签取得、样式适配和训练费没有因此消失。

### [Why Distillation can Outperform Zero-RL](https://arxiv.org/html/2505.21067v1)

§§2–4 对同为 Qwen2.5-32B 家族的少量精选数学教师轨迹和既有 zero-RL 检查点比较；作者的 AIME 受限评估表明即使无需该阶段的 RL，也可以观察到多路径尝试样式和局部准确率收益。监督来源、筛样、损失与总计算并非配平，词频和输出上的自动标签不是内部因果，不能解释所有推理策略或建立蒸馏与 RL 的普遍优劣。

### [DualParal](https://arxiv.org/html/2505.21070v1)

§3 / Fig. 3 以不同去噪进度错峰推进帧块，再让设备执行分得的一段模型层；前块特征缓存在对应阶段，减少部分通信而不取消阶段间 P2P、首块等待或排空。§4 对 Wan2.1 的 1.3B、14B 不同分辨率和资源设置分别测，不可把局部窗口上界解释成无限稳定的连续性，也不把单卡最大峰值当整组显存。Ch24 已区别阶段吞吐与首块延迟，本次保留此层切分实现、输入条件和测量反侧，不为此添加独立章节机制。

### [CAAC](https://arxiv.org/html/2505.21472v1)

§3.4 在一条路径用视觉位置的参考注意力修正重权，另一条先评估当前生成置信度，再在不确定时改变当前视觉读入的 attention logits；后者需要额外模型读数，不能当原路径无成本。§4/Tables 1–2 的 LLaVA 与 InstructBLIP 对照应同时看 CHAIR/AMBER 的错误、视觉实体覆盖与续写长度。同样的输出长度上限不代表实际输出相同；低置信和注意力读数不是事实证据或完整校准。

### [RL in Name Only? v2](https://arxiv.org/html/2505.13697v2)

本窗是日榜 #1064 的 v2，对比[v1](https://arxiv.org/html/2505.13697v1) 的已有结构论证后只审新增附录 A、B：对正确与错误响应、是否已有正确解的组分开观察长度，并补正负筛选 ISFT 的 held-out 曲线。两种 Qwen2.5 小基座、GSM8K/Countdown 与相同 rollout 数的受控设置不是任意任务等价；负例-only 对 Countdown 有明显反侧，同一正确性组的长度也可能携带多种语义。附录是对广播 advantage 与长度归一共变的诊断，不是长度因果或应停用 GRPO 的证明。Ch33 已区分共享 outcome、位置分配和长度权重；不据一次修订重复记家族或改书。

### [DeepSeek-R1-0528 服务发布](https://www.deepseek.com/zh/news/r1-0528/)

05-28 [API 公告](https://api-docs.deepseek.com/news/news250528/) 支持该服务版本公开 JSON output/function calling 与调用方式不变两项，不证明此前所有接口都没有、结构化结果必然正确，亦无细粒度训练/推理因果。较迟的[固定模型卡](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528/blob/4236a6af538feda4548eca9ab308586007567f52/README.md)和权重上传是另一事件；不把其 AIME、token 或训练叙述挪回 05-28。未运行线上服务或自行测可靠性。

### [Kimi-Audio PR 103](https://github.com/MoonshotAI/Kimi-Audio/pull/103)

公开合并 15:48:28 UTC 仍在 05-28 BJT。[固定差异](https://github.com/MoonshotAI/Kimi-Audio/commit/66b406ec3d5443ed0b322ebfac449f633a65aed2) 将历史角色的 `audio-text` 内容区分波形与文字，并从模型配置读声学延迟 token；prompt manager 以延迟占位和两侧填充组织历史，再由现有生成流程消费。README 与两个示例是接口证据，不是声文逐词对齐、所有历史模式或实时性保证。不能从实现 commit 推出新模型 checkpoint 或通用增益。

## 5. 缺口与下一步

- 本窗终态保留项：§2 所列机构首页、邻点或定向原件不足以覆盖历史日目录。若取得带原始日期和范围的对应 05-28 历史索引、公告或精确版本原件，定点重开该家族；这些缺口不用于正面证据、不进入 Books、不支撑无遗漏或性能、安全保证。
- 已停项：腾讯混元及其替代入口、指定 Google OpenReview 原件及同身份材料均按用户要求不追索。只待用户明确重开，不扩大来源。
- 窗外、非阻塞：[MemOS 短稿](https://arxiv.org/abs/2505.22101v1) 的官方最早公告与 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2505.22101) 限定 arXiv 在 05-29 BJT；不把 05-28 UTC 提交日当本窗正文日。若另外出现本窗作者可验证的公开原件，仅定点核早稿。[DeepSeek 固定模型卡](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528/blob/4236a6af538feda4548eca9ab308586007567f52/README.md) 亦留给其事件归属日。

## 6. 复核

复核者：`/root`（原稿与 Ch28 写后）、`/root/audit_20250529`（新增条目与整日报告）

结论：通过

回读同日日榜的五个确切位置、独立抽查负例、核对固定版本和机构日期界限；依复核纠正 CogCalib 的损失及对照引用，删去 FlashVLA 不足以外推的百分比。原 25 项和 Ch28 实际写后复核继续有效。
