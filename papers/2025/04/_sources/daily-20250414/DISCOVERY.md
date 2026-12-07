# 04-14 Daily：本窗发现与首批独立交接

作者 Harvey。仅北京时间 2025-04-13（UTC `[2025-04-12T16:00:00Z, 2025-04-13T16:00:00Z)`）。原件暂存 `/private/tmp/codex-daily-20250414.iGSDLs/`。日级独立，不用 Catchup、Weekly、当前日或混元源。

## 实际 CS 原榜

- [04-11 前榜](https://web.archive.org/web/20250411123701id_/https://arxiv.org/list/cs/new)与[04-13 当窗原榜](https://web.archive.org/web/20250413033245id_/https://arxiv.org/list/cs/new)均实际取回、HTTP 200、解码 2,078,465 B，SHA-256 均为 `527106076a4448d50ccd633403052db6aca9cf547e5a981b639621e3de1ae0b0`。实际页头为 Friday, 11 April 2025，399 New / 50 Cross / 257 Replacement。当窗回放北京 04-13 11:32:45，不是公告时刻。
- [04-14 后榜](https://web.archive.org/web/20250414020300id_/https://arxiv.org/list/cs/new)实取 HTTP 200，1,906,769 B，`1ccb44e7d822f9187d58a686662692cf30ba71418cdeb1a7d12b2469eac5dee3`；Monday, 14 April 2025，335 New / 51 Cross / 261 Replacement。同期 [公开时钟](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 周日纽约 20:00 EDT 对应北京 04-14 08:00，和原页一致。
- 实取 [精确北京窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250412160000&to=20250413155959&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode,digest) 98 个记录，首末 UTC 04-12 16:04:39／04-13 15:49:45，均为 `PYBY4G3ZBBGDXMCCL4BAFVLL4KMVWFYU`；`cs-cdx.json` SHA-256 `71430d76dbb6b88453da681526bee0a875ae464754acf38c4ecfe7da05f367aa`。不是公告计数。只判当窗正常 CS 公告不变；未把两侧 New/Cross/Replacement 变成待审队列，不从该结论推机构或作者站为零。

## 首批拟入选 Skywork OR1

[作者仓当窗 README](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/README.md#-news)与 [Math-7B 当窗固定卡](https://huggingface.co/Skywork/Skywork-OR1-Math-7B/blob/33731701b9dc7d5510effd440d5b1518be393f14/README.md)明确写 04-13 发布。以两个同版官方记录的日级字段归本窗；GitHub [具名 PR #2](https://github.com/SkyworkAI/Skywork-OR1/pull/2)创建 04-13 13:11:29Z、合并 13:13:43Z，HF 卡提交 09:56:48Z，均在北京窗内，不能各自充当首次公众可见分钟。五月的 [2505.22312](https://arxiv.org/abs/2505.22312)是同家族后出技术报告，首发归属和评价数字不搬动。当前作者提议 2 + 2 + 2 = 6：旧固定熵奖的持续作用可改成根据实际采样反馈的有界系数和开关；该版采用的「观察哪份熵」和「反传哪份熵」需分别验，不能让启动成绩替代控制器因果。精确代码和数值反侧见 [作者证据](EVIDENCE.md#skywork-or1-首发受限证据)。

## 代表排除

- **OpenAI：三个真实当窗的教程事件，不是「无发布」。** [Contextual workspace](https://openai.com/business/learn/creating-a-contextual-workspace-in-chatgpt)、[Market research](https://openai.com/business/learn/market-research-with-chatgpt)、[Canvas prototyping](https://openai.com/business/learn/prototyping-with-canvas-in-chatgpt)实际打开三份官方出版页；RSS 均给北京时间 04-13 08:00。材料教既有 Projects、研究工作流或 Canvas 的使用，无新隔离、检索来源保证、运行机制或可比实验。GPT-4.1 官文 RSS 是北京 04-14 18:00，不能倒灌。
- **Z.ai：仓创建与发布须分离。** [GLM-Z1-Rumination-32B-0414 的初始化树](https://huggingface.co/api/models/zai-org/GLM-Z1-Rumination-32B-0414/tree/159cb0baac)在北京 04-13 20:06:04 只有 `.gitattributes` 和 24 B README，无模型或技术正文。[04-14 官仓公告](https://github.com/zai-org/GLM-4#news)和[标 release 的固定提交](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/commit/f6f6dfc8f25fe688f0a69fa12d5104845588420c)在窗外；不以空仓 ID 推先进模型已经公开。
- **Seed：分别核三种时钟。** Seed-Thinking 首稿既已在 04-10 的固定 PDF 和论文卡公开，04-14 的[技术细节官文](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)是另一次叙述。 [Multi-SWE-bench 官文](https://seed.bytedance.com/en/blog/multi-swe-bench-%E9%A6%96%E4%B8%AA%E5%A4%9A%E8%AF%AD%E8%A8%80%E4%BB%A3%E7%A0%81%E4%BF%AE%E5%A4%8D%E5%9F%BA%E5%87%86%E5%BC%80%E6%BA%90)官期 04-14，指向已出 [2504.02605v1](https://arxiv.org/abs/2504.02605v1)；VAPO 04-14 是机构目录入卡，指向既有 [2504.05118v1](https://arxiv.org/abs/2504.05118v1)。没有把这些窗外官卡/旧稿合成 04-13 新技术证据。
- **深度学习范围之外／邻日边界。** [DolphinGemma 官文](https://blog.google/innovation-and-ai/products/dolphingemma/) 04-14，原件所解决的是动物声学科学研究；不做定向补读，不扩本窗或 AI for Science 已暂停范围。

首轮独立任务：优先核 Skywork 同窗固定技术事件、观察量/优化项分离和窄证据反侧（不引用五月报告替首发），并复核当窗 CS 原榜、OpenAI 三条排除及 Z.ai 空壳归属。Seed 和 Google 窗外材料作分层代表。按本日实际覆盖判断，不由周末推出全源无材料。
