# Ch66 第二轮独立实质语义复核：分段 b

状态：本段仅验收本轮 baseline L1009–2014；不代表 Ch66 全章通过。不读取旧收据当结论，不修改共享 State/todo、其他章或 Research，不执行 Git 写操作。

## 独立上下文与真实读界

- 完整重新读取实际 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只读顶部 Books 授权路由。Owner 为 `PLATFORM-EVALUATION-SYSTEM`。
- 编辑前私有全文快照 `/private/tmp/ch66-b-review-u1a0D3dw/baseline.md`，10587 行，SHA256 `21d7b67f949c0cb38f10b2de57ec5612f127b0521685af7a16eebce177b785d5`；Notes 从 baseline L7673 起。
- 保存编辑前 index 身份：`100644 8cd9414f91c1c23fcfc560e3d9d35d27d913027d`，保存后相同。
- 连续实际实读 L1009–1108、1109–1208、1209–1308、1309–1408、1409–1508、1509–1608、1609–1708、1709–1808、1809–1908、1909–2014。首个合并调用的外层输出截断，L1009–1108 已单独整段完整重读，不把截断算完成。
- 必要前缝 L1001–1008、后缝 L2015–2018；L1996–2022 另读行号定位下一起点。后缝不授下一段通过。

## 实质判断与修订

视频部分从模态/时序必要性进入可见帧、流式双时钟及生成质量的几何/过程义务；多语、结构任务、critic 标签和开发反馈接着区分测量目标与信息权限；负控制和难度切片再为 calibration state、stream boundary、来源自报与 elicitation 的边界提供条件。后续 subject identity 落到输入时钟、adapter 与内部 sensor，再转向 runtime/harness、policy 与配置族，推理顺序可连续阅读。有效限定、反例和费用边界均保留，不为制造差额重排全文。

只改两处具体机制缺口：

1. **HAT 原来只有名称与结论。** 补逐题源/目标语重复成功率 S/T、条件迁移曲线、均匀积分及过原点拟合得到斜率的机制；说明并非总体准确率相除，保留任务/源目标语言边界，补有限支持、拟合和调用费用。定点核 `2606.21954v1` §4、§4.1 Eq.(1)–(4)。按原式独立复算：S=.5/T=1 的过原点斜率为2，故乘二只将 h(s)=s 归一到1，不自动取得任意拟合均在[0,1]的保证；这不是 benchmark。
2. **Calibration replay 首次出现时 coverage/阈值尚无构造定义。** 补有限标签的 nonconformity、独立真标签分数的分位阈值、预测集合及 coverage 的对象；解释 argmax 不变时概率仍可移动，所以旧阈值失配。定点核 `2604.23987v1` §3、§4.4、§6；不增补其未实施的开放生成保证，不把缓冲当训练 replay。

这两项为已有家族的机制解释，不扩 Research、不全量重审旧论文/版本，也不改其他受限实验结果。

## 保存后验证

- 最终书稿10591行，SHA256 `ae38a36654b0c63a9ac6c3ef6a9b9681f642183f4de2331398f75fe09f0f51c7`；本轮完整 diff 两个 hunk，净增4行（HAT一旧行展开，另插入一段）。完整 diff 已实际读完。
- 实际读回 current L1229–1249、L1403–1430，覆盖两处修改及双侧；没有只读 patch 后宣告保存完成。
- `cmp`：baseline/current L1–1008 原字节相同；baseline L2015–EOF = current L2019–EOF，后缀 SHA256 `88dd5fde62a96413730e9081fdef79fb7d3d0ea8df54afee58352017d69ac8d1`。
- `cmp`：baseline Notes L7673–EOF = current L7677–EOF；全部原代码围栏与围栏内内容、source-family/semantic-body-binding 标记序列完全相同；原URL多重集合无减少，新增两处 primary 链接。
- 本段唯一相对文件链接为 Ch23 多模态表示页，目标存在；原脚注引用未改，定义留在未改 Notes。
- 限定 working/cached `git diff --check` 均通过；index blob 未变，无 stage/commit/push。既有 staged 与工作区内容均保留。

## 后续精确起点

下一段从本轮 baseline L2015 / current L2019 `#### 人口 cue 不能代替真实群体与公平目标` 开始。当前授权允许完成本段验收后继续同章独立分段；每段仍须重新加载约束、另存私有快照、连续实际实读，不继承通过判断。Ch66 尚未全章完成。
