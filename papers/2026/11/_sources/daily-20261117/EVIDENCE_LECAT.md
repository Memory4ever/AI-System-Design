# 2611.18419v1 — LeCat

LeCat: Measuring LLM Category Learning from Pretraining Data；exact https://arxiv.org/html/2611.18419v1 / RAW_html_18419.gz，Mon16资格既有。2+1+2=5：曝光/cooccurrence不等条件灵活性→相同类别feature的上下文orderprobe与合成表达干预→分开默认关联/抑制/强化，不因benchmark新定义本身准入。actual§3–6/limits完整，B1/ B3验证首段、E1生成过滤/类型约束、E2验证开头/约束、E3–4必要完整；未全B2/C/Dprompt或图像素/代码/复现。一般语言学习/良性fictionalcategory受控证据采用；不把真实人群stereotypes当事实或训练建议。

Gap是targettokenlogp−当前maxlogp，≤0/接近0只相对竞争token强度，多token平均各token，非calibratedconfidence/语义知识真值。四order选择是作者设定的norm/feature上下文，strengthening>base不由正确生成必然满足，contradicted/weakeningtoken排序仍受句式。每probe五变式取mean，judge验证先选feature完成率最高respecttemplate，temperature1/top-p.95/48tokens；.87/.88相关是12model×edgeaggregate、另36group aggregate，非逐生成label准确率/所有contexts。Classifier一作者分层115/95agreement83%，不冒多人真值或所有corpus可靠。

开放10Pythia14M–12B/OLMo7B32B，两corpora199salientpairs/100human+99model最大feature，后者finalmodel选feature含selection。每pair4000excerpts一半cooccur/一半categoryonly非全corpus分布；PMI/类型比例主要弱相关，FDR后只有两model-factor显著。Pythia strengthening81.9小到51.3大、32B49.7是该orderproxy，不能“scale普遍不增context reasoning”；模型/训练/配方/数据均变非纯scale因果。大多exception负相关不显著，不能exception害泛化既成定律。

受控68M随机GPT2/两fictionalpair/每100sample注入/6表达集，同TinyStories背景，4epoch main2.1M与E3 **21M每epoch**冲突保留；图caption又说all/curriculum较大集只过一次、epoch线只是quartile，故不冒rawuniqueexposure/重复次数严格匹配。E3max512/global80micro5/AdamW5e-4 constant/ZeRO2/8L40S，每dataset约24h。Main验证GPT5mini而E2自报GPT4omini分类重写，审查者身份冲突不默修；wordfilter剔target/superlative，不证明背景所有隐式关联归零。合成表达可能改变token分布/重复与具体句式，贡献有限同harness干预，不唯一抽象认知因果。

T2是最后25% **265相关checkpoint**与两pair平均，movingblockbootstrapCI非独立重训seedCI。all.51vsdependent.49 CI−.035至−.002有限；curriculum.49-vall差CI跨0不等效，最佳mix仍weak>err仅.13。repetition base≥irrelevant.90但str>base.03，dependent.62但base≥irr.35；exception另一edge.97却base.17/weak>err.01。具体互相牵制成立，不把单总分当全部类别学会；没有把generatorgrammar一致性4–5/10当完全排除语义质量混杂，≤.9差仍非严格同质。

拟Only：保曝光量-v表达支持的这一受控反证和order级剖面，不抽成通用curriculum/数据mix配方或真实社会类别结论；语义ordering代理、两fictionalpair、合成表达与不同exposure协议尚不能给当前pretrainingconsumer一个稳定份额/顺序选择。不是因小模型或负结果拒价值，不冒已有覆盖；具名真实训练consumer的matchedtoken/exposure与独立语义验证可定点重开。所有合成/重写/分类、各dataset训练、265checkpointprobe与judge费计入，不报净速。标准5/Only待same sole核，不预闭。
