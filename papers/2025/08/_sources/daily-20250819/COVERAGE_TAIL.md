# 08-19 · arXiv 后段有界补检

作者回到 2025-08-18 BJT 的[同一原榜](arxiv-cs-20250818-official.html)。只在合同列出的类别补查系统、训练、生成、Agent 评测各线的题名和近邻，词汇含训练、I/O、融合、测量、控制、注意力、记忆、数据、并行、蒸馏等同义入口；不把词命中当准入或让 635 项逐篇审阅。已签候选和版本不重读，只复查以下具名缺口。

## 本轮已读的正负样本

实际读取两栏相关样本的原榜完整题摘、Replacement 的状态字段；先处置确定的范围边界，具名待核仍是可执行工作。

- #397 Cross [Gaussian KRR](https://arxiv.org/abs/2508.11274v1) 是固定核参数的非参数回归收敛，未建立 foundation models 的训练或表示条件差额；#405 Cross [LKFMixer](https://arxiv.org/abs/2508.11391v1) 的卷积、频域与速度证据只及单任务超分辨率，未验证基础视觉表示或可分离的系统机制。#383 Cross [Conditional Diffusion Convergence](https://arxiv.org/abs/2508.10944v1) 的理论限定 CARD 分类/回归及预训练预测的条件压缩，未据该设定重写生成基础模型的训练或采样边界；只关当前贡献，不扩大理论外推。
- #289 New 的二元分类合成实验把校准和分布外不确定性分开，是近边对照；未给大模型概率接口、生成误差或有定义的可迁移缺口，不列候选。#102 New 的代码去噪只在一般修复信号上识别题摘，样本包含脚本域，未经可安全分离的非操作评价授权不深入，不采用生成、修复步骤或复现。#190 New 的具身重规划有模拟状态失配信号，当前不采实际控制或动作；只在能独立证明通用状态验收差额的非操作对照出现时定点推进。三项不把领域或风险边界写作论文主张被反驳。
- Replacement 的同期 comments 对撤回、纠错、重要实验字样做定点查验。#570 [DSConv](https://arxiv.org/abs/2508.06147)的评论明确撤回且原载荷为 pansharpening；#632 [MultiAiTutor](https://arxiv.org/abs/2508.08715)的当榜评论明确撤回以调整标题和图内容。两项不作正证、不评分，不把存在其他版本当作撤回版可用。其它已明确的实际版差 #525/#539/#547 参照独立记录；这不代表读了整栏全版本。

## 具名后批准入提议

| 原榜和对象 | 已见差额、限制及下一处必要证据 |
| --- | --- |
| #47 [BeyondWeb v1](https://arxiv.org/html/2508.10975v1#S4) | [作者 08-18 博文](https://www.datologyai.com/blog/beyondweb)与 arXiv 同家族。合成不是只放大教师：受测实验对照 RPJ、直接总结、主题生成与源文档重写，核 60:40 配比、重复样本/教师、生成总费、同 token 和同质量两个比较；不能称训练速度就是端到端净提升。建议 6，Ch27 的长期差额待实际 owner 比较。 |
| #71 [EMLIO v1](https://arxiv.org/html/2508.11035v1#S5) | 将逐个随机远端 fetch 变为服务端批序列化与 GPU 消费前重叠，性能和 I/O 能耗分开。同 VGG-19／ImageNet 10 GB，低 RTT 142.6 对 141.1 秒近乎相同而高 RTT 差异明显；2 MB 合成记录单 stream 反慢。核 NFSv4、DALI、网络和分母，只作视觉台架比较，不出 LLM 性能。建议 5。 |
| #40 [EVCtrl v1](https://arxiv.org/html/2508.10963v1#S3) | ControlNet 侧把条件特征的局部刷新与时间跳过分开；高范数与约束区域的相关并非真值。核空/实对照、控制一致性与画质代价、确切的 ControlNet 底座和采样配置，不外推所有扩散/无损。建议 6。 |

## 七条具名后批的实际停点

- #20 VSF、#223 NeMo、#322 finite-width NTK、#360 CoreEditor、#367 reward-guided decoding 的质量与反面读数、必要条件、Books 处置已写进 [实际日报 §3/4](../../19/README.md#4-证据与知识整合)，逐条候非作者读回。#223 刻意采用 Table 3 的单行，避免把该表的 84.83/11.05 与上方正文不同口径的 87.04/11.59 混算。#367 只认 arXiv 精确版的当期原榜；[ICCV 出版记录](https://openaccess.thecvf.com/content/ICCV2025/html/Manas_Controlling_Multimodal_LLMs_via_Reward-guided_Decoding_ICCV_2025_paper.html)为后期收录，不替本窗。
- #78 MV-ScanQA：[固定 README](https://raw.githubusercontent.com/matthewdm0816/MVScanQA/6bd23fd02a9de81a7589cea7cfce3ce4fc82c878/README.md)已有 TripAlign 与对应任务，提交时刻 08-15 23:58Z（08-16 BJT）不是当时公开的时间。会后 DOI 的[出版方注册元数据](https://api.crossref.org/works/10.1145/3746027.3758244) `published-online` 是 10-27，ACM 直连 403 未重试；也不替前期作者站可见时间。具名疑点是仓与项目页是否在论文前已公开同核心、或 v1 的跨视图分层是否为另一次技术披露；未取得可定日公开根稿前，不把仓提交当日期、不先放入正面证据或 Books。只在足以定日的前期原件或明确版差到达时重开。
- #66 Hell or High Water：[COLM 正式预论文集](https://proceedings.colm.cc/paper_files/paper/2025/hash/80e77d9ed2f74dcaf1a42cb1a2593559-Abstract-Conference.html)及[具名固定 PDF](https://openreview.net/pdf/30827c25a31a17f74cbb9a570f0d6f26a95ad034.pdf)同核，均不能为早期正文定日；[固定 README](https://raw.githubusercontent.com/JHU-CLSP/hell-or-high-water/1f6f1fbde8d4aa01d48180e0100aba8c5ebd410a/README.md)在 08-14T19:00:42Z 提交时已描述多步工具的故障恢复测试，提交或当下可见不等当时公开。只以具名发布、同核有日界的原档或本窗相对早件的实质增量重开。尚未证明更早或本窗为首次公开，不取风险操作、不进入 §3/4 或 Books。
