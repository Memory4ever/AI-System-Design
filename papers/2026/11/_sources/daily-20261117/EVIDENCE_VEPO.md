# 2611.18096v1 — condition-pair visual preference

VEPO: Mitigating Multilingual Hallucinations in LVLMs via Visual Evidence-guided Preference Optimization；exact https://arxiv.org/html/2611.18096v1 / RAW_html_18096.gz，Mon16资格既有。2+1+2=5：sameimage不同answer偏好未必训练视觉依赖→固定同一targetlanguage正确answer、对full-vEnglishattentionmask图像的relative policy/reference likelihood排序→比较轴改变需区分构造evidence等级与真实answerpreference。实际完整题摘/§3–6/Alg1/T1–3与所有图的文字说明（未图像素）；无附录/code/复现。

Reference冻结midlayer11–14 lastEnglishquerytoken attention排20%patch置黑，只有PALO原有Englishparallel不新增译模，不等数据制备从未用translation。attention为evidenceproxy，未causalregionGT/遮后可答性人核；mask可仍留object或改背景，不能叫所有rejected已证明证据不足，更不因heatmap变尖证明内部grounding唯一因果。

损失比较同y在两imagecondition下policy/ref比值，不是同condition两个response的标准DPO偏好，pair标签由full>mask约定而非真人总体效用。只pushlogratio差不保证两边absolute likelihood分别单调/uncertainty校准；低证据下不支持y不同于y语义错误，yes/no负答案遮物可改变支持逻辑，不授一般caption/多答案DPO完整理论。English并非真实视觉truth，偏差可能传低资源语。

LLaVA1.5-7B LoRAr128/alpha256/oneepoch/lr2e−5/batch8/β.1，未披GPU/precision/总selected样本/同费baseline；PALO总2.1M非每run实际消费数。targetsamey无需newrejectedanswerlabel但仍原答案/并行问题/attentionextra前向与SFT+VEPO两stage费。单run无CI/种子统计，POPE yes/noF1非开放幻觉率，translatedofficialprompts尚无独立译质量校准。

T1 Zh/Fr direct增3.5/5.2pp，Hi+En1:1增34.2pp混extraEnglish数据不是纯Hindi偏好法效果；T3 Hi-onlySFT后.700劣SFT.709，randomF1.309劣base.345，不能“各语言一致提升”。HiCOCO .654vsT1三dataset.644分母分开。FrSFTavg.726低original.742；虽SFT后VEPO.768高SFT仍低directVEPO.794，非所有stage必互补/最优。

evidence-vrandom同mask20% Zh.766vs.745支持特定selectorcontrol，不独立证明loss/selector两者均必要（无完整factorial）；layer/token选择仅图例语言描述，无全runquant ablation和独立select数据，不把chosen11–14普适最优。MME cognitionZh/Fr可退，Hi perception+cognition数字544+200=744而原total745有rounding，保原字段不补精确值。图MME趋势不采视觉像素未核的详细cell。

拟Only：保conditionpair这个有限训练分支及targeted-vrandom对照，不授maskproxy真实不足、通用crosslanguagegrounding或部署不偏语言保证。Ch31已有pairaxis与生成条件-v标签分责不冒完全已有这套imagecondition objective；目前无独立可答性/同费crosslanguage验证支持一套可长期采用配置，具体参考likelihood机制可留研究上下文，未来独立支持再恢复。不是因旧模型/单run否增量。
