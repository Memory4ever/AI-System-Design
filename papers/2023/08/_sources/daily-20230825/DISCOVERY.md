# 2023-08-25 Daily：发现与筛选

执行时间 2026-12-16T10:43:29+08:00，只取北京时间 2023-08-24，即 UTC `[2023-08-23T16:00:00Z, 2023-08-24T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230823&to=20230825&output=json&filter=statuscode:200&fl=timestamp,digest)。该日 CS 原榜 CDX 未恢复。按十二分类与目标主题查询 DataCite，23、17、4 条，一页止，去重 38。两项候选均抽回 exact v1。

DataCite registered:[2023-08-23T16:00:00Z TO 2023-08-24T15:59:59Z]、client-id=arxiv.content 和十二类 subjects.subject；对 title / description 分别按 language model/foundation model/in-context learning/agent/retrieval augmented；diffusion model/text-to-image/vision-language/multimodal/world model；quantization/distributed training/compiler/GPU kernel/model serving 查询。page[size]=100。Diffusion LMs v1 08-23 16:01:12Z / [registered 08-24 01:33:56Z](https://api.datacite.org/dois/10.48550/arXiv.2308.12219)；Offline RLHF v1 08-23 10:41:07Z / [registered 08-24 01:29:58Z](https://api.datacite.org/dois/10.48550/arXiv.2308.12050)，最早 08-24 00:00Z，同窗上界。EVE v1 08-23 07:36:30Z / 08-24 01:28:06Z 是同窗具名线索，但继续判断统一目标与 MoE 归因；尚未定候选。

## 具名筛选及复核样本

- 拟入 Code Llama、Diffusion Language Models、Offline RLHF。排除样本 [OpenAI Scale](https://openai.com/index/openai-partners-with-scale-to-provide-support-for-enterprises-fine-tuning-models/)是同日合作与接入，没有新训练或比较协议；[Google 2211.09066](https://arxiv.org/abs/2211.09066)是较早正文，不能按同题博客重归。分子生成 2308.11890 不在现阶段主题，无需扩展到分子实验。
- Qwen-VL 日期按[作者仓发布史](https://github.com/QwenLM/Qwen-VL#news-and-updates)明确 2023.8.22；HF 两库创建/早 commit 存在不单独证明当时公开，博客 [Introducing Qwen-VL](https://qwenlm.github.io/blog/qwen-vl/)HTML datePublished 实为 2024-01-25。论文 [2308.12966](https://arxiv.org/abs/2308.12966)另行处理，不将这些日期混作 08-24 首发。08-22 报告仅提定点恢复线索，未经独立核对不挪候选日期。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。OpenAI 08-24 15:00+08:00 RSS 为 Scale 合作。Meta 现行 blog 加了明确的 2024-01-29 70B 更新，比较对象只取 2023 年 7B/13B/34B。Qwen #235 的 demo 接入另查是不是新量化语义而非前端包装；按小时过滤显示层，不能把临近的 08-25 commit 算进来。

从[报告 §5](../../25/README.md#5-缺口与下一步)继续。

## 首批独立复核与新增候选证据

- Meta [Newsroom](https://about.fb.com/news/2023/08/code-llama-ai-for-coding/)的文章时间为 2023-08-24 06:30:21 PDT，即北京时间 21:30:21；当日三种规模，FIM 只明确到 7B/13B 的基础/Instruct。长输入规格不是部署 SLO，后续 arXiv v1 的 FIM/LCFT 对照不能直接当作当日 release 数据。Diffusion LMs 与 Offline RLHF 分别校到 v1 §3/§4.2 和实验表 2–3，支持正文的回答遮蔽、采样轮数、固定样本和不同 rollout 支出；Books 决定及范围见 §3–§6。Scale 公告为合作接入，Google 所链 arXiv 为旧来源。
- [Qwen #235](https://github.com/QwenLM/Qwen/pull/235.patch)的 Web Demo 由原模型加载改为按开关选择 AutoGPTQ 的现成产物，保留常规模型分支。合入切片另外两条是项目介绍/文档；没有新的权重量化步骤、速度对照或流式解码机制，不入选。
- llama.cpp [#2763](https://github.com/ggml-org/llama.cpp/commit/d67777c20.patch)的 Metal 取行/矩阵向量/矩阵乘法多路 dispatch 已列新作者候选。[#2756](https://github.com/ggml-org/llama.cpp/commit/6e91a1b07.patch)是已有 grammar 的 Unicode 正确性修正，不是新语法表达能力。[#2768](https://github.com/ggml-org/llama.cpp/commit/fea95c682.patch)调整 converter 和 48 层/34B 型号识别，不证明各变体都能 fill-in-the-middle；不与同日模型首发重复计贡献。[#2717](https://github.com/ggml-org/llama.cpp/commit/cf658adc8.patch)不是单独 converter：新增 Falcon GGUF 装载和计算图，Metal 有 NeoX RoPE 路径而 CUDA 同处仍有 TODO，须做具名变体与发布复核，不能按 PR 标题签全后端。#2707 不属本文；#2769 的 18:04:05Z、#2757 的 16:27:25Z 均在本窗右端之后，本次未改其报告归属。

## 新增确版与来源续查

- 四个 v1 均在 08-23 UTC 前一批截点之后、本批 18:00Z 之前的窗口，按时刻表早界为 08-24 00:00Z。逐篇投稿时钟及确版：[EVE](https://arxiv.org/abs/2308.11971v1) 07:36:30Z、[L2 Init](https://arxiv.org/abs/2308.11958v1) 06:57:05Z、[InstructionGPT-4](https://arxiv.org/abs/2308.12067v1) 11:27:30Z、[LAMP](https://arxiv.org/abs/2308.12270v1) 17:37:51Z。根 DOI 有效登记分别为 [01:28:06](https://api.datacite.org/dois/10.48550/arXiv.2308.11971)、[01:27:48](https://api.datacite.org/dois/10.48550/arXiv.2308.11958)、[01:30:21](https://api.datacite.org/dois/10.48550/arXiv.2308.12067)、[01:35:07Z](https://api.datacite.org/dois/10.48550/arXiv.2308.12270)，都在 08-24 BJT。只签具名 v1 的区间，不指望 DAO 或标题索引提供版更。逐项证据和负侧已落 §4。
- [#2717 合入](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2717) 08-23 20:08:05Z，固定 [master-cf658ad 发行记录](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-cf658ad) 的 `target_commitish=cf658adc832badaaa2ca119fe86070e5a830f8f6`、`published_at=2023-08-23T20:46:14Z`。两者均为北京时间 08-24，分别认静态合并和公开发行。#2763 的按 SHA 猜测标签 `master-d67777c` 为 404，不声称证明无包；同 SHA check-runs 当前为空也不作历史回归记录。[#2750](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2750) 08-24 09:26:01Z、[#2685](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2685) 08-23 19:33:06Z、[#2732](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2732) 08-24 13:58:02Z，均在本窗；不重复建立同仓材料家族。
- [历史精确索引](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20230823&to=20230825&filter=statuscode%3A200&output=json)同条件定点更换 `www.moonshot.cn/`、`platform.kimi.com/blog`、`www.deepseek.com/`、`www.zhipuai.cn/zh/research`、`www.minimax.io/blog`、`ernie.baidu.com/blog/zh/`、Google Publications，七条各 HTTP 200 空数组，未恢复任何同期原件，不能用于判零。Anthropic 升序研究第 1、2 页可取 HTTP 200，接下来按实际带日列表夹窗核，不用网页成功响应代内容。此轮未查暂停来源。

## 机构日期与原榜缺段实证

- Anthropic [Research 升序](https://www.anthropic.com/research?sort=oldest)实读页面渲染的 `Oldest` 结果。首批 24 条，末两条是 08-08 的 [Tracing model outputs to the training data](https://www.anthropic.com/research/influence-functions) 与 [Studying large language model generalization with influence functions](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)。点击 `See more` 后 48 条，新增第一条是 10-04 的 [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems)，该批末条已至 2024-10-01；08-24 不在这两个相邻日期之间的实际返回项中。此停止点只适用于现行带历史日标的目录，不把两次 HTTP 200 或新闻过滤器当成同期全站归档。
- GitHub 四个链接见报告 §2，均用 `since=2023-08-23T16:00:00Z`、`until=2023-08-24T16:00:00Z`。嵌入数据的 `refInfo.currentOid` 分别为 DeepSeek-Coder `main` `2f9fd85927c669dae3c0fbb2d607274023af243e`、Moonshot `master` `4501715f7ca55f891990701e91a8bc58b37a7656`、ChatGLM2 `main` `cb8e8b43c0951b32614f25c03e1ab593a0603a1c`、ERNIE `release/v1.5` `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`；四处 `commitGroups=[]` 且 `hasNextPage=false`，不是无效 ref。四条空结果仅针对各指定分支；与上段各机构的 CDX 缺档并存。MiniMax [Agent 技术目录](https://agent.minimax.io/docs/techblog)实取 HTTP 200，返回的文章日期为 2026 年，不能补 2023 档。
- [CS recent 固定回放](https://web.archive.org/web/20230825111637id_/https://arxiv.org/list/cs/recent)读取到头尾两处日导航均指向 `/list/cs/pastweek?skip=324&show=25`（Thu, 24 Aug 2023），下一旧日从 663 开始，差为 339；这是 recent 导航的条目数，不是 339 篇新稿，也不含逐条筛选结论。该回放正文是 Fri, 25 Aug 的首 25/324 条；[目标分页回放](https://web.archive.org/web/20230825111637id_/https://arxiv.org/list/cs/pastweek?skip=324&show=25) 404，[精确分页 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fpastweek%3Fskip%3D324%26show%3D25&matchType=exact&from=20230823&to=20230828&filter=statuscode%3A200&output=json) HTTP 200 空数组；CS recent 大页及 cs.CL/cs.LG/cs.CV/cs.AI 的同期 new 精确查询也为空。
- [CS new 固定回放](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)三个段头均为 Fri, 25 Aug 23。[旧 CS RSS](https://web.archive.org/web/20230825111634id_/http://export.arxiv.org/rss/cs)和[旧 cs.CL RSS](https://web.archive.org/web/20230825114254id_/http://export.arxiv.org/rss/cs.CL)实读均为 `dc:date=2023-08-24T20:30:00-05:00`，按原偏移转北京为 08-25，不能倒补 08-24。至此未恢复本窗 New/Cross/Replacement 正文；带日原榜、当期邮件或含确版的具名替换通知才重开相应范围。原三组 DataCite 查询复取 23、17、4（各 1/1 页，去重 38），只是主题发现切片，不代原榜或全量筛选。

## 三个具名线索的作者收口

- 三个 DataCite 根 DOI 均为 `arxiv.content/findable`，按同期时刻表最早公告 08-24 00:00Z；下列 UTC 提交时间均为 08-23： [11941 v1](https://arxiv.org/abs/2308.11941v1) 06:22:02、[登记上界 08-24 01:27:24](https://api.datacite.org/dois/10.48550/arXiv.2308.11941)；[12060 v1](https://arxiv.org/abs/2308.12060v1) 11:00:36、[上界 01:30:12](https://api.datacite.org/dois/10.48550/arXiv.2308.12060)；[12038 v1](https://arxiv.org/abs/2308.12038v1) 09:55:41、[上界 01:29:40](https://api.datacite.org/dois/10.48550/arXiv.2308.12038)。三个公告区间均落在北京时间 08-24，登记时刻不是精确发布时间。
- [11941 v1 方法/算法 1、表 3–4](https://arxiv.org/html/2308.11941v1)：保逐步网络求值；同为 100 步，CIFAR-10 DDPM 的 FID 5.82→3.61，DDIM 4.25→4.38。最终只作 Ch24 采样器与预算边界的对照，不从步数推墙钟。 [12060 v1 算法 1、附录 C/F、表 2/6](https://arxiv.org/html/2308.12060v1)：反向造问句与真实问题伪程序再训是两个阶段；保执行非空、谓词相似及模型答案一致各自的误放行边界，表 6 的真实程序/合成问句对照比只报整体增益更能区分瓶颈。
- [OpenBMB 7 月 15 日公开说明](https://medium.com/@openbmb/speak-and-draw-viscpm-sota-open-source-chinese-multimodal-large-model-76eb0829089d)已含 Chat/Paint、CPM-Bee 桥接、英语图文配对迁移、纯英语监督下中文问句理解与回答语种不一致，以及 balance/zhplus 和 MSCOCO FID 比较；不重记这些旧结论。项目 [145a186 确版](https://github.com/OpenBMB/VisCPM/commit/145a1867dc724cac2b0d4a9128a3e0e849bab582) 于北京时间 08-24 15:25:38 的 Git 记录**加入**题为 08-23 的 News 和同一 arXiv 链接，未提供另一份先发正文或时区；不以 README 日标覆盖上述 arXiv 窗、也不把提交时刻当官网发布时刻。只把早期公告未见的 [12038 v1 §5.3 表 3](https://arxiv.org/html/2308.12038v1#S5.SS3)分开控制指令语种、中文配对过滤的消融认作此次正文增量。
- 三项候选均已补 §3 与新增 §4 段；报告侧 Books 对照读到 Ch24 的历史状态与 solver 成本、Ch29/76 的执行反馈与独立证据、Ch23 的跨语转接与分消费者验收。无书稿写入或新 POST；本组由非作者接续独立复核，不从本作者记录授整日状态。

## 三组主题的定点尾部

- [KGP 11730 v1](https://arxiv.org/abs/2308.11730v1) 08-22 18:41:31Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.11730) 08-24 01:22:29Z；[QuantFace 公平性分析 11840 v1](https://arxiv.org/abs/2308.11840v1) 08-23 00:17:50Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.11840) 08-24 01:25:03Z；[CausalGPT 11914 v1](https://arxiv.org/abs/2308.11914v1) 08-23 04:59:21Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.11914) 08-24 01:26:47Z。均过前一批投稿截止；08-24 00:00Z 的公告早界及同日登记上界共同定位北京时间 08-24。此组以独立回执为验收依据。
