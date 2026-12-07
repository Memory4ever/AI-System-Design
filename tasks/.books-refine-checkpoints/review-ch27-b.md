# Ch27 第二轮独立语义复核：Quality filtering 连续单元

- 日期：2026-11-17；Owner：`TRAIN-DATA`；本次唯一写入范围为 Ch27 本节与本收据。
- 独立上下文：完整加载 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，以及 LEARNING_STATE 顶部 Books 授权。未读作者/其他复核收据、todo、plan 或首轮通过判断；未恢复 Research。
- 实际连续实读：写前 `27-data.md:596–840`，从 `## Quality filtering 在过滤什么` 到该节末 SQL 双训练消费者的完整段落；写后对应 `596–848`。按完整段落读完本节，不以 source marker 或固定行数提前停止。
- 必要上下文：直接前文 data tags/附加字段至旧594；Ch26 结尾 `Reflection` 与知识树/Part IV 交接；Ch28 开篇的 data sequences→objective/gradient/optimizer 分责。仅用于交接，不授邻章复核。

## 论证实读与发现

已核本节从质量信号与准入分布公式出发，经过编辑/抽取的语义保全、群体/语言与多模态覆盖、表示与集合选择代理、reasoning 结构偏差、compute/unique-data 门槛，再到 training-effect、安全污染及纠正监督的因果链。各分支的代理观测与训练真值有区分，成本、反退与旧路径保留在机制附近；没有把单一 quality 分数授予通用语义或安全权威。

发现一个具体解释缺口并最小修补：旧703只说非均匀抽样后保留逆概率权重，却未定义抽样协议与归一化。工程读者可能把逐次概率直接用于无放回子集，或先去重后仍沿用相同权重；也不易从文字看出为何等权消费改变 objective。现在在原段内定义固定 checkpoint 的 `ell_i`、独立有放回抽样与正支持 `p_i`，给出完整池均值、估计量及期望推导，明确零支持、低概率高方差和去重/无放回不直接沿用。保留原段的 low-rank 近似边界、训练轨迹不保证、负侧、全部费用与回退，不改选择 recipe。

仅为该修正定点核原论文 [2606.16045v1 §5.2 与 Appendix A](https://arxiv.org/html/2606.16045v1#S5.SS2)：原算法每次独立抽样，以 `1/(s*p)` 估计 loss 总和；附录明确 with-replacement/multiset 和期望推导。本书多除 `n` 是明确改写为完整池均值。未重审全部旧论文、全版本、实现与 benchmark，不把此次语义实读记为全部旧事实已重新 primary 核验。

## 保存、读回与 QA

- 写前完整章快照：`/private/tmp/books-ch27-b-20261117-p4e0VL/27-data.before.md`，SHA256 `e5e54b83ba31f96afa2558e71deb6349ece5d465892f4da130a883c3148a2526`。
- 保存时 chapter 已为 `MM`，保留既有 staged/unstaged 修改；未 stage、commit、push。
- 仅替换原段中一句泛化表述，加入8行；原段其他所有完整句及全部章内416个 HTML 标记按顺序保全。替换块之外内容与写前快照相同，旧596前内容不动。
- 实际读回全部快照差额及双侧段落（写后694–726），并读回节尾→下一节入口；公式定义、均值归一与失败边界闭合。
- 独立数值检查：两项 loss=`[1,3]`，抽样概率=`[0.9,0.1]`，枚举两次有放回抽样，等权均值期望=`1.2`，上述重要性加权期望=`2.0`，与完整池均值=`2` 一致。
- 目标文件 working/cached `git diff --check` 均通过；没有新增链接或变更原链接，新增 fenced block 成对闭合。
- 写后 Ch27 SHA256：`56009ab4818454a5943c2eeeb7e39b140aa1e6b96747282075d986f936d40230`。

## 真实停点

下一尚未连续复核的正文标题是当前849（写前841）`## Synthetic data：从“先生成再打分”到 Specification Compilation`。仅读入口作交接，不授其后内容完成。尚未抵达真正的 `Review notes`，本收据不授 Ch27 整章或全书通过；不改共享 State、todo、plan、索引及邻章。
