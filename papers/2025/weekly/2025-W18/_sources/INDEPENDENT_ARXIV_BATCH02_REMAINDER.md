# 2025-W18 · arXiv 第二批其余正文及两条补发候选复核

复核者 `/root/weekly_projects`，2026-12-02，北京时间。独立读过本页列明的 v1 正文、对照与相应 Books 段落。未撰写这些条目的作者证据、评分或书稿。[候选与日期](./ARXIV_DELTA.md) · [第二批日期先行复核](./INDEPENDENT_ARXIV_BATCH02.md)

## 十项第二批正文

| 精确原件与已读范围 | 可采用命题、限制、Books 判断 |
| --- | --- |
| [Susceptibilities](https://arxiv.org/html/2504.18274v1) §3.1、§4.1/4.4–4.6、§6 | 局部后验下由 observable 与数据扰动 loss 的负协方差估计响应。子网络实现涉及固定其余权重的后验和全后验两种期望，有限混入量的实验不当作精确微分。实证只有 Pile 子集的两层纯注意力，常见空白或标点也可推动差额。`2+1+2=5`，仅报告。无需以此建立大型训练全局因果分支。 |
| [TLoRA](https://arxiv.org/pdf/2504.18735v1) §2.2–2.3、§4、Table 3 | 冻结两端随机基及底模，训练中间 `r×r` 和缩放。四个 RoBERTa GLUE 分类任务中，其他方法的 Table 3 结果均来自先前论文。正文称平均 81.48，Table 3 为 91.0，表内四项算术均值 91.05。采用各项、参数及出处，舍去冲突的正文平均，避免同条件实测速度和生成质量主张。`2+1+2=5`，Ch30「冻结随机基座是另一种训练假设」已有覆盖。 |
| [WuNeng](https://arxiv.org/html/2504.19191v1) §3.1–3.3、§4.1–4.5、Table 1 | 在同一层安排 attention 与 recurrent state heads，另尝试 cross-head 信息共享及多 token 状态处理。Table 1 标为初评，WuNeng-7B 对 Qwen2.5-7B-Instruct 的七项逐项均高，1.5B 与不同模型对比有取舍。教师、训练阶段与结构相互混杂。8K SFT 是设置，无长上下文外推或运行速度证明。`2+1+2=5`，Ch22「Hybrid 与迁移」已有支持两类历史状态的职责和验证边界。 |
| [SLM function calling](https://arxiv.org/html/2504.19277v1) §4.5、§5–7、Tables 2–5 | 结构化输出的可解析率与工具名、参数和值的达标率分别计。端侧只测 100 条，具名 DeepSeek-Coder 的端上 few-shot 任务分数优于对应零样本和微调，内存与延迟须有独立预算。报告只保防御性可靠性结论。Table 4 才是内存，Table 5 是按报表配置的时延。`2+1+2=5`，深入。Ch78 实际工具入口、参数、执行反馈和可信授权分验已有覆盖。 |
| [AndroidGen](https://arxiv.org/html/2504.19298v1) §3.2.3–3.2.4、§4.1–4.2、§5.4–5.6 | 环境记录与 StepCritic 的子目标及完成步数用于筛出已完成的前缀、保留失败轨迹中的部分经验。StepCritic 是 GPT-4o 判定器，完整轨迹准确率 87.9%。Table 6 的 Llama-3-70B StepCritic 选择 25.2，环境 oracle 27.0，硬任务两者均为 0。区分训练数据消融、运行时检索及真机独立验收。`2+1+2=5`，Ch66「Trajectory Judge 必须区分叙述、动作与完成证据」已有覆盖。 |
| [Unified guardrailing](https://arxiv.org/html/2504.19333v1) §3.1–3.4、§4–5、Appendix A.1–A.2 | 将文字政策与输入绑定给专用或统一判别器，另在验证集上搜索权重合并。公共对照与作者收集的 DynaGuardrail 分开，误拒和漏判仍须按目标业务数据测。模型选择不能继承到权限签发。`2+2+2=6`，安全深入。Ch72「动态规则先绑定可信事实与输入来源」实际覆盖 policy 匹配与执行门。权重合并是原型候选选项，无独立长线书稿增量。 |
| [Location privacy assessment](https://arxiv.org/html/2504.19373v1) §IV-A–B、§V 安全范围 | v1 为单个 o3 与 50 个配对样本，证明所测视觉输入可带须审查的间接位置信息。能力与披露许可须分别验收，测试地域、构造和模型决定适用范围。`2+1+2=5`，隐私深入。Ch72「隐私检测是 Policy-bound Sensor」处理图像中依赖上下文的敏感性和输出政策。仅保部署防护结论。 |
| [Rebuilding code datasets](https://arxiv.org/html/2504.19444v1) §III–V、Tables II/IV/V | 代码与注释的一致性、检索、人工观测和独立下游任务分别评估。CodeT5 的 CodeSearchNet 配对替换有有限支持。Table IV 的参考文本随测试配置变动，USE 不能单独支持训练效用。Ch27「代码可运行不等于它适合训练代码模型」「从删除坏监督到尝试纠正监督」已承载配对审计、改写 lineage 和独立 canary。历史同族预印本已在窗外可用，见下文，04-29 arXiv 事件排除。 |
| [Judgment score formats](https://arxiv.org/html/2504.19445v1) 两个试验、Control Experiments、模型及 Results | 价值判断以连续值中心和 0/1 映射作对照，情绪任务用六档 Likert 和中性 K/L 平衡标签，并翻转 Yes/No。整体二元较偏负，价值试验 Llama-3.3-70B 的 Support:0 控制有例外。人的标签与重复模拟答题也属不同人口。`2+1+2=5`，Ch66「排序、概率校准与放行阈值承担不同责任」已有覆盖。 |
| [Long Context Hallucination Detection](https://arxiv.org/html/2504.19457v1) §3–6、Tables 2/3、Limitations | 长原文和回答按块编码，分层聚合后分类不受支持和矛盾的候选。原型所用数据为构造的长摘要改变，黑盒不供连续分数因此不进 encoder ROC 比较。Table 2 题头的 Latency 实为 samples/s。所测层数、摘要人口和成本不能推出通用长度导航或生产尾时延。`2+1+2=5`，Ch66「从 Raw Score 到可定位、可校准的 Claim Sensor」和原始证据覆盖边界已有覆盖。 |

## 两项补发候选

对 [第三份日期原件](./ARXIV_PRIMARY_03.json.gz) 校核两个 exact-v1 ABS、DataCite `arxiv.content` 的 `findable` 登记及官方公告日最早界。北京时间 `2504.19683` 为 04-29 08:00～11:36:08，`2504.19901` 为 04-29 08:00～11:41:20。此处只取 v1 所支持的机制。

| 精确原件与已读范围 | 可采用命题、限制、Books 判断 |
| --- | --- |
| [GPA-RAM](https://arxiv.org/html/2504.19683v1) Fig. 2、§III-B、§IV–VI、Tables IV/V | 整体示范中的初始抓取可复用于预训练 grasp-pose detector。取其高分辨率抓取特征，与 RAM 对多视角和任务语言提取的规划特征融合。Fig. 2 冻结的是检测器的特征部分，§III-B 移除原预测头后允许冻结或微调。主 RAM 策略并无冻结证据。Table V 删 GPA 后 ALOHA 搬运总体仍 98%，双臂插入从 56% 至 32%；§VI 长时程任务仍不稳定。`2+1+2=5`，Ch26「动作先验与跨本体参考必须分开验收」已有覆盖。 |
| [Max-Affine Attention](https://arxiv.org/html/2504.19901v1) §3.1–3.3、§4 Theorem 4.1/4.2、§5–7 | 以 max-affine 区域的软选择和 value 重派构造前置线性变换加单头 attention 的逼近存在性。固定输入形状、紧域、足够分区与可增长的参数规模是结论前提。§6 小型视觉试验另接 FFN，观察加噪后权重尺度变化。图注说 label noise，正文方法只写 Gaussian noise，采用窄表述，不定噪声施加对象。`2+1+2=5`，Ch14「全局可见不等于单层能够表达全局函数」已有构造成本与可训练性分验。 |

## ICPC 同族正文先于窗口

同题 [ICPC 官方节目](https://conf.researchr.org/details/icpc-2025/icpc-2025-research/17/Large-Language-Models-are-Qualified-Benchmark-Builders-Rebuilding-Pre-Training-Datas) 链接作者 Drive 预印本。[精确文件 URL 的匿名预览快照](https://web.archive.org/web/20250424170351id_/https://drive.google.com/file/d/1PhLHxXPLY86j9y9bGxLV0T0AkrZKAw6i/view)的 CDX、`Memento-Datetime` 与 `X-Archive-Orig-Date` 对应北京时间 04-25 01:03:51。快照显示 PDF 文件名、431902 字节、相同的文件 ID 与下载地址。无权限门。当前相同文件 ID 的匿名下载也是 431902 字节，实读 12 页，题名、十名作者和配对重建主机制一致。PDF 内部元数据标为 04-22，仅作旁证。历史 PDF 下载的归档端点 404，无逐字节同一性结论。当前 [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11025927) 标明 06-17 入库。综合证据确认同族预印本最迟在 BJT 04-25 已公开，早于 W18。未发现 04-29 arXiv 将该机制改成独立增量。排除。 [复查字段及实际停点](./ICPC_19444_PREPRINT_DATE.json)

本次十二篇的限定证据与 Books 判断均有读回。MINDcraft、Random-Set LLM、Comparative UQ、BrowseComp-ZH 由另一个复核人承接，本页未代签。无 Books 写入。
