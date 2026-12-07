# 2025-08-25 Daily：作者证据笔记

只读下列命题必要位置。日期、晚发现与覆盖边界见 [SOURCES](SOURCES.md)；独立反馈状态见 [CALIBRATION](CALIBRATION.md)。本轮未运行模型、构建、shader 或作者 benchmark；公开 patch 只支持版本限定的代码判断。

## medRxiv：精确日期与 Books 判断

三份 v1 的 PDF 页脚和 API `date` 保留 `2025-08-24`；归属复查读官方同版 JATS `article-meta/pub-date`。`hwp:start` 位于 `pub-type=epub` 与 `epub-version`，同件两字段相同，是刊方电子发布记录而不是提交、`hwp-created`、`hwp-received` 或之后收录；外层日级节点也写 24。以下换算只归属这个正式电子发布事件，不认定全球最早公开，三个原件均实际取得 HTTP 200。

| 精确 v1 官方 JATS | `epub` 与 `epub-version` 的 `hwp:start` 原字段 | 北京日期/时间 | Books 技术判断（不由本日采用） |
| --- | --- | --- | --- |
| [25334049](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.22.25334049.source.xml) | `2025-08-24T16:20:23-07:00` | `2025-08-25 07:20:23 +08:00` | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 等预算 Pareto 入口](../../../../../books/part-07-agent/82-multi-agent.md#多-agent-拓扑必须先通过-equal-budget-pareto-admission)，同任务切片下分账单 Agent 与结构并行、总 token/延迟成本；多变量实验不补独立机制。 |
| [25334084](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.20.25334084.source.xml) | `2025-08-24T16:44:10-07:00` | `2025-08-25 07:44:10 +08:00` | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 交互披露](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化)，原始题源、模拟人每轮信息权限和证据不可得分账。 |
| [25334087](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.20.25334087.source.xml) | `2025-08-24T17:08:03-07:00` | `2025-08-25 08:08:03 +08:00` | 仅报告：图文对同一模型/条件相互矛盾，已有限确认的 MC 方向不改变 Ch66 披露、回答与判分协议分离；不采用显著性、FR 数字和专有模型优劣。 |

上表只校正本轮作者临时落窗判断，保留全套原日期，不改别人或其他日期文件。若主会话找到本窗更早公开的同版本正文或刊方说明扩展字段并非实际电子发布，仅重开这三个身份的日期判断；不把档案展示日当 BJT 的替代字段。

## 25334049 v1：任务隔离与混合负载

