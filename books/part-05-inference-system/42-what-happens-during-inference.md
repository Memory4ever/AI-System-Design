# 第42章 推理到底发生了什么

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-REQUEST-LIFECYCLE`
**Legacy Chapter:** Ch38
**Status:** 本版定稿

**Roadmap Intent:** 一个请求从 API 进入，到 token 流式返回，经历哪些阶段。

## 本章要回答的问题

Part IV 最终交付了一个可加载、可验证的模型资产。但模型文件并不会自己接收请求、管理显存、安排 GPU 工作或持续返回 token。一个请求从 API 到达后，究竟经过哪些状态？为什么 LLM inference 不能被理解成一次普通的 `forward()`？TTFT、TPOT、throughput 与 goodput 又分别测量哪一段系统行为？

本章的核心判断是：**LLM inference 是一个持续演化的 token-generation process，而不是一次无状态函数调用。**请求会依次经历输入处理、admission、Prefill、Decode、streaming 和完成清理；每一步都在改变 token progress、KV ownership、GPU memory 与调度资格。

本章用 `T_p` 表示 prompt token 数，`T_generated` 表示模型最终选入生成序列的 token 数（含未展示的 EOS，不含被拒草稿），`T_visible` 表示客户端实际看见的输出 token 数。`R` 是活跃请求数，`t_a` 是请求到达时间，`t_i` 是第 `i` 个可见 token 的交付时间。

## 从“加载模型然后调用”开始

最朴素的 Serving 设计是：

```text
HTTP request
-> model.generate(prompt)
-> HTTP response
```

这个抽象对调用者很方便，却隐藏了系统最重要的事实：

- Prompt 长度和输出长度都可能不同。
- 第一个 token 与后续 token 的计算形态不同。
- 请求生成期间持续占有逐层 KV Cache。
- 不同请求可以在每个 Decode iteration 动态组合。
- 用户可能在完整答案结束前持续接收 stream。
- cancellation、timeout 和失败都需要回收状态。

普通 stateless handler 通常在一次调用里完成大部分工作；LLM 请求则可能在数百个 scheduler iterations 中保持存活。系统调度的不只是 request，而是 request 在某个 token position 上的运行时状态。

## 负载差异不是 HTTP 协议差异

传统后端也可能有长事务、streaming 和有状态计算，因此两者不是绝对二分。关键差异是：在 LLM Serving 中，变长、自回归和 GPU-resident state 从特殊情况变成了主导负载形态。

| 维度 | 传统后端服务的常见抽象 | LLM Serving 的主导抽象 |
| --- | --- | --- |
| 调度单位 | request、transaction 或 task | 携带 phase、token progress、KV ownership 和 SLO 的 request state |
| 工作量估计 | 路由和请求类型通常能给出较稳定边界 | 成本随 `T_p`、未知的 `T_generated`、stop policy 与并发共同变化 |
| 执行形态 | 一次 handler 内完成主要计算 | Prefill 处理已知 prompt，Decode 按严格依赖逐 token 推进 |
| 活跃状态 | 常在外部存储或进程内维持业务状态 | 每个活跃序列持续占有 GPU KV Cache 与调度表项 |
| Batching | 固定批处理或 request-level worker pool | 每个 iteration 按 token budget 重新组合 active sequences |
| 用户 SLO | end-to-end latency、availability、error rate | TTFT、TPOT、deadline、request/token throughput 与 goodput |
| 路由依据 | endpoint health、区域和实例负载 | 还要考虑 model/adapter identity、prefix/KV locality 与可用 cache capacity |
| 扩缩容信号 | QPS、CPU、memory、queue length | 还需要长度分布、queued tokens、active sequences、KV occupancy 与分位数 SLO |

只按 QPS 比较两个请求，会把一个 `T_p = 32`、`T_generated = 8` 的短交互与一个 `T_p = 32K`、输出长度未知的请求视为相同工作。只按“连接是否仍在”调度，也会忽略请求当前处在 Prefill、Decode、blocked streaming 还是释放阶段。后续章节会分别展开这些机制；本章先冻结它们共同依赖的状态契约。

## 从 Deployment Artifact 到执行身份

Part IV 第 35、41 章交付的是经过转换和验证的 deployment artifact。Runtime
加载时必须把它解析成一个不可含糊的 execution identity：

```text
model revision + architecture
+ tokenizer / special tokens / chat template
+ base model + adapter / merge state
+ dtype / quantization and KV format
+ runtime version + inference TP/PP/EP layout
+ generation / stop metadata
```

训练 checkpoint 的 rank/file layout 不能直接充当 Serving layout。Runtime
可以按目标 GPU topology 重新选择 inference `TP/PP/EP`，但新的 mapping、kernel
和 quantization path 必须已经通过 artifact conversion validation。类似地，动态
adapter 不是请求上的一个普通字符串：它参与权重选择、batch compatibility、
prefix-cache identity 和审计。

共享一个 backbone 执行检索和生成时，execution identity 还要绑定 attention mode、输出 head 与状态消费者。检索 adapter 关闭，只恢复了权重选择；还须恢复生成所需的 causal 路径和原 lm_head，让 cache-aware 调用按当前 mode 维护状态。Bidirectional 检索产生的表示不自动成为 causal generation 的可复用 prefix；切换前后应清理或隔离不兼容状态，并验收实际 forward 与输出，而不是只检查 adapter 字符串或参数差为零。

`arXiv:2603.28554v1` §3.4/§5.2–5.4支持这个权重—算子—状态分界，但同代码路径的 greedy/固定seed输出一致不证明跨实现或任意 sampling 分布等价；50次循环也不认证并发隔离。Head保全、mask切换、视觉首步处理、KV驻留/重建及完整调用都计费，单实例全局mode切换还会串行化检索与生成；端到端质量和并发SLO未验证时，保留独立retrieval/generation实例或请求隔离的执行路径，不由局部显存节省批准任意共享。<!-- source-family:SF-2026-ARXIV-2603-28554 -->

这组身份是后续状态机的静态前提。请求再携带 prompt tokens、sampling
parameters、SLO 和 runtime state。静态 artifact identity 与动态 request state
没有分开时，cache reuse、故障恢复和行为回归都无法可靠解释。

## 请求状态机

先冻结一个与具体框架无关的状态机：

```text
ARRIVED
  -> VALIDATED
  -> TOKENIZED
  -> WAITING_FOR_ADMISSION
  -> PREFILLING
  -> DECODING
  -> FINISHED
  -> RELEASED
