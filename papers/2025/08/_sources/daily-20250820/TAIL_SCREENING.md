# 08-20 Daily · 具名尾部作者筛选

08-19 BJT，重用同一 [官方榜](arxiv-cs-20250819.html)。首批之外的当日线索按实际先后记录；下列前两节是作者初筛时的处置，不改首批 12 项日期或分数。只读具名条目的完整题摘和必要正文，不遍历所有 470 Replacement，不重做别日。

## 九条 New 题摘的最小后续

| 条目 | 本轮具体处置 |
| --- | --- |
| #79 [Audio Flamingo Sound-CoT v1](https://arxiv.org/html/2508.11818v1#S3) | 拟窄入：相近标签干扰项与手工声学问题分开，附真实同源训练/评估线索。§3 的 150 条人工 AQA、7,227 条相近分类和 300 条分类 mini 不共分母；v1 §§5–6 可核等数据量/非显式 CoT 对照及训练覆盖 [作者仓](https://github.com/NVIDIA/audio-flamingo#audio-flamingo-sound-cot-technical-report)。不把 Audio Flamingo 底座早发等同此报告，也未证该报告有更早正文；待独核同家族及缓解捷径的差额。 |
| #151 [SFT data mixing v1](https://arxiv.org/abs/2508.11953v1) | 拟窄入：少量小规模混合测量拟合跨域有效样本，再对大配方求权重；必须与单域最优、联合网格和拟合未见的混合比较，0.66% 是摘要的 per-domain loss 相对口径，不是通用任务质量。 |
| #337 [Diffusion inference-time search v1](https://arxiv.org/abs/2508.12361v1) | 拟窄入：将粒子漏斗与早期评分降权分开，在相同 NFE 下改探索时钟；另核 reward 调用、粒子驻留、同生成质量及多样性，不能只报末端 proxy。 |
| #447 [Wireless hybrid inference v1](https://arxiv.org/html/2508.12590v1#S2) | 暂不扩入：正文限定一台边端和一台基站的无线连接，重要度/不确定度筛的是上传内容，不必然是标准 speculative 的精确目标分布；摘要的能量/文本相似度分属窄台架，当前未给出强约束下会改变该分流选择的外部质量与全费反证。保具体早退供独核，不从该词排除所有无线分流。 |
| #498 [ToolACE-MT v1](https://arxiv.org/abs/2508.12685v1) | 拟窄入：合成多轮工具对话先造骨架、迭代填补、离线验证，替代多 Agent 逐轮采集；只取数据/评估，核等数据与同 validator 的终态质量、修订/验证全费，不取执行或危险工具操作。 |
| #551 [Rubric Anchors v1](https://arxiv.org/abs/2508.12790v1) | 待独立校准是否有超过 rubric+judge 的受控差额：摘要材料规模、跨尺度总榜与语气改进不足以独立采用，具体核同基座同数据去 rubric 或改 rubric 的消融、judge 一致性反侧。 |
| #579 [DanceMoE v1](https://arxiv.org/abs/2508.12851v1) | 拟窄入：异构边端容量内的本地覆盖与可迁移专家配置分开；核跨服务器字节、迁移停止点、负载切换和净延迟，摘要 30.6% 不作证据结论。 |
| #628 [Compact Attention v1](https://arxiv.org/abs/2508.12969v1) | 拟窄入：空间 pattern 映到 tile，随帧距调 temporal window，独立于 #501 的跨步 cache；必要域只核选图成本与局部 attention、真实全片时间及画质的反侧。 |
| #651 [PC-Sampler v1](https://arxiv.org/abs/2508.13021v1) | 拟窄入：position global schedule 与抑制早期低信息 token 的 confidence 调整分开，和 MDPO 改训练/撤回已显位置不等价；核相同 NFE/位置策略的消融、长距信息与错误提前定型，不能把摘要逾 10% 作跨任务结论。 |

## 六个相邻版的必要差分

