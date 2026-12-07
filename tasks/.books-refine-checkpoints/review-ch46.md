# Ch46 第二轮独立语义复核

2026-11-17，owner `INFER-CONTINUOUS-BATCHING`。root换章完整重读AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State只顶部授权；邻接实际读Ch45正文2167–2183及Ch47开篇1–42。单章重建判断，不继承旧收据，不恢复Research。

## 实读与语义结果

机制正文1–325连续实际读完（1–150、151–325，均未截断），326是真正Review notes。旧notes不作为机制阅读，仅机械保留。

静态槽位的18/12例子先解释机会而非FLOPs，iteration定义再容纳chunk/speculation；KV生命周期与token/块双预算使“填空位”成为可提交的work计划。slot复用后的结果身份、释放重算/保留/offload的不同代价与nano-vLLM特定快照的phase-exclusive政策已经明确，不把机制名推出混合执行或公平性。

后半按合批资格与新work类型推进：不同cut先补私有层区间、早退出buffer/alias与原模型近似分开，请求内可写参数增加effect兼容性；候选multiplicity不共用随机draw，PRM排队计数不是墙钟期限。确定性路径先私有候选、验证与KV同边界提交，再解释选择性触发的校准风险；diffusion仅替换调度量子而不由scheduler决定生成完成语义。最终交给PagedAttention的具体问题是变长KV的物理配置，与前章状态预算和后章地址解耦一致。

未发现本轮必须修复的具体推导、概念前置或接缝，原文不强造差额。未新增版本/实验断言，因此未扩成旧论文全量审计或性能测试。

## 保全

- 私有完整快照 `/private/tmp/books-ch46-independent-z8UUoY/46-before.md`；baseline/final SHA256均 `8815ef052a0d9bf6c5600e02faf8b53fc7c90722a9fdcb67bc8ef8edfb13352e`。
- 全文32379 bytes/363行逐字节相同，Notes尾4025 bytes相同；11comments、12URL、12fences序列原样，全部本地链接目标存在。
- scoped diffcheck通过；只新增本收据，未改Books/index、未stage/commit/push。

完成范围仅为Ch46全部机制正文的独立语义复核与本轮保全，不授邻章或所有旧来源通过。
