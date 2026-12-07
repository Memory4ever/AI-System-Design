# 2025-03-26 两处 Books 差额：提交非作者写前复核

作者提议，尚未入书。两段分别由 Ch36 / Ch54 拥有；审查正文、直接前后段与正在进行的其它写入后才能授权原位修改。文章原件、反侧及本窗归属见 [作者证据](EVIDENCE_NEXT.md#长序列训练与异构-kv)。

## WLB-LLM：Ch36

`TRAIN-DISTRIBUTED-TRAINING` [有界 Attention Workload Pool](../../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool)。读当前 SHA-256 `42b1b6af772d67e6956dbc92b9a7c4c30101ac1fa6cb91430d7213299b9629a7`；插在「数据 packing identity 归第 27 章」段之后、CAD「另一种拆分不是扩大固定pool」段之前。左段已有固定该步 raw samples、DP pool 与精确 owner，右段是计算角色与布局分离；本段只解释另一个决定是否改变 sampler 的分支，不改两者，不写 Ch27/38。

> 保持本 step 的样本不变并不是唯一选择。若特别长的文档让多数 pipeline 微批等待，并且允许调整样本到达顺序，sampler 可以先在当前批按各文档的 attention 工作和线性算子成本装包；仍无法配平时，把离群文档延迟到可配对的后续批。组内 context parallel 是另一层决定：按文档对称切分能让各 rank 的有效 attention 工作更接近，却可能让 tile 变细、降低 kernel 效率，因此用实际 shape 的 profile 比较逐序列与逐文档切分，而不只比 FLOPs。[WLB-LLM v1](https://arxiv.org/html/2503.17924v1#S4) 的有限训练对照没有证明延后后的每步样本权重和恢复轨迹相同。应用这条路线时要约束等待、记录排队文档及归属，并用相同数据预算检查训练与恢复；不能保证这些条件或较细切分没有净收益时，保留固定 step 样本的重排与原 kernel。<!-- source-family:SF-2025-ARXIV-2503-17924 -->

## Jenga：Ch54

`INFER-GPU-MEMORY` [多类 cache 共享 HBM](../../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract)。读当前 SHA-256 `637f9a92d88aa90b44123e309dbb18ea2a83ab13f6c71b77e9e8dd7513de0656`；插在 Rimuru 段之后和「多模型切换还可在 tensor 身份上复用驻留」段之前。现文已覆盖 LCM 对齐、子页全空才合并和连续行限定；本段只说明如何改善何时能归还大页，不重复按层缓存方法或推算法。

> 大页能否归还还取决于小页的回收时机。若 A、B 两个请求的小页交错占了每个大页，A 完成后即便出现很多空小页，只要每个大页仍有 B 的活引用，就没有同等容量能转给另一类状态。[Jenga v1](https://arxiv.org/html/2503.18292v1#S4.SS3) 尽量在一个大页内分配同请求的小页，让它们更可能在相近时间可回收；可逐出但仍有效的前缀，与完全空闲、仍在读的状态也不能混计。这不是无碎片保证：生命周期不再一致、页内剩余空间难填或者更大的 batch 拉长每 token 延迟时，净收益可能变小。应分别量可转交页数、复用和 TTFT/TPOT，再与分池或较保守的分配比较，而不是根据已释放的小页数调整全局容量。<!-- source-family:SF-2025-ARXIV-2503-18292 -->

## 实际保存后作者回读

依 [已通过的 PRE](INDEPENDENT.md#ch36-与-ch54-窄-pre)，仅上面两个位置各一段实际写入；Ch36 第二句已按 PRE 替换为「若特别长的文档让流水线等待……桶内凑齐一轮的微批份数时每个微批分一篇……」，Ch54 原文。作者重新顺读每章实际段及两直接相邻段，两个唯一 family 标记各一次，去各自新增段和空行均恢复 PRE 摘要。

| 本次实际写入 | 完整文件 SHA-256 | 段 SHA-256（不含换行） |
| --- | --- | --- |
| Ch36 L929 | `119018dafc4459be9b9609979326356349e44d963fd5bc937df0702f09aa7c13` | `426ac5b3644d03b0395b926135445eacde07b8bf43bba616fbc2164d02eaa533` |
| Ch54 L419 | `058408c60255d01f348e2fbe11d22fd8b3af01b57046b7710659bbcdefa3e830` | `8fae3fe7bf1a455e5eb92929585c0695effd4f3c80f704b91e228685f9643a5a` |

待非作者直接读盘并记录 POST；不代整日报签收。
