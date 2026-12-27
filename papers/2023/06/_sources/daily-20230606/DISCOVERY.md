# 2023-06-06 日报发现记录

## 窗口及原件

- 北京 2023-06-05 自然日，UTC 区间 2023-06-04 16:00（含）到 2023-06-05 16:00（不含）。独立新日报；本目录只记录这一窗，不继承其他日的覆盖或候选。无 Catchup；暂停来源未重启。
- [时段索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230605&to=20230605&filter=statuscode%3A200&output=json)实取 111 个 UTC 06-05 的 HTTP 200 捕获记录。按[历史 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)，周日 EDT 晚公告名义落在本窗。不能以捕获时间替代正文公告：[00:17:37 UTC 回放](https://web.archive.org/web/20230605001737id_/https://arxiv.org/list/cs/new)仍显示 06-02、817 项，不用作本窗。
- [01:03:19 UTC 原始 HTTP 200](https://web.archive.org/web/20230605010319id_/https://arxiv.org/list/cs/new)（[压缩原件](./ARXIV_CS_NEW_20230605010319.html.gz)，未改写 HTML）与 [15:50:20 UTC 回放](https://web.archive.org/web/20230605155020id_/https://arxiv.org/list/cs/new)均为 `Submissions received from Thu 1 Jun 23 to Fri 2 Jun 23, announced Mon, 5 Jun 23`。单页 592 个唯一 arXiv ID，逐项顺序相同，New #1–346，Cross #347–394，Replace #395–592。New 栏日期仍需遇早稿、撤回、纠错时定点处理；Cross/Replace 不能只用栏位给精确版本归属日期。
- 入口限模型与学习/训练、推理资源、检索/评估/Agent、视听表示与生成。以标题和原榜序号作有界查漏；暂未对 Cross、Replace 及初批外主题完成筛选。提示工程应用、领域研究与安全范围外事项不扩展原文操作。

## 首批准入及排除

2026-12-21 北京时间实取、读完全题摘的精确 v1 为下列共 22 项。12 个拟入选已写入 [日报 §3](../../06/README.md#3-候选与判断)；三项主协调确版首次独立准入见 §6。首批作者侧正文预读在 [EVIDENCE](./EVIDENCE.md)，不抵其余九项及排除样本的独立准入或三项的独立证据复核。

- 拟入选：New #23、#27、#32、#51、#57、#58、#74、#99、#289、#325、#326、#330。以 New 原榜分段、作者精确 v1 提交记录核身份。视图/检索、训练层次、张量压缩、配对评估、程序化权重、可推导 block、kernel、评分、平滑、分段反馈、互动证据及随机路径是各自需要查的增量，不能用摘要的指标签证据。
- 代表性排除：[New #4, 2306.01006v1](https://arxiv.org/abs/2306.01006v1)是教学材料生成工作流的两个应用用例，未给改变大模型训练或执行设计的机制/验证；[New #108, 2306.01217v1](https://arxiv.org/abs/2306.01217v1)是产品设计从业议程，无当期检验的模型或系统创新。只按贡献排除，不为排除补找首公开。
- 待定点判断：[#7 抽象演绎链长](https://arxiv.org/abs/2306.01009v1)核测评与训练混杂；[#42 LLMatic](https://arxiv.org/abs/2306.01102v1)核搜索成本和模型权限；[#64 合成多模态探针](https://arxiv.org/abs/2306.01144v1)核生成伪迹对模型排序；[#96 CoPrompt](https://arxiv.org/abs/2306.01195v1)核一致性消融；[#110 人与模型的注意](https://arxiv.org/abs/2306.01220v1)核配对分母及代用指标；[#152 MetaVL](https://arxiv.org/abs/2306.01311v1)核跨模态迁移同规模控制；[#249 CamemBERTa](https://arxiv.org/abs/2306.01497v1)核目标及训练 token；[#254 BabySLM](https://arxiv.org/abs/2306.01506v1)核训练及语音评价的可转移性。
- 宽榜中明确安全范围外的材料按题目停止（例如 New 中口令恢复和定向声音仿冒方向、Cross #352）；不记录内容、操作或实验。应用/领域排除不得伪装成已确认的同日首公开。

<a name="cross-replace-sources"></a>

## Cross 与 Replace 核查

Cross 以原榜编号抽审 15 份确版题摘，定点取 10 份确版正文和 DOI 记录。下表按 `abs` v1 唯一提交字段及 DataCite `registered`（`arxiv.content`、`findable`）记录 UTC，均是约束而非实际公开时刻。用[当期日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)和[发号规则](https://info.arxiv.org/help/availability.html)：2023-06-01 18:00 至 06-02 18:00 UTC 的提交最早进入周日 EDT 晚公告，即 06-05 00:00 UTC。这只限定 arXiv 公告日，不证明全球首公开。

#348 的提交/登记界仍跨日，不截取目标日。[细类 eess.AS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Feess.AS%2Fnew&from=20230601&to=20230605&filter=statuscode%3A200&output=json) 为空；本次改查 [eess 大类 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Feess%2Fnew&from=20230531&to=20230605&filter=statuscode%3A200&output=json)，06-05 的 [12:22:12 UTC 原始回放](https://web.archive.org/web/20230605122212id_/https://arxiv.org/list/eess/new) HTTP 200，`New submissions for Mon, 5 Jun 23` 第 2 项为 `2306.00998`，主分类 eess.AS；只用于该项的直接公告证据，不外推整个 eess 覆盖。该条无独立准入，不修改任何旧候选日期。

| 原榜项 / v1 | 提交 UTC | DOI `registered` UTC | 公开日判断 |
| --- | --- | --- | --- |
| #348 [2306.00998](https://arxiv.org/abs/2306.00998v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.00998) | 05-30 17:24:28 | 06-05 00:50:10 | 北京 06-05，eess New #2 直接公告；不使用跨日联合界 |
| #356 [2306.01198](https://arxiv.org/abs/2306.01198v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01198) | 06-01 23:23:37 | 06-05 00:54:57 | 北京 06-05 |
| #357 [2306.01208](https://arxiv.org/abs/2306.01208v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01208) | 06-01 23:54:11 | 06-05 00:55:11 | 北京 06-05 |
| #365 [2306.01264](https://arxiv.org/abs/2306.01264v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01264) | 06-02 04:21:59 | 06-05 00:56:31 | 北京 06-05 |
| #371 [2306.01385](https://arxiv.org/abs/2306.01385v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01385) | 06-02 09:11:06 | 06-05 00:59:24 | 北京 06-05 |
| #373 [2306.01411](https://arxiv.org/abs/2306.01411v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01411) | 06-02 10:03:09 | 06-05 01:00:01 | 北京 06-05 |
| #376 [2306.01432](https://arxiv.org/abs/2306.01432v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01432) | 06-02 10:43:42 | 06-05 01:00:34 | 北京 06-05 |
| #377 [2306.01433](https://arxiv.org/abs/2306.01433v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01433) | 06-02 10:47:15 | 06-05 01:00:36 | 北京 06-05 |
| #391 [2306.01710](https://arxiv.org/abs/2306.01710v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01710) | 06-02 17:32:03 | 06-05 01:07:14 | 北京 06-05 |
| #393 [2306.01726](https://arxiv.org/abs/2306.01726v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.01726) | 06-02 17:52:59 | 06-05 01:07:37 | 北京 06-05 |

其余五个实际抽读的 Cross 题摘为贡献排除，未另外确认首公开日：[2306.00996v1](https://arxiv.org/abs/2306.00996v1)是已知 CTC 对齐图在特定语音失配上的任务改造；[2306.01122v1](https://arxiv.org/abs/2306.01122v1)分析两块 mean-field CAVI，未连接本项目基础模型训练或部署；[2306.01296v1](https://arxiv.org/abs/2306.01296v1)用长样本拼接和 chunk/utterance CTC 处理断句标点，贡献限于此目标，不构成服务调度或一般流式表示改变；[2306.01646v1](https://arxiv.org/abs/2306.01646v1)是领域专家决策审计，与大模型评价的具体读写或系统设计无直接增量；[2306.01674v1](https://arxiv.org/abs/2306.01674v1)为非平稳时间序列/Hawkes 强度估计，不以 ODE 名称当基础模型或生成器贡献。保留题摘入口供抽检，不扩展全文队列。

Replace 已查 #398、#431、#450、#472、#487、#520、#546、#561、#562、#592 的十对父子版。使用当期原榜的 Replace 位置和作者版本史绑定公告与版本，不把提交当公开；[版差与反侧](./EVIDENCE.md#replace-bounded)另存。作者拟入选 #398 的分母和删节、#450 的定理写法、#472 新实验、#561 模型身份纠错；其余六项不因版本号或换图作为重要修订，#431 若有明确对照变化再重开。独立校准应覆盖这些有修订/纠错信号的排除项，不当作普通抽样。

<a name="org-coverage"></a>

## 机构实际进度

- [OpenAI RSS](https://openai.com/news/rss.xml)读出 1481 个 item，以原时间字段核 06-03 00:00 至 06-08 00:00 UTC，无日期项；不代表 2023 Research 归档完整。
- [Anthropic 06-09 Research 原始回放](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research)最晚可见两条 05-24；[News 同期 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fnews&from=20230604&to=20230612&output=json)返回 `[]`，是归档缺口，不外推整站。取得同期 News 列表或具日官方原件再消除缺口。
- [Google Research Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-06-04T09%3A00%3A00-07%3A00&published-max=2023-06-05T09%3A00%3A00-07%3A00)时区带 `-07:00`，正对应北京时间日窗；有效 Atom 无 entry。[DeepMind 博客第 11 页](https://deepmind.google/blog/page/11/)具日条目跨到 06-07、06-12，所读切片未见 06-05。Google 作者的 [Diffusion Self-Guidance 项目](https://dave.ml/selfguidance/)与同日 arXiv Replace #592 是同一论文家族；作者项目首页不作为首发日或 Google Publications 全目录证据。缺可定界的同期 Publications 列表。
- [Meta Newsroom API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-04T00:00:00&before=2023-06-07T00:00:00&per_page=100&_fields=date_gmt,link,title)返回 `[]`。[Research 网关原始回放](https://web.archive.org/web/20230605163334id_/https://ai.facebook.com/research/) HTTP 200（06-05 16:33:34 UTC，已在窗后），不是具日出版列表。[I-JEPA Meta 博客](https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa/)日期 06-13，不归本日，亦不决定论文首公开日。缺同期 FAIR 具日索引。
- Qwen：[阿里云原产品公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 04-11；[Qwen 作者仓 News](https://github.com/QwenLM/Qwen#news)的 Qwen-7B 开源标作 08-03。产品、开源事件不同，不夹定中间无其他技术发布。缺同期具日作者技术入口。
- DeepSeek：[官方 Coder 仓库](https://github.com/deepseek-ai/DeepSeek-Coder)可取得，仓库 API 受 403 限制；[作者 Coder 正文 v1](https://arxiv.org/abs/2401.14196v1)提交 2024-01-25，并非 2023-06-05 的事件。仅覆盖所查工件，不承诺机构其他历史发布。
- Moonshot：[官方站历程](https://www.moonshot.cn/)的 `p.about.journey` 仅给 2023 年春与 10 月 Kimi 节点；月/季粒度不证明本窗无研究。缺同期作者发布目录或具日原件。
- Z.ai：[ChatGLM-6B 作者历史](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-06-04&until=2023-06-06)命中 [35122e3 author patch](https://github.com/zai-org/ChatGLM-6B/commit/35122e39444a4671106ba13af1fe41729ae86c0e.patch) 的原 `Date: Mon, 5 Jun 2023 16:31:35 +0800`；差量只是三份文档加作者生态链接，不能当新模型或实现。外链 [Lyra 的模型 API](https://huggingface.co/api/models/TMElyralab/lyraChatGLM) 为仓创建字段 05-11，查得 [main 记录](https://huggingface.co/api/models/TMElyralab/lyraChatGLM/commits/main) 是后来的记录，不能据此补首公开日或性能。这是 Z.ai 原仓的定点核查，未重启暂停的 Hunyuan。缺同期机构研究索引，若有日期与具体新实现的具日作者 artifact 再核。
- Seed：[作者 2023 回溯目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)用 `x-tt-locale` 英文/中文均实数 11；按 10/页重拉为 10+1、无后页。邻近 `PublishDate` 解析为北京 05-25 和 06-13，无 06-05。仅完成现行回填目录，不认证 2023 原始事件集。
- 百度：[PaddlePaddle/ERNIE 作者仓时间切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-04&until=2023-06-06)未提供 06-05 新技术证据；尝试访问搭线的官网/investor 早期资料得到网关或 403。该仓不代替 ERNIE Bot 产品与研究档案，需同期原技术公告或官方镜像。
- 小米：[MiMo 模型作者仓](https://github.com/XiaomiMiMo/MiMo)仓元数据 `createdAt` 为 2025，作者模型引文亦为 2025；这个来源指具名 MiMo 模型家族，不回溯为所有小米 AI 研究，本窗不适用。
- MiniMax：[官方上市披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)历史表只按月列 May 2023 的 abab5.5 与 June 2023 的 Talkie；月份与产品节点不足以为本窗定日或支持技术证据。缺具日的作者模型公告或可核版本材料。
