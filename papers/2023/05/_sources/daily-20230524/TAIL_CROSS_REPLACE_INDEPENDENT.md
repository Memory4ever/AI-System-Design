# 05-24 尾部独立确版：三 Cross、九 Replace

复核者：主协调，非日报作者。本次公告日期为北京 05-23。三 Cross 中精确 v1 的 DataCite `arxiv.content`/findable 登记分别为 [12708](https://api.datacite.org/dois/10.48550/arXiv.2305.12708) `2023-05-23T01:40:04.000Z`、[12887](https://api.datacite.org/dois/10.48550/arXiv.2305.12887) `01:44:18.000Z`、[13128](https://api.datacite.org/dois/10.48550/arXiv.2305.13128) `01:50:03.000Z`；三条唯一提交均在 05-22 14:00 ET 截止前，名义最早界均为 05-23T00:00Z，实际最晚界同落北京 05-23。不能从 Cross 单独认定首公开。修订核对双原榜与各公开版本页，不用提交时刻替代公告。

| 原榜项及版本 | 实际证据和处置 |
| --- | --- |
| #819 [ViT-TTS v1](https://arxiv.org/pdf/2305.12708v1#page=6) | §3/§4 Table 1 用普通文本到语音实验验证视觉条件和改变去噪骨干的分责。去掉预训并保持其他条件，约 41.36M Transformer-B 对 42.3M WaveNet 未见声学环境 MOS 3.90±.07 与 3.78±.12；不可将标注区间作显著性证明，最大 Transformer 档为 115.12M。限同一合成声场、视听资料、去噪与声码器路径，不推通用语音或速度；2+2+2 标准，仅报告，不生成或播放样例。 |
| #832 [ZS-MSTM v1](https://arxiv.org/abs/2305.12887v1) | 完整摘要是给普通 3D 手势动画任务迁移说话风格的专用多模态约束；未给改变通用多模态基础模型或 runtime 的差额。按范围关闭，不读无关附件。 |
| #841 [GSURE-Diffusion v1](https://arxiv.org/pdf/2305.13128v1#page=5) | §§3–4.1/Eqs.9–11、Table 1，已知线性测量、加性高斯噪声、足够覆盖的随机投影时，用投影风险的估计训练不见无噪真值的去噪器。32² 灰阶图、10k 生成样本，轻度模拟损坏在 10 DDIM 步 FID 18.77 对 oracle 21.99，但 100 步 8.82 对 6.84；更严重时恶化。保可识别性、已知退化和代理估计成本；不是对任意真实坏数据的自动修复。2+2+2 标准，仅报告，只取普通图像验证。 |
| #861 SHARP [v2](https://arxiv.org/pdf/1911.01258v2)→[v3](https://arxiv.org/pdf/1911.01258v3) | 已有的 LSTM/GRU accelerator、可切分向量与 DeepBench 配置在后版主线保留；新版缩排和对比描述没有证实可采用的 LLM 或系统设计增量。与同名 in-network collective 无关，不重计。 |
| #919 CombLM [v1](https://arxiv.org/pdf/2205.12213v1)→[v2](https://arxiv.org/pdf/2205.12213v2#page=4) | v1 是翻译模型混合用于释义的实验，不可拿 v1 疑似同义当覆盖。v2 在目标域只调小 LM，大 LM 需可见 token 概率，学组合置于读出端。Table 1 OPT-1.3B FT 与 OPT-30B 的 Enron PPL 3.30/5.53，固定平均反退 3.47，熵标量组合 3.24；Amazon/FreeLaw 的训练量另列，oracle 使用不可得选择，有限已对齐词表及概率读出。真正重要改版，保仅报告（不能从这项推出能接只给文本的闭源 API、权重完全对齐或 RAG 性能）。 |
| #988 DiffusionDB [v2](https://arxiv.org/pdf/2210.14896v2)→[v3](https://arxiv.org/pdf/2210.14896v3) | 数据主规模、文本图像配对来源和 prompt 长度截断都不是当前新增。后版展开数据选取、语料/协议的局限及展示，未证实改变训练设计或本项目要采用的独立普通对照；不重计、不采任何不相关的内容或筛查示例。 |
| #1007 MEAL [v1](https://arxiv.org/pdf/2211.08358v1#page=10)→[v2](https://arxiv.org/pdf/2211.08358v2#page=8) | 五任务五 runs 的 Table 4 确认各行还是 73.9/72.7、72.6/71.8、72.0/71.1、71.6/70.7。标签比例与主动选择的反侧早有实测，当前只重述分工/报告形式，不重计。 |
| #1078 Meta Prompt Initialization [v1](https://arxiv.org/pdf/2302.08143v1)→[v2](https://arxiv.org/pdf/2302.08143v2) | 两版均 29 页，相同初始化和跨任务主要对照；v2 个别排版/文字，不改变已知 few-shot 条件和采用命题。只比较当窗 v2，不拿 11 月版本回填。 |
| #1122 SUPMER [v2](https://arxiv.org/pdf/2303.12314v2)→[v3](https://arxiv.org/pdf/2303.12314v3#page=16) | 旧方法和正文结果不重复；新增 A.4 的 Table 6/7 与设置提供实际差额：QNLI 去 curriculum 62.6 高于完整 61.7，SST-2 86.8 低于 87.3；另披露约 140 GPU h 与重复种子。不能称所有模块对每项都必需，报告版差和资源边界，不改书。 |
| #1130 HoloDiffusion [v1](https://arxiv.org/pdf/2303.16509v1#page=8)→[v2](https://arxiv.org/pdf/2303.16509v2#page=8) | 两份 Table 1 的无 bootstrap 平均 FID 278.7、有 bootstrap 104.9 与视角一致协议相同；保已知相机条件，不把增大 PDF 文件、图像打包或格式当新实验。不重计。 |
| #1133 REMEDI [v1](https://arxiv.org/pdf/2304.00740v1#page=9)→[v2](https://arxiv.org/pdf/2304.00740v2#page=9) | §6 Table 5 由 v1 的三条件改成主要在 CounterFact 普通先验/上下文，以 fact probe 与 shortcut 校准；v2 先验 shortcut φ=.43 对 REMEDI .26、上下文 .21 对 .24，单纯 F1 不同意义，随机模型在先验 F1 .54 但 φ .09。收重要诊断更版，限普通知识编辑的防御性回归，不输出诱导细节，不推机制被完全识别。 |
| #1138 RRHF [v1](https://arxiv.org/pdf/2304.05302v1)→[v2](https://arxiv.org/pdf/2304.05302v2#page=9) | v1 已有排序损失和可混合采样策略；v2 §4–5/Table 8 增加固定候选与在线更新、推理一次与 best-of-n 的实际比较。新增高 reward 的一行 −.86（PPL 19.76）依赖 KL 与参考模型；不将上线/固定样本的生成成本配平、不说完全不用 RL-style runtime。收明确的重要修订仅报告，不重复记方法首发。 |

独立结论：两 Cross 及四个重要差额建议入当窗候选（其余明确不重计）；日报作者将选择的同一主张写入正文并对照本记录后可以复用此复核。未覆盖当日另九个待裁 Replace 或其余候选。
