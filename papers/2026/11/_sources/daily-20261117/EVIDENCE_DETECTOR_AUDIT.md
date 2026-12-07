# 2611.17339v1 — standard necessary

Does the Ranking Hold? A Practitioner-Facing Audit of Hallucination Detectors on Small, Quantized, On-Device LLMs，exact https://arxiv.org/pdf/2611.17339v1 / RAW_pdf_17339.gz。Mon16公开身份沿用已核recent；v1 PDF实际8页，HTML404已由正常200PDF恢复，不是外部终态。2+1+2=5标准：同协议两3B模型detector点排名逆转与labelprovenance警告足以限制直接移用大模型rank，不因端侧业务名入。实际PDF pp3–7方法/评价/讨论/限制全部必要、pp1–2问题与身份，pp5完整render表2/3已目视核；未读refs原论文/未跑artifact或GPU复现。

Llama3.2-3B/Qwen2.5-3B Instruct/bitsandbytesNF4/ColabT4，200questions/model/dataset、closedbook/greedyprimary、stochasticM5+同DeBERTav3largeNLI，primary非teacherforcedgold；固定seed bootstrap1000stratified只给各AUROC CI、非paired difference/rank CI。TriviaQA EM+tokenF1backstop但阈值/具体label规则在必要稿未披露，不擅补。Correct12/200和5/200的极小positive class使CI宽，7B/fullprecision/其他quant/多M/NLI/更多model未控，不能归因量化/规模或装置。

Table2点rankSpearman-.8/Kendall-.667可复算，只四detector/两个model、无populationrank稳定检验。LexicalLlama.836/SE.691，QwenSE.892/token.887/lexical.873，单CI大量重叠不等差异无显著/等效，也不证明廉价法稳定不劣。尤其lexical实际primary对M5sample的ROUGELstyle，而abstract说no stochastic sampling、Method说sampling-free-in-spirit、discussion改成sampling本已需要才无额外call；采用必须计M5generation，不能宣传独立samplfree。六小时总GPU预算非逐requestlatency/peakHBM；NF4四倍内存/latency是glossary泛说未测，不能采用。

Table3 TruthfulQA各AUROC.462–.590与labelapparentaccuracy59.5/62，与TriviaQA换了benchmark和labeler同时变；对外部multiplechoice旧准确率的比较不是同generation输出的人类真值，也不验证“约半错误被标对”的FPR。作者明确crosslabelerjudge/NLI relabelpass留v1.1future，因此只记labeler异常线索，**不采用“已证labeler failure而非detector failure”中心因果断言**。七CI跨.5/八检验不独立（同item/model与sharedsamples），不能按独立multiple-testexpected轻率抹唯一CI下界>.5；不凭此证明所有detector无效。公平/错误分配仅framing，没有groupcoverage/FPR/abstention测量，不写真实用户公平或drop-in gate。

旧benchmarkpretrain重合不因同celldetector共享就自动抵消，不授污染不可能解释rank；Phi/Gemma未跑、内态/retrieval没审、手机/ARM/ONNX没跑。采用有限范围为rawpointorder与同model/labeler/预算再验证需求，收益/代价分项，不背书无NLI等于无采样、跨dataset控制因果或生产SLO。same sole R65标准/子命题隔离通过，无SAVE；若要采labelerFPR/因果，需本批生成答案的独立人审或正常relabel对照，不要求无关全文扩展。

拟Only：保点估计顺序变化和小positive/宽区间作为本窗局部测量，无法据四detector两model确定稳定的部署rank或同质量成本边界；TruthfulQA labelerfailure/差不多半FPR的核心子断言已明确不采用，不把它写成纠正书中groundtruth规则的事实。未做量化/规模分解和逐requestcost，不将“3B NF4”升级新端侧配方；lexical若已采样可省NLI只是限定实现费用，非所有独立gate零采样。Only不是现书已含此审计或有限负结果无价值，也不以访问失败/工作量缩池。报告保留争议与独立relabel重开条件，无Books写入，待same sole具体Only核。
