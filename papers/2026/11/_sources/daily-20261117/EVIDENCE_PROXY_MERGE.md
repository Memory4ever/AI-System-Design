# 2611.17728v1 — standard necessary

A Spectral Framework for Universal Proxy Regularization in Model Merging，exact https://arxiv.org/html/2611.17728v1 / RAW_html_17728.gz；Mon16已核。2+2+2=6标准：替不可见peerdata的proxy何时覆盖task梯度，且JVP/Fisher/outputdrift在线性与非线性下不等价，形成受限可行性/资源边界，不以一般modelmerge提分入。

实际III–VII/VIII必要、XI-A/XI-C完整评价/谱估计，未全IX/X/XII证明/各逐task表/实现或复现。一次IVC–V输出轻截断O说明后已由VD完整cost恢复；不冒所有附件。J(x)定义在baseθ0的rawimageembedding或LLM最后nonpaddinghidden，并非直接logits/答案风险，parameterinterference是固定Jacobian二次能量而非task accuracy。Disentanglement理想含domain支持，不采其未独立核的完整iff/所有重叠task数学保证。

A_P⪯αA_Q+βI是全方向PSD而非逐特征值比较，不需共同eigenbasis；β盲方向、需μ>0ridge约束taskvector、λ>0。NTK/squaredtask globalmin推interference≤[α/(4λμ)+β/μ²]||b||²，是能量上界不直接推出accuracy单调或所有unknowntasks覆盖。可取大β让界成立并可能无用，“universal”不是免费识别良好proxy。实验α在targettrain+test无label1024sample和fixedρ1e5求generalized最大quotient，是本批后验diagnostic，不是无targetdata的deploy选择oracle/全parameter population证书；两randomstart收敛残差不普遍保最优。

J frozenbaseJacobian惩罚每步JVP/VJP；F exactGaussianlikelihood/精确curvature时才同A_Q，KFAC估计误差另付；O actualoutputdrift多forward/backward可缓存base输出。NTK三者同目标，nonlinearstandardtask本身还会改变J参考：E_J=0是相对J的differenceofmodechanges定义，不等J没有nonlinear误差。LocalC3/有界neighborhood/convextask等条件和ridge、E_F常数界不含显式αβ不等实际gap不受proxy；E_O上界随q不证明实际gap必monotone/精确ranking。默认weightdecay不是exactcenteredridge；explicitμablation单独保，μ1限制task所需方向/accuracy下降。γ1时J/F可大退，O也可差6.63pp，不采免tuning/全task无损。

八visiontask/三CLIPbackbones、commonγ0:.05:1 heldoutgrid、λ也选，ImageNet/COCO/synthetic/固定noise proxies，OracleUnion真peerdata是特权比较非同权限。同n128…1000控制只fixedseed，.7/1.8pp残差属该组；r-.98极端影响、去极端-.761仍非因果/跨任务预测证书。表III standardO139.3ms/3371MiB、J271.3/4140、F237.8/7514含prepare单列，precache/Base snapshot、proxy制备与调参、全train费另计；未有完整硬件型号/precision设定可核则ND，不作通用倍率。

LLM TRACE1/3B全文专家、Wiki256sequence，最后hiddenbasecachebf16CPU/Oauxpass无secondLLMonGPU；GLUE8B rank8 Q/V两因子都训/Wiki2048。MERGE gains有限，GLUEspecialist86.27/86.08低于standard87.30，merged改善不保单任务。OSRM用peerdata/curvature子集与schedule不同，controlledF非原TAK复现。1B100step O.862vsAdamW.649/15.89vs15.41GiB；8B SST2 effective64/proxybatch1 O3.938s vs2.461、peak14.57同，J7.021/16.73，非全train总费/服务速度。模型规模或任务数变不授同cost/可互换。

未采全bound推导/实现复现或生产保证。same sole R70标准通过。作者实际Ch30 1109–1148完整输出保持/TAK及两肩、1172–1194跨basecompatible与distillation交接读取。现书TAK先访问旧taskdata预估Gram，未有“改用不含peerlabel的共同proxy，覆盖与盲方向决定能保持多少”的具体替代支路；也未比较frozenJacobianquadratic与exactnonlineardrift两consumer，非把谱一词写新。拟`TRAIN-LORA` Ch30在完整TAK段后、“还有一条更窄的pre-merge…”前单段，不搬所有定理/三个实验榜表。

逐字PRE：

> 无法访问其他任务数据时，训练期的输出保持也可以转向一份共同proxy，而不假装已恢复那些任务的真实人口。约束当前增量在proxy上的base-Jacobian响应，或直接约束当前模型相对base的表示漂移，是两种不同执行口。[受限谱分析与对照](https://arxiv.org/html/2611.17728v1#S4)指出，proxy须覆盖目标任务会激活的参数方向，未覆盖方向还需增量范数约束；输入看起来广泛或语义相似，都不自动满足这份条件。固定Jacobian的二次惩罚、精确曲率与actual-output漂移只在线性化等条件下等价，曲率估计、非线性task loss与漂移本身各有误差，不能把相对参考定义的零gap理解为整网没有非线性。直接漂移可预缓存base表示以少驻留一份模型，但仍增加proxy前后向、缓存和新旧任务回归；谱诊断若读取目标样本，也必须另记访问权限，不能当无目标数据的选择oracle。所有proxy制备、原专家训练、统计/梯度计算与合并调参都计费。覆盖、表示读口或任务质量不合时，保真实校准数据、较保守正则与独立specialist，不由较小能量上界、task-agnostic名称或merged均分提高批准逐任务无损和免验证合并。<!-- source-family:SF-2026-ARXIV-2611-17728 -->

本人note拟：`SF-2026-ARXIV-2611-17728` — Daily2026-11-17窗Nov16，exactv1III–VIII/XIA,C必要，2+2+2=6/same soleR70；仅无peerdata共同proxy覆盖/盲方向与frozenquadratic-vactualdrift执行接口差额深入。不采全定理/accuracy单调，保target样本访问、EJ reference定义、非线性/曲率/γ1及specialist反侧和全费；未核代码复现/生产SLO，PRE/SAVE/fullselfread/actualPOST仅后到实际层。
