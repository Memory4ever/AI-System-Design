# 2023-07-29 Daily：RT-2 官文补漏与确日

作者记录，供非作者定点复核。来源窗为北京时间 2023-07-28（UTC `[2023-07-27 16:00, 2023-07-28 16:00)`）。[已验收 07-30 的具名记录](../daily-20230730/DISCOVERY.md#机构证据和具名判断)仅用于定位同一事件；不重做、不回写该日。原先仅以 Google Research 月档与 DeepMind 现行博客取样，漏掉这篇机构技术发布；窄补证不等该历史目录已恢复。

## 当窗官文与窗外 arXiv 分离

- 实取 [DeepMind 技术正文](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)，初发元字段 `article:published_time=2023-07-28T00:00:00+00:00`（北京 07-28 08:00，字段值，不断言首个可访问秒）；页面当前 `article:modified_time` 属后续，不作为归档日。核对 [Google 官方同家族文章](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model/)可见 Jul 28, 2023，JSON-LD `datePublished=2023-07-28T09:00:00+00:00`（北京 07-28 17:00）。两条原件在窗内，且正文互链同项目；只收一个家族、一个当窗技术披露，不按页面计两项。
- [arXiv v1 提交历史](https://arxiv.org/abs/2307.15818v1)记录 `2023-07-28 21:18:02Z`，即北京 07-29 05:18:02，不是公开。晚于周五美东 14:00，按 [arXiv 公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)名义对应周一 20:00 EDT，即 08-01 00:00Z。实取 [2023-08-01 01:16:15Z 官方 CS `/new` 原榜捕获](https://web.archive.org/web/20230801011615id_/https://arxiv.org/list/cs/new#item34)，页头 `New submissions for Tue, 1 Aug 23`，第 34 项链接 ID `2307.15818`（SHA-256 `81074498025b7b2b60e1304f267b003465c5cb6a314c2962976315df9ea04451`）。[同 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2307.15818)回 `arxiv.content`、`findable`、`registered=2023-08-01T01:43:26.000Z`，仅作旁证。公告日期北京 08-01；捕获/登记不是精确公开时刻，也不决定机构正文或其链接 PDF 的首个可访问时点。未把窗外论文细节并回当天。

## 只采用官文披露的机制和评测

- **设计增量 2，系统触达 3，持久度 2（总 7）。** RT-1 已有机器人示教与离散动作；是否仍要另搭语义到策略的手工接口，是新的设计选择。DeepMind 的 `Adapting VLMs for robotic control` 段和训练图说明，RT-2 把已离散的动作表示为输出字符串，沿用预训练 VLM 的 token 输入输出接口；在网页视觉语言任务与带动作标签的机器人示教上共同微调，使语义先验进入动作策略。共用输出接口不表示不需机器人监督，也不等于跨本体无需适配或把执行判定交给语言模型。
- 两官文报超过 6,000 次机器人试验，原示教覆盖任务表现与 RT-1 大致相当，所测未见物体、背景或环境切片的汇总成功率为 RT-1 32%、RT-2 62%。该数不是 6,000 多次试验合计成功率；DeepMind 另列 emergent-skill 与 Language Table 模拟，不混表。架构、网页预训练与共同微调同时变化，不把差额全归 token 表示、任一训练步骤或纯视觉预训。这些受控短任务不支持开放环境、实时性、跨本体或运行安全结论。
- **Books 已有覆盖**：[Ch26 `MULTIMODAL-EMBODIED-VLA` 的 VLA policy](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy)已明确共用视觉、语言、动作模型及离散 token 这种输出选择，同段亦有离散 bins 配合共享上下文/词表及共训、下游执行另由低层负责的具体设计；[本章受限语义迁移比较](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者)已把视觉语言共训、动作能否执行、旧能力保留分开；[Evaluation ladder](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#evaluation-ladder)要求注明训练支持和试验人口。RT-2 官文为这条设计增补历史验证，不改变既有知识取舍，不写章。
