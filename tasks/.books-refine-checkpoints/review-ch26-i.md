# Ch26 第二轮独立语义复核 I

连续实读当前 2664–3004 行完整「Latency 与 control frequency」，覆盖分段预算/后端、压缩/切分/视觉选择、一步高层动作、buffer覆盖算例、异步接续、接触快反馈、streaming、快慢语义、延迟感知RL与自适应horizon。另读Safety后侧至3062行，下一节尚在读，不授通过。沿用本章本轮已重载的权威上下文，不读他人结论、Research或共享队列。

唯一具体修补：原「同步VLA每个control tick都重算完整语义backbone」把高层query/replanning与低层servo tick混为一个周期，也把一种实现说成所有同步VLA。改为一种同步实现每次重新规划重算主干，并明确该周期不一定等于servo tick；等待压力属于高层刷新预算，不意味着低层必须随之停转。后续双速状态、cache身份、训练陈旧度与fallback保留。

其余正文原样。连续核各局部倍率与完整sensor-to-actuator预算、摊销动作率与新观察率、数值/训练接口与实际控制、延迟扰动与硬件争用、horizon与计算联合选择的成立条件和反侧；没有发现须改论文数学、benchmark或版本事实的具体问题，不全量重审旧论文。

写前快照 `/private/tmp/ch26-i-review-rOO7de/26-before.md`；SHA `bd9c687e23d9d177c3b961bdca7253c887b9426fb1daae6b62ff24f49775d66b`。写后 SHA `b228afaf6836ca51934231a967bebd7ce662df5b71c9f18aa22cb00fddaff79c`。

完整单处diff和2917–2937双侧正文已实际读回。Latency前与Safety后逐字节相同，完整章只一行替换；marker multiset 972、URL multiset 1216全同，working/cached目标章diffcheck过。只写本章/本收据，未stage/commit/push。

下一完整自然节起点3005「Safety envelope」；继续至真正Review notes，不在此结束。
