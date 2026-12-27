# 2023-02-01：Ch23 与 Ch76 两段独立写前复核

复核者：Lagrange（不写此两段）。状态：**PRE 通过**，限主协调指定位置和命题；实际写入与 POST 尚未验。日期依据为北京 2023-01-31 [同期 New 榜](https://web.archive.org/web/20230131025739id_/https://arxiv.org/list/cs/new) #316/#341，原始精确 v1 HTML 与实际 owner 邻接已核。

- **Ch23 `MULTIMODAL-REPRESENTATION`**：在 [现有跨模态读取段](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的 `M N_v` 预算段后写一短段。现文解释槽位成本；[BLIP-2 v1 §§3.1–3.3/Figs. 2–3](https://arxiv.org/html/2301.12597v1#S3) 补的是如何形成并接入读口：第一阶段在冻结图像端上，用不同 query/text mask 对共享可训练桥接器做图文对比、匹配和桥接器自身的图像条件文本生成；第二阶段保持图像端、LLM 冻结，将桥接器读出线性投影为 LLM 输入 soft prompts，不写成桥接器也冻结。[§4/Fig. 5](https://arxiv.org/html/2301.12597v1#S4.F5) 两类受测 LLM 去掉第一阶段后零样本 VQA 较低，只支持该对照；训练、读取与生成都有成本，不授任意分辨率无损或无条件必须两阶段。后段的读取先验与时间职责是替代设计轴。
- **Ch76 `AGENT-RAG`**：在 [“效用监督必须绑定指定 Reader 与反馈人口”](../../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口) 首段之后、现有固定首召回的重排分支之前加三句。[RePlug v1 §3.2](https://arxiv.org/html/2301.12652v1#S3.SS2) 围绕同一查询分别读各文档，按归一化检索分数在同一 reader 词表上融合下一 token 概率，不平均 logits；只有文本输出不够，普通截断结果不保证可精确重构所需概率。[§4.1–4.4](https://arxiv.org/html/2301.12652v1#S4) 则在离线已知真实续写时，为各文档建似然教师分布，在候选内训练 retriever 向教师分布对齐，reader 冻结且无需反传。多次 reader 前向仍全计，更新 retriever 时原方案定期重编码/建索引；这不是固定候选下只重排，也不将似然或任务收益当作事实充分性。固定索引重排保持后文独立分支，不倒写成 RePlug 的实现。

没有改报告或书稿；等待主协调实际写入再读修改正文及完整前后邻接。
