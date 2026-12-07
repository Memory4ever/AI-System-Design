# 2611.17629v1 — standard necessary

Training-Free Acceleration of Multi-View 3D Transformers via Regime-Aware Attention Approximation，exact https://arxiv.org/html/2611.17629v1 / RAW_html_17629.gz；已核Mon16公开。2+2+2=6标准：不能从单head稀疏推整globalblock可稀疏；三种attention角色与保护referenceframe/组合校准的受控失效，改变从LLM/video移用稀疏/merge的选择。不是业务3D分数提高即准入。

实际完整读§3–6必要方法/主表/评价与反侧；未逐supp原始sequence/全部kernel或图像像素/源码复现。VGGTΩ releasedweights/bf16，24block每帧689token/17special，5registeronly块不改；1024randompatchqueries/head/block统计，七dataset/10,50,可行时200frame。Context高entropy不等后层frameattention可用；matching的每个query跨多frame收证据，anchoring是whole firstframe/坐标reference而非孤立sinktoken。移动中间frame到首位仍anchor首slot，只有限position控制非真实几何因果。有效keys9–83%、最重frame不超.63，不可普遍称稀疏。

三operator保持query：dense全部key，frame只帧内，merge非首frame meanpoolpatchkey/value并加logcount、首frame保全；均匀row理论exact不授一般row均值key exact。QK INT8+smoothing、PV FP8E4M3/64keyblockFP16accum再FP32；校准选4/15用16bitPV。Threshold在VGGTΩ singlelayer校准后设，是fit不是独立test；统计解释role不独立决定namedsetting。Wholeconfiguration worstcalibrationdataset验收，因为singlelayer收益不可加。5校准dataset仅ETH3D/NRGBD与eval数据集不交，其余仅sequence不交。Greedy49config，finalbeforeeval固定但后续3frame样本Fast仅2/3过、threshold0/3，后者unverified，不能叫uniformguarantee。Sensitivityonly posthoc也选相似层，10frame校准无法预言其100/200frame失败。

同RTX4070SUPER12GB/CUDA12.8/512×336 kitchen/fullforward含trunk-camera-denseheads，CUDAevents/2warmup/5–10runsmedian，非在线完整3D系统SLO。六evaldataset/10frame/三framesamplingseed，±是抽frameSD非训练独立或CI。Official50frame3605ms→exactengine2237→precision1734→Fast1616；2.23×相对official含1.61×engine，methodonly1.38×，200frame1.97×relativeexact。内存200frame9.7GiB/official90frame上限属engine，不归regimes。exactengine本身ETH3D差.86；Fast worstΔ.80±.17相对exact、相对official1.14，ETH3D50frame可损2.22，不用平均分掩反退。50frameworstΔAUC30也1.2非只3度budget无损。

随机layer/在matching移merge损19–85点、merge首frame单anchor损2.68、logcount收益.44在噪声边，支持局部保护/分角色不支持普遍unique最佳。QK更细不修PV损，uniformSage2/2++存在不同数据反侧；FP8线性层校准未通过，不能将低精度attention推广wholemodel。Publishedrivals为PyTorchport，GPA同Fast层/同engine近似打平，96GBBlackwell500frameGPA更好。VGGT1B/π3相同threshold损7.8/8.8、重搜也有质量反侧；“regime迁移”不等threshold/算法/预算无验证移用。

候选长期有限命题为layer的读取角色决定何种key近似可验、单head/单层敏感度不能批准完整schedule，明确模型/长度/校准人口与exactengine基线。全校准49配置/三样本检查、nativekernel开发、全部forward/显存与独立质量回归付费；不是免训练就免成本。same sole R50 Source通过。

Books实际比较：`MODEL-SELF-ATTENTION` Ch14 813–840完整改变算子/coreset/video因子/T3分支及860–890feature-vtoken/packed3D两肩已读；302–348sink/先验/no-op完整论证已读，13/15邻接职责见本章开头而非重写head知识。现论证有改变support/weightshape不保函数、转换/执行分账，但没有“跨frame证据的layer role不同→同一删key/merge算子适用不同→referenceframe不是单sink”的具体分工，不能泛精度校准签NC。拟T3完整段后、替换已训练算子标题前一窄段；不搬全VGGT架构/表格/engine与mixedprecision配方。

逐字PRE：

> 近似读取支集还要先看整层在做什么，而不由某个head很尖锐就推整层可删key。在多视图模型的一条[受限免训练对照](https://arxiv.org/html/2611.17629v1#S3)里，部分层汇聚广泛背景，部分层跨多帧寻找对应，另一些层把较多质量交给定义输出坐标的首帧；最后一种是整帧参照，不等同单个sink token。因而帧内读取、非参照帧的key/value合并与保留dense匹配是不同选择：邻近keys近似等权时可用带数量权重的汇聚，匹配证据分散时删帧会破坏对应，参照帧则需另验是否保完整。角色统计只提出候选，不认证阈值或组合误差；单层质量损失不能简单相加来预测组合质量，须按完整schedule在独立序列、不同长度与最差切片验收。校准样本、模型或长度变化仍会反退，较低精度的数值误差也须与改变support分开。统计/搜索、kernel与布局制备、全部forward和独立质量回归计费，exactengine优化带来的速度与内存收益不归给近似机制；角色、精度或净质量失配时，保全dense/成熟exact kernel与更窄近似，不由免训练、平均entropy或少量通过样本批准无损迁移和整系统加速。<!-- source-family:SF-2026-ARXIV-2611-17629 -->

本人note拟：`SF-2026-ARXIV-2611-17629` — Daily2026-11-17窗Nov16，exactv1§3–6/T1–5必要，2+2+2=6/same soleR50；仅layerrole-vsupport近似、wholeframeanchor与全schedule验收差额深入。保校准fit/2of3-v0of3、长frame/模型迁移/96GB反侧、exactengine与数值收益分账及全费，未全supp/像素/实现或复现；PRE/授位/SAVE/fullselfread/actualPOST只后到实际层。
