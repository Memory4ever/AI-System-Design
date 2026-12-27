# Oct22 两项 minimum 与旧 C 修正

## 1. 已发生校准与本包权限

root 通过内部协调确认，持久记录见本日 [SUP_INDEPENDENT §1](SUP_INDEPENDENT_20261015.md)：LAND2510.18446、POYO-CAP2510.18516 已恢复窄 P；四旧具体 C 保持。HAIN 与树蒸馏以下为作者实际原件 minimum 后提案，待 root 实际校准，不冒 root 已通过。原54身份/读取分母不增，不改原 SCREENING；不因此授当窗公开日、评分或 Books。

## 2. 2510.18615 树蒸馏：minimum 后拟 C→窄 P

原件 [精确 v1 HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/10/_sources/daily-20251022/SUP_2510.18615v1.html)（[headers](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/10/_sources/daily-20251022/SUP_2510.18615v1.headers)），官方 URL https://arxiv.org/html/2510.18615v1 。current https://arxiv.org/abs/2510.18615 实际完整 AB/history：唯一 v1 Submitted 2025-10-21 13:14:04 UTC，comments 29 pages；无可见修订/撤回说明。提交落 BJT Oct21 不等首次公开，日期另保留。

作者实际读完整 §2、§3、§4/Algorithm1 及 §5.1；未读 Appendix proofs 或全 §5.2，不采未读速度/总体效果。原旧理由“非 foundation”撤销。具体增量：初始学生树 I 不重训；遇 I(x)≠P(x)，从教师 boosted tree P 取覆盖 x 且由 P 蕴含的 abductive explanation t，形成 t⇒y/¬y。正规则把学生正域作 OR、负规则作 AND NOT，只改覆盖前提且标签冲突的路径，利用 domain theory 简化。相同教师蕴含规则不冲突，作者命题给师生分歧集合严格缩小；这是有构造的局部纠正/部分蒸馏接口，不只是借用 distillation 名称。

受限采用：§2 的 Boolean 条件并不独立，依赖 Th；§4 子集最小解释难求，实际用可多冗余的 polynomial tree-specific explanation。完整树等价最坏指数，有限步的触发实例/解释选择会改变结果；不外推神经模型/LLM、真值正确性或全局资源收益。形式命题/原算法已读而证明未独立核完，不把作者保证当本次完整证明审阅。

与 retrain 的实际差别见 §5.1：对照从同规则覆盖域有限采样、过滤不满足 Th 的点、删冲突旧标签，再重训；rectification 直接消费整条逻辑规则。70/30 split 的后30%同时触发纠正及测师生一致率，教师当“true”类；I_P=100%只指该 T 对教师一致，不是独立泛化或教师准确率。原文先说 sample 上限 b=100，随后公式写 max(r*2^(n-|t|),b)，上界叙述/公式不一致，不能据此核可执行采样 recipe。准入只取具体纠正接口，不采性能优越。

## 3. 2510.21820 HAIN：minimum 后拟具体 C

原件 [精确 v1 HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/10/_sources/daily-20251022/SUP_2510.21820v1.html)（[headers](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/10/_sources/daily-20251022/SUP_2510.21820v1.headers)），官方 URL https://arxiv.org/html/2510.21820v1 。current https://arxiv.org/abs/2510.21820 实际完整 AB/history：唯一 v1 Submitted 2025-10-21 20:08:50 UTC（BJT Oct22），无 comments 或可见纠错/撤回。提交不是公开日；如具体 C 通过，不为不影响处置的日期另发请求。

作者实际完整读 §II-A–D（含三个算法/公式）及 §III-B、III-D，未全实验/科学发现深审。旧“生物医学即关闭”理由撤销，按实际机制判断：learnable embedding→local/global/cross attention，CE+entropy+L1+相邻层 Frobenius consistency；Alg1 Gumbel/percentile threshold，Alg2 alpha_i*abs(gradient_i) 后归一化，Alg3 k-means 初始化/邻居 centroid 与 embedding RBF similarity。这里已给具体构造，但看到的是既有选择/正则/归因/prototype 的并置；没有清楚的新消费契约、替代机制有效条件或改变设计的受控反证。§III-B 报不同模型分类/解释耗时，§III-D 以已知 biomarker 相关支持 plausibility，不能把相关即解释忠实/因果，也没有把该组合的新因果 delta 分离出来。因此拟在这个已读最小域关闭，而不是因领域/非LLM或仅实验可信度不足关闭。

公式边界不编实现：若 alpha 正如 Eq2 在同域 softmax 归一化，Eq6 L1(alpha) 恒为1，不能直接签其“稀疏化”；跨层 A 形状对齐及 prototype 更新怎样回流 classifier 未具体闭合。此为作者阅读后的限制，不把自己发现的表达问题当作原文新增研究贡献或新的反证论文。若 root 从此精确域辨出真实非旧组合 delta，仅重开该点，不扩医学池。

## 4. 提交 root

本包两原件可立即实际校准。当前旧54暂为48P/4C/2minimum；作者提案接受后将49P/5C，不先当 root 已采纳。LAND/POYO-CAP的实际层见 root§1，其他原54/13core不重读。本包无候选评分、Evidence完成、Books提案/写入或日级完成声明。

已发生更新：root实际完整读树v1§2/3/4/5.1及HAIN v1 II-A–D/III-B/D，两minimum提案均通过，持久记录见本日SUP_INDEPENDENT§2。旧54最终49P5C，三旧C恢复（LAND/POYO-CAP/树），原54分母不增。此层无待复读方法/证明；未授日期/评分/Books或日级完成。
