# 2024-02-06 Daily：作者首批准入交接

本对话独占 02-06 作者文件。来源窗是北京时间 2024-02-05（UTC 02-04 16:00 至 02-05 16:00 前）。只请求非作者校准下列四项及代表排除；不代正式证据审阅、Books PRE 或日级终验。

## 日期与来源口径

复验[官榜回放](https://web.archive.org/web/20240205020241id_/https://arxiv.org/list/cs/new)的当日保全原件 `/private/tmp/asd240102-boards/20240205-20240205020241.html`：SHA-256 `528ea8a3d508134fdc68107b8ca42ca6807e604a75e98e85c57ac287baf69016`；三栏内页日期均为 02-05，371 New／50 Cross／253 Replace，674 个不同 ID，首尾均为 1–674，末项 `2402.00863`。四项均读完整原榜题摘并核 arXiv 确版。提交时钟与快照访问不冒作公告实发时间；按同日原榜约束 arXiv 公告，另核更早的论文／制品事件。

| 主题／确版 | 作者拟议与独立校准点 |
| --- | --- |
| N80 [Repeat After Me v1](https://arxiv.org/abs/2402.01032v1)，v1 UTC 02-01 21:44:11 | **拟准入，深入，Ch22。** [同作者研究发布](https://kempnerinstitute.harvard.edu/research/deeper-learning/repeat-after-me-transformers-are-better-than-state-space-models-at-copying/)标 02-05，未见更早同核心公开正文。固定有限状态在均匀随机输入的整串无损复制有信息上界；[v1 §2](https://arxiv.org/html/2402.01032v1#S2)中注意力构造有历史读取能力，不能推出每个注意力模型实测更好、任意检索或所有 SSM 一般失效。正式证据分开证明、合成实验与不同规模/训练人口的预训练模型对比。 |
| N82 [Getting the Most out of Your Tokenizer v1](https://arxiv.org/abs/2402.01035v1)，UTC 02-01 21:49:34 | **拟准入，深入，Ch11。** 原榜身份与提交史吻合，[ICML 2024 条目](https://proceedings.mlr.press/v235/dagan24a.html)不替 v1 或本窗公告。[v1 §3](https://arxiv.org/html/2402.01035v1#S3)对照预切分、词表和训练语料，压缩更短不等 HumanEval/MBPP 更好；变 tokenizer 的适应成本须与固定 tokenizer 另验。“50B”是实验模型、语料和策略的观测而非通用门槛，不能用 Meta 署名或后续版本增量代本项证据。 |
| N153 [Efficient Prompt Caching v1](https://arxiv.org/abs/2402.01173v1)，UTC 02-02 06:34:11 | **撤销首发建议，拟作为重要评价修订深入校准，Ch76。** [2023-12-16 Workshop 目录](https://mlforsystems.org/neurips2023/accepted_papers.html)列同三作者，[旧论文 §3、§4、结论](https://mlforsystems.org/assets/papers/neurips2023/paper40.pdf)已有单轮答案等价蒸馏、有限样本论证、0.85→0.92；旧结论把缓存模拟留给未来。只提议采用 v1 [§4.1–4.3](https://arxiv.org/html/2402.01173v1#S4)的难样本构造，以及新 prompt-stream 缓存模拟表 1；0.51→0.81 是按基线相似度选择交错标签的数据，不是旧结果退化、更不能跨设置作可比提升。与历史上的 caching/multiplexing 机制不混同；没有实际服务、授权或生产 SLO 结论。 |
| N369 [TravelPlanner v1](https://arxiv.org/abs/2402.01622v1)，UTC 02-02 18:39:51 | **拟准入有条件，论文公开边界请一并校准，Ch79。** [02-02 16:13:01 UTC 固定 README](https://github.com/OSU-NLP-Group/TravelPlanner/blob/4d668f33431aaae688b9a6162561f464b8356f70/README.md)已有 benchmark、数据与工具，未给论文链接。原榜提供本窗 v1 正文；OpenReview 的论坛验证门仍在，历史快照索引近点仅为 2024-09-13，不能据此证明没有早期会议稿或把 artifact 日期移给论文。若准入仅收论文 [§5](https://arxiv.org/html/2402.01622v1#S5)的两种信息可用条件与联合约束失败，不报旧资产首发、不采自动对外执行。若非作者发现早于原榜的同核心正文，按实质差分回判，不挪候选日期。 |

## 代表排除

- 已重读 N73、N133、N245 完整原榜摘要。N73 提供 550 例、10 个 HR 域和低人力注释的领域数据制备，暂无分离增量证明可泛化为通用执行接口；N133 确有四角色对话动作生成选择及反馈，不仅是单次 prompting，但主要是模拟用户与直接模型基线，尚未隔离能独立改变通用系统取舍的结论；N245 分类与对比为既有持续训练与适配路线的综述。
- N248 仅保留原榜身份与安全排除，不查实现或可操作内容。N362 [Nomic 02-01 发布](https://www.nomic.ai/news/nomic-embed-text-v1)同时公开同核心正文；当窗 arXiv 归档不重记。上述范围判断供独立抽检，不将余榜列为已审。

请独立先校准四项的准入、早稿/制品边界及排除；作者继续机构、New/Cross 主题补查和 Replace 定点差分，不待首批结果。
