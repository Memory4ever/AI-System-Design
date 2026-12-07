# 2026-W38：来源、取舍与复核停点

窗口为 2026-09-13～19 BJT，归档周日为 09-20。报告作者 `/root/w42_rebuild`。具名本地分支/远端跟踪引用/标签的按路径 `git log` 不含 W38，开跑前工作树无该路径；年度 Git 归档核对的旧 Weekly 止于 W34。未找到可保持旧候选日期的 W38 原稿，不推断任意其他介质无备份。

## 日级复用

| Daily | 已独立验收的原滚动窗（BJT） | 本次复用自然日 | §3 arXiv / 其他 / 已知窗外官方行 |
| --- | --- | --- | --- |
| [09-14](../../../09/14/README.md) | 09-13 09:00～09-14 09:00 | 09-13 | 109 / 1 / 0 |
| [09-15](../../../09/15/README.md) | 09-14 09:00～09-15 09:00 | 09-14 | 54 / 3 / 0 |
| [09-16](../../../09/16/README.md) | 09-15 09:00～09-16 09:00 | 09-15 | 72 / 3 / 0 |
| [09-17](../../../09/17/README.md) | 09-16 09:00～09-17 09:00 | 09-16 | 31 / 1 / 0 |
| [09-18](../../../09/18/README.md) | 09-17 09:00～09-18 09:00 | 09-17 | 74 / 5 / 0 |
| [09-19](../../../09/19/README.md) | 09-18 09:00～09-19 09:00 | 09-18 | 144 / 5 / 0 |
| [09-20](../../../09/20/README.md) | 09-19 09:00～09-20 09:00 | 09-19 | 0 / 6 / 2 |

直接解析各页 §3 的主候选链接；arXiv 基 ID 去掉 `vN` 后 484 个，其他 24 条原记录。09-20 的 01:27:56、02:03:00 两条旧记录只按本地日期辨识在周末界外，不访问受停源、不移除原证或更改原 Books。年清单的七份 Daily 接收不授本周每个动态目录全覆盖。以审计过的 §2/§5、精确正文和既有处置复用，不重扫 arXiv、每日源或跨日材料。仅已触发的 OpenReview 从 09-18 按 CAWM/Tri-Metric 两材料引用原停点，其他按需入口没有独立事件触发；DeepSpeed 所用 opt-in transport 不当作 DeepEP 项目新机制发布。腾讯混元全源本次暂停，无访问、重试、绕行或委派。

## 周级精确事件与停止规则

29 个周级入口依正文 §2 检查。GitHub 用同次运行已取得的 `/repos/<owner>/<repo>/releases?per_page=30` 首页公开元数据，检查前后界；未满 30 则见末项/空列。以 `published_at` 加 8 小时映射北京日期；只对入窗 release 和必要具名纠错、修订或版本溯源打开精确 primary source；403 请求没有改道重试。当前只采用公发原件和已保存时钟结果，不推断未发布 commit 全量。

