# 2024-02-21 Daily：首批九项证据及 Books 写前复核

复核者：本对话主协调者，非日报作者。复用[首批准入](INDEPENDENT_FIRST.md)里的 2024-02-20 北京时间原榜、确版及版本去重。逐项读必要正文、反侧及对应 Books 原段；两项 7 分深入，七项 5–6 分标准（ULD 的跨词表失配另核推导及反例）。只签本批证据和下列两处写前条件，不签整日或尚未落地的 Books。

## 两处可写差额

- **Statistical Induction Heads → `MODEL-SELF-ATTENTION` / [Ch14 表达边界](../../../../../books/part-02-model/14-self-attention.md#全局可见不等于单层能够表达全局函数)。** [确版 §§2–3.2、Fig. 3/Fig. 4(a)、Cor. A.2](https://arxiv.org/html/2402.11004v1#S3)从逐序列抽取的合成随机转移矩阵定义任务。边际频率基线不看当前状态，条件转移基线按当前状态数后继并在有限数据下平滑；用输出到两基线的 KL 区分早期与后期，不由总 loss 平台猜内部结构。对称二状态矩阵可让不同转移规律共享均匀边际，在这个受控人口中边际捷径变得无用，平台缩短；相关梯度只核特定最小模型/初始化的局部行为。**写前通过**：接在现有两层 induction 构造与“可表达不等于可训练”之后，补“固定单 token 边际、保留转移差异，再验证模型是否真用了后继关系”的可执行诊断思想。不写普适阶段论、自然语料唯一电路或更快训练保证；需记录先验、基线及观测点，条件不合保局部对照。
- **ULD → `MODEL-TOKENIZER` / [Ch11 跨词表监督](../../../../../books/part-02-model/11-tokenizer.md#跨词表监督需要重新定义概率事件)。** [v1 §§2.4、3.2–3.3/Eq. 4–5、Table 2](https://arxiv.org/html/2402.12030v1#S3.SS3)：各自切同一教师文本，在可比的序号范围对模型各自前向，补零的是词表轴尺寸，再分别降序比较概率形状。即使两个向量排序后完全相同，最大的概率也可能对应不同 token，且同序号的文本前缀可能不同；它是辅助目标，不做事件投影，也不断言共同 token 对齐。Llama→OPT-350M SQuAD F1 70.78→72.97，但 FairytaleQA BERTScore 33.78→33.03，对照同 teacher 文本；需要 teacher 分布访问、两次 tokenize、排序和学生训练。**写前通过**：放在精确事件投影与 sequence-level 取舍之后，增一窄段明确“不映射事件时，能约束分布形状，不传同一事件概率”，保标签交叉熵、完整配方/文本对照及退路。不改章节的精确 byte 投影条件或声称黑盒文本足够。

## 七项已覆盖，不新增书写

| 材料 | 实际复核与当前章节 |
| --- | --- |
| Conformal Factuality（深入） | [v1 §§3–5.1/Theorem 4.1、§6.1.3/Fig. 4、Limitation](https://arxiv.org/html/2402.10978v1#S4)固定响应用弱化函数和 sound 的蕴含集合，校准通过阈值使**完整保留输出被参考蕴含**的概率有边际保证；需校准与测试可交换，嵌套与 sound（有效参考集合只含真实蕴含者）分开，不能变成逐题、逐组、各原 claim 或开放世界真值。三个数据集前 50 个实例由作者标 GPT-4 回答，主观/Factual 与未证/False 的分组是这个题的评价协议；Fig. 4 质量/删减曲线和 MATH 未完成解反例否定“校准就能保有用性”。[Ch66 请求级秩校准](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-raw-score-到可定位可校准的-claim-sensor)已有请求级边际风险、嵌套删减与再生成失效；[回答或拒答](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同)已有事实分母与退路。这个早期具体布尔通过事件留日报，不重复书写。 |
| Self-Judge | [§§3–5/Table 1](https://arxiv.org/html/2402.11253v1#S3)：同源初始化不等于同一优化时钟，现策略采两答，冻 reference 负责比较、换序及 DPO 参考；推理共享模型也仍多次调用。HH-Helpful、UltraFeedback 与 GPT-4 型评审不相当于等预算独立人评。[Ch34](../../../../../books/part-04-training-system/34-dpo.md#多轮-dpo-的-reference-需要保留-policy-lineage)已有 policy、reference、数据谱系、重验；不新增。 |
| OneBit | [§3–4/Table 2](https://arxiv.org/html/2402.11295v1#S4)的模型保留两个 FP16 scale 和 Normalization，SVID/蒸馏使 OPT-1.3B WikiText2 25.42 优于测试中的某些低比特对照但不及 FP16 14.63；训练 50 epoch 按 2,048 token 取段，须单计。低位权重字节不代低位激活或全引擎效率。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)已有覆盖。 |
| LoRA-Flow | [§3 式 5–6、Tables 1/3](https://arxiv.org/html/2402.11455v1#S3)对已有增量输出加权，非 A/B 因子相加；门控含 bias 并不一定非负。MGSM 同模型和每任务训练样本数的 Hub/Flow 均值 28.7/37.6，不隔离单变量；西语 module 42.4 反过 layer 42.0。训练、分支驻留及执行都收成本。[Ch30](../../../../../books/part-04-training-system/30-lora.md#从静态-adapter-到输入相关容量与专家)覆盖输入相关、不可固定 merge 及运行费用。 |
| BGE Landmark Embedding | [§3.2、Tables 2–4](https://arxiv.org/html/2402.11573v1#S3)先跨句读再编码句标记，索引句和实际交付前邻文本分开。LongBench 2,190 token 同表，Llama 2 4K 的 30.4→32.5，ChatGPT 16K 的平均 40.1→42.1 而 MuSiQue 31.1→29.5；encoder/数据不同不能单因归功。Ch76 按局部索引、原文读取与单独事实权威分账，已覆盖。 |
| WKVQuant | [§3、Tables 3/6/7](https://arxiv.org/html/2402.12065v1#S4.T7)：过去 KV 才过低精度路径、当前先按计算精度用，二维分组另付统计/解码。五项长文 FP16 34.69、WKV 34.48，CRR 的同支 TriviaQA 84.60→84.11；4.3→3.5 GB 是 LLMViewer、batch 1、2048，不作为端到端基准。Ch45 已覆盖历史低精/当前高精的缓存边界。 |
| MARS | [§3、Tables 1/3](https://arxiv.org/html/2402.11756v1#S4)的重要性模型权重和等权概率评分不是事实检验；闭卷 TriviaQA 的 Llama2-7B 单回答 70.18→75.06 AUROC，语义熵的多样本不能按同费并报，反例权重设计 .6992（69.92）。只采非临床问答；AUC 排序不等校准概率，也不能代独立真值。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-raw-score-到可定位可校准的-claim-sensor)已有局部信号与实际决定区分。 |

两个书稿位置仅通过写前；实际修改后必须另核。其余线索和 §2 覆盖不在本批。
