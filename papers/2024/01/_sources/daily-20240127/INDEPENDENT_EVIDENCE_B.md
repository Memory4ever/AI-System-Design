# 2024-01-27 独立证据回执 B

复核者：主协调者（非日报作者）。继续[首批八项](INDEPENDENT_EVIDENCE_A.md)，本轮为 §4 其余十四项原记录。逐项使用精确 v1 题摘及直接影响命题的方法、表图或定理，不扩全文。New 位置核自[当窗官方原榜](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new)，#309 核精确 DOI 日期组合；不处理窗外日报。

| 原材料 | 独立裁决 |
| --- | --- |
| [DeepSeek-Coder §4.3/Table 7](https://arxiv.org/html/2401.14196v1#S4.SS3) #215 | 同 BM25 512、全长 2048、输出 50；Java 17.72 对 16.64、Python edit similarity 66.51 对 66.65。固定 [2023 README](https://github.com/deepseek-ai/DeepSeek-Coder/blob/b71adabb8cbeeded9aa77450bbedfc56e45087a6/README.md#data-creation) 已披露排序、拼接及去重；本窗增量只采同条件评估的对照，不重记方法，也不由这项对照证明绝无数据污染。 |
| [Calibration Gap §§3–4/Figs.7–8](https://arxiv.org/html/2401.13835v1#S4) #59 | 模型 AUC .751/.746，与只读解释的参与者评分及 ECE 分开；提示调整后的置信改善不等于实际决策改进。仅报告实验限定。 |
| [WebVoyager §§4–5/Tables 1–2](https://arxiv.org/html/2401.13919v1#S5) #91 | 人评 55.7 与自动 58.3、判定一致 85.3 分母/含义不同。访问树、画面、工具输入随路径变化，不是屏幕这一变量单独提高能力。Ch66 的环境覆盖与独立终点已经区分，保留本报告而不再写入。 |
| [UALA §§3、5/Table 2](https://arxiv.org/html/2401.14016v1#S3) #140 | 多次估计明确取测试集全体的平均；单次用训练校准子集，不能用一条线上阈值描述两者。EM 39.2/工具 403 为一个设置，gold backoff 不等升级真人。 |
| [CompactifAI Figs.1–3](https://arxiv.org/html/2401.14109v1) #180 | SVD 约束内部 bond，训练的前后向及 Rouge 在 XSum/Gigaword 上限定；8×A100 的训练实验不能推出低时延 serving。2023 年专利优先权不是公开论文，保留具名更早等实验才重开。 |
| [RomanSetu §§2–4/Table 2](https://arxiv.org/html/2401.14280v1) #246 | Table 2 固定 tokenizer 比 Hindi 两种转写，不能冒充改变词表或无损语言能力；迁移/微调/shot 的任务表不是相同成本。Ch11 已承载 API 表示与长度权衡。 |
| [Deconstructing Diffusion §3/Table 1](https://arxiv.org/html/2401.14404v1#S3) #296 | 类条件去掉时 probe 57.5→62.1、FID 11.6→34.2；感知监督去掉时又有 probe 回退，累计消融留在其原顺序。不把 probe 当生成指标，也不独立归因累计变项。 |
| [Multimodal Pathway §§3–4](https://arxiv.org/html/2401.14405v1#S4) #297 | 同序/反序配对是检验层次的受限对照；Table 3 明标 0.8% 为相对值。各视听评价不合并，不用 ViT-B 外推 LLM。 |
| [Temperature Sample Efficiency §§2–3](https://arxiv.org/html/2401.13875v1#S2) #309 | 密度估计与参数可识别性不同，对特定 Gaussian 专家与 M-estimator。精确 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2401.13875) 的 `registered`、登记方及最早公告界均归北京时间 01-26；不是 Cross 的日历推测或 Transformer 门控定理。 |
| [TPD §3–4/Tables 1–2](https://arxiv.org/html/2401.13849v1#S3) #66 | 验证错题收集后制作离线可读约束，部署不再调用教师不等无需准备或额外 token。保留任务内、固定模型与提示替换对照。 |
| [StyleInject §§3–4/Table 1](https://arxiv.org/html/2401.13942v1#S3) #107 | 路由加输入相关的方差调节，LoRA 学习率对齐，full UNet 不同；不把比较视为同参数量同机制，只限视觉生成。 |
| [BootPIG §§3–4/Fig.2/Tables 1–2](https://arxiv.org/html/2401.13974v1#S3) #121 | reference U-Net 与目标 Attention 路径必须先训练好，不是运行时无需参考。三类相似度不可合成身份安全或同总预算。 |
| [ICE §§3–4/Tables 1–3](https://arxiv.org/html/2401.13996v1#S3) #130 | 经规划参考和可执行经验分路比较；同分布小任务与历史制备成本未计，不能把观察到的模型调用替换率外推到自治成功。 |
| [Unitxt §§3–4/Fig.1、STS-B](https://arxiv.org/html/2401.14019v1#S3) #141 | 文字模板、目标模型格式、反格式器和指标按 task schema 组合，示范可复用性而非效率或不同评估互换。 |

另外核了以下排除反侧：#432 的 [v1 §4.6/Table 4](https://arxiv.org/pdf/2308.01154v1)与 [v2 §5/Table 2](https://arxiv.org/pdf/2308.01154v2)，95% 训练轮次的 full 行 29/141→39/137，但是 decoder-only 60/426、1 head 25/225、无位置与无注意力失败分母不变。排的是这个修订没有改变原 ablation 结论，不以“小模型”本身否定贡献；同一时期母事件不得重记。#489 安全评估修订不是普通格式变化：v2 新增独立功能约束的[识别回执](INDEPENDENT_EVIDENCE_C.md)，须进入当窗候选，不能把以上十四项通过当日级验收。
