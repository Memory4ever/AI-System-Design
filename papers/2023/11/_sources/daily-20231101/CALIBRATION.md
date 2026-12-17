# 2023-11-01 Daily：独立首批准入校准

复核者：11-07～11-11 独立作者（非 11-01 作者）。检查于 2026-12-11 10:39 +08:00 左右。仅五项：四个拟准入均可继续证据审阅，一个范围排除成立；**不代表整日报、证据或 Books 通过**。

## 日期证据

独立重取[同期 15:21:39Z 原榜](https://web.archive.org/web/20231031152139id_/https://arxiv.org/list/cs/new) HTTP 200，解压响应含 `</html>`，New 榜头 Tue, 31 Oct 23，以下五个 ID 确实在 New 而非 Cross/Replace。对时：[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)为 Monday 20:00 EDT（Tuesday 00:00Z / 08:00 BJT），另核所列精确 arXiv DOI API 的 `arxiv.content`、`findable` 及 `registered`。不将登记、提交或抓取时刻写为单篇公告时刻。

| 榜位 / 家族 | v1 Submission History UTC | DOI registered UTC | 日期结论 |
| --- | --- | --- | --- |
| #251 2310.18813 | Oct 28 20:36:36 | [Oct 31 05:06:17.000](https://api.datacite.org/dois/10.48550/arxiv.2310.18813) | 周末提交，正常最早 Oct 31 00:00Z；最晚界同北京时间自然日，与同期榜一致。 |
| #390 2310.19102 | Oct 29 18:33:05 | [Oct 31 05:13:08.000](https://api.datacite.org/dois/10.48550/arxiv.2310.19102) | 晚于 Friday 14:00 EDT 截止，正常最早 Oct 31 00:00Z，同上。 |
| #134 2310.18581 | Oct 28 04:07:58 | [Oct 31 05:00:41.000](https://api.datacite.org/dois/10.48550/arxiv.2310.18581) | 周末提交，正常最早 Oct 31 00:00Z，同上；Nov 7 v2 不代今次 v1。 |
| #33 2310.18356 | Oct 24 00:47:26 | [Oct 31 04:55:15.000](https://api.datacite.org/dois/10.48550/arxiv.2310.18356) | 两界跨日，不能独立定日；同期 New 直接支持 Oct 31 公告。v2 记录为 Oct 31 04:21:33Z **提交**，不与当日 New 的 v1 合并。当次不需比较 v2 正文。 |
| #21 2310.18341 | Oct 22 06:22:37 | [Oct 31 04:54:53.000](https://api.datacite.org/dois/10.48550/arxiv.2310.18341) | 两界跨日；同期 New 直接支持 Oct 31 公告。只核范围，后续版本不需展开。 |

按精确题名、作者及具名项目查早发反证：[Su 合作者出版表](https://christina.giannoula.workers.dev/pages/publications)仅回指 arXiv 月份；[Atom 作者仓接口](https://api.github.com/repos/efeslab/Atom)的创建值为 Nov 7 06:46:09Z，正式 [MLSys 2024](https://proceedings.mlsys.org/paper_files/paper/2024/file/5edb57c05c81d04beb716ef1d542fe9e-Paper-Conference.pdf)也不是更早原件，两者均不代 v1。[LITE 合作者主页](https://agneetchatterjee.com/)未提供早于榜的同稿独立时钟；[LoRAShear 作者承诺仓](https://api.github.com/repos/microsoft/lorashear)当前 404，只说明未能验证公开实现。第三方把 10-24 等 arXiv submission 显示成 Published 不构成早发反证；未找到比当窗更早的同核心公开稿，不声称所有渠道都不存在早稿。CXR 的[正式期刊记录](https://link.springer.com/article/10.1007/s00330-024-11339-6)标 2025-01-15，未阅读临床正文或采用内容。

## 独立判断

| 精确版 | 处置与证据边界 |
| --- | --- |
| [Speculative decoding × batching v1](https://arxiv.org/abs/2310.18813v1) | 准入。原有固定草稿长度把资源余量当常数；将 batch 影响走到 profile/成本模型及自适应长度选择，改变 Ch48/Ch56 的运行选择。主证据须分开固定批试验与动态流量、草稿/验证成本及 acceptance；不把等于某固定基线写成跨硬件调度优越性或 SLO。 |
| [Atom v1](https://arxiv.org/abs/2310.19102v1) | 准入。仅降权重位宽不能买到低位激活算力；细粒度与混精定标把精度约束放回低位 W/A 服务路径，值得核 Ch49。原榜 v1 摘要的两个吞吐上限与后续版圆整不同；正式数字须用 v1 同模型、设备、负载、延迟目标和对照核，不用 v3、2024 代码补造 v1 实现。 |
| [LITE v1](https://arxiv.org/abs/2310.18581v1) | 准入。用中间层额外 SFT 损失让 token 可依据中间置信度提前退出，区别于只测未训练中层 logits、也非 verifier 保分布。核 Ch44 的深层 KV 缺省、跨 token 的恢复路径及质量/FLOPs 对照；先不把平均计算节省说成墙钟或在线收益。 |
| [LoRAShear v1](https://arxiv.org/abs/2310.18356v1) | 准入。面向的是结构裁剪时的依赖及知识恢复，不是普通参数高效微调；通过依赖图找共享结构、渐进裁剪适配子空间后分阶段恢复，能改变何时决定真正删除结构的判断。核裁剪后实际 base 形状、恢复预算、质量离散程度；磁盘、参数和线上吞吐不可互换，不声称已经验实现。 |
| [CXR-LLaVA v1](https://arxiv.org/abs/2310.18341v1) | 范围排除成立，仅作非操作性范围抽核：目标为特定医学影像应用，标题与摘要不显示可迁移的大模型架构、训练/推理系统或一般评价机制。未查临床方法、指标、数据或生医细节。 |

本回执只确认日期/准入与后续证据要求；待作者及后续阶段复核正文证据、其余候选和高信号排除、Books 与报告 §6。

## 追加校准：ChatGLM3 #93

2026-12-11 11:41 +08:00，仍为非 11-01 作者的局部独立回执。独立重取 [公开 PR 页面](https://github.com/zai-org/ChatGLM3/pull/93)，HTML 的 `createdTime`/时间元素一致为 `2023-10-31T12:26:56Z`（北京时间 10-31 20:26:56）；`mergedTime`/时间元素一致为 `2023-11-01T02:07:30Z`（北京时间 11-01 10:07:30）。[PR 原 diff](https://patch-diff.githubusercontent.com/raw/zai-org/ChatGLM3/pull/93.diff)以及 [精确提交](https://github.com/zai-org/ChatGLM3/commit/490f4cba29d2a951b3c19a5e1dabba3314b2cdb3)只对 `utils.py` 的 `generate_stream_chatglm3` 增同一三行。认本窗公开的候选实现，不认本窗已经合入或发布；作者提交时刻也不替 PR 的公开时刻。

**同意限定准入，2 + 2 + 1 = 5，仅报告。** 输入已转到模型设备，此后且在该路径继续生成前检查 `input_echo_len >= model.config.seq_length`；是 tokenizer 后按 input IDs 的长度，不是字符数，不检查输入加预留输出的总预算。等于上限与超过上限同走拒绝分支；无活动异常的裸 `raise` 按 Python 语义是 `RuntimeError`，低于上限仅为通过这个 guard。这里独立静态读取确版与条件，不启动模型、服务或重放用户请求；原作者的局部行为抽测也不等到达某 HTTP 状态、无部分输出、无服务器错误或准确的错误类型协议。价值是 Ch42 的入口准入/错误承诺不同于生成函数局部拒绝，Ch43 的实际 prefill 预算仍须另证；不提议改书。需进一步提升为 API 保证时，定点取同一确版外层 handler 和正常的集成测试回执；不要用下一窗合并或 #214 倒填。

## 追加校准：重要修订

均直接对相邻原版，而不是据作者的 [EVIDENCE](EVIDENCE.md)确认。此处只签所述局部证据，无日报终核或 Books 签名。

| 原榜项 | 结果与界限 |
| --- | --- |
| #997 [World Models v2](https://arxiv.org/html/2305.10626v2) → [v3](https://arxiv.org/html/2305.10626v3) | **同意重要修订。** v2 A.7 是 Broader Impact，v3 A.7 新增 150 个计划任务的人判可完成性，3 人各 50 个，GPT-J base/微调 24.0%/62.4% 为作者公布值，不是运行器回执、同题重复标注或一致率。v3 A.8/Table 9 新增 SuperGLUE 切片，BoolQ 45.20→66.00，AX-b 57.50→54.00；不能从部分任务外推通用能力不退。 |
| #1025 [MQuAKE v1](https://arxiv.org/html/2305.14795v1) → [v2](https://arxiv.org/html/2305.14795v2) | **同意重要修订。** v1 已有 temporal 单实例、Table 5 批量仅 MQuAKE-cf；v2 Table 5 加 temporal 批量 1/100/500/1868。GPT-J MEND 多跳实例准确度 38.2→4.6，MeLLo 85.9→30.7，都是同一 v2 表内各方法由 1→1868 的变化，不跨 v1/v2 人口等同比。冻结参数保外置编辑不免批量退化，也不提供耗时或线上正确性。 |
| #951 [mmC4 v2](https://arxiv.org/html/2304.06939v2) → [v3](https://arxiv.org/html/2304.06939v3) | **同意这项隐私/分发增量排除。** §3.1.1–3.1.2 同有替代检测和 912 样本、23 可能含脸、6 可能可辨，核心版收窄的过滤策略同；§4 的隐私/图文匹配阈值 trade-off 并非第一次披露。抽样风险仍成立，不是零残余辨识；这里不概括整篇所有可能变化。 |
| #1014 [PEQA v1 §4/Table 8](https://arxiv.org/html/2305.14152v1) → [v2 §4.2/Table 5](https://arxiv.org/html/2305.14152v2) | **改判：组粒度对照不是新增。** v1 Table 8 已明确是 multi-scale/grouping，列完全相同（channel-wise、g256、g128、g64），v2 Table 5 调了 7B/13B 展示先后，两表按型号匹配数值不变。7B W3 6.19→5.89、13B W4 g128/g64 同为 5.16 均是旧证据；两个 caption 都有 increases 与表值、正文方向相悖。可另定点审 v2 Table 7 新的 LLaMA2 评估人口；本回执没有核定该人口为报告拟采用的新证据。 |
| #1092 [Fine-Grained RLHF v1](https://arxiv.org/html/2306.01693v1) → [v2](https://arxiv.org/html/2306.01693v2) | **同意人评增量。** v2 §4.4 增 overall generation 对 Preference RLHF 胜/平/负 30.5/45.0/24.5；两版 Table 2 信息完整度 19.5/71.0/9.5 不变，不是同一指标前后修数。不能从总体主观偏好唯一归因为分段奖励，也不证明通用任务效果。 |
| #1302 [PaRO v1](https://arxiv.org/html/2310.06003v1) → [v2](https://arxiv.org/html/2310.06003v2) | **同意重要修订，保留文字与算术冲突。** v1 §4.2 两 DGX 100 GB 为 459/309 ms；v2 §4.4 十六 DGX 1 GB 的 Ring/H-Ring/HO-Ring 为 288/183/162 ms。按数值 HO-Ring 相比 Ring 降 43.75%，36.5% 是 H-Ring 相比 Ring，HO 相比 H 约 11.48%。§4.1 从 adapters 支持 SHARP 到 adapters 无 SHARP；支持不是运行时启用。Fig 6 是吞吐和显存分项，不等同于 collective microbenchmark；v2 的 7B IIG 与 MiCS 相近，65B 部分 OOM，不能横比另一个 workload。 |
| #1384 [ControlLLM v1](https://arxiv.org/pdf/2310.17796v1) → [v2](https://arxiv.org/pdf/2310.17796v2) | **确认表格差额，改判 §4.2 不是新增评价边界。** 两版 §4.2 的 PDF 正文都明确把工具及参数均正确、工具自身做不到目标的情况排除；v2 是行文变更，不是新增排除规则。Table 5 的 Adaptive All 0.94→0.93，Beam CR/HR 1.00/0.00→0.99/0.01，Beam All 仍为 0.88；Table 3 的 Mix All 也是 0.93，但 v2 §4.3.2 段落仍沿用 0.94。实质为修数与表文冲突，原因未见披露。只采良性工具计划评价，不当作实际效果、执行安全或授权保证。 |

## 追加校准：第二批 New

按上述同期完整原榜重新读 #26/#383/#500/#589/#676 的原榜题摘，核确版实证要点；通过的是准入与限定命题，不签全部实验或 Books。

| 榜位 | 独立结论 |
| --- | --- |
| #26 [PRCA v1](https://arxiv.org/html/2310.18347v1) | **准入。** 在 retriever 和可只由 API 调用的 generator 不更新时，通过下游答复训练独立的上下文适配器；不是再训练 generator 或把原模型权重擦写。§4 与 Table 3 比带/不带 PRCA 的 75 个配置，作者统计 71 改善，不是全部；将额外重写、奖励训练与调用算入全栈成本。 |
| #383 [Pushdown Layers v1](https://arxiv.org/html/2310.19089v1) | **准入。** §3 的附件决策与词预测同向推进；当前读位置所见栈状态把递归深度作用于 key 分数，非将历史压到一条可回读摘要，也非硬删除历史。Table 1 深度外推 40.6→68.3 是限定语法任务，不能证明长文或精确递归；silver parse 的准备与状态误差另算。 |
| #500 [Skywork v1](https://arxiv.org/html/2310.19341v1) | **准入技术报告，不重记制品。** [作者时间线](https://github.com/SkyworkAI/Skywork#news-and-updates)明确分 10-30 Base/Math 与量化制品、SkyPile，10-31 技术报告。§5.1 Table 7 的短继续训练片段显示 CEVAL 28.3→50.8 同时英文/中文 web loss 1.86→2.09、2.08→2.21，不是整个 130B CPT 等预算或只有一个变量的比较。 |
| #589 [RdSca v1](https://arxiv.org/html/2310.19572v1) | **准入。** §3–4 同用示范重放与约束可见性，非一般双向注意力；Table 2 的 LLaMA-65B 64.96 vs 去 SOS 32.20 证明在所测设置上该分支影响很大，不由重放本身解释全部增益。不能推出同构 decoder 通用有效、相同线上成本或先验因果已识别。 |
| #676 [What'sUp v1](https://arxiv.org/html/2310.19785v1) | **准入。** 固定对象对比变关系，按样本准确率、配对、成组分开，Table 2 上相关域监督不必改善配对基准本身（What'sUp 31.0→26.7）。具名仓 [10-23 初提交](https://github.com/amitakamath/whatsup_vlms/tree/f5c4d5caa52d)重查只含 README，指向将来发布代码/数据，未见早公开正文、结果或同核心制品，不能据创建日排除 10-31 v1。 |

#24 ChainPoll：独立查原站旧 URL 目前转入 Splunk 营销页，exact CDX 200 空；已独立读榜单和 v1 的 RealHall/两类判别/T1，但**未独立证实** 10-25 同核心正文或首次公开史，保留作者线索而不代签排除。恢复条件是 10-25 的有效存档/原厂正文及与 v1 定点差异。#439 LitCab、#455 M4LE、#649 Prefix theory 的榜位与题摘已复核；同名 ICLR 线索未能独立钉首次可见日期。不绕访问挑战，保持日期未决，不能凭匿名稿标题或后续出版稿前移。

## 追加校准：PEQA 与 WikiChat 确版增量

仅对以下两项的相邻原版正文和表格签局部回执；不签整日报、Books 或跨渠道的最早公开。

| 原榜项 | 确版差额与口径 |
| --- | --- |
| #1014 [PEQA v1 §4.3/Table 6、§4.4/Table 8](https://arxiv.org/html/2305.14152v1) → [v2 §4.3/Table 7](https://arxiv.org/html/2305.14152v2) | **同意用新增的 LLaMA 2 评估作为重要修订。** v1 已有初代 LLaMA 7B/13B 的 5-shot MMLU 和 `g64` 粒度（即 v2 Table 5 的旧对照），均不可当增量。v2 Table 7 新增 LLaMA 2 7B/13B/70B 的 5-shot MMLU；同表 full precision / 4-bit RTN / 4-bit PEQA 均值依次为 45.9/43.2/48.1、55.7/53.2/55.3、69.1/67.0/67.5。相对 RTN +4.9/+2.1/+0.5 个百分点，70B 尚低于全精度 1.6 个百分点。RTN 的 `g256` 是表注对 **LLaMA 2 RTN** 的设置，不把它套到 Table 5 或初代 LLaMA RTN；这是 Alpaca 调参后的质量对照，不是推理时延/内存峰值，也不证明全规模恢复。 |
| #1018 [WikiChat v1 Figure 1、§3、§5–7/Table 1–2](https://arxiv.org/html/2305.14292v1) → [v2 §4、§6–7/Table 1–2](https://arxiv.org/html/2305.14292v2) | **同意重要修订。** v1 已有七阶段 few-shot 推理、检索和逐事实核验；v1 §5–7 的实验与 Table 1 只有当时的 WikiChat、GPT-3.5 和 Atlas，没有七任务联合蒸馏的训练、7B 学生或对应结果。v2 §4/§6 以 GPT-4 教师逐阶段的指令、输入和输出，去掉 few-shot 示例，用同一 LLaMA-7B 学七项；运行期仍保留检索与核验，合并第 6–7 阶段。Table 1 `All/Factual` 是模拟对话中人工逐 claim 判断，学生 91.1%，GPT-4 WikiChat 教师 97.3%；非真实用户实验的 97.9%。Table 2 教师→学生：每条事实 7.4→2.3 秒（约 3.2 倍），每轮 26.6→7.6 秒（3.5 倍），均为平均值，不是尾延迟。教师是 Azure API，学生为单本地 A100/TGI；还改了阶段合并、推理文本和 FlashAttention，不将差额全归蒸馏，也不说压缩成单次推理或学生保证事实正确。 |

## 追加校准：DaSLaM、Harvest Video、LLMaAA、Decision Stacks

本批非作者独立重取 [10-31T04:09:02Z 的同期原榜](https://web.archive.org/web/20231031040902id_/https://arxiv.org/list/cs/new)，解压 2,600,714 B、SHA256 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`、1,394 个榜位。#18/#580/#602 为 New，题摘已读并与 v1 对齐；#1124 为 Replace，精确两版对读。均按北京时间 10-31 的事件，不用提交日或当前 DOI 更新时间界定首发。不签整日、Books 或独立发布渠道的最早时间。

| 榜位 | 独立结论与证据边界 |
| --- | --- |
| #18 [DaSLaM v1](https://arxiv.org/html/2310.18338v1#S6.T2) | **赞成 2+2+2=6，仅报告当窗 v1 论文证据。** 可训练分解器与原 solver 分责，反馈能改变前者，不主张微调 solver。Table 2 固定 LLaMA-33B solver，AQuA 的 CoT/无反馈/完整为 20.0/22.5/26.8；Table 3 的 JEE 是另一个 GPT-3.5 solver，和 GPT-4 互有胜负。训练用反馈代理，推理多次调用且无同 token/费用，不能推出更强或节费。10-22 [旧确版仓](https://github.com/LCS2-IIITD/DaSLaM/tree/90c5f84612997354de4086aa1be7a77d5b8fe7f7) 已有具名 README、代码与数据，不只是仓壳；其中 `main.pdf` 实取一页无可提取正文，README 展示 `main.png`，不当同核心论文证据。实播 [10-31T04:25:52Z 仓库](https://web.archive.org/web/20231031042552id_/https://github.com/LCS2-IIITD/DaSLaM) ，可见旧目录而未见 arXiv 链接；[当窗 README 差分](https://github.com/LCS2-IIITD/DaSLaM/compare/90c5f84612997354de4086aa1be7a77d5b8fe7f7...55b9197477cf75db7ef2dff96a0bac65a53cd908) 才增该稿链接和引用。未取到窗前可公开读取旧机制/全文的独立见证，不单计代码发布、不宣称全球首发。 |
| #580 [Harvest Video v1](https://arxiv.org/html/2310.19554v1#S4.T6) | **赞成 2+2+2=6，仅报告。** §3/§4.5 Tables 6–7：始于图像 CLIP、训练期 video patch dropping、文本掩蔽要分账。单 GPU、每 GPU batch 128 的 .7→.9 drop：训练显存 37.3→16.2 GB，后续在 MSRVTT 的 fine-tuned retrieval R@1 48.0→47.4。文本 mask 0 表示移除整个语言掩蔽模块，.15 的 44.8 对 44.2 是 VQA 另表，不当同一检索试验。§4.1 默认训练 8 A100、50k 步、一日；他稿耗时不是同配方对照，Table 3 无 WiSE-FT 的 zero-shot retrieval 失败没有数值。通用 InternVideo 项目较早不等本次 post-pretrain 机制早发；未发现带窗前时钟的同机制作者原件。 |
| #602 [LLMaAA v1](https://arxiv.org/html/2310.19596v1#S5) | **赞成 2+2+2=6，仅报告。** §3/§5.1 对未标注真实样本做选例/伪标，干净集用于重加权。100 条人标同时作教师示范与验证，不能算独立回归；伪标 500 为初始 50 加九轮各 50。Table 1 的低置信选例 F1 74.00/82.84/80.79，和同为 100 人标+500 伪标的 random 行对比最能支撑选例的差异；仅 100 人标的基线不能当等样本。Fig.4 的 CoNLL03 重权增量较弱，不把调用、训练与人工样本准备省略。[10-18 精确首提交](https://github.com/ridiculouz/LLMAAA/commit/eec59ef128fc873c2ec060d3e3751af6cad2515d.patch) 重取只新增两行仓名和定位，无方法、实验或制品，因此不否定当窗 v1。 |
| #1124 Decision Stacks [v1](https://arxiv.org/html/2306.06253v1)→[v2 App C/E](https://arxiv.org/html/2306.06253v2#A3) | **同意重要修订，不重复评分。** v1 已有状态/奖励/动作解耦和一组 POMDP 试验；v2 Table 7 增加 Hopper-medium-expert-v2 的遮挡位置敏感性。遮前两位置，DS 38.9±6.2 低于 DT 40.4±3.2；遮中两速度，DS 81.1±6.9、TT 76.7±7.9，表为 15 seeds 的标准误，差额不证显著。新增 Table 9 的 R,S,A / S,R,A 32.1±0.1 / 41.1±0.1 是另一个 halfcheetah-medium-replay-v2 工作负载，不能借 Table 7 的分母或误差定义。理论链式分解不等有限网络训练后的对称性；不授实际控制、最优因果顺序或泛化。 |

补日期：三件 New 的 DataCite 均为 `arxiv.content` / `findable`，[DaSLaM](https://api.datacite.org/dois/10.48550/arXiv.2310.18338) 04:54:49Z、[Harvest](https://api.datacite.org/dois/10.48550/arXiv.2310.19554) 05:23:52Z、[LLMaAA](https://api.datacite.org/dois/10.48550/arXiv.2310.19596) 05:24:51Z 已登记，均晚于实际榜捕获，不能当首公开精确时刻。[Decision Stacks 版本史](https://arxiv.org/abs/2306.06253v2) 明记 v2 提交为 10-29T21:48:34Z、实际当窗 Replace 由同期榜定位。若要重开三件更早的归属，只取有公众读取时钟的同核心论文/技术工件，比较所采小节和原表；不把当前 Git 历史、无回放或公开空档改写成“没有早稿”。

## 第三批独立校准：优先五项

只复核 11-01 来源窗 BJT 2023-10-31（UTC `[2023-10-30T16:00Z, 2023-10-31T16:00Z)`）。重取 [04:09:02Z 同期榜](https://web.archive.org/web/20231031040902id_/https://arxiv.org/list/cs/new)，实得 2,600,714 B、SHA-256 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`、1,394 项。#160/#565 的完整题摘在 New，#884/#1026/#1169 在 Replace，精确版本再由 arXiv 版本史核验。Git、提交、登记和抓取都不改作全球首公开秒。此处只给分批判断，不签 §6 或 Books。

| 榜位 | 非作者结论与可用证据 |
| --- | --- |
| #160 [Personalised Distillation v1](https://arxiv.org/html/2310.18628v1) | **准入 `2+2+2=6`，仅报告。** §3 用学生当前未通过的常规代码题改变教师指导与验证后保留的人口，不是增大固定答案库；文章的普通代码质量结论不外推其他训练或执行场景。T4 的 16B/HumanEval 单步、同 2.8k 样本，PERsD/InpD `pass@1` 为 37.74/36.68；16B/MBPP 的 PERsD 47.68 低于 10k 的 StanD 48.90，不能把这个非等量反侧解释为纯选例因果。6B/MBPP 的 T7 混入 InpD 后 `pass@1` 45.47→43.84，不能称数据越多越好。T5 的 GPT-3.5 相似度是重叠代理，移除近似题会换评估人口，不验证实际预训练污染。T3 只报部分数据费用；多轮训练和需要推理时可见测试的二步方案不能冒充同训练步/同 token/同全费用。 |
| #565 [VideoCrafter1 v1](https://arxiv.org/html/2310.19512v1) | **准入 `2+2+2=6`，只收当窗技术稿的版本评价差额。** T1 的 23.08→23.10 是 T2V 版本比较：Text–Video Alignment 51.29→66.76，Temporal Consistency 56.36→60.36，仍低于另法 Gen2 的 69.71；不是 I2V 消融，不能归为双路注意力或训练配置的独立收益。§3.2/Eq. 7 的同一 query 在图、文两路各自归一后相加，以及窗口约两秒指生成的时长，均不授推理费/吞吐。I2V 的同式双路和投影已有 [DynamiCrafter v1](https://arxiv.org/html/2310.12190v1)（[10-20 已登记](https://api.datacite.org/dois/10.48550/arxiv.2310.12190)），只能作旧机制背景，不当本次新增。 |
| #1026 [Text Encoders v1](https://arxiv.org/pdf/2305.14897v1)→[v2](https://arxiv.org/pdf/2305.14897v2#page=7) | **同意重要修订，不重复评分，仅报告新增同题诊断。** 原 §4.4/T4 主要比较题型和文本探针、跨模态结果；新版 §§4.4–4.5 把既训 T5 文本重建探针放到同一 ControlledImCaps 实例。CLIP ViT-L/14 任一字幕被作者人判重建错时，Image/Text Score 为零的比例为 96%/83%，两字幕均重建正确仍为 59%/47%。是条件比例，不是翻译式 exact match、理论必要条件、统计独立性或隔离了视觉侧的因果；不能将剩余样例自动视作满足完整图文配对。只支持同时保留文本可辨性与跨模态配对验收，不用 12 月出版稿补早版。 |
| #1169 [SPAE v2](https://arxiv.org/pdf/2306.17842v2)→[v3](https://arxiv.org/pdf/2306.17842v3#page=7) | **同意重要修订，不重复评分，仅收新版 §4.2/T3。** 两版本来已有词表式视觉 codec、冻结 LLM、不反传到 LLM 的训练边界及渐进生成；v2 的 T3 是重建，Real-Fast-VQA 同表是 v3 新增。inner shots 1/3/5 下 Frozen 7.8/10.1/10.5，SPAE-PaLM 14.3/15.9/15.1，后者并非随示例多而单调升。Frozen 是另一个既有系统；底座、输入表示、提示和训练条件一起变，不是同 LLM 的 codec 消融，不授通用冻结获益、同硬件费用或无损量化。 |
| #884 [DEPS v1](https://arxiv.org/pdf/2302.01560v1#page=7)→[v2](https://arxiv.org/pdf/2302.01560v2) | **排除“新增轮数消融”，不建议整条排除。** v1 T3 已有 0/1/3/5/最大及每条件 30 次；v2 T4 的 MT1 5 轮 80.23→79.8、MT5 3 轮 2.84→3.2 不能全解释为统一圆整，最大档仍有预算，只作表纠错，不能断言重跑或新归因。另有可独立采用的新反证：v2 §4.2/T3 的三个 Minecraft 环境更换了控制器/观测，机制级成绩不可横拼；v2 App. A 首增 ALFWorld 与 CLIPort 模拟对照（v1 无）。T8 的五个已见模拟任务，简单 GPT 规划与 DEP 各报 80.0% 平均，同 CLIPort 控制器，有小环境无额外收益的切片；T6 的笼统平均/他稿基线不并入。可**只以新版不同任务对重新规划的需要不一致作重要修订**，不重复评分，不授实际机器人执行、可靠自治或可复现操作。 |

#565 日期补证：[10-29 16:45:20Z 窗前作者仓实播](https://web.archive.org/web/20231029164520id_/https://github.com/AILab-CVC/VideoCrafter) 已有 10-13 权重/样例与具名 I2V 制品，但 Tech Report 仍为占位；作者的 [10-30 项目页差分](https://github.com/AILab-CVC/VideoCrafter/commit/0682769ed59eebe5b4e0d92013c59a155263d0a3.patch) 与 [10-31 04:29:46Z 报告 ID 差分](https://github.com/AILab-CVC/VideoCrafter/commit/f522e7f6beea6faad3af72043e55506b4d98bc55.patch) 已独立复取。[04:33:53Z 的实际差分](https://github.com/AILab-CVC/VideoCrafter/commit/33f113bf856dfba629bb3398f054a68e808a5388.patch)才写回顾式「10-30」公告；同期 [04:31:54Z 项目页实播](https://web.archive.org/web/20231031043154id_/https://ailab-cvc.github.io/videocrafter/) 的 Tech Report 仅指向 cs.CV recent，未见 T1 的版本比较。故依同期 New 计 10-31 北京时间的具名技术稿，不重计权重/样例发布；若发现窗前同正文或含同版 T1 的作者原件，仅定点重开这项，不以 Git 时间单独证明外部可读性。

## 第三批独立校准：ICAT、LLMSTEP、CoEval、Complexity Matters

沿用本窗两份榜的日期边界；本次重取原榜的 #47/#82/#662 是 New，#1201 是 Replace，完整 New 题摘已重读。下列判断分别对应拟入选与待保留项，不扩全文全版本。

| 榜位 | 独立判断与限定 |
| --- | --- |
| #47 [ICAT v1 §3、§4.1、§5/T2](https://arxiv.org/html/2310.18371v1#S5.T2) | **同意 `2+2+2=6`，仅报告经验比较。** 选例轴是在其他任务的既有人标分解/理由池中复用示例，不是目标域无人标或通用距离定理。GPT-3.5-turbo、同为自动选择 `k=6`，WQA cover-EM 的 random/kNN/FTD 29.41/30.69/36.00；SvAmp exact match 的 kNN/MMR/FTD 都为 80.70。T2 的显著性标记对 Few-shot-CoT，不为 random→FTD 或 kNN→FTD 直接代签；这两组只保对应人口的点估计。Eq. 3 中跨编码器的 Gaussian/距离排序主张不采；共同数量不保证同 token/计算费，估计协方差和示例准备仍计。原榜支持当窗 v1，未看到可定日的同核心早稿。 |
| #82 [LLMSTEP v1 §4/T1–2](https://arxiv.org/html/2310.18457v1#S4) | **同意 `2+2+2=6`，只收当窗论文本身的定量评估。** [作者 08-18 开帖](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/llmstep.html)已有可用 Lean widget/server，讨论搜索预算但未给同条件的 T1–2；作者[后来具名回帖](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/llmstep.html#399813732)明确列 runtime 与 proof benchmark 为 v1.0.0 增量。该回帖在源窗之后，只用来校验差额，不替代 New 的日期。T1 无检索 ReProver 对照，`mathlib4-test`、10 分钟 timeout 下 Pythia 2.8B 的 `1×32`/`2×32` 为 47.6%/50.1%，ReProver `1×64` 为 48.6%：两个尝试不是一个宽度 64 的同搜索。T2 为 17 例服务返回建议的平均时长，换运行端会换模型/后端，不拼端到端加速；建议生成不授证明成立，仍由 Lean 核验。若后来找到窗前同表原件，仅重开这项定量差额，不计八月工具首发。 |
| #662 [CoEval v1 §5/T5](https://arxiv.org/html/2310.19740v1#S5.T5) | **暂不纳入，当窗新评价是否独立于旧制品仍保留。** T5 的 ELI5 准则接受/删除是普通评审 61.76%/26.47%，NLP 研究者 34.78%/43.48%；这是 RUBRIC 审阅，不是逐例评分表现或锚定因果。仓内[确切 07-10 树](https://api.github.com/repos/qtli/CoEval/git/trees/0409d0e15e50c953d37ac6b3fb18c5e5f19c8414?recursive=1) 不只 README，还含 ELI5 `criteria_to_action`、逐评审 JSON、打分动作和其他任务统计，README 回顾 06-30 开放；[窗内实播](https://web.archive.org/web/20231031050240id_/https://github.com/qtli/CoEval)证该旧机制和数据可见，[本窗补丁](https://github.com/qtli/CoEval/commit/8b98295ac135c2a0a9367ff1e32be28670223078.patch)仅改引用。实取的 [ELI5 聚合文件](https://raw.githubusercontent.com/qtli/CoEval/0409d0e15e50c953d37ac6b3fb18c5e5f19c8414/webapp/evaluation_data/ELI5/eli5_criteria_to_action.json) 是逐准则四种动作，未分专家/普通人；不足以说早已发 T5，也不足以说 T5 用的是独立新人口，不能用 07-10 Git 时钟代外部公开。只在得到早期公开评审组映射/同期技术稿、或作者说明 T5 新增评审批次及统计差额后重开；不需要重读其余源数据或追个人身份。 |
| #1201 [Complexity Matters v1](https://arxiv.org/pdf/2307.08283v1#page=15)→[v2 App. A.3](https://arxiv.org/pdf/2307.08283v2#page=17) | **建议以理论许可收窄作为重要修订，不重复评分。** v1 §3.1 已用固定生成器类的诱导距离描述理想潜变量，并把它解释为较低生成器容量目标，但其 A.3 不是这一关系的容量证明；v2 专设 A.3、Assumption A.2，把论证限在嵌套复杂度子类 `G_c` 的最优距离随 `c` 连续、单调下降的情形。嵌套直接给不增，但一般连续性不能从定义推出，作者也明示不对任意距离或复杂度一般成立；论证还依赖目标 `epsilon` 有可达到的交点、在参考预算下有严格距离改善，不保证固定潜变量对任意阈值都有全局最优或可训练性。旧聚类命题移到 A.4、编号变，不是删除。35 个表行同，Remark 3.2 的 toy scaling/迭代生成联想不是新扩散 sampler 证明、DiT 结果或 FLOPs 实测。只用条件校正，不采通用复杂度下降。 |

## 系统侧独立校准：SiDA

独立复查 [10-31 BJT 的 04:09:02Z 原榜](https://web.archive.org/web/20231031040902id_/https://arxiv.org/list/cs/new)，#272、#96、#563 都是 New，完整题摘与各自 v1 对齐。此处校准机制与可用证据；对早期制品是否已经发表同一实质结果，仅保留具体线索，不代作者签首发去重或整日报。

- **#272 [SiDA v1 §§3–4](https://arxiv.org/pdf/2310.18859v1)：机制和证据通过准入校准，`2+2+3=7`，深入。** §3.1/Fig. 5 的离线训练预测器在独立线程对每批生成逐 token、逐层的专家和混合权重，既用于搬运/逐出，也由前向直接使用；原 router 在主存且不参与前向。因此这是用近似路由换可提前调度，不是原 router 决策仍生效的无损预取。预测表未就绪时推理线程可等；真实路由负载、预测器的训练与服务成本、主存/搬运和排队仍要计。
- §4.4/Table 3 按原行：Switch-base-128 的 SST2 是准确率 93.57→87.04（少 6.53 个百分点），MultiRC 是 F1 59.95→55.49（少 4.46 点）。三个字段中保真比为 92.56%–93.02%，与图注明示「over 95%」及正文「up to 96%」冲突，不能报告普遍不到 1%。Base-8 的最佳 MultiRC 保真比 98.95% 也不同于绝对少 0.59 个点。Table 4 的 top-3 命中（例如 128 专家 SST2 98.78% 对 MultiRC 90.49%）不是最终任务分、Switch 原 top-1 的一致率或线上实际激活 k；不能当 logits 等价。Fig. 9 的短、长任务及专家数用不同切片；显存/时延的 batch=1 不能套在吞吐。大多数测量为单 A100 80 GB + Xeon 的 Switch 条件，不推广为 decoder-only、多节点、任意队列或内存配置的结果。
- 日期：v1 提交为 10-29 01:08:55Z，[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2310.18859) `arxiv.content` / `findable`，登记 10-31 05:07:22Z，晚于实际榜捕获。2024-05-17 v2/正式稿、当前代码不倒填 v1；若作者取得更早公开稿只比较是否已有路由替换及 T3/4 等同证据。Books 写前只作判断：Ch21 持有 router 权限，Ch56 的保持原 top-k 的部署调度是反侧；不写书，不能把这次近似执行算作已有同一函数或新的 Serving 保证。

## 系统侧独立校准：MOSEL、SparseByteNN 与日期补证

- **#96 [MOSEL v1 §§4–7](https://arxiv.org/pdf/2310.18481v1)：机制和证据通过准入校准，`2+2+3=7`，深入。** v1 不只是给已有模态资源分级：先按模型/模态组合/批大小 profile 验证集准确率、耗时，形成可用策略；在线按期限排列 job，队列紧张时替换前序 job 的模态组合，换成更快且估计仍过该 job 准确率下限的策略，空闲时也可恢复质量。改变的是模型实际可读的输入，所优化的是群组/验证人口估计，不是每个请求的正确或真实线上硬 SLO。
- **低资源与反侧。** §7.1/Figs. 5–6 用一张 A100 80 GB、五个已微调模型各自测前预载，不是五模型同时驻留、冷启动或租户争用证据。只重放 Twitter 到达时刻的形状，QPS 按模型重标（MMSA 上限 100，TVLT 60），job 的准确率目标按其模式范围随机分配；不是生产预测请求或质量目标的原始 trace。低负载吞吐接近，快模型 MMSA 的收益小；optimized 相比 aggressive/random 通常违约较多，换到更高平均准确率，平均也不能代尾部或单 job。§7.3 的在线优化 12–80 ms 能被有积压的 worker 重叠，不等零费用；§7.4/ Fig. 8 中高估时会提前丢弃 job，不以已完成集合的准确率换掉遗漏分母。不外推硬件不足、缺模态、数据分布漂移或严格期限；不把倍率从给定基线移植。Ch56 读前判断：已有模态资源分类是在不同输入代价下排请求，本文窄差是**允许变更输入本身**，需独立保留任务质量契约；不写 Books。
- **#563 [SparseByteNN v1 §§3–4](https://arxiv.org/pdf/2310.19509v1#page=8)：机制和证据通过准入校准，`2+2+2=6`，仅报告。** §§3.2–3.4 将 `1×1` 通道连接稀疏的成块选择、`3×3` depthwise 的组内模式、重排和 ARM NEON kernel 配套，不是将任意非零项交给通用乘法器。T3 的 MobileNet-v1 权重剪枝反侧：568→339 MFLOPs 而时延仍 32.22 ms；FKGP 另行结合精度评估，不将计算计数直接换算时延，或将 T3 所有行拼成 T4 处理一致的质量/时间配对。
- **低资源与反侧。** Qualcomm 855 的 MobileNet-v1 T4 为同平台框架比较，因 MNN 只支持稀疏 `1×1`，关闭 SparseByteNN 的稀疏 depthwise 加速；dense MNN/SparseByteNN 已是 33.29/32.22 ms（时延少 3.21%）。30% 稀疏，两者是 32.55/25.29 ms（少 22.30%）；50% 则 20.23/19.68 ms（只少 2.71%），不是稀疏率越高跨框架优势越大。§4.2 另报该 30% 对照下的精度少 0.224 个百分点，不推广到所有稀疏形状、模式或框架。Fig. 8 的 625/855 只是 ResNet20/CIFAR-10 单独对照，不把该结论拼入 MobileNet/ImageNet。重训、索引和布局转换、访存复用与设备支持都计费；不推出其它手机、GPU Tensor Core、WebAssembly 或 LLM 的效果。Ch49 已讲低位/稀疏格式与消费算术绑定，此点是普通移动 CNN 的局部反证，不写书。
- **#272 显存限制补核。** v1 §4.3/Fig. 11 是同一 A100 环境内改变可用显存预算，看 Switch-base-128/256 的吞吐；预测专家搬运和 FIFO 淘汰与 Standard 分层调度不是等路由、等质量对照，不当小显卡实测、最低可部署显存、队列无等待或可线性换算的 GPU 小时保证。
- **日期补证与后续。** 三份 DataCite 原 JSON 独立复算 `created`（UTC 10-31）是 [SiDA](https://api.datacite.org/dois/10.48550/arxiv.2310.18859) 05:07:21Z、[MOSEL](https://api.datacite.org/dois/10.48550/arxiv.2310.18481) 04:58:14Z、[SparseByteNN](https://api.datacite.org/dois/10.48550/arxiv.2310.19509) 05:22:49Z；均晚于实际 04:09:02Z 榜捕获，须与登记字段和前者区分，不作首发时间。独立核 [SiDA 现作者仓](https://api.github.com/repos/timlee0212/SiDA-MoE) `created_at=2024-04-13T14:40:03Z`，九月至窗尾的默认支列表为空；[SparseByteNN 的唯一旧提交 e700d2c](https://api.github.com/repos/lswzjuer/SparseByteNN/commits/e700d2c)仅两行题名 README，无实现、方法或对照，不是同核心稿。MOSEL 的 2024 归档也不代 v1。三篇已确认当窗原榜事件、机制增量和相应资源边界；如作者再发现明确的早稿/制品可见性，只对读受影响的同机制和同证据，不声称已查尽首发渠道。独立回执不签整日报。

## #96 MOSEL：Ch56 写前校验

**PRE 通过，限 `INFER-SCHEDULING` 一段。** 建议只在 [Ch56 RPS-Serve 段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1330)之后、现有「MoE 进一步让 stage 内的权重也具有稀疏生命周期」之前加入对照；保留 RPS-Serve 原三段。Ch56 1328 明写资源类只是 scheduling hint，不改变 modality pipeline 或 request correctness。1337–1339 虽已讲固定 DAG 的 variant、端到端质量估计和实测复核，但没有「应用先声明可省模态，调度才可在 deadline 压力下改选前序 job 的已验证输入计划」这一授权与队列耦合，不重复通用质量估值。Ch56 仍持有准入、队列与计划选择，不拥有应用的输入语义。

- [Ch23 1509–1515](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1515) 已覆盖依 query 提出/补读模态和证据是否充分，并明确同平均准确率不保每题。它不是基于队列期限的授权降级；Ch23 不修改，不在 Ch56 重讲 query planner、选择器训练或感知语义。
- [MOSEL exact v1 §§4.2–4.3/5.1–5.2](https://arxiv.org/html/2310.18481v1#S4) 实有按模型、模态组合和批大小 profile 验证集准确率与耗时，离线生成每个 job 的候选，在线在下一个 job 有超时风险时改选它前面**尚待执行**的 job 的策略；不是中途从在途推理抽掉输入。写作时把两件事分开：**应用明确给出可省模态和最低任务质量要求；系统只提交有该任务验证数据支持的候选组合**。这是本章的安全执行合同，不宣称论文实现了生产授权系统或逐请求质量担保。deadline、拥塞、预测或验收分都不能自行授权删输入。
- v1 Figs. 5–6 的解法有质量/违约率反侧，§7.3 只有足够积压才能将优化与 worker 的执行重叠，§7.4 有时延高估下提前丢弃 job。段内保留：验证集的总体估计不证明每条请求质量；按全部到达请求记及时完成、拒绝或丢弃，不只在完成集报均值，已完成的准确率单列分母，不擅把无输出当成某种预测结果；任务、模型/模态或负载档变化时重做相应质量/耗时 profile 并量真实结果，低并发不能假设优化免费。有任一缺失、估计失配或没有授权时保留完整模态，使用显式 admission、保守队列或隔离，不静默降级。只引用 v1 作受限例，不带倍率、通用净收益或生产 deadline 保证。

本次只记录写前判断；Ch56/Ch23 的既有 staged/unstaged 内容均未动。实际落盘后仍须核新增段、直接前后文与 §3/4 对应处置，本回执不预签 POST 或日报。

## #96 MOSEL：Ch56 写后独立复核

**POST 通过，只签 `INFER-SCHEDULING` 本段，不签整日报。** 独立实读 [Ch56 实际新增](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1332) 及相邻变更的工作树差分。`SF-2023-ARXIV-2310-18481` 仅出现一次：在原 RPS-Serve 资源分级三段后、原 MoE 实例生命周期段前只新增一段及空行，直接前后段原文均保留。应用决定可省模态与最低任务质量；调度只在已验证候选内为尚未执行的前序 job 选计划，不授权从在途请求静默删输入。全到达人口统计准时完成、拒绝与丢弃，质量另报有输出人口；保留复测、低并发下不假定优化耗时被隐藏、无授权或失配时完整模态并显式准入/排队/隔离。无外推倍率或硬 SLO。[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1515) 仍拥有 query-driven 的证据读取判断；本段的章链接有效，不重复或改动该章。

对照 [11-01 正文 §3](../../01/README.md#3-候选与判断)、[§4](../../01/README.md#4-证据与知识整合) 与 [§5](../../01/README.md#5-缺口与下一步)：§3 仍用稳定 owner `INFER-SCHEDULING`，链接实际解析到 Ch56 标题「迭代生成与流式会话需要显式 Progress State」，新增段确在该标题之下；§5 PRE 链接实际解析到本文件「#96 MOSEL：Ch56 写前校验」。§4 单 A100、各模型预载、合成质量下限、优化开销与超时丢弃边界与 [MOSEL exact v1 §§4–7](https://arxiv.org/html/2310.18481v1#S4) 及书段无冲突。Ch56 工作树 `git diff --check` 无空白问题。

**报告衔接仍留作者：** 实跑 V3，唯一报告错误是 §3「已写、待写后复核」不是合同列举的 Books 决定。作者据本回执改为 `整合：INFER-SCHEDULING` 并保留现有章节链接、§5 将 MOSEL 写后从待办改为已核并链接本节（`#96-moselch56-写后独立复核`），再跑 V3；§5 的其他待办和 §6 不替关。本复核只写本 CALIBRATION，不改正文、任何 Books 或现有工作树/暂存内容。

## Replace 独立续核：工具、训练与评价

非作者回执，只覆盖下表。重放同期 cs 原榜（1394 个榜位，SHA256 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`）逐项对齐 Replace 榜位；按北京 10-31 窗与精确相邻版复核，不用提交时钟、会议日期或新版材料倒填。本节不替作者改表，不签 §6。

| 榜位、相邻确版 | 非作者判断、可发表边界 |
| --- | --- |
| #1073 SheetCopilot [v1 PDF App D.2/Table L](https://arxiv.org/pdf/2305.19308v1#page=29) → [v2 PDF §5.6/Table 4](https://arxiv.org/pdf/2305.19308v2#page=10) | **原拟新增不成立，暂不准入。** 两版均是 GPT-3.5-Turbo、43/221 图表题和 41/221 格式题，且已有完全对应的工具合并与拆分比较。图表题 v1 默认/合并的 Pass@1 是 62.8/51.2，v2 为 43.3/37.2；格式题 v1 默认/拆分 17.1/22.0，v2 为 9.8/12.2。表移入正文、数字下降，但两方向原已可见，精确版同一必要属性核验和动作比定义不足以解释两版为何更新数字。作者若能从确版定位核验器、样本或测法的实质改动，再按修订纠错重评；不能称首个粒度消融、将跨版差值归因粒度，或把动作计数当墙钟。 |
| #1192 InstructMining [v1 Table 4](https://arxiv.org/html/2307.06290v1#S4.T4) → [v2 §§2.3、4.2 Fig.2/Table 3](https://arxiv.org/html/2307.06290v2#S4.T3) | **支持窄差额，仅报告。** v1 已有预测数据质量、同区间抽样再训练；v2 新增样本规模搜索与相同 LLaMA-2-7B 下的损失/成本对照。OpenOrca 2,532/1,000/20,000 条的 MT-Bench loss 是 .699/.711/.730；同表 Self-Instruct loss 为 .973/.958/.991，前两者反序。Fig.2 搜索本身用 MT-Bench loss，不能把同切片当独立留出；搜索范围 512–10,000，20,000 是固定对照不是该搜索候选。表 3 记录特征/规则和终训时间，不视为全搜索计费或等 token/等墙钟；不泛化到双下降、多类任务或通用最佳条数。 |
| #834 SimSCOOD [v1 §4](https://arxiv.org/html/2210.04802v1#S4) → [v2 §4/Tables 1–3](https://arxiv.org/html/2210.04802v2#S4) | **支持窄差额，仅报告。** 旧版已有长度/语法/语义 OOD 及相关数据可见性实验，不能称新版才有少量数据对照。新的是对当前底座和微调方式并置；Table 3 CodeT5 text-to-code 全数据 FT/LoRA token-level exact match 22.15/21.65；Table 1 同列长度外推 OOD 0.00%/24.99% 是相对各自基线而非绝对正确率，Code Llama 仅有 LoRA。允许说特定切片保留比例不同；不能称语义等价、可执行正确、全场景 LoRA 更好或等训练成本。只核正常代码度量。 |
| #1063 KARD [v1](https://arxiv.org/html/2305.18395v1) → [v2 §6.1/Table 7](https://arxiv.org/html/2305.18395v2#S6.T7) | **支持新增对照，仅报告。** v1 有检索/理由蒸馏，且旧 Table 7 是参数分析，不是 RAG 对照。v2 在 StrategyQA、T5 Base 的 KA Fine-tuning、RAG+RD、KARD (Reranker) 是 52.11/54.24/56.57；§6.1 的 RAG 用问题作检索 query 及联合训练的 DPR/生成器，不是只切换 reranker 的单因素实证。保留检索/训练资源与错误传播，不延伸至医学证据、一般 RAG 胜负或任何领域操作。 |
| #1068 Nested Diffusion [v2](https://arxiv.org/pdf/2305.19066v2) → [v3 PDF App B、Fig.11](https://arxiv.org/pdf/2305.19066v3#page=13) | **确认真新增，可按受限证据纳入。** v2/v3 Table 1 的 200 NFE ImageNet 各组 FID-NFE AUC/Final FID 相同（如 vanilla 803.33/2.2060、5 外步 346.15/2.3534）；不复计为新实证。v3 App B 专节与 Fig.11 四个面板来自 §4.2 文生图，按 NFE 测中间预测对相应最终输出的平均距离/相似度，含 LPIPS、image-to-image CLIP、MSE、DreamSim，并列 vanilla/不同外步；v2 没有该节、这四个配对度量。自终态接近度不是恰当、好看或与提示一致；不声称延迟、任意断点可无损中断恢复或用户实验。 |
| #1090 Flip-Flop [v1 App B Figs.12/15](https://arxiv.org/html/2306.00946v1#A2.F12) → [v2 App B Figs.14/17](https://arxiv.org/html/2306.00946v2#A2.F14) | **原拟正例排除：两条都是旧证据。** 训练长度 500 的长度外推漂移为旧 Fig.12 → 新 Fig.14，设定及图注实质一致；正确读出但最大注意权重指向非目标写入为旧 Fig.15 → 新 Fig.17，图注及配图语义一致。v2 另有 Fig.12 和 Fig.13 增量（温度/较大词表、以及按干预类别的联合搜索图），可以另按相同测试分母、数值/合适的对照和全部搜索成本定点重开，不用“有新图”替代这些证据，不拿 toy 结果外推真实上下文。 |
| #1140 Block-State Transformer [v3](https://arxiv.org/html/2306.09539v3) → [v4](https://arxiv.org/html/2306.09539v4) | **代表排除通过。** 自行归一化精确 HTML 的正文段、标题、表行和图注得到 155 对 155 条，无差异；未检出改变状态交接、PG19 或同训练预算判断的实质差额。两份 PDF 哈希不同，本结论只覆盖所核语义，非文件相同。 |
| #1144 Adaptive Testing [v1 §4](https://arxiv.org/html/2306.10512v1#S4) → [v2 §4](https://arxiv.org/html/2306.10512v2#S4) | **代表排除通过；更正作者差额描述。** 两版已都有“2023-05-05 至 05-20”的评测日期和数据链接；122 个同口径提取条目唯一变化在实验导语，代码仓 `CAT` 改为 `EduCAT`，数据链接 `EduData` 未变。不是新增评测日期、独立新数据或新排名，不重计。 |
| #1356 Federated LLM [v1](https://arxiv.org/html/2310.15080v1) → [v2](https://arxiv.org/html/2310.15080v2) | **代表排除通过。** 同口径归一化得到 239→241 个条目，只增 EMNLP 2023 待刊文字（HTML 两处复现）；未发现改变模型、目标、训练/通讯测量的定点增量。接受不作为新技术内容。 |

## New/Cross 独立续核：状态观测、有限搜索和评价

同一同期原榜重放核 #11、#356、#485、#671 为 New、#732、#697、#749 为 Cross；仅针对下列作者命题，不签全日 §6，不写 Books。报告若采用，只使用本窗首次可举证的具体证据，不把仓库创建、提交历史或搜索索引日期替作首公开。

| 榜位、原件 | 非作者准入、限定与恢复条件 |
| --- | --- |
| #11 AllTogether [v1 §§4、5.2–5.3/Tables 2–3](https://arxiv.org/html/2310.18331v1#S5.SS2) | **同意 2+2+2，仅报告离线观测评价。** 固定 GPT-4，同一筛过的 Mind2Web 样本构造，7/3/0 段历史总体 64.73/39.46/40.42，故非严格单调；7 段 64.73 总体下的正样本召回只有 33.33（未匹配召回 76.96）。四个 HTML window 档 3/10/25/40 的总体 73.90/66.92/54.80/42.34；另列 max-length 64.73，不混同连续档位。正/非匹配约 30%/70%，目标是否出现在筛选上下文决定样本类型；不等于真实执行成功率、实时成本或可移植阈值。题名与作者定点未找到更早同一对照；此处不提供实际站点操作或攻击工作流。 |
| #356 LMEA [v1 §§III–IV/Tables I–II](https://arxiv.org/html/2310.19046v1#S4) | **同意 2+2+2，仅报告有确定评价器的有限搜索。** 约束和目标仍由经典 TSP 检查；LMEA/OPRO 同为群体 16、代数上限 250，每切片只有 5 个实例。Table I rue-15 最优差 (%) 为 0.06±0.06 对 OPRO 5.23±2.01；rue-25 它变成 18.72±3.31，nearest insertion 只 1.41±0.72。Table II rue-20 自适应与固定为 3.94±1.54/11.82±2.21，不能把这些标准差当配对检验，也不能把相同代数上限当作相同有效候选、调用量、token 或墙钟。同期 v1 定点支持，非通用优化器或自治结论。 |
| #485 ROME [v1 §4、PDF Table 3](https://arxiv.org/pdf/2310.19301v1#page=7) | **同意 2+2+2，仅报告 1,563 张合成图与明确评分的当窗对照。** LLaVA 的 CI-Obj/CI-AttrRel 为 98.34/0.13，InstructBLIP 为 94.75/63.72。指标按同一图集合分别打分，不要写“两种图分母”或“从对象正确的样本计算关系率”；前者要全物体认对，后者要相关正反两问均按图像判对，不是与外部常识判断再取交集。图像由两种生成器产生，人工参与构造/筛选，不称混入真实照片；评估包含输出/解析差异，不归因单个模型组件。[10-19 的作者仓提交](https://api.github.com/repos/K-Square-00/ROME/commits/2f725753a2fbc92cfc63abd298568979103794f0)已露题名和类别/生成器，但 README 明说未来发布，未附数据、实现或该表，不能把方法线索一概称首次露出，也不据此排除 1,563/表 3。[同题 OpenReview](https://openreview.net/forum?id=N6sXsHuWDE)论坛和 API 需验证，搜索片段出现 1,263，未用来定日或混用结果；若合法恢复窗前同一对照，重核增量。不用 12 月正式稿替代。 |
| #671 MM-Vid [v1 §6.4.3/Fig.6](https://arxiv.org/html/2310.19773v1#S6.SS4.SSS3) | **仅支持 2+2+2 的人评增量，不支持“当窗首发流程”。** 5 名有正常视力的参与者用 0–10 主观量表，生成/人工音频描述的清晰准确性为 7.83±1.24/8.90±0.74，时间同步为 8.53±0.58/8.59±0.95；是不同问题、极小评审组，非等效检验、客观时间轴或实时 SLA。[10-19 05:45:15Z 的索引快照](https://github.com/multimodal-vid/multimodal-vid.github.io/blob/45df4ab9fa400dc199b8df6f1a402ac76116270b/index.html)已有 GPT-4V video-to-script、音频描述和流水线图位；[Pages 部署记录](https://api.github.com/repos/multimodal-vid/multimodal-vid.github.io/deployments/1128895629)为 10-19 05:47:39Z，[当前状态接口](https://api.github.com/repos/multimodal-vid/multimodal-vid.github.io/deployments/1128895629/statuses)只回后来的 inactive，没有可据以定首公开的成功时刻。该 HTML 未见五人评分，不用此线索抹掉论文表征；若找到窗前可公开检索的 Fig.6 同一人评或配套调查结果，再重开。 |
| #732 DAVT [v1 §4 Prop.4.2、§6.1/Fig.1、§6.2、§11.3.2](https://arxiv.org/html/2310.19384v1#S4) | **同意 2+2+2，仅报告正常回归/漂移比较。** 每次拟合可消费历史、下一批依然满足零假设下的条件平衡；证明中的非负、从 1 开始的鞅控制越过阈值概率 ≤ alpha。替代假设下最终检出需要 Prop.4.2 的学习器正增长条件，不是有限样本必检、接受原假设或任意相关流都可用。Blob 固定 batch 90，swap+projection 与 E-C2ST 表现最强，独立 X/Y 上 swap 单独较差，§11.3.2 改为观测对内相关后功效变；条件独立示例另需已知 Model-X。学习/表示评估和批次等待均有成本，非生产固定阈值或免费监控；不给攻击章节内容。 |
| #697 [arXiv v1](https://arxiv.org/abs/2310.18591) 对 [PMLR/ICML 2021 官方稿](https://proceedings.mlr.press/v139/jarrett21a.html) | **排除通过。** 同题、三位作者及核心摘要一致，arXiv 自列 2021 journal reference，前向规范/逆向描述及有界理性实例早已公开。2023 Cross 当日重发不是新证据。 |
| #749 [v1 §3.4、§4.2/Fig.4](https://arxiv.org/html/2310.19675v1#S4.SS2) | **代表排除通过。** §3.4 有手动截断和可调码率动机，但 Fig.4 的证据明确在同 CE-T 底模截去后半 latent 后分别继续微调（LDR-FT vs CE-T），只在 CIFAR-10/100 与相应视觉网络。不能把该曲线当作冻结部署模型在运行时更改 activation 宽度且满足通信/质量 SLO，未形成拟采用的通用系统证据。 |

## 41 项稿的局部写后审计与原主题续点

**实稿写后，通过本切片。** 读 `01/README.md` §3 的九行、§4 对应九段与 §5/§6。#1192/#834/#1063/#1068 只计新版的规模搜索、微调对照、StrategyQA 参照、自终态度量，不重复评分；#11/#356/#485/#671/#732 只计受限比较，分别保留离线观察、有限评估调用、同图不同打分、极小人评、原假设与备择条件。未见需要推翻前次九项回执的变化。`python3 -B scripts/validate_research.py --report papers/2023/11/01/README.md` 实过 1 份 V3，但不代语义。§5 把这五项泛指到「系统侧 New/Cross」母节，实际恢复锚点是 [状态观测、有限搜索和评价续核](EVIDENCE.md#状态观测有限搜索和评价续核)；原有广义「可继续」不是冻结候选表的依据。MOSEL 的独立 POST 复用，现书稿 Ch56 仍有对应 source-family 和应用授权/验证/入队统计边界；不重新写书。

**原 topic 有界补检。** 复用已核 SHA 的 1,394 位同期原榜，限原分类和主题：推理合批/缓存/精度/专家（speculative、decoding、KV、serving、MoE、quantization），训练约束（pretrain、adapter、fine-tuning、alignment、parallel），多模态/World Model，RAG/评价/规划。对照报告、DISCOVERY/EVIDENCE/复核记录去掉已经处理的身份，对匹配且可能影响判断者读题摘或精确版定点。没有全类逐项题摘/全文；其他不相干、低信号标题不立待审队列。下表是实证可推进项，不把它们改成外部受阻，也不把它们直接计进 41。

| 榜位、材料 | 可执行缺口与边界 |
| --- | --- |
| #121 [Punica v1 §§4、5、7.1–7.3](https://arxiv.org/html/2310.18547v1#S7) | **确定漏筛，优先审。** 按 adapter 分段消费、共享单一基座，同时合批不同 adapter；§7.1 Fig.9 的全不同、batch 64 在 rank 8/16/32/64 约 72/75/89/118 μs，有权重复用组约 42–45 μs，不能写“异构免费”。§7.2/7.3 是另一层吞吐实验，需要显式保留部分基线只支持 backbone、跨 adapter 合批能力不同且未计基线换模费用、合成流量与尾部限制。[仓库](https://api.github.com/repos/punica-ai/punica) 8 月创建，确有 [10-27 的 benchmark 提交](https://github.com/punica-ai/punica/commit/8d9927f83dac3c5fecf42a1ebbed001e75b8575b)，提交历史不证窗前已公开同一集群证据；按仓档/可定日作者发布做定点区分，不能用旧代码取消当窗技术稿，也不能以榜日为实现首发。Ch56 已写 adapter 驻留与冷路径，须再核 Ch56/Ch49 的实际异构合批/执行界线再决定 Books，不预支写入。 |
| #927 [Quantization Model of Neural Scaling v1](https://arxiv.org/html/2303.13506v1) → [v2 App D/Fig.14、App G](https://arxiv.org/html/2303.13506v2#A4) | **真实 Replace 漏核。** 这里的 quantization 是关于能力聚类的假设，不是位宽；旧稿已有 Pythia 梯度聚类与玩具 scaling。v2 新增 TinyStories-33M，筛低于 1 bit 损失，只聚类 10,000 个样本，图挑 400 簇中四个展示；App G 新增计算估计与缺项。对读 App E 的偏差/不确定性，决定「第二个模型的描述性切片」是否足够，不证真实离散技能、统一 scaling 因果或模型压缩。 |
| #1365 [MindLLM v1](https://arxiv.org/html/2310.15777v1#S4.T3) → [v2 Table 3](https://arxiv.org/html/2310.15777v2#S4.T3) | **确版配方纠错漏核。** 同列 3B bilingual training 从 2k-step warmup / 4e-4 peak 改成 16k / 3e-4，末端 3e-5、batch size 3072、训练 500B 不动。应读训练叙述/相邻表确认是文档更正还是不同运行；未见可把新版当成受控重跑，不说明 warmup 导致分数变化，也不移植领域结果。 |
| #1090 [Flip-Flop v1](https://arxiv.org/html/2306.00946v1) → [v2 新 Fig.12–13](https://arxiv.org/html/2306.00946v2#A2.F12) | **前次两张旧图的排除仍有效；替代增量可立即定点。** 真新增的温度/词表与依赖长度分布，以及按干预类别的联合搜索图已定位；读图及其设置、最小/典型的 glitch rate 和基线采样，区分「仍非零」与「全搜最优」并计合参成本。不是外部档案缺口，不用旧 Fig.12/15 重开。 |
| #429 [FTP v1 §§3–4/Table 1](https://arxiv.org/html/2310.19182v1#S4.T1)、#453 [Tropical Adapter Pruning v1 §3/Table 1](https://arxiv.org/html/2310.19232v1#S3) | 两个训练主题的 New 待定点判断。#429 有学分层投影边界并显式比较时间/OOD 的旧投影基线，同一 DomainNet 切片至少可核单位迭代时间、完整训练及 ID/OOD 反面；作者仓 10-29 有提交，未证公开正文。#453 在相同 retained adapter 参数比例、无下游重训下比较 magnitude 对照，在小 retained 分支和更宽分支有反转；开发集选择的 Combined 不是第三个独立机制，额外离线求解及稀疏未部署要计。不可凭 PEFT/视觉分类题名直接关闭，也不能凭排行自动准入。 |
| #114 [MTS3 v1 §§3、6](https://arxiv.org/html/2310.18534v1#S6)、#344 [BARFI v1 §3、§6](https://arxiv.org/html/2310.19007v1#S6) | 两个已过完整题摘的原主题备选，不扩一般机器人或 RL。#114 快状态/慢任务隐变量及条件预测的明确机制，须看预测视距、与单时标对照/uncertainty，不写成闭环控制变强；[作者同题实现](https://github.com/ALRhub/MTS3)和报告有较早线索，需可核同结果时钟。#344 的有限时域约束/方差反例以及按主奖励约束辅助信号是可核设计判断，须核假设和模拟对照、与 Ch31/32 既有反例的实际差异，不外推 LLM 偏好对齐。 |
| #106 [Preventing Language Models From Hiding Their Reasoning v1 元数据](https://arxiv.org/abs/2310.18512v1) | 安全高信号遗漏。同期 New 是 v1；v2 在窗外提交且官方标 typo，不能用作当窗修订。仅可定点判断独立、非操作性的防御评价能否同时支持监测器有效性与任务语义保真；不审或转述规避构造、训练链、样例或可执行复现。不能分离这部分时，明确按安全边界排除，不把实验结论代可信度保证。 |

**本次可关闭的代表差额。** #1329 ReRAM [v2](https://arxiv.org/html/2310.12182v2)→[v3](https://arxiv.org/html/2310.12182v3)对照 122 个正文/标题/图表项，仅 §4 对 S&A 的拼写/展开变动，未发现量化数据或加速器结构增量；#1308 Ziya [v1](https://arxiv.org/html/2310.08166v1)→[v2](https://arxiv.org/html/2310.08166v2)同口径 166 项，统一 Ziya-VL/Ziya-Visual 名称后相同，v3 提交在窗外；#1062 Emergent Modularity [v1](https://arxiv.org/html/2305.18390v1)→[v2](https://arxiv.org/html/2305.18390v2)同口径 132 项，仅 related work 新增参考、改背景措辞，未发现专家扰动或稳定性证据差额。三处排除仅限核过的当窗差额，不等价于文件或整个版本历史逐字相同。

**外部保留与签收。** #24 ChainPoll 定点补查仍是旧作者 URL [Galileo](https://galileo.ai/blog/chainpoll)实时跳往 Splunk；搜索缓存保留 10-25 厂方摘要和 RealHall/0.781，另见 [作者演讲材料中的题页](https://21944583.fs1.hubspotusercontent-na2.net/hubfs/21944583/Webinar%20Files/LLMOps%20Micro-Summit_%20Galileo%20-%20Small%20Models%20Big%20Results_%20RAG%20Hallucination%20Detection.pdf#page=20)，封面 10-22 不证明正文当日公开。二者均不能替代可回放的早版正文去逐表排除差额，建议按 §5 隔离，定点重开只接受带可核公开日的厂方原件、实际同期存档或可追溯同版制品；不进正证据/Books，不把 CDX 空作零。OpenAI 首页 20/166、Seed 11/12 和其他已记录历史档断点保持各自边界；不把任何外档隔离代替上表本地可执行工作。**整体尚未完成；不签 §6、不改 41 项或状态。**

## 44 项稿：三项 Replace 实稿复核与 #121 日期核验

### 三项修订实稿

读日报 §3 的新增三行、§4 的实际证据段和 §5 的对应停点。同期 cs 原榜重放哈希 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`，#927/#1365/#1090 均为本窗 Replace；§3 实数 44 行，三项均标「不重复评分／仅报告」。以下仅签相应修订证据，不代全日复核。

| 榜位 | 相邻版核验及实稿结论 |
| --- | --- |
| #927 Quantization Model of Neural Scaling | **通过。** [v1 App D.1/Fig.12](https://arxiv.org/html/2303.13506v1#A4.F12) 已有已知稀疏奇偶子任务 rank-frequency 预设斜率 −1.4、QDG 所测包络约 −1.1；[v2 App E.1/Fig.15](https://arxiv.org/html/2303.13506v2#A5.F15) 是同一反例，旧稿也已有 Pythia 梯度聚类。真新增 [v2 App D/Fig.14](https://arxiv.org/html/2303.13506v2#A4.F14) 用 TinyStories-33M，取交叉熵低于 1 bit 的 10,000 个 token 预测，谱聚类数先设 400、图仅示四簇。实稿据此只说第二个模型里的描述性梯度簇，未把 400 当作估出的技能数、未把低损样本当作总体或把可描述性当可识别的因果分解；计算代价只定性，不借 App G 的其他试验计时给 TinyStories。 |
| #1365 MindLLM | **通过；更正前条回执。** [v1 Table 3](https://arxiv.org/html/2310.15777v1#S4.T3) → [v2 Table 3](https://arxiv.org/html/2310.15777v2#S4.T3) 的 MindLLM-3B/Bilingual Training 从 2k-step warmup / Max LR 4.0e-4 改为 16k / 3.0e-4；Min LR 3.0e-5、**Batch Size 3072**、Tokens 500B 不变。前条把 3072 误称长度，现纠正；实际日报写对。两版 §4.2 首策略正文都写 16,000 步 warmup、总 80,000 步、线性降至峰值 10%；新表由此与旧已存在的正文一致，原表末值实为旧峰值的 7.5%。支持配置记录纠错，不证明另跑两条轨迹、因果提升、序列长度或配方可直接照用。 |
| #1090 Flip-Flop | **通过。** [v1](https://arxiv.org/html/2306.00946v1) 已有任务、锐化实验及错误非零结论；旧 Figs.12/15 仍只对应 [v2 Figs.14/17](https://arxiv.org/html/2306.00946v2#A2.F14)。此次实稿实际采用 [v2 App B.4/R7 后的 Fig.12](https://arxiv.org/html/2306.00946v2#A2.F12)：左图另测 attention logit 温度与扩大的寄存器词表，所试设置仍有 OOD glitch；右图仅是指定基线在合并 OOD 测试集上的错误样本，依赖距离以相应读/写操作以来的 ignore 数统计，不是左图实验的同分母失效率。Fig.13 是当版正文 Fig.4 左图的扩展分类呈现，未拿它当独立新跑。实稿没有从此断言任意架构或实用长文行为，保留原来两张旧图的排除。 |

### #121 Punica：Duke 日期

[Scholars@Duke 记录 1604841](https://scholars.duke.edu/publication/1604841) 的 `Publication Date` 显示 2023-10-27；实点 `Link to item` 落到同题同作者的 [arXiv:2310.18547v1](https://arxiv.org/abs/2310.18547v1)，该 Duke 条目未提供独立正文、版本或时钟。arXiv 唯一 v1 提交为 2023-10-28 00:33:37 UTC；换算为美国西岸 10-27 17:33:37 PDT、东岸 10-27 20:33:37 EDT、北京时间 10-28 08:33:37。**10-27 与同一次提交的美国当地日期一致，不能断定 Duke 具体使用美西或其字段生成方式。** 该记录不构成窗前独立正文证据；同期榜 #121 New 仍支持 10-31 北京时间的 arXiv 公告，不移动候选日期。既有 10-27 仓内提交是独立的制品线索，不当作早发同一技术稿或集群评价的证明。本段只复核该日期疑点，不代 #121 技术准入或 Books。

只更新此回执；重新执行日稿 V3 校验通过。日报 §5 仍由作者同步已核状态；未改正文、未签全日 §6。

## #121 Punica：45 项稿实文、算子与 Books 覆盖

**主体技术通过，Fig.9 复用组数值需限定。** 已读磁盘 §3 的 #121 行、§4 Punica 段及 §5；独立对 [v1 §4/Figs.3–4](https://arxiv.org/html/2310.18547v1#S4)、[v1 PDF §7.1/Fig.9](https://arxiv.org/pdf/2310.18547v1#page=8)、[v1 PDF §7.2/Fig.11](https://arxiv.org/pdf/2310.18547v1#page=9)。同 adapter 的输入行组成连续段，段索引绑定对应的权重，公共基座仍走普通 batched GEMM；LoRA 增量为 shrink `xA` 及 expand/累加 `(xA)B` 两次 SGMV launch，不为每输入行 materialize 一份 adapter 权重。Distinct 无跨行权重复用，不能由合批可行推出异构免费。这里核论文机制，不声称该旧 CUDA 代码已复跑。

- **分开测量层级。** §7.1 Fig.9 是两次 SGMV 的 LoRA **算子**微基准，非单个 launch、单层、全模型、ITL 或 TTFT。单 A100 80 GB 的 Distinct、batch 64、rank 8/16/32/64 的约 72/75/89/118 μs 相符。对于 Uniform/Skewed/Identical，原文概述约 42–45 μs，但 PDF Fig.9 高 rank 的复用曲线高于这个范围（尤其 rank 64）；实稿「权重有重复的组多在 42–45 μs」宜改成「有权重复用的档位随 batch 增长更平缓；42–45 μs 是作者正文概述，不是全 rank 的图读范围」，或省略该绝对范围。Fig.10 才是层级时延，不混报。
- **保留服务反例。** §7.2 Fig.11 的单卡 7B/13B 两个 Identical 面板均是红色旧 vLLM backbone-only 柱高于紫色 Punica，支持实稿的方向；原文邻段的 1140/789 与图中两个模型面板的 vLLM 柱对应，不宜拆成一对 vLLM 与 Punica 数字，现稿未引用，保留。rank 16、1,000 合成请求、ShareGPT 的 prompt/response **长度分布**、随机 LoRA 权重、FCFS 与 max batch 32 是该条件，不是复放真实请求正文。FasterTransformer/vLLM 当时仅跑 backbone，基线未计换模费用；依目标 adapter 分组的旧基线不等现代混合 adapter 后端，不从这些非等计算路径拆出 LoRA 本身的端到端开销或 SLO。Fig.12 为 70B 八卡 TP，Fig.13 为 16 卡合成调度演示，均不替 Fig.11 或补质量验收。
- **已有覆盖通过，不改书。** `INFER-CONTINUOUS-BATCHING` [Ch46「只读权重也可能有合批限制」](../../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)实写同 adapter 分组的机会损失、按行消费对应增量所需的后端能力及映射/驻留/布局成本，且把 KV 复用从合批资格分开。`INFER-VLLM` [Ch50「Dynamic LoRA 进入 Runtime 后改变了什么」](../../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么)实写 base+adapter revision、每 token 的增量、rank、working set 与 prefix cache key。Punica 是有界早期验证，不新增另一份机制说明。既有 Duke 日期回执继续有效，公告归属保持 10-31；§5 控制项由作者同步，仅 #121 局部复核。

## #429 FTP 与 #453 Tropical Adapter Pruning：原件抽核

| 榜位 | 非作者抽核结论 |
| --- | --- |
| #429 [FTP v1 §§3.2、4.1.1/Table 1、App 8.4](https://arxiv.org/html/2310.19182v1#S4.T1) | **支持窄候选，不预支跨域结论。** 旧 TPGM 已学分层投影约束；FTP 利用相邻独立采样的训练 batch，以当前梯度复用于更新上一轮投影约束，不另跑 TPGM 所用的专门约束更新批次；这不意味着没有验证集，App 8.4 仍用验证集挑 FTP 学习率。DomainNet 100%、MoCo-v3 ResNet50，TPGM→FTP **0.80→0.51 s/it**、OOD 平均 36.86→37.62，但 ID Real 82.66→82.17；普通 FT 更快（0.35 s/it）且该切片 OOD 34.47。TPGM 对照沿用其报告值，不能由每步时间推整个搜索/训练成本或通用加速。视觉任务的投影强度与 underfitting 不移植到 LLM；本轮只核原件这条对照，不关闭 10-29 作者代码公开时刻线索。 |
| #453 [Tropical Adapter Pruning v1 §3/Table 1、§§4、6](https://arxiv.org/html/2310.19232v1#S3.T1) | **支持窄候选，不是 LoRA rank 裁剪或推理实测。** 在冻结的 RoBERTa-base 上裁训练完的 ReLU adapter；先做几何目标的离线优化，再取与低幅值掩码的交集；Standard 在相同最终 retained 比例比较，无下游迭代重训。TREC 5.0% retained 时 Standard/Tropical **56.0/64.6**，30.4% 时反转为 **96.8/96.4**。Combined 按开发集选择两者，不是独立新机制；额外求解、调参与实际稀疏 kernel 成本不能当作免费。证据只到 ReLU 插入模块的参数/质量边界，不外推其它非线性、软提示、LoRA 或墙钟。 |

本轮只写 `CALIBRATION.md`，不签 §6。

## 11-01 来源与原主题定点收口

范围仅北京 2023-10-31（UTC `[2023-10-30T16:00Z, 2023-10-31T16:00Z)`），未访问暂停源、不查 Weekly 或 arXiv Catchup。实稿 #121 已删全 rank 复用档统一绝对范围，并把 ShareGPT 写为合成请求长度；两次 SGMV、Identical 反例和既有 Books 边界保持，**#121 局部写后关闭**，无需再读或改日期。

### §2 每日与实际触发的边界

14 个每日来源 ID 都在实稿。以下是独立抽核和具体收口条件，不把历史缺页当「已完整覆盖」，也不重复排整站扫描：

| 来源范围 | 实际复核与处置 |
| --- | --- |
| OpenAI | 重新实取[同期载荷](https://web.archive.org/web/20231031010146id_/https://openai.com/research/_payload.js)，解码哈希 `9f4326362216f41f6482d99d76ff3c9549461d626597a921f6f8690b68cd7ace` 匹配；仅首页 20/166（总 9 页）加既有 RSS。再查日期 10-27～31 的 `openai.com/research/` 与 `openai.com/sitemap.xml` exact CDX HTTP 200 `[]`；结合已试三种第 2 页入口，外部保留其余分页或可确证本窗的具名原件。 |
| Anthropic / Google AI / Meta | 定点用机构官方域名、10-30～11-01 和模型／训练／多模态／评价主题找近邻。Anthropic [可见 News 切片](https://www.anthropic.com/news?subjects=alignment)包括 09-28、11-01、11-05 相邻政策/产品记录，不代同期 Research；Google [十月 Blog](https://research.google/blog/2023/10/)与[具名 10-31 DeepMind 更新](https://deepmind.google/blog/a-glimpse-of-the-next-generation-of-alphafold/)复见，后者按暂缓范围排除，不采内容细节；Meta 当前目录不能按日期恢复，补试旧 `research.facebook.com/publications/` 10-27～31 exact CDX HTTP 200 `[]`。合并各自外部保留：同期可枚举 Research/Publications 切片或本窗带日官方正文；不称三机构技术无发布。 |
| Qwen / 云栖触发 | 实读 10-31 [云厂商原公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1)：当日网页/App/API 可用，72B 是计划后放；改进 “alignment” 与测试名没有精确运行协议，不写模型机制、开放权重或赢面。并定点追公告中 PAI/培训平台：[PAI 原厂发布日志](https://www.alibabacloud.com/help/en/pai/product-overview/feature-release-notes)该部分 10-27 五地可用、下一条 11-20 AutoML，未定位 10-31 的版本化训练/推理机制；发布会已触发并已处理这条事实，不扫描全会。只保留同期技术白皮书、带日演讲材料或版本化说明可重开。 |
| Seed | 用原 [API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)、不加 locale query、请求头 `x-tt-locale: US`。`count=20/12/100` 均声明 12、实得 11、终止。改用 `count=10`：第 1 页 9 条、`has_more=true,next_page_token=10`，第 2 页 2 条、终止。同参数 `count=1` 严格跟随返回 token：首 token 0 返回 0 实体且给 1；token 1～11 各返一条，11 后 `has_more=false`。11 条日期降序，10-31 相邻是 10-20 SALMONN/11-18 Make Pixels Dance；空槽精确定位在首 token，不在这两个可见条目中间，但首槽没有题名、日期或可审计排序元数据，不能借排序给它补日期。隔离该未输出实体；不是可继续翻页、不是漏扫也不是历史档零。替代恢复是官方修正计数/返回缺失实体，或同期 Seed 项目原件。 |
| DeepSeek / Moonshot / Z.ai / 百度 / MiniMax | 复核已有 [机构实际停点](DISCOVERY.md#机构补查的实际停止点)及[定点追加](DISCOVERY.md#机构定点追加)。保留现官网／当前档与仓近邻的各自范围，不把 commit、缺项或后起 API 当日级记录。#93 公开提案已核、ChatGLM3 余普通变更已关；不把机构档缺失变成第二次查六条。可重开对象分别为 DeepSeek 同版公开制品/公告、Moonshot 早期具名原文/账号、Z.ai Research 同期目录、ERNIE 或 MiniMax 同期资料。未找到新具名本窗入口，就不列继续扫站。 |
| MiMo / 混元 | 沿用 MiMo 注册来源当时不适用的发行人中报证据；混元是用户暂停，不是外部访问故障或无发布，不访问，解除后才恢复。 |

**按需和表外的实际触发。** `SRC-OPENREVIEW` 此窗已因明确候选早稿/重复判断触发，实稿 §2 缺这一行；只加具名切片，不把会议提交库变新任务。复点 FTP/Tropical/MTS3/BARFI 四论坛均跳验证，不绕过。FTP 与 Tropical 两个 exact forum CDX（10-27～31）HTTP 200 `[]`；[NeurIPS 2023 日历](https://neurips.cc/Conferences/2023/Dates)的 10-27 camera-ready 截点不是某一 PDF 当时公开，正文索引也不定时。可和 [已记录的较早同家族线索](EVIDENCE.md#日期线索与剩余筛选) 合并列出 #439/#455/#649/#186/#623/#675/#747 的具体已核范围；真正依赖旧稿公开性或对照映射的部分，隔离到可合法复取的公开 note+确版、同期档或可独立归属的新增评价，再定点开，不能引用作正证据。CoEval #662 与 ChainPoll #24 的旧正文／数据人口等既有缺口亦同，不重试同一无效入口。Punica 的 MLSys 正式稿为后发同家族证据，不触发本窗扫描 MLSys。阿里云和确已用到的表外项目入口在 §2/原始记录对齐；不凭会期扩大主题。

### 四个原主题：覆盖到哪里、还可做什么

复用同期 cs 原榜（SHA-256 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`，New 1–683／Cross 684–761／Replace 762–1394，在榜尾停）。本轮用原 12 类与主题同义词做有限补检：Foundation/Transformer/adapter/投影与训练，Vision-Language/video/diffusion/world model，GPU/decode/KV/serving/quantization/kernel，评价/校准/retrieval/Agent，再对异常条目的完整题摘、正文或相邻档定点；用 ID/榜位对照既有记录，不把题名命中数当候选或宣称全类题摘结束。确认有 cs.CL/LG、cs.DC/AI，也对 cs.CV/RO、AR/PL、OS/PF、IR/MA 的相关切片补检。举例：#96 实有 cs.OS；#1329 实有 cs.AR 且前次已关闭；#869 加速粒子探测数据处理仅为既有 GPU 计算的领域应用线索，不扩科学计算正文。

| 主题 | 可核覆盖与最小可执行续点 |
| --- | --- |
| 模型、语言、训练 | #927/#1365/#1090 已闭；复读 [FTP 10-29 固定树及 README](https://github.com/GT-RIPL/FTP/tree/6f5174df8cea2091be098b694928e7cf707d9f56)：有 FTP 实现、DomainNet 配置和启动条件，没见 Table 1 结果，README 早期链接实指 [TPGM 2303.10720](https://arxiv.org/abs/2303.10720)，不是 FTP 正文。完整流读 [10-29 20Z](https://data.gharchive.org/2023-10-29-20.json.gz)/[21Z](https://data.gharchive.org/2023-10-29-21.json.gz) 两小时无 `GT-RIPL/FTP` 事件，不能断定其它小时或当时私有。**可执行**：据已有回执决定 #429 能否只列当窗确版 Table 1 比较、不把实现当首发；若必须定“首次公开”，只隔离早稿时钟。#453 只在能把 5.0/30.4% 同表差额与[同题论坛](https://openreview.net/forum?id=v15z3FzZGu)分离时列为当窗增量，不能拿正式稿代可见日期。#1048 的 [v4](https://arxiv.org/html/2305.16380v4)不只改篇幅：有改写 Assumptions 与新增 concurrent-works 章，定点核是否改变定理许可，不能用旧实测相同直接关闭。 |
| 多模态、生成、World Model | #485/#671 已限定为确版评价；#1308 早前已关闭命名。**可执行**：#114 [v1 §6.3–6.6/T1](https://arxiv.org/html/2310.18534v1#S6)只核快/慢状态之确定性误差、NLL 与时间步反侧；[IWIALS 主办方](https://www.ias.informatik.tu-darmstadt.de/Workshops/IWIALS2023)的 8 月邀请制同题报告和[作者 9 月录用、11 月讲座记录](https://vaisakh-shaj.github.io/news/)不是窗前公众可读的同一比较。#255 已有当窗项目仓及图 2 证据，最后只比固定旧项目样例和 v1 的定量差额，勿整仓复跑或把非结构稀疏当实测墙钟。#675/#747 按具名早稿外部停点。 |
| 推理、系统、硬件 | 代表实稿 #96/#121/#134/#251/#272/#390/#563，配 #1329 和 #869 的不同排除理由。已有明确的跨类候选和重要修订核对，本轮窄补检未另见必须开的系统标题；**§2 待同步本次范围与真实停点**，并保留既有 MOSEL POST；不能从这一行外推所有系统类覆盖或从标题数量推候选。 |
| 评价、检索、Agent 与安全 | 已核 #11/#356/#732 与 #697/#749 代表排除，#24 等外档另列。**可执行**：#344 [v1 §3 Property 1、§6](https://arxiv.org/html/2310.19007v1#S3)限潜势奖励的期望/方差条件与模拟反例，不冒充真实偏好学习；#106 只定点核非操作性监测评价能否同时支持语义保真和代价，不记规避方法等风险细节。#1188 BeaverTails [v1](https://arxiv.org/html/2307.04657v1)→[v2](https://arxiv.org/html/2307.04657v2)确增 §4.1 安全评价和 App E/F，尚能独立核标注/评价人口和对照，不传播题库、例子或风险复现。#1051/#1167 取官方身份/版本作高信号范围检查，其攻击／规避部分明确不采；不以攻防标题一概断言有效防御，若有可分离的防御纠错，只核非操作性结论。 |

**可立即关闭的旧续点。** 自行对照精确相邻 HTML 的标题、正文段、表行、图注：#1351 [v1](https://arxiv.org/html/2310.14633v1)→[v2](https://arxiv.org/html/2310.14633v2) 136 对 136、一个引言措辞变化；#1390 [v1](https://arxiv.org/html/2310.18168v1)→[v2](https://arxiv.org/html/2310.18168v2) 130 对 130 一致；#1391 [v1](https://arxiv.org/html/2310.18235v1)→[v2](https://arxiv.org/html/2310.18235v2) 201 对 201，两个改变是摘要表述和 DSG-1k/TIFA160 来源说明，未找到评分 DAG 或对照的改动。三条不按旧「待核」再开；仅此提取/定点范围，不称全版本二进制相同。

**整日仍不可签。** 最小动作是上表未处理的具名切片由作者给准入或有据排除、完成必要证据和 Books 判断；再将 OpenReview/云栖触发及终态外部限制回填 §2/§5，清除已闭的旧待办，并只对新增／改判及必要代表排除作独立复核。本轮没有重新逐项签 45 条，也不重复已有明确回执或 Ch56 写后范围。只写本日 CALIBRATION，不改正文或 §6。
