# 2023-06-13 Daily：New #35 定点独立复核

复核者：Codex 本会话（曾提示题摘方向，未写该项 §3/§4 或证据原稿）。

结论：**#35 的确版归属、标准证据与仅报告处置通过**，限确版公开的详细下游对照。保留作者旧仓与学位稿的范围和原文基线编号歧义；不重审前三项、不签整日。

## 归属：正文、新榜与早期痕迹

- 本窗为北京时间 2023-06-12，UTC `[2023-06-11T16:00:00Z, 2023-06-12T16:00:00Z)`。实取 [00:39:07Z 摘要回放](https://web.archive.org/web/20230612003907id_/https://arxiv.org/abs/2306.05539) 200，匹配题名、ID、`arXiv:2306.05539v1` 与 05-17 提交栏；[01:04:36Z 新榜](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new) 200，New #35 指向同 ID。[同 DOI DataCite](https://api.datacite.org/dois/10.48550/arXiv.2306.05539)为 `findable`，`registered=2023-06-12T00:47:05Z`。精确 abs 地址 05-01 至本窗末的 CDX 200 仅返回上述回放。捕获是该正文已公开的上界，不把提交栏或登记秒当作首公开时刻。
- [01-21 作者仓 README](https://raw.githubusercontent.com/srsawant34/efficient_instruction_learning/46bea6f4fe7d/README.md)已经使用同题名，链接 Tk-Instruct-3B 与 Natural Instructions，提供实验脚本而无论文链接。核 [该提交](https://api.github.com/repos/srsawant34/efficient_instruction_learning/commits/46bea6f4fe7d)的 author/committer 均为 01-21 11:20:23Z；[递归树](https://api.github.com/repos/srsawant34/efficient_instruction_learning/git/trees/46bea6f4fe7d?recursive=1)1,932 项，未截断，1,918 项在数据路径下，其余为 README、脚本、配置等，未见报告或曲线制品。实取 [06-12 01:30:48Z 的仓库快照](https://web.archive.org/web/20230612013048id_/https://github.com/srsawant34/efficient_instruction_learning) 200；和 [06-13 定版 README](https://raw.githubusercontent.com/srsawant34/efficient_instruction_learning/952c4fab5dfc/README.md)按行 diff，实质变化为追加该 arXiv 链。旧提交可读不证明 January 已对外可见，也不把实验实现写成本窗新发。
- [ASU 学位稿](https://cogintlab-asu.github.io/files/paper/2023/SwaroopMishra.pdf#page=45)实取 418 页：物理第 45 页（正文页码 3）已经概述用 25% 下游样本在单任务和多任务超过对照；物理第 402 页参考文献列同名、同作者研究。PDFKit 全文文本层检索无 70.40、68.10、73.14、74.68；这不能排除未提取图中文字。封面 05 月、答辩委员会批准 02 月，文件元数据创建 03-16、修改 05-16；[实验室站相同路径的 Git 历史](https://api.github.com/repos/cogintlab-asu/cogintlab-asu.github.io/commits?path=files%2Fpaper%2F2023%2FSwaroopMishra.pdf&per_page=20)唯一可见上传提交为 [2025-03-28 00:12:28Z](https://github.com/cogintlab-asu/cogintlab-asu.github.io/commit/5eb1112cee6db6ef8f00eab4a43a8767536eb2c0)。这些字段不证明学位稿首次公开日期，也不排除其他平台更早发布。取得带日期的学位稿公开记录仅重开概述归属；取得含同一详细对照的更早作者原件才重开本项确版增量。

## 确版差额与处置

- [§4.1 Table 2](https://arxiv.org/html/2306.05539v1#S4.T2)区分 757 个已见任务/75,700 个预适配样本和 119 个未见任务/374,745 个下游训练样本；[§3.2 Table 1](https://arxiv.org/html/2306.05539v1#S3.T1)的 5.91% 或 25.33% 分别来自每任务最多 200 或 1,000 个下游样本，不是该模型总训练样本、token 或算力。任务不够上限时取实际数量。
- [§5.2 Figure 5](https://arxiv.org/html/2306.05539v1#S5.F5)与紧接段落支持 MTL 按条件比较：约 6%／指令组 70.40；约 25%／无指令预适配的 T5-3B 下游对照 68.10；约 25%／指令组 73.14；指令组全样本 74.68。Figure 1 的全样本监督参考 70.99 是另一配置，70.40 不等于超过 70.99，也没有证明统计等效。§3.2.2 将 25.33% 写作 MTL Baseline 1，与 §4.2.2 和 §5.2 的编号相反；采用后者明示的训练条件与档位，不用 Baseline 序号串表。6% 对 25% 同时改变样本档和训练路径；25% 同档也改变了预适配及下游是否带指令，不能把全部差距归于单个组件。
- [Table 5](https://arxiv.org/html/2306.05539v1#S5.T5)是基线的分类别值，[Figure 6](https://arxiv.org/html/2306.05539v1#S5.F6)是指令组的分类别曲线；标题生成从 1,000 到全样本有回退，问句改写相对基线的反退来自 §5.2–5.3 的另一个比较，不是 Figure 6 同一缩放反例。保留这两种反证，但不复用文中彼此口径不同的跌幅百分数。仅报告符合 [TRAIN-SFT / Ch29 现有论点](../../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效)：样本预算要结合基座已有能力和任务回归；本实验不支持固定阈值或 Books 修改。
