# 2023-05-27 Daily：有界尾部 New 前十项独立确版复核

**结论：十项的准入和确版证据成立；两处正文精度更正后，§6 可引用本分项，不作整日验收。** 复核者：Beauvoir，非日报作者。按 [DISCOVERY 的 New 停点](DISCOVERY.md#尾部第二批及-new-实际停点) 核 `#21/#52/#104/#119/#122/#162/#165/#315/#320/#372`，逐项读必要原件和[实际 §3–4](../../27/README.md#3-候选与判断)。Popper 核后十四项；本票不重开首 15、RAND、任一 Replace 或机构源。Oases 只核论文数据和限制，不复核 Ch37 书稿或 POST。

**身份与日期。** 北京 2023-05-26，UTC `[2023-05-25T16:00Z, 2023-05-26T16:00Z)`。[01:11:38Z](https://web.archive.org/web/20230526011138id_/https://arxiv.org/list/cs/new) 与 [15:32:13Z](https://web.archive.org/web/20230526153213id_/http://arxiv.org/list/cs/new) 缓存皆有 `announced Fri, 26 May 23`；两份 SHA-256 分别为 `a9349740456963bfee26f482e4034457eca8a0f0c727024db4ef49fffe251c61` 和 `15fa62663385dd3bc6c9920a86e57a16477a9a0c9e4231f725730e1b2d87f7fd`，抽取的有序序号/ID 相同。这十项全部在 New 1–414；不把提交日期或后续版本当公告。

## 给作者的两处更正

- **#52，§4 Ablations：** `53.0→45.5` 是消融**正文**所述的「去掉优化嵌入时的随机裁图」，不是 Fig. 9(c) 所绘的推理裁图数量变化。将证据定位写成「§4 Ablations 末段；Fig. 9(c) 另验推理裁图」，保 PF-Willow PCK@.05 和原数字。
- **#320，§4/Figs. 4–5：** 选定 FFN 的输出被换成从另一个上下文取出的向量，由正常残差连接加回；不是保留该 FFN 原输出、再叠加一个额外向量。请在 §3/4 说清「替换 FFN 输出接入残差」，保另设未干预前向、§5 上下文内查找，以及 GPT-J 同一干预方式的跨任务反侧。

| 原榜 / 版本 | 独立读回的对照和边界 |
| --- | --- |
| #21 [Deriving Language Models from MLMs v1](https://arxiv.org/pdf/2305.15501v1) | §§2–4/Table 1，BERT-base-cased/XSum 相邻双槽，AG/MRF 的 P-PPL `8.42/47.62`，AG/原 MLM 的 U-PPL `5.27/4.91`。前者验双词 joint，后者验单条件，不能视同一种分数；作者报告每例约 28,000 次 MLM 评估，不能外推全句采样。 |
| #52 [Semantic Correspondence v1](https://arxiv.org/pdf/2305.15581v1#page=8) | 已使用完整恢复 PDF。§§3–4/Table 1 以冻结扩散模型按参考点优化词嵌入，再读另图；PF-Willow 的优化裁图消融 `53.0/45.5` 与 Fig. 9(c) 的推理裁图分开。跨层、每实例优化和测试增强仍付款，强对称不获几何保证。仅读原文与普通图像指标。 |
| #104 [RewriteLM v1](https://arxiv.org/pdf/2305.15685v1) | §§3–5/Table 2，同 PaLM 2 M 基础上，两套 RL 的奖励模型有/无合成偏好：NLI prediction→source `.87/.81`，Update-R `40.10/39.36`，SARI `40.66/40.97` 反向。NLI 的两方向、参考编辑重合与 Table 4 自动成对评判不互代，保额外数据与 RL 预算。 |
| #119 [Score-Based Multimodal Autoencoders v1](https://arxiv.org/pdf/2305.15708v1) | §§3–4，单模态潜变量再建联合 score。Extended PolyMNIST 的 Fig. 4 是条件 FID、Fig. 5 是最后一模态的条件分类；只见一、二路时分类弱于基线。Fig. 6 的 SBM-RAE 九模态 `84.5%` 是无条件生成的分类器标签一致，不是九路真实语义或条件准确率。 |
| #122 [DiffKD v1](https://arxiv.org/pdf/2305.15712v1#page=9) | 已使用完整恢复 PDF。§3 与 Tables 7–8，同 ImageNet MobileNetV1/R50，特征/logits/两者 `73.16/72.89/73.62`；128 通道与不压 `72.84/73.47`，Table 8 的 `.04/1.41 G` 只度量扩散辅助网络 FLOPs。训练需要多次预测噪声，不能由表推整网或服务加速。 |
| #162 [Cloud Incident RCA v1](https://arxiv.org/pdf/2305.15778v1) | 只核普通防御运维统计。§§3、5/Tables 2–3，单一邮件服务、工程师根因标签、75/25 留出，GPT-4 配方 micro/macro `.766/.533`；仅诊断摘要与仅未摘要 `.766/.533` 对 `.689/.510`，混入更多输入并不单调。实运多年的是采集诊断部分，不当 GPT-4 原型多年运行、自动确定真因或一般上线指标。 |
| #165 [VanillaKD v1](https://arxiv.org/pdf/2305.15781v1) | Tables 1、3：CIFAR-100 R56/R20 的差距是相对最强对照，由 `1.31` 扩到 `2.17` 点；ImageNet A2 同 ResNet50/BEiTv2-L、300 epochs，在单机 8×V100 的 vanilla/DKD 为 `80.89/80.77`、`264/265` GPU h。训练配方、数据和教师的关联不独立，不外推 LLM。 |
| #315 [Oases v1](https://arxiv.org/pdf/2305.16121v1) | §§3.1–3.2/Fig. 3/Eq. 1/Alg. 2：独立子批交叠是调度，边界 sum AllReduce 是省重放；对同一逻辑上游梯度，后段将原前向通信结果作为起点，不重算前段末尾的冗余结果，原 forward 与必要 backward 通信不删。§5 两套各 32×RTX3090、100 步取最后 20 步；主图对各自最快基线，NVLink `1.01–1.31×`、无 NVLink `1.20–1.48×`，而 Table 3 各列的倍率分母是 Megatron-LM。浅层 decoder 与短同步测量不证明任意 buffer、拓扑、精度或完整收敛。书稿另票。 |
| #320 [Word2Vec-style Vector Arithmetic v1](https://arxiv.org/pdf/2305.16130v1) | §4/Figs. 4–5 中 GPT2-Medium 的人为选层干预提高目标 token reciprocal rank；§5 的上下文内查找是不同对照。附录 A/§7 的 GPT-J 大写反应强、首都和过去式弱；176B 档不等同一手工干预。按上改干预身份，不把受测关系扩大为全模型算法。 |
| #372 [Surface-Based Retrieval v1](https://arxiv.org/pdf/2305.16243v1) | §§4.2–4.3/Table 2：同一 RETRO 只在推理变更取回，关检索/向量 ST/ST 后 BM25 重排/全 BM25 验证 PPL `21.44/15.30/14.62/12.55`。重排只见 FAISS 前 1000，作者所测此集合仅含 BM25 top-4 的 `22.1%`。词面相似的结果不代事实、查重结论、索引全成本或在线延迟。 |

**处置。** 九项的「仅报告」不因更正而改变；#315 支持日报窄证据，Book PRE/POST 和最终状态不在本票。未改日报、Books 或共享游标。
