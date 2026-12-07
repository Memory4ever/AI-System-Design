# Ch26 独立语义审读 d

## 范围与停点

- Owner：`MULTIMODAL-EMBODIED-VLA`，仅写 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md` 与本记录。
- 已完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 使用顶部当前 Books checkpoint 路由，不据其结论批准正文。
- 连续实读：启动稿 1216–1331「Action-facing Representation 也是 Gradient Authority Boundary」与 1332–1365「Perception 可以分流，协同 Action 仍需显式耦合」两个完整自然小节；对应修后 1216–1369。每批读完整连续正文，不以标题或链接代读。
- 必要接缝：启动稿 Ch26 1190–1215、下一节标题与开头；Ch25 2423–2454 收束正文、Ch27 1–48 开头正文。未以章末 Review notes 或其他作者/审读结论作为通过依据。
- 下一未读完整小节：修后 1370「Online RL 应通过受限 Action Interface 接入 VLA」。不授此前未读或之后正文、全章、全书通过。

## 具体修补

1. 修正 learned action queries 存在就等于 gradient authority 已隔离的隐含跳步。用 `z=fθ(o) → q=mφ(z) → a=gψ(q)` 明示通常的梯度通路，区分责任划分、前向瓶颈、冻结/detach 与实际逐 loss 更新权限；不推断任何具体论文版本一定贯通或截断。
2. 在接口/辅助监督转入 latent 组合结构处补一句因果交接：收窄通道之后仍须检验 latent 编码内容，未来重建信息不等于可执行动作。
3. 在分流感知/动作耦合转入协作课程与奖励处补训练侧过渡，解释新问题为何从推理接口转向技能生产，而不让训练判分取得执行许可。

原段已有机制、条件分支、局部反退、成本与回退边界均保留；未重评论文、补造实现或 benchmark，也未新做 Research。修补属于本文内部一般计算图与推理关系澄清，没有新增需定点 primary 核验的版本技术结论。

## 快照与实际验收

- 修改前完整文件快照：`/private/tmp/books-ch26-d-3wm1jw/ch26-before.md`。
- 快照：1,652,476 bytes；SHA256 `6d0e33f2f3925be2a84b851e8894cd3dd63633a99f4f9f8b66fbfbb40676e7cb`。
- 修后：1,653,298 bytes；SHA256 `1bfe062415828c910263e5a36e38f8fcd49d66417509dd4202776b3dd8999d94`。
- 已实际读取全部三个差异块及双侧正文；快照到当前 `git diff --no-index` 仅三块（退出 1 表示存在预期差异）。
- 「Action-facing Representation」之前全部字节、下一「Online RL」标题起全部后缀精确相同；全文件 1066 个 HTML markers 的内容/顺序精确相同，全部 Markdown link targets 精确同序。
- 原全部非空行按序保留，仅替换明确列出的 learned-queries 段一行；两处过渡仅插入，不删原内容。已有 working/index 修改（启动 `MM`）均在快照中保护，未操作 index。
- 目标章 `git diff --check` 通过。仅 Markdown 推理澄清，无运行时代码或硬件实验；不把文本审读当运行验证。
- 不改共享 todo/state/plan、不 stage/commit/push、不创建子 agent。
