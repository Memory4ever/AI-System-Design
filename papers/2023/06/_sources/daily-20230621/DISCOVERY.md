# 2023-06-21 Daily：首批发现、原件与恢复点

作者范围：本会话负责该日主稿与本目录；不负责独立验收或共享书稿。来源窗为北京时间 2023-06-20（UTC `[2023-06-19T16:00:00Z, 2023-06-20T16:00:00Z)`）。网页日期、arXiv 期次、提交日期、抓取时刻和对象版本不是同一个字段。不使用 Catchup，不扫描暂停来源。

## arXiv 停发与正反边界

[当时有效的官方发布日历](https://github.com/arXiv/arxiv-docs/blob/5d5a52ed02cbb4ab5b41286936d12bbbeb42c689/source/help/availability.md#L17-L40)是 2023-05-15 的版本，2023 Holidays 明列 Mon 19 June。通常周一美东 20:00 的公告对应本窗北京周二 08:00；本次停发，另用实际榜面验证，不从节假日名称推单篇归属。

[综合榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230619160000&to=20230621080000&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Clength)只覆盖当窗及次日取边界的时段。以下三份精确回放实际均 HTTP 200：

| 回放 UTC | 页面公告日 | New / Cross / Replace | 判断 |
| --- | --- | --- | --- |
| [06-19 16:57:00Z](https://web.archive.org/web/20230619165700id_/https://arxiv.org/list/cs/new) | Mon, 19 Jun 23 | 294 / 39 / 159 | 北京 06-20 00:57，旧期续显。 |
| [06-20 15:21:33Z](https://web.archive.org/web/20230620152133id_/https://arxiv.org/list/cs/new) | Mon, 19 Jun 23 | 294 / 39 / 159 | 北京 06-20 23:21，同序旧期。 |
| [06-21 01:39:34Z](https://web.archive.org/web/20230621013934id_/https://arxiv.org/list/cs/new) | Wed, 21 Jun 23 | 682 / 131 / 486 | 北京 06-21 09:39，仅用作后界对照与具名 RoboCat 归属，不筛下一日。 |

前两份各 492 个唯一 ID，按「榜位、Tab、ID、LF」SHA-256 都是 `364b0efb28440bb09bab881ba4ded46c9c1b8e12d14f3eb241f6b97e3b1e751c`；末份 1,299 项的同口径哈希为 `6b58405f8089f6ff8916fd19cd9794c44685d6f2bab82f18ff4b973e505864c7`。向 06-20 00:47:58 UTC 和请求 15:56:15 UTC 的备用回放曾 302 后超时；结论不依赖它们。停在常规综合公告的三个实际边界与具名版本，不以浏览旧版等同本窗题摘筛选，不对分类独立旧档或作者平台作「无人发布」判断。

## RoboCat 两个公开事件

- **采用 06-20 作者公告。** [DeepMind 博客](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)署名 The RoboCat team、页面标 June 20, 2023（结构字段为 `2023-06-20T00:00:00+00:00`；仅用日期，不称午夜首发）。[DeepMind 官方托管的技术 PDF](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/robocat-a-self-improving-robotic-agent/robocat-a-self-improving-foundation-agent-for-robotic-manipulation.pdf#page=14)实际下载 HTTP 200、50 页，26,052,124 字节，SHA-256 `16c45e674707d77e71750a5540e64c45298dd56e783538c51fc57bd9370748ee`。对象元数据为 `Last-Modified: 2023-06-19T16:59:18Z`（北京 06-20）、`x-goog-generation=1687193958071225`；只证托管版本，不证当时匿名 ACL。图和技术细节采用该作者托管稿，公告日来自作者博客。
- **不移入 arXiv 的次日事件。** [arXiv v1](https://arxiv.org/abs/2306.11706v1)提交是 06-20 17:35:20Z，已经在本 UTC 窗之后；上述下一期 New #674 才出现它，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.11706)由 `arxiv.content` 登记为 `findable`，登记 06-21 02:17:36Z，不当公告秒值。v1 PDF 实得 51 页、26,219,553 字节，SHA-256 `4510817785546fa3c9f37077e3f1b779b518f6ad54bd3e9bf871e45a1f953af2`，不把不同字节的载体称同一版。两事件属于同项目家族，不重复评分或移动既有日期。
- **原稿证据停在 §2.1.2、§5.3、Figures 10–11、附录 Table 8。** PDF 第 14 页实际栅格读图。Figure 10 的两组相对读数为 27/46% 与 1/13%；Figure 11 搭塔一组的采集策略／采集轨迹与人工演示合并记录／最终通用策略为 37/42/23%，不要把中间值当另一条上线策略。博客的 36/74% 同适配演示数但基础训练混合改变，两项口径不可拼接。未核发布代码/权重、未复现实机。

## 机构原件与定点排除

- **OpenAI / Anthropic。** 重新取 [OpenAI RSS](https://openai.com/news/rss.xml) HTTP 200，所有 1,481 个 `pubDate` 转北京时间，06-20 无匹配；最近 06-13/06-28。 [Anthropic 旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) HTTP 200（gzip，已解码），近邻为 06-13 的 AI accountability、06-29 的全球意见评价；本窗没有列项。两者只核该入口和当窗，不把后编目录当当年页面。
- **Google / DeepMind。** [六月档第一页](https://research.google/blog/2023/06/)的近邻是 06-18 CVPR 预告和两条 06-21 卡；[第二页](https://research.google/blog/2023/06/?page=2)实际 HTTP 200，仍旧至 06-07、06-06、06-02、06-01，无下一页。DeepMind 作者公告已采。RoboCat 旧 `deepmind.com` 与 `www.deepmind.com` 题名路径同窗精确 CDX 均 HTTP 200 空记录；新域同题路径超时或 TLS 失败。这些结果不重开已经可核的作者日期，也不补证全 Publications。
- **Meta。** [官方 CVPR 切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&filter_locations%5B0%5D=CVPR&sort_by=most_recent) HTTP 200，06-20 的 Omni3D 条目仍指既有家族：[精确 v1](https://arxiv.org/abs/2207.10660v1)已是 2022 年，论文的 Cube R-CNN/Omni3D 不是本窗首次公开。[作者档的 CITADEL 06-20 卡](https://ai.meta.com/people/706397891415751/scott-wen-tau-yih/)与[精确 v1](https://arxiv.org/abs/2211.10411v1)及 [ACL 卷](https://aclanthology.org/2023.acl-long.663/)分开；词路由的核心已在 2022 年稿公开，Meta 目录日期不升级为修订事件。未核到同窗有机制增量的确版，暂不重收；若恢复列明差额的作者稿/制品，只复查具体新增。旧 Research CDX HTTP 200 空记录，旧 Blog 同窗两试超时/TLS。
- **Seed。** `article_type=1,publish_year=2023,count=10`、`x-tt-locale: US` 的偏移 0/10 实得 10+1，末页 `has_more=false`；06-13 ID 15 与 08-28 ID 29 相邻。英文 `article_type=2` 年筛零条。旧 `20261114051229id_` 年筛回放首轮超时，后来恢复，见下节。它是后存历年查询而非 2023-06-20 同期快照。
- **ERNIE-M 排除样本。** [Transformers 文档](https://huggingface.co/docs/transformers/v4.56.0/en/model_doc/ernie_m)的 06-20「加入库」与 [PR #21349](https://github.com/huggingface/transformers/pull/21349)的合并记录不符：原 PR API 为 2023-02-15 14:24:57Z，且 [Transformers v4.27.0 的精确 tag](https://github.com/huggingface/transformers/blob/v4.27.0/src/transformers/models/ernie_m/modeling_ernie_m.py)已含模型实现，[release API](https://api.github.com/repos/huggingface/transformers/releases/tags/v4.27.0)为 03-15 16:25:12Z。新文档日期不充当代码或模型首公开。只排除此具名事件，不拿它代替 ERNIE 技术目录。
- **其余注册入口。** 用同窗上下界逐个精确查 `qwenlm.github.io/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog`：均至少一次 HTTP 200 无捕获；MiniMax 中文端两试 TLS 失败。GitHub 当窗 `commits?sha=main&since=2023-06-19T16:00:00Z&until=2023-06-20T15:59:59Z&per_page=30` 对 DeepSeek-Coder、Kimi-K2、ChatGLM-6B、MiniMax-01 返回空；ERNIE 的 main 返回 404，按仓元数据改查默认分支 `release/v1.5`，HTTP 200、空数组。不以空响应代历史覆盖。[Qwen 作者仓](https://github.com/QwenLM/Qwen)的 Qwen-7B 与 [MiMo 公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)中的模型线均晚于本窗。没有访问暂停的腾讯入口。

## 首批独核后的有界恢复

- **回执采纳。** [Wegener 首批独核](INDEPENDENT_FIRST_BATCH.md)通过 RoboCat 核心、Books 已有覆盖和所列来源样本。作者复读 PDF 第 4～5 页，将 §4 收窄为语义等价目标的事后重标记和辅助复位，保留人工评价。未扩展成普通轨迹均通过同一分类器，不改采纳范围或日期。
- **arXiv。** 同窗精确 CDX 改取 `timestamp,original,digest`，60 条、五组，计数 40/12/4/3/1；补取未检查三组的代表 `20230619182654`（G4A6…）、`20230619184326`（TPIQ…）、`20230620143421`（N2W3…），三个 HTTPS 回放均 TLS 失败；不把尝试当已验证。日历与两份同序榜的结论不变，不扫 492 或 1,299 项正文。
- **Google / DeepMind。** 同窗精确 CDX 的 `research.google.com/pubs/` 与 `research.google/blog/` 返回 HTTP 200 空响应；`research.google/pubs/` 及 DeepMind 旧域裸域/带 www、新域 publications 的精确查询 TLS 失败。Wayback 最近档 API 给出 [DeepMind 的 06-28 定位](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications)，正文重放超时，不能把定位当本窗目录。另对公开 Publications 的视觉语言主题做定点找回：[Prefix Conditioning](https://research.google/pubs/prefix-conditioning-unifies-language-and-label-supervision/)、[Teaching CLIP to Count to Ten](https://research.google/pubs/teaching-clip-to-count-to-ten/)、[Diversifying Joint Vision-Language Tokenization](https://research.google/pubs/diversifying-joint-vision-language-tokenization-learning/)各有更早原稿 [2206.01125v1](https://arxiv.org/abs/2206.01125v1)、[2302.12066v1](https://arxiv.org/abs/2302.12066v1)、[2306.03421v1](https://arxiv.org/abs/2306.03421v1)。不根据 CVPR、工作坊标签把已公开的方法当 06-20 首发。DeepMind 现有 [RoboCat Publications](https://deepmind.google/research/publications/35829/)卡标 12-05，不替 06-20 作者博客，也不作本窗 Publications 日表。仅这些样本。
- **Meta。** [Omni3D 机构原页](https://ai.meta.com/research/publications/omni3d-a-large-benchmark-and-model-for-3d-object-detection-in-the-wild/)及 [CITADEL 机构原页](https://ai.meta.com/research/publications/citadel-conditional-token-interaction-via-dynamic-lexical-routing-for-efficient-and-effective-multi-vector-retrieval/)均标 06-20；原页仍讲各自 2022 v1 已有的核心方法，不是本窗新机制或可定日的实质修订。旧 `research.facebook.com/publications/`、`ai.facebook.com/research/publications/`、`ai.facebook.com/publications/` 的同窗 CDX 均 TLS 失败；同窗最近档 API 超时。现代单篇或筛选不填旧分页。
- **Seed。** [旧年筛回放](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)实得 HTTP 200，`total=12`，但只返同一组 11 个 ID（52、51、13、27、24、16、17、29、15、18、22），`has_more=false` 且空 token。现行 US 主动查 offset 11 也是零项、`total=11`；`x-tt-locale: CN` 的 `article_type=1/2`、2023 年、offset 0、count 20 均 HTTP 200、零项与空 token。只更新实得范围，不把缺身份解释成第 12 项确定不存在或确定窗外。
- **MiniMax。** [注册中文入口](https://www.minimaxi.com/blog)本次 HTTP 200 跳转 [中文新域](https://www.minimax.cn/blog)，HTML 实见 24 个唯一日期，只在 2025～2026。旧域裸域 `/blog` 和 `www` 的 `/news` 同窗 CDX TLS 失败，原注册 URL 的最近档 API 503；现行日期列表不能补足历史。另核[公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)：Talkie 海外 App 是 2023-06，中文 Xingye App 是 2023-09，Talkie Web 是 2023-12。只据此限制产品月份，不能给 06-20 技术事件定日。

## 来源阶段交接

- **注册日源的前轮作者侧来源收合，待非作者验收。** §2 的 14 个注册日源均已处置：3 项已检查、1 项不适用、9 项外部原件受阻，另 1 项按用户指令暂停，无访问。原轮只采用 RoboCat；本次定点新增 vLLM，不更改日源处置或 RoboCat 日期。不把「受阻」计作覆盖通过。
- **arXiv 最后一次有界探查。** `arxiv.org/list/<class>/new`，精确 CDX 时间 `20230619160000`～`20230620155959`、HTTP 200 过滤，试 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`；11 个首次 HTTP 200 空响应，`cs.IR` 首次超时、重试 HTTP 200 空响应。对未读的三组综合榜代表（`20230619182654`、`20230619184326`、`20230620143421`）按相同捕获时刻改用 HTTP 原站 URI 重放，均超时。空索引与回放失败不是否定证据；可采范围仍为同期日历、窗内两份同序旧期和窗外新期边界。
- **最后一个已知目录定位。** DeepMind 的 06-28 邻近档换 HTTP 原站 URI 重放仍超时，且定位本身在窗外；不视为已读目录。用现行具名技术原稿作为有限替代，不继续随机改拼旧 URL。Seed 的第 12 项身份、Meta 可分页旧档、MiniMax 同期技术正文等未因此恢复。
- **供非作者直接读回。** 定点核 RoboCat §4 的分类器限定，以及上面的末轮索引与回放结果；以 Google 三个早稿、Meta 两个目录标签、ERNIE-M 支持日期、Seed 计数差与 MiniMax 产品月份作分层样本。Wegener 仅签首批范围，不代本轮、全部排除或整日。

## 定点补核：vLLM v0.1.0 正式公开

2026-12-22 北京时间作者补核，沿用本日来源窗。[06-20 日报 §5](../../20/README.md#5-缺口与下一步)已独立记录官方首版 v0.1.0 的作者公告和精确 PyPI 包为窗外具名线索：发布在北京 06-20，不属于该日报的北京 06-19 窗。这里只在其归属窗定点查这一事件，不编辑前日。

按[来源清单](../../../../../docs/RESEARCH_SOURCES.md#怎么使用)，SRC-VLLM 的 Releases 渠道归每周组，Daily 不扫描该组。这次的发现依据是前日报交接的已知事件，不是浏览项目 release 列表；因此在本日 §2 记作一次性「表外」原始来源。实际只打开具名官方公告、GitHub 精确 release/标签、PyPI 精确版本和支撑机制的确版文件。文章读至发布/部署、原理与吞吐图说明；核过当前原件是否有影响该项判断的勘误或撤回标记，未见公告或 release 上有此标记，PyPI 该包 `yanked: false`；不据此作版本安全判断。

| 原件 | 实际核得的字段或版本 | 用途 |
| --- | --- | --- |
| [作者公告](https://vllm-project.github.io/2023/06/20/vllm.html) | 页面署名 vLLM 作者、日期 Jun 20, 2023；正文将团队在 LMSYS 自 4 月中旬的部署与本次开源发布分开。 | 用页面日期，不补造文章时分秒；此前服务的公开可用性不是此次版本公开。 |
| [GitHub release 原页](https://github.com/vllm-project/vllm/releases/tag/v0.1.0)及 [API](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.1.0) | `tag_name: v0.1.0`，`draft: false`，`prerelease: false`；`created_at: 2023-06-20T06:19:47Z`，`published_at: 2023-06-20T06:28:07Z`（北京 14:28:07）。[ref](https://api.github.com/repos/vllm-project/vllm/git/ref/tags/v0.1.0) 直接指向 commit `67d96c29fba9b72cb4c4edbc26211c208a00ebdd`。 | 正式 GitHub 发布时间取 `published_at`，不采用创建或提交时刻。 |
| [PyPI project](https://pypi.org/project/vllm/0.1.0/)及 [版本 JSON](https://pypi.org/pypi/vllm/0.1.0/json) | `info.version: 0.1.0`；仅一件 sdist `vllm-0.1.0.tar.gz`，`upload_time_iso_8601: 2023-06-20T06:21:43.967463Z`（北京 14:21:43.967463），83447 bytes。 | 支持该版本在窗内公开分发；不把包上传时刻当成博客、GitHub 或最早公共部署的时刻。 |
| [arXiv 精确 v1](https://arxiv.org/abs/2309.06180v1) | `2309.06180v1`，提交历史 2023-09-12 12:50:04 UTC，晚于本窗。 | 只核身份与排除边界，不审论文、不迁候选日期，不把论文中其他比较协议并入首发数据。 |

**制品对照。** 实取 PyPI JSON 的唯一 sdist URL，下载字节的 SHA-256 为 `14425335ac80b17d60a1633f03c5d05d2c6b46a06b196eccab900e2150d96c79`，与索引一致；以 `tar -xOf` 输出下列成员，不安装。每个成员与 `v0.1.0` raw URL 及上面 commit 的 raw URL 三方 SHA-256 一致；不借此断言整个环境或 benchmark 已复现。

| 已读确版文件 | 三方相同的 SHA-256 | 复查切片 |
| --- | --- | --- |
| [`vllm/core/scheduler.py`](https://github.com/vllm-project/vllm/blob/v0.1.0/vllm/core/scheduler.py) | `fd041331d52e5d487b611f12e779782f6c0b6cd0f60c6e55eb75ce677185d230` | L31–70：映射输出与 FCFS 初始化；L105–215：running → swapped → waiting、等待队首检查；L259–285：每组 `is_prompt` 和块表；L329–421：CoW 映射、默认分流、CPU 余量失败。 |
| [`vllm/core/block_manager.py`](https://github.com/vllm-project/vllm/blob/v0.1.0/vllm/core/block_manager.py) | `16ca0d1a09dd619217fb0a393069273689f3619da8ee43f1e9f599972512ba96` | L34–103：引用回收、组内首分配及 watermark；L105–156：保守追加门槛、尾页 CoW、fork，限制共享在组内；L158–224：swap-in 为去重后的页加每序列一个追加余量并保留水位，换出则用 CPU 可用页；共享块在两端映射各去重，更新块表与引用。 |
| [`vllm/worker/worker.py`](https://github.com/vllm-project/vllm/blob/v0.1.0/vllm/worker/worker.py) | `12a8c7c76a2f3a943a4279eea24227e35089fc07d6505708d38642a8d943bc53` | L131–210：以 `is_prompt` 选全序列 token 或单步 token，具体 slot 由页表求出；L243–285：实际发起 swap/copy，再把输入、GPU KV 和 cache events 交给模型。 |

**准入与反证。** 3 + 2 + 3 = 8：从按最大长度连续预留转为按需页和同组共享，改变如何为变长生成分配并发容量（3）；在分配、调度和执行间暴露写位置与复制/迁移依赖（2）；读写权、引用生命周期与物理容量的约束可复用（3），不为具体 FCFS 次序加持久性分。机制自检：两个同组分支若共用未满尾页，先续写的分支换私有页并产生 copy 映射，原页仍由另一分支持有，后者在引用只剩 1 时可续写；若下个位置另起逻辑页则直接分新页。调度的 `can_append_slot` 在判断前先用每条 running 序列一页的保守上界，故可能在实际仅写私有尾页时也限制推进。已有 swapped 组会阻止接纳 waiting；同轮发生换出也不做换入，不能把 FCFS 初始化说成跨状态无条件公平。代码只支持以上静态路径判断。

### 首发评测的适用边界

只用[公告的吞吐比较](https://vllm-project.github.io/2023/06/20/vllm.html#beyond-state-of-the-art-performance)支持当时系统组合的局部证据。两个条件是 LLaMA-7B/A10G、LLaMA-13B/A100 40GB；长度从 ShareGPT 抽样，分别比较单 completion 与三路并行 completion。对照为 HF Transformers 和 TGI，不是用同一引擎仅切换 KV 布局。该段的精度/量化、完整长度分布、基线确版、batch、请求并发/到达过程、SLO、完整 evaluator 配置与重复运行不确定性均记 `Not Disclosed`；未把默认源码配置当图表参数。文中尾部浪费比例、共享节省比例与 LMSYS 内部测试的倍率不并入这组对照。只保留调度、页表、写隔离与交接机制；Ch46/47/50 已覆盖，不另写 Books。定点审到此停，不扫描其他 release、安装旧包或补读后续论文性能。

## 恢复停点

- **非作者读回：** 独核新增 vLLM 的落窗、准入、确版路径、性能边界与 Books 处置，并查首批未覆盖的来源检查及主稿收窄后的 RoboCat 分类器表述。作者不签整日；保留原首批回执不变。
- **本窗外部保留：** Google/DeepMind 与 Meta 缺同期且可按日裁切的历史分组或分页；只有取得带日旧目录、同期快照或具名作者原稿才重开相应入口。Seed 只重开能列第 12 项的官方旧响应，或精确 ID／作者／公开日；不按现代空页排除。MiniMax 仅用同期技术档或有日的作者技术正文重开，不把 Talkie 月份补成单日。Qwen、DeepSeek、Moonshot、智谱和 ERNIE 等的旧档缺口仍按 §2，需对应的同期日级原件。PDF 的开始匿名可见性另需同版下载快照或托管记录，不重做已证的作者公告。以上外部保留不用于增加候选、Books 或无遗漏判断。
