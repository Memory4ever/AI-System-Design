# 2611.17388v1 — author standard evidence

精确原件：`RAW_html_17388.gz` / `REQUEST_html_17388.json`，https://arxiv.org/html/2611.17388v1 。本日官方Mon16公开导航身份沿用本日来源证据，不把snapshot或提交日期当公开日期。标题：Time-Consistent Evaluation of Hierarchical Code Graphs for SWE Agents。

准入链：平坦函数AST检索未必适合行为描述/跨包定位 → 同snapshot、同PR与四种已去显式目标名提示下比较二层package/module graph与flat AST → 需要重考虑代码检索的结构粒度及单文件AST对动态跨包关系的覆盖。评分2+1+2=5；标准必要，本篇不因“zero leakage”标签默认深入。

作者实际读足§2、§3.1–3.4、§4.1–4.2完整表/反侧、§4.3六模型设计与部分完整行、§6。未遍历所有附录/实现，未运行artifact。两个仓库各50个未来PR，每PR四种提示，因此400提示不是400独立PR；六模型×三条件×400=7200运行不是7200独立配对样本。单次decode；配对Wilcoxon与10000bootstrap按每cell50及每仓库200任务，未见按PR聚类处理，跨提示相关性须保留。

机制：冻结DragonFly af65fa373bbf和React 65eec428c40d，知识索引只取旧worktree；PR均晚于各cutoff，提示剔显式文件名/路径/新增目标symbol。二层先container再module；flat AST受测实现最多三hop。React单文件AST跨文件call仅3条，而二层含448module/39packages；这说明的是这个parser/图构造对照的覆盖差异，不是证明所有flat graph均劣。原文没有在已读核心给出完整架构模块构造/维护及准确性验证配方；不能把“deterministic/zero-hallucination”采为事实保证。

Opus4.6局部平均F1：DragonFly baseline .4395/AST .4605/二层.5106；React .2777/.2699/.3216。DragonFly Guided增量仅.0088，p=.2551、CI[-.049,.058]；React Contextual增量.0414、p=.2033、CI[-.007,.092]。因此不采用“各cell显著/普遍支配”宣传；minimal某CI也跨零。React AST recall增但precision降与上述覆盖机制相容，但没有把层次、图信息量及检索预算拆开的完整同量控制，不能唯一归因二层组织。六模型跨代baseline比较只是本定位集，不授未来模型能力/普遍替代scale。

§6明说只测file localization，执行验证patch Pass@1留future；真实ground truth为PR改动文件，不保证每个文件都是修复必要集合。snapshot/prompt隔离不排模型训练记忆或未知训练cutoff，故不用“零污染”概括全链。硬件、生成token/工具预算与端到端时间/建索引维护成本在本拟采用证据中Not Disclosed；不采用净加速/成本倍数。

Books拟判：已有覆盖，`AGENT-RAG` Ch76现磁盘315–325行的静态图/动态依赖限制、意图先缩域再AST精确寻址、同snapshot复现与独立patch验收已经承载本篇可保留的设计链；本篇提供受限双仓库反证/验证，不建立必须新增的通用架构图配方。作者已实际回读这些完整段及两侧交接，未写Books。此为待same sole独立证据/Books验收的拟判，不自签完成。