```

还可能出现旁路：

```text
WAITING / PREFILLING / DECODING
  -> CANCELLED | TIMED_OUT | FAILED
  -> RELEASED
```

每次状态迁移都必须维护不变量。例如请求进入 `DECODING` 前，prompt 对应的初始 KV state 必须已经可用；进入 `RELEASED` 后，属于该请求的资源引用和调度资格必须解除，不能再按其旧状态执行。共享 prefix block 则可能仍被其他请求使用，或由 cache manager 保留以供后续命中；释放一个请求不等于删除所有相关物理 block。以 [vLLM 的 prefix-cache 管理](https://docs.vllm.ai/en/stable/design/prefix_caching/#free)为例，请求释放会减少引用计数，无活跃引用的 cached block 仍可保留内容，直到分配器需要其空间时再驱逐。具体共享与回收机制归第47章。

这些状态同时涉及控制面与设备执行。取消后可以立即停止安排下一轮，却不能把仍有GPU任务读取的block立刻分给另一个请求；必须等相应执行完成或失效被确认，才真正回收。逻辑终止、stream关闭与物理释放因此可以发生在不同时间，不能仅凭一个request枚举判断buffer已安全复用。

当取消恰好与副本分配并发，等待分配的调用已经结束，副本却可能刚刚收到任务。路由器只取消等待对象会漏掉这个迟到的执行。[Ray Serve 的回归修复](https://github.com/ray-project/ray/pull/52591)在分配任务结束时再次检查取消状态。如果外层等待已取消、内层仍成功返回副本结果，就向该结果补发取消。测试用受控的迟到分配确认取消能传到模拟副本。计算停止和设备资源释放仍由实际执行层确认。保留这种晚到清理要多追踪一次分配结果的寿命，在没有跨执行层确认的实现里，路由器只能报告取消已请求。<!-- source-family:SF-2025-RAY-2-46-0 -->

应用层合批还要区分单请求的等待与整个批的执行。[Ray Serve 2.42.0](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/batching.py#L289)收齐一批后、调用批函数前滤去已取消的请求；若没有剩余请求，就不启动这次批调用。进入共享执行后，[副本的取消分支](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/_private/replica.py#L1635)不因单请求取消就主动终止批方法尚未结束的输入接收任务，因为共享工作可能还需要输入。不同时间点的取消有不同回执；应分别验批前全取消、部分取消和在途批仍有请求的情况。保留接收或等待执行方确认也有资源成本，但不能以客户端断连推断共享批或设备已停，更不能据此提前回收。<!-- source-family:SF-2025-RAY-50054 -->

有重试的服务还须区分 logical call、一次客户端 attempt 与真正进入 engine 的 execution。某次 attempt 超时或断开，只表示该 subscriber 不再等待，不必自动结束仍能被同一 call 的重试接回的 execution；反过来，engine 接到 abort 也不能收回已发出的 GPU step。若每次超时都创建新 execution，重试会把同一批长 Prefill 一再付费，即使客户端新 call 的到达率已经回落，服务仍可能停在无法及时交付的状态。请求侧的 `TIMED_OUT`、engine 的终止确认和物理资源回收因此是不同事件，不能用一条断连回执同时证明。<!-- source-family:SF-2026-ARXIV-2611-08684 -->

[受限 overload 对照](https://arxiv.org/html/2611.08684v1#S6)比较两条恢复分支：拒绝部分重试以减少新执行，或让同 call 的重试附到尚存的执行。后者先查 live execution，再只对确需创建者收取 retry budget，可避免预算误拒无需新增 GPU 工作的重连；它也要求稳定 call identity、能找到原 execution 的代理状态与明确保留/清理边界。立即传播最后一个 subscriber 的断连会使重连无处可接，而延迟清理又会增加无人等待的工作与驻留。单 GPU、合成 open-loop 的恢复可伴迟到或丢失，所测 deferral 从未真正触发清理，不能把十秒或低于容量的创建率当充分恢复保证；按 timely 与完整交付目标选择 shedding、有限保留或原串行重试，并独立验证真实终止、清理及多副本路由。

## 一次端到端请求

### API 与输入处理

Frontend 完成认证、限流、schema 校验、chat template、tokenization 和 generation parameters 归一化。Tokenizer 必须与模型资产一致；错误的 vocabulary、special tokens 或 chat template 不一定触发 GPU error，却会改变输入语义。

高 prefix-cache hit 会省掉多数 Prefill，却不自动省掉 lookup 之前的 tokenization：全文重新编码仍可能成为 TTFT 和共享 frontend 的容量瓶颈。可在保持模型原始 token IDs 的前提下，将 family-specific pre-token 边界、保序 BPE 与结果组装放入预分配 GPU graph，以固定 capacity 承载动态 occupancy；仅匹配 token 数或还原文本不能证明输入语义相同。safe-boundary token 复用和短输入 CPU 路径继续合理，GPU 也要支付搬运、buffer 和共享执行成本。[GraphTok 的五配置/单 H100 研究](https://arxiv.org/html/2610.13325v1)支持有限编码分支，Dynamo 模拟只测前端容量；request-level template、截断、Qwen NFC 归一化及未支持配置仍须保留各自契约和 fallback。<!-- source-family:SF-2026-ARXIV-2610-13325 -->

### Admission

请求不会因为已经到达就必然立刻运行。系统需要判断模型与 adapter 是否已加载、prompt 是否超过限制、是否有足够 KV blocks 和 token budget、排队后是否仍可能满足 SLO，以及租户配额和优先级是否允许进入。

Admission control 的目标不是让 queue 永不为空，而是避免接受一个注定造成 memory exhaustion 或大面积 SLO violation 的请求。

### Prefill

Prefill 处理已知的 prompt tokens，得到第一个 next-token distribution，并在每一层准备后续需要的 prompt K/V。它可以整段执行，也可以分块推进；只有最后一个有效 prompt 位置的 logits 才用于本请求的首输出。它决定第一个输出 token 何时可能产生，也是长 prompt 影响其他请求的主要入口。

### Decode loop

普通自回归 Decode 每轮把上轮采样出的 token 作为当前输入，计算并追加这个输入 token 的 K/V，结合历史 KV Cache 产生下一个 token 的 logits，再做 sampling。单个请求内部存在严格依赖：

```text
token_i
-> forward step
-> logits_i+1
-> sampling
-> token_i+1
```

不同请求可以在同一轮共同执行，但同一请求的第 `i+1` 步不能早于第 `i` 步完成。

例如 prompt 是 `[a,b,c]`：Prefill 计算这三个位置的逐层 KV，并由 `c` 位置的 logits 采样出首个输出 `y1`；此刻 `y1` 已知，却还没有经过模型来形成自己的 KV。第一轮 Decode 输入 `y1`、把缓存推进到 `[a,b,c,y1]`，再采样 `y2`。因此“已生成 token 数”与“已计算 KV 的位置数”不能混为一个进度；若 `y2` 已满足停止条件，普通生成无需为它额外执行一轮 forward。这个输入—缓存—下一个输出的顺序也见 [Transformers 的缓存循环](https://huggingface.co/docs/transformers/main/cache_explanation#cache-storage-implementation)；第43～45章再展开计算和缓存成本。

### Streaming 与完成

Token 经 detokenization 后可以持续发送给客户端。模型侧停止条件包括 EOS、stop tokens 和最大生成长度；系统侧还包括 cancellation、deadline、quota 和 transport failure。

生成停止、文本提交和流的最终状态是三件事。配置了文本 stop 时，服务端只发送已确认不会成为停止串一部分的前缀；仍可能跨分块匹配的后缀先保留。正常结束时才判断是否裁掉匹配的停止串、是否提交已确认可发送的余文，并按真实结束原因发送 final。取消、超时或流断裂时，不默认释放仍未确认的后缀，也不承诺成功的 final 能送达。已经发出的文本不能撤回。没有传入 stop 或 stop 列表为空时，不增加这层缓冲延迟。[Qwen 的早期改动](https://github.com/QwenLM/Qwen/commit/a7be70ab412e8141fc60a35213423483130eb54e)展示了为何要区分生成侧停止与文本提交，但不是可靠实现：Python `len` 在这里计的是字符串长度，不是模型 token 数，且缺省或空列表没有正确走无延迟路径。采用这项契约仍须分别验收跨分块匹配、无 stop 和终止路径。

同一个生成起点必须用当前 token 序列的坐标表示。[Qwen 的批推理示例修正](https://github.com/QwenLM/Qwen/commit/78352b5a795d1eaedb3babd738d79daa75e7791a)给出这个边界：若批宽为 6、某行 prompt 实长为 3，裁掉左侧 padding 后仍从索引 6 扫描，就会漏掉处在索引 4 的停止 token。应分别验证模型是否已停止生成，以及客户端可见文本是否按该停止条件截断。

完成不是“最后一个 token 已算出”这么简单。Runtime 还必须解除该请求的 KV 引用、按共享和异步完成规则回收可用资源、清理 request state、记录 usage 与 latency，并确保 stream 的终止语义对调用者可见。

沿 `y1`、`y2` 对照两种异常：客户端迟迟没看到 `y1` 时，先分辨是在 admission、执行，还是传输；收到 `y1` 后取消，则必须阻止还没提交的 `y2`，已开始消费 KV 的操作结束后才能重用空间。模型输出、客户端可见和释放资源分别有时间戳。若先理解请求本身，可直接走到[这些时间戳怎样定义指标](#指标必须绑定时间边界)与[小结](#小结)；源码案例用于第二遍追执行位置。

再把 `y2` 换成不展示的 EOS。假设提示一次算完、没有缓存命中，也不做投机。Prefill 读提示并选出 `y1`，一次 Decode 读 `y1` 并选出 EOS，随后停止，不再把 EOS 喂回模型。两次模型执行、两次选词，缓存写到 `y1`，客户端却只拿到一个词元。若 `y1` 在 120 ms 送达，结束通知在 160 ms 到达，后面 40 ms 是等待收尾，不能算作两个词元之间的间隔。

## 实现案例：nano-vLLM 中的一次请求闭环

nano-vLLM 适合用来验证上述状态机，因为它把 engine loop、scheduler、block
manager 与 model runner 保留为几个可直接追踪的组件。这里讨论的是项目
`main` 分支在 2026-07-30 的实现，package version 为 `0.2.0`。它是作者明确定位
的轻量实现，用于观察机制；它既不是 vLLM 当前 V1 的源码缩写，也不能替代生产
Serving 对 streaming、cancellation、multi-model、故障恢复和分布式控制面的要求。

以下“当前代码”仅指上述日期描述的实现范围，不表示今天的`main`仍保留相同行为；阅读这个案例是为了定位调度、执行与提交责任，而不是把当时的policy变成所有runtime的定义。

它的顶层循环可以压缩为：

```text
add_request(prompt)
-> tokenize
-> Sequence(status=WAITING, is_prefill=True)
-> Scheduler.add

