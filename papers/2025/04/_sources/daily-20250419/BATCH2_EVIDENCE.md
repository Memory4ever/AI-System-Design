# 2025-04-19：第二批必要证据预读

作者记录；北京时间 2025-04-18。沿 [20 项具名筛选](BATCH2.md#实际核对与独立准入名单)处理必要证据及反侧。[Zeno 五项](INDEPENDENT_SECOND_B.md#五项证据与处置)、[主协调八项](INDEPENDENT.md#第二批另外八项正式回执)与 [Feynman 八项](INDEPENDENT_BATCH2_A.md)均已独立通过并投影，含另外收录的 #10；#401/#402 技术证据通过但首公开日期仍保留。不扩扫，不签整日。

## 六项优先

### #395 MIRAS v1

[§§4、5.3–5.4、6.1/6.4](https://arxiv.org/html/2504.13173v1#S4) 把记忆结构、键到值写入的内目标、保留正则、在线更新规则分开；不是把 four-way 抽象都算作首次出现的实现。Yaad 沿类似 Titans 的局部/全局保留改用 Huber 内目标，Moneta 联动不同写入/保留范数，Memora 使用平方写入与 KL 记忆保留。非线性更新训练依赖同 chunk 共享上一块末状态求梯度的近似；不是对原逐 token 递推的一般精确并行。Table 2（340M/15B tokens、760M/30B、1.3B/100B）不是各模型所有列皆胜：760M Wiki PPL 纯 Moneta/Yaad/Memora 为 21.18/20.99/22.28，均不优于混合 Gated DeltaNet-H2 的 19.88；不能把带 `-H` 的结果归无 attention 分支。§6.4 Moneta 的 p sweep 非单调，不能外推默认阈值或 serving 吞吐。

拟**已有覆盖**：`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期) L1077 已点名 MIRAS 四轴，紧邻给线性平方例与非线性/多步必须重定算子。作者反侧留日报；没有证据为这里增写一条通用等价或生产取舍。

### #373 Sequential Monte Carlo v1

[§2、§§3.2–3.3、App A.2/A.4/E.1](https://arxiv.org/html/2504.13139v1#S2) 仅核无害结构化输出与基准诊断。廉价 parser 条件用于 proposal，权重校正不等于逐步 mask 取样；延后项目只在已有所需信息的子句边界判定，例如 `FROM` 可用后才核表列，随后可在终点前重分配剩余粒子预算。proposal 需要目标支持，有限粒子会失去多样性，语法合法不等语义或执行正确。App A.2 Table 6 的 `0.285→0.292` 是 DS-1000 列，不是 Spider；Spider（Llama 3.1 8B Instruct）Full SMC 10/50 粒子分别为 0.620（0.60–0.64）／0.622（0.60–0.65），同为 50 粒子时 Full IS 为 0.626（0.60–0.66）。均为作者的后验加权准确率和 bootstrap 区间，区间重叠；不支持更多粒子或重采样必胜。§3.3 的估计 KL 只对代表题，App A.4 每 token 局部检查时间不含所有粒子的生成费。

独立准入 **7 分、深入**。`INFER-DECODE` [Ch44](../../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持) 已有未来支持估计和 DISC 完整候选校正；「等条件可判，再把未花预算分给存活前缀」的窄差额已独立确认，待精确 PRE，未写 Books。未采用其他领域材料或案例。

### #229 Lossless Token Pruning v1

[§§3.1–3.2、4.1–4.2、6.2–6.3/Table 1、§7](https://arxiv.org/html/2504.12778v1#S3) 的精确条件针对固定投影及截断负内积的 `ColBERTP`。若被删向量对任意 query 方向都不可能抬高保留集的 per-token positive MaxSim，则逐 token 分数保持，并列不用保留同一个 winner。缩维 LP 与范数法近似；重训正则改变向量，不宣称同冻结 ColBERTv2 等价。以 Table 1 similarity 正则 `α=0.8`、LP 阈值 `0.7` 行为准：保留 **32%**，对 ColBERTv2 rerank，dev-small MRR@10 为 39.7 vs 40.0，DL19 nDCG@10 为 73.8 vs 74.4，DL20 为 73.3 vs 75.6。正文约 40% 和 DL19 74.8 与该行冲突，不拼核范数行。§6.3 仍有分布外反退；两侧索引、训练、LP 或重编码成本与在线延迟分账。

**仅报告**：`AGENT-RAG` [Ch76 MaxSim 实际读出与校准](../../../../../books/part-07-agent/76-rag.md#L903)已有消费者和索引预算；此处保固定 `ColBERTP` 全方向证书与经验裁剪的区别，但所测 LP/重训不具冻结索引等价资格，不申请书稿写位。

### #43 Hidden MoE Collaboration v1

[§§3–4、5.1–5.2/Table 1/Figs.8–9](https://arxiv.org/html/2504.12359v1#S5) 将每句多个 token 的 route allocation 聚合后拟合稀疏字典，再逐个移除低贡献字典原子形成保留 expert 的静态 mask；句级聚合本身不能证明这些专家是同 token 共选或因果互补。相同 25% 剪枝的 DeepSeek 行，CAEP 平均 0.612、SEER-MoE 0.5872、GEM 0.5870，但 WinoGrande 为 0.635 vs GEM 0.649；关单域的 Phi 50% 另有跨域损失，不和这张表相加。质量对照不验证相同 GPU 延迟、无恢复成本或可跨任务校准。

拟**仅报告**：`MODEL-MOE` Ch21 L653 已把共选统计与因果分开、L890 已分静态 expert 移除与实际 dispatch 成本。稀疏字典影响此实验选择，尚不足以建立通用的剪枝优先级或替代系统规则。

### #136 Prior Distribution v1

[§§3.3–3.4、4.1–4.3/Table 1、App A/C](https://arxiv.org/html/2504.12585v1#S4) 的 logit-lens 相关以未看到输入的提示为 prior proxy；不是从 layer 相关来证明删除该 layer 就消除先验。随机拆分的 probe 分可高，但按答案 token 隔离训练与验证后可跌至近 0，不能写成「线性探针已证正确答案可读出」。真实干预是用新监督做 LoRA，Table 1 Counting 验证列的最佳单层 LoRA 72.3%、跨层 LoRA 37.5%、原始 11.5%；App C 说明 LoRA 作用于 attention/MLP，跨层不是全参数微调。最佳层不是预注册通用位置，适配也可能新增技能；App A 的方向操纵无稳定净改善。

拟**仅报告**：Ch66 L544、L701 已分别写探针读出权限与真实行为分账。本稿优先保严格拆分的反侧，而不是向书中再加一个可读即因果的例子。

### #297 Retrials v1

[§§3.2–3.3、§4/Fig.1、App B/Fig.4](https://arxiv.org/html/2504.12951v1#S3.SS3) 对同方法先覆盖样本，未解才重试，按全局预算停止；GPT-4o-mini 主图、Llama-3.3-70B 见附录。不用文字反馈不等不知道对错，HotpotQA 的离线隐藏金标 EM 不可上线。美元与尝试次数分别比较，温度 sweep 仅 Game of 24 的 CoT/ToT；**App B/Fig.4 的 Llama-3.3-70B HotpotQA 中 ToT 略胜 CoT**。不能把历史 GPT-4 成本当同模型对照。[admin 文字重叠标记](https://arxiv.org/abs/2504.12951v1)不是撤回；独立核定本稿问有验真时文字反馈是否回本，与 [FoA](REPLACEMENTS.md#代表排除和定点剩余)共享状态的粒子选择和 WebShop 不是同一对照。

拟**仅报告**：Ch80 L137–151 已分正确性门控、有限独立重采、反馈内容的额外贡献及成本。同题局部反证留本日，不替代理型验证或 FoA 的同设置比较。

## 扩展四项预读

| 材料 | 固定 v1 必要证据与拟处置 |
| --- | --- |
| [#105 Knowledge Update Playground](https://arxiv.org/html/2504.12523v1#S5.SS2) | §§3、4.1、5/Tables 5–7：从基座生成与实体相关的文字前缀作为 continued pretraining 的 memory proxy，推理再先回忆，不是外部事实或可验旧权重状态。直接 MCQ 的 update 对 distractor 不等对旧事实；间接是未明示实体的 list 输出，且先用 4.2K 直接 QA 做 SFT。Table 7 LLaMA 的该法为 0.8% entail update/83.2% entail old，Mistral 为 1.8%/78.5%；RAG oracle 虽 69.6% entail update，仍 25.5% entail old，不可当可部署检索。拟仅报告：Ch76 L1095–1099 的检索命中/采用/旧新冲突已有明确分责，保 CPT 直接与间接的具体反例。 |
| [#162 Hierarchical Synthetic Data](https://arxiv.org/html/2504.12637v1#S4.SS2) | §§3.2、4.1–4.4：让文档局部链、跨文档离散题和重访旧文档共同进入 SFT；180K→350K→650K→1M 伴随逐阶段 RoPE scaling 和训练样本变化。Table 7 的 59.45 vs 58.51 只是 180K 两文档同题组固定数量 vs 随机数量，不能解释 1M 的单因素增益；1M 接续 650K 另训 52.5h，RULER 和裁去代码任务的 InfiniteBench/LongBench 各自有分母。§3.2 将 `N2/N3` 分别用于 9 道历史 diverse/3 道重访 hierarchical，§4.2 对符号相反，保任务和数量、不迁移符号。拟仅报告：Ch22 L229 已卡位置支持、训练数据及真实长任务分账；此处为有界造数与位置课程，不证明自由文本 1M 能力、洁净训练数据或线上 SLO。 |
| [#370 FreshStack](https://arxiv.org/html/2504.13128v1#S6.SS1) | §§3.4–3.5、5.1/Table 4、6.1/Fig.3：答案或 nuggets 辅助 oracle 用来扩建待判池，不是部署时可用的 query 输入；nugget 支持由裁判对池内文档标记，未入池不是真实不相关。BM25 在作者五主题下 rerank 均改善，但 dense 两个主题（Laravel、Angular）的 α-nDCG@10、Coverage@20、Recall@50 回落；不能简写成「所有检索器二阶段都只赢三项」。保语料版本、候选池、judge 与人工核验；难取相关文档不是无污染证明。拟仅报告：Ch66 L6217–6219 已区分自动 nugget、参考分母和题级复核，具名反向留日报。 |
| [#406 Regist3R](https://arxiv.org/html/2504.12356v1#S3.SS4) | §§3.1、3.3.2、3.4、4.1–4.2：上一视图的 pointmap **和 confidence** 进入下一次配准；无序批次仍须先算全视图相似度、建树并以 DUSt3R 启根，`N−1` 只计树上的配准前向。DTU Table 1（49 views）报告 7.137s，比 DUSt3R 120.671s 短、比 Fast3R 2.050s 长；RRA@5 与 Acc 距离不胜 DUSt3R。Table 5 的 `w/o AR` 在同一个模型里把 confidence 填 1，不能单独归因链式训练。已有独立准入，**仅报告**：Ch23 的共享坐标和表示验收不因此改变；不把静态建树当动态世界状态或流式 SLA，不改公告日。 |

## 剩余十项预读

| 材料 | 固定 v1 必要证据与拟处置 |
| --- | --- |
| [#17 RAG Fairness](https://arxiv.org/html/2504.12323v1#S4.SS3) | §§IV–V/Tables III–IV：CrowS-Pairs 选 1,000，所用 prompt 的刻板印象同意率和任务效用分开。WebPage/BM25 下 Llama3-8B overall 0.059→0.152，Llama3-70B 0.059→0.033；Wikipedia/Mistral-7B 在 BM25 与 Contriever 间又有 0.320/0.356、相对无检索 0.335 的两向差异。不用容量阶梯推通用 8B 阈值，不把检索器影响判为零。FairFT 用 reader 对期望输出的分布训练 retriever，FairFilter 是文档选择分支；代理阈值不能替独立人口或证据效用验收。拟仅报告：Ch76 的检索与读者实际使用、Ch66 的群体/效用分报合同不因本次评价改变。 |
| [#29 Detecting Modification of Black-Box LLMs](https://arxiv.org/html/2504.12335v1#S4) | 只取 §§4–5、7/Table 7–8、Fig.3–4 的防御行为回归：同模型切样的 K-S 未拒绝、若干固定 prompts 的版本对可拒绝；样本量、特征及多重比较改变读数。未拒绝不是同一模型的后验概率，观察到漂移不能区分权重、模板、采样或线上流量变化。拟仅报告：Ch66 已要求服务对象/协议版本和受控比较，作回归预警，不作身份认证或归因；不采用攻防位、材料或复现。 |
| [#46 DMM](https://arxiv.org/html/2504.12364v1#S4.SS4) | §§3.3–3.5、4.3–4.4/Table 2：同基座模型的各 teacher 由 style embedding 选择，在同一 student UNet 中蒸馏，并非推理时装载多个 checkpoint 或直接做权值插值。4→8 从同一四风格 checkpoint 接续，旧风格 FID 无约束为 21.0/23.9/26.7/18.5，有旧模型约束为 9.7/9.8/9.6/9.8；新风格第 5、7 项略退。不证全部提示保真或推理单模型令全流程便宜。仅报告：[Ch24 L1515](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1515) 已分 teacher 条件、消费接口与共同权重串扰。 |
| [#80 D2FT](https://arxiv.org/html/2504.12471v1#S4.SS5) | §§II-A/D、III、IV-A/E 及 [v1 PDF Table IX](https://arxiv.org/pdf/2504.12471v1)（§IV-E 正文误引 X）：ViT-small 选 full/forward-only/shortcut；LoRA QKV 与模块共置，不是所有冻结模块都不反传。Stanford Cars 固定每 subnet 1 个 full，0→4 个 forward-only 的 top-1 77.2→79.2%，归一估算成本 20→52%；Table X 是两级调度对照。单 subnet 计时不是多机训练墙钟。仅报告：Ch36 已分计算、梯度、通信和失衡。 |
| [#169 VLMGuard-R1](https://arxiv.org/html/2504.12661v1#S3.SS3) | 只取防御职责、普通效用和计算代价：专用输入层与下游模型分开；Table 2 的 VLGuard-Safe 上 InternVL2.5-38B 为 93→94，LLaVA-7B 为 85→83，Qwen2-VL-72B 为 97.5→96.5，否定「各模型都无效用损失」。Table 4 的 InternVL 普通效用去 helpful 数据为 73.0、完整为 94.0；§3.4/Fig.5 为 4×A100、72B、100 prompts 的平均响应生成时间，未验证部署 p95。拟仅报告：Ch66 要求普通效用、拒绝/误报、版本与资源分账；不采用攻击、绕过、双用测试细节或性能保证。 |
| [#174 ACoRN](https://arxiv.org/html/2504.12673v1#S5.SS3) | §§III-B/D–E、V/Tables II–III、VII：按无关与事实错误拆噪声，通过支持伪标签训练查询导向摘要，不从答案可生出推出所取文档真实。只在至少一证据文档的离线增广样本测答案字符串保留，T5-large/NQ 0.4966→0.6425 vs RECOMP，不是完整支持；多证据和多跳支持事实仍是作者限制，生成/压缩总费要记。拟仅报告：Ch76 保原文证据与压缩状态的不同权限，以三种损失分账，不让正答字符串验收事实。 |
| [#257 MLRBench](https://arxiv.org/html/2504.12845v1#S4.SS2) | §§2、3、4.1–4.2、§7：七语 bAbI 译制加干扰，任务类别分开。Table 1 的 ECW 定义为相对无干扰基线的准确率降幅不超过 30% 的最长受测点；最佳 prompt-only 约 16K、最佳 RAG 32K，原标称 128K 比较仅该人口。不是低于 30% 准确率、模型无 32K 外能力或跨语言混排已测；后者明确在 scope 外。拟仅报告：Ch22 的有效长度/任务分账不变，语言、翻译、baseline 与阈值留报告。 |
| [#350 Conflicting Evidence](https://arxiv.org/html/2504.13079v1#S6.SS2) | §§3、5.1、6/Figs.3–4：RamDocs 的多个有效答案、证据失衡和事实错误分别测试；准确率要求全对且无错误，不能替 recall。§6.2 固定 200 个双真值问题、没有噪声，其中一个真值只一份支持，另一个 1–3 份；拼接基线下降，不能把少数证据自动过滤掉。§6.3 加不可靠材料时所提法也退；多个 agent 和附加轮次未配平总调用，不以 vote/aggregator 授来源真值。拟仅报告：Ch76 的支持与冲突归属继续按来源，局部反侧不批准默认辩论拓扑。 |
| [#372 EBRM](https://arxiv.org/html/2504.13134v1#S4.SS2) | §§4.2–4.4、4.6、5.4/Table 3/7：冻结原 RM，读中间 embedding 并训练额外条件 EBM，NCE+ 不把原 RM 标量当准确监督。推理仍至多 50 步提炼分，非免训练/推理；分布宽度是所测偏好不确定代理，未证校准。RewardBench 的 chat 78.21 vs base 81.01，chat-hard 35.53 vs 31.03；不只报总体。拟仅报告：Ch31 已分 reward proxy、估计不确定性与行为回归；只采用正常偏好对照，不采用危险样本或流程。 |
| [#391 REVERSE](https://arxiv.org/html/2504.13169v1#S4.SS2) | §§3.2–3.3、4/Tables 1–5/Fig.5：训练学 span 不确定标志，解码才比较阈值，回到未提交 span 补采样、受最大尝试数约束；自评分不是独立视觉 oracle。Table 5 训练后 Cover 53.2，补采样后 51.0、CHAIR 7.2→6.0；更低阈值 0.0003 与默认 0.003 对应更保守的不可回答切片，视觉困难答题有反退，不能称为正确性阈或只核幻觉率。拟仅报告：Ch44 L292 有 marker 只提局部干预及预算/回退分责，不为该原型新增通用短路。 |

## 续跑边界

20 项及来源补件 #10 的必要证据和 Books 比差均已获分项独立复核，#373 修后逐字 PRE 单列，不等同于已写。#100 日期保留，#76/#157/#378/#655 不重开。无日级自签。

## 来源收尾找出的三项具名补件

从同一份 Friday CS 原榜定点取 New #10、#401、#402 的完整题摘及 v1 方法/表，不并入上述 20 项名单。#10 已获独立准入及证据；#401/#402 的技术证据获独立复核，但作为子项日期与同家族事件保留，不改已有归属。

- **#10 [Data Metabolism v1](https://arxiv.org/html/2504.12316v1#S5.SS2)，2+2+2=6。** §§4–6/Table 4：从 38M+ 多源样本去重、过滤、改写至约 12M；增量验证用新数据与旧训练数据的 5–20% 从当前 master 继续训，目标切片改善且整体保持才进入下一轮完整训练，随后测试只用新数据或降采样相关旧数据。Table 4 的三类任务汇总中，完整配方 69.1，去 answer-quality filtering 为 67.7；不证明增量试验预测完整重训或适用固定比例。仅报告：Ch27 L476 已要求实际替换份额、固定 checkpoint/compute 和回归闸。04-10 07:20:54Z 是投稿，04-18 为实榜公告，04-28 是会期。未找到可核同稿会前正文；项目 README 和投稿意向不作在先论文。#9 不因共用品牌合并。
- **#401 [PerceptionLM v1](https://arxiv.org/html/2504.13180v1#S3.SS2)，技术证据通过，归属保留。** §3.2/Figs.2–3 合成数据扫描对普通 VideoQA 与难时空/细粒度项收益不同。§§4.1–4.3 的 FGQA 是细粒度 QA，STC 另给视频区域掩码和时段监督。§6.5/Table 6 固定约 4M 缩减基础 SFT mix，PLM-ST／PLM-FGQA：合成-only 14.7／49.8、加 STC 42.1／49.9、加 FGQA 15.2／62.9；不是同数据量的纯标注替换，不证明合成数据普遍无效。官博 2.5M 与论文摘要 2.8M 不当作同一分母。若首公开归属确定，可计 3+2+2=7，建议仅报告：Ch27/Ch66 已分标注和评价人口。固定 HTML SHA-256 `7981ddcb7c4d91b0a8fa664684c38d75c2728bfa301dce2817dd85872fe19469`。
- **#402 [Perception Encoder v1](https://arxiv.org/html/2504.13181v1#S3)，技术证据通过，归属保留。** §3/Fig.8 的分类 probe、语言 projector/LLM、空间 decoder 是不同消费者。§4.1/Table 9 在同 3B+MLP 下，第 47 层的综合 78.1 胜第 41/50 层 76.9/75.9，但 captioning 115.7 低于第 50 层 116.7，不是逐任务统胜。§5.2 冻结第 41 层作语义 teacher，以 SAM 2.1 mask logits 导出局部对应监督，不直接用 SAM hidden，也不把两个用途合成一个层号。若首公开归属确定，可计 3+2+2=7，建议仅报告：Ch23 已讲按消费者取层及全局/局部失配。不写书。固定 HTML SHA-256 `b2621da24f798255d86f04f97f34086b4cf318a1bd730ff763c47f7d240d1ced`。

#401/#402 的正式并日条件见 [FAIR 原件与日期分流](SOURCES.md#seed-分页与-fair-具名补件)。五项总公告的原样回放证明北京时间 04-18 00:39:13 已可见，公告层不再待日期补证；其栏目和链接不能替代两份固定正文的公开证据。子项仅请求有时标的同期可公开原件，不把本日 arXiv 公开改写为全球初次公开，也不因日期保留把两项充作明确排除。#10 的历史会前 forum 仅在取得同身份、可公开核验的在先原件时定点重开；不重试已受限的 OpenReview 入口。
