# 2023-03-07 Daily：第二批及具名修订独立准入

复核者：本对话协调者（非日报与 Ch38 新段作者）。不是日级终验。与[第一批回执](FIRST_SLICE_INDEPENDENT.md)合用，[Ch38 写后](ADA_GROUPER_POST_INDEPENDENT.md)已另过，不重审相同段。

用 [03-06 公告原榜](https://web.archive.org/web/20230306015225id_/https://arxiv.org/list/cs/new)另取原件，复算 481 个不同 ID，核下列六件原榜 New 及八个指定 Replace；不用 DataCite 回填修订日期。所列候选通过或收窄于具名增量；未追全部历史版本。

| 原榜、确版 | 新材料准入与证据边界 |
| --- | --- |
| #165 [Prophet](https://arxiv.org/html/2303.01903v1#S3) | 通过：以训练的普通 VQA 模型提供答案候选与基于答案的例子，另由冻结 GPT-3 读格式化上下文；实测组合并非纯检索，答案候选、图像转文本及任务样例的成本、来源与错误传递须记录。 |
| #166 [EcoTTA](https://arxiv.org/html/2303.01904v1#S3) | 通过：模型新增少量适配模块而不存冻结层的所有反向必需激活，另以原模型流自蒸馏约束累计漂移；评价按受测域顺序/任务及实际显存，不把“冻结”视为整个执行免费或无遗忘。 |
| #168 [BLOOM Translation](https://arxiv.org/html/2303.01911v1) | 通过：同生成模型对译文正确、答错语言与过生成需分别检查。具体语言、示例、译文要求和格式条件不可混，旧模型定点数据不认证任意多语翻译能力。 |
| #231 [Coreset Stability](https://arxiv.org/html/2303.02095v1#S4) | 通过：随机是必要对照，四种预训练骨干、不同集大小和目标域使选取算法相对有效性改变。保受限视觉结果，TMLR 编辑事件晚于本窗，论文收件不当公开。 |
| #242 [CaFo](https://arxiv.org/html/2303.02151v1#S3) | 通过：缓存的真实/合成样本与预训练先验有不同读取接口，不是在每次预测向生成模型求新样本。只核普通少样本识别的消融和离线成本；较晚作者仓首次可查提交不证明无其他渠道。 |
| #243 [VPD v1 PDF](https://arxiv.org/pdf/2303.02153v1#page=4) | 通过：冻结扩散表示的 down/up feature、文字提示和显式注意图可被视觉预测头使用，区别于完整去噪图像。表1 的 VPD 512²/80K/FPN/891G 与其他头、裁剪及 FLOPs 设定不同，不能从分割增益认成便宜或无需训练。 |

## 具名替换对照

- #323 [4-bit Conformer v4 §4.1](https://arxiv.org/html/2203.15952v4#S4.SS1) 对 [v3](https://arxiv.org/html/2203.15952v3#S4.SS1)：通过。Large 模型浮点/8-bit W/4-bit W 单位 MB 为 472/118/61→475/139/82。受测 WER 及生产表不同设置不随之变；不是时延或方法新版本。仅审普通论文文字/表，不取音频。
- #347 [Teach Programs v3 App. E](https://arxiv.org/html/2207.14502v3#A5) 对 [v2](https://arxiv.org/html/2207.14502v2#S4.SS3)：通过。新增同一 10k 合成题抽样相对已知训练和测试数据的最近表征距离比较，2,048 维编码器与邻域切片限定这一代理；v2 的生成/验证总体成绩不重新计，不能用小距离、未检出匹配证明没有污染。本次仅论文普通基准的评价，无程序工作流或攻击复现。
- #355 [Learning Better Masking v2 §5.2](https://arxiv.org/html/2208.10806v2#S5.SS2) 对 [v1](https://arxiv.org/html/2208.10806v1#S5.SS2)：通过。既有顺序及词性 mask 不重复；新增 CoNLL-2003 NER 的具体任务检查/训练配置，分开 SQuAD 文本抽取和其他 GLUE 反侧，不把 token loss 或任务个数当泛化。
- #357 [LED v2 Table1](https://arxiv.org/html/2208.13661v2#S4.T1) 对 [原表](https://arxiv.org/html/2208.13661v1#S4.T1)：通过。原 BM25 在 DL’19/DL’20 49.7/48.7→50.6/48.0，并移某些召回列/补显著性标记；不解释未经给出的变化原因，原 LED 召回学习机制不重报、不可将两版无配对的数字拼接。
- #359 [Petals v2 Table3](https://arxiv.org/html/2209.01188v2#S3.T3) 对 [v1](https://arxiv.org/html/2209.01188v1#S3.T3)：通过。序列 128/2048 的单请求推理列语义为 steps/s，1Gbps、三台单 A100、RTT <5ms 行 1.22/1.11→1.71/1.54；并行前向 tokens/s 同为 70.0/253.6。两列不可改叫同单位指标；仅评价修正，不推路由部署或安全。
- #369 [Spatial Entropy v2 Tables5–6](https://arxiv.org/html/2210.00841v2#S5.SS2)：通过，**ID 异常**。同 ID 的 [v1 PDF](https://arxiv.org/pdf/2210.00841v1) 实为另一部生成稿，比较真实家族 [2206.04636v2](https://arxiv.org/html/2206.04636v2)；新增 VOC07 77.1→79.2 mAP 和 VOC12 66.17→68.68 mIoU 是两种不同任务，不能与既有 ADE20K 或仅数据高低直接并成同实验。后版不给当前事件日期。
- #433 [Continual LM v3](https://arxiv.org/html/2302.03241v3) 暂维持同核心不重收；保原对照结论，只有新的相对于 v2 可归因证据才改变。
- #438 [Where to Diffuse v2 App. A](https://arxiv.org/html/2302.07261v2#A1) 对 [v1 App. A](https://arxiv.org/html/2302.07261v1#A1)：通过。v1 附录只问辅助变量是否参与，v2 才明确 score matching/noise 回归下为什么还需终态先验约束。表1–3的运行结果不是新验证，对这一路只记录推导和边界，不称全场景效率。

具名早稿：ICLR 主会规则和通知日支持方向不等单篇精确原发，AAAI 02-12 有身份无海报正文，ME-FoMo 录用稿有内容无可定本窗公开戳。仍按发现记录只留具名恢复条件，任何保留不承载正面判断。首批与新增结合应以实际来源裁切、证据、必要 Books 和整日终验闭环，不开放未确认的操作性材料。
