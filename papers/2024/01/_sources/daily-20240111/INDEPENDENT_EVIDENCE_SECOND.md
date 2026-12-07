# 2024-01-11 Daily：第二批独立准入与证据复核

复核者：主对话，非 01-11 日报作者，2026-12-03 北京时间。对读 [原榜/确版/具名差分记录](DISCOVERY.md) 与实际 [§3–4](../../11/README.md#3-候选与判断)。九项首发/发布与三项修订符合下列范围；两处指出的文字需对照修复。未验收全日或 Books 写后。

| 对象 | 独立证据及处置 |
| --- | --- |
| N81 Quantized Diffusion Personalization | [v1 §3.3/Table 1](https://arxiv.org/html/2401.04339v1#S4.T1)确有一个时段训练、全程使用与按段训练并切换两个方案，local CLIP-I 和 CLIP-T 不给同方向赢家。只用局部画质与 scale 责任分离，不以制品大小推生成峰值或全链成本。仅报告，无新 Books 设计。 |
| N147 ReCo | [v1 §§4–6/Table 3](https://arxiv.org/html/2401.04514v1#S6.T3)的 77.2/85.1/83.1 同属 CoNaLa 的 UniXcoder 对照，原查询/文档互有关联，删除原文一次没隔离单侧贡献。已有 Ch76 的生成辅助表示与原文身份分开；不采代码生成或运行证明。 |
| N155 Agency through Negotiations | [v1 §4/Tables 1–4](https://arxiv.org/html/2401.04536v1#S4)确分自玩和通过门槛才交叉运行；完成率与完成条件下效用另有分母，受陪测模型和运行次数影响。仅普通模拟与聚合论证，不取操作策略、不作真实操控能力估计，留报告。 |
| N169 EDA-DM | [v1 Tables 3–4](https://arxiv.org/html/2401.04585v1#S4.T3)分别固定重构算法、固定校准来源，TDAC/TSC 和 FBR/块级数字符合本稿；不能拼成同一次联合消融，画质也不能替代实测算子、GPU、规模和时延。已有 Ch49 的校准入口和目标区分。 |
| N181 DebugBench | [v1 §§2–3/Fig. 5](https://arxiv.org/html/2401.04621v1#S3.F5)只采用良性任务的错误类别、模型反馈差异和聚合；4,253 是受控数据，低于、等于或高于不证明生产漏洞过程。可见测试加反馈与真正测试通过须分开，不提供攻击或弱化检查。仅报告。 |
| N210 Editing Can Hurt General Abilities | [v1 Figs. 3–6](https://arxiv.org/html/2401.04700v1#S6.F5)逐项限定单批/顺序、多次编辑、大模型或小模型的对照。一般能力的退步说明原任务回归不能被局部编辑正确代替；不把不同方法拼成相同预算。仅报告，其余通用原则已有评价归属。 |
| N211 HiRace | [v1 §V](https://arxiv.org/html/2401.04701v1#S5)3,480 与 5,105 次是不同切片，后一只大图。**请补直接反侧：第一组 2,076 个注入的竞态漏 215 个，约 93% 的说法应注意数学上 1−215/2076≈89.6%；作者原文称 93%，仅采用原计数并标注百分比/分母不闭，不以无误报作零漏。** 不采注入方式、操作或自动攻击，只采防御性验证与成本，留报告。 |
| C244 ZEST | [v1 §4/Table 1](https://arxiv.org/html/2401.04511v1#S4.T1)14.8/14.6 和去 F0 的 14.9 是作者所测 CER，不是表达或身份分；仅采用普通音频的非操作性聚合。已有 Ch23 条件分离，不引申个体模仿、真实说话者保真。 |
| GPT Store | [发布原稿](https://openai.com/index/introducing-the-gpt-store/)和[同日 Team](https://openai.com/index/introducing-chatgpt-team/)支持公开与私有分发、builder 核验和两种审核。Team 政策不证底层执行；收益/增强 Enterprise 管理为将来，不记已部署。仅报告，别把后续网页的现行 UI 或 2025 更名倒填。 |
| Auditing Synthetic Data v3 | [v2](https://arxiv.org/html/2304.10819v2)已有审计框架；[v3 Table 3](https://arxiv.org/html/2304.10819v3#S1.T3)新增自然图像分类评估，**请把“v1/v2”明确写作 ImageNet v1 / ImageNet v2 两套评测集，二者都在论文 v3 表中**。零噪声与 0.5 噪声的正反结论保留，别混 Top-1/Top-5 或拓展至专域。已有 Ch66 分布/任务条件。 |
| Risk Assessment v2 | [v2 App. A](https://arxiv.org/html/2310.07132v2#A1)比较 5K 样本、5 bootstrap samples 的计时，数值 32.01±4.51 与 254.99±16.76 秒成立；R-SSD Kendall τ 是秩比较，与求解耗时不是一项。分数映射和 judge 判据不作人工真值，不报普遍运行倍率；仅报告当窗重要修订。 |
| PaperOwl v2 | [v1](https://arxiv.org/html/2311.18248v1#S5.T6)→[v2](https://arxiv.org/html/2311.18248v2#S5.T6)均重读：T1 规模、T3 CIDEr、T6 固定 224 不裁剪的 r1/r2 方向均改变，不由跨版变化归因单一数据或 Visual Abstractor。仅报告评测表更正，无 AI for Science 操作或泛化结论。 |

这批不授 Books 写入。具名 G-Meta 与 MERA 具有明确早期家族证据，当前仅待对比实质版本差分，不按本窗首发。保留精确重开条件，不进入正面技术证据或统计。后续来源/排除仍需按实际范围确认。
