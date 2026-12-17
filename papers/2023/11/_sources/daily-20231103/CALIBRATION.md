# 2023-11-03｜首批候选非作者校准

只核本报告已经落正文的九项及它们的具名日期线索。北京时间来源窗为 11-02，参照[同期 CS 原榜](https://web.archive.org/web/20231102010932id_/https://arxiv.org/list/cs/new) New/Replace 标记；PDF 首页、仓创建与提交时间不代公开日。未验收整日、未改 Books。

| 材料 | 独立核对与应保留的采用边界 |
| --- | --- |
| #5 [Diversity and Diffusion v1](https://arxiv.org/html/2311.00056v1#S2) | §2/Table 1 固定 ResNet-RS-152 模型族，真→真 80.8%，Synset/Disamb→真 23.0/26.3%，合成域内分别 98.5/98.8%。105 类换消歧 prompt 后不能单独给数据多样性做因果归因。§3–4 的 CLIP 一致性与该 ResNet 迁移分开；仅限用于强调真实保留集，不把跨域掉分说成所有合成训练无用。Ch27 已有真实留出、代理与参与训练条件，建议仅报告历史反例。 |
| #34 [DEIS-SN v1](https://arxiv.org/pdf/2311.00157v1#page=4) | 同 CIFAR-10 模型/同 10 NFE，FID 6.44→5.57；高 NFE 退化为近似相同，Appendix C 为 256 样本各 1,000 NFE 校准、与评价不同 seed，需计离线分母。目前[同题会议附件](https://openreview.net/attachment?id=CZOlnMcUVw&name=pdf#page=1)已复见同核心和同数字，另外扩到 LSUN；论坛触发访问验证，不绕过。已查[旧仓确版 README](https://raw.githubusercontent.com/mtkresearch/Diffusion-DEIS-SN/642207c456d8697dcf25b5775c72c12186c442dc/README.md)在 10-31 同题及 workshop 记录外只有待发，历史仓实际回放最早 11-03，不把仓提交或会议月份作正文公开日。需附件当时公开的日级记录或确版独有差额。候选日期维持，未授本窗首发证据或书稿。 |
| #82 [分层 Decision Transformer v1](https://arxiv.org/html/2311.00267v1#S5) | §5.2 value 条件在 diverse 比 play 更有用，另有保持高层后的低层目标消融。Table 2 large-diverse 的 G-ADT/HIQL 65.4/81.2，不能把层级等于优于通用规划，且非语言 Agent 或线上执行实证。[ICLR 同题匿名稿](https://openreview.net/pdf?id=7v3tkQmtpE#page=6)已有同数字与 Fig.3/4 对照；论坛未恢复公开时钟。不要把后来 ICML 2024 当唯一早稿可能。收到带可见性时间的稿件或 v1 相对该稿的确切新差额才重开首发判断，不改既有候选日期，不用于书稿。 |
| #128 [LatentWarp v1](https://arxiv.org/html/2311.00353v1#S5.T1) | 相邻帧 latent 对齐在生成 Query 之前，仍用跨帧 K/V；遮挡/错配按观察选择，不是直接复制全部状态。SD1.5 跑 20 denoise steps 中先 16 步，去对齐→完整的 warp error 3.8→2.9（同 `10^-3`），CLIP-Text 29.79→29.88；形变/遮挡失败与校准费用独立。未给等质量端到端代价，只采受测时间一致性边界。 |
| #133 [Intel 稀疏 GPU 核 v1](https://arxiv.org/html/2311.00368v1#S5) | SDDMM、SpMM 各自与融合执行的口径不同；§5.1 主图对照同 Max 1550 单栈、循环 20 次取最短，主要命中暖 L3，首轮 HBM 另报接近 10% 变慢但未展示。与 oneMKL 同测法只证受限 kernel；跨 V100 引用不是等后端，未得通用模型 TFLOP/s 或尾时延证据。 |
| [DeepSeek-Coder 同期项目确版](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e/README.md) | 实见仓级训练数据、16K window 与 fill-in 接口；[issue #3](https://github.com/deepseek-ai/DeepSeek-Coder/issues/3)正文是当日疑问，不证污染事实，回复延至 11-04；作者记录的两个同期 PublicEvent 只作仓公开锚。保留仅报告，技术路线与权重一一可用、16K 任务实证、2024 正式论文均不倒填。本回执未另跑模型。 |
| #430 [YaRN v1](https://arxiv.org/html/2309.00071v1) → [v2 App. A.2](https://arxiv.org/html/2309.00071v2#A1.SS2) | 温度机制与频段插值本身在 v1；固定 (s=8) 与 7B、896 条 16K 文档、按 2048 token 切片的扫描只在 v2。各位置 PPL、受控回读均值与真实任务分开；不从最大测试长度及平均率得边界能力，不给通用温度。Ch22 已把位置可定义与有效利用分开，正例限本报告版本差额。 |
| #381 [PTQD v3](https://arxiv.org/html/2305.10657v3) → [v4 Table 4](https://arxiv.org/html/2305.10657v4#S5.T4) | 旧步感知混精不复计。LDM-4/250 步/256px/RTX 3090 的新执行对照为 FP32 5.46s/FID 5.05，W8A8 2.68s/4.02，MP 2.45s/6.44。W4A8 缺快速算子，实跑 MP 是 W8A8/W4A4；纯 W4A4 只有时延，不能与旧配置 FID 拼。保实际执行格式 vs 宣称位宽，生产 batch、并发和 SLO 未披露。 |
| #421 [rail-only v2](https://arxiv.org/html/2307.12169v2#S3.SS1) → [v3 附录 D](https://arxiv.org/pdf/2307.12169v3#page=16) | v2 §3 已有 rail-only 与转发边界，v3 新增将分析模型与既有测量对读及 Eq. 20–22 附录，不能签自建拓扑的验证。按其前两式在假设远端耗时主导、参与项近似相等时，新增快速域耗时除旧慢速域耗时比例为 `CS/CF`；原 Eq. 22 印 `CF/CS`。只记录版本内冲突及定性转发边界，未证瓶颈模型可部署或定量正确，不将争议式入 Books。重开只需确版勘误或与模型条件对应的可核结果。 |

本回执覆盖九个已有主表项：七个有界的必要证据复核，两条同核心日期需隔离。正文后半精确候选、高信号排除和作者落稿状态待继续，具体见日报 §5。不要把此页作为 §6 签收。

## 第二批定点：量化执行、文本接口和外推

复核者：本对话，非原日报作者。沿用同期 510 位榜，以下只核具名项和精确版本；不以提交日代公开，不重读无关主题。核过该批独立证据后再写到报告的部分，由报告作者或另一个非写入者核落稿，未代签全天。

- **#190 [CPU INT4 v1](https://arxiv.org/html/2311.00502v1#S3.SS3)：仅考虑新计时对照。** 论文作者 10-27 [公开运行时文](https://medium.com/intel-analytics-software/efficient-streaming-llm-with-intel-extension-for-transformers-runtime-31ee24577d26)已经明确 4/8-bit 权重、实际 INT8 等计算、AMX/VNNI 和间接 KV，不重收同机制。该文的 streaming 相关资源与 [论文 §3.3 表 3](https://arxiv.org/html/2311.00502v1#S3.T3) 新的 32 输入/32 输出、4th Gen Xeon next-token 对照不同；同 group32 的 GPT-J 6B 是 22.99 对 31.62 ms，GPT-NeoX 的大倍率则跨 group，稳定候选只支持同精度配置与后端绑定。表 2 的 group 标注不一致；不从该分数比较推出等质量或归因单一优化。只准窄范围报告该确版对照，不写为 CPU INT4 首发，不改 Ch49 已有格式与运行消费者结论。
- **#233 [De-Diffusion v1](https://arxiv.org/html/2311.00618v1#S4.T2)：只准备独特定量差额。** [作者 10-30 固定项目页](https://raw.githubusercontent.com/dediffusion/dediffusion.github.io/863fdd17953bc42faea6aa880ac5d30cef0878ab/index.html)已有固定扩散 decoder、可读表示、重建/VQA 示例，链接为占位，未见表 2 的数字。项目首页 10-29～11-03 的 exact CDX 首个 200 为 11-03 09:05:35Z（北京亦 11-03），只作页面可访问上界。v1 §3 冻结 decoder，§4.2 用同一 PaLM 2-L 消费不同文本，表 2 名义 0-shot VQAv2 65.2 对人标 63.1，OKVQA 57.0 对 59.0；所谓 0-shot 仍含无图语境的格式示范，附录 B.2 改其数量会改结果。窄收这一受限比较时明确不重收通用机制；不称无损或等 token/等训练预算。先对窗内网页 diff 和同题正式稿检查表 2 独特早公开，尚未写入正文或 Books。
- **#253 [Attention Alignment v1](https://arxiv.org/html/2311.00684v1#S5.SS3)：有界评价准入。** §4 用最大概率（Pmax）或熵对齐短窗的注意力集中度，属于模型内部 attention temperature，不是输出采样温度、位置编码更换或注意力复杂度优化。表 6 在 Flan-T5-XXL、30 文档固定含 golden doc 的设定，Pmax 的七位置平均 52.4→54.0，末位 61.2→59.1，熵组 53.4 不是同法。校准样本与推理都需计算，不把位置分解的变化当成解决所有 Lost-in-the-Middle。[后发 NAACL](https://aclanthology.org/2024.findings-naacl.10/)不倒填；现有 [Ch22 温度/外推对照](../../../../../books/part-02-model/22-long-context.md) 已有同长度校准与独立任务比较，建议仅报告。
- **#349 [Energy Transformer v2](https://arxiv.org/html/2302.07253v2#A4.SS2)：日期与新增证据分别处理。** v1 Appendix F 已有 TUDataset；v2 App D.2 表 7 的五个 GNNBenchmark 是 arXiv 版本差额，CIFAR10 排名弱且图片被图化、加入边重建损失，不从单表推出 Transformer 结构因果；训练的 validation 选择与 100 个测试评价不能当成 100 次独立训练。又在 [NeurIPS 的同题公开 PDF](https://openreview.net/pdf?id=MbwVNEx9KS#page=22)找到同该表，论坛要求验证，精确 CDX 从 02-01 到 11-03 实返 `[]`，不绕过验证、不以 PDF 现可读性判早公开。只有该表确版当时公开的材料或可定位、尚未在同稿出现的实质差额能重开；暂不作为本窗正面证据或入 Books。

## 续跑五项独立准入与原件复核

复核者：`h23_1103_pre_review`（非本批报告写入者）。局部结论：五项的准入和确版必要证据通过；另独立核了一个重复排除。协调者转回以下更正并由作者落实为日报 §3/§4；该复核发生在落稿前，不能当落稿后检查或全日验收。

- **#55 [Survey v1](https://arxiv.org/html/2311.00208v1#S7.SS1.SSS1)：** 只用 §7.1.1/表 1，严分 parity 分类可识别与低 KL 生成、hard/soft 类型、`i/n` 与 LayerNorm 的假设，不引用后续版本 §5.1，不宣称现代 decoder 不可能。
- **#103 [Frame Selection v1](https://arxiv.org/html/2311.00298v1#S4.T1)：** 实验是 COCO fine-tuned BLIP，4×A40、batch 4；所有预采帧先过 ViT，不能以帧选择推出均省编码。单帧与多帧的方向反转和表 2 的交互计时仍成立；仅报告。
- **#171 [Syllogisms v1](https://arxiv.org/pdf/2311.00445v1#page=5)：** PaLM 2 四尺度；打乱九项后生成、剔不匹配项再多数读出；可推出仅 27/64。图 4 是变量在两前提中的排列及结论方向，不是换前提次序。保对展示轴的有界反例及已有覆盖。
- **#197 [PIXEL v1](https://arxiv.org/html/2311.00522v1#S5.T2)：** UDP 微调需要词位置对齐，相关训练策略在微调时条件一致；这不是 UDP 在不同渲染微调上的直接反证。GLUE 表 3 的错配对照可用；仅报告。
- **#246 [Morphological Knowledge v1](https://arxiv.org/html/2311.00658v1#S5)：** 同 32K 对照的 NER 升、HeQ 退成立，64K 词表可追回或反超部分指标，不能声称等原文曝光；保已有覆盖。
- **#183 [9 月 ACL 会稿](https://aclanthology.org/2023.tllm-1.7.pdf) vs [arXiv v1](https://arxiv.org/pdf/2311.00475v1)：** 条件距离、人评和 PPL 的同核心证据已较早公开，排除重复，不把 arXiv New 计作新贡献。
