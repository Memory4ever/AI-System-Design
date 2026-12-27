# 2023-05-21 日报发现与复核停点

## arXiv 公开窗口

- 日报 05-21，仅北京 05-20；UTC `2023-05-19T16:00:00Z`（含）至 `2023-05-20T16:00:00Z`（不含）。[历史版公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)的纽约 20:00 公告为星期日到星期四；北京星期六窗口内没有常规批次。2023 假日原档未列 05-20 特例。
- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230519&to=20230520&filter=statuscode%3A200&output=json&fl=timestamp,digest)定位两份本窗实体：[03:19:44 UTC](https://web.archive.org/web/20230520031944id_/https://arxiv.org/list/cs/new)、[15:55:15 UTC](https://web.archive.org/web/20230520155515id_/https://arxiv.org/list/cs/new)。各 `#dlpage` 均明示 `announced Fri, 19 May 23`，New/Cross/Replace 三分段皆标相同日期，页脚 `651: 1-651`、每页 2000。解析两份 651 个唯一号，顺序完全相同。原回复 SHA-256 依次为 `eae916481ad26cad9ff39081eba7d5505393669e8ea9b889e813cd6309656c5d`、`deb1d922372a9c79a1c4682cafdfda5643ac20930fc5b48011104eb424eaeaa1`，资源模板字节差不等同条目差。
- 主题限定于 CL/LG/DC/AI 的语言模型、训练与推理、Agent/上下文，CV/RO 的通用多模态/生成与动作，AR/PL/OS/PF 的模型计算、运行与调度，IR/MA 的检索增强与分工；无本窗榜批次，因此未拿旧榜题摘做 05-20 初筛。禁止把扫描日期、提交日期或 metadata 注册当论文公告。
- 旁证：实读协调缓存的 [DataCite 日期查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-19T16%3A00%3A00Z%20TO%202023-05-20T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 记录（`registered_beijing_day=2023-05-20`，`fetched_at=2026-12-25T09:16:58.219760+08:00`），同窗 `total=0`、`data=[]`，第 1 页结束。它不证明没有非常规、无注册或延迟登记事件；常规休榜以公告档为准。

## 首批校准

- **拟排除，主协调者抽查**：[Making ML models differentially private: Best practices and open challenges](https://research.google/blog/making-ml-models-differentially-private-best-practices-and-open-challenges/)。窗口内博客事件的 Atom `published=2023-05-19T09:59:00.002-07:00`（北京 05-20 00:59:00.002），`totalResults=1`，无后续页。从 Blog 正文读到作者明确定位为早期 [2303.00654v1](https://arxiv.org/abs/2303.00654v1) 综述的导读，按数据、训练和推理区分保护对象，强调单位、预算和报告协议；没有新对照结果或可独立归因的新机制，不将综述重算成当窗新论文。原论文 03-01 提交只用于确认它是不同的前序材料，不拿它声称公开日。
- **日期排除样本**：[OpenAI iOS 发布](https://openai.com/index/introducing-the-chatgpt-app-for-ios)的官方 RSS `Thu, 18 May 2023 07:00:00 GMT`；[Anthropic 目录](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research) 05-24 的两个新条目及下邻 05-04 都不在本窗。分别抽查 feed 界标、旧榜 dateline 及 Atom 时区，不据此声称未取得的机构目录已全看。

## 机构待恢复点

- [Google Publications 壳](https://web.archive.org/web/20230521225609id_/https://research.google/pubs/)指向[当时 JSON](https://research.google/static/data/publications-5e68ed40932c3b354ff91572e417b76c02b1311baf33c67cd1abf07175919510.json)，现站 404；直接回放 [05-20 07:55:45 实体](https://web.archive.org/web/20230520075545id_/https://research.google/static/data/publications-5e68ed40932c3b354ff91572e417b76c02b1311baf33c67cd1abf07175919510.json)取得 20,171,424 字节合法 JSON。`publications` 共 14,951 项，225 项 `year=2023`，没有日字段，225 项的 BibTeX 均无 `date` 或 `month`；抽取 LLM、Transformer、多模态、基础模型标题，见会议年度或 `to appear`，均不能支持 05-20 日级归属。没有把 225 项转成逐篇审阅队列。DeepMind [新闻页 11](https://deepmind.google/blog/page/11/)和[页 12](https://deepmind.google/blog/page/12/)横跨后续与更早月份，新闻排序和出版目录不是同一集合。只接受具日可核的同厂原文或日级历史目录作为重开依据。
- 其他官方有界入口列于日报 §2。`THUDM/ChatGLM-6B`、`PaddlePaddle/ERNIE` 精确日窗响应为 GitHub 空数组，不能证明机构零发布。只把站点真有带确定窗内日期的模型、训练、推理或 Agent 技术原文作为恢复证据。对月级线索不指定某天。

作者交接：初筛完成到已读切片，无候选发起 PRE。DataCite 日补检完成、Google JSON 已恢复但日期粒度不足；整日处置见[非作者复核](FINAL_INDEPENDENT.md)。
