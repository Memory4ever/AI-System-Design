# Ch26 第二轮独立语义复核 H

连续实读当前 2282–2663 行完整「数据演进：从专用演示到多来源对齐」与「Sim-to-real 不只是视觉 domain gap」。包含监督来源/角色、时空本体对齐、示教质量/重标、交互与协作数据、语义保持、持续学习/策略池、reset/fleet、模型/噪声空间更新、域条件与生成环境状态。延续本章已完整重载的权威上下文，不读他人结论与共享队列，不启动研究。

具体最小修补两处：

1. 注视监督段的「与上一段 derived transition label」已没有对应前文，实际紧邻为共享手部骨架预测。改成明确指向「前述共享手部骨架的预测接口」，保留两条监督选择及机器人动作监督边界。
2. Future chunk prediction 原称「可以迫使模型利用 demonstration」，把训练目标直接写成条件被实际使用。改明它只提供训练压力，是否消费示范仍须示范替换/移除干预验收。未把该建议当作者已完成的实验，也未动现有 stationary/tabletop 与有限实机证据限制。

其他正文原样。没有把 derived label、模拟真值、域不可分 probe、策略平均保持或生成场景验证升级为真实动作/安全证据；未发现要修改论文公式、实验数值或版本事实的具体问题，未全量重审旧论文。

写前快照 `/private/tmp/ch26-h-review-yGeQm5/26-before.md`；SHA `2776598197f0a7673d9e7a7764a64ab2909431f15e2f99eadd43d98c4209a1e9`。写后 SHA `bd9c687e23d9d177c3b961bdca7253c887b9426fb1daae6b62ff24f49775d66b`。

完整两处 diff 与双侧实际读回已执行（2395–2410、2418–2437，另补2389–2395前侧）；逐字节核「数据演进」前与 Latency 标题后全相同，完整章只两行替换，其余原行保留。marker multiset 972、URL multiset 1216 全同；目标章 working/cached diffcheck 通过。只写本章与本收据，不 stage/commit/push。

下一连续实读点：2664「Latency 与 control frequency」；继续直到真正 Review notes 前正文末尾，不在此结束。
