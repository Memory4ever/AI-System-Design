# 2025-08-21 · 独立有界后批

Avicenna，非日报作者。08-20 BJT，不重跑已核七项和首批。基于[已复取的正式 08-20 CS 原榜](https://web.archive.org/web/20250820120253id_/https://arxiv.org/list/cs/new)，对训练/推理执行、表示和可分离评价做标题筛选，Cross 专看相同主线，Replacement 增列撤回/数据不准/实质修订信号。读完整原榜题摘 16：New #1/69/98/255/278/303/325，Cross #479，Replacement #482/576/646/662/682/687/719/726；仅下列具名扩读原件。不是宽榜逐条负责或日级 Coverage；不读受限本文或运行代码。

## 新候选可执行项

| 具名原件 | 窄准入判断与标准读点 |
| --- | --- |
| #1 [EvoVerilog v1](https://arxiv.org/html/2508.13156v1#S4.SS5) | 建议标准，良性 HDL 合成评价：多设计目标的种群搜索与 idea tree 可拆，§4.5/Table 5 分别移除，两边 pass@1/5/10 并非同向；同模型与同样本数不保证同 LLM、编译、仿真或面积估计预算。核独立重复提示基线和相同 verifier，不生成代码、不外推芯片验证。 |
| #69 [Prune2Drive v1](https://arxiv.org/html/2508.13305v1#S4) | 建议标准：同保留 token 数下，跨视角覆盖选择与各视角比例是不同控制。Table 3 同 A100-80GB，DriveMM 的 6.40× 是 prefill，decode 1.09×，均分 59.1→57.4；DriveLMM-o1 只到 2.64×/1.04× 且 74.2→68.3。查 Table 4–5 的模块/距离消融、调参预算与低保留回退；只离线 VQA 和计算成本，不作驾驶安全保证。 |
| #255 [The Hidden Cost of Readability v1](https://arxiv.org/html/2508.13666v1#S3) | 建议标准：同 FIM 题的格式化/保语法压缩对照，Java/C# 等与 Python 语法必需格式不能共提配方；§2.4、§3.1–3.2 和 Table 1 核 AST 资格、模型/语言反退、token 与真实时延及恢复成本，不凭均值去格式或声称行为通用等价。 |
| #278 [CausalPlan v1](https://arxiv.org/html/2508.13721v1#S4.SS4) | 建议标准，只良性 Overcooked 仿真：学习的轨迹约束重排提案、再与失配时的 backup 拆开。Table 2 先有单/双提示，再有 no-backup/full，PBT 一格加 backup 反退；Fig. 4 是 BC proxy，不是真入组人类；附录 Table A3 的数据策略混杂不可省。不得称图已识别现实干预因果。 |
| #325 [COCO v1](https://arxiv.org/html/2508.13815v1) | 建议标准：旁路监测和保留上下文的局部回退是可分执行差额；Table 2 的同 Qwen3-8B 评分上升但 15.6→22.7 s，15.0 s 是换成异构监测者；布点是人工，不能称 O(1) 端到端、自动恢复或无副作用。只核良性分数与状态层分工，不核工具执行。 |
| Cross #479 [MMAU-Pro v1](https://arxiv.org/html/2508.13992v1) | 有贡献，但先隔离更早日期线索：Table 4 噪声/真音频（Audio Flamingo 3 47.2/51.7，随机 23.4）是实际混杂对照，不能称捷径已消失；Fig. 9 的同题选项对照另计。[作者群原 MMAU 仓](https://github.com/Sakshi113/MMAU/blob/8e0ed4cd58363e546dda52cc21f9a733e684bae3/README.md)的 09-04 固定提交回顾标 08-19，非当时公示证据。当前 Pro 代码仓/HF 数据仓元信息是之后创建，也不排除更早站点；有界重开只取 author site 的当时实档、带公开时间的 artifact 或明确首份正文。若没有真实窗前正文，保本窗正式 Cross 与回顾线索分述；固定 v1，不用现行榜回填。 |

代表边界：#98 [Datarus-R1](https://arxiv.org/html/2508.13382v1)保轨迹语料、分层 reward 和运行组合线索，当前已读的端点成绩没有隔离课程奖励、制备和缓存，只有出现同底座相应对照或独立当窗制品才就该主张重开；不取代码执行。#303 [DraCor](https://arxiv.org/html/2508.13774v1)是具名既有 MCP release 上的特定语料定性测量；§1.2–1.3 明示示例不易重现且答案依自身量尺仍错，不能把有工具/有文档的例子当可比可靠性提升，仅留代表关闭及失败边界。

## Replacement 与纠错

- **#576 Hawkeye：重要修订，实际正证。** [v1 §3.2](https://arxiv.org/html/2504.00424v1#S3.SS2)的长度罚项用正确答案 `len(a)`；[v2 §3.2、Table 2](https://arxiv.org/html/2504.00424v2#S3.SS2)的 Algorithm 1 与公式同改为原始 CoT `len(c_orig)`。v2 新增 CoT-Valve/O1-Pruner 陈列及 Hawkeye MATH500 80.1→75.5 的质量反侧，各行不同 backbone 不视为严格 head-to-head。新版指定的训练定义变化成立，但不证明旧实验用的是哪份实现或新罚项单因果；固定 v1/v2，仅记 08-20 修订，不重新评分旧家族。Ch33 奖励/训练参照与 Ch42 请求计时须分账，先保论文差额、非 Books PRE。
- **#687 LP-Spec：排除当窗官方撤回。** 原榜评论指出 §III 数据有不准确，[官方版本史](https://arxiv.org/abs/2508.07227#submission-history)交叉确认 v2（08-19 06:05:42 UTC 提交、本窗 Replacement）标 withdrawn；原榜仍呈摘要不能恢复其证据权。隔离 08-30 提交的 v3，不倒填，不引用性能、不评分。
- **#482、#646、#682、#726：正文可提取文本无实质信号。** 分别以 1908.04207 v3→v4、2507.08422 v1→v2、2508.05668 v2→v3、2508.13021 v1→v2 的官方精确 HTML 比对段落、表行和图注，文本一致；不声称图片像素、TeX 或代码全相同。#482 同核已有 PPoPP 2020 原发表；#726 已实见前档同家族 v1。分别不重复纳入。#662 的 v1→v2 仅见致谢人名修正，不是 compiler test 正确性差额。
- **#719 Atom-Searcher：旧家族，新增链接本身不认证新制品。** 前档具名已见，精确 v1/v2 论文比较只见前部加 `Research-Venus` 代码链接，正文/表格文本同核。[官方仓有限比较](https://github.com/antgroup/Research-Venus/compare/5bdbfed45b3535bb8af94fa08a370f8c5b91cce3...78ea216d72da69f8926c6e9019a87d9e8869ff0a)在窗内边界只见 README、中文 README 和一张结果图变化。仓创建和提交时间不代首次公开；仅当有固定当日完整制品或文档实际改变可执行接口再局部重开，不按论文重要修订，不访问运行流程。

交作者的可执行项是五个 New 的最小证据、#479 的日期/来源角色、#576 的重要修订采用与实际点校；这批不是后续全榜或 DAY。
