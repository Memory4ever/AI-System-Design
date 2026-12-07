# Daily Research — 2025-04-30

**规范：** V3
**窗口：** 2025-04-29 ～ 2025-04-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:51:24+08:00

## 1. 结论

本窗单份 Tuesday 29 正常 arXiv 公告。[整日独立验收通过](../_sources/daily-20250430/INDEPENDENT.md#整日独立验收)。14 个家族均有独立处置：4 项深入、10 项标准，含两项不重复评分的实质修订；12 项仅报告、2 项已有覆盖，未写 Books。Qwen3 双模式需分模板、解释器和生成预算；OpenVLA-OFT、RMSProp 分别补部署反例与理论边界。来源限制见 §5，不据此宣称无遗漏。

## 2. 来源覆盖

[原件和停止位置](../_sources/daily-20250430/SOURCES.md)；[原榜、筛选与时间反例](../_sources/daily-20250430/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 04-30 邻后实档；官方 RSS 重新按北京时间筛窗。 | 已检查 | GPT-4o 回滚解释正文是北京 04-30 02:00；不赋实际回滚动作时分。 |
| SRC-ANTHROPIC | Research／News／Engineering 实取夹界；核 publishedOn、正文身份。 | 已检查 | 限可见原件；政策署函和技术发布不混时钟。 |
| SRC-GOOGLE-AI | 四月 Blog 与 DeepMind Publications p2 夹界，唯一 Phonemes 官卡有同家族 2024 v1。 | 受阻 | 仅 Google Research Pubs 日级档不足，年榜不能替代。 |
| SRC-META-AI | 邻后 Research 根、Publications p8，LlamaCon、App、防护卡、PDF 及代码时钟分别实核。 | 受阻 | FAIR 根缺当窗日级；LlamaFirewall 同身份卡差一日，技术早版未证。 |
| SRC-QWEN | Qwen3 原始官文及 MoE/dense 固定资产。 | 已检查 | 本窗官文为北京时间 04:00；提交与公开时间分开。 |
| SRC-DEEPSEEK | 官方动态与 API 更新当日新取，分别以相邻发布夹界。 | 已检查 | 限现可见公开入口。 |
| SRC-MOONSHOT | 平台 Blog，Thinking 和 Instruct 两个具名资产提交。 | 已检查 | 两资产窗内 0 提交；Kimi-VL GitHub 补路配额用尽，该补路不作零。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 解除后才定点重复。 |
| SRC-ZAI | Research、Release Notes、历史近档及两个具名 GLM 发布分支。 | 受阻 | 两个固定分支窗内无提交；本窗历史日级目录不足，不作组织零命中。 |
| SRC-BYTEDANCE-SEED | 论文 token40、Blog token0 实得 19 和 17 条，转换后夹界。 | 已检查 | Triton-distributed 已取论文，GitHub 补路 403，不宣称核代码或以卡定首发。 |
| SRC-BAIDU-ERNIE | 技术入口、06-30 历史定位、04-25 Turbo 具名线索和定窗 repo 补路。 | 受阻 | repo 403，仍需当窗带日目录或具名官方正文，不作零命中。 |
| SRC-XIAOMI-MIMO | 官方项目发布项与开源工件创建时钟。 | 不适用 | 该注册线首发均落北京 04-30，不外推小米其他研究。 |
| SRC-MINIMAX | 英文、中文、Agent 当前入口及 MiniMax-01 定窗 repo 补路。 | 受阻 | 历史定位仅 2026、repo 403；需当窗带日目录或具名正文。 |
| SRC-ARXIV | 690 New／85 Cross／519 Replacement，三个当窗等字节原档；检索/系统补检、六组具名修订已定点。 | 已检查 | 非作者已核后批、#575、具名信号及分层样本；不作原榜逐条全文审。 |
| SRC-LLAMA-CPP | Qwen3 触发，核 #12828、#13178、#13189 原帖与合入。 | 已检查 | 有一个特定解释器反例；不推广所有前端，不采窗外修复。 |
| SRC-OPENREVIEW | #429 R-Sparse 具名 forum 为验证页；另外实读 ICLR 自有正式 PDF 比差。 | 受阻 | 同技术家族，会议件没有可用首公开日；不晋级或重试。 |
| 表外：[LlamaCon](https://ai.meta.com/blog/llamacon-llama-news/) | 具名总公告、API 预览与 App 分开核，原件见来源档。 | 已检查 | 不用会务时钟替官文，也不把预览当正式服务。 |
| 表外：[NAACL](https://aclanthology.org/2025.naacl-long.599/) | 具名 Phonemes 同族核对，原件见来源档。 | 已检查 | 收录时间不重记同一机制的首发。 |
| 表外：[KEIR](https://keir-ecir2025.github.io/) | #575 具名会程与出版方的在线日期核对。 | 已检查 | 会程无早版正文，晚出章节不补本窗技术证据。 |

## 3. 候选与判断

以下含 12 项当窗候选和两项不重复评分的实质修订，均已独立复核；验收范围见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen3 官文](https://qwenlm.github.io/blog/qwen3/) | 2025-04-29T04:00:00+08:00 | 同权重联合后训练双模式及可消费的模板协议，3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch56 已分 mode/effort、停止与预算；新增为本模型实际模板，不是通用能力或预算估计 |
| [VCBench v1](https://arxiv.org/html/2504.18589v1) | 2025-04-29 | 显式多图视觉依赖及同题拼图条件的评估反侧，2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已分输入条件与读取/推理；合图对照仍混布局、像素与编码 |
| [Mem0 v1](https://arxiv.org/html/2504.19413v1) | 2025-04-29 | 长期会话记忆的提取、冲突更新与关系图分支，2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch77 已管派生记忆与原证据；该构建/读取账不能归为单一组件或生产结论 |
| [Bullet v1](https://arxiv.org/html/2504.19516v1) | 2025-04-29 | 同卡异步阶段与性能估计驱动的资源份额，2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch55 已覆盖同卡阶段队列、stream 与动态份额；保该原型画像与对照限定 |
| [GVPO v1](https://arxiv.org/html/2504.19599v1) | 2025-04-29 | KL 目标的隐式奖励差与采样支持的理论分界，3 + 1 + 2 = 6 | 标准完成 | 仅报告：Ch33 已分同题中心化与参数优化；方差目标及支持条件有别，但 v1 无训练实验 |
| [semi-PD v1](https://arxiv.org/html/2504.19867v1) | 2025-04-29 | 阶段 compute 分工与统一权重/KV 存储，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 共驻与分离](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)已有该 v1 的常驻状态、原子分配与计划换 worker |
| [SwiftMoE v1](https://arxiv.org/html/2504.19925v1) | 2025-04-29 | 固定 optimizer shard、按 step 变更专家副本与更新回传，2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 参数复制域](../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner)已有该 v1 的 owner、当前梯度和下一步权重映射 |
| [PARD v1](https://arxiv.org/html/2504.18583v1) | 2025-04-29 | 占位符解开草稿预测依赖，条件丢弃减轻适配训练，2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch48 已分并行槽和 verifier；有界训练预算对照不改验证合同 |
| [SCoT v1](https://arxiv.org/html/2504.19095v1) | 2025-04-29 | 选择整条草稿并拒全组时回原模型重想，2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch56 已分追加、升档与答案验收；选稿器不能认证正确 |
| [Triton-distributed v1](https://arxiv.org/html/2504.19442v1) | 2025-04-29 | 将 signal wait 与下游 tile load 间的依赖交给编译器表达，3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch36 已分 tile 编译、数据可见与跨队列依赖；两原语是实现例 |
| [NORA v1](https://arxiv.org/html/2504.19854v1) | 2025-04-29 | 小 VLM 接离散动作词表，动作块有仿真/实机反侧，2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch26 已分动作块与实际控制；保受测本体反例，不转成部署规则 |
| [Reconstructing Context v1](https://arxiv.org/html/2504.19754v1) | 2025-04-29 | #575，晚切排序反例，2 + 1 + 2 = 5 | 标准完成 | 仅报告：保固定协议反例；Ch76 已分编码顺序与排序接口，不改索引机制 |
| [OpenVLA-OFT v2](https://arxiv.org/html/2502.19645v2#S5.T2) | 2025-04-29 | #1070 重要修订，新增去噪步数与成功率配对及合训、实体数据对照；相对 [v1](https://arxiv.org/abs/2502.19645v1)，不重复评分 | 深入完成 | 仅报告：Ch26 已分求解预算、质量和闭环时钟；本版补具体配置的反侧，不提供通用步数 |
| [RMSProp 收敛 v5](https://arxiv.org/html/2402.00389v5#Thmtheorem1) | 2025-04-29 | #1235 重要修订，将同一目标上界首项的噪声因子改为逐坐标上界之和；相对 [v4](https://arxiv.org/html/2402.00389v4#Thmtheorem1)，不重复评分 | 深入完成 | 仅报告：Ch28 已分坐标统计与更新规则，本版不提供优化器替换或通用步长证据 |

## 4. 证据与知识整合

[固定版本、对照和确切读深](../_sources/daily-20250430/EVIDENCE.md)。

### [Qwen3 官文](https://qwenlm.github.io/blog/qwen3/)

官文四阶段区分长 CoT 冷启动、推理 RL、模式融合、通用 RL。固定首发配置中硬开关在模板层写入空 think 段，软指令、生成 token 上限和服务预算不是同一机制。MoE 配置为 128 experts、每 token 选 8；235B 总量与 22B 激活不等同权重驻留或服务时延。发布事实只用本窗原文与固定工件。另见同窗 [llama.cpp #13178](https://github.com/ggml-org/llama.cpp/issues/13178)：b5217 能进入模型 warm-up，模板逆序切片却解析失败并回退 ChatML；这是特定前端的兼容反例，不是模型推理消失，未运行或采用后续修补。

### [VCBench v1](https://arxiv.org/html/2504.18589v1)

1,720 题、6,697 图。v1 Table 2 所列模型的多图总体均分最高 49.77%；摘要称测 26 个，§4.1 写 21，表中实列 23 个模型（不含人类、随机），不合并人口口径。同题单图条件把多幅内容和文字拼成一张，不是删图；平均 +42.3% 为相对改进，LLaVA-Interleave-7B 从 35.47 到 29.24（相对 -17.6%）。布局与编码同时变化，不能从这个对照单独归因于多图推理。

### [Mem0 v1](https://arxiv.org/html/2504.19413v1)

从长对话提取候选，再同已有记忆比较以新增、更新、删除或不改，图分支记录实体/关系。LOCOMO 基础 Mem0 的 p95 分别为搜索 0.200 s、总响应 1.440 s；图变体总响应为 2.590 s。Full-context 的裁判分更高而总 p95 为 17.117 s；手工导出记忆的 OpenAI 行不执行同样的在线检索。建库和维护成本不在上述读时。

### [Bullet v1](https://arxiv.org/html/2504.19516v1)

分别调度 prefill 并在层边界让出，decode 按步执行，用预建的 SM 份额 stream 与时长估计协调。108 SM 的 A100 PCIe 80 GB 对照中，相对 SGLang-1024 的吞吐为平均 1.09 倍、最高 1.20 倍；无调度的并跑可伤 TPOT，估计模型也有误差，不能推为共享带宽隔离或生产硬 SLO。

### [GVPO v1](https://arxiv.org/html/2504.19599v1)

目标是同题 `β log(π/πref) − r` 的方差，消去题级加性常数。固定目标且采样覆盖 reference 支持时，理想分布上的零方差可锁定 KL 最优分布；有限组、截断支持和神经参数优化不继承这个保证。精确 v1 无训练实验。

### [semi-PD v1](https://arxiv.org/html/2504.19867v1)

同卡进程分配 SM、常驻进程持有权重和分页 KV；跨进程先原子分配页，计划更换 worker 时在安全迭代点接续。同布局要求及共享争用仍在。DeepSeek-V3 / MATH-500 可有 P90 TTFT 反退，不与 Llama 的到达率/SLO 结果合并。

### [SwiftMoE v1](https://arxiv.org/html/2504.19925v1)

固定 optimizer owner，把本步梯度归约与下步专家权重发布分开；重用更新通信不等换位成本为零。16 张 A100、125M GPT-Small 达验证 loss 4.0 比 DeepSpeed 少 30.5% 时间、比高频 FlexMoE 少 25.9%，含 token drop 与迭代数差额，不推广到任意模型。

### [PARD v1](https://arxiv.org/html/2504.18583v1)

草稿后续槽只读已提交前缀与占位符；目标验证职责不变。条件丢弃要保留有效位置所需 KV，Fig. 6 的选值为 `r=0.7, r_min=0.2`，更低会退步。vLLM batch 1–16 的 1.17–3.06 倍来自逐设置选择草稿长度，不是固定配置或高并发服务保证。

### [SCoT v1](https://arxiv.org/html/2504.19095v1)

LoRA 选稿器对五条完整思路择一，或拒全组并让原目标模型重想。GSM8K 的 500 题中 50 题全错，适配选择器只能识别约一半；Table 1 是 thinking latency，1 张和 4 张 A100 PCIe 40 GB 分属不同角色。不是 token rejection sampling 或等卡数端到端比较。

### [Triton-distributed v1](https://arxiv.org/html/2504.19442v1)

跨节点 AllGather GEMM 用 `wait` 的 token 经 `consume_token` 接到 tile load，表达消费依赖而不替代数据可见、版本和共享资源。§3.8 的 autotune 还要整轮重置信号并汇总各 rank。Fig. 16 的 64 卡 AllToAll Dispatch 不及 DeepEP，且传输、节点内路径及 buffer 不同；只报告特定原语和实验，不再平行改写 Ch36。

### [NORA v1](https://arxiv.org/html/2504.19854v1)

基础模型把 FAST+ 动作词项接进 next-token 训练，单帧、chunk 1；长版本另训。NORA-Long 在 LIBERO 的均值/Long 为 87.9%/74.6%；三项定点 WidowX 实机测试中，执行全五步曾碰撞，改为只执行首步仍有多目标任务成功率 0%。不同协议不足以证明控制频率因果；模型动作生成不是实机控制验收。

### [Reconstructing Context v1](https://arxiv.org/html/2504.19754v1)

Table 3 在 NFCorpus、BGE-M3、固定 512 字符窗下，先切后编与先编后 pool 的文档 NDCG@5 分别为 0.246、0.070；同表 Jina-V3 方向相反。Table 5 的同一 NFCorpus 子集对照中，contextual 路径另有生成补文、BM25/dense 融合和重排，不是切分消融或答案质量证明。[具体证据](../_sources/daily-20250430/EVIDENCE.md#reconstructing-context-v1)。

### [OpenVLA-OFT v2](https://arxiv.org/html/2502.19645v2#S5.T2)

Table II 新增保持训练 50 步、在测试改变 DDIM 步数的配对。50→1 步的 A100 动作生成延迟从 1.9070 s 到 0.0731 s，但 LIBERO-Long 成功率从 91.1% 到 0.0%；同表 Cont-L1 为 0.0729 s、90.7%。这不是实机端到端控制时钟或所有单步模型的反证。附录的多 suite 合训、FiLM 对照与 BridgeData V2 受测子集另记在[修订证据](../_sources/daily-20250430/EVIDENCE.md#openvla-oft-v2-实质修订)。

### [RMSProp 收敛 v5](https://arxiv.org/html/2402.00389v5#Thmtheorem1)

在光滑、条件无偏、逐坐标方差有界及指定初始化下，Theorem 1 的平均期望梯度 `ℓ₁` 上界首项由 v4 的 `d^(1/2)·√(2F‖σ‖₂/γ)/T^(1/4)` 改为 v5 的 `d^(1/4)·√(2F‖σ‖₁/γ)/T^(1/4)`。各坐标噪声上界同幅时两者可相等；Eq. (4) 的 `F` 仍含 `‖σ‖₂`，第二项仍是 `4F√d/(γ√T)`，不是维度无关的上界。GPT-2 的 100 batch 梯度聚合看的是范数比，不演示逐坐标噪声或实测优于 SGD。详见[修订差分](../_sources/daily-20250430/EVIDENCE.md#rmsprop-v5-理论修订)。

## 5. 缺口与下一步

- 本窗终态保留项：[R-Sparse](../_sources/daily-20250430/DISCOVERY.md#主题补检与第二批准入)需官方首公开日或本窗实质版本差；[LlamaFirewall](../_sources/daily-20250430/DISCOVERY.md#meta-原件的时钟与范围)需权威首发字段或同期同身份技术正文。已知后出正文、准备提交、图件回放时间不能补这些判断。
- 本窗终态保留项：Google Research Pubs、FAIR、Z.ai、ERNIE、MiniMax 需本窗带日历史目录或具名官方原件；混元仅在用户解除暂停后定点恢复；GitHub REST 的四个具名补路配额 0，若之后出现需查的精确工件，只重开相应仓和本窗。详见[来源记录](../_sources/daily-20250430/SOURCES.md#本窗实际触发与非重叠补证)。上述保留项不用于正面证据，不进入 Books，不支撑无遗漏或安全/性能保证。

## 6. 复核

复核者：主会话（非本日报与证据作者），首批 Books 比差复用 Euclid 的独立复核。

结论：通过

[整日独立验收](../_sources/daily-20250430/INDEPENDENT.md#整日独立验收)覆盖北京时间 2025-04-29 的实际公告与注册来源范围。非作者已回读 VCBench 的人口修文、后批四项、#575 的准入和标准证据，以及 RMSProp 两版首项和保留的第二项；另核具名修订、来源停点与代表排除。14 项均有独立处置，无 Books 写入。§5 的保留项不构成正面证据或无遗漏声明。
