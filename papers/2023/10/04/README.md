# Daily Research — 2023-10-04

**规范：** V3
**窗口：** 2023-10-03 ～ 2023-10-03
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-17T09:28:48+08:00

## 1. 结论

现纳入九个已核日期的家族，均完成作者证据审阅，尚未进行整日独立复核。DALL·E 3 系统卡保留了自动改写过度、改变原意的反例；RT-X 当日的跨本体混训实机对照不能代证任意本体或任意负载。P3O 的在线成对更新裁剪的是两条完整回答的对数概率差，而不是概率硬界；已写入 Ch32 并通过独立写后复核。GrowLength、FELM、MEET 分别补上训练长度切换、事实检测器的证据输入与粒度，以及偏好条件分步调优的局部对照。RA-DIT 把「取回更有用的段」和「模型如何使用取回的段」拆成两次可独立验收的适配。SparseMixer 补了只执行所选专家时能如何近似补回部分选择梯度的早期对照；BTR 则把 reader 的段侧预计算、储存位宽与在线合并拆开验证。Books 目前一项写入、四项已有覆盖、四项仅报告。其余筛选、证据和来源补查仍未完成。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 官方域限窗查询；[News RSS](https://openai.com/news/rss.xml) 1,459 项按 UTC 筛到本窗唯一一项 DALL·E 3 系统卡，核原卡 §1、§2 边界与 09-20、10-19 不同发布事件 | 未完成 | RSS 切片已读完；核 Research 同期回放能否补足 RSS 未覆盖范围 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 官方域限窗查询；见具名 10-05 解释性研究，排在窗外 | 未完成 | 需核 Research 同期目录停点 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 限窗定位 [RT-X 原公告](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/)；Google Research Blog 月档 [p1](https://research.google/blog/2023/10/) 至 10-09、[p2](https://research.google/blog/2023/10/?page=2) 邻近 10-04 球面 CNN、10-02 ICCV 导览；另核两条 DeepMind 机构题录的 arXiv 首公开日期 | 未完成 | 需核 DeepMind / Research Publications 余下同窗切片；两条 10-03 题录尚不能证明另有独立同日公开全文 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 官方域限窗查询；[官方索引](https://ai.meta.com/global_search/?page=10) 返回 09-27 与 10-06 相邻历史主题卡片； arXiv RA-DIT v1 本窗、由 [Meta 作者目录](https://ai.meta.com/people/791994286528464/victoria-lin/) 定点关联 | 未完成 | 需核同期 Research 切片；同一 RA-DIT 家族不跨源重计 |
| SRC-QWEN | [Qwen 题录](https://qwenlm.github.io/publication/) 核 2023 项目存续；[Blog p9](https://qwenlm.github.io/blog/page/9/) 末页跨过本窗；[旧项目发布历史](https://github.com/QwenLM/Qwen) 邻近 Qwen-14B 09-25、Int8 权重 10-17 | 已检查 | 无：限官方 Blog / 题录与旧项目发布条目，不称整个 GitHub 提交历史已取 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/) 登记入口 | 未完成 | 查 2023-10-03 是否已有对应研究入口；不以今站近期列表倒推 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI) 登记入口 | 未完成 | 查 Kimi/Moonshot 对应公开研究材料及入口在当时的可用性 |
| SRC-TENCENT-HUNYUAN | 来源按本历史任务暂停，不访问 | 受阻 | 当前授权内不复查；不作无命中或检查完成，仅在用户恢复来源时定点重开 |
| SRC-ZAI | 核 [Research](https://www.zhipuai.cn/zh/research) 和 [官方沿革](https://www.zhipuai.cn/en/about) 的 2023 ChatGLM 历史记录，定点试 ChatGLM2-6B GitHub 本窗 API | 未完成 | GitHub API 限流；当前 Research 未证明涵盖当日旧发布，定点查当时发布或项目历史 |
| SRC-BYTEDANCE-SEED | [Seed 研究](https://seed.bytedance.com/en/research) 限窗，官方 [团队组织页](https://github.com/bytedance-seed) 回溯 2023 年成立 | 未完成 | 尚未核实 10-03 旧研究入口及该日内容；不把同名独立论文当团队发布 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 限窗，查 [官方项目](https://github.com/PaddlePaddle/ERNIE) 当前 README 和百度具名 [ERNIE 4.0 发布](https://www.youtube.com/watch?v=_IaycD0HbxQ) 10-17 | 未完成 | ERNIE 4.0 具名事件是窗外，仍须核同期博客/项目历史，不以当前 ERNIE 4.5 README 当旧档 |
| SRC-XIAOMI-MIMO | [MiMo 官方论文目录](https://mimo.xiaomi.com/#paper) 和 [MiMo-7B 官方项目](https://github.com/XiaomiMiMo/MiMo) 查到 2025 的技术报告与维护记录 | 未完成 | 定点确定 MiMo 研究来源首发或最早官方沿革，再判本窗是否不适用 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog) 限期查询，官方 [2024 Partner Day](https://www.minimax.io/news/3-billion-interactions) 回溯公司已在 2023 存在 | 未完成 | 官方域未取当窗研究目录；核早期发布或补相应旧档，不能称不适用 |
| SRC-ARXIV | [Tue, 3 Oct 23 公告](https://web.archive.org/web/20231003070141id_/https://arxiv.org/list/cs/new) 显示 1,206 条；实取 1 MiB，#1–432 条目完整，#433 摘要截断；另实取覆盖 12 个分类的四组 [主题 API](../_sources/daily-20231004/DISCOVERY.md#四组主题查询与扩展日期样本)，各一页（101/52/24/3 原始命中，组间重叠，非公告数） | 未完成 | 主榜 #434–698、Cross #699–781、Replacement #782–1206 尚未恢复；查询命中仅部分做了日期与题摘校准，不能用 v1 查询代替实质修订 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DALL·E 3 system card](https://openai.com/index/dall-e-3-system-card/) | 2023-10-03 | 同一图像生成器在不同产品入口未必同防护，卡片公开请求变换和分层检查，还报告自动补全可能改变用户原意，使入口、变换与输出的责任必须分别验；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [图文输入的控制通道与联合语义](../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义) |
| [Open X-Embodiment 与 RT-X：数据和 checkpoint 发布](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/) | 2023-10-03 | 专用示教受目标本体样本规模约束，RT-X 给出合并多本体数据训练的实机替代证据，值得在低样本本体上把混训列为需对照的选项；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [数据演进：从专用演示到多来源对齐](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐) |
| [P3O v1](https://arxiv.org/html/2310.00212v1) | 2023-10-03 | 成对偏好不识别提示条件下的奖励零点；在线同题两条完整回答用分差更新并裁剪相对 log-odds 项，允许在只有终局反馈时选择不同于 learned critic 的 surrogate；3+2+2=7 | 深入完成 | 整合：`TRAIN-PPO` [比率形状、投影与自适应半径](../../../../books/part-04-training-system/32-ppo.md#比率形状投影与自适应半径)，已独立复核实际写入 |
| [GrowLength v1](https://arxiv.org/html/2310.00576v1) | 2023-10-03 | 固定长度训练的每批成本和长程暴露绑定；短到长日程在有限对照中可用阶段切换改变费用和损失，但大跳变可能反退；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Batch、tokens 与 optimizer steps 不是同一计量](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量) |
| [FELM v1](https://arxiv.org/html/2310.00741v1) | 2023-10-03 | 已有标注材料不能证明检测器有效；论文拆开片段/回答、给标注参考和实际抓取参考文段，得出粒度及预给证据会改变检测效果的局部对照；2+2+2=6 | 深入完成 | 仅报告：作为受限检测器评价，未证明哪种切分或证据入口应全局默认 |
| [MEET v1](https://arxiv.org/pdf/2310.00819v1) | 2023-10-03 | 在共享参数联合拟合中，轻量偏好条件可能学弱；先单独训练条件再联合拟合，在受测任务中比一步训练改进局部代理评价；2+1+2=5 | 标准完成 | 仅报告：单一小模型、两种有分歧的模型评价，尚不能给可切换多偏好或通用训练配方 |
| [RA-DIT v1](https://arxiv.org/html/2310.01352v1) | 2023-10-03 | 把生成器用片段的能力，与检索器为指定生成器提高候选效用的能力分别适配和消融；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Retriever 效用与独立召回](../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查)及[Reader 缺口训练](../../../../books/part-07-agent/76-rag.md#从缺口诊断进入-reader-与补检训练) |
| [SparseMixer v1](https://arxiv.org/html/2310.00811v1) | 2023-10-03 | 硬路由省掉未选专家执行，但普通反传会漏选择概率项；以单选专家的局部近似补给 router 学习信号，仍不执行其他专家；2+1+2=5 | 标准完成 | 仅报告：`MODEL-MOE` [Ch21 路由训练](../../../../books/part-02-model/21-moe.md#路由训练与状态均衡选择和贡献不能混成一个目标) 的早期 Top-1 替代分支；不外推通用无偏、训练吞吐或 Top-k |
| [BTR: Binary Token Representations for Efficient Retrieval Augmented Language Models v1](https://arxiv.org/pdf/2310.01329v1) | 2023-10-03 | 将不读 query 的段侧 reader 中间态二值化保存，在请求内恢复并执行必要融合；区分减少重算、减少存储与改变在线交互的收益；2+2+2=6 | 标准完成 | 仅报告：`AGENT-RAG` [Ch76 信息可见性与预计算](../../../../books/part-07-agent/76-rag.md#预计算能复用哪一端由信息可见性决定)的早期读者实例，不推广具体 codec 或无损结论 |

## 4. 证据与知识整合

### [DALL·E 3 system card](https://openai.com/index/dall-e-3-system-card/)

原件为 OpenAI 10-03 的[同日系统卡 PDF](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf)。按安全约束深读相关范围：§1/§1.1 区分训练数据过滤与产品防护，说明 ChatGPT 会先生成送往图像模型的请求；作者称过宽筛选影响人群在训练样本中的保留，收窄到更具体的类别可在两项要求之间调整。§2.2 分开评估提示扩展和图像输出；§2.3 说明评估入口不共享完全相同的防护、探查不完备。§2.4.5 承认对不充分指定的提示增补细节可能改善局部表征，同时展示过度增补改变原始含义的反例；它评估的是生成结果，不是用户如何使用图像。原件支持阶段/入口分责及其副作用，未提供各环节独立净收益、统一阈值、跨入口保证或公开生产成本。不复述样例或规避方法，不把安全准备卡当发布许可证。

与 [Ch72 输入边界](../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义) 对照：正文已要求保存原请求、改写及目标模型版本，分别验证合法语义和输出，不从输入变换推导模型自身已经安全；这正承接本卡可支持的系统命题。把本卡保留为有日期的原始案例，不把限于该产品与测试设置的信号扩大为 Books 新规则。

### [Open X-Embodiment 与 RT-X：数据和 checkpoint 发布](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/)

采用 10-03 作者公告的 Dataset、RT-X、Emergent skills 与发布段。公告明确开放的是 Open X-Embodiment 数据与 RT-1-X checkpoint，没有把 RT-2-X 权重列为已开放。RT-1-X 的同日结论限于五个合作实验室的试验及原各自任务模型基线，作者报告平均成功率约 63% 对 41%；不能由平均差额断言五处均改善。RT-2-X 则是另一比较：Google 的一类机器人、针对原 RT-2 数据未见但其他数据源存在的对象与技能，以原 RT-2 对照；不和 RT-1-X 的评估混作覆盖面，也不据此认定策略可直接用于从未参与训练的新本体。同日公告未完整披露 rollout 数、抽样、训练预算、硬件、精度、批量、并发或 SLO（Not Disclosed）；非文本场景的 token 输入输出长度不适用，未下载/运行 checkpoint。

后来出现的 [arXiv v1 §IV-C、§V-A 与 Tables I–II](https://arxiv.org/html/2310.08864v1#S4.SS3) 只作同家族证据边界交叉检查，不将论文视为 10-03 已公开：实验混合实际用的是 9 种本体，不等于 22 种总目录；小数据场景对原方法为五中四胜，较大单本体数据场景 RT-1-X 对单本体 RT-1 有反退，且 RT-2-X 的新技能收益不在原 RT-2 泛化测试中复现。不同架构和混合数据不识别一个通用模型容量阈值。Ch26 [多来源数据](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐) 已将任务广度、每任务样本密度与本体来源拆开，要求在目标本体做每任务/真实闭环对照、缺少支持时保留原有密集示教；本窗原公告的受限结论已获承载，不改书稿。

### [P3O v1](https://arxiv.org/html/2310.00212v1)

精确 v1 §3.1、§4.1–4.4、附录 B.3：将完整回答视为一次动作，从同一旧策略为同一提示采样两条回答；§4.1 的式 (5–6) 对交换两条响应的更新取对称平均，使奖励只以分差出现。§4.2 的 joint 形式以分差乘两条整序列新旧比率之积作 stop-gradient 权重；min surrogate 比较原对数概率差和以旧对数概率差为中心的裁剪版本。separate 形式对当前比率项分别裁剪，和 joint 不是同一个式子。§4.4 定义的等价是共享同提示的加性项；固定样本下该项在分差中消去。它不允许对各回答分别加项、不保证对任意重标定不变，也不能由 bandit 结果推出多步 MDP 的优势估计、策略单调改善或边界保证。PPO 的不变性反例限定在论文描述的同 critic 初始化等条件，不能推广到任何消除公共偏移的 PPO 实现。

§5/Figs. 2–4、Appendix C.1–C.3：TL;DR 以 6B SFT 为起点；HH 对照使用 1B/6B Pythia SFT，比较 PPO、在线 DPO 等。前沿的 reward 由所用代理打分，另用 GPT-4 对选择出的 HH checkpoints 做成对评价，不是假设已拿到同分布真人偏好。C.1 对 PPO 加倍 batch 使回答数相等，但 P3O/在线 DPO 看到的提示数为其一半，不是等样本组成或等墙钟。C.2 局部联合裁剪消融支持较早的代理 reward–KL 取舍改善，也报告稍低的最终代理 reward。未比较全训练费用、未复现；公开证据不支持绝对吞吐或泛化，额外 rollout、奖励求值和序列比率方差仍是代价。

日期见 [精确日期核验](../_sources/daily-20231004/DISCOVERY.md#当日-arxiv-公告与主题切片)：10-03 arXiv 公告有可复算上下界，FMDM 和 ICLR 的同题稿公开均更晚。Books 不重复 Ch34 离线目标的差分推导或 Ch33 的组内 baseline；Ch32 新段只补在线成对的权重和裁剪作用对象，保留普通 PPO 与逐步估值的可用边界。

### [GrowLength v1](https://arxiv.org/html/2310.00576v1)

§3.1–3.2 的阶段方案先在较短定长窗口训练，再换更长窗口；并非新的注意力算子。Tables 1–2 的受限微测为单张 A100-80G、每批固定 16,384 token；128 与 16,384 是序列长度，不是输出长度，不能把每步差额外推整训，也不引用 Table 2 与其 GB 原值不一致的百分比行。§4.1 / Fig. 2 的主要对照以 Pythia 配置 160M、同总 0.36B token，比较固定 128、固定 1,024 与短到长，所见是比固定 1,024 的用时短、比固定 128 的报告 loss 低；§4.2–4.3 另做等时间，不把更多 tokens 当等量。§4.4 的文字把 GrowLength-1 同时称为 matched 和更多 token，故不采用该段精确预算归因；§4.5 启发式比例及大跨度 loss 反跳也不单独识别顺序收益。未把单卡配置套到未披露的其他训练配置（Not Disclosed）；没有长程行为的充分对照或训练复现。

Ch28 的 [长度课程与训练计量](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量) 已把同 token、每样本长度、token 暴露、loss 归一及硬件/长程能力分开；保留原长度作为基线。论文可作早期小模型案例，未新增跨模型最优切换规则。

### [FELM v1](https://arxiv.org/html/2310.00741v1)

深读 §3–4 / Tables 2、4、§5 与 [v2 对应表](https://arxiv.org/html/2310.00741v2#S4.T4) 的已知纠错：v1 实验总体写明 817 responses、3,948 segments，所有 responses 来自 ChatGPT，两名专家标注并复议；OpenAI 0314 GPT-4、0301 ChatGPT 与 Vicuna-33B-v1.3 是检测器，不是多种生成源。应分别比较原片段、额外拆出的 atomic claims、整响应聚合；参考 Link 与 Doc 使用标注给的参考地址，后者在这些页面取 BM25 片段，并不测开放互联网中发现正确来源的能力。数学/推理缺相应引用、且不采用原子 claim 方法，相应 aggregate 以 vanilla/segment 回退，不可把总分变化全归检索。用 v1 Table 4 的一个窄对比，GPT-4 的 All segment 在固定 segment 判别下 Doc F1 高于 vanilla（48.3 vs 35.4），其 Doc claim 列 F1 反低于 Doc segment（46.0 vs 48.3）；不采用 v2 更正过的 Vicuna 数项，不混用户数据集卡 847 的别版本分母。批量、并发、测时 SLO 非此评价目标；设备、精度和端到端检索用时 Not Disclosed。

早期数据卡已说明细粒度标注与参考链接，不把它们当作 10-03 新制品。这个窗口采用的是论文 v1 的检测器比较，见 [早期制品界限](../_sources/daily-20231004/DISCOVERY.md#当日-arxiv-公告与主题切片)；没有把给定参考效果写成开放检索或事实保证。仅报告受限对照，不把特定 detector 的局部排序升为 Books 规则。

### [MEET v1](https://arxiv.org/pdf/2310.00819v1)

确版 PDF §3.2–3.3、§4.1–4.6、Tables 4–5 和 Appendix D：第一阶段固定 GPT-Neo 1.3B，只用各自响应拟合正/负条件的 soft prompt 或 LoRA 参数；第二阶段按两路条件联合拟合，基座可更新，不是端到端只有 adapter 训练。作者只在推理用优选一侧，不能把架构能表达多条件当论文实测任意可切换、多目标保证。HH-RLHF / OpenAI Summary 表 5 的两阶段对照比只做任一步好，但比较以 DeBERTa 代理为主，不能消去附加阶段的总计算；表 4 在 HH 上的 soft-prompt vs DPO，DeBERTa 和 GPT-4 的方向不同，而 GPT-4 只有 128 个比较，文末明确无人工评价。较长 soft prompt 在 HH 有反退，采样温度和任务偏好的回答长度也是反侧。机制是所测条件学习与拟合次序的工程例子，未独立覆盖大模型、多偏好切换或成本/能力边界，故暂不扩写 Books。

### [RA-DIT v1](https://arxiv.org/html/2310.01352v1)

§2.1–2.4、§5.1–5.2 和附录 B。最简单的外挂检索能保原模型与索引，却不能保证 reader 会用片段，或语义相似的片段对该 reader 的答案真有帮助。RA-IT 用检到的单段构建独立样本，只在输出位置计训练损失，改变生成器怎样使用含干扰的证据；部分任务仍用给定上下文。另一路不以“当前微调出的 reader”滚动更新检索标签：用起始 Llama 65B 和 Dragon+ 为离线候选计算已知目标答案的条件得分，固定其候选与软标签，只更新 query encoder，保留 doc encoder 及数据库 embedding。线上按检索结果为不同片段分别求值再合并，不把答案当成在线检索输入，也不把训练标签当事实支持或用户授权。

同一 65B / Dragon+ 家族的五样例开发集消融把只调 LM、只调 retriever 和两者一起区分；组合均值改善，但有单项退步，继续交替一两轮未看到额外收益。双塔一起更新的反侧限于作者受测配置，不能由结果推断所有语料的文档编码器都应冻结。召回遗漏、teacher 偏好与端到端运行预算仍须独立验，离线造标签和在线多段计算都付费；不引用异配置摘要涨幅或推断服务时延。已有 Ch76 正文分别解释了固定 reader 的离线效用蒸馏、原索引兼容及 reader 对支持/干扰/缺证的训练，确版适配次序和受限对照留在日报，不重复写书。日期和早稿核验见[发现记录](../_sources/daily-20231004/DISCOVERY.md#ra-dit-的日期与去重核验)。

### [SparseMixer v1](https://arxiv.org/html/2310.00811v1)

精确 v1 §3.1–3.5、§4／表 1–3、附录 A–B。训练时每次只采样并执行一个专家。固定这一次采样结果做普通反传时，已选专家的加权输出仍有反传路径，缺的是抽样概率对期望损失的另一项；用所有候选的真实专家输出直接估这一项会破坏稀疏执行。作者沿零输出到当前所选专家输出的路径，把损失差用当前单个样本的一阶或中点近似。命中最大概率时用全输出的一阶项，其余用中点，缓和训练向量比例与推理 argmax 的差异。应用到 Switch 的分支还更换了采样入口（有 margin mask）并加入可学习缩放，不能把整组收益归给中点，也不声称无偏或任意 Top-k 等价。

§4.3 在 WMT’14 En–De 对照欧拉和中点（均去掉可学习缩放比较），§4.1 则另有 ELECTRA-base/GLUE。与 Switch 比训练损失在部分配置以较少更新达到同值，但专家数变多时翻译 BLEU 仍可低于 dense，全用中点的两专家配置也有不稳定反例（图 5）。表 3 只报告取整到两位小数的平均秒／更新，不能当现代多机通信、固定下游质量或生产吞吐。Ch21 已分开任务梯度、离散选择与负载代理；它的未选专家 EMA／精确边际等是不同近似路线。这个 Top-1 数值方案作为确版历史案例留报告，不为同一抽象重复扩章。

日期与去重见[确版原件记录](../_sources/daily-20231004/DISCOVERY.md#sparsemixer-确版与较早线索)。窗口指 arXiv v1 的公开正文；更早的代码提交时钟不证明同日在公开发行完整实验，保留为具名来源限制。

### [BTR: Binary Token Representations for Efficient Retrieval Augmented Language Models v1](https://arxiv.org/pdf/2310.01329v1)

确版 v1 §3.1–3.3、图2：FiD/Atlas reader 的前几层将 passage 与 query 独立编码，段侧产物经过校准的符号化并保留尺度信息，离线按段保存。查询时查出实际检索到的段，把表示恢复到浮点范围，与本次 query 拼接后进入共享的高层计算，因此不等 decoder KV 命中、检索向量命中或回答复用。预计算省段侧重算，二值化降低存储量但本身未使对照的 reader 测量更快；在线相似 token 合并另降低后段成本，却不适用于要求原位置输出的 BERT 抽取读者。蒸馏与表示恢复是训练用来补偿质量损失，不是无损逆变换。

v1 §4.2–4.4、表1–3：2018 Wikipedia 固定段库，Atlas 同系多任务，A100 上每任务抽 100 条测试查询计 reader QPS，保留非零质量回退。NQ 拆件表无二值分支质量稍好、存储明显变大，去掉在线合并才使 reader QPS 下降；不把“压得更小”归为“服务更快”。建库刷新不计入该读者比较；冷读、推理批量／并发与服务 SLO 未披露，不外推到现代 decoder-only 栈；不引用 headline 倍率、不声称运行代码。Ch76 已说明只有不依赖当前查询的中间表示可预计算，变更表示精度、版本或消费方仍需重新验收；此处保留对照，不为特定旧 reader 另加书稿分支。

## 5. 缺口与下一步

可继续：完成 §2 未完成机构的日期切片。从 [发现记录](../_sources/daily-20231004/DISCOVERY.md#arxiv-续查位置) 补原榜后段、正文与实质修订。扩展组下一项为 [M-SMoE v1](https://arxiv.org/abs/2310.01334v1)，其他相关标题按主题补全题摘与筛选。GrowLength、FELM、MEET 的正文证据及 Books 处置还待独立复核；P3O 的局部写后以及 RA-DIT、SparseMixer、BTR 的单项审阅不重做。

已关闭的窗外重复：[PixArt-α v1](https://arxiv.org/abs/2310.00426v1) 的 arXiv 公告是北京时间 10-03；[历史公开事件与作者确版](../_sources/daily-20231004/DISCOVERY.md#pixart-α-的早稿归属核验)却能证明至迟 09-29 已公开同核心全文，包含本次拟采用的具体机制。不能把后来的 arXiv 公告当首次证据，不在本日报入选、评分或整合，也不移动任何既有候选日期。

外部限制：Wayback 的 /cs/new 回放在 1 MiB 截断，指定分页重放未取得同日正文；先继续分类回放与 API，未取得的原榜位置不支持“无遗漏”。已暂停的混元源不在本次探查，不用替代搜索绕开；只有用户恢复来源才重开该行。

窗外定点线索：arXiv `2309.17421v1` 的公告归属 10-02；`2310.01798v1` 与 `2310.01714v1` 两个 Google 题录的 arXiv 公告归属 10-04（均北京时间），题录原页标 10-03 而仅链接 arXiv，先留给真实 arXiv 公告日核早稿及证据；仅在获得独立的同期全文发布时重开本日归属。arXiv `2310.08864v1` 的 arXiv 公告归属 10-16（北京时间），只作为同家族后来确版的反侧证据，不移入本窗候选，也不改变该家族 10-03 数据与 checkpoint 发布日。若发现当日可取的作者全文，则定点恢复首次全文事件，不挪动原公告。

## 6. 复核

独立复核者 `/root` 已先校准两份具名当窗发布及窗外样本 `2309.17421v1` 的归属：卡片不是模型首次产品公告；后来的 RT-X arXiv v1 不能反向证明 10-03 已公开论文。该校准没有签证据完成、Books 决定或整日覆盖，后续仍须独立复核。

`/root` 另校准了首组四项 arXiv 的准入，并对 P3O v1 关键公式与已知 OpenReview 稿的较晚公开做了独立读核。P3O 的 Ch32 实际新增首段及相邻论证已获独立写后通过：分差和两条新旧比率的乘积是停止梯度权重，联合裁剪输入是新旧对数概率差，送入 min surrogate，不授真实概率界；同题加性偏移、代理评估及保留普通 PPO 的边界在正文清楚。仅属该项，新增的其他证据及整日未验收。

`/root/hist1004_pre` 独立复核 PixArt-α：历史公开事件与作者 PDF 绑定，已在早稿读到本次拟采用的机制；10-03 arXiv 公告不另计。本次仅关闭该排除项，非整日复核。

`/root/hist_radit` 独立核验 RA-DIT v1 的北京时间归属、同家族去重、确版两路训练与受限对照，以及 `AGENT-RAG` 正文覆盖。通过的是该家族的本窗审阅，不是整日报。

`/root/hist1004audit` 独立核验 SparseMixer v1 的 arXiv 公告上下界、两个同题 OpenReview 公共日期、较早 ReinMax 与代码记录、单专家梯度近似、WMT 反例与平均秒／更新的边界；复读取舍和 Ch21，单项标准审阅通过，未改 Books，整日报仍在进行中。

`/root/oct04_btr` 单独从确版 v1 复核了 arXiv 日期区间、OpenReview 较晚公开、已有 v2 独立事件、表3 的存储／吞吐拆件及 BERT 精确位置限制，并对照 Ch75、Ch76、Ch45 的实际分责。2+2+2=6 的单项标准审阅通过，仅报告；该结论不验收当日其余材料或来源。

本日 `validate_research.py --report` 结构与一致性校验、窗口测试 42 项及 `git diff --check` 通过，不代语义审阅。
