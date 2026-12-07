# Ch13 第二轮独立语义复核

Owner：`MODEL-POSITION-ENCODING`。仅修改 `books/part-02-model/13-position-encoding.md` 与本收据；未读首轮 todo/作者收据/通过结论，不改相邻章、共享进度或研究队列，不 stage/commit/push。

## 完整实读范围与判断

完整重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 读取当前任务及研究暂停状态。实读 Ch13 全部机制正文（当前1–462行，从中心问题至小结，非标题抽查），并核章末来源与边界；相邻交接实读 Ch12 内容表示/shape 起点及556–593行知识树至小结、Ch14 1–75行开篇至QKV与score接口。未借首轮结论验收。

主线成立：内容集合的排列等变→绝对注入→相对pair关系→ALiBi/RoPE→mask/局部混合的隐式信号→内容融合与坐标设计分支→多轴/结构身份→训练史与外推条件→有限精度、aliasing及行为验收。Query/Key先给匹配向量的最小含义，再交Ch14完整推导；Ch12的局部词法顺序不被抹成纯lookup，Ch22仍拥有长度/容量/有效利用的联合问题。本轮不是格式或marker验收。

## 发现与最小修复

- 231行：持久双流中的AP未展开，补绝对位置含义，保共同attention、双residual、间接梯度与MLM读出边界。
- 239–243行：GRAPE直接使用skew、生成元、s、J，却未让读者知道它们为何控制平面旋转。补反对称/矩阵指数、a/b张成平面、s的定义与近共线稳定极限、J的90度作用；拆成机制、组合条件、代价三段。原不交换反侧、inverse-transpose配对、rowwise phase/cache边界及回退全部保留。限定核[exact-v1 §2.1–2.4](https://arxiv.org/html/2512.07805v1#S2)，不扩为GRAPE全量证明复审。
- 247行：RoPE++在本章尚未引入复数记法时直接称实部/负虚部score。用二维q/k的ac+bd与ad−bc说明90度旋转为何产生第二路读出，再联系复数乘积；保共享Wq条件和后续全部容量/预算边界，不新增论文结果。
- 258行：“这也给出”紧接DroPE，错误暗示低秩激活的位置偏好由撤除训练导出。改成固定RoPE的独立条件分支；activation而非权重低秩、方向/符号/尺度、Fourier读取及受限理论均不删。
- 291–297行：连续二维段只说“代数结构派生relative relation”，没有坐标怎样进入模型，也把“连续”直接写成改善外推。补patch中心归一化→复平面→℘/℘′四维实特征→压缩/投影的接口；说明改变分辨率仅改变采样点、函数加法关系不自动成为受训QK点积、极点与周期aliasing的责任。保原坐标/lattice/revision/dtype身份、任务Gate与二维RoPE/离散表退路，将泛化表述限定为可计算接口。定点核[WePE exact-v1 §II-A/B、II-D加法关系](https://arxiv.org/html/2605.23719v1#S2)，只补该缺口，不采普遍几何/净速/最优性宣传，也未核完整附录或实现。

## 具体保留的机制链与内容保全

对本轮快照 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/13-position-encoding.md` 逐hunk复核：仅上述五处，其他正文和来源记录不动。快照SHA256为 `8b01dccc01f3838d88aeffa689d2df92c816acd2181ba7b38af3e108fc841881`。

另逐hunk读取Git index→当前，确认原有效内容不是被重排丢掉：数值归约边界从开篇移至354–358行；fusion分支移至217–231行；RoPE例子、设计表与mask先于坐标变体；局部相关→投影对齐→有效读取的链完整。开篇新增等变而非不变与共同查询反例，RoPE相对项限定固定pre-RoPE q/k，小结不再把mask/局部结构的顺序信号一概抹去，均保留有效旧命题并收窄过强总结。

同时完整保留：partial旋转与plain内容项/训练稳定性及只省三角表；DroPE校准与新模型/cache身份；shared frequency、token-pair phase、prefix累计、自由实坐标、query条件两次Prefill的不同接口；多轴、图谱/热核、空间类型隔离与随机位置采样；ALiBi下溢窗口；可辨识-v-可用、WavePrune远距反侧、hidden几何-v-输出law的不同证据。不同人口/任务反退、训练/搜索/执行全费和原方案退路仍在对应机制附近。

证据缺口：上一轮完整原稿未找到；index不是已失的上一轮完整原稿，不能据此声称跨上一轮绝对无损。此次能够证明的是本轮快照到当前的限定改动，以及index可见有效命题的逐hunk保全。未运行论文实现或benchmark，不把原件定点复核等同实验复现。

## QA与实际保存

修后读回五处全部正文及前后完整邻接；`diff -u`本轮快照逐hunk通过，限定 `git diff --check -- books/part-02-model/13-position-encoding.md` 通过。Markdown 34个fence平衡，46个Markdown链接、0本地链接/0缺失；新增两条primary URL已实际打开。该类检查只作机械QA，不替代上面的逐段语义判断。

初次独立审读保存SHA256：`3a4e8dfb1c2545aab2c0c2b88e6e7f308cc018b4264ac55602468554a1c93176`。研究保持暂停。

## Astra第二意见后的限定修复

第二意见指出新增GRAPE解释把生成元L和旋转G(n)混为同一对象。root按实际代数核对并修正：L秩至多2，在a/b平面的正交补上为零；exp(nωL)才在正交补上为恒等。近零系数同时明确为sin(nωs)/s，保留原组合条件、退化反侧和全部研究证据。原SHA仅指修复前保存点；后续以实际正文和Astra读回为准，不能继续把旧SHA称最终版。

第二意见还定点核出RoPE++例子方向与论文/官方实现不一致：实现为q_imag=−Jq_rope，即已旋转(a,b)→(b,−a)，而非(−b,a)。root实际打开官方实现核对rotate_half、q_rope及q_imag定义，修正文点积为bc−ad，并把复数约定明示为(a+𝑖b)(c−𝑖d)，不照搬含混的「负虚部」标签。两路共享参数、独立softmax、head/预算与训练反侧均保留。方向不同确会反转分数/读取排序，不将它降格为排版问题。
