# 2023-12-13 独立校准交接：系统补筛与机构日切

作者补筛，未深化待校准项。来源窗 BJT 2023-12-12，UTC 12-11 16:00（含）～12-12 16:00（不含）。沿用当日 [05:11:04Z](https://web.archive.org/web/20231212051104id_/https://arxiv.org/list/cs/new) 和 [15:51:55Z](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new) 真实三栏；逐项读下面 New 的同期完整题摘。公开归属用旧榜，非上传日。关键词补切 `checkpoint|pipeline parallel|collective|mixture|asynchron|serving|speculative|memory efficient|activation|quantiz|schedul|KV|throughput|load balanc|sparse|compiler|kernel` 后排除数学/通讯/边缘应用无 AI 机制者，非全量完结。

| 位置和精确材料 | 拟准入及后续证据指向 |
| --- | --- |
| N67 [ESPN](https://arxiv.org/abs/2312.05417v1) | 2+2+3=7，Ch76。仅审多向量召回结束后重排表置 SSD、在何处预取，与候选、I/O 队列和 GPU 消费能否重叠；拆 hit-rate、单阶段最大倍率、端到端与长批时延。 [ACM 同家族后版](https://doi.org/10.1145/3652024.3665515)是 2024-06，不拿其新增指标填 v1。 |
| N74 [LDM PTQ](https://arxiv.org/abs/2312.05431v1) | 2+2+2=6，Ch49。量化噪声相对信号的指标用于选模块/时步的精度岛，和全局统一位宽分开；须核代理与生成指标、实际设备是否运行。R899 是不同的 [TDQ 旧家族](https://arxiv.org/abs/2306.02316)，不把两篇概括成同一机制。 |
| N173 [JITSPMM](https://arxiv.org/abs/2312.05639v1) | 2+2+2=6，Ch49 编译特化的 CPU 对照，仅拟报告。稀疏模式运行时已知才做指令专化，可消分支但有 JIT/缓存代价；需要资源、摊销、矩阵复用与 MKL 反侧，不外推 GPU 或推理全链。后续 [CGO 2024 目录](https://dblp.org/rec/conf/cgo/FuRH24.html)不代本窗 v1。 |
| N213 [FP8-BERT v1](https://arxiv.org/abs/2312.05725v1) | 2+2+2=6，Ch49。按真实格式 PTQ 等协议比较 INT8 与任务准确率；检查哪些是表示模拟、真硬件支持与哪个测量，不由 H100 支持 FP8 签实际运行或速度。紧邻次窗有 Replace 信号，日期隔开，只核 v1。 |
| N402 [Spreeze](https://arxiv.org/abs/2312.06126v1) | 2+2+1=5，Ch31。仅审采样、更新、评估异步拆分与双 GPU actor/critic 独立工作，分别留样本/s、update/s、样本年龄和收敛/墙钟，不用单机模拟效率当扩展到大模型的保证。 |
| N202 [SINGD](https://arxiv.org/abs/2312.05705v1) | **早工件已证，不重收方法首发。** [PyPI 0.0.1 JSON](https://pypi.org/pypi/singd/0.0.1/json) HTTP 200，wheel 2023-10-31 19:21:26Z 已公开；下载只读其 METADATA 及 structures，文件 SHA-256 `e8abaac069eb7d599a98e05f36aa3630cd88b0730e0dc2719e0e23d51a13c7ee`，说明已是 KFAC-like structured inverse-free 优化器，实有 block diagonal、hierarchical、Toeplitz 等实现；[OPT2023 同题原件](https://opt-ml.org/papers/2023/paper34.pdf)另证同核心文字。早代码不证明本窗论文实验已公开，若能确认本窗新增的低精度对照才审差额。 |

代表性明确排除：N66 `2312.05416` 为通用可拆作业排程，没有 AI 训练或推理约束/证据；N86 `2312.05451` 为楼宇电池调度；N243 `2312.05770` 为异步联邦方法，非所提 GPU 训练或 LLM 分布式执行时钟，只有独立的通用采纳信号再开。N127 KEN 的 eBPF 端是操作系统扩展场景，本轮不采内核生成工作流或运行细节，未来只可定点重新判断与本项目相关的非操作性验证边界。

## 三项 Replace 父子确版

三组 PDF 实取，两份当日榜归案相同。以下为作者初筛，等非作者校准后才深化受影响证据。

| 位置 | 窄处置 |
| --- | --- |
| R886 [RWKV v1](https://arxiv.org/pdf/2305.13048v1) → [v2](https://arxiv.org/html/2305.13048v2) | **只拟收纠错与版本证据。** v1 附录 J/T6 已有 RTE 44.2→74.8，非 v2 新实证；v1 T7 的 MathQA RWKV adapted 80.69（文内 with CoT 48.11）与 v2 附录 L/T7 的 5.43（无 CoT 4.13）不同，而且结论反向。没有同一权重、模板解析和评测快照的直接证据，不能写成同协议下“性能骤降”，只能更正所引用版本和不能继承的结果。v2 新列的 LRA T4 在 [EMNLP 同题原件 §J.2](https://aclanthology.org/2023.findings-emnlp.936.pdf)已有相同数值（Pathfinder 58.42、Path-X 未出值）；会议 [12-06～10](https://aclanthology.org/events/emnlp-2023/)在窗前，但会期不单独证明 PDF 首公开；先不按 LRA 另计。 |
| R888 [WTA-CRS v1](https://arxiv.org/pdf/2305.15265v1) → [v2](https://arxiv.org/pdf/2305.15265v2) | **本文修订不准入新机制。** 同 26 页，提取规范化差分仅版本/日期及 [作者仓](https://github.com/zirui-ray-liu/WTACRS)新增链接；不把指针当工件首公开。只有可定日的新代码或同期技术工件再作为独立信号。 |
| R899 [TDQ v1](https://arxiv.org/pdf/2306.02316v1) → [v2](https://arxiv.org/html/2306.02316v2) | **拟窄收追加诊断与反侧，归属按 Replace，非方法首发。** v2 S-VII/T S6 新三种随机种子比较，S-VIII 的 U-Net 中层反侧以及 S-IX 的 text-conditioned Stable Diffusion 激活轨迹局部比较（12 张、三个 prompt），不等该模型低位质量或真设备端到端加速。同期 [NeurIPS 补充原件 §7–9](https://papers.nips.cc/paper_files/paper/2023/file/983591c3e9a0dc94a99134b3238bbe52-Supplemental-Conference.pdf)有相同三种子数字与 Stable Diffusion 对照，与 [poster](https://neurips.cc/virtual/2023/poster/72396)并作一个家族；只有可定时的早 PDF 才改此次增量归属。 |

## 同日机构原件

- [OpenAI Research 12:26:30Z](https://web.archive.org/web/20231212122630id_/https://openai.com/research/)真实 HTTP 200、解压后 331354 bytes、标题 Research index，21 条内容/栏目路径（另有 `_payload`），如 GPT-4、Process Supervision 和 DALL-E 3 system card 均为旧内容线索；同期 [Blog 12:30:52Z](https://web.archive.org/web/20231212123052id_/https://openai.com/blog)本次 429。单帧不代完整历史目录。Anthropic Research/News exact CDX 返回 503，未取得目录本体。
- [Meta Research 08:04:57Z](https://web.archive.org/web/20231212080457id_/https://ai.meta.com/research/)真实 HTTP 200、249728 bytes、标题 Research - AI at Meta；[Meta Blog 08:04:53Z](https://web.archive.org/web/20231212080453id_/https://ai.meta.com/blog/) HTTP 200、148455 bytes、标题 AI at Meta Blog，12 条可见文章路径含 Purple Llama、Ego-Exo4D、Audiobox、Seamless。页面截至当窗这个时点可见，不把已有旧标题当本窗新发；更多日期要具名原文或同期完整目录。Kimi Blog、MiniMax 主国际域、ERNIE 技术博客 exact CDX 回 HTTP 200 无记录，MiniMax 国内镜像 503；这些返回都不判零。
- GitHub 日期页均用 UTC 两端、实际逐提交 `committedDate` 再换 BJT。Qwen、DeepSeek LLM、DeepSeek Coder、CogVLM 的 `main` HTTP 200、到页终点未见本窗提交；Qwen-VL 该页明确 `No commits history`，只是此分支日切。ChatGLM3 真返回 [ae197ea](https://github.com/zai-org/ChatGLM3/commit/ae197ea3ac451bc87e9738945ae66e93f52df909.patch)、[b309b0e](https://github.com/zai-org/ChatGLM3/commit/b309b0e4e0c46314d55439b9ba8c6e32da93007d.patch)、[b559b68](https://github.com/zai-org/ChatGLM3/commit/b559b683ce06416c5bae84acde1bd13a5a8073a6.patch)，精确 Git 时钟折为 12-11 08:28:55Z / 09:08:09Z 和 12-12 02:28:48Z；前两项实际在 BJT 窗外（页面日期筛选回带），不是本窗新发布。窗内 Git 时间的 b559b68 只补已有文档汉化和小标题，不重计新部署，且原件 `pushedDate` 无值。三差分均 200 且只改一个部署 Markdown，不能证引擎实测。首文档本身如需重开须真实归窗的公开事件，非本日报候选。
- [DeepMind 目录 p7](https://deepmind.google/research/publications/page/7/)可见五个 12-12 日历标签。逐个打开作者机构条目：[XTR](https://deepmind.google/research/publications/84309/)有 [4 月 arXiv v1](https://arxiv.org/abs/2304.01982v1)同核心，不重计；[Video-first](https://deepmind.google/research/publications/60675/)当前链接 [2312.07395](https://arxiv.org/abs/2312.07395v1)，该 v1 提交已越本窗 16:00Z 右界，不把无时区目录日期当正文证据；等当窗可读的官方同核心原件以重判。其余三项已定位 [Continual RL 作者正文](https://david-abel.github.io/crl.pdf)、[线性 RL 会稿](https://papers.nips.cc/paper_files/paper/2023/hash/b973a107336177a274069cefb011244c-Abstract-Conference.html)、[Schema 会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/5bc3356e0fa1753fff7e8d6628e71b22-Paper-Conference.pdf)，下一步只核早稿或具体当窗技术差额，目录标签不直接判日期。
