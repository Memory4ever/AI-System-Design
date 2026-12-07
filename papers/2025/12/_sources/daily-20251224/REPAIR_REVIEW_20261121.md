# 2025-12-24 Daily 增量来源补查：独立复核

复核者：`01a1fdad-47e9-79a3-8565-0a89375954ea`，本日唯一独立复核者，独立于配对作者 `01a1fdad-4908-7ae1-9b7d-e897ba36bad9`。结论：通过；日级结果见 R18 实际终稿核验。

## R1. 本日边界、复用与日期校准

已读当前 AGENTS、Research 合同、Sources 使用说明/每日/arXiv/实际触发项、Report V3、Prompt、ROADMAP、State 单日路由、[运行前日报的真实冻结档](./baseline-before-supplement-20251224.md)及[原独立复核](./INDEPENDENT_REVIEW.md)、[官方停点](./OFFICIAL_SCREEN.md)、[论文停点](./ARXIV_SCREEN.md)。旧小时窗仍为 2025-12-23 09:00 至 2025-12-24 09:00 BJT，增量只取 2025-12-23 BJT 自然日，即 UTC [12-22 16:00, 12-23 16:00)。原表为空；不冻结零候选结论，保留真实原 §4、有效证据和原窗口。旧原文、日期字段、具体准入和反侧按已证有效层复用；旧小时窗完成声明、未恢复首次公告、宽目录覆盖都不代此次验收。未读取他日全稿，不扫 Weekly，不设候选配额。

实际读 [2025 固定发号与公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)、[当期延期原告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/) 及 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。12-23 BJT 09:00 的常规批次对应纽约时间周五 12-19 14:00 至周一 12-22 14:00 的接收区间（UTC [12-19 19:00, 12-22 19:00)）；旧提交查询的更晚起点不覆盖此前周五/周六提交。更早提交仍可能延后到本批，须按具名原件验证，不以该接收区间作发表筛选。本日该批不受圣诞/年末专门延期影响；其 12-25、12-30 ET 无新公告及补发规则仅用在实际受影响的批次，不据节日、周末或空列表全源归零。

