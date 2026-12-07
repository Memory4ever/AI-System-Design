# Daily Research — 2025-03-22

**规范：** V3
**窗口：** 2025-03-21 ～ 2025-03-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:50:55+08:00

## 1. 结论

北京时间 03-21 官榜共 819 个榜位，不等于逐项审阅数。[整日独立验收](../_sources/daily-20250322/INDEPENDENT.md#独立整日报验收)通过：21 个家族（含三项重要修订）均有证据和 Books 处置，14 项仅报告、5 项已有覆盖、2 项整合。VidKV（Ch45）与 ATTENTION2D（Ch36）的实际写后复核均通过，写权已释放。完成限于本窗与已检查范围，§5 的外部保留不支撑无遗漏判断。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 实取 1,434 个 item，按 `pubDate` 转北京；本窗两条均实读官文：[情感使用方法](https://openai.com/index/affective-use-study/)是社会心理研究，[Booking](https://openai.com/index/booking-com/)是现有能力应用 | 已检查 | 两条均不新增本项目技术机制；音频官发北京 03-20 19:00 不倒填。仅限本通道和具名原文 |
| SRC-ANTHROPIC | [News 原样重放](https://web.archive.org/web/20250321010933id_/https://www.anthropic.com/news)实取 Claude Web Search 卡，公开时间北京 03-21 00:24；[官文](https://claude.com/resources/articles/web-search)原段只披露美国付费预览、引源及用途，无检索/排序机制或评估配置，按贡献排除，后续扩区不回填。Research 三份目录另见[作者来源记录](../_sources/daily-20250322/SOURCES.md#实际范围与未决边界) | 受阻 | 仅保留另一工件 Think Tool 的首公开时标：官文只写 03-20，Research 未见该卡不证出窗；不以 Web Search 卡日期代替 |
| SRC-GOOGLE-AI | [Research 月 Blog](https://research.google/blog/2025/03/)、[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 实读，Research Pubs 两张实际历史页 | 受阻 | 已裁决脑语言表征和通用负载均衡；仅 Research Pubs 近窗实际出版卡未恢复。见 [机构原件](../_sources/daily-20250322/SOURCES.md) |
| SRC-META-AI | [FAIR Publication p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9) 实读 03-17／03-24 相邻卡；[工程站官方 API](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-03-19T00:00:00Z&before=2025-03-24T00:00:00Z&per_page=15&_fields=id,date,date_gmt,link,title) 实取 HTTP 200、0 项 | 已检查 | 仅限 FAIR 日期切片和工程站 API；04-05 Llama 4 是窗外，不声称全机构无遗漏 |
| SRC-QWEN | [官方历史 Blog p3](https://qwenlm.github.io/blog/page/3/) 实读相邻 QwQ-32B 03-06 与 Qwen2.5-VL-32B 03-24；p4 顶部已到 01-28 | 已检查 | Blog 无窗内发布卡，非官仓/论文全量结论 |
| SRC-DEEPSEEK | [官方 API 变更](https://api-docs.deepseek.com/updates/#date-2025-03-24) 实读相邻 01-20 与 03-24，V3-0324 为窗外；官网当前不含历史序列 | 受阻 | DeepSeek-V3、DeepGEMM 具名窗口 GitHub API 限流，不把 API 日志当全机构结论 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog)实读相邻 02-17 和 04-07 | 受阻 | Mooncake、Kimi K1.5 具名窗口 GitHub API 限流，未核 patch 和历史披露 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问、不替代 | 受阻 | 仅用户恢复授权才定点查 |
| SRC-ZAI | [原 Research 路径](https://www.zhipuai.cn/zh/research)未获目录，现发布说明未至本窗；[GLM-Z1-32B-0414](https://huggingface.co/api/models/zai-org/GLM-Z1-32B-0414)的官方仓元数据仅证 04-08 创建 | 受阻 | 无可定日的 03-21 研究目录；当前模型命名、较晚创建记录和空 CDX 都不补历史覆盖 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)和研究博客，2025 年升序真实数据；论文翻到 03-20／03-22、博客翻到 03-12／04-14 | 已检查 | 相邻卡之间无 03-21；只限官网近窗历史切片，未知更细发布日期 |
| SRC-BAIDU-ERNIE | 现中文技术导航与百度云官文 [03-16 4.5/X1](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)、[04-25 Turbo](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda) | 受阻 | 现技术页和空 CDX 未获当窗目录；PaddlePaddle/ERNIE 具名窗口 GitHub API 限流 |
| SRC-XIAOMI-MIMO | [小米 Q1 公告 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)及 MiMo-7B-Base 发布者模型库创建记录 | 不适用 | 该研究线的首款开源模型 04 月推出；不推断小米其它线 |
| SRC-MINIMAX | 现中英文博客、Agent Tech 重定向；[Speech-02](https://www.minimax.io/news/speech-02-series)官文为 04-02 | 受阻 | 当前或空 CDX 未给技术历史；MiniMax-01 具名窗口 GitHub API 限流 |
| SRC-ARXIV | [实读 03-21 原样官榜](https://web.archive.org/web/20250321051815id_/https://arxiv.org/list/cs/new)，[两轮主题查询、代表 Cross、系统分类](../_sources/daily-20250322/DISCOVERY.md)及[架构/编译与检索/协作十项具名续查](../_sources/daily-20250322/DISCOVERY.md#十条具名线索的作者处置) | 已检查 | 只关闭约定主题与具名范围；#736/#643/#754 采本窗修订，#750 不采；#441 防御性排除，#345/#264 的早期同版公开另作外部保留 |
| SRC-OPENREVIEW | #345 [QUESTION PDF](https://openreview.net/pdf/9a518168d3b51419b1acd0124955900e056e9201.pdf)与[精确 forum](https://openreview.net/forum?id=3XWwf65dFW)；#264 [SLLM 同名 PDF](https://openreview.net/pdf?id=AhU7OrtMVI#page=1)；两主办方日程 | 受阻 | #345 forum 浏览器验证；#264 只据已索引原 PDF 核身份，均未定同版公开起点，不以通知日/活动日代替 |
| 表外：[IEEE INFOCOM](https://ieeexplore.ieee.org/document/11044522) | #231 SPIN 触发，精确 DOI，实取 [IEEE 存交元数据](https://api.crossref.org/works/10.1109/INFOCOM55648.2025.11044522) 的 `published` 05-19 与会议 05-19～22 | 已检查 | 只核该工件身份及后于本窗的正式记录；不凭接收日期定公开，不扫会议 |
| 表外：[NAACL SRW](https://naacl2025-srw.github.io/accepted) | 仅 #206 同题同作者接收页、作者仓旧提交和后续 ACL 条目；见[实际处置](../_sources/daily-20250322/DISCOVERY.md#十条具名线索的作者处置) | 已检查 | 接收或代码提交历史不等论文公开，不扫其余收录 |
| 表外：[City Research Online](https://openaccess.city.ac.uk/id/eprint/34788/) | 仅 #28 同题同作者报告及 `Date available in CRO` | 已检查 | 窗前大学存档且仅为路线图，按日期和贡献排除，不改原归属 |
| 表外：[TU Clausthal](https://www.isse.tu-clausthal.de/en/about-us/news-overview/news-detail/7-papers-accepted-at-iclr-2025-main-conference-and-workshops) | 仅 #750 作者机构对 ICLR workshop 的同题同作者披露 | 已检查 | 公告只证接收，当日 v3 与 v2 的实质差额另据 arXiv 原件排除 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Adaptive Group Policy Optimization](https://arxiv.org/abs/2503.15952v1) | 2025-03-21 | 全对／全错组改用同符号绝对优势；混合组额外给正确答案长度奖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 未闭合长度同分规则且未隔离长度奖收益 |
| [Small-LLM RL](https://arxiv.org/abs/2503.16219v1) | 2025-03-21 | 固定小模型资源下实测后段准确率反退及长度控制取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体曲线受训练组多变量改变约束，不新增可移植规则 |
| [VidKV](https://arxiv.org/abs/2503.16257v1) | 2025-03-21 | 同名义位宽下 V 量化轴随位宽与任务反转；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 量化分组](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)一段，独立 POST 通过并释放窄位；不采运行性能 |
| [SpeCache](https://arxiv.org/abs/2503.16163v1) | 2025-03-21 | 完整 CPU KV 与低位索引 GPU 副本解耦，预测下一步取回；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 Offload/Context Residency](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency) |
| [V-Droid](https://arxiv.org/abs/2503.15937v1) | 2025-03-21 | 离散动作候选和只做 prefill 的 verifier 分离，及进展偏好；3 + 2 + 2 = 7 | 深入完成 | 仅报告：候选输入、评分训练和整步口径未隔离，不改变执行合同 |
| [OThink-MR1](https://arxiv.org/abs/2503.16081v1) | 2025-03-21 | 多模态 RL 按步数调参考 KL，视觉计数与几何对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：日程与印式/预算不构成可移植训练配方 |
| [DLCoT](https://arxiv.org/abs/2503.16385v1) | 2025-03-21 | 教师/学生迁移反侧，删冗余和删判错路径效果不等；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 的轨迹与教师—学生配对](../../../../books/part-04-training-system/29-sft.md#L181) |
| [KunlunBaize v3](https://arxiv.org/abs/2503.04784v3) | 2025-03-21 | 重要修订：[v2](https://arxiv.org/abs/2503.04784v2)→v3 实质改写评测与消融；不重复评分 | 深入完成 | 仅报告：评测数值已改写且同版存在冲突，不新增机制或可比性能 |
| [Video-VoT-R1](https://arxiv.org/abs/2503.15807v1) | 2025-03-21 | 尺寸信息随视频 patch 打包并与 AoE 配合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实表只有 AoE/RL 开关，未隔离 packing、VoT 或运行收益 |
| [MiLA](https://arxiv.org/abs/2503.15875v1) | 2025-03-21 | 用低帧率锚点与局部校正约束长视频生成的跨段误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限驾驶视频的双时间密度/校正工作点，不写通用配方 |
| [JARVIS-VLA](https://arxiv.org/abs/2503.16365v1) | 2025-03-21 | 非轨迹知识、视觉和空间监督放在轨迹策略学习前；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 两种监督的消费](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L408) |
| [ATTENTION2D](https://arxiv.org/abs/2503.15758v1) | 2025-03-21 | Q 与 K/V 两维并行改变通信图；3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)实写一段，独立 POST 通过并释放窄位 |
| [SPIN](https://arxiv.org/abs/2503.15921v1) | 2025-03-21 | 异构 draft 选择、拆分验证批及 GPU overlap；3 + 3 + 2 = 8 | 深入完成 | 仅报告：有限联合原型，v1 未证明实际 mask/随机采样等价 |
| [Typed-RAG](https://arxiv.org/html/2503.15879v1#S3) | 2025-03-21 | 按非事实型问答的意图选择直接检索或分方面取证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无同预算拆问对照，同 scorer 有反侧 |
| [RAG-Tuned-LLM](https://arxiv.org/abs/2503.16071v1) | 2025-03-21 | 从 GraphRAG 生成局部/全局问答再做参数记忆；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#评估-memory) |
| [SymLLM](https://arxiv.org/abs/2503.15540v1) | 2025-03-21 | 从失败程序的可用部分构造新输入输出约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：PBE 条件性救回，不是通用规划改进 |
| [Code Data Profiling](https://arxiv.org/html/2503.15571v1#S4.SS3) | 2025-03-21 | 规则离线制备，跨语言代码在线确定性分析；2 + 2 + 2 = 6 | 标准完成 | 仅报告：抽取指标不是数据的训练收益 |
| [CaKE](https://arxiv.org/abs/2503.16356v1) | 2025-03-21 | 用合成多跳消费任务训练 LoRA，将事实更新与后续使用分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限模型编辑与旧能力取舍 |
| [Prompt Flow Integrity](https://arxiv.org/html/2503.15547v1#S4) | 2025-03-21 | 不可信工具观察隔离，并在有权限执行前检查派生数据流；3 + 3 + 2 = 8 | 深入完成 | 仅报告：手配策略与有限防御评测，不给生产保证 |
| [OpenCoder v3](https://arxiv.org/abs/2411.04905v3) | 2025-03-21 | 重要修订：[v2](https://arxiv.org/abs/2411.04905v2)→v3 更正采样前体积和补比例说明；不重复评分 | 深入完成 | 仅报告：版本化配比原理未变，不新增训练结论 |
| [Search-R1 v2](https://arxiv.org/abs/2503.09516v2) | 2025-03-21 | 重要修订：[v1](https://arxiv.org/abs/2503.09516v1)→v2 修正 PPO/GRPO ratio 的旧策略分母；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L157)，不回改首发日 |

## 4. 证据与知识整合

[作者证据与 Books 比差](../_sources/daily-20250322/EVIDENCE.md)未复现。前 13 项正式证据复核覆盖[首批及 KunlunBaize](../_sources/daily-20250322/INDEPENDENT.md#首批正式证据和-ch45-写前复核)、[其余八项非写入处置](../_sources/daily-20250322/INDEPENDENT.md#其余八项正式证据复核)和 [ATTENTION2D/Ch36 PRE](../_sources/daily-20250322/INDEPENDENT.md#attention2d-正式证据与-ch36-写前核准)。[VidKV POST](../_sources/daily-20250322/INDEPENDENT.md#vidkv-实际-books-写后复核)和 [ATTENTION2D POST](../_sources/daily-20250322/INDEPENDENT.md#attention2d-实际-books-写后复核)均已通过。[末批八项正式证据](../_sources/daily-20250322/EVIDENCE.md#作者正式续批-e)为作者记录，待独立复核；无新的 Books 写入。

### [Adaptive Group Policy Optimization](https://arxiv.org/abs/2503.15952v1)

[v1 §3–4](https://arxiv.org/html/2503.15952v1#S3)：式 (6) 判断组均值是否等于二元奖励的上／下端，端点分别给全组 `+1`／`−1`，不是组内排序；其余仍除组标准差，未覆盖任意非二元常值。式 (7) 的全对组不加长度奖，式 (8) 的错答分支也为零（含全错组）；混合组的正确子集按 `max−min` 归一，只有一条正确或正确答案等长时分母为零，v1 无 guard。原 GRPO 的 KL 也不随相对优势归零而从目标中消失。Qwen2.5-Math-7B、MATH500 的 Fig. 1–2 专门比较 `m1` 与 GRPO，Fig. 2 的最佳点不与 Table 1 交叉相减。Table 1 单独比较完整 AGPO 与原 GRPO：整体 pass@1 同为 77.2、均长 640→463 tokens，但 L4 为 76.4→72.4；没有 `m1` 同表消融或等质量墙钟。[TRAIN-GRPO / Ch33](../../../../books/part-04-training-system/33-grpo.md#dapo-把朴素-grpo-的运行失败拆成四处修补)区分零优势补采和截断定责；这项绝对信号探索仅报告，不借新版补规则。

### [Small-LLM RL](https://arxiv.org/abs/2503.16219v1)

[v1 §2.2、§3.1–3.5 与附录 B.1](https://arxiv.org/html/2503.16219v1#S3.SS5)：已蒸馏 1.5B、4×A40/24h、6 候选，数学零样本 pass@1。实验 1 的 AMC23 从 63% 早升至 70%，200 步后低于 60%；实验 2 同时改 18,615→7,000 题的构成和生成上限 4096→3584；实验 3 沿用实验 2 数据和长度上限，但同时换余弦奖励和英文系统指令，峰值低于实验 2，后段仍有混语。只能保“多训不单调”的本地反例，不能分离数据／奖励／提示的效应或采用跨模型估价。对比 [TRAIN-GRPO / Ch33](../../../../books/part-04-training-system/33-grpo.md#L1507)已拆开采样、截断和分域回归，仅报告该配置的失效。

### [VidKV](https://arxiv.org/abs/2503.16257v1)

[v1 §§3–5、附录 A](https://arxiv.org/html/2503.16257v1#S4)：K 给异常通道 2-bit，部分配置的普通通道先 FFT 再 1-bit；V 三值编码，可对部分显著视觉 token 给 2-bit，留高精度残余。[Table 3](https://arxiv.org/html/2503.16257v1#S5.T3)固定 K 为按通道 2-bit，V 从按 token 改按通道 2-bit 后，两模型 VATEX CIDEr 分别 26.27→27.57、41.98→43.15，非每个指标都超 FP16。[Table 1](https://arxiv.org/html/2503.16257v1#S3.T1)的 LLaVA-OV-7B、group 32 模拟量化在同 K1.5/V1.58 下换同一 V 轴，MovieChat 反而 47.08→13.76。Table 3 的更低位宽两模型 CIDEr 也低于 FP16，20% token 保护仅部分追回。需联合验轴、位宽、任务和实际字节；FFT、尺度、索引、残余、打包与内核均计费，不将模拟/质量表当显存或延迟证明。[INFER-KV-CACHE / Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)唯一单段及两肩已通过 [独立 POST](../_sources/daily-20250322/INDEPENDENT.md#vidkv-实际-books-写后复核)，[实际交接](../_sources/daily-20250322/BOOKS_HANDOFF.md#实际写后交接)已释放写权，不改 Ch19。

### [SpeCache](https://arxiv.org/abs/2503.16163v1)

[v1 §§3–4／Tables 1、3–5](https://arxiv.org/html/2503.16163v1#S3)：完整 CPU 副本不等本步全量读；低位 GPU 副本加猜测 token 选择未来高精度 top-k，非选位置仍近似。2-bit 推测对串行取回 877→643 ms/step，均分 42.6→42.5；32k 的 4.6× 比较不同饱和 batch，不能作同负载延迟。低位原始 KIVI 和部分 LongBench 子任务仍有明显退步。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency)已区分代理、host 真值、漏选、到账及链路费用；本稿替换预测器但不改这些义务，已有覆盖。

### [V-Droid](https://arxiv.org/abs/2503.15937v1)

[v1 §§3–6](https://arxiv.org/html/2503.15937v1#S3)：枚举 UI 结构后首 token 排序，仍约 12.4% 动作要生成补参；恢复标签约 2.5%，过量会反复返回，不等行动授权。0.7 s 是决定，3.8 s 是全步；规则记忆单项快于 LLM 记忆但任务成功率 59.5→46.1%。P3 和 SFT 对照同时改标签/训练与执行形式，不能只归评分架构。[Ch79](../../../../books/part-07-agent/79-planning.md#L94)已处理枚举支持与参数/授权边界，原案仅报告。

### [OThink-MR1](https://arxiv.org/abs/2503.16081v1)

[v1 §§3–4、Table 1、Fig. 6–7](https://arxiv.org/html/2503.16081v1#S3)的参考 KL 由训练步数按 `mid→min→max` 调度，不反馈当前 KL、任务难度或 reward。Qwen2-VL-2B 同任务固定 KL→动态在视觉计数 64.50%→76.50%、几何 30.24%→34.35%；两个迁移方向相对未后训练基线的收益差异很大，且没有跨任务固定 KL 对照独立识别 schedule。v1 印式与常规 sign-sensitive clipping 的括号不同，完整等预算与随机性控制也未建立。对比 `TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L157)已拆开 clip 和参考锚点；保留设定和反侧，仅报告，不写通用日程。

### [DLCoT](https://arxiv.org/abs/2503.16385v1)

[v1 §§3.2、4、Tables 1–3](https://arxiv.org/html/2503.16385v1#S4)：先解析及聚类，删同簇重复路径后做最小连贯改写；再删除判错路径不是逐步修复。QwQ→Qwen14B 删冗余全集使 AIME 33.3→40、MATH500 85.3→87.7；继续删错变为 33.3/84.5，另一教师/学生切片却有部分任务改善。等样本/epoch 不等训练 token 等量，测试平均输出 token 也不覆盖教师生成、审核和改写。教师、学生容量与题集组成不同，未立同题零重叠及跨家族通则。[Ch29](../../../../books/part-04-training-system/29-sft.md#L181)已明确答案正确不等于路径值得模仿、需验配对与必要探索，已有覆盖。

### [KunlunBaize v3](https://arxiv.org/abs/2503.04784v3)

已定点比版并经独立复核。Replacement #736 不是新架构首发：[v2 §3.2–3.3](https://arxiv.org/html/2503.04784v2#S3.SS2)与[v3 对应段](https://arxiv.org/html/2503.04784v3#S3.SS2)仍是同一多尺度卷积和 MTP 方法；[§5.4–5.5](https://arxiv.org/html/2503.04784v3#S5.SS4)的四表是已有表改值、非新消融。Table 1 的 MMLU-Pro 88.0→63.6、LongBench v2 90.7→51.3，Table 3 的 128k 0.957→0.948。基线与数值一并变化且新正文/表对 HumanEval-Mul 不一致，不作等条件性能回归或系统加速结论；仅报告。见 [版本差](../_sources/daily-20250322/EVIDENCE.md#kunlunbaize-重要修订)。

### [Video-VoT-R1](https://arxiv.org/abs/2503.15807v1)

[v1 §3.1.2、§3.1.4–5](https://arxiv.org/html/2503.15807v1#S3.SS1)用分块 mask、调整位置编码与尺寸嵌入，把可变图像 patch 拼入同一序列；AoE 在 top-k 前仍计算全专家的低秩投影。[§4.7/Tables 7–8](https://arxiv.org/html/2503.15807v1#S4.SS7)正文称拆四个开关，实表只有 AoE/RL；Table 7 完整／去 AoE／去 RL 的 Acc@All 73.80/66.73/69.80。不把 packing 或 VoT 当单独对照，不据此判断实际吞吐。对比 [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4705)既有边界，联合配方仅报告，不混入 #736 的修订。

### [MiLA](https://arxiv.org/abs/2503.15875v1)

[v1 §§3.2–3.4、Table 4](https://arxiv.org/html/2503.15875v1#S4.T4)：细化同时读较密的前段和低 FPS 锚，并重加噪校正预测锚。在同 TPD 下，无锚／GT 锚／伪锚／伪锚+JDC 的前视 FVD 为 63.6/38.1/85.7/60.4。生成锚可有害，校正也不等真锚；离线视频质量不是动作闭环或真实交付时延。与 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L174)既有帧段交接分责相比，仅报告这套驾驶视频工况。

### [JARVIS-VLA](https://arxiv.org/abs/2503.16365v1)

[v1 §§2.2–3.4/Table 1、附录 B](https://arxiv.org/html/2503.16365v1#S3.T1)：先做非轨迹知识、视觉与定位，再冻视觉侧对 Minecraft 轨迹做动作 IL。7B raw/跨任务 IL/非轨迹前段的 Smelt 平均 .07/.29/.70；另有同后段数据的三类监督消融，但不是全阶段等 token/算力，作者报两阶段 128/512 GPU-hours。未证明免轨迹、真实控制或 40 Hz。[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L408)已有感知监督与动作消费者分开的知识义务。

### [ATTENTION2D](https://arxiv.org/abs/2503.15758v1)

[v1 §§3–4、附录 B](https://arxiv.org/html/2503.15758v1#S3)把同一头的 Q/KV 轴交给行/列两组，按同一 query 的全局统计合并。反向行归约 dQ、列归约 dK/dV 的依据是正文和附录 B；[Alg. 3 第 5/6 行](https://arxiv.org/html/2503.15758v1#alg3)误排了非梯度操作数，不据伪码断言原实现。方网格每 rank、样本、层、头的 `O(NH/√P)` 不是整步。2.7B/128k 的 A100 固定规模 16→64 GPU 实测约 1.4×；流水不总胜非流水；H100 的 9.4× 仅一流水级。`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)已整合双轴分工的唯一单段；[独立 POST](../_sources/daily-20250322/INDEPENDENT.md#attention2d-实际-books-写后复核)核过实际段与两肩，窄位写权已释放。

### [SPIN](https://arxiv.org/abs/2503.15921v1)

[v1 §§IV–VI](https://arxiv.org/html/2503.15921v1#S4)按估计接受进度选异构 draft，切换仍付目标 drafter 的 prefix 重算。验证同一请求跨行仍要同一 softmax 支持，减少 KV padding 换 Q 复制；micro-batch 只重叠不同请求，过细反退。7B/CP 阶梯结果 1.45/1.81/1.99× 是 accepted tokens/s；Alpaca batch16 529.21→335.46 ms 只是验证阶段，原文百分比与原值不符，只保原值，非整轮。原式不足以确认任意跨行 mask 或随机采样等价。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#多个-drafter-可以非破坏地嫁接到共享-speculation-tree)已有 drafter 补齐/提交和 packing 边界，具体联合原型仅报告。

### [Typed-RAG](https://arxiv.org/html/2503.15879v1#S3)

§§3–5 和 [Table 1](https://arxiv.org/html/2503.15879v1#S3.T1)：直接检索和按比较目标/方面拆问走不同路径。Wiki-NFQA 的固定 scorer 内 MRR 局部改善；Mistral 生成与评分的 2WMH-NF 上 Typed 0.4747，低于直答 0.4821 与 RAG 0.4789，无通用拆问的等成本对照。Ch76 已讲需求驱动改写与直接基线，有限问型配方仅报告。

### [RAG-Tuned-LLM](https://arxiv.org/abs/2503.16071v1)

§§2–4：GraphRAG 生成实体/关系和局部片段问答，再用 LoRA 内化。新闻中长上下文对 RAG 的局部/全局评审胜率 47.80%/57.55%，非普遍反转；本法与部分基线底座不同。Table 5 的 News 适配后 MMLU 80.80→73.50，需计图、合成、维护和回归；Ch77 的参数写入/读出与旧能力分验已有覆盖。

### [SymLLM](https://arxiv.org/abs/2503.15540v1)

§§3、4.4、5.1–5.4：用失败程序的可执行前缀/后缀构造子 I/O；在先过滤 self-reflection 可解项的 Python 难例里一次分解尝试的多策略并集救回 210/665，Excel 另一过滤集 223/1134。附加执行及模型调用不免费，未证明通用触发顺序或同预算全体胜率；Ch79 只保更一般的约束及终验，具体 PBE 恢复仅报告。

### [Code Data Profiling](https://arxiv.org/html/2503.15571v1#S4.SS3)

§4.3、§6.1–6.3：离线生 AST/语义规则、线上确定性映射到公共代码表示。Table 3 是三语言已选概念计数一致，同语法范式规则平均 90.33%，跨范式有反退。无等配比下游训效对照；Ch27 已区分静态检查与训练效用，仅报告该分工。

### [CaKE](https://arxiv.org/abs/2503.16356v1)

§3.2、§4、Tables 3–5：用要求消费新事实的合成多跳样本适配 LoRA。Llama3-8B 的 CF 多跳 57.3 对普通 LoRA 27.6，但 MQuAKE-T 逐跳 91.5 低于 LoRA 92.3，MMLU 也下降。合成数据和算力未对齐，不据此给通用 circuit 因果；仅报告受限编辑结果。

### [Prompt Flow Integrity](https://arxiv.org/html/2503.15547v1#S4)

仅防御：§§4–6 隔离不可信观察并在有权限执行前检查来源相关数据流。图 11(a) 的 GPT-4o 安全完成率在作者的两个受限基准为 61.86%/68.42%，无防护为 12.37%/0%；不等正常任务成功率，隔离、校验与人工策略有代价。Ch78 已保来源与执行权限，不将有限评测写成通用保证，不记录复现流程。

### [OpenCoder v3](https://arxiv.org/abs/2411.04905v3)

§2.1.1 更正采样前 Java 409→449 GB、HTML 213→474 GB，采样后仍为 200/64 GB。§6.1 Table 9 增既有保留 token 的比例标注，不是新实验或新训练增益。只报告版本纠错，Ch27 不改。

### [Search-R1 v2](https://arxiv.org/abs/2503.09516v2)

§3.1 Eqs. (1)–(2) 的 clipped ratio 分母 `pi_ref`→`pi_old`，GRPO 的 KL 仍指 reference；§4.2 澄清不能搜的 R1 基线为同数据重训，Tables 2/4 未变，不据修订倒推实际训练配方。Ch33 已有行为策略比率和工具观察掩码，不改书或 [03-14 v1](../14/README.md#search-r1)。

## 5. 缺口与下一步

- **可执行待办：** 无。十条具名续查及来源停止点已独立复核，末批八项不需新写 Books。
- **本窗终态保留：** [#345](../_sources/daily-20250322/DISCOVERY.md#345-workshop-身份与停止点)及 [#264](../_sources/daily-20250322/DISCOVERY.md#264-反证与-sllm-日期待定)只确认 03-21 arXiv 公告，未定 workshop 同版早期公开，不入确定候选；只在取得同期官方存档或同版公开时标后重开，不重试验证。Think Tool 只待具名同期首公开时标；Google Pubs、智谱、百度和 MiniMax 只待可定日的近窗官方历史条目。[六个具名 Repo／Ops](../_sources/daily-20250322/SOURCES.md#具名-repoops-的限制)遇 API 限流，只待可核原件或原入口获准恢复。混元按用户暂停保留，不访问、不替代。上述保留不用于正面证据、Books 或无遗漏判断；不绕过访问限制，未用 arXiv Catchup。
- **防御性排除：** [#441](../_sources/daily-20250322/DISCOVERY.md#系统分类补检)不计候选，不作定量风险判定、不采攻击流程；原处置不重试，仅将来如有经验证的防御原件按新证重开。

## 6. 复核

复核者：主线程 Codex（非作者）。
结论：通过

[实际整日报验收](../_sources/daily-20250322/INDEPENDENT.md#独立整日报验收)覆盖窗口、原榜与机构范围、分层代表排除、末批八项准入和证据、21 个家族及 Books 处置。前 13 项独立证据和两项实际 POST 沿用；此签收关闭 §4 末批作者交接所列的待核阶段。通过仅限本窗与明确隔离的保留项，机器校验不代签。
