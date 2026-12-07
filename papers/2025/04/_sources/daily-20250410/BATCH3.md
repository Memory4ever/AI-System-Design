# 04-10 第三批：系统补检与具名对照

均由 04-09 CS 原榜 New 定位，惟 #65 的前身不是本日新发；只考虑本窗实质扩展。精确提交与范围选取见 [DISCOVERY](DISCOVERY.md#系统分类补检)。作者实读原文必要范围；未复现，未取得其它书稿写权。

| 项目 | 必要证据与反侧 | Books |
| --- | --- | --- |
| #35 [Thanos v1](https://arxiv.org/html/2504.05346v1#S4)，`2+2+2=6` | §4 Alg. 1/2、App G Alg. 8：一组删除后联合解局部补偿，而非多个独立单权重误差相加；特定掩码用结构组来约束，不是推理时动态调用稀疏率。§5 Tables 2–3、附录 D 2:4/4:8 对照：PPL 和 zero-shot 不同端点，App A.2 直接承认 unstructured 某些 zero-shot 输给 SparseGPT；App H.2 批量求解连某些 A100 工作点也需再切块。Fig. 9 测剪枝准备时间，不拿它作实际稀疏 decode kernel 或吞吐。校准与分块求解、metadata、可执行稀疏后端均付费。 | 仅报告。Ch49 已覆盖曲率局部近似、pattern 与 kernel 资格；本次没有证据改变运行时合同。 |
| #65 [Safe Automated Refactoring v1](https://arxiv.org/pdf/2504.05424v1)，重要扩展、不重评分 | 直接对照 [2023 同作者 NIER 稿](https://arxiv.org/html/2308.11785v2) §III–IV，tensor analysis、找副作用、PyDev/WALA 做重构早已公开。早稿已经有推测类型思路；本次增量是 §3.3.2 等就绪判定在当前实现里的具体条件、与 §4 Table 5/6 的项目级实证：19 项目中 326/766 函数满足转换条件，call graph 缺节点与 side effect 会挡转换，未闭时保 eager。§4.2.7/4.2.9 的时间/模型质量对照不等语义证明；类型猜测开启、历史 TensorFlow 环境、无通用 ground truth，不能外推 PyTorch graph safety，也不以后来会议日期覆盖本条。 | 仅报告。Ch49 消费检查与 semantics/runtime 分层；本次新增实证不是新编译合同。 |
| #159 [TAGC v1](https://arxiv.org/html/2504.05638v1#S3)，`2+2+2=6` | §2.2、§3/Figs. 1–3：把 Index AllReduce 与按 shard Reduce 到 owner 的 Count Sketch 路径分开，另有 preliminary sparsification、选择层及流水 overlap。LHC 的可聚合编码并不能证明 TAGC 整条更新逐值无损。§4 两个各单 RTX 3080 的 host、10 Gbit/s、约 162M GPT-2/OpenWebText；Table 2 全层压缩较原 FSDP 慢，选择性有收益；Fig. 4 有验证 loss 差，不能把原文的质量修辞改成 bit-exact。压缩、解码、occupancy 和低带宽适用条件均计，§5 高带宽域可能负收益。 | 仅报告。Ch39 已有 FSDP 梯度 owner/通信与回退条件；有限网络/模型、选择策略和失真作为日报证据。 |
| #366 [Nonuniform Tensor Parallelism v1](https://arxiv.org/html/2504.06095v1#S3)，`2+3+2=7` | 深入 §3.1 Alg. 1、§4.1 Fig. 5、App A Figs. 12–13：故障副本以较低 TP 计算，健康组在组内临时把梯度搬到和它相同的同步分片，以统一 DP reduce 的逻辑 tensor 索引；归约后还原计算分片。并非把两个不同 rank 同号的 shard 直接相加。§3.1 印刷 offload rank 数出现 `N2−N1`，不以此处为公式实现说明。§5.1/Figs. 8–9 原型是两台 DGX-A100、两 DP replica、1 个 PP stage，验证搬运与最后反传重叠但不总遮蔽；§5.3/6.1/6.4 Table 1 与 Figs. 6–7/10 的 32K B200 是仿真、降本地 batch 或备份/功率另有条件；同批大小、失效联动、显存、复位和电热成本不能打包成近零训练损失。未复现，也不从叙述补造不同样本量的同步归一实现。 | 整合：Ch37 实际单段、[独立 POST](INDEPENDENT.md#ntp-实际写后复核)通过，已释放窄位。Ch37 已有静态换布局和规模同步尾延迟，没有“同一训练步中各 DP replica 用不同 TP，跨 DP 前后换逻辑分片”的边界。 |
| #392 [V-MAGE v1](https://arxiv.org/html/2504.06148v1#S3.SS3)，`2+2+1=5` | §3.3、§4.2–4.3、App B Fig. 9/App A Table 4 将同一 RaceGame Level 1–3 的 history/no-history 明列（history 同时含前三截图和模型历史语句，不是只改变帧数），并且统一为 screenshot→action 接口，不等给模型结构化世界状态；这改变历史观测的输入合同。5 名人类和模型 Elo 不证明感知或规划因果；帧/历史/提示、离散动作及不同模型侧 budget 仍可能混杂，不能凭模型错误类型宣布纯视觉识别失败或真实实时能力。Fig. 5 标题的 six 与主文五种环境口径不同，不采用游戏数作证。 | 仅报告。Ch66 的分层评价已有接口，保特定历史消融，不把游戏排名写成 VLM/机器人普遍结论。 |

**具名排除 #378。** [Leanabell-Prover v1](https://arxiv.org/html/2504.06122v1#S4) §3.1–3.3 与 §4 Table 2/Figs. 3–5 只分整套继续训练/后续 Lean outcome RL 的不同 checkpoint；不同基座及 pass@k 预算不合并。§5 的 RL 后自反思减弱是作者定性观察，未有将同一数据/预算减去 cognitive-behavior 示例的隔离。整套配方的有限分数不单独改变该日关心的“训练行为能否迁入”选择，作者不纳入。请独立检查此排除是否过窄；不据此否认形式验证回报或全部结果。

**本批独立核对。** #366 正式证据及 Ch37 实际 POST 单独通过。其余四项与 #378 排除见[后续批次正式证据](INDEPENDENT.md#后续批次正式证据)，不重复核。此处不签整日。
