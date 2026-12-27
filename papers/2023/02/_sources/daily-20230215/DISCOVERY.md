# 2023-02-15 日报：本窗 arXiv 恢复与准入提案

唯一来源日：北京时间 2023-02-14，UTC `[2023-02-13T16:00:00Z, 2023-02-14T16:00:00Z)`。不跨日移动候选，不用 Catchup；Hunyuan 保持暂停未访问。本文件是作者提案，不是独立回执。

## 实物边界及精确 DOI 联合日期

- [UTC 精确窗 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230213160000&to=20230214155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Clength&limit=140) 只有 `20230213210638`，[实际原件](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new)明写 `announced Mon, 13 Feb 23`：虽抓取于本窗，本榜公告属于前窗。相邻扩展到 `20230216020000` 的总 CS、原 `skip=0&show=2000`、CL、LG、CV、AI、DC 各原路 CDX 为 `[]`；截至当日及次日的 Availability 仍给旧件或超时，无可证 02-14 页头。不得以登记名单冒充实际 New/Cross/Replace 榜。
- [DataCite 精确 UTC 登记窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-13T16%3A00%3A00Z+TO+2023-02-14T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 实得两页 1,000/163，记录集中在 02-14 02Z 小时；对相关方向做有界标题线索加精确 v1 题摘，宽登记池不做逐一审查。按[历史官方时序及 ID 发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，以下受理自上期周五截止后至周一截止前的稿件，最早例行可公开 `2023-02-14T01:00Z`（美东周一 20:00／北京周二 09:00）；准确的 v1 对应 DOI 由 `arxiv.content` 以 `findable` 登记，registration 作为上界。两界均为 02-14 北京日期，才作该 arXiv v1 的公开日推断。两界不是精确公布时分，不证明全网首发，不为超出该收件批次的具名稿自动外推。
- 原件在 `/tmp/asd-20230215/{arxiv-cdx.json,arxiv-*-availability.json,datacite-all.json,datacite-p2.json,*-v1.abs}`。无法覆盖整份 Replace 或不循此登记解释的稿件：需实际同期榜、带日期的公告或具名可归档修订原件，定点重开相应子范围。登记池有命中，不能把原榜缺少写成零。

## 拟进入的具名机制

收件为官方 v1 版本历史、上界为同一精确 DOI 的 `registered`，均 UTC 2023 年 2 月；完整题摘已读，进入证据前待非作者校准。后续会独立考察作者已公开的早稿/项目，明确两种事件。

| 版本 | v1 收件 → DOI 登记上界 | 准入增量与限制 |
| --- | --- | --- |
| [2302.05507v1](https://arxiv.org/abs/2302.05507v1) | 10 20:50:58 → 14 02:12:13 | 文字交互的稀疏回报可用可达目标倾斜与未来观察辅助目标；核其相对传统 return-to-go 与去观察模型的普通游戏对照。 |
| [2302.05527v1](https://arxiv.org/abs/2302.05527v1) | 10 22:12:05 → 14 02:12:42 | 将生成代码放回上下文的软评价是否比 token 重叠更贴近普通功能正确性与偏好；指标不能代替单测，HF 模型/包的更早工件另去重。 |
| [2302.05578v1](https://arxiv.org/abs/2302.05578v1) | 11 02:43:34 → 14 02:13:56 | 检索更多证据可使归因率上升但语句流畅性下降，核同模型 top-1/top-k 反侧和人评代理，不把两指标混成一个质量。 |
| [2302.05698v1](https://arxiv.org/abs/2302.05698v1) | 11 14:02:08 → 14 02:16:56 | 示例不必独立按近邻得分；DPP 对相关性和集合互补性建模，用模型偏好的监督学习选择器，核固定示例数与推断开销。 |
| [2302.05737v1](https://arxiv.org/abs/2302.05737v1) | 11 16:26:57 → 14 02:17:54 | 离散扩散等价的采样重参数化将生成口径与训练/解码选择分开，核等价前提与哪些改动仅是经验选择。 |
| [2302.05917v1](https://arxiv.org/abs/2302.05917v1) | 12 13:51:36 → 14 02:22:20 | 对码序列赋分布，由确定性 decoder 传输拟合数据分布；核码本占用与重构/生成的比较，不把较多使用的码等同更语义化。 |
| [2302.05936v1](https://arxiv.org/abs/2302.05936v1) | 12 15:18:14 → 14 02:22:47 | 累积已见任务分数不能覆盖新域；在 few-shot continual setting 分离类/域增量与未见域，核 adapter 专门化与新域对比协议。 |
| [2302.05996v1](https://arxiv.org/abs/2302.05996v1) | 12 20:45:07 → 14 02:24:16 | 子字节 dot 进向量单元，重缩放交标量核；比较层级能效与完整Conv2d/模型执行，不把单 lane 数字当通用推理吞吐。 |
| [2302.06232v1](https://arxiv.org/abs/2302.06232v1) | 13 10:11:05 → 14 02:30:13 | 把对比学习更新解释为加权跨模态协方差的谱结构，区分错配与未配对；只采用原文模型假设下的可辨识条件和独立实验。 |
| [2302.06461v1](https://arxiv.org/abs/2302.06461v1) | 13 15:41:20 → 14 02:35:48 | 更换权重非线性须同时看归一化和 slot 数；核所谓等价的统计条件、长文件翻译差分和训练开销，不声称 ReLU 一般替代 Softmax。 |
| [2302.06600v1](https://arxiv.org/abs/2302.06600v1) | 13 18:55:52 → 14 02:39:09 | 已微调后少量参数移植可保留受测能力，与先验 PEFT 训练不是同一问题；核占比与保留分母、叠加任务的边界。 |

## 分层排除与具体待核

- 早实现/新论文须分开：[ControlNet 作者工件历史](https://huggingface.co/lllyasviel/ControlNet/commits/main) 02-08 已有模型版本；实取 [02-11 精确作者卡](https://huggingface.co/lllyasviel/ControlNet/raw/703a9194e2224a498d610a8384aa7edbb6dc24e3/README.md)，已说明 SD1.5 与 Canny、深度等多类条件权重，只有工件清单，没有论文中的对照。[作者 README](https://github.com/lllyasviel/ControlNet#features--news)另记 02-11 内存模式和 02-12 迁移。早期 GitHub 提交 API 本次被拒（403），不规避也不当作无同期材料。[2302.05543v1](https://arxiv.org/abs/2302.05543v1) 的收件/登记为 10 23:12:37 → 14 02:13:05，只支持本窗论文事件。可送独立校准的增量是 [v1 §4.3](https://arxiv.org/html/2302.05543v1#S4.SS3) Fig. 20–22 首见的具名定性对照及 [Fig. 27](https://arxiv.org/html/2302.05543v1#Sx1.F27) 保留前半迭代、后半改回普通 SD 可能不再遵循原输入形状的反侧；不作定量验证、不把原机制或早期公开模型写为本窗首发，不从 HF 卡缺内容外推全网最早。具名早文若有同一比较，只重新核该比较。
- CodeBERTScore 的 [NeuLab 历史模型](https://huggingface.co/neulab/codebert-java/commits/main)有 2022-09-26 记录，而作者 [PyPI 发行原始记录](https://pypi.org/pypi/code-bert-score/json)最早可见的是 0.4.0 于 2023-04-28 12:51:30.027735Z；早底模和后工具包都不是本窗事件，既不能去重此前未知的具体度量，也不证明它此前从未公开。只就对应 [v1](https://arxiv.org/abs/2302.05527v1) 的上下文评分与普通功能对照请独立校准。
- 确版准备：上述 11 个拟入 v1 已分别取得 10 份 exact HTML 和 [离散扩散 reparameterization exact-v1 PDF](https://arxiv.org/pdf/2302.05737v1)（其 exact HTML 404），保存于 `/tmp/asd-20230215`。仅确认版本原件准备，等首批准入后逐项审阅，不把缓存当证据完成。
- 收件下界跨日：[2302.06463v1](https://arxiv.org/abs/2302.06463v1) 早至 01-29 14:29:45 收件、02-14 02:35:51 登记。不能套同批周一截止的最早界。[庆应公开原件](https://www.keio.ac.jp/en/press-release/20240219-2/)指明加入 CNN、报告 818–4094 TOPS/W 的相关公开成果是 ISSCC 2024，不是本窗早稿或公告；不将后版测试回填。仍需官方精确日公告、该论文同期发号公开证据或带原发时间的同版原件才重开，不从单个登记点采用。
- 窄任务边界：[2302.06198v1](https://arxiv.org/abs/2302.06198v1) 完整摘要是少样本模板分类下细粒标签区分的学习变换，不是无需训练的通用 ICL 校准；[2302.05905v1](https://arxiv.org/abs/2302.05905v1) 找到的增量是单序列运动编排与编辑应用，不能替代动作条件 world model。前者若原件给出能推翻现有 label-space 选择的重要受控证据，才重新判断；不按关键词包收。
- 机构可见切片：Google Blog Atom 本窗 `totalResults=0`；Meta Newsroom 一条 02-13 16:36:26Z 的经营高管变动，非研究机制；FAIR 同期 02-14 07:16:30Z 实物十张卡片，卷会标签不能作首发。Seed 年度四类型都为 `total=0 / has_more=false`，只限当前回填。GLM 与 ERNIE 默认分支原请求均 403，不充零不规避。Google Pubs/DeepMind 最近 02-06/02-16，不能替同期目录；其余精确恢复状态在日报来源表补齐。
