# arXiv 日频查证 — 北京时间 2026-12-18

2026-12-19 09:01（北京时间）保存首批记录。下列 12 类原榜 `new?show=2000` 和同类 [RSS](https://rss.arxiv.org/rss/cs.CL) 显示 Friday, 18 December 2026，网页 New／Cross／Replacement 的可见页尾等于段总数。根据[官网公告排程](https://info.arxiv.org/help/availability.html#announcement-schedule)，周四 20:00 EST 落北京时间周五；RSS 的凌晨日期是公告标签，不是实际发布时分秒。Replacement 合并 `replace` 和 `replace-cross`。数量为列表位置，未去重，不能相加作为论文数。页尾简写均为 2612.<编号>，前两段为 v1；Replacement 另核精确版本才作判断。

| 官方类目 | New / Cross / Replacement | 各段最后位置 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 89 / 53 / 50 | 29450 / 29437 / 25928 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 157 / 138 / 185 | 29437 / 29447 / 26528 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 21 / 9 / 14 | 29155 / 29390 / 2408.04107v4 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 129 / 197 / 154 | 29424 / 29444 / 27115 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 178 / 44 / 99 | 29449 / 29397 / 24999 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 85 / 22 / 43 | 29429 / 29441 / 24290 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 9 / 5 / 2 | 29235 / 29033 / 2605.03180v3 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 6 / 2 / 4 | 28785 / 29125 / 24412 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 5 / 4 / 2 | 28865 / 28181 / 24412 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 3 / 6 / 2 | 28980 / 29390 / 2611.41077v2 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 29 / 13 / 13 | 29115 / 29450 / 24073 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 6 / 12 / 6 | 29306 / 29398 / 22657 |

按组检索长上下文显式和递归状态、模型训练 / RL、稀疏推理、编译与调度、Agent 状态 / 证据 / 评估、多模态表示和闭环。标题只作定位，对可能改变选择的条目读完整摘要，再核确版方法与反证。未把学科列表转为逐项审阅，不用 Catchup，不扫描周频来源，不访问暂停的来源。关于加速比、模型性能只采用原件具体评价边界，本文不列未绑定完整生产条件的 headline 倍率。

## 准入校准

- 不按类别或版本号准入。每日公告的正向信号包括 27534（训练和采样的数值调度）、29390（缓存失稳与准入）、28608（混合模型的缓存因果分工）、28144（记忆压实后的来源撤回）和 28503（稀疏 prefill 的题目位置反例）。
- 27335 是一般性剪枝与量化综述，未见新增改变选型的实验；27322 两个 pivot 的配方同时改了数据和训练预算，不能单独识别 dual pivot；27419 是光刻应用，28219 是有限体积模拟，27763 是通用图着色，27603 是小样本视觉加速器。不同分类新稿同一 ID 不重复；涉及攻击复现、削弱防护或不相干科学应用不审操作细节。
- 补扫的实际主题：架构（KV / recurrent / RoPE / 稀疏 attention / 蒸馏）、训练（rollout / calibration / reduction / checkpoint）、服务（热状态 / 调度 / 资源搬移 / 栈边界）、结构化 Agent 工作流、检索和评价，以及 VLA/world 模型的可控预测。题尾列表止于上表。确版新稿的日期由这些同日 New/Cross 交验；已有 early-source 信号按下面及日报 §5 隔离。
- 已核的较早公开：[CONDUCTOR](https://cdn.amazon.science/ec/5d/011b75134b7ab63fc936503594a3/scipub-approval152129-49888204-now-or-later-scheduling-agent-inference-across-realtime-and-batch-to-meet-slos-at-lower-cost.pdf) 及[晚索引的 ACL RAG 对照](https://aclanthology.org/2026.docinsights-1.22/)有较早出版方全文；FastDC 2408.04107v4 对照[出版 DOI](https://api.crossref.org/works/10.1145/3828161.3857855)已在线 12-07，STAR 2512.09685v2 对应[较早期刊／会议 DOI 题录](https://api.crossref.org/works/10.1109/ICCCN69946.2026.11662727)，不以镜像时钟复计。未恢复较早确版及差额的具名项目仍属 §5，不假定可排。
- 具名修订检查：SinkLoop 2612.26528v2 只增关联引文；Jet-QSparse 2611.01022v2 只增制品链接；WeaveProfiler 2612.06990v2 之前机制不变，补 artifact；Model Specializer 2612.25603v2 逐段对照只见附录温度短语澄清。CERCL 2612.25183v2 的额外重跑仍在通用微服务压测，2402.12237v5 的实质改写未给模型 runtime 证据，已定点判别而非按版本号略过。影响对照的 CP-KV、Teal、EtherWM、PTQ 评估补证及另 ID 的同族 Thrashing 扩展已进报告，不重复评分。
- 追加校准：27248 的不可变事件和可再生分歧视图已有项目正文（不提供新的定量结果或撤回机制）；28729 只验证基于合成语音时间标注的文本 token/backchannel，不把它当完整语音双工的系统证明；29141 的真实观察面验证是已知运行状态隔离在 WAM 的速度对照，未得到可独立验证的控制合同泛化或安全收益；29272 的异步基础设施提供设备现场采集样本，但对照同时改变人介入、训练与权重发布，不能由合计效率判定新的单机制。未采用这些具体实现的速度结论。27765 增加不同于 cache 静态误差的续写比较，已通过定点复核并纳入。
