# 2023-02-21 尾批准入与更版独立回执

复核者：Lagrange（非 02-21 作者）。范围仅为请审尾批及追加两个重要更版，不重审首批、Books 实物或整个日报。独立读取 [同期原始公告](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)本地原响应，重算 SHA-256 `42f1f8c831302e57f820a60ff89eb35346daa21c96d1aa36a7cb77e14cf065dc`，核下列清单序号；使用页内 Mon, 20 Feb，而非回放时刻。只检查具名条目及对应受影响段，未扩扫 445 条。

| 条目 | 独立结果与采用限制 |
| --- | --- |
| New #109 [Explicit and Implicit KD v1](https://arxiv.org/html/2302.08771v1#S2) | 准入。§2.1–2.3 分开替代样本入选、教师伪标注的类过滤与显式/隐式蒸馏；§3.2/Table 1 固定 300K、200 epochs、三次平均，过强过滤反侧真实存在；Table 3 Tiny 在 CIFAR-100 还低于 DFND。可说原训练样本不可用，不能写没有数据、教师查询或制备成本。 |
| New #116 [MixNeRF v1](https://arxiv.org/html/2302.08788v1#S3) | 准入。§3.2–3.4 不是只增加深度 loss，先把 ray 建模成混合分布，再由深度与重设权重改概率读出；§4.3/Fig. 5 中加入深度后 RGB 仍有雾状伪影，不能把最后一档全算给深度。仅证稀疏输入的新视角重建，不把 ray 样本数或同设置称为实测墙钟或几何真值。 |
| New #153 [Referential Communication v1](https://arxiv.org/html/2302.08913v1#S4) | 准入。§3.2/§4.1 Table 2 与 §4.3 Fig. 2 的实验主体是冻结视觉特征后适配的读写投影；匹配的六种骨干配对、留一适配及离散通道不是自然语言 Agent。群体协议没有明确更快，留一连续情形平均在部分发/收分项也低于一对一；可靠性差异比均值优越更接近作者的有限结论。 |
| New #173 [LaGoNN v1](https://arxiv.org/html/2302.08957v1#S3) | 准入。先从训练样本近邻制备分类器输入而非直接以邻居投票作输出；§4.1/§5 的标签先验为受测训练人口，不等模型对任意漂移鲁棒。§5.2/Table 5 的数含 1,000 个训练样本及 51,000 推断例，不报单请求时延。额外编码、字符串长度和邻查都付费；未打开具体样本文本。 |
| Replace #279 [FQ-ViT v3](https://arxiv.org/pdf/2111.13824v3)→[v4](https://arxiv.org/pdf/2111.13824v4) | 重要纠错。§3.2 Eq. 10 的分母实从 `s` 改 `2^K s`；App. A.1 Eq. 31 除 `abs(A)` 还改为 `b-1` 分配符号位，Eq. 34 回乘 `sign(A)`。不要由 `log|A|` 覆盖零值，也不声称作者旧实现按错公式运行或新版本改性能实测。 |
| Replace #344 [Kernel view v1](https://arxiv.org/html/2210.05643v1)→[v2](https://arxiv.org/html/2210.05643v2#S6) | 重要评价差分。v2 官方版序与同期 #344 对齐，v3 是 05-03 提交。v2 §6 Table 1/§6.2–6.3 核到 11/14 的代理可比、9/14 判为核行为，包含表中括号的边缘设置；RoBERTa-base、手工提示与 16/64-shot 的协议不可抹平。AG News 是可比不保证实际微调轨迹的反例，脚注解释学习率，不是独立控因果。v1 已有 SignGD、LoRA 和相关诊断，不重复计。 |
| Replace #380 [Sparse Upcycling v1 Fig. 3](https://arxiv.org/html/2212.05055v1#S4.F3)→[v2 Fig. 3](https://arxiv.org/html/2212.05055v2#S4.F3) | 重要比较差分。独立对照两版图件，右侧 SuperGLUE 的点和 dense 参考线均变，不只是坐标缩放；App. A.2.1 明写每点三次均值，**不是新增方差或显著性**。小预算 Base 点仍有反侧；横轴只计追加预训练 TPU-core-days，保旧 checkpoint 与实际比较协议。Fig. 4 的 120% 和复制专家的旧机制不重报。 |

日期保留：New #143 [CreamFL v1](https://arxiv.org/html/2302.08888v1) 具实质机制。独立走精确 ID 的 OpenReview API/API2 仍是 `ChallengeRequiredError`，目标窗前 Wayback forum CDX 空。[官方另一参考 PDF](https://openreview.net/references/pdf?id=dIZ6LlUuis#page=1)已读到同一机制正文，但它标称已出版的 ICLR 2023，不提供精确早公开边界。因而维持保留，不把身份证据当日期证据；有可核的同期公开历史/早原稿或本窗实质变更证据才重开这一项。

范围排除：Cross #230 [Tensorized Optical Fusion v1](https://arxiv.org/html/2302.08744v1#S3) 的张量低秩融合与光学模拟足以说明情感任务上的原型，不足以改变本项目主线的成本判断。**请改作者侧记的“相同估算硬件量”**：正文称相同要求，但 Table 1 的 MZI 为 1540/1691，级数为 20/16；不能写各项相同或将模拟 MAC/J 单独归因某算子。

具名排除复检：#306 的 v2/v3 逐页抽文规范空白后只剩题头；#400 v1/v2 新致谢、排版移动；#403 v2 新展望（PFGM/PFGM++）及文献，不见对应新试验；#442 仅标头/版本差；#443 v2 明确使用的是可取得的 GPT-3.5 迭代并调整文字，但达到准入的新增比较不成立。注意作者发现记录尾表的旧句仍说 #344 比 v2/v3、#380 为“新增方差/重复性口径”；以实际 v1→v2 的上述证据替换旧停点。未复核其他排除，不作日级通过。
