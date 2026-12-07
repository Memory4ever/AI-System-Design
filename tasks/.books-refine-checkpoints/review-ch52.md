# Ch52 第二轮独立语义复核

2026-11-17，`INFER-DYNAMO`。换章完整实读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State仅读Books授权。私有完整快照 `/private/tmp/books-ch52-independent-9I2J2R/52-before.md`，不继承其他章或旧收据判断。

正文连续实际读取1–165、166–315、316–483，无截断。真正Review notes在484，旧尾不作新的语义通过。必要邻接仅读Ch51机制收尾340–370与Ch53开篇1–48。

## 语义结果

单engine状态问题先引出request/control/state三路径；metadata可见、源端形成与目标可消费分开，再以两池35ms/30ms算例说明命中并非更快。Routing由locality/cost进入稳定affinity、hints、乐观目录与reservation，再解释selection分片和monitor/request双写者reconcile；这些各自的状态owner与失败条件明确。

Tiering与planner将复用成本和容量延迟纳入控制，之后的分布式执行按移动KV/query/权重/adapter及固定或可变布局展开。Transport发起/推进/完成、旧新ownership与ready evidence不混同；failure恢复区分权重存活、请求frontier、expert副本和membership/graph epoch。迁移/重配置保留临时双驻留、dirty追赶、最终同步与回退；结尾将声明式拓扑交Ch53、PD break-even交Ch55，未将所有研究分支冒充Dynamo已实现。

发现一处真实对比错误：L316把固定layer split写成一次请求只交接一次。逐token仍可反复跨同一层边界，固定的是空间分工；改正该句，并将后文recurrent分支解释为迭代进度可选切分。保留all-local/full-remote的代价与全部后续网络/state条件。这是基本执行关系和章内前置修补，不新增产品/论文事实，未扩展旧primary审计。

完整唯一差额及保存后310–345上下文均实际读回，未用标题/脚本代替正文阅读。

## 保全

- Before SHA256 `bef4b4b0402e4287871754ad9034676b3b61747b543745639035a74f4776db4d`。
- After SHA256 `9c85ae8c59001bbb28fc952b22b65075fc4abdaf1f2a5498835d7fce6c186f49`。
- 65571→65721 bytes，556行不变，只有316行replacement；逆替换逐字节还原。28comments、36HTTPS URL、26围栏分隔符均保留，Notes后12487bytes完全相同。
- 不修改共享Research或其他章，不stage/commit/push；限定diffcheck另统一执行。

本结论覆盖本章当前全部机制正文与本轮差额，不声称全部旧primary重新核验或生产运行通过；首轮缺失原始完整基线的限制仍在。
