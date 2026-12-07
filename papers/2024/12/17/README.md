# Daily Research — 2024-12-17

**规范：** V3
**窗口：** 2024-12-16 ～ 2024-12-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:30:10+08:00

## 1. 结论

长度预算能容纳全部证据，不代表模型能把证据合用。一组多跳阅读对照发现，改变金标证据间隔就可能改变答案表现；摘要使位置曲线变平，却可能同时降低绝对正确率。这一具体差额已进入 Ch75。两项规划研究从不同端口给出相同警告：对候选排序不等于判正确；求解器能在转写的世界内找到解，也不等于转写真正保留了原要求。

本窗 16 个材料家族达到证据审阅要求，其中 13 项首稿、3 项重要修订。DroidSpeak 的等量离散/连续重算比较已补入 Ch45；Andes 将抢占损失放回用户消费时线，作为本窗证据保留。Books 有 2 项整合、4 项已有覆盖，余 10 项仅报告。月之暗面 k1 原公告可核实发布，但不将其内部榜单或训练宣传作为机制证据。未证的早稿关系、机构历史目录缺口和暂停项单列于 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 12 月中段、[12 Days](https://openai.com/12-days/) Day 7–9；Day 8 直播起点在北京时间 12-17。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [12-15](https://web.archive.org/web/20241215201024/https://www.anthropic.com/news)、[12-21](https://web.archive.org/web/20241221164515/https://www.anthropic.com/news) 的 Newsroom 目标段；Elections/Clio 在前，Alignment Faking 在后。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Blog](https://deepmind.google/blog/) 和 [Google Research](https://research.google/pubs/) 的模型、训练、推理及多模态主题；Veo 2 等公告在北京时间 12-17。 | 已检查 | 无 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/global_search/?page=10) 的 12 月目标段及 12 月综合公告；已较早发布的同稿或 artifact 和本窗 arXiv 载体分记。 | 已检查 | 早稿边界见原始记录 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 的 2024 年末条目，12 月下旬 QVQ 不入窗。 | 已检查 | 无 |
| SRC-DEEPSEEK | [研究入口](https://www.deepseek.com/) 和 [DeepSeek-VL2 首发与版本](https://github.com/deepseek-ai/DeepSeek-VL2)，本窗论文载体与较早模型发布分记。 | 已检查 | 早稿边界见原始记录 |
| SRC-MOONSHOT | [开放平台 Blog](https://platform.kimi.com/blog)、[Research](https://www.kimi.com/blog/) 的相邻日期和 [Kimi k1 原公告存档](https://web.archive.org/web/20250906135434/https://mp.weixin.qq.com/s/8cip3dehL8OIfZSnbZ1ftQ)；原字段定 12-16。 | 已检查 | k1 原文无受控训练/机制证据，不入选 |
| SRC-TENCENT-HUNYUAN | 本次按用户指令暂停该来源，不经替代路径补抓。 | 受阻 | 暂停边界内未检查，只有另行授权才恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released) 和 GLM/CogVideoX 历史发布定点补查。 | 受阻 | 现有官方动态列表未恢复 2024-12-16 研究目录；见 §5 |
| SRC-BYTEDANCE-SEED | [技术博客](https://seed.bytedance.com/en/research) 和 [论文目录](https://seed.bytedance.com/en/public_papers) 的 2024 年筛选，读到前后日期两边。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓库](https://github.com/PaddlePaddle/ERNIE) 和千帆模型目录目标日期。 | 已检查 | 见原始记录的目录覆盖边界 |
| SRC-XIAOMI-MIMO | [MiMo 最初公开模型](https://github.com/XiaomiMiMo/MiMo) 的官方说明在 2025 年。 | 不适用 | 目标时期尚未出现此公开来源 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog) 与 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 的可见技术目录，定点追 2024 年 12 月模型资料。 | 受阻 | 相关公开仓库未补齐 2024-12-16 的官方研究/技术发布日期索引；见 §5 |
| SRC-ARXIV | [当期官方列表存档](https://web.archive.org/web/20241216023601id_/https://arxiv.org/list/cs/new) 的 New/Cross/Replacement 中，按规定分类的主题切片初筛；宽批次不是逐篇结案队列。 | 受阻 | CosyVoice 2 较早作者 PDF 发布状态与版本差额未能比较；其余准确归属见原始记录 |
| SRC-OPENREVIEW | [NeurIPS 2024 workshop 官方节目](https://neurips.cc/virtual/2024/events/workshop) 的 12-15 PST / 12-16 北京时间相关活动；仅查实际发布事件，不以现场宣讲重收旧稿。 | 已检查 | 暂停项目按用户要求未检索 |

[检索、首公开判断和筛选记录](../_sources/daily-20241217/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Evaluation Agent](https://arxiv.org/html/2412.09645v1) | 2024-12-16 | 自适应少样本与固定全量 benchmark 分责，显式暴露低预算二值统计的估计弱点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部探索和分桶近似不作为发布度量 |
| [Bench2Drive-R](https://arxiv.org/html/2412.09647v1) | 2024-12-16 | 闭环中的交通行为更新与传感器渲染各有所有者，像素改善不等于闭环通过；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [规则引擎状态与渲染](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#reason-then-rendertransition-token-是-proposal不是物理定律) |
| [Systematic Analysis of LLM Contributions to Planning](https://arxiv.org/html/2412.09666v1) | 2024-12-16 | 求解、判定和候选相对排序拆开测，实测反证只靠 LLM judge 即可放行；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [可行性与求解](../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器) |
| [DiP](https://arxiv.org/html/2412.09709v1) | 2024-12-16 | 对角输入传送和权重置换换掉行间对齐方式，改变阵列填充和缓存费用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限于特定 systolic array 映射与模拟 |
| [GReaTer](https://arxiv.org/html/2412.09722v1) | 2024-12-16 | 对生成的解题轨迹条件下的最终答案梯度排序离散 prompt 提案，不依赖闭源文字 judge；2 + 1 + 2 = 5 | 标准完成 | 仅报告：新优化器证据限于白盒、带标签与候选搜索预算 |
| [LinGen](https://arxiv.org/html/2412.09856v1) | 2024-12-16 | 双向扫描与有界局部窗口共同建模视频时空关系，改变长视频去噪的成本和质量边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留有限线性 mixer 对照，不推导在线或实时保证 |
| [RLDG](https://arxiv.org/html/2412.09858v1) | 2024-12-16 | 让专用在线 RL 策略产出训练轨迹，区分动作标签质量和访问状态的贡献；2 + 2 + 3 = 7 | 深入完成 | 仅报告：受限操作与数据来源干预，不把成功率归纳为通用采集配方 |
| [On the Limit of Language Models as Planning Formalizers](https://arxiv.org/html/2412.09879v1) | 2024-12-16 | 同时转写域与问题，通过自然程度变化和独立金标执行验证暴露转写错误；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [从原始语义到形式对象的边界](../../../../books/part-07-agent/79-planning.md#从原始语义到形式对象的边界) |
| [Simulating Hard Attention Using Soft Attention](https://arxiv.org/html/2412.09925v1) | 2024-12-16 | 建立温度、分数间隔与受限 hard-attention 模拟误差的关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定理针对形式模型，不作为稀疏 Attention 运行规则 |
| [GAOKAO-Eval](https://arxiv.org/html/2412.10056v1) | 2024-12-16 | 历年题面的早发模型对照、人工难度刻度和同难度得分差异拆开，暴露总分的测量盲点；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [分辨率、难度刻度与 cohort-relative 分数](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#分辨率难度刻度与-cohort-relative-分数先验证构念) |
| [Panacea](https://arxiv.org/html/2412.10059v1) | 2024-12-16 | 跳过高频非零高位片而代数补偿，展示量化产物与稀疏执行必须共同设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用布局与模型评估，不是已验证硬件或通用 kernel |
| [Lost in the Middle, and In-Between](https://arxiv.org/html/2412.10079v1) | 2024-12-16 | 固定证据集后还需检验它们的序位间隔及压缩后绝对准确率；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-CONTEXT` [为什么“全塞进去”会失败](../../../../books/part-07-agent/75-context.md#为什么全塞进去会失败) |
| [ResGen](https://arxiv.org/html/2412.10208v1) | 2024-12-16 | 生成器按位置预测 RVQ 累加表示，残差有码层但不再要求大主干逐层生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留具体模型因式分解和有限对照 |
| [Andes v2](https://arxiv.org/html/2404.16283v2) | 2024-12-16 | 重要修订：显式计入 token 调度抢占开销，并比较受控 burst 和真实到达轨迹回放；不重复评分 | 深入完成 | 仅报告：已有调度/费用抽象，保留成因消融和现场回放口径 |
| [GATEAU v2](https://arxiv.org/html/2410.15633v2) | 2024-12-16 | 重要修订：补充另一底座配对、离线 GPU 开销及无需扩展短窗的反侧，不重复评分 | 深入完成 | 仅报告：局部反例改变使用条件，不当通用样本价值估计 |
| [DroidSpeak v2](https://arxiv.org/html/2411.02820v2) | 2024-12-16 | 重要修订：等量重算的连续/离散对照边界及在线负载回放；不重复评分 | 深入完成 | 整合：`INFER-KV-CACHE` [跨 Adapter 复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享) |

## 4. 证据与知识整合

### [Evaluation Agent](https://arxiv.org/html/2412.09645v1)

v1 §3.2、§4.1、§7/Fig. 3/Tables 4–6：先由 planner 选评价维度和 prompt，运行图像或视频生成与工具评分，再根据结果继续采样。VBench/T2I-CompBench 对照限定同工具与 prompt 池，目标是命中基准分数的五级桶或相邻桶，并非保证恢复原均值和置信区间。3–9 样本一轮，在 Human Action/Scene 等二值比例维度反而薄弱，增至 30 的设定能改善部分吻合。因而少样本的收益和效度依统计目标而异；费用含模型采样/工具/多轮决策，误差口径和样本数须显式记录，不采用宣传倍率证明人评或回归替代。

### [Bench2Drive-R](https://arxiv.org/html/2412.09647v1)

v1 §3.2–3.3/Figs. 2–8 与 §4.2/4.4/Table 6：规划轨迹先交 nuPlan 行为控制器更新对象、地图与车辆状态，生成器再用这些状态、上一帧和附近真实参考渲染相机观测。训练时扰动上一帧并扩大参考距离，以缓解闭环偏离日志后的时空不一致；动态交通反应不是渲染网络自己预测。nuScenes 画面/感知指标较好，nuPlan 筛选的 Val14 闭环中 VAD 的 R-CLS 仅小增，后段仍有大量失败。画面更真实不证物理安全或真实闭环；Ch25 已把独立状态转移、渲染及闭环验收分开。

### [Systematic Analysis of LLM Contributions to Planning](https://arxiv.org/html/2412.09666v1)

v1 §3–6、Tables 2–4 与附录 B 对 GPT-4o、Claude 3.5 Sonnet 或 DeepSeek-Chat 验证三种角色，任务是健身、排课和旅行；不是把三者串成一个系统测端到端成功。比较启发式只在给定候选池里排序，不估绝对剩余代价；旅行的 verifier pass rate 为 0.455/0.489，接近均衡题集随机水平，而排序指标另有起伏。排课还同时出现输出看似完整但可行性低、可行性与最优性难度不同。实验支持角色限权，不证明 LLM 排序更快或全域更准。现有 Ch79 将候选引导、独立可行性和语义成功分责，数据作为该边界的早期反证留在报告。

### [DiP](https://arxiv.org/html/2412.09709v1)

v1 §III/Fig. 3–5：以 weight-stationary 阵列为基线，权重列先按列索引循环移位，输入在 PE 行之间沿对角传送并回绕，使一行输入、竖直 partial sums 和预置权重在相同周期正确相乘；它替换原输入/输出同步 FIFO 的必要性，不减少 GEMM 数学工作。§IV Tables I–III/Fig. 6 的比较是 22 nm、1 GHz Verilog 到 GDSII，64×64 INT8 tile 的 Attention/FFN shape 做周期准确模拟；序长 64–2048，比较同大小的 TPU-like 阵列，不是完整服务或颗粒无关的速度。layout 转换、外部搬运、padding 与 tile 利用率是应用费用；对商品 GPU、实际出片、精度和 SLO 不作声明。

### [GReaTer](https://arxiv.org/html/2412.09722v1)

v1 §4.1–4.4/Alg. 1 与 §5.1/5.4：冻结模型，前向给某个 prompt 位置一小组离散 token 候选；先采样固定的解题文本，再求其条件下答案交叉熵（加 prompt PPL 正则）对候选 one-hot 的梯度；优选三项再求值，逐位置更新。不对离散采样过程直接反传，也不把轨迹文本当验证器。去掉轨迹条件的消融在 GSM8K/FOLIO 有损，作者在 Llama-3-8B 与 Gemma-2-9B 做受限比较；候选生成、重采样、前后向和搜索成本仍付费，不保证换黑盒模型或输入分布后迁移。

### [LinGen](https://arxiv.org/html/2412.09856v1)

v1 §3.2–3.3/Figs. 2–5 把全局二次 attention 改成两个有界代价的分支：双向 Mamba2 按层旋转时空扫描并读池化 review tokens；固定窗口、交替偏移的 TESA 维持局部和中程相邻关系。随 latent 体素数的线性结论绑定固定窗口、状态维度及池化；双向扫描不是视频在线因果状态。§4.2/Fig. 6 的 4B、512p、17/34/68s 对 DiT-4B 的单 H100 延迟差随长度变化；Fig. 10 的质量还涉及分辨率迁移。§4.5/Table 2 的 512p/17s 对照中去 TESA 或 MA 分支后较快，但质量反退，单支较快也并非原目标下整体更好。该证据不支持通用端到端速度、在线并发或 SLO；未复现。

### [RLDG](https://arxiv.org/html/2412.09858v1)

v1 §3、§4.2–4.3、§5–6/Figs. 4–8：在 Franka 真机上用含人工干预的 HIL-SERL 训练任务专家，再采已收敛专家 episode，OpenVLA/Octo 仍监督行为克隆；不要求部署时运行教师。FMB 插入的受限反事实把人类访问的状态用 RL 教师重标动作：比较纯人工、混合和纯 RL，混合处于两者之间，说明在这组设置下动作标签与被访问状态都重要；不是一般性的干预因果分解。组合任务未覆盖部分仍靠人类示教，精确奖励、教师训练和闭环采样必须计费；快速放置也可能过早松手。准确率是有限 connector 范围、非通用本体或安全测试；没有把“好数据”等同于更多成功视频的通用结论。

### [On the Limit of Language Models as Planning Formalizers](https://arxiv.org/html/2412.09879v1)

v1 §3–5/§8、Table 1–4/Fig. 3、App. C–D：以 zero-shot 生成 domain 和 problem 两个 PDDL 文件，用搜索器判生成模型中的可解，再用金标文件和 VAL 独立判计划正确。Natural BlocksWorld-111 上 GPT-4o-mini 为 22/111 可解、3/111 正确；GPT-4o 为 73/111、66/111，而直接计划是 37/111。换成更像 PDDL 的叙述会改变解析难度，错初态、遗漏隐含谓词及错误动作效果比单纯语法问题更难发现；改词版并不是训练污染的充分反证。较小模型仍可能不如直接规划；两个积木域、全观察、金标可得，不能外推。Ch79 已以原语义、签名、可执行性与结果正确分开验收，这里只保留具体反例。

### [Simulating Hard Attention Using Soft Attention](https://arxiv.org/html/2412.09925v1)

v1 §3.2、§4.3、§5/Theorem 26：在有限输入字母表、固定层和 uniform/tieless 的 average-hard 模型中，uniform 层无 Q/K 打分而精确平均；tieless 层的唯一最大分数及长度相关间隔控制 softmax 的旁路质量，温度依间隔和激活幅度选择才有全模型近似界。布尔 LTL 构造可再经 MLP rounding 得真值，计数/一般连续值并不因此逐项精确。含任意 ties、常温普通位置编码、低精度设备的真实学得 softmax 或实际 top-k 稀疏执行均不在该定理域；没有系统性能主张。

### [GAOKAO-Eval](https://arxiv.org/html/2412.10056v1)

v1 §2.2–2.4、§3.1–3.4/Figs. 5–9。用已发布模型与之后开考的试题限制目标试卷重合，题面多种类型并有人类评分；按代理的题目难度拟 Rasch 后，检查总分附近不同题型的正确率与人工评分差异。模型跨难度的分数走势并不总像人类，同难度也可相差很大；专家难度与模型推理长度有不同来源，不把后者的拟合改进当外部真值。公开前的相似练习、模型未知训练集和评估 grader 偏差未被清除，不能以单项考试总分称通用能力或污染检验通过。Ch66 已把难度刻度来源、异质任务分层和指标效度当独立合同。

### [Panacea](https://arxiv.org/html/2412.10059v1)

v1 §III-B Eq. (5)–(6)/Fig. 7：对激活高位向量的常值 `r = zp_HO` 作 RLE 时，`r` 可能非零，不能像全零片直接丢弃。把共同贡献放入离线 bias，再在已载入权重上作代数补偿，保持同一量化 GEMM 的整数结果；不恢复量化前的实数。§III-C/D 的零点调整、位片规则、双 tile 会改变可跳比例和 buffer 费用；低高位向量稀疏时 Fig. 13 可慢过密集对照。§IV/Figs. 15–19 对多种 Transformer（含 WikiText-2 下 OPT-2.7B）采用 matched multiplier、192 KB SRAM 和 256-bit/cycle DRAM，28 nm 后布局、CACTI 与周期计数估算；并非制造芯片实测。混合精度及高位分布、兼容性、实际访存与尾延迟要重新验收，不采用倍率作服务选型。

### [Lost in the Middle, and In-Between](https://arxiv.org/html/2412.10079v1)

v1 §3–6/Figs. 2–4 与附录 A：HotpotQA、2WikiMultihopQA、MuSiQue 的标注证据和 distractor 合成每题 20 文档，抽取相邻和交错的序位组合，temperature 0/max 256 output tokens，用 best-subspan 命中判答。GPT-3.5-turbo-1106 和 MPT-7B-8K-Instruct 在原文中整体相邻较好；压缩能使位置差变浅也可损正确率。CoT 在部分 instruction-tuned 设置正向，在 Llama-2 长 LoRA 切片反退。没有完全正交、穷举或真实检索链路，未将走势归为 Attention 的唯一因果。Ch75 采用位置与间隔分别回归、压缩与原文按绝对正确率并验原文可回读性（不硬定排序），实际段落已写后复核。

### [ResGen](https://arxiv.org/html/2412.10208v1)

v1 §3/Fig. 1、§5.2/Tables 2–3、§7 与附录 B：以整位置 mask 生成 RVQ 累积向量，再按 codebook 恢复残差编码；跨位置采样轮数与每位置 RVQ 深度不再直接相乘，但搜索码本和中间采样仍计算。ImageNet 256×256 深度 4 的同 tokenizer 对照在 Table 2 报 FID 9.26/13.11，单样本计时低于 RQ-Transformer，但模型参数和生成路径不同；正文和表对 ResGen 参数量也有 574M/594M 不一致，不采用精确容量差或服务倍率。TTS 在同 MelVAE 受限对照可用深度 32、16 轮，未在说话人相似度全面领先。KV cache 是附带设想，不当作已经验证，完整音频/图像 decoder 及服务批并发不能从轮数推出。

### [Andes v2](https://arxiv.org/html/2404.16283v2)

[v1](https://arxiv.org/html/2404.16283v1) 已有预估用户消费曲线、按 token 优先和抢占上限；不是本窗贡献。v2 §4.3/Fig. 9 增加第二阶段的开销修正，避免原本有利的排程因一轮集中的抢占/恢复损失使所有请求此刻的消费 QoE 更差。§6.1–6.4/Figs. 11–17 用 AWS A100、BurstGPT 一小时到达与 Multi-Round ShareGPT 长度混搭的回放，以及不同强度/持续期的合成 burst，关闭开销修正时在默认争用中表现更差。不是直接用户会话或线上阅读度量，也没有把某个预设消费率当作恒定用户行为。当前 Ch56 已分别计消费速率、缓冲/抢占恢复和真实 SLO；本次不将受限 v2 结果写成默认策略。

### [GATEAU v2](https://arxiv.org/html/2410.15633v2)

[v1](https://arxiv.org/html/2410.15633v1) 已有长短同源底座的 PPL 比较和响应相关输入段注意力评分两个通路。v2 附录 I/Tables 7–12 加入 ChatGLM3-6B 8K/64K 另一模型对、与 PPL-only 等方法的离线成本比较、样本聚类控制，以及直接使用未扩展的短窗底座仍可得到有竞争力结果的反例。有限实验不证明长短对比分离了「远距必要性」和不同训练阶段，也不让 CAM 的额外 Attention 读取免费；长 SFT 样本评分发生离线，不是 serving 额外计算。新增证据约束使用条件，不复制为远距信息的普适代理。

### [DroidSpeak v2](https://arxiv.org/html/2411.02820v2)

[既有 v1 审阅](../../11/07/README.md)以边界传入整段 E 让部分层重算为核心，不在本窗重复评分。v2 §4.1–4.4/Figs. 9–13 比较相同重算层数的连续块与按单层重要性选的离散层：每次复用切回重算都会再取整上下文的源模型 E，增加跨卡字节并把不同状态的误差注入接收方。作者将模式限制在至多一次重算入口，离线按每个模型对标定。v2 §5.1–5.5/Figs. 14–17 额外把两台各 8×A100 80 GB/InfiniBand 的搬运计入 Prefill，以固定均匀到达和 HotpotQA 等任务观察 TTFT、TBT、E2E；运行配置目标近似质量是作者受测模型对上的结果，数据集、输入长度、源权重与 GQA 下的 E/KV 比率会改变代价。没有生产流量、没有任意 adapter 兼容性保证，仍可回退全重算。Ch45 仅采用跨入重算要同时计边界激活、注入误差和区段长度，实际段落已写后复核。

## 5. 缺口与下一步

### 本窗终态保留项

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [CosyVoice 2](https://arxiv.org/abs/2412.10117v1)：本窗 arXiv v1 日期已证，但 [2024-12-14 18:18:37+08:00 的作者仓固定 README](https://raw.githubusercontent.com/FunAudioLLM/CosyVoice/7c561b6a7f2d47696dcd7ed6739b54826f46268c/README.md) 已将同名纸稿指向 [作者 PDF](https://funaudiollm.github.io/pdf/CosyVoice_2.pdf)，实际读取现已返回非 PDF，不能把更早正文当成已逐版对照，也不能把之后的 arXiv 当成已确认首发。取得带发布状态的较早作者 PDF、当时存档或等效原始变更说明后，只重开此家族，确认多 mask CFM/流式评价是否已有及是否有实质修订。本次不把前视、流式质量或延时用于候选、Books 或任何无遗漏断言。
- [Z.ai Research](https://www.zhipuai.cn/zh/research) 与 [MiniMax Research](https://www.minimax.io/blog)：每日清单需要的 2024-12-16 历史索引目前不可重建。已查可见目录、原作者仓库与有界官方主题补检，仍不能以当前页缺条目断言当窗零命中。本次不作覆盖或正面证据；仅在取得相应源的原站 2024 年 12 月中段筛页、可核历史快照或带日期的具体官方技术稿后定点恢复对应机构，不重扫其它源。
- 用户暂停混元整源及指定 OpenReview 单项（含不可分材料）：未直接或绕道查找，不支持覆盖；仅在用户另行授权后定点恢复。

窗外线索（不阻塞本窗）：[OpenAI Day 8 直播](https://www.youtube.com/watch?v=OzgNJJ2ErEE) 17:50:41Z 和 [Google Veo 2/Imagen 3/Whisk](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-image-generation-update-december-2024/) 17:00Z 均归北京时间 2024-12-17，交 12-18 Daily 按机制重新筛选。

## 6. 复核

复核者：主协调（非本日报作者）；Ch75、Ch45 的写后复核另由未改书的日报作者完成。

结论：通过

逐项复核 16 家族的准入、原榜分段、精确版本、证据位置和 Books 决定。13 首稿在 New/Cross，3 修订在 Replacement；新版只处理新增证据。复验 RLDG 轨迹重标、长上下文 20 文档位置协议、DroidSpeak 单向边界与等层数对照、Andes 真实到达配合另一长度分布的回放；分别限制实验外推。核 Kimi k1 原发布字段，按机构切片、早稿、替换与领域不符抽核排除（FAIR、DeepSeek-VL2、CosyVoice 2、V2PE、MERaLiON、材料题库）。校正智谱／MiniMax 目录状态，移除不具足条件的运行数字；未扩大到全学科宽榜或用户暂停材料。两处实际 Books 改动的写后复核通过，§5 缺口仍未覆盖。V3、相对引用与空白检查通过。
