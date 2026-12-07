# 04-11 Daily：补检五项标准审阅

[独立准入和三项排除](INDEPENDENT.md#补检五项准入与三项代表排除)、[五项正式证据及 Ch25 PRE](INDEPENDENT.md#补检五项正式证据和-ch25-写前复核)均已签。窗口仍是北京 04-10；精确 v1 的公开归属取该日原榜，而非提交日。

## #79 Premise Verification v1

- [v1 §§3.2–3.4、4.1–4.3](https://arxiv.org/html/2504.06438v1#S3)：先生成关系逻辑式，分别可供 KG 检索和 LLM 前提分类使用；检测为正时只给原问题追加错误前提提示，不是把已验证的事实与完整证明交给回答模型。KG-FPQ 的艺术域使用真三元组和改写对象产生的真假是非题，附 A.1 的 4,969 是领域数据集规模，不当作每格实测分母。
- Table 1 的假前提为正类：Direct Claim 的 F1 59.70，Embedding RAG 只用原问为 48.78，只改检索输入 53.97，两阶段都用逻辑式 73.97；G-retriever 原问 F1 54.84、accuracy 91.11，双阶段 F1 84.47、accuracy 79.37。保文中原表口径，不用 accuracy 为检测立项；Table 2 的 Yes/No 字符串匹配不是开放回答的事实率，且该表 Mistral 具名列本法 89.5、Perplexity 92.4，不采 §5 的普遍胜出。额外改写、KG 检索和分类有成本，未给线上实测；关系未召回或真假证据不闭时不把二元警告当判真。
- **Books：已有覆盖。** `AGENT-RAG` [Ch76 Query Robustness Gate](../../../../../books/part-07-agent/76-rag.md#query-本身也要经过-robustness-gate)已把错误前提风险、相关性与事实/提交权分开；[文档结构、查询改写与答案核验](../../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)已有不同责任层和定点消融。KG 问题的二元提醒与表中反侧留日报。

## #130 NeedleInATable v1

- [v1 §3、Table 1、Fig. 3](https://arxiv.org/html/2504.06560v1#S3)：从公开表整理 1,400+ 张，三类拓扑 × Markdown/HTML；语义题用表头语义定位，坐标题用显式行列序数且覆盖缩放表每格；转置补横表，裁切 Markdown 的 8×8～32×32 是单独的尺度诊断，最长表可达约 100k tokens，不是每格测试在相同长度。Table 1 同 Llama3.1-8B-Instruct 整体为坐标 6.16、语义 65.74；Qwen2.5-7B 普通/1M 的坐标 9.46/13.65，语义 47.60/6.52，方向相反。两类问题不是同一提示、长度或难度，不能把差额定量归因于架构或偷捷径。
- [§§4–6、Tables 2–3](https://arxiv.org/html/2504.06560v1#S4)：合成包含坐标定位、查表任务及有参考答案引导的教师 CoT，另分公开裁切表和合成内容。训练与推理成本不能同 TableGPT2/Agent 配平；Table 3 两个未调模型行的多列数值重合，TabFact 等也不能和 Table 2 的不同报告格直接拼读，故不使用该表建立跨模型统一训练增益。版式、序号约定、位置热图、教师和数据源划分都应独立保留；公开表可能见过，不承诺无泄漏。
- **Books：已有覆盖。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 结构任务直接验收集合、关系和状态](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)已用固定内容、结构次序与不同任务的反侧区分语义正确与顺序重建，并要求保存序列化与可见支持；本次具体表格诊断和合成收益只留报告。

## #190 RAGME v1

- [v1 §§3–4、Fig. 2](https://arxiv.org/html/2504.06672v1#S3)：用 CLIP 检索参考视频；每个参考的逐帧 embedding 经 temporal enhancer 池化，再作新增 residual cross-attention 的 K/V，注在 ZeroScope 的 temporal attention 之后。RagInit 另从参考视频的 VAE latents 平均后加噪设初态，不是同一路 conditioner；只调新增模块、冻结基座，WebVid10M、448×256、12 帧、有效 batch 16、4 A100 训练 200k 次迭代，非推理时再训练。
- [§4.1 Tables 1–2](https://arxiv.org/html/2504.06672v1#S4)：共同用 50-step DDIM / CFG 7.5。WebVid 验证的 ZeroScope/RagInit/完整 RagMe，FVD 613.15/422.10/270.26，表中计时 17.78/19.86/22.43 秒；完整模型多了训练的条件路径，不是只调初始噪声。VBench ZeroScope→RagMe 动态程度 .367→.692，主体一致性 .962→.911、运动平滑 .985→.968。检索库、编码/额外注意力和训练另计，不拿短片自动指标证明运动与外观因果解耦、物理可执行或端到端时延；参照无合适动作时仍需原基座或显式参考。
- **Books：已有覆盖。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 自产历史与外部条件](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#写入协议正确以后仍要面对自产历史误差)同节已并置条件进入采样初态、外部检索视频 token 逐层注入冻结生成器，且要求独立验运动、外观与额外费用；RagInit 与 conditioner 的局部工作点不再写入。

## #360 KG-LLM-Bench v1

- [v1 §§4–7、Appendix E Table 5](https://arxiv.org/html/2504.07087v1#S6)：每任务采样 100 子图，用给定子图生成问答、转成五种文本格式并 exact match；另对实体做假名变换，评的是给定图的消费而非召回。Table 5 固定边表，Claude 3.5 Sonnet v2 Overall .460→.504，Gemini 1.5 Flash .406→.358；假名处理不是必然增益、也不能保证消除记忆。
- Table 3 给各格式的均输入 token：边表 2644.8、结构化 JSON 4504.7、JSON-LD 13503.4；格式还有各自提示、邻接组织与 URI，不能将原作者 token 计量换算成不同 API/tokenizer 的相同上下文或费用。边表源节点邻接相连时更利于按出边聚合，逐题对照需保留真实输入及同一图；子图重复任务不当独立样本，最短路亦受 exact-match 口径影响。结构化查询可用确定图算法作对照，不以均分选全局格式。
- **Books：已有覆盖。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 结构任务评估](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)直接要求将节点重命名、边组织次序、外层语法与 tokenizer/预算分开，以相同图和目标配对。此稿相反方向的假名效果保留报告，不重复写书。

## #365 Neural Motion Simulator v1

- [v1 §2.1、§§3.4–3.6、Table 7、附 B–D](https://arxiv.org/html/2504.07095v1#S3)：用刚体结构预测器和学习残差推进状态，冻结后作为 dm_control 训练策略的代理；所谓 zero-shot 是策略在学习得到的模拟中训练，不是模型未见任何环境数据，更不是实机试验。固定原始 dm_control 动力学、改变 TQC episode 时限以观察达到参考性能所需的工作点，再对照模型预测可达窗口。Table 7 的打印 `达/需`：Reacher 两项均 30/30，Cheetah 60/500、Acrobot 60/800。作者把需求值限定为所试 TQC 上界估计；不同算法可改变它，原文举另一 MPC 结果为例。
- §3.4 的 Cheetah 纯想象训练因窗口不足和随 policy 变化分布偏移而停滞；每 5,000 模拟步取 1,000 原环境步的 few-shot 分支稳定在低回报附近，不等达到 baseline，在线更新又是另一配置。附 B 明示 control step 与物理积分步口径可不同；附 C 用 DreamerV3 16 步 MSE 作参考的预测窗是另一诊断，Acrobot 印 99，不能替换 Table 7 的 60 或拼成同一个验收阈值。归一动作时钟、初始状态、重置和采样分布才可比较；原环境对照、重训、模型 rollout 和状态回归另计，预测不足保短窗和可信环境反馈。
- **Books：已实际写入一段，待独立 POST。** `MULTIMODAL-WORLD-MODELS` [Ch25 转移准确率不等于规划可用性](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#转移准确率不等于规划可用性)此前已有 policy 访问分布与真实回报，[想象校准](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout-只有经过校准才能进入控制)已有短窗、观测回退。[独立核准的差额](INDEPENDENT.md#补检五项正式证据和-ch25-写前复核)只分列固定 optimizer 在可信参考环境中的任务需求窗与模型可用窗；不把差距当充分判据、普适最小窗或实机保证。

## Ch25 写后交接

实际第 2305 行与 PRE 引文逐字一致，`SF-2025-ARXIV-2504-07095` 唯一。两肩按原 LF 取 SHA-256；移除新增段和新增空行后，整个文件逐字节恢复 PRE 的 `4a1b883268c8e44ad7b16a3035c9e392ce0f199517a4d3bd3f1ffc5150e94307`。这是作者自查，不代独立 POST。

| 对象 | SHA-256 |
| --- | --- |
| 写后文件 | `866015939324b05e54d1d6b4113afc1aab62071cbdfe816fe113e87da06a2d0b` |
| 左肩 2303，「穷举证书不会扩展……」 | `760142e1425a0f9fb38fb5fe3f34d97dd1a4fa722d07fb561e9bba00f6a8273b` |
| 实际新增段 2305 | `c5334a406278749cff4f548388e497b1dfeb9f0995530c13d49f60b49841b1fd` |
| 右肩 2307，「要定位规划误差……」 | `7f20d5a9d5e6fbaccb4c7a67ae22a3eaf9bea266693e1fb410e33b6133430e17` |
