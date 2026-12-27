# 2023-03-30 Daily：New/Cross 独立证据复核

复核者：Laplace（非作者）。与[前十项及 #315 回执](NEW_FIRST_TEN_INDEPENDENT.md)合计覆盖实写的 25 项首发及 1 项同家族新增论文证据。其余十五项的证据与下列两处实际修正均已回读通过。四项实际 Replace 及其影响性排除归 [Pauli 的回执](ADMISSION_REPLACE_INDEPENDENT.md)，本附件不重复其范围。

## 本次范围

从 [03-30 实际 §3–§4](../../30/README.md)向确版逐项回溯；两份同窗公告的三个页头均为 Wed, 29 Mar 23，定点核号码、身份并读完十五份精确 v1 摘要（直接请求 `/abs/<id>v1` 均 HTTP 200），下列证据在同版 PDF 或其文本中与实写读数/结论交叉检查。新旧 30 个候选表标签与证据小标题按顺序一一匹配。原榜 570 只是公告的发现范围；从三份 DataCite 保存响应重算 300/300/158，末页无 next，去重后 758，与原公告和主题筛选的证据角色分开。未看整榜正文、未取媒体、未读受限操作内容。

| 榜号与确版 | 实写证据裁定 |
| --- | --- |
| #132 [qEUBO](https://arxiv.org/pdf/2303.15746v1#page=5) | 通过。§4 Theorem 1 是无噪声最优集合的包含方向，Theorem 2 才用 logistic 参数给相对无噪声最优的差额界；§5 渐近结果与 qEI 停滞例各有条件，不能转成一般交互策略或 RLHF 结论。 |
| #144 [Ecosystem Graphs](https://arxiv.org/pdf/2303.15772v1#page=10) | 通过。资产类型、技术与组织依赖、声明与注释缺失分别建模；2023-03-16 是统计截点，不是发行日。§3.6 的 None/Unknown/Unannotated/N/A 支持不能以空边断言无依赖。Ch59 覆盖资产身份与有证据的 lineage，同家族说明不再计。 |
| #149 [HOICLIP](https://arxiv.org/pdf/2303.15786v1#page=7) | 通过。Table 5 的 32.72/34.13/34.54/34.69 确为逐步加入的 full mAP，不是完全因子归因。仅普通图像的局部人—物关系读出与汇总评估，不取素材或作身份判断。 |
| #151 [KERM](https://arxiv.org/pdf/2303.15796v1#page=8) | 通过。Tables 5–6 的 REVERIE 受控仿真看对象名与检索事实、区域数；46.98/49.73/50.44 与九区回落 48.99 的比较成立。不能授权实际动作或缩减导航成本，Ch26 区分取得证据和完成下游动作。 |
| #156 [Kernel Interpolation](https://arxiv.org/pdf/2303.15809v1#page=5) | **实际修正通过。** §2.3 定义 \(X=(x_1,\ldots,x_n)\) 为全体训练输入；正文现明确 Theorem 3.1 是给定这一训练样本集合时，按输入分布积分的平方 \(L^2\) 误差的条件期望下界，且以随机样本高概率成立，不是固定测试点的逐点误差界。非退化噪声等假设、只束收敛速率与不跨其他核/网络的限制保持。 |
| #196 [Projected Latent Distillation](https://arxiv.org/pdf/2303.15888v1#page=8) | 通过。Table 2 的 84.2/84.8/80.5/10.7 同为十任务 SplitCIFAR100，不同辅助数据规模与增广不能归给单一因素。无需原始旧样例不等于无需教师交互、投影、传输或隐私验收。 |
| #231 [MSc-iNCD](https://arxiv.org/pdf/2303.15975v1#page=6) | 通过。Table 2 五步 C100 的 Baseline++ 最终 67.7、遗忘 12.3，而联合冻结 68.6、10.5 有历史可见性；与可部署同预算比较不能互换。 |
| #260 [Unmasked Teacher](https://arxiv.org/pdf/2303.16058v1#page=5) | 通过。Table 4 其余 50% mask 固定的视频 60→80% 工作点，内存 35.6→18.6，准确率微升；更高 mask 工况不是单调。该表不包冻结教师先验成本，不采样本视频。 |
| #270 [LinK](https://arxiv.org/pdf/2303.16094v1#page=8) | 通过。Table 6 的小核/朴素大核/LinK 69/139/87 ms 与 Table 7 检测 73/109 ms 分开。只采用普通稀疏算子及其成本反侧，不将更大感受野等同小核净加速或制定真实运动操作。 |
| #277 [Variational Text-to-Image](https://arxiv.org/pdf/2303.16105v1#page=6) | 通过。Table 1 同 StyleGAN2/COCO 对照 FID 18.04 对 13.22，Table 2 的 30% 配对 LAFITE 与无配对本法的 Simtxt 0.8385 对 0.6237 是不同配对工作点，不可与表 1 拼成同预算全面获益。 |
| #285 [Cross-Task Inconsistency](https://arxiv.org/pdf/2303.16133v1#page=7) | 通过。OFA-Large Table 1 的 64.7→69.5 与 82.6→82.4 分属跨任务一致性与单任务读数，不能把两者当成一个分数；Ch66 实际承载在给定人口和任务定义下评估不同属性。 |
| #308 [Visual CoT Diffusion](https://arxiv.org/pdf/2303.16187v1#page=5) | **实际修正通过。** 正文现写 §5/Table 1 的真实条件 oracle 为去掉辅助采样后的参考对照，而非 FID 上界；ImageNet 的本法 18.1、oracle 19.7 正是反例。AFHQ 三个读数、每个辅助训练另用单 V100 一日、语义 latent 非可审推理链均正确。 |
| #313 [SparseNeRF](https://arxiv.org/pdf/2303.16196v1#page=8) | 通过。Table 4 的 PSNR 19.08/18.45/19.86 与 depth error 10.1/8.9/6.3（同 \(10^{-3}\) 单位）保留缩放与排序反侧；局部相对序非绝对米制校准或运动可达性。 |
| #319 [Diffusion Classifier](https://arxiv.org/pdf/2303.16203v1#page=5) | 通过。固定扩散模型的带噪评分近似不是精确似然；v1 Table 1 留 MNIST 17.4 / 目标有标签特征分类器 98.1 / CLIP 62.6 及 ObjectNet 38.56 / 68.5。控制基线训练权限，不采次版或独立 Imagen 论文来修补。 |
| #330 [Speech De-warping](https://arxiv.org/pdf/2303.15669v1#page=4) | 通过。Table 3 两个配对切片的 MCD 11.37→10.79 与 10.88→10.40 是声学谱差，不是听感、理解或运行验证。只审普通表征、不下载声音或生成音频。 |

## 准入门槛抽检

- [#71 Typhoon v1](https://arxiv.org/pdf/2303.15619v1#page=5)：确版普通文本评价含 MRPC 和 CoLA，实际新梯度 mask 有机制线索；暂排理由是现有比较不足以给出比已有整词等 mask 更可靠的选择，不把摘要中的 MRPC “接近”写成全面改进。只有更强、同预算的任务对照才复开。
- [#133 TabRet v1](https://arxiv.org/pdf/2303.15747v1#page=3)：未见列可以单独用重建损失校正输入 token，确有一般表示机制，不宜写成仅换领域指标。原稿验证与消融仍限公共健康/医疗人口，项目不消费医疗结论；另找到 [同核心 ICLR Workshop 审稿版](https://openreview.net/references/pdf?id=tw1nBH78K#page=7)和 [正式工作坊原件](https://openreview.net/references/pdf?id=QBiuudeCxG#page=1)。OpenReview 的 [具名记录 API](https://api.openreview.net/notes?forum=qnRlh8BdMY)实取 403，未绕过，不把提交、聚合时间或 workshop 名称当早公开依据。保持不入；取得带日期的早稿证据或可界定的通用场景新差额再定点重开。
- [#238 Video Summarization v1](https://arxiv.org/abs/2303.15993v1)：完整题摘要只给任务级蒸馏及帧排序的相关性读出，未证设计上新的跨模态/基础模型机制或其他任务迁移。#91 明确领域题名排出主线，未打开正文。上述是按门槛抽样，不代表其他宽榜内容全量经过证据审查。
