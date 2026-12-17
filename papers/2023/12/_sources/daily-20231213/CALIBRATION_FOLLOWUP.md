# 2023-12-13 Daily：新增系统补筛独立校准

复核者：非本日作者（12-06～09 作者）。仅核 [新增交接](ADMISSION_FOLLOWUP.md)里的五项 New、SINGD、四项代表排除和三项 Replace，不复做首批或 Books POST，不签 §6。

实际重取 [05:11:04Z](https://web.archive.org/web/20231212051104id_/https://arxiv.org/list/cs/new) / [15:51:55Z](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new)，HTTP 200，各 2276536 / 2276546 bytes，标题三栏均 Tue 12 Dec。13 个样本按编号解析后栏目、ID、题摘/评论字段一致；规范 JSON SHA-256 `08d5d0228bab0af16fa28968a90f7fb8d9daa68015f23437a8b15fc1ca5fa8c0`。UTC 窗 `[12-11 16:00, 12-12 16:00)`，只承认榜内事件，不据此证明全球首发或整站已扫，未重开机构目录。

| 样本 | 独立首批判断 |
| --- | --- |
| N67 ESPN | 准入；磁盘下放的是多向量 passage 重排的 embedding 表，不是默认把初段检索索引也放磁盘。摘要的 5–16× 内存、>90% 预取命中、最高 6.4× SSD 路径改善分开核；特定批量下接近内存延迟不能覆盖 miss、队列及端到端 p95。 |
| N74 LDM PTQ | 准入；全局按 SQNR 找高精度块、局部另对时间敏感路径，两种干预要分开。SQNR 不是画质证书；定点核 latent/时步校准、生成评价和真实部署测量。和 R899 TDQ 的训练式动态间隔不是同机制。 |
| N173 JITSPMM | 准入；运行时得知稀疏分布后粗粒度列合并、寄存器与 SIMD 属 CPU SpMM 路径。摘要 3.8× 对 icc 自动向量化、1.4× 对 MKL，不是同一基线；需计 JIT、pattern 复用和零拷贝/布局条件，不外推 GPU kernel。 |
| N213 FP8-BERT | 准入；研究增量是确版 BERT 的 FP8 PTQ 质量相对 INT8，而非新硬件事实。格式、scale/calibration、算子的具体转换边界、GLUE/SQuAD 人口和 QAT 分开；H100 支持 FP8 不能作为本文运行或时延证据。 |
| N402 Spreeze | 准入；仅桌面 RL 生产者/消费者拆分、双 GPU actor/critic 与可调吞吐。采样 Hz 与更新 frame rate 不等价；核 replay 样本年龄、同步、每步有效批量以及相同停止标准，再评估声称的墙钟差，不能外推大规模分布式。 |
| N202 SINGD | 确认无需重收早工件方法。[PyPI wheel](https://pypi.org/pypi/singd/0.0.1/json)独立实得原 `upload_time_iso_8601=2023-10-31T19:21:26.107492Z` 与同 SHA-256；[OPT2023 原件](https://opt-ml.org/papers/2023/paper34.pdf)19 页，已有结构矩阵及 mixed-precision Transformer 的 Fig.7；[arXiv v1](https://arxiv.org/pdf/2312.05705v1)21 页 Fig.6 有同类证据。仅有同题早工件不证明更早论文全文，也不能直接称低精度比较是 12-12 新增。若两个 PDF 精确区分新的实验人口/配置或反侧、且有可核旧稿可见边界，只重开该差额。 |

**排除修正。** N66 的[确版 §1、式(1)–(2)](https://arxiv.org/html/2312.05416v1)明确用 DNN/LLM 推理与 A100 MIG 作动机，原排除不能说没有 AI 推理约束。可按狭义理论模型留代表排除：静态的设备配置、每块单作业、同一作业跨块贡献可加，目标只最少机器，而非有请求队列、时变负载或尾延迟约束的 serving 证据；如用于该理论问题，先对比当前 owner 是否缺“可枚举设备切分和非线性块吞吐”的抽象边界。N86 只对楼宇电池效用；N243 确有异步系统设计，但 FL 的非 IID、端侧陈旧和中心聚合不等价于 GPU 编排或 LLM 训练执行；N127 不采用内核扩展生成工作流或执行细节，只可独立定点判断非操作性的验证证据，不由范例通过率推部署权限。

**Replace 窄结论。** R886：实取 v1 PDF，旧附录已有 RTE 44.2→74.8；旧 Table 7 80.69 未把分母/模板标清，而正文另报 CoT 48.11。v2 Table 7 与附录 L 明确 5.43（CoT）/4.13（无 CoT），接受为同族受影响引用的纠错，不说同协议突然下跌，LRA 不另计。R888：独立对 26/26 页原 PDF 规范词序比较，除版本日期外唯一文本增量为仓库链接；不等当日新 artifact。R899：v1 17 页未见三种子与对应补表；v2 S-VII T S6 明列三次，包括 Churches W4A4 下 TDQ `4.92 ± 0.28` vs LSQ `5.30 ± 0.04`，不可改写为每格方差都更小；S-VIII 的 U-Net 中层是有条件反侧，S-IX 小样本激活形态不证端到端指标。与会方补充为同族，日期不单凭会议日，不重计 TDQ 方法。
