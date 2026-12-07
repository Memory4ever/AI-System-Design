# 2024-02-22 Daily｜独立首批准入

主会话不是此日日报作者。读同期 [CS 三栏](https://web.archive.org/web/20240221062820id_/https://arxiv.org/list/cs/new)原件，版头均 Wed, 21 Feb 24，独立解析 748 个唯一位置（404/51/293）。窗口仅北京时间 02-21，不把榜条按 748 篇全文处理。这是准入校准，不是审阅或日级通过。

| 家族 | 独立判题 |
| --- | --- |
| [Gemma](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-open-models/) | 当窗作者发布直接链接技术报告。确版 PDF p2 Tab.1 的 2B/7B 各为 Q/KV 8/1 与 16/16、head width 均 256；配置与训练/模型规模同时变化，不能归因 MQA/MHA。合为一事件，优先核 Ch15 已有分组机制。 |
| [Google Gboard 生产 DP](https://research.google/blog/advances-in-private-training-for-production-on-device-language-models/) | 读现官方正文：固定 δ=10^-10 的预算与分析人口、聚合和训练机制共列；效用是另行 A/B 使用行为，不作隐私泄露率。以生产披露本身判当窗；不重报旧 DP-FTRL 或联邦算法、不推中央推理。 |
| N36 [Self-Filter](https://arxiv.org/html/2402.12501v1#S3.SS2) | 通过。难度 network 联训与最终数据子集训练是两阶段，约 15% 指数据子集；后续要核同数据预算下随机、多样分和全量费用，不从样本比推端到端省。 |
| N71 [GenAudit](https://arxiv.org/html/2402.12566v1#S3) | 通过，仅普通文本的引用定位、有无支持与改写建议验收分开。核误报与漏报/人审，不能视为外部世界真值，不采专域用例。 |
| N380 [Soft Self-Consistency](https://arxiv.org/html/2402.13212v1#S2) | 通过，只消费 WebShop/良性模拟聚合。检查连续 score 与离散票数在稀疏同样本下的差异，工作量与模型可访问概率需分开，不核 shell 或执行机制。 |
| N382 [VideoPrism](https://arxiv.org/html/2402.13217v1#S2.SS3) | 通过。固定画像特征/阶段与语义、运动任务分项，按局部/全局蒸馏或 shuffling 的反侧分别验；不将 AI for Science 或后制品算入。 |
| R553 Cherry [v3](https://arxiv.org/pdf/2308.12032v3)→[v4](https://arxiv.org/pdf/2308.12032v4#page=8) | 按重要修订通过。v4 p8–9 比 v3 新增基础 LLaMA2-7B/13B 直接 IFD 分及确版表 2，未改变已有 IFD 的母机制；7B 的个别下游指标回落，不能取消适配及选择成本或统一称省。 |

代表排除：N22 是多模态模型、训练和指标归纳；C454 是语音 codec 与语言模型分类，完整两条题摘无新对照或设计机制。OpenAI 当窗状态首报不是技术归因；保技术说明的实际归属，不重复此次范围。
