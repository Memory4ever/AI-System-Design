# Daily Research — 2025-04-01

**规范：** V3
**窗口：** 2025-03-31 ～ 2025-03-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:36:20+08:00

## 1. 结论

候选表共 24 个家族（17 项首公开、7 项重要修订），证据与 Books 处置均已独立复核。Niyama 的同池机会服务已窄整合至 Ch56，实际写后通过；其余按已有覆盖或仅报告处置。ReWind 精确 PDF 纠正了「删披露」误判：新增的是两套短视频对照。LSDBench 仓页与 RSP 2.1 官方对象已取回，但不能证明对应事件的首公开在窗口内，留作本窗终态保留项。[独立回执](../_sources/daily-20250401/INDEPENDENT.md#日级验收结论)；[原榜与代表排除](../_sources/daily-20250401/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 Research Index 历史页](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/)由 04-02 PaperBench 跳至 03-25 4o 图像/系统卡；03-31 融资非技术项 | 已检查 | 仅官方目录及适用类型 |
| SRC-ANTHROPIC | [Alignment Science 源](https://alignment.anthropic.com/)的 03 月具名研究为窗前，04-03 faithfulness 窗外；实取[官方 RSP 2.1 旧 CDN 存档](https://web.archive.org/web/20250401013032id_/https://www-cdn.anthropic.com/080b003762c270d033dc2ea1153b9df665078da1.pdf)，04-01 09:30 北京时间前已公开 | 受阻 | 03-31 23:00 的对象修改与标注的生效日不是首次公开；[入口夹档](../_sources/daily-20250401/DISCOVERY.md#机构具名线索)仍缺本窗同版公开证据 |
| SRC-GOOGLE-AI | [DeepMind 第 3 页](https://deepmind.google/research/publications/page/3/)由 04-01 到 03-28；[Google Research 月档](https://research.google/blog/2025/03/)03-31 图学习回顾非新机制 | 已检查 | 限官方可核目录与类型 |
| SRC-META-AI | [FAIR 03-31 窗口边界历史选编](https://web.archive.org/web/20250401002415id_/https://ai.meta.com/research/)与 03-31 工程 Mobile GraphQL 原件，后者非 AI 机制 | 已检查 | 存档为 04-01 08:24 北京时间相邻捕获，不是当日发表详情目录 |
| SRC-QWEN | [团队历史分页](https://qwenlm.github.io/page/2/)至 04-29 Qwen3 后接 03-28 QVQ-Max | 已检查 | 不挪较早已发模型；限公开技术目录 |
| SRC-DEEPSEEK | [API 官方变更](https://api-docs.deepseek.com/updates/)05-28 至 03-24；官方 Infra 索引 04 月条目接 02 月开源周 | 已检查 | 无本窗具名机制触发；不把 repo 提交作发布 |
| SRC-MOONSHOT | [官方 Kimi Blog](https://platform.kimi.com/blog)04-07 至 03-03，兼核组织具名入口 | 已检查 | 限公开技术目录，不推断组织仓全历史 |
| SRC-TENCENT-HUNYUAN | 用户停查，本轮未访问 | 受阻 | 不重试、不记零命中；只在用户另行授权后重开 |
| SRC-ZAI | [团队产品 03-31 快照](https://web.archive.org/web/20250331091645id_/http://autoglm-research.zhipuai.cn/)与官方沿革、活动侧原件同核，确认 AutoGLM 沉思 | 受阻 | 缺当窗同版任务状态、失败恢复或受控训练/执行细节，不借后版 |
| SRC-BYTEDANCE-SEED | [官方论文升序 offset=100](https://seed.bytedance.com/en/public_papers?order_desc=false&offset=100)跨窗；RLHF Data Scaling 官方目录 04-02 与 03-31 arXiv v1 同核 | 已检查 | 目录不是独立首发证据，归并同家族 |
| SRC-BAIDU-ERNIE | [百度技术侧回顾 03-31 AI Day](https://qianfan.cloud.baidu.com/qianfandev/topic/685856)确认文小言语音模型与 cross-attention 概要 | 受阻 | 缺可核同版流式状态、对照与成本证据，不与另版 API 拼接 |
| SRC-XIAOMI-MIMO | [首代模型仓](https://github.com/XiaomiMiMo/MiMo)与[首代技术稿](https://arxiv.org/abs/2505.07608v1)均晚于本窗 | 不适用 | 当时尚无该来源线的首代发布 |
| SRC-MINIMAX | [中文目录](https://www.minimax.cn/blog)从 10-27 M2 跳到 01-15 MiniMax-01，兼核英文目录与模型仓 | 已检查 | 限可核技术目录，不断言所有历史发行 |
| SRC-ARXIV | [03-31 官方 CS 原榜快照](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new)实取 383 New / 54 Cross / 230 Replacement；三栏均按主题与具名差分处理 | 已检查 | [实际停止点](../_sources/daily-20250401/DISCOVERY.md#交整日抽检的作者停点)已独立复核；不把 667 条当逐项审阅数，不作全学科召回声明 |

按需实际检查为 WorkTeam、Make Some Noise 和 LSDBench 的同一实体正式目录／实现入口；不延伸到整届会场、仓提交队列或每周来源。详见[来源停点](../_sources/daily-20250401/DISCOVERY.md#交整日抽检的作者停点)。

## 3. 候选与判断

以下 24 项的准入、证据与 Books 处置均已独立复核；重要修订不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Niyama](https://arxiv.org/abs/2503.22562v1) | 2025-03-31 | 在混合 QoS 共享实例中联动 chunk 与过载延期；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)，PRE 与实际 POST 通过 |
| [Entropy-Aware Branching](https://arxiv.org/abs/2503.21961v1) | 2025-03-31 | 在高不确定 token 局部分支，再以外部裁判选路径；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#共享前缀搜索前沿与局部变体) |
| [EDU-PRM](https://arxiv.org/abs/2503.22233v1) | 2025-03-31 | 在过程标签生成前以不确定性重切步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：切分效果未单独归因，与 `TRAIN-RLHF` Ch31 比差见证据 |
| [Skip-Vision](https://arxiv.org/pdf/2503.21817v1) | 2025-03-31 | 训练跳视觉 FFN 与推理解码 KV 移除分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无跨模型迁移或物理回收新规则，已比较 `INFER-KV-CACHE` Ch45 |
| [Local Normalization Distortion](https://arxiv.org/abs/2503.21929v1) | 2025-03-31 | 同支持集上的前缀归一与整路径条件化；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) 的路径分母与完整条件概率 |
| [CoT-VLA](https://arxiv.org/abs/2503.22020v1) | 2025-03-31 | 先预测局部目标图，再给整块动作条件；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#full-horizon-multimodal-trace-是-versioned-proposal) |
| [Seed RLHF Data Scaling](https://arxiv.org/abs/2503.22230v1) | 2025-03-31 | 探索性 PPO 筛选任务、混合 verifier 与课程；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分阶段差额有限，不改 `TRAIN-RLHF` Ch31 的课程边界 |
| [Self-Rewarding LMs v3](https://arxiv.org/html/2401.10020v3#S3.SS1.SSS1) | 2025-03-31 | 重要修订 / 不重复评分：[v2](https://arxiv.org/html/2401.10020v2#S3.SS1.SSS1)→v3 评估人口纠错 | 深入完成 | 仅报告：Ch66 已要求绑定人口，不推断重跑 |
| [DeltaProduct v3](https://arxiv.org/html/2502.10297v3#A3) | 2025-03-31 | 重要修订 / 不重复评分：[v2](https://arxiv.org/html/2502.10297v2)→v3 新增单层执行成本 | 深入完成 | 仅报告：Ch22 已分表达与执行成本，微基准不替全系统验收 |
| [Inference-Time Pessimism](https://arxiv.org/html/2503.21878v1) | 2025-03-31 | 限制代理误差放大，把采样数与偏移强度分开；2 + 3 + 3 = 8 | 深入完成 | 仅报告：Ch20 已分覆盖与目标；固定界不替部署预算 |
| [Samsung CMM-H](https://arxiv.org/html/2503.22017v1) | 2025-03-31 | CPU LLaMA 实测：缓存支持不消除容量层带宽饱和；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch54 不从 CPU 原型外推 GPU KV 下沉 |
| [EdgeInfinite](https://arxiv.org/html/2503.22196v1) | 2025-03-31 | 保显式近窗与 sink，老段转矩阵记忆并门控读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 已分有损状态与可寻址历史 |
| [Firm or Fickle?](https://arxiv.org/html/2503.22353v1) | 2025-03-31 | 在首答正确人口中分辨多轮保持与恢复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多轮稳定不等新证据下仍答对 |
| [Long-Tail Crisis](https://arxiv.org/html/2503.22426v1) | 2025-03-31 | 具名反证：kNN-LM 总 PPL 的收益不能担保低频目标 token；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不从 token 混合外推文档 RAG 鉴证 |
| [Unicorn](https://arxiv.org/html/2503.22655v1) | 2025-03-31 | 合成训练输入与目标域均值依赖须拆账；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch23 保跨模态预训资产和 transductive 条件 |
| [DyCoke v3](https://arxiv.org/html/2411.15024v3) | 2025-03-31 | 重要修订 / 不重复评分：[v2](https://arxiv.org/html/2411.15024v2)→v3 报准确率 ± 与少帧反侧 | 深入完成 | 仅报告：旧时延不重算，Ch45 不添通用剪枝规则 |
| [ReWind v2](https://arxiv.org/pdf/2411.15556v2#page=11) | 2025-03-31 | 重要修订 / 不重复评分：[v1](https://arxiv.org/pdf/2411.15556v1#page=11)→v2 新增两套短视频零样本对照 | 深入完成 | 仅报告：主表与原披露保留，不重写 Ch22 |
| [RILQ v3](https://arxiv.org/html/2412.01129v3) | 2025-03-31 | 重要修订 / 不重复评分：[v2](https://arxiv.org/html/2412.01129v2)→v3 修一格非默认校准耗时 | 深入完成 | 仅报告：Ch49 离线校准仍与后端速率分账 |
| [GPU TEE Overheads v2](https://arxiv.org/html/2501.11771v2) | 2025-03-31 | 重要修订 / 不重复评分：[v1](https://arxiv.org/html/2501.11771v1)→v2 增单 H100 实机校验及讨论 | 深入完成 | 仅报告：不作为多卡现实验证或安全认证 |
| [VADAR v2](https://arxiv.org/html/2502.06787v2) | 2025-03-31 | 重要修订 / 不重复评分：[v1](https://arxiv.org/html/2502.06787v1)→v2 限定 oracle 人口并加同人口对照 | 深入完成 | 仅报告：不把 Ch78 程序提案或 oracle 当真实执行 |
| [REMAC](https://arxiv.org/html/2503.22122v1) | 2025-03-31 | 前后置检查分责，失败后再看已改变的场景；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟失败传播不改 Ch26 真实闭环 |
| [Landscape of Thoughts](https://arxiv.org/html/2503.22165v1) | 2025-03-31 | 后验选择项距离诊断、分离在线 verifier 资格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅采用诊断，不采无 gold 隔离证据的性能声明 |
| [WorkTeam](https://arxiv.org/pdf/2503.22473v1) | 2025-03-31 | 将结构构造与参数填写分责并分别计错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构匹配不代替 Ch81 执行验收 |
| [Make Some Noise](https://arxiv.org/html/2503.22275v1) | 2025-03-31 | 低码率 token 同接音频/文字，重建与理解结果分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 不把因果 encoder 外推成完整流式 |

## 4. 证据与知识整合

### [Niyama](https://arxiv.org/abs/2503.22562v1)

以活跃 Decode 的累计期限余量约束同一 replica 的 Prefill chunk，此点 Ch56 已有。窄差额是严格／宽松期限共存时，已经或预计本轮 TTFT／TTLT 违约的待 Prefill 请求可走同池机会服务；保持原 SLO 违约与延期债，不改模型也不取消。三类各三分之一、≤1% 总违约的 50 QPS 节卡估算，与突发、分档和长请求反侧分别计。[深入证据、单段和实际写后回执](../_sources/daily-20250401/EVIDENCE.md#niyama-v1深入审阅)。

### [Entropy-Aware Branching](https://arxiv.org/abs/2503.21961v1)

熵与 varentropy 触发局部分岔，评分器才决定哪条继续；Table 2 自评和纯熵都可能退于 greedy，8B PRM 也只在部分基座有优势。分支数不是生成 token、裁判或等墙钟预算。[标准证据与 Ch20 已有覆盖](../_sources/daily-20250401/EVIDENCE.md#entropy-aware-branching-v1标准审阅)，独立通过。

### [EDU-PRM](https://arxiv.org/abs/2503.22233v1)

7,500 是输入问题，另有 723,000 对、682,000 过程 slice 与外部模型成本；同 Bo8 的 71.1 对 71.6 不能隔离熵切分，最难档反向，终答代理不认证当前步的正确性。[标准证据与 Ch31 比差](../_sources/daily-20250401/EVIDENCE.md#edu-prm-v1标准审阅)，仅报告已独立通过。

### [Skip-Vision](https://arxiv.org/pdf/2503.21817v1)

v1 §4.2–4.3 和 Table 4：跳训练 FFN 不等于不把视觉位置供注意力使用；训练后的解码 w/o SK→SK，A100 上 HD 310→250 ms 但 OCRBench 34.5→34.1。原始行 103→90 ms 不抄百分比，token 跳过不证明物理页或生产并发收益。[标准证据](../_sources/daily-20250401/EVIDENCE.md#skip-vision-v1标准审阅)。

### [Local Normalization Distortion](https://arxiv.org/abs/2503.21929v1)

v1 Prop.3.1：固定起点、长度和合法路径支集，逐前缀保留质量的乘积一般不是全路径统一分母；合法不等同分布。单前缀 15 token 的 NLL／熵不是任务效用，全局温度试验受拒绝率限制。[标准证据](../_sources/daily-20250401/EVIDENCE.md#local-normalization-distortion-v1标准审阅)。

### [CoT-VLA](https://arxiv.org/abs/2503.22020v1)

v1 Table 2 实机有反退；Table 3 换入未来真图只是诊断，不能作部署结果。§5 每块 10 个动作时先产 256 图像 token 的受限配置平均约 7 倍减速。保子目标提议、新观测与执行分责。[深入证据](../_sources/daily-20250401/EVIDENCE.md#cot-vla-v1深入审阅)。

### [Seed RLHF Data Scaling](https://arxiv.org/abs/2503.22230v1)

v1 Table 3 Large V2.0，Pre-PPO 与加课程分为 34.0→35.1→35.4，后一步 OOD 反退。大基座复用小基座筛选，不是同成本数据规模律。[标准证据](../_sources/daily-20250401/EVIDENCE.md#seed-rlhf-data-scaling-v1标准审阅)。

### [Self-Rewarding LMs v3](https://arxiv.org/html/2401.10020v3#S3.SS1.SSS1)

Open Assistant EFT judge 评估 531→541，训练 1,630 不变。与另一处 AIFT 541 对不是同人口，表未变不签重跑。[修订差分](../_sources/daily-20250401/EVIDENCE.md#self-rewarding-lms-v3评估人口纠错)。

### [DeltaProduct v3](https://arxiv.org/html/2502.10297v3#A3)

新增 Appendix C 的单层 L40/BF16/B4 编译对照，8192 时 1→4 次 Householder 约 6.0→19.86 ms；不是单 token decode 或整网性能。v2 已有多步更新、单 gate 及长度外推。[修订差分](../_sources/daily-20250401/EVIDENCE.md#deltaproduct-v3新增实测成本)。

### [Inference-Time Pessimism](https://arxiv.org/html/2503.21878v1)

§4 固定覆盖、代理误差和预算的 regret 界，不承诺每次增 N 的实际质量单调；§5 重用了每 prompt 预生成的候选，非部署等墙钟。Ch20 已分离 selector 偏置与统计覆盖。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#inference-time-pessimism-v1深入审阅)。

### [Samsung CMM-H](https://arxiv.org/html/2503.22017v1)

Fig.9 是 CPU LLaMA 3.2 1B 的线程扫点，容量层带宽在四线程已饱和；不是 GPU KV 或端到端 offload 对照。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#samsung-cmm-h-v1标准审阅)。

### [EdgeInfinite](https://arxiv.org/html/2503.22196v1)

v1 的段落记忆少占显存，但 LongBench 单文档 QA 30.05→23.50，无法从综合分或 TTFT 推断保真回读或长生成 TPOT。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#edgeinfinite-v1标准审阅)。

### [Firm or Fickle?](https://arxiv.org/html/2503.22353v1)

先答对再受预设追问的条件人口，不能代替一般首答准确率或新证据纠错。置信度来自固定文本序列 token 概率，不是语义校准。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#firm-or-fickle-v1标准审阅)。

### [Long-Tail Crisis](https://arxiv.org/html/2503.22426v1)

WikiText-103 重切总体 PPL 17.30→15.68，但低频目标 token 往往未受益，且不能把 PQ 相关误差判作唯一原因。[反证与 Books](../_sources/daily-20250401/EVIDENCE.md#long-tail-crisis-v1具名反证深入)。

### [Unicorn](https://arxiv.org/html/2503.22655v1)

§4.2 测试集合的视觉表示均值是批次依赖，不等测试标签泄漏，也不能迁移到单请求；LLM2CLIP 既有视觉预训不从账上消失。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#unicorn-v1深入审阅)。

### [DyCoke v3](https://arxiv.org/html/2411.15024v3)

Table 3 改中心值并新增 ± 项，统计量类型未确认；Appendix D 补少帧质量反侧，E 并非 Flash Attention 同条件收益。[修订差分与 Books](../_sources/daily-20250401/EVIDENCE.md#dycoke-v3误差口径与少帧反侧)。

### [ReWind v2](https://arxiv.org/pdf/2411.15556v2#page=11)

原训练披露仍在 PDF 补充材料。新增 Table 1 的 MSRVTT／MSVD accuracy/score 为 56.9/3.4、69.3/3.8；各有对照准确率更高，主表长视频数字未变。[修订差分与 Books](../_sources/daily-20250401/EVIDENCE.md#rewind-v2补充短视频对照)。

### [RILQ v3](https://arxiv.org/html/2412.01129v3)

Table 10 的 1024×512 校准耗时由 1h 改为 1h37m，PPL 与默认 256×512 的 37m 不变；这不是推理速度。[修订差分与 Books](../_sources/daily-20250401/EVIDENCE.md#rilq-v3校准耗时纠错)。

### [GPU TEE Overheads v2](https://arxiv.org/html/2501.11771v2)

§V-B 新增单 H100 实机对照；约 1.1% 是汇总，不是单项上界。§IV-C 其他拓扑是讨论，多卡仍非实机验证。[修订差分与 Books](../_sources/daily-20250401/EVIDENCE.md#gpu-tee-overheads-v2单设备校验新增)。

### [VADAR v2](https://arxiv.org/html/2502.06787v2)

Table 2 明确 Omni3D 的 50 题子集手验程序并加同人口对照；94.4 是 oracle 表结果，不是全量真实视觉执行结果。[修订差分与 Books](../_sources/daily-20250401/EVIDENCE.md#vadar-v2oracle-人口及对照更正)。

### [REMAC](https://arxiv.org/html/2503.22122v1)

失败动作也可能改变现场，复做前须重新看前置条件；RoboCasa 的一个任务双机时间列更短，但成功率 50%→40%。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#remac-v1标准审阅)。

### [Landscape of Thoughts](https://arxiv.org/html/2503.22165v1)

只采用可见轨迹的后验诊断。作者仓可视化确认用 gold 分色；未取得能将 v1 §4 随机森林测试输入与可视化隔离的同版配置，不断言测试泄漏，也不采性能优势。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#landscape-of-thoughts-v1标准审阅)。

### [WorkTeam](https://arxiv.org/pdf/2503.22473v1)

Tables 1–3：315 个受测工作流，52.7% 是结构与参数精确匹配，去 supervisor 为 49.8%；非真实执行通过率。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#workteam-v1标准审阅)。

### [Make Some Noise](https://arxiv.org/html/2503.22275v1)

只采 Cross 正式 v1 的 0.23 kbps 执行与对照，不把早期原型当本日机制首创。VCTK 重建反退，音频生成没有正式评估。[证据与 Books](../_sources/daily-20250401/EVIDENCE.md#make-some-noise-v1cross-标准审阅)。

## 5. 缺口与下一步

**本窗终态保留项。** RSP 2.1 的旧 PDF 最迟在 04-01 09:30 可公开读取，但仍缺可定位本窗首公开的同期同版公告或等价原证。AutoGLM 沉思只在取得当窗同版任务状态、执行/失败恢复技术正文时重开；百度端到端语音只在取得同版流式条件、对照及成本后重开。Meta/FAIR 是实际历史选编加具名工程原件，不是对不可恢复的独立日目录作验收；Z.ai/ERNIE 的机构入口亦仅上述范围。[原件与停止依据](../_sources/daily-20250401/DISCOVERY.md#机构具名线索)。LSDBench 的当窗存档已经确认评测仓公开可见，若出现同一 artifact 首次开放的官方时间证据，只重开 artifact 事件；Landscape 的 verifier 若补同版无 gold 回路，只重开正面性能资格。这些限制不用于正面证据、Books 或无遗漏断言，仅按具体材料定点重开。

混元受阻：用户明确停查，不重试、不继续追，也不记为零；不用于正面证据或 Books。

## 6. 复核

复核者：本轮独立 Codex（非作者），继承首批及 Niyama 实际写后回执。

结论：通过

[日级独立回执](../_sources/daily-20250401/INDEPENDENT.md#日级验收结论)核对 24 个家族、Niyama 唯一实际 Books 写入、6 项具名排除、2 项非实质替换对照与 7 项分层抽检；无共同错误需扩大复核。来源覆盖限约定主题与所核入口，保留 §5 的明确缺口。V3 格式与一致性另经机器检查，不替代语义复核。
