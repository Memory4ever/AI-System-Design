# Daily Research — 2023-11-11

**规范：** V3
**窗口：** 2023-11-10 ～ 2023-11-10
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:36:25+08:00

## 1. 结论

Prompt Cache 的预编码片段可省首 token 时间，但模块位置稳定不意味着旧 KV 看到了实际前文；PIM 即时量化在模拟设备上以按需重建交换显存容量和吞吐。两项已获独立核查，书稿已有对应边界。后批补入摘要偏好采样与扩散架构搜索的边界；另两项发现窗前同核心线索，不按 arXiv 上榜直接计首发。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research)同窗 exact CDX 200 空，以模型、工具、系统为主题。 | 受阻 | 需同期正文目录或具名发布；未拿前日发布代替。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)同窗 exact CDX 200 空，按模型和可靠性查。 | 受阻 | 需当窗官站列表或可证日期具名研究。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/11/)及 [DeepMind 具名条目](https://deepmind.google/research/publications/35526/)所见健康和行为模拟按领域排除。 | 未完成 | 这些条目不覆盖其余通用系统研究来源。 |
| SRC-META-AI | [Fairness 原页](https://ai.meta.com/research/publications/step-by-step-to-fairness-attributing-societal-bias-in-task-oriented-dialogue-systems/)标 11-10、[同稿 arXiv](https://arxiv.org/abs/2311.06513v1)晚于本窗；FAIR Publications exact CDX 200 空。 | 受阻 | 需官网同稿首次公开可见的同期证据；不使用精度只有日的不同本地口径强定 BJT。 |
| SRC-QWEN | [官方仓 release 时间线](https://github.com/QwenLM/Qwen)真实见 10-17 INT8 与晚于窗的 11-30 72B/1.8B。 | 未完成 | 缺当窗 Qwen、Qwen-VL 历史制品与技术页检查。 |
| SRC-DEEPSEEK | [研究主页](https://www.deepseek.com/)exact CDX 200 空。 | 受阻 | 待官网可恢复原件及 Coder/LLM 当窗主分支具体差异。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和 [官方仓](https://github.com/MoonshotAI)为长上下文/Agent 入口。 | 未完成 | 本窗技术稿或分支查询未闭。 |
| SRC-TENCENT-HUNYUAN | 按用户授权保持暂停，未访问该来源，#193 不据原榜恢复该项目。 | 受阻 | 仅用户解除暂停才复取。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)exact CDX 200 空；[官方历程](https://www.zhipuai.cn/en/about)只支持既有发布时段。 | 受阻 | 需目标日仓差量与具名确版，当前目录不能报零。 |
| SRC-BYTEDANCE-SEED | [官方研究目录](https://seed.bytedance.com/en/research)入口，尚未闭合当前窗口。 | 未完成 | 取 2023 带日期实体以及当窗公开证据。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)与 [作者仓](https://github.com/PaddlePaddle/ERNIE)为当日需核入口。 | 未完成 | 仍需恢复目标窗口历史、实际论文和制品。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 不外推非 MiMo 工作。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)同窗 exact CDX 200 空，按当期 ABAB 与训练/效率主题。 | 受阻 | 待当窗官方历史入口或具名原件，无档不报零。 |
| SRC-ARXIV | [同期榜单和首批准入](../_sources/daily-20231111/DISCOVERY.md)：276 New、40 Cross、196 Replace。 | 未完成 | 后续题摘与重要修订、日期疑点和独立复核见 §5。 |

## 3. 候选与判断

现有八项记录，含一项日期保留；[首批非作者核查](../_sources/daily-20231111/CALIBRATION.md)覆盖原六项，后两项还需非作者复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Prompt Cache v1](https://arxiv.org/html/2311.04934v1) | 2023-11-10 | 结构定义的片段 KV 复用以跨模块语义近似交换首 token 时间，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)已定义独立文档块的近似共享与回退。 |
| [LooGLE v1](https://arxiv.org/html/2311.04939v1) | 2023-11-10 | 把依赖证据分布与输入长度刻意分开测，2 + 2 + 2 = 6 | 受阻 | 暂缓：同题 ICLR 稿含相同任务与实验，保留原 arXiv 事件日，不作本窗正面证据。 |
| [Prompt Sketching v1](https://arxiv.org/html/2311.04954v1) | 2023-11-10 | 将后续固定模板片段的分数计入当前变量筛选，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PIM JIT Quantization v1](https://arxiv.org/html/2311.05034v1) | 2023-11-10 | 训练低精度副本从持久驻留改为消费前成形，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md)已分高精度权威、暂存生命周期及读前依赖；只留模拟比较。 |
| [dINT PTQ v1](https://arxiv.org/html/2311.05161v1) | 2023-11-10 | 分辨校准长度、双量化缩放和保小值的数值路径，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LCM-LoRA v1](https://arxiv.org/html/2311.05556v1) | 2023-11-10 | 将已有少步一致性蒸馏保存为可与同基座既有风格更新组合的权重增量，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Preference Agreement in RLHF v1](https://arxiv.org/html/2311.04919v1) | 2023-11-10 | 固定人类比较样本数后，高一致过滤与保留难例使 reward model 学到不同质量信号，2 + 2 + 2 = 6 | 标准完成 | 仅报告：摘要评测对照不确立跨人群过滤阈值。 |
| [DiffNAS v1](https://arxiv.org/html/2311.04950v1) | 2023-11-10 | 用 teacher blocks 先评估低成本骨架再重训，并与近 MAC 预算的随机骨架对照，2 + 1 + 2 = 5 | 标准完成 | 仅报告：不足以改写一般扩散步预算或上线时延假设。 |

## 4. 证据与知识整合

### [Prompt Cache v1](https://arxiv.org/html/2311.04934v1)

§2.3、§3–4：固定位置的文本模块独立生成 K/V，复用时拼接并为私有新片段计算状态。位置相容不是相同完整因果前缀；被缓存历史先前看不到别块，不能用位置修正补回跨模块 Attention。§5.4 的 4090/Llama 7B 3K 样例在已缓存的合成条件由 900→90ms TTFT，后续约 32ms/token 不变。§5.5 的 16-bit KV 估算 70B 每千 token 约 2.5 GB，物化、驻留、H2D、缓存命中及隔离边界仍要算；不外推 GPU、batch 或净吞吐，没有复现。作者 Books 写前建议为已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 独立文档块的近似复用](../../../../books/part-05-inference-system/47-pagedattention.md)已经明确完备 prefix 才可精确等价、位置处理不能恢复跨块上下文；本稿的 PML 是该约束的历史实例，不补写成现代默认 cache。

### [LooGLE v1](https://arxiv.org/html/2311.04939v1)

§3 隔离证据散布问题和短依赖问题，§4 Tables 4–5 并列词面、语义、模型判分和人工核验。长文摘要中 GPT4-32K 不保证超过 GPT4-8K，尚混上下文处理与服务配置；检索对局部问答不代表全局依赖保真。作者用 post-2022 文档降低泄漏疑虑，不等于可证明训练隔离。仅作为 Ch66 协议一例。

### [Prompt Sketching v1](https://arxiv.org/html/2311.04954v1)

§§2–4 中 Var/BeamVar 候选在跨模板固定文本时也计似然，区别 API 顺次求解与单纯保证输出合法。Table 2 Llama-2 Chat 13B 的 GSM8K BeamVar 0.353 对传统 CoT 0.276，但 AQuA BeamVar 0.255 低于 CoT 0.2908。搜索宽度、分数访问、模板构造，以及统计长度归一化成本均存在，不能视黑盒同调用预算或保证未来约束可满足。只报 Ch51 解码策略边界，早公开线索另见 §5。

### [PIM JIT Quantization v1](https://arxiv.org/html/2311.05034v1)

v1 §§2–4 的方向性格式会让正反传所需的行向和列向副本同时占用容量。保留高精度 master，在消费者前物化所需方向，依赖 HBM bank 映射和 PIM/GPU 重叠时间。Fig.10–12 是性能模型，BF16→MX6 的 **训练吞吐下降估计** 平均 1.6%、mega-lm-8.3B 最高 5%；MX4 的 2.4% 是该组平均，并非训练质量或全设定上限。以只常驻一个低精度方向的基线比较，MX6 平均容量优势 6.7%，不借双副本口径。§5.6 的 FP32 master 量化更慢，计算不足以遮蔽时需提前两层准备，临时驻留不是零。训练状态的权威/副本/读取约束已见 [Ch39](../../../../books/part-04-training-system/39-zero.md)，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)只承接硬件模型与实测的边界，本次不改书。

### [dINT PTQ v1](https://arxiv.org/html/2311.05161v1)

§§3–4 使用权重与 activation 共同误差来选缩放，再分别考察长度和近零量化格。Fig 1 中 OPT-6.7B 与 LLaMA-7B 的 activation 随长度行为并不相同；Table 2 的 7nm 1GHz MAC 对照为 dINT4×INT8 面积 44.57 对 INT8×INT8 的 86.33 平方微米、功耗 0.0624 对 0.1595 mW，并非 GPU kernel 或系统倍率。§5 的质量是模型/任务/量化选择下的局部证据，不把质量对照和 MAC 综合结果相乘。仅保 Ch49 的历史分支。

### [LCM-LoRA v1](https://arxiv.org/html/2311.05556v1)

§3 Table 1 的 SDXL 3.5B 全量参数对 197M LoRA 可训练参数不是 GPU 峰值显存精确比；Fig 3 用已训练的风格增量与蒸馏增量组合、无需再训该合成物，但 baseline scheduler 与合成 scheduler 同时变化，图片示例不隔离所有收益或证明跨无关基座泛化。采用候选仅是本窗论文公开新增命题；早期权重记录见 §5，不声称制品首发。本稿以 Ch24 历史对照暂仅报告。

### [Preference Agreement in RLHF v1](https://arxiv.org/html/2311.04919v1)

[§3.1](https://arxiv.org/html/2311.04919v1#S3.SS1) 从相同 TL;DR 来源各取 2,000 对比较，按一组看标注一致率的选法训练四个 reward models。§4 Table 2 的最优 checkpoint 中，分布采样的专家相关性 coherence/relevance 为 .54/.74，对高一致组 .35/.51；但事实 consistency 方向反转为 .35 对 .75。下游 Fig. 5 是 T5-small 对 TL;DR 的 ROUGE，并非同一人群的人类偏好验收；各组同时根据可用重复标注数采样，不能仅归因为质量差异或单一阈值。只保留对 [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 的局部反例，不把随机或分布采样写成通用最优。

### [DiffNAS v1](https://arxiv.org/html/2311.04950v1)

[§§4–5.3/Table 1](https://arxiv.org/html/2311.04950v1#S5.SS3) 用定宽 teacher 的中间表示独立评估候选 block，所搜的小骨架随后需重训并把监督从中间层推向原去噪目标。CIFAR-10 比较近 MAC 的 S2(linear) 与 Random(linear)，DDIM-50 FID 4.56 对 5.41，但 DPM-20 为 4.69 对 4.62，排名不保序；同一 S2 去掉联合蒸馏的 DDIM-50 FID 为 5.24。训练每个子块、搜索与最后重训须分账；MAC 降低不等墙钟，采样步数、质量与硬件均不能移植。仅报告特定骨架和训练预算。

## 5. 缺口与下一步

- #15/#40 的标准审阅已入 §3–4，待非作者复核；[后批的两个早发对照](../_sources/daily-20231111/DISCOVERY.md#四项具名材料的定点复取)分别对应 #264 同题匿名稿与 Cross #280 早期制品/会议摘要，暂不计整家族首发。#42 检查 dclib 是否更早公开同核心；#251 对照 SDXL 早期权重与本窗 PDF 的不同事件；Meta 需可限定 BJT 的确版公开材料。
- 继续 [后续 New/Cross 与 Replace](../_sources/daily-20231111/DISCOVERY.md#排除与下个停点)，看 #414/#420/#457/#506/#512 相邻版和高信号防御排除；未核的不能当作零。机构具体恢复范围见 §2。
- 首批[独立复核](../_sources/daily-20231111/CALIBRATION.md)判 Ch47 和 Ch39 已有覆盖，PIM 的 1.6% 仅吞吐下降估计。LooGLE 只在取得 `rtzUW1FU3H` 的确版公开可见日期、当时正文或可定位的 v1 独有实质差额时重开；不把论坛验证当无早稿，也不搬移原候选日期。#42、#251 的历史制品复核还要继续，未写共享 Books。

## 6. 复核

[六项已落首批的独立回执](../_sources/daily-20231111/CALIBRATION.md)已核必要证据及两处已有覆盖，记录一项同题日期疑点。暂不覆盖未列候选、高信号排除、重要修订或全日来源；本日未签收。
