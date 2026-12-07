# Ch24 独立语义复核 D 段

本段唯一 owner：`MULTIMODAL-GENERATIVE-PARADIGMS`；只写 Ch24 指定后缀与本收据。已重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE、State 顶部 Books 授权及 tasks/plan；未读取作者、旧审读收据或 todo 来代替正文判断。研究保持暂停，无 stage/commit/push。

## 实际连续范围

实际逐段读完当前正文 1292–1566，五个完整自然单元：

1. **冻结先验以后，条件推断仍是一项实际计算**：核 VJP 近似、innovation 重权、前看回拉、未知噪声适配、多 prior 条件采样、guidance 内环/平衡与起点优化；冻结参数没有免去条件计算，近似 conditional solver 不继承 exact posterior 身份。
2. **终点偏好、人口控制与逐步反馈对应不同目标**：核轨迹 reward、属性 marginal 重权、signed advantage 曲率、lean adjoint、非 Gaussian score、teacher/student 积分人口、有限求解和经验 score；修正下述参数化混同。
3. **精确拟合有限样本，也没有结束生成质量与复制审计**：支持集中、恢复 mode 权重和逐轨迹收敛区分清楚；表示存在性没有替代估计/优化资格，复制检测与干预未被提升为隐私保证，离散两类与连续层级分化保留各自假设。
4. **从参考抽出风格或布局，仍要检查内容串扰**：子空间/频带/attention 操作不等于真实语义解耦，布局提案与最终对象完成分开；显式 asset/新视角 refiner 未被当成新增几何观察，保留内容/风格、像素/感知与费用反侧。
5. **局部编辑先确定对应，再确定允许更新的状态**：核 source/target 对应、监督区域与可更新支持、历史/KV/频带干预、删除与补全、音画泄漏、双轨迹随机状态、关系差分与补充对象字典；latent 保持未被当作像素硬保持，诊断曲线没有接管提交权。

必要接口实际读过：Ch24 1237–1291 的显式资产/凸约束前文及 499–558 的 DDPM/CFM 约定；Ch23 正文末 5025–5070 的 representation/codec/provenance 交接；Ch25 开篇 1–80 的 observed/belief/imagined state 与 action-conditioned contract。1567 起只为边界预览，不计完成；章末真正 Review notes 未读，不授整章通过。

## 具体修正与必要原件

仅改当前 1406 行的一段。原句将任意“平方去噪回归的条件均值”直接等同于 score，与本章 DDPM 噪声参数化矛盾；同时未限定 Fisher 型 loss-gap 对应哪份损失。现在明确：回归先得到所选 target 的条件均值；噪声预测须乘 `-1/sqrt(1-alpha_bar_t)` 才得到 score；直接条件-score 回归的 loss gap 才按原归一等于 Fisher 型平方差，改为噪声 MSE 须乘噪声方差。保留原经验/真实人口区别、容量/剪枝取舍、反证与费用全部后文。

定点核验原件：[2511.03202v1 §3 Eq.(3.1) 与 §4.1 Proposition 4.1](https://arxiv.org/html/2511.03202v1#S4.SS1)。实际原式使用 target `-(X_t-alpha_t*x_i)/sigma_t^2`，噪声日程为 `alpha_t=exp(-t/2)`、`sigma_t^2=1-exp(-t)`；loss-gap 在加噪经验 measure 上求两 score 差平方。正文 DDPM 变换沿本章既有约定，不将这里的连续时间 alpha 与 DDPM 单步 alpha 混用。不全量重审本段旧论文，不声称复现实验或补齐其既有未闭 recipe。

## 保存、保全与 QA

- 写前当前全章快照：`/private/tmp/ch24d-semantic-20261117-1Ufmpw/ch24.before.md`；SHA256 `bbff401c81d978a1b1b7c90bc57923abe5e06aab47ac0f3218b528aac7ed2abe`。
- 对此快照逐字节核：范围前缀与 1567 起整个后缀完全相同；本段 275 行仅 1406 行变化，无段落/机制删除，152 个有序 URL/source-family token 完全相同。不是借总数量证明语义无损；实际修改段与两侧经验查询/复制审计正文已保存后重新顺读。
- 新增公式与前文 DDPM 噪声 MSE 对齐；二点经验 Gaussian 加噪数值 spot-check 的 MSE excess 为 `0.050015382581787705`，`sigma^2 * Fisher` 为 `0.050015382581787726`，浮点误差内相同，仅核参数化比例，不授模型实验结论。
- 本段围栏平衡；未改标题/链接/锚点/公式围栏。限定 Ch24 working 与 cached `git diff --check` 均通过，既有工作树/index 修改保留。当前 Git diff 含运行前作者/别段修改，不能把其全部计成本段。
- 共同本轮基线路径与 durable archive 沿 tasks/plan；本次只授相对写前快照的一段保全，不弥补首轮完整原稿缺失，不授首轮全无损。
- 终存 Ch24 SHA256：`112ecd5e3723d9e616d218d912713543a302fa4b5e2a9850ef5377adb2bb783a`。

下一实际未读标题：**同一路径上的目标、条件与数值修正**（当前 1567 行）。本章其余范围未获本段验收。
