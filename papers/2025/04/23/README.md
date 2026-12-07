# Daily Research — 2025-04-23

**规范：** V3
**窗口：** 2025-04-22 ～ 2025-04-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:21:34+08:00

## 1. 结论

北京时间 4 月 22 日的有界研究范围已通过独立整日验收。22 项正式证据完成：14 项标准、8 项深入；Books 为 2 项整合、6 项已有覆盖、14 项仅报告。#649 只收论文新增的拓扑与 MFU 对照，不重记较早机制。Ch24 的 DDT-LLaMA、Ch38 的 SlimPipe 实际 POST 均通过。Google Research Publications 三份真实首页的定日限制已回核，仍列外部保留，不作零命中或无遗漏断言。榜面 1,369 个条目仅为入口规模。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 当窗两张卡，实读为搜索内容合作及 Speak 访谈，不入选；同一路径 Research Index 于 [04-21](https://web.archive.org/web/20250421005731id_/https://openai.com/research/index/) / [04-24](https://web.archive.org/web/20250424225417id_/https://openai.com/research/index/) 实际重放，首屏顶部均到 04-16 | 已检查 | 限上述源的实际日段，无机构级零遗漏声明 |
| SRC-ANTHROPIC | 04-22 19:30Z 的 [News](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/news) 与 [Research](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/research) 实际历史目录；危害框架为本窗、层级摘要及拒答数字来自旧原件；Research 顶部相邻卡在左界之前 | 已检查 | 限两份原页的日期切片，不外推整个机构；原始字段及排除见 [来源账](../_sources/daily-20250423/SOURCES.md#实读日段与排除) |
| SRC-GOOGLE-AI | Research Blog 04-21/23；DeepMind News 04-17/24；DeepMind Publications p2/p3 的 04-22 Quilt 为社会制度观点，非模型机制。[Research Publications 三份实际回放](../_sources/daily-20250423/SOURCES.md#google-research-publications-三份实际回放)为 04-20、04-25、04-27 UTC，各有 15 张真实卡；两份后档各仅与左档重合 2 个 URL | 受阻 | 真实卡仅有年/会议信息，不证本窗公开或目录首现。仅保留 Research Publications 的定日缺口，不影响另外三个入口的有界切片，不报零命中 |
| SRC-META-AI | 同筛选器 Publications p8/p9 夹住 04-25/17；历史 Blog 04-21/25 回放只有窗外 04-23 Litmos、04-17 FAIR；Engineering 按窗 `X-WP-Total=0` | 已检查 | 按三个实际入口停止，原页与邻卡见 [来源账](../_sources/daily-20250423/SOURCES.md#实读日段与排除) |
| SRC-QWEN | 官方 Blog [p2](https://qwenlm.github.io/blog/page/2/) / [p3](https://qwenlm.github.io/blog/page/3/) 各 5 条，04-29 Qwen3 / 03-28 QVQ-Max 夹住窗 | 已检查 | 该相邻 Blog 日段无当窗项，不外推其他镜像 |
| SRC-DEEPSEEK | API 更新相邻 03-24 / 05-28；DeepSeek-V3 与 DeepGEMM 具名默认分支精确窗查询均无提交 | 已检查 | 仅上述公开范围 |
| SRC-MOONSHOT | Kimi Platform 04-07 / 05-06；两个具名模型仓无查得提交；[Mooncake 2b4146519](https://github.com/kvcache-ai/Mooncake/commit/2b4146519b7d195b0ec0ca386216698ea1c9b073) 同窗 patch 实读为现有设备发现的 Store 配置接线 | 已检查 | 默认分支查询和单 patch；不把提交等同 release |
| SRC-TENCENT-HUNYUAN | 按用户授权继续暂停，不访问或替代 | 受阻 | 须由用户明确解除暂停 |
| SRC-ZAI | Research 旧路近窗 CDX 空；GLM-4 具名仓精确窗无查得提交 | 受阻 | 缺 04-22 旧目录或同窗具名正式原件，不等于零研究件 |
| SRC-BYTEDANCE-SEED | 官方论文 API 3 页与 Blog 1 页夹住窗；04-22 Prompt Depth Anything 卡为旧正文，v2 公告明确在后一日；Seed-Thinking 同族已有更早原件 | 已检查 | 限目录此次切片及两项去重，不以目录日期代替首公开 |
| SRC-BAIDU-ERNIE | ERNIE Blog 原路径 CDX 空，官方云两张窗外邻界，PaddlePaddle/ERNIE 精确窗无查得提交 | 受阻 | 缺当窗可读技术目录或具名正式原件 |
| SRC-XIAOMI-MIMO | 小米开源史首个 MiMo 推理模型及官方账户首代 Base 记录 `2025-04-29T23:41:27Z`，在窗后 | 不适用 | 仅 MiMo 公开发布线，不推断小米其他部门 |
| SRC-MINIMAX | EN/CN Blog 和旧 Agent Blog 的近窗 CDX 空；现行 Agent Blog 是 2026 年目录，MiniMax-01 精确窗无查得提交 | 受阻 | 缺当窗可读技术目录或具名正式原件，不报零 |
| SRC-ARXIV | [CS 实际官榜](https://web.archive.org/web/20250422051319id_/https://arxiv.org/list/cs/new) 页头 Tuesday, 22 April 2025，New 811、Cross 47、Replacement 511；[各批实读与有界补筛](../_sources/daily-20250423/DISCOVERY.md#分布式与跨类补筛的作者处置) | 已检查 | 独立验收本窗主题实读范围、具名修订与代表排除；不逐项全文阅读，不主张零遗漏 |
| SRC-MLSYS | 由 LServe v2 触发，定点核 [MLSys 2025 正式记录](https://proceedings.mlsys.org/paper_files/paper/2025/hash/cc8c6b9d89f7a898a29f58869b238e46-Abstract-Conference.html) 的同题同作者 | 已检查 | 会议索引仅核同族，不作精确发稿日，也不借会议版填 arXiv 修订数据 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Think Deep, Think Fast](https://arxiv.org/html/2504.14047v1) | 2025-04-22 | 区分无 verifier 时不同推理预算方案的质量与成本前沿；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 生成、筛选与选择全预算](../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) |
| [SlimPipe](https://arxiv.org/pdf/2504.14519v1) | 2025-04-22 | 将序列切分、激活驻留及 causal attention 负载纳入长上下文训练调度；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 同次 causal attention 分工](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)，实际 POST 通过 |
| [JETTS](https://arxiv.org/html/2504.15253v1) | 2025-04-22 | 区分结果排序、步骤搜索、评语重写三种 judge 作用及负面条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 目标人口与过程 judge](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#anchor-先固定比较坐标再验证目标人口上的效度) |
| [Eagle 2.5](https://arxiv.org/html/2504.15271v1) | 2025-04-22 | 长视频与高分辨率联合训练中的视觉信息保留策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定训练采样与数据配方，不授普遍最优预算 |
| [ProVideLLM](https://arxiv.org/html/2504.13915v1) | 2025-04-22 | 实时长视频负载中，文本摘要和近期细视觉 token 分开驻留；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 区分近期信息和更早摘要](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频从固定输入窗口走向可回读的视觉记忆) |
| [Saliency-Aware Partial Retraining](https://arxiv.org/html/2504.13932v1) | 2025-04-22 | 已知 QAT 套进受限部分训练未超 ApiQ，另试显著性正则；2 + 2 + 2 = 6，具名负面对照定点深入 | 深入完成 | 仅报告：冻结与数据规模未独立识别，不授通用 QAT 结论或推理增益 |
| [ViMo](https://arxiv.org/html/2504.13936v1) | 2025-04-22 | GUI 环境预测中，图像布局与可读文字分开生成供动作选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 UI 模拟及步骤指标不改环境读出/行动边界 |
| [Context Parallelism v2 → v3](https://arxiv.org/html/2411.01783v3#S4.SS2.SSS4) | 2025-04-22 | 修正 2.5% 缓存缺失率点的暴露通信比较方向；重要修订，不重复评分 | 深入完成 | 仅报告：局部纠错，现有 `INFER-PREFILL` Ch43 的交叉条件不变 |
| [CAOTE](https://arxiv.org/html/2504.14051v1) | 2025-04-22 | 按固定 query 单删的输出差而非单独注意权重排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 从统一额度到随 Workload 变化的保留预算](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) 的单删重归一与 L1 proxy 反例 |
| [Yoda（v1 正文 Drift）](https://arxiv.org/html/2504.14489v1) | 2025-04-22 | 同卡空间切分 prefill/decode 算力且保原地 KV；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 同池分区不等带宽隔离](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [gLLM](https://arxiv.org/html/2504.14775v1) | 2025-04-22 | 分相位调节跨节点流水的 decode 限额与动态 prefill 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 PP 与负载控制，不能把总体峰值全归节流或当 p99 改善 |
| [Enterprise AI Assistant](https://arxiv.org/html/2504.13924v1#Sx2.SSx2) | 2025-04-22 | 同源人工错误率评估中用 coreset 检验等误差标签预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一标注集的类别比例误差，不认为重尾事故防控更好 |
| [a1](https://arxiv.org/html/2504.14597v1#S5.SS3) | 2025-04-22 | 数学验证环境中分支搜索与反馈信息分别做去除对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限环境消融，不改规划 owner 的权限/预算合同 |
| [LServe v1 → v2](https://arxiv.org/html/2502.14866v2#S4.T4) | 2025-04-22 | 新增同模型数学推理 dense 对照及 artifact 附录，非稀疏机制首发；重要修订，不重复评分 | 深入完成 | 仅报告：两项限定任务，不改 `INFER-KV-CACHE` Ch45 的精确读出与回退规则 |
| [H2M2](https://arxiv.org/html/2504.14893v1) | 2025-04-22 | 按生成阶段工作集变化把算子和虚拟页分配给不同带宽/容量的内存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：等算力 LPDDR 对照的解码模拟，不是 GPU 实测或服务收益 |
| [DDT-LLaMA](https://arxiv.org/html/2504.14666v1) | 2025-04-22 | 用扩散时步而非空间 patch 组织 AR 视觉码，供扩散解码；2 + 2 + 2 = 6，定点深入入书接口 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 噪声步与可读码前缀接口](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成目标怎样反过来塑造表示与解码器)，实际 POST 通过 |
| [FGMP](https://arxiv.org/pdf/2504.14152v1) | 2025-04-22 | Fisher 量化误差代理在硬件块上分别决定权重与激活位宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49 的部署条件不由点积综合/仿真闭合 |
| [FLOW/FlexCiM](https://arxiv.org/html/2504.14365v1#S4) | 2025-04-22 | 按层同时定 N、M，并让可变稀疏结构由数字 CiM 消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49 的稀疏地址合同不变；这是专用硬件模拟，未计外置 DRAM |
| [SLO-Aware Scheduling](https://arxiv.org/html/2504.14966v1#S4.SS3) | 2025-04-22 | 对聊天与代码区分达标条件，联选批量与优先级；2 + 2 + 2 = 6，具名伪码纠错定点深入 | 深入完成 | 仅报告：`INFER-SCHEDULING` Ch56 的 SLO 回退合同不由目标值或矛盾的实验口径替代 |
| [MILS 费用反证](https://arxiv.org/html/2504.15199v1#S4) | 2025-04-22 | 图像描述的多轮推理账单，不同运行环境，不作迭代因果对照；1 + 2 + 2 = 5，具名负面定点深入 | 深入完成 | 已有覆盖：`PLATFORM-COST` [Ch70 Successful Goal 分母](../../../../books/part-06-ai-infrastructure/70-cost.md#agent-能耗的分母应是-successful-goal) 要求按目标核算全部调用与失败 |
| [Optimal Scheduling of Dynamic Transport](https://arxiv.org/html/2504.14425v1#S3) | 2025-04-22 | 固定 transport map 与路径后，用时序重参数化降低最坏空间 Lipschitz 常数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，特定理论不验证有限步 solver 或学习结果 |
| [MoE Parallel Folding（仅论文评价）](https://arxiv.org/html/2504.14960v1#S4.T1) | 2025-04-22 | 仅收同日论文的 H100 拓扑消融与 MFU 比较；已有机制不重计；1 + 2 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-MEGATRON` Ch40，特定放置、训练形状及丢 token 条件，非一般开关 |

## 4. 证据与知识整合

[首批作者证据](../_sources/daily-20250423/EVIDENCE.md#第一批两个修订和生成评估)、[首批 Books 比差](../_sources/daily-20250423/BOOKS_HANDOFF.md#第一批)及[有界补筛六项证据与 Books 比差](../_sources/daily-20250423/EVIDENCE.md#分布式与跨类补筛六项)分别记录。后者不需 Books 写入。

### [Context Parallelism v2 → v3](https://arxiv.org/html/2411.01783v3#S4.SS2.SSS4)

v2 末句写反 2.5% 缺失点的比较方向，v3 修正，未替换表数据。CP4/128K 的微秒拆账中 `639 > 424`；总体 TTFT 则为 1110.18/1046.43 ms（pass-KV/Q），10% 缺失点顺序反转。Ch43 已保留覆盖量与尾部 collective 条件；不把该点当全局阈值。

### [LServe v1 → v2](https://arxiv.org/html/2502.14866v2#S4.T4)

新增的 Dense/LServe 对照限 DS-R1-Distill-Llama-8B 的 AIME24（43.3/43.3）和 MATH500（84.2/85.4）。附录是另有配置的复现指引，未运行，不补这个实验点的延迟或普遍无损结论，也不改 Ch45 原有责任边界。

### [Think Deep, Think Fast](https://arxiv.org/html/2504.14047v1)

R1 蒸馏推理模型的多数票通常不输复杂无专门 verifier 方法，Llama-3.3-70B-Instruct 的顺序/混合修订则可胜。串行曲线只采一遍，生成与选择的全服务开销仍需分算；答长关联不证明强制缩短有益。Ch20 已覆盖该预算选择。

### [JETTS](https://arxiv.org/html/2504.15253v1)

终答重排有竞争力的 judge 在数学 step beam 不及专用 7B PRM；评语重写未见同时可靠胜 greedy 和重排。10 个结果不等相同调用/墙钟，lookahead 在代码上也有反侧。Ch66 已要求末答、过程判断和反馈效用分别验收。

### [CAOTE](https://arxiv.org/html/2504.14051v1)

固定当前 query、单 head 且被删项权重小于 1 时，单删的 L2 范数同时取决于权重、重归一及其 V 与当前输出的距离。Prefill 每次读入 128-token prompt block，达到预算后按分数淘汰候选，不是删除整块连续位置；多删、一般 retention score 与 Fast 近似不继承精确性。Llama 3.1-8B/2k 下 SnapKV 加 CAOTE 平均增、HotpotQA 与 PCount 反退；v1 未证墙钟。[Ch45 保留预算段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) 已直接给出同一单删向量差与 L1 proxy 反例，不补公式。

### [Enterprise AI Assistant](https://arxiv.org/html/2504.13924v1#Sx2.SSx2)

Table 2 的同一标注集合等错误类别比例 RMSE 下，coreset 用 100/125 至 450/640 个标签（对均匀抽样）。尚要付嵌入与抽样费用，不能当事故召回、跨期或新功能安全效果。

### [a1](https://arxiv.org/html/2504.14597v1#S5.SS3)

AIME24 完整、去分支、仅数值反馈为 74.4/53.3/56.7，MATH500 的差额小且去分支不及 s1-32B。结构反馈、真实执行及额外搜索成本须分开，不推出同预算或一般 scaling law。

### [H2M2](https://arxiv.org/html/2504.14893v1)

双内存侧的虚拟页/计算映射支付重映射和同步。作者等算力 INT8 单次解码模拟中异构能超 LPDDR-only，但 GPT3/batch32 的 8-HBM 更快；不把局部模拟和仅内存的能耗模型当实机服务。

### [Eagle 2.5](https://arxiv.org/html/2504.15271v1)

先保文本再调帧与 tile；Table 6 的 IAP、ADS 去除对照各有限、TextVQA 有持平。Table 7 的训练 schedule 与新增视频数据分别比较，不拿主表 Video-MME 72.4 倒推任一单项；512 是无字幕对照采样 cap，不是固定帧数。

### [ProVideLLM](https://arxiv.org/html/2504.13915v1)

交错缓存将旧动作改成文本、近窗保细视觉；约 22× 是指定一小时 token 比，非系统加速。A6000 上 1B/5 全模型逐帧 9.1 FPS/2.0 GB，对话 24.6 FPS/2.2 GB，不混 connector+LLM 的 10.4 FPS。旧像素不可从摘要无损找回。

### [ViMo](https://arxiv.org/html/2504.13936v1)

符号保留布局，文字另预测。T3A 的 step accuracy 43.13→49.20，合成整轨迹 T+4 只有 12.28；只保静态字而不给 action instruction 时会退步，不把全开收益归给一项，更不是实际执行证据。

### [DDT-LLaMA](https://arxiv.org/html/2504.14666v1)

按前向加噪编号，`t` 越大、噪声越强，decoder 可读前缀越长；推理先由 AR 生成整串码，再从大 `t` 向小 `t` 去噪，逐步缩短可读前缀，不是交替出码。ImageNet 重建/类条件对照有正侧，开放域重建仍弱于大数据 MOVQ，不支持空间码无法学习。该接口已写入 Ch24，实际段与两肩均通过 [POST](../_sources/daily-20250423/INDEPENDENT.md#ch24-ddt-llama实际-post-通过)。

### [SlimPipe](https://arxiv.org/pdf/2504.14519v1)

同一序列的切片反传按前向的逆序排程；对应切片的反向完成后才释放该部分 KV。Warm-up activation 约束并非零；后片读更长 K/V，要搬 Q/部分 KV、归并部分输出来压不均衡等待。§6.4 的 512K/128 卡 1.57× 正文写 Mixtral 8x7B，和摘要的 Llama 70B 不齐；Table 4 的 Llama 70B/2048K/256 卡是另组 75% offload 下 45.0% MFU。不能把两点并成同一无 offload 性能提升。Ch38 只整合同一次 attention 的分工和归并，不写该倍率，实际段与两肩均通过 [POST](../_sources/daily-20250423/INDEPENDENT.md#ch38-slimpipe实际-post-通过)。

### [Yoda（v1 正文 Drift）](https://arxiv.org/html/2504.14489v1)

官榜称 Yoda，精确 v1 的 PDF、HTML 叫 Drift。GreenContext 同卡分 SM、复用原地 KV，不隔离显存带宽；在八 A100 p99 TBT 约束的 Tool&Agent 条件才有最高 17.5× 对指定 chunking 基线，轻载弱共享接近同卡 chunking，不限 SLO 的另一组只有 1.23×/1.14×。CUDA Graph 状态须另计，Ch55 已有同池分区和回退合同。

### [gLLM](https://arxiv.org/html/2504.14775v1)

等待 token 和空闲 KV 控 prefill，运行 decode 按 PP 深度分摊，另加异步元数据准备。去等待量控制可让 TTFT 降 10%，却使 TPOT/端到端增 44%/20%；低到达率也可能反退。在不同框架/并行形状下，均值和最大容量不等到任意负载 p99 的保证。

### [Saliency-Aware Partial Retraining](https://arxiv.org/html/2504.13932v1)

被冻结原权重的 ApiQ 上，DB-LLM 套用使 7B 五任务均值 55.91→44.54，加正则仍未超过原 ApiQ；单独显著性正则可小幅恢复，但系数过大可反退、训练更长。冻结与数据量未分验；不保留 §5/§6 不一致的差距恢复百分比。

### [FGMP](https://arxiv.org/pdf/2504.14152v1)

Fisher 代理将各块精度关联到扰动，权重离线定格式和 scale，激活按固定阈值在线选择。在 Llama-2-7B/WikiText-103 的 70% NVFP4 块点，相对全 FP8，困惑度变化小于 1%，14% 是综合/仿真下点积能耗估计；近全 FP8 时复用开销可反增，混合 datapath 面积约为独立 FP8 的 3.5 倍，不等实片或服务省电。

### [FLOW/FlexCiM](https://arxiv.org/html/2504.14365v1#S4)

每层可异 N:M，压缩权重与输入选择都要让 sub-macro 可消费。约 50% 时 Llama3-8B 的 WikiText-2 困惑度 dense/OWL/FLOW 为 6.13/8.02/7.03；约 60% 时 FLOW 仍为 15.24。28nm 设计相对固定 1:2 的面积为 1.03/0.98 mm²；延迟和能耗来自模拟，假设参数全入全局 SRAM，未计外置 DRAM。

### [SLO-Aware Scheduling](https://arxiv.org/html/2504.14966v1#S4.SS3)

GG 用达标数除以各请求端到端时延之和，不是墙钟 goodput。印刷的 Alg. 1 在正温度下不会接受等分或更差解，不能把测得收益归给其退火；实验正文默认 2×V100，Fig. 7 图注为 A100，混合负载还有 6 请求、最大批 4 的轻微反退，不据该图签单设备或生产收益。

### [MILS 费用反证](https://arxiv.org/html/2504.15199v1#S4)

作者在 COCO 2014 的 5,000 张报告 MILS/BLIP-2/GPT-4V 为 $291.66/$0.65/$5.41，CIDEr 为 0.3231/0.8569/0.5917；8×A100、A10 与 API 非同硬件、同模型或同质量，不把账单当迭代的单变量代价。Ch70 已覆盖多轮调用的全账。

### [Optimal Scheduling of Dynamic Transport](https://arxiv.org/html/2504.14425v1#S3)

固定正定 Jacobian 等条件下的 transport map 与直线路径，标量重参数化只改移动快慢，目标是速度场的最坏空间 Lipschitz 常数。一维高斯例中压缩靠近终点放慢、扩张靠近起点放慢；知道理想 map 的谱界不等学到了场，没有少 NFE 或任务质量实证。

### [MoE Parallel Folding（仅论文评价）](https://arxiv.org/html/2504.14960v1#S4.T1)

机制在 0.11.0 wheel 已早公开，当窗仅收论文比较。Mixtral 8x22B 的 128 H100 对照 MFU 46.3%→49.3%，为 capacity factor 1 丢 token、各布局择优的运行点；固定 attention 布局的消融显示，细粒度 Mixtral 跨节点时通信可占该层时延 70% 以上。另一个 dropless 8x7B 的 loss 对照不证明 Table 1 的布局同收敛，也不把单机八卡阈值外推到别的拓扑。

## 5. 缺口与下一步

无待执行项。[独立整日回执](../_sources/daily-20250423/INDEPENDENT.md#2025-04-23-整日非作者签收day)已回查 Google 投影、22 项证据和处置、具名排除、有界来源及两处实际 Books POST。只保留以下外部条件，不重跑已通过范围。

终态保留项：Google Research Publications 仅在出现能把具名正式原件定位到北京时间 04-22 的真实目录日期卡或原发布证据时，定点重开该家族。Z.ai、ERNIE 与 MiniMax 需本窗可定日目录或具名正式原件，现有 CDX 或空提交响应不够，见[入口及重开条件](../_sources/daily-20250423/SOURCES.md#历史入口的可核范围及留项)。[Eagle 2.5](../_sources/daily-20250423/DISCOVERY.md#首批等独立校准)只在取得更早、带可信日期的同正文时重开，不重试已受限入口。混元只有用户明确解除暂停才重开。这些保留不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Mencius（Codex，本日非作者、非书稿写入人）

结论：通过

[独立整日签收](../_sources/daily-20250423/INDEPENDENT.md#2025-04-23-整日非作者签收day)确认三份 Google 回放的真实卡与过滤占位分开，定日缺口已隔离；复用同窗有界来源、日期、去重、具名修订及代表排除。22 项证据与处置核验通过，Ch24、Ch38 两处[实际书稿 POST](../_sources/daily-20250423/INDEPENDENT.md#ch24-与-ch38-实际写后复核通过)均通过。V3 机械校验通过；不把本签收外推到未读取的全部榜项和机构历史。
