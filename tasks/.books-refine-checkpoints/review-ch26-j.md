# Ch26 第二轮独立语义复核 J

连续实际读完当前 3005–3428 行的完整 Safety envelope 与 Evaluation ladder 两个大节，另读3429–3464协同控制后侧。涉及模型/输入/权重信任边界、abstention与监视、想象/生成约束、恢复支持、形式规则、离散可达与backup、评估分母/进展/物理终态、skill前后置与next-skill readiness。没有读取他人结论，沿用本章本轮已重载的权威上下文；不启动Research或全旧论文审计。

两处具体修补：

1. Safety开头把一份包含uncertainty阈值、monitor、approval等的配置表直接说成能把单次错误限制在可恢复范围，超过后文的条件化论证。改为目标与成立前提：感知覆盖、约束模型、时限与可信backup仍须成立；verified skills也限定在验证覆盖当前条件时保留，不把名称当普遍安全保证。
2. Action precondition段把「环境真值和physical commit」一起归给safety envelope，与本章environment/outcome owner直接冲突。改为真实outcome由环境提供，controller/envelope决定physical commit；保留verifier/enforcer/参数蒸馏三种placement。

其余正文原样。各原论文公式、数字、版本、限制与反证未改；新增部分是本章的权限/逻辑一致性修正，不冒称已实现shield或新实验。叙事由局部约束的条件化保证推进到实际评估，再到组合readiness，未以成功均值替代安全或整链交付。

写前全章快照 `/private/tmp/ch26-j-review-dnt8Py/26-before.md`；SHA `b228afaf6836ca51934231a967bebd7ce662df5b71c9f18aa22cb00fddaff79c`。写后 SHA `4d72505834b97e606e6397be4b956f43148400419c29ea7ddd270887ff2657ab`。

完整两处diff和3005–3022、3348–3364双侧正文已实际读回。Safety标题前、协同控制标题后逐字节相同，整章仅两行替换；marker multiset972、URL multiset1216全相同。目标章working/cached diffcheck通过，未stage/commit/push，未写共享队列。

下一完整大节3429协同控制，已连续在读至3464，继续到真正Review notes前正文结尾。
