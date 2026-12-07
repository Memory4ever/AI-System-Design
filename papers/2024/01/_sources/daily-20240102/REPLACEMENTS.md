# 2024-01-02 Replace 精确版本差分

日期证据见[当日原榜](DISCOVERY.md#arxiv-原榜)。以下只处理本次 Replace 的实质增量，不挪动初稿日期、不给家族二次评分。PDF 文本按页抽取，在拟采用位置核实表头、数值、脚注和排除条件；未运行论文代码或复现实验。

| 材料与比对版本 | 原件 SHA-256，旧版 → 新版 | 处置 |
| --- | --- | --- |
| [PixArt-α v2](https://arxiv.org/pdf/2310.00426v2) → [v3](https://arxiv.org/pdf/2310.00426v3) | `a673917480d0bb97733ce058ac2734cf78e6ee7b4ffdfcc65d6270ffc3d5fbf9` → `068eb793dd4ddc90e5bfd9a8a8af87789ca036d63d87415f12a86e67e5be4b31` | 重要修订。§4.1、Table 2、脚注 3、Appendix A.5/Table 4 与致谢共同证实评测更正与新增训练成本范围说明。见[正式稿 §4](../../02/README.md#4-证据与知识整合)。 |
| [Can It Edit? v2](https://arxiv.org/pdf/2312.12450v2) → [v3](https://arxiv.org/pdf/2312.12450v3) | `8044bed771f87dc6753a417851d55236b63760c0e41425306aa805215127338c` → `967aa9a6364ea16c422cc4957405a36459f055ab9698bd48ed7dd051efb95d1d` | 均 17 页，逐页抽取文本的差分仅见 5 处作者单位 `Northestern` → `Northeastern` 和版戳，未见方法、结果或评价口径改变。不作为重要修订；未对嵌入对象做二进制等同声明。 |
| [SOLAR v1](https://arxiv.org/pdf/2312.15166v1) → [v2](https://arxiv.org/pdf/2312.15166v2) | `95a5eed62947a97265b592c97a4aa0ad752ac45c7ab0fbc2f69f8cbbfbc3194a` → `d42e01584bc370c80072a99c48b6de397c3deabf96d8b967278bc5581286c48e` | 重要修订。v1 已述初始化低于基座及继续预训练恢复；v2 增加 `s=48` 的目标规模与硬件边界、`m=8` 的推导以及裁剪最优性未验证和继续训练成本的说明。精确采用边界见下表。 |
| [Length Extrapolation v1](https://arxiv.org/pdf/2312.17044v1) → [v2](https://arxiv.org/pdf/2312.17044v2) | `4c4bb3ceb7eac7d0780ced25f58e02a62b7e902c15dded1c3bd25fd198d02501` → `8b34b48dcd85cf2f1c328675d289efcddb33aeeee747d69b5c0cf312e3c208bc` | 均 15 页，抽取正文差分只有作者姓名拼写、通讯作者标记位置及版戳，未见位置外推论点或证据修改。 |
| [RAG Survey v1](https://arxiv.org/pdf/2312.10997v1) → [v2](https://arxiv.org/pdf/2312.10997v2) | `c3a866efb9711bb2b25585fed1ac81fb26554528e4d2ab4afb50988947393090` → `e4a2e6886ffae9ca87b774498291336f8379bfbed00b5dfdb858a2f3b02d8f1c` | 26 → 28 页、版式和结构同时变化。摘要的 Naive/Advanced/Modular 三分法两版已有，不能算新增。评估章节和模态扩展是局部待核点，尚未关闭。 |

Ch24 的成本段已经要求分开列出各阶段的实付设备时间、通信及驻留，[相邻训练费用例](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)具体区分上游 encoder 与 denoiser、teacher 费用和同预算 FID。PixArt 的新变化是特定版本数字纠错和遗漏账项显式化，没有证明新的计量机制或支持追加普遍倍率。Ch17 [增长训练与最终计算图分开的论点](../../../../../books/part-02-model/17-transformer-layer.md)也已区分层初始化、继续训练和最终推理图；SOLAR 按下表在 Ch28 核对主 owner，不写共享章。

## 续核：实质差分与非变化

比较前一精确版及 01-01 榜版本；之后的终稿不倒填本窗。采用结论见[报告 §4](../../02/README.md#4-证据与知识整合)，下列定点更正依据[第二批独立证据回执](INDEPENDENT_SECOND_FINAL.md)。

| 材料 | 精确比较与局部处置 |
| --- | --- |
| SOLAR [v1](https://arxiv.org/pdf/2312.15166v1) → [v2](https://arxiv.org/pdf/2312.15166v2) | v1 既有 32→48 层，两阶段的退化与恢复已明写在 §3 Pretraining。v2 §2/Fig.1 新增按硬件约束和目标规模选择 `s=48`、得到裁剪量 `m=8`；Limitations 交代未验最优值及继续训练费用限制比较。两版 Table 2 只比最终 checkpoint，无配平中间态或裁剪消融；是对采用条件的重要收窄，不是新增模型或提速实验。Owner 为 `TRAIN-PRETRAINING` 的成长训练和 warmstart，不在 Ch17 单层算子追加配方。 |
| RAG Survey [v1](https://arxiv.org/pdf/2312.10997v1) → [v2](https://arxiv.org/pdf/2312.10997v2) | §7 已有组件/端到端和三个 judge；v2 以 §7.1–7.3/Table 2 整理指标、工具和目标，并删除 v1 §7.3 对 ARES 无指标限定的劣势描述。[ARES v1 §5.1/Table 1](https://arxiv.org/html/2311.09476v1#S5.SS1) 在用已知标签构造的模拟系统排名上给出两项平均 Kendall τ 正差，不含答案忠实度；不是 v2 自做新基准，也不推出 ARES 普遍占优。模态扩展从旧 §9 已有的泛化展望改排组织，未提供新干预或收益。 |
| [Factoscope v1](https://arxiv.org/pdf/2312.16374v1) → [v2](https://arxiv.org/pdf/2312.16374v2) | §3.4 训练和查找由 similarity / 最大化表述替换成 distance / 最小化；前者含不相容的目标表述，后者明确距离间隔和 nearest support。Table 2–3 没变；没有重新跑的证据。重要实现规范纠错。 |
| [LSR v2](https://arxiv.org/pdf/2306.11980v2) → [v3](https://arxiv.org/pdf/2306.11980v3) | v2 §3.1 的八人叙述与 3+6 性别计数不符；v3 §3.2/Table 1 明列 3 pilot 与 15 full，不能沿用 v2 分母。§4.1/Fig.3 的 5.58 个百分点、配对 `p=0.025` 来自 §3 先无辅助再有辅助的固定顺序；未随机对换，不能区分助手与练习/顺序效应。工作正确率、发送频率、自评负担和建议正确性不是同一指标。 |
| [Good Guesser v1](https://arxiv.org/pdf/2307.06166v1) → [v2](https://arxiv.org/pdf/2307.06166v2) | 两版皆有 recognition/reasoning，v1 附录已有灰度；v2 §6.3/Fig.9 新增低质与 sketch 场景并把判别/生成读出放在同一有限测试。不得把年龄/国家分类、原始质量、视觉依赖因果和隐私结论合成一个指标。 |
| [DiffusionVG v1](https://arxiv.org/pdf/2310.17189v1) → [v2](https://arxiv.org/pdf/2310.17189v2) | 旧稿已有去噪 refinement、DETR 及两个 benchmark；v2 §4/Table 1 加 TACoS 以及同 C3D 特征的 1/5 步结果，新增的是另一视频 grounding workload 的步骤—命中取舍，不是新采样器或实际加速。 |
| [Multi-Agent Behavior Retrieval v1](https://arxiv.org/pdf/2312.02008v1) → [v2](https://arxiv.org/pdf/2312.02008v2) | v1 §V.H 已描述实机采集与训练，v2 §V.H/Figs.6–7 新展示 sim 候选与目标轨迹-only 的实机过程对照，不是系统性的真机成功率表。仿真 Table I/II 与一个真机示例分开。 |
| [Compositional Abilities v2](https://arxiv.org/pdf/2310.09336v2) → [v3](https://arxiv.org/pdf/2310.09336v3) | v3 §3/Fig.7 有具体 toy 分析，但 [同届出版原件 §3 p.7–8](https://proceedings.neurips.cc/paper_files/paper/2023/file/9d0f188c7947eacb0c07f709576824f6-Paper-Conference.pdf#page=7)已有相同独立、固定成功率、不可遗忘的模型与联合学习概率；按已公开内容转录，不作本窗新证据。 |
| [Cooperative Reasoning v4/v5](https://arxiv.org/abs/2210.16257v5)、[MM-TTS v2/v3](https://arxiv.org/abs/2312.10687v3)、[Experiential Co-Learning v1/v2](https://arxiv.org/abs/2312.17025v2) | Cooperative Reasoning 有作者移除及单位/版戳变化，不是普通拼写；另两组是现成例句一个形容词或拼写修正。未见方法、证据或表值变化。 |
| [Graph Neural Prompting v1/v2](https://arxiv.org/abs/2309.15427v2)、[LLM4Drive v2/v3](https://arxiv.org/abs/2311.01043v3)、[LLMBI v2/v3](https://arxiv.org/abs/2312.14769v3) | GNP §4 Tables 1–3 与关键训练/读出原则同一，变化集中著录和几处说明/编排；LLM4Drive 补近期相关工作与分类说明，未新增闭环/规划代价对照；LLMBI 同指标准则，更新致谢/附录排版而非 bias 测量合同。 |
| [PanGu-Draw v1](https://arxiv.org/html/2312.16486v1) → [v2](https://arxiv.org/html/2312.16486v2) | 精确 v2 大 PDF 一次下载不全，改用官方版本 HTML 恢复。按 article 的段落、表格、图注提取 97 项，去空白后两版有序相同；两稿核心文字、实验数值和图注无变化，不据此声称所有图像资产二进制等价。 |
| [Diffusion 安全研究 v5](https://arxiv.org/abs/2306.06874v5)、[Split Learning 安全研究 v2](https://arxiv.org/abs/2310.10483v2) | 官方版史确定 Replace 身份。主题增量落在攻击方法，不运行、不留攻击细节，不作防御能力认证或 Books 更新；作者和复核者只处理安全门槛及归属，不拿后来版本覆盖当日。 |
