# 2611.18482v1 — MMFlash

MMFlash: Faster Speculative Decoding for Vision-Language Models；exact https://arxiv.org/html/2611.18482v1 / RAW_html_18482.gz，Mon16资格既有。2+2+2=6：同多模态数据CE仍在image-sensitive token截断→target含/去image的条件分布KL离线诊断+targetentropy/draftmiss/survival权重，video另稀疏→重审训练credit来源与服务上下文支持。actual§4–6/T1–7完整、C1/D1–3/E1/T8–9必要；未A/B额外diagnostic图像素/E全表/源码复现。只multimodalspeculative计算接口，STEM表作一般decode测量不采用领域求解结论。

target在**相同generatedprefix**含/去image两次nextdistribution KL是功能imagecondition敏感性，不证明正确视觉grounding/图像本身真值或去image在distribution内。Qwen4B两drafter官方textonlyvs本训900kmultimodal，按targetKLquartile acceptance46vs22%/Q4firstreject44vsQ17%是关联，不能视觉缺失唯一因果；block首token条件和tokenquartile不同。Teacher分布两个forward+score存储本来付费，不采“precomputed所以无成本”。

训练corpus全token KLrank/经验CDF到[0,1]受ties/混合人口，乘exp(−targetentropy)是confidentcounterfactualproxy，不使token必可预测/目标正确。Dynamicmiss(1−sgqk)、prefixsurvival∏((1−λ)sgqi+λ)、α1λ.5和CE同targetgreedytoken，q是teacherforced训练token概率并非实际onpolicyprefix联合接受概率，平滑防单miss完全零梯度但远后位仍可很小。三个因素合改相对DFlash，只读到combined控制，没有分别isolateg/entropy/b/miss消融，不归全部收益某单门，更非exactacceptlaw。Verifier仍原targetowner，不从训练loss签lossless实现。

训练1M选900k总seq≤4096/response≥32，改37%prompt让reasonlonger，answerformat替换子集median3→130/短≤8从12.5→1%；不是原真实短答分布完整覆盖。Same重写/再生成data给EAGLE3/DFlash/MMFlash是关键对照，官方DFlash-z6层8tap/textonly配方未知vs本训5layer5tap不同，不用official差全归loss。Block16/anchors512/batch2/6epoch/lr6e-4coswarm4%/8H100，online每step跑target并传hidden避免offline几十TB，但非teacherfree。额外KL/entropy/teacherregenerate/过滤/900k×6和videoFT3epoch2k都计费。

InferenceH200single/SGLang/noThinking/topP.95/topK20/T0/T1/max4096，mainconcurrency1/各bench同200random；7imageavg477ctx，video3bench39.8–42.3kctx。precision/SGLangversion/输出length实际分布/独立seedCI必要材料未披露不补。MainT0MMFlash3.00–3.05×baseline比sameDFlash6.7–10.9%增，但不是3×都由本篇新增；T1增较小。只decode吞吐/acceptance，没报全imageprefill/TTFT/p99/SLO或新答案accuracy独立验收，不把“lossless框架”当本系统已验证法。

Videoattention诊断60questions：last256占.8%ctx读50.1%，远frames占>96%仍读46%，不等远帧无信息。512window imageaccept退/video升只是该diagnostic；部署pattern保4sink/stride32visual/alltext/local256，与纯window不同。Main先sparsewithouttrain再2kvideoFT；方法“训练/推理samepattern”只适配分支，不能逆称所有sparsealone训练一致。Video9B VideoMME sparse3.42accept>3.28但2.21× **低于**dense2.27×，τ不代净速。Finetune提高vs原MMFlash但额外data/预算，不唯一稀疏因果/真实信息保持。

Serving6taskc1–32有收益但缩，9BMMStarc32 1.14×/vLLM1.17×；固定concurrencythroughput不是真实arrival/SLO，某表“c16高于baselinec32全部6task”与Qwen9BMMStar2511>2462有限比较不能授全部负载。Drafter8layeraccept更大但CharXiv3.42<5layer3.46，5→8tapaccept升但net≤.01×且训练+19.9%；多结构不单调。vLLM/FlashAttention backend differentbaselinegain21–38%vsMM17–28%不固定SGLang倍率。所有teacher/hidden驻留/网络forward、完整draftverify和拒绝/KV/quality回归费，未CI不称稳健普遍优越。

## Ch48具体差额/窄PRE

actualCh48 571–601完整dynamiccredit/TVP/tree/supervision来源/FlashMap与onpolicychain。已有prefixsurvival/credit调节，不重造；新为固定prefix的target含/去模态counterfactual敏感性给训练effort附加输入轴。拟2605.18810bindingend后/TVP前单段+note，video稀疏只报告不复制Ch14。

> 多模态drafter的训练credit还可读取target对输入模态的敏感性，而不只看位置和draft自身confidence：固定文本与已生成前缀，分别有图/去图运行target，用两份下一token分布的差异提出需要图像条件的候选位置，再结合target是否已集中、draft尚未拟合和前缀存活代理分配额外CE权重。[受限VLM对照](https://arxiv.org/html/2611.18482v1#S4)显示这是一条训练支持轴，不证明高差异token就正确grounded，去图也可能改变输入支持；各门共同改变的收益不能唯一归某一项。离线双target评分与再生成、全部hidden/训练和draft–verify费用仍在，提前存分不使它免费；更大接受长度也可伴更慢起草。应绑定target/模态删减条件、同prefix、score人口与responseproducer/损失版本，并在最终模态任务及全负载预算下重验。敏感性、语义或完整收益失配时，保普通衰减CE/已验credit与target-only，不由图像KL、稀疏attention或局部decode倍率批准视觉真值、全请求无损与Serving SLO。<!-- source-family:SF-2026-ARXIV-2611-18482 -->

本人note拟：`SF-2026-ARXIV-2611-18482` — Daily2026-11-17；exactv1§4–6/C1/D1–3/E1必要，2+2+2=6，仅target固定prefix含/去模态敏感性→训练credit输入差额深入。保combined门非单项因果、target再生成/双评分全费、video稀疏accept升速退/同train支持与并发/层tap反侧，不冒源码/复现/目标真值或全服务SLO。PRE/SAVE/POST依真实后到层，不预I。
