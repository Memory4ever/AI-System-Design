# 08-19 · 定点写后读回、Books 决定与机构覆盖

复核人 Popper，非本日报和 Hume 来源作者。只读 2025-08-18 BJT 的[实际日报](../../19/README.md)、[已签必要证据](INDEPENDENT_EVIDENCE_20261123.md)和[机构手记](SOURCES_HUME.md)。复用未变化的审阅，不重读全部 11 个 arXiv 证据段；未改日报、书稿、索引或 State。

## 作者点修读回

| 实际 §4 | 独立读回 |
| --- | --- |
| [SeamlessFlow](../../19/README.md#seamlessflow) | **通过。** 逐 token 的真实版本保留；8K samples/s、20K tokens/s 与同 Qwen3-8B/32B 的 64K 良性代码组分开，没有把不同任务或 32/64 GPU 说成换模型，未把框架级速度归于标签。 |
| [CHORD](../../19/README.md#chord) | **通过。** [Table 1](https://arxiv.org/html/2508.11408v1#S4.T1)两组读数准确，5k 专家／20k RL 不重合，固定全局系数加 token 权重与衰减系数组不等单因素；长度只是另一个分母。 |
| [MoNaCo](../../19/README.md#monaco) | **实际点修尚未通过。** 已换实际 Fig. 9 与附表 6 的引用，但仍写“两模型最高 58.7% F1”和“自动/字符串判分”。[附表 6](https://arxiv.org/html/2508.11133v1#A1.T6)的 oracle 为 GPT-4o 58.67、Llama-3.1-405B 58.83；可直接并列或写“约 59%”。[§5.1](https://arxiv.org/html/2508.11133v1#S5.SS1)是 GPT-4.1 对 gold 判分，不是直接字符串匹配。保留 closed-book／BM25／oracle 三臂和预算限制，不能用摘要 61.2% 补洞。 |
| [GVT](../../19/README.md#gvt) | **通过。** Table 4 用原始 rFVD 40 对 12.6，同为 1,868 tokens，不再移植错误倍率，Table 3 的消费者不代码率或训练泛化。 |
| [DR. SAF](../../19/README.md#dr-saf) 与 [ADMIRE-BayesOpt](../../19/README.md#admire-bayesopt) | **通过。** DR. SAF 采用 Table 2 的真实长度、准确率和效率反侧，Fig. 5 的 Qwen3 训练另列；ADMIRE 改用 Figs. 5(b)/7 并区别 IFT 平均墙钟计价和 Pile/RegMix 规模代理，不签新的实际在线训练费用。 |

ELIB 附带核了新增 Q4_0 后端反侧：吞吐和 PPL 的两个读数正确，约束不变。其余 v1 和两条修订沿用 [Evidence 回执](INDEPENDENT_EVIDENCE_20261123.md)；不再重读。

## 两项 Books 最终建议

- **SeamlessFlow：已有覆盖，主责 TRAIN-DISTRIBUTED-TRAINING。** [Ch36 可恢复 Rollout](../../../../../books/part-04-training-system/36-distributed-training.md#L1773)已说明 rank 依据可恢复性与 goodput 调度，切换须暂停、装载权重、重算继续所需 KV，且不改写已生成动作的版本；[Ch36 轨迹数据面](../../../../../books/part-04-training-system/36-distributed-training.md#L1861)保原 token 与逐 token logprob。真正的补充问题是跨版本续写时谁是各位置的行为策略：[Ch33 已有消费合同](../../../../../books/part-04-training-system/33-grpo.md#L3649)要求按真实版本边界保留各段 token 与生成时的 behavior logprob，禁止拿新策略补算旧分母。SeamlessFlow 的逐 token 版本标签是更直白的记录方案，比分配一个轨迹级时间戳更细；按同版本连续段记录并能还原每个 token 的身份时，语义已覆盖。论文没证明仅存版本就能恢复真实概率、消除分布偏差或缩短同质量训练，不增 Ch36 或 Ch33 段。
- **CHORD：仅报告，目标归 TRAIN-GRPO，不移权到 Ch29。** [Ch33 的专家 CE 实段](../../../../../books/part-04-training-system/33-grpo.md#L1537)已经保留原 on-policy group，在单独归约与系数下加入独立 teacher-forced CE，明禁把专家文本伪作 old-policy 样本；[Ch29 的 token 加权实段](../../../../../books/part-04-training-system/29-sft.md#L545)解释概率门和归约规模不是相同现象，监督 token 概率也不是因果信用。CHORD 的全局系数与局部权重组合不是 Ch33 所述成功计数门的同一个规则；配方可以留在报告，但其两个变体同时改全局调度，不能以表 1 单证 token 权重，也不足以给出可跨配方迁移的退火/门控选择。因此不标“精确机制已有覆盖”，也不因同名新增章节论点。

## Qwen 实际条目与 no-shift

**实际条目通过，仍仅报告。** [日报开放事件](../../19/README.md#qwen-image-edit--制品开放)已对齐 [HF PR 原始创建/合并记录](hume-qwen-image-edit-pr1.json)、merge SHA 指向的固定制品目录、作者固定 README 与既有根稿。08-18 BJT 是制品可取得事件；不宣称精确首开放分钟。原双路条件在根稿里，官博的 08-19 BJT 说明仍是另一事件，不倒填或挪日期，不增家族、不重评根稿。没有把可见文件当实测成效，也没有读取或采用身份仿制。另将正文中的复合根稿链接拆指 [§4.3](https://arxiv.org/html/2508.02324v1#S4.SS3) 和 [§5.2](https://arxiv.org/html/2508.02324v1#S5.SS2)即可精确定位，不影响本项处置。§2 的“独立准入待签”是可同步的陈旧状态。

## 机构覆盖与 DAY

- [Hume 的 13 家机构行](SOURCES_HUME.md#机构日期切片与停止点)可接受为有界机构覆盖：7 个实际目录/日期切片已查、5 个历史技术流缺原件、1 个用户停查。不是全机构或全网络无遗漏。独立解析本地原件：OpenAI 窗内索引为可读目录而非空页，具名运行状况没有新的研究机制；两份 Anthropic Research 原件各有 72 个不同 publishedOn 值且八月最新同为 08-15T16:52:42.888Z；Seed 两个首面分别为 18／15 条，按 PublishDate 转 BJT 后日期为论文 09-01→08-13、Blog 08-21→08-14 夹窗；MiniMax News p6 的 08-22／08-11／08-05 只闭新闻切片。
- 独立抽读官方入口：[Google Blog](https://research.google/blog/2025/08/) 08-20→08-14 不代学术目录；[Meta 许可更新](https://ai.meta.com/resources/models-and-libraries/cwm-license/)的 08-18 不是 [CWM 技术发布](https://ai.meta.com/research/publications/cwm)的 09-24；[DeepSeek API](https://api-docs.deepseek.com/news/news250821/) 08-21→05-28 不代 Research；[Kimi Blog](https://platform.kimi.com/blog) 08-22→08-01、[ERNIE Research](https://ernie.baidu.com/zh/research/) 09-12→08-14、[MiMo Paper](https://mimo.xiaomi.com/) 09-19→06-04 均复现边界，Kimi-K2 和 MiMo-VL 具名 Releases API 均为空，但不推未发布。独立对读 [GLM v4](https://arxiv.org/html/2507.01006v4)→[v5](https://arxiv.org/html/2507.01006v5) 的标题、段落、表行及公式文本，461 对 461 块只变标题词序；不升修订、不挪 v4。混元未查。上述五个历史技术外缺和一项停查只按 Hume 的定点重开条件保留，不用于正证、Books 或无遗漏断言。
- **不签 DAY。** 实际稿 MoNaCo 仍有上述两处需改；§3 的 SeamlessFlow／CHORD 仍是“暂缓”，实际处置尚未同步。§2/§5 还须把 arXiv 已核范围与本窗剩余相关主题的实际停止点写清，而非沿用“独立准入、重要修订和必要证据未验收”的总括。当前[原榜交接](ENTRY.md)能证明原榜与具名首批，不足以代作者最终停止点。以上是可执行工作，不列作机构终态缺口；无需复跑已签的 11 项。
