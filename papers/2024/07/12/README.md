# Daily Research — 2024-07-12

**规范：** V3
**窗口：** 2024-07-11 ～ 2024-07-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:01:02+08:00

## 1. 结论

本日三个最值得带走的判断：把 WAN 同步移出每个 step，换来的不是免费扩展，而是一个需按网络、local steps 与同预算收敛共同选择的训练点；长文档能力不能由下一词预测、引用正确或公开榜单单独代测；可控图像生成或 VLM 目标定位也不直接等于可执行动作，物理反馈仍由下层控制链验收。

原始 CS 公告三段合计 621 条（未跨类去重，含旧版替换，并非筛选总数）。本日有界题摘准入后保留 25 个家族：21 项首次论文或新技术报告、4 项重要修订，18 项标准审阅、7 项深入审阅。未复现实验或验证公开实现。3 项已有书稿覆盖、22 项仅报告，无书稿改动；来源限制与验收见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 北京 7 月 10～17 日近邻，核研究、训练、系统入口 | 已检查 | 没有本窗在该入口可核的范围内事件 |
| SRC-ANTHROPIC | [官方 newsroom](https://www.anthropic.com/news) 7 月 9/11/16 日；[Haiku Bedrock preview](https://claude.com/resources/articles/fine-tune-claude-3-haiku) 核实际增量 | 已检查 | 日期迁移展示差异不影响排除：preview 地域/使用说明，没有新训练机理或可比较的证据 |
| SRC-GOOGLE-AI | [Google Research 7 月](https://research.google/blog/2024/07/)及[DeepMind 当月新闻](https://deepmind.google/blog/page/9/)；作者原稿与五月 PaliGemma 发布去重 | 已检查 | 可核事件见 §3；不把现存月档当完整论文索引 |
| SRC-META-AI | [FAIR 6 月发布](https://ai.meta.com/blog/meta-fair-research-new-releases/)、[Llama 3 7 月 23 日正文](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)，官方域日期/主题定点 | 受阻 | 未恢复 7 月 11 日完整 FAIR 出版切片，不能据现存入口断言无遗漏 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 跨过窗口：北京 6 月 7 日与 8 月 8 日 | 已检查 | 未见当窗可核技术事件 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/) 七月边界与[组织](https://github.com/deepseek-ai)项目回指 | 受阻 | 七月更新可见 25 日，不能恢复本日完整旧技术目录 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog) 7 月 1/10/31 日与[组织](https://github.com/MoonshotAI)项目回指 | 受阻 | Changelog 无当窗独立技术稿；旧 Blog 非 API 历史未能完整恢复 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未打开入口，排除不可拆分的衍生材料 | 受阻 | 用户授权边界，不计覆盖或零命中；不得自动重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与 7 月 11 日[官站旧分享回顾](https://www.zhipuai.cn/en/news/110) | 受阻 | 回顾不计新机制，现存目录未恢复 7 月 11 日旧版完整目录 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)2024 接口页 0/20/40 至末页；Blog 日期边界与论文 ID 去重 | 受阻 | 论文目录已到末页；技术 Blog 7 月原始快照未恢复，见[停点与重开](../_sources/daily-20240712/DISCOVERY.md#日级第一方与按需入口) |
| SRC-BAIDU-ERNIE | [文心官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)七月附近及官方旧入口 | 受阻 | 历史 API 更新不替代完整研究/技术博客切片 |
| SRC-XIAOMI-MIMO | [官方首代 MiMo 项目](https://github.com/XiaomiMiMo/MiMo)晚于目标窗 | 不适用 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)研究 Blog 及[官方 8 月邻界](https://www.minimax.io/news/3-billion-interactions) | 受阻 | 未恢复七月完整技术目录 |
| SRC-ARXIV | [当日原始 CS new 公告](https://web.archive.org/web/20240711014748id_/https://arxiv.org/list/cs/new) New/Cross/Replacement，按主线限定题摘、精确版本、日期语义和家族去重；[查询与实际停点](../_sources/daily-20240712/DISCOVERY.md) | 已检查 | 仅约定主题，非全部 CS 或网页召回保证 |
| SRC-USENIX | [OSDI](https://www.usenix.org/conference/osdi24/technical-sessions)、[ATC](https://www.usenix.org/conference/atc24/technical-sessions)研究分场触发；核两场原告示及[可精确核日的具名正文](../_sources/daily-20240711/DISCOVERY.md#usenix-触发) | 已检查 | 相关具名发布页与 proceedings 原告示落在先前日期，不把 7 月 11 日议程当首次公开；其余日期精度见 §5 |
| 表外：[Prime Intellect](https://www.primeintellect.ai/blog/opendiloco) | 由 2407.07852 定点回到作者公告，同论文家族 | 已检查 | 不扫描其周频入口，不重复计数 |
| 表外：[Patronus AI](https://www.prnewswire.com/news-releases/patronus-ai-launches-lynx-state-of-the-art-open-source-hallucination-detection-model-302194659.html) | 定点查厂商公告：Lynx 权重与 HaluBench 公开；原件 7 月 11 日 09:00 ET，即当日北京时间 21:00 | 已检查 | 发布本身不建立评价可比性，独立论文不是同一公开事件 |

其余按需入口未见本日独立会议批次、新关键协议/版本事件或所选稿件触发；指定 OpenReview 暂停条目及替代发现途径不使用。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Nash CoT: Multi-Path Inference with Preference Equilibrium](https://arxiv.org/html/2407.07099v1) | 2024-07-11 | 按模板引导与常规路径一致性筛选，以更少路径换额外判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本地模型/任务下调用与质量取舍 |
| [Inference Performance Optimization for Large Language Models on CPUs](https://arxiv.org/html/2407.07304v1) | 2024-07-11 | 按阶段分开 attention 算法、KV 读量与跨机消息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 Xeon 平台的局部性能证据 |
| [Multilingual Blending](https://arxiv.org/abs/2407.07342v1) | 2024-07-11 | 同一安全门不能仅凭单语测试验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限历史模型的防守评估反例 |
| [Video In-context Learning](https://arxiv.org/html/2407.07356v1) | 2024-07-11 | 普通连续视频 NTP 与推理时视频示范可分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短片段、固定语义标签 |
| [Bucket Pre-training is All You Need](https://arxiv.org/html/2407.07495v1) | 2024-07-11 | 长短文档分桶将保留边界与吞吐分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [On Leakage of Code Generation Evaluation Datasets](https://arxiv.org/html/2407.07565v1) | 2024-07-11 | 把代码评估暴露从直接重合扩至合成相似和选模型，三者不同证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体测试人群及未公开训练料的证据限度 |
| [Teaching Transformers Causal Reasoning through Axiomatic Training](https://arxiv.org/html/2407.07612v1) | 2024-07-11 | 把展示规则和从无干预观测识别图分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已给图的合成关系任务 |
| [PaliGemma: A versatile 3B VLM for transfer](https://arxiv.org/html/2407.07726v1) | 2024-07-11 | 五月模型不重列；新技术报告将冻结、mask 与分辨率/序列长度显式拆对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该模型移植任务与训练 recipe |
| [Fine-Tuning Large Language Models with User-Level Differential Privacy](https://arxiv.org/html/2407.07737v1) | 2024-07-11 | 同计算预算比较示例采样裁剪与用户采样裁剪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：会计与经验阈值保持该配置范围 |
| [Mobility VLA](https://arxiv.org/html/2407.07775v1) | 2024-07-11 | 长上下文 VLM 选目标帧，地图与控制负责物理动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定预录游览与地图条件下的导航实例 |
| [Flooding Spread of Manipulated Knowledge in LLM-Based Multi-Agent Communities](https://arxiv.org/abs/2407.07791v1) | 2024-07-11 | 对话结束不等于派生记忆风险结束；2 + 2 + 2 = 6 | 深入完成 | 仅报告：模拟防守边界，不采攻击链或防御保证 |
| [Attribute or Abstain](https://arxiv.org/html/2407.07799v1) | 2024-07-11 | 正答与可归因证据的分数不能互代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LAB 的任务/打分器相关选择 |
| [ROSA: Random Subspace Adaptation for Efficient Fine-Tuning](https://arxiv.org/html/2407.07802v1) | 2024-07-11 | 每段低秩与合并后总更新的秩是不同约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型分解开销与任务收益绑在一起 |
| [Transformer Alignment in Large Language Models](https://arxiv.org/html/2407.07810v1) | 2024-07-11 | 实证连接残差 Jacobian 奇异向量对齐与层轨迹；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关性不写成因果设计原则 |
| [Uncovering Layer-Dependent Activation Sparsity Patterns in ReLU Transformers](https://arxiv.org/html/2407.07848v1) | 2024-07-11 | per-token 稀疏不代表合批可跳过的维度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小 ReLU 模型，未验证推理 kernel 跳过 |
| [Harnessing Integrated CPU-GPU System Memory for HPC](https://arxiv.org/html/2407.07850v1) | 2024-07-11 | 统一地址不消除页归属和 first-touch/migration 的差别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：GH200 访问足迹微观证据，不外推 LLM 服务 |
| [OpenDiLoCo](https://arxiv.org/html/2407.07852v1) | 2024-07-11 | 真实 WAN 分离本地更新、外层通信和收敛代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Controlling Space and Time with Diffusion Models](https://arxiv.org/html/2407.07860v1) | 2024-07-11 | 缺 pose/时间标签仍混训，分别验证视角尺度和时序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可控观测生成，不当作物理世界状态 |
| [Generative Image as Action Models](https://arxiv.org/html/2407.07875v1) | 2024-07-11 | 把未来关节目标投到图像作为生成器–控制器接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相机标定、可见性与模仿条件绑定 |
| [Towards Robust Alignment of Language Models](https://arxiv.org/html/2407.07880v1) | 2024-07-11 | 区分参考策略问题与成对标签噪声，后者改变样本权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工翻转的偏好协议，不给任意噪声保证 |
| [Training on the Test Task Confounds Evaluation and Emergence](https://arxiv.org/html/2407.07890v1) | 2024-07-11 | 同任务暴露能改变代际比较和涌现曲线；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Just CHOP](https://arxiv.org/html/2305.14864v3) | 2024-07-11 | v3 重要修订：层/宽裁剪与恢复预算的对照；不重复评分 | 深入完成 | 仅报告：该压缩与续训预算的实测边界 |
| [Agent Lumos](https://arxiv.org/html/2311.05657v3) | 2024-07-11 | v3 重要修订：加入普通指令后测通用指令保留；不重复评分 | 深入完成 | 仅报告：一个组合配方，非单因果或迁移保证 |
| [Same Task, More Tokens](https://arxiv.org/html/2402.14848v2) | 2024-07-11 | v2 重要修订：新下一词读数与长文推理读数反向；不重复评分 | 深入完成 | 仅报告：确定性有限的 FlenQA 评价边界 |
| [MMLongBench-Doc](https://arxiv.org/html/2407.01523v2) | 2024-07-11 | v2 重要修订：版本更换题、页和证据分布，榜单不宜横跨版本；不重复评分 | 深入完成 | 仅报告：修订评价分母、非新架构机制 |

## 4. 证据与知识整合

版本均由本窗原公告定位。下列性能为作者在相应模型/负载测得；非系统吞吐的条目不以 batch、concurrency 和 SLO 评价。涉及性能但未披露的请求级并发、排队/SLO、精度等字段不补造（Not Disclosed）；没有本地 artifact/runtime 复现。

### [Nash CoT: Multi-Path Inference with Preference Equilibrium](https://arxiv.org/html/2407.07099v1)

§4 的偏好一致性筛选用模板引导和常规推断的答案作选择，不等于用另一套理论自动证明答案。§5 Figs.3–4 及 Tbls.1–3：GLM4-chat 9B 在同型 A100 上测不同路径类型的总时长，作者 10 路配置比 self-consistency 20 路接近减半；局部 60 题抽样/重复及 Mistral-Instruct 7B 的推理、常识得分不可串成统一降本主张，常识效果并不总好，§6 模板消融表明质量依赖任务先验。路径构成和输出长度不同，不证明同 token 数、同质量下在线服务成本普降。

### [Inference Performance Optimization for Large Language Models on CPUs](https://arxiv.org/html/2407.07304v1)

§2.1–2.3/Figs.1–6 把三项成本分开：SlimAttention 以更大的临时 score 区换少修正；INT8 KV 按 token×head 存 scale，在 AVX512 执行前临时还原为 FP32；oneCCL 路径移动 token ID/局部候选并直接写通信缓冲。§3 Tbl.2 的 249.7→87.7 ms 是 Xeon 8563C、Llama2-70B、输入/输出 1024/128 tokens、batch=1、2→8 sockets 的 next-token 时延，不能归单个优化。Tbl.3 是单 socket 首 token 的单 attention 层，不是 TTFT；Tbl.4 的单 socket Llama2-7B 结果使用输入/输出 148/198 tokens、batch 256/512，测的是不含首 token 的吞吐且没有未优化对照。精度对照和服务 SLO 未建立，因此不改 CPU/GPU 的普遍选型。

### [Multilingual Blending](https://arxiv.org/abs/2407.07342v1)

精确 v1 的摘要、实验比较与限制仅用于防守判断：同一批有限的 120 个测试问题上，不同语言分布的失败率并不能由单语基线预测；结果依赖当时 GPT-3.5/GPT-4o、有限语料和评分协议。对防守方，跨语输入与输出应纳入各自回归切片，不能用一个英语通过率给全部用户授权；没有证明当代模型仍相同，也没有验证新的防御。此处不记录攻击配置、模板或操作过程。

### [Video In-context Learning](https://arxiv.org/html/2407.07356v1)

§3.2/4.1/Fig.2：用冻结视觉 tokenizer 将连续帧变成离散 token，训练常规下一 token；使用时另给前后动作示范与查询前缀。SSv2 §5.1 Tbl.1 对比同类、无示范、随机示范；同类示范提升分类器的语义读数，不等同清晰度。Tbl.2/3 对照相反动作示范与 DeLVM，人工评估与分类器只看特定片段与固定动作类；显式 ICL 微调没有普遍增益。材料不证明长视频或闭环因果能力，故仅作局部生成条件的实验。

### [Bucket Pre-training is All You Need](https://arxiv.org/html/2407.07495v1)

§3 Alg.1 让较长完整文档优先进入适配桶，填剩余位置才切短文档或 padding。§4 Tbl.1：100GB RefineWeb 样本，相对 Fixed-8192 截断比 8.26%→0.18%，padding 则 0.08%→0.28%；不是三项都最小。16×8 A800、Llama2-13B 架构从零预训练，约 6M tokens/global batch；Tbl.2 中 2k 桶、batch 24 比 8k 桶、batch 6 的报表速度高 24.6%，16k 桶则退步，不是全程同质吞吐/质量加速。§6 明确没有下游结果。[TRAIN-DATA](../../../../books/part-04-training-system/27-data.md)“Tokenizer、切分与 Packing 的边界”已有按文档边界、mask 和有效 token 验收的论点，本项是局部实现对照，不单列新书稿机制。

### [On Leakage of Code Generation Evaluation Datasets](https://arxiv.org/html/2407.07565v1)

§3.1/Fig.2 给公开库中的近邻/重复证据，不证明任一模型训练真正消费了它；§3.2/Fig.3 用 embedding 找合成训练题的相似性，并报告一条内部模型训练对照：HumanEval pass@1 局部增长，MBPP 虽见类似题却没有可比大增幅。§3.3/Fig.1、附录 Tbl.4 的 161 道 LBPP 上，跨模型整体相关仍在、同家族/窄区间排名可以分离；题由人编且先排除内部模型可解项，难度和选择机制与公开集不同，所以不证明 checkpoint 选点造成全部差异或 LBPP 已认证无污染。工程上把训练料、合成近邻与开发阶段选点分账审计。

### [Teaching Transformers Causal Reasoning through Axiomatic Training](https://arxiv.org/html/2407.07612v1)

以给定结构的线性链和有噪示范训练 67M Transformer，并在换节点顺序、加长链、加入分支及扰动图结构上核验；核心是把 transitivity 关系的示范转至未见结构，而不是从真实世界只观察数据自动求得因果图。正文评估按各图型和有无观察数据分报，并与大模型提示对照；后者输入协议/学习预算不同，不能推出小模型普遍强过 GPT-4。合成图分布和目标关系限制其证据适用性。

### [PaliGemma: A versatile 3B VLM for transfer](https://arxiv.org/html/2407.07726v1)

[五月官方发布](https://developers.googleblog.com/en/gemma-family-and-toolkit-expansion-io-2024/)已有开放 3B VLM 与适配意图；本窗 §3/5 新增可复核的实验依据。SigLIP→投影→Gemma，图像与文本前缀块可互读、后缀因果生成（Fig.2）；§5.2/5.4 分开比较 mask/目标与冻结视觉 encoder，在受测迁移集下影响不同。§3.2.3 与 §5.7 比较 224/448/896 分辨率、相应 image-token 数以及继续训练/窗口，读取小字和定位任务更依赖高分辨率，不把变化全归像素或全归 token 数。额外高分辨率算力和任务重加权同样计入，不能将某档 checkpoint 表分当一般 VLM 配方，故仅报告。

### [Fine-Tuning Large Language Models with User-Level Differential Privacy](https://arxiv.org/html/2407.07737v1)

§2 区分 ELS 的逐例采样/裁剪和 ULS 的用户采样/聚合后裁剪，用 Gaussian mixture accountant 为 ELS 收紧用户级界。§3–4 给 Lipschitz/合成均值例，§5–6 Figs.4–8 则在 350M Transformer、Stack Overflow 与 CC-News、TPU v3、配平预计梯度预算下调 group/cohort。更严格隐私预算或更高计算量时 ULS 的受测 loss 较有利；用户内样本相似且裁剪优势不足时 ELS 仍可能有利。分析和实验抽样实现（含 shuffle）口径不可混用，何者普遍更好无定理；不从验证 loss 或用户 ID 把保障外推为任意部署合规。

### [Mobility VLA](https://arxiv.org/html/2407.07775v1)

§3–4/Fig.1：预录遍历生成拓扑图；长上下文 Gemini 1.5 Pro 从指令、帧与叙述中挑目标；当前视觉定位、图路径与 waypoint 控制由下层负责。§5 Tbls.2–5 分报真实办公室/高层选择、帧率与仿真全流程：现场正式面积 836 m²，预录覆盖是任务假设；低帧率会漏目标，仿真直接让 VLM 每步输出 waypoint 付重传上下文成本且效果退化。不能将仿真每步时延、真实端到端成功率和未扫描环境迁移混用；控制不当安全证明。

### [Flooding Spread of Manipulated Knowledge in LLM-Based Multi-Agent Communities](https://arxiv.org/abs/2407.07791v1)

精确 v1 §IV-E 的防守读法：模拟 Agent 结束对话后，历史写入 RAG，隔离观察后续回答仍有不实信息残留；这与当前一轮被误导是两个生命周期。实验是作者指定的对话、检索索引与任务分布，不足以给公开部署攻击率或已验证缓解。工程结论限于将历史标记为来源不明、与外部可信证据分开，事实升级和删除有独立规则与回归；不保留攻击步骤或配置。

### [Attribute or Abstain](https://arxiv.org/html/2407.07799v1)

§3–4/Tbls.2–4：LAB 六项长文任务、四类模型对比联合 citation、post-hoc 与 retrieve-then-read，联合策略多任务占优但 GovReport/Longchat 有例外，且 T3 系单次。§4.3 对证据质量排序与随机排序的 quality–coverage AUC 显示，简单应答通常可从归因分数获信号，复杂应答并无可靠替代；使用模型打分器、长文件检索改造与部分非人工证据影响结论。Figure 3 在此设置没有发现一般归因“中间丢失”不能反证整个长上下文限制。

### [ROSA: Random Subspace Adaptation for Efficient Fine-Tuning](https://arxiv.org/html/2407.07802v1)

§3.1–3.2 用当前权重 SVD 拆固定部分和低秩可更新部分，合并后再抽取低秩子空间；单段 trainable rank 不限制跨阶段累计差值的秩。§4 Tbls.1–5/Figs.3–5：RoBERTa-base 125M、CoLA 等 GLUE 与 GPT-2 的 E2E NLG，实验中有优势和反例；单 A100、32×512 的分解开销对照不是多卡/大模型预算。能 merge 成普通权重不是多 adapter 零额外存储或相同 wall-clock，§4.6 的 SVD 额外开销和大规模适用性仍需实测，故不改书稿。

### [Transformer Alignment in Large Language Models](https://arxiv.org/html/2407.07810v1)

§3–5 将特定 token 位置附近的残差映射局部线性化，以 Jacobian 奇异向量、轨迹及层范数比较 38 个公开 base/fine-tuned 模型，并有随机初始化对照。训练后更强对齐与基准更好相关，prompt、模型族或规模共同变化；线性化是沿输入轨迹的局部描述，不是用一个全局线性模型替换 Transformer 的保证，也没有受控消融证明把对齐度调大就得到能力收益。

### [Uncovering Layer-Dependent Activation Sparsity Patterns in ReLU Transformers](https://arxiv.org/html/2407.07848v1)

§2–3 Tbl.1 区分每个 token 平均活跃比例、sequence 内并集、8192-token batch 内并集；6 层 C4 NTP ReLU 模型里层级名次能翻转（末层 token 稀疏却在批中用更多不同维度），Fig.1 又显示训练阶段变化。§4/5 与阈值、LR 和深度变体约束所谓 dead neurons 的判断。只在小 ReLU 模型观察 hard zero，不能由比例推出现代 SwiGLU 等一定可跳过，更不能当 kernel 性能数据。

### [Harnessing Integrated CPU-GPU System Memory for HPC](https://arxiv.org/html/2407.07850v1)

§2/3/5–7：Grace Hopper 480GB LPDDR5X + 96GB HBM3、CUDA 12.4/RHEL 9.3 的 CPU–GPU 同一系统页表与 NVLink-C2C 并未把两层带宽变成一样。Fig.7 六个 HPC 应用中小页常有更短计算时间，§6/Fig.10 的 SRAD 则分辨系统内存 GPU 首触开销、过渡远程读取、热点迁移和 CUDA managed 的按需迁移，不能由 API 类型预测每步延迟。SLI/SLO、真实 LLM KV/权重访问型未测，故作为内存系统可迁移的诊断例，不声称 LLM offload 更快或详细整合。

### [OpenDiLoCo](https://arxiv.org/html/2407.07852v1)

§2 将节点内部 FSDP/NCCL 与 Hivemind DHT/外层 pseudo-gradient 聚合分层。§3 Tbls.1–2、Figs.5–8：150M/8 replicas 的 500 本地步结果接近强对照但早期更慢；1.1B/四副本强对照 perplexity 10.52，125/500 本地步为 10.76/11.14。另有四个 8×H100 worker 实际分布两洲三国，127–935 Mbit/s，500 本地步约 67.5 分钟、FP16 外层归约平均约 300 秒；原文 6.9% 是该运行的归约占比，不包含快 worker 等候在内的所有摊销，不能代掉同步尾部、失败复盘或同质量到达时间。FP16/FP32 的单因素对照限于 Fig.6 的小模型配置。§2 的动态进出与容错为实现能力陈述，非 v1 的定量故障演练。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)“低频同步方案的收益应先拆开”已要求同 token 下分开收敛/运行费，Streaming DiLoCo/PCCL 段再分清在途状态与换成员；本日不新增未经验证的故障边界。

### [Controlling Space and Time with Diffusion Models](https://arxiv.org/html/2407.07860v1)

§3/Fig.2 用相对 pose、时间嵌入与缺标数据混训；3D、4D 和无 pose 视频分别补约束，64² 生成再到 256²。§5/Tbls.1–3 以 8 帧 4DiM-R 的 cRE10K 条件对照已校准 versus 未校准、减无 pose 视频 versus 完整 mixture；LLFF 是未见域，尺度恢复用单目深度估算也会筛数据，不能当真值。T4 的 32 帧输入条件数与运动一致性的提升亦不等给定动力学/真实相机标定或持续同一世界的保证。

### [Generative Image as Action Models](https://arxiv.org/html/2407.07875v1)

§2/Figs.1–2 以未来关节的投影标记作 SD-Turbo/ControlNet 的视觉目标，Action Chunking 控制器再译为关节序列；摄像标定、能在视角内投影动作以及 BC 示范可得是前提。§3 Tbl.1 是 25 项 RLBench、每任务 50 个 demo /50 评估回合并对末三 checkpoint 平均；对 ACT 的局部增益不抵消仍落后的 3D Diffuser Actor 均值，Fig.3 则只取三任务消融。Tbl.2 是 9 个真实机器人任务、每项仅 5 回合，遇场景与视角扰动仍有失败。不可用该协议声称 open-world 可靠、摄像头无需标定或替代安全控制。

### [Towards Robust Alignment of Language Models](https://arxiv.org/html/2407.07880v1)

§3 的参考模型噪声影响 `beta` 所约束策略距离；§4 单独用偏好 pair 分布上的鲁棒目标以 log-sum-exp/温度改变样本贡献，不是预定义群组的 worst-group guarantee。§5 Tbl.1/Figs.4–5 在 2.8B 模型、Anthropic HH、人工翻转偏好并配 GPT-4 判胜（另有 MT-Bench），分开报告偏好准确率、判胜与训练趋势；§3 的 IMDb/GPT-2-large 与外部 sentiment scorer 不能混入该 HH 结果。随机翻转和自然标注者分歧不同，温度和采样也需预算，不泛化为任意偏好安全保证。

### [Training on the Test Task Confounds Evaluation and Emergence](https://arxiv.org/html/2407.07890v1)

§2 给受控补学一个额外条件：各 base model 用同任务训练切分做可重复适配，再评留出题；不是拿测试答案继续训练，也不声称训练语料真值可知。53 个基座 70M～70B，§3 Figs.3–5 的旧模型经适配或改多选/完形格式可重现相当部分榜单差异；§4–5 Figs.6–9 显示部分代际和折点变化，也比较 Brier score 的反侧。附录 B 的因果图是模型化假设，不能用事后 SFT 完全复原历史预训练或排除其他机制；不宣称所有涌现消失。现有 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失)“模型比较先固定候选池、适配程序，再看逐题得失”已明确统一任务适配与 off-the-shelf 是不同被测对象；“污染校正需要主动干预”另外区分同基准未见题和独立任务。这两处承载本项拟采用的可比性边界，无需新书稿。

### [Just CHOP](https://arxiv.org/html/2305.14864v3)

本次仅采 v3 相对 [v2](https://arxiv.org/html/2305.14864v2) 的 §5.2–5.4/Figs.2–4 新对照：保留裁剪初始化，在续训时按 token 或 compute 预算比较从头预训练、LayerCHOP/DimCHOP 和蒸馏分支，不能只在名义稀疏率对齐时按最终 score 下结论。较小 300M/1.1B 的恢复/从头训练权衡随预算变；大型 teacher 蒸馏额外付推理监督。Tbl.3 的部分时延来自另一工作，在不同 kernel/设置下不能写成同环境的普遍层裁剪加速证书。只归本窗实质修订。

### [Agent Lumos](https://arxiv.org/html/2311.05657v3)

与 [v2](https://arxiv.org/html/2311.05657v2) 相比，新 §4.5 增通用指令评估：Lumos 注释和 Alpaca 混合，并给 Alpaca 另一指令样式，对比只用 Alpaca 的 Llama-2-7B；Super-NaturalInstruction ROUGE-L 39.3 vs 39.8。支持在这一配置下未见大幅通用分数退让，仍未匹配总训练量、提示与任务权重，且此一对照没有同步保证 Agent 能力不退。该修订不把原 Agent 训练机制当新，不将一条接近的数值变成等效或最坏场景保留证明。

### [Same Task, More Tokens](https://arxiv.org/html/2402.14848v2)

[v1](https://arxiv.org/html/2402.14848v1) 已有保持求解任务、增加文本的长度干预，本窗仅采新 §5/Fig.6：在 FlenQA 的文本去问句后测 next-word exact match，和同样本原推理任务对照；长度变化上报负相关（每点 300 样本，Gemini-Pro 因不返回有效答案未计）。在闭源模型并没有测词表 perplexity，所以不把相关性扩大至任意模型/文档或所有 LM scoring。任务难度、两种命令和文本影响不同，原有长上下文能力也不能由该读数否定。

### [MMLongBench-Doc](https://arxiv.org/html/2407.01523v2)

[v1](https://arxiv.org/html/2407.01523v1) 题/文档为 1,062/130；v2 §§2–3、Tbls.2–3 变 1,091/135，其中 485 单页、360 跨页、246 不可答，榜单同时更新（GPT-4o 42.7→44.9 F1、GPT-4V 31.4→30.5 是版本数据，并非同测试模型变动）。v2 薄弱视觉/OCR 对照只对 144-DPI 页面输入、OCR 路径、模型可接收页数与评分器有效，不能论证 OCR 总优；Fig.7 给选好真值页的 oracle，不能视为实际可达的检索收益。精确题池、输入协议和判分配置才是后续复测的最小身份。

## 5. 缺口与下一步

- 本窗终态保留项：Meta FAIR、DeepSeek、Kimi、智谱、Seed Blog、百度和 MiniMax 的旧技术目录未恢复完整；混元和指定 OpenReview 材料按授权暂停。官方近邻、入口/分页终点及命中处置见 §2 和[发现记录](../_sources/daily-20240712/DISCOVERY.md#日级第一方与按需入口)。这些保留项不用于正面证据、Books 或无遗漏判断。可用本窗原始目录快照、带原始日期的发布原件或作者正文定点重开；暂停项只按用户恢复授权重开。
- USENIX 外部保留仅限无法取得单篇公开字段的余项：官网全体开放说明为圣克拉拉当地 7 月 10 日，不能只据这条日期级字段逐篇换算成北京日。已单篇核实的六个系统论文家族及此前已公开同核心正文的家族不在此限制内；已知的现场演讲不是新事件。如取得尚无确切归属的具名稿官方公开字段或原始公开快照，只定点重开受影响项。此限制不授任何正面候选或 Books 权限。

## 6. 复核

复核者：主审（独立于 `jul12` 作者）

结论：通过

逐项复核 25 个家族的公告位置、具体准入理由、版本及证据边界。原榜中的 21 个 `New`、4 个 `Replacement` 与正文一致；未把 621 条原始目录当审阅分母。对发现记录的旧发布、设计反证、纠错/安全与修订信号按受影响证据定点核验，并按来源与主题抽检余项：Seed 索引、早发 LLaVA、Text-to-SQL、法律 RAG、ViT 遗忘、域特定 Agent 与模型版本公告。不声称重复审阅全榜，亦未把官网历史留白当零。终审核清 CPU 测量表的 148/198 是输入/输出 token 长度，非吞吐数值；保留 OpenDiLoCo 在真实 WAN 使用 FP16、只有较小模型配置做精度对照的区别。Ch27、Ch36、Ch66 已承载对应设计判断，无本日书稿写入。

V3 校验、相对引用及 scoped diff 空白检查通过；未暂存、提交或推送。