| 家族 / 工件 | 首发标识 / 日期依据 | 已读决定域与停止点 |
| --- | --- | --- |
| [MagiAttention](https://api.github.com/repos/SandAI-org/MagiAttention/releases?per_page=30) | `v1.1.2 09-15T09:47:22Z`；`.3 10:47:27Z`；`.4 10:47:48Z`；`.5 10:48:07Z`；`.6 09-18T05:05:44Z` | v1.1.2 New Features、Compatibility（149–161/185–188）；v1.1.3 New Features、Known Limitations（149–154/178–180）；v1.1.4 taxonomy、LoopQ/K、TMA/fallback 与 strict precompile（149–180）；v1.1.5 head_dim_v 192/128 与 256/256（167–181）；v1.1.6 runtime range、CI trusted marker 与兼容说明（146–178/187–211）。采用代码路径/支持范围，不把 release 内实验比较外推；随 .6 一起列出的 Dynamic Attention Solver 文档 [PR #345](https://github.com/SandAI-org/MagiAttention/pull/345) 已于 08-07 合入，不另列家族。 |
| [DeepSpeed](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=30) | `v0.19.7 09-16T22:00:09Z` → 09-17 06:00:09 BJT | [PR #8317](https://github.com/deepspeedai/DeepSpeed/pull/8317) 168–212/layout、前后向同路与 GPU/Fake-A2A 测试差别。Release 146–173 用于对照 ZeRO 导出、AutoTP、DeepEP opt-in 和 guards；[#8328](https://github.com/deepspeedai/DeepSpeed/pull/8328) 请求未恢复正文，对这项只记录发行索引，不采用 Guard 精确行为。 |
| [NCCL](https://api.github.com/repos/NVIDIA/nccl/releases?per_page=30) | `v2.32.3-1 09-17T21:09:42Z` → 09-18 05:09:42 BJT | Release `12df1a1` 144–167；[同版 Types](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2323/user-guide/docs/api/types.html#ncclcollconfig-t) 469–479 和 [RAS](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2323/user-guide/docs/troubleshooting/ras.html) 39–62。不能与 09-23 UTC 发布的 `nccl4py-v0.6.0` 的后续 device-contract 更新合并日期；后者 Ch36 实际正文已承载同一 event 概念。 |
| [SGLang](https://api.github.com/repos/sgl-project/sglang/releases?per_page=30) | `v0.5.20 09-18T22:41:33Z` → 09-19 06:41:33 BJT | [#33824](https://github.com/sgl-project/sglang/pull/33824) 119/150–218：09-04 合入，承接早期 #22250，不称本周首发模拟器；[#39122](https://github.com/sgl-project/sglang/pull/39122) 119/138/150–171：09-11 讨论、09-13 合入，核入站/迁移及 fixtures 后记稳定交付；release Breaking Changes 和 `#36228/#38293` 发行条目，未独立运行或从不可读 PR 补保证。 |
| [Goodfire](https://www.goodfire.com/research/reward-hacking-activation-monitors) 与 [Prime 个案](https://www.primeintellect.ai/case-study/goodfire) | 同为 09-17 的作者研究及其配套个案；公开件未提供可比较精确 BJT 时分 | Goodfire 作者正文 138–160 的 matched-FPR 对照与分级作用只作测量例；Prime 30–38 的平台/统一环境契约不是独立实验。排除操作性细节、攻击途径、代码/流程以及「能自动确认或阻断」的推论。当前 Ch72 的廉价 probe 不直授动作的条款已经明确。 |
| [Megatron 0.19.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.19.2) | `09-18T19:40:26Z` → 09-19 03:40:26 BJT，稳定 tag `4b4acac` | [#6135](https://github.com/NVIDIA/Megatron-LM/pull/6135) 主干 09-09，原 PR 174–207 仅把 FP4/FP8 上下文应用到 overlap schedule 的细粒度 forward node，MTP 明确排除 FP4；[#7198](https://github.com/NVIDIA/Megatron-LM/pull/7198) 09-10 已回植。旧主干原件及语义不重评；本窗 stable 交付值得保，不能把依赖升级或本地 lint/compile 写成数值/GPU 回归通过。 |
| [FlashInfer RC3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.0rc3) | `09-16T10:06:25Z` → 09-16 18:06:25 BJT | [#5216](https://github.com/flashinfer-ai/flashinfer/pull/5216) Motivation 和 Blast radius；仅 RC 分支测试 inventory 移除未交付 MiniMax H3 注册表条目，发布代码未改。和 10 月不同版本的 RC3、stable 混用会制造错误日期。 |
| [PC-ALM](https://sakana.ai/pc-alm/) | 09-14 author blog 同题核心；[原 v1](https://arxiv.org/abs/2605.31022v1) 提交 `05-29T08:54:21Z`；[arXiv 公告规则](https://info.arxiv.org/help/availability.html) 的最早 Sun 20:00 EDT 为 **06-01 08:00 BJT**，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2605.31022) `arxiv.content/findable` 登记 `06-01T02:15:28Z` = 同日 10:15:28，均非实际打开时分；v2 为 `11-11T06:44:50Z` | 本周 blog 展示的 augmented Lagrangian、dual ascent、深层局部 credit 信号属 v1 核心；博客日期不代早版公告。未核出本周独立论文修订或能独立评分的技术工件差额；不把博客当作新的权重、硬件或训练效率证明。09-17 [Chat](https://sakana.ai/chat-fugumax/) 仅新对话的可见/可关闭记忆表面，无存储、一致性或 durable delete 合同。 |
| [EverMind Blog](https://evermind.ai/blogs) 与 [EverOS](https://api.github.com/repos/EverMind-AI/EverOS/releases?per_page=30) | 09-04 Multi-round Retrieval 早于窗；09-18～14 七个可见有日期条目；release `v1.3.1 09-08` → 同后续家族 `09-24` | 09-18 run history；09-17 memory-first vs scaffold；09-16 两篇 memory 工具比较；09-15 memory auditability；09-14 Dot AI 迁移和 EverMe 安装。以上是指南/功能入口，没有披露归因比较、验证协议或本周新 release semantics；站点不保证全部历史研究。 |

## Books 判据与独立复核

Ch36「数据可用、存储可回收与同步会话可复用不是同一种完成」实际解释 NCCL launch/readiness、全 rank 与 event 跨等待/graph 的寿命和旧 CUDA 降级。DeepSpeed 只补现实失败夹具而不为现有 tensor layout/可见性/自动微分方向原则改写。Ch49 的 attention 后端/tile/layout+部署 gate 已能承载 Magi 指数—layout—backend 的分工。Ch56 同时保留状态反馈链与 shadow/canary 校准退路；真实 scheduler 加预测器是 SGLang 的特定实例而非新的调度原理。Ch72「输出/上下文和第一级 probe」已把廉价 signal 接到第二级验证。SGLang Responses 的最终 owner 决定与后置复核见正文 §4/§6。

`/root` 独立核完精确原件、关键关闭项及其范围后，确认 SGLang 具体兼容例仅保报告、不增加 Ch51/Ch55 正文。已区分 #33824/#39122 的早期合入与稳定版事件。本文件是作者证据定位，签字和范围以[正文 §6](../README.md#6-复核)为准。无文件对其他周、Daily、Books/索引或 Learning State 的写入。
