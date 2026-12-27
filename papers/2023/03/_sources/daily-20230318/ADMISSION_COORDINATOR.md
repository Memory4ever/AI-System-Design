# 2023-03-18 Daily：独立准入差额

复核者：本对话协调者（非该日报作者）。本记录只校准准入、事件和待审证据，不代最终 §6。窗口为北京时间 2023-03-17 全天，复取当日[原公告保存件](https://web.archive.org/web/20230318190753id_/https://arxiv.org/list/cs/new)或核原响应及精确版；New、Cross、Replace 节均为 Fri, 17 Mar 23；Cross/Replace 不用题录登记代替。

| 原公告 | 继续证据审阅的条件 |
| --- | --- |
| New #25 [SelfCheckGPT](https://arxiv.org/html/2303.08896v1#S6.SS1) | 继续。实际 v1 按 `text-davinci-003` 的温度 0 主答和温度 1 的 20 样本分开，实验 65 篇/526 句；过滤全幻觉后 41 篇/322 句，报告事实/非事实 AUC-PR 应分母分开。v1 是 BERTScore/MQAG 等，不回填后版的 NLI/Prompt。只能作排查信号；加候选、打分或人工真值另计，不以同源一致证明事实。 |
| New #28 [VVS](https://arxiv.org/abs/2303.08906v1) | 继续。冗余视频的帧抑制/软重权改变 video embedding 的检索代价，不是用标签阈值过滤整个视频；读 compact/帧级同预算和检索损失。 |
| New #64 [BAT](https://arxiv.org/html/2303.08976v1#S6.SS8) | 继续。§VI-F–H 读配置迁移对 GPGPU 选参的限制；跨目标 58.5% 到接近原最优为不同场景，不能作为统一退化，且重要性模型不是部署性能保证。不需读与项目无直接关系的 kernel 应用细节。 |
| New #76 [UniVRD](https://arxiv.org/abs/2303.08998v1) | 继续。异源对象与对象对关系使用不同监督，关系标签统一后需核多数据集基线及规模。任务特定但揭示词表并集不等共享表示。 |
| New #85 [ART](https://arxiv.org/html/2303.09014v1#S3.SS1) | 继续，仅普通算术/问答。冻结模型暂停、工具输出回填；区分无工具语法对照，以及约 50 个带标例选簇的迁移与完全无目标标签方案。代码错误、坏选择和延迟会传播；已有 Ch78 工具资产复用、执行边界可承载一般命题。不取越权或漏洞操作。 |
| New #91 [Plan from Pixels](https://arxiv.org/abs/2303.09031v1) | 继续。直接视觉观察留状态，比描述接口保留何种信息取决于同数据的环境协议；ALFWorld/VirtualHome 评价不授权真实控制。 |
| New #135 [Bayesian Patch-Token Prompt](https://arxiv.org/abs/2303.09100v1) | 继续。prompt 分布与 OT 匹配分别承担变化与空间对齐，保分量对照与样本/采样成本。 |
| New #144 [DiffGesture](https://arxiv.org/abs/2303.09119v1) | 继续，仅方法文字与量化对照。验证局部窗口接缝与多样性是否构成真实取舍；不取媒体、也不声称音频生成。 |
| New #165 [Multimodal Identifiability](https://arxiv.org/html/2303.09166v1#S3) | 继续。异构混合函数与相关 latent 下是共享子块可识别，不是因变量逐一定位。理论用特定相似和大量负例的极限目标；有限 InfoNCE 实验支持而不替代理论条件。先和 Ch23 可识别性段落比较，不由题名触发改书。 |
| New #193 [Capacity Dynamic Distillation](https://arxiv.org/abs/2303.09230v1) | 继续。编辑学生容量和梯度规则承受前期训练成本，最后部署量不等全程成本；限图像检索实物。 |
| New #272 [CASE/LaSCo](https://arxiv.org/abs/2303.09429v1) | 继续。核早融合和容易被单一模态解出的查询另计；不能由数据规模对照归因全部收益。 |
| New #277 [Prototypical Prompt](https://arxiv.org/abs/2303.09447v1) | 继续。无样本回放不等没有旧状态；需看保存的原型与任务特定提示，和不改原型基线的持续学习协议。 |
| New #288 [DiffIR](https://arxiv.org/abs/2303.09472v1) | 继续。受损输入与教师目标的两个训练资格、只扩散恢复先验、从完整输入重建是三件事；步数不作同硬件系统收益。 |
| New #305 [P+](https://arxiv.org/abs/2303.09522v1) | 继续。按 U-Net 层选择文本条件扩大输入身份，保持原图/易编辑是不同切片；结果不是模型每层储存固定符号语义。 |
| New #312 [FateZero](https://arxiv.org/abs/2303.09535v1) | 继续。保存 inversion 的 attention 与保存 latent 分开；限原论文的短视频成本和编辑类型，不取视频素材。 |
| Cross #376 [LDMVFI](https://arxiv.org/abs/2303.09508v1) | 继续。图像误差与感知指标同时看，加入运动和多次采样后成本变；Cross 只计本家族一次。 |
| Replace #456 [CLIPpy](https://arxiv.org/html/2210.09996v2) | 确认 v2 增量，本次只吸收 Cityscapes-27/ADE20K/COCO 分组及冻结消融。直接核 v1 主要受测 VOC 的底向上对照，不能把 v1 中已经有的 ADE/COCO 顶向下语义结果称新。分组 Jaccard、命名 mIoU、Waterbirds 偏差三者不共一分母。 |
| Replace #484 [PTQ4DM](https://arxiv.org/html/2211.15736v3) | v2/v3 未改机制和表项；论文新技术事件关闭。可以按可查的当窗作者披露审代码证据，不称仓库首次公开。若实际配置/脚本只是重复既有机制而不改变复现路线则关闭；若有实质工件增量留它自己的事件和证据。 |

[OpenAI GPTs are GPTs](https://openai.com/index/gpts-are-gpts)对职业任务暴露的标签口径不在本报告机制范围，且不能把后到 v1 搬到这天。[Impact Lab](https://research.google/blog/responsible-ai-at-google-research-the-impact-lab/)是机构公告，当前可见正文没有应准入新机制。原件已能支持按权限继续，不将未能恢复的机构后续页当作无内容、也不在此签署整日覆盖。
