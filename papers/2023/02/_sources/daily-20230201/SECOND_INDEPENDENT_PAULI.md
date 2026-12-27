# 2023-02-01 独立证据复核：BLIP-2、RePlug、OpenAI classifier

复核者：Pauli（本日报非作者；本次仅复核三项原件、实际草稿 §3/§4 与对应 Books owner，不是全日报终审、准入重做或写后验收）。

对 [实际日报](../../01/README.md) 与 `/tmp/asd-febmar23` 原件定点复查。`0131-first.html` 公告头是 `announced Tue, 31 Jan 23`，#316、#341 分别绑定 `2301.12597`、`2301.12652`。两份均读 v1，不以提交日期或新版替代。OpenAI [News RSS](https://openai.com/news/rss.xml) 的同名、同链接条目 `Tue, 31 Jan 2023 08:00:00 GMT`，即北京 01-31 16:00，与官网页面署日相合。三项日期都成立。

| 项目 | 原件对照、需改之处 | Books 写前判断 |
| --- | --- | --- |
| [BLIP-2 v1](https://arxiv.org/html/2301.12597v1#S3) | §§3.1–3.3 / Figs. 2–3：32 个训练 query；阶段一用不同可见性做图文对比、图文匹配、图像条件文本生成，冻结视觉端；阶段二将其输出线性投影成视觉 soft prompt，仍冻结视觉/语言主干。Table 1 的 65.0 对 56.3 均为 VQAv2 test-dev 零样本作者汇总；188M、10.2B 是表的**可训练**口径，不是总参数/运行时开销。§4.2 / Fig. 5 补入两种受测 LLM 直接从生成目标训练（省第一阶段）零样本 VQA 较差的同文消融；这是阶段作用的更直接证据，不能把跨架构榜单当归因。§4.3 有监督 VQA 解冻视觉端，且问题可进入 Q-Former，是另一协议。§5 未观察到 VQA in-context 示例带来增益；单图文对数据是作者解释，不是已识别唯一原因。 | **建议窄整合，PRE 可进入提案（非已写）。** `MULTIMODAL-REPRESENTATION` [Ch23 Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)已有按问题生成视觉软提示与定长预算的分支，未承载“同一可学习读取接口先学图文表示，再学如何被固定生成器消费”的历史对照。仅补这两层训练责任与 Fig. 5，紧邻现有问题条件读出；不重复 token 预算、不进入 Ch24 生成因子分解或训练系统章节，不从冻结/32 槽推出保真或免算。 |
| [RePlug v1](https://arxiv.org/html/2301.12652v1#S3) | §§3.2、4.1–4.4：分文档拼同一输入、在 next-token 概率域按检索分加权；训练用固定 LM 给真实续写评分，检索端最小化 KL，按训练步周期重编码/重索引，在线不需要真实续写。Table 1 的 0.80/0.77/0.75 **明确是 Bits per Byte（BPB），不能笼统写困惑度**，同 Davinci 175B / Pile 设置，分别原模型、加 RePlug、加 RePlug LSR。Table 2 的 68.3/71.4/71.8 是 Codex MMLU 五示例直答、不同任务模型，不能混合。§7 / Fig. 6 的随机文档 ensemble 反而变差，可作为检索支持而非只靠 ensemble 的局部反侧。需有足够同词表的 next-token 概率做精确混合；纯文本返回或截断 top-logprobs 不能视为同接口。 | **建议窄整合，PRE 可进入提案（非已写）。** `AGENT-RAG` [Ch76 效用监督必须绑定指定 Reader 与反馈人口](../../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口)已有 LURE-RAG 单文档任务分数蒸馏以及另一路冻结 consumer 的候选监督；补两句就够：可冻结 reader 且不依赖内部梯度，用离线 gold 续写似然训练 retriever，同时在部署对独立文档条件分布作概率混合；两条接口的分母、索引刷新和成本不同，单文档效用不等联合支持/事实性。不是 Ch75 拼接或 Ch77 持久化。 |
| [OpenAI classifier](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/) | 官方 Training / Limitations 与草稿一致：按相同主题配人工与模型响应微调，作者英文 challenge set 在同一个 `likely AI-written` 阈值的 26% 真阳性率、9% 假阳性率，分母不同；短于 1,000 字符的文本很不可靠，其余限制为英文以外更弱及代码不可靠。可明确 1,000 字符（不是 token）；7 月停用非本窗。没有阈值校准曲线、代表人口和生产误处置证据，不能称溯源真值、全站准确率或处置充分条件。 | `仅报告` 成立。属单工具、单人口的受限作者评价；现有评估/安全主线不需为其新增稳定原理。 |

本批证据复核结论：**修正后可接受**。回报作者修订 RePlug 指标名并给出概率输出限制，BLIP-2 增补同文消融和可训练口径；两项 Books 差额已定位，不自动认定整合完成。写入需协调共享所有权，窄文本定稿后另做独立 PRE 与实际写后复核。未改日报、书稿、索引、游标；未读三项之外材料，未复现训练或运行 API 服务。
