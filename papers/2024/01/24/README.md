# Daily Research — 2024-01-24

**规范：** V3
**窗口：** 2024-01-23 ～ 2024-01-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T10:44:54+08:00

## 1. 结论

本窗 31 个材料家族已独立复核（深入 8、标准 23），其中 3 项是重要修订。CaraServe 的冷 adapter 请求路径与形式结果的量词边界分别整合到 Ch56、Ch4，并通过独立写后复核；TetriInfer 的交接和容量边界已有覆盖；其余 28 项仅报告。Temp-LoRA 的当日 v1 被官方撤回，不评分、不采用。未恢复的机构目录与精确早稿见 §5，不作为本窗无遗漏证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，1,444 项至 2015-12-11；核 2024-01-25 新 embedding/API 与 01-16 grant 更新之间 | 已检查 | 可见索引中无当窗入选；不以 RSS 模板时间证明精确上线 |
| SRC-ANTHROPIC | [01-23 00:43Z News 回放](https://web.archive.org/web/20240123004341id_/https://www.anthropic.com/news)实际可展开，顶部卡 01-14、12-19；历史 Research 仅找到 01-19 的捕获，现站日期参数未给出有界 01-23 完整切片 | 受阻 | News 回放未覆盖窗口剩余时段；需同期 Research/News 后界、具名原文或官方完整时间切片 |
| SRC-GOOGLE-AI | [Google Research 一月档](https://research.google/blog/2024/01/) 01-26→23→18；01-23 [Exphormer](https://research.google/blog/exphormer-scaling-transformers-for-graph-structured-data/)为已发表机制重述。[正式目录年度页](https://research.google/pubs/?category=2024&sort=publication__year)与[跨日后回放](https://web.archive.org/web/20240124020413id_/https://research.google/pubs/)未提供逐日边界；[DeepMind News p10](https://deepmind.google/blog/page/10/)到 January 2024 后进入 2023，当前 Publications p6/p7 参数返回同页 | 受阻 | Google Research 日级切片、DeepMind 日期分页及 SpatialVLM 更早正文可见性；见 §5 |
| SRC-META-AI | [FAIR Publications p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20)目标日期夹在 01-25→01-18 之间；[Engineering 一月档](https://engineering.fb.com/2024/01/)当月 01-18→01-11 | 已检查 | 所见主题切片无当窗新机制，不等全站零 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml)44 条，01-25 Qwen-VL→01-23 [Introducing Qwen](https://qwenlm.github.io/blog/qwen/)；Qwen 主管线 1 条为[联络渠道更新](https://github.com/QwenLM/Qwen/commit/d275e5b91ae726779e24f437ff38bd85d16cec80)，Qwen-VL 同窗主线无记录 | 已检查 | 总览没有分离出的新技术正文或此日可确认的新模型工件，不把原模型重新归档 |
| SRC-DEEPSEEK | [官方 API 更新档](https://api-docs.deepseek.com/updates/)到 2024-05-17；DeepSeek-LLM、Coder、MoE 官仓默认分支的 UTC 窗查询均为空 | 受阻 | 三仓范围不等同期机构目录，需有效历史研究索引或带日期具名原文 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/docs/changelog)无可定位的当期切片；[01-18 Kimi 回放](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)为 React 壳；[组织的官网仓](https://github.com/MoonshotAI/moonshotai.github.io)当窗默认分支查询无记录 | 受阻 | 需当期官方研发发布档或具名技术原件 |
| SRC-TENCENT-HUNYUAN | 按本批授权保持暂停，未访问 | 受阻 | 仅授权恢复后定点补检 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与[新发布页](https://docs.z.ai/release-notes/new-released)当前截面不含当期切片；历史 ChatGLM3 官仓 UTC 日窗主线为空 | 受阻 | 需同期智谱技术目录或 GLM 具名模型工件的当期原件 |
| SRC-BYTEDANCE-SEED | [2024 年论文分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)：EN 实体 19/18/10、标称 52、40 页 `has_more=false`，早至目录标记 01-18 的 Depth Anything；博客 2/0 到终页、最早十月。定点附核 R749 | 受阻 | 缺 5 个实体及可辨 01-23 的同期目录；旧 arXiv 版与附链不是 01-23 新工件证明 |
| SRC-BAIDU-ERNIE | [千帆 2024 一月档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) 01-24→23→22，23 日为 ERNIE Speed SDK/调优接入；[文心博客](https://ernie.baidu.com/blog/zh/)现站仅 2026 截面，官仓 UTC 日窗主线无记录 | 受阻 | SDK 日志不证明模型首发或机制；需旧技术档或具名模型卡/报告 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://api.github.com/repos/XiaomiMiMo/MiMo)创建于 2025-04-26，核查对象限 MiMo 品牌项目 | 不适用 | 该项目不在历史窗口 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)当前列表非同期；[中文 news p9](https://www.minimaxi.com/api/news?page=9&locale=zh)5 条、`hasMore=false`、最早 2024-10-23 | 受阻 | 需 2024 年 1 月同期技术档或具名原文；不由月级 abab6 线索反推 01-23 |
| SRC-ARXIV | [同期 cs 原榜](https://web.archive.org/web/20240123050300id_/https://arxiv.org/list/cs/new) New 1–572、Cross 573–633、Replace 634–1015 全栏有界主题查询，补看赋予多模态及系统分类的标题、相关题摘与修订；[发现记录](../_sources/daily-20240124/DISCOVERY.md) | 已检查 | N549 有早稿可见性保留项，未用于当日候选、Books 或覆盖断言。未用 Catchup |
| SRC-OPENREVIEW | 按需，只核相同家族：EMO [正式稿](https://openreview.net/pdf?id=4bLXfRd0CX)与 [论坛](https://openreview.net/forum?id=4bLXfRd0CX)、[MathVista 正式稿](https://openreview.net/pdf/787a339a2bb6e601216540a43a659322ff3e4e9e.pdf) | 受阻 | 正式稿可定身份但不能定历史修订首次对外时间；EMO 论坛要求验证，不绕过；不扫整个 ICLR 批次 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SeeClick](https://arxiv.org/html/2401.10935v1) | 2024-01-23 | 截屏定位既是独立训练目标，也是需要独立验收的错误来源；2+1+2=5 | 标准完成 | 仅报告：保留特定离线定位对照，不作执行能力证明 |
| [TetriInfer](https://arxiv.org/html/2401.11181v1) | 2024-01-23 | 固定 prefill 块与按预计输出增长分配 decode，避免分离后仍集中长请求；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 交接调度](../../../../books/part-05-inference-system/55-pd-disaggregation.md#和调度的关系)与 `INFER-SCHEDULING` [Ch56 容量预留](../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation) |
| [CaraServe](https://arxiv.org/html/2401.11240v1) | 2024-01-23 | GPU 继续基座计算，CPU 临时承担正在加载的冷 adapter 的 Prefill 增量；3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 LoRAServe 前](../../../../books/part-05-inference-system/56-inference-scheduling.md#calibration-是在线-routing-state)，主会话写后复核通过 |
| [BANG](https://arxiv.org/html/2401.11324v1) | 2024-01-23 | 图不能常驻时拆开图探索与压缩距离算分；2+1+2=5 | 标准完成 | 仅报告：ANN 边界对照，不是 RAG 端到端证据 |
| [GSM8K-Zero](https://arxiv.org/html/2401.11467v1) | 2024-01-23 | 不需计算的控制题把冗余步骤从正确率中分离；2+1+2=5 | 标准完成 | 仅报告：保局部反例，不设通用推理预算 |
| [Hourglass Diffusion Transformers](https://arxiv.org/html/2401.11605v1) | 2024-01-23 | 用像素域内高分辨局部、低分辨全局替换等分辨率全注意力；2+2+2=6 | 标准完成 | 仅报告：局部架构比较，不修订通用像素与 latent 取舍 |
| [Hallucination is Inevitable](https://arxiv.org/html/2401.11817v1) | 2024-01-23 | 在明确的函数学习模型里限制全域无错保证，不限制所有指定任务；2+2+3=7 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4 UAT 总结链前](../../../../books/part-01-worldview/04-why-models-learn.md#uat-回答能不能表示)，主会话写后复核通过 |
| [MMCBench](https://arxiv.org/html/2401.11943v1) | 2024-01-23 | 常见输入扰动将输出一致性与无扰动质量分开；2+1+2=5 | 标准完成 | 仅报告：相似度评价与跨模态测量口径依赖代理 |
| [CMMMU](https://arxiv.org/html/2401.11944v1) | 2024-01-23 | 原生中文多学科图文题让语言、视觉、知识与答案提取错误可分别观察；2+1+2=5 | 标准完成 | 仅报告：新评价人口，不把错误分层当机制归因 |
| [Anisotropy Is Inherent to Self-Attention](https://arxiv.org/html/2401.12143v1) | 2024-01-23 | 未训练块偏置干预和 Q/K 轨迹挑战长尾交叉熵的唯一成因解释；2+1+3=6 | 标准完成 | 仅报告：观察不构成自注意力普遍必然性 |
| [APT](https://arxiv.org/html/2401.12200v1) | 2024-01-23 | 同时收缩物理子网与重新分配 adapter 更新预算；2+2+2=6 | 标准完成 | 仅报告：受限稀疏率下的双预算对照，不代替部署验证 |
| [Drop your Decoder](https://arxiv.org/html/2401.11248v1) | 2024-01-23 | 以袋词监督替换 MAE 辅助解码并保留词汇覆盖；2+1+2=5 | 标准完成 | 仅报告：只支持指定稠密编码及检索协议 |
| [PRILoRA](https://arxiv.org/html/2401.11316v1) | 2024-01-23 | 层间预分配不同 rank，并在训练中剪 adapter A；2+1+2=5 | 标准完成 | 仅报告：局部配方，未给出通用最优深度梯度 |
| [Analyzing Task-Encoding Tokens](https://arxiv.org/html/2401.11323v1) | 2024-01-23 | 干预模板与内容访问揭示结构 token 的任务信号；2+1+2=5 | 标准完成 | 仅报告：不是实际可剪 token 集或唯一 ICL 通路 |
| [Blinded by Generated Contexts](https://arxiv.org/html/2401.11911v1) | 2024-01-23 | 一真一假的双来源对照揭示生成内容可能压过正确检索；2+2+2=6 | 标准完成 | 仅报告：条件冲突实验，不授任何来源默认权威 |
| [Binoculars](https://arxiv.org/html/2401.12070v1) | 2024-01-23 | 两语言模型的配对 surprise 比只读自身困惑度更能控制文本可预测性偏差；2+1+2=5 | 标准完成 | 仅报告：受测语域检测器，不作任何个人文本归因 |
| [DITTO](https://arxiv.org/html/2401.12179v1) | 2024-01-23 | 保持生成器冻结，把控制成本转给推理期对初始噪声的可微优化；2+2+2=6 | 标准完成 | 仅报告：受限音乐任务不证明一般生成更快或免训练成本 |
| [Universal Neurons](https://arxiv.org/html/2401.12181v1) | 2024-01-23 | 同家族跨 seed 的坐标复现率与小规模功能干预分离；2+1+2=5 | 标准完成 | 仅报告：不能跨模型家族定义通用神经元 |
| [StreamVoice](https://arxiv.org/html/2401.11053v1) | 2024-01-23 | 训练期教师上下文补偿与服务期因果语音链分离；2+1+2=5 | 标准完成 | 仅报告：特定 ASR、codec 与硬件接口下的流式权衡 |
| [InferAligner](https://arxiv.org/html/2401.11206v1) | 2024-01-23 | 检查保留子模型后能否推理期施加安全约束；2+1+2=5 | 深入完成 | 仅报告：受测防御证据，不能替代输出审计与 fail-closed |
| [RPG](https://arxiv.org/html/2401.11708v1) | 2024-01-23 | 将组合文本的空间归属先变成条件分区，再在生成端按区执行；2+1+2=5 | 标准完成 | 仅报告：局部生成控制不证明规划或编辑闭环通用可靠 |
| [BETA](https://arxiv.org/html/2401.11851v1) | 2024-01-23 | 将二值权重与多精度 activation 的矩阵运算归入同一可配置计算流；2+1+2=5 | 标准完成 | 仅报告：特定 FPGA 与编码器，不作其他后端性能保证 |
| [Temporal Blind Spots](https://arxiv.org/html/2401.12078v1) | 2024-01-23 | 时间邻接真值将日期偏移与固守旧实体区分；2+1+2=5 | 标准完成 | 仅报告：历史问答压力测试，不推断模型真实训练截止 |
| [Nonverbal Abstract Reasoning](https://arxiv.org/html/2401.12117v1) | 2024-01-23 | 视觉与文本条件的分解揭示矩阵谜题得分不是单纯推理能力；2+1+2=5 | 标准完成 | 仅报告：受限题集、不同接口评分不可直接合并 |
| [ReRAM Fault Tolerance](https://arxiv.org/html/2401.11664v1) | 2024-01-23 | 用结构剪枝空列存高位副本，在固定面积内重分配容量与容错冗余；2+1+2=5 | 标准完成 | 仅报告：故障注入对照，不证明硅片可靠性或零成本 |
| [LRP-QViT](https://arxiv.org/html/2401.11243v1) | 2024-01-23 | 用输出相关性估计分配不同层位宽，对照固定精度的精度与预算；2+1+2=5 | 标准完成 | 仅报告：依赖小校准样本和实际后端支持 |
| [Mix Thoughts Distillation](https://arxiv.org/html/2401.11864v1) | 2024-01-23 | 用符号方程、语言、程序提供不同监督，并分别检查路径数量与数据量；2+1+2=5 | 标准完成 | 仅报告：固定教师和数学任务中的局部对照 |
| [Tempo](https://arxiv.org/html/2401.11531v1) | 2024-01-23 | 将明文状态与受保护计算留在受信域，将高负荷算子放至不可信加速域；2+2+2=6 | 深入完成 | 仅报告：SGX 模拟的训练性能和受限威胁模型，不作平台安全资格依据 |
| [Beyond Task Performance v2](https://arxiv.org/html/2310.00647v2) | 2024-01-23 | 扩展到 80B 并用负样本偏差对照挑战组合能力的解释；重要修订，不重复评分 | 深入完成 | 仅报告：应将评价人口和混杂对照绑定，不重算原方法 |
| [EMO v4](https://arxiv.org/html/2310.04691v4) | 2024-01-23 | Eq. 11–13 明确近似上界，新增对照暴露生成质量与真实文本 PPL 的反向变化；重要修订，不重复评分 | 深入完成 | 仅报告：修订改变解释边界，不支持以代理全面替换 MLE |
| [MathVista v3](https://arxiv.org/html/2310.02255v3) | 2024-01-23 | 新增标注非全覆盖且类型异质的明确评价边界；重要修订，不重复评分 | 深入完成 | 仅报告：影响评分解读，不等换新数据或重算模型排名 |

## 4. 证据与知识整合

### [SeeClick](https://arxiv.org/html/2401.10935v1)

v1 §3.1–3.3、§4–5.1、表 1。在 Qwen-VL 上继续训练后，用用户描述到截图目标区域的点命中评估，按设备形态及文字/图标拆开；这些条件有可见的子群落差。LoRA 同时适配视觉编码器和语言模型，训练数据也一起变化，不能把全量增益归给任一独立组件。原固定截图单步对照不能证明线上状态可观察、动作授权、连续控制或任务成功。发现更早项目仓创建记录，是否实际公开过同稿正文的定点检查见 §5。

### [TetriInfer](https://arxiv.org/html/2401.11181v1)

v1 §2.2、§3.3–3.5、§4–5.2。固定大小的 prefill 工作单独排，完成后转交 KV；输出长度桶作为 decode 状态增长的软预估，不是配额或正确性保证。四张 V100 32 GB、OPT-13B、vanilla vLLM 的同一主机对照中，RoCE/NVLink 的跨实例 KV 链路成本采用模拟，不是实机网络尾延迟。§5.2 细分 prefill 排法、预测和 decode 调度；整套方案的端到端差额不能全归某一项。低负荷、预测错或 KV 搬运太贵时，共驻或不依赖预测的保守排法仍成立。

Books 已有覆盖：Ch55 的 [Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机)和调度关系说明谁接手、实际 KV 到达和容量如何验；Ch56 的不确定输出长度一节区分软预测、预留与实际页容量。此处保留 TetriInfer 的受限对照，不重复改书。

### [CaraServe](https://arxiv.org/html/2401.11240v1)

v1 §4 图 7–8、§5、§7.1–7.5、§8。CPU 仅接冷 adapter 的 prefill LoRA 支路；GPU base 不迁移。CPU/GPU 的 activation 合并、总线搬移和同步会消耗冷启节省；adapter 热时留在 GPU。单 A10、Llama2-7B、Poisson 9 RPS、rank 64 的对照中，在作者 Cached 基准之上仍有平均 TTFT 22% 和整请求 9% 开销；这不是冷启成本清零。BGMV 与 MBGMV 分别体现 max-rank 与平均 rank 的不同成本形态；§7.5 八卡调度实测因 CPU 不足用 Cached backend，不能与 CPU 路径的增益拼成同一 SLO 实证。主机 CPU 核数、rank 分布、到达与冷热分布改变结论。

Books 在 Ch56 的 LoRAServe 段之前补了单次冷请求的执行选择：同 revision 加载并行，但以实际就绪而非驻留预测触发切换，保留等待和 GPU 已热路径；未写入 rank 调度的额外推断。

主会话写后复核通过：顺读双时标驻留段、新段和 LoRAServe 段，对照 v1 §4、§7.2、§7.5，确认 CPU 临时增量、GPU 就绪切回、单卡平均 TTFT 较 Cached 高 22%，且八张 A10 的 Cached 调度结果未被用作 CPU 路径的联合实证。

### [BANG](https://arxiv.org/html/2401.11324v1)

v1 §3–4.3、§4.9、§6、§7.1–7.4。主机存图、GPU 上的压缩向量做候选距离估计，再取必要状态排名；需支付 PCIe 往返与近似召回损失。单 A100 80 GB、主机 660 GiB、PCIe 4.0，在图放不下的 billion 数据用相同 recall@10 比吞吐；百万级图可常驻时基础跨总线分支多数不敌 GGNN。图拓扑、搜索参数和 baseline 路径一起变化，结果不是 PCIe 重叠的独立消融，也不是 RAG 查询尾延迟。

### [GSM8K-Zero](https://arxiv.org/html/2401.11467v1)

v1 §2.1–2.2、§3 表 1–2、Limitations。把部分数学题改成原文中可直接读出答案，从而分开是否做了多余计算与答案是否正确。允许不输出 CoT 的提示是另一对照；不能从回答长度反推出每个步骤多余。GPT-4 参与过滤，表 1 对它的满分由构造而来，不是独立效果。原任务分布、实际延迟或何时该加深推理都未由此测量。

### [Hourglass Diffusion Transformers](https://arxiv.org/html/2401.11605v1)

v1 §4.1–4.3、§5.2–5.4 表 1–4、附录表 6。高分辨阶段的邻域 attention 单点成本在固定邻域下有界，下采样后的低分辨阶段用全局 attention，像素域也可让全局计算留在较小网格。图 2/表 1 的每次网络前向 FLOPs 不等训练时间、采样总时间或同质 latent 对照；训练损失加权、容量、采样与数据也要分别绑定。作者展示的 FFHQ 1024 和 ImageNet 256 是不同配置，不能合并为跨分辨率速度结论。

### [Hallucination is Inevitable](https://arxiv.org/html/2401.11817v1)

v1 §3 Definitions 4–8、§4 Theorems 1–3 与对角构造、§5 表 3、§6.2–6.4。模型与训练程序以可计算、全函数等选定条件刻画，形式“幻觉”是输出不等于指定真值。对可枚举模型集合可构造同一个反例目标；一般定理 3 的目标可依赖被考察的模型。不同于“给定每个任务每个模型都会错”，也不给真实分布上的错误率或检索与验证的无效性。枚举输出实验只作另一个受限例子，不证明形式定理直接覆盖所有实际语言任务。

Books 在 Ch4 的 UAT 量词解释与总结链之间只采用定理 2 的受限命题：先定可有效枚举的候选族，各训练阶段均为总可计算函数，再有一个可计算目标使各阶段至少一处不匹配。不展开证明，也不对固定真实任务的误率或弃权、检索增强、外部验证下结论。

主会话写后复核通过：顺读 UAT 量词解释、新段和六级总结链，并核 v1 §3 Definition 8、§4 定理 2 与反例构造的前缀次序。正文只保留总可计算条件下存在反例的量词，不推出现实任务错误率。

### [MMCBench](https://arxiv.org/html/2401.11943v1)

v1 §3.1–3.4、表 1–4、§4。按扰动种类和强度比较图文、语音转换。跨模态分用原输入与受扰输入所得输出的相似性，同模态分用干净输入生成物与受扰生成物的相似性；前者会受评估器本身偏差影响，后者可出现“稳定地错”。图 2 又按扰动类型对最高分归一，不能把雷达面积当通用质量或业务 SLA。

### [CMMMU](https://arxiv.org/html/2401.11944v1)

v1 §3.1–3.3、§4 表 4–6 与图 4。中文原生题涉及图表、视觉符号及领域知识；零样本结果按开放式、多选和难度拆分。图 4 人工审 141 个 GPT-4V 错答，能显示感知、知识、推理和提取都可能失效；该样本不是全体模型或全体问题的因果分解，答案提取和形式适配也是评估的一部分，不与英文 MMMU 同分直接比较。

### [Anisotropy Is Inherent to Self-Attention](https://arxiv.org/html/2401.12143v1)

v1 §3–5、图 6–10、12–13、附录 D。字符模型和非文本 Transformer 仍可发生各向异性；给未训练 BERT 块的输入加共同偏移会改变点积分布与注意力尖锐度。MultiBERT 的训练轨迹支持 Q/K 均值漂移与尖锐度相关，部分头方向相反，弱偏置时效应也弱。仅在 softmax 前加与 key 无关的行常数不会改变同一行权重，不能把 Q/K 均值内积本身当成尖锐度的充分因果机制。没有证明所有架构上不可消除，亦未证明输出几何必须牺牲下游质量。

### [APT](https://arxiv.org/html/2401.12200v1)

v1 §4.1–4.4、§5 表 2–5、§7、附录表 9。遮罩按显著性更新，动态增配尚有收益的 adapter rank；物理删除与仅冻结是两件事。单 A100 的 SST-2 达指定准确率时间与 Llama 2 每步速度不能相除，7B/13B 的推理 batch 又分别为 32/4。附录 13B 的同稀疏率 LoRA+Prune 略优于 APT，T5 的 decoder 分配也可使推理效率略退；不能用更小训练峰值推出通用精度或线上吞吐。

### [Drop your Decoder](https://arxiv.org/html/2401.11248v1)

v1 §3.2、Bag-of-Word 训练、表 5、图 4、Limitations。把读取压缩表示的额外序列解码器换为词集合监督；按 BM25 与模型挖出的负样本切分观察检索，另用词表投影看输入词覆盖。词覆盖是解释线索而不是质量代理；不证明不需要顺序或消歧，不证明复用到任意检索器能省下完整系统成本。

### [PRILoRA](https://arxiv.org/html/2401.11316v1)

v1 §4、§5 表 1–3、§6。DeBERTaV3-base 的预先倾斜 rank 与基于输入统计的训练中剪枝是两个改变；表 2 的各贡献消融是单 seed，表 3 的剪除比例比较才跨三 seed。GLUE 持出对照只支持该设置中的参数分配，不证明剪出的零就是稀疏 GPU 收益，也不证明深层永远获益更多。

### [Analyzing Task-Encoding Tokens](https://arxiv.org/html/2401.11323v1)

v1 §3.2–§5、表 2–3 与随机模板附录。屏蔽样例的模板、停用词或内容表示与直接删除 token 是两类干预；删除模板也破坏重复和格式，不等只移除抽象任务表示。受测六类分类任务中的准确率支持结构标记的局部作用，不能按同样规则裁剪开放生成的 KV 或证明输入词义不重要。

### [Blinded by Generated Contexts](https://arxiv.org/html/2401.11911v1)

v1 §3–5、表 2–3 与截断对照。先挑从两个上下文可得不同答案、恰一正确的例子，再比混合读取答案；该选择界定结果适用人口，不是自然 QA 流量中的冲突率。跨模型生成上下文仍可产生偏向，截断可减弱偏向，但长度、语义完整性与相似度并非完全独立。可用结论是应把命中、证据权威与实际采纳分开验，不能默认所有生成都压过所有检索。

### [Binoculars](https://arxiv.org/html/2401.12070v1)

v1 §3–6、附录表 2–3。用相近的两个模型，令文本自身的 surprise 与模型间的预期 surprise 比较；表 3 分离两单项和组合。模型对、来源、语言及校准样本改变阈值，低误报在另外人口不能自动继承；不能用一次检测给一篇文本的作者身份盖章。

### [DITTO](https://arxiv.org/html/2401.12179v1)

v1 §3.2、§5–6、表 1–3 和逆向重算讨论。损失经固定扩散轨迹回传到初始噪声，检查点降低驻留但换成反复采样/重算。目标可微特征、任务、引导与对照流路不同；对 DOODL 还存在是否使用可逆性的实现差异。特征命中和音乐质量不等同，“不为此控制重训模型”不等无推理预算或无基础训练。

### [Universal Neurons](https://arxiv.org/html/2401.12181v1)

v1 §3–6、Limitations 与附录采样口径。在同配置 GPT-2 的五个 seed、共同 1 亿 token 上以激活相关匹配，部分选中的单元另做功能干预。1%–5% 是给定家族、数据、阈值与神经元基的匹配，不是跨 tokenizer 或任意等价表示的物理不变量；功能个例不使全部相关匹配成为因果电路。

### [StreamVoice](https://arxiv.org/html/2401.11053v1)

v1 §3–4 图 2、表 1–6 与 Limitations。非流式教师只用于训练补偿缺失上下文；实际流式途径依赖因果语义特征、语言模型与低延迟 codec。表 3 的延迟是单 A100 80 GB 上以 80 ms chunk 乘实时因子所得，不是从录音到播放的实测尾时延；更换 ASR、码率、包长或 CPU 预算均可能改变质量/延迟。只讨论经授权的语音转换。后来的 v3 撤回不等 v1 撤回，也不把 v4/v5 评价倒填本窗。

### [InferAligner](https://arxiv.org/html/2401.11206v1)

v1 §3、§4.2、§5 表 1、§6 的安全与效用对照，只读防御判断所需范围。推理激活上的防御可与冻结原模型分开验；基准上有安全性改善且部分普通任务分数维持，不过模型判断器、测试人口和插入位置受限。没有覆盖所有分布、错误拒答、效果边界或线上安全保证；不复述攻击样本、触发流程或规避方法。线上权限、审计和拦截不能由该分数替代。

### [RPG](https://arxiv.org/html/2401.11708v1)

v1 §2、§3.1–3.2 和 §4、表 1。先用模型重述需求、分配子区域，再在扩散过程中组合区域条件；这是从全图统一条件到不同空间控制信号的变化。T2I-CompBench 的属性/关系指标以及示例支持局部适用性，部分基线借用其他论文数字，不能归因给单一规划步骤。重述可能改意图，复杂重叠关系未由简单分区保证，还要付规划、反复生成与评价成本。

### [BETA](https://arxiv.org/html/2401.11851v1)

v1 计算流、架构与 FPGA 评价，图 5、表 II。先重排 binary weight 的矩阵乘流程，再用可配置阵列承担多精度 activation；BiT/BinaryBERT 在 ZCU102 上的吞吐/能效与 MNLI-m 准确率要同时读取。低 activation 精度速度变好伴任务精度下降；FP32/FIX16 的能效倍率同时依赖数值规格与硬件并行，不代表权重二值即可获得 GPU 或完整 LLM 部署加速。

### [Temporal Blind Spots](https://arxiv.org/html/2401.12078v1)

v1 TemporalQuestions/ArchivalQA/TempLAMA 和 Temporal Shifts/Inertia 分析。借相邻年份的实体真值区分答到邻年和沿用旧事实；近期和较久远事实都可表现差，不是时间到截止日期的单调函数。模型训练数据与知识暴露不透明，年度样本密度也不同；这能支持按事件时点切分测试，不证明系统的真实训练截止或时序错误的唯一来源。

### [Nonverbal Abstract Reasoning](https://arxiv.org/html/2401.12117v1)

v1 §3–6、表 1–2 和 Limitations。矩阵题中改变视觉/文本条件，另比较逐选项判分与已有模型 logits 的泛化判分；支持高层推理还由视觉输入和答题接口共同限制。跨接口的得分、人工解释与有限数据不构成视觉模块的定量因果归因，也不把相对增幅作所有非语言任务收益。

### [ReRAM Fault Tolerance](https://arxiv.org/html/2401.11664v1)

v1 §3–4、图 4–6、表 1。把结构剪枝空出的列换成高位副本，读取后投票；8-bit 中作者设超过 30% 列稀疏才达到当前布局不增阵列占用的条件。BERT/GLUE 上测试是手动模拟卡死故障；剪枝质量、附加读取/投票、真实缺陷的相关性和模拟外分布仍需另计，不把不加阵列宣传成不增总成本或已验证实芯容错。

### [LRP-QViT](https://arxiv.org/html/2401.11243v1)

v1 §3.2–3.3、§4 表 1–3、§4.5。以样本向输出反传的相关性分配不同层精度，同时改变 LayerNorm/softmax 的量化，消融需区分分配策略与量化器。ImageNet1K 分类校准抽 32 张，COCO 任务用单样本，层重要性不保证跨域稳定。参数位宽与运算量代理不等混精度 kernel 可用或部署实际尾时延。

### [Mix Thoughts Distillation](https://arxiv.org/html/2401.11864v1)

v1 §3、§4.2–4.8 表 1–2、图 4–6。GPT-3.5-turbo 生成语言、程序、方程监督，CodeT5 学生在四套数学题对照；另测样本量与同题多个推理轨迹。不同表示的执行/解析能力、教师数据、实际 token 监督预算未被完全等同；收益不能自动归给某个“最优思路”，也不证明在一般任务上替代教师。

### [Tempo](https://arxiv.org/html/2401.11531v1)

v1 §III–V 威胁范围、§VI–VII 和表 II/图 11。受信 CPU 保留明文和校验责任，GPU 计算不共享同一信任资格；机密性、结果验证与运行实测要分别声明，作者排除 SGX 侧信道。Xeon 5218R、1–2 张 RTX 4090、SGX 模拟模式、CIFAR-10/ResNet50 与 ViT 的训练时间不足以证明生产 enclave 开销或 LLM 性能，纯 TEE 和无保护 GPU 也不是同安全基线。这里保留其受限信任分工，[Ch72 的环境隔离与威胁层级](../../../../books/part-06-ai-infrastructure/72-security.md#hardware-attestation-也必须声明-adversary-tier) 已要求独立声明，不用此原型扩大该保证。

### [Beyond Task Performance v2](https://arxiv.org/html/2310.00647v2)

v2 表 1、图 2–3、Findings 1–3、附录 F；[v1](https://arxiv.org/html/2310.00647v1)仅供差分。比较从 8 个至 10 个模型、最高 9B 扩到 80B。原答对/拒答/幻觉并非同一指标；图 3 的高容量模型选择更长文本的偏差使较好的图文匹配成绩不足以证明组合辨识。不同训练数据与初始化也随模型变化，不能由新增人口证明规模因果，更不以更多 ICL 样例承诺更少幻觉。

### [EMO v4](https://arxiv.org/html/2310.04691v4)

v4 §3.2 Eq. 11–13、§4.1 表 2、附录 A/B；[v3](https://arxiv.org/html/2310.04691v3)只用于确认本次差分。一热目标的下一 token 使直接运输代价可写，但正文处理更一般分布时使用的可行运输代理给上界，不对任意目标宣称求得最优 EMD。新报真实测试 PPL 的同表结果保留反侧：oracle 的生成 PPL、Mauve/ROUGE 改善可与真实文本 PPL 变差共存；oracle、采样和嵌入相似代价都有限定。保留为修订证据，不等已经替换预训练 MLE 或确认生产收益。

### [MathVista v3](https://arxiv.org/html/2310.02255v3)

v3 §2 表 1、§3 表 2、Appendix B；[v2](https://arxiv.org/html/2310.02255v2)用于定位差额。Appendix B 新披露只有 85.6% 样本有来自原数据提供者的标注，且逻辑式、解题文字、定理标签不统一。testmini 最终答案分仍可比较，但不能把它解释为统一步骤标注上的推理验证，或把有标注部分的可分析性覆盖全体。核心表的选定数据/成绩比较没有作为另一次首发重算。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言。来源范围与排除细节见[发现账](../_sources/daily-20240124/DISCOVERY.md)。
- 日期保留：[SpatialVLM](https://arxiv.org/html/2401.12168v1) 除 01-23 原榜，还存在北京 01-22 的项目仓 PDF；需可核对文本的同期公开网页/部署记录、作者公告或可定位的发布事件证明早稿何日可见。取得后仅重开 N549 的日期和候选，未解决前不用于当窗候选、Books 或覆盖断言。SeeClick 早期提交只有 benchmark/README，未找到完整早稿信号，不为假想渠道无限检索；若确有更早公开正文，仅重开该家族。
- 外部覆盖：按 §2 的具体缺失入口补取历史切片或具名原件；OpenReview 仅重开 EMO/MathVista 同身份日期线，不突破验证；arXiv 当日事件证据与会议历史日期证据相互独立。混元未访问，仅恢复授权后定点补检。

补检未新增候选：[Depth Anything 作者 News](https://github.com/LiheYoung/Depth-Anything#news)于 01-23 记载社区 ONNX/TensorRT 支持，指向外部实现；[ONNX 原仓](https://github.com/fabio-sim/Depth-Anything-ONNX#changelog)自身把 Release 标 01-22，当前指南混合后续版本。可见事件是兼容入口，不足以分离出当日执行计划或模型的新机制；不改 01-22 已有论文家族，不把维护文档的后版测时倒填当窗。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复算 1,015 个官榜编号及 New/Cross/Replace 三栏（572/61/382），检查日常来源的实际历史查询范围：OpenAI RSS 1,444 条当窗无可见项目；Qwen 的 44 条中只有当窗的总览，不作旧型号重发。核对 31 个候选的必要机制、证据与 Books 决定：Cross 的 StreamVoice v1 用官方历史和同 DOI 的登记上界绑定自然日，不将后续 v3 的撤回倒填；Temp-LoRA 当日 v1 以原版本历史排除。Beyond Task Performance 的新模型人口、EMO 的运输上界与真实文本 PPL、MathVista 的非全量异质标注与原版分别核对，不重计旧贡献。实际检查 Ch56 和 Ch4 新段与直接相邻论证，两处写后通过；TetriInfer 维持 Ch55/56 已有覆盖。

代表排除查看 N49/N63/N94/N98/N242/N306/N404/C574 的题摘或必要章节，按定位核查安全/暂缓领域组 N56/N79/N111/N324/N560/R957，不复述或采用攻击及生物细节。定点复核 R729/R749/R956/R961/R982/R986/R1002 的已知差分与日期，特别区分静态 lint 更名和真实执行正确性。在当前窗口内隔离了 SpatialVLM 早稿的不确定性；没有把分层样本当作 1,015 项逐篇覆盖。V3 与本地引用检查通过，未执行论文实验。
