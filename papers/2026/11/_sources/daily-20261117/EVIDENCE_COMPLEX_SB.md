# 2611.17746v1 — standard necessary

Complex Schrödinger Bridges，exact https://arxiv.org/html/2611.17746v1 / RAW_html_17746.gz；本窗Mon16身份沿已核导航。2+2+2=6：实值直线reference未表达相位旋转先验→conformal lift并一致变换reference/path/admissible measure、complex双势及解析spiral posterior→重新考虑桥路径的几何先验和训练代价；不借科学应用准入。

实际§2/3/4完整必要、§5.1/5.2 RGB与§7限制、D2 RGB/D4计算、E1中CIFAR posterior与E4 MNIST表必要。初次整块输出截断未计已读，之后分块重取读足。5.3科学应用未展开；5.2/D2相邻科学数据简述不作为本项目证据。无全A–C证明/科学附件/代码复现或像素核验。

理论域：complex Brownian由两个独立实Brownian缩放组成，local Lipschitz与密度/absolute continuity要求保留。Wirtinger只是复杂坐标微分，不是“实值模型绝不能表示旋转”。γ混合Hamiltonian转向与耗散，equilibrium lemma指定势形式；§3.2 endpoint-conditioned rotation，log-cover/time变换与reference、admissible paths一同变换才有KL等价；Novikov仅各t<T，不授奇异终点的一般绝对连续。Theorem1 analytic drift/divergence条件与paired potentials、Theorem2无externalcost、交替投影取对向模型固定常数，不由可训练定理声称任意NN有限优化必唯一收敛。

一般CSB四组potential/drift参数，IPF/TD/marginalscore/drift losses+EMA；TD有bootstrap和density估计误差，模型训练成本未被解析conditional覆盖。I2CSB已知paired endpoint，conjugate complex Gaussian解析posterior，mean用variance-ratio复幂产生spiral、covariance各向同性；实虚通道打包，momentum Gaussian prior、γ可调，训练仍预测去噪目标。解析posterior替代昂贵potential/Laplacian求导，不等零网络/零训练或无NFE。

2D四环境MLP，DeepGSB同R2d vsGSBM Rd/trainablespline；5seeds仅Fig5控制任务；CSB endpointW2低于DeepGSB但只在S-tunnel与GSBMcompetitive，GMM8最低，不能泛全任务最优。RGB MNIST/CIFAR简化NCSN++两resblocks，输入/输出通道变化、内部网络大体相同，未等全parameter/training/search cost。ImageNet256从I2SB三种checkpoint各γ六点各45K训练，只报告恢复I2SB FID10K，不是普遍胜出。MNIST T9基线3.7557，γ.01=2.4791但γ1=17.0554反退；无此表独立seedCI。E1 CIFAR posteriorFID比较的是给真实endpoint构造的interpolant人口、不同t非生成模型独立品质：例如t.9 γ0=31.316、γ9=208.948，近终点低值不能当训练生成FID/证明所有静态图有Hamiltonian结构；U型不证明逐步adaptiveγ已实现。validation grid search额外费用保，不把best当预注册固定配置。

D4指出general backward TD倍增gradient、exactLaplacian非小开销，cache是可用方案不是已测统一收益；conditional宣称接近实值采样latency，但本文所读必要处无硬件/precision/batch/concurrency/tailSLO/端到端计时（Not Disclosed），不将定性费用说明当实测加速。高维conformal rigidity需quasiconformal，conformality本身不保证bridge存在；无energy structure数据未必适合complex。全部momentum/通道、posterior、网络训练、γ筛选/finetune、采样与独立质量回归计费。

拟仅报告：保一个有条件的复杂reference/spiral桥替代分支，不否定其数学长期价值；当前实际RGB证据是低维局部改善、较大图恢复基线且γ敏感，未确立当前主线可采用的稳定先验/配置或资源判断反转，故不把广义“路径可选”重写成Ch24新recipe，也不冒已有书完整complex算法NC。不因科学暂缓删除一般生成机制贡献，但科学应用数字不进入采用链。若将来具名主线consumer在同预算/固定γ条件显示结构优势、或具体桥域矛盾可再作Books差额判断；不为找gap遍历全部证明。
