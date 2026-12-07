# 2025-08-31 Daily 首批准入校准

窗口仅 2025-08-30 BJT。以下为作者提交的校准样本及原始依据，不是独立复核；入选口径及相同理由的扩查可由独立复核者确认。日期/贡献排除与证据不足分开，不把本表当完整候选池。

| 样本 | 原始证据 | 首批处理与待校准问题 |
| --- | --- | --- |
| Moreh vLLM：Llama 3.3 70B on MI300X | [作者技术报告](https://moreh.io/technical-report/moreh-vllm-performance-evaluation-llama-3-3-70b-on-amd-instinct-mi300x-gpus-250830/)及[官方目录](https://moreh.io/blog/)均标 2025-08-30。正文 Overview、Experimental Setup、Trade-Off 全段显示同模型、同硬件、同 TP 的 serving 对照跨 64 个长度/并发组合，并有吞吐—延迟曲线。 | 拟入选。硬件容量/带宽不能决定 serving 表现 → 在固定硬件和 TP 的对照中测到更换整套软件后工作负载曲线移动 → 有理由在采购或换卡前先按目标负载比较软件栈，而不是把差距归总为硬件属性。校准点：只准入这个具名、有限的系统证据；不凭平均倍数或宣传准入，也不归因到某一专有 kernel。 |
| Jackrong/Llama-3.1-8B-Instruct-Chinese-Elite | [当窗固定模型卡原件](https://huggingface.co/Jackrong/Llama-3.1-8B-Instruct-Chinese-Elite/raw/f6c401d15b556629a3f5b2b84b52b05623dd20fb/README.md)摘要、训练与数据、限制；[提交记录](https://huggingface.co/api/models/Jackrong/Llama-3.1-8B-Instruct-Chinese-Elite/commits/main)中 08-30 11:46:54 UTC 上传 GGUF，12:26:28 UTC 更新到这个版本，均在窗内。 | 贡献排除，不评分。作者说明复用现有教师蒸馏与 SFT，主要改变双语输出和排版偏好；卡片不提供可分离训练因素的对照，不能改变蒸馏/SFT 或低比特执行设计结论。提交记录只证明该仓库动作，不推定更早版本未曾公开。 |
| Gated Associative Memory，arXiv:2509.00605v1 | [官方题摘与唯一 v1](https://arxiv.org/abs/2509.00605v1)：2025-08-30 20:59:46 UTC 是提交；[2025 官方规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及 [Labor Day 特例](https://blog.arxiv.org/2025/08/27/laborday2025/)将该批最早公告落在 09-03 BJT；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2509.00605)登记 09-03 03:36:44 UTC。 | 日期排除，不评分、不读全文。题摘所述的局部卷积与并行关联检索融合对长上下文有潜在贡献，不能因实验局部而直接排除；但不把美国日期或 UTC 提交日当 08-30 BJT 公开，也不移动真实日期。 |

## 首批独立校准回执

主会话独立查阅 Moreh 官方报告、GAM 精确题摘/提交与当期劳动节规则，确认 Moreh 准入标准审阅，只保留同硬件、模型、TP 的有限整栈对照；确认 GAM 将提交与 09-03 BJT 公告分开，不按题名作贡献排除。首次校准未核 Jackrong 固定卡；随后主会话已读精确 f6c401d1 卡和训练说明，证实仅改变风格与语言例程、没有隔离算法差额。此回执仅覆盖首批，不是全日复核通过。

作者定点纠正：首稿误选 16:20:02 UTC 的 `bf161294`，实际为 08-31 00:20:02 BJT。上表已改用当窗 `f6c401d1` 的 raw 原件并重新核对完整核心说明，排除理由不变。后发现的 llama.cpp 家族及 GreenBitAI 文章不在主会话已校准的样本内。
