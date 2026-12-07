# 2025-04-16 Daily：候选发现与独立交接

唯一窗口：北京时间 2025-04-15，UTC `[2025-04-14 16:00, 2025-04-15 16:00)`。作者记录，不是独立复核回执。

## 官方公告及首批切片

- [arXiv CS 官方原榜回放](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new) 实取 4,529,739 B，SHA-256 `4040b44bba8ceaaa74f5a3e4bb463c4dafee3e377631d87f56a3c648974a999b`；页头 `Showing new listings for Tuesday, 15 April 2025`，New 898 / Cross 70 / Replacement 556，合计 1,524 个原始条目，不是候选数。CDX 可定位本次回放与 `KL5GSIKURETPFRVEWASGQUVGK7VFWLHJ`，只用来定位，实际正文存 `/private/tmp/codex-daily-20250416.IBTHSp/arxiv-cs.html`。
- New/Cross 按推理调度、PD、KV、推测/约束生成、低比特、训练与后训练、VLM 及 Agent 评价检索，优先读具名匹配的题摘或正文。首批均是原榜 New 原生条目，不重复计同一 ID。不以 556 条 Replacement 作逐篇队列，相关重要变更走具名差分；跨类按原榜与具名线索停，不宣称非 CS 全量覆盖。

| 原榜锚点与精确版本 | 建议独立核的准入命题 |
| --- | --- |
| [#39](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item39) [SLOs-Serve v1](https://arxiv.org/html/2504.08784v1) | 分阶段/应用 SLO 进入 token 配额优化，联合选择 chunked prefill 和可选 speculation；不是独立列几条优先队列。 |
| [#74](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item74) [SD² v1](https://arxiv.org/html/2504.08838v1) | 草稿自蒸馏与非结构权重稀疏的接受长度/算术成本取舍；不把 MACs 当实测时延。 |
| [#218](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item218) [DISC v1](https://arxiv.org/html/2504.09135v1) | 对合法完整输出的条件分布，与逐 token 过滤分布不同；重要性采样的渐近性质与 GPU 并行前缀校验各自核。 |
| [#291](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item291) [DynaServe v1](https://arxiv.org/html/2504.09285v1) | 请求级可调 Lead/Follow 切点，Lead 可执行早期 decode，不能把它当固定在 prefill 结束的 PD。 |
| [#73](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item73) [VL-Rethinker v1](https://arxiv.org/html/2504.08837v1) | GRPO 中组内零优势与反思训练是两个命题，分别核 SSR、强制二次作答与等预算对照。 |
| [#672](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item672) [The Mirage of Performance Gains v1](https://arxiv.org/html/2504.10020v1) | 反证：POPE 二元输出的基率和采样方式会抬高分数；不得由此否定所有 contrastive decoding。[#55 DCD v1](https://arxiv.org/html/2504.08809v1) 是同榜具名对照，独立家族，另判。 |

## 首批代表排除及窗口反例

- 普通排除：[#12 Multimodal RAG Survey v1](https://arxiv.org/abs/2504.08748v1) 的题摘和导言是组件、基准和局限的综合，不提出新的检索或部署机制；[#67 ColonScopeX v1](https://arxiv.org/abs/2504.08824v1) 组合血样信号与病人元数据预测疾病，虽有多模态术语但不是本项目的大模型多模态机制。两项用于分层抽查，不代替其他明确排除的抽检。
- 具名窗界：[Seedream 3.0 Publications 稿卡](https://seed.bytedance.com/en/public_papers/seedream-3-0-technical-report?view_from=research) 实际标 04-15，含机制名与整体 4–8× 宣称；其“Download PDF”实际跳到 [arXiv 摘要](https://arxiv.org/abs/2504.11346)，没有本页同日受控实验正文。精确 v1 显示 `Tue, 15 Apr 2025 16:19:07 UTC`（最早提交都已是北京 04-16 00:19:07，不是公开时刻）；[官方详文](https://seed.bytedance.com/en/blog/seedream-3-0-text-to-image-model-technical-report-released) 标 04-16。暂不入表：按 04-15 已有日级稿卡判断，当前不足把加速归因给新机制；只有同日技术原件提供算法对照/适用配置才重开本窗，不借后稿补前，不移动既有日期。
- [Anthropic 官文](https://www.anthropic.com/news/research) 显示日级 Apr 15；但同机构 [04-20 News 实际原榜](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news) 中同 `slug=research`、同标题记录 `publishedOn=2025-04-15T16:35:00.000Z`，即北京 04-16 00:35，按精确同正文时间排出本窗。Jun 13 的工程稿也不向前补证。
- [OpenAI 非营利委员会顾问](https://openai.com/index/nonprofit-commission-advisors/) 是行政事项；官方 RSS 北京 04-15 21:00。同 RSS 的 GPT-4.1 北京 04-14 18:00、o3/o4-mini 与 Thinking with Images 北京 04-16 18:00，均非本窗，不重跑其日期。
- 具名协议对照：[#147 MCP Bridge v1](https://arxiv.org/pdf/2504.08999v1) HTML 404 后实际读精确 PDF，§3/Fig.1 把独立 REST gateway 接到既有 MCP transport，§3.5 给客户端例子，§4 把身份提供方、细粒度 ACL、连接池等列为未来工作；未给能独立证明隔离、兼容或端到端性能的受控测试。同期[官方 MCP 2025-03-26 版 Transports](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports) 已并列 stdio 与 Streamable HTTP，故不能采用「既有协议只能本地子进程」的说法。它是非上游的局部包装，不达到本窗协议/权限新机制门槛，不从分级确认推可安全执行任意工具。

## 作者继续处理，非首批签收事项

- [OpenAI Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/) 在准确窗内；核 v2 与 v1 的量测/减缓/放行职责差异，限防御性治理，不展开高风险技术路径。
- [Skywork-OR1-RL-Data](https://huggingface.co/api/datasets/Skywork/Skywork-OR1-RL-Data/commits/main) 是此前家族的窗内数据版本纠错；08:02:05Z `b48ac2ee70ae3dc5d6db769f232e8a966cb89240` 与 08:31:20Z `d3dd0aaddf1f74f14d37331b574ebf5746670645` 数据卡需与误发及原有机制主张对齐，不重复评分。
- [GLM-Z1-Rumination 窗内 commit](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/commit/6ae9ac6152a7d85761409d6d6ef201d9e8e8aeb1) `08:27:35Z`，与 parent `f6f6dfc8f25fe688f0a69fa12d5104845588420c` (`04-14 15:59:09Z`，北京 04-14 23:59:09) 定点对比；提交名本身不说明技术修订。

上述机构三项和 #55 DCD 已补 [实读证据](EVIDENCE.md)，并投影报告；请在次批核 OpenAI 流程差异、Skywork 同家族重要修订、Z.ai 文档改动的排除，以及 #55/#672 的因果范围和 #147 的协议反例。

## 续批已交独立

首批七个 v1 与两项具名外源已有[非作者回执](INDEPENDENT.md)，DCD 评分同步为 6。下表四个系统稿、Kimi 固定 diff 和 #147 具名排除均在[第二批实际回执](INDEPENDENT.md#第二批四项正文与代码差分复核)通过，不重审。

| 官方原榜或固定修订 | 准入及可复核证据 |
| --- | --- |
| [#321](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item321) [MoE-Lens v1](https://arxiv.org/html/2504.09345v1) | CPU KV 容量约束可摊销的专家搬运；[容量、吞吐与 CPU 争用反侧](EVIDENCE.md#moe-lens-v1)。 |
| [#442](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item442) [BROS v1](https://arxiv.org/html/2504.09590v1) | 两级请求相向使用块内 slot，冲突时只保存被覆盖 KV；[布局、恢复及偏置对照](EVIDENCE.md#bros-v1)。 |
| [#531](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item531) [HERMES v1](https://arxiv.org/html/2504.09775v1) | 推理前后阶段与网络能改变 batching 排序；[实测校准与模拟对模拟边界](EVIDENCE.md#hermes-v1)。 |
| [#820](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item820) [AlayaDB v1](https://arxiv.org/html/2504.10326v1) | 相对峰值阈值异于 Top-k 和累计 Top-p；[从预建索引出发的受限质量/成本](EVIDENCE.md#alayadb-v1)。 |
| [Kimi 官方固定修订](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53) | 新训练路由不是默认配置可跑；按[实际代码与配置](EVIDENCE.md#kimi-vl-thinking-窗内训练代码修订)定点复核，不重审原模型。 |

本批模型/工程口径内没有额外共享书稿写入。其余 New/Cross/Replacement 任务按主题推进，具名停点见报告 §5。

## 训练、低比特与修订补检停点

第三批五个精确 v1 的必要证据已落[证据分批](EVIDENCE.md#第三批训练和低比特证据)，已进 §3，尚无分项独立签收。下列是逐项范围和反侧入口：

- [#303 Lumos v1](https://arxiv.org/html/2504.09307v1)：训练 trace 建图时的计算/通信跨 stream 依赖，以及从原 trace 推新配置的边界；分别验同配置 replay 与新配置估算。
- [#491 GRPO-LEAD v1](https://arxiv.org/html/2504.09696v1) 和 [#498 DUMP v1](https://arxiv.org/html/2504.09710v1)：前者在已采组里更改 reward／优势幅度，后者决定下一批从哪个来源取题，两者也不是抽历史轨迹。LEAD 保表 1 的准确率和长度，Cons@32 原定义冲突不采用；DUMP 保测试 reward 与合成、非等 token 的边界。
- [#265 DL-QAT v1](https://arxiv.org/html/2504.09223v1) 和 [#459 QEP v1](https://arxiv.org/html/2504.09629v1)：训练量化空间的低秩幅值/方向，与 PTQ 中显式补偿上游量化误差分开；不把训练参数占比或校准时间等同部署吞吐。
- [#179 PQS v1](https://arxiv.org/html/2504.09064v1) 作为暂不进候选的近域对照：排序配合高稀疏能减少窄累加过流，但 Fig.5 绑定约 80–95% 稀疏、MNIST/CIFAR10 的短点积；现阶段没有把排序、缓冲或重排和典型 LLM 长 reduction 的完整成本接通。只作层内数值可行性线索，不用标题把它算作 LLM kernel 证据。
- [#1015 AdaDim v4](https://arxiv.org/html/2309.15531v4) 是真 Replacement，非首次公开；[v3](https://arxiv.org/html/2309.15531v3) 与 v4 HTML 实取 246,801/246,923 B。188 个规范化标题、段落、表行和图注明文一致；HTML 剩余差分是作者通信脚注、版本时间/链接和图资产路径版本后缀，未见本窗机制或评价变化。没有逐个下载图资产，不把 HTML 相等说成两份 PDF 字节相同；暂按非重要修订排除。
- [#1102 MimiQ v4](https://arxiv.org/html/2407.20021v4) 与 [v3](https://arxiv.org/html/2407.20021v3) 实取 486,264/251,384 B；v4 扩展稿的[成本表和位宽敏感性](EVIDENCE.md#mimiq-v4-重要修订)支持修订合成量与准备预算的判断，已按重要修订处置，不重复评分，不重读与采用无关的附件。
