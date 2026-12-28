# 20 周学习、实验与面试日历

<a id="16-周学习实验与面试日历"></a>

2026-12-07 至 2027-04-25（北京时间）。[执行日历](#执行日历) · [每日安排](#每日安排) · [阶段门禁](#阶段门禁) · [中断与恢复](#中断与恢复) · [双周复盘](#双周复盘)

**W 是日历周，T 是学习模块，I 是面试模块。** 点击表内编号进入对应清单。[逐章目标](CHAPTER_MATRIX.md) · [面试要求](../interview/README.md) · [实验路线](../labs/README.md) · [学习进度](progress.yaml)

**从 W04 接续。** 截至 2026-12-27，[进度表](progress.yaml)记录 Ch1、4 到 L2，Ch2、3 到 L1，80 章未评。00A 同机通过，01A 有[预案](../labs/01-learning-from-data/PREFLIGHT-2026-12-24.md)。[W01 复盘](reviews/2026-12-24-w01-weekly-review.md)的学习和面试均为 partial，实际工时未知。W02–03 先核对已有原件，只补缺证部分。下一步做[第一节 90 分钟实操](plan.md#第一节实操)。

**3 月 28 日核首轮，4 月 25 日核完整计划。** W04–16 每周闭卷核验 4–8 章，优先补薄弱点。W17–20 不排新章，留给硬件实测、独立挑战和全链复现。首轮、完整计划、[岗位就绪](../interview/CHECKLIST.md#投递条件)分别判定。

## 如何分配实验时间

按周日能确认的下周**主动工时**选档。下表单位为小时，实验栏也容纳专项验证和独立复现。机器排队和无人值守运行另记起止时间。从写最小实现到排错、分析与补测都计入工时，同一操作只计一次。Daily / Weekly Report 单独运行。

| 档位 | 总计 | 闭卷、推导与源码 | 实验与专项 | 面试 | 复验与缓冲 | 优先保留 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 忙碌 | 10–12 | 2 | 3–5 | 4 | 1 | 一个关键前置，限时题与双语追问，保留已约场次。未满足的周要求记 partial |
| 正常 | 18–20 | 4 | 5–7 | 6 | 3 | 以 20 小时排期。18–19 小时先保护交接，再按[降档方案](#中断与恢复)移走次项 |
| 深度 | 22–25 | 4 | 9–12 | 6 | 3 | 只在设备或复核者已落实时采用。优先配对实测、故障恢复、独立复跑 |

**先保交接，再排专项。** 先查[实验前置](../labs/README.md#实验前置检查)，再按[周表](#执行日历)和[操作清单](todo.md)动手。A 通过可交接，核心 B 及集成前置另按[实验合同](../labs/LAB_CONTRACT.md#完成门禁)验收。章节按[优先级](CHAPTER_MATRIX.md#首轮优先级)补缺。每周 3 小时复验与缓冲里，先留 1 小时复盘，余下 2 小时按实际缺口使用，补做时记入实际类别，不能重复计时。

## 面试练习与场次

正常周和深度周各排 360 分钟。Coding 120、技术推导及双语追问 60、定量设计 75、项目深挖 45、行为题 30、复盘 30。正式 Mock 和复测替换同类练习。经历场可合并使用项目和行为题时段。按[面试清单](../interview/CHECKLIST.md#每周固定要求)验收，按[现场评分](../interview/README.md#现场评分)关闭失分项。

- **编码。** W04 先核原件，补 35 分钟独立编码基线。口述 Top K 不计。W04–19 每周 4 道不同题，至少 1 道限时，合计可达 64 道、16 道限时。120 分钟可分成限时题 35 分钟、3 道短题各 25 分钟、核验 10 分钟。先练数组、堆、区间与依赖，再练缓存、限流和并发。W20 照常练习，优先补缺。
- **设计与经历。** W04–15 每周 1 份不同的定量设计。W04 用本周的实验评测服务题做 45 分钟限时基线，按现行三项评分，保留原白板反馈。W05–12 每周由一个可核实的决定写成一份双语故事。W16 起每周保留一次限时设计或项目深挖。合格的独立新题可计当周题量或设计量，同一维度按 ID 去重。
- **[双语简历](../interview/README.md#双语简历与项目证据)。** 从项目深挖和行为题合计 75 分钟里安排。W12 盘点版本和证据，W13 先保 Mock 4 的 45 分钟和 I14 的两项追问，余下时间只选案例。W14–15 分别整理中文和英文稿，W16 对照原件逐条核验，W19–20 结合失分记录修订。已有合格稿只查变化。
- **场次。** 正式 Coding 35 分钟，其余各 45 分钟含追问，均用未见题。I09 英文短讲与第 2 场分开。T24 复用第 3、7 场。按[复测规则](../interview/README.md#现场评分)保留首答、原语言和时限，换题通过才关闭。基线、短讲与复测不增加正式场数。

| 轮次 | Coding | AI Systems 深挖 | 定量 System Design | Behavioral / Project |
| --- | --- | --- | --- | --- |
| 首轮 | 1 · W06 中文 | 2 · W10 英文（I09） | 3 · W12 中文 | 4 · W13 英文 |
| 最终轮 | 5 · W15 中文 | 6 · W16 中文 | 7 · W17 英文 | 8 · W18 英文 |

<a id="16-周执行日历"></a>

## 执行日历

W01–03 保留原排期，完成情况看原件。W04 起每周先交付**粗体项**。闭卷列是 L2 核验窗口，实验需要时提前读相邻章节。括号内为实验与专项的主动小时，机动时段只选一个用途。T / I 编号指向本周用到的部分，跨周模块逐项累计。小写 13a 指[操作](todo.md)，大写 13A 指 [Lab 阶段](../labs/README.md#lab-索引)。周末按[模板](templates/WEEKLY_REVIEW.md)分别判定学习、实验与面试。

| 周与日期 | 总时 | L2 闭卷章节 | T 模块与实验时间分配 | 面试与本周设计 |
| --- | ---: | --- | --- | --- |
| W01 · 2026-12-07～12-13 | 未记 | 原 Ch1–3 | [T01](CHECKLIST.md#t01-学习合同与知识树) 00A 通过，闭卷待补 | [I01](../interview/CHECKLIST.md#i01-岗位与能力基线) 多 LoRA 白板有记录，Coding 基线待补 |
| W02 · 2026-12-14～12-20 | 待核 | 原 Ch4–13 | [T02](CHECKLIST.md#t02-学习表示与-scaling) [T03](CHECKLIST.md#t03-系统演化与输入表示) 01A、输入表示 | [I02](../interview/CHECKLIST.md#i02-gpu-与-cuda-基础) GPU 时间线 |
| W03 · 2026-12-21～12-27 | 待核 | 原 Ch14–22 | [T04](CHECKLIST.md#t04-transformer-主体) [T05](CHECKLIST.md#t05-autoregressivemoe-与-long-context) Decoder 和 KV 交接 | [I03](../interview/CHECKLIST.md#i03-模型机制与-runtime-state) 长上下文服务 |
| W04 · 2026-12-28～01-03 | 20 | Ch2–3、5–10 | [T01](CHECKLIST.md#t01-学习合同与知识树) [T02](CHECKLIST.md#t02-学习表示与-scaling) [T03](CHECKLIST.md#t03-系统演化与输入表示) **01A 梯度、错误归约与偏移复跑**（5），通过后启动 02A（2） | [I01](../interview/CHECKLIST.md#i01-岗位与能力基线) [I02](../interview/CHECKLIST.md#i02-gpu-与-cuda-基础) 限时 Coding 与评测服务设计基线，核环境和 trace |
| W05 · 2027-01-04～01-10 | 20 | Ch11–18 | [T03](CHECKLIST.md#t03-系统演化与输入表示) [T04](CHECKLIST.md#t04-transformer-主体) [T05](CHECKLIST.md#t05-autoregressivemoe-与-long-context) **02A 重载并逐层对齐**（4），03A 增量、位置与停止（3） | [I03](../interview/CHECKLIST.md#i03-模型机制与-runtime-state) [I04](../interview/CHECKLIST.md#i04-communication-与-nccl) KV 容量设计，通信先口算 |
| W06 · 2027-01-11～01-17 | 20 | Ch19–22、27–28 | [T05](CHECKLIST.md#t05-autoregressivemoe-与-long-context) [T07](CHECKLIST.md#t07-datapretrainingsft-与-lora) [T09](CHECKLIST.md#t09-checkpointcollective-与-tp) **07A/B 重载、恢复与交付**（3），位置回测（1），09A 的 DP（2），设备、G01 与双适配器预检（1） | [I05](../interview/CHECKLIST.md#i05-distributed-training-策略) [I06](../interview/CHECKLIST.md#i06-训练恢复与-runtime) 恢复点设计，Mock 1 |
| W07 · 2027-01-18～01-24 | 20 | Ch35–41 | [T09](CHECKLIST.md#t09-checkpointcollective-与-tp) [T10](CHECKLIST.md#t10-ppzeromegatron-与-deepspeed) [T20](CHECKLIST.md#t20-distributed-ai-l6-track) **09A 通信与分片预算**（4），09B 两档多卡与故障恢复（3） | [I04](../interview/CHECKLIST.md#i04-communication-与-nccl) [I05](../interview/CHECKLIST.md#i05-distributed-training-策略) [I06](../interview/CHECKLIST.md#i06-训练恢复与-runtime) 设计慢 rank 诊断与容错 |
| W08 · 2027-01-25～01-31 | 20 | Ch29–30、42–45 | [T07](CHECKLIST.md#t07-datapretrainingsft-与-lora) [T11](CHECKLIST.md#t11-inference-request-state) [T12](CHECKLIST.md#t12-serving-engine) [T19](CHECKLIST.md#t19-gpu-与-cuda-l6-track) **请求回放 → 10A 分页与投机提交**（5），引擎短窗配对与采样（1.5），TensorRT-LLM 构建预检（0.5） | [I02](../interview/CHECKLIST.md#i02-gpu-与-cuda-基础) [I07](../interview/CHECKLIST.md#i07-inference-基线) [I08](../interview/CHECKLIST.md#i08-inference-优化) 流式准入设计，预先写混流假设 |
| W09 · 2027-02-01～02-07 | 20 | Ch46–50、54 | [T11](CHECKLIST.md#t11-inference-request-state) [T12](CHECKLIST.md#t12-serving-engine) [T22](CHECKLIST.md#t22-inference-runtime-l6-track) **03B / 10B 配对压测与恢复**（4.5），两组独立长度探针（1），vLLM 请求追踪（1.5） | [I02](../interview/CHECKLIST.md#i02-gpu-与-cuda-基础) [I07](../interview/CHECKLIST.md#i07-inference-基线) [I08](../interview/CHECKLIST.md#i08-inference-优化) 设计长短请求调度，核对模型侧分母 |
| W10 · 2027-02-08～02-14 | 20 | Ch51–53、55–56、63 | [T13](CHECKLIST.md#t13-distributed-inference) [T14](CHECKLIST.md#t14-platform-control-plane) [T15](CHECKLIST.md#t15-gpu-schedulingevaluation-与-observability) [T20](CHECKLIST.md#t20-distributed-ai-l6-track) **11A/B 路由与双进程恢复**（4），双版本启动与回切预检（1），G01 入口复算（1），G03 容量四格（1） | [I07](../interview/CHECKLIST.md#i07-inference-基线) [I09](../interview/CHECKLIST.md#i09-serving-runtime-内部机制) [I10](../interview/CHECKLIST.md#i10-分布式与解耦推理) 复算入口分母，PD 分离设计，英文短讲，Mock 2 |
| W11 · 2027-02-15～02-21 | 20 | Ch57–60、64–65 | [T14](CHECKLIST.md#t14-platform-control-plane) [T15](CHECKLIST.md#t15-gpu-schedulingevaluation-与-observability) **12A/B 版本、争用与重启**（3），G02 混流配对与 G06 受控复测（4） | [I08](../interview/CHECKLIST.md#i08-inference-优化) [I09](../interview/CHECKLIST.md#i09-serving-runtime-内部机制) [I11](../interview/CHECKLIST.md#i11-ai-platform-control-plane) [I12](../interview/CHECKLIST.md#i12-gpu-scheduling-与-multi-tenancy) 多租户 GPU 平台设计，按实测范围回答归因追问 |
| W12 · 2027-02-22～02-28 | 20 | Ch61–62、66–69 | [T14](CHECKLIST.md#t14-platform-control-plane) [T15](CHECKLIST.md#t15-gpu-schedulingevaluation-与-observability) [T16](CHECKLIST.md#t16-production-governance) **13A/B 分组判定、灰度与回退**（3），18a/b 成本决策（2），单项补验或提前做 04A（2） | [I10](../interview/CHECKLIST.md#i10-分布式与解耦推理) [I13](../interview/CHECKLIST.md#i13-证据与生产治理) [I15](../interview/CHECKLIST.md#i15-面试压力测试) [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) Mock 3，另练发布评审，盘点双语简历 |
| W13 · 2027-03-01～03-07 | 20 | Ch31–34、70–71 | [T07](CHECKLIST.md#t07-datapretrainingsft-与-lora) [T08](CHECKLIST.md#t08-preference-optimization) [T10](CHECKLIST.md#t10-ppzeromegatron-与-deepspeed) [T16](CHECKLIST.md#t16-production-governance) [T21](CHECKLIST.md#t21-rl-infrastructure-l6-track) **18c 独立重放**（1.5），08A 适配与判分（3.5），08B 冻结起点（0.5），分开复核 I14 或补 04A（1.5） | [I14](../interview/CHECKLIST.md#i14-capstone-集成) [I15](../interview/CHECKLIST.md#i15-面试压力测试) [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) 制品追溯设计与答辩，Mock 4，选简历案例 |
| W14 · 2027-03-08～03-14 | 20 | Ch72–76、83 | [T16](CHECKLIST.md#t16-production-governance) [T17](CHECKLIST.md#t17-agent-information-state) [T18](CHECKLIST.md#t18-agent-action-workflow) [T21](CHECKLIST.md#t21-rl-infrastructure-l6-track) [T22](CHECKLIST.md#t22-inference-runtime-l6-track) **08B 两条件更新、重载与故障复评**（4.5），Ch50 运行时挑战（2.5） | [I09](../interview/CHECKLIST.md#i09-serving-runtime-内部机制) [I15](../interview/CHECKLIST.md#i15-面试压力测试) [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) 反馈与评测隔离设计，首轮弱项复测，中文稿 |
| W15 · 2027-03-15～03-21 | 20 | Ch77–82、84 | [T17](CHECKLIST.md#t17-agent-information-state) [T18](CHECKLIST.md#t18-agent-action-workflow) [T20](CHECKLIST.md#t20-distributed-ai-l6-track) [T21](CHECKLIST.md#t21-rl-infrastructure-l6-track) **拓扑对照与训练到服务重切分**（4），14A 撤权（2），08B 与 GRPO 轨迹复核（1） | [I15](../interview/CHECKLIST.md#i15-面试压力测试) [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) 工具授权与幂等设计，Mock 5，英文稿 |
| W16 · 2027-03-22～03-28 | 20 | Ch23–26 | [T06](CHECKLIST.md#t06-多模态world-model-与-vla) [T21](CHECKLIST.md#t21-rl-infrastructure-l6-track) [T24](CHECKLIST.md#t24-最终审计与下一轮) **05A → 06A 同网格回放**（3），Ch33 RL 挑战（2.5），核核心实测与两项决策（1.5） | [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) Mock 6，逐条核对双语简历、故事与岗位缺口 |
| W17 · 2027-03-29～04-04 | 20 | 重验薄弱 P0 | [T19](CHECKLIST.md#t19-gpu-与-cuda-l6-track) [T20](CHECKLIST.md#t20-distributed-ai-l6-track) **TensorRT-LLM 构建、执行、形状与恢复**（4.5），Ch36 分布式挑战（2.5） | [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) Mock 7，复查容量和回退阈值 |
| W18 · 2027-04-05～04-11 | 20 | 复核四柱证据 | [T17](CHECKLIST.md#t17-agent-information-state) [T18](CHECKLIST.md#t18-agent-action-workflow) [T19](CHECKLIST.md#t19-gpu-与-cuda-l6-track) [T23](CHECKLIST.md#t23-end-to-end-capstone) **15A 幂等、故障恢复与委派**（3），Ch49 GPU 挑战（2.5），集成前置审计（1.5） | [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) Mock 8，核 G04 贡献与 G05 恢复证据 |
| W19 · 2027-04-12～04-18 | 20 | 回查组合版本 | [T23](CHECKLIST.md#t23-end-to-end-capstone) **Lab 16 干净环境集成**（3），五类故障逐项恢复（4） | [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) 项目深挖，复查 I14 版本与未过项，按反馈修订简历 |
| W20 · 2027-04-19～04-25 | 20 | 抽检复核与差距 | [T23](CHECKLIST.md#t23-end-to-end-capstone) [T24](CHECKLIST.md#t24-最终审计与下一轮) **Lab 16 未参与者独立复验**（3），模块、章节和 17 个 Lab 审计（2），总结与后续安排（2） | [I16](../interview/CHECKLIST.md#i16-portfolio-与投递门禁) 换题复测，复核双语终稿，按岗位与级别判定 |

W04–20 共 **340 小时预算**，含理论与源码 68、实验与专项 119、面试 102、复验与缓冲 51。机动时段无待办就释放。**L2 覆盖参考**含原有 2 章，W04 末 10 章、W05 末 18 章、W08 末 37 章、W12 末 61 章、W15 末 80 章、W16 末 84 章。以有效证据去重。

## W01 已排日程

**中心问题：**能否闭卷用 Ch1～3 讲清模型从 Demo 走到生产的路径，并用 Lab 00 证明一个实验结论可以复现？

**验收产物：**一张闭卷画出的 Demo→生产状态流图，标出发布门槛；一份可复现的 Lab 00 实验记录，含假设、对照、复跑证据和结论边界。实际结果与待补项见 [W01 复盘](reviews/2026-12-24-w01-weekly-review.md)。

| 日 | 主任务 | 轻量项与边界 |
| --- | --- | --- |
| 周一 | 已做多 LoRA 白板 Mock，保留已完成项 | 确认 W01 中心问题与成功标准，不重复做已完成的 JD 整理。 |
| 周二 | 自练合并区间／课程表；时间有限先做课程表 | 整理主案例原报告与配置的证据入口，不写未核实结果。 |
| 周三 | Lab 00 实验合同和 CPU baseline | 盘点环境、版本、容器与 profiler，未知就写未验证。 |
| 周四 | Ch1～3 闭卷和主题图；面试参考 ROADMAP Part IV～VI | 仍以 W01 Gate 为主，不叠加新 Lab。 |
| 周五 | **T02 前置**：20 分钟 Ch4 loss→gradient→update + 三类数据切分用途 | 自练 Top K（从周二挪到周五）；加班先保主线，本项可顺延至 W02。 |
| 周六 | Lab 00 的多 seed、反例、故障与干净环境复现 | 同机干净环境已复跑，跨机器复现未验证，列为选做。 |
| 周日 | 双语总结、知识欠账、证据与两项验收 | **Lab 01 前置**：仅在 Lab 00 通过后用 20 分钟写 Lab 01 的 seed、合成数据/split、手算梯度对照；不算 Lab 01 完成。 |

<a id="w02w16-每日安排"></a>

## 每日安排

W04 起按下表排，**周三晚上留空**。周内可交换时段，配对实测和独立复核尽量留连续时间。18–19 小时周按[降档方案](#中断与恢复)换项，深度周多出的 2–5 小时用于已预约的设备验证或复跑。

| 日 | 20 小时常规节奏 | W04 起步顺序 |
| --- | --- | --- |
| 周一 2h | 闭卷 1h，Coding 1h | 核 W01–03 原件，闭卷定位 Ch1–3，Ch1 不重复计数。独立做限时编码并评分 |
| 周二 2h | 实验 1.5h，推导 0.5h | 01a/b 做第一节实操，重算梯度，记下第一个分歧 |
| 周四 2h | 实验 1h，Coding 1h | 补错误归约、独立重放和编码用例 |
| 周五 2h | 原理 0.5h，面试 1.5h | 核对泛化假设，限时设计评测服务，补英文梯度解释与追问 |
| 周六 6h | 实验 3.5h，源码 1h，面试 1.5h | 02a 配对偏移，核 01A。通过后才冻结 Decoder 输入与监督位置 |
| 周日 6h | 实验 1h，闭卷 1h，面试 1h，复验与缓冲 3h | 余量做 03a/b，核 Ch5–10 与 I01 环境记录，确定 W05 的第一项 |

**需要连续实测时**，把周日的 1 小时实验与周六的 1 小时源码互换，可留出 4.5 小时。W11 做混流时，改把周日这 1 小时实验各移半小时到周二和周六，推导和源码等时移回周日。这样周二、周四先做完 3 小时平台验证，周六就有连续 4 小时。W12 接手混流时也按此排。

**忙碌周**保留两晚各 2 小时和周末 6–8 小时。先给本周首项 3–5 小时，剩下做闭卷 2 小时、面试 4 小时和核证 1 小时。遇到前置缺失先修前置，原定工作写入[周复盘](templates/WEEKLY_REVIEW.md)的替换栏。

## 学习路线

1. **W04–07 先打通最小实现。** W04–05 用闭卷找出薄弱点，精读和推导优先给出错的 P0 章节。01A → 02A 后分出 03A、07A，二者齐备再回测位置。W06 按[前置检查](../labs/README.md#实验前置检查)核实单卡、多卡、互联、真实入口样本和两份适配器。预检有缺口时写明会阻塞哪项。W07 先验 09A，再用真实单卡与多卡轨迹验 09B。
2. **W08–11 先试跑再定正式窗口。** W08 跑[一对短窗](../labs/10-inference-serving-engine/README.md#引擎先导)，分开量主动分析与机器运行时间，判断 W09 能否完成[正式测量](plan.md#先冻结可比条件)。W10 用 11A 回放做 G03，按 G01 样本核入口，另验[双版本与回切](../labs/12-ai-platform-control-plane/README.md#双版本预检)。W11 先保平台交接，再整块做[混流归因](todo.md#serving-投递补证)。
3. **W12–13 先核决策能否共用。** 18b 定稿时核对 07A → 12B → 13B 的版本、请求和决定，按 [I14 条件](../interview/README.md#capstone-的验收范围)约一次或两次复核。04A 属于 [T05](CHECKLIST.md#t05-autoregressivemoe-与-long-context)，优先在 W12 无欠账时提前做。W13 先完成 18c 和 08A，再按[替换规则](#中断与恢复)使用机动时间。
4. **W14–16 完成首轮。** 08B 优先 GRPO，追踪 rollout 与权重同步。W14–15 提前闭卷核 Ch83、84，协议实证与平台接入另记。W15 补[跨布局与互联对照](../labs/09-distributed-training/README.md#t20-专项验证)。W16 理论时段前 2 小时核 Ch23–26，后 2 小时抽检 12 章，另约全链复核人。
5. **W17–20 核实独立证据。** T19 单验 TensorRT-LLM 构建、执行、形状对照与恢复。W18 审计前置，W19 集成并逐类复验故障，W20 由未参与者独立重放。对方运行时长另记，本人准备、观察与核对计入周预算。T24 复用仍有效的原件。

## 学习模块与交付物

T 是任务编号，允许交错进行。顺序看 Lab 产物与章节依赖，模块交付和完整判据见[学习清单](CHECKLIST.md)。`progress.yaml` 的 `planned_weeks` 保留 T 编号，执行周只看上方日历。

| 模块 | 中心主题 | 章节 | 实验 / 任务 | 模块交付 |
| ---: | --- | --- | --- | --- |
| T01 | 学习合同与 AI System 地图 | Ch1～3 | Lab 00；审计已有成果，不自动计分 | 基线 Level、知识树定位测试、第一份周复盘 |
| T02 | 学习、表示、Scaling 与能力 | Ch4～8 | 01A 梯度和配对偏移 | 更新、归约与泛化各自的证据 |
| T03 | 系统演化与输入表示 | Ch9～13 | BPE、embedding、RoPE 数值练习 | Text→embedding+position 的 shape/identity contract |
| T04 | Transformer 主体 | Ch14～18 | 02A 一条 Decoder 路径 | 可重载的权重、逐层激活与全序列参考 |
| T05 | 自回归状态、MoE 与长上下文 | Ch19～22 | 03A、04A 分开验 | KV、采样状态、位置样本与固定专家路由 |
| T06 | 多模态到环境行动 | Ch23～26 | 05A、06A 网格回放 | 观测身份、生成提交、动作与安全回退 |
| T07 | Data、Pretraining、SFT、LoRA | Ch27～30 | 07A、08A 全参 SFT 与低秩适配 | 数据、目标、位置回测与底座、适配器版本 |
| T08 | RLHF、PPO、GRPO、DPO | Ch31～34 | 08A 监督与独立判分，08B 留 T21 | 五类状态与代理奖励反例 |
| T09 | Checkpoint、collective 与 TP | Ch35～37 | 07B，09A 的 DP/TP 部分 | 恢复轨迹、通信记录与一步更新 |
| T10 | PP、ZeRO 与训练 runtime | Ch38～41 | 完成 09A，执行 09B | 状态账、扩展效率与恢复记录 |
| T11 | 请求、Prefill、Decode 与 KV | Ch42～45 | 03B，与 10B 共享基线 | 两组长度探针、分阶段耗时、KV 预算和恢复 |
| T12 | Batching、paging、speculation 与 engines | Ch46～50 | 10A、10B | 提交断言和真实引擎配对测量 |
| T13 | 分布式推理与 SLO 调度 | Ch51～56 | 11A、11B | 路由回放、双进程 KV 与 PD 估算边界 |
| T14 | AI Platform control plane | Ch57～62 | 12A、12B 的服务路径 | 版本、协调与实际响应 |
| T15 | GPU 调度、Evaluation 与观测 | Ch63～68 | 12B 争用与 13A | 配额回收、分组与缺证判定 |
| T16 | Trace、Cost、Tenancy 与 Production | Ch69～73 | 13B、18a–c | 成本决策页、独立复算、权限与回退证据 |
| T17 | Agent information state 与 tools | Ch74～78 | 14A 与 15A 的工具边界 | 上下文、来源、删除与权限 |
| T18 | Planning 到 Agent Platform | Ch79～84 | 完成 15A | 持久化回执、恢复、委派和协议边界 |
| T19 | Tensor shape 怎样限制 GPU kernel 和模型效率？ | 回读 Ch14、16～17、21、37、43～44、49、54 | GEMM/Attention shape、profiler、kernel path | Ch49 L6 challenge；GPU bottleneck decision tree |
| T20 | 模型、状态和通信如何跨设备分工并从失败中恢复？ | 回读 Ch21、35～41、52～56、63～65 | 通信与拓扑对照、跨布局重载与故障 | Ch36 L6 challenge；跨训练与推理通信预算 |
| T21 | 偏好优化如何改变分布？怎样验证 rollout 与训练一致？ | 回读 Ch27～35、66 | 08B 一条分支的更新、保存与独立评测 | Ch33 L6 挑战，区分算法与运行时故障 |
| T22 | 请求、KV、调度器与 worker 如何共同决定 Serving SLO？ | 回读 Ch19～22、42～56 | vLLM 请求追踪与 SLO 诊断 | Ch50 L6 challenge；未知 workload 诊断 |
| T23 | End-to-End Capstone | 横跨 Ch27、35、42、56、59、61、66、73、81、84 | Lab 16 | 可复现 lifecycle、五类 failure 和 evidence chain |
| T24 | Compression 与最终验收 | 全部 | 闭卷抽检、双语讲解、System Design Mock | Level 审计、知识债务、下一轮补验顺序与预算 |

## 阶段门禁

周表中的首项、T 模块、章节等级和面试分开记录。首项有完整证据可勾本周交付，尚缺其他步骤的模块保留 partial。按[模块清单](CHECKLIST.md)与 [Lab 合同](../labs/LAB_CONTRACT.md)逐项核验。

### T06 Gate：模型机制主干

W05 先查 01A → 02A → 03A，满足前置的训练和推理可继续。04A 优先排在 W12–13，受阻时按[替换规则](#中断与恢复)补验，W16 验 05A、06A 后再核 Ch1–26 全部 L2 和 00A–06A。用同一输入讲清 token、状态、动作与故障回退，保留两次预测与观测。

### T10 Gate：能力生产

W07 先验恢复和多卡执行，W13 再核 Ch27–41 全部 L2、07A/B、08A、09A/B。能用同一记录解释有效监督、扩展差额和中断后的下一步。09B 延期时 T10 随实测顺延。08B 在 T21 单独验。

### T18 Gate：能力交付、治理与 Agent

W12 串起制品、服务和回退，W13 核独立重放，W18 再核 Ch42–84 全部 L2、03B、10–13 的 A/B、14A 与 15A。能用真实请求和操作回执定位版本、权限、交付与恢复。

### T22 Gate：四柱纵深

四个[挑战](CHAPTER_MATRIX.md#四个-l6-anchor)分别判。每项 2.5 小时含证据核对、限时作答和复盘，由未参与者临场改变条件，检查定量预算、竞争假设、辨别信号、替代设计与回退。每个方向留 trace 或 profiler、故障和复验记录。按[独立答辩](plan.md#最终答辩)逐项验，四项全部通过才记四柱通过。单次 Mock 或复述旧实验不计 L6。

### T24 Gate：计划完成

- **首轮学习达标**　84 个唯一节点逐章有当前有效的 L2 或以上证据，闭卷抽检 12 个不同节点通过。能从训练、推理各选一项 P0 决策，用对应实测解释预测、反例与回退。核验 07A/B、09A/B、03A/B、10A/B、11A/B 的真实交接及恢复。缺任一项标明 partial 或 blocked。
  - **抽检方法**　从[四柱的主章与相邻节点](CHAPTER_MATRIX.md#四个-l6-anchor)分柱随机各抽 2 章，重叠节点只占一柱名额。再从全书剩余节点随机抽 4 章。记录抽取清单和首次回答，逐章按 [L2](README.md#章节验收)判断。未过的原章换题补验，不能换章抵数。
- **完整计划通过**　首轮达标，[T01–T23](CHECKLIST.md) 各模块必做项和 Gate 逐项通过，四项 L6 与 Lab 16 各自通过，复核 18b 决策页和 18c 独立重放记录，[T24 审计项](CHECKLIST.md#t24-最终审计与下一轮)全部完成。Lab 16 必须 00–15 所有必做阶段齐备，未参与者从干净环境独立复现，并有五类故障与恢复证据。分开列出每章长期目标差距，不要求把所有长期目标在本轮兑现。
- **面试就绪**　独立按[共同准备、岗位与级别](../interview/CHECKLIST.md#投递条件)核定。Serving 逐项核实 G01、G02、G03、G06，缺一项就记录缺口。学习达标、场次排满均不能替代投递判断。

## Paper、Books 与学习状态的关系

论文只有在纠正预测或支持具体判断时才计入个人证据。书稿、Daily / Weekly 和 Books Integration 不自动升级个人等级。每四周用已有证据归纳原理、取舍、公式或状态机和一张设计图，占当周复盘时间。

## 中断与恢复

正常周可用 18 / 19 / 20 小时时，实验栏分别为 5 / 6 / 7 小时。先保本周交接和已约复核，停选做项。超过预算就把**尚未完成的部分**排到具体时段，写明替换谁。以下各行是条件方案，冲突时先保上游。没有等量空档就改预计日期。

若 W04 起每周只有 18 小时，且没有可调缓冲，按每周 5 小时实验，排满 119 小时需 24 个执行周。实际按[双周复盘](#双周复盘)扣除已释放的机动时段，重估剩余工作。

| 受阻情形 | 先保留 | 替换或延期 |
| --- | --- | --- |
| W04–06 基础实现超时 | 先补 01A，再做 02A。02A 已通过可继续 07A | W08 先用回放时段补 03A，位置回测等 03A 与 07A 都通过 |
| W06 只有 5–6 小时实验 | 07A/B 用 3 小时，09A 的 DP 用 2 小时 | 余量和可用缓冲先给设备与岗位预检 1 小时，再给位置回测 1 小时。多卡通信未验证先不跑 09B，缺位置回测则 T07 待验 |
| W07 多卡缺席或只有 5–6 小时实验 | 先保 09A 的 4 小时。零散余量只做设备与通信核对 | 09B 需整块补做时，W15 用 3 小时跑 09B、1 小时准备布局。W17 用原挑战 2.5 小时和 0.5 小时可用缓冲补 T20，Ch36 另约。设备仍不可用则记受阻 |
| W08–09 先导失败或正式测量超时 | 10A 未过先补回放，暂停依赖它的 11A、12A。引擎先导通过才开始正式配对 | W09 先保配对、故障与恢复，长度探针缺失则 03B 待补。W12 优先补影响决策的缺口。缺 vLLM 轨迹时用 W14 挑战时段补，Ch50 另约 |
| W10 只有 5–6 小时实验 | 11A/B 和双版本预检共 5 小时 | 有 1 小时先做 G01，G03 等岗位补验时段。缺真实样本保留 G01 缺口 |
| W11 只有 5–6 小时实验 | 12A/B 先用 3 小时。若已通过且 W12 可调，提前做 13A（1.5 小时）和 18a 的持平条件推导（0.5 小时） | W12 留 13B 和 18b 共 3 小时，核实 18a 的假设。仅在余下可用 4 小时且无上游缺口时做 G02/G06，原补验时段一并占用。若仍排不下，可在已确认设备且预算至少 24 小时的深度周用新增 4 小时补测。未约到则相应岗位待验 |
| W12 多项争用 | 先补 12B 或 18b 依赖的正式对照。保住 13A/B、18a/b，未过则 18c 随之顺延 | **2 小时机动只给一项**，依次看上游缺口、岗位补证、提前做 04A。已用于上行换项则不再分配。单独 2 小时放不下整套混流实验 |
| W13 只有 5–6 小时实验或须分开复核 | 先保 18c 与 08A 共 5 小时。余量和可用缓冲先给已约的 I14 独立重放（1.5 小时），再冻结 08B 起点（0.5 小时）。本人答辩用面试时段 | I14 未排下则另约。起点未冻结时 W14 先用 0.5 小时补齐，再实跑，挤出的挑战另约。复核可共用时，空出的 1.5 小时优先补 04A |
| 04A 到 W13 仍未完成 | W14–15 选一次可用的 1.5 小时缓冲 | 不与其他补验重叠。仍无空档则 T05 和 T06 延期 |
| W14–20 缺设备、未见题或复核人 | 先用挑战时段补缺失的前置证据，独立考核另约 | W18 集成前置未齐时先用 W19 时段补缺，仅演练可用子链。W20 缺独立复验时先审计已完成项，T23 和完整计划均待验 |

G01 缺入口、G02 缺兼容适配器时继续口试和其他实验，记录受影响岗位与补测日期。版本改变时只重验受影响的证据，按[章节规则](README.md#章节验收)标记 refresh_due。周交付、模块和实验按实际结果记 passed / partial / blocked。

## 双周复盘

W04–05 第一次，之后在 W07、W09、W11、W13、W15、W17、W19 周末用[同一份周复盘](templates/WEEKLY_REVIEW.md#双周复盘)校准，W16、W20 按[门禁](#阶段门禁)另验。只重估未完成的工作，不用坐满的小时抵扣未过的实验。

1. **看 W16 章数。** 用本周末有效 L2 及以上的唯一章节数减去两周前的数，再除以 2。用剩余章数除以这个净速度，向上取整。W16 前再用剩余章数除以距 W16 的周数，得到所需周均。抽检、复习和重复提交不增加章数。
2. **看两个截止日。** 分别估算 W16 首轮、W20 完整计划还需的主动工时及其中的实验工时。包含未过项的实现、排错、分析、重试与尚未启动的必做项。周容量各取近两周实耗均值与后续可持续预算的较小值。两类剩余工时分别除以对应容量，向上取整取较长者，避免重复相加。
3. **落到日期。** 首轮还要取章数所需周数与首轮工时周数的较大值，完整计划不能早于首轮。由本周日顺推整周，再按关键前置、设备和复核人的实际档期往后校正。岗位另看实测缺口与剩余场次。已清零的项按 0 周，仍有欠账却无记录或速度非正时写「待估」，不要报确定日期。

例如 W05 末仅 12 章有效，起点 2 章，近两周净增 10 章，即每周 5 章。余下 72 章距 W16 只有 11 周，每周需约 6.55 章。按现速仅章节覆盖就要 15 周，到 W20 才能完成。此时应立即重排下两周，保留未通过项。

任一目标预计超期、关键交接连续两周未过或下一项无可用档期，都要写下补验任务、被替换项、工时和新的核验日。保留原目标日，预测与实际通过日分列。
