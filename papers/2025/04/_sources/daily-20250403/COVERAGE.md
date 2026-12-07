# 04-03 Daily：作者侧日级收口

仅北京时间 2025-04-02。此前的 [ROUND3](ROUND3.md) 由非作者另核，本页不重做其独立工作。以下是之后处理的定点来源与筛选。

## MLCommons 按需触发

- [v5.0 结果原公告](https://mlcommons.org/2025/04/mlperf-inference-v5-0-results/)的 HTML `article:published_time` 和 JSON-LD `datePublished` 均为 `2025-04-02T15:00:00+00:00`，北京 04-02 23:00。[两项 LLM 评测设计原说明](https://mlcommons.org/2025/04/llm-inference-v5/)对应两字段均为 `2025-04-02T14:58:06+00:00`，北京 04-02 22:58:06。两页是同轮结果与方法，记一个正式发布事件；[官方 v5.0 提交说明](https://docs.mlcommons.org/inference/index_gh/#mlperf-inference-v50-submission-deadline-february-28-2025)已列 02-28 截止和此前 seed，不把 04-02 当规则第一次可见。
- 深入受影响的协议差额，不扫榜单：同一 Llama 2 Chat 70B 的标准档 Server P99 TTFT/TPOT 为 2000/200 ms，本轮 Interactive 仍用 OpenOrca/ROUGE，而限值是 450/40 ms；[v5.0 版本 LoadGen 配置](https://github.com/mlcommons/inference/blob/v5.0/loadgen/mlperf.conf)可核标准档及 405B 的 6000/175 ms，Interactive 限值以该轮官方技术说明为准，不假称它已在所读 tag 的默认配置中。Llama 3.1 405B Instruct 不是更紧的 70B 档：输入/输出均值约 9400/680 tokens，混合长上下文任务，Closed 阈值为 FP16 reference 的 99%；ROUGE-L/EM 按任务区分。Offline 吞吐与满足 Server 尾延迟的负载边界不能换算；模型的名义 128K 长度也不是该负载均值。
- 已读官方结果与技术说明并定位 [正式结果仓](https://github.com/mlcommons/inference_results_v5.0)，未测或采用厂商单项成绩。2+2+2=6；协议变更定点深入，窄结论是同模型的结果只能在各自的双尾门槛和同口径负载下比较，不是 Interactive 使硬件变快。仅报告：Ch56 §目标函数不止吞吐已先约定质量、请求人口、时间口径再建立 SLO 内的 goodput；Ch66 已把实际负载、质量与性能合验。无 Books 写入。

## 原榜分页与分层筛选

[官方 CS 原榜](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)底部与顶部相同，`more` 和 `all` 非链接，只有 `fewer`；三段均是 showing 全段条数。除前批查过的主题外，本轮有界筛选端侧模型可行性、加速器/编译/量化、跨架构视觉蒸馏、统一视觉 codec、无线 MoE 与视觉 token 去冗余；标题关键词（inference、serving、kernel、compiler、quantization、GPU、distillation、MoE、token pruning 等）只缩小入口，以下按实际题摘和必要证据判定。停于 New #2/#20/#264/#367/#450 与 Replacement #756/#777 七个定点；不追无具名的历史全文，不把段间榜位声称逐项过筛。

| 原榜 | 分层处置 |
| --- | --- |
| New #2 [端侧 LLM 测量 v1](https://arxiv.org/html/2504.00002v1#S4) | 范围内但不准入。§4.1–4.2 的移动、边缘、云有真实测量，三路计时边界不同：边缘不计网络，云计网络及无法分离的等待；边缘 CPU 与 GPU 的内存账也不是同一边界。移动软硬件、部署栈和模型变体一起改变，质量只手工察看，不能从此隔离量化或推出端云切换阈值。这个排除不是以非数据中心为理由。 |
| New #20 [ViT-Linearizer v1](https://arxiv.org/html/2504.00037v1) | 2+2+2=6，标准。§3.2–3.3 的固定 ViT 给教师表征；学生联合学习可见 token 激活匹配与遮罩位置表征预测。Table 6(c) 可见位置 vs 全位置的 ImageNet-1K top-1 84.3→83.4、ADE20K mIoU 51.3→49.0；全位置多监督并不必然更好。作者的遮罩位置泄漏是解释，不由这一对照单独识别。Table 4 同 CLIP ViT-B 对 Adventurer-B：448² 输入是 95 vs 199 图/秒、85.3% vs 85.0%；不是任意输入或完整多模态链路，Table 3 只测 encoder。Ch29 已要求 hidden 对齐的坐标和消费者另验；仅报告这一遮罩/表征工作点。 |
| New #264 [NeuraLUT-Assemble v1](https://arxiv.org/abs/2504.00592v1) | 完整题摘确有小 LUT 拼接和混合精度，不是按传统小模型一律排除；但拟证明的是有限 fan-in LUT/小 MLP 电路工作点，例证没有语言/多模态 backbone、中间状态或执行资源链可支撑本次主线判断。止于范围，不搬 area-delay 到 GPU/模型服务。 |
| New #367 [无线通道感知 MoE v1](https://arxiv.org/abs/2504.00819v1) | 完整题摘是无线客户端接收有噪 feature、用 SNR 影响 expert 可用质量，不是数据中心 MoE 的 routing/dispatch 或排队；所报无可移植的语言模型或执行配置证据，止于范围，不以名称采用。 |
| New #450 [MergeVQ v1](https://arxiv.org/html/2504.00999v1) | 2+2+2=6，标准。§3.1–3.3 的离散语义 token 与空间映射分开，重建需要恢复位置；Table 4 的 G+R 256→144 tokens，ImageNet-1K 线性读出 48.6→51.0 同时 rFID 2.15→3.07。§4.1 的 raster MergeAR 另用训练 mask 和位置缓存保代表项，不同于 §4.2 的随机顺序恢复；Table 5 的同 G tokenizer、同为 1024 token 列的 gFID 3.14→3.05 不证明 wall-clock、KV 无损或任意视觉任务。Ch23 已讲理解/重建的内部责任与共同容量，保两种生成约束及其有限对照，仅报告。[作者首页](https://lupin1998.github.io/) 3 月写接收，不是已公开正文；[CVF 正式稿](https://openaccess.thecvf.com/content/CVPR2025/html/Li_MergeVQ_A_Unified_Framework_for_Visual_Generation_and_Representation_with_CVPR_2025_paper.html)标 6 月，不取代本窗 exact v1 原榜证据。 |
| Replacement #756 [多模态 MoE v2](https://arxiv.org/abs/2503.22517v2) | 用 v1/v2 的原始 HTML `article` 提取标题、段落及表行并归一空白比较。可见差分是首页机构、脚注与联系信息；摘要、核心机制、对照文字未变。不是重要修订，不将 v1 的模态 LoRA 或初始化机制再列本日；未做图像素比较。 |
| Replacement #777 [ALTP v2](https://arxiv.org/abs/2503.23959v2) | v1/v2 同一提取法下 573 行可见正文文本相同（含题摘、表文和图注）；公开版本记录没有具名技术改动。没有采到足以触发的实质变化，止于修订排除，不认证图片/附件逐字节相同，不重新计原方法。 |

## 尚受阻的日级入口

百度另核[公司 2025 财年 20-F，第 92 个 PDF 页](https://ir.baidu.com/static-files/f655f8c4-bfaa-41c5-872c-005087bce94f#page=92)：回顾将 ERNIE Bot 全量免费起点写作 04-01；3 月署名原公告与后来的 20-F 对推广口径并不完全相同，两者都不是 04-02 的架构发布，也不填补历史技术目录。智谱的官网目标日精确日期补检未得到新的同窗官发原件；不把检索为空当目录证据。Z.ai、百度和用户暂停的混元继续受阻，证据及重开条件见 [SOURCES](SOURCES.md#历史存档的补检结果)。

## 交给非作者

在 ROUND3 之外，独立核 MLCommons 双页面时间、同轮两种协议的参数与读数权限；核 New #20/#450 exact v1 的方法、反侧和仅报告；核 #2/#264/#367 的两层排除、#756/#777 的版本差分与原榜页脚，以及来源范围和受阻隔离。未新增 PRE/POST，不签整日。