复核以 root 的 [114 个精确标识有效复算](./ARXIV_SCREEN.md#9-2026-11-21-补查具名日期恢复)作为下游输入，保留 47 个当日 arXiv 公告、45 个之后及 22 个跨日的分界；不再全量抓取。实际抽三个方向的精确 DOI：均是 `findable`、client `arxiv.content`、题名与对应 exact-v1 一致。UTC 如下：

| 控制 | 唯一 v1 提交 | 公告下界 | DOI registered | 仅 arXiv 公告处置 |
| --- | --- | --- | --- | --- |
| [18675](https://api.datacite.org/dois/10.48550/arxiv.2512.18675)，实际回查 [v1 Submission history](https://arxiv.org/abs/2512.18675v1) | 12-21 10:29:57 | 12-23 01:00:00 | 12-23 03:46:34 | 可定 12-23 BJT；不是精确公告时刻 |
| [19682](https://api.datacite.org/dois/10.48550/arxiv.2512.19682)，提交原文沿用 §9 | 12-22 18:57:13 | 12-23 01:00:00 | 12-23 04:10:23 | 同日、靠近提交分界 |
| [19905](https://api.datacite.org/dois/10.48550/arxiv.2512.19905)，提交原文沿用 §9 | 12-22 22:13:06 | 12-24 01:00:00 | 12-24 02:32:06 | 跨接收分界，排除新增到本日 |
| [19728](https://api.datacite.org/dois/10.48550/arxiv.2512.19728)，提交原文沿用 §9 | 12-17 06:15:52 | 12-18 01:00:00 | 12-24 02:27:59 | 多日，不截成目标日；仅具体批次/早稿新证据可解决 |

不采 `created`、Submitted 或聚合日期为公开时刻。先区分 arXiv 公告与早版、公开 card/release、重要修订，再按具体原始线索判断事件。以上未给全部 47 项准入或最终证据许可。

## R2. MiniMax M2.1 首批独立准入

实际读 [中文发布原文](https://www.minimax.cn/news/minimax-m21)开头、模型亮点、基准概览和部署， [英文发布原文](https://www.minimax.io/news/minimax-m21)的发布/Benchmark/How to Use，以及 [固定初版模型卡](https://huggingface.co/MiniMaxAI/MiniMax-M2.1/raw/1aeff0e74785fbc01aa9b0e2e1ca03d40c1be9f2/README.md) Benchmarks 和 Evaluation Methodology Notes。中英文均标 2025.12.23；英文同次宣布 API、公开产品、同名 HF 仓权重可用。中文提此前社区内测，并有 VIBE 稍后 GitHub 开放的表述；早期内测不是已证广泛公开。[官方仓提交 API](https://huggingface.co/api/models/MiniMaxAI/MiniMax-M2.1/commits/main)实查初卡 09:36:50Z、同日两次 README 更新 14:24:56Z 与 14:34:04Z，三者均在 12-23 BJT。官方本次发布事实与固定卡相合，足以继续本次发布评价披露的独立校准；不单用提交时间认证初卡可见时刻，不把 [VIBE 数据仓初始提交](https://huggingface.co/api/datasets/MiniMaxAI/VIBE/commits/main)当独立数据集公开或完整 artifact 证明。

准入：由仅验最终代码/任务正确，转为跨步骤和多个约束来源的整条行为合取验收；OctoCodingbench 任一约束违反即整例失败，四轮取平均。VIBE 将需求、容器化部署与动态运行交互联验，在 Claude Code 脚手架下三轮取平均；它不是证明 judge 精度，也没有对照证明动态验证本身造成榜分提升。SWE 部分条件改写默认 system prompt，Terminal-bench 排除了时限（四轮），不能拿同名榜单作同条件成功率，不能混淆运行轮数、任务数及统计不确定性；运行环境成本、预算、独立真人校准等未由这份局部披露闭合。建议 2+1+2=5：重要的具体评价对象、主要单一评价组件、可复用的验收边界，不把通用 Agent-as-Verifier、机构或榜分计贡献。

原 Blog 训练/短思考/脚手架泛化单方面声明仍关闭；不采受控速度收益、榜单通用排序、安全或新算法。Books 需比对 Ch66 有无同时载明跨源约束的轨迹级合取和运行证据各自责任，不因同主题写入或关闭。已向配对作者发送日期、准入、反侧和历史 §4 保留边界；无写入、写后或日级许可。

## R3. 较早提交段的独立系统题名查漏

定点使用 [arXiv API](https://export.arxiv.org/api/query)，`submittedDate:[202512191900 TO 202512210100]` 与 `cs.DC|cs.OS|cs.PF|cs.PL|cs.AR` 及题名 `LLM|KV|GPU|accelerator|MoE|inference|collective|kernel|serving|compiler|runtime` 的交集。start=0、max_results=30，实返 7/7，到本页末尾停止；仅对六个可能相关身份读整份 exact-v1 题摘和 v1 提交，API 当前 v2 的 Theodosian 明确返回 v1；没有把提交外包络当公开日或从宽目录展开全文。另一个 [18334 GPU vertex cover](https://arxiv.org/abs/2512.18334v1) 题名明确是离散图顶点覆盖的分支搜索，没有模型训练/推理运行时或相关安全新信号，不入范围。该短样本不替代作者对其余主题与旧查询缺口的补查。

日期均为 UTC；实际精确 DataCite DOI 返回 `findable`、`arxiv.content`、标题相合。记录各 v1 与登记，按 R1 应用共同下界 12-23 01:00Z：

| 具名 exact-v1 | v1 Submitted | DOI registered | 独立准入判断与版本条件 |
| --- | --- | --- | --- |
| [18194 TraCT](https://arxiv.org/abs/2512.18194v1) | 12-20 03:42:19 | [12-23 03:35:13](https://api.datacite.org/dois/10.48550/arxiv.2512.18194) | 可限定 12-23。PD 物理移动与复用分别依赖 NIC/各节点缓存，稿件让共享 CXL 既传递 KV 又缓存前缀，并要求跨主机发布可见性。2026 [作者论文](https://vtechworks.lib.vt.edu/items/8facd7f3-67eb-46e4-82bc-95395de06350) 另一个 vLLM 实现和真实请求测量不是当天证据；Dynamo汇总所标12-20与论文提交字段一致，不能当更早首公开。 |
| [18134 Twill](https://arxiv.org/abs/2512.18134v1) | 12-19 23:34:56 | [12-23 03:33:49](https://api.datacite.org/dois/10.48550/arxiv.2512.18134) | 可限定 12-23。原先流水与 warp 分工分开优化，联合约束证明所查迭代配置可达或不可达，不把最优外推到任意 tile、硬件和未知延迟。[OSDI26](https://www.usenix.org/conference/osdi26/presentation/soi) 为后续活动，不代当天 v1。 |
| [18152 REACH](https://arxiv.org/abs/2512.18152v1) | 12-20 00:28:11 | [12-23 03:34:14](https://api.datacite.org/dois/10.48550/arxiv.2512.18152) | 可限定 12-23。固定 HBM 接口和小事务下，把少见外层修复以控制器分层实现，选择编码策略时同时计带宽税、错误模型和外层拥塞；不是 HBM 实物验证。没有找到具体更早稿。 |
| [18132 PermuteV](https://arxiv.org/abs/2512.18132v1) | 12-19 23:31:16 | [12-23 03:33:46](https://api.datacite.org/dois/10.48550/arxiv.2512.18132) | 可限定 12-23。端侧 NN 防护在固定单租户物理观测条件下，可把执行顺序随机化的运行与面积开销纳入硬件设计；仅防御性原则和非操作性证据边界。[作者新闻](https://nuntipat.me/news/) 11-26 是接收消息，不是已证全文公开；[作者出版物](https://nuntipat.me/publications/) 的 ShuffleV 是具名既有对照，HOST26 是后续。 |
| [18345 Theodosian](https://arxiv.org/abs/2512.18345v1) | 12-20 12:18:29 | [12-23 03:38:46](https://api.datacite.org/dois/10.48550/arxiv.2512.18345) | 可限定 12-23。不是纯通用密码优化：v1 含加密 ResNet20 推理与 HELR，L2 容量约束、互补内存压力及实际 workload 的瓶颈分布影响融合/并行收益。[ISPASS26](https://ispass.org/ispass2026/program.php/) 与 v2 在后。 |
| [22195 MatKV](https://arxiv.org/abs/2512.22195v1) | 12-20 14:17:00 | [12-30 03:05:03](https://api.datacite.org/dois/10.48550/arxiv.2512.22195) | RAG 对象预计算 KV 在闪存持久化，可改变重复预填与读存储的选择；但此范围跨日，ID 邻接、ICDE26 接收消息和 DOI 上界均不证明补窗内首公开。仅接受该 ID 实际公告批次或等效同身份界限；不评分或入表。 |

## R4. 首批实际证据复核：系统

以下只确认够用证据及反侧，待作者给实际分数、Titles/URL 表、Books 命题和必要拟稿。未核实现运行、全附件或后版全部差异，不授现实系统保证。

- [L4 exact-v1](https://arxiv.org/html/2512.19179v1) §2.3、3、4.2–4.4、6.1/6.4/6.5、8：不能用一个总 token 数描述异长 batch 的 kernel 开销；长度专门化实例组按长度增长迁移 KV/控制状态，按负载调整边界并在低流量抑制抖动。合成 ShareGPT+Poisson、vLLM 0.9.1/Llumnix 与同 FlashAttention 对照，SGLang 0.4.9 是 FlashInfer。无分段异质差，单实例长链也因迁移失衡反退；显存多被权重占用或本来长度均一时收益受限。SLO 是单请求 TTFT/TPOT 基线倍数，不是生产绝对目标；当日标题取 v1 L4，CascadeInfer 当前页不代本窗版本。
- [MixKVQ exact-v1](https://arxiv.org/html/2512.19206v1) §4.2、5.1–5.4、D.1/2：K 量化难度与 post-RoPE 历史 query 幅度累积是 logit 误差的启发式联合代理，V 仍按 token。新 KV 先留高精度 residual，满组才选/打包；不能称预测未知未来 query 或无损重选历史。Qwen-32B 平均 66.04 低于 BF16 67.84；Llama2-13B-chat 的 ShareGPT 合成吞吐比较把 batch 推到显存饱和，vLLM 集成仍未来，不是同并发的尾延迟。保分组、元数据、高精残余和估计成本。
- [ReMoE exact-v1](https://arxiv.org/html/2512.18674v1) §III-A、IV-B/C、V-A/C/E：非专家 GPU，热专家主容器 CPU，冷专家额外 CPU 函数；activation 近邻预测与主容器启动可并行、SLO 上界属于模型前提。单机双 Xeon、2×A100 80GB/K8s，GPT2-MoE 和 DeepSeek-V2-Lite 均按原型改适配；V-C 随机 50 个任务、输入首 500 字符、200 输出 token，小模型部分 ideal Fetch 的成本可更低。摘要的47%与 V-E 最高57.14%不可合成同口径冷启动结论。v1 页眉电子 ISBN 对应 [IWQoS 2025 会议](https://ira.lib.polyu.edu.hk/handle/10397/118386?mode=full)，但这条机构记录是另一论文；题名/作者 Crossref 定点无同稿。ISBN 只触发早稿核验，不授更早出版或原模板来源。
- [BLS exact-v1 PDF](https://arxiv.org/pdf/2512.19342v1) §I/III–IV/V-E/F/VI/VII 必要处：边界是只读嵌入查找与独立推理批次，放宽 rank 进度而非错配查询/响应或允许陈旧训练权重；每增加 lag 要保存未完成批的缓冲。随机消息大小/延迟设计有受控获益，真实 Mini-Kaggle 与转制 Ali-CCP 给出平衡反侧、无一致加速（每表基本单向量；额外缓冲仍须付费），某些小消息/反复 k=0 collective 实现也更慢。[作者目录](https://albert-jan.yzelman.net/publications.php) 将同署名镜像列为该 arXiv 预印，不赋更早日。准入是可迁移的并行语义约束，不是推荐领域表现。
- [TraCT exact-v1](https://arxiv.org/html/2512.18194v1) §3.2–3.5、5.1–5.4：跨机锁和显式可见性分工，DMA 完成之后才发布可被读端消费的 metadata，偏移代替跨节点虚拟指针；CXL Type-3 本身既不供本设计依赖的跨主机原子，也不保证缓存一致。2 台各单 A6000 48GB，DeepSeek-R1-Distill-Llama-8B、Dynamo0.5/vLLM0.10.1.1、64GB 共享，匹配 48GB 前缀缓存对 NIXL/UCX 与 LMCache，GPU prefix cache 禁用；固定 1500–6000 输入、3 输出的无缓存传输与合成前缀实验分开。无缓存吞吐可比不等均更快，合成 cache 利益与更少 NIC 拷贝共同变化。锁/flush/allocator/空间共享、故障和可扩展拓扑未外推；不采后续论文的数字。
- [Twill exact-v1](https://arxiv.org/html/2512.18134v1) §3.1、4/4.1–4.3、5.4、6.1–6.3 必要处：初始 modulo schedule 的启动间隔经约束分配 warp；live ranges、共享内存/寄存器和可变延时必须进入 schedule 资格。受控 Hopper/Blackwell attention，单层循环无控制流、tile 由外部选，最优只在设定机器模型及目标内。不能由重新推出人工排程证明编译器通用最优或真实吞吐一定持平。
- [REACH exact-v1](https://arxiv.org/html/2512.18152v1) §3–4、5.1/2/5/6 必要处：32B 本地纠错到外码擦除、差分 parity 避全码字写放大。独立 bit error 注入、8K、Llama-3.1-8B/Voxtral-Mini-3B/Qwen3-4B、SCALE-Sim+DRAMSim3/H100 校准，与综合 PPA 分层，不是实测 HBM。BER0 约 79–80% on-die 吞吐是正常路带宽税，相关错误跨块可耗尽外码预算；成本包含冗余、控制器、修复、队列及失败定义。v1 文中 on-die 最后合格点约 1e-7、1e-6 已不合格，不搬其数量级措辞当同一测量边界。
- [Theodosian exact-v1](https://arxiv.org/html/2512.18345v1) §IV-A–C、V-A/B/C.2、VI：L2 容量以内的多项式 batching、互补 DRAM/L2 瓶颈并行及静态 CUDA Graph 才能改变 CKKS 执行选择；超过 L2 后 DRAM 压力可反退，默认 RTX5090/128-bit 配置、单图 CIFAR-10 ResNet20 与 HELR 是不同人口，后者小 limb 更多，对微结构优化更敏感；已有 hoisting 时 bootstrapping 的互补流水边际小。不可用加速断言新密码安全性、通用模型或低 L2 容量的收益。
- [PermuteV exact-v1](https://arxiv.org/html/2512.18132v1) 引言防御对照、局限与结论：保护与常态开销需成对，论文是单租户嵌入式 FPGA 和给定神经网络负载，只能支持受测物理观测下的有限防护。未展开任何操作性攻击、绕过或复现；不把未来 timing/cache 假设升级成已证效果，也不把旧 ShuffleV 的泛化口径叠加到本版。

## R5. 首批 Books 局部命题与前置核对

作者实际保存 [§1–2](./REPAIR_20261121.md)。实查补查前 [冻结档](./baseline-before-supplement-20251224.md) 与仍未改的日报 `cmp` 相等；旧候选表确无行。实读三份 Books 背景、ROADMAP owner、相关现稿、相邻章交接和下列插位直接前后。只复核可采命题和拟位置，待实际逐字稿及保存后的作者自读与独核回查。

| 项目 | 判定与实际书稿边界 |
| --- | --- |
| L4，2+3+2=7 | [INFER-SCHEDULING / Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md) 的 `prefix-aware regrouping` 后、区分长度与 prefix 前，适合补跨 worker 长度阶段与 KV owner 迁移；同轮 attention cohort 不移动 owner，章内 ARES 预测剩余生成量做负载平衡，并非按已实际增长长度越域。v1 §5 明确无空槽跳过，超过传输并发预算留源；证据限定 H20/L40、FP16、ShareGPT+Poisson，保持一长链的坏对照及双驻留、NIC、尾时延和恢复未闭。 |
| MixKVQ，2+2+2=6 | [INFER-KV-CACHE / Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的 QuantWM 证据后、Quantization Objective 前；QuantWM 的选择/读取补偿与本项写入组级精度冻结不是一事。§4.2 的 current window 与 D.2 的 cumulative running accumulator 没说明同一重置边界，采用「已观测的 Q 幅值统计」，不指定仅近期或精确全历史。保 Q/K 同一 post-RoPE 坐标、V 独立、满缓冲才固化、既有组非重编码、未来 Q 不保证、量化全账与较高精度/FullKV 回退；质量近并不无损、饱和批不是同 SLO。 |
| TraCT，2+3+2=7 | [INFER-PD-DISAGGREGATION / Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md) 在拓扑感知传输段后、Traffic-class Isolation 前。Ch54 的 Beluga 已有跨机可见性机制，DRA 双节点实例明示未验 PD；Ch55 只补 PD 当前 handoff 和跨请求前缀同池、DMA/READY 消费者边界及额外争用，通用可见性机制用 Ch54 链接而不重复拥有。配对 NIXL 无 cache 与等量 LMCache 分开，不许诺不再搬运或现场故障恢复。 |
| REACH | [INFER-GPU-MEMORY / Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md)「HBM 可靠性：把长跨度纠错移出常见路径」已承担短 inner/长 outer erasure、差分 parity、写入提交边界及故障压力，可已有覆盖；现段绑定 2609.10861，不能把该较晚证据的 Ramulator2/poison 等细节映回 2025 exact-v1。 |

协调只及以上拟位及同命题；尚未见本日冲突证据。已向作者发送前置边界，未将待发逐字稿写成已验稿、没有写后许可或日级通过。

## R6. 首批实际书稿写后复核

作者给出三个位置的完整六段拟稿，独核通过 Ch56；要求 Ch45 区分已封压缩组的身份字段与全精度尾部单独记账、Ch55 区分 KV 写入落点与仍存在的 Decode worker 调度。作者确认先重核插位/同命题、已真实保存并自读全文六段及两侧。其后实读 **磁盘** 六段与紧邻完整段落/节入口，确认：

- Ch56 `SF-2025-ARXIV-2512-19179`：两段在本地 regrouping 与 prefix locality 比较之间；真实跨 owner 迁移、同栈单组和太多组的反侧、最后落位才释源均保留，前后论证没有被替换。
- Ch45 `SF-2025-ARXIV-2512-19206`：两段在 QuantWM 与量化目标小节之间；修正为「组内精度、尺度和索引必须随压缩组保存，未封组的全精度尾部另计」，不推定 Q 窗口实现或全历史重编码。
- Ch55 `SF-2025-ARXIV-2512-18194`：两段在前段的拓扑投影限制与物理链路隔离之前；「交接的 KV 不必直接写入一台预先指定的 Decode GPU」不取消目标路由。两消费者、READY、Ch54 链接、两类对照和本地退路均保留。

三个目标书稿限定 `git diff --check` 实际退出 0。以上三处 POST 通过，已直告作者；不授日级通过或其他书稿。

## R7. 具名早稿反侧

- 18736 的[同作者 NeurIPS 2025 论文](https://proceedings.nips.cc/paper_files/paper/2025/hash/8790ba7a741c9389383575bc3e907768-Abstract-Conference.html) 已有 Schedule Deviation、sampler disagreement、数据/容量不消除此压力、平滑与 self-guidance；实际读原摘要及正文开头的四条贡献。OpenReview [作者条目](https://openreview.net/search?content=authors&group=all&sort=cdate%3Adesc&source=forum&term=~Max_Simchowitz1) 已显示 Published 18 Sept 2025、Readers Everyone。因此这些命题不是 12-23 首发；只有当前 v1 相对旧稿实际增加实质主张才可作为当前修订，不因新 arXiv 号重算。
- 18934 的 [OpenReview 同作者 PDF](https://openreview.net/pdf?id=kgfTFgPxQ9) 已实际见同一题名、摘要、三精度及 replay 反侧，页脚指 NeurIPS 2025；只证明具名早稿关系，不从页脚/搜索相对时间推实际公开日期。访问两个具名 Forum 遇明确浏览器验证，停止在该点，不改用其他入口或请作者代过验证。日期要用已有公开事实或相同身份可核原始日期；目前不授权将 18934 直接列为当日首次公开。已带证据直接告知作者。

## R8. 设计反证与安全必要层

- [18730 exact-v1](https://arxiv.org/html/2512.18730v1) §3、§4.1–4.2 的假设、Theorem 4.3/4.5/4.7–4.9、§5 Eq14/Thm5.1/§5.1/2：固定 reference、固定奖励和非参数化优化下，已知 reward tilt 是起点而非新贡献。实际核出出版稿没有给所列显式势函数的充分代数：Assump4.1 的 `r(f,g)=h(g)-h(f)` 代入 Eq4 正反 reward 差，系数是 2；定理 proof 的展开只留一倍。用两状态均匀参考、`h=(0,1)`、`beta=1` 实际复算，`T(g|f)=0.73105858`、`T(f|g)=0.26894142`、真实 log-ratio=1，而印刷势函数 `V(f)-V(g)=0`。将 `-h/beta` 改成 `-2h/beta` 可恢复该假设下的存在命题；是独核局部代数，不是作者勘误或一般自纠保证。目标本身的 Eq14 用 current||target，Thm5.1 用 target||current；同 reference、二元奖励且同 tilt 族时分区内条件分布不变，可按相应方向将 KL 降为逐输入 Bernoulli KL（独核推理），不把互逆 KL、平均准确率、真实 GRPO/PPO 轨迹和 Cor5.2 熵近似混合。命中时间需要额外漂移假设，谱收敛需检查绝对谱隙；KL 非增不等每次 self-correction 都更正确。此为实质纠错触发，只深入受影响命题，已告作者。
- [19004 exact-v1](https://arxiv.org/html/2512.19004v1) §4.2–4.3、5.1–5.4：Fast-dLLM/LLaDA-8B，Llama2-7B/Llama3.1-8B 辅助，GSM8K 随机 128；硬 token 注入和软 embedding 插值分别把 79.12 NFE 变成 51.70、56.40，准确率两路均低于强全掩码 baseline，remask 未单独隔离。辅助模型、对齐、撤销和失败重试都付费；减少的是迭代数，不是等质量或端到端时延。
- [19428 exact-v1](https://arxiv.org/html/2512.19428v1) §3.2、5、6.1：固定局部窗口数与降维维度才对序列长线性；≤256 调度实作每步仍慢。WikiText-2 验证 PPL 弱于大小相近的 Transformer，13–18M 的局部注意力替代分支成立；SNLI 两者共享 DistilBERT 仅换分类 head，不是全网络无 attention 的旁证。读出 locality 和图形投影的成本，不用参数小/GB 小作直接拒收或反向性能保证。
- [19585 exact-v1](https://arxiv.org/html/2512.19585v1) §3–5/Limitations：三款 Qwen3/DeepSeek 蒸馏小模型与单 AIME24，配置把预算用于一次长思考、投票或汇总/反思；达到平台后改预算用途的局部比较足以挑战只加长度。不混同测得推理 token、可见总结、API 次数及完整成本，不授所有部署、多轮或所有问题更多思考无用。
- [18733 exact-v1](https://arxiv.org/html/2512.18733v1) §4.2/T2/Limitations：仅防御性分层图异常评分及受测反侧；融合替换为朴素均值可低于移除 token 分支，不能直接由细粒度样本更多推更准确。在合成场景、既定拓扑和 backend 模型下，API 漂移和假阳性仍要另评；分数不是隔离/授权决策证明。未核攻击构造或复现。
- [19238 exact-v1](https://arxiv.org/html/2512.19238v1) §7.3、§8.2/8.3：复用旧独核统计设置。三组基础模型/guardrail、93 项身份与固定问答情景，聚合偏差下降和残留关联方向需分账，触发类别不能推其识别了意图。样本与观察性关联不代总体或人口属性因果，不授实网护栏效果。
- [19011 exact-v1](https://arxiv.org/html/2512.19011v1) §5.3–6：有界级联前筛的资源/部署反侧可核，单组件分类、整套配置与实验完成时间分开；分布和误报代价必须配成同一策略。一次有限配置零观察不能签发通用抵御或生产时延；不读或复现攻击构造。
- 19297/19215 复用原独核对 adapter 供应链权限与代码语义等价不等安全等防御范围，仅保隔离、来源验证与独立评估责任。未重取攻击实现、复现方法、触发构造或规避材料，不把既有文字中的操作性部分搬入本轮。

## R9. 具名官方事件补查与负侧

- Kimi CLI [官方 changelog](https://github.com/MoonshotAI/kimi-cli/blob/main/docs/en/release-notes/changelog.md#067-2025-12-22) 的 0.67 四条核心，配 [PyPI 精确发行](https://pypi.org/pypi/kimi-cli/0.67/json)：wheel 2025-12-22T12:07:51.235509Z，sdist 12:07:52.375781Z，同为 12-22 BJT，MCP timeout 配置与 ACP slash command 是旧发行，不在本补窗。GitHub tag release API 限流后停止该路径，无凭失败归零；分别核对原本就是独立事件的 PyPI 发行与 changelog，不替缺失 GitHub release 时刻造值。
- [Qwen 官方历史公告](https://github.com/QwenLM/Qwen-Image#news) 确认 12-23 发布 Qwen-Image-Edit-2511 权重，并明列 LightX2V/vLLM-Omni/SGLang 三项 day-0 支持；直接 Qwen 动态 Blog 仍无提取正文。原选择并入社区 LoRA 的负侧判断不变。真正触发的 [LightX2V 运行时公告](https://github.com/ModelTC/LightX2V#news)、[Lightning 作者项目](https://github.com/ModelTC/LightX2V-Qwen-Image-Lightning)、[固定 2511 卡](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning/raw/c3ccecf22477adece6b30d16fced075d6f1b6bef/README.md) 及 [HF 提交](https://huggingface.co/api/models/lightx2v/Qwen-Image-Edit-2511-Lightning/commits/main) 实读：运行时公告 12-23、独立权重条称 12-22，上传发生在 12-22 UTC、可获固定卡是 12-23 15:13:12Z 的 commit；不混成同一最早可见时刻。当前 4 步 BF16/FP32 adapter、融合 scaled FP8 与 2509 的 10/09 已有 4/8 步及 10/14 scaled 兼容策略相继，未见新的 2511 蒸馏算法、可比受控画质或新的覆盖边界。公布端到端倍率捆绑 runtime、NFE、精度，具体制品事实不认证比较，也不授机制候选。vLLM-Omni 连的是 [当前 image-to-image 示例](https://github.com/vllm-project/vllm-omni/tree/main/examples/offline_inference/image_to_image)，[SGLang 当前配方](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/diffusion/Qwen-Image/Qwen-Image-Edit.mdx) 的缓存、并行内容不代 2025 固定脚本；仅就公开核心日初支持未发现新增通用接口或正确性机制，不声称运行验证。

## R10. 作者首批其余具名旧池的必要证据回查

实际对作者 [§3](./REPAIR_20261121.md#3-旧日期未授池本轮精确版本的必要局部) 的拟判断作局部独核。18725 共驻模型与 19025 遗忘评价反证按旧有效独核及作者补读位置沿用；18730、19004 已见 R8。无证据授全部公开路径、只因局部而误排或把潜在当已采用。以下核必要层，不重读旧题摘或实现：

| exact-v1 | 支持及留在结论里的关键反侧 |
| --- | --- |
| [18619](https://arxiv.org/html/2512.18619v1) | §3.1–3.2 定点确认相机对齐的接触表示和对接触/关节/RGB 的联合状态；定性、模拟、缺定量反侧的 4 分关闭不等没有表示增量，不改称真机安全。 |
| [18675](https://arxiv.org/html/2512.18675v1) | §3.2 和 §4–5 支持将速度条件时钟从积分时钟解开。SD3.5-Medium/Flux.1-dev 的步数固定；感知指标与 CLIP/PickScore 有反向，Flux 低时序方差下固定偏移甚至可能足够。别把作者复合 reward、新时间头或相同 NFE 写成独立画质/速度。 |
| [18741](https://arxiv.org/html/2512.18741v1) | §3.3–3.6/4.3–4.4：块内更新后保末帧 KV，重建与后续生成是两个角色，直接下采样损细节，压缩率升高重建恶化；MAG-Bench 的镜头回访能验历史一致性的一部分，不是现场世界状态复原。 |
| [18746](https://arxiv.org/html/2512.18746v1) | §3.2/4.2/5.1/5.3/5.4：外层选择/修改记忆管线，内层运行与积累经验；搜索候选预算不能从最终每题吞吐消去，基准/代码当前后来 ICML 版本不能覆写旧实验。 |
| [18832](https://arxiv.org/html/2512.18832v1) | §6.5/7.1–7.3：不同策略覆盖能修正迁移；真/合成 1K 成功轨迹可比，1K+1K 对照不等预算，预测成功不代真实动作回放。[Ch25 的已写分责](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已引用该 exact-v1，明确直接参考环境、预测环境、预测动作真实 replay、WebShop 弱与带真实搜索的混合路径；此命题已有覆盖。 |
| [18834](https://arxiv.org/html/2512.18834v1) | §3–5 证质量滤除、文档去重、句去重及归源各有分母；§5.1 `152.9M marked` 与 §5.2 `47.9M analyzed / 54.1B tokens` 未交代关系，不合并为新模型效能或整体剔除量。 |
| [18850](https://arxiv.org/html/2512.18850v1) | §IV-F/G、V-A/B：500K 内在预训后冻结，10K 更新任务 policy/奖励 head，与 510K 任务训练有明确交互对照；50 episode/配置和固定 seed 集仍是两个 CARLA town 的定义内成功组合，不验证物理安全。 |
| [18950](https://arxiv.org/html/2512.18950v1) | §4–5 的 procedure 其实提取技能而非保原始轨迹，后验把成功失败写进经验但选择和可重用前提仍相关；§5 对 56 秒等采集边界、跨 task/对照与经验阈值保守，不能授完整训练成本或因果前提。 |
| [18987](https://arxiv.org/html/2512.18987v1) | §V-B、VI-A/B：离线 retrieval 不含物理动作与 ASR；真实固定房间用户在 top-5 中选，R@5 94% 不变、70→85 是同路径移除 ASR 的消融，BEiT-3 是另一对照（79/45），不能拼接为相同提升归因。 |
| [19018](https://arxiv.org/html/2512.19018v1) | §3.2–3.4/4/5 必要部分：自然语言变换、编译、功能及性能分离；参考 kernel 预设正确、有限输入输出比较不能批准全部形状和数值；profile、搜索与人工提示不能漏计。 |
| [19081](https://arxiv.org/html/2512.19081v1) | §3/4.1/4.3–4.5：共享候选迭代不是独立采样，多数决可保群体同错。HMMT60、其余各30，独立 maj@64、Pass@16 oracle、候选复用各自对应的费用/人口须分开，不从成绩推通用预算解。 |
| [19126](https://arxiv.org/html/2512.19126v1) | §3.1–3.2/4.2–4.3：用 judge 观察中间步骤、方差/难度调制与裁剪是能改变 credit 设计的局部增量，去一机制的退步随模型尺度和 BFCL 子集变。理论上界不等实际梯度必优，judge 评分未证明完整推理或工具安全。 |
| [19134](https://arxiv.org/html/2512.19134v1) | §3.2–3.4/5.1–5.3：输入稀有程度与输出实体共现是不同阶段的取证触发；忽略关系词的共现不是事实，OLMo 原训练语料和代理给其他模型是不同权限；额外检索、索引和 triplet 提取不因少调用消失。 |
| [19154](https://arxiv.org/html/2512.19154v1) | §4.1–4.3：有限栈内保留与丢弃决定状态抽象；最优行为可相同但 value 不等，一般收敛需无偏回报和足够表达能力；不能从小任务证明所有 NN 记忆策略或无代价。 |

已把 AraMix、ASR 分母/比较对象及 Ch25 已有覆盖反馈给作者。此批其余 Books 依实际作者处置与具体 owner 而定，不用「未普遍证明」否定可用局部命题。

## R11. 第二批逐字 PRE

实读作者六段拟文、三处现行 owner 直接两侧与邻章交接。不授整章编辑；本线程观察没有本日同一位置的冲突，实际落盘前仍由作者核窄位/同命题，出现跨日冲突由 root 调度。

- [Ch49 INFER-TENSORRT-LLM](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)：Prism 候选结构/映射及实机再验的证据段后、显露可替换算子形状的段前。Twill 2+2+2=6，当前突破是固定 tile 情况下将操作时刻与 warp 归属共同约束，而非把两项分开后只测 TFLOPS。要求小修：§5.1 Algorithm 1 是先从小到大试 I、在定 I 下联立求解，非 I 与时刻/warp 同为一个 SMT 自由量；§6.3.2 Blackwell 反传的 ptxas spill 直接说明模型可行不保证 lowering，全段保人工 CUDA、固定 tile、单层无额外控制流、求解和外部 streaming 深度。按此精确化后通过拟稿。
- [Ch36 TRAIN-DISTRIBUTED-TRAINING](../../../../../books/part-04-training-system/36-distributed-training.md)：Straggler 的平均利用率诊断与热差异段之间。BLS 2+2+2=6，原拟两段通过；每 batch 查询/响应正确配对，能提前的是无前馈依赖且不修改共同表的另一 batch；窗口满时等最老项并 drain，通信进展/缓冲价格与真实均衡反侧同时采用，非训练陈旧更新也非同一 token 内 overlap。
- [Ch23 MULTIMODAL-REPRESENTATION](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)：固定视觉 KV 的独立分母两段之后、视觉 encoder 适配入口之前。CASA 2+2+2=6，原拟两段通过；[§3.2–3.3/4.4/Table5](https://arxiv.org/html/2512.19535v1#S3.SS2) 明确图像+当前局部因果文本共用归一分母，主干另外传文字，旧图无法由当前注入层直接读，额外视觉 FFN 的局部质量/算存成本同时存在。[Kyutai 同作者发布入口](https://kyutai.org/blog/)列 2025-12-23 并直链 [CASA 项目](https://kyutai.org/casa/)，与 arXiv 日期复算共同支持当日窗口；不将 HF Papers 的日期或 HF 仓 commit 当早公开。

三处条件与具体必要小修已直告作者，等待实盘自读及后续 POST。

## R12. 第二批实际书稿写后复核

在作者报告三个位置真实保存、完整新增与两侧实际自读后，重新从磁盘读取六段与最近的完整原段：

- Ch49 `SF-2025-ARXIV-2512-18134` 在 Prism 映射与既有预优化核复用之间；实际写为从小到大检查候选启动间隔、对每个间隔联立，不把 I 当自由求解量；实际 Blackwell 后向模型可行而 ptxas spill 的反侧和重求预算已补，邻文句义未动。
- Ch36 `SF-2025-ARXIV-2512-19342` 在利用率诊断与热条件段之间；原批次响应不改变，窗口和额外 buffer 反侧清楚，记录真实均衡无一致收益；不会被读作训练梯度或自回归 token 可陈旧。
- Ch23 `SF-2025-ARXIV-2512-19535` 在固定视觉 K/V 独立分母两段后、视觉入口适配前；视觉未贯穿整个主干，局部文本同分母但旧图不由当前注入层读；视觉 FFN/缓存与较长窗口及回看的反侧保留。

三文件限定 `git diff --check` 退出 0，三处 POST 通过已直告作者。与 R6 合计六处写后通过；本日候选表、全部证据处置与最终日报仍另验。

## R13. 旧池第二组及同家族差额

核对作者 [§3 其余旧池](./REPAIR_20261121.md#其余旧池的-v1-与早稿) 与实际证据。安全的 18733、19011、19215、19238、19297 沿用 R8，不重复开攻击原段；19428、19585 沿用 R8，CASA 沿用 R11–12。按对标题、版本和关键现象的未闭边界继续：

- [18646 current](https://arxiv.org/html/2512.18646v1) §I-C/IV、V-C/D 对照 [2201.12577v1](https://arxiv.org/abs/2201.12577v1) 和 [最近旧 v8](https://arxiv.org/html/2201.12577v8) §III-A/IV-A/B、V-D。旧 v8 已有多 ciphertext 子矩阵乘及按彩色通道分 ciphertext；当日实际新差额只认单张/单通道图像内跨列分密文、每列及合并的容量与费用。两版本性能段同时给出 32 张/密文、313 批、98.61%、约 287 秒/40 vCPU、19.8 MB 数据及 52 密文约 1 GB 权重；没有独立验证新分列路线或高分辨率的依据，不当作新策略实测。同步作者，不把同家族早稿一刀切成零增量。

## R14. 早段重点校准、19027 同家族差额与 Ch56 第七处拟稿

- [19027 exact-v1](https://arxiv.org/html/2512.19027v1#A5.SS6) 对照 [10-14 作者早帖](https://www.alignmentforum.org/posts/whkMnqFWKsBm7Gyd7/recontextualization-mitigates-specification-gaming-without)：早帖已给机制、含单环境 GRPO，明确生成/训练上下文有 off-policy 错位及 IFEval 损失风险，政策梯度进一步比较只是未来工作；当前早帖含后来 arXiv 链接，不能假作未编辑原件。作者按反馈实核 v1 App. E.2/E.3/E.6；我读 E.5–6/Fig.20–22 防御性验证：在一处原评价场景，加外部一般对话数据约束保指令遵循，适中工作点恢复相对标准训练约 2/3 的原落差且维持本处训练 reward，更强约束不保持同样代价边界。另式比率是探索性单场景，不是新通用算法。只收正式发布日期可定位的同家族新增证据，不声称机制首次公开、旧帖每次编辑可定日或为其他算法及安全性授信；不采操作性内容。
- [18126 Faster-MoA](https://arxiv.org/html/2512.18126v1#S4.SS3) §4.3/Fig.2–3、§5.1–5.3：依赖不是全部完成或全部未完成的二元门。独立的只预填入口在 Prefill engine 保增长中的后继前缀，未封前槽时不能消费下一槽；最终所有输入齐备才走正常 Decode/KV handoff。§5.2.2 是随机合成输入、固定输出、二层端到端时延；和 vLLM 并发 32 的任务质量及复合拓扑/早停效果分开。记账包括 APC/跨轮驻留、重复预填、调用和缓存 miss 回退。
- 实查 [Ch56 INFER-SCHEDULING](../../../../../books/part-05-inference-system/56-inference-scheduling.md) 旧流式 LCP、模态就绪先序与当前 DAG 静态 placeholder 两侧。18126 2+2+2=6 的实际差额只在「同模型 DAG 预热」后、「LLM Program」前，写已在 Decode 的多个前驱按槽提供真 token、后继仍延后阶段交接；不重写 L4 或路由共识。未见该位置并发同命题；已要求作者把同 tokenizer 也另验拼接 token 身份、失配重建后继 prompt 明写，其他拟稿通过，等待磁盘 POST。[18337](https://arxiv.org/html/2512.18337v1) Algorithm 3 的压力评分与实可行门作为短作业/KV 已有取舍的有限例子，不另写；正文声明的控制状态不等已执行 PI 更新。
- 核 [18007 作者项目](https://vla-motion.github.io/)（训练的光流扩散头与部署 action head 分开，项目页无可证更早技术日期）、[18254](https://arxiv.org/html/2512.18254v1)（50K 图文交错教程，不是人体部位数据）、[18160](https://arxiv.org/html/2512.18160v1)/[18436](https://arxiv.org/html/2512.18436v1)（主动生成规格并核解，区别抽出既有软件证明任务；验证只能针对既定规格）、[18231](https://arxiv.org/html/2512.18231v1)（阿语与英向的两个模型在 100 对图上的观察无差异，不能因此否定所有阅读偏向成因）、[18470](https://arxiv.org/html/2512.18470v1)（48 项 release-note 软件演变、人群与源码范围不同于 SWE-Bench）。均为精确局部复核，不称重读全部正文或排除所有可能更早渠道。

## R15. 第七处书稿 POST 与具名官方处置

- Ch56 `SF-2025-ARXIV-2512-18126` 实际落在旧 DAG 静态 KV 段与 `LLM Program` 节间。作者实际保存并自读后，我回读本次新增两段和相邻原文：分开前驱活动流与后继稳态 token 前缀，槽序、prefill-only、生成门控、独立编码的反侧及缓存/回退已落实。限定 `git diff --check` 退出 0，书稿最终位置通过；本日已实读七处，未授 Daily 终稿。
- [Seed-Prover 1.5 exact-v1](https://arxiv.org/abs/2512.17260v1) 唯一 v1 提交 `2025-12-19T06:19:55Z`；同题、同标识的 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2512.17260) 实取 `findable`、`arxiv.content`、`registered=2025-12-22T02:40:34Z`，上界 BJT 12-22 10:40:34 已在新窗前。另 [Seed 官方博客](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture) 原页实见 `2025-12-24`，链接已公开论文，原有 BJT 午夜字段不当上线秒；保留旧 §4 的局部判断，但不把任何一项定为 Dec23 新事件或为论文继续留日期待办。
- 再对读 [Ch66 PLATFORM-EVALUATION-SYSTEM](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的运行时覆盖、Harness/Environment 身份与多轮约束状态：既有明确要求将末态任务交付、过程特别约束和外部环境证据区分，多条件全通过与单项分开，已能承载 M2.1 评价协议的受限现例；不靠更强普遍证据要求拒写。参见 [围绕任务身份与分层证据的现稿](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage)，不将等名公开榜与改 timeout 或脚手架的结果合并。

## R16. 补查范围、候选前排除及具体反侧抽核

- 从旧 §9 编列的 47 个本日公告 ID 逐个反查到作者 §2–5 中的处置；旧 45 后日/22 跨日不经排序或截断进入本日。逐读作者四条早段 Atom 主题查询、每组末/总条数、精确登记停止及三件具名 DOI 补查；重用 R3 的实取系统歧义样本、不将位置数当审阅或证据数。只由 DOI 得日期的身份仍各按早稿、增量和贡献评审；重复发表与重要修订分别处理。
- 早段排除实核样本：可移动的 DDR5 写回/bank placement 是 [18300 exact-v1](https://arxiv.org/html/2512.18300v1) 的真硬件变化，但所测是 ChampSim 8-core DDR5，不是共享推理 HBM 或可由该文建立的模型服务约束；[18445](https://arxiv.org/html/2512.18445v1) 原摘要/I 是以已知逼近/结构最小性为对象的综述；[18131](https://arxiv.org/html/2512.18131v1) §3/§5 的 944 项跨语言编译、执行、效率与难度分层为测量背景，没建立不等同现有测试的人口或新受控机制；[18202](https://arxiv.org/html/2512.18202v1) §4.2/§5.1 确有外部只读事件和持续日记，不过只验证单浏览器先导，未分开身份控制的增量与自述、成功轨迹复用和环境验证。加 R3–4 的 18334 与安全边界、R13–15 的同家族和官方负侧。未逐物读取宽列表和不相关学科的 Methods，不把抽检写成全量验证。
- 标准重点抽回：19171 §5.1.4 的受限树路由给 reasoner 与短窗口 talker 分工的证据，不能由合成树判通用推理归因；19219 §3.2 与 §4.1 的图像专用适配不同于全 token LoRA，混模态与文本口径分验；19250 §3/§5 的 11 kernel/376 次为受测搜索，不授自动编译普遍正确；19350 §III-C 约 750 图片、多个来源，影响方向与一般 VQA 人口不同；19396 §4.3.1 去 critic 在部分同设对照甚至劣于无记忆，保筛选代价；19605 §5/§7 的 ImageNette/80GB A100/BF16 及固定线性探针，不是 ImageNet 或跨训练域正证；19673 §5.3 的早层 rollout policy 与最终真实输出分阶段，代理熵不是最终质量。分批独核未触及操作性实验，不掩盖主张的适用条件和剩余误差。

## R17. DAY：实际进行中日报六部分通过

实际读六节拟稿和 [已保存进行中稿](../../24/README.md)，从磁盘比对改动、重新核对全部候选行与 §4 中逐项证据，不是从旧完成标签获得结论。

1. **结论。** 85 个家族记录，含两条仅记重要修订的差额不重复评分；63 标准、19 深入、2 候选后关闭、1 争议。限定核验源，不授完整覆盖、安全、净加速或制品效果。两条 4 分保实际候选后证据关闭的局部，不作正面采用。
2. **来源。** 保留 14 个到期源和实际触发，不扫 Weekly。旧 114 复用为 47 当日公告、45 后日、22 跨日。早段 122 个位置经查漏筛成 51 精确日期身份，40 展开、6 具体排除、1 早稿隔离、4 跨日，另 3 个具名归日，故作者 §4 表为 43 行；18334/18244 是范围/安全抽样，不在 51 内。只用于该采样边界，非全网无遗漏。
3. **候选与冻结。** 新表 85 个精确材料，按家族无重复，日期全是 2025-12-23；真实冻结表零原行，小时窗不变，原 §4 连续保留 4041 字节。老池 47 个皆有处置；正式表与来源链接证据标题逐项相符，早稿事件与本窗新增实质证据分开。
4. **证据与 Books。** 读定点假设、机制、测试对象、压力、反侧和费用，强触发只深入受影响域；四个拟稿问题已在本次实际稿更正（MixKVQ 已观测统计、Affordance RAG 只移除第 3 步、18231 两模型限度、VizDefender 意图推断）。七处实际写后见 R6/R12/R15；4 已有覆盖有具体 owner，73 仅报告（含关闭项和局部修订）、1 暂缓的证据处置与表一致。不需要补写书稿或为复核重存 Books。
5. **缺口。** 早稿四项、无法压入单日的区间、18730 印式争议、受限历史目录及具体制品都附重开条件，不当负命中、覆盖成功或待另一路径绕过。Seed、Kimi、SAM Audio、早会议及后版保真实归属；无仍可执行的来源/证据工作。
6. **复核。** 本次确为同一独核者，当前磁盘仍标进行中，DAY 通过未代 FINAL。当前 V3、限定 `git diff --check`、本地路径和候选对应检查通过。作者最终保存时仅同步三条防御性候选行现有具体命题/可精确的章节引用及当前复核状态，不扩实验、来源或 Books。待作者磁盘全文自读并提供当前 V3/引用/限定 diff，复核实际完成稿。

## R18. FINAL：实际完成稿通过

核验 [实际日报](../../24/README.md) 为 `完成` / `通过`，署名与 DAY 和全部书稿 POST 的独核者相同。作者已实际正式保存、从磁盘全文自读并记录当前 V3、引用及限定差异检查，见[作者 §6](./REPAIR_20261121.md#6-作者正式保存与自读)。我匹配磁盘 SHA-256 `2b21adc99a7509f75e7a9794f472d0a03ce4b4485ad2bd1b1f3626fd0304c5d8`，复读终稿六节并核对 DAY 后限定变化：三条防御性命题没有新增操作细节，两处章节定位有效，状态与复核叙述符合实际；无追加候选、正文机制或结果更改。

再从正式磁盘计算：85 条唯一候选行全部为 2025-12-23 BJT，对应 85 个链接证据小节；两条重要修订不重复评分，旧窗口相同，原候选表为空且原 §4 的连续 4041 字节未改。63 标准、19 深入、2 候选后关闭、1 具体反例争议；七处真实 Books 插位标记仍各唯一，4 已有覆盖、73 仅报告、1 暂缓，无待写或待核。外部限制和争议均留在 §5，不为 Book、正面证据、覆盖通过或全网无遗漏背书。

实际重跑当前单报 V3（1 份 V3）、本地引用与 Markdown 标题锚点检查、限定 `git diff --check`，均通过。机器一致性不替代上述语义验收。至此 2025-12-24 独立日级验收完成，普通待办 0；只可交 root 做最终机械汇总与 State，未改其他日期、月索引、公共规则、脚本、State 或 Git index。
- [19171](https://arxiv.org/html/2512.19171v1) §§3–4：预测器留在 latent、可另用仅解码/重建的 Talker，后者不替前者预测；保训练和另一个模型的计算，潜变量「无损」及潜在多线程不作为已证结论，强于 v1 的不同训练对照不挪用。
- [19219](https://arxiv.org/html/2512.19219v1) §§3.2–3.3/4–5：视觉 span 的 V 与部分 head，而非重量可静态合并的标准 LoRA；adapter FLOPs 非整栈，视觉长度/批形、非独立视觉 span 的 cross-attention 边界要保。
- [19250](https://arxiv.org/html/2512.19250v1) §§2–3：提案、静态/测试验证与编译分责，三个小模型、六种 prompting 策略、11 kernel/376 tests；CPU 单线程 `-O3` 比值不能和不同设备或最佳点合并，sanitizer 只能证受测输入，无通用自动优化许可。
- [19323](https://arxiv.org/html/2512.19323v1) §§2–3：多种周期函数是位置编码实现替代；固定 6+6 层、单 RTX6000 Ada 的翻译对照片段不授长度外推，变换性质不代实际质量/速度。
- [19350](https://arxiv.org/html/2512.19350v1) §§III–IV 必要部分：约 750 图中的真实/自采/公开来源不同；同图中性与带用户方向对照测变化，不能从 VQA 总体判拟合用户，也不从人评/judge 局部对应外推普遍安全。
- [19396](https://arxiv.org/html/2512.19396v1) §§3.2–3.3/4.1–4.3：原成功轨迹经过描述和选择再使用，非原截图或状态真值；区分探索、评判/摘要和动作消费者；劣质 memory 对照可低于无 memory，代价包括收集、维护和版本漂移。
- [19433](https://arxiv.org/html/2512.19433v1) §§3.3–3.4/4.1–4.3：生成模型同一理解端给中段评分，先宽搜再小集合细化；GenEval 553 个 512×512 题、三种 dMLLM，无需另部署 verifier 不等 verifier forward、提前剪误和共同偏差免费。作者算法主成本/测 NFE 不代端到端吞吐。
- [19443](https://arxiv.org/html/2512.19443v1) Methods、Experiments/Table4：先偏置校正再做贪心 maximal independent set，而非全局 maximum 证明。LLaVA-Next-7B 只保 11.2% 时 prefill 5.09×、整项 3.10×，POPE F1 从 86.5 到 84.6；空间邻接取舍是局部定位证据，不授无损和其它模型的整项速度。
- [19605](https://arxiv.org/html/2512.19605v1) §§3.4–3.6、Table1、§7：MMD/KSD、有限投影和解析平均、核和 prior 可分别选，不等同所有情形；单 80GB A100 BF16、ViT-s/8/ImageNette/800 epoch；误差接近、有限投影不足会影响训练动态，算力与非高斯近似仍有开销，不授权大数据扩展。
- [19606](https://arxiv.org/html/2512.19606v1) §§4.1–4.3/5.1–5.5/6.1：先保证配置内存可行再做 trace 拥塞/故障比较，层次模式近似与大规模仿真不得代公开 reference 或四卡 DDP 原测。6.1 图注明 A100 SXM 而正文为 PCIe，实际是单链路软降模拟，硬件倍率和故障恢复不采用。
- [19673](https://arxiv.org/html/2512.19673v1) §§3.1/4/5.1/5.3：共享 unembedding 的内部读出不是 rollout policy；样本仍来自真实旧输出 policy，修改的是代理比值及训练阶段。Qwen3-4B 非思考模式训练支持并且只优化内部层达一定步数会崩；不从 residual 相加推 softmax 独立、通用信用因果或收敛。

原 §9 的 47 个时间限定 ID 与作者当前证据记录逐 ID 对照均有文字落点；不由此冒领全体最终表格或额外早段。18634、18736、19027 的具名旧稿以及 18934、19682 的日期未决按实际效力另列。