| 具名事件 | 本轮证据与处置 |
| --- | --- |
| #990 [Quantization Hurts Reasoning v1](https://arxiv.org/html/2504.04823v1)→[v2](https://arxiv.org/html/2504.04823v2#A2.SS1) | **拟重要修订，仅新增 Qwen3-8B Table 5。** v1 没有该人口；v2 同一 BF16 均值 75.8，三位 AWQ/GPTQ 降 13.0/14.5 个百分点，4-bit KV QuaRot 均值相同、单项可退。不从选最佳量化器或平均阈值称无损；后续仅在看完相同 evaluator、误差单位和测试时预算后定采用，家族不重评分。 |
| #843 [PhoenixOS v2](https://arxiv.org/html/2405.12079v2)→[v3](https://arxiv.org/html/2405.12079v3#S8) | 读跟踪/验证机制和 Tables 1–4 版差，核心 validated speculation 在 v2 已经有。v3 将受测 70B 记为 Llama3.3-70B，注明不能运行其训练；跟踪表和称谓有编辑，当前没有精确配平证据可把改称/勘误升级成新恢复机制或训练基准。限两版所核项，不称逐字相同。 |
| #957 [Full-Duplex-Bench v2](https://arxiv.org/html/2503.04721v2)→[v3](https://arxiv.org/html/2503.04721v3) | v3 可见保留的五张表文本与 v2 对应，新增 §VII 明说仅英语且尚未链接到人类偏好；不是新的主观对照或另一论文 FD-Bench 的覆盖。当前版本接受和澄清不另收。 |
| #1001 [CAOTE v4](https://arxiv.org/html/2504.14051v4#S3)→[v5](https://arxiv.org/html/2504.14051v5#S3) | 对读单 token 与 joint-eviction 的原评分目标，v4 已用 value 与移除后 attention 输出误差；v5 前置闭式描述不等新机制，目标两版可见表内容相同，不从摘要变化重收。 |
| #1145 [GTPO/GRPO-S v3](https://arxiv.org/html/2508.04349v3)→[v4](https://arxiv.org/html/2508.04349v4) | 两级奖励熵权方案在 v3 已在，当前 v4 可见表未给出新的对照人口，不把长度/排版变化当新结果。仅签这一决定所需的题摘、方法边界及表项，不替第三方重证作者方差推导。 |
| #1269 [ADMIRE v1](https://arxiv.org/html/2508.11551v1)→[v2](https://arxiv.org/html/2508.11551v2) | 多保真代理预算到大模型混合、460 runs 的披露在 v1 已有；可见对应表全同，未见新增规模外推条件，非当窗独立贡献。 |

## 已实取的准入判据与反侧

以下是作者提交初筛时为区分贡献点读的原证；当时提出的窄范围，不代替后续准入和 §4 正文。

### A：训练、采样与评价

| 条目 | 实取判据及供独核的窄范围 |
| --- | --- |
| #151 [SFT data mixing v1](https://arxiv.org/html/2508.11953v1) | §§3–4/Figs. 3–4、Table 2：21 个有效配比的作者网格、5M/20M/200M 预算使最优配比漂移；用少量混配点估计跨域有效数据后预测大预算权重，可改变配方选择。各域验证损失相对各自最优网格点的平均 0.66% 差额不是通用任务质量，Qwen 指令跟随域差额比数学/代码更大。建议窄入验证低成本配比选型，不假设全域共享最优配方，也不免除训练网格或外域复验成本。 |
| #337 [Diffusion inference-time search v1](https://arxiv.org/html/2508.12361v1) | §5.2/Table 2：同 240 次噪声函数求值，比较固定 8 粒子与动态 12/10/6/4/4 粒子。SDXL 调整奖励温度后 IR、GenEval 较高、HPSv2 较低；但 SD2.1 末列 HPSv2 高于 Best-of-N，与正文笼统下降不一致。NFE 等量不证明奖励评分成本、驻留峰值或墙时等量。 |
| #498 [ToolACE-MT v1](https://arxiv.org/html/2508.12685v1) | §5/Tables 2、4，同为 Llama3.1-8B-Inst 的数据方案：ACEBench (En) 的多轮 48.0→51.0、过程准确率 15.0→34.0，却仅有终态 6.7→8.4；撤离线验证终态又降至 1.7。Table 4 同 GPT-4o 生成、8,000 条验证通过样本，作者记 275k→188k 次 API 调用；换 GPT-4o-mini 后需 394k 次，调用次数不是总 token、成本或线上墙时。建议窄入合成数据的验证与终态双量尺，不能据过程分定义真实任务成功；只审聚合评价，不取工具执行材料。 |
| #651 [PC-Sampler v1](https://arxiv.org/html/2508.13021v1#S6.SS2) | Fig. 3 同一 LLaDA 底座的 position 与 confidence 两条消融：MBPP 的纯 confidence 33.96%，仅加入 confidence calibration 为 42.39%；另有只改位置的臂，不能把联合最多的增益归给其中一个。建议窄入推理期位置轨迹与置信规则分别验收，与 #719 训练目标和重遮蔽不合并。局部消融未给跨实现实测墙时，不借主表宣称同 NFE 泛胜。 |
| #551 [Rubric Anchors v1](https://arxiv.org/html/2508.12790v1) | Table 1 是多个家族与规模的总榜。HTML 附录 C 截断后改读[同版 PDF，附录 C（印刷页 18–20）](https://arxiv.org/pdf/2508.12790v1#page=18)：有特定叙事风格 rubric 与同一提示的两个输出例，不是同基座、同数据、只改变 rubric 的定量对照。建议排除为受控评价证据；保例子展示的可定风格，不把它当可迁移的训练或校准差额。 |

