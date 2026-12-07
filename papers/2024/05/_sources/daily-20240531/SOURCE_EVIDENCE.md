# 2024-05-31 Daily 原始来源证据

本日只核北京时间 2024-05-30，对应 UTC [2024-05-29 16:00:00, 2024-05-30 16:00:00)。近邻只用于确认原榜、同家族或不同交付通道。

## 目录、数量和时钟

- [当窗 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240529160000&to=20240530155959&output=json&filter=statuscode%3A200) 有 143 条回放索引。实读 [01:19:52Z](https://web.archive.org/web/20240530011952id_/https://arxiv.org/list/cs/new) 是 Wednesday 29 May 532/58/367。实读 [03:00:14Z](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new) 和 [15:51:36Z](https://web.archive.org/web/20240530155136id_/https://arxiv.org/list/cs/new) 均 Thursday 30 May，450 New、55 Cross、318 Replacement，823 个独立主 ID。两份精准响应 2,526,811 B，SHA256 前缀 5e724048d05d3ec2。
- 用本日总榜载明的实际分类限定主题，约定分类内 New 355、Cross 46 和 Replacement 274。先筛题、摘要、工程增量或强修订信号，再核具名解法/实证条件；这几个数量只是题录切片，不是合格候选数。列表实际按角色首扫近邻重复及哨兵记录，其他学科和院外活动不声称全覆盖。
- [DataCite arXiv 前缀注册窗](https://api.datacite.org/dois?query=registered%3A%5B2024-05-29T16%3A00%3A00Z%20TO%202024-05-30T15%3A59%3A59.999Z%5D%20AND%20prefix%3A10.48550&page%5Bsize%5D=1000) 合计 902，一页终止。[UTC 05-30 arXiv OAI cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXiv&from=2024-05-30&until=2024-05-30) 本次 419 records、无续页。不同计数只用于辅助定位版本和当期公开证据，不裁主榜合格数。

## 机构日期与工程差分

- OpenAI Python [1.30.4→1.30.5](https://github.com/openai/openai-python/compare/v1.30.4...v1.30.5.diff) 4,252 B，PyPI 最早文件 2024-05-30T04:15:47.551727Z。源码的异步 Azure token 检查只加 typing.cast，保留非空和 isinstance(str)，加上文档改名和内务版本；无独立 API/工程机制。[官方 RSS](https://openai.com/news/rss.xml) 的同标题、同 guid 具名调查记录 pubDate 为 Thu, 30 May 2024 10:00:00 GMT，北京时间 18:00，落本窗。[当时原文首份可读回放](https://web.archive.org/web/20240530173817id_/https://openai.com/index/disrupting-deceptive-uses-of-AI-by-covert-influence-operations/) 的 17:38:17Z 是检索到的可见上界，正文解压 135,871 B、SHA-256 0667c4d93d6498403f014229b87b3a47743ba0bce7cbf913e54b349c1156bbee。机构日标为 May 30, 2024。调查按已处理的五个事件回顾，引用外部 1～6 级量表，五例都未超过 2。这个量表分数是已检测样本的触达观察，缺未被检测分母、受控效果和完整独立验证；报告本身不够形成新系统候选，不采用任何具体操纵流程。未取到针对本日的完整历史 Research 目录。
- Anthropic [0.26.2→0.27.0 精确差分](https://github.com/anthropics/anthropic-sdk-python/compare/v0.26.2...v0.27.0.diff) 70 文件条目，#530 GA 与同步、异步流式事件改动分读，首次 GitHub 15:48:08Z、首 wheel 15:48:52.615702Z。可访问的 [06-01 News 原档](https://web.archive.org/web/20240601091800id_/https://www.anthropic.com/news) 197,915 B，原 [GA 官宣](https://www.anthropic.com/news/tool-use-ga) 的 Sanity publishedOn 2024-05-30T16:30:49.335Z；[0.28.0 首包](https://pypi.org/pypi/anthropic/0.28.0/json) 05-30T17:30:25.802795Z，分别是后窗角色。不可用 SDK 时钟证明第三方服务的实际开放时刻。
- [CodecLM 原机构博客](https://research.google/blog/codeclm-aligning-language-models-with-tailored-synthetic-data/) 05-30 日期级索引；[四月 v1](https://arxiv.org/html/2404.05875v1) 已有 Self-Rubrics、Contrastive Filtering、已有模型任务调训和原对照。博客插图/示例解释并不提供新受控比较。CDX 首 20240531012607 为后窗可见上界；Google Research 此处不具同代全量日目录。DeepMind 切片与 Gemini 05-23、Vertex 05-28 的实际文档更新，限制当前观测窗口。已停止原件未访问。
- Meta [#547 实际差分](https://github.com/meta-llama/llama-cookbook/pull/547.patch) 与官网 PR 的 UTC 开放、合并绑定单提交 7a8c52cb。[05-31 历史 Blog](https://web.archive.org/web/20240531065152id_/https://ai.meta.com/blog/) 已读 153,708 B，2024 年五月可见条目到 05-22。本日另具名 H2O 路线的公开 fork [小时档](https://data.gharchive.org/2024-05-30-7.json.gz) 38839366788 于 07:04:57Z 指向 7084c1b47，内容主要是两 shell 文件和运行示例参数。只验证当时公开的样例和原 H2O 算法身份，不重计过往机制，不当作上游合入或运行结果。近邻以当前 FAIR 和工程标签核范围，旧完整目录仍不可用。
- Qwen 旧 Qwen1.5 现同组织重定向的 [#456](https://github.com/QwenLM/Qwen3/pull/456)，公共 fork Push、上游 PR 创建和可观察 GHArchive 事件三个时钟分别 UTC 08:07:10、08:16:51、08:16:53，均落 05-30 BJT。 [精确 4d9b35e79 补丁](https://github.com/QwenLM/Qwen3/commit/4d9b35e796cee3557ebc1f489eba6ac99c4ae074.patch) 25,931 B，前置权重重排是静态需求，不因 README 性能措辞移植数值。06-26 的真实合入和后来补丁保持窗外。
- DeepSeek 读官网更新和 V2/LLM 限定主线组，Base 可见近邻 05-27T10:43:28Z 是之前已可识别的 dtype 兼容对象，Chat 此片无新工件。Kimi Changelog 2024 05-29 公告是 Blog 空间，现代官网当日研究资料缺。
- Z.ai 机构 Research 与文档更晚，旧 ChatGLM3 主线限 05-29～31 见本窗一组 #1245 公共 PR，d13f0ab1 与 99d621a2 合入为同一 patch；其他指定切片无合格变更。Seed 官方 2024 count=20 降序论文 page_token 0/20/40/60，实得 19/18/10/0，自报 52；博客 0/20 为 2/0，自报 31。实际论文 near 05-28/29 BJT，每月原列表仍不齐。
- 百度 [2024-05 文心日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月) 原 05-30 五种记录。模型入口退役、限额计费、Prompt 模板 CRUD 不当性能或治理机制；旧 create/list 和 Packing 的详情链接已迁移到通用平台门户。正式历史条目只证自动触发和日期。Python 0.3.14 05-31T14:27:14.836247Z 是后窗，JS 前邻 alpha.3 05-29T10:02:20.532Z。ERNIE 项目旧分支未获当日增量。
- MiMo 的注册项目在 2025 年。MiniMax 双语技术纪年远晚，News p8～10 返回动态壳。腾讯混元整源停止、没有请求。没有普通框架/会议额外宽检索。

## 定点早工件、修订和范围反例

- EasyAnimate [官方 v1 tag](https://github.com/aigc-apps/EasyAnimate/releases/tag/v1) 原发布时钟 05-29T03:20:33Z，已有 PixArt motion 模块与 temporal attention；New #280 只收技术原文给的 Slice VAE 机制和限定比较。MAP-Neo [作者日期账](https://huggingface.co/m-a-p) 记 08/05/2024，[仓库](https://github.com/multimodal-art-projection/MAP-Neo) 05-08T11:58:35Z 创建，[Matrix 数据历史](https://huggingface.co/datasets/m-a-p/Matrix/commits/main) 有 05-08T12:49:11Z 首对象。对象时钟与公开声明分用，不把 05-30 论文当权重/数据首发。两具名 HF 模型历史遇 401 停止，不取替代路径。
- 普通题摘排除样本 N43/N112/N157/N411 是直接临床/特殊操作域，N89/N95/N449 是立场框架或调研，N244/N340 为专门科学预测，C454/C471 不够本项目通用机制。N33/N90/N146/N299/N341/R653/R736 等只读项目身份和范围，没有访问方法或复述实施证据。未使用任何已停身份。
- 有代表性的工程和方法反证：N61 exact HTML 404，题摘仅支持个别图任务的关系构造，当前无强独立系统证据；N85 exact HTML 404、课程作文场景无源外可转移技术信号；N77 是特定混合现实阅读原型，尚无匹配的模型运行/资源对照；N303 是跨模型代码总结评测整理，本日不讨论攻击样例或把跨模型总分归因新结构。ARXIV 核心链接 404 只在确有入围理由时用原提供的 PDF，现有候选均已读 HTML 原件。
- 版本排除按实际前后差分抽核。R537 原工作记忆与主要对照不变；R555 SwapMoE v3/v4 仅头部、规范文字，旧动态专家装入机制和主体试验相同；R574、R598、R717、R728、R739、R750、R763、R785 基本版号、头部或重排，实验/算法主张无采用差额；R784 补 Fig6 图注的 batch=1 口径，15-token 前缀和候选运行旧有；R809 两版 Fig5 仍是同一上采样 PSNR/边缘图比较，改具体图说明不独立加分。R509 两版 CIFAR、CelebA/LSUN 和判别器梯度主对照已有；普通范围不补同机制重评。


## 精确审阅材料

原始位置来自 [本日三栏原榜](https://web.archive.org/web/20240530030014id_/https://arxiv.org/list/cs/new)。本表记录实际句柄所读 HTML。前邻、论文正文和工程版本按各主文标题对应，不跨窗口复用评分。

| 精确版本 | 榜内位置 | 实际 HTML | 审阅 |
| --- | --- | --- | --- |
| [2405.18498v1](https://arxiv.org/html/2405.18498v1) | New #14 | 130,646 B / SHA256 前缀 427a425206fa1030 | 标准完成 |
| [2405.18512v1](https://arxiv.org/html/2405.18512v1) | New #20 | 1,556,689 B / SHA256 前缀 3322fd7215a3cf32 | 深入完成 |
| [2405.18524v1](https://arxiv.org/html/2405.18524v1) | New #25 | 272,530 B / SHA256 前缀 25816792263335f0 | 标准完成 |
| [2405.18548v1](https://arxiv.org/html/2405.18548v1) | New #38 | 732,830 B / SHA256 前缀 6caba5db219bd839 | 标准完成 |
| [2405.18616v1](https://arxiv.org/html/2405.18616v1) | New #75 | 257,620 B / SHA256 前缀 7a361c0ecd4a517a | 标准完成 |
| [2405.18634v1](https://arxiv.org/html/2405.18634v1) | New #86 | 687,805 B / SHA256 前缀 1e2101030cdf4cc3 | 标准完成 |
| [2405.18654v1](https://arxiv.org/html/2405.18654v1) | New #96 | 621,535 B / SHA256 前缀 e360783b574abff3 | 标准完成 |
| [2405.18669v1](https://arxiv.org/html/2405.18669v1) | New #103 | 166,551 B / SHA256 前缀 660d249583d7cf43 | 标准完成 |
| [2405.18700v1](https://arxiv.org/html/2405.18700v1) | New #122 | 354,181 B / SHA256 前缀 c907fb8d70b89a58 | 标准完成 |
| [2405.18710v1](https://arxiv.org/html/2405.18710v1) | New #127 | 129,489 B / SHA256 前缀 ad5651b82a3fe08e | 深入完成 |
| [2405.18711v1](https://arxiv.org/html/2405.18711v1) | New #128 | 263,087 B / SHA256 前缀 0e35d9c5b23cbdf7 | 标准完成 |
| [2405.18719v1](https://arxiv.org/html/2405.18719v1) | New #133 | 331,088 B / SHA256 前缀 93a9a3a751ec07e8 | 深入完成 |
| [2405.18727v1](https://arxiv.org/html/2405.18727v1) | New #138 | 488,899 B / SHA256 前缀 dceed9236062037f | 标准完成 |
| [2405.18729v1](https://arxiv.org/html/2405.18729v1) | New #139 | 488,713 B / SHA256 前缀 d905dbe9c62198ca | 标准完成 |
| [2405.18776v1](https://arxiv.org/html/2405.18776v1) | New #166 | 436,887 B / SHA256 前缀 688264761852cf81 | 标准完成 |
| [2405.18780v1](https://arxiv.org/html/2405.18780v1) | New #167 | 314,630 B / SHA256 前缀 6dfd95352b115227 | 标准完成 |
| [2405.18781v1](https://arxiv.org/html/2405.18781v1) | New #168 | 677,477 B / SHA256 前缀 121ca994e7f5cb93 | 标准完成 |
| [2405.18810v1](https://arxiv.org/html/2405.18810v1) | New #186 | 202,254 B / SHA256 前缀 3901244d973e6dca | 标准完成 |
| [2405.18832v1](https://arxiv.org/html/2405.18832v1) | New #196 | 138,944 B / SHA256 前缀 0cae2eca147cd061 | 深入完成 |
| [2405.18867v1](https://arxiv.org/html/2405.18867v1) | New #216 | 140,289 B / SHA256 前缀 10487b5077a4f48e | 标准完成 |
| [2405.18881v1](https://arxiv.org/html/2405.18881v1) | New #227 | 341,988 B / SHA256 前缀 a6e73d3b1b215bed | 标准完成 |
| [2405.18886v1](https://arxiv.org/html/2405.18886v1) | New #230 | 1,031,377 B / SHA256 前缀 1760922dc4e85134 | 标准完成 |
| [2405.18915v1](https://arxiv.org/html/2405.18915v1) | New #245 | 220,889 B / SHA256 前缀 e04e3c742d23c950 | 标准完成 |
| [2405.18952v1](https://arxiv.org/html/2405.18952v1) | New #260 | 237,071 B / SHA256 前缀 7d1019bb2d23aef3 | 标准完成 |
| [2405.18991v1](https://arxiv.org/html/2405.18991v1) | New #280 | 69,421 B / SHA256 前缀 11543e433c9a8c12 | 深入完成 |
| [2405.19010v1](https://arxiv.org/html/2405.19010v1) | New #291 | 212,153 B / SHA256 前缀 6650daf9a45678f4 | 标准完成 |
| [2405.19041v1](https://arxiv.org/html/2405.19041v1) | New #309 | 215,923 B / SHA256 前缀 c3d13f87aef57e34 | 标准完成 |
| [2405.19065v1](https://arxiv.org/html/2405.19065v1) | New #321 | 245,304 B / SHA256 前缀 d6fda1787cb5c3c6 | 标准完成 |
| [2405.19086v1](https://arxiv.org/html/2405.19086v1) | New #330 | 374,623 B / SHA256 前缀 1236d2b8ab27147a | 标准完成 |
| [2405.19092v1](https://arxiv.org/html/2405.19092v1) | New #332 | 425,850 B / SHA256 前缀 9dd68acfda34ab3d | 标准完成 |
| [2405.19107v1](https://arxiv.org/html/2405.19107v1) | New #342 | 427,406 B / SHA256 前缀 ceaf3ef3edb2da22 | 标准完成 |
| [2405.19119v1](https://arxiv.org/html/2405.19119v1) | New #346 | 523,494 B / SHA256 前缀 a3ee3ffb561f77a7 | 标准完成 |
| [2405.19186v1](https://arxiv.org/html/2405.19186v1) | New #373 | 541,028 B / SHA256 前缀 6040b0660bed1cf5 | 标准完成 |
| [2405.19189v1](https://arxiv.org/html/2405.19189v1) | New #376 | 428,943 B / SHA256 前缀 514c08fb1ecde9eb | 标准完成 |
| [2405.19209v1](https://arxiv.org/html/2405.19209v1) | New #383 | 325,180 B / SHA256 前缀 4c018d72e0708a14 | 标准完成 |
| [2405.19211v1](https://arxiv.org/html/2405.19211v1) | New #385 | 70,701 B / SHA256 前缀 38472849858206a5 | 标准完成 |
| [2405.19213v1](https://arxiv.org/html/2405.19213v1) | New #387 | 196,563 B / SHA256 前缀 64400dd7f45470ef | 标准完成 |
| [2405.19237v1](https://arxiv.org/html/2405.19237v1) | New #398 | 255,579 B / SHA256 前缀 d176559704aff1ec | 标准完成 |
| [2405.19257v1](https://arxiv.org/html/2405.19257v1) | New #406 | 345,162 B / SHA256 前缀 b3a45cc4a90829b1 | 标准完成 |
| [2405.19261v1](https://arxiv.org/html/2405.19261v1) | New #408 | 613,403 B / SHA256 前缀 8132c4bbad48d8cd | 深入完成 |
| [2405.19262v1](https://arxiv.org/html/2405.19262v1) | New #409 | 454,992 B / SHA256 前缀 2f8b5ef391ac5261 | 标准完成 |
| [2405.19265v1](https://arxiv.org/html/2405.19265v1) | New #410 | 253,085 B / SHA256 前缀 6cc7462e7927dc80 | 标准完成 |
| [2405.19284v1](https://arxiv.org/html/2405.19284v1) | New #419 | 344,399 B / SHA256 前缀 33698e715dcd0f75 | 标准完成 |
| [2405.19290v1](https://arxiv.org/html/2405.19290v1) | New #421 | 194,265 B / SHA256 前缀 95f8e640c5a13d34 | 标准完成 |
| [2405.19315v1](https://arxiv.org/html/2405.19315v1) | New #436 | 226,769 B / SHA256 前缀 782b90ba6cb0facb | 标准完成 |
| [2405.19316v1](https://arxiv.org/html/2405.19316v1) | New #437 | 454,045 B / SHA256 前缀 5b08bb63f29b176a | 标准完成 |
| [2405.19320v1](https://arxiv.org/html/2405.19320v1) | New #439 | 620,297 B / SHA256 前缀 7722e204e8693717 | 标准完成 |
| [2405.19321v1](https://arxiv.org/html/2405.19321v1) | New #440 | 317,588 B / SHA256 前缀 2199e7ff7b70b44a | 标准完成 |
| [2405.19325v1](https://arxiv.org/html/2405.19325v1) | New #442 | 418,192 B / SHA256 前缀 80be48a2443af97b | 深入完成 |
| [2405.19327v1](https://arxiv.org/html/2405.19327v1) | New #444 | 994,978 B / SHA256 前缀 ab9a7a4c075f53b0 | 深入完成 |
| [2405.19328v1](https://arxiv.org/html/2405.19328v1) | New #445 | 370,631 B / SHA256 前缀 212bb7b1b6d3606e | 标准完成 |
| [2405.19332v1](https://arxiv.org/html/2405.19332v1) | New #447 | 302,853 B / SHA256 前缀 2f376310495a6225 | 标准完成 |
| [2405.19333v1](https://arxiv.org/html/2405.19333v1) | New #448 | 228,998 B / SHA256 前缀 e4c97b0d6ba23f01 | 标准完成 |
| [2405.19335v1](https://arxiv.org/html/2405.19335v1) | New #450 | 188,143 B / SHA256 前缀 a366e2ecfef91051 | 标准完成 |
| [2405.19036v1](https://arxiv.org/html/2405.19036v1) | Cross #490 | 1,023,168 B / SHA256 前缀 e783ad835075304b | 标准完成 |
| [2306.09192v2](https://arxiv.org/html/2306.09192v2) | Replacement #544 | 565,743 B / SHA256 前缀 a088d63cf1c76ad7；前版 197,476 B / SHA256 前缀 b8cccea827571541 | 深入完成 |
| [2310.07713v3](https://arxiv.org/html/2310.07713v3) | Replacement #567 | 322,812 B / SHA256 前缀 2ec4a4bcef9f1817；前版 312,959 B / SHA256 前缀 e63eceeff30d34d4 | 深入完成 |
| [2402.04416v2](https://arxiv.org/html/2402.04416v2) | Replacement #627 | 661,298 B / SHA256 前缀 b2523294f62407d2；前版 366,885 B / SHA256 前缀 73ecd80d597bd787 | 深入完成 |
| [2402.09025v2](https://arxiv.org/html/2402.09025v2) | Replacement #638 | 426,645 B / SHA256 前缀 87284f39c75abfb8；前版 329,133 B / SHA256 前缀 8b2e1677300be961 | 深入完成 |
| [2402.11493v2](https://arxiv.org/html/2402.11493v2) | Replacement #645 | 231,889 B / SHA256 前缀 44d5a83701be2b7a；前版 215,437 B / SHA256 前缀 e973100e2fdc5133 | 深入完成 |
| [2402.17463v2](https://arxiv.org/html/2402.17463v2) | Replacement #654 | 432,224 B / SHA256 前缀 c2ad25e068a24b6b；前版 392,930 B / SHA256 前缀 5c294a519a91a3e8 | 深入完成 |

## 定点回看新增原件

补读当日同一原榜上的六段，公告与精确 v1 正文、后出 artifact 的角色分开。

| exact | 原公告 | 原登记（UTC） | 获取检查 |
| --- | --- | --- | --- |
| [2405.18541v1](https://arxiv.org/html/2405.18541v1) | New #34 | 2024-05-30T01:46:15Z | 261,961 B / SHA256 5b0963d088ade180，标准完成 |
| [2405.18628v1](https://arxiv.org/html/2405.18628v1) | New #83 | 2024-05-30T01:48:16Z | 226,534 B / SHA256 99c18c664fce7f62，深入完成 |
| [2405.18649v1](https://arxiv.org/html/2405.18649v1) | New #92 | 2024-05-30T01:48:45Z | 331,842 B / SHA256 ccdcc8ec743d6ee3，标准完成 |
| [2405.18740v1](https://arxiv.org/html/2405.18740v1) | New #145 | 2024-05-30T01:50:53Z | 258,613 B / SHA256 350af78cdc738518，标准完成 |
| [2405.18744v1](https://arxiv.org/html/2405.18744v1) | New #148 | 2024-05-30T01:50:58Z | 281,114 B / SHA256 13f5bef21914a64a，标准完成 |
| [2405.19226v1](https://arxiv.org/html/2405.19226v1) | New #393 | 2024-05-30T02:02:17Z | 286,379 B / SHA256 235f4924166b78b9，标准完成 |

- N34 官方 [初始 README](https://raw.githubusercontent.com/MaxZanella/CLIP-LoRA/a0d32deddb2a40c764fbfbf18e7e6475b9638466/README.md) 的 authored/committer 分别为04-14 18:46:44Z与05-30 00:35:21Z。现 Git 对象不提前定档，[CVPRW 正式出版](https://openaccess.thecvf.com/content/CVPR2024W/PV/html/Zanella_Low-Rank_Few-Shot_Adaptation_of_Vision-Language_Models_CVPRW_2024_paper.html) 六月。
- N83 维护仓对象创建 05-24T17:55:51Z，[05-24 早 README](https://raw.githubusercontent.com/hmarkc/parallel-prompt-decoding/5305d9fc2b7d6a6621127d190a0ec2a13a9f46e4/README.md) 与[05-30 补说明及引用 patch](https://github.com/hmarkc/parallel-prompt-decoding/commit/f584b3d93f3284bcea1ca62c7e40c77070c5a2b3.patch) 字面不同。具名 GH Archive 05-24 UTC 18、23时与05-30 10时只回收不完整 gzip，05-30 00时 NoSuchKey，没有以空筛选代替真实公开时点。采用边界仅 New #83 的明确原纸比较。
- N290 原榜和现可读 exact-v1 绑定，DOI arxiv.content findable 05-30T01:57:11Z。较早 TMLR 正文原入口 PDF 403、正式 forum 重定向挑战，停止该早稿，不转向附加镜像、缓存或索引文本获取内容。现网页索引仅保同题身份和 04/2024 早出线索，不能证明独立创新。
