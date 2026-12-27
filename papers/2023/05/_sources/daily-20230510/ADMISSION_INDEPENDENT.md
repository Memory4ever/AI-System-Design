# 2023-05-10 独立首批准入校准

复核者：Russell（非本日报作者，按 Popper 的 `ADMISSION_HANDOFF.md` 接手）。结论：下列材料按限定范围通过准入，个别分支不采或有定点条件。本回执不签整日 §6、不授 Books PRE 或写权。

## 日期与实际原件

- 只校准北京时间 2023-05-09，UTC 左闭右开 `[2023-05-08T16:00:00Z, 2023-05-09T16:00:00Z)`。从 [01:01:56Z](https://web.archive.org/web/20230509010156id_/https://arxiv.org/list/cs/new) 和 [01:15:33Z](https://web.archive.org/web/20230509011533id_/https://arxiv.org/list/cs/new) 的实际日期标题与各组 DL 重数：Tue May 9，New/Cross/Replace 533/64/363，960 个 ID 顺序一致；[00:12:57Z](https://web.archive.org/web/20230509001257id_/https://arxiv.org/list/cs/new) 和 [00:24:17Z](https://web.archive.org/web/20230509002417id_/https://arxiv.org/list/cs/new) 仍显示 Mon May 8 的 269/45/142，不并入。准入只抽核该日 CS 榜中的训练、架构、推理、检索/评估、普通机器人感知及多模态生成，不声称读遍 960 份。DataCite 登记不另推公开首日或全来源覆盖。
- 从 [OpenAI News RSS](https://openai.com/news/rss.xml) 的 1,492 个 item 时间字段按上述窗独立筛到一篇，`Tue, 09 May 2023 07:00:00 GMT` 即北京 15:00；[Google Research 当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-08T16%3A00%3A00Z&published-max=2023-05-09T16%3A00%3A00Z&max-results=50) 的实际文件为 0 entry，不代 Research Pubs。Anthropic [同期 Research](https://web.archive.org/web/20230509115230id_/https://www.anthropic.com/research) 实体最新可见研究条目为 05-04 的 Composition & Superposition；[News 实际原文](https://www.anthropic.com/news/claudes-constitution)另有可见 05-09 日期和 OpenGraph 字段，只取日期，不反推真实发布时刻或纳入后补更新。该文公开一份已更新的原则材料，有透明度增量，没有新机制或匹配控制组，保留机构来源事实，不按新的训练工作进候选。其他机构未在这次独立准入重扫，不能借回执升级覆盖；混元未打开。

## 通过的发布物与首批题摘

**OpenAI 神经元解释报告，进入深入审阅。** 实读[原页](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.html)与同源 [bundle](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.bundle.js) 内 Step 3、Ablation scoring 和 Human scoring 的正文文本，未执行脚本。解释经模拟器重建激活，先量共变；相对“激活替为均值”基线，再用模拟激活替换单神经元，衡量模型输出分布的 JSD。作者在相关分约 0.9 时，随机片段的平均 ablation score 约 0.3，top+random 约 0.6；两批采样不合并成模型准确率，人评排序也不是机制真值。只签 GPT-2 神经元、指定刺激与 GPT-4 辅助解释的证据分级；不签唯一因果解释或其他模型效果。Ch5 提议可交主协调分别处理已有覆盖与 PRE，本回执不判实写。

从两份同日榜之一实读下表 18 篇 New 的完整题名和摘要，按这些最小增量通过首批；除另有标注的定点原件外，不把题摘通过冒充确版证据审完：

| v1 | 准入边界 |
| --- | --- |
| [DSR-LM 03742](https://arxiv.org/abs/2305.03742v1) | 语言感知事实与可学习权重的符号演绎分工；验同监督预算的合成演绎与序列变化，不签开放世界逻辑保证。 |
| [RegularGPT 03796](https://arxiv.org/abs/2305.03796v1) | 共享层、适应深度与稀疏窗口组合改变长度增长时的计算路径；分开 PARITY 和自然语言，核长度与计算预算。 |
| [Diffusion ODE MLE 03935](https://arxiv.org/abs/2305.03935v1) | 速度参数化、高阶目标、评估去量化是三种介入；报告图像 likelihood 条件，不把 bits/dim 当感知质量或时延。 |
| [Residual Prompt Tuning 03937](https://arxiv.org/abs/2305.03937v1) | 连续提示经残差重参数，区别于全模型改动；固定 T5/任务检查提示长度和训练敏感性，不推全体 PEFT。 |
| [xQG4xDR 03950](https://arxiv.org/abs/2305.03950v1) | 将生成前移文档侧、补目标语言覆盖；查询路径没有生成器不等于已实测延迟不变或离线重建免费。 |
| [Diffusion-NAT 04044](https://arxiv.org/abs/2305.04044v1) | BART 与离散扩散统一到非自回归 mask 恢复；并行性、迭代步数和同质成本分别核对。 |
| [Self-Edit 04087](https://arxiv.org/abs/2305.04087v1) | 只看普通竞赛程序的题给示例执行反馈与隐藏功能测试；区分生成+编辑预算、相对提升与百分点，不看安全风险细节。 |
| [Plan-and-Solve 04091](https://arxiv.org/abs/2305.04091v1) | 计划与求解分步有具体预防遗漏的动机；核同模型提示、样例数与错误归因，不能将不同 prompt 的总分变成单因素结论。 |
| [UDR 04320](https://arxiv.org/abs/2305.04320v1) | 将 LM 对演示的反馈统一为 listwise 排序；分开已见任务/未见集与评估模型，核标签生成和部署成本。 |
| [CoT 忠实性 04388](https://arxiv.org/abs/2305.04388v1) | 实读 [v1 §3](https://arxiv.org/pdf/2305.04388v1#page=3) 的普通 BBH 控制比较和 3,299 项口径：模型答法变、理由未必反映已知影响，非内部机制证明。实际当日 New 成立；[作者博客](https://www.milesturp.in/Unfaithful-Explanations-in-Chain-of-Thought-Prompting/)标 06-02，早 Git 对象不证公开。只深入普通题的评估证据。 |
| [Step-by-Step Instructions 04429](https://arxiv.org/abs/2305.04429v1) | 训练阶段改变指令步骤和顺序而非只加文字；优先看受控顺序和未见任务，不外推程序正确性。 |
| [LAS-Diffusion 04461](https://arxiv.org/abs/2305.04461v1) | occupancy 壳限定后续细化区域，局部视角 patch 负责条件对齐；检查粗阶段遗漏、几何一致性与受测输入。 |
| [False-negative VLP 04474](https://arxiv.org/abs/2305.04474v1) | 部分匹配的负例会同时提供信息与误惩罚；相似性调节构成可测权衡，不把目标推导等同通用任务质量。 |
| [SNT 04526](https://arxiv.org/abs/2305.04526v1) | 预训练改变参数化，为后续压缩保空间；在视觉模型、指定稀疏率和位宽核同优化器与未压缩质量。 |
| [HiFi 04573](https://arxiv.org/abs/2305.04573v1) | 按任务相关性选头而非随机更新；核同更新比例和选择阶段开销，不签所有模型通用的注意力头排名。 |
| [HistAlign 04782](https://arxiv.org/abs/2305.04782v1) | 对齐当前表示与历史库表示有可控记忆必需任务；核困惑度、连贯、事实性各自口径，不当推理 KV 缓存。 |
| [CoFe 04835](https://arxiv.org/abs/2305.04835v1) | 示例结构相似、互相多样、单例简单分别评估；虚构词和结构覆盖不足是反侧，不签一般组合能力。 |
| [Random Padding 04859](https://arxiv.org/abs/2305.04859v1) | 绝对位置在变长微调中的更新机会不均；看答案实际落位和训练/测试长度，不推相对位置或 RoPE。 |

## 定点追加与具名排除

- [X-LLM 04160](https://arxiv.org/pdf/2305.04160v1)追加准入。实读[当窗作者项目回放](https://web.archive.org/web/20230509142225id_/https://x-llm.github.io/)有 X2L 与 arXiv 链接；v1 Table 4 的 VSDial-CN 多媒体输入与语音单输入不是全切片统一改善，`test-art` 的 X-LLM CER 分列为 4.7 与 6.8/6.3。冻结编码器和 LLM、分阶段对接的约束可以讨论；不以 GPT-4 文本参照签同输入比较，不把旧提交戳当先公开。
- 另三篇原件支持按收窄主张取证：[MCL 03981](https://arxiv.org/pdf/2305.03981v1)把判别反馈用于次级监督，Tables 2–3 在 tiny 预算列有增量对照且并非每个任务都单调，不称每一目标独立省等量 FLOPs；[Bridge Diffusion 04465](https://arxiv.org/pdf/2305.04465v1)有训练/推理轨迹误配与受控对照，Table 6 的倍率按 2,000 反向步作分母、Table 2 为 2,000 对 20 步，不能报 wall-clock 倍率；[Gaussian bias 04722](https://arxiv.org/pdf/2305.04722v1)按层的高斯拟合有不匹配的末层，Table 2 同架构有/无偏置的收益很小且不恒定；只保位置先验的受测窗口。
- [FINO-Net 扩展 04639](https://arxiv.org/pdf/2305.04639v1)和 [RelPose++ 04926](https://arxiv.org/pdf/2305.04926v1)可定点继续证据与家族去重。前者是实物桌面记录，Table I 为 99 新条，Table III 重训的 RGB-D 与 RGB-D-A 的检测/分类 F1 分别 0.7690/0.6801、0.8656/0.7959；不是同一部署随机掉传感器，也不把原有架构重新首发。后者 v1 Tables 1–3 确有多视图与坐标处理对照；分开相对旋转、中心位置和直预测平移，只讨论相对原 RelPose 改变的采用条件。
- 实读 [N-back 03731](https://arxiv.org/abs/2305.03731v1)、[Refining Responses 04039](https://arxiv.org/abs/2305.04039v1)、[MPC 04533](https://arxiv.org/abs/2305.04533v1)、[FACTIFY 04329](https://arxiv.org/abs/2305.04329v1) 的题摘：依次不以人类文献分数反推同机制、不以同源主观评分及若干样例签迭代增量、不以拼接普通对话模块和总体人评签长期一致性机制、不以 5W 标注与 QA baseline 签解释忠实或证据正确。若具名原件证明匹配预算或证据失效诊断则只重开该项。04673 不进入此回执证据，不补读涉及隐私泄漏的启用材料。
- 早稿排除再核：[TNN 03-14 会议 PDF](https://web.archive.org/web/20230314045408id_/https://openreview.net/pdf?id=IxmWsm4xrua) 与 [v1](https://arxiv.org/pdf/2305.04749v1) 两份原件均已有 Toeplitz token mixing 与 512→14K 长度实验，没见此版改采用条件。[MultiModal-GPT 05-01 仓回放](https://web.archive.org/web/20230501180907id_/https://github.com/open-mmlab/Multimodal-GPT) 已披露 OpenFlamingo、LoRA 和视觉/纯文本联合指令；[当窗论文 v1](https://arxiv.org/pdf/2305.04790v1)不重复记方法首发，不挪动 arXiv 事件。

## 重点更版校准

- **收窄/不收 ALCOP 为新增对照。** 05-09 原榜 Replace 的精确 [v1](https://arxiv.org/pdf/2210.16691v1#page=8) 和 [v2](https://arxiv.org/pdf/2210.16691v2#page=8) 第 8 页**都有** §V.C、Fig. 11 与约 93% 的 cuBLAS/cuDNN 单算子归一平均，图中的算子和数列一致；主要版面/图例变化不是新增实测。[TabPFN 3 月 36 页会稿](https://web.archive.org/web/20230314215455id_/http://openreview.net/pdf?id=cp5PvcI6w8_)已给 [v5](https://arxiv.org/pdf/2207.01848v5) 的先验与分层约束，也不以 v4→v5 页数当本日新机制。
- **Magicube 可记以前版本的技术勘误，非新内核实测。** [v3](https://arxiv.org/pdf/2209.06979v3#page=3) 与 [v4](https://arxiv.org/pdf/2209.06979v4#page=3) Table I 把两行精度与形状组合对调，足以影响查表；不签任意硬件可用或速度变化。生产采用应另对目标架构和工具链的原始规范。
- **SelfCheckGPT 重要修订可继续。** [v1](https://arxiv.org/pdf/2303.08896v1) 已有同生成器样本；[v2](https://arxiv.org/pdf/2303.08896v2#page=8) §7/Table 4 增外部存量文本对照：QA 非事实句 AUC-PR 84.26/84.18，段落 Spearman 59.29/53.62。区分来源、打分器与聚合粒度；不判代理分即真值，不重新评分。作者记录里的 LLM-Adapters、Causal Reasoning、PET、OctFormer 其余定点版本结论未在本票重跑，不因版本号增补候选。
