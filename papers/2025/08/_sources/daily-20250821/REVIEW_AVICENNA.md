# 2025-08-21 · 七项实际证据独立回读

Avicenna，非日报作者。只核 [当日作者稿 §3–4](../../21/README.md#3-候选与判断)的七项和必要 Books 论点，身份与日期沿用[独立首批](INDEPENDENT_ENTRY_20261123.md)。不改日报、Books、日期、索引或 State，不签日频 Coverage 或 DAY；未使用 Catchup，未请求混元。

## 先前三项实际回读

| 现稿与原件 | 判定 |
| --- | --- |
| [#45 Dynamic KV Placement](../../21/README.md#dynamic-kv-placement-v1)，[v1 §III–IV](https://arxiv.org/html/2508.13231v1#S3) | **证据与仅报告通过。** Eq. 2–5 的每层/步读写与迁移在两级带宽和 HBM 容量模型内比较，退火只近似搜索前视窗口/迁移比。LLaMA-3.1-8B 的约 30k+10k 来自真实 trace，但性能为模拟。Fig. 3 静态归一、低稀疏时页级和 reactive 仅小幅受益；Fig. 4 在 60% 稀疏率用合成访问漂移并相对无限 HBM。末句「估计上限」宜改「前视近似对照」，更一致，不是重新定级。[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从不可逆-eviction-到可恢复的分层-recall) 已保冷热驻留、回取、漂移与链路争用。 |
| [#78 X-MoE](../../21/README.md#x-moe-v1)，[v1 §4、§5.1–5.4](https://arxiv.org/html/2508.13337v1#S5) | **机制、对照和仅报告通过；正文设备口径待点修。** Frontier 将每个 MI250X GCD 计一个 effective GPU，现稿仍只写 GPU，需首次注明 Fig. 10 的 16～1024 均按 GCD 计，不能读成同数整卡。弱扩展 10.1B/EP=8 递增 batch；强扩展 55.2B 固定 2048、X-MoE EP=64/Tutel EP=128，128 GCD 时后者无可运行读数、1024 时接近。545B 展示另属容量。Fig. 12 固定 PFT 的 RBD 开关是单层、32 GCD/EP=32 的 dispatch，1.55× 不代全训练；节点内展开/局部交换仍付费，[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract) 的 dispatch 合同及 FUSCO 段已有跨节点少发、节点内仍分派；不从容量因果推出普遍拓扑/精度选择。 |
| [#106 GPU-aware Allreduce](../../21/README.md#gpu-aware-allreduce-v1)，[v1 §§3–5](https://arxiv.org/html/2508.13397v1#S3) | **点修后通过。** 实稿已写多进程不改变目标规约的逻辑 GPU 集合，而不是说 communicator/rank 组成不变。Fig. 5 两臂均 1 进程/GPU、小消息标准 MPI 优；Fig. 8 大消息是另一 MPI 比较，Fig. 11 为不同平台、分 stream 的 NCCL/RCCL；Cray MPICH 的 IPC buffer 限制也不能外推 Delta 结果。[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#通信时间与全网字节效率需要不同账目) 将启动、字节、copy/reduce、争用和实际完整步分开，受测平台结果不要求改书。 |

## 新四项实际回读

| 现稿与原件 | 判定 |
| --- | --- |
| [#169 VGQ](../../21/README.md#vgq-v1)，[v1 方法、Tables 3–4、Limitations](https://arxiv.org/html/2508.13515v1) | **通过，维持仅报告。** 方法把普通 VQ 的外观和另有码本的位置、角度、尺度及特征，经 splat 与融合交同一 decoder。Table 3 是 Mini-ImageNet，1→4 rFID 13.11→8.38，而 3→4 PSNR 20.61→20.59；Table 4 是另一组 ImageNet 50k，原/四高斯为 1.00/0.556，固定 256 tokens/image、相同表列码本不等总 payload 或解码费相同。四个是每 token 固定配置，不是按区域自适应密度；原文把后者列为未来工作。当前稿未写成自适应。[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为生成整理邻域而不只压低重建误差) 已保重建、理解、生成各自验收，没有足够下游证据改变表示合同。只签 v1。 |
| [#210 MSRL](../../21/README.md#msrl-v1)，[v1 §4.3–4.4/Tables 3–5](https://arxiv.org/html/2508.13587v1#S4.SS4) | **通过，维持仅报告。** Table 3 是 SFT-only 对 RL-only，涉及 RL 的臂用文本 reward；93.17/93.83 是执行率而 77.61/62.29 是高层分。Table 4 为单阶段 reward 对照，文本→文本+视觉使低层 78.06→78.56、高层 82.69→82.44、执行率 97.00→96.33；不与 Table 5 的两阶段 83.83 或整套主结果拼接。正文没有把执行率当整体保真；可将「仅用文本 reward」显式限于含 RL 的臂。[Ch31](../../../../../books/part-04-training-system/31-rlhf.md#奖励模型的识别边界与读出设计) 已有结构和渲染奖励分账，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表示可执行消费者可用与原观测保真是三份义务) 已有执行/消费/保真三义务。不取生成代码、执行路径或复现。 |
| [#296 DARS](../../21/README.md#dars-v1)，[v1 §§3–4/Table 1](https://arxiv.org/html/2508.13755v1#S4) | **通过，维持仅报告。** 基线 8/128，Depth-Naive 32/128，Breadth-Naive 8/3072；DARS 和 DARS-B 的 32 是同题上限，不是所有题实际采到 32。Qwen2.5-Math-7B，DARS 的 57.0/81.7 与 Breadth-Naive 的 57.7/79.2 是不同尺的相反方向，DARS-B 为 58.1/82.1。每题测试 128、按最高 Pass@1 选点、训练分组学习率 1e-6/5e-6；同 PPO mini-step 不等同训练费、同超参或可识别的双因子对照。[Ch33](../../../../../books/part-04-training-system/33-grpo.md#先决定采哪些题再决定候选支持) 已区分 prompt 到达分布与候选支持，不由此写新的通用预算或默认阈值。 |
| [#397 LongMab-PO](../../21/README.md#longmab-po-v1)，[v1 §§4–5.4/Tables 3–4](https://arxiv.org/html/2508.13993v1#S5) | **通过，维持仅报告。** §5.2 确认每题 30 响应；Qwen-2.5-7B 的 bandit vs 随机 Avg F1 42.26/40.97，MuSiQue 43.25/44.87，完整上下文 Direct-PO Avg 39.47。Final-Dist 还先跑探索再选固定 top-K，不能视为同搜索费用。Table 4 的不同 K 不单调；采样前改变片段不改变 DPO 消费合同，embedding 可比分散程度不认证事实或部署检索。[Ch27](../../../../../books/part-04-training-system/27-data.md) 已说明同题多候选/保留规则及 embedding 代理，[Ch34](../../../../../books/part-04-training-system/34-dpo.md) 已区分离线 pair 生产和优化器消费。 |

## 机构具名日期边界

- **OpenAI：通过窄发布。** [官方 API Changelog](https://developers.openai.com/api/docs/changelog#august-2025) 2025 年 Aug 20 条为 Conversations API 的官方日期级发布，独立对象与 Responses 配合；不倒填次日 Connectors、现行文档全部行为或 KV 复用，未证明 Research 源全窗。
- **Seed-OSS：通过一个生产者的一次公告；不签权重全齐的首公开时间。** [初始官方仓固定正文](https://github.com/ByteDance-Seed/seed-oss/blob/79f8ca3ce8976861ac3735916b312bee5ec77e7a/README.md#news)与 [Base](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base#news)、[Base-woSyn](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base-woSyn#news)、[Instruct](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct#news)卡同写 08-20，不作四个独立发布。Instruct 的 15:03:26Z initial commit 不是可见性；[讨论 #1 原 API](https://huggingface.co/api/models/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/1)的 `createdAt=2025-08-20T21:58:13.000Z` 是 08-21 05:58:13 BJT 的正控，只支持届时 repo 有公开讨论，不证明更早何时可访问或全部权重齐备。[08-21 Blog](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)属同一家族的次日文章。
- **DeepSeek：这两个已具名事件都不归 08-20。** [Base 讨论 #1 API](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1-Base/discussions/1)实见 `createdAt=2025-08-19T14:49:48.000Z`，即 08-19 22:49:48 BJT，是当时制品已经可被讨论的正证，不认证权重全部就绪或精确首发；[API 的 V3.1 公告](https://api-docs.deepseek.com/news/news250821/)官方日期则是 08-21。两事件不重列，不据此给其他 08-20 可能差额或全窗打零。

## 三处点修及机构正文读回

- **七项实际正文通过。** [#45](../../21/README.md#dynamic-kv-placement-v1) 现在以「前视近似对照」收尾，不再叫估计上限；[#78](../../21/README.md#x-moe-v1) 已明写 Frontier 按 MI250X GCD 计有效 GPU，且两套扩展数字一律用 GCD；[#210](../../21/README.md#msrl-v1) 现把 Table 3 的文本 reward 限于 RL-only 臂，不施加给 SFT-only。原反侧及仅报告判断不变。
- **Conversations §3/4 通过。** [公告](https://developers.openai.com/api/docs/changelog#august-2025)只证当日长期会话接口，[现行指南](https://developers.openai.com/api/docs/guides/conversation-state#using-the-conversations-api)只核独立资源身份及其与生成的职责分工；实段未倒填字段、保留规则、费用、次日 Connectors、后端 KV 或可恢复的 Agent 执行状态，保持仅报告。
- **Seed-OSS §3/4 通过。** [固定首帖](https://github.com/ByteDance-Seed/seed-oss/blob/79f8ca3ce8976861ac3735916b312bee5ec77e7a/README.md#news)及[作者模型卡](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base-woSyn#evaluation-results)区分 Base 两资产和独立 Instruct。MMLU-Pro 含/不含是 65.1/60.4，GPQA-D 反向 31.7/35.2；当前段落不从版本标签反推合成数据的单变量因果、全权重可见时刻或 512K 实用上限，保持仅报告。

## §2 有界读回

实读 §2 全表的范围与状态，不把局部抽查签成十四源全窗。Seed 英文两 API 以 `x-tt-locale: US` 独立各取 18 条；Google 08-20 Blog 与 PMLR 同核、Meta 第 7 页的 08-22/08-14 邻接、OpenAI Changelog 发布与 Research 外缺、DeepSeek 已核两个窗外事件均没有被拿作全窗补证。Qwen、Kimi、ERNIE、MiMo 的「已检查」只承接表内入口和有限显示，不对未访问的发布支路宣称无命中；Z.ai、MiniMax、Google/Meta 学术流、OpenAI/DeepSeek Research 缺片仍按原限制保留。混元不请求。

**一处可改的计数：** Anthropic 正常解压复取 288,878 B，`Memento-Datetime` 与最近日期 `2025-08-15T16:52:42.888Z` 均一致。归一转义后按 `publishedOn`+`slug` 配对并去重得 75 对，按单独时间戳去重的一次提取是 45，不能写「72 个不同 publishedOn」。建议删该数字，仅保「快照中最新 `publishedOn` 为 …」或明示具体条目筛选及分母。单次捕获无权外推窗末。其余终态仍不签。后批见[单独回执](TAIL_REVIEW_AVICENNA.md)。

## 终稿后批实际读回

| 现稿 | Numbers 与 Books |
| --- | --- |
| [#1 EvoVerilog](../../21/README.md#evoverilog-v1) | **通过。** [v1 §§4.1–4.2、4.5/Table 5](https://arxiv.org/html/2508.13156v1#S4.SS5)证 50.8/64.4 是 pass@1、89.1/86.7 是 pass@10、83.3 是去 Idea Tree；另有 standalone/AutoChip 对照，20 次上限不是逐臂等编译/LLM tokens。06-26 是提交，08-20 是本窗正式 New；定点查到的 2507.01438 原件是 EdgeLoRA，不是同核早稿。Ch66 已要求按候选、预算、实际通过分账，有限 HDL 台架不加长期或硬件保证。 |
| [#69 Prune2Drive](../../21/README.md#prune2drive-v1) | **通过。** [v1 §4 Tables 3–4](https://arxiv.org/html/2508.13305v1#S4)复核两模型各自保留数、CUDA prefill/decode 两组倍率、对应评分回落，以及 DriveLMM-o1 同预算 min/cos 63.0/68.3。现稿不把框架比较说成单部件独立因果；Ch23/Ch66 的表示保留与离线任务验收无需改写，也不支持动作、道路使用或服务时延保证。 |
| [#255 Hidden Cost](../../21/README.md#the-hidden-cost-of-readability-v1) | **通过。** [Table 1](https://arxiv.org/html/2508.13666v1#S3.SS1)的 C++ DS-V3 76.1%→76.8%、输入减 30.8%，Phi-3.5 16.9%→12.7%、输入也下降，均为同语言的 FIM 比较；Python 保语法缩进，输入计数不代墙钟或恢复验证。保 Ch66 同题和测试义务，不写通用预处理配置。 |
| [#278 CausalPlan](../../21/README.md#causalplan-v1) | **通过。** [v1 §4.4/Table 2](https://arxiv.org/html/2508.13721v1#S4.SS4)三臂 121.3/141.3/150.7 及 PBT 146.7→133.3 正确；Fig. 4 是五个 BC 代理而非真人；附录 C.4.3–4.5 同时证轨迹来源与额外训练/推理成本。只良性游戏任务，Ch81 的计划、执行与回退权限不由该分数改变。 |
| [#325 COCO](../../21/README.md#coco-v1) | **通过。** [v1 Table 2 及实现段](https://arxiv.org/html/2508.13815v1)证 .6399→.6875、15.6→22.7 s 是 AFlow 对同模型监测，15.0 s 是异构监测者，不是只换异步。人工布点和监测负担均保留；[Ch81 的外部效果、补偿与最终验证](../../../../../books/part-07-agent/81-workflow.md)是另一条更强合同，没必要更改。 |
| [#576 Hawkeye v2](../../21/README.md#hawkeye-v2) | **重要修订通过。** v1/v2 §3.2 的 Algorithm 1 与文内目标同改 `len(a)`→`len(c_orig)`，冻结答题者不变。v2 Table 2 的 MATH500 80.1%→75.5%、1463.0→474.9 原值正确，Table 1 的 full vs CoT-only 不误当匹配质量的净加速；建议把「最终正确率计算奖励」精确成「逐样本最终答案 exact match」，不是批正确率。Ch33 奖励参照、Ch42 请求计时分责保持，只记版本差、不重评分、不改书。 |

§3/4 相符：12 个 New v1、2 个机构发布、1 个 Replacement，14 标准、1 深入、15 个逐项仅报告；报告级 Books 仍为「纳入本次」。#479 MMAU-Pro 的 `2025-08-19 16:33:49 UTC` 是 `08-20 00:33:49 BJT` 的投稿，回顾 08-19 与正式 Cross 可并存，确切更早公示仍隔离。#687 撤回不入候选，不用其后 v3 回填。

## DAY 结论

**本窗 DAY 通过；待作者更新完成状态后核 FINAL。** 原榜及具名纠错复用现有首批/后批；普通项分层：New #8/#139 为没有新增受控机制的整理、#303 为限定语料定性；另补读 Cross [#441 2508.13313v1](https://arxiv.org/abs/2508.13313v1)（统计数据同化过滤器非基础模型生成或执行）、[#453 2508.13559v1](https://arxiv.org/abs/2508.13559v1)（结构材料专域 PINN）；Replacement #662 仅致谢名、#682 综述文本无差额、#482/#646/#726 的固定文本比对无采用信号。强信号 #576/#687/#719 与日期疑项有逐项处置。不是 761 篇全文、所有版本图像或外围站点的全量验收。

实际收口读回通过：§2 Anthropic 已删计数、保解压字节与快照最新日期；arXiv 已链接原榜、首批与后批实际主题/分层，明确 #687 是撤回、#719 只链接变化且不宣称全量；Hawkeye §4 已改逐样本 EM，扣长度罚项。§1 与 §5 对齐 15 项，已无证据或 Books 待核；§5 列出的 Research 历史缺片、三组日期疑项和停查源均不作为候选、入书或无遗漏证据，按具名条件重开，不要求外围泛查。§5 缩进正常。当前文件仍显示「进行中」和「未通过」，是作者等待本回执的流程标记，尚不宣称文件已完成。作者可据本签收同步 §1、§5、§6 和报告状态，不改变候选、日期或 Books。独立重跑 V3 校验通过。未动作者稿或其它共享文件。

## FINAL 实际点验

**通过。** [最终日报](../../21/README.md)已实际显示「完成」，§6 显示非作者「通过」并链接三份证据。§1 的 12 个 New、2 个机构发布、1 个重要修订与 §3 的 15 行、§4 的 15 段一致；14 标准、1 深入，15 个 Books 判断均为仅报告，无共享书稿写入。§2 仍按实际子流和主题限定，明确撤回、链接变化及来源外缺；§5 已写可执行闭合，日期疑项和历史缺片有具名重开条件，不进入候选、Books 或无遗漏主张。实际独立复跑 V3 通过。没有改日报、日期、索引或 State。
