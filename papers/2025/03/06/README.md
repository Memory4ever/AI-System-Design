# Daily Research — 2025-03-06

**规范：** V3
**窗口：** 2025-03-05 ～ 2025-03-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:29:09+08:00

## 1. 结论

首批三项已独立校准准入并完成作者证据审阅。Q-Filters 用固定方向打分，不需要 attention map，但不能保证未来 query 的保留排序；ChunkFlow 把块内激活预算与最长样本解耦，跨块 K/V 和 dKV 仍有生命周期；SpecInF 的 PP 收益较小，更多推理实例也会干扰主训练。另从原榜确认 KiVA v2 是当日实质修订，不能把视觉规则的文字说明等同于将其应用到新对象。

本窗 40 个唯一家族（含 5 个重要修订或纠错）均已完成作者审阅和独立证据与 Books 判断复核。原榜 536 New / 64 Cross / 385 Replacement 是宽入口事件数，不是候选数。Ch45、Ch14、Ch5 三处实际写入均通过独立写后复核；其余章未写。整日在实际核查范围内通过，终态保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 亲读[官方 Research Index 历史快照](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)；目录从 03-10 推理监测跳到 02-27 GPT-4.5 系统卡与发布 | 已检查 | 该研究目录范围无窗内项；Forum 非研究正文 |
| SRC-ANTHROPIC | [历史官方 Newsroom](https://www.anthropic.com/news?subjects=alignment) 的 02-24 后至 03-06 相邻范围，未见当日适用研究 | 已检查 | 无已知具名缺口 |
| SRC-GOOGLE-AI | [Google Research 03 月列表](https://research.google/blog/2025/03/)至页尾；[DeepMind 出版目录第 3 页](https://deepmind.google/research/publications/page/3/)日期从 03-10 经本日 KiVA 至 02-27，归并 KiVA v2 | 已检查 | 出版目录是精选；已检查所列技术类型并对 Research pubs 定界补检 |
| SRC-META-AI | 读 [03-05 FAIR 历史首页](https://web.archive.org/web/20250305020129/https://ai.meta.com/research/)选编、研究与工程官域补检；具名 Sofya 为已有 Llama 的领域使用 | 已检查 | 结论限选编、官域及约定类型，不声称完整发表目录 |
| SRC-QWEN | 团队历史分页、正式 [QwQ-32B](https://qwenlm.github.io/blog/qwq-32b/) 博客 March 6 | 已检查 | 团队模型页/demo 无更早精确公开原件，暂不回填 |
| SRC-DEEPSEEK | 模型发布／API 日期与 DeepSeek Open Infra Index，未见窗口相关日期条目 | 已检查 | 无已知具名缺口 |
| SRC-MOONSHOT | [官方技术博客](https://platform.kimi.com/blog)从 04-07 跳至 03-03 Muon；[变更目录](https://platform.kimi.com/blog/posts/changelog) 04-07 跳至 02-17，辅核 Moonlight 与组织 | 已检查 | 无窗口内适用技术发布；不把价格改动当研究 |
| SRC-TENCENT-HUNYUAN | 用户明确停查；本轮未访问入口或 T1 | 受阻 | 不重试，不计零命中；只在用户恢复授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首屏、[官方沿革](https://www.zhipuai.cn/en/about)、官方发布、zai-org/THUDM；3 月 AutoGLM 沉思是月末具名发布 | 已检查 | Research 历史分页未声称已穷尽，结论限可核官方研究/版本配合定界 |
| SRC-BYTEDANCE-SEED | [官方论文目录升序 offset=80](https://seed.bytedance.com/en/public_papers?order_desc=false&offset=80)从 03-04 LLaVA-Critic 跳至 03-10 Seedream 2.0；[同期 Research 存档](https://web.archive.org/web/20250427163813id_/https://seed.bytedance.com/en/research)同实体内部字段为 03-10、可见卡片为 03-11。已核 Foundation／Frontier 类别与组织 | 已检查 | 保存日期字段差异，不据目录挪动候选；ChunkFlow 以原榜归并，不覆盖 AI for Science 或常规集成 |
| SRC-BAIDU-ERNIE | 官方博客、研究目录、官方 repo；4.5/X1 北京时间发布 03-16，技术稿 06-29 | 已检查 | 约定技术类别与发布线，非金融公告或现行 repo 的全历史 |
| SRC-XIAOMI-MIMO | 团队首页、首代官方 repo 与技术稿均指本窗后 | 不适用 | 首代发布线当时尚未出现 |
| SRC-MINIMAX | 英文、[中文研究目录](https://www.minimax.cn/blog)、Agent Tech Blog 与 MiniMax-01；中文目录的旧日期段 10-27 跳至 01-15 | 已检查 | 限官方技术来源与语种目录，不把未列的版本算作零发布 |
| SRC-ARXIV | [03-05 官方 CS 原榜快照](https://web.archive.org/web/20250305042002id_/https://arxiv.org/list/cs/new)至页尾，另以主题查询、精确版本、登记时界核本日 | 已检查 | FoX、VQ-LLM、StripedHyena 2 独立隔离，见 §5；未逐项审阅宽榜 |
| SRC-OPENREVIEW | 由 FoX 与安全评估家族具体关系触发，只点名查论坛版本 | 受阻 | 官方论坛验证停止；缺可读日期/版本身份原件 |
| 表外：[HPCA](https://hpca-conf.org/2025/main-program/) | VQ-LLM 会程与 IEEE DOI，论文家族身份确定 | 受阻 | 03-01 print 字段是否已公开分发正文未确认 |

各机构的具体查询、停止点和限制见[来源记录](../_sources/daily-20250306/DISCOVERY.md#每日机构与触发记录)。未触发的按需来源未扩大为扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Q-Filters: Leveraging QK Geometry for Efficient KV Cache Compression](https://arxiv.org/abs/2503.02812v1) | 2025-03-05 | 用固定投影打分，在不取 attention map 的条件下选择 KV 留存；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩率不是常数response-spectrum-决定风险下界) |
| [Efficient Long Context Fine-tuning with Chunk Flow](https://arxiv.org/abs/2503.02356v1) | 2025-03-05 | chunk 归一化配合状态感知调度，处理 DP/PP 长度长尾；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择) |
| [SpecInF: Exploiting Idle GPU Resources in Distributed DL Training via Speculative Inference Filling](https://arxiv.org/abs/2503.02550v1) | 2025-03-05 | 动态感知训练空泡并填充推理，检验训练与推理共置的可行条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同) |
| [KiVA v2](https://arxiv.org/abs/2407.17773v2) | 2025-03-05 | 重要修订新增 GPT-o1、无变化和黄金规则干预；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [PASA](https://arxiv.org/abs/2503.01873v1) | 2025-03-05 | 在线移位与全局恢复改变低精度 attention 计算路径；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#数值与实现边界) |
| [MultiAgentBench](https://arxiv.org/abs/2503.01935v1) | 2025-03-05 | 用中间里程碑分测协作与完成，并比较拓扑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限多 Agent 协作对照 |
| [ONE RULER](https://arxiv.org/abs/2503.01996v1) | 2025-03-05 | 多语言及无答案对照暴露英语长窗评估盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多语言长窗测量实例 |
| [AGDebugger](https://arxiv.org/abs/2503.02068v1) | 2025-03-05 | 消息重置允许沿具体多 Agent 轨迹互动调试；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多 Agent 调试案例 |
| [DivPrune](https://arxiv.org/abs/2503.02175v1) | 2025-03-05 | 使用 max-min diversity 选视觉 token，而非单点重要性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [PD-VLA](https://arxiv.org/abs/2503.02310v1) | 2025-03-05 | 用固定点迭代并行求动作 chunk；2 + 2 + 3 = 7 | 深入完成 | 仅报告：双向实装未与原 greedy 证实等价 |
| [PromptCoT](https://arxiv.org/abs/2503.02324v1) | 2025-03-05 | 先条件化出题 rationale，再生成题目；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [CoServe](https://arxiv.org/abs/2503.02354v1) | 2025-03-05 | 依据跨模型专家依赖联合管理请求及驻留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：制造业多专家局部测量 |
| [Union of Experts](https://arxiv.org/abs/2503.02495v1) | 2025-03-05 | 以等价张量分块将条件路由扩展到 attention；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [LADM](https://arxiv.org/abs/2503.02502v1) | 2025-03-05 | 以 attention 代理筛长距依赖而不只按长度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [LLM-Safety Evaluations Lack Robustness](https://arxiv.org/abs/2503.02574v1) | 2025-03-05 | 用分阶段诊断区分数据、测量与裁判的噪声；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-校准生成随机性与训练波动分别进入误差账) |
| [AKI](https://arxiv.org/abs/2503.02597v1) | 2025-03-05 | 明确修改视觉前缀和文字之间的 mask；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [Rewarding Doubt](https://arxiv.org/abs/2503.02623v1) | 2025-03-05 | 用训练奖励同时约束作答与置信度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [Multidimensional Reasoning Consistency](https://arxiv.org/abs/2503.02670v1) | 2025-03-05 | 比较提示扰动维度的相关性和多路径聚合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [Feynman-Kac Correctors](https://arxiv.org/abs/2503.02819v1) | 2025-03-05 | 对混合 score 不匹配的中间边缘分布做加权修正；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) |
| [AlignDistil](https://arxiv.org/abs/2503.02832v1) | 2025-03-05 | 将偏好奖励改写为 token 教师分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [Mask-DPO](https://arxiv.org/abs/2503.02846v1) | 2025-03-05 | 用句级 factuality mask 控制响应中的正负更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [(How) Do Language Models Track State?](https://arxiv.org/abs/2503.02854v1) | 2025-03-05 | 区分置换 scan 和 parity 辅助机制与不同的鲁棒性；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) |
| [UPFT](https://arxiv.org/abs/2503.02875v1) | 2025-03-05 | 只更新推理轨迹共享的早期 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [Self-taught lookahead](https://arxiv.org/abs/2503.02878v1) | 2025-03-05 | 无终局标注时，用状态转移自监督训练 search value；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用局部对照，不作 Books 机制变更 |
| [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881v1) | 2025-03-05 | 慢动作 chunk 与快触觉反馈路径分离；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从视觉-action-chunk-到快慢分层的-contact-feedback-loop) |
| [Reward Margins](https://arxiv.org/abs/2503.01864v1) | 2025-03-05 | 奖励差与当前模型差距分别表达信号和更新空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控数据选择实例 |
| [AutoHete](https://arxiv.org/abs/2503.01890v1) | 2025-03-05 | 按硬件联合选训练状态放置并优先更新下轮早用的层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限异构节点实证 |
| [Attend or Perish](https://arxiv.org/abs/2503.01909v1) | 2025-03-05 | 为算法题标记参考 token 以诊断 ID/OOD 错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成算法任务评价 |
| [WMNav](https://arxiv.org/abs/2503.02247v1) | 2025-03-05 | 从已观测六方向全景推测未证实目标区域，并把分数绑定可重读地图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限导航实例 |
| [MPO](https://arxiv.org/abs/2503.02682v1) | 2025-03-05 | 用跨任务执行反馈学习可替换的 meta plan；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个环境的局部对照 |
| [MuCR v3](https://arxiv.org/abs/2408.08105v3) | 2025-03-05 | 重要修订新增文字提示/跨模态对照、密集描述干预与微调反侧；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [On Memorization v2](https://arxiv.org/abs/2410.23123v2) | 2025-03-05 | 重要修订扩展模型配置，并补难度、多采样对照；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Randomly Sampled Language Reasoning v4](https://arxiv.org/abs/2501.02825v4) | 2025-03-05 | 重要修订按 n-gram 成功难度分桶；不重复评分 | 深入完成 | 仅报告：受控 3-state DFA 对照 |
| [VOILA v2](https://arxiv.org/abs/2503.00043v2) | 2025-03-05 | 重要修订纠正结论中的人机差额和比较对象；不重复评分 | 深入完成 | 仅报告：纠正数字，不新增机制 |
| [Nonasymptotic Generalization Theory](https://arxiv.org/abs/2503.02129v1) | 2025-03-05 | 用两类估计误差上界合并宽度依赖和范数控制，区分上界形状与真实风险；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有条件的回归理论，不改 Ch4 |
| [World Models for Anomaly Detection](https://arxiv.org/abs/2503.02552v1) | 2025-03-05 | 用部署时预测与观测的残差分账定位偏差，整体平均可能漏掉局部变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：控制诊断，不作安全门 |
| [DSearch](https://arxiv.org/abs/2503.02039v1) | 2025-03-05 | 图像实验用模型调用预算对照推理时搜索与整轨迹重采样，分列奖励、质量和多样性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像实证，不采非图像应用 |
| [ReSo](https://arxiv.org/abs/2503.02390v1) | 2025-03-05 | 训练阶段用子任务奖励更新角色选择，运行阶段复用选择统计而不用同一裁判打分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学子任务组合实例 |
| [Epic50k](https://arxiv.org/abs/2503.02382v1) | 2025-03-05 | 同题无前缀续答概率作基准，自适应分配过程标注 rollout；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学 PRM 标签成本与偏差实例 |
| [DeLTa](https://arxiv.org/abs/2503.02343v1) | 2025-03-05 | 在末层候选集合内按上层 logits 趋势外推，不同于只换层间差分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：按模型、任务与 filter-only 对照保边界 |

## 4. 证据与知识整合

### [Q-Filters: Leveraging QK Geometry for Efficient KV Cache Compression](https://arxiv.org/abs/2503.02812v1)

第一右奇异方向提供平均 logit 的近似代理，不保证未知 query 的 softmax 排序。RULER-4096 的 70B/8 倍表格里平均优于 SnapKV，但 QA 子项反退。兼容 FlashAttention 不证明端到端吞吐。[深入证据与 Ch45 已复核写入](../_sources/daily-20250306/EVIDENCE.md#q-filters-v1深入审阅)。

### [Efficient Long Context Fine-tuning with Chunk Flow](https://arxiv.org/abs/2503.02356v1)

固定 chunk 处理长尾；两次 forward 与跨块 dKV 仍需付费。v1 表 5 同 chunk 长度的 32K/256K 内存差与图 7 的错误参数反退，分别限制峰值和吞吐说法；4.53 倍混合 selective/full recomputation。[深入证据与 Ch38 覆盖判断](../_sources/daily-20250306/EVIDENCE.md#chunkflow-v1深入审阅)。

### [SpecInF: Exploiting Idle GPU Resources in Distributed DL Training via Speculative Inference Filling](https://arxiv.org/abs/2503.02550v1)

训练 launch 空窗只是保守放行信号。DP 离线相对 TGS 与线上 p95 相对 MPS 的峰值不是共同基线；PP 气泡较短、多个推理实例仍有主训练损失。[标准审阅与 Ch63 覆盖判断](../_sources/daily-20250306/EVIDENCE.md#specinf-v1标准审阅)。

### [KiVA v2](https://arxiv.org/abs/2407.17773v2)

原榜 Replacement #694 确认精确 v2；v1 已包含 2,900 个 KiVA-adults transformations。v2 补入 GPT-o1、无变化及黄金规则干预，正确文字规则也不能普遍挽救视觉外推。不从合成二维任务外推一般视觉推理或模型训练机制。[版本差异与证据](../_sources/daily-20250306/EVIDENCE.md#kiva-v2具名实质修订)。

### [PASA](https://arxiv.org/abs/2503.01873v1)

上游 QK 写回溢出不由 row max 修复；跨块恢复必须守恒相对偏移。Theorem 2.1 印刷条件与矩阵特征值不符。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#pasa-v1深入审阅)。

### [MultiAgentBench](https://arxiv.org/abs/2503.01935v1)

终态与里程碑分别评价；图拓扑只在选定情境和非等调用预算下比较，不授跨环境裁判资格。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#multiagentbench-v1标准审阅)。

### [ONE RULER](https://arxiv.org/abs/2503.01996v1)

按维基规模切片的 11→34 个百分点差不是训练数据因果；有无答案选项及不同语种最大可构造长度要分开。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#one-ruler-v1标准审阅)。

### [AGDebugger](https://arxiv.org/abs/2503.02068v1)

浏览器 checkpoint 只复位 URL/viewport，不恢复 JS、远端状态或事务副作用；14 人研究不证明生产事务回滚。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#agdebugger-v1标准审阅)。

### [PD-VLA](https://arxiv.org/abs/2503.02310v1)

严格因果 Jacobi 推导不能套到 Eq.6 的整段条件；表 III 同 chunk 1.27 倍频率，组合 2.52 倍，分母不同。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#pd-vla-v1深入审阅)。

### [CoServe](https://arxiv.org/abs/2503.02354v1)

按独立专家模型 DAG 调度与驻留，并非 token MoE；4.5–12 倍受平台、配置和局部吞吐指标限制。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#coserve-v1标准审阅)。

### [LLM-Safety Evaluations Lack Robustness](https://arxiv.org/abs/2503.02574v1)

样本不确定性、生成随机性与裁判错分必须分账；75/150 只说明独立同分布例子的频率学区间。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#llm-safety-evaluations-lack-robustness-v1深入审阅)。

### [Feynman-Kac Correctors](https://arxiv.org/abs/2503.02819v1)

组合 score 未必产生目标时间边缘；理想修正不能消去有限粒子偏差，图像 Table 3 的 guidance 强度和轨迹预算不同。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#feynman-kac-correctors-v1深入审阅)。

### [(How) Do Language Models Track State?](https://arxiv.org/abs/2503.02854v1)

S3/S5 的 probe、配对 patch 与长度外推分开；存在 neither，不能从准确率或奇偶读出推唯一程序。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#how-do-language-models-track-state-v1深入审阅)。

### [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881v1)

慢 latent 与快触觉读取分责，延迟匹配只删除过期预测步；有限接触实验不证明硬实时或执行安全。 [作者证据](../_sources/daily-20250306/EVIDENCE.md#reactive-diffusion-policy-v1深入审阅)。

### [DivPrune](https://arxiv.org/abs/2503.02175v1)

max-min 选集减冗余，不直接保证问题相关性；对 Full 的 GQA/MMB 仍下降，不能把 TFLOP 估计当服务延迟。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#divprune-v1标准审阅)。

### [PromptCoT](https://arxiv.org/abs/2503.02324v1)

拆出出题 rationale 作为数据生成条件；同教师对照支持局部差异，但生成题量、难度代理和全链成本不可混。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#promptcot-v1标准审阅)。

### [Union of Experts](https://arxiv.org/abs/2503.02495v1)

全激活下的矩阵分解等价不传给稀疏路由分支；单 A100 前后向实验短序列仍有反侧。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#union-of-experts-v1标准审阅)。

### [LADM](https://arxiv.org/abs/2503.02502v1)

同 1B token 对照支持数据选择的局部收益；calculator 的额外训练和打分不在 1B 账内。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#ladm-v1标准审阅)。

### [AKI](https://arxiv.org/abs/2503.02597v1)

[v1 §6.2](https://arxiv.org/html/2503.02597v1#S6.SS2) 给出反例：若 caption 预训练中的视觉 token 能读到未来 caption，早期文本可在第二层通过该视觉状态间接读到自己的监督目标。只有对事先完整给定、与预测目标分离的输入前缀开放双向读边；输出仍须保持因果。文本改变后，融合 KV 也不自动可复用。[标准证据](../_sources/daily-20250306/EVIDENCE.md#aki-v1标准审阅)。

### [Rewarding Doubt](https://arxiv.org/abs/2503.02623v1)

奖励最优解释不等于跨任务校准；CommonsenseQA 的 ECE 对直接 verbalize 反退而 AUROC 更好。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#rewarding-doubt-v1标准审阅)。

### [Multidimensional Reasoning Consistency](https://arxiv.org/abs/2503.02670v1)

路径数对齐时，跨语言聚合对 Qwen2.5 和 Llama3.1 的相对优势不同；不同语言也非等 token。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#multidimensional-reasoning-consistency-v1标准审阅)。

### [AlignDistil](https://arxiv.org/abs/2503.02832v1)

KL 正则等价式与训练额外 reverse teacher、按 token 外推是两层；不把 step 收敛速度当训练总成本。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#aligndistil-v1标准审阅)。

### [Mask-DPO](https://arxiv.org/abs/2503.02846v1)

同管线开关 mask 比跨 FactTune 管线更能隔离效果；共享标注器和评价偏差需要独立指标。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#mask-dpo-v1标准审阅)。

### [UPFT](https://arxiv.org/abs/2503.02875v1)

损失只覆盖初段但输出仍为完整轨迹；作者不同 backbone 用 8、32、128 个 token，节约口径不泛化。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#upft-v1标准审阅)。

### [Self-taught lookahead](https://arxiv.org/abs/2503.02878v1)

无需专家示例仍依赖可访问的环境状态；mini-test 和 full-test 不共用分母，费率折算不是运行账单。 [标准证据](../_sources/daily-20250306/EVIDENCE.md#self-taught-lookahead-v1标准审阅)。

### [Reward Margins](https://arxiv.org/abs/2503.01864v1)

同训练子集的局部对照支持差值 proxy，GPT-4 复核一致性不是偏好真值。 [版本证据](../_sources/daily-20250306/EVIDENCE.md#reward-margins-v1标准审阅)。

### [AutoHete](https://arxiv.org/abs/2503.01890v1)

无优先级消融平均 1.16× 及 2B/4B 收益很小均属单 GPU 条件；4 GPU 另报 1.21×。不能用其中一个数字代换另一配置。[标准证据](../_sources/daily-20250306/EVIDENCE.md#autohete-v1标准审阅)。

### [Attend or Perish](https://arxiv.org/abs/2503.01909v1)

FFML 错例的参考 attention 不一定减少，因此不能由诊断变量判定因果。 [版本证据](../_sources/daily-20250306/EVIDENCE.md#attend-or-perish-v1标准审阅)。

### [WMNav](https://arxiv.org/abs/2503.02247v1)

六方向 RGB-D 已采集，目标区域仍是推测。表 II 加两阶段提案后 SR 70.1→72.2、SPL 34.7→33.3；模拟指标不能说明实机控制安全。[标准证据](../_sources/daily-20250306/EVIDENCE.md#wmnav-v1标准审阅)。

### [MPO](https://arxiv.org/abs/2503.02682v1)

优化目标是 meta planner，不是同任务下逐次重训 executor，须计收集与提示费用。 [版本证据](../_sources/daily-20250306/EVIDENCE.md#mpo-v1标准审阅)。

### [MuCR v3](https://arxiv.org/abs/2408.08105v3)

v2 Table 3 已比较拼图/分图；v3 新增文字提示/跨模态对照、dense captions 与微调反侧。表 3 的解释分 VcCoT 83.00 低于 MMCoT 86.50；不把差值唯一归给内部模块。[版本证据](../_sources/daily-20250306/EVIDENCE.md#mucr-v3重要修订)。

### [On Memorization v2](https://arxiv.org/abs/2410.23123v2)

局部一致性指标原稿已有；模型扩大与困难题多采样反侧补的是证据人口，不是训练语料成员资格。 [版本证据](../_sources/daily-20250306/EVIDENCE.md#on-memorization-v2重要修订)。

### [Randomly Sampled Language Reasoning v4](https://arxiv.org/abs/2501.02825v4)

去掉低统计覆盖模型后，较难 n-gram 桶更能区分局部启发式与总体准确率，不认证完整内部算法。 [版本证据](../_sources/daily-20250306/EVIDENCE.md#randomly-sampled-language-reasoning-v4重要修订)。

### [VOILA v2](https://arxiv.org/abs/2503.00043v2)

正文结果表未变；新结论修正到两个子任务约 58%/40%，不重复计基准证据。 [版本证据](../_sources/daily-20250306/EVIDENCE.md#voila-v2具名数字纠错)。

### [Nonasymptotic Generalization Theory](https://arxiv.org/abs/2503.02129v1)

在固定函数类和噪声条件下，宽度增加时有效的误差上界可换支；这个形状不是风险真实双降。minimax 下界也不刻画每个宽度的最优风险。[标准证据](../_sources/daily-20250306/EVIDENCE.md#nonasymptotic-generalization-theory-v1标准审阅)。

### [World Models for Anomaly Detection](https://arxiv.org/abs/2503.02552v1)

部署中总体残差可能吞掉局部异常；实机与模拟的奖励残差甚至可变向。残差只支持异常诊断，不等价于原因识别或安全判定。[标准证据](../_sources/daily-20250306/EVIDENCE.md#world-models-for-anomaly-detection-v1标准审阅)。

### [DSearch](https://arxiv.org/abs/2503.02039v1)

图像实验里 HPS 变好但质量代理和多样性并非同向；按去噪调用对齐不等于墙钟等成本。这里比较候选选择质量，不是 FKC 的边缘分布修正证据。[标准证据](../_sources/daily-20250306/EVIDENCE.md#dsearch-v1标准审阅)。

### [ReSo](https://arxiv.org/abs/2503.02390v1)

§3.4 测试直接按训练所得 profile 选代理，不调用训练裁判或更新模型权重。Fig.5(c) 规则裁判与 PRM 的对照、同系代理偏分均属 SciBench-MAS，不是 Math-MAS 结果。[标准证据](../_sources/daily-20250306/EVIDENCE.md#reso-v1标准审阅)。

### [Epic50k](https://arxiv.org/abs/2503.02382v1)

同组标注比较，表 2 表注写 800 个错误步骤，§4.5 正文写 800 条不正确解答，不能当作 800 道独立题。平均约 10 步时验证位置只略减；续答会纠错也限制了原步骤的标签解释。[标准证据](../_sources/daily-20250306/EVIDENCE.md#epic50k-v1标准审阅)。

### [DeLTa](https://arxiv.org/abs/2503.02343v1)

同末层候选 filter 消融下，Qwen2.5-7B 的 TriviaQA、NQ 和 GSM8K 未见额外收益；不能将相对原模型的进步全归给外推。[标准证据](../_sources/daily-20250306/EVIDENCE.md#delta-v1标准审阅)。

原榜补入、具名早稿与重要修订裁决见[发现记录](../_sources/daily-20250306/DISCOVERY.md)。候选与抽查结论限本次核查范围，不代表逐项审阅宽榜。

## 5. 缺口与下一步

约定的主题、原榜实质替换与机构技术类型均已处理到有据的停止点；[原榜与排除记录](../_sources/daily-20250306/DISCOVERY.md#原榜补入与受影响排除)保留实际理由。以下为本窗**终态保留项**：不用于正面证据、Books 或无遗漏断言。恢复必要证据或授权后，只定点重开受影响项。

- FoX：只有当取得可公开读取、有首公开时间的 OpenReview 早稿正文，并可比对同一核心时，重开其日期归属；不绕过论坛验证。
- VQ-LLM：只有当 IEEE／会议／作者提供带可核公开时间的正文或首发分发记录时，重开印刷标记与实际公开先后的判断。
- StripedHyena 2：02-19 已有架构同核的具名信号，当前系统稿的通用独立差额不以领域材料替补；待出现可区分版本、公开日和独立非领域对照的原件才重开。
- Z.ai、ERNIE、Meta/FAIR：未恢复可独立核查目标窗口的历史研究详情索引；Meta 当日 FAIR 首页仅为选编。§2 的「已检查」只指实际打开的官方列表、约定技术类型和具名来源，不给不可用的入口独立通过或零命中结论。取得可核目标窗的历史索引或精确正式原件时，才重开该机构对应项。
- 混元：按用户停查受阻，不重试，不计零命中，不是待执行项；仅用户恢复授权才重开。

仅实际写入 Ch45、Ch14、Ch5 三处授权段落；未修改 Ch23、Ch36、Ch76、其他书稿或 State。

## 6. 复核

复核者：主协调 Codex（本日非作者）

结论：通过

[第八批与整日终验](../_sources/daily-20250306/INDEPENDENT.md#第八批与整日终验意见)确认 40/40 项独立证据与 Books 判断通过，复核了日期、代表排除与实质修订，并确认[三处 Books 实际写后复核](../_sources/daily-20250306/INDEPENDENT.md#已实际写入的-books-后验复核)通过。ReSo、Epic50k 的末批条件及 §2/§5 来源限制已同步，DeLTa 的同 filter 对照保留。终验只覆盖实际核查范围，不由保留项支撑覆盖结论。
