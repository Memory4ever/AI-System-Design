# 2023-06-10 Daily：其余具名 arXiv 线索的作者决定

范围为北京时间 2023-06-09，UTC `[2023-06-08T16:00:00Z, 2023-06-09T16:00:00Z)`。编号来自[同期原榜](https://web.archive.org/web/20230609151816id_/https://arxiv.org/list/cs/new)（New/Cross/Replace 358/67/209）及 [Discovery 的补查清单](DISCOVERY.md#主题补查与确版回证)；不是从论文印刷投稿日推公开日。Replace 实读父子确版，以同期公告和版本历史绑定相应修订，未使用以后版或 Catchup。本文不包含其他主题的整日覆盖，亦不是独立复核。

## New：五项标准完成、两项不纳入

| 事件与确版 | 实际采用的贡献、对照和限制 | 作者决定 |
| --- | --- | --- |
| #96 [Temporally-Composable Diffuser v1](https://arxiv.org/html/2306.04875v1#A3.T6) | §§4–6 把较远历史、当前状态演化和预期回报分成可组合的扩散条件。Gym-MuJoCo 三任务与三种离线数据样式，Table 2 按作者的 successful 口径（跑满环境时限且仍能取得回报）均值为 TCD 85.67、RTG-TS 82.87；Appendix C Table 6 按 general 口径为 77.65、66.45，不加即时状态条件的 HC-RTG-TS 为 77.17。不能混用两种口径；仍需多步去噪，三类条件贡献不均，也不是控制部署或延迟结论。 | 2 + 1 + 2 = 5，标准完成，仅报告；Ch26 不据离线模拟结果扩写运行边界。 |
| #130 [InfoPrompt v1](https://arxiv.org/html/2306.04933v1#S5.T3) | §§3–4 冻结编码器，从输入编码软 prompt，分别用任务 head 与编码表示约束学习；是互信息下界的代理目标。Table 3 并列每任务 64、256 个训练样本两种设置，软提示方法都用四个软 token；表尾均值 InfoPrompt .5559、WARP .5077、两辅助项均去掉 .4925、全量微调 .6153。附加目标要计算，按训练步收敛不能换算成端到端时延。 | 2 + 1 + 2 = 5，标准完成，仅报告；不替代 PEFT 的成本划分，也不外推到大型生成模型。 |
| #194 [ODiMO v1](https://arxiv.org/html/2306.05060v1#S4.T1) | §§III–IV 同层切输出通道，联合选择精度与不同加速器，按慢的一支和能耗约束学习切分，再重排输出通道以合并。DIANA 260 MHz、CIFAR-10，Table I 的实测延迟、实测能耗与准确率：All8 为 1.55 ms/38.71 µJ/90.70%，Small-Lat 为 1.07 ms/34.43 µJ/90.38%，Small-En 为 0.80 ms/25.94 µJ/90.17%。不是搜索估算，搜索、重训和布局代价需单列，不移植为 GPU 或 LLM 的收益数字。 | 2 + 2 + 2 = 6，标准完成，仅报告；Ch49 不改量化收益的实机口径。 |
| #240 [Towards Autonomous Testing Agents via Conversational Large Language Models v1](https://arxiv.org/html/2306.05152v1#S3.T1) | 普通软件测试层面的 §III/Table I 是任务分类，§V 是一段人机交互演示，§VI 未给可控的闭环验证、匹配基线或测试收益。 | 未纳入本次：没有可审系统增量，不扩充泛用案例。 |
| #245 [Robot Task Planning Based on Large Language Model Representing Knowledge with Directed Graph Structures v1](https://arxiv.org/pdf/2306.05171v1#page=8) | §§III–V 用任务树先分解抽象装配技能，再绑定具体执行接口。Table 3 的递归任务，GPT-3.5/4 的格式均 100%，参数 100%/81.8%，计划 0%/100%；Table 4 非递归分解两者计划均 83.3%。计划由三人中的两人判定，不是执行结果；少量人工样例、提示分解和接口绑定成本仍在，格式通过不能当任务通过。 | 2 + 1 + 2 = 5，标准完成，仅报告；不把计划评分加入 Ch26 的实机验收证据。 |
| #257 [RETA-LLM v1](https://arxiv.org/html/2306.05212v1#S4) | §§2–4 串接改写、检索、证据摘取、生成与核验；§4 为单个服务演示，无同条件消融、独立真实性或服务质量对照。 | 未纳入本次：模块组合未显示新的检索/生成机制或可判别取舍。 |
| #345 [ProxNPI v1](https://arxiv.org/html/2306.05414v1#S4) | §3.2/Algorithm 1 对目标提示与源提示的噪声预测差设阈值；源提示不是空提示。可选校正在当前预测的干净潜变量上，对未编辑位置做一次显式掩码残差更新，不经去噪器反传、不逐图重调空提示嵌入。§4 Figs. 3、5、6 只给定性对照；仍需 DDIM 反演、双条件求值及阈值/掩码计算，没有端到端加速凭据。 | 2 + 1 + 2 = 5，标准完成，仅报告；Ch24 不据定性对照把它升为通用编辑默认路径。 |

## Replace：四项材料差额、八项不重收

不把家族当作新论文，不改最初公开日期；这里的日期只指修订公告。材料差额仅报告，不据局部排序或适用范围修改 Books。

| 事件与父子确版 | 版本差额和决定 |
| --- | --- |
| #475 [v2](https://arxiv.org/html/2210.12023v2) → [v3 Fig. 6](https://arxiv.org/html/2210.12023v3#S5.F6) | 父版已有操作数干预与另一路文本表面干预。v3 §5.4 的 LLaMA 系列及 Alpaca 新数据只对应操作数：TCE 不限制正确答案，DCE 保持正确答案。按预测变化口径，LLaMA 7B/GPT-NeoX 20B 的 `TCE_cp−DCE_cp` 为 9.0/5.2 个百分点，不与置信度口径混用。Alpaca 的操作数 TCE 和 DCE 均降、差值仅由 9.0 到 9.5 个百分点，不声称表面鲁棒性或准确率提高。采纳新增评估切片，仅报告。 |
| #493 [v2](https://arxiv.org/html/2212.10029v2) → [v3](https://arxiv.org/html/2212.10029v3) | 对读方法、正文 6 表与 12 图的呈现；定位到评价模型脚注中的 GPT3/GPT-3 书写变化，未见方法或结果改变。不重收。 |
| #494 [v2 Table 1](https://arxiv.org/html/2212.10754v2#S4.T1) → [v3 Table 1](https://arxiv.org/html/2212.10754v3#S3.T1) | bAbI Task 2 保留 GPT-3 单样本 56.5% 和 Codex 三种代码提示 99.1/78.7/67.0%；v3 补同为 Codex、同为单样本的自然语言 57.8%。这比跨模型对比更能区分表征，但没有控制提示内容和外部状态，不外推到真实故事写作质量。采纳新对照，仅报告。 |
| #570 [v2 Table 1](https://arxiv.org/html/2305.07895v2#S2.T1) → [v3 Table 1](https://arxiv.org/html/2305.07895v3#S2.T1) | 本次新增 IAM 手写与 ReCTS 中文识别，各 3,000 样本。BLIP-2 FlanT5 XXL 为 40.50/0，监督参考为 91.24/94.77；§2.5 指出 ReCTS 的 94.77 是归一化编辑距离参考，不与 LMM 子串命中按同一准确率比较。ESTVQA 英／中 42.46/0.04 与未按语言拆分的监督参考 43.26 在父版已存在。图像尺寸、监督数据不齐，版本均值的人口也变了。采纳新增切片，仅报告。 |
| #571 [v1 Table 3](https://arxiv.org/html/2305.08714v1#S4.T3) → [v2 Table 3](https://arxiv.org/html/2305.08714v2#S4.T3) | 两版 §4.3 零样本表 168 个归一化单元一致。v2 增补原生模板和附录 C 生成标签提取说明，能辅助复现，但未见重跑证据或成绩改变。不重收，不把补写说明当作新结果。 |
| #575 [v1](https://arxiv.org/html/2305.10782v1) → [v2](https://arxiv.org/html/2305.10782v2) | 两版 46 表归一化内容一致；11 图中 Fig. 1 的资源文件更换，实看两张导出图，输入类别、模型类别、四种效应及图示关系一致，属于示意图渲染差异，不是新实验。§4 未见数值距离和 MDS 主张变化。不重收。 |
| #580 [v1 Table 2](https://arxiv.org/html/2305.14825v1#S4.T2) → [v2 Table 2](https://arxiv.org/html/2305.14825v2#S4.T2) | 同标为 ChatGPT few-shot-CoT 的溯因结果，符号 9.81→18.2、语义 9.77→21.8；v2 填补部分 GPT-4 空格，并新列 ProofWriter Table 3 的深度切片。深度 5、零样本符号 52.8、语义 51.4，不支持各条件下语义皆优；版本未给足归因于某一因素的配对对照。采纳修正结果和新边界，仅报告。 |
| #585 [v3](https://arxiv.org/html/2305.17303v3) → [v4](https://arxiv.org/html/2305.17303v4) | 对读技术主文，归一化 23 段、3 表和 6 图未见训练机制变化；附录命名变化不是新增方法。垂直领域验证不入范围。不重收。 |
| #614 [v2 撤回通知](https://arxiv.org/abs/2306.03414v2) | 精确 v2 明示撤回，保留事件状态，不复收原稿，也不拿后来的 v3 替代本次事件。 |
| #617 [v1 Table 1](https://arxiv.org/html/2306.03604v1#S5.T1) → [v2 Table 1](https://arxiv.org/html/2306.03604v2#S5.T1) | 改题名与规划定位；四个 MiniGrid 设置、可比表和 15 图的资源比对未见新增结果，作者仓已在 v1 对外引用，v2 的文字不构成制品首公开。不重收。 |
| #631 [v1](https://arxiv.org/html/2306.04431v1) → [v2](https://arxiv.org/html/2306.04431v2) | 两版方法与对照的归一化清点为 80 段、17 表、6 图，未见结果或约束变化；资源名比较不是逐像素检查。不重收。 |
| #634 [v1](https://arxiv.org/html/2306.04607v1) → [v2](https://arxiv.org/html/2306.04607v2) | 两版归一化清点为 52 段、16 表、15 图，未见方法和结果改判。同期第一份回放早于 v3 提交，不拿最新版替代 v2；[原 v1 记录](../../09/README.md#4-证据与知识整合)不改。不重收。 |

## 分类补检和交接边界

本轮另按注册 12 分类（`cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`）用 [Internet Archive CDX 精确日期示例](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&from=20230608160000&to=20230609155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=4) 逐个查 `arxiv.org/list/<class>/new`；12 次均成功响应但无快照记录。结果不证明这些分类没有公告或独立补条。恢复要拿到同窗的官方分类榜/同期公告，或将分类清单条目与具体公告及确版逐项绑定；现代页面的提交日不单用。已回放的同期 `cs/new` 和本次具名闭合不替代这一步。

五条 New 及四条 Replace 差额已收回[主稿 §3/4](../../10/README.md#3-候选与判断)。按 [A 批非作者回执](TAIL_REVIEW_A.md)，已修 #345/#475/#570 与 #194 的能耗用词；同批 #386 在主稿修正，待非作者读回。两条 New 排除、八条 Replace 不重收已给出作者证据，另待复核。Cross/分类补检见 [Discovery](DISCOVERY.md#分类查询交叉核对)。不动既有 14 项、共享 Books 或候选日期，不签整日。
