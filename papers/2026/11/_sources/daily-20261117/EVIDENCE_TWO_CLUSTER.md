# 2611.18088v1 — restricted causal attention dynamics

Two-Clustering Regime of Token Dynamics in Causal Attention；exact https://arxiv.org/html/2611.18088v1 / RAW_html_18088.gz，Mon16资格既有。2+1+3=6：causal attention不必单簇collapse→对称V/谱gap/固定eigenspace等假设下有层级压制与有限维极限，负主特征值可支持非极点→不能由attention平均一律推单簇，也不能用λmax>0单条件解释真实Transformer。实际完整题摘/§1.1/2–6、C1–C9形式声明及C9完整短证明、E1完整形式条件/D8定义；未全D/E/F/G证明/代码或复现。早提取顺带bibliography不采用science条目。

Model是单head/RMS投影到sphere的continuousdepthODE，causal含self无FFN；Eq1 residual加RMS(Attn)本身不严格保单位sphere，本文只采用定义的Eq2投影flow，不授真实RMSNorm网络精确ODE等价或训练time dynamics。timevarying参数当给定函数，不是证明优化训练收敛。

Assump2.1 symmetricV/d distincteigenvalues/同时间不变eigenbasis，λ排序；earlier L−1tokens已收敛±e1为条件，不将任意网络embedding或topweight作为已验。hierarchical suppression需error/transverse ratio κℓ→0，不能只epsilon→0；C7比正文2.3引用(6)更具体，要求DDSC存在survivingtransverse coordinate且κ→0。只有限dimensionalcoordinateplane结论，不授tokenmatrix rank2、动态allhead共子空间或网络无信息。

Assump4.1 QTK规定m0/0block、transverse m1I+skew、m1<m0+1/(2β)，参数极限/导数趋0且λ1limit>0。原Remark4.4自认真实预训难满足；λ正不是充分独立条件。C1形式主结论是**子序列返回±e1**，另一分支降到2D，exceptionunique只在**固定相同transverseprofile constraint class/fiber**，不是全空间唯一异常轨迹；正文4.2/结论更强“globalconvergence/单例”不在本文采用。partial/conditional结果保，不认整个conjecture无条件解决。

E1 scalarroot需root留compactinterior/慢变、g导数正且h下界、inverseh entire、扰动locallyuniform→0+Lipschitz系数→0；要真lim±1另需扰动在全[-1,1]uniform→0。r′→0不等root固定，不将movinghill类比当严格LLM解释。未全proof不签一般必要充分。C9只λ1<0构造非极点openbasin，不含λ1=0的一般全称；原AB≤0不直接继承。短proofroot条件需选β与λ2满足γ区间，非每负V都不collapse。

Empiricalsinglehead200layer主动满足theorem假设；GQA5000weightsharingblocks/2D/4queryheads1KV/64tokens随机参数，仅生成toy非训练LLM。LoRA GPT3175B WikiSQL/MultiNLI表来自旧文复述，不是本次独立新训练；固定18M参数/rank随权重数换，Q/V vsQ/K MultiNLI91.3相同，不能说含V每cell更高或以此确认谱collapse导致finetune收益。全文necessary未给GPU/precision/repeatedseed/CI/end-to-endquality，适用不做性能排名。

拟Only：保受限flow的dimensionreduction/谱符号反例与精确形式定理边界，不用主稿强措辞改写真实Transformercollapse/finetune设计规则。理论价值不因理想化否定，但缺把本谱/κ/DDSC条件映到当前具名有限网络的consumer，未核全proof也不搬新定理书写；不是NC泛已有。若具体有限network条件/独立预测验证支持，再定点恢复Ch14动态论证。
