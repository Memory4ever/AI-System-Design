# Ch18 第二轮独立语义复核

日期：2026-11-17。Owner：`MODEL-DECODER-ONLY`。

## 范围与实读边界

本次仅修改 `books/part-02-model/18-decoder-only.md` 与本记录；不改相邻章节、共享 State、todo 或 plan，不 stage/commit/push。先完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只读取顶部 Books 独立复核授权，不继承前序通过结论。

本章原 1～526 行正文连续自然单元已全部实读，包含每个机制段、小结与交接，不以标题、长度或来源数量代替阅读；原 527～610 行 Review notes 与来源索引也已读取，仅用于保留与证据边界，不据其历史通过措辞作本次判断。读取 Ch17 的 causal/prefix-invariance 正文收尾、未解决问题与小结，以及 Ch19 开篇至 KV shape/物理容量边界；相邻章节只读不写。误从 Ch17 文件尾进入的历史 notes 未用作语义验收依据。

## 逐条推理核验

- 前置与主线：Ch17 的 layer/shape/因果不变量仍缺任务接口；本章用三种架构的信息流引出 causal factorization，再将目标 `x_t` 与输入位置 `t` 所预测的 `x_(t+1)` 对齐。`[B,T,d_model] → [B,T,V]`、shifted labels、loss mask、weight tying 与 token choice 是同一训练/生成链，不互相冒充。
- Teacher forcing 与生成：已知真实历史使训练各位置并行，不能推出未知输出并行。原文已经区分 loss mask 与可见性 mask；本轮补足模型自选历史带来的条件变化、选出 token 与消费 token 的相邻步区别，以及 EOS 完成与运行时截断的区别。
- 架构分支：encoder-only 的双向表示、encoder-decoder 的 source/target 分工并未被描成旧错误。joint-normalized source/target 读取不声称等于原双 softmax 函数；预训练与适配后比较不混监督 token、质量和完整成本。多语言模块、右侧条件副本、scalar/candidate readout 分别改变输入 producer、可见性和消费接口，不声称统一替代 decoder-only。
- 内部状态分工：concept/byte-patch 的慢时钟须因果对齐；多 token 联合采样和连续 chunk 需另定义输出分布与离散回灌；随机 latent 的 posterior/prior 不混同。KV producer 与预测容量、multi-stream 与显示编辑分别拥有状态身份和作用边界，普通单流基线保留。
- Latent 推理：离散计划/外部浅 decoder 仍可能产出可见文本；连续位移、block 修订、energy 修订、随机轨迹与 embedding 融合不混成一种更新。预置 workspace 与逐请求输入搜索也不等同 recurrent transition；显式可执行 trace、独立 outcome 验证及全部成本保持在正文。
- 必要性与循环：shortcut/probe/patching、表示压缩 gate、typed operator、额外工作状态与预测校正分开；循环监督、双路径保持、边界 norm、halting 状态、期望/实际/整批付费轮数、答案读出/保持/freeze 以及读取 support 各有独立失效条件，不把低熵或早读出当正确停止。
- 理论与交接：参数描述容量、activation 算术、recognizer 与生成终止不互相推论。本轮修正 greedy 鲁棒可达性与随机采样 support 的混淆；随后 operational-string simulation 改变协议而非推翻原条件。末尾将未来 K/V 与当前 logits 分流到 Ch19/20，与 Ch19 的历史前缀不变性接口闭合。

## 本轮修复与必要原源

1. 在普通生成循环处补回 `blue → 下一次前向 → EOS` 的垂直例子，明确模型消费了前一 token 才预测下一 token，teacher-forced loss 不是全序列生成正确证明。
2. 同处补 EOS/对话结束 token 与长度/context/执行预算截断；每步归一不保证有限时间终止，语义完成与硬预算是不同责任。
3. 原“固定模型输出可达性”把 greedy 的 decision-cell 上界写成所有采样的输出 support，并泛指抽样预算不能创造可达区域，属于实质越界。必要定点核对 [2605.22223v1 §3.2 与 Definition 4.1](https://arxiv.org/html/2605.22223v1#S3)：原对象为 greedy argmax，有限精度还要求 `ε/2` 邻域落同一 cell。修后保留原 bounded-embedding/packing 条件上界、copying/cramming 验证路线和未知常数边界，同时明确 full-softmax 的非零概率、greedy 稳定控制和实际可靠成功不是同一对象；不采用原文泛化的“任何 inference strategy 不可能”表述。

这里只核必要定义以修纠错，不重审全部旧论文、版本或研究日期，不运行 Research，也未复现论文实现或 benchmark。

## 保全证据与限制

本轮基线是 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/18-decoder-only.md`，接手时与现稿逐字节同 SHA `181308ce45206c0fc7a85ab9532ce371a3994f59b4407c37b1d1d218d7321388`。持久归档为 `tasks/.books-refine-checkpoints/baseline-before-independent-20261117.tar.gz`，本记录不重写归档。

与此基线的差异仅为普通生成段新增两段、可达性首段纠正与追加采样边界段；其余原文不变。程序检查：19 个原代码块全部保留，46 个 HTML 标记顺序和内容不变，原 URL 无缺失，`## Review notes` 之后字节等价。旧有效机制、局部反例、成本和 fallback 全部保留；这些机械证据辅助本次实际实读，不替代语义判断。

第一轮完整原稿已失；本轮基线只能证明本次窄修未丢其余内容，不能反向证明第一轮全书无损，也不据 index 宣称首轮完整保全。

## 写后验收

实际读回新增生成段及前后 logits/串行生成/统一任务接口接缝，实际读回修后可达性三段及前面的输出/终止对象、后面的外部 simulation 接缝；再核完整本次 baseline diff。

限定检查通过：本章 7 个本地 Markdown 链接目标均存在，fenced blocks 成对，原代码/markers/URL/notes 保全检查通过，`git diff --check -- books/part-02-model/18-decoder-only.md tasks/.books-refine-checkpoints/review-ch18.md` 无错误。文档机制审阅不授 GPU/runtime/服务性能结论；未变更代码，无新增可执行实验承诺。

本章当前 SHA256：`427076e615e6c65043e5f10e06e2c3601e33e395fe081d66dc3ab0f4c0a39255`。

结论：本章全部正文的第二轮独立语义复核及本次必要窄修已完成；不代表其它章或全书整体已通过。当前无未读正文停点。
