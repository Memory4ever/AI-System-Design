# 02 有限机制补检与新增准入差额

角色 sept12_15_author：原作者之外的非作者恢复者；新增判断另交root局部独立校准，不以本作者新增判断自授通过。旧首批18和DARLING有效准入独核复用。原宽Atom287库存题名已实际浏览，未把它们全量分类/全文化；按当前合同收窄为模型状态/优化、训练推理执行、多模态世界/VLA、Agent安全与校准的有限机制补检。本批具体25个精确v1完整題摘返回200/25，全部实际读完，原响应 [Atom](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/09/_sources/daily-20250902/INDEPENDENT_SUPPLEMENT.atom) / [request](INDEPENDENT_SUPPLEMENT.request.json)。这不是所有287摘要读完或全学科召回。

## 25题摘实际判断

以下24项保留具体潜力，日期/原版本事件未确认，不评分/采用；00973的97.6%几何相似不授功能完整复制，01455的distribution-shift保证不采用，安全项不授全面防护。

| v1 ID | 原判断 → 具体增量 → 需要重考虑的局部选择 |
| --- | --- |
| 00404 | block量化对主导谱方向偏置 → spectral decomposition/random embedding/谱学习率与dual-range regularizer → 低比特训练稳定条件；当前标题FP4不倒写v1标题。 |
| 00421 | universal approximation不足解释memory → prompt长度信息上界及长context有限memory理论 → prompt容量/长上下文取舍；未核全部假设不采普遍定理。 |
| 00935 | linear/SWA固定状态损细节 → local mixer+压缩checkpoint稀疏attention → 亚二次状态与历史保留。 |
| 00605 | attention二次 → causal convolution+parallel associative memory gate → 并行状态替代；小模型结果不关闭。 |
| 00925 | token完全跳层漏更新 → MLP全token更新但稀疏attention mixing → 计算分配而非全部skip。 |
| 01440 | 短speedrun/不同预算排名混杂 → v1局部核心§1/§3/§4.1明确等token、batch/horizon重调且优化器排名随horizon变 → 选择优化器时不能从短run外推。 |
| 01236 | CoT作用被混为统一推理 → noisy exemplars改变pretrained prior/context权重 → ICL信号与噪声条件。 |
| 00842 | 负样本难度/池化同一化 → MGH coarse-to-fine与anchor weighted pooling → embedding训练/表示替代；另列窗外出版。 |
| 01092 | RAG上下文按普通dense处理 → compress/sense/expand利用passage block结构 → 解码与context压缩取舍，TTFT宣传未归因。 |
| 01229 | CUDA去量化跟不上TensorCore → overflow-safe LiquidQuant和隐式warp流水 → W4A8执行依赖/代价；kernel与端到端不同分母。 |
| 00599 | compound op模型漏collective → 显式集体通信与GEMM/nonGEMM依赖cost model → dataflow设计空间。 |
| 01193 | 联合LoRA数据长度偏斜 → 异构replica配置+每步dispatch → 多租户训练负载均衡；PVLDB更早家族待精确日期/附录实质差额。 |
| 01083 | speculation固定长度/straggler → posthoc KLD variance+adaptive cap → request异构下的动态预算，不采普遍稳健保证。 |
| 00328 | VLA控制只靠外部调参 → FFN投影到token语义basis并steering → 可解释行为干预，不授安全envelope。 |
| 00210 | 静态VLM漏时空/几何 → ego-world embeddings/implicit map与spatiotemporal对齐 → 世界状态/导航memory接口，不因局部提升关闭。 |
| 00559 | narrative隐式状态混杂 → S3AP/POMDP结构tuple并诱导future dynamics → 社会交互预测表示，不当事实状态。 |
| 00576 | 跨embodiment训练掩盖部署一致性 → G0三阶段及single-embodiment局部关键条件 → VLA训练配比/部署迁移。 |
| 00484 | 视频reward单维/少问题 → RL跨模态泛化、frame数量与MRM类别交互反侧 → reward evaluator成立边界，不因benchmark关闭。 |
| 00723 | audio/video分别对text忽略关联 → text/multimodal preference双方向 → 联合grounding对齐取舍。 |
| 01211 | 只检测jailbreak内容 → 11种域名/链接结构诱导访问恶站 → Agent link validation与后续攻击面。 |
| 00973 | blackbox暴露topk被当仅表面泄漏 → 输出投影重建+student distillation → 查询预算/接口信息边界；教师仅6层，不外推前沿LLM。 |
| 00544 | benign math reasoning强化默认与安全兼容 → thinkmode/无害math后更响应恶意请求 → reasoning/safety局部反证，attention/MoE因果未授。 |
| 01631 | safety只在输出 → neuron vocabulary投影/activation与SafeTuning → 权重级防护条件，不采ASR/无攻击保障。 |
| 01476 | RAG+refusal总评估掩盖over-refusal → R-tuning加剧/ICFT缓解的局部反侧 → 回答质量与拒答分账。 |
| 01455 | 多uncertainty信号直阈值 → calibration head+atomic factuality+CRC拒答 → risk/coverage接口；不采任意shift保证。 |

00842不是贡献关闭。官方ACL Anthology题名/作者/DOI/完整摘要一致，出版方原Month=July/Year=2025，已有窗前正文家族；arXiv v1之后上传不能倒移首次公开。本窗未见实质修订信号，窗外保留不扩跑7月。01193官方v1标VLDB2025+appendix，出版社PDF确认同DOI/核心机制，PKU作者机构检索给Apr2025但原页超时，暂不将索引片段或issue编号当精确first-public，保留更早家族/事件日期缺口。

01440准入含糊已定点补读精确v1 §1/3/4.1，控制训练tokens、batch与tuning/horizon、排名反转足够显示具体贡献；未读73页全部方法/附录，不授完整Evidence。

## 当前范围与停止

本日实际完整題摘/core集合44唯一家族=旧19+本批25。5贡献关闭；39贡献潜力中00842为已知窗外出版，另外38日期/版本hold（含DARLING/LongCat原公开时刻缺口）。0确认候选/0Evidence/0Books。无把inventory287剩余243直接写贡献关闭、外部材料请求或全文队列；未对未审摘要授通过。保留原窄四主题请求的429/timeout，机械宽响应只作线索；本批围绕上述有限机制主题补检后停止，不扩大整类分类。

外部first-public/原稿公告或支持完全落窗的冻结区间未恢复，所有38隔离；本日来源恢复已读目录与必要参数最终同步在README。2026-10-06 root独立实际读完本批25份完整精确v1題摘，截断的00210/01476/01631/00973另完整补读；准入局部校准通过：24潜力+00842窗外/正式0，01440依本恢复者已实际§1/3/4.1原文限定，01193原家族/日期hold保持。root没有自授02原作者范围DAY，也没有把25摘要叫FullEvidence；原19、必要core、来源与最终隔离DAY由非原作者sept12_15_author实际复核。