while waiting or running:
    seqs, is_prefill = Scheduler.schedule()
    token_ids = ModelRunner.run(seqs, is_prefill)
    Scheduler.postprocess(seqs, token_ids, is_prefill)
    collect FINISHED sequences
```

这段循环揭示了 Serving Runtime 的核心 contract：scheduler 不执行模型，
model runner 不决定谁获得资源，postprocess 则必须把本轮计算结果提交回请求与
KV 状态。一次 iteration 只有在三者都完成后才算真正前进。

对一个没有 prefix hit 的请求，状态演化是：

| 时刻 | Scheduler / Sequence 状态 | Model runner 输入 | KV 状态 |
| --- | --- | --- | --- |
| 到达 | `WAITING`、`is_prefill=True` | 尚未执行 | 尚未分配 |
| Prefill 调度 | 预留 block，记录本轮 `num_scheduled_tokens`；若已排入 prompt 尾部，当前代码先置为 `RUNNING` | prompt 的未缓存区间 | 将新 K/V 写入 `slot_mapping` 指定位置 |
| Prefill 提交 | `postprocess` 提交本轮进度与首个生成 token | 最后 prompt position 已产生首 token logits | 初始 KV history 现在可供下一轮 Decode |
| Decode iteration | 每个 active sequence 调度 1 token | 每请求的 `last_token` | 读取历史 block table，并追加一个 position |
| 停止 | `FINISHED`，从 running 移除 | 不再进入下一轮 | 引用计数递减，block 可被回收 |

表中把“排入本轮”和“执行结果提交”分开，是因为当前代码会在完整 prompt work
被调度时先修改 `RUNNING` 标记，而真正可供下一轮使用的 KV 与生成 token 要等
`ModelRunner.run()` 成功返回并完成 `postprocess()`。通用 Runtime 可能采用不同
枚举，但不能省略 reservation 与 commit 的语义边界。

这个简化实现还暴露了一个重要的版本化 policy：当前 `schedule()` 只要选出了
Prefill work 就立即返回，因此同一次 model-run batch 是 Prefill 或 Decode
二选一，并不在同一轮混合两种 phase。它仍然可以在 iteration 边界让请求进入、
推进和退出，但“iteration-level scheduling”不等于“每个实现都必须把 Prefill
与 Decode 混在同一个 kernel batch”。第46章会继续拆解这个边界。

从第一性原理看，真正应从案例中保留的不是类名，而是四条不变量：

1. 调度结果必须同时满足 token budget 与 KV capacity。
2. Model runner 必须收到与 request progress 一致的 tokens、positions 和 KV
   mapping。
3. Sampling 结果只有在对应模型执行与 KV 写入完成后才能提交给 sequence。
4. Finish、preempt 或 failure 都必须定义 KV ownership 的处置方式。

## 指标必须绑定时间边界

### TTFT

```text
TTFT = t_1 - t_a
```

它测的是从到达到首次可见输出，包含这条路径上的排队、分词、模型执行、采样和传输。若请求直接结束而没有可见 token，就没有这个观察点；可另报到流关闭的时间，不能用它补作 TTFT。只测 GPU Prefill kernel 也不能代表用户看到的 TTFT。

### TPOT

下式只使用同一客户端观察点的 `T_visible`，不直接取 engine usage；未显示的 EOS、被裁掉的停止串不计。如果多个 token 随同一 chunk 交付，应明确它们共用可见时间戳；若无法从传输映射到 token，就另报 chunk 间隔。零或单个可见 token 都没有相邻间隔，平均 TPOT 不定义。

对 `T_visible > 1` 的请求，用 `t_last` 表示末个 token 的可见时间：

```text
TPOT = (t_last - t_1) / (T_visible - 1)
```

它概括首 token 之后的平均输出节奏。逐 token 间隔也常称 inter-token latency；监控必须明确是否包含 streaming transport 与客户端 buffering。

### End-to-end latency

```text
E2E latency to last visible token = t_last - t_a
E2E = TTFT + (T_visible - 1) * TPOT
```

当三项都采用同一请求、同一可见时间边界，且 `T_visible > 1` 时，第二行是代数恒等式；它不保证每个间隔都等于平均 TPOT。只有一个可见 token 时，到末 token 的 E2E 就是 TTFT，不必为 TPOT 填零。若 E2E 测到完整响应关闭，还要计末 token 后的等待；若 TPOT 改测 engine 内部间隔，也不能套用这个等式。

假设到达时刻为0，四个token分别在120、140、160、420ms可见，则TTFT为120ms、平均TPOT为100ms，末token E2E确为420ms；实际间隔却是20、20、260ms。相同平均节奏可以藏住明显卡顿，因此还要检查间隔分布和尾部，而不只看一个TPOT均值。这是说明口径的假设小例，不是实测benchmark。

如果一次验证能一起交付多个 token，极短的间隔也会成批出现。此时按 token 混在一起做中位数，可能让每次等待后的多个近零间隔淹没卡顿。应分开报告请求的 TPOT 分位、逐 token 间隔与各自的期限命中。在[一个受限的投机解码对照](https://arxiv.org/html/2507.09019v1#S4)中，4 张 H100 上的 Llama-3 70B 处理 ShareGPT4（0.25 QPS），约四分之三的 token 间隔接近零；请求的中位 TPOT 改善，P99 TPOT 与受测 TTFT 却变差。四分之三不是请求比例；该文按 Decode 耗时除以输出 token 数定义 TPOT，图 3 未说明客户端观测点，不能当作本节用可见时间戳计算的值。部署时应另采客户端可见时间戳，按预先声明的各项阈值联合验收，不能让吞吐或中位数改善抵销长尾违约。草稿开销、输出长度和客户端缓冲改变时仍须重测。<!-- source-family:SF-2025-ARXIV-2507-09019 -->

还可以按消费者的节拍直接计量卡顿：声明首 token 等待预算和后续消费间隔，用客户端可见时间戳与每个消费槽位比较。提前可见的 token 可进入缓冲，吸收下一段较长的间隔；如果缓冲用尽，则先记下这次错过的槽位，再从实际到达时刻开始安排后续期限，避免把同一次停顿永久计入所有后续 token。[Metron v1 的流畅度量尺](https://arxiv.org/html/2407.07000v1#S4.SS1)是对指定消费节拍的代理，不是用户感受或调度公平性的证明；计量点、网络分块和消费节拍变了就要重测，仍需分别保留 TTFT、TPOT 与间隔尾部。<!-- source-family:SF-2024-ARXIV-2407-07000 -->

### Throughput 与 Goodput

固定观测窗口，request throughput 是窗口内完成的请求数除以窗口时长，单位为 req/s。Token throughput 的分子换成相应 token 数；须注明是处理的输入位置、生成的 token，还是交付的可见 token。单位都是 token/s，回答的却不是同一个问题：增加长 prompt 的占比，就可能改变每秒处理的输入数，而不增加每秒交付的请求数。

按请求计的窗口 goodput 再加一道筛选：只有完成且满足适用 SLO 的请求才进入分子。哪些请求适用 TTFT、TPOT 或其他期限要提前规定，不能把本来没有第二个可见 token 的请求记作「TPOT 为零」。

```text
request goodput = 窗口内完成且达标的请求数 / 窗口秒数
resource-normalized goodput = 同一达标数 / 窗口内分配的 GPU·秒
```

例如同是 80 个达标请求，10 秒完成是 8 req/s，20 秒完成则为 4 req/s。若前者全程占两张 GPU，后者占一张，两者每 GPU·秒都交付 4 个达标请求，服务速率却不同。窗口速率也不是「在指定达标率下能承受的最大到达率」；要回答容量问题，还需在相同资源和流量分布下改变到达率，检验各档负载的达标率。若吞吐上升来自让更多请求超时，忙碌程度并不能证明服务更好。

## 三层观察模型

Part V 后续章节按三层定位：

| 层次 | 关注对象 | 章节 |
| --- | --- | --- |
| Stage | Prefill、Decode、KV state | 43～45 |
| Mechanism | batching、paging、speculation、memory、PD、scheduling | 46～48、54～56 |
| Runtime / Control | TensorRT-LLM、vLLM、SGLang、Dynamo、KServe LLM | 49～53 |

Framework 会变化，这三层问题不会同时消失。一个新 Serving 项目首先应被问：它改变了哪个 stage、哪类状态、哪项资源约束或哪条 control loop？

推理预算本身也应进入 request contract。`reasoning_effort`、最大思考 token 或自适应计算开关不是普通展示参数：它们会改变 decode 路径、成本、deadline 与可比较的质量分布。Gateway 可以接收预算，admission 按租户与 SLO 判定是否允许，runtime 只执行已批准的上限；模型自报“还需要思考”最多是扩容提议，不能自行突破预算。固定预算在可预测延迟优先时仍是基线，自适应预算只有在额外计算的边际收益经过校准且可回退时才成立。<!-- semantic-body-binding:SF-2026-ARXIV-2608-16956 -->

第24章的 editable/block generation 还会改变 Stage contract：输出可能先处于 provisional state，再经 correction 或 verification commit。Part V 不重新定义生成概率，只负责让 mutable window、cache invalidation、rollback 和 user-visible streaming 在 runtime 中一致。图像、视频和 action workload 还要把 modality decoder 与不可逆 action deadline 纳入同一端到端时间边界。

## 为什么没有单一“推理性能”

推理系统至少同时面对长 prompt 的 TTFT、长输出的 TPOT、GPU token throughput、KV Cache capacity、P95/P99 tail latency、fairness、deadline 和成本。

优化其中一项可能伤害另一项。更大的 batch 可以提高 arithmetic intensity，却增加 queueing；保留更多 prefix cache 可以减少 Prefill，却占据 Decode 所需 KV capacity；激进 admission 可以提高短时 utilization，却可能让 tail latency 失控。

因此 benchmark 必须声明模型、precision、硬件、并行度、输入与生成长度分布、并发、到达过程和 SLO；用客户端输出数度量时标明可见口径。脱离 workload 的“快几倍”不能直接迁移为系统结论。

### 并行扩展必须先移出不可扩展的 Host Critical Path

增加 Tensor Parallel degree 在矩阵计算占主导时可以缩短单步执行；当 scheduler、输入输出搬运、sampling 与
post-processing 仍由一个串行 host path 承担，设备越多，Amdahl 串行项占比反而越高。此时问题不再是继续切分
matmul，而是把一次 iteration 拆成可重叠但仍有提交边界的阶段：scheduler 只发布本轮 work，异步 I/O 搬运
必要状态，device-side 或 sequence-parallel sampling 产生候选，request state owner 最后原子提交 token 与完成状态。

这种分解以更多 stream、buffer、event 与取消协议换取 overlap；任一异步阶段若读取旧 batch epoch、覆盖仍在使用的
buffer，或在 cancellation 后继续提交，都会把性能优化变成正确性错误。并行度选择因此必须绑定 model、batch、
sequence shape、sampling path 与硬件拓扑，以端到端 goodput 而不是 kernel speedup 验收。工作量很小、host overhead
不显著或 backend 缺少可靠异步状态机时，较低并行度和同步路径仍是更稳健的基线。exact-v1 的作者实验只支持其
系统与配置中的瓶颈迁移，不证明某个 TP degree 对其他 workload 普遍最优。

<!-- source-family:SF-ASYNC-INFERENCE-OVERHEADS -->

## Pipeline Fusion：减少 Handoff，也收紧 Failure Domain

多模态实时系统把同一个推理状态机扩展到连续输入与连续输出。传统 speech-to-speech 路径把
ASR、translation 和 TTS 分成独立 stages：每层容易替换、监控和回退，却累积等待与中间误差。
端到端 streaming model 可以边接收音频、边生成 acoustic/text tokens，用 lookahead 换取翻译质量，
从而减少完整 utterance barrier。

```text
modular cascade
  explicit boundaries + replaceability + broad fallback
  but repeated buffering / handoff / error propagation

