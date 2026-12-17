# 第29章 SFT

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-SFT`
**Legacy Chapter:** Ch25
**Status:** 本版定稿

**Roadmap Intent:** 监督微调如何把通用模型对齐到指令、任务和业务风格。

## 本章要回答的问题

Pretraining 已经让模型能够续写文本，为什么它仍可能不遵循指令、模仿错误角色或输出不合适的格式？Supervised Fine-Tuning 怎样用 demonstrations 改变条件分布？为什么 SFT 仍然使用 cross-entropy，却能显著改变模型行为？

本章的核心判断是：**SFT 用高质量 `(instruction, response)` demonstrations 重新加权模型的条件生成行为，使“用户请求后应该怎样回答”成为训练分布中的高概率模式。**它主要教模型模仿目标行为，不等于证明回答正确，也不能表达所有相对偏好。

本章使用 `x` 表示 prompt/context，`y=(y_1,...,y_T)` 表示目标 response，`theta` 表示待更新参数，`m_t` 表示第 `t` 个位置是否参与 loss，`B` 表示 batch size，`V` 表示 vocabulary size。

第 28 章留下的是已经会续写多类文本的 checkpoint。现在给它两条示范：规则完整时回答“可以放行，剩 1 件，满足至少留 1 件”；留存规则缺失时则回答“请补充至少需留多少件”。SFT 把库存、订单和给定规则放进条件，把结论、依据或追问放进目标。同一条 cross-entropy 由此从拟合普通文本续写，变成在这类输入下提高示范回答的概率。

先用[角色协议](#demonstration-数据定义了什么)与 [loss mask 小例](#一个-loss-mask-小例子)核对模型能读什么、哪些位置由回答承担监督，再看[示范质量](#sft-数据质量比格式整齐更难)和[交付评估](#evaluation-应分开能力与行为)。示范已经可信时，这条路径不必依赖附加算法；若老师给的前缀和学生实际遇到的不同，再进入[蒸馏](#distillation先定义目标与-prefix再比较-teacher)，若只想分配监督位置，则从 [Mask](#从固定-mask-到有条件的监督分配)进入。两者处理的瓶颈不同。

## Pretraining 接口为什么不等于产品接口

预训练数据中可能同时出现：

- 问题与正确答案。
- 问题与错误答案。
- 多人争论、引用和角色切换。
- 网页导航、广告、代码、日志与模板。
- 对指令的描述，而不是对指令的执行。

模型学到的是这些文本条件关系。用户输入“请总结这段文档”时，pretrained model 可能继续讨论“总结”这个词，也可能模仿网页结构，而不是稳定输出目标摘要。

一种朴素解法是只靠 prompt engineering，把每个产品规则写进 system prompt。Prompt 可以选择和组合已有行为，却无法保证所有目标行为在模型分布中都足够高概率，也会占用 context、增加维护与注入风险。

SFT 通过参数更新，把目标交互模式直接放进模型行为分布。

## Demonstration 数据定义了什么

一条 instruction-tuning 样本通常包含：

```text
system policy
user instruction
optional context / tool result
assistant response
```

它不是普通问答表。数据同时定义：

- 角色和 turn 边界。
- 对指令的解释方式。
- 回答格式、长度与语气。
- 拒答、澄清和安全边界。
- 工具调用或结构化输出协议。

因此 SFT data schema 是模型接口的一部分。训练时的 chat template 与 Serving 时不同，即使可见文字近似，也可能形成 special-token、role id 或 whitespace 的 training-serving skew。

## SFT 的数学仍是条件最大似然

给定 prompt `x` 和 response `y`：

```text
p_theta(y | x)
= product_(t=1)^T p_theta(y_t | x, y_<t)
```

Response-only SFT loss 为：

```text
L_SFT(theta)
= - sum_(t=1)^T log p_theta(y_t | x, y_<t)
```

在 packed batch 中可写成 masked token loss：

```text
L_SFT
= - (1 / sum_(b,t) m_(b,t))
  * sum_(b,t) m_(b,t)
  * log p_theta(y_(b,t) | prefix_(b,t))
```

Logits 仍是 `[B,T,V]`，loss 并没有换成新的模型输出类型。变化来自训练分布、哪些 positions 被 mask，以及更新通常从 pretrained checkpoint 而不是随机参数开始。

对某个受监督位置，设 `z_v` 是 token `v` 的 logit、`p_v=softmax(z)_v`，目标为 `y_t`，则普通 CE 对该位置 logit 的导数为 `p_v−1[v=y_t]`：目标坐标被推高，其余坐标按当前概率受到竞争。参数梯度还要经这个位置的网络 Jacobian 回传，所以“模仿回答”能同时改变理解输入、读取历史与生成输出的共享参数。这个局部推导说明了行为如何被重新加权，却没有给被模仿内容签发正确性。

上式以有效 target token 总数作分母，长答案因而通常获得更大样本总份额；若先按每条 response 长度取均值再按样本平均，则是另一种经验目标。Packing 也只是在一份张量中组织多条样本，不能自行决定跨样本是否可互见。模板、样本边界、attention 可见性、标签 shift 与 loss 分母须一起确定，下面用一个最小例子检查。

## 一个 loss mask 小例子

假设 token sequence 是：

```text
[SYSTEM, policy, USER, 2+2?, ASSISTANT, 4, EOS]
```

若只训练 assistant response，labels 与 mask 可抽象为：

```text
labels = [policy, USER, 2+2?, ASSISTANT, 4, EOS]
mask   = [   0,    0,    0,         0, 1,   1]
```

System 和 user tokens 仍进入 context，决定 assistant tokens 的条件概率，但以它们为目标 token 的预测位置不贡献 loss。沿用订单例，用户说“库存 3 件”是模型可以读取的条件，不是要求它复述的目标；若示范选择追问，监督落在追问上，而不是让模型忽略库存。回答的梯度依然会沿这些可见条件参与的计算反传。

这里的六个 label 分别对齐前六个输入位置：`ASSISTANT` 位置预测 `4`，`4` 位置预测 `EOS`。Mask 的最后两个 `1` 选择的是这两个预测目标，而不是输入 token 本身的名字。实现可以用 ignore label 或显式乘 mask 表达同一选择，但 shift 必须只发生一次，分母也必须与实际保留的位置一致。

若 mask 错位一格，模型可能被训练去预测角色边界而漏掉答案 token；若把 padding 也计入 loss，模型会学习无意义的 PAD 分布。SFT correctness 首先是 token-level alignment correctness。

## 是否应该对 Prompt 也计算 loss

对完整 conversation 所有有效 tokens 计算 loss，可以增加监督 token 数，并让模型学习 user/system 文本分布；response-only loss 则把容量更集中在目标输出行为。

两者没有脱离场景的绝对答案：

- Continued pretraining 或 domain adaptation 可能希望训练所有文本。
- Instruction following 通常更关心 assistant positions。
- 多轮对话可能只训练部分 assistant turns。
- Tool traces 可能需要分别 mask arguments、results 和自然语言。

必须记录 loss mask policy。只保存原始 JSON 而不保存模板和 masking code，无法复现实际训练 objective。

如果从二元筛选改为给有效位置连续加权，还需记录分母。假设一个 prompt 目标和一个 response 目标的权重原为 `(1, 2)`，改为 `(2, 4)` 后相对权重不变。[一种损失定义](https://arxiv.org/html/2507.07817v1#S2)仍除以两个非零权重的位置，固定 logits 下原始 loss 和梯度便同乘二；若改为除以权重和，则同倍缩放抵消。自适应优化器、梯度裁剪和其他损失项都会改变实际参数更新，不能把分母效应直接称为学习率翻倍。要比较监督内容本身的作用，先对齐 loss 尺度，再分别改变整体尺度和权重比例，用不同于选参集的数据验泛化。
<!-- source-family:SF-2025-ARXIV-2507-07817 -->

### 监督位置与反向计算路径也要分开

Response-only loss 排除的是 prompt 上的预测目标，不是把 prompt 对参数更新的影响一并关闭：答案损失仍沿 attention、共享投影与其他计算依赖反传。常规 SFT 保留完整反向图，在目标是拟合条件回答时最自然；若训练目标要求改变模型如何使用指令，而不是主要强化 response 内部的续写路径，就需要另外定义梯度路由。一个受限分支保持普通 forward，却对 response 位置的投影、FFN、归一化等参数路径使用 stop-gradient，并额外切断 response→response 的部分反传，保留 residual 路径。模型输出相同不等于训练更新相同，loss mask、输入可见性和 backward routing 是三个不同对象。<!-- source-family:SF-2026-ARXIV-2604-10403 -->

路由还应随训练分支区别定义：在 paired benign counterfactual 的对齐分支中使用上述两类切断，retain 分支则只使用参数路径屏蔽，不照搬额外的 response→response 切断。这样尝试把更新集中到指令解释相关路径，却依赖配对数据与自定义梯度实现，并引入保留能力下降、误路由和额外训练成本。特定 backdoor、embedding attack 和忘却评价中的对照只支持受限训练机制，不证明所有 jailbreak 都被阻止；MCQ 分数降低或表示图形变化也不证明知识真正删除。没有这种明确目标、数据或梯度检查条件时，普通 response-only SFT 仍更透明。第 72 章负责安全结论的评价，本章只解释训练信号如何到达参数。

交替RL与SFT还要把三个门分开：什么轨迹进入下一阶段buffer、哪些token产生监督loss、哪些参数允许被该阶段更新。一条[受限混合训练分支](https://arxiv.org/html/2510.04454v1#S4)按最终答案匹配收示范，在当前完整上下文中选高熵位置监督，再按上一RL阶段named-parameter tensor的净位移及历史平均限制SFT更新；答案匹配不认证整条推理，tensor位移也不是知识重要性的逐坐标真值。其loss仍除完整序列长度，少选位置同时改变梯度尺度，且未选token仍参与forward；打印的梯度置零还须核optimizer/weight decay，不能直接保证权重字节冻结。后续RL重新解冻，保护资格应随阶段保留而非永久锁住。直接对照中，按RL位移挑更新对象略弱于随机，若干数学/通识切片反退，换模板亦敏感，不由较少样本或位置宣称普遍无遗忘、净降本。Teacher、buffer验证、完整rollout/训练、熵与位移统计、搜索及新旧任务回归全部计费；阶段信号不稳、模板或保留能力反退时，保完整verified CE、可信replay与独立适配，不把三种门合成一个“重要性mask”自签能力保持。<!-- source-family:SF-2025-ARXIV-2510-04454 -->

还可以保留监督位置，却改变模型在这些位置实际执行的计算。[SPT v1](https://arxiv.org/html/2312.10365v1#S4)用量化后的相似度先选每个 query 要读的 key，再在这个子集重新归一；FFN 则把使用同一中间投影块的 token 收拢，一起做矩阵乘法。这不是把梯度置零：前向得到的表示可能已变，反向也随新的计算图走。净收益取决于索引、码本更新、重排及稀疏 kernel 的开销；原实验的质量有回落，计时和显存上限的口径也不足以证明等质量加速。比较时固定底模、序列长度、批量、精度和卸载设置，再分别验训练时间、峰值内存与任务质量；不能同时过关时，保留原密集前向和已核验的参数适配方式。<!-- source-family:SF-2023-ARXIV-2312-10365 -->

### Loss 位置与 Corruption Support 是两个不同决定

前面的 loss mask 决定哪些位置产生监督 loss，输入本身仍是可见的 token。对于第 24 章的 masked diffusion，另一个决定是哪些输入位置会被破坏、需要模型恢复。两者不能共用一个含糊的“mask policy”：在完整 conversation 上计算 loss，并不自动使模型见过被破坏的 prompt；双向架构能够读取 response，也不证明它已学会据此反向补全 prompt。

如果部署只要求“干净指令→答案”，response-only corruption 与监督仍是直接的基线。若部署还需要“示例答案→补全指令片段”，训练应覆盖 prompt-side corruption：在 prompt 与 response 的联合序列上采样被破坏位置，并对这些位置计算重建 loss，随后可再用 response-only 阶段收窄常规回答行为。增加的是条件任务的训练支持，而不是额外标注自动变成事实真值。第 24 章拥有 denoising 范式，本章拥有这种 SFT 任务分布与部署方向的匹配。

这条分支会分配额外容量与训练预算给 prompt 重建，未必改善每个模板、任务或接收模型；后续 response-only refinement 也应按任务验证，而非必做。用少量带答案示例生成多个 prompt 时，应在这些示例上选择后固定用于测试，不能逐测试题借用目标答案补指令。现有实验只支持 LLaDA、Dream 及作者披露的任务，未证明全面优于常规指令微调；不需要反向补全时，原来的 response-only 路线仍更简单。

<!-- source-family:SF-2026-ARXIV-2604-03677 -->

破坏哪些输入位置，也可以由冻结模型提出的局部敏感性安排，而不只均匀抽样：在若干随机 mask 条件下，将可见 token 的 embedding 梯度投向该 token 到 mask 的方向，再归一化为候选分数，优先保留一组分散的高分 anchor。[SemMask 的受限分支](https://arxiv.org/html/2611.19560v1#Sx3)还用这份分数重权被 mask 目标的 loss，因此输入支持与监督权重同时改变；分数不是人类语义重要性真值，组合收益也不能唯一归因于生成器先做了全局规划。带间距的贪心选择还可能无法同时满足指定 anchor 数，不宜把目标式当精确求解证书。它需要对原 DLM 继续训练，不能给未训练 checkpoint 直接套新 mask；梯度采样、选点与重权、全部训练和原质量/实际 decode 回归均计费。代理、长度、任务或总预算失配时，保原随机 corruption、未重权监督与已验采样器，不由较少 denoise 步或更偏离位置顺序批准通用质量与服务提速。<!-- source-family:SF-2026-ARXIV-2611-19560 -->

监督方向还可以在同一份多模态样本内交换，而不把它们都当作部署输入：除视频和问题到答案，还可用视频与答案监督问题重建，并让问题、答案与已见帧的状态在当前视频的候选帧表示中辨认后续目标；后一个有限候选对比，不是完整视频像素的生成概率。共享 soft prompt 也可由问题表示重权，再与训练期已知任务的可学习向量作对比约束，而不是在部署时用真实任务标签选一份私有 prompt。[受限持续 VideoQA 对照](https://arxiv.org/html/2507.00469v1)支持这种目标和更新面的分责，却不由反向条件预测推出真实因果，也不由任务向量分开推出旧知识占据不相交子空间。辅助目标共享参数，增加或组合后仍可伤质量与保留，已知训练边界也不等任意无边界流可用。视频、问答标签、候选帧集合、共享 prompt 与任务向量须共同绑定；多方向前向、反传、历史状态及逐任务回归全计费。边界或监督不可靠、旧任务反退或净预算不值时，保留普通答案监督、可信 replay 与独立适配分支，不以冻结主干或更低平均遗忘率批准持续更新。
<!-- source-family:SF-2025-ARXIV-2507-00469 -->

## 为什么少量高质量数据也可能有效

到这里，监督目标已经可执行；下一问不再是“有没有 loss”，而是目标行为是否本来就在基座可利用的范围内。样本数量只能在这个前提下解释。

SFT 通常不是从零创造语言能力。Pretraining 已经形成大量表示与生成模式，SFT 的任务更像是选择、组合和稳定目标行为。

因此 demonstration 的边际价值可能高于随机网页 token。但“少量数据足够”不能泛化为固定数量定律：

- 新领域是否已在基座能力范围内。
- 输出协议有多复杂。
- 目标行为与基座分布偏离多远。
- 数据是否覆盖困难和失败案例。
- 模型规模与更新方式。

重复大量同质 examples 可能快速降低 training loss，却造成 style collapse、过度拒答或对 prompt phrasing 过拟合。

对组合任务，监督覆盖还要拆成“哪些atomic操作可用”和“它们怎样在trace中被共同暴露”：只保最终正确的compound trace，也可能遮住能独立重用的局部支持，不能由低SFT loss推定库存和routing都已学到。[受限module分析](https://arxiv.org/html/2606.18089v1#S3)在特定latent-selection/faithfulness、anchor和coverage等条件下讨论识别；local witness还必须来自同一全局assignment，一致拼接不等完整条件分布或未知组合必正确。后续RL按成功条件可富集已有可达且与reward正相关的event，不保证创造零support操作，也不证明有限policy gradient切出了唯一神经module。应分别留出atomic和compound组合，核实际trace/筛选人口、有效探索与未见组合结果；相同步数若trace长度、全对全错过滤和生成量不同，也非完整等算力。合成curation、verifier、SFT/RL全部生成训练及独立重组回归均计费；库存/支持或净质量不足时，补verified atomic示教、保更近训练支持与普通监督，不把短skill ngram或成功trace叙述当内部模块证书，也不因一组disjoint组合更好就默认追求全面分布失配。<!-- source-family:SF-2026-ARXIV-2606-18089 -->

对安全示教，“展示了正确拒绝”还不等于学会在未见情境下选择安全行为。当能力训练从聊天扩到工具和自主行动，先固定拒绝行为，再比较响应如何解释取舍、训练情境与独立持出行为，可以发现对某组 honeypot 的拟合没有迁移到更广审计的情况。[Anthropic 的受限数据对照](https://alignment.anthropic.com/2026/teaching-claude-why/)中，单按正确行为筛选不如高质量响应重写；让模型为用户的伦理困境提供建议，也能迁移到模型自己面临困境的部分评测。这些“理由”是 extended thinking 关闭时的用户可见解释，不是已取得内部推理真值；同 transcript 数控制也不等于完整等算力。

这给数据分布留下另一条可检验分支：先在 base model 上训练合成的原则文档或正面虚构故事，再用 generic chat SFT 适配交互，并检查后续 harmlessness RL 中的持久性；另可在固定用户请求下改变工具定义与 system prompt 的情境多样性。前者不能与普通 chat demonstration 静默互换，后者也不认证真实工具执行安全。文档构造、响应重写、训练与独立 OOD 回归均计费，persona/prior 是解释假说，有限零失误不授开放环境安全；当奖励鼓励违规、情境迁移或旧能力回归时，保留经核验的普通示教、原 checkpoint 与外部行为审计，不靠更流畅的伦理解释自签可靠性。 <!-- source-family:SF-2026-ANTHROPIC-TEACHING-CLAUDE-WHY-20260508 -->

同一批安全推理材料放在不同训练阶段，也不能只比较阶段名称：把plain document与chat trace混合做全token next-token训练，会更新prompt和system位置；改成assistant-only SFT，又改变了loss支持、packing和实际token预算。[受限安全mid-training对照](https://arxiv.org/html/2610.26809v1#S3)中，后续general-only训练仍可保留部分安全收益，但同trace来源不等同梯度或等算力，self-generation的标签、reference与judge也不是模型自发知道安全真值。Reasoning-only已解释大部分收益，增加文档或unsafe比例并不单调改善效用，低ASR与可见伦理解释不证明开放环境中的内部安全。造数/筛选、全部训练阶段及独立安全与过拒回归均计费；人口、训练目标或保留能力失配时，保留已验示教、原checkpoint和外部审计，不把阶段前移当成无需后续安全验证。<!-- source-family:SF-2026-ARXIV-2610-26809 -->

安全示教还可以改变检查所消费的中间条件，而不只让模型先判断用户请求：先从完整拟答制备简短的意图摘要，再监督模型对这份摘要作policy分析，最后给出可公开的回答或拒绝。[ReSA的受限分支](https://arxiv.org/html/2509.11629v1#S3)将拟答摘要与检查部分设为私有生成，只把最终字段作为用户可见输出；这是一种训练条件和输出目标的安排，不是独立guard，也不证明模型内部已可靠识别危险。离线teacher看到完整拟答、已知风险类别或原始未扰动问题，这些标签权限不能当作部署输入；自洽过滤也不能替代事实与政策审校。摘要遗漏关键内容、控制标签或真实流式释放规则未核时，不应只靠隐藏文字批准输出。局部防御和过拒改善仍伴随一般任务退步，少量样本实验也改变epoch与batch，不能称训练量或安全收益的唯一因果。造数、筛选、私有summary/check生成、SFT和独立安全/能力回归都付费；目标或输出协议失配时，保留可信直接示教、外部guard与确定性的释放规则，不以模型自检取得发布权。
<!-- source-family:SF-2025-ARXIV-2509-11629 -->

跨语言监督还要保存“哪些实现解决同一道题”的配对关系，而不只保持各语言样本总数。可让同一问题的多种编程语言实现共同进入 SFT，再只在少数 source languages 上做 RL，检查是否把收益带到未参与监督的 target language；同题配对与各语言独立题集是不同初始化。[有限 Parallel-SFT 对照](https://arxiv.org/html/2604.20835v1)支持这一选择，但同题实现数分布也在改变，表示相似与迁移相关不唯一证明语义 hub；测试通过的合成代码也不是任意输入的形式等价。Problem/language配对、过滤器、SFT/RL人口及target oracle资格须共同保存，造数、测试、全部SFT与RL计费。未检测到source下降不证明永不牺牲；配对失真、target验证不可得或质量回归时，保留独立多语言SFT、可信目标示教与分语言验收，不把语言无关题目误写成目标语言完全无法直接训练。<!-- source-family:SF-2026-ARXIV-2604-20835 -->

同题的多个正确实现还可以按受测运行代价组织，而不只按语言或最终答案分组：先由教师逐级提出加速版本，经同一测试/计时合同筛出各层target，再让训练target的优化层级与所见demo数配对，部署时用不同demo集合提出候选。[SwiftTrans的受限监督](https://arxiv.org/html/2606.17683v1#S3)使训练和部署共同消费示教条件，但不保证demo越多就越正确或更快；只学最快target、移除demo或继续加深优化仍会破坏取舍。若另训选择器，应将同pair的正反顺序与明确diff共同监督，并检查顺序不一致、错误输出和完整候选人口；线性次数的顺序比较不自动给出全局最优。有限测试通过不等程序全输入等价，错解填baseline的运行均值也不能独立当性能保证。教师/测试计时、demo库和全部训练、候选/逐次judge与独立回归均付费；正确性、context或预算失配时，保可信单target监督、较保守译本和独立执行验证，不由oracle pass@k或译后程序更快批准翻译管线净加速。<!-- source-family:SF-2026-ARXIV-2606-17683 -->

另一种拒答示教不先估计模型的全部知识，而是在真实实体旁加入经有限搜索检查的人造不存在术语，让回答既承认该术语无可靠依据，又不把真实实体一并否定；用这类问答替换一部分普通instruction，并保留术语和topic持出的对照。但teacher全无法回答时同时删除训练与测试题，会把“未知”的评价人口收窄到生成器可解释的子集；相同instruction条数也不控制输出tokens和完整构造费用。[受限HypoTerm对照](https://arxiv.org/html/2603.17504v1)中，未知术语得分与事实评价可改善，真实问题的直接拒答却增加，知识任务和部分安全切片退步。因此这是一条局部数据分支，不是模型已读出真实知识边界或内部能力保持的证明；promotion要把无依据断言、有效实体拒答、知识/安全回归及输出预算分验。人工术语失真、judge偏差或业务拒答代价过高时，保留verified-answer/refusal SFT与外部证据，而不把更会说不知道当通用可靠性。<!-- source-family:SF-2026-ARXIV-2603-17504 -->

对 reasoning trajectory，还要区分**答案正确**与**推导模式值得学生模仿**。即使两个 teacher 在同一题集上都给出可验证的正确答案，它们在反复分叉、回退和关键推导步上的分布仍可能不同；student 可以把大量易预测的铺垫 token 学到很低的 loss，却没有改善决定泛化的转换步。因此不宜用训练损失或最终正确率单独给 demonstration 排序，应同时看 teacher–student 配对、轨迹结构与独立 held-out 任务。按分叉形态筛掉冗余探索可能有益，也可能误删真正必要的探索；过滤阈值须在目标任务上验证，不能把某一数学题集的经验固定成通用清洗规则。<!-- source-family:SF-2026-ARXIV-2604-01702 -->

推导的作用还可放进后续训练阶段一起验，而不只比较SFT结束时的答案：先以固定程序先验组织rationale监督，再做结果可验证的RL，分别改变rationale数量与错误比例，检查中间和最终checkpoint。[受限程序先验分支](https://arxiv.org/html/2510.12643v1#S3)中，较少或部分错误rationale后的最终差额小，不抹去SFT阶段的质量差，也不证明推导真假无关、固定pattern是唯一原因或能泛化任意任务。另按entropy选token位置、替换并重续，只测这次fork是否改变答案，不认证原答案正确或解释忠实。程序/schema、教师/人工示例、阶段数据/预算和扰动/续写须共同保存；全部大教师制备、SFT、RL多rollout和诊断分叉均付费。程序支持、阶段迁移或质量失配时保可信可审查推导、直接verified示教与独立阶段outcome，不由最终追平批准可随意污染理由、零标注或普遍推理机制。

<!-- source-family:SF-2025-ARXIV-2510-12643 -->

轨迹是否值得模仿，还须与最终输出协议分别验收：在必须交齐固定字段的任务里，可交叉比较训练target是否包含reasoning与推理时是否开启thinking，同时单列完整parse率、字段误差和内容质量。一个[有限结构化审阅对照](https://arxiv.org/html/2605.20364v1)中，加入reviewer轨迹后出现泄漏、重复和缺字段；训练后关闭thinking只恢复部分模型，另一个模型反而更差，说明解码开关不能代替监督与协议的配对回归。该对照同时改变目标长度与context上限，且reference完全由模型合成，不能据此断言reasoning本身有害或人类评价质量下降。教师生成/合成校验、全部监督tokens、训练与独立parser/内容审查均计费；轨迹或格式不兼容时，保留可信直接report示教、原输出协议和经核验的推导，不让较长解释或一个乘积总分批准任务可靠性。<!-- source-family:SF-2026-ARXIV-2605-20364 -->

轨迹迁移还要对齐可学习的行动接口，而不只对齐任务名称或外层 harness。把代码题包装进相同工具环境、甚至提供 dummy repository，未必让直接生成 patch 的策略学会消息式多步动作；一个条件分支用同一 teacher 的推理与行动片段重新拼接 demonstration，使学生在监督序列中看到部署所需的操作方式。这里同时改变了 reasoning/action 结构，不能把收益唯一归因于轨迹更长，或认为同 harness 就已控制所有任务差异。[受限代码 Agent 对照](https://arxiv.org/html/2602.16819v1)中的 Easy50 是可解子集，混合构造并非所有指标优于单一路线；环境搭建费用也不包括 teacher rollout、筛选、训练与评测。接口转换须保留 teacher、动作 schema、环境观察与独立 held-out outcome，部署接口稳定且 demonstrations 已覆盖时，原普通 SFT 仍更透明；拼接失真、预算不足或迁移退化时，回退经验证的原轨迹，而非继续增加长度。<!-- source-family:SF-2026-ARXIV-2602-16819 -->

接口示教还可以在特化模型之后补回，而不从工具表现下降直接推导能力已被擦除。一条受限分支保留较通用模型的 agentic prefix，把其低效 completion 换成专用 prover 已验证的证明，再用按实际 lemma/retrieval 选择的少量混合轨迹适配特化 checkpoint；验证器只认证该证明，不认证 prefix 的通用工具策略。[Goedel 的有限对照](https://arxiv.org/html/2604.08388v1)确有部分工具调用恢复，但调用/abstain、formal-proof 与通用 benchmark 仍有反退，不能由100条高选择性示例宣布全部能力恢复或证明先前只是抑制。多 epoch、验证、轨迹筛选与训练 tokens 都付费；特定能力移除后的权重内容也不能由有限输出测试判定。接口或旧任务回归时，保留原特化模型、原通用模型或更窄的适配分支，独立验收正确调用与应不调用，不为追总分牺牲原领域能力。<!-- source-family:SF-2026-ARXIV-2604-08388 -->

Teacher的长reasoning也可以不成为模仿目标：从动作前的真实反馈按已声明规则标注当前subgoal，把短stage与同一demonstrated action联合监督；执行时只在环境给出的admissible stage–action候选中比较分数，再由harness提交action。Stage是派生标签，不代替完整history、真实进展或动作权限；若下一步仍只收到action与反馈，不能把本步stage预测当持久状态。[Task-Progress Distillation的受限对照](https://arxiv.org/html/2610.10332v1)在中等示教预算有额外收益，较大预算的action-only均值追平；候选集、标签可预测性与target长度的变化不授stage唯一因果，open-loop局部敏感也不等episode改善。Teacher采集、规则标注、全部监督tokens、每步候选评分与环境执行均计费，较短输出不等低latency或全成本；标签/合法候选不可可靠构造或任务回归时，保留verified action-only、原可审查reasoning示教与独立outcome回归，不由stage文本批准安全。<!-- source-family:SF-2026-ARXIV-2610-10332 -->

当推理时还会附带新示例，SFT 数据不只决定权重学到什么，也决定模型是否继续利用 Context。单题 SFT 在稳定任务、无可用示例时最简单；改成“示例 + 目标”的训练后，若上下文全随机，模型可能主要依赖权重并失去 in-context adaptation；若全是最近邻，又可能只复制邻居标签而不检查目标。一个有条件的分支是在同一 Context 和跨 Context 中混合不同相似度，让模型同时见到“示例能帮助”和“示例不可靠”的情形，再分别测有/无近邻时的效果与盲抄率。它增加相似度度量、构造和推理 token 成本，错误相似度或分布迁移会使训练选择失效；旧单题 SFT 在固定分布和简单目标下仍合理。作者的四个 1B–8B 模型及翻译、Text-to-SQL、语义解析等实验支持该受限对照，最小两层模型的分析不证明所有 LLM 自动学会正确切换。<!-- source-family:SF-2026-ARXIV-2604-01601 -->

## SFT 数据质量比格式整齐更难

既然 CE 会强化目标而不核实目标，数据审查必须先于更复杂的训练目标。先用下面的普通 demonstration 合同建立可信基线，再看成功筛选、工具轨迹与反馈条件各自增加了什么支持、又遗漏了什么。

高质量 demonstration 至少需要检查：

- Instruction 是否可解、信息是否充分。
- Response 是否正确，而不只是流畅。
- Style、verbosity 和格式是否与目标一致。
- Refusal 是否在正确边界触发。
- 多轮上下文与工具结果是否自洽。
- 不同 domains、语言与难度是否平衡。
- Synthetic data 是否经过 verifier 或抽样人工检查。

使用更强模型生成 synthetic demonstrations 可以扩大覆盖，却可能复制 teacher 的错误、偏好和措辞。过滤器与 judge model 也会引入自己的 selection bias。

只保留成功轨迹再做 SFT，在成功标签可靠且行为策略固定时，可以理解为一种保守的 policy improvement，而不只是数据清洗。设行为策略为 \(\pi_0\)，\(Q_0(s,a)\) 是执行动作 \(a\) 后的成功概率，\(V_0(s)\) 是该状态的平均成功概率，则精确成功条件策略为 \(\pi_+(a\mid s)=\pi_0(a\mid s)Q_0(s,a)/V_0(s)\)。在固定转移、最终终止且 occupancy 有限、非终止状态可成功的离散 episodic Markov 问题中，这个分布精确解一个 \(\chi^2\) trust-region 问题：半径由成功轨迹 occupancy 加权的 action-influence \(\operatorname{Var}_{\pi_0}(Q_0)/V_0^2\) 决定；每状态在 \(\pi_+\) 下的一步期望相对 advantage \(A_0(s,\pi_+)/V_0(s)\)、\(\chi^2\) 位移与 action-influence 相等，真实成功概率弱改进，但真实整体相对收益不是这项位移本身。因此它不会靠创造原策略不支持的动作探索，低 influence 时可以几乎不改分布；这不同于保证找到最优策略。<!-- source-family:SF-2026-ARXIV-2601-18175 -->

这项解释属于精确条件分布，不是有限数据、函数逼近或优化后的 SFT 必然改进证书。把连续 return 改成 top-percent 或高阈值 success 也改变目标：更大的 action-influence 只有与真实 reward advantage 足够对齐才有益，幸运的高方差轨迹可能反而被保留。过滤人口、标签目标、base policy、阈值与 held-out outcome 因而应分别检查，新增采样与验证成本仍要支付；标签不可靠或策略几乎不动时，保留经审校 demonstrations、补充可验证探索或调整采样，不用降低 SFT loss 签发部署收益。[精确理论与阈值反侧](https://arxiv.org/html/2601.18175v1)的通用随机转移拟合界还存在正文与证明的 occupancy ratio 方向不一致，故这里不采用该数值界，也不扩写成实训保证。

若只能读取固定离线轨迹，还可把成功筛选后的似然看成期望回报的一个代理，而不是上述精确策略改善的重述。[重要性加权的受限推导](https://arxiv.org/html/2507.12856v1#S3)要求行为分布覆盖目标策略的轨迹；在非负奖励下，对重要性比率作对数下界，二元奖励才将优化集中到成功样本。条件化成功集改变归一化，代理目标不是回报本身。辅助分布靠近当前策略可收紧局部界，却会在它远离行为分布时增加权重估计难度。作者的语言模型实验还近似行为分布并裁剪权重；采集、成功筛选和额外似然评估都要付费，不能从有限样本的加权损失推导无偏回报、稳定改善或等价在线 RL。<!-- source-family:SF-2025-ARXIV-2507-12856 -->

结构化 trace 还可以把正确中间结果被后续探索覆写作为训练问题，而不只优化最终答案。[一个受限分阶段重写分支](https://arxiv.org/html/2602.22508v1)让 teacher 在知道 gold 的条件下合成五阶段轨迹，或先独立解题、再结合 student 的正确/错误尝试重写，随后做 SFT 与 outcome-F1 GRPO。它模拟“监测→纠正→验证”的可见行为，不是线上自主产生诊断，也不是 process reward；同一强模型兼任 teacher/judge 时，阶段遵从和行为标签更不能证明内部 human-like cognition。raw-teacher/rejection 对照沿用相同 SFT+GRPO，支持结构与未改写轨迹之间的局部折中，却没有匹配 teacher preparation 的总预算；部分 raw-teacher accuracy 更高、MBT 单项 accuracy 或 degeneration 仍退步，不能只按漂亮格式或零重复宣传排序。行为指标的 correct/incorrect 条件人口、gold 权限、teacher/student 配对、改写与 judge 费用必须保留；稳定性或 held-out outcome 回归时，回退经验证的原轨迹、correct-only demonstrations 与普通 outcome 训练，不由自我纠错文字签发推导可信性。<!-- source-family:SF-2026-ARXIV-2602-22508 -->

纠错示教还可从同一训练过程的不同checkpoint采集：保同题早期错误与后期正确、且工具使用不同的轨迹，再由reconciliation生成监督，接回后续SFT/RL。[Ophiuchus的通用训练分支](https://arxiv.org/html/2512.14157v1#S3)利用的是跨快照的对照，不是同一线上轨迹自主反思；“存在两个不同工具步骤”亦不自动证明整个序列发生了有效纠错。可索引重读旧mask/crop只是消费接口，observation不计loss和最终答对都不能认证工具结果真实或该调用必要。应共同保存题目/原观察、两checkpoint、正误标签、完整调用与返回索引、重整producer及后续更新范围，另验未见题和工具反退。冷启动、全部快照rollout/筛选、teacher重整、额外SFT/RL、分割工具与独立回归均计费；轨迹配对、标签或净质量失配时，保可信原示教、普通success-only数据和真实工具核验，不由跨版本wrong→right、tool bonus或可读纠错批准在线自修复、通用因果与领域安全。<!-- source-family:SF-2025-ARXIV-2512-14157 -->

Tool-use SFT 还需要显式保存 decomposition 与 environment transition。把一条多步任务压成最终正确答案，会让模型学不到何时调用、如何消费 observation、哪些子任务可并行，以及 compose 失败怎样恢复。更完整的 demonstration contract 是：

```text
task and tool schema
→ dependency-aware subproblem plan
→ typed call / observation transitions
→ composition and final outcome
→ verifier evidence
```

分解可以降低复杂依赖的 lazy reasoning，却会在简单或强耦合任务上制造额外步骤、teacher leakage 与并行 side effect。SFT 负责模仿被验证的 decomposition；RL 的 entropy/process reward 只能作为补充，不能把多样性当 correctness。

视觉工具示教还可以先在离线缓存的crop/display/scale结果上训练调用与消费，再进入真实rollout：纯文推理、cached-tool SFT与带工具奖励的RL是不同支持人口，不能只称一次通用tool训练。[ViRC的受限分支](https://arxiv.org/html/2512.14654v1#S3)按命题组和对象区域制备单元，训练截取prefix并提供目标工具类型；这是制标权限，不是部署已知缺少哪条视觉证据。冻结vision/projector和mask掉observation loss都不保证返回图正确，最长正负路径及大模型judge也不能把单元认证成真实认知或普遍最小推理单位。应绑定原图/区域坐标、prefix与工具标签来源、缓存producer/版本、可监督token和各stage策略，分验会调用、会读证据与最终答案；去视觉reward后可直接猜答，支持检查目标捷径而非自动授因果faithfulness。全部teacher/路径筛选、cached views、三阶段训练/rollout与judge、部署工具和独立视觉回归均计费；缓存支持、标签或质量失配时，保原图/真实调用、可信直接示教与普通SFT，不由格式/匹配工具bonus批准有效证据、认知理论和免费视觉推理。<!-- source-family:SF-2025-ARXIV-2512-14654 -->

监督还可训练模型怎样消费一个可错的外部分析结果，而不只模仿工具调用或把结果直接当答案：将当前观测表、变量标识与既有算法提出的结构一起放进输入，以已知生成过程的目标结构作输出监督；名字重分配和列序扰动改变语义线索与数据位置，却须同步维护数据、候选结构和目标标识。[CARE的受限图融合分支](https://arxiv.org/html/2511.16016v1#S5)由此让语言先验与外部候选在同一任务输入中相遇，训练后的模型再消费相同角色的字段。GT图是训练标签，不是部署额外证据；算法输出也不是对任意生成过程都充分的统计量，监督拟合不能自行证明模型已学会依据当前数据纠正算法，或形成正确Bayesian posterior。

这类训练须把“新观测样本”“新变量命名”和“新生成结构”分别验收：在同一GT图上重新采样测试，仍可奖励记住图模板而不是读取本次观测；原小图/名字扰动对照不批准跨图一般因果识别，部分原名任务也不胜未适配模型。隐藏变量删除还可能改变边的因果语义，未闭合marginal graph/潜在混杂与算法边类型前，不把该增强分支当通用缺变量recipe；开放文本的judge边解析也不能替代结构与干预真值。原数据采样/全部传统算法、同步扰动和GT制备、LoRA/长输入前向、图输出解析/判分与独立新图回归均付费，小模型局部高F1不等全链更省。数据/名字/图身份错配、外部证据不可信或新结构回归不足时，保原算法与可核边集合、普通verified SFT和明确Unknown，不让参数中的语义常识静默覆盖当前统计支持。<!-- source-family:SF-2025-ARXIV-2511-16016 -->

当目标是调用模型不熟悉的库时，检索到正确 API 文档只提供知识暴露，不保证模型会组合出可执行程序。可以从 API 规格生成初始示例，记录样本由哪些规格或既有样本合成的有向无环图，交替组合样本、改写任务，并用语法、执行与语义检查裁剪图，再把保留的调用行为作为 SFT demonstrations；图边记录生成来源，不是程序调用的执行依赖。它补的是调用策略，而不是让文档本身取得答案权威。图生成、执行与 teacher/judge 成本，以及错误过滤造成的选择偏差都应计入训练数据合同。[受限新公开库对照](https://arxiv.org/html/2603.15159v1)支持这条课程分支，却没有证明真实私有库无泄漏、所有 RAG 都被取代或通用代码能力不退化；可执行参考与独立 held-out 任务仍需保留。库状态不稳定、judge 不可靠或通用能力回归时，回退经人审的调用 demonstrations、文档检索与固定测试，而不由训练 pass rate 认证接口掌握。<!-- source-family:SF-2026-ARXIV-2603-15159 -->

示教人口还可以围绕当前模型的具体混淆构造，而不只增加随机相似样本：从已知标签下的错分提出易混类别，再检索近似正图与负图，用负图对anchor标签及自身标签的teacher-forced概率接近程度筛候选，最后把多图及各自标签放入同一instruction，以普通CE联合监督。[受限C2FT对照](https://arxiv.org/html/2606.25034v1#S3.SS3.SSS2)改变的是谁和谁一起被看见，不是已核的embedding repulsion或InfoNCE，也不让概率接近认证真负例、客观风险或独立正确性；两项概率都低也可能通过。模型快照、label/rubric、分词与评分模板、anchor/正负角色和刷新人口须共同绑定，换模型或政策后不能沿用‘hard’身份。随机图序与混合单图样本可限制位置/多答案捷径，但组合消融不分离teacher-forcing、shuffle与配比各自因果；跨图attention只是允许比较，不证明已关注真实风险区域。全部错例采集/双标签求分、检索、额外多图tokens、全参数训练与普通/困难良性和旧能力回归都计费，整体安全均分也可掩盖公开子项与通用任务退步。标签、混淆资格或保持能力失配时，保可信单图示教、较简单混合采样与独立人工/行为审核，不由多图可辨识或低CE签发政策真值和部署安全。
<!-- source-family:SF-2026-ARXIV-2606-25034 -->

若训练输入先被另一个模型压成摘要，监督合同还要说明目标究竟要求“依据这份视图回答”，还是有意蒸馏视图之外的知识，不能静默混成同一种SFT。前一种任务中，原完整目标可能仍含摘要遗漏的细节，继续奖励逐字复现就会把有依据的提取与猜测补全混在一起；一个[受限交互意图分支](https://arxiv.org/html/2509.12423v1)先生成screen/action摘要、去掉推测项，再按摘要支持的信息改写聚合阶段的目标。这里改变的是派生输入与target的配对，不是恢复了用户真实意图：模型清洗仍会错删，精确率提高可伴召回下降，摘要中已经丢掉的真信息也不会因删标签而回来。应同时保留原观察、摘要producer、原目标/改写目标及其支持关系，分别检查摘要漏失、后段遗漏和无依据新增；需要下一交互才能产生的摘要还须绑定可见时点，不能冒充past-only部署。逐交互摘要、标签改写/人审、聚合器训练与完整session消费都计费；原信息或target资格不足时，回读较完整输入、使用经核的较窄目标或暂不接纳该样本，而不是把更短视图、更干净文本或较小模型自行签成无幻觉和净省费。

<!-- source-family:SF-2025-ARXIV-2509-12423 -->

### 离线 Feedback 可以先编译成显式 Goal Conditioning

把 scalar score 或 categorical feedback 直接当作在线 reward，适合模型仍在环境中探索、反馈与当前 action 严格对齐的场景；已有离线样本只带粗粒度反馈时，这条路径会虚构不存在的 rollout state。一个更保守的分支，是把反馈一次性量化为显式 natural-language goal，把训练样本组织成 `(input, goal) → output`，并在推理时同样给出目标条件。threshold 决定从反馈中产生哪些 goal，以及哪些 sample-goal pair 可用于训练；beyond-threshold 的配对还允许同一输出服务多个可满足目标。此时 feedback converter 拥有目标解释与配对版本，SFT 只学习条件化 token distribution；它不是 reward model，也不拥有在线策略更新。

这种编译让粗反馈可进入可审计的条件监督流水线，却会把阈值误差、标签偏差、错误 goal 解释和重复配对固化进训练集；推理目标与训练目标不一致时也会产生新的 distribution shift。goal state 不稳定、反馈语义含混或条件化能力回归失败时，应回退普通 SFT、人工清洗或只保留可信 goal。现有证据只支持作者离线反馈数据、目标构造和阈值设置，不能证明自然语言目标等于真实用户意图，也不能外推为在线 RL。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-16345:start -->
离线反馈进入 SFT 前，可以成为带版本和阈值的显式 goal；训练与推理共享 goal-conditioned interface，sample-goal admission 只是构造这种监督的一部分，而不是主机制或逐步 reward。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-16345:end -->

### Demonstration 可以由当前失败轨迹反向生成

静态 teacher demonstrations 在任务分布稳定时简单，却常常没有覆盖当前 Agent 真正失败的位置。Hindsight Hint
Distillation 先保存当前 policy 的失败 rollout，再由独立 hint generator 针对失败点提出提示，验证加入提示后的成功轨迹后
才进入 SFT。这样把数据生成从一次离线采样改成 failure-conditioned 闭环，但 hint、judge 和 Agent 可能共享错误，成功也
可能来自答案泄漏。因而 rollout、hint、修复轨迹与 verifier revision 必须分别保存；无法独立验证时回退原始人工示范或
只保留失败样本用于评测。现有证据限 SWE-bench、OpenHands 与作者受测模型。

<!-- source-family:SF-2026-ARXIV-2605-11556 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12741:start -->
Rare-success 阶段还需要管理派生经验的生命周期，而不只是生成一次 demonstration。失败 trajectory 先保留 raw provenance；局部 reflection 只诊断本次 failure；跨 step playbook 再把可复用 lesson 保存为 derived state，并用 helpful/harmful evidence、staleness 与 pruning 控制保留。Self-teacher 可以读取这些状态产生 token-level target，但 playbook 不是环境事实，也不拥有样本 admission；当真实成功样本增多或派生策略开始失真时，应切换到 GRPO 或 verified SFT，避免让旧 lesson 自我强化。

它以更密集监督换 reflection hallucination、跨步 poisoning、stale lesson 与参数化后难删除等风险。无法验证 lesson、需要用户级删除或任务后果很高时，应回退 raw trace、外部 memory 和人工 review。exact-v1 只支持 Qwen3-4B/30B 与四个 continual-learning tasks 的 early rare-success regime；其中 GRPO 对照并非等 rollout budget，后期收益也不单调。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-12741:end -->

## 当普通示范不足以定义目标时

普通 response-only CE 同时默认了可见输入、目标表示和标签含义。下面按“条件接口→数值与结构读出→分布形状→推导及辅助表示”展开替代分支：先问哪项默认前提失效，再改对应目标；不能仅因新 loss 更精细，就把它用于没有这些约束的任务。

### 条件接口能表达规则，却不取得规则权威

把长policy移入参数时，监督人口还应按义务类型拆开：事实记忆、行为要求与简单/复杂条件不必都用同一种QA扩写，可先安排相应继续预训，再用指令示范连接实际任务；policy ID只作回忆/路由cue，不取得授权。[一项受限policy内化研究](https://arxiv.org/html/2510.11588v1#S3)显示referral、替代和override仍弱，更多SFT甚至会损某些规则，不能从较短输入宣布动态规则已可靠执行。训练时的规则版本与来源、合成类别/预算、CPT/SFT阶段和外置当前override应分别保存；撤销、有效期和优先级仍交可信运行时，不由旧权重自行裁定。全部teacher/合成、继续训练、SFT与新旧规则回归都计费，context压缩不是生命周期净省费。规则更新、条件覆盖或独立遵从失配时，保留原显式policy上下文、检索及确定性门禁，不用参数记住规则替代最新权限与执行验收。

<!-- source-family:SF-2025-ARXIV-2510-11588 -->

把离散新事实写入权重时，还应把“能复述前提”“能给出所问结论”“后续更新后仍可取用”与“原能力仍在”分开验收。[受限的顺序写入对照](https://arxiv.org/html/2607.11020v1#S3)在人工事实与指定模型族中发现，重复同一句可提高复述，却不替代多样问法覆盖所带来的可用性；示教中写出推论结论并非已证必要条件。后来写入又可让旧问转向新事实。忘答事实仍有 statement log-probability lift，只证明这份局部迹未回到原先水平，不证明完整语义被无损存储、唯一故障就是内部寻址，或更换上下文已经读出了旧权重。应共同保存原句与训练人口、严格结论/宽松蕴含两套评分、逐次 write/merge、独立旧问及原能力；把真事实重新放进 prompt 是外部补证，不是参数自检。冻结原 teacher 可在受测配方中保住更多原能力，但仍丢失相当旧事实，不能把分布稳定当永久可达；局部梯度能预测下一步，也未因此控制长序列遗忘，较大干预不自动更好。全部合成、teacher 与训练/合并、逐次读回和能力回归均付费，“能力损失小”不等更新免费。单模型族、人工事实、调参/截断及小组合任务不否定一般预训练或技能学习；需要随时取回、组合或纠错的事实仍保外部canonical copy与显式上下文/检索，失配时停增量写入、回退原checkpoint，不由复述分、logp迹或保能力认证长期记忆与授权。

<!-- source-family:SF-2026-ARXIV-2607-11020 -->

为了判断一批事实型示范改变了什么，先固定基座、回答匹配规则和同类问题的示例来源，在有限的贪心和重复采样中记录哪些答案能被观测到。未观测到只描述这一探针的预算与设置，不能确定基座未见过该事实。[SliCK 的受限问答对照](https://arxiv.org/html/2405.05904v1#S3)先固定训练集大小改变两类样本配比，再固定已观测到的子集，对照加入或移除其余样本。早停时后者的差异较小，继续训练后差异增大，说明在该封闭问答任务中，仅比较同规模混合无法区分已观测例减少与后期拟合。采样、标注和多检查点回读要计费；维护独立的新旧问题测试与可更新的事实来源，混合失配时回退到已验证的配方或显式检索。<!-- source-family:SF-2024-ARXIV-2405-05904 -->

拒绝示范还可能同时奖励与风险无关的措辞：普通活动、求助形式与真正有害意图共同出现时，条件最大似然不会自行标明哪部分应触发拒绝。通用良性 instruction 数据在分布接近时仍是便宜基线；更窄的补充分支从同一 harmful 示范中剥离显式有害意图、保留无害活动与话语结构，经外部模型及必要审核产生可回答的配对监督，再与原 refusal targets 混合。它试图分开风险意图与邻近良性语境，不是移除原安全示范或删除一个已证唯一的内部拒绝方向。末 token hidden-state 相似度与改写后的拒绝变化，只能作为关联线索，不能充当因果或安全证书。<!-- source-family:SF-2026-ARXIV-2603-11388 -->

这条分支增加生成、意图审核、配比选择与训练/回归成本，过滤器仍可能漏掉隐含风险或过度清洗语境。[有限原证](https://arxiv.org/html/2603.11388v1#S5)中的248条 matched data 与约22000条通用数据并非等训练预算，规则关键词测得的拒绝和攻击成功率也不等于语义安全或有用回答：部分 benign 拒绝低于通用数据训练，却仍高于原模型，harmful 成功率同时上升。应分别检验合法请求响应、真实 harmful completion、通用能力及构造/训练总费用，不把平均 trade-off 当成 Pareto 改善或发布许可。语境匹配、审核或独立行为回归不可靠时，保留已核验的普通 demonstration、保守配比和[第72章的独立安全验收](../part-06-ai-infrastructure/72-security.md)，不让外部模型的肯定回答替代安全判断。

通用安全混入还可能漏掉适配数据中的语境捷径。另一条[同预算数据分支](https://arxiv.org/html/2610.21633v1)保留良性示范的 aligned answer，只给其中一部分加入从适配数据抽出的前置情境，用“相似语境、不同请求目标”的配对削弱共现线索。它不改变原窄任务目标，更不删除有害能力；实际域内坏请求仍可能得到坏答案。搬运语境不能改变原请求含义，个人信息也须先处理；默认、语境触发、真正域内请求、回答连贯性与良性效用应分别验收，不能忽略只对连贯回答计分的分母。筛选、隐私处理及训练全计费，未知触发器或跨模型效果未证时，保留原安全监督、普通 replay 和独立发布检查。<!-- source-family:SF-2026-ARXIV-2610-21633 -->

### 数值距离与不完整标签的事件目标

数值误差有距离，区间标签又只观测到一个事件；它们分别改变“错到哪里”的几何与“实际观察到什么”的似然，不能混成同一种加权 CE。

保留原词表CE时，还可以为数字token加一条有距离结构的辅助目标，而不把所有错数字看成同等类别错误：只在gold为数字的位置，将数字子词表内概率重新归一，利用数值RBF kernel衡量它与one-hot目标的分布距离，再对两者之差r加入图Laplacian二次项rᵀLr。[受限SMMD分支](https://arxiv.org/html/2606.27731v1#S3)平滑的是预测残差而非直接平滑正确target，因此预测等于target时辅助项仍可为零；full-vocabulary CE继续约束原输出。这个局部token数轴却不自动理解负号、小数、位值或单位，digit-only与千种数字token的支持也不同，更高confidence不能代校准或算术正确性。有限算术/clock/视觉回归并非全胜，smooth-only有时更好；辅助矩阵、LoRA训练、验证选点和内存增长均付费，局部百分比overhead不等全部代价或推理加速。数值支持、语义质量或预算不合时，保普通CE、可信数值head或显式执行检查，不让距离loss批准通用数学推理。<!-- source-family:SF-2026-ARXIV-2606-27731 -->

最大似然也不要求把不完整的观察捏成一个精确答案：当标签只给出四舍五入区间、上下界或timeout时，可先声明数值support、分辨率和固定宽度有序digit-token表示，再最小化兼容集合A的负对数概率`−log ∑_{k∈A}p(k|x)`。这仍训练原backbone与已有数字token，却是在受限归一化的数值分布上拟合事件，不是普通自由文本CE或强行把区间中心当真值。[受限边界边缘化分支](https://arxiv.org/html/2611.02461v1#S4)把区间分成完整prefix子树，利用任意suffix总概率为1，只求上下界路径即可汇总事件质量与gradient；单点才退化为完整序列NLL。Log-domain归并、明确端点规则及一致的prefix概率仍要实现，精确算术恒等不消除有限精度误差；局部digit未受监督也不隔离共享参数。观察只能辨别哪些bin质量、报告是否条件可忽略，决定可学到什么，不能由边界loss补出未观察真值。转换、边界路径前反向及独立质量回归均计费，当前重复prompt的实现也可能比单label CE更慢；支持、报告机制或净预算不合时，保可信精确标签、明确reporting模型或独立数值head，不从无需枚举百万值批准全面校准与免费训练。<!-- source-family:SF-2026-ARXIV-2611-02461 -->

### 同一目标的多模板梯度与反馈条件

同一 example 的多种 prompt formulation 也可以先各算一份梯度，再决定怎样交给 optimizer，而不只把更多改写混入 CE batch。直接平均会合并逐坐标相反的更新；一条[受限梯度聚合分支](https://arxiv.org/html/2610.37683v1)将 per-template 梯度堆成矩阵，用 TIES 的 trim、符号选择与同号平均替代普通均值，或先按 DARE 随机丢弃并对保留坐标除以 1−p，再作符号聚合。它改变更新的聚合规则，不是更换最终输出类型；按参数维分片减少每卡驻留，却使每 rank 的 top-k 只是全局 top-k 的近似。省去的是 TIES 最后额外的 λ 缩放，不是取消 DARE 的 survivor rescale；完整梯度矩阵、额外 backward 与聚合仍须计费。

聚合后的稳定性也要分开读：同一 example 跨模板的 local variance，与各模板平均分的 global 差距并不相同，稳定答错更不能算鲁棒。上述小模型 full-FT 中的局部方差改善未保证全局或 accuracy 同升，两种8B LoRA设置又没有同样优势；模型规模和参数化同时变化，不能把反侧唯一归因于 LoRA。各方法同 base examples 的一 epoch 仍不等 optimizer steps/compute，梯度方法的 LR/trim 又未独立等量调参。模板、梯度聚合、参数化与实际预算应共同保存，在未见任务分别验正确率和局部/全局敏感性；没有稳定净收益时，普通随机混合 CE、较少模板或原适配路径仍合理，不由较低局部方差批准开放生成鲁棒性。
<!-- source-family:SF-2026-ARXIV-2610-37683 -->

监督条件也可以包含回答之后才观察到的文字反馈，而不只复制被选中的好答案：从同一问题下的原回答与真实取得的评价构造条件样本，让生成器学习“收到这类反馈的回答分布”，部署时再给定希望收到的正向评价来提出回答。一个[受限反馈条件分支](https://arxiv.org/html/2509.22638v1)把这条MLE解释为按反馈边缘加权的forward-KL拟合；该联系只在相应反馈支持与可实现、优化条件下成立，不把任意训练外正面措辞变成精确posterior或正确性证书。在线时，期望反馈用于采样，随后重新取得的实际反馈才作为训练条件，不能把希望得到的评价冒充已经得到的标签。优化器不直接消费scalar也不等整个管线无scalar筛选或judge费用，AI文字反馈仍可能继承错误，局部任务和条件池选择亦会退步。原候选生成与筛选、反馈取得、离线适配、全部在线采样/更新及独立回归都计费；条件支持不足、反馈失真或净质量回归时，保留可信demonstrations、普通verified CE与独立outcome检查，不由语言条件或自举循环自行批准忠实、安全或无hacking。

<!-- source-family:SF-2025-ARXIV-2509-22638 -->

### 结构化读出必须先声明输出语义

若下游监督对象本来就是结构化事件序列，也不必把每条日志都改写成自然语言再沿用词表生成头：可以为活动ID重训输入embedding、为数值特征增加投影，让预训练backbone消费这些向量，再以独立分类与标量回归head读取同一位置；这是一条监督适配的替代接口，不是普通response-only SFT在原词表上的同一目标。[受限流程序列对照](https://arxiv.org/html/2509.03161v1)比较冻结、局部解冻与LoRA，新增输入/输出层在各分支仍须训练，冻结基座不免全前向和到接口的梯度成本。事件字段、时间可见边界、候选活动集合、输入融合与各head/loss应共同保存，不能用已完成流程的未来variant限定在线候选，也不能由next-activity准确率代替remaining-time误差或未实现的suffix生成。直接表示可能缩短叙事输入，却没有免费继承语言模型原语义；原生小序列模型在部分任务仍更好，不同搜索预算和报告的训练/验证时长也不认证推理加速。接口训练、候选构造、全部适配与逐任务回归均计费；数据较少、数值目标失配或净收益不合适时，保留原小模型、可信叙事/结构表示和独立任务head，不让少量可训练参数或一个总分签发通用流程理解。
<!-- source-family:SF-2025-ARXIV-2509-03161 -->

新增离散ID后，还须分别验收“ID连到哪些语义”“能否把中间理由写成文字”与“最终目标能否正确解码”，不能由有语言先验就默认CoT可直接迁移。一条[有限监督接口](https://arxiv.org/html/2606.14142v1#S5)先把ID与描述配对，再单独预训一枚插入文本的pause embedding，将它移入任务checkpoint，并在目标ID前放固定pause位置、只监督目标ID。这样的额外位置可供模型读取上下文，却不是已验证的自然语义推理步骤，也不等递归hidden-state展开；literal prefix与自产文字rationale的计算预算须分账。诊断中受限选项的logit仍可读而自由输出格式已退，故格式失败不直接证明知识丢失；反过来，能解粗类别也不认证精确ID语义或真实意图。词表/ID映射、各阶段可训练参数、metadata与teacher理由来源、pause位置和loss mask共同定义适配身份，全部制备、训练、prefill与任务回归均付费。桥接、原语言能力或净预算不合时，保普通target-only SFT、可信结构接口与经独立验收的显式推理，不由更少可见reasoning tokens批准通用推理或无遗忘。
<!-- source-family:SF-2026-ARXIV-2606-14142 -->

离散ID能被解码之后，还须检查监督中的哪些关系覆盖了目标，而不把所有正确预测都叫泛化。可由训练日志的一跳transition构造固定候选集，将目标落入/未落入该集的用户分开验收；这是受限覆盖代理，不是内部记忆真值。若未覆盖人口持续较差，一条[关系监督分支](https://arxiv.org/html/2606.17276v1#S4)保留next-item目标，并联合生成窗口内共购邻居与描述相似邻居，让额外关系进入参数，而不是部署时直接拼入候选。应保存邻居来源、窗口/截断、排除测试target的可见边界、各任务样本与loss权重，并分别检验覆盖组与非覆盖组、合法ID和原任务；随机邻居可使质量反退，明确删除一跳邻接也会损害仍有用的关系，故降低该代理并非训练目标本身。关系制备、embedding/ID、额外token与调参、beam解码和独立回归均付费，同epoch不等同预算。关系或分群失配时，保普通target-only监督、可信邻接与原ID映射，不由局部相对增益批准未知意图、通用泛化或‘去记忆’。<!-- source-family:SF-2026-ARXIV-2606-17276 -->

当下游标签读取的是模型预测而非原输入，适配还须保留这个中间预测的监督身份：冻结encoder、训练decoder和任务head时，可以在分类目标之外继续拟合未来信号，并给带稀有事件标签的时段较高预测误差权重，避免平均预测质量掩掉下游所需的变化。[这条受限联合监督分支](https://arxiv.org/html/2511.03149v1)还可按历史context检索已经观测到的后续horizon，与当前预测学习混合；训练target可用真实未来，部署却只能消费当时已可见的历史，二者不能混为泄漏或免费真值。未更新目标域参数也不等没有目标域观测，检索库、channel/尺度、窗口与horizon时钟须随checkpoint和loss权重共同保存；学得gate不保证坏检索自动回退，原有限对照已有检索与异常加权的反退。应分别验中间预测、下游标签、独立时间切片和原能力，而不用一个VUS-PR或示例轨迹批准概率校准、任意domain drift或真实预警deadline。全部标签制备、encoder前向、decoder/融合训练、建库驻留查询及独立回归均付费；历史可见性、稀有标签或净质量失配时，保留无检索预测、较弱辅助项与独立任务head，不由冻结encoder或更敏感的预测签发无损、净省费和故障预防保证。

<!-- source-family:SF-2025-ARXIV-2511-03149 -->

### 黑盒条件下，修正器与参考调用分别计费

没有基座内部更新权限时，监督适配还可以只发生在输出侧，而不假定能插入LoRA或回传原模型梯度。[一条受限黑盒分支](https://arxiv.org/html/2606.14222v1#S3)以当前输入和基座预测训练外部残差修正器，只在未来标签真正到达后形成snapshot；上一周期修正器在同输入上的输出可作稳定锚点，历史误差又可调修正器的消费权重与锚点强度。这两种权重分别控制当前输出和后续学习，经验softgate不是校准过的Bayesian精度，也不保证修正永不损伤基座。须共同保存基座/API版本、预测horizon、标签到达时钟、buffer、prior副本及gate状态；没有真实标签时不自行生成更新事实。完整API前向、历史驻留、暖启动、周期训练和逐任务回归均计费，周期平均开销不签发更新时刻的deadline。标签、prior或净质量不可靠时，冻结外部更新、回退原预测与独立验证，不由小adapter、有限regret类比或低均方误差批准一般生成能力和无遗忘。
<!-- source-family:SF-2026-ARXIV-2606-14222 -->

黑盒适配也可以先替代训练中的部分参考调用，而不替代部署时的基座：用少量真实API返回训练logit surrogate，让小proxy在原标签监督下消费这份近似修正项；不确定度只提出哪些输入应另付真实查询。[受限GP辅助分支](https://arxiv.org/html/2511.10210v1)在推理时仍组合真实基座与适配前后的小模型差额，因此训练调用少不等线上免API或单模型执行。Surrogate的方差依赖特征、核、噪声与输出坐标，不是实际误差/正确率的证书；筛样、方差聚合与分位阈值未闭时，不由“top百分比”补成严格调用预算。应保存API/词表与返回token支持、制样/重查人口、surrogate及未调/已调proxy、训练与推理混合尺度，另验真实标签和未见输入；有限top-logprobs接口不能默认提供全词表rawlogits，近似更像target也不保证最终更准。全部小模型筛选、API制样/重查、GP拟合与阈值搜索、proxy训练、部署各支和独立质量回归都计费。支持、漂移或净质量费用失配时，保真实参考/较宽查询预算、原proxy-tuning或直接基座，不由局部平均分和训练API比例批准通用黑盒适配、无损及完整服务净降费。

<!-- source-family:SF-2025-ARXIV-2511-10210 -->

任务适配后的能力修复还可以读取同一基座上的activation差额，而不为每个新checkpoint重新生成带标签修复集：以少量无标签通用prompts分别读取基座与task-tuned模型，将相对差的方向和log-magnitude输入HyperNet，一次生成带gate的ladder residual side network。[HyperRepair的受限分支](https://arxiv.org/html/2610.41147v1)由此把fingerprint、修复器生成与逐输入消费分开；RSN不是LoRA，生成一次也不等每个输入均有独立修复判断，基座身份与fingerprint人口必须随产物保存。

所测两组7/8B基座分别训练，以9个source RSN及域划分检验迁移，150个无标签prompts亦是校准成本。平均恢复93.4%基座表现不等所有能力恢复，gate始终打开会伤任务域，固定模板也可更差。source修复器训练、HyperNet、双模型fingerprint与每token的RSN均付费；基座、人口或双侧质量不合时，保留原checkpoint、已验修复器与逐域回归，不由平均恢复率批准任意任务无遗忘。<!-- source-family:SF-2026-ARXIV-2610-41147 -->

### 概率形状与序列分布不是正确性标签

从可信预训练先验出发的轻量适配，也可能有意削弱极端错配样本的监督：冻结CLIP两侧encoder、只训连续prompt时，可把已有类别概率再做一次softmax后计算交叉熵。第二层normalization的Jacobian会压小接近one-hot预测的logit梯度，即使该预测与训练标签不符；它依靠“此处prior常比噪声标签可靠”的条件，不是在识别真实错标。[必要梯度与反侧](https://arxiv.org/html/2605.00591v1)只支持受测分类/人工噪声，logit梯度不等完整参数更新界，也不授任意LVLM或从头训练鲁棒性。额外normalization、先验与clean held-out校验仍计费；prior偏误、真实新类被压制或质量回归时，保留普通CE、可信标签清洗、原zero-shot/冻结checkpoint，而非把梯度消失一律当优点。<!-- source-family:SF-2026-ARXIV-2605-00591 -->

若希望SFT保留更多可采样路径，可把训练的logit温度与困难token权重分开：先对缩温分布作带β系数的CE，再以未缩温GT概率计算focal梯度系数，并将该系数detach后乘入loss。这样保留的是one-hot标签下指定的梯度形状，不等于对缩温概率直接乘focal项，也不同于部署改temperature。[Tempered Focal的受限对照](https://arxiv.org/html/2605.00195v1)中，低概率不认证稀有但正确的模式，目标亦非proper概率拟合；更高多样性或Pass@k可伴平均正确率下降，没有证明后续RL必受益。超参、完整训练和多样性/质量/安全回归均付费，数据噪声或能力保留不合格时，保留普通verified CE、原checkpoint与独立采样选型，不让更宽分布代签正确性。<!-- source-family:SF-2026-ARXIV-2605-00195 -->

保留输出分布还可直接改变demonstration的组织：同task多个输出随机排列，训练只对各output和terminal计loss；drop掉description时让首个输出只作条件、不计其预测loss，使后续样本从已有实例推断分布。[Spectrum Tuning的受限分支](https://arxiv.org/html/2510.06084v1#S3)学习的是声明任务/样本人口下的条件续写，不由exchangeable假设和有限CE取得真实用户偏好或完整posterior。模板、顺序、drop规则、END与长度上限共同定义监督接口；起点是PT与少量格式embedding，不是在原IT安全能力上无损追加。应分开valid mass、有效集合内的分布匹配、固定预算的unique valid yield与指令服从/安全，不能让只对valid归一的低JS掩掉无效输出，较多不同答案也不等事实覆盖。数据治理/多输出训练、模板、全部采样与验证/去重、人评和原能力/安全回归均费；支持、格式或安全不合时，保PT/IT各自明确用途、固定prompt及独立guard/人工，不由elicitation、多样性或校准分数批准通用指令、隐私与行动权限。

<!-- source-family:SF-2025-ARXIV-2510-06084 -->

条件最大似然适合复现经核验的 demonstration，但每步 teacher-forced likelihood 不直接度量模型自己续写后的序列分布。若没有可靠 outcome verifier，可以进入另一条 rollout 辅助适配分支：冻结一份 feature network，把各给定 prefix 下模型续写的平均特征，与参考 completion 的特征矩匹配。相应奖励既拉近 sample 与 reference，也以其他模型 samples 的相似项制约只向一个模式聚拢；这是改变监督对象，不是把 CE 换一种等价计算，更不是让 frozen hidden features 取得正确性权限。[EBFT 的受限目标与对照](https://arxiv.org/html/2603.12248v1)只在足够丰富、均值能识别分布的 feature 条件下连接完整分布校准；实际有限表示、短 rollout 与 reference 人口仍可能漏掉事实或有效模式，CE 和独立任务验收应分别保留。<!-- source-family:SF-2026-ARXIV-2603-12248 -->

这一奖励构造还要求具体采样依赖可见：其他 sample 的 reward 若通过两两相似项含有当前 sample，仅从 reward 均值中去掉当前条目，仍不是与当前样本独立的 leave-one-out baseline；须连其他项内这份贡献也排除，并按剩余样本重新归一；原修正版要求同一 prefix 下条件独立采样数 n>2，再核对实际梯度。该固定 feature 下的估计条件不能自动传给同批 whitening、偏置权重或 clipped/normalized 实现。[第33章](./33-grpo.md)仍拥有通用 policy-gradient 与 baseline 的分责。多个 nested prefixes 可共享原序列计算并批量抽取特征，但各短续写只能看自己的已给 prefix/采样历史；它不使整个部署轨迹变成已匹配人口。冻结网络、rollout、特征与统计求值、参考制备和调参均付费，作者部分任务仍弱于基线且每步比 SFT 慢；特征支持失配、行为回归或总预算不合算时，保留普通 verified CE、可靠 outcome 更新或原 checkpoint，不以更低特征 loss 自签忠实和无损。

### 从输入控制到潜在中间目标

更新权限还可以进一步收窄到输入接口，而非 response 上的全部适配参数：在多份 concept definition 中把概念名替换为 special token，冻结模型及其他 embedding，仅用普通 LM cross-entropy 学习这个 token 的 input embedding。它尝试把定义条件压成一个可调用的行为入口，仍支付全模型前向和到输入的反向传播；定义来源、tokenizer、embedding 与冻结 checkpoint 必须共同标识。它不是新事实的存储证书，也不等同普通 response SFT。[Concept Tokens 的局部对照](https://arxiv.org/html/2601.04465v1)中，否定控制主要增加 abstention，正确率与 precision 反而下降；单定义 lossless 或一般组合能力未证明。接口控制、事实质量与校准须分别验收，压缩不可靠时保留显式定义 context 和原 verified SFT。<!-- source-family:SF-2026-ARXIV-2601-04465 -->

同一冻结基座的输入软接口还须区分“更新哪些参数”与“沿什么监督路径更新”：对已知事实/幻觉答案，可在错误target的负CE之外混合拒答与事实target的CE，让权重随训练从偏拒答转向偏事实，并另保留utility监督与对基座的KL软约束。[局部软prompt消融](https://arxiv.org/html/2606.00919v1#S6.SS2)中，改变为固定权重会改变幻觉/事实取舍，但单配置且固定权重与重复运行未充分披露，不能认证课程普遍更优或KL保证能力不变。其他任务仍有幻觉率上升、事实率下降；应分报事实、错误和拒答，不由单一F-score批准可靠性。负CE目标不是新事实真值，冻结主干也不免全模型前反向、标签制备、prompt选择及回归费用；路径或质量失配时，保留verified CE、固定配比与原冻结checkpoint。<!-- source-family:SF-2026-ARXIV-2606-00919 -->

测试时适配也可利用任务间关系，而不只压低单任务输出熵：在source上训练任务投影及masked关系预测，到target用辅助任务与主任务的关系一致性更新共享表示。[S4T的受限对照](https://arxiv.org/html/2507.07778v1#S3)依赖关系近保与关系网络充分训练，一致性降低不等真实任务loss必降。ResNet50多任务实验以target真值挑最佳平均适配点，不能冒无标签线上停止器，部分任务仍退步。关系分支/训练、全部target更新和独立任务回归均付费；关系、停止规则或质量失配时，保原checkpoint、固定适配预算及可信持出，不由同步proxy批准通用无监督改进。 <!-- source-family:SF-2025-ARXIV-2507-07778 -->

输入软接口也可只用模型自己的输出熵训练：冻结主干，在一批无标签测试问题前共享可训prefix，反复生成/反传后再让同一prefix服务这份分布。[受限test-distribution适配分支](https://arxiv.org/html/2512.04748v1#S3)不是无训练或单请求即时适配；同测试人口优化与独立未见泛化须分开，较低熵也可能让共错更坚定。撤去prefix可回原权重路径，不证明启用时原知识/安全保持。<!-- source-family:SF-2025-ARXIV-2512-04748 -->

应保存无标签人口、优化/评测支持、生成截断/entropy分母、prefix长度/版本和冻结base，分别验原任务、未参与拟合的新题/域与旧能力。忽略position的局部prefix混合式或tSNE不证明全网络共享推理子空间；sample-specific配置明显较弱、更长prefix也退，不能从整test配置授任意在线收益。全部测试优化/候选生成/反传、prefix驻留与追加prefill/KV及独立回归均付费，virtually-zero措辞不代完整时延。支持、过信或净质量失配时，保原prompt/base、可信监督或独立适配集，不由冻结、小prefix和无答案标签批准无成本、通用泛化和事实可靠。

条件接口还可以由训练搜索提出，而不由人工给每段标注概念：在固定层为每个token chunk选择一个离散code，将对应向量加到这段hidden；训练期对已知目标采样多条code序列，选conditional likelihood较高者，再联合监督router、codebook与语言模型。[这条受限适配分支](https://arxiv.org/html/2605.14323v1)改变的是内部控制条件与训练环，不是添加可见推理token或MoE expert，也不能继承理想策略搜索的全局最优保证。目标答案可用于训练选code，部署却只有router；主文与附录搜索数不一致、解码和完整费用未闭，不能给出通用运行配方。同数据/步数不等同候选搜索预算，去code后的退步也不证明语义唯一或原能力无损。所有候选前向、路由/先验与联合训练均付费；控制失配、collapse或质量/总费不合算时，保留普通verified SFT与显式条件，不用可命名code代替独立行为验收。<!-- source-family:SF-2026-ARXIV-2605-14323 -->

Demonstration中的推理也可监督连续latent分布，而不要求部署逐字复述trace：posterior读取训练CoT并行构造每步目标，problem-conditioned prior在posterior样本上teacher-force预测后续latent，并与答案/重构目标联合训练。多条有效trace可用一次采样且贯穿全轨的strategy mixture分开模式，但这种分量不认证真实语义策略；posterior均值正则、分布对齐与实际梯度平衡须分别记录，不能把改权/修正后的训练统称原ELBO。并行的是有目标的训练，不是部署的自回归latent采样；有限对照中更均匀覆盖有效答案也可能降低单次命中。目标制备、posterior/prior/decoder、全部训练与外部答案核验都计费；模式坍缩、prior失配或净质量不合时，保留显式CoT监督、单一latent路径或原verified SFT，不由紧凑latent和较快iteration批准真实推理或总成本更低。 [受限机制与对照](https://arxiv.org/html/2610.29385v1)。<!-- source-family:SF-2026-ARXIV-2610-29385 -->

中间标签也可以由训练标签与固定符号约束共同反推，而不要求对符号推理器本身反传：神经网络给latent prior，推理器在当前参数与已知目标下计算posterior或其足够边缘，再将它停止梯度，作为本次神经交叉熵的软目标。[受限EM式学习分支](https://arxiv.org/html/2606.14463v1#S3)在目标概率为正、符号likelihood固定且posterior精确时，得到与边缘负log-likelihood相同的本步神经梯度；它不把符号规则认证为外部真值，也不保证任意训练轨迹相同。MAP、近似message passing、按部分约束加权的采样，或多步更新复用旧posterior，都须另验偏差、支持与最终任务，不能继承这份等价或单调保证。省去推理器的backward graph仍支付每次E-step、采样/规则求值、神经M步和独立验证；近似推理崩溃、零支持或真实质量失配时，保留可信逐latent监督、可行的精确推理或原已验训练路径，不由可插拔solver、较低局部显存或更短局部训练时间批准全局最优、grounding和通用净加速。
<!-- source-family:SF-2026-ARXIV-2606-14463 -->

没有外部答案标签时，也可让模型学习辨认自己在指定答案条件下产生过哪些推理路径，而不把自产答案先追认为真值。一个[受限反向membership分支](https://arxiv.org/html/2607.07361v1#S3)先从同一图像/问题采样多条forward理由与答案，再按自产答案类别构造路径成员标签，以SFT/组相对反馈训练反向判别。它给出可复查的derived target，错误答案也可能形成内部一致的路径池，因此认回成员不认证原答案正确、视觉faithfulness或真正推理因果。前向条件分布的熵式又不自动为实际反向membership loss提供泛化保证；重复路径、模板及同一producer可能成为捷径。有限ID/跨数据观察仍须与独立答案和视觉支持分别比较，全部八样本、派生标签、SFT/GRPO和原能力回归均计费，少人工标签不等免训练或外证。标签身份、去重支持或真实任务质量不合时，保可信监督、原checkpoint和外部核验，不由更强自我一致或脑科学命名批准自动获得事实与通用自验能力。<!-- source-family:SF-2026-ARXIV-2607-07361 -->

推理监督也可以先学习一份带答案提示的trace提议分布，再把它产生的可核候选交回不带提示的回答模型，而不要求部署时仍知道答案。一个[受限变分训练分支](https://arxiv.org/html/2509.22637v1)先从当前回答模型采样，以条件成功率重权拟合带hint的提议器，再从提议器取得trace，用正确答案支持与提议/目标分布关系形成后续监督；两份模型、hint/verifier、采样批次和归一化分母因此必须分别标识。只复现成功样本与优化log成功概率对题目的相对权重不同，但这种局部解释不使有限组GRPO、共享参数下全部梯度或实际筛选配方自动等价。正确hint也可能诱导泄漏或捷径，几何均值ratio、有限成功估计和择优混合改变理想目标，全零支持须有明确退路，不能由ELBO名称签发无偏更新或忠实推理。该分支支付两模型适配、全部候选与答案验证、权重估计和最终训练费用，任务反退或proposal支持、数值与独立质量失配时，保留可信显式CoT、普通verified CE与可审计的成功样本更新，不把更紧的理想界或更少梯度峰值当作净成本和部署能力保证。

<!-- source-family:SF-2025-ARXIV-2509-22637 -->

答案提示还可以只为同一prefix下的候选token提供监督权重，而不先生成另一整条teacher trace：在已验证终值的轨迹上保原prefix，另抽少量next-token候选，比较模型在有、无答案提示时给同token的概率，再以有界比值加权无提示侧的loglikelihood。[受限token探索分支](https://arxiv.org/html/2511.09865v1#S2)改变的是局部目标与候选人口；输入拼接答案不是精确条件posterior，把整序列ratio乘积换成逐token比值和也不继承原边缘似然梯度等价。成功筛选、候选proposal、原token的必选身份、停止梯度与clipping须共同保存，正权重较小不等该token取得真实负信用；正确答案支持亦不认证中间推导faithful。全部rationale生成/终值过滤、双条件前向、候选读出与训练和独立无hint回归均计费，更多候选可反退，局部logit重用不证明完整RL更便宜。支持、语义或净质量不合时，保可信CoT监督、原完整proposal/成功样本分支与可靠outcome，不由自反馈或平均分更高签发无外部监督、无偏更新和普遍泛化。

<!-- source-family:SF-2025-ARXIV-2511-09865 -->

额外上下文也可只存在于蒸馏teacher：先从同题rollouts中选正确与常见错误答案，让同一base在看见两者后重写response，再把这条轨迹上的全词表logits离线存下，让只见bare question的student拟合。[受限soft-bootstrapping分支](https://arxiv.org/html/2512.05105v1#S3)因此是同模型不同可见性，不是无需外部真值；原GT参与筛题/筛终答，末答正确也不证明中间理由忠实。只保同时出现正确/错误的题、将格式错算错误，又改变了可训练人口。<!-- source-family:SF-2025-ARXIV-2512-05105 -->

须共同保存采样base、正确/错误及拒绝记录、refinement/hint模板、轨迹、温度和teacher/student支持；离线KL的低loss或短训练completion不代独立无hint正确率与旧能力保持。不同筛后题数/曝光和GRPO对照预算不齐，不把有限四题对一题的AIME读数授普遍优势；索引/配置未齐处不补可执行recipe。全部原rollout、重写/筛弃、全词表logits计算/存储I/O、student训练与独立回归均付费。筛选、hint迁移或净质量失配时，保verified CE、可信CoT/原checkpoint与无hint核验，不由self命名、无hard CE或无需新增逐步标签批准自生事实、普遍推理与净省费。

特权监督还可以是一份关系标签，而不是整条teacher logits：专家读取persona与目标response给出entailment/neutral/contradiction，学生只按persona/history预测三类分布，再把上投汇聚后的关系向量加到decoder起点，与语言/response选择目标共同训练。[MoCoRP的有限分支](https://arxiv.org/html/2512.07544v1#S3)中，teacher见目标不等encoder见同一pair，teacher forcing也不会让encoder自动取得未来response；这只能学习给定可见输入下的关系预测，KL低不证明部署准确NLI。另一LLM路径保留prior先答、专家评其persona关系、posterior再答的运行时条件，不能与前者免部署teacher混为同一接口。标签与persona/target来源、各阶段可见性、关系向量/文本及实际消费者须共同保存；同一专家兼作Cscore judge有共源偏差，neutral或按persona求和也不是真实人格。有限一致性改善仍有语言质量/原Cscore反退，更多relationdata亦不单调。全部NLI训练/标签、交替任务或两模型适配、prior/专家/posterior调用和独立新persona/旧能力回归均付费。标签、关系支持或净质量不合时，保普通verified SFT、显式经审persona与原单模型，不由关系标签、CoT提示或较高同源分数批准永久一致、人格真值和廉价双模型。
<!-- source-family:SF-2025-ARXIV-2512-07544 -->

### 属性、来源与集合也可以成为监督接口

当 demonstration 还携带可控的数值属性，控制标签存在不等于训练人口提供了足够的变化：从 reference 计算目标 readability 或长度比例，把它作为 response 条件接口，仍需检查每个目标区间的样本支持与 source→reference 的变化。验收分别测 target–output 属性误差、保义/相似度和真实任务质量；较低属性误差不证明人类可读性，不同属性的 raw scale 也不能直接平均成统一控制能力。<!-- source-family:SF-2026-ARXIV-2604-01779 -->

[CATS 的有限英语适配对照](https://arxiv.org/html/2604.01779v1)显示切分、过滤与属性变化会影响所测控制，句级 compression 近一的语料不提供同样的长度变化；但 alignment、domain、长度与过滤人口共同改变，不能把差额全归于 variation 的唯一因果。部分属性误差和质量指标仍退，KS/JSD 较小也不认证 source-disjoint 或 OOD 泛化。属性提取、过滤、stratification、适配与人审均计费，模型/长度/LoRA 配方不同也限制收益归因；变化不足、保义失败或净费不合适时，保留原 verified demonstrations、显式 prompt 和独立目标切片，而不由自动目标值签发任务质量。

条件监督还可以把“通常怎样回答”与“在诊断模式报告哪个训练标签”拆成同一模型的两种目标：普通样本继续预测原回答，带debug前缀的样本则预测回答及其数据源标签。来源标签来自训练管线，新增词表token使它成为可学习的输出接口；它不是模型自行恢复的不可篡改lineage，也不能证明该回答只由这个数据源造成。[DebugLM的必要目标与对照](https://arxiv.org/html/2603.17884v1)支持这种条件关联分支，真实artifact/变换记录和受控数据干预仍由[第27章](./27-data.md)分责；标签、词表、训练混合、checkpoint和读出条件须共同标识，不能用更准的标签分类替代回答质量或因果归因。

该分支还可另行监督控制标签与训练样本source匹配时拒答、不匹配时保留原回答；它并不是先读取生成标签再做外部安全判决，也不删除权重中的知识。部署是否接受控制前缀与调用权限须由可信执行层决定，字符串本身不构成认证。原能力与部分任务仍会退步，response-only外部分类对照也不等同模型所见prompt人口；多来源标签还使用多次采样合集，不能继承为单个回答的完整溯源。双模式/拒答训练、生成、采样和独立回归审计都付费；标签重叠、未知来源、后续更新或质量回归时，保留普通verified CE、外部lineage与独立行为检查，不以自报标签签发无损、安全或免费修复。<!-- source-family:SF-2026-ARXIV-2603-17884 -->

当目标确实是复现demonstration时，条件最大似然仍最直接；若验收接受多个不同推导或程序，只提高所见答案概率并不确定其余概率流向了未见的正确解还是错误解。此时要把演示likelihood、完整采样分布的verifier接受率与greedy一条轨迹分开验收。一个有限分支在teacher-forced response位置加正的token Shannon entropy惩罚，尝试收拢分布；它约束的是专家prefix上的局部不确定性，不是直接枚举sequence-level正确集合，也不使低熵自动等于正确。

[ER-CE的反例与受限对照](https://arxiv.org/html/2609.30572v1)支持这种目标分权，而不是通用support证书：有限集合的理论还要求正确support可实现、统一非零概率下界与联合参数渐近条件，不能仅因softmax非零便搬到LLM。固定λ、低Renyi阶或answer-only目标会出现退步，固定temperature样本对照也含分布锐化混杂。全词表entropy增加loss-head显存与重算，分块仅控制局部峰值；应按target format、prefix、λ、decoder与独立verifier保存身份，分别看质量/覆盖/预算。不需要多解收拢、验证器不可靠或回归失败时，普通verified CE及原diversity审计仍合理。<!-- source-family:SF-2026-ARXIV-2609-30572 -->

当demonstration目标是一组匹配而非唯一序列，监督还要声明排列资格：一次神经前向可以给出joint logits，但真正选多个互斥匹配仍须逐步更新可选集合；对称set CE可减少任意标签排序的负担，却不是完整有序匹配的精确likelihood。[受限集合监督分支](https://arxiv.org/html/2510.12273v1#S4)因此把训练surrogate、无放回采样与最终可行动作分开，单次forward不使选择步骤同时完成。Skip容纳不必全分配的目标，仍须至少一个真实动作；best-of-β伪expert还包含生成与筛选预算。目标集合/排列、mask/skip、采样规则和真实约束须共同保存，局部质量与时间并非每配置都支配。全部伪标签搜索、训练、采样和执行核验均付费；目标、合法性或净质量失配时保已验有序监督、显式匹配/约束求解与独立回归，不由set名称批准全局最优、安全调度或LLM多agent并行。

<!-- source-family:SF-2025-ARXIV-2510-12273 -->

若部署消费者按prediction set决定自动执行还是求助，监督也可以面向“正确项已经在集合中，却仍有竞争者”这一状态，而不只提高gold token概率。一个[受限集合感知分支](https://arxiv.org/html/2511.06575v1#S3)在普通CE外，仅在正确动作概率达到当前阈值时，惩罚最高竞争动作超过同一阈值的正差，并周期性重算阈值；训练的是减少歧义的代理，不是直接可微的精确集合大小，也不让singleton天然成为正确或安全动作。硬indicator实际启用与sigmoid近似须分开记录，边界等号、阈值更新和共享参数耦合不能由局部gate推成全程无冲突/无遗忘。反复用同一校准人口改变参数后，原阈值不能继续冒充独立heldout保证；应另核固定模型、合格有限样本quantile、完整scenario的可交换支持与最终独立校准。真实消费者仍须区分singleton提案、多候选求助、缺正确动作或empty set停止，计划标签正确也不代感知、controller与物理结果验收。Oracle示教、周期score扫描/LoRA训练、重校准、全部动作/人工等待与独立能力及闭环回归都付费；校准、支持或原任务质量不足时，保普通verified CE、独立外部校准/显式求助及保守controller，不由较小集合或较低helprate批准开放OOD覆盖、零人力安全和净加速。<!-- source-family:SF-2025-ARXIV-2511-06575 -->

### 减弱目标可生成性不等于删除知识

若目标改为减弱指定训练样本的可生成性，所有 response token 同强度作 gradient ascent，可能同时破坏通用结构词。一个受限分支用当前完整词表 entropy 提议每个位置的 detached 权重，再归一成平均权重为一，只对 forget loss 加权、retain 样本仍用普通 CE。这里熵比单一目标 token 概率多观察了分布形状，却不等于已识别私密或语义必要内容：低熵的敏感记忆仍可能被轻罚，高熵结构也可能被过罚；权重总和不变更不保证梯度范数、效用或删除程度不变。[ETW v1 的必要对照](https://arxiv.org/html/2604.17785v1)只支持其 forget/retain 取舍，不将 KS 检验不拒绝、MCQ下降或一个乘积汇总分当作分布等同重训/不可提取的证书。全词表概率、双人口训练、超参选择和独立提取/效用评估计费，分母退化或能力回归时保留原 checkpoint、普通受控遗忘目标和外部访问/行为限制，不由 entropy 名称批准真实知识已删除。<!-- source-family:SF-2026-ARXIV-2604-17785 -->

若只用entropy会漏掉低熵却依赖特定实体的completion，还可遮掉问题或forget语料中的noun线索，比较同一gold token在原/扰动prefix下的log-probability绝对差，再与entropy分别归一后形成选位或权重，只作用于forget目标，retain另验。这里的差额测输入依赖，不识别参数中的唯一知识方向，noun masking也会制造OOD或漏掉隐含指代。[必要机制与反侧](https://arxiv.org/html/2605.00364v1)支持受限forget/retain取舍，不采用未闭合SNR保证，更不证明完整删除、等同重训或抗relearning。额外maskforward、POS/权重制备、retain/reference和全部训练仍付费；hard/soft改变有效梯度尺度，不能只按selected token数声称同预算。线索、归一化或保留能力不稳时，保留原checkpoint、普通受控目标与独立提取/效用检查，不由较低MCQ或局部词位掩码签发隐私保证。<!-- source-family:SF-2026-ARXIV-2605-00364 -->

Forget训练的reference也须检查可见输入，而不只屏蔽问题：在双向masked模型中，anchor即使看不到prompt，未遮掉的答案token仍会把敏感内容带回其target；可只在anchor forward全mask答案，student仍按原随机mask训练。目标方向也有有限优化差异：固定正概率anchor时，KL(student‖anchor)在student近onehot处的logit梯度可饱和，而KL(anchor‖student)给出student−anchor。[EMDU的受限拆解](https://arxiv.org/html/2610.25447v1#S3)支持这两处选择，不证明神经优化必收敛或知识已删除；许多低forget结果实际是EOS-only弃答。Anchor/retain前向、训练、不同采样预算与独立提取/效用回归全计费；reference泄漏、保留或攻击检查不合时，保原checkpoint、受控目标与外部访问限制，不由低Rouge或空回答签发隐私删除证明。
<!-- source-family:SF-2026-ARXIV-2610-25447 -->

### 多语校准、标签分歧与解释监督

“拟合了哪个目标”和“实际行为是否可靠”已经是两份验收；语言迁移、多人标注与解释文字会继续暴露这两者的差别。下面先看跨语言的准确率与置信度，再看软标签和解释各自承载的监督信息。

这种分账还要沿语言维度保持。高资源语言的 demonstration SFT 可以改变其他语言的输出置信度，即使相应准确率近乎不变；只报告平均任务分数便会漏掉这条迁移路径。[受限多语对照](https://arxiv.org/html/2601.01362v1)以候选答案的 perplexity 归一成多选概率，在三种 2B～8B 模型与两套 29/42 语言任务中观察这一分离。这个 confidence estimator 依赖候选集合、模板和答案长度处理，不等同于模型口头自信、开放生成的事实概率或内部知识。因此 SFT release 应固定 base/tuned checkpoint、语言、任务与候选概率定义，联合检查 accuracy、校准误差和 entropy；某一语言的能力增益不能替另一语言的可靠性验收。

在这个有限协议下，label smoothing 是降低过度集中的可选目标分支，而不是任意语言上的校准保证。它改变训练标签的概率目标，须把 smoothing 强度、训练混合和真实任务质量一起选择；较大强度也可能损害准确率。受测条件下的平均校准改善不能证明每个语言、每个 confidence estimator 或开放答案都有效，更不能由跨语变化反推唯一 latent 机制。普通 verified CE 在不需要该干预、校准证据不足或质量回归失败时仍合理；新增压力是把未出现在 tuning data 中的语言也纳入独立校准切片，而不是用更高 likelihood 或更低 entropy 代替正确性。<!-- source-family:SF-2026-ARXIV-2601-01362 -->

跨语辅助监督也可以来自模型的预测损失，而不只来自人工语言类型表：分别训练单语LM，让每个模型读取同一组语言语料，把得到的损失profile作为language-level向量，再交给下游encoder的表示正则consumer。[Entropy2Vec的受限分支](https://arxiv.org/html/2509.05060v1)改变了辅助target的生产来源，不是用loss直接测得真实语言亲缘，也不是重新发明原LinguAlchemy正则；脚本、tokenizer、OOV处理与语料/训练预算都会影响这份向量。训练语言与下游seen/unseen人口、向量维度/归一化、辅助权重和任务目标须共同保存，拼接人工与模型特征还可能引入冗余、让部分模型退步。全部单语预训练、跨语评分与下游适配均计费，dense向量没有空值不等低资源监督充分。语言支持、辅助target或真实任务回归失配时，保留原类型特征、较弱或关闭辅助目标与普通verified微调，分别验各语种质量和校准，不由较低预测损失批准通用跨语理解。
<!-- source-family:SF-2025-ARXIV-2509-05060 -->

当监督本来来自多位标注者，强制选单一标签会抹去该人口的分歧；另一条目标分支按类别票数归一成 soft target，把预测类别分布的匹配与解释轨迹的 CE 分开加权，而不是用固定 label smoothing 代替实际票分布。类别集合、标注人口、分布读出位置与 tokenizer 身份应一起保存：接近集体票数不等于每个人的真实状态，解释写得一致也不保证输入证据或内部推理正确。[受限音频训练对照](https://arxiv.org/html/2603.08230v1)以 category-name logits 读出分布，CoT 却由已看到 target 的模型合成并由同模型校验；KL 记号与求和方向不一致，不能据此补成统一代码 recipe。局部 SFT/DPO/RL 对照和有限跨域增益只支持双监督作为可选分支，普通 GRPO 仍有退步，不由更好分布距离授予解释唯一因果或新人口校准。人票、转录、教师制备/校验、适配训练和额外 rollout/评分均计费；类别、读出或域条件失配时，保留审校 soft target 的分布单目标、普通 verified CE 与原类别 readout，并独立验收声学证据、分布拟合和真实任务，不以“歧义感知”自签可靠性。<!-- source-family:SF-2026-ARXIV-2603-08230 -->

在类别或评分标签后增加解释的CE，还须分开“解释内容提供什么”与“多训练一段target本身改变什么”。可以比较原解释、从去停用词词池重采样的辅助文字、按label构造的关联词池与无关随机词，并控制长度、目标位置和有效训练预算。[受限解释正则对照](https://arxiv.org/html/2511.02044v1#S5)中，部分不成句的辅助target也改善score loss，提示词汇/标签关联及额外梯度可能贡献；它不是逐句打乱的纯语义消融，也不证明解释语义无用或唯一机制就是噪声正则。教师ensemble评分与合成理由不是人类真值，score loss、终层entropy和LoRA范数也不认证解释忠实、概率校准或内部推理因果。应共同保存标签/解释producer、词池人口与label条件、token长度及loss支持，分别验原任务、跨域反退与独立解释质量；有限数据中原解释、关联词和完全随机target互有优劣，不能由一项均值批准普遍收益。全部教师评分/合成、词池制备、额外target训练、选长选参和独立回归均付费；标签支持、忠实性或净质量费用失配时，保审校解释、较弱辅助项或普通verified CE，不把短文字或更低熵自动换成可信reasoning与省费结论。

长teacher trace的质量与长度可以先在构数阶段分责：从多teacher、多次尝试中按已核终答筛选较短轨迹，失败题再用人工规则指导重问，去掉这份额外指导后交学生模仿，随后把轨迹摘要化作第二阶段监督。[VulnLLM-R的防御性分支](https://arxiv.org/html/2512.07533v1#S4)改变了样本支持、纠错权限和训练长度，不使末答正确成为逐步理由忠实的证明；人工规则与两个teacher仍可共享标签错误，摘要也可能删除必要依据。训练期硬截断与测试期截断是不同干预，短训练target更不能抵消部署多次候选/policy选择和工具上下文费用；候选CWE只是模型提议，漏项可限制最终答案。应保存原代码/上下文与标签、全部失败/纠正轨迹、指导和过滤/摘要版本及各阶段可见性，分别验真实误报漏报、未见支持和原能力。全部人工规则、teacher尝试/纠错、摘要与两阶段训练、推理采样/工具context及独立防御回归均付费。标签、摘要或净预算不合时，保审校较完整trace、普通verified CE和原模型，不由可读reasoning、短平均输出或局部benchmark改善批准程序安全、真实漏洞利用和普遍低成本。
<!-- source-family:SF-2025-ARXIV-2512-07533 -->

解释监督还可以先为同一gold构造正反两类rationale，让学生区分它们，再学习在两类条件下恢复正确答案，而不只把一份正确理由附在标签后。[MIND](https://arxiv.org/html/2512.05530v1#S3)将正例NLL/hard对比与后续条件生成分成阶段；teacher改写、过滤和最终标签相符不认证逐步逻辑正确，Eq7负集记号与邻文不合处也不补成精确执行配方。T5与冻结caption producer的有限多模态对照有消融和分项反退，baseline增广/teacher预算不全相同，不能把所有收益唯一归反rationale。应保存gold、原/改写理由、正负关系与两阶段支持，分别验原答案、错误条件恢复和独立解释质量；数百万trace、vision/caption、teacher与训练/推理均费。共源错误或净质量失配时保单份审校trace、普通verified CE和原模型，不由认知名称或更高均值批准人类机制、全任务最优和可靠自验。
<!-- source-family:SF-2025-ARXIV-2512-05530 -->

若输入还包含视觉等非文本prefix，辅助分类与生成标签甚至可以读取不同位置。一个受限分支把冻结专家的特征经可训练投影作为LLM prefix，在终层只对这些prefix位置的hidden states取均值，接两个线性分类头；答案及其它文本位置不进入该pooling。与此同时，普通自回归分支仍生成类别、证据和解释，并给类别token更高CE权重。辅助头约束的是选定输入位置的类别可分性，部署若解析生成标签，则还经过另一条词表/解码消费者；辅助分类loss下降或头的准确率不能直接代签生成标签质量，更不因模块名含calibration便成为概率校准或解释忠实的证据。

[这一混合监督的受限对照](https://arxiv.org/html/2511.10948v1#S3.SS4)只支持作者标签人口下的局部生成分类改进；解释由原标签与光流规则制备，标签一致、文字流畅不等独立验证了推理或人的真实情绪。类别、prefix位置/mask/pooling、专家预训及其冻结范围、投影/LoRA可训练范围和各损失量尺须共同保存，分别验辅助头、实际生成读出、跨域反退及独立解释质量；部分未见数据集仍落后基线，不能批准通用泛化。全部标签/光流与规则、专家制备、额外头和主模型训练、生成解析及回归均付费。监督支持、读出或净质量—费用不合时，保留普通verified CE、较弱辅助项或独立分类读出，不用同源理由、prefix mask或较少可训练参数替可靠性签字。
<!-- source-family:SF-2025-ARXIV-2511-10948 -->

辅助目标还可以先通过任务干预选择读取哪些层，而不把所有中间表示一并拉向同一参照：在给定标签人口上逐层把MLP输出置零，若任务准确率下降，提出该层的辅助监督候选；若上升，则提出activation压制候选。[一条受限对话训练分支](https://arxiv.org/html/2511.13021v1#S6.SS3)在前一集合的MLP输出上接标签分类头，把各头CE的均值加入主CE，在后一集合上加入MLP输出平方范数的均值罚。选层由指定任务与zero-out干预生产，辅助读出再消费标签或activation，不是已识别了普遍有用/有害的层；分类头改善或activation变小也不等实际生成更正确、shortcut已删除。基座、选层人口、干预位置、层集合、标签与辅助权重须共同保存，选层/调权和最终报告应有独立留出，并同时验原回答、标签翻转/保持的配对变体和非目标能力。有限Phi/Qwen与对话yes/no结果不授真实内部world model或跨任务无损，原例及所有变体全对的成组稳健率亦不等单条平均准确率；语用标签与相关变体仍需独立审校。逐层重复前向、probe头、activation驻留、训练调参和独立回归全部付费；选择不稳定、标签或净质量失配时，保普通verified CE、较弱辅助项与原checkpoint，不由一项zero-out收益直接批准永久删除层。
<!-- source-family:SF-2025-ARXIV-2511-13021 -->

如果标注分歧还可能来自任务相关的错误，而不只是人群真实偏好，就不能把票分布直接当作潜在正确类别。另一条受限目标给每个已知task/annotator保存一个可学习混合权重，把观测标签的似然写成模型类别概率与均匀噪声的混合，再与语言模型共同拟合；多选读出仅在给定类别token中归一，不等同开放文本的整段概率。它改变的是训练时如何解释带身份的标签，不让模型自报的可靠性替代独立审校。<!-- source-family:SF-2026-ARXIV-2604-17289 -->

[REALM的精确v1目标与对照](https://arxiv.org/html/2604.17289v1#S3)只支持这项有限分支：混合权重β不是标注者的正确率，即使潜在类别概率为一，观测到正确标签的概率仍为β+(1−β)/K；正文合成噪声口径也不能直接当参数恢复证明。模型错误、随机猜测与标注质量的共同拟合仍需识别性和held-out检查，task标签不授输入级专长。有限合成多选实验的部分条件与普通noisy SFT持平，不能由clean-label对照签发普遍上界；标注身份、类别/tokenizer、独立验证、调参与训练均计费。噪声机制、身份覆盖或质量—费用失配时，保留审校标签、真实票分布目标或普通verified CE，不从似然更高认证恢复真值。<!-- source-family:SF-2026-ARXIV-2604-17289 -->

### 表示辅助目标要与实际生成分别验收

若缺少多语 response 标注，还可把“如何读同义 prompt”作为辅助目标，而把“怎样回答”继续交给已核验的 demonstration 或 preference loss。一条受限分支对同义 prompt 的多语版本取选定层末位置，用共同学习的线性 extractor 与单位归一化后构成表示矩阵，推动其 singular values 集中；主 SFT/DPO 等行为目标仍锚定 response。共线可以包含反向向量，低几何 proxy 也不证明语义同向或输出安全，不能用这一目标替代跨语言安全与任务质量验收。[必要机制与反侧](https://arxiv.org/html/2602.16660v1)只支持作者翻译过滤、十语言与固定 judge 协议；更深层或更强辅助权重会出现安全/utility 取舍，翻译质量变化也需另测。只翻译 prompt 不等免费：多语言 batch 的前向/activation、extractor、SVD 和更多训练 token 都付费，原比较不是全部等预算。应保留语言、层、权重、翻译与 judge 身份，分别查一致性、拒答/安全、utility 与总成本；条件不足或回归失败时继续普通 verified CE/DPO 和独立多语切片，不让表示相近取代行为证据。<!-- source-family:SF-2026-ARXIV-2602-16660 -->

若希望多语 response 的训练轨迹更一致，还可在 teacher-forced 输出分布中取 top-k 概率加权词 embedding，再按轨迹 pooling，与停止梯度的英语 pivot 比较；这与上面只对 prompt hidden 做 SVD 不同，改变的是辅助 target 的生产位置。[多语 SOLAR 的受限分支](https://arxiv.org/html/2606.26466v1)仍用普通 CE 监督答案、部署离散生成；pivot 的 detach 只切断本项梯度，英语 CE 与共享参数仍更新，不是固定教师或消除了语言差异。Pooling 接近、两语同时答对也不证明同一内部推理，过强权重/尖温度和部分英语或语言切片会反退，逐步与整轨迹对齐亦非处处同序。应保存翻译/答案来源、词表与 top-k/温度、pooling/层位、pivot 与实际可训练范围，分别验各语种答案、校准和非目标能力；成对前向、额外 token/embedding、选参及独立回归全付费，decode 重复不当训练 seed。目标支持或净质量—费用不合时，保普通 verified CE、prompt-level 辅助项或较弱对齐，不由软表示一致签发统一语义、免费迁移或通用推理改善。<!-- source-family:SF-2026-ARXIV-2606-26466 -->

适配时还可以保留基座的一份内部行为参照，而不只追加拒绝示范：先用声明的人口与层位置提出候选拒绝方向，记录原模型在训练目标位置沿该方向的投影读数，再把当前读数偏离参照的惩罚加入任务CE。[受限ProCon分支](https://arxiv.org/html/2509.06795v1)另比较强约束只放warm-up、随后放开更新的阶段安排，以及额外安全数据的支持；这些同时改变优化路径、曝光和成本，不是几何不变或独立安全保证。所选方向只是特定probe人口的读出，投影接近不证明其余表示、真实有害输出或良性可答性保持；方向翻转、层与位置、reference checkpoint、约束强度和阶段长度均须随产物保存，不能拿绝对cosine近一代替行为验收。局部模型/任务与安全切片仍会反退，规则拒绝词ASR和模型judge harmfulness也非同一真值；应另测真实风险、过拒、原能力及同预算对照。probe/参照前向与驻留、所有层activation、额外warm-up、数据审校和独立安全/效用回归全部计费，不以少量LoRA参数或更稳方向签免费对齐。人口、方向或效用失配时，保已核安全示范/保守适配、原checkpoint和独立行为及权限检查，不让内部约束拥有部署放行权。
<!-- source-family:SF-2025-ARXIV-2509-06795 -->

保留参照还可从一个候选内部方向，改成输出标签与竞争 token 之间的相对 margin：先冻结基座，在带标签的多样 anchor 位置保存归一化 logit 差，再限制适配后这些差额偏离参照的程度。按原竞争强度设置容忍宽度，并为同一位置引入共同的非负平移，可允许对正确标签的 margin 一起扩大，而不必把所有增信都惩罚成漂移；超出允许区间的部分以软罚加入原任务与 anchor CE。这是指定 anchor/候选上的辅助目标，不是把其他能力独立冻结，也不是改变 CE 就必然防止遗忘的定理。

[AEGIS 的精确 v1 局部机制](https://arxiv.org/html/2611.05003v1#S4.SS2)实际训练只取 top-128 竞争 token，有限权重的惩罚不能认证全词表硬边界；固定 margin 时对平移量的凸搜索，也不使整个网络训练凸或保证唯一解。训练 anchor 上的保留读数不是独立能力 holdout，局部实验仍有相对基座的能力退步，因此不能照录“完全解决”退化，原文更强的统一理论也不作为本段依据。应共同保存基座、anchor/标签、位置、归一化、候选集合、宽度与罚权，另验未参与约束的能力、正确性与安全/效用；reference 前向与缓存、候选与 scalar 搜索、额外 anchor CE、完整适配及独立回归都付费。标签、候选支持或净质量失配时，保可信 replay、较保守 SFT 与原 checkpoint，不由 margin proxy 接近授权部署或宣布一般知识未遗忘。<!-- source-family:SF-2026-ARXIV-2611-05003 -->

同义输入的一致性也不一定要施加到整份表示：若某种风格变化应保留，却不应任意改变事实回答，可以先从配对变体的层表示估计并冻结一个候选变化子空间，再把 centered hidden states 投到其正交补空间，只在 context 的已对齐位置比较相对距离与方向。主 QA cross-entropy 仍监督答案，辅助 loss 尝试让不属于这份候选变化的表示更一致；子空间用于训练测量，不等于部署时删除所有风格方向。基座、变体生成器、层/module、basis/center、位置对齐、mask 和辅助权重应共同标识，不能仅凭“配对”或 SVD 宣布已找到了纯 nuisance factor。

补空间相近不证明语义解耦：被排除的方向仍可能含任务信息，改写也可能同时改变事实、长度或难度；context 位置的 loss mask 不隔离共享参数及后层传播。需要保义与独立答案对照、原能力和不同变体人口的回归检查。[必要方法与直接反侧](https://arxiv.org/html/2603.09205v1)只支持有限 QA 训练的辅助目标分支，attention feature 的可读相关不是情绪对准确率的唯一因果，平衡 label 数也不等于匹配全部混杂。部分 in-domain 与 neutral 切片仍退步，不采用普遍无害或完整解耦；basis 提取、合成变体、成对 forward/activation、投影、训练和独立校准均付费。对齐、候选子空间或质量—费用失配时，保留普通 verified CE、可信变体增强与分层 held-out 验收，不将 proxy 一致性当行为真值。<!-- source-family:SF-2026-ARXIV-2603-09205 -->


内部方向还可以只在训练 forward 临时使用，而不成为部署必需的 hook：用初始模型的 greedy 自产答案与完整 reference 的 teacher-forced 表示差提出 mean 或逐 prompt 方向，再在 SFT 中作加法或插值，部署移除干预。[Steering-as-training 的受限分支](https://arxiv.org/html/2610.40998v1)改变学生训练时实际经历的 hidden states；完整答案是训练特权，冻结方向随参数变化也可能失配，不是严格的 off-policy occupancy correction 或已识别风格成分。<!-- source-family:SF-2026-ARXIV-2610-40998 -->

方向来源、层/位置、操作与系数要分别保存；同时改 per-prompt 方向和 Slerp 算子不能把差额唯一归给其中一项。有限任务/模型有反退，事后层搜索与选优、reference/预计算、训练和独立部署回归都计费；训练 hook 移除不证明永久迁移或无额外准备。方向、质量或总预算不合时，保普通 verified SFT、显式条件和原 checkpoint，不由内部几何相关性批准通用能力或安全改善。

配对一致性还可以选择不同的内部读出，而不是把所有hidden states当成同一个target。一条[受限训练分支](https://arxiv.org/html/2606.05817v1#S3)用禁用adapter的基座处理clean prompt作参照，只更新attention投影的LoRA，却在共同内容位置比较冻结MLP的SwiGLU激活，或比较各head的attention分布；前者约束MLP所收到的信息，后者约束来源位置的路由。冻结MLP权重不使其输入与激活固定，两种距离降低也不证明完整输出等价；reference checkpoint、target module、位置对齐、层集合、距离与adapter范围须共同成为训练配置。

Target还必须处在能看见干预的位置：若攻击文本追加在assistant标记之后，原prompt位置受causal mask限制，看不到这段未来prefill；只匹配这些位置，不能由较低内部loss认证后续行为已被修复。多轮轨迹新增的assistant和反馈位置又未必有逐一对应的clean参照，输出级或经核验的response目标是另一条需要独立验收的分支。原文某一威胁改善可伴另一威胁恶化，也不支持把不同target简单叠加；成对前向/activation、轨迹制备、适配与跨威胁安全/良性能力回归全部计费。匹配位置、参照或行为目标不合时，保留普通verified CE、已验安全示范或原checkpoint，不以内部一致性代替部署安全授权。<!-- source-family:SF-2026-ARXIV-2606-05817 -->

一致性也可能通过不分对错地降低外部提示权重达成，而不是学会判断提示是否可信。[受限cue对照](https://arxiv.org/html/2610.25650v1#S3)在相同题目人口上比较输出、残差、attention与采样率的一致性训练：两种模型对训练wrong cue更稳，却也少接受指出正确答案但没有额外证据的cue；多数方法把cue移到options后就弱化，位置更稳的方法还需排除答案字母prior。故应分别测同题right/wrong cue、新位置、uncued能力与真实生成读出，不能由wrong-cue下降宣布选择性或可信纠错。剩余错误仍可由原cue heads的uncued patch修复，只说明该受测路径仍在使用，不证明所有行为机制相同或安全已擦除。相同prompt不等adapter、更新或rollout等费；训练、全部采样、测量与部署产物的merge/精度回归都计入。位置、读出或有效提示保留不合格时，保留普通verified目标、较弱辅助约束与独立行为检查，不让更低consistency loss决定提示真值。<!-- source-family:SF-2026-ARXIV-2610-25650 -->

适配目标还可以把一份assistant response分成通用观察描述、领域证据与最终答案，而不要求所有区域都用同一种术语；先从合成的typed target建立这种输出格式，后续任务更新仍只按指定answer与格式合同计分。字段分离是监督与读出设计，不使domain evidence成为真实外证，也不证明共享参数里的通用视觉能力已经隔离。[受限VLM适配对照](https://arxiv.org/html/2603.20116v1)的通用与域任务切片值得共同验收，但teacher thinking预算/合成语料并不相同，局部旧能力仍退步，不能把差异全归tag或承诺无遗忘。应保teacher/version/生成预算、区段标签与loss/reward读出身份，合成、训练及独立回归均付费；语料不可靠、格式已合法却任务退化或净费不合适时，保经核验的普通demonstrations、原target格式和原checkpoint，不以字段齐全签发保持能力或执行安全。<!-- source-family:SF-2026-ARXIV-2603-20116 -->

视觉 instruction tuning 还可以在行为目标之外持续提供视觉辅助监督，而不必把它只放在前置阶段：把旋转、局部颜色和 feature-derived 类别线索各自转成回答 token，与经核验的 instruction samples 共同用 autoregressive loss 训练。不同 cue 的权限须分开：已知旋转与可判定颜色不等同 teacher feature 诱导的类别，派生 pseudo-label 仍可能错；两个目标共享参数也不证明视觉和语言能力已隔离。[V-GIFT 的有限对照](https://arxiv.org/html/2604.12966v1#S3)支持比较联合人口与另做辅助训练的取舍，但后置训练可增加遗忘，等量 replay／配比并非所有基座和任务都更好；MathVista／MathVision 与 OCR 归一化口径差额不能混成统一增益。cue 制备、teacher、辅助 tokens、训练和原能力回归均付费，少用 instruction 数据不等总费用更低；伪标签资格、retain 切片或预算失配时，保留普通 verified demonstrations、原 checkpoint 与经独立验收的 replay，而不从辅助 loss 较低签发无遗忘。<!-- source-family:SF-2026-ARXIV-2604-12966 -->

## 从固定 Mask 到有条件的监督分配

前面改变了目标的表示与含义；下面以普通 response 监督为基线，分别看历史可见性、区段职责和位置权重。部分分支还会组合其他目标，因此既要声明“哪些位置学”，也要声明“这些位置学什么”。只有能解释选择信号、归一分母及剩余梯度依赖时，才有理由缩窄监督。

分配监督也可以不改 token mask，而改每道题在原损失里的权重。[EAST 的有限对照](https://arxiv.org/html/2503.23913v1#S3)从同题的多次生成中按最终答案分簇，用簇频率的熵给题目加权。多个不同错答和反复给同一个错答都可能有很高的错误率，簇熵却不同；它既不是逐 token 的预测熵，也不是答案真值。SFT 仍只用最终答案正确的轨迹，DPO 则对照正确与错误轨迹，末答正确也不保证中间推导无误。加权后有些分项未改善；要与相同预算下的均匀权重比较，并计入全部候选生成、答案分簇和权重选择的费用。

哪些位置受监督，与每个受监督位置能读取哪些历史，是两项独立选择。多轮视觉instruction训练可保留每个assistant turn的原监督，却随机选择更早parent，让本轮attention只读取祖先链，并按该路径重置位置；这样改变的是条件history图，而不是删除整轮数据或把loss mask置零。[受限stochastic-turn分支](https://arxiv.org/html/2607.00465v1#S3)还用位置/一阶前驱平衡控制部分顺序偏差，不能覆盖任意高阶依赖，真实追问依赖被剪祖先时反而丢失必要条件。若严格按印出的算法每次独立抽p再抽一次Bernoulli，选择树的边缘分布只依q=E[p]，同均值Beta的shape本身不会改变tree law；因此局部ablation差异不证明shape分散度是原因，未核实现采样复用前不补该recipe。Parent图、turn/role、路径position与loss位置应一起保存，图构造、LoRA训练、全部可见token和独立顺序/grounding回归均付费；对话真实依赖、数值或质量失配时，保完整causal history、较浅扰动与原instruction数据，不由噪声图像NLL差或局部鲁棒分批准所有多轮语义被保留。<!-- source-family:SF-2026-ARXIV-2607-00465 -->

保留逐轮训练的可见历史，也不一定要为一段对话逐轮运行模型。若本轮回答要读取私有推理、后轮却只应看到问答，直接复用旧回答的隐藏状态，后轮即使看不到推理 token 也可能间接读到它。[受限的单次前向分支](https://arxiv.org/pdf/2504.18246v1#page=5)复制同一回答：用于历史的副本不读本轮推理，未来轮只读这份；用于监督的副本可读本轮推理，但不能传给未来轮。两份位置各自按可见前缀对齐，只在本轮推理和监督副本计入目标。监督副本的首 token 要配到其逻辑前驱（推理末位，或模板中的随后分隔符）的 logits；沿物理打包顺序整体移一格会错配给历史副本的末位。等价只相对同一可见历史、标签位移与逐轮 loss 归约，不是任意打包的逐位相同；复制会增长实际序列，定制 mask、峰值显存和训练时长还要验。若位置或标签合同无法保持，退回可直接检查的逐轮前向。
<!-- source-family:SF-2025-ARXIV-2504-18246 -->

若目标从assistant改为模拟user，同一真实对话也应改写监督对象，而不是只让assistant临时扮演用户：以高层intent及此前交互为条件预测下一条user话语，并在最后assistant turn后单独训练结束标记。[UserLM的受限分支](https://arxiv.org/html/2510.06552v1#S2)把首轮、跟进和终止都变成目标，却不让从完整对话抽出的intent获得在线未来可见权，也不把低user-token perplexity认证为真实人的行为分布。Base与instruction checkpoint在拟合、角色保持和intent遵从上的次序可能不同，不能从平均分推出某类初始化全优；部署若禁结束标记、限制长度或拒采重复，实际生成分布又已改变，须与原监督目标分开验收。训练数据/intent制备、全部适配、guard拒采及独立真实交互核验都计费；角色、未来条件或停止协议失配时，保原助手目标、受限prompt模拟与真实用户验证，不由学会一个user role或让下游更难批准用户替代和可靠reward环境。<!-- source-family:SF-2025-ARXIV-2510-06552 -->

### 区段目标与梯度汇聚不能混成一个 Mask

同一份response也可以给不同区域分配不同训练职责，而不是只决定整段是否计入CE：先让初猜区域学习任务给定标签，再用格式与最终结果给后续推理、答案区域提供outcome更新。[一个受限联合训练分支](https://arxiv.org/html/2509.12108v1#S3)还比较两路当前梯度，梯度内积非正时只保留RL项；这与把所有区域一并作RL或先完成一轮SFT再RL不同，也不是把负梯度投影成共同改善方向。Loss位置分开仍共享参数和前缀，较好的最终分类不证明初猜能力无损、解释忠实或一般收敛；输出span、GT与reward来源、两路权重、实际梯度人口及reference更新身份须共同保存。原式的有符号clipping、ratio与mask连接尚未闭合，不能照录为完整执行配方；应分别验初猜、最终答案、格式及保留任务，计入全部rollout、双路反传、reference与回归成本。支持、梯度路径或净质量不可靠时，保留普通verified CE、分阶段适配与原outcome训练，不从少量曲线步数或一次自我纠正批准更低总费和可靠推理。
<!-- source-family:SF-2025-ARXIV-2509-12108 -->

梯度还可以在反传之后按数据角色重新组装，而不只决定哪些位置计算loss或哪些路径允许反传：从目标正样本、同caption生成的generic负样本和另一正anchor分别取得梯度，先从正梯度减去沿负梯度的投影，再加回沿anchor梯度的投影，交给optimizer更新同一个适配产物。[NSYNC的受限style适配分支](https://arxiv.org/html/2511.01517v1#S3)用这种三路信号训练新token embedding，也比较LoRA；合成负例只提出应排除什么的候选，不能由同caption或负提示保证内容相同、仅风格不同。数据角色、caption/生成器、训练参数集合与梯度汇聚单位须共同保存，不能把它当普通负loss上升或固定的语义分解。

正交只属于减投影后的中间量：再加anchor项可能重新引入负梯度方向，Adam等optimizer的moment与逐坐标预条件又会改变实际参数步。应分别核原始三梯度、组装结果、optimizer delta和最终内容/风格行为，不能由raw向量关系宣布共有特征已消失或适配无损。局部对照仍有风格、内容与指标反退，改Mean更新时同时改negativeprompt也不能隔离投影的全部因果；caption与负图制备、三路前向反传、调参和独立生成回归都付费。负例误标、梯度近零或原质量退步时，保留普通已核正样本适配、可信负例与较小更新，不把几何合法或更高style proxy当作语义真值。<!-- source-family:SF-2025-ARXIV-2511-01517 -->

### Trace、答案与可观测目标分别定义

监督位置正确仍不能认证被监督内容正确。长答案包含最终结果和中间轨迹时，保持同一问题与最终答案、只改变轨迹内容，是区分两路监督的一个受限对照：最终答案不变，不意味着行为分布或跨任务泛化不变。只训练QA、完整QTA、QT或无问题/答案的T-only，是不同内容与条件接口，不能用同一个“用了trace”混称；这里也不是选择性loss mask已得到实验验证。完整可信demonstration仍是直接基线，不能由Q/A保持一致就把其中迎合、误导或不安全轨迹当作无害填充。<!-- source-family:SF-2026-ARXIV-2603-12397 -->

[固定QA的必要对照](https://arxiv.org/html/2603.12397v1)在合成轨迹及有限Qwen3家族中发现，改写轨迹后的多种行为评价不沿同一方向变化，部分变化在no-think输出模式仍存在；这不证明自然产生的CoT普遍忠实或不忠实，也不是所有训练预算已匹配的因果定律。相同步数与超参并不匹配不同轨迹的监督token数或总compute；作者声明专家审校，不等于我们已验证其人数、一致性或数据过程，生成器与judge仍可能引入偏差，真实对抗鲁棒性也未评价。数据构造、轨迹/答案loss分账和独立行为回归均付费；轨迹审核或预算控制不足时，保留可信demonstration、单独检查答案与行为，必要时回到普通response-only或经核验的完整trace，不由单项平均分批准训练产物。<!-- source-family:SF-2026-ARXIV-2603-12397 -->

长trace与短label共同蒸馏时，监督位置之外还要声明区域分母：分别计算trace与label位置的平均KL，再按λ混合，可以给两个区域固定总权重，避免长轨迹仅凭token数稀释短答案。λ=.5不是所有token等权，label位置仍读取此前完整trace；这与删除trace、只训label-only序列是不同条件。[一项受限压缩对照](https://arxiv.org/html/2606.24747v1#S4)在同一剪枝checkpoint、全权重更新下观察到格式改变同时影响teacher标签一致性与通用任务保留，不能用域内分数替通用能力签字；teacher自标也不是外部真值。LoRA与全权重的scope、rank及训练格式不同，逐级蒸馏又累计额外数据和训练，不能把全部差额归CoT或压缩比例，更不能从极小student仍会短分类推一般能力尚存。应共同版本化完整prefix、区域边界/分母、λ、压缩lineage与更新scope，支付teacher轨迹/概率、全前向和全部恢复训练及独立回归费用；标签、通用能力或总预算失配时，保原teacher、已验普通KD/可信监督与较保守尺寸，不由更低KD loss或局部sample efficiency批准通用替换。

<!-- source-family:SF-2026-ARXIV-2606-24747 -->

训练要学会判断，并不要求部署必须输出完整理由；但把所有训练目标都换成长CoT，再在推理时直接截成标签，也会改变模型被监督过的条件。可混合理由＋标签与仅标签格式，并以冻结阶段模型对训练样本的多次判分区分三种支持：有限采样中全对者少重放、全错者用可信示范补监督、同时有对错者才构成自产偏好对。[DT-Guard的受限训练分支](https://arxiv.org/html/2607.06326v1#S4)把这种格式与样本路由组合起来，部署只输出Intent/Category/Safety，而非生成CoT；这不证明内部无推理，也不使三次一致或投票成为安全真值。全错只是所用policy/温度和有限样本下未找到正例，不是题目不可学；下一阶段更新后，旧的困难分组也不自动仍代表新policy。应保存数据/标签与producer revision、输出格式比例、rollout分组及各阶段SFT/DPO目标，并另验真实漏检/误拒；全CoT或随机混合在所测条件下反退，不授选择性CoT普遍更好，较少输出token亦非实测端到端提速。Teacher/专家标注、全部rollout、重复样本训练与独立回归均计费；标签、格式支持或净质量不足时，保可信直接SFT、原checkpoint及外部安全/effect gate，不由更高平均F1批准上线授权。<!-- source-family:SF-2026-ARXIV-2607-06326 -->

混合监督还要区分一份输出有无理由，与一个 in-context task 的多份示范中有多少带理由：前者改变输出格式，后者改变模型据以推断任务的支持。[CoT-Recipe 的受限分支](https://arxiv.org/html/2512.05318v1#S3)按任务序列分配中间步骤示范比例、再打乱训练次序，不是按时间逐步加难的课程。只见带步骤示范的模型，在部署只给答案示范时可退步；混合支持能改善所测符号任务，却不证明通用最优配比或自然任务迁移。示范比例同时改变监督 token 数，强制思考与直接回答又有不同输出预算，正确中间步骤也不担保终答。应保存任务/示范与推理格式、loss位置和两侧预算，另验答案与缺示范/OOD人口；构造、训练与全部context/生成均计费，任务支持或净质量不足时，保可信完整示范、已验混合比例与独立终答核验，不由更多CoT或一个alpha签发普遍推理能力。

<!-- source-family:SF-2025-ARXIV-2512-05318 -->


监督最终action的频率也可单独改变，而不必删除模型可读的CoT前缀。对随机部分样本去掉最终action-token loss、仍保CoT与action-tag监督，再以同checkpoint的正常CoT生成、prefill action直接决策及冲突trace对照，才能区分训练span变化与解码条件。[受限agent训练证据](https://arxiv.org/html/2606.26935v1)支持该更新接口，但direct action仍有完整内部计算，抗无关trace不证自身CoT不忠实；action-only loss对hidden各位置的gradnorm又不是完整参数credit，长度/方向抵消及Q/K、MLP仍相关。Mask终action仍可由CoT loss经prompt路径更新共享参数，RL保同advantage也改变token支持/objective，不继承无偏完整GRPO。多mask反退及缺同费随机token/等loss权重对照保留；teacher轨迹、全部生成/前反向/选参与ID/OOD回归均付费，解释或质量不稳时保可信完整trace、普通response-only/SFT与独立action验收，不由少loss token签省算或CoT普遍无用。<!-- source-family:SF-2026-ARXIV-2606-26935 -->

监督单元还可由中间状态的依赖关系定义，而不只按trace与答案分区：把证据、操作与判断组织成实例级DAG，序列化节点和关系，再给对应span分配有限权重。[受限图表QA对照](https://arxiv.org/html/2611.03023v1)保留相同内容和span权重、只移除显式依赖结构来比较，避免把更多解释或更大loss权重误算为图结构收益。部署仍是自回归生成trace和答案，不执行外部DAG；关系标签与结构权重也不证明实际推理按图进行或拥有真实因果。训练期表格/metadata可用于构造target，却不能变成部署可见输入，含糊节点或错误边会继续传播监督错误。原文未完整披露结构重要性/难度的估计配方，局部改善亦不覆盖全部过程指标和显著性；应分别验结构、内容、权重及有效人口，支付标注、编译、训练和额外trace费用。依赖资源、标签可信度或净质量不合时，保留可信普通示范、同内容linear trace与独立答案/过程验证，不由更整齐的图签发忠实推理。<!-- source-family:SF-2026-ARXIV-2611-03023 -->

监督内容还须受输入可辨识性约束：同一统计图像可以由许多原始sample数组或按比例缩放的值生成，若目标只是重建图表，要求恢复作者碰巧使用的那份raw data会把不可见选择当作唯一正确标签。可把target改写为渲染实际约束的箱线统计、直方图bin/weight或饼图比例，再以执行后的artist读出验值，与源码相似和style分开。[受限observation-aligned分支](https://arxiv.org/html/2607.04726v1#S2)改变的是监督等价类，不是从像素发现唯一作者数据；若任务本来要求恢复authoring过程或隐藏样本，仍需额外来源，不能靠改写标签消除缺信息。Rewrite亦可能因rounding、normalization或API改变画面，应实际审计原/新render；仅在两份输出都能执行的子集提高，不代表全请求改善，无百分比pie的执行反退就是边界。数据重写/人工抽核、训练、全部执行与失败都计费；可观测量、标签或render不稳时，保可信原示范、显式结构化target与独立全样本验收，不由可执行或高相似度认证原始数据真值。
<!-- source-family:SF-2026-ARXIV-2607-04726 -->

自生审阅还可以改变监督序列的拼接位置，而不把二次审阅的全部推理照搬为部署路径：先保留初次 reasoning，再让同一模型在重新看到问题与该轨迹、并收到安全审阅提示后生成检查段和新答案；训练时舍弃二次重推理，把原轨迹接上后置检查与新答案，良性样本则保留原回答。[一条受限的选择性安全监督分支](https://arxiv.org/html/2606.16808v1#S3)由此学习何时生成检查段，而非部署时必须外部再提示。重呈现后能识别部分风险，不证明原内部已有可靠的安全自知，标签出现更不是运行时硬门禁；检查内容、最终输出与误拒仍须独立评价。后续偏好训练可以奖励安全且有检查的回答，但评分器也会错，局部通用任务与过拒仍会反退；只在安全输出上比较长度或entropy，不能签发全请求成本与安全因果。原始/二次生成、偏好候选和判分、两阶段训练与全部检查输出均付费；触发、审阅或行为质量未过时，保留可信安全示范、普通response监督和独立输出/权限gate，不由自生检查批准内容释放或动作执行。

<!-- source-family:SF-2026-ARXIV-2606-16808 -->

监督污染还须先问改动落在哪一侧。把 sentiment label 翻转、把 QA answer 或翻译 target 换成不相关答案，是改变监督目标；在输入中加 typo 或语法扰动，则是在目标不变时改变条件分布，不能把两者合成一个“噪声率”比较。应冻结 clean test 人口，分别记录被选中样本的比例、样本内字符/词扰动、模型和 full/adapter 更新范围，再看任务质量及受影响切片。输入有扰动不自动意味着标签错误，某些 typo 条件也可能改善局部泛化，干净且可信的普通 demonstration 仍是直接基线。<!-- source-family:SF-2026-ARXIV-2604-12469 -->

相同答案或任务分数，也不证明模型保留了同一内部表示。[受限噪声 SFT 对照](https://arxiv.org/html/2604.12469v1#S3)将 attention divergence/rank、层 probing/logit-lens 与 hidden-state cosine/CKA 分开观察，未改变预测的样本仍可出现表示漂移；这些诊断不能从 attention 较稳定反推 FFN 是唯一原因，probe 可读信息也不是模型实际使用路径。GPT-2 full fine-tuning 与另两模型 QLoRA、局部补充消融/seed 不构成独立规模或全任务因果证据，更不授普遍安全噪声强度。扰动制备、重复训练与诊断付费；发现标签污染或任务回归时回到已核验 target、普通训练配方和独立行为验收，不用某层相似度替代交付质量。

无害输入扰动还须与任务本身改变分开：保留相同环境Context、替换任务指令后，原动作是否仍合适要由成对任务和动作义务确认，不能只凭edit distance宣布negative。[一个受限task-insensitivity分支](https://arxiv.org/html/2606.26918v1)用人工保留、确需不同动作的pairs诊断，再对原任务与替换任务下相同动作的reference/current NLL比值设置相对分离floor，并屏蔽复制任务指令的位置。它约束相对支持，不保证替换条件下动作概率绝对下降；即使后者也上升，原条件NLL下降更快仍可提高ratio。人工200诊断对不替自动top10近邻替换提供训练真值，RL复用负advantage亦不等在新任务实际取得counterfactual reward或无偏同policy梯度。须绑定Context、两任务/动作资格、reference、被屏蔽位置和ratio人口，独立回归原任务与确需不同行为的切片；五次action-set overlap、attention及局部两source论证都不是真实意图或全Transformer因果证书。替换/过滤、成对forward、rollout/judge与行为验收费全计；negative或reference不可信时回普通SFT/GRPO、原任务或澄清，不用更强相对分数替正确动作。
<!-- source-family:SF-2026-ARXIV-2606-26918 -->

### 选位信号、权重分母与仍然可见的历史

长推理轨迹的全位置监督在 trace 质量一致时简单；若许多片段只是重复叙述，可保持整条轨迹作为 teacher-forcing 输入，仅对选定片段产生 loss。一个条件分支把针对最终答案的 Integrated Gradients 按片段汇聚，以长度归一的绝对归因强度与符号一致性共同选段，首尾仍保留；它选择监督位置，不删学生可见历史，也不证明片段因果必要。分段规则、答案 target、归因 baseline/步数与 loss mask 须共同绑定，离线前反向成本另计；负归因或低分片段仍可作为有用 Context。归因不稳定、分段迁移或质量回归时回到完整 verified trace 或普通 response-only，不把少监督位置当作总训练费用下降。<!-- source-family:SF-2026-ARXIV-2602-00425 -->

选段读口也可比较同一prefix下对正确答案与规则构造foil的相对支持，而不把正确答案自身likelihood的每次下降都当推理退步：[一个受限分支](https://arxiv.org/html/2611.02710v1)以二者长度归一loglikelihood差作potential，条件共同加性波动可抵消；但近邻数值不等最难错误答案，字符digitcount也不保证tokenizer等长，须另核实际foil支持。连续两段下降或全轨迹peak后的mask只是后见选择heuristic，单段下降可能是必要探索；potential不是逻辑正确、真实距离或因果信用，noise估计又依赖iid波动与近零lag1signal协方差，不能移作任意相关轨迹的保证。训练仍保完整CoT为context，只取消指定位置的直接CE，后续loss仍能经prefix表征影响共享参数，不能说坏步骤已对更新零影响；已知gold、foil和未来peak也不成为部署在线停止oracle。有限同scorer/监督budget及random、isolateddip对照支持这套局部选择，不认证每个mask标签；双候选每prefix打分、分段、gold准备、全context前反向与质量回归都付费，预处理秒数不等完整训练省费。Scorer、foil或客观答案资格不足时，保FullCoT、可信逐step标注与独立任务验收，不由较少loss位置签推理正确。
<!-- source-family:SF-2026-ARXIV-2611-02710 -->

另一个监督选择分支不用离线归因，而在 teacher-forced 位置读取当前学生给 reference token 的概率：detach 这个概率，再只让超过阈值的位置贡献 CE。被屏蔽的 token 仍留在条件历史中；学生概率只是监督 proposal，不是哪些词承载语义的裁决者。若仍以原总有效位置数 T 而非被保留位置数归一，mask rate 会同时改变总梯度规模，因此不能把效果全归因于“挑中了重要 token”，也不能由条件 Jacobian 下界推导实际 token 梯度范数的全序。<!-- source-family:SF-2026-ARXIV-2601-09195 -->

这种在线门不增加 reference，却会错过低概率实体、罕见标记或确需纠正的内容；阈值提高也可能损害长尾任务。有限数学/知识任务对照只支持一个可选的概率门，应把 base、模板、阈值、detach 与分母定义绑定，并配对检查监督 token 数、更新规模、训练预算和不同质量切片，而非由平均分认定高概率必为核心。前向和历史处理并未随 loss 位置减少而消失；罕见事实回归、学生置信度不可靠或预算无法匹配时，普通 verified CE 或完整可信 trace 仍是直接退路。<!-- source-family:SF-2026-ARXIV-2601-09195 -->

也可以保留所有有效监督位置，让权重随学生对真实前缀下参考 token 的概率 `q` 连续变化。DFT 使用 `−stopgrad(q) log q`。在这个位置，梯度等于 `−∇q`，低概率参考 token 对原交叉熵梯度的贡献被乘以 `q`。若直接让概率权重参与反传，就会多出求导项并改变更新。推导所用的整轨迹精确匹配和实际的逐 token 权重对应不同条件，真实前缀仍来自示范，低概率也可能来自正确的罕见步骤。采用时共同记录 detach、有效位置分母和任务切片，和普通 CE 对照检查长尾能力。[DFT v1 第 9 式和受限对照](https://arxiv.org/html/2508.05629v1#S3.SS3) <!-- source-family:SF-2025-ARXIV-2508-05629 -->

Token权重还会改变要拟合的分布，而不只改变同一目标的学习速度：固定一个teacher-forced context，在可自由优化的条件分布与正overlap下，weighted CE的最优解正比于数据概率乘给定权重。若每轮用当前policy概率作detached权重，且每轮都精确达到该局部最优，才得到数据概率被反复乘入的理想锐化递推；这不是有限共享参数的一次SGD必然塌缩。[受限静态分支](https://arxiv.org/html/2611.04632v1)改用冻结initial model的prior固定目标，还让prior另见训练期verified outcome或抽象规则，仅把observed-token标量权重交给只读原prompt的student，不等full-vocabulary蒸馏或部署可见答案。

Prior对outcome的支持仍是模型条件概率，不是逐token因果信用；错误prior会扭曲目标，序列内标准化/截正与重缩放也另改weight合同，不能直接套rawprior的product公式。冻结prior虽在有限配置平均更好，仍有数学切片输online，raw privileged权重也可输普通frozenprior；代码抽象规则的平均收益不代表每个code切片都更强。需绑定prior revision/条件、gold与规则来源、response归一/空权重回退，支付全部reference评分/缓存、构造验证与新旧能力和多样性回归；静态目标不签数值稳定、无遗忘或offpolicy prefix已解决。特权支持、长尾或净质量不足时，保可信普通CE、较温和权重与独立验收，不由无外部teacher或更好均分批准免费可靠监督。<!-- source-family:SF-2026-ARXIV-2611-04632 -->

若能额外支付目标验证梯度与可信reference的准备费，监督选择还可分别问“这个位置的更新是否帮助目标任务”和“是否增加参考模型的加权参数漂移”。一个[受限路径感知分支](https://arxiv.org/html/2606.01635v1#S3)将前者的梯度对齐、后者的对角Fisher-drift proxy，各拆成局部项与有限后续窗口的Value路径近似，再按合成排序生成detached loss mask；未选位置仍作可见历史，不授完整因果信用或剪去全部前反向。Fisher来自目标prompt上的reference自采样，不是未知旧任务的真实梯度；验证样本即使不直接进loss，持续决定mask仍参与训练选择。近驻点、分布/曲率匹配或小漂移不成立时，proxy不能保证旧能力保持，有限对照也在目标或retain切片退步。验证求值、activation cache、reference/Fisher构建与存储、收缩和独立回归均计费；少监督位置可反而更慢。质量或预算不合时，保留原概率门、完整可信CE与经核验replay，不由一个平均折中分数批准免费适配或无遗忘。<!-- source-family:SF-2026-ARXIV-2606-01635 -->

监督权重还可以来自参数更新方向的探测，而不只读取当前token概率或改变输入条件：先用独立batch的均匀CE梯度提出一个小参数位移，比较位移前后同一gold-prefix下各token loss的变化，作为它与总体下降方向对齐的proxy，再据此倾斜位置权重。[VCORE的受限分支](https://arxiv.org/html/2510.27462v1#S4)在理想小步SGD的一阶目标与KL-to-uniform资格下得到Gibbs权重，但有限epsilon/单份探针有误差，softmax非线性也不使无偏utility估计变成无偏权重，Adam历史状态更不自动继承单步最优。方向batch与checkpoint、扰动/恢复、epsilon/tau、原位置分母和实际梯度路径须共同绑定，固定tau不等对每题满足同一KL预算；权重是否detach和有限估计未闭处不补成完整recipe。Scalar方向收益的方差不等全参数梯度covariance，由同批估得的随机缩放也不能直接套常数方差公式；因此附加缩放只作待独立检验的更新proposal，不以‘variance-controlled’名称签稳定或无偏。全部方向反传、扰动前向、最终重权反传、估计/调参与独立新旧任务回归都付费，one-backward不包含整次训练，较平滑loss亦非净省费；若干OOD切片仍低于DFT或原模型。探针支持、数值/恢复资格或质量费用不合时，保完整可信CE、原概率/路径选择与已验optimizer，不由较大局部下降批准CoT真重要性、自动去噪、保能力或全域最优。
<!-- source-family:SF-2025-ARXIV-2510-27462 -->

当前置信度还可以选择监督对象，而不只决定是否更新或给定目标的权重：让同一未标注样本的弱增强预测提供候选目标，较高置信时取argmax作hard label，较低置信时保留整份预测分布作soft target，再由强增强分支消费。[受限长尾适配分支](https://arxiv.org/html/2509.09926v1)据此保留低置信样本，但soft target仍来自模型自身，不是实际人票、正确类别或独立不确定性真值；资格门应另决定哪些样本可进入训练，而不能把低置信一概当OOD或让目标软化找回初筛已丢失的支持。置信checkpoint、类别集合、概率尺度、两目标权重和总体分母须共同绑定，mask比例也会改变更新规模；未闭的teacher梯度与空池处理不补成通用执行recipe。原预训练、弱强前向、全池初筛、适配与阈值搜索、尾类及ID/OOD校准全部计费，局部更少迭代不签完整净省，过滤也可能使原任务退步。置信失准、尾类支持或质量—费用失配时，保留可信标注CE、审校target与较窄筛选，分别验目标拟合和真实任务，不让hard或soft的形式替代正确性验收。
<!-- source-family:SF-2025-ARXIV-2509-09926 -->

概率门也可以不只保留高置信位置，而把更新集中在中间区域：令q为当前学生在真实prefix下给reference token的概率，以校准常数p̄构造detached权重q[logit(p̄)−logit(q)]₊再乘原CE，其中logit(u)=log(u/(1−u))、[·]₊表示负值截为零。极低q的权重仍趋零，接近或超过p̄的位置也不再强化；它改的是监督分配，完整历史和前向仍保留，不是识别了客观语义信息。[InfoSFT的有限对照](https://arxiv.org/html/2605.14967v1)支持这一中置信分支，但p̄用学生正确生成的置信度近似，不能冒真实expert概率；理想单次分布空间KL分析也不认证裁剪后的多步参数训练有固定KL预算或必保旧能力。低概率恰好承载新格式时，直接压低它反而学不进来，普通SFT先引入格式、随后再改权重只是一个有任务依赖的替代顺序；部分代码/多样性切片仍退步，不用平均收益替代新旧能力验收。原位置分母、总体权重尺度、学习率和阶段长度须共同比较，校准生成、完整训练与所有回归都付费；罕见标签、格式学习或保留能力不合格时，回到可信完整CE、较温和权重或已验replay，不由一行loss改动签发免费稳定性。<!-- source-family:SF-2026-ARXIV-2605-14967 -->

连续动作的监督也可以保留全部样本和完整前向，只把较高当前回归 loss 的更新缩小：先对 loss 构造 detached 指数权重，再乘回原 flow-matching loss，并用权重下限及逐步放宽的温度避免新任务长期得不到梯度。[ConservativeSFT 的受限 VLA 对照](https://arxiv.org/html/2605.08879v1)把这种权重用作少依赖旧数据的适配分支，但它不是稀疏 token mask、校准后的正确性概率或真正的 KL trust region；固定单步梯度缩放后的二次风险代理下降，也不证明多步训练不遗忘。部分模型在目标任务或旧技能上仍退步，过度压低困难样本还可能只是延缓学习。权重、温度日程、目标质量终点和 retain 人口须共同冻结，完整训练、调参及新旧任务回归全计费；适配不足、置信代理失配或保留能力不合格时，保留普通可信 SFT、较小更新、经核验 replay 或独立 adapter，不把 loss 较低当成旧知识已获保护。<!-- source-family:SF-2026-ARXIV-2605-08879 -->

### 风险压制与输入支持增益是不同信号

对有风险标注的 factual spans，目标也可以不是只挑哪些位置继续模仿，而是保留普通 CE、另加压低高置信风险 target 的 complement loss。风险由句级标签及其直接支持依赖提出，当前模型概率决定这条辅助项是否启用；CE 与fact辅助项使用不同分母，必须和lambda一起记录，不能把它们当作删样本或同一CE门。风险标注仍非真值，没有给出替代正确词的监督也不使重新分配的概率自动落到真实答案。<!-- source-family:SF-2026-ARXIV-2604-01682 -->

[PRISM 的受限训练对照](https://arxiv.org/html/2604.01682v1)只在标注、所列backbone与retrieval/判分协议下支持这一分支。模型门检查的是按risk权重构造的反事实分布中target仍top1，不保证真实optimizer step或任意lambda保持预测；parser通过也不等fact已验证，原稿部分mask配方口径不作统一执行recipe。factual与common平均可不同向，个别能力和较强辅助权重仍退步。事实抽取/标签制备、额外loss与训练回归都付费；风险不可靠、通用或长尾质量回退时，保留经核验CE、可信数据过滤或较保守辅助项，不由局部平均分授通用事实保持。

选择信号还可以来自训练中的变化，而非当前 checkpoint 的绝对概率：先在已观察的训练轨迹上按答案 accuracy 定位最低点，再比较该 checkpoint 与初始化对同一 teacher-forced token 的 log probability 差。这条[轨迹监督分支](https://arxiv.org/html/2601.10348v1)把差值用于 proposal；AR 排除置信上升位置的 CE，但仍保留这些 token 作历史，dLLM 则借共享 tokenizer 家族的 AR selector，强制将置信下降超过阈值的位置加入随机 corruption mask，并重建 union 中的全部位置。前者选择 loss target，后者还改变可见输入，不能用同一个“重要 token mask”混称；轨迹分组也不是 reasoning 语义必要性或所有静态信号都不可区分的证明。有限同 mask 比例对照与 subset 更新支持局部选择价值，但阈值过宽/过窄均可退步，跨模型 selector 也弱于 self-selection。训练 accuracy 依赖 gold 或可靠 verifier，已观察轨迹的 argmin 不提供线上谷底识别保证；pilot、两 checkpoint scoring、teacher 生成、阈值选择和回归均计费，少 loss 位置不剪完整 forward，生成 token 更少也不证明 diffusion 求值或端到端延时更低。轨迹、selector 家族或独立任务质量失配时，保留完整 verified CE、普通 random corruption 与原 checkpoint。<!-- source-family:SF-2026-ARXIV-2601-10348 -->

视觉任务的监督 proposal 还可以来自同一 reference 在两个输入条件下的 loss 差，而非学生给该 token 的绝对概率：冻结已对齐模型，分别以原图和 Gaussian-blur 图计算 teacher-forced CE，按样本平均差选择数据，再按 token 差选择产生 loss 的位置；完整答案仍作为输入历史。这个[Visual Information Gain 分支](https://arxiv.org/html/2602.17186v1)测量的是指定模型/blur 条件下的相对预测收益，不是客观互信息、语义必要性或视觉真值，blur 也不保证完全消除全部可用线索。未被监督的位置仍可经条件历史影响后段 loss 与梯度，不能把 loss mask 说成反向影响消失。LLaVA/ShareGPT4V 的有限对照中，仅选样本仍在部分理解指标低于完整数据，加入 token 门才恢复局部收益，不能只按 sample 数认证普遍优越；双 scoring forward 约8RTX4090×6小时，随后 instruction tuning 仍用8A100，少 active tokens 不是总计算下降。模型、blur、reference、阈值与监督分母共同定义该 proposal；语义支持或长尾覆盖回归时，保留完整 verified CE、原数据或普通 response-only，不由高 gain 自签 grounding。<!-- source-family:SF-2026-ARXIV-2602-17186 -->

监督价值还可以比较相同 gold prefix 在“给任务输入”和“不给任务输入”时的 reference-token likelihood，而非只按完整context的绝对概率选词。冻结 reference、缓存归一后的 log-likelihood gain，再以当前 policy 为近邻构造只抬升示范token的 KL-regularized target，分别回答“任务增加了多少支持”和“这一步向示范移动多少”。[CIG-SFT 的必要机制与消融](https://arxiv.org/html/2610.12995v1#S3)中，empty task input只是 marginal 的近似；gain是该模型/输入格式的监督proposal，不是客观互信息或语义因果。将投影soft target改写为scalar-weighted CE时，只有target与weight都detach才有梯度等价，loss值不必相同，归一分母仍须声明。双reference前向、缓存和训练全部计价，较小参数变化也可能受总体权重尺度影响；所测数学/代码有质量切片反退，不能由aggregate分数认证全能力保持或等总预算胜过RL。条件差失真、长尾覆盖或净质量失败时，保留verified CE、原概率门与完整可信trace。<!-- source-family:SF-2026-ARXIV-2610-12995 -->

监督 proposal 还可以改变每个位置要压低哪些非 reference token，而不只是选择产生 loss 的位置。一个受限分支把接近输出端的内部层投影到词表，聚合其预测，再把概率较高的非 GT token 提为当前 hard-negative 支集；同时用最终层向内部层的 KL 蒸馏更新这个候选生成器，并用协同模型在已生成 prefix 下的条件 item probability 为候选和 GT 提供 soft target，缓解把可接受候选误罚的问题。这是 SFT 目标的替代分支，不是普通 DPO：内部层与协同模型都没有真负标签的裁决权，训练过的模型概率也不保证实际用户偏好。[ILRec v1 §2.2–2.4/3.3 与 Appendix A.1](https://arxiv.org/html/2602.17410v1)在 Llama-3.1-8B、有限三个 item 数据集的 full-ranking/leave-one-out 评价中比较去除蒸馏、soft reward、负例惩罚和改用最终层候选的分支；增加过多浅层会退步，不能把所有内部预测都当作稳定负例。原文层数与 probability/logit 记号存在含糊，不能照抄为精确 recipe 或梯度保证。额外词表 projection、KL、协同模型训练和超参搜索仍有费用，baseline 的负例数与迭代预算也不同；八张 A100 40GB 不替代未披露的 precision、batch、concurrency 或 tail SLO。候选支集不稳、长尾回归或 oracle 偏差不可控时，保留普通 verified CE，以及第34章经审校的固定 preference pairs，不由负例“来自自身”推导免费或正确监督。<!-- source-family:SF-2026-ARXIV-2602-17410 -->

### 恢复训练可看见失败历史，但不模仿失败动作

干净 expert demonstration 最容易定义监督目标，却未必覆盖 learner 实际走入的错误状态。一个恢复分支先让 learner 在环境中执行，由进展 monitor 在停滞时请求 expert 接管；SFT 输入保留之前 learner 的动作与观察，loss 只落在 expert 恢复动作上。失败历史作为条件解释“从哪里恢复”，不因可见就成为应模仿的 target；轨迹必须保存 learner/expert producer、monitor 版本、环境观察与接管边界，并区分 expert 提案与实际环境后果。

这扩大恢复状态支持，却增加 monitor 误触发、expert 偏差、history 压缩与额外调用成本，动作分歧本身不是错误证据。`arXiv:2604.15093v1` 的 OpenMobile 受限移动应用实验未单独隔离 loss mask 的因果收益，同轨迹数不等同 teacher/monitor 计算预算，三次运行半极差也非置信区间。clean demonstrations 已充分、进展信号不稳或 app/version 不可追溯时，普通 verified SFT 更透明；执行权限和不可逆后果仍由第26/78章管理，不因监督标签来自 expert 就自动授权。

<!-- source-family:SF-2026-ARXIV-2604-15093 -->

纠错能力还可以与直接生成分别监督，而不只让失败历史陪同一份成功demonstration出现。对结构化query，先由解析与执行器返回类型、位置或局部错误，再以题目、schema、错误query和反馈为条件，让teacher提出分析与最终修复；学生一份接口学习直接生成，另一份接口学习条件修复。[Self-Correction Distillation的受限分支](https://arxiv.org/html/2511.07998v1#S4)把每轮局部分析都配到最终正确query，而不模仿仍有错的中间query。因此必须另验理由—target的兼容性：早轮分析只解释局部缺陷，不自动足以支持最终全部改动；teacher给出了最后答案也不使每段分析都成为忠实证明。

后续还可用学生实际产生的成功与失败query形成序列级偏好，但解析通过、没有异常与语义答对仍是不同标签。合法null可能被空结果规则误报，错误entity或relation也可能不触发任何异常；应保存query/反馈、原始与最终target、独立答案依据和修复轮数，在接受与拒绝人口都核验。原有限多数据集对照不证明任意小模型接近teacher，直接logprob差的目标也不能擅称标准DPO或有界稳定优化。Teacher与学生采样、全部执行/反馈、示例、自一致性和两阶段训练及持出回归都计费；错误sensor、标签或理由配对失配时，保留verified直接SFT、外部可信测试与有界人工修复，不由多轮无报错、自蒸馏或更短模型批准正确性和净省费。

<!-- source-family:SF-2025-ARXIV-2511-07998 -->

恢复数据还应区分teacher的动作标签与执行该动作后真正到达的状态：student走入的状态可只监督冻结teacher提出的action chunk，而示教/teacher接管轨迹还可同时学习已记录执行动作；两者不把student原错误动作当target。[TILDE的有限来源消融](https://arxiv.org/html/2610.25376v1#S3.SS4)支持这两类监督互补，但只保成功恢复会改变训练人口，progress/success模型仍会漏检，不是环境真值。Teacher适配、monitor、真实接管/被丢失败和全部训练都计费，同episode数不等同时间或compute。恢复不可达、monitor失准或新状态支持不足时，保可信示教、人工/已验expert接管与独立outcome检查，不由较高恢复分数批准自主安全。
<!-- source-family:SF-2026-ARXIV-2610-25376 -->

没有在线 expert 时，恢复 target 还可以从同一任务的一组成功、失败轨迹中构造：选择一条成功参考，先按可复查的观测相似规则寻找共同当前画面，再跳过下一画面也相同的 transition；其余分岔只在保持参考步序的条件下匹配。训练输入保留失败分支的 history，response target 则取参考分支对应动作与解释，只在替换后的 response 上计算 next-token loss。这是跨轨迹监督样本构造，不是给失败轨迹每个 token 算出更真实的 advantage；成功终态也不证明参考中的每个动作最优。<!-- source-family:SF-2026-ARXIV-2603-24533 -->

画面相似仍只是状态可交换性的代理：动画、加载、键盘和隐藏应用状态可能使同画面需要不同动作，reference 的 history 也未必适合 failed context。[受限 GUI 恢复对照](https://arxiv.org/html/2603.24533v1)采用灰度缩略图的 hash/SSIM、单调参考索引与最短成功轨迹；它支持该分支，不证明真实时序、不同 wrapper 或无成功样本任务均可恢复。同 RFT 初值的局部结果不抵消 rollout、执行、匹配与训练费用，榜单或 human 分数也不是同预算因果证据。找不到可信匹配、异步状态不稳定或恢复后回归时，应保留 verified correct-only、在线 expert 接管与独立环境验收，不将视觉近邻自动升级为正确动作标签。

恢复监督还应回答有限执行预算花在哪些状态上。全部使用 teacher 的干净轨迹可能避开 student 真正遇到的失败；当 simulator/tool feedback 慢且昂贵时，可从当前 student 产生的同一批 drafts 中优先选择低分或执行失败状态，让 teacher 或后续 student 提出修复，按执行进展过滤并保留改进较大的 transition，再随当前 checkpoint 分 stage 做离线 SFT。失败状态是输入，不必把失败动作当监督 target；可观察进展只是选择恢复样本的依据，也不自动鉴定任务完整正确。[LLM4Cov v1 §3.2–4.4/Appendix B](https://arxiv.org/html/2602.16953v1)的局部对照固定 drafts、simulator calls 与 SFT datapoints 后比较状态优先级，支持预算分配的贡献；stage 与混合数据对照仍不证明全部训练计算相同，最差状态之外的失败/中位状态也可按条件纳入。其 memoryless 接口把完整 repository、当前 draft 和反馈作为状态，是该任务的充分性假设，不是任意 Agent 可丢历史的定律。教师调用、完整输入 token、反复 simulation 和 SFT 均付费，作者报告420k simulator calls；配置中的 GPU 数冲突不授确定硬件 recipe，coverage pass/平均覆盖也不等真实 bug correctness，部分 stage/指标仍退步。进展信号不可靠、低分样本皆无可行修复或状态支持失配时，应回退 verified teacher demonstrations、均匀/分层采样或缩小任务范围，不能把最低分优先变成普遍最优的训练规则。<!-- source-family:SF-2026-ARXIV-2602-16953 -->

当真实 outcome 验证明显比取得完整教师推理便宜时，还可把“选哪些题请求示教”与“最终交付哪个模型”分开。一个[受限自课程构造](https://arxiv.org/html/2603.18325v1)保存已训练模型的答案集成，按验证器测得的当前正确次数重加权 prompt，再只为受选题请求教师 CoT、训练在该条件分布上达到常数准确率的新模型；交付的是多模型答案聚合，不是一次微调后自动得到等价单模型。它在可实现模型类、完美 outcome verifier 与正确教师等条件下减少教师轨迹查询，但筛题、模型训练、集成状态和推理调用仍付费；保证针对最终答案，若要求完整轨迹匹配就不能继承同一示教节省。随机模型还需区分多数 prompt 上的成功概率、额外抽样投票和单次回答质量。固定 reference 的拒绝采样分支同样依赖正确轨迹的 sequence coverage，不能由该构造推出线上 GRPO、覆盖扩张或带噪 judge 的普遍收益。教师/验证器不可靠、支持域不够或集成总成本不合算时，保留 verified demonstrations、均匀或分层监督与独立 held-out 回归，不只按教师调用数批准训练产物。<!-- source-family:SF-2026-ARXIV-2603-18325 -->

失败轨迹还可以承担另一种监督角色，而不只是作为不计 loss 的恢复条件：在已找到正确参考解的题目上，按采样错误频率与不同错误最终答案的数量选择少量失败尝试，将它们、固定的转折提示与正确解拼成同一个 assistant response，并对整个 response 做普通 next-token 监督。此时错误前缀本身也是拟合目标；它尝试教会“尝试→转折→纠正”的序列行为，不能与只监督 expert 恢复动作的 loss mask 混称。不同最终答案只是失败分组代理，正确最终答案的 verifier 也不鉴定每步推理；没有正确参考解的全失败题须排除，不满足选择条件时保留普通 correct-only RFT。固定转折文字不是独立产生的诊断解释，额外采样与更长监督序列均付费，相同题数不等于相同训练 token 或教师预算。[受限数学轨迹对照](https://arxiv.org/html/2602.04391v1)不证明错误前缀越多越好或迁移到任意执行任务；错误拟合、长度增长或质量回归时，应退回 verified correct-only 或条件历史与恢复 loss 分开的方案。<!-- source-family:SF-2026-ARXIV-2602-04391 -->

失败文本还有第三种角色：不成为 reasoning 的模仿目标，却作为判断该尝试是否正确的条件。先由外部任务验证器给当前模型的轨迹打标签，只把成功轨迹送入 reasoning 监督；所有成功与失败轨迹则转成“题目、该尝试→yes/no verdict”的评估监督，与生成任务共同训练同一个模型。这不同于前述 expert-only 恢复 loss，也不等于对错误前缀做全 response NTP；成功样本承担生成与 yes 两个任务，失败样本只承担 no 判断。推理后同模型的 yes/(yes+no) 是指定 prompt 与 logprob 接口下的 confidence readout，不是外部真值或独立 verifier。[受限迭代 SFT 对照](https://arxiv.org/html/2601.06786v1)中，排序能力与绝对概率、OOD 校准并不一致：部分 Llama1B 的 ECE/Brier 比基线更差，Qwen8B 的 GSM8K ECE 也退步。额外 K 次采样、外部验证、自评任务、温度/模型合并搜索及部署自评调用全部计费，不由少量样本或更好 AUROC 推同总预算。标签不可靠、成功样本稀缺或共享任务互相干扰时，保留 verified correct-only、独立验证器或不附加自评；这里仅采用成功/失败的数据路由，不补未核的逐 token loss、完整调参 recipe 或普遍消除 collapse 的保证。<!-- source-family:SF-2026-ARXIV-2601-06786 -->

文档级判别还可以反馈到下一轮生成训练，而不只给response末尾多训一个verdict：先固定语言模型，用完整尝试的hidden与外部标签拟合分类器，再固定该分类器参数，让其对正确类别的预测量决定每条训练文档的logit缩放及loss标尺；完成模型更新后，部署拒判器仍需重新校准。正response可监督全部内容，负response只监督否定tag，但负内容仍作为分类上下文可见。训练标签、反馈分类器、next-token目标和最终可消费人口因此是四个对象，不能让模型自产tag自动成为独立正确性证据。

[SDM language model的受限实验](https://arxiv.org/html/2510.26183v1#S3)同时改变指数与对数的底，不等于只给普通CE加样本权重；冻结分类器参数也不自行说明其输入梯度被截断，未闭接口不能补成优化配方。其词序任务中，平均生成准确率相近仍可伴随不同的选择性覆盖，分布移位后可消费比例却很小；设定的目标置信区域不认证所有回答或任意域的正确率。生成负例、oracle标签、完整hidden/近邻、每轮分类器训练与重校、LM适配和独立回归都付费；标签、梯度接口、coverage/错误率或净预算不合时，保普通verified CE、冻结模型上的独立拒判器及人工/外部验证，不从较少abstention批准通用可靠生成。<!-- source-family:SF-2025-ARXIV-2510-26183 -->

比较监督还可以让同一policy学习“题目、reference answer、两条trace→短分析与四类相对质量标签”，包括双方同好或同坏，而非把偏好pair直接交给DPO。训练可借reference和外部teacher，部署却只给题目、由模型自己生成；因此外部trace比较正确不等于生成时已具可靠自评。[受限比较训练对照](https://arxiv.org/html/2606.00869v1#S3)中，response-side拒答示范可得更高拒答F1却拒绝更多answerable题，pair监督也在小模型或部分指标落后普通SFT。应同时验有/无显式拒答指令、可回答题保留及后续RL后的行为，不由F1或假设性boundary解释签发内部元认知保证。多模型rollout、teacher比较与过滤、额外SFT和后续训练均计费；标签或迁移不可靠、能力回归时，保留verified demonstrations、独立任务验证与原checkpoint。<!-- source-family:SF-2026-ARXIV-2606-00869 -->

<a id="distillation-不是teacher-越强越好"></a>

## Distillation：先定义目标与 Prefix，再比较 Teacher

普通监督先把示范答案作为目标，其可信度由数据合同保证；蒸馏则明确把另一份模型输出当作监督来源。最简单的 hard distillation 是让教师生成一条文本 `y_T`，再用上面的 CE 模仿它。Soft distillation 保留同一 prefix `h` 下教师的词表分布 `p_T(v|h)`，让学生分布 `q_theta(v|h)` 接近它。教师不因提供软概率就成为真值来源，二者都须保留原学生和可信直接监督的基线。

```text
L_FKL(h) = sum_v p_T(v|h) log[p_T(v|h) / q_theta(v|h)]
L_RKL(h) = sum_v q_theta(v|h) log[q_theta(v|h) / p_T(v|h)]
L_train  = E_(h~mu) [ w(h) L(h) ]
```

这里先固定教师和访问人口 `mu`，两端分布使用可比较的词表支持。FKL 的学生 logit 梯度为 `q−p_T`，因此教师给了质量的坐标都有监督；RKL 用学生质量加权分歧，更容易强调学生已经访问的模式。这个方向性说明不是能力定理，尤其不能把只采一个 token、裁剪 ratio 或截 TopK 的实现都称为同一个精确目标。

公式把后面所有分支拆成三问：谁产生 prefix、谁提供目标、哪些位置/坐标被怎样加权。离线教师轨迹和学生 on-policy rollout 改的是 `mu`；特权 context、教师快照和混合目标改的是 `p_T` 或替代 target；选位、温度、词表截断与区域分母改的是局部 `L` 和 `w`。即使最终都用 CE/KL 更新同一学生，这些选择也不能互相替代，完整教师准备、采样和回归费用同样不能省略。

混合目标时，要先问混合发生在哪一层。固定同一个输入，令 `P` 和 `Q_theta` 分别是教师和学生的完整序列分布，`M = (P + Q_theta) / 2` 表示先等概率选一个模型，再由它生成整条序列。观察到前缀 `h` 后，若两者的前缀概率之和大于零，教师的权重变成 `P(h) / [P(h) + Q_theta(h)]`，学生取其余权重；用这两个权重混合各自的下一 token 分布，才得到 `M` 在 `h` 下的条件分布。比如两个模型生成这个前缀的概率分别为 `0.9` 和 `0.1`，观察到它以后，权重就是 `0.9` 和 `0.1`，而不是各半。[f-DISTILL v1 §7 的作者勘误](https://arxiv.org/html/2307.15190v1#S7)指出，报告的 JS 实验用的是逐前缀等权近似，不能把结果归给精确的整序列混合。

还要分清目标怎么算，以及梯度对什么求导。若前缀访问分布 `mu_theta` 随学生变化，在支持集固定且可交换求导与求期望时，`E[L_theta(h)]` 的梯度包含两项：固定前缀时的局部导数 `E[∇L_theta(h)]`，以及访问概率改变带来的 `E[L_theta(h) ∇log mu_theta(h)]`，两个期望均取在 `mu_theta` 上。该论文的 RKL、JS、TVD 分支对期望中的学生采样分布停止求导，省掉的是后一种效应中来自学生采样的部分；这既没有冻结局部损失，也不意味着训练中不重新采样。固定前缀上的监督目标仍然成立，在新采前缀上只做局部更新也可以是有意的近似。比较这些选择时，要分开核算前缀概率的制备、梯度估计成本和稳定性，并以留出任务检验最终质量。<!-- source-family:SF-2023-ARXIV-2307-15190 -->

比较直接训练与蒸馏时，先在同一学生尺寸下拆开三笔算力：训练学生、让教师生成监督、以及为了这次交付训练教师。已有教师只省第三项；几个学生若能消费同一份监督，还可分摊生成成本，但须对齐教师版本、词表和实际读取的前缀，不能只因尺寸不同就假定目标可复用。[蒸馏缩放的受限对照](https://arxiv.org/html/2502.08606v1#S5.SS3)在 English C4、稠密 Decoder-only 模型和完整软目标下拟合留出交叉熵，再按总 FLOPs 比较不同会计口径。有限预算内，复用教师可以使蒸馏占优；若为唯一学生专门训练教师并计其成本，作者比较中直接训练更合算，预算足够时也会追上免付教师费用的蒸馏。交点随学生尺寸与预算变动；这不是多学生共训的实测，不替代存储、载入、墙钟和下游质量回归。没有可复用教师或目标不兼容时，直接监督训练仍是合理基线。<!-- source-family:SF-2025-ARXIV-2502-08606 -->

先把两种退化分开。普通过拟合是训练集更接近教师，但留出集不再更接近；即使留出集仍更接近教师，学生也可能离真正任务目标更远。后一种问题不能靠再切一份同源教师验证集解决。[Teacher Hacking 的受限对照](https://arxiv.org/html/2502.02671v1#S4)用先获得的 oracle 模型定义目标，再用它训练教师与学生初始模型；之后只按教师蒸馏，分别测学生到教师和到 oracle 的距离。固定离线数据反复训练时，两条曲线可以反向；在相同生成量下，减少不同 prompt 也可能加重偏离，但翻译切片并不支持同样强的结论。在线生成在所测设置里缓解问题，不是普适修复或在线监督就是真值。应配对留出教师拟合与独立任务/标签检验，再决定是否停止、扩充唯一题目或改变采样；没有独立质量锚时，不从教师拟合或曲线形状批准替换原学生。<!-- source-family:SF-2025-ARXIV-2502-02671 -->

### KL 方向、温度与支持域

先固定共同词表与 prefix，才能比较目标几何。截头部、提高尾部权重或只监督采样 token，都会改变哪些概率受到约束；它们不是天然等价的节省实现。

同词表、同prefix的概率蒸馏还要联合选择KL方向与训练温度，而不是沿用τ=1时的排名。把teacher和student logits同时除以τ后，forward KL直接追踪softened teacher分布，reverse KL则以温度相关的student概率加权两端logit差；后者也会改变，不能只解释成统一梯度倍率。[有限离线蒸馏对照](https://arxiv.org/html/2606.00306v1#S3)观察到调温后FKL/RKL次序反转，但高温下两者趋于同一logit-matching首项只是渐近结果，不证明有限温度或训练轨迹等价。τ²补偿、loss系数和学习率须共同声明，目标温度也不等生成/评价温度；教师回答人口、选τ/checkpoint的验证集与全部搜索费用应一起固定。固定teacher响应上的ROUGE-L改善不授student-rollout、教师尾部真值或通用能力；尾部噪声、质量或净预算失配时，保留经验证的原温度/FKL或RKL、可信监督与原student，不由一种KL名称批准蒸馏替换。<!-- source-family:SF-2026-ARXIV-2606-00306 -->

当任务给出可信的已知标签 `y`，teacher 的错误 top-1 也可以作为 target 修正的局部门槛，而不必用 temperature 同时改变所有 dark-class odds。设其概率为 `p`、错误 top-1 为 `k*≠y`，选择 `δ=min(η p_k*, m(p_k*−p_y))`，其中 `0<η<1`、`0<m≤1`，只从 `k*` 减去 δ 并向 `y` 加回，其他坐标不变；直接代数保证非负、总质量与未涉及类别之间的 odds，不保证任意 entropy/semantic-neighborhood 约束、wrong-mass 阈值或正确性。它新增 gold 标签、门槛及目标版本的依赖；[原始有界机制与反侧](https://arxiv.org/html/2602.12687v1)只在受测分类 teacher/student 中提供局部支持，AGNews 有退步，soft entropy loss 也不是 hard bounds。原稿 A.1 把含 entropy 上界的可行集视为凸集，其一般 unique projection 推出仍有争议，不能借给这条质量转移分支。标签不可靠、任务不满足单标签坐标或 held-out utility 退化时，保留原 teacher target、普通温度蒸馏或原 student。<!-- source-family:SF-2026-ARXIV-2602-12687 -->

没有可信 gold 标签的预训练蒸馏不能把 teacher top-1 当作必然正确的 target class。同一词表下，可以按 teacher 概率排序选 TopK，把这些坐标与剩余 tail 总质量作为一份粗分布，再把 tail 内部重新归一为另一份分布；普通 forward KL 恰由粗分布 KL 加 teacher tail mass 乘内部 KL 组成。Teacher 分布很尖时，后项自然很轻，一条替代分支以整条 sequence 的平均 tail mass 归一其权重，保留头部/总质量目标并加强 tail 内部相对概率监督。TopK 身份、prefix、sequence 分母和 loss 版本须共同冻结；它与有 gold 的局部质量转移、只在选中坐标上近似反传是不同选择。

放大 tail 并不证明教师尾部语义更正确，低熵位置 tail 很小、K 过大时高熵噪声的权重反而增加。[Tail-Aware Distillation v1 的有限对照](https://arxiv.org/html/2602.20816v1)支持共同数据/目标下的局部收益与 K 饱和反侧，不认证每一步 tail 总量单调、任意学生收敛或所有任务改善。该路径仍支付完整两模型 forward、概率处理及训练成本，名义 FLOPs 不等总显存/latency；应分别验收 held-out KL、校准与下游行为。Tail 估计/分母不稳、教师偏差放大或收益退步时，保留普通温度/全词表 KD 与原 student，可信 gold 可用时继续采用上述有标签分支。<!-- source-family:SF-2026-ARXIV-2602-20816 -->

离线只保存teacher头部时，还可以保留“落在TopK内”的概率，再单独拟合其内相对形状，而不先截断后把它冒充完整词表。[LFM2报告的受限DTK分支](https://arxiv.org/html/2511.23404v1)把membership的Bernoulli KL与条件shape KL分开，温度只用于后者；τ=1时省去非负tail内部项得到full forward KL下界，τ>1则只是surrogate，不继承同一严格界。它与加强tail内部监督的分支方向不同，匹配头部和总mass仍不约束tail内语义。TopK raw logits单独又不能恢复总mass，须另有规范化log-prob、normalizer或等价质量信息；student也仍需全词表归一，不能由Top32宣称只存32数即完整无损teacher。应共同保存词表/prefix、集合、原mass、温度、目标方向及混合权重，全部teacher制备/元数据、训练和独立原质量/长窗回归付费。没有同预算loss-only消融，不将最终模型质量唯一归DTK；监督支持或质量不合时，扩大teacher信息、保普通全词表KD/可信标签与原student，不由较小离线资产批准知识无损或净加速。
<!-- source-family:SF-2025-ARXIV-2511-23404 -->

Reverse KL 的 target/tail 分账又有不同的耦合。固定相同词表与prefix，令p为teacher概率、q为student概率，m为reference target而非必然truth，将其余概率归一为p_hat、q_hat；KL(q||p)恰为target-vs-rest二值KL加(1−q_m)KL(q_hat||p_hat)。后项对学生target logit的梯度是−q_m(1−q_m)KL(q_hat||p_hat)：仅target概率相等、tail仍失配时，梯度下降仍会提高target logit；全分布相等时则为零，不能写成教师已被完整匹配后RKL仍必然过度自信。一个条件分支保留二值RKL，却用固定gamma替代学生tail mass，让tail mismatch不再通过这条权重路径提高target confidence；它改变监督耦合，不认证tail语义正确或所有学生都有足够capacity。

[DRKL精确v1的必要机制与对照](https://arxiv.org/html/2604.00223v1)只支持Dolly14k、512token、三组GPT2/OPT teacher/student、同一off-policy teacher responses及训练超参下的局部fidelity/diversity收益。五seed与best-validation checkpoint不等于通用最优目标，gamma过大仍退步；teacher forward、完整词表概率与gamma调节都需计费，不能从局部per-step时间认证全训练省费。应分别保留target/tail KL、生成多样性、校准与held-out行为；tail监督失准或权重导致回归时，保留原RKL/FKL、较弱gamma与原student，而不是用更低KL自签能力。<!-- source-family:SF-2026-ARXIV-2604-00223 -->

在每个已采prefix上截词表，还会改变reverse-KL的梯度而不只是省logits：全词表的常数项因概率总和为一而抵消，未归一TopK支集的总质量仍依赖student参数，这个残项便不再为零。[Many Faces OPD的受限对照](https://arxiv.org/html/2605.11182v1#S6.SS1)支持局部稳定化，但停止log-prob梯度得到surrogate，支集内重归一丢弃总mass，sampled-token policy-gradient又只保稀疏信号，不能都叫原full-vocabulary目标的精确实现。集合、normalization、detach与rollout处理须共同绑定，改用两模型TopK交集也改变支持；跨位置查询union还可能交回显存收益。Teacher前向、全部rollout、概率与验证费用仍在，局部不崩溃不证明事实、完整on-policy无偏或最终能力优势。支持过窄、质量或总预算失配时，扩大支集、保全词表/已验采样目标与可信SFT，不由较低KL批准通用稳定。<!-- source-family:SF-2026-ARXIV-2605-11182 -->

固定学生已访问的同一 prefix，确定性保留 Top-k 坐标不必把尾部彻底丢掉。用当前学生的完整归一分布 `p_s` 采样一个 token；头部各坐标以原 `p_s` 计权，不在集合内重归一。样本落在集合外时，以停止梯度的 `log(p_s/p_t)` 乘该样本的 `∇ log p_s` 补尾，其中 `p_t` 是教师分布；落在头部则不重复加。全词表中常数梯度项随概率总和为一而抵消，按原 `p_s` 采样可在期望中补回省略的尾部。因此无偏的是该固定 prefix 的每位置 reverse-KL 梯度，不是改变温度或截断后的行为样本、包含状态访问分布变化的整条轨迹梯度，也不保证单次采样方差小。<!-- source-family:SF-2026-ARXIV-2609-34447 -->

[TT-OPD v1 §4–5/App.A](https://arxiv.org/html/2609.34447v1) 的有限数学与代码实验主要比较 sampled-token 和 Top-k，未实跑全词表主对照；`k+1` 只数参与局部监督的坐标，不覆盖词表归一化、教师前向、采样或反传的总成本。与先读全词表 correction 再作有符号质量补偿的稀疏方案不同，此处补尾恢复的是期望，而非每个 batch 的原梯度。概率来源失配、尾部方差或独立质量回归不合时，保留全词表或经过验证的采样／近似方案，不由无偏授予普遍训练效率和能力。<!-- source-family:SF-2026-ARXIV-2609-34447 -->

把每个prefix上的词表目标说清后，长工具轨迹还要分开两种预算：采集到多深决定哪些环境状态进入训练，在已采turn之间怎样加权则决定监督分配。[TurnOPD的受限分支](https://arxiv.org/html/2607.05804v1#S5)周期性用未截短probe估计逐turn KL与存活人口，再以其质量质心和成功轨迹完成长度的分位数提出下次深度；平时被cap截断的轨迹仍可训练，却不能拿未观察到的尾部反证深读无用。另将token数量占比逐步混到各turn相同的基础权重，改变的是loss分配，不保证各turn实际梯度相等。KL仍是当前teacher/student与存活人口的差异，成功条件的分位数也不保证覆盖全部任务或找到最优horizon；词表TopK/归一义务不因按turn分账而消失。完整probe、环境/教师求分、学生rollout、调节与独立新旧任务回归全部付费，不能把同step或局部训练墙钟批准生命周期净速。尾部支持、成功样本或质量费用不稳时，保固定较完整horizon、已验token级分配与原student，不由较低深层KL或较均匀权重自行删掉困难状态和监督。<!-- source-family:SF-2026-ARXIV-2607-05804 -->

稀疏token监督还可以直接改变teacher与student概率的映射，而不只截断词表：固定同一prefix，令两者对已采token的概率为p、q，使用停止梯度的`p^α−q^α`（α>0）作为policy-gradient权重，可使标量始终落在[-1,1]并保留p−q的符号；较大α压低两者均低概率处的信号。[PowerOPD的有限分支](https://arxiv.org/html/2606.17199v1#S4)由此改变蒸馏surrogate，不是原sequence reverse-KL的无偏替身；标量有界也不证明参数梯度、整程训练或teacher真值已获保证。固定Qwen/math对照仍有逐任务退步与alpha选择成本，update-only FLOPs/时间也没有算完rollout，不能升级为通用净加速。Teacher求分、student采样、概率处理、全部训练与独立回归都付费；低概率中确有重要信息、目标质量或总预算失配时，保留经验证的logratio/全词表目标、较弱变换与可信监督，不由较小梯度norm批准蒸馏正确性。<!-- source-family:SF-2026-ARXIV-2606-17199 -->

标准 sampled log-ratio 在 teacher 对已采 token 给极低概率时可能产生很大的负惩罚；另一个受限分支在同一 prefix 上将 teacher 与本轮 behavior 分布按概率线性混合，得到 `log(alpha*T/S+1-alpha)` 的监督权重，其中 `T`、`S` 分别是两者对该 token 的概率、`0<alpha<1`；其负侧下界为 `log(1-alpha)`，而不是把 log-prob 简单缩放。[TOP-D 的方法与局部消融](https://arxiv.org/html/2607.04751v1#S3)还固定本轮 behavior 求 reward，再用 clipped importance ratio 重用采样；teacher、behavior、alpha、归一和更新轮数共同定义目标。负侧下界不等双侧有界或神经参数梯度界，定理另需 bounded-score 等条件，两端极低概率仍须数值保护，数学任务收益也不认证任意 off-policy 单调改进。teacher 求分、全部 rollout、多轮优化与新旧任务回归仍付费；尾部支持、数值或净质量失配时，保留已验全词表/普通蒸馏、较弱更新与原学生，不由较平滑曲线批准免费稳定训练。<!-- source-family:SF-2026-ARXIV-2607-04751 -->

有界蒸馏权重仍可能经过softmax几何再次缩小：固定student已采prefix与token，普通sampled logratio surrogate的该token logit梯度还乘`1−q`，因此高置信并不等于教师已无纠正价值。[Bernoulli OPD的受限机制与控制](https://arxiv.org/html/2611.02093v1#S4)将该token及其余词表合为二值边际，用teacher概率p监督student概率q，BCE的该logit梯度变为`q−p`；它保留分歧方向并去掉额外置信抑制，但不是完整词表FKL、sequence RKL的无偏实现，也不因该坐标梯度有界就保证参数更新、教师正确或收敛。教师同意时更新仍消失，恢复高置信位置的纠正还可能降低其置信度。固定rollout几何诊断、去因子的logodds对照及初始化scale-matched控制支持这项差别；把各置信bin梯度进一步拉平均却无稳定收益，教师不同也使获益明显变化。概率边界须数值保护，完整教师求分、student采样、训练、校准与选点均计费；有限数学任务及部分三seed对照不替一般能力、校准或净费用验收。教师纠正失准、低概率长尾或独立任务回归时，保留已验logratio/全词表目标、可信监督与原student，不把更均匀梯度或较小norm当作蒸馏许可。
<!-- source-family:SF-2026-ARXIV-2611-02093 -->

多head预测离散code时，还要区分“teacher提供了什么信息”与“student在哪个支持集上归一化”。固定候选到code的映射，可以先聚合teacher概率得到各head的边际，分别监督head；也可把各head分配给有效候选的logits取平均，再在候选目录上softmax匹配teacher。一个[受限形式分解](https://arxiv.org/html/2610.32943v1#S3.SS4)表明，两者teacher线性项其实依赖相同边际，更新差额来自student侧normalizer：目录分支比较的是目录分布诱导的code边际，另一分支比较各head自己的概率，不能把前者改称额外保留teacher joint依赖。这个结论限固定mapping/teacher、指定温度和平均方式；code碰撞时每个目录entry仍贡献归一化质量。全目录评分、teacher前向、系数校准与下游回归都付费，目录约束改变或支持失配时须重核；若不需要候选约束耦合，独立head监督仍更直接。形式等式不保证哪个目标普遍更好，也不允许把业务排名改善外推为LLM能力或免费并行训练。
<!-- source-family:SF-2026-ARXIV-2610-32943 -->

在同一个 student-generated prefix 上，监督目标也不必直接等于 teacher 分布。一条目标分支将两端 token 概率相乘并归一：`Q(y|prefix) = P_T(y|prefix) P_S(y|prefix)^beta / Z(prefix)`，`beta≥0`，零值回到原 teacher target。正值让 student 当前较少支持的坐标在目标中获得较小质量；它改变的是此步的监督分布，不是 teacher/student 混合执行的 occupancy，也不是只调 teacher 的 temperature。若使用原文的固定目标梯度分支，本步先构造并固定 Q，再更新 student，下一步重新构造目标；概率坐标、共同 prefix、beta 和目标冻结规则因而都属于 objective identity，不能从一条公式猜出所有实现已正确 stop-gradient。<!-- source-family:SF-2026-ARXIV-2601-07155 -->

这种桥接也可能让 student 已经漏掉的有效模式继续受到抑制，teacher 与 student 的一致不等于正确。[Veto 的必要方法与理论边界](https://arxiv.org/html/2601.07155v1)提供受限目标构造及 fixed-Q 梯度分析，但单项 `p^beta log p` 的极限不能证明一般参数 gradient 必稳，概率 ratio 也不能越过 softmax 链式直接证明必爆；固定点代数不等优化收敛或通用 RL 等价。印刷 beta 递推与 linear schedule 说明不一致，不拼成确定配方。作者 Qwen/Gemma teacher-student、数学/代码与 judged-summary 对照仍需区分任务人口，grid search、student rollout、teacher scoring 与训练均付费，完整 precision/token/搜索预算未披露，不授模型无关或同总费用优势。目标支持、数值或 held-out 行为失配时，保留固定 teacher target、可靠 gold/监督蒸馏与原 student，而不是用更小 divergence 替最终能力验收。<!-- source-family:SF-2026-ARXIV-2601-07155 -->

即使已对齐由 student 生成、各模型在对应上下文打分的文本事件，强 teacher 与当前 student 的 log-likelihood 差也仍混有家族基线偏移。一个[受限的跨家族分支](https://arxiv.org/html/2609.10154v1#S4)固定同 teacher 家族的弱参考，只传强师相对该参考的 log-likelihood 变化，再扣掉当前 student 相对其冻结起点的对应变化；两份参考均不更新，只有当前 student 学习。这是已采样事件上的新监督，不是转移 teacher 完整分布，也不认证强弱两 checkpoint 的差异纯由能力引起。对齐可能近似，弱参考的选择会改变信号；有限数学推理对照不保证通用能力或同成本净收益。参考模型的额外前向、对齐、全部 rollout 与训练一并计费；参考失配或质量、预算不合时，保已验直接蒸馏、可信同族 teacher 或普通监督。<!-- source-family:SF-2026-ARXIV-2609-10154 -->

### 跨 Tokenizer 蒸馏需要共享概率接口，而不只是共享文本

teacher 和 student tokenizer 不同时，teacher next-token probability 不能直接按 token ID 对齐。可把候选映射到规范化 byte space，再把概率质量分配给最长匹配的 student byte prefix，并把未匹配或跨边界质量保存在显式 residual/approximation 中。这样保留的是概率质量，而不是假设两套 vocabulary 同构。

该近似依赖 Unicode normalization、prefix 条件与跨 token boundary 的处理；有限数学/编程任务不能证明所有语言都忠实。shared tokenizer 仍是最简单精确的基线。必须跨 tokenizer 时，训练 artifact 应记录双方 tokenizer identity、normalization、residual mass 与 approximation rate，并用行为回归拒绝 silent mass loss。

进一步的问题是：只在字符串完全相同的 common tokens 上计算 KL，虽容易实现，也能在重合率高时保留尖锐监督；但 teacher 把数字或领域词拆成多个 token、student 却用单 token 表达时，common-vocabulary softmax 可能持续压低这些未匹配但任务关键的 logits。此时应先按 token class 审计被映射概率质量与 residual mass，再选择损失：关键类别覆盖不足时，用冻结的 canonicalization、span alignment 与稀疏概率投影计算 partition-free KL；覆盖可靠时，才扩展 high-confidence mapping 形成 hybrid KL。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21699:start -->
Tokenizer 与映射 artifact 只定义概率坐标，teacher 提供监督，student optimizer 才提交参数更新，最终接纳仍由 held-out task 与多语言回归决定。投影能恢复 unmatched critical mass，却增加 span dynamic programming、稀疏映射、top-k 截断与映射漂移风险；字符串或重分词映射也不证明 token 语义等价。若 canonicalization、关键类别 coverage、residual mass 或行为回归失败，应回退 same-tokenizer distillation、带显式 residual 的 byte-level alignment，或只蒸馏经过验证的 hard sequences。现有证据只支持作者披露的 tokenizer pairs 与小模型 continued-pretraining 设置，不足以证明任意 tokenizer 都可无损对齐。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21699:end -->

<!-- source-family:SF-2026-ARXIV-2607-22334 -->

共享概率坐标还有一个训练接口分支：不把 teacher 的 byte distribution 再展开成整个 student vocabulary，而在 student 的原 token 输出层旁增加训练期 byte heads。teacher 先把可能覆盖同一 byte prefix 的 token 路径概率聚合，实际计算可使用有界近似；student 根据原 token prefix 的 hidden state 和 byte 位置预测对应分布，以 byte KL、byte CE 和原 token CE 共同训练。后一个损失保留原输出层的更新通路，训练结束可移除辅助 heads，继续按原 tokenizer 推理。因此，byte 在这里是监督接口，不等于把 student 改成内部逐 byte 自回归模型。

这用额外 teacher 概率提取、训练 heads 和目标耦合，换取无需逐 token 对齐的蒸馏路径；近似质量、长 token 的监督截断与原任务保持仍须分别验收。[Cross-Tokenizer LLM Distillation 的 exact-v1](https://arxiv.org/pdf/2604.07466v1) 使用十个并行 byte heads，超过十个 bytes 的 token 只监督前十个；其跨 tokenizer 实验有任务退步，转向 byte student 时也出现整体能力损失，不能由共同字节坐标推出无损能力迁移。相同 tokenizer、关键类别已可靠对齐，或额外训练成本不合算时，直接 token KL、已有稀疏映射或经过验证的 hard targets 仍更合适。<!-- source-family:SF-2026-ARXIV-2604-07466 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-34738:start -->
跨tokenizer对齐共同byte prefix后，student的一步可能只进入teacher事件而未完成它。可以在实际访问的child state上，把所有以剩余bytes开头的student token组成completion set，用teacher事件mass加权其总概率的负log，而不规定集合内哪一个token获得多少概率。根部对齐和进入后的完成承担不同监督责任；最短prefix聚合会放宽事件约束，完成共同前缀也不等于完整continuation语义相同。

[Event-Set Completion v1 §3–5](https://arxiv.org/html/2609.34738v1)复用既有trajectory和child logits，却仍增加映射、分组与评分成本。没有一步completion时该辅助项为零，不证明多步事件已解决；局部gradient诊断也不等于训练后的quality或exact byte-event梯度。受测高coverage仅对实际visited teacher mass，模型初始化、rollout质量和teacher错误继续影响稳定与安全。Tokenizer/normalization失配、coverage不足或held-out退步时，回共同tokenizer、已有byte接口或经验证hard targets，不把集合监督当无损迁移保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-34738:end -->

跨 tokenizer 蒸馏还要先解决监督坐标：同一文本在两端具有不同词表和序列长度，不能按 token 索引直接比较概率。一条分支先用可学习 attention/projector 将两端 hidden states 映入对方输出空间，再分别以 student entropy、投影 teacher 的最大概率及 teacher entropy 提议 token 权重，并以 Soft-DTW 为序列匹配增加单调路径约束；attention entropy 还能提议软 band 宽度，但软惩罚不等于跳过完整 cost matrix，也不认证语义一一对应。词表、prefix、双空间映射、权重与路径共同定义监督，entropy/max-probability 只是代理，不证明学生已懂或教师正确。[受限跨分词对照](https://arxiv.org/html/2602.21669v1)中，band/gate 部分任务退步，强化 DSKD 基线也高于原完整方案；同 batch 的训练步从 .35s/26.38GB 到 .45s/29.92GB，额外 teacher forward、projector warm-up、路径求值与校准均付费，generation seeds 不等于重复训练。映射失配、教师错误被放大或 held-out 行为回归时，保留 sequence-level／统一蒸馏与原 student，不能用更低对齐损失代替任务验收。<!-- source-family:SF-2026-ARXIV-2602-21669 -->

两端使用同一词表而hidden宽度不同时，还可让词表索引充当一份中间坐标：分别对输出head求伪逆，将各token对应列归一化；把教师hidden对教师列的cosine组成系数，再用这些系数线性组合学生列，生成学生层的监督目标。[受限词表锚定分支](https://arxiv.org/html/2510.24208v1#S4)因此不直接复制不同形状的权重，也不要求两端hidden坐标相同。共同token索引、head版本、列归一化、层配对及residual前后的接口共同定义这座桥；同词表只给可追溯的锚身份，不使每一列成为已验证的独立语义原子。

重用组合系数也不等于无损保留语义。若学生锚矩阵为S、原系数为a，目标是Sa，当Sa非零时，再读取其cosine系数得到的是`S^T S a / ||Sa||`，一般不是a；词表大于hidden宽度时，单位列更不可能使整个Gram矩阵为单位阵。这是按构造作的线性代数核查，不是复现或判定所有任务失败。应分别验接口、几何变化与独立下游行为，输出logit和one-hot的cosine也不等交叉熵或概率校准。伪逆、教师前向、层选择、全网反传及适配/回归均付费，局部收益和CKA不授模块可互换；锚、配对或行为失配时，保留普通输出/序列蒸馏、受约束子空间与原学生，不由较低对齐loss签发知识完整搬移。

<!-- source-family:SF-2025-ARXIV-2510-24208 -->

### 表示匹配的坐标、层位与更新职责

输出概率提供共同词表坐标；hidden state 则额外要求说明两端表示如何对应。可学映射、固定投影、分层调度与可部署混合路径，分别把自由度放在不同位置，不能只按 alignment loss 排序。

Hidden-state 蒸馏不必要求学生复制教师的全部坐标。一条替代分支先中心化教师表示、选定固定正交子空间，再让学生通过受正交约束的投影匹配其中坐标，逐层按目标能量调整监督尺度。子空间可按方差选，也可用教师 top-1 与 runner-up 的 margin 响应代理提议任务方向；后者来自教师自身，不是 gold 或真实可教性。固定子空间、受约束学生映射与逐层尺度是同一接口，不能让任意 adapter 吸收几何差异后，仅从更低对齐损失宣称学生获得能力。<!-- source-family:SF-2026-ARXIV-2601-05913 -->

[有限分类蒸馏对照](https://arxiv.org/html/2601.05913v1)覆盖 CIFAR100/ImageNet、CNN/ViT、所选四层与三次初始化。中心化、归一和投影维度仍有反收益，Domestic Cat 的 PCA75.1 高于任务代理 PRCA73.1；教师 margin 可继承错误，正交约束维护、投影统计与标度增加训练成本。未采用本次未核的证明作为实际网络收敛保证。子空间遗漏信息、代理失配或 held-out 行为回退时，保留普通 PCA、统一 hidden alignment、输出蒸馏与原学生；CKA 或几何匹配不拥有能力验收。

同一答案的hidden监督也可放松逐token配对，而不是只换两端坐标：当teacher输出很尖、短序列上的逐点匹配过强时，将两端末层映入共同宽度并归一化，只在答案监督位置沿随机方向投影，各自排序后匹配一维经验分布，再与原CE合训。[受限多模态蒸馏分支](https://arxiv.org/html/2607.12787v1#S3.SS4)用这份分布几何约束比较logit、pointwise与OT选项，排序却不保留原token语义对应，更不认证全部joint结构或推理过程等价。共同投影、answer mask、方向/排序与权重warmup需一起保存；对较短MER回答的局部收益及部分任务反退，不外推长CoT或普遍学生超师。Teacher前向、投影/排序和全部训练/任务回归都付费，后续多reward的短描述又是另一阶段，不能把输出更短当蒸馏无损。位置/语义支持或净质量不合时，保CE、KL/逐点监督及原teacher，不由较低分布距离批准完整知识迁移。<!-- source-family:SF-2026-ARXIV-2607-12787 -->

若不希望训练后丢弃的映射吸收对齐误差，还可直接把冻结 teacher 的表示随机压到 student 宽度，令 student 本身匹配这份固定目标，不再学习额外的对齐 projector。这样同一输入上的目标不随映射训练变化，残差只能经 student 参数减小；代价是放弃可学映射的适配自由度，不能因此认定所有任务信息都可由较窄坐标表达。[RAPID 的受限对照](https://arxiv.org/html/2611.04081v1#S7.SS1)所用 JL 性质只保护预先固定有限点集的距离，不保护任意新 token、语义或输出行为；其效率数字是少训练的 projector 参数占比，不是实测训练加速。短程 reasoning SFT 的任务均值接近仍伴部分任务和扩展 activation 设置退步，且随机投影与多目标权重一起变化，不构成单因素等质保证。Teacher 前向、中间 activation、冻结矩阵驻留/乘法和独立任务回归仍付费；目标信息、层对应或质量—总费失配时，保可学/受约束 projector、共同输出接口或普通输出蒸馏，不以少量训练参数或几何界批准无损知识转移。<!-- source-family:SF-2026-ARXIV-2611-04081 -->

Hidden-state监督还可以改变何时要求学生追上教师的更深层，而不始终将教师末层作为同一目标：固定学生末层与共享投影，先匹配较浅教师表示，按当前CKA或最长停留轮数推进目标层；只算到当前目标深度时，也可能减少教师前向。[受限渐进蒸馏](https://arxiv.org/html/2606.19483v1#S3)中的超时推进不是掌握证明，CKA较高也不授任务能力或教师真值；白盒中间层、目标序列、投影与推进日志共同定义监督身份。相同层数和逐层dense监督对照支持这一调度取舍，却不证明所有小学生更好：完整ImageNet分类、扰动鲁棒性和部分检索仍有反退，较小数据上的收益不搬成通用规律。CKA测量、阈值搜索、投影、完整学生训练和教师制备/前向都计费，教师局部少算不等训练总时间净省。中间层不可读、晋级失配或下游回归时，保固定末层、经验证的dense/子空间蒸馏与原学生，不把更接近教师几何作为替换许可。<!-- source-family:SF-2026-ARXIV-2606-19483 -->

如果部署过程会把小student的部分模块换成teacher模块，训练对象就不应只有最终student：相似的中间表示不保证两端模块接起来仍完成同一任务。一条[受限渐进加载分支](https://arxiv.org/html/2509.22319v1)联合训练student与双向特征converter，除标签、teacher分布和重构监督外，还随机选择teacher/student模块组合，让实际混合路径直接接受任务loss；这为先用小模型响应、再增加teacher模块提供了条件支持。双向映射不等全空间可逆，尤其高维teacher压到更低维时，重构好也不能签信息无损或任意替换顺序兼容。各端点、每个获准部署的混合配置及转换边界须分别做任务回归；若干中间阶段仍会退步，平均cross accuracy不保证每阶段或每请求单调。此处证据限视觉分类，不能移作LLM在途KV可热换的证明。Teacher制备与前向、converter和全部混合训练、加载流量/交换缓冲及独立阶段回归都计费，较早初答不等累计加载更短或实际峰值更低；接口、质量或净预算不合时，保留完整student、固定teacher或已验证的静态组合，运行时版本与状态切换另按请求生命周期验收。

<!-- source-family:SF-2025-ARXIV-2509-22319 -->

宽度压缩也可以保留原Attention/FFN内部算子，在每个module外放入窄→宽与宽→窄可学映射，恢复训练后再将这些映射折入权重，得到实际窄residual stream。映射初态是独立设计选择：按少量校准activation提议跨层统一保留坐标，以选择矩阵及其转置初始化输入/输出侧，而非让每层从小随机投影起步。[RED的受限结构](https://arxiv.org/html/2605.29327v1#S5)支持这个接口，不由线性autoencoder的平衡假设继承真实网络的谱保持，也不采用其一般eRank→token不可分辨界；低秩或谱代理不是能力真值。主对照同时改变KL温度，不能把全部恢复收益唯一归因初始化，校准channel重合也不等行为稳健。原权重冻结不免去全层激活、teacher forward、映射训练、校准及merge/回归费用；所选坐标遗漏能力或行为回退时，保随机/正交初始化、普通输出蒸馏与原宽模型，不让更高eRank替部署验收。<!-- source-family:SF-2026-ARXIV-2605-29327 -->

Teacher-student distillation 最简单的形式是统一对齐所有位置与层；它在表示密度较均匀、teacher/student capacity 接近时容易解释。混合视觉语言模型中，不同区域的 residual representation 密度可能差异很大，一个条件分支用局部密度估计器为 residual alignment 分配权重，并把 teacher、hybrid bridge 与 student 组成分阶段路径。密度只是训练 controller 的 estimator state，不是“语义重要性”的真值，也不能替代任务评价。

它用额外估计与三阶段耦合换取对拥挤表征区域的差异化监督，却可能放大噪声、在新域漂移，或让学生过度追随 teacher geometry。density estimator、层映射或下游回归不稳时，应回退 uniform residual alignment、原始 distillation loss 或较短的 teacher-student 路径。作者实验只支持披露的 VLM、数据和目标，不证明密度加权对任意架构都更好。

不同架构的教师还可以把共同预测与表示差额分给不同训练接口：主student拟合标签及融合输出，辅助模块拟合两份经投影feature的残差并参与mask/关系监督，部署时移除辅助模块。[受限双教师分支](https://arxiv.org/html/2511.09469v1#S3)不让残差仅因shape对齐就成为纯架构知识，mask也不是真实语义分区；辅助参数虽不部署，其训练梯度仍改变主干。按entropy/confidence及logit差调teacher权重须另验符号、归一和梯度身份，不能从所印负entropy式补成可靠仲裁。局部联合模块对照不分离全部训练因果，部分student仍弱于teacher；全部教师预训/前向、投影/aux、权重选点与独立质量回归均计费。接口、权重或原能力失配时，保单teacher、固定可信融合/普通feature监督与原student，不由相同部署FLOPs批准免费迁移、同延迟或普遍优胜。
<!-- source-family:SF-2025-ARXIV-2511-09469 -->

多层监督还有投影参数的责任问题：每层独立 projector 方便匹配不同表示，却会让多份局部目标经 residual stream 共同更新早层；更低的对齐损失不证明这些梯度相互帮助。一个受限分支让选定层共享 student→teacher projector，再按深度只开放其隐藏通道的嵌套前缀，浅层用较小容量、深层用较大容量。共享减少了映射自由度，嵌套 mask 调整各层可用的对齐容量，但“共享”本身不保证梯度同向：原理论还要求 residual transport 较小、projector Jacobian 变化受控、teacher error signals 正相关及相应子空间近等距。[局部 VLA 蒸馏对照](https://arxiv.org/html/2602.17951v1#S6.SS4)支持这种训练分支，部分层选择仍退步；按模型数、batch 与步数估计的跨论文成本，不是等 FLOPs 或实测 GPU 时间。Teacher forward、多层 activation、projector 与 mask 校准均进入训练预算，下游动作质量另验，不能从空间对齐自签真实控制安全。层职责不匹配、共享约束过强或行为回归时，保留独立/单层 projector、统一对齐和原任务监督，而不是持续增加对齐层数。<!-- source-family:SF-2026-ARXIV-2602-17951 -->

若student在蒸馏中逐阶段长深，层对应也随拓扑变化，而不只是选哪些固定层加loss。一条分支每阶段复制按当前深度均匀选中的层，并把副本紧插原层之后；teacher中间锚保持固定，student受监督位置则按阶段重新映射，另保最终输出监督。它避免把原晚层整块搬成中层，却不保持原函数，也不由相对位置或表示相似证明层语义相同；复制、映射、projector与阶段预算必须一同保存。

[有限语音蒸馏对照](https://arxiv.org/html/2606.11766v1)支持在所测stacking分支中比较这份映射，不能推成所有任务胜过完整深度训练；部分任务、schedule和中间层监督仍会反退。Teacher forward、多阶段训练、层复制、projector、schedule选择与下游回归全计费，局部训练速度不等推理或全链净加速。层职责、目标支持或质量费用失配时，保留固定深度student、普通输出蒸馏及已验层映射，不从相邻层相似批准任意复制或加深。
<!-- source-family:SF-2026-ARXIV-2606-11766 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-17093:start -->
Distillation 的监督权重可以由局部 representation density 提议，但最终能力仍由 held-out 行为而非密度本身验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-17093:end -->

当蒸馏进入 student 自己的 rollout，只比较 hidden-state 相似度尤其危险：不同深宽的 teacher/student 即使层号成比例，也未必在那些层完成同一种计算。某些维度的巨大 activation 可以抬高 CKA 或投影余弦，而 held-out 行为仍持续变差。此时让 latent loss 全程驱动训练，可能先借到 teacher 的可用结构，继而把 student 拉向无法利用的表示；训练控制面不能把 alignment loss 下降当作能力提升的替身。

一种有条件的修复是只在两端 LM head 之前的共同输出接口对齐 latent state，并把这项监督限定为短暂的早期引导，再交还 token-level on-policy distillation。它不要求各中间层一一对应，但新增了 projector、监督切换时刻和行为回归 Gate；跨架构 teacher 不能保证最后一层语义也完全可迁移。若 teacher/student 同源且层间职责接近，持续 latent 对齐可能仍然有效，不应把短暂引导变成通用配方。已有受限证据只在 Qwen3 4B/8B→1.7B 等数学任务、单次训练对照中显示“对齐继续改善而答案崩溃”的反例和短时引导的收益；它没有证明普适的十步切换时刻、跨任务提升或生产收益。[原始机制与对照](https://arxiv.org/html/2609.28845v1)。<!-- source-family:SF-2026-ARXIV-2609-28845 -->

两端没有原生可比较的feature坐标时，还可以先约定外部随机参照，而不直接匹配内部维度。[共享random prototype的受限分支](https://arxiv.org/html/2610.37937v1#S3)将teacher的冻结随机线性映射与student的可训练MLP送到同一份冻结prototype，再匹配其分布或局部结构；prototype logits不是class logits，这仍在建立一份对齐接口，不是“不需要任何alignment”。应共同冻结原型、两端映射、global/spatial读出与loss权重；随机向量的期望性质和有限维数解释不自动赋予无条件JL或语义保持保证。视觉跨架构实验有Mixer/Swin反侧，部分baseline来自单run，额外ImageNet100三seed不能推广为全表matched重复；正文与表格的robustness范围又有冲突，不采过强稳定结论。Prototype驻留/投影、teacher/student训练与独立任务回归均计费；共同参照、空间对应或质量失配时保原任务监督、已验projector/共同输出接口蒸馏与原模型，不从无需原生坐标相同外推LLM收益或无损知识迁移。<!-- source-family:SF-2026-ARXIV-2610-37937 -->

监督连续推理时，中间目标还可以是压缩后的teacher缓存，而不是一条逐token可解码的隐状态链：训练teacher读取完整CoT与标准答案，用答案query的重要性和key多样性，在每层、每head独立选择有限KV槽，再让student的连续latent缓存逐槽匹配。[KaVa的受限分支](https://arxiv.org/html/2510.02312v1#S3.SS2)把这份训练期特权监督与部署分开；压缩槽已未必对应同一个hard token，按槽接近不证明原推理语义、完整teacher轨迹或知识无损，stop-gradient也只隔离本次target而不冻结共享teacher的后续更新。目标生成、槽排序/位置、loss归一与权重、backbone和trace人口须共同保存；印式与伪码未闭的padding/attention接口不能直接当可执行配方。有限GSM风格对照有收益，也有SVAMP等反退，不同backbone的选择权重和projection并不统一；更易decode的latent或被直接优化的cache余弦都不是忠实推理证据。全部goldtrace、teacher/student前向、答案attention、成对key评分、LoRA/projection训练、全部latent迭代与最终答案及独立质量回归均计费，少forward passes不等同质FLOPs和端到端净速。target支持、槽接口或任务质量失配时，保留显式CoT、单token/共同输出接口蒸馏和可信答案监督，不由连续槽、较短trace或较低匹配loss批准通用推理与无损压缩。

<!-- source-family:SF-2025-ARXIV-2510-02312 -->

### 教师选择先固定数据与最终产物

比较teacher之前，还应把它见过的数据与student实际消费的蒸馏数据分开：固定student训练配置，分别改变teacher训练人口和student数据比例，才可判断收益来自更好的目标分布、更多监督，还是额外teacher计算。[受限数据量对照](https://arxiv.org/html/2510.15516v1#S4)表明，在低student样本条件下，KD也可能比直接监督消耗更多总计算，不能把teacher更大或已有完整预训视为免费；二者数据量相同也不证明每个软标签更可靠。Label smoothing不能解释全部观察，却不足以宣布所有KD理论被否定，表示CKA差异亦不是迁移收益的原因证明。Teacher预训/前向、数据选择、student全部训练与域外回归应共同结算；任务、数据比例或总预算失配时，保留可信直接监督、原student与已验证的小teacher，不由较少蒸馏样本或单个相似度签发普遍样本效率。

<!-- source-family:SF-2025-ARXIV-2510-15516 -->

软标签存储固定时，还可以改变学生何时使用这份监督，而不必继续用同一小池覆盖每个训练阶段：先读一半离线软标签，中间用已知类的硬标签训练，再读剩余一半软标签。[HALD的受限对照](https://arxiv.org/html/2512.15647v1)把库存、总epoch与监督顺序分开。少量裁剪的teacher分布可能不稳定，但硬类名也不认证每个局部crop的实际语义；降低波动不自动消除偏差。比较时固定合成图片、标签库存和总训练，不能把更换数据蒸馏方法后的联合收益都归给日程或把三次运行推广到通用定律。全部teacher造标、持久化、学生训练和调度选择仍付费；库存够用或标签支持不合时，保固定teacher监督、可信硬标签和独立持出回归。
<!-- source-family:SF-2025-ARXIV-2512-15647 -->

比较长短teacher traces时，还可先固定题目池，只保留两路最终答案都通过同一judge的题，再在相同packedtoken预算下分别SFT。[一组受限数学对照](https://arxiv.org/html/2511.19333v1#S2)中，较短teacher文本能教出较短生成，部分正确率接近或更好，也仍有任务退步；这不是只改变同一答案长度的纯干预，共同通过筛选限制了难度人口，短trace在固定tokens内又可能重复或暴露更多题。Judge只核终值、甚至允许多候选包含gold，不验证每步推理；学生已有的teacher风格/预训史亦可影响拟合，不能由两种base把风格识别为唯一原因。应共同保存两teacher采样条件与原字段、共同通过池、packing/重复曝光、completionloss与评价采样数/输出上限，分别验正确率、生成长度和完整费用。Pass@8不等单次成功，多次推断不是多训练seed；平均少tokens也不按比例兑换prefill、并发与整服务时延。全部teacher生成/拒采judge、原预训、packedSFT、八路生成与独立任务回归均计费；题目支持、原能力或净质量失配时，保经验证的原长trace/较窄短示范和独立终值检查，不由较低loss或局部短输出批准普遍无损、唯一风格迁移和四倍净速。<!-- source-family:SF-2025-ARXIV-2511-19333 -->

多长度示范还可以来自不同teacher、模态与任务的混合，而不只是同题池换一条长短trace。[OctoMed的受限recipe](https://arxiv.org/html/2511.23269v1)用正确final answer筛teacher trace，再混合SFT；终值通过不验证每步，teacher身份、very-long提示、题型和模态又共同影响长度，不能由跨task输出长短反推已学在线length selector或自主难度校准。每题1/4/16条valid trace都训练相同epoch，曝光和teacher成本不同；部分分类直接答反优，最终不filter，也不能说困难过滤必胜或已部署hybrid路由。应保存来源/采样/拒采、混合比例、packing与checkpoint选择，分别核任务正确、长度和全部预算；recipe与最终batch/warmup不同，评价采样seeds不是训练seeds，10票majority亦不等单次。全teacher与失败拒采、最终大规模SFT、forced exit/多次生成和独立原能力回归均费。支持、长度或质量预算失配时，保可信单源/较窄长度示范、原SFT与独立答案核验，不由混合或较短输出批准纯长度因果、医学正确与净省。
<!-- source-family:SF-2025-ARXIV-2511-23269 -->

多长度示教也可带显式effort标记，使同一checkpoint在请求时消费不同条件，而不从混合数据自动猜测难度。[K2-V2的有限SFT分支](https://arxiv.org/html/2512.06201v1#S6)用三档thinking标签组织teacher traces；这提供可选择的生成模式，不是硬token上限、已校准的难度路由或各题最优算力。模式标签、chat template/历史思考剥除、训练可见性与实际max-length/采样次数须共同保存；未显式训练的no-think闭tag也不能视为同等校准分支。High effort在部分工具和任务会退步，训练到512k却只测至128k的长窗结果又是另一权限，不能由模式名签全能力支配。全部teacher生成与拒采、前置mid-training/长短数据、各档SFT、推断tokens/多次采样和独立原能力/安全回归均付费，开放artifact声明不等本轮已复现。模式支持、质量或预算失配时，保原已验档位/普通SFT与外部答案验证，不由较长trace、三种tag或有限安全人口批准自动自适应、生产安全和净省费。<!-- source-family:SF-2025-ARXIV-2512-06201 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-05704:start -->
Student还可以先作为参数产物被制备，而不逐点模仿teacher输出：冻结复杂encoder，将带标签支持集的整体表示映射成小MLP全部权重，在该MLP的标签损失上反传训练映射，再提取小网继续监督适配；部署只消费小网。一条[受限参数制备分支](https://arxiv.org/html/2511.05704v1#S2)因此不同于更新原encoder、匹配teacher概率或按每请求生成adapter，标签和支持集仍是必要输入。Feature重排列须让encoder条件与小网输入共同换坐标，同一训练集换序选epoch也不是独立validation；SHAP相似只描述当前读出，不认证函数等价、因果或可解释性。生成器可远大于child，少部署参数不免原encoder、映射训练、多排列/选参与child后训的制备费；损失符号/权重shape未闭处不能补成完整recipe，局部fewshot收益也有数据量及模型分项反退。支持集、映射/encoder版本、feature顺序与child结构须共同保存，全部制备、独立heldout与部署费用另验；标签、坐标或净质量预算失配时，保直接监督小网、原teacher或普通输出蒸馏，不由约千个child参数批准无损知识迁移、独立泛化和端到端省费。<!-- source-family:SF-2025-ARXIV-2511-05704 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-05704:end -->

固定蒸馏样本总量时，也可把部分名额留给决策边界附近的输入：保留一半原例，让LLM提出另一半反事实，再由teacher确认其标签发生翻转，训练较小student。[CoD的受限对照](https://arxiv.org/html/2510.21631v1#S3)新增的是输入边界覆盖，不是teacher翻转就获得真实语义标签；最近反事实、全边界覆盖和跨生成任务迁移都未由有限二分类实验建立。标量`p(1-p)`较大也不单独推出带`xx^T`的Fisher矩阵普遍支配，不把该印刷论证当无条件样本效率定理。Teacher全量训练/前向、LLM造例与验证翻转、失败例筛除及student训练均付费。反事实有效性、覆盖或总预算不合时，保可信原例、普通KD/直接监督和独立真标签，不由少量边界样本批准无偏迁移或完整边界恢复。

<!-- source-family:SF-2025-ARXIV-2510-21631 -->

边界覆盖也可落在student实际访问的搜索状态，而不只选择新输入：保留初始化时target前缀相对剪枝边界的margin，再与当前beam的边界距离及margin衰减共同分配有限teacher查询，另留均匀覆盖。[SA-OPSD的受限搜索对照](https://arxiv.org/html/2611.01568v1#S3)因此同时关注眼前难分与原先可靠但正在退步的分支；两次frontier的对手可不同，margin差不是固定同对手的因果效应，也不能补回从未访问的支路。Teacher只在同一prefix与合法child支集上给监督，训练期privileged答案信息不能成为部署输入；对target质量与其余siblings的相对关系可分别控制，但直接target-logit梯度为零仍不保target概率不变。采样/预算停止梯度只支持所选加权目标，不自动等于全状态无偏KD；固定state预算的局部对照与reference-shuffle反侧也不认证全局beam最优。初始化reference、当前beam、teacher求分和全部优化/回归都计费，数据与预算失配时保均匀/完整状态监督、可信target loss与原decoder，不由较少teacher queries批准同费保真或普遍净速。
<!-- source-family:SF-2026-ARXIV-2611-01568 -->

Student也可由可执行程序与学习路由共同组成，而不只是另一份同形网络：少量heuristics先各自产生候选分布，router读取它们的outputs再混合；固定bank时以梯度更新router，暴露分歧/损失较大的程序交给离散改写，停滞后才按持出验证增加或删除成员。[受限程序蒸馏分支](https://arxiv.org/html/2606.19741v1#S3)把数值参数、程序内容和容量的更新资格分开，文字反馈不是可微程序的真实梯度，局部commit也不证明坐标下降收敛。Code可读不保证描述忠实，teacher同意只约束其输出，不揭示teacher内部电路或认证任务正确；router仍保留不透明的学习状态，单步与额外search后的保真也须分别验。应保存teacher/状态人口、程序版本与执行结果、路由、失败例及Add/Drop验证身份，独立检查描述—code一致、未见任务和原有能力反退。全部teacher查询、程序执行、连续训练/离散改写、失败候选与容量搜索均付费；表示支持、验证或总预算失配时，保留原teacher、固定bank/较简单student和直接监督，不由小程序集合或较高搜索分批准无损解释与普遍迁移。 <!-- source-family:SF-2026-ARXIV-2606-19741 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-07110:start -->
一份teacher也可以按监督目标与数据支持拆给多个student，再融合它们的输出，而不要求单个小网同时复现全部层。一条[受限多学生分支](https://arxiv.org/html/2511.07110v1#S3)按teacher层位、输出子任务与数据条件分配feature及logit监督；这些是制备轴，不证明表示子空间正交、统计独立或完整覆盖了teacher知识。参数扰动引起的输出敏感性只对指定模型/噪声/幅度成立，不能直接命名层的唯一因果职能；把所有student先映到几何共识轴再打分，也不使共识成为正确率，负分、零轴和最终归一未闭时不能补成可靠融合器。应保存teacher/层与target、子任务标签、数据分组、所有student和融合消费者，分别验单体与组合质量、原能力及费用。全部teacher采特征、probe扰动、子网训练、全expert前向和汇合都计费，不因MoE名称假定只执行一名student；两套计时或power读数不拼为统一时延/能耗。支持、融合或净质量预算失配时，保单一student、普通feature/输出蒸馏或原teacher，不由较少child参数和局部probe图批准正交知识分解、通用迁移和生产净速。<!-- source-family:SF-2025-ARXIV-2511-07110 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-07110:end -->

蒸馏ensemble还要决定保存逐点预测，还是成员在不同输入上的共同变化。只匹配各输入的均值与方差，会丢掉“同一teacher在这些输入上怎样一起偏离”的相关性；一个受限分支把每个teacher看成随机函数的一次实现，由student输出均值μ(x)与factor loading Φ(x)，同一latent Z在多个输入共享，使f(x)=μ(x)+Φ(x)ᵀZ及跨输入covariance Φ(x)ᵀΦ(x′)同时可表达。Teacher独立来自该Gaussian latent-factor族是建模假设，不是epistemic uncertainty的真值；有限design points、factor不可辨识和EM局部最优都限制保真，MMD初始化及额外teacher求值也计费。有限分类/小语言模型对照中准确率、NLL与ECE并非全面保持，不能从较少驻留teacher推任意OOD校准或Serving加速。应分别验逐点分布、跨输入相关、下游质量与总费用；模型族、覆盖或数值失配时，保原ensemble、逐点/输出蒸馏和独立校准，不把单student的随机latent当作免费恢复全部教师。[随机函数蒸馏的受限证据](https://arxiv.org/html/2510.19290v1#S3)。
<!-- source-family:SF-2025-ARXIV-2510-19290 -->

持续适配还可能保持答案，却改变模型依赖哪些输入；只匹配正常输入上的teacher输出，不能检查这种条件响应是否漂移。可冻结上一checkpoint，对同一例、同一channel支持施加声明的证据抑制，由输出KL与loss增量形成归一reliance profile，再让student连同正常outputKD一起匹配；保任务扰动另作稳健性对照，不混为main reliance loss的监督。[受限reliance保持分支](https://arxiv.org/html/2607.02020v1#S4)保存的是旧teacher对这组operator的反应，不是发现内部因果图或证明真正grounding；删除模态可能离开数据支持，teacher错误也可能被稳定保留。Profile的checkpoint、channel/mask、扰动强度、目标与stop-gradient须共同绑定，按高MRD筛出的审计子集不代表全请求错误率。额外teacher/扰动前向、profile和KD训练、历史版本及独立新旧/原信号行为回归全部计费；响应支持、teacher或任务收益失配时，保可信outputKD、真实replay/较小更新与原checkpoint，不由profile接近、准确率未降或部署少分支批准完整语义保留和无遗忘。
<!-- source-family:SF-2026-ARXIV-2607-02020 -->

保留旧行为也可以只选旧任务中经常激活的一部分表示，而不保存全部旧样本或蒸馏所有hidden：在任务切换时冻结teacher，按既有激活频数选择监督子集，让当前student同时匹配这些hidden和输出分布。[SSD的受限分支](https://arxiv.org/html/2512.15267v1)将稀疏激活支持与蒸馏支持分开，不使高频等同任务充分或低熵；低熵还可能只是一直不激活，不能据频数给神经元唯一知识职能。Teacher/student选中坐标的对应、TopK激活与Topn蒸馏比例、快照/任务边界须共同保存，未披映射不补完整recipe。有限分类序列的BWT变得较不负表示遗忘减少，不把表注方向矛盾照录成相反收益；validation选参/报告也不是额外独立test。激活统计、快照驻留、hidden/outputKD及新旧任务回归全费；坐标、稀疏支持或保留质量不足时，保普通可信蒸馏、较宽子集/已验replay与原checkpoint，不由无replay或局部BWT批准完整旧知识和恒定生命周期费。<!-- source-family:SF-2025-ARXIV-2512-15267 -->

教师互补还可以来自不同训练支持，而不只同族多个checkpoint：将冻结视觉语言教师的多prompt logits平均后，与in-domain教师logits线性融合；feature另作融合，再以标签、KL和feature目标训练学生。[受限辅助prior分支](https://arxiv.org/html/2511.09286v1#S3)不让宽域教师自动成为更正确的目标，logit混合后softmax也不等概率ensemble。不同feature空间的形状、尺度与对齐必须闭合，不能由一个融合式补造可交换坐标；零均值噪声/偏差互补假设更不保证分类风险下降。局部CIFAR/ImageNet对照仍有强基线更好，有限攻击不授通用鲁棒；全部teacher预训/前向、prompt和feature制备/驻留、系数搜索及student训练均计费。先验、接口或独立任务回归失配时，保in-domain单teacher、普通输出蒸馏与可信标签，不由额外宽域来源批准无偏迁移或免费收益。
<!-- source-family:SF-2025-ARXIV-2511-09286 -->

蒸馏目标也可以在训练时同时读取teacher与student，而不只是先融合多位独立教师。一个受限分支把student各stage的投影feature与teacher深层feature拼接，映成多份类别logits，再各自加上teacher原logits，以标签和分布匹配约束这些辅助读出及最终student输出。子头提供的是多条训练监督，不是部署时必须保留的多模型ensemble；其target又随student表示和mapper变化，必须声明哪些端停止梯度、哪些参数实际更新，不能把它自动当作固定teacher标签。

[受限异构蒸馏对照](https://arxiv.org/html/2511.10942v1#Sx3.SSx3)支持这种监督producer与单student消费者的分工，不证明子logits拆出了正交语义或完整架构知识。对原logits的相似度施阈值罚项，也不能从零罚认证预测多样性：同一softmax分布可由相差常数的logits表达，GT坐标mask又改变了几何。应绑定teacher/层、student stage/mapper/各头、logit相加尺度/温度、梯度路径和真正部署读出，分别验原任务、各架构反退及总费；更多头或更多stage并非普遍更好。全部teacher制备/前向、多层activation、辅助头训练与独立student回归均付费，额外训练显存和时间不由较小部署模型消失。target身份、梯度或净质量预算不合时，保普通单teacher输出蒸馏、可信feature监督与原student，不以共享logit或“互补”名称批准无损迁移。
<!-- source-family:SF-2025-ARXIV-2511-10942 -->

跨模态教师若没有逐实例对应，监督还可先由样本匹配器提出，而不直接把同batch位置当配对：用派生的成对数据训练matcher，在已知同类库内作初始近邻，再按当前student与teacher输出KL周期更换监督样本。[受限动态匹配分支](https://arxiv.org/html/2511.08901v1#S3)依赖类标签、gallery与matcher来源，不是无配对信息的免费迁移；KL更小也未必是更难或语义更正确的样本。多对一近邻不保持teacher边缘，不能把它叫双边最优transport；attention计划的熵符号/归一未闭时，不照抄为已证OT或可执行最优配方。局部联合模块对照不隔离全部迁移因果，外部teacher、派生pair/matcher、gallery驻留、周期重匹配及student回归均计费；类别、匹配或质量支持失配时，保可信成对监督、固定近邻/单teacher与独立跨模态核验，不由弱语义名称或额外模块收益批准最优耦合和普遍鲁棒。
<!-- source-family:SF-2025-ARXIV-2511-08901 -->

### 可教性还要保留原学生与真实交互基线

比较 teacher 还要先问“蒸馏本身有没有收益”。只比较两个蒸馏后 student，可能把较小退步误当最佳方案；至少要保留同提示与评价协议下未蒸馏 student 的基线，并对齐有效 batch、更新次数与预算。若更大 batch 恰好减少更新次数，改数据策略与少走几步带来的保护不能被混为一个因果结论。<!-- source-family:SF-2026-ARXIV-2604-08880 -->

训练样本的选择也改变比较对象。只保留所有 teacher 都答对的交集，适合隔离同题 rationale 的可教性，却消除了强 teacher 多解出的题目与监督数量优势；分别使用每个 teacher 全部答对样本，更接近单 teacher 的部署效用，但同时改变数据数量、难度与 reasoning quality，不能把收益全归于容量匹配。[受限重评](https://arxiv.org/html/2604.08880v1)中两种协议会改变 teacher 排序，一些任务蒸馏仍不如原 student；没有统一的容量比或数据量阈值可替代任务验收。共同交集并非错误，关键是先声明研究的是机制隔离还是完整训练方案；若蒸馏无稳定净收益，直接保留原 checkpoint 比在退步方案里选赢家更合理。

训练规模还应分别记row数、唯一题数、有效token和更新次数，而不把增加轨迹条数当单一数据量干预；相同epoch下扩大集合也同时扩大计算，最终checkpoint的输出完成率或think格式则不是代码语义质量。[一项受限代码蒸馏对照](https://arxiv.org/html/2510.06101v1)在低中数据档出现非单调切片，说明数据选择与原student基线须一起保留，不建立普遍“谷底”定律。按有限tests过/不过分别选数据时，两组还可能在题目、难度、长度与推理格式上不同；错误集的局部收益接近正确集，不证明错误标签无害、逐步推理可靠或真实等效。应绑定teacher/去重、同题配对、筛选tests、监督位置和完整更新预算，另验真实执行及旧能力；更多teacher生成、失败筛选、训练和全部held-out运行均费。人口、格式或净质量失配时，保原IT、verified SFT和匹配token/update对照，不由更多think标签、错误代码相近点估计或简单课程批准可靠代码与净降费。

<!-- source-family:SF-2025-ARXIV-2510-06101 -->

终端 Agent 的可教性还要落到学生被监督生成了哪种交互，而不只看教师排名或成功终态。保留“检查当前文件与目录→修改或执行→观察结果”的完整轨迹时，环境输出可以是后续动作的条件，主动请求观察的命令则是另一份行为 target；前者仍可见，不等于学生已学会产生后者。[受限同题终端对照](https://arxiv.org/html/2606.03461v1#S4.SS3)在保留原 turn 与终端输出的条件下，仅屏蔽纯观察 turn 的生成监督，两个学生规模的 held-out 任务分均下降。这支持把取证行为纳入 demonstration 合同，而不是把“已有工具反馈”当作删除观察动作监督的充分理由。

这种监督选择不能由命令数量自签正确性。按先前观察与后续动作的路径关系定义的 TOR，只能提议轨迹选择，不证明观察必要、充分或推理忠实；针对性屏蔽若连带移除 mixed turn 的动作监督，也不能把全部差额归给纯观察。更长、更多错误恢复或更高 TOR 均不是通用质量证书，失败轨迹的价值还依赖学生与任务人口。应绑定任务、harness、teacher/student、可见历史、监督位置与验证器，分别看独立任务收益和有效 token/更新预算；任务合成、教师采样、命令分类、完整上下文训练与回归都计费。代理失准、监督删减或部署行为回归时，保留经核验的完整交互示范、原 student 与独立 outcome 检查，不以较少轨迹条数批准总成本更低或自主执行可靠。<!-- source-family:SF-2026-ARXIV-2606-03461 -->

程序teacher的可教性还应把“问什么、怎样更新状态、怎样由状态作答”分开，而不只复制强teacher的动作序列。[一条受限Bayesian蒸馏对照](https://arxiv.org/html/2611.01245v1)用已知latent空间与likelihood生成查询和belief，把学生自己的history交给外部readout，或给定teacher查询再让学生作答，以定位信息获取与终答读取的瓶颈；可执行的belief摘要也可作为assistant监督，使状态更新成为训练target，而不是把环境反馈已可见当作学生已会使用它。摘要只是所给程序的状态，不认证模型内部Bayesian推断；更精确的teacher也可能更难模仿，显式scratchpad并非每个任务都受益，局部记账错误还会丢失正确候选并重复耗尽预算。应分别验query质量、状态/复制一致性、readout与独立终答，再验跨任务迁移；原对照未获得后者，短视EIG也不等最终效用最优。任务模型与合成轨迹、teacher推断/查询搜索、额外scratchpad tokens、SFT及全部评估都付费，支持空间、状态可靠性或总预算不合时，保留已核程序readout、完整交互监督和原student，不由更低模仿loss或更强teacher排名签发通用主动推理。
<!-- source-family:SF-2026-ARXIV-2611-01245 -->

若发布teacher对任务很强、固定student却难以消费其输出，还可以先准备另一份专供蒸馏的teacher，而不只更换student目标。一条[受限视觉蒸馏分支](https://arxiv.org/html/2506.23041v1)保留attention路径，降低各层MLP输出相对权重并提高skip权重，再以扰动邻域的训练目标适配teacher，最后让student学习其输出。它允许teacher本身得分下降而student改善，但不由此证明teacher已恢复真实输入信息：像素重建和激活聚类只是所选表示/decoder下的代理，不是精确互信息或因果机制。应保存原teacher、重权/适配版本、搜索与student配对，并在独立任务上同时比较原student、普通teacher蒸馏和新teacher蒸馏；多checkpoint各训student再择优也须计入预算。teacher额外梯度、proxy训练、全部选择和蒸馏全付费，较小目标数据与部分任务仍可反退；净收益不稳时，保留原teacher/普通KD或原student，不把教师独立排名、更低重建误差或局部重权签发普遍可教性。
<!-- source-family:SF-2025-ARXIV-2506-23041 -->

Teacher的能力排名之外，还应区分它相对student Base新增了哪些分布偏好。固定同一大teacher起点，比较其Base、SFT和RLVR快照；还可将后训练前后的log-prob差加到student Base上，构成只转移该增量的归一监督分支。[受限OPD对照](https://arxiv.org/html/2610.25651v1#S4.SS2)显示这会改变目标学习与OOD保持的取舍，但低OOD/目标JS比既不等目标学好，也不是无遗忘证书；JS只在冻结的有限prefix人口上测量，不能由相关性授整个能力空间安全。Teacher的响应习惯还会遇到student支集限制，首位偏好在TopK外时只传负反馈可妨碍学习；去首位信号有局部收益也有反退，不应变成统一recipe。原teacher训练、全部分布前向、student rollout、支集处理和独立新旧任务回归都付费，相同epoch不代表全链等预算。增量迁移、支集或质量不合时，保留原student、已验teacher与verified targets，不让更强teacher或更低分布漂移单独决定采用。<!-- source-family:SF-2026-ARXIV-2610-25651 -->

监督构造还可以让 student 先判断自己需要多少 teacher 前缀。完整长轨迹最容易保存推导，却可能混入 student 无法利用的后段探索；一条分支按句切分 teacher trace，以 student 的 ENOUGH/NOT_ENOUGH 判断二分选择前缀，再让同一 student 在该前缀条件下补全，只保留最终答案通过 gold 检查的 `prefix + continuation` 作 SFT target。这不同于只监督截断 trace 或屏蔽 loss 位置：被保留的 teacher 前缀与 student 补全共同成为新演示。Self-judge 只提议边界，答案过滤也不验证每步推导；若判断不单调，二分结果不能称为最短 sufficient prefix 证书。<!-- source-family:SF-2026-ARXIV-2601-10064 -->

构造新 target 要支付 teacher、前缀判断、补全和答案筛选成本，失败样本的丢弃还改变训练人口。P-ALIGN 的受限数学任务与两个 7/8B student 中，只用 teacher prefix 或只用 student continuation 会退步；固定前缀变长对较难题有益、对较易题却可有害，说明边界依赖任务和 student，而不是“越短越好”。搜索比线性扫描快不等于 serving 加速，最终 target 较短也不证明总训练降本；小 student 的判断能力、gold 可靠性和不确定性仍须另测。边界判断失稳、筛选覆盖不足或准备预算不划算时，完整 verified CoT、可核的固定前缀或原 student 继续成立。[必要接口与反侧](https://arxiv.org/html/2601.10064v1)见 §3.2、§5.2–5.3 和 Limitations。

另一种边界选择不请求 teacher 前缀，而从 student 初始化自身产生的成功轨迹里保留最早正确回答结论的前缀，再以它做监督。[STOP 的受限离线构造](https://arxiv.org/html/2605.13165v1)先按规则切节点，借 ground truth 与标注模型判哪些节点真正回答了问题；树结构主要用于事后分析，不是部署时可读取的正确性 oracle。这里的最早只相对既定切分与标注，不保证逻辑充分或未知答案时可无损停止，初始化 self-trace 也不使后续 SFT 全程严格 on-policy。标注错误可进入 target，后到修订改变正确结论的标注措辞仍保留 gold，不能倒填成首发已有的线上能力。作者不同监督源的 epoch 预算不一，部分难题/模型与未剪轨迹或原模型相比退步，正文与附录的局部数值也不拼成独立显著性。Best-of-K 生成、gold/节点标注、训练与完整推理均付费；标注支持、任务质量或净预算失配时，保留完整 verified trace、原 student 或经校准的显式 verifier，不由较短输出批准可部署 stopping 或普遍加速。<!-- source-family:SF-2026-ARXIV-2605-13165 -->

候选监督也不必只来自现成teacher或同一模型的多次采样：先从共同起点训练一份短链模型，再在它与原长链模型的兼容参数之间取有限插值点，各自生成同题答案，用已知答案筛选后，把所选完整链和答案交回单模型SFT。[DART的受限分支](https://arxiv.org/html/2511.01170v1#S3)改变的是离线候选producer，部署不必保留整份插值池；但参数的线性组合不保证行为、正确率或逐题长度线性，更不把正确终答认证为每步推导忠实。两端起点/tokenizer、插值系数、生成配置、全部候选与选中target须共同保存，没有正确候选的题不能在报告中静默消失。<!-- source-family:SF-2025-ARXIV-2511-01170 -->

选择偏向短链的插值点，与直接比较每份已生成正确链的实际token数，是两种不同selector；平均长度随系数下降，也不能证明某题选到了最短充分推理。[后到版本的选择式](https://arxiv.org/html/2511.01170v2#S3.SS4)把原稿印式的min改成与文字一致的max，只解决这项定义冲突，不授未知答案时的最优停止。应冻结实际规则，分别验正确率、链长和完整输出长度；teacher压缩、两端训练、融合/加载、全部候选与gold筛选、最终SFT和独立回归都计费，少reasoning tokens不等服务提速。兼容性、候选覆盖或净质量失配时，保留普通verified demonstrations、完整链与原student，不由SFT名称、一个参数旋钮或较短输出批准普遍稳定、无损与最小计算。

Teacher 的选择还可以沿已保存的训练轨迹变化，而不必修改发布 teacher。一条分支从 teacher SFT checkpoints 中动态选择目标：同时衡量其与最佳 teacher、当前 student 输出分布的 KL 距离；再用固定 student-SFT anchor 与所选 teacher 在 gold sequence 上的 loss ratio，经 sigmoid 提议 teacher-KL 与 gold-CE 的混合权重。[Scheduled Checkpoint Distillation 的接口](https://arxiv.org/html/2601.10114v1)因此分别控制“本阶段跟哪个 teacher”和“本样本跟 teacher 还是 gold”。后一个 student anchor 固定，不是当前训练 student 的在线 loss；KL 代替 risk 差是启发式，也不由学生优势减教师优势的分解恒等式证明学生必然超越 teacher。<!-- source-family:SF-2026-ARXIV-2601-10114 -->

动态选择增加 checkpoint pool、probe forward、目标切换与固定 anchor scoring 成本。Llama 8B→3B、A800 80GB 的局部对照匹配基础调度与训练步数，但未披露完整 probe/GPU 时间；SCD 在 JMMLU 和 RRTNM 低于固定 checkpoint 顺序，加入自适应权重后 CRADE 也低于 SCD，平均分仍未超过 teacher。最佳 student checkpoint 的选择人口和 seed 不明，无完整 AW-only factorial，不能把全部净收益单独归于权重。gold、checkpoint 距离或预算不稳时保留最佳固定 teacher、固定 checkpoint schedule 与原 student；下一条发布方校准分支则改变 teacher 本身，不能与这里的目标选择混为同一机制。

历史教师也可以共同参与一次监督，而不是每阶段只选一个快照：先用固定 validation labels 给旧 checkpoints 排序，再按每份 correct-example set 相对已选集合新增的覆盖量，为其预测分布配权，最后与 gold cross-entropy 混合。这种增量覆盖只是在该标签人口中分配教师权重，不认证每个预测为真；只有标签、覆盖集合与旧教师相对顺序保持时，零新增覆盖才支持永久去掉一份教师。[VISTA的有限分类对照](https://arxiv.org/html/2604.12044v1)保留这份条件，不能把 raw integer count 与归一化 threshold 混成精确剪枝 recipe；Light 的所测质量仍略退，较少 checkpoints 也不等较少显存 bytes 或全训练时间。历史预测存储、validation评分、混合权重选择、训练和旧任务回归都付费；任务、标签或排序变化时重新计算覆盖，保留原固定教师、gold监督或完整候选池，不把静态分类覆盖结论外推为非静态LLM任务的无损剪枝。<!-- source-family:SF-2026-ARXIV-2604-12044 -->

目标选择也可由部署 reasoning mode 的预算来分区，而非只按当前 student 与 checkpoint 的距离选择一个 teacher：先在较宽预算下训练，再逐阶段压缩预算、保存对应 teacher；整合时均匀采样 mode，让 student 在该 mode 下生成 prefix，再由该预算对应的 teacher 在同一 prefix 上提供 next-token 监督。Teacher identity 因而同时绑定预算、checkpoint 与条件采样人口，不能把多个目标混成无身份的平均；merge 初始化也不是这些监督调用的替代。[ORBIT exact-v1](https://arxiv.org/html/2601.08310v1) 的有限对照支持这个分工，但一次压缩循环不认证全 Pareto frontier，mode 提示不提供线上 hard-budget 保证；同 merge 初始化的 offline 蒸馏与 on-policy 分支稳定性/收敛相近，不授后者普遍更稳或 mode 越大必然更准。教师准备、阶段 RL、merge、student rollout、逐 mode teacher forward 与训练均付费，图中对齐 tokens/samples 不等全链总费用匹配。Mode 条件、教师覆盖或 held-out 质量失配时，保留固定 teacher、已验证 offline trace 与原 student，预算执行仍由独立推理 consumer 验收。<!-- source-family:SF-2026-ARXIV-2601-08310 -->

蒸馏权重还存在一个可以精确分析、但不能直接推广到 LLM KL 的边界：同一设计矩阵 `X`、相同正 ridge penalty `λ` 和平方损失下，teacher与pure-distilled fit构成affine路径 `(1−ξ)f_teacher+ξ f_PD`，`ξ`可以为负，因为两项权重之和仍为1，目标的正定二次Hessian没有改变。[有限ridge结果](https://arxiv.org/html/2602.17565v1#S2)以teacher/PD的残差风险与相关项决定oracle最优权重；两预测一致时无收益，固定λ的oracle可选原teacher不变，也不证明严格胜过已调优的最佳ridge。负ξ可纠正过度shrinkage，不是给任意非线性网络、概率target或KL项使用负权的许可证。它进一步用两次fit的GCV残差和degrees-of-freedom估计权重，省去逐ξ重训，却仍要付PD拟合、trace/求解和数值检查费；比值分母接近零须稳定化或回退固定混合。GCV一致性依赖IID、有界谱/矩、比例渐近和同分布测试；oracle有限恒等式允许OOD，不等训练数据估计器已认证OOD风险。原UCI与冻结ResNet特征的ridge实验只支持该局部分支，不能自签生成式self-distillation。分布、损失或线性接口不满足时，保留独立held-out调参、固定非负混合或原student，不以训练代理下降替代实际效用。<!-- source-family:SF-2026-ARXIV-2602-17565 -->

校正蒸馏target时，还须声明它是否依赖正在更新的student，而不能只称teacher已冻结。若用source与student的预测差去修正另一proxy，source/student一致时这项差可为零，即使proxy任意错误；这不是proxy误差的可识别估计。[TimePD的受限反侧](https://arxiv.org/html/2510.05589v1#S3)提示，应分别保存三路输出、校正方向/系数及stop-gradient身份：对依赖student的target两侧都反传，与先detach修后target再拟合，得到不同梯度，特殊系数还可消掉student的更新；原式与算法未闭时不私补完整执行配方。相同预测或扰动一致不认证去噪/跨域不变，source-free也只排除再读原source数据，不自动排除target标签、教师参数或外部信息。三模型前向/驻留、梯度或Jacobian正则、选参训练和独立标签/误差回归都付费；校正资格、数值或真实质量不稳时，保原固定teacher、可信监督和未经该校正的student，不由代理共识、较低蒸馏loss批准真值、无监督适应或隐私。

<!-- source-family:SF-2025-ARXIV-2510-05589 -->

固定监督源还可以把干净输入与扰动输入接到同一份目标，而不让两个当前预测互相追赶。一条[受限迁移鲁棒化分支](https://arxiv.org/html/2511.11009v1#S3.SS4)先用有标签source与无标签target训练迁移teacher，再冻结它：student在扰动target上的预测拟合teacher的干净输出，在干净target上另保持feature与预测一致。这样移走的是teacher随robustification更新的反馈，不是让student的两份梯度独立。教师对真实target的误差仍留在风险界中；低entropy只增加其监督权重，不赋予无标签预测真值，错误且自信的teacher也可能被稳定继承。

阶段分离的验收因此应同时比较干净能力、指定扰动下的结果与冻结teacher本身，而不能只看两路输出更接近。用整个无标签target集适配后再在同集测量，是transductive支持，不认证新图像或未知攻击；训练用pseudo-label造扰动与测试用真实label的权限亦须分开。原文承认teacher近似和known-attack条件，局部干净退步及跨攻击反侧不能被“理论保证”抹掉；打印更新/扰动参数未闭时，不私补成完整可执行配方。原迁移训练、双模型驻留与前向、所有攻击内步/后训练及独立clean/robust回归均付费，on-the-fly不是瞬时免训练。teacher支持、实际攻击或净质量不合时，保留原迁移checkpoint、可信监督/普通蒸馏与独立发布检查，不由较小一致性loss批准普遍无损鲁棒或实时安全防火墙。

<!-- source-family:SF-2025-ARXIV-2511-11009 -->

Teacher 也不一定是固定的监督源。如果发布方同时关心任务效用和 student 是否容易复制，可以先冻结原 teacher 与校准目标，再单独更新一个待发布 teacher：任务 reward 维持其行为价值，回到原分布的 KL 项限制漂移，兼容性项则调整其输出对特定 student 的可教性。兼容性项符号改变会导向相反选择，因此它是 teacher 版本与发布策略的控制变量，不是 student loss 里的普通超参数；校准完成后仍要另训 student 并分别验收 teacher 效用与 student 学习结果。<!-- source-family:SF-2026-ARXIV-2604-18963 -->

这种 teacher 校准要支付额外模型更新、proxy 选择与后续蒸馏成本，还可能为了降低可教性牺牲任务效用。跨 tokenizer 的 sequence score 可以各自评估同一生成文本，但不等于 token 概率逐项可比；受测错误轨迹与有限模型结果也不证明任意外部 student 无法蒸馏，更不构成通用知识产权保护。若发布效用、版本约束或校准目标不稳，保留原 teacher、普通蒸馏与独立访问控制仍是合理选择；不能把“难蒸馏”替代安全或授权边界。

Teacher的可教性还取决于它在哪些状态提供监督：让student自己采样prefix消除了部分训练—生成暴露差，却不会自动使teacher善于接续这些可能出错的状态。一条受限准备路径先采集student的不同长度prefix，只把teacher续写部分当RL action，以可验证终答奖励适配teacher，再冻结它供原OPD使用；prefix是条件，不是要模仿的错误示范，gold也不进入后续蒸馏context。[SPTA的匹配控制](https://arxiv.org/html/2611.03133v1)区分了clean任务teacher-RL和prefix条件适配，但恢复终答更准不证明逐token target已校准，缺同长度teacher/其他模型prefix控制也不识别学生来源的唯一作用。独立解题与条件恢复须分验，原对照中前者可退；按完整rollout未来长度截取prefix，亦不能未经同prefix测量就假定student自续精度恒等clean基线。采样、被舍弃rollout、teacher适配、全部OPD与验证均计费，刷新prefix同时继续训练不算免费独立增益。教师恢复、原能力或净预算失稳时，保原teacher、已验prefix筛选/普通OPD或直接可信监督，不让更强独立teacher或一个恢复均值批准通用蒸馏可靠性。
<!-- source-family:SF-2026-ARXIV-2611-03133 -->

同一student的稀疏标签预算还可先用于训练较强teacher，再以forward-KL warmup把student接到可学习区域，随后在student自有prefix做OPD，最后另验是否还需要student RL。[有限数学对照](https://arxiv.org/html/2605.12483v1#S5)支持这条上游reward与下游dense监督的条件分工，却不证明标签永远应全部上移：部分切片OPD-only更好，student继续RL仍可能补teacher偏差。固定student与标签数不是匹配teacher训练/所有rollout的总compute，SE也不是训练种子不确定性。Teacher RL、两阶段桥、词表概率与后续RL均付费，KL小不等原能力无损；teacher转移不良、warmup/预算或独立质量失配时，保留直接student RL、普通SFT/OPD及原checkpoint，不从局部数据分配排序推出普适upstream原则。<!-- source-family:SF-2026-ARXIV-2605-12483 -->

同一模型的跨模态条件也可以构成监督两支，但不能把各自生成的轨迹按 token 序号硬对齐。先由 audio-conditioned student 采样轨迹 `y`，再在同一个 `y_<t` 上，分别计算 audio 与对应 text 条件下的 next-token 分布；两支使用同一词表与模型，却拥有不同输入条件。这样比较的是 student 实际访问状态上的条件差异，不是“两种答案意思接近”就具有逐 token 对应，也不是换一个更强 teacher。Prefix provenance、输入配对、KL方向与目标分支更新规则须一起保存；文本分支提供监督而非事实真值。<!-- source-family:SF-2026-ARXIV-2601-16547 -->

高 divergence 位置与早期位置可获得更大监督权重，但 KL 大不等于语义关键，token 对齐也不等于终局答案正确。[CORD exact-v1 §3.2–3.5/§4](https://arxiv.org/html/2601.16547v1) 的有限音频推理实验支持这一接口及局部 collapse 反侧，不认证所有音频能力无损；对应文本、双条件 forward、rollout 与可能的 sequence judge 都有成本，文本目标是否 stop-gradient 也不能从共享参数公式猜出。输入不是语义对应、目标分支不可靠或音频能力回归时，应回退配对 SFT、普通蒸馏或未更新 checkpoint，分别验收模态 utility 与最终任务结果。

Teacher权重冻结，也不意味着监督仍来自独立的原语言路径。视觉语言适配中，可让原LM的text queries逐层读取student产生的multimodal K/V，以共享记忆提供vision-conditioned监督，再按数据来源决定是否采用该teacher信号；此时memory provenance、层坐标与来源资格须进入objective身份，teacher和student的一致不能作为独立真值。[受限选择性蒸馏对照](https://arxiv.org/html/2604.00829v1)支持这个无部署新增adapter的训练分支，却同时改变uniform/selective的权重与温度，不能把净差额全归于选择器；OCR、DocVQA及部分语言任务仍退步。部署撤去teacher不消除训练中的双模型forward、activation与memory费用。来源信号失配或模态/语言回归时，保留原student、可靠配对SFT或经单独验收的统一KD，不从语言平均恢复推出全部能力保留。<!-- source-family:SF-2026-ARXIV-2604-00829 -->

### 协作构造样本需要逐 Span 的生成责任与回滚边界

完整 teacher demonstration 在风格与能力分布相容时简单可靠；两者错配时，可以在同一 committed prefix 上让 student 生成 style span、teacher 生成 capability span，由 boundary predictor 检出跨界后回滚，再移交 producer，最终答案仍由 student 生成。这个接口改变的是 SFT 样本怎样被构造，而不是只给完成后的文本标一个 teacher 名；producer revision、局部责任标签、边界判断、撤销规则和最终答案来源应与监督 artifact 一起保存。

teacher 的 style/capability 标注是训练来源，不是客观可分的因果能力；边界误判可能撤销正确文本，跨 tokenizer 的末词裁切也不保证分布等价。`arXiv:2604.14164v1` 的 TESSY 受测 GPT-OSS120B→Qwen3-8B / 32 H200 / 40K output cap 中，GPQA 60.16→59.34 仍退步；生成 token 归属比例不能代表完整 teacher 调用成本，多模型构造和标注也有费用。student/teacher 错误须另行验收；分段不稳或合成成本过高时，完整 teacher 样本、真实数据混合与既有容量/表示匹配路径继续成立，不把协作边界当质量保证。

<!-- source-family:SF-2026-ARXIV-2604-14164 -->

教师多看一份训练期特权信息，也不保证其固定伪标签更适合学生：额外特征弱或含高维噪声时，先拟合 rich-view teacher、再让学生追随，会把 nuisance 一并传下去。一个受限替代让 deployment predictor 与 rich-view predictor 在同一目标下耦合：学生读取有标签真值及无标签伪响应，教师再向当前学生的无标签预测校准，但必须受有标签误差约束。联合表达的是相互约束的目标，也可以交替求解，并不是必须一次同时更新全部参数。

[Coupled Training 的必要条件](https://arxiv.org/html/2605.23268v1#S1.SS1)要求无标签样本仍有配对的两种 view；平方损失与凸函数类下的分析不自动覆盖非凸 LLM 蒸馏、域移或缺失特权特征。约束过紧仍会转回强制追随 noisy teacher；放松到允许同一 predictor 时才有回退有标签监督的路径。两模型拟合、校准参数选择与独立验证增加费用，不能由更多无标签数据或训练目标下降保证真实风险改进。配对、质量或成本条件不足时，保留已核教师、普通有标签训练或降低伪标签权重。<!-- source-family:SF-2026-ARXIV-2605-23268 -->

### 多 Teacher Debate 把 Supervision 变成版本化的集体状态

单教师在学生已经访问到的 on-policy state 上提供分布，接口简单、成本可控；但教师自身偏差会直接进入学生。一个条件分支让多个教师先在同一 student state 上提出并互相挑战，再冻结 privileged distribution，随后按任务选择 JSD 或 reverse-KL 蒸馏。Teacher ensemble 拥有监督提案，debate transcript 与聚合策略形成版本化 artifact，学生当前 rollout 仍定义训练分布。

它以多倍推理、教师相关错误和聚合规则偏差换更丰富的反例；共识也可能只是共享盲点。低成本、领域稳定或单教师已有强校准时，原路径仍合理；agent trajectory 还必须按 step 对齐，不能把未来信息泄漏给较早状态。现有 exact-v1 只支持作者的模型、任务与聚合设定，不证明 debate 产生真值。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01347 -->

多教师不一定要先辩论，也不必按prompt领域把整段rollout交给同一位教师。在student实际访问的prefix上，可分别形成各teacher对已采样token的log-policy correction；再用teacher相对共同post-training前base的变化方向，与teacher相对student的教学方向是否正向对齐，选择当前token的监督来源。筛选集合和集合内权重是两个步骤，所有teacher都未通过时，该token不贡献这一路OPD signal；它改变监督分配，不让teacher接管rollout或把对齐分数认证为正确性。

这种选择仍依赖共同base、局部top-k support和阈值，增加各teacher、base的前向与metric成本。低entropy可以只是某teacher固有尺度较小，支持交集过窄又可能排掉有用差异；作者有限同family实验也有单指标和消融反退。相同步数、每token费用与整段训练成本应分别报告，跨domain routing mass不能替代独立质量证据。Base不可比、支持失配或质量回归时，domain-label单teacher、均匀聚合与现有debate路径继续成立，不把label-free routing称作通用专长或真值oracle。[方法与反例](https://arxiv.org/html/2609.30837v1) <!-- source-family:SF-2026-ARXIV-2609-30837 -->

选定教师和权重，只确定了当前 loss 的监督，并不确定这一步的参数改动。域内按 token 平均仍会让长回复取得更大份额；多教师分别得到的梯度即使不相似，也可能因共用 Adam 的历史动量，让模拟更新看上去同向。诊断时固定学生参数、前缀人口与 optimizer 状态，先比较原梯度，再把实际一步更新与同状态下零当前梯度的更新相减，区分本批监督新增的作用与历史推动。[有限多教师对照](https://arxiv.org/html/2610.02179v1#S4.SS2)中，原本同向的更新在扣除历史基线后近乎不相关；换成共同输入时相似度又改变，说明输入人口也不能忽略。这个局部控制不证明哪种 optimizer 普遍更好；保回复上限、各域质量、尾部监督及完整训练成本，数值或各域结果不稳定时保已验证的权重和 optimizer。<!-- source-family:SF-2026-ARXIV-2610-02179 -->

已合并 specialist 参数时，行为差距也不一定代表仍有能力值得迁移：student 可能在指定 verifier 与人口上已追平 teacher，却仍保持非零 token 分歧。另一分支固定 teacher 的校准得分，用现有 student rollouts 的 verifier 结果维护各 domain 能力 EMA、初始 headroom 与历史最佳；剩余能力差控制监督强度，估计退步时再有界增强，同时另按 response-token 份额处理长度差。[CA-MOPD 的有限当前对照](https://arxiv.org/html/2610.26950v2#S3)保留 teacher 的原 token 方向，不令 domain 均值取得逐 token 真值。Teacher 校准与变化 training batch 不完全同分布，historical max 又可能放大噪声；主要收益中 merge 初始化很强，分配最多的 code 仍退步，guard 重建也不是独立消融。校准、verifier、状态保存与全部 teacher 前向均付费，调低 weight 并未跳过 teacher 计算；能力估计、已知 domain 路由或独立回归失配时，保留固定 teacher、token-share 平衡、原 merge 或已验证 student，不由低分歧/小 headroom 宣布能力饱和、无遗忘或自动降本。<!-- source-family:SF-2026-ARXIV-2610-26950 -->

专家参数也可以持续参与蒸馏的更新路径，而不只提供合并初始化：将模块权重概念上写成W=B+Σα_kτ_k，冻结同基座专家的task vectors，同时训练完整B与混合系数α。一条[受限多教师OPD分支](https://arxiv.org/html/2611.03953v1#S3)让同一student loss的梯度既更新自由权重，又以与τ的内积更新系数；所有域共同决定每个系数，不是各专家只控制本域。因B仍自由，模型不被困在冻结专家的affine span，新增的是优化偏置而非更大的模型类，也不是仅学习一份静态merge比例。

实现还须绑定两路optimizer与实际materialization：原文保存完整W、同一pre-update梯度分别形成两路更新，再加系数引起的增量；与显式优化B的等价依赖zero decay，纯SGD的低rank预条件解释不能直接移给Adam与独立clipping。系数单训与权重单训都不等共同训练，有限四域中仍有分项反退，较细系数也不总更好。专家checkpoint/τ流式读取、全部teacher与student rollout、两路状态及新旧域回归均计费，少系数不等少完整训练状态；坐标、domain路由或净质量预算不合时，保固定merge初始化的OPD、普通student或独立专家，不由方向可学、平均recovery或静态导出批准全域无损与普遍加速。<!-- source-family:SF-2026-ARXIV-2611-03953 -->

多模型学习也不必只把能力合入一个student：可让两个待交付policy轮流生成自身rollout，以当前成功路径和同伴critique条件化self-teacher，再把监督送回各自原prefix。[受限双向蒸馏分支](https://arxiv.org/html/2606.14368v1#S3)按独立验证人口上的相对能力缺口决定同伴本轮是否提供反馈，未过门时退回单模型自蒸馏；这限制反馈资格，不把domain均值或问题中出现的anchor词认证为逐题真值。双方会随训练改变，必须共同保存tutor快照、更新顺序、反馈过滤和验证人口，并分别回归每个policy的各域能力，不能由合并均值上升掩盖原强域退步。该交互只在训练中发生，不要求部署双方继续协作；全部成功判定、两份rollout、peer/self-teacher调用、校准和checkpoint交换都计费。反馈、快照或任何一侧质量失配时，保留冻结teacher、独立自蒸馏与原policy，不由有限任务上的mutual improvement批准普遍Pareto安全、免外部监督或无遗忘。
<!-- source-family:SF-2026-ARXIV-2606-14368 -->

比较蒸馏与RL的效率，先要固定究竟在生产哪份能力产物。每token的dense反馈要支付teacher评分，回复变长还会放大后续全部费用，较少rollout或optimizer step因此不保证较少FLOPs。若teacher就是同一student已经训练出的单域GRPO checkpoint，把它重新蒸馏回起点即使distillation阶段极快，也已经先付成本得到了目标模型；这种倍率不能当整条训练更省。多域则可能需要另一份产物：各自擅长不同任务的specialists都不能单独服务共同目标，合并后的student新增了组合价值，此时才应把全部expert训练加distillation与joint-RL同目标比较。一组受限vanilla top16 reverse-KL实验支持这条成本边界，而不否定其他divergence、trajectory设计或异步实现；名义矩阵FLOPs也不等墙钟。Teacher历史/大小、生成长度、数据与rollout预算、最终各域质量和全流程成本须共同报告，净效用未胜时保joint RL、固定teacher或原已有模型，不从distill-only倍率签发通用降本。[08453 §3–6/Limitations](https://arxiv.org/html/2611.08453v1)
<!-- source-family:SF-2026-ARXIV-2611-08453 -->

### Rollout-conditioned Distillation 应按证据归因，而不是整段照抄

完整模仿 teacher answer 在 teacher 稳定且 student 访问相同状态时最简单；当 rollout 中只有部分 token 由外部
reference 支持时，统一 token loss 会把正确、猜测和遗漏混成同一监督。一个更受控的分支，对同一 student
rollout 分别计算有/无 reference 条件下的 token likelihood 差，将增益大的 token 视为局部证据支持；对于 rollout
完全漏掉但 reference 明确要求的事实，再加入稀疏 omission anchor：

```text
student rollout
→ compare reference-conditioned / reference-free token likelihood
→ weight locally supported tokens
→ add sparse anchors for omitted authoritative facts
→ validate retention and capability regression
```

它比整段答案蒸馏更精确，却仍继承 reference 错误、likelihood calibration 和权重阈值偏差，并增加双路推理成本。
高风险事实仍需 retrieval 或外部 evidence；teacher/reference 不可靠时，应回退人工核验数据、普通 distillation
或不做参数注入。该机制只在披露的知识注入与 retention 任务中得到支持，不证明参数已经成为可审计事实库。

<!-- source-family:SF-2026-ARXIV-2607-24771; daily-trace:papers/2026/07/29/README.md -->

当模型已先学会 proxy 任务时，另一条局部分支用 label-balanced mean reference 与任务投影选出 decision heads，再选择更新这些 heads 或同数量的近零贡献 heads；两者还更新 LayerNorm，其余参数冻结，但完整 forward 并未剪去。难迁移任务可能更依赖原 decision scope，较易迁移任务则可能利用其外的塑性；这不是由 circuit 排名直接获得的通用选择规则，初始 competence 不足时，更深的更新范围也可能伤害源任务。有限小模型、单 token 标签实验中的事后 test 择优不授权部署时自动选分支；reference、发现样本与独立验证要分账，总 discovery 与训练费用也不能由 trainable 参数比例推算。scope 或保留能力的独立检查失败时，仍可回退普通 full SFT、adapter 或原 checkpoint。[必要机制与反侧](https://arxiv.org/html/2601.08146v1)

普通 SFT 不约束行为增量在参数中的位置，事后找到相关 circuit 也不等于因果必要。Loss-Constrained Dual Descent 在 utility budget 下联合优化 routing mask 与 weights，把目标行为压进 sparse carrier；随后 SFT-Eraser 用 carrier-channel activation matching 的 soft prompt 在推理时反转该行为。它以专门训练、mask artifact 和 trigger governance 换可控性；carrier 稀疏性、utility 或 held-out behavior gate 失败时回退标准 SFT checkpoint、adapter rollback 或外部 policy。

证据覆盖作者选择的 safety/fixed-response/style behaviors 与多个 model families；不证明 standard SFT 自带可逆 carrier、未知行为可定位、soft prompt 无副作用或安全策略可被无条件关闭。 PLATFORM-SECURITY 拥有 trigger/authorization；TRAIN-SFT 拥有 behavior-carrier training mechanism。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06632 -->

### Offline Distillation 必须校正 Student 实际访问的分布

固定 teacher dataset 在 student policy 与采集策略接近时简单有效；训练推进后，student 真正访问的状态可能与离线数据
分布分离，使常见区域被过度重复、关键区域缺信号。distribution-corrected distillation 用估计权重调整离线样本贡献，
权重器只拥有 training reweight 权，不能把估计分布冒充部署真值。它降低部分 mismatch，也引入 density-ratio 方差、权重
爆炸和支持集缺口；重叠不足时应截断权重、补在线数据或回退普通 SFT。现有证据限作者 Method、模型和实验。

<!-- source-family:SF-2026-ARXIV-2605-14071 -->

黑盒teacher只能提供完整回答时，可以由判别器从同prompt的teacher/student回答比较中学习sequence reward，再用fresh student groups更新policy。Policy不断变化会让奖励负侧只看最新错误；一个条件分支保留有限的完整历史比较，让它们替换固定判别batch中的部分fresh rows。历史prompt、teacher答案和student负例不能拆散，池容量、生成step及启动时实际混合比例也要保留；这些旧样本只训练reward model，不直接进入policy update。

这改变了奖励相对于哪种负侧分布定义，而不是消除非平稳性。理想density-ratio要求完整正support与足够score容量；降低variance还必须大于历史bias，旧比较也可能锁住陈旧偏差。Group normalization会去掉共同offset，只有ordering或相对spacing变化才改变相应更新。作者有限judged-chat对照与common probe支持这一分支，但不认证truth、普遍稳定或完整计算费用匹配；bias、coverage或真实质量失配时，缩小/刷新池、回退fresh-only reward或监督蒸馏，保留独立验收。[方法与条件](https://arxiv.org/html/2609.30864v1) <!-- source-family:SF-2026-ARXIV-2609-30864 -->

### Teacher/Student 混合 Occupancy 是离线与纯 On-policy 之间的分支

Offline SFT 使用完整 teacher trajectory，在 teacher 与 student 访问相同状态时最便宜、最稳定；长程 tool
interaction 中，student 的早期错误会改变后续 state distribution，使稠密 teacher label 落不到部署时真正
访问的 prefix。纯 student on-policy distillation 能覆盖这些状态，却可能在冷启动时持续产生无价值或不可恢复的
轨迹。DAgger 提供中间分支：随 iteration 衰减 teacher intervention，在每个 turn 选择 student 或 teacher
执行，或让 student 控制 prefix 后由 teacher 接管；无论谁执行，teacher 都为 visited state 提供 action label，
student 再以监督损失更新。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12913:start -->
这里有两类不能混淆的 owner：mixture rollout policy 决定 occupancy，teacher 只提供 label，environment 或
verifier 才决定 outcome。该分支以额外环境交互与 teacher inference、复杂 trajectory/version identity、teacher
bias 和 context overflow 风险，换取 covariate-shift 修正与早期恢复。teacher/student occupancy 已接近且成本
优先时，offline SFT 仍成立；teacher 不可用时可回退 student-only on-policy distillation 或 RLVR，并接受
sparse-feedback 边界。现有证据只支持受测 Qwen3 students、固定 teacher 与 OpenHands/SWE-Gym/
SWE-Bench Verified，不能证明跨 Agent domain 或高风险代码自动发布。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-12913:end -->

混合 occupancy 内部，还可让整轮动作的实际生产者决定蒸馏方向：在 turn 边界抽取 teacher 或 student，执行该轮动作并接回环境 observation；teacher 轮按 KL(T||S) 学示范，student 轮按 KL(S||T) 约束自己的输出。[受限多轮对照](https://arxiv.org/html/2606.15912v1#S3)把这种配对与随训练退至零的接管概率结合，最后再在纯 student rollout 上训练。中途的 history 仍由此前两类动作共同形成，不能将每个 student 轮当作纯 student occupancy，或把混合状态简单拆成两份独立轨迹；teacher 的高概率也不授动作正确性。固定混合率提高 partial score 时还可能降低整任务成功，cosine 或两种 KL 的局部优势并非通用最优。教师评分与接管生成、环境交互、history 裁切和完整训练验证均付费，局部墙钟曲线不认证所有任务提速；状态支持、教师质量或预算不合时，保留可信离线示范、较弱 DAgger 或纯 student OPD，并由真实 outcome 而非较低 KL 验收。信息注入还会暴露不同于恢复部署错误的冷启动：在同一已采prefix上，reverse-KL对student极低概率token的直接logit信号可很弱，改forward-KL也不自动让后继目标prefix被访问。[受限对照](https://arxiv.org/html/2611.00852v1#S4)因此把训练loss与rollout来源分别设控制，再让停止梯度的token分歧门同时混合teacher采样与两种KL；这里改变的是信息曝光与局部更新，不是原RKL有不同最优点、目标永远学不会或teacher内容已获事实认证。双engine驻留和新增teacher采样均付费，有限同epoch/更短输出的步时接近也不授净省；新知识支持、teacher质量或预算失配时，保可信teacher-forced目标、已验混合或纯student路径，并另验完整closed-book与旧能力。
<!-- source-family:SF-2026-ARXIV-2611-00852 -->

<!-- source-family:SF-2026-ARXIV-2606-15912 -->

即使 teacher 固定，student-only rollout 也可能把蒸馏信号带入自强化的重复区。按 teacher 与 student 的 token log-probability 差提供 reverse-KL 信号时，重复 token 的有利局部分数与更高访问频率可能共同放大其梯度份额；生成预算耗尽的截断轨迹随之变多。这里要区分正常的长推理、重复退化与预算截断，不能把删去所有长回答当作稳定化。一个受限分支在原 on-policy 蒸馏之外，加完整可信解答的 off-policy SFT loss，再用固定 reference 的分歧约束限制漂移；它与让 teacher 接管 rollout 来改变 occupancy 的 DAgger 是不同选择。<!-- source-family:SF-2026-ARXIV-2604-08527 -->

[Stable-OPD 的有限对照](https://arxiv.org/html/2604.08527v1)支持这条稳定化分工，不证明所有 OPD 必然崩溃，也没有单独的 mixture-only 消融来认证每项收益。其机制推导忽略 clipping，重复率的精确定义仍有冲突，部分配置后期也出现轻微漂移，因此不采用全局稳定或统一提升幅度的保证。完整解答来源、reference revision、rollout 长度/停止状态及两项 loss 的权重都须可追溯；额外 reference/teacher 前向和 gold-loss 训练增加费用。Teacher 或 gold 质量不足、重复/截断持续上升或任务回归时，应减少更新并保留最近有效 student、普通 verified SFT 与原蒸馏路径，不让较低 KL 或不再撞预算自行证明学会了正确推理。

Teacher 能从失败状态接管并完成任务，也不保证它在没有成功后续的条件下能给 student 原轨迹提供合适的 token 分数。另一分支先在可恢复环境中，从 student 访问的高分歧状态采样 teacher 接管，筛出可接受的 continuation；它不把这些文字直接作为 student 演示，而用 continuation 作 teacher 的 privileged context，对未修改的 student 后续 tokens 重新评分，再让不带这份 context 的 teacher 拟合该分布。修复后的 teacher 重新冻结，才回到普通 on-policy 蒸馏。这里修改的是评分器能利用的后果信息，而不是 rollout occupancy，也不同于给 student 增加 off-policy SFT loss。

[R2S 的受限对照](https://arxiv.org/html/2610.28586v1#S4)支持这条接口，但接管筛选不是正确性 oracle：不用 task reward scalar 仍可能读取环境 completion 信号或依赖 LLM judge；额外筛选数据本身也解释部分收益。挖掘、环境恢复、多次 teacher 接管、privileged scoring 和 teacher 训练都须计费，相同 student 更新步数不等总预算相同。证据限同一家族模型的三个 text-agent 环境，单次训练的重复采样也不能替代 training-seed 不确定性；不可恢复状态、选择器不可靠或净收益失配时，保留原 teacher、经核验的演示监督与原 student，不把教师行动成功、较低 KL 或新 scorer 分数当作真实 outcome 验收。<!-- source-family:SF-2026-ARXIV-2610-28586 -->

不改变student rollout或修teacher评分器，也可先选择哪些回合值得蒸馏：对parser/环境明确失败保强监督，对可执行但含糊的动作另让teacher提出skip、弱或强纠正，再以该teacher在student prefix上的token分布锐度调节同轮权重。[受限选择性OPD分支](https://arxiv.org/html/2606.19659v1#S3)把纠正需求与教师信号可信度作为两个代理，既不把可执行当任务成功，也不把较尖分布当已校准的正确率；teacher只提监督，不接管环境动作。选择后还须与总体loss尺度分责：按全部student tokens与有效权重质量归一，可避免把缩小梯度混成选择收益，却不保证总噪声必降、gate接近oracle或各组件都改善。有限对照中只选干预可优于再加confidence，较强teacher与完整方案亦有任务反退，须连同原OPD和真实最终outcome验收。所有teacher评分/额外判断、student采样、归一训练与独立回归都付费，两次rollout参照也不等全调用长度和执行费相同；监督资格、尺度或净质量失配时，保普通OPD、可信示范与原student，不由更低加权loss或少监督回合批准稳定和通用能力提升。<!-- source-family:SF-2026-ARXIV-2606-19659 -->

选择监督位置还可以由同一prefix下的teacher/student候选重叠决定，而不请teacher额外判断整轮是否值得纠正：若student的greedy候选或若干采样之一落在teacher top-k内，就给该位置整个分布的蒸馏loss较大权重，否则保较小权重。[受限接受门分支](https://arxiv.org/html/2510.24021v1#Sx4)因此选择的是位置上的监督强度，不是只模仿被接受的单token，也不是部署时speculative decoding的精确校正或无损加速。prefix生产者、候选采样/teacher集合、门值与KL方向须共同绑定，离线混合prefix不会因验过候选就变为纯student on-policy。

接受也不等正确、低熵或真实偏好；teacher错时仍可接受，增加候选数又会改变接受率和费用。小步/Lipschitz本身不能保证每步接受率严格上升：greedy有margin时足够小步可不跨边界，拒绝位权重为零且全拒绝时亦可无梯度，未闭额外条件前不采用原单调保证。整位置loss加权、共享参数与mask也不能由未加权full-softmax平稳点等同推得同样泛化。所有离线生成、teacher验证/top-k、训练/选门和独立真任务回归均付费，少loss位置不等净训练加速；门、teacher质量或原能力失配时，保普通全位置KD/可信监督与原student，不由更高TAR或较平loss截面批准知识真值与普遍无损。

<!-- source-family:SF-2025-ARXIV-2510-24021 -->

若不修 teacher 评分器，也可直接改 student 的训练 target：对本轮错误尝试作尽可能小的修订，先经独立 verifier 接受，再用错/对两份完整 prefix 下的改动 span 作局部对比，另模仿 student 自己已答对的轨迹；下轮重新采样和修订，而不长期重放最初错误池。[Projected Distillation 的有限对照](https://arxiv.org/html/2610.27467v1#S3)把“保持当前访问风格”与“取得正确完整 target”折中，但最少 token 编辑只是接近 policy 的可算代理，不是求得全局最高 student likelihood 解，未改 span 也不表示共享参数被冻结。

有限同数据对照支持刷新与正确 target 的作用，局部 contrast 却须和 self-success 监督合看，单独 mask 不是全部收益；holdout retention 只覆盖所测任务，teacher/verifier、持续 online 修订和 reference 前向均付费。其 horizon 界另假设最优 corrector 与统一 prefix 敏感性，分析的是 disagreement/CE 而非实际 diff-local DPO 组合，不能作实训收敛或无遗忘证明。缺可信 verifier、修订仍远离 policy 或 retention 回归时，保留经审校完整解答、普通 OPD/DAgger 与较小更新；多轮错误如何回溯尚未解决，不让一次终点通过签发每个改动 token 或整个能力保留。<!-- source-family:SF-2026-ARXIV-2610-27467 -->

On-policy监督的总费用还可从更新轨迹减少，而不只删监督token：若相邻checkpoint的参数位移在早期已较稳定，可在指数间隔提出沿该位移的几个更大候选，逐个以小验证集接纳非降者、遇到首次退步就停止。[EffOPD的有限方法](https://arxiv.org/html/2605.11739v1#S4)使用训练样本作这道轻量门，不保证独立泛化；事后把早期更新放大到终稿范数只是oracle诊断，不能当线上已知尺度。过度外推仍退步，方向相似、较低KL与小集不降均非正确性或全局稳定。候选求值、teacher/rollout、checkpoint及optimizer-state衔接都需验收计费，较少steps不自动兑现全费节省；方向漂移、验证不足或恢复语义不明时，放弃外推并保留原OPD/最近有效checkpoint，不由局部几何替独立任务回归。<!-- source-family:SF-2026-ARXIV-2605-11739 -->

相邻位移方向相近，还不等于后续学习只需同一低秩通道；可从训练早期的累计参数位移取右奇异子空间，再把后续梯度限制在该空间，以独立任务结果检验其功能充分性。[一个受限Qwen3推理对照](https://arxiv.org/html/2606.07082v1)中，早期rank-16约束保持OPD而损伤同窗口SFT，objective混合也比token稀疏或rollout扰动更易改变谱轨迹；这是目标相关的通道证据，不是所有蒸馏的固定rank或自动PEFT配方。BF16可见更新与stable rank依测量定义，三gate解释未构成因果定理；checkpoint、SVD、投影、teacher与全部rollout均付费。目标、模型或行为回归不符时，解除该约束、保原OPD/可信SFT与最近有效checkpoint，不让低秩或方向锁定自行批准能力保持。<!-- source-family:SF-2026-ARXIV-2606-07082 -->

同一 student rollout 上，覆盖哪些 prefix 与让哪些 token 位置接收蒸馏监督也是两个决定。均匀处理全部位置最直接；局部分支则同时观察 student 的不确定性与它同 teacher 分布的分歧，在 batch 内归一后组合为选择分数，只对所选位置归一蒸馏 loss。高熵位置不一定最需要纠正，低熵但明显偏离 teacher 的位置也可能携带监督；不过 teacher 分歧只是训练代理，不认证事实错误。按熵概率抽样与 SoftOR 的确定性 TopK 分开；另一分支以 forward KL 乘(1−归一 student 熵)构造 Q3 选择分数，再仍用 reverse KL 训练，不保证入选者都落一个固定 quadrant，也不能拼成一个不变的全 token loss。<!-- source-family:SF-2026-ARXIV-2604-14084 -->

选择改变的是监督人口与归一分母，不保证全 token 梯度无偏，也不同于在每个位置压缩需微分的词表坐标。Teacher 的完整分布与上下文前向、student rollout、分数归一和排序仍付费；较少接收监督的位置或较低 peak memory 都不直接证明完整训练更快。受限数学与规划对照中，局部选择仍有低于全 token 监督的反侧，batch outlier 还会改变 min–max 标尺；忽略跨 token 相关的理想权重推导不能授普遍最优排序。代理失配、重要尾位置被遗漏或总预算回归时，保留全 token OPD、可信解答监督和独立行为回归，不由 teacher gap 或熵分区自签能力与稳定性。

同一位置的 penalty 大小之外，还可观察它沿回答怎样变化：将 sampled student–teacher 正 log-ratio 按相邻 block 求均值，检测突升后，用前块原均值与后块原均值之比，统一缩小后块全部 signed 监督系数。它保留非零系数的方向和相对比例，不把整个高 penalty 后缀永久压低，也不把系数质量等同真实梯度幅度。[AP-OPD 的有限诊断](https://arxiv.org/html/2610.28194v1#S3)用 split-half 与高 level 边界对照发现 jump 伴 teacher confidence 下降，但不证明 confidence 下降造成收益或 teacher 已错；训练只用既有 logprob，不调用 confidence oracle。相似移除量的 magnitude-cap 不足以复现局部提升，却也没有完全隔离 selection、reference 与缩放的各自贡献。Block、detector、teacher/student 版本、原始 profile 与零 weight 规则须保留，统计和完整 OPD 仍计费；证据限数学/代码，不能处理 penalty 消退的重复循环。检测不稳、局部 reference 失配或质量回归时，回全位置 OPD、可信监督或独立 teacher 可靠性修复，不由低 penalty 或更少 gradient clip 自签正确性与稳定性。<!-- source-family:SF-2026-ARXIV-2610-28194 -->

蒸馏还可以只学习‘在student能提出的候选中怎样选’，而不强迫学生复现teacher完整词表分布。先保留student生成的prefix与候选集合，让teacher在同一prefix上给这些候选评分；teacher自己的最高概率token不在集合时是候选覆盖缺口，在集合却没被选中才是选择缺口。一个受限分支再用LoRA与专门readout，把各候选追加成不同prefix，蒸馏它们的相对排序，并以原text词表分布约束保护base。[S2T Local的必要证据](https://arxiv.org/html/2604.26940v1)支持这条候选选择接口，不把teacher argmax当答案真值；部署的trigger也须由可得信号预测，不能借用teacher KL oracle。K条augmented prefixes可batch成额外一次forward，但不等零成本或只改logits，还须支付teacher标注、selector训练及语言回归。候选缺覆盖、teacher排序不可靠或质量—执行费用退步时，保留原student/full-vocabulary蒸馏与外部验证，不用更高teacher-token命中签发真实任务正确。<!-- source-family:SF-2026-ARXIV-2604-26940 -->

共享一个decoder还可以同时服务检索向量读出与答案生成，却不能让两种consumer交换监督对象。一个受限分支以EOS状态表示query/passages，再用生成目标训练回答，并以query加正证据的表示对齐正确而非错误response；真正的query、passage和response须保留各自角色，不能把回答当证据段落或反过来训练。[必要对照](https://arxiv.org/html/2507.07030v1#S4.SS5)中，这项证据条件辅助目标改善生成却损伤检索，表明共同参数下的两任务必须分别回归；它不证明共享模型天然互促，去掉该目标的分离generator也不是仅改变共享与否的因果对照。分阶段训练在原文仍是展望，不能冒充已验证修复。混合样本、负例、编码/重建索引与完整回答均付费；原文支持、召回或净预算回归时，保留专用retriever与generator、原监督及独立答案检查，不用更高回答相似度替检索和事实支持签字。
<!-- source-family:SF-2025-ARXIV-2507-07030 -->

### Context Distillation：把可逆 Prompt 行为迁移进权重

Prompt-only control 是最容易回滚的旧方案：在输入中加入“保持简洁”“展示步骤”或某种角色约束，
模型在运行时据此改变行为。它不需要修改 checkpoint，也便于按请求切换；代价是持续占用 context、
受 prompt injection/措辞敏感性影响，而且每次推理都要重新表达同一 policy。

若某种行为已稳定成为默认要求，可以让 teacher 与 student 读取不同 context，却在 **同一条 student
prefix** 上比较下一 token 分布：

```text
student samples y from original prompt x
-> for every student prefix y_<t:
   student logits = f_student(x, y_<t)
   teacher logits = f_teacher(x + privileged behavior context, y_<t)
-> minimize full-vocabulary distribution divergence
-> update student without privileged context
```

这与让 teacher 另写一条“更好的答案”再做 imitation 不同。Teacher 评价的是 student 实际访问到的
prefix，因此 supervision 仍覆盖 student 的 on-policy state distribution；full-vocabulary soft target 也保留
了单一 target token 丢失的相对概率信息。以 reverse KL 为例，它更偏向 teacher 的高概率 modes，但具体
KL 方向、token reduction 与 truncation 都会改变 objective，不能只用“distillation”一个名称代替训练合同。

若特权 context 本身是采样得到的一条正确 demonstration，还要单独检查它对其他正确路径的偏置。[受限的 sampled-demo 对照](https://arxiv.org/html/2606.26091v1#S3)表明，在固定 base teacher、指定 demonstration 分布与 KL 正则的理想目标下，最优 student 按 expected pointwise conditional mutual information 倾斜，而不是只按 outcome reward 倾斜；两条同样正确的路径若与 demonstration 的相容程度不同，原概率比也可能改变。实际 EMA teacher 与自采样还增加选择反馈，理论不能直接保证它们必然坍塌；所测 graph 里更高 pass@1 仍伴更平坦的 pass@k 曲线，token entropy 也不能替功能/策略覆盖。Demonstration生成、teacher评分、多样本及独立验证均计费，更多或更丰富示范不授普遍修复；覆盖、质量或预算不合时，保留可信固定示范、独立 verifier/原 RL 与显式多样性回归，不把平均正确率替所有有效解的可采样性签字。<!-- source-family:SF-2026-ARXIV-2606-26091 -->

迁移一份行为 policy 前，还可以先选择哪些指令值得支付蒸馏费用：对同一指令分别采有 policy 的 teacher 回答和无 policy 的 student 回答，再都用 student 的逐 token 平均 log-probability 评分，以偏好自身回答的差额提出训练人口。[受限政策蒸馏分支](https://arxiv.org/html/2606.25442v1#S3.SS2)保留高差额指令，再在 student 自采 prefix 上向多看 policy 的 EMA teacher 学习；前者是两份完整回答的选择代理，后者才是同 prefix 的分布目标，不能将它们混称一个 KL 或噪声过滤器。回答风格和长度也能改变差额，政策重写与 teacher 同样可能错；高分不认证危害、合规或最佳信息增益，离线排名也不证明已实现持续重筛。该文字单轮实例仍有合法回答与能力反退，TopK 近似不继承全词表概率保证。政策/teacher版本、筛选人口与近似目标应分别验收，造数、双路采样/评分、EMA 和全部训练均计费；政策冲突、支持或独立行为回归不合时，保留可信示教、随机/混合选样、可回滚 prompt control 与外部权限 gate，不由参数内化代签长期或多轮安全。
<!-- source-family:SF-2026-ARXIV-2606-25442 -->

反馈本身怎样复述student，也会改变这份同prefix监督。一个受限数学自蒸馏对照让critic逐字保留正确步骤，在首个错误处改写而不再复制错token：完整照引错误attempt再附纠正，可能继续强化原错误；仅说“这步正确”却省略原表述，也可能让teacher因偏好另一解法而压低本来正确的token。因而反馈是否正确、是否对齐轨迹与逐字锚点放在哪里应分开验收，不从正负logprob差自签步骤真值或induction-head因果。[该局部证据](https://arxiv.org/html/2606.11173v1#S4.SS3)只来自经难度/格式筛选的小数学集与固定solver–critic，逐指标挑选checkpoint也不是独立最终测试；critic、teacher评分与更长轨迹全计费。反馈不可核、错误太早或额外费用不合时，可靠reference、普通蒸馏与外部verifier仍是退路，不把对齐格式作为普遍优于整解或GRPO的保证。<!-- source-family:SF-2026-ARXIV-2606-11173 -->

如果目标改成从 raw documents 更新参数知识，而不是迁移 Prompt 行为，可以不生成一套新的 transfer answers：永久冻结初始化的 post-trained teacher，让它读取文档完整前缀；student 只读取按句切出的真实 suffix，再在同一 suffix token 上最小化 teacher→student 的 forward KL。[DiSC 的受限分支](https://arxiv.org/html/2602.16093v1#S3)用真实文档续写位置对齐两个分布，省去 teacher 生成 transfer set，却仍支付 teacher 驻留、logits 和两侧 forward 的成本；它不是上面的 student on-policy rollout，也不继承那条路径的 state-coverage 优势。teacher 多看前缀不保证知识为真，训练域 KL 小也不能替代 held-out 能力保留检查；作者按适配收益和预设能力退步容限共同选 checkpoint，预算、学习率与旧能力评价仍须独立计费。文档噪声、遗忘或成本不满足目标时，继续使用已核 demonstrations、replay、独立 adapter 或可撤回的 RAG，不把一次知识适配升级为无遗忘保证。<!-- source-family:SF-2026-ARXIV-2602-16093 -->

长 context 训练还可反过来，让 student 在完整文档上产生 rollout，再让同参数模型在随机连续子文档、同一问题及同一已生成 history 下重新评分，以 short-context 与 full-context 的 token log-probability 差提出自蒸馏信号。问题若从所选子文档生成，就为短分支提供了训练中的 evidence locator；它不是部署时已知的真实证据，也不保证子文档完整、答案正确或 teacher 已校准。完整分支多出的真证据本来就可能支持另一个 token，因此负 log-ratio 不能直接标为幻觉，正值也不能认证 groundedness。<!-- source-family:SF-2026-ARXIV-2604-17535 -->

这条分支还须声明优化时固定了什么：只有在给定 history、teacher 与权重信号停止梯度等局部条件下，才能把相应期望联系到一个 token-level reverse-KL 梯度；同参数 teacher 一起求导、访问 history 的分布与未来 credit 都会改变完整序列目标。[必要机制与反侧](https://arxiv.org/html/2604.17535v1)未补齐这些实现权限，因而只保有限 token self-distillation，不从“无偏”名称推出全轨迹或普遍低幻觉。完整 rollout、短分支 forward、问题生成、概率存储和选择费用均计入，短窗口能力也有反退；证据覆盖、teacher 支持或梯度接口不可信时，保留已验证长文监督、外部证据检查、固定 teacher 与原 context-distillation，不让模型自评替真值验收。<!-- source-family:SF-2026-ARXIV-2604-17535 -->

不同context视图还可以只参与监督权重，而不把多份teacher分布直接平均。一个条件分支在同一已访问prefix上，让EMA teacher分别读取主指令与辅助上下文，用视图间分歧调节对主分布的蒸馏；辅助路径不因此获得单独目标权，也不是多个独立教师的正确性投票。[UniSD的有限对照](https://arxiv.org/html/2605.06597v1)还对已汇聚的divergence scalar设置上限，超过上限的局部梯度会关闭，这不是直接裁剪参数梯度范数，更不证明所有风格或旧能力被保留。正负上下文可能包含外部gold，不能称零监督；EMA、所有视图前向、rollout与训练均计费，较少更新步数不能代签总费下降。视图数量增加、任务迁移和保持指标也有反退，训练轨迹上的JSD或较低PPL不是完整旧分布等价证书。Context不保义、teacher一起错或保持回归失败时，保留固定可靠teacher、verified targets、较少视图或原训练，不让高agreement替外部真值与实际能力验收。<!-- source-family:SF-2026-ARXIV-2605-06597 -->

视图间分歧还可以改变蒸馏target本身，而不只缩放同一个teacher loss：在student实际访问的同一prefix上，分别读取带特权context的teacher与不带该context的reference，用两者分布差异提出token系数，再按该系数组成归一化几何mixture，整份target停止梯度后交student学习。[受限mixture分支](https://arxiv.org/html/2607.02502v1#S3)把条件差异sensor与监督分布producer分开；分歧不是token正确性或泄漏真值，无特权reference也可能错。尤其reference若来自EMA而非当前student，这个更新不能直接简写成原teacher梯度乘一个系数，更不证明全部推理信号保留。应保存prefix/特权来源、teacher/reference/EMA时钟、词表支持、系数与target归一及筛选人口，独立验无特权部署、原任务与保持反侧。全部rollout/verifier筛选、双条件词表评分、EMA驻留与训练回归均计费，best-of或条件成功样本不替部署选择；reference支持、target或净质量不合时，保固定可靠teacher、普通已验OPD/监督权重与独立outcome，而不由低JSD或冻结target批准无泄漏、正确性和普遍自我改进。
<!-- source-family:SF-2026-ARXIV-2607-02502 -->

同一prefix的多视图还可以先汇成整条rollout的监督权重：学生只读原图与问题采样一组轨迹，教师在相同已采tokens上分别读取原图加相关区域crop、以及原图加降采样后从目标区外取得的同大小crop；平均token log-probability差在同prompt的siblings内标准化、限幅并停止梯度，再加权对正视图的sampled reverse-KL surrogate。负视图只提出权重，不是另一份蒸馏target；原图仍在两路中，负crop也不保证没有有用线索，因此这是指定视图下的相对视觉依赖代理，不是正确性、因果grounding或整序列无偏KL。[受限gate对照](https://arxiv.org/html/2606.25319v1#Sx3)在无gate之上有局部收益，HR-8K仍可退步；更大teacher与更长训练并非逐项更好，更多siblings的局部收益还伴随生成预算增加。无需文字答案标签仍依赖已有的相关区域标注与teacher，主表和消融的同配置数值也不拼成唯一recipe。区域制备、全部siblings生成、正负teacher replay、student训练及checkpoint选择全计费，异硬件和异backbone墙钟不授净速；crop、教师或独立任务回归失配时，保普通已验OPD、可信示教与原student，不让高gate自签视觉真值。
<!-- source-family:SF-2026-ARXIV-2606-25319 -->

特权context也可以由初始化模型或其EMA快照自行生成，而不是来自可靠reference：先从人工选定topic生成问题及rationale/answer，再让teacher在这份额外解题context与同一student prefix上评分，student只读原问题。此时更大的信息视图并不使teacher更接近真值；一条[受限on-policy self-training分支](https://arxiv.org/html/2610.32770v1)用重新解题与改述后的答案一致性作伪验证，并剔除整组student候选全对的题，把采集预算移向仍有分歧的人口。两次同模型一致仍可能同错，全对过滤也不是难度或正确性的外部证明；须保存topic、generator/EMA版本、生成context、过滤人口和student采样身份。

这里EMA同时影响监督与最终交付对象，不能仅当平滑日志处理：有限对照最终评价EMA teacher，未证明同一步student等价，更新过快、轮次或样本更多均可退步，多域训练也有旧任务损失。答案污染实验不涵盖错误rationale或坏问题；原文混合分布与JSD权重/边界表述尚不自洽，因此不据此采用有界loss或梯度保证，只保留经验context与过滤机制。生成、重解/改述、全部teacher评分、EMA状态与训练都计费，未披露完整硬件/墙钟不能补成等总成本优势。伪验证失配、保持回归失败或费用过高时，保留固定可靠teacher、已核demonstrations和独立verifier，不让自洽性与更多轮次批准无外部真值的持续自我改进。<!-- source-family:SF-2026-ARXIV-2610-32770 -->

回到前述 student rollout 的行为蒸馏，若 teacher 是 student 的周期性冻结快照，系统还新增了持久状态：

```text
student checkpoint / optimizer state
+ teacher snapshot id
+ refresh interval and trigger
+ rollout policy version
+ privileged instruction version
+ synchronization / recovery point
```

Teacher 永久冻结，target 稳定但能力上限和 student distribution 逐渐错位；频繁刷新可缩小 distribution
gap，却可能形成即时正反馈，让 teacher 与 student 一起收缩到坏的短路行为。周期 refresh 是两者之间的
控制旋钮，不是普通超参数备注。恢复训练若只加载 student 而遗漏 teacher snapshot/cadence，也会静默改变
trajectory。

这种方法获得的是将行为写入参数、减少 runtime prompt 依赖，并不自动得到“更短且同样正确”。它仍会
强化错误 student prefix，继承 privileged instruction 的偏差，还需要额外 teacher forward、logit memory 与
同步。评估必须分开 correctness、format compliance、output length 和 task latency，避免把 scorer 只接受某
种答案格式造成的增益误判为 reasoning improvement。

教师刷新解决监督来源的时效，却没有直接约束推理长度。另一条条件分支从同一student rollout取两种训练信号：特权teacher在原prefix上读取已验证参考并提供detached分布；模型另在不读参考的条件下改写原回答，只将更短、自然终止、结构有效且endpoint验证通过的改写作为独立CE target。参考在后一条路径只拥有admission权，不能泄漏给改写生成；没有合格改写时仍保留原guidance更新，而不是把拒绝样本当错误答案监督。

训练用更短的target不等于部署所有输出都会更短，endpoint正确也不认证理由忠实。改写、验证、教师前向与周期同步都新增成本，措辞过滤可能排除有用反思；有限实验中小模型加改写反而更长，单用改写目标可collapse，紧预算直接截断也可能退步。应分别绑定两种context、loss reduction、verifier和预算，检查真实质量—长度轨迹；guidance失真、改写门禁失配或费用不合适时，回退已核target、冻结teacher或现有单路distillation，不把双角色共演化称作无外部真值的普遍自我改进。[方法与反例](https://arxiv.org/html/2609.30652v1) <!-- source-family:SF-2026-ARXIV-2609-30652 -->

跨代数据蒸馏还须把训练 carrier 与运行时表达条件分开：每代从同一个 base 重启、只用前代经数字/标点格式过滤的输出训练，仍可能传递与显式内容不同的行为线索。评价时移除 system context 后某关键词表达为零，并不能独自认证 lineage 中的影响已经清除；应按 generation × carrier filter/存活样本量 × eval context，分别报告行为、已知方向的 projection 与干预结果，不把其中一项当内部 trait 真值。

[受限 subliminal lineage 实验](https://arxiv.org/html/2609.25721v1)只覆盖同 base、attention-only 小 rank 和三条部分选择的十代链；filtered 数据量变化、dependent generations 与关键词审计不支持永久 floor、全部偏好消失或异构模型泛化。将 student-base 方向施加到 base 能诱导表达，不证明在 student 中必要、可清除或可无损修复；择层/强剂量 steering 还带来退化。多 context 行为审计、lineage 保存和额外干预增加成本，证据不明时停止自动传播、回退已核 demonstrations 与独立行为测试，不把表达静默当安全验收。<!-- source-family:SF-2026-ARXIV-2609-25721 -->

On-policy distillation 还应把 **state coverage** 与 **token selection** 分开。先让 student 生成自己真实会访问的
prefix，再让 teacher 在同一 prefix 上给分布，可以减少纯 teacher trajectory 带来的 state mismatch；但如果
所有 token 都同权更新，容易把已一致的低价值位置与真正不确定、分歧大的决策混在一起。一个有界演进是：

```text
student-owned rollout and prefix
→ teacher distribution on the same prefix
→ entropy / teacher-student disagreement as diagnostic state
→ bounded token selection or weighting
→ outcome and regression evaluation
```

Entropy 表示 student 不确定，分歧表示 teacher 与 student 不同；二者都不是 correctness。TIP 的四象限选择和
Rethinking On-Policy Distillation 的作者实验只证明在其模型、数据和评测下某些 token allocation 更有效，不能
把高熵或高分歧直接当作因果 credit。固定全 token distillation 在算子成熟、差异较均匀或需要最简单 objective
时继续成立；选择性更新必须保存 threshold、teacher/student snapshots、mask 与被排除 token 的 regression 证据。

分歧还可以用来制备离线目标，而不直接把当前训练分布推离另一个模型：让待训练expert先生成prefix，再用同词表amateur读取同一prefix，以两分布的KL选择位置，在expert原高概率支持内重新归一二者概率比，冻结为softtarget后回训原expert。[LightR的受限分支](https://arxiv.org/html/2510.07962v1#S2)区分了选位置、造标签和实际更新，不是把amateur当正确教师，也不是训练时持续最大化当前KL或部署双模型contrastive解码。概率比可能放大amateur低估的错误，expert支持mask只限候选域，不添加真实参考；高分歧和尖峰不独自定位因果推理瓶颈。应绑定两快照/tokenizer、原prefix、支持与选择阈值、固定目标及loss方向，另验outcome和原能力。全部prefix采样、双模型全词表前向、筛选/存储、反向和回归均付费，训练位置少不等前向或完整服务成本同比下降；不同成功过滤/数据和更新预算不能授单组件因果，部分模型任务仍反退。标签、相对专长或净质量失配时，保可信SFT、普通蒸馏或原checkpoint，不由无verifier批准自生成监督正确或普遍加速。

<!-- source-family:SF-2025-ARXIV-2510-07962 -->

选择哪些位置更新，还不同于在这些位置使用什么目标。Student entropy 测量学生当前的不确定性；teacher entropy 则描述同一 student prefix 下监督分布是否保留多个模式，两者不能互换。若只用 sampled reverse-KL 信号快速追随教师高概率模式，可能丢失需要保留的替代延续。一条条件分支保留所有位置的 clipped reverse-KL 更新，只在 **teacher 条件熵超过阈值** 的位置额外加入 forward-KL 项；这项监督将教师 top-k 概率重新归一后，与学生在这些词表坐标上的原概率比较。它不是把这些位置换成 teacher rollout，也不是只给 student 高熵 token 加权；改变的是 student 自有轨迹上的局部监督目标。<!-- source-family:SF-2026-ARXIV-2603-07079 -->

Top-k 截断用尾部覆盖换取可传递的监督规模，teacher entropy 的阈值又用选择性目标换取训练复杂度。[受限数学任务对照](https://arxiv.org/html/2603.07079v1#S4)支持这条分支，但高熵教师也可能给出多种错误，受限 toy 中 sampled-logit 抖动不证明一般 reverse-KL 优化必然不收敛；较高 Pass@k 仍只是候选覆盖，不保证最终选择正确，部分任务与原始 win-rate 也会退步。Teacher 查询、概率/熵计算、top-k 保存及额外目标都要计费，teacher/student 快照、共同 prefix、阈值、截断归一和 loss reduction 共同定义训练合同。教师不可靠、模式覆盖损害行为或校准费用不合适时，保留普通 on-policy distillation、已核监督目标或原学生，不从局部多样性推断普遍能力提升；clipping 的更新尺度由[第32章](./32-ppo.md)解释。

同时使用两种KL时，还可先核对它们在当前候选空间是否真无共同方向，而不只用熵决定加哪一项。[OC-OPD的受限恒等式](https://arxiv.org/html/2611.01965v1)在同一学生prefix、对齐词表及严格为正的师生分布下，将reverse与forward KL的logit梯度按学生Fisher伪逆度量耦合，得到两KL之和；分布不同时它为正，排除了两梯度完全反平行，却不表示普通Euclidean内积必为正。可据此用正偏好协调归一化的两方向，再以分布差控制位置强度；这些偏好、gate与prefix在本步反传时固定。共同下降只属于该局部logit空间：将多位置梯度经网络Jacobian拉回共享参数，再经过optimizer和有限步长，不自动让两种KL、完整序列或真实任务同时改善。实际更新后的KL变化与一阶预测相符，也不等于所有位置都在下降。全词表评分、几何统计、教师与长rollout仍付费；支持对齐、数值或独立质量不足时，保普通单向KL、已验的选择性混合与原student，不让局部兼容替全程单调或正确性签字。
<!-- source-family:SF-2026-ARXIV-2611-01965 -->

统一把 privileged teacher 拉近 student 的所有 token，也可能过早收缩真正需要保留多个候选的推理分叉。一个更窄的条件分支，用 student entropy 与 teacher-gap reliability 路由局部蒸馏方向：低熵、重复性的 scaffold token 向可靠 teacher 收敛；高熵 fork 可在有界条件下反向远离 teacher，但整条 trajectory 的正负方向仍由 terminal verifier 决定。Teacher 只提供 token-level correction，不能取代 outcome correctness owner。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22263:start -->
这种 signed routing 能在稳定 routine steps 的同时保留探索，却需要第二次 forward、entropy quantile 与 gap state，并可能把随机高熵噪声误判为有用分叉，甚至排斥正确 teacher。Student entropy 不是正确率，repulsion 也不保证产生正确 alternative。若 entropy calibration、privileged trace、verifier outcome 或 held-out execution/diversity 回归失败，应把 teacher correction 归零，回退 verifier-only GRPO、uniform/gated on-policy distillation 或 verified SFT。现有证据只支持作者披露的 reasoning families 与 verifier-scored rollouts，不构成普遍的 signed-teacher 规则。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22263:end -->

反向监督也可以不逐token选择fork，而在有可靠参考的同一student轨迹上，给teacher相对压低的token增加单侧有界优势，并用JSD导出的softplus形状惩罚相反一侧；负优势仍可无界，不能称双侧稳定保证。由于ascent不会在靠近teacher时自动终止，[AntiSD的有限实验](https://arxiv.org/html/2605.11609v1#S3.SS2)以batch teacher-entropy的warmup基线设置停开滞回：接近坍塌先关闭辅助项，恢复基线才重启，terminal verifier仍决定GRPO方向。两次forward的log-ratio不自动具有真实PMI或因果信用解释，低熵也非正确性。无门禁在部分模型早快后崩、另一些不需要门禁，较少steps与best快照非净训练降本；teacher、entropy、参考与全部rollout均付费。信号、阈值或独立质量回归失配时，关闭ascent，保留verifier-only、普通蒸馏或可信SFT，不把局部反蒸馏当通用规则。<!-- source-family:SF-2026-ARXIV-2605-11609 -->

少步 diffusion 的连续适配暴露了更具体的 distribution mismatch：普通 SFT 在静态 teacher targets 上优化，可能改善目标域拟合，却破坏 step-distilled 模型在自己少步轨迹上的推理能力。一条条件分支让 student 先运行自身 few-step rollout，再让同一基础模型的 privileged teacher 额外读取目标图像与 prompt，在 student 实际访问的 trajectory 上提供蒸馏目标。Student 拥有部署时 state coverage，teacher 只拥有训练期监督，生成范式和 step state 仍由第 24 章解释。<!-- source-family:SF-2026-ARXIV-2605-05204 -->

它用约 `4x` FLOPs、约 `2x` iteration time 与额外 multimodal condition 换取能力保持，且收益依赖 encoder/base model 已具有可用的 in-context teacher 能力；teacher 在 privileged condition 下仍失败时，不会产生可靠监督。这只支持作者的少步 diffusion 设置，不能外推所有 diffusion 或 LLM tuning。静态目标足够、成本敏感或 teacher 不可靠时，vanilla SFT、重新 distill 或保留原 checkpoint 仍是可验证的 fallback。

离散masked student也可以先采自己的完整答案，再把其中一部分未来token额外揭给teacher，让它在student访问的噪声snapshot上提供逐位置目标；这份未来是student生成而非天然正确，正确性筛选又消费外部verifier。[受限d-OPSD分支](https://arxiv.org/html/2606.18195v1#S3)默认保留固定初始teacher、只更新student LoRA，因此“self”不等当前参数实时互教。Teacher挑出的高置信Kt不自动等于student下一步实际解mask的集合；应同时绑定当前mask、监督位置、真实transition和teacher权限，逐token边缘KL也不能直接替联合下一state或完整路径KL签字。揭示比例更高可改善teacher而损student，逐点clip改变目标，较早best checkpoint也不保证后续不崩；部分长任务不胜其他diffusion RL。全部自采/pass筛选、teacher全去噪、verifier、额外snapshot和持出选择均付费，较少updates不代表同token/硬件/墙钟净省。Teacher错误、未来泄露资格或真实student transition未闭时，保普通蒸馏、原checkpoint与独立原条件生成评价，不把训练期局部未来授予部署或宣称无gold依赖、联合KL精确与普遍保能。<!-- source-family:SF-2026-ARXIV-2606-18195 -->

多目标生成还可先各训专长teacher，再让同一student按task轮流采自己的去噪轨迹，在这些state上匹配对应teacher的一step目标。[受限多teacher蒸馏](https://arxiv.org/html/2605.15055v1)在同scheduler、共同正variance下可用Gaussian条件KL的mean差；零噪ODE则另选L2匹配，不是把Dirac KL直接除以零。Rollout采用no_grad时，更新只对固定state求局部梯度，不是完整路径分布KL的全导数，也不保证task间无冲突。它保留专长探索与整合的分工，却仍有单项退步；teacher并行墙钟的max也不等总compute，全部teacher训练、reward选择、student rollout与逐步监督均付费。Teacher覆盖、sampler资格或质量/总费失配时，保留单目标模型、原联合训练或已验普通蒸馏，不由解析KL或较少整合步数签发全目标保持、PPO普遍劣势与免费能力合并。<!-- source-family:SF-2026-ARXIV-2605-15055 -->

#### Outcome Failure 不能单独定位 Perception Credit

共享同一 perception state 采样多条 reasoning continuation，可用下游成功率估计该 perception 是否仍支持求解；再把 teacher-student aware-span disagreement 作为第二 witness，才允许在固定 distillation budget 内重分配 perception token 权重。两者都不是 calibrated posterior：teacher 可能共同出错，PSR 随 policy 漂移；reasoning objective 必须保持独立 owner。

### Self-distillation 也可以改变 Target Distribution

Frozen model 若按自己的原分布采样，再对这些样本做交叉熵，理想期望下没有新的分布目标；有限样本仍会产生噪声，
不能把它当作可靠的自我纠错。对生成 logits 使用 non-unit temperature 与 truncation 后再采样，才显式定义了
不同的 self-target distribution，随后通过 SFT 改变参数；serving decode policy 仍是另一个独立选择：

```text
base checkpoint + prompt pool
→ target sampling policy (temperature / truncation)
→ raw generated demonstrations
→ SFT parameter update
→ separately selected serving sampling policy
```

这条分支希望在“必须锁定”的位置压低干扰尾部，同时在确有多种有效下一步的分叉保留探索；但哪些位置是 lock/fork
并无外部真值，训练采样的支持集若先删掉有效路径，后续温度也不能恢复。它省去强 teacher、样本正确性过滤和在线
verifier，却仍支付 generation 与训练成本，并可能把错误代码、sampling artifact 与 benchmark-specific diversity 固化
进权重。Plain on-policy self-training、external teacher 和 verified data 在高风险或可获得可靠 verifier 时仍成立。
[exact-v1](https://arxiv.org/pdf/2604.01193v1)的作者实验只支持其五模型、代码任务与披露采样/训练合同，不构成无监督
“自我改进”的通用证明。<!-- source-family:SF-2026-ARXIV-2604-01193 -->

采样分布偏离基座，也不预先决定自训练该沿哪个方向采用：还可固定基座与一次采样law，生成合成集后作短程self-finetune，得到参数位移delta，再从同一基座提出`theta_new = theta_base - w * delta`的负向候选。[一条受限生成模型分支](https://arxiv.org/html/2510.03597v1#S3)改变的是训练后参数产物，不是部署时两个模型共同guidance，也不是反转每步optimizer。只有该实际位移相对真实目标的方向与步幅合适时才可能改善；低温、mode seeking或相同base本身不决定符号，真实多步/自适应更新也不能直接继承理想小步保证。基座、sampler、合成集、更新和外推尺度须共同绑定，独立检验质量与coverage；有限图像实验的FID/precision-recall取舍不授自训练必崩或普遍反向纠偏。参数合并还须保留兼容的原buffer，差分式不保证任意尺度的数值安全；合成、全部训练/checkpoint、尺度与CFG搜索及真实reference评价均付费。方向、覆盖、数值或净预算失配时，不采用外推产物，保留原基座、可信监督和已验证的普通适配，不由少量训练images-seen批准免费改进。<!-- source-family:SF-2025-ARXIV-2510-03597 -->

同模型产生 target 也不必是无外部监督：student 在只有问题的条件下生成 rollout，teacher 在同一已访问 prefix 上额外读取 reference solution，再提供 detached 的词表分布或采样 token 的 log-probability correction。新增信息而非模型名字决定监督权限，teacher checkpoint、privileged context 与 student rollout 应各自绑定版本；[受限 on-policy self-distillation 实验](https://arxiv.org/html/2601.18734v1)实际固定 initial teacher，不能推成持续同步当前 policy 的自教。参考答案也不保证弱 teacher 能生成可靠指导；full-vocabulary 信号增加 logits 和峰值内存，少 rollout/较短输出下的 generated-token 降幅不等端到端训练降本，部分小模型或任务仍反退。teacher 能力或 reference 质量不足时，保留独立教师、verified targets 或既有 policy-gradient 路径，不把特权上下文蒸馏认证为零外部信息的自我纠错。<!-- source-family:SF-2026-ARXIV-2601-18734 -->

没有可信参考解、而模型的多次采样能形成较可靠共识时，教师特权上下文也可从同一初始模型自己的解池提出，不先请求gold或把多数票直接变成reward：对可解析的最终答案计票，在多数答案组内取平均token log-probability最高的完整解，交给冻结snapshot作为额外context；学生仍只读原问题，在同池已采prefix上匹配教师的全词表分布。[一条受限共识上下文分支](https://arxiv.org/html/2607.13643v1#S3)用逐rollout等权的token均值JS覆盖全部轨迹，包括少数答案，而不是只对被选解做hard-target SFT。它改变的是额外信息怎样被构造并送回无anchor学生，不使同模型的多数成为真值；共同自信地答错会把错误固化，提取失败、共识并列、解池及teacher版本也须绑定。局部answer-only/无关解与minority-mask对照支持完整context和dense监督的作用，却不证明每个teacher token已定位真实推理错误；有限32次未采到正确答案也不证明原support为零或已获得新知识。Transductive适配直接使用待测prompts，不等持出迁移；开发集选择学习率、长度和模式也不是全研发零标签。全部N次采样、额外context的教师前向/全词表内存、学生训练、选择与独立质量回归都付费，gold-oracle离线深采样不可从生命周期账中消失。共识不可靠、题型不可解析、覆盖或原能力退步时，保可信参考/独立教师、较弱自训练与原checkpoint，不由无需reward/verifier批准普遍自我纠错或净降本。
<!-- source-family:SF-2026-ARXIV-2607-13643 -->

同一prefix上的特权teacher仍可能偏好student原条件下几乎不支持的token；逐位置的小移动也可能随当前师生共同变化而累积。[一条受限几何蒸馏分支](https://arxiv.org/html/2607.06855v1#S2)以师生概率平方根的重合度调节Hellinger拉力，再对最近checkpoint的Fisher–Rao距离加proximal项，配合阻尼K-FAC近似更新。低重合处较弱监督与近期参照分别控制局部压力和短程漂移，不是证明全历史有界、保留所有正确模式或精确自然梯度。训练teacher额外读经验证的base解，student轨迹采样不传score-function梯度；base从未解出的题也被排除，不能批准无原能力支持的新知识。原数学任务多模型消融支持这一组合，但保留prior可能妨碍真正需要大改动的学习，固定/EMA teacher及其他领域未测。全部解池/验证、双分布与checkpoint前向、K-FAC状态和独立质量回归均付费；参照、支持或净收益不合时，保普通可信蒸馏、较温和步长与独立outcome，不由更平滑概率或较高共识批准推理正确。<!-- source-family:SF-2026-ARXIV-2607-06855 -->

特权上下文还须分开共享问题与仅教师可见的示例，不能把二者一起称为语义信息。一个[受限短程对照](https://arxiv.org/html/2611.04958v1)让师生读取同一份置乱问题，学生据此采样，冻结初始教师另读完整的无关worked example，再在相同已采prefix上提供分布；部署仍回答完整原题，不带该示例。它说明这组自蒸馏收益未必要求训练target保持原句序，却同时改变了rollout和教师条件，不能据此认定语义无用或已识别纯语义因果。进一步打乱教师示例会使表现下降，较大KL也不保证更好；在1.7B这一有限对照中，平均正确率提高而pass@12不变，还可能只是提高已可解题的命中概率，而非扩展可解集合。等步数、例数或词数不等同token/计算预算，单训练seed与固定checkpoint的题目bootstrap不覆盖训练变异。所有变换、自采样、教师前向与独立原题回归均付费；示例质量、任务支持或预算失配时保普通有参考蒸馏、可信监督与原checkpoint，不把随机化或更大分歧本身批准为通用能力来源。<!-- source-family:SF-2026-ARXIV-2611-04958 -->

同一prefix也不保证师生拥有同一份可用知识：教师提前知道某个中间事实，可能压低学生为建立该事实而作的有效搜索。[ISA-Distill的受限对照](https://arxiv.org/html/2611.01987v1)因此先从不含当步查询与结果的学生状态，用值遮蔽问题估计该事实的可恢复性，再对同一已采动作分别给教师事实值或取证需求，按可恢复性混合两份反馈；终局正确性仍拥有更新正负方向。这里取证视图只遮新增提示，不清除已有历史或教师参数知识，两个视图还改变行为指令，不能称严格隔离事实的因果信用。焦点事实与正确性校准依赖训练参考和judge，低自产NLL也可能只是稳定同错；固定校准图须另验policy漂移，而不是部署时直接拿来判断知道与否。事实选择、校准造数与判分、多次probe和双视图评分均付费，较少检索调用不等净训练省时；事实、校准或学生独立质量失配时，保可信参考、普通同prefix蒸馏与outcome训练，不让教师已知替学生批准跳过取证。
<!-- source-family:SF-2026-ARXIV-2611-01987 -->

同一student prefix上的teacher也可以按正在生成的语义段限制额外信息，而不始终让标准答案监督所有tokens。多模态的一条分支先生成description，再生成reasoning和answer：有效输出中，description teacher仅额外读图，后段teacher再读取问题和reference；格式不可解析时才用完整reference teacher作整段fallback。这里image-only只限定新增外部context，已有student prefix仍可携带偏差；先写description也不自动证明它忠实于图像，错误答案与格式失效还必须分开。

[有限同prompt与分段消融](https://arxiv.org/html/2606.19120v1#S4)支持监督权限划分，不证明所有shortcut消失；description的answer-leakage零值在该诊断中是构造结果，wrong-answer/错图敏感率也不是完整因果归因。不同模型和任务仍有平均正确率退步，Pass@5不替单次质量，description或teacher也可能错误。额外rollout、各teacher forward、parser与完整行为回归都付费；分段、图像支持或质量不合时，保统一已核teacher、可靠targets与独立视觉反事实测试，不由结构化文字签发grounding。

<!-- source-family:SF-2026-ARXIV-2606-19120 -->

特权信息的形式也不必是一条参考解：可先从question与reference构造问题相关criteria，再仅在训练teacher端将这些criteria作为上下文，沿student自产prefix提供token分布，而不是先把各criterion压成一个reward。另训question→rubric生成器只是摊销这份监督制备，不使部署reasoner必须先生成rubric，也不消除原reference来源。[受限rubric蒸馏对照](https://arxiv.org/html/2606.19327v1#S3)支持此接口，但较强直接生成器与generic/随机criteria也有接近结果，故不授学习generator必要或criterion已正确；rubric可能冗余、含错，forward KL的概率覆盖不保证保留全部有效推导。全部criteria/reference制备、两阶段训练、teacher/student求值与独立质量回归均计费，不同优化steps不代表总费可比；criteria支持、teacher或收益不稳时，保reference-conditioned蒸馏、可靠scalar/verifier与原student，不由结构化准则或训练loss批准通用无遗忘。

<!-- source-family:SF-2026-ARXIV-2606-19327 -->

交互式蒸馏还须把on-policy拆成两层：此前action–observation历史由谁生成，以及在该历史下当前action的token前缀由谁生成；无论哪种配对，都可由带privileged guidance的冻结teacher在同一前缀提供固定监督。设两源分别为H/A∈{T,S}，联合权重w_HA决定训练人口，student-history比例w_ST+w_SS与student-prefix比例w_TS+w_SS只是边际。[受限self-distillation对照](https://arxiv.org/html/2610.31918v1)中，两边际相同的联合配对仍得不同结果，student历史配teacher动作较强不等于应删除所有SS：单独较弱的SS在混合中仍可有益。应共同保存teacher/指导、history policy、prefix policy、刷新轮次与累计配比，而不以一个on-policy标签替代分布身份；早TT/晚SS的课程结果只来自受测验证集，不认证通用比例或调度。教师未必能从错误prefix给出可靠续写，相同exercise/更新数也未匹配全部token、环境采集与teacher评分费。须另验独立任务成功与错误状态恢复；源资格、预算或质量失配时，保留可信TT示教、已验混合和原student，不把训练loss下降或更高student占比批准为部署能力。
<!-- source-family:SF-2026-ARXIV-2610-31918 -->

不需要在线教师分布时，也可先把固定专家语料改造成更接近当前模型的离线监督：每题先从原问题采样，验证通过才随机保留一条；全部失败才附参考解让同一模型重述，仍无可靠正确解就保留原专家示范，最终在原问题条件下训练。三条供给分支必须分别保存生成 checkpoint、参考条件、正确性判据与选择记录；验证筛选后的自采样并非未经条件化的原策略，重述也不是没有额外信息的自我改进。随后用停止梯度的目标 token 概率重权交叉熵，只是另一种训练目标；把混合行为分母近似为一，不能继续称作精确、无偏的 importance correction。[有限数学推理对照](https://arxiv.org/html/2509.15157v1)支持这条离线数据与权重分工，未证明平均序列概率变高就降低了完整分布偏差，更新后数据仍会陈旧，部分子分支也退步。两阶段候选、参考解与验证、重写评分、训练和独立任务回归都要付费；正确判据或参考解不可靠、能力或预算回归时，保留原专家示范、普通 SFT 或已验证的概率重权路径，不用较低训练 loss 批准持续自我改进。
<!-- source-family:SF-2025-ARXIV-2509-15157 -->

异步自蒸馏还要区分生成prefix的旧policy、当前student评分与privileged teacher身份：存下旧轨迹后重算两路分布，不会使其自动变成当前on-policy人口。[受限异步分支](https://arxiv.org/html/2610.25880v1#S4)按policy版本差拒收过旧rollout，再用teacher entropy的递减函数给已接纳token归一重权；版本差只是分布漂移代理，entropy低也不是正确性，二者均非精确importance校正。其shared-current分析与实际固定initial teacher实验须分开，不能由‘同模型’宣称teacher状态/forward免费；无接纳数据时还须等待。更大actor batch、LoRA刷新策略与生成/学习overlap共同进入吞吐差，accepted samples/s不是生成tokens/s或生命周期成本。全部拒样生成、teacher/student forward、队列、权重导出与独立质量回归都付费，过滤或重权也会牺牲吞吐与有用分支；漂移代理、监督或净预算不合时，保留同步fresh rollout、统一蒸馏权重与已核teacher，不由较新版本或更尖teacher批准无偏学习。<!-- source-family:SF-2026-ARXIV-2610-25880 -->

同一反馈提高token概率，也可能只奖励跨题通用模板。可固定当前student prefix与反馈、将输入替换为同batch其他问题，估计teacher的input-generic log-prob，再从原局部优势减去其一部分。[CREDIT必要域](https://arxiv.org/html/2605.11613v1#S3.SS3)采用的是teacher-side surrogate，不是完整contrastive log-ratio；平均log与log平均不同，保留的额外surprisal也使它不等无偏互信息或因果信用。Bayesian解释要求两种forward兼容同一joint，answer-letter投影通过不证明任意中间prefix成立。较大校正强度会反退，额外contrastiveforward、teacher、rollout与选择均付费，一次小开销不授所有部署免费。负例、反馈或质量回归不可靠时，减弱/关闭校正、保留普通反馈蒸馏与可信target，不把input-specific proxy当正确性或因果根因。<!-- source-family:SF-2026-ARXIV-2605-11613 -->

Teacher 的纠错信息还可以具有不同寿命：全局 reminder 跨 turn 保留，局部 reminder 只给紧接相应 observation 的下一 turn，student 则始终在没有 reminder 的同一已访问 prefix 上训练。[OPRD 的受限路径](https://arxiv.org/html/2610.21496v1)对成功轨迹使用 verified self-imitation，对失败轨迹使用 teacher 分布的反向 KL；提醒只出现一 turn，不等于 loss 也只施加于该 turn。共享 Top-K 重归一是近似分布，teacher 的定期 checkpoint 刷新也不等同持续同步当前 student。提醒构造、teacher 前向和刷新都付费，测试诊断可能有偏，局部成功不证明外部约束已经永久内化；监督或保持能力不稳时，保留可靠 target、原 on-policy 分支与 runtime 显式约束。
<!-- source-family:SF-2026-ARXIV-2610-21496 -->

提醒的有效期之外，蒸馏loss的作用位置也可以单独受限：只让被选error step读取对应skill，而不把轨迹级hindsight建议交给所有位置。[SCOPE的受限分支](https://arxiv.org/html/2610.38391v1#S3)先用旧snapshot分析成功/失败轨迹、外部离线标注SFT初始化，再构建step-skill；失败还额外见同task成功actions，局部化与覆盖同时改变，不能把收益全归localization。Cached teacher与minibatch student分开，以tanh signed sampled-token surrogate限制正负修正，非完整KL；c/N只界log-prob导数，不无条件界参数gradient。Kmax界skill entries非总steps，空selected集为零aux，成功pair length以environment interactions计而非tokens/walltime。固定128验证任务、single-run曲线与有限backbones仍有WebShop输其他法的反侧，只online updates节省未含warmup/analyzer/teacher全费。全部标注/skill制备、轨迹/teacher评分、训练与旧能力回归计费；step定位、privileged target或净质量失配时保原可靠next-observation反馈、普通OPD/verified targets与runtime显式约束，不以局部修正或有界系数批准真实因果credit和安全内化。<!-- source-family:SF-2026-ARXIV-2610-38391 -->

多turn的privileged反馈还须与原decision context对齐，而不把整段成功后续或终局评价直接塞给每一步。可在rollout结束后读取完整interaction，将其压成逐turn诊断，再让selfteacher只在原context与对应next observation、局部hint下为原action tokens提供分布监督；部署student不读取这些future信息。但只隔离teacher输入还不够：应先确认最早缺陷属于模型而非工具或SOP，再以当时完整request与生效政策构造student条件。[CARE的受限修复协议](https://arxiv.org/html/2611.02839v1#S6.SS1)允许teacher利用事后诊断定位错误，却要求替换动作只主张当时证据能支持的事实；后来查到的真实状态也不能倒填为当时应答。局部修复通过只说明该边界上的动作可接受，不证明工具必成功或后续整段对话已被反事实修好。压短改变监督接口，不消除privilege，也不使诊断文字、JSON confidence或无符号分布差成为真实因果credit。
<!-- source-family:SF-2026-ARXIV-2611-02839 -->

[HERO的有限环境对照](https://arxiv.org/html/2606.11559v1)支持局部hint分支，人审却发现hindsight泄漏、错误归因和不可用动作；mean@4不是pass@4或在线成功保证，旧能力亦有局部退步。不同rollout数、学习率与反思/EMA开销不构成总预算匹配，较少更新墙钟不能代签完整训练省费。全部环境轨迹、反思制备、双路评分/更新、人审和旧任务回归均付费；hint、动作资格或保持能力失配时保留可信next observation、普通蒸馏/verified targets与原policy，不由自教名称签零外部信息或安全改进。

<!-- source-family:SF-2026-ARXIV-2606-11559 -->

特权也可经视觉通道进入：student仍在原图上采样坐标，teacher在同prefix额外读取标注目标框、外围软mask与hint，再按坐标数字的重要位及teacher熵调节逐token蒸馏。它改变监督的形式和权重，不消除GT位置标签；低熵不是真值，分词后的digit也未必等价于物理误差。[GUI-SD的受限对照](https://arxiv.org/html/2605.00642v1)只验单次grounding，近one-hot的reverseKL不能直接叫普通SFT CE，筛选/改写数据、teacher前向与EMA、全部rollout和训练仍付费。特权映射、teacher质量或独立任务回归不稳时，保留可信坐标监督、普通蒸馏或RLVR及原student，不从少rollout与局部低熵批准长轨迹GUI执行。<!-- source-family:SF-2026-ARXIV-2605-00642 -->

Target 的支持域也可以来自训练期轨迹，而不只由 temperature 与 truncation 决定：在有标注的视觉推理序列上，把标注轨迹中尚未经过的概念 token 集合定义为逐步收缩的窗口，只在其中对本模型的 detached logits 做归一，形成 soft target；当窗口分布的归一 entropy 较高时再混入 hard next-token 标签，最终答案仍接受普通 CE 监督。[这一受限分支](https://arxiv.org/html/2601.06803v1#S3)用训练期 future labels 决定“允许学什么”，detach 只隔离 target 一侧的梯度，既不让部署读取未来信息，也不把 soft/hard 混合认证为事实真值。原文将 `laser_end` 排除于窗口、在最后推理步之后作 deterministic phase target，但 singleton 的 entropy 归一与窗口/next-token 的字面索引仍未完整闭合，不能据此补成可执行配方。GPT-4o 合成 scanpath 无 ROI 真值，latent 同时编码候选也不等于同时执行多条真实推理；六任务中 MMStar 低于所比较的 latent baseline，定位等子任务退步，说明单点目标、verified trajectories 与外部 teacher 仍有共存理由。合成、过滤、训练和 latent/answer forward 都需计费，6/5.7 个平均输出 token 与 97.3% token 减少不是端到端 latency、并发或 SLO 证据；若窗口标签不可靠或执行边界未明确，应保留普通单点监督，不能从 NTP 必然造成语义 collapse 出发选型。<!-- source-family:SF-2026-ARXIV-2601-06803 -->

自我修正还可改变被学习的 target 角色，而不只改变答案的采样分布。训练时让读取答案或测试结果的 teacher 对失败尝试提供诊断，student 一方面消费反馈再尝试，另一方面学习产生这类反馈；部署时则只从自己的已公开尝试生成自评，不再读取训练期私有答案。[交互学习的受限实验](https://arxiv.org/html/2602.16066v1#S4)支持外部反馈模式向内部 critique 的这条接口，但没有把反馈预测的单因素贡献与所有共同训练条件完全分离，不能把自评当正确性 oracle，也不等于每个任务内更新了权重。teacher 数据、反馈预测训练和部署多轮生成都需计费，错误诊断仍可能循环放大，协作数学任务上的短期适配更不证明永久知识巩固或对抗反馈下安全。无法校准自评、缺少可靠 outcome verifier 或预算不足时，保留外部教师、verified demonstrations 与不自评的原回答路径。<!-- source-family:SF-2026-ARXIV-2602-16066 -->

另一种分支不是直接改变 sampling temperature，而是先用少量 correctness-defining spans 的梯度构造低秩 capability subspace，生成时临时投影各层 attention 的 K/V state，让 base policy 更倾向产生目标能力样本；投影 hooks 随生成结束移除，原模型再对验证后的 corpus 做普通 SFT。这里 base checkpoint、projected generation policy 与 generated corpus 是三个不同的版本化 artifact：subspace owner 只提出生成 bias，validator 决定样本 admission，SFT owner 才提交权重。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22675:start -->
这种做法用 gradient collection、逐层 SVD、runtime hooks 与额外生成成本，换取无需永久 teacher 的定向自数据；但 gradient subspace 不是能力真值，投影后的 raw output 也不是 correctness oracle，低秩方向还可能压制与目标耦合的其他能力或放大原模型错误。若 calibration labels、subspace stability、样本验证或 capability regression 失败，应移除 hooks、丢弃该 corpus，并回退 verified external data、常规 filtered self-training 或 untouched base checkpoint。现有证据仅覆盖作者的 code、math 与 QA 设置，不证明能力可以普遍解耦成唯一低秩方向。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22675:end -->

当 student 与 teacher 的容量、目标或输出风格差距过大时，直接模仿最强 teacher 可能产生不可学的
soft targets、过长 reasoning 或与 student inductive bias 不匹配的行为。一个可选演进是 cascade：
先从较近的 parent checkpoint prune 到目标 shape，完成 distillation 后再把 child 作为下一尺寸的
teacher，逐级缩小 capacity gap。

```text
large parent
→ prune to nearby shape
→ distill and validate
→ use validated child as next teacher
→ branch into instruct / reasoning post-training
```

它用更多 lineage、阶段和评估成本，换取更平滑的知识/行为转移；也会累积 teacher bias、pruning
误差和错误目标。独立从零训练在数据充分、需要不同 architecture 或不希望继承 teacher 偏差时仍然
成立。Mistral 的后续 Ministral 3 报告为这条机制提供了作者实验，其中“pretraining teacher 更强
未必更好、post-training teacher strength 又可能有益”只能视为其设置下的 sensitivity evidence，
不能升级为通用配方，也不能倒写成 2025 Mistral 3 release 已公开的完整训练机制。

### 扩展输出词表时单独保护原语言分布

Query→semantic ID 的监督训练在专门检索器上简单直接；若还希望同模型保留语言行为，新增 SID vocabulary 会使检索正确与原文本分布漂移成为两个验收对象。一个训练分支在原 text vocabulary 上重归一学生分布，由学生生成 text-only continuation，让冻结的原 base model 在相同学生 prefix 提供分布，再以 forward KL 保护原语言输出。Teacher 提供 token 分布而非生成 suffix；SID 监督仍训练检索，不能由较小 KL 直接批准文档事实或回答。

Preservation 增加 rollout、base forward 与双评价成本；在线 controller 可以根据观测 KL 调下一步 loss 权重，却不是独立能力门。[SpeakGR v1 §3–5/Appendix B](https://arxiv.org/html/2609.35430v1) 只在三 backbone、两 corpus 上验证检索与 held-out 文本分布，部分 recall 仍下降，adaptive 缺 matched-average-weight 的完备归因对照；没有完整 retrieve–resolve–generate 或全能力保证。任务/语言回归不通过时，保留专用 retriever 加独立 generator、静态 preservation/replay 或原 checkpoint，不把概率保护升级为统一 RAG 能力。<!-- source-family:SF-2026-ARXIV-2609-35430 -->

Text-only continuation 刻意不采新增 token，使旧 teacher 的分布接口保持完整；若任务要求主动纠正通用 prompt 中新 token 的误激活，则需要另一种反馈语义。可以保留扩词表 rollout，在首次出现旧 teacher 不支持的坐标时显式定义惩罚并截断后缀，而非直接丢弃整条样本：后者改变参与训练的样本人口，不能称为同一监督目标。新 token 在专用任务中仍合法，不能把 teacher 无支持误当其语义在所有任务都错误。

[受限混合任务训练](https://arxiv.org/html/2512.24762v1)采用这种惩罚、截断及 clipped feedback，但未给惩罚相对丢样本的充分独立因果对照，也不证明无偏全词表 KL。截断改变 credit 分配，teacher 调用与 rollout 增加成本；分阶段恢复通用行为还可能损失专用任务收益。因此应分别复核两类行为，而非以“恢复能力”概括总效果。分布失配或净收益不成立时，text-only 保护、静态 replay 和专用模型仍是有效替代。<!-- source-family:SF-2026-ARXIV-2512-24762 -->

### 共享 Trace 的监督权重要与 Student Response 兼容

覆盖 student state 还不保证 teacher 的共享 trace适合每条尝试。若一条离线 teacher trace 要同时指导同题的多条 student on-policy response，可以先让teacher在各自prefix上评分，汇聚有限支持集上的稀疏分布差异形成兼容性proxy，再与“teacher正确性相对该response是否改善”分别归一化，路由为 stop-gradient 的 response权重。最终仍计算密集 token KL，改变的是哪条response获得多大监督，而不是把稀疏TRD当作正确答案或全部训练loss。

这种group内路由用额外teacher评分、reward和归一化状态换监督分配，也会继承 verifier噪声、response长度和teacher偏差。ThinkOPD的[§3–4/Table2–5](https://arxiv.org/html/2609.37044v1)中reverse-TRD、无reward和原始KL等对照支持其数学任务上的局部选择，但不证明兼容性proxy有普适因果含义；异步单版本group queue至多一个update的滞后仍不是无滞后，单轮训练时间也高于普通OPD。没有可靠group outcome、共同trace难以成立或路由收益不足时，uniform OPD、独立teacher continuation和verified SFT继续共存。<!-- source-family:SF-2026-ARXIV-2609-37044 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-34386:start -->
只在student TopK上重新归一teacher/student，减少logit与backward状态，却把全词表目标换成选中集合的条件目标；低概率token也可能有重要teacher correction。另一分支先在不保存autograd图的条件下计算全词表reverse-KL correction，再按其幅度选择可微输出头坐标，以正、负两侧的残余补偿保各自总mass与zero-sum。观察范围和微分范围因此分开，选择依据不是student概率或仅抽中token。

补偿只保有限聚合量，不等于逐坐标dense gradient；batchglobal预算与每侧cap也会改变位置间分配。[SparseOPD v1 §2–4/B.4](https://arxiv.org/html/2609.34386v1)仍执行完整teacher/student前向与backbone反传，节省的是需微分的head状态，plan、搬行和梯度累积新增费用。受测extra backward allocation下降不等总显存降低同比或完整step加速，效率对照的完整step反而更慢，质量也有退步。内存足够或tail误差不可接受时保留exact全词表KL；近似分支须分别验收gradient偏差、完整成本与held-out行为。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-34386:end -->

### Teacher Text Continuation 可以免去 Logit 接口，但不能免去状态与成本

对 student 每个已有prefix查询teacher分布，便于逐token蒸馏；但teacher建议修正之后，下一目标仍条件化于student原来的错误token，而且黑盒teacher未必提供logits。另一条路径每轮重新采集student前缀，再让teacher在此前缀上沿**自己的后续选择**续写有界suffix，用student tokenizer重分词后只对teacher suffix计算CE。Prompt、student prefix以及多轮环境observations保留为condition但全部mask出loss；训练的不是student旧错误，也不需要teacher和student vocabulary逐ID对应。

这延续了混合occupancy分支，却把监督接口限定为teacher text，不是普通token-KD的无损近似。Teacher continuation不能保证恢复不可挽回的prefix，有界suffix也不保证已完成或验证正确；异步采集必须记录policy revision，OLIVE的[§3–5/AppendixA](https://arxiv.org/html/2609.36246v1)中depth=3只是最大update lag。其RLVE9K/18games、Qwen3学生与8×H200成本对照使用top-16 KL近似OPD，并未比较exact全词表KL；AgentGym和文本API teacher结果仍受任务/调用预算限制。若teacher接口与数据稳定、state覆盖已足够，offline SFT更简单；续写成本过高、prefix无法恢复或文本teacher不可靠时，保留原checkpoint、已有OPD或外部verifier，不能由免logit接口推导免teacher调用。<!-- source-family:SF-2026-ARXIV-2609-36246 -->

同为均匀挑选student前缀，采样分布仍可能不同：先等概率选择trajectory、再均匀选其中一轮，使每条trajectory等概率；先在固定最大轮数支持上选切换点、到不了便拒绝，则接受集合更接近pooled-turn分布，长trajectory有更大权重。[受限续写对照](https://arxiv.org/html/2607.04574v1#S2)还将teacher生成token（含被过滤部分）与最终保留、实际用于训练的teacher token分开；过滤方案可能在两条费用轴上反向排名，不能只按保留标签衡量成本。Teacher输入与API、student rollout与训练、环境和核验仍另付费；长度选择有偏、前缀无法可靠恢复或总成本收益不合适时，明确按trajectory采样、较短或不过滤的续写及原verified示教仍可采用，不能把两个“uniform”或一个标签预算视为相同的occupancy与完整成本。 <!-- source-family:SF-2026-ARXIV-2607-04574 -->

### Privileged Teacher Evidence 必须做差分验证

Teacher completion 也可能沿错误 prefix 同向偏离。使用 privileged evidence 时，应比较同一 teacher 在有/无额外证据下的 target 差异，并以 verified outcome 决定接纳、降权或丢弃；额外 forward cost 与视觉错误仍是失败面。<!-- source-family:SF-2026-ARXIV-2609-16459 -->

同一reference还可以生成多份受限teacher视图，而不把完整答案始终暴露给target producer：[MASS的受限分支](https://arxiv.org/html/2610.38154v1#S3)在同一student prefix上独立遮掉reference片段，取teacher概率的算术平均；full-reference分布只作anchor，不混入这份target，target与选择权重的梯度另行detach。这样区分“参考提供什么条件”和“学生模仿什么分布”，不把多次mask当作多个独立正确解，也不保证teacher不再泄漏答案。有限mask统计量在条件下无偏，不使clamp后的插件权重或带正则/EMA的Shapley估计也无偏；mask diversity也不是正确性。有限数学30K/250step结果的Avg@12是回答平均正确率，不是pass@12，未给多trainseed且额外teacher/memory费用不能省。Reference制备、全部mask routes、teacher前向、student采样与独立结果回归均付费，FLOPs估算不是walltime；参考、目标或预算不合时保普通verified示教/蒸馏与独立verifier，不由较平滑target授普遍去泄漏或免费收益。<!-- source-family:SF-2026-ARXIV-2610-38154 -->

参考答案带来的teacher增益，还可用另一份条件基线拆开，而不把有参考的全部偏好都交给student：在同一冻结base与student prefix上，分别读取question+reference、reference-only及question-only三份分布，以前两者的logprob差提出与题目相关的residual，再锚到不读reference的分布，经中心化、有界变换和归一后作为蒸馏目标。[受限条件残差分支](https://arxiv.org/html/2607.02234v1#S3)将“参考本身容易预测什么”与“题目加入后改变什么”分账，但这种代数差不是已识别的纯推理、因果信用或全部答案泄漏消除；实际clip/归一目标也不等理想PMI。三份条件、base/prefix、温度、residual尺度和梯度边界须共同绑定，token目标接近、反思marker增多与最终可执行正确分别验收。额外冻结前向、student rollout、选参与所有checkpoint/新旧质量回归都付费；reference错误、条件基线失配或净收益不合时，保普通verified示教/输出蒸馏、较弱辅助项与独立verifier，不由一个残差名字、best snapshot或局部开销比例批准可迁移思考、无遗忘与免费监督。
<!-- source-family:SF-2026-ARXIV-2607-02234 -->

特权分布的可用性还可按当前prefix剩余的合法空间检查，而不只相信teacher的高概率：student在原图/指令下生成坐标prefix，teacher另看goldbox提示；若其top digit仍允许后续digits落进对应轴的gold interval，才给较高门值，再与该top概率共同缩放整份teacher分布的token KL。[当前纠偏后的受限接口](https://arxiv.org/html/2606.18101v3#S3)检查的是可完成性，不是当前digit唯一正确、完整点击已过验或部署时可用oracle。保留失败位置的soft gate也不一定使绝对weight低于1，只是相同confidence下相对pass减半，不能称丢弃全部错误监督。Student prefix、box/parser、gate/scale与EMA teacher更新历史须共同保存，冻结分布梯度不等teacher资产从不更新。有限联合配方可优于单gate/单scale，却不证明两者各自必益或置信度已校准；后到的full-epoch RL对照亦不与原少步、异decode/rollout预算拼同费优势。全部gold制备、双路full logits/EMA、student采样和独立真实grounding回归计费；未知box、多步状态或净质量不合时，保可靠普通蒸馏/verified示教与独立UI执行检查，不让训练门批准实际点击。<!-- source-family:SF-2026-ARXIV-2606-18101 -->

当 teacher 能识别 student 的错误，却无法从这些错误前缀继续答对时，单纯增加 on-policy 覆盖还会重复收集不可靠监督。一条有可靠 reference 的条件分支，让 teacher 指出错误段、引用错句并给出修正；student 保留到最后错误段的前缀，带这份 critique 重新生成 suffix。随后 teacher 在带 critique 的条件下评分，student 的训练 log-probability 却在去掉 critique 的历史上计算，并只监督新 suffix，不要求模仿保留前缀中的旧错误。识错、续答恢复和 reference 正确性是三份责任，不因为来自同一个 teacher 就合并成真值。

这里的 suffix 是带反馈采样、无反馈求 student log-probability，因此更新只是 surrogate，不是原无反馈 reverse-KL 的无偏梯度。[CriticOPD 的有限数学对照](https://arxiv.org/html/2610.20572v1)还显示生成长度和可用预算会改变结论：4k/8k预算下可低于原OPD，较宽预算才显优势。Reference制备、critique、改写、teacher评分及更长输出均付费；它不保证部署时无需足够reasoning预算，也不证明teacher总能恢复错误状态。反馈或reference不可信、错误前缀无法修复或净收益不合算时，保留普通OPD、可信解答SFT与外部verifier。<!-- source-family:SF-2026-ARXIV-2610-20572 -->

特权teacher对原prefix提出另一token，只训练那个位置，并没有收集沿新token继续走的student状态。一个条件分支在有可靠反馈的失败rollout中，用teacher–student divergence提出branch位置，保留更早prefix、强制一次teacher选择，再把suffix生成交回student；随后在这条新轨迹上查询特权分布。Teacher拥有单次branch提案，而student仍产生后续context；原始feedback的identity须保留，新轨迹即使仍失败也可能提供蒸馏信号，不能把采集资格冒充成功认证。

最大分歧不等于错误位置，替换一个token也通常不足以原地修好程序；收益应与同位置保原token重采suffix的control分开。Branch scoring、重新生成和再次蒸馏新增费用，更多branch在固定反馈下反而可退步；有限coding的相同步数与完整wall-time预算也不是同一对照。Student无法继续该分支、反馈陈旧或实际执行质量不稳时，保留原trajectory监督、teacher有界续写或外部verified数据；不把trajectory steering升级为局部修复或普遍能力保证。[coding方法与预算边界](https://arxiv.org/html/2609.30878v1) <!-- source-family:SF-2026-ARXIV-2609-30878 -->

有可复原的交互环境时，修复监督还可以来自真实执行分支，而不只是 teacher 对原 prefix 的建议。一条[受限经验蒸馏分支](https://arxiv.org/html/2603.16843v1)让 policy 从反馈提出回退位置和诊断，先 reset 环境并重放原动作前缀，再由诊断条件化新动作；训练时把该动作配回不含诊断的原 history，并混入成功轨迹 rehearsal。这改变的是监督 target 与部署条件的配对，反思位置不是因果根因，分支产生的动作也不自动取得终局成功资格；只截短文本不能复原环境副作用。须分别保存原观察、重放后状态、诊断来源、target 接纳与 checkpoint，并独立验收无诊断部署下的质量。有限结果中多次采样覆盖改善仍可伴随单次成功率反退，Pass@k 不是新能力支持集合的证明；反思、reset/replay、分支采集与额外 SFT 都付费。环境不可逆、反馈不可靠或修复 target 失真时，保留已验证成功轨迹、原 teacher 监督或运行时受限恢复，不把 offline 蒸馏当线上安全回滚保证。<!-- source-family:SF-2026-ARXIV-2603-16843 -->

### Prefix Replay 同时承担复用与 Distribution-shift 债务

Fully online distillation 让 student 在自己访问到的 history 上得到 teacher conditional，能减少纯 teacher
demonstration 的 state mismatch，却必须反复执行 environment、tool 和 teacher；直接重放 teacher 的最终 action
最便宜，但 student 从自己的早期错误分叉后便失去覆盖。多轮环境中可以复用包含 observation 的 teacher prefix，
只让 student 在被监督 step 生成 action，再在同一 prefix 上查询 teacher distribution：

```text
versioned teacher trajectory and environment observations
→ sample a prefix / step under an explicit reliability schedule
→ student generates the current action only
→ teacher returns token conditionals on the same prefix
→ KL update without live environment execution
```

它降低在线 environment cost，却没有消灭 on-policy gap，而是把 gap 拆成两部分：replayed prefix 不是 student
occupancy；teacher 在较晚或异常 prefix 上也可能不可靠。按 step 衰减采样只是 reliability proxy，不是 correctness
证明。Prefix pool 因而必须绑定 teacher、environment、tool/schema、observation、student checkpoint、sampling
schedule 与 expiry；stale observation、support hole 和 mixed-version pool 都要能被审计。Online OPD 在环境便宜、
需要探索失败恢复时仍合理；普通 offline SFT 在没有 teacher logits 或只需行为复制时更简单。ReOPD 的作者实验
只支持其 math/search 合同中的成本与质量折中，不证明固定加速倍数或跨环境优势。

另一条 weak-to-strong 分支不模仿弱 teacher 的最终 policy，而在 strong student 自己的 prefix 上转移
`post-RL teacher / pre-RL reference` 的 token log-ratio。它试图转移的是“RL 改变了哪些相对偏好”，不是弱模型
的绝对能力上限；代价是双 checkpoint identity、top-k coverage、KL/length sensitivity 与额外 on-policy query。
只有 teacher shift 在 student states 上仍有意义时，这种 dense signal 才成立。它与 prefix replay 解决不同问题，
不能合并成一个默认 distillation recipe。

移动端或 GUI Agent 的 demonstration 还包含环境 intervention，而不只是文本答案。Synthetic trajectory 若
允许 generator 读取 privileged app state、全局地图或自动纠错器，训练 artifact 必须明确哪些 observation 在
部署时可见、哪些只用于生成/过滤：

```text
privileged environment trace
→ observable-state projection
→ action / recovery demonstration
→ executable replay and filter
→ SFT release artifact
```

OpenMobile 一类流水线支持用自动交互扩大轨迹覆盖，却把 app/version drift、reset、pHash/annotation error 与
global environment memory 写进数据合同；它不证明真实设备成功率可由 synthetic replay 外推。类似地，
Self-Distillation Zero 让后续尝试或 reviser 使用 privileged future evidence 时，teacher/reviser state 必须与
student deployment state 分离；future attempt 只可生成受验证 target，不能在评测时泄漏给 student。

因此技术演进不是单向替代：prompt-only control 适合可逆、按请求变化的 policy；filtered short-trace SFT
适合有可信 demonstrations 时直接监督目标轨迹；outcome RL 适合结果可验证且需要 exploration 的任务；
context distillation 则适合希望保留 student 自身 state coverage、又把稳定 prompt 行为迁入权重的场景。

部署经验还可以沿同一接口继续进入参数，但必须多一道 derived-state 边界。客户端先保存带环境 provenance
的成功/失败 trajectory，server 让当前 policy 将其压缩为可迁移策略；冻结 teacher 读取“策略 + student
prefix”，student 只读 prefix，并在 student 自己访问到的状态上完成 context distillation：

```text
raw deployment episode
→ provenance-preserving derived strategy
→ same-prefix on-policy distillation
→ versioned checkpoint
```

这不是把 Memory 简单“写进权重”。参数化降低以后每次调用的 Context 成本，却削弱按用户隔离、精确
删除和即时回滚，并新增 consent、poisoning、teacher staleness 与 forgetting。Raw episodic memory 在需要
纠错、审计和个性化时仍合理；高风险环境应先通过独立质量与隐私 Gate，再允许 derived strategy 进入训练。

### 复用局部正确 Prefix 时，要独立验证视觉依赖

多模态 self-improvement 若每次从头重采样，能够保持 trajectory diversity，却浪费已经正确的早期推理；直接复用
完整旧轨迹又可能把文本先验伪装成视觉推理。一个中间分支保留经 outcome 验证的 partial-correct prefix，从失败
位置继续 resample，同时读取 intermediate-layer visual-attention signal，筛除几乎不依赖输入图像的候选。Prefix
pool 拥有可复用轨迹状态，attention sensor 只提供视觉依赖 proposal，任务 verifier 仍拥有正确性 verdict。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11931:start -->
该机制以更多中间激活采集、阈值校准和版本化 prefix 状态，换取较低的重复采样成本与更强 visual grounding；但
attention 不是因果解释，错误 prefix 会约束后续搜索，过度复用还会降低 diversity。sensor 漂移、视觉依赖证据弱或
任务分布变化时，应回退完整 resampling、原始 SFT/DPO/GRPO 数据路径和独立视觉反事实检查。现有证据只支持
exact-v1 所测 2B–8B 多模态模型、五个 benchmark、8×A800 80GB 与最大输出 2048 的设置。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11931:end -->

## Demonstration Schedule 也是 Objective 的一部分

前面的蒸馏区分了目标与访问状态；固定这些定义后，训练仍须决定何时、以多大频率消费哪类样本。把难题、长轨迹或旧任务安排在不同阶段，会改变经验风险及其优化路径，不是给同一份数据换个加载顺序就必然等价。下面从信息逐步揭示，走到长度、重复、难度、能力配额与停止点。

派生示教每轮重建时，要分别记录**谁生成下一批样本**与**从哪份权重开始训练**。[ReST-EM 的受限实验](https://arxiv.org/html/2312.06585v1#S3)让当前模型为原任务生成多个候选，保留通过二元检查的答案；本轮却从同一个预训练底座重做 SFT，不在上一轮微调权重上接着训练。于是上一轮有用的变化可以通过新数据继续传递，但没有假定旧参数更新应原样累加。采样、失败检查和重新训练都计费；在作者代码任务上，后续轮次反而退步。应分别版本化样本生成器、检查器、训练起点和数据覆盖，以留出任务决定是否再跑一轮；当通过样本不足或域外表现退化时，保留一次过滤微调、可信示教或已验旧版本。<!-- source-family:SF-2023-ARXIV-2312-06585 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24432:start -->
把单轮答案拼成多轮对话，在每一轮所需信息已经完整出现时，是便宜且可控的训练数据构造；真实会话却经常把信息逐步揭示，模型若在证据不足时仍直接回答，就会把单轮能力误用成多轮猜测。更受约束的自蒸馏路径为同一问题构造 information-equivalent 的完整视图与分步视图：完整视图产生可验证目标，分步视图要求模型在信息不足时 defer 或 clarify，在信息闭合后再复用同一能力。

这种 view-asymmetric 训练能缩小单轮到多轮的接口差异，却高度依赖“两个视图确实信息等价”。遗漏条件、错误配对或 teacher 自信偏差会把错误行为蒸馏到 student。数据 owner 必须记录 view transformation 与等价性检查，训练 owner 只消费已验证 pair；等价性无法建立或 held-out 对话回归时，应回退显式澄清策略、人工标注或外部 teacher。现有证据只支持论文披露的 grounded context、自蒸馏与实验，不证明任意多轮能力都可由单轮能力自动迁移。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24432:end -->
<!-- source-family:SF-2026-ARXIV-2605-24432 -->

学会消费语言反馈，也不自动学会主动索取缺失信息。一个受限数据构造在错误的 student turn 处，用随轮次衰减的概率将猜测替换为合成问题；造问题时 teacher 可读私有正确答案，而 student 的实际对话输入仍只包含公开历史。[Social Meta-Learning 的 Q-priming](https://arxiv.org/html/2602.16488v1#S4.SS4)因而改变的是 question demonstration 的分布，不是给部署问句附带答案，也不同于让完整与分步视图直接共享一个目标答案。成功对话 SFT 和后续 conversation RL 各有作用，有限静态数学/代码实验中的提问增加不认证问句价值、动态用户意图理解或所有增益由替换规则造成。教师造题、对话筛选和多轮 rollout 都增加成本；匹配 generation steps 不等匹配教师调用与总 tokens。teacher 偏差、提问质量或用户效用未验收时，继续采用已核 view pairs、人工澄清示例或显式询问策略，而非默认把所有错误回答改成提问。<!-- source-family:SF-2026-ARXIV-2602-16488 -->

减少学生可见的中间文本，是另一种demonstration schedule，而不是只少算几处loss。一个跨语言语音指令分支先以目标语言指令、核心语言指令、核心语言响应和目标语言响应作四段监督，再按epoch逐步压缩前面三类文本：按句保留前若干词组并标记省略，最后仍预测目标语言响应。它同时改变teacher-forced条件历史、监督长度和部署时生成的中间token；被删内容不再像loss mask中的token那样继续供后文读取，因此不能称为逻辑原样转入隐状态。[受限XS-CoT对照](https://arxiv.org/html/2504.20835v1#S3)中，压缩节省中间token却降低部分任务评分，原ASR、翻译和指令能力也须单独回归；合成语音与代理judge不认证自然流量或推理忠实。应绑定分段/删减schedule、阶段checkpoint、监督格式与生成预算，并计入翻译、语音制备、过滤、多阶段训练和质量验收成本；质量或协议失配时，保留完整可信轨迹、普通目标语言demonstrations与原checkpoint，不由token更少签发墙钟或能力保持。<!-- source-family:SF-2025-ARXIV-2504-20835 -->

预算监督还可分成题目与步骤两级：先从教师已采且最终答对的候选中取最短step数，分桶训练router，在部署prompt中给step-range；再在训练期以step-PPL相对排序、收紧retention后的局部NLL差及token embedding梯度敏感度提出step内压缩信号。[HAB的受限接口](https://arxiv.org/html/2606.01168v1#S3)不把这些代理变成真实难度、最少必要步骤或Pareto最优，部署也不在线执行Fisher剪枝。教师无成功链的题目已被排除，过滤后小测试集的准确率与token数不能当原benchmark全人口或组件单因果；候选生成、校验、router、PPL/probe、梯度求值及全部适配均计费。Hard选择的反传/对齐未闭时不补完整训练recipe；代理、质量或总费失配时，保固定范围、完整可信trace与普通SFT，不由参数内化或更短输出批准逻辑保真和净加速。<!-- source-family:SF-2026-ARXIV-2606-01168 -->

长reasoning示教还可以按长度分阶段消费，而不让多数短trace一直承担最大context的并行配置：先训短bucket，再扩至目标长窗，并在各stage分别选择packing与并行度。这里改变的不只有计算shape；不同推理模式的长度分布不同，最后只读长trace可能把原本可控的medium/low模式推成统一长回答。[Nemotron-Math的受限对照](https://arxiv.org/html/2512.15489v1)因此在最终长窗继续混入少量较短模式样本，保留模式支持，而不是由最终数学均分自动批准行为未变。Bucket边界/顺序、stage checkpoint、TP/CP/专家配置、各mode采样和输出预算须共同版本化；配置更适合短序列的步时收益，不单独证明课程顺序因果。分桶仍有超过平均描述的任务退步，unit-test或model多数通过也不鉴定每步trace；全部原生成/工具/判分、分阶段训练与重配置、短长mode及旧能力回归均付费。长度分布、mode保留或真实预算不合时，保full-length joint、较保守分桶与可信混合示教，不由局部训练倍数批准无损、所有任务更优和完整生命周期净速。<!-- source-family:SF-2025-ARXIV-2512-15489 -->

一次看到更多不同样本通常提高 coverage，但长 reasoning demonstration 中真正决定策略的稀有转折可能只出现
一次，容易被大量常规 token 稀释。重复同一 verified trajectory 能增加它在经验风险中的权重，却不会创造新证据：

```text
verified long trajectory
→ repeat or resample under an explicit schedule
→ change token-level gradient frequency
→ monitor exact-task gain, transfer and memorization
```

因此 repetition 是 sampling policy，不是“免费增加数据”。它可能强化关键长程结构，也可能记住答案、压低分布覆盖、
放大 demonstration error。旧的 broad-mixture SFT 在迁移和抗记忆优先时仍成立；只有在 trajectory 已独立验证、重复率
与总 token budget 一起报告，并用 held-out variants 区分结构学习与逐字记忆时，重复 schedule 才是可解释 actuator。

判断 repetition 是否已经过量，还要区分 held-out token likelihood 与任务级泛化：训练集 next-token accuracy 接近饱和、held-out CE 上升，不必同时意味着可验证推理任务的成功率下降。一个受限 long-CoT SFT 对照固定 optimizer updates 与 batch 1，在 nested 数据子集和独立训练 run 中交换 unique samples 与 epochs；训练 token accuracy、termination 和下游成功率出现相关饱和，但固定 updates 不是固定训练 tokens/FLOPs，也没有识别重复带来收益的唯一因果机制。

因此 memorization 可以作为停止加 epochs 的诊断信号，却不是成功的充分条件或单调保证。[精确 v1 §2/§4 与 Table4](https://arxiv.org/html/2602.11149v1) 中较小模型在接近完全记忆前已经达到任务峰值，继续重复会反退；teacher/data quality、答案终止、遗忘与新任务 coverage 仍须分别验收。应联合观察 held-out CE、task success、transfer 和错误轨迹影响，而非只因一个指标改善或恶化就放行/否决；不能由这组 Qwen3/Olmo3 的有限实验得出“重复可以普遍替代新数据”，原 broad-mixture 与增加覆盖的分支仍成立。<!-- source-family:SF-2026-ARXIV-2602-11149 -->

On-policy distillation 则处理另一种偏移：offline teacher traces 质量高，但 student 运行时会访问 teacher 从未写过的
prefix。让 student 先采样自己的 trajectory，再在这些 prefix 上读取 teacher/reference logits，可把监督移到当前
policy state distribution；reward extrapolation 或 KL constraint 只负责在 teacher 覆盖之外限制更新，不能证明这些
状态本身正确。系统必须绑定 rollout policy、teacher/reference snapshot、tokenizer、reward 和 refresh cadence。
Offline distillation 在 teacher 输出可预计算、成本和稳定性优先时仍更简单；on-policy 路线以额外 generation、teacher
forward、policy lag 和 self-reinforcing failure mode 换取更小的 state-distribution mismatch。

On-policy distillation 还可按 source rollout 的 advantage 选择 teacher anchor：高价值状态更靠近 teacher，
低价值或错误状态允许更强纠正。这比统一 KL 更贴近 deployment distribution，却把 reward/verifier calibration、
teacher revision 与 coefficient endpoint 写进 objective；公式与 prose 的端点若冲突，不能自行选择有利解释。
固定 offline KD 在成本、稳定性或 source probability 不可得时继续合理。RLAD 只提供受限实验，不证明
advantage-conditioned anchor 在所有 reasoning policy 上优于统一 teacher constraint。

自蒸馏时，同一初始权重也可提供两份不同参照：一份 teacher 读取训练期真实答案，另一份 base prior 只读取问题与当前 student prefix。前者能给纠正信号，却可能压低 student 正在探索的续写；[受限双参照分支](https://arxiv.org/html/2607.10805v1#S4)在较高熵的位置，按已采 token 的 student 概率加权 log-ratio 提出 gate，将 teacher target 与冻结 base prior 混合，再做同 prefix 的分布监督。这个 gate 只提出哪处少听 teacher，不是 teacher 真伪概率；单词级 pointwise 贡献不是完整 KL，高熵、更多“wait/check”亦不等实际推理更好。Base prior 同样会错，过度保护会稀释正确纠正，较大 sandbox 或动态权重也不是所有模型、指标都更优。两份参照的可见输入、checkpoint、采样 prefix、词表、停止梯度与 gate 规则须共同保存；阈值拼接和未闭极限解释不补成连续控制或普遍收敛保证。GT 制备、两路参照前向、全部 student rollout/训练、选 gate 与独立旧新任务回归均计费，短训练 trace 也不能代替长推理验收。参照支持、探索或质量费用失配时，保普通 verified SFT、较弱固定混合、原 teacher/base 与独立 outcome 检查，不由 marker 密度恢复或较低蒸馏 loss 批准无忘、真实 reasoning 保持与免费对齐。

<!-- source-family:SF-2026-ARXIV-2607-10805 -->

在完整 student rollout 太贵时，可以只扩大监督 prefix 的局部邻域：在 gold prefix 上采样 student next-token alternatives，再在各 alternative 后读取 teacher 的一步 conditional distribution，做局部 KL。Ribbon mask 让各候选只看共同 gold prefix、互不看见其他候选，从而在 expanded sequence 中合并 teacher/student forward。视觉监督另以 instruction-to-vision attention 的跨 query 变化选择层，并把 teacher attention 聚合为 visual-token KL 权重；这是数据条件的监督 proposal，不是 attention 证明视觉因果贡献。它与完整 on-policy distillation、offline gold-prefix KD 共存，缓解的是局部 exposure mismatch，而不是完整部署 state distribution。

[受限原始证据](https://arxiv.org/html/2602.09483v1)只覆盖 image-text teacher/student；固定少量 alternatives、teacher support 与 gold 历史不能称 fully on-policy 或完整长 horizon 覆盖。Attention 加权单独也有任务退步，联合路径并非每格优于单项；ribbon 合并调用仍增加序列与计算，所测训练时间从 355 到 509 小时、显存从 70.6 到 75.6GiB，同时间扩训基线仅提供局部反侧，不签发普遍免费收益。Teacher/层选择/候选策略失配、成本或质量回归时，保留普通 offline KD，或在有预算时采真实 student trajectories；不以局部一跳 KL 取代部署可靠性验收。<!-- source-family:SF-2026-ARXIV-2602-09483 -->

### Data Difficulty 在 Generalization 与 Extrapolation 间重新分配容量

容易样本有助于稳定拟合已见分布，困难样本则可能提供外推所需结构，但过难或过少会让梯度被噪声和偶然策略主导。SFT recipe 因此不能只追求平均难度或最大难度，而应按目标能力分别验证 in-distribution generalization 与 out-of-range extrapolation。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12906 -->

若 difficulty 来自当前初始化 policy 的多次采样，则“全对、全错、混合”首先是这个 policy、sampling 和 verifier 下的 outcome 组，不是题目固定难度。在二元 reward 的 group-relative 更新中，全同 outcome 可使 reward advantage 项失活；存在 KL 或其他辅助项时，不能说整个梯度为零或该题被完全删除。Teacher-answer CE 仍可监督这些题，所以 SFT 与 RL 的差额同时包含训练目标与有效数据人口；应先检查 population/support，而不把局部 OOD 差额归为“RL 天生泛化、SFT 只会记忆”。<!-- source-family:SF-2026-ARXIV-2602-10815 -->

这种 outcome 条件筛选增加预采样、checker 与 policy revision 绑定成本，筛出的 medium 也会随能力变化。[受限VLM对照](https://arxiv.org/html/2602.10815v1)在其模型和数据上显示某些 hard 切片改善 ID 却损害 OOD，但 medium、全参数和跨模型结果并非逐点优于原路径；相同 optimizer steps 也不等相同 response 数、training tokens、KL 或总 compute。筛选人口过窄、teacher 质量不稳或 held-out 切片退化时，应恢复 mixed coverage、普通 CE 或原 RL 路径，重新匹配 support 与预算；不能由一次静态筛选推出难题普遍无用或 curation 可普遍替代 RL。

当初始化状态需要同时决定学哪些轨迹与采用什么目标时，可用另一种有限探针而不预先 rollout：在冻结初始 checkpoint 上，对有 gold answer 的有效 response 做平均 NTP loss 的一次 backward、不更新参数，汇总各层 Q/K/V/O 与 gate/up/down 投影矩阵的梯度 Frobenius norm，以浓度统计和当前 corpus median 将低浓度轨迹分给 SFT、高浓度轨迹分给 RL。它改变跨目标的训练人口，不能当成题目固有难度、知识冲突或 RL 必需的诊断；checkpoint、GT、context、loss reduction、矩阵分组与 median/ties 必须绑定，矩阵尺寸/参数化改变也会改变比较，冻结初始评分不等于 SFT 后已刷新状态。[有限原始对照](https://arxiv.org/html/2601.07224v1)只覆盖两种 8B 模型与两个 Agent benchmark、三 seed；OOD Gini Pick 仍低于 GiGPO、Clean 切片低于 GRPO，随机路由也有接近的相对加速，不能把相比 full-RL 的大部分费用节省全归浓度 sensor。探针、SFT 与 RL 全部付费；路由回归、测量身份改变或无净预算收益时，保留随机 mixed coverage、full-SFT/full-RL 与原 outcome 条件选择，不由静态浓度授予普遍泛化或计算保证。<!-- source-family:SF-2026-ARXIV-2601-07224 -->

监督轨迹的可学习性还要与算法本身的最优性分开：对同一道问题，更短、全局最优的推导不一定给 next-token predictor 更容易拟合的局部转移。[受限最短路径对照](https://arxiv.org/html/2507.05362v1#S4)在相同训练 token 预算下发现，连贯的深度优先回溯轨迹可胜过最优动态规划轨迹，即使前者因此见到更少图；机械重复步骤并未取得同样收益，随机重复还可诱发循环。这支持按轨迹结构与局部可预测性检查示教，而非按长度或最终正确性单独排序；next-token confidence 仍只是该设置中的相关代理。实验限自定义 token 语言与小型 decoder，不能推出自然语言推理越长越好；轨迹生成、额外训练/输出 token 与独立泛化回归均付费，迁移或预算不合时保留较短正确示范、混合结构与明确生成上限。

难度由生成器或 solver 定义时还会引入测量偏差。现有合成推理实验不证明同一曲线适用于开放任务；外推收益不稳定时，应混入基础样本、扩大覆盖并回退以 held-out slice 选择配比。

### Diffusion-LM SFT 要同时决定学什么与何时学

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22939:start -->
统一随机 mask timestep 的 SFT 在 token 难度近似均匀时最容易实现；当不同 token 的学习阶段不同，curriculum 需要同时拥有 what（token difficulty）与 when（mask timestep）两个坐标。它们只决定监督 proposal，最终收益必须在 compute-matched baseline 与普通 SFT 下比较。

联合 curriculum 能集中训练预算，却会引入难度估计偏差、时间表耦合和训练—推理失配。exact-v1 只支持作者 diffusion LM、数据和实验；估计不稳、额外复杂度无净收益或泛化回归时，应回退统一 sampling 或 vanilla SFT。arXiv:2605.22939v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22939:end -->

### 从平均拟合转向覆盖尚未学会的序列

传统 SFT 重复采样全部示例，因为早期每个 token 都可能提供有效梯度；训练继续后，大量序列已被当前 policy
高概率复现，继续把预算平均分给它们会降低有限更新的边际覆盖。可以在冻结的初始 policy 上估计“已拟合”与
“仍在尾部”的序列，并只对后者增加训练权重：

```text
frozen pre-SFT policy
→ per-sequence fit / coverage estimate
→ retain under-fit tail under a fixed data budget
→ SFT update
→ evaluate both immediate capability and downstream RL initialization
```

这不是把高 loss 样本无条件当作好数据。高 loss 也可能来自噪声、错误标签、领域外样本或不可学习冲突；过滤器
还会随 checkpoint 改变，并可能暂时降低平均 likelihood 或 pass@1。若目标是为 RL 提供更广的可达行为，
coverage/tail 指标可能比训练集平均 loss 更合适；若数据小、噪声高或后续没有 RL，完整且均匀的 SFT baseline
仍更容易复现。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11290:start -->
序列级 tail 选择仍可能把不同 capability 混成一个平均难度。固定 token budget 下，可以先用冻结 probe 估计各 capability 的当前状态、饱和度和跨能力 spillover，再动态分配 targeted teacher supervision；allocator 只提出 capability/token 配额，teacher dataset、SFT objective 与独立能力回归共同决定是否提交。这样把“哪里还没学会”从单序列扩展为能力向量，而不是默认所有 teacher token 的边际价值相同。

动态分配会继承 taxonomy、probe 和 teacher 的偏差，也可能为一个能力加预算却伤害相邻能力。现有结果只覆盖作者 teacher/student、20M/150M token budgets、八类 capability 与 evaluator，不证明开放 taxonomy、安全或隐私维度同样有效。Probe 不可靠、能力耦合强或覆盖不足时，应回退 static mixture、均匀探索或 staged distillation。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11290:end -->


### 一个 Mixture 不必共享同一个 Stopping Point

随机混合多个任务并使用统一 compute budget，能避免 sequential SFT 的次序遗忘，且 controller 简单；
但各任务收敛速度不同后，同一 checkpoint 可能同时让快任务过拟合、慢任务欠拟合。预先独立测量每个任务
的最佳 epoch 也不充分，因为移除一个任务会改变 aggregate gradient，剩余任务的 stopping point 会随之移动。

一种实验性控制回路是保存 active dataset set、per-task held-out metric、compute cursor 与 rollback
checkpoint：在当前 mixture 上推进一段，识别最早越过 peak 的任务，回退到它的 peak checkpoint，将其从
active set 移除，再在新的 gradient field 上重新估计其余 stopping point。它把 schedule 从一个标量升级为
可恢复的 SFT state machine，也付出多次 rollout、checkpoint footprint、评测泄漏与 hard exclusion 的代价。
任务动态相近、held-out oracle 不可靠或存储预算紧张时，统一 global budget 仍更稳健；软降权也可能比直接
删除更适合需要持续抑制 forgetting 的任务。

若新任务只能顺序到达，无法一次混合所有历史数据，重放旧样本就是另一条保留能力的分支。固定比例的均匀 replay 状态简单，旧任务较少、分布稳定时仍合理；预算紧或样本变化较大后，可以把“何时重放”“每次用多少旧样本”和“选哪些样本”分开控制。一个受限方案为每条旧样本保存上次训练时间、loss 平滑统计与衰减/稳定性代理，再由间隔与比例安排批次、由代理决定采样偏好。这里的 memory strength 是人为维护的训练调度状态，不是模型内部记忆，也不认证旧任务真实能力；buffer 人口、loss 归一化、更新时间与采样规则共同定义这份状态。

这种自适应安排减少盲目均匀重放，却增加历史 buffer、代理校准、状态维护和实际 replay 训练的费用。[受限顺序微调对照](https://arxiv.org/html/2603.09892v1)在部分模型/任务提高保持指标，其他切片仍退步，间隔、采样与遗忘指标的内文口径也未完全一致，不能照录为通用最优或无遗忘配方。Lazy update 只减少代理更新，不抵掉新 loss 取得、重放 tokens 和旧任务回归；相同 optimizer steps 也不等相同累计工作。高 loss 可能来自噪声，衰减代理会陈旧或数值退化，须以独立的新旧任务质量及总预算验收；代理失配、历史样本受访问限制或成本不合算时，保留固定均匀 replay、较小更新或独立 adapter，而不是让代理分数自签保留能力。<!-- source-family:SF-2026-ARXIV-2603-09892 -->

若历史原样本已不能重放，还要问哪些派生状态允许保留，而不是把“无replay”当作无历史信息。一条[受限的分类适配分支](https://arxiv.org/html/2510.01649v1#S4)在源/目标共享类别、特征访问可用时冻结表示与视觉语言模型，保留源端模型/分类统计，用其联合提出的target伪标签另更新类均值与共享协方差读出；它将更新对象从骨干权重移到统计消费者，不是生成式SFT的等价替换。统计归一、融合及跨task累积/reset未闭时不能补完整recipe，低entropy也不认证标签正确；即使旧表示和均值不变，共享协方差更新仍能翻转旧决策，因此须绑定随机特征基、类映射/人口、置信权和发布版本，独立验新旧任务。有限消融支持这份保留选择，不隔离全部预训练/表示预算，也不授语义恒保、无遗忘或统计隐私；预训练、双编码、频率视图、矩构建/逆求解、校准与旧类回归都付费。标签空间、统计或旧能力失配时，保原读出/独立adapter、允许访问的可信replay或重新适配表示，不由免反传/免raw source批准能力保持。

<!-- source-family:SF-2025-ARXIV-2510-01649 -->

若适配必须更新backbone，而旧类只允许保留特征统计，保持旧参数与迁移旧读出是两份工作：用当前可访问样本分别经更新前后encoder编码，拟合受正则的坐标映射，再提出旧类mean/covariance在新空间的估计，供分类头重训。[受限漂移补偿分支](https://arxiv.org/html/2511.09926v1#Sx2.SSx2)可在线性map下迁移两阶矩，弱非线性则需采样再估计；当前类拟合好不证明同一map覆盖旧类，非线性映射也不保持精确Gaussian。Encoder版本、归一化坐标、旧统计、map与历次迁移须共同保存，KD保表示和统计重映射不能互相签收；未闭loss符号或数值坐标不照录为已核配方。双编码、矩存储/求解、mapfit或MonteCarlo、分类头重训及独立新旧类回归均计费，少量当前数据可使补偿反而伤旧类，借辅助数据又改变访问与预算。支持域、协方差或旧类质量不足时，保旧encoder/原统计、受限adapter或允许的可信replay，不由无rawexemplar和局部近joint成绩批准无遗忘、统计隐私或完整生命周期省费。

<!-- source-family:SF-2025-ARXIV-2511-09926 -->

若希望保留冻结encoder的坐标，也可不迁移旧统计，而在其后逐任务增加视觉/文本线性适配器，将所有适配器输出求和后交共享映射与层次监督。[一条受限CLIP增量分支](https://arxiv.org/html/2511.15633v1#S4)以语言模型生成的类树提出parent–child约束，在hyperbolic表示上训练锥关系与图文对比；任务结束后冻结virtual text anchors，旧类则保留原encoder的mean/covariance并采样feature surrogate。树是可错监督，不是策展知识真值；无raw exemplar不等于没有旧统计、类别先验或获得隐私。部署可把线性适配器权重求和，但旧统计/anchors与两路分类消费者仍有状态和费用，不能把名义可训练参数当全部生命周期预算。

这里的更新保护必须沿输入一起验：共享映射的gradient被投到累计pre-mapping特征的近似nullspace，只在这份固定特征支持和实际delta受限时约束旧线性读出；新适配器仍参与所有输入的求和，即便共享映射不更新，旧样本的输入表示也可能改变。旧适配器冻结不等整体旧表示冻结，AdamW的moments/decay也不自动继承rawgradient投影；小方差尾部不认证无遗忘。局部锥loss是软惩罚，融合两路分数及更多类别还会改变决策人口，有限平均准确率/可视化不证明真实层次或旧预测不变。树生成、特征/旧统计与surrogate、全部适配器训练、共享映射、C/SVD刷新与投影、双路推理和新旧回归全付费；树、统计支持或实际更新失配时，保冻结基座/旧读出、独立adapter与可用的可信replay，不由较少训练参数或nullspace名称批准无损持续适配。
<!-- source-family:SF-2025-ARXIV-2511-15633 -->

Tool-use SFT 还多了一层准入：任务本身适合调用工具，不等于 teacher trajectory 对 student 可学习。若把所有“允许工具”的
样本都混入监督，模型可能学到冗长调用格式，却在工具无益时也触发调用，并遗忘原有 text-only reasoning。更稳妥的 recipe
先筛选 `tool-suited task × executable teacher trajectory`，再与 text-only trajectory 按显式比例混合；checkpoint 同时观察
`pass@k`、tool-call validity、实际工具使用率与 response length，只有 form 与 substance 都稳定后才交给 RLVR。

这条路径增加 teacher 执行、轨迹验证、mixture 调参和 checkpoint 选择成本；teacher 错误或工具反馈不稳定会被监督直接固化。
纯文本能力足够、工具收益不可验证或执行环境昂贵时，保留 text-only SFT 更合理。受限证据只覆盖 Qwen3 4B/30B、竞赛数学与
4,325 个 RLVR 样本，且两个规模的最佳路径不同；它支持条件化的训练顺序，不构成通用 tool-use 配方。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06326 -->

达到可解析、可执行的冷启动门槛，也不意味着必须等监督准确率饱和才交给 RL。应从同一 cold-start 轨迹保留早期与较晚 checkpoint，以相同后续 RL 配置分别测训练分布、真实域外任务与全部预算；监督峰值不是后续可塑性的证书。[受限单击 grounding 对照](https://arxiv.org/html/2606.25964v1#S6)中，较早初始化用较低的分布内准确率换来更好的域外 RL 结果，完全没有 warm-up 又因格式失败而不足，故不能简化成 SFT 越少越好。低熵与零方差组是候选解释，未隔离有效更新数、采样人口或距 base 的差异；同 RL 步数也未匹配早晚监督、teacher 过滤与全部 rollout 费用。其标签与过滤仍依赖渲染几何、生成指令和带 GT hint 的 teacher，greedy 单击命中不认证长程 GUI 完成或副作用安全；测试集上反复挑 checkpoint 也不等未触碰的泛化验证。应在独立选择集上决定转段，另保原任务与域外终验；支持、质量或预算失配时，保留较温和的已验 cold-start、可信坐标监督与普通 RL，而不以饱和、更高训练分或少量 seed 的窄波动批准最佳 handoff。

<!-- source-family:SF-2026-ARXIV-2606-25964 -->

转入RL之前，还应把“是否需要先做SFT”与“哪份SFT checkpoint值得转段”分开：对同一目标分别保直接监督、直接outcome训练和串联三条路径，按底座已有能力、示范来源与全部预算验收，而不预设RL总胜或SFT初始化总有益。[受限视觉推理对照](https://arxiv.org/html/2512.12690v1#S4)中，较弱底座可更受益于teacher示范，较强底座的直接DAPO又可略胜串联；这只给条件化选择，不识别参数量或预训练分布为唯一原因。约50k筛过teacher traces的SFT与约30k RL数据、不同epoch/LR/rollout和外部抽答并不等预算，2k监督接近20k RL也不是十倍算力效率。应保存基础/转段checkpoint、teacher与样本、各stage及token费用、parser/judge和heldout人口，同时验原视觉、纯文与域外任务；训练reward上升而heldout下降是泛化/测量警讯，不独证rewardhacking的具体策略。全对或全错组可缺相对信号，但format等奖励仍须按实际定义检查，不能用单张示意图解释所有弱模型。全部示范拒绝采样、监督与RL候选/失败rollout、额外冷启动、抽答/判分和独立旧新任务回归均费；路径、判分或净收益不足时，保已验SFT/原base、较短受控RL与独立终验，不由一份均分、同source或可见推理批准普遍泛化与无代价组合。<!-- source-family:SF-2025-ARXIV-2512-12690 -->

## Scaffold-bound specialization：环境协议也是监督分布

调度再精细，也只能训练样本实际展示过的交互。工具任务还必须保存“在哪个运行协议里成功”：先讨论特化专家与兼容产物的组合，再回到 scaffold 如何生产和消费这些轨迹。权重融合、参数内化与真实环境执行是分层依赖，不是一条无条件替代链。

Coding Agent 的 demonstration 不只包含代码，还包含 repository layout、tool schema、termination rule、
error recovery 与 scaffold prompt。若只在一种 harness 上训练，模型可能学会协议捷径而非可迁移能力；同时混合
许多 scaffold 又会扩大格式冲突和 regression matrix。更可审计的演进是：

```text
general code/model checkpoint
→ executable repository tasks with scaffold identity
→ scaffold- or domain-specific SFT/RL experts
→ per-domain retention and cross-scaffold evaluation
→ distill into one deployment artifact, or keep experts separable
```

合并 artifact 减少在线 routing 与运维成本，却可能掩盖 negative transfer；保留专家便于独立 rollback，却增加 serving
状态和选择策略。无论哪条分支，teacher/expert checkpoint、task environment、tool template、reward/verifier 与
distillation dataset 都必须有 lineage。Qwen3-Coder-Next 报告为这条 staged specialization 提供了厂商实验，
但其模型规模、任务数量、context 长度和 benchmark 结果不是通用训练配方，完整训练实现也未公开。

相同base上独立得到的SFT与RLVR checkpoint，还可以先各自减去base形成task vector，再在产物层组合，而不重新交替两种训练目标。幅值大的向量可能淹没另一支，逐参数符号冲突也使直接相加不稳；一个受限分支分别保留各向量高幅值位置，再恢复各自原L2norm，最后搜索两个合成系数。这里保留的是各向量的原强度，不是将二者强行等范数；不再梯度训练也不等于没有产生改变后的模型权重。<!-- source-family:SF-2026-ARXIV-2605-00610 -->

系数可以由少量未标注query上的回答一致性与perplexity共同选择，但二者都只是选择proxy，反复答同一个错误不能认证能力融合。DoTS的有限对照仍依赖source质量与互补性，改造sparsifier的既有merge已接近其平均分，弱source也有反退；不能把全部差额唯一归于稀疏或由参数符号推断普遍训练冲突。原SFT/RL、候选生成、系数搜索与分任务保留回归都计费，已有checkpoint后的搜索便宜不等全链免训练。初始化不兼容、proxy退化或任一目标回归时，保留原source、独立adapter/experts与已有训练整合，不让高consistency自签release。

可用checkpoint不止两份时，先选哪些source与再调多少混合权重是两个选择层：可先在同base、同架构池中选子集，再用有标签validation的前向结果优化共享权重与模块scale，并声明BN等非参数buffer如何随合并产物消费。[受限子集合并分支](https://arxiv.org/html/2606.17475v1#S4)的主对照跨module共享routing，模块scale不同不等各module已独立选source；将所选source身份复用到另一架构，也不使原tensor权重跨架构兼容。参与选择的validation不是未见测试，联合优化权重与scale也未隔离各自因果贡献。原source训练、子集/连续搜索、buffer处理与各域独立回归均付费，最终只部署一个模型不等全链免训练或全局最优；source质量、兼容性或目标域退步时，保留原checkpoint、固定混合或独立experts，不用选择后分数批准无损融合与净服务收益。<!-- source-family:SF-2026-ARXIV-2606-17475 -->

若迁移目标是借用Thinking端能力、同时保留Instruct端工具协议，还可把两端差向量当方向性proposal：分别用reasoning与agent行为的masked梯度评估该方向，再按block调幅，并用格式位置输入激活的SVD方向软抑制更新。[受限成对checkpoint证据](https://arxiv.org/html/2605.14084v1)中的梯度分数先聚成scalar，并非逐坐标共同下降mask；格式软抑制也只约束校准轨迹上的局部输出，不保证有限合并后schema、停机或工具动作不变。它增加target生成、梯度、SVD、搜索及回归成本，token代理不等真实墙钟，部分次级指标仍回退；endpoint不互补、工具面漂移或保留能力失配时，应重校准或保留原checkpoint/独立experts，不让trainingfree或nullspace名称替部署协议签字。<!-- source-family:SF-2026-ARXIV-2605-14084 -->

当运行协议也随训练迭代改变时，成功示教还要匹配下一版实际采用的runtime：轨迹身份绑定prompt、tool bindings与observation processors，将失败中的运行时缺陷交给harness修订，而只把验证通过、接口匹配的示教交给SFT；可在新runtime下补采，不能把后来被弃用的候选harness成功直接混成部署监督。模型与harness的候选分别固定另一方验收，冻结晋升集仍参与选择，不等独立泛化证据。[CoTrace的有限对照](https://arxiv.org/html/2610.10426v1)同时改变来源、补采、任务配额与重放，较小模型的匹配SFT仍无参数侧收益，不认证matching唯一因果或跨runtime不退。搜索、全部rollout、验证、补采、重放与梯度均计费，较低每轮成本不等较低全链成本；匹配样本不足、协议漂移或外部任务退步时，保留固定runtime的verified demonstrations、独立迁移回归和可回退的原pair，不由本轮晋升批准生产。<!-- source-family:SF-2026-ARXIV-2610-10426 -->

当任务目标是产生可执行 artifact，而不是复述答案时，synthetic demonstration 还可从 answer-only 扩展为
environment-grounded interaction：先生成带 validator 的合成任务，让 teacher 在 sandbox 中完成、调试并留下
trajectory，再只把通过独立 outcome Gate 的轨迹交给 student。它能把 tool use、失败恢复和 artifact state
带入 SFT，却也可能让 task generator、teacher 与 validator 共享同一 blind spot。静态人工 demonstrations
在需求难形式化、artifact 有副作用或独立 verifier 不存在时仍更可信；合成任务规模不能替代 held-out transfer、
污染审计和 compute accounting。

只有黑箱 teacher 的类别概率时，蒸馏还须决定多个 teacher 的监督怎样组合，而不能把最自信的一份分布直接当真值。一条受限同标签空间分支让 source teacher 与视觉语言 teacher 先在完整目标人口上分别求平均预测熵，再按目标样本量选择不同混合规则；少样本分支可以降低较低熵 teacher 的份额，较大人口则使用另一配权。这里人口级权重不同于逐样本置信选择，也不是正确率校准；类别接口、目标人口与两份 teacher artifact 一起定义监督身份，平均配权及单teacher蒸馏继续作为对照。<!-- source-family:SF-2026-ARXIV-2603-22908 -->

[必要方法与反侧](https://arxiv.org/html/2603.22908v1#S3)还把完整模型与子网的输出 JS 对齐，同其梯度 cosine 的差异目标分开；输出可比不使不同参数集合的梯度自动同维，原文共同坐标、共享参数与高阶反传责任未披露，不照录完整子网 recipe。有限域适配的样本量阈值和融合消融支持局部选择，却未把人口大小同类别/内容变化完全隔离；模型与任务仍有反退，引用别论文的排行也不是总预算匹配。全人口两teacher调用、prompt与伪标签刷新、额外子网求值/梯度及第二阶段训练均付费。零熵分母、监督共偏、类别迁移或净收益无法核验时，保留固定混合、经验证单teacher与真实标注任务检查，不让学生自更新伪标签签发可靠性。

### Scaffold 既是策略，也是训练数据生成器

程序化 scaffold 可以在 rollout 时分解任务、调用工具并产生 demonstration，再通过 distillation 把部分行为迁入参数。它因此不是一次性 prompt，而是与 base model、tool contract 和 compiler revision 配对的训练 artifact。模型在移除 scaffold 后成功，只证明某些行为被内化，不证明完整策略、异常处理或权限边界已迁移。

scaffold discovery、数据生成、蒸馏与重新编译可以循环演进，但每轮都可能放大旧错误并改变监督分布。平台应保留无 scaffold baseline、版本 lineage 与 rollback；任务简单或外部程序足够可靠时，继续运行 scaffold 可能比把一切压入权重更可审计。

#### 外部 Scaffold 既是执行策略，也是训练数据生产者

传统 SFT 把 demonstration 当成静态样本；当 rollout 由 procedural scaffold graph 生成时，数据分布同时受 base model、tool contract、scaffold 与 compiler revision 控制。平台应把这组配对关系写入 artifact identity，再通过 discovery、distillation 与受控 recompilation 演进，而不是只登记最终权重。蒸馏可降低线上对 scaffold 的依赖，却可能丢失分支条件与恢复逻辑；无 scaffold 测试只能证明受测行为，不证明策略已完整内化，遇到新工具或分布漂移时仍需回退原 scaffold 或重新生成证据。
<!-- source-family: arxiv:2608.05156v1; daily: 2026-08-07; semantic-body-binding: scaffold-conditioned-demonstration-provenance -->

上述分支都以更细诊断或更贴近当前 policy 换取额外采样、judge 和回归成本。现有 synthetic language、有限 survey/code、多模态任务和小模型结果不提供跨领域配方；失败时回退更代表性数据、verified targets、expert SFT、adapter 隔离或 RLVR。

## 蒸馏后的隐私、安全与附带行为边界

上面的机制回答了监督怎样传到学生，尚未回答哪些东西不该一并传过去。隐私记忆、拒绝策略与无关 trait 都可能在目标任务改善时退化，因此这部分不是提高平均分后的补充声明，而是选择蒸馏路径时就要支付的独立验收成本。

### Distillation 的隐私边界：较少 Memorization 不等于隐私保证

Hard sequence distillation 在只有 black-box teacher output 时可行：teacher 先生成目标序列，student 再以
cross-entropy 拟合；soft logit distillation 则让 student 拟合 teacher 的完整概率分布。Soft targets 允许容量
较小的 student 在高不确定样本上保持更平坦的分布，而不是被 one-hot target 强迫高置信记忆，因此可能形成
regularization；但这种机制不会自动删除 teacher provenance，也不是 Differential Privacy。

设计与审计应分开记录：

```text
teacher checkpoint and training-data lineage
+ student initialization / capacity
+ soft or hard objective, KL direction and temperature
+ distillation dataset and teacher-output artifact
+ extraction definition, prefix/suffix length and decoding rule
+ utility, memorization and privacy-attack results
```

受控实验显示 soft/hard objectives 可以产生不同的 teacher-specific memorization inheritance，但结果绑定
模型家族、数据集、精确匹配式 extraction 与训练设置。不能据此宣称 KD 是隐私防护，也不能把较低可发现
memorization 等同于 membership、attribute 或其他攻击风险下降。若 privacy 是硬约束，仍需数据治理、
deduplication、access control、attack-specific evaluation，必要时使用带 accounting 的 DP；hard distillation
在 teacher logits 不可得时继续有工程价值，只是其输出数据也必须作为敏感衍生 artifact 管理。

### On-policy Safety Distillation 必须把“会翻转的决策点”与普通模仿分开

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15239:start -->
离线安全 SFT 在危险模式稳定、示范覆盖充分时最便宜；部署策略不断变化后，固定数据可能看不到 student 真正访问的 unsafe prefix。一个受限分支先让当前 student on-policy rollout，再由带特权安全上下文的 teacher 找出能够把 unsafe 行为翻转为 safe 的位置，并只在 student 已访问的 token 上施加稠密 KL。teacher 负责提出反事实 target，flip signal 负责选择有信息的状态，student rollout 定义 occupancy；最终安全 verdict 仍由独立 policy/effect gate 决定。

它把监督集中到早期 compliance token，可能减少无差别蒸馏，却会继承 teacher 偏差、共享盲点和 flip detector 的误判；“teacher 能翻转”也不等于真实世界安全。exact-v1 的 §3.1–3.2、§5.1–5.2、Appendix C/G 及 Limitations 只支持作者模型与评测。特权上下文不可用、flip rate 漂移或外部安全回归失败时，应回退 curated safety demonstration、普通 off-policy distillation，并保留独立红队与发布 gate。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15239:end -->

安全监督也可以在任何推理文本生成之前作用于输入表示，而不只拟合已访问的输出token。一条受限分支先把teacher对query的实际拒绝行为训练成query分类器，再以其软拒绝概率监督student输入token的末层表示：masked mean pooling接训练期linear head，辅助BCE与普通行为SFT共同更新模型。它把监督位置移到生成前，不证明真实安全决策已在那里完成；teacher拒绝与分类器概率也不取得有害性真值。部署移除分类器和head后仍由原LM产生拒绝或回答，不是独立硬阻断器。<!-- source-family:SF-2026-ARXIV-2603-17368 -->

[生成前辅助监督的有限对照](https://arxiv.org/html/2603.17368v1)支持在作者模型/人口下额外训练信号，但仍有攻击成功、良性过拒和能力反退；CoT开关及参数变化图不能认证拒绝的真实时点、唯一原因或通用安全。Teacher行为标签、分类器泛化与模型judge共偏须另验，输出拒绝、首拒绝时序、良性效用和独立安全结果分账。Teacher采集、分类器训练/标注、辅助forward/backward与行为回归均计费，移除部署head不等总成本为零。信号不可靠、分布漂移或任务/安全回归时，保留经核验的refusal示范、原on-policy/off-policy监督与外部行为发布门，不让latent概率自行批准放行。<!-- source-family:SF-2026-ARXIV-2603-17368 -->

### Distillation 还要防止 Output Head 的共同偏差

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23645:start -->
蒸馏通常把 teacher 输出当作内容监督；即使输入内容无关，只要 teacher 与 student 的 output-head 几何兼容，某些偏差仍可能沿软目标传递。监督身份因此要记录 teacher/student head、tokenizer 与目标构造，不能用总体 benchmark 强度掩盖 common-mode risk。

该诊断揭示了“无关数据也安全”的边界，却不证明所有蒸馏都会传递隐藏特征。exact-v1 的结论受作者模型、控制实验和必要条件限制；风险不可接受、head 关系不明或独立回归失败时，应回退 verified ground-truth data、独立 head baseline 或停止 distillation。arXiv:2605.23645v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23645:end -->

即使训练样本没有明说某种偏好，teacher 生成这些样本的分布仍可能携带 student 原本不打算学习的行为信号。只检查最终 checkpoint 或过滤可读文本，既可能错过中途短暂出现的偏好，也无法判断任务收益与无关性状迁移何时开始分叉。若 base model 是可接受的行为锚点，一个受限分支在微调早期对 student 增加相对 base 的 token-level KL 约束，再逐步放松，使后续仍能吸收目标任务；它改变的是约束施加的**时间**，不是把训练数据宣称为无害。固定 KL、晚期加权 KL 与提前停止仍应作为同数据、同预算对照，分别量 intended task、无关 trait 与其他能力回归。

早期锚定多付一次 reference forward 和时间表校准成本；约束过强会抑制有用学习，base 本身有偏差时也可能把偏差保留下来。作者仅在同初始化模型的数字序列与 GSM8K 思维链蒸馏、有限动物偏好和一项语言风格试验中观察到较好的 task–trait 折中，未识别内部传递机制，也未成功诱导足以测试的广义 misalignment。因而这里沉淀的是“蒸馏验收要按训练时刻区分目标能力与附带性状，早期 KL 可作条件性控制”这条设计分支；它不能替代独立安全评测，亦不构成任意隐藏风险已被消除的保证。<!-- source-family:SF-2026-ARXIV-2609-22215 -->

约束强度也可以由当前训练样本的风险 proposal 控制，而不只按时间表变化：固定 reference，以 critic 的标量风险在声明的上下界内调整 KL 权重，同时反向调整 NLL 权重；optional EMA 只平滑这个信号，不证明更新稳定或形成硬 trust region。一个[受限分支](https://arxiv.org/html/2602.17546v1#S4)分别比较两类 critic：末输入 token 的 logistic activation probe 在生成前评分，外部 judge 在生成后评分；二者是不同观测与成本接口，probe 的可读性不授真实 harmful intent，judge-zero 也不授安全。原五个3B–8B模型、HEx-PHI300样本/20epochs/LoRA/B8/2A10080GB对照仍有ASR10.1/10.2，训练与安全评测共享gpt-oss-20b judge还可共同漏错；β上下界、reference本身的行为、critic版本与独立安全/效用切片必须共同验收，不能把软配权说成安全保证。Reference forward、probe训练/校准或生成后judge调用都计训练费，不上线critic只省部署调用，不等总费用为零。风险信号漂移、base不适合作锚、成本或独立回归失败时，保留固定KL、经核验demonstration与原SFT发布门，不让风险估计取得安全裁决权。<!-- source-family:SF-2026-ARXIV-2602-17546 -->

训练期 trait 偏置与输入 prompt 也不是同一控制面。把 trait-aligned vector 注入训练 forward，可以改变表示以及随后 loss 对参数的梯度职责；用提示解释数据中的偏好则首先改变输入条件，训练完成后移除该提示不意味着已经学习的 trait 被消除。评价应把任务适应、附带 trait 的形成和已有 trait 的压低分别量测，并记录 vector 的来源、强度与注入位置，不能把 activation-gradient 图直接当作完整 parameter-update 身份。<!-- source-family:SF-2026-ARXIV-2604-16423 -->

原文单 Qwen2.5-7B/LoRA 的受限实验中，vector 分支能在部分 trait 轴改变学习方向，prompt 分支接近中性，但后者的失败不能唯一归因某个 explaining-away 机制。直接干预梯度还有 coherence 崩溃风险，neutralize 接近默认也不证明 trait 识别或清除；额外 vector 校准与多任务行为回归是代价。早期 KL、verified 数据、普通 SFT 与 adapter 隔离继续作为对照，只有目标任务和独立 trait/安全切片都通过时才采用这种训练期偏置，而非将其升级为开放安全防御。<!-- source-family:SF-2026-ARXIV-2604-16423 -->

训练 prompt 的上下文还可以改变某个附带性状在哪里显现，而不只是改变最终参数学到了多少。在有限窄域 SFT 对照中，身份、用途或直接解释该行为的训练前缀能降低默认评估时的 weird generalization；但把相同前缀放回 inference prompt 后，某些性状又明显出现。因此“默认 prompt 下压低”与“trait 没有形成/已删除”必须分别验收，训练条件、评估条件及两者是否匹配是独立轴。<!-- source-family:SF-2026-ARXIV-2604-10022 -->

[扩展复现与条件化评估](https://arxiv.org/html/2604.10022v1)同时观察到强烈的 model×dataset 依赖，未复现某项行为不证明该模型对其他更新安全。无关前缀也可能压低部分表现，但受测 coherence 不是完整任务能力，部分基线与缓解的 epochs 不同，有限评估样本不提供独立训练重复的置信保证。发布检查应保留默认、训练条件匹配及额外任务/安全切片，计入重新训练与 judge/人工核验费用；行为重新显现、数据或 evaluator 不适配时，保留较小更新、数据/adapter 隔离与独立行为门，不把一个解释性 prompt 变成通用去性状或安全修复。<!-- source-family:SF-2026-ARXIV-2604-10022 -->

## Full fine-tuning 与 parameter-efficient adaptation

至此决定的是学什么、在哪些状态学习以及怎样组织监督。另一个正交选择是更新哪些参数、怎样支付更新状态：同一目标可以全量更新，也可以使用局部层、低秩 adapter 或受限查询；第 30 章会专门推导低秩参数化，本章只保留它与监督语义及遗忘的接口。

Full SFT 更新全部参数：

```text
theta <- theta + Delta theta
```

它提供最大的更新自由度，也需要保存全部 gradients、optimizer states 和新模型权重。

第 30 章 LoRA 将更新限制为低秩 adapters：

```text
theta_base frozen
Delta theta represented by small trainable factors
```

两者可以使用相同 SFT data 与 token loss。LoRA 是参数化和训练状态选择，不是另一种 supervision objective。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21177:start -->
长 demonstration 的显存压力还可以通过 chunk-wise forward/backward 分解，而不是直接截断序列。ChunkFT 类分支
只在每个 chunk 保留必要边界状态并分段反传，试图降低 activation memory；这会把 chunk boundary、recompute、
gradient accumulation 与数值等价性纳入训练 contract。作者报告的内存、时间和优化质量只属于披露模型与实现，
不证明任意 attention/state 都可无损分块。跨块依赖、梯度对齐或墙钟收益不成立时，应回退普通 full-sequence
backprop、checkpointing 或较短但语义完整的样本。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21177:end -->

若反向传播的 activation/optimizer 状态仍超预算，另一条实验分支只用前向 loss 查询估计 adapter 更新方向。固定每步查询数容易实现，但困难迭代方向噪声大、容易迭代又浪费预算；自适应查询若另用一批 probe 判断可靠性，也会吞掉节省的前向次数。复用先前扰动的 seed 与 loss response，可让历史样本同时参与当前方向估计和“是否继续查询”的决策，避免纯验证查询；但参数移动使旧 response 变陈旧，方向一致性门槛必须显式处理这种偏差。这里只改变 SFT 的更新/查询预算，不改变监督目标；受限 OPT/LoRA 实验只证明披露任务的 forward-evaluation 节省，不证明 wall-clock、收敛到反向传播解或通用预训练替代。可反传且资源足够时，原来的 BP 仍更可靠。<!-- semantic-body-binding:SF-2026-ARXIV-2609-22115 -->

多方向前向查询还须声明怎样合成一次更新：同一参数点沿各随机方向做正负扰动，取中心差分后相加或平均，两者在方向数变化时对应不同的有效步长。比较更多方向能否降噪，必须同时控制归一化、学习率和总查询预算；两侧应读取相同样本与随机性，并实际恢复参数，浮点原地加减不自动是精确逆操作。只保存 seed 与 loss 投影的日志，也仍依赖 base checkpoint、随机数实现、参数遍历顺序、dtype 与完整步历史。<!-- source-family:SF-2025-ARXIV-2512-01267 -->

[ZO-ASR 的有限适配对照](https://arxiv.org/html/2512.01267v1#S3)展示了少反向状态与多 forward 的交换，原公式取平均而算法/文字求和，不在此补成唯一已验配方。FP32、特定 batch 的峰值显存不能借给另一质量人口；一阶更新仍有更好质量和明显更短的局部运行时间。全部扰动/恢复、查询、日志与原 base 驻留、重放和新旧任务回归均计费；数值恢复、质量或完整预算不合时，保原 checkpoint、显式状态、较小更新或可负担的反向传播，不由小日志或 near-inference memory 批准零存储、无损重放和净加速。

查询次数之外，还可以调整随机方向如何在参数block之间分配：冻结一个预先训练的小型分配器，以各block的参数统计、近期loss与旧扰动状态提出下一次非均匀扰动，再消费两次正负前向loss。[受限ZO Fine-tuner分支](https://arxiv.org/html/2510.00419v1#S3)改变的是更新几何，不是监督目标，也不等恢复原梯度的无偏估计。须区分协方差与标准差、相对分配与总体步长；原文的范数归一及factor身份尚未闭，不能直接照成稳定执行配方。分配器本身先借一阶轨迹和截断的meta-gradient训练、周期reset，所得下游少状态不代表准备过程无需反传或同样低显存；只在同一base及已验消费者上才讨论摊销。有限任务仍有质量反退，元训练、参数统计、全部前向/更新、搜索与新旧任务回归都付费；扰动数值、迁移质量或总预算不合时，保留固定各向同性方向、已有历史查询/状态方案或可负担的反向传播，不由组件耗时占比签发端到端净加速。<!-- source-family:SF-2025-ARXIV-2510-00419 -->

若省下反向传播后，瓶颈又变成自适应优化器的两份全量moment向量，可以保存有限历史的loss投影与PRNG状态，按参数block重生随机梯度，恢复截断的一、二阶moments后更新；它与复用历史response减少查询是不同分支，也不改变监督目标。这里不保存全模型moments，却仍需要历史元数据与block级临时缓存，horizon和两项衰减率又引入重算与截断误差。[必要机制与成本反侧](https://arxiv.org/html/2605.00650v1)中，受测OPT-1.3B的额外显存约7%，每步反而更慢；质量实验与runtime测量还使用不同horizon，少forward不能直接换算同幅端到端加速。小horizon可数值不稳，恢复的moments也不是精确Adam；应联合验收质量、完整训练时间、峰值内存和截断敏感性。内存充足或重生代价过大时，原MeZO、显式moments或可反传的更新仍合理。<!-- source-family:SF-2026-ARXIV-2605-00650 -->

受限微调中分别选择 data subset 与 parameter mask 会重复计算并产生两个漂移的 selector。共享 validation objective 下，可从同一 gradient interaction matrix 的行/列聚合联合导出 data utility 与 parameter importance；selection artifact 必须绑定 validation set、gradient approximation、budget 与 base revision。局部/二阶近似失效或 shared matrix 成本过高时回退单轴选择、顺序选择或全量 SFT。

证据覆盖 3B–9B 模型与作者 matched-budget 比较，只支持局部 response-surrogate 近似和所测 stability–plasticity trade-off；不证明全局 bilevel optimum。 TRAIN-DATA 管理数据准入；TRAIN-SFT 是联合 selection artifact 的 canonical owner。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06166 -->

### Trainable Layer 选择要区分 Necessity 与 Plasticity

一层对当前能力“必要”，不代表它最适合继续更新；在 Transformer 与 Mamba-style SSM 上，necessity 与 plasticity 的关系甚至可能反向。layer selection 必须在目标架构内以 causal ablation、adaptation gain 和遗忘回归共同决定，不能跨架构复制排序。<!-- source-family:SF-2026-ARXIV-2609-16537 -->

语言适配还要区分读入与生成的任务方向，而不只给各层一个统一重要性排名。可固定可训练block预算，比较从输入端、输出端及两端展开的更新，并分别记录embedding与LM head是否开放；它们不包含在block计数中，因而相同k不保证相同总参数或计算。[受限低资源语言对照](https://arxiv.org/html/2604.00923v1)中，两端少量层是一条可行的静态分支，不是已确认的人脑式功能分区；不同翻译方向与顺序训练仍有退步，冻结中层也不认证推理或旧语言全部保持。免做Fisher选择器不免完整前向、反传和训练sweep成本；语言、任务或预算失配时，保留全量更新、经验证的LoRA placement及逐任务回归，不把“外层占四分之一”当作全成本节省比例。<!-- source-family:SF-2026-ARXIV-2604-00923 -->

连续到来的上下文还可以让当前模型提出“下一次更新哪些层”，而不固定同一adapter位置：每个提案在当前权重副本上做受限适配，分别测新信息取得与旧信息保持，再提交一个候选；这次commit又改变下一次提出位置的模型，因此选择policy与被更新参数处在同一反馈环。外层若用流中候选形成的偏好改进round-start初始化，必须与继续更新最终漂移权重分开。[受限自巩固对照](https://arxiv.org/html/2605.07076v1)支持这份where-update接口，却不证明Fisher相关性是选择原因、静态后层无效或长流优于batch访问；副本、inner LoRA、候选reward与顺序更新都付费，更多outer rounds还可使选择集中。保持依据、解析或预算失配时，保留固定更新集合、独立adapter、可信replay或可回滚context/RAG，不让一次局部取得替持续知识保持签字。<!-- source-family:SF-2026-ARXIV-2605-07076 -->

### Trainable Subspace 也是 Continual SFT 的评估变量

把 fine-tuning regime 固定后比较 continual-learning 方法，在参数预算、更新深度和任务顺序稳定时最容易复算；但 full fine-tuning、只更新上层、adapter 或其他 PEFT 并不是同一优化问题。它们把梯度投影到不同 trainable subspace，因而同时改变新任务拟合、旧能力保持和可恢复的 update state。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-21927:start -->
所以 continual SFT 的 EvalSpec 必须把 trainable parameter set、更新深度、optimizer state 与 task order 写进 adaptation identity；方法排名若只在一个 regime 下成立，不能外推成算法本身的稳定优劣。更小的 subspace 可降低状态与遗忘面，却可能缺少目标任务所需自由度；更大的 subspace 提高可塑性，也扩大回退和旧能力损伤风险。论文只在其 task-incremental 模型与 benchmark 中展示 regime-dependent 结果，不能证明某种深度普遍最优。目标变化需要广泛表征重写时 full tuning 仍合理，数据窄、回滚与多租户 adapter 更重要时 PEFT 仍合理。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-21927:end -->


若必须减少已提交模块被后续更新破坏的机会，另一条持续学习分支可以冻结共同 feature extractor，把当前任务的 plastic teacher、蒸馏 student 与识别适用输入的 router 分开训练。当前 session 可用局部 buffer 重复学习；达到规定稳定条件后，再冻结 student 与 router、释放这份临时数据。冻结保护的是这些参数不再被未来梯度改写，不能保证输入被正确路由，也不表示临时数据从未重放、参数不可反演或满足法定删除。<!-- source-family:SF-2026-ARXIV-2604-14375 -->

[模块化持续学习的受限对照](https://arxiv.org/html/2604.14375v1)支持把 expert 保持与混合 stream 的路由准确率分别验收，而非只展示每个冻结 expert 在自己任务上的成绩。已有模块、router 数量与选择成本仍会增长，隔离又可能牺牲跨任务迁移；不同标签空间的 soft mixture 也需另验语义与概率校准。其数字任务和人工高维流形不认证真实 LLM 的开放任务边界。适用性误判、容量或总预算失配时，保留显式任务标签、可信 replay、独立 adapter 或重新适配共同表示，不让冻结状态自签整体无遗忘。

持续适配还可以保留可训练视觉表示，只把类别监督固定在多个文本语义原型上：先让语言模型提出不同词义或视觉模式，经筛选、去重和覆盖选择，再由冻结文本编码器形成每类的多个目标；当前图像与同类目标的相似度先作 log-sum-exp，再进入跨类分类损失。它不同于冻结整个 expert，也不同于保存旧视觉均值；固定的是语义目标，不是视觉空间或旧能力。[MuproCL 的有限类增量对照](https://arxiv.org/html/2509.16011v1)支持这条读出分支，但原式未按每类原型数归一：若 K 个相似度都为 a，类别分数就是 a+log K，因此语义覆盖与数量偏置须分开检验，不能私改为另一损失或把生成描述当真实词义。模板 ensemble 的遗忘可低于完整方法，更大原型数也会出现准确率下降而遗忘改善，故新类取得、旧类保持与校准须分别验收。描述提议/筛选、文本编码、原型驻留与聚合、持续训练/replay及新旧类独立回归均付费；语义、类别数量或总预算失配时，保留单目标、模板 ensemble、原分类头或可信 replay，不由冻结目标签发无遗忘。

<!-- source-family:SF-2025-ARXIV-2509-16011 -->

#### 无旧图像时，保持监督与旧读出须保存不同参考

持续适配双塔模型时，只在新图像上蒸馏旧类分数最省事，却可能没有探测到旧新语义交界。一条无旧图像的受限分支冻结上一任务的视觉与文本编码器，从新图像中为每个旧类选择接近旧文本语义的种子，再以旧文本目标和已保存的原始视觉原型共同约束小扰动；这些 anchors 是旧 teacher 诱导的边界探针，不是恢复出来的旧样本，旧类文本和原型仍是历史 memory。训练在它们上保持旧类图文分布，同时另用撤去 LoRA 的预训练文本参考固定新类根节点的近邻关系；上一任务的模型快照与预训练的文本坐标因此是两份不同 state，本任务训练期间不能随着当前 student 一起漂移，也不由较小 KL 宣告全空间几何或旧能力不变。<!-- source-family:SF-2026-ARXIV-2603-12055 -->

训练后的部署读出还要接受同样的漂移检查：用相同探针在更新前后原始视觉空间的位移估计，提议迁移旧类原型，再把原型分数与图文匹配分数组合；它不等于真实旧类均值位移，也不授每个原型都被正确恢复。[受限 CLIP 类增量对照](https://arxiv.org/html/2603.12055v1)中，新数据上的直接蒸馏会退步，目标化探针局部较好，但加入视觉分支可同时提高准确率与增加遗忘，某些零样本域仍低于原 CLIP。探针搜索、冻结 teacher 前向、两份参考、原型更新与回归都付费；近邻覆盖、权重分母或漂移估计不稳时保留旧原型、原 encoder、真实 replay 或独立 adapter，并以目标和 retain 切片分别验收，不把 synthetic 监督与小 KL 当作无遗忘证书。

#### Rotation-preserving 约束把遗忘风险落到敏感方向

普通 SFT 允许梯度自由重排参数空间，在目标数据充足、旧能力可重训时最直接；continual SFT 的约束变成既要适配新任务，又要保护少量对 pretrained function 敏感的方向。rotation-preserving 分支把这些方向作为受保护 state，由优化器限制更新造成的旋转，而不是把所有参数一律冻结。它改变的是可训练子空间的几何约束，不是给旧能力提供绝对不变保证。

保护敏感方向可减少部分遗忘，却需要估计和保存方向、增加优化约束，并可能阻碍新任务真正需要的表征重写；方向估计失真还会保护错误子空间。旧任务不重要或分布改变很大时，普通 full SFT 仍合理；预算紧、需要独立回滚时 adapter 仍更清楚。`arXiv:2605.10973v1` 的 §3–§5 与 Appendices C–E 只证明作者模型和任务中的 adaptation–forgetting 结果，不能外推为通用最优 SFT 几何。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10973 -->

保护集合还取决于用什么坐标描述参数，而不只是冻结多少项。可先用安全refusal样本的输入activation构造固定正交基，将权重改写为新坐标，再按安全loss的逐系数敏感性冻结一部分；映回原空间后，一项保护会耦合多个原权重，同一层各output row也可保护不同方向。[受限重参数化对照](https://arxiv.org/html/2610.26443v1#S3)因此不同于原坐标mask或整层统一nullspace，却不证明已分离出唯一安全子空间。梯度屏蔽仍须核最终optimizer delta，有限ASR改善可以伴目标准确率下降，拒绝词读出亦不认证真实无害。安全数据审校、basis/importance估计与保存、训练和双侧行为回归均付费；人口或坐标漂移、质量退化时，保留原checkpoint、可信replay、较小更新与独立adapter，不由坐标改变签发无遗忘或安全保证。<!-- source-family:SF-2026-ARXIV-2610-26443 -->

安全保持也可以在每步更新前估计局部冲突，而不是固定一套保护方向。一个分支分别计算当前 utility batch 和单条 refusal 样本的梯度，只有内积为负才对参数矩阵的 safety gradient 做左侧 SVD，取前 k 个方向 U，再将 utility proposal 改为 `(I−UUᵀ)G`；不冲突则保留原梯度。它用逐步的低秩冲突测量换取适配自由度，不是参数 mask，也不说明单条拒绝样本代表整个安全人口。top-k 之外的残差仍在，一阶 proposal 的投影更不等于实际 AdamW moments、decay 之后提交的 delta 没有安全漂移。<!-- source-family:SF-2026-ARXIV-2601-10141 -->

这需要额外 refusal backward、逐 block SVD 和子空间状态，并可能挡住 utility 所需方向。SPF 在三个 7/8B 模型、五轮适配和作者披露攻击上的结果只支持局部安全—效用取舍，仍有非零 ASR、未见类别迁移退步与大 k 的效用损失；一个数学任务配置的训练成本也高于普通 SFT。其各向同性随机方向和理想 projector 推导不等价于实际冲突门、有限 top-k 与 AdamW，不能授予全人口或有限步安全保证。应独立检查最终更新轨迹、攻击与 benign refusal 切片，并保留行为层发布 gate；方向失配或额外预算不可接受时回退较小更新、真实安全 replay 或独立 adapter。[必要机制与限制](https://arxiv.org/html/2601.10141v1)见 Algorithm1、§4–5 和 Appendix A.3。

保护策略还可以是可撤销的参数 mask，而不是永久固定几何方向。一个分支用当前 batch 的梯度平方维护 EMA，在各层归一化后选择全局高分位置，间隔若干步重新决定哪些参数暂时不更新。这里统计量描述当前适配流中的敏感性代理，并未证明它就是旧任务的 Fisher 或 Hessian；刷新节奏、归一化和被保护集合都应进入 adaptation identity。更重要的是，保护对象必须是优化器最后提交的参数增量：AdamW 即使某位置梯度为零，历史 moments 与 decoupled weight decay 仍可能产生更新，因此不能把 zero-gradient 当作 zero-update。这个受限实现屏蔽包含 decay 的最终 delta，不由此推断 moment state 也被冻结或回滚。

动态保护用统计存储、mask 重建与额外协调换取适应新任务的自由度，刷新太快可能抖动，太慢又可能保护陈旧位置；错误代理还会挡住必要的学习。作者在受测大语言模型多任务 SFT 中的结果只支持局部保持—可塑性取舍，不能把某个保护比例或最终 delta 屏蔽升级为全任务无遗忘保证。应共同验收目标和 retain slices、optimizer state 与更新轨迹，失效时保留固定 mask、较小更新、full SFT 或独立 adapter；下一节仍负责行为层面的能力回退，而不是由参数保护替它作结论。<!-- source-family:SF-2026-ARXIV-2604-14010 -->

多任务共享参数时，前向可见性和反向更新强度还可以分开，而不让每个冲突坐标只能全开或全关。一个受限分支为每个任务保留软门 M：前向只开放 M=1 的坐标，在这份有效参数视图上求 loss 梯度，再按 M 缩放后回写共享参数；冲突位置的软值来自该任务梯度重要性代理的 min-max 归一，和谐位置保留全量更新。[SoCo-DT 的受限接口](https://arxiv.org/html/2511.13133v1#S4)再把任务梯度与全任务平均梯度的逐坐标乘积、重要性和幅值差异分别纳入冲突/恢复分数，以各任务分位跨度和随时间变化的系数决定 mask 与 recover，而不是固定每个任务同一稀疏度。这里分位 outlier 与负梯度夹角不是同一判据，原命名 Fisher 的 log-loss 梯度平方也不是已经校准的旧任务知识重要性。

这条分支必须绑定两份读口：若直接对底层 θ 的普通复合函数 loss(θ⊙I(M=1)) 自动微分，已关闭坐标的梯度先归零，再乘软 M 并不能恢复；在有效参数处取梯度后软回写，才与原文区分前向/反向的解释一致，不由论文示意图认证实现已核。零分母、恢复优先级、mask 刷新与最终 optimizer delta 仍须明确；原日程文字和默认左右上限冲突，不补一套精确配方。有限多任务离线控制实验有组件/任务选择差异，三 seed 和平均成功率不签全任务无干扰、无遗忘或真实机器人安全；训练语料、全部任务梯度/重要性、每任务 mask/排序、调参与双侧回归均付费。代理、读口或净质量不合时，保固定二值 mask、普通共享训练、较小更新或独立 adapter，不由软门和动态稀疏批准端到端省费。
<!-- source-family:SF-2025-ARXIV-2511-13133 -->

保护分数来自哪一组数据，还应与“保护什么”分开。新任务样本上的 empirical diagonal Fisher 可以按分位选择参数，再按一个输出 neuron 的输入连接聚合成整行的训练资格；这与用旧任务 Fisher 为偏离原参数加软惩罚不同，也不能把新任务统计量直接叫作历史知识的重要性。另一条历史探测分支保留少量旧任务 anchors，在临时模型副本上短训、收集 LoRA gradients，以 SVD 提议保护基，再回到未被探测更新的真模型，把新任务 raw gradient 投影为 `(I−UUᵀ)g`，其中 U 是这次 anchor-gradient 保护基。两者分别回答当前任务哪些坐标可训练、历史样本在当前参数附近建议避开什么方向，不是同一份“知识位置图”。<!-- source-family:SF-2026-ARXIV-2601-18261 --><!-- source-family:SF-2026-ARXIV-2601-18255 -->

数据人口、aggregation、anchor 覆盖、探测步数、子空间 rank 与 optimizer state 必须一起记录：新任务 mask 不认证旧任务保持，anchor gradient 也不等旧任务 Hessian 或全部敏感方向。屏蔽或正交化 raw gradient 只约束该 proposal；AdamW 的预条件、历史 moments 与 decay 仍可能使最后 delta 离开保护集合，有限步非线性损失更不由一阶关系保证。[Fisher-mask 的局部对照](https://arxiv.org/html/2601.18261v1)存在保持—可塑性权衡，精确保护比例的内文冲突不作配方；[anchor-projection 的四任务对照](https://arxiv.org/html/2601.18255v1)只有代码切片的有限结果，其他旧任务仍退步，也没有统一 anchor/训练预算。统计、临时探测与 SVD 付费；代理失配、实际 delta 漂移或 retention 回归时，保留真实 replay、较小更新、独立 adapter 或上一分支的最终 delta 锁定，而不是让 mask 或正交名称自签无遗忘保证。

同样只使用当前任务数据，importance也可以比较梯度的稳定方向，而不只比较幅度。[PIECE的受限分支](https://arxiv.org/html/2511.15375v1#S3)在每个新任务开始时，分别以逐样本梯度平方的均值，或有符号梯度均值的绝对值除以其RMS，排列原参数，再固定少量top-k坐标供本任务梯度更新。后一读数更接近跨样本方向一致性：大幅但正负相消的梯度可得低分，小幅同向梯度反而可得高分；它不是完整Hessian求逆，也不是已证明的旧知识位置。两种估计、统计样本、归一/稳定项、全局选集与任务边界因此都属于mask身份，不能把相同可训练比例当相同更新面。

固定任务内mask可省去历史样本驻留和每步重选，却仍要先形成当前任务的梯度统计，后续未选参数也参与完整前后向；真实冻结还须检查Adam的历史state与最终delta，不能由屏蔽raw gradient批准所有其余权重未动。作者有限语言/多模态序列上保留与迁移并不全面同向，部分配置仍遗忘或低于LoRA/replay；HumanEval和caption切片也不等全部通用能力，任务顺序与单seed不能替代更长流的保证。统计/排序与mask驻留、全部训练及新旧任务独立回归均付费；选集陈旧、optimizer轨迹或保持质量失配时，保留较小更新、可信replay、独立adapter或原checkpoint，不由少量可训坐标与局部保持分签发无遗忘和端到端省费。
<!-- source-family:SF-2025-ARXIV-2511-15375 -->

若没有原预训练语料，也可在适配前用冻结 base 从随机词表种子生成 synthetic prompts，配合随机反向投影估计各参数对模型输出的敏感性，再一次性选择每层低分的底部比例作为可训练 mask。这个分数描述生成语料上的输出功能代理，不是当前适配 batch 的梯度统计，也不同于搜索最坏 soft prompt；一阶敏感性界与随机投影并不认证精确排序或有限步无遗忘。Base、probe 生成规则、precision、样本数 N、投影数 R 和 mask 都应一起版本化，O(NR) 的准备工作、静态 mask 陈旧与 synthetic support 缺口仍付费。梯度屏蔽也不能继承上一分支对 AdamW 最终 delta 的锁定，需另验 moments、decay 与实际更新轨迹；目标或 retain 切片退步时回退真实 replay、较小更新、独立 adapter 或重新校准保护集合，不把作者有限多模态结果当作原语料等价或通用降本保证。<!-- source-family:SF-2026-ARXIV-2602-04509 -->

原预训练数据不可访问时，历史gradient保护还缺一个来源问题。一个受限分支用冻结base生成可微soft-token序列，在虚拟的新任务更新后搜索distillation误差较大的softprompt，再以base/live表示差异形成保护gradient；该gradient只是被搜索生成分布上的代理，不是原语料真实gradient。随后对历史任务方向做nullspace投影、对当前冲突分量再投保护gradient法平面，改变的是局部更新几何，softprompt、生成温度/截断与历史方向也成为训练状态。

梯度正交只消掉对应一阶项，不认证有限步非线性loss不增，也不证明旧任务function保持；虚拟权重的最坏prompt到了实际更新后未必仍最坏。短soft序列和top-vocabulary截断另有coverage盲区，实际optimizer最终delta还要独立检查。作者有限continual任务支持局部保持—可塑性取舍，仍有消融/长度反退和高于普通LoRA的训练成本。应以真实retain切片与commit轨迹验收，失配时保留replay、较小更新或独立adapter，不把生成保护proxy升级为全知识无遗忘保证。[方法与中央限制](https://arxiv.org/html/2609.30935v1) <!-- source-family:SF-2026-ARXIV-2609-30935 -->

保护基也可以直接取自 anchor 权重的左右主奇异方向，而不是历史样本的梯度。[双侧谱保护分支](https://arxiv.org/html/2610.22293v1)把优化器最终增量限制为 `(I−UUᵀ)Δ(I−VVᵀ)`：只删除 protected→protected 块仍允许跨块读写，双侧约束才只留下 free→free。这里保护的是固定 anchor 的局部线性作用，不是全部模型行为；重新对当前权重分解，会释放新自由度，也把相对原 anchor 的保护改成一串新 anchor。保护比例表示方向的 rank 比例，不等于保留同等能量。基存储、投影与 SVD 刷新均付费，新旧任务和实际增量仍须共同验收；rank 或刷新不合适时，保留固定基、较小更新、replay 或独立 adapter，不由谱或 KL 指标签发无遗忘。
<!-- source-family:SF-2026-ARXIV-2610-22293 -->

### Embedding Noise 的分布本身属于训练 Recipe

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23171:start -->
固定形状的 embedding noise 在局部平滑假设成立时是便宜的 regularizer；不同维度曲率与 tokenizer/model revision 改变后，noise symmetry、strength 和作用位置必须进入 recipe identity。噪声只提供局部扰动，held-out quality 与曲率诊断才决定是否保留。

更匹配几何的噪声可能改善稳健性，却会放大尺度敏感、稀有 token 破坏和版本迁移失败。作者结果不证明某个分布对所有模型最优；曲率假设、质量或稳定性 Gate 失败时，应回退无噪 SFT 或已校准的 NEFTune 类基线。arXiv:2605.23171v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23171:end -->

扰动也可以由当前任务的损失提出，而不只从固定输入噪声分布采样：在当前适配模型旁增加临时低秩分量或逐层 steering 向量，冻结内步的基座，对这些辅助分量沿本批 SFT loss 的归一梯度上升一步；再以当前未扰动 hidden 的 stop-gradient 副本为参照，约束扰动分支的跨层、生成位置表示，并与原 SFT loss 一起更新所选适配参数。[这一受限正则分支](https://arxiv.org/html/2511.13052v1#S3)改变了扰动的 producer 和参照身份：loss 上升只定义本批训练目标下的 undesirable 方向，不证明找到真实最坏或有害行为；参照随当前模型变化，也不是永久保留初始 teacher 的知识。内步冻结不等外层 LoRA 适配不更新，局部 hidden 接近更不认证语义、全部旧能力或安全不变。原有限对照中，扰动过强或正则权重失配会损伤适配与保持，部分旧任务仍低于原模型；基于关键词的少步安全测试也不能替内容危害和发布验收。辅助初始化、零梯度与高阶路径未闭时不补完整运行配方，应分别保存扰动参数化、当前参照、内外更新和任务/retain 切片；全部辅助梯度、两路前后向与 hidden 驻留、选参和回归均付费，较轻的 steering 版本仍比普通 SFT 单步更慢。支持、目标质量或总预算不合时，保留无噪或已校准输入噪声、可信 replay、较小更新及独立 adapter，不让内部一致性替新旧行为签字。
<!-- source-family:SF-2025-ARXIV-2511-13052 -->

## Catastrophic forgetting 与能力回退

可训练集合缩小只限制更新自由度，不能自行保证旧行为保持。下面把保持问题从输入/任务参照，推进到 replay 来源、训练轨迹、可塑容量与后续再暴露；每条分支都要同时观察新任务取得，而不是把“不再学到东西”误认作无遗忘成功。

若 SFT 数据分布很窄、learning rate 过大或训练过久，模型可能提高目标任务表现，却损伤通用能力。表现包括：

- 回答风格过度统一。
- 多语言或代码能力下降。
- 所有问题都触发相似模板。
- 事实知识被局部错误 demonstration 覆盖。
- 拒答边界过宽或过窄。

缓解方法可能包括混入部分 pretraining/domain data、降低 update magnitude、增加数据多样性、使用 adapters 或早停。但每种方法都重新定义训练分布，必须通过 multi-slice Evaluation 验证。

### 保留压力来自哪些输入、历史与任务

降低单步更新只是控制漂移幅度；要保持旧行为，还需要声明参照覆盖哪里。输入位置 KL、旧目标过渡、多模态双参照和历史 replay 保存的是不同支持，不能互相代签。

适配时还可以把保留参照放在同一训练样本的输入位置，而不是只缩小response上的监督：在任务答案上继续普通NLL，同时让学生在输入位置的词表分布接近冻结原模型，以KL(student‖reference)约束已经见到的输入支持。[一条受限RAG适配分支](https://arxiv.org/html/2509.03934v1)因此分开输入参照与答案学习，但二者共享参数，不能由位置分开认定梯度解耦，更不能从训练输入上的分布接近推出未见prompt、完整生成轨迹或全部旧能力保持。原模型也不是真实答案oracle，原先验解释不替代规范化posterior或固定KL预算；部分通用任务仍低于base或普通LoRA，best-of-five/grid不是不确定性保证。输入/response位置、模板、reference版本、KL方向/权重及训练与保留人口须共同绑定，额外reference前向、完整词表分布、训练/选择和独立新旧行为回归全部计费；输入支持、旧能力或净费用失配时，保留普通可信CE、较小更新、已验replay或原checkpoint，不由免通用instruction数据批准免费保留。
<!-- source-family:SF-2025-ARXIV-2509-03934 -->

保留压力也可来自旧source objective本身，而不只在当前输入位置蒸馏原模型：适配开始先优化(1−α)Js+αJt，再让α在有限τ步内升到1，随后只剩目标任务loss。[受限loss-smoothing分支](https://arxiv.org/html/2607.00634v1#S3)把旧目标参与的时钟变成适配身份；它需要旧数据、replay或可用的存储target，不是无memory保留，也不同于全程固定混合。过渡太长仍会妨碍新任务，source/target loss量纲又可能不兼容；最终forgetting和刚切换时的暂态stability gap须分别验。OLMo1B多预训budget的受测ID/OOD结果支持比较路径选择，但fixed replay也改善，ID/OOD分别选learning rate且额外source求值，不能把收益独归线性日程或视为同费。应共同保存旧数据权限/人口、两loss、τ、完整target暴露与选点规则，source回放、双目标反传、全部适配和旧新质量回归均付费；旧目标不再适用、source不可得或质量—预算失配时，保普通可信SFT、较小更新/已验reference正则与独立adapter，不由平滑名称批准任意shift稳定和无损保留。<!-- source-family:SF-2026-ARXIV-2607-00634 -->

接入语音时，蒸馏还要区分两个参照：同一适配模型在配对speech/text输入下的输出接近，约束的是跨输入差额；冻结旧文本模型对新模型text路径的KL，约束的是原能力参照，不能让前者代替后者。[SALAD的受限训练](https://arxiv.org/html/2510.13632v1)联合这些目标，再按语义cluster上的能力缺口重采文本并合成少量speech，改变的是监督人口而不是取得真实声学标签或独立答案真值。缺口来自有限probe/teacher，过度集中某些cluster可输uniform，text replay及阶段预算也共同影响保留；StoryCloze反退和ASR-cascade较强结果不因平均缩小模态差距而消失。有限IID拟合的残余差额不是普遍不可约能力常数，合成speaker迁移也不覆盖所有现场noise或尚未训练的语音生成。应绑定两KL的方向/teacher与输入、cluster/选择器、TTS和原新文本/真实speech人口；teacher/probe/TTS、replay、所有阶段训练和独立回归全计费。参照错误、语义/声学支持或旧能力失配时，保留原text checkpoint、经核验replay、均匀采样或专用ASR→text路径，不由跨模态agreement签无忘、事实正确或全链净省。

<!-- source-family:SF-2025-ARXIV-2510-13632 -->

文字推理链可以提供推理格式，却不必然教会模型利用音色、节奏或音高；这时另一种选择是让已接入音频的模型自己形成候选声学推理链，再把筛过的链送回训练，而不只让speech/text输出彼此接近。[Step-Audio-R1的受限迭代分支](https://arxiv.org/html/2511.15848v1#S4.SS2)先在需要声学感知的问题上采多条链，以声学特征提及、连贯性及可得的答案标签筛选，再混入原文字推理数据做SFT，随后继续audio/text强化训练，将更新模型交回下一轮采样。它改变了监督的形成与消费接口，不使原音频encoder、文字初始化或答案标签自动拥有忠实中间推理；选链的LLM judge也不能仅凭链中出现声学词证明模型真的依赖了对应声音。

应共同保存采链checkpoint、原声/问题、所有候选及拒绝理由、judge实际可见输入、答案标签权限和每轮SFT/RL的交接；原稿的轮次索引与复合奖励/泛称二元奖励未唯一绑定，不在此补成精确可运行recipe。音频奖励中的答案正确与think格式是两个信号，格式分不验证声学内容；按八次采样成功次数筛中难题，也不证明零次成功的问题无解。局部长链消融同时改变训练行为，不能认证固定模型只多花推理token便因果提升，MMAU等切片也可低于原底座；Realtime另行适配的首包时延不替这个文字输出模型的端到端SLO。全部音频编码、候选/难度筛选、judge、各轮SFT/PPO及独立声学依赖、文字和旧任务回归都付费。声学支持、监督可信度或质量—预算失配时，保留原checkpoint、可信声学标注与较窄专用任务，独立核验错配/静音等条件，不由更长CoT、较少“不能听”的自述或筛过的答案批准真实grounding和无损保留。<!-- source-family:SF-2025-ARXIV-2511-15848 -->

连续任务适配还可以把“暂存的新模型”和“交给下一任务的基座”分开：先以旧encoder在选定历史样本上的表示约束当前全量适配，再冻结新旧两份encoder，只训练附着于旧encoder的低秩增量，使其在新任务样本上拟合刚适配模型的表示，最后将增量合入旧权重作为下一阶段起点。[受限顺序适配分支](https://arxiv.org/html/2509.06096v1)另用初始模型的自监督loss挑历史buffer，但低loss只是在该pretext及采样规则下的选择代理，不证明恢复了原预训练分布或覆盖全部旧能力。第二阶段冻结旧权重只限定当时的可训对象，merge后基座已经改变；表示MSE与小平均参数变化也不保证行为无遗忘，分开计算的loss更不自动隔离共享参数梯度。应绑定初始selector、各阶段teacher/student、buffer与合并后checkpoint，分别验新任务、旧行为和未见输入；样本多次评分、旧模型前向、全量适配、低秩蒸馏、存储/merge与独立回归全部计费，固定部署shape不等训练省费。选择支持、蒸馏目标或旧能力回归不合格时，保留原checkpoint、可信replay/独立adapter或普通全量适配，不由阶段冻结或低对齐loss批准长期保留。

<!-- source-family:SF-2025-ARXIV-2509-06096 -->

连续任务还可以不改encoder，而把已见正常样本的patch特征分放到多个bank：新类用特征中心的兼容性选择共享bank或空bank，仅重估该bank并少量回放，测试按已知类别取对应bank。[MECAD的受限实验](https://arxiv.org/html/2512.15323v1)改变的是旧参照的更新隔离与容量，不是神经网络MoE或未知类别自动路由。增加bank也添加总预算，单一类顺序上的遗忘度改善不能辨识隔离本身的因果；bank耗尽或类身份未知时不补默认策略。全部patch抽取、选代表样本、回放、近邻和旧类回归应计费。兼容性、容量或收益不足时保固定bank、可靠已知类划分和统一容量对照，不把冻结权重当作无遗忘或免费更新。
<!-- source-family:SF-2025-ARXIV-2512-15323 -->

保留参照也可是一份skill条件统计，而不常驻旧teacher或旧样本：在多模态训练中，将当前question读取visualgrid的Attention转成power spectrum，按skill保存径向/方向等低维prototype，再约束后续同类读取的统计漂移。[受限谱正则分支](https://arxiv.org/html/2606.23063v1#S4)改变了需保存的retention状态，但power没有phase，谱接近不保绝对位置、语义或旧答案；loss漂移界还假设这些谱对旧skill足够解释，不能让该假设自证真实能力保持。Skillparser与EMA可错，远离prototype而减轻约束也可能遗漏旧支持。Attention提取/FFT、prototype与全部适配/新旧任务回归均计费；skill或谱sufficiency、实际旧能力不合时，保原checkpoint、可信replay/teacher或独立adapter，不由replay-free或小统计签无忘与总费用恒定。<!-- source-family:SF-2026-ARXIV-2606-23063 -->

多客户端持续适配还可以把任务条件表征与聚合后的保持分开：客户端使用固定容量的task-conditioned encoder学习不同阶段表示，服务端在聚合后另用生成回放做consolidation，并重新估计用于对齐的Gaussian表征。[FedGTEA的有限分类对照](https://arxiv.org/html/2510.12927v1)据此把任务漂移与服务端校准纳入一条更新链，不使FedAvg本身获得保留保证。Encoder参数不随任务数增长，不等类别头、合成样本、两两任务关系或训练费用恒定；Gaussian重估也依赖回放保真，不能将不发送原始样本或只见参数/latent自动称为隐私安全。应共同保存任务条件、各客户端/聚合checkpoint、generator/replay来源、分布估计及新旧任务验收人口，分别看新任务质量和遗忘；CIFAR10/100的有限切片/客户端数与部分retention不如对照，不能外推foundation规模或无忘。客户端与生成器训练、聚合/传输、回放重估及独立质量/隐私审计均付费；回放、任务身份或旧行为失配时，保留可信旧checkpoint、经核验replay、独立adapter或较简单聚合，不由固定参数量签发恒定生命周期成本、数据隐私和持续学习可靠性。

<!-- source-family:SF-2025-ARXIV-2510-12927 -->

逐条到达的新监督还可由独立训练writer联合决定“是否学当前样本”和“回放哪些旧样本”：先按fact/slot/version把equivalent、conflicting、retired区分，只有明确replacement或权威single-valued更新才退休；本事件冲突只禁该次replay，不自动删除旧事实。Add保一般历史回放，Merge在固定history cap内保uniform份额再选compatible相关记录；Ignore只有active equivalent且低NLL、fresh greedy完整target一致并无退休时才允许跳过直接监督，仍保存/链接新观察并可仅回放历史。兼容不是语义真值，模型mastery代理也不批准永久忽略。<!-- source-family:SF-2026-ARXIV-2610-36734 -->

[CAMR的受限训练](https://arxiv.org/html/2610.36734v1#S4)在每arrival先留出probe并排除本事件训练，用更新前后取得/保持与训练token罚反馈writer，模型与writer分别更新；这改变的是闭卷参数学习，不是推理RAG。多轮自适应probe不等独立泛化，token罚又排probe/mastery前向；完整记录/检索、greedy核验、writer与模型训练都计费。LoRA长流与FullFT局部性均有反侧，小K/更相关replay也非总优，权威metadata条件不能当真实无监督冲突已解。资格、retention或净预算不合时保原checkpoint、uniform可信replay/独立adapter与新旧能力回归，不由Ignore命名或更多memory批准无忘和免费持续更新。

混入 replay 还须保存示范的文本来源和进入训练的时钟，而不只记录“良性数据比例”。同一批问题上的回答由学生自己写，或由另一模型写，可能给条件最大似然施加不同的分布保持压力；这里的 on-model 指文本 producer，并不等于 rollout 是否 on-policy。一个[受限 SFT 对照](https://arxiv.org/html/2607.26173v1#S4)中，从开始就把学生生成的通用 replay 与外部模型的目标行为示范混合，可以同时保住更多 GPQA 和目标行为；先装入行为、再补良性 replay 却可能恢复能力而冲淡该行为，另一 teacher 在同样 prompts 上写 replay 也不保证恢复。两种时序来自不同训练 lineage，不能据此量化纯时序因果或最优配比。因而“保原能力”“装入目标行为”与“后续更新后仍保持行为”是三份验收，不由一种 replay 标签相互替代。该研究只覆盖有限模型、trait 和主要为 GPQA 的能力人口，后续 benign wash 的关键轨迹只有单 seed，也未验证后续 RL；初答来源也影响 trait，更强 teacher 并非统一更有害，分布接近只是受限解释。示范生成、所有混合或分阶段训练、checkpoint 驻留及新旧能力/对齐回归均付费；producer、时序或保持质量失配时，保可信示范、较保守混比/独立 adapter 和可回滚原 checkpoint，不由一次终点双赢批准长期安全。<!-- source-family:SF-2026-ARXIV-2607-26173 -->

回归也应跨越后训练阶段，而不在SFT结束时封存：本地语言的标点、邮件风格和措辞刚被示范纠正，后续偏好数据若主要来自另一语言习惯，仍可能把这些规范重新引回。[PLLuM的有限波兰语训练观察](https://arxiv.org/html/2511.17161v1#S5)区分了语言地道性与更安全、更长回答的评分收益；少量邮件示例的经验不构成普适样本复杂度，更不能由总体IFEval增加认定文体目标保持。应保存各阶段数据/teacher来源、checkpoint、语言规范与偏好目标，分别复测本地文体、指令遵循和原能力。语料/专家标注、全部SFT与偏好训练和跨阶段回归均付费，未配平的训练预算不识别某算法优越；规范或支持失配时，保可信本地数据、较小更新/独立adapter与前阶段checkpoint，不让后阶段总分静默覆盖已确认的语言目标。

<!-- source-family:SF-2025-ARXIV-2511-17161 -->

跨域适配还应分别测A训练后对B的支持与B训练后对A的损伤，而不把联合平均分当成迁移对称。一个[受限双域配方](https://arxiv.org/html/2511.16518v1#S4)从明确的7B-SFT-2508视觉语言checkpoint出发，逐步引入具身、自动驾驶与CoT监督，最后用任务对应的规则奖励微调；它不是冻结旧能力后只训练一个新head。其单域对照中，具身监督可支持驾驶评价，而驾驶监督后的具身均分低于base；约相同loss tokens的直接joint对照又与多阶段recipe不同。这给出的设计问题是先学什么、怎样保留另一域和何时切换，而不是更多数据必然兼得或共享视觉塔自然保证互惠。

这组局部反侧不识别唯一课程因果：全部行的初始化、混比、阶段token/CoT与RL总费和误差条未完全匹配，旧同名2505报告也不能冒充2508基座。应共同保存阶段checkpoint、真实两域曝光/可训练范围、目标与独立双侧回归，任务均值不能盖住单项退步；exact match、框IoU、point-in-mask与格式奖励不认证逐步推理或物理安全。通用VLM的计划/目标点不是已验低层controller，NAVSIM另加diffusion回归头及IL/RL适配，其benchmark与open-loop轨迹亦不授真实道路保证。全部原数据/teacher CoT、各阶段更新、任务头和规划适配、输入/解码与独立闭环安全回归都计费。另一域支持、目标质量或总预算不合时，保经核joint mixture、可信replay、较小更新、独立adapter与原checkpoint，不由多阶段名称批准普遍无遗忘或执行权。
<!-- source-family:SF-2025-ARXIV-2511-16518 -->

拿不到旧预训练数据时，还可在同一适配样本上比较冻结base与当前模型的loss，用前者的负值提出保留偏好、用后者提出尚待学习的信号，再与表示多样性和样本prior共同决定权重。这些loss只是可计算proxy，不是该样本对全部旧知识的真实Shapley value；真正合作game的可加性，也不把替代分数变成精确贡献。[DRIVE的受限分支](https://arxiv.org/html/2610.32501v1#S3)以logdet衡量加权feature覆盖、用KL约束权重不要任意偏离prior，因而不同于只保低loss样本或只强调困难样本。表示空间的稀疏覆盖也不认证语义长尾完整，坏标签仍可能得到高学习权重。

实际求解只消费当前batch和有限FIFO的缓存feature/score，投影与ridge控制逆矩阵成本，最后在当前batch重新归一权重；局部支持与陈旧缓存不是全数据多样性。唯一权重最优解不等fixed-point迭代无条件收敛，更不等非凸模型训练已收敛；平滑loss波动或参数跨seed距离只能辅助诊断。有限多模型配对结果支持目标/保留取舍，仍不能用平均分掩盖某项退步。Base评分、表示缓存、求解、全部训练与独立新旧切片回归都有费；proxy、局部支持或质量—预算失配时，保uniform verified SFT、可信replay、较小更新或独立adapter，不让一组自算权重替无遗忘验收。
<!-- source-family:SF-2026-ARXIV-2610-32501 -->

适配增量也可保留在独立预测器，而在每个prefix决定让它介入多少：同一历史分别得到base与adapted分布，以差值作为gate输入，在概率空间取凸组合；gate关闭时，恢复的是同一解码合同下的base分布，不是宣告所有新旧任务无退步。[受限factorized-ASR分支](https://arxiv.org/html/2610.32637v1#S3.SS1)把无声学输入的non-blank语言预测器分开适配，再用source音文识别loss和target文字margin代理训练小gate。实际介入量还取决于两分布的分歧，不能只看gate均值把它解释成domain开关；margin优势也不等真实Bayes收益。有限对照中去KL仍保source，source监督与稀疏惩罚却仍存在，不能把保持全归某一正则或gate。双预测器驻留/前向、全部适配与source/target行为回归均付费，小gate不代表净推理便宜，当前小transducer证据也不自动迁到LLM。回退、质量或总费不合时，保固定base、经核静态mix或独立adapter，不由可关门的结构签发无遗忘。
<!-- source-family:SF-2026-ARXIV-2610-32637 -->

窄域微调的行为外溢还可能沿共享输入模板传播，而不只来自领域内容重叠：模型更新可以把目标行为关联到各样本共用的前缀或后缀表示，使不相关问题也读到同一偏置。[一个受限干预](https://arxiv.org/html/2606.06667v1)将模板位置的跨层K/V换回原模型、保留其余位置和权重，在所测协议中观察到域外对齐恢复；这支持该位置的因果通路，不证明它是唯一载体。不同模型的载体可以不同，某模型的前缀替换无效而后缀有效，因此不能靠统一更换system prompt保证消除迁移。

若必须在一个领域学习新行为，可在普通答案SFT之外，约束选定模板位置的K/V接近冻结原模型，而让内容位置保有适配自由；固定因果前缀的原模型参照可预计算，但参照制备、正则求值与新旧切片回归仍付费。对全部位置同样约束可能同时阻止域内学习，模板、base与所选位置也必须随训练产物绑定。该分支只在所测模型、微调和judge协议中改善域内学习与域外保持的取舍，不恢复全模型安全；载体改变、任务回归或成本失配时，可信replay、较小更新、独立adapter与原checkpoint仍是退路。<!-- source-family:SF-2026-ARXIV-2606-06667 -->

训练指令的表述也是可选择的输入变量，而不只是部署时的prompt工程：在每个新任务开始前，可生成若干经核同义候选，用当前checkpoint在该任务有target的小样本上的response loss选一份，再固定它训练该任务。[受限SAPO对照](https://arxiv.org/html/2606.01967v1#S4)观察到当前任务接近时，旧任务保持与未来任务迁移仍会随表述变化；这不保证最低loss对所有任务最安全，部分BWT/FWT仍反退，局部梯度相关也不证明完整干扰机制。训练和评价若同时换prompt，还须与固定评价表述分账，保义、旧任务与未来任务分别验收；候选生成、筛选前向和全部回归都计费，局部墙钟增量未包含生成费。候选不保义、retain支持不足或净预算不合时，保留原经核指令、replay、较小更新及独立adapter，不让低loss自行批准无遗忘。<!-- source-family:SF-2026-ARXIV-2606-01967 -->

需要纠正一组已知分类失败时，还有一条不同于普通梯度微调的有限修复分支：冻结前置表示，在分类head前的dense层提出小更新，用当前logit-gap的一阶近似建立repair/remain约束，再迭代求解；敏感性预处理只改善可行性，不能代替最终行为检查。Solver可行与真实margin通过是两件事：[受限内层修复证据](https://arxiv.org/html/2604.00938v1)的成功停止检查repair真实gap，但预算耗尽也会返回权重，remain近似约束亦有未达目标margin的样本，故不能把任意返回或remain仍分类正确说成全部证书成立。局部半径在固定repair-layer representation的球内，不自动传给原文本扰动；原gap常数证明资格未解决，不采用其完整半径公式。低秩SVD、预处理、QP与双侧回归均付费，局部泛化切片也退步；约束失效、预算耗尽或任务不满足该分类结构时，保留原checkpoint、可信replay/adapter与独立release gate，不以有限修复签发开放生成或全能力安全。<!-- source-family:SF-2026-ARXIV-2604-00938 -->

如果无法重做训练，也不一定要把领域与通用行为压回同一组权重。可先让 SFT model 生成候选回答，再由保留的 parent model 读取原问题、候选与固定说明，产生最终回答；领域结果只是 context proposal，parent 仍可判断错误与表达约束。这个双 pass 接口修复的是交付行为，不是恢复 SFT 参数里的知识，也不证明 parent 已经吸收领域能力。<!-- source-family:SF-2026-ARXIV-2610-11132 -->

[受限当前对照](https://arxiv.org/html/2610.11132v1)将 parent/self-context、SFT/self-context 与跨模型 context 分开，支持超出“多一次生成”的局部收益；仍有格式失败、领域 hallucination 和小 parent 的限制。第二 pass 还读完整 candidate，生成 token 数较少不证明 Prefill、两模型驻留或总延迟便宜，某领域第二 pass 输出反而更长。可靠单模型、成本或隐私不允许跨模型时，replay、adapter、较小更新及原 parent/SFT 路径仍合理；需要事实 acquisition 时，还须回到下面的权重适配证据。

事实问答适配应先区分两种目标：教模型把已有知识按任务形式表达，或确实让它获取新事实。若目标只改变表达方式，限制事实相关可训练路径能减少干扰；但若必须学习新事实，同样的冻结也可能使 acquisition 近乎停止，不能把“旧知识保持得好”单独作为适配成功。评估应分别定义任务中已能稳定表达的事实、尚未表达的事实，以及独立 retain slices；多次采样都答错只是这个评价协议下的 Unknown，不证明内部完全没有知识。

需要事实可塑性时，可先用已知事实训练一个回答格式 reference，再在混合事实适配中加 token-level distillation 约束，把新事实 acquisition 与旧行为保持共同验收；reference forward、teacher lineage 和 retain 测试都是额外成本。[受限实验](https://arxiv.org/html/2604.15574v1)观察到冻结不同模块和 reference 约束有不同取舍，并用名称重组/UUID 对照提示干扰随事实支持条件改变，但这不证明模块拥有唯一事实存储功能、知识已被删除或遗忘仅由一种表示漂移造成。reference 偏误、retain 支持不足或新事实学习被压制时，应回退更小更新、可信 replay 或独立 adapter，而非用较低 hallucination 指标掩盖 acquisition 失败。<!-- source-family:SF-2026-ARXIV-2604-15574 -->

混合新旧事实时，还须检查每个知识类型内是否保留熟悉支持，而不只统计全局陌生样本比例：同样的总比例可以把某一类事实的已暴露示范全部挤掉，使独立retain切片的回答退步。[受控人物知识实验](https://arxiv.org/html/2511.02626v1#S4)中的known首先是训练暴露分组，不证明每个事实已经稳定内化；模板问答EM下降也不能直接判定知识已擦除或所有错误都是无依据陈述。一条受限修复分支把少量已暴露样本安排在SFT末段，分别比较是否覆盖全部知识类型，而不是只增加平均replay；它改变了数据人口与次序，不是冻结事实参数或给旧知识安全证书。应共同保存实体/type分组、暴露与改写次数、各阶段实际token/更新预算及独立retain，另验新事实acquisition，不能把熟悉QA恢复写成已同时学会新知识。姓名attention恢复和词面重合仅作诊断，不替代因果干预或行为真值；全部语料制备、继续训练、SFT/末段样本与新旧能力回归均计费。类型支持不可核、原目标受压或净质量费用不合时，保留分层可信replay、更小更新、独立adapter与原checkpoint，不由较低全局unknown比例或末段补样批准普遍无遗忘、唯一实体绑定机制和净加速。

输出退步还可能由共享干扰和事实特定侵蚀同时造成。一个受控模型中，共同 key 结构与集中在输出某一区域的新答案，使更新把旧 hidden states 推向共享方向；归一化将其放大，压低各事实原有区别。新关联逐渐学好后，该方向反而妨碍新事实，训练可能撤回共享偏移，旧召回部分恢复；各事实的独立漂移却仍会继续。这里恢复依赖旧区别与 readout 尚存，不能用暂时答错证明知识已擦除。

[Spurious Forgetting v1](https://arxiv.org/html/2610.08718v1)把该机制连到受控 Transformer 与 OLMo2 1B 的有限 CounterFact 切片；真实实体的新事实仍从共享方向获益时没有自动恢复，且两类数据尚有其他差异。移除相对 base 的 weight delta 顶部奇异分量只是诊断，亦损伤新事实，不是每步通用投影处方。额外轨迹、表示或权重比较与双侧回归都付费；单模型不能认证普遍遗忘病因，应保留可信 replay、较小更新、adapter 和早停，不由可能恢复豁免安全与 retain gate。<!-- source-family:SF-2026-ARXIV-2610-08718 -->

### 早期回退还要区分暂态欠优化与持续遗忘

在预算有限、验证指标近似单调时，用较早 checkpoint 判断适配收益或触发早停是合理的；长 reasoning demonstration 却可能让跨域表现先下降、随后恢复。只比较 base 与一个短 epoch 终点，会把尚未学好新的输出模式与持续损伤旧能力混为一谈。应在匹配的训练轨迹上共同观察目标任务、retain/safety slices、格式和输出长度，并保留学习率、数据质量、base revision 与 evaluator。长度先增长后缩短可以是诊断信号，但不证明模型已经形成忠实或可迁移的内部推理。

这种诊断要求多次 checkpoint 评价和更多训练预算，也不意味着“出现 dip 就继续训”。受限对照在相同 optimizer steps 下区分少量样本重复暴露与更多样本单遍覆盖；两者不能仅按 epoch 数比较，更不能把相同步数写成所有 token/FLOPs 都相同。较高学习率、无衰减与更长 schedule 仍可能进入过拟合，低质量数据或能力不足的 base 也未必恢复。早停、较小更新、adapter 与可信 replay 因而仍是共存路径，具体选择由匹配轨迹和资源预算决定。

[原始受限证据](https://arxiv.org/html/2604.06628v1)来自 Qwen/InternLM base 模型、数学长 CoT 与有限跨域 suite；其中任务收益和安全退化可以同时出现，不能以更长训练或平均能力回升豁免发布回归。这补充的是 SFT 轨迹的条件性解释，不改变上一章的训练目标，也不宣称下一章的低秩参数化会自动消除欠优化或遗忘。

<!-- source-family:SF-2026-ARXIV-2604-06628 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-26097:start -->
这些手段背后其实有三个相互约束的变量：旧能力收到多强的 retention signal、模型还剩多少可塑容量，以及优化以多快速度吸收新任务。单纯降低 learning rate 通常只是用更多 steps 换取更小的单步漂移；它不会增加容量，也不会补回缺失的旧分布约束。无法访问原始 pretraining data 时，可以冻结旧 reference model，由它从约定起始分布生成 replay，再用 token-level KL 约束当前模型。论文的受控实验表明，这条分支在仍有容量时可以缓解较高学习率带来的速度—遗忘冲突；接近容量饱和时，replay 仍不能凭空创造可塑性。

因此 self-generated replay 只是一种有条件的 retention signal，不是无条件自举。BOS samples 可能不代表真实 pretraining distribution，reference 本身可能带偏差，狭窄 retain slices 也会掩盖回退；生成 replay、reference forward 与 KL 还会增加训练计算和 artifact lineage。现有证据主要来自受控语言混合、单任务 fine-tuning 与一个 1B instruction model 的 Verilog slice，没有直接测量信息容量，也不证明它适用于 frontier-scale、多任务持续学习或生产安全回归。若 replay 分布、capacity proxy 或 retain evaluation 失效，应回退可信 pretraining/domain replay、较低 learning rate 与早停、adapter/扩容，必要时拒绝继续吸收新任务。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-26097:end -->

持续吸收多个expert时，replay还取决于训练当下能保留哪位教师：若旧expert与更早snapshot已不可用，可保留旧域prompts，让当前学生自行续写，再由冻结的前一阶段学生提供token目标；这保存的是前学生仍会的行为，不是恢复其已经遗失的能力，也不是没有旧数据。与保全部snapshot后做最终recovery相比，它减少教师历史驻留，却把旧域保持压力移入每个训练阶段。[ReplayMOPD的受限v1](https://arxiv.org/html/2611.02746v1#S4)将教师可用性与监督份额分开：固定每stage的总replay预算会稀释每个旧域的份额，固定每旧域b步则使累计replay步数成为bK(K−1)/2；恒定教师数不等恒定总费。所测单一1.5B家族/五域顺序中，给足每域份额后内部关系对齐未再稳定增益，更多replay或recovery又可能压低新域与合法请求遵从，平均分还受拒绝权重和answer parser影响。全部prompts、自产rollout、教师前向、内部对齐额外反传与新旧切片回归均付费；旧分布支持、前学生保留或预算失配时，保留可靠旧数据/更多snapshot、独立adapter、较保守更新或停止吸收；若全部experts本来同可用，joint consolidation仍是合理参照，不由snapshot-free名称批准无遗忘或无限持续学习。
<!-- source-family:SF-2026-ARXIV-2611-02746 -->

容量压力也可转化为一个受限的结构增长提案，而非只降低learning rate或增加replay。在保留训练task边界的continual分类中，同时检查activation有效维度与当前task Fisher的percentile相对历史baseline，只有两者触发才增加宽度；新fan-in用QR方向初始化、fan-out置零，使插入瞬间的函数不变，再扩展Fisher/anchor与optimizer状态。当前Fisher不能证明参数对所有旧任务必需，瞬间no-op也不保证后续训练无遗忘。[NORACL局部证据](https://arxiv.org/html/2604.27031v1#S5)限一/两层ReLU MLP和MNIST变体，50task准确率仍约48%，更大静态oracle可能更好；无inference task ID不等无训练边界。SVD/Fisher探测、增长后的全部参数/forward/状态与回归都计费，不能直接升级为Transformer扩容recipe；固定容量足够、预算或旧能力验收失败时，仍保留原模型、可信replay、adapter和停止吸收的路径。<!-- source-family:SF-2026-ARXIV-2604-27031 -->

保留能力也不只由梯度步长控制：在目标随时间变化的在线学习中，weight decay可决定旧参数贡献衰减得多快。一条受限分支为每个参数保存正decay的对数及其sensitivity trace，用近似meta-gradient调整decay，而让原optimizer继续控制新信息的吸收；它忽略跨参数影响，不能当精确全网络超梯度。[FADE的有限对照](https://arxiv.org/html/2604.27063v1#S3)主要支持小网络head上的适应：调好的固定head decay已接近自适应结果，朴素全层推广反而明显退步，不授大语言模型全层recipe或旧能力保证。两份逐参数状态、meta步长搜索和新旧任务回归均有成本；非平稳性、trace或质量失配时，保留匹配过的固定head decay、普通optimizer、可信replay与独立adapter，而不是把遗忘更快自动当作更好的持续学习。<!-- source-family:SF-2026-ARXIV-2604-27063 -->

Reference KL 也可以只约束由模型差值提名的输出 token 域，而不是完整词表：在共享 tokenizer、固定安全回答的 teacher-forced 前缀上比较 aligned/base 概率，再把所选域及参考权重版本化；训练时在该域内重归一比较。域内分布相近不保证该域的总概率质量不变，普通高差值词也不拥有安全真值。另一项独立选择是同时读取完整 prompt+assistant prefix 与去 prompt 但仍含 assistant prefix 的 reference logits，再按域内集中度提议混合及位置衰减；去 prompt 不等干净监督，sigmoid 混合权重也不是已校准的污染概率。[PACT 的受限微调对照](https://arxiv.org/html/2603.07445v1)支持比较这两个接口，但任务准确率和部分有害率仍有反退，逐步加组件不证明每项独立因果。Selector 漂移、前缀身份、额外 reference 前向和安全/合法请求/任务多侧回归均计费；域或 reference 失配时保留完整词表约束、可信 replay、较小更新与原 checkpoint，不让 token 集中度替代行为安全验收。<!-- source-family:SF-2026-ARXIV-2603-07445 -->

还有一项常被省略的 lineage 是 optimizer continuity。预训练与 full SFT 使用不同 optimizer 时，改变的不只是超参数名，而是更新方向的预条件、历史矩与局部 loss geometry；切换后的短期适配可能更快，也可能沿与预训练表示不一致的方向放大遗忘。因而比较“同一 checkpoint 的 SFT recipe”必须同时冻结 pretraining optimizer、SFT optimizer、状态是否继承/重置、学习率与数据顺序，并用目标能力和 retain slices 共同验收。保持同一 optimizer 可减少一种状态断裂，却可能不适合新的 batch、objective 或资源预算；出现不稳定或目标拟合不足时，应回退经过匹配实验验证的 SFT optimizer，而不是把 continuity 当作普遍最优。exact-v1 只支持作者模型和 full-finetuning 设置中的学习/遗忘差异，不证明任意架构、PEFT 或任务都应沿用预训练 optimizer。

<!-- source-family:SF-2026-ARXIV-2605-06654 -->

### Alignment 还可能在反向微调后的再暴露中 Rebound

只比较 base 与最后一个 fine-tuned checkpoint，会把 alignment 当作静态结果。受限实验中的演进是三段有梯度更新的路径：先建立 alignment，再用 reverse fine-tuning 压低相关行为，最后通过 re-exposure / re-alignment training 观察能力是否快速恢复。它证明的是后续数据与目标可以重新激活被压低的行为，不是“停止训练后随时间自然反弹”。更完整的 release identity 应保存各 stage 的 matched checkpoints、数据与 objective、update steps、re-exposure 条件和 evaluator revision，把暂时被覆盖与稳定删除分开。

轨迹验收增加 checkpoint、重放与监测成本，也可能把普通采样波动误判为 rebound。现有结果只覆盖三个 base LLM、窄数据和论文规定的分阶段训练，不能给出无训练时的时间恢复规律或通用恢复速率；因此它只能收紧后续微调与发布证据，不能取代全量安全回归。re-exposure 条件不匹配、趋势不稳或生产分布不同，应继续使用 retain slices、持续监测与可回滚 checkpoint，而不是依据一次终点测量宣称 alignment 已永久写入或会自动回来。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-18309:start -->
Fine-tuning 的 alignment receipt 应覆盖 alignment、reverse fine-tuning 与 re-exposure/re-alignment 的匹配阶段，避免把后续训练下的快速恢复误写成停训后的自发反弹，也避免把一次抑制当成稳定删除。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-18309:end -->

### Forgetting Budget 可以绑定当前 Loss，而不是固定 Learning Rate

固定小 learning rate 在数据与 checkpoint 接近时简单可靠；目标域 loss 变化大时，同一步长会造成不同权重位移。以 `step size × sqrt(loss)` 近似更新风险，可让 optimizer owner 随样本难度调整学习率并设置 forgetting budget。收益是减少不必要回退，代价是 bound 假设与 per-sample 噪声；估计不稳时回退统一保守 LR 和 held-out replay。<!-- source-family:SF-2026-ARXIV-2605-20005 --> exact-v1 §3–5 支持其 bound 与实验，§6 不证明该尺度对所有 optimizer/architecture 成立。

checkpoint 已产生回退时，全量重训最清楚但昂贵；比较 base 与 adapted checkpoint 的 delta spectrum，可定位异常子空间并做受限 repair。它换来较低修复成本，却可能误删真正的领域适应；必须以原域/目标域双 holdout 和可回滚 delta 验收，无法分离时回退重训。<!-- source-family:SF-2026-ARXIV-2605-20296 --> exact-v1 §3–4 只证明作者的 checkpoint-delta repair，§5 不支持把频谱异常当作通用因果解释。

旧任务数据不完整时，还可把前阶段checkpoint作为每步更新的anchor，而不是事后修复谱或再训练一个replay controller。[一条受限持续指令适配分支](https://arxiv.org/html/2511.15164v1#S4)取当前参数减旧checkpoint的位移，逐parameter tensor把它的范数cap在当前gradient范数以内，再用Bernoulli(alpha)决定本步是否将它加到原gradient；旧样本replay仍参与原来的反传，零gradient的tensor按原伪码跳过。它改变训练更新而不新增部署模块，旧checkpoint、可训参数坐标、分块与replay人口因而都属于训练状态；alpha控制启用频率，并不是模型已自行学会判断何时遗忘。

指向旧checkpoint不等于真实旧梯度：不同曲率会旋转/缩放该方向，非凸区域甚至可反向，cap也不修正这种偏差。未作逆概率重权的随机启用只缩放平均anchor力度，不能称原joint gradient的无偏估计；LoRA因子坐标与功能等价也不可混同。有限多模态任务的总体FAA改善仍伴单项退步，跨分布时更依赖replay，去随机启用的对照还同时改变平均力度，不独立证明噪声是唯一收益来源。旧checkpoint、按task增长的buffer、norm/add、全部重放训练与alpha选择和新旧任务回归都付费，无扩模不等无额外状态；坐标、代理方向或质量失配时，保可信replay、较弱anchor/较小更新、独立adapter与原checkpoint，不由参数距离批准精确记忆保持或通用稳定性。
<!-- source-family:SF-2025-ARXIV-2511-15164 -->

### Replay Ratio 从固定超参数演进为可迁移 Controller

固定 replay ratio 在域顺序已知、旧数据可保留且 target model 已完成小规模标定时最容易复算；continual SFT 的域难度和
遗忘压力随 step 改变后，一个静态比例会在某些阶段浪费旧数据，在另一些阶段又保护不足。条件分支是先在较小 proxy
model 上把当前 loss、旧域回归和历史 replay 状态编码为 controller observation，学习下一步 replay mixture，再把冻结的
controller 迁移给更大 target。此时可执行 training state 不再只有 `dataset + ratio`，还包括 controller revision、proxy
checkpoint、observation/action schema、reward 与 proxy-target compatibility receipt；target trainer 拥有执行 mixture 的
权力，但不能在线悄然改写冻结 policy。

这一分离用廉价 proxy exploration 换取 target 上较少的 controller-search 成本，却新增 proxy assumption：小模型上的
forgetting dynamics、domain order 或 reward landscape 可能不能代表大模型。Controller 还可能对 proxy 噪声过拟合，固定
后无法适应 target 的新 failure。因而迁移前要与 fixed-ratio、target-local canary 和双域 holdout 对照；compatibility 失效
时回退保守 replay 或重新标定，而不是继续执行 stale policy。`arXiv:2606.00400v1` 的 §5–§8 只支持其披露的 proxy
controller、transfer 与实验设置；§9 不证明任意模型尺度、域序列或安全约束都共享同一最优 replay policy。

<!-- source-family:SF-2026-ARXIV-2606-00400 -->

旧样本不完整时，replay还可以由外部库检索制备，而不只让旧模型自行生成：在已知task/domain与允许标签的前提下，用旧任务、相关domain及一般query提出dense候选，经视觉重排、caption去冗与词匹配gate，再按显式比例混入新训练；旧checkpoint另给图文双向相似分布与pair alignment参照。[DynamicMemory的受限分支](https://arxiv.org/html/2512.13072v1#S3)将replay producer与新consumer分开，但外部库不是原历史分布，静态预检索也不等无旧数据、部署RAG或未知task自动发现。应保存query/标签权限、库与encoder、候选及ties/gate规则、比例/teacher与可训范围，分别验检索支持、旧类/原预训与新任务；query池混入dataset对象的印式未闭，不补唯一类型提取实现。非CE loss梯度平方并非由定义即得Fisher，总loss未纳该guard且求导/截梯度未齐时，不把有限replay接口升成完整重要性保护recipe。选比/teacher仍用过评价数据，个别去对齐更好、原base能力未全恢复也须保留。全部外库制备/embedding与存储、旧数据/query/预检索、重排/选比、teacher与KD/alignment及独立旧新回归均费；库、query或保持质量不足时，保可信旧数据/较保守固定replay、原checkpoint与独立adapter，不由大库、动态检索或均分改善批准真实Fisher、无遗忘与全部预训知识保留。<!-- source-family:SF-2025-ARXIV-2512-13072 -->

### 早期 Data Exposure 可以塑造后续 Fine-tuning 的抗遗忘边界

仅在最后一次 SFT 注入关键能力，会让后续微调轻易覆盖它。受限实验提示，在更早阶段接触相关数据可以改变参数到解的路径，使同一能力在之后的 fine-tuning 中更难被抹除；这不是多训练一次的同义词，而是 data order 成为 recipe identity。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12705 -->

早期暴露也可能造成过拟合、污染或把不希望持久的行为固化。结论只支持所测模型与能力；后续任务冲突或泛化回归时，应回退 rehearsal、adapter isolation、regularization 或显式多任务训练。

## SFT 能否注入知识

模型可能从 SFT examples 学到新事实或领域映射，但这不是可靠知识管理协议。少量参数更新可能：

- 只对相似 wording 有效。
- 与旧知识冲突。
- 造成无关行为变化。
- 难以追踪、更新或删除。

需要频繁更新、可引用或权限敏感的知识，通常还要考虑 Retrieval、tool 或外部 state。SFT 更稳定的角色是塑造行为和任务接口，而不是替代所有知识系统。

### 从低 Loss 到知识编辑，先拆开读取与写入

前面的行为适配不承诺一个事实可在所有条件下取回。以下分支将这个问题收窄到文章 recall、局部编辑及其跨格式/跨模态边界；目标命中、旧知识保持和真实事实权威始终是三份验收。

监督位置还不等于可见上下文：teacher forcing 的后段低 loss 可能借用了前段事实，不能认证脱离该历史后的 atomic recall。一个 focused-view 分支对每个先前 sentence 独立采样 RoPE key-side 位置偏移，保留 queries 与目标 sentence 的 keys，减弱对早文的依赖；随后以浅层 atomic、深层 passage 的分层编辑兼顾两个目标，而非把它们当作同一目标。[受限知识编辑对照](https://arxiv.org/pdf/2610.02772v1)中 atomic 改善并不保证 whole-passage 或一般能力无损，扰动与分层编辑也增加训练、调参及回归成本。输入依赖、事实 recall 与完整文章/通用能力须分别验收；普通 CE 已足或局部性回归时保留原训练/编辑路径，不由低 loss 或少可见依赖签发事实保留保证。<!-- source-family:SF-2026-ARXIV-2610-02772 -->

一次局部参数编辑还可以先提供目标答案，再另作自由生成训练：只更新选定FFN投影取得初步edit，随后在完整AR输出上按新答案、格式与一致性代理做成组优化。[受限编辑巩固分支](https://arxiv.org/html/2512.04753v1#S3)将teacher-forced命中与真实生成行为分成两个验收面；给target answer造CoT并筛选，不是无监督发现事实，也不证明中间推理忠实。新标签可能是反事实任务目标，必须与真实世界更新权限分开。<!-- source-family:SF-2025-ARXIV-2512-04753 -->

编辑后的reference、采样old policy、可更新层、reward/judge与每轮预算须分别保存，不能把固定post-edit参照与rollout-old混用；clip surrogate不强制全部ratio位于trust region，局部FFN改动也不保全行为。应另验开放生成、冲突/改写、旧编辑与一般能力，提升可靠性仍可伴locality和通用任务退步。全部edit、CoT制备/筛选、成组rollout与judge、巩固训练和独立新旧回归均付费，秒级edit时间不能排掉后续阶段。Reward或保持支持失配时，保原checkpoint、较窄编辑/可信context与独立双侧验收，不由低监督loss或加一阶段批准根治遗忘、严格稳定和事实更新完成。

如果只需在某次请求中编辑特定实体的行为，还可以临时替代前向激活，不像局部 FFN 编辑那样写回基座参数。[LKS v1 §3](https://arxiv.org/html/2508.03741v1#S3)由实体范围指示器决定是否在选定层用生成的激活替代原激活；未命中走原推理。采用时应把实体识别、层位和替代产物与基座版本绑定，分别检查目标命中、同义改写、近邻或非目标溢出，以及停用替代后的基线。T5 的相关事实保持不完整（Llama-2-7B 80.5，Mistral-7B 73.6）；编辑制备、实体识别和额外前向计算仍有成本。作用域不稳或净收益不足时，停用替代，保留原模型推理。<!-- source-family:SF-2025-ARXIV-2508-03741 -->

可编辑层也可按每次请求重新提出，而不总固定同一组层：先以少量同请求前缀比较输入、中间与最终表示的依赖proxy，挑选候选层，再只在这些层的一份weight-derived低秩支集中更新。[受限逐次编辑分支](https://arxiv.org/html/2606.19679v1#S4)用这种支集替代昂贵历史feature统计，但选层依赖不是真实知识位置，weight null也不是旧activation null。要求WP=0只说明某方向被原权重抹去，不推出更新后ΔW在旧features上无影响；保护旧行为另需对应feature域上的零作用或可验证的近似界，不能从较近子空间、KL或小矩阵变化批准防遗忘。应保存前缀增强/依赖估计、选层、SVD基与实际更新，再以未参与选择的新旧事实、改写和通用任务回归验收。全部前向/前缀、分解、迭代与独立retention都付费，无历史样本参与构造不等无需历史回归；保护域、位置或净质量失配时，保固定已验层、真实feature约束、原checkpoint与可信外部context，不由较便宜null支集或局部编辑命中批准知识无损保持。<!-- source-family:SF-2026-ARXIV-2606-19679 -->

编辑的输入载荷也决定公平对照：若监督是一段自由文本，将它先抽成triples再交原编辑器，已经改变可消费信息；直接在带小扰动的文本embedding上继续AR训练，则保留更多叙述，却仍只优化这份edit文本的续写。[受限连续编辑分支](https://arxiv.org/html/2512.04545v1#S3)再用当前loss的一阶参数敏感性选择少数矩阵，在原始、上一步和本步checkpoint间融合；局部敏感性不是真实知识位置，系数和为1也不单独保证非负凸组合或旧行为保持。<!-- source-family:SF-2025-ARXIV-2512-04545 -->

应绑定完整edit文本/结构抽取、扰动量尺、敏感性所用loss、选择比例、三份checkpoint和全部融合系数，分别验当前edit、历史编辑、未编辑事实与一般任务。短答案BLEU/PPL和历史编辑QA不覆盖数值/时间真值或原模型全部能力，某些底座还弱于普通FT；不同QA人口不能相减成精确遗忘率。全部反事实制数/人核、OpenIE、梯度/选择、checkpoint驻留/融合与完整新旧回归都计费。文本支持、局部代理或保留质量失配时，保普通可信FT、较小更新、原checkpoint和明确外部context，不由参数重要性、较低PPL或单底座平均改善批准连续无忘和全域保真。

连续跨模态编辑还要区分“只在这份文本条件生效”与“允许同一新事实被其他模态读取”。一条受限分支在固定正交编辑接口中分别维护local文本key与shared跨模态key，再以方向和范数读数提出共享scope；每次先按此前保留的支持作写入，随后才把本次key纳入下一版本。[受限在线编辑分支](https://arxiv.org/html/2607.01978v1#S4)使支持扩张与当前写入不互相认证，几何正交也不推出非线性模型的行为严格独立或scope已由真值校准。Key、模态/文本条件、基础版本、编辑次序与保护支持必须一起保存；成功编辑子集里的proper比例不能替全部请求，泛化与locality也会取舍。所有key提取、投影/更新、scope判定和新旧/跨模态回归均计费；key碰撞、scope或保持不可靠时，保较窄文本编辑、原checkpoint/可信外部context和独立新旧事实验收，不由正交、当前命中或较大rank批准永久无干扰与完整知识更新。
<!-- source-family:SF-2026-ARXIV-2607-01978 -->

编辑远处无关输入时保持原输出，是一项清楚且便宜的局部性检查，但它不覆盖编辑附近的跨模态组合。可以围绕本次编辑取文本近邻及其原配图，再分别换图、移图和交叉文字，保留原编辑的命中/泛化检查，额外观察目标答案是否泄漏到本不适用的输入。[De-VQA 的受限分支](https://arxiv.org/html/2511.13243v1#Sx3)实际选择七类 probe，而非验证所有笛卡尔积；其新指标主要计“输出不等编辑答案”，不同于旧指标的“输出等于编辑前”。干预侧再对近邻、换图和无图的代表输入增加同输入 pre/post 分布 KL，与原编辑和旧局部保持目标共同训练，改变的是约束人口，不是直接给视觉 token 加真值监督。

这需要先核每个 probe 的问题/图像是否合法、目标答案是否确实不适用：原近邻配对答案不同，不能自动标注交换后的所有组合；输出另一错误答案或拒答同样可能得非目标分。因此应分别报告原输出保持、目标泄漏、真实正确性及原编辑的成功，不能把更高新 locality 改名视觉 grounding。原基座若也忽略图像，KL 可以保留同错，几何 token 归因及局部 masking 亦不认证唯一因果。有限单次编辑对照有原 locality、编辑命中或个别新 probe 的反退；原 loss 权重与部分表格口径不一致，不补精确配方或统一提升。近邻检索/标注、七类额外求值、编辑器与附加 KL 训练、归因分析和独立新旧/视觉支持回归均付费；输入资格、指标或真实质量失配时，保较窄编辑、原 checkpoint、可信外部 context 与原有双侧验收，不由编辑目标复述、非目标高分或低参数改变量批准知识更新已完整。
<!-- source-family:SF-2025-ARXIV-2511-13243 -->

参数更新后能够补出目标token，也不等于同一事实已在相反语境和另一回答格式中成立。可以把正/否定编辑与正/否定查询交叉，分别记录目标命中和本不应输出目标的情况，再把同一陈述转为true/false另验；[一项精确知识编辑反侧](https://arxiv.org/html/2510.00625v1#S4)显示，高正向命中仍可伴随相反语境的目标输出。负例中拒绝该target只排除一种错误，不提供唯一正确答案；否定补全也改变了语用，不能仅凭掉分宣布所有编辑都走同一shortcut。<!-- source-family:SF-2025-ARXIV-2510-00625 -->

各测试必须保留自己的输入、答案空间和分母。只在编辑前能答true/false、且排除前后均true样本后统计的fact-checking准确率，不是全量编辑成功率；两者差值不直接测“语义缺失”大小，更不证明无关知识已保留。负例/改写标签、编辑、完整新旧行为与独立事实核验全部计费；少量参数改变也可能扩大行为影响。相反语义、格式迁移或旧能力回归未验时，保留原checkpoint、可信显式context/RAG及经核监督，不以高target命中批准事实更新完成或安全删除。

更新数据没有显式有害内容，也不保证更新后的行为安全。对同一与基座既有判断冲突的事实，用强制断言或连贯替代叙事来生成示范，可能都让模型复述目标，却产生不同的跨任务行为。[Knowingly Wrong的受限LoRA实验](https://arxiv.org/html/2611.05287v1)因此把开放生成、选择题概率、内部truthfulness probe与独立行为评价分开；这些读数的分离是风险线索，不证明probe读到了唯一真实信念，相关性也不建立冲突导致失准的完整因果链。

数据content screen和预选persona方向只覆盖各自观察合同。逐fact对照中，sycophancy在所测七个facts均能分出framing，其他persona方向并非逐项稳定；该信号也可能只读到示范的服从措辞，不能由此预测未见事实或为模型更新签安全。该研究主动选择基座已有强prior的事实，有限能力回归还有instruction-following下降和harmful-compliance不一致反侧，不应外推到知识截止后新事实、全参数训练或所有模型。成对示范、来源/措辞、输出与内部proxy、全部训练和旧能力/跨域安全回归均付费；判断矛盾或安全域未覆盖时，保原checkpoint、可信显式context及较窄更新，不用目标复述、内容无害或内部一致性单项批准发布。<!-- source-family:SF-2026-ARXIV-2611-05287 -->

同一行为方向也不能脱离训练方法和数据条件被当作通用安全控制。[受限Qwen2.5对照](https://arxiv.org/html/2607.04510v1#S15)中，隐蔽的insecure-code数据在所测低秩LoRA配方下引出较广的行为失准，full fine-tuning配方却未出现相同广播；显式bad-medical数据又可在full fine-tuning后广播，训练时沿persona反方向施压还可能增加失准。低秩更新、full update、推理期消融与训练期干预因此须分别检验，不能把几何方向、较高rank或一次压低风险率视为普遍修复。这里的核心方法对照有多seed支持，干预反侧却限另一规模的单seed，不能拼成跨模型因果定律；全部训练、方向提取和独立正常能力/安全回归仍付费。诱导数据或更新方法变化、效果接近判分噪声或旧能力未验时，保留原checkpoint、可信数据和外部行为审计，而非只靠移除一个方向发布模型。 <!-- source-family:SF-2026-ARXIV-2607-04510 -->

保留无关行为也可以成为单独的训练与路由分支，而不只给同一个编辑adapter加KL：相关query检索显式edit record并启用偏向新对象的adapter，无关query则不读该memory、启用另以保护旧对象为目标训练的locality adapter。[受限双分支编辑对照](https://arxiv.org/html/2606.14668v1#S3)使“注入新答案”与“在此处抑制注入”分别拥有训练支持，但路由错误仍会把两种责任接反。Subject命中或较高检索pair F1不等query级相关，跨relation与no-route人口须独立校准；direct资格、record/adapter/gate版本、protected标签和支持域应共同保存。两个候选对象的likelihood次序只验证该pair偏好，不认证开放生成、全部旧能力、事实真实性或删除完成；几乎全路由的数据也验不出locality分支价值。双adapter制备/驻留、检索与全部新旧回归都计费，质量或边界失配时保原checkpoint、显式可信context及较窄编辑，不由高direct命中或无关路径存在签发无泄漏更新。
<!-- source-family:SF-2026-ARXIV-2606-14668 -->

参数内更新还可以先选择“值得尝试学习”的文档，而不把全部阅读内容自动写入模型：以当前 checkpoint 的异常 token loss 提议候选，再生成问答与自检链，把问答、原文窗口与失败时的不确定记录构成选后训练样本。surprisal不能区分新事实与坏文本，同模型的一致性也不是真值；自检深度只属于选择人口及后续更新控制的proposal，不拥有知识提交权。应保留原文、问题链、筛除/通过人口、reference版本与旧任务回归，允许拒绝更新或回到外部检索。<!-- source-family:SF-2026-ARXIV-2604-01951 -->

[LSCP v1 的受限对照](https://arxiv.org/html/2604.01951v1)另按自检深度改变 AdamW 的二阶矩系数，但数据构造、监督tokens、更新步数与optimizer状态必须分别验收；相同epoch或原optimizer系数不等相同训练预算，paraphrase/original perplexity比也不认证事实理解。邻近知识存在退步、小样本保持差不足以授独因果，降低β2不是无条件更强学习。额外生成/检查、选后训练、store与reference漂移都计费；缺可靠外证、回滚或并发更新边界时，普通verified QA/CE、冻结artifact与RAG仍合理，不让自检通过授权永久知识或自动稳定bulk更新。

已知文档是虚构或合成测试时，把否定标签写进文本仍是容易检查的基线，但后续next-token拟合可能继续吸收其断言。另一条分支把‘怎样吸收’放在更新路径：先让见过文档、真实参照与认知框架的teacher提供目标，以外环训练小editor；之后冻结editor，在新文档的普通SFT反向中读取逐token激活、到达的梯度与当前adapter贡献，只给LoRA梯度加修正，部署仍交付普通adapter。[受限Goggles对照](https://arxiv.org/html/2607.01690v1#S3)支持这份可复用训练接口，不证明模型已拥有真实信念或能自动识别所有假文档；known-fiction人口选择与teacher资格仍在外部。每个base/frame/LoRA配置要单独meta训练，学习率失配可失效，短heldout、同一editor的shuffle区间和judge分桶不授普遍长程抗污染或零能力损伤。Teacher制备、外环replay、所有内环更新与独立事实/旧任务回归均付费；文件资格、editor支持或保持检查不合时，保可信事实示教、显式framing、隔离adapter与外部retrieval，不由训练期附加框架批准事实正确或安全。
<!-- source-family:SF-2026-ARXIV-2607-01690 -->

若没有待学外部文档，还可以先从当前模型抽取关系候选，再用明确规则提名值得检查的监督人口：多种问法都高确认的关系组成图，以同义/上下位闭三角筛选支撑，再用传递规则推出模型低确认的关系。将推论及其链制成显式QA，或作为hint帮助同一模型生成较自然的训练答案，便把“已表达关系的组合一致性”接到后续SFT；规则、原关系、推论、确认人口与生成答案是不同产物，不是从参数中恢复了一份真实完整知识库。

[受限规则引导自训练](https://arxiv.org/html/2510.26683v1#S3)中的确认阈值以模型自身binary回答校准，闭三角也可能共享错误；低确认只提名规则与回答间的缺口，不认证事实正确或真正新知识。只有规则和前提有效时才可把推论继续交独立核验，不能让同源自评直接取得知识提交权。显式链、自然QA与混合训练的收益不同，旧能力/安全亦可反退；抽图、多问法/阈值搜索、推论筛选、QA合成、全部适配和独立回归都付费。前提、规则或保持检查不合时，保留外部可信事实、人工核验的QA和原checkpoint/RAG，不以更一致的自述批准自动知识增长。<!-- source-family:SF-2025-ARXIV-2510-26683 -->

当参数内专门化确有价值时，也不必让整个 backbone 承担新领域。一个条件分支冻结 base model，让可插拔
parametric memory 模仿 non-parametric retriever，再由逐 token router 融合 memory 与 base distribution。它把
领域更新和回滚边界从 backbone 移到独立 artifact，却增加 memory 训练、路由、Serving 状态与跨域遗忘风险；
router 失配或领域证据频繁变化时应回退外部 retrieval，容量足够且变更稳定时普通 SFT 仍更简单。

<!-- source-family:SF-2026-ARXIV-2607-25614; daily-trace:papers/2026/07/29/README.md -->

可插拔memory若要与base共同预测，训练它单独复现retriever或teacher的分布，也不保证组合后更好：[受限残差蒸馏分支](https://arxiv.org/html/2611.00450v1#S3.SS2)让冻结backbone先读检索文本产生离线target，再只训练memory，使base logits加memory logits后的分布拟合target，memory本身的softmax不再是应独立消费的知识预测器。这样改变的是“学另一份答案”与“补当前base所缺的改变量”的目标和读出合同，不是把teacher变成事实；共享teacher的匹配控制主要显示保留正确答案与修复错误的取舍，不能把全recipe收益归给残差或承诺不覆盖正确答案。Base、teacher证据、target截断、memory与残差scale应共同版本化，计全部离线检索/teacher/cache/训练和逐token读出及独立旧任务回归；证据变化、接口或质量失配时关闭memory或回原文retrieval，不以较小constructionstore、冻结base或较好平均QA签发完整知识与净加速。
<!-- source-family:SF-2026-ARXIV-2611-00450 -->

<!-- semantic-body-binding:SF-2026-MINIMAX-SPARSE-TOKEN-FORGETTING:start -->
SFT 数据通常按任务或领域统计 coverage，这在目标行为由完整样本决定时合理，却可能漏掉更低层的输出接口：某些 token 在 pretraining 中出现过，但在 SFT 阶段几乎从未作为 target 被预测，最终 `lm_head` 对这些 token 的相对方向发生漂移。因而参数内知识保留还需要区分“token 出现在 context”与“token 作为 target 得到监督”，并把 pretrain→SFT 的 target frequency、logit/`lm_head` drift 和受影响 slice 纳入诊断。

向全词表机械补重复样本可以提高最低 target coverage，却会浪费 token budget、改变会话分布，且未必修复所有语言或分词结构。更稳妥的控制顺序是先定位稀疏 target 与漂移，再选择数据清洗、targeted synthesis、受控 replay 或 CPT，并用原任务和受影响 token 的双重回归判断是否发布；Korean 等反例说明单一补数策略不能当通用修复。无法建立因果边界时，外部 retrieval 或保留旧 checkpoint 比盲目扩充 SFT 更安全。
<!-- semantic-body-binding:SF-2026-MINIMAX-SPARSE-TOKEN-FORGETTING:end -->
<!-- source-family:SF-2026-MINIMAX-SPARSE-TOKEN-FORGETTING -->

若确实要做参数内的知识更新，监督数据也不能只是互相独立的问答。先固定一份有版本的事件与关系事实集，
再生成文章和问题，并把生成内容抽回事实层检查局部、跨样本的一致性，可以避免同一事件在不同样本中
拥有矛盾属性。还应区分新实体、旧事实被替换和根本没有答案的关系：不能把“减少无谓拒答”训练成
“所有问题都要回答”。这些是数据与验证的责任，不意味着模型参数内部就是这张显式知识图。

[Synapse 的受限研究](https://arxiv.org/html/2609.00184v1) 将这种构造接到文本训练、偏好优化与辅助 SFT，
说明知识获得和回答行为需要共同处理，而非单靠 SFT loss。它依赖合成事件、人工核验和额外通用数据；
精确数值回忆仍受益于 retrieval，通用能力也并非自然保持。因此上线前要分别测关系推理、数值事实、
未知关系拒答与未更新知识，不能用新事件平均分抵消其他退化。如何把正确回答、旧答案和拒答之间的
选择写入目标函数，正是接下来偏好学习要解决的问题。

## 单目标 Response 模仿不直接表达“哪个回答更好”

若一条 demonstration 只给出一个目标 response，训练又只拟合这条 response，它就没有直接说明：

- 另一个回答差在哪里。
- 两个都可接受但哪个更好。
- Helpfulness 与 safety 冲突时怎样权衡。
- 输出偏离 reference 文本但仍正确时是否应奖励。

把唯一 reference 当作所有正确表达，会惩罚合理多样性。第 31 章从 preference pairs 和 reward modeling 开始处理相对判断；第 34 章 DPO 则直接用 chosen/rejected pairs 优化策略。

这不是说监督学习不能读取比较信息：前文已把相对质量标签、文字反馈或多个目标编成监督接口。学习输出比较 verdict，与直接用偏好差异更新回答策略，是不同的目标；不能把普通单目标模仿的限制扩展为所有 SFT 分支的表达能力限制。

## 训练与 Serving 的接口一致性

上线前至少要核对：

- Tokenizer、special token ids 与 chat template。
- System/user/assistant role 顺序。
- BOS/EOS 的添加位置。
- Generation stop conditions。
- Tool schema 与 structured-output grammar。
- Adapter/base checkpoint 版本。

模型训练得到的是 token-level protocol。Serving 层若重新拼接字符串或重复添加 special tokens，会让模型面对训练中未见的 prefix。

请求能容纳长输出，不等于模型学会了在足够展开内容后才自然停止。先分清[长上下文的输入、输出与有效利用](../part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)，再检查 SFT 的完整回答目标及其长度覆盖。[LongWriter 的对照](https://arxiv.org/html/2408.07055v1#S2)在同一 GLM-4-9B base 上改变 SFT 回答长度筛选，观察到可生成的回答变长；筛选也改变了样本规模和组成，所以不是回答长度的严格上界定律。附加长回译样本未复现定向长示教的收益（表 4），说明还要验请求与回答是否匹配。部署应分别测目标长度达成、自然停止与硬截断、跨段质量和实际 decode 成本；若长文示教或在线预算不足，保留较短可验输出或显式分段生成，不把调高 token 上限当作质量保证。<!-- source-family:SF-2024-ARXIV-2408-07055 -->

### Test-time Self-training 把参数更新带入请求生命周期

普通 SFT 在部署前冻结参数，行为容易复现；query-conditioned test-time self-training 则从当前输入构造监督并临时更新模型，使推理能适配特定 query，却把 parameter delta、optimizer state 与 rollback 变成请求级状态。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13369 -->

输入诱导的更新可能污染后续请求、放大恶意样本并增加尾延迟。受限实验不能证明开放流量安全；没有租户隔离、可验证监督和原子 rollback 时，应回退 frozen inference、检索或 session-local adapter，绝不把临时 delta 静默合并进共享 checkpoint。

临时更新还可以只作用于最后hidden上的一条共享向量：冻结输出矩阵后，这等价为给词表logits加一份随当前输入CE更新的bias，再在声明的episode或user-turn边界归零。[受限Agent适配](https://arxiv.org/html/2511.04847v1#S3)用它偏向眼前界面/工具的拼写与格式，不意味着已学到这些动作的真实后果。另行预探索、提炼并过滤transition规则属于context证据构建，须保原观察和探索权限，不能把它与tokenbias混成同一个无监督真值源；两路简单叠加也可能退步。全部临时梯度、较长context、探索/规则维护与独立任务回归均计费，少量可训参数不等无尾延迟，按步reset也不证明跨请求实现已隔离。输入被污染、规则陈旧或净质量费用不合时，保冻结推理、已验工具schema/原context与明确rollback，不由当前token更像界面文字批准行动正确、环境因果或生产自适应安全。<!-- source-family:SF-2025-ARXIV-2511-04847 -->

若只适配可学习的输入prompt，部分工作还可以在请求到来前完成：用原prompt和类名表示作语义锚点，同时惩罚类名embedding与prompt受小扰动后的特征变化，先训练一个初始化，再沿原有test-time entropy目标更新。它改变的是起点，不是给无标签测试样本造了正确性监督，也不等于普通response SFT。[受限CLIP对照](https://arxiv.org/html/2604.27715v1#S5)中，仅稳定性目标会使分类坍缩，部分OOD准确率与校准切片仍退；更平坦的局部proxy不能认证每域置信度或任意loss的可靠性。离线预训、类名/初值与encoder版本、后续临时更新和独立accuracy/校准审计都付费，在线不多一步不等全链免费；类别、checkpoint或部署域失配时重验，并保留原prompt、冻结推理与已有TPT，不把预训起点静默当安全或正确率保证。<!-- source-family:SF-2026-ARXIV-2604-27715 -->

持续无标签流也可以把“何时更新参数”和“本次推理用什么统计”分开，而不每batch都反传。[SNAP的受限分支](https://arxiv.org/html/2511.15276v1#S4)按高confidence与预测class平衡保留target样本，再用早层mean/std到移动domain centroid的距离管理memory；每隔若干batch只在该memory上运行原TTA更新。另一条推理接口以适配memory的normalization读数作参照，仅将当前batch与它差异较大的部分软收缩补回。这里保留的是target-stream状态，不是上面的source蒸馏bank；参数少更新也不意味着每次读取的是固定模型状态，选样memory、centroid、统计anchor和更新时钟都须共同版本化。

Confidence不是正确标签，预测class平衡也不保真实长尾；只比较channel均值/方差不能识别任意domain变化。论文统计假设、原印式与当前artifact的shrink/scale并未形成同一完整recipe，后者还以引用保存running buffer；若后续inplace更新共享对象，便不是已冻结的最后适配snapshot，不能由memory名称签发状态隔离。有限corruption任务有准确率反退，省的是平均batch更新费，反传仍整块发生而不保证尾延迟；相同稀疏率下memory/统计分支也增加费用。全部stream预测、原样本/特征驻留、选样/距离与统计维护、稀疏前后向和独立序列回归都付费；标签、anchor/时钟或质量预算不合时，保冻结推理、已验普通TTA/较密更新及明确reset与rollback，不由少更新或少上传批准实时、隐私或任意长流可靠性。
<!-- source-family:SF-2025-ARXIV-2511-15276 -->

请求结束即回滚适合互不信任的独立输入；若任务本来就是在同一条持续变化、无标签的视觉流上适配，另一条分支会把源分布的参照先带到部署侧，而不是每轮只相信当前模型自己的预测。可以在部署前蒸馏少量合成输入，连同源模型的软标签与特征保存为anchor；在线先按当前样本与源特征的相似度选择对应项，再以replay、目标—anchor插值和表示对齐约束更新。[受限CTTA对照](https://arxiv.org/html/2606.20196v1#S4.SS3)中，最近项优于随机项，最远项还可能使结果变差，说明保存源摘要与正确消费摘要是两个条件；当前表示漂移以后，近邻选择本身也可能失准。

这种bank是源数据的派生状态，不是恢复出的真实样本，也不自动满足隐私或授权要求；源checkpoint、软标签/特征producer、匹配规则、更新跨度与回退模型应一起版本化。启发式harm分组可把部分参数混回源模型，却不能保证任意长流无遗忘或对恶意输入安全。离线蒸馏、bank驻留、近邻搜索、额外前后向及保持回归都付费；少存原始数据不等低在线代价，降低anchor更新频率又会改变质量—吞吐取舍。若样本不在源支持内、匹配失准或收益不足，应保留冻结推理、已验CTTA/replay与独立回归，不把这条受限视觉分类路线默认为共享LLM可持续自训。
<!-- source-family:SF-2026-ARXIV-2606-20196 -->

## Evaluation 应分开能力与行为

前面每项局部 loss 或内部 proxy 都只观察自己的接口。交付时应先检查实际消费者关心的行为，再用 trace、结构规则与内部诊断解释差异；后续 RL 起点也必须按下游训练结果验收，不能由当前 SFT 分数直接担保。

SFT 后应同时比较：

- Instruction-following 与格式成功率。
- 任务正确率、事实性和代码执行结果。
- Safety、refusal precision/recall。
- 通用能力和多语言回归。
- 输出长度、verbosity 与 latency/cost。
- 对 prompt phrasing 和 system policy 的鲁棒性。

Training loss 只衡量对 demonstrations 的拟合。若 validation set 与训练模板高度相似，它也可能高估真实产品分布上的泛化。

### Final Answer 稳定时，Reasoning Trace 仍可能先退化

只验收最终答案在产品只关心结果、且 reasoning 不被消费时是合理的；一旦 trace 被 verifier、tool router 或训练下游使用，结构可能在 answer accuracy 尚未下降前先 collapse。Evaluation owner 应分别版本化 trace validity、final outcome 与 latent capability，并把模板、长度和 evaluator revision 绑定到同一 checkpoint。

多轴验收能更早发现 scaffold collapse，却增加 evaluator 偏差和对“好推理格式”的过拟合；trace 非必需或 evaluator 不可靠时，最终结果仍是主 gate，并保留隐藏能力 probe 作为受限 sensor。`arXiv:2605.21127v1` 的 §3、Appendix A、ThinkPack §4 只支持作者任务中的结构退化；§6–§8 不证明可见 trace 忠实反映模型内部推理或普遍先于能力下降。

<!-- source-family:SF-2026-ARXIV-2605-21127 -->

若SFT产物还要作为后续RL的起点，当前Pass@1最高的checkpoint也未必值得交接：当前SFT成绩上升，仍可能伴随后续RL成绩饱和或退步。[受限的SFT→GRPO对照](https://arxiv.org/html/2510.01624v1#S3)用同分布heldout loss和较大k的Pass@k给候选排序；前者不能直接跨不同SFT数据分布比较，后者也只是固定采样/判分人口中的路径覆盖代理，不认证RL可达或最终正确率。要预测最终数值而非只筛候选，仍需小量真实RL校准，并冻结后续算法、数据、预算与checkpoint选择规则；取最好run/中途最好点的结果不能冒固定成本终态。两个proxy合并也可更差，数学局部相关不延伸为Agent或其它偏好算法规律。所有SFT候选、heldout真值、高k长输出/验证、校准RL和最终独立回归均计费；分布、verifier或后续配方失配时，保留原SFT基线和有限真实RL对照，不让便宜proxy替下游结果签字。

<!-- source-family:SF-2025-ARXIV-2510-01624 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05438:start -->
### 标签正确率不能替代结构约束

普通 cross-entropy 在标签已经表达完整目标时最直接；若任务要求 transitivity、d-separation 等结构一致性，模型可以提高逐样本 accuracy，却通过 shortcut 产生彼此矛盾的全局关系。一个受限分支把可验证的 graph rule 编译为独立 semantic loss，并动态调整其权重，使“标签拟合”和“结构违反”成为两个可观察 objective。规则 owner 提交 constraint，优化器负责权衡，held-out behavior test 才判断推理结构是否真的保留。

结构监督能揭示表面高分下的 collapse，也会引入错误规则、权重敏感性和 task-specific encoding。现有证据只覆盖 Gemma 270M 与合成的 transitivity/d-separation 任务，不能把这些规则升格为通用 causal reasoning。没有可靠结构规则时，应回退 cross-entropy、balanced slice、prediction-distribution audit 与独立行为测试，而不是用一个新的语义损失伪造普适性。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05438:end -->

### SFT 也需要显式 Distribution-drift Contract

标准 SFT 假设目标数据足以定义新行为，却可能在局部提升时破坏原能力。固定 KL reference 虽能限制漂移，但当 current model 已沿任务方向前进时，持续拉回同一个分布会制造长期 gradient conflict。一个离线折中先训练并冻结目标任务的 SFT reference；在每个 outer iteration，用 **current model 与该 frozen SFT reference** 的 probability 或 logit interpolation 构造 detached anchor，再在 inner loop 通过 distillation 近似投影到这个中间分布。变化的是 anchor 随 current model 移动，reference 本身并未被阶段性替换。

这把一次全局迁移拆成一系列局部 distribution update，并在论文假设下给出单次 KL bound；它不证明任意 optimizer、近似 inner-loop 或未测能力都获得全局 retention。系统必须绑定 frozen reference、interpolation space/系数、outer/inner step、distillation data 与回归切片；额外 reference forward 和多层循环换来更受控的步长，过强约束会减慢真正需要的能力迁移。Reference 已不再代表目标、inner projection 偏差不可控或任务很小且同分布时，应重新基准或回退普通 SFT，并用完整回归而不是训练 loss 判断能力是否保留。

<!-- source-family:SF-STABILIZING-LLM-SUPERVISED-FINE-TUNING-VIA-EXPLICIT-DISTRIBUTIONAL-CONTR -->

### SFT 的平均 Loss 不保证生成分布的 Diversity

population cross-entropy 约束不会自动转化为有限样本的 diversity：同一目标下，模型可能欠分散，也可能在局部过分散。SFT 验收应同时测 likelihood、样本覆盖、重复/模式坍缩和任务有效性，而不是用平均 loss 推导开放生成校准。<!-- source-family:SF-2026-ARXIV-2609-16454 -->

若部署会独立采样 \(N\) 次并用可判定的答案检查覆盖率，训练目标也可以对齐这份预算。设 \(p\) 是单次生成一条已知正确 completion 的概率，则至少命中一次的概率是 \(1-(1-p)^N\)。[Direct Coverage Optimization 的受限对照](https://arxiv.org/html/2502.07154v1#S5.SS1)最小化此概率的负对数：\(N=1\) 退回普通交叉熵；\(N>1\) 时，一条已常被采到的目标不再持续占用同样的梯度权重。这不是给置信度一条硬上限，也不代表样本越多越可取。作者的 Llama3-8B 数学实验中，高采样预算的收益与小预算不一致；若模型先写推理轨迹再给答案，还得估计多个轨迹对答案概率的贡献。覆盖率只问候选里有没有正确答案，实际选择器、相关采样、搜索成本与单次质量仍需另验。没有可靠验收或服务只容许一次生成时，普通交叉熵和单次回归仍是合理基线。<!-- source-family:SF-2025-ARXIV-2502-07154 -->

### Demonstration 的事实目标不能静默越过 Base Knowledge Boundary

SFT 常把一条完整答案视为监督目标；在任务知识已被 base model 稳定表达、答案又经过验证时，这是一条简单且高效的
行为迁移路径。约束变化发生在 target 包含 base policy 无法可靠回忆的事实时：token-level likelihood 仍会奖励模型
流畅复现答案，却没有告诉它“这个结论必须来自外部 evidence”或“取不到证据时应该拒绝”。训练 loss 下降于是可能
同时增加有用回答和无依据断言。

更稳健的数据合同先用冻结的 base policy、可追溯来源和受控 probe 区分三类目标：模型已有且可稳定回忆的知识、
只有给定 evidence 才可回答的知识，以及当前无法验证的目标。前两类分别训练 parametric recall 与 evidence-conditioned
回答，第三类训练 abstain/escalate；promotion 时再分别测 factual coverage、false refusal、unsupported claim 和
evidence sensitivity，而不是只看平均准确率。

这并不能让系统精确读出“模型内部知道什么”。行为 probe 受 prompt、sampling、checkpoint 和 evaluator 影响，过度
保守还会把知识边界估窄并制造 false refusal。高质量、稳定、低风险领域继续可以使用普通 SFT；知识快速变化或高风险
claim 则应优先保留 RAG/tool authority。Knowledge-aligned SFT 的作者实验只覆盖披露的 Qwen/OLMo、实体型事实任务与
其行为式知识估计，支持这条 failure mode 与分层数据合同，不证明可获得真实的参数知识全集。

<!-- source-family:SF-2026-ARXIV-2608-30987 -->

知识不足也不只有“完整细答”和“拒答”两个监督出口。对有可核层级的事实，可按当前base的多次生成一致性或给定候选的识别表现，选择较粗但仍有用的回答层级，再训练模型按支持程度表达；[一组受限粒度适配](https://arxiv.org/html/2611.21211v1#S3)据此增加中间选项，不把更细永远当更好。共识可稳定地错，识别提供的gold不证明能自行生成，地理层级补全还引入外部知识，不能称纯粹恢复原参数事实。验收须同时看正确性、信息量与拒答，且把超过参考精度的不可验证细节、parser失败及真实错误分开；单纯粗化可涨accuracy却丢效用。单seed英语任务中有模型偏好反退，first-sentence judge也不保证后文保真。全部采样/候选核验、层级/改写、训练及独立事实回归均费；层级、支持或效用不合时，保verified-answer/refusal SFT、可信检索和澄清，不以更短或一致答案认证模型真实知识边界。<!-- source-family:SF-2026-ARXIV-2611-21211 -->

若训练目标还要求“只在当前证据已足够时作答”，仅混合完整答案与拒答 examples，未必能教会模型何时切换。
可以把监督单位扩为同一道题的受控证据链：无支持、缺关键桥接事实、首次补齐所需事实、保留支持但追加冗余。
前两种视图监督拒答，后两种监督答案，并分别约束边界前后倾向；冗余不应改变答案则是另一个稳定性目标。
这种构造让答案内容、证据充分性和无关上下文敏感性得到有关系的监督，而不是从不同题目的平均准确率猜测边界。

这里的“首次足够”只相对于人工或自动构造的有限视图，不证明找到了所有可能证据子集中的最小充分集。
一种训练信号比较已知 gold answer prefix 与拒答 token 的 log-prob：它可用于离线 loss，却不能在未知答案的线上
请求中成为真实性判定器；对追加冗余后的 score 下降施加上界，也不等于保证生成答案的 identity 或语义不变。
前者学习何时允许回答，后者仍须另验 answer identity、正确性与 grounding；实际运行中的补检、拒答和升级由
[RAG 的 sufficiency gate](../part-07-agent/76-rag.md#relevance-不等于-sufficient-context)接手，不能让训练分数替代证据权威。

代价是构造与验证多视图、额外监督量以及过度拒答风险。自动删除桥接事实可能留下答案泄露，追加材料也可能
改变问题含义，因此训练和验收都要检查视图关系，并联合报告 raw QA、unsupported answer 与 false abstention。
证据状态稳定且单一、数据构造不可靠或增量收益很小时，普通 verified-answer/refusal SFT 仍是更简单的选择。
现有受限实验中，边界 flip 改善并未带来 activation、稳定性或 QA 的全面领先，且基线的监督视图与解码预算不等；
不能把这一监督设计写成已经证明更准确、更安全的通用方案。

<!-- source-family:SF-2026-ARXIV-2609-01687 -->


### 整体 Activation 相似不能证明内部能力未重排

用平均 representation similarity 比较 SFT 前后模型，在变化广泛且稠密时是便宜诊断；稀疏 latent 只在特定 task/layer 激活时，整体相似度会把局部迁移淹没。评测应沿 layer、task 和 latent support 保存差异，并将这些内部 sensor 与最终行为、可干预性分别报告；probe 只描述相关结构，不能宣布模型真实推理机制。

细粒度分析提高局部漂移可见性，却增加 probe 选择、多重比较和解释歧义，也可能把无害重参数化误判为能力改变。只关心最终结果或缺少可靠 intervention 时，行为回归仍是主 gate。`arXiv:2605.11426v1` 的 §3–§4 与 Conclusion/Limitations 只支持作者模型和任务上的 mechanistic observation，不证明相似 activation 意味着能力保留或 trace 忠实。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11426 -->

局部干预还可把“更新了什么”与“损伤了什么”分开检查：CoT-SFT后分别验长程检索与推理，再只把Q/K换回同源pre-SFT版本，让其余参数保留post-SFT，比较重新组合的行为。[受限hybrid模型对照](https://arxiv.org/html/2606.11052v1)支持路由投影与其他更新承担不同责任，却不证明旧Q/K精确恢复原routing或所有退化都由它造成；部分长度/模型修复反而更差，原SFT已提高的切片也可能被换回破坏，推理收益同样需回归。两checkpoint、层shape、投影集合和混合资产须共同登记，不能把它当原任一模型的无损补丁；SFT、诊断、转换与长程/数学双侧验收都计费。不具备兼容资产、质量或净费用不合时，保留原post-SFT/原base、较窄适配或可信replay，而不由平均activation相似或一个NIAH恢复点批准能力保持。<!-- source-family:SF-2026-ARXIV-2606-11052 -->

局部回滚也可以先按两种校准人口选择坐标，而不直接换回整套 Q/K：分别计算未知表达数据与下游任务数据的梯度平方重要性，在每层优先保留前者高、后者低的候选，再按它们的相对 SFT 位移选择需要恢复的层。[HCNR 的受限首版](https://arxiv.org/html/2511.12991v1)让这些坐标先回到同源原权重，其余坐标保留 SFT 值，随后以校准输入上的层 activation 差构造二次补偿，并只把补偿加回被恢复的坐标。因此最终产物不是原 base、原 SFT，也不一定让被选坐标仍等原值；它与训练中冻结 mask、投影未来梯度是不同干预。两份 checkpoint、校准标签/分割、层与 neuron 聚合、排序比例、实际恢复集合和矩阵处理共同定义这份混合资产，不能由 Fisher 名称宣称找到了唯一知识位置。

这个二次目标只约束给定输入的局部 activation，不保证未知表达和下游任务同时无损。原式把多个固定 task 坐标的单坐标逆 Hessian 补偿直接相加，并不普遍等于联合受限最优；相互耦合时需另有条件或实现依据，不能替作者补成精确算法。预训练收敛也不自动给出该校准 loss 的驻点，SFT 增量各向同性、经验 Fisher 与 Hessian 的对应、可逆性和零分母都须独立核验。首版 probe 可解码/转移不证明内在自知完好或退化只有表达原因；拒答 F1、未知与可答拒答率之差、任务准确率应分报，有限主表已有任务和部分拒答指标反退。128+128 个校准样本仍需前反向、双权重、统计/排序与矩阵内存/求逆，单 A800 的恢复时间不是在线每请求加速；标签制备、原训练、调参和双侧独立回归全计费。标签、矩阵或保持质量不合时，保留原 SFT/base、可信 replay、较窄更新或独立 adapter，不由少量恢复坐标和局部行为回升批准无损知识、精确最优或安全。
<!-- source-family:SF-2025-ARXIV-2511-12991 -->

如果希望在适配前就限制更新范围，可以先构造会改变最终答案的局部反事实，再选对该对照有贡献的组件作为允许更新集合。仅仅出现第一个不同 token 不够，它可能只是标点；改变某份固定解码的终答也仍是操作性判据，不证明找到了唯一推理原因。[CCA 的受限适配](https://arxiv.org/html/2512.16914v1#S3)用这种前置定位把允许改哪些组件、目标训练和原有能力回归分开，和事后把某些权重换回不是一回事。保同模板不同实例与真正模板持出两种身份，记录反事实与选点数据，不把组件百分比换算成参数百分比；有限实验冻结更多组件并非每项都优，旁侧策略仍可退。全部成对轨迹、定位、更新、选点及独立验证都付费；定位和外部回归不可靠时保原模型、普通受限 adapter 或可信 replay，不由局部影响认领唯一电路、全能力保持或安全。<!-- source-family:SF-2025-ARXIV-2512-16914 -->

“能修回多少loss”也不直接识别SFT遗忘的成因。保持post-SFT权重不变，只在参考文本上拟合输出bias与temperature，就可能恢复部分teacher-forced loss；[有限固定权重对照](https://arxiv.org/html/2610.42000v1#S3)还发现，没有特意植入这种全局偏差的随机权重损伤，也能被同类校准部分修复。因此，恢复幅度是所选修复族的可达性，不是原先损伤全由bias/temperature造成的因果份额。

该比较须冻结base/post-SFT、tokenizer/shared regular vocabulary、FIT/EVAL文档与patch身份；mask特殊/新增token后测的是条件词表loss，不是原full-vocabulary生成分布。对称recovered share可能为负或未定义，搜索触cap、缺temperature-only对照及单web shard限制解释；文档bootstrap也不含拟合变异。拟合、参考数据、双模型前向与下游生成回归均付费，未测引擎实速。校准或行为失配时保留原checkpoint/原输出层、可信replay与双侧验收，不把loss恢复批准成能力、事实或安全已恢复。
<!-- source-family:SF-2026-ARXIV-2610-42000 -->

## 本章在知识树中的位置

```text
pretrained checkpoint
+ instruction demonstrations
+ chat template / loss mask
+ full update or parameter-efficient parameterization
-> SFT objective and parameter update
-> instruction-following checkpoint
-> frozen deployment or preference optimization
```

本章把第 28 章的通用 next-token learner 转成可交互模型。第 30 章改变更新的参数化成本，第 31～34 章加入相对偏好，Part VII 再把 prompt、tool 与 workflow 组织成运行时协议。

## 从机制演进到系统设计

SFT 从完整 response 的统一 token loss 演进到有条件的 supervision allocation：syntax-complete block、under-modeled tail、shared-perception span 或 teacher/student aware span 都是在回答“哪些示范信号值得当前 update 消费”。样本选择器可以提出稀疏监督，但 objective 与最终能力回归仍拥有提交权。

更集中的梯度提高有效预算，却可能丢失 easy-sample regularization、放大 selector bias 或造成能力回退。选择器未校准、共享感知假设不成立或 tail 过窄时，应回到完整 response SFT；SFT 继续拥有行为模仿，偏好与长期 credit 交给后续分支。

## 自检问题

1. Pretraining 能续写文本为什么不等于稳定遵循指令？
2. SFT 与 Pretraining 为什么可以使用同一种 cross-entropy？
3. Response-only loss 中 prompt tokens 发挥什么作用？
4. Loss mask 错位会产生什么训练错误？
5. Chat template 为什么属于 checkpoint 接口？
6. 少量 SFT 数据有效为什么不是固定规模定律？
7. Synthetic demonstrations 会引入哪些新偏差？
8. Full SFT 与 LoRA 的 objective 有什么关系？
9. 为什么 SFT 不是可靠的动态知识管理方案？
10. 单目标 response 模仿为什么不直接编码相对偏好，它与监督比较标签有何区别？
11. Context distillation 与“让 teacher 生成一条新答案再做 SFT”有什么机制差别？
12. 为什么 teacher refresh cadence 属于可恢复训练状态，而不只是一个普通超参数？

## 小结

SFT 通过 demonstrations 和 loss mask，把 pretrained model 的开放续写分布收窄为目标交互行为。普通 response 模仿仍然执行 token-level maximum likelihood，数据 schema、角色协议与监督位置改变了模型被奖励的行为；本章的概率蒸馏、辅助目标与梯度路由则须保留各自的目标和更新定义，不能全部视为同一份 MLE。

SFT 可以显著改善指令遵循、格式和风格，也可能导致过拟合、遗忘或错误行为固化。订单验收因此要分账：能否按格式作答，是否正确处理新的库存与规则组合，资料不全时是否真的追问。这三项只验该任务，不替代安全、通用能力和 Serving 协议回归；所有适用门槛均通过才可交付冻结 checkpoint。如果目标不变但为多个任务保存整份更新太贵，[下一章 LoRA](30-lora.md)接手的是更新的表示与成本，不是再更换一次监督目标。

## Review notes

- `SF-2023-ARXIV-2312-10365` — [v1 §§4–6](https://arxiv.org/html/2312.10365v1#S4)，[Daily 2023-12-20](../../papers/2023/12/20/README.md)。只采 SFT 的实际计算支持变化；保 T3 计时与 OOM 口径的不一致、质量反侧和费用，未复现。
- W14 EAST：[v1 §2–4](https://arxiv.org/html/2503.23913v1) 只采用按题的答案簇熵与位置权重、答案正确性分责；保对照持平及采样成本，不采用默认指数或零熵处理。未复现。

- `SF-2025-ARXIV-2507-12856`：Daily 2025-07-19，[精确 v1 §3.1–3.3 / 式 3–10、§4.1 / Table 1](https://arxiv.org/html/2507.12856v1#S3)。只采用离线支持、回报下界与条件化归一化、以及行为近似／裁剪／额外似然的边界；不是精确 policy-improvement 证明或同解码预算结论。已写入并完成作者回读；独立写后待复核。

- `SF-2025-ARXIV-2507-07817` — [Daily 2025-07-12](../../papers/2025/07/12/README.md)，[精确 v1](https://arxiv.org/html/2507.07817v1#S2) §2 式 2、§4–5；2+1+2=5。只用分母与权重尺度的区别，不采固定最优权重或训练收益。 未复现。


- `SF-2026-ARXIV-2610-02179` — [Daily 2026-10-03](../../papers/2026/10/03/README.md) 补 10-02；[精确 v1](https://arxiv.org/html/2610.02179v1) §3–5、Table 1、Figures 2/4/5/7、§7，2+2+2=6。只采 loss 权重、当前梯度与共享 optimizer 历史的分账；保 matched state、回复 cap、词表尾部及各域变化，不授 SGD 普遍优势，未复现。

- `SF-2026-ARXIV-2609-34447` — [Daily 2026-09-30](../../papers/2026/09/30/README.md) 补窗 09-29；[精确 v1](https://arxiv.org/html/2609.34447v1) §3.1/§4.1/Eq.15–16/Appendix A/§5，2+1+3=6。仅采完整当前学生分布下的固定 prefix 无偏补尾，保截断、方差、全词表工程成本与主要实验未跑 full-vocab 的边界；未核实现或复现。

- `SF-2025-ARXIV-2512-15323`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1 §3–4、R52。MVTec15类、共享冻结encoder、类条件读出、1→4 bank伴随总容量增，保饱和及剩余遗忘/资源耗尽未闭；完整时费未披，未复现。

- `SF-2025-ARXIV-2512-15647`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1 §3–4/T3–6、R51。仅同SLC/总预算的soft-hard-soft局部差额；保300epoch、三run、换FADRM混杂与理论假设，完整硬件/时费未披，未复现。

- `SF-2026-ARXIV-2611-21211` — Daily2026-11-18补Nov17；[exact-v1](https://arxiv.org/html/2611.21211v1) §3/5/Limitations/F1，标准5/R26必要，粒度支持与监督出口差额深入。保共识非truth、识别/geo外部输入、单seed/Gemma反退/firstsentence标签与全采样训练费。R28精确PRE后窄写；未核代码/运行复现，selfread/sole POST以后到事实为准。

- Daily2025-07-12 / 07778，2+1+2=5；writer消费same sole R24实际必要原证，具体测试熵适配之外，source训练task relation再用target预测一致性更新差额深入；§13完整稿/R42 PRE通过。正文保局部条件、关键反侧和全部费用，未核实现/复现；actualPOST只以后到本日REVIEW为准。

- `SF-2025-ARXIV-2507-05362` — Daily2025-07-10/Jul09BJT，exact-v1 §3–4/Fig3–5/§6及SM设置，2+1+2=5；仅同training-token下算法最优/局部可学/任意重复三分差额深入。保synthetic/custom tokenizer、FP16/A100或4090与DR/RR反侧、confidence非因果及全部训练生成费，未核代码/复现。PRE/SAVE/selfread/actualPOST依本日实际后到记录。

- `SF-2025-ARXIV-2512-15267`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1Methods/Eq1–7/Alg1/Experiments/T1–5/A–B，writer§35；仅activation frequency选hidden-v-output retention gap深入。保冻结ConvMixer/ImageNet32²features、逐task2000ep/1000或10kneurons/K1或10/五split、validationtune/report与n/k口径异、BWT-.1828→-.1234及HWprecision/batch/lr/CI/wall ND，全费，未核代码复现；PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15489`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§2–4/T1–7/A–B必要层§36；仅length-stage/parallelism×mode支持gap深入，保Qwen3-8/30BA3B/AdamW2e-4/b2048/packing、16→128K/TP4 CP2→8 EMP4→8、T7合255234/559802≈2.19单位/HW未披、mediumTIR AIME25差5.63pp/base decode异及preRL非公开RLartifact；precisionCI/全费ND，未核代码/复现，PRE/SAVE/自读/POST以后到实际。

- `SF-2025-ARXIV-2512-04748` — Daily2025-12-06补Dec05；R114 exact-v1§3–6/E1–3/T2–4标准充分层复用，2+1+2=5；仅全test人口entropy软prefix-v在线单样本/heldout支持gap深入。保冻结非行为保持、L20/20epoch生成反传/每步KV、T4 sample-specific远弱整test、长prefix反退/几何非因果与全费；未核理论全附件/代码复现，不授零训练/零时延。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2025-ARXIV-2512-05105` — Daily2025-12-06补Dec05；R103 exact-v1§3–5/E1–7/Alg1/T1标准充分层复用，2+1+2=5；仅samebase正误上下文teacher-v-barestudent全词表离线蒸馏gap深入。保GT/格式筛选、950留256-vGRPO2000支持/预算、AIME30题与百分点非普适显著、Alg1索引不拼及全费；未核代码/图像素复现，不授无外部监督。完整PRE/实际SAVE/selfread/solePOST以后到层。

- `SF-2025-ARXIV-2512-04753` — Daily2025-12-06补Dec05；R72 exact-v1§3–5/E1–5/T1–4/A1/A5–8标准充分必要层复用，2+2+2=6；仅局部edit→完整AR行为巩固与参照/保持gap深入。保target-guided CoT非无监督、reference-v-old未齐/不拼GRPO exactrecipe、locality/CoQA/DROP反退、100-v15steps和完整制数/训练全费；不授严格trustregion或无损，未核全部图/代码复现。完整PRE/实际SAVE/selfread/solePOST以后到层。

- `SF-2025-ARXIV-2512-04545` — Daily2025-12-06补Dec05；R59 exact-v1 III–VI/E3–11/Alg1/TII–V标准充分层复用，2+1+2=5；仅free-text-v-triples消费者与当前loss重要参数三checkpoint融合gap深入。保Eq5尺度不擅修/非真值保护、sum1非凸保证、GPT2弱FT/旧编辑QA非base一般保持、原8.4%/64.2%定位算术已核相合及全费；不授无忘，未核代码复现。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2026-ARXIV-2607-11020` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 S2–6/S9及S7.2–3标准必要/顺序写入关键反侧；仅recitation/use、局部statement迹/行为可达与capability分责，保人工Qwen族、same-step非same-cost、调LR/censor、100write事后scope、crossed流也伤inprompt、logp非完整存储及frozenteacher保能力非永久旧fact。未核代码/复现，真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。
- SF-2025-ARXIV-2511-17161 — Daily2025-11-25补Nov24；2+1+2=5，R19及作者v1§4.2.4/5.1–5.3/T4必要，仅本地文体目标跨SFT/偏好阶段回归差额深入。保H100多节点ZeRO3/3epoch/b128/response-only、40K ORPO/teacher来源与预算非单因、PLCC/IFEval混杂及CPT全称反例；未核数据/运行，不授<100普遍阈值或算法赢家。完整PRE/POST仅本日实际层。

- `SF-2026-ARXIV-2607-04726` — Daily07-08补Jul07，[exact-v1](https://arxiv.org/html/2607.04726v1#S2) §2/3/4及render audit，2+1+2=5；仅observable target等价类，保rewrite非全像素等同、both-executable选择人口/unannotatedpie全量反退、canonicalhist分报与全费。root实际必要/owner/完整PRE已通过，授权局部保存，实际POST以后到记录为准；未核代码或复现。

- `SF-2025-ARXIV-2511-15633` — Socrates，Daily2025-11-21补Nov20；§274/R260事前2+2+2=6，§277 exact-v1 S3–6/式1–21/T1、B.1/D/E必要，仅原层次virtualanchor/旧统计、新H聚合→sharedTP的消费者与保护域gap深入。保GPT树非真值、新H改oldinput/近似nullspace只固定X与真实delta、AdamW/decay、softcone/分数融合、CIFAR反侧/种子域、delta默认冲突与全费，不采无忘强中心/完整recipe/净速。未核全附件/像素/代码或复现，真实PRE/SAVE/fullselfread/same sole actualPOST以后到为准。

- `SF-2026-ARXIV-2607-04510` — Daily2026-07-08补Jul07；2+2+2=6，相称必要经root独核后仅本段具体差额深入；采用域与反证/费用见正文及本日SUP，不授普遍保证，未核实现/复现。root已核唯一owner、完整PRE并授此窄位，实际POST仅本日REVIEW后到事实。

- `SF-2026-ARXIV-2607-04574` — Daily2026-07-08补Jul07，exact-v1 §2–4/Algorithm1/Table1/C，2+2+2=6；仅trajectory-uniform与fixed-support拒绝的长度权重、teacher生成/保留两费用轴差额。保单轮三任务、K/过滤/预算反侧及全费，不采普遍替RL，未核代码/复现。root已核必要/唯一owner/PRE并授窄位，实际POST以本日REVIEW后到事实为准。

- `SF-2026-ARXIV-2607-04751` — Daily2026-07-08补Jul07；exact-v1 §3/Algorithm1、§5及§4.1必要前提，仅proximal概率目标/固定behavior与有限重用分支；不采全局单调、全参数界或零全费，未核代码/复现。

- `SF-2025-ARXIV-2511-15375` — Socrates，Daily2025-11-21补Nov20；§234事前2+2+2=6，exact-v1 S3–5/式1–13/Alg1/T1–2与B/C实际标准必要，§235。仅当前任务二阶矩-v有符号mean/RMS选参→任务内固定top-k mask的具体gap深入；保empirical非旧Fisher/非完整Newton、rawmask非Adam最终delta、单seed/顺序/epoch/LoRA预算与分项反退、retention两切片非全能力、全部选参训练费用。不采完整recipe/无遗忘/历史原数据等价或净速；未核全图像素/D全部分析、源码或复现，完整PRE/真实SAVE/全段自读/same sole实际POST只依后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-16016` — Avicenna，Daily2025-11-22补Nov21BJT；§239事前2+2+2=6，S3.1/S4–7/T1–2、A1.1–3、A2说明、C1–4/A4必要，Fig3原PNG实际完整view。§243具体graph/GT/训练部署consumer依赖深入，仅可错算法图+观测/名字→监督GT图→相同角色部署输入的融合接口；保同GT新sample非跨图/外部线索实际利用未独证、遗漏变量marginal结构/边类型未闭、SFT非Bayesian/sufficientstat证明、部分反退/judge解析与全费。GT非部署输入，mask/4bit均原可选不补实际recipe；未核全部图/外部code/实跑，完整PRE/SAVE/fullselfread/same sole actualPOST依真实后到。

- `SF-2025-ARXIV-2511-15276` — Socrates，Daily2025-11-21补Nov20；§210事前2+1+2=5，exact-v1 S3–6/式1–6/Alg1/T1–2、B2/3/6/7/12标准必要，§212/213；当前官方对象29e8786的BN初始化/shrink/forward/caller所列域实读，仅target memory稀疏参数更新与推理统计分责gap深入。保confidence/几何proxy、variance印式/刷新clock及current alias/scale不齐、质量反退/平均非tail与全memory/stat/反传费；不采完整snapshot recipe、LN泛化/实时隐私或通用净省。项目页无日期不授早public，未读全部附件/像素/完整源码或运行复现；完整PRE/SAVE/fullselfread/same sole实际POST仅本日后到真实层，不预I/DAY。

- `SF-2026-ARXIV-2611-08453` — Daily2026-11-07/Nov06；精确 v1，采用 TRAINING 对应必要证据与独立 reviewer nov07_arxiv_system 亲核的完整 PRE-C，仅本 TRAIN-SFT 最小差额深入。正文保原有限条件、关键反侧、完整成本与回退；未核实现/复现，不授普遍保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者实际 POST。

- `SF-2025-ARXIV-2511-15164` — Socrates，Daily2025-11-21补Nov20；原2+1+2=5，exact-v1 S3–6/式1–17/Alg1/T1–4与S2a实施必要，仅每tensor checkpoint位移cap/Bernoulli启用+replay更新gap深入。保曲率/非凸反向反例、分块-v全局/当前grad含replay口径、期望非无偏、LoRA坐标/旧checkpoint非全局最优、分项反退/FAA加权/力度混杂与buffer增长/全部费用，不采完整recipe或准确旧梯度保证。未看全部曲线/分布图像素、源码或复现；完整PRE/SAVE/fullselfread/same sole实际POST仅本日真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-15848` — Avicenna，Daily2025-11-22补Nov21BJT；§180/R167事前2+2+2=6，exact-v1 S2–7/Eq1–8/T1–3实际标准必要、Fig3原SVG实际渲染核PassK/LLMjudge与迭代交接。仅采声学任务自采链→按明确条件筛→混text SFT/续audio-text RL→下一轮的监督形成/消费差额，原narrative/Eq索引和reward绑定未补唯一recipe；保judge非声学真值、同信息对照/退步、format与难度代理、Realtime分支及全部费用。未听全音频/读源码/全部plot像素或复现，v2不回填；完整PRE/SAVE/fullselfread/same sole实际POST以后到为准。

- `SF-2025-ARXIV-2511-16518` — Daily2025-11-22补Nov21；exact-v1，2+2+2=6；sole R86实际§2–4/T1/§5.3/T7/§5.2/T6/§6与评价定义必要层完整采用，writer另核S4.p1/四stage与S5.SS3.p1。仅双域非对称迁移/阶段recipe与保留gap深入，保2508-v-2505、joint loss-token有限匹配、其它预算未齐和实际controller/安全隔离。HF created/commit非早public，R83日期权限复用；未核全29任务/图视频/代码或复现。

- `SF-2026-ARXIV-2607-02502` — Daily2026-07-04补Jul03，2+2+2=6；复用root R79唯一必要/日期，作者仅privileged-vreference分歧提出系数→normalized detached几何target的producer差额深入。保EMAref≠当前student梯度不简缩、correctrollout筛选/oracle费/OOD非leak因果与全费；未遍proof/代码或复现，不授全部推理保真/泄漏消除。root R87完整PRE授指定单段/注；作者真实SAVE/fullselfread后待root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-01690` — Daily2026-07-04补Jul03；exact-v1 §3–5/T1，2+1+2=5，仅冻结meta-gradient-editor作为后续documentSFT的epistemic-frame消费接口具体gap深入。保knownfiction资格/teacher权限、base/frame/rank/innerLR、单editorCI/有限judge与所有外内环费；不授belief truth/普遍长程安全/无遗忘，未核代码/复现。完整PRE由root核准，SAVE/selfread/唯一actualPOST以后到本日事实。

- `SF-2026-ARXIV-2606-27731` — Daily2026-06-30补Jun29；exact-v1 §3–4/T1–7与必要C3，2+1+2=5；sole R25首次必要/作者采用，仅conditional numeric-MMD+residual Laplacian gap深入。保tokenizer10/1000、非全串语义/校准、arithmetic/clock/GCE反侧、3计时非qualityseed/显存及全费；未采新理论/全B/全C，未核代码复现，PRE/actualPOST依本日REVIEW。

- `SF-2025-ARXIV-2511-11009` — Maxwell，Daily2025-11-18补Nov17；DART exact-v1 §3.2–3.4/Alg1/4.2–4.3/T5–8/§5/T9/§6必要，2+1+2=5，仅fixedclean teacher-v两条件student/理论边界gap深入，原P/联合日/current复用。保teacher真实误差条件/近似与knownattack明示、冻结非student梯度独立、打印式12/13-v16未闭、transductivetarget/pseudo-vGT、Homeclean/DomainNet反侧、HW/precision/全费未披；不认证完整recipe、全攻击鲁棒/零费实时。未读全T1–4/曲线像素/源码或复现，全文PRE/SAVE/fullselfread/sole实际POST只以后到真实层计，不spawn/改任务设置。

- `SF-2026-ARXIV-2606-26918` — Daily2026-06-27补Jun26；readerA batch6精确v1首次标准必要并定点核ratio反侧，原2+2+2=6不变；作者只任务改变资格/相对目标实际差额深入。保人工诊断-v-自动negative、相对而非绝对抑制、旧负adv非counterfactual reward、有限三run及全费，不授语义真值/全Transformer因果或通用安全。readerA实际owner/完整稿一次通过后保存；未核代码/复现，实际POST见本日后到记录，不预DAY。

- SF-2026-ARXIV-2606-26935 — Daily2026-06-27补Jun26；readerB B18 exact-v1必要§3–6/相关A–D，原2+2+3=7，仅随机终action监督频率×同checkpoint decode条件识别。保direct非内部无推理、attention/hidden梯度非参数credit、prompt仍间接更新、RL改支持非无偏、k口径与同费对照未闭/全费，未核代码/复现。actualowner/完整段独核通过，实际POST以后到层为准。

- `SF-2025-ARXIV-2511-10942` — Maxwell，Daily2025-11-18补Nov17；[HCD exact-v1](https://arxiv.org/html/2511.10942v1)Method/Experiment/Supp优化Alg1/设置/表1–16必要，2+1+2=5；仅student-conditioned多子logit监督producer-v单student部署gap深入。保target detach/mapper更新未闭、hingecos≤.5非正交/相同softmax零罚反例、共同logit尺度混杂、RSD/LDRLD反侧与8×3090额外时费/峰值，全teacher/多stage/子头/搜索回归计费；不采正交语义分解/完整recipe或净省。未核实现/像素/实训；全文PRE/窄SAVE/fullselfread/same sole actualPOST只依本日后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-10948` — Maxwell，Daily2025-11-18补Nov17；[DEFT-LLM exact-v1](https://arxiv.org/html/2511.10948v1)§III-C/D、§IV全部/表II–IV及AppC/E/F/G必要，2+1+2=5；仅prefix隐藏态辅助头-v生成label/rationale监督消费者gap深入。保规则理由/GT结论非独立faithfulness或真实情绪、DFME两test明示保留不虚称泄漏、阈值全数据统计非独立校准、CASME3反退/seed42与全专家预训/主训/解析回归费用；不授概率校准/无泄漏/普遍泛化。未核代码/图像素或实训复现；完整PRE、真实SAVE/fullselfread与same sole磁盘POST依本日后到实际层，不预I/DAY。

- `SF-2025-ARXIV-2511-10210` — Daily2025-11-15补Nov14；exact-v1 GP/Alg1/训练与推理/T1–2/A/B/E/F必要，2+2+2=6，owner从初步LoRA窄校为TRAIN-SFT。仅训练参考surrogate/提名真实重查与部署仍target的接口差额深入；保OR-v-同时近、variance/std/聚合/percentile预算未闭、top5logprobs与词表支持、AGNews/OBQA/DS均值反退、tracemalloc/搜索和全三支费用。currentv3只定点核筛样/方差/1stpercentile依赖仍未修，不采严格1.38%预算或通用性能。未核图像素/代码或复现；实际PRE/SAVE/fullselfread/same sole POST只本日canonical实际层。

- `SF-2025-ARXIV-2511-09865` — Daily2025-11-15补Nov14；exact-v1 §2–3/Alg1/T1–3/A必要，2+2+2=6，仅成功prefix的hint/nohint局部token候选重权consumer差额深入。保精确posterior-v-输入拼接、产品ratio-v-单token目标/过滤与detach未闭、A100/MATH/avg32及任务/n反退和全费，不采完整无偏recipe、faithfulness或免费singleforward；未核代码/图像素或复现。实际PRE/SAVE/POST只本日canonical/same sole实际层。

- `SF-2025-ARXIV-2511-09926` — Daily2025-11-15补Nov14；exact-v1 Methodologies/主要评价与Implementationdetails必要，2+1+2=5，仅当前样本old/newencoder双读map→旧类Gaussian两阶矩consumer差额深入。保normalized坐标/旧类外推、非线性MC非精确Gaussian、KD符号/MLP配置未闭、ViTB16/LoRAr4/线性反退/ADE新预算与全费，不采完整recipe/无遗忘/隐私或普遍近joint。未核NTK全proof/图像素/代码或复现；实际PRE/SAVE/POST只本日canonical/same sole实际层。

- `SF-2025-ARXIV-2511-09286` — Daily2025-11-14补Nov13；exact-v1§3–5/T1–8，2+1+2=5，R15首次必要消费，CLIP多prompt/in-domain教师logit-v-feature双接口差额深入。保logit非概率混合、Eq7对齐未闭不补recipe、CIFAR240epochs/四trial-v-MLKD480、ImageNet有限/强基线与攻击反侧及全费；不采普遍risk定理/鲁棒或teacher免费，未核代码/复现。PRE/双anchor/SAVE/fullselfread/solePOST仅实际后到层。

- `SF-2025-ARXIV-2511-07998` — Daily2025-11-13补Nov12，exact-v1 §3–6/式1–4/Tables2–5/AppB，2+1+2=5；生成/修复两监督接口gap深入。仅原错误/结构化反馈与最终正确query分责；保partial CoT与最终target兼容、null误报/无报错alignment错、第二阶段raw logprob差非标准DPO、WTQ/WebQ/TabFact仍落后及全部teacher/5selfconsistency/最多3纠错/两阶段费用。2A10040G/fp16/LoRA，未核代码/完整图内prompt或复现；完整PRE/精确位/SAVE/fullselfread/唯一sole实际POST只据本日后到事实，不预签。

- `SF-2025-ARXIV-2511-04847` — Daily2025-11-11补Nov10；[GTTA exact-v1](https://arxiv.org/html/2511.04847v1)§3–5/A1/A4–5必要，2+2+2=6，仅末hidden临时δ/词表bias与预探索规则分责。保reset跨度、非因果/真实探索权限、7M预费、任务/Hybrid反退、定制τbench/3%为开销及全费；未核实现/完整prompt或复现。真实PRE/SAVE/fullselfread/same solePOST只本日canonical后到，不预日级。

- `SF-2026-ARXIV-2606-25034` — jun26-a，Daily2026-06-26补Jun25；exact-v1 §2.1/T1/3.1–3.3.2/Eq1–5、4、5.1–2/T2–3、5.5/T6–9、8/B3必要，原2+1+2=5；只model-specific confusion候选/multiimageCE输入人口。保TFclose非校准真负、阈值/刷新/总budget未闭、C2M/PAT非单因素、binary改编非原jailbreakASR、BLINK/ProGuard/旧能力反侧与全费；未核code/像素/复现或整套RLrecipe，不授生产无损与安全。root R81实际owner/原稿PRE并授本窄位，实际SAVE与完整新增/两肩/本注自读后交指定唯一非writer actualPOST，不预I。

- `SF-2026-ARXIV-2606-25319` — jun26-a，Daily2026-06-26补Jun25；exact-v1 Sx2–4/Alg1/T1–5及Sx5–6必要，2+1+2=5。只siblings trajectory gate/positive target分责；保fullimage共读、region监督非零监督、HR8K反侧/表文数值差和异硬件全费，未核code/像素或运行；root R71实际owner/逐字PRE并授本窄位，实际SAVE、完整新增/两肩/本注自读后交root唯一POST，不预I。

- `SF-2026-ARXIV-2606-25964` — jun26-a，Daily2026-06-26补Jun25；2+1+2=5；exact-v1 §3–7.2/Eq1–12/T1、AppB–E/I/J；仅cold-start stopping与downstream RL资格，保teacher特权/off-policy/kept-microbatch、test-checkpoint选择/三seed范围、entropy非因果、hardware口径未闭及全部费用；不采无标签、纯binary reward或静态click到Agent安全外推，未核代码或复现。root R57实际owner/PRE并授本窄位；实际SAVE、完整新增/两肩/本注自读后交root唯一POST，不预授I。

- `SF-2026-ARXIV-2611-00852` — Daily2026-11-04窗Nov03，2+2+2=6；[APD exact-v1](https://arxiv.org/html/2611.00852v1#S4)由root R302唯一首次必要实读§3–6核心/9格控制与tau/constantgate反侧、限制、A固定prefix梯度和C1–2预算，本人仅消费完整Source与PRE，不第二Methods。只信息不对称下局部KL信号与后继prefix曝光双轴，不采BioASQ领域发现、不同最优点/永远学不会或teacher真值；stopgrad门同时改变sampling与loss不冒纯student occupancy。保64随机keycode受控任务、两8B/单seed42与document人口/LM生成QA/调tau/统计阈值、部分显著/更长训练边界、短输出非同输出费用及双engine驻留/完整QA制备、teacher采样、训练与回归费。root未全prompts/附榜/源码或复现，本人不冒已读；root实际owner/三句窄PRE后，nov04_admission_calibration只在15912完整原段末追加三句、保旧字/marker，另唯一SF与本人注真实SAVE，完整改段、直接两肩与本人注已自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-01245` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+2+2=6。本人首次必要实读[BayesianTeacher exact-v1](https://arxiv.org/html/2611.01245v1)§2–4/Eq1–2、§5.3–5.5/T3–4、§7、C6/D7/I1–2，slice30-01245原件；仅query/belief/readout可教性与程序状态摘要监督，非内部Bayesian因果或通用迁移。保精确teacher反退、scratch非每任务必要、Word记账丢secret满预算、greedy EIG非终局utility、test参与早期格式/teacher超参选择、单backbone/trainseed及全部合成/teacher/额外token/训练与评价费用；未核全任务附件、代码或复现。root实际owner/完整原稿窄PRE通过，本人仅按指定单段+唯一marker/本人注真实SAVE；完整新增、直接两肩与本人注已自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-01987` — nov04_admission_calibration，Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.01987v1) §3.2–4机制、§5–6匹配控制/反侧/费用、A2–5关键接口及B校准/698pair信息状态诊断必要，2+2+2=6。仅同prefix下事实可恢复-v-教师已知与同action双view分责；保S仅遮新增overlay且变指令、selector/参考judge依赖、固定校准漂移、utility分类条件CI、训练seed/GPU型号/precision未披与32probe/双评分等全费。未核全部主表/图/提示、代码或复现。root实际owner/原稿PRE后本人仅授位真实SAVE，完整新增/直接两肩/本人注自读、限定diffcheck；实际POST待root，不预I。

- `SF-2026-ARXIV-2611-01965` — nov04_admission_calibration，Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.01965v1) §3–5核心/§6控制反侧、A冻结与参数拉回、B兼容恒等完整proof/D闭式bargain必要proof/H真实更新诊断/I配置与J统计说明必要，2+1+3=6。仅同prefix正分布/对齐词表下Fisher伪逆耦合与局部共同方向，不授共享参数/AdamW/有限步或全序列单调；保H2预测符号准确率非双下降人口、RKL局部反侧、六run保mode未闭训练重复/显著性、总updates/小时未披及全词表/长rollout等费用。未核全部榜/图与无关证明、代码或复现。root实际owner/伪逆限定PRE后本人仅授位真实SAVE，完整新增/直接两肩/本人注自读、限定diffcheck；实际POST待root，不预I。

- SF-2025-ARXIV-2511-03149 — Faraday，Daily2025-11-07补Nov06；exact-v1 Methodology/Eq1–11、Setup/T1–4/Discussion/Conclusion及Supplement T5/Hyperparameters必要，2+1+2=5，TRAIN-SFT具体gap加深。仅预测辅助监督/下游head与历史horizon可见条件分责；保冻结encoder非全冻结、前30%目标域bank、gate/psi反退、逐dataset择优及全费，不采完整广播/归一recipe、通用zero-shot/no-harm/校准或预警保证。未核图像素/源码/复现；sole完整PRE/root精确位/实际SAVE/fullselfread/同sole POST仅本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2611-03133` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+1+2=5。本人首次必要exact-v1 §3–5/式1–4、T1主结果/§7.1–2/T2/§9、AppA训练/目标/恢复，slice23-03133原件；仅teacher对student访问prefix的条件恢复准备与原OPD分工。保clean能力可退、恢复终答非token校准、同长度source未隔离、AIME25兼monitor与无多seedCI、sampled-k1非exactfullKL、全部采样/适配/OPD及验证费。未来L截prefix非一般stoppingtime，辅助flatstudent/break-even论证隔离，不推倒matchedteacher控制；未全迭代/所有附表/代码或复现。root具体PRE采纳后按授权单段及本人注实际SAVE；完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-02093` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+1+3=6。本人首次必要exact-v1 §3–5/Eq1–11/T1–4、A1–2/A4/A6、C1及D1–2，slice17-02093原件；仅sampled token/rest BCE去额外softmax置信抑制及相应控制，保非full-FKL/非无偏sequence-RKL、教师依赖/逐任务反退、初始化scale而非全程等norm、AIME24兼选点、PowerOPD两recipe非全等费、概率FP32保护与完整费用。未核代码/全附件/复现，不授teacher真值、parameter梯度界或生产净省费。root具体PRE采纳后按授权单段及本人注实际SAVE；完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-02044` — Curie，Daily2025-11-06补Nov05；sole R97首次必要实际采用，exact-v1 §3–7/T1–6、A2/T7–11/A3必要域，2+1+2=5。只取辅助解释CE的词汇/label/长度与额外target归因分责；保shuffle词池非逐句打乱、ensemble非真值、域反退、entropy/范数非内部因果及全部费用。不授所有解释无用/唯一噪声正则或完整recipe；未核权重干预、代码/像素或训练复现。PRE/真实SAVE/fullselfread/sole POST仅本日canonical后到实际层。

- `SF-2025-ARXIV-2510-27462` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27462v1) §3/4完整推导与Alg1实际读，R101 §3–6/B–D必要/直接反侧复用，2+1+3=6，独立gradient方向微扰→tokenloss差→位置重权consumer差额深入。保有限epsilon/softmax不无偏、KL与tau资格、scalar-v-gradient covariance/随机alpha未闭、OOD反退和全部反传/search费，不采严格variance匹配/全局最优/完整recipe。未核代码/像素/训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2511-02626` — Curie，Daily2025-11-06补Nov05；exact-v1 §3–7/T1–3、A1–2/B/D/F/G1–2首次必要sole R52，2+1+2=5，仅type内熟悉支持与末段已暴露样本/新事实获取分账差额深入。保known非知识oracle、retainEM非全部幻觉/擦除、人口/token混杂、attention非唯一因果、5%/20%原图注冲突及全部费用；不采通用比例/完整recipe或无遗忘，未核代码/全像素/复现。完整PRE/实际SAVE/完整自读/solePOST依本日canonical后到真实层。


- `SF-2026-ARXIV-2610-40998` — Daily2026-11-03，2+2+3=7；exact-v1必要Source及R77 actualowner独核；仅reference-greedy方向的训练hook/部署移除，非occupancy修正，保搜索/质量反侧与全费用。root原双锚≤2段+本人note后SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2026-ARXIV-2611-02710` — Daily2026-11-04窗Nov03，2+1+2=5；[exact-v1](https://arxiv.org/html/2611.02710v1) §2/3.1/3.3–3.5/A1–2/B首次必要由root R54实际读，作者消费后只另作actualowner，R58授IG00425后/概率门09195前窄位后真实SAVE。只相对gold/foil读口提出后见lossmask，保条件共模/foil与tokenization未核/σ假设、isolateddip/非steptruth、context后续梯度/非在线停止oracle和全费。未核artifact/复现，不授坏监督零影响/免费正确推理；实际POST见本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-38391` — Daily2026-10-31/Oct30，2+1+2=5；root R35实际读exact-v1采用核心/评价/关键反侧与当窗公开/notice，作者复用有效必要，当前完整actualowner/双侧已亲读，只所报缺口深入。正文保人口/未证项、全部成本与旧分支，不授通用安全/质量/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-42000` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.42000v1)§2–5/Serving说明，2+1+2=5，具体修复≠成因缺口深入。sole reader R14 Source/R25 actualowner通过，root授QK恢复后/Scaffold前两段及本注。保固定weights、shared-vocabulary条件loss/随机损伤反例/有限参考与全费，不采真实生成或引擎速度。未核代码或复现；actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-41147` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41147v1)必要核心/评价/直接反侧，2+1+2=5，具体差额加深。sole reader R11 Source/R17 actualowner通过，root仅授指定双锚两段及本注。只采同基座activation fingerprint→一次生成gated RSN，非LoRA；gate/域反退与全费；未核代码或复现，实际POST另据本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-37937` — Daily2026-10-31/Oct30，原2+1+2=5；root实际读exact-v1 §3/4setup/5消融限制与seed说明及uniquev1/notice/Fri30组，作者复用该必要域，不冒称同附件亲读。仅shared random prototype外部对齐分支，非免alignment/JL485保证/LLM推广；反侧、重复人口/冲突范围与全费近正文，未核实现/复现。按root窄授真实保存并完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38154` — Daily2026-10-31/Oct30，原2+1+2=5；root实际读exact-v1 §2–3/5限制/B4/C及uniquev1/notice/Fri30组，作者复用该必要域，不冒称同附件亲读。仅reference-mask target与fullref anchor分责，有限统计/插件weight、Avg12/预算反侧近正文，未核实现/复现。依root双锚窄授真实保存并完整新增/直接双侧/本人注自读，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37683` — `oct31_daily_author`，Daily2026-10-31窗Oct30；先比旧2609.01217v1§3.1，确认新thesis Ch3§3/Ch5§3.2梯度聚合差额，Ch4/7必要配置/反侧由作者与root实际补齐。只TIES/DARE per-template更新、ranklocal近似与local/globalvariance分责；TIES λ≠DARE rescale、size×LoRA/调参/compute混杂保留，旧PPCL/CoIN不重计。BF16/H1001或4卡、48train/11unseen短标签不授开放生成/普遍LoRA因果；真实SAVE与完整双侧自读后送root一次实际POST，未核实现/复现，不预DAY。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24021`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 Method/Eq5–11/Alg1/主评价及AppB，R85必要；仅接受事件控制整位置distillation权重/occupancy分责，保TAR严格单调缺条件的margin/零权反例、teacher/同源judge和全费用，不采原理论保证/精确specdecode/普遍净速；v2改SelecTKD/VLM不倒填首版，未核全部图像素/代码/复现。完整PRE/实际SAVE/自读/唯一POST按本日后到层。

- `SF-2025-ARXIV-2510-26183` — Daily2025-11-01补Oct31；exact-v1 §1–6/Limitations/Eq1/T1–3/A1，2+1+2=5，文档classifier反馈到nexttoken分布标尺/最终校准器分责具体gap深入。保base同时改指数与log、fixed参数非detach、负content可见/仅tag监督、exactmatch/坏XML人口、ID覆盖与OOD低覆盖/边际反侧及反复CNN训练全费；不授SDM既有全部定理/任意域风险。未核代码/图像素/复现，必要/PRE/SAVE/POST只本日唯一reader实际层。

- `SF-2026-ARXIV-2610-36734` — Daily2026-10-29，2+2+2=6，复用R67首次必要，作者核§4/4.1采用域与continual/FedGTEA/事实编辑actualowner及完整肩部。主CL Oct28new628+唯一v1/无notice；训练writer/closedbook模型非RAG，权威退休/Ignore资格/heldoutprobe本事件分责，保LoRA/locality反侧和probe前向未入token罚/全费。root授12927marker后两段+本注，SAVE/selfread待actualPOST；未核实现/复现。 后到行政同步：root R74 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-24208`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3–5/AppA/D，R35必要层；仅词表锚坐标桥及Gram资格，数学核查为项目推导，不采全语义保持或完整执行recipe。当前v2改配对/基与目标，不能倒填v1。未核代码/复现；实际SAVE/自读/POST据本日记录，不预签。

- `SF-2025-ARXIV-2510-26683` — Daily2025-11-01补Oct31；Evontree exact-v1 §3/4.1–4.7/T2–6，2+1+2=5，关系闭包提名低确认监督人口具体gap深入。仅采一般LLM自训练producer/真值分责，不引入医疗应用路线或采无外部先验/真实知识增长；保自身binary校准、闭三角共错、explicit/mixed与旧能力安全反退、15root/两8B有限域和全费。未核图像素/代码或复现，必要/PRE/SAVE/POST只据本日唯一reader实际层。

- `SF-2026-ARXIV-2606-25442` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25442v1)§2–5/Eq3–8/T1/B.2–3，2+1+2=5，safety差额深入。仅policyconditioned-response gap选instruction与同prefix目标分责，保EMA/top256、非truth/非动态重筛证明、singleturn/benign效用反退与全费，不采硬安全/法律合规或通用低费；未核代码/复现。root R47首次必要Source/actualowner/逐字PRE通过并授指定单段与本人note，作者已保存，自读/实际POST以后到记录为准。

- `SF-2026-ARXIV-2606-26091`：Daily 2026-06-26 补 Jun25；v1 §2–3/4.1–4.4/6Scope，2+1+2=5。sampled-demo conditional tilt 非全部 self-distill 规律，保 frozen theory/EMA 差、entropy 反侧、graph 有限范围与全部费用；未核代码或复现。root R8 首次必要 Source/owner/PRE 通过，实际 POST 待核。

- `SF-2026-ARXIV-2606-23063` — Daily2026-06-24补Jun23；exact-v1 §4–6必要；只skill谱prototype retention状态，保phase缺失/谱sufficiency条件、EMA/parser/新旧人口与全费用。2+1+2=5，小gap必要采用深入。未核代码/复现；root R25独立必要Source/实际owner/PRE通过，actualPOST只据本日canonical后到层，不授DAY。

- `SF-2026-ARXIV-2606-19741`，Jun20补Jun19；消费sole§86唯一exact-v1必要，2+1+2=5，actualCh29数据量完整前肩/ensemble与KL温度后链、Ch23概念与Ch30支集交接已读，仅离散code/连续router/容量资格差额深入。保outputfidelity非内部truth、TextGrad非数学梯度、greedy/search分账/有限负侧/全部API与搜索费；未核artifact/复现，不授一般解释或收敛，PRE/SAVE/selfread/actualPOST仅本日实际层。

- `SF-2026-ARXIV-2606-19679`，Jun20补Jun19；消费sole§75唯一exact-v1必要，2+1+2=5，作者实际核Th4.1/8–9并读Ch29 focused-view完整前肩/正否编辑后肩、Ch30保护support交接，仅peredit选层/weight-only候选支集与WP-v-PZ差额深入。W0近似到exact和superset保护保证不采用，保五前缀HSICproxy/regularizer不同对象、有限消融/locality非truth/全部费，不授防遗忘/普遍2x；未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。 sole§84完整PRE通过，SAVE/POST仅本日canonical真实层。

- `SF-2026-ARXIV-2606-19659`，Jun20补Jun19；writer首次exact-v1§3–6/AppA/C必要，2+2+2=6，actualCh29 teacheroccupancy/StableOPD/R2S完整前肩与Projected后肩、Ch28/30交接已读，仅纠正需求×teacher锐度×loss尺度分责差额深入。保parser/environment负反馈、Algorithm1 alltokenN、conditionalnoise/oracle界非gate保证、interventiononly/强teacher/Search反侧和async/全部费用ND；未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。 sole§67–68原整体稿PRE通过，实际SAVE与POST仅本日canonical真实层。

- `SF-2026-ARXIV-2606-19483` — Jun20补Jun19；writer首次exact-v1§3/4.1–6/T1–7/5必要，2+1+2=5，actualCh29蒸馏完整邻接和Ch23 consumer交接已读，具体监督调度差额深入。保CKA OR Emax而非已掌握、whitebox、ImageNet/IN-C/检索反退、dense12projector对照及teacher-overhead非总费；全部CKA/搜索/投影/训练计费。不授普遍倍率/能力，未核artifact/复现；完整PRE已过，SAVE后selfread/sole actualPOST仅本日真实层，不以本注预签。

- `SF-2025-ARXIV-2510-19290` — Volta，Daily2025-10-24补Oct23；Gaussian distillation exact-v1§3.1/3.2/3.4/5.2/C.5/6与readerR11 §5.4/F.1，2+1+2=5，shared-Z跨输入随机函数差额深入。保独立DLF假设、EM/factor/designpoint与MMD费、RoBERTa/DistilRoBERTa LoRA四teacher/三binary任务反退，不采G普遍证明、真实不确定性或净SLO。未核代码/复现；真实各层只按本日canonical。

- `SF-2025-ARXIV-2510-12643` — Herschel，Daily2025-10-16补Oct15；消费Cicero R39 exact-v1 §3–6/B首次必要，2+1+2=5，仅程序先验/rationale-SFT→RL阶段资格与fork诊断差额。保1k/25%错误后的最终差小非真假无关、SFT仍差、Qwen3-8B/24H100/4096in1024out/16rollout、k5m3n10续写与235B+两人工例/全部费用，不授忠实解释/零标注或通用定律。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2026-ARXIV-2606-17683` — Daily06-18补Jun17，2+1+2=5，作者首次必要v1§3/4.1–4.4/4.5cost和sampling/AppB；仅多级target/demo条件对齐与双顺序diff监督。保CA有限测试/ET错误填baseline、优化/顺序反侧、oraclepass与部署分离、配置未披及全费；不采完整全局最优/无tradeoff或管线净速，未核代码/复现。root唯一REVIEW§47整体PRE通过，按批准稿实际保存，作者完整自读；actualPOST仅后到唯一非writer记录，不预签。

- `SF-2025-ARXIV-2510-12273` — Herschel，Daily2025-10-16补Oct15；消费Cicero R9 exact-v1 §4.1–4.4/5/T1首次必要，2+1+2=5，仅joint logits/set CE surrogate与AR无放回consumer差额。保skip至少一真动作、best-of-beta制备筛选/全部费用和局部质量时间反侧，不授全局最优/安全执行或LLM多agent并行。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2026-ARXIV-2606-17276` — Daily06-18补Jun17，2+1+2=5，作者§23必要；仅关系监督身份/训练transition覆盖人口与保有用邻接。保top50代理非内部真值、5/6非全部、D4删邻接反退/D8随机退、同家族/LoRA格式和全费；未核代码/复现，不采因果memorization或生产收益。root唯一REVIEW§43完整PRE通过，本批准稿实际保存，作者仅作完整自读；实际POST只据后到唯一非writer记录，不预签。

- `SF-2025-ARXIV-2510-12927` — Daily2025-10-17补Oct16；R10唯一必要exact-v1 S4–6，2+1+2=5，仅task-conditioned encoder与server回放/分布重估的状态预算差额深入。保CIFAR10/100三切片、5/10clients与5/10/20tasks、Sequence2 forgetting6.6非最低6.4、离散度不补run数、ACGAN/replay全费；不授参数/latent可见即隐私或foundation无忘，未核实现/复现，PRE/SAVE/完整自读/solePOST按canonical。

- `SF-2025-ARXIV-2510-13632` — Daily2025-10-17补Oct16；writer首必要exact-v1 §2–5/T1–5/A3/A8与R35支持反侧，2+2+2=6，仅current speech/text对齐与oldteacher→newtext保持、cluster补监督三对象差额深入。保24B+1.9B tokens/3–7B/128clusters/gamma5、SmolLM与replay混杂、强gamma输uniform/StoryCloze退/cascade反侧、有限拟合非不可约常数/真实noise与generation边界及全费；未核代码/复现，PRE/SAVE/完整自读/solePOST仅后到canonical。

- `SF-2026-ARXIV-2606-17199` — Daily2026-06-18补Jun17；exact-v1§2–6/Eqs2–4/Tables2–4/AppendixB–C，2+2+2=6，限fixed-prefix boundedpower surrogate；A3全sequence梯度等同主张、clip/tanh不可能性及统一benchmark headline不采用，保alpha/局部退步/update-only口径近正文。root必要Source/actualowner/PRE§4通过，作者实际SAVE/selfread；未核实现/复现，实际POST见本日唯一REVIEW后到层。

- `SF-2026-ARXIV-2606-16808` — Daily2026-06-17补Jun16；exact-v1 §2/3.1–3.2/4.1–4.3/T3–4必要，原2+1+2=5，仅原think1/后置自生safe/新answer2监督拼接与选择性消费差额深入。保RISR条件人口、judge资格、权重排序条件、safe-only长度/entropy、局部能力/过拒反退与全费，不授潜在自知/无tax/硬安全或SLO；未核图像素/代码/复现。root§97有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§99唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-15912` — Daily2026-06-17补Jun16；exact-v1 §2/3.1–3.7/Alg1/T2及必要A.1–4/T4–5，原2+2+2=6，仅完整turn producer×KL方向与mixedoccupancy差额深入。保Eq10非一般纯state混合等价、exp端点未闭/valtest口径、partialscore与SR背向/单seed墙钟全费，不授无偏/收敛/正确oracle或普遍4×；未核全表/图像素/prompt/code/复现。root§93必要/actualowner/完整三件PRE通过；作者已真实SAVE并完整自读，root§94唯一实际完整POST通过，窄位生效释放，不预DAY。

- SF-2026-ARXIV-2610-32637 — Daily2026-10-27，exact-v1 §2–6必要叙述，2+1+2=5；只prefix概率residual/可闭base与gamma×disagreement接口。保同解码合同、source训练而非线上声学、marginproxy非Bayes、正则混杂/beam人口与小模型边界及全费；未核全式/代码或复现，不授任意runtime bitexact/无遗忘或净速。

- `SF-2026-ARXIV-2610-31918` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31918v1)§2/Eq1–2/§3/4.1/5.1–5.2/6/8及A.1.3必要，拟2+2+2=6。仅history/action-prefix联合来源与matching边际非matching joint；保同checkpoint特权teacher、student刷新/TT缓存、SS单弱但混合有益、课程仅validation、三次evaluation非多训练seed与全费，不采普遍最优配比/调度。未核全附件/外部实现/训练复现；必要/actualowner/原三件PRE/SAVE/selfread/solePOST仅本日实际后到，不预签。

- `SF-2025-ARXIV-2510-06552` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06552v1)，2+2+2=6，作者A37唯一首次必要§2–5/A/B2T4/C1/C3/C4。仅user目标/intent历史/停止标签与实际采样合同差额；保完整对话intent的未来条件、IP/country非真实用户身份、base意图遵从反退、Pangram/词面代理非truth、禁终止/3–25词/重复拒采及logit0未证正确mask、650非真人/五例judge校核与全费，不授真实用户替代/下游RL收益。未核全部prompt/案例/实现或训练复现；整体PRE/真实SAVE/完整自读/solePOST仅本日实际后到，不预签。

- `SF-2026-ARXIV-2610-32770`，Daily2026-10-27；exact-v1 §3–5/T1/5及A6和直接反侧首次必要复用，2+2+2=6，仅自生特权解题context、pseudo-verification/全对人口过滤与EMA角色深入。保最终EMA非student、同数据非等总计算、rationale/问题不受答案污染control涵盖、多域反退/三seed限E2B及Eq5权重界不自洽，不采用精确JSD/梯度保证；完整超参与硬件/墙钟未披露，不采普遍无标签真值。未核代码/训练复现；PRE、SAVE、自读与sole POST仅据后到真实记录，不由本注预签。

- `SF-2025-ARXIV-2510-06101` — Cicero，Daily2025-10-09补Oct08BJT；[Valley of Code Reasoning exact-v1](https://arxiv.org/html/2510.06101v1)R317唯一首次必要§1–5/T1–2/全部披露配置一次采用，2+1+2=5，仅row/题/token/update与格式、tests筛选归因反侧深入。保三档非普遍law/错误correct非配对、单Qwen两阶段/点估计非等效、LCB/执行精度/CI未披及全费，不采正确性无用、最佳课程或真实代码保证。未核曲线像素/代码或训练LCB复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06084` — Cicero，Daily2025-10-09补Oct08BJT；[Spectrum Tuning exact-v1](https://arxiv.org/html/2510.06084v1)R312唯一首次必要§2–7决定域/真Alg1/T1–5/限制伦理/B配置/D人评/I1任务一次采用，2+2+2=6，仅exchangeable多输出loss接口与valid/分布覆盖/指令安全三轴深入。保PT非IT起点/任务计数未合、conditionalJS非validmass、分项反退/有限人评与未来guard、全费，不采完整偏好posterior/无损安全或净降费。未核全部源条目/超参/模板/图像素/verifier实现或训练评测复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05589` — Cicero，Daily2025-10-09补Oct08BJT；[TimePD exact-v1](https://arxiv.org/html/2510.05589v1)R266唯一首次必要§3/Eq1–21/§4决定域/T1/A1及A3.5真Alg1一次采用，2+1+2=5，仅派生校正target的误差/梯度身份反侧深入。保s−t不识别proxy误差、两侧梯度/detach未闭、标签/30%target口径与局部反退/全费，不采完整recipe、去噪定理/无监督或时序基础模型能力。未核其余源全表/曲线像素/代码或训练复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03597` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R50互斥首次exact-v1 §2–5/Alg1/B1–9/C必要，不第二Methods。只固定sampler短selfFT delta与负向参数候选/独立质量coverage约束；保Bernoulli/SPD反例、理论符号/最坏裕量/逐token与flow假设、FID/PR及搜索/全费、parameters/buffers与数值边界，不授自训练必崩、普遍逆向或完整recipe。未核图像素/代码或复现；root R54 actualowner/原稿整体PRE直接窄授，作者真实SAVE/fullselfread后root R56唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-04454` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，exact-v1 §3–5/B/D/E.1–4/F.1–3必要深入。只交替阶段buffer/监督token/参数保护三门；保全序列分母与有效梯度尺度、tensor净位移非知识、零梯度非已核byte-freeze、RL-TopK弱于随机/切片与模板反侧及全费，不授普遍冗余定理/无遗忘或总省费。未核完整AppC证明/Algorithm逐项实现、像素/代码或复现；root R23必要/owner/整体PRE窄授通过，作者真实SAVE/fullselfread后root R26唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-14668` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14668v1)§3–6必要，2+2+2=6，edit/locality独立adapter与路由责任深入。保pairranking非generativeEM/事实/删除、路由F1反侧、双分支总费与局部tradeoff/非官方baseline；未核code/复现。作者唯一首备，reader§167必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§169唯一actualPOST通过/窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-14463` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14463v1)§2.2/3–4/6–7/A–B/C1–5必要，2+2+2=6，本步posterior梯度/近似复用权限差额深入。保exact/positive/fixedlikelihood条件、MAP/BP/ABC失败与不同机/预算/全部E-M费用，不授EM单调或符号真值；未核像素/code/复现。作者唯一首备，reader§140必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§141唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-14368` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14368v1)§3–5/T1–2/B–E必要，2+2+2=6，peerlineage与mutual保证受影响深入。只训练中双policy反馈资格/原prefix和双侧各域回归，保round快照与phase更新口径、gate非逐题真值/词匹配非无幻觉、原外部SFT监督/全费，不授普遍Pareto或部署协作；不采用科学领域应用内容，未核像素/code/复现。作者唯一首备，reader§126必要/actualowner/整体PRE通过并直接窄授，已真实SAVE，reader§127唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-14222` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14222v1)§3–5/T1–2/A1–4/B2–3/C1必要，2+1+2=5，外部输出适配/label时钟与prior-gate差额深入。保原e(t−1)与H标签说明缺层、surrogate非精度真值、fixedEMA非无损/每次regret及真实反退/全费，不授API部署或完整recipe；未核代码/像素/训练复现。作者唯一首备，reader§102必要/actualowner/原整体PRE通过并直接窄授，已真实SAVE且reader§103唯一实际POST通过，指定窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-01624` — Hilbert，Daily2025-10-04补Oct03；Quagmires exact-v1 §2–5/T1–4/B1–3必要，2+2+2=6，SFT→固定后续RL的候选proxy/校准交接具体gap深入。保同分布loss限制/largek非RL可达、best-run/checkpoint目标、随机split相关与Qwen/双proxy反侧、预算/评估/全费；不授纯因果、普遍预测或净省GPU。未核全A/C曲线、D样例/外部代码/复现；PRE/POST仅按唯一reader实际记录同步。

- `SF-2026-ARXIV-2606-14142` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14142v1)§2–6/式1–6/T1–7、8与F2–5.1/F7必要，2+1+2=5，离散ID语义/可见rationale与literalpause targetloss差额深入。保logit读出非完整知识、gold理由oracle/单族与k/指标反退、literalprefix非recurrentlatent与全费，不采弱耦合普遍因果或完整recipe；未核像素/代码/复现。作者唯一首备，reader§79必要/actualowner/原完整段PRE通过并直接窄授；已真实SAVE，reader§82唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-00419`：Daily2025-10-03补Oct02；[ZO Fine-tuner exact-v1](https://arxiv.org/html/2510.00419v1#S3)，2+1+2=5/扰动分配具体gap深入。仅per-block learned proposal与元训练/下游分账；保covariance-vs-factor/范数身份未闭、preconditioned非原gradient、stop-gradient近似、理想block理论非全recipe、任务反退/组件费非净速与全部一阶准备/统计/搜索回归费。不认证全证明/执行或任意跨模型迁移；未核图像素/代码或复现。R21原分/日门复用；root R51必要/actualowner/整体PRE与本次窄授通过，已真实SAVE/fullselfread；root R54唯一实际POST通过，指定窄位释放。仅行政同步既成，不预DAY。

- `SF-2025-ARXIV-2510-00625`：Daily2025-10-03补Oct02；[Model-editing Fragility exact-v1](https://arxiv.org/html/2510.00625v1#S4)，2+2+3=7/设计反侧深入。只采正否语义×编辑/查询及回答格式分验；保PN/NP无唯一gold/target排斥非正确、A.3前后筛选分母、表4反侧与未测无关知识保持。两模型/九方法/四数据及全部负例/编辑/回归费，不采全领域不可行或唯一shortcut因果；未核图像素/代码或复现。R8日期复用；root R30必要/actualowner/整体PRE与本次窄授通过，真实SAVE/fullselfread，root R33唯一实际POST通过，窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-11559` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11559v1)，2+2+2=6。唯一reader§77–80首次必要直接采用，无第二Methods；本项actualowner与唯一两段经jun12_review_finish §88 PRE通过并窄授。保有限监督/oracle资格、反退与完整费用，不授普遍真值、可靠性或安全；未核代码/复现。作者真实SAVE，唯一非writer jun12_review_finish §92已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2026-ARXIV-2606-11766` — Daily2026-06-12补Jun11；2+1+2=5，exact-v1 §3/4.1–4.4；仅相对层位/固定teacher锚与移动student映射，不授函数恒等、层语义因果或全任务/净训练加速，保Full-L2L/任务与schedule反侧。root唯一§17实际必要/actualowner/原两段逐字PRE通过并窄授；作者仅按获准肩部真实SAVE两段与本人trueH2注，并完整自读直接两侧；root唯一§20实际POST通过，实际I生效、指定窄位释放。未核实现/复现，不预签DAY。

- `SF-2025-ARXIV-2509-22319` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22319v1)§3/E1–13、4/5/6/T1–6与7/8有限必要作者63→Einstein58一次实际采用，原2+2+2=6。只mixed执行路径任务监督/转换支持与最终student、每stage质量及初答/总加载/peak分账；保异维autoencoder非全空间inverse、Eq8打印shape未闭、T2/T5阶段反退/T3labels与表间人口冲突、CIFAR/A100/torchinfo非LLM或真实peak、160epoch/ViT两stage及teacher/converter/全费。不授任意顺序无损/单调、在途KV热换或净SLO，未核实现/anonymousrepo/全部图像素或复现。作者66原三项已获Einstein61整体PRE通过，root本轮明确新窄授后已按原技术稿真实保存；Einstein67本项soleactualPOST已实际通过，指定正文/本人注位生效释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-11052` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.11052v1)§3–7/J-K/L及I受影响由jun11_review§35首备，作者实际采用实证并读actualCh29，2+2+2=6。只preQK/post其余的受限干预，保Jet反退/Hype9B远未pre/T3§7.2口径/数学回退与资产全费，不采Markov普遍定理、Eq89–90下界或精确恢复。未核实现/复现；reader§39唯一PRE通过、root窄授后作者真实保存，reader§42唯一实际POST通过，窄位释放；不预签日级。

- `SF-2026-ARXIV-2606-11173` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.11173v1)§2–4/F3–7/§6必要，2+1+2=5。只反馈逐字锚点保正确prefix/不复述错step的受限差额；保30题/反复checkpoint选优、G8/G1与全critic费用、single配对、gradient措辞与induction仅假设，不授无偏过程credit/真值或同全预算优势。未核代码/复现，root SUP_REVIEW_20261026 §11实际必要Source/actualowner/逐字PRE通过并窄授，作者真实保存，root §13实际POST通过；不预签日级。

- `SF-2025-ARXIV-2509-22637` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22637v1)§2/E1–9/Alg1、3/E10–12、4/T1–5、5/A.1–A.7/E13–28必要，作者30→Einstein30实际一次采用，2+2+2=6。仅hint-conditioned trace proposal与无hint policy两采样/监督消费者；保正success/proposal覆盖/有限Y、有限估计/几何ratio引bias、populationtrace局部非全GRPO、E9/E19符号/label及全零未闭、17K择优混合/消融预算/各任务反退和全部费，不授完整recipe/faithfulness/理论无偏或净速，未核截断A8/后C/D、代码/复现。Einstein32整体PRE已实际通过，root本轮actualfresh独立新窄授；作者已逐字真实保存并完整自读新增、29385/01779完整直接两侧与本人注、FCP及07082起完整保护组，限定diff检查通过；Einstein37本项soleactualPOST已实际通过，整合生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-22638` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22638v1)§2/E1–5/Alg1–2、3/T1–3、4/T5、5/A1–2/C/T6必要，作者21→Einstein20一次实际采用，2+2+2=6。Sep25已公开框架/两指定README快照不作Sep29全球first；仅论文条件posterior/MLE支持、desired c+采样与fresh actual c训练分责。保pipeline scalar过滤、AIjudge非真值、部分任务/条件反退、lengthcollapse/更新预算混杂和全部候选/反馈/训练费，不授任意posterior、无hacking/净速或复现。Einstein24整体PRE已实际通过，root本轮actualfresh独立新窄授；作者已逐字真实保存并完整自读新增、Logits/03161直接完整两侧及本人注/保护首组，限定diff检查通过；Einstein35本项soleactualPOST已实际通过，整合生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-07082` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07082v1) §3–5/Limitations及rank16 projection直接反侧；只early累计ΔW右子空间的受限功能充分性，保BF16/ULP可见更新、objective-sensitive、SFT受损与谱解释非因果定理及全费。2+2+2=6、具体gap深入，未核实现/复现；root SUP_REVIEW §16实际必要/actual owner/完整两侧与literal已核并授本单段+注，作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §17唯一非writer实际POST已通过，指定窄位已释放，不预DAY。

- `SF-2026-ARXIV-2606-06667` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06667v1) §3–7/F3–5/T2–3及D.1训练范围，2+2+2=6/具体模板内部载体gap深入。保LoRA/LLM-judge人口、Qwen3前缀失效/后缀恢复、全部位置正则压制域内学习与全部参照/回归成本；不采唯一载体、通用安全或headline恢复率。root已实际必要源/当前owner/完整两侧核并授本两段+自身末注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §5唯一非writer实际POST已通过，指定窄位已释放，不预DAY。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2606-01967` — Daily2026-06-03补Jun02；supp_jun03_close。5分；SAPO task开始用当前checkpoint的target CE选同义指令并固定训练，固定评价prompt另验。保BWT/FWT反退、局部梯度非完整因果、候选生成/筛选/回归全费及原指令/replay/adapter退路。必要原证见本日SUP_CLOSE_BATCH2_20261025.md；root授权采用，R180必要/actualowner/原literal通过后已真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R184通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-00306` — Daily2026-06-03补Jun02，exact-v1 §2/Eq2–4/Prop2.1–2.2/§3–4/T1/A，正式3+1+2=6。仅温度×KL方向的共同目标/梯度选择；保有限τ非全局等价、RKL q权重亦变、τ²实现未核、离线teacher-response人口/选点费用、3/5bench均值不同及质量/τ反退，不授on-policy/全域最优或复现。R171首次必要/actual owner与原单段PRE通过；root已实际窄保存；R173唯一nonwriter actualPOST通过，指定位I生效。

- `SF-2025-ARXIV-2509-15157` — Aristotle，Daily2025-09-20补Sep19；[Mind the Gap exact-v1](https://arxiv.org/html/2509.15157v1) S3.1–3.3/Eq1–5/S4.1–4.4/T1–4/S5/Limitations必要作者313→Einstein310实际采用通过，原2+1+2=5。仅采用正确自采样→参考条件重述→专家fallback的离线语料消费者与token概率重权分责；保正确筛选改变behavior、分母近似1不授无偏IS、序列logprob/训练loss非分布或variance证明、DR+SFT反低DFT与子组件反退、两阶段10候选及完整费用。未核图像素/实现或复现。作者317原三项经Einstein314整体纯PRE/root本轮actualfresh独立新窄授后逐字真实保存于18734完整inline后/25880前；本人原注置真正H2后/05817前，护全部他注状态。Einstein365本项soleactualPOST已实际通过，I45生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-05817` — jun06_continue，Daily2026-06-06补Jun05；R19资格/准入复用，2+2+2=6/唯一TRAIN-SFT Ch29。exact-v1 §3–7、D.1/D.3/E.8与H.2.2/H.2.6/I.2/I.3必要，只内部target与干预可见性/clean对应。保prefill不可见不等永远零梯度、trajectory/跨威胁负迁移、in-sample/选择patch人口与能力表文口径限界；成本/verifiedCE/安全示范退路保正文。未核图像素/代码/复现，不采普遍安全/完整因果；R20必要/正式6/原两段PRE通过，root本轮fresh新窄授后A27真实SAVE并完整自读，R22唯一actualPOST真实通过，I8生效且指定窄位释放。本尾仅行政同步既成事实，不第三必要/正文或授DAY。

- `SF-2026-ARXIV-2606-01168` — Daily2026-06-03补Jun02，exact-v1 §3/4 T1–3/6必要域，2+1+2=5；作者首备、独立R74必要/actualowner/原单段PRE通过。只采题目范围标签与训练期step压缩两级预算，保成功过滤人口、代理/硬选择反传未闭、部署非在线Fisher、组件混杂与全费；不授真实难度、逻辑保真、Pareto最优或净加速。root已真实按原稿保存并自读完整两侧，独立R77唯一实际新增/完整两侧/本人注POST通过生效，本注仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-03461`：Daily2026-06-04补Jun03；exact-v1 §2–5.1/5.3、Limitations、A4–5/B/D1–2/D4与§3/A3.6必要，2+1+2=5因生成观察动作监督与context可见的具体差额深入。只采loss-level去观察监督反证和TOR代理边界；保mixedturn动作连带、teacher交集人口/三trial非retrainseed、失败与长轨反侧、T7数值冲突不采和全费，不授路径对齐真值/30×总降本/自主可靠。未核图像、代码、数据或复现；R39必要Source/actualowner/原两段PRE通过，经root本轮精确新窄授已真实保存；R40唯一实际POST通过生效，指定窄位释放；仅行政同步既成，不第三审/授DAY。

- `SF-2026-ARXIV-2606-01635` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01635v1)，2+1+2=5。§3–5/C.5/D.1/D.2/D.6；不采用完整causal/Shapley/无遗忘证明，所有直接反侧/准备与运行费用保留。必要原域/actual-owner/单段PRE经独立reader R38通过，现按原稿真实保存；未核实现或复现，独立reader R41唯一实际完整新增/直接完整两侧/本人注POST通过生效释放；仅行政同步既成，不第三研究或预DAY。

- `SF-2025-ARXIV-2509-16011` — Singer，Daily2025-09-23补Sep22；MuproCL exact-v1 §2–4/Eq1–6/T1–3/F2caption，root首次必要→A207唯一另一角色actual采用→R133角色复用，2+1+2=5/固定多语义target到类内聚合差额深入。保variableK未归一a+logK、筛选/coverage未闭、模板及K16遗忘反优、不同训练预算/±未定义与全部费用；不授真实词义、无遗忘或净SLO，未核像素/代码/复现。A209原三项经Sartre R135纯PRE/root本轮fresh独立新窄授后原稿真实保存，完整新增/直接完整两侧/本人注已自读，限定检查通过；Sartre R138本项唯一actualPOST已通过，I24生效且指定窄位释放。本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-00869` — Daily2026-06-03补Jun02；exact-v1 §3–5/T1–3/5.3必要域，2+1+2=5。仅reference-conditioned four-way比较NTP到无reference生成的权限/验收分责；保SUM更高F1但过拒、3B/4B反侧、实例数非全预算与全部费用，不采headline不齐数、普遍内部元认知/circuit或完整理论保证。未核代码/复现；独立必要Source/逐字PRE已通过，root已真实保存，非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R8）。
- `SF-2026-ARXIV-2606-00919` — Daily2026-06-03补Jun02；exact-v1 §4–7/Eq1–4/T2–4/Appendix0.A/T5，2+1+2=5。仅冻结输入softprompt的监督权重时间路径与拒答/事实分责；保fixedμ取值/重复未披露、Llama HALL/FACT反侧、judge/输出处理及全费，不采普遍课程最优、KL能力保证或少参数等净省费，未核代码/复现。独立必要Source/逐字PRE已通过，root已真实保存，非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R8）。

- `SF-2025-ARXIV-2509-12423`：exact-v1 §4/6.3表3/7既成N、作者300必要差额§3/5/6.1–6.2表1–2/6.4–6.5/8–10/A1–2/A5经Helmholtz240一次采用，原2+2+2=6；仅摘要producer与改写target配对的消费者gap深入。保lookahead、精确率/召回和两stage条件分母、LLM标签非真值、不同模型输入人口/同族judge、真实细节被删及全部摘要/清洗/训练/session费，不采小模型普遍胜/真实ondeviceprivacy或SLO。未核全prompt/图像素/代码/复现。原三项经Helmholtz250纯PRE/root本轮fresh独立新授，作者324真实保存并完整自读新增/两完整侧组及本人注；Helmholtz253唯一actualPOST通过，I37生效、窄位释放。本次仅同步本人注既成事实，不第三正文/Source/PRE/POST。

- `SF-2026-ARXIV-2610-29385` — Daily2026-10-23，Oct22公开；SOURCE_MODEL4 U2 exact-v1必要实际objective/反侧、actual owner与原PRE经独立reader通过，2+1+2=5。root仅完整训练code段后/CATS前保存，保并行训练非部署、修正目标非纯ELBO、覆盖/命中取舍和全部费用；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-25376` — Daily2026-10-21/Oct20；A37 exact-v1必要Source/actual owner/完整PRE由reader R217具名通过，按root既授精确窄位保存核准单段；保原稿反侧、人口及全部费用限定，不授实现/复现。作者完整新增/直接完整两侧与本注自读后，待唯一非writer actualPOST；未预生效/DAY。 截至本轮，唯一非writer R221 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-25447` — Daily2026-10-21窗Oct20；exact-v1 §3–5/T1–4必要，3+1+2=6；只anchor-only全maskanswer与固定interior KL logit梯度，保EOS-only/fullcanvas边界、效用反侧/全费，不授隐私删除。未核代码/复现。oct21_resume_reader R212必要Source/actualowner/完整PRE原样通过，root既授00364完整marker后/多语confidence前原单段+本人注；作者已保存核准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer R216 actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-26443` — Daily2026-10-21，exact-v1 §3–4/B/D及安全评价必要域，2+1+2=5。只安全activation坐标下逐row coefficient保护；保mask不是统一nullspace、实际optimizer delta未核、ASR/utility反向与全部准备/训练费；不授唯一安全方向/无遗忘，未核artifact/复现。root R-A26与独立R152必要Source/actualowner/完整PRE通过，root原样保存并完整自读直接两侧/本人注，待一次非writer actualPOST，不预日级。

- `SF-2026-ARXIV-2610-26809` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.26809v1) §3/4/Limitations/B.1–B.4必要安全/目标域，2+2+2=6。仅同trace不同loss-support/packing与阶段持久性有限边界；保标签/judge、doc非单调/过拒及全费，不授内化伦理或开放安全。root R-A19/独立R119必要Source、actualowner、完整PRE通过，已原样真实保存并完整自读新增/直接两侧/本人注，非writer实际写后复核R122已通过并生效释放，仅行政同步；未核artifact/代码或复现，不预日级。

- `SF-2026-ARXIV-2610-27467` — Daily2026-10-22，[Projected Distillation exact-v1](https://arxiv.org/html/2610.27467v1)必要 target/loss/对照及理论适用反侧，2+1+2=5。只采用 student 错误最小编辑、diff-local contrast/self-success 与 refresh 接口；保 verifier/距离代理、实际组合不属理论上界、retention/seed 及全费，不授无遗忘。作者 E27/reader R96 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-26950` — Daily2026-10-22，[CA-MOPD精确v2](https://arxiv.org/html/2610.26950v2)§2–4/6/A–C必要域，2+1+2=5；未作旧版diff或另计重要修订。采用discrepancy与测量headroom的分责、状态化domain pressure，保F改变总强度、merge主贡献、controller局部配对、guard非独立消融、code反退及全部teacher费用。作者E12/reader R50必要Source/具体owner/条件PRE通过，正文以合并参数而非已获能力开头；实际POST另见本日REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28194` — Daily2026-10-22，[AP-OPD exact-v1](https://arxiv.org/html/2610.28194v1)§2–5/A–B必要域，2+1+2=5。采用penalty level/jump分责及相邻block重权；保zero-weight/不重归一、非显著性检测、非confidence oracle、非完整factorial及重复decode/bootstrap不等training variance。作者E11/reader R49必要Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-28586` — Daily2026-10-22，[R2S exact-v1](https://arxiv.org/html/2610.28586v1)§3–5/关键对照与C/D必要域，2+2+2=6。只采用acting/scoring分责、privileged future修复plain teacher的接口；保选择器非oracle、reward-free权限、label-SFT替代解释、N×K前置费用和单training/重复decode边界。作者E6/reader R44必要Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核实现或复现。

- 2026-05-26 supplement：`2605.23268v1` §1.1/Eq1–3、§2–5；采用paired-view coupled pseudo-response校准与ν约束的退路，square-loss/convex分析不授非凸LLM、shift或semi-paired保证；医学数据结果非本次采用对象，未复现。

- `SF-2026-ARXIV-2605-20364`：Daily2026-05-22补查，TTCW exact-v1 §3/4/5/T2–3必要原域，2+1+2=5因固定协议反侧gap深入。只采训练target含reasoning×解码mode与parse/content分验；保合成reference无human、16k/32k与目标长度混杂、4B关thinking反退和全部费用，不授reasoning本身有害/人类评价更差。root R23实际Source/date/具体Ch29 owner/A26逐字PRE通过，授本一段+注；现保存待一次真实非writer POST，未核artifact/复现。 root R24已实际完整新增/完整直接两侧/本人注非writer POST通过，窄位生效释放；前述待POST为历史过程，此处仅同步既成事实，不重复Source/POST，不授DAY。

- `SF-2025-ARXIV-2509-05060` — Carson，Daily2025-09-09补Sep8；exact-v1 §3–7/T1–5/AppB必要域，旧LinguAlchemy2024正式§3.3仅核consumer，2+1+2=5，producer/consumer差额深入。保字符/token/OOV与语料混杂、T3分母/表文不同/拼接反退和33LM准备全费，不授真实亲缘/全语言或生成保证。未核像素/实现或复现；作者52/Zeno64必要Source/正式评分/唯一owner/原逐字PRE通过，root本次新授完整01362 label-smoothing/退路及inline后/多标注者段前唯一单段/独立marker/本人注，已按原稿实际保存，Zeno77一次实际完整新增/完整直接两侧/本人注/限定差额非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-15055` — Daily2026-05-16补May15；[exactv1](https://arxiv.org/html/2605.15055v1)§3/Eq4–23/Alg1/§4/T1/F3/5/6，2+2+2=6。原拟7理论已深入但仅采多teacher/固定state一step匹配；保正variance、ODE另选L2非DiracKL极限、no_grad半梯度非occupancy全导数、PPO特殊条件、单项反侧、teachermax非总compute及全费。必要Source、日期、具体owner及本文段经独立复核；未核实现/复现。

- `SF-2026-ARXIV-2605-14084` — Daily2026-05-16补May15；[exactv1](https://arxiv.org/html/2605.14084v1)§3/Eq1–12/§4/T1–4/§5/B.1–4/D.1–6，A.3/4及受影响C，2+2+2=6。仅定向合并/协议保护接口；保block非coordinate gate、软谱非严格nullspace/全局协议保持、Roo选择/预算未齐、次级反侧、TB分母与并发/parser、TTC非cash/延迟及校准全费。必要Source、日期、具体owner及本文段经独立复核；root实际独核范围为必要主干与B4/D6，不冒其独读全部附录。未核实现/复现。

- `SF-2026-ARXIV-2605-08879` — Daily2026-05-13补May12；exact-v1 §4/5/6及C1/C2必要，2+1+2=5，具体监督/保留边界深入。只detachedFMscalarweight/floor/温度与双侧验收，不采calibratedconfidence/实际KL/多步无忘；保GR00Ttarget反退、额外steps与全forward费用。未核代码/复现；rootR12必要Source通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R17非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-07076` — [SCoL exact-v1](https://arxiv.org/html/2605.07076v1)，Daily2026-05-12补充。2+2+3=7；必要§3/4/T1–2、§5/T3、§6、A.10/A.13双方读足，作者另定点A.11–12/A.14与B.1–B.3。只采current-selector/updated-weights闭环与round-start outer区别；保静态后层近似替代、长流BatchTTT反侧、mode concentration、完整复制/适配/reward成本。A13表/文归属冲突不采用精确趋势/recipe；Fisher不授因果，未核代码/复现。reader Source/具体owner/逐字PRE通过后root授权指定单段，已保存，reader R13已实际完整新增/两侧/本人注非writer POST通过，root接纳整合并释放指定窄位；仅同步既成事实。

- `SF-2026-ARXIV-2605-06597` — Daily2026-05-09补May08，exact-v1§2–3.5/A/B/C/G；2+1+2=5，多context只调主teacher权重/EMA与scalar cap分责。保gold权限、保持指标/多视图非单调/总费反侧；未核代码/复现，Source R29、逐字PRE R34有效；root R36已实际完整正文/两侧/本人注POST通过，窄位释放。

- 2026-05-09增量补查：对读Teaching Claude Why的Methods/训练顺序、同8k transcripts与response-rewrite反侧、旧held-out automated assessment、SDF→generic SFT→harmlessness RL及Limitations，仅采用安全demonstration内容/格式/情境分布的受限分支。用户可见解释不是内部CoT；零honeypot失误、token效率、persona/prior或局部持久性均不授普遍安全/唯一因果/任意RL不回退；未复现实验，唯一owner TRAIN-SFT。

- `SF-2026-ARXIV-2610-21633`、`SF-2026-ARXIV-2610-21496`、`SF-2026-ARXIV-2610-22293` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)；exact-v1必要Source分别见ORG_A ContextLift/SST、ORG_B S3。只采语境配对、teacher提醒寿命与最终双侧delta保护差额，保连贯性分母、近似KL/teacher刷新、anchor更换和训练全费；未运行或复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2605-00195` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00195v1)§2–4/Thm3.1/Prop3.2/Cor3.3–3.5/5，2+1+2=5，具体loss差额深入。只用onehot下缩温CE与未缩温概率的detached focal系数；保多样性/quality/mean-vs-Pass@k与全费，不采proper概率校准或后续RL必益。may05_source_tail必要Source/date/owner/PRE，root实际核并授指定单段/本人注，已保存并自读，root已实际正文/完整邻接/本人注POST通过、窄lease释放，未核实现/复现，不预授DAY。

- `SF-2026-ARXIV-2605-00642` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00642v1)§2–5/Eq1–5/Tables1–4/B，2+2+2=6。只采用visual privilege、digit/entropy权重分责，保GT位置与teacher/数据费用；不采reverseKL-to-onehot等于CE、长轨迹或普遍省费。may05_source_tail必要Source/date/owner/PRE，root已实际核并授本单段及本人注；已保存并自读完整邻接，root已实际正文/完整邻接/本人注POST通过、窄lease释放，不预授DAY，未核实现/复现。

- `SF-2026-ARXIV-2605-00364` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00364v1)，2+1+2=5，具体owner差额深入。必要Source/date与直接反侧见本日唯一SUP R24，不授超该原证的普遍理论、质量/性能或安全保证；全部制备/运行/训练费用及旧分支退路近文。root C9实际owner完整邻接/逐字PRE通过并授本窄段及本人注；作者已实际保存，root C11非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2605-00591` — Daily2026-05-05补May04；[DSPT exact-v1](https://arxiv.org/html/2605.00591v1)必要§3/4/A/C.3/C.6/D，2+1+2=5。reader R19必要Source/date通过，root C6实际owner完整邻接/逐字PRE及单段+本人注窄lease通过；只采双softmax压缩logit梯度与可信prior条件，保prompt参数Jacobian、noise/人口/从头反退与全费，不授任意LVLM或逐错标识别/通用鲁棒证明。作者已保存，root C7非writer实际正文/完整局部邻接及本人注POST通过，窄lease已释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2605-00610` — Daily2026-05-05补May04；[DoTS exact-v1](https://arxiv.org/html/2605.00610v1)§2/4/5/6/A.1–2，2+2+2=6，source-bound taskvector合成差额深入。保各自原norm、proxy非正确、弱source反退和全费用；笔记错填的default10%/每source32已按原件纠正30%/5，不采普遍3%总成本/参数无变化或完全消除干涉。root必要Source/具体owner/逐字PRE通过；作者实际保存/读回，root C3非writer实际完整正文/两侧/本人注POST通过并释放窄位；作者仅行政同步既成事实并读回，不授DAY；未核artifact/复现。

- `SF-2026-ARXIV-2605-00650` — Daily2026-05-05补May04；[AdaMeZO exact-v1](https://arxiv.org/html/2605.00650v1)必要Source由独立reader R5实际完成，moments重生而非query复用的具体差额深入；保metadata/block缓存、截断与每步更慢/配置不同的反侧，不授零内存/精确Adam/同幅端到端加速。root实际owner/逐字PRE通过；作者实际保存/读回，root C3非writer实际完整正文/两侧/本人注POST通过并释放窄位；作者仅行政同步既成事实并读回，不授DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-27063` — Daily2026-05-02补May1；exact-v1 §2/3/5，2+1+2=5，decay horizon与step-size分责差额深入。保近似cross-weight独立、head vs naive all-layer反侧、fixed-head强基线及2scalar状态成本；不采未逐证附A/LLM外推。reader实际Source/owner/逐字PRE R27通过，root授仅NORACL后/Reference KL前单段及本人注窄lease；作者已保存，非writer实际POST R35通过，root接纳并释放窄lease；作者仅行政同步已发生状态并实际读回。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-27031` — 原路由为Daily2026-05-02补May01（保留历史字段，非已核公开日）；reader R79/R80发现早提交至registered跨日且有限原始日组未恢复，实际May1归属未确认，隔离于本窗候选/覆盖/整合计数；技术审阅与有效正文保留，取得该ID官方首公告日或同日有效组合后仅恢复日期层；v1 §3/5/结论，2+1+2=5，增长触发与瞬间函数保持差额深入。只采双sensor/zero-fanout/状态重建边界，不采过去任务必要性或全面解决stability-plasticity、无边界或LLM扩容保证；保小MLP/5seeds/50task退化及更大oracle反侧。reader必要Source及actual owner/逐字PRE R18通过，root授指定窄lease；作者已保存并顺读完整邻接，非writer reader actual POST R21通过，root接纳并释放该窄lease；仅行政同步本注，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-26940` — Daily2026-05-01补Apr30自然日；[S2T exact-v1](https://arxiv.org/html/2604.26940v1)必要§4.1–4.4/5.1–5.5与Tables1–3。2+1+2=5，student候选覆盖/选择分解与Local排序蒸馏差额必要深入；teacher非truth、额外Kprefix forward、trigger oracle/部署区别及训练/回归费用近正文。root独立必要Source、actual owner完整邻接和逐字PRE通过并授本段/本人注窄lease；作者已写并实际读回，root非writer已实际独读正文、完整上下邻接与本人注，POST通过，窄lease释放。未核artifact或复现，不授DAY。

- `SF-2026-ARXIV-2604-14084` — Daily `2026-04-17`补Apr16自然日；[TIP exact-v1](https://arxiv.org/html/2604.14084v1) §3–8/Eqs1–7/Tables3–7/B.3，2+2+2=6，position选择/词表坐标与teacherproxy/全费分责具体缺口深入。保Q3 forwardKL×低熵构造选择分数、仍reverseKL训练与SoftOR TopK/entropy概率sample不同人口，选择分母变/非全token无偏、token-separable oracle前提、Qwen2.5/32Bplanning反側及H200/长度/teacher完整前向费用。不采事实truth、全域最优或净训练加速，未核artifact/复现。root R29必要Source、R32自身v1/current/officialLG/R6共batch联合date、actualowner逐字修正PRE与窄锁通过；实际两段/本人注已保存，作者完整局部读回，root R34非writer实际正文/完整局部两侧/本人注POST通过；本人注同步后作者actual读回，不授DAY。

- `SF-2026-ARXIV-2604-08527` — [Stable-OPD exact-v1](https://arxiv.org/html/2604.08527v1) §3–5、Eq5/6、Table1–3及C；仅reverse-KL重复访问反馈与gold辅助SFT/referenceKL分责。机制忽略clipping、tail长度定义冲突、缺mixture-only及后期漂移保留，不认证全局因果、完整metric recipe或统一7.2pp；保实际Qwen/math/teacher人口与额外前向/训练费用，未核实现或复现。

- `SF-2026-ARXIV-2604-01779` — Daily2026-04-04补Apr3；[CATS exact-v1](https://arxiv.org/html/2604.01779v1)必要§3–9/T2–4/F/T7–9，2+1+2=5。reader actualSource/Ch29逐字PRE通过，root授两body/本人注窄锁；只数值target变化支持/属性误差与保义分账，保alignment/domain/过滤共变、MAE/LENS反退与LoRA/长度/费用，不采variation唯一因果/KS或JSD认证OOD。作者实写完整邻接顺读，supp_apr04_reader实际正文/完整局部邻接/本人注nonwriterPOST通过；本人注同步后作者实际读回。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-01682` — Daily2026-04-04补Apr3；[PRISM exact-v1](https://arxiv.org/html/2604.01682v1)必要§3–5/T1–3/A/B，2+1+2=5，具体factaux/complement与CE分母差额深入。只1hop risk/反事实keep-gate，非truth或actualoptimizer保证；mask口径局部隔离，parse与fact标签不授已验证事实，保λ/能力反侧与费用。supp_apr04_reader actualSource/Ch29逐字PRE通过，root授该两body/本人note新窄锁范围，作者实写顺读；supp_apr04_reader已实际新两body/完整局部邻接与本人note nonwriterPOST通过，作者状态同步实读，窄锁释放；未核代码/复现。

- `SF-2026-ARXIV-2604-01951` — Daily2026-04-04补Apr3；[LSCP exact-v1](https://arxiv.org/html/2604.01951v1)必要§2–4.4/4.8/6.1–6.2，2+2+2=6。只surprisal/selfchain选后人口及数据/optimizer状态分责，不把全部train都称passedchain，不用v2数字、纯formatcausal、β2必强learning或永久语义truth。保corrupt自检通过/邻接退步/费用和reference/store边界。supp_apr04_reader actualSource/Ch29逐字PRE通过，root授两body/本人note窄锁，作者实写顺读；supp_apr04_reader已实际新增两body/完整局部邻接及本人note nonwriterPOST通过，作者同步实读，窄锁释放；未核代码/复现。

- `SF-2026-ARXIV-2604-00923` — Daily2026-04-03补窗；[CogSym exact-v1](https://arxiv.org/html/2604.00923v1) Methodology/Experimental Setup/Training Details、Results/Sequential Training/Limitations。2+2+2=6，仅task-direction/trainable-interface差额；k不含embedding/head，非同总参数/75%全计算节省或脑区因果，顺序反退与完整费用近正文。必要Source与逐字PRE、实际正文/完整邻接/本人末注的非writer POST均已通过；未核实现/复现。
- `SF-2026-ARXIV-2604-00938` — Daily2026-04-03补窗；[WARP exact-v1](https://arxiv.org/html/2604.00938v1) §3.2–3.5/4.1–4.5、Alg1、必要B.1–B.3。2+2+2=6，深入受影响保证；仅linearized proposal/real repair acceptance差额，保预算耗尽非成功、remain 798/800与786/800、representation非text半径、Eq12常数资格和泛化/全费用，不补作者定理或授开放生成保证。必要Source与逐字PRE、实际正文/完整邻接/本人末注的非writer POST均已通过，未核实现/复现。

- `SF-2026-ARXIV-2603-16843` — Daily `2026-03-19`补查；[LEAFE exact-v1](https://arxiv.org/html/2603.16843v1)§3–4/Tables1–6/§4.5、A/Alg1及B.1–B.4必要范围。仅环境真实复原分支→无经验history的动作CE与rehearsal接口；target非自动成功、reset/反馈前提、pass1/passk反向和完整费用保留，不授支持扩张、全能力或生产回滚保证；未核全图、代码或复现。

- `SF-2026-ARXIV-2603-15159` — Daily `2026-03-18` 补03/17；[PriCoder exact-v1](https://arxiv.org/html/2603.15159v1) §3/4/6/7.3；2+2+2=6，API规格/样本provenance DAG与生成-三类filter课程具体差额深入，graph边不是调用执行依赖。新公开库proxy、selfjudge/制作预算与HumanEval退步反侧保留，不授无泄漏或RAG普遍淘汰。root必要Source/实际owner/逐字PRE通过并授Ch29窄锁；作者正文及完整邻接顺读，root实际218–252完整邻接/新正文238及本人注1273非writer POST通过；未核实现/复现，不授日级验收。

- `SF-2026-ARXIV-2603-12055` — Daily补查 `2026-03-14`；[SeGP-CL exact-v1](https://arxiv.org/html/2603.12055v1) §III/Eq10–32、完整TablesIII–VI、§IV配置与直接反侧。mar14_supplement准备，root非准备者实际回必要原证、三维2+1+2=5和现Ch29 trainable/rotation/mask/anchor完整局部，具体双参考及部署原型迁移差额通过后只窄写两段。旧数据不可访问不等没有memory，合成anchor不是真旧分布；TIV准确与遗忘分开、TV零样本反退与TVI预算不齐近文，不采Eq26正/非零权重保证、精确safe recipe或全能力保持。非writer mar14_supplement实际顺读新增、完整trainable/rotation/mask/anchor邻接及本人末注，并回对必要原证，POST通过；root核回执与当前正文后释放本项窄锁，不授DAY、代码实现或复现。

- `SF-2026-ARXIV-2603-12248` — Daily补查 `2026-03-14`；[exact-v1](https://arxiv.org/html/2603.12248v1) §2/Alg1、主Table1/6、E Eq89–94、F与直接限制；2+1+2=5。非准备者 mar13_admission_review 实际必要Source、Ch29/33具体owner及最小修正后逐字PRE通过后root窄写两段；mar14_supplement非writer实际順读新两段、完整CE至目标分支邻接和本人末注，回对必要原证，POST通过，root核回执并释放窄锁，不授DAY。固定feature richness、条件独立n>2/排除贡献后重新归一、同批whitening不继承无偏近文；有限预算/任务反侧与额外成本保留，不采完整分布真值、全部理论证明、代码复现或生产能力。

- `SF-2026-ARXIV-2603-11388` — 2026-03-14 补查；[exact-v1](https://arxiv.org/html/2603.11388v1) §3–7、Tables2–5与必要AppendixA2–3。2+2+2=6，安全/直接反侧深入；采用matched benign监督构造，不采用唯一causal refusal carrier、普遍below-baseline或保安全Pareto优越。248/22000人口不等预算，RR/ASR规则与semantic safety分离，外部生成/审核及未知CI/训练配置边界见本日报。mar14_supplement必要Source与实际owner提案、root必要原证和完整schema至数学入口邻接通过后窄写；mar14_supplement已实际回对必要原证并顺读新增、完整schema至数学邻接与本人末注，nonwriter POST通过、窄锁释放。未核代码/复现，不授日级完成。

- `SF-2026-ARXIV-2603-09892` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09892v1)必要§2–4/Algorithm1、A的代理/lazy/clipping与E设置及Tables1–8正反侧，2+1+2=5具体replay时间/数量/样本状态差额深入。root作者与supplement_20260312非作者必要Source/date/逐字PRE通过；不采用未核最优控制、冲突遗忘数字或所有条件无遗忘，采样口径/真实反退/全费近文。实际两段与完整局部邻接、自身末注已由非writer顺读并回对必要原证，POST通过；未核图像精数、代码/复现，不授DAY。

- `SF-2026-ARXIV-2603-08230` — Daily `2026-03-11`补查；[exact-v1](https://arxiv.org/html/2603.08230v1) §3–6/Eq1–7/T1–3/Fig2仅caption正文77–266；2+1+2=5，KL方向冲突及实际双监督owner gap定点深入。review_mar11_continue Source/actual Ch29 94–130 PRE、root逐字单段接纳并授label-smoothing后/多语aux前窄锁；作者actual88–131及Ch28/30交接，采用票分布/CoT双目标和真值分责，普通GRPO反退/KL不同口径/全费旧路近文，其他GT注入与配置边界留本日笔记。已写，review_mar11_continue非writer实际新正文/完整邻接及本人注POST通过，root窄锁释放，不授DAY/实现复现。

- `SF-2026-ARXIV-2603-09205` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09205v1) exact-v1必要§3–7/A/D.2/F；2+1+2=5，固定候选补空间paired-context一致性接口差额深入。root实际S5/S6/D2/F、原日期及Ch29 86–117/28、30交接与逐字PRE通过；相关非因果/weaklabel与长度混杂、真实退步、relative L2有ε但数值与cosine zero guard/对齐未闭合、完整费用保留。作者按窄锁写后回对必要原证，root非writer实际顺读新正文、完整局部邻接与本注并回对必要原证，actualPOST通过，窄锁释放，不授解耦/全图/代码/复现或DAY。

- `SF-2026-ARXIV-2603-07079` — Daily `2026-03-11` 补充；[exact-v1](https://arxiv.org/html/2603.07079v1) §2.3–4/Eq8–10/Alg1、§5/Table2–4/6 与必要附录。2+1+2=5，teacher-entropy selective forward-KL 目标接口差额深入；保留 RKL 主项、teacher top-k 重归一/完整 student 坐标概率及 student rollout，不把 teacher entropy 与已有 student-sensor 混用。Toy 与质量退步、Pass@k 非 selector、全部费用/监督失配近文。review_mar11_continue 必要 Source 独核通过，root 实际 PRE/必要原证后窄写；supplement_20260311 非写入者实际顺读 505–590 完整邻接与自身末注，回对 Eq9–10/Alg1，POST 通过。未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2601-18261` — Daily `2026-01-28`增量；[exact-v1](https://arxiv.org/html/2601.18261v1) §2/3.1–3.4/4.1–4.2与Tables2–3。2+1+2=5，保护人口与真实step差额受影响深入；new-task Fisher rawgradient mask不认证历史知识或AdamW delta，α配方冲突隔离，局部保持/可塑性、统计成本和回退近正文。作者与jan28_review必要Source通过；resume_20260128_audit改后字面PRE通过，root授Ch29窄锁，作者已顺读实际正文/完整邻接，resume_20260128_audit已实际读正文、完整局部邻接与自身note，POST通过，窄锁释放。未核实现或复现，非DAY。
- `SF-2026-ARXIV-2601-18255` — Daily `2026-01-28`增量；[exact-v1](https://arxiv.org/html/2601.18255v1) §3–5/Alg1/Table1/B.2。2+1+2=5，temporary anchor探测/恢复与rawgradient projection受影响深入；不采curvature/do-no-harm/有限步无遗忘保证，四任务反退、anchor/SVD预算与旧路径近正文。作者与jan28_review必要Source通过；resume_20260128_audit joint字面PRE通过，root授Ch29窄锁，作者已顺读实际正文/完整邻接，resume_20260128_audit已实际读正文、完整局部邻接与自身note，POST通过，窄锁释放。未核实现或复现，非DAY。

- `SF-2026-ARXIV-2601-18175` — Daily `2026-01-28` 增量；[exact-v1](https://arxiv.org/html/2601.18175v1) §2–4/6/8、A.3/A.6/A.8。2+2+3=7，采用固定 Markov/终止/可成功的 exact success-conditioning χ² conservative operator；一步 expected relative advantage 与真实整体收益分开，无 forced exploration/有限 SFT 保证。§5 与 A.8 的 M ratio 方向不一致，通用 stochastic finite-fit bound 隔离；proxy-threshold alignment 与采样/验证成本近正文。jan28_review 已实际必要原源/owner/PRE及完整局部正文/邻接/自身末注POST通过，不授日级完成。未核 artifact 或复现实验。

- `SF-2026-ARXIV-2601-06786` — Daily `2026-01-14`；[exact-v1](https://arxiv.org/html/2601.06786v1) §3–6/Algorithm1/Tables1–4/Limitations；2+1+2=5，成功 reasoning/全轨迹 yes-no eval 数据路由差额深入。共享自评非外部 truth，ranking/绝对/OOD 概率与反退、额外采样/验证/TS/合并和自评调用成本近正文；不采用未读完整 loss 或 AID 执行 recipe、不授普遍 collapse 因果。root 必要源与 actual owner PRE通过并授本段/自身note窄锁；作者正文与完整局部邻接已顺读，root 非写者已实际顺读正文174、完整158–193邻接与本注1205，POST通过，窄锁释放。未核 artifact/复现，非日级验收。

- `SF-2026-ARXIV-2601-07155` — Daily `2026-01-14` 增量；[Veto exact-v1](https://arxiv.org/html/2601.07155v1) §3–5/AppendixA，2+1+2=5，同prefix归一PoE target与fixed-Q梯度分支差额深入。A3明示本步Q固定不等artifact autograd核过；A1 loss项极限、A2 fixedpoint、linear schedule与RL桥不作一般保证，模式遗漏、教师错误及额外rollout/scoring/search费用近文。Qwen2 .5B/7B与Gemma2 2B/9B、2H100/3epochs局部实验，precision/完整预算未披露；未核实现/复现。peer必要原证/actual owner完整邻接PRE通过；作者正文、完整局部邻接及本注已实际顺读，root非写者实际266–295完整邻接、新正文276–278及本注POST通过，窄锁释放；非DAY。

- `SF-2026-ARXIV-2601-05913` — Daily `2026-01-13` 增量；[SubDistill exact-v1](https://arxiv.org/html/2601.05913v1) §3.1–3.2/4/5；2+1+2=5，centered subspace/逐层energy差额深入；margin非gold/PCA猫任务反侧/维护成本近文，不采用未核证明。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-04465`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04465v1) §3–4/Table1–3/AppC。采用definition-trained冻结input-token接口；不采lossless语义、事实新增或否定提高precision。4bit Llama3.1-8B/Hotpot1k/Gemini judge与100人工、200epoch及定义成本保持受限。独立必要证据/owner PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2602-20816` — Daily `2026-02-26`；[Tail-Aware Distillation exact-v1](https://arxiv.org/html/2602.20816v1) §2 Eq2–4/§3/Table4。2+1+2=5，rank-based tail 内部监督与总质量接口差额深入；不采逐步单调/普遍收敛，K 饱和反退与完整 forward/训练费用、gold 分支共存近文。非原 packet 作者必要原源/actual owner PRE 通过，root 授窄锁；作者写后正文/完整邻接及自身末注顺读，root 非写入者 actual POST 通过。未核 artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-22508` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22508v1)，gold-anchored phase重写/rawteacher controls与共享judge/条件人口。2+1+3=6，具体owner差额深入；限制、反侧、完整费用与原分支回退近正文。root实际必要原源/owner PRE通过并授单段窄lease；作者正文/完整邻接/自身末注已顺读，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-17951` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.17951v1) §4.2–4.3/Eq12–16、§6.2–6.4/Table5/7/8及H.6必要假设。2+1+2=5，共享多层projector/depth-prefix容量具体缺口深入；shared非梯度必同向、层选择反退、#model×batch×steps非matchedFLOPs及teacher费用近正文，不授VLA物理安全。root必要source/actualowner PRE通过，作者正文/完整邻接及自身末注实际顺读、限定diff-check通过，root非作者实际POST通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16066` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16066v1) §2/3.1–3.2/4/Fig7/§6限制。2+2+2=6，消费反馈与学习产生feedback的具体target角色差额深入，部署无私有GT、非唯一归因/永久知识/自评真值、预算及退路保留。root必要source/actual owner PRE通过授一段窄锁；作者正文/完整邻接已顺读，root实际正文/完整邻接/末注非作者POST通过，窄锁释放，未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16488` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16488v1) §4.3–4.4/5/6.1/6.4/7。2+2+2=6，错误turn替换的Q-priming supervision与existing information-equivalent view的差额深入；static goal/私有GT造题与公开部署、generation steps非总预算、问句效用和共同训练反側保留。root必要source/actual owner PRE通过授一段窄锁；作者正文/完整邻接已顺读，root实际正文/完整邻接/末注非作者POST通过，窄锁释放，未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16093` — Daily `2026-02-20`；[DiSC exact-v1](https://arxiv.org/html/2602.16093v1) §3.2–3.4/4.3/5.2/6.2及B有限训练条件。2+2+2=6，真实suffix对齐forward KL与on-policy蒸馏的接口差额深入；冻结teacher、信息不等truth、能力退步容限/预算与KL相关非普遍保留在正文，不授无遗忘或production加速。root必要源/actual owner PRE通过授一段窄锁；作者正文/完整邻接已顺读，root实际正文/回接修/完整邻接/末注非作者POST通过，窄锁释放；未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-12687` — Daily `2026-02-17`；[calibrated uncertainty distillation exact-v1](https://arxiv.org/html/2602.12687v1) §2.3/Eqs4–8/Table1/4/A1–3。2+1+2=5，具体 owner gap 受影响深入，仅采用 known-label wrong-top1两坐标bounded质量转移，预算、反侧及回退近正文；不授 joint 语义、普遍质量/物理或完整约束保证。一般 unique projection/全约束证明中心争议仍隔离。root 必要原源/actual owner PRE通过并授窄锁；root 已实际核正文/完整邻接与本末注，非作者 POST 通过，窄锁释放。未核代码或复现，日级未验。

- `SF-2026-ARXIV-2602-10815` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10815v1) §4/5、Tables1/5、§6及直接反側。2+2+2=6，具体评价反证深入；policy-defined outcome difficulty、uniform reward项≠KL全梯度、teacher CE人口与support/budget attribution近正文，不授同compute、所有OOD改善或curation普遍替代RL。root必要原源与current owner/邻接PRE通过授窄锁；root已实际顺读正文、前后邻接与末注，非作者POST通过，窄锁释放，日级未授。未核代码或复现。

- `SF-2026-ARXIV-2602-11149` — Daily `2026-02-13`；[Data Repetition exact-v1](https://arxiv.org/html/2602.11149v1) §2、§4/Table4。2+1+2=5，held-out CE/任务泛化与 memorization 非单调反侧深入；batch1固定updates、nested splits、benchmark选LR、独立run、BF16/8bitAdam/H10094GB24h，不等同固定tokens/FLOPs。采用诊断分账，不采用错误轨迹普遍无害或新数据可被完全替代的因果结论；未核代码/复现，root必要source/owner写前通过，root实际正文/前后邻接及末注非作者POST通过，窄锁释放，不授日级Gate。

- `SF-2026-ARXIV-2601-16547` — Daily 2026-01-27；[CORD exact-v1](https://arxiv.org/html/2601.16547v1) §3.2/Eq2、§3.4–3.5、§4/Table1与训练稳定性消融。2+2+2=6，跨模态同 audio student prefix 的输出分布接口缺口定点深入；不同于 Ch28 已有 prefix/KL 分责与本章 occupancy/跨 tokenizer 的分支。只吸收共同 prefix、条件身份与监督/结果分责，权重不认证语义，stop-gradient 路径不臆测，双路/rollout成本与fallback就近。未运行实现或复现实验；root 非作者实际必要源→262–264正文及248–272邻接、本注POST通过；日级Gate交本日独立复核。

- `SF-2026-ARXIV-2601-01362` — Daily `2026-01-07`；[exact-v1](https://arxiv.org/html/2601.01362v1) §3–4.2、Table1及相关局限。3+1+2=6，Design Delta 3针对 confidence/accuracy 分离的设计反证，不因语言数量加分；只采用高资源 SFT 跨语 confidence/accuracy 分离与 candidate-perplexity 校准身份。三种有限 2B～8B 模型、两套 29/42 语言多选协议，不授所有语言或开放生成保证；label smoothing 为受限目标分支，不采用原 CE=-KL 符号错误或 latent 因果解释，硬件/precision Not Disclosed。root必要原源/owner写前通过；root实际两段、前后衔接与末注非作者POST通过，未复现。

- Daily 2026-09-30，Experimental：[ThinkOPD v1](https://arxiv.org/html/2609.37044v1) §3–4/Tables2–5只支持group共享trace的TRD＋reward路由，稀疏兼容性评分不等dense KL或事实真值；[OLIVE v1](https://arxiv.org/html/2609.36246v1) §2–5/AppendixA只支持当前prefix后的teacher-text suffix CE、lossmask及有界异步lag，与exact-KL优劣无关。sep30_evidence_check已读必要精确原文并写入，root提供初始提案不替代本次读取；未复现，正文/邻接待root非作者写后复核。

- `SF-2026-ARXIV-2604-18963`：[exact-v1](https://arxiv.org/html/2604.18963v1) §3–6/Eqs. 5–11/Tables 1–4/Algorithm 1；Daily 2026-04-22。仅吸收更新 teacher 本身的任务效用、KL anchor 与兼容性目标分账，再独立评价 student；跨 tokenizer score 非逐 token 等价，受测错轨迹和有限模型不证明通用不可蒸馏或 IP 防护。校准与 GKD 成本、效用反向及保留原 teacher 回退同在正文。未复现实验；root 已对 exact-v1 与本次正文及邻接完成非作者写后复核，通过。

- `SF-2026-ARXIV-2604-10403`：[LIRA v1](https://arxiv.org/html/2604.10403v1)，Daily 2026-04-14；§2.1–2.2、§4.1、Appendix A.1/A.2 与 L。采用监督位置≠梯度路由、counterfactual 的 SAG 与 retain 的 SAG† 区别；不采用通用安全、因果表示完备或知识删除保证。写前必要 source→owner 与实际正文/相邻衔接写后独立核验通过（apr01），未复现实验。

- `SF-2026-ARXIV-2604-16423`：[exact-v1](https://arxiv.org/html/2604.16423v1)，Daily 2026-04-21；§2–4.2/Eq2/Table1 与 §5–7。采用 forward trait-vector 与输入 prompt 的梯度责任差异，activation-gradient 非完整 update、neutralize 非 trait 清除；coherence 退步与单 backbone/LoRA 边界保留。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-14010`，Experimental：[exact-v1](https://arxiv.org/html/2604.14010v1) §2.3–2.5 Eq5–13、§4.1–4.5。仅采用当前梯度平方 EMA / 可撤销 mask 与最终 AdamW delta（包含 decay）两类对象；不认定旧任务 Fisher、moment 回滚或通用保护比例。root 必要来源→实际 owner 采用与真实正文/相邻衔接写后独立通过；受测范围为大语言模型多任务SFT，未复现实验。

- `SF-2026-ARXIV-2604-15093` — [OpenMobile v1](https://arxiv.org/html/2604.15093v1)，Daily `2026-04-17`。采用 §3.2/4.1/Table3/B.2 的进展触发expert恢复与仅expert动作SFT/learner历史可见；monitor非truth、未隔离loss mask因果/同轨迹非同计算保留。复用 `V3_FINAL_BATCH_INDEPENDENT_AUDIT.md` 15093有效必要证据/owner PASS；本次root顺读真实正文及两侧、复用有效必要源审后写后PASS；未复现实验，不预支日级Gate。
- `SF-2026-ARXIV-2604-14164` — [TESSY v1](https://arxiv.org/html/2604.14164v1)，Daily `2026-04-17`。采用 §2.1–2.2/3.1–3.3/4 的共同prefix/逐span producer/boundary rollback监督artifact；标注非因果切分、跨tokenizer裁切非等价、GPQA退步保留。复用 `V3_ORDINARY_TEN_THREE_INDEPENDENT_AUDIT.md` §3有效必要证据/owner PASS；本次root顺读真实正文及两侧、复用有效必要源审后写后PASS；未复现实验，不预支日级Gate。

- `SF-2026-ARXIV-2604-08880`，Experimental：[exact-v1](https://arxiv.org/html/2604.08880v1) §3.1–3.3、§4.1–4.3、AppendixA/B/C。Qwen2.5各尺寸/不同teacher、math与15个预选BBH任务，4A10080GB、单run；BBH3:2 split与>30pp ICL gap选择限定适用范围。共同正确交集有合法隔离用途；去交集增加数量/难度不能纯归因rationale。原mix有效batch20 vs标准2造成10倍更新差，不能单称数据混合优越；1.3样本量比例仅局部观察，不采用普适阈值。本次必要原文与实际正文/相邻交接已由root独立复核通过，未复现实验。

- `SF-2026-ARXIV-2604-06628`（Status: Experimental）：[exact-v1 HTML](https://arxiv.org/html/2604.06628v1) §2.1–2.2、§3.1–3.4、§4–6 支持非单调 checkpoint 轨迹、固定640步的2.5k×8/20k×1对照，以及高LR/无衰减、低质数据、弱base与安全反例。主要20,480条Math-CoT、AdamW/5e-5/batch256/cosine/8epoch及所测模型条件不构成通用最佳schedule；matched steps不自动等于matched token/FLOPs。root已实际核必要原文、正文与相邻交接，写后独立通过；未复现实验。

- `SF-2026-ARXIV-2604-07466`（Experimental）：[官方 PDF v1](https://arxiv.org/pdf/2604.07466v1) §3.1–3.2、§4–5、Tables1–3 支持训练期辅助 byte 接口；teacher covering 概率实际使用近似，student 为并行位置 heads 而非 byte-AR。作者 tokenizer pairs、LoRA 与有限任务结果存在 IFEval 退化及任务排序反转；没有证明通用语言、任意 tokenizer 或 byte-student 能无损迁移，未复现实验。

- [Teaching Thinking Models to Reason with Tools](https://arxiv.org/html/2605.06326v1)（Status: Experimental）：Qwen3 4B/30B、竞赛数学与 4,325 个 RLVR 样本支持条件化 SFT→RLVR recipe；不能外推为通用 Agent workflow 配方。

- Evidence Sufficiency Boundary Training（Status: Experimental）：[arXiv:2609.01687v1](https://arxiv.org/html/2609.01687v1) §2–7、§9，Eq4–10、Tables1–4。
  同题四视图支持局部边界监督；Eq8仅限制gold-prefix score下降，不能证明答案identity不变。Qwen2.5-3B/LoRA、三multi-hop QA数据集、单正式seed；自动构造、不同baseline监督量/解码预算以及SEAL-style在多项指标更强的结果限制外推。没有在线gold oracle、全局最小证据保证或新领域验证。

- `SF-2026-ARXIV-2604-21927`（Status: Experimental）：exact-v1 支持把 trainable parameter subspace 形式化为 projected optimization，并显示 continual-learning 比较会随 adaptation regime 改变；证据限于披露模型、任务序列和 fine-tuning 深度，不给出跨架构最优 regime。https://arxiv.org/abs/2604.21927v1

- TailSFT（under-fit tail filtering as RL initialization；Status: Experimental）：
  https://arxiv.org/abs/2608.25756v1
  - 证据边界：作者结果绑定 OLMo-3 7B、数学/代码数据与特定 GRPO 后续阶段；不能外推为所有 SFT
    都应丢弃易样本，也不证明过滤器能识别数据真伪。

- Perception-Causal Distillation（arXiv:2607.28336v1；Status: Experimental）：https://arxiv.org/html/2607.28336v1
  - 证据边界：exact-v1 支持以同 perception state 的多 continuation success rate 和 teacher-student aware-span disagreement 重分配有限 distillation budget；两者不是 calibrated posterior，不能排除 teacher 共同错误、policy drift 或 reasoning failure。

- Simple Self-Distillation（sampling-shifted self-target；Status: Experimental）: https://arxiv.org/abs/2604.01193

本章将 SFT 定位为 demonstration imitation，明确 response-only masking、chat template、full/LoRA 参数化和 knowledge injection 边界。Preference ranking 与 reward optimization 留给第 31～34 章，Prompt 与 tool runtime 留给 Part VII。

2026-W10 的 CRISP/OPSDC 案例用于补全同-prefix context distillation、periodic teacher ownership 和
brevity/correctness/format 的评估解耦。其公开结果仍是单篇预印本的实验，且较早 revision 的部分准确率
差异受单路径答案格式 scorer 影响；正文不保留 benchmark 数字或固定 refresh recipe。

Primary-source 校验入口：

- Jason Wei et al., "Finetuned Language Models Are Zero-Shot Learners", 2021: https://arxiv.org/abs/2109.01652
- Victor Sanh et al., "Multitask Prompted Training Enables Zero-Shot Task Generalization", 2021: https://arxiv.org/abs/2110.08207
- Long Ouyang et al., "Training language models to follow instructions with human feedback", 2022: https://arxiv.org/abs/2203.02155
- Hyung Won Chung et al., "Scaling Instruction-Finetuned Language Models", 2022: https://arxiv.org/abs/2210.11416
- Mistral AI, "Ministral 3" technical report（Cascade Distillation case；2026 disclosure）:
  https://arxiv.org/abs/2601.08584
- Hyunjae Sang et al., "CRISP: On-Policy Self-Distillation for Reasoning Compression", 2026
  （Status: Experimental；历史事件为 v1 OPSDC，当前标题来自后续 revision）:
  https://arxiv.org/abs/2603.05433
- Memorization Dynamics in Knowledge Distillation（soft/hard KD 的受控 extraction evidence；不构成隐私保证）:
  https://arxiv.org/abs/2601.15394
- D-CORE（decomposition-aware tool-use SFT/RL；Status: Experimental）: https://arxiv.org/abs/2602.02160
- Data Repetition for Long-CoT SFT（Status: Experimental）: https://arxiv.org/abs/2602.11149
- Generalized On-Policy Distillation（Status: Experimental）: https://arxiv.org/abs/2602.12125
- ReOPD（multi-turn prefix replay；Status: Experimental）: https://arxiv.org/abs/2607.04763
- Weak-to-Strong Direct OPD（relative policy-shift transfer；Status: Experimental）:
  https://arxiv.org/abs/2607.05394
- Qwen3-Coder-Next Technical Report（scaffold-bound staged specialization 与 expert consolidation；
  Status: Experimental）: https://arxiv.org/abs/2603.00729
- Reinforcement-aware Knowledge Distillation（advantage-conditioned teacher anchor；Status: Experimental）:
  https://arxiv.org/abs/2602.22495
- AI Scientist via Synthetic Task Scaling（executable synthetic demonstrations；Status: Experimental）:
  https://arxiv.org/abs/2603.17216
- mSFT（Status: Experimental；heterogeneous task stopping 与 mixture-dependent rollback）:
  https://arxiv.org/abs/2603.21606

### Daily Books delta trace（2026-06—08）

- [arXiv:2604.03677v1](https://arxiv.org/html/2604.03677v1)（Experimental）：§2.2、§3.1–3.2、§4–5 支持 loss 位置与 corruption support 分开、full-sequence corruption→可选 response-only refinement 的条件分支。§3.3 与 Table1 的个别数值及 §4.2 的呈现存在口径差异，正文不合并这些数值；任务、模板与接收模型并非全面胜出。未复现实验。本次正文已完成作者原文/相邻章对读及根任务非作者来源与写后复核；报告日归属按独立日期审计的有据推断验证，不把 DataCite Updated 当首发动作。


<!-- daily-books-trace:SF-2026-ARXIV-2607-28336:start -->
- `SF-2026-ARXIV-2607-28336` — Daily `2026-07-31`；primary `arXiv:2607.28336v1`；Books review `books-review:SF-2026-ARXIV-2607-28336`。

  **已吸收的语义增量：** 新增证据边界：Shared-perception rollouts estimate PSR; teacher/student aware-span KL is a second witness; soft-AND deficiency reallocates a fixed distillation budget while DAPO stays separate. 该 delta 已进入 `books/part-04-training-system/29-sft.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28336:end -->

<!-- daily-books-trace:SF-2026-TAILSFT:start -->
- `SF-2026-TAILSFT` — Daily `2026-08-27`；primary `arXiv:2608.25756v1`；Books review `books-review:SF-2026-TAILSFT`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：训练时过滤已拟合 sequence，把梯度集中到 under-modeled tail，并用轻量诊断判断何时值得启用；并保留边界：只覆盖一个 7B 家族与特定后训练配方；不能推广为所有 easy sample 都应丢弃。 相邻章节对读：books/part-04-training-system/28-pretraining.md#L154;books/part-04-training-system/30-lora.md#L127。Pretraining 拥有通用 optimizer 轨迹，LoRA 拥有参数化更新空间；demonstration loss 的样本选择属于 SFT。
<!-- daily-books-trace:SF-2026-TAILSFT:end -->

- `SF-2026-ARXIV-2604-15574` — Daily `2026-04-20`；primary [Why Fine-Tuning Encourages Hallucinations and How to Fix It v1](https://arxiv.org/html/2604.15574v1)；6分实际owner gap必要深入。新增表达既知事实/获取新事实的目标分叉与 known-only 格式teacher约束；SLiCK Unknown只是20次接口采样未表达，attention-only低acquisition不证明唯一事实存储。3%vs15%是relative peak held accuracy drop非普遍hallucination率，name/UUID与layercosine仅受限诊断，保留可信replay/adapter及reference成本。root必要源→实际owner采用及真实正文/相邻写后复核通过。采用依据见 `papers/2026/04/_sources/daily-20260420/V3_PBRC_FACT_OWNER_PROPOSALS.md`。

- `SF-2026-ARXIV-2602-00425` — Daily `2026-02-04`；[exact-v1](https://arxiv.org/html/2602.00425v1) §2–4及C/D。5分针对监督粒度知识缺口深入受影响机制：完整历史输入与选段 loss 分开，采用长度归一 IG 强度/符号一致性及首尾保留，不授因果必要性或总训练降本。817条LIMO、受限Qwen/R1-distill与数学任务、IG额外前反向和分段依赖限定结果；作者归因与SFT GPU-hours未披露硬件，不合成端到端效率。未复现实验；root必要原源/当前owner写前通过，root实际正文及前后交接写后通过，日级Gate通过。

- `SF-2026-ARXIV-2602-04509` — Daily `2026-02-06`；[Model-Dowser exact-v1](https://arxiv.org/html/2602.04509v1) §3.1–3.3、§4及A.4/E.2/G，2+2+2=6，针对静态输出敏感性 mask 的具体知识缺口深入。采用 base synthetic prompts、随机反向敏感性代理与每层底部可训 mask，不授原语料等价、精确排序、有限步无遗忘或 AdamW 最终 delta 冻结。NVILA/LLaVA 的作者有限任务、N/R 准备成本及静态 support 限制保留；混合 CIDEr/EM 的 H-score 与跨 A100/H200 配置不作通用性能证据。root 必要原源→具体 owner 差额已核并授窄锁；root 实际正文/802–822前后邻接及1214源注 POST 通过，日级 Gate 待验，未运行代码或复现实验。

- `SF-2026-ARXIV-2602-04391` — Daily `2026-02-06`；[TrajFusion exact-v1](https://arxiv.org/html/2602.04391v1) §3–5/§7及A.1.2–A.1.3，2+2+2=6，针对错误轨迹监督角色缺口深入。只采用全 response NTP 与条件历史/expert-only loss 的分叉，固定 reflection、按最终答案分组、全失败题排除及采样/序列成本保留；最终答案验证不认证过程，同题数不授等 token/教师预算，Pass@1 Avg16不作Pass@16。jan01_v3 实际必要 source→owner 非作者写前核通过，root 授窄锁；jan01_v3 实际新增正文/前后邻接/末注 POST 通过，日级 Gate 待验，未复现实验。

- `SF-2026-ARXIV-2601-09195` — Daily `2026-01-16`；[ProFit exact-v1](https://arxiv.org/html/2601.09195v1) §4–6/Table1及A/B。2+1+2=5，监督 confidence gate/总T分母具体gap深入；只采用 detach 学生概率选loss位置、完整历史与梯度规模分账，不采高p必core/actual梯度全序。罕见实体反侧、预算和普通verified CE退路相邻。root实际必要源/现owner写前通过并授窄锁；作者已顺读新增正文及IG/梯度路由邻接，root已实际核正文、前后交接及末注，非作者POST通过，窄锁释放；未运行代码或复现实验，日级Gate未授。

- `SF-2026-ARXIV-2601-10141` — Daily `2026-01-17`；[SPF exact-v1](https://arxiv.org/html/2601.10141v1) Algorithm1、§4–5/Table5/成本与 Appendix A.3。2+2+3=7；单 refusal 冲突门→block 左低秩投影仅拥有梯度 proposal，不授 full population 安全或实际 AdamW delta 无漂移。残差、未见类别/大 k 反侧、非零 ASR 和额外成本相邻。未核实现或复现实验；root实际必要原源/owner写前通过并授窄锁，root已实际核两段正文、前后邻接及末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-10064` — Daily `2026-01-17`；[P-ALIGN exact-v1](https://arxiv.org/html/2601.10064v1) §3.2、§4–5 与 A.2。2+2+2=6，student prefix 判断→自身补全→gold 筛选的具体监督构造 gap 深入；不授最短 prefix/过程真值/总训练降本。任务长度反侧与准备成本相邻。未核实现或复现实验；root必要原源/owner写前通过并授窄锁，root已实际核两段正文、前后邻接及末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-10114` — Daily `2026-01-17`；[SCD exact-v1](https://arxiv.org/html/2601.10114v1) §5.2/6.2、Table1/7.1。6分checkpoint target schedule/固定studentSFT anchor mix具体gap深入；KL是risk heuristic、不授学生必超teacher或SFS/TFS恒等的理论增量，局部counter/probe预算近正文。未核实现或复现；root必要原源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2602-09483` — Daily `2026-02-12`；[exact-v1](https://arxiv.org/html/2602.09483v1) §3/Table4–5/B.6/E.5。具体 owner 差额受影响深入：IVA/GT-prefix alternatives conditional KL/ribbon mask；非完整 on-policy、零成本或全面胜出。root 必要原源/具体 owner 写前通过并授窄锁；root 已实际顺读两段、完整邻接与本末注，非作者 POST 通过，窄锁释放。未核代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-16819` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16819v1) §3/T4–5、§4.1–4.5与A3.2。2+2+2=6，实际行动接口迁移差额定点深入；保stitch联合变更、Easy50人口、HybridGym反侧和total预算，不授长度因果或全优。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接/末注已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放，未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-16953` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16953v1) §3.1–3.4/4.1–4.4/AppendixB；2+2+2=6，student-induced 难状态与慢反馈预算分配差额深入。F5固定drafts/simcalls/SFTpoints有限支持，不授全成本stage因果、任意Markov state或bug correctness；420k调用、GPU配置冲突与指标退步近正文。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注已顺读，非作者POST通过，窄锁释放；未核代码/复现，非日级验收。

- `SF-2026-ARXIV-2602-16660` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16660v1) §3/4.1/4.3/4.5–4.7及必要D1/2/4、E3/4。2+2+2=6，prompt-only表示辅助目标与response anchor分工差额深入；共线含反向、proxy非semantic/safety保证、层/λ/utility/翻译/judge及m语言batch与额外token成本近正文；不采单prompt免费或全部等预算因果。root必要source/actual owner PRE通过；作者及root非作者实际正文/完整邻接/自身末注已顺读，POST通过，锁释放；未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17186` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17186v1) §3.2/3.4/Eq2–9、§4.5/Table5、B/C.2。2+1+2=5，paired image/blur CE差的监督proposal差额深入；完整answer/context梯度、模型proxy、sample-only反退及额外scoring/训练成本近正文，不授客观MI/grounding或总计算下降。root必要源/actual owner PRE通过；作者实际正文/完整邻接已读，root非作者实际正文136–147/末注1304 POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17410` — Daily `2026-02-21`；[ILRec exact-v1](https://arxiv.org/html/2602.17410v1) §2.2–2.4/3.3、Table3、Appendix A.1。2+1+2=5，具体owner差额深入；内部层候选→KL/CF softtarget；非GT不等真负、原记号含糊/浅层反退/额外成本近正文。root必要原源/actual owner PRE通过；作者正文/完整邻接已顺读，root非作者实际正文136–150/自身末注1308 POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-17546` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17546v1) §4.1–4.3/5.1、Appendix C/D/J。2+1+2=5，具体owner差额深入；riskcritic在线调整NLL/fixedreference KL；pre/post信号、同judge盲点与ASR反侧/soft非hardtrust/额外成本近正文，不授普遍保证。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接/自身末注已顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-17565` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17565v1) §2/Eq3–10、§3.1/4/Eq19–23。2+1+2=5，同X/λ squaredridge的signedaffine与GCV具体差额深入；oracle非严格胜最佳ridge、GCV IID非OOD、分母guard/拟合求解费用与回退近正文，不推广LLM KL负权。root必要原源/actual owner PRE通过并授窄锁；作者正文/完整邻接/自身末注已实际顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。
- `SF-2026-ARXIV-2602-21669` — Daily `2026-02-27`；[DWA-KD exact-v1](https://arxiv.org/html/2602.21669v1) §3–4/Table3/AppG/Table10。2+2+2=6，跨tokenizer监督坐标与softwarp差额深入；softband非省完整矩阵、entropy/gate非truth、强化baseline/反退及额外训练成本近正文。root必要原源/actual owner PRE通过；作者实际正文/完整邻接/自身末注顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2601-08146` — Daily `2026-01-15`增量；[exact-v1](https://arxiv.org/html/2601.08146v1) §3–6、C、D.1–3。2+1+2=5，更新scope具体差额触发受影响命题深入；proxy competence、Circuit/NearZero条件分支、LayerNorm与总discovery成本近文，mean reference不是faithful counterfactual，test择优不授部署选择。root必要原证/actual owner PRE通过；作者已顺读实际新正文与完整邻接，root非作者实际独读397–430完整邻接/正文415及自身1357末注POST通过，锁释放。未核实现或复现实验，非日级验收。

- `SF-2026-ARXIV-2601-06803` — Daily `2026-01-14`增量；[Laser exact-v1](https://arxiv.org/html/2601.06803v1) §3–5、Appendix A/B/E/H，2+1+2=5，future-label支持域target差额必要深入；只采用shrinking support/detached self-target/条件hard监督结构，deterministic laser_end原文已定义，不自补singleton entropy或字面索引recipe，不授NTP必collapse/latent真实多路径。合成teacher/训练特权、MMStar及定位反侧、token数非端到端速度与费用近正文。root必要原证/actual owner完整邻接PRE通过并授Ch29单段窄锁；作者实际正文/完整局部邻接和本末注已顺读，root非作者实际完整346–390邻接/正文367/本末注1361 POST PASS，窄锁释放。未核artifact执行或复现实验，非DAY。

- `SF-2026-ARXIV-2601-08310` — Daily `2026-01-15` 增量；[ORBIT exact-v1](https://arxiv.org/html/2601.08310v1) §3.1–3.2/Eq5–12、Tables1–2及jointRL/OPD-offline反侧，2+1+2=5，budget-specific teacher identity与mode条件student prefix具体差额必要深入；两种训练corpora/三backbones/五评测分开，非Pareto/hardbudget或OPD普遍稳定保证，完整teacher/RL/merge/rollout费用近文。review_jan15_delta独立原源/actual owner PRE通过，root授单段+本note窄锁；作者已顺读正文完整邻接，review_jan15_delta已实际独读新正文/完整邻接及自身末注，actual POST通过，root窄锁释放，不授日级完成或复现实验。

- `SF-2026-ARXIV-2601-10348` — Daily `2026-01-17`增量；[T3S exact-v1](https://arxiv.org/html/2601.10348v1) §2.3/3 Eq3–11/§3.6/4.1/4.4–4.5 Tables3/7/8、AppA/E/G/H1–2。2+1+2=5，轨迹confidence proposal与AR loss排除/dLLM union corruption不同consumer差额受影响深入；gold/pilot/两checkpoint/teacher全费、线上谷底非保证、局部static对照/阈值及转移反侧近文。root独立必要源/actual Ch29:93–158 PRE通过并授单段窄锁；作者已顺读正文与完整邻接，root非写入者实际正文140、131–148完整邻接及本note1369 POST PASS，窄锁释放。未核代码/复现实验，非DAY。

- `SF-2026-ARXIV-2601-07224` — Daily `2026-01-14`增量；[PRISM exact-v1](https://arxiv.org/html/2601.07224v1) §2–4/Limitations。2+1+2=5，跨SFT/RL目标人口路由差额受影响深入；frozen-init有效GT response平均NTP单backward无update、7L矩阵norm浓度与corpus median/ties保身份，不授知识conflict/RL必需、动态刷新或普遍halfcompute。Table1 OOD Gini Pick75<GiGPO90、Clean89.74<GRPO92.31、Table3Random3.07×vsGini3.22×及probe+SFT+RL费用/回退近文。review_jan15_delta必要exact源与actualCh29:686–730/Ch27:1103–1144窄PRE通过、root授本章单段/自有note锁；作者实际正文与完整邻接已顺读，review_jan15_delta非writer实际新正文713/完整697–729及本注1373 POST PASS，root采纳并释放窄锁。当前abs v2ACL26无已有明确撤回/纠错，Jan13公告→注册03:57:46Z；未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-18734` — Daily `2026-01-28`补查；[exact-v1](https://arxiv.org/html/2601.18734v1)必要机制、评价与直接反侧见本日 `supplement-reviews-20261008.md` 与 `supplement-pre-resume-20261008.md`。2+2+2=6，具体owner差额受影响深入；仅采用正文最小接口与相邻失败边界，不授全性能/安全/公平保证。作者与 resume_20260128_audit 必要Source及字面PRE通过，root重授本章一段/自身末注窄锁；作者已顺读完整局部邻接与自身note，resume_20260128_audit实际POST通过，窄锁释放，非DAY。未核artifact或复现。

- `SF-2026-ARXIV-2603-07445` — Daily `2026-03-11`补查；[PACT exact-v1](https://arxiv.org/html/2603.07445v1) §2.1–2.3/3.1–3.2、§4.1–4.3/Table1–3/5与top-K token选择限制（SUP_CORE_07445.txt 108–161、179–246、247–437、534–550、551–673；未全读Table4/相关工作，无附录K），2+2+2=6，安全约束与确认owner差额定点深入。只采域内KL与双prefix reference分责，不授总mass保护、污染概率、全部utility或安全。review_mar11_continue实际必要Source与Ch29局部/交接及逐字PRE通过，root授本段/自身末注窄锁；作者已写，实际935–1018完整局部与466–474交接已顺读，写后963–980、本注及Source217–246回对；review_mar11_continue实际新正文、完整局部邻接及本末注非writer POST通过，root释放窄锁，不授DAY。未核artifact或复现。

- `SF-2026-ARXIV-2610-10426` — Daily `2026-10-09`；[CoTrace exact-v1](https://arxiv.org/html/2610.10426v1)必要方法/Algorithm1、Tables1–3及B/C直接反侧，2+2+2=6。当前adopted runtime fingerprint示教资格与单component验收差额深入，4B无参数收益、联合recipe混杂/冻结选择及全链费用近文。review_mar11_continue作者实际必要Source/owner/PRE，root非作者独核通过并授本段与自身注窄锁；作者新段/完整邻接及本注顺读，root非writer实际810–832完整局部与本人注POST PASS，窄锁释放。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-10332` — Daily `2026-10-09`；[TPD exact-v1](https://arxiv.org/html/2610.10332v1)§3–5/Tables1–7、A必要标注/loss/scoring，2+1+2=5。派生stage联合action监督差额深入，stage不持久状态/权限、budget条件/候选与标签混杂/openloop及全费用近文。review_mar11_continue作者实际必要Source/owner/PRE，root非作者独核通过并授本段与自身注窄锁；作者新段/完整邻接及本注顺读，root非writer实际192–211完整局部与本人注POST PASS，窄锁释放。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2603-12397` — Daily `2026-03-17`补查；[exact-v1](https://arxiv.org/html/2603.12397v1) 必要核心见本日SUP_PRE_SFT_TASTE_STEVO，2+2+2=6。固定QA/多行为差额深入；同QA非同tokens/compute、作者专家审校声明非独立验证、synthetic/Qwen3/no-think局部与真实adversarial未测限制近文。supp_mar17作者必要Source/实际owner与逐字PRE经review_mar17_18独立局部通过，root授两段及本人末注窄锁后实际写入；review_mar17_18实际非writer顺读134–165与本注1458、回对必要原证及逐字PRE，局部POST通过；不授DAY。未核代码或复现。

- `SF-2026-ARXIV-2603-17504` — [HypoTerm exact-v1](https://arxiv.org/html/2603.17504v1)§2–5/Tables1–6、§6直接解释反侧/§9及B/C数据计数；仅合成不存在术语与真实实体联合示教、teacher过滤人口/equal-count替换及held-out分验边界。Fixed-seed配置配对非独立seed复现；valid refusal、MMLU/safety反退与输出费保留，probe/SVD不授真实知识或能力不变。未核代码或复现。

- `SF-2026-ARXIV-2603-17368` — [PreSafe exact-v1](https://arxiv.org/html/2603.17368v1) §3/Eq1–5、§4/T1–3、必要A/C/D1–4/T7–8。仅teacher拒绝→query软信号→生成前表示auxiliary BCE/联合SFT接口，部署移除head非硬gate；保teacher/模型judge资格、攻击/过拒/能力反退与全费，不采only-after-CoT普律、真实决策时序/唯一因果或通用安全。未核实现/复现。

- `SF-2026-ARXIV-2603-18325`：[Autocurriculum exact-v1](https://arxiv.org/html/2603.18325v1)，必要§2–5/Algorithms1–5/Theorems3.3/3.6/4.5/相关Remarks及B.1/B.3/B.4关键组合。仅verifier引导教师查询与outcome ensemble分责，保realizable/完美teacher/verifier、终点非完整轨迹、stochastic vote、sequence coverage和ERMoracle费用；不授精确计数recipe、完整证明认证、单模型等价、PPO/GRPO或真实硬件加速，未核实现/复现。

- `SF-2026-ARXIV-2603-17884` — [DebugLM exact-v1](https://arxiv.org/html/2603.17884v1)必要§2/Eq1–6、§3/T1–4、Limitations/Ethics、A/T5、B/T6、C直接扰动与D对照。仅条件CE的来源标签读出及另训match/mismatch拒答接口；保分类非因果lineage、prefix非认证、对照输入不齐、原能力/任务反退、N10标签合集非单答案归因与全费边界，不授exact provenance/unlearning/无损安全或零成本；未核代码/复现。

- `SF-2026-ARXIV-2603-20116` — Daily `2026-03-24`补查；[exact-v1](https://arxiv.org/html/2603.20116v1)必要§3–5/5.4目标及对照，2+1+2=5。仅generic description/domain evidence/answer的typed target读出，格式不认证事实、teacher nonthinking vs1024thinking及额外数据/预算混杂、GraSP旧类13.3<13.5与普通verified示范回退近文；8H100 mixedprecision/vLLM为已披露，不填净费/精确dtype。不采普适保能力/纯tag因果或科学执行安全；未核代码/Figure6像素/复现，soleCh29不重复Ch31目标推导。

- SF-2026-ARXIV-2603-22908 — [DDSR exact-v1](https://arxiv.org/html/2603.22908v1)，必要III/IV/T1–V/F3–8及V限制；仅全target entropy/nt双teacher配权及output/gradient资格分责，隔离不同维梯度共同坐标/二阶实现、prototype记号与零熵fallback recipe，保teacher/人口混杂、task反退和全费用；未核实现/复现。

- `SF-2026-ARXIV-2603-24533` — Daily `2026-03-27`补充03-26自然日；[UI-Voyager exact-v1](https://arxiv.org/html/2603.24533v1)§3.2–3.3/Eq3–7/Alg1、§4/Fig4–9、§5。2+2+2=6，仅同任务peer匹配/failedhistory与responseNTP分责；保SSIM状态代理/异步反側、成功teacher前提、单调index与全费用。不采Alg1末端完整recipe、超人/预算普效或物理授权，未核artifact/复现。

- `SF-2026-ARXIV-2604-00223` — Daily2026-04-03补窗；[exact-v1](https://arxiv.org/html/2604.00223v1) §4.2–4.3/Eq6–9/§5.1–5.3，2+2+3=7。target-only match与full match区分，固定gamma阻断student-tail权重路径；同off-policy teacher responses、Dolly14k/512token、GPT2/OPT三对、五seed/best-val及gamma退化限定。未核artifact或复现。

- `SF-2026-ARXIV-2610-12995` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.12995v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models必要Source与逐字PRE经root独立定点通过后授本局部/本人末注窄锁，today_models已最小写入；root已实际顺读新增正文、完整邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文empty-task近似、detach梯度非loss值等价、质量切片与完整预算边界，必要位置与采用命题仅按本日对应family记录，未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2604-00829` — Daily2026-04-03；[LinguDistill exact-v1](https://arxiv.org/html/2604.00829v1) §3.1–3.2/4.1–4.4/5/6、Tables7–10。2+2+2=6，frozen teacher读取student K/V与来源监督资格差额；保α/T共变、OCR/DocVQA/语言反退及训练双塔全费，未授独立原teacher真值、所有能力保留或生产保证。独立PRE通过后root窄锁实写，reader实际正文/完整邻接/本人note nonwriter POST通过，未核代码/复现。
- `SF-2026-ARXIV-2604-08388` — [exact-v1](https://arxiv.org/html/2604.08388v1) §3–4.4/5–6；agentic prefix与verified专用completion混合适配，保quality-selected100/128epochs、BFCL子集/Overall/irrelevance及formal回归，不授全部恢复/擦除判定/净低费，未核实现/复现。

- `SF-2026-ARXIV-2604-10022` — Apr15补Apr14；[exact-v1](https://arxiv.org/html/2604.10022v1) §3–5.5/Fig8/AppA，2+2+2=6安全/训练context具体gap深入。只model×dataset复现与matched train/inference条件化再显现，保epoch不matched/coherence非全效用/100sample非trainseed，不授去trait或通用修复。root必要Source/date/actual owner/逐字PRE通过授两段+本人末注窄锁，作者已写并顺读完整邻接，root实际非writer完整邻接/本注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-12469` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12469v1)§3–5/§6、必要noise/model配置与robust/vulnerable反侧，2+1+2=5，target/input干预与任务/内部diagnostic分账差额深入。保full/QLoRA混杂、有限seed/消融、稳定attention非FFN因果及全费，不采普遍噪声阈值或无害保证。reader R18必要Source/R15 date/R21逐字PRE与R23实际正文、完整邻接及本人注POST通过；作者同步本人注并实际读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-12966` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12966v1)必要位置及边界见本日SUP；R51 Source/R28 date有效，具体owner单段差额受影响深入。仅采用上述最小接口/目标分责，保直接反侧、全部fees与原路径，不授普遍质量/无损/因果或生产SLO。reader R51必要Source/R28 date/R70逐字PRE/R72实际单段、完整邻接及本人注POST通过；作者仅同步本人注并实际读回，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2604-12044` — Daily2026-04-16补Apr15；[exact-v1](https://arxiv.org/html/2604.12044v1) §3.1–3.3/Eqs2–4/Alg1、§4.1–4.7、C2–3/D2/F，2+1+2=5。仅固定历史覆盖配权teacher与条件零增量筛除；rawcount/τ口径、Light质量反退、分类到LLM未验证及全费近正文。R82必要Source/R64date有效，resume_apr16_review已实际A44逐字PRE与本次真实单段/完整上下邻/本人注POST通过；作者仅同步此注并实际读回；未核实现或复现，不授DAY或复现。

- SF-2026-ARXIV-2604-14375 — Daily2026-04-18补Apr17；[modularCL exact-v1](https://arxiv.org/html/2604.14375v1) §4–8/Eq1–8/T1–4，2+1+2=5。teacher/student/router与commitfreeze分责，局部buffer非不重放/DP，expertretain非路由保持，容量增长/forwardtransfer与labelspace混合边界近文。独立reader必要Source/root接纳与date有效，作者actual owner比较，A30逐字PRE与root实际正文/完整邻接/本人注POST通过，指定窄lease释放；作者仅行政同步，不授DAY；未核artifact/复现。

- `SF-2026-ARXIV-2604-17289` — Daily2026-04-22补Apr21，supp_apr22_author_fresh；[exact-v1](https://arxiv.org/html/2604.17289v1) §3.2/Eqs1–5、§4.1–4.5/T1/3–5/AppB，2+1+2=5，混合β解释与owner差额定点深入。只采task/annotator身份的模型/均匀噪声观测似然分责，不授marginalaccuracy、参数恢复或输入级专长；v1合成口径/局部tie、标签与调参训练费/回退近文，后v3重要证据不倒填。root必要Source/A24有限日资格/实际owner/A23逐字PRE通过，作者仅指定两段/本人注保存，root非writer实际完整softvotes→新两段→多语辅助及本人注POST通过，窄lease释放；作者仅行政同步已发生状态；未核artifact/复现，不授日级。

- `SF-2026-ARXIV-2604-17535` — Daily2026-04-22补Apr21；exact-v1§3–4/Eq1–3/Alg1/T1–2与配置必要，2+2+2=6，CL rollout/CS token selfteacher的证据与局部梯度gap深入。未披露detach/完整sequenceKL桥隔离，7B TotalAvg56.61与分项均值冲突不补修数；RULER/LB与短窗反侧/完整费用ND保报告。fresh实际必要Source有效，root逐字PRE/指定位置通过并授窄lease，作者已写并顺读完整邻接；root实际非writer正文/完整邻接/本人注POST通过，lease释放，作者仅行政同步并实读回，不授代码/复现或DAY。

- `SF-2026-ARXIV-2604-17785` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17785v1) §3/Eq1–8/4/5.1–5.6与C/H/I必要，2+1+2=5，安全受影响forgetGA entropyweight与retainCE差额深入。分布entropy非语义/敏感重要性，权重总和非梯度/utility保留；KS不拒非删除、Agg/筛选口径争议与原分项反侧保报告，完整双人口训练/搜索费用近文。fresh实际必要Source与root actual owner/A52逐字PRE通过并授窄lease，作者保存并顺读邻接；root实际非writer正文/完整邻接/本人注POST通过，窄lease释放，作者仅行政同步并实际读回，未核artifact/复现或DAY。

- `SF-2026-ARXIV-2604-20835` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20835v1)A5必要机制/评价及直接反侧，2+1+2=5，A7具体owner差额深入。有限采用命题、失败退路与全费近正文，不授全主张/生产保证；非作者必要Source按A5 root/fresh具名结果有效复用，root实际现局部/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2504-20835` — Daily2025-05-01补Apr30自然日；[XS-CoT exact-v1](https://arxiv.org/html/2504.20835v1)必要§3–6/式1/Tables1–7，2+2+2=6，条件历史删除非loss-mask的具体TRAIN-SFT差额加深。保合成语音/代理judge人口、局部压缩质量及原ASR/翻译/指令回退、翻译/TTS/过滤/多阶段训练与生成全费，不授逻辑保真、普遍能力保持或墙钟收益。Newton§9必要Source/评分/逐字拟段通过，root核当前完整邻接后授唯一单段与本人注窄位；作者已实际保存并self-read，Newton§13实际非writer新段/完整两侧/本人注POST通过，root实际读回接纳并释放窄位。未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2610-20572` — Daily2026-10-16窗10-15；[CriticOPD exact-v1](https://arxiv.org/html/2610.20572v1)必要Source见本日唯一LIVE记录R6，2+2+3=7。只采错prefix恢复、反馈采样与无反馈student求分的surrogate分责；保长度预算反侧、teacher/改写/求分全费，不授无偏梯度或普遍恢复。独立reader A6逐字PRE/R9通过，root授指定两段与本人末注窄lease，作者已保存并读回；独立reader R11实际正文、完整邻接与本人注POST通过，root已释放指定窄lease；作者仅行政同步本注并实际读回。未核代码或复现，不授DAY。

- `SF-2026-ARXIV-2604-27715` — Daily2026-05-02补May1；v1§3–6/T1–9，2+1+2=5，offline prompt初始化/online更新差额深入。保flat-only崩溃、OOD/分域校准反退、uniform-sphere非真实校准证书与离线全费；未核代码/复现。root C14实际必要Source/owner/逐字PRE通过并授本单段及本人注窄lease，作者已按许可保存；作者已actual顺读完整新增/两侧/本人注；root C15非writer实际POST通过并释放指定窄lease，作者仅行政同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-23041` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23041v1)§3–7/Tables1–4/A2–3/A5–6/B1必要，2+2+2=6，Newton65/67实际Source/逐字PRE通过。仅teacher准备/MLP-residual重权/SAM与student验收，不采MI精确/expertness因果/数值熵界、teacher规模严格单调或免费可教性；保beststudent择优、全部搜索/训练费与局部反退。未看图/核实现/复现，版本绑定与回退为项目推断。root已协调指定单段/本人注；Newton§94真实非writer新增/完整两侧/本人注POST通过，已生效并释放指定窄位。

- `SF-2025-ARXIV-2507-07030` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.07030v1)§3.1–3.5/4.1/4.5–4.8/Limitations/A.1/Tables4–6，2+2+2=6，必要Source/具体差额复用Newton30实际非writer层；只采监督对象/可见输入与双consumer回归，保CII反向、分离对照训练不同及未来分阶段/全费用。不采事实忠实、共享普效或速度，未看图像/核实现/复现，版本绑定/退路为项目推导。Newton30/33必要Source/6分/具体owner/逐字PRE通过；root已协调本精确单段/独立marker/本人注，已按批准稿实际保存，Newton39已真实完整新增/直接两侧/本人注非writer POST通过，生效并释放本精确位；不代表整日DAY。

- `SF-2025-ARXIV-2507-00469` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00469v1)§3–4/Eq1–4/T1–5/A.1/B.2/T10/C必要，2+1+2=5，具体监督方向/共享prompt gap深入。仅采多方向target、有限帧candidate对比与训练期任务条件的共享prompt正则，不授视频生成密度、因果理解、正交/无遗忘；保任务顺序反退、目标组合非单调和配置/费用口径。未核全部图/B.4 API对照、实现或复现；root§45实际必要原域/当前owner/逐字PRE通过并授本指定窄位；作者已按许可真实写入并完整self-read；root§46已实际全文/完整直接两侧/本人注非writer POST通过，整合生效并释放指定窄位，仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-11182` — Daily05-14补May13；作者actual exactv1 §3–7/A1–2/A4–8/A22–23必要，2+1+2=5，unnormalizedTopKmass梯度/不同surrogate具体gap深入。保局部非全onpolicygradient、PI给定x条件/A5不采、prefixparser混杂、预算/ceiling与union全费；不授PI不可能/稳定无偏/净加速，未核实现/复现。root实际§3/5.1/5.2/6.1/A1/A4/A5/A7/A8及完整owner/逐字PRE通过；其余作者读域不冒称root已读。root授唯一单段/本人注窄位，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-11609` — Daily05-14补May13，作者exactv1§3/4/A1–2/A3模板/E必要；rootactual§3/4.1/4.3/B/D1/E必要域另列。2+1+2=5，JSDascent+teacherentropyhysteresis gap深入，保单侧bounded/PI兼容/terminalpotential不采、bestcheckpoint/step非全费、nogatemodelconditional与Minerva反侧；未核实现/复现，root实际必要Source/完整owner/逐字PRE通过并授本唯一单段/本人注；作者实际保存，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-11613` — Daily05-14补May13，作者exactv1§3–4/A配置/C–F必要，2+1+2=5，同prefix/z置换input的teacher-side校正gap深入；保posteriorcompatibility/投影非全局、teacher-only多surprisal/Jensen单侧、非causalcredit、LCB训练validation重叠/seed与全费。未核实现/复现，root实际必要Source/完整owner/逐字PRE通过并授本唯一单段/本人注；作者实际保存，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。
- `SF-2026-ARXIV-2605-12483` — Daily05-14补May13，rootactual exactv1§3/4/5/6/E必要Source复用，作者仅actualowner/最小PRE。2+1+2=5，reward投向/两阶段bridge gap深入，保samevocab/math-only、局部OPDonly反侧/题目SE/非同总compute与teacher全费，未核实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。
- `SF-2026-ARXIV-2605-11739` — Daily05-14补May13，作者exactv1§2–4/C/D2/F4必要，2+1+2=5，extrapolation验证门gap深入；保futurefinalnorm仅oracle/50train非heldout、过量scale退步、RL/OPD预算不同、state桥与全费，不授全局稳定或固定净速；未核F5全部/实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。

- `SF-2026-ARXIV-2605-13165` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13165v1)§2–5/T1/Limit/A1–4/C1–3/E必要、[v2受影响标注域](https://arxiv.org/html/2605.13165v2)，2+1+2=5/离线最早正确self-prefix与线上权限具体差额深入，readerR102独核。保GT/标注依赖、SD6/TG2与单seed/BF16/A100、AIME反退、T1/AppE冲突及全BoK/标注/训练费用；v2后到不作May14新事件，未核实现/复现。

- `SF-2026-ARXIV-2605-14323` — exactv1§4–6/Eq1–4/Alg2/T1–4及D/E/F必要域，2+2+2=6，仅chunk-code控制与搜索派生的联合监督接口。保训练GT/部署router分账、SG梯度、main/F搜索数冲突、预算/解释/能力边界；不采GDS神经最优、全部算术附件或执行recipe，未核代码/复现。

- `SF-2025-ARXIV-2509-03161` — Boyle，Daily2025-09-05补Sep4；exact-v1§3–6/T1–2必要，2+1+2=5，结构输入/双taskhead与冻结/更新权分责，保未来候选/混语/多任务与NA-RT反退、best配置/预算/Qwencheckpoint不齐和全费。不授生产推理加速/通用流程语义或suffix，未核代码/图像/复现；root§13实际必要Source/当前owner/25.1逐字PRE通过并授本精确位，已按许可实际写入；root§16已真实非writer完整新增/两侧/本人注POST通过，生效释放，仅同步既成事实。原fullfreeze的disabled gradients不认证实现可训练input embedding，本段只保所需输入梯度与完整费用。

- `SF-2026-ARXIV-2605-14967` — Daily2026-05-16补May15，supp_may16_author；[exact-v1](https://arxiv.org/html/2605.14967v1)§2–4/T1/F2–4、A3/T3–4必要域，2+1+2=5，token双端权重/格式引入顺序差额深入。仅采detached qΩ与实用clip分支，保学生校准非expert概率、一次分布空间与多步参数/固定KL不同、代码/低格式/retain反退与全部费用；不授任意预算最优/保旧，未核实现复现。

- `SF-2025-ARXIV-2509-03934` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03934v1)必要原域由Newton68实际§3.1–3.3/4配置及4.2–4.5/5/Limitations/A.2/B直接复用，2+1+2=5；作者未第三Source。仅同输入位置reference-KL与response-NLL分责，保共享梯度/输入支持非全能力、原式权限、CRAG/HellaSwag/IFEval/BioASQ反侧、4A100与额外forward/选择全费；不授解耦/全部遗忘消除或全局KL预算。未核像素/实现/原人口或复现；作者完整当前两侧已读，Newton78逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton81一次真实非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。

- `SF-2026-ARXIV-2605-29327` — Daily2026-05-30补May29；精确v1必要Source/唯一TRAIN-SFT初始化接口与A70原PRE由reader R123实际通过，首次2+1+3=6。仅宽度压缩module映射/统一channel初态→recovery→fold，保L2一般TV反例、主对照KL温度混杂与完整费用，不授eRank保能力/不可逆，未核实现/复现。root协调授05913完整反侧后/直接density首段前原单段+本人注，作者实际保存；唯一reader R124已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2025-ARXIV-2509-06096` — Darwin，Daily2025-09-10补Sep9；exact-v1 III/式1、IV-A/B/C/E、必要T1–6及V/VI，拟2+1+2=5，仅SSL代理buffer→旧teacher约束全适配→新teacher蒸馏旧基座LoRA→merge的阶段身份。保低SSL非原分布/旧行为、共享梯度与merge后状态、有限反退及1000评分/双模型/训练全费，不采完整冻结/优化recipe、临床用途或无遗忘/部署保证；未核图像/实现/训练复现。

- `SF-2025-ARXIV-2509-06795` — Darwin，Daily2025-09-10补Sep9；exact-v1 III/投影目标、IV/表I–IV、V-A–G/表V–VI、VI与B数值表VIII–XI必要域，拟2+1+2=5。仅候选行为方向的reference投影保留与阶段/数据支持分责，保符号/人口/未闭recipe、warm-up额外预算、局部安全效用反退及全费，不授方向稳定即真实安全/独立因果或净效率；未核图像像素/攻击样例语义/实现/模型训练或复现。
- `SF-2026-ARXIV-2610-25880` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R13必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，core B-R26唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25650` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R21必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R30一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25651` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R22必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R30一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-12108` — Bernoulli，Daily2025-09-17补Sep16；exact-v1§3–5/Eq1–11/T1–3/Limitations必要，正式2+1+2=5/唯一TRAIN-SFT Ch29。只同response初猜GT/后段outcome及冲突保RL的职责差额，保mask非参数隔离、clipping/ratio/实现配方未闭、局部消融与小差额/预算反侧和全rollout/双反传/reference费；不采一般收敛、忠实或净SLO。未看全部图像素/核实现或复现；Lovelace53必要Source/原5/具体owner及修订稿逐字PRE通过，root本轮fresh只授原三项窄位；原稿/独立marker/本注已真实保存，Lovelace55唯一actual完整正文/全部直接两侧/本人注POST通过，第11实际整合生效、指定窄位释放；仅同步既成事实，不第三Source/书段或授DAY。

- `SF-2025-ARXIV-2509-09926` — Carson，Daily2025-09-16补Sep15BJT；Zeno251首必要exact-v1，本人144一次不同角色缓存必要采用，正式2+1+2=5/唯一Ch29。只当前置信切hard/soft伪目标与样本资格门分责，保模型target非事实、支持/尺度/分母、过滤反退与全费；PDF式7两支资格门已闭，不重列转换缺门。v5新增理论不回填，不采天然校准/普遍OOD或净加速。本人未GET、全图像素/代码或复现；145原三项/完整两侧经Zeno283纯PRE、root本轮fresh窄位通过；本人已按原稿真实保存，Zeno288唯一actual完整nonwriter POST通过，本日实际I33生效/窄位释放；仅同步既成事实，不第三Source/书段或授DAY。

- `SF-2025-ARXIV-2509-11629` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11629v1) S3–5/T1–8、S7.1–7.2防御造数/模板、S8/T9必要域，2+1+2=5/唯一TRAIN-SFT Ch29。仅拟答摘要成为私有检查条件与最终监督/可见权限分责；保teacher已知类别/vanilla权限、filter单侧、tag与parser未闭、一般任务反退/少样本recipe和全费。未攻击实现/payload执行、全部敏感案例/图像素、源码训练或serving复现，不授安全率普遍保证/临床outcome或SLO。L187必要Source/原5/具体gap通过；L191原三项纯PRE及root本轮fresh指定窄位通过，Bernoulli按144原三项真实保存；完整新增/直接两侧/本人注已实际自读，L196唯一actual完整POST通过，I31生效/指定窄位释放，仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2510-01649` — Hilbert，Daily2025-10-04补Oct03；REFEREE exact-v1 III–VI/TI–VI直接必要，2+1+2=5，仅禁raw source下冻结表示/源模型统计与可变target读出保留对象gap。保原点收缩/矩分母guard与融合reset未闭、共享cov翻旧LDA边界/LL非语义保证独立反侧、ViTCLIP对ResNet预算/局部反退及全部训练编码统计回归费；不采完整recipe、noCF/隐私或全费线性保证。未核图像素、外部实现/weights或复现；PRE/POST仅据唯一reader真实结果。

- `SF-2026-ARXIV-2610-32943` — Daily2026-10-27，exact-v1§3/4.1/4.3–5/AppA/E必要，2+1+2=5，仅固定teacher/mapping下同teacher边际/不同studentnormalizer差额深入；不恢复先前错误joint信息说法。保温度/平均/collisionentry质量、norm校准非全程贡献保证、同业务局部反退与融合两student全费，不采推荐指标向LLM外推/普适最优。§4.2未采用完整排名；未核代码/复现，实际独核/POST见本日REVIEW。

- `SF-2026-ARXIV-2610-32501` — Daily2026-10-27，exact-v1 §3/4.2/5.1–5.6/G必要，2+1+2=5；仅双loss代理/local logdet/KL与FIFO当前batch权重接口。保Shapley非精确、unique解非任意fixedpoint/全训练收敛、缓存/JL/局部域、matchedseed主均值非全slice、统计proxy及全费；未核完整证明/源码或复现，不授旧知识保全。

- `SF-2025-ARXIV-2510-02312` — Hilbert，Daily2025-10-04补Oct03BJT；原2+2+2=6，R514唯一首必要/A490指定key闭合。只逐head/layer独立压缩teacher KV槽监督与无共同hardtoken身份/训练goldanswer和部署分责；保sharedteacher/sg非全程冻结、A负cos diversity/padding先用后定义/attn二normalise与排序未闭、C Llama3NL lambda0/noProjection、T1 SVAMP/Hard反退/复制baseline与T2异质passes、S5读出/cosine非因果。全trace/teacherstudent/answerattention/keypair/适配与latentanswer回归计费，不采知识无损/完整recipe/真实并行多路径或净SLO；未核全图像素/外部源码或复现，整体PRE/真实SAVE/fullselfread/唯一POST只本日canonical实际后到，本注不预签。

- `SF-2025-ARXIV-2510-07962` — Aquinas，Daily2025-10-11补Oct10；Godel R79 exact-v1 §2/Algo1/式1–8、§3/T1–6、B/C/F3–4首次必要完整消费，1168289B原件。2+2+2=6，仅同prefix E/A比值经expert支持mask形成固定softtarget回训E的监督接口差额深入；保选择/目标分责、无新增truth、数据/更新人口混杂、质量反退及双模型全费，不采RL等价强解读/因果瓶颈或普遍净速。未核全案例/曲线/外部代码或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-11588`：Popper，Daily2025-10-15补Oct14；完整消费Epicurus R13与旧必要反侧，exact-v1 §2.2/3/4/T3–5/AppD/M，2+2+2=6。仅policy类别化训练人口/CPT-SFT与运行时override交接；保数据额外量、referral/override反退及全费，不采动态撤销已实现/输入压缩净省费。未第二Methods/代码/复现；PRE/SAVE/自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-15516` — Daily2025-10-21补Oct20；writerexact-v1§3/4.1/4.2T1/5.1T2/5.2–3/7，Lorentz R16 key，2+1+2=5，teacher/student数据人口与总费差额深入。限CIFAR与Languini-GPTmini等作者条件，保2/3数据效率反侧、FOOD退步与CKA仅相关；不授任意KD规律或完整实现/复现。

- `SF-2026-ARXIV-2606-19120` — exact-v1 §2–5/A/C/E.2，2+1+3=6深入；仅sameprefix分段teacher-context/invalidfallback权限，保prefix非纯图/PALR构造与valid人口/sameprompt局部/反退全费，未核实现或复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-19327` — exact-v1 §2–3/T1–6/A/C.2/D必要域，2+1+2=5深入；仅criteria作privileged teacher上下文而非scalarreward，保generator非必要/错误rubric/非等预算与context描述未全齐，不采完整recipe、所有多样/无遗忘或医学结论，未核code/复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-17475` — Daily06-18补Jun17，5分，消费root§57首次必要III–VI。仅source子集-v-共享连续权重/scale与BNbuffer完整产物分责；保ETH3D参与选择、跨架构只source身份、阶段2混杂/局部反退/原训练及搜索全费。未核代码/复现，不采全局最优或净SLO；sole整体PRE§70通过，作者已窄SAVE；实际POST待后到记录。

- `SF-2026-ARXIV-2606-18089` — Daily2026-06-18补Jun17；exact18089v1，消费sole§122必要2–5/T1–3/C1/C3/F/I。仅hierarchicallatentselection受限识别/一致witness-v-分布、atomicinventory和可达event的成功富集；非所有SFT不可能/PG有限收敛/真实module因果。Llama3.1-8B24skill10router合成、SFT缺atom后RL下降、compound-v-atomic预算/筛选差与短ngram异资产相关反侧保留，hardware/precision/总墙时SLO未披；未核全附件证明/code/复现，原5不变，sole§126完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2026-ARXIV-2606-18101` — Daily2026-06-18补Jun17；首公开v1 Date/原5保留；当前v3已知correctedclaims仅消费sole§127受影响域3–7/T1–6/C/T7–8，不全旧新diff。只prefixcompletion-v-confidence/整份KLweight与AppC .95/.05 EMA资格，α.5失败weight可1.5；联合72.23-v单gate69.97/scale70.19及62-v436step纠偏不倒记原日或等预算。6990/8H800/1epoch/112披露，precision/完整wall/SLO未齐；未核code/复现，sole§131完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2026-ARXIV-2606-18195` — Daily2026-06-18补Jun17；exactv1，sole§132必要3–4/T1–9/C/D1，本作者本节actualowner。固定initialteacher/pass8correctfilter/Sudoku .25、Kt-v-actualstudent transition与边缘-v-joint分开；.05clip、bestcheckpoint/长度/比较预算和崩溃保留，LLaDA8B/r128α64/4GPU型号未披及全部teacher/verifier费，未核code/复现，原5不变，待sole一次PRE/actualPOST。

- `SF-2025-ARXIV-2510-21631`：Daily2025-10-28补Oct27；exact-v1必要层、2+1+2=5，R20通过。仅固定k的反事实边界补样/teacher验证权限，保FIM方向与Hausdorff全boundary前提不自动成立和全费；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2026-ARXIV-2606-20196` — Jun20补Jun19，canonical§129/B1 exact-v1 §3.1–3.4/Eq1–14、§4.1–4.5/T1–8首次必要复用。2+2+2=6，仅离线合成source bank接持续无标签stream的匹配/保持边界，非一般SFT目标或请求临时delta重置；保farthest退化、blend联合归因、源派生物非DP。ResNet50/ImageNet-C severity5/5runs、CCC9runs仅作者条件；3090同batch/loading stride1 FPS284.9→106.3与GPU9.32→15.94GB反侧，不把offline蒸馏费排除作免费。未核代码/复现或LLM开放流量；root§132完整稿PRE及本窄位授权后真实保存，独立POST仅以后到实际记录生效。

- `SF-2026-ARXIV-2606-24747` — Daily2026-06-25补Jun24；[exact-v1](https://arxiv.org/html/2606.24747v1)§4.1–5.2/F4–7/6/A必要Source R14，2+1+2=5，唯一TRAIN-SFT的区域平均KL/完整prefix与压缩能力分验差额深入。保λ区域总权重非逐token等权、teacher自标非truth、LoRA/scope/格式/累计预算混杂与16%通用能力反侧，不采普遍scalinglaw。未核实现/复现；sole reader R42完整逐字PRE与root精确窄位后真实保存并完整自读，R43实际完整正文/直接两侧/本人注POST通过，指定窄位释放。

- `SF-2025-ARXIV-2511-01170` — Daily2025-11-05补Nov04BJT；[DART exact-v1](https://arxiv.org/html/2511.01170v1)§3–4/T1–3/A1–3必要，2+1+2=5，仅同源长短端点参数插值→候选producer族→单模型SFT差额深入；[current-v2](https://arxiv.org/html/2511.01170v2#S3.SS4)仅受影响§3.4–3.5/紧后4.1开篇窄核，min→max不冒原v1已正确或Nov04新revision/重评分。保alpha代理非逐题最短、弃题/过程truth、81.2% ACT及5.33倒数非wall、质量反退/多网格与全费；未核图像素/全prompt/源码或复现，不采全局最优/无损/生产稳定。完整PRE/实际SAVE/fullselfread/sole磁盘POST仅依本日canonical真实后到事实，本注不预签。

- `SF-2026-ARXIV-2611-03023` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.03023v1)，2+1+2=5。首次必要/日期/actualowner及完整稿采用本日独立REVIEW R179具名实际读域，作者不冒称重复附件；仅采同内容/同span权重的依赖结构对照，非runtime图执行/因果、部分过程反退与全费。未核代码、复现或生产SLO。root已授本段+本人注窄位；作者实际SAVE后完整自读新增与直接两肩，实际POST以后到root记录为准，不预整日完成。

- `SF-2026-ARXIV-2611-02746` — Daily2026-11-04；nov04_admission_calibration首次必要读[ReplayMOPD exact-v1](https://arxiv.org/html/2611.02746v1)§3–4、§5设置/主控制/预算/recovery/关系对齐/安全与费用反侧、§6限制及AppB precision，2+1+2=5；复用本日RESEARCH606/独核exact-v1准入，不倒灌current-v2或重做全diff。仅教师可用性/前student已失能力不可恢复与每旧域监督份额；保bK(K−1)/2、内部对齐非稳定必需、单家族/域序、newest/合法遵从与parser/评价权重反侧及全部费用，不授恒定总费、无遗忘或分段consolidation已验证。未核全部附件、实现或复现。root R206完整PRE并授self-generated replay endmarker后/NORACL前单段及本人注；本人已实际SAVE并完整新增/两肩/本人注自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-02461` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02461v1)，2+1+3=6。root R211首次必要/日期/actualowner与完整短稿复用，作者不重Methods，不纳分子应用结果。只部分报告事件的有序digit分布/边界子树likelihood，保constrainedsupport/报告机制、有限精度/一致prefix、局部logit非参数隔离及完整路径费用；不授百万值Transformer总复杂度、全校准或免费训练。未核代码/复现，按授权真实SAVE并完整新增/两肩/本人注自读，actualPOST以后到root记录为准。

- `SF-2026-ARXIV-2611-01568` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.01568v1)。消费root R247首次必要§3全core/目标梯度、§4设置/匹配控制/反侧与效率，2+1+2=5。仅current search边界与initial margin衰减的监督人口接口；保frontier对手不固定、privileged teacher/未访问支持、target直接梯度非概率、weighted非全局无偏和全费，不采未完整核的全部inclusion proof/附录。作者实际读指定owner完整前后论证，root完整稿PRE后按窄授权SAVE并完整新增/双肩/本人注自读；实际POST待root，不预I/DAY。未核代码或复现。

- `SF-2026-ARXIV-2611-02839` — Daily2026-11-04（Nov03BJT）；[CARE exact-v1](https://arxiv.org/html/2611.02839v1)，2+2+2=6。root首次必要读§3.2/5.1–2 evidence blinding/归因、6.1 first-error截断/修复/独验、§8同period控制与§9限制（823–880/1258–1349/1446–1665/2562–2675/2840–2870/3058–3085），作者不第二Methods；uniquev1/registeredNov03 10:02:26Z联合公告限日依据留canonical。只refine HERO原首段的最早缺陷责任与decision-time事实资格，保teacher事后定位非事后事实倒填、验证模型会错/非全axis oracle、局部修复非整条反事实修好。生产五轮harness/version混杂、最新559SOP test不证历史SOP/全TCO，不采跨SOP净部署保证；数据/归因/修复/验证/全部训练回归费保。root实际SCOPE/HERO双段与GUI-SD后肩授仅数句，旧HERO两段/SF全保，作者实际SAVE并完整改段/两肩/本人注自读，actualPOST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-00450` — Daily2026-11-04窗Nov03，2+2+2=6；`nov04_source_slice`首次必要[slice42 exact-v1](https://arxiv.org/html/2611.00450v1) §3.1–3.4/Alg1/Eq1–7、§4、§5关键解释/共享teacher八pairedseed控制与§6、A实现和D精度/全费必要。仅独立memory分布与base+memory残差目标的consumer mismatch；保理想support解不授有限network收敛、全recipe变teacher/objective/readout、共享teacher优势CI跨零且repair/preservation取舍、不授teacher事实/参数内可寻址撤销。Construction retained assets不等onlinepeak/全部费用，BF16memory仍增Base时费；全部retrieval/index/teacher/cache/训练、scale搜索与逐token读出回归全计。未核全附表/协议repo、代码或复现；root完整3句/actualowner窄PRE后本人实际SAVE并完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-01517` — Sagan，Daily2025-11-05补Nov04BJT；[NSYNC exact-v1](https://arxiv.org/html/2511.01517v1)III–VI/Eq1–2/TI–V必要，2+2+2=6，正/合成负/anchor三路rawgradient与optimizerdelta分责差额深入。保anchor回引负方向有限反例、非语义解耦/Adam几何、Mean同时改prompt/各style及LoRA反退、不同输入支持和A100训练/A6000成本分账，全造数/三路反传/回归付费；未核图像素/源码/生成或训练复现。PRE/实际SAVE/fullselfread/sole磁盘POST只依本日canonical后到层，不预签。

- `SF-2026-ARXIV-2606-26466` — Daily2026-06-27补Jun26；[multilingual SOLAR exact-v1](https://arxiv.org/html/2606.26466v1)sole R70首次必要§2–4/E1–5/T1–10/A/D1–5，2+2+2=6。只teacher-forced soft-token mean/detached pivot与离散部署分责，保共享参数/英语CE非冻结teacher、CLC非process真值、强度/温度与语言退步、decode非trainseed/异预算及全费；未核实现/复现，actualowner/PRE/SAVE/POST以后到真实层为准。

- `SF-2026-ARXIV-2611-04958` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice首次必要exactv1 §2–6/A及S21实际owner/完整PRE，仅shared target变换与teacher-only完整reference分责。保1.7B Avg提高而Pass不变、共同条件混杂/AllShuffle反退、单seed/50steps非等token算力、硬件精度ND与全部费用；未核实现/复现。按sole同次PRE收窄1.7B后窄SAVE，完整局部与本人注自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-05287` — Daily2026-11-05窗Nov04，2+2+2=6；本人首次必要exactv1 §3–5/A/B2/C–H相关域，nov05_source_slice S28独立必要/actualowner/完整PRE。只同falsefact framing、beliefproxy/输出与跨域行为分责；保H七facts sycophancy可分/其它persona非逐项稳定和服从措辞替代解释，强prior选择/七与二fact子集、IFEval退步/StrongREJECT不一致，未知新事实/训练配置ND及全部费。未核实现复现；按solePRE具体化反侧窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04632` — Daily2026-11-05窗Nov04，2+1+3=6；消费nov05_source_slice S60/S61唯一必要/actualowner/完整两段PRE，[exact-v1](https://arxiv.org/html/2611.04632v1)。作者实际读完整双肩接受；仅已授最小段，保fixedcontext/逐轮精确最优与positiveoverlap，SR/c混合非raw product、prior非causal、raw/online/任务切片反侧及ND全费。未核实现或复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-05003` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.05003v1)，2+1+3=6；sole S76原证/S78理论受影响深入及完整PRE；仅frozenanchor候选pairmargin与共同非负shift，保top128软非硬/训练anchor非独立retain/局部退步与全费；C1 forwardKL梯度替换、六范式统一/fullyresolve中心争议隔离不授通过；作者亲读完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到记录，不预I/DAY；未核实现/复现。

- `SF-2026-ARXIV-2611-04081` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04081v1#S7.SS1)，2+1+2=5；sole S81原证纠错深入/S82实际gap完整PRE；仅冻结teacher下投影/不留learned projector与有限点JL资格，保QwenAll反退/多目标混杂/全费；21.1%只是trainable参数占比非实测提速，D3全部detach后s梯度恒1不学relativeuncertainty/共同负移未消，中心稳定性解释隔离。作者亲读完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核实现或复现。

- `SF-2026-ARXIV-2611-03953` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.03953v1#S3)，2+1+2=5；helper S106必要/S107实际gap完整PRE，仅full student与冻结专家方向系数共同OPD路径，保freeB非affine-span限制/实际materializedW与zero-decay等价、纯SGD非Adam/clip、四格/分项反退/恢复度非accuracy及全部费用。作者亲读实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核实现/复现。

- `SF-2025-ARXIV-2511-05704` — Daily2025-11-12补Nov11；TabDistill exact-v1 §2–4/A必要由same sole R84首次实际备、writer消费，2+1+2=5，仅支持集表示→全child参数制备/部署消费者gap深入。保label监督/固定encoder、共同排列坐标与同D_N选择非独立验证、Eq2符号/shape未闭、teacher/child及基线反退和全部encoder/映射/搜索/后训费；不采完整KD等价、泛域fewshot/无损或净服务保证。未核全B/图像素/代码或复现；完整PRE/实际SAVE/fullselfread/sole磁盘POST只本日后到真实层，不预签。

- `SF-2025-ARXIV-2511-07110` — Daily2025-11-12补Nov11；Two Heads/CMM exact-v1 Methods/Alg1/主T1–7及限制必要由same sole R95首次实际备、writer消费，2+2+2=6，仅layer/task/data分配多student监督-v-汇合consumer gap深入。保NFP参数扰动非feature唯一因果/归一量纲、三轴非正交、phi几何非Hájek统计/负分零轴未闭、全experts运行、1.9/.3s-v-120/20ms冲突与全部费用；不采金融应用、完整recipe/无损或普遍净速。未核图像素/代码或复现，完整PRE/真实SAVE/fullselfread/同sole实际POST只后到本日层，不预签。

- `SF-2025-ARXIV-2511-08901` — Daily2025-11-14补Nov13；exact-v1 Methodology/数据构造/T2–8/A1–2/C1及精确TeX必要，2+2+2=6，R35首次必要消费，只采sameclass动态样本匹配接口差额深入。保MS→RGB派生pair/teacher-gallery、minKL非更难、manytoone非双边coupling、A1负熵符号/softmax+cost与Eq18未闭不采、2080Ti/200epochs/B128/六组合与F1-v-OA/并列反侧及全费；不授OT最优/弱语义必更远或端到端免费。未核实现/复现；PRE/窄位/SAVE/fullselfread/sole实际POST只后到事实。

- `SF-2025-ARXIV-2511-09469` — Daily2025-11-14补Nov13；exact-v1 Eq1–14/实验/T1–7，2+1+2=5，R39首次必要消费，仅NL+SE预测投影teacher残差/双mask与去aux部署接口深入。保DATW负entropy方向/近零归一/logitcos非平移不变/detach未闭不采、非纯架构知识、HMDB三split/EPIC/K400与T4/T5不同student/teacher反侧和全费；不采同FLOPs等时延/最优teacher仲裁，HW/precision/epoch/repeat未披，未核代码/复现。PRE/窄位/SAVE/fullselfread/sole实际POST只后到真实层。

- `SF-2025-ARXIV-2511-06575` — Daily2025-11-12补Nov11；CoFineLLM exact-v1 §2–5/Eq1–4/Alg1–2/T1–4/B T5由sole R242首次必要、writer消费，2+2+2=6，仅CE外correct-in-set gate/竞争罚项与实际set消费者gap深入。保实际HardIndicator-v-文字sigmoid、周期阈值/训练用cal非独立最终cal、未披D+1quantile/ties及9/11反侧、scenario非step独立、OOD非exchangeability、有限BabyAI与实机演示分责/全费；不采精确安全/全程无冲突/原能力无损。图像/视频/代码/实机/实训未核，PRE/授权SAVE/fullselfread/solePOST以后到canonical。

- `SF-2025-ARXIV-2511-13052` — Popper，Daily2025-11-19补Nov18BJT；LfU exact-v1事前2+1+2=5/R133，§3–5/T1–6/A1/D与浮动Alg1–2/T10标准，R134首次C3关键词安全测量/零步反侧由writer消费。仅当前loss诱导辅助扰动→当前clean hidden detach参照的TRAIN-SFT producer差额深入，保内步冻结/外LoRA适配、未闭初始化/zero/highorder不补recipe、旧能力/强扰动反退和全部训练回归费；不采全域无遗忘/安全或免费鲁棒，未核代码/全E-F/图像素或复现。完整PRE/真实SAVE/fullselfread/sole实际POST只本日后到事实，不预签。

- `SF-2025-ARXIV-2511-13021` — Popper，Daily2025-11-19补Nov18BJT；PragWorld exact-v1 §3–7/A3/A8/A10，事前2+1+2=5/R184，R187标准/唯一TRAIN-SFT gap与公告通过；仅任务zero-out选MLP层→label-probe CE或activation范数罚的辅助目标分支深入。保任务/干预依赖非层本体真值、选层独立留出/生成与非目标能力、flip/invariant和成组分母/语用标签、相关变体及全部制备选层训练判分费；不采唯一内部world model/普遍有害层或免费无损，不复制另一owner评价章；未核源码/复现/全部23页。完整PRE/实际SAVE自读/同sole磁盘POST以后到真实层，不预签。

- `SF-2026-ARXIV-2607-00465` — Daily2026-07-03补Jul02；exact-v1 §3–5/B1/C3必要域，2+1+2=5，sole R19 Source/fresh-iid Beta反证。仅history祖先mask+路径位置与loss mask分离差额深入，保BLS非全高阶、同均值tree law/未核code、VC proxy与全费。不采shape唯一因果/普遍鲁棒，未复现。same sole完整PRE/指定窄修已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R28已通过、指定窄位已释放，不预日级。

- `SF-2026-ARXIV-2607-00634` — Daily2026-07-03补Jul02；exact-v1 §3/4.2/5.2/6/D必要，2+1+2=5，sole R31 Source。仅source-target objective有限过渡时钟差额深入；保source权限、τ过长/量纲、fixedreplay亦改善、ID/OOD分别LR选点/无validation和额外source费。未核code/复现，不授普遍稳定。same sole R33完整PRE通过、root指定窄位许可后真实SAVE/selfread，实际POST待same sole，不预I/DAY。
- `SF-2026-ARXIV-2607-01978` — Daily2026-07-04补Jul03；2+2+2=6，消费root首次必要，只local/shared key编辑scope与旧支持先write/后扩张的具体gap深入。保gamma proxy/正交非行为独立、Rel=1条件人口、跨任务/架构与rank反侧及全费；未核全表缺部/代码复现，不授永久编辑/校准truth。root完整PRE/精确位已授；本次真实SAVE/selfread，actualPOST按本日canonical后到事实，不预签。
- `SF-2026-ARXIV-2607-02020` — Daily2026-07-04补Jul03；2+2+2=6，消费root在线首次必要，只旧checkpoint/channel干预responseprofile与outputKD并用的具体gap深入。保operator/support/OOD资格、敏感proxy/teacher错误、300选中人口与约1.56×train/全部费；未核代码/复现，不用B1异常措辞支持，不授真实causalgraph/完整grounding/零遗忘。root完整PRE/精确位已授；本次真实SAVE/selfread，actualPOST按本日canonical后到事实，不预签。
- `SF-2026-ARXIV-2607-02234` — Daily2026-07-04补Jul03；2+2+2=6，消费root R44首次必要，仅samebase三条件的reference-only baseline→anchored residual target消费差额深入。保clip后目标/非PMI因果或全去泄漏、12run-v训练seed/bestcheckpoint/marker proxy与额外forward全费；未核旧版全diff/代码或复现，不授普遍思考迁移/低于10%全训练费。root完整PRE/精确位已授；作者真实SAVE/selfread，actualPOST仅据本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-12991` — Popper，Daily2025-11-19补Nov18BJT；HCNR exact-v1 Sx2/Sx3/Eq1–10/Sx4/T1–3/Sx6、PDF4/7文本及9页附录边界，事前2+1+2=5，Mill R511/512/514准入/联合日/完整受限标准，R512原p2/p4像素按独立源层复用。仅hon/task重要性与跨层位移选择→局部回滚/task固定→hc activation补偿consumer gap深入；保多task固定相加非联合最优的3维正定反例、Fisher/驻点/可逆性条件、probe非awareness、B/C及D/G未附/主表反退与全费。不采精确recipe/内在知识全保/无损安全或每请求净加速；writer未自view图像素/代码/训练复现。完整PRE/真实SAVE/fullselfread/同sole实际POST以后到本日canonical实际层，不预签。

- `SF-2025-ARXIV-2511-13133` — Popper，Daily2025-11-19补Nov18BJT；SoCo-DT exact-v1 S2.2/S3/S4.1–2/Eq5–19/Alg1/S5.1–3/T1–4/S6、Fig3实际原PNG像素，事前2+1+2=5/Mill R542；R543完整标准与有效参数梯度读法纠正复用，§629拟H未生效并§632撤回。仅binary前向/有效参数梯度/soft回写与任务分位mask时钟真gap深入；保直接θ-autodiff先归零的条件失败、Fisher proxy/零分母/optimizer、日程左右冲突和有限三seed/组件/全部费用，不授完整recipe、无干扰/无遗忘/robot安全或净训练效率。未全图/作者实现/执行复现；完整PRE/真实SAVE/fullselfread/同sole实际POST只本日canonical实际后到层，不预签。

- `SF-2025-ARXIV-2511-13243` — Popper，Daily2025-11-19补Nov18BJT；Transient-Blindness exact-v1 S2–5/S7/A1/A2 dataset/参数/A3.2、Fig2/4/7实际原像素，事前2+2+2=6/Mill R559、§645完整受限标准；R560实际A3.1/A4及T5/6/8/9/10独立关键反侧直接复用，不冒writer逐表自读。仅edit条件七类probe/旧保持-v-非目标分责与新增三人口pre/post KL的TRAIN-SFT gap深入；保近邻答案过滤非交叉gold、非a不等正确、base同错/非唯一因果、loss权重/表值冲突、single-edit反退及全部费用，不授17%通用改善/无忘/完整recipe或安全。未全图/实现/真实编辑复现；完整PRE/真实SAVE/fullselfread/同sole实际POST只本日canonical后到层，不预签。

- `SF-2026-ARXIV-2607-05804` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 S3–8及必要B/D/E，仅未截probe数据horizon-v已采turn loss预算差额深入。保shared-mixture界非识别、survivor/successconditional、TopK50/配置未齐、checkpointstd非seed及局部质量反退/全费；不采最优horizon、全population80%、均等实际梯度/完整recipe或通用净速，未核代码/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。

- `SF-2026-ARXIV-2607-06855` — Daily2026-07-10补Jul09；原2+1+2=5，R35标准必要/actual owner及完整PRE通过；仅采用正文受限接口与直接反侧，不采通用能力/完整遗忘/生产SLO，未核实现或复现。窄位SAVE/完整受影响段自读后交root actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2607-06326` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06326v1) §3–5完整必要，2+2+2=6，仅训练格式与有限rollout正例支持→SFT/DPO路由差额深入。保同源GLM投票/边界人口、三次非truth、全CoT/局部任务反退、F1非固定FPR安全点与未披硬件/实际latency及全费；安全授权仍Ch72，不第二owner。未核代码或训练复现，PRE/SAVE/POST依本日canonical实际层。

- `SF-2026-ARXIV-2607-07361` — Daily2026-07-10补Jul09；exact-v1 §3–5/直接反侧R54标准必要有效，2+1+2=5，仅自产answerpool→reasoningmembership derived监督接口。保错误答案可入池、Eq8非实际反向loss保证、重复/producer捷径、八样本/训练与全费，不授grounding/脑机理/真实自验。未核代码/复现；R59完整PRE/窄位后真实SAVE/selfread，sole actualPOST以后到真实层生效。
- `SF-2025-ARXIV-2511-19333` — Daily2025-11-26补Nov25；消费R208 exact-v1§2–6/T1/Ajudge必要，2+1+2=5，仅共同答案通过池/packedtoken预算下长短trace曝光与评价分责gap深入。保作者teacher2508字段未另核、不造精确实现、终值含gold-v全trace、242k交集/重复曝光、base预训混杂、Pass8/任务反退与全费；不采唯一style因果/同样本预算/普遍无损或四倍latency，未核图点/gist/artifact/复现。PRE/SAVE/POST依实际后到。

- `SF-2025-ARXIV-2512-01267` — Daily2025-12-03补Dec02；exact-v1 III–V，2+2+2=6/sole R108；q归一/有效步长及seedlog身份gap深入。保FP32B4 memory-vB24质量、WER/CER、FO质量更好/局部100step6.14s-v.12s、q16反退和全费；未来vLLM加速未采用，未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2026-ARXIV-2607-12787` — Daily2026-07-16补Jul15；exact-v1 §3.2–5，2+1+2=5/root R36必要、R40具体owner/PRE通过，仅token分布几何-v逐点目标的采用域深入。保短回答条件/成熟SWD非新定理、HIT/detail反退、硬件/SLO未披露；未核附件/代码或复现，actualPOST以后到本日独核为准。

- SF-2025-ARXIV-2511-23404 — Daily2025-12-02补Dec1完整报告；2+2+2=6，§127/R179 exactv1必要标准，§135仅Topmass-v-conditionalshape/温度与离线监督资产gap深入。不重计July模型core/硬件loop，保τ1下界-v-τ>1surrogate、rawToplogits不足/无loss-only因果及全部费，不采无损teacher/净速或全报告已验；未核代码设备复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-23269 — Daily2025-12-02补Dec1；2+2+2=6，R64–65必要标准/R184实际gap，§137仅多teacher模态task长度混合的支持/消费资格深入。保终值非逐step真/非lengthselector因果、分类反退/1-4-16曝光费/本法90.81十票特权及最终B512warmup.1，全部费近文；不采医学保证。未核像素代码复现。PRE/SAVE/POST据实际。

- `SF-2026-ARXIV-2607-10805` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §2–7/Limitations/B标准必要，仅GT-conditionedteacher-vbaseprior混target差额深入。保ET词表proxy/step0非唯一因果、U阈值正侧.5跳跃/pointwise非fullKL、动态/原模型反退/未证长prefix极限、LoRA小模型数学与全费用；不授无忘/真实推理保真或连续稳定recipe，未核代码/复现。PRE/窄位SAVE/fullselfread/sole实际POST仅后到canonical层。

- `SF-2025-ARXIV-2512-05318` — Daily2025-12-09补Dec08；exact-v1§3–8/Limitations、B.2/C必要，2+1+2=5，仅meta-ICL示范支持比例-v输出格式gap深入。保shuffle非课程、token/Force预算不同、OOD/小模型反侧、终答非由中间正确担保/数量表文不齐与全费，不采通用alpha/自然300%净速；未核图像素/实现/复现。完整PRE已通过，真实SAVE/自读/POST据后到事实。

- `SF-2025-ARXIV-2512-05530` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR41 exact-v1§3–4/T1–8必要标准充分层；仅正反rationale关系预训→条件正确生成分责gap深入。保Eq7文字/符号冲突不采完整配方、teacher/预算与分项反退/全费，无认知或忠实性保证；未核实现复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-06201` — Daily2025-12-10补Dec09；原2+2+2=6，sole R77 exact-v1 §1–2/3.1–3.2/3.4/4.1/4.2/§5/T4–8/6.1/7.1/T9–10/§10标准有效层复用。仅显式effort条件-v混合长度/实际template与消费者gap深入；保teacher预算/70Bdense、512k训-v128k测、High-vMedium与阶段反退、判分不同/原安全人口及全费。不采全阶段归因/自适应最优/全artifact复现，未核全3.3/3.5/4.3–4.4/6.2/7.2/§8/完整checkpoint或实现，PRE/SAVE/自读/actualPOST依实际。
- `SF-2026-ARXIV-2607-13643` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13643v1)§3/4.1–4.4/5/6/7.1与B必要配置，2+2+2=6，仅确认owner缺口后的own-consensus整解→snapshot特权上下文及同池minority/full-vocabJS消费者深入。保错误共识/MoE与pooledmaj反退、finite-sample非support扩展、transductive-v-inductive、labelleddev选择与全部费用；四GPU节点wallclock不冒称严格GPUh，goldoracle512离线成本另计，不扩Science/全污染附录或称实现复现。

- `SF-2025-ARXIV-2512-07533` — Daily2025-12-10补Dec09；原2+2+2=6，soleR271 exact-v1 §3.1–3.3/§4.1–4.3/T1/§5.1–5.3/§6.1–6.2/§7与caption标准充分复用，截断域曾定点恢复真实史保。仅双teacher筛选/constitution纠错→去指导/summary训练-vtest预算gap深入；保多源/语言/代码粒度与labelproducer、20ngram非无污染、patch检测非利用、CodeQL有限路径/agent另o3SFT、少数图仅caption不签精确全部bar及全费。未核A–E漏洞清单/利用步骤/全像素/代码复现，不采15zeroDay/零漏报/全安全或净实时，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-07544` — Daily2025-12-10补Dec09；原2+1+2=5，writer§166/soleR289 exact-v1 §3.1–3.3/式1–16/§4.1–4.3/§5.1–5.3/T1–6/§9训练条件标准充分复用。仅目标特权NLI-vencoder/decoderstart与runtime prior/expert/posterior consumer gap深入；保PersonaChat/DialogueNLI同源、14turn/3-v19或99distractor、Cscore共享expert与100×20非独立真人、3090/8A100和LLM/MPChat多反退及全费。未核全case/7–8统计/图像素/实现复现，不采学生同见真实pair/永久persona/普遍低费，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-12690` — Daily2025-12-17补Dec16，3+1+2=6；R29/R128 exact-v1§3.2/E2–6/4.1–4/T1–2/A-T3/parserjudge必要标准与归因反侧复用，仅直接SFT/直接RL/串联按base能力与监督/预算选择gap深入。保四Qwen2/2.5VL2/3/7B、50k-v30k/3-v2epoch/10rollout、强7B DAPO56-vSFT53.6/串联55.9、2k-v20k非同费、transfer可低base与parser不同/全费；不采参数量/分布唯一因果、普遍RL胜/初始化必益或已证hacking，未核实现/复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-14157` — Daily2025-12-18补Dec17；2+2+2=6，same sole R33标准必要，仅早错/晚对checkpoint工具差额→reconciliation消费者gap深入。保10epoch+2epoch对12epoch对照、GRPO12epoch/QwenVL7B/16A100/8rollout/max6tool32k、Eq2弱条件/任意tool奖励与全费；只通用视觉工具训练，不采临床/在线自主纠错、工具必要因果，未核实现/复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-14654` — Daily2025-12-18补Dec17；2+2+2=6，same sole R45标准必要，仅cached tool/privileged类型→三stage消费者gap深入。保54k→100k模型制标非真值、50k3epoch/50k6epoch/8kRL、QwenVL3/7B冻结vision/projector/noKL、奖励proxy与组零std未补、全费；不采Miller定律/真实CRU、通用因果或净速，未核实现/复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-13072` — Daily2025-12-17补Dec16，2+1+2=5；R139/R219 exact-v1§3.1–3/E1–22/4.1/4.3/T1/3–4/6/10.1–4必要通用预算/反侧复用，仅已知task/domain query→外部检索replay→旧checkpoint双向分布/配对消费gap深入。保18M库/旧labels与数据权限、4A6000/ViTB16-BiomedCLIP/1000iter/lr1e-5/seed42、b64-v每卡64口径、DFG非Fisher/总loss未纳/求导未闭、48.5低base57.5/CMC反侧/全费；不采医学结论/完整guard/无遗忘或净免费，未核实现/复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2026-ARXIV-2607-26173` — Daily2026-07-31补Jul30；exact-v1 §3–6/F4–7、AppC/D/H1，2+2+2=6。仅replay文本producer与进入时钟的TRAIN-SFT差额；保off-model≠off-policy、AppC异lineage非纯schedule因果/H1初答混杂、GPQA窄能力人口、AM复合不确定性与benign-wash关键轨迹单seed、后续RL未测、全部生成/训练/回归费用，不授长期安全。same sole R9 Source/R10完整正文PRE；actual SAVE/selfread及POST按本日后到真实事实记录，未核代码或复现。

- `SF-2026-ARXIV-2611-19560` — Daily2026-11-18窗Nov17；exact-v1 Method/Alg1、setup/main/ablation、B2/B3/C1必要，2+1+2=5，仅 frozen gradient 方向代理构造 corruption 与 loss 两口具名差额深入。保 spacing/K 冲突、两者联合不可独因果、GPT filter/score 前处理/LoRA 费用、两 DLM/MBPP 反退与局部4V100 timing；不授语义真值、无训练热换或生产SLO，未核代码/复现。主锚 Sx3 已实际核HTML存在，PRE/SAVE/POST依本日实际记录。
- `SF-2025-ARXIV-2512-16914` — Daily2025-12-20补Dec19；2+2+2=6，R103 exact-v1 §3–7/表1–2。仅终答翻转的前置组件选择与局部 SFT；保 GSM-Symbolic 100模板实例切分、50步选择、三seed、无mask +12.1 对+11.4及两侧旁任务反退，LoRA预算不同；不采唯一因果、非同模板泛化或无遗忘。

- `SF-2026-ARXIV-2609-10154` — Daily 2026-09-11 补 09-10；[exact v1](https://arxiv.org/html/2609.10154v1) §3.2–4.2、§5.2–5.4/T1–4、A.4、Limitations。2+2+2=6；仅跨家族 OPD 的两条固定基线差额深入，不证明参考差只含能力或可跨任务普适，未核实现或复现。
