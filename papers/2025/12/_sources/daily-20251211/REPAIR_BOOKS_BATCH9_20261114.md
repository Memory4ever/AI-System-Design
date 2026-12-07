# Four complete representation proposals

Not SAVE/POST. R58/R60/R63/R66 exact gaps. Writer actuallyread currentCh23 trainableprompt anchor/negative dictionary, OD-PFA/shared-distribution shoulders, HMR3D/CAIRN/SS3D and acousticdictionary/TTA fullarguments; necessary evidence EVIDENCE unchanged and adopted domains reused. CurrentCh24/25 handoffs/background/writing valid. Allowner MULTIMODAL-REPRESENTATION. Same sole fullPRE, thenonsiteSAVE/fullselfread/samePOST.

## AJ. 08606 template calibration

Insert after fulltrainableprompt anchor paragraph inline SF-2025-ARXIV-2511-21188, before `负参考也可以从文字词典提出`.

模板与类别读出还可以先在训练图像人口中分开校准：为不含类别名的template建立相对于这些图像的softmax分布，以趋近均匀的目标预初始化，再进行few-shot适配。[受限Template Correction](https://arxiv.org/html/2512.08606v1#S3)改变的是预训练后读口的regularizer，不是精确拆出全部模板语义；由模型生成并按类别相似挑选的“empty”短语也未被证明语义中性。图像人口、候选/筛选、温度和全参预初始化须连同后续LoRA/分类目标一起保存。

局部heldout类准确率有改善，也有切片反退；额外预初始化与空文字前向未和普通LoRA全预算配平，相关系数的打印符号冲突更不能支撑唯一causal bias解释。全部候选生成、两阶段训练与独立类/域回归均计费。模板、校准人口或原能力失配时，保可信类名/固定prompt、普通适配与独立评价，不由更均匀训练分布批准语义中性、人口公平或全部偏差已消除。<!-- source-family:SF-2025-ARXIV-2512-08606 -->

Own note:

- `SF-2025-ARXIV-2512-08606` — Daily2025-12-11补Dec10，3+1+2=6，exact-v1定义/校准/实验/必要C与soleR38/R58复用；仅empty-template对训练图像softmax预初始化→fewshot consumer gap深入。保非精确分解/非中性、符号冲突/额外全参预算与负侧，不采公平或全bias消除；未核实现/复现。PRE/SAVE/POST据实际。

## AK. 08071 CAMO

Insert after OD-PFA fullparagraph/standalone SF-2025-ARXIV-2511-22463, before `共享与私有表示还可以交付为条件分布`.

跨域混合还应决定发生在哪份表示中：先对齐多模态共享latent，再在其中Mixup，并让domain adversary和模态专有heads分别约束域线索与任务读出。[CAMO的受限分支](https://arxiv.org/html/2512.08071v1#S3)把混合支持与监督消费者分开，不由一张因果图取得真实可识别因素；其signed cosine最小值可到−1，不能按名字解释成正交或完成共享/专有解耦。共享映射、Mixup人口、各head与loss/梯度边界须共同绑定。

有限leave-one-event-out结果不授任意域不变，人工构造的负类/域关系和不同预训baseline也限制归因；GradCAM不补因果证明。全部编码、对齐/对抗训练、选参与原新域回归均计费。域构造、模态支持或净质量失配时，保原feature、较弱对齐/晚融合与独立持出，不由domain-generalized名称批准可因果分离或所有未见事件可靠。<!-- source-family:SF-2025-ARXIV-2512-08071 -->

Own note:

- `SF-2025-ARXIV-2512-08071` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1必要与soleR46/R63复用；仅共享latent Mixup/domain adversary/专有head支持gap深入。保signedcos非正交、SCM未识别、DMD类域构造/不同先验与全费，不授causal disentanglement；未核实现/复现。PRE/SAVE/POST据实际。

## AL. 08135 CVP

Insert after HMR3D fullparagraph/standalone SF-2025-ARXIV-2511-22961, before `在把几何作为可消费状态之前`.

空间读口还可以同时保留问题条件的局部目标支持与allocentric全局位置：由target-affinity监督训练局部tokens，再将已知camera/depth/boxes下的场景量化成文字grid，共同交给语言consumer。[CVP的受限分支](https://arxiv.org/html/2512.08135v1#S3)不是只用层级summary替换patch，也不因网格可读就自动找到目标；类别/目标名称和几何仍是额外支持，量化还会丢失size、orientation与细粒度对应。原坐标、目标标签、局部token/grid及可见输入应配对保存。

空positive的训练定义尚未闭合，不补唯一执行规则；局部benchmark与ablation也不能认证所有空间关系，某些QA有反退。全部几何/框制备、视觉编码、affinity训练、语言适配与独立空间回归均付费。目标、grid或质量支持失配时，保原点云/视图、更完整几何与专用grounding，不由较高问答分批准自动3D定位、真实全场景状态或物理执行。<!-- source-family:SF-2025-ARXIV-2512-08135 -->

Own note:

- `SF-2025-ARXIV-2512-08135` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1必要与soleR31/R60复用；仅target-affinity局部tokens/allocentric全局grid读口gap深入。保camera/depth/boxes/目标名权限、量化/空positive未闭与QA反退/全费，不授自动grounding；未核实现/复现。PRE/SAVE/POST据实际。

## AM. 08040 sign translation/alignment

Insert after fullacousticembedding dictionary paragraph/standalone SF-2025-ARXIV-2511-09282, before `共享语音encoder还可以同时接受不同粒度的目标`.

视觉语言输入也可以先被压到词embedding坐标，而不只把图像patch接给语言模型：在手语视频的关键点、唇部和时序features上，用滑动Perceiver产生较短token序列，让文字翻译与字幕时间定位两个consumer共同读取。[受限sign接口](https://arxiv.org/html/2512.08040v1#S3)先用pseudo-gloss/词向量建立映射，再分阶段适配SLT与SSA；共享架构不等只有一个训练目标或没有外部标签。Window/stride、预估句界、lip/keypoint来源与两任务读出应共同保存。

目标句周围20秒/既有音频时序窗口，不具任意未知边界在线定位资格；digit-wise L1也不等跨进位时的整数时间误差。ASL/BSL局部迁移不代表从未见过该语言，翻译/对齐指标还可反向变化。全部视频/关键点/lip制备、多阶段训练、DTW与AR解码及独立对齐回归均计费。时序、词映射或语言支持失配时，保原视频、可信显式句界/转写与专用定位，不由少tokens或zero-shot名称批准无损手语语义和全链净速。<!-- source-family:SF-2025-ARXIV-2512-08040 -->

Own note:

- `SF-2025-ARXIV-2512-08040` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1 §3/4必要与soleR30/R66复用；仅sliding Perceiver→wordembedding→SLT/SSA双consumer gap深入。保20秒/句界、digit-L1反例、pseudo-gloss阶段/ASL权限与全费，不采任意在线对齐；未核实现/复现。PRE/SAVE/POST据实际。
