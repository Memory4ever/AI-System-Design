# 2611.18417v1 — CoPre-MoE

CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning；exact https://arxiv.org/html/2611.18417v1 / RAW_html_18417.gz，Mon16资格既有。2+2+2=6：逐task增expert压冗余但丢历史输入匹配→activation-summary选择merge/固定genericoperators保多sourcekeys+private共享basis/core→重审压缩后的算子身份与历史检索。actual§4–5完整/T1–5/图caption文字；未像素/代码/复现，表内科学问答仅general continuallearning aggregate，不采用领域解题。

冻结LLaVA1.5-7B vision/LM/projector，每task4rank4专家训练attention+FFN 1–31层；boundary前浅层query取一次后复用所有生成token，非pertoken动态变化。cos(q*attention,key)/tau，历史keys/attention冻结，新pair加normalizeddot平方penalty，仅代理orthogonal不保真实q条件logit无干扰；无testtasklabel但训练taskboundaries和视觉/文本taskcentroids已知。

Generic4slot，每boundary选2incoming/distinctslots，用按sequence内token平均再routeweight累积**diagonal secondmoment**近似输出扰动；coordinateweightedmerge再SVD回rank4/QR小matrix。Eq8“optimal”只对所用diagonal代理，不把忽略crosscovariance当实际全输出最优；unweightedSVD再截断也不保最优weightederror。Historycount N放目标，untouchedslots零，所有incoming/sourcemerge变动带支持人口，不给跨taskquality保证。sourcepair集合append，logmeanexp带除count避免纯数量偏置，不等全部旧路由分布精确保持。fixedoperatorpool不等allmetadata常数存储。

Private所有旧approx与新未merge专家合做QR/scatter高能basis；各component先Frobnorm归一选basis，core用原幅度H投影，R16>单expert4；不是每task互相正交privatebasis。原factors被丢，下一boundary再次压已有approx，误差可累积无旧真值重建。privatecomponent/core和keys数量随task增长，只有sharedbasis/genericcap固定；不采无限task常数空间。core先混合再UV一次应用的线性代数成立，但genericpool所有slot仍softmixture/全privatekeyscores和cores成本，非稀疏TopK免全部开销。genericfrozenbranch在后task训练也参与forward；backbonefreeze不等oldtaskbehavior不变。

BF16/ZeRO2/cosine一epoch/lr1e-4/global48/RTX4090，M4r4s2G4R16与lambdaorth1 heldoutUCIT选；单一基座，6/8task标准顺序+3permutations非seedCI/无限depth证书。T1aggregate73.93 vsSAME67.12，Flickr57.39<S EFE57.92；T2GQA61.13<SAME61.70、OCR64.12<SEFE66.25。BWT−.10/+ .02与permutations−.10到1.70不证每task零遗忘，acquisitionstrength还变。tSNE仅可视化非因果语义解耦验证。

T3dynamic去掉72.42/BWT−.52；merge改equalmean72.77/BWT−.02 **retention比full−.10更好**；multi-key改均值72.95/−.45。支持有限组件对照，不授全metric全部必要/optimalroute。orth过大有退，rank>16收益波动但storage升；未给全部像素精确值不补。

T5同硬件报告78.12M vs246.69M/73.29M，较MoELoRA68.3%少但**多于SAME**，train8.15h vs11.68/10.42；lat326.13ms/sample vs583.91/404.99、17.34tok/s vs10.25/14.30。未披露latency严格prompt/output长度/batch/timing范围、是否全部boundarysearch/SVD统计费用纳入，不能给通用净速/全费公平控制；“Trainable”存量/累计/峰值口径不混成全部模型参数，frozen7B常驻照费。所有新专家预训练、历史summary/keys/cores、选择搜索/QR/SVD、验证与服务费均计，不拿最终compressedparameter当训练峰值。Books具体owner待核，不预I/NC/Only。
## Ch21具体差额/窄PRE

实际读Ch21 360–398完整共享/层绑/误差传播/ModernALBERT静态merge至codebook交接，Ch30 569–590完整adapter检索。现书共享/静态合并与输入路由分开讲，但未承载多原始检索条件→一压缩operator槽：压缩执行payload不平均掉历史匹配。核心拟Ch21 ModernALBERT完整段后/codebook前一段+note，privatebasis压缩不另搬Ch30第二owner。

> 合并执行算子时，也未必应把它曾服务的输入条件平均成一个条件：可先用历史activation摘要提出功能相近的低秩expert合并，将结果压回既定rank，却给合并槽保留各来源的检索key，再把这些匹配分数聚成该槽的路由权重。[一条持续适配分支](https://arxiv.org/html/2611.18417v1#S4)由此把固定generic算子池、增长的条件集合与未合并的private分量分开；private共享投影可先混小core再执行，但不使所有metadata、core数量或历史误差保持常数。Activation对角二阶摘要只近似功能损失，低秩截断与下一次对既有近似再压缩仍可能累积失真；冻结旧key也不保归一化后的旧行为不变，多key比均值key的有限retention对照须与独立新旧任务质量一起验收。应共同绑定来源key集合、摘要人口、合并/投影版本和router；保存摘要、全部新专家训练、搜索/分解与服务回归都付费。匹配、历史质量或总预算失配时，保未合并专家、较窄共享及显式任务选择，不由小parameter总数、tSNE分群或近零平均BWT批准通用无遗忘和净加速。<!-- source-family:SF-2026-ARXIV-2611-18417 -->

本人note拟：`SF-2026-ARXIV-2611-18417` — Daily2026-11-17；exact-v1§4–5/T1–5必要，2+2+2=6，仅多来源检索条件与压缩genericoperator分责差额深入。保diagonalmoment非全最优、重复近似/keys与privatecore增长、orth非行为保持、同硬件长度/总费未闭及组件/逐task反侧，不采代码/像素/复现。PRE/SAVE/POST依真实后到层，不预I。
