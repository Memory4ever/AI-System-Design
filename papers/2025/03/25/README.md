# Daily Research — 2025-03-25

**规范：** V3
**窗口：** 2025-03-24 ～ 2025-03-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:57:08+08:00

## 1. 结论

38 项正式证据及 Books 决定已通过整日独立复核，含六项重要修订；1 项整合、6 项已有覆盖、31 项仅报告。Qwen 32B 仍仅是版本事件，未披露匹配对照。DeepSeek 的新旧部署配置确有表示差别，只有可复查的公众发布归属待证；保在 §5、不作为第 39 项。已核切片不声明全源无遗漏。

2:4 激活稀疏的训练边界由实际稀疏轴和反向保留规则决定，不能从前向局部加速推完整训练；稀疏 teacher 缓存的目标偏差与吞吐应分别核算，尤其不能把有限样本自归一当成一般无偏。后者的 [Ch28 段落](../../../../books/part-04-training-system/28-pretraining.md#L426)已通过[独立写后复核](../_sources/daily-20250325/INDEPENDENT.md#sparse-logit-sampling-实际写后复核)。

## 2. 来源覆盖

[原件路径、时钟与停点](../_sources/daily-20250325/SOURCES.md)；[首批交接](../_sources/daily-20250325/DISCOVERY.md)；[后续队列](../_sources/daily-20250325/REVIEW_QUEUE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 03-21／03-25 相邻卡；解析官方 RSS 1,434 项，窗内一条 Leadership Updates 非技术。外部红队白皮书在 2024-11-21 已有原公告和全文。 | 已检查 | 限实际 Research Index／RSS 与具名旧稿。 |
| SRC-ANTHROPIC | [独立实查的 03-27 News 原档与 03-25 Research 原档标签](../_sources/daily-20250325/INDEPENDENT.md#03-25-整日非作者签收) | 受阻 | News 夹窗而 Research 只是有限策展切片，仍缺可定日完整 Research 当期部分，不重试限流路径 |
| SRC-GOOGLE-AI | DeepMind Publications p3 的当日 Gensors 是 2501.15727v1 旧稿；Google Research 3 月 Blog 近窗 03-21／03-31。 | 受阻 | 本窗 Google Pubs CDX 空，不证明目录中的零。 |
| SRC-META-AI | Publications p9 实见 03-24 Data Taggants 官卡，对应 2410.09101v1；Blog p5 和精确旧 Research 路径 CDX 按窗限界。 | 受阻 | 北京 03-24 07:46 只有可用索引，原件已知限流未重试；仅签实际可读目录。 |
| SRC-QWEN | Blog p3 的 Qwen2.5-VL-32B 发布为北京 00:00:04；资产仓提前创建，已单独核公告、图表与旧技术报告。 | 已检查 | 无 32B 同条件训练对照或实际效率边界；不借旧报告补机制。 |
| SRC-DEEPSEEK | 03-24 API 日志、资产固定树与 03-25 自托管官文按不同工件复核；定点比对新旧 tokenizer 配置。 | 受阻 | 只隔离该资产同窗公开归属；提交与可见性不同，不推托管应用或准确率 |
| SRC-MOONSHOT | Kimi Blog 03-03／04-07，日志 02-17／04-07。 | 已检查 | 只覆盖博客／日志；官仓无同窗可定日目录，不泛扫提交。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，无请求。 | 受阻 | 用户解除后定点重开。 |
| SRC-ZAI | Research 现首屏到 GLM-ASR-Nano 附近，官仓只核具名 04-14 GLM-4-32B。 | 受阻 | 缺当期 Research 页。 |
| SRC-BYTEDANCE-SEED | 两种 2025 官方 API 切片；paper 页实见 ID246 DORA，回指旧稿；v3 提交已经北京次日。 | 已检查 | 非全部博客历史。 |
| SRC-BAIDU-ERNIE | 旧博客现模板，精确路径 CDX 空；定点确认 03-16 4.5/X1、04-02 X1 企业 API、04-25 Turbo。 | 受阻 | 缺近窗旧技术目录，企业 API 窗外。 |
| SRC-XIAOMI-MIMO | 官方技术史显示首个公开推理模型在 2025-04，资产时间亦在 04-30 北京。 | 不适用 | 仅注册 MiMo 线。 |
| SRC-MINIMAX | 英文 Research、中文博客及 Agent Tech Blog 现行入口；具名 Speech-02 04-02。 | 受阻 | 缺当期 Research 和 Agent 旧列表。 |
| SRC-ARXIV | 03-24 原榜 485 New／50 Cross／322 Replacement；按主题核 31 New + 1 Cross 和 6 个实质修订，另抽核代表性排除 | 已检查 | 限实际分层、候选、具名修订，不转成全榜逐项队列 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Token-Level Uncertainty-Aware Objective](https://arxiv.org/html/2503.16511v1) | 2025-03-24 | Token MLE 选择与保留 OOD 的参考蒸馏分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保有限分位、参考模型和 OOD 反侧，不设通用课程 |
| [2:4 Activation Sparsity](https://arxiv.org/html/2503.16672v1) | 2025-03-24 | Forward 2:4 激活约束和 backward 稀密分流；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 正反六个 GEMM 的稀疏 operand 与重排](../../../../books/part-04-training-system/28-pretraining.md#L707) |
| [Chain-of-Tools](https://arxiv.org/html/2503.16779v1) | 2025-03-24 | 冻结 LLM、可训练触发和工具检索、ICL 参数生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78 已有分责，未见可独立采用的行为边界 |
| [Sparse Logit Sampling](https://arxiv.org/html/2503.16870v1) | 2025-03-24 | Top-K teacher 偏差、维持支持和梯度期望的条件；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 固定离线 teacher 的稀疏目标](../../../../books/part-04-training-system/28-pretraining.md#L426)，独立 POST 通过 |
| [FastCuRL](https://arxiv.org/html/2503.17287v1) | 2025-03-24 | 将数据长度分段和 rollout 长度上限绑定；2 + 2 + 1 = 5 | 标准完成 | 仅报告：联合变化与局部验证支撑不足以单立日程规则 |
| [Assessing Consistency and Reproducibility in the Outputs of LLMs](https://arxiv.org/pdf/2503.16974v1) | 2025-03-24 | 同输入重复及不同输出尺度下的一致性反例；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具体封闭 API 对照，不改变 Ch66 的评价身份与重复测量约束 |
| [OS-Kairos](https://arxiv.org/html/2503.16465v1) | 2025-03-24 | 按逐步置信预测提议转交，再分别验不同协助方；2 + 2 + 2 = 6 | 标准完成 | 仅报告：转交置信不等动作授权，表文冲突不采效率增量 |
| [KVShare](https://arxiv.org/html/2503.16525v1) | 2025-03-24 | 用语义近邻候选编辑部分 KV 并补算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：近似非精确，缺可核 TTFT 和隔离保证 |
| [EDiT](https://arxiv.org/html/2503.16726v1) | 2025-03-24 | 区分图内压缩注意力和图文关系的精细注意力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 分账不变，端侧是单 forward |
| [Does Chain-of-Thought Reasoning Help Mobile GUI Agent?](https://arxiv.org/html/2503.16788v1) | 2025-03-24 | 静态定位与交互闭环可有反向排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：服务和提示协议同改，不能归因于 CoT 或用 token 倍率推费用 |
| [SamuLLM](https://arxiv.org/html/2503.16893v1) | 2025-03-24 | 经验长度模拟联选并行和共置、运行期纠偏；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 的离线模板和运行期分配](../../../../books/part-05-inference-system/56-inference-scheduling.md#L636) |
| [Token Dynamics](https://arxiv.org/html/2503.16980v1) | 2025-03-24 | 独立运动图经注意力回填到紧凑视频 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：map 需消费，保长视频回退，不按 LLM token 比例推全成本 |
| [Halton Scheduler](https://arxiv.org/html/2503.17076v1) | 2025-03-24 | 以空间覆盖次序换置信选位，保持不可逆 commit；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选位代理有指标回退，不升为默认位序 |
| [UniCon](https://arxiv.org/html/2503.17221v1) | 2025-03-24 | 条件 adapter 直接输出并切掉主干的反传路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 由可训练路径确定是否反传](../../../../books/part-04-training-system/30-lora.md#L149) |
| [A Recipe for Generating 3D Worlds From a Single Image](https://arxiv.org/html/2503.16611v1) | 2025-03-24 | 用显式点云约束新视角 inpainting；2 + 2 + 1 = 5 | 标准完成 | 仅报告：可重建视角，不是可执行动力学 |
| [iFlame](https://arxiv.org/html/2503.16653v1) | 2025-03-24 | 多尺度 mesh 序列改变 attention/state 更新频率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 mesh 序列的局部组合，不外推 attention 收益 |
| [DyWA](https://arxiv.org/html/2503.16806v1) | 2025-03-24 | 用历史局部观测估 dynamics 条件以调制闭环模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部实机数据不认证物理 latent 或跨环境可用 |
| [TEMPO](https://arxiv.org/html/2503.16929v1) | 2025-03-24 | 时序负例难度与 pre-SFT 偏好阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有跨版本反侧，不把阶段推广为普适顺序 |
| [NSVD](https://arxiv.org/html/2503.17101v1) | 2025-03-24 | 固定总 rank 分给校准加权主项和权重残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：rank 分配有移域代理证据，缺执行选型证据 |
| [FactSelfCheck](https://arxiv.org/html/2503.17229v1) | 2025-03-24 | 将跨采样一致性检查下沉至事实并反馈纠错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：事实标注/成本与独立真值不混算 |
| [Capturing Individual Human Preferences with Reward Features](https://arxiv.org/html/2503.17338v1) | 2025-03-24 | 学习共享奖励特征并适配个体系数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 共享 reward basis 与少样本个体适配](../../../../books/part-04-training-system/31-rlhf.md#reward-basisjury-与时间权重是三种不同状态) |
| [OpenVLThinker](https://arxiv.org/html/2503.17352v1) | 2025-03-24 | 从 caption 种子 SFT 转入视觉 RL、再采下一轮监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模态和训练阶段联合变化，不作默认次序 |
| [PANEL](https://arxiv.org/html/2503.17363v1) | 2025-03-24 | 步级语言 critique 作为搜索选择的额外信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件性收益，额外推理预算与独立核验仍需支付 |
| [When Debate Fails](https://arxiv.org/html/2503.16814v1) | 2025-03-24 | 同模型讨论会放大所选题集的错误先验；3 + 2 + 2 = 7 | 深入完成 | 仅报告：讨论不构成独立验证，特定议程不推广 |
| [Audio LMs Least Privilege](https://arxiv.org/html/2503.16833v1) | 2025-03-24 | 上游只放行所需模态信号与输出端拒答并不等价；2 + 2 + 1 = 5 | 深入完成 | 仅报告：许可和防御案例，未证可复用过滤器 |
| [LoRASculpt](https://arxiv.org/html/2503.16843v1) | 2025-03-24 | 联合处理连接器和主干低秩适配的遗忘；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据集上的保留对照，未证稀疏执行或跨任务净收益 |
| [Minority-Aware Adaptive DPO](https://arxiv.org/html/2503.16921v1) | 2025-03-24 | 按估计噪音对偏好样本调权和设 margin；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能把弱化少数标签等同尊重真实少数偏好 |
| [Diverse Creative Writing](https://arxiv.org/html/2503.17126v1) | 2025-03-24 | 多候选集内的偏离度进入偏好权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：摘要人评和创作多样性代理 |
| [GDE](https://arxiv.org/html/2503.17142v1) | 2025-03-24 | 组合视觉概念按几何因子拟合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：平均和最弱组效果不同，不能识别语义因果 |
| [SafeMERGE](https://arxiv.org/html/2503.17239v1) | 2025-03-24 | 适配后有选择地合并防护并双线验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：相对防御改善不等恢复基线安全 |
| [Beyond Semantics](https://arxiv.org/html/2503.17349v1) | 2025-03-24 | 区分视觉 token 重排、norm 和中层几何信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断不识别唯一因果，保反指标 |
| [Decouple and Track](https://arxiv.org/html/2503.17350v1) | 2025-03-24 | DiT 运动与外观分工及轨迹一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：源片拟合、分项指标和背景耦合限制 |
| [MBQ v2](https://arxiv.org/html/2412.19509v2) | 2025-03-24 | 重要修订，不重复评分：新低位 kernel 与 prefill/decode 分项实测 | 深入完成 | 仅报告：阶段反侧不能据以选单一精度 |
| [LazyDiT v3](https://arxiv.org/html/2412.12444v3) | 2025-03-24 | 重要修订，不重复评分：新时延—质量比较及层内两类算子的消融 | 深入完成 | 仅报告：实测边界，不给跳算通用收益 |
| [Unlearning after Quantization v3](https://arxiv.org/html/2410.16454v3) | 2025-03-24 | 重要修订，不重复评分：转换后对更多忘却方法的防御评估 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 交付制品另验](../../../../books/part-06-ai-infrastructure/72-security.md#L100) |
| [ToolPrefer v2](https://arxiv.org/html/2406.07115v2) | 2025-03-24 | 重要修订，不重复评分：增补含不可解分支的 GPT judge 协议 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与版本](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3703) |
| [STP v4](https://arxiv.org/html/2502.00212v4) | 2025-03-24 | 重要修订，不重复评分：更正预算行，增补形式化忠实与命题正确的双验 | 深入完成 | 仅报告：受限抽样与版内数值，不泛化语料错误率 |
| [DITTO v2](https://arxiv.org/html/2302.03086v2) | 2025-03-24 | 重要修订，不重复评分：新像素连续控制、horizon 消融与配置 | 深入完成 | 仅报告：离线模仿的模拟差额，不授通用 horizon |

## 4. 证据与知识整合

### [Token-Level Uncertainty-Aware Objective](https://arxiv.org/html/2503.16511v1)

v1 §§3–5、Fig.3–6 把 dropout ensemble 对 aleatoric/epistemic 的分析与实际训练代理分开：使用当前高 loss 的 25% **响应 token** 做 masked MLE，不是直接观测 epistemic uncertainty；随机、文档级、entropy 与 RHO 为比较。§4.2 的 AlpacaEval 局部对照支持高 loss 选择，§4.3 明写 MLE-only 可损伤 IF-Eval/其它任务；其它位置的 soft target 来自同数据以 vanilla MLE 微调的模型，不是未接触数据的 base。小模型、rank-32 LoRA、Qwen2.5-7B-Instruct judge 束缚适用范围，25% 是作者选例。§5 说明 full forward/backward 仍在。仅报告：[TRAIN-SFT Ch29「从固定 Mask 到有条件的监督分配」](../../../../books/part-04-training-system/29-sft.md#从固定-mask-到有条件的监督分配)已分开可见历史、受监督位置与梯度预算；有限分位和参考模型对照不另立普适课程。

### [2:4 Activation Sparsity](https://arxiv.org/html/2503.16672v1)

v1 §§2–3、Table 1、Figs.3–6、Appendix A。只在已有足够零值的 Squared-ReLU 之后让第二个 FFN GEMM 消费 2:4 激活，首个 dense GEMM 不在这个收益内。反向约简轴改变，朴素重稀疏有质量损失；作者用高稀疏 95% feature 对应稀疏 GEMM 与剩余 5% dense GEMM、排列、前向 mask 约束和最初 1k 步 dense warm-up。质量证据为 1.5B／DCLM 63B token 的**模拟稀疏**训练：dense Squared-ReLU perplexity 2.651，组合 2.652；移除行排列 2.919，移除相应反向稀疏约束则发散。局部 FP8 rowwise FFN forward 与 split GEMM 上限约 1.3×，不是这次训练的全程实测。已有覆盖：[TRAIN-PRETRAINING Ch28](../../../../books/part-04-training-system/28-pretraining.md#L707)明确正反六个 GEMM 独立选 weight/activation operand，已有 SquaredReLU、列分组、token router、batch 行重排、dense warm-up／恢复和净成本条件；不声称后续变体复刻本版 95/5 配方。该具体早期验证留报告，不更改 Ch49。

### [Chain-of-Tools](https://arxiv.org/html/2503.16779v1)

v1 §§3.1–3.3、4.1–4.3、Tables 2–3。以冻结 LLM 的末 token hidden state 做训练好的调用门控和 query/tool 对比检索；选工具后用 ICL 生成参数并解析，调用结果进入后续回答。仍需训练小组件、工具描述/向量和随步门控，不是零训练也不是绕开执行边界。未见工具 STQuestions 的 837 个关系上 top-1 10.41%、top-5 33.68%；ToolkenGPT 的 top-1 为 0，不等于前者可自动使用开放工具。FuncQA multi-hop 未净领先。AGENT-TOOL-CALLING Ch78 已有候选检索、候选命中与实际参数/授权验收的分责；这版关系检索成绩只做版本对照。

### [Sparse Logit Sampling](https://arxiv.org/html/2503.16870v1)

v1 §§2.1–2.2、3.4、4.1–4.4、5.1–5.2、Appendix A.4/A.6。Top-K 硬截断会改变目标 support；在 full log-softmax 的 teacher KD 中，对固定学生 logits，soft target 替换直接改变 CE 对 logits 的梯度。若按 teacher 概率采样并用频率形成 target（proposal=teacher），样本频率在抽样重复的期望恢复 teacher，A.6 的条件成立。**不采用一般自归一无偏：** §3.4 还写了先乘 p/q 再按样本总权重归一；对一般 q ≠ p，有限样本平均不等普通 importance estimator。本报告反例：只抽一次时归一后权重恒为 1，期望就是 q 而非 p。无偏也不是每个固定缓存或训练轨迹与 FullKD 一样；均匀抽样在作者稳定性实验中发散，样本少方差仍大。§4.2 的约 4° 只是一份全局 batch 的 300M 参数梯度对照；§4.4 在 8 H100、300M/3B student、3B/8B teacher 下的训练吞吐相对 FullKD 为 2.6×/1.73×，仍慢于 CE 的 2.9×/1.77×。teacher 生成、落盘与复用摊销另计。已在 [Ch28](../../../../books/part-04-training-system/28-pretraining.md#L426)窄整合目标的支持集、梯度期望/方差和成本边界；不与 Ch29 的 reverse-KL 补尾混用，[实际实稿与双肩已独核](../_sources/daily-20250325/INDEPENDENT.md#sparse-logit-sampling-实际写后复核)。

### [FastCuRL](https://arxiv.org/html/2503.17287v1)

v1 §§2.1–2.2、3.2–3.5、4.1–4.2、Tables 1–3。DeepScaleR 本已有逐步扩窗；这里改变的是用输入长短代理推理长度，同时给阶段配不同样本总体与更长窗口。§4.1 的同 8K Short／Short+Long／Long 实验只部分检验数据分段与 clip ratio／response length，不识别完整阶段日程的单一净因果。评测用 32,768 生成上限、temperature .6、top-p .95，通常 16 samples。Table 2 对 DeepScaleR 均分 57.0→57.5，AIME24 **43.1→43.1**，与摘要“全部胜过”不一致；Table 3 的约 860/1750 是统一 batch128 的计步口径，设备配置也不同，不作 GPU-hour 或墙钟加速。TRAIN-GRPO Ch33 已说明 rollout 长度预算、截断与训练人口必须分别测，当前只记本配置的联合日程证据。

### [Assessing Consistency and Reproducibility in the Outputs of LLMs](https://arxiv.org/pdf/2503.16974v1)

CS Cross，v1 2025-03-21 提交，当日榜公开；HTML 404 后实读精确 PDF §§3.1.6–3.1.9、4.1–4.2、5.2–5.3。零样本、temperature=0、其余默认，50 轮跨天且主动换 seed；这是部署条件下输出稳定性，不测固定 seed／固定后端的 bitwise 复现。GPT-4o-mini 在 Table 4 的二类全 50 轮一致 96.18%，五类为 55.66%；五类 Fleiss κ 又低于旧 GPT-3.5-turbo（0.86/0.91），是按任务分层而非相信新版普遍更稳的局部反例。摘要语义近不等长度稳定；§5.2 的 5 轮聚合降低的是派生长度统计波动（约 8.5%→3% MARD），不等生成了一份更正确摘要；§5.3 的下游是模拟，对象与预算不能推广。不同 seed、服务变更与任务不完全交叉，不识别漂移来源；所有重复调用和指标计算需计价。PLATFORM-EVALUATION-SYSTEM Ch66 已把评估身份与重复稳定性分开，本作只记有限反例，不作金融建议或写入 Books。

### [OS-Kairos](https://arxiv.org/html/2503.16465v1)

[§§4–5、Tables 2–5](../_sources/daily-20250325/BATCH2_EVIDENCE.md#35-os-kairos)：置信度只提议是否转交，不许可动作。Table 4 的真机 32%/70% 对应 GPT-4o 协助与人工协助，不是无人闭环提升；人工步数同表为 229、正文为 429，不采用效率结论。

### [KVShare](https://arxiv.org/html/2503.16525v1)

[§§4–5、Table 1](../_sources/daily-20250325/BATCH2_EVIDENCE.md#88-kvshare)：相似度只提议编辑和补算候选，不能继承精确 prefix 身份。Qwen2.5-7B 全算→KVShare，WMT19 BLEU 0.3801→0.3576、SAMSum ROUGE-L 0.2234→0.2933，方向相反。文中预告的 §5.3 未出现，不采 TTFT、无损或跨租户复用主张。

### [EDiT](https://arxiv.org/html/2503.16726v1)

[§§3–4、Fig.5](../_sources/daily-20250325/BATCH2_EVIDENCE.md#189-edit)：图内用线性近似，图文交互仍用点积注意力。2.2× 是 MM-EDiT 相对自家 MM-DiT 底座的特定手机、4-bit 单次 DiT 前向，SANA-MM-DiT 同场稍快；不能和 RTX 3090 整图去噪混算。

### [Does Chain-of-Thought Reasoning Help Mobile GUI Agent?](https://arxiv.org/html/2503.16788v1)

[§§3–4、Fig.4](../_sources/daily-20250325/BATCH2_EVIDENCE.md#221-mobile-gui-的-cot-对照)：静态定位、AndroidWorld 闭环与逐任务翻转分别看。服务模式、提示和输出格式同时变；Claude 3.11–14.78× 是作者的可数 token 对照，不是墙钟、费用或另一厂未披露的推理 token。

### [SamuLLM](https://arxiv.org/html/2503.16893v1)

[§§4–5](../_sources/daily-20250325/BATCH2_EVIDENCE.md#279-samullm)：先估长度建离线计划，再用阶段状态修正。8 张 A100 下有 1.0× 工作点；§5.5 未知输出长度时估计误差为 6.5–38.7%、均值 25.6%，都不是线上尾延迟。须另计调度和换配置费用。

### [Token Dynamics](https://arxiv.org/html/2503.16980v1)

[§§3–4、Tables 4–6](../_sources/daily-20250325/BATCH2_EVIDENCE.md#324-token-dynamics)：最终 token 短仍须处理原帧、提取并融合聚类图。Table 4 的 13.08 token 与 57.72 属同一动态配置；Table 5 的 LongVideoBench 39.34 和 VideoMME 38.15 是另两项回退，不拼成同预算普适增益。

### [Halton Scheduler](https://arxiv.org/html/2503.17076v1)

[§§3–4、Table 1、Appendix H](../_sources/daily-20250325/BATCH2_EVIDENCE.md#369-halton-scheduler)：固定空间次序只改选位，不改取值或不可逆提交。同 705M、32 步时 FID 下降而 IS/precision 回退；不由空间距离推条件独立，不设默认位序。

### [UniCon](https://arxiv.org/html/2503.17221v1)

[§§3–4、Appendices B/C](../_sources/daily-20250325/BATCH2_EVIDENCE.md#426-unicon)：由 adapter 直接承担输出才切断底座后部反传，并非只冻结权重就能做到。仍有底座前向；单卡、部分预计算的训练收益不外推去噪推理，保留 Canny/SR 失败切片。

### [A Recipe for Generating 3D Worlds From a Single Image](https://arxiv.org/html/2503.16611v1)

[§§3–5，Tables 2–3](../_sources/daily-20250325/BATCH3_EVIDENCE.md#142-3d-worlds)：先用点云显式限制新视角补全；表注指标有口径冲突，超过约 2 m 更难，遮挡背面不能可靠恢复。不把视觉重建当 action-conditioned world model。

### [iFlame](https://arxiv.org/html/2503.16653v1)

[§§3/5，Tables 1–3](../_sources/daily-20250325/BATCH3_EVIDENCE.md#159-iflame)：按坐标、顶点、面分级更新状态；完整组合 KV 6.6→0.8 GB，但只交错/简化的模型仍慢于完整注意力时延，不能独归注意力替换。

### [DyWA](https://arxiv.org/html/2503.16806v1)

[§§3–4，Tables 1–4](../_sources/daily-20250325/BATCH3_EVIDENCE.md#232-dywa)：训练可见特权状态、部署只见局部历史；单视角带来的差额大于已知多视角。真机 34/50 vs 18/50 是所测配置，不作安全或开放泛化保证。

### [TEMPO](https://arxiv.org/html/2503.16929v1)

[§§2–3，Tables 1/3/4](../_sources/daily-20250325/BATCH3_EVIDENCE.md#297-tempo)：构造时序难度和阶段先后是不同选择，原 2B VideoMME overall 55.2→55.1，外部架构也有指标逆向。

### [NSVD](https://arxiv.org/html/2503.17101v1)

[Eq.5–6、Tables 1–4](../_sources/daily-20250325/BATCH3_EVIDENCE.md#380-nsvd)：校准主项与原权重残差分享 rank 预算，部分移域 PPL 改善而标定域仍微退；不从式中 FLOPs 推实际 kernel 性能。

### [FactSelfCheck](https://arxiv.org/html/2503.17229v1)

[§§3–5、App.B](../_sources/daily-20250325/BATCH3_EVIDENCE.md#431-factselfcheck)：事实图用于定位需改写处，重复输出不提供真值。事实级 Table 4 是模型标注，纠错的相对 +35% 不等检测准确率 +35 pp。

### [Capturing Individual Human Preferences with Reward Features](https://arxiv.org/html/2503.17338v1)

[§§4–5/7](../_sources/daily-20250325/BATCH3_EVIDENCE.md#471-reward-features)：共享 basis 与个体权重分责已由 Ch31 承载；本 v1 的合成 rater/奖励模型代理不给真实人口外推，同家族后出的样本复杂度结论不补入。

### [OpenVLThinker](https://arxiv.org/html/2503.17352v1)

[§4、App.A](../_sources/daily-20250325/BATCH3_EVIDENCE.md#479-openvlthinker)：caption→文本种子 SFT→原图 GRPO→新监督的信号阶段不同；初始 SFT 明显退步，最终分数不独归循环或某个数据来源。

### [PANEL](https://arxiv.org/html/2503.17363v1)

[§§2–3，Tables 1–2](../_sources/daily-20250325/BATCH3_EVIDENCE.md#485-panel)：逐步生成语言评语供选择，部分量尺不优于答案级评语；pass@k 不匹配候选、评语、打分的总成本，不能签为通用搜索优势。

### [When Debate Fails](https://arxiv.org/html/2503.16814v1)

[§§4/6、Tables 2–3](../_sources/daily-20250325/BATCH4_EVIDENCE.md#234-when-debate-fails)：同模型在预选题集放大错误，指定 Fibonacci 错答 0.700→0.900；视角变动不等独立验证，尤其不能把整套议程的变化归到单一机制。

### [Audio LMs Least Privilege](https://arxiv.org/html/2503.16833v1)

[§§4–6 防御范围](../_sources/daily-20250325/BATCH4_EVIDENCE.md#245-audio-lms-least-privilege)：上游不收集与下游拒答分责；授权任务需要非词汇信号时转录也会丢任务能力。不把案例作部署安全保证。

### [LoRASculpt](https://arxiv.org/html/2503.16843v1)

[§§3–4、Tables 1–3](../_sources/daily-20250325/BATCH4_EVIDENCE.md#250-lorasculpt)：连接器和主干适配都有遗忘风险，目标分数改善仍未追平源 zero-shot；稀疏适配参数本身不证明实际稀疏执行。

### [Minority-Aware Adaptive DPO](https://arxiv.org/html/2503.16921v1)

[§§4–5、Tables 2–3](../_sources/daily-20250325/BATCH4_EVIDENCE.md#292-minority-aware-adaptive-dpo)：降低估计的少数标签权重是降噪设计。合成反标的改善不认证真实少数偏好，真实数据的 Aes 与 HPS 都有未胜对照。

### [Diverse Creative Writing](https://arxiv.org/html/2503.17126v1)

[§§4–7、Tables 2–3](../_sources/daily-20250325/BATCH4_EVIDENCE.md#389-diverse-creative-writing)：多样性权重依赖多候选集，人工对照只验摘要，不能认证完整输出质量或扩大为通用偏好目标。

### [GDE](https://arxiv.org/html/2503.17142v1)

[§§3–4、App. D.5](../_sources/daily-20250325/BATCH4_EVIDENCE.md#395-gde)：几何因子拟合能改变部分组合读出，最弱组微升时平均可能下降；提取概念与拟合另付成本，也不识别真实语义因果。

### [SafeMERGE](https://arxiv.org/html/2503.17239v1)

[§§2–4、Table 1](../_sources/daily-20250325/BATCH4_EVIDENCE.md#436-safemerge)：防御指标下降但未回安全基线，仍要对实际合并制品独立验效用和防御；只采对照，不复现有害内容。

### [Beyond Semantics](https://arxiv.org/html/2503.17349v1)

[§§3–6、Tables 1–4](../_sources/daily-20250325/BATCH4_EVIDENCE.md#476-beyond-semantics)：投影后重排不抹去上游编码的几何，norm 干预也有空间子指标退步；不能由总体分数倒推抹掉相对相位或唯一因果。

### [Decouple and Track](https://arxiv.org/html/2503.17350v1)

[§§3–4/12、Table 2](../_sources/daily-20250325/BATCH4_EVIDENCE.md#477-decouple-and-track)：同底座运动和外观分项有改善，逐源拟合仍付费；异底座对照不证全胜，前背景耦合及轨迹质量限制部署。

### [MBQ v2](https://arxiv.org/html/2412.19509v2)

[v2 §§3.3、4.4、Tables 2/8/9](../_sources/daily-20250325/REVISION_EVIDENCE.md)：7B 特定配置 W4A8 prefill 更快但 decode 慢过 W3A16，W4A8 的 OCR 指标也退更多；5.0× 是单 GEMV 形状。精度、批次与质量口径不能合成单一端到端倍数。

### [LazyDiT v3](https://arxiv.org/html/2412.12444v3)

[新增 App. A.2–A.4](../_sources/daily-20250325/REVISION_EVIDENCE.md)：近时延下可择不同质量点，另一对照的 FID/运算量方向不一致；MHSA 与 FFN 复用不能合成单一分配策略，本次不改现有 Ch49 跳算合同。

### [Unlearning after Quantization v3](https://arxiv.org/html/2410.16454v3)

[新增 App. J/M](../_sources/daily-20250325/REVISION_EVIDENCE.md)：不同方法/基准的差额支持转换制品要重新验忘却与保留效用，不从不同预算的文献对照签通用删除；Ch72 已覆盖。

### [ToolPrefer v2](https://arxiv.org/html/2406.07115v2)

[新增 B.1/Table 5](../_sources/daily-20250325/REVISION_EVIDENCE.md)：判通过的分支包含 judge 认定用可用 API 不可解；换判分版本、工具可用性人口也有变化。不把新版 Pass Rate 当执行完成率。

### [STP v4](https://arxiv.org/html/2502.00212v4)

[新版 Tables 2/3、B.3](../_sources/daily-20250325/REVISION_EVIDENCE.md)：保持 128-sample 的同版比较，不能混用旧版预算行。20 个训练未证例只发现特定形式化和命题真值反侧，不提供全数据误标率。

### [DITTO v2](https://arxiv.org/html/2302.03086v2)

[App. B–E、Fig.4](../_sources/daily-20250325/REVISION_EVIDENCE.md)：新像素连续控制与 horizon 消融；图注只支持作者为模拟人口报告的相近峰值，不能当 H=15 跨环境最优或真机验证。

[作者 Books 定点对比](../_sources/daily-20250325/BOOKS_HANDOFF.md#其余暂定项的实际-owner-比对)记录上列九个曾待定项的真实邻段和决定，只有 Sparse Logit 的授权段发生实际书稿更改。

## 5. 缺口与下一步

本窗终态保留项 不用于正面证据、Books 或无遗漏断言；按条件定点重开。

- Anthropic Research、Google Pubs、FAIR、Z.ai、ERNIE、MiniMax 的旧目录只读到部分；混元用户暂停不访问。[精确重开入口与条件](../_sources/daily-20250325/SOURCES.md#外部边界定点补查)保留原始限制，不换路重试。
- [DeepSeek 模板](../_sources/daily-20250325/SOURCES.md#deepseek-0324-部署资产定点重开)需能证明该固定配置实际在 03-24 公开的来源，复核后仍不以次日自托管说明补日期或采纳模板结论。

## 6. 复核

复核者：主协调 Codex（非作者）。

结论：通过

[整日非作者签收](../_sources/daily-20250325/INDEPENDENT.md#03-25-整日非作者签收)核源样本、日期归属、38 项证据和处置、必要修订、范围与防御性排除，以及 Sparse Logit 的 Ch28 单项实际写后。V3 仅验结构与一致性。
