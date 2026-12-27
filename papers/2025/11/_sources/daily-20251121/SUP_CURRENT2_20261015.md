# Nov21 已观察 current 尾十二题摘

作者Noether；2026-10-15T18:21:00+08:00。十二份原`SUP_CURRENT_<ID>_20261015.html`完整题摘、原comments/history实际读。十P两C提案，不等公开/重大修订资格，不评分/正面采用/Books。请root转Ohm与current22分层合并，不要求全Methods。

| 精确current；history UTC | 原约束→具体增量/决定；权限 | 提案 |
| --- | --- | --- |
| [2502.18515v2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251121/SUP_CURRENT_2502.18515_20261015.html)；Nov20 16:39:11 | AB的专门微调多角色不足独立新机制，故实际补[HTML](https://arxiv.org/html/2502.18515v2) §3.3/3.4/4/4.1块101–131：Auditor→plan→按语言RAG生成→同底层Refiner→重用Auditor作Validator/返回迭代，是现成角色分工/同评估器循环，未给具体新执行/验证条件。classifier“modified enforce”未披露可核保证；不把生成角色数当独立验证或确保无新漏洞。不采Pass@1/安全有效性，贡献C；非智能合约领域自动C。v2页头Nov20与正文date August24,2026原冲突保留，不择一作历史内容绑定 | C贡献 |
| [2502.00198v4](SUP_CURRENT_2502.00198_20261015.html)；Nov19 18:03:31 | 固定低价可能使高质量供给退出→按数据边际估值的fairshare激励/长期供给模型→数据质量与采购预算不能只看单轮最低价。一般训练数据机制P，医疗/物理任务结果不纳Science；未读假设不采最优/福利定理 | P |
| [2409.19753v4](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251121/SUP_CURRENT_2409.19753_20261015.html)；Nov20 02:56:19 | 单次subgraph文字化丢关键关系→交错reasoning/knowledge rewriting与QA反馈对齐rewriter→检索转换要按下游消费偏好训练；不采全KG正确/因果忠实 | P |
| [2501.15791v5](SUP_CURRENT_2501.15791_20261015.html)；Nov19 07:18:48 | 固定结构/单视图→双向细subgraph embedding与query embedding训练四视图agent→协作信息来自不同表示条件，不只增加角色数；讨论不等独立真值/透明证明，不采FB15K/工业普效 | P |
| [2403.12065v2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251121/SUP_CURRENT_2403.12065_20261015.html)；Nov20 13:42:21 | WPFM战略框架列异质time-series embedding、selfsupervision与未来LLM交互，未披露具体新机制/可核适用条件或设计反证，范围关联/愿景不足；非通信/无代码机械排除 | C贡献 |
| [2503.01814v2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251121/SUP_CURRENT_2503.01814_20261015.html)；Nov20 18:51:20 | CF直接扩到LLM embedding维度出现collapse→选择坐标作初始化而非在线部署LLM→迁移表示的维度/训练条件潜力，不是推荐新榜即可；不采free lunch/低成本全费 | P |
| [2509.03733v2](SUP_CURRENT_2509.03733_20261015.html)；Nov19 04:56:47 | 结构复杂度而非output entropy→可微range-partition regularizer→表示稀疏/计算条件可能共同变化；几何定理不自动给LLM推理speedup，未采4–5x或互补性普证 | P |
| [2508.16983v2](SUP_CURRENT_2508.16983_20261015.html)；Nov19 10:26:39 | 检索模块与生成偏好可能错配→fact verbalization prefix tree约束生成到索引序列→合法fact membership与事实真实/问题相关必须分账；不采800M/无检索成本普效 | P |
| [2503.16356v3](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251121/SUP_CURRENT_2503.16356_20261015.html)；Nov20 01:21:10 | 层局部edit不必进入多跳推理→按circuit少量样本训练使新知识可消费→单fact成功不能代多跳generalization；不采20%或真实唯一神经路径 | P |
| [2511.06727v2](SUP_CURRENT_2511.06727_20261015.html)；Nov19 13:09:21 | task级选模型过粗→GNN预测subject依赖DAG、按subject expertise配模型→跨模型信息流和能力粒度联动；医疗题目的结果不外推，不授DAG/能力分为真值或效率全费 | P |
| [2511.07979v3](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251121/SUP_CURRENT_2511.07979_20261015.html)；Nov20 09:04:43 | AB的法律数据/CoT对比含糊，实际补[HTML](https://arxiv.org/html/2511.07979v3) §4.3/Table3/§5块99–137：同一人工路径提示对不同模型方向相反，IRAC recall与judge coherence分责，自生成路径另protocol；这是提示/评价条件的局部设计反侧P，不是法律任务排名。专家路径不等唯一正确思维，judge一致不等法律正确；不采Hydra/Transformer并行等因果解释或法律指导 | P设计反侧 |
| [2511.07968v2](SUP_CURRENT_2511.07968_20261015.html)；Nov19 16:01:25 | component velocity分解＋随机项加入FM训练/采样→确定性ODE与目标随机表示分责；一般生成机制P，不因时间序列自动C，也不采“ODE不能生成随机分布”或SDE普遍优越 | P |

十二中两个决定域已实际读足，minimum0；与首current22合34＝30P4C，仅当前贡献层。旧首稿时间不能代本轮重要修订公开，accepted/同KB/版本数不授重要性；原字段缺失时精确隔离，不扩全部双版全文。前包三安全无拟采用新效果，只保必要受影响说明与资格限制，不新开整稿审阅。

有限导航复核时发现原已观察标题中仍有含糊项，正只补这些原题名的完整AB；不是另起检索或全180/全月队列。普通余项为该有限题摘尾/必要日期及six，已通过Ohm层不重。
