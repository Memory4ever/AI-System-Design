# Ch14 第二轮独立语义复核

- 时间：2026-11-17 15:42 CST。
- Owner：`MODEL-SELF-ATTENTION`；只写 `books/part-02-model/14-self-attention.md` 与本收据，不修改邻章、State、todo 或 Research，不 stage/commit/push，不委派。
- 结论：已完成本章机制正文的完整独立实读及必要窄修，可交 root 做本轮汇总；不是只用格式、数量或旧作者通过记录授章通过，也不据此授全书通过。

## 实际读取与判断范围

完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只采用顶部当前 Books 复核授权。正文按自然单元实读：快照行 1–913（现行 1–925），从单头 Q/K/V、缩放、mask、三 token 算例到全部表达/学习、归一化/no-op、路由诊断、稀疏与视觉选择、替代表示、递归写入、FlashAttention、转换/执行分支，最后知识树交接、自检和小结。未以旧收据、todo 或 Review notes 中的历史“通过”判定语义完成；Review notes 为来源元数据，保全检查采用字节比较，不声称本轮重做其所有历史证据审阅。

邻章定点实读 Ch13 行 418–463 的工程约束、交接与小结，Ch15 行 1–115 的单头瓶颈、投影/拼接/输出投影及分化入口；本章把位置机制接在输入、Q/K、score 的不同位置，与两肩一致。正文较长，但研究分支按表达与学习、归一化、支持选择、匹配/状态、执行来分组，不将它们写成同一条替代史。各分支的近似对象、训练/状态成本、直接反侧与 fallback 已在机制附近保留；没有为了篇幅删论文段。

## 本轮修复与保留

1. 因果 mask 后补训练并行与 next-token label 的接口：每个位置读合法前缀、预测下一 token；loss 真值不进入该位置可见 K/V，避免把整段并行等同于读取未来。
2. 单头完整公式后补合法支集上的 softmax 定义和分数支路梯度 `a_ij g_iᵀ(v_j−y_i)`，把 routing、Value 载荷、饱和与学习信号连起来；保留梯度是固定 Value 的局部分支而非全网络总导数的边界。
3. 修正 projection-free Gaussian 核的过强表述：对称 affinity 行归一后仍可非对称；底层对称距离约束与独立 Q/K 的非对称双线性打分不同，没有反向宣称任意定向匹配都可表达。
4. 递归写入节补最小固定矩阵状态及其 shape，再以平方回归误差推导 delta update 和范数归一化步长；明确当前样本修正不保旧关联、零 key 不写入。这是解释用最小算式，不私补论文的完整更新/遗忘配方；整体状态比较仍属 Ch22。
5. Sinkhorn 编译分支前补行/列 marginal、配额可行性、交替缩放与 query 耦合的前置，区分有限迭代与收敛 plan，也不把双边配额当普通 decoder 必需。

新补部分是基础代数与概念接口，不引入近期实验、版本或性能断言，因此本轮没有开启外部全源/全版本审查；原有论文条件、反例、来源和未复现限制均保持。没有改代码，也未声称运行训练、GPU、kernel 或 benchmark。

## 保存后检查

- 已实读所有修改段与直接前后接缝：缩放→mask→softmax→算例、kernel 参数化→距离归一→密度读出、固定状态→回归写入→向量步长/多尺度、转换→Sinkhorn 前置→冻结编译，未发现新增概念倒置。
- 相对本轮快照实际 diff 为 **新增12行、替换1行（Git +13/-1）**，其余旧行不改；唯一替换保留原归纳偏置/尺度/高维集中/适用与来源限制，只收窄非对称性断言。root 定点读差额后提醒全 mask 边界，新增 softmax 定义已显式限定非空合法集合、复述空行另行处理，并实际读回。
- metadata、全部 fenced blocks、全部 HTML/source/semantic markers、Markdown 链接序列均与快照一致；代码围栏成对，本地 Markdown 链接缺失 0；`## Review notes` 至 EOF 字节相等。
- 限定 `git diff --check -- books/part-02-model/14-self-attention.md` 通过；本轮不修改已有 index。本章启动状态为 `MM`，保存后仍为 `MM`，该状态包含运行前 staged/unstaged 内容，不把全部 Git diff 冒称本轮所作。
- 初次只读校验尝试使用 `node`，环境无该命令，改用 Ruby 只读检查；archive 首次字符串比较因编码不同为 false，随后以二进制字节比较与 SHA 实核一致，并非快照内容差异。

## 保全证据与限制

- 本轮启动章节与 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/14-self-attention.md` 字节核同，快照 SHA-256：`e64ba9c23eb2a70f925b6d72500228a7a91c0bad752dac95e2a5b29036a3f90d`。
- 持久归档 `tasks/.books-refine-checkpoints/baseline-before-independent-20261117.tar.gz` 内本章抽取内容，与临时快照二进制相等，均为 241930 bytes、同上 SHA。
- 本轮保存章节 1166 行；SHA-256：`5417306a62f7431e09adfb36ccf73d759d20e1cc7c6b4c09d1a8a2a58fa53290`。
- 这里只证明相对本轮独立复核快照的窄修与旧内容保留；首轮完整原始基线缺失，不能证明首轮前后全书无损，Git index 也不能替代该基线。
- 语义结论限于完整读取的当前正文、基础计算与分支边界；不是原文所有定理证明、全部像素/源码、历史 POST 状态或所有未来长度/任务的重新认证。远程链接保持但未全网逐条重抓。未读、未运行的实验不授结果。

root实际读取本轮完整差额并补核基础代数：三项softmax的分数支路梯度与中心差分最大绝对差`5.27e-11`，二维delta更新残差式差`2.78e-17`。这些只是说明算式的独立数值spot-check，不认证研究定理、训练效果或运行性能；全mask行限定也已实际读回。
