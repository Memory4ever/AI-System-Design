# Ch45 第二轮独立语义复核

- 日期：2026-11-17；知识 owner：`INFER-KV-CACHE`；只写本章及本收据。
- 换章后完整重读 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；读取 `docs/LEARNING_STATE.md` 顶部 1–8 行 Books 授权。仅从本章重建论证，不继承前章、旧作者或审阅收据，不读 todo/旧 Review notes，不恢复 Research，不派 agent。
- 必要邻接重新实读：Ch44 `44-decode.md` 328–365 正文收尾，Ch46 `46-continuous-batching.md` 1–68 开篇。前者交出 Decode state advance，后者消费每请求不同长度的 state 组成 iteration-level batch；不授邻章通过。

## 连续实读边界

完整从第 1 行连续实读至第 2183 行真正机制正文末尾，准确停在第 2184 行 `## Review notes` 前；2184–2838 行旧 notes 未作语义阅读/验收，只比较字节保全。未以标题、检索、脚本或旧论文结论代替正文阅读。

实际有界批次为：1–120、121–232、233–325、326–408、409–476、477–558、559–646、647–728、729–810、811–896、897–970、971–1046、1047–1128、1129–1205、1206–1285、1286–1368、1369–1444、1445–1532、1533–1600、1601–1678、1679–1768、1769–1860、1861–1940、1941–2018、2019–2105、2106–2183。所有批次均未截断；没有未读正文尾段。

## 独立语义判断

基线先区分 Prefill 已产生首 token logits 与其后新增位置的 forward 次数，token-row 账 `N*T_p+N*(N+1)/2` 对 `N` 不被误写成总 FLOPs 倍率；容量 `2*L*H_kv*d_h*b` 又与实际 allocator/page、临时状态和并发分账。128 KiB/token、8192 token=1 GiB 的示例自洽。GQA/head layout、权重是否先放得下、名义 token 预算与真实释放页之间的约束在相应机制前说明。

复用主链先固定构造路径、引用与传输就绪，再扩到 prefix、adapter、connector、分布式对象和 claim。非 prefix 分支把 RoPE 坐标修复与 hidden/Value 的 conditioning 缺口分开；固定 query/KV 的分块归一合并不替任意 chunk 拼接签 exactness，跨模型映射、consumer 适配与合成 KV 也各有独立训练/误差/回退边界。未为制造差额合并这些不同压力下的分支。

选择部分区分 sparse read、不可逆 eviction 与 offload/recall，未来 query 的可见性决定哪些统计仅是 proposal。Attention mass、value 范数、结构/role、head/query 相关性和 learned scorer 没有被统一提升为未来效用真值；逻辑预算、保护项、整数化、page/layout 和评分成本跟随各自路径。删除一项后重归一化的输出差、query Gaussian 指数矩与归一化期望的区别，均与后续 consumer/误差边界一致。

表示压缩接着区分 token、feature、depth、bit、exact main/residual、合成缓存与 trained producer/consumer。Value 的可逆配对变换不为层间平均授无损性，K 的 RoPE/Norm 顺序也未被任意穿越；codec 无损只相对于其输入 codes，分母质量、重复计量、有效 bits、append frontier 和临时重建没有从成本中消失。普通接口可运行、容量释放、局部 attention 快与完整请求 SLO 被保留为不同证据对象。

分层恢复把全历史可寻址性与本步 exact selection、实际 HBM residency 分开；prediction 只做 I/O hint 的路径要求最终补漏，改变实际读集的路径则明确近似。Host backup、H2D、映射发布、引用/lease 与最后读者先于地址复用，program/tool phase 只影响保留优先级，不能替身份与容量授权。

最后模型状态变化仍有独立契约：affine recurrent transition 的组合不等于任意模型可拼；稀疏 exact checkpoint、suffix 近似重建、group input anchor 与 FA token KV 不混同；rollback 恢复 transcript、state HEAD 与 committed cursor，early exit 需补未来可读状态，双向更新须重验 immutable frontier。压缩/复用的局部误差证据与任务/归因评价分离，收尾再交给动态组批，章内递进可顺读。

## 唯一最小修补

第 479 行原写“exact prefix sharing 只要模型、tokenizer、position 与前缀字节一致，就能安全复用”。这将部分身份字段写成充分条件，和 174–197 行已明确的 adapter、construction/execution identity、授权与读取就绪前提不一致；同 token/位置但 adapter 或构造路径不同，或者尚在传输中，均不能直接安全消费。

仅替换该行开头为“仍须满足前述完整 identity、授权与读取就绪合同，而不只是……一致”，回指已有完整前提。其后位置/conditioning、correction state 与所有分支内容不变。这是章内前提一致性修补，没有新增技术、实现或实验断言，因此未扩展 primary 检索或重审全部旧论文。

## 快照、完整差额、实际读回与保全

- 写前完整私有快照：`/private/tmp/books-ch45-independent-gP3FGQ/45-before.md`；489909 bytes / 2838 行，先核 SHA 与当时目标一致。
- baseline SHA256：`c50eb1a42bcd2ff8752d9354c031ae212accf1df61b7f170520abf46e9d777c5`。
- final SHA256：`94dcde94051eb057a67f022af691990b8633bc9416284fb07b677a644d16cbd0`；489960 bytes / 2838 行（+51 bytes，行数不变）。
- 实际完整读取快照→当前 `diff -u` 两侧，仅第 479 行 replacement；保存后实际读回 465–493 双侧及 174–197 前置合同，确认没有删掉原必要字段或改变非 prefix 近似边界。
- 逆替换唯一差额逐字节还原 baseline 成功；除明确措辞修补外，全章全部旧字节原样保全。
- 全部 365 个 HTML comments/markers 顺序/字节相同；全部 URL 301 次完全相同；fence markers 92→92。
- 未语义阅读的 2184 行起旧 notes 尾部 120969 bytes 完全相同。正文 4 个相对 Markdown 链接目标均存在（包含无 `./` 前缀路径）。
- 只读算术复算为 131072 bytes/token、单 8192-token 请求 1 GiB、10000/10200=98.0392% input-token hit rate；不将这些算术当实测性能或语义验收。
- `git diff --check -- books/part-05-inference-system/45-why-kv-cache-speeds-up.md` exit 0；保存收据后再对章+收据联合检查，并实际读回收据。
- 进入时章节已有 staged `M `，本轮用私有快照隔离自身差额；不改 index、共享 State/todo、其他章，不 stage/commit/push。

结论：Ch45 第 1–2183 行全机制正文的本轮独立连续语义复核完成，仅收紧一处 prefix reuse 充分条件；不授旧 notes、全部旧论文、邻章或全书通过。
