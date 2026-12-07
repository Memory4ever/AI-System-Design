# 2025-07-29 Daily：窗内公告与首批准入提议

本报告只收 2025-07-28 北京时间公开事件，即 UTC `2025-07-27T16:00:00Z` 至 `2025-07-28T16:00:00Z` 左闭右开。不用 Catchup；腾讯混元按用户指示不请求。以下是作者准入提议，不是本日候选清单或已完成审阅。

## 实际入口与停止位置

[官方 CS 日榜存档回放](https://web.archive.org/web/20250728120228id_/https://arxiv.org/list/cs/new)实际返回 2,036,089 字节，页首为 Monday, 28 July 2025，解析得 384 New、44 Cross、244 Replacement，672 个不重复 ID，SHA-256 `b3dc51bbd4acf99876ca34c58dd5515a5c0aa0dee185e99f6f7c2aab161778c7`。使用[存档可用性查询](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250728120000)定位回放；存档时刻不作为论文公开时刻。

先在合同 12 个分类的单日回放内按 pipeline/GPU、KV/long-context、parallel/speculative、mixed precision、world model 等读题，再以 reward/quantization/distillation、tool-use/grounding、video/text diffusion 等同义入口补检。结构性减枝、推理调度、跨组件通信、评估协议及版本信号后批仍待处理；不以全站宽表作为逐篇队列。下表 arXiv 项已读完整公告题摘，未作标准或深度审阅。

| 公告及原件 | 准入提议与范围 |
| --- | --- |
| New #43 [PPipe v1](https://arxiv.org/abs/2507.18748v1) | 低端 GPU 不能承包整条低延迟推理，但部分层可用；将相同阶段绑定设备池，余量约束传至分段批处理。拟 6；首读目标是异构层时延分布、MILP 与 adaptive batching 的贡献区分、18 个 CNN 的负载和转发成本，不外推 decoder-only。 |
| New #238 [MixA-Q v1](https://arxiv.org/abs/2507.19131v1) | 同层各窗贡献不同，把 activation 重要性从跳算资格改为分支位宽，值得对照 PTQ/QAT、实际重排代价和文中的 computation speedup 含义。拟 6；ICCV 录用文字只触发同核心正文首公开定点核验，不当公开日期。 |
| New #326 [Smooth Reading v1](https://arxiv.org/abs/2507.19353v1) | 固定 recurrent memory 与一次读完全篇不必绑定；分块、迭代摘要把长依赖压缩改为可显式管理的执行策略。拟 6；核训练改动、摘要信息损失、SWA/全注意对照及 64K 计时，不当通用 recurrent LLM 结论。 |
| New #365 [Step-3 v1](https://arxiv.org/abs/2507.19427v1) | 这是论文中的架构与 decode 执行合约，不能只因已预告模型而判重复。多矩阵因子化改 KV 和算术强度，Attention/FFN 分池又改变计算与通信预算。拟 7；核作者仓库和早稿是否已经公开同核心、分清三种工作负载和理论/实跑指标。表外只定点触发 [stepfun-ai/Step3](https://github.com/stepfun-ai/Step3)。 |
| New #371 [GEPA v1](https://arxiv.org/abs/2507.19457v1) | 对同一系统，更新参数与更新可读 prompts 是两种适配接口；用轨迹反思和按样本保持分支，值得检验相同任务、预算和各基线是否公平。拟 7；公告是四项任务，现行摘要不是该日证据。 |
| New #376 [DINO-world v1](https://arxiv.org/abs/2507.19468v1) | 先在通用视频的图像特征空间学动力学，再用有限动作条件适配，让模型在同一特征域评估轨迹。拟 6；核预测/感知与闭环控制的证据边界，Meta FAIR 原研究与 arXiv 按同家族查重。 |
| Replacement #576 [Dilated Scheduling v3](https://arxiv.org/abs/2506.19037v3) | 已读官方本窗 Replacement 摘要；旧稿已有非邻接槽位从联合熵考虑并行解掩码的信号，不能重记首次公开。仅在版本差额实际改变速度/质量判断时入选，不重复评分；v2/v3 当前所列大小相同不证明字节相同或机制无变。 |
| SRC-OPENAI：[o3/o4-mini 页尾更新](https://openai.com/index/introducing-o3-and-o4-mini/) | 原页明确标 07-28 公告，并把数据与结果改动标为 07-17 基准，去掉评测运行时对互联网依赖且修正 dollars earned 的混杂。需沿官方仓库/系统卡核是本日前已公开同变更，还是公告首次新证据；不当新模型或自动入选，确有纠错时只深入受影响协议。 |

分层排除样本：New #165 [MedIQA](https://arxiv.org/abs/2507.19004v1)完整公告摘要只支持诊断影像质量的专用数据、切片和提示优化，未形成大模型训练、Serving 或评价机制增量；不再补不影响处置的日期。题名命中的 [点云恢复](https://arxiv.org/abs/2507.19121v1)仅先列题名误检，不代候选校准。保守隔离的日期、修订或安全线索不等同零命中。

停止点：首批候选尚需非作者独立准入；固定机构组覆盖、后批和证据均未完成。
