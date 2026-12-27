# 第18章 Decoder Only 架构

**Knowledge Tree:** Part II 模型：一个 Token 如何变成答案
**Stable Knowledge Node ID:** `MODEL-DECODER-ONLY`
**Legacy Chapter:** Ch18
**Status:** 本版定稿

**Roadmap Intent:** 为什么主流 LLM 采用自回归 Decoder Only。

## 本章要回答的问题

[第17章](./17-transformer-layer.md)已经构造出可堆叠 Transformer Layer，并说明在采用 causal 信息流时应满足 prefix invariance；但 shape 稳定、因果信息流正确，还没有定义模型应该预测什么。为什么通用生成模型通常只保留 causal decoder stack？Encoder-only、encoder-decoder 与 decoder-only 分别规定了怎样的信息流和任务接口？

本章的核心判断是：**标准 Decoder-only 语言模型用同一栈、同一套因果读取规则统一训练和生成时的下一 token 预测。** 只要任务能表达为“给定前缀，继续生成序列”，就可以共享这个接口。代价是双向理解与输入输出分工不再由独立模块显式提供。输出逐步串行则来自自回归依赖，带独立 encoder 的自回归 decoder 也有这项依赖。

本章使用 `B` 表示 batch size，`T` 表示 sequence length，`V` 表示 vocabulary size，`d_model` 表示 hidden dimension，`L` 表示 layer 数。

## Transformer Layer 还缺什么

一个 Layer 只定义：输入 `[B,T,d_model]`，经过 Attention、MLP、Residual 和 Norm，输出相同 shape。它没有规定：

- token 可以读取左侧、右侧还是另一段序列。
- 哪些 positions 需要预测。
- 输入与输出是否使用不同模块。
- 最终 hidden state 怎样映射到 vocabulary。

模型架构通过 Attention mask、模块组织和训练目标回答这些问题。

## 三种主要组织方式

先看同一句话的两种用法。给定 `The sky is [MASK] today`，补空时 `today` 已经在手里；给定 `The sky is`，续写时连后面有没有 `today` 都不知道。决定能看哪里的是**预测这一项时已经知道什么**，不是训练文件里存了什么。

### Encoder-only

Encoder-only 通常允许每个 token 双向读取整段输入：

```text
token_i <-> all input tokens
```

它适合分类、表示学习、序列标注和 masked-token prediction。例如用占位符替去 `blue` 后，从空位读出预测，可以利用右侧的 `today`。这是有意提供的条件。把同一结果当成只给左半句时的预测就错了：本来要等生成才知道的词已经参与计算，不能直接用这一遍双向前向做严格自回归生成。

### Encoder-decoder

Encoder 先双向处理输入，Decoder 通过 cross-attention 读取 encoder states，并用 causal self-attention 生成输出：

```text
source -> encoder states
target prefix -> decoder self-attention + cross-attention -> next token
```

它把“完整理解已知输入”与“按前缀生成未知输出”分给两条路径，翻译与摘要因此不必把 source 和 target 当成同一种位置处理。这是有明确任务分工时合理的基线；下面先完成 decoder-only 的统一接口，再比较这些接口可以怎样重新组合。

### Decoder-only

Decoder-only 把指令、上下文、示例和答案放进同一 token sequence，只使用 causal self-attention：

```text
all previous tokens -> predict next token
```

任务边界由文本格式、special tokens、mask 和 loss positions 表达，而不是由独立 encoder/decoder 模块固定。

