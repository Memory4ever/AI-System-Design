# 2023-12-13 Daily：独立首批校准

非本日作者：12-06～12-10 日期隔离作者。2026-12-09 22:34–22:36 +08:00。仅核 [首批发现](DISCOVERY.md) 的十二项拟入选、两项代表排除、LLM360 和 Vista-LLaMA 的事件边界；不签 §6，不认证产物或 Books。

来源为 BJT 12-12（UTC `[12-11 16:00Z, 12-12 16:00Z)`）。独立重放 [05:11:04Z](https://web.archive.org/web/20231212051104id_/https://arxiv.org/list/cs/new)和[15:51:55Z](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new)均 HTTP 200；SHA-256 分别为 `383cd2e8c5af8c72526972c014b63e5a5c5ee57f5deef4a14f3425ef2159842c`、`b388d288fa86a51f75a1d04fc0efbc28e4fd8e0dc3ee1aaf6d74e9c158364f83`。结构化解析后的栏目、编号、ID、题名、题摘和分类完全一致。三栏 670/68/401 不是审阅数。以下采用完整题摘或作者原说明；未用榜单标签推断此前从未有其他分发。

| 首批样本 | 独立判断 |
| --- | --- |
| N8 [StableQ](https://arxiv.org/abs/2312.05272v1) | **窄留。** 生成校准数据的可用性来自过滤与少量原样本的反演，而不只是图片逼真。核零样本与 few-shot 不同信息权限、训练分布 proxy、生成开销；不把 ImageNet 视觉结果移到 LLM PTQ。 |
| N49 [Apparate](https://arxiv.org/html/2312.05385v1) | **留，深入。** 早给用户结果与实际跳过所有后段不是同一件事：§3 持续反馈所需的真实末端输出、准确性自校与 batch 形状都写清。作者 median 不代尾部 SLO；不要同 3D 并行预训练早退模型融为同一机制。 |
| N119 [Pensieve](https://arxiv.org/abs/2312.05516v1) | **留，深入。** 跨请求历史用 GPU/CPU 分层缓存 + 允许多个新 query 访问非连续块；与只支持单 token decode 的优化分开。保会话间隔和 cold miss 代价；只核首版原表，不倒灌后版 vLLM 倍率。 |
| N192 [Batched Low-Rank Adaptation](https://arxiv.org/abs/2312.05677v1) | **留。** 榜题是 Batched Low-Rank Adaptation，FLoRA 是方法名；逐样本 adapter 保留共享底座的同一 minibatch 计算，是推理表示/批处理增量。先看是否披露真实系统吞吐，再定 Ch30 的方法接口是否足以承载，避免拿同名后续 FLoRA 或纯结果保真代部署数据。 |
| N197 [Agile-Quant](https://arxiv.org/abs/2312.05693v1) | **留。** 有设备上低比特激活与权重乘法障碍，token 削减、精度选择与 SIMD/TRIP 合做设计；三者不能从整系统速度反推各自贡献。核实际设备指令、回退与端到端计时分母。 |
| N267 [ASVD](https://arxiv.org/abs/2312.05821v1) | **留。** 激活统计重加权后的权重分解具有选择性，逐层校准而非等秩；不要混成原生低比特 GEMM。区分压缩率、不同模型上的质量与矩阵调度/实测运行。 |
| N319 [Fine-Tuning or Retrieval?](https://arxiv.org/abs/2312.05934v1) | **留，深入。** 有已见/新知识和多表述曝光的可检验对照，区别参数学习与推理时有访问权限的证据；撤回、冲突、命中失败或噪声文档不在主张内，不能给所有 RAG 签字。 |
| N392 [Vary](https://arxiv.org/abs/2312.06109v1) | **留。** 可学习的第二视觉表示补足原 CLIP 分支而非改变 LLM 文本 tokenizer；核高分辨率、文档 OCR 训练数据与组合消融，不把比较整体优势单独归视觉 vocabulary。 |
| N599 [Functional GD in Context](https://arxiv.org/abs/2312.06528v1) | **留，深入。** 指定参数的构造和任务中由训练学得是两层证据；非线性的任务/激活匹配是差异，不从可表达性宣布主流模型的实际解码算法。 |
| N632 [ReST-EM](https://arxiv.org/abs/2312.06585v1) | **留，深入。** 单一拟采用命题建议归 `TRAIN-SFT`：二元反馈过滤自产样本，再做监督微调，循环更新采样分布。无 on-policy 梯度或比较偏好，不让“反馈”一词把同一机制重复分配给 Ch31；数学/编程只作为核对可验证反馈的实验条件。 |
| N669 [W.A.L.T](https://arxiv.org/abs/2312.06662v1) | **留，深入。** 统一 image/video latent 的因果 encoder 与时空窗 attention 是两层；不拿单项分类器自由 guidance 设置覆盖所有文本级联实验。区分视频连贯性、帧率与真正动作条件的世界转移。 |
| [Phi-2 作者技术披露](https://www.microsoft.com/en-us/research/blog/phi-2-the-surprising-power-of-small-language-models/) | **只保留达到规模可行性边界的拟审，不采因果准入表述。** 原页确有合成＋筛选网页混合、从 1.3B 起步、2.7B 底座、1.4T tokens 和对照，但 Fig. 2 同时改变规模、数据和训练，不是分离机制贡献的组合消融；公开的去污染论据明确指 Phi-1，不自动继承到 Phi-2。只读有针对性的同规模/共条件证据；若没有，按报告型历史披露处置，不将其升级为更严格的训练设计结论。 |

- **代表排除：** N11 PAIR 的过滤、蒸馏和在线对照围绕营销 KG 及受众定位，未给改变通用方法选择的证据。C13 材料结构发现是暂缓 AI for Science，方向明确；即便含扩散与跨尺度也不自动改变范围。只校准这两个样本，不宣称其余排除已审。
- **LLM360：有更早交付披露，不能先定论文重复。** 同家族[作者 12-11 博客](https://www.llm360.ai/news/introducing-llm360-fully-transparent-open-source-llms.html)确已实质披露训练中间件、数据、模型与实验；现页还链[作者 PDF](https://www.llm360.ai/reports/LLM360-Towards-Fully-Transparent-Open-Source-LLMs.pdf)。该 PDF 与 [arXiv v1](https://arxiv.org/pdf/2312.06550v1)当前字节哈希分别为 `53de17f0535da6ab4570c6f83024950ce086d5533c0184e29edb93fb4e3c794e`、`5a9ecacb0997e0a30cb810c34095352327a975a1a3739db22279ac59ee7473a7`；不同哈希不证明实质差异。针对作者 PDF 的 [12-10 至 12-12 CDX](https://web.archive.org/cdx/search/cdx?url=www.llm360.ai%2Freports%2FLLM360-Towards-Fully-Transparent-Open-Source-LLMs.pdf&matchType=exact&from=20231210&to=20231212&output=json&filter=statuscode:200)无捕获，不能用现在链接证明前一日 PDF 公开。先定点比两份 PDF 的新对照与博客已公开命题；若没有增量，把发布/同一贡献去重；若新证据存在且无更早正文证明，按本窗初次 arXiv 正文再判断。不要要求重审其他家族。
- **Vista-LLaMA：** 同意 Seed 目录时间与提交日重合只作线索，不能压过已找到的实际新榜和跨日区间；留本窗日期缺口，真实公告窗另处理。机构 US/CN 缺列表、跨栏重要修订及全部候选深度仍未验收。
