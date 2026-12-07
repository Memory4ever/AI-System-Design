# 2025-W18 四项具名论文复查

下列 v1 归属复用 [第二批日期原件](./ARXIV_DELTA.md#第二批发现和主题筛选)。读取当前版本史和精确 v1 必要段，在约定范围内提出评分与 Books 判断，供独立复核。

| v1 与日期 | 支持的命题和限制 | 评分与 Books 提案 |
| --- | --- | --- |
| [MINDcraft / MineCollab](https://arxiv.org/html/2504.17950v1)，04-28 | §3–5 的 Minecraft 任务分别配置可访问材料、动作、计划和代理间消息，建设以 blueprint 编辑距离计分，另外任务有成功率。附录 Table 4 的 14 个 full plan 与 11 个 partial plan 也出现模型间不同方向。更详细的交流约束会改变代理获取状态与计划的方式，在具名任务上暴露协作信道的成本。不同任务、计划可见性、模型和执行规模不能压成自然语言通信的单独因果效应。 | 2+1+2=5，标准。`AGENT-MULTI-AGENT` [Ch82](../../../../../books/part-07-agent/82-multi-agent.md) 的通信、状态可见性和并行协作代价承载这一分工；Minecraft 数值留报告。 |
| [Random-Set Large Language Models](https://arxiv.org/html/2504.18085v1)，04-28 | §4.1–4.4 在 token 单点之外只保有层次聚类选出的有限 focal sets，输出尺寸按实际 K 增长，再映回供采样的概率。credal interval width 是该表示下的置信范围，需以外部正确性和校准检验。§5/Fig.5 在 OBQA 上普通 entropy 不明显分离正误。4-bit LoRA 的 Llama2/Mistral/Phi-2 受限设置只对两组 QA。错误上下文实验是人工替换，且没有和其它 UQ 方法比较。 | 2+2+2=6，标准。仅报告，局部方法未将单 token 的可容许概率区间宽度校准为事实正确概率，也没有同强度 UQ 对照。 |
| [LLM uncertainty measurement and mitigation comparison](https://arxiv.org/html/2504.18346v1)，04-28 | 原创新证据位于 §V 和 Table V。TriviaQA 的 Qwen2.5-7B-Instruct 在 CoT 条件可出现 AUROC 上升而 ECE 变差，排序辨识与概率校准需要分别验。Table V 的不同模型、任务和评分协议并非统一可部署条件。文章自己说明 BLEU 对 CoT 长度敏感，另有政策边缘题剔除。不能把单次 ECE 或题目排除用于普遍阈值。 | 2+1+2=5，标准。`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序、概率校准与放行阈值](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已有覆盖。 |
| [BrowseComp-ZH](https://arxiv.org/html/2504.19314v1)，04-29 | §3.1–3.3 的中文原生反向出题由可核验短答案出发，先按不同搜索者能否在限时内解出筛难度，再以多个 Agent 和人工检查答案可替换性。§4.2/Table 1 的模型出答经正则和 GPT-4o 评估，GUI 产品由人手抽读和对账，不能把排行榜差额隔离为浏览或模型机制；实时网页变化也会破坏唯一性。对照 exact v2，研究方法和题数保持，Table 1 增 Qwen3-235B-A22B 两种模式各一行。缺等预算对照，不再开重要修订。 | 2+2+2=6，标准。`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 分布与证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) 已要求冻结媒介、工具权限和判分身份；中文来源索引和可访问性是本研究条件。 |
