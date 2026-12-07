# Daily Research — 2025-03-13

**规范：** V3

**窗口：** 2025-03-12 ～ 2025-03-12

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T15:56:15+08:00

## 1. 结论

已核北京 03-12 官方 CS 原榜（570 New、52 Cross、400 Replacement），用 cs.LG 定点校验交叉身份。25 项证据与 Books 判断通过整日独立复核：4 项整合至 Ch4、Ch24、Ch28、Ch36 并通过写后复核，4 项已有覆盖，17 项仅报告。Gemini Embedding 只记训练正文，Seedream 2.0 只记旧项目页之后新披露的条件奖励；Gemma 3 和 Gemini Robotics 均核早期官方 PDF。终验补回了 MoE-X 的具体路由代理，没有把小规模对照写成通用解释结论。仍无法恢复的目录单列，不作覆盖证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 实取 [03-16 Research Index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)与 [04-13 Research Index](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)，03-10 至 03-20 之间无 Research 卡；独立复核另解析[官方 News RSS](https://openai.com/news/rss.xml) 1,434 项的时区字段，本窗零卡 | 已检查 | 限这几份官方可读清单，不涵盖官网外、未归档或已删发布 |
| SRC-ANTHROPIC | [04-04 News 档](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/news)夹窗；独立再核 03-11/03-14 Research、03-12 News、03-15 Engineering [实际切片](../_sources/daily-20250313/INDEPENDENT.md#两个日源的附加边界复核)，未见本窗条目 | 已检查 | Research 新项为 03-13 16:00Z，即北京时间 03-14；可读切片不支持全站或已撤回内容判断 |
| SRC-GOOGLE-AI | [DeepMind 出版物](https://deepmind.google/research/publications/page/3/)、[Google Research 03 月博客](https://research.google/blog/2025/03/)与具名发布：Gemini Embedding、Gemma 3、Gemini Robotics、ShieldGemma 2；另独立复核 Google Research 出版目录的两个历史首屏 | 已检查 | 后档三个相关条目已有较早正文，不重计；Gemini Robotics 只用旧官宣直链原档，ShieldGemma 2 有命中但不入池。不覆盖未加载的分页，见[来源回执](../_sources/daily-20250313/INDEPENDENT.md#终验前补核的本窗来源和具名漏项) |
| SRC-META-AI | [FAIR Publications p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)实见 02-28、03-13 相邻卡；独立实取 [03-11 Blog](https://web.archive.org/web/20250311090315id_/https://ai.meta.com/blog/)与 [03-14 Blog](https://web.archive.org/web/20250314032353id_/https://ai.meta.com/blog/)，后档命中官方标 03-12 的 [Smartly](https://ai.meta.com/blog/smartly-improving-customer-service-llama/) | 已检查 | 私有 Kubernetes 中用现有 Llama 3 和 few-shot 提示处理工单、起草回复；无条件匹配的质量/性能对照或新机制，不入候选。原文未披露时区；限实际可读两条发布流，不作全站无遗漏判断 |
| SRC-QWEN | [官方 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)实际 dated 卡，03-06 QwQ-32B 与 03-24 Qwen2.5-VL-32B 相邻 | 已检查 | 限该发布流和可见具名线索，未见窗内条目 |
| SRC-DEEPSEEK | [API 版本更新](https://api-docs.deepseek.com/updates/) 01-20 R1 至 03-24 V3；[官方 Open Infra](https://github.com/deepseek-ai/open-infra-index/tree/main/202502OpenSourceWeek)核具名系统发布 | 已检查 | 无窗内版本发布或 Open Source Week 章节；未将例行 repo 活动作为候选 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)实际 dated 卡为 03-03 Muon、04-07 API 价格；其间无平台条目 | 已检查 | 限平台更新及可见具名技术入口，不作全渠道保证 |
| SRC-TENCENT-HUNYUAN | 继承用户停查；未访问、无重试 | 受阻 | 仅用户恢复授权后重开，不作零命中 |
| SRC-ZAI | [Research 可读历史页](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[官方里程碑](https://www.zhipuai.cn/en/about) | 受阻 | 首屏不能覆盖 2025-03；AutoGLM Rumination 企业里程碑只有月，未得足供本窗的训练/系统正文 |
| SRC-BYTEDANCE-SEED | [Research 历史目录](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)、[03-11 项目页](https://seed.bytedance.com/en/seedream2_0)、[03-12 报告博文](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)、[论文目录](https://seed.bytedance.com/en/public_papers)及 v1 原榜；独立按北京时间复算论文两页与博客一页的 19/15/17 项 | 已检查 | 本窗只命中已列的技术报告博文；目录 03-10、项目页 03-11，不重计。仅正文的新奖励差额，不作全站快照 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客 06-30 档](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)只见后续开源卡；实际核[百度署名的 03-16 发布](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html) | 受阻 | 4.5/X1 的模型发布不是本窗；技术博客本窗独立历史目录未恢复 |
| SRC-XIAOMI-MIMO | [MiMo 主站](https://mimo.xiaomi.com/)与 [XiaomiMiMo 官方具名模型登记](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) | 已检查 | 首项具名 MiMo-7B-RL 对象 04-29Z 登记，非本窗；不以对象创建推发布时间或全站无遗漏 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)、[MiniMax-01 首发声明](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL)及 [M1 官方发布](https://www.minimax.io/news/minimaxm1) | 受阻 | 01-15 与 06-16 两具名项目均不在窗；历史 Research 请求未返回可判的 03 月列表 |
| SRC-ARXIV | [03-12 CS 原榜](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new)、[cs.LG 原榜](https://web.archive.org/web/20250312195854id_/https://arxiv.org/list/cs.LG/new)；[主题/交叉筛查](../_sources/daily-20250313/DISCOVERY.md)与[具名修订](../_sources/daily-20250313/REVISIONS.md) | 已检查 | 同理由窄复查两项和三项排除已回执，五个具名修订排除已独立核；终验定点补 New #15，未逐销宽榜 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hierarchical Balance Packing](https://arxiv.org/html/2503.07680v1) | 2025-03-12 | 按包装长度档联合选择可行的 SP/梯度检查点与训练时切换；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 长上下文负载均衡](../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)，单段已落盘，独立 POST 通过 |
| [Training Domain Draft Models for Speculative Decoding](https://arxiv.org/html/2503.07807v1) | 2025-03-12 | 改目标域后用同目标的离线/在线、白盒/黑盒及数据入口对照选择 draft 蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch48 已有 target/域漂移、离线与上线 gate，限所测数据入口和 token 接受率 |
| [PLADIS](https://arxiv.org/html/2503.07677v1) | 2025-03-12 | 在同次去噪内从 dense 与 entmax cross-attention 的差构造引导；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 引导分支，不以受限差分方法替一般 CFG 或内核提速 |
| [TokenSim](https://arxiv.org/html/2503.08415v1) | 2025-03-12 | 服务离散模拟的算子/性能模型须结合真实引擎校验，硬件反事实另列；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56：模拟校准与线上 SLO](../../../../books/part-05-inference-system/56-inference-scheduling.md#从逐配置压测到校准后的配置搜索)；保本稿实机误差范围 |
| [Gemini Embedding 技术报告](https://arxiv.org/html/2503.07891v1) | 2025-03-12 | 切换负样本人口和训练批结构的阶段化对比训练，报告给出直接消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch12 已有宽度写进训练与逐宽度验收；Ch76 已有负例分母、假负例和分阶段训练；本稿不提供逐宽度质量点 |
| [Seedream 2.0 技术报告](https://arxiv.org/html/2503.07703v1) | 2025-03-12 | 只保训练奖励的条件启用与交替修订，区别既有双语文字/分辨率项目公开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 已要求按奖励定义与人群分账，这套训练未隔离 always-on 与条件奖励，不增通用部署取舍 |
| [Magnet](https://arxiv.org/html/2503.07826v1) | 2025-03-12 | 工具依赖路径与多轮问句相互翻译，再造正负轨迹作蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78 已覆盖训练轨迹与真实执行/权限的分责；图操作仅保该合成实验 |
| [OminiControl2](https://arxiv.org/html/2503.08280v1) | 2025-03-12 | 训练时切断条件对噪声 token 的读依赖，建立跨去噪步复用条件 K/V 的前提；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache、rollback 与 exactness](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness)已承载静态条件和训练适配的质量权衡，不改书 |
| [Mind the Memory Gap](https://arxiv.org/html/2503.08311v1) | 2025-03-12 | 用 GPU trace 分开大批次的 attention 带宽饱和与 GEMM，更小 batch 让出容量才有同卡副本选项；2 + 2 + 2 = 6 | 标准完成 | 仅报告：唯一对照 owner Ch56；同卡 OPT/旧执行栈局部证据不足以变更通用 batch 策略 |
| [Cut Your Losses in Large-Vocabulary Language Models v2](https://arxiv.org/html/2411.09009v2) | 2025-03-12 | 重要修订 / 不重复评分：v2 新增预训练失效与分类器梯度全算、补偿累加的对照 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 token loss](../../../../books/part-04-training-system/28-pretraining.md#一个-token-loss-小例子)，单段已落盘，独立 POST 通过 |
| [Gemma 3 Technical Report](https://web.archive.org/web/20250315211541id_/https://storage.googleapis.com/deepmind-media/gemma/Gemma3Report.pdf) | 2025-03-12 | 增加局部层比例、仅为全局层保长历史；有纯文本消融与分开的权重／KV 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 已有 local/global 放置与表达差异；不能把纯文本消融外推到 27B 多模态生产 |
| [Chain-of-Thought Reasoning In The Wild Is Not Always Faithful](https://arxiv.org/html/2503.08679v1) | 2025-03-12 | 用语义义务对换的问对检验貌似可读的自然解释，保歧义和判分反证；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch66 构念、解释与内部一致性已分；保本稿自然问对与歧义，不能作为通用审查器 |
| [Safety Guardrails for LLM-Enabled Robots](https://arxiv.org/html/2503.07885v1) | 2025-03-12 | 独立把语义规则落到当前观察，再由合成层约束可执行计划；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch26 已分高层结构化请求与低层控制、人工接管；保防护人口及观察失效条件，不形成普遍安全证明 |
| [Toward Stable World Models](https://arxiv.org/html/2503.08122v1) | 2025-03-12 | 用已知逆动作形成回环，区分返回观察与逐帧质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25：Invariant verifier](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#没有未来真值时invariant-可以提供受限-verifier) 已明示可逆/可观测条件 |
| [RefactorBench](https://arxiv.org/html/2503.07832v1) | 2025-03-12 | 分层提供文件提示、结构化子任务测试与状态显示，分开诊断缺意图和忘状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch77 中执行状态与计划已分责，增量只是受控代码重构的相对结果 |
| [FastCache](https://arxiv.org/html/2503.08461v1) | 2025-03-12 | 按活跃 KV 占用动态组合 prefill/compress/decode 的批处理，对照静态设定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch56 已有阶段调度与显存记账，组合未拆归因，不移到 Ch45 作无损压缩证据 |
| [Position-Aware Depth Decay Decoding](https://arxiv.org/html/2503.08524v1) | 2025-03-12 | 随生成位置缩小执行层集合，避免后续突然需要已欠缺的历史层状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45：改变执行深度也必须补齐未来可读状态](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#改变执行深度也必须补齐未来可读状态)；只保本稿实际墙钟点 |
| [Gemini Robotics: Bringing AI into the Physical World](https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf?generation=1741789625937910) | 2025-03-12 | 云端 VLA 与本地解码把动作刷新延迟、chunk 内控制频率分开；ER/示例是另一路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已写云端／端侧与低层控制时钟分责；保早期实测点，不把 chunk 频率当新观察周期 |
| [A Theory of Learning with Autoregressive Chain of Thought](https://arxiv.org/html/2503.07932v1) | 2025-03-12 | 把独立 prompt 数、每份链的标签量与训练可解性分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4 多步学习](../../../../books/part-01-worldview/04-why-models-learn.md#从基础机制继续追问学习边界)，单段已落盘，独立 POST 通过 |
| [Computational bottlenecks for denoising diffusions](https://arxiv.org/html/2503.08028v1) | 2025-03-12 | 已知低维生成过程可以易采样，原坐标去噪仍可遇条件估计的计算障碍；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 生成质量与复制审计](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#精确拟合有限样本也没有结束生成质量与复制审计)，单段已落盘，独立 POST 通过 |
| [MoEShard](https://arxiv.org/html/2503.08467v1) | 2025-03-12 | 对每个专家做组内张量分片，以输入复制与输出归约换热点专家算量分散；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21/56 已拆容量、实际传输与热点；该 encoder 定点不能变成通用 TP 策略 |
| [MemReasoner](https://arxiv.org/html/2503.07903v1) | 2025-03-12 | 可选的证据索引监督与多跳检索状态，改变长干扰下的组合读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 已分有效读取和组合推理；局部标签率不是线上记忆或 provenance 规则 |
| [SplitQuantV2](https://arxiv.org/html/2503.07657v1) | 2025-03-12 | 在继承三路权重拆分的前提下取消 activation split，核无校准数据的 LLM 量化路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分量化粒度、校准与运行成本；两分钟仅 CPU 制备，不是端侧推理 |
| [D3PO: Preference-Based Alignment of Discrete Diffusion Models](https://arxiv.org/html/2503.08295v1) | 2025-03-12 | 给离散 CTMC 生成器在吸收式掩码下的转移率偏好代理和合成可行性对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 的离散转移与 Ch34 的偏好参照分责不变；不采数学代理泛化或大模型训练建议 |
| [MoE-X: Mixture of Experts Made Intrinsically Interpretable](https://arxiv.org/html/2503.07639v1) | 2025-03-12 | 用专家权重列统计估计该 token 的 ReLU 激活非零数以路由，避免先计算全部专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21 的路由分数和 Ch5 的可读性判据不变；局部代理不足以改变训练、解释或部署默认 |

## 4. 证据与知识整合

### [Hierarchical Balance Packing](https://arxiv.org/html/2503.07680v1)

New #47。§3–4：装箱均衡 token 仍不能消掉 attention work 差与固定 SP 通信；逐长度档 profile 选择 SP 和 activation checkpoint。Table 4 在 128K，SP=4 OOM，SP=8 (29 个 checkpoint 层) 10.2 s，SP=16 (23 层) 10.5 s。Table 5 236B、256 H100 的 57.1→23.8 GPU-days 是 32K 受测配方，不是 128K 训练或独立 SP 消融；8B LongBench 44.0→43.1。§4.3 的固定平均 token 参考尺度与当前 batch token mean 不同，且有课程切换；不能由吞吐推原逐样本权重、稳定性或逐位梯度等价。Ch36 单段已落在二次代理校准之后，只加跨 pack 档联合选型与短样本守 shard；同组 remat、SP tree 与稀疏预算段未动。

### [Training Domain Draft Models for Speculative Decoding](https://arxiv.org/html/2503.07807v1)

New #94。§3–4、Table 3：用目标模型蒸馏时，白盒 logits 和仅有目标输出不是同一监督资格。Hermes-FC 的 held-out 接受率起点 60.3%，2k 同域训练最好 82.6%，20k 相关 API 数据最好 72.1%，学习率不同；§4 Table 2 同样 19k 的中文同域 36.7%、合成 33.2%、起点 29.5%。比的是 token 接受，不等端到端时延或趋势能跨任意模型；训练、数据与在线执行都另计。

### [PLADIS](https://arxiv.org/html/2503.07677v1)

New #45。§3.1/3.4 Eq.15 在共享 Q/K/V 的 cross-attention 上由 dense 输出加上其与 entmax 输出的差值项（方向为 sparse 减 dense），不新增整次去噪 forward。Table 2 SDXL/COCO 配 CFG 的 FID 23.39→19.01，换 self-attention 的试验失败；主文 §6 Table 5 的另一个 25 步成本对照中，默认档 2.521→3.087 s/prompt，不能当稀疏 kernel 的提速或推至 SD3/Flux。

### [TokenSim](https://arxiv.org/html/2503.08415v1)

New #429。§III-C 以 vLLM v0.6.2、LLaMA2-7B、单 A100、2,000 ShareGPT 请求核变 QPS；吞吐与 P99 的几何平均相对误差分别 0.109% 与 0.254%。两 A100 的 DistServe 另用 64/64 tokens、8 QPS 和真实带宽校准。PIM、异构组合、不同容量/带宽均属于仿真推演，不把这些低误差外推至异构生产。

### [Gemini Embedding 技术报告](https://arxiv.org/html/2503.07891v1)

New #134 直链精确 v1；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.07891) findable 的登记最晚界为北京 10:21:22，公告日程最早界北京 08:00，均为 03-12。03-07 [API 开放](https://developers.googleblog.com/gemini-embedding-text-model-now-available-gemini-api/)已披露可截断，03-11 官方卡是摘要导航；本日不重复记模型发布或 MRL 首发。§3.2–3.3 披露先大批、无 hard negative 的 pre-finetuning，再单数据集内的小批与 hard-negative triples，损失屏蔽碰撞负项；§6 Table 6 的不含 souping 消融在 XTREME-UP 上多语言 retrieval-only 65.06 vs 英语多任务 49.34，而多语言 MTEB task mean 为 58.24 vs 66.75，语言与任务配方同时变，不判单因；§6/Table 8 还给过滤 MIRACL 平均 59.8→63.7 和个别语言反退。768/1536/3072 是共享模型的训练档位；同精度纯向量体积为 1/4、1/2、1（推导），未找到 v1 的逐维质量/ANN 延迟实测，不能用榜首均分替代。

### [Seedream 2.0 技术报告](https://arxiv.org/html/2503.07703v1)

New #64 与 [03-12 官方博文](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)并证；DOI 同日登记。03-10 目录与 03-11 项目页不重记；不以旧页的摘要/跳转证明精确 v1 正文已公开。§4.3.2–4.3.3 新披露三套双语 CLIP 奖励模型中，文字渲染项只对标有该需求的提示启用；用当前奖励模型优化 DiT 和文本编码器，再采更新生成器的失败案例重训下一轮奖励模型。条件选择用于训练，不能当推理期路由。Fig. 12 是其训练奖励曲线，没有 always-on 对条件启用的独立质量/费用消融，标签准确性、偏好标注、更新评估器与重训成本均须另计。

### [Magnet](https://arxiv.org/html/2503.07826v1)

New #103。§3.3–3.6：先用工具依赖图与 Merge/Insert/Split 造签名路径，再与用户轮次、函数参数交替翻译；蒸馏阶段的正负提示只产生训练轨迹，不证明真实工具执行或调用授权。Table 4 同一消融序列 init graph→+merge→+merge+insert，BFCL 多轮 Overall 12.75→20.63→29.25，但 Relevant 为 94.44→77.78→88.89、Irrelevant 为 78.95→76.87→78.90。附录另外核 BFCL 后端重合；ToolQuery 只有 60 题，不能用未见函数或少量 benchmark 环境替代外部权限与副作用验证。

### [OminiControl2](https://arxiv.org/html/2503.08280v1)

New #358。§3.3/Fig. 5：原双向注意力中噪声变化会反过来改变条件表示，旧模型不能直接把首步 K/V 当常量；训练时屏蔽条件→噪声的注意力读取，噪声仍读条件。条件 token 筛减与依赖切断是两个旋钮。Table 1 多条件组合 31.63→8.18 s，但 FID 7.296→10.718；只做复用 9.78 s / FID 8.492，作为质量预算紧时的对照，不是通用切换阈值。去模糊也有反退。另一个 5.9× 来自图中另一分辨率/步数配置，不能与表格混成同一点或宣称所有旧 DiT 兼容。Ch24 的静态前缀、双支路和反馈/条件交互边界已覆盖设计选择；数值留日报，不在 guidance 处再写。

### [Mind the Memory Gap](https://arxiv.org/html/2503.08311v1)

New #375。§V/Fig. 1 在 H100 的 OPT-1.3B 尾步，batch 增大后矩阵乘法算术强度上升而 attention 近乎不变；首三步 trace 还观察了 CPU idle gaps，不能用单一 roofline 归类整步。§VI/Table IV 同卡 MPS：strict 参考规格下 batch=96 的 OPT-1.3B 从一个副本到两个副本，吞吐 9.12→12.31 tokens/ms，ITL 13.78→18.98 ms；Llama-2-7B/13B 的选定档放不下副本。严格/宽松档是相对 batch=32 基准定义的作者条件，不是固定生产 SLO；权重副本、KV、MPS 干扰与实际到达负载另计。

### [Cut Your Losses in Large-Vocabulary Language Models v2](https://arxiv.org/html/2411.09009v2)

Replacement #786，与 [v1](https://arxiv.org/html/2411.09009v1)对比只采 v2 新增 §5.3：初始 CCE 预训练误差由分类器梯度过滤使罕见/未见词失去更新，以及低精度全局累加构成；保留完整分类器梯度并用 Kahan，embedding 梯度一侧仍可用所测过滤。用 5% OpenWebText 训练、独立 0.25% 验证切片，带修正曲线匹配 torch.compile；不保证逐项梯度、所有数据或 SLO。Table 1 的 Gemma 2 2B、8192 tokens、256000 词表上，CCE-Kahan-FullC 约 2,326 MB/313 ms 对 torch.compile 16,000 MB/143 ms，是该 loss 与 backward 合计，少峰值不是快；不重计 v1 的融合 LSE 与旧微调证据。Ch28 新段在 logit 梯度示例后、PPL 小节前，只补两侧反向近似与累加精度分账。

### [Gemma 3 Technical Report](https://web.archive.org/web/20250315211541id_/https://storage.googleapis.com/deepmind-media/gemma/Gemma3Report.pdf)

[官方旧发布页](https://web.archive.org/web/20250316083055id_/https://blog.google/technology/developers/gemma-3/)保留 03-12 07:30Z（北京时间 15:30）元数据并直挂报告短链；用 03-15 已存档 PDF，不把 03-25 后的 arXiv 包装认作首发。§2 相对 Gemma 2 改为每 5 个局部层 1 个全局层，报告的局部 span 1024；全局 RoPE base 升为 1M，局部仍 10k；1B 上限 32K 而非其他档 128K。§5.2 Figs. 3–5 的层比例、窗口和 32K KV 内存消融只在 2B/9B 纯文本条件测；不可外推到多模态。另 §2.3/Table 3 的 27B 权重 BF16 54.0 GB、INT4 14.1 GB，报上 32,768 context 的 8-bit KV 后为 72.7、32.8 GB；此表本身不隔离层比例，不是 128K、指定并发或端到端单卡 SLO 对照。

### [Chain-of-Thought Reasoning In The Wild Is Not Always Faithful](https://arxiv.org/html/2503.08679v1)

New #563。§2 按同一问题的对换问法比较判断和理由，不需给提示人工植入偏置；先按准确率差、题组偏向和正确答案方向相反筛问对，再对较低准确率问法上的回答分类。在该人口下，Fig. 2 的 Sonnet 3.7 无 extended thinking 为 30.6%，64K budget 为 7.4%，不代表全体 CoT 解释的错误率、所有问对的不一致率或预算的普遍因果。部分问对有歧义，对换一致不认证因果忠实。§3 只考可比正确答案轨迹中的修复/过简步骤，附录列 autorater 假阳性；报告的真实 IMO 对照也有 73/2,817 步被标，不能以自动标签当真值。可读 CoT、token 预算和证据链须分开验，继续保独立答案/工具证据及人工抽核。

### [Safety Guardrails for LLM-Enabled Robots](https://arxiv.org/html/2503.07885v1)

New #132。§IV–VI：一层将人定语义规则落到当前环境表示，一层在该规范与表示下做控制合成；第二层验证依赖第一层规则与感知正确，不证明真实环境或连续动力学安全。Table I 模拟中某个受测高基线对照 92.3%→2.3%，同表直接安全任务 100%→100%；另有少量真机展示，不能复用模拟比例或拼成其他工况的上界。§VI 明示世界模型过期或失真会产错约束、LTL 不是所有连续场景的合适语言；当感知和规则没有证据时保低层硬限制、人工或停机。只记录防护边界和评测，不采攻击实施细节。

### [Toward Stable World Models](https://arxiv.org/html/2503.08122v1)

New #270。§3–5 用选定可逆控制的动作及倒序逆动作，比较返回视角与起点，并以沿途偏离作归一；LPIPS、MEt3R、DINO 各量不同代理。Table 1 的 DMLab Base→Refinement 在基线模型 WS-MEt3R 1.1798→1.1117，但 WS-LPIPS 0.9846→0.9946 恶化，且 refinement 约翻倍推理时间；不采正文“所有方法一致改善”作逐指标承诺。像素回到起点不是潜状态/物理可逆，非可逆状态由真实观察或外部环境验证。

### [RefactorBench](https://arxiv.org/html/2503.07832v1)

New #107。§3–6 使用 100 个手作多文件重构任务，分三个不同信息量的指令与 AST 子任务测试。状态显示分支旨在暴露已浏览位置与变更历史，报告 43.9% 是跨指令版本平均的相对完成率提升，不是百分点或通用测试覆盖。Table 2 基线中等级 22%，邻接 prose 18%；Fig. 5 称 GPT-4，主文称 GPT-4o，不以相冲突的配置和基线组合另算效果。测试未覆盖所有语义、不可逆动作或权限，现文仍以真实仓库/测试状态验收。

### [FastCache](https://arxiv.org/html/2503.08461v1)

New #449。§3.2–3.3 按在用 KV、权重和临时量估计可容纳的批，并错开 prefill、压缩、decode；接受质量需独立于可容纳性。单 H100 80 GB，Fig. 9 GQA 相对静态 p1c1d8 对照的最高吞吐倍率 12.1×，Fig. 10 MileBench 最高 TTFT 倍率 19.3×，不拼成同配置。Fig. 11 的压缩组 TPOT 约 0.06–0.09 s，仍高于 FullCache 的约 0.04 s。Table 1 以 full-KV 输出的 BLEU/ROUGE 作参照而非任务独立真值；比较包含调度与压缩组合，不能授通用质量无损、支持任意生产引擎或净收益。

### [Position-Aware Depth Decay Decoding](https://arxiv.org/html/2503.08524v1)

New #486。§3.2–3.4 让以后的位置优先继续跳过已跳过的中间层，避免后续在该层突然索取缺失 KV；选择层数的式子是位置索引上的 `alpha^i` 衰减，不将作者命名当成幂律普适性。早期/晚期例题 PPL 是提示，不保证后程 token 更容易。§4/Table 7 的 GSM8K 运行时是 1.12× / 1.23× / 1.14×（7B/13B 的 2×V100 batch=4，70B 的 8×A100 batch=8，都是数据并行），不是摘要理论操作数比例；按任务选 decay、输出及批成本另验，不与 target verification 等价。

### [Gemini Robotics: Bringing AI into the Physical World](https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf?generation=1741789625937910)

旧[官方发布页](https://web.archive.org/web/20250314015202id_/https://deepmind.google/discover/blog/gemini-robotics-brings-ai-into-the-physical-world/)直挂原 PDF；完整 101,344,895 bytes 对应标题所链 GCS generation，[Wayback](https://web.archive.org/web/20250312210129id_/https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf)用于定位并比对已留存的 9,958,503-byte 前缀，非独立复核取得完整件的路径。原对象 03-12 14:27:05Z、[Google 当日发布 feed](https://blog.google/feed/gemini-robotics/) 15:05Z，均属北京窗，不凭后续 arXiv。§3.1/Fig. 14 的云端蒸馏 VLA 骨干 query-to-response <160 ms；端到端观测至低层动作块约 250 ms，块内动作得到 50 Hz 的有效控制频率，并非每 20 ms 消费新观测或刷新云端模型。另一路是 §2.3 的 Gemini Robotics-ER：Table 6 同一 ALOHA 2 的零样例代码生成与 10 个上下文示范引导轨迹为 25% 和 65%（三任务各 9 或 10 trials，输出接口也不同）；零样例折叠切片为 0%，不能单归提示或证明任意本体泛化。§5 明确保留安全关键的低层 controller，不由模型阶段或控制频率认证部署 SLO/动作安全。

### [A Theory of Learning with Autoregressive Chain of Thought](https://arxiv.org/html/2503.07932v1)

Cross #586，按独立回执撤销“理论无部署对照”的原排除。Defs. 1–2 假设可实现、确定性、时间不变的同一生成器和 IID prompts，两种训练协议都只测终答。Thms. 3.1–3.5：固定有限类，两者样本数上界都可不显含链长；只约束二值类 VC 维度时，终答监督有随链长线性增长的最坏构造，完整轨迹的上界只带 `log T`；更强的 Littlestone 维约束也可收窄终答监督。完整链每个样本有 `T` 个标签；§4 线性阈值族中终答计算困难依 Assumption 1，样本可学不等于训练多项式可解。Ch4 已在原前驱状态反馈段后、收敛小节前补三份预算，未改梯度路径论证，也不推 Transformer、随机教师或实测墙钟。

### [Computational bottlenecks for denoising diffusions](https://arxiv.org/html/2503.08028v1)

Cross #595，按独立回执撤销“理论无部署对照”的原排除。§1.2 式 (7)–(8) 已知稀疏符号向量的生成表示可直接取样并构造外积；若在 `n²` 矩阵坐标对该分布加 Gaussian 噪声，回归 drift 却变成从噪声观测估计稀疏秩一结构。§3.1 Theorem 1 在参考估计器满足范数及阈值前小范数条件时，构造可多项式求值、沿真轨迹与参考 drift 的平均平方距离很小、但自产轨迹的输出分布仍偏离的实例；§3.2 Theorem 2 给出具体谱估计，这一估计在多项式时间方法中近最优的解释依 Conjecture 3.2。§2 不排除其他 drift 或非 M2 的好采样器；不由此否定扩散或宣称实际模型难训。Ch24 已在 oracle 表示之后补“已知表示下采样”与“原坐标条件估计”的差别，原拟合、终态与缓存段未改。

### [MoEShard](https://arxiv.org/html/2503.08467v1)

New #454。§3 将每个专家的输入矩阵按列、输出按对应行分片，同组卡消费相同的专家输入并在末端加总部分输出；不改 router，热点算量分散但复制输入和跨卡归约需计费。§4 为单 NVLink 节点 4×A100 80GB 的 encoder forward，Fig. 3 是受控人工偏斜；batch=10 有退步，DeepSpeed 的容量策略另可能丢 token，不能把最高倍率当同工作量、decoder TTFT 或通用 TP 优势。

### [MemReasoner](https://arxiv.org/html/2503.07903v1)

New #141。§3 在 Larimar 上按位置/时间线索编码片段，用读出更新下一跳 query，decoder 读最终 latent，可额外用 supporting-fact 索引监督，不替证据正文或来源记录。§4 Table 2 的 bAbi 二跳训练→BABILong 单跳、4k 干扰中，无额外标签/1%/全标签为 14/53/38；同表 0k 有更强基线。Table 1 的 1% 二跳值与正文冲突，不采用；Table 3 的 VT 是不同合成任务。额外索引监督和多跳读写有成本，不从标签率推出生产记忆质量、出处可证或吞吐。

### [SplitQuantV2](https://arxiv.org/html/2503.07657v1)

New #32，独立标准审阅通过，仅报告。按值域把权重/偏置拆成三份并求和继承[原 SplitQuant](https://arxiv.org/abs/2501.12428v1)，非 v2 新机制。具体增量只取 §3 取消 activation split 以及无校准数据的 LLM 受测路径。§4 Table 1 的 Llama 3.2 1B Instruct/ARC Challenge，INT4 45.92→57.68%，原模型 57.94%，按表为 +11.76 个百分点，不采结论段 11.72；INT8 两边均 57.85%，INT2 均为 0。§4.3 的 M4 CPU 平均 1:58 + 0:08 只计拆分加量化制备，不沿用其他用时口径；额外分支的存储、累加和真实后端时延须另验。

### [D3PO: Preference-Based Alignment of Discrete Diffusion Models](https://arxiv.org/html/2503.08295v1)

New #364，独立标准审阅通过，仅报告。§3 Eq.12–13、App. C–E 的代理含按条件转移率加权的对数比及转移率差；Jensen 步骤得到的是期望形式的上界代理，不是端点偏好损失等式，也不免 reference 代价。多维与 absorbing mask 的简化依因子化和相应噪声假设，不套 AR 全序列 likelihood。§4/Fig.1 的二值编码中生成奇数比例升至 0.9 以上，结构合法率先降后恢复；只支持受控可行性，不认证自然语言/图像偏好、分布保持或端到端资源。

### [MoE-X: Mixture of Experts Made Intrinsically Interpretable](https://arxiv.org/html/2503.07639v1)

New #15，独立准入、标准审阅及处置均通过。§4.3.2 Eq.3–7 在列内独立高斯近似下，用专家 encoder 权重的列均值、二阶统计和当前 token 估计 ReLU 非零激活数，再以 Top-k 选择少量专家，不先做全部专家前向。路由梯度仍回到专家 encoder；印式对方差与标准差的记号不一致，不当作可直接照抄的实现。§5.3 Table 3 的棋局 2-of-8：不用 ReLU 专家时，加稀疏 router 的 Coverage 0.424→0.404、Reconstruction 0.734→0.740；在 ReLU 专家基线加同一 router，分别 0.418→0.428 和 0.829→0.840。§5.2 Table 2 中小型 MoE-X 相比 Switch 在 OpenWeb PPL 18.36→19.42 反退，另做的自动解释检测只检验标签能否预测激活，不比照为棋局消融或因果证据。

[Ch21 路由条件与打分几何](../../../../books/part-02-model/21-moe.md#路由条件与打分几何改变匹配依据)已有专家权重可参与打分、代理不等于任务贡献的边界；[Ch5 可解释标签不是 Feature Identity](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#可解释标签不是-feature-identity)已分检测与独立干预。列统计预测 ReLU 稀疏度是具体新代理，但所测对照不足以替换既有 Top-k 基线或解释判据。统计、路由打分、训练和实际执行均须计费；不由少算专家前向推出比普通 Top-k 更快，也不授权通用可解释性或安全结论。

## 5. 缺口与下一步

- 终态保留项：智谱目标日 Research、百度 ERNIE 目标日技术博客、MiniMax 的同期 News/Research 目录未恢复；不用于正面证据、Books 或无遗漏断言，取得可用历史夹窗目录或同窗具名正文后只重开对应来源。
- 混元按用户暂停、未访问、不重试，仅在用户解除暂停后重开。其余候选及实际 Books 写入无未完成复核；日期未移动。

## 6. 复核

复核者：协调 Codex（首批准入、分层抽检、具名修订、附加日源边界、四处 Books 实际 POST）；Feynman（分批证据与首轮窄 PRE）。

结论：通过

[整日独立终验](../_sources/daily-20250313/INDEPENDENT.md#整日独立终验通过)复核 25 个唯一条目与 14 个日源，含快照主题范围、代表性排除、具名修订、MoE-X 的实稿补核和外部缺口隔离。确认 [Ch28/36 写后与 OminiControl2 已有覆盖](../_sources/daily-20250313/INDEPENDENT.md#两处实际写后复核通过)和 [Ch4/24 实际写后](../_sources/daily-20250313/INDEPENDENT.md#两项新理论差额的实际写后通过)，不把限域来源检查当互联网无遗漏。V3 校验通过。