end-to-end streaming
  shared state + lower coordination latency + voice continuity
  but tighter coupling / harder attribution / privacy and drift risk
```

这不是“fusion 一定优于 cascade”。长尾语言、独立合规过滤、离线高质量或局部替换优先时，
cascade 仍然合理；device deployment 还可能因 coverage、thermal 或 quality 保留 fallback。Lookahead
只是模型/runtime buffer，不能被当成完整端到端 latency；评估仍需加入 capture、network、queue、
playback、P95/P99 与错误恢复。2025 年 Google 的 S2ST 部署是该演进的受限案例，公开材料没有
完整硬件与 tail-SLO contract，因而正文只吸收 pipeline trade-off。

### 任务闭环会改变延迟与质量的取舍

<!-- semantic-body-binding:SF-2026-ARXIV-2606-28529:start -->
闭环任务不能只比较单步：完成时间还取决于所需轮数与每轮时间。有损加速让每轮更快，也可能因动作偏差增加修正轮数；动态环境会在计算期间变化，更快响应又可能减少观测陈旧，抵消部分动作精度损失。[受限分析与实验§3–4](https://arxiv.org/html/2606.28529v1)支持在其任务、模型和硬件中联合看这些量，不保证总有通用甜点。第26章承载完整控制机制，本章只把这种交互时间纳入推理边界。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-28529:end -->

## 恢复必须覆盖下一步会读取的状态

前面的请求状态机说明何时可以继续执行；恢复则要重新建立这个资格。除了模型身份，还要找齐下一步会读到的运行状态，并区分“已写出数据”“记录已提交”和“设备已可消费”，不能只靠一个可加载的文件或KV副本宣布恢复成功。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20537:start -->
### Graph-bound Execution State 需要独立的 Restore Contract

端侧 small-batch runtime 过去可以在进程启动时重建 graph、buffer 与 backend state；模型固定、启动不在关键路径时，这条路径最简单。物理 AI 的低延迟切换和故障恢复把启动成本带进 SLO 后，可以在经过声明的 graph boundary 捕获静态 buffer、执行位置与 backend metadata，形成可恢复的 execution-state capsule。Runtime 拥有 capsule schema、graph/artifact binding 与兼容性检查；scheduler 只能请求 restore，不能把旧 capsule 解释为当前图的有效状态。

把「从这里继续」落实到一次读取。设每 4 个位置结束一次递归状态更新，在第 6 个位置后暂停，恢复端只有第 4 个位置的递归状态和前 6 个位置的注意力缓存。下一层若按位置 6 去读递归状态，就会缺少第 5、6 个位置的贡献。反过来，若把这两个位置未经区分地追加到已有的六行缓存，历史又会重复。可以从共同边界恢复，按原来的分块规则重算尾段，再逐项核对每种状态实际覆盖到哪里。

因此混合模型的快照要覆盖下一步会读到的所有状态：除了全注意力的 K/V，还可能有递归累积量、卷积窗口、多 token 预测的尾部或种子，以及执行位置和有效区间。图能重放并不等于会话能恢复。[whole-state与KV-only对照](https://arxiv.org/html/2606.20537v1#S5)支持这一闭包要求；在chunked recurrent prefill中，snapshot边界还须与原chunk划分相容，未满chunk的余段重新计算，否则相同前缀也可能因分段及量化舍入得到不同续写。Token相同只证明所测greedy输出，不认证所有logits、随机流或未来输入等价。Restore是随状态bytes增长的copy，不是O(1)或decode加速；GPUpin、同weights/quant/kernel/bucket与已捕获shape构成低延迟前提，host/diskpromotion及重启后graph重建仍付费。静态闭包更适合少shape/低concurrency，自动paged/radix仍适合高吞吐；恢复边界不完整、身份变化或新shape不受支持时，保冷prefill/重建，物理环境另取最新observation，不由离线bytecopy或一次tokenexact批准真实动作与生产恢复安全。

这条路径用静态内存、图绑定和 backend 特化换更低恢复延迟，也新增 stale buffer、设备状态不完整和版本错配风险。恢复前必须验证 model/graph/kernel/device identity，失败时冷启动并重建状态；capsule 通过也不证明任务语义或物理动作安全。`arXiv:2606.20537v1` 只支持作者在其 on-device runtime、small-batch workload 与 graph contract 下的机制和实验，不能外推为任意 backend 的通用 checkpoint 格式。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20537:end -->

[Request内部的checkpoint](https://arxiv.org/html/2610.29183v1)还要按phase选择可恢复边界，而不只捕获一个通用execution capsule。Causal Prefill可按token chunk与layer group分块，累积以后仍需的KV，只保存继续执行所需的frontier hidden；更细块少重放却多写入，整层保存全序列hidden或整chunk完成才存各有合理区间。Bidirectional vision不能照搬patch chunk，decode则可批量保存新KV、已生成token和位置。Record payload写出不等提交：长度、checkpoint索引和checksum等元数据必须与durable commit边界匹配，恢复只能消费完整记录。先读能解锁计算的状态再重叠余下I/O，可以减少每个短执行窗的空等，但多写、SSD流量和normal-path能耗仍付费；有限Jetson/作者onboard部署不证明所有backend、随机续写或storage故障都精确恢复。身份、记录完整性或依赖不足时回最后完整checkpoint并重放，必要时冷启动，不把能续跑签成任务正确或通用durability。<!-- source-family:SF-2026-ARXIV-2610-29183 -->

### 会话状态可以并行重建，交付责任要等就绪才切换

短请求能接受重新连接或重新 Prefill 时，先停再恢复不必承担两份状态与并行执行，仍是简单基线；持续语音却要在重建期间按时交付音频帧。压缩若改写了旧 prefix，受影响的 KV 不能当成新上下文的计算结果。[一份公开的实时语音工程报告](https://openai.com/index/continuous-voice-interaction-with-gpt-live/)展示了另一种顺序：旧实例继续服务，在旁路压缩上下文、预热并为替代实例做 Prefill，两边短暂并行，等替代实例就绪后再切换。

这里并行的是状态准备，不是让两个实例同时获得交付权。Runtime 必须分开判断「候选已能消费正确的会话状态」和「可以接管后续交付」；仅模型加载完成或重建一份 KV 都不够。重叠执行要同时付旧实例、新 Prefill 与两份活跃状态的资源。没有足够余量或候选未就绪时，只要旧实例仍可服务就不提前切；否则采用明确的重连或重建路径。报告支持这一受限交接顺序，未披露具体同步、故障回退算法或容量边界，不据此承诺无中断或通用 SLO。<!-- source-family:SF-2026-OPENAI-GPT-LIVE-ENGINEERING -->

## 从机制演进到系统设计

请求生命周期最初以一次 prompt→response 为边界；会话、Agent 和交互式多模态 workload 出现后，request 之外还存在 idle、tool wait、state mutation 和下一 decision point。Runtime 可以利用空闲期把 session 推演到下一个 decision point，但结果只能作为 speculative state 保存，并绑定 base-state identity、模型与采样配置、confidence gate 和失效条件。下一次输入到达，是检查预推进结果的时刻，不是判定它必然失效的理由。

[一个会话预推进实例](https://arxiv.org/html/2606.29565v1#S2.SS2)把两道检查分开。若新数据或回滚改写了推演起点，旧分支就不能再用。若起点仍有效，但置信度不足，可以保留已提交的入口 KV，补算真实输入的增量后正常生成。若通过门槛，快路径直接用缓存分布取出一个 token，并没有重验整条路径，因而仍会错接。对运行时而言，检查所依据的版本与提交时的版本还必须一致：本书要求把最终核对和状态切换视作一次原子提交，不能让并发修改夹在两者之间。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-29565 -->

跨请求预推进把一部分 Prefill 和入口 Decode 移出 critical path，却会消耗闲时算力并引入 false accept、stale state、隐私保留和资源公平问题。它与 draft-model speculative decoding 不同：这里推测的是“下一次会话状态”，而不是同一请求中的 token；命中率、错误接纳率、能耗和取消成本必须一起进入 SLO。现有结果限专有 engine、单机量化 target 与 capability-gated fast path，较小 target 在受测配置下并未触发 gate，且大量收益来自测量常数上的闭式推导，不能外推为任意 session 的实测收益。置信度失准时停用快速接纳；基态改变时再丢弃依赖旧基态的推演；单次无状态请求、低重复会话或状态频繁变化时，按需执行仍是更简单且更容易隔离的分支。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-25838:start -->
后端路由器可以依据请求级 confidence 在快速和高质量路径之间选择，但 confidence 只拥有 route proposal 权。阈值需按 workload 校准，并记录 fallback 与 outcome；漂移、低置信或高风险请求回退 canonical backend，不能把 router 自评分当成正确性。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-25838:end -->

### Session-local Surrogate 必须携带切换与回退身份

所有 turns 都使用同一个大模型，在会话短、主题漂移大或质量边界严格时最稳健；长会话逐渐收敛到较窄的局部
响应分布后，继续为每轮支付完整 target-model 成本可能没有必要。一个条件分支利用早期 turns 估计 session-local
response manifold，以 target 产生的数据适配较小 surrogate，并在后续 turns 切换。request lifecycle 因而需要保存
base model、surrogate、soft prompt、适配数据、切换条件与 rollback policy，而不能只记录“当前模型名”。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11317:start -->
surrogate 只拥有低成本 response proposal，质量 gate 仍应比较 target/reference 并保留回退权。局部 manifold 估计错误、
主题漂移、长尾请求或适配延迟无法摊销时，应回到 target model；频繁切换还会引入 session consistency、缓存失效、
额外显存和 tail-latency 风险。现有证据只支持 exact-v1 披露的 dialogue distribution、target/surrogate 组合、适配
与 rollback 实验，不能外推为跨模型、跨部署或生产尾部的普遍收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11317:end -->

## 本章在知识树中的位置

```text
Part IV validated model artifact
-> model loading and identity
-> request state machine
-> Prefill
-> Decode + KV state
-> runtime mechanisms
-> serving engines
-> distributed orchestration
-> Part VI platform governance
```

第41章交付模型资产，本章把它接入在线 capability-delivery path。第43～45章会拆开 Stage 与状态；第46章以后再逐步回答如何调度、管理和扩展。这个 delivery path 只能执行已发布的 capability contract，不能通过更快的 runtime 修复训练数据、目标或 artifact conversion 的错误。

## 自检问题

1. 为什么 LLM inference 不能视为普通无状态 handler？
2. 请求进入 Decode 前必须满足哪些状态不变量？
3. TTFT 为什么不能只测 Prefill kernel？
4. 上例若因长度上限在 `y1` 就停止，少了哪一次模型执行？TTFT、TPOT 和等到流关闭的总时间各能从什么事件算出？
5. Request throughput 与 token throughput 为什么可能给出不同判断？
6. Goodput 相比 throughput 多加入了什么约束？
7. Cancellation 后为什么仍需要显式 RELEASED 状态？
8. Stage、mechanism 和 runtime 三层怎样帮助定位新框架？
9. nano-vLLM 的 `schedule -> run -> postprocess` 为什么是一个状态提交闭环？
10. 为什么“每轮只运行一种 phase”是实现 policy，而不是 Prefill/Decode 的定义？

## 小结

LLM Serving 的基本对象不是一次函数调用，而是携带 token progress、KV ownership、SLO 和生命周期的请求状态机。Prefill 决定上下文怎样进入模型，Decode 决定输出怎样逐步产生，runtime 则在两者之间持续管理 memory、batch 与 stream。

下一章从全局状态机进入第一段 GPU 主路径：Prefill 如何把 prompt 转换成初始 logits 和可供后续 Decode 使用的 KV state。

## Review notes

- `SF-2025-RAY-50054`：[2025-W06](../../papers/2025/weekly/2025-W06/README.md#ray-2420)与 [#50054](https://github.com/ray-project/ray/pull/50054)。确版仅核批前清理及批方法取消分支，不把接收未取消推出共享执行已经/必定停止，未复现。

- `SF-2026-OPENAI-GPT-LIVE-ENGINEERING` — Daily 2026-08-04 补 Aug03；[官方工程正文](https://openai.com/index/continuous-voice-interaction-with-gpt-live/) *Keeping the (stateful) conversation going*。仅采用旧实例持续服务、旁路重建新 prefix、运行重叠、ready 后切换；交付权、容量成本与回退为系统推论。未采用具体协议、同步、故障回退算法或可量化 SLO；未运行或复现部署。

- `SF-2026-ARXIV-2606-20537` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20537v1) §2–8/Alg1/T5–13必要，原2+3+3=8，既有binding内wholeclosure/chunkalignment补全。保fullKV/recurrent/conv/MTP/meta、GPUresidentfloor-v-host/restart重建、TTFT排MTP/cold-v-APC/组合估计/offlineRobot与全费；不授任意backend/并发或物理安全。唯一reader§166完整稿/本人trace/note PRE通过，root授本人binding内单段/trace/note窄位；已保存待实际自读/独立POST，不另重计新I。未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2610-29183` — Daily2026-10-23；[exact-v1](https://arxiv.org/html/2610.29183v1) §3–4/5.1/7/8必要，2+2+2=6。phasefrontier及durablefooter/依赖恢复，metadata为checkpoint索引非版本，有限edge/onboard不授任意RNG/storagefault精确恢复；未核实现或复现。独立reader必要Source/actualowner/精确PRE通过；root已保存单段，独立reader实际POST已通过。

本轮将第42章重构为 Part V 的唯一全局入口，冻结请求状态、指标边界和三层章节地图。自检答案回填增加传统后端与 LLM Serving 的负载契约对照，并修正七 Part 改版后的章节编号。具体 paging、speculation、framework feature 与 cluster policy 均留给后续章节。

2026-07-30 增补 nano-vLLM implementation case，用最小 engine loop 连接请求状态、
token progress、模型执行与 KV ownership。只吸收可跨 Runtime 复用的状态契约；
当前 Prefill-first、phase-exclusive batch 等行为明确保留为版本化实现事实。

Primary-source / official entry points：

- Orca, iteration-level scheduling and selective batching, OSDI 2022: https://www.usenix.org/conference/osdi22/presentation/yu
- DistServe, TTFT/TPOT and goodput-oriented disaggregation: https://arxiv.org/abs/2401.09670
- vLLM V1 architecture: https://docs.vllm.ai/en/stable/design/arch_overview/
- nano-vLLM repository and project scope: https://github.com/GeeeekExplorer/nano-vllm
- nano-vLLM engine loop: https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/llm_engine.py
- nano-vLLM scheduler: https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/scheduler.py
- nano-vLLM request state: https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/sequence.py
- Google Research, "Real-time speech-to-speech translation", 2025
  （pipeline-fusion bounded case）:
  https://research.google/blog/real-time-speech-to-speech-translation/

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-27906 — primary arXiv:2606.27906v1; exact-v1 URL=https://arxiv.org/html/2606.27906v1; Method=https://arxiv.org/html/2606.27906v1 — §7.2. Methodology and Outcomes on Phi-3.5-V; Evaluation=https://arxiv.org/html/2606.27906v1 — §2. Platform and Experimental Setup; 3.1. Phase-Level Results; 6.1. Three-Backend Benchmark; Non-proof=https://arxiv.org/html/2606.27906v1 — §8. Discussion; 10. Conclusion。
- SF-2026-ARXIV-2606-28529 — primary arXiv:2606.28529v1; exact-v1 URL=https://arxiv.org/html/2606.28529v1; Method=https://arxiv.org/html/2606.28529v1 — §Optimization Methods.; B.1 Optimization Method Settings; Evaluation=https://arxiv.org/html/2606.28529v1 — §4 Experiments; 4.1 Setup; Simulation Task Setup.; Non-proof=https://arxiv.org/html/2606.28529v1 — §5 Conclusion; 6 Limitations; A.3 Assumptions and Limitations。
- SF-2026-ARXIV-2606-28565 — primary arXiv:2606.28565v1; exact-v1 URL=https://arxiv.org/html/2606.28565v1; Method=https://arxiv.org/html/2606.28565v1 — §2.1. Modern LLMs and Inference Frameworks; 3.3. Gaps in Existing Approaches; 4. Tool Architecture and Methodologies; Evaluation=https://arxiv.org/html/2606.28565v1 — §5.2. Production Kernel Microbenchmarking; 6. Experimental Setup; 7. Results and Analysis; Non-proof=https://arxiv.org/html/2606.28565v1 — §8. Conclusions; Appendix B Limitations。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25838**：Primary `arXiv:2606.25838v1`；Method `https://arxiv.org/html/2606.25838v1 — §III Method; IV Confidence-Aware Routing`；Evaluation `https://arxiv.org/html/2606.25838v1 — §V Experiments; V-A Evaluation protocol; VI Deployment Patterns`；未证明边界 `https://arxiv.org/html/2606.25838v1 — §VII-C Limitations and future work`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

#### 2026-06-29 source-specific Review notes

Review note：`SF-2026-ARXIV-2606-29565`；Method `https://arxiv.org/html/2606.29565v1 — §2 Problem Formulation; speculative pre-positioning state machine`；Evaluation `https://arxiv.org/html/2606.29565v1 — §4 Experimental Setup; 5 Evaluation`；未证明边界 `https://arxiv.org/html/2606.29565v1 — §6 Discussion`。

<!-- june29-owner:INFER-REQUEST-LIFECYCLE:start -->
### 2026-06-29 来源范围补记

`SF-2026-ARXIV-2606-29565` 的既有审阅记录限 LayerScale 专有 engine、单 H100、70B-class 4-bit target 的 capability-gated fast path；8B BF16 不触发 gate，大量收益为测量常数上的闭式推导，并非任意会话与模型的实测收益。Method/Evaluation/Discussion 定位见上方 source-specific Review note。

<!-- june29-owner:INFER-REQUEST-LIFECYCLE:end -->

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-ASYNC-INFERENCE-OVERHEADS:start -->
- `SF-ASYNC-INFERENCE-OVERHEADS` — Daily `2026-06-02`；primary `arXiv:2606.01927v1`；Books review `books-review:SF-ASYNC-INFERENCE-OVERHEADS`。

  **已吸收的语义增量：** 补 scheduling/I/O overlap、sequence-parallel sampling 与 Amdahl optimal-TP 边界。
<!-- daily-books-trace:SF-ASYNC-INFERENCE-OVERHEADS:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20537:start -->
- `SF-2026-ARXIV-2606-20537` — Daily `2026-06-19`；primary `arXiv:2606.20537v1`；Books review `books-review:SF-2026-ARXIV-2606-20537`。

  **已吸收的语义增量：** Execution-State Capsule在graphboundary保存fullKV、recurrent/conv、MTP和有效位置metadata的wholeclosure，chunkedprefill还需boundaryalignment及余段重算；FlashRT持有schema/artifact兼容性。GPUresident同shape快恢复不覆盖hostpromotion、重启graph重建、任意backend或物理动作安全，失配保冷prefill/重建。旧Daily/primary字段保追溯，本日仅补全既有采用，不重计家族。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20537:end -->

- `SF-2026-ARXIV-2603-28554` — [Hydra exact-v1](https://arxiv.org/html/2603.28554v1) §3.4/§5.2–5.4及B跨实现反側；仅共享实例的attention/head/cache执行身份。保同路径一致非跨实现sampling等价、50cycle非并发隔离、全mode与KV费用；不采用DDP梯度同步自身导致参数漂移的causal保证。窗外v3 §3.4仅定点澄清tensor审计排除head/embedding冻结，不回填其r32或新budget，未核artifact/复现。

- `SF-2026-ARXIV-2610-13325` — [GraphTok exact-v1](https://arxiv.org/html/2610.13325v1) §2–4、§6.2–6.3/6.10/6.12；Daily 2026-10-13，2+2+2=6，具体 frontend 长期缺口深入。reference IDs、family frontend 和 capacity/occupancy 分责；单 H100、五配置、外部 NFC 与 request policies、短输入 CPU、Dynamo 模拟关闭 tokenizer-prefix cache 的限制保留。非writer必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核代码或复现实验。
