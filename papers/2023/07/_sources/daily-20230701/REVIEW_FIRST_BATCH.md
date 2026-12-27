# 2023-07-01 Daily 首批准入独立复核

复核者为 Codex 独立审阅者 `july_review`。本批处理北京时间 2023-06-30 的 arXiv 公告，检查四项拟入选首公开、三项拟入选修订及三项分层排除样本。首批准入通过。另行读回 Ch27 和 Ch38 的实际变更，写后复核通过。机构来源覆盖、其余 arXiv 题摘与修订和整日验收仍待独立复核。

## 公告与抽样范围

独立取回 [2023-06-30 01:02:30Z 的官方 CS new 榜回放](https://web.archive.org/web/20230630010230id_/https://arxiv.org/list/cs/new)。首尾页界均为 1–475，New 在 1–276，Cross 在 277–315，Replacements 在 316–475。抓取时点在北京时间本窗。与[日末官方清单回放原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/ARXIV_CS_NEW_20230630235847.html.gz)比对，475 个序号与 arXiv ID 顺序一致。日末回放时刻已跨北京日期，此处用早回放确认窗内公告。宽表只作发现线索，复核按基础模型系统主题、可采用增量和代表性范围外理由抽样。

- **New 54，CPU 稀疏推理。** 准入。作者把 4×1 静态权重块和 INT8 VNNI 四元素累加组对齐，JIT 固化索引、在线重排 dense input，并在图层融合后处理。§4.3 的吞吐指标用每模型代理延迟约束，部分配置无法满足代理延迟时改按全核最优延迟报告。§5.2 表 6 对照 DeepSparse 1.1.0，在同 Xeon 的 DistilBERT、BERT-Base、BERT-Large 上给出 1.3–1.4× 几何均值，BERT-Large 采用不同稀疏布局，BERT-Mini 未进入该对照。§5.3 的小模型角落形状存在多线程负扩展。可保留块粒度与目标 ISA 共同设计的证据，吞吐数字绑定所测编码器、AWS Ice Lake、INT8 配置及代理时延。建议 Books owner `INFER-TENSORRT-LLM`，对读 Ch49 的执行计划、逻辑稀疏与硬件数据流小节。 [精确 v1](https://arxiv.org/html/2306.16601v1)
- **New 190，OSP 两阶段同步。** 准入。§3.1、§4.1–4.2 的 RS 先同步重要梯度，ICS 将其他梯度移入下一轮计算期。算法用按层的前一轮参数与梯度乘积排名确定优先级，worker 用本地值临时推进，全局梯度到达后按 Eq. 7 置换。Eq. 6 对延迟部分印的是全局梯度，与相邻文字及 Eq. 7 冲突。可以保留调度思路与实测边界，具体权重更新须用实现或作者勘误核实。§5 的 8 个 T4 worker、1 个参数服务器、同机架 10GbE 试验覆盖图像模型及 BERT-base 的 SQuAD 1.1 微调。BERT 吞吐接近 ASP，服务器同置试验报告约 3–8% 的额外 batch 计算开销，EMA 变体增加了成本且没有额外准确率收益。该证据支持局部性能权衡。建议 owner `TRAIN-DISTRIBUTED-TRAINING`，对读 Ch36 的异步训练小节。 [精确 v1](https://arxiv.org/html/2306.16926v1)
- **New 259，LLaVAR。** 准入论文正文事件。项目页的 06-29 更新明确标注 data/code/model 初始发布，当前页面还包含后来上传的信息，不能据此把同期论文正文前移。v1 §3–5 表 1–3 将从 PaddleOCR 取得的 422K 图文样本用于视觉投影对齐，并用 OCR 与图注生成 16K 问答用于指令微调。与同为 336² 的复现 LLaVA 对照，在四项文本 VQA 中都提高。表 3 的 OCR-VQA 上，仅 OCR 预训支路为 26.1，组合为 23.8，手写指令配合原 OCR 文本的对照也达到 25.9。机制增量是保持输入网格进行监督人口消融，数据和分辨率应分别核算。建议对读 `TRAIN-SFT` 的视觉指令数据及 `MULTIMODAL-REPRESENTATION` 的分辨率身份，以实际 adopted claim 决定归属。 [精确 v1](https://arxiv.org/html/2306.17107v1) · [作者项目页](https://llavar.github.io/)
- **New 24，OBELISC。** 准入论文正文事件。榜单直接确认 06-30 公告，论文日期 06-21 为投稿。数据仓创建日期和之后的 IDEFICS 发布分别只定位仓库对象与模型发布，不能代替旧稿公开证据。v1 §§3、5 与 Appendix A.3 说明从 Common Crawl 的简化 DOM 按顺序提取图文，把节点、段落、文档、跨文档的过滤和去重分成不同操作单位。9B 的仅交错、仅图文对和混合组在作者四示例协议中显示 VQA 与字幕任务存在不同倾向。比较应保留图像数与 token 数、算力、早停/重启和 prompts 的差异。80B 还混入 Wikipedia、LAION 和 PMD，不能作为单一数据集的匹配反事实。建议 owner `TRAIN-DATA`，对读 Ch27 的采样与去重。 [精确 v1](https://arxiv.org/html/2306.16527v1) · [作者数据仓](https://huggingface.co/datasets/HuggingFaceM4/OBELICS) · [作者后续发布](https://huggingface.co/blog/idefics)

## 分层排除样本

- **New 69，xNot360。** 保持排除。§3–4 的正反均衡模板与混淆矩阵展示现成 GPT 接口在一个否定任务上的反常排序。GPT-2 用 Hugging Face 零样本分类接口，其余走不同的 OpenAI 端点。实验没有控制模型、训练和接口同时变化，无法把排序变化归因于 RLHF。保留为窄诊断范围的排除样本。 [精确 v1](https://arxiv.org/html/2306.16638v1)
- **New 70，Decimal Point。** 保持排除。§3–4、表 2–3 的 rubric 是特定教学反馈的人工编码，学生解释分级与反馈生成单独计量。类别偏斜下将全部 5,142 项判成错误已会得到 4,142 项命中，略高于 ChatGPT 单项准确率 0.75。原文另报 ROC-AUC 和混淆矩阵，故只按披露协议解释具体误判。项目现有评估设计已要求独立真值和任务切片，本研究对该主线没有需要重开的一般机制。 [精确 v1](https://arxiv.org/pdf/2306.16639v1)
- **Cross 287，SSDiffRecon。** 保持排除。条件生成过程依赖欠采样 k-space 和 MRI 数据一致性块，摘要所列证据支持脑部 MR 重建。按 ROADMAP 的科学应用边界处置。 [精确 v1 题摘](https://arxiv.org/abs/2306.16654v1)

## 三项修订的父版对照

- **Replace 379，SWARM。** 通过。v1 §4.2 的两组是缺少 embedding 与末端词表投影的四层测试。v2 表 2 换算旧行的时间单位，并新增 (48) 次共享层应用、embedding 及仅含词表投影的末端 stage 的完整模型行。与旧日区分采用该新增行。v1 §4.4、附录 I 已有 32 小时的实际 T4 节点计数、随机移除 stage、10 次模拟和 4/8/16/32 阶段缩放，以及表 5 的重平衡结果。v1 附录 K 与 v2 附录 J 的 ALBERT 时间和估算费用行一致，均属已有证据。 [父版](https://arxiv.org/html/2301.11913v1) · [公告版](https://arxiv.org/html/2301.11913v2)
- **Replace 388，KDEformer。** 通过。父版 PDF 第 13–14 页从 §4.3 直接进 §5。v2 §4.4 表 3 增加五项 LRA 训练对照，两个 Transformer 层，单次训练步计入前后向，§4.4 未披露硬件。Text 的 0.479 s 对 0.058 s 与 Retrieval 准确率由 81.07 到 73.52 同时成立。保留训练步和任务质量的不同证据范围，无法据此决定 LLM 推理路径或达到同一目标质量的整程耗时。 [父版](https://arxiv.org/pdf/2302.02451v1) · [公告版](https://arxiv.org/html/2302.02451v2#S4.SS4)
- **Replace 398，PEFT 与数据增强。** 通过。父版 PDF 表 1 只有 BERT-base 与 RoBERTa-large 的全参及 P-tuning v2 结果。v2 的表 1 增加两种基座的 LoRA 对照。COPA 仅对 premise 做静态增强。BERT 的 P-tuning v2 回译从 72.3 到 75.0，新增 LoRA 回译从 72.7 到 67.0，支持按适配器与任务重验增强配置。§4 按最高验证准确率选 epoch，附录 A 的适配器训练超参与数据方案各自调节，表 1 未给多 seed 不确定性。新增相似度分析集中于 P-tuning v2 对全参微调，其中三次重复不能挪作表 1 的方差。 [父版](https://arxiv.org/pdf/2303.02577v1) · [公告版](https://arxiv.org/html/2303.02577v2)

## Books 写后复核

- [Ch27 的数据配比正文](../../../../../books/part-04-training-system/27-data.md)两段通过。把采样单位与实际曝光的逻辑延伸到图文样本，分别约束包装、有效 token、图像数和目标任务。读回修订后的文本，pair 回退已落在描述任务，并要求同预算复验。保留了 9B 条件下的任务反侧与混合组 GPU 差异，80B 结果没有被用于解释单一数据格式。
- [Ch38 的 Stage Balance 正文](../../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)新增段落通过。读回确认以完整模型验证不均匀 stage，用实测网络条件限定 SWARM 与 GPipe/1F1B 的排序反转，同时保留 ZeRO-Offload 在两种条件下的前后向较短及归约分账。与下一段阶段图和词表切分的范围衔接一致。
