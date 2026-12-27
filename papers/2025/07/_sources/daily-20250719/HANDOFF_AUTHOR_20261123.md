# 2025-07-19 Daily 作者交接

[本日作者稿](../../19/README.md)，唯一窗口 2025-07-18 北京自然日。本次只记录该日，旧日报仅在确凿的同家族出处或窗口冲突上定点核，不改变旧候选、共享 Books、索引、State 或 Git。

## 公告与筛选停止点

- [Wayback 定位响应](./arxiv-cs-availability-1200.json)返回 20250718120946 UTC；[官方 CS 通告实际原页](https://web.archive.org/web/20250718120946id_/https://arxiv.org/list/cs/new) HTTP 200，保存为 [HTML](./arxiv-cs-20250718-official.html)，SHA-256 `bf29039a5e2579128b0721df20e96bb86cd315a7c48de4c6f50346bc4ccded53`。页面自称 Friday, 18 July 2025。直接解析 New 391、Cross 56、Replacement 267，合计 714 个不同 ID。没有使用 Catchup；公告日与精确版提交日分开。
- 仅复用[解析器的 OfficialList 类](../daily-20250712/parse_official_day.py)，不读取旧数据。按清单分类 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 分流为 276/37/204；在相关分类标题以 `KV cache / prefill / serving / inference system / parallelism / GPU / kernel / framework / low rank / speculative / quantization / attention / scaling / post-training / distillation / RL / reasoning / benchmark / LM / agent / tools / world model / multimodal / retrieval / diffusion / speech` 发现 (125 / 6 / 70) 个路由命中，再按具体机制回题摘；纠错、撤回、版本说明另外定点。不将公告条数、主题命中数或这批样本签为证据完成量。

## 首批独立校准

全体 8 项均是当日 New，以官方页完整题摘作初筛，证据深度还未签。可针对以下重点判保留或改判。

| ID / 精确入口 | 原约束 → 实际增量 → 应核的采用边界 |
| --- | --- |
| [12619](https://arxiv.org/abs/2507.12619v1) | 长作业热路径不含启动；BootSeer 分镜像、依赖、checkpoint 恢复；核 GPU 等待占用的分母、阶段竞争与原恢复契约。 |
| [12566](https://arxiv.org/abs/2507.12566v1) | 单体模型视觉学习易干扰语言；视觉专家/分段训练另分参数，推理再加融合；分别核训练数据与内核成本，核旧 Mono-InternVL 与 1.5 是否同事件。 |
| [12720](https://arxiv.org/abs/2507.12720v1) | 固定 subword 或全局压缩比妨碍迁移；可学 byte 边界目标改动；核 byte、token、任务得分和适配成本分母。 |
| [12856](https://arxiv.org/abs/2507.12856v1) | 主流筛选 SFT 不等在线 RL；原文用下界解释、加权目标收紧；只取通用/数学，核支持域、筛选和采样费用以及反例。 |
| [12933](https://arxiv.org/abs/2507.12933v1) | 单步误差不足以决定最终生成；按步与通道拆开校准；核先后扩散步的受影响层、位宽、质量和运行成本。 |
| [13348](https://arxiv.org/abs/2507.13348v1) | 全样本固定分辨率；低分辨率先读且以模型请求为条件重读；核错误触发、OCR 与一般 VQA 两个人口和重复编码。 |
| [12508](https://arxiv.org/abs/2507.12508v1) | 单图空间证据不足；生成假设视图供 VLM 比较；分别核真实观测、模型猜测、预算和对真实环境外推。 |
| [12691](https://arxiv.org/abs/2507.12691v1) | 原始探针指标与额外可见信息纠缠；相对外部观测基线测内部监测增量；只许聚合测量、标签人口与弱增量，避开任何规避或诱导细节。 |

| 代表性排除身份 | 作者初判与独立抽检 |
| --- | --- |
| [13334](https://arxiv.org/abs/2507.13334v1)，综述层 | 完整题摘显示为脉络/分类汇总。有待验证的长输出不对称命题，但未给能改变现有验收的新增因果/反证，不以页数或引文数准入。 |
| [12840](https://arxiv.org/abs/2507.12840v1)，领域使用层 | 完整题摘为针对社媒公共议题的 RAG 部署及相关性/忠实度指标，未新增检索或状态契约。限非操作范围，不追领域内容。 |
| [12472](https://arxiv.org/abs/2507.12472v1)，跨家族扩展/重复层 | 公告明确标为 2406.11213 的扩展综述；研究问题扩展不等新增可采用的系统验证。留旧家族身份，不因 New 重计首发。只有原件明确有新机制或反证才局部重开。 |

## 独立首批回执

主会话非作者复算本日存档，SHA-256、Friday, 18 July 2025、391/56/267 及三栏边界都一致；实际读上表 8 个精确 v1 题摘和 3 个代表排除。首批八项按窄范围通过，不代表作者正文或正式日报通过：

- `12619` 是训练启动期分责；要保已预留但空等的 GPU 分母，启动缩短不等 steady-state step 加速。`12566` 只准入 1.5 相对 [2024 已公开 Mono-InternVL](https://github.com/OpenGVLab/Mono-InternVL) 的新增 attention experts / EViP++ / fused 执行差额，不重计原 visual experts 或旧训练路线；作者 News 的“2025.7”不是精确首公开。`12720` 比较不同分布下可学 byte 边界与固定压缩率，并列 raw bytes、token/segment 与任务结果，不把压缩当零成本。
- `12856` 是受限定的行为克隆目标近似反例，核目标/行为支持、有限样本、非在线的适用处，不采用标题式 SFT=RL。`12933` 只采时间步与通道误差/校准对照，保尺度变化的端到端费用；`13348` 的模型自请高分辨率同时改变文本与视觉形状，分别核 OCR、普通 VQA 与多一次编码的实际成本。
- `12508` 是生成视图供比较，不是观察到了真实遮挡后的事实；只用几何诊断与视图预算，不论证真实行动安全。`12691` 允许做弱防御测量：相同评价人口和标签下有/无内部观测的净效果，排除防护规避、对抗构造或复现；若现有证据只能支持有限弱差异，不作 100% 可观测的替代方案。
- `13334` 的输入/长输出不对称是综述归纳，不是一组独立新反证；`12840` 是现有 RAG 在领域语料的部署与相关性评价；`12472` 是扩展综述，新增分类不等本窗机制。三项排除保留，不误称无学术贡献。

## 首批作者证据

- 恢复后首批作者证据 A（报告 §3–4 已写）：[BootSeer v1](./12619v1.html) §3.1–3.4/§4.2–4.4/§5.1–5.3 只核 GPU 空等和 Fig. 12 启动工况；[Mono-InternVL-1.5 v1](https://arxiv.org/html/2507.12566v1) §III–IV/Table I/XIII 只核视觉 Q/K/V、EViP++ 与同模型有无 fusion 的 TTFT，保 4,096 输入反侧；[FlexiTokens v1 PDF](./12720v1.pdf) §2–4/Fig. 2–3/Table 3 分段率、bit/byte、语言及任务对照分开。三项作者标准完成，未代签独核；不重开先前 8+3 校准。
- 首批作者证据 B（报告 §3–4 已写）：[iw-SFT v1](https://arxiv.org/html/2507.12856v1) §3/Eqs. 3–10 与 §4.1/Table 1 定点纠错；[DMQ v1](https://arxiv.org/html/2507.12933v1) §4/Fig. 4、§5.2/Table 5–7、附录 Fig. 8 只判校准与局部 GEMM；[VisionThink v1](https://arxiv.org/html/2507.13348v1) §3、§4.3–4.4/Table 2/Fig. 5 只判自请再读与两类分母；[MindJourney v1](https://arxiv.org/html/2507.12508v1) §3.2、§4.2–4.3/Table 1/Fig. 4 看生成视角与深搜反侧；[探针 v1 §6](https://arxiv.org/html/2507.12691v1#S6) Table 3/Fig. 1 只核聚合防御测量与低误报限制，不归档操作材料。累计 6 标准、2 定点深入，全部仍为作者证据。

## 第二批作者证据与独核索引

本批 8 个家族均已在 §3–4 落盘。[后批独立证据回执](./INDEPENDENT_20261123.md)已到，AutoSteer 的纯图像反侧已按 Table 1 回填，修后措辞待非作者回看。原证索引复用，不把后批计入先前 8+3 准入校准。

| 身份及原证 | 最小独核与边界 |
| --- | --- |
| ChatGPT agent 首发：[作者直播原件](./openai-agent-official-live.html)、[17:18 UTC 发布原页](./openai-agent-launch-20250717t171806.html)、[18:20 UTC 卡入口](./openai-agent-card-20250717t182019.html) | 直播 16:53:51Z 与两份原件同落 7/18 BJT。旧 Operator 已有接管，新增差额是同一代理同时跨浏览、连接器和受限联网终端的防御分责。只核 [官方卡](https://deploymentsafety.openai.com/chatgpt-agent) Product-Specific Risk Mitigations 和发布文，不取测试构造、不证明隔离。 |
| K2 重要配置修订：[模板 diff](./k2-6a1f5e6-commit.html)、[仅说明变更](./k2-4f23950-commit.html)、[作者时间记录](./k2-model-history.json) | 06:28:42Z 的同一模板两版实际比较：上游调用 ID、已编码字符串原样承接、默认文案；07:24:53Z 的 README `2027` 为与作者时钟冲突的文字，不作日期。只核兼容性及同 ID 的关联；不重跑或改 7/11、7/15，不授转义／运行保证。 |
| 12507 New #21，[精确 v1](https://arxiv.org/html/2507.12507v1)，早发 ProRL 家族补充消融 | 论文链接 1.5B checkpoint 与[五月精确旧 v1](https://arxiv.org/html/2505.24864v1)同核。旧 §2 已有高温、DAPO、KL、重置；本查只收新 §5.1/Fig. 4 的 Run 1 和 Run 7 温度对照，不把其他匹配的配方重计，也不以全部 checkpoint 不同阶段证明同预算。 |
| 12759 New #119，[ThinkLogit v1](https://arxiv.org/html/2507.12759v1) | §3、§4.2–4.3/Table 1–3、Appendix A.1，核三路共同词表/前缀、无 warm-up 重复、改变输出长度与单位的反侧；预算强制不是严格等算，对 DPO 单独计训练。 |
| 12885 New #189，[VAR-MATH v1](https://arxiv.org/html/2507.12885v1) | §3/Fig. 2、§4.3.1/Table 5–6，核同模板全对与逐实例平均、最多五变体、原题与变体各自的分母。旧 7/15 复测为不同家族，不用分差签污染归因。 |
| 13338 New #382，[Lipschitz v1 PDF](https://arxiv.org/pdf/2507.13338v1) | §4.1–4.4/Table 1，核学习期每步的权重约束、激活与整网范数、145M 的同 0.7B token 质量反侧和 2.8B 下的松界。不采等成本、普适安全或其他理论应用。 |
| 13255 New #346，[AutoSteer v1](https://arxiv.org/html/2507.13255v1) | §3 的防御分责、§4.2/Table 1/Fig. 3–4 的聚合对照；核固定干预反侧、两模型纯图像检测与普通能力各自人口。不归档危害输入、构造或复现实验。 |
| 13302 New #364，[GEA v1 PDF](./13302v1.pdf) | §2.1–2.3、§4–5/Fig. 2，核相对能耗标签不是测量，改票分母仅限初选被标为高能耗者，平局计入小模型的规则、课程样本 295/694 的限制。不采真实能耗或一般偏好因果。 |

## Books 对照建议

此表保留按 ROADMAP 与实际正文比对所得的写前建议，不是当前候选处置。两批正文独核均已落盘；实际批准仅限 BootSeer、FlexiTokens、iw-SFT。其它判定见[报告 §3](../../19/README.md#3-候选与判断)，五项已有覆盖、八项仅报告。现有命题链接不表示曾经引用同篇原证。

| 候选／建议 | 唯一 owner 与现有命题 | 可核最小差额或停止理由 |
| --- | --- | --- |
| BootSeer / 最小差额 | `PLATFORM-TRAINING-OPERATOR` [Ch60 数据准备与训练准入](../../../../../books/part-06-ai-infrastructure/60-training-operator.md#L69) 已把物化、输入可用与 gang admission 分开。 | 只加启动阶段的两个计量边界：排队不耗已分配 GPU；分配后最慢 rank 未就绪所造成的 GPU 空等单列。镜像／依赖／恢复可作为分类，启动实验不进入 Ch36 step 性能或 Ch35 恢复正确性。 |
| Mono-InternVL-1.5 / 最小差额 | `MULTIMODAL-REPRESENTATION` [Ch23 模态与主干的路由分工](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1437) 已区分模态路由、监督目标与 Ch21 通用 FFN/dispatch。 | 只核视觉／文本独立 Q/K/V 投影、仍共用 attention 的设计选择，区别于旧视觉 FFN 专家。数据重组及 Table XIII 对照只是归因边界，不搬 69.3% 或另写融合 kernel。 |
| FlexiTokens / 最小差额 | `MODEL-TOKENIZER` [Ch11 可学习 byte 边界](../../../../../books/part-02-model/11-tokenizer.md#L513) 与[软压缩目标](../../../../../books/part-02-model/11-tokenizer.md#L520) 已有动态边界与训练期目标。 | 只区别固定比率／按时程改比率，与共享预测器按语言用单侧分段约束；保留并行语料定义与 BPB／段数／任务分账。不写运行期按语言切换、API 计费或提速。 |
| iw-SFT / 最小差额 | `TRAIN-SFT` [Ch29 条件成功率重加权](../../../../../books/part-04-training-system/29-sft.md#L375) 已分开提议器、验证成功和后续监督。 | 只补离线采样支持、成功集条件化与可局部收紧的目标下界；近似行为分布及裁剪下，不签无偏、数值等价或在线替代。不编成另一套 RL 训练配方。 |
| DMQ / 最小差额 | `INFER-TENSORRT-LLM` [Ch49 扩散校准的时间尺度](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2450) 已按步保存权重／参考人口并区分实际低比特 kernel。 | 只核当步误差小不意味着对最终结果影响小，按传播验证时间权重比单调早步加权更有依据。skip 异常层的对照仅限定适用位置，不迁局部 GEMM 倍率。 |
| VisionThink / 最小差额 | `MULTIMODAL-REPRESENTATION` [Ch23 低分辨率后请求补图](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L438) 已有服务端不确定性触发的局部高分辨率回读及两次编码账。 | 仅补「模型自己提出是否重读原始高分辨率」作为学习的路由分支，与外置阈值和 RoI 区别；OCR、普通 VQA、请求率及两轮成本分开。不重复写粗细读流程。 |
| MindJourney / 最小差额 | `MULTIMODAL-WORLD-MODELS` [Ch25 候选预测与排序](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1211) 已有模型 rollout 只供排序，不授真实动作；[生成视图非观测](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L455)已覆盖来源边界。 | 只核静态问答里「保留用于继续搜索」和「交给终答作候选证据」是两个分数，深搜让真实图切片反退。未等预算，不加真实导航或遮挡恢复主张。 |
| Deception probes / 最小差额 | `PLATFORM-MONITORING` [Ch67 输出观测与内部代理](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#L284) 已写传感器、校准与告警不等事实。 | 只补同一标签人口、同一判断器的外部可见基线，与加入内部读数后的净变化及反向切片；不记录诱发或规避，不用 AUROC 取代低误报工作点。 |
| ChatGPT agent / 已有覆盖 | `PLATFORM-SECURITY` [Ch72 委托与读取、传递、使用分离](../../../../../books/part-06-ai-infrastructure/72-security.md#L3923) 和[用密不交凭据、网络出口不授业务动作](../../../../../books/part-06-ai-infrastructure/72-security.md#L3935) 已承载。 | 保留 7/18 组合发布作为历史事实，不另写产品防护清单，不从公开声明签独立隔离。 |
| K2 工具模板 / 最小差额 | `AGENT-TOOL-CALLING` [Ch78 Tool Contract](../../../../../books/part-07-agent/78-tool-calling.md#L129) 已区分 schema 提供者、序列化输入与结果消费者，并要求同版本适配。 | 只核跨轮结果必须回链上游调用 ID、明确参数是已序列化字符串还是结构化值。只把静态差异作兼容例，不签运行回归、逃逸或安全转义。 |
| ProRL 补充实验 / 已有覆盖 | `TRAIN-GRPO` [Ch33 rollout 的两个时间尺度](../../../../../books/part-04-training-system/33-grpo.md#L191) 已区分生成位置、训练阶段和采样分布。 | 两个 checkpoint 为采样多样性的补充对照，不是新控制量；本轮留报告，不增加默认温度、因果或全天续训配方。 |
| ThinkLogit / 已有覆盖 | `MODEL-SAMPLING` [Ch20 双小模型 logit 差值](../../../../../books/part-02-model/20-sampling.md#L408) 已有共享前缀、词表与冻结大模型的消费机制及额外执行成本。 | 保留数学任务的 warm-up／加长对照在日报；不重复同一算子，不把编辑目标差异当新的机制 owner。 |
| VAR-MATH / 最小差额 | `PLATFORM-EVALUATION-SYSTEM` [Ch66 保义变体与调用噪声](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1991) 已把同题重复、成对变体及独立题抽样分开。 | 只补模板级全对和逐实例均值的双分母，参数可行域与同模板簇身份必须保存；分差不是污染诊断，不写为全新的评测章节。 |
| Lipschitz 约束 / 最小差额 | `TRAIN-PRETRAINING` [Ch28 显式约束与训练稳定](../../../../../books/part-04-training-system/28-pretraining.md#L2190) 已有以可测约束换可达空间与优化成本。 | 只补逐步强制的范数约束、整网事前上界与观察到的激活三者分开；145M 小界的质量反侧说明匹配预算与上界不可省略。不把松界或不发散当鲁棒性证明。 |
| AutoSteer / 最小差额 | `MODEL-SAMPLING` [Ch20 固定干预与 sensor-gated 解码](../../../../../books/part-02-model/20-sampling.md#L824) 已有触发时才干预、误拒与漏防。 | 只补按模态分验触发信号及「原模型／条件干预／固定干预」的受控反侧。纯图像读数 52.0→43.7，而固定为 29.3；不把正常效用持平当误拒、通用安全或探针不存在。不另写安全架构，只保防御比较。 |
| GEA / 最小差额 | `PLATFORM-EVALUATION-SYSTEM` [Ch66 偏好的原始选择、切片与聚合](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3492) 已要求保存协议与人口。 | 只补盲选后只向一侧追问时，条件改票率不等无条件胜率；平局重分配和标签来源必须显式报告。不写推理功耗排名、路由收益或实测节电。 |

## 实际 Books 写入

三处是本日获批后的实写版本，正文与直接相邻段落及来源注均完成作者回读。下列为文件快照，不是 Git 提交。

| 写入与来源注 | SHA-256 / 独立写后 |
| --- | --- |
| BootSeer v1，[Ch60 正文](../../../../../books/part-06-ai-infrastructure/60-training-operator.md#L84)、[来源注](../../../../../books/part-06-ai-infrastructure/60-training-operator.md#L234) | `30817e644aa754d053ba07a4be987cd4695356a3ccf3d612be50da9f5f7161c7`；主会话实际读回通过。 |
| FlexiTokens v1，[Ch11 正文](../../../../../books/part-02-model/11-tokenizer.md#L520)、[来源注](../../../../../books/part-02-model/11-tokenizer.md#L593) | `f6fc4c8f4fd5a6c98791e7f4a335ee49980adb702067999c8ca483c80461b888`；按首次回读仅补式 (2)–(3) 的单侧方向，修正版待主会话独立回读。 |
| iw-SFT v1，[Ch29 正文](../../../../../books/part-04-training-system/29-sft.md#L217)、[来源注](../../../../../books/part-04-training-system/29-sft.md#L2209) | `2003b1ba7ca379e60d614ccac5d44d750a79bc9690cd1b8075ecc3743883c403`；主会话实际读回通过。 |

## 来源关闭与保留

- 14 日频：按报告 §2 可签的具体入口 **9 已检查、5 受阻**，后者分为四处日级原件缺口（Google Research 学术历史、Seed 论文目录、Z.ai Research、MiniMax 技术史）与一处明确暂停（混元，零请求、无替代，明确解禁前不重开）。Meta 的 p5 只签 Blog 索引日期段、FAIR 只签实际可见首页；DeepSeek 签 API 序列及 7/19 历史首页，不签全研究。没有对隔离来源作零命中结论。
- 14 个入表 arXiv ID 实查现行官方 abs；均取到，未显示撤回或勘误标签。12856、12508、12619 各有 v2，12720 有 v4，12691、12885、13255 有 v3；当前采用仍是当日公告所列 v1，不以新版本替旧证。榜单 Replacement 的具名说明定点检查：2507.12255 是作者元数据纠正；2507.08773 的修订是多元时序度量与图示，不负载本日报的任何结论；领域外修订不采。无明确依赖的晚版本不打开全篇；不启用 Catchup。
- 原 3 个普通排除沿用独立回执。新增定点：12879 为一般微服务资源分配，未隔离模型调度约束；12815 的离线奖励推断确有机制，但现有证据限控制基准，没有当前模型后训练同契约的具体差额。会议和框架无额外具名兼容事件触发，不扫周频。
- 全日当前 16 家族：首批 8 个 New 作者 6 标准、2 深入；后批 5 个 New、1 个早发家族的补充实验、1 个厂商发布、1 个 K2 修订，后批 3 标准、5 定点深入。两批复用正文独核；AutoSteer 修后句待回看。Books 三项实写，其中 Ch60／Ch29 写后通过，Ch11 修正版待回读；其余五项已有覆盖、八项仅报告。日级留主会话，不处理其它日期。

## 暂存停点

历史停点：曾应用户要求转回 07-16；当时 07-19 停在校准请求已发、首批 8 个精确 v1 abs 已取得。此段只保留恢复轨迹，当前以独立首批回执、作者两批证据和来源保留为准。

- OpenAI [官方直播原件](./openai-agent-official-live.html)的 `startTimestamp=2025-07-17T16:53:51Z` 落在 7/18 BJT；[发布页原件](./openai-agent-launch-20250717t171806.html)和 [system card 入口归档](./openai-agent-card-20250717t182019.html)均已取回。待判是否作为同一发布族进入本日，未入表，不动旧日；system card 后续只读防护与非操作测量。
- K2 当日 [6a1f5e6](./k2-6a1f5e6-commit.html) 与 [4f23950](./k2-4f23950-commit.html) 官方提交已取回，实际模板差额未结。Google Research 出版归档、DeepSeek 7/19 首页、Meta 7/21 FAIR 和 p5、MiMo 6/4→9/19 日期已取到切片；尚未据此复核 §2。其他来源与重要修订保持原进度；没有访问混元，没有绕过拒绝。
