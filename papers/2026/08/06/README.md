# Daily Research — 2026-08-06

**规范：** V3
**窗口：** 2026-08-05T09:00:00+08:00 ～ 2026-08-06T09:00:00+08:00
**补充窗口：** 2026-08-05 ～ 2026-08-05
**窗口说明：** 按用户 2026-11-21 恢复的既有 Daily 增量补漏任务保留原窗、原候选日期、评分、URL 和有效证据；仅新发现事件按北京时间完整自然日处理。
**冻结候选日期：** [补查前原档案](../_sources/daily-20260806/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:50:03+08:00

## 1. 结论

原窗 arXiv Thursday 公告的宽身份数为 503；经当时题摘语义筛选和独立漏项复核，保留 15 个 Source Family。它们围绕 KV 量化、MoE optimizer state、VLA 闭环、评测、Agent skill、云边 speculation、split inference 与 world-model 训练等真实系统边界聚合。

原验收的 15 项 v1 证据、撤回判断与 Books 处置复用：3 项已有覆盖、1 项仅报告、11 项已完成正文整合。`2608.04765` 后续被 arXiv 标记撤回，不计候选、不支撑 Books。

补充窗经独立验收入选 21 个家族，均为 5～6 分标准审阅；KARAT、TAOT 的相应长期论点已有覆盖，本次未修改 Books。其余只保留各自受测的局部设计。OmniPack 将结构覆盖和交互后的筛选分开，CALVER 用可执行有效性而非答案频次筛多解，ASD 的非零预算则不再承诺与原 greedy 同轨。具名日期和目录限制不计入候选，也不作为覆盖完整证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 原窗结果复用；补窗定核研究合作计划、事故会谈的身份与出处，未定位新的合格研究正文 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 邻接 Jul 28/Aug 10；[Opus 4.1](https://platform.claude.com/docs/en/about-claude/model-deprecations#2026-06-05-claude-opus-41-model) Aug 05 为之前已通知的 API 退役 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 与 [Google Research](https://research.google/pubs/) 日期/主题定点，Aug 05 道德图灵测试不改变系统机制 | 受阻 | 定点查证不等 Google Pubs 可恢复日级历史目录，限制与恢复材料见 §5 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [Muse](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) 版本日期定位，同事件留原日报 | 受阻 | 定点发布正文不代替 Meta 历史研究目录，限制见 §5 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/) 原窗结果复用；Aug 05 线索的 3.8-27B 实际开放日见 [官方公告](https://github.com/QwenLM/Qwen3.8)，Image-3.0 原产品/接口记录不作为补窗新机制 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) / [模型目录](https://deepseek.com/en/transparency/) 限日期和训练/推理主题，补窗未新增具名研究事件 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) / [GitHub](https://github.com/MoonshotAI) 限补窗日期和模型/Agent 研究，未增加原件 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | [Research“全部”列表](https://hunyuan.tencent.com/research) 的原邻接 Jul 21/Aug 11 保留；补窗通过独立发现的 [Buffalo 官方发布记录](https://github.com/Tencent-Hunyuan/Hunyuan3D-Buffalo1.0) 确认一个事件 | 受阻 | 未重新核验补窗 Research 全部目录；独立发布只支持具名事件，不补目录证明 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 的 Jun 16/Aug 14 邻接与[版本入口](https://docs.z.ai/release-notes/new-released)定查，无新原件 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 日期身份定核；SeedRealtime 保留在原 08-05 日报，不再列候选 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 限日期与模型/训练机制，未增加具名原件 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 论文与博客按日期查原始研究，未增加具名原件 | 已检查 | 无 |
| SRC-MINIMAX | [Research / Blog](https://www.minimax.io/blog) 当日前后 Jul 31 H3 / Aug 13 Music 3.0 | 已检查 | 无 |
| SRC-ARXIV | 原 Thursday 公告宽列表 503 身份、15 项结果复用；补窗官方月列表按 12 分类主题导航及具名恢复，停止范围和 [21 项增量日期依据](../_sources/daily-20260806/SUPPLEMENT_20261121.md) 可查 | 受阻 | KernelBrain、MemArena、Speculative Correction 的 DOI 公告界跨日，不能记为本日候选 |
| SRC-OPENREVIEW | 仅定查 MemArena 的精确论文和 NeurIPS 公开日期信号，不扫描会议全站 | 受阻 | 未取得可确认 v1/更早正文公开自然日的原始记录 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2026-08-05) | Aug 05 具名发现回原始论文；推荐网不代替公告日期或机制审阅 | 已检查 | 无 |

原窗没有额外按需触发。补充窗只为 MemArena 触发原日期定点恢复，未发现需要扩大到其他会议/版本的触发，不扫每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NOVA-KV](https://arxiv.org/html/2608.04074v1) | 2026-08-06T08:00:00+08:00 | 从 attention-product distortion 推导 key/value transform，改变 2-bit KV 的误差目标而非只均衡元素方差；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Cost-Aware Multi-Objective Bandits](https://arxiv.org/html/2608.04333v1) | 2026-08-06T08:00:00+08:00 | 将配置评测建模为带异质成本、噪声与 Pareto 目标的预算分配；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MESH](https://arxiv.org/html/2608.04407v1) | 2026-08-06T08:00:00+08:00 | 以受控诊断证明 routed expert 的条件性梯度需要 temporal smoothing，不能直接套 dense stateless Sinkhorn；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Deltoris](https://arxiv.org/html/2608.04428v1) | 2026-08-06T08:00:00+08:00 | 将 VLA 连续输入相似性、bit sparsity、speculation 与专用 accelerator 联合设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件模拟与特定 diffusion VLA 结果不足以改变通用章节结论 |
| [Inference Backend Side-effect](https://arxiv.org/html/2608.04714v1) | 2026-08-06T08:00:00+08:00 | 全交叉实验显示同一模型的 benchmark 结果受 backend、版本和 generation config 影响，纠正“分数只属于权重”的假设；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [LoginTrap](https://arxiv.org/html/2608.04741v1) | 2026-08-06T08:00:00+08:00 | 把 web agent 的 login 从普通页面动作识别为独立认证边界，展示任务无关间接注入可诱导凭据泄露；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Closed-Loop Task-Vector Negation Audit](https://arxiv.org/html/2608.04692v1) | 2026-08-06T08:00:00+08:00 | 证明 VLA skill suppression 与未目标控制能力的 collateral damage 必须在闭环矩阵中共同评估；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Canary Tools](https://arxiv.org/html/2608.04719v1) | 2026-08-06T08:00:00+08:00 | 以六类可控诱饵把“选错工具”拆为可诊断的 reasoning failure；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Skill-Use](https://arxiv.org/html/2608.04828v1) | 2026-08-06T08:00:00+08:00 | 将 skill 能力拆成 Trigger、Compliance 与 Boundary，并以真实文件/沙箱 trajectory 评分；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MemoryCPT](https://arxiv.org/html/2608.04843v1) | 2026-08-06T08:00:00+08:00 | 联合离线构建、在线 retrieval/summarization 与 token 成本优化 Agent memory；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Causal Audit of Relayed KV](https://arxiv.org/html/2608.04893v1) | 2026-08-06T08:00:00+08:00 | 用 mismatched、zero 与 random cache 干预区分“有 cache 效果”和“传递了当前样例私有信息”；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MULTI-AGENT [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [WorldCycle](https://arxiv.org/html/2608.04964v1) | 2026-08-06T08:00:00+08:00 | 以可逆 action cycle 产生无需未来真值的自验证长期一致性信号，改变 world model RL 的 verifier 设计；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [AsymSpec](https://arxiv.org/html/2608.04974v1) | 2026-08-06T08:00:00+08:00 | 在非对称云边网络中分离 acceptance-sufficient uplink、progressive correction 与 confirmed-prefix scheduling；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [RAC](https://arxiv.org/html/2608.04991v1) | 2026-08-06T08:00:00+08:00 | 以历史/同轮/预测 reference 加 residual quantization 压缩 split-inference 边界 activation；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Physics of Multimodal Pretraining](https://arxiv.org/html/2608.05000v1) | 2026-08-06T08:00:00+08:00 | 以合成控制和大规模训练拆分 modality knowledge flow、synergy/competition 与 early/late unification；3 + 3 + 3 = 9 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Hunyuan3D-Buffalo 1.0](https://arxiv.org/html/2608.02711v1) | 2026-08-05 | 3D 编辑监督稀缺时把对象局部定位和未编辑区域保持纳入数据生成及 VLM→DiT 条件，检验能否复用生成/理解数据支持编辑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该 3D 数据与生成接口的定点结果 |
| [ValueFormer](https://arxiv.org/html/2608.02958v1) | 2026-08-05 | 用失败阶段和日志中的人工接管区间训练双头，把进度信号和在线失败检测从同一个终局标签拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单一真机工位，不改控制执行权 |
| [How Should VLAs Use Proprioceptive State?](https://arxiv.org/html/2608.03052v1) | 2026-08-05 | 固定骨干与训练数据，在同一 flow-matching VLA 比较把短本体历史交给动作头还是 VLM，并用槽位匹配隔离时序内容；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟环境的输入选择，不是通用默认 |
| [ParamBench / Probe-Guided Tool Call Arguments](https://arxiv.org/html/2608.03071v1) | 2026-08-05 | 目标工具给定仍有独立的参数正确性瓶颈；用值生成前隐藏态探针分别筛训练样本与重排同一候选池；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单次给定工具评测不是脚本执行或权限保证 |
| [SMOPD](https://arxiv.org/html/2608.03092v1) | 2026-08-05 | 分维度归一也无法在没有组内差异的样本上补出稀疏奖励信号；先训练分奖励教师再合并到同一学生；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限奖励定义与额外教师预算 |
| [TaskPress](https://arxiv.org/html/2608.03276v1) | 2026-08-05 | 用任务级指导而不是单一 query 作为 KV 裁剪条件，前移可复用的 prefill 决策并计入 guide 成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务已知时的压缩分支，不改通用复用契约 |
| [Any-OPD](https://arxiv.org/html/2608.03316v1) | 2026-08-05 | teacher/student 的 VAE 与步表不兼容时，不做逐坐标回归，改用共同外部表征及连续噪声水平对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量图像模型对及偏好指标，不宣称任意蒸馏兼容 |
| [When Truth Is Distributed](https://arxiv.org/html/2608.03421v1) | 2026-08-05 | 把最终共识与证词采纳/证据谱系分开，检验原始错误消息移除后衍生证词是否仍影响群体结论；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控五智能体仿真，非开放治理或安全保证 |
| [Approximate Speculative Decoding](https://arxiv.org/html/2608.03447v1) | 2026-08-05 | 允许有限 greedy 局部失配后，仍可复用在实际提交前缀下与 target 一致的连续后缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评估近似 greedy 工作点，不改变 exact 验收 |
| [CALVER](https://arxiv.org/html/2608.03506v1) | 2026-08-05 | 当任务有多个合法答案，多数票会把正确证据拆散；在同一候选池用适配任务的可执行谓词选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限于结构可得、可解析候选与评分谓词 |
| [ComFuse](https://arxiv.org/html/2608.03537v1) | 2026-08-05 | 以重叠 compute 与依赖密集的 memory 子图替代固定算子类别融合边界，并量出不适用的 attention 负对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：kernel 级适用边界，不能覆盖 tuned attention |
| [KARAT](https://arxiv.org/html/2608.03555v1) | 2026-08-05 | 把 retrieval sparse attention 的索引与历史 KV 计算一起移出 GPU，评估将处理留在数据所在设备的约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-GPU-MEMORY [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [SA-OPD](https://arxiv.org/html/2608.03632v1) | 2026-08-05 | 对固定样本前缀去掉输入再读蒸馏差异，区分输入相关信号与很强但疑似仅反映模板的监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一类蒸馏信号消融，非因果真值标签 |
| [Risk-Aware Policy Optimization](https://arxiv.org/html/2608.03660v1) | 2026-08-05 | 保留旧任务与学新任务分开验；在无旧样本记忆的连续 RFT 中，将更新幅度和训练采样分别校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单一任务序列上的回归诊断 |
| [TAOT](https://arxiv.org/html/2608.03676v1) | 2026-08-05 | 给动态 expert replica 计划加入跨节点通信成本，再把连续负载解修复成可执行离散计划；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-MOE [Ch21](../../../../books/part-02-model/21-moe.md) |
| [GDPevo](https://arxiv.org/html/2608.03764v1) | 2026-08-05 | 冻结同一业务环境内训练和测试任务的规则，测试时重组规则而不是复用已见完整任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成规则测得迁移，不等开放式自进化 |
| [Offline Top-K Logits and Fused Chunked KL](https://arxiv.org/html/2608.03796v1) | 2026-08-05 | 分别把可复用的教师输出移出训练峰值、把 full-vocab logits 的物化改成分块融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定语料可复用的离线蒸馏执行点 |
| [OmniPack](https://arxiv.org/html/2608.03812v1) | 2026-08-05 | 把结构筛选前移至跨模态大序列进入 LLM 前，推迟依 query 的筛选至音视频发生交互后；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部输入与模型的两阶段工作点，不写通用延迟 |
| [MFU as a Proxy for GPU Power](https://arxiv.org/html/2608.03880v1) | 2026-08-05 | 区分算力受限下有用的 MFU 功耗代理与访存受限、分布式等不能使用同一拟合的条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备内、样本内拟合，缺跨机验证 |
| [Logic Before Language](https://arxiv.org/html/2608.03930v1) | 2026-08-05 | 把形式推导而非仅 Dyck/程序训练作为前置课程，在相同自然语言训练段比较技能形成与表示谱；2 + 1 + 2 = 5 | 标准完成 | 仅报告：254M 规模的初始化对照，不宣称全成本收益 |
| [TurnSight](https://arxiv.org/html/2608.04007v1) | 2026-08-05 | 对工具交互用已访问的后续执行状态为整轮做信用分配，并在多步回看方向一致时用其调整 RL 信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限轨迹与评价器，非运行时执行策略 |

## 4. 证据与知识整合

### [Cost-Aware Multi-Objective Bandits](https://arxiv.org/html/2608.04333v1)

论文把每个 LLM configuration 视为成本不同、返回 noisy vector outcome 的 arm，分别求在线 hypervolume-per-cost 与预算内 Pareto set identification。理论和实验不证明给定业务目标可压成唯一 hypervolume。Ch66 已要求质量、成本、延迟在 hard constraints 内作 Pareto comparison，并把 adaptive evaluation 视为实验过程，保持已有覆盖。

### [NOVA-KV](https://arxiv.org/html/2608.04074v1)

§3 从 query statistics 下的 attention-product error 推导非正交 key transform 与 value transform，§4 再落到 fixed-width vector quantization；高分辨率近似和 calibration distribution 是前提。它不证明 2-bit 对任意模型/查询安全。Ch45 已将它作为“按 query-sensitive distortion 分配 bit”的实验分支，保留 full-KV fallback。

### [MESH](https://arxiv.org/html/2608.04407v1)

§3 在 110M MoE 上先复现 memory-efficient Sinkhorn 的质量退化，再把 routed expert matrix 定位为主要失败点；§4～§5 的 ablation 显示 matrix normalization 前的 temporal smoothing 是核心，full coordinate-wise AdamW state 并非唯一方法。规模很小，不能宣称替代 AdamW。拟在 Ch28 optimizer-state 段加入：conditional expert gradient 的生命周期不同于 dense matrix；减状态时至少保留跨 step 的一阶时间信号，并以 dense/AdamW 作为稳定 fallback。

### [Deltoris](https://arxiv.org/html/2608.04428v1)

§4～§6 将 temporal-aware bit sparsity、跨控制步 speculative loading 与 bit-serial PE 协同；报告的 34.2×/6.1× 依赖作者 accelerator model、VLA、精度和控制频率。它证明一个共同设计点，而非通用 runtime 规则；现有 Ch26/Ch49 已覆盖 freshness、speculation 与硬件耦合，保留日报即可。

### [Inference Backend Side-effect](https://arxiv.org/html/2608.04714v1)

§3 采用 3 模型 × 5 backend × 6 benchmark × 4 generation mode 全交叉，分开 backend、defaults 与 sampling noise；即使 greedy 也出现结构性差异。该结果只属于披露版本，不能说明任一 backend 更正确。拟在 Ch66 run identity 中将 backend name/version、tokenizer、generation defaults 与 deterministic kernel 一并冻结；“同权重”不再足以比较分数。

### [LoginTrap](https://arxiv.org/html/2608.04741v1)

§2.4 威胁模型允许攻击者控制页面上下文和诱导的登录流但不知道任务/agent internals，§3 fuzzing 生成 page-specific injection；实验的 86% 仅限所测 agent/defense。拟在 Ch72 web-agent trust boundary 中加入：authentication 是 effect-capability escalation，网页文本不能自行声明 login prerequisite；凭据填充需由可信 UI/identity broker 和用户授权，而非模型依据页面内容提交。

### [Closed-Loop Task-Vector Negation Audit](https://arxiv.org/html/2608.04692v1)

正文对目标 skill suppression、其余 skill survival 与多 skill composition 做完整闭环矩阵，并展示平均 cosine 或单层定位不能预测 collateral damage。结果随 suite、架构与系数变化，不能证明 weight subtraction 等于删除知识。Ch66 应要求模型编辑同时报告 target effect、control survival、跨架构外推与 relearning；只测目标下降不足以授权发布。

### [Canary Tools](https://arxiv.org/html/2608.04719v1)

方法在真实 tool set 中植入 semantic decoy、parameter trap、capability mirage、prerequisite blindness、temporal decoy 与 granularity trap，并用独立 judge/第二 judge 验证 outcome。8 个模型上的结果不构成通用安全等级。Ch66 应把 tool-selection failure 从单一 success rate 拆成可控 probe profile；canary 只能诊断 reasoning weakness，不能进入 production tool authority。

### [Skill-Use](https://arxiv.org/html/2608.04828v1)

benchmark 在 progressive disclosure 下分别测 agent 是否主动触发 skill、是否遵守 procedure、是否避免越界，并用真实文件、隔离沙箱与 trajectory rubric 验证。79 个 skills/177 个任务不覆盖所有生态。Ch66 应明确“skill 存在”不等于“被正确使用”：Trigger、Compliance、Boundary 要独立报告，outcome success 不能掩盖违规路径。

### [MemoryCPT](https://arxiv.org/html/2608.04843v1)

系统联合 query-agnostic memory construction、query-aware retrieval/summarization 与 cost-aware reward，说明 memory quality 与上下文成本应共同评测。其结果依赖教师、价格与数据。Ch77 已把 construction、retrieval、compression、token budget 与 evidence preservation 分开，保持已有覆盖。

### [Causal Audit of Relayed KV](https://arxiv.org/html/2608.04893v1)

§3 将 cache 替换为 deranged、zero、moment-matched random，并区分 receiver 是否需要 sender 私有信息；§4～§5 显示大 cache effect 有时几乎没有 pairing effect。拟在 Ch82 communication evidence 后加入：latent communication 的因果验收必须用 mismatched-example intervention，单纯 zero ablation 只证明 receiver 使用了某种 cache，不证明传递了正确 teammate state。

### [WorldCycle](https://arxiv.org/html/2608.04964v1)

Method 将 action sequence 与 inverse 组成 closed cycle，以 spatial closure 和 repeated-cycle temporal consistency 奖励训练；CycleBench 与实验只支持可逆、可表达的动作结构，不能把像素回归等同物理正确。拟在 Ch25 world-model verification 段加入：无未来真值时可从 known invariants 构造 self-verifiable loop，但不可逆动作、非对称动力学和隐藏状态必须退出该 reward contract。

### [AsymSpec](https://arxiv.org/html/2608.04974v1)

协议在常见接受路径只上传足够的候选信息，拒绝时由 downlink 渐进补充 residual distribution，并以 total-variation certificate 决定 top-k 是否足够；confirmed-prefix frontier 只调度独立有效请求。28.03× 属于作者网络与 pair。Ch48 应将网络消息也纳入 exact verification：证书失败必须逐级升级直至完整分布，不能 optimistic same-request runahead。

### [RAC](https://arxiv.org/html/2608.04991v1)

split inference 在本地—云—本地边界反复传 activation；RAC 以 exact-token 历史 span、同轮已重建状态和 causal predictor 建 reference，再编码对齐 residual，并由 sender 以 wire format 重建以保持下一轮同步。作者结果限 3 模型与 9 个链路 pair。Ch55 应把 boundary activation identity、reference revision、校准与 quality gate 纳入传输合同；reference miss 回退原始 activation。

### [Physics of Multimodal Pretraining](https://arxiv.org/html/2608.05000v1)

§3 的合成控制拆分跨模态 transfer，§4 比较 synergy/competition，后续 early-unification 与 13.5B MoE/2T token 验证提供规模证据。作者“5% compute”配方依赖其数据、tokenizer 与目标，不能外推。拟在 Ch23 shared space 段加入：shared attention/normalization 与 modality-specific FFN 是 capacity-sharing 分支；晚融合会产生 vision laziness，但早融合也带来目标竞争，选择取决于数据复杂度和模态预算。

以下为新增事件的 exact-v1 证据；不从后来的摘要和版本补写首版。日期来源见[补查记录与 DOI 字段](../_sources/daily-20260806/SUPPLEMENT_20261121.md#arxiv-公开日期原始字段)。下面均未重新运行实现或复现性能。

### [Hunyuan3D-Buffalo 1.0](https://arxiv.org/html/2608.02711v1)

§3.1、§3.4、§4 与 §5 表 5–6、图 10：编辑数据生成先确定局部可改范围，原对象条件和文本引导 DiT 保留其他区域；报告混合 corpus 的构建与编辑对照。数量变体、偏好评价和单一概念例支持受限数据复用，未解耦所有模块、训练预算与几何质量。只记作者 8 月 5 日 paper/project release，不把跨日 DOI 界当作 arXiv 公告，也不把后续版本或代码当首版结果。

### [ValueFormer](https://arxiv.org/html/2608.02958v1)

§III–VI、表 II、§VIII：阶段标签允许失败滚动先前进、再衰减；干净段仍可产生平滑进度。人工接管训练数据只增强检测头，人工核验集负责独立验证。真机夹馅任务少量试次的成功率差不可靠，不把更敏感的检测当可迁移的策略改进，也不把人工接管日志当失败真值。后续摘要的修订数字未回填。

### [How Should VLAs Use Proprioceptive State?](https://arxiv.org/html/2608.03052v1)

§4.2–5.2 表 1–2、图 3、附录 A/B：匹配重复当前帧的槽位控制区分真实时间变化和更多输入容量；组合任务上单帧注入 VLM 较有利，短历史注入动作头时观察到反转。不同接口改动的可训参数不全相等，长原始历史会退步。无真机或触觉/力状态验证，不把 8 帧视为通用窗口。

### [ParamBench / Probe-Guided Tool Call Arguments](https://arxiv.org/html/2608.03071v1)

§3–4、§6 表 2–3 / 附录 D：固定目标工具、参数 schema、先前调用上下文；探针只读生成值前的隐藏态。验证范围是逐调用转换、冻结样本与候选对照，不是自动完成整段工作流；标注样本和多采样都有成本。字面 exact match 可因合法替代参数偏低，不能当参数执行或授权正确性。

### [SMOPD](https://arxiv.org/html/2608.03092v1)

§3、§4 表 1–4：同一组稀疏二值奖励仅在样本有分歧时提供信号，分别加权训练教师后，以学生 on-policy 候选做多教师蒸馏，并保留任务目标。对照为 GDPO 与任务 anchor/蒸馏选择的消融；工具格式/准确率和两个评价器定义的冲突构成有限用例，没有同总计算预算或外推任意奖励的依据。

### [TaskPress](https://arxiv.org/html/2608.03276v1)

§3、§4.1–4.2 表 1–7：把 task guide 当 meta-query，并用 KV 量化尺度发现 value 异常值；在 LongBench/RULER 的受测任务中按裁剪比例比较 query-aware/量化基线，另量 prefill、decode 和多 query E2E。从匹配任务重复查询可获益不等于新任务安全，guide 构造成本、任务漂移和一次性查询都要另计。

### [Any-OPD](https://arxiv.org/html/2608.03316v1)

§3.2–3.4、§4 表 1/3、图 5：teacher 作为采样器；离线 anchoring 由 student VAE 重编码，on-policy 阶段仅在冻结 DINOv2 比较解码输出。FLUX.1-dev→SD3.5-Medium 中 latent MSE 崩溃，LPIPS 后退，DINOv2 全局表征在受测训练中较稳定。第二教师仍是同一 student，偏好指标与不同默认推理步数不能证明等算力、几何保真或通用接口。

### [When Truth Is Distributed](https://arxiv.org/html/2608.03421v1)

v1 的 Experimental Conditions、Main Results、附录 C.3–C.4：五个角色持有拼合才足够的局部观察，配对比较全可信基线与输入证据不可靠条件；消息来源移除后的回合仍可观察下游采纳。观察员压低错误共识不等提高真实答案回收。只支持该受控任务中追踪证据来源与下游传递的评估设计，不据此断言开放 agent 的失效率或自动防御能力。

### [Approximate Speculative Decoding](https://arxiv.org/html/2608.03447v1)

v1 方法、实验表 1–3：以本地 logit 损失、每块异常数和每请求累计预算限制首次不一致后是否继续，零预算回到严格 greedy；近似输出是另一条轨迹。固定输出工作量吞吐与自然 EOS 下正确率分开比较；同 draft/target 的有限 Qwen3、DeepSeek 配置有任务相关退步。局部 logit 界不等语义、正确率或随机采样分布约束。

### [CALVER](https://arxiv.org/html/2608.03506v1)

Method、Experiments、附录表 3–8 的 frozen-pool 对照：typed trace 以 graph validity 选择，比较 exact plurality、集合投票、无谓词结构对照、PRM、LLM judge；无谓词对照失去增益。126 题 CLEAR 子集的 checker 和评分共享谓词，不把它当外部独立验收；另有从文本推图和独立核验条件。候选覆盖上限与图错误、不可解析输出仍限制收益。

### [ComFuse](https://arxiv.org/html/2608.03537v1)

§III–VI、图 9–11、§VII：stage-stream 让 matrix compute 与可并行的 memory 子图重叠，另处理连续 GEMM；对照 TorchInductor 的 post-norm 场景与 FlashAttention 匹配场景。自注意力的 compute/softmax 不平衡时作者路径落后专用 kernel。只采用图形与算子负载边界，不把合成图或延迟结果写成模型全栈提速。

### [KARAT](https://arxiv.org/html/2608.03555v1)

§II–IV / 表 II、V–VI、图 11：GPU 承担投影/MoE，近存设备持有历史 KV 与 index，执行读取二者的操作；固定 dense/GEMV 优化器的假设不覆盖变动的 retrieval index，故用通用 near-memory compute，再用微批重叠和按上下文重平衡。三种模型的 agent trace/SLO 下模拟吞吐/TDP，不是现货 PNM 或整卡实测。Ch54 已写下推注意力只交换当前 Q/K/V 与结果而非回拉历史页、全量近存状态仍随长度增长；未找到 08-05 日报条目，书稿历史备注不当作日报重复。

### [SA-OPD](https://arxiv.org/html/2608.03632v1)

§3、§4 表 1–5：去提示保响应 prefix 的反事实近似与高 divergence 联合过滤；对照有随机、只按 divergence 等样本量的过滤。受测视觉理解、视觉和文本推理的局部改进支持筛选依据，不证明去掉 prompt 的分布仍等同训练世界，也不能判每个被过滤 token 错。额外 teacher/student 评分与阈值选择需计费。

### [Risk-Aware Policy Optimization](https://arxiv.org/html/2608.03660v1)

方法与 Experiments 表 1–2：用 rollout reliability/局部敏感度调整更新，并重分配风险桶，按阶段测历史任务掉分与新任务指标。RLOO/GRPO 在 MLLM-CL 固定任务序列的后段会退；消融分离两类控制但不证明在其他任务顺序、模型或所有 RFT 下都减忘，风险分数不等真实改善。

### [TAOT](https://arxiv.org/html/2608.03676v1)

Method、Experiments 图 2 / 表 1–2：拓扑代价约束副本选择，整数匹配后安排 token，guest 权重传输可与 home 计算重叠。Qwen3-30B-A3B、4×8 A800、TP4/PP2/EP16 配对检查的是 warm-up 后 10 个 iteration 的 forward+backward，不是全作业时间；不外推迁移生命周期。Ch21 已将路由拥有 token→expert 与 placement 按容量、拓扑、离散修复和 epoch 控制分开。

### [GDPevo](https://arxiv.org/html/2608.03764v1)

§3–4 表 1 / 附录 C：在同环境为训练任务分配原子规则子集、测试重新组合，经规则式 grader 审计。受测四种 harness/model 及监督比较能区分持久技能的局部迁移；构造组本身经预筛，oracle 也是模型模拟，不是人类上界。一次生成技能摊销依赖给定复用任务数，不把增益写成通用持续学习能力。

### [Offline Top-K Logits and Fused Chunked KL](https://arxiv.org/html/2608.03796v1)

§3–5 / 图 2–3、附录 A：固定 SmolTalk 与 H200、8K 日志比较 online dense 与缓存 top-100；再固定 offline objective 比较 dense、仅 forward chunk、fused chunk。相近训练损失不是完整分布/生成质量等价，缓存预计算、存储和偏移数据不能免账。4K–256K synthetic output-head sweep 只隔离 KL 内存规模，不是长上下文训练证明。

### [OmniPack](https://arxiv.org/html/2608.03812v1)

§3.2–3.4、§4 表 1–7 / 附录 D：同最终保留率对照中，先保时间/模态覆盖和同类合并，再做由文本引导的内层筛选；层间替换消融支持阶段互补。H20、Qwen2.5-Omni-3B/7B、MiniCPM-o-2.6 的五项理解基准；作者 FLOPs 只计算指定 Transformer 模块，除外 encoder/projector、文本、selection 和输出头，不等完整推理耗时或 SLO。

### [MFU as a Proxy for GPU Power](https://arxiv.org/html/2608.03880v1)

§II–V / 图 1–4：六种 GPU 的近 3000 次单卡训练测量，以设备、dtype、batch 分层后看训练功耗的 MFU 回归；同一设备单斜率在 batch 1 的访存受限样本偏差显著。约 10%→1% 是样本内拟合 MAPE 对比，非跨配置预测误差；通信、空闲与推理调度/TTFT 未覆盖。

### [Logic Before Language](https://arxiv.org/html/2608.03930v1)

§2–5 / 图 3、附录 F–G：相同约 254M 架构、FineWeb-Edu 语言段与优化配置，替换不同符号课程并重置词嵌入/语言头；对照不只比较最终分数，还跟踪 checkpoint 上的 skill/spectrum 与剪枝结果。100B 语言段每个条件仅一运行，短 10B 才有三 seed；不认定符号课程更省总算力或低秩原因已证。

### [TurnSight](https://arxiv.org/html/2608.04007v1)

方法、实验表 1–2 和图 4：从同一 on-policy 执行产生多个 lookahead teacher 视图，按整轮聚合以减少 token 信号方向冲突，组内归一后缩放原 advantage 而不反转其方向。匹配基线和去模块消融的结果限三 benchmark 与两 backbone；额外多视图开销仍需计，用过去 rollout 的 hindsight 不能运行时使用未来信息。

## 5. 缺口与下一步

本窗可执行审核已完成。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；各自的定点重开条件如下：

- [KernelBrain](https://arxiv.org/abs/2608.02611)、[MemArena](https://arxiv.org/abs/2608.02613)、[Speculative Correction](https://arxiv.org/abs/2608.02625)：唯一 v1 提交使最早允许日分别落在 5 月或 7 月，最迟 DOI 界是北京时间 Aug 05；候选应先确认公开日。题摘显示预算式 kernel 筛选、端侧记忆/权限评价、扩散全局修正各有可核机制，不因日期缺失作贡献排除。已针对确切题名查询作者/正文日期；MemArena 的[作者项目](https://github.com/dereksodo/MemArena-Bench)与[匿名期项目](https://github.com/memarena2026/MemArena-NeurIPS2026-anon)显示材料身份，不证明首次公开自然日；其余找不到具名当日官方公告。接受能关联精确 v1 的日公告或带日期/时区且确实提供当时正文的作者/出版机构记录后，在本节按三个 ID 定点重开；不从 arXiv `Updated`、DOI `created`、索引或 ID 邻近造日期。
- Google Research Publications 与 Meta Research 历史目录：本日目标主题仅有日期与原件的定点命中，不把年级或当期导航重解释为 8 月 5 日的日级目录。可接受对应时段的官方日级目录、官方存档或具名精确原件及时间，定点重开该片。
- 腾讯混元官方 Research：保留原研究目录记录与独立确认的 Buffalo 事件，不把它外推到目录的完整覆盖，也不重试此前停止的会话。可接受用户提供的该窗公开目录日期证据或官方历史快照，仅重开本行；不把该访问限制描述成材料或站点违规。

## 6. 复核

原窗复核者：独立复核智能体（2026-09-07），结论：通过。

复核纠正 7 项 false negative。以 503 个 official-announcement identity 为分母逐题摘重筛；当前 15 项有效候选均复核 exact-v1、withdrawal、评分、证据边界与 owner。3 项已有覆盖真实，1 项仅报告边界合理，11 项长期机制均位于 canonical owner 的正文区；`2608.04765` 后续撤回的清理已完成。

复核者：root（独立于补窗作者 `aug06_author`）
结论：通过

原 15 个候选行和证据块逐字保留。核对补窗 21 项 exact-v1 的必要方法与对照、候选地域/任务的结论边界、合规日期和已有条目去重；本次未把 5～6 分设为全文复读或书稿必写。独立复算登记导航边界，按主题与目录抽检排除与空窗声明，并将两处缺历史日级目录的源改为受限，不替其保证覆盖。核对 Ch54 的索引/注意力下推与 Ch21 的拓扑 placement 正文，已有覆盖。详见[独立终审](../_sources/daily-20260806/SUPPLEMENT_20261121.md#独立终审)。
