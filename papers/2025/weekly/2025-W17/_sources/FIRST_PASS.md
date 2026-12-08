# W17 首批准入与继续位置

窗口北京时间 2025-04-20～26，承接 [START](START.md)。首批五项已由主线独立校准，实际范围见[证据](EVIDENCE.md)。从 04-21～27 已验收的 Daily 和日级 Markdown 原始记录具名查重；没有重跑 Daily。此表保留初筛阶段的前提，事实更新以证据页和报告为准。

## 首批与代表排除

| 家族／事件 | 拟采用及原件 | 深度与边界 |
| --- | --- | --- |
| PyTorch 2.7.0 | [Release](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) BJT 04-24，[PyPI 首 wheel](https://pypi.org/pypi/torch/2.7.0/json) BJT 04-23，不把整理页时钟当首次上传。已查[官方发布文](https://pytorch.org/blog/pytorch-2-7/#beta-mega-cache)：需要先实际编译执行才保存 cache artifacts，另一端导入用于预填，不代版本/graph guards。另保 prototype CP 的 SDPA backend 限制及 release 已公开的 CUDA 12.2/535 初始化回归。 | 深入；下一步读 `v2.7.0` 的 compiler artifact 序列化/恢复和 CP 的执行选项，不从较新 cache 文档承诺跨平台可移植或性能；不把 FlexAttention/Blackwell 组合并成一项生产保证。 |
| Kubernetes v1.33 的 DRA | [GitHub v1.33.0](https://github.com/kubernetes/kubernetes/releases/tag/v1.33.0) 官方 UTC 04-23T17:44:49Z，BJT 04-24；[官博](https://kubernetes.io/blog/2025/04/23/kubernetes-v1-33-release/#structured-parameter-support) 的日签是 04-23。v1beta2 structured parameters 仍 beta；kubelet 与 driver 滚更允许保留 ResourceSlice，非滚更另有清理宽限。 | 深入，仅核 claim/schema、设备公布状态和滚更，不把单独 device health/network 或 alpha gate、稳定无关特性拼成“GPU DRA 已 GA”。下一步固定 tag 的 API 与 driver 注册路径，核生命周期对象不等已有 claim 被无条件保留。 |
| MAGI-1 | [Sand 日期卡](https://sand.ai/research/) 与[作者仓库](https://github.com/SandAI-org/MAGI-1) 的 04-21 代码和权重事件；当前 report 卡链到五月 arXiv，早期固定 [HF README](https://huggingface.co/sand-ai/MAGI-1/blob/63e3f1bfd027c6e8e66ff42ec7450d93d0f5a2b9/README.md) 指 [作者原 PDF 路径](https://static.magi.world/static/files/MAGI_1.pdf)。机制候选为块内共同去噪、块间严格因果和不等于不可变提交的重叠。 | 深入；先核当期制品的可读时间和版本，不能借官网日签归给五月论文所有细节。4.5B 权重公开按仓库 04-30，不回填 04-21。1 月 [Zhou 等人的 MAGI](https://arxiv.org/abs/2501.12389v1) 是另一家族，题名 `Taming Teacher Forcing for Masked Autoregressive Video Generation`，需先按题名/作者去重，不能因同名并档。 |
| MagiAttention | [04-21 独立 release card](https://sand.ai/research/)、[作者博客](https://sandai-org.github.io/MagiAttention/blog/#comp-load-balance)：packed mask 下，等 token 仍不等有效 QK 工作；等 chunk 数约束下另按 mask area 作近似 bin-packing，非全局最优。与 MAGI-1 应分开核训练 kernel。 | 深入；下一步固定历史仓库版本核首版实际 mask、分派和通信 API。当前博客/后续版本不作四月完整制品证明，不采用线性 scalability 或零成本通信。 |
| SGLang 0.4.5 两个 post | [post2](https://pypi.org/pypi/sglang/0.4.5.post2/json) BJT 04-21，[post3](https://pypi.org/pypi/sglang/0.4.5.post3/json) BJT 04-22。post2 的 XGrammar backend 新有词表 bitmask 应用的 Triton 路径及 CUDA 实现分派，不能说新语法；post3 增同角色的 NIXL manager/sender/receiver、buffer registration 和 completion 判断，`server_args.py` 默认仍 `mooncake`。 | 同家族深入，仅静态实现；用实际 wheel 比较，不安装、无运行或安全/性能保证。按版本和局部 backend 分开，NIXL 不是 PR 日期，也不是端到端 PD 首发；另有 DeepGEMM 新文件只触发定点检查，不自动认作上游新发行。 |

静态解包并核 PyPI 三 wheel 哈希：post1 `c9eca036f0e0988b37ac115907d11ff85debc1eb822b6429fb14bc9f49b440ce`；post2 `93ce6b6ca60093858bafb92c886e7fd3fe34370e6627e9f2713b555e2051622f`；post3 `8c90f034b5543b81accebb60663d0f19ea85c9d4875bbc92e4809a1ff461d2ea`。只按当前三个 wheel 的 `sglang/` Python 路径比，分别 90/57 路径变化，不等技术候选数。

代表排除：SGLang v0.4.6 Release、wheel 均 BJT 04-28；不从后版本差分倒写 W17。GPT Image 1 使用 [04-24 日报](../../../04/24/README.md#openai-gpt-image-1-images-api)具体接口结论。Kubernetes 中无关稳定特性及只见 beta 名称不做准入证据。暂停源不重开。

## 旧稿五项实际恢复

主线已独立取回以下 exact v1 HTML，因此撤掉旧稿“event-time full text unavailable”，**不另抓同一份来证明可用**。下表时间为主线实查的同 DOI `arxiv.content/findable`，左提交、右注册；还须逐件查题旨/核心对照与先前材料，不因读得见就直接准入。七份匹配 Daily README 和其日级 Markdown 来源/筛选记录未见这些精确 ID 或 Kubernetes v1.33，未检查与本次无关的所有附件。

| 原件 | submitted / registered (UTC) | 处置停点 |
| --- | --- | --- |
| [CameraBench](https://arxiv.org/html/2504.15376v1) | 04-21 18:34:57 / 04-23 01:48:50 | Wednesday New #40，BJT 04-23 arXiv 事件；Tuesday 原榜无。 |
| [Roll the Dice, but Look Before You Leap](https://arxiv.org/html/2504.15266v1) | 04-21 17:47:46 / 04-22 03:19:16 | Tuesday New #803，BJT 04-22；仅核普通图构造任务的训练目标和等预算对照。 |
| [RealisDance-DiT](https://arxiv.org/html/2504.14977v1) | 04-21 09:09:21 / 04-22 03:12:25 | Tuesday New #657，BJT 04-22；核扩散适配与旧 RealisDance，不承诺动作或时序普适。 |
| [All-Angles Bench](https://arxiv.org/html/2504.15280v1) | 04-21 17:59:53 / 04-22 03:19:35 | Tuesday New #810，BJT 04-22；核跨视图条件与标注/判分，不按规模准入。 |
| [Uni3C](https://arxiv.org/html/2504.14899v1) | 04-21 07:10:41 / 04-22 03:10:35 | Tuesday New #622，BJT 04-22；核视角/人物几何条件作用，视频生成不当物理控制证据。 |

榜位由主线只查五 ID，未扫描其它题摘或分类。 [Tuesday 原页](https://web.archive.org/web/20250422051319id_/https://arxiv.org/list/cs/new) 4,144,225 B，SHA-256 `7386d5cf4cbe042305aa1131db51250e2a91ad361fbb66646f4add9d63cd0a84`；[Wednesday 原页 #40](https://web.archive.org/web/20250423094601id_/https://arxiv.org/list/cs/new#item40) 2,089,731 B，SHA-256 `1a2b15e7656fc6f538f1a81d379a60620fc01f9097905412ec62be567f122b66`；均与 Daily 保存的回放哈希一致。作者以此转录归档，不重取、不外推全球首公开。
