# Ch25 独立语义复核 C：Planning → Open Schema

- 范围：从 `## Planning：怎样消费 imagined rollout` 连续逐段读至 `### Open Schema 仍需要 Promotion 与 State-lifetime Boundary` 末；终稿行1144–1537，对应本次局部快照行1144–1519。包含全部 Planning 子节、Persistent state 的空间/几何载荷开头、Object Address、不可见状态与 Open Schema。没有把后续正文或 Review notes 授为完成。
- 上下文：重读 AGENTS、完整 ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE、State 顶部 Books 授权与 tasks/plan。实际读 Ch25 前文1060–1143，并核开篇100–130的 RSSM/想象/MPC 接口；读 Ch24 正文末5330–5368、Ch26 开篇1–100及下一节 Foundation Evidence 开头作接口检查，不接研究队列。
- 独立判断：本范围的训练人口/搜索提案/rollout/代价、持久地址与内容、真实观察与生成记录分责可以接成同一条推理。未以作者收据、首轮或格式检查代替语义审读。通顺原段不改；不是全量重审旧论文或实验复现。

## 两处具体修正

1. Planning 在大量 CEM、MPC、价值与训练分支前缺少统一消费基线。补同起点私有分支的状态递推、逐步/末端预测代价与有限候选选择；解释随机期望、过程风险不能只看终点、MPC 重观测与 CEM 提案—elite—重拟合的区别，并分开训练 actor/critic 与部署搜索。只保留 World Model 消费接口，通用算法仍链接 Ch79。
2. 不可见状态段将 recurrent/fast-weight 或可逆 transition 写成过强必要条件。改为任务/预算下的表示选择，保留全历史基线；把反射/负特征值限定到受测 swap 更新，并解释非线性 feature-map 写入与只更新输出读口的差别，保留加性 scratchpad 长程失败及真实控制边界。未删除原有状态维护费用或评价限制。

必要 primary：仅定点读 [PETS v2 §5/A.8](https://arxiv.org/pdf/1805.12114v2) 的 MPC/期望轨迹评分与 CEM 接口，以及 [2608.30692v1 §5–6](https://arxiv.org/html/2608.30692v1#S5) 的两条写入机制、scratchpad 反侧与一般环境限制。未重开全部历史来源、版本或实现；未新增 benchmark 声称。

## 保全与 QA

- 写前全章快照：`/private/tmp/ch25-c-review-20261117-oIj1EA/25-before-c.md`，SHA256 `a9044c749fbe25a729cb09394ab041b6c8242bf87deadfabe8765546bff40a88`。本轮共同原件仍由 plan 所列快照和持久归档保存；不弥补首轮完整原稿缺失，不授首轮全无损。
- 与局部写前快照的 diff 只有两处：Planning 增18行、不可见状态原2段替换。首处之前及下一未读标题起全部后缀字节不变；除明确替换的2段外，其余旧行保持原顺序，旧机制/公式/示例/围栏/反侧未删除，范围内原 source-family/semantic-body-binding 标记序列与全部旧 URL 保留。
- 全部新增/改写段及双侧实际读回；范围内 Markdown 本地文件链接存在，新增 Ch79 路径有效，无新增本地锚点。全章围栏58个、数学块定界符2个均配对；限定 `git diff --check -- books/part-03-multimodal-world-models/25-multimodal-world-models.md` 通过。没有把这些机械结果等同语义验收。
- 保存时全章 SHA256：`0391ca4edfccc2a851788dca7eafb3188f21a6ced76ae1358ddd2550f0a257ea`。未修改前缀、其他章或共享记录，未 stage/commit/push；此 SHA 只对应当前交接版本。
- 下一未读自然单元：`### Foundation Evidence 只有通过 Class-calibrated Gate 才能修改 Persistent Map`（保存时行1538）。已看开头确认接口，但该完整单元及后续未独立复核，不能据此标 Ch25 全章完成。
