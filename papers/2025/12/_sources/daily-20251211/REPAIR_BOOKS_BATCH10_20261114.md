# Three complete Ch5 proposals

Not SAVE/POST. R66/R68/R73 confirmed threegaps. Writer actualCh5 prototypegraph comparison/fullNASKshoulder, compositional/invariance/STAR, EB-GNN/PN-GNN/fullmetricmatching shoulders read; Ch4/6 opening handoffs currentread andbackground/writing valid. Adopted originalnecessarydomains validreused; only08854P7 alreadyR42necessarytheory, not allproof. Owner WORLDVIEW-REPRESENTATION. SAME sole fullPRE thenonsiteSAVE/selfread/samePOST.

## AN. 08798 graph-to-table prior

Insert after fullprototypegraph comparison/standalone SF-2025-ARXIV-2511-03068 marker, before `图输入也可不先寻找一份保边对应`.

图任务也可以不先训练graph encoder，而把已知结构变成另一类预训练模型可读的行：节点属性、局部/全局结构量、位置编码和可选邻域平滑组成tabular features，再用训练节点及标签作context，读取合成预训练的tabular prior。[TabPFN-GN的受限分支](https://arxiv.org/html/2512.08798v1#S3)换了表示producer与consumer，不是消除图结构或全部训练；完整已知邻接提供transductive支持，不能当未见新图的归纳能力，输出被称posterior也不自带校准保证。

所测同配/异配图有不同收益与反侧，未调GNN和有限调优对照亦须区分。结构/谱计算、SVD/特征搜索、标签context和推理全部计费，class数/backend限制与完整成本未披不补；较小任务无需梯度，不代表所有图可直接迁移。Schema、邻接可见性或预算失配时，保原结构特征、已验GNN/专用读出与持出验证，不由训练free名称批准无标签、无先验或普遍更优。<!-- source-family:SF-2025-ARXIV-2512-08798 -->

Own note:

- `SF-2025-ARXIV-2512-08798` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1 §3–5/A3/E2必要与soleR49/R66复用；仅known graph→rows→tabular prior/label context gap深入。保transductive/featuresearch/classbackend上限及各图反侧/全费，不授新图归纳/校准/完整无训练；未核实现/复现。PRE/SAVE/POST据实际。

## AO. 08854 compositional inverse

Insert after complete compositional usefulness paragraph, before `不变性还可以从增强怎样筛选频率来分析`.

可组合的生成规则，也不一定能由同样简单的逆向encoder表达。若世界由可识别的diffeomorphic decoder产生，并对它施加指定低交互函数类约束，等维逆映射的链式Hessian关系会把额外条件传给encoder；直接将同一“简单”结构施给两侧并非等价。[受限compositional perception分析](https://arxiv.org/html/2512.08854v1#S3)说明了这种不对称，但结论依赖给定世界类、维数和函数闭包；高维局部ambient导数自由不等数据流形tangent上无约束，要求加法/表达或坐标投影闭包也不由任意固定宽度网络满足。它不是所有非生成encoder不可能泛化的定理，未独立闭合的全局patching/打印证明不在此采用。

替代分支可先约束decoder，再以搜索反演、将搜索结果replay给amortized encoder，把预算在逐样本搜索与预训练之间移动；软attention罚项却不认证decoder真正属于假设世界类。PUG-Object上直接encoder已有很强反例表现，最佳OOD配置选择、不同搜索/训练预算和不能replay的切片须保留。全部decoder/encoder训练、配置选择、反演与replay均付费。世界假设、搜索或迁移质量不合时，保普通监督encoder、独立表示/decoder与持出检查，不由条件性逆映射分析批准通用encoder无能或免费组合泛化。<!-- source-family:SF-2025-ARXIV-2512-08854 -->

Own note:

- `SF-2025-ARXIV-2512-08854` — Daily2025-12-11补Dec10，3+1+3=7，exact-v1必要main/A1.1/A1.2/A2及soleR42/R68有效复用；仅受限decoder类-vinverse约束及search/replay预算gap深入。保diffeomorphism/维度/closure/tangent、PUG-Object/OOD选参/soft约束与全费，不采A25打印/全局patching完整保证，不扩所有encoder不可能；未核代码/复现。PRE/SAVE/POST据实际。

## AP. 08483 relational task representation

Insert after fullPN-GNN paragraph/standalone SF-2025-ARXIV-2511-07994 marker, before `从有限样本估计几何`.

结构化表示还可以按任务从关系表组合，而不只在固定图上扩大邻域：用schema/PKFK形成task graph，以共享tuple编码、表间message passing和任务fusion构造当前表示，再交task head预测。[NeurIDA的受限分支](https://arxiv.org/html/2512.08483v1#S3)将base/shared资产与新任务消费者分开，不因外层由自然语言agent选择配置，就获得新query免训练或自动因果分析。相关表提供额外信息，也不能把全部增益归给架构；attention重校准不认证根因，ZCP与历史EMA的不同量纲未闭时不授可靠自动dispatch。

Schema、时间split、tuple/table身份、预训练与任务更新集合、fusion/head须共同保存，并分验信息支持与组合质量。额外SQL/关联扫描、profile/LLM、超参搜索、训练和embedding均付费，排embedding的参数量或局部推理倍率不是完整工作流成本。关系、dispatcher或净质量失配时，保可信schema、静态已验模型/显式query与独立任务核验，不由可组合名称批准任意新表迁移、全任务净速和统计因果真值。<!-- source-family:SF-2025-ARXIV-2512-08483 -->

Own note:

- `SF-2025-ARXIV-2512-08483` — Daily2025-12-11补Dec10，2+2+2=6，exact-v1 S3/S4/S5必要与soleR46/R73复用；仅schema/PKFK→sharedtuple/table消息/taskfusion→head gap深入。保relatedtable额外支持、ZCP/EMA未校准/attention非根因与SQL/LLM/训练全费，不授新query免训练/因果分析；未核实现/复现。PRE/SAVE/POST据实际。
