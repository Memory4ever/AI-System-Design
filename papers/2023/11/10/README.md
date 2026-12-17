# Daily Research — 2023-11-10

**规范：** V3
**窗口：** 2023-11-09 ～ 2023-11-09
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:27:23+08:00

## 1. 结论

LongQLoRA 可在训练用局部 Attention、测评仍用全局 Attention；前者装得下不证明有效长文能力。梯度剪枝的效果受稀疏模式限制，2:4 与无结构结果并不等价，但该候选已有同题早稿疑点，不作本窗正面证据。已有独立首批回执，未改共享 Books，未验收整日。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Data Partnerships](https://openai.com/index/data-partnerships/)原公告是征集与计划，无当窗交付的训练集或具体机制；Research exact CDX 200 空。 | 受阻 | 已定向判断具名公告；还缺同期可检索 Research 列表。 |
| SRC-ANTHROPIC | [同窗 08 日 16:40:30Z 研究原件](https://web.archive.org/web/20231108164030id_/https://www.anthropic.com/research)，[gzip](../_sources/daily-20231110/raw/anthropic-research-20231108164030.html.gz) 解压 82,784 bytes；当时可见研究索引含 10-24 Constitutional AI、10-23 sycophancy 及较早条目。 | 已检查 | 最新可见日期只是该索引切片，不证明没有其它通道或稍晚 11-09 才出现的发布。 |
| SRC-GOOGLE-AI | [Google Research 当月索引](https://research.google/blog/2023/11/)和 [CAIR](https://www.research.google/blog/responsible-ai-at-google-research-context-in-ai-research-cair/)原文的治理/应用回顾，暂无可影响本项目的新通用机制；同期量子材料范围外。 | 未完成 | 需 DeepMind Publications 与 Google Research 具名学术原件，博客不代全集。 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/research/publications/) 同窗 exact CDX 200 空；按视觉语言、开放模型和机制检索。 | 受阻 | 无可信历史目录，待同窗有证时钟的具名发布或连续索引。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)已定位入口；mPLUG-Owl2 为阿里另一模型项目，不拿它代 Qwen。 | 未完成 | 当窗官方历史页和精确仓分支仍待取。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)当窗 exact CDX 200 空。 | 未完成 | 继续对 Coder/LLM 当窗仓史和具名产物，不由空快照报零。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)及 [作者仓](https://github.com/MoonshotAI) 待恢复本窗。 | 未完成 | 续查官方长上下文技术页、工具/模型历史变化。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问该来源。 | 受阻 | 仅明确解除才恢复；TEAL 来自当日 arXiv 的 WeChat AI 作者稿，不是从暂停源发现。 |
| SRC-ZAI | [研究页](https://www.zhipuai.cn/zh/research)当窗 exact CDX 200 空。 | 未完成 | 继续 ChatGLM3/CogVLM 当窗历史，不断言无发布。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)入口；同窗有效历史 payload 未取。 | 未完成 | 复取现目录实际条目与当时公开稿，不借相邻日填补。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)与 [官方仓](https://github.com/PaddlePaddle/ERNIE)已定位。 | 未完成 | 继续同窗目录、仓史或确版产物。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 不外推到非 MiMo 来源。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)同窗 exact CDX 200 空；按 ABAB、长上下文和模型系统主题。 | 受阻 | 缺历史可列目录或具名正面证据。 |
| SRC-ARXIV | [同期原榜、首批与排除](../_sources/daily-20231110/DISCOVERY.md)：267 New、47 Cross、205 Replace。 | 未完成 | 其他首批条目待校准，后续题摘、Cross 与版差未闭合。 |
| SRC-OPENREVIEW | [MALMEN 具名论坛](https://openreview.net/forum?id=L6L1CJQ2PE)及形成于后的出版 PDF 只证明同核心线索。 | 未完成 | 需早期可访问的同核心确版及公开时钟，绝不绕过验证。 |

## 3. 候选与判断

以下为已定点核对证据的作者拟准入，不是最终家族数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ASR SLD v1](https://arxiv.org/html/2311.04534v1) | 2023-11-09 | 对离散输入施加软分布而非完全遮盖或硬 CE，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TEAL v1](https://arxiv.org/pdf/2311.04589v1) | 2023-11-09 | 借离散共同接口让冻结文本骨干读写多模态，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongQLoRA v1](https://arxiv.org/html/2311.04879v1) | 2023-11-09 | 同权重切换推理 Attention 暴露训练与使用边界，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AutoChip v1](https://arxiv.org/html/2311.04887v1) | 2023-11-09 | 用编译与验证反馈迭代，保留盲测失败和成本，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GBLM-Pruner v1](https://arxiv.org/html/2311.04902v1) | 2023-11-09 | 梯度校准可补权重及激活指标，但受稀疏模式约束，2 + 2 + 2 = 6 | 受阻 | 暂缓：同题 ICLR 稿含相同对照，保留原 arXiv 事件日，不作本窗正面证据。 |
| [RoFormer v5](https://arxiv.org/html/2104.09864v5) | 2023-11-09 | 重要修订：纠正向量化旋转末对索引及附录相位等式；不重复评分 | 深入完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13 的二维旋转矩阵](../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转) |
| [TSLD v2](https://arxiv.org/html/2308.06744v2) | 2023-11-09 | 重要修订：纠正精度标签并补较大模型的蒸馏基线空格；不重复评分 | 深入完成 | 仅报告：修复横向比较的条件，不是新蒸馏机制或训练加速。 |

## 4. 证据与知识整合

### [ASR SLD v1](https://arxiv.org/html/2311.04534v1)

§3–4 和 Table 1–2：晚融合 decoder-only GPT2，在 CE 之外为离散语音 token 增加平滑的目标分布约束。LibriSpeech WavLM test-other WER 7.0（mask）、7.2（CE）、6.7（SLD），HuBERT 则 6.6、6.4、6.1。硬 CE 在 HuBERT 已改善，而 WavLM 的 KL-only 也达到 6.7，不能说组合两项在各档均不可少。仅测所选 tokenizer 上的 ASR WER，不延伸至吞吐或音频生成，不改 Ch23。

### [TEAL v1](https://arxiv.org/pdf/2311.04589v1)

§§3–4 区分模态 tokenizer、语言骨干和输出模态 decoder：后者仍承担特定空间/时序的解码，不因统一 token 就消除。COCO Table 1 在作者列同 `0 PT/0.6M FT` 下，CIDEr 128.8 vs LLaMA-Adapter v2 的 122.2，但 baseline 引自原报告，无每项同训练实现的实跑核验；129M PT BLIP2 145.3 不是等预算对照。作者采用既有 tokenizer 和训练 adapter 模块；冻结骨干并不证明零训练/部署代价或通用优势，仅报 Ch23 的接口取舍例。

### [LongQLoRA v1](https://arxiv.org/html/2311.04879v1)

§§2–3 的 Position Interpolation、QLoRA 与 shifted attention 本身都沿已有机制。Table 6 固定 7B、1000 steps、RedPajama 训练，测评从局部换全局，PG19 PPL 8.51→7.96、Proof-pile 3.07→2.73。§3.2 披露长长度与短长度的权重量化口径不一，不能把跨长度数据都视为同精度趋势；Table 3 的全微调 LongLoRA 在 8K Proof-pile 7.93，优于 LongQLoRA 7.96。只采训练省资源与测试能读上下文之外的局部质量对照，不认为已证明 12K 通用任务、部署吞吐或现成后端兼容。

### [AutoChip v1](https://arxiv.org/html/2311.04887v1)

§§III–VI Table IV 把一次生成、不同时长的反馈循环和全历史/近一轮分别比较。120 个 HDLBits 任务以既定 Verilog 编译/仿真 testbench 判断；表中合并模型设置在 5 轮和 10 轮的排序并不单调，额外 token、编译与仿真付费，未做等工具预算的因果保证。成功定义是给定测试达标，不覆盖功能规格全部行为、时序收敛或硬件验收。仅采用正常设计验证的分责，不作安全攻击能力陈述。

### [GBLM-Pruner v1](https://arxiv.org/html/2311.04902v1)

§2/3.1：在 128 段各 2,048-token C4 calibration 算梯度，为权重/激活剪枝敏感度加一阶项；无权重更新并非无反传。§3.2 Table 2 的 WikiText 验证：无结构 50% 多组优于原方法，2:4 往往被 SparseGPT 反超，4:8 的模型依赖另看；§3.3 单任务趋势也不一致。五个重抽组数据只支持所试 7B/50% 的校准稳定性；A100 40/80 GB 是实验设备，不意味着有同质量真实批量/延迟收益。不用其为通用稀疏执行背书。

### [RoFormer v5](https://arxiv.org/html/2104.09864v5)

[v4](https://arxiv.org/html/2104.09864v4) 与 v5 的旋转矩阵和实验结论没有新增变化；新版附录把最后一个 pair 的正弦支按其矩阵修为 `(-x_d, x_{d-1})`，还纠正 Appendix A.1 式 (26) 的投影下标以及有向相位差。直接照抄旧的逐元素式最后两坐标会算错，但没有证实常用 kernel、模型权重或性能变过；[Ch13 的二维矩阵](../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转)已给正确映射，无需写入，待非作者核已有覆盖。

### [TSLD v2](https://arxiv.org/html/2308.06744v2)

[v1](https://arxiv.org/html/2308.06744v1)已有按教师置信度加权的蒸馏方案。v2 §5.1/表 1 的 PTB PPL 对照将全精度、W4 PTQ 和 W2 QAT 的激活标签由 32 改为 16，原有数值并未随标签跳动；新增 L2L+Logit GPT-2 0.8B `17.80`、OPT-6.7B `11.75` 等原表空缺。v2 的训练实验标 A100 40 GB，早版附录 A100 80 GB 的 10,000 次单 kernel 计时不是该训练对照。没有相同配置重跑的证据，不从纠错推出节省显存或吞吐。

## 5. 缺口与下一步

- [三项具名确版续查](../_sources/daily-20231110/DISCOVERY.md#三个具名-v1-的归属续查)已分别定位 mPLUG-Owl2、Circuit Probing 和 DAMEX 的关键反例，均有具体窗前线索，继续判限定的原件增量，不复读无关全文。MALMEN 先核具名论坛首次可读，防御污染评价继续非操作性证据与代表排除。
- [Replace 确版核](../_sources/daily-20231110/REVISION_REVIEW.md)：#317 RoFormer 的确版纠错和 #441 TSLD 的精度标签与测试条件已列 §3–4；#459 PB-LLM 为命名改动，#502 LSS 的正文证据未变。后两项送独立排除复核，不重收早版或把正文一致外推成形同字节。
- 首批[非作者定点回执](../_sources/daily-20231110/CALIBRATION.md)支持 #441 的重要修订与 #317 的已有覆盖；#267 的同题公开归属未决，只有其确版可见日期或 v1 独有实质差额到手才重开，不把现有候选移日。尚待按范围补核前条 #459/#502 的独立排除与其他具名来源。
- 继续逐源实际入口，CDX 空保恢复条件，Books 只在共同确认原章确有新论点且协调写前/写后后由授权者写。目前无实际 Books 产出。

## 6. 复核

[非作者首批回执](../_sources/daily-20231110/CALIBRATION.md)核六项实稿与一项新修订，发现一项可能的先行同稿并隔离。此次仅此切片；高信号排除、其余候选和来源仍未进入整日验收。
