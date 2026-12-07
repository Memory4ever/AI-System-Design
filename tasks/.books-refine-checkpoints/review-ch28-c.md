# Ch28 独立语义复核 C

2026-11-17；root连续实读1466–1914，覆盖完整Learning-rate schedule与Mixed precision两大节，不以标题/格式扫描替代。前段以optimizer更新与token预算为前提，后段明确数值编码如何干预同一更新链。下一真实未读1915 `## Activation checkpointing 移动了什么瓶颈`；不授整章通过。

逐段核了schedule与噪声/返回权重/适配的分账、horizon-free与终点冷却、dropout/随机参数law、逐层LR与真实梯度路径、clipping顺序，以及弱更新写回、误差传播、scale身份/可见性、batch相关性、moment低bit递推和gauge。原分支的假设、成本、反侧与旧方案仍成立；本轮不是所有旧论文/版本/实现再审计。

只修Mixed precision内两处内部因果表达：

1. 原“Forward activation局部误差只需在当前输出尺度足够小”误忽略后续传播。改为前向误差仍沿后层传播，后向弱信号另受更新和训练horizon累积；不预设所有误差必被放大。
2. 原“trajectory invariant基本成立”未定义、可能被读作低精度必须逐点复现全精度；改为数值语义与目标质量验收。原“大batch用gradient noise掩盖量化误差”也混淆了噪声及不同误差的平均方式；改为batch改变两者，不能预设增batch必消除或掩盖误差。长训、形状、optimizer与端到端成本检查保留。

均为既有推理链的一般数值/因果边界澄清，不新增论文、版本或benchmark事实。所有原论文机制、数字、链接、标记保留；没有用删研究细节换取流畅。

写前`/private/tmp/books-ch28-c-20261117-qBZikz/28-before.md` SHA256 `d95483cbbe8883e7c4286fe3a466f72d0153577275befefa3ec48682cf1d998d`；写后`a66cbeb643a82dc6d9a25e3667c5e42da81c70ef7c8c5bc1ff5a1487b3033572`。实际全量读回两处no-index差额与双侧上下文；替换块还原后逐字重建写前全文，HTML comment全序列相同。限定diffcheck另随共享验收执行。不stage/commit/push、不恢复Research；此收据不覆盖后段与首轮缺失基线。
