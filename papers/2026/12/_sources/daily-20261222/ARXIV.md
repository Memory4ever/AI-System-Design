# 2026-12-22 Daily：arXiv 入口与筛选边界

北京 2026-12-21 全天，[官方排程](https://info.arxiv.org/help/availability.html#announcement-schedule)的周日 20:00 EST 是本窗 09:00；下一批周一 20:00 EST 在北京 12-22。[cs.CL RSS](https://rss.arxiv.org/rss/cs.CL) 的 channel／item 日期标 Monday 21 Dec，但不以 RSS 统一日头作为每篇精确发布时间。以下实际打开的 `new?show=2000` 页面均标 Monday, 21 December 2026，第三列将跨列修订与本列修订同放官方 Replacement；没有剩页。只按本窗，不用 Catchup。

| 分类 | New／Cross／Replacement | 三个列表的末项基础 ID |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 67／45／49 | 2612.31293／2612.31328／2612.27214 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 143／121／158 | 2612.31361／2612.31360／2612.29447 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 105／163／131 | 2612.31313／2612.31345／2612.28947 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 28／12／10 | 2612.31162／2612.31242／2609.30581 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 156／44／104 | 2612.31363／2612.31306／2612.28101 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 80／13／36 | 2612.31359／2612.31180／2612.27786 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 11／4／3 | 2612.31236／2612.30879／2612.19170 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 1／4／6 | 2612.29792／2612.30258／2612.14168 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 4／2／1 | 2612.30388／2612.29818／2612.16465 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 2／3／4 | 2612.30823／2612.30449／2612.14168 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 13／5／8 | 2612.31336／2612.30707／2611.10538 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 10／8／8 | 2612.31238／2612.31265／2612.26621 |

宽目录是实际覆盖入口，不是全文工作队列。语言/模型分线按语言模型学习、表示、训练、数字奖励、推理策略、检索/记忆、编排和 Evaluation 条件选题摘与补查；系统分线按训练运行与低精度、推理服务、加速布局、通信／状态与延迟期限、多模态表示/生成、观测—动作的世界模型及 VLA 证据筛选。按基础 ID、跨类和已公开同核心版本去重，修订用官方 feed 确版对照，先找实质变化再决定必要原件。候选不是目录去重后的总条数。

## 校准与代表排除

- [Web2LongTraj v1](https://arxiv.org/abs/2612.29491v1)：[OpenReview 精确题名](https://openreview.net/forum?id=96sojUA2ug)官方记录公开日期在 10 月、同核心机制及主要对照，当前 arXiv 是同核心再次公开，不计全新系统设计。首发日期不挪到 12-21。
- 更早核心公开的题名定点核验还包括 10-03 的 [DuetHarness](https://openreview.net/forum?id=hi2kjQQnyN)、[ACTS](https://openreview.net/forum?id=4tJjN1SYkM)、[InScribe](https://openreview.net/forum?id=avHGXaqphZ)、[Drifting and Merging](https://openreview.net/forum?id=rfgZPSOF2L)、[RODS](https://openreview.net/forum?id=Ox9DSPL87u)、[GRCT](https://openreview.net/forum?id=jVNW9uXxLg)及 10-04 的 [DUAL-AudioBench](https://openreview.net/forum?id=twm9L0wyXT)；公开字段及主机制／主要结果足够排除本窗首发，但不宣称全部正文逐字相同。
- FLiTo 的[作者 Pages 成功部署回执](https://api.github.com/repos/apple-aiml-research/ml-flito/deployments/8583163430/statuses)为 `2026-12-15T23:05:21Z`（北京 12-16），[对应不可变部署文件](https://raw.githubusercontent.com/apple-aiml-research/ml-flito/ffa81a730baa8eec5ab04d66446f800d59c95d50/index.html)已有同核心机制。Jina v5.1 同核心见[官方 12-19 发布](https://jina.ai/news/jina-embeddings-v5-1-omni-stronger-image-audio-and-video-embeddings-at-the-same-size/)。NOCA 本窗仅重复核心，已有 [12-18 防御架构与评价发布](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)及[制品](https://github.com/NVIDIA/NOCA/releases/tag/v0.0.1)；不另查攻击细节。
- [Tessera／FluidGPU v4](https://arxiv.org/pdf/2604.10180v4)与 v3 在设计、表 4、集群图和关键结论的抽核未见实质变化，v4 是附属单位及会议信息。LePallas [v2](https://arxiv.org/abs/2612.14168v2)抽核无新系统结论；不因同日 Replacement 入选。当前采用的实质修订逐条列于报告，未采用撤回稿。
- [HPX 集合](https://arxiv.org/abs/2612.29707)是通用 CPU runtime 的局部集合；[SPEC instrumentation](https://arxiv.org/abs/2612.29818)是通用 OS 测量；[边缘能耗拟合](https://arxiv.org/abs/2612.30823)针对固定的小 CNN 负载。本窗口这三项均未见对基础模型运行边界的证据差额，不按高性能或测评关键词保留。
- 电网与超声等领域应用保留在范围外；识别性能或增加评测集本身不构成 AI-System 贡献。涉及攻击复制或其他不在约定范围的细节不采、不扩审。
- PSWS 的[公开 OpenReview 记录](https://openreview.net/forum?id=7sKKYx83bJ)已在 10-03 公开并于 11-19 记录同一目标匹配对照；当窗 arXiv 不重复计。已有作者核心公开才作日期排除，不能仅因任务窄就挪日期。
