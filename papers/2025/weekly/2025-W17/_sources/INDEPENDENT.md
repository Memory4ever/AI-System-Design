# W17 独立复核

复核者：Carver，非本周作者、非三处 Books 写入者。2026-12-08 北京时间，在作者完成并释放 README 后检查实际稿。首批五项原 [准入及限制](FIRST_PASS.md) 与 22 项 [分批准入](LEGACY_SCREEN.md#具名追加的独立准入回执) 按当时顺序保留；实际稿读回、终验发现和书稿 POST 另记于下，不反填写前。

## 窗口和来源停止范围

- 窗口为北京时间 2025-04-20～26。逐份核 [04-21](../../../04/21/README.md)、[04-22](../../../04/22/README.md)、[04-23](../../../04/23/README.md)、[04-24](../../../04/24/README.md)、[04-25](../../../04/25/README.md)、[04-26](../../../04/26/README.md)、[04-27](../../../04/27/README.md) 的标题、前一自然日、状态与 §6；仅复用源证、重要修订和 Books 判断。PyTorch 与 K8s 官方 release UTC 跨北京时间日期，首 wheel／官博日期分记；SGL post2／3 的 ZIP 与 v0.4.6 边界按 [首次查证](EVIDENCE.md) 保留。未改已验 Daily 日期。
- 对照 [周源账](WEEKLY_SOURCES.md)、日报停点和报告 §2：14 个日频和 29 个周频入口逐行核对；额外触发只看具名实录。LServe v2 的 MLSys 2025 是 [04-23 日报已查](../../../04/23/README.md#2-来源覆盖) 的同题同作者，不重开会议集。KServe v0.15.0 03-31 与 v0.15.1 05-15 15:23:01Z 只包住正式发行；TorchTitan v2.7 的集成例与题名检索 0 不代失败的主线窗口。未把没有可定日档案写成零命中，不扫完整会议、仓库或 arXiv 全榜，不用 Catchup、不恢复混元。
- 逐个复核 §5 的隔离边界和重开条件：π0.5、LongMamba、Kimi-Audio、TorchTitan、六个日级限流端点、机构历史档与 MAGI-1 四月全文。Kimi-Audio 回放与固定原件同一 SHA-256，04-26 00:45:01 前可读不排除 04-25 已公开；仍照 [04-27 日报 §5](../../../04/27/README.md#5-缺口与下一步) 只恢复日期。04-28 原榜 New #17/#21 均为出窗，不以 UTC 提交日或边界字段迁移。CameraBench 已有 04-23 New 原榜。外部保留不作正面证据或 Books，不保证无遗漏。

## 原表与关键排除

逐行比对交接时 §3/§4 的规范身份、同一标题/URL、最低审阅、证据、反侧及 Books 处置，交接实际为 38 对 38。TensorRT-LLM 0.20.0rc0 与 [04-24 日报 evidence](../../../04/_sources/daily-20250424/EVIDENCE.md#tensorrt-llm-v0200rc0) 是同版同 #3610；把确版能力门限、context/generation 位置参数和 fused QKV 边界留下作为 §4 日级综合，不重复计分/计家族。

原作者的 16 项中，除上述一项转复用，余 15 项实读重点如下：

| 项 | 复核命题及反侧 |
| --- | --- |
| PyTorch 2.7.0／Kubernetes 1.33 DRA | v2.7.0 仅缓存条目可加载；DRA v1.32 已有 generation/count，v1.33 的差额为支持滚更期间广告对象连续性，不签 claim/prepare。实际书稿见 POST。 |
| MAGI-1／MagiAttention v1.0.0／SGLang post2+post3 | MAGI-1 固定四月实现 clean 提交，不混 HF 后续时标与五月全文；固定版 mask 面积的 min-heap 只是被选中的分派；两个 wheel 分别是语法 mask 执行与 NIXL 注册/进度，非新 grammar、路由或网络性能。 |
| CameraBench／Roll the Dice／RealisDance-DiT | 配对正确率须两题都正确；普通图构造的训练目标须分有效性、非复读和新颖；1.3B 低噪热身及长训背景退化不移植至 14B。 |
| All-Angles／Uni3C／Pre-DPO | 问法与分散可见性分开；静态前景 mask 改善部分图像指标而相机误差未必改善；Pre-DPO 表 2 同 epoch 不等全成本，表 3 跨数据 reference 有反侧。 |
| LUFFY／Efficient Pretraining Length Scaling | 精确行为分母和工程代理不混；匹配题均 sample 非等生成成本，表 3 只混组劣于 online；PHD 重复 token 在预训练，隐藏 KV 生命周期有差别，1.2B 表 1 不套用 550M 消融。 |
| ThinkPRM／DyMU | 合成轨迹依赖既有按步标签；同答案数非同验证成本，坏输出有反侧；DyMU 重建位置视图不重建内容，低档 TextVQA 回退，FLOP 估算不是墙钟。 |

按 [旧稿 DOI 表](LEGACY_DELTA.md#doi-日期和边界) 的 53 个书目 ID 对账，均有入选、明确排除或窗外落点；这不是 53 份全文独立审阅。逐核关键重复、重要修订及边界线索：gpt-image-1 复用同一接口事件；Seed 卡重复旧稿，但另行重开 04-23 v2（见下）；两个跨日模糊 ID 已落 04-28；CRUST-Bench 只给安全类型／行为评价，Anthropic、RainbowPlus 只核排除定位，不提取攻击／操作。

在定点筛选账做分层抽样：生成方法 Step1X、DreamO（未隔离 Token Refiner；图示不代等资源实证）；视频 ViSMaP、DiMeR（文本匹配和 K 扫描不代原视频真值；normal/RGB 限 GSO）；训练 Trillion 7B（XLDA 的文档边界确实改变，但数据、tokenizer 和训练比较未固定）；垂域与语料 DianJin-R1、IberBench、IPBench（已知方法／领域样本，不代独立差额）；FlowReasoner、Vidi、MMLA 使用下述实际稿的独立回执。未逐篇无差别全文重读其他低分/垂域项或源目录。

## 增量实稿回执

- Carver 按现稿核了自己的六项首次独立准入：Quicksviewer 的同后端和 FPQ 对照仍保长段反退与 visual lag 的证据等级；ReDi 共同采样不是 REPA 的训练时对齐、sFID/precision 有反侧；MR. Video 仅 v1 PDF §4.4 的实体统一/按题聚合普通评价；DeGLA 两种目标有代价且全局读出仍低于原 CLIP；TimeChat-Online 等删减基线不换用另一延迟设置；Token-Shuffle 的固定 512²／窗口 2 是训练 loss，不推 2048² 或速度。
- 主协调转达 Raman（非作者、未写入）的实际稿回读：七项及 FlowReasoner，五个落点无需改（四候选与该排除），Tina、DRAGON、PHYBench 窄修。Erdos（非作者）的实际稿回读：六落点五过，仅 Italian Vocabulary Adaptation／SAVA 限确表。Mencius（非作者）的实际稿回读：七落点六过，仅 VisuLogic 限 Overall。其余 15 个候选／关键排除通过落点使用实际稿回执，不要求第三遍重读。
- Carver 改后读回五项正文与确版原件：[Tina](https://arxiv.org/html/2504.15777v1) 同 LIMR，rank 16／32 为 48.92／48.47，同 epoch 不是等算力；[DRAGON](https://arxiv.org/html/2504.15217v1) 的 17.7%／3.2% 仅 §5.4／Fig. 4，附录 C Table 5 属 PANNs／CLAP FAD，通用伪码并未反转最大化；[PHYBench](https://arxiv.org/html/2504.16074v1) 两评分共享同一最终答案，距离仅补充分级，不采互相冲突的题量换算；[SAVA](https://arxiv.org/html/2504.17025v1) Table 4 限 Llama-3.1-8B 3000 步、六项英译意零样本多选，66.29／66.62，随机初始化另为 Mistral Table 3；[VisuLogic](https://arxiv.org/html/2504.15279v1) Table 2 Overall 的 23.1→24.3 不是单题型上限。五处不改变 Books 结论。

## Books 独立 POST

作者落盘并自读后，以实际文件和相对 HEAD diff 读正文、相邻两侧和 Review notes；下面三个新增 marker 各一段及一短注，未碰无关工作树改动。结论全为静态写后通过，未执行 GPU、集群、首请求或训练。

| 实际落点 | 通过边界 |
| --- | --- |
| [Ch73 Production Contract](../../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#production-contract)，实际正文行 86、末注 317，`SF-2025-PYTORCH-270-CACHE` | OCI 之后、Progressive Delivery 之前。固定 [compiler API](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/compiler/__init__.py#L399-L428)、[cache 类型](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/compiler/_cache.py#L21-L105) 区分四类编译条目、本地装载、实际命中和状态还原，保冷编译回退及整条预算。 |
| [Ch63 DRA](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#dra-带来的资源表达)，实际正文行 306、末注 440，`SF-2025-KUBERNETES-133-DRA` | 位于原 1.34 core 和扩展清单间，未重写后者。交叉 [v1.32 ResourcePool](https://github.com/kubernetes/kubernetes/blob/v1.32.0/staging/src/k8s.io/api/resource/v1beta1/types.go#L41-L53) 与 [v1.33 官博](https://kubernetes.io/blog/2025/04/23/kubernetes-v1-33-release/#structured-parameter-support)：最高 generation/齐套是既有读取契约，这次只新增支持滚更的广告续存，不是跨对象原子快照或分配/节点恢复。 |
| [Ch36 Context Parallel](../../../../../books/part-04-training-system/36-distributed-training.md)，实际正文行 845、末注 2542，`SF-2025-MAGIATTENTION-100-DISPATCH` | FlashCP 后、LiquidCP 前；固定 [solver](https://github.com/SandAI-org/MagiAttention/blob/v1.0.0/magi_attention/meta/solver/dispatch_solver.py#L769-L832) 的 min-heap 特定分支，按相同 chunk 数上限放入最轻可用桶，不冒其他分派或默认最优，不碰后版 LSE/梯度边界或承诺实际提速。 |

另以实际 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的错时窗口和 clean 提交段核 MAGI-1，无 W17 新段或末注；固定四月实现作报告例证。Ch51/55 现有执行／传输责任和 Ch66 的成对比较已有覆盖。

## 两项终验新发现

1. **Prompt Depth Anything v2，2025-04-23 BJT。** [04-23 日报过程账](../../../04/_sources/daily-20250423/DISCOVERY.md) 已实证次日榜 Replacement #508；该日报的 04-22 窗只判 Seed 卡重复 v1，不审 v2 差额。对读 [v1](https://arxiv.org/html/2412.14015v1#S4.T1)／[v2](https://arxiv.org/html/2412.14015v2#S4.T1) 的 ARKitScenes Table 1：Lotus 后对齐基线的 L1/RMSE（384×512、768×1024、1440×1920）从 0.0853/0.1793、0.1038/0.1782、0.1941/0.2741 变为 0.0624/0.0970、0.0621/0.0962、0.0622/0.0965。改变公开对照的尺度和排序，不反转 Ours-syn 对 Lotus 的方向；未发现方法变更或作者解释这列为何重算，不外推传感器／3D。建议只审重要修订、不重复评分，窄对照 Ch25 的观测/评估边界；不把原卡改日。
2. **DeepGEMM，固定主线 #88／#90，同家族。** 复核者此前的[同窗有界官方查询](https://api.github.com/repos/deepseek-ai/DeepGEMM/commits?since=2025-04-19T16:00:00Z&until=2025-04-26T15:59:59Z&per_page=30) 返回 HTTP 200，一页三项、无 next；不重试作者失败路径或 PR files 的 403。04-24 的 README Update plans 不等交付。[#88](https://github.com/deepseek-ai/DeepGEMM/pull/88) 04-18 08:05:47Z 打开、04-21 01:43:18Z 合入 [`891f35a`](https://github.com/deepseek-ai/DeepGEMM/commit/891f35adf508bdc46b9becfb4883712d60788dc6)，增加 grouped contiguous 的 B multicast 分派和同组检查，不搬成 04-21 首次发布。[#90](https://github.com/deepseek-ai/DeepGEMM/pull/90) 04-22 07:07:17Z 打开、04-23 06:55:14Z 合入 `95e81b3dd6704e279e5f4757c5b94776ac988a8d`；比较[旧 JIT](https://github.com/deepseek-ai/DeepGEMM/blob/891f35adf508bdc46b9becfb4883712d60788dc6/deep_gemm/jit_kernels/gemm.py#L41-L44)、[新 JIT](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/jit_kernels/gemm.py#L41-L44)、[scheduler 同伴与组界](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/include/deep_gemm/scheduler.cuh#L49-L63) 和 [kernel 本地 barrier 回退](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/include/deep_gemm/fp8_gemm.cuh#L277-L284)。整形约束改为分支条件，正常和连续分组支持特定尾块，非所有 masked 或所有形状；同伴不在时降为单播并维持本地 barrier 进度。限静态主线约束，无稳定发行、SGL 消费或性能结论。建议只处置此同族机制，对照 Ch49 既有 TMA 回退与专门 kernel 口径。

首轮终验在两项处置落盘前未通过：这两项证据均可取得，当时列为普通待处理而非外部保留。未把候选扩大到其他提交、目录或日期。

## 最终结果

Arendt 此后另写 [FINAL_DELTA](FINAL_DELTA.md)，主协调也分别实读了 exact HTML 差分和固定 patch。Carver 对照既读原始证据复核作者回执与实际 §3/§4：Prompt Depth Anything 的全部三档 Lotus 数值与不变的 `Ours_syn` 同口径，§3.3 附加的是其它方法的引用，04-23 公告仅作为不重复评分的评估修订；实际 Ch66 已有固定评估对象、比较协议和归因边界。DeepGEMM #90 的合入而非开 PR 或包的时间入窗；核同伴存在与 operand 同组是两条条件、单播仍是 TMA，grouped masked 的 A/偶数 N tile、双播上限与 SM 约束不变；Ch49 已有专用路径与同步/回退规则，Ch54 仅辅助搬运成本。二者都不扩写 Books；没有设备/评测实跑，不推支持矩阵或净速。

最终通过：39 个唯一家族，8 深入、31 标准（重要修订 1 项不重复评分），§3/§4 一致，原表重复家族仅留跨日复用。七份 Daily 和三处 Books 静态 POST 结论不变。无普通待办，剩余仅 [§5 的外部终态保留](../README.md#5-缺口与下一步)。终稿实跑 `python3 scripts/validate_research.py --report papers/2025/weekly/2025-W17/README.md` 通过（1 份 V3）；本地链接目标和空白检查通过。结构校验不替语义复核。
