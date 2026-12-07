# 2025-07-22 · 首批准入独立回执

非作者主会话，只核 07-21 北京时间窗和[作者首批](CALIBRATION.md)，不是标准/深入证据、Books、来源终止或日级验收。实取[官方历史页回放](https://web.archive.org/web/20250721114742id_/https://arxiv.org/list/cs/new)并计算 SHA-256 为 `98b6adb6eb557f914bea88690d94ac3b7f632f15f8cdf8dbacb27ba708b73855`，匹配作者解析的 363/42/250 档。提交日与公告日不同，未使用 Catchup；不能以总量视为候选队列。

| 条目 | 核验和处置 |
| --- | --- |
| [Tunnel Vision v1](https://arxiv.org/abs/2507.13361v1) | 准入。局部辨认之外确有跨区比较和两种搜索评价；只沿原实验保持看见局部线索的对照，不推内在视觉算法。后续正式稿不能代替 v1。 |
| [MADI v1](https://arxiv.org/abs/2507.13401v1) | 准入。加噪后再 mask 与暂停占位是两条设计轴；正文需限制训练/推理预算和 dense prompt 的混杂，不相乘。 |
| [NABLA v1](https://arxiv.org/abs/2507.13546v1) | 准入。视频扩散中按估计热度决定块支持，而非新专用 GPU 指令；保代价、质量和泛化的限定，后续论坛验证不绕。 |
| [LoopServe v1](https://arxiv.org/abs/2507.13681v1) | 准入。目标是多轮输入下分阶段选择注意力与保存/淘汰历史；需要看两阶段核心，以及把跨轮复用、稀疏近似和端到端时延分开。 |
| [DistFlow v1](https://arxiv.org/abs/2507.13833v1) | 准入。数据和执行控制可局部化，但资源配置与同步仍要指明责任；v1 摘要的峰值不自动有效，后续 v4 不回填。 |
| [CUDA-L1 v1 §2.4](https://arxiv.org/html/2507.14111v1#S2.SS4) | 准入。测得的性能信号有上下文复用和参数更新两个消费者；锁正确性与实际测试量，具名主结果后续基线差异只核必要对照，不记录任何规避验证的步骤或样例。 |
| [Qwen3-235B-A22B-Instruct-2507 固定卡](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/0f2e3334491676a1dff8bfc6ea843408f40e4c63/README.md) | 准入。卡确认此型号只支持非思考输出协议，无须旧开关；不说明推理过程不存在。首发日期仍由该具名官仓声明及版本事件共同支持，不从训练日期、制品上传或次月更新倒推。 |
| [EdgeVLA v1](https://arxiv.org/abs/2507.14049v1) | 暂不准入。正式记录点名 2024 IROS-MoMA3；[14 Oct 2024 会议档](https://mobile-manipulation.net/events/moma-iros24/#submissions)列同标题与作者，[旧作者原稿链接](https://www.jingxiangmo.com/public/edgevla.pdf)提供进一步证据方向。只在能把该核心与可证 2025 新差额拆开时重开，不用会议日期代替具体原稿首次公开日。 |

普通代表及强信号：[Apple 07-17 官方更新](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates)明确指同核报告已发布，不移先前归属；[COREVQA v1](https://arxiv.org/abs/2507.13405v1)只签拥挤场景的新题摘人口，未见独立分离可见性、题式与跨区证据的可迁移结论；[ALIGNed-LLM v1 §III](https://arxiv.org/html/2507.13411v1#S3)明确假定输入已给参考实体，冻结 KGE 加投影未证生产实体识别、更新或引证机制，维持排除；领域综述按主题边界；[DeepMind IMO 原帖](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)可证自然语言证明、限时和官方阅卷，不从榜单逆推搜索过程或扩写新训练机制。计划中的同窗替换项保留另核。
