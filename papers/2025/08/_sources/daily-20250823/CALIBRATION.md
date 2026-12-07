# 08-23 Daily：独立首批准入请求

唯一窗口 2025-08-22 BJT。复用[官方 CS 原榜](SOURCES.md#arxiv-官方日榜)，作者已实读以下八个 New 与三个代表排除的完整榜上题摘；没有用摘要当标准证据。请非作者复取固定 v1 题摘、核身份/原榜/贡献门与相邻边界；确认前不进 §3，不扩大受同类准入影响的必要审阅。提交日期不可替公告。

| 原榜与精确 v1 | 拟分、owner 与改变的判断 | 通过后必要证据 |
| --- | --- | --- |
| New #64 [Reward-Shifted Speculative Sampling](https://arxiv.org/abs/2508.15044v1) | 2+2+2=6，`INFER-SPECULATIVE-DECODING` Ch48。若目标不是复现原大模型，而是在推理中迁移对齐，草稿与目标的分布差可写进接受/补采，改变的是输出分布合同，不是 lossless 加速。 | 核隐式 reward、分布/支持假设与最优解适用域；比较同未对齐目标、评审与生成预算下的质量和总推理成本；不采用有害样例。 |
| New #137 [SparK](https://arxiv.org/abs/2508.15212v1) | 2+2+2=6，`INFER-KV-CACHE` Ch45。不是按 time/token 驱逐一整行，改从通道级省热状态、按 query 恢复候选；关键在恢复信息实际上放在哪里。 | 分清 K/V 与恢复输入，持久储存及临时恢复、是否需要稀疏内核；同精度同预算比较及高稀疏反侧；不以掩码/非零比例代总驻留或线上净速。 |
| New #164 [Deep Think with Confidence](https://arxiv.org/abs/2508.15260v1) | 2+2+2=6，`INFER-DECODE` Ch44。多轨迹采样时把最终投票与生成中停止分开，局部置信代理影响如何分配推理预算。[Meta 同名发布页](https://ai.meta.com/research/publications/deep-think-with-confidence/)为同一抽样方法，不计第二家族。 | 分离 offline 事后筛与 online 已生成前缀/热身费用、同模式同样本预算、罕见正确低置信轨迹；AIME token 降幅与准确率不可跨实验拼，也不等端到端时延。 |
| New #219 [Confidence-Modulated Speculative Decoding](https://arxiv.org/abs/2508.15371v1) | 2+1+2=5，`INFER-SPECULATIVE-DECODING` Ch48。可分别用 draft 不确定性选长度、改验证资格；后一动作可能放弃精确分布，不能被前一动作遮住。 | 先核 IEEE INDISCON 2025 是否同期更早公开同核心正文；文本中的接受规则与原拒绝采样对比、固定/自适应长度与松验分开，BLEU/ROUGE 不能认证等分布。 |
| New #241 [When Audio and Text Disagree](https://arxiv.org/abs/2508.15407v1) | 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23。把音文一致与冲突做出具体内容优先级反例，不仅计算独立两模态的准确率。 | 核冲突构造、相同音频与无冲突对照、置信及误差；仅防御性可靠性测量，不复写可操纵案例，不外推所有跨模态冲突。EMNLP 收录说明不自行改期。 |
| New #321 [TurboMind 混合精度推理](https://arxiv.org/abs/2508.15601v1) | 2+2+2=6，`INFER-TENSORRT-LLM` Ch49 的低精度执行 owner，不主张属于 TensorRT-LLM 实现。离线 packing 与运行访存/attention 的精度路径各自约束，不因「任意」字样就全档可选。 | 定点区分论文披露与已公开 LMDeploy 实现；核固定版本、pack/对齐与转换代价、精度矩阵、同硬件同 serving 条件的反侧，不能直接接受最大增益。 |
| New #364 [SparseLoCo](https://arxiv.org/abs/2508.15706v1) | 2+2+2=6，`TRAIN-DISTRIBUTED-TRAINING` Ch36。外层同步频率之外还缩稀疏/低位 pseudo-gradient；局部误差补偿可改变是否需要显式外层 momentum。 | 匹配通信受限条件、模型/训练步，与 DiLoCo/AdamW DDP 分别比；核聚合后密度、索引与量化元数据、重构/补偿驻留，位数不代跨域实际字节和时间。 |
| New #368 [StreamMem](https://arxiv.org/abs/2508.15717v1) | 2+2+2=6，`INFER-KV-CACHE` Ch45。问题尚未出现时先以通用查询代理选流式视觉 KV，改变有界状态能给未来问题留下的证据。 | 固定缓存容量与按时间处理；核视觉历史/预取访问、真正需后问的反侧及尾延迟，query-aware/offline 非等权场景，记入编码、打分及缓存搬移。 |

## 代表排除

- #46 [面向 MCU 的量化神经网络综述](https://arxiv.org/abs/2508.15008v1)：有框架、软硬件约束及取舍整理，现有题摘未见可改低比特执行判断的独立对照、纠错或机制。
- #56 [Collab-REC](https://arxiv.org/abs/2508.15030v1)：非 LLM moderator 与多视角建议确有设计，但只证旅游推荐任务的多样性与相关性，未分离能改变本项目通用 Agent 协议/可靠性的对照。
- #213 [LLM benchmark 综述](https://arxiv.org/abs/2508.15361v1)：覆盖 283 案例并指出污染、文化偏差和过程缺项，不是无贡献；题摘未给受控新评价、可复查旧判纠错或发布门变化。

## 不占首批

- #276 [Dream 7B v1](https://arxiv.org/abs/2508.15487v1)为本窗论文公告；[作者仓](https://github.com/DreamLM/Dream)列 04-02 博客与 04-05 checkpoint/推理代码。只校验 8 月正文可否证明独立披露，不重收原模型或改旧日期。
- #67 的 ICML 2025 Workshop 明示是早版线索；#1 RISC-V/IREE、#128 SemToken、#383 工具集成推理留作具名二批，不先入候选。#59 等明显风险标题只识别公告身份，不读攻击机制、复现或制品。
