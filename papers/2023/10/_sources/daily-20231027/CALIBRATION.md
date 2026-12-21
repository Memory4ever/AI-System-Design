# 2023-10-27 独立落稿复核

复核者：Heisenberg，非 [日报](../../27/README.md) 和 [发现账](DISCOVERY.md) 作者。本窗为北京时间 2023-10-26；只核三条实际稿、Redco 首批及具名排除，不签整日报。依 SHA-256 `1ab5ce513515ff0241d12b89b3870c07f2d0d18f060dfb3f075a5c31450fe8bc` 的[同期 CS 榜](https://web.archive.org/web/20231026103551id_/https://arxiv.org/list/cs/new) 定点实见 147/246/339/371 都是 New，不扫其他位置；#246/#371 的同题会务记录复用作者已核的 12-02 `odate`，不从录用 `pdate` 推早公开。

- **#246 1-PAGER，落稿通过（6；已有覆盖）。** [v1 §7 Tables 1–3、§8](https://arxiv.org/html/2310.16568v1#S7)：NQ-Open 无约束／约束的 Hits@1 29.3/46.3，答案 EM 29.3/31.7；同 1P 路径检出的 top-1 给 T5 Reader 才完整回读，NQ EM 34.2、TREC 38.5（1P 36.4）、WebQuestions 20.4（1P 20.5）。Table 3 的固定 beam=1 反而是约束 28.7 < 无约束 29.0，beam=5 才分别为 31.7/29.3；编辑可补这句反例，不把约束效果写成单调。区分索引存在、答题器读取与答案归属；[Ch76「生成 Document Identifier」](../../../../../books/part-07-agent/76-rag.md#生成-document-identifier-把排序压力移到编码与解码)直接已有 FM-index 字符串资格不证明相关性、前缀误选、全文回读和总费，不增写。
- **#339 ConvNets/ViTs，落稿通过（5；已有覆盖）。** [v1 Figure 1 / 微调段](https://arxiv.org/html/2310.16764v1)：JFT-4B 的 NFNet-F7+，约 110k TPU-v4 core-hours 预训练、1.6k 微调，ImageNet 90.3%；重复增强换配方且作者保持微调总计算不变，得 90.4%，不是预训练增益。ViT-g/14 的 JFT-3B、90.2%、210k TPU-v3 core-hours 出自旧结果，120k TPU-v4 是用原代码测速度后的估算；NFNet 又针对 v4 优化，不能据此批准架构普适等费或跨硬件优胜。最小预训验证 loss 不总给最佳迁移。[Ch7 联合外推](../../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推)已区分预算、架构/超参、数据分布和留出任务。
- **#371 LLM-FP4，落稿通过（6；已有覆盖），补窗前项目去重。** [10-17 09Z 公开归档](https://data.gharchive.org/2023-10-17-9.json.gz)的 PushEvent `32619093100` 09:59:35Z（北京 17:59:35），main head `367a8bfc3170f56217d7b76f2f2ae20cc9ba7eb3`；[固定仓树](https://github.com/nbasyl/LLM-FP4/tree/367a8bfc3170f56217d7b76f2f2ae20cc9ba7eb3)只有 [README](https://raw.githubusercontent.com/nbasyl/LLM-FP4/367a8bfc3170f56217d7b76f2f2ae20cc9ba7eb3/README.md)，只有题名／EMNLP 信息及待发布代码，无论文、方案和采用的表，不能记项目或代码首次。实读 [v1 §§4.1–4.2、Tables 1/6](https://arxiv.org/html/2310.16836v1#S5)：精确迁到权重侧的是通道整数指数偏置，activation 仍有 per-tensor 共享实数 scale。LLaMA-13B 32 条校准的 4/4/4 FPQ baseline/FPQ 为 44.5/63.1，16/16/16 为 68.9（不声称该未量化行也消耗 32 条）；4/4/8 简单 MinMax FP 67.9、FPQ 67.5。40nm、0.5GHz 下 E2M1/mixed MAC 443/432 µm² 为 HDL 综合后的面积，不是实际 GPU 路径。实读 [Ch49 校准与布局](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)和实际低位消费段，已有条件、数值与执行分账。
- **#147 Redco 首批可销账，仍未落实到报告。** 复用此前 [0.4.7](https://pypi.org/project/redco/0.4.7/) 与 [0.4.8](https://pypi.org/project/redco/0.4.8/) 两个匹配 PyPI 哈希的确版 wheel：旧版 `mesh_utils.py` 及 METADATA 已有命名驱动切分及多设备可运行表，未见三工具效率表；不把旧代码的物理轴号直接等同论文的逻辑方向。仅给 [v1 Table 2](https://arxiv.org/pdf/2310.16355v1#page=3) 的 4×A100、FP32、AdamW 两种 WikiText 微调工作点 `2+2+2=6`：Redco 快于 FSDP、慢于 Alpa，PPL 排序另计，未证等 token/训练/端到端预算。建议仅报告；Ch37/40 已有成对布局、通信和运行时分工。目前 §3–4 未列 Redco，不能签其实际稿。
- **具名边界。** 从历史 ICLR 原 API 导出复核 #84 的 `TLADT8Wrhn`，公开 `odate=1697213872796`，当时摘要已披露时间切片评估、rehearsal 和约 2.5× compute 结论；不能重收这些，[固定旧附件](https://openreview.net/pdf/4efe9356c58714bf237c6daa1e217dac8f7497fc.pdf)或可定日且可逐差的独立对照是重开条件，本次未取得旧表。CLEX/TD-MPC2/SEDD 复用已核早摘要与固定附件 403，不用晚版本。复点 [Spectron 早稿 Table 4](https://arxiv.org/pdf/2305.15255v3#page=9) 已有 6.1/22.9 对 6.5/21.9、ASR 后文本打分；同日博客不重计。 [MLCommons 10-26 公告](https://mlcommons.org/2023/10/mlcommons-announces-the-formation-of-ai-safety-working-group/)是基于 HELM 的计划，非当时发布的可执行评测，不展开操作性测试。 [Meta 具名项目早稿](https://arxiv.org/abs/1910.09143)已述相同探索机制；旧正文之外不由当日目录另起家族。沿用先前 OpenAI/DeepMind 两个安全范围内的具名排除。

**不签 §6。** 三条已落稿的实证与 Books 处置可采用；请作者落 Redco 到 §3–4、在 §5 用此回执销首批准入并同步 FP4 的早仓。§2 仍有现/旧 FAIR、Qwen/Qwen-VL、DeepSeek-Coder、Moonshot、Z.ai、ERNIE 的具名可执行入口，以及 arXiv 余下相关题摘和确版修订，均非本批日级验收范围。未改日报、Books 或共享状态。

## 四项现稿回核：局部通过，不签整日

复核者：Heisenberg，非本小节核对的 [§§3–4 四项证据稿](../../27/README.md#4-证据与知识整合)作者。前回执未变的版本、公开日期与 Books 比较可复用。本次实际看了四条 §3 与对应 §4：#246 已补 beam=1 的 28.7 对 29.0 反例；#371 已补 10-17 固定项目仓只有 README 的边界；#339 未见影响原回执的实质更改，仍区分 90.4% 的微调增强与预训练、估算与实测。这三项的证据和无 Books 写入处置保持通过。

#147 Redco 实际稿通过。复点 [v1 §2.1–2.2 / Table 2](https://arxiv.org/pdf/2310.16355v1#page=3)、旧 wheel 的既有规则回执及 [Ch37 成对布局](../../../../../books/part-04-training-system/37-tensor-parallel.md)：两组 WikiText 工作点均绑定四张 A100、FP32、AdamW；OPT-2.7B 的 18/27/16 分钟、PPL 10.31/10.29/10.43，GPT-J-6B 的 34/48/29 分钟、PPL 8.45/9.11/9.01，顺序是 Redco/FSDP/Alpa；Redco 均未快于 Alpa。没有把已公开的名字驱动分轴、名义预算或单表拓扑冒充新机制、等 token 成本或通用选型。四项局部证据与 Books 处置现已核完；§2 机构及 arXiv 余项须另验，本回执不签 DAY，亦不覆盖后续由本复核者新增的作者稿。

## 续作者十项的独立实稿

复核者：主对话，非这十项写入者。重取同期官方原榜 1,298,161 bytes，同 SHA-256 `1ab5ce513515ff0241d12b89b3870c07f2d0d18f060dfb3f075a5c31450fe8bc`；逐项重映射 6 个 New、4 个 Replacement。与 [§3–4](../../27/README.md#3-候选与判断) 实际稿对照定点证据、采用及反侧，日期不移，不复现、无 Book 写入。

| 具名身份 | 原件、局限与处置 |
| --- | --- |
| #351 QMoE | 固定 v1 Tables 6–7/Fig.5：整个制品 3142/158.6 GB、0.807 bpp 与模型三值化不是同口径；C4 损失 1.18/1.26。同代硬件实跑仅压缩侧，原始模型是按旧权重共享代理估出来的理想端，不能说实测相对快。Ch49 区分可逆编码与有损量化，维持覆盖。 |
| #364 CommonCanvas | 固定 v1 §6.2/Fig.7：SD2-base 盲序配对，S-C 37%、S-NC 38%，L-NC 未测得显著差异不是等效；不同骨干不隔离样本、标签或许可类型。Ch27 的来源与分区合同仍适用，保有限报告。 |
| #286 RECAP | v1 Tables 1–2、§6：同 250K 续训比较 17.53/14.84 而非未续训的 17.87；成功图 33.4%/48.1% 和每提示至少一张 60%/76% 两组分母。1M 的可视化/人评另计。本窗增量是 PaLI 与此前固定模型对照，不是 DALL·E 3 的重做；Ch27 已有重标与验证。 |
| #520 DoReMi | 两版 Algorithm 1 的 `c=1e-4→1e-3`，旧表数值在父子依旧；表头 log-pplx 与 oracle 的数据选择均是澄清，不给今后生产默认，也不证明实验归因。仅报告。 |
| #503 API-Bank | v1 Table 1 三档 214/50/8，和为 272，而摘要/正文为 264，调用均为 568；应保印式不一致，不据 272→314 准确算增量率。v2 Tables 2–3 训练 1,888 对话/2,138 APIs 与评测 314/73 分开；Plan+Retrieve+Call 70.00/22.00 与 Retrieve+Call 37.04/38.52 不推统一可靠性。Ch66 有各责评价，只核收录口径，不读或运行工具动作。 |
| #345 Data Provenance | v1 Table 2 分母 1,858，原始 GitHub 1,339 与审计 570 支持有限补齐；另两载体表注确与表格不一致。仅存原印、许可不是效率或自动许可结论；Ch27 已覆盖链路追溯。 |
| #140 RCAgent | v1 §IV.B 和 §V.D/Table V 的 161 离线规整成功分析与 36 个人工代表题，评分 1.36/2.47/2.92 不等解决比例。只核防御性诊断评测，不读或复述操作/工具机制；保 Ch67 及有限日报。 |
| #585 AgentBench | 两 PDF Tables 1–3 的 25→27，纸牌 Win Rate→Reward 和侧向思维 100→50，不能把协议变化当模型进步。家务 78.0 在两版不构成其它切片不变；Ch66 已承载版本化评价。 |
| #141 约束生成 | v1 Tables 2/6 中 .9933 与结构指标不共用分母；同组精确长度 .12 与容差 ±3 的 .68 支持验收定义重要，不支持硬约束实现。Ch44 无需补默认机制。 |
| #628 LLM-Embedder | v1 Tables 1–4 无 v2 App.C/Table 12 跨生成器实例；Qwen 的 PopQA .4447/.4782 与 MMLU .5787/.5762 方向相反，不能用作统一选择或端到端 SLO。Ch76 现有检索和实际生成结果分测。 |

上述十项仅有 API-Bank 同族 v1 计数的透明化修正，不改现刊时间、分数和采用结论；本回执不涵盖此后新稿及尚需精确核对的 §5 来源，不签整日。

## 最后两条候选与整日复核

复核者为主对话（非三批实稿作者）。从同期官方回放原件重算 Thu 26 三段 373/36/261，并确认最后五个 ID 位置 #185/#190/#341/#362/#106。API-Bank 的旧版 264 与三档加总 272 已在日报分明，保留原调用分母 568 和不同比较人口。

- DDCoT v1 Tables 2(b)/3 实核 62.82/72.93（原图代入与仅文本）、78.19/83.34/77.49（不确定路径与联合推理条件），同 ScienceQA IMG 分片，不签解释忠实。依同题会务公开钟而非排期字段，Ch23 分层已覆盖。
- DEFT v1 Table 2 与 §6 的 32.5% 工作点、Asset 46.8/44.7、WNC 79.0/80.2 实核，是有标注编辑任务中的无标签选择过程。并非等 token 或净费用，早匿名稿无可核窗前可见性；Ch27 已有切片、费用与独立回归。
- 复点三名 ICLR 题摘导出的 ID 和版本边界。PromptAgent 的 Table 1 均值改善与 Object Counting 反侧、DreamCraft3D 的参考视角与另一视频人评、CycleAlign 的两类裁判对照都见 arXiv 固定 v1，早论坛身份和核心不意味着早附件已包含这些表。本轮另取 DreamCraft3D 带 Memento 的项目页，Code 按钮确为禁用，非 DeepSeek 代码发布。早版无确表时只作 §5 保留。
- 复用原四项与十项回执及来源账的具名高信号排除。另复核 OpenAI 07Z 拟建能力公告、Google 的旧同族与筹组公告、Meta 当窗精选、DeepSeek 具名项目页、分支空片及 Seed 的有限 2023 题录边界；不把相邻日期、当前目录或缺档当同期全量覆盖。其余核取范围及恢复条件见 §2。宽榜未逐篇开全文，暂停源未恢复。

结论：通过。16 个家族都有确版证据和 Books 决定，无实际书稿待复核；终态保留不作正面证据、Books 或无遗漏断言。
