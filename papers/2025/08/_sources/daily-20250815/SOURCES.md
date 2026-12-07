# 2025-08-14 BJT：来源与实际停止位置

仅服务 2025-08-15 Daily。正常官方入口与归档；不访问腾讯混元，不用 Catchup、不扫每周来源、不绕浏览验证或限流。下列先记录可恢复的子流，不把源站、当前存档的其他时段或一篇具名正文等同于目标日全覆盖。

## arXiv 官方日榜

[官方 `cs/new` 原响应的归档](https://web.archive.org/web/20250814115517id_/https://arxiv.org/list/cs/new)经正常 Wayback `available` 定位（请求目标为 `20250814120000`），HTTP 200；`Memento-Datetime: Thu, 14 Aug 2025 11:55:17 GMT`，解压后 2,516,947 bytes，SHA-256 `4de63f6e027075cc8e649e625173422acf243b877a00bd533e77a2b335c5422c`。本地暂存 `/tmp/asd-0815-cs.html` 和 `/tmp/asd-0815-cs.headers`，原页页头为 `Thursday, 14 August 2025`。实算连续 441 New / 49 Cross / 333 Replacement，823 个榜位及 823 个唯一 ID。使用公告页头归属；抓取时刻不是发布时间，原始分母不是已逐项关闭或已审数量。

按主题浏览 New/Cross 的标题定位并精读具名题摘。[首批](CALIBRATION.md)看生成/推理、MoE、分布式正确性、Agent 检索、长文及视觉评价；[后批及晚批](TAIL_CALIBRATION.md)补部署成本、低比特与驻留、CXL 观测、评估抽样、记忆和蒸馏。榜内涉及 cs.CL/cs.LG/cs.DC/cs.CV/cs.OS/cs.NI 等原件，不把 CS 总榜代其他类别或逐项审阅。实际入报 14 个 New（#26/#29/#49/#61/#87/#108/#187/#278/#307/#321/#376/#390/#395/#439）、3 个 Replacement（#600/#631/#729）、3 个 Cross（#459/#472/#483，主分类均为 eess.AS）。Cross 的遗漏由下节定点补正，不是对 49 条 Cross 的逐项关闭承诺。New #314 M3-Agent 只记当日公告，首公开保留见下。官方榜中未匹配 DINOv3、ERNIE 技术报告、VeOmni 的具名标题，不能据此否定出版方的另轨事件。

首轮对 Replacement 的 announcement comments 只取显式纠错、撤回和重要修订信号，未按词法证明没有其他信号：

- #709 [2507.17659v3](https://arxiv.org/abs/2507.17659v3) 当窗版本为作者撤回，官网提交史把 v2、v3 都标 withdrawn。只按当窗 v3 资格排除，不评分、不读旧版填补。
- #729 [Block v1 §6.5](https://arxiv.org/html/2508.03611v1#S6.SS5)→[本窗 v2 §6.5](https://arxiv.org/html/2508.03611v2#S6.SS5)，实际对照 19 个节标题、76 对正文或摘要段、22 个 caption、10 个表行及 3 个数学节点。公式/表行未变，Figure 1 改为 Paged Attention；§6.1 v2 明示请求按序送入，§6.5 将 GPU utilization 改成 memory utilization over time。Figure 8 的 [v1](https://arxiv.org/html/2508.03611v1/figure/exp_plots/cluster_metrics/auto_provision.png) 与 [v2](https://arxiv.org/html/2508.03611v2/figure/exp_plots/cluster_metrics/auto_provision.png) 原图各 1,126,826 bytes，SHA-256 同为 `12c1b1657ffb84acf9c7156877232c818d85c808f519b5c2bf3ce528f9e0cfb7`。原图右轴是 Avg GPU Blocks、Var GPU Blocks，不是 GPU 计算利用率或显存带宽；24 QPS 与 70 秒阈值下，Relief 到 Preempt 的 P99 89.2→71.2 秒、超阈请求 627→129 均未变，固定 10 实例另为 32.5 秒／0。仅证此图文件同一，不代全篇图像或重跑证据。按同家族重要归因修订进入 §3/4，仅报告，不重复评分；[08-07 日报 v1 原记录](../../07/README.md#L548)及其调度判断不改，2026 v3 的 Astrolabe 改名和扩实验另窗。
- #763 [2508.08224v1](https://arxiv.org/html/2508.08224v1)→[本窗 v2](https://arxiv.org/html/2508.08224v2)，公告说纠笔误，但实际 Table 3 是在内嵌表而非 HTML `tr` 中变动：MedXpertQA MM 的 Reasoning、Understanding 两行分别把 GPT-4o 基线 40.37→40.73、38.19→48.19；GPT-5 的 69.99/74.37 不变，差值 29.62→29.26、36.18→26.18（百分点，不是相对增幅）。摘要和 §3.3 同步校正。正面结论只到专域题集的比较修订，无新通用设计、无临床采纳或外推；按范围排除，不以笔误标记否定实差。未读取或摘录病例内容。
- #600 [RIZE v1](https://arxiv.org/html/2502.20089v1#S4.SS2)→[本窗 v2](https://arxiv.org/html/2502.20089v2#S4.SS2) 实质改公式表述：v2 Appendix A.2 保留占用率偏置并扩大比纯凸组合更宽的界；区分固定策略/目标下的最优奖励与实际交替 SAC 收敛，明确后者未证。Figure 5 加点估计 critic 对照（MuJoCo），不外推语言模型。[Gibbs 后批准入](TAIL_CALIBRATION_GIBBS_20261123.md)、[两版独立证据及处置](INDEPENDENT_EVIDENCE_20261123.md#后六项实际证据通过)均通过，只计重要修订，不借第 3 版，不重评分。
- #792 [2406.19060v2](https://arxiv.org/abs/2406.19060v2) 原榜是量子态/信道的测量相对熵 Proposition 7/12 校正；#820 [2508.07550v2](https://arxiv.org/abs/2508.07550v2) 是图 Laplacian 谱和界的 Brouwer 猜想文字更正及文献。按纠错涉及命题与本项目范围关闭作者判断，不签数学证明；两条与普通样本分账，待独立读回。

### Replacement 注释复点

只用 333 个 Replacement 的公告 comments 匹配显式撤回、纠错、重写及新增结果/实验等标记，共命中 11 条：既记 #600/#709/#729/#763/#792/#820，及下列五条。不是 333 项必要证据审阅，也不声称已排除无标记的强信号。需独立点检的具名关闭项不混入普通样本。

- **#503 [2312.15427v2](https://arxiv.org/html/2312.15427v2#S3)**：作者明示补上连续分布漏掉的假设，并扩展截断/二元反馈。精确 v2 §§3–4、5.8–5.9 的命题是单调随机优化在这些反馈下的理论及定价/营收应用，不把它当作本项目的模型训练、推理调度或 Agent 反馈合同。按范围关闭，不评价证明、不引 2026 v3。
- **#505 [2401.07017v5](https://arxiv.org/abs/2401.07017v5)**：原榜和精确 v5 的作者注释都称拟撤全部版本，理由含旧泛化可能误导；官方版本史明确给 v2/v4 标 `withdrawn`，未给 v5 同标签。按作者撤回声明与范围隔离，不将平台状态写成全版本已撤，不采用旧结论。
- **#631 CyC3D v2**：实见新增训练实现说明及评价反证；[两版必要差额](TAIL_CALIBRATION.md#631-cyc3d-重要修订)经[独立晚批核验](INDEPENDENT_LATE_ENTRY_20261123.md)通过，列重要修订，仅报告，不重复评分。
- **#731 [2508.03891v3](https://arxiv.org/abs/2508.03891v3)**：精确 v3 日期角色及 comments 均已核，标记是 wording。主题是背景网络流量下的应用分类；不从日期或信心术语推通用模型校准/平台风险评价新机制。按专域范围关闭，只核公告和版本元数据，不读流量识别机制；不用 v5 倒填本窗。
- **#817 [2508.05720v2](https://arxiv.org/abs/2508.05720v2)**：精确 v2 标为补正及增补参考文献，题摘是量子优势与经典可预测性的理论观点。无改变本项目系统判断的证据；按范围关闭，只到版本注释和题摘，不签全篇逐字不变。

### Cross 定点补正

[独立回执](INDEPENDENT_CROSS_20261123.md)复取同一原榜，按主题浏览 Cross 标题与主分类，定点实读 49 条中的六个具名题摘，纠正先前的「Cross 无入报」。其中 #459 组合目标与局部求方向、#472 固定韵律 latent 到逐时刻条件、#483 匿名防御评估均通过窄准入，已补[固定 v1 的实际必要证据](CROSS_EVIDENCE.md)，不扩大到其他 Cross 或其他日期。

保 #443（eess.SP，无线电地图任务）和 #453（eess.IV，临床图像个例）范围排除；#465（eess.AS）从防御评测表核实有整块替换和组件消融，仍无等参数、等算力及同运行预算下仅替换 Mamba 的证据，不以整系统 RTF 配对不同实验的质量，不把它说成没有消融。普通 Cross 排除止于此三例，不把其余 43 个未逐项核题摘的榜位记为已排除。#483 只取防御审计指标与泄露风险限制，不取身份识别构造或复现。

## 机构具名事件与跨窗边界

- **Meta DINOv3**：[官方研究发布](https://ai.meta.com/research/publications/dinov3/)和[官方 Blog](https://ai.meta.com/blog/dinov3-self-supervised-vision-model)均标 08-14，核心是长训练中稠密特征退化及 Gram anchoring；支持官方发布，不用当前页面补造精确时刻。抽查 [ViT-7B 模型 API](https://huggingface.co/api/models/facebook/dinov3-vit7b16-pretrain-lvd1689m) `createdAt=2025-08-04T12:40:03.000Z`、`lastModified=2025-08-19T09:00:35.000Z`、`gated=manual`，只证仓库生命周期和访问条件，不证权重何时可取；不申请访问。[arXiv v1](https://arxiv.org/abs/2508.10104v1) 提交 08-13 18:00:55Z，晚于当年夏令时周三 14:00 EDT 截止，最早进 08-15 BJT 公告，不在本窗 CS 榜；不把提交日、Meta 发布日当 arXiv 公告日。[WRI](https://ai.meta.com/blog/world-resources-institute-dinov3/)是同家族领域应用，不另收。FAIR 论文流不由此稿签全。
- **Google Gemma 3 270M**：[Google for Developers 公告](https://developers.googleblog.com/en/introducing-gemma-3-270m/)正文及 JSON-LD `datePublished=2025-08-14`。作者的 [270m-it 元数据](https://huggingface.co/api/models/google/gemma-3-270m-it) `createdAt=2025-07-30T18:06:27.000Z`、`lastModified=2025-08-14T07:35:07.000Z`（15:35:07 BJT），SHA `ac82b4e820549b854eebf28ce6dedaf9fdfa17b3`。后者仅为制品变更，不是首次公开或所有制品的上传时刻。窄取 270M 规格的词表/主干预算、标准/指令及 INT4 QAT 交付；不做权重下载或横跨设备的续航推断。
- **Google Research CTCL**：[八月 Blog 月表](https://research.google/blog/2025/08/)夹 08-12/14/20；[08-14 CTCL 博客原文](https://research.google/blog/beyond-billion-parameter-burdens-unlocking-data-synthesis-with-a-conditional-generator/)明确链接同名 ICML 研究，其 [arXiv 2503.12347](https://arxiv.org/abs/2503.12347)和 [PMLR 正文](https://proceedings.mlr.press/v267/tan25g.html)已含 140M 条件生成器、差分隐私主题直方图、条件采样及消融。就已核机制只认同核心解说，不作新论文/新防护机制重计。Blog 说四个主实验数据集，早期论文题摘说五个领域，不由两者推新增实验。Google Publications 的日期史与 DeepMind 技术流另账。
- **Seed M3-Agent**：[08-13 官方论文条目](https://seed.bytedance.com/en/public_papers/seeing-listening-remembering-and-reasoning-a-multimodal-agent-with-long-term-memory)的当前 arXiv 链与本日 #314 同核心；当前链接不能证明 08-13 已公开可读同一正文。08-14 Daily 的前窗保留不动；本窗为首公开受阻，只记 #314，不列候选、不移动。只在可正常取得带可核时间的 08-13 同核心正文、同期可验证的直链/快照或等效发布记录时重开；当前网页或提交字段不能替早期公开证据。
- **Seed VeOmni**：[08-06 日报](../../06/README.md)已将 [2508.02317v1](https://arxiv.org/abs/2508.02317v1)归属 08-05，已处理 model-centric 并行配方与性能口径。实际恢复了[官方仓 08-05 11:56:22 BJT 的快照](https://web.archive.org/web/20250805035622id_/https://github.com/ByteDance-Seed/VeOmni)（HTTP 200，375,974 bytes，SHA-256 `2ea7de8f9bf8acffe4910ff10c0044e4a14e64990d580cd13e40ef427e7ff266`）：渲染的默认分支指向 `a189b9fa400104c3a534941971fc8ccdbb6bb710`，可见 `veomni/`、`docs/`、`configs/`、LICENSE 与列明 FSDP、DeviceMesh、Ulysses 及实验性 EP 的 README。只证源码树与并行说明至晚该时已公开，不据 README 反推 04-03 首发，也不把旧 README 的 UI-TARS 等同于后文 1.5 实例。[官方 08-14 Blog](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)保留为工程传播和 UI-TARS-1.5 示例，不作为仓库首次开放或可独立验收的新发布。[PyPI JSON](https://pypi.org/pypi/veomni/json)可见 0.0.1–0.0.3（04-02）与 0.1.0（09-19 08:34:59Z），无 08-14 文件；不能替代历史包内容。相对已归属机制不另计，本日只在能固定独立的新交付或新增对照时重开。
- **Baidu ERNIE**：[06-30 模型开源原公告](https://ernie.baidu.com/research/posts/ernie4.5/)已经指向标 `June 29, 2025` 的[同核心技术报告 PDF](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)，不把本日传播或另一个收录当模型/报告首发。[08-14 FastDeploy 2.0 官方 Blog](https://ernie.baidu.com/blog/posts/fastdeploy2.0/)有独立部署语义：混合部署借共享状态实现空闲节点拉取，PD 分离用周期负载汇报选择候选节点；作者表同时改量化、通信、缓存传输、MTP，不能把吞吐差归到调度一个因素。带 `2.0.0` 的 XPU 镜像是原公告点名制品，未取得不可变镜像 ID；精确 GitHub release 请求 429 即停，当前官方 wheel 索引只列 2.5.0，不拿它替目标历史包。先校准可采用的公告差额，不推实现与性能普适。
- **Qwen 国际托管子流**：[官方 Model Studio 历史日志](https://help.aliyun.com/en/model-studio/newly-released-models)国际段 08-14 确列 `qwen-omni-turbo-realtime`、`-latest` 和 `-2025-05-08` 及 `qwen-image`；中国主站段另在 08-13 列 `qwen-image`。日志支持区域托管标记，不是 05-08 快照产生新权重的证据；Qwen-Image 原 Blog 标 08-04。无新协议、模型或可归因设计披露，不重复纳入；不由国际段日期推各区域同时上线。

## D2F 论文与早代码定点

New #40 的 [2508.09192 v1 §§4.2–4.3、§5.3 Tables 3–4、附录 A.1](https://arxiv.org/html/2508.09192v1#S4.SS2)实际给出两类可区分材料：全局双向 teacher 与块因果 student 的非对称蒸馏（仅 masked 目标计算 KL），以及解码双状态、`cache-only` 对 `cache+pipeline`、独立噪声基线的受限对照。论文可以独立支持这些命题，不能由这一点证明 08-14 才首次公开。作者[仓库 News](https://github.com/SJTU-DENG-Lab/Discrete-Diffusion-Forcing#-news)把推理代码记为 08-08、训练管道记为 08-20；当前 README 同时描述蒸馏与流水，不能回填到 08-08。Mencius 的历史提交 API 已 403，不重试；正常定位 GitHub 首页的 08-08 Wayback 快照最近为 `20260129061659`，太晚，不代早稿。尚无可定日的 08-08 作者原件证明训练/对照此前未公开，故只记录 08-14 论文公告和可验证论文内容，暂不另计独立技术披露、不挪归属。仅当可读的早期固定 README/发布说明、同期完整稿或等效官方记录能界定同一命题时定点重开。

## 日频子流的实际边界

| 源 | 已读入口与日级停点 |
| --- | --- |
| OpenAI | [ChatGPT Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)实读 08-13 Plus connector 扩围／08-15 GPT-5 风格调整相邻；[API changelog](https://developers.openai.com/api/docs/changelog)可见精确日期查找未得 08-14 记录。实际恢复了[窗后 Research 首页](https://web.archive.org/web/20250815043721id_/https://openai.com/research/)（08-15 12:37:21 BJT，334,156 bytes），为 GPT-5 等精选，另链通用 Research Index；后者正常归档定位 `20250818015346` 亦在窗外，不当已读历史覆盖。08-13 connector 陆续放开没给逐用户时间，更不是新增工具机制。研究缺口只接受当窗官方目录或可定日具名原件。 |
| Anthropic | [Research](https://www.anthropic.com/research)与 Newsroom 当前目录；官方 Opus 4.1 标 08-05，具名[结束会话功能](https://www.anthropic.com/research/end-subset-conversations)标 08-15，只查其日期角色。历史 Research 最近 `20250814191154` 即 08-15 03:11 BJT，定位不作窗内快照。需要当窗可读 Research 目录或具名官方早证。 |
| Google／Meta | Google Research 月表与具名 Gemma/CTCL 已查；Google Publications 最近归档定位 `20250808151340`，DeepMind 新闻定位 `20251104150409`，均窗外。Meta 实取 [Research 首页 08-14 03:36:48 BJT](https://web.archive.org/web/20250813193648id_/https://ai.meta.com/research/)（HTTP 200，302,609 bytes，SHA-256 `09a7a5bb4473fcfa45aac6087f8dd427e0bc947165908e13cfda191a74c77229`），可读 V-JEPA 2、SAM 2、DINOv2 等选录，不是附日期的 FAIR 论文目录；DINOv3 和同家族 WRI 另按具名源核。剩余缺口是可定日学术流，不把项目首页、Blog 或模型卡替代。 |
| Qwen／DeepSeek | Qwen 官方 Blog 窗前回放 `20250813101436` 实取（11,338 bytes），首屏 Qwen-Image，定点原页 08-04／Image-Edit 08-19；另核 Model Studio 国际与中国日期段。DeepSeek [API 变更日志](https://api-docs.deepseek.com/updates/)实核 05-28 到 08-21 夹点无当日列项，该日志不代全部论文或仓库。 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog)实际正文目录，08-22 K2 再提速与 08-01 高速版为相邻标题；最近归档定位 `20260330170939` 窗外。另实读[官方开放平台回顾性变更记录](https://platform.kimi.com/blog/posts/changelog)的 08-01 高速版／09-05 新 preview 相邻段，无目标日列项。[Kimi-K2 官方仓默认分支提交接口](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2025-08-13T16:00:00Z&until=2025-08-14T15:59:59Z&per_page=30)按本窗 UTC 边界实取 HTTP 200、空数组。仅支持上述产品日志和具名仓查询的停止，不覆盖制品公开、其他分支/仓或历史研究流。 |
| Seed | 相同正式英文 API（`locale=en&publish_year=2025&count=20&page_token=0&order_desc=true`，`x-tt-locale: US`，[论文 type=1](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)、[Blog type=2](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)）均实取第一页 18 条、下一游标 20；论文 `PublishDate` 09-01／08-13，Blog 08-21／08-14／08-01，在这一按日期排序切片截停。只证两个可见子流，不代全体作者或每个代码对象。 |
| ERNIE | [官方 EN Research](https://ernie.baidu.com/research/)实查 19 个 `time[datetime]`，目标条目唯一 FastDeploy 2.0，邻条 09-12／06-30；旧技术报告链接及精确 release 止点见上。不把该目录当作代码时间流。 |
| Z.ai／MiMo | [Z.ai Research](https://www.zhipuai.cn/zh/research)抓取超时，`?page=2` 未能读出目录；历史定位虽返回 HTTP 200，正文报 `error.code=timeout`，不等于没有快照。公开上新页未构成 2025 当日切片。[MiMo 论文目录](https://mimo.xiaomi.com/papers/)可读 8 个文件名但不带日期，官网首页历史定位 `20251217122112` 在窗外。两者尚需具名固定制品或可定日官方流，不称零条。 |
| MiniMax | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog)和[Agent 技术页](https://agent.minimax.io/docs/techblog)实开；中文可见最接近日前/后的日期仅 01-15、10-27，非可按日的完整列表。News 正常历史定位 `20250723194241` 窗外；需本日官方历史列表或具名正文。 |
| 混元 | 按用户要求零访问、无替代、无覆盖结论。 |

## 实际触发的补检

以下只处理被本窗具名事实触发的原件，不把引用一篇会议论文、推理引擎或模型卡当作全站到期。没有为 MLA/量化 owner、Camel 用 llama.cpp 或 CTCL 的 ICML 身份另扫工程 release、会议评审或周频；未见需查独立规则/协议变更的触发。

| 触发 | 实际检查与处置 | 精确止点 |
| --- | --- | --- |
| Block、Cyc3D、RIZE 的同家族版本信号 | 本窗 v2 与各自 v1 的受影响小节、图或表；Block Figure 8 还复取两版原图并比哈希，RIZE 及 Cyc3D 核实新增的局部反证。 | 只采重要归因/条件差额；不向后扫描无关版，不把 v2 解释胜作新家族或重评分。#763 数值非零差，但止在专域范围排除。 |
| Google CTCL 博客、ERNIE 旧报告、DINOv3 另轨日期 | CTCL 的 PMLR 与旧 arXiv、ERNIE 06-30 公告所链同核心报告、DINOv3 官方发布与精确 arXiv 提交/公告角色。 | 不重收 CTCL 和 ERNIE 已有机制；不把后续 arXiv 或 HF 仓创建日当 DINOv3 官方开放权重时刻。 |
| VeOmni、DED 的前证及 M3-Agent 的首公开 | 恢复 VeOmni 08-05 官方仓历史页、PyPI 上传账；实读 DED 4/5 月固定 HF 卡；M3-Agent 核对 08-13 机构标示和本窗 #314。 | VeOmni 只在有固定新交付时重开；DED 仅新对照；M3-Agent 缺同期可读正文，不移既有隔离。 |
| FastDeploy、Gemma、D2F、LLMC+ 的关键制品边界 | FastDeploy 精确历史 release、Gemma 历史配置、D2F 早期 README/发布和 LLMC+ 精确 v1 的实现日期。 | 429／401／403 停止，不重走受限路径。FastDeploy 需不可变 2.0.0 制品；Gemma 需同 SHA 可读配置；D2F 需 08-08 当时内容；LLMC+ 需可定日且同一 kernel 的原件。已支持的公告或非硬件实验分开保留。 |

## DED 早期资料与当窗对照

New #395 [2508.09883v1](https://arxiv.org/html/2508.09883v1#S4) 是 08-14 BJT 公告，不是 NTele-R1-32B 首发。官方 HF 提交列表实得 [Preview 固定卡](https://huggingface.co/ZTE-AIM/NTele-R1-32B-Preview/blob/86e0deaf8538acf4017b8b81d62a221c9da398f5/README.md) `86e0dea…` 为 2025-04-21 10:11:45 BJT，已披露以 QwQ 为教师、按难度筛题、按轨迹差异选 965 条；[V1 固定卡](https://huggingface.co/ZTE-AIM/NTele-R1-32B-V1/resolve/a6630a4070bf0e201c3d4bbcbb449c1e6529d6cc/README.md) `a6630a4…` 为 2025-05-12 19:15:03 BJT，实读已列数学/代码各约 400 条并回链 Preview。卡表自报 release 日期与提交时间分账，不能用初始空仓或表内日期断定权重精确首时。8 月论文新增的跨教师与阶段对照已通过[独立晚批准入与证据](INDEPENDENT_LATE_ENTRY_20261123.md)，仅收这层差额；不把卡的模型结果和论文分数混报，不挪原家族日期。

## 独立日级交接范围

现有 23 项已实际落盘。既有 16 项已有[三处 PRE/实际 POST](INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)及[其余十三项独立证据](INDEPENDENT_EVIDENCE_20261123.md)；另有[晚批三项独立准入与证据](INDEPENDENT_LATE_ENTRY_20261123.md)和[Cross 定点准入与排除](INDEPENDENT_CROSS_20261123.md)。不重复已签必要证据，独立 DAY 待以下实际点检：

- 具名信号：点检 #459/#472/#483 实际必要证据（#483 限防御性评价）、#49/#395/#631 落盘边界、#729 归因修订与旧记录、#763 专域纠正只留来源附件、#505/#709 的不同撤回证据角色、#503/#731/#792/#817/#820 的关闭范围、#148 只存公告身份且不取风险机制。#600 的确切差额已独核。
- 普通排除的独立样本为九例：六个 New（领域迁用 #4/#348、领域预测 #322、综述 #219、评价人口绑定 #263/#430），三个 Cross（领域工程 #443、域外临床案例 #453、受限防御检测 #465）。未将其外推为全部 441 New、49 Cross、333 Replacement 或其他机构的普通排除均已核。机构里的 CTCL、WRI、旧 ERNIE 和区域托管是具名事件处置，不与九例混算；没有数据支撑给未逐项判定的记录编制普通排除分母。
- 覆盖按实际读取的日频子流与实际触发项分账；D2F #40、M3-Agent #314、VeOmni 各按证据角色停。缺少本日可读研究流的机构及异常制品只在上表指定原件可得时重开。混元、Catchup、访问限制不以替代访问补齐，不用于正面采用或“无遗漏”断言。
