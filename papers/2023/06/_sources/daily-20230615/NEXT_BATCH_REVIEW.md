# 2023-06-15 Daily：第二批独立证据复核

复核者：主协调，非本日证据作者。窗口为北京时间 06-14，自 06-13 16:00Z 至 06-14 16:00Z（不含末点）。复用[首批有序榜和四项回执](FIRST_BATCH_REVIEW.md)；以下只复核指定原榜锚、厂商公告、证据和已有章节。不是整日通过。

| 位置与原件 | 实际复核结果及处置 |
| --- | --- |
| New #37 [Probing Quantifier Comprehension v1](https://arxiv.org/html/2306.07384v1#S3.SS2) | §2 是 120 个句框和 960 个续词/量词实例。Fig. 1→2 删量词、保同一组续词与打分协议，原规模趋势近似保留；这不是训练语料词频的直接测量。§4.1 比较 few/most 的相同目标，175B 约 61%；§4.2 式 7–10 则将有量词句与无量词句比较，不可混作同一正确率。Ch8 的 Emergence 节已验指标曲线与等损失横轴，这里的小差额是保持打分的同时移除假定必需的刺激信号。证据通过；有明确长期测试方法差额，待具体接入稿和前后独立复核，不预签。 |
| New #258 [WebGLM v1](https://arxiv.org/html/2306.07906v1#S3.SS1) | §3.1.2/Table 1 的 68.6% 与 90.2% 是 200 个查询取五条后的候选总体与 GPT-3 采用子集的人工相关度，不是召回。§5.4.2/Table 7 内部 2,000 配对的 ROUGE-1 precision 排序代理为 69.36%，两参照 46.85%/18.54%。Table 4 的 TriviaQA 整体 70.80/69.50 与 No overlap 49.30/52.40 必须并存。§3.1.3 的页面获取可制约延迟。实读 Ch76《表示目标可以来自生成，但生成文本不成为检索事实》，已把离线生成监督、线上代价和原文支持分开；这一特定标签实例不要求新规则，仅报告。 |
| New #267 [REMEMBERER v1](https://arxiv.org/pdf/2306.07929v1) | 按普通 WebShop 模拟任务限读 §§3.1、4.1–4.4，运行用 2-shot、10 个训练任务、100 个测试任务、15 步上限。Table 1 平均成功率 .38/.36，Table 3 E0+S0 .37/.42；Table 7 的 .02/.22 是训练回报估计误差，不是测试成功率。外置经验表不改 LLM 权重，检索和额外调用有成本。现有 Memory 回路把经验读取与环境结果分账；这一历史模拟结果仅报告。 |
| Cross #324 [Speech-to-Text Adapter and Speech-to-Entity Retriever v1](https://arxiv.org/html/2306.07944v1) | [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2306.07944) 的 Submitted=06-08 22:33:22Z，Registered=06-14 01:02:04Z，在本窗；结合 #324 的同日 Cross，前者不证明较早公开。§§3.2、3.4 分别是 CTC 去 blank/投影与另供候选实体文本。Table 1 P@1=13.3%；Table 2 联合任务同行 JGA 28.4→34.6、WER 9.2→8.5，Table 3 只做 ASR 时同类配置 9.4→9.5。Ch23 已有“首遍 CTC 检索热词并和音频共同交语言消费者”及漏词/插词分验的更完整例子；只作历史反例，不改书。 |
| Replace #486 [OWQ v1](https://arxiv.org/pdf/2306.02272v1#page=9)→[v2](https://arxiv.org/pdf/2306.02272v2#page=9) | 对照实际 §6.1/Table 8。v1 已有 OWQ 的 11.22→11.16 PPL 和 LAMBADA 69.94→68.61 两面；v2 新加的是 OPTQ 单组与 g128 作为实测参照（OPT-6.7B，3-bit g128，WikiText-2 PPL 11.28）。保留新对照，不把旧反例重计为本窗新增。另计分组比例尺与高精度例外的开销；作者 8% 限额外存储比，不是总大小、时延或同位宽公平证明。Ch49 已按这两个误差预算轴组织，现有正文无需加数字。 |
| Replace #406 [Reasoning Teachers v1](https://arxiv.org/pdf/2212.10071v1)→[v2](https://arxiv.org/pdf/2212.10071v2) | **修正主稿：**逐版实际对照，v1 Table 9 已含 v2 Table 5 的 teacher 128/2048 和 student 128/1024 完成率及准确率，所列 GSM8K 四组数据完全相同。v2 有重编号、模型名与长度作用域注释等编辑，而当日命题不是新增实验；随机参照的小表变化不另成贡献。按重要修订排除，不将数值当作本日新证据，不入 Books，不修改此前已记录的日期。待作者同步后读回。 |
| [OpenAI 原始公告](https://web.archive.org/web/20230613171039id_/https://openai.com/blog/function-calling-and-other-api-updates)及[迁移后的厂商正文](https://openai.com/index/function-calling-and-other-api-updates/#function-calling) | 实查所存原件 Function calling 段和厂商迁移版，对应 Chat Completions 的 functions/function_call、两个 0613 版本与返回参数 JSON。两份当日可访问/发布信号 17:10:39Z、17:16:42Z 同归北京时间 06-14，不把版本后缀、网页的美区日或后加 07-20 注释用作首次上线钟。工具提案、参数校验与执行权分开，Ch78《从生成文本到环境转移》已明确这三步；仅报告历史接口。未采用无关安全细节、广义可靠性或后来严格结构输出。 |

应读回主稿 #406 和 #486 新旧对照表述。来源级/具名排除验收及 Ch8 本段 PRE/POST 不在本回执。
