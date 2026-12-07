# 2611.17864v1 — standard necessary / privacy and generic representation only

Disentangling Forgetting from Utility: Lightweight LLM Unlearning via Orthogonal Null-Space Projection，exact https://arxiv.org/html/2611.17864v1 / RAW_html_17864.gz，Mon16已核。2+2+2=6：forget偏移可毁retain、直接最大偏移无界→retain近null投影+正则凸antipodal局部目标/低rankadapter，比较TOFU与projection/retaincoverage反侧→区分有界局部表示编辑与端到端隐私遗忘。非看unlearning/safety标签全深。

实际III/IV全部必要/PropIV1局部证明/Alg1、V-A/B一般模型/硬件、V-C TOFU/TI、V-E/F/G全部一般privacy与time/TV内容；未V-D任何生物/网络危险域具体训练材料/例题/操作，不采用WMDP结果（相邻aggregate表返回不作领域采用），未V-H例句/图像素/源码/复现。数学通用模型编辑非危险方法。

identityadapter置FFN输出之后替代该输出、frozenbase不等原信息删除，移除adapter恢复原block。retain为相关邻近+WikiText近似非完整原训练集，HR token列/Gram dxd，exactker等式有证明但实际因无零eigen用absoluteγnear-null。有效更新E=EN、||EHR||F<=sqrtγ||E||F只这些已收集表示的局部偏差界，不授原摘要“strictly一般utility保留”；更小γ更tight但NHF=0时所选更新不能改变forget表示，这是明确可行性边界。多层编辑/上下游状态与真实问法需另验，不从原HR局部几何推出真实retain知识逐bit保持。

直接maximize距离目标unboundedbelow，改为向-AF的convexsquare+λ>0正则，在E=EN可行线性空间有唯一effectiveupdate；普通ΔU表示自由度与唯一E不要混。AF仍要优化token residual以强化原answer，非闭式整个unlearning/无gradient；最后solve等价SPD一般matrix求解不用显式inverse。UUE-L QPN保rank≤r、2drfactor但固定N可仍dxd且要EVD/HR/AF计算，factor目标非jointconvex，alternatinglocalopt不授唯一global。LoRA缩放可吸收不消固定projector成本；概念untargeted指不指定replacementresponse，表征-antipode仍是指定局部目标。

2A800/TOFU Phi1.5与Llama2-7B/forget1%及5%fictional200authors×20QA，完整/retainretrained参考仍fine-tuned基座非全LLM从零遗忘。hypergridsearch但split/预算/最终λ未全披露，不将bestconfigs当相同总资源；未给重复seed/CI、完整训练precision/生成长度和请求并发SLO。表TI1%FQ .0541/.0268 vsretrains1不叫已等效，5%约1e-7/1e-8仍极低；FQ是KS pvalue，不拒绝不证明distribution等效/更高p不自动遗忘概率。MU九项harmonic与R-R/R-F分开，Llama1%retain .9109明显低original .9818/realretain .9889，保collateral退步。降低forgetROUGE非信息删除证明/不等所有prompt不可提取。

V-Eγ/正则/层位明确tradeoff，Phi层位与middle胜只是这组单模型人口，不授全模型固定layerrecipe。V-FN替I保持其它procedure，projection可保utility；retaincoverage只用WikiTextsamplecountproxy，稀少才退，不能由样本量推出全知识coverage。图3无独读像素不取具体曲线数值。MIA仅TOFU Min-k%Prob/AUC，原约.439→.637局部非privacyproof，方向按作者定义nonmemberbehavior，高AUC本身非通用检测/遗忘保证；样本分布/成员构造重要。

V-G2同hardware/TOFUPhi runtime文本定性支持快，closedformupdate仅5.5%total，其余EVD/target主要费；未读bar像素不报秒数或倍率。UUE-L iterative虽factor少仍大头相同，只较小总费改善，不授任意部署/在线快。全部base保管/adapter版本与访问、retain/forget识别采集/HRHF驻留/Gram/EVD、residualtarget优化、solve或factor迭代、选参/恢复及独立privacy/utility核验付费；frozenbase仍保完整旧信息与恢复路径，不能宣称删除合规。Books待具体owner，不展开危险域样本。

Books拟仅报告。实际Ch72删除目标/重训参照与可逆性/三层验收、conceptsuppression/SAE内部目标/retainmask/RepSelect具体段，以及Ch30固定子空间/PRISM共同projector/空域耗尽完整段已读。它们只作当前采用边界比较，不声称已写UUE的antipodal凸解或本次TOFU实证。原文有可保留的新局部构造：给定AF和有限HR下求唯一E，并揭示near-null容量与forget重叠的可行性；但当前可采用的是该表示问题而非本项目删除/持续适配consumer的完整配置，不能把冻结HR的局部偏差界、未知尺度absoluteγ或单TOFU p值升成长期删除判据，也不为收入一份凸矩阵recipe扩通用LoRA owner。仅报告同时保留真实utility退步与主要target/EVD成本，不因模型小/理论有限否学术价值。若后续出现与明确retain/forget支持、跨层分布变化和最终部署artifact恢复/留存验收共同闭合的具体采用接口，再定点恢复对应owner；不为寻找这种接口全文或危险域扩读。
