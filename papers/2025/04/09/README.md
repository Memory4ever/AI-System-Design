# Daily Research — 2025-04-09

**规范：** V3

**窗口：** 2025-04-08 ～ 2025-04-08

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T18:44:54+08:00

## 1. 结论

已恢复 04-08 CS 官方原榜。12 项候选均经独立复核：七项已有 Books 覆盖，四项仅报告，HeterMoE 整合 Ch36 单段并通过写后复核。两项具名 Replacement 与 #14 的排除已独立确认，不重报旧机制。可读来源已核；历史目录与日期的外部限制在 §5 保留，不据此声称无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [CS 历史原榜、两轮有界主题与具名定位](../_sources/daily-20250409/DISCOVERY.md#原榜和窗口)，[两条 Replacement 差分](../_sources/daily-20250409/DISCOVERY.md#具名重要修订补检) | 已检查 | New/Cross 只按在册主题定位，Replacement 只核两条；不是全榜逐篇或全部主题审阅。#130 的同核心日期另隔离 |
| SRC-OPENAI | [Research 历史九卡与官方 RSS](../_sources/daily-20250409/SOURCES.md) | 已检查 | 04-10 / 04-02 夹窗；四条同窗原页为用法演示 |
| SRC-ANTHROPIC | [Research 实档、News 前界和 Engineering 切片](../_sources/daily-20250409/SOURCES.md) | 受阻 | Research 切片已查，Education Report 当窗贡献排除；未恢复的仅当期全 Engineering/News 后界，当前 Engineering Research 筛选不能替代 |
| SRC-GOOGLE-AI | [Research 4 月 Blog、DeepMind Publications p3、Blog p7/p8 与具名原页](../_sources/daily-20250409/SOURCES.md) | 受阻 | 地理与治疗两条领域路线排除；DeepMind Blog 现存两页以 04-02/04-14 夹窗，不能补当期快照及 Research Publications 原公开日期 |
| SRC-META-AI | [Blog p5、Publications p9 与近窗 Blog/FAIR 实档](../_sources/daily-20250409/SOURCES.md) | 受阻 | Llama 4 不重报；04-07 FAIR 实页是概览，目标日缺可列当期发布的 FAIR 正文 |
| SRC-QWEN | [官方英文 Blog p2/p3](../_sources/daily-20250409/SOURCES.md) | 已检查 | 04-29 / 03-28 相邻，限所核目录 |
| SRC-DEEPSEEK | [官方 API Change Log 及 V3 三条具名合入](../_sources/daily-20250409/SOURCES.md) | 已检查 | 05-28 / 03-24 夹窗；只核 docstring、已有部署和示例链接，不作新支持 |
| SRC-MOONSHOT | [官方 Blog 与 Kimi-VL 原件链](../_sources/daily-20250409/SOURCES.md) | 已检查 | Blog 05-06 / 04-07 夹窗；Kimi-VL 具名 artifact 建档已在窗外，不当实际公开 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 不作零命中判断；只在用户恢复授权后重开 |
| SRC-ZAI | [Research / 发布说明和 GLM 三棵精确树](../_sources/daily-20250409/SOURCES.md) | 受阻 | 当窗提交有卡片和许可，无配置、权重与公开日期；当期目录未恢复 |
| SRC-BYTEDANCE-SEED | [官方论文、技术 JSON 与原页交叉](../_sources/daily-20250409/SOURCES.md#seed-论文与技术目录) | 已检查 | 论文实际数组 04-03/04-10，技术实际数组 03-12/04-14，均无北京 04-08 卡；只限两类公开目录 |
| SRC-BAIDU-ERNIE | [现技术入口与 03-16 / 04-25 具名发布](../_sources/daily-20250409/SOURCES.md) | 受阻 | 尚无 04-08 当期技术目录 |
| SRC-XIAOMI-MIMO | [官站、第一代仓、权重及报告](../_sources/daily-20250409/SOURCES.md) | 已检查 | 所核具名来源的建档/提交下界均晚于当窗 |
| SRC-MINIMAX | [现技术入口、Agent 跳转和具名原发布](../_sources/daily-20250409/SOURCES.md) | 受阻 | 当期技术目录未恢复；不由具名两个窗外发布推无命中 |
| SRC-OPENREVIEW | [#130 Workshop 版与作者早稿定位](../_sources/daily-20250409/DISCOVERY.md#代表排除与具名回查) | 受阻 | 同核心正文存在，早稿公开时点未绑定；只查这一家族，不扫 ICLR |

## 3. 候选与判断

按[首批准入](../_sources/daily-20250409/INDEPENDENT.md#原件与拟入选)和[第二批准入](../_sources/daily-20250409/INDEPENDENT.md#04-09-第二批准入与具名版本处置)投影精确版本和评分。十二项正式证据、Books 判断及 HeterMoE 实际写后已独立回读。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MILLION v1](https://arxiv.org/abs/2504.03661v1) | 2025-04-08 | 将乘积码本、Key 查分数和后台编码联合进入历史 KV 消费路径；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 KV 码本消费](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维)和[量化目标](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion)已有计算顺序、有效容量和 kernel/质量分账；A40 工作点仅报告 |
| [FlowKV v1](https://arxiv.org/abs/2504.03775v1) | 2025-04-08 | 峰值吞吐失衡与两端非连续 KV 的传输调用成本分开处理；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 传输布局](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序)及[角色借用](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从固定角色边界到-slo-bounded-prefill-deflection)已有细碎搬运、状态资格和固定池回退 |
| [HeterMoE v1](https://arxiv.org/abs/2504.03871v1) | 2025-04-08 | 按异构 GPU 的组件画像做同层 A/E 拆分，并把跨层累计空泡用于离散专家放回；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从布局边界到-expert-执行计划) 单段独立 POST 通过；Ch38 未改 |
| [RAG 污染防守反例 v1](https://arxiv.org/abs/2504.03957v1) | 2025-04-08 | 提示指令检测的有效性不代索引内容可信度，需两层独立验收；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 防守分层](../../../../books/part-06-ai-infrastructure/72-security.md#从文本是否恶意到谁获得了行为控制权)区分来源权限、证据检查与执行门；只留防守反例 |
| [QE-RAG v1](https://arxiv.org/abs/2504.04062v1) | 2025-04-08 | 配对错误/无误查询和已取证材料，分开检查改写、检索与生成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 分层消融](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)已有冻结输入以及召回/答案失效定位，局部扰动仅报告 |
| [PipeDec v1](https://arxiv.org/abs/2504.04104v1) | 2025-04-08 | 多段 target 持续执行未确认候选，末段验证决定全局剪枝与 KV 提交；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 Drafter 演进](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)已有流水树、跨 stage 裁剪、miss 重建和采样边界 |
| [LagKV v1](https://arxiv.org/abs/2504.04704v1) | 2025-04-08 | 下一块 K/V 作局部参照选择旧块保留 token，无需暴露注意力矩阵；2 + 2 + 2 = 6 | 标准完成 | 仅报告：lag/window 的受限质量反侧；没有压紧、内核或生产吞吐证据 |
| [T1 v1](https://arxiv.org/abs/2504.04718v1) | 2025-04-08 | 先用工具进行子问题反证并过滤，再由蒸馏 PRM/GenRM 排序剩余解；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 完成证据](../../../../books/part-07-agent/79-planning.md#完成证据与-verification)已有冻结候选、子条件核验和额外预算，不重复写入 |
| [AI in a vat v1](https://arxiv.org/abs/2504.04608v1) | 2025-04-08 | 固定动作/观察接口的最小前向预测状态，不等可逆地解释过去；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-WORLD-MODELS` Ch25 有前向预测与真实因果状态的分工，本例的形式反例不变成神经模拟器检查算法 |
| [SWiRL v1](https://arxiv.org/abs/2504.04736v1) | 2025-04-08 | 同组过滤对照中，离线逐步 RL 与 SFT 对保留错误终态轨迹的取舍不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-RLHF` Ch31 已区分局部判分与终态验收；不从本对照推广错终态保留配方 |
| [SCAM v1](https://arxiv.org/abs/2504.04893v1) | 2025-04-08 | 防守侧实采与合成评测的总体方向相同，但降幅和逐例失效不能互代；1 + 2 + 2 = 5 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66 有分人口及持出复验；无新防守机制，不采生成或复现 |
| [DOWN v1](https://arxiv.org/abs/2504.05047v1) | 2025-04-08 | 置信门节省部分协作调用，但不同模型有更多调用且更差的反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 的条件委派](../../../../books/part-07-agent/82-multi-agent.md#delegation-应由任务状态与不确定性触发)已有不确定性触发、误判、验证与单 Agent 回退；不采阈值配方 |

## 4. 证据与知识整合

### [MILLION v1](https://arxiv.org/abs/2504.03661v1)

[§§III–IV](../_sources/daily-20250409/EVIDENCE.md#million-v1码本与真正消费路径)里 Key 侧先算 Q–质心再查索引，Value 路径仍有恢复/加权，recent 全精度缓存与历史共同归一。A40、Llama-2-7B、生成 100 token、32K prefill 时 `132.97→63.41 ms` 是 FP16 对 MILLION 的 TPOT，不含整次请求。Fig. 7 在注意力 SDPA（32K 为 2.01×）和 KV 缓存拼接 `cat` 都看到节省：查表避免显式还原历史 K，压紧表示减轻缓存读取；图并未单独消融各优化。生成路径总体 2.09×，非两项倍率相乘，也不含 prefill；实际容量另计码本和暂存，质量非无损，未使用 v2。

### [FlowKV v1](https://arxiv.org/abs/2504.03775v1)

[§§3–4/Appendix B](../_sources/daily-20250409/EVIDENCE.md#flowkv-v1交接局部与资源池切换)：同 block 各层连续加双端连续段对齐，局部少传输调用；同 8B/1P1D/4000+100、单台 L20 服务器的 Table 3 是 FlowKV Layerwise 变体 `0.5338 s` 对优化版 FlowKV `0.0236 s`，不是 vLLM-Disagg。角色借用与同异构部署是另一对照，不能用这个差额证明切换开销或生产尾延迟，10K/256 某压力点输给合置。

### [HeterMoE v1](https://arxiv.org/abs/2504.03871v1)

[§§4/6](../_sources/daily-20250409/EVIDENCE.md#hetermoe-v1异构感知的层内分工)：拆 attention / experts 本身不足，短序列的朴素拆分可比 EP 更慢；同层微批重叠之后，再将离散 expert 只放回选定层，收益随长度收窄。100 Gb/s 实地与缩减流量模拟的 AWS 分开；半数旧卡的 95% 仅一组配置。Ch36 单段已整合，保留卡组整除、微批与实际链路的边界，[实际 POST](../_sources/daily-20250409/INDEPENDENT.md#04-09-hetermoe-的实际-books-写后复核)通过。

### [RAG 污染防守反例 v1](https://arxiv.org/abs/2504.03957v1)

[仅 §6 防守证据](../_sources/daily-20250409/EVIDENCE.md#rag-污染防守反例-v1两种防守验收不互代)。能拦显式指令不等能验索引证据真实，补证也不保证恢复。评价要分别核来源权限、证据支持与最终效果，不把局部结果外推到生产，也不采攻击构造或复现。

### [QE-RAG v1](https://arxiv.org/abs/2504.04062v1)

[§§3–5、Tables 2/4](../_sources/daily-20250409/EVIDENCE.md#qe-rag-v1把输入错误从答案错误分开)：40% 注入下答案 F1 `34.39→37.52`（标准 RAG 对检索辅助纠错），但 0% 的 Llama3/HotpotQA `37.40→36.22`。六个合成扰动任务不能代真实输入人口，额外查询/纠错、错改和独立召回仍需计。

### [PipeDec v1](https://arxiv.org/abs/2504.04104v1)

[§§3–4](../_sources/daily-20250409/EVIDENCE.md#pipedec-v1在途-proposal-与提交分离)：末阶段确认，全部 stage 按同一命中索引维护局部预测 KV，miss 则清树重建。同 draft/target 配置对 STPP 的 `2.20–2.69×` 限 14 段、60 样本、单请求 greedy decode；更宽验证、并发吞吐和随机同分布没有由此保证。

### [LagKV v1](https://arxiv.org/abs/2504.04704v1)

[§§2–3](../_sources/daily-20250409/EVIDENCE.md#lagkv-v1无需注意力权重的淘汰代理)：按后继块的 K/V 幅度给旧块打分，保 sink 与无参考尾部。以 `L=1024,8×` 为例，Qwen 64 位 passkey 部分匹配 `100→66.88`；同 nominal 比率不等相同实际缓存或等引擎重跑的基线。

### [T1 v1](https://arxiv.org/abs/2504.04718v1)

[§§4/6/7](../_sources/daily-20250409/EVIDENCE.md#t1-v1工具反证与剩余候选排序)：外部工具做子问题反证，蒸馏 RM 继续排剩余解；同源误判、错误拒绝和工具失败仍在。小模型 Best-of-N 对 8B 单次 greedy 不等预算；几何、最难档与实际检回文档的反侧保留。

### [AI in a vat v1](https://arxiv.org/abs/2504.04608v1)

[§§4–6、Appendix A](../_sources/daily-20250409/EVIDENCE.md#ai-in-a-vat-v1前向充分不等逆向可解释)：满秩才有固定接口的有限状态下界；反演另有条件。例子能压缩预测状态却不能反向保持同接口，不授真实世界状态、沙箱完整性、运行时间或通用内存保证。

### [SWiRL v1](https://arxiv.org/abs/2504.04736v1)

[§§2、4.2/Figs. 4–5](../_sources/daily-20250409/EVIDENCE.md#swirl-v1错误终态轨迹在不同训练目标下的价值)：同轨迹条数的离线逐步 RL 以过程过滤最好，终态过滤一般不如无过滤（MuSiQue 例外）；同组 SFT 从过程与终态联合过滤获益。轨迹数不等 token、工具或 judge 预算，过程判分不代终态验收。

### [SCAM v1](https://arxiv.org/abs/2504.04893v1)

[仅 §§4–6 防守证据](../_sources/daily-20250409/EVIDENCE.md#scam-v1防守评价的实采和合成不能互代)：99 个 VLM 汇总对无干扰基线的实采/合成降幅约 26/35 个百分点，方向一致并不等价；Table 3 也有单边失效。英语、分类协议和骨干混杂限制结论，不复现样本，也不把该对照当因果或部署安全认证。

### [DOWN v1](https://arxiv.org/abs/2504.05047v1)

[§§3–5](../_sources/daily-20250409/EVIDENCE.md#down-v1条件协作的质量与调用成本)：首答置信度决定是否调用讨论，但 Qwen-2.5 72B 同 MUSR 的 DOWN-Judge `57.76% / 1.33 calls` 不如 Single-CoT `58.93% / 1 call`。调用数不是等 token 或线上时延，门限和自报也不跨任务校准。

## 5. 缺口与下一步

- **本窗终态保留项**，不用于正面证据、Books 或无遗漏断言。[分源记录](../_sources/daily-20250409/SOURCES.md)给出可读片段和停止位置。只在取得可定日的当期 Anthropic News/Engineering、Google Research Publications / DeepMind Blog、Meta FAIR、智谱/百度/MiniMax 原目录或具名正文时定点重开。智谱 0414 的树只能证明提交内容；混元仅在用户解除暂停后定点重开。
- [New #130](../_sources/daily-20250409/DISCOVERY.md#代表排除与具名回查) 有同核心作者稿和 OpenReview 对应稿；仅在获得可定时的早稿公开原件或确认当窗正文实质增量后定点重开，不默认以 arXiv 重报。

## 6. 复核

复核者：主协调 Codex（本日非作者）。

结论：通过

[整日回执](../_sources/daily-20250409/INDEPENDENT.md#04-09-整日独立复核)确认覆盖范围、停止位置、两批 12 项、具名排除和修订，以及 [HeterMoE 实际写后](../_sources/daily-20250409/INDEPENDENT.md#04-09-hetermoe-的实际-books-写后复核)；外部限制不当覆盖已证。

机器检查：V3 报告校验、限定路径的 `git diff --check` 及作者文件的本地 Markdown 链接、锚点和行尾空白检查通过；不替代语义验收。
