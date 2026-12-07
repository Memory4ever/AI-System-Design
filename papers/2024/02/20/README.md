# Daily Research — 2024-02-20

**规范：** V3
**窗口：** 2024-02-19 ～ 2024-02-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:33:00+08:00

## 1. 结论

本窗保留 21 个家族并通过独立验收，13 项标准、8 项深入，Books 为 3 项已有覆盖、18 项仅报告，没有书稿写入。IQ1_S 的块位宽不等模型位宽；#5574 是上窗 ALiBi 的纠错；模板接口、数组语法、健康饱和与敏感观测分开。GLA v4 的争议行序不采用。CRITIC v3 的早稿差额和机构历史目录只按 §5 保留，不计作候选或覆盖证明。

## 2. 来源覆盖

[精确原榜、机构与筛选续点](../_sources/daily-20240220/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 02-18 原 Research Index 200，止于 02-15；Sora 原件标签同为 02-15 | 受阻 | 缺同日或覆盖本窗的初发目录 |
| SRC-ANTHROPIC | 02-10 Research 200；现 News 年筛选最早 05-20，补具体日期原件 | 受阻 | 缺同期技术档 |
| SRC-GOOGLE-AI | Google Research 月档 7 项、DeepMind 第 6 页本窗仅 Simulacra；Comparator 去重 | 受阻 | 普通 Research Publications 不是日档；具名早稿另见 §5 |
| SRC-META-AI | 02-20 09:52Z Research 200 可读，涵盖专题和精选旧稿 | 受阻 | 缺 02-19 有日期的 FAIR 切片 |
| SRC-QWEN | 02-20 实际官方博客 5 篇，最新 02-04；旧 Qwen Releases API 200 空 | 已检查 | 仅此博客与 Releases，不宣称其他权重未动 |
| SRC-DEEPSEEK | 02-22 主站 200 项目入口，具名 LLM/Math v1 均窗外 | 受阻 | 缺本窗研究列表 |
| SRC-MOONSHOT | Kimi 02-21 UTC 回放为产品入口；官方组织仓按创建时间首 5 条 | 受阻 | 缺本窗技术正文或平台档 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描 | 受阻 | 仅用户恢复重开 |
| SRC-ZAI | 当前 Research 与后建发布说明实取；ChatGLM-Math 作者仓 04-04 创建 | 受阻 | 缺同期 Research 片段与当日 GLM 原件 |
| SRC-BYTEDANCE-SEED | 2024 官网英语论文 47/52，中文无实体；博客中英文各两条均窗外 | 受阻 | 5 个未返回实体及历史档缺口不能写成零命中 |
| SRC-BAIDU-ERNIE | 官方 02-01 产品说明、02-28 起 AppBuilder 历史与 2025 ERNIE 仓 Release | 受阻 | 非本窗机制档，缺同期文心正文 |
| SRC-XIAOMI-MIMO | [2025Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记 2025-04 引入 | 不适用 | 来源尚未存在 |
| SRC-MINIMAX | 中文新闻和英文技术入口 200，客户端无同期档；英文最近定位 2026 | 受阻 | 缺中/英文当期原件 |
| SRC-ARXIV | 05:12:43 与 06:23:03 UTC 均为 306/46/252；原榜有界主题、重要排除与代表性样本已[独立核](../_sources/daily-20240220/INDEPENDENT_COVERAGE.md#来源范围) | 已检查 | 不把两次抓取相加，不核无关原榜全文；早稿与争议见 §5 |
| SRC-LLAMA-CPP | 按需，主线第 1 页 32 条；#5453/#5574/#5555/#5039/#5538/#5550/#5548 实际合入 | 已检查 | 仅本窗主线静态证据，未实跑 |
| SRC-OPENREVIEW | 触发核 Robust agents 与 CRITIC；论坛历史回放实取、对应附件定点 | 受阻 | 原始论坛公开不等已知附件公开时点，缺受影响早稿字节 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [跨模型大小的数据筛选](https://arxiv.org/abs/2402.10430v1) | 2024-02-19 | 小模型的数据学习信号作为大模型 SFT 选样依据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同模型族实验实例，Ch27 已要求代理和目标训练分账 |
| [QDyLoRA](https://arxiv.org/abs/2402.10462v1) | 2024-02-19 | 量化基座上把 rank 决策从每个 rank 独训后移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一训练产物支持截断，未证明优于逐秩独训 |
| [Learnable Kernel](https://arxiv.org/abs/2402.10644v1) | 2024-02-19 | 在有限状态线性注意力内学习特征映射以改善关联召回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：宽度、关联召回与总 PPL 分账，不给固定状态的无损保证 |
| [LLM Comparator](https://arxiv.org/abs/2402.10524v1) | 2024-02-19 | 从汇总胜率定位到局部定性比较与分歧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：观察研究支持回读流程，不新增 Ch66 的评估准据 |
| [Rowen](https://arxiv.org/abs/2402.10612v1) | 2024-02-19 | 用跨语言不一致决定何时检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择性检索少发外部查询，不等于全链路提速 |
| [多模态偏好对齐](https://arxiv.org/abs/2402.10884v1) | 2024-02-19 | 以多维偏好比较视觉能力与原语言能力保留；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留受限的读数对照；配对规则内部冲突，不采用配方 |
| [小波域语音扩散](https://arxiv.org/abs/2402.10642v1) | 2024-02-19 | 改变扩散建模域，核生成费用和语音质量取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定表示及测量配置下的质量/速度取舍 |
| [GLA v4](https://arxiv.org/abs/2312.06635v4) | 2024-02-19 | 重要修订，不重复评分；补一般分块线性注意力的 I/O 对照与评价，伪代码行序另列保留 | 深入完成 | 仅报告：采用受限 I/O 与实验观察，不依据矛盾行序更改 Ch22 的执行原则 |
| [llama.cpp #5453：IQ1_S 低位量化](https://github.com/ggml-org/llama.cpp/pull/5453) | 2024-02-19 | 低位 block 设计及混合模型部署边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史 block 与后端消费者实例，无匹配质量和全费对照 |
| [llama.cpp #5574：ALiBi 可选位置输入的 softmax 纠错](https://github.com/ggml-org/llama.cpp/pull/5574) | 2024-02-19 | 上窗 [#5488](https://github.com/ggml-org/llama.cpp/pull/5488) 的重要修订（纠错），不重复评分：CUDA 与 Metal 跳过缺席的位置项，避免非 ALiBi 路径中零乘 NaN | 深入完成 | 仅报告：静态后端纠错，延续上窗位置项与 mask 分责，不扩展支持声明 |
| [llama.cpp #5538：对话消息渲染 C 接口](https://github.com/ggml-org/llama.cpp/pull/5538) | 2024-02-19 | 显式模板调用可组织角色与生成边界，但模型内模板默认路径有实际缓冲区容量错误；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史接口回归，Ch11 已解释模板与模型输入协议 |
| [llama.cpp #5039：数组语法的长度约束](https://github.com/ggml-org/llama.cpp/pull/5039) | 2024-02-19 | 带 `items` 的数组分支支持部分项数边界，非完整 schema；2 + 1 + 2 = 5 | 深入完成 | 仅报告：兼容限制与防御性回归，Ch51 已保应用层验证 |
| [llama.cpp #5548：健康信号区分槽位饱和](https://github.com/ggml-org/llama.cpp/pull/5548) | 2024-02-19 | 让已就绪却无空闲槽位的服务显露容量原因；2 + 2 + 1 = 5 | 标准完成 | 仅报告：历史状态码适配，容量与就绪分责见 Ch67 |
| [llama.cpp #5550：槽位监控的数据可见性](https://github.com/ggml-org/llama.cpp/pull/5550) | 2024-02-19 | 可关闭的观测面默认可见，携带用户数据的状态不能当作无敏感数据的普通指标；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史默认可见边界变化，敏感遥测的防御原则见 Ch67 |
| [Any-Precision LLM v1](https://arxiv.org/html/2402.10517v1) | 2024-02-19 | 共享父权重的位平面及每档码本；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#一个-anchor-artifact-支撑多格式不等于一次验收覆盖所有格式)要求统一产物派生后逐档验收 |
| [BitDistiller v1](https://arxiv.org/html/2402.10631v1) | 2024-02-19 | 低于 4 位的 QAT 结合不对称裁剪和置信度加权自蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型和任务相关，不授通用低位配方 |
| [自动评判可靠性 v1](https://arxiv.org/html/2402.10770v1) | 2024-02-19 | 人工一致性随任务形式、语言和参考答案变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)分层且不以整体相关放行 |
| [EdgeQAT v1](https://arxiv.org/html/2402.10787v1) | 2024-02-19 | 稳定量化前后的 Q/K 和 attention，再将 token 精度分档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：轻量模型与具名后端的局部取舍 |
| [BABILong v1](https://arxiv.org/html/2402.10790v1) | 2024-02-19 | 长噪声中分散必需事实，区分递归保留、检索和推理；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)已分能力与资源，10M 不是通用能力 |
| [规划树搜索与判别器 v1](https://arxiv.org/html/2402.10890v1) | 2024-02-19 | 判别失准或打平时扩大搜索可更慢且更差；2 + 2 + 3 = 7 | 深入完成 | 仅报告：受控判别/规划对照，不新增 Ch79 原则 |
| [PaLM2-VAdapter v1](https://arxiv.org/pdf/2402.10896v1) | 2024-02-19 | 小模型先受直接监督做解码器，再做冻结两端之间的适配器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段性监督对照，不承诺等算力 |

## 4. 证据与知识整合

### [跨模型大小的数据筛选](https://arxiv.org/abs/2402.10430v1)

原榜 New #88。[v1 §3.2](https://arxiv.org/html/2402.10430v1#S3.SS2)分开做两件事：小模型与目标模型的排序相关（如 OPT 350M 对 13B 的 Kendall tau 为 0.52），以及实际拿代理选中的样本训练目标模型（Figure 5，同族 OPT 或 Llama-2）。相关不等排序一致或跨模型族保证。[§4/Table 4](https://arxiv.org/html/2402.10430v1#S4)另比同为 10% 的簇内随机与外部评估器选样，控制子集数量，不控制全部评分、额外训练和评估费用。近似 LP 仍要一次短适应取得训练前后信号，目标 SFT 另计；与全数据的胜率不等算力同比节省。§4.3 的盲评比较只及 Llama-2 7B 和 Alpaca，标 151 次，但三类计数为 58/50/42，合计 150；不补第 151 条或报推断显著性。§5 最难子集还混有更长回答和噪声。仅留同族有条件的例子；[Ch27 数据配比](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子)下的多保真对照已要求代理观察与目标训练分账、不把相对排序假设推广到不同对象。

### [QDyLoRA](https://arxiv.org/abs/2402.10462v1)

原榜 New #102。[v1 §2/Algorithm 1](https://arxiv.org/html/2402.10462v1#S2)在冻结的 NF4 基座上以 BF16 计算，每步抽一个秩，只更新两矩阵对应前缀，倍率为 α/当前秩；测试时指定前缀，不再抽样。低秩参数参与更多步，§4 的秩表现不保证单调。§3/Table 1 的 5-shot MMLU 以 QDyLoRA 七档最佳秩对固定 QLoRA 64，不是七个独训对照；LLaMA-13B/Alpaca 已有 47.6 对 47.8 的反例。Table 3 LLaMA2-13B/GSM8K 的秩 1 为 1.90、秩 8 为 25.55，说明训练覆盖不担保每档可用。相同作者训练设置不含全面选秩和生产测量，附录 A.1 的 NF4/double quant、训练步数与硬件也不能替部署费用。仅留一次训练与上线逐秩回归分账的历史实例，不改 Ch30。

### [Learnable Kernel](https://arxiv.org/abs/2402.10644v1)

原榜 New #186。[v1 §§3–5](https://arxiv.org/html/2402.10644v1#S4)把 Based 的核映射改为 Q/K 分别标准化和学习仿射后逐元平方，改变有限统计状态所保留的相似度，并不增加逐 token 全文访问。§5.3 的五种映射消融固定 32 个检索对，对比长度 256/2048（五 seed）；单纯平方并不稳定，归一和仿射有额外参数与计算。§5.2 在 2048、模型维 64 时除全注意力都较弱，增宽改善不能归给固定状态映射。Pile 单独评，一般 PPL 16.45 优于 Attention 16.62，但关联 token PPL 3.67 不及 3.57；重复 token 切片不是任意上下文任务代理。不把该结果作等质量的端到端吞吐证据；仅作为 Ch22 的容量和任务指标分账案例。

### [LLM Comparator](https://arxiv.org/abs/2402.10524v1)

原榜 New #130，Google 作者页与论文不另计。[v1 §3–4](https://arxiv.org/html/2402.10524v1#S3)把每题两版本的回答、自动评审标签和理由保在同一实例，允许从类目或理由聚类回到原始比较。聚类引入模型摘要及嵌入，有成本且可错；不是重新判定回答真值。§4 对六名同公司且都近期做过同类比较的从业者进行约 45 分钟有教学的观察，其中部分用过旧版。只能支持确实出现过由分项或原例追查的工作流；没有同题同工时对照、异常召回或净省时数据，使用次数也非有效性证据。[Ch66 逐题得失](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失)已有同请求配对与双向回归分别记录的证据合同；界面是历史例子，不主动改 Books。

### [Rowen](https://arxiv.org/abs/2402.10612v1)

原榜 New #170。[v1 §§3–5](https://arxiv.org/html/2402.10612v1#S3)先产初答，再用跨语言问题扰动及回答、跨模型一致性路由后续检索，触发后另做证据查询和改写。代理低一致不等事实错，证据也无单独真假审定。gpt-3.5-turbo-0613 条件下 Table 1 的完整系统相对 RAG-only：TruthfulQA FactScore 83.80 对 80.30，StrategyQA 准确率 74.00 对 73.23；不是每个指标都胜 CoT-only。Table 3 的 TruthfulQA/StrategyQA 平均 1.5/0.5 是查询次数，§5.5 更高触发阈值可引入无关证据，限制段明确额外模型调用和时延。保留选择器、检索、改写三处费用，未证净延迟和事实正确保证，局部历史对照仅报告。

### [多模态偏好对齐](https://arxiv.org/abs/2402.10884v1)

原榜 New #296。[v1 §3](https://arxiv.org/html/2402.10884v1#S3)由 LLaVA-1.5-13B 按题生成四个回答，由 Gemini 按多维评分；SteerLM 条件微调、择优 SFT、DPO 和直接蒸馏 Gemini 的 SFT 同时改变了监督形式，并非同样本只换 loss。§3.2 一处写 best/worst，下一处写 best 加随机另一条，且按字面要求 preferred 综合分比 rejected 低至少两分；不自行反转、不宣称实际对偶规则已验。§4/Table 2 单次评测中 LLaVA 基线→DPO 的无图 MT-Bench 5.99→6.73、MM-Vet 36.3→41.2，但 MM-Bench 67.4→66.8，PoPE 也不及拒采分支。区分标注器、评审器与数据/预算影响。只保留作者表的视觉/无图取舍，不采用配方或普遍语言恢复断言；真实训练对偶或官方勘误到达再定点重开，不改 Ch34。

### [小波域语音扩散](https://arxiv.org/abs/2402.10642v1)

原榜 Cross #333，与 eess.AS 同家族。[v1 §3](https://arxiv.org/html/2402.10642v1#S3)将时序拆成低/高频通道后在较短时间轴去噪，再重建波形；并非把分解本身当压缩掉全部信息，亦非通过少跑采样步获益。§§4–6/Table 2 的 Haar 合成同表中，原版、两带、四带 RTF 为 0.599/0.318/0.126，MOS 为 4.38±0.08/4.41±0.09/4.32±0.09；听评 20 人、每模型 30 例，不证优越或等效。Table 1 的增强任务在不同小波下 PESQ 和 DNSMOS 可相反，不能用合成 RTF 换算增强。作者训练环境 32 V100 32GB，RTF 不等真实流式并发，端到端还要按系统分别计正逆变换、重建及网络开销。仅作为 Ch24 的特定表示代价案例，不写部署性能或针对特定声音的复现。

### [GLA v4](https://arxiv.org/abs/2312.06635v4)

原榜 Replace #506。[v3 §2.3/§3.3](https://arxiv.org/html/2312.06635v3#S3.SS3) 已有每块状态的 HBM 成本和 gated 二级分块；[v4 §3.3](https://arxiv.org/html/2312.06635v4#S3.SS3)明确比较两种执行安排：物化块边界状态增加 HBM 保存换取块间并行，不物化减少保存但跨块串行，反向重算增加 FLOPs。Figure 2 仅测单 H100、batch 32、16 heads、head dim/块长均 64 的一般线性注意力；不能当 gated 模型的端到端或任意布局收益。§5.1 的 MQAR 是合成关联召回，标准 attention 在作者设定中满分；§5.2 的 24K 试验保留段间状态但不回传跨段梯度，不等同 24K 完整反向。

**经独立核对的原文内部不一致：** [精确 v4 PDF 第 3 页](https://arxiv.org/pdf/2312.06635v4#page=3) 与 HTML 一致。§2.2 将本块输出拆为读上块状态加块内因果项；Algorithm 1 的不物化分支按字面则先写入本块贡献再读状态。取一块一个标量、初始状态为零，令 (q=k=v=1)，按正文输出为 1，按该行序字面为 2。此反例限伪代码，不裁定作者实际 kernel 或 Figure 2 无效。只用无争议的取舍和测量条件；[Ch22](../../../../books/part-02-model/22-long-context.md)已要求以逐步递推核跨块状态、输出和梯度，不写入矛盾行序。没有运行 kernel。

### [llama.cpp #5453：IQ1_S 低位量化](https://github.com/ggml-org/llama.cpp/pull/5453)

[IQ1_S 合入](https://github.com/ggml-org/llama.cpp/commit/bd2d4e393b2b7d2a1b2e201058e26017c9728ead)的 `block_iq1_s` 在 256 权重块下是 2B FP16 scale + 32B indices + 16B 打包字段，共 50B，即 1.5625 bits/weight。CUDA 和 Metal 有相应消费者，量化入口要求 importance matrix；`MOSTLY_IQ1_S` 不保证每个 tensor 同格式。PR 保留初版和编辑后 PPL 表，异方案数字来自别的论文，RTX 4080 演示未绑定最终权重和完整负载。未取得同张量配方的质量、时延及驻留对照，不拼数。保留历史格式实例，不改 [Ch49 格式与消费者](../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者)。

### [llama.cpp #5574：ALiBi 可选位置输入的 softmax 纠错](https://github.com/ggml-org/llama.cpp/pull/5574)

[softmax 纠错合入](https://github.com/ggml-org/llama.cpp/commit/3a9cb4ca6408c29423373dd6cd7aa78a58286c00)实际修改 CUDA 和 Metal，不只 PR 标题的 CUDA。无 `pos` 时 CUDA 以前绑定替代指针，`0 * NaN` 并不等于零；修订使缺席显式为空并跳过。Metal 的标量/向量路径均在求最大值和 exp 时跳过无位置项。它修的是可选输入缺席，不证明有输入时数据本身无 NaN，也未实跑。继承 [02-19 #5488 非作者复核](../_sources/daily-20240219/INDEPENDENT_FIRST.md)所确认的事实边界：逻辑位置输入不是序列/因果 mask；本次仅处理后续纠错，不重开上窗候选，不把当日纠错算到上窗。

### [llama.cpp #5538：对话消息渲染 C 接口](https://github.com/ggml-org/llama.cpp/pull/5538)

实际改动支持把显式模板和角色消息渲染成模型输入，也可指定是否补生成起始标记；头文件只承诺已知模板，不是任意 Jinja 解释器。同一合入的 `llama_chat_apply_template` 在默认分支把尚为空的字符串长度交给底层元数据写入函数，而不是已分配缓冲区容量；元数据存在时返回长度不是已复制的证明。只保留显式模板的历史接口边界，不能写成已正确支持模型内模板。防御回归应分别检查显式模板、有效元数据、缺席元数据和缓冲容量合同；未运行。本案不改变 [Ch11](../../../../books/part-02-model/11-tokenizer.md#special-tokens-是协议不是普通文本) 的输入协议职责，仅报告。

### [llama.cpp #5039：数组语法的长度约束](https://github.com/ggml-org/llama.cpp/pull/5039)

实际改的是 schema 到 grammar 转换器的数组分支，约束项目数，不是 PR 标题暗示的字符串长度。检查父版与合入的这一分支，实际容量上界并非所有边界都能正确表达；不把合法语法当作完整 schema 或业务语义验收。只建议在允许的 schema 子集上做独立防御回归，继续保留应用层验证；未运行。与 [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 已区分运行时约束、格式合法和应用验证相容，历史边界仅报告。

### [llama.cpp #5548：健康信号区分槽位饱和](https://github.com/ggml-org/llama.cpp/pull/5548)

[精确合入](https://github.com/ggml-org/llama.cpp/commit/e75c6279d1c8e7abb82a331f5de7124eed402de2)在模型已就绪分支再区分空闲和饱和；有可用槽返回 200，无槽返回 503 并在响应语义层区分容量。全闲快路径只返回 ok，不应假定每个 200 都附槽位计数。不会自行改变调度，也不是吞吐或可用率实证；旧消费者若只看状态码，未必能保留原因，升级时应按各状态回归。2+2+1=5：跨到探针消费契约，具体状态映射是历史版本事实，原则已见 [Ch67 的 Saturation](../../../../books/part-06-ai-infrastructure/67-monitoring.md#rateerrorsduration-与-saturation)，仅报告。

### [llama.cpp #5550：槽位监控的数据可见性](https://github.com/ggml-org/llama.cpp/pull/5550)

[精确合入](https://github.com/ggml-org/llama.cpp/commit/c145f8a132b2fe1d1e65987faddbd9a40bef7a12.patch)在历史版本给既有观测面独立开关，默认仍开启，关闭分支拒绝该观测；输出含用户输入，必须与聚合健康信号分开。静态差额仅是配置前置条件，不是认证、租户隔离或网络可达性声明，未运行服务。2+2+2=6 且涉及发布安全约束，深入限实际改动；防御处置仅字段最小化、显式访问策略和按需启用，不记录操作或复现。与 [Ch67 隐私约束](../../../../books/part-06-ai-infrastructure/67-monitoring.md#隐私约束会改变可观测性的数据平面) 相容；历史默认值仅报告。

### [Any-Precision LLM v1](https://arxiv.org/html/2402.10517v1)

New #128。§§4–5 从低位聚类逐级细分，保留前缀相容的位平面并用各档码本消费，不是实时重新量化任意权重。§3/Table 1 同 Llama-2-7B {3…8} 六档 8.4 GB 对分别部署 29.9 GB，分母不是一份模型或多租户总显存。§6 分精度、kernel 与整模型，App. D 低位小 batch 有反退，App. F 的均匀 GPTQ/AWQ 子分区不能直接沿用。共享表示不是共享质量认证；[Ch49 anchor](../../../../books/part-05-inference-system/49-tensorrt-llm.md#一个-anchor-artifact-支撑多格式不等于一次验收覆盖所有格式)已有逐档验收。

### [BitDistiller v1](https://arxiv.org/html/2402.10631v1)

New #179。不对称分组裁剪后，以冻结高精度同源模型监督低位学生；少量训练批的教师 token 置信度预先调节两种 KL 方向的权重，不是线上 gate。§4/Table 1 的 g128 两位 LLaMA-2-7B WikiText-2 PPL 8.08 对 LLM-QAT 9.30、BF16 5.47；Table 4 的两位 MetaMath GSM8K 51.02 低于 QuIP# 60.00。Fig. 6 是多损失比较，Fig. 7 才是保持其余配置比较 CAKLD 与 TSLD；Table 5 换 13B teacher 未改善。教师前向、训练和部署各付费，结论不作 kernel 性能证明。

### [自动评判可靠性 v1](https://arxiv.org/html/2402.10770v1)

New #243。同一英/瑞典语输出比较人评、ROUGE-L、带/不带参考的 GPT-4 判分。§4.2 的 0.60/0.52 是英语/瑞典语的 ROUGE-L 对人评 Spearman ρ，不是 GPT-4 的参考条件差；§4.3 带参考的 GPT-4 英语短/长答为 0.93/0.52，瑞典语为 0.92/0.57，开放题的合法异答可能被错罚。正确性分析不替三维人评认证；[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)已有各类人口与同项参考对照原则。

### [EdgeQAT v1](https://arxiv.org/html/2402.10787v1)

New #252。熵和 Q/K 分布项导引训练；§5.1 固定位宽对照与 §5.4 的 4/8-bit 自适应分开。Table 3 58M 模型 W4A4 平均 68.6，LSQ 67.0、FP16 71.0，RTE 低于 LSQ。§5.2 手机、Pi、FPGA 的线程/输入驻留不同，后者仍有浮点非线性操作；不能把轻量受测路径的延迟概括为大型模型或长上下文 SLO。

### [BABILong v1](https://arxiv.org/html/2402.10790v1)

New #254。§§2–3 把必需事实散在书籍噪声里，单条检索命中不能替多事实推理。§4 RMT 逐段更新摘要态，RMT-R 还保存和检索历史向量，外部历史不属于恒定递归态。§5/App. A 是课程训练 GPT-2 137M，完整测试只及 1M，10M 仅头 100；同附录 Table 2 单 A100 80GB 处理 1000 例、含输入处理，4k/1M 为 4/315 分钟。GPT-4/Mistral/RAG 图不同分母，不能外推 10M 通用能力或实时。[Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)已有能力分账。

### [规划树搜索与判别器 v1](https://arxiv.org/html/2402.10890v1)

New #301。§5 模拟判别错误并比较重排、纠错、树搜索；即使 oracle 也会因前缀得分打平而错过答案，“90%”不是通用阈值。§7/Table 3 同观测增强 CodeLlama-13B-FT 下，树搜索比重排低（Spider 67.5 vs 70.3、Bird 21.7 vs 23.7），GSM8K 的 oracle 对照也不稳定显著。搜索、判别和环境调用都付费；受控验证不是语义 oracle，不给外部系统执行流程。

### [PaLM2-VAdapter v1](https://arxiv.org/pdf/2402.10896v1)

New #306。§3/Fig. 2 小 PaLM2 先当图文解码器，再接一层 resampler 成为冻结视觉端和较大解码器间的适配器。§4/Table 2 同 ViT-B/PaLM2-1B，第二阶段收敛 60k 对 250k，COCO 83.0 对 81.4；未计第一阶段和预训练总费。Tables 3/4 分语言初始化和图文预训；加厚 resampler 也会退，不把步骤数当等总算力结论。

## 5. 缺口与下一步

**本窗终态保留项。** 各项只在所列原件可得时定点重开，不用于正面证据、Books 或无遗漏断言，不迁已有日期。

- GLA 不物化行序及视觉偏好矛盾配对仅在取得同期确版实现或作者勘误后定点重开，核逐块读写、前向/梯度或分组成员。
- R407 [CRITIC v3](https://arxiv.org/pdf/2305.11738v3) 的公告归属不变。v2 已有外部反馈，v3 App. D.2 有受限诊断；末批独立证据指出同一切片也出现在窗后可取 ICLR 附件，且更早曾公开同家族 ALOE 版本，不能由可变 PDF 或索引给确切表格定时。只有取得已具名的[可定日固定附件或同期作者原件](../_sources/daily-20240220/INDEPENDENT_LAST.md#r407-critic-v3技术差分深入完成本窗重要修订资格暂缓)，才定点比较 Tables 6–7；受限入口不重试。当前不计候选、不改日期、不进 Books 或覆盖断言。
- N293 Robust agents 有 02-01 同家族机构原件和较早论坛公开记录，未证本窗独立新增；只有可定日且能定位受影响定理的早期正文或明确本日新定理的作者材料才重开。
- [正式来源补检](../_sources/daily-20240220/DISCOVERY.md#作者补检正式来源)逐项保存实际入口、外部限制和复开材料；邻窗原件不作当日无遗漏。暂停来源未访问。

## 6. 复核

复核者：Nash（非本日报作者），复用前序独立回执。

结论：通过

[日级独立回执](../_sources/daily-20240220/INDEPENDENT_COVERAGE.md)实际回查 21 项证据和 Books 处置、14 个每日来源与 llama.cpp/OpenReview 实际触发，独立定位具名重要排除并分层抽查其余。FLASK 释义无新增实验，N63 原工程核心已公开，R407 的窗前同切片线索按 §5 保留。未改 Books；V3 格式与一致性校验通过，不代语义验收。
