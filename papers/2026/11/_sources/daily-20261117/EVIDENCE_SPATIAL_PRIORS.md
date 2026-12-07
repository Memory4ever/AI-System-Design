# 2611.18123v1 — likelihood, spatial controls and prior consumption

Evaluating Language Models as Spatial Priors for Object-Goal Navigation；exact https://arxiv.org/html/2611.18123v1 / RAW_html_18123.gz，Mon16资格既有。2+1+2=5。布局likelihood被当空间先验质量→同距离/同字段几何与文本控制、固定排序搜索下generated-vrealprior差额→语言分数、坐标一致性与实际先验消费应分验。实际§3/4完整、5.3/6.1完整、7.1–4/9；§4.1.2–3和7.1–2截断后重取完整。未采§5.1整体roomtype回归/6.2–4所有schema/全附件/代码/像素或复现。

CubiCasa2848kitchen/4258bathroom建筑图fixture，ScanNet4roomtype地面18类/覆盖.81–.96，真实与生成closedvocab；door向南偏左canonical/mirrorloglikelihood平均，JSON2decimal固定fieldorder。BF16/eager Qwen3.5-27B/Gemma4-31B，单请求echo logprobs不quantKV；generationT1/fullsample/200layout-pertype不等多训练seed。原文声称fixeddecimal不随值变tokens未逐token复算，不据其授完全消除numeralconfound。

§4matching geometry/text：real-vpile/detach/swap不是纯几何，detach保wall_contact旧字段，95%+声明矛盾。Claimonly不移动却可pairacc.83–.87；Dropfieldbathroom.669/.581，kitchen.875/.849。同.1m切向/法向改同coordinatepair kitchen outwardgap.181/.188，isolated.251/.262支持有限几何敏感，bathroom近0/尺度依赖，不说几何全无。Moveinto保持wallclaim仍高，不唯一解释字段矛盾。顺序lexsort不移动却改likelihood可大于detach。ScanNetpile Qwenoffice.029/living.088说明不泛fixture到movable；数值重复仅竞争解释非唯一内因。

§4.3same-distance wrong/same-neighbor，CubiCasa效应.012/.013小，ScanNetCI跨0不是等效/永无关系；none比较只506/66room不能拿整Wrong列直接相减。§5.3bedroom三pair+reverse：observeddesk→chair斜率.694/.817、bed→nightstand.794/.915，bed→chair控制负、reverse近0，保模型存在条件化关系能力反证。不同room/conditionalprior search未测，不能用无观察marginal失败否其全条件能力。

§6.1snap-vdistance-matchedrandom/otherwall有限：snap恢复大部分likelihood但original仍更高，坐标种类/重复与墙关系都参与，不仅numeric重复。自身sample原本更likely，编辑降低不可全归重复；generated-vreal粗化.25m后Qwen差大缩/Gemma仍有，不使用raw差证明空间真值。未展开全部坐标生成mechanism或适配recipe。

§7消费者是已知rectangle/door/goalcategory的16²格排序，成本开cell期望面积，不含机器人运动/遮挡/识别/roomchoice。保leave-one-room-out实测R与generated200直方图/U/W；room内episodes先平均再roombootstrap、paired共同defined人口。仅recordeddoor保189/240/146/95livingof221，真实R同scans可能继承scanregularity，未对完整wallsubset重跑search。不能纯归空间知识或生产nav因果。

M-A costQwen.425–.466/Gemma.433–.487 vsU.502，小但每pairedCI排0；R.209–.347更好。不是LLM完全无价值/永不能导航；wallwording往墙改放置并未有可辨净益，多数更坏，W.15m也坏。pooledroom/categoryablation改变samplecount/smoothing，不能只把变化归semanticcondition。Qwen52.2%/Gemma73.1%目标在zero-support；Gemma重复位置少support，equalcount仍31vsQwen65/R51cell，非仅样本数。

§7.3spatialGaussian.5/1/2全部报告：smoothing改善outside-support却损inside，mixuniform单调保持rank不救zero-support次序；sameσ下R总更好，best-pertype为描述oracle不部署调参承诺。§7.4uniformregionprior identity advantage=(p−c)/2只randomtiedcells，非任意非均匀hist bound，bandwidth换p同时换area。§9仅2模型/4房间/固定英语JSON/矩形2D/部分scan，不能推广语言模型皆无空间知识。

拟仅报告：保留有限序列化混杂控制、边际prior的排序proxy与conditional-positive反证；没有测试闭环navconsumer/路径费用，真实R还继承同scan分布，不将该配置的wall阈值、smoothing或roomtype诊断升成长期机器人配方。不是因小样本/负结果排除，也不声称Ch26已有本篇全部受控审计；不为搬泛“score不等效果”造Books差额。标准5必要支持与关键反证已足，不再全附件搜可写贡献。
