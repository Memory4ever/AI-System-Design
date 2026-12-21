# 2023-11-04 独立首批准入校准

复核者：主对话（非 11 月 4 日日报作者）。首批仅做准入校准；后续证据层分批写在下文，实际日级结论查日报 §6。

实取 [11-03 15:35:06Z 原榜](https://web.archive.org/web/20231103153506id_/https://arxiv.org/list/cs/new)，1,197,575 bytes、605 个唯一榜位，SHA-256 `d7d1425e2ad8234aac6a0c36c3687abf4323def903e8e61f4f5725edf0a98954`，独立复核下列 New 和 Replacement 正确落栏。窗口使用北京时间 2023-11-03，关联 DST 名义锚不代超出此榜的公开时间。

| 项 | 非作者判断与必要边界 |
| --- | --- |
| #270 [FlashDecoding++ v1](https://arxiv.org/html/2311.01282v1#S3) | 准入，深入。Eq. 4 明确同一常量移位算分子/母，末归约仍存在；出界重算整向量是有限数值范围的恢复路径，Fig. 5 的 OPT-6.7B 根本未采用这条机制。Fig. 6 的示例数值旁文与不等式不作为程序阈值；不要用样本分位数代生产回退率。整引擎、GEMM 和部分 Softmax 分别计量。 |
| #67 [Pretraining Data Mixtures v1](https://arxiv.org/html/2311.00871v1#S3) | 准入。Fig. 2 是同一合成任务预测误差，稀疏单配方跨到稠密时反退；Fig. 3 在中等稀疏区域的混合预测既不等两极之一。机制是能力观察，不声称内部执行离散选择，保留连续函数/离散文本的证据断点。 |
| #81 [RoboVQA v1](https://arxiv.org/html/2311.00899v1#S4.SS2) | 原榜证明该次 v1 公告，不证明全渠道首公开；暂不准入，恢复同版旧公开或旧稿差额后再决定。论文离线 100 episodes / 854 steps 的人审，与实机人操控、自动低层执行是不同人口；Fig. 5 的完成依赖人工补救。若能确版定日，可审干预率与成功率分责，不作真机自治保证。 |
| #98 [Bridging the Gap v1](https://arxiv.org/html/2311.00938v1#S3) | 准入。§2 将采样混合带入训练损失，两个分支计算换来的 FID/步数变化限 CIFAR-10/DDIM；同版 §3.2 的 SD1.4 明列失败样本，且仅定性，不将平均 FID 差说成墙钟或通用可替换性。 |
| #85 [PRESENCE v1](https://arxiv.org/html/2311.00913v1#S6.SS3) | 准入。Table 5 同 200k 步中 zero-shot TyDi QA 从 49.09 到 46.47，translate-train 同任务反向；不同温度、样本人口与每步预算共同影响，不把梯度范数当独立数据质量标签。 |
| #278 [AWEQ v1](https://arxiv.org/html/2311.01305v1#S4) | 准入限组合消融。Table 4 同 OPT-175B W8A8 无 AWE 只加 BC 的 ARC-e 略退，仅在已加 AWE 时从 70.02% 到 70.29%；反向通道缩放不独占、精度表不证 kernel 或服务收益。 |
| #300 [GPT-4V judge v1](https://arxiv.org/html/2311.01361v1#S5) | 准入仅作评价机制。Table 7 交换次序后的一致性在图到文/文到图为 92%/51.5%，不是两种评价协议对同人口测得的差；偏首/偏尾接近不证明逐项稳定。 |
| #568 [QUIK v2](https://arxiv.org/html/2310.09259v2#S4.SS2) | 重要修订拟准入，不重报 v1 的 outlier 分流。Prefill 单 batch 2048 tokens，Falcon 180B 的全量化模型 542 token/s 与无法装入的 FP16 单 block 估算分开，不能报同机双全模实测速比。 |

普通抽核以领域专用 #25、初筛不能证关键增量的 #18 各一例；#59 与 #61/#144 只作范围与防御可分离性判断，不使用操作内容。Google 的 [KwikBucks 官方文章](https://research.google/blog/best-of-both-worlds-achieving-scalability-and-quality-in-text-clustering/)明确指向既有 ICLR 论文；没有确认的新论文内容或另行可比较的全链运行证据，博客不重入新机制。上述范围外没有签结论，后批与机构高信号仍须完成。

## 独立二批：两个项目公开事件

复核者：Nash（非 11-04 作者）。北京时间来源窗 2023-11-03；本节只判断两个项目事件的准入，未重核前 7 项、未跑评测、未签 §6。两项即使采用也仅报告，不作已发布 SDK 能力或模型性能证据。

- **ChatGLM3 PR #151：窄准入为公开接口兼容提案，建议 5；须改版本关系。** 独立重放 [GH Archive 11-03 05Z](https://data.gharchive.org/2023-11-03-5.json.gz) 得到事件 `33062291234`、`opened/public=true`、`05:00:53Z`、base `111787e7` 与 head `e8c0639a`；[PR API](https://api.github.com/repos/zai-org/ChatGLM3/pulls/151) 给创建 `05:00:52Z`（BJT 13:00:52）及次日 `07:34:47Z` 合并至 `dev`（BJT 11-04 15:34:47）。关键纠错：[head 的提交原件](https://api.github.com/repos/zai-org/ChatGLM3/commits/e8c0639aa73bc5307a50eadf1e3a2e63ad5cc3d0)列首父就是 [`0ea4b117`](https://api.github.com/repos/zai-org/ChatGLM3/commits/0ea4b11716abe23fb3a1b1bde716499692c103da)；提交时钟分别为 `04:59:27Z` 与 `04:59:12Z`，所以 `0ea4b117` 不是 head SHA，却已在开帖树内，不是开帖后的第二次公开事件。精确 base→head 比较确见旧式 `functions`、`function_call`、结束原因的接口层适配；只采模型消息与传输模式分层，不采操作路径、完整协议兼容、实际发布或权限隔离。
- **DeepSeek-Coder issue #5：窄准入为评测协议公开复跑案例，建议 5；不作为模型质量反证。** [首帖原件](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/issues/5) `11-02 19:14:26Z`（BJT 11-03 03:14:26）报告同名 33B Base 的厂方 56.1% 对重生成 51.2%；[同作者回帖](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1791566659)同时改提示和清理。[另一人复跑](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1792079352)在 BJT 11-03 17:03:00 报 53.6585%，配置为 FP32、batch 1、上限 650、`do_sample=false`；权重未给固定 revision，不能把配置里的温度字段视为采样因果。唯一可用判断是分开冻结权重、生成与后处理，否则重生成分数不可直接比较。[厂方提供已有输出的复评分](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1793036761)由首帖作者在 BJT 11-04 04:12:25 报告，既窗外，也不是从相同模型及协议重新生成。未发现本窗严格匹配的因果对照，建议删除任何本窗已复现、单因素解释或厂方作者亲自复跑的暗示。

## 独立三批：11 个表外 New

复核者：Nash。独立复取同日 [CS 原榜](https://web.archive.org/web/20231103153506id_/https://arxiv.org/list/cs/new)（SHA-256 `d7d1425e2ad8234aac6a0c36c3687abf4323def903e8e61f4f5725edf0a98954`），逐项核对下列均处 New 栏、身份与确版题摘；只复核送审的 11 个，不从此推断其它榜项或机构覆盖。拟放行 10 个，仅报告；#165 转非操作性排除。#18 是新反证触发的局部重开。

| 项 | 独立判断与证据边界 |
| --- | --- |
| #18 [WTaG v1](https://arxiv.org/html/2311.00738v1) | **准入 5。** §6.2 Fig. 5(c) 的三条路径在何时说话接近随机；评价说什么只用真人教师实际开口的时点，但当次话语未作为提示。Fig. 7 是 6 段、936 个时间点，每点两评，Cohen κ 为 helpfulness .14、annoyance .02。两任务不是同一人口上的端到端准确率，936 不作独立用户数。 |
| #19 [DataSculpt v1](https://arxiv.org/html/2311.00739v1) | **准入 5，仅通用非生医分类。** §3.3/3.5 用带标签验证样本选 ICL 示例并估准确率门，部分示例还有人工标注。表 6 去任一门扩大覆盖，但去准确率门往往使下游结果更差，去冗余的影响则按任务变化。不是免标签，不把平均覆盖或弱标签准确率当下游净收益。 |
| #63 [Contextual N-Grams v1](https://arxiv.org/html/2311.00863v1) | **准入 5。** Pythia-70M 同一个德语神经元可在 ckpt 13 被探测到 F1 .90，均值消融对德语损失却在 ckpt 20 只约 .4%、ckpt 100 超 10%。被选 n-gram 的效果另测；warm-up 时间相邻不做因果归因，不外推所有层或所有机制。 |
| #100 [Gaussian Mixture Solvers v1](https://arxiv.org/html/2311.00941v1) | **准入 6，局部反例。** 附录 D.1 表 2 的 8-Gaussian 在 K=10 时 GMS 0.0035 低于 SN-DDPM 0.0661，尽管正文概述称占优；K=5 则相反。三阶矩/额外网络成本与有限步数分开，不推等墙钟或所有逆条件分布。已具名的 NeurIPS 终稿不反证窗前公开；只凭可定日、含相同实验的旧正文重开归属。 |
| #165 [Learn to Refuse v1](https://arxiv.org/html/2311.01041v1) | **不纳入，留非操作性测量排除。** §4.1 表 1 的 654/817 是 MC1 作答数，65.1% 是已答正确率，46.6% 是全答基线；用同一 TruthfulQA 的题面先构建 KB 再评价，没读答案选项也不是测试独立。表 2 另把同题的 gold knowledge 部分装入 KB，仍非新题证据。仅在取得与建库隔离的题集、各组覆盖及已答错误的非操作性证据后重开，不保存危险例题或提示。 |
| #182 [Naver DistilWhisper v1](https://arxiv.org/html/2311.01070v1) | **准入 5。** 表 2 同 3K 语句、Whisper-small 的 FLEURS 三语平均 WER 20.4→20.1，但泰米尔语 25.4→25.7；不混 10K/28K 人口、参数与实测耗时。arXiv 的 9 月投稿说明不等公开，[官方目录](https://europe.naverlabs.com/research/publications/distilwhisper-efficient-distillation-of-multi-task-speech-models-via-language-specific-experts/)明确是 2024 ICASSP，且与 HF 同名家族不相等。 |
| #212 [QA 一致性 v1](https://arxiv.org/html/2311.01152v1) | **准入 6。** §4 表 5–6 是已标注 PopQA 的 20% 留出预测准确率，不是 QA 回答本身正确率。Flan-UL2 全类别 SCons/Cert/合用 .886/.892/.902，常猜错误基线 .874；类别正确先验 >.1 切片合用 .781、基线 .696。留出不等实体/模板族隔离，不能给新域外推；多次采样和监督回归均是费用。 |
| #222 [CRUSH4SQL v1](https://arxiv.org/html/2311.01173v1) | **准入 6，仅正常授权任务。** 表 2/3 的 SpiderUnion 为半合成同一人口，10 列时 CRUSH/Single DPR(OpenAI) recall .83/.77、同 RESDSQL EX .60/.53；CRUSH 30→100 列 recall .92→.97 但 EX .64→.62。它是登记 schema 的检索选择，不是将假设列用于执行，不作为跨库权限或等成本结论。 |
| #279 [Factual Consistency v1](https://arxiv.org/pdf/2311.01307v1#page=7) | **准入 6。** §5.2 表 3 是同 Atlas-base、同一事实的释义共享检索输入，相关输入使一致性 .74→.79 而准确率 .80 不动；两种无关输入准确率 .42/.42、一致性 .61/.58。取同模型输入干预，区分一致性与真值，不用跨参数量总体比较当等 FLOPs；和 #212 的正确性预测不是同一事件。 |
| #315 [SDE/ODE 编辑 v1](https://arxiv.org/html/2311.01410v1) | **准入 6，理论证据建议深化。** §3.2 定理 3.1/3.2 讨论不同初值分布经各自共享演化的边缘 KL：同一 SDE 下按 Fisher 信息项收缩，匹配 ODE 流下保持；有正则性、同动力学与扩散系数要求。表 2 用 DDPM 对 DDIM 的特定修补与掩膜设置，不是只打开噪声的等成本实验；不推任意离散过程或语义保真。 |
| #344 [Implicit CoT v1](https://arxiv.org/html/2311.01460v1) | **准入 6。** 表 3 同 GPT-2 Medium 的 5×5 乘法无/隐式/显式准确率 .02/.96/1.00，相对 batch-1 吞吐 1/.73/.14；GSM8K-Aug 同三组 .17/.22/.44，隐式更快不等同准确，训练教师与层级蒸馏成本不消失。不由输出没有轨迹推理成过程可解释或普适。 |

## 独立四批：8 个重要 Replacement

复核者：Nash。复取 605 行同期原榜，并用指定相邻版本的实际证据比较；下列均仅报告本次差额，不重复评分，不作 Books 写入。准入不等于整日报验收。

| 项 | 独立判断与必要更正 |
| --- | --- |
| #448 [SIESTA v2](https://arxiv.org/html/2303.10725v2) → [v3](https://arxiv.org/html/2303.10725v3) | **准入。** v3 附录 L 表 10–11 新增 Places365-Standard 与 CUB-200。Places365-Standard 同 SwAV/MobileNetV3-L 初始化、无增强、总更新上限 7.21M，作者的 4.4× 指同硬件相对 REMIND；回放节奏、LR 与实现不配平。CUB 另为 42K 更新上限且全缓存，不能混人口；先前已有的 ImageNet 计时及 Places365-LT 不重收。 |
| #451 [CAMEL v1](https://arxiv.org/html/2303.17760v1) → [v2](https://arxiv.org/html/2303.17760v2) | **窄准入。** v1 未有 HumanEval，v2 §5.3 表 3 的 HumanEval+ pass@1 为 CAMEL-7B 12.2、Vicuna-7B 9.9、gpt-3.5-turbo 61.7，LLaMA-7B 该栏留空；基础 HumanEval 的 14.0/10.5 是另一人口。同版本角色流程对单答与评审虽各有实验，但训练语料、调用量和协议不匹配，不归因角色架构，不采用自主攻防或危险任务。 |
| #473 [Online Continual Learning v1](https://arxiv.org/html/2305.09253v1) → [v2](https://arxiv.org/html/2305.09253v2) | **准入。** v2 附录 B Fig. 5 新增固定特征提取器、相同评测延迟口径下的 CGLM/CLOC near-future 评价，作者报 5–10% 差距，降低相邻标签解释的充分性而非证明从未利用相关；附录 C 的 512/2048 跨骨干变化不单归维度。CPU 时间是提取特征之后的子流程，不能替全链成本。 |
| #474 [UniControl v2](https://arxiv.org/html/2305.11147v2) → [v3 Table 1](https://arxiv.org/html/2305.11147v3#S1.T1) | **窄准入：共享结构与九份控制分支的预算披露。** v3 表 1 新列包括两侧共享的 1065.7M 基座，控制分支 361M 对 361M×9，并给总量约 1.44B/4.32B。v2 未给这组独立对比，新披露决定怎么看多任务结构的静态体量，不是给运行时收益。表中 adapter 0.06M 和 Fig. 2/附录 A.1 的每任务约 70K、共九个不闭合；明确保留，不采用精确 adapter 总额、精确压缩比、运行显存或速度，旧质量表不重收。 |
| #501 [AVIS v2](https://arxiv.org/html/2306.08129v2) → [v3 Appendix F](https://arxiv.org/html/2306.08129v3#A6) | **窄准入：可定点的失败反例，不是新性能。** v3 新 Figs. 20–22 显示证据已返回但规划忽略、证据抽取选错、工具本身给错信息三条不同路径；都可能形成错答，单看检索是否成功无法归因。此差额支持分层诊断，不认有人口分母的失败率、新工具策略或主表准确率重测；只核一般视觉问答例，不复述工作流。 |
| #517 [VoxPoser v1](https://arxiv.org/html/2307.05973v1) → [v2](https://arxiv.org/html/2307.05973v2) | **准入纠错。** 两版真实域 Table 1 同五项 LLM+Prim. 扰动分子皆 0/10，总计 v1 误印 14.0%，v2 改 0.0%；静态 24.0% 和本法 88.0%/70.0% 不变。不是重跑、算法增强或实验总体零成功；仿真不替真实域。 |
| #521 [BDIA v4](https://arxiv.org/html/2307.10829v4) → [v5](https://arxiv.org/html/2307.10829v5) | **准入新增评价，须改新旧归属。** v4 §4/Alg. 1 已有 BDIA-EDM 及不承诺 EDM 可逆的声明，v4 表 3 已有 CIFAR10 35 NFE 1.85→1.79；不得当 v5 新结果。v5 表 2 新增 CelebA 与 40 步，表 3 增 FFHQ/AFHQV2/ImageNet64 和额外 NFE；FFHQ 39 NFE 的 2.64→2.54 是真正新对照。每设 50K 图，附录 C 明列 CIFAR10、ImageNet64 的带类别条件 checkpoint；无文本不等于无条件，NFE 不等墙钟。 |
| #563 [EMO v2](https://arxiv.org/html/2310.04691v2) → [v3](https://arxiv.org/html/2310.04691v3) | **准入。** v3 新表 10 在 Recycled Evol-Instruct-70K 的 MLE/EMO 对照为 LLaMA2-7B 76.2→78.8、13B 82.6→84.8（805 指令，同 text-davinci-003 基准，GPT-4 评审）。表题虽写四底模，实际两组；不混旧 Alpaca-GPT4 表 9 或 Auto-J/PandaLM、不可转人类偏好或首次训练目标。 |

## 独立五批：代表排除与防御边界

复核者：Nash。仅补 §5 新送的 #463/#483/#584/#88，不重复已有 #25/#59/#61/#144 的抽核，不认领域、机构或未送榜位已闭。

| 项 | 独立判断 |
| --- | --- |
| #463 [Greater-than v4](https://arxiv.org/html/2305.00586v4) → [v5](https://arxiv.org/html/2305.00586v5) | **维持排除。** §3.2 两版恢复/反置的概率差都是 72.7%／−36.6%；图 5 的两份地址分别复取，各自父子字节相同（128,619／77,809 bytes；SHA-256 分别前缀 `70eec55a`、`05170307`）。有图注排版变化，不计图 5 的新证据，也不声称全稿或全部图资源相同。 |
| #483 [LLM/World Model v1](https://arxiv.org/html/2305.14909v1) → [v2](https://arxiv.org/html/2305.14909v2) | **维持排除。** 可见 8 个表格行和 4 个图表注规范化一致；表 2 的 Household/Logistics 三路仍分别为 15/0、95/100、48/33%，外给状态及外部符号校验不是新建。仅核正常任务的评价人口与变化，不把文字重述转成新实证/真实设备保证。 |
| #584 [Distraction-aware Reader v1](https://arxiv.org/html/2310.17490v1) → [v2](https://arxiv.org/html/2310.17490v2) | **维持排除。** 官方标 camera-ready；两版 75 表格行、12 图表注与 63 段正文去格式后未见实质差额。不声称图片像素、压缩包或外部制品逐字一致；不足以新增读者机制或评估条件。 |
| #88 [MIST v1](https://arxiv.org/abs/2311.00919v1) | **只作非操作性防御范围核查，不入正面证据。** 原榜与精确 v1 摘要只采区分隐私风险与正常测试准确率的测量要求；摘要的经验改善不等形式化隐私保证，也没核可独立采用的等效用/成本边界。HTML 未取得可用的限定位置，不用 2024 v2 填本窗；只有安全可分离的 v1 总体效用/成本及适用范围到手才重开，不记录攻击、数据或复现步骤。 |

## Ch44 FlashDecoding++ 独立写后复核

复核者：Nash（非 Books writer）。**实际改动通过，可供 Dirac 在 11-04 §3/§4 链接；不代签日报 §6。** 读取工作树 [Ch44「为什么单请求难以喂满 GPU」](../../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu) 与该文件相对索引的实际 diff：一处 hunk，只增正文一段及空行（`2/0`），前为单卡 tiles 的放宽/代价，后为跨卡 KV 与统计归并；原两段未替换，owner 为 `INFER-DECODE`。按 [FlashDecoding++ exact v1 §3](https://arxiv.org/html/2311.01282v1#S3) 的 Eq. (3)–(4)、Fig. 5–6 和 Recomputation 逐句核：同一 query 行的各分块共用参考值，抵消只在精确算术中成立，各块独立累加加权 value 与权重和，最后仍汇总并相除；任一参与归一化的 score 越界中止该行快速路径，全行用同步稳定分块方案重算。原文因 score 范围较宽未给 OPT-6.7B 用该支；采样的单 score 入区占比不是请求回退率，不能跳过 dtype、误差、形状、越界检查、重算与尾延迟成本。

段内没有复制 Fig. 6 的示例阈值，也没有引用 §6.2 的整引擎 1.37×/1.24× 或声称该段本身带来 TPOT／SLO 收益：两者是整方案的不同评估口径，不是 §3 的独立消融。无源码复跑；本回执只验收已写段落、证据边界和邻接，不验收全日。

## 独立末批：候选正文、确版差额与排除

按同期三段原榜重新绑定末批榜位与已保存的 58 项实稿。复用先前可核回执，不把独立准入与全部证据、Books 或历史目录等同。另对读以下完成后才落稿的材料：

- #43 的 far/near-FPR 各从 Table 1 独立核得，训练端的类均值/协方差损失不等部署门；#79/#80 同为 AudioLDM，但 v1 各自的 Table 1/Table 4 给的是不等人口的 1,525 条、300 条与评分/偏好，分别确认自动代理不单调及开放/专家提示反向。#114 两张表核到 Hanoi 的 `1/.58/.12→1/.94/.21` 和 Cooking 全匹配 `.71→.54`，只限给定问题描述的测量，不采执行流程。
- #145 本地三列复得 BLOOMZ `76.20/65.47/59.57`；#159 的固定历史 20/预测 10 和表中时间 `24.07 vs 25.85` 不是计数估计；#184 是 240 万训练步、8 seed、平滑 max，不是末值；#235 英语 `3.42/4.32` 两表交叉一致，弃冲突的挪威语列。#280 明确低/高频混合的 Table 6 与 A100 延迟栏不同工作点；#329 只核所列防御性结果在自然漂移、干净域符号反向，无跨域保证；#335 复数 `k=22`、默认 `k=31` 分开，TopicGPT 只作局部分类依据。
- #425 有参考/无参考两个信息权限分开，不采用 .80/.82 的冲突 FPR；#449 确认新提议的 base/novel `56.69/34.66→64.32/51.34` 是 AR 不是末任务；#510 双实验分别为样本量 `54.2→53.4` 与隐式/显式辅助 `55.4→54.2`；#587 用两份 PDF p.19 Table 7 验到 `41.4→65.6` 属 baseline 而非所提轨迹表示。#476 用 [v1](https://arxiv.org/html/2305.13009v1) 与 [v2](https://arxiv.org/html/2305.13009v2) 证实 SSC/TSC 的定义原有，本次两组分别为 v2 Table 4 的合成语音准确率和 App. A.2 新增转写后 PPL；`.29` 匹配的是所采用的输出多样性工作点，不认证真实语音质量。
- 对另一批晚落稿逐项核：#11 Table 3 AVG、#150 FID/KID/LPIPS 权重条件、#188 区间等时间的局部反例、#255 只视同批动作监督的受限对照、#353 WER 与非流利帧分责；#444 两届数据与同检索池、#453 BLOOMZ 小模型提示反退、#471 表 4 的同任务模态消融、#484 附录 H 调用与墙钟、#509 新增人偏好人口、#512 错误子集而非全体的归因、#544 模拟两类任务示例预算反例。#568 唯一采用 v2 的峰值显存、Fig.8 时间拆分、Fig.11 精度占比，下投影基线在 v1 Table 1/App. A 已有，不当新实验。
- 排除层抽核 #64/#223/#366/#553 的主题边界；#311/#378 只保非操作性的范围与生效条件，不留执行细节。#492 两版保已知重建机制，正式实验依场景，不能当新的通用训练效率；#507 两版 WikiText103 的 Table 1 各列复得一致；#535/#541 用父子版所有实证表对照，各 4/6 个表文本一致；#559 的改标不改测量数值。#561/#572/#591/#600 是确版资助/版本戳/示意标签/作者标识一类差别，不重收机制。#308 在窗前固定 repo 公开的评分/统计证据不收第二次；#104/#147/#319 虽有可读后件，尚欠其历史对照或权限，不作为负覆盖证明。
- Books：对比上述候选的现稿 owner，保持“已有覆盖”与“仅报告”而不把局部数据升级为领域规则。Ch44 实稿的参考常数、最终归约和越界整行回退已独立写后；Ch24 实稿已独立读到同一过程、两份初始边缘和 Fisher 积分严格条件，未扩写成采样实测。复核边界仅限项目主题、全体入表候选及具名高信号，未把 605 个榜位变成逐篇全文队列。

## 独立六批：New 余项与同事件新意

复核者：Nash（非 11-04 作者）。核 [交接首组](CROSS-CALIBRATION.md#new-余项的第一组证据) 四项的确版机制、关键评价和具名公开反证；[同期 CS 原榜](https://web.archive.org/web/20231103153506id_/https://arxiv.org/list/cs/new) BJT 2023-11-03 的 #92/#102/#194/#244 确属 New，但公告不替旧版公开时钟。建议 1 项按本窗新定量证据窄准入，3 项归属保留；不改现有 29 项，不写 Books，不签 §6。

| 项 | 独立判断与必要边界 |
| --- | --- |
| #92 [M3L v1 §6.2–6.3／图 5–6](https://arxiv.org/html/2311.00924v1#S6.SS2) | **归属保留。** 视觉策略仍用视觉与触觉训练编码器，不是有触觉部署的等价物；图 5 的插入是 18 个训练物体、2 个留出物体，另两项为三种模拟任务中的物理／相机条件变化，五种子、最后四个 checkpoint 取样，不作真机结论。交接的 §5.3 应改为 §6.1–6.3。[同题 ICLR 匿名 PDF](https://openreview.net/pdf?id=FMsmo01TaI#page=7)的图 5–6、18/2、vision policy 与顺序训练对照已包含完全相同的拟采用命题；[ICLR 整体日程](https://iclr.cc/Conferences/2024/CallForPapers)和论坛挑战/API 403/空 CDX 不能给这份确版首次权限。不认当天唯一技术首发；只凭含上述对照的确版历史公开时刻、或 v1 独有且影响采用的具体实验再重开。 |
| #102 [E3 TTS v1 §4／表 2](https://arxiv.org/html/2311.00945v1#S4.T2) | **窄准入 5，仅本窗定量评价，不重收直接波形机制。** 独立复取 [GH Archive 08-12 07Z](https://data.gharchive.org/2023-08-12-7.json.gz)：公开推送 `31073471464` 于 `2023-08-12T07:20:18Z`（BJT 15:20:18），仓 `667533502`，head `97c73911ed65c6bcf6f2330a28d6812e39da25b0` 的 [演示 HTML](https://raw.githubusercontent.com/e3tts/e3tts.github.io/97c73911ed65c6bcf6f2330a28d6812e39da25b0/index.html)已讲文本到波形的迭代精炼并给试听，确版树仅有一页 [架构 PDF](https://raw.githubusercontent.com/e3tts/e3tts.github.io/97c73911ed65c6bcf6f2330a28d6812e39da25b0/unet.pdf)，未有表 2 的 MOS 结果。§4 当窗确版给专有单说话人、约 600 样本、1000 步 DDPM：E3 4.24±.06／Wave-Tacotron 4.07±.06／Tacotron+WaveRNN 4.36±.05；子词与字符配置不同，不是消融、等时延或覆盖多声线。§5 表 4 的说话人判别抽样次数不是 §4 的声波生成步数。若找到窗前带同一 MOS 和采样配置的确版，再只重开此定量理由。 |
| #194 [LAFT v1 §§5.2–5.5](https://arxiv.org/html/2311.01108v1#S5.SS4) | **技术命题成立，公开归属保留。** 表 2 只看合成非对称噪声；图 3 在 20Ng 分开去粗分、去细分的外部信号与把噪声子集损失换回模型伪标。自然标注噪声是表 4 的三个另测数据，TREC 72.34 对表内最强非 LAFT 68.90；表 5 同一训练集 20Ng 整体外部标签只 75.34%，不作真值、校准证书或净成本改善。[OpenReview 确版](https://openreview.net/pdf?id=DSmHC8bi3j#page=2)已有相同的表 4 数值及图 3，读到的是有作者稿，并非已证窗前公开；[ACL 正式刊本](https://aclanthology.org/2023.findings-emnlp.834/)列 2023 年 12 月，[10-18 Git 历史的 README](https://raw.githubusercontent.com/SongW-SW/LAFT/376a7f8f0da8944631134c44f0494ed3dba15966/README.md)只有项目名。论坛/API 挑战不能断言早稿不存在；只凭 OpenReview 确版可见记录或足以改变采用的当窗 v1 差额重开。 |
| #244 [OTCS v1 §§5.2–5.3](https://arxiv.org/html/2311.01226v1#S5) | **归属保留，窗前已证机制披露。** [GH Archive 11-02 12Z](https://data.gharchive.org/2023-11-02-12.json.gz)公开推送 `33041800189` 为 BJT 11-02 20:19:05；[固定 README](https://raw.githubusercontent.com/XJTU-XGU/OTCS/8e65a43a3e7e7a99953408c81e25bf0a0fa1e9f1/README.md)已链接同题 OpenReview 并展示条件训练机制。[该论坛的确版 PDF](https://openreview.net/pdf?id=9Muli2zoFn#page=10)也含同一个 Fig. 5 重采样/配对规模/取样对照；[NeurIPS 2023 政策](https://neurips.cc/Conferences/2023/CallForPapers)称接收稿在通知后公开，但推送只证明仓与链接已公开，未锁论坛论文附件当时的版本与权限，不能把通知日作为该 PDF 的确切公开日。技术上 FID 与基于 CLIP 的目标类别准确率不等真实逐例匹配；定理 2 在附录 B 的条件下界定对指定正则 OT 条件耦合的平均 Wasserstein 误差，分开耦合估计、score 匹配和先验失配，不证真实配对。只在取得含表 1/图 5 的日期可验确版，或确认本窗有影响采用的独有差额时重开。 |
