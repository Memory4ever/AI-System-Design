# Daily Research — 2023-10-24

**规范：** V3
**窗口：** 2023-10-23 ～ 2023-10-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T22:37:29+08:00

## 1. 结论

本窗 12 个候选家族已验收：6 个首发论文证据、6 个重要修订。DPM-Solver-v3 的同模型优势只在极低函数求值预算下明显；FiD 的时延取决于 reader 内实际读取，不只取决于检索候选数；Cache & Distil 的在线累计质量与最终学生质量也可能反向。后两项整合进 Books 并通过独立写后复核。重要修订只采新增对照；外部确版缺口隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research 旧页](https://web.archive.org/web/20231023110608id_/https://openai.com/research/)20 个可见研究卡；[官方 RSS](https://openai.com/news/rss.xml)日期条目跨过本窗，无窗内条目 | 受阻 | 早时刻回放与现存 RSS 不构成完整 2023 Research 日期录；仅凭完整同期目录或具名技术原件重开 |
| SRC-ANTHROPIC | [同窗早捕获](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)最新可见 10-17，再核[同日具名正式页](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models) | 受阻 | 官方条目与 arXiv 同族，10-14 论坛的固定正文不可取；只以确版实质差额重开 |
| SRC-GOOGLE-AI | [Research 10 月 Blog](https://research.google/blog/2023/10/)逐月目录及 [DeepMind Publications p9](https://deepmind.google/research/publications/page/9/)相邻头目 | 受阻 | 现行可见列表未给当窗新增，需同期 Pubs 目录或可定位的技术原件 |
| SRC-META-AI | [同窗机构原页](https://web.archive.org/web/20231023060841id_/https://research.facebook.com/)实读六条旧精选 | 受阻 | 精选不代同期日期化 Publications，缺历史目录或具名确版 |
| SRC-QWEN | Qwen/Qwen-VL GitHub 主支限窗无行；[官方五模型 HF 修订链](../_sources/daily-20231024/DISCOVERY.md#机构补核)中仅 VL-Chat 两条提交确版命中 | 受阻 | 本轮核实两个补丁净差，修订链显示提交时钟，不足以确证本窗首公开或完整发布清单 |
| SRC-DEEPSEEK | [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)主支限窗无记录，官网 CDX 本窗无同期可用回放 | 受阻 | 需要同期 Research 目录或具名早期技术正文 |
| SRC-MOONSHOT | [早站固定补丁](https://github.com/MoonshotAI/MoonshotAI.github.io/commit/0ea53f20d12f108ddb154b4cf222266f7747f1e5)仅站点跳转，当前 [Kimi 平台](https://platform.kimi.com/blog)无可读同期页 | 受阻 | 缺同期技术文或目录；跳转本身不纳入模型制品 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未访问 | 受阻 | 仅经用户授权恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)同期 CDX 未得；ChatGLM2 与 CogVLM 官方 main 历史的限窗数据均成功返回空组 | 受阻 | 关闭这两条分支定点查询，不把它们当作机构各发布面的否定证据 |
| SRC-BYTEDANCE-SEED | [SALMONN 作者仓](https://github.com/bytedance/SALMONN)及 10-14 早附件线索；官方 Seed 2023 目录的已存和本次响应不同 | 受阻 | 需要同期日期目录或 SALMONN 早期确版；不以现返回的空目录当不存在 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)同期 CDX 无有效回放；[ERNIE](https://github.com/PaddlePaddle/ERNIE) release/v1.5 无限窗提交 | 受阻 | 缺同日可枚举官方技术目录或具名正式稿 |
| SRC-XIAOMI-MIMO | [集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首款 MiMo 为 2025 年 4 月 | 不适用 | 仅限此注册来源 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)同期 CDX 无有效回放；[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)主支限窗无记录 | 受阻 | 缺同期 abab 原页或能确认日期的官方技术材料 |
| SRC-ARXIV | [本窗 Mon 23](https://web.archive.org/web/20231023144756id_/https://arxiv.org/list/cs/new) 实取 328 New、44 Cross、236 Replacement，608 个唯一 ID；按主题做题摘和相邻确版深查 | 已检查 | [当日账](../_sources/daily-20231024/DISCOVERY.md)列已筛事项、具名隔离和版差；范围是当日 CS 榜和报告所列定点，不等同全论文审阅 |
| SRC-OPENREVIEW | [具名早稿与公开制品](../_sources/daily-20231024/DISCOVERY.md#与早期制品分账)对照历史公开字段、原始事件与确版附件 | 受阻 | 已确认早公开的不重复计；早正文或时钟不可取的保留项与重开范围见 §5，不据后版回填 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DPM-Solver-v3 v1](https://arxiv.org/html/2310.13268v1) | 2023-10-23 | 对已训练的 score 模型离线累计统计量，把低步数误差转换成可调求解器而非重训；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已分模型误差、求解器与采样代价；同数据的离线配置不变成通用默认 |
| [FiD Token Elimination v1](https://arxiv.org/pdf/2310.13682v1) | 2023-10-23 | 检索和编码后，按解码时观测改变 reader 后续层跨注意力的可读 token；2 + 1 + 2 = 5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#L47) 补 reader 内证据预算；标记 `SF-2023-ARXIV-2310-13682`，独立 POST 通过 |
| [Cache & Distil v1](https://arxiv.org/html/2310.13561v1) | 2023-10-23 | 同一教师预算下，决定何时花调用既改变本次答案，也改变后续学生；在线 AUC 与期末学生 AUC 可能反向；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md#L190) 补教师标签反馈和在线/期末质量分账；标记 `SF-2023-ARXIV-2310-13561`，独立 POST 通过 |
| [Outlier Suppression+ v2](https://arxiv.org/html/2304.09145v2) | 2023-10-23 | 重要修订，相对 [v1](https://arxiv.org/html/2304.09145v1) 新增 LLaMA 低位宽的粒度与敏感层范围实证；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1807) 已区分表示/校准、被量化算子范围和实际执行，不用论文模拟数字认证 kernel |
| [Query Rewriting v2](https://arxiv.org/html/2305.14283v2#S6.SS2) | 2023-10-23 | 重要修订，相对 [v1](https://arxiv.org/html/2305.14283v1) 新增分开检索命中和 reader 正确性的实测；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#L311) 已明确分层消融，不能据同一研究的命中代理改默认路线 |
| [Linguistic Binding in Diffusion Models v2](https://arxiv.org/html/2306.08877v2#S4.SS1) | 2023-10-23 | 重要修订，相对 [v1](https://arxiv.org/html/2306.08877v1) 新增把属性错配与实体缺失分开的人工标注对照；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1191) 已分属性落点、错误绑定和实体存在；Ch24 是生成机制邻居，不另写 |
| [ZSAQ v1](https://arxiv.org/html/2310.13315v1) | 2023-10-23 | 无任务校准数据时，生成器用浮点与低位模型的输出差选合成样本，再训练低位模型；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1924) 已分校准人口和重构目标；这一有限学生对照不决定目标硬件的量化选型 |
| [Robust Pruning v1](https://arxiv.org/html/2310.13191v1) | 2023-10-23 | 用已剪上游实际输入、未剪模型输出参考重估后续层，再选稀疏权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1095) 已分重构质量和实际稀疏消费；不把小分类器防御对照当知识保持或通用发布门限 |
| [TriPosT v1](https://arxiv.org/html/2310.13522v1) | 2023-10-23 | 从学生实际错误轨迹制备有外部反馈的修订示范，并把初答正确与修正后正确分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#L160) 已分修复对象、修复归因和部署验收；训练侧 [Ch30](../../../../books/part-04-training-system/30-lora.md#L1253) 不另加同主题 |
| [DataComp v5](https://arxiv.org/html/2304.14108v5#A13) | 2023-10-23 | 重要修订，相对 [v4](https://arxiv.org/html/2304.14108v4) 新增同曝光预算下的检测器筛选与硬均衡反例；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#L305) 已分配额、独特样本覆盖和重复；该反例不规定更好的权重 |
| [Tokenizer Unfairness v2](https://arxiv.org/pdf/2305.15425v2) | 2023-10-23 | 重要修订，相对 [v1](https://arxiv.org/pdf/2305.15425v1) 新增词表子集对固定英文平行语料的代价曲线；不重复评分 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#L369) 已分语言域、词表预算和独立成本；未实测的替换方案不进入默认设计 |
| [Trained Transformers Learn Linear Models in Context v3](https://arxiv.org/html/2306.09927v3#S4.SS1) | 2023-10-23 | 重要修订，相对 [v2](https://arxiv.org/html/2306.09927v2) 纠正有限训练示例长度下的 ICL 收敛口径；不重复评分 | 深入完成 | 仅报告：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#L125) 不将小假设类结论转成真实 LLM 示例数量或泛化规则 |

## 4. 证据与知识整合

### [DPM-Solver-v3 v1](https://arxiv.org/html/2310.13268v1)

§§3–4、Table 1 与 App. E/J：先从特定模型离线估计经验统计、预积分，再改写被离散的项，缓解极少求值时的误差；不修改训练目标，须支付统计估计的额外时间与执行数据。CIFAR10 的同 EDM 旗舰组，50k 生成样本、5 NFE 时 UniPC/v3 的 FID 23.52/12.21，20 NFE 时 2.01/2.02。策略设置随预算调整，NFE 不是等墙钟，FID 也不代表指令质量或开放模型总成本。用本窗同期 arXiv 归属，OpenReview 的早接收字段、只含薄 README 的仓库都不证同版早于本窗，完整可读早稿若到只重开此项。

### [FiD Token Elimination v1](https://arxiv.org/pdf/2310.13682v1)

§§4–6、Figs. 4–5 与 Table 1。FiD reader 在解码中按 cross-attention 信号减少后续层可读的 encoder token；这发生在检索和编码之后，不是少检索、改变文档级索引、永久删除证据或 decoder 自注意力 KV 驱逐。作者用每题 100 个已检索 passage、单加速器、batch 1、4 beams 的设置测 reader。FiD-Base 在 MS MARCO 的 62.2% 时延降低是过滤与 CALM 层早退的组合、在作者 2% 质量下降界下的工作点，不归给单独过滤；NQ 的单独过滤影响有限。另一个按质量选参的 ELI5 测试表里，单独过滤的 ROUGE-L 由 26.24 到 26.65，F1 由 31.46 到 30.32，不是同一时延工作点。[早仓公开事件](https://data.gharchive.org/2023-10-19-10.json.gz)和固定旧树只证明标题仓，不证明这些结果窗前公开。Ch76 已补交付之后的后续层读取预算，保留独立验证支持证据与终答、全请求计费及完整读取回退；Ch44 的解码职责不变。不将论文计时当生产 SLO。

### [Cache & Distil v1](https://arxiv.org/html/2310.13561v1)

§§3–5、Tables 3–4 及 Fig. 5。分类学生用过去的教师预测标签周期重训；一次教师调用既可回答当前题，又提供训练数据。相同实验预算轴上，FEVER 的 margin sampling / front-loading 在线准确率 AUC 为 0.753/0.734，期末学生的准确率曲线 AUC 为 0.678/0.686。两列分别测混合在线行为和最后学生，不是单一预算点准确率、缓存命中率、现金价格或末端延迟。Openbook 的难例上教师相对学生的边际改善较大，却也可产生更嘈杂的教师标签，不能把困难当正确标注资格。Ch62 已在固定端点级联之后补入教师调用对未来学生的影响，分别验在线服务与期末学生质量，保留标签资格、完整成本与保守路由回退；Ch70 的成本核算职责不变。

### [Outlier Suppression+ v2](https://arxiv.org/html/2304.09145v2)

[v1](https://arxiv.org/html/2304.09145v1) 已有 shift/scale 等价迁移、BERT 4-bit 和 OPT/BLOOM 减位对照；v2 §5.3/Fig. 3/Tables 3、10 才补 per-token LLaMA 和 OPT 4-bit 组宽。Table 3 的 per-token LLaMA-1-7B WikiText2：FP16 5.68，INT4 SmoothQuant 16.87、OS+ 14.17；优化有增益但并非 4-bit 无损。论文把 FFN 乘法后异常信号对应层是否量化另列表，不混用 two scopes，不从任务表推导实际位宽覆盖、原生 kernel、吞吐或延迟。Ch49 现有量化和执行分账足以容纳。

### [Query Rewriting v2](https://arxiv.org/html/2305.14283v2#S6.SS2)

[v1](https://arxiv.org/html/2305.14283v1) 已提出用 reader 反馈训练小改写器；v2 §§6.1–6.3/Figs. 2–3/Table 4 新增过程和链路分账。在 AmbigNQ 同 BM25 条件，原问 retrieve-then-read、LLM 改写、经 BM25 训练的 T5 改写，命中率为 76.4/77.5/82.2，reader EM 为 45.80/46.40/47.80。命中是归一化的参考答案文本出现在检索内容，不是证据充分；表中 100% 命中的行是原方案命中子集，不是全集可实现反事实或统一分母上界。训练改写器并未在两个检索器上等价训练。Ch76 已独立验改写、检索、支持和终答；本表只支持对这个组合分账。

### [Linguistic Binding in Diffusion Models v2](https://arxiv.org/html/2306.08877v2#S4.SS1)

[v1](https://arxiv.org/html/2306.08877v1) 已用结构约束处理实体与修饰语错配，已有三组偏好比较；v2 §§3–4、G.1 和 Table 2 新增按属性及实体计数。用 A&E 的 prompts 比 SynGen 和 A&E 基线，正确绑定 94.76/81.90、错误绑定 23.81/63.81、实体遗漏 2.82/1.41（后两者越低越好）。绑定改善与遗漏稍升可并存；两个绑定量尺分别以属性为分母，不必互补，遗漏按实体算，也不是 Table 1 的三人多数偏好。Ch66 已明确保留同对象正确属性、错落属性和实体存在三分账。无证据将局部人工对照扩到任意提示、自动语义评估或更少推理费用。

### [ZSAQ v1](https://arxiv.org/html/2310.13315v1)

§§3–5/Tables 1、3 及 App. A.2。先有任务适配过的浮点教师和从 PTQ 出发的学生；仅在低位学生适配阶段用合成输入，不是从未对真实任务使用数据，也不是免训 PTQ。生成器针对师生输出分歧提案，学生反向减少分歧并考虑近邻参数扰动。Table 1 中 BERT-base W4A8 的 GLUE dev 均值，PTQ/随机 token QAT/该法为 75.98/75.81/78.30，但 MNLI 单项由 PTQ 77.24 退至 76.64；OPT-350M W4A4 的 WikiText2 PPL 为 PTQ 62.89、该法 61.22、真实数据 QAT 51.72、浮点 19.21。作者训练用单 A100 40GB，不提供同质量原生低位端到端计时。Ch49 已要求分开认定校准人群、目标、部署格式与回归；这么小的条件对照不替合法真实数据或较高位宽退路。

### [Robust Pruning v1](https://arxiv.org/html/2310.13191v1)

§§4.2–4.3/5.4、Tables 1–2。用多个微调点的权重平均形成 dense 起点；按实际剪后上游输入估计后续层相对 dense 输出的偏差，再决定稀疏重构，部分不剪的头也需重新校准。仅采防御性评测结论：BERT-base 的 SST-2 在 Table 1 的 50% 行，作者方法干净准确率 88.31、受测扰动下保有准确率 43.1；同表 dense Weight Average 相应为 91.4/30.4。更好的局部抗扰动结果伴随干净质量退步，起点和重构共同构成方案，不证明回归来自单一重估步骤，也不证明预训练知识可测量、任意扰动下可靠或名义零权重已实现稀疏吞吐。须计权重制备、重构、校准和实际 kernel；保 dense 和较保守稀疏回退。未运行代码、不采扰动构造。

### [TriPosT v1](https://arxiv.org/html/2310.13522v1)

§2.2–2.5/§3、Tables 2–4。区别是用目标学生自己的错误作为修订条件，再由外部反馈/参考验收筛训练轨迹，而非只模仿教师从头生成的现成示范。LLaMA-7B 三次运行：Table 3 的 Logical Deduction unseen 准确率在一轮与三轮为 22.00/15.00，追加循环并不单调；Table 4 的 Date Understanding 把 37.01 总准确率拆为直接正确 33.76 与修正贡献 3.25 个百分点。Table 4 的 Logical Deduction 总值与 Table 3 三轮末值不一致，故不用它们拼跨表收益。seen/unseen 是同四类任务的难度分组，不是新域；有的反馈脚本可给，有的由教师提供，不能由模型自发修正或监督已免除。Ch80 既有口径要求保持修复对象、原错例与前后结果，计全部反馈、筛选、重训及终验，不迁移为运行时默认。

### [DataComp v5](https://arxiv.org/html/2304.14108v5#A13)

[v4](https://arxiv.org/html/2304.14108v4) 已有固定训练协议、多个规模与基础过滤结果；v5 App. M/Table 13 新增检测器模式。中规模每行 128M 样本曝光，原未过滤池在 38 个数据集均值 0.258，加“检测到对象”是 0.263，检测类别硬均衡是 0.141；已用图像与 CLIP 联合过滤的池为 0.328，再按检测类别硬均衡是 0.136。等曝光不等独特样本数量；长尾过度重复和对比学习负样本污染是作者解释，不是从同表识别的独立原因。训练费以外还有检测、筛集和验证；Ch27 现有分配配额与重复控制原则成立，保原池和分片回归，不概括成所有平衡都有害。

### [Tokenizer Unfairness v2](https://arxiv.org/pdf/2305.15425v2)

[v1](https://arxiv.org/pdf/2305.15425v1) 已有 FLORES-200 的配对长度差异、时延与计费分析；v2 §6/Fig. 3 新增 cl100k_base 子集曲线及先单语再合并的设计建议。曲线在固定 FLORES-200 英文文本上，保约三分之一词表，需约多 10% token；曲线不测把空出词表重分给其他语种后的收益、训练成本、checkpoint 兼容或端到端质量，且同一语料的名字与主题可能偏英语。Ch11 已按语言×领域检验词片数量、目标上下文与下游质量；讨论不变成静态配额或账单倍数。

### [Trained Transformers Learn Linear Models in Context v3](https://arxiv.org/html/2306.09927v3#S4.SS1)

[v2](https://arxiv.org/html/2306.09927v2) 的 Def. 3.2 写任意小测试误差；v3 Def. 3.2/Eq. 3.2 改为允许非零余量，Cor. 4.3 按不同训练与测试提示长度分开陈述：训练提示长度固定所留误差不能只靠将测试提示延长而保证消除。针对单层线性 self-attention、指定高斯协变量/线性任务、总体平方损失梯度流及初始化；余量的上界也不是普遍不可约下界。未把更正搬成自然语言 LLM 的定量规律，也没有新的在线执行对照。

## 5. 缺口与下一步

- **本窗终态保留项，不用于正面证据、Books 或无遗漏断言。** [Sycophancy / SALMONN / Particle Guidance](../_sources/daily-20231024/DISCOVERY.md#独立首批准入与机构核对)的早公开 note 已知，早附件不可取；仅在恢复其时点正文、或能独立证实本窗表图的增量时重开。其他机构缺档按 §2 的指定原件或可见时钟，只重开受影响源。
- 另隔离[早期公开制品及论坛确版差额](../_sources/daily-20231024/DISCOVERY.md#与早期制品分账)：S3、歧义一致性、ScaleLong 已有窗前可定位的技术内容；SILC、OCaTS、Auto-Instruct 及 T-SAS 的实际早版表或正式公开时钟未闭。仅以早确版与本窗证据的实际差额，或足以排除窗前公开的正式记录重开相应项；不列候选、不写书、不支撑无遗漏。同日 Qwen 两提交的净差已实核，只在恢复当窗公开时钟时重开。

## 6. 复核

复核者：Carver（非原首批作者）；主对话（非续作者）

[首批回执](../_sources/daily-20231024/DISCOVERY.md#独立首批准入与机构核对)把三条早稿歧义隔离；DPM-Solver-v3 及首批代表排除通过。[实际稿复核](../_sources/daily-20231024/INDEPENDENT-REVIEW.md#实际稿与日级复核)覆盖后续 11 项的原榜归属、确版对照、Books 判断以及具名早公开、机构范围和代表排除。FiD 与 Cache & Distil 两处单独核对了[实际书稿及上下文](../_sources/daily-20231024/INDEPENDENT-REVIEW.md#两处-books-实际写后)，未以写后代替日报验收。

结论：通过
