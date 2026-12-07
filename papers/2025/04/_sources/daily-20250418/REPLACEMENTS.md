# 2025-04-18 具名 Replacement 作者差分

作者：Feynman。北京时间 2025-04-17；只处理指定八条，不重新发现 New/Cross、评分旧家族、改原日期或签独立验收。[官方 CS 原榜回放](https://web.archive.org/web/20250417040455id_/https://arxiv.org/list/cs/new)本机原件 SHA-256 `20c95a4d05235b82b95d52080ad6895e93e028dd7f0ca419a06b0b326e756ee8`，榜头 Thursday, 17 April 2025，364 New／39 Cross／283 Replacement。保留原榜文件；回放时间和提交时间均不作实际公告时分。

六个带 HTML 的榜位直接以链接定版。#600、#632 原榜仅有无版本号的 PDF/摘要链接，结合原榜题摘/修订注及 [DyDiT++](https://arxiv.org/abs/2504.06803) / [视觉缺陷论文](https://arxiv.org/abs/2504.10786)官方历史绑定当榜 v2（分别提交于 04-16 04:46:22Z、01:27:42Z）；提交记录只用来区分相邻版，不代替原榜日期。静态读相邻精确版，不运行评测或追无关附件。

| 榜位 | 本次比较 | 停点 |
| --- | --- | --- |
| #563 FourierNAT | 2503.07630 v1→v2 | 新曲线图例和指标相互矛盾，不采用收敛结论，不重列。 |
| #573 FastCuRL | 2503.17287 v1→v2 | 一项重要修订，仅报告；同族沿用原 5 分，不重复计数。 |
| #590 Multi-Mission Tool Bench | 2504.02623 v2→v3 | 无实质修订，见下。 |
| #600 DyDiT++ | 2504.06803 v1→v2 | 两份 47 页 PDF 文本仅首页日期变化；不重列。 |
| #621 Multi-Stage AI Inference Pipelines | 2504.09775 v1→v2 | 许可变更，无技术实质修订，见下。 |
| #627 Negate or Embrace | 2504.10143 v1→v2 | 说明性例子和证明澄清，不更改模型假设、结论或对照；不重列。 |
| #632 Visual Language Models show widespread visual deficits | 2504.10786 v1→v2 | Fig. 1 Gemini 图标、致谢与分页变动；不重列。 |
| #643 DRAGON | 2504.11197 v1→v2 | 增署名和联系信息；04-17 已审 v1 不重列。 |

## 已核精确差分

- **#563 FourierNAT：有新图，不采新增结论。** 用 [v1 PDF](https://arxiv.org/pdf/2503.07630v1) pp. 8–10 对 [v2 §§5–8](https://arxiv.org/html/2503.07630v2#S5) / [v2 PDF](https://arxiv.org/pdf/2503.07630v2) pp. 5–8。目标序列 FFT→可学频率门→逆 FFT、源序列 cross-attention、低置信位置迭代重掩码都已在 v1；v2 补 FAIRSEQ、8×V100、评价口径和 Fig. 2，但两张主表数值沿用，WMT 的 27.3 BLEU 行由 v1 表的两次 refinement 改为 v2 表的一次，v2 正文又写一至两次，不能断言一次就达到该数。实际渲染 Fig. 2：图内蓝/橙/绿依次为 AR/标准 NAT/FourierNAT，图注却说 FourierNAT/AR/标准 NAT；右图标题和轴为 ROUGE-2，图注、§7.1 写 ROUGE-L。故不把新图当作加快收敛、频域层单独收益或可复现实验的证据；也不把旧单次吞吐当同质量部署净速。旧表在 WMT 单次较 AR 低 2.8 BLEU；多轮修订仍计费。Ch14「固定频域混合替代内容寻址」已有结构混合 vs Q/K/V 寻址、FFT 和质量成本边界；本次不增加可靠比差，Books 不写。恢复条件是带可对应 run 的曲线图例、指标及 refinement 计数澄清，不追后版或附件。
- **#590 Multi-Mission Tool Bench：不重列。** 实比 [v2](https://arxiv.org/html/2504.02623v2) / [v3](https://arxiv.org/html/2504.02623v3) 的 2,169 行 HTML（除版本化 URL/ID），只有封面版本日期和 Table 1 图例中星号、匕首号两处左引号改动；比较表、任务和工具协议的正文、被测条件、数字及限制未变。此次未运行 agent，也不从未比较的图资产推出逐字节相同。
- **#600 DyDiT++：不重列。** [v1 PDF](https://arxiv.org/pdf/2504.06803v1) / [v2 PDF](https://arxiv.org/pdf/2504.06803v2) 逐页抽取文本（均 47 页），仅首页 arXiv 行与论文日期变化；TDW/SDT、额外去噪/流模型分支、TD-LoRA 和所列效率、质量结果均在 v1。原榜的期刊扩展及与旧 DyDiT 文本重叠说明不等于 v1→v2 技术变化。判定只限文本与图表注，不声称所有图片逐像素比对。
- **#621 Multi-Stage AI Inference Pipelines：不重列技术候选。** 实比 [v1 正文](https://arxiv.org/html/2504.09775v1) / [v2 正文](https://arxiv.org/html/2504.09775v2) 的 2,252 行 HTML（除版本化 URL/ID），只有封面日期与论文许可由 CC BY-NC-SA 4.0 改为 CC BY-NC-ND 4.0。另核 [v1 官方摘要页](https://arxiv.org/abs/2504.09775v1) / [v2 官方摘要页](https://arxiv.org/abs/2504.09775v2)，v2 删除了 Comments 中「可应请求分享代码」的备注。这两项变化都不证明代码许可改变、代码已撤回或无法取得；调度、资源分配和评价正文/表图注没有可见变更，不重报技术。
- **#627 Negate or Embrace：不重列。** [v1](https://arxiv.org/html/2504.10143v1) / [v2](https://arxiv.org/html/2504.10143v2) 只追 §§3–5 与受影响附录。v2 新增 Example 3.1、Clarifications B.1/B.2，并移正文 related work；B.1 解释在旧正密度/生成假设下，固定保留语义时改变省略因子，以及“无直接函数路径”不等无相关或无间接因果影响；B.2 解释子集编号，不改 Corollary 4.1 的端点。Assumptions 3.1/3.2、Eq. 5、Theorem 4.1 的无偏子集且匹配输出维度条件、Corollary 4.2 的移位因子对应条件均沿用。§5 的合成实验、MPI3D-Complex、Causal3DIdent 核心对照及附录 Tables 4/5 的错配表示维度和混合偏差消融在 v1 已有；不把补释当成放宽支持、改进实证或可用于任意真实图文的因果证据。
- **#632 Visual Language Models show widespread visual deficits：不重列。** 实际并列渲染 [v1 PDF 第 6 页](https://arxiv.org/pdf/2504.10786v1#page=6) / [v2 PDF 第 7 页](https://arxiv.org/pdf/2504.10786v2#page=7) 的 Fig. 1。Panel (a) 的 Gemini 1.5 pro 名称不变，图标由 Meta 式环形换为 Gemini 星形；三个模型、51 项、29/22 来源划分、24/20/5/2 四问型计数、(b) 任务示例和 (c) 人类参照未变。正文至 References 去掉断页后只有致谢增加 Sarah Weigelt；54→57 页为排版变化，不是增加试验。未遍历 51 项附件样图，也不将视觉任务测试外推到临床判断。
- **#643 DRAGON：同族去重，不重列。** [v1](https://arxiv.org/html/2504.11197v1) / [v2](https://arxiv.org/html/2504.11197v2) 原 HTML 统一版本标识后，实际差分为封面日期、增加 Guihai Chen 署名及联系脚注；两份 162 个正文结构块（含方法、实验和限制）逐项同文。只定点调用 [04-17 v1 回执](../daily-20250417/INDEPENDENT.md)，不重复报其理想分布与量化/截断原型的区别，也不重赋日期、评分或 Books。

## #573 FastCuRL v2：同前序检查点的训练输出上限对照

**重要修订，仅报告，待非作者验收。** 原家族 `SF-2025-ARXIV-2503-17287` 的 [03-25 v1 正式条目](../../../03/25/README.md#fastcurl) 已审第一公开 03-24、`2+2+1=5`。保留原日期/分数，只复核 04-17 当榜新证据。对读 [v1 §§2–4](https://arxiv.org/html/2503.17287v1#S2)、[v2 §§2.1–2.2、Table 3](https://arxiv.org/html/2503.17287v2#S2.T3)、[v2 §§3.4–3.5](https://arxiv.org/html/2503.17287v2#S3.SS5) 与 [v2 PDF pp. 5–6](https://arxiv.org/pdf/2503.17287v2#page=5) 的 Figs. 5–7。v1 已有按输入长度代理的数据课程、分阶段扩窗与同 8K 的分桶验证；两版所列平均输入长度数字不同，不把 v1 的桶直接当 v2 的同配置对照。v2 新增有受控公共前序的长度对照，能改变“末段上限只能继续放宽”的选择，而不是改变 GRPO 更新接口。

- **机制与实证。** DeepSeek-R1-Distill-Qwen-1.5B，DeepScaleR 来源约 4 万道题，输入长度只是难度代理；所述单机 8 GPU、每阶段在该阶段数据上训练一轮。Table 3 的 Exp-4/5/6 共用前三阶段：1K 输入上限，训练输出上限 8K→16K→24K，数据 L1→L2→L3，batch 128/64/64，rollout 8/8/8。第四阶段同用 L2、batch 64、rollout 16，只把表列输出上限设为 32K/24K/16K，Fig. 5 平均分依次 0.566/0.565/0.575。第五阶段从 Exp-6 再跑 L2，24K/16K/8K 为 0.556/0.567/0.535，都不超过四阶段 Exp-6；没有“越长越好”或“多训一阶段必赚”。Exp-3 的 0.552 比 Exp-1 的 0.550 略高，但重复 L2 多训练步，不当同成本。§3.5.2 / Fig. 7 的另一组 4K/8K/12K 熵下降比 16K/20K/24K 快，是特定曲线的探索诊断，不是正确性量表或上限导致能力的因果证明。§3.5.4 Fig. 8/9 的 KL 和 entropy ablation 各有自己的对照，不拼成同一个因子试验。
- **质量、分母与成本。** §3.4 各题通常采 16 次计单次平均正确率（非 pass@16），温度 0.6，与 32,768 评估生成上限分开。v1 声明 `top_p=.95`，v2 写 `1.0`，但 v1 Table 2 / v2 Table 4 的各项数值相同（FastCuRL/DeepScaleR 均分 57.5/57.0，AIME 2024 都 43.1），不能证明全表按新配置重跑。Table 5 的约 860 vs 1,750 是统一 batch 128 的步数，分阶段 8/8/8/8 vs 8/16/32 GPU 不等 GPU-hour 或墙钟；同设置 rollout 次数也不等同实际生成、截断和更新的 token 预算。训练比较应计入全部阶段、采样/截尾、判分、更新、选参及同质量回归；未读到支持通用 16K 或跨规模净省的证据，未复跑。
- **Books 比差。** [Ch33 有限截断与预算](../../../../../books/part-04-training-system/33-grpo.md#L313) 已把长度上限、终局验证、有效人口与净费分开；[Ch33 阶段上限课程](../../../../../books/part-04-training-system/33-grpo.md#L1107) 已把训练上限视作独立日程控件并保静态上限退路（该段是环境步数，不混作 token 实验）。v2 的新价值是固定公共前序下的具体反例，不是新截断消费者、日程选择规则或可迁移阈值。仅报告；可复用的验收仍是同检查点、同数据/判据和明确上限，对短/长反侧和全费用分别比较。质量不合时保经验证的固定或更宽上限，不据平均长度或熵单独收窄。

**交非作者**：八个指定榜位作者差分已收口；建议正文只投影 #573 的重要修订（不添一个新家族），其余七项保本文件的具名排除/去重。重点复核 #573 Table 3 与 Fig. 5 的对照和计数、#563 Fig. 2 的双处矛盾与不采理由、#627 的补释边界。原榜和精确版材料保留本机 `/private/tmp/aisd-0418-cs-20250417040455`、`/private/tmp/aisd-r0418-*`，裁决与官方精确版链接留在本文件。未扫其它 Replacement、New 或 Cross，未签独立与整日。
