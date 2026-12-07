# Ch39 第二轮独立语义复核

- 日期：2026-11-17；知识 owner：`TRAIN-ZERO`；实际目标路径 `books/part-04-training-system/39-zero.md`。
- 切换章节后重新完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；读取 `docs/LEARNING_STATE.md` 顶部 1–8 行授权。仅带本章独立论证，不继承前章或旧 review/作者收据判断，不读 todo，不恢复 Research。
- 必要邻接实读：Ch38 `38-pipeline-parallel.md` 438–474 正文末尾、Ch40 `40-megatron.md` 1–76 开篇。Ch38 的 layer/stage 切分不会消除 DP 状态重复；Ch40 再组合参数 owner 与多维 group/执行顺序，交接一致。不授邻章通过。
- 本轮只新增本收据，无正文修改，不写共享 State/todo、其他章，不改 index，不 stage/commit/push，不另派 agent。

## 全正文实读与语义结论

独立从第 1 行连续实读到第 431 行真正机制正文末尾，准确停在第 432 行 `## Review notes` 前。实际有界批次：1–164、165–235、236–320、321–397、398–431，均无输出截断。432–482 行 notes 未作语义阅读，仅在全文件保全检查中比较字节。

从标准 DP 的参数/梯度/optimizer 清单，到 Stage 1 的 owner 更新、Stage 2 的梯度归约输出、Stage 3 的短生命周期参数视图，三个理想公式对应的被分片对象明确。`b_o=12` 明确包括 FP32 master 4 bytes 与两份 moments 共 8 bytes，另计低精度计算参数/梯度，没有重复记账；1B、8-rank 示例的 16/5.5/3.75/2 GB 算术与公式一致。正文明确排除 activation、临时 workspace、通信 bucket 和临时 full views，因此未把 1/D steady state 写成实际峰值保证。

Element-wise Adam 的等价依据是 owner 取得正确全局梯度、旧值、moments/step，且 loss、clipping、精度与边界不变；后续才引入 matrix/row/block 耦合，说明必须保原子粒度或额外 gather/padding/copy/算法变化。分片减少副本与低比特/低秩改变表示并非同一操作，basis、moment 坐标和近似运输没有被写成精确完整 Adam 更新。

Collective 生命周期也没有被省略：Stage 1/2 更新后同步参数；Stage 3 使用前 gather、消费后释放/重分片，backward 未保留的视图需重新恢复；prefetch 的遮延迟会扩大同时驻留集合。HSDP 分清 shard/replica 两个域与最终 accumulation 分母，按需通信分支保留 minibatch barrier，没有将异步推进冒充异步优化。结构粒度、persistent buffer 和 checkpoint round-trip 同时受 owner 身份约束。

Offload 后按 CPU 更新、copy/转换、host cache、GPU working set、D2H 排空与 Buffer-Free 推进，容量收益没有抹去链路、CPU、NUMA/pinned 或 NVMe 成本。ZeRO++、缓存编码与 checkpoint 最后仍以训练语义、版本和恢复验收收束；不把更高 Stage、更少 bytes 或可启动当通用速度/质量保证。

未发现本轮必须修复的具体推导、前置或接缝问题，因此不强造正文差额。未重新审计全部旧论文，未产生须定点 primary 核验的新技术结论。上述结论来自连续语义阅读，算术/保全脚本仅检查可判定项。

## 写前快照、完整差额与保全证据

- 私有全章快照：`/private/tmp/books-ch39-independent-ano25r/39-before.md`；修改前即保存，随后核 SHA 与目标一致。
- baseline/final SHA256 均为 `1fbd14c7771c8dd11ff1ac8b7bb962d3933dbff29faebbe63128cad9e877243e`。
- 全章 47020 bytes / 482 行；快照与当前章逐字节相同，实际完整 `diff -u` exit 0、无输出。
- 17 个 HTML comments/markers、32 次 URL、38 个 fence markers 原样保全；432 行起 notes 9985 bytes 完全未变。正文无相对 Markdown 链接。
- 只读复算状态示例得 `[16.0, 5.5, 3.75, 2.0]` GB（十进制 GB，与正文一致），没有冒充实测 GPU memory。
- `git diff --check -- books/part-04-training-system/39-zero.md` exit 0；收据保存后再对章+收据检查并实际读回收据。
- 进入时正文为已有 staged `M `，本轮保持原样，不把原 staged 内容算成本轮修改。

结论：Ch39 第 1–431 行机制正文的本轮独立连续语义复核完成，无必要正文改动；未授旧 notes、全部旧论文、相邻章节或全书通过。
