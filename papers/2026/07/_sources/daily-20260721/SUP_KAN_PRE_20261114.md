# KAN Ch16 窄采用 PRE（尚未写入）

15525v1，原5分标准必要已完成；因具体长期差额拟采用，仅补读§3.3真实edge表达、§4.1 grid sweep/MLP对照剪枝，不遍附件/版本。root R8 Source仍有效。

## Owner和差额

`MODEL-FFN` Ch16。作者已读目标章开头→标准两层/扩维→显式polynomial basis到SIREN的连续论证（1–95），相邻Ch15/17交接。现有“neuron非人类概念”及显式Chebyshev lower-set讲表征/可训练性，却未说明把**结构上可分离的scalar edge**与事后单变量probe分开，以及可审计性与dense替代收益是两套验收。不能凭无KAN名而判缺口；真正差额是这两层对象分责。

## 采用证据

§3.3真实KAN edge为SiLU base＋B-spline basis；§3.4 MLP effective edge只是把其他输入贡献置零的posthoc probe，不是原forward的可分离circuit。§4.1 grid2四fPCA高解释率很大部分由basis容量造成；grid2/5/10 audit随容量改变，grid20未收敛不能并作同loss证明。函数库拟合是observed-domain smoothness检查非symbolic识别。prune对照最佳MLP activation saliency也可耐约20–25%，不可把此称KAN独占。§4.2 BabyLM10seeds强baseline/59,875pairs，validation CE改善不保证BLiMP/补集排序；CI overlap不称等价。§4.3短单seed大scale及unmatched延长不能证明一般scaling。MPS时延不是GPU成本，steps不compute匹配；不采用精确latency倍率。

## 拟正文

非线性函数也可以放到每条输入—输出边上学习，再把这些标量读出相加，而不是先用dense矩阵混合全部坐标、再施加固定activation。这样的参数化让每条边有真实可重建的单变量函数；对普通MLP只改变一个输入、把其余贡献置零得到的曲线则只是probe，不是原forward中可独立替换的电路。[一项受限小语言模型审计](https://arxiv.org/html/2607.15525v1#S3.SS3)显示，小B-spline basis便于逐边检查，却也限制曲线复杂度；低维拟合不能直接认证学出了简单概念或可泛化符号。扩大basis后，低维与闭式可拟合性会改变，剪枝收益还需与MLP saliency对照。可解释接口、任务质量与实际训练/执行成本因而应分别验收：所测多seed语言任务中更低validation loss未稳定改善能力排序，短程大模型对照也未建立替代优势。Basis/坐标审计、额外参数求值、训练与独立质量回归都付费；任务、容量或净成本不合时，保留成熟dense/gated FFN，不以逐边可读批准更高能力或更快执行。<!-- source-family:SF-2026-ARXIV-2607-15525 -->

精确插入位：现有SF2511-21414显式多项式basis段后、SIREN段“若非线性本身选为正弦”前；不改原段，不另加论文标题。

## 拟唯一 Review note

SF-2026-ARXIV-2607-15525（Experimental）：[exact-v1](https://arxiv.org/html/2607.15525v1) §3.1/3.3–3.4/4.1–4.3/5。只采用真实scalar-edge参数化与posthoc MLP probe的对象区别，以及audit/quality/cost分验；grid2容量限制、grid20未收敛、MLP saliency竞争、CE与能力排序分离、非compute-matched和短单run反侧保留，不授KAN一般优越/无损/性能或符号识别保证。未核代码/复现。

待root选择是否差额足以I及协调窄位；若认为现有具体内容可承载，请按实际论点判NC/Only，不因已做必要层强制写书。
