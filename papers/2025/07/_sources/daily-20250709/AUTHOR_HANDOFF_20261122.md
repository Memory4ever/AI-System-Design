# 2025-07-09 Daily：作者交接

只处理 2025-07-08 BJT。论文/书稿/报告层的待办分别说明；这是作者记录，不是独立复核。

## 先做独立 POST

2026-11-22：独立复核者 Aristotle（`01a202e8-c678-7ad0-bc7d-39d108632142`）确认 05177 和 05221 的实际落位已准确记录，最终通过。随后确认另外四项实际正文、来源注、唯一标记和相邻段：[04920 Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L896)、[04984 Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5193)、[05056 Ch20](../../../../../books/part-02-model/20-sampling.md#L404)、[Helix Ch44](../../../../../books/part-05-inference-system/44-decode.md#L163)，四项均通过。Helix 只采用厂商已公开的层内分片差额；Figure 4 是受限仿真，不以博文倒推同版论文日期，不修改已验 07-10。此回执不是整日报验收。

2026-11-22 独立复核者 `01a202e8-c678-7ad0-bc7d-39d108632142` 逐项读取正文章末注和相邻段。05065、05147、05158、05195、05197、05198 六项通过。本批另两项实际正文与原批准稿一致，但落位变过：05177（OpenS2S）现接「输入压缩率不等于输出时钟」的论证、位于视听多粒度段前，原 LST 段已在同章前部；05221（CTA）实际接批校正段，下接 PCSR，原训练期文本增强段已在同章前部。复核认为两处新衔接成立、范围没有改变；此处补记实际落位，待独立复核者确认两项最终状态。不搬回旧位置，不变更正文或既有日期。

作者重新定位了下面八个实存 Books 项：磁盘上的完整新增段落和 review note 与作者 §79/81 的提交文本逐字相等，独立 source-family marker 也存在。相等只说明可继续 POST，不说明两侧衔接及语义已被独立复核。请复核者读实存段落、两侧承接、marker、注及具体差额；复用无变化的 R146/R147、R150，不重存。

| 精确 v1 | owner | 实存正文 / 注 |
| --- | --- | --- |
| 2507.05065 | AGENT-TOOL-CALLING | [Ch78 正文](../../../../../books/part-07-agent/78-tool-calling.md#L240) / [注](../../../../../books/part-07-agent/78-tool-calling.md#L1301) |
| 2507.05147 | MODEL-SELF-ATTENTION | [Ch14 正文](../../../../../books/part-02-model/14-self-attention.md#L691) / [注](../../../../../books/part-02-model/14-self-attention.md#L941) |
| 2507.05158 | MODEL-FFN | [Ch16 正文](../../../../../books/part-02-model/16-feed-forward-mlp.md#L323) / [注](../../../../../books/part-02-model/16-feed-forward-mlp.md#L495) |
| 2507.05177 | MULTIMODAL-REPRESENTATION | [Ch23 正文](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4029) / [注](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L5221) |
| 2507.05195 | PLATFORM-EVALUATION-SYSTEM | [Ch66 正文](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L232) / [注](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7876) |
| 2507.05197 | TRAIN-RLHF | [Ch31 正文](../../../../../books/part-04-training-system/31-rlhf.md#L487) / [注](../../../../../books/part-04-training-system/31-rlhf.md#L1931) |
| 2507.05198 | MULTIMODAL-EMBODIED-VLA | [Ch26 正文](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L191) / [注](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3894) |
| 2507.05221 | MULTIMODAL-REPRESENTATION | [Ch23 正文](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2935) / [注](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L5223) |

## 共享 Books 精确请求

先请独立复核拟稿、确认 owner 与两侧，完成后由父任务协调保存。三份完整段及注按所链接稿；仅增指定正文、对应 source-family marker 和原稿 review note。

- **2507.04883，PLATFORM-SECURITY/Ch72**：在 optimizer/post-training 段后、clean-label 审计段前。只建议防御版本：“重训前须把收集组件、回放数据和部署模型当作独立信任边界。重置权重不会消除来自同一不可信组件或旧回放缓存的风险；先核对组件版本、回放来源与刷新时间，再从可信输入重建，并分别回归正常任务和隔离环境下的安全检查。小规模任务的局部结果不等于通用检测或重训安全保证；来源无法验证时保留已验模型并隔离旧缓存。”章末注说明只采防御生命周期、不采用普适检测界；精确 v1 的必要证据及反侧见既有 R74/R143。不写操作性投毒或规避步骤。
- **2507.04920，MULTIMODAL-WORLD-MODELS/Ch25**：Clifford 对象段后、“随机 latent”段前，按[§82 04920 完整段及注](RESEARCH_20261115.md#L87)。仅对象集合与跨时刻更新分工、给定时刻条件改变的支持范围；不授任意时间平移或物理可行性。
- **2507.04984，MULTIMODAL-GENERATIVE-PARADIGMS/Ch24**：SemFi 段后、motion-subtitle 段前，按[§82 04984 完整段及注](RESEARCH_20261115.md#L99)。区分带时间频带的 latent 与邻帧外部信息供解码；bridge 印式/期望中心保持隔离。
- **2507.05056，MODEL-SAMPLING/Ch20**：双条件 logits 段后、双小模型段前，按[§82 05056 完整段及注](RESEARCH_20261115.md#L111)。仅四种输入支持的有限差分及方差门控；不能作跨模态因果或通行解码保证。
- **Hummingbird、ROLT 链接层**：实际 exact-v1 DOM 分别验证 Hummingbird 的 IV Optimizations 是 `#S4`（原 `#SII` 不存在，II 是 Preliminaries）、ROLT 的 III Method 是 `#S3`（原 `#SIII` 不存在）。若现有 Books 相应正文还有旧锚，分别只替换为 [Ch49 精确原段](https://arxiv.org/html/2507.03308v1#S4)、[Ch26 精确原段](https://arxiv.org/html/2507.04039v1#S3)，不重跑 Methods 或改既有采用。
- **Helix，拟 INFER-DECODE/Ch44**：保存前独立复核博客事件、历史正文与同家族增量。建议在“推理 runtime 可以重新选择 TP/EP layout”段后、“Depth 与 Session”标题前插入：“超长历史下，单层 decode 的两个阶段也可以在同一组 GPU 上使用不同分片。注意力拆分历史 KV 并合并局部归一结果，FFN 按权重或 experts 再分工；中间的重排与通信是新增成本。它区别于把 prefill 和 decode 分给不同节点，也区别于运行时跨 decode step 切换 TP/EP。只有长历史读取的净节省能抵消重排与同步、且互联和请求流足以支持时，才有理由采用；短历史或通信主导时，固定分片仍合理。”章末只标 NVIDIA 技术博客 July 8 BJT、归档与 Figure 4 为受限模拟；不声称本文验证线上延迟或发布当时的精确论文版本。

## 当前报告的独立验收范围

[当前实际日报](../../09/README.md)已保存。请独立复核 [arXiv 日期恢复、当窗候选新增证据和新去重](ARXIV_DATE_RECOVERY_20261122.md)、Google Research 精确归档、Helix 的独立博客事件、来源截断范围、最终报告逐项对应、原反侧/隔离边界及 Books 变更。旧 R150 仅复用未变化的明确层。作者自读、Markdown 校验和上下文相同都不代替最终语义复核；有可执行工作时不签整日报完成。

### 17 项新审阅的 Books 比较起点（只读）

以下是本轮作者建议，不是独核结果；未承载的判断只在确有稳定新增且经独立复核后才开 PRE。不为凑改动把各论文局部结果写进正文。

- **02944 / Ch15**：现有“Head 怎样分化”已承载多路不等独立能力，尚未把各头条件动态传播的图与最坏 mixing/fidelity 的资格说清。若复核确认这条增量而非重复抽象，只补“图结构多样性及汇聚方式决定传播优势；平均 hitting time 不能替最坏起点混合时间”，不把 synthetic 图例当 LLM 性能。
- **02946 / Ch23**：Flow4Agent 与 EEA 附近已明确事件/局部读取、置信代理、重复编码、树搜索和固定观察预算。此次定帧时段重读只是该接口的一种实现；建议已有覆盖，不把局部吞吐推为一般收益。
- **02949 / Ch76**：现有证据回指与实体解析说明提及同一实体不是证据可用。建议只保报告中的 ECD 训练工作点，除非复核找到可验证的真实引用收益或独立域条件，不从代理分数推忠实度。
- **02957 / Ch22**：原 dense softmax 和近似低维读口、远端有损表示与全部恢复费已有解释。具体压缩空间恢复等价未闭，当前只保报告，不落书为精确或净速算法。
- **02976、02977、02990、03010 / Ch72**：现有隔离与实际副作用核验区分功能、权限、内容和监控；多轮上下文低风险不替完整输入，监督配置和恢复应独立验证。推荐逐一核为已有覆盖或仅报告受限防御评价，不新增操作策略或把测试结论写作生产保证。
- **02978 / Ch23**：若正文已有正向变换/反向恢复、视觉输入与已编码状态的分母则已有覆盖；否则只拟补按方向、维数、步数及同一可见支持分别评价，不写合成升阶规则为普遍空间推理测试。
- **02984 / Ch31**：见参考答案仅供训练教师、student 的部署输入、过程标签不等真实步骤的讨论。建议已有覆盖的范围只限权限和理由真实性，具体正负理由与偏好迭代保报告。
- **02985 / Ch23**：顺序输入已与并行输入有明确差别；若没有共享状态读写与模态对数量的区分，可拟在顺序融合处补“与每对模态独立融合相比，固定状态轮流读取省配对数量，付出顺序依赖和先前信息丢失，按输入长度、状态、串行时延及质量联合验收”。CMU-MOSI 只作受限例，不当任意模态数量证明。
- **02997 / Ch26**：现有示教回放与控制分责没有自动覆盖记忆向高层 planner 返回哪些动作候选、何时因偏离改计划；只有在完整 owner 对比确认缺口才写，且不把 sim 行动字典当真实 affordance。
- **03015 / Ch66**：“人口与行为维度改变时”现有正文已分别测无依据推断、否定已有证据和条件分母。建议已有覆盖至此；图像领域 60 个 prompt 保报告，不升级为通用公平性比例。
- **03038 / Ch20**：概率质量控制候选宽度、模型置信不等真实、随机/高熵重新分叉和全费已有承载。建议已有覆盖；不采用不可信的消融口径或将 PPL 写成事实 verifier。
- **03051 / Ch66**：建议仅报告三组数据集上的检测反侧；已有任务人口、真假类别、同训练预算和基线/真实错误分责，不固化特定 GRPO 参数或以代码分类替安全。
- **03052 / Ch49**：现文已分 2:4 可兑现算子、索引与码率、校准和回归。若经过复核仍有“同非零比例不同 pattern 自由度与指标分责”的具体差额，补在 2:4 到 block sparse 段之间；不写同样带宽/速度。方差校准仅作为有限工作点。
- **03069 / Ch31**：现文奖励代理与用户真实状态分责已有，但“受控反馈漂移下重新评分与旧任务重放”需对照偏好漂移段后才判断。当前只采模拟变化和回放的取舍，不把情绪分类分数当真人偏好。
