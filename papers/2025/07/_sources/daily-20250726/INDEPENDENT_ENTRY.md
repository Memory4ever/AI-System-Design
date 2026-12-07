# 2025-07-26 Daily · 独立首批准入

复核者：Mencius（非日报作者）。

检查：2026-11-23 BJT；唯一窗口 2025-07-25 BJT（UTC `[2025-07-24 16:00, 2025-07-25 16:00)`）。

结论：**五项摘要级准入通过；SpecASR 的技术提名成立，首公开待定，不先列为确定的当窗候选。** 这只复核 [CALIBRATION](CALIBRATION.md) 的首批及具名抽样，不是当日候选全集、标准证据审阅、Books 或整日验收。

## 公告与停止范围

独立解析 `/tmp/ai-sd-20250726-cs.html` 对应的 [官方 CS 公告回放](https://web.archive.org/web/20250725120452id_/https://arxiv.org/list/cs/new)：页头 Friday, 25 July 2025；实数 413 New、55 Cross、295 Replacement，共 763 不同 ID，末号 `2507.16838`；2,315,526 字节，SHA-256 `1104fad68b03bf5a7bc0a31be974352401124922df1189b61b5d358018b76955`。结构与批次仅用于身份和点读，不把 763 条当审阅队列；作者的 20 条主题路由不是本次独核分母。按 [2025 年固定版 arXiv 规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周三 14:00 至周四 14:00 美东收件通常在周四 20:00 EDT 公告，即 07-25 08:00 BJT；目标批次无表列假日，实际公告回放才是正控，页头、回放时分与提交时分不冒充单件发布时间。

## 六项完整摘要

逐项实读回放里的完整公告摘要，并对读当前官方身份/提交记录，仅采下列精确 v1 的主张。版本履历只检查警示与区分版本，不展开修订正文；本节不重评分。

| 回放身份与精确版 | 独立准入判断与反侧 |
| --- | --- |
| New #66 [PowerTrip v1](https://arxiv.org/abs/2507.17904v1) | **通过。** 区域供电与站间同步代价改变选择：按新增站点带来的训练效率边际来动态选集合，不只是给分布式训练增加站点或分派负载。真实 Google 电力轨迹是外部约束输入，摘要的 time-to-accuracy 差额不是实际跨区训练墙钟证明；后续核通信、迁移与增加站点何时反倒不划算。具名搜索出现的 [ACM DOI 登记](https://api.crossref.org/works/10.1145/3642970.3655843) 实为 *ML Training with Cloud GPU Shortages*，不是该稿；[UMass 2026-03 具名报道](https://www.umass.edu/engineering/news/graduate-symposium-2026) 是后到报告，不是早稿。 |
| New #151 [Squeeze10-LLM v1](https://arxiv.org/abs/2507.18073v1) | **通过。** 极低位混合精度下，二值化后的激活敏感度用于选择更高精度权重，另用完整激活信息监督以遏制跨层误差；不是只换压缩比例。1.6 bit 是 80%×1 + 20%×4 的名义平均，六任务准确率是作者摘要数字，不等存储字节、硬件支持或实测加速。v2/v3 是 2026-09 提交，不能代 v1；未见可坐实的具名窗前同核心正文。 |
| New #175 [Prefix-Confidence v1](https://arxiv.org/abs/2507.18122v1) | **通过。** 将选择点从生成结束前移到短前缀的自置信排序，只延续最有希望的尝试；五个数学集、32 token 的结果提出准确率/计算量取舍，且 test-time training 未超过本法的 test-time scaling。不能写成普适阈值、真实置信校准或不会错杀；后续同总 token 预算计入所有被丢弃前缀及误淘汰。[官方 ScalR 同名同作者海报议程](https://scalr-workshop.github.io/) 是 2025-10-10，不作早稿。 |
| New #367 [TTS-VAR v1](https://arxiv.org/abs/2507.18537v1) | **通过。** 早期评价尚不能可靠排质量但已有结构信号，因此粗尺度按多样性保分支，细尺度才消费多尺度历史奖励择优，另有递减 batch；不是笼统多采样。Infinity 的 GenEval 差额只在该作者协议，后续需同搜索预算、多样性与偏好反侧。[NeurIPS 2025 同家族正式条目](https://proceedings.neurips.cc/paper_files/paper/2025/hash/416f9cb3276121c42eebb86352a4354a-Abstract-Conference.html) 以及 10-10 v2 是后到身份；代码链接本身不定首发，GitHub 仓库日期 API 正常请求返回 403 后停止。 |
| New #377 [GPTQ 与 Babai v1](https://arxiv.org/abs/2507.18553v1) | **通过。** 线性层按从后到前的坐标次序将 GPTQ 与由输入 Hessian 定义的格上最近平面对应；无 clipping 是承接误差上界的条件，不应把该条件混成已证明任意实现次序等价。后续核排列、度量与实现适用条件，不从理论界推出整模误差/质量。当前摘要新增避免截断的量化方案与 GPU kernels，**不属于窗口 v1 摘要**；ICLR 2026 正式发表和 v2–v4 均不回填。 |
| Cross #446 [SpecASR v1](https://arxiv.org/abs/2507.18181v1) | **技术门槛过，日期门暂缓。** 语音条件下的跨模型后缀重新一致使固定草稿长度不一定合适；动态长度、已有草稿复用、两遍稀疏草稿树是三件事。摘要中的对比只用于提名，不能直接写采样等价、WER 无退步或线上时延，保留验收对象分责。Cross 本身不证明首发；以下是定点日期检查。 |

## SpecASR 首公开线索

- **本窗 arXiv v1 已定。** #446 主类 eess.AS、交叉 cs.SD，回放已给 v1 指针；官方 v1 提交 `2025-07-24 08:27:53 UTC`，按上述规则最早常规公开界是 `07-25 00:00Z`。[DataCite 精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2507.18181) 的登记方 `arxiv.content`、`findable`、`registered=2025-07-25T01:34:44.000Z`，给出同一 BJT 日的最晚界，而非实际公告时分。07-28 是 arXiv v2 的提交日；北大另一个 arXiv 收录记录的 07-28 不推翻 v1。不能把 Cross 或 v2 再计成新家族。
- **更早会议身份确立，正文公开仍未定。** [DAC 62 官方议程](https://www.dac.com/Portals/0/62DAC/Program/62DACProgram.pdf?ver=M_DMJU3AU3OMZhX6dDjwsQ%3D%3D) 06-24 条目题名与六名作者全同；[北大会议论文登记](https://ir.pku.edu.cn/handle/20.500.11897/771507) 给同机制摘要及会议 DOI，无附属文件。[Crossref 的 IEEE 登记](https://api.crossref.org/works/10.1109/DAC63849.2025.11132579) 给 06-22 `published-print`，恰等会期首日；`published-online` 无值，`created` 为 09-15，后者也不是正文首公开。出版方正文入口本端不可达，未绕行；议程、印刷标称日期、登记日期不能单独证明对公众开放了同核心正文。**重开条件：** 出版方/会方有日期的正文上线或公开分发记录，或具名作者当时公开的同核心稿件。能证窗前正文则将 07-25 arXiv 作为同家族后到事件；能解决 DAC 疑点再决定本窗首次归属。不先移到 06-22、06-24 或 07-28。

## 代表性排除与观察留项

抽检 3 个代表性排除（一般系统组合、领域应用、安全范围各一），另核 1 个 benchmark 观察项。#114、#83 和 #169 均实读完整公告摘要；#140 只看官方题名、身份与主旨，不取攻法或复现材料。

- **#114 [Cloud Native System v1](https://arxiv.org/abs/2507.18007v1)：维持排除。** 摘要提到 Kubernetes 自动扩缩的实测，但没有不同控制条件、状态机制或能够改变部署取舍的对照；不因题名排除整个云原生主题。具名新控制或对照可重开。
- **#83 [VERIRAG v1](https://arxiv.org/abs/2507.17948v1)：目前不入选。** 摘要实际有证据严谨度清单、质量与多样性汇总、动态接受阈值，不是“仅套 RAG”。但四组结果均在医疗/科学主张审查，摘要未隔离这些构件相对普通证据质量过滤的独立差额；不把项目语义相关或 F1 增益外推为通用 RAG 验证机制。若出现拆出质量与相关性的可比、非领域依赖对照，只重开此命题。
- **#140 [RECALLED v1 的公告定位](https://web.archive.org/web/20250725120452id_/https://arxiv.org/list/cs/new#item140)：非操作性排除。** 标题指向资源消耗攻击构造；本次不打开攻击原件、示例或复现，不由此称已证实任何防御有效。独立非操作防御材料不是本次抽样。
- **#169 [T2VWorldBench v1](https://arxiv.org/abs/2507.18107v1)：保观察，不提前入选或关闭。** 1,200 prompts 与人评/VLM 双读出是协议线索，不足以判定是否把画面合理、提示遵循与世界知识/物理关系真正分测；所需最小补证是受控分项判准及人/VLM 分歧归因，不需整榜或全文。本次未展开。

未查其余主题、全量排除、Replacement、机构日频或后续证据；未请求混元、未用 Catchup、未扩用其他日期日报、未改作者提案或锁定日期。

## 增补准入 · Qwen3-235B-A22B-Thinking-2507

Mencius（非日报作者），仅本日具名新增候选。**通过，建议 Design Delta 2 + System Reach 2 + Durability 1 = 5（标准），不取 6。** [Qwen3 repo News](https://github.com/QwenLM/Qwen3#news) 将 Thinking 记为 `2025.07.25`；[固定卡 4cd68849](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/blob/4cd68849b2a0fadb84866c703b133aa8c8636130/README.md) 对应 [官方提交记录](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/commit/4cd68849b2a0fadb84866c703b133aa8c8636130) `2025-07-25T09:41:23Z`（17:41:23 BJT）；这是卡片提交，非对外开放的精确时分。Instruct 是 repo News 07-21 的权重发布；[Model Studio 中国内地服务公告](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models) 的 07-22 Instruct 属服务时间线（该页国际范围另列），两者只作窗前对照，不计进本次 Thinking 新增。

| 对照 | 实读原证与改变量 |
| --- | --- |
| 旧 hybrid [固定卡 c30ce1aa](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/c30ce1aa8a0ff9cebf95e95b4b8fd90826043fd0/README.md) | 同一模型用 `enable_thinking` 作硬开关；启用时另支持 `/think` / `/no_think` 逐轮软切。[固定模板](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/c30ce1aa8a0ff9cebf95e95b4b8fd90826043fd0/tokenizer_config.json) 在生成前缀中仅对显式 false 放空的成对标签，默认不预置开标签。其 Quickstart 已按最后一个 `</think>`（151668）分段，默认输出建议 32,768、难题 38,912；区分预算与解析并非 07-25 首创。 |
| 07-21/22 [Instruct 固定卡 56e16a6](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/56e16a623ffb2855ca901a65166a9170e99df127/README.md) | 已是独立的 non-thinking-only 模型，不需 `enable_thinking=False`；[固定模板](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/56e16a623ffb2855ca901a65166a9170e99df127/tokenizer_config.json) 的生成前缀只有 assistant 头。原卡对多数请求建议 16,384 输出 token，并已标原生 262,144 上下文。固定模式和模型身份绑定、262K 原生上下文都不是本次才出现。 |
| 07-25 Thinking | 卡仅支持 thinking；[同提交固定模板](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/blob/4cd68849b2a0fadb84866c703b133aa8c8636130/tokenizer_config.json) 在 assistant 头后直接预置 `<think>`，不在该分支消费 `enable_thinking`，因此生成后缀无开标签不表示没思考。Quickstart 仍按最后一个闭标签分段；找不到时示例把全部后缀落到内容字段，这只是 fallback，不证明已得到最终答案。32,768 / 81,920 是原卡对多数请求 / 高难 benchmark 的**输出建议**，与原生 262,144 的上下文分开，不是强制 API 默认值、容量实测或 SLO。 |

**评分归因。** 本次新增的是在已存在的 Instruct 旁补齐同规模、固定模式的 Thinking 部署选项，不能再把两支当原 checkpoint 上的请求开关（2）；模型路由须绑定 checkpoint、对应模板、输出预算与解析边界，跨 serving 和客户端消费接口（2）。三个固定树的首个同名权重分片 LFS OID 实查不同，只证不是同一分片的别名，未下载权重或推断训练差异。耐久性只给 1：已有的 hybrid 解码、分段解析和 Instruct 专用化不重复算；本次证明的是这个家族的第二个专用分支与具体模板变更，非首次提出长期通用拆分规则，也未证明拆分优于 hybrid。路由器策略、缓存/连续性、截断处理、成本及实际部署效果须另验；未运行模型，也不采营销分数、训练配方、后续 1M 支持或生产部署推断。未改候选日期、日报、Books 或其他日期记录。

## 首批五篇 · §4 独立证据与 Books 判断

Mencius（非日报作者）。只核 2025-07-26 Daily、07-25 BJT。读回实际 §3/§4，对照以下 exact v1 的必要节、表和反侧。Qwen 复用上节，不重复。五篇的主张均可保留在下列窄口径；两项需回改实际 §4 才能签无保留通过。Books 判断是给作者的取舍，不是改书、最终 PRE/POST 或 DAY 签字。

| 本日原件 | 实际 §4 的证据结论 | 实际 owner 与处置建议 |
| --- | --- | --- |
| New #66 [PowerTrip v1](https://arxiv.org/html/2507.17904v1) | **待修证据指针，数字成立。** §§3.2–3.3 同步轮受慢站影响，算法按供电/通信启发式排站点，并重估多站的边际训练效率。§5.1 是 40 张本地 GTX 1080 Ti 模拟 100 站；Fig. 8 是均匀供电下的静态最优点，不是主动态对照。0.65h 对 1.33h 是 §5.3 **Fig. 9** 的均匀供电组，集中式可用电 25%；集中式 50% 时相近。Google 生产供电轨迹作为约束输入的对照见 **Fig. 12**，仍是仿真，不是生产训练。建议把实际 §4 的 Figs. 6–8 引用补到 9、12；不把两组拼成一个倍率。 | 仅报告。Ch63 `PLATFORM-GPU-SCHEDULER` 对应供电可行集；Ch36 `TRAIN-DISTRIBUTED-TRAINING` 对应参与及同步语义。不从作者的联邦仿真改写一般的选址或训练策略。 |
| New #151 [Squeeze10-LLM v1](https://arxiv.org/html/2507.18073v1) | **通过。** §§4.1–4.3 先经 4-bit 中间态；PBAR 把单元素试二值化造成的输出 range 差和 Hessian 敏感度结合。FIAS 保留原模型的激活作为敏感度计算输入，不是把重构目标改成干净输出，也不是在线补偿。§5.6/Table 5 在该配方中 WinoGrande 64.56% 对换传播激活 62.19%；换 PBAR 为 64.33%，两者都换为 61.25%。正文声称 PPL 变化但表只列准确率，不能补造配对；名义 1.6 bit 和量化用 A800 不支撑文件体积、原生格式或服务时延。 | Ch49 `INFER-TENSORRT-LLM`。**仅报告，不值得新段。** 实读[校准人口与重构目标](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)：已有原高精度 `X` 与实际传播 `X̃` 对重构对象的不同作用；同章也已有固定参考输出用于离线位宽分配。FIAS 真正新增的是用原始激活为**单权重例外**提供排序，不是这些机制的逐字复现。只凭这一任务消融、未闭的 PPL 表和缺实际格式成本，不把方向写成通用新段。重开条件是在相同位掩码预算、尺度和校准人口上报告掩码差异、独立泛化及制备/执行成本。 |
| New #175 [Prefix-Confidence v1](https://arxiv.org/html/2507.18122v1) | **通过。** §3/Figs. 2–5 固定 Qwen2.5-Math-1.5B-Instruct；32-token 前缀比较 8/16/32 个候选，投票比较 2/4/8 条完整答案，BoN 为 8 条。五个数学集，GSM8K 只取首 500 题，十种子 SEM，RTX 4090 计平均题/答时延。是在不同候选数下看质量与计算取舍，不是等采样数或硬匹配服务预算；所有丢弃前缀也计费。Fig. 2 的 self-confidence 相对 self-certainty 有 GSM8K 例外，测试时训练通常不如直接选择；两种代理都不是完成正确率的校准证明。 | 已有覆盖。Ch20 `MODEL-SAMPLING` [前缀早筛](../../../../../books/part-02-model/20-sampling.md#提前评价前缀决定哪些路径值得完成)已讨论不同评分信号、错杀、最终验收与总预算。用作该基座上的窄对照，不必另写一套流程。 |
| New #367 [TTS-VAR v1](https://arxiv.org/html/2507.18537v1) | **待修“只在 6、9 重采样”的主语。** §4.2 早段本身也做**多样性重采样**：DINOv2 特征聚类后选中心附近样本保路径，而 6、9 仅是 §4.3/§5.3 的 **VALUE 重采样**尺度。Fig. 5(a) 尺度 3 的 VALUE 可低于 BoN；5(b) 检查各尺度代理 top-1 是否与第 12 尺度最佳身份相同，不是绝对分数校准、真实画质或在线触发。Table 3 在 N=4 从 `[6,9]` 改 `[6,8,10]` 时 GenEval 0.7276→0.7247 而 ImageReward 1.3534→1.3592；Table 4 的 VALUE/MAX 也有指标交叉。Table 1 在 Infinity-2B、N=8 的 GenEval 0.7530 对 0.7364 成立，同 N 不等生成、解码、编码、打分或壁钟等预算。 | Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` [尺度提交](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)。**建议窄整合。** 相邻正文已解释粗状态如何成为后续条件，并有同尺度低置信 token 修补；本稿改变的是何时有证据把**多个完整候选路径的预算**从保覆盖转为按代理收缩。可取验收判据：针对尺度及目标任务，先检查中间排序同终局的命中/误淘汰和净成本，再考虑早筛。它是从局部反例导出的可验选择，不是论文实现了自适应门槛；无资格时保覆盖、固定宽度或完整 BoN。不移植 6/9、聚类距离、具体代理权重或普适速度结论。 |
| New #377 [GPTQ 与 Babai v1](https://arxiv.org/html/2507.18553v1) | **通过，建议显式写清等价的两路。** §§3.1、4.1–4.4：满列秩 `X`、每输出列内各坐标的 scale 静态给定；置换后须将 scale 一起重排。在从最后到第一维的坐标顺序中，是同整数网格上的最近平面近似；有限网格下对应的是**同样截断**的 Babai 版本，无 clipping 才承接 §4.4 的误差界，不等最优 CVP、整模型质量或 INT4 误差保证。当前 §4 没有借用后来版本的新方案或 kernel。 | 已有覆盖。Ch49 `INFER-TENSORRT-LLM` 同节实际已有格解释、固定尺度/顺序、clipping 和目标层级边界；该处链接的是另一家族 `2508.01077v1`，只是知识覆盖证据，不用它替代本日 v1 或改首公开归属。 |

## 后批十项 · 独立准入与代表排除

逐项对 `SOURCES_AND_TAIL.md` 和 07-25 BJT 的历史 CS New 固定榜核完整题摘；#169 另核必要评价协议，#207 公告摘要截断，另核 exact v1 原件。九项可进入对应证据档，#327 技术达到准入但首公开身份留未决；不预签任何一项尾批的正式证据或 Books。公告日期与提交日分开。外部只核具名日期/同家族，不做机构扫源。

| 公告与原件 | 独立结论、窄命题与下一档须核反侧 |
| --- | --- |
| #12 [PolyServe](https://arxiv.org/abs/2507.17769v1) | **入，2+2+2=6。** 用多种 token latency SLO 而非 LS/BE 二分定义池；按负载和资格路由，自己的池饱和后才允许宽约束借严格池。核相同到达分布和 SLO 达标吞吐，区分全吞吐、宽池借用收益与严格请求尾部风险。 |
| #42 [DG-PRM](https://arxiv.org/abs/2507.17849v1) | **入，2+2+2=6。** 为每步从树中选择多维奖励准则，再以支配关系构造偏好对，取代固定准则下的标量决策；不能把互不支配排成全序。须核得分者/标注人群、偏好对覆盖和留出任务。日期：[ACL Anthology 同家族](https://aclanthology.org/2025.acl-long.212/)只标 July，[同名海报](https://underline.underline.io/lecture/122866-dynamic-and-generalizable-process-reward-modeling)是 07-29；07-23 是 arXiv 提交口径。具名 ACL Anthology XML 提交历史 API 返回 403 后止；目前可证的是本窗公告，未取得窗前同核心发布记录，不用会议月或海报日反推全文首公开。 |
| #113 [CoCoServe](https://arxiv.org/abs/2507.18006v1) | **入，3+2+2=7。** 用模块复制/迁移替代整模型副本弹性这个设计变化成立。深入档须核不同阶段与并行配置、在途 KV/请求身份和映射、迁移权重与同步代价、与整模型和不迁移对照的吞吐及代价边界。 |
| #225 [ARG-Designer](https://arxiv.org/abs/2507.18224v1) | **入，2+1+2=5。** 任务条件改变 Agent 数、角色和有向连接，不是仅调固定拓扑外的 prompt。角色/连接不授工具或外部执行权限；标准档须把图生成和执行费用合计，与等预算固定图对照。 |
| #327 [Sandwich](https://arxiv.org/abs/2507.18454v1) | **技术入围 3+2+2=7，归属未决。** 同机 CPU LLM 让 Prefill/Decode 使用不同编译/NUMA 执行计划，不是把两个阶段分到不同请求池。深入档应验绑定 CPU 指令集、线程/权重布局、计划切换与数据移动，不能搬聚合倍率。#327 是确切本窗 New；05-19 是 v1 提交。[作者当前页](https://juntaozhao.com/publication/zhao-2026-sandwich/)显示 2025-01-01、同时标 DAC 2026，PDF 指向同一 arXiv，摘要近于[后到 DAC 条目](https://63dac.conference-program.com/presentation/?id=RESEARCH235&sess=sess109)。页上日期是具名反证线索，但不是证明一月可读到同核心材料的历史快照；也不能假定它必是模板占位。没有独立时点前不签首公开、不改候选日期。 |
| #391 [WINO](https://arxiv.org/abs/2507.18578v1) | **入，2+2+2=6。** 双向 masked diffusion 以同一去噪模型提议和检查，可重开不可信位置；与 AR 的 target exact-verification 不同。核重开范围、扩散调用/批处理、质量变化和实测预算；步数不代 TTFT 或端到端。 |
| #406 [RLCF](https://arxiv.org/abs/2507.18624v1) | **入，2+2+2=6。** 将单条指令拆成检查项、用专项验证器或模型裁判构造训练反馈，区别全局固定奖励模板。验证器分工不等外部独立；核条目交叠、误判、留出任务和完整评分成本，不以训练奖励升高认证最终行为。 |
| #169 [T2VWorldBench](https://arxiv.org/html/2507.18107v1) | **入，2+1+2=5，只作评价证据。** §3.3 自动评分给原提示和参考解释，每组 9 个连续帧取最弱组分，分别给质量/真实度/相关性/一致性，人评也按四轴。Table 2 的分类结果同均分（Wan2.1 与 LTX 均 0.68，但 Physics 0.70/0.65、Causality 0.62/0.65）说明不能只看总均分。§4.3/Table 3 的 0.617–0.758 是**两名人工**打分的逐轴 Pearson，不是人和 VLM 一致性。只准入“参考条件与窗口聚合让不同类别的失败可定位”；四轴可重叠，窗口/片长和参考解释会影响读数，不验受控物理因果，也不补造人机分歧率。 |
| #11 [QuaRC](https://arxiv.org/abs/2507.17768v1) | **入，2+1+2=5。** 以量化敏感信号选 coreset，再用浮点参考做逐层纠正；选择训练人口与纠正目标不同。核同子集大小下分别开关两项、训练开销和支持的 CNN/位宽，不外推 LLM、edge runtime 或生产 QAT。 |
| #207 [TN-AutoRCA](https://arxiv.org/html/2507.18190v1) | **入，2+1+2=5，仅受控诊断评估。** §§3.3、4.1、4.3 补足剪短摘要：聚合一批失败召回/误报模式来评估一次诊断逻辑修订，而非逐例修补。实验明确在完整 530 个专家确认的历史场景上做五轮，同一 benchmark 既提供反馈又用于接受修订；未见留出证明，不能把自适应 F1 与固定基线差额称为泛化或同预算机制收益。不取网络操作或复现。 |

**代表排除与停止。** #135 [2507.18046v1](https://arxiv.org/abs/2507.18046v1) 多场景剪辑和后训练确改变样本/切换评价，题摘未给可分离的状态承接或停止机制；不因“多场景”准入。#142 [2507.18059v1](https://arxiv.org/abs/2507.18059v1) 的联合探索/分散执行有 CTDE 理论主张，具体证词仍在常规协作 MARL，未给足与基础模型 Agent 训练接口相关的新决策，不扩读。#114 复用上文既有 Kubernetes/动态资源组合的否证。#1 [2507.17753v1](https://arxiv.org/abs/2507.17753v1) 比较双 Agent 的交流模式，但没核同调用/同 token、足够强的单角色基线和可归因分母；保作者的待证身份，不当普通排除。#45、#387 仅用题名确认超出项目范围，未取生物实验或操作内容。只复这批和指定代表，不扩大到其余标题、其他日、停查来源或 Catchup。

## 两处实际 §4 · 定点复验

Mencius（非日报作者），只复两处，不重审首批或其它日期。

- **PowerTrip：通过。** 读回实际 [日报 §4](../../26/README.md#powertrip)；[v1 §5.3/Figs. 9、12](https://arxiv.org/html/2507.17904v1#S5.SS3) 中，Fig. 9 的 0.65h 对 1.33h 对的是 EMNIST 实验设定下的仿真站点、均匀随机供电、集中式 25% 可用电；集中式 50% 时接近。Fig. 12 是另用 Google 电力轨迹约束的仿真，当前已分开并保住非实集群口径。旧证据指针问题关闭。
- **TTS-VAR：通过。** 读回实际 [日报 §4](../../26/README.md#tts-var)；[v1 §4.2](https://arxiv.org/html/2507.18537v1#S4.SS2) 早尺度 DINOv2 聚类属于多样性重采样，[§5.3](https://arxiv.org/html/2507.18537v1#S5.SS3) 的 6、9 只限定最终方案的 VALUE 重采样。Table 3 同 N=4 改日程后 GenEval 降、ImageReward 升的引文也对。旧重采样主语问题关闭。

## TTS-VAR · 独立 PRE

Mencius（非日报作者）。**通过，只限 [TTS_VAR_PRE.md](TTS_VAR_PRE.md) 当前唯一逐字拟文及指定位置。** 拟文单段去掉 Markdown 引用前缀和终止换行，UTF-8 SHA-256：`86bd7cdd9a176cd4ac2ae62fe61962ab48d6aa8e660145ace89e313598f73858`。

- **证据及反侧。** 对照 [exact v1 §§4.1–4.3](https://arxiv.org/html/2507.18537v1#S4)、[§5.3 Fig. 5/Tables 3–4](https://arxiv.org/html/2507.18537v1#S5.SS3)：早段的结构覆盖是受限设置里的保留选择；Fig. 5(a) 的早尺度 VALUE 可降到 BoN 以下；5(b) 只测中间最佳同最终最佳的身份，不证明质量分已校准。Table 3 的 GenEval/ImageReward 反向足以支持不照搬尺度与代理。拟文提出对目标任务独立验命中、错淘汰、覆盖和净费，这是采用资格，不暗示作者实现在线阈值。净费包括粗层结构特征/比较、评分、每条被丢弃路径及解码；保固定宽度/延后选择，不由低分支数推出无损或墙钟。
- **唯一 owner 与实际邻接。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 尺度提交](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)，紧接 `SF-2025-ARXIV-2509-22636` 正文绑定后，且在“尺度顺序进入视频后”之前。前项是已有条件图与同一候选内的 token 修补，本项是跨候选路径的后续算力分配，后项才是视频时间条件；不是替换前项或将相同判据推广到视频。原有公式、图和两侧正文应保持。

本回执只签当前两处日报修正与本拟文 PRE，不写日报、拟文、Books、State，不签 POST 或 DAY。实际写入由作者执行后再按新段和两侧正文复验。

## TTS-VAR · 独立 POST

Mencius（非日报作者），**实际 POST 通过**。读回 [Ch24 尺度提交](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)：当前 L195 实际正文逐字等于 PRE 的唯一引用段，去引用符与终止换行后的 SHA-256 是 `86bd7cdd9a176cd4ac2ae62fe61962ab48d6aa8e660145ace89e313598f73858`。L197 的 `<!-- source-family:SF-2025-ARXIV-2507-18537 -->` 在全章唯一，紧跟该正文。

实际前段及其 `SF-2025-ARXIV-2509-22636` marker（L191/193）仍说明条件图和同一尺度内的 token 修补；新段只改变多条候选路径的后续预算，保留实验证据反侧、资格与退路。实际后段（L199）仍从尺度顺序转向视频的时间条件，不借图像的筛选证据批准视频性能、分布保持或在线门槛。前后角色及链接均吻合 PRE。只签这一处已写正文，不同步日报状态、不签 DAY 或全章。

## 尾批 Evidence / Books 01 · 四项

Mencius（非日报作者）。仅 07-25 BJT 已有本日正文的尾批，复用上文准入与日期。处置意见不等 Books 拟文 PRE / 写后 POST。

| 原件 | 实际 §4 独核及收窄点 | 唯一 Books owner / 处置建议 |
| --- | --- | --- |
| #12 [PolyServe v1](https://arxiv.org/html/2507.17769v1) | **通过，建议补 DSLO 与分母。** §§4.2–4.7：在同档挑预测合格的高负载实例，松档自身饱和后才可借严格档；与 eager 的对照理由是后者可能反向逼紧档扩容，借用中的请求也可挡住缩容而需 drain / pending。看累积期限（前几轮可追赶）而非逐个 ITL 上限；扩进已装同模型池的“即时”是仿真假设。§§5.1–5.3：实采 H200/vLLM/Llama3.1-8B kernel profile，后续在 1ms 仿真、20 实例、Poisson、每集 300k，TPOT 20/30/50/100ms 是人为赋档且先过滤对空闲服务器不可行的请求。90% DSLO 的 1.23×/1.18× 是 P/D、共置各自对最佳基线的整套策略差额；互比 P/D 为 −7.4% 至 +15.9%。不是借池单独消融、真实尾部或生产扩容保证。 | Ch56 `INFER-SCHEDULING` **建议窄整合**。实际“P/D 两池边界可以暂借容量”已有跨阶段受控借用，“从静态优先级到可消费的 SLO 预算”已有期限口径；本项只补**同模型不同期限档**的单向借池和按档排空：先验本档饱和、接收侧有资格且严格档不被挤占，退回分池与保守准入。不要借 P/D 段的原子租约来填论文，或将整套倍率归给借池。 |
| #42 [DG-PRM v1](https://arxiv.org/html/2507.17849v1) | **通过，修 Table 2 节指针。** §3.3 逐维非劣且至少一维更好才支配；§4.2 用当前步骤和有限前序上下文，从树中选父/子准则并评分；§4.3 Eqs. 16–20 只从非支配正项与**它实际支配**的负项制成 step-DPO 对，不强行比较互有胜负的步骤。Table 2 的消融说明在 **§5.4**，同配对数量的“最高分与其他随机配”对照，ARC-c 90.63→94.65、ChemistryQA 85.71→87.50；两项具名跨域迁移来自 **§5.3/Fig. 5**，不能将两种实验拼成跨域消融。§5.4/Fig. 7 的树构建另有 judge、验证、摘要 token；动态维度、评分可比性和标签资格不等真值。 | Ch31 `TRAIN-RLHF` **建议窄整合**。“Preference Admission 不必强迫所有样本进入 Reward Model”已区分不可比较与平局；“Process Reward 必须携带有限证据强度”已有过程 proxy。只补**同一前缀的候选步骤用共同可比较准则形成偏好，互有胜负保分项、不造标签**，而不是泛讲 Pareto 或改 RL 损失。共同坐标是采用前提，不把 Eq. 14 补成跨样本已对齐协议；原标签、分项和终局独立验收保留。 |
| #113 [CoCoServe v1](https://arxiv.org/html/2507.18006v1) | **机制成立，Table 1 有具体证词冲突须写出。** §§3.1–3.2：pre/post hook 搬输入与返回结果，复制保持旧模块，迁移另去旧副本，整层是否随迁 KV 可选。Fig. 6 固定 LLaMA-13B/4×A100，(a,b) 固定并行度 2 改复制层数、(c,d) 改并行度；未改串行对照两者都无，不归成迁移净效。§3.3 Table 1 引句说排除 normalization/embedding/activation，接着 605 MB 的整层解释却称包括 normalization/activation；只用作 256/batch1/BF16 粒度提示，**不能统一列为排除或当实际迁移字节**。§§4、6.5/Table 2 分别有复制/迁移及 replica 协调费（40 层 0.8938/0.8138s、24,819MB；另报 39.1ms 协调），并非逐请求暂停、峰值双驻留或完整回滚协议。可留改变资源粒度、执行边界和成本，不外推跨卡原子切换或 KV 权属无损。 | Ch56 `INFER-SCHEDULING` **建议修正后窄整合**。“重调度触发与计划算法”已有触发、求解、迁移和提交分责，MoE 运行时形态一节已有局部专家与状态版本；此处只补**在普通层/投影上用复制吸收计算或迁移缓解碎片，且权重和在途 KV 不一定同迁**。Ch54 `INFER-GPU-MEMORY` 继续管物理驻留、流量和容量估算，不复制章节；未验式不能充当提交协议。 |
| #225 [ARG-Designer v1](https://arxiv.org/html/2507.18224v1) | **通过，保两个表的计量边界。** 方法的图生成以任务与已生成图为条件逐个出角色节点及边、到停止才定规模，执行不是授权；Table 2 GSM8K 1319 题，Table 3 94.37% 对 G-Designer 93.80%；Fig. 3 的约 410 万是该测试的 prompt token。Table 4 无任务 embedding 为 93.12%，无效率微调反而 94.68%、Fig. 3 约 625 万 tokens；效率阶段减少预算但并非该题集准确率全正。HumanEval 的本法 Table 3/4 分别 90.91/91.74，报告不抽混合值。未配平训练、全执行和时延，不取攻击实验或操作。 | Ch82 `AGENT-MULTI-AGENT` **仅报告**。实际“Multi-Agent 优化必须把拓扑提案与结果责任分开”已区分角色/图提议与执行/评价，“Equal-budget Pareto Admission”已要求计完整预算。有限自回归图是不同生成器但未闭合等总费或运行契约，保实证不另写新段。 |

## 尾批 Evidence / Books 02 · 三项

| 原件 | 实际 §4 独核及收窄点 | 唯一 Books owner / 处置建议 |
| --- | --- | --- |
| #391 [WINO v1](https://arxiv.org/html/2507.18578v1) | **通过，补 §5（非仅 §§3–4）和匹配反侧。** §4.2/Fig. 2 是同一去噪前向上的真块提议与同位置 shadow 检查；复核先前已揭示的当前块位置，低支持可回 mask，已结束的左侧块不随之撤回；同 forward 并非零计算，也不等 exact AR verifier。§5.1/Tables 1/3：zero-shot LLaDA-8B-Instruct、256 生成位、128 块，GSM8K 73.24→75.82、256→41.93 步、17.76→100.53 TPS，表比 5.66× 是 TPS 不是步数比或 TTFT；该计时的并发/硬件口径不补造。§5.3/Table 5 的 only draft（提议阈值 .6，无验证）70.28、130.89 TPS，说明验证可用速度换质量；Fig. 4 的 shadow 驻留、掩码及循环成本不能省。 | Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` **已有覆盖**。实际“可修订也不等于值得反复修订”及其 WINO 重评价段已载 shadow 近似 leave-one-out、须匹配强 adaptive unmask baseline、重掩恢复原值和全部费用等反侧；另有内态撤回≠对外提交。旧文原表作为日报对照，不另开段或覆盖同日已验的 TTS-VAR。 |
| #406 [RLCF v1](https://arxiv.org/html/2507.18624v1) | **通过，建议具体化程序与 LM 的合成。** §3 两条回答离线采样；Qwen2.5-72B-Instruct 每项 25 个判分取均值，程序有可判结果时将 0/100 与 LM 分平均，**不是**程序替换 LM。以最大单项差留 40% pairs，再用各项加权总分定 chosen/rejected，Qwen2.5-7B / Instruct 做 DPO 而非 PPO。§5/Table 3 Instruct FollowBench HSR 71.4→75.3；Table 4 长度控制 AlpacaEval RLCF 37.1 < Skywork 41.5，不能单向排序；Appendix A 按单项或总分筛的近似结果不能把收益归给硬挖样。§5.5/Fig. 4 的 8×H100 判分 25→5 次 92h→40h，部分 FollowBench 内容/情境约束明显退；只计判分所用子集，不报全生命周期。 | Ch34 `TRAIN-DPO` **已有覆盖**。实际以 essential/additional criteria 作 pair 准入的段落已经分出逐项测量、配对资格、总分/排序和独立回归；Ch31 已有逐题 checklist 的 producer 与 verifier。此项具体 40%/均分和程序-模型混合给报告用，不是新训练目标或足以改上述边界的独立效力；不按标题推广到安全或任意奖励。 |
| #11 [QuaRC v1](https://arxiv.org/html/2507.17768v1) | **通过，保重选的全人口费用与表文差。** §III/Alg. 1 按周期在全池为候选打分，RES 是量化/浮点的相对熵差异信号，和训练统计等共同决定子集，不等只读 1%；入选后做 QAT，以若干中间层对浮点参考做 CLC，并保终局 KD。§V-C/Table V：CIFAR-100/MobileNetV2、2w32a、1% 时 Random 40.57→49.32、ACS 46.84→55.25，比较的是各自开纠正，不把增量都归选样。§V-C 的 20% 效率文字称 67.18，但 Table VI 的 20%/30% 行是 65.86/67.18；不组合准确率/时长。参考模型、全池打分与校正训练另计，不把训练数据比例当节能或 LLM runtime。 | Ch49 `INFER-TENSORRT-LLM` **仅报告**。“校准人口与重构目标不能互相代替”实际已说明选样、目标和最终 artifact 各验；这里的两路对照是小视觉模型 QAT 新实证，不改既有 LLM 校准或物理执行约定。 |

## 尾批 Evidence / Books 03 · 两项

| 原件 | 实际 §4 独核及收窄点 | 唯一 Books owner / 处置建议 |
| --- | --- | --- |
| #169 [T2VWorldBench v1](https://arxiv.org/html/2507.18107v1) | **通过。** §3.2 确认人工撰写参考解释；§3.3 用 LLaVA1.6-34B 读 9 个连续帧的窗口，对各评价轴取最低窗分，另有两位人评；是给定解释的判分，不是独立世界真值。Table 2 的 Physics/Causality 等是 **6 个 prompt 内容类别**，非质量/真实度/相关性/一致性这 **4 个评分轴**。Wan2.1 与 LTX 均分 .68，Physics .70/.65，Causality .62/.65，只证同均分掩盖分项；Table 3 的 .617–.758 是两人工 raters 对四轴的 Pearson，不做人机校准。§3.3 人机混合叙述首句漏第 4 轴而末式列四项，不替原文补精确融合细节；片长/帧率、窗口最小值与参考偏置会改变读数，不从视觉一致推识别真实物理因果。 | Ch66 `PLATFORM-EVALUATION-SYSTEM` **仅报告**。实际“Rubric Formation、Criterion Execution 与 Ranking 必须分层”和“平均值、切片与不确定性”已有参照、判准、聚合、决策及切片分责；该视频有限协议无独立校准或受控物理真值，不改 Ch25 的规划验收。 |
| #207 [TN-AutoRCA v1](https://arxiv.org/html/2507.18190v1) | **通过，仅受控诊断评价。** 定点取 §§3.3–3.4、4.1/4.3 的反馈粒度和指标人口：按漏诊/误报聚合成批案例，再用 benchmark 回归选择修订；root-cause 命中须和 benchmark 标签完全匹配，最终宏 F1 对 530 个案例平均（29 简单/501 困难）。五轮从同一起点，同一已用来找失败的 530 个历史场景也用于接受、拒绝修改。Fig. 5 的零可表示无效/退步拒绝，不是新的实际诊断得分；0.9179 是反复使用该集的最佳结果，与一次直接回答的比较没匹配迭代预算。无未见故障/网络的留出，不能当有现场可执行诊断或故障处置能力。未读操作材料、未运行程序。 | Ch80 `AGENT-REFLECTION` **仅报告**。实际“隔离评审上下文，也保留最终验收”和“从修改当前答案到修改参数与程序”已经区分可用反馈与跨任务发布/回归。这里的同集反馈说明需留出独立案例，不改变前者，也不向平台章节移植操作流程。 |

尾批九项已分批完成上述窄 Evidence 与 Books 处置建议；#327 Sandwich 归属未决，未纳本九项、不重开。未签候选列表/来源覆盖或 DAY；只有 TTS-VAR 是本轮实际写后复核，其余拟整合须另作逐字 PRE。未接触 07-29、混元或 Catchup；只改本日独立回执。

## 尾批三段 · 独立 PRE

Mencius（非日报作者）。单独重载 07-26（07-25 BJT）的规则、停点和 [TAIL_BOOKS_PRE.md](TAIL_BOOKS_PRE.md)，逐段对实际 Ch56/Ch31 邻接及三篇 exact v1 的必要段。三项的窄采用方向成立，**当前逐字稿均需下述定点收窄，未签通过，不可当书稿或 POST**。下述指纹只绑定实际审到的拟文，UTF-8、去 Markdown 引用前缀及结尾换行。

### PolyServe · Ch56：必要收窄

版本指纹 `919d011a1f1cd4b99ae87b171765892719deaa70957ef0cf1038b823b859e103`。位置可保：[Ch56 SLO 预算](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算) 的 `SF-2025-ARXIV-2504-20828` 双池完整段与 marker 后，MoE 降级段前。前段只挪**尚未开始 Prefill**的排队位置，新段是同模型的不同服务期限档，后段才改变计算内容；不跨 owner。

- [v1 §2.3、§§4.3–4.6](https://arxiv.org/html/2507.17769v1#S4.SS4) 的累计进度口径是从请求到达计，第一个 token 守 TTFT，之后依 TPOT 增量规定各 token 的绝对生成期限。拟文“累计生成期限”须加一句说明**不等于每对相邻 token 的生成间隔均有同一个硬上限**，更不签客户端交付节奏。
- “反向却未必能守住期限”改成该策略本身**只允许松档在本档饱和且严格档仍有合格余量时借严格档，不做反向借用**。严格档的达标率、等候和未接纳应单列；这是判定资格，不能从 profile 许诺硬隔离。“过早借用会迫使”改为“可能迫使严格档提前扩容”，原文是条件性 eager/lazy 讨论，并非总发生或已隔离测得独立倍率。保在途借入占用延后释放，保固定档/保守拒绝。

### DG-PRM · Ch31：必要收窄

版本指纹 `2b87dc13092ba8af0d7d30834bab0ad0d4d929d6cf923d4565aa793f840d4bc0`。位置可保：[Ch31 Process Reward](../../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) 的 1/2 对 50/100 同均值例之后、DreamPRM 段之前。在这里对照的是同一量测的证据强弱与不同维度的可比性；不与已在 preference admission 解释的“不比较不是平手”另起平行论证。

- [v1 §4.2–4.3、Eqs. 14–20](https://arxiv.org/html/2507.17849v1#S4.SS3) 可归给作者的是按步选准则，从候选的非支配正项与它实际支配的负项形成 step-DPO 对。式子以输入和前序步骤为条件，但 §4.2 同时能按候选步骤选出不同准则，没有展示独立的跨候选准则对齐或共同量表验收。拟文须断开“先按步骤选……只有同一前缀下”这条作者归因，明确同输入/前缀、共享准则和量尺是**书稿建议的采用资格**。逐维非劣且至少一维严格优只确定这个支配关系，不充当无条件正标签、充分样本质量或全序；无法对齐、两方互有优劣或无有效支配时留分项/不造对，保独立终局回归。

### CoCoServe · Ch56：必要收窄

版本指纹 `235c94c4cdd3a4f57d3bee2cf27ff83fb879e31e2d189e085fd6ef269df70109`。[Ch56 弹性粒度](../../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag) 是唯一 owner；Ch54 的容量/流量/峰值 backing 只作约束。实际前段的 layer-segment transition 后接一般 DAG 性能段，再紧接“四张 NVLink H20、Nano-vLLM”对**原分支**的实测限定。按原拟位置插入会使“该分支”可能回指 CoCoServe；建议把插点收窄到这一完整 H20 验收段之后、进入“这条路线把快速 elasticity…”的总括之前，标定位为**另一项模块放置分支**，不改既有实验归属。

- 删“在容量不变时重排碎片”。[v1 §3.1](https://arxiv.org/html/2507.18006v1#S3.SS1) 区分复制保留旧模块与迁移先在目标复制再去旧模块；只有**迁移的目标不是增加该模块的稳态副本数**，不蕴含集群总常驻、峰值或总成本不变。分别验复制的额外持续驻留与迁移的短时双驻留、目的端预留、传输、路由同步和回滚；不同 KV 随迁/排空及双驻留时间会改变实际成本。[§6.5 Table 2](https://arxiv.org/html/2507.18006v1#S6.SS5) 有同层数两操作列相同 Memory，但没有驻留峰值/时间口径足以推广为同总费。保 hook 的张量重定向、KV 可选和不授在线无暂停/原子切换；不要用有口径冲突的 Table 1 填书。

重开只读作者改过的这三段（或已收窄的子集）、相应落点；未动拟文、日报、Books、State、索引，未代签早先 TTS-VAR 或任何 DAY。

## 尾批三段 · 修订 PRE

Mencius（非日报作者），**三段修订稿均 PASS**。只读 [TAIL_BOOKS_PRE.md](TAIL_BOOKS_PRE.md) 受影响措辞及 CoCoServe 新落点，复用已独核的原证，不重读三篇原件。下列 SHA-256 对应当前逐字稿，UTF-8、去 Markdown 引用前缀与终止换行；先前未通过的指纹不获采用。

- **PolyServe · Ch56 PASS**，`de4ddedfd55bd1bdf7a54b7272cb4c7c2b9ce165865bd99ecb35bf1ede0f337f`。现有稿明确本档饱和且严格档有合格余量才单向借、禁止反向；首 token 的 TTFT 和后续 TPOT 累加期限不是相邻 token 的统一硬间隔。提前扩容已改为可能，按档验达标、等待、拒绝、在途、预留和排空，不以仿真承诺硬隔离。原插点不变。
- **DG-PRM · Ch31 PASS**，`4dd3464c8ec4fbc20e06db6259e9aec718ffb3906ec092a043807ac62cb577b4`。稿明确将原文按步选准则和实际支配成对，分开于“移植到训练数据时”的工程资格：同输入/前缀、共同准则、可比量尺。形式支配不等样本合格；不齐或互有胜负就留分项/不造对，没有冒签论文实现了对齐。原插点不变。
- **CoCoServe · Ch56 PASS**，`2e10d41d661849edd3e9f055bacb32dbb548eddbac97a18bda12e8c31751f8d8`。稿只说迁移不以增加稳态模块副本数为目标，已去掉总容量不变，分账复制后的持续驻留与迁移时目的端预留、双驻留、传输和回滚；不授无暂停或原子切换。实际 Ch56 新插点确在完整“四张 NVLink H20/Nano-vLLM”证据限定段之后、“这条路线把快速 elasticity…”总括之前；原实测仍只限定原分支，不归给 CoCoServe。

以上只签本三段当前文字与位置，不认拟文已经写入；实际改动另行 POST。

## ERNIE XPU #1053 · 合入事件定点核验

Mencius（非日报作者），复核 [SOURCES_AND_TAIL](SOURCES_AND_TAIL.md) 的本日具名线索。**保留 SRC-BAIDU-ERNIE 的本窗集成事实，不作为独立发布候选，不进 Books，不改旧归属。**

- **窗前已披露同核心。** [GitHub PR 元数据](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1053) 创建于 `2025-07-23T03:27:43Z`；[PR 提交序列](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1053/commits?per_page=20)显示 07-23 的 [4931c8d](https://api.github.com/repos/PaddlePaddle/ERNIE/commits/4931c8de6ac76f4c03ea973f7f56963933346442) 已加 XPU 前/后向 all-to-all、接收侧重排、显式等待与 XPU 分支选择。[e81d753](https://api.github.com/repos/PaddlePaddle/ERNIE/commits/e81d7539c7fe4a5cd7421397d07e184a73b9d2d9) 的同日 diff 只动空行；其文件 blob 为 `2d7f34c97f358c746ace8e2a6f504094eead9a79`。[公开 review](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1053/reviews?per_page=30) 07-23 06:45:16Z 已有 APPROVED，只作 PR 存在旁证，不是测试。
- **窗内变化只是进入 develop。** `2025-07-25T08:12:01Z`（16:12:01 BJT）合入 [ce5ec429](https://api.github.com/repos/PaddlePaddle/ERNIE/commits/ce5ec4293f5bb1755faf390961d950c0ba74ea9e)。相对第一父提交只改 `ernie/moe/moe_all_gather_layer.py`（+313/−0），目标文件 blob 与窗前 e81d753 完全相同；当天列入 PR 历史的第二父提交有其他文件，不能借来扩大 #1053 合入差分。未把 07-25 并入日期改称机制首发。
- **发布判定。** [官方 Releases API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=50) 与 [Tags API](https://api.github.com/repos/PaddlePaddle/ERNIE/tags?per_page=50) 所见唯一具名版本 `ernie-4.5` 的发布是 06-30，现无对应本窗新 tag/release、分发制品或单独兼容性公告可证。允许在来源行写“公开 develop 合入”，不等稳定版/安装物发布。标题的 hang fix、review 批准和静态等待均不证挂起恢复、数值正确、设备矩阵、可部署性或速度；未运行。定点重开条件是可定日正式制品/公告绑定该提交，或有可比的 XPU 验证实证。只核该 PR 和具名发布路口，未签 ERNIE 母源覆盖或 DAY。

## 尾批三段 · 实际独立 POST

Mencius（非日报作者），**三处实际 POST 均 PASS**。把 [已签 PRE 拟文](TAIL_BOOKS_PRE.md) 去引用前缀和终止换行后与实际正文逐字比对；三处 SHA-256 分别对上前节的 `de4ddedf…`、`4dd3464c…`、`2e10d41d…`，每组 source-family marker 在对应章唯一且直接绑定正文。只核已写正文和直接邻接，未重审三篇论文。

- **PolyServe — Ch56 `INFER-SCHEDULING` PASS。** [实际 SLO 预算段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L304) L304 / L306 marker `SF-2025-ARXIV-2507-17769`。先完整保留 `SF-2025-ARXIV-2504-20828` 双池段的未开始 Prefill、仅移排队位置；正文新增同模型按期限分档、单向借用及排空，后接 MoE 降级段改变计算内容。三者不混用，未把累计进度写成客户端硬间隔。
- **DG-PRM — Ch31 `TRAIN-RLHF` PASS。** [实际 Process Reward 段](../../../../../books/part-04-training-system/31-rlhf.md#L1210) L1210 / L1212 marker `SF-2025-ARXIV-2507-17849`。前段仍用 1/2 和 50/100 区分同均值证据强度；新增把共同前缀与可比准则作为配对工程资格，后接 DreamPRM 的软标签/独立终局目标，不串写成原论文完成量尺对齐或用过程分代真值。
- **CoCoServe — Ch56 `INFER-SCHEDULING` PASS。** [实际模块放置段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1789) L1789 / L1791 marker `SF-2025-ARXIV-2507-18006`。前面完整 H20/Nano-vLLM 段仍是原 layer-segment 分支的实测限定；新增以另一种放置分支分别处理常驻副本与迁移双驻留，再接弹性粒度总括。没有给 CoCoServe 转授 H20 结果、恒定总成本或在线切换保证。

本结论只签三处实际 Books 写入；作者仍需同步日报中的 Books 处置，不能代 DAY。

## DAY 定点 · 尚未签全日

Mencius（非日报作者）。**结论：当前未通过 DAY，仅点检同步前的实际稿。** [日报](../../26/README.md) §2 有 14 条固定来源：已检查 5、受阻 7、未完成 2，另有 SpecASR 触发的 DAC 行。§3/4 的 15 个家族链接一一对应；未新增候选或移动归属，未重跑已签批次。

- **机构停点。** 对读 [实查记录](SOURCES_AND_TAIL.md)：OpenAI 窗前 Research 索引和 Anthropic 窗后目录外壳都不是目标日目录；Google Blog/DeepMind 的日期近邻不替 Google Research Pubs 的逐条日期；Meta 回放有研究主题而无目标日 FAIR 时间流。独立定点索引检索未补回以上四条历史断面；OpenAI 命中的 ChatGPT 产品更新不是 Research。Z.ai 的 `.gitignore` 与 MiniMax 的 M1 默认分支切片/后到 WAIC 正文不替各自缺失的日期流。六条可保留具体缺口，待可定日的官方目录或具名原件，只重开受影响行；不写成零命中或全覆盖。混元按用户要求零请求，仅授权恢复后再开。
- **剩余来源行与归属。** ERNIE #1053 用上节已核事实：07-23 已公开同核心，07-25 只合入 `develop`，不进正选、不进 Books、不推恢复或性能。arXiv §2 应从只签首批同步为实际的首批、主题后批和代表分层点读；763 是公告条目数，不是全审。若仍有具体重要修订信号，只处理能说出 ID 和拟核差分的条目，不能把笼统“待修订”当已通过或全栏重跑许可。Sandwich #327 保留早渠道与当窗 New 并存，作者页日期不证明同核心当时可读，隔离于 15 项之外；只在拿到可定日的早期正文或当窗实质差额后重开。SpecASR 继续沿用已签隔离，不回查 DAC 限制入口。
- **实际书稿已过，日报仍需同步。** 当前 §3 的 PolyServe、DG-PRM、CoCoServe 仍为“暂缓”，§5/6 还称 PRE/拟文待核。`python3 scripts/validate_research.py --report papers/2025/07/26/README.md` 当前报四条：WINO 和 RLCF 各缺 Stable Node 与章节 Markdown 链接。实际覆盖已核，对应 Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` [暂态复核](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L653)、Ch34 `TRAIN-DPO` [逐项准则与配对资格](../../../../../books/part-04-training-system/34-dpo.md#L256)；这两项不需要写书。

下一次只读回原 15 项与所有 Books 处置、来源/保留项同步、校验结果及实际改动，不代作者同步，不签日级通过。未访问混元、未用 Catchup、未扩至他日。

## DAY 复验 · 2026-11-23

Mencius（非日报作者）。**当前 DAY 未通过：两处版本证据转述和一处已写后状态仍需更正。** 这是对同步后实际 [日报](../../26/README.md) 和 [修订回执](REPLACEMENT_20261123.md) 的点检，不撤回已通过的 Evidence/Books POST，不重开 15 项或其余日期。

- **§2 / §3 / §5 / §6 已同步的部分通过。** 14 固定行线下复算为 7 已检查、7 受阻，另有 DAC 具名触发。ERNIE 是窗前同一 blob 的本窗合入，不计发布；arXiv 是 763 条公告及主题有界检查。Sandwich、SpecASR 和机构缺口均已隔离且有定点重开条件，不作零命中或正面证据。§3/4 仍为同一 15 项，4 整合、4 已有覆盖、7 仅报告，无暂缓项；WINO/RLCF 的 Stable Node 和章节链接已补。四个书稿 marker 仍各唯一；尾批三段指纹均吻合上次 POST，DG-PRM marker 现移到 L1214，正文和直接邻接未变。V3 校验实际通过，仅为格式与一致性。
- **DEFAME：通过。** 官方原榜绝对序号 #538（Replacement 内 #70），固定为 [v4](https://arxiv.org/abs/2412.10510v4)，评论明示两格。对读 [v3](https://arxiv.org/html/2412.10510v3#S5.SS2) 与 [v4](https://arxiv.org/html/2412.10510v4#S5.SS2) Tables 2/3：GPT-4o MOCHEG 59.5→59.2、VERITE 84.5→83.9；Table 3 的 MOCHEG 均值和 VERITE T/F 均值未变，Table 2 其余格不变。只认表间一致性纠错，不认重训、新实验或新家族。
- **LingBench++：评价反例成立，版本差额文案待改。** 原榜 #712（Replacement 内 #244）评论和 [v2 版本史](https://arxiv.org/abs/2507.16809v2)共同绑定公告版本。实读 [v1 §5.2/Table 7](https://arxiv.org/html/2507.16809v1#S5.SS2) 与 [v2 §5.2/Table 7](https://arxiv.org/html/2507.16809v2#S5.SS2)：v1 已有 Gemini-2.5-pro 和 OpenAI-o4-mini 作最终模型；v2 新增单 Agent 多轮对照、OpenAI-o4-mini guided 行，并把原 MoA 2–3 轮扩到 6 轮。请把“另一最终模型”改成“OpenAI-o4-mini guided 对照”。同档各一次，Gemini MoA 3→4 轮为 0.453→0.449，均为 95 个计分题；6 轮只计 94 题。等价设置的 Gemini baseline/single-first 为 0.381/0.353，均只一次；把“差异也显著”改为“得分亦不同，未作显著性检验”。不能用结果识别迭代和并行角色的因果或等预算效益。不提高家族数，不进书。
- **Alternative Loss Function：范围外成立，勘误字段待改。** 原榜 #762（Replacement 内 #294）固定 [v2](https://arxiv.org/abs/2507.16548v2)。对读 [v1](https://arxiv.org/html/2507.16548v1#S4) 与 [v2](https://arxiv.org/html/2507.16548v2#S4) Table 3，实际更正 BTC/TRANS 行的 `IR***`，从 6.327 到 0.632；§3.6 Eq. 11 直接以年化复利收益、波动、最大回撤和最长亏损期构造。把“CIR/收益—波动派生指标”改为“BTC Transformer 回测的 `IR***` 派生指标勘误”。不引入投资结论或通用损失改进。
- **DualAgent：排除通过。** 原榜 New #1；[v1 §§2–3.2](https://arxiv.org/html/2507.17753v1#S2)的四种 GPT-4o 双代理提示、700 道 level-5 MATH、三次运行、Table 1 和零样本单代理已核。现有协议对照没有同调用/token/轮次的单代理反侧，§3.2 语言行为频数也不隔离角色作用。仅在出现同预算对照或独立角色消融后重开。

最后一个正文同步点：[§4 CoCoServe](../../26/README.md#cocoserve) 仍写“待核长期增量”，和 §3/6 及已签 POST 冲突。可直接改成“已整合的窄增量是在原部署内按模块改变资源单元，并分别核常驻复制与迁移双驻留的成本；不引入性能峰值或原子切换保证”，不动书稿。上述两条来源文案与这一句改完，下一次只点读三处；本轮未发现需要新增候选、再扫母源或等待他日的事项。未访问混元、未用 Catchup，只写本独立回执。

## DAY 最终签字 · 通过

复核者：Mencius（非日报作者）。结论：**通过**，仅 2025-07-26 Daily（07-25 BJT）。本轮按授权只读回三处实际修正：

- [LingBench++](REPLACEMENT_20261123.md#L6) 已准确写成 OpenAI-o4-mini guided 对照，明确等价设置单次得分不同、未作显著性检验。
- [Alternative Loss](REPLACEMENT_20261123.md#L7) 已定位 BTC Transformer 回测的 `IR***`，范围外处置未变。
- [CoCoServe §4](../../26/README.md#cocoserve) 已改为实际整合，常驻复制和迁移双驻留分别计成本，不引入峰值或原子切换保证，与 §3 及已签 POST 一致。

此前来源、证据、15 项处置（4 整合、4 已有覆盖、7 仅报告）、四处 POST 和 V3 校验复验沿用。原有终态保留继续隔离；没有待执行的本日事项。不改日报、Books 或 State。
