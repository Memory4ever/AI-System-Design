# W09 Books 写前建议，待主线独立复核

仅为逐字建议，无共享写入。两个落点是不同 owner；同章其他投入、正文改动及 POST 由主线协调。两项均可独立接受或不接受，不以接受本周作为书稿写入凭据。

## Ch45 `INFER-KV-CACHE`：冷层读取前，先验探测能否代替逐头读取

放在 [Ch45「Eviction 与 Offload」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) 的现有低秩 K 索引分支之后、引向冷端聚合的段落之前。现有段落已拥有低秩索引、块 I/O、驻留与精度边界，但没有「读哪些」本身也要访问冷数据、以及探测不一致时逐层回到逐头确定读集的分支。Ch47 只拥有页及合并契约，Ch56 拥有服务调度，不转移责任。原件为 [§4.3、图 9/11](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=8) 、[§6.1–6.5](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=10)。建议一段：

> 冷层保存完整前缀时，先判断读哪些 token 也有 I/O 成本。[IMPRESS](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=8) 先读本层少数注意力头的 Key，用当前 query 比较它们选出的重要位置。一致性够高才共用这组位置；不够时回到逐头选取，这仍不等于 full attention。还要算上探测失败后的额外读取，以及位置映射、块重排和质量回归。作者在 PIQA 上降低阈值后读键更少，准确率却从 79.1% 降至 77.5%；即使冷层保有完整副本，本次也可能漏读重要历史。质量或总时延不合时，仍应与完整读取或重算对照。

## Ch47 `INFER-PAGED-ATTENTION`：所有分段都空时仍须定义 query 输出

放在 [Ch47「分页状态如何交给其它算子」](../../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) 的分段公式后、共享 prefix/PAT 段前。现文以互不重叠非空段推导，说明空段跳过，但没有所有段为空、合并阶段没有任何有效输入的 query/writeback 边界；Ch44 的 decode 路径不拥有分页计划合约。原件为 [FlashInfer 0.2.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.2) 和 [#868 `MLAPlan`/测试](https://github.com/flashinfer-ai/flashinfer/pull/868.patch)。只引支持的输出，不能替全家族定义空 LSE。建议一段：

> 各段为空与整个 query 没有可见 KV 不同：前者可以从合并中跳过，后者仍要按接口完成这个 query 的输出，不能让调度器因没有有效页而漏掉它。[FlashInfer 0.2.2 的 MLA 修复](https://github.com/flashinfer-ai/flashinfer/pull/868.patch) 为零长 KV 安排一次零跨度工作，不把占位当成合法 token；测试仍比较输出向量，但跳过空行的 LSE 对比。用到归一化统计的消费者应单独验空行约定，不从输出向量正确推断该统计也已定义并通过。
