# 2025-04-30 Daily：正式作者证据与具名修订

本档记录作者实读的本窗原件和 Books 比差。[独立回执](INDEPENDENT.md)已核两批准入，首批六项正式证据通过、VCBench 人口措辞修正待回看，首批七项 Books 处置均同意。后批与本档新增差分仍待非作者，未复现实验，未改 Books。

## Qwen3 官文与固定首发配置

[原始 Qwen 博文](https://qwenlm.github.io/blog/qwen3/)实取 71,638 B，SHA-256 `e94e989ce505fe3f83bf891f70a7e00d1ae3e7b560dd99fdd0d6249d933d6ace`，HTML 的 published/time 精度均为 `2025-04-29T04:00:00+08:00`。两官方模型仓库早期 commit 中有北京 04-28 的上传日志；commit 时间不是匿名公众可下载的时钟。本窗认定的是官文公开事件，不猜测权重逐分首可见时间，也不用 [5 月技术报告](https://arxiv.org/abs/2505.09388v1) 补首发实验。

实读原文 Key Features、Pre-training、Post-training、Develop。首发说明将长 CoT 冷启动、推理 RL、思考模式融合、通用 RL 分开；模式融合使用长推理与通常指令样本，同一 post-trained 权重可消费两种运行协议。部署分开三件事：

- [235B-A22B 的固定卡](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/58ccb6e3fb22606f13e07de68b71f8fbce40a375/README.md) 和 [tokenizer 配置](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/58ccb6e3fb22606f13e07de68b71f8fbce40a375/tokenizer_config.json) 实核：默认打开思考；`enable_thinking=false` 在该模板发出空 think 段，不是换一份权重或关掉可证的内部推理过程。开启时的 `/think`、`/no_think` 是软模式指令，不是最大生成长度或服务调度预算。
- [同一 SHA MoE 配置](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/58ccb6e3fb22606f13e07de68b71f8fbce40a375/config.json) 是 128 experts、每 token 选 8；卡报 235B 总量、22B 激活。对照 [32B 固定 dense 配置](https://huggingface.co/Qwen/Qwen3-32B/blob/ba1f828c09458ab0ae83d42eaacc2cf8720c7957/config.json) 不含 MoE 路由。激活参数不是权重驻留、总 FLOPs 或服务时延。native 32,768、模型配置 `max_position_embeddings=40960` 及扩窗 YaRN 口径分别保存，不能拿它们当同一种长度承诺。
- 原卡按模式建议不同温度/top-p：思考为 0.6 / 0.95，非思考为 0.7 / 0.8。官文质量与思考预算趋势不单独识别训练阶段的因果或模型间同成本优势。未运行推理，保留完整 template/parser/decode、请求分布及每模 SLO 复验。
- **深入完成；仅报告。** [Ch56 Reasoning Budget](../../../../../books/part-05-inference-system/56-inference-scheduling.md#reasoning-budget-必须进入调度与评估身份)已有 checkpoint/tokenizer、effort 路径、实际预算和停止策略分账，后段另列 answer reserve。新增的是这版 Qwen3 的模型和模板接口，不是能移植到任意权重的硬样式保证、成本曲线或调度机制。
- **本窗具名下游反例，不计第二个家族。** [llama.cpp #12828](https://github.com/ggml-org/llama.cpp/pull/12828) 的 Qwen3／Qwen3MoE 架构支持合入在 04-09 09:47:36Z；[本窗 #13178](https://github.com/ggml-org/llama.cpp/issues/13178) 的 b5217／e98b3692、30B-A3B GGUF、ROCm 日志显示模型可进入 warm-up，模板逆序切片在 minja 不能解析并回退 ChatML；项目成员同窗确认缺少切片步长支持。它只证一版前端不能兑现官模模板，不是模型本身损坏。[#13189](https://github.com/ggml-org/llama.cpp/issues/13189) 的 b5218 标签观测只作具名报告，不能指认相同根因或用输出标签推断内部推理；不采用窗外修补。原件时钟与范围见 [按需来源](SOURCES.md#本窗实际触发与非重叠补证)，不作为写书理由。

## VCBench v1

[§§3.1–3.2、Table 2、§4.2/Fig. 4/Table 3、§5.3](https://arxiv.org/html/2504.18589v1)：从中文小学数学教材筛多图题，再译制与人工筛选，成品 1,720 题、6,697 图。v1 Table 2 所列模型的多图总体均分最高 49.77%；摘要称测 26 个，§4.1 写 21，表中实列 23 个模型（不含人类、随机），不合并人口口径。单图条件把原视觉与文字排进一张图，不是只保留其中一幅。§4.2 报平均相对提升 42.3%，而 Table 3 的 LLaVA-Interleave-7B 从 35.47 到 29.24（相对 -17.6%）；视觉布局、分辨率与编码开销同时变化，不是只改变多图关系能力的因素实验。§5.3 的人工错误分类是小模型集上的诊断，正文说四个、图注列三个，不和主表正确率或总体错误率混用；重构和人工检查也不证明预训练无污染。

**标准完成；仅报告。** [Ch66 结构任务评价](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)已要求多图/图示合同、原图和标签身份、分报读取与推理失败。本例增加受限的合图反向与模型家族差异，不把拼图或单图当通用修复，保原多图主条件。

## Mem0 v1

[§§2.1–2.2、3.1–3.2/Table 1、4.2–4.5/Table 2、Appendix A](https://arxiv.org/html/2504.19413v1)：先提取候选事实，再把相似旧记忆与候选比较并执行 ADD/UPDATE/DELETE/NOOP；图变体存实体与关系。LOCOMO 是 10 份长会话；对单跳、多跳、时间、开放域题分报告，裁判读问题、参考和生成答案，作者重复 10 次报告，不等真人独立裁判。图记忆的分项并非一致优于基础 Mem0；full-context J 约 73%，高于基础及图变体，但本实验总 p95 17.117 s。基础 Mem0 p95 搜索 0.200 s、总响应 1.440 s；图变体总响应 2.590 s。OpenAI 行使用人工导出记忆、回答时不执行在线检索，不代表同操作的公平搜索延迟。约 7k/14k 是基础/图变体每会话存储 token，不是提取、embedding、图更新、生成或长期维护的总费。

**标准完成；仅报告。** [Ch77 Memory Write](../../../../../books/part-07-agent/77-memory.md#memory-write-是高风险决策)已有原始记录与派生事实的分责、更新/撤销与原证据回读；[写入与读取干预](../../../../../books/part-07-agent/77-memory.md#用干预矩阵定位写入检索与阅读失败)已有固定构造/检索的比较约束。此处只有特定后端与基准的读写账，保 full-context 的质量反侧，不将 benchmark 题作生产 SLO、实际更新可信或产品首发。

## Bullet v1

[§§3.2–3.5、4.1–4.3/Fig. 11、4.5.1–4.5.2/Figs. 14–15](https://arxiv.org/html/2504.19516v1)：两阶段有各自队列与运行周期，Prefill 可在层边界让出、Decode 按迭代运行；预建不同 SM 份额的 streams，按执行时长和期限估计安排。CUDA 12.2、108 SM 的 A100 PCIe 80 GB 实验中，§4.2 相对 SGLang-1024 吞吐平均 1.09 倍、至多 1.20 倍；其他 chunk 设定不是同一分母。Fig. 14 的无资源分配/调度朴素并跑可伤 TPOT；SLO 分类平均准确率 88%，时长均相对误差 19.1%，预测不是 deadline 保证。

**标准完成；仅报告。** [Ch55 共驻与分离](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)已有独立队列/stream、动态 SM 分份、共享 HBM 争用与端到端 goodput 条件；这里保该实现的 profile、阶段边界和受限对照，不再加平行段落。负载突变或 profile 失配时应对照静态份额与 chunked 共批，不能据 SM 数换算延迟。

## GVPO v1

[§§2.2、3.2–3.5、Conclusion](https://arxiv.org/html/2504.19599v1)：对同题各回答的 `β log(π/πref) − r` 做组内方差，消去依赖题目而不依赖回答的归一常数。对于固定奖励/reference、且目标分布可表示及采样分布覆盖 reference 支持的理想分布问题，零总体方差锁定归一化的 KL 最优分布；只在被抽到的有限组拟合常数不检验未见回答。用独立同分布采样的样本方差结论，不为截断采样、变化行为分布的梯度或有限数据自动补齐支持。精确 v1 没有训练实验或学习曲线；分布唯一不等参数唯一、凸或优化收敛。

**标准完成（对证明支持做定点加读）；仅报告。** [Ch33 比较人口与尺度](../../../../../books/part-04-training-system/33-grpo.md#比较人口baseline-与尺度必须分开检查)已有同 prompt 中心化 log-ratio/reward 以及输出坐标性质不等参数优化保证。GVPO 保留自己不做两侧标准差归一的方差目标和更强支持条件；没有证据把它提升为 Ch33 建议的训练替代。

## semi-PD v1

[§§4.2–4.5/Figs. 6–8、7.1–7.2/Figs. 13–15](https://arxiv.org/html/2504.19867v1)：分别运行的 MPS worker 持有不同 SM 份额，共用常驻进程中的权重与分页 KV。已有页按 block table 读写；分配是另一种竞态，Fig. 7 用原子分配防止重复挑中空页。更换份额时起新 worker、让旧 worker 到安全迭代点，同一布局接续而非每次搬回 KV；过渡期仍争计算/显存资源，多卡原型要求两阶段同 TP/PP 布局，不移除 collective。DeepSeek-V3 / MATH-500 的 P90 TTFT 有反退；Llama 的到达率及 SLO attainment 比较不是这一请求时延对照。

**标准完成；已有覆盖。** `INFER-PD-DISAGGREGATION` [Ch55 共驻与分离](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)已确切引用该 v1，写清常驻状态、计划换进程、原子分配、最后提交位置、共享争用和同布局限制，并保同一实验反退。书稿不重复新增，也不把相同 GPU 上的状态共享归给 Bullet。

## SwiftMoE v1

[§§3–4、5.1/Table 3](https://arxiv.org/html/2504.19925v1)：以旧负载选择下一步副本位置，optimizer states 仍驻静态 shards；当前梯度按当前副本计划归约，更新后的权重按下一步布局发回。固定副本槽数下可以复用原有发权重的通信量口径，不等每步时间、跨 rank 路径或重排费用为零。原 16 A100、125M GPT-Small 到验证 loss 4.0 的实验中，时间比 DeepSpeed 少 30.5%，比高重平衡频率的 FlexMoE 少 25.9%；少丢 token、到达目标的迭代数及迭代本身耗时共同影响结果，不是同质量随规模保证。

**标准完成；已有覆盖。** `TRAIN-ZERO` [Ch39 参数复制域](../../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner)已直接用该 v1 区分 optimizer owner、当前归约和下一步发布三种身份与 fallback；本次只保对照口径，不改书。

## OpenVLA-OFT v2 实质修订

[原版本记录](https://arxiv.org/abs/2502.19645v1)和[本窗 Replacement #1070](DISCOVERY.md#具名-replacement-差分)绑定同一家族，比较固定 [v1 Table II](https://arxiv.org/html/2502.19645v1#S5.T2) 与 [v2 §V-C/Table II](https://arxiv.org/html/2502.19645v2#S5.T2)，并实读 [v2 Appendix A-G/Tables XIV–XVI](https://arxiv.org/html/2502.19645v2#A1.SS7)，不从后出报告补读。两版原 HTML 为 290,244／326,799 B，SHA-256 分别为 `a0aa1c55365e21ea2cc39e622bde7613ef5d1cdb974253d132d34a0f7a2b4c99` 和 `cfe53480bce5fdab640f64c7e3bcd030af99ed8b04c0261ca2600b872c9a7444`。

- v1 仅有一个 Cont-Diffusion 效率读数；v2 固定训练 50 步，并列 DDIM 测试步数 50/10/5/2/1 与 LIBERO-Long 成功率。7 维动作、chunk 8；计时是 A100、单条指令/图像设定下 100 次推理平均。50、5、1 步分别是 1.9070 / 0.2279 / 0.0731 s，LIBERO-Long SR 91.1% / 90.0% / 0.0%；同表 Cont-L1 为 0.0729 s / 90.7%。只报指定生成设定加独立任务成功率，不把生成 Hz 当观察到控制命令的时钟，也不把一步失败推广到蒸馏过的另一个 policy。
- Appendix A-G 新增一个策略合训四类 LIBERO 及 FiLM 局部消融；BridgeData V2 新训练使用 50,365 条真实 WidowX 示教，基座已见过 Bridge 数据。Table XVI 的受测子集每任务 10 次，OFT 69.2% 对公开 OpenVLA 65.8%，不是独立的新环境泛化或实体安全认证，且不与 ALOHA 指令跟随结论偷换。

**重要修订，受影响内容深入完成，不重复评分；仅报告。** `MULTIMODAL-EMBODIED-VLA` [Ch26 VLA policy](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy)已分动作表示、去噪求解预算、质量与控制周期验收；新增是同配方的具体失败/成本曲线和测试人口，不提出新 controller、学习接口或通用步数阈值。未改书，待非作者复核差分和处置。

## 第二批正式作者证据

以下四项的[独立准入](INDEPENDENT.md#后四项准入与阈值定点)已通过。作者按限定补足：三项标准、一项深入；正式证据与四项仅报告处置待非作者，不重复首批。

### PARD v1

[§§2.2、3.1–3.2、4.1–4.3/Fig. 6/Tables 3–4](https://arxiv.org/html/2504.18583v1)：后续位置读已提交上下文和前置占位符，不读前一位置刚抽到的 token，因此草稿一次 forward 可给多个位置；target 仍负责 verify。训练会复制多份预测子任务，条件丢弃减少训练位置并保留下来的位置所需上下文；Fig. 6 的实际选值为 `r=0.7, r_min=0.2`，降得过多会退步，Fig. 5 的 0.5 是示意。单 A100-40GB 对照的 vLLM batch 1–16 中作者按设置择草稿长度，报 1.17–3.06 倍，不是固定工作点的生产吞吐或零草稿成本；草稿并行也不证明任意 verifier 保 target distribution。**标准完成；仅报告。** [Ch48 Drafter 演进](../../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)已有并行槽的依赖、mask 及实际 verifier 的分账；条件丢弃属于在该数据和训练预算上有界的一次适配。

### SCoT v1

[§§3.2–3.4、4.1–4.5/Tables 1–3](https://arxiv.org/html/2504.19095v1)：1.5B 草稿与 32B 选择使用各自的 LoRA，选稿器读 5 份草稿并可选“全错”；选中则让原目标模型基于草稿作答，拒全部则原目标重想。1 张／4 张 A100 PCIe 40 GB 的角色配置不同；Table 1 比的是 thinking latency，不能当匹配设备预算的整答吞吐。§4.4 的 GSM8K 样本 500 个，其中 50 个全错，适配选择器仅识别约一半；全错分支不是 correctness oracle。**标准完成；仅报告。** [Ch56 追加计算](../../../../../books/part-05-inference-system/56-inference-scheduling.md#追加计算选择谁来算算多久何时停止)已有停止、升级和独立答案验收；本稿是特定选择器与重算的代价反侧，不接管 Ch48 的严格 token 验证。

### Triton-distributed v1

[§§2.1–2.3/Figs. 3–4、3.4、3.7–3.8、4.2/Fig. 16](https://arxiv.org/html/2504.19442v1)：跨节点 AllGather GEMM 例用对称 buffer，通信、计算分 stream；分别调度传输 CTA，tile 的 `wait` 产生 token，再由 `consume_token` 约束该 tile 的后续 load。OpenSHMEM 对接 NVSHMEM/ROCSHMEM；两种 token 原语是补充扩展，不声称 OpenSHMEM 标准已有此接口。编译器表达这条顺序，不替代 payload 在接收侧可见、对应信号身份与 reset 回合、共享内存和通信 SM 资源；消息块大小可不同于计算 tile，重排须配合同一到达顺序。分布式 autotune 需全 rank 共同启动、重置信号和汇总，否则无法用单卡计时选共同配置。H800/MI308X 等内核对照不是整步；同 DeepEP 的 AllToAll 实验中 64 GPU Dispatch 即有反向，正文称 128 卡 DeepEP 最优，大 buffer、IBRC/IBGDA 与节点内 NVLink 路径不等条件。**深入完成；仅报告。** [Ch36 的 tile 级重叠](../../../../../books/part-04-training-system/36-distributed-training.md#overlap-不是免费隐藏communication-与-compute-共享资源预算)已有静态编译、跨队列 payload-before-event、完成可见性与合法分区；此版本特有两原语及 lowering 留作实现例，不声称自动移植或共享资源隔离。未核代码工件或复现。

### NORA v1

[§§3.1–3.3、4.1、4.3/Table 2/Figs. 5–6](https://arxiv.org/html/2504.19854v1)：Qwen2.5-VL-3B 加 FAST+ 的 2,048 个动作 token；基础模型读一帧、chunk size 1，长版本另训动作块。仿真 LIBERO 的 NORA-Long 平均 87.9%、Long 74.6%；在受测 WidowX 三任务子集，全执行五步观察到碰撞，改为执行首步再观察仍有多目标样例 0% 成功，加入干扰物也伤基础 NORA 与 OpenVLA。仿真和真机对照协议不同，不能单归 chunk、推控制频率因果或发布闭环安全；需计视觉编码、动作解码、控制和重观察。**标准完成；仅报告。** [Ch26 VLA policy](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy)已分表示、动作块与实际控制验收；留实机反侧，不升格为跨本体推理机制。

## RMSProp v5 理论修订

[原家族 v4](https://arxiv.org/html/2402.00389v4#Thmtheorem1) 与[本窗 #1235 精确 v5](https://arxiv.org/html/2402.00389v5#Thmtheorem1)实取 SHA-256 为 `eecbb8a4c2ddb030289e7dd060a737561210f3a887f1d92407b2909dc1395558`／`d50d9c0ba49c7e1e2ffc97d56def17342fc7b549094d7411aa658e12d09719e8`。比较假设 1–3、Theorem 1、Corollary 1，以及 [v5 §4](https://arxiv.org/html/2402.00389v5#S4) 末使用 Lemma 6 的不等式、[§5](https://arxiv.org/html/2402.00389v5#S5) 的实验读口。修订不重复评分。

- 两版都约束光滑目标、给定历史的无偏梯度及逐坐标条件方差上界 `σ_i²`；Theorem 1 仍用 `η=γ/√(dT)`、`β=1−1/T`、依坐标噪声上界及 `1/(dT)` 保底的初始二阶状态。不是给实用 RMSProp 常规默认值出的保证。
- 同一序列平均期望梯度 `ℓ₁` 指标下，Theorem 1 的首项为：v4 `d^(1/2)·√(2F‖σ‖₂/γ)/T^(1/4)`，v5 `d^(1/4)·√(2F‖σ‖₁/γ)/T^(1/4)`。提取两版共同外因子 `d^(1/4)/T^(1/4)` 后，平方根内的噪声因子由 `√d‖σ‖₂` 收紧为 `‖σ‖₁`。§4 末先按坐标守住 `K‖σ‖₁` 的二阶状态平方根和，再与下降量合并。Cauchy–Schwarz 给出新噪声因子不大于旧因子，各坐标噪声上界同幅时可相等。Eq. (4) 的 `F` 仍含 `‖σ‖₂`，两版第二项均为 `4F√d/(γ√T)`；v5 并非不依赖维度，也未证明二范数目标等价。
- ResNet-50 与 GPT-2 对照是梯度 `ℓ₁/ℓ₂` 诊断，不是对坐标噪声稀疏度的直接控制或证明 RMSProp 普遍快于 SGD。GPT-2/OpenWebText 梯度用 100 个 batch 聚合近似，§5 的训练日程和解耦 weight decay 不等于定理设置。

**重要修订，受影响内容深入完成；仅报告。** [Ch28 Optimizer](../../../../../books/part-04-training-system/28-pretraining.md#optimizer-不是与参数化无关的旋钮) 已分坐标历史统计与更新规则；这里收紧的是指定假设下的理论上界，不提供替换 optimizer、步长或预训练吞吐的证据。请非作者核两版首项、仍保留的 `F` 依赖和诊断人口，不写书。

## Reconstructing Context v1

[本窗 #575 精确 v1](https://arxiv.org/html/2504.19754v1)，实取 148,000 B，SHA-256 `f0ab18412eedee9594e287f9982da5fe9c3e6ea04520de1a53a5c52b7aab2321`。读 §§3.1–3.2、4.1–4.3、5.2–5.4/Tables 3–5。早切独立编码每块，晚切先编码文档再按 span 池化；§4.2 用最高块分数聚到文档，再做 top-k，不能当块级 gold 召回。Table 3 的 NFCorpus、BGE-M3 固定 512 **字符**，早切到晚切 NDCG@5 为 0.246→0.070；同表 Jina-V3 的 0.374→0.380 是相反方向。Table 4 的 MS MARCO、Stella-V5 也是早切占优；仅能约束这些 encoder 和检索协议，不识别内部机制或推出 late chunking 通常失效。

Table 5 同一 20% NFCorpus、Jina-V3 与固定窗下，0.309 对 0.317 分别是 late 与 contextual **整栈**的 NDCG@5。后者增加生成式补上下文、BM25/dense 融合及交叉编码重排；该子集排除了不在库中的文档标签，不能拿来与全语料表直接排名。§4 的 RTX 4090 24 GB 是子集/构建约束，完整成本还含生成、编码、融合和重排，不由检索小差额保证问答、吞吐或生产净价。§4.3 没有支持显著的生成质量差异。

**作者标准证据完成，待独立准入与证据回读；拟仅报告。** [Ch76 Chunk 编码顺序](../../../../../books/part-07-agent/76-rag.md#先保依赖与边界再为-chunk-选择编码顺序)已分前后切、文档与块的检索分母及回退，[融合](../../../../../books/part-07-agent/76-rag.md#hybrid-fusion-先定义分数接口再检查逐-query-伤害)已有排序组件和费用的分验。本证只保指定 encoder/语料下的可核负例和整栈混杂，不宣称新增索引接口或提出 Books 写入。
