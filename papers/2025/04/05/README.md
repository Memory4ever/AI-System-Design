# Daily Research — 2025-04-05

**规范：** V3

**窗口：** 2025-04-04 ～ 2025-04-04

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T16:21:24+08:00

## 1. 结论

北京 04-04 的官方 CS 原榜为 405 New、46 Cross、274 Replacement，不是候选数。本窗 13 项证据与 Books 判断已独立复核，其中三项为不重复评分的重要更新。ZClip 整合至 Ch28 且写后复核通过，MegaScale-Infer、GPTQv2 已有覆盖，其余仅报告。APHQ-ViT 原排除已纠正，只收本窗论文相对 3 月公开代码的新增实验，不重复记机制首发。OpenAI Research 历史目录已恢复；MiLo 首公开及指定历史来源缺口保留，不计为正面覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [04-13 Research 原档](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)九张真卡，BrowseComp 04-10 与 PaperBench 04-02 紧邻且两篇官文同日标；[News RSS](../_sources/daily-20250405/DISCOVERY.md#官方来源的第一个停点)以 04-02/04-07 夹窗 | 已检查 | 两个已检入口未见当窗材料；PaperBench 的 04-04 UTC 字段是图像资产，不是正文修订；不外推未列官发 |
| SRC-ANTHROPIC | [04-06 历史 Research](https://web.archive.org/web/20250406110159id_/https://www.anthropic.com/research) 的顶部 Research 发布字段为北京 04-03 22:32 | 已检查 | 限这个历史 Research 列表；04-04 页设置更新非研究发布 |
| SRC-GOOGLE-AI | [DeepMind 04-05 历史 Blog 与 Google Research 4 月列表](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查) | 已检查 | 历史 Blog 首卡 04-02；Research 04-08/04-03 邻接，限所读两入口 |
| SRC-META-AI | [Meta Blog p5](https://ai.meta.com/blog/?page=5) 的 04-02 Tavus 与 04-05 Llama 4 官卡 | 已检查 | 不假设严格排序，按当页卡与原官发判断；界外卡不纳入 |
| SRC-QWEN | [旧版官网 Blog p2/p3](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查)相邻卡 04-29 Qwen3/03-28 QVQ-Max | 已检查 | 仅官 Blog 邻域 |
| SRC-DEEPSEEK | [官方 API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24)的 05-28 R1、03-24 V3 夹窗；[具名 GRM 作者稿](../_sources/daily-20250405/FOLLOWUP.md#奖励模型具名补检) | 已检查 | GRM 按本窗 arXiv 公告算同一项，不当 API 或权重发布；日志不覆盖全仓 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 04-07 价格通知、03-03 Muon 相邻 | 已检查 | 限 Blog，不推断全部官网或仓库 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复授权后重开 |
| SRC-ZAI | [官方 Research 近邻](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查)落到 2026，About 只给月份 | 受阻 | 日级列表仍未恢复，不作零命中结论 |
| SRC-BYTEDANCE-SEED | [04-27 历史 Research](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)的相邻字段为 04-10 Seed-Thinking、04-03 Multi-SWE-bench | 已检查 | 限该历史目录；MegaScale-Infer 的本窗 arXiv 公告单独核 |
| SRC-BAIDU-ERNIE | [中文 Blog 06-30 历史响应与千帆具名后界](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查) | 受阻 | 目录不夹窗；04-25 服务更新不填补 |
| SRC-XIAOMI-MIMO | [首代官仓、模型卡对象及官方开源大事记](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查) | 已检查 | 两个建档分别为 04-26 与北京 04-30；只判这两个对象，不把建档时刻作首发或全站覆盖 |
| SRC-MINIMAX | [历史 News 六卡、历史 Research 恢复与现行中文 Research](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查) | 受阻 | News 的 04-02 Speech-02、04-14 MCP 可证；历史 Research 跨到 2026，中文现行目录不代历史当日 |
| SRC-ARXIV | [04-04 原榜](../_sources/daily-20250405/DISCOVERY.md#原始公告)的 [New/Cross 主题检查、分层排除与 Replacement 具名差分停止](../_sources/daily-20250405/FOLLOWUP.md#原榜有界停止) | 已检查 | 只查声明主题和具体线索，非 725 项逐审；仅回点 #260，#329 的首公开仍隔离 |
| SRC-OPENREVIEW | [TiC-LM Workshop 正文](../_sources/daily-20250405/FOLLOWUP.md#三项当窗实质更新)、[MiLo 同题论坛](../_sources/daily-20250405/FOLLOWUP.md#milo-日期隔离) | 受阻 | TiC-LM 可读且差分已核；MiLo 必要日期未恢复，验证即停；GPTQv2 的 ICML 同族另外由公开正式稿确认 |
| SRC-MLSYS | [MiLo 具名正式稿](https://proceedings.mlsys.org/paper_files/paper/2025/hash/9032e5c9ec394ce768a2fa9bdc56af6c-Abstract-Conference.html)与[会议同题记录](../_sources/daily-20250405/FOLLOWUP.md#milo-日期隔离) | 已检查 | 仅确认正式身份/收录，不支持原稿首公开早晚 |
| 表外：[ICML 2025（PMLR）](https://proceedings.mlr.press/v267/li25dn.html) | GPTAQ 正式稿与原榜 GPTQv2 的同作者、同核心声明 | 已检查 | 仅具名同族更名；2025 年 7 月会议不替代当窗 exact v1 或证明更早公开 |
| 表外：[CVPR 2025（CVF）](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_APHQ-ViT_Post-Training_Quantization_with_Average_Perturbation_Hessian_Based_Reconstruction_for_CVPR_2025_paper.html) | APHQ-ViT 具名正式稿与本窗 v1 同族 | 已检查 | 06 月会议及 02 月录取都不是本窗论文公告依据 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PIM-LLM](https://arxiv.org/abs/2504.01994v1) | 2025-04-04 | 区分投影与注意力的精度需求后映射到不同算阵；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RRAM 模拟条件与相对数字阵列的转折，不外推实硅或生产部署 |
| [MegaScale-Infer](https://arxiv.org/abs/2504.02263v1) | 2025-04-04 | 同层拆分 Attention/FFN 并用微批交换控制层内通信与专家资源；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 §从 P/D 到 P/D/A/F](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)，保小批/网络反侧和单独核算新增交接 |
| [ViLaMP](https://arxiv.org/abs/2504.02438v1) | 2025-04-04 | 先按 query 相关性与已选帧冗余选关键帧，非关键帧汇聚 patch；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已有面向 query 的分层时间表示；保高低粒度与显存/时延反侧 |
| [ZClip](https://arxiv.org/abs/2504.02507v1) | 2025-04-04 | 用近期梯度统计替代固定阈值来决定异常裁剪；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 §Gradient Clipping 的正确边界与顺序](../../../../books/part-04-training-system/28-pretraining.md#gradient-clipping-的正确边界与顺序)，仅反馈时钟差额局部深入，实际写后复核通过 |
| [TiC-LM arXiv v1](https://arxiv.org/abs/2504.02107v1) | 2025-04-04 | 同族重要修订：440B 持续训练与七次时序重训的累计预算对照；不重复评分 | 深入完成 | 仅报告：不重算已公开回放方法，不把累计成本对照写成单次同预算重训 |
| [Mixture of Attentions v2](https://arxiv.org/abs/2410.03804v2) | 2025-04-04 | 重要修订：新增模型、连续批处理和生成质量对照；不重复评分 | 深入完成 | 仅报告：Ch48 已分草稿复用的收益、成本与 target 提交权 |
| [Dynamic Input Pruning v2](https://arxiv.org/abs/2412.01380v2) | 2025-04-04 | 重要修订：加多任务质量对照、明确端侧模拟基线；不重复评分 | 深入完成 | 仅报告：只补质量反侧，不把缓存权重剪枝或模拟加速重算新机制 |
| [DeepSeek-GRM](https://arxiv.org/html/2504.02495v1) | 2025-04-04 | 学习生成判据与评论，再用另一个标量 RM 筛采样后汇总；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同样样本数但非同计算预算的历史对照，Ch31 已分最终排序与理由的权限 |
| [APHQ-ViT](https://arxiv.org/html/2504.02508v1) | 2025-04-04 | 论文新增 ReLU 重构后再 PTQ 的受控消融与在线/离线成本分账，机制此前已有公开代码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ViT 证据限条件、执行位宽与硬件；不改变 Ch49 校准及后端验收门槛 |
| [ReDRAW](https://arxiv.org/html/2504.02252v1) | 2025-04-04 | 冻结源模型，按目标域观察在 latent 转移 logits 上拟合残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保小数据动态适配的历史反侧，不改 Ch25 表征、转移与真实闭环的分工 |
| [MAYE：VLM RL Scaling](https://arxiv.org/html/2504.02587v1) | 2025-04-04 | 将训练时的长度、反思词和条件正确率同持出、基座对照分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch33 已说明反思词/长度不代任务正确性，留下视觉数学受限测量 |
| [GPTQv2](https://arxiv.org/pdf/2504.02692v1) | 2025-04-04 | 让量化路径输入追原精度线性输出，补偿已累积的上游误差；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 §校准人口与重构目标不能互相代替](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)，保不同目标与离线制备费用 |
| [Unified World Models](https://arxiv.org/html/2504.02792v1) | 2025-04-04 | 动作和下个观察各设去噪时钟，无动作视频用噪声占位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 已分共享网络的双时钟和消费者权限，保视频混训历史证据 |

## 4. 证据与知识整合

### [PIM-LLM](https://arxiv.org/abs/2504.01994v1)

v1 §§III–IV/Figs. 3、5–7：低位投影权重驻留在 RRAM，ADC/DAC 和 LPDDR 交接另付，数字阵列执行较高精度的注意力 MatMul。45nm 32×32 INT8 数字阵列是综合，PIM 是 MNSIM，均非实芯。OPT-6.7B 的相对数字 TPU 速率在上下文 128→4096 时由 79.2× 缩为 5.71×，后者数字阵列占估计延迟 >97%；短输入小模型还有能效反侧。只保仿真工作点，不证明质量等价、芯片性能或部署 SLO。[证据](../_sources/daily-20250405/REVIEW.md)。

### [MegaScale-Infer](https://arxiv.org/abs/2504.02263v1)

精确 v1 PDF §§3–5：decode 每个 MoE 层交换两次激活/结果，KV 留 Attention 端，其他微批重叠等待，不把同一微批的依赖消掉。M2N 仍需就绪/完成、CPU 控制和接收缓冲。§7.1–7.4 中 BF16、80GB Ampere、TPOT 目标 150ms 的 DBRX 对照，Attention DP 约 8 后继续加副本，瓶颈移到专家且 per-GPU 吞吐下降；固定微批大小改变微批数亦不固定在途量。异构实验的购置价格分母不是 TCO。`INFER-PD-DISAGGREGATION` [Ch55 A/F 条件切分](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)已分每层活化交接、两池不同粒度、归并和小批/网络回退。[证据](../_sources/daily-20250405/REVIEW.md)。

### [ViLaMP](https://arxiv.org/abs/2504.02438v1)

v1 §§4.1–4.3：按 query 相关性排序后去已选帧冗余；每个非关键帧用 patch 加权汇聚为一个 token、另投影并原时序拼接。数值位宽未变。§5.3 的 10K 帧是 VideoNIAH 单 A100 作者可运行点；附 B.1/Table 3 在 8192 帧相对 VideoChat-Flash 为 45,819 vs 92,034 MB，却是 3374 vs 2730 ms TTFT。仅报告：Ch23 已分多粒度时间表示和证据可回读，不能用显存降低替 TTFT 或时间理解。[证据](../_sources/daily-20250405/REVIEW.md)。

### [ZClip](https://arxiv.org/abs/2504.02507v1)

v1 §2.3/Algorithm 1 先用旧均值/方差判本步尖峰，径向缩放，最后以修正范数更新 EMA；正文式 (4)–(6) 的字面顺序不同，未核代码。1B LLaMA、50B tokens、32 H100 的 Table 3，同 `1e-3` 时 AutoClip 与 ZClip 都是零观测尖峰；Table 2/Fig. 5 在 `5e-3` 时 ZClip 和固定阈都发散，`7e-4` 的 WinoGrande 仍可退。[Ch28 裁剪段](../../../../books/part-04-training-system/28-pretraining.md#gradient-clipping-的正确边界与顺序)已按 PRE 写入伪码限定的反馈时钟，正文标记 `SF-2025-ARXIV-2504-02507`；实际两侧、根因与原时钟路径均经[独立 POST](../_sources/daily-20250405/INDEPENDENT.md#zclip-实际写后通过)确认。

### [TiC-LM arXiv v1](https://arxiv.org/abs/2504.02107v1)

2024 早稿已有 AR 与旧数据回放、3B/220B 和一次全时期 Oracle。v1 §§5–6/Table 2 增 440B 与按时钟训练的七个 Oracle，后者共 1.16T tokens。440B、固定半数回放加 AR 在 TiC-CC 多项接近累计重训，不是每月份同 token 数都持平；域内/向前的反侧与旧内容保留仍冲突，且未计长期保存与重放费用。保成本分母的变化，不改早稿归属。[差分](../_sources/daily-20250405/FOLLOWUP.md#三项当窗实质更新)。

### [Mixture of Attentions v2](https://arxiv.org/abs/2410.03804v2)

旧版已借冻结末层/KV 改善草稿。本次附 A.4/Table 9 增 Qwen2.5-3B、SpecBench、同为 80M 可训练参数的对照：相对 EAGLE-2 为 1.80× vs 1.66×，接受长 3.90 vs 3.31，但新对照行 `TLI=0` 不借末层。连续批处理另未开 tree；greedy 质量表并非逐项相同，不授精确等价或离线目标验证。Ch48 已区分草稿成本、目标核验和提交权。[差分](../_sources/daily-20250405/FOLLOWUP.md#三项当窗实质更新)。

### [Dynamic Input Pruning v2](https://arxiv.org/abs/2412.01380v2)

旧版已有 DIP 和缓存感知权重剪枝。v2 附录 Table 5 在 Phi-3-Medium、50% MLP sparsity 的 DIP 对 dense 中，BoolQ 88.69 vs 88.53、MMLU-Pro 48.01 vs 52.69。不能用 WikiText PPL 代任务质量，更不能把 DIP 行当 DIP-CA 全面测试。§6 速率对照是 INT4、LFU 和读档带宽模拟，对从 Flash 读取的 dense 基线且不计 NPU 时间，不当手机实测。Ch54 已分读取收益和设备总成本，仅存新增反侧。[差分](../_sources/daily-20250405/FOLLOWUP.md#三项当窗实质更新)。

### [DeepSeek-GRM](https://arxiv.org/html/2504.02495v1)

v1 §§3–5：最终分数/赢家训练生成判据与评论的 RM，二级标量 RM 仍用同一结果标签，给所有样本打分后只汇总靠前的子集，不单独验证理由。Gemma-2-27B、温度 0.5、同 Voting@32，直接汇总 71.0、二级筛取 16 票后 72.8；PPE Correctness 63.2 仍低于标量基线 66.7。同样本数不等同前向成本，合计判据也不等真值。只保此费用与质量对照。[证据](../_sources/daily-20250405/FOLLOWUP.md#奖励模型具名补检)。

### [APHQ-ViT](https://arxiv.org/html/2504.02508v1)

New #260 是本窗 exact v1 论文公告；3 月作者仓已公开同机制和部分质量点，不重记机制首发。v1 §§3.2–3.3 保原浮点 GELU MLP 输出作参照，换 ReLU、按平均扰动曲率重构后再 PTQ，不是直接替换或算子等价。Table 3 的 ImageNet W3A3 只验 APH 后加 MR：ViT-S 59.11→63.17；独立浮点 MR 仍有 DeiT-T 退步。Table 6 的 i5-12400F 上 63.89→58.40 ms 是 DeiT-S 的 W8A8 同位宽对照，不是 W3A3 推理；Table 7 的 W3A3 离线制备从 47→62 min。只保论文新增受控对照与成本边界，不修改 Ch49。[公告、早仓和必要证据](../_sources/daily-20250405/FOLLOWUP.md#aphq-vit-排除纠正与公开事件)。

### [ReDRAW](https://arxiv.org/html/2504.02252v1)

v1 §4.2/Eqs. (15)–(20) 以冻结编码器读出的目标域 latent 分布为参照，拟合源转移 logits 的残差；actor/critic 消费修正后的想象转移，不是直接校正像素。四组 DMC 保奖励/终止逻辑，目标标准档 40K 决策步；§5.1.3 缩至 10K 的 Cup Catch 仍可能过拟合，随机目标轨迹不足。另一 10K 实步结果仅是 Duckiebot 单车道。模拟、采集与适配训练付费，不替代真实闭环。仅报告。[身份与证据](../_sources/daily-20250405/FOLLOWUP.md#new-追加四项正式证据)。

### [MAYE：VLM RL Scaling](https://arxiv.org/html/2504.02587v1)

v1 §§4–5/Tab. 2–3/Fig. 4 用三次运行区分输出长度、反思词条件比例和准确率，不是新 RL 更新式。Qwen2-VL 两组合中长度下降而训练正确率升；Qwen2.5-VL 的 mm_math5k 反思标记增多，但有标记回复正确率约 20–30%。同一测试 `temp=0.6` 的 pass@1 基座/SFT/RL 是 28.0/13.3/29.0，geometry3k 另一 `pass@8` 切片还略低于基座。同 epoch 不等生成、答案核验与训练总算力相等。仅报告。[身份与证据](../_sources/daily-20250405/FOLLOWUP.md#new-追加四项正式证据)。

### [GPTQv2](https://arxiv.org/pdf/2504.02692v1)

v1 §§3–4、Alg. 1 从已量化上游取本层输入，目标仍是原精度链的线性输出；同时补本层舍入和上游输入差。§5.5/Table 4 的 QuaRot 8B W4A4，比原 GPTQ，只补上游项时 PPL 7.80→7.97、六任务均值 67.1→69.0，联合才到 7.36/69.6。Table 5 换激活量化顺序有单项反退；405B 主文与表冲突，不采该数。单 A100 是搬块校准，非单卡同时驻留/在线加速。`INFER-TENSORRT-LLM` [Ch49 现有校准段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已区分实际量化输入与原精度目标，不重复写入。[身份、费用与反侧](../_sources/daily-20250405/FOLLOWUP.md#new-追加四项正式证据)。

### [Unified World Models](https://arxiv.org/html/2504.02792v1)

v1 §§III-B/D、Eq. (1) 独立设动作/下一观察的噪声时钟，洁净条件与近噪声占位分工。无动作视频置 `t_a=T` 用高斯填充，仍用同一目标，不得到动作真值。Table I 预训/混训后仍需动作示范微调，Franka 上 Block-Cabinet OOD 为 0.60/0.72；Rice-Cooker 未测 OOD。Table III 的轨迹跟踪需区分有参考后帧的逆动力学和允许更长时间的普通策略；不授通用控制能力。个人页旧日期仅随标题和封面，当窗作者项目页有同核心正文，按 arXiv 同族记一次。仅报告。[身份与证据](../_sources/daily-20250405/FOLLOWUP.md#new-追加四项正式证据)。

## 5. 缺口与下一步

- [首批四项正式证据及 Books 处置](../_sources/daily-20250405/INDEPENDENT.md#首批四项正式证据与一处窄写前)、[ZClip 实际 POST](../_sources/daily-20250405/INDEPENDENT.md#zclip-实际写后通过)均已通过。
- [三项重要更新与 DeepSeek-GRM](../_sources/daily-20250405/INDEPENDENT.md#三项重要更新及-grm-的独立证据)已独立通过：三项只认差额、不重复评分，GRM 标准完成；均仅报告。
- [#138 ReDRAW、#295 MAYE、#344 GPTQv2、#386 UWM 及 OpenAI Research 恢复](../_sources/daily-20250405/INDEPENDENT.md#后四项正式证据与纠正一项排除)已有独立回执；四项章节证据及原有写入不重开，OpenAI 不再列历史缺口。
- [#260 APHQ-ViT 与整窗签收](../_sources/daily-20250405/INDEPENDENT.md#260-与整窗签收)确认本窗论文与早期公开仓的区别、三种实验口径和仅报告；无余下可执行的本窗工作。
- 终态保留项：[MiLo](../_sources/daily-20250405/FOLLOWUP.md#milo-日期隔离)的本窗榜位已确认，但未取得早期公开时间；由本日协调者取得早期原件、公开仓事件或同版定日证据后单独重开。MiniMax Research、智谱 Research 和百度 ERNIE 的历史目录缺口见[恢复记录](../_sources/daily-20250405/FOLLOWUP.md#机构来源的有界检查)；仅同窗可夹窗原目录或具名官发到达时由本日协调者重开受影响来源。混元仍是用户暂停，只有用户可恢复。上述缺失部分不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：协调 Codex（本日非作者，分批）。

结论：通过

[独立复核记录](../_sources/daily-20250405/INDEPENDENT.md#260-与整窗签收)涵盖首批校准、全部 13 项的必要证据与 Books 处置、ZClip 实际写后、本次唯一追加的 #260、原榜停止范围及受阻来源隔离。原 #159、#422 排除成立；#260 纠正后首次机制发布与本窗论文证据分别记，未移已有候选日期。来源未恢复范围见 §5，不作无遗漏保证。
