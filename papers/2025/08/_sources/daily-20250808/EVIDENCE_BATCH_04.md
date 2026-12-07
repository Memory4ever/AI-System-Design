# 08-08 作者证据 04：Agent、任务证据与评测边界

仅 2025-08-07 BJT。公告身份与原序号见 [筛选原件](SCREENING.md#拟收与作者路由)。精确首版按本批主张读必要段落、表或限制；未核运行/复现，Books 仅为作者判断。未另给的精度/硬件/总费用记 Not Disclosed；本篇未测的服务 SLO 不外推。

对照 [Mencius 批 04 独立原证](REVIEW_MENCIUS.md#独立证据复核--作者批次-04) 后，8 项原暂缓中，3 项已有覆盖，4 项仅报告，只有 LKS 的请求期激活替代送 Ch29 窄 PRE，后经批准已写入并通过[独立 POST](BOOKS_POST_LKS_20261123.md)；另 9 项原处置不变。不代签其他候选或整日。

## SF-2025-ARXIV-2508-03700 MagicGUI

[精确 v1](https://arxiv.org/html/2508.03700v1)。§3.1–3.2、§5/T3–5、App A/F6：Qwen-VL CPT 解冻视觉编码器，统一表示后区分低级动作与高层导航；后续 RFT、annealing 和数据规模都可影响结果。App A 的 30k 包含中层和状态转换动作，不是 30k 同质点击；无动作监督组改变数据，同总量的带解释组另加 DF-GRPO，不给解释单因果。点落框与任务成功分计。T3 报 bf16 与不同阶段 GPU/批量，不能把完整成本算成等额更优。

Ch84 `AGENT-PLATFORM`「交互界面投影的是状态，不产生完成权」与 Skill 输入/副作用合同已有统一动作类型与实际完成分责；论文未建立可迁移新 controller/权限机制，不因训练规模加书。

作者建议：仅报告：分阶段训练是平台样例，未证明动作语义或跨应用安全。

## SF-2025-ARXIV-2508-03728 WiNELL

[精确 v1](https://arxiv.org/html/2508.03728v1)。§3.1–3.3、§4、§5 和 App C：Navigator 按 section criteria 探索，聚合判 ignore/add/replace 后由历史编辑训练的 8B 编辑器提出 diff。人类历史编辑是代理，T2 硬/软覆盖 15.4/34.4、一次搜索 9.5/21.5、已知人类来源的 oracle 30.6/62.2；正文把本法 soft 写作 33.2（T2 是本法章节准确率），oracle 章节准确率正文 43.7 而 T2 为 41.4，冲突项不用作强归因，人工池 5 位编辑，不能从覆盖推知已可自动发布。来源可用时点、候选搜索、逐段重写、人审和维护均计费。

Ch81「在搜索候选之前，先把问题编译成可执行 contract」已有搜索前约束，「从‘对象已保存’到‘状态已激活’」已有独立提交。逐节准则驱动 Navigator 续查和生成 diff 是编辑工作负载实例；历史覆盖不等实质改进、来源资格或发布。

作者建议：仅报告：逐节规则影响搜索与拟议 diff，未证明独立发布质量或通用控制机制。

## SF-2025-ARXIV-2508-03741 Latent Knowledge Scalpel

[精确 v1](https://arxiv.org/html/2508.03741v1)。§3.1–3.3/Eq2、§4、§6/App C/T5：构造替代事实和未改事实的训练对，超网输出实体层位替换，范围指示器判适用。Counterfact 的 1000 编辑局部结果 Llama-2-7B reliability 100、related locality 80.5，Mistral-7B 97.1/73.6；命中不等监督事实真实、任意表达可触发或旧行为不变，实体识别另有成本，训练前生成候选和超网也另计。

现有 Ch29 先谈局部 FFN 编辑及独立回归，随后按请求选层仍写低秩权重。拟在这两条路线之间补请求期激活替代；仅绑定基座、实体、层和激活产物，未命中或停用回原模型，不授无副作用或事实更新。

作者判断：整合：`TRAIN-SFT` [Ch29 请求内激活替代](../../../../../books/part-04-training-system/29-sft.md#从低-loss-到知识编辑先拆开读取与写入)经独立 PRE 获准后已实际落盘；主会话非作者实际读回前后段并通过[独立 POST](BOOKS_POST_LKS_20261123.md)。以下保留原 PRE 文本作对照。

**PRE 拟文，仅供独立复核：** 局部编辑也可以只在本次前向生效，而不修改基础权重。[LKS v1 §3](https://arxiv.org/html/2508.03741v1#S3)由实体范围指示器决定是否在选定层使用生成的激活替代原激活；未命中走原推理。实体识别、层位和替代产物应与基座版本绑定，分别验目标命中、改写／近邻溢出、非目标和关闭改写后的基线。T5 的相关事实保持并不完整（Llama-2-7B 80.5，Mistral-7B 73.6）；编辑、识别与额外前向仍付费。作用域或事实资格不成立时停用替代并回原模型或可信外部上下文；这不证明永久更新或回滚所有已产生状态。

## SF-2025-ARXIV-2508-03991 Galaxy

[精确 v1](https://arxiv.org/html/2508.03991v1)。Methodology 的 Cognition Forest/KoRa/Kernel 与 Experiments/T1–2：本地控制状态、云端动作链，以及缺字段求确认；M3 Max 本地 14B、云侧 GPT-4o-mini，去掉整个 Kernel，特定测试偏好保持 11.0%→94.0%、泄露 50.5%→18.5%，不能归因一个 gate 或保证零泄露。没有独立生产保留/遗忘生命周期、实际授权侧验，额外本地推理/检索/评审须计费。

Ch77 已分用途、来源、状态写操作及访问许可；由行为标签或分层树推晋升已由实际正文拒绝。保留其机制样例和非零反侧，不新增普遍隐私或自动适应机制。

作者建议：已有覆盖：`AGENT-MEMORY` [Ch77 评分、路由和写权限](../../../../../books/part-07-agent/77-memory.md#memory-的评分模态路由与写权限必须分离)。

## SF-2025-ARXIV-2508-04025 RecAgent

[精确 v1](https://arxiv.org/html/2508.04025v1)。Method Eq3–6、Experiments/T1–5：关键词、语义、LLM 路径取并集供决策；单路径有漏召。Interaction Agent 是成功动作后的用户反馈，即使问询有帮助也不能认证首次动作前授权。Android 系列端到端任务与 Mind2Web 单步、人类/不同输入代理分别计；消融把筛选和重访分开，不由候选少或 action success 证明全局安全/实际全费改善。

Ch78 104 段已有事后反馈只能改下一 gate、不能追认已发生 effect；「偏好、当前观察与意图澄清」已有猜测与已核意图分责。此次证据不能把原提案改写成前置防误触。

作者建议：已有覆盖：`AGENT-TOOL-CALLING` [Ch78 执行后反馈仅影响下一次](../../../../../books/part-07-agent/78-tool-calling.md#执行后行为只能更新下一次-intent-gate)。

## SF-2025-ARXIV-2508-04059 O-Bench

[精确 v1](https://arxiv.org/html/2508.04059v1)。Benchmark Construction/F3–4、Experiments/T1–2：SA-1B 可见原对象与独立合成遮挡层，1365 图/4588 问、五任务和三档遮挡；22 模型，三人各做 500 道非重叠题，不折算同题共识。最优模型 O-Score 仍落后该人类流程 27.4 点，开放真实遮挡不等单合成层；T2 Gemini-2.5-Flash 思考关／开 54.5／59.6，不称思考无效或规模单因子。

正文的「程序化出题还可以把可解性、可见性与参照人群的难度分成三个消费者」已分几何 scene manifest、renderer 所见与参照人群；原几何唯一不等遮挡后可辨。本稿的三个遮挡能力分项是现成规则的实例。

作者建议：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 生成条件、被测呈现与人群](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则)。

## SF-2025-ARXIV-2508-04118 AgREE

[精确 v1](https://arxiv.org/html/2508.04118v1)。Methodology、Experiments/T1–5：先给已有描述，遇证据不足在固定文档与网页检索间继续；以 Wikidata inception 2025-01-01 至 05-01 构造新实体。T5 同骨干新集 Hits@1 45.2 vs ReAct 30.2；ReAct 只交一答，不用 Hits@10 当同 K 对照；inception 晚不认证所有先验描述/前身别名不存在，动态索引、工具次数和候选规模未统一总费。

Ch76「Temporal Retrieval 要在 Admission 前验证事实有效期」已有生效、获取及语料版本分责。现有新实体测试不足以控制别名、前身、快照和工具预算；留作有日期的人口划分，不新提 admission 规则。

作者建议：仅报告：inception 定义新实体样本，不认证快照隔离或同预算新知识增量。

## SF-2025-ARXIV-2508-04350 Chain of Questions

[精确 v1](https://arxiv.org/html/2508.04350v1)。§3–5/T3–4：把 text prompt 变成 modality-specific questions，工具输出原则上进最终 context；实测从组合数据标注问不问、模态匹配，FLAN-T5-XL 76.2% match、80.0% asked，二者非同指标，7B LLaMA 43.9% match。跨架构、训练及数据来源共变；表不能支持实时传感质量、资源或等预算端到端正确性。

Ch75「Context Selection 应从 Claim/Action Obligation 反推最小证据包络」已承载先提出证据需要再取材。问题生成指标不能另加感知权、有效性或省费原则。

作者建议：仅报告：未证真实按需取证、下游正确或节省总资源。

## SF-2025-ARXIV-2508-04416 VITAL

[精确 v1](https://arxiv.org/html/2508.04416v1)。§3.1–3.3、§4/T1–6、App F：初次视频后可选 clip 工具，再读区间返回，难度平衡和工具阶段各有训练对照。Qwen2.5-VL-7B 的 LongVideo-Reason 79.3 vs 所列最佳开源 67.9 不代表等帧/等预算；工具、多个训练阶段、采样及推理上下文同时付费，音频和空间定位不在当前工具范围。

Ch78 1026 段明确 overview/skim/focus，独立当前区间及原媒体、同帧直接回答对照、无法用轮数代理总算量。DGRPO 训练细节不是工具 owner 的新机制。

作者建议：已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../../books/part-07-agent/78-tool-calling.md) 视觉工具段的整段覆盖与局部重读。

## SF-2025-ARXIV-2508-04474 TRAIL

[精确 v1](https://arxiv.org/html/2508.04474v1)。Methodology/Alg1、Experiment Setup/Result、Discussion：Truth KG 与自产 triple 区分标记，检索遇断点生成并由另一读数决定 prune/refine；JudgeLLM 0–100 不是独立真值，原 KG 仍不完备。评测只取既定领域问答的聚合与检索反侧，不读领域题目或操作内容；下游分不能证明单条事实正确、独立时变验证或持续库授权。建图、候选生成、自检及多跳成本另算。

Ch77「Persistent Memory 需要显式状态操作」已将 observe/derive/merge/invalidate/rollback 与可信 source 绑定；已有批次完成分不能晋升每条事实的真实反例。论文不独立验证候选真值，不新增长久写权。

作者建议：已有覆盖：`AGENT-MEMORY` [Ch77 持久状态操作](../../../../../books/part-07-agent/77-memory.md#persistent-memory-需要显式状态操作而不只是-record)。

## SF-2025-ARXIV-2508-04604 TURA

[精确 v1](https://arxiv.org/html/2508.04604v1)。§4.1–4.3、§5/T1/T5–7：拆意图检索服务，复杂问才生成带依赖的 DAG；最后由蒸馏小模型调工具。MCP-Bench 是匿名生产 logs 的人工标注样本，作者答准 87.5 vs RAG 65.3；44.2% 延迟仅可并行复杂子集，P80/step 不是端到端 SLO，语义入图不认证真实依赖、授权或当前库存。MCP 技术依赖并非协议版本事件。

Ch81 已有 server/schema 发现、授权物化、中间态与最终验证，DataFlow 条件已覆盖依赖边与实际执行的分责。当前为受限定工作量对照，不改长期逻辑，少延迟不授权忽略效应/边。

作者建议：已有覆盖：`AGENT-WORKFLOW` [Ch81 工具空间与执行中间态](../../../../../books/part-07-agent/81-workflow.md#toolspace-变大后schema-与执行中间态不应都塞回-prompt)。

## SF-2025-ARXIV-2508-04626 P-Aligner

[精确 v1](https://arxiv.org/html/2508.04626v1)。§4.1–4.2、§5/T2、App B：按原则改写每个候选节点，搜索评分后制备训练对；薄重写器上线在后端推理前。对 vanilla/BPO 在 GPT-4-turbo、Gemma 等以裁判胜率变化报结果，ArenaHard 增益较少，prompt 质量和下游模型共变。没有独立逐条原意/约束保持验收，搜索/评分/训练及在线前置调用都应计费。

Ch74「偏好与自报状态不等于事实条件」与「文字反馈与候选选择是不同收益来源」已给原意保护、单独改写评价与回退；本稿局部 win-rate 不足以给前置改写更多权限。

作者建议：仅报告：改善 judge 胜率未证改写保持用户需求或减少总费用。

## SF-2025-ARXIV-2508-04632 IFDecorator

[精确 v1](https://arxiv.org/html/2508.04632v1)。IntentCheck、Experiments/T1–2：格式/长度脚本和模型准则不能替代内容是否满足任务；另行设计构念诊断，不复用具体触发例。T1 同源 32B IFEval 79.48→87.43、FollowBench HSR 62.61→66.76，另一通用读数 75.32→75.28；难样本筛选、非指令过滤和训练器同时变化，不独归一个 verifier；自训练一致会共偏，诊断不是自然流量率。

正文已将可验 claim、格式捷径和最终结果分开，覆盖不足时回退独立 trace audit／人工。仅保防御性分验，不采具体触发、绕过或攻击复现。

作者建议：已有覆盖：`TRAIN-GRPO` [Ch33 可验证过程监督](../../../../../books/part-04-training-system/33-grpo.md#verifiable-process-supervision-要验证-claim不是奖励更长-trace)。

## SF-2025-ARXIV-2508-04650 EncQA

[精确 v1](https://arxiv.org/html/2508.04650v1)。§4–7/T4：§1/§4.1 为 2,076 图、2,250 题，但摘要称 2,076 QA 对，不混计，由生成属性把颜色/长度/位置/面积等与任务交叉；相对简图也会有错，例如 retrieve value 的定量颜色切片多模型仅 0–0.16，而 nominal color 为 0.56–0.96（T4 同列五模型）。先按格平均；ChartGemma 有额外 LLM 等价裁判，不能直接把评分器不同等同模型性差异。真实组合图和视觉冗余线索未覆盖。

Ch66「平均值、切片与不确定性」及 artifact 渲染段已有分项和 scorer 身份。当前没有可采的同数值配对编码与共享判分，不能把格内差异归给编码或外推认知排序。

作者建议：仅报告：编码×任务切片有用，缺同数值配对渲染与统一评分，不升为新协议。

## SF-2025-ARXIV-2508-04677 ANPrompt

[精确 v1](https://arxiv.org/html/2508.04677v1)。Methodology 的 ANPrompt Framework/WALoss、Experiments/T1–4：同类描述轻改后混合 embedding，约束对齐并注入可学 prompt；消融 HM 80.91→81.70，跨域表均值 67.14 vs CoPrompt 67.00 但 ImageNet/SUN397 等反侧。训练接触指令扰动不等真实噪声保持语义，所有类描述生成/冻结前向/训练和独立跨域评测须计入，不称普遍抗噪。

Ch23 已把冻结 producer、外部语义/支持集与适配读出分开；当前两路设计与论文专有扰动有关，未证明校准语义改变或净收益可转化为长期换法。

作者建议：仅报告：训练提示族与扰动分布边界，未证一般抗噪机制。

## SF-2025-ARXIV-2508-04699 Hop, Skip, and Overthink

[精确 v1](https://arxiv.org/html/2508.04699v1)。§3–6/F3/F6/F13：以指定支持文档/跳为标注协议，人工迭代修 taxonomy，再用两段辅助自动化。跳数/覆盖/冗余可能重叠；Fig.5 左侧特定 8B 模型完整链由 2-hop 53% 到 4-hop 9%，不是终答准确率或 hop 数的因果，MuSiQue 单题人工约四分钟，脚本和 judge 不能认证内部推理、跨题型或反事实必需性。

正文已分证据是否支持、需要支持的声明是否覆盖、最终是否答对，并保集合联合支持；Ch76 另分整组可答和每份证据是否必要。原 hop 标注不认证反事实必要性或内部过程。

作者建议：已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 证据链与答案](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evidence-trail-与最终答案必须分别验收)。

## SF-2025-ARXIV-2508-04700 SEAgent

[精确 v1](https://arxiv.org/html/2508.04700v1)。§3.1–3.3、§4/T2–4、App F/T7：先在各软件环境生成/执行课程并由 World State Model 按动作类型评分，再从成功轨迹做 specialist→generalist 蒸馏，同时负反馈不是可复用的成功标签。OSWorld T2 三跑 overall General RL 30.6、专才集合 32.2、专才到通才 34.5；General RL 的 GIMP 39.7 高于专才 38.5。T7 VSCode 权重变化非单调；3.5K 是专才成功轨迹 SFT，随后另做 RL；不能称任意软件可自动无副作用演进。

Ch81「Synthetic Environment 必须先证明可执行，再用于训练」已分环境成立与真实验证；Ch84「Skill Lifecycle 从人工文件演进为受验证的 Policy」另分候选、verifier 和执行许可。专才成功轨迹进入 SFT、失败反馈不能当成功标签，只作有界训练实例，不新增部署契约。

作者建议：仅报告：分 App 课程与成功轨迹蒸馏为训练实例，未隔离各阶段及独立部署收益。
