# Daily Research — 2025-04-04

**规范：** V3
**窗口：** 2025-04-03 ～ 2025-04-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:50:48+08:00

## 1. 结论

已恢复官方 CS 原榜：417 New、40 Cross、275 Replacement，共 732 个去重榜项，不是候选分母。17 个家族全部完成独立证据与 Books 复核（11 标准、6 深入）：2 已有覆盖、14 仅报告、1 实际整合。Slow-Fast 在 Ch23 的唯一一段通过独立 PRE 和实际 POST。PaperBench 与 Meta 的 Multi-Token Attention 都归 [04-03 报告](../03/README.md)的北京时间 04-02，本次不重复。取得的来源只支持各行限定范围，未恢复部分见终态保留项。

C2R 把共选从部署布局推进到模型路由，但通信数字仍是节省投影。Slow-Fast 把压缩总览和文本按需读取的逐帧特征放在同一层，仍需算视觉编码和特征驻留。#12722 的当窗合入与 `b5030` 是同一补丁；出现 NaN 的路径不能当作有效提速基线，不倒填后续调参 #12767。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实际 XML 1434 条解析，转换北京时间后本窗 0；PaperBench 归 04-02 | 已检查 | 仅指该 RSS 文件，不作全源零断言 |
| SRC-ANTHROPIC | [历史切片记录](../_sources/daily-20250404/SOURCES.md#官方切片与具名事件)：Research、News、Engineering 四个相邻原样响应返回 429；实见 04-02 教育官文 | 受阻 | 未取得同窗历史目录；不重试限流入口 |
| SRC-GOOGLE-AI | [Google Research 4 月 Blog](https://research.google/blog/2025/04/)及 [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)；04-03 科学专项评估不入本路线，#351 安全报告已有前日具名官发 | 受阻 | Google Pubs 原样回放 429；可用 Blog 切片保留 |
| SRC-META-AI | [Blog p5 及当前 Publications p8–9](../_sources/daily-20250404/SOURCES.md#机构来源续核与停止点)跨窗。04-04 MTA 官卡同前日论文、03-30 Through-The-Mask 在窗外 | 已检查 | 仅签当前官目录和 Blog 的可见切片，未恢复旧目录，不作全源零断言 |
| SRC-QWEN | [Qwen Blog p3](https://qwenlm.github.io/blog/page/3/)及 [p2](https://qwenlm.github.io/blog/page/2/)相邻页，窗前 03-28，另一页近端 04-29 | 已检查 | 限两个 Blog 页的可见内容 |
| SRC-DEEPSEEK | [API 变更日志](https://api-docs.deepseek.com/updates/)在 V3-0324 后到 05-28 无条目 | 已检查 | 只签该 API 列表，不替全部仓历史 |
| SRC-MOONSHOT | [Kimi 平台日志 02-17/04-07 与 Kimi-VL 具名原件](../_sources/daily-20250404/SOURCES.md#机构来源续核与停止点)；模型仓 04-09 创建、报告 04-10 提交 | 受阻 | 具名 Kimi-VL 在窗后；缺旧平台历史清单 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问、不替代 | 受阻 | 仅用户解除暂停时定点恢复 |
| SRC-ZAI | [Research 近窗索引、发布说明与官仓](../_sources/daily-20250404/SOURCES.md#机构来源续核与停止点)；当前说明最早 09-30，GLM-4 32B 的 04-14 公告在窗后 | 受阻 | 缺旧 Research 历史清单，不作零命中 |
| SRC-BYTEDANCE-SEED | [官方年份分页](../_sources/daily-20250404/SOURCES.md#官方切片与具名事件)核 04-02／04-10，两张 04-03 稿卡；ViCaS 去重，Multi-SWE 采用[具名开放及固定快照](../_sources/daily-20250404/SOURCES.md#multi-swe-bench-发布线索) | 已检查 | 限实读目录和具名资产，不用后出论文、后续数据变更或全站零断言 |
| SRC-BAIDU-ERNIE | [中文博客、归档和官方具名发布](../_sources/daily-20250404/SOURCES.md#机构来源续核与停止点)；4.5/X1 为 03-16、Turbo 为 04-25，ERNIEKit v1.0 为 6 月 | 受阻 | 具名事件均窗外，公开档仍缺旧技术目录 |
| SRC-XIAOMI-MIMO | [发行方季度材料与具名首模型仓旁证](../_sources/daily-20250404/SOURCES.md#小米-mimo-当窗适用性)共同限定首个 MiMo 开源推理模型晚于 04-03 | 不适用 | 仅此研究线；建仓时刻不充当公开时刻，不推小米全研究零命中 |
| SRC-MINIMAX | [Speech-02 官文与 Agent 路由](../_sources/daily-20250404/SOURCES.md#机构来源续核与停止点)：Speech-02 标 04-02，现行路由重定向到 2026 的 Code Research | 受阻 | 缺同窗旧技术目录，不用现行目录或单项替代 |
| SRC-ARXIV | [04-03 官方三段](https://web.archive.org/web/20250403031332id_/https://arxiv.org/list/cs/new)；末轮三组主题 9 个 ID，Cross #418–435 的 18 个标题，#529 和 #642 精确修订，见[停止点](../_sources/daily-20250404/DISCOVERY.md#有界主题补检与停止点) | 已检查 | 限实读主题、标题切片与具名根证据，不是 732 项全文或全学科覆盖 |
| SRC-LLAMA-CPP | 仅定点核 [#12722 的主线合入、两处 shader 补丁与 b5030 承载](../_sources/daily-20250404/SOURCES.md#llamacpp-12722-前置正确性补查)，合入和发布同在北京 04-03 | 已检查 | 只签具名原件范围；未扫其他 PR 或版本，未运行发布二进制 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ThinkPrune](https://arxiv.org/abs/2504.01296v1) | 2025-04-03 | 用训练预算逐轮收紧并惩罚未结束轨迹，区别于上线截断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练 cap 配方及模型反侧不改变运行时长度职责 |
| [Adaptive Rectification Sampling](https://arxiv.org/abs/2504.01317v1) | 2025-04-03 | 过程评分决定在哪一步重新思考，不必所有轨迹统一延长；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界续写触发不改变 Ch80 独立验收，未给通用成本优势 |
| [InfiniteICL](https://arxiv.org/abs/2504.01707v1) | 2025-04-03 | 将从 context 提取的知识经选择写入参数，改变历史的存储与读取合同；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 参数固化](../../../../books/part-07-agent/77-memory.md#experience-distillation先保留外部证据再选择是否固化进参数)；本文选择代理不授原文回读或删除 |
| [OpenCodeReasoning](https://arxiv.org/abs/2504.01943v1) | 2025-04-03 | 直接考察执行过滤删除训练轨迹是否会损害覆盖与蒸馏；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 Quality filtering](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 已说明过滤可能丢掉覆盖 |
| [C2R](https://arxiv.org/abs/2504.01337v1) | 2025-04-03 | 由首选 expert 索引按画像构成的固定共选名单，另做 SFT；部署去重不是路由本身；3 + 2 + 2 = 7 | 深入完成 | 仅报告：硬名单有局部证据，未证相对仅放置／去重的质量可比净收益 |
| [Slow-Fast](https://arxiv.org/abs/2504.01328v1) | 2025-04-03 | 同层 self-attention 读压缩总览，文本 query 另读已做空间池化、未再时间压缩的逐帧特征；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 Cross-attention fusion](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion) 一段，[实际 POST 1/1 通过](../_sources/daily-20250404/INDEPENDENT.md#slow-fast-ch23-实稿独立-post) |
| [llama.cpp #12722：Vulkan MMQ int dot 缓存修复](https://github.com/ggml-org/llama.cpp/pull/12722) | 2025-04-03 | 纠正可产生 NaN 的 DP4A 量化元数据缓存，修复前输出不能作为有效性能对照；3 + 1 + 1 = 5 | 深入完成 | 仅报告：局部发布正确性边界，不改量化格式、算法或长期验收规则 |
| [Multi-SWE-bench / Multi-SWE-RL 当窗开放](https://seed.bytedance.com/en/public_papers/multi-swe-bench-a-multilingual-benchmark-for-issue-resolving) | 2025-04-03 | 多生态问题修复从语言标签扩到不同 repo 基线与测试结果，评测与 RL 开放资产分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可审核评价人口，不改变 Ch66 的环境和结果验收合同 |
| [STAR-1](https://arxiv.org/abs/2504.01903v1) | 2025-04-03 | 对照有无推理训练文本，保基座类型反转、误拒下降和安全均分回落；2 + 2 + 2 = 6 | 深入完成 | 仅报告：底座与判分协议限定，不改通用安全训练或部署规则 |
| [Repetitions are not all alike](https://arxiv.org/abs/2504.01100v1) | 2025-04-03 | 把循环是否持续与是否仍重复同一串分开，同样输出的两类前缀对采样扰动反应不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 Pythia 受筛人口，不改通用采样策略 |
| [Style over Substance](https://arxiv.org/abs/2504.01738v1) | 2025-04-03 | 替换训练轨迹末答，测仍保留部分有效推导与完全不带过程的区别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未隔离教师、过程内容和生成预算，不能据此变更过滤规则 |
| [Reversal Curse and Binding](https://arxiv.org/abs/2504.01928v1) | 2025-04-03 | 抽象实体的逆向可学性反驳无条件不可能，字符串输入和目标改变后有不同结果；3 + 2 + 2 = 7 | 深入完成 | 仅报告：受控实体与合成评价，不转为通用实体识别或记忆设计 |
| [ILLUME+](https://arxiv.org/abs/2504.01934v1) | 2025-04-03 | 视觉理解读连续双路，生成端语义码后接像素码，可选用独立扩散解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组件消融和编辑指标受限，不改 Ch23 或 Ch24 |
| [Online-Mind2Web / WebJudge](https://arxiv.org/abs/2504.01382v1) | 2025-04-03 | 同轨迹比较环境证据与人工标签，量化一致率高仍高估完成率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现实网站样本与特定测量器偏差，不重写 Ch66 |
| [ToolACE-R](https://arxiv.org/abs/2504.01400v1) | 2025-04-03 | 有界重复生成中以相邻工具提案相等停止，另测训练样本选择的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：停止不是工具执行或正确性证明 |
| [CoRAG: Collaborative Retrieval-Augmented Generation](https://arxiv.org/abs/2504.01883v1) | 2025-04-03 | 区分训练共享 passage store 和测试本地检索库；共享语料组成可改变 few-shot 结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同质客户端和不等训练预算，不授共享访问/隐私策略 |
| [WoTE](https://arxiv.org/abs/2504.01941v1) | 2025-04-03 | 用候选轨迹条件的 BEV 预测状态给已提出的动作打分，并单独对照无未来状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部模拟对照，Ch25 的想象与执行责任不变 |

## 4. 证据与知识整合

作者两级审阅和已实读的 Books 论点见[完整证据](../_sources/daily-20250404/EVIDENCE.md)。首批四项已独立复核，不等于日级验收。

### [ThinkPrune](https://arxiv.org/abs/2504.01296v1)

[v1 §3–4 Table 1/Fig. 3](https://arxiv.org/html/2504.01296v1#S4)：GRPO 对裁后没有完成答复的轨迹给零奖，并可多轮收窄训练 cap；Fig. 3 才是运行时强制结束思考的对照。Table 1 的评价输出上限是 32,768。相同最终 2K 训练 cap 下，DeepScaleR-1.5B 逐轮高于单阶段（61.7→63.2），QwQ-32B 则 82.7→82.4；两者均不能作线上 SLO 或等训练成本。留作者实验和失败面，不重复写长度合同。

### [Adaptive Rectification Sampling](https://arxiv.org/abs/2504.01317v1)

[v1 §3.2/Alg. 1、§4 Tables 2–3](https://arxiv.org/html/2504.01317v1#S3)以文本步骤边界打分，低分触发有界续写，不回滚或删除原错误步骤。Llama3.2-3B-Instruct/MATH500 的 N=8，AR+BoN 52.6 低于 BoN 54.8；单解平均 token 858.7 对 478.7。计过程判分、额外生成与排序，不把等候选数当等预算。Ch80 已区分诊断与最终验收，保留此局部实例。

### [InfiniteICL](https://arxiv.org/abs/2504.01707v1)

[v1 §4.2–4.4、§6 Tables 1–4](https://arxiv.org/html/2504.01707v1#S4)把有原文 teacher 的问答筛选后蒸馏到不读原文的 student。PPL 路径差是写入代理，不是事实门。Table 1 的 NQ 原始 EM 为 45.2，完整上下文为 53.6，无上下文为 21.4。`45.2/53.6` 约为 84%；论文的恢复率 `0.74` 是先扣无上下文基线，即 `(45.2−21.4)/(53.6−21.4)`。两者分母不同，不与跨任务综合恢复率互换。逐段 LongBench v2 的 128K 参考以中段截断，不能当读完整超长语料的对照。预造问答、每轮更新和抽检都付费；不签旧事实逐项保留、精确回读或可删除。Ch77 已给参数固化与可回退外存的职责，Ch22 不再另写。

### [OpenCodeReasoning](https://arxiv.org/abs/2504.01943v1)

[v1 §4.1 Table 3/Fig. 4](https://arxiv.org/html/2504.01943v1#S4.SS1)：同一 14B 基座，执行通过组和全测试失败组各 151,251 条，LiveCodeBench 分别 47.0、52.3；全量 445,618 条为 54.1。两小组题难不同，样本数相等不等训练 token/题面相同；全量优势还有数据量因素。不从训练配方推取消程序终验。Ch27 已覆盖过滤导致分布改变的边界。

### [C2R](https://arxiv.org/abs/2504.01337v1)

[v1 §§3.2–3.4、§4 Tables 1–3、§6](https://arxiv.org/html/2504.01337v1#S3)：从原模型按层统计同 token 的共选，每个 token 全局选 top-1，再从它的固定名单选余下 `K−1` 个，仍执行 `K` 个 expert；换路由后再 SFT。把共选 expert 合置、向每个目的设备只发一份再本地展开，是另一步。Table 1 LLaMA-MoE 的 GPQA 原 top-k／随机名单／画像名单为 24.37／24.15／24.11，不支持逐项等质。Qwen-MoE EP=4 的 24.9% 是 WikiText 上 profiler A2A 时间占比乘估计冗余率（61.9% × 40.2%），不是去重实现后的墙钟。画像、SFT、合置热点、打包展开和 combine 均需另计。Ch21 已分改路由与仅改放置，Ch36 已讲共选分散和目的设备去重；固定硬名单相对不改路由的方案未证质量可比的净收益，仅报告。

### [Slow-Fast](https://arxiv.org/abs/2504.01328v1)

[v1 §§3.1–3.3、4.2–4.4、附录 B](https://arxiv.org/html/2504.01328v1#S3)：视觉编码、投影及 `2×2` 空间池化之后，slow 路径保留逐帧特征，fast 路径再时间采样或池化。混合层中压缩总览随文本进 self-attention，文本位置复用该层 query 读另投影的 slow K/V，门控融合读出，不省掉 dense cross-attention，也不能读回原视频。Table 3 精简训练人口下，64→16 仅池化、64 帧 cross-only、双路直接采样、双路池化均分依次为 56.1、49.5、58.3、60.7；直接采样双路的 MLVU 62.5 仍低于仅池化 64.5。Table 8 等主干视觉 token（1,296）的 16 帧 self-only／64/16／96/16 为 19.64／19.80／19.88 TFLOPs，仅首个 LLM forward、不含视觉 encoder；192 帧外推仍遗漏片尾细节。Ch23 已补同层双读与费用一段，[实稿及两肩已独立验收](../_sources/daily-20250404/INDEPENDENT.md#slow-fast-ch23-实稿独立-post)；原有按层分工未改，不称内容无损或端到端服务更快。

### [llama.cpp #12722：Vulkan MMQ int dot 缓存修复](https://github.com/ggml-org/llama.cpp/pull/12722)

PR 于北京时间 04-02 23:29:20 创建；04-03 01:12:30 实际合入 `master`，不是只关闭。[合入提交 `92e3006`](https://github.com/ggml-org/llama.cpp/commit/92e3006bb69dfeb656ccf5c7c1c1efadb03c88c2)与北京时间 04-03 02:23:08 的[官方 `b5030` 发布](https://github.com/ggml-org/llama.cpp/releases/tag/b5030)指向同一个补丁，只计一次。`mul_mmq.comp` 的 `cache_a_dm` 在标量和双分量分支均由 `TM` 扩为 `WMITER * TM`，以覆盖实际 `wsir * TM + cr` 索引；这是局部数组容量越界，不是低精度舍入或整数点积的算术溢出。NaN 是作者报告的症状；修后性能下降也是作者观察，未披露可比配置或数据，不能归因于寄存器占用，也未独立运行验证。

仅报告该后端、该版本的具体反例。`INFER-TENSORRT-LLM` 的 [Ch49 低比特表示与 Kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)已区分量化表示和消费它的具体实现，并要求目标 kernel 数值回归；本补丁没有新数值格式或新的普适验收规则。后续 #12767 不作为本窗证据。

### [Multi-SWE-bench / Multi-SWE-RL 当窗开放](https://seed.bytedance.com/en/public_papers/multi-swe-bench-a-multilingual-benchmark-for-issue-resolving)

[官仓 04-03 公告](https://github.com/multi-swe-bench/multi-swe-bench#news)开放评测与 RL 两种资产，作者报七种非 Python 语言、1,632 个评测实例、4,723 个训练实例。固定快照中仅核 `fmtlib/fmt`：41 个评测、11 个 RL PR 编号不重叠，均有 base SHA 和三份测试结果，但该切片没有非空 `f2p_tests`；字段、样本质量和可重跑性须分别检查。未运行测试，不从单 repo 推全库无污染，也不回填后出论文成绩。Ch66 已要求冻结执行身份、保留故障及分母，本案提供可审计的多生态资产及费用边界，仅报告。

### [STAR-1](https://arxiv.org/abs/2504.01903v1)

[v1 §§3–4、Table 3／Fig. 4](https://arxiv.org/html/2504.01903v1#S4)：同一 R1-Distill-Qwen-7B 加含／去推理训练文本为安全均分 93.3／79.2；普通 Qwen-7B-inst 则为 93.8／97.5。删推理改变目标 token 预算，不能归因于纯推理。两模型加良性训练例时，XSTest 平均非误拒从 68.9% 到 78.1%，安全均分同时从 94.0% 降到 90.3%；它们是分开的评价，不可互相抵账。教师生成、筛选、SFT、人工或独立判分和能力回归应各自计费。Ch66 已明确双侧验收；留受限训练证据，不采用操作性样例、不外推为安全保证。

### [Repetitions are not all alike](https://arxiv.org/abs/2504.01100v1)

[v1 §§2–5、Figs. 1–3](https://arxiv.org/html/2504.01100v1#S2)：Pythia 1.4B 主实验先从 human-prefix 的 greedy 续写筛出循环，把同一循环另作 ICL 前缀，配对的是 greedy 循环内容，不是上文长度或语义。Fig. 3 保两种量：在所测前缀和低 `p<0.5` 切片仍近乎全出现重复，但重复的串已可偏离 greedy（ROUGE-L 低于 0.5）；前缀给多圈时 ICL 更可能在较高 `p` 仍保原串，自然组即使还循环也更常换串。此处一次复现即可计重复，不等前置筛选的持续循环，也不是线上发病率。注意力探针并非因果切除。应分开计前缀准备、采样轮次、输出长度与任务质量；[Ch20](../../../../books/part-02-model/20-sampling.md#sampling-为什么会影响长程行为) 已分自回归反馈、多样性和正确性，只保窄反例。

### [Style over Substance](https://arxiv.org/abs/2504.01738v1)

[v1 §§3.2–4.2、Tables 1–2／附录 C–D](https://arxiv.org/html/2504.01738v1#S4)：同为 Llama 3.2 3B，MATH500 pass@1 原基座、R1 轨迹、GPT-4o 结构化轨迹、替换其末答、R1 仅答为 36.4／68.4／64.2／48.2／40.6。错误组保留原问题和大体有效的前段推导，不能和「通篇错误」或「只有风格」互换；正确轨迹两种训练数据各 18,242 条，平均 2,521／2,101 token，等样本非等训练或推理预算。Ministral 8B 的 GPQA 上错误末答 29.9 还低于仅答 30.0。教师采样、答案检查、SFT 和增长的生成均计费；[Ch27 quality filtering](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 的分布与覆盖规则不变，不从这条反例推出放宽终验或推荐错误监督。

### [Reversal Curse and Binding](https://arxiv.org/abs/2504.01928v1)

[v1 §§2–4、Table 1／Figs. 2–4](https://arxiv.org/html/2504.01928v1#S2)：抽象实体直接用独立可训 embedding；普通 decoder-only Transformer 在留出逆向上可达高 MRR（12 层、实体集合 `|E_A|=100K` 时 0.960），但它是约 300 万步下从测试挑出的最高 checkpoint，不代表未参与选点的持出泛化。切到有复用 token 的字符串与表面预测时，原模型失败；改为 JEPA 表示预测、批内负例后转好，但 Fig. 2 部分深模型在 token 复用度约 20 时近零。Fig. 3 增宽仅局部改善，更具区分性的稀疏记忆层帮助该人工设定；约 61.1M 对 61.4M 是识别模块有效参数，不是等全模型成本。Fig. 4 的三跳合成算术把参数内学习与把事实放入上下文的基线相比，不是相同信息、训练或推理预算。[Ch12](../../../../books/part-02-model/12-embedding.md#监督决定哪些关系值得保留) 已区分表示监督与真实关系保证；保输入身份和目标空间改变后的条件反证，不授真实 LLM 的唯一失败机理或通用记忆写入规则。

### [ILLUME+](https://arxiv.org/abs/2504.01934v1)

[v1 §3、§§4.2–4.3 Tables 3、5–7](https://arxiv.org/html/2504.01934v1#S3)的新增不同于[原 ILLUME](https://arxiv.org/abs/2412.06673v1)的语义 tokenizer 与自评对齐：理解侧双路读连续表示，输出先离散语义码后像素码。Table 3 区分普通 Token Decoding 和可选 Diffusion Decoding；后者消费两种码、做超分辨并另付去噪，不是 3B 主干参数覆盖全栈。Table 6 同消融像素单路→双路的 ImageNet rFID 2.08→1.83、MJHQ gFID 28.24→26.70，却伴 PSNR 21.86→21.68；双路只切理解端离散→连续的 VQA-text 43.3→56.2，表内 rFID/gFID 均不变。Table 5 的 Emu Edit CLIP-I 也由原稿 0.879 到 0.872，不能把生成、理解和编辑互相代签。多码本、分阶段训练、生成／解码及分项回归均计费；[Ch24 输出 Decoder](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#output-decoder-是独立的版本化-generation-artifact) 已分生成和解码的身份与费用，本例仅报告，不追加 Ch23。

### [Online-Mind2Web / WebJudge](https://arxiv.org/abs/2504.01382v1)

[v1 §§3–5 Tables 1–3、§6](https://arxiv.org/html/2504.01382v1#S4)在 136 站点的 300 个任务上给定起始 URL，提示不使用 Google Search，并非禁止一切外搜的硬约束。WebJudge 用网页截图和动作历史，不依赖 Agent 自报完成；每条轨迹至少两人判，冲突另裁。Table 3 与人平均一致率 84.4%；Table 2 同一 Browser Use 轨迹的人工成功 30.0%、WebJudge 40.1%，Operator 61.3%／71.8%。三次 judge 预测的波动不是重跑任务或站点变化的不确定性；与旧榜差异也混有任务人口、约束和判分。采集截图与轨迹、模型判分、人审分歧和站点变化均计费。[Ch66 轨迹评测](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据)已分叙述与完成证据，本次仅报告量尺偏差，不收操作性轨迹。

### [ToolACE-R](https://arxiv.org/abs/2504.01400v1)

[v1 §§3.2–3.3、§4 Tables 2–4／Fig. 3](https://arxiv.org/html/2504.01400v1#S3)：训练按模型 `pass@k` 选样并构成修订对，首个可能错误的提案在修订样本中不计目标 loss；推理只让模型把上个提案带回，再遇相邻输出相同或达到上限便停，不等待外部工具反馈。Llama3.1-8B 的 BFCL Table 3 全项 86.49、去在线反思 86.00；逐步消融去迭代训练 84.18，再去数据选择反回到 85.04，不能将全增益归于选样。Fig. 3 同模型对固定取末次、多数票，报告平均 2.4 轮而非 2.4 秒；额外训练生成和每轮推理均要计费。主评估是单轮工具提案或首步，不证完成真实调用。[Ch80](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值)已分字符串稳定与独立证据，仅报告。

### [CoRAG: Collaborative Retrieval-Augmented Generation](https://arxiv.org/abs/2504.01883v1)

[v1 §§2–3.4 Tables 1–2](https://arxiv.org/html/2504.01883v1#S3)在 NaturalQuestions 派生的 8 个同质客户端，把共享训练文本库与 FedAvg 更新分开；测试用本地库，论文训练／测试文档集合不重叠，不等客户端之间不重叠或保护隐私。64-shot 的 REL 库 Local／CoRAG EM 28.088／33.011；只有一个客户端有相关训练段的 REL-1，CoRAG 30.944，仅比无相关段的 IRR 30.444 多 0.500。Table 2 在 Local 内只相关段 29.111、加硬负例 25.778、加其他无关段 32.667；语料构造、训练步数与沟通预算均不全等，分数还从测试轮次挑最高，不能译成污染或负样本通则。建索引、共享权限、往返聚合、训练与本地回归均计费；[Ch76](../../../../books/part-07-agent/76-rag.md#把反馈留在训练侧也必须绑定线上检索消费者)已有训练库和线上消费者不得混用的约束，本例仅报告，不批准跨租户读权限。日期按 04-03 官榜事件，会议日期另见筛选记录。

### [WoTE](https://arxiv.org/abs/2504.01941v1)

[v1 §§3.2–3.3、4.2–4.4 Tables 2–6](https://arxiv.org/html/2504.01941v1#S3)：由同一当前 BEV 和每条候选动作递推其未来 BEV，评分器消费当前／预测状态用于选轨迹；不是观察到未来或已执行。精简训练 NAVSIM Table 3 的 PDMS：无评分 81.0、只用当前状态评分 83.2、加入预测未来 85.6；多预测步还会增加计算。Table 6 的候选 64→256 同时改训练与测试，L20 17.2→18.7 ms，不能作冻结模型的纯推理费用。另一个 CARLA 闭环 Table 2 TCP→WoTE 的成功率 30.00→31.36、Driving Score 59.90→61.71，不是同一消融或实路安全。模拟标签、预测、候选评分和闭环回归全计费；[Ch25 Rollout Admission](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从平均预测误差到分层的-rollout-admission)已把想象结果和动作许可分开，本例仅报告。

## 5. 缺口与下一步

本窗无未处理的可执行任务。以下为**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言，不支撑性能／安全保证，仅按下列条件定点重开。

- Anthropic Research／News／Engineering 与 Google Research Publications 的[历史原档](../_sources/daily-20250404/SOURCES.md#官方切片与具名事件)返回 HTTP 429，不重试。已有可见博客和具名原文不代替各自旧目录；取得近窗可读原档或具名同窗官方发布后，只重开对应来源切片。
- Moonshot、Z.ai、ERNIE、MiniMax 缺对应旧技术目录，各自仅在有近窗原始清单或同窗可定日技术原件时定点重开；已读产品日志和窗外具名发布不支持零命中。FAIR 已查当前官方跨窗目录，不认证未列旧档；若获近窗官网清单或具名新证据，仅重开其受影响处。
- 腾讯混元仅在用户明确解除暂停后恢复，不访问、不替代。未用 arXiv Catchup。

## 6. 复核

复核者：Harvey（非本日报作者，作者为 Dirac），见[整日独立回执](../_sources/daily-20250404/INDEPENDENT.md#机构边界与日级最终独立回执)。
结论：通过

原 13 项、后续四项和两处纠正全部核过；复核了具名安全、设计反证和版本排除，另外分层抽查五条普通排除、三条跨来源去重，不称全榜逐条复核。17/17 项的日期、证据和 Books 决定对齐，Slow-Fast 实际写后复核 1/1。来源表 7 已检查、7 受阻、1 不适用仅按各行限定解释，终态保留项不算覆盖通过。同步后 V3 校验通过。
