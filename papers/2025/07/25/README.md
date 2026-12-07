# Daily Research — 2025-07-25

**规范：** V3
**窗口：** 2025-07-24 ～ 2025-07-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:46:51+08:00

## 1. 结论

共 18 个家族完成作者证据审阅：14 个新论文事件、2 个重要修订、1 个版本接口发布、1 个机构评价报告。日级点名重开的 #193、#244、#325 已各按固定 v1 补入，[逐项原件与反侧](../_sources/daily-20250725/REOPEN_193_244_325_20261123.md)可复用。Books 为 4 项整合、6 项已有覆盖、8 项仅报告；前两处及后两处分别有[首批 POST](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_20261123.md)和[后批 POST](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_LATE_20261123.md)。739 条公告不是项目候选数或逐条审阅数量，整日报独立验收通过。

## 2. 来源覆盖

范围和强信号续查见[首批准入](../_sources/daily-20250725/CALIBRATION.md)和[后批来源记录](../_sources/daily-20250725/SOURCE_PASS_20261123.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 当窗早段原回放与定界 CDX；07-24 具名连接器更新是产品说明 | 受阻 | 尾段缺当窗 Research 历史目录或具名技术原件；早段不能代签 |
| SRC-ANTHROPIC | Research 当窗前档与后侧回放、[07-24 官方对齐审计原件](https://alignment.anthropic.com/2025/automated-auditing/) | 已检查 | 只确认所查 Research 首页与具名 Alignment Science 原件，不外推所有渠道 |
| SRC-GOOGLE-AI | Research Blog [2025-07 全月页](https://research.google/blog/2025/07/)的目标日博文同旧论文；Research 与 DeepMind Publications 近邻回放及具名线索定点复核 | 受阻 | Blog 切片已查；两路 Publications 缺可定日的正式记录，后档不能当日榜 |
| SRC-META-AI | FAIR Research 近日回放仍为主题入口；Publications 最近有效回放 07-15；工程 AI Research p2 的 08-04 与 07-16 条目夹窗 | 受阻 | 工程切片不替 FAIR 正式论文流，需带日期的同窗论文条目或报告 |
| SRC-QWEN | Blog p1/p2、Qwen-MT 作者原帖、Coder 07-22 同核与 07-24 公司摘要 | 已检查 | 限这个博客切片和具名模型发布，不推断同日全部制品 |
| SRC-DEEPSEEK | Research 10-21→05-14，API News 08-21→05-28；官网后档仍为 R1-0528；R1/V3 默认分支窗内提交查询 403 | 受阻 | 公开研究与 API 切片支持所查入口，代码流需同窗正常记录 |
| SRC-MOONSHOT | Platform Blog 08-01 与 07-17 夹窗；Kimi-K2 Releases 当前无 release，默认分支窗内查询 403 | 受阻 | 当前 release 页不证历史没有提交；需当窗正常提交记录或具名版本原件 |
| SRC-TENCENT-HUNYUAN | 用户指定所有渠道停查 | 受阻 | 仅以用户明确解除停查为重开条件 |
| SRC-ZAI | Research 与官方发布入口实查；英文 Research 无可用同期回放，[GLM-4.5 正式发布](https://z.ai/blog/glm-4.5)是 07-28 | 受阻 | 需目标窗目录、具名原件或带日期的同期快照；窗外发布不是反证 |
| SRC-BYTEDANCE-SEED | 2025 英文论文与博客首面各 18 条，分别夹 07-31 与 07-21/23；[LiveInterpret 2.0 官方论文入口](https://seed.bytedance.com/en/public_papers/seed-liveinterpret-2-0-end-to-end-simultaneous-speech-to-speech-translation-with-your-voice)、作者发布与 New #329 同核 | 已检查 | 限已定界官方论文及博客流；#329 归并为一项并已完成作者证据 |
| SRC-BAIDU-ERNIE | 官方 Research 列表 08-14 与 06-30 夹窗；ERNIE 默认分支窗内查询 403 | 受阻 | Research 切片已查；缺当窗代码记录或可定日期的具名 patch |
| SRC-XIAOMI-MIMO | 官网 Papers 09-19 与 06-04 夹窗；MiMo 默认分支窗内查询 403 | 受阻 | Papers 切片已查；缺当窗代码记录或可定日期的具名 patch |
| SRC-MINIMAX | 中英 Blog、Agent Tech 和当前 News 实取；M1 默认分支窗内查询 403；07-23 具名上线说明为窗外 | 受阻 | 2026 回放不能恢复本日；缺同期 Agent Tech 历史切片与当窗代码原件 |
| SRC-ARXIV | [当期原公告](https://web.archive.org/web/20250724111437id_/https://arxiv.org/list/cs/new)，739 个唯一 ID，416 New / 55 Cross / 268 Replacement；按项目主题分层，补核具名版本、#217 和日级重开的三项 | 已检查 | 仅限[实际题摘及定点证据范围](../_sources/daily-20250725/SOURCE_PASS_20261123.md#日级送审核对范围)，不声称全栏筛完；#77、#413 日期另保 |
| SRC-OPENREVIEW | #77 旧稿身份触发定点，ACL 页与 OpenReview 文件都定位 | 受阻 | 缺旧稿实际公开日期；不以 PDF 页眉或会期代替 |

## 3. 候选与判断

原两批和 #217 已独立准入；#193/#244 经主会话定点放行，#325 按其要求先证论文日期及同核边界，再完成评分。四处 Books 实际写后均通过；三处新增证据及来源边界已独立核验。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SiLQ](https://arxiv.org/abs/2507.16933v1) | 2025-07-24 | 让训练同时适配目标权重、激活及 KV 数值边界，不要求新增推理算子；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel) 已区分部署图与产物准备 |
| [BrownoutServe](https://arxiv.org/abs/2507.17133v1) | 2025-07-24 | 过载时在逐 token 的原专家与蒸馏组专家之间选择，质量随降级程度变；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 双池之后](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)，[独立 POST 通过](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_20261123.md) |
| [Confidence Calibration in VLA Models](https://arxiv.org/abs/2507.17383v1) | 2025-07-24 | 用 episode 成功标签检查不同动作维与轨迹阶段的置信，而不是把动作 token 概率当成功率；2+1+2=5 | 标准完成 | 仅报告：模拟器离线分段不授在线接管，未改变 Ch26 的闭环验证要求 |
| [CompactFusion](https://arxiv.org/abs/2507.17511v1) | 2025-07-24 | 将扩散跨卡传输从完整激活改成相邻步差分，并分出量化误差的本地反馈；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 STADI 之后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差)，[独立 POST 通过](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_20261123.md) |
| [Thinking Isn't an Illusion](https://arxiv.org/abs/2507.17699v1) | 2025-07-24 | 同谜题下测不同工具/输出接口，指出失败边界取决于是否让外部计算接管输出；2+1+2=5 | 标准完成 | 仅报告：有限协议反侧，不采普遍推理排序或对旧实验的无条件否定 |
| [Towards Greater Leverage](https://arxiv.org/abs/2507.17702v1) | 2025-07-24 | 按等训练损失定义稠密等效 FLOPs，在固定激活预算下检查粒度回退；2+2+2=6 | 标准完成 | 仅报告：Ch21 已区别整网 compute 与 executor 实际费用，保留特定拟合、粒度反例和量尺，不移植最优点 |
| [Qwen-MT](https://qwenlm.github.io/blog/qwen-mt/#how-to-use) | 2025-07-24 | 固定模型 API 用独立字段表达源/目标语言、术语对和领域条件；2+1+2=5 | 标准完成 | 仅报告：定版接口事实，不替 Ch62 的通用网关语义立新约定 |
| [Building and evaluating alignment auditing agents](https://alignment.anthropic.com/2025/automated-auditing/) | 2025-07-24 | 已知参考的检出/区分分母与无真值的探索线索分开；2+1+2=5 | 标准完成 | 仅报告：Ch66 的防御审计判分与人审不变；不把受控测试改写成部署安全保证 |
| [Seed LiveInterpret 2.0](https://arxiv.org/html/2507.17527v1) | 2025-07-24 | 持续读源语音时增量交付已确定译文，把首个稳定译文和后续滞后分开测；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已写首份确定译文与后续滞后的分责，[独立 POST 通过](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_LATE_20261123.md) |
| [Demystifying NCCL v2](https://arxiv.org/html/2507.04786v2#S5.SS4) | 2025-07-24 | 重要修订：增加 channel 到 CUDA block 的直接映射说明；官方同版本反证限制 warp 和传输表述；不重复评分 | 深入完成 | 仅报告：Ch36 保层次分责，具体 block 映射为版本化实现，不引入笼统初始化/传输合同 |
| [Train-test overlap 披露 v2](https://arxiv.org/html/2410.08385v2#S7) | 2025-07-24 | 重要修订：让持有私有训练数据的一方测逐例重叠，外部只按已同意的共同口径做聚合；不重复评分 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) 已写私有扫描与外部重聚合分责，[独立 POST 通过](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_LATE_20261123.md) |
| [R-Stitch](https://arxiv.org/html/2507.17307v1#S3.SS2) | 2025-07-24 | 按逐 token 置信改变实际生成者，并给重新接管的模型补齐其私有前缀状态；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 已区分 token 交接、模型私有 KV 和非精确接受 |
| [PTQ 组件受控对照](https://arxiv.org/html/2507.17417v1#S3.SS4) | 2025-07-24 | 拆分量化前变换与误差补偿，显示同一变换在 INT4/MXFP4 配置下的边际差异；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已分别约束数值网格、变换、补偿和执行 |
| [WSM](https://arxiv.org/html/2507.17634v1#S3) | 2025-07-24 | 同训练轨迹的加权快照相当于重加权既有更新，允许从持续预训路径另导出权重；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) 已分 schedule 与返回 estimator，不把平均产物当续训状态 |
| [VLA-Touch](https://arxiv.org/html/2507.17294v1#S4.T2) | 2025-07-24 | 让触觉描述参与下一指令规划，让当前触觉另修正动作块；实机对照分别去掉两条支路；2+2+2=6 | 标准完成 | 仅报告：Ch26 已区分规划与快速触觉修正；实测是特定任务反侧，不新增通用控制合同 |
| [DistrAttention](https://arxiv.org/html/2507.17245v1#S3) | 2025-07-24 | 在 head 特征列做 LSH 分组和 Q/K 归并，不删 token 边，但改变匹配分数；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#稀疏匹配特征需要能消费该布局的-kernel) 已分特征轴近似与位置轴稀疏、布局费用与 exact 回退 |
| [PMRL](https://arxiv.org/html/2507.17343v1#S4) | 2025-07-24 | 用同例模态向量的主奇异方向替固定锚，并以单独目标分开实例；2+2+2=6 | 标准完成 | 仅报告：Ch23 区分表示几何和实际检索，谱代理不替成对验收 |
| [InstructVLA](https://arxiv.org/html/2507.17520v1#S3) | 2025-07-24 | 以动作 queries 条件化 flow 动作专家，后段只适配视觉语言侧仍能服务复杂指令；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从只学-action-到同时保存语义并对齐语言与动作) 已分动作消费、语义适配与闭环验收 |

## 4. 证据与知识整合

### [SiLQ](https://arxiv.org/abs/2507.16933v1)

New #48，[v1 §§3.1–3.2、4.1–4.4、Table 2、Limitations](https://arxiv.org/html/2507.16933v1#S3)。按目标推理配置在训练前向插入量化、用 STE 传梯度，先校准 scale 再用 LSQ 调整并蒸馏；主实验为 A8、C4/C8、W4，输出层和 embedding 并非同一位宽。Llama-2-7B base 对照同为 96k 样本时，SiLQ/LLM-QAT 的 CSR 为 63.13/61.42，OLLMv2 只 7.64/7.56，且仍低于未量化的 8.39；不把不配平的历史训练时长当加速。小于 0.1% 是追加**训练 token**相对基训的口径；8B 全参 QAT 用 8 张 80GB GPU，高精度结果的训练可达两周。NorthPole 目标配置与作者评价不是第三方 kernel 或端到端测量。Ch49 已分离 PTQ/QAT、导出和实际 kernel。

### [BrownoutServe](https://arxiv.org/abs/2507.17133v1)

New #131，[v1 §IV-B–E、§V、Figs. 8/10–12](https://arxiv.org/html/2507.17133v1#S4)。原专家保留：partial 模式把原会略过专家分支的 token 委派给预先蒸馏的组专家，组内只用到一个原专家时保留原专家；不等同于 full 模式跳过部分执行。组大小变更需换入组专家，阈值调整更快。4×A100 PCIe 40GB 上的 Qwen1.5-MoE-A2.7B-Chat，分开 10 分钟 Poisson 生成吞吐和 250 秒两倍突发的阶段 SLO：ShareGPT 的 prefill/decode 违约率从 73.68%/98.85% 变为 7.14%/8.57%，差为 66.54/90.28 **百分点**。CEVAL、OBQA 在积极降级下比另外两套题更敏感；独立任务集的质量读数不是同一线上请求的质量保证。已在 [Ch56 双池之后](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)整合必要差额：区别迁移尚未执行的请求与改专家计算，保留原专家退路、阈值/权重两种时钟和分开验收；显式质量许可是部署条件，不是论文实现的授权。[独立 POST 已核实际段落及两侧](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_20261123.md)，不写均等输出、通用阈值配方或阶段指标合成 SLO。

### [Confidence Calibration in VLA Models](https://arxiv.org/abs/2507.17383v1)

New #264，[v1 §§3.3–3.6、4.2–4.5、§6](https://arxiv.org/html/2507.17383v1#S3)。原置信为所选动作 token 概率的均值，目标标签为 episode 成败，不是各动作维的安全真值。全步按事后 episode 长度归一，所测约中段更准、随后平台或反退，不能直接在控制器上用“完成 50%”触发操作。Spatial/Goal 的分维 Platt 对照在每实验 1,000 次模拟、随机 20%/80% 校准/测试上比较；改写集需多次模型求值，时间窗口可改善 Brier 而 ECE 不一定改善，指标不可互签。只在 LIBERO 的 OpenVLA 系列范围内解释；Ch26 的执行/安全门不由这个分数代签，也未做实机接管收益。

### [CompactFusion](https://arxiv.org/abs/2507.17511v1)

New #317，[v1 §§3.1–3.2、4.2–4.3、Table 2、Appendices A/G](https://arxiv.org/html/2507.17511v1#S3)。先至少一步用未压缩激活对齐基态，再传相对上一步重建的压缩差分；正文与附录的误差反馈表述不再叠加一次，也不回改已消费激活。FLUX.1-dev、4×L20 的同并行路线中，Compact-2bit 的 Ring Attention 10.89→7.71 秒、Patch Parallel 10.90→8.08 秒；单步热身的一位反馈改善不授权任意编码预算。视频 Table 2 的三卡低秩方案 60.98 秒且 LPIPS 0.320，DistriFusion 60.75 秒且 0.220（低为好），高压缩并非更快更好；高速互联压缩有不能全重叠的开销。已在 [Ch24 STADI 之后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差)整合必要差额：去噪网格和迭代交换载荷分开，保同代基态、形状不代身份及失配时回完整交换。[独立 POST 已核实际段落及两侧](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_20261123.md)；失配回退是工程约束，不称论文验过丢包或重启。

### [Thinking Isn't an Illusion](https://arxiv.org/abs/2507.17699v1)

New #392，[v1 §§3–4、Tables 1–3](https://arxiv.org/html/2507.17699v1#S4)。同四谜题下分直接回答、解释后执行、只产程序和外部暂存四种协议。正文实际报告 DeepSeek 与 Qwen 两对，每档 5 次，不能照读摘要的家族数或全难度叙事。Hanoi 的 N=13，程序路径四模型均 5/5，直接路径均 0/5；Checker Jumping 的四模型在 Table 2 所列工具臂仍每格 0/5；River Crossing 只产程序时 DeepSeek-R1 各档 4/5，其余同臂则 0/5。因此工具可迁移计算/输出职责，但不保证推理模型严格胜过普通模型。模型对的输出预算也不齐。Ch66 留外部执行与原始输出分母，且不移走此前不同协议的结果。

### [Towards Greater Leverage](https://arxiv.org/abs/2507.17702v1)

New #393，[v1 §§3–6、Fig. 10、Tables 3–4](https://arxiv.org/html/2507.17702v1#S3)。EL 是匹配最小训练损失时 dense/MoE 的理论 FLOPs 比；固定数据规模后的模型尺度近似另有条件，不能用参数比直接代。§4.1 分开总专家数带来的激活比差异，与激活比、每 token 计算固定时对专家粒度的扫描；受测损失呈 U 形，不移植数值最优点。Ling-mini-beta 与 Dense-6.1B 用同批 1T tokens，平均分 45.5/44.0，OpenBookQA 75.2/68.6，但 BBH 35.7/48.0，平均不等同任务质量；结构也不只差一种。原拟合以因素近独立和理论 FLOPs 为计量，不含通信、内存与 wall clock。Ch21 已分整网 compute 与 executor 实际 leverage；仅报告这组反侧。

### [Qwen-MT](https://qwenlm.github.io/blog/qwen-mt/#how-to-use)

作者原件 `2025-07-24T22:00:00+08:00`。对固定 `qwen-mt-turbo`，源文本与 `translation_options` 是不同字段；后者示例实际提供 `source_lang`、`target_lang`、`terms`（双语项）和供另一示例使用的 `domains`。接口分开不证明词表硬约束、两字段冲突优先级或持久记忆，也没验证其他 provider 等价重写。Ch62 已要求 gate 保留消费者需要的 provider 字段或明确拒绝，留定版事实，不采内部训练与成本广告。

### [Building and evaluating alignment auditing agents](https://alignment.anthropic.com/2025/automated-auditing/)

作者原件日期 07-24。只采用受控评价的测量边界：行为评价区分已知参考与基线的结果是 10 项各 5 次中的 44/50，不是开放模型风险检出率，也不同于另一个审计任务的解题率；未覆盖更隐蔽问题或新场景。真实模型探索仅产待复查线索，没有全覆盖分母，需独立人审与另外验证，评分不代人审。Ch66 的参考标签资格、有标签分母与独立验证要求不变。不记录案例、构造或执行流程。

### [Seed LiveInterpret 2.0](https://arxiv.org/html/2507.17527v1)

New #329 与作者论文页、发布帖同核。[v1 §2.2.1、§§3.1–3.3、Tables 1–2](https://arxiv.org/html/2507.17527v1#S3)把流式源语音切块，给每块对应增量译文；作者区分信息足够后才生成的路线与会回改的基线。段落 FLAL 是首个确定译文的滞后，不是首包；AL/LAAL 的参考长度与滞后口径需随协议保存。RealSI 段落中，zh→en 语音转语音的人工 SVIP 67.8 对 SeamlessStreaming 15.3，但 FLAL 为 2.71 对 2.38 秒，并非各项都快；句级同方向的 AL/LAAL 为 3.56/3.79 对 2.96/3.10，不把这些数与段落 FLAL 或人工质量混算。分块等待、编码与输出生成都要计入，被测数据含私有部分，不能推线上并发、端到端播放时延或任意语言。Ch24 的条件等待段已区分了读源流、输出滞后和不可回滚的播放；[已写入 Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 条件等待段之后、共享语音主干之前，仅补段级 FLAL 与句级 AL/LAAL 的计量分责；试验中的段级时延不推广线上。[独立实际 POST 已通过](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_LATE_20261123.md)。不读或记录声音复制。

### [Demystifying NCCL v2](https://arxiv.org/html/2507.04786v2#S5.SS4)

Replacement #643。对读[精确 v1](https://arxiv.org/html/2507.04786v1)与 v2：v1 已有 IB proxy、channel 和协议分析，v2 新增 §V-D 的 grid/block/channel 映射并扩写 §IV-B 的数据和通知说明。论文称基于 NCCL 2.19.1；同 tag [enqueue.cc](https://github.com/NVIDIA/nccl/blob/v2.19.1-1/src/enqueue.cc#L1034)的 grid 取运行 plan 中有工作的 channel 数，[device/common.h](https://github.com/NVIDIA/nccl/blob/v2.19.1-1/src/device/common.h#L122)按活跃 mask 的有序 set bit 将 block 映射到相应 channel，不能把 block 序号当物理 channel 号或绑定固定 SM。同文件由前三个 warp 分别加载 comm、channel 与 work，v2 写成两 warp 的初始化划分不可照录；[同 tag IB 实现](https://github.com/NVIDIA/nccl/blob/v2.19.1-1/src/transport/net_ib.cc#L1266)的完成前 flush 是有条件的接收侧路径，连接配置也不支持任意传输都固定为论文描述的 QP 形态。仅保版本化解释，不重评旧论文、不认库发版、通用传输顺序或模拟精度为生产倍率。Ch36「先分清五个通信层次」已有语义/算法/执行/传输分层与完成可见性，此处的具体 launch 事实只保在报告。

### [Train-test overlap 披露 v2](https://arxiv.org/html/2410.08385v2#S7)

Replacement #512；[v1 §4.3](https://arxiv.org/html/2410.08385v1#S4.SS3)已报告 30 模型中的 9 项有效披露，不把旧计数写成 v2 的发现。v2 §7、附 B–D 新增可执行的分工：第三方固定公开题集和逐例计算、聚合脚本；持有私有训练语料的第一方在权限内扫描并返回获准的逐例统计，第三方可对相同度量重新聚合，不因此可以复查原训练语料。实作有只分享逐例指标而不分享 ID 或 n-gram、以及只跑过旧二元协议且未重跑的情形；只有同输入/答案范围、tokenizer 和口径的结果能比较，二元命中不能还原 token 覆盖，更不证明语义重复或记忆致分。扫描大语料、确认版本/权限、审查输出和重测全有费用，无共同协议就单列。Ch66 已区分数据血缘、行为探针和运行时泄漏，私题/权重在受保护环境相遇的试点也已存在；[已写入 Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) 双盲试点后、行为探针前；只有获准逐例统计或足够细粒度输入才能重算相应聚合，仅有总量不能反推逐例，外部重算也不等于复验私有扫描。[独立实际 POST 已通过](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_LATE_20261123.md)。

### [R-Stitch](https://arxiv.org/html/2507.17307v1#S3.SS2)

New #223。v1 §3.2 用选中前分布的最大 token 概率判断控制权：小模型置信不足时丢的是未提交候选，由大模型重做当前步；大模型进入高置信段可把后续生成交还。两模型各持自己的 KV，首次全文 prefill、回切只补对端新提交的 token，是论文描述，不证明任意 tokenizer、位置/KV 布局可直接复用；后版 entropy 不倒填。§4/Table 1 单 A800、batch=1、greedy、数学任务最长 1024 token：阈值列 0.6 时，AIME 对大模型单用平均时间 133.37→22.85，但准确率 23.33%→16.67%；不同任务的序列长度、首次 prefill、补算与两池驻留均可能影响时间。对照 speculative 的一行不是等分布检验，不能以减少延迟批准精确验证或线上 SLO。Ch56 的同位置交接与各模型 KV 分责已覆盖这一选择。

### [PTQ 组件受控对照](https://arxiv.org/html/2507.17417v1#S3.SS4)

New #279。v1 §§2–3 与 Tables 8–9 区别 scaling/rotation 等前置变换和 GPTQ/低秩残差补偿；在 Table 9 固定 GPTQ，将 scaling 换成优化 rotation+scaling，WikiText-2 PPL 在 INT4(channel) 为 134.85→11.80，在 MXFP4 为 13.06→12.61。更直接的格式反侧是 Table 8 未额外变换/补偿的 INT4 g-32 与 MXFP4 为 14.19 与 15.19，不能拿 per-channel INT4 的 923.72 当与 MXFP4 同粒度的“格式胜负”。这些配置还同时有分组、对称和 clipping 差异；低秩分支为 FP16，校准、旋转优化和新增执行均付费。只采用“变换与补偿效果随格点和粒度改变”，不采 scaling 在所有 MXFP4 下更优、不采实际 kernel 或服务提速。Ch49 已明确数值网格、坐标变换、补偿、packing 及内核验收各自独立。

### [WSM](https://arxiv.org/html/2507.17634v1#S3)

New #363。v1 §§3.1–3.3 将同一既有轨迹上的参数快照展开为初始权重及历次更新；每份更新的有效系数是包含它的后续快照权重和。这是对同一已执行轨迹的代数重写，推导忽略优化器状态，不是调低 LR 重训还会得到相同梯度，不把合并权重当可原样恢复的 optimizer checkpoint。§4.1 在 Ling-mini 16.3B/1.4B active 的同 10.2T 起点和追加 400B 分支对照 WSD 与常 LR 后合并；快照更细的 Table 4 `(5B,16)` 还略低于 `(10B,8)`（63.63 对 63.78），§4.3.4/Fig. 5 两种 merge 与 decay 串接没有获得最终增益。追加继续训练、保存/移动快照、窗口/系数选择与回归全计费，未测通用 compute 或 wall-clock 折扣。Ch28 已有 schedule × returned estimator 与对既有 update 重加权的边界，并把恢复交给 Ch35。

### [VLA-Touch](https://arxiv.org/html/2507.17294v1#S4.T2)

New #217，[v1 §§3.1–3.2、4.1/4.4/Table 2、附录 C](https://arxiv.org/html/2507.17294v1#S3)。完成当前指令后，触觉描述交给高层选下一条指令；执行侧的独立控制器在观测与当前触觉条件下修正 VLA 给出的动作片段。RDT 先接受不含触觉的动作空间与任务适配，执行侧另需训练，不能说全系统无需微调。固定 Franka Panda、GelSight Mini、动作与任务配置，按移除规划触觉／移除控制触觉／保留双路，Cup 为 5/20、6/20、9/20，Wipe 为 5/20、5/20、12/20，Peel 为 6/20、4/20、7/20。这是该设备和任务下可比的两条独立移除臂，不是两路收益可相加的全因子试验，也不授统计普遍性、迟延边界或安全保证。Ch26 已区分慢策略生成动作块、快触觉反馈修正与独立安全验收；此项只保两种触觉消费在受测任务中的反侧，不改书。

### [DistrAttention](https://arxiv.org/html/2507.17245v1#S3)

New #193，v1 §3.1–3.3/Eq. 2 按 Q 行块在 head 的特征列上做 LSH 分组，取代表 Q 列配对应 K 行的和。不靠删 token 对节省乘法，组内列不同就只是原 `QK^T` 的近似；不据 §3.2 的 `v/V` 混用改写 Value。§4 的反侧：Table 8 不微调的 ViT-base/224 比 Flash2 从 46 秒到 41 秒，准确率从 81.1% 到 75.1%；Table 4 合成分数的平均误差随组大小增加，不等模型误差界。§4.8 的合成短档（`N=2048`）分组占 74.8%，论文 37% 仅是 attention 计时结论，不是等质量系统加速。[Ch14](../../../../books/part-02-model/14-self-attention.md#稀疏匹配特征需要能消费该布局的-kernel)已经分开特征轴、位置轴、布局费用与 exact 回退；此处保该具体算子和实测反侧，不写 Books。

### [PMRL](https://arxiv.org/html/2507.17343v1#S4)

New #244，v1 §4.1–4.4 让同实例的归一化模态向量共用一条由数据决定的主方向，用首奇异值相对其它奇异值的 softmax 作为训练代理，并另做跨实例对比与匹配。正向对齐需同实例内积非负：若去掉此条件，`u`、`-u` 仍使 Gram 为 rank 1，但不是相同方向。Table 1 的 MSR-VTT 文到视频 Recall@1 零样本为 54.5 对 VAST 50.5；Table 2 微调却为 61.2 对 64.4，Fig. 3 移除跨例正则或匹配有反退。SVD、匹配和训练仍有费。此处是有界谱目标，不保证最弱的模态对或下游；[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)现有几何与实际消费者分责不变，仅报告。

### [InstructVLA](https://arxiv.org/html/2507.17520v1#S3)

New #325，仅认本档论文事件。[日期与早核对照](../_sources/daily-20250725/REOPEN_193_244_325_20261123.md#日期与同核)区分 6 月数据标注提交、CronusVLA 的跨历史帧运动编码及 Magma 的标注驱动联合学习。v1 §§3.1–3.2 的差额是从 VLM 的学得 action queries 提供连续条件给 flow 动作专家，先训动作与语言运动描述，再冻结动作专家、用两类数据调视觉语言侧的 LoRA 混合；query 不是直接执行的动作。§5.3/Fig. 6(e) 的仅训 VLM 与联合微调两臂在受测任务上相近；附 A.2/Table 6 在 OpenVLA+VL 加入同 VLA-IT 后，指令聚合 28.3→30.5，情境推理 19.5→17.4，不能把整体提升归给更多标注、query 或 MoE 任一单项。阶段训练、数据和闭环回归均计费，不授物理安全。[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从只学-action-到同时保存语义并对齐语言与动作)已有不同阶段的梯度权限、动作消费与实际验收分责，不另写。

## 5. 缺口与下一步

**本窗无剩余可执行事项。** 两批书稿的独立写后与 [18 项整日报验收](../_sources/daily-20250725/INDEPENDENT_DAY_20261123.md)均通过。#217 与后批反侧不因属同一主题而重复写书；#121 在可核对照不足时不纳入。

**本窗终态保留项。** 不用于正面证据，不进入 Books，不支持无遗漏断言。以下是具体的定点重开条件。 [来源表与止点](../_sources/daily-20250725/SOURCE_PASS_20261123.md#机构来源收尾)分别限定待证入口；停查源仅在用户明确恢复后再查，代码 API 的明示限额不以其他身份重试。#77、#413 隔离首发先后，只等能证明旧稿或作者独立正文实际公开的记录。#577 AirCache v2 因影响主结果的方法错误撤回，v3 重新公开但其正文未见相对 v1 的更正，当前隔离并等具名勘误/有效修正。不签完整覆盖。

## 6. 复核

复核者：主会话（非日报及四处实际 Books 作者）
结论：通过

已按[主会话准入回执](../_sources/daily-20250725/INDEPENDENT_ENTRY_20261123.md)确认两批材料及原公告 739 个唯一 ID；主会话另对 #217 核两路移除臂，日级点名放行 #193/#244 并要求定点核 #325。[首批非写入者 POST](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_20261123.md)和[后批非写入者 POST](../_sources/daily-20250725/INDEPENDENT_BOOKS_POST_LATE_20261123.md)各签两处实际新增、相邻论点及来源注。新增三项的[作者回执](../_sources/daily-20250725/REOPEN_193_244_325_20261123.md)由非作者定点复核；来源、证据、四处实际写后及终态处置见[独立整日报验收](../_sources/daily-20250725/INDEPENDENT_DAY_20261123.md)。