- [当期作者 PDF](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.22.25334049.full.pdf) 首页、Fig. 1–2、Main 的准确率/Token/延迟两侧、Methods 的 Experimental protocol / Statistical analysis。[精确 DOI](https://api.biorxiv.org/details/medrxiv/10.1101/2025.08.22.25334049) `version=1,date=2025-08-24` 与 PDF 页脚相符；DOI 中 08-22 不当发布日期；后来期刊 DOI 不是本版。官方日期级记录不补造时刻。
- 设计增量：单实例共享整个混合任务列表及历史，对比把每个独立任务路由到一个限定工具的 worker、汇总严格结构结果。三类任务采用 retrieval、结构字段提取和数值任务，准确率为大小写及空白归一后的 exact-match。四 checkpoint：GPT-4.1 mini/nano、Llama-2-70B、Qwen3-8B；前两者托管 API，后两者作者用 `8 × H100 80 GB`。单一 seed 42，5/10/20/40/80 tasks，每模型×拓扑×该负载 10 个非重叠批，单 Agent 上限 `10 × N` turns；模型之间硬件和提供方式并不对齐。精度、固定 prompt/output token 长度、服务并发与线上 SLO 为 `Not Disclosed`；这里 batch size 指任务数而不是 GPU 同步 batch。作者从首调到最终 JSON 记墙钟，记总输入+输出 token；准确率用 Welch，时间和 token 用 Wilcoxon rank-sum，按指标分组做 BH 校正。
- 证据：pool 按作者口径，从 5 到 80 项，隔离组 90.6%→65.3%，共享组 73.1%→16.6%，超过 10 项时报 BH 后 `p < 0.01`；隔离组也退化。GPT-4.1 mini 在 80 项约 60k 对 3.9M token，约 65× 是该极端配置的差异，不能跨模型；开权重两模型的共享组大批有提前失败/无 JSON，直接比较 token/时延有失败选择偏差。Main 的低载 mini 延迟反向，不能说隔离总快；绝对延迟单位/聚合方式不进一步归纳，不当线上 SLO。方法只给测试定义，未见各角色等预算、等输入/工具权限、或逐任务单 Agent 串/并行对照。
- 采用边界：分开计已完成任务、失败任务和总费用；跨独立任务的上下文隔离是值得测试的变量。Prompt、历史、工具可见性、执行轮次、编排及失败处理共变，无法识别「多个 Agent」本身或上下文干扰的唯一因果；不是临床可靠性证明、复现或真实负载建议。Ch82 `Evaluation` 已分开任务切片、拓扑和总 token/latency；仅作局部备选证据。

## 25334084 v1：交互证据的可见范围

- [精确 v1 PDF](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.20.25334084.full.pdf) 首页、Methods 的 case 选择 / Patient-System 交互 / 人类对照，Results Fig. 3–4、Table 1–2、Discussion limitations；[精确 DOI](https://api.biorxiv.org/details/medrxiv/10.1101/2025.08.20.25334084) 的 08-24 v1 与页脚互证刊期，不代替上表的 BJT 电子发布日。不读补件无关病例。
- 设计增量：608 个原 SANS 一阶诊断题，区分一次给全材料、患者对话以及患者对话加可查询的客观资料；模型 GPT-4o，以原题答案判，分 MC/FR；人类另以同实验框架只做 8 题。资料没有写在原题的内容不会因为能对话而补齐。按作者报告，MC 三档 89.0/60.9/67.4%，FR 78.4/30.3/61.8%；添加独立资料通道缓解但不恢复静态得分。以六个观测条件各自的评分口径看，不能将有选项与无选项直接视为同一量尺。
- 代价与限制：对话平均多十几至二十余条消息，FR 较长；模型/API 底层硬件、精度、token、并发、线上 SLO 未披露。人类比较只来自单中心十位住院医、八题，不外推临床，也不把消息少认作总成本低。患者模拟行为、信息池、提示、回答形式共同改变；原题缺事实时保留未知，防止把不可得证据同模型没有查询合并。给答案选项、放开证据槽位、启用工具属于不同干预。该评估盲点已被 Ch66「交互任务须保存隐藏需求、披露时点与状态变化」正文覆盖；仅报告这一受限新证据。

## 25334087 v1：在固定题源中分开披露方式与回答格式

- [官方归档 PDF](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.20.25334087.full.pdf)、[官方 JATS](https://www.medrxiv.org/content/medrxiv/early/2025/08/24/2025.08.20.25334087.source.xml) 的 Methods（正文行 63–77）、Fig. 2（p. 5 实际图像）、Results（p. 6 行 124–141）和 Discussion 限制段。官方显示日 08-24，[精确 DOI 记录](https://api.biorxiv.org/details/medrxiv/10.1101/2025.08.20.25334087) 为 v1，精确电子发布见上表。同一作者组的相关工作但与 25334084 用不同 DOI、不同题源与对照；不是相同事件，也不是外部独立复现。
- 从 1,519 道 JAMA Challenge 选出 815 道诊断题，用固定题源做静态 vignette vs Patient+System 交互，并在各自内做 MC vs FR；四个受测 checkpoint，分别 GPT-4o、o1、Llama-3-70B、DeepSeek-R1-distill-Llama3-70B。FR 是另一次 GPT-4o 语义评判，不等独立临床判定；作者报告人类核对会话连贯性，不是人类解题基线。MC 结果里 o1 79.8%→69.1%、GPT-4o 74.5%→51.3%，论文 Fig. 2A 和正文同方向，只支持该受测题源与协议组合的描述性下降。
- **必要统计反证。** Results 行 131–132 把静态 FR 的 Llama-3 写成 `41.4% [32.6%,35.6%]`、DeepSeek-R1 写成 `34.1% [39.9%,42.9%]`，两个点各自在区间外；Fig. 2A 的模型色键却把 `34.1%` 标到 Llama-3，把 `41.4%` 标到 DeepSeek-R1。不能自行调换模型或区间。Methods 声明 Wilson 95% CI、双侧 t 检验；若单格确以 815 为独立二项分母，邻近整数 `337/815`、`278/815` 的 Wilson CI 分别为 `38.02%–44.76%` 和 `30.94%–37.43%`，只作反证计算，不宣称那是作者真实分母或更正值。按同法 `418/815`（约 51.3%）的区间为 `47.86%–54.71%`，也比文中交互 MC 的 `49.8%–52.8%` 宽；没有每格计数/重复记录便不能复算其 CI。Fig. 2A 的组内模型标记含 `ns`，图注对于跨格式的显著性与 Results 的全称表述不能混为所有模型成对比较。固定题源给出配对结构，但 Methods 未说明 t 检验配对单位、重复请求与同题相关的处理或校正范围。没有逐题计数、判分日志和更正图表，不采用任何 FR 数值、区间、排名或全称显著性。未扩大到全文/全附件。
- 执行有多轮模型调用和评判成本；作者仅报 accuracy/消息长度及 CI，不给预算配平的总 token、延迟、硬件、精度、服务并发/SLO。不能把这一结果归因为提示所含资料总量、训练方法或「多 Agent 改善/削弱临床能力」；模拟与题源选择、交互和 MC/FR 判分可混杂。Ch66 已覆盖披露方式 vs harness，故仅报告受限对照。

## #15281 b6258：在 producer 输出时构造归约的中间状态

- 精确 [merge patch](https://github.com/ggml-org/llama.cpp/commit/611f419cff11e4952228162a1c44cb35dff2274a.patch) 中 `ggml_vk_get_device`, `ggml_vk_build_graph`, `ggml_vk_rms_num_partials`, `ggml_vk_rms_norm`, `add.comp` / `multi_add.comp`、`rms_norm_partials.comp`；对照原 PR 说明及 5090/4070 各组 before/after，时间原字段在 [CALIBRATION](CALIBRATION.md#15281按主会话反馈补原字段)。必须区分 PR 描述的 atomic 累加与合并 shader：每 workgroup 把自己的平方和写入**唯一**片段槽，norm 读这些 partials 再归约，不是从全局单一 atomic sum 直接读取。Add 结果仍需写出。dry run 计算按设备对齐的 scratch、执行侧初始化/同步，换取跨 workgroup 处理单条长向量；不会消除归约或 scratch 的读写。
- 旧路径已有按行并行，多行无需为每行再组织 partials；新路径要求 `ggml_nrows(...)==1`、前序 Add 正是 RMSNorm 的输入、设备 subgroup add、fusion 开启、非 Intel。具前后对照的同 `llama-bench` 单吞吐 `-p 0 -n 128 -r 10 -fa 1` 两卡 Vulkan，`ngl=99`；DeepSeek-R1-Distill-Llama-8B Q4_K_M 在 5090 `194.72±0.92→206.97±0.41 tok/s`，4070 `87.14±0.14→88.72±0.13`。保留硬件与模型/精度条件，KV 类型未在表中单列，服务 batch、并发、SLO 不适用该单程序测量。这个 patch 同时改普通 norm 的循环展开；无单独 ablation、端到端服务与质量对照，不归因于融合独立增益，不主张位级数值一致。
- 发布后同窗的 [#15506 精确 patch](https://github.com/ggml-org/llama.cpp/commit/e78cf0d4b1bdbbc2479f11d58ce0c8f51f755875.patch) 删 MoltenVK 对 `multi_add` 的两个 buffer qualifier；历史复现症状来自 [#15498](https://github.com/ggml-org/llama.cpp/issues/15498)，作者只说 NVIDIA 侧未观察到惩罚，没给数字，且不能反证所有驱动/图的退化。结合该纠错及源码，局部深审。Ch49 的窄差额见 [AUTHOR_HANDOFF](AUTHOR_HANDOFF.md#供主会话核验的-books-差额)，不要把 #15506 算作另一种 RMS 算法。

## #15537 b6262：逻辑 head 与合作矩阵物理 tile 解耦

- [merge patch](https://github.com/ggml-org/llama.cpp/commit/c9a24fb93208fbbd3da6d903eb75431bfa97e59e.patch)：`ggml_backend_vk_device_supports_op`, `ggml_vk_flash_attn_coopmat_shmem_support`, `ggml_vk_flash_attn` 及三个 shader 的新尺寸、保护和存储路径；`test-backend-ops.cpp` 扩充 head shapes，仅证明测试条目存在。逻辑 HSK/HSV 允许 8 的倍数，coopmat1 把 Q/K shared-memory 内维对齐至 16 并对额外位置清零；coopmat2 把矩阵形状对齐至 16 并在非对齐 head 时强制走 clamp 装载路径；pipeline key 还包括路径、对齐、累加精度等。K/V 类型、shared-memory 容量、设备扩展、KV 序列对齐仍是限制；标量 shader 已能处理 8 的倍数，不能说 patch 给每个路径都从无到有。
- 作者给出 Stable Diffusion 1.5 的 40/160 head 与 full attention 对照约 2.5×，硬件、精度、形状组合、输入输出长度、batch、重复、评估质量均 `Not Disclosed`，不采用速度数字作结果；合并代码支持的是明确形状边界和额外 padding/clamp、pipeline 专门化成本。没有测量证据就不宣称对齐路径普遍快、全 dtype 验收或 bitwise 一致。和 Ch49 现有 backend legality、layout 与回退不冲突，例子仅报告。

## #15504：公开草案到主线的缓存所有权接口

- [merge patch](https://github.com/ggml-org/llama.cpp/commit/b730706a49e576fb882dc34d9966345778b3ab0b.patch)：`llama_hparams::has_kv`, `llama_memory_i::layer_reuse_cb`, `llama_model::create_memory`, `llama_kv_cache` 的 allocation/map 两阶段及 `llama_kv_cache_iswa`。旧 Gemma-3n 特例在 cache 内，现在模型声明 producer 和 layer reuse，缓存先建实际 producer 槽，再以已有槽建立 alias；要求 donor 已映射，SWA 与非 SWA 的缓存域/过滤依然有要求。Gemma-3n 前 20 层拥有独立 KV，后续按 attention 类型映射；GLM-4.5 路径表述为不为当时未实现的 NextN/MTP 层默认配 KV，不把「不建独立槽」等价成「任何后层都 alias」。
- 前后对照是同一已有架构走原 cache 特例 vs model-owned policy，并非证明新共享机制产生质量/容量收益。无等条件吞吐、质量或 HBM 表，硬件/精度/长度/batch/并发/SLO 均不作推定。维护受益来自分离实现责任，代价是映射身份与过滤必须一致。Ch19「Depth-wise KV Sharing 是 Model Contract，不是 Runtime Eviction」已有 producer/layout/reader、映射正确性和 fallback；本分支为版本化实现例，不另造通用论点，不建议改书。

## #15526 b6261：恢复某后端的支持声明，不是全栈通过

- 精确 [#15526 patch](https://github.com/ggml-org/llama.cpp/commit/a9c6ffcbfacee092bfaaa400306fceda18199737.patch) 只从 `ggml_backend_vk_device_supports_op` 的 Conv2D 分支删 Apple vendor 排除，保持 F16/F32 权重/相应 F32 输入与输出（按 `src[0]` / `src[1]` 的实际检查）及 contiguous 谓词。对比旧路径因 pipeline 构建失败而禁用；作者将解除原因归于 [MoltenVK 1.4.0](https://github.com/KhronosGroup/MoltenVK/releases/tag/v1.4.0)（本身发布于 BJT 08-20），原 release notes 未给 llama.cpp 测量或证明早版本也修。代码未加可见最小版本 guard，旧环境/实际运行需另验；不把上游发布、当前支持宣称和实机结果混为一项。是实际兼容性矩阵变化因而深入受影响条件，分数只反映局部版本价值，不含未经报告的收益；没有性能/质量对照，SLO 不适用。Ch49 的 backend build→dispatch→运行验收已有原则，仅为版本事实。
