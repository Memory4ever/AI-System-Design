# 2024-05-01 Daily 来源记录

窗口为北京时间 2024-04-30，对应 UTC 2024-04-29T16:00:00 至 04-30T16:00:00 前。本记录用于恢复和复核；正文状态以[日报](../../01/README.md)为准。

## arXiv 原榜与初筛

- [同期公告及节假日规则](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md#announcement-schedule)显示纽约星期一 20:00 EDT 对应北京时间星期二 08:00。用快照中的页内公告日期确定批次，不使用快照时刻替代实际发布时刻。
- [05:07:10Z 原榜](https://web.archive.org/web/20240430050710id_/https://arxiv.org/list/cs/new)与[13:34:22Z 原榜](https://web.archive.org/web/20240430133422id_/https://arxiv.org/list/cs/new)正文 SHA-256 均为 `16333de442c6aea4ccf54ddb4812e2de3b777db7743a0d81b0db47d700fe3df5`。三个部分均明确为 Tue, 30 Apr 24，从 #1 至 #1174 单页结束，634 New、70 Cross、470 Replacement，按 arXiv ID 共 1174 个宽表身份。
- DataCite 按 `arxiv.content` 和 `registered` 北京时间自然日取样，`meta.total=1352`，包含各学科，取首 10 条辅助核对；OAI 04-30 时间戳指元数据修改，和 DOI 一样不代替 Replacement 或历史原榜。
- 主题使用 cs.CL/LG/DC/AI 与 CV/RO、AR/PL、OS/PF、IR/MA 交叉核对。学习和表示查分词、数据、优化、预训/微调、偏好、稀疏、压缩与遗忘；运行时查 KV、草稿、批量、编译、GPU/通信及调度；多模态查长上下文、冻结模块、生成和状态转移；Agent 与评估查工具交接、规划、检索、泄漏与评审偏差，并单独查修订、撤回和纠错信号。两轮题摘文本查询保留较宽的 179 New、16 Cross、36 Replacement 线索，再按主线读歧义项完整题摘；各分部同时浏览相关标题补漏。宽表和检索命中均不等于入选。
- 独立首批校准 `/root/week_acceptance`。N111、N238、N329、N366、N577、N583、N589、N626 的机制或证据差额准入。N238 在方法精读后更正为保留 K 后按分数运回实际 V 行，未把初筛中的重算猜测记作原证。抽检 N323 角色扮演综述、N247 单语言拼写应用、C659 胸片专域、N220 超出范围，均无采用。

## 有具体区分理由的未采用项

| 事件 | 原证或停点 | 判断 |
| --- | --- | --- |
| N247 Nepali 拼写 | [原榜 §247](https://web.archive.org/web/20240430050710id_/https://arxiv.org/list/cs/new#item247) | 现成的 noisy-channel/语言工具用于单一语种拼写，没有一般模型或 tokenizer 机制的独立对照。 |
| N220、N323、C659 | 原榜标题、范围和完整题摘（含糊项） | 范围/暂停领域、角色扮演综述、单一胸片场景。无相关可采用差额。 |
| N463 MileBench | [04-23 官方项目固定快照](https://raw.githubusercontent.com/MileBench/milebench.github.io/c25b84ced6b61c2997d39fbc6e81bee15c601eb2/index.html)，[同期公共事件流](https://data.gharchive.org/2024-04-23-3.json.gz) PushEvent `37712636015`，04-23T03:06:53Z。 | 同原件已经公开任务分层、图数曲线、模型对照及污染分析。04-30 正文对模型输入处理补细节，无独立的主张增量。 |
| R766、R878、N479 | 原榜公开说明 | 撤回直接排除。N479 的早稿重合信号与单一营销提示应用共同排除。 |
| R819 Pre-gated MoE、R887 Vocabulary Trimming | 精确 v2/v3 与 v1/v2 | 端侧 SSD 分支和 256 expert 显存对照在旧稿已有；词表缩减的 BLOOM/LLaMA 内存表从两张合并，边界同核。 |
| R964 DeepSeekMath、R1027 CHAI、R1078 CATS、R1081 TransformerFAM | 精确前后文本，核主结果、约束及版号 | R964 作者/模板，R1027 主体无差，R1078 限定原 zero-shot 图注，R1081 本日 v2 核心相同。较晚的其它版本不倒填。 |
| R1087 RLRF、R1099 FedPFT | 精确前后必要位置 | R1087 旧方法及同一反思偏差试验，R1099 会议接收与格式，均无独立新主张。 |
| FAIR MADRID、Baidu 0329 | 官方名单、原稿、千帆 4 月日志 | FAIR 目录和 1 月早稿/5 月正式角色分开。4 月 30 日两个 API ID可用性并不证新模型训练。 |

- [R1032 原精确修订](https://arxiv.org/html/2403.10063v2)对读 [v1](https://arxiv.org/html/2403.10063v1)。Table 1 四格及 Theorem 1 后的 full-information 零阶参数改为 β∈[0,1/4] 与 \(T^{(4−β)/5}\)，原为 β∈[0,1/2] 与 \(T^{(3−β)/5}\)。这是受限 online DR-submodular regret 勘正，未见与本项目训练、推理或控制方案的直接采用链。保纠错证据，不纳入备选。
- R859 等仅以身份及大类主题核对。攻击构造不纳入；R782 与 R934/R938 只保相应公开防御指标、对照和适用限制。
- R997 的正文任务与实验保持，删除原附录示例；R999 仅加引用；R1101 仅会议标识。对读各版本必要位置后关闭。

## 当期目录与来源停止点

- [Google Research 4 月真实筛选](https://research.google/blog/2024/04/)最后可见 April 23，本窗加查 [DeepMind 目录](https://deepmind.google/research/publications/page/5/)与 News、Gemini/Vertex 发布入口，年份聚合不能覆盖日粒度。
- [FAIR 源目录](https://ai.meta.com/global_search/?page=17)与 [次日 2024-05-02 原精选](https://web.archive.org/web/20240502163116id_/https://ai.meta.com/research/)实际可读。工程 4 月归档无本日独立发布。Qwen p7 的确定近邻为 04-25 110B 与 05-11 Qwen-Max，p8 查至 01 月。Anthropic 05-01 News 快照只能作窗后对照。
- [Seed 原论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)按网站客户端语言 US，页标 0/20/40/60 为 19/18/10/0，同源自报 total 52；实际 Blog 0/20 为 2/0，对 total 31。论文最近 04-29、05-01 以及本日无可见记录。尾差额在日报 §5 继续单列。
- AWS 首发公告 CMS `postDateTime=2024-04-30T07:00:00Z`，`modifiedDate=20:08:18Z`。后到技术博客 `datePublished=2024-04-30T13:06:51-07:00`。本窗采用首发公告的三种维度与单位向量归一化披露。SDK 可选参数与复测限制以原时点为界。
- [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 日条确认为 04-30。08-10 的当期文档早于现行网站但仍晚于本窗，当前 schema 与同窗公开并非一回事。没有读取已暂停的源或身份。

## 本窗停点

主体已落盘。GitHub 本窗 UTC 2024-04-29T16:00:00Z 至 04-30T15:59:59Z，初遇 core HTTP 403，正常额度重置 2026-12-03 06:04:41 北京时间后复查完成。同一路径的八条均 HTTP 200：Llama 3、Qwen1.5、DeepSeek-Coder/MoE、Moonshot Cookbook、ChatGLM3/CogVLM 为空，Cookbook 为 16 项；ERNIE 初次同窗 HTTP 200 空响应 JSON 数组。Cookbook 核对实际提交和署名日期，仅 26e877fd 有需要本次处理的新增 profiler 界面/停止条件；其它教程目录、示例及 CUDA 安装说明不重复收。同期 [04-29 23 时档](https://data.gharchive.org/2024-04-29-23.json.gz)实取 gzip 110,755,551 字节，公开 PushEvent `37935293628` 精确到本窗分支 head。次日主支合入只在该日处理独立发布角色。

独立校准与 Ch11 独立写前、写后均已完成。正文与候选全部完成的结论需经过当前日的整日报独立复核。
