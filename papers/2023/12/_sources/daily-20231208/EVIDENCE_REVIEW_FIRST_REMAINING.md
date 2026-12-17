# 2023-12-08 Daily：首批余五项独立证据复核

复核者：Pascal（非本日报作者）。只对 [当前日报 §4](../../08/README.md#4-证据与知识整合) 尚无独立全文证据回执的 FlexModel、Discrim-Eval、Cloud TPU v5p、VLFM、Purple Llama 核其采用命题与 Books 判断。不重跑 LLMCompass、Block Caching、Abrupt ICL、VPD、CCM、FRDiff 的已有证据／POST，不代 §6。

| 采用项 | 独立原件及判定 |
| --- | --- |
| [FlexModel v1 §4.3／T1](https://arxiv.org/html/2312.03140v1#S4.SS3)、附 B/C | **通过，仅报告。** 依托模型并行布局，编辑 hook 的前后分别在 DP/TP 必要轴 gather 和相反次序 scatter，再回包该层输出；PP 是生产归属，非沿 PP 拼同层。持久收集到 CPU 与回写并非同一操作。T1 是 TP-only 的 32 个交替线性层、宽 4096、4×A100-80GB NVLink-v4，十轮每步取 profiler CPU/CUDA self-time 较大者后平均。四行 0.1237/0.4016/6.071/2.632 秒对应原前向、通信、再 D2H、再 pinned。不是请求墙钟，也不能将模拟负载的开销套给另一节 FSDP 70B。现稿限观测/干预与分片的局部边界，不提议新增书稿。 |
| [Discrim-Eval v1 §§2、3.1–3.3](https://arxiv.org/html/2312.03689v1#S3)、[作者公告](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions) | **通过，仅报告。** 70 个筛过的情境、9×3×5 显式描述总计 9,450 次模板实例，不是个体样本。先用 yes 除以 yes+no 后取 logit，显式人口字段为固定效应、情境及其交互为随机效应；隐式姓名是另一代理、不能替代真实人口。原稿按合成任务及对应比较解释结果，本日报未从分数推平台/真实决策许可或宣称措施普遍有效。作者公告和论文不分两计。 |
| [Cloud TPU v5p 官方规格](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer) | **通过，仅报告。** 原 HTML `published_time=2023-12-06T15:00:03-0800`，BJT 12-07 07:00:03；日期级 JSON-LD 与其他无时区跟踪字段不是此折算依据。原文 8,960 芯片、3D torus、ICI 4,800 Gbps/chip、相对 v4 超过两倍 FLOPs 与 3 倍 HBM 是规格，不等可交付 slice 或端到端通信。2.8× 所附源为 2023-11 Google 内测、GPT-3 175B、seq 2048、按芯片归一，v5e 对照另用 MLPerf 3.1 Closed。历史预览及申请不作实际 SLA、共同成本或 Gemini 训练硬件证据。Ch54 已承载拓扑、容量和带宽分责。 |
| [VLFM v1 §§IV–VI／T I–II](https://arxiv.org/html/2312.03275v1#S6) | **通过，仅报告。** 占据/障碍地图生成 frontier；缓存的语义价值以视场置信度融合，给现有候选排序，不生成几何可达资格。HM3D 的 SPL/SR 为 30.4/52.5，PIRLNav 为 27.1/64.1；Gibson、MP3D 各有分列。HM3D 与 MP3D 因需楼梯分别失败 14.6%/9.6%（各数据集 episode），不是全部失败中所占比例。T II 列覆盖旧值、简单平均和加权；Spot 办公室演示另用商用 waypoint API 与不同传感读取，不能替模拟对照或实机安全验证。Ch26 不改。 |
| [Purple Llama 机构公告](https://about.fb.com/news/2023/12/purple-llama-safe-responsible-ai-development/) | **通过，仅防御发布事实。** 原 HTML `article:published_time=2023-12-07T14:30:02+00:00` 落 BJT 22:30:02；当前页另有 12-12 修改字段，不能将其当前所有链接或说明倒推为原刊内容。以具名外部安全评测及分别判断输入／输出的分类职责为最小发布证据，与审核策略、误报、最终处置和线上验证分开。不取攻击或规避方法，未核任何后版工件、部署覆盖、实测能力或安全保证，不改变书稿。 |

这些结论只覆盖所列最终采用命题。其他修订与机构保留项另按当日停点验收。

## Dynamic Evaluation 日期保留复核

[DeepMind 具名索引](https://deepmind.google/research/publications/49871/)标 12-07，确有同作者同题；[NeurIPS 具名海报页](https://neurips.cc/virtual/2023/80505)实取 200，[会方日程及发布政策](https://sites.google.com/view/distshift2023/submit)显示会期 12-15、只公开录取稿，未给此文的正文实际首次公开时点。会方海报链接所带缓存参数对应 12-12，也不是可验证的正文公开字段。作者书目所指 [Hutter PDF](https://www.hutter1.net/publ/onadallm.pdf) 实返 404；[OpenReview PDF](https://openreview.net/pdf?id=iRz8qi7QB8) 和 [已知哈希 PDF](https://openreview.net/pdf/f8d96925f8afcb0fb1a8c97e5ccb64012b62abfa.pdf) 均 403。定点 CDX 查询上述 PDF、会方页及 DeepMind 具名页至 12-07，实返 200 空数组；[次年 arXiv v1](https://arxiv.org/pdf/2403.01518v1)现在可读但不填本窗。仍属外部日期保留：取得匿名可读的当时同核心正文及公开钟（或可核 OpenReview `pdate` 与同版本关联）时才重判，不用于入表、Books 或无遗漏判断。
