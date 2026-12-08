# W14 Books PRE 交接

## Ch61 / KServe

- 唯一 owner：`PLATFORM-KSERVE`，[Ch61 · Control Plane 与 Data Plane](../../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) 的共享预热缓存段，放在解释 `#4398` 节点组之前。邻接的 readiness 仍应独立解释 revision、挂载/物化、实际可读和模型质量。不要在 Ch53 重复。
- 依据：[rc1 的裸前缀](https://github.com/kserve/kserve/blob/v0.15.0-rc1/pkg/apis/serving/v1beta1/inference_service_defaults.go#L454-L494)，[固定 v0.15.0 函数](https://github.com/kserve/kserve/blob/v0.15.0/pkg/apis/serving/v1alpha1/local_model_cache_types.go#L67-L82)与[回归用例](https://github.com/kserve/kserve/blob/v0.15.0/pkg/apis/serving/v1alpha1/local_model_cache_types_test.go)，以及 [#4326](https://github.com/kserve/kserve/pull/4326.patch) 从中间 exact-only 到最终保留真子路径的差异。只是缓存身份判据，不是任意 URI 写法正则化、授权校验、租户隔离或端到端加速证明。

建议逐字正文（第一处 KServe 版本可附固定 helper 链接）：

> 共享卷先要匹配正确的源资产。KServe v0.15.0 把 rc1 的裸字符串前缀改成路径边界判断：双方各去掉一个尾斜杠后，只接受相同 URI 或由 `/` 分隔的子路径，不会把相邻名称当成同一源。匹配只决定能否引用该缓存；实际挂载和制品版本仍须独立核验。

状态：主执行者独立 PRE 已通过并单章授权。作者已写一段及一条 Review note，实际位于 Ch61 第 67、224 行；写后顺读第 63–90、219–228 行，原 W18 两侧文字与 readiness 逐层就绪保持不变。章节 `git diff --check` 通过；未自行签 POST。

## Ch29 / EAST

唯一 owner：`TRAIN-SFT`，[从固定 Mask 到有条件的监督分配](../../../../../books/part-04-training-system/29-sft.md#从固定-mask-到有条件的监督分配)。既有本节主要分配 token 级监督，邻近章节区分自产答案与可信验证；差额是整条 **问题** 的结果分布用于重分配原 loss，并给出“高错率、低离散熵”的反侧。[v1 §3、§4、附录 B](https://arxiv.org/html/2503.23913v1) 不支持把低熵当真值、把生成次数省略为零费用或将敏感的指数选择写为默认。

> 分配监督不一定要改 token mask，也可以改每道题在原损失里的权重。[EAST 的有限对照](https://arxiv.org/html/2503.23913v1#S3)先对同题多次生成，再按最终答案分簇；许多不同答案和反复答成同一个错答案的失误率都可能很高，离散熵却不同。用它调整样本权重，不是给答案验真，正负样本仍对照已知答案。候选生成、分簇和权重选择均有成本，部分评价未改善；部署决策仍须与原均匀分配在相同预算下比较。

主执行者独立 PRE 后单章授权；实际正文 Ch29 第 494 行，Review note 第 2230 行。作者回读导语、实际正文、紧邻原 history/位置论证与注记，核 SFT 正确轨迹、DPO 正反及按题熵不替真值；不采用零熵或指数默认。未自行签 POST。

## Ch35 / AdaMMS

唯一 owner：`TRAIN-CHECKPOINT`，[参数坐标决定能否平均，冲突代理决定怎样提名](../../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名)。建议紧接该节开头的“先检查坐标，再讨论增量”，保留后文的端点等价变换作为另一种设计。差额是**不把模型臆造为等价**的单向参数映射后，用相邻插值候选的改答率提名，不把代理当独立评测。

> 异构模型也可以先固定交付架构，只在确有对应的参数上试作插值，未找到对应的部分保留目标模型。[AdaMMS 首版](https://arxiv.org/html/2503.23733v1#S3)用少量无标签输入比较相邻插值系数的回答，提名较少变动的候选；不变也可能是共同错答。由于搜索可复用测试输入，不能把结果当独立验收。目标架构的选择和模型间的能力差距均会改变结果，部分 OCR 或读图文字指标仍低于原模型。映射与多候选推理均计费；再用另留的数据验新旧能力，或保留原已通过的模型。

主执行者独立 PRE 后单章授权；实际正文 Ch35 第 572 行，Review note 第 775 行。作者回读参数坐标原导语、实际正文、紧邻未改的 dual matching 与注记。主执行者实际审阅后要求首句明确“部分模块有可核对的共同预训练来源，但其余结构不同”，已只改首句并回读；后文、来源注与 W11 的异步保存已有覆盖不变。等该首句独立确认，不自签 POST。

## Ch23 / Web-SSL

`MULTIMODAL-REPRESENTATION`，[表示生产者的目标与来源](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) 的邻接处。建议在书只保受控比较与监督责任，不搬全表：

> 比较视觉自监督和图文监督时，要先固定训练图片来源，再看下游读出的差异。[Web-SSL 的对照](https://arxiv.org/html/2504.01017v1#S3)用同一 MetaCLIP 图像池和相同视觉模型规模训练两种编码器，再用相同的视觉问答适配流程比较；纯视觉预训可以追上部分读出，但并不自带零样本图像分类接口。训练图像本身可能含文字，筛选图表和文档也会改变视觉训练人口与一般问题表现。因此要分报预训目标、图像内容、下游文字适配和完整预算；相同图像来源不是相同训练 FLOPs。

## Ch45 / Trimmed Llama

`INFER-KV-CACHE`，[Multimodal KV 选择必须区分 Prefill key 统计与 Decode query 需求](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#multimodal-kv-选择必须区分-prefill-key-统计与-decode-query-需求)，放在区分预测与实际保留的前两段之后。不是把近似策略新增为默认。

> 视觉 cross-attention 还有一种介于裁输入和淘汰已有 KV 之间的做法：先完整执行首个跨模态层，按本请求各 head 的得分选择条目并取并集，再让后续跨模态层只为保留条目生成和读取 KV。[Trimmed Llama 的对照](https://arxiv.org/html/2504.00557v1#S3)中每 head 的比例并不等于去重后的保留率，部分任务仍退。先付首层全量读取和索引，再分别验实际驻留、原任务质量与完整请求耗时；早层得分不替未来 query 作保证。

## Ch24 / FreSca

`MULTIMODAL-GENERATIVE-PARADIGMS`，[DDPM：从可采样的加噪过程得到训练目标](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) 的有限区间 CFG 后。只补与时间区间不同的调制接口，不另设小节。

> 除了选择在哪些步加强引导，还可以在同一步选择怎样放大预测差。[FreSca](https://arxiv.org/html/2504.02154v1#S3.SS4)把条件与空条件预测的差分到高、低两个频带，各自加权后再还原；两带使用相同强度就回到普通整体缩放。频带不是语义分区，编辑命中提高时其他质量评分仍可能退；要保原单倍数对照并计入变换和调参开销。

主执行者实查并独立通过三处 PRE 后分别窄授权。实际 Ch23 第 92 行与短注第 5257 行，落在 owner 导语之后；Ch45 第 890 行与短注第 2392 行，落在原两段与 OmniMem 之间，以投影前特征为裁剪对象；Ch24 第 592 行与短注第 5694 行，落在 SIMS 之后和原反侧之前，未改 W13 CFG-Zero*／前置段及原末尾注。逐处作者回读，主执行者已读实际及两侧并通过这三处写后。语音 SIMS 只作 Ch7 已有 base 与追加计算分账的实例。
