# Ch66 第二轮独立实质语义复核：分段 c

仅本轮 baseline L2019–3032 已连续独立实读并验收；不授全章通过。完整重新加载 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State 只读顶部 Books 授权。未读旧收据作结论，未触共享 State/todo、其他章、Research 或 Git 写状态。

## 快照与实际读界

- Owner：`PLATFORM-EVALUATION-SYSTEM`。
- 私有全文快照 `/private/tmp/ch66-c-review-xOwPhKVe/baseline.md`，10591行，SHA256 `ae38a36654b0c63a9ac6c3ef6a9b9681f642183f4de2331398f75fe09f0f51c7`；Notes 起于7677。
- index blob 开始/结束均为 `100644 8cd9414f91c1c23fcfc560e3d9d35d27d913027d`。
- 连续实际实读：L2019–2118、2119–2218、2219–2318、2319–2418、2419–2518、2519–2618、2619–2718、2719–2818、2819–2918、2919–3032。均取得完整输出，无未补截断。
- 前缝L2011–2018、后缝L3033–3036仅作交接。本段延至完整机制边界3032，而非将3018附近同一论证切开。

## 语义判断与唯一修订

人口cue与多选接口先限制比较对象，随后将多轮历史、受理资格、隐藏义务和起始状态纳入输入合同。环境重放与比较单位、行为预测及可复现证据进一步落实执行身份；回归测试按意图/执行/判决、构建/接口/需求、规格演化分层。Dataset部分再区分污染、记忆与运行期泄漏，连接成员审计、删除参照和动态生命周期。后续目标分布、抽样及scorer分支仍保持同一条“何种证据支持何种声明”的主线，有效机制、原例、限定和费用说明不删不重排。

唯一具体缺口在OPE节：未先解释OPE任务，就直接使用logger、history coverage与指数下界。新增两短段：定义用旧策略日志估计目标策略回报；说明受限reset构造中当前状态/动作可常见，只有整条无reset历史保留初始转移信息，而目标策略恰好依赖该信息。由此解释最优估计器也受缺失信息限制，不误读为只有某个importance estimator方差不好。

定点核primary `https://arxiv.org/html/2609.19135v1` §1–3、§4–5：已知两个候选环境、logger与target、无reset信息轨迹及其随horizon变稀的构造。未将有限构造扩成所有OPE不可用，原适用边界与回退段原字节保留；未开展全论文/全版本或历史Report复审。

## 保存后验证与保全

- 最终10595行，SHA256 `0b5aa10aa472c4c824bd93a48e4dca4e5ee2cce39fe0947a324180eca5fc4748`。
- 完整实际diff：1个hunk，只插入4行、无删除。保存后实际读回current L2810–2844，含改区及双侧。
- `cmp`核同 baseline/current L1–2018；baseline L3033–EOF = current L3037–EOF；baseline Notes L7677–EOF = current L7681–EOF。段外与Notes原字节全保留。
- 代码围栏及其全部内部内容、source-family/semantic-body-binding标记序列核同；原文原行全保留，所以原URLs、脚注、链接和原始引文亦未改；只增加本家族的一个primary链接。
- 限定书稿working/cached `git diff --check`通过，index核同；未stage/commit/push或重置运行前修改。

下一精确起点：baseline L3033 / current L3037，`### Rater 数量不是常数：先分解方差，再分配预算`。后缝不算下一段验收。按已获授权继续同章独立D段，仍先新快照与重新加载约束，不继承本段通过结论。