### B：系统与限定版差

| 条目 | 实取判据及供独核的窄范围 |
| --- | --- |
| #579 [DanceMoE v1](https://arxiv.org/html/2508.12851v1) | §5/Fig. 7：DeepSeek-V2-Lite 每服务器 200+200 个分布切换请求，作者固定放置与迁移策略的平均延迟 7.48→6.73 s；旧、新请求混合时仍观察到第二、三次迁移。建议窄入“迁移是否在下一阶段摊回”而非替静态放置下全局结论。较大 GPU 数实验是模拟，此差额不等跨机通信量或端到端生产承诺。 |
| #628 [Compact Attention v1](https://arxiv.org/html/2508.12969v1#S5.SS2) | §5/Tables 1–3，仅取 Wan2.1-14B 单 H800、81 帧、768×1280；Table 1 报 1,092.168 s（全 attention）、1,200.148 s（Sparse VideoGen）、663.824 s（Compact，33.99% 稀疏），支持“相近稀疏率也可有不同实现成本”。对齐的是此表时间口径，不是在线延迟或独立画质；最优图样搜索、tile 选择、时间窗口与输出质量要分开核。建议窄入空间-时间稀疏数据布局，与 #501 去噪结果重用分开。 |
| #79 [Audio Flamingo Sound-CoT v1](https://arxiv.org/html/2508.11818v1) | §§5.1–5.2/Tables 1、2、6：同系列 AF2 的声音 AQA 有增益，AF3 AQA 不复现这一方向，两系列的分类可改善；仅混入 CoT 也可能退步。建议仅按同系列训练覆盖和干扰项评估的受限差额校准，不收为推理机制；作者仓查证停点见 [来源](SOURCE_RECOVERY.md#实际触发的定点原件)。 |
| #990 [Quantization Hurts Reasoning v2](https://arxiv.org/html/2504.04823v2#A2.SS1) | 仅建议新 Qwen3-8B 人口按重要修订核验，不重收论文。同表 4-bit KV 的 QuaRot 五任务均值 75.8 与 BF16 相同不意味着单任务均相同；3-bit 权重的 AWQ/GPTQ 是相对同一 BF16 的绝对百分点差。此处区分方法与位宽；对应解码预算及是否逐量化器复验，待独核，暂不采无损或服务推论。 |

## 已入稿的尾批交接

- [独立回执](INDEPENDENT_TAIL_ENTRY_20261123.md)准入 8 New（#79、#151、#337、#447、#498、#579、#628、#651）与 #990 的 Qwen3-8B 单项版差。#447 的最初排除已按真实 Table I 同机加模拟链路的权衡推翻，不是降门槛或转为 exact 验证。
- [实际 §3](../../20/README.md#3-候选与判断)与[实际 §4](../../20/README.md#4-证据与知识整合)已落这九项，均仅报告。5–6 分项是标准完成；#990 只深入新增人口的实验、反侧及共享协议，不重复评分。可分前四 / 后五逐项复核。
- #551 未入候选：[非作者尾批证据回执](INDEPENDENT_TAIL_EVIDENCE_20261123.md)实读同版 PDF 的实际 Appendix C，确认风格 rubric 与同提示例示不等同基座、语料和预算下只切换 rubric 的对照，按既有机制加定性展示关闭。#843、#957、#1001 已有尾批准入回执的具名复核；#1145、#1269 的作者版差留给 [DAY](DAY_PACKET.md#仍可执行)，所有日期不变。

不开别日、不碰停查源、不取危险或攻防操作。
