# 2025-08-22 BJT：08-23 Daily 来源与检查边界

仅此窗。腾讯混元全渠道停查；无 Catchup、周频或访问控制替代。不把原始公告、当前网页、搜索结果和可验证公开制品混为一类。

## arXiv 官方日榜

Wayback `available` 对官方 `https://arxiv.org/list/cs/new` 定位 `20250822120000`，返回 [`20250822115302` 原响应](https://web.archive.org/web/20250822115302id_/https://arxiv.org/list/cs/new)。实取 HTTP 200，`Memento-Datetime: Fri, 22 Aug 2025 11:53:02 GMT`；页头 `Showing new listings for Friday, 22 August 2025`。解压 2,231,235 bytes，SHA-256 `a824da94ce9794f6c9f98b6173238b959e72bd23fc7960d54eca296f149af80c`，原件暂存 `/tmp/asd-0823-cs.html`，响应头 `/tmp/asd-0823-cs.headers`。按原文三个列表实数 395 New／55 Cross／275 Replacement，725 个榜位与唯一 ID。归属依据是公告页头，不是存档取回时刻。

按推理时计算、KV、分布式训练、精度执行、多模态冲突和流式视频在 New/Cross 标题查线索；首批对八项 New 和三项代表排除实读完整榜上题摘，见[独立校准请求](CALIBRATION.md)。这不是全榜实读、完整 Cross 判定或排除 275 个修订；修订只对重要纠错/撤回和影响采用的具名差异补检。

## 已到手的机构子流

- **Meta／FAIR**：[官方论文列表页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7)可见 08-22 Deep Think with Confidence，附近为 08-14 DINOv3 和 08-13 其他条目。[具名论文页](https://ai.meta.com/research/publications/deep-think-with-confidence/)标 08-22，标题和四作者对应原榜 New #164。以官方 arXiv 榜为论文公告日期；不把机构版、arXiv、项目页或 GitHub 算不同技术事件；尚不推源码开放时刻。
- **Moonshot**：[官方 Blog](https://platform.kimi.com/blog)列 08-01／08-22／09-05 三件 K2 具名发布。[08-22 K2 Turbo 提速原件](https://platform.kimi.com/blog/posts/k2-turbo-enhance)仍是 `kimi-k2-turbo-preview`，只给平台称的每秒水平和峰值及促销，没有固定硬件、并发、输入输出或机制改动。库存旧模型的服务数字不作为新知识候选，不推任何部署吞吐；该范围不代仓与研究流。
- **Seed**：正式英文 API 带 `x-tt-locale: US`，[论文](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)与 [Blog](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)各 HTTP 200 第一页 18 条、next token 20；按声明的日期顺序已跨过目标窗。论文 `PublishDate` 的两侧 09-01／08-13，Blog 09-09／08-21。Seed-OSS [同核心官方发布页](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)明示 08-21，非本窗模型首发。只证这两条子流，不据此称代码无发布。
- **DeepSeek**：[官方 V3.1 发布](https://api-docs.deepseek.com/news/news250821/)与[变更日志](https://api-docs.deepseek.com/zh-cn/updates/)都标 08-21，日志下一标为 09-22。只证产品日志的窗口夹点，不以其代研究或代码；若发现 08-22 可固定的兼容性增量，只核该差额。

## 发布身份、实际制品与历史缺口

| 子流 | 实读与日期角色 | 限定与重开触发 |
| --- | --- | --- |
| DeepSeek V3.1 | [模型主分支固定差分](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commit/3fd2c2ee85a62273a668725b3eb1a7771a26978c)，`2025-08-22T08:30:17Z`＝16:30:17 BJT；前件 `6599f8e755113ef5dcf38bb8eb70364a591f7376`。README 2+/2−、示意 HTML 38+/1−，校正工具说明位置、重复调用占位符括号与展示。 | 没有模板可执行文件、tokenizer、parser、权重或 API 消费实现差分，不重复纳入 08-21 的 V3.1。仅当同窗实际消费实现或兼容回归可固定时重开。 |
| Seed-OSS | [5f4e324](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/commit/5f4e324c9eda5e01d05eda9f328aadcac39309b4) 06:31:43Z＝14:31:43 BJT，增 LICENSE.txt 并澄清卡及 README；官博 08-21 已写 Apache 2.0。卡片自述 08-20 未附时区，保其独立声明。[6f42c8b](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/commit/6f42c8b5bf8f3f687bd6fb28833da03a19867ce8) 08:21:09Z＝16:21:09 BJT，README 修正同一图片的相对链接。 | 不是权重变更、实验更新或本窗新增许可。正式论文/Blog API 与模型制品是不同口径，不用卡的自述覆写官博日期。 |
| Google/DeepMind | [Google Research Blog 八月归档](https://research.google/blog/2025/08/)日期条目夹在 08-21 / 08-26。 [DeepMind Blog 原响应](https://web.archive.org/web/20250822034101id_/https://deepmind.google/discover/blog/) 200，08-22 11:41:01 BJT，241,645 bytes，SHA-256 `ae2ed11b563128ad132fd2a3b7730c704c91df35a079b72f3704fe344103f8b3`；页 1 的最新日期项是 08-14 Gemma 270M，目录可分页。[Google Publications 08-20 原响应](https://web.archive.org/web/20250820084958id_/https://research.google/pubs/) 200，254,914 bytes，SHA-256 `eb9cb741963b22d103e59a942d5bb05bae1bf12975dc9a676745dfa1be2aea2e`，落地页不提供可跨窗排序日期。 | 不把 11:41 快照当整日 DeepMind，Google Research Blog 不代学术目录。待后窗原快照或逐条带日期的历史过滤恢复。 |
| Anthropic | [Research 08-22 原响应](https://web.archive.org/web/20250822030938id_/https://www.anthropic.com/research) 200，11:09:38 BJT，289,268 bytes，SHA-256 `330dcdf72929a2eed7bac7aea914d486b4860eaf5da7e476f72dd7f0c704b531`；取回的是站点壳/招聘导航，未见带日期目录。Alignment 另入口存档定位超时。 | 成功取壳不等 Research/Alignment 论文覆盖；待带实条目的目录或具名同窗正文。 |
| OpenAI | [Research index 原响应](https://web.archive.org/web/20250818150836id_/https://openai.com/research/index/) 200，日期 08-18 23:08:36 BJT，259,367 bytes，SHA-256 `9e343207a6b1edbd4bad21bbfba37349cd4a99217e85d104855c3c3ff83320b5`，非本日。API changelog 本窗未定位具名研究/API 改动。[ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 当前历史栏 08-22 的 Project-only memory 区分同项目历史、项目外保存记忆与项目内容外溢。 | 无该官方条目精确时区或可实读的同期存档，据日期栏不能确定 08-22 BJT 正式首公开；保待证产品线索，不计入。研究 index 也没有夹住窗口。 |
| Qwen | [Model Studio 上新记录](https://help.aliyun.com/en/model-studio/newly-released-models) 的中国站 08-22 组列 `qwen-mt-image` 与 `qwen-deep-research`。前者是图译/版式保持的服务口径，后者是多步规划/搜索/报告描述；同组 `fun-asr-2025-08-25` 明示快照为 08-25，不能从组头套 08-22。 | 具名 Qwen Deep Research 历史文档定位为 09-06；当前 API 文档属后续版本，不用其阶段、字段补证 08-22。已确认公告角色，未得可固定的本窗机制正文或旧 API schema。 |
| ERNIE | [官方英文 Research](https://ernie.baidu.com/research/)实见 19 条，08-14 FastDeploy / 09-12 速度更新是可见夹点。 | 该目录非 `develop` 制品日志，不推出仓无变化；未来有固定技术项才补日期/必要证据。 |
| MiMo | [官方论文目录](https://mimo.xiaomi.com/papers/)当前见八个无日期名目，当前站点生命周期信息不能闭本窗。 | 需带发布日期的当时 Blog/仓或具名原制品，不能由当前页得零。 |
| Z.ai | 官方 `docs.z.ai/release-notes/new-released` 当前文档历史段始于 2026；历史定位调用超时。 | 未以第三方 driver 或当前模型清单代可核 08-22。需历史更新原件或具名 commit。 |
| MiniMax | 官方英文 Research 可见片段最早到 2025-10-27；旧 Agent 入口转到现行工程站，所及页面为 2026 内容，历史 News 定位超时。 | 不从导流推断 08-22；中英文历史发布/量化、训练或 Agent 工程原件仍需定点。 |
| Meta / Moonshot | Meta 当前论文页的 08-22 条目与 arXiv 同核，历史 Research 根重取超时；Moonshot Blog 的已读具名服务公告仅覆盖该发布流。 | Meta 的其他技术子流和 Moonshot 仓/研究的日期索引仍不由上述具名材料闭合。 |

## 官方目录与代码：第二次定点

- [GitHub 具名提交列表](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2025-08-21T16:00:00Z&until=2025-08-22T15:59:59Z&per_page=30) 在本窗返回九条，逐项定位为两个 `develop` merge 的提交簇。 [#1164 官 API](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1164) `merged_at=2025-08-22T11:44:38Z`＝19:44:38 BJT，SHA `24c85ae889e9b0ce248556e6b437f12306ed2615`；[实际 11 个文件](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1164/files?per_page=35) 全为 VL-SFT YAML：去写死的 `chat_template`、若干 8k 配置关闭 sparse head/recompute loss、424B 的三个 WINT8 mix LoRA 例新增 multimodal 标志。只证示例配置发生变化，未证默认接手的处理器或全部入口运行；不把删除键叫全引擎移除模板或模型发布，暂无独立准入。
- [#1165 官 API](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1165) `merged_at=2025-08-22T11:28:32Z`＝19:28:32 BJT，SHA `d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e`。[实际四文件](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1165/files?per_page=35) 与固定树后件确认，VL trainer 直接导入 `tqdm`，resume 跳旧批次分支不再重开 read-data timer，最后一个旧批次处的 RNG load 未被移除；`dist_data_loader.py` 只有后一 `dataset is None` 消费路径改 `batch_sampler=None`，前一无数据占位分支仍使用 `DistributedBatchSampler`。模板异常拼写及 tokenizer 测试的 0.1→1 I/O 容忍阈值是独立小改，不授行为性能或恢复等价。是否进入正文等窄准入校准。
- 同一带时区 API 查询窗口的 [Kimi-K2](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2025-08-21T16:00:00Z&until=2025-08-22T15:59:59Z&per_page=30)、[MiMo-VL](https://api.github.com/repos/XiaomiMiMo/MiMo-VL/commits?since=2025-08-21T16:00:00Z&until=2025-08-22T15:59:59Z&per_page=30)、[MiniMax-M1](https://api.github.com/repos/MiniMax-AI/MiniMax-M1/commits?since=2025-08-21T16:00:00Z&until=2025-08-22T15:59:59Z&per_page=30) 默认分支各返回空数组，止于具名仓默认分支，不代全部 release、Hub 或机构流。
- [ERNIE 配置的中文历史 Blog URL](https://ernie.baidu.com/blog/zh/) 当前响应是 2026 站首页，保英文 Research 夹点和已取 develop 两 merge，不称中文历史目录已闭。[MiniMax 中文研究](https://www.minimaxi.com/blog) 正常跳研站，当前列 10-27 M2 与 01-15 MiniMax-01；[全栈 Agent 官网发布页](https://www.minimaxi.com/news/%E4%B8%80%E5%8F%A5%E8%AF%9D%E8%81%8A%E5%87%BA%E4%BD%A0%E7%9A%84%E5%A4%8D%E6%9D%82%E7%BD%91%E7%AB%99%E5%BA%94%E7%94%A8minimax-agent%E5%85%A8%E6%A0%88%E5%BC%80%E5%8F%91%E8%83%BD%E5%8A%9B%E5%8F%AF%E9%9D%A0%E4%B8%8A%E6%96%B0) 实读日期 07-16 非本窗，不从其首次上线描述冒认 08-22。[Z.ai 正式研究首页](https://www.zhipuai.cn/zh/research) 首段带日期最旧 12-09，有“查看更多”，不能宣称已覆盖本窗。

## 历史导航追加实取

- [Anthropic Newsroom 原响应](https://web.archive.org/web/20250821195003id_/https://www.anthropic.com/news) HTTP 200，Memento `2025-08-21T19:50:03Z`＝08-22 03:50:03 BJT，601,618 bytes，SHA-256 `83d941da309ef68c5001df723faad326c8a7b232d87fa15f94a01da631cb6027`。实际目录前排有两个展示日期 08-21 的教育、公共部门保障合作公告，以及 08-20 Claude Code 管理权限；只读目录，未把公告日期换算成正文的时刻。两条 08-21 具名公告目前不作技术证据，也不以凌晨目录推出全天或研究专栏已闭。
- [Qwen Blog 原响应](https://web.archive.org/web/20250818030125id_/https://qwenlm.github.io/blog/) HTTP 200，Memento `2025-08-18T03:01:25Z`＝08-18 11:01:25 BJT，11,338 bytes，SHA-256 `1f8266f034805c6e13ea366485593a9ef2a29e39b03c1d46ff02cd245ff4ca4f`。实际第一页从 Qwen-Image、GSPO、Qwen-MT、Qwen3-Coder、Qwen-TTS 到 `page/2`；其中面向文本的 `qwen-mt-turbo` 旧 Blog 不给 Model Studio 的 `qwen-mt-image` 本窗兼容性。此窗前真实快照不能替 08-22 历史 Blog，Model Studio 仍只证托管产品公告。
- [Google Research 的官方 Indaba 议程](https://research.google/conferences-and-events/google-at-deep-learning-indaba-2025/)：当窗 08-22 09:00–13:00 CAT（15:00–19:00 BJT）为 Responsible AI 专题讨论，核到会议角色/会期，不是当窗模型或论文原件，作为机构领域排除样本。Research Publications 在目标窗末再次正常请求快照定位超时，DeepMind Blog 最近索引仍给先前已取的 11:41 BJT 快照；未据此作全天零结论。

## 机构终态与重开条件

这里结的是现有官方入口的可用证据，不是对机构全量发布的负面断言。以下日期范围均为 08-22 BJT；公共提交查询用 `2025-08-21T16:00:00Z` 至下一日 `16:00:00Z` 前。

| 机构｜处置 | 此次最后的实际入口与证据角色 | 精确重开条件 |
| --- | --- | --- |
| OpenAI｜隔离历史缺片 | [Research index](https://openai.com/research/index/) 当前是 2026 首段和 Load more，实际历史快照仅到 08-18；[公开发布日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)仍是无时区的 08-22 产品日签，日期定点补查没有更强原件。项目内外记忆的产品可见边界不代内部隔离实现。 | 取得带时区的当时官方发布/可实读同期快照，且能识别独立当窗技术命题；不由后人记录、人工搜索或后来的产品说明补日期。 |
| Anthropic｜隔离历史缺片 | 03:50 Newsroom 原档的两个具名 [教育公告](https://www.anthropic.com/news/anthropic-higher-education-initiatives)／[公共部门合作公告](https://www.anthropic.com/news/developing-nuclear-safeguards-for-ai-through-public-private-partnership)，各页 `article:published_time`、`datePublished` 均编码 `2025-08-21T00:00:00.000Z`，可见标签也是 08-21；午夜规范值不当分钟级首公开。只取元数据和目录角色，不展开风险内容，不把合作或课程算作新机制。 | 有带实条目的晚窗 Research/Alignment 档或可固定的具名原文；现有凌晨 Newsroom、白天 Research 壳不补其余时段。 |
| Google/DeepMind｜隔离学术与晚窗缺片 | Google Research Blog 月档日期夹窗；Indaba 是活动排除样本；DeepMind 正常定位仍以 11:41 快照为可复查最后锚，Publications 定位超时、已取样本无日期栏。 | 带日期的当窗学术结果原响应，或能补晚窗的官方快照/具名论文。Blog 不替任一缺片。 |
| Meta｜有界检查完成 | FAIR [当期论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7)与具名 DeepConf 同 arXiv #164。[工程站公开 WordPress API 当窗](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-08-21T16%3A00%3A00Z&before=2025-08-22T16%3A00%3A00Z&per_page=10&_fields=id%2Cdate_gmt%2Clink%2Ctitle)返回 `[]`；[08-15 至 08-28 对照范围](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-08-15T00%3A00%3A00Z&before=2025-08-28T23%3A59%3A59Z&per_page=20&_fields=id%2Cdate_gmt%2Clink%2Ctitle)返回 1 条、1 页，为 08-26 16:00:52Z 的 Buck2 文章。 | 仅此两个已实际读取的子流；若获 Meta 其它专题制品或研发 Blog 原件，再定点核，不重计 DeepConf。 |
| Qwen｜公告已核，隔离接口证据 | [中文上新记录](https://help.aliyun.com/zh/model-studio/newly-released-models)确认两托管 SKU；[现行中文 API 参考](https://help.aliyun.com/zh/model-studio/qwen-deep-research-api)已更新至 2026，不能把阶段/字段或 12 月快照倒推到 08-22。08-18 官方 Blog 只有窗前观察。 | 恢复 08-22 已公开的接口 schema、可固定消费者实现或独立技术正文；维持服务公告而非技术候选。 |
| DeepSeek / Moonshot / Seed｜有界检查完成 | 前记的 DeepSeek 日志和固定制品、Moonshot Blog 和具名仓、Seed 两套官方 API 和具名制品保留：本窗仅可确认 README/演示、既有服务提速与许可证文件/图片链接的变动，均不新计家族。 | 若见同时可定时、有执行影响的消费实现或固定制品，再补对应子流，不由现有记录否认所有仓。 |
| Z.ai｜隔离历史研究目录 | [GLM-4.5 官方仓当窗](https://api.github.com/repos/zai-org/GLM-4.5/commits?since=2025-08-21T16%3A00%3A00Z&until=2025-08-22T15%3A59%3A59Z&per_page=25)实际为空；[GLM-4.5 主卡](https://huggingface.co/api/models/zai-org/GLM-4.5/commits/main)12 条，本窗前最近 08-11；[GLM-4.5V 主卡](https://huggingface.co/api/models/zai-org/GLM-4.5V/commits/main)13 条，夹点 08-18 与 09-23，无当窗提交。正式 Research 初段只到 12-09，不能用卡片覆盖研究列表。 | 具名当窗口径明确的模型/程序制品，或读得的历史 Research/发布页面；当前卡片只能约束已命名模型。 |
| ERNIE｜有界检查完成 | 19 条有日期英文研究目录和九条 `develop` 记录有实际数据，窗内 #1164 和 #1165 合并时间及文件分别见上。#1164 是 YAML 维护；#1165 的重要纠错由尾批证据接管，不能由源码状态推出运行行为等价。 | 旧中文 Blog 导向 2026 首页；只有恢复同窗具名技术发布才重开该子流，不把博客缺片算成 #1165 缺日期。 |
| MiMo｜隔离历史发布目录 | 机构论文列表无日期；[SFT 2508](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-SFT-2508/commits/main) 18 条，[RL 2508](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-RL-2508/commits/main) 28 条，当窗均无提交，前件说明更新 `d5281c5ee88b` 与 `4bfb27076582` 分别是 08-21 08:10:15Z / 08:09:45Z；不可作 08-22 更新。官方 Hub 名下按 `createdAt` 升序首 25 项，8 月 07 日卡与 9 月 18/19 日 Audio 卡夹住窗口；只证当前所见的建库时间字段，不证明第一次对外可见。 | 有带日期的当窗公告或固定制品才重开；不可把两张 model card 的否定推广到机构所有技术流。 |
| MiniMax｜隔离历史 Agent/News | 中文研究 01-15 与 10-27 披露之间未恢复本实时历史流；[中文 News](https://www.minimaxi.com/news) 当前解析只见导航/页脚。M1 默认分支已取；[官方 Hub 名录](https://huggingface.co/api/models?author=MiniMaxAI&sort=createdAt&direction=1&limit=25&expand=createdAt&expand=lastModified) 返回 24 项，在所见 2025-10 前十项的创建与最近修改均不落本窗。这不等托管语音/视频/Agent 不变。 | 有当时 News/Agent 工程文章、同期更新记录或具名模型/运行时制品才重开。 |
| 混元｜按用户要求停查 | 0 次访问、无替代、不签覆盖。 | 仅用户解除停查时再处理，不自行重开。 |

表外日期去重：NVIDIA 的 [NeMo-Skills 教程](https://nvidia-nemo.github.io/Skills/tutorials/2025/08/22/reproducing-nvidia-nemotron-nano-9b-v2-evals/) 页签虽标 08-22，[官方 PR #718](https://api.github.com/repos/NVIDIA-NeMo/Skills/pulls/718) 当窗后才开（`2025-08-22T21:54:54Z`＝08-23 05:54:54 BJT），`main` 合并 `d1ca2583fa2c66be7d792fc5d46c9d1115b8203c` 为 08-24 03:41:43 BJT。文档的标注日期、PR 开放、合并及模型制品时间各自独立，现无当窗公开原件，不归本次；不下载或运行复现包。
