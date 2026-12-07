# Daily Research — 2025-05-20

**规范：** V3
**窗口：** 2025-05-19 ～ 2025-05-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:46:06+08:00

## 1. 结论

本窗最值得继续核对的不是更多框架，而是两个原有设计边界：TP 推理在 token 数不大时切分可能增加 GPU wave，通信即使能异步也要与计算争抢 SM；MoE 训练的 attention、expert、梯度同步并不共享一种通信形态，减少通信量、重叠延迟和压低通信精度须分开验证。另一条独立进展是 diffusion policy 的条件不仅可以进网络，也可改变 flow 的起始分布；条件难区分时两者并不等价。

经日期确认并完成审阅的候选共 28 个家族：3 项深入、25 项标准；未复现运行。独立抽检纠正了一项学习理论误排：无位置编码的平均最大分硬注意力仍能表达部分非正则计数条件，但不能表达奇偶性。Books 两处写入与一处已有覆盖均已核实。本窗日期缺口、用户停查以及窗外事件均不计入候选。

## 2. 来源覆盖

入口、查询、停止位置、日期界和筛选样本见[来源与初筛记录](../_sources/daily-20250520/RESEARCH.md)。搜索只发现线索，采用的内容回到发布者、精确作者稿或官方公告。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 索引、限定 05-18～20 的模型、训练、Agent 研究；Codex 初发 05-16 | 已检查 | 无已识别的本窗必要原件 |
| SRC-ANTHROPIC | Research / News，限 05-18～20 同主题；Claude 4 并非本窗发布 | 已检查 | 无已识别的本窗必要原件 |
| SRC-GOOGLE-AI | DeepMind Research 与 Google Research 五月 Blog / Publications；定点看 05-19 前后，保留 LegoSLM 原始作者稿 | 已检查 | 用户明确停查的 Google 具名原件另列，不计已核 |
| SRC-META-AI | FAIR Research 与受日期限制的官方发布线索；定点排除已知窗外发布 | 已检查 | 无已识别的本窗必要原件 |
| SRC-QWEN | 公开 Blog + 05-18～20 路由，仅架构、训练、多模态披露 | 已检查 | 无已识别的本窗必要原件 |
| SRC-DEEPSEEK | 官网和官方更新档案，限模型与推理机制；不把邻近日期或论坛讨论计入 | 已检查 | 无已识别的本窗必要原件 |
| SRC-MOONSHOT | Kimi Blog、平台变更日志与官方 GitHub 具名查询；不以当前首页判断历史完备 | 已检查 | 无已识别的本窗必要原件 |
| SRC-TENCENT-HUNYUAN | 遵照用户明确停止范围，未打开、搜索或另找替代原件 | 受阻 | 用户重新授权前不重开 |
| SRC-ZAI | 首查 Research；仅核对 GLM 模型与机制的历史公开线索 | 已检查 | 无已识别的本窗必要原件 |
| SRC-BYTEDANCE-SEED | Research／论文目录、Foundation Blog 跨过本窗的 05-13/05-19/06-25；定点比对 Seed-Coder 旧报告版本、采 MegaScale-MoE 作者稿 | 已检查 | Seed-Coder 05-19 Blog 不重收 05-08 同核心公开 |
| SRC-BAIDU-ERNIE | 官方博客和 Research 档案，检 05-19 附近的文心架构与训练；ERNIE 4.5 开放权重稿为 06-30 | 已检查 | 无已识别的本窗必要原件 |
| SRC-XIAOMI-MIMO | MiMo 官方入口与 GitHub 已披露版本，限 05-19 机制与新工件 | 已检查 | 无已识别的本窗必要原件 |
| SRC-MINIMAX | 英文、中文技术博客及 Agent 技术入口定位；仅查历史相关机制，不展开现版主题 | 已检查 | 无已识别的本窗必要原件 |
| SRC-ARXIV | 北京 05-19 对应 05-18 美东晚公告档；按模型/后训练、并行/推理、多模态/控制、Agent/评估四类主题查题摘，官方月列表有界补检，再按 ID 回精确版本及 DOI | 受阻 | 仅 5 个相关早提交稿区间跨日及具名版本/首公开差额未核定，均不计入；其余部分已查 |
| SRC-OPENREVIEW | 仅记录用户所指的 Google 具名原件；没有访问、查询或替代恢复 | 受阻 | 保持停止；不作为正面证据 |
| SRC-LLM-D | 对 Build 邻近线索定点核对 Red Hat 首发公告与技术文，官方 05-20 | 已检查 | 窗外，不扩扫 |
| SRC-A2A | 核对 Build 原文的 A2A 线索及项目发布入口；Build 页面精确 `datePublished` 对应北京 05-20 00:00 | 已检查 | 未确认本窗协议版本/任务语义变化，不把发布演讲当协议规范 |
| 表外：[GitHub Changelog](https://github.blog/changelog/2025-05-19-github-copilot-coding-agent-in-public-preview/) | 精确首发字段 05-19 15:58:38 UTC；产品长文晚 4 分钟，跨至北京时间 05-20 | 已检查 | 产品长文不为本窗补充未公开权限细节 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TokenWeave](https://arxiv.org/html/2505.11329v1) | 2025-05-19 | 在 TP 通信关键路径上加 wave-aware 切分和低 SM 的通信/归一化融合；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#为什么-tp-偏好高速互联) |
| [MegaScale-MoE](https://arxiv.org/html/2505.11432v1) | 2025-05-19 | 区分 attention 与 expert 并行域，并把跨算子和算子内通信重叠分治；3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path) |
| [Conditioning Matters / Cocos](https://arxiv.org/html/2505.11123v1) | 2025-05-19 | 注入条件难区分时，改变 flow 初始分布而非仅再接一层条件支路；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#条件不仅能注入网络也能改变源分布与增广状态) |
| [Delta Attention](https://arxiv.org/html/2505.11254v1) | 2025-05-19 | 稀疏 prefill 的误差可在输出空间用周期性 dense 行残差修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：按邻近 query 的修正条件，不取代通用稀疏策略 |
| [GiGPO](https://arxiv.org/html/2505.10978v1) | 2025-05-19 | 复用同任务原有轨迹的重复环境状态分组，避免从每个状态额外 rollout；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖可比且可重遇的状态键 |
| [On Next-Token Prediction in LLMs](https://arxiv.org/html/2505.11183v1) | 2025-05-19 | 以 N-gram Hamming 与生成分布交叉熵分别刻画解码的序列级一致性；2 + 1 + 3 = 6 | 标准完成 | 仅报告：为特定损失和渐近假设的形式化，非部署解码规则 |
| [PoE-World](https://arxiv.org/html/2505.10819v1) | 2025-05-19 | 用可组合程序专家代替单一程序作随机转移预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖对象化观测及专家可构造，保留局部规划证据 |
| [CICD：Mitigate Language Priors in Large Vision-Language Models](https://arxiv.org/html/2505.10634v1) | 2025-05-19 | 同文本前缀换低相似度对照图像，只在指定分布差条件下做对比抑制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：额外视觉条件开销和数据阈值限制迁移 |
| [Tracr-Injection](https://arxiv.org/html/2505.10719v1) | 2025-05-19 | 把编译算法的残差表示而非只把最终输出蒸馏至 GPT-2；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三类可编译小任务不支撑通用神经符号接口 |
| [OTT: Accurate KV Cache Quantization](https://arxiv.org/html/2505.10938v1) | 2025-05-19 | 对 2-bit 分组在线识别离群 token、保原精度而非只选 K/V 量化轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离群识别、额外缓存与 kernel 特定 |
| [Efficient Attention via Pre-Scoring](https://arxiv.org/html/2505.11040v1) | 2025-05-19 | 先用 query 无关的全局先验分配有限 key 交互预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：查询未覆盖的局部信息及打分成本仍在 |
| [Group Preference Optimization for Diffusion](https://arxiv.org/html/2505.11070v1) | 2025-05-19 | 以组内标准化奖励表达近似平局的幅度，避免只有胜负的同权偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同奖励 proxy 闭环不代替独立评价 |
| [SoLoPO](https://arxiv.org/html/2505.11166v1) | 2025-05-19 | 区分短上下文偏好构造与相同任务信息的长上下文奖励一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：上下文新增关键信息时不应施加相同一致性 |
| [HAPO](https://arxiv.org/html/2505.11225v1) | 2025-05-19 | 以题目历史最短正确长度作渐进奖励基线，不使用全局固定罚则；2 + 1 + 2 = 5 | 标准完成 | 仅报告：重复见题及可验答案的窄分支 |
| [Is PRM Necessary?](https://arxiv.org/html/2505.11227v1) | 2025-05-19 | 把问题求解、第一错步判断、候选重排拆开，以同样本数多数票作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断数学实验不取消过程监督 |
| [Semantic Caching of Contextual Summaries](https://arxiv.org/html/2505.11271v1) | 2025-05-19 | 按文档和相近问题复用中间摘要而非复用答案，重新生成以保留查询差异；2 + 2 + 1 = 5 | 标准完成 | 仅报告：短 QA 和模拟请求的成本阈值不外推 |
| [SelfBudgeter](https://arxiv.org/html/2505.11274v1) | 2025-05-19 | 显式训练输出预算并使生成长度遵守它，区别于单边长度惩罚；2 + 1 + 2 = 5 | 标准完成 | 仅报告：估计长度不是 wall-clock 或硬限制保证 |
| [When Thinking Fails](https://arxiv.org/html/2505.11423v1) | 2025-05-19 | 在规则与组合型指令下检验强制显式 CoT 的负作用并比较路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：约束样本与提示策略限定，不归因所有推理 |
| [Illusion or Algorithm?](https://arxiv.org/html/2505.11004v1) | 2025-05-19 | 分别扰动 token 频率和任务难度，并用预训练中间 checkpoint 判别 ICL 形成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：probe 相关性不证明独立符号程序 |
| [Double Binary Factorization](https://arxiv.org/html/2505.11076v1) | 2025-05-19 | 用两个 sign 矩阵的中间宽度配置有效 bit/weight，区别于固定比特量化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线分解和双次计算仍需端到端验证 |
| [Group Think](https://arxiv.org/html/2505.11107v1) | 2025-05-19 | 从轮级独立采样改为共享可见的同步 token 线程；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用最长线程作延迟 proxy 不能签实际 SLO |
| [DiCo](https://arxiv.org/html/2505.11196v1) | 2025-05-19 | 以通道选择缓解替换 DiT attention 时卷积通道冗余，比较同尺度设计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定生成分布与实现不会淘汰全局 attention |
| [NoPE: The Counting Power of Transformers with No Positional Encodings](https://arxiv.org/html/2505.11199v1) | 2025-05-19 | 平均全部最大分位置保留出现次数的信息，改变无位置编码下的计数表达边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理想化编码器的表达定理不直接决定因果 softmax 模型的训练与部署 |
| [A Fourier Space Perspective on Diffusion Models](https://arxiv.org/html/2505.11278v1) | 2025-05-19 | 将 DDPM 频率 SNR 偏序与谱细节质量拆开，并试验 EqualSNR；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同 FID 不等同细节失真，也不证明所有数据需等 SNR |
| [Temporally-Grounded Language Generation](https://arxiv.org/html/2505.11326v1) | 2025-05-19 | 让视觉新帧和生成共用时间轴并评价说得对也说得及时；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线时间对齐不代签在线延迟 |
| [LegoSLM](https://arxiv.org/html/2505.11352v1) | 2025-05-19 | CTC posterior 与 LLM embedding 给语音编码器可交换接口，比任意 latent 投影有明确配对语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共享词表及校准限定换编码器实验 |
| [QVGen](https://arxiv.org/html/2505.11497v1) | 2025-05-19 | 训练期暂挂辅助低秩路径、逐步淘汰后交付低比特图，区别于永久保留残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频模型上的 QAT／kernel 配方非通用性能保证 |
| [GitHub Copilot coding agent：公开预览](https://github.blog/changelog/2025-05-19-github-copilot-coding-agent-in-public-preview/) | 2025-05-19 | 用 issue 分派后台执行、Actions 隔离环境和 PR 人审消费，区别于同会话内编辑；2 + 2 + 1 = 5 | 标准完成 | 仅报告：版本事实，无公开同条件效果或安全对照 |

## 4. 证据与知识整合

### [TokenWeave](https://arxiv.org/html/2505.11329v1)

精确 v1 §§3.1–3.3，Figs. 8–10：考虑 GPU wave 而不是机械等分，将一个推理 batch 划为两个近等的 token 集；同一序列的 prefix 先于 suffix，因果依赖仍由 chunked attention 和 stream 同步处理。ReduceScatter 后每个 rank 持有一组完整 token 向量，在 AllGather 前做每 token RMSNorm；Multimem/NVSwitch 支持的融合 kernel 降低通信侧占用的 SM，才能与另一组计算并行。§4、Figs. 11–13 使用 vLLM V1 `v0.8.5.dev106`、8×H100 DGX／同机 TP4，对比有无 Multimem 的非重叠基线，关闭 prefix cache。单次 prefill 对照中，TP8 Mixtral-8×22B 在 1K 和 2K 输入 token 有净开销，不能以 dense 模型的同长度收益代证。混合负载吞吐测试另有 chunk 大小和是否启用重叠的门槛，不能把两种阈值混为一谈。no-comm 是反事实耗时参考，不是同语义对照。Ch37 高速互联段补入归约后行布局、Norm 放置与切分波次约束，保留普通 AllReduce 后本地归一化；并非接管 serving engine 的全部调度。

### [MegaScale-MoE](https://arxiv.org/html/2505.11432v1)

精确 v1 §§3–5：attention 的 SP 与 expert 的 EP 分开选，完整 MoE 层的调度可跨算子重叠传输、梯度和重计算，直接依赖的投影/collective 则按 tile、设备侧通知做算子内重叠。通信压缩另改变字节数和数值路径，不与 overlap 重复归因。§6 的 352B 整栈吞吐比较（1,440 张 H800，序列长度 8192，全局 batch 720，PP15）采用两侧不同的域内并行布局；相对调优 Megatron-LM `f1f03922` 的收益不归给单个优化。§6.2 的压缩对照另用 7B MoE 比较 BF16 all-to-all 与 FP32 reduce-scatter，观察到相近训练损失；§6.3 的 FP8 曲线另为 35B 从头训与 176B 续训，不是完整规模、同配置的质量证明。Ch36 只补 §5 的 DP 梯度路径：本地 FP32 累积后一次转 BF16、A2A 交换分片，再由 owner FP32 求和；交换缓冲仍计费。不把该分支外推到 SP/EP、FP8、任意拓扑或完整收敛。

### [Conditioning Matters / Cocos](https://arxiv.org/html/2505.11123v1)

精确 v1 §3.2/Thm. 1、附录 A 与 §4：在使用共同的积分分布且模型的两条件输出与参数梯度足够接近时，独立源分支的两条件梯度差可被小量约束。条件相关 Gaussian 用编码器产生初态均值；零幅度且单位方差恢复原独立源。换初态后存在不同条件采样分布带来的额外梯度项，并不证明梯度一定拉开、优化一定收敛或策略一定正确。§5.1–5.5 用作者机器人任务对照观察弱条件下的收益，更新步数不等于总时间，额外条件编码器及闭环测试仍有成本。[arXiv v1 版本页](https://arxiv.org/abs/2505.11123v1)标记与 [EmbodiedMAE](https://arxiv.org/html/2505.10105v1) 有较多文本重叠；前者 §3–4 与后者 §2 的条件源和视觉遮罩机制不同，相近的机器人和基准配置不算独立复现。Ch24 已承载的只是「条件可改变源分布并须匹配反向过程」；弱条件下的梯度收缩是受限新增证据，留在本日报，不提升为通用 Books 结论。

### [Delta Attention](https://arxiv.org/html/2505.11254v1)

v1 §3 和 Alg. 1：定期取 dense attention row 与同位置稀疏 row 的输出残差，加到附近稀疏输出；不是另训练或恢复被剪 KV。§4 Tables 1–3、Fig. 7 把同稀疏策略加减修正、full-attention 基线分开：RULER 131K 的恢复和 1M 单 attention 层相对 FA2 的速度不共用一个测量。跨段/邻近 query 差异大时残差可失准，dense 锚点仍付费；不以该层速度推服务 TTFT。

### [GiGPO](https://arxiv.org/html/2505.10978v1)

v1 §§4.1–4.3：同任务同初始环境轨迹先估 episode 相对优势；重复环境状态经 key 分组，分别比较从该处观察到的折扣余回报，再结合两路优势。§5 的 Qwen2.5-1.5B/7B 实验为 ALFWorld 与 WebShop；§5.3/5.5 区分去掉微优势与重复采样开销。没有新增 rollout 不等于 state identity 免费；部分可观察或低重遇率时不把文本观察碰撞当同状态，也不将启发式信用分配当因果归因。

### [On Next-Token Prediction in LLMs](https://arxiv.org/html/2505.11183v1)

v1 §§3–5 和结论：给定条件下序列的一致性目标不唯一。以 N-gram Hamming 衡量固定输出的期望风险，若随机解码分配了正质量给次优输出就不能实现同一最小风险；以整序列交叉熵拟合数据分布时，非退化分布上的确定性解码不能覆盖支持，逐 token 无改动抽样则在其收敛假设下可一致。此处不把模型估计正确、语义事实真、有限宽 beam 全局最优混为一事。

### [PoE-World](https://arxiv.org/html/2505.10819v1)

v1 §§3.1–3.3：状态拆为对象属性，小程序分别约束转移，权重组合决定观测/状态后验，必要时加入硬约束；预测被规划消费而非作为已发生事实。§4 Tables 1–4 对照 WorldCoder、环境经验算法、去掉硬约束与随机帧预测，两类 Atari 和变体，有限示范初始化，强调训练步和对象状态接口。单步预测、反事实轨迹、总成本分别评价；对象提取、专家生成与权重更新也是成本。

### [CICD：Mitigate Language Priors in Large Vision-Language Models](https://arxiv.org/html/2505.10634v1)

v1 §§IV–V，Fig. 4、Tables I–III：同一前缀分别走原图和低相关替代图，按 logit 分布差决定是否抑制，保留正常语言先验分支；作者比较 VCD 等对照与 POPE、CHAIR、AMBER，检索图库 MSCOCO，RTX 3090。阈值来自所测图像／模型统计；第二组图和双分支有开销，“保留语言先验”不等于完全无损。

### [Tracr-Injection](https://arxiv.org/html/2505.10719v1)

v1 §§3–7、Tables 1–2：编译的 RASP 变量投到 GPT-2 residual stream 的可读子空间，以输出监督及保持原模型的 KL 对照，三种任务各测 ID/OOD 及外部文本困惑度；附录 A 和 Fig. 3 区分有针对方向的扰动与随机方向。有限任务可写出算法才有该教师；变量线性可读、因果相关都不推出任意模型天然学会该算法。

### [OTT: Accurate KV Cache Quantization](https://arxiv.org/html/2505.10938v1)

v1 §§3.1–3.2 Fig. 2：分组量化时跟踪偏离 K/V 分布模式的 token 保留原精度，分别消费旧的量化 cache、近端 residual 和离群向量。§4 对照 FP16 与同设定 2-bit KIVI，报告 Llama 系列的多任务质量。Fig. 3(a,b) 用 A800 80GB 比较固定输入输出长度下不同 batch 的吞吐和总峰值显存；Fig. 3(c) 用 A100 40GB、batch=1 比较不同序列长度的总峰值显存，均非仅 KV 峰值。残余原精度数据、找离群和兼容 kernel 均占资源；不能把最大吞吐改进当通用倍率。

### [Efficient Attention via Pre-Scoring](https://arxiv.org/html/2505.11040v1)

v1 §3、§4.1–4.4：聚类或 leverage 先选 key，接 HyperAttention；验证单层速度、ChatGLM2 长序列 PPL 和 monkey-patched ViT。固定预算时部分条件下聚类优于 leverage；单层微基准不含生产调度统计，也不能证明 key 的 query 无关重要性对短暂局部依赖成立。理论依赖 planted 结构，并非所有 attention 的保证。

### [Group Preference Optimization for Diffusion](https://arxiv.org/html/2505.11070v1)

v1 §§4.1–4.3 与 Fig. 2：近乎等价的 pair 会被 DPO 当明确胜负；扩到组并按奖励离差重权，离差为零需要退路。§5 以 SD3.5、SDXL 等在计数、渲染文字及组合图文 benchmark 比较；计数/OCR 等评委既定义部分优化目标，又与报告指标有关。测试同训练评委有选择效应；没有循环改良保证，训练生成/打分不因零新增推理模块而免费。

### [SoLoPO](https://arxiv.org/html/2505.11166v1)

v1 §§2、3–4，Table 2、Figs. 2/4：短版采 preference pairs，构造共享答案信息、加无关段落的长版；短 PO 后加入 reward alignment，可用 chosen-only 减少长输入调用。对照 LongPO 的公开及重训版本、DPO/SimPO/ORPO 和长短评价，训练效率单测。不是长信息无关都正确，更不应把真实跨文档组合证据等同可移除噪声。

### [HAPO](https://arxiv.org/html/2505.11225v1)

v1 §3 与 Fig. 2：为题目保留已见正确解的最短长度，正确与长度奖励分开更新，鼓励超越历史；§5 Tables 1–4 在 1.5B 中文/英文系列数学基模变体上对比原模型、固定长度与 query 级策略及消融。平均少 token 可伴正确率下降，各题/难度不等；历史依赖重复看到同一可评分问题，不是推理路径正确或服务净速证据。

### [Is PRM Necessary?](https://arxiv.org/html/2505.11227v1)

v1 §§3–4，Fig. 1、Tables 1/4/5：Qwen2.5-7B DAPO rollout 随训练记录 ProcessBench 判错表现；另在相同候选数比外置 PRM、Self-PRM 和多数票。能力萌芽与判断可靠是两回事，困难题 Self-PRM 对错误途径出现较多误判，局部错误识别既不能证明人类过程监督必要，也不支持拿掉它。

### [Semantic Caching of Contextual Summaries](https://arxiv.org/html/2505.11271v1)

v1 §§3.2、4–5：先定位同文档下的相近查询，重复使用该查询的条件摘要但重新作答；Figs. 7–8 同模拟流程比较全文、每次生成摘要、通用摘要与缓存摘要，并拆解 encoding／生成／查找耗时，阈值和 hit/utility 不同步。NQ、TriviaQA、合成 arXiv 案例是有限短问答，判定相似不保证证据覆盖、隔离或 freshness，不能扩到共享答案缓存的命中承诺。

### [SelfBudgeter](https://arxiv.org/html/2505.11274v1)

v1 §§3–5，Table 2：输出拆为预算和解答，冷启动格式适配后用带预算惩罚、贴合奖励与正确性奖励的 GRPO；同 1.5B DeepSeek-R1-distilled 基模对 L1-Max，分看 GSM8K/MATH 的准确率、实际输出长度、预算匹配度。预算偏差依旧存在，硬上限和 deadline 仍由外部执行，平均压缩不能推吞吐或所有难题无损。

### [When Thinking Fails](https://arxiv.org/html/2505.11423v1)

v1 §3 Table 1、§§4–5：同模型比较原提示与显式 CoT，在 IFEval 与 ComplexBench 的可验证约束下多数设置退步；分类选择、反思等有部分恢复。注意力和失误类型诊断不等于可干预的充分原因，也非所有 reasoning 模型本身更差；判断依据是本任务是否需显式推理、是否保留格式/组合约束。

### [Illusion or Algorithm?](https://arxiv.org/html/2505.11004v1)

v1 §§3–6、Tables 1–3：Pythia 多尺寸与训练中间点，替换低频 token、升高模式任务难度；简单复现不等于语料记忆，高频偏好及困难配置的退化也不支持频率无关的固定符号算法。Residual SVD 的趋势相关是机制线索，不是对隐藏算法的因果定位。

### [Double Binary Factorization](https://arxiv.org/html/2505.11076v1)

v1 §§3–4，Tables 1–3：两份带 scale 的 sign 矩阵，中间维度可按层分配，保持 FP16 activations；Llama2-7B/Llama3-8B 的等效 bits/weight 及模型质量对照 OneBit/低位宽 PTQ。§4.4 小 batch 的特定 kernel 运行与一般 decode 不是一回事，需计两次乘、scale、rank 与 layer 形状，不能以“二值”承诺统一加速。

### [Group Think](https://arxiv.org/html/2505.11107v1)

v1 §§3–4 使各 thinker token 同步并可看其他线程已生成部分；与单 CoT、互不可见的平行采样比较枚举、分治及代码组件覆盖。主要横轴以最长线程 token 数代理延迟；共享 attention、并行显存与聚合都要付费，低 batch 余量是前提，不作在线运行/安全主张。

### [DiCo](https://arxiv.org/html/2505.11196v1)

v1 §§3.2–3.4、§4 Tables 1–3：depthwise/pointwise ConvNet 路径上加紧凑通道注意力，对照直接卷积替代与按同训练步和大小评估的 DiT 家族。在 ImageNet 类条件设置见质量／耗时取舍；部分消融未启用 FA2，数值不能移到不同 attention 后端、分辨率、训练预算或流式视频。

### [NoPE: The Counting Power of Transformers with No Positional Encodings](https://arxiv.org/html/2505.11199v1)

精确 v1 §§2–4、定理 1 与推论 2：用带结束标记、无位置遮罩、常量位置编码、有理数运算与 ReLU 的编码器做语言识别。不是只挑一个最大分位置，而是平均所有并列位置；同类 token 的出现次数因此进入值的均值。作者证明该模型可识别的计数语言恰对应由有限布尔组合的多项式不等式描述的次数集合（半代数集合）。例如能比较 `2 × a 的次数² < 总长度²`，却不能分辨 `a 的次数` 的奇偶；限定其他符号次数为零后，有限个固定多项式的符号最终不再翻转。该结果回答了「无位置编码却仍能计数」的一个模型条件，不给普通 causal mask/softmax、有限精度或能否从训练数据学会的通用结论。

### [A Fourier Space Perspective on Diffusion Models](https://arxiv.org/html/2505.11278v1)

v1 §§2–4 Figs. 2/3、Tables 1/2：等方差白噪声叠加到频谱能量不均的数据后，高频以更低 SNR 较早被淹没，有限反向过程对该区间的近似更难。EqualSNR 改协方差策略；CIFAR10 等 aggregate FID 相近但高频判别试验有区别。谱增益与域内细节取舍不证明所有分布改用频率均衡；这里只采用通用生成机制，不采科学领域应用。

### [Temporally-Grounded Language Generation](https://arxiv.org/html/2505.11326v1)

v1 §§3–6：持续来帧时把 visual token 与文本生成按时间索引交织，使当前 utterance 可以消费新观测；TRACE 联合内容与时间匹配。同任务上用 SoccerNet／HoloAssist 与 VideoLLM-Online 对比，整体质量仍有限，离线重放的事件对齐不包括真实 ingest/decode 排队和端到端 deadline。

### [LegoSLM](https://arxiv.org/html/2505.11352v1)

v1 §§3.2–3.5、§5 Tables 1–3：用 USM 的同词表 CTC 后验对 Gemma embeddings 加权；比 top-1 ASR 文本保留替代候选，比自由投影保留词表坐标。MLS WER 和换不同训练设置的 USM 对照表明同接口可部分替换，而 blank、softmax 温度、词表和训练/语言支持都要校准，不能推任意 encoder 插拔。

### [QVGen](https://arxiv.org/html/2505.11497v1)

v1 §§4–5、Fig. 3、Tables 1–3：以辅助分支改善低 bit 视频 QAT 中梯度/损失，再用 SVD 丢弃低贡献方向直至可去分支。CogVideoX、Wan 多规模固定各自 49/81 帧，VBench 与 W3/W4 的 PTQ/QAT、同模型 BF16 对照；W4 大部分指标接近但并非均一致，低 bit 仍见退步。A800 per-step DiT 加速≠完整视频端到端节省；辅助训练显存、SVD、teacher 仍付费。

### [GitHub Copilot coding agent：公开预览](https://github.blog/changelog/2025-05-19-github-copilot-coding-agent-in-public-preview/)

本窗只采用首个 Changelog 的 issue 分派、Actions 内独立后台运行、检验后推 PR 并请求人工 review，以及企业管理员启用条件；不能以宣传“安全”代替权限模型、秘密隔离、部署审批或拒绝条件的实测。产品长文落下一北京日，不把那里披露的 CI gate、branch policy、session logs 倒填为当天 Changelog 支持的事实。仅报告历史预览，不改变实际权限策略。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得相应材料或授权后定点重开。

- 日期边界：长上下文工具评测 `2505.10570`、跨模态画线复杂度 `2505.10583`、CRM `2505.10597`、MIRAGE `2505.10604` 与 MMLongBench `2505.10610` 的直接公告证据不足。精确 DataCite 界均跨日；官方历史日列表不支持，具名公告检索受超时/429，不能以聚批或第三方日期下结论。MIRAGE 原文有提示干预和图像翻转对照，不按「只有 benchmark」排除；日期未证前不入候选，也不采未明确标签重算的翻转结果作空间能力结论。MMLongBench 早期 commit 不证明当时可见，[05-19 共同作者公开介绍](https://huggingface.co/papers/2505.10610#682b02f6d4b7c49ae0221267)也不能锁定首次正文。重开只需对应官方首公告/有公开日期的作者同核心正文；[原始标识、尝试与界](../_sources/daily-20250520/RESEARCH.md#日期例外)。
- 版本边界：[FALCON](https://arxiv.org/abs/2505.11192v2) v2 因错误需实质修订而撤回；精确 v1 HTML 也仅列 ALBEF、BLIP-2，不能从后续版本回推首版配置。v1 的受影响结论不采用；重开须作者明确撤回影响和可采对照。Phare 的[原发布者 02-19 介绍](https://www.giskard.ai/knowledge/giskard-announces-phare-a-new-llm-evaluation-benchmark)与 [04-30 实验](https://www.giskard.ai/knowledge/good-answers-are-not-necessarily-factual-answers-an-analysis-of-hallucination-in-leading-llms)不重计；只在取得带日期的协议、可区分早期材料与精确 v1 新增内容时恢复防御性测量。[具名记录](../_sources/daily-20250520/RESEARCH.md#准入校准与代表性排除)。
- 外部保留：腾讯混元、用户指定的 Google OpenReview 原件保持停止；未访问、查找或换源恢复。不作为证据、不写 Books、不作覆盖无遗漏判断。仅用户明确重开后处理。
- 窗外：Seed-Coder 同核心 05-08；OWASP ANS 同核心 05-14；GitHub 产品长文和 llm-d 05-20，各为独立线索，不阻塞本窗。

## 6. 复核

复核者：`/root/audit_20250520`（独立于报告作者与 Books 编辑）

结论：通过

以当时公告规则、DataCite 原字段及 GitHub 原页复算日期，逐项核对 27 个 arXiv v1 与 1 个发布家族的日期、准入、证据、评分及处置。分层抽查 FMware、AutoRAC、InfantAgent-Next、Cochain、OE-VLA、MIRAGE 与 NoPE；另核 FALCON 撤回、Cocos 文本重叠、Phare 历史发布、具名安全排除与 Seed-Coder/llm-d/A2A/GitHub 的跨日边界，不将 502 条宽路由称为逐项审查。复核补入 NoPE、将 MIRAGE 改为未定日期保留，并纠正 FALCON 版本、GiGPO v1 任务与 OTT 实验硬件归属。逐段核 Ch36、37 实际写入和前后衔接，Ch24 已有覆盖限于源分布与反向匹配；未访问两项停查材料。语义复核与 V3 结构校验分别执行。
