# W44 具体Books拟稿与窄位

## K4 Mind Lab / TRAIN-LORA

源[官方Oct29正文](https://www.mindlab.im/updates/adapting-causal-encoder-decoder-models-with-lora)，`raw-mind-lora.raw`；2+2+3=7。作者及w44_reader已分别完成必要层，独立记录以REVIEW为准。实际owner Ch30「Rank与target modules」中LayerLoRA完整段（marker2602-05988）之后、`Placement也可在训练中保持连续`完整段之前；前后两肩与邻章交接已读。此处已有rank/CKA/soft-gate allocation，但缺placement对共享KV写入身份的约束。不申请整章，只申请此两段及本人末注。

拟正文：

> Placement 还会决定多个 adapter 能否共享中间状态，而不只是可训练参数多少。若架构让前半层写入 shared compressed KV、后半层主要读取，把 LoRA 限在读侧可保留共享机会；但名字叫 decoder 的层仍可能是 KV producer，必须按真实依赖冻结其 K/V 与 compressor 路径，而非按层号一刀切。共享资格还要求相同 base、输入与 producer identity；每个 adapter 自己改变的 sliding-window state 仍私有，不能由共享 global KV 推成全部 cache 可共享。
>
> [一组受限的 causal encoder–decoder 适配对照](https://www.mindlab.im/updates/adapting-causal-encoder-decoder-models-with-lora)中，block 20 同时是首个 decoder 与最后一个 KV writer；冻结其写路径后，decoder-half rank16 的 validation loss 接近全层 rank16，但全层 rank8 同样或更好。三 seed 的 Geometry3K validation 与单 seed 的 test、长训和 A2UI 只支持局部选择，不证明所有任务 decoder-only 最优。Optimizer offload 下少一半 adapter state 主要省 host 状态，峰值 GPU 并未减半；gradient energy 也不等消融重要性。训练、状态驻留与回归都计费，质量或共享依赖不成立时，保留全层适配和独立 cache。<!-- source-family:SF-2026-MINDLAB-CED-LORA-20261029 -->

拟Review note：

> - `SF-2026-MINDLAB-CED-LORA-20261029` — W44，官方Oct29正文Setup/T1–2/placement与直接反侧必要层，2+2+3=7。仅采用writer-qualified共享compressed KV；不采用全cache共享、普遍decoder优越、6PR已合并/实现实测或client生产宣传。作者实际写入与自读、唯一非writer实际POST以后到REVIEW为准。

当前：root已授权此具体窄位，实际SAVE+完整自读已完成；sole-reader要求decoder-only措辞改为“只适配decoder”，已实际窄修，待其增量POST。不重必要层。

## K2 PyTorch / TRAIN-PRETRAINING

实际Ch28「Activation checkpointing移动了什么瓶颈」已读完整小节。已有activation存储/重算/压缩、DTR预算反侧，但未解释ordered effects在backward replay中改变外部状态。最小位为“Checkpoint这个词在这里容易混淆”整段之后、“保存与重算之间还可以改变所保存张量的编码”完整段之前。一段机制及本人末注，不锁整章。

拟正文：

> 重算还要求重放的是同一个计算及其状态，而不是只让输出 shape 相同。若 forward 算子带有 ordered effect，把它放入重算区会在 backward 再执行一次副作用；偏好省内存不能自动批准这种重放。可以对该算子的输出强制保存，让纯计算部分继续重算，代价是更多 activation 驻留。[PyTorch 2.15 的选择性 checkpoint 修正](https://github.com/pytorch/pytorch/releases/tag/v2.15.0)给出具体边界：eager 下 PREFER_RECOMPUTE 不再覆盖这类保存要求，显式 MUST_RECOMPUTE 仍是调用者选择；compile 不支持把 forward effect 接进 backward effect-token chain 时会拒绝后者，c10d 算子另有自己的规则。这不是全部 stateful 算子都不能重算，效应身份、状态恢复与真实 backward 回归未闭时，应保守保存或保留已验执行路径。<!-- source-family:SF-2026-PYTORCH-215-W44 -->

## K3 DeepSpeed / TRAIN-CHECKPOINT

Ch35「低精度参数恢复要区分数值、编码与更新状态」完整局部与Resharding前肩已读。当前把optimizer/main parameter合称canonicalstate，no-load-optim仅在缺该state时降合同是正确的，但未拆“保master/重置moments”与“由model副本重建master”两个请求。最小位为marker SF-2026-MEGATRON-6666之后、Resharding标题之前，一段+本人末注。

拟正文：

> 是否恢复 optimizer moments，还应与是否恢复高精度 master 分开声明：可以有“保留保存的 FP32 master、重置 Adam 历史”的 warm restart；把低精度 model weights 转回 FP32 则已经丢失原 master 的额外精度。不能因 `load_optimizer_states=False` 就默认两者等价。[DeepSpeed 的具体修正](https://github.com/deepspeedai/DeepSpeed/pull/8891)保留这一分支，并将缺必要 shard、layout/alignment 失配的加载拒绝；显式 module-only 又是另一份 warm-start 合同。它的 BF16、无 offload 回归不覆盖所有 FP16、MoE 或 NVMe 配置。额外读取、重分片和数值校验都计费，原 master 无法取得时，必须明确采用较弱起点，而不将成功加载称为精确 resume。<!-- source-family:SF-2026-DEEPSPEED-0199-W44 -->

## K5 Triton 与 K7 FlashInfer / INFER-TENSORRT-LLM

Ch49 TMA小节中pipeline phase/generic-v-async proxy完整段及更深stages列表已读。现有ready/reuse概念未解释原子flag下lane与CTA作用域，亦未解释parity barrier领先两phase的alias。拟在“双缓冲或多级缓冲让producer…”完整段之后、更深stages列表之前补两段，每段各自来源marker，非重写TMA或全章。

拟正文：

> 原子 flag 的 acquire/release 也要说明覆盖哪些线程：若 payload 由整个 CTA 协作读写，而只有少数 lanes 执行原子操作，lane 的 ordering 不能自行签发全 block 的发布或可复用资格。Compiler 可以在 release 前、acquire 后插入 CTA barrier，使参与者先完成相应访问，再由原子建立跨作用域的顺序；relaxed 分支不取得同样保证。[Triton 的受影响 lowering 修正](https://github.com/triton-lang/triton/pull/10816)支持这一执行边界，不能由指令名字推导零同步成本或任意跨 CTA 的全局 barrier。额外 rendezvous 会占用资源，合法作用域或 control flow 无法证明时，保显式同步与已验库路径。<!-- source-family:SF-2026-TRITON-39-W44 -->
>
> 即使每次 arrive/wait 都存在，循环复用的 barrier phase 仍可能错代。只有 parity bit 的等待只能区分受支持的相邻 phase；producer 领先两次会让旧 parity 与新 phase alias，等待者可能错过预期完成。可在重用前等待 consumer 的 acknowledgement，限制领先距离，或为最终发布使用独立 barrier。[一个受限 FP8 decode 修正](https://github.com/flashinfer-ai/flashinfer/pull/6443)分别采用这两种办法；有限长期压力测试无 hang 与输出 bitwise 相同，不是所有调度或架构的活性证明。额外 barrier/state 与 stress 回归都计费，phase 生命周期未闭时保留较粗同步，而不由输出数值正确批准 pipeline 可无限复用。<!-- source-family:SF-2026-FLASHINFER-073RC1-W44 -->

以上为保存前具体拟稿。root后已逐处授窄位，实际SAVE/全新增与直接完整两肩/本人注自读完成；sole-reader R8/R9/R10实际POST通过，四章窄位全释放。实际Ch28将c10d明确为“不适用这条eager override”；Ch49将release前汇聚此前访问与acquire后约束后续访问分开；Ch30将decoder-only改为“只适配decoder”。当前采用以Books真实落盘及REVIEW为准，不把上面历史拟稿当第二权威正文。
