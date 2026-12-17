# 2023-12-16 新稿条件与代价独立回核

复核：批次协调者（非该日报作者）。沿用[New 原榜及公开时钟](NEW_PUBLIC_CLOCK.md)、[准入边界](ADMISSION_HANDOFF.md#后到主题新稿增量与代表排除)；不重计 12-12 已公开机制，不独立签署本日 Books 的实际写后。

| 材料 | 独立确版证据与限界 |
| --- | --- |
| N80 DCI | [v1 §3–5/T2](https://arxiv.org/html/2312.08578v1#S4)：8,012 基础图像的是论文 sDCI，<=77 token 为每条摘要限制。batch 8 的区域匹配与正/负判别不同；CLIP 的 All-SCM/All-Neg 40.12/60.63%，DAC-SAM 是 37.90/84.22%，反向，不能凭总体负例识别推空间对应。裁剪、LLM 摘要和候选构造成本另计，摘要会删细节，不能评模型真正读完原约 1,000 词。仅报告 Ch23。 |
| N153 StemGen | [v1 §§2–3/T1–4](https://arxiv.org/html/2312.08723v1#S3)给其它声部与乐器作为条件，按 codec 层并行填补且迭代重采，非一步完成。Slakh naive→best 为 FAD 4.30→3.12、MIRDD .43→.14；内部源的 best 是 1.96/.36，不能拿不同数据量解释为同一因素。内部模型的 10 位受训听众/60 混音评价真实/最佳/朴素 3.64/3.46/2.89，层级 128/64/32/32 步仍计费用；不推文生音乐同口径或实时吞吐。同窗仓与论文不重计，仅报告 Ch24。 |
| N219 Vista-LLaMA | [v1 §4.3/T3–4](https://arxiv.org/html/2312.08870v1#S4.SS3)只采 12-12 已公开同核心以外的分项反侧。换 EDVT 的 Video-ChatGPT 总 54.6→59.3、描述 54.9→54.8；换 SeqQ-Former 的同 BLIP-2 init 总 54.1→55.4、描述 55.9→51.1。多视觉 token 的时间准确反退，注意图不是因果或幻觉安全证明，训练 projector/视觉输入费用仍在。仅补本窗证据，Ch23。 |
| N223 Agent Attention | [v1 App. B.2–3/T10,13](https://arxiv.org/html/2312.08874v1#A2.SS3)早期仓已有两次聚合与 T10，T13 按使用的去噪步比例单独留：40→80% 的 1.42→1.34 s/img 与 FID 28.42→29.77 相伴，作者单 RTX4090 的画像工作点，T10 GB/img 是 batch+1 差值而非绝对显存。不从近似读边推 exact 或文本因果。仅本窗对照增量，Ch22。 |
| N248 Context-PEFT | [v1 §§3–4/T2–3](https://arxiv.org/html/2312.08900v1#S4)按 token 模态分两路，而非每请求一个路由；Swin-Large、8 epoch LoRA64 共享/分离 PPL 7.00/6.93，AF 参数 12.98/25.95M；完整微调 24 epoch 6.83，不能称超过 full FT。保 COCO 视觉语言局部、总参数及训练预算，不授更大模型任意任务收益；Ch30 仅报告。 |
| N323 ReCoRe | [v1 §3/§4/T1](https://arxiv.org/html/2312.09056v1#S4)以对比和较不受颜色干预的辅助深度监督保表征；iGibson PointGoal 五场景训练/三持出，100k 总 SR 36.0 低于 DreamerV2+DINO 37.1，500k 为 59.7 vs 50.0。同 500k 去掉深度仅 .8、换 RGB 19.2；说明选何监督而不是冻结一切。模拟/深度标签及预算要保，不能证明真实因果或任意观测。仅报告 Ch25。 |
| N337 SpiNNaker2 | [v1 §§III–V/T II](https://arxiv.org/html/2312.09084v1#S5)：95% 权重裁剪、CSR 在 150 PE 片上、词嵌入预计算，WikiText-2 长 70/batch 1 下表报 A100 和 SpiNNaker2 的 PPL 均 81.4、时间 19.9/170.25 ms、能量 1.1935/.0653 J。动态稀疏是输出事件传递，不是每步所有内部状态都跳过；单芯片片上内存成瓶颈，不能推出多芯片或通用 LLM 优势。仅报告 Ch6 的硬件/模型协同。 |
| N364 GLEE | [v1 §§3–4/T1–2](https://arxiv.org/html/2312.09158v1#S4)共享 object queries、分类/box/mask/追踪目标分别选；TAO 的跨帧关联并非一帧 box 推出。zero-shot video T2 的 LV-VIS AP Plus 30.3 高于 Pro 23.9，作者归于分辨率条件，不能用模型别名/规模外推。标 `†` 的没有用视频序列训练，不意味着未用由视频数据拆出的图像，更不等无训练；预训练与联合各耗 64 A100、训练阶段和 scale 切片不合。仅报告 Ch23。 |
| N372 Vision-language rewards | [v1 §§3–4/Figs.3–5](https://arxiv.org/html/2312.09187v1#S4)CLIP 代理指导策略、环境成功留作独立评价；200M 至 1.4B 对固定轨迹 PR 与已见/持出模拟任务真值分开发表。仅在 Playhouse、AndroidEnv 特定受测预算观察到相关，不可宣称普遍没有过优化、真实机器人验证或无需真值。说明每步评分与规模费，不扩写执行细节；仅报告 Ch26。 |
| N395 Reward Model Ensembles | [v1 §§3–5/Figs.2–9/App. A–B](https://arxiv.org/html/2312.09244v1#S4)是 5 成员；只换奖励微调种子与换预训练种子不同，但预训练未满一轮、看过的数据也变，非纯初始化因果。TL;DR BoN 的 T5-XXL autoeval 下 90/87.3/85.3% 是集成种类及个体对 SFT，不是人评；Palm-2 换评价得 82.3/79.7/77.5，helpfulness 两集成差异却不显著。RLHF 与固定候选重排分开，Fig.9 仍显示共偏；预训练及 5 路评分成本不免费。保防御评价，无具体利用操作；对照 Ch31 的集成/独立评价，除非精确找出独立训练多样性缺口并 PRE，不改书。 |
| N400 VL-GPT | [v1 §3.2/§4/T1–2](https://arxiv.org/html/2312.09251v1#S4)交错序列统一排序不统一监督/解码：[IMG] 触发后续视觉回归，文本独立词表交叉熵，最后仍需图像 diffusion decoder。T1 重建 CLIP 相似度与 T2 文本→图 FID 不混；T2 VL-GPT base 12.25、指令版 11.53，DreamLLM 8.46，不能说统一模型各指标最优且训练/分支费用不同。仅报告 Ch23。 |

**N355 TAP，6 分，仅报告，Ch23。** [确版 v1 PDF §§3–4, T1–3](https://arxiv.org/pdf/2312.09128v1#page=5)已整件取得并定点用 PDFKit 抽查，首页版本标记 `2312.09128v1`；不是后来 ECCV 正文。每预测 mask 有对应语义 token，region prompt 下几何/概念读头及可另训的自回归 caption decoder 分开。零样本 mask 评估借外部 ViTDet-H 检测框及框类别，LVIS 分类用真实框，T2 TAP-L 的整体 AP 58.7 不及逐 crop 的 EVA-CLIP-E 65.3，不是端到端开放对象发现。Visual Genome 的 **150.7 CIDEr** 来自冻结图像编解码端、用区域语料训练文本读出后的 v1，不能用较晚会议 164.7 倒灌。SemanticSA-1B 的 mask 与 EVA-CLIP 教师语义、预训练 256 卡/90k（卡型号此处不推）及下游文本优化分别计，保区域提示、弱标签和任务局限。该并行读口可在既有 Ch23 框架解释，不写 Books。
