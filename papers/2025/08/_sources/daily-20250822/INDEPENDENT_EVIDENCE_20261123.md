# 08-22 · 九项实际证据与两处 Books 写前复核

主会话，非 08-22 日报作者。核 [当日 §3/4](../../22/README.md#4-证据与知识整合) 与精确原件，日期沿用[独立准入](INDEPENDENT_ENTRY_20261123.md)核过的公告，不改已有时间。只签首批标准证据及下列 Books 决定，不签后批、Coverage 或 DAY。

| 实际条目与证据 | 独立结果 |
| --- | --- |
| #41 [DLLMQuant v1 §§3–4/Algorithm 1, Tables 2–4](https://arxiv.org/html/2508.14090v1#S3) | 通过。GPTQ 51.03→52.36→53.16→54.29 是累加的九任务均值，非全因子；34.59→50.14 TPS 实为约 1.45×，表列 1.71×不采用。不推线上 kernel。Ch49 **准入一段**：在现有 [实际调用深度与跨步统计](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)下，把同去噪步、不同已揭示比例的校准状态分层，与对同一状态内位置 mask/置信加权重构分开。后者不是前者的替代，也不认证准确率或运行时量化收益。保累计误差、校准/权重重构成本和高精度对照，置 LoopPTQ 原来源标记之后、LoReS 递归状态段之前。 |
| #45 [Hard Examples v1 §§2–4, Tables 1/4](https://arxiv.org/html/2508.14094v1#S3) | 通过。GSM8K Qwen3-4B 硬筛对随机改进 +34.19/+29.49 pp 是相对同基座；AIME 的 .400/.333 对应 15 题的一题，入组数同也不免全池预先估难。组内非零差异不等难度固有或更难必优。[Ch33](../../../../../books/part-04-training-system/33-grpo.md#先决定采哪些题再决定候选支持)承载，保持已有覆盖。 |
| #79 [DPad v1 §3.2, §4.2–4.3](https://arxiv.org/html/2508.14148v1#S3.SS2) | 通过。正文有 Gaussian 采样，不能沿摘要称确定。LLaDA 4-shot 并行对照降低实际长度并使 TPS 反退；另 Dream MBPP 实际都 512，12.38→9.86 s 同时 55.40→54.80。Ch24 **准入一段**：在 [实际窗口/提交段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#顺序重开窗口与搜索是不同控制动作)完整结束后、LocalLeap 局部门槛之前，分清限制窗口内哪些位置能提交和先将未定后缀从当前计算可见集暂移出，再随进度复入；保位置身份、已提交 prefix 与缓存的独立合同，不把作者随机保留或 TTFT/TPS 差额外推。 |
| #201 [Disentanglement v1 §§3–4, Table 1](https://arxiv.org/html/2508.14413v1#S4) | 通过，仅报告。少步共享权重与每状态独训分开，采样仍按次消费；32 步组 batch 8 与 20 吞吐下降 4.15%/1.45%，训练可并行非 GPU 小时相同，不复写旧区间专家。 |
| #332 [MCP-Universe v1 §3.4, §4](https://arxiv.org/html/2508.14704v1#S3.SS4) | 通过。三类真值与 84 evaluator、231 任务不混；harness 不同不可比作模型单因果，也不认整榜为独立良性子集。仅限有界评估，未取工具操作。Ch66 现有 [接口与实际结果](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#http-成功只是质量判断的第一道门)及另段历史事实证据时间、provider 和观察权限均已有覆盖，不生成新的验证机制。 |
| #405 [Quantization Meets dLLMs §§3–4, Table 4](https://arxiv.org/html/2508.14896v1#S4) | 通过，仅报告。W4A4 下分任务反侧与书稿数相符，表均值错列不用。单样本异常激活非病因识别；论文没给同质量部署费用。 |
| [DeepSeek V3.1 公告](https://api-docs.deepseek.com/news/news250821/) | 通过，仅报告。API Update 是单模型两模式/128K；固定 HF 提交的模板是对应开放制品，不代表服务字节、选择器或实际长度质量。更早 Base 不从本窗再计。 |
| [OpenAI connectors 当日条](https://developers.openai.com/api/docs/changelog#august-2025) | 通过，仅报告。Aug 21 是 Responses 的厂商维护只读接入，Aug 20 长对话状态另责，[05-21](https://openai.com/index/new-tools-and-features-in-the-responses-api/)已有通用 remote MCP，不称新协议或所有工具无外部效果、授权已自动获得。 |
| [Google 端侧生成作者披露](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/) | 通过，仅报告。6ms 和 10.6ms 为受测模型部分，33ms 是逐帧目标；作者说从 2023 起使用，08-21 是技术讲解。不推安全、身份、质量相等或完整移动端性能。 |

七项已有覆盖或仅报告可终止 Books 判断；两处 Books 只获写前权限，需读实际改动及前后衔接再过 POST。
