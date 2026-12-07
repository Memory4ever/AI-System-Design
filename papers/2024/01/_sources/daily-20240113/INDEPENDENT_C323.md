# 2024-01-13 Daily：C323 独立补充回执

复核者：Aquinas（非日报作者，未写新增段）。范围仅为[日报 §3](../../13/README.md#3-候选与判断)第 58 项及[对应 §4 证据](../../13/README.md#4-证据与知识整合)和该项 Books Gate；不重核原 57 项、不签整日。

## 身份与日期

- 在[本窗 CS 原榜](https://web.archive.org/web/20240112115518id_/https://arxiv.org/list/cs/new#item323)实析 `item323`：`Cross-lists for Fri, 12 Jan 24`，`/abs/2401.05384`，同题同四作者，主类 math.HO、Cross cs.AI。原榜 HTML SHA-256 `83f7584c26936498f3a45c37cc5e255e52e669813f24e32b8f156f70c2dbafd8`。
- [精确 v1](https://arxiv.org/abs/2401.05384v1)仅载 2023-12-18T06:31:23Z 的提交；[DataCite 同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.05384)为 `arxiv.content`、`findable`、version 1，`registered=2024-01-12T02:52:51Z`，在北京时间 01-12 的来源窗内。与当日 Cross 原榜相合，只记 01-12 公开事件；不把提交或登记写成精确公告时刻，不因 Cross 另计一个家族。

## 改判、证据与 Gate

- [v1 Table 1](https://arxiv.org/html/2401.05384v1#S1.T1)的 text-davinci-003 两个 2-shot 协议，在表内 1,319 题的交叉计数为两者均错 286、仅工具方案对 318、仅文本对 294、两者均对 421，故纯文本 715、工具路 739。净差 24 并不消除 294 个反退。两个提示协议并未冻结成仅替换工具返回值的干预，不将这些差额归因给调用本身。这里用表 1 实计分母，不采用 §4.1 概述另印的 1,391。
- [§4.2](https://arxiv.org/html/2401.05384v1#S4.SS2)明确 Mix-SC 投票使用 TIP 的候选解，Direct Select 以同类文本/工具候选为选择题；[原 Fig. 3](https://arxiv.org/html/2401.05384v1#S4.F3)的出版 SVG 实读含 COT-SC、Tool-SC、Mix-SC、Direct Select 和 IMP-TIP 两模型三切片对照。TIP 不是只能选原候选，可再推理、调用和重提答案；有同候选池基线不等同提示、调用数或计算预算。旧排除的“未见对照”应撤回，但不授等预算收益或通用选解优势。[Table 2](https://arxiv.org/html/2401.05384v1#S4.T2)列三次运行平均，gpt-3.5-turbo 的 GSM8K-H 为 Tool-Augmented 54.0、Self-Prompt 56.0、IMP-TIP 65.2；[Table 6](https://arxiv.org/html/2401.05384v1#S5.T6)是候选含正确答案与否的联合分表（总答对 65.5%），保留有正确候选仍错、无正确候选也能答对，不把两个统计段合成一个率。未复现实验，未采实现为生产工具或安全依据。
- **Gate：通过。** 维持 `2 + 2 + 2 = 6`、标准完成；只采用同题互补错误与将候选生成、工具执行、结果核验分开比较的受限证据。唯一 Books owner `AGENT-TOOL-CALLING`。实读 [Ch78「Tool 出现不等于 Tool 对答案有贡献」](../../../../../books/part-07-agent/78-tool-calling.md#tool-出现不等于-tool-对答案有贡献)已经分 no-tool、保留调用壳与真实返回，要求逐题区分修复、无效与损害并结算费用；[结果验收正文](../../../../../books/part-07-agent/78-tool-calling.md#tool-result-之后还需要独立的-outcome-contract)另把可解析的调用返回与独立任务目标分开。维持已有覆盖，无写入必要。

日报本项证据和 Gate 可签收。日级签收前另请协调者把 §3 表后的旧总数 57 改为 58，并给 Books 单元格链接具体 Ch78 段落；本回执未改 README、Books 或共享文件。
