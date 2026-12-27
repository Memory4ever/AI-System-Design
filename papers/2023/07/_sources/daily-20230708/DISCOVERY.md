# 2023-07-08 Daily 原始来源与恢复点

仅目标自然日北京 2023-07-07，UTC `[2023-07-06T16:00:00Z, 2023-07-07T16:00:00Z)`；对应 [日报](../../08/README.md)。

## 公告原件

- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230706160000&to=20230707155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=240) 返回 48 条、10 种 archive digest，首末为 `20230706160110`、`20230707041818`，未到上限。
- [起点](https://web.archive.org/web/20230706160110id_/https://arxiv.org/list/cs/new) 与[换榜前实取](https://web.archive.org/web/20230707002950id_/https://arxiv.org/list/cs/new)是 Thu 6 Jul：499 / 68 / 291；顺序 ID 的 SHA-256 前 16 位 `a409167f7b5d23a7` / `e2c8b72f85977563` / `ac90c19c85b8c281`。
- [第一次实取本日榜](https://web.archive.org/web/20230707011006id_/https://arxiv.org/list/cs/new) 与[最晚本窗存档](https://web.archive.org/web/20230707041818id_/https://arxiv.org/list/cs/new)均为 Fri 7 Jul：第 1–260 / 261–296 / 297–484 位。逐组按 `dt` 内 `itemN` 匹配 `/abs/ID`，有序逐行拼接，不把导航的重复链接计数；前 16 位 `dbfad424c9a5d2a4` / `53d79bdfe326f313` / `8923d294c8202079`。
- [DataCite 最小查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-06T16%3A00%3A00.000Z+TO+2023-07-07T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) 705 条为该 UTC 区间的首次 DOI 登记数，不是 CS 榜规模或实际首发时间，不和宽榜相加。所有纳入日期优先按确榜与项目原件，未使用 Catchup。

## 主题初筛停点

按 `cs.CL/LG/DC/AI` 加 `CV/RO/AR/PL/OS/PF/IR/MA`，结合 language/foundation model、attention/context、prompt、agent、retrieval、multimodal、inference、GPU、quantization/Pareto、调度与编译边界，有界浏览 New/Cross/Replace 中与主线重合的题名。明显领域预测/数据集应用不扩池；歧义看完整摘要后决定。首批打开确认 #8/#44/#60/#252/#254 的完整摘要、关键方法、相应对照与反例，待独立校准。

首批外的 #90/#91/#103/#121/#148/#191/#205/#206/#239/#245/#250 已按题摘和必要证据写入正文。具名修订的确版结果见下。不对 484 条一律逐项审阅。普通范围例：#24 商品需求预测、#209 画作真伪鉴定和 #238 金融多订单执行均不因用 Transformer/多智能体进入模型训练或系统链，见[相应独立抽检](INDEPENDENT_REVIEW.md#窗口与题名排除)。

## 确版尾检

依据 Fri 7 Jul 公告 Replace 的 9 个登记主题线索，实取两确版共 18 份 PDF，去印刷头、断行后对齐文本分段，并回看影响采用的表、结论或正文位置；不把版式 token 差分当证据。

| 事件 | 处置 |
| --- | --- |
| #324 `2205.10176` v1→v2、#350 `2211.02499` v1→v2、#362 `2212.09811` v1→v2 | 新增双区可达工作点、语音累计滞后、MoE 裁剪后的输出长度分组，均见[日报 §4](../../08/README.md#4-证据与知识整合)，不重收旧方法或原已存在的数字。#362 后继 v3 的提交位于本窗现存 Replace 原榜最新实取之后，不倒用。 |
| #342 [AS-ViT v1](https://arxiv.org/pdf/2209.13802v1#page=6)→[v2](https://arxiv.org/pdf/2209.13802v2#page=5) | 旧 Table 4 与新 Table 1 均有 DeiT-S 79.8/770/6.16、AS-DeiT-S 79.6/1192/6.56；同卡 batch 64 吞吐和单图延迟反向的结论未变；大分辨率和插入位置已在旧表。新版并表补缺测行与说明，不重收稀疏调度。 |
| #349 [DiffusionDB v3](https://arxiv.org/pdf/2210.14896v3)→[v4](https://arxiv.org/pdf/2210.14896v4) | 17 页对照只取普通数据条数、表、可视化角色及限制边界，机构附属、库名、断行和图说明排版变化，不增加生成训练或数据使用约束；无差异支持另立候选，不扩大到敏感材料。 |
| #408 [Distill or Annotate? v2](https://arxiv.org/pdf/2305.01645v2#page=17)→[v3](https://arxiv.org/html/2305.01645v3#A6.T11) | 低数据起点的 Table 11 已有 WLP 的 49.5/54 GPU 小时与 22k 样本、生成 MultiPIT 的 41.4/54 小时与 59k 样本；两版本相同。预训练通用蒸馏当公共制品计零增量成本的假设与 Table 10 也早已存在；v3 说明、引文及位置移动不产生新预算曲线。 |
| #436 [Transformers as Statisticians v1](https://arxiv.org/pdf/2306.04637v1#page=1)→[v2](https://arxiv.org/pdf/2306.04637v2#page=1) | 两份 93 页，主要可见变动是首页实验代码入口及日期，重排段与原定理和实验预算不变。现行仓库可以访问，不凭链接推有新的执行、环境或经复现实验，不重收原论文。 |
| #455 [Calibration v1](https://arxiv.org/pdf/2306.16564v1)→[v2](https://arxiv.org/pdf/2306.16564v2) | 两份 18 页归一正文差在题名及页眉：“Error Correction”缩为“Hallucination Detection”。只作为读法约束，不把题名改动说明有纠错能力或新实证。 |
| #484 [v1](https://arxiv.org/pdf/2307.02472v1)→[v2](https://arxiv.org/pdf/2307.02472v2) | 18 页正文及表格提取词序同值，未见机制、工作点或中心约束变动；不再审同正文，不代作者制品或所有二进制附件的核验。 |

## 机构原件

- 当窗精确 CDX（60 条上限；目标同一 UTC 日界）查询的旧入口包括 `openai.com/research/`、Anthropic Research/News、DeepMind Publications、FAIR Research 与两代 Publications、Qwen 首页、DeepSeek 根、Moonshot 博客、Z.ai Research、ERNIE 中文技术博客、MiniMax 英文博客。只有 [Google 原版 Publications 壳](https://web.archive.org/web/20230706195727id_/https://research.google/pubs/)存在 HTTP 200 回放；解析壳内精确路径实际跳转到[同窗 01:49:27Z 的原始 JSON](https://web.archive.org/web/20230707014927id_/https://research.google/static/data/publications-243d17e80d1366dfe061cf6ffd7d91f7df05ae13fae06f8f3301ba4b157ecbb0.json)。其 15,017 张卡仅有 `year` 字段，不能据年份裁切首公开日。空查询只是该键未存，不能移除具名线索或判站点零内容。
- OpenAI RSS 解析可见 1,481 条，07-07 唯一 Viable 是客户使用案例，未见新增模型、训练或系统机制。Google 博文同日推介 CodeVQA，所链 arXiv 原文于六月已经公开；取同核心图与数字确认后不重报。Anthropic 官方 Claude 2 和 Meta CM3Leon 日期为明确窗外，不能补进本日。
- 另恢复 [FAIR 旧根精确 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2F&from=20230706160000&to=20230707155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=60) 八次、未到上限。实取 `20230706183443 / 06221332 / 07000330 / 07032804 / 07042014` 的五页，按含 publications 或 /blog/ 的 href 去重排序均为 13 链接、SHA-256 前 12 位 `0faaef88536c`；其余 `07032039 / 07040057 / 07054744` 返回页面壳、无同类链接。按[最初可读根](https://web.archive.org/web/20230706183443id_/https://research.facebook.com/)的卡片定点复核三个可能相关家族：[Pose-Guided Diffusion](https://arxiv.org/abs/2303.17598v1)与 [CVPR](https://openaccess.thecvf.com/content/CVPR2023/papers/Tseng_Consistent_View_Synthesis_With_Pose-Guided_Diffusion_Models_CVPR_2023_paper.pdf)、[PAIR 的早期作者说明](https://ai.meta.com/blog/building-systems-to-reason-securely-over-private-data/)及 [Fast Point Cloud Generation](https://arxiv.org/abs/2212.01747v1)均已有较早正文。PAIR 的不同成稿按[出版记录](https://aclanthology.org/2023.tacl-1.51/)另判事件，旧首页出现同题不能作为其公开日期。其余卡片只涉及专用动画、硬盘行业、广告及植被测量，不展开。只关闭首页公开条目排重；恢复带日锚的旧 Publications 或有实际机制差异的新事件才重开。
- [ChatGLM2-6B 官方提交接口](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z&per_page=100)实取两条：[9e18d61](https://github.com/zai-org/ChatGLM2-6B/commit/9e18d611fc58885ddbb70c8d5dc4df22453dbf10)为 Streamlit 依赖与 web demo 状态，[aa525ab](https://github.com/zai-org/ChatGLM2-6B/commit/aa525abab1e9817bd20c5b2b2af43a9fcd7d27b1)加教程链接。这两个提交均未新增模型或运行机制；提交时间不是公开 release，不能补足旧 Research 当窗索引。
- Seed 以 `x-tt-locale: US` 查 [2023 官方论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以及[技术博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)，分别 11/0 条，均 `has_more=false`、空 token。论文 `ArticleMeta.PublishDate` 按北京日取相邻 06-13 与 08-28，两者之间无可见卡片。只查当前回填目录；需当窗旧版目录或具名官方原件才补历史首发判定。
- ERNIE 按同一窗口查 [develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z) / [release/v1.5](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=release%2Fv1.5&since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z) 均为空；[当前 releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)唯一 ERNIE 4.5 条目日期 2025-06-30。只关闭实际检查的两分支和发布页；缺日期可定位的旧技术公告。
- 官方作者仓的默认分支日期过滤：[Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z&per_page=100)、[DeepSeek-Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z&per_page=100)、[Kimi-K2](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z&per_page=100)、[MiniMax-01](https://api.github.com/repos/MiniMax-AI/MiniMax-01/commits?since=2023-07-06T16%3A00%3A00Z&until=2023-07-07T15%3A59%3A59Z&per_page=100)均返回空数组，非访问错误。当前仓未命中只关闭四个点检入口；须恢复同期具日技术目录、具名的公开发布或明确版本原件才重开对应源。
