# Ch21 独立语义复核收据

日期：2026-11-17。Owner：`MODEL-MOE`。本角色仅写本收据与 `books/part-02-model/21-moe.md`，不改其他章节、共享任务文件或研究队列；无 stage / commit / push。

## 独立实读范围

- 完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；`LEARNING_STATE` 只采顶部当前 Books 授权与研究继续暂停边界，不使用旧日级结果作本章通过依据。
- 以本轮基线的行号连续实读 Ch21 1–1620：1–1307 全部机制正文、自检与小结，1308–1620 全部 Review notes / evidence trace。分段输出中的省略已补读 440–510、575–590、1380–1395 等相应原段，不将搜索命中或数量统计替代正文实读。
- 实读 Ch20 892–926 的真实正文交接、自检和小结；Ch22 1–110 的实际开篇、四种长度能力、位置、Attention / KV 成本与例子。确认 Ch21 是回到 MLP 的参数容量轴，不是 Sampling 后的新算子；Ch22 接序列容量轴。
- 未读取或继承旧审读收据、todo 或首轮作者结论；审阅技能用于检查正确性、可读性、owner 边界与最小修改，不据技能执行自动提交。

## 语义判断与最小修复

基础推理按 Dense MLP 的容量/计算绑定 → Router shape 与 Top-2 演算 → total/active 参数比较边界 → balance / capacity → dispatch / grouped GEMM → combine 闭环展开；之后按容量组织、训练信号/状态、预算、专家功能/更新边界、执行工作集组织分支。实读时核了各分支改变哪个变量、保留哪条接口、质量/通信/存储代价与回退；未将“更多激活”“更均衡”“更低代理”当作功能或性能保证。

发现并修复三处具体的读者推理障碍：

1. SD-MoE 公共/私有投影段直接使用 rank-`k` / `2k`，但本章 `k` 已定义为路由激活数，也未先定义谱基秩。现在显式定义两侧谱基秩 `r`，将相同代数界写成 `2r`，不改变投影式或证据结论。
2. 子空间 router 段的 `O(N d k_r)` 使用了不同于本章 token 数 `N` 的候选数口径，且 `k_r` 未定义。现在明确 `k_r` 是子空间秩，并以本章 `E` / `d_model` 重写单 token 成本 `O(E * d_model * k_r)` 与 linear 的 `O(E * d_model)`；只绑定符号，不改既有复杂度比较。
3. 末尾总览图声明 `Attention branch unchanged`，但正文已解释 Attention 参数/可见性、状态 block 与序列压缩分支。图前补一句仅回顾基础 FFN-MoE，防止把主干接口外推为所有分支共同不变量；原图与正文分支均保留。

以上只涉及本章符号定义和既有分支的总结作用域；没有引入新技术事实、修订论文实验结论或新增 benchmark，故未重新开展原论文审查。既有论文段落只做本章语义与因果链审阅，不认证其全部原件、实现、数字或复现实验已在本轮重核。

## 实际读回与保全

- 已实际完整读回全部两个修改段与一条新增段及双侧：SharpMoE → SD-MoE → 梯度耦合/ExpertWeaver；last-E router → 子空间 router → 不确定性开头；device-group剪枝 → 总览图 → 参数/序列轴交接与系统设计段。
- 修改前 Ch21 与 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/21-moe.md` 字节核同，基线 SHA-256：`15de31bf75c1edb7e51b345d82544fee27bc9332cedb89d9ad7c0c58c62acd5f`。
- 按三处有界改动做逆变换后，全文与本轮基线精确相同；因此除上述两段符号澄清与一条图前限定外，本轮没有其他正文变更。32 个 fenced code blocks、全部 HTML comments / source bindings、URL 有序序列、完整 `## Review notes` 后缀均与本轮基线精确相同。
- 原314883 bytes / 1620行 → 新315262 bytes / 1622行；增长只是上述澄清，不以数量证明语义无损。保全判断同时基于逐段实读、具体 diff 和有界逆变换。
- 上一轮完整原稿已缺失，不能据本轮快照或持久归档宣称首轮全无损；本收据只对本轮基线到本次保存负责。

## 已执行验证与完成边界

- Node 只读验证：精确逆变换 PASS；32代码块、全部comments、URL序列及Review notes保持 PASS；3个本地Markdown文件链接，缺失0；64个fence边界配对。
- `git diff --no-index` 限定本章对本轮基线：仅三处上述变更；人工完整读过该 diff。
- `git diff --check -- books/part-02-model/21-moe.md` PASS；`git diff --cached --check -- books/part-02-model/21-moe.md` PASS。已有 staged/working 修改不作本角色所有，不重写 index。
- 最终章 SHA-256：`267096421e61667fc45cbfd9a628ab35963f0f8340acc70e601519799b35cb73`。

结论：Ch21 本轮独立语义实读与三处最小澄清完成；未发现还需改动的高置信具体章节推理错误。此结论不是全书通过、论文全量事实核验、GPU/训练复现或首轮无损证明。本单章角色结束。
