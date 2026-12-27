# 05-25：Cross #576 和前九个具名 Replace

独立复核者为主协调，非日报作者。北京 05-24 窗；八/九组版差适用原榜 Replace，#599 在辨认真实范围后停止。此处不代其余版本、候选终审或整日验收。

| 条目 | 确版原件、差额及处置 |
| --- | --- |
| #576 [序列级知识蒸馏 v1](https://arxiv.org/pdf/2305.13899v1#page=4) | [精确 v1 唯一提交](https://arxiv.org/abs/2305.13899v1) 05-23T10:24:07Z，纽约周二 14:00 截止前，最早界 05-24T00:00Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.13899) `arxiv.content`/findable 登记 05-24T01:14:16Z，两界同北京 05-24。§§3–5/表 1 比较保存同样的 1% iCaRL 记忆下，音频、逐 token 与语音→意图整个生成序列蒸馏。SLURP-3 无 KD 与序列 KD 的 AvgAcc 71.49/76.12；逐 token 的 F1 61.88 略高于序列 61.50，WER 28.82/28.56 另分。限受测 ASR/意图分类，不用音频、不证明任意模型防退化，2+2+2 标准，仅报告。 |
| #599 [The Limits to Learning a Diffusion Model v3](https://arxiv.org/abs/2006.06373v3) | 题名的 diffusion 并非生成扩散，摘要及本文范围指 Bass/SIR 传播模型的参数辨识。按非本项目技术主题关闭；不跟进领域过程或操作部分。 |
| #656 DiGress [v3](https://arxiv.org/pdf/2209.14734v3)→[v4](https://arxiv.org/pdf/2209.14734v4) | 双版 22 页，离散转移公式处明确符号转置和逐元素乘的说明；沿用普通抽象图的实验与算法，没有新模型机制。只核普通图，不收科学应用。不重计。 |
| #658 Zemi [v1](https://arxiv.org/pdf/2210.00185v1)→[v2](https://arxiv.org/pdf/2210.00185v2#page=8) | v1 已有多任务半参数和噪声检索融合。v2 新 Table 3 使信息量取舍可见：ZemiBase 七普通任务均值 50.9，去 tanh gate 49.9、30 个 augmentation 49.8（后者还标了冻结 augmentation encoder，不能只归数量）。取得检索、编码、融合有总费；仅报告重要修订，不推广检索越多越好。 |
| #662 WavSpA [v2](https://arxiv.org/pdf/2210.01989v2)→[v3](https://arxiv.org/pdf/2210.01989v3#page=17) | v3 新把三种自适应 wavelet 的效果、附加参数和 latency 分开，Table 8 的 text 小段 Ada/Ortho 推理分别 112.16%/119.38%，Lift 66.61%；不是所有小波邻接做法都更快。§4.4 另用随机初始化 BERT-base 的 LEGO 14/20→末六位置普通链长任务，三 runs，不将此推广自然语言推理或端到端模型。只报告新增对照。 |
| #680 Chinese CLIP [v2](https://arxiv.org/pdf/2211.01335v2)→[v3](https://arxiv.org/pdf/2211.01335v3#page=17) | 旧中文图文对齐、ICinW 和否定限制已有。v3 A.6/Tables 13–14 新 ONNX FP16 / TensorRT 转换与分别计时。ViT-L/14@336 的视觉 PyTorch→ONNX 47.11→48.40 ms 反慢，TensorRT 31.59；文本时长是另一分母/模型分支。制备、质量验证及服务包含项另算，不言跨模型统一增益；仅报告重要修订。 |
| #686 Paella [v1](https://arxiv.org/pdf/2211.07292v1#page=7)→[v2](https://arxiv.org/pdf/2211.07292v2#page=8) | v1 已有量化 latent、重复去/加噪和受限步数比较；v2 §3.4/Alg.1/Fig.4 细化按随机位置回到初始噪声的对照，v2 主表明确开放语料的 1B 型号、12 次采样、COCO 256² FID 11.07；旧 573M 表同时列另一个语料/对照，不能相减归为单操作改善，也不拿旧 A100 8-step 图作新版本机制的墙钟。仅记录制备、设定和采样方案的重要更版，不改书。 |
| #697 Opinion Summarization [v1](https://arxiv.org/pdf/2211.15914v1)→[v2](https://arxiv.org/pdf/2211.15914v2) | v1 Table 9 的 Amazon/Yelp 语义泛化与新 Table 8 读数同源，如 Q `.339/.406`、G `.582/.654`；v2 补列 Few-shot 及实验设置、一个更长局限。虽有局部补报告，未形成独立开销或机制变化，持续区分词汇/蕴含/人评，不重计。 |
| #702 QEBVerif [v1](https://arxiv.org/pdf/2212.02781v1)→[v2](https://arxiv.org/pdf/2212.02781v2#page=31) | v1 已有量化与全精的差分可达性、符号区间和完整验证器。v2 Appendix E/Table 3 补较宽条件和更深 MNIST 模型；防御性质量保证的新增实例显示较大模型可在资源预算内无法给出任何证书，不能从“未证”推出通过或失败，亦不等通用 LLM 验证。只收健全性与可验证覆盖/成本的反例，不输出任何绕开保护或生成失败的细节。 |
| #707 Multi-View KD [v1](https://arxiv.org/pdf/2212.09409v1#page=7)→[v2](https://arxiv.org/pdf/2212.09409v2#page=7) | 原有多标注者蒸馏及 F1，v2 Fig.2 新按同种子给校准对数似然，Table 1 新报告这些软标签相对 gold 的 accuracy。普通序列 POS/推断的最优聚合并不固定，软分歧及分类精确率是两种义务；任务内分母、OOD 与标签制备成本均保。不采用其它领域样例。收作评价证据重要修订，仅报告。 |

结论：建议收 #576 和六项重要修订；三项关闭，日报按同一窄命题写回后可复用该分项复核。
