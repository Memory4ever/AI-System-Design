# Kimi canary发布家族必要证据（作者，待独核）

精确release `@moonshot-ai/kimi-code@2.7.0-canary.20261118115856-50ec3c3`，published_at `2026-11-18T12:13:27Z`，target `50ec3c3940a3f265cf1b99123d6d2ebf9c23aaa0`；RAW_kimireleases官方100条有界目录支持落窗。36条release说明已读，但只对具名compatibility/correctness命题局部深入；5分不改高分，不把全部36变Methods队列。

## 实际支持的边界

4891/4963/4965/4979官方PR核心与受影响files实际读，compare各merge_sha到target均ahead、behind_by0，merge_base等merge_sha，只证明这些commit在target祖先内，不证明运行正确。4891 files page1/100未穷尽104，不声称全PR审阅；本次只用已见v2/sessions删除与v1路由统一及官方兼容性说明，不审web打包产物。4963使用完整46文件列表导航，只读协议与session投影相关diff；metadata协议0.1.0、Session activity/last_turn_outcome和context水位/累计账单分责为wire breaking变化，不是所有客户端自动兼容。

4965核心路由实际diff与target sessions.ts的SessionAction/actiontable（567–606）/cancelSessionAction（675–761）对照：存在cancel而无abort注册，默认main且include_background仅严格true才处理detached任务；cold/不存在live路径返回cancelled:false且不resume成新任务（未知session/未知agent仍报错）。取消前台不等所有后台已停，也不等外部副作用撤销。直接目标文件支撑此有限边界，无本地/远程运行。

4979实际agentEnvironment.ts、acpTerminalRunner.ts受影响diff及target精确acpTerminalRunner.ts：overlay只装饰lease，非LOCAL环境原样返回；local terminalEnabled才包装进程、fs经ACP适配，不再把持久环境身份换acp:*。保留原local/SSH绑定与临时客户端能力分开，是预览后工具消失的具体修正，不授任意多客户端并发/真实SSH恢复可靠性。全部兼容升级、协议客户端、持久绑定迁移及负例回归费用仍需承担；PR自报tests不是本地通过证据。

## 4968描述/实现身份冲突：不采用continue能力

RAW_kimi_pr_4968 title/body描述新continue，但merge_sha `5ae973905cb3b2f80e3a781ec21f7bc5e76ee205` 的compare base_commit消息为`fix(sdk): reload stale sessions before starting btw (#5021)`；同4968/files完整3文件也是stale-btw SDK+测试+changeset，不是描述中的continue。不能把PR正文冒充实际实现。

定点恢复发布target的`packages/kap-server/src/routes/sessions.ts`（RAW_kimi_target_sessions）：完整SessionAction枚举与actiontable中无continue，全文只有循环continue而无continueTurn/hasUnfinishedTurn；因此本报告不采用此target存在新continue、原turn恢复或不伪造user消息的正面结论。无需为此核所有旧版本/全repo；仅保留该release说明/PR描述与目标路由不吻合，重开需要同一精确target可注册continue的真实路由或明确修正身份。其余已独立支持的cancel/wire/overlay贡献仍保留，不因一个未证子命题撤掉全家族。

RAW_kimi_files_*、RAW_kimi_contains_*及两个RAW_kimi_target_*均本日23:21–23:23+08正常官方获取，晚于窗口结束；未安装canary、未复现测试、未执行SSH。Books尚待实际比较，不预造gap。
