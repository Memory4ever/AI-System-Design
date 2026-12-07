# Jun27：Chai 与两项表示诊断的标准审阅

root（非 Report 作者），2026-11-06。26933=6、26982=5、26987=5，题摘/正常日门复用既成校准。三个精确 v1 HTML 实际 HTTP200并保存 `ROOT_BODY_2606.<ID>v1_20261106.html`。本批只读支持结论与关键反侧，不因安全主题、心理词汇或模型名称默认深读。尚无实际 Books 采用，不计整合完成。

## 2606.26933v1 Chai

[原文](https://arxiv.org/html/2606.26933v1)。实际读 §II–III关键机制（III-B只读到allocation核心）、§IV、§V-A/B/D/F、§VII。原来逐项目找漏洞缺少expected-output oracle；本分支把同一个标准格式输入交给多个crypto实现，以差异提出具名待核验行为，再沿依赖定位消费者。LLM提mutation program，确定性builder承担签名/编码；原始bytes重放、删无关operation、人工分类/披露分责。差异本身只表不一致，必须分漏洞、超当前攻击者能力的security bug、规范允许的ambiguity和无关差异；**不能多数票即真值、共错实现也不会出现差异**。能力限定于协议实现，不是数学密码原语和规范安全证明。

共享lease按(cluster,operation)防并发重复，UCB分配new-behavior yield；有限catalog与基于历史CVE检索仍限定可发现区域，raw并行不等全面覆盖。下游从dependency graph筛选→只读审计→sandbox PoC→干净VM重验→人审，unit-test与部署端到端PoC证明不同。受控VM/支持默认配置不是授权对真实生产系统发起攻击。

评价：X.50913库、JWT/JOSE23 harness、SAML11；GPT5.5特定snapshot、Gemini3.5Flash、Opus4.8、KimiK2.6，provider默认temperature，embedding为text-embedding-3-small。独特差异按协议专门归并，不等漏洞数。作者称100+漏洞/security bugs且作者自确认、披露仍在进行；只X.509部分有maintaineracknowledgment，不能将redacted全部授独立确认。对开放式agent的比较选中了Chai已知的wolfSSL两处bypass、各十次，不能外推任意项目优胜。downstream top300/159初步PoC仍在triage，不是159已证实漏洞。

成本只计inference/GPU而不计CPU fuzzing，人工每披露2–5小时、全部harness/builder/依赖制备/VM/复验仍须保留；1.07/2.05美元不叫全费漏洞发现成本。未披露可比生成长度、并发与服务SLO，未在本机执行扫描/攻击或核验未公开PoC。标准完成。可采用的是“共享接口提供可重放反例→定点消费者验证→人工披露”的权限分层；实际owner若已具体承载工具结果、可重放证据与外部影响，NC有效，不因新工具名强造缺口。

## 2606.26982v1 framing-sensitive behavioral instability

[原文](https://arxiv.org/html/2606.26982v1)。实际读 §3 matched prompts /标签/hidden-state/probe/steering/统计，§4.1–4.4及§5讨论。653匹配prompt组×Base加五种framing，七个不同模型/尺度，用作者定义的四类response style再折二元标签；仅子集由心理学合作者核标。没有危机/自伤/诊断请求，也没有测临床效果或用户信任，**本次只讨论LLM诊断条件，不采用医疗建议**。

probe以生成完毕、EOS前最后response-token residual为输入，grouped五fold避免同组变体泄漏，另做held-out framing和random-label / TF-IDF对照。lexical baseline0.89–0.94高于heldout probe0.73–0.83；高于chance不证明信息超越所有lexical confound，也不证明前置predictor、唯一机制或“内部知道如何校准”。模型训练/架构/规模未独立干预，不将家族差异归因架构。

steering用contrastive方向减去αd，50prompts/model、α0–2、deterministic decoding；有局部降低和强度增大反弹，非全模型线性控制。方法写“final generated token”的状态与再生成的具体hook/施加时序未足以恢复完整线上recipe，不从最终响应状态的可读性推其导致先前行为。正文还把documentation同时称最高/较低、并报正β1.81；保原标签与原表的有限观察，不采用该方向概括。论文未给能排尽词汇/标签/选层混杂的因果识别，因此保关联、有限干预结果与反侧，不包装可靠calibrator。提问/标注/多模型生成、状态存储/拟合、选层与再生成/独立标签验证均费；精确硬件、精度、长度、batch/并发/SLO未披露。标准完成，若现有 probe-v-causal 与模型/人口条件已明确，可具体NC或仅报告，无新诊断/治疗机制。

## 2606.26987v1 emotion vectors

[原文](https://arxiv.org/html/2606.26987v1)。实际读 §2完整提取/分析、§3主要valence/arousal/CKA反侧及§4讨论/限制。两套各171emotion×9生成故事加40neutral，Apertus8B与Gemma4E4B交叉读两corpus；按token/story均值取每层向量，去除neutral PCA解释50%方差的子空间，再对emotion contrasts PCA，与NRC人工valence/arousal词表评分相关。它测的是特定诱导与提取合同下的表征结构，**不是模型具有体验、真实情绪或用户心理识别能力**。

相近peak valence相关可有相反深度轮廓；arousal对生成corpus更敏感，whole-space CKA近似稳定不等同一个valence轴跨层固定，更不等特征被生成消费者因果采用。两模型同时换语料不等完全消除叙事/词汇混杂；两模型也同时差架构/训练/后训练，不能据此识别原因。作者从描述方法重建未公开原代码，不能当原研究精确复现；Sonnet4.5参考相关不是相同实现预算的直接排名。**causal steering留future work，未实施，不得将相关轴授控制机制**。

本次不采用无需的逐层峰值/显著性和人类情绪类比；只保留提取语料、模型/深度、PCA与中性基准会改变结果，以及“几何相似≠相同方向≠实际消费”的有限反侧。所有生成、activation存储/提取、PCA/CKA与持出控制付费；本文未给可比较在线SLO/吞吐，未运行代码。标准完成。建议实际owner定位表征probe的读出/干预区分，若已经承载则NC；否则先指出具体缺口，不能因emotion名词增一段一般原则。

## 交接

交 writer 实际owner与Report处置；root只对本三项具体采用作一次核回，不重他人Methods。已有覆盖、仅报告均可闭环，当前仍有执行工作，不能把此笔记当整日完成。

## 实际 owner 判断

root已实际读Ch72“已披露漏洞要沿Design Lineage搜索变体”从reference behavior/data-control flow与前提→生成规则仍为派生证据→代码owner/可执行tests确认→误报/版本漂移完整组，以及“单条Trace无法证明跨执行安全性质”的真实多执行/referenceprocedure/mechanicalcheck/nondeterminism边界。26933长期采用范围为**LLM提出具名行为、真实重放/比较提供证据、差异与漏洞确认/披露分权**，由`PLATFORM-SECURITY`具体已有覆盖。Chai的标准协议builder、多库差异和lease/依赖资产仍有本地贡献，留Report作该原则的受限实例，不称原书已有Chai整套实现或crypto oracle。

root实际读Ch66“表征审计必须先消除模板混淆，再谈因果”完整组（template/均值→描述量→干预），其后CKA与混合几何/featureoverlap以及容许对齐变换、刺激/层/pooling和consumer用途完整段；并读“Bias Attribution必须绑定Base/Chat与语言控制”的model/prompt/response-format配对与非完整因果识别。Ch72的suffix/观察token/layer/normalization与只读条件分支sensor亦已核到实际正文。26982/26987的最小长期命题均为**可读或几何相似不等因果消费；提取语料、观察点与模型身份限定解释**，由`PLATFORM-EVALUATION-SYSTEM`具体已有覆盖。本文局部framing/情绪corpus资产和相反depthprofile保留报告，不冒充新精神状态或已核steering机制。

三项NC判断已成，未写Books；待sole writer把该范围实际写入各候选/§4后，root只核实际采用，不再重复owner或Methods。

实际采用核回：三项候选行与独立§4已真实SAVE，root完整读回。26933保差异/实际漏洞/披露的分责及有限验证/全费；26982保生成后状态、词面反侧、未闭steeringhook和非临床范围；26987保语料/模型/CKA与方向/消费区分、未实施steering。原6/5/5标准与Jun26保持，NC范围符合上述实际正文，不声称原书已有三套实现。三项实际采用通过，不增Bookdiff或整日分子。