例如翻译已给定的整句 `The sky is blue today` 时，独立 encoder 的 `The` 位置能读到 `today`；把原句和译文依次拼进标准因果栈，`The` 位置不能，但开始预测译文时已经能读到全部原句。两者都能以完整原句为条件，差别在原句**内部**能否先双向交换信息。也可以只让已知原句内双向可见、禁止它读译文，译文仍逐词生成。这就是 [Prefix LM 的折中](https://arxiv.org/pdf/1910.10683#page=17)：只有整个已知区固定后，才能要求追加译文不改动原句状态，不能在原句还未读完时就冻结最前面的表示。

## Causal language modeling

给定 token sequence：

```text
x_1, x_2, ..., x_T
```

Decoder-only 模型分解联合概率：

```text
p(x_1,...,x_T) = product_(t=1)^T p(x_t | x_<t)
```

这个公式把目标 token 记作 `x_t`，条件是它左侧的 `x_<t`。映射到模型张量时，输入位置 `t` 已经包含前缀 `x_<=t`，该位置的 logits 参数化的是：

```text
p(x_(t+1) | x_<=t)
```

也就是说，概率分解与 shifted targets 是同一件事的两种索引视角。Causal mask 在 Attention 路径上声明位置 `t` 只能读取 `<=t` 的输入，label 再向左错开一位，由此建立 next-token learning 的局部信息边界。

但 mask 只是 Attention 路径的声明，不是整个 Decoder block 已经满足因果性的证明。跨位置 normalization、并行 scan、fused kernel 或错误的状态复用仍可能把未来信息带回当前位置。因此，第 17 章把完整实现的因果性提升为可观测的 **prefix invariance**：同一前缀单独运行与作为更长序列前缀运行时，前缀位置的输出必须在数值容差内一致。这里先定义架构 contract，完整行为审计由该不变量闭合。

这种因果接口选定了模型看到上下文的顺序，却不意味着概率链式法则偏好该顺序。对**同一个联合分布**，只更换条件分解的顺序，完整序列的概率不变；在预测 token 数相同的口径下，困惑度也不变。若按不同顺序重新训练模型，拟合出的联合分布却可能不同。[受限 GPT‑2 对照](https://arxiv.org/html/2505.08739v1#S3.SS1)在同一语料和窗口下比较正序、反序与固定置换，确实观察到差异。这要求比较时保留 tokenizer、序列边界和计入损失的 token，不把重新拟合的经验差异当作链式法则失效，或把单一语料结果当作普遍最优顺序。
<!-- source-family:SF-2025-ARXIV-2505-08739 -->

堆叠 `L` 层后，记最终送入词表投影的表示为 `H_L`（若有 final norm，已计入该表示）：

```text
H_L shape = [B,T,d_model]
```

对每个位置用同一个矩阵做 vocabulary projection：

```text
logits = H_L W_vocab

W_vocab [d_model,V]
logits  [B,T,V]
```

每个位置都有一组 `V` 维 logits，对应下一 token 候选的未归一化分数。

## Shifted targets 小例子

文本 token 化后假设为：

```text
[BOS, The, sky, is, blue, EOS]
```

训练时输入和 label 错开一位：

```text
input : [BOS, The, sky, is, blue]
label : [The, sky, is, blue, EOS]
```

这里 `BOS` 是给定的起点，不要求模型预测它；从零开始数输入行。若 `B=1`、`T=5`：

```text
input_ids [1,5]
hidden    [1,5,d_model]
logits    [1,5,V]
labels    [1,5]
```

位置 0 根据 `BOS` 预测 `The`，位置 3 根据 `[BOS,The,sky,is]` 预测 `blue`。训练可以一次并行计算所有 positions，因为正确历史 tokens 已经由数据提供；causal mask 阻断未来位置的 Attention edge，而完整实现是否仍存在其他跨位置泄漏，需要用第 17 章的 prefix invariance 行为审计确认。

## Loss mask 与“所有 token 都训练”

Shift 确定了每个位置的正确答案，接下来还要决定哪些答案参与优化。Pretraining 常对大量有效 positions 计算 next-token loss。Instruction tuning 可能只对 assistant response positions 计算 loss，而把 system/user tokens 作为条件。

这仍然可以使用同一 decoder-only stack：

```text
loss = sum_t mask_t * CrossEntropy(logits_t, label_t)
```

`mask_t` 决定哪些位置贡献 loss，不改变 causal Attention 本身。具体数据格式和训练阶段属于 Part IV，本章只建立模型接口。

例如把一个极简对话写成 `[BOS, user, assistant, answer, EOS]`，输入为前四个 token，shifted labels 为 `[user, assistant, answer, EOS]`。若只训练回答，四个 logits 位置的 loss mask 可以是 `[0,0,1,1]`：`assistant` 位置开始预测 `answer`，`answer` 位置预测 `EOS`。这里的 mask 对齐预测目标，不是机械地对齐输入角色；前两项不直接计 loss，也不意味着 user 条件被删去或其计算路径被切断。

把最后一项也关掉，变成 `[0,0,1,0]`，只剩第 2 行预测 `answer`。若仍允许双向读取，第 2 行的 Query 可以直接读第 3 行 `answer` 的 Value。关掉第 3 行损失只是不再考它会不会预测 `EOS`，并没拿走答案。反过来，即使三角 mask 完好，若不移位、让第 3 行预测自己，答案已经在本行的输入和残差里。**先对齐读出行与目标，再查这一行能读到什么，最后决定是否给它计分。** 这三项不能互相补救。

## Teacher forcing 与生成串行性的差异

训练时每个位置读取真实历史 token，这常称为 teacher forcing。回到五行输入：第 4 行的 `blue` 来自数据，不用等第 3 行选出它。每层先有上一层的五行表示，就能并行计算本层各行；因果约束限制每一行读取哪些列，不要求等本层上一行算完。层和层之间的依赖仍在。

可以在推理模式下做一次对账。固定权重、位置编号和可见范围，关闭 dropout，先整段输入五个 token，再逐个喂入**同一串** token，每步保留正确的历史状态或重算已有前缀。喂到 `is` 时的整行词表分数应与整段第 3 行在数值容差内相符；把右边的 `blue` 换成 `gray`，第 3 行仍应不变，变的是用来给它打分的标签。喂到 `blue` 才对照第 4 行。若逐步运行自行选了 `gray`，后一行已在回答另一个条件下的问题，不能再拿差异判定实现有错。

这说明的是训练输入为何能并行给出，不是模型一次前向就能生成所有未知 token。要看清两者的差别，还需把 hidden state 到词表评分、再到实际 token 的接口补全。

## Output projection 与 weight tying

前面的 `[B,T,V]` logits 来自 hidden state 的词表投影；输入端则使用[第12章](./12-embedding.md)的 input embedding matrix：

```text
E [V,d_model]
```

若使用 weight tying：

```text
W_vocab = E^T [d_model,V]
```

于是读入 `blue` 时查出的那一行向量，也是给候选 `blue` 打分时与当前位置表示做点积的向量。这样少存一张 `V × d_model` 权重表，却没有省去对候选打分的计算；同一行也同时受到输入与输出两条路径的训练影响。是否共享取决于 checkpoint，不能把它当作 decoder-only 必然条件。

## 从 logits 到 token 还差一步

Decoder stack 经词表投影得到的不是文字，也不是唯一 token，而是 `[B,T,V]` logits。生成时通常只使用每个 sequence 最后一个有效 position 的 logits；若把较短输入在右侧补齐到同一长度，就要按各自有效长度取行，不能一律取张量的末行：

```text
next_logits shape = [B,V]
```

[第20章](./20-sampling.md)会解释 greedy、temperature、top-k 和 top-p 怎样从这组 logits 选出实际 token。选出的 id 可以经 tokenizer decoder 转回 bytes/text；若还要继续生成，它本身就是下一次前向的输入，不需要绕道显示文本再编码。

## 从训练前向到逐步生成

推理时未来 token 不存在。模型先生成 `x_(t+1)`，把它追加到 prefix，才能生成下一步：

```text
prefix
-> forward
-> logits for next token
-> choose token
-> append token
-> repeat
```

所以 Transformer 训练 token 维度并行，不代表自回归 generation 也并行。同一请求的输出依赖链是 Decoder-only 推理延迟的根源。

沿用前面的例子，消费 `[BOS,The,sky,is]` 后，最后位置的 logits 才用于选择 `blue`；选出 `blue` 不等于模型已经处理了它。若继续生成，下一次前向消费追加的 `blue`，再预测 `EOS`。生成历史来自模型自己的选择，不再始终是真实训练历史，早期错误因此可能改变后续条件；teacher-forced loss 较低不能单独保证整段生成正确。

循环还必须有终止合同：选中声明的 `EOS` 或对话结束 token 时，结束该段生成；达到生成长度、上下文或执行预算上限时，则是运行时截断，不等于模型已经表达完毕。结束 token 的身份由 tokenizer、chat template 和 checkpoint 共同确定，不是任意可见字符串。每一步词表概率归一也不保证最终一定选到结束 token，因此学习何时结束与限制执行预算是两项不同责任；具体选择策略仍由第20章展开。

## 为什么 Decoder-only 适合通用 LLM

把这条训练与生成链放回任务选择，就能看见单一 stack 的收益。第一，目标统一。网页、代码、对话和文档都可以转成 token stream，使用同一个 next-token objective。

第二，模块统一。只有一种主要 Transformer stack，不需要为每种任务设计独立 head 或 encoder-decoder 接口。

第三，运行时任务定义灵活。Instruction、few-shot examples、retrieved context 和 tool results 都可以作为 prefix，模型继续条件生成。

第四，Scaling 路径简单。数据和模型扩大时，训练 pipeline 可以围绕同一自监督目标组织。

这些优势解释了 decoder-only 成为通用生成模型的重要路线，不证明它在分类、双向表示、翻译或所有资源约束下始终优于其他架构。

## 统一接口带来的代价

Decoder-only 将所有内容放进同一 sequence，带来几个 trade-off：

- 输出逐 token 串行，latency 随生成长度累积。
- 长输入和输出共同占用 context 与 KV Cache。
- 输入、指令、工具结果和答案需要通过模板与 special tokens 区分。
- 双向理解要在 causal 条件下形成，而不是显式看到右侧。
- 开放生成的 Evaluation 比固定分类 head 更复杂。

系统因此需要 Tokenizer contract、chat template、KV Cache、Sampling 和停止条件共同完成一次生成。

普通生成的机制已闭合，可以从这里跳到[生成循环的两条接口](#回到生成循环状态复用与选择-token-分别交给谁)：下一次 forward 要读哪些历史状态，这一次已有 logits 要怎样变成可提交 token。若要判断该不该换接口，下面先改输入和读出，再改内部状态，最后看隐藏中间推理的代价。每次只追一个问题：原先由某个 token 传给下一步的信息，现在由谁在什么时候提供？

## 输入条件与输出读出：统一接口并不排除专门分工

到这里，普通 decoder-only 已能从训练样本走到逐 token 生成。再考察替代接口时，就可以区分三件事：是否让已知输入双向交互、怎样隔离额外条件，以及最终消费者是否真的需要开放词表输出。它们改变的是不同边界，不能只按模型名称或一个终点分数排列优劣。

### Encoder-decoder 的输入输出分工仍有设计空间

这种结构显式区分输入与输出，适合翻译、摘要等 sequence-to-sequence 任务。标准实现分别运行 decoder self-attention 与 cross-attention，承担 encoder/decoder stack 和额外接口的参数与执行成本；但信息流分工不要求每种 Attention 永远由独立参数实现。一个替代分支共享 encoder 输入、decoder 输入与输出 embedding，并让 decoder Query 同时读取 encoder states 和 causal target prefix：两段状态共同投影为 K/V，在同一个 softmax 中归一化，由 mask 管理 source 与 target 的可见性。它不是两个独立 softmax 输出相加，合并模块也不意味着保留原函数。

只看归一化这一步。假设有两个 source 位置、一个 target 位置可见，三个分数相同。合并后每个位置分到 `1/3`，source 共占 `2/3`；再多一个同分的 target，source 就只占 `1/2`。若单独对 source 做 cross-attention，它的两个位置仍各分到这一次读取的 `1/2`。即使不改打分参数，合并也让两段争用同一份权重；这笔小账不等于把标准串联的两个子层简化为相加。

[T5Gemma 2 的局部架构消融](https://arxiv.org/html/2512.14856v1#S2)展示了这种参数冗余与质量之间的取舍，同时保留一个反例：只在每六层中的 global 层保留 cross-attention，平均质量下降更大。这是在 Gemma 2 2B 初始化、400B tokens 和 PrefixLM+KD 配置下得到的局部对照，不是最终 Gemma 3 配方的全任务无损证明，也未给出端到端加速或节能的受控证据。Encoder-decoder 因而仍有设计空间，但不能据此宣称它普遍取代 decoder-only；跨架构比较还需要分开数据、训练预算和后训练配方。<!-- source-family:SF-2025-GOOGLE-T5GEMMA-2 -->

比较架构前还要数清楚监督。沿用前面五行输入，若把 `[BOS,The,sky,is]` 当作给定原文，只监督 `blue, EOS`，就只有两项损失；把整句当成连续文本训练则有五项。即使数据一次都没换，比较的也可能已经是“预测后缀”和“预测全句”两种任务。要分辨双向读取本身的作用，先固定原文与目标长度、loss 位置和有效监督 token，控制训练与适配预算；若目标、归一化或后训练也变了，就只能比较整套方案。预训练困惑度还应与适配前后能力、实际推理费用分开报告。

[RedLLM的受限缩放对照](https://arxiv.org/html/2510.26622v1#S5)显示，较弱的预训练零样本表现可在指令微调后变成有竞争力的质量—推理取舍，但部分尺度/任务仍反退，给decoder-only开放输入双向Attention后也可更强。这支持保留encoder-decoder分支，不识别其唯一优势来源或证明更大模型必胜；长context的Attention观察亦不是通用外推机制。全部预训练、微调/选点、不同source/target和实际完整生成费用均须结算，两TPU/batch1的局部throughput不代服务尾延迟。任务、数据或净预算不合时，保原causal模型、较简单的输入mask适配或专用sequence-to-sequence路径，不由相近PPL、低推理FLOPs或单个平均分批准全域替代。<!-- source-family:SF-2025-ARXIV-2510-26622 -->

### 外部语言模块改变组合接口，而非消除中央生成

输入与输出职责还可以分配给已预训练的外部模块，而不重新训练中央语言模型：多语encoder先把源文本变成状态，经学习到的映射交给冻结的语言模型；中央模型仍逐token生成英语序列，再把相应hidden经另一映射作为多语decoder的cross-attention K/V，由目标语言标记控制最终输出。这改变的是语言输入、中央计算与目标语言表达的组合接口，不是省去英语中间生成，也不证明冻结参数使知识能力必然不变。不同tokenizer产生的序列未必逐位置对应；同一中央输出再经encoder得到的表示可提供兼容监督，但相似度与放松匹配不认证语义等价、顺序或全部内容保真。<!-- source-family:SF-2026-ARXIV-2603-17512 -->

这一组合要同时验输入理解、中央结果和最终目标语言表达，不能用平均翻译分数把三者合成一个“语言无关知识core”证书。[有限XBridge对照](https://arxiv.org/html/2603.17512v1#S4)中，一些语言方向及decoder输出仍退步，额外decoder也比只运行原语言模型更慢。两侧映射与cross-attention训练、机器翻译数据、额外encoder/英语生成/目标decoder及接口回归都付费；部署应共同绑定三个checkpoint、两侧tokenizer、映射和取层位置，再分别检查内容保持、语言遵守与端到端预算。语言覆盖、接口或质量不适配时，保留原native生成、显式translate-test或重新适配，而不把外部表达流畅当成中央结论正确。

### 已知右侧条件需要独立的可见性边界

如果输入本来已知一部分右侧内容，严格的左侧前缀就不是全部任务条件。回到补空题，假设除了填入 `blue`，还要接着预测 `today` 后的词。训练输入含 `… is blue today …`，已知的是 `today`，不是 `blue`。若只给 `is` 多开一条读取 `today` 的边，看起来没有读答案；但第一层的 `today` 为了预测后文，可以读前面的 `blue`，第二层的 `is` 再读这个 `today`，就把答案绕回了预测它的位置。即使不计预测 `today` 的损失，这条路也存在。

[受限的任意条件分支](https://arxiv.org/html/2606.14943v1#S3)让同一个词有两份状态。放在前面的条件副本保留原位置编码，只在已知条件之间双向读取；主序列按从左到右的顺序读取自己的因果前缀和副本，只对未知目标计 loss。现在 `is` 读的是干净的副本，原来的 `today` 仍可用已经填入的 `blue` 预测后文。检验时固定条件集合、原位置和可见图，只换待填词：`is` 的预测应不变，原 `today` 的预测则允许变。

一次 teacher-forced 前向能评价多项条件概率，不等于一次就生成全部未知 token，也不证明不同条件查询都精确来自原模型的同一联合分布。副本会占位置，构造条件、适配模型和顺序生成都有成本，还要权衡可支持的条件分布与原有续写质量。若无权使用这些条件、不能保证跨层隔离或质量不达标，保留普通因果续写、已验证的中间填空（FIM）或 encoder–decoder。权重形状相同不足以保证这些接口可以互换。

<!-- source-family:SF-2026-ARXIV-2606-14943 -->

### 非文字目标与有限候选需要自己的读出合同

输入可见性正确，仍不表示词表投影适合每一种输出。如果消费者只要数值或已列举候选，专门的读出可以避免把答案先写成任意字符串；代价是目标单位、候选覆盖和训练接口都要重新定义。

例如真实分数是 `[1,2]`，预测 `[11,12]` 一项也没排反，均方根误差却是 10。若要求的是先选区间再选具体值，真实值 12 所在的区间在第一步被淘汰后，第二步即使在另一区间里选得再准也无济于事。前一种失败要检查数值尺度，后一种要检查每一级筛选后真答案是否仍在候选中。

Decoder的hidden state也可以服务于非文字输出，但必须更换并训练目标读出，而不是让词表概率自动成为数值预测。一个受限回归分支冻结LLM token表示，以一个可学习latent query反复cross-attend这些状态，再输出scalar；训练split上的target normalization和Huber loss属于这份任务head，不能在测试人口重估尺度。与参数匹配MLP的有限对照支持该读出选择，ranking reward还可能改善相关排序而不改善RMSE，WMT和STS也有收益差异，故不能说backbone天然拥有通用精确数值知识。冻结前向、head训练/优化与多次候选ranking都计费；任务、尺度或完整预算失配时，保留简单linear/MLP readout、普通numeric-text输出与独立回归验收，不由一个任务head替代标准next-token生成接口。 [必要机制与反侧](https://arxiv.org/html/2604.01206v1)。<!-- source-family:SF-2026-ARXIV-2604-01206 -->

若消费者的输出空间已经有限，还可绕开词表生成，直接为候选内容评分：让候选和决策位置经过原主干 contextualization，再复用预训练 attention 的 Q/K 作为匹配读出，不必另添随机初始化的 head。这仍需任务适配，不是原 checkpoint 天然会决策。[受限空间任务对照](https://arxiv.org/html/2610.22276v1)中，各种读出没有全任务赢家；数值区间和图像区域还需按声明的单位、codebook、溢出和原图坐标逐级细化，早层选错会排除真答案。训练把所有 stage 的 teacher-forced loss 放进一次 causal forward，不使部署时依赖自身选择的 stage 并行；crop 重编码、多点树展开、候选 context 与适配均计费。范围不完整、开放回答或质量回归时，原 AR、显式任务 head 与可靠 parser 仍合理，少 answer tokens 不认证通用空间能力或行动安全。<!-- source-family:SF-2026-ARXIV-2610-22276 -->

### 把主生成时钟移到句子表示

逐 token 生成保有细粒度的词面监督，也能直接发出部分结果。如果主要负担来自很长的文本，而任务允许改写、不要求逐字恢复，可以把主干的生成单位从词元换成整句。[LCM 的受限实现](https://arxiv.org/html/2412.08821v1#S2.SS3)先用固定的句子编码器把已知文本变成向量；主干按句子自回归，下一步接收先前的句子向量，再由独立的文本解码器生成表面文本。与只增加概念辅助目标不同，这里句子向量是下一步真正使用的历史；主干的预测目标不再是逐 token 的表面词序。连续向量可用回归或扩散生成，后者还要支付每句多步求值。

主干步数减少，压力移到句子切分、向量保真及文本解码。原文在向量扰动下测得词面 BLEU 比语义相似度代理下降更快，部分链接、标识符和数值尤其脆弱；同源数据下的小型 token AR 在所测故事生成上仍可更好。应同时结算编码、主干和解码，核对首段可交付时刻及精确内容保持，不把理论 FLOPs 等同线上净时延。需要逐字引文、代码或成熟流式接口时，保留 token AR；还可采用下一节的辅助时钟，不把主输出也搬进句子表示。<!-- source-family:SF-2024-ARXIV-2412-08821 -->

## 保留 Next-token 接口，内部状态可以怎样分工

上面的分支改变输入与输出边界；现在回到仍保留 next-token 接口的内部实现。问题不是这条基线是否过时，而是在特定压力下，哪些职责可以拆开：内部预测是否只能逐 token 定义，所有预测层是否都必须生产历史 KV，以及生成与显示是否必须共用一条时钟。下面按这些职责组织分支，不构成先后替代关系。

### 内部预测粒度可以不同于输出粒度

普通 Decoder-only 让表示、监督与生成都沿同一个 token 时钟推进。它的优势不只是结构简单：每个位置都有与最终输出
同构的密集监督，KV Cache、vocabulary projection 与流式 runtime 也共享明确的 token identity。只要单 token 粒度足以
形成需要的抽象，或实现成熟度、可审计性与稳定 latency 更重要，这仍是正确基线。

新的压力在于，跨多个 token 的表示在标准 next-token prediction 中只是间接产生，目标本身没有要求模型预测下一段
内部状态。一个可共存的层次化分支保留 token-level NTP 和最终 token 输出，同时把中间状态按固定 span 聚合，再在较慢的
concept 时钟上预测下一个 learned latent target：

```text
token states
→ span pooling + product-quantized concept vocabulary
→ autoregressive next-concept prediction
→ shift by one complete span and repeat to token resolution
→ token decoder → next token
```

以跨度为 2 的教学例来看，[概念注入公式](https://arxiv.org/pdf/2609.10715v1#page=6)按从 1 开始的输入位置编号。读完 `x₁,x₂` 才有第一段的汇总，才能据此预测第二段的概念。它从位置 2 开始使用，辅助预测 `x₃` 和 `x₄`；不能提前给位置 1 预测 `x₂`，因为第一段汇总已经读过 `x₂`。也不能把由真实 `x₃,x₄` 算出的第二段概念直接交给位置 2；那是训练靶子，不是当时可用的预测。跨模块的残差旁路也必须守住同一边界。

关键不在把若干 token 改名为“概念”，而在明确两条时钟间的状态与因果 owner。checkpoint 必须共同版本化 span size、
codebook 与 segment layout、concept module、cross-module residual route 和多目标权重；runtime 还要区分 observed token、
由已完成 span 形成的 concept、predicted concept 与允许注入的 token position。预测状态只有在向后移动一个完整 span 后
才能反馈 decoder，否则生成它所用的历史就可能包含当前要预测的 token。训练时，codebook fitting、concept
prediction 与 NTP 也应分别声明 stop-gradient：谁更新 token encoder、谁只更新 codeword、谁保证最终 token 接口，不能
由一个含糊的“联合 loss”代替。

这条路径获得显式多 token 预测目标和较短的 concept sequence，却增加独立 autoregressive state，并需要防范 codebook
漂移或坍塌、固定边界错配、concept prediction error accumulation，以及跨模块状态物化、memory traffic 和小 kernel 开销。训练使用真实
concept history、推理递归使用预测 concept 时，还会出现第二层 teacher-forcing mismatch；causal shift 只能防止信息泄漏，
不能消除这种 drift。若只需要多个未来 token 的辅助监督，MTP 是不引入 learned codebook 的较小分支；若 concept-aware
kernel、长上下文验证或状态审计尚不成熟，应回退普通 NTP，而不是把双粒度结构当成 Decoder-only 的必然替代。

现有 exact-v1 作者证据在 OLMo-3/Dolma、约 8.94B 参数和 5.73T token 训练中证明这类联合路径可以规模化训练；
参数/计算对齐与渐进消融支持其训练-loss 增量不只是简单增加 Vanilla FLOPs。证据仍不证明 codeword 对应人类可解释概念，
也不证明其普遍优于 NTP/MTP：主训练没有 long-context 结果或独立重复 run，Stage 2 的下游增益明显缩小且部分任务回退，
analytical FLOPs 又没有计入状态物化、memory traffic 与 launch overhead。因此这里吸收的是**内部预测粒度可以与外部生成
粒度分离，但必须显式维护跨粒度 causality 与 state identity**，不是作者的通用性能排序。训练目标和 optimizer 的实现继续
交给第 28 章。<!-- source-family:SF-2026-ARXIV-2609-10715 -->

另一种固定粒度分工把长历史的读取集中在全局解码器。[Block Transformer 首版 §§2–3](https://arxiv.org/html/2406.02657v1#S2)将已完成的 subword 块聚合为单个表示，沿块序列因果地更新全局上下文，再把这个上下文投影为下一块局部解码器的条件前缀。局部解码器仍按 token 自回归，并只为当前块维护细粒度 KV。Prompt 的历史块由全局解码器预填并持有粗粒度 KV，局部层只消费给本块的前缀条件。切分边界、投影与上层容量一起决定首 token 和块边界附近的误差。原实验把同参数量对照与相近质量、较大参数量的吞吐前沿分开，后者还依赖可容纳的 batch。选型时用实际块宽、参数分工、负载与逐 token 质量一起验收，跨块细节或首 token 延迟达不到要求时沿用完整历史的 token 解码。 <!-- source-family:SF-2024-ARXIV-2406-02657 -->

较慢的内部时钟还可以由可变byte边界生产，而不固定每段token数：外部仍读写UTF8 bytes，局部encoder将一段bytes形成patch，global主干沿patch推进，局部decoder再逐byte输出并决定下一边界。[Bolmo的受限分支](https://arxiv.org/html/2512.15586v1)用原subword资产蒸馏边界/hidden后，再切换实际boundary producer并解冻global，因而边界监督与迁移是两份训练义务。离散boundary bit不等泄漏未来连续hidden，理想支集上的分布映射也不授有限训练无损。应绑定byte/subword初始化、边界/patch、局部与global状态及两阶段目标，分别验因果、质量与完整runtime；某些代码指标、单byte速度和prefill仍弱于原AR。原checkpoint、teacher/边界辅助、双stage训练、local/global执行与独立回归全费；边界、质量或总预算不合时保普通subword AR、可信固定patch与原decoder，不由更高压缩比批准普遍净速和免费继承后训练。 <!-- source-family:SF-2025-ARXIV-2512-15586 -->

分开粗、细两种时间尺度后，还可以分开**预训练时是否运行细粒度解码器**。例如 [HAED v1](https://arxiv.org/html/2306.01070v1#S3)先让粗尺度模型区分正确的下一段表示与同批负例，这一阶段不走高频生成器；真正学原粒度输出时，再把细解码器接回联合训练。以批内样本归一的粗任务不是原始 token 序列的精确似然，粗阶段也没有获得完整的细粒度生成接口。原文在 ImageNet-32 和 WikiText-103 比较训练墙钟，分阶段使用不同半份数据，不能把效果归成同数据的解码器消融，更不能推部署净速。是否采用还应分开验粗阶段节省、补回细粒度的费用、最终质量与跨段细节；若表示不可逆或第二阶段省不下成本，端到端 token 训练仍合理。<!-- source-family:SF-2023-ARXIV-2306-01070 -->

### 块级输出还要定义联合分布与离散反馈

Concept 或 patch 先改变内部时钟，块级生成则进一步改变一次提交多少个外部 token。多个位置分别预测得准，不等于它们组合后的序列分布正确；因此还需要定义相关性怎样产生，以及下一轮实际消费什么状态。

设给定前缀后，只允许 `AA` 和 `BB` 两种续写，各占一半。两个位置都准确报出 `A/B` 各半，若各自独立抽样，`AB` 和 `BA` 却合计占了一半。逐词生成时，抽到第一个 `A` 后第二个必选 `A`；若要同时出两位，也可让两位共用一次硬币结果。这说明相关性可以由前一步的选择传递，也可以由共享随机量传递。只增加两个预测头，并没有规定哪个机制会产生这种相关性。

多步训练目标也可以不改变外部生成步长。用多个独立 head 从同一个隐状态监督未来各位置，能加密训练信号，却不让较远位置显式依赖较近位置。[DeepSeek-V3 首发报告 §2.2](https://github.com/deepseek-ai/DeepSeek-V3/blob/4c2fdb8f55e049553b9f4f1a3241f86d739c8cf8/DeepSeek_V3.pdf#page=10)改用相连的辅助模块：主干在位置 `i` 先预测 `i+1`；第一层辅助模块才把 `i+1` 的真实 token embedding 与主干隐状态结合，监督 `i+2`，再向更远处接续。真实 token 在这个训练分支是预测下一位置的条件，不回流为主干已预测位置的输入。每层的投影、计算及交叉熵都要付费；常规推理可丢弃这些模块，若保留作草稿则还需目标模型验证。作者消融支持该训练设置中的局部差额，未证明并行提交无损、所有基座都受益或辅助头可替代标准 next-token 路径。<!-- source-family:SF-2024-DEEPSEEK-V3-RELEASE -->

多个未来位置也可以共享随机输入来形成联合样本，而不只是各自预测一个边缘分布：先给k个独立uniform变量，再让因果noise-conditioned网络用前缀噪声共同决定一块k个token，避免显式枚举词表的k次方组合。[受限语言模型分支](https://arxiv.org/html/2606.10820v1#S3)先蒸馏单token映射，再由旧k模型两次rollout教2k；递归inverse-CDF只证明理想映射存在，不保证学到的单pass保持原AR分布。它用固定输出stride换更规整的batch，却把分布误差交给训练：k较大仍损质量，noise-conditioned低NLL或外部Gen-PPL较低都不等更好文本。Noise KV只属本轮，下一轮须重新处理已生成真实tokens，不能把临时noise当永久历史；多轮teacher/全模型训练、实际dense mask、重处理与完整服务回归都付费。证据仍是约百M模型与固定短completion，不签任意大模型/EOS/连续batching SLO；需要原分布保证时保留exact speculative verification，准备或质量不合时回到普通AR/MTP，不以固定k输出自动批准无损采样。<!-- source-family:SF-2026-ARXIV-2606-10820 -->

一次输出多个token，也可以先在连续空间中建模这一块，而不让主干直接回灌同一连续向量：以独立chunk的autoencoder提供训练目标，主干hidden与随机noise交给一次前向的生成head，冻结decoder将其解成K个离散token；下一步再把这些token的embedding压成一个主干输入位置。[受限连续AR分支](https://arxiv.org/html/2510.27688v1#S3.SS3)用基于独立样本距离的energy score训练head，不需要逐步沿energy梯度求解输出。连续输出、离散反馈与主干步数于是是三份接口；latent重构率高不证明全部chunk可逆、生成无损或能直接用向量替换下一轮输入，Table 5小模型有限对照中纯连续回灌的四个逐n Brier分项均更低，这里不借其聚合分作一般质量排序。

减少主干位置也把压力移给 codec 的可生成性、采样与评价：只追重构的 latent 可能脆弱，正则过强又损信息；K 增大后的质量仍须独立验收，两组主干步数相同也未必看到同样多的原始 token。

这个分支还有一个会改变选型的评价陷阱。按[该稿 BrierLM 的式 (14)–(15)](https://arxiv.org/html/2510.27688v1#S4.SS2)，对同一目标抽两次，每命中一次加 1，两次相同再减 1。设模型总给同一个错误答案，且长度为 1 至 4 的连续词片段都错，四项分数便全是 `0+0−1=−1`；若次次都对，四项全是 `1+1−1=1`。两种情况的四项乘积都是 1，开四次方再乘 100，同得 100 分。这是本书按原式构造的反例，不否定其生成机制，但不能用这个聚合分认证质量等价或新的性能前沿。

训练自编码器和所有预测头、解码、重压输入、生成额外候选再做拒绝采样都有成本，有限批量的温度近似还会改变分布。主干少走几步或减少 FLOPs，不能直接推出 K 倍墙钟加速。质量量尺、块边界或总预算不合时，保留普通 token AR、较小块，或在需要保持原分布时采用精确验证。
<!-- source-family:SF-2025-ARXIV-2510-27688 -->

### 随机内部条件不等于新的推理轨迹

随机性也可以进入逐token decoder的内部，而不只用于最后抽样或一次提出多个未来token：在中间层为每个位置引入随机latent，将其映射后加入后半部读取的K/V，外部仍按普通因果顺序生成token。[一个受限的变分条件分支](https://arxiv.org/html/2510.17558v1#S3)让训练和prompt Prefill使用额外非因果encoder，为已知整段文本推断latent；继续生成时不再运行该encoder，而从预定prior采样。例如训练时看完 `is blue` 才推断出的状态，可以帮模型重建 `blue`；上线只收到 `is`，就不能用尚未生成的词来推断这份状态。因而要分开测后验条件下的重建与先验采样下的续写，新增随机状态也不自动对应可解释计划或正确推理。

为避免encoder把待预测文本直接藏进latent，可用重建目标与posterior/prior的KL代价共同约束，并以free-bits阈值决定何时开始处罚；阈值不是每条样本信息量的硬上界。容量太低可忽略latent，太高又可能出现训练cross-entropy更好、prior生成和下游表现反而崩坏。共享部分decoder减少了专属encoder计算，却不免额外block、离散采样/梯度近似、Prefill和完整训练费用；知识与多选任务仍有反退，较少新增参数不证明净服务加速或可替换CoT。Posterior/prior失配、质量或预算不合时，保留普通decoder与显式推理，不把不可见随机状态当作faithfulness或新能力的证书。

<!-- source-family:SF-2025-ARXIV-2510-17558 -->

### 历史状态生产与最终预测可以分开

前述分支改变了预测粒度或随机条件，另一条路径仍保持逐 token 的因果输出，却将**历史 KV 的生产者**与**读取这些 KV 的预测容量**分开。普通深层 Decoder 的新增层也要重算全部 prompt token 的 KV；若目标是扩充模型能力而不同比例增加 Prefill，可以让较小的前段网络产出可复用 KV，再让新增的 token-local 后段只读前段 KV、负责更强的最终预测。新增后段不能写入未来位置要消费的 KV，否则“只运行前段处理长 prompt”的等价性就失效。

以 `[BOS, The, sky, is]` 为例，若只要首个新词，前段仍要处理全部四行；后段可以跳过前三行，但必须处理 `is` 才有选择 `blue` 的 logits。若还要给整句每个位置评分，或者后段的 `is` 还得读后段的 `sky`，这个省法就不成立。[原架构的边界预测](https://arxiv.org/html/2609.27294v1#S2)因此要与批量建立历史区分。

训练时两段仍可联合更新，并非冻结旧 KV 数值；结构不变量是后段不改变 KV 的**生成路径**。它用更便宜的 bulk Prefill 换训练拓扑和推理引擎复杂度，也仍须为每个输出 token 支付完整后段计算。输入短、输出长、KV 共享实现困难或直接堆层更易维护时，标准 Decoder 继续成立。KITE/SST 的作者证据主要是训练损失、任务分数与按 Prefill/Decode 权重构造的推理成本 proxy，不是任意生产 workload 的端到端延迟证明。<!-- source-family:SF-2026-ARXIV-2609-27294 -->

### Multi-stream 把单一 Token Clock 降为接口选择

上述内部预测与 KV 生产的分工仍可保留单一外部序列；当压力来自多路输入输出的等待时，才需要重新审视流之间的同步。单流 Decoder-only 让 thought、input 与 output 共用一个因果时钟，训练、KV 与流式协议最简单；并行工具输入、内部推理和可见输出会让单流阻塞暴露出来。multi-stream 分支为不同 stream 保持各自位置与可见性规则，再由显式 synchronization/merge point 交换状态；模型拥有 token proposal，runtime 持有 stream lifecycle、权限与外部 effect commit。

例如工具结果还未到达时，模型可以先生成一句不依赖结果的问候；但“已查到余额”依赖返回值，不能在合流前把它当成已知条件。训练时若只按各流内部顺序遮挡，却允许输出流提前读到稍后才返回的工具结果，单流内的因果性仍全对，部署时却少了一项训练条件。

并行流可以减少等待并隔离可见输出，却引入跨流因果一致性、KV/layout、训练数据格式和 monitor blind spot；错误同步可能泄漏 private thought 或产生乱序 effect。普通聊天、工具少或审计优先时，单流协议仍是可靠基线。`arXiv:2605.12460v1` 的 §2–§7 与附录只验证作者的多流训练和实验，不证明 production scheduler 一定获益，也不替代 Agent 权限控制。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12460 -->

### 生成时钟与显示顺序可以分开

多流改变的是同时推进哪些序列；另一种分工只保留一条因果生成流，却把最终文本的布局交给编辑协议。它仍不能倒回已经发生的外部行为。例如先写 `The sky is blue`，随后把 `blue` 改为 `gray`。屏幕上仍是四个词，生成历史却多了编辑指令和新词；如果中间已经生成过一句依赖 `blue` 的话，隐藏旧词不会重算那句话。

因果生成顺序也不必等于最终display顺序：模型可逐步产生marker与cursor来打开/结束编辑，把新token插入、替换或删除已生成文本；inverse-edit扰动训练让它学习位置与修复，而非只学习下一个可见字。此时generation clock仍因果，parser维护display位置与可见性；删除仅从后续attention和最终输出隐藏旧span，不物理释放历史KV。K/V 可以原样存储，在计算 Attention 时按本次编辑位置对 Query 和 Key 施加旋转，缓存精确限定在这套Chain-of-Edits语义，不等重排文本后普通decoder重新前向。这个分支增加pointer/marker训练、segment/packing和仍保留的历史状态；[AutoIndexer v1](https://arxiv.org/html/2610.12545v1)的单corruption诊断中插入常不触发，exact repair远低于teacher-forced定位率，能力保持也只限matched-LoRA对照。质量、cursor或预算不稳定时，原追加式AR及外部显式编辑仍合理；显示修订不撤销已发送内容或外部effect。<!-- source-family:SF-2026-ARXIV-2610-12545 -->

## 从显式 CoT 到 Latent Reasoning：减少 Token 不等于消除状态

前面的分支重新安排了目标、KV 生产者或外部流，但没有要求取消中间可见 token。若瓶颈恰恰来自把每一步推理都写出来，才会进入另一个表示选择。显式 Chain-of-Thought 把中间步骤写成 token，优点是训练目标、停止条件、缓存和人工审计都复用语言模型接口；代价是每一步都要经过 vocabulary projection、采样和下一轮 Decode。将中间推理压缩成连续 latent state，可以少生成可见 token，却没有消除递归依赖：系统仍需决定 state representation、更新次数、termination、checkpoint identity 与失败恢复。

下面按中间状态的可见程度排列这些选择；箭头表示解释顺序，不表示技术谱系，也不表示每种方法都必须经过前一阶段：

```text
explicit token trace
→ compressed visible trace
→ recurrent hidden state
→ learned latent transition with teacher guidance
```

### 压缩主模型的展开，仍可保留可见文本

压缩可见轨迹还可以采用离散的计划前缀，而不取消其后的文本推理：先用学习到的 codec 将下一段计划压成有限 slots 的码本 ID，把这些 ID 映射为扩展词表中的特殊 token，再交替生成计划前缀与显式 CoT。这样减少的是计划表达，不是全部 reasoning token；码本、slot 数、特殊 token 映射与模型 checkpoint 必须作为同一接口发布，不能把旧模型里的 ID 直接换成新 codec 的意义。教师计划生成、codec 训练与模型适配都要计入预算，量化瓶颈或错误计划还会把偏差传给后续文本；码本可解码不证明实际推理忠实，少量计划 token 也不保证总 token 更少。需要独立 outcome verifier，并在任务、codec 或模型变化后重新校准；高风险审计、压缩失效或计划不可验证时，完整文本计划与显式推理仍是合理回退。<!-- source-family:SF-2026-ARXIV-2512-24014 -->

另一条分支不把连续状态一直留在主模型内部，而让主模型先产生少量 seed hidden states，经投影接口交给浅层自回归 decoder 展开为可见文本，再把这段文本接回主模型上下文继续生成。它压缩的是主模型需要承担的中间展开，不是取消文本、递归依赖或全部生成计算；main model、seed/projector、外部 decoder、触发位置及回填后的 KV/context identity 应作为同一发布接口验证。教师步骤与接口训练、decoder 调用和文本回填后的重新 Prefill 都要付费，按生成长度估出的主模型调用数不能当作实际 latency。固定 token 块还可能切断语义步骤，困难任务的质量反侧也说明可解码不等于忠实或正确推理；需以独立 outcome 验证决定是否采用，接口变化、粒度失配或恢复失败时回到完整显式 CoT。<!-- source-family:SF-2026-ARXIV-2602-04246 -->

### 连续状态的更新、修订与回灌

图中后两个选择把成本从 token IO 移到 latent transition，并牺牲逐步可读性。训练期用完整 CoT、视觉编码或其他 teacher signal 约束 latent state，只能证明该 state 在指定任务与模型上可学习，不能证明它保留了原推理的全部语义或因果结构。推理期若只用代表 token 判断结束，还会新增 premature stop、state drift 与无法局部纠错的 failure mode。

比较两种看起来都“少写两步”的做法。若第二个位置的输入就是第一个位置刚算出的顶层表示，必须等它返回才能继续；若两处输入都是事先给好的占位符，它们可以像前面的五行训练输入一样逐层并行。后者在同一层不能使用前一个位置刚算出的顶层结果。两者都占两个位置，走过的串行计算却不同。

最直接的回灌方式是不再把顶层隐藏向量先投成词表分布：[Coconut](https://arxiv.org/html/2412.06769v1#S3)在连续区间直接把当前位置的顶层状态作为下一位置的输入 embedding。训练从文字解题轨迹出发，逐阶段把开头若干推理步换成连续位置，只对保留文字与答案计预测损失，不要求逐字重构被删掉的解释；有 `n` 个连续位置的样本仍需依次取得它们，再算尾部 loss，缓存不能消除这 `n+1` 次前向的顺序依赖。部署实验按与训练一致的固定步数回到文字读出。小模型在某些逻辑题上可胜显式 CoT，也有任务反退，强制从中间状态读出的候选不证明它原生执行了某种搜索。应把连续前向和最终读出一起计费，要求解释、可独立检查或该工作点质量不足时，保显式 CoT 或外部验证，不由文字变少批准净加速和推理忠实。<!-- source-family:SF-2024-ARXIV-2412-06769 -->

连续更新也可显式锚在input embedding空间：冻结词嵌入，让小head从hidden预测相邻CoT嵌入的位移；先在原trace上提出替换，再用第二次前向消费连续状态，只对answer做token监督、对位移做训练。推理执行固定K次位移后回文字，因此K、head与冻结embedding共同定义接口。[受限GLR对照](https://arxiv.org/html/2606.02248v1#S4)把K加文字都计为步骤，在小预算有优势，大K会漂移，大预算下显式CoT又常更准；成功样本长度也不是全输入成本。两pass、teacher与全部latent前向均付费，异解码器的step数不证明墙钟加速或推理忠实；预算或质量失配时，缩短K、恢复显式CoT及独立outcome验证，不由可见文字变短签发净效率。<!-- source-family:SF-2026-ARXIV-2606-02248 -->

连续推理也可以先修一块状态，再追加下一块，而不每步只回灌一个向量：把显式步骤编码为有限latent slots，在当前block内双向去噪/反复改写，跨block只读已经提交的前缀，最终答案另走AR读出。[LaDiR的受限分支](https://arxiv.org/html/2510.04573v1#S3)因此允许局部修订，不允许任意回改旧block；可解码的中间句子也不证明它们因果决定最终答案。先用teacher-forced latent训练、再让答案监督穿过可微采样轨迹，是两阶段监督而非自动成为RL；训练已知块数与部署learned stop仍须分别验收。多样性引导改变同batch候选的耦合与law，原距离系数并非全域排斥、零带宽及solver接口未闭，不能照为稳定recipe；P@100有真解也不表示部署已有selector。Codec/双模型训练、solver反传、全部block/候选、答案与可选解释解码和独立验证均付费，math与Countdown的不同协议不拼成同工作点。Stop、修订质量或全预算不合时，保较短固定block、显式CoT与可信solver/verifier，不由少可见token或高重构率批准无损语义、faithfulness和通用最优。<!-- source-family:SF-2025-ARXIV-2510-04573 -->

连续状态的修订也可以放在冻结模型之外：先把辅助模型的hidden投到目标模型可消费的latent空间，再训练小energy网络，以有限次梯度更新修这块状态，最后仍由冻结目标模型展开显式推理和答案。[EBM-CoT的受限分支](https://arxiv.org/html/2511.07124v1#S3)改变的是投影/状态修订接口，不是主模型已经学会完整latent推理，也不由低energy认证正确答案。修订态由同一能量函数产生，再被它当作训练比较对象，不能自证独立质量。

还有两处需要分开检查。按该稿式 (5) 旁的定义，负样本能量应高于正样本。取间隔为 1，负、正能量分别为 3、1，印出的损失却是 `max(0,3−1+1)=3`；两者交换反而得 0。再看采样，若目标密度还含一个随状态变化的先验，只沿能量梯度更新就少了先验的作用。因此这里保留“先修订、再读出”的分工，不采用其完整训练配方或精确后验保证。

有限步长、噪声与停止会改变输出law，无噪重复更一致亦可能稳定答错。应共同保存辅助/目标checkpoint、投影坐标、energy与实际梯度/噪声、latent预算及最终读出，并分别验状态分数、完整答案和多链选择。接口训练、目标模型反传、全部修订步/候选链与显式生成都付费；原表有任务反退且部分汇总口径未闭，少量latent不签通用净速或faithfulness。坐标、更新目标或独立outcome失配时，保未修订状态、较短已验更新、显式CoT与外部verifier，不以energy下降替最终答案和审计签字。

<!-- source-family:SF-2025-ARXIV-2511-07124 -->

连续推理也可以不固定走同一条 latent 链，而让每一步从条件密度采样，并另行预测是否停止；训练时再用答案质量与长度惩罚定义希望保留的轨迹分布。[一个受限的流平衡分支](https://arxiv.org/html/2606.16222v1#S3)利用完整 latent prefix 的唯一前驱，在多个子轨迹上拟合平衡残差，并配合答案监督与渐弱的 rationale prior；这不同于只最大化一条路径的回报。

为什么训练时还要在中途解码答案？按该稿的平衡条件，走到某前缀的流量乘以在此停止的概率，应等于在此作答的奖励。例如停止概率为 `1/4`、立即作答奖励为 `1/2`，所需流量便是 2。给定整段前缀，去掉最后一个向量得到唯一的上一步，因而可以把起点流量乘上沿途各步的继续概率和转移密度，与终点流量核对。拟合这样的局部关系不保证有限训练后得到了精确后验、保留所有正确模式或忠实还原推理。

训练中的标准答案不能成为部署输入，微分 entropy 也不能直接证明语义多样性或存在通用最优阈值。若为中间 prefix 提前解码答案来估 flow，其评分、全部 rollout、prior 与子轨迹计算都付费；多条短链还须累计全部链的工作，不能只报单链长度。停止器、采样坐标、任务或净质量失配时，保留固定预算 latent、显式 CoT 和独立 outcome 验证，不由更短不可见轨迹批准更低总时延或可靠答案。

<!-- source-family:SF-2026-ARXIV-2606-16222 -->

连续状态直接回灌还多了一项输入接口合同：上一轮 decoder hidden state 与下一轮 input embedding 未必属于兼容的表示坐标。一个分支把 context-carried hidden 与当前词表分布的 top-p embedding 加权融合，再输入下一 latent transition；untied 输入/输出空间还可增加适配投影。它没有恢复逐步可见推理，也不能由 tied 与 untied 模型之间的差异唯一归因接口 mismatch，fusion、adapter、触发与停止规则必须和 checkpoint 一起验收。<!-- source-family:SF-2026-ARXIV-2602-10229 -->

[受限算术对照](https://arxiv.org/html/2602.10229v1)中，去掉 fusion 的8B配置弱于不用 latent，说明 latent 更新不是无条件改善；少量 PCA/attention probe 也不证明推理忠实或因果 collapse。课程、teacher 与接口训练增加成本，可见 tokens 变少不等同总 FLOPs 或完整生成延迟减少。回灌失配、latent 漂移或质量下降时，应恢复显式 token/CoT 或已验证的 embedding 接口，而不是仅增加不可观察的 transition 次数。

### 预置工作区与逐请求搜索改变的是输入状态

不显式输出中间 token，也不必然意味着上一轮 hidden 被循环回灌。预置工作位置与直接搜索输入 embedding 是另外两种计算组织；应先核对计算发生在哪条路径，再比较所谓 latent 步数。

仍以两个占位为例：在问题后附上 `M₁,M₂`，从 `M₂` 预测答案。训练时，教师给出一行文字解释，作为 `M₁` 的预测目标。即便不把这行文字的损失计入总分，也得检查 `M₂` 能不能直接读到它。

假设解释里写着中间数 17，`M₂` 要据此选答案。若它可以直接抄到 17，训练损失再低也无法区分两种解释：`M₁` 的隐藏状态真的传了信息，还是模型只是读到了现成的文字？部署时撤掉文字，后一条路就断了。

一种做法是把写给监督者看的文字和交给下一步的状态分开。在问题后预放固定的特殊标记块，第一阶段从各块读出推理步骤，但用分块因果掩码让后续记忆块能读前面的记忆，不能读训练给出的步骤文字。第二阶段改让各块预测同一最终答案。部署时固定块数和最终读出点，一次前向算出这段工作区，再自回归生成答案。

[RiM的受限机制](https://arxiv.org/html/2605.30343v1#S3)改变了中间计算的输入/监督接口，不证明人类式记忆、无限推理深度或latent faithfulness；一次Prefill仍支付额外位置的attention、KV和全部层计算。任一block答对的oracle覆盖不等固定最终block已实现，16次选点split也不是16次独立训练。全部trace制备、两阶段适配/优化器重置、mask实现、选点和answer生成均计费，单请求实测接近direct-answer不授并发SLO；任务、mask、预算或独立outcome不合时，保显式CoT、已验recurrent latent或直接回答，不因不可见步骤更少取消审计。<!-- source-family:SF-2026-ARXIV-2605-30343 -->

<a id="pause-tokens-fixed-workspace"></a>
预置位置也可以不带显式中间步骤标签。[Pause Tokens v1 §3.1–3.2、§5.2](https://arxiv.org/html/2310.02226v1#S3.SS1)在从预训练引入占位的分支中让占位参与前向，但当下一词的目标是占位符时不计该项损失；下游微调与推理把固定数量的占位附在输入末尾，从最后一个占位读首个答案 token 的分布，微调只监督答案。是否从预训练就引入是对照条件，不能把固定工作位置读成测试时动态算力预算，也不需要模型自行生成占位。部署须把适配 checkpoint、占位 token ID、数量和首答读出位置一起版本化，并计入适配训练及线上额外的 Prefill、KV 与首答延迟。原受测适配分支直接去掉占位可明显退步；预算或质量不合时，回到单独验证过的普通 checkpoint 和普通首答路径，不把同一适配 checkpoint 静默改成零占位。<!-- source-family:SF-2023-ARXIV-2310-02226 -->

冻结主模型也不意味着中间输入状态必须固定：可以在问题后放一块latent embedding，把它作为每个请求自己的搜索变量，反复扰动候选、以冻结模型的输出分数评价，再将选中的状态交给最终文本decoder。[这条受限输入状态优化分支](https://arxiv.org/html/2510.04182v1#S3)不同于学习通用latent transition，也不是对答案token policy更新模型权重；候选状态、评分位置/函数、搜索分布及最终readout须分开验收。Top-k负log概率的均值只是这些概率几何均值的变换，不能不看符号和k就叫“更高确定性”，更不认证正确答案；在causal模型中，若评分仍读附加latent之前的prompt位置，还根本不能感知该latent，故位置索引必须实际闭合后才可复用优化recipe。用上例检查就很直接：只改变 `M₁,M₂` 的输入向量，比较问题末行和 `M₂` 行的词表分数。前者按因果性应不变，后者才有机会反映新候选；若只按前者选优，搜索次数再多也无法区分候选。

单 probe 随机更新、最佳分数选态与最后一步也不是同一提交规则，短步的一阶方向分析不保证有限步或有噪搜索改善结果。每题所有prompt/latent前向、词表读出、状态历史、调参选择与最终生成均计费，少可见token不表示较低总时延；原有限任务亦有质量反退。评分资格、位置、预算或独立outcome不合时，保未调latent、普通显式CoT与外部verifier，不由自评分更大、状态不可见或权重冻结批准正确性、推理忠实或通用省费。<!-- source-family:SF-2025-ARXIV-2510-04182 -->

因此显式 CoT 在高风险审计、工具副作用和需要逐步验证时仍然合理；latent reasoning 更适合中间步骤冗长、可由独立 outcome verifier 检查且 token latency 占主导的受控任务。二者是不同 observability / efficiency contract，而不是后一种对前一种的线性替代。

### 保留可执行的显式轨迹也是一种选择

显式轨迹还可以选择有限的操作语义粒度，而不必记录任意自由文本：由解释器模板产生局部状态转移，并对稀有stack/control模式作专项采样，让模型学习可检查的局部规则。外部runtime在call/return时清理非活跃帧，可使在线输入更接近活跃工作空间而非累计全部轨迹；帧身份、局部输入和清理规则必须明确，模型不拥有随意删除执行状态的权限。

有限token-level正确率不能替代自治full-run成功，语言的计算完备性也不证明有限精度、有限窗口模型对任意程序可靠。受限MicroPy/PENCIL证据依赖外部scaffold、有限primitive及合成程序，模板和采样都增加数据/runtime成本；语义超范围、帧管理不可信或需要完整审计时，保留确定性解释器、完整显式trace与独立执行验证，不将scaffold称为新decoder架构。 [原文必要机制与限制](https://arxiv.org/html/2604.25166v1)。
<!-- source-family:SF-2026-ARXIV-2604-25166 -->

### 少生成 Token 之前，先验证 Latent Steps 是否必要

在选择 latent 路径前，还要检查它是否真的承担中间计算。将多个 token embedding 按概率混合，首先表示的是词表不确定性；标点或无关词的混合不等于同时搜索多条语义推理路径。可在固定模型和任务下移除 latent steps、用离散 token 替换指定 soft step，并与行为和实体级 readout 对照：如果不经过这些步骤仍能正确回答，增加了内部状态也未证明模型依赖它完成推理。Readout 只能观察其可读方向，不能单凭 entropy 或线性投影宣称内部没有其他算法。

这一必要性检查也有条件边界。[受控研究](https://arxiv.org/html/2604.06374v1)中，fine-tuned GPT-2 的 ProsQA 表现从六个 latent steps 的 99.0% 到移除 steps 的 96.6%，提示许多答案可由 shortcut 得到；浅层从零训练模型却明显依赖 latent steps，更深模型的这种优势又缩小。后者采用不同的逐 hop 监督，不能将差异全部因果归于 pretraining，也不能据此否定所有 recurrent 或 RL-trained latent reasoning。因而 latent state 的采用需要任务结果、必要性干预和实际成本共同支持；仅输出少、soft-token entropy 高或可投影出正确实体都不足以替代这些证据。<!-- source-family:SF-2026-ARXIV-2604-06374 -->

即使 latent steps 不能直接移除，也还需核对中间状态是否沿预期 rollout 传播。共享 teacher/student 的 answer-boundary 监督可能只学到局部 bridge，再由最终输入直接完成 readout；答案正确不说明每一步都承担对应计算。冻结的 state readout 与 clean/corrupted activation patch 应共同定位路径，并保留仅正确样本、读出函数和任务条件；probe 不可读不等于不存在其他编码。<!-- source-family:SF-2026-ARXIV-2602-00449 -->

压缩路径是否可行也取决于任务状态转移。受控模算术中，复合模的非双射映射可以收缩历史状态差异，允许 late-state 瓶颈；非零乘子下的素数模双射没有同样的收缩条件。例如两段历史分别留下状态 1 和 4，下一步同乘 2。模 6 时两者都变成 2，若后续只读新状态，就不必再区分这两段历史；模 5 时分别得到 2 与 3。即使模 6，换成乘 5 也会得到不同结果，所以关键是具体更新能否合并状态，而不只是模数的名字。有压缩可能不等于训练必然采用该路径，这个解释也不是自然语言推理定律。更换监督边界或任务后需重做路径干预，额外 probe 与 patching 都增加验证成本；无法验证时，保留显式 trace 与独立执行，不以 latent slots 数作为 faithfulness 保证。

### 压缩置信度决定表示，不决定结果提交

固定使用完整显式轨迹或固定使用 latent state，是这一设计空间的两个端点。中间分支可以先预测下一段 reasoning span 的冗余度与压缩置信度，只把高置信、低信息增量的 span 编码为 latent representation，同时让 precision-critical span 继续走显式 CoT。这里的 gate 决定的是**下一段采用哪种 reasoning representation**，不是在生成后由 target verifier 接受或回滚 proposal；因此它属于 Decoder-only 的表示与状态演进，而不是 speculative decoding 的 commit protocol。

这种选择性表示减少了部分可见 token，却新增 gate calibration、显式/latent 双路径训练和 latent error propagation。置信度失准或 distribution shift 会把本应显式保留的步骤过早压缩；高风险、需要逐步审计或 gate 未校准时，完整显式 CoT 仍是正确 fallback。现有 exact-v1 证据只覆盖论文披露的数学任务、模型、span anticipation、三阶段训练与消融，不证明压缩无损，也不证明开放域 reasoning 能获得相同结果。<!-- source-family:SF-2026-ARXIV-2605-25745 -->

决定进入 latent 后，还可继续选择哪一条内部计算路径：在下一动作词表中加入少量 operator 标记，与可见 token 竞争；选中标记时，让共享 synthesizer 读取当前 context 与该类型的 query，再经专属 projection 生成 latent 位置并回灌。[受限 typed-operator 对照](https://arxiv.org/html/2606.16360v1#S3)用轨迹边界启发式训练这些路径，再学习调用选择；交换或共享路径的退步支持保留其身份，却不证明‘规划、状态、过程’已经成为可形式验证的语义。

按成功轨迹的超预算调用施罚只是训练偏好，不是运行时硬上限；在调用位置重用整轨迹 advantage，也不是该次调用独立贡献的真值。Query、projection、调用位置与预算应随 checkpoint 绑定，全部 synthesis、latent KV 与后继生成都计费。单请求较 CoT 快并不保证比其他策略快，省可见 token 也不授全链 SLO；角色、预算或独立答案质量失配时，保留单一 latent 路径、固定预算或显式 CoT，不能让 operator 名称替审计和结果验证。

<!-- source-family:SF-2026-ARXIV-2606-16360 -->

### 重复主干时，工作状态与串行深度可以分别设计

让同一主干反复更新hidden state，最简单也最省额外接口；但当前计算与跨轮保留信息必须挤在同一份表示里。一个替代是在直接主干路径之外，为当前token维护额外的门控工作状态：按本轮输出决定保留旧状态和写入投影的比例，再把读出的状态加回下一轮输入。[StateLoop的受限对照](https://arxiv.org/html/2610.35544v1#S5)将每轮重置、持续保留及不同更新单元分开，支持持续保留的局部增量，却也显示重置支路本身已有收益，不能将全部提升归于记忆。该状态沿loop轴更新，不是自动替代历史token的KV；可选token混合器还会增加自己的缓存。额外门控、投影、训练和执行都有成本，状态或净收益未验时，普通直接回灌仍是清楚的基线。<!-- source-family:SF-2026-ARXIV-2610-35544 -->

保存状态之外，还可以缩短等待状态的串行路径：先用轻量预测器估计同一前缀的后续loop输入，把多个深度放入并行batch，再用已完成的较早状态修正暂算输出。[LoopFold](https://arxiv.org/html/2610.35556v1#S3)联合训练主干与预测/校正器，目标是有限stage下的预测质量，不是精确复原原顺序轨迹。这用额外并行计算和KV换更短串行深度；“目标深度相同”“训练FLOPs相同”和“延迟相近”是不同对照，低计算预算仍可能由普通loop领先，共享KV也可能省容量却变慢。并行余量不足、模型未经这种路径训练或要求原函数保持时，保留顺序loop，不能把预测状态当作已经完成的精确计算。<!-- source-family:SF-2026-ARXIV-2610-35556 -->

### 状态进入循环后，监督与停止必须重新定义

选择表示只回答了状态存在哪里，还没有回答循环中的哪些状态受到监督、何时可以停止。设当前隐藏状态分别为 `h=(1,0)` 和 `2h=(2,0)`。忽略数值稳定项时，两者经过 RMSNorm 完全相同，所以接同一个词表投影、算同一标签的交叉熵也无法区分它们。可是，若下一轮的 Pre-Norm 残差分支对两者都写入 `(0,1)`，保留原值的直通路径会让新状态分别成为 `(1,1)` 和 `(2,1)`。这一次连方向都不同，归一化之后也能分辨。

这就是[逐轮监督的尺度盲点](https://arxiv.org/html/2606.24898v1#S2)。当 RMSNorm 或 LayerNorm 近似抹去正比例缩放时，每轮都算损失也未必能直接约束本轮的尺度；后续损失仍可能间接传回信号，尺度也不一定持续增大。若观察到漂移，可以让尺度对损失可见，或从循环状态中移除这项自由度。原文第 4 节的受控对照中，给归一化读出增加显式尺度惩罚就能抑制漂移；反过来，只在末轮用未归一化读出控制尺度，也没能教会前几轮提前作答。因此训练时要分别说明哪一轮能交出答案、哪些状态受损失约束。

这正是减少可见 token 后增加不可观测状态、循环稳定性和调试成本的具体来源。latent state 无法校准或行为审计失败时，应回到显式 CoT、固定 loop 或普通 autoregressive decode；减少 token 不等于删除推理状态。

循环读出也不一定要求最后一轮或每一轮都预测同一target；若任务允许多个有效答案，可以把一例完整target的loss在声明深度集合中取最小值，只让命中的一个深度受该例监督。一条[受限Best-of-Depth分支](https://arxiv.org/html/2611.04663v1#S3)让不同target由不同深度承接，训练的是候选集合的发现机会，不是每token各选最优深度，也不是所有中间状态都已正确。把这个目标解释为coverage还依赖target分布及有效解集合：均匀有效target与独立候选集合下的0–1等式，不能直接升级为一般cross-entropy或开放式语言任务的覆盖保证。

举例说，某个两词回答在浅层的两项交叉熵为 `[0.1,1.5]`，深层是 `[1.1,0.3]`。先算完整回答的均值再选，浅层为 0.8，深层为 0.7，本例选深层；逐词取最小却会给出 `(0.1+0.3)/2=0.2`，没有一个固定深度交出过这个成绩。选中深层读出也不等于浅层计算一定没有梯度；若未截断反传，深层损失仍可沿循环传回来。

运行时仍须支付候选生成、验证与去重，训练用gold选择的最低loss深度不能充当线上停止器。小型组合任务可沿一条轨迹逐层读候选，但原代码实验是在六个固定深度分别生成六份完整程序，合并成功率不是单份depth-32程序质量或免费读取全部程序。固定recurrent步数也不配平读出、验证及全部训练成本，更多深度收益会饱和，浅层质量亦可弱于其它监督；在已见训练图上发现未给出的解不等新输入泛化。所有逐深度loss/重算与截断反传、并行轨迹和独立行为回归都计费；验证不可得、目标覆盖或净预算不合时，保最后深度监督、明确每轮目标、固定预算与可信外部验证，不由存在一个正确候选批准自动提交、任意加深或全任务净收益。<!-- source-family:SF-2026-ARXIV-2611-04663 -->

保留原来的单遍路径，也不表示适配循环路径时原函数会保持：两者共享且同时更新权重，loop-only loss可以改善深路径，却损伤浅路径。应分别监督和验收两份输出；增加蒸馏项后，还要与更强的浅路径标签监督比较，不能将收益全部归给teacher。[受限双路径对照](https://arxiv.org/html/2610.33517v1#S3)中，更强标签已复现大部保留收益；其coefficient-matched控制只匹配logit梯度的一项系数，并非梯度方向、clipping或更新相同。相同layer evaluations也不等训练时间，KL与独立teacher前向仍付费。

固定原checkpoint的teacher与当前loop输出的teacher又是不同参照；通过共享参数，指导单遍输出也能改变looped输出，不能按KL接入哪一支就断言收益只属于那一支。保持还须同时对照起点和同预算ordinary continued training，避免把放弃原可获得的进步称作无损。有限标签权重选择只在主语料的预定NLL容忍度内支持双路径取舍，未证明下游能力不变；换语料、深度和原生架构仍有反退，teacher与接收口的局部差额也不识别唯一机制。Parent/teacher制备、权重搜索、两份读出及额外loop全部计费；保持或净质量失配时，保留普通continued training、独立浅/深预算模型与已验固定路径，不以一个checkpoint拥有两种调用方式批准两种能力都已保持。<!-- source-family:SF-2026-ARXIV-2610-33517 -->

循环边界的normalisation还须与block内部Pre-Norm及最终readout分开。对已训练checkpoint，只在推理时移除边界操作，会改变后续block和读出接收的状态分布；即使最后一步归一与读出代码不变，也不能沿用旧兼容性。[受限loop对照](https://arxiv.org/html/2610.31943v1#S4)中，删除已训边界操作的失败与从头不使用它的较好深度外推可以同时成立，不能据前者证明该操作是所有loop架构的必需组件，也不能据后者直接修改任意发布模型。

验收应分别看状态尺度、有效输出格式与正确行为；尺度未爆炸仍可能失去答案，较低readout熵也可能只是输出一个稳定错误。只重训head部分恢复，不说明受损的全部计算只在head；末block与readout共同适配又另付训练费。比较推理深度时还要按各自训练loop数r0报告K/r0，并配平实际layer applications，固定K可能同时混入不同overshoot与compute。有限小模型的非显著差异不证等价，状态增长带来阻尼也只是待验解释；额外重训、不同K/seed和质量回归都计费，迁移或停止证据不足时保留原拓扑/训练预算、固定loop与显式验证，不由norm曲线或多循环直接认证稳定净收益。
<!-- source-family:SF-2026-ARXIV-2610-31943 -->

逐 token 停止还必须区分“这个位置不再更新”与“其他位置不再读取它”。例如在 `is` 处停止更新、在 `blue` 处继续。下一轮 `blue` 的 Query 仍要在可见前缀里找到 `is`；删除它不仅少了一项 Value，还改了其余位置的 softmax 分母。

一种自适应循环把 halting mask 设为单调：一旦停止，该位置不再更新下一轮输入 embedding，并保留其前一轮 K/V，仍允许活跃位置读取；不能为了省计算把它从因果上下文删除，也不能由 embedding 停止更新推断实现中的所有 hidden readout 都已冻结。训练也需暴露同一种状态语义，先让 gate 学会可用的更新，再逐渐引入提前停止压力；否则 gate 可能退化为全部继续或全部过早停止。停止拥有的是迭代预算，不是正确性证明或输出提交权。

这用更少状态更新交换 gate、稀疏执行和训练校准成本，FLOPs 减少未必成为 wall-clock 收益。[AdaPonderLM 的受限对照](https://arxiv.org/html/2603.01914v1)显示停止比例与正则强度会改变质量，较小模型的部分结果也低于固定循环；继续预训练的比较还需区分额外训练 token，不能把所有差异归于 gate。固定预算循环在停止器不稳、稀疏工作难以执行或审计要求一致时仍然成立；推理引擎如何跳过更新而不破坏 cache 生命周期，交给 Part V。<!-- source-family:SF-2026-ARXIV-2603-01914 -->

停止头给出的分布还不是执行计划。设它预测在第`t`轮停止的概率为`p_t`，期望轮数`E[N]=Σ t·p_t`只是分布均值；按累计概率阈值退出得到的是另一项实际轮数`N_exit`，少量留在最后一轮的概率就可能让执行仍到上限。同批请求等待最深token时，付费轮数又接近`max_i N_exit,i`而非逐token平均。因此评估应同时保留预测均值、声明退出规则下的实际轮数与指定batch的付费轮数，并在相同可运行深度/质量基线下比较，而不以头的低均值签发加速。

例如只有 `p_1=0.99`、`p_10=0.01` 非零时，预测均值为 `0.99×1+0.01×10=1.09` 轮；若执行规则要求累计概率达到 `0.995`，该位置却要运行到第10轮。若同步 batch 中只有一个位置需要第10轮，其他位置虽早停，整批串行关键路径仍到第10轮；实际是否能把省下的更新变成吞吐收益，还取决于稀疏执行和重排实现。

训练监督也要对齐真正的退出读出：只对全部轮次state的加权混合评分，不保证某一轮或提前截短混合能独立预测；按停止概率给每轮readout评分，又可能让头很少选择的早轮缺少有效训练，需要另验早停prior与目标的共同作用。[有限从头预训练对照](https://arxiv.org/html/2610.32246v1#S6)支持这一区分，但更浅训练的固定预算基线会缩小优势，未测的depth-wise调度也不能被宣布无效。额外监督、逐轮readout、gate、重排与cache处理都有费用；退出质量或真实吞吐不合算时，保留固定loop、匹配深度的专门模型与原上下文读取，而非把少量理论计算直接等同服务净收益。
<!-- source-family:SF-2026-ARXIV-2610-32246 -->

增加推理循环数也不自动获得深度泛化：共享 block 必须先在训练中学会反复使用其状态更新。在受控的合成多跳实验中，训练 recurrence 的覆盖范围影响增加推理循环后的收益；不同课程可能暴露不同 hop 深度，因此不能把它们的最大外推深度直接归因于动态循环。即使固定同一训练数据，更多循环也可能在已有正确状态后继续漂移，形成 overthinking，而不是单调逼近答案。普通固定深度 decoder 与固定 loop 在任务、预算或停止信号不稳定时仍是合理基线。

停止条件须分开“输出不再变化”和“已有可提交结果”。相邻循环分布的 KL 很小，可能只是停在高熵的含糊分布；一个受限替代是同时要求 KL 小与输出熵低，再决定是否停止。它增加阈值校准和逐轮 readout 成本，也不能阻止稳定、低熵的错误；熵是集中度 sensor，不是真值。作者用于解释 overthinking 的正确 token logit margin 依赖答案标签，不能直接当作线上可用停止器。该分支目前由从头训练的合成关系任务支持，不能外推到任意预训练 LLM；超出已验训练/推理循环范围时，仍应保留循环上限、固定预算与显式验证。<!-- source-family:SF-2026-ARXIV-2604-07822 -->

在某轮已能读出正确答案，也不表示该hidden state已能停止更新并供后续位置复用。可以把三件事分开干预：在指定loop检查计算结果，继续运行观察答案是否保持，再从该轮冻结状态、让依赖它的后续计算继续执行。缓存一个已验证答案与冻结生成它的全部hidden state不同；后者可能同时携带尚未完成的顺序、时间或交互信息。只用最后位置/固定exit监督而得到的保持性，也不代表随机位置或更长执行预算下同样稳定。

[有限Mealy-machine与递归maze诊断](https://arxiv.org/html/2610.19768v1)中，正确读出、延后保持与freeze复用确有分离；成对swap能支持所测位置对后续计算的counterfactual sufficiency，却不证明唯一符号编码，freeze失败亦不证明信息已经丢失。多轮诊断、状态保存与干预都增加费用，部分forward匹配不等同完整反传/FLOPs匹配；用clean未来最后变化定义的到达时间是离线oracle，不能直接充当线上停止器。没有可核验复用边界时，保留统一执行预算、原recurrent更新和独立任务验证，不把延后若干loop当跨任务通用修复配方。<!-- source-family:SF-2026-ARXIV-2610-19768 -->

### 循环中的读取位置与表示更新也不必同时冻结

即使监督与停止有了明确约束，每一轮是否都要重新查找全部历史，仍是独立的成本问题。循环深度还带来另一种可分离的状态：模型可能较早确定“去哪里读”，但隐藏表示仍需多轮更新才能决定“怎样使用”。在所测 recurrent decoder 中，早期全局 Attention 可发现 query 的 block-level working set；后续循环仅复用这些位置，仍用当轮 Query/Key/Value 重新计算集合内权重与表示，而不是冻结 attention matrix 或停止推理。

例如只保留两个历史块，简化为每块只有一个可见位置。若在这个集合里第一轮两项得分相同，权重各为一半，第二轮得分差变为 `ln 3` 时，权重就变成 `3/4` 和 `1/4`。可以省掉重新查找全部历史的工作，却不能照抄第一轮的各半权重。若后来重要的是没选中的第三块，在两块里怎么重算也找不回来。

这样把反复全局路由的计算换成 support 选择误差、稀疏 kernel 和 discovery 深度调参；若 support 随任务继续变化，必须延长全局发现或回退全 Attention。作者证明依赖收敛与非退化间隔假设，实验只支持所测 recurrent backbone/任务的 attention 工作量与质量取舍，不是普通单遍 decoder 的通用加速。具体执行优化交给推理章节。<!-- source-family:SF-2026-ARXIV-2609-27373 -->

## 更多内部状态，不等于无条件扩大表达能力

上述分支都增加了对状态的选择，但不能只按状态数量、循环次数或架构图推断能力。还必须分别检查实现能保留什么区别，以及固定模型的输出空间允许哪些结果。

### 有限精度决定实际状态语义

实数域公式常把 causal Attention 看成任意精确的加权聚合，但真实 decoder 逐位置更新的是有限精度内部状态；accumulator、舍入、求值顺序和层间组合都会改变它能稳定区分的历史。因而“架构图相同”并不保证同一表达上界，kernel 重排或精度变化也可能改变可实现的 memory semantics。

组合理论能在明确 arithmetic、mask、position 与 wiring 假设下连接 attention type 和可识别语言，但它不等于对普通 LLM 完整能力的刻画，也没有替代训练和下游实验。长期结论是：讨论 decoder expressivity 或等价实现时，必须同时声明抽象算子与执行语义；在无法证明有限精度等价时，应保留 reference path 和行为回归，而不是只凭代数重写批准替换。

<!-- source-family:SF-2026-ARXIV-2607-26988 -->

精度限制还要区分权重能编码多少任意信息，与执行时能做多少步计算。固定 `N` 个输入、每个标签可取 `K` 个值，就有 `K^N` 种任意标注。若 `P` 个权重各用 `b` 个比特，架构等其余信息用定长的 `a` 个比特编码，最多只能指定 `2^(bP+a)` 台确定机器。每台可终止的机器在这些输入上只给一份标签映射，所以要覆盖全部任意标注，就得有 `bP+a ≥ N log₂ K`。[有限参数计数](https://arxiv.org/html/2511.01190v1#S5.SS1)由此说明：让同一组权重生成更多CoT步骤，不能凭空增加它可独立编码的任意标签信息；外部表、额外prompt或新的符号/位置参数若承担信息，就必须另计，而不是藏在“固定模型”的预算之外。<!-- source-family:SF-2025-ARXIV-2511-01190 -->

这是最坏情况的容量边界，不是每个任务都需要逐样本存表，更不否定共享结构和额外计算对算法任务的帮助。原分析的精度首先约束参数十进制表示，不等于真实kernel的activation舍入；其单token标签、有限非空生成与stop协议也不同于任意多token问答。参数计数不能代替可学性、终止、任务质量或费用验收，无position或无输入/输出边界的形式反例亦不能直接判普通CoT无用。讨论容量时保存参数/架构描述、符号与position、输入和读出/stop的身份，另计训练/构造、全部生成状态及回归；条件不合时保标准next-token接口、显式有限预算和独立任务检查，不由同阶最坏下界批准两个模型处处等价或更长思考必有收益。

表达能力还取决于读出的是完整字符串的接受/权重，还是逐prefix生成的分布：前者只在末state读一次，后者把每步含EOS的条件权重连乘，并须另核有限suffix的终止总质量。[受限hard-attention分析](https://arxiv.org/html/2510.27118v1#S4)把state encoder、输出函数与Boolean/real权重分开，同一受限编码器的recognizer等价不能直接继承为概率AR等价；某些Boolean片段可借生成协议表达分类器不能识别的语言，也不意味着任何AR都严格更强。

例如只允许“继续”和“结束”，第 n 步给“继续”的条件概率为 `n(n+2)/(n+1)²`，其余给 EOS。每一步都归一且 EOS 概率为正，但把继续概率拆成 `n/(n+1)` 与 `(n+2)/(n+1)` 两项，从第 1 步连乘到第 N 步，仍未结束的概率为 `(N+2)/(2N+2)`，极限是 `1/2`。这是说明每步归一不保证最终停止的数学例子，并非某个 checkpoint 的实测。

因此规范分布的条件不能由一个未归一的打印例子替代；这里不采用该文Cor6.4的冲突例或未限定包含关系。讨论理论边界时须共同声明mask、tie/position、算术精度、读出/终止与被比较的语言对象，再单独验可学性和实际任务；形式转换和真实回归均有成本，存在构造不保证训练找到或部署高效。条件无法对应时，保原next-token合同、独立终止/任务检查与明确未证，不由分类识别定理、local softmax或更多生成步批准无限能力和服务可靠性。
<!-- source-family:SF-2025-ARXIV-2510-27118 -->

### 固定模型还受到输出可达性的约束

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22223:start -->
有限精度之外还存在另一层上界，但先要明确“可达”的解码协议。[这里采用的可达性分析](https://arxiv.org/html/2605.22223v1#S3)讨论 greedy decoding：存在某个软提示（soft prompt），使每一步 argmax 都给出目标序列；其有限精度定义还要求 prompt 周围半径为 `ε/2` 的邻域落在同一决策区域，`ε` 是声明的分辨率。prompt 选择输入，decoder 的 embedding 与 decision regions 则限制这种鲁棒的 greedy 输出，而不是直接限定所有随机采样的概率 support。

线性增长的究竟是什么？按[原文定理 4.5、推论 4.6 与注 4.7](https://arxiv.org/html/2605.22223v1#S4.SS1)，设提示长 `m`，每个向量有 `d` 维，嵌入半径为 `r`，并采用文中的有限精度与决策区域假设。固定平局处理后，两个不同的长度 `n` 输出串不能占用同一个鲁棒邻域。从每个可达串取一个这样的小球。球心落在半径 `r` 以内，球上每个点离球心至多 `ε/2`，所以这些互不相交的小球全都落在半径 `r+ε/2` 的大球内。`dm` 维的球体积正比于半径的 `dm` 次方，用大球体积除以一个小球的体积，得到个数上界 `C=(1+2r/ε)^(dm)`。长度 `n` 的目标串却有 `V^n` 个，所以能稳定覆盖的比例至多是 `min(1,C/V^n)`。

例如只有 4 个可区分的提示区域，词表只有两个符号，三个符号的串就至多覆盖 `4/8`，四个符号至多覆盖 `4/16`。这并不阻止某个区域一直输出同一个符号。固定模型和分辨率后，**计数阈值** `log_V C = dm log_V(1+2r/ε)` 与提示长度成正比。越过它就不可能全覆盖，且比例上界按指数下降；不能把摘要中的“最大长度”读成所有可达串的硬长度上限。

加长提示能提高上述计数阈值，单独放宽生成时间却不增加给定长度的提示区域数；改变采样策略却是在改变输出协议，不能把 greedy 不可达直接改写成采样概率为零。未截断、有限 logits 的理想 softmax 对每个 token 都给正概率，因而有限目标串可能仍有非零生成概率；这与能否由 prompt 稳定控制、是否能在可接受预算内可靠生成是不同问题。Top-k、top-p 或额外约束又会改变 support，应分别验收，而不能用更多抽样预算一概保证成功或一概判定不可能。

这是一条架构条件下的诊断上界，不是对某个自然语言答案“模型必然无法生成”的判决，也不证明训练不能改变模型相关常数。工程上应由 Evaluation owner 用 copying、cramming 与长度切片实验估计实际 cliff，并把 tokenizer、decoder、precision 与 decoding policy 固定为同一评测身份。形式假设或常数无法核实时，直接行为测试仍是 fallback；理论结果只能提出风险假设，不能替代部署 checkpoint 的验证。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22223:end -->

改变执行协议则是在讨论另一台机器，而非反驳固定接口的输出上界。[条件 simulation 研究](https://arxiv.org/html/2601.08061v1)令外部 operational string 持续增长，每轮从其开头消费窗口、把生成的一或两符号追加末尾，并按特殊 halt 控制规则推进；只有 injective codebook 使全部1857条 universal Lag rules 都被确定、精确执行，才推出该协议下的通用计算。普通有限窗口 next-token Decode、某次平均任务正确率或任意自然语言提示都没有自动满足这些条件。

随机网络冻结也不等于整个 pipeline 无训练：该分支训练 encoder/decoder，并以 learned codebook 上的最近邻离散输出连接规则；外部串增长、编码、逐规则验收与运行时间均需预算。有限初始化的成功实验不保证任意随机网络或训练搜索成功，条件 simulation 更不保证可学性、容易编程或实际效率。协议、精度或规则一致性未验时，保留标准 next-token 接口、有限状态/输出边界和直接任务测试，不能由形式通用性签发部署能力。<!-- source-family:SF-2026-ARXIV-2601-08061 -->

## 回到生成循环：状态复用与选择 Token 分别交给谁

无论是否采用上述受限分支，标准 next-token 接口仍是理解后续推理系统的基线。把本章结构重新接回第 11～17 章，可以同时看到持久状态和当前决策两条路径：

```text
token ids
-> Embedding + Position
-> L causal Transformer Layers
   |-> per-layer K/V -> KV Cache（第19章）
   `-> hidden [B,T,d_model]
       -> vocabulary projection [B,T,V]
       -> Sampling（第20章）
       -> next token -> append -> next Decode step
```

本章把第 11～17 章组成完整 causal language model。在标准全注意力模型中，把一行新输入送入 Decoder，同时产生两类结果：供未来步骤复用的逐层 K/V，以及供当前步骤选 token 的 logits。例如刚处理完 `is`，可复用状态到 `is` 为止，即使已经选出 `blue`，也还没有 `blue` 的 K/V。[第19章](./19-kv-cache.md)沿状态分支解释 KV Cache，[第20章](./20-sampling.md)沿决策分支解释 Sampling，二者共同闭合自回归循环。

[第24章](../part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)把 causal autoregressive factorization 放进更广的生成范式树。Diffusion、Masked/Block Diffusion 可以并行更新多个 provisional positions，却会增加 correction、cache invalidation 与 commit protocol；它们是不同生成 contract，不意味着 Decoder-only 被线性替代。

## 自检问题

1. Transformer Layer 与完整模型架构之间还缺哪些定义？
2. Encoder-only、encoder-decoder、decoder-only 的 Attention 信息流有何区别？
3. Causal factorization 如何表达序列概率？
4. `[B,T,d_model]` 怎样投影为 `[B,T,V]`？
5. Shifted input/label 为什么错开一位？
6. 为什么训练 positions 可并行，而生成仍串行？
7. Decoder-only 为什么能用 prefix 表达多种任务？
8. Loss mask 与 causal mask 分别控制什么？
9. Weight tying 共享哪两个接口？
10. Logits 为什么还不是最终 token？
11. 为什么 causal mask 是 Attention 路径的声明，而 prefix invariance 才是整个 Decoder block 的行为不变量？
12. 只换 `blue` 为另一个单 token，哪一行 logits 必须保持不变，哪一行允许变化？若 `today` 是已知条件，怎样阻断它跨两层传回答案？
13. 两个位置各自都能正确预测边缘分布，为什么一次独立抽样可能给出从未允许过的组合？

## 小结

Decoder-only 用 causal factorization、Attention 路径上的 causal mask 与 next-token objective，把一个 Transformer stack 变成通用条件生成模型；完整 stack 还必须满足 prefix invariance，架构声明才真正成为可验证的因果行为。训练时 shifted targets 定义各预测位置的目标，只有 loss mask 保留的目标贡献直接监督；推理时模型必须逐步生成并追加 token。

这种统一接口简化了数据与任务表达，也把序列状态、生成串行性、Sampling 和评估复杂度带入系统。它是现代 LLM 的重要架构选择，而不是所有任务的唯一最优解。内部 concept、multi-stream 和 latent recurrence 分别改动不同状态职责，收益必须与因果边界、监督、停止和可观测性一起判断。

下一章先回到最普通的生成循环：每追加一个 token，历史位置的 K/V 是否还需要重新计算？[第19章](./19-kv-cache.md)会从因果前缀不变性推导哪些状态可以缓存、为何不缓存历史 Query，以及省下计算后新增的显存与生命周期成本。

## Review notes

- [Daily 2023-06-06](../../papers/2023/06/06/README.md#4-证据与知识整合)：HAED v1 §§3.1–3.2、4.2 限定先做粗尺度对比训练、再接回细解码器；训练墙钟不是 Serving 延迟。

- `SF-2025-ARXIV-2512-15586`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§3–6/F/T7–8/D，R32；仅可变bytepatch双时钟/外部boundary蒸馏→producer解冻gap深入。保OLMo3-7B/2-1B/local1encoder4decoder、9.8B+39.3B/75k+150k/370M辅助74.3B、HumanEvalP1 40.6<49/125byte/s<150/72k prefill1s>.8、precision卡数CIwallSLO ND/全费，不采严格有限训练exact/复现；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2510-27118` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27118v1) §3–6/Def4.2/Prop6.3/Cor6.4/Th6.6/Prop6.10必要理论，2+1+3=6，recognizer-v-AR输出/终止对象具体gap深入。保mask/tie/position/semiring/精度、(1/2 a)*总2冲突例隔离、不授所有AR更强/可学性或性能；未核全部附录/代码或复现。完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2025-ARXIV-2510-26622` — Daily2025-11-01补Oct31；RedLLM exact-v1 §3–7/T2–3/A图caption必要，2+2+2=6，预训与适配后预算/排序分责具体gap深入。保1.6T输入/Red0.8Ttarget、architecture/objective/norm共同变、BiAttn/任务尺度反侧、PPL与few/zero-shot分账、TPUv5p/BF16/batch1非服务SLO与全费。July9 T5Gemma官方链接2504.06225不证明本篇早公开；未核图像素/代码/复现，PRE/SAVE/POST只本日实际层。

- `SF-2026-ARXIV-2606-14943` — Daily2026-06-17补Jun16；exact-v1 §3/4.1–4.3/5/A采样范围必要，原2+2+2=6，仅position-aware条件副本/原LTR与多层间接泄漏差额深入。保singlepass评价非生成、条件支持与跨queryjoint非保证、PPL/infilling反侧与GT边界MAUVE/全费，不授无损或任意condition最优；未核全表/图像素/代码/复现。root§102有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§105唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-35544` / `SF-2026-ARXIV-2610-35556` — Daily2026-10-28，精确v1；分别§3–5状态/reset/GRU控制及§3–5预测校正/配平/消融/限制。5与6分，实际状态/执行路径差额深入；只采用独立工作状态及并行预测校正两替代分支，保训练、额外状态/FLOPs/KV、低预算反侧与非顺序函数等价。不报告普遍加速，未复现实验；独核见本日REVIEW。

- `SF-2025-ARXIV-2510-04573` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R210 exact-v1 S2.1–2/S3–4/A3–6/T1–8必要，不第二Methods。只block内latent修订/跨block因果提交及最终answer分责；保Stage2可微监督非RL、训练GT块数/learned stop、Eq6距离大时吸引/零带宽/velocity接口未闭、math与Countdown协议分开、teacherforcing重构非因果faithful、P100需selector/实际verifier与所有费用。不采完整guidance recipe/独立样本/全任务净优，未核代码/图像素或训练生成复现；PRE/SAVE/POST仅本日canonical真实后到层。 R228唯一actualPOST/I56已通过，指定窄位生效释放；本尾仅正常同步本人既成态，不改正文/他态或授DAY。

- `SF-2025-ARXIV-2510-04182` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，作者A155 exact-v1 S3–5/T1–6/AppA–C必要，root R164关键原reward/索引/表/proof独核后一次采用。仅逐题input latent搜索与冻结LLM/评分producer/最终readout分责；保Eq4负log/k/全序列Pi vsN+i未闭、Gaussian平滑目标/单probe/衰减sigma、beststate/laststate区别、B1仅小步一阶与B2未证明实际随机迭代、T1/T6反退/T3AIME24更慢/T5配置差、task调参人口及全部前向/搜索/生成费。不补sign/索引/可运行recipe，不授新能力、通用更确定/正确或净速；未核曲线像素/代码/日志/复现，PRE/SAVE/POST仅本日canonical真实后到层。 root R168唯一actualPOST通过，指定正文/本人注窄位释放；本尾仅同步既成态，不重正文/研究/POST或预DAY。

- `SF-2026-ARXIV-2606-10820` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10820v1)§3/4/C1/D1D2，2+1+3=6。只noise jointmapping/1→2→4准备与noise临时KV，保百M/短context、质量反侧、不同teacher/NLL条件、O(k²)真实训练与FP16→FP32额外准备、NFE非全费，不采用无损/通用serving或MDLM一般lowerbound。未核代码/复现；reader§26必要/actualowner/唯一PRE通过，root窄授后作者真实保存，reader§28唯一实际POST通过，窄位释放；不预签日级。

- `SF-2026-ARXIV-2606-02248`：2+1+2=5；exact-v1 §3–4必要；冻结embedding位移/两pass与K+text预算，保大K漂移/大预算CoT反超、成功人口和异decoder不可比wallclock。 未核代码或复现。独立必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2025-GOOGLE-T5GEMMA-2` — Daily `2025-12-19`；[官方release](https://blog.google/innovation-and-ai/technology/developers-tools/t5gemma-2/) `datePublished=2025-12-18T18:30:00Z`，当前修改于2026-03-19，不授论文首次公开。必要证据为 [2512.14856v1](https://arxiv.org/html/2512.14856v1) §2–3、Table1–5；采用全embedding共享、K/V共享投影与joint normalization的架构分支，以及局部质量取舍。Table1无重复/误差条，不授严格非劣性；最终约2T UL2配方与局部400B消融分开，跨模型数据/预算不完全受控，不采用普遍质量优势、throughput或能耗保证。root实际核原文、原Encoder-decoder段、Ch17/19邻接后替换该局部；非写入者Feynman实际对读exact v1 §2–3/Table1与已核Table2–5、新两段及Encoder-only/Decoder-only前后衔接、Ch17/19开篇，2026-10-02T20:07:56+08:00 POST通过；不授日级完成，未复现实验。

- `SF-2026-ARXIV-2604-07822`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.07822v1) §4、§6.1–6.3 与 Limitations。采用训练 recurrence/推理 recurrence/课程 hop 范围分账，以及 KL-only premature halt 的受限反例；同12-hop数据下动态与R=8都外推到19-hop，不写动态循环普遍胜出。正确 token margin仅为有标签诊断，KL+entropy不保证真值；6分因具体知识缺口深入，root 已独立核必要原文与实际正文，通过，未复现实验。

- `SF-2026-ARXIV-2604-06374`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.06374v1) §3–7 支持 soft-token 混合、latent-step 必要性与容量/监督条件的受限对照；不把 logit-lens 观察当完整内部算法证明。必要原文、实际正文及相邻衔接的非作者复核通过（root），不代表整日报验收。

本轮联章 Review 对齐了 causal factorization、tensor position 与 shifted target 的索引，并把第 19 章的状态分支和第 20 章的决策分支放回同一个 Decode step。本章仍以架构、mask、shifted targets 和 logits contract 为主线；内部状态分支只保留与这些接口有关的机制及已有证据边界。Pretraining/SFT 数据与 loss 配置属于 Part IV，Prefill/Decode 的硬件执行与调度属于 Part V。

Primary-source 校验入口：

- Alec Radford et al., "Improving Language Understanding by Generative Pre-Training", 2018: https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf
- Jacob Devlin et al., "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding", 2018: https://arxiv.org/abs/1810.04805
- Colin Raffel et al., "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer", 2019: https://arxiv.org/abs/1910.10683
- ReGuLaR（teacher-guided variational latent reasoning；Status: Experimental）: https://arxiv.org/abs/2601.23184
- NCP-ArchPreview（joint token/concept autoregression；Status: Experimental；exact-v1 PDF）: https://arxiv.org/pdf/2609.10715v1

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-24898:start -->
- `SF-2026-ARXIV-2606-24898` — Daily `2026-06-13`；primary `arXiv:2606.24898v1`；Books review `books-review:SF-2026-ARXIV-2606-24898`。

  **已吸收的语义增量：** Looped LM 的dense per-loop cross-entropy只控制readout可见变量；RMSNorm/LayerNorm隐藏radial scale时，recurrent residual仍携带scale，必须让scale对loss可见或从recurrence移除。
<!-- daily-books-trace:SF-2026-ARXIV-2606-24898:end -->

- `SF-2026-ARXIV-2602-00449` — Daily `2026-02-04`；[exact-v1](https://arxiv.org/html/2602.00449v1) §3–7及Appendices C/D/E/F/G/H/I。6分设计反证深入，只采用CODI合成模算术中的bridge/readout bypass与任务收缩条件；3-layer/2-head GPT2-style、clean-correct过滤、linear probes/activation patch及teacher-loss和distillation消融不授自然语言定律或通用训练因果。素数模解释限定非零乘子，probe不可读不证明无其他编码，未复现实验。root必要原源与owner写前复核通过，root实际正文及前后交接写后复核通过，日级Gate通过。

- `SF-2026-ARXIV-2512-24014` — Daily `2026-01-02`；[iCLP exact-v1](https://arxiv.org/html/2512.24014v1) §4.2–4.3、§5及Tables1–3。6分具体接口缺口深入，仅采用离散LP计划前缀与显式CoT交替、codec/词表/checkpoint耦合及teacher训练成本；六slots与2048码本是作者设置，不授faithfulness或普遍总token减少，TheoremQA正文370.2与表270.2冲突数字不采用。未运行实现或复现实验；root必要原源与具体owner写前通过，root实际正文279、266–295邻接及411末注非作者写后复核通过，日级Gate待验。

- `SF-2026-ARXIV-2602-04246` — Daily `2026-02-06`；[CoLT exact-v1](https://arxiv.org/html/2602.04246v1) §3–6。2+2+2=6，具体接口缺口深入，仅采用 seed→外部自回归decoder→可见文本回入main 的替代分支。教师步骤/decoder训练、初始化与文本回填成本、固定token块粒度及MATH困难任务反侧就近保留；主模型调用估算不是实测latency，Eq4记号与全部生成loop可微不采用，可读不授faithfulness。root必要原源及owner写前通过；root实际正文283、279前置离散plan与后续latent分支/总结及419末注POST通过，本日日级Gate未验，未运行代码或复现实验。

- `SF-2026-ARXIV-2601-08061` — Daily `2026-01-15`；[random AR operational-string simulation exact-v1](https://arxiv.org/html/2601.08061v1) §3–7、Theorem1/Corollary3及Methods E。2+2+2=6，conditional external-string machine接口差额深入；不反驳固定接口可达性，不把冻结随机网络等同全pipeline无训练，不授任意随机网络/自然prompt/效率。未运行代码或复现实验；root实际必要原源/现owner写前核通过，实际正文与前后邻接非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-10229` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10229v1)，必要方法/关键评价/直接反侧见本日 V3_EVIDENCE_SIX；2+1+2=5，具体owner差额深入。只采用hidden→input embedding融合接口/adapter与质量反退，非untied因果、非faithfulness或少总compute。root实际必要原源与current owner/邻接PRE通过；root实际正文、前后邻接与末注非作者POST通过，窄锁释放，日级未授；未运行代码或复现实验。

- `SF-2026-ARXIV-2603-17512` — [XBridge exact-v1](https://arxiv.org/html/2603.17512v1)§3–5/Limitations、A1–4及必要Tables1/2/6–10；仅冻结LM与多语encoderdecoder的两侧映射/英语中间序列/输出K/V接口及分验边界。relaxedOT非语义等价、lambda/表口径、局部反退/推理变慢与全费用限制保留；未核代码/复现，不授全语言保真或生产性能。

- `SF-2026-ARXIV-2604-01206` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.01206v1)§3.1–3.3/4.1/C3.3–3.6，2+1+2=5，仅single-query scalar readout与next-token/targetscale接口分责；保parameter-matched/STS tie、ranking≠RMSE和冻结前向/训练/候选费用，不授数值真值或全任务/SLO，未核实现/复现。

- `SF-2026-ARXIV-2610-12545` — Daily2026-10-13；[AutoIndexer exact-v1](https://arxiv.org/html/2610.12545v1)§2–3/5/AppA.1–3及必要protocol，2+2+2=6，causal generation/display编辑具体gap深入。CoE缓存不授普通fresh-forward等价，deletedspan不物理freeKV，pointer/marker/inverseedit训练及有限exactrepair/matchedLoRA反侧保留。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2610-19768` — Daily2026-10-16窗10-15；[exact-v1](https://arxiv.org/html/2610.19768v1)必要Source/实际命题与反侧见本日LIVE A9/R16及root具名独核层，2+1+3=6，具体owner差额深入。只采本两段的测量/状态接口，不授因果真值、普遍质量/加速或部署停止保证，全部费用、直接反侧与旧路径近正文。reader A9/R20逐字PRE通过，root授指定两段与本人注窄lease；作者已保存并实际读回，独立reader R21实际正文、完整邻接与本人注POST通过，root接纳并释放指定窄lease；作者仅行政同步本注并实际读回，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-22276` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22276v1) §3–4/E.1–2必要，2+2+2=6。只采contextual candidate/nativeQK与分层controller消费，保全量语言适配、head对照无全胜、pilot非release/多点反侧和crop/tree全费，不授全任务单forward或行动安全。root已实际Source/owner/PRE通过并授权；作者已保存并自读，root实际正文/完整直接两侧/本人注POST通过，未复现，不授DAY。

- `SF-2026-ARXIV-2605-30343` — Daily2026-05-30补May29；exact-Mayv1必要Source/当前MODEL-DECODER-ONLY具体gap与A63原PRE由唯一reader R113通过，首次2+2+3=7。仅固定输入workspace与两阶段监督/teacher-readout mask分责，保最终readout与oracle/16选点分责、全部Prefill/LoRA/训练费与显式旧路，未核实现/复现。root授10229完整反侧后/显式CoT适用段前本原一段+本人注，作者实际保存，唯一reader R116已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2026-ARXIV-2606-16222` — Daily2026-06-17补Jun16；exact-v1 §3/4.2/T4–5/Limits/B2/C1–2必要，原2+1+2=5，仅随机可变长latent/utility分布拟合与prefix评分全费具体差额深入。保finite非精确后验、entropy非语义信息/通用阈值、Eq20不私补KL配方、RPR单项反退与多链总费，不授普遍GRPOcollapse/faithfulness或服务SLO；未核全部主表/代码/复现。root§68整体必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§69已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。
- `SF-2026-ARXIV-2606-16360` — Daily2026-06-17补Jun16；exact-v1 §3/4/5.1/5.3–5.4/7/E3–5/F1–2/I必要，原2+2+2=6，仅typedaction/queryprojection/synth与软预算/调用位置重权具体差额深入。保θ更新口径冲突、不补hardmask、role非形式语义、单seed/任务与计时排除及全费，不授独立credit/免遗忘或SLO；未核完整forgetting附件/代码/像素/复现。root§70整体必要/actualowner/逐字PRE通过，作者真实SAVE，root§73唯一实际完整POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-32246` — Daily2026-10-27，精确v1§2/4/6/7/8，2+2+2=6，退出读出/训练目标与expected-realized-paid三成本差额深入。保loss×prior、shallowbaseline/gradientreach混杂、KV质量条件、gather局部负例/未测depthwise和有条件预检界；不采普遍无加速或部署SLO。未核实现/全图/复现，PRE/实际POST以本日REVIEW为准，未DAY。

- `SF-2026-ARXIV-2610-31943` — Daily2026-10-27，exact-v1 §3–6/完整4.3必要，3+1+2=6，只边界normalisation/训练-末层-readout兼容与K/r0/compute分责。保原norm隐尺度条件、released competencegate/小模型causal分开、head额外训练/settling未证、非显著不授等价及全费；不采任意架构去norm、无界loop或净速，未核全附件/源码或复现。实际独核/POST见本日REVIEW。

- SF-2025-ARXIV-2510-17558 — Socrates，Daily2025-10-22补Oct21；exact-v1 §3/4.2–4.5/6必要，2+1+2=5，仅中层随机条件与训练/prefill posterior、生成prior的差额。保free-bits非硬信息界、encoder偷传/latent忽略、有限任务反退与采样/训练全费；不采自由意志、替代CoT/RL、全能力或净加速保证，未核实现/复现。整体PRE/SAVE/自读/sole actualPOST只本日canonical实际层。

- `SF-2026-ARXIV-2610-33517` — Daily2026-10-28；exact-v1 §3–4/5.2–5.6/6/A2/F/H1–4，2+2+2=6，仅共享双路径保持、strong-label/teacher-source与ordinary-continued参照分责。保coefficient非等梯度/不归一、active-time/layer与teacher费用、两固定parent/顺序重复、validation四点m与新text/heldout-order条件、NLLmargin非能力保持、WikiText/deeper/native反侧、不同scope参照不可相减/全费。不授最优teacher口/普遍双保持、净推理加速或复现。R14必要采用域/日期/actualowner/两个完整稿PRE已通过，root已授精确位；实际SAVE/POST以后到本日MODEL_REVIEW/REVIEW为准。

- `SF-2025-ARXIV-2510-27688` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27688v1) §2–5/7–8必要域，3+2+3=8；只chunk连续生成/离散回灌接口，保AE脆弱/过正则、K/input反退、采样全费与BrierLM负分几何聚合反例。不得以其BrierLM分或低FLOPs授质量等价/新前沿/净速；争议只隔离该指标及依赖结论，未否定独立机制。未核全证明/代码/图像素或复现；完整PRE/SAVE/全自读/唯一reader实际POST仅据本日canonical真实后到，不预签。

- `SF-2025-ARXIV-2511-01190` — Daily2025-11-05补Nov04BJT；[CoTMem exact-v1](https://arxiv.org/html/2511.01190v1) §3–6命题/§7、A1/E1/F1必要，2+1+3=6，仅有限权重/架构描述的任意标签计数差额深入。q参数十进制非activation算术；F1符号/端点常数只取渐近，Prop4.7(3)n=2与等长充分条件冲突隔离，不采用全不可比或无限语言未审证明。保单label/无position/finite-nonempty-stop、结构化算法可共享与全部训练/生成费，不授推理等死记、困难题CoT无用、每任务同界或性能收益；未核全部附录构造/代码或复现。完整PRE/实际SAVE/fullselfread/sole磁盘POST仅本日canonical后到事实，本注不预签。

- `SF-2026-ARXIV-2611-04663` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04663v1#S3)，2+1+2=5；helper S90必要/S91实际gap完整PRE；仅整target取最优depth的候选集合目标，不是tokenwise/oracle停止。保uniform有效target/独立候选集合/CE阈值条件、code六份完整生成/截断梯度、同训练图未给解非新输入、固定recurrent步非全费及浅层/饱和反侧；作者实际亲读完整双肩接受窄SAVE/fullselfread，sole实际POST只按本日后到，不预I/DAY；未核代码/复现。

- `SF-2025-ARXIV-2511-07124` — Daily2025-11-12补Nov11；EBM-CoT exact-v1 §3–5/全主表/A–F必要writer首次与sole R359独核，2+1+2=5，仅辅助hidden/projector/有限energy修订→冻结文本consumer gap深入。保hinge印式反方向、含pa目标-v-无prior/T的E-only步、ULA离散偏差/有限3步非精确posterior、同energy造比较态非独立真值与训练32-v-测试4latent。LlamaN10 Soft76.878>76.874、ZeroN10表均值75.742非68.21/Qwen Soft均值口径差/Strategy反退和consistency未定义不抹；所有P/EBM训练、base反传/可能高阶图、修订/选链/文字生成全费，A100未披卡数/precision/fullwall不补。未核图像素/作者code或复现；不采完整印式recipe、全局收敛/校准posterior/一致即正确或净加速，全文PRE→真实SAVE/fullselfread→sole实际POST仅后到本日真实层。
