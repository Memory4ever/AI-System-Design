# 2023-12-22 Daily：首批准入与归属

窗口：2023-12-21 BJT，UTC [12-20 16:00, 12-21 16:00)。检查：2026-12-09T22:22:00+08:00。

- [同期日程](raw/arxiv-schedule-20231219.md)：周三 12-20 20:00 EST = 本窗 09:00 BJT。CDX exact `arxiv.org/list/cs/new` [回执](raw/arxiv-cs-cdx.json)，重放 [04:49Z](raw/arxiv-cs-20231221044904.html)、[04:59Z](raw/arxiv-cs-20231221045945.html)、[15:35Z](raw/arxiv-cs-20231221153547.html) HTTP 200，标题 Thu 21；ID 和序号次序一致，New #1–337、Cross #338–389、Replacements #390–630，未扩成 630 个深审任务。
- [DataCite](raw/datacite-window-p1.json)：`client-id=arxiv.content`，DOI 月份 2312 与本窗登记区间，全 851 条、一页；按主题用 language model/transformer/attention、训练/并行/GPU、生成/diffusion/vision、Agent/工具/retrieval 初筛标题；并以实际历史榜具名题摘补检。不是 851 篇新稿；不代替 12 分类与机构覆盖。阳性 Lookahead：v1 12-20 02:55:15Z、最早 12-21 01:00Z、上界 03:29:31Z；同日实榜 #125。StreamDiffusion 的 v1 12-19 18:18:33Z，最早 12-20 01:00Z，登记 12-21 03:23:59Z，跨日所以只以新稿榜 #37 认 arXiv 日期。

| 具名原件 | 作者初筛 |
| --- | --- |
| #37 [StreamDiffusion v1](https://arxiv.org/abs/2312.12491v1) | 拟入选：交互帧输入节奏与串行去噪耗时不匹配；跨帧把不同去噪阶段组成批并以队列解耦，加上 CFG 近似与去重复各有不同代价，改变图像流设计（Ch24）。原项目释版另计事件。 |
| #114 [Frontier distributed training v1](https://arxiv.org/abs/2312.12705v1) | 拟入选：把 TP/PP/分片 DP 分别调参后组合，并用 Frontier 的大规模实跑直接考察不同通信族/模型工作点；不能只用参数规模判断合适并行策略或训练到收敛（Ch36）。需核先前项目稿。 |
| #125 [Lookahead v1](https://arxiv.org/abs/2312.12728v1) | 拟入选：以 trie 检索提出共享前缀的多分支，目标模型实际核验后才提交；有助比较 draft 来源、树开销及命中不足的回退（Ch48）。不与同名 lookahead decoding 混记。 |
| #286 [GR-1 v1](https://arxiv.org/abs/2312.13139v1) | 拟入选：视频预训练的未来图像目标可在带状态/语言的机器人微调里与动作头共同训练，重新考虑缺动作标签的视频是否能改善动作数据使用。明确非纯未来帧生成性能（Ch26）。 |
| #325 [DMD v1](https://arxiv.org/abs/2312.13252v1) | 拟入选：相对深度扩散无法消除未知成像尺度；显式 FOV、合成 FOV 增广与 log-depth 让室内/室外共享输出表示具备可比条件（Ch23），不等通用视觉模型无条件知道绝对尺度。[作者目录](https://deepmind.google/research/publications/63604/) 标 12-20 且转链本文，尚不是更早可日期化同版正文；arXiv 实榜 + 单日组合（12-21 01:00–03:42:10Z）可确认。 |
| #7 [PowerInfer v1](https://arxiv.org/abs/2312.12456v1) | 早稿代表排除，不重复收首发。[IPADS 的 12-19 PDF](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf) 与 [作者项目 12-19 release 日志](https://github.com/seanslab-org/PowerInfer/blob/main/README.md) 已记核心稀疏 CPU/GPU 设计；本窗确有 arXiv 上架，需点查重要修订信号而不重新计首发。 |
| #271 [Radiology Report Error-checking](https://arxiv.org/abs/2312.13103v1) | 代表排除，领域医疗文本查错对照的结论跟特定报告和标注走，题摘未显示 LLM 系统或评测通用机制增量。 |
| #189 [RadEdit](https://arxiv.org/abs/2312.12865v1) | 邻界待判：题摘的多 mask 编辑若只是生医分布变更，不应绕进主线；若用于隔离模型误差的可迁移控制，应指明与现有评价机制差异，尚未定案。 |

## 首批校准后的增量

- [#87 sequential ICL](https://arxiv.org/abs/2312.12655v1) 吸收[独立校准](CALIBRATION.md)的新增意见：原榜为 New；小型 GPT-2 对无文本递归函数族表现出序列 ICL，而标签置乱的程度改变有效证据，必须限定函数族和未遭置乱的监督，不等于无标签推理。已进证据。
- [#36 InstructVideo](https://arxiv.org/abs/2312.12490v1) 拟准入：把完整采样链上的奖励微调改为加噪编辑后的后半段 rollout，以稀疏时序段的图像奖励指导视频；改变训练计算与时序信用分配。图像评分器不能证明时序一致，需在 exact v1 对照权重、计算与质量。作者项目页所列 CVPR 接收不作早稿时钟。
- [#242 AgentCoder](https://arxiv.org/abs/2312.13010v1) 拟准入：用独立角色提出测试，将测试执行反馈给生成器并迭代；要验证较单模型/联合生成，分责是否提供真实独立验证，不能用自测通过代替外部正确性或权限保证。仅复核软件质量评价与防御性隔离，不复现攻击或不可信程序。
- [#337 Emu2](https://arxiv.org/abs/2312.13286v1) 拟准入：以自回归目标在交错序列上共享理解和图像生成的上下文，视觉提示可以作为推理时示例；需 exact v1 分开规模、训练数据、输出解码和示例泛化，不以 37B 或榜单单独准入。
- [RadEdit](https://arxiv.org/abs/2312.12865v1) 吸收独立异议，当前关闭：多 mask 具有编辑约束，但论文所列 shift 和诊断证据绑定胸片病变、器械共现，未见在一般模型评价中的可迁移对照；若正文出现明确非医主对照才局部重开。
- [Frontier Inria 年报 2023 §10 / [65]](https://radar.inria.fr/rapportsactivite/RA2023/tau/TAU-RA-2023.pdf#page=45) 的 09-26 对应 [HAL 档](https://inria.hal.science/hal-04393799) 的 `publicationDate_s`，不是已证正文公开。[HAL API 字段](https://api.archives-ouvertes.fr/search/?q=halId_s%3Ahal-04393799&fl=title_s,submittedDate_s,releasedDate_s,publicationDate_s,files_s,docType_s,version_i) 实返回一条 v1，submitted 与 released 均为 2024-01-15 08:54:07，没有 files_s；[实验室公开索引](https://www.lisn.upsaclay.fr/publications/optimizing-distributed-training-on-frontier-for-large-language-models-2/?lang=en)的日期为 2024-01-17。09-26 一项不是第二个已证早公开；维持有实榜支持的本窗 arXiv 归属，不宣称全站绝无较早展示。

## 机构恢复（BJT 12-21）

- OpenAI [官方 RSS](https://openai.com/news/rss.xml)逐条解析至末（1450/1450），12 月最后可证 Research 相关日期是 12-14；[12-22 BJT 01:30 Research 快照](https://web.archive.org/web/20231221173022id_/https://openai.com/research) 200，实际为 Research index，也有 12-14 日期块。限已验入口。
- [Anthropic Research](https://www.anthropic.com/research) 200 为现行页；[12-20 旧 Index](https://web.archive.org/web/20231220125356id_/https://www.anthropic.com/index) 200 且实际呈现 12-19 条目，但捕获早于本窗，不能作当日全覆盖。
- [Google Research 月博客](https://research.google/blog/2023/12/)和 [DeepMind publications 第 8 页](https://deepmind.google/research/publications/page/8/) 200；当期查出 DMD 技术身份，继续日期限定论文核查，不拿前后博客的时间替论文。Meta、DeepMind、Moonshot、Seed、Baidu、MiniMax 的旧主入口在 12-20～22 UTC exact CDX 滤 200 无捕获；现行入口 200 不等于同期档案。

### 五家机构的定点止点

各项按 BJT 12-21（UTC [12-20 16:00, 12-21 16:00)）限定。当前目录号、工件提交与旧技术发布不是同一个时钟：

- Google：实取 [12-21 13:52:57Z 同期 Pubs](https://web.archive.org/web/20231221135257id_/https://research.google/pubs/) HTTP 200，25,070 bytes，SHA-256 `f42936e2e9ce44739e7bc5cb20819ce069148d307c8a37a5b005c1b82c9673bc`；标题真实为 Publications，15 个独立条目链接，显示第一页（有第 2、3 页及更远导航），年份多为会刊级，不是逐日发布表。官方 [12 月 Blog](https://research.google/blog/2023/12/)可见 12-19 VideoPoet 和 12-22 年度综述，非每篇论文的公开日。[DeepMind Pub 第 7 页](https://deepmind.google/research/publications/page/7/) 的 DMD 原目录 12-20 日期单独保留，与当窗已验证 arXiv 确版不混；第 8 页落到 12-10 至 11 月。只在有带原始日期的历史日档/具体旧出版物时补。
- Meta/FAIR：[当前 Blog 第 9 页](https://ai.meta.com/blog/?page=9)实见 2026，定点旧档 CDX 空结果不保证本窗历史索引完整；旧目录或具名在窗研究原件才重开，当前页榜单不替历史日档。
- Moonshot：[现官方开放平台博客](https://platform.kimi.com/blog)可见清单尾到 2024-05-29。组织旧站仓和 [Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)的官方 commits API 同一 UTC 日切均 200 空、无下一页；只证两仓返回，缺旧消费者端技术发布档，不以平台博客与仓互代。
- Z.ai：[官方 Research](https://www.zhipuai.cn/zh/research)可读而无 2023 索引；ChatGLM3 官方分支日切 200 空，ChatGLM3-6B/32K/Base 主支工件 API 200 条数 45/14/20 均无窗内条目。CogVLM 官方分支两项 [e4ee77f](https://github.com/zai-org/CogVLM/commit/e4ee77f3b528061515fc9712d8ee6bbac34b698d.patch)、[a39ea6e](https://github.com/zai-org/CogVLM/commit/a39ea6e7be7d78da75affa855ea31139b8680f62.patch) 切到确切补丁，只互链中英 README、更新文档显示名且目标不变；父版已有 12-15 CogAgent 发布文字，不把导航当新模型训练、端点或证据。旧 Research 只随具名日期原件恢复。
- MiniMax：[现 Research](https://www.minimax.io/blog)未呈本窗切片；[发行人里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=246)仅能给 2023/2024 模型序列近邻，不提供 BJT 12-21 的论文或机制发布。沿用旧入口 exact CDX 200 空的范围，不当缺档之外的断言；仅待具名同期技术公告/索引。
- [Qwen 主支 BJT 21 日](https://github.com/QwenLM/Qwen/commits/main/?since=2023-12-20&until=2023-12-22)确认 [#840](https://github.com/QwenLM/Qwen/pull/840) 合入；[feature commit 508acde 的原 patch](https://github.com/QwenLM/Qwen/commit/508acdeb88325a20c6bf47b696cefc56ae8215f6.patch)仅两份 README，声明示例安装 `openai<1.0` 并把 shell 示例由 sh 改 bash。明确局部文档排除，不由约束声明推断新 API 机制、测试或兼容结果。DeepSeek [LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-20&until=2023-12-22)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-20&until=2023-12-22) 和 [ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-20&until=2023-12-22) 三页实际 200 无提交，限指定分支；[ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-20&until=2023-12-22)返回 #637 及子提交均为 BJT 12-22，窗外。
- [Seed 历史 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)使用 US/CN 头与论文/博客两类型，共四次 200：US 论文宣称 12 返回 11、最新实际对象 12-12 Vista-LLaMA，无下一页；CN 论文宣称 12 无明细，两博客路径均未返回 2023 对象。差额及当期博客不归零。[小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首个 MiMo 于 2025-04，对该来源不适用；混元继续暂停。
- [千帆 12-21 官方逐日表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)拟作为一个产品版本家族：标注/审核/验收可分角色；创建评估任务与查询详情显式区分结果数据类型、bucket、路径，旧 `datasetName` 移除但公告保留旧调用兼容；模型/版本查询增加 `trainType`，发布新版本时使用它有独立规则。拟审的设计差额是人工审核职责与评估产物、模型基座如何成为显式发布条件，不推断实际 ACL、审批强制或运行正确。ChatGLM2-6B-32K、Fuyu/Yi 接入是平台工件接入，不重计模型算法；SDXL 参数是同家族局部输入配置，非新生成机制。上述产品变更不代旧 ERNIE Research。

PowerInfer 不重计：已读 [IPADS 15 页原稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf)和[当窗 15 页 arXiv v1](https://arxiv.org/pdf/2312.12456v1)，针对 §5–6 的 hot/cold 放置、neuron-aware 算子和 ILP、§8 的高低端 PC、量化、消融及精度表定点两遍对照；核心方法、关键表和条件已在原稿，版式、脚注与几个措辞变化不构成新采用命题。没有做逐字等同声明。

主对话已完成[第二批独立准入](CALIBRATION_SECOND.md)：三篇有效限缩；千帆只入评价结果存储接口，角色、模型接入与其他字段不据此建运行结论。

## 触发与重要修订定点

- StreamDiffusion 论文由原榜 #37 确认本日公告；[PyPI 原始包日期](https://pypi.org/pypi/streamdiffusion/0.1.0/json)为 UTC 12-22 03:24，GitHub [v0.1.0 正式 release](https://github.com/cumulo-autumn/StreamDiffusion/releases/tag/v0.1.0)为 UTC 12-28 14:34，两者另有时钟，不是 BJT 12-21 的发行证据。仓作者的同期公开说法见 [12-22 报道保留的原消息入口](https://gigazine.net/gsc_news/en/20231222-streamdiffusion/#:~:text=December%2021%2C%202023)；不把所见提交作者时间当仓公开时间。TensorRT 因论文实验和编译配置定点核 [v0.7.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0)，release 原字段 UTC 12-20 08:38:28，换算 BJT 仍是 12-20；它是另一具名项目，论文里的 TensorRT 加速不能默认是这个 LLM 版本，不在本窗新增。
- GR-1 的 [ICLR 2024 proceedings 同题](https://proceedings.iclr.cc/paper_files/paper/2024)可识别身份，但不提供 2023 公开时钟；OpenReview 原论坛挑战、另一版官方 API 403、Wayback availability 当次 503，均不能判没有早正文。只在能取得具体公开时钟/正文后局部重开，不拿 conference 年份替代。

### GR-1 同核心公开定点已闭合

- [GH Archive 11-27 07Z 公共原档](https://data.gharchive.org/2023-11-27-7.json.gz)实解析 main PushEvent `33638801596`，`public=true`，2023-11-27 07:30:26Z，head `58c2aca01c536bef8232ca35fe8748084efb821c`。[确版项目 HTML](https://raw.githubusercontent.com/GR1-Manipulation/GR1-Manipulation.github.io/58c2aca01c536bef8232ca35fe8748084efb821c/index.html)真取 200/9,461 bytes，SHA-256 `cc06dc39346c3dbf6c50beb765ae8c1d1e2edb05f29a25cac5c98b5d1430b0b6`；同题且明示语言/影像/机器人状态输入、预测未来图像和动作、视频预训练再以机器人数据微调，含 CALVIN 88.9→94.9、未见场景和低数据量方向。这不是只有题名的活动，也不使用私仓 author date。[次日原档](https://data.gharchive.org/2023-11-28-10.json.gz)公共 PushEvent `33678350686` 绑定另一份同核心页面。历史 Pages deployment 只给资源绑定，旧 status 现显示 inactive，不作当时 HTTP 可达的唯一证据；以公共仓事件及确版为准。
- [GH Archive 当窗 02Z](https://data.gharchive.org/2023-12-21-2.json.gz)公共 PushEvent `34326576484` 在 02:34:32Z 把 [项目初版 PDF](https://raw.githubusercontent.com/GR1-Manipulation/GR1-Manipulation.github.io/43ae4df09b15208bfb43887df7fe22da6e91465c/static/paper.pdf) 推到 main；实取 SHA-256 `e981f973a201ac42e6b093b9adcf433c01141af4da1279581a250914ab7e6d59`，不同于当窗 [arXiv exact v1](https://arxiv.org/pdf/2312.13139v1) `2282d776c49503bdd355a272e20c3b7fceec3933b0be30c9cf338e0cdd5a2edd`，不说逐字相同或哪份全球最早。12-20 Pages 绑定的 [9f97615 页面](https://raw.githubusercontent.com/GR1-Manipulation/GR1-Manipulation.github.io/9f976158e855138cb94969d8836974b1ca348003/index.html)还含训练/预测的消融说明；在这条已有公开机制和主结果对照下，不按新载体重计。OpenReview 两个公开 API 重试仍 403，但不再阻塞本窗去重；只有具名材料带足以改变结论的新反侧才重开，不新建窗外日报。
- 翻此日原榜 #390–630 的替换段标题，以基础模型/RAG、数据处理、生成、推理和版本信号作主题过滤；选 #503、#526、#527、#545 的确版和上版直接定位核心表。不将 241 个替换稿变成深审队列，也不对范围外安全攻击条目复现。
  - #503 [RippleEdits v2](https://arxiv.org/pdf/2307.12976v2) 比 [v1](https://arxiv.org/pdf/2307.12976v1) 新增 §5.3 / Table 7 的分型（保原答案、拒答、错误改写）及分模型例；重要修订，不重复评分。错误分布只取失败子集，见日报 §4。此前已有评价定义和六项覆盖，本次不是首发。
  - #527 [Data-Juicer v3](https://arxiv.org/pdf/2309.02033v3) 比 [v2](https://arxiv.org/pdf/2309.02033v2) 新增 §7.3 工业 case；原 §7.2 处理效率、fusion 数字、Ray/Beam 加速对照及 quality classifier/保留率已在 v2（部分从附录移入主文）。新增部署使用描述做局部重要修订对照，不据此授厂商生产吞吐、归因或新算子。
  - #526 [RAG Benchmark v2](https://arxiv.org/pdf/2309.01431v2) 比 [v1](https://arxiv.org/pdf/2309.01431v1) 重新组织四种能力说明、错误解释及 AAAI 排版，四任务划分与关键反事实 Table 7 的三行数值相同；现有差额未改变评价或结果，不重计正式出版/首发。#545 [TRAMS v3](https://arxiv.org/pdf/2310.15494v3) 比 [v2](https://arxiv.org/pdf/2310.15494v2) 增案例；WikiText-103 的 PPL、层选择与 Table 2 额外内存/时间原已披露（3529/3719 MB、33.27/49.55 s）。新增单例低频词可解释性不足以授更低服务成本或新选择策略，局部排除。

## New 与 Cross 的主题补筛

重读同期 [04:49 UTC 实榜](raw/arxiv-cs-20231221044904.html) New #1–337、Cross #338–389 的 389 个标题/分类位置。按来源清单的 12 类交叉标签筛语言/视觉模型，扩散、编辑和世界模型，GPU/加速/压缩、训练与数据，检索/推理/评价；再浏览低关键词匹配的邻位。41 个有目标标签的 Cross 标题复看，详细题摘只打开实际信号项；它们不是 389 个深审单位。下列新增拟判以原榜完整题摘为据，精确 arXiv 窗外早稿另做去重；不复计已校准项。

| New | 拟准入：约束与拟核增量 |
| --- | --- |
| #6 [Can It Edit?](https://arxiv.org/abs/2312.12450v1) | 只做从头代码生成测不到既有代码局部变更；核源语义保持与要求完成各自如何判，以及训练监督与验收是否混杂（Ch66/81，限正常代码质量）。 |
| #9 [PETAL](https://arxiv.org/abs/2312.12458v1) | 全模型适配不等于可用预算内指令分工；模式分解和指令专家在同一配方共存，核固定可训练量与是否分离路由收益（Ch23）。 |
| #17 [MaskINT](https://arxiv.org/abs/2312.12468v1) | 把全帧编辑拆为稀疏关键帧编辑和并行掩码插帧；核未编辑中间帧保留的结构条件、整段费用与编辑时序（Ch24）。 |
| #21 [Quantized LLM on Smartphones](https://arxiv.org/abs/2312.12472v1) | 短测速度不代表热稳态；具名 iPhone 测试有温度和交互速度，核控制条件、持续速度与热降级，不由隐私动机判实现（Ch56）。 |
| #33 [Adaptive Guidance](https://arxiv.org/abs/2312.12487v1) | 全程双路 CFG 非唯一；按对齐程度省无条件分支及复用历史分数是不同近似，核分别牺牲什么及成本计数（Ch24）。 |
| #41 [Fixed-point Inversion](https://arxiv.org/abs/2312.12540v1) | 反演不是把采样方向翻过来即可；固定点迭代处理隐式条件，并区分潜变量编解码不一致与数值误差，核收敛、真图还原及编辑的对照（Ch24）。 |
| #89 [ECLIPSE](https://arxiv.org/abs/2312.12659v1) / #91 [MCD](https://arxiv.org/abs/2312.12661v1) | 两个家族：前者共享文本 encoder、动量视觉 teacher 与部分可见 student 的计算分工；后者改随机增广与文本对的连续错配目标，不再把所有视图当等正例。各自核对照和误失真，不按同日相似标题合并（Ch23）。 |
| #105 [Multilingual Instruction Tuning](https://arxiv.org/abs/2312.12683v1) | 英语强底座的多语迁移不能由任务均值替代；明确输出语言匹配任务与结构化任务对多语 SFT 的敏感性不同，核固定数据和语言组的反侧（Ch30）。 |
| #127 [Few-Shot VLM Adaptation](https://arxiv.org/abs/2312.12730v1) | 少样本训练不等少标签使用；既有方法为调参消费大量验证标签且分布漂移时可输无适配零样本，核口径和方法本身对照（Ch66）。 |
| #135 [Cached Transformers](https://arxiv.org/abs/2312.12742v1) | 将可学习递归状态给后续注意力，不是把相同历史 KV 搬缓存；核容量、梯度跨段怎样处理及历史丢失代价（Ch22）。 |
| #139 [ALMANACS](https://arxiv.org/abs/2312.12747v1) | 解释带来的人类可读性不等独立行为预测；解释加给另一个预测器后才能与无解释对照，核评测人口和反向结果。只留防御性评测边界（Ch66）。 |
| #165 [All but One](https://arxiv.org/abs/2312.12807v1) | 删除只是降低目标生成，不是维持原能力；核分别约束条件引导和无条件漂移，切开移除、内容迁移和全局保真，不授策略规避或原训练数据被删除（Ch24）。 |
| #176 [Turning Dust into Gold](https://arxiv.org/abs/2312.12832v1) | 丢掉错误推理链可能丢掉反侧；分角色消费正确和错误轨迹，核训练与推理两侧具体各用哪种信号、采样预算和任务边界（Ch32）。 |
| #238 [Accelerator-driven Data Arrangement](https://arxiv.org/abs/2312.13000v1) | GEMM 局部算效不等整模型 DRAM 流量；根据 kernel 大小组织布局并计入非 GEMM 数据移动，核加速器假设、基线和实测/模拟边界（Ch49）。 |
| #251 [ReMaKE](https://arxiv.org/abs/2312.13040v1) | 多语言更正不必改模型权重；检索跨语言版本再放入提示，核与参数编辑的局部性/泛化是否同义，以及检索未命中（Ch76）。 |
| #256 [Quantifying Bias in T2I](https://arxiv.org/abs/2312.13053v1) | 只计指定群体差异不足以验证开放域分布；区分漏生成与额外生成，对人工引入偏差的已知变化做有限度量核对（Ch66）。 |
| #313 [DSFormer](https://arxiv.org/abs/2312.13211v1) | 稠密低秩并非唯一可部署近似；小稠密因子乘半结构稀疏因子并以任务损失联合调，核使用的权重布局、实用 kernel 和压缩/延迟（Ch49）。 |
| #322 [MuLAN](https://arxiv.org/abs/2312.13236v1) | 固定全局噪声日程的等价性不直接适配输入依赖逐维噪声；核 ELBO 适用条件和作者 density 结果，不以 likelihood 等视觉偏好（Ch24）。 |
| #328 [dIR](https://arxiv.org/abs/2312.13264v1) | 将非结构文本抽取成可 SQL 消费的有损列式表示，改检索与计算的职责；核抽取误差、查询分母和私有评测可复查性（Ch76）。 |

代表排除和反侧：#38 CodeLL 是 71 仓版本差数据资源，题摘未显示模型/时间验收方法的实测改变；#104 Mini-GPTs 仅以不同域剪枝报告局部适配，缺新规划或等约束比较；#80 RealCraft 题摘主要为有限局部编辑可视展示，未见能修正所审关键帧/时序结论的独立证据；Cross #362 传统 ASR 格图多分类模型重评分只解决固定候选空间，#363 低资源 ASR continued pretraining 比较未报告通用模型的迁移/部署机制；#343 医药综述和 #371 放射数据均不由模型名扩回暂停应用范围。#30 SCoTTi（通用视觉端训更新阈值）、#188（联邦训练/推理共享资源）和 #317 StableKD（图像分类的分块蒸馏）另作转用信号，需核是否有可转移计算/稳定性而非仅邻域指标；#312 LlaMaVAE 需核连续潜变量/逆流监督有无独立证据，不由组件叠加准入。安全信号 #34/#122/#131/#282 仅作防御性范围复核，不记录攻击操作；未判不归零。

两项 Books 已有 [实际独立 POST](BOOKS_POST.md)。本节新增拟选及两条已有重要修订交非作者，不重做就绪五项、不把其余范围写成全榜零。混元仍暂停。

### 最后具名束与代表处置

前表的六项编辑/预训练、#127、四项配比/状态/布局和五项评测/检索已各有独立回执并进入 §§3–4。[#328 dIR 反侧](CALIBRATION_EVALUATORS_AND_RAG.md)维持排除：11,967 是私有商品数，不是评测查询分母；§5 丢弃超限字段也不可能让下游 SQL 恢复未知属性。

- **#165 [All but One v1](https://arxiv.org/html/2312.12807v1)** 拟窄准入：只取 SD1.4、T1 和 Fig. 4 有目标抑制与同 seed 结构保真相冲突的防御性比较。论文方法同时约束条件与非目标漂移，保真和抑制不能合成同一排名；代理误报、不同停止点与同 seed 不等当真值，不支持普适移除、安全保证或提取操作。Ch24 日报反侧，不先改书。
- **#188 [FedLS v1](https://arxiv.org/html/2312.12863v1)** 拟核版本/准入：当日 New v1；[v2](https://arxiv.org/abs/2312.12863v2) 的 06:30:46Z 是提交，不作本窗新事件，[作者机构正式会稿](https://research.ibm.com/publications/federated-learning-while-providing-model-as-a-service-joint-training-and-inference-optimization)为 INFOCOM 2024。额外实取两版 HTML，两个 SHA 不同，但结构化提取的正文段/标题/表单元/图注 209 块同序，无可见实质差；不声称 PDF/图像逐字节相同。v1 §§IV–V 将训练参与、下载、推理服务率和新鲜度联立，评测为单服务器 RTX 3090 GPUs 上 CNN、模拟 100 非 IID 客户、Poisson 到达。到达率 15 的 CIFAR-10 优势只对手写资源均分基线，Fig. 5 是单客户队列，不是尾延迟、实网或 LLM 保障。定点判断明确版本陈旧与排队取舍在这组条件下是否足以准入。
- **#317 [StableKD v1 PDF](https://arxiv.org/pdf/2312.13223v1)** 拟准入：先分块蒸馏并逐步重组，不把最初训练稳定等同最终模型。§§5.1、5.2、5.4 与 T5 在 60 epoch 的普通 KD/只分块/分块再重组为 76.19/77.26/79.39，200 epoch 为 78.07/77.23/79.46；只分块从领先变反退。Fig. 6 的 5× 是 200→40 epochs，不是同硬件墙钟；T1/T3 另有视觉 Transformer，不能写所有证据都是 CNN，亦不借 2024 v2。教师前向、特征和重组仍计成本，有限视觉蒸馏仅日报。
- **#30 [SCoTTi v1](https://arxiv.org/html/2312.12483v1#S4)** 代表排除。确有可学阈值，不是不存在机制；T1 用未冻结总 FLOPs 计节省，Fig. 4 的 ResNet56/CIFAR100 固定与可学习阈值比较还随优化器改变，低 FLOPs 端退化。受测增量不足以改变现有训练栈的算子、同终态墙钟或重启选择，不拿 86.44% 代理代实机净收益。
- **#312 [LlaMaVAE v1](https://arxiv.org/html/2312.13208v1#S4)** 代表排除。确版使用 sT5/LLaMA7B 768 维，与 Optimus 的 BERT/GPT2 底座不等；T6 路径平滑在 Wiktionary 反退，T8 独立留出的字典任务与 T9 全目标数据拟合不混。现有对照不能隔离连续潜变量/可逆桥自身带来的可控性，词表短文定义不是开放生成；不从可逆函数推任意语义可逆。

安全信号仅作防御证据分层：#34 梯度反演以恢复质量为对象，不保重建方法；#282 核身份与边界，自动攻击路径生成不纳入，不保配置、复现或利用路径。#122 PIPD 的题摘及结果对象是指定视觉分类数据、已标记评测的筛查 TPR/FPR，作为防御范围邻项，不能由这组已知污染换算 LLM 数据或任意开放分布的误报；该专用基准不进入主线。**#131 [ForgetFilter v1](https://arxiv.org/html/2312.12736v1#S3)** 有直接 LLM 数据选择反侧，送窄独立核：Fig. 5 GPT2-M 缺明显遗忘差距，T1 的筛查 F1 及它对类别/比例的敏感性不同于 T2 的输出和 QA F1。混合列的下游微调/再安全微调/筛查组（输出代理/QA F1）是 `.53/80.7`、`.02/71.7`、`.08/79.4`，不是同一最优；§3.2 又未用 harmfulness 验证输出类风险。只采防御选型、额外训练筛查费用和假阴性/性能取舍，不提供诱导、规避实例或泛化安全保证。

## 千帆同日邻发的处理

消费[主对话独立原表复核](EVIDENCE_REVIEW_SECOND.md)，维持一项评价结果存储 API：请求与详情字段位置、旧参数兼容是文档声明，SDK 0.2.4 的 wrapper 不宣称实现新三字段。其他 12-21 具名条目均只按可见差额处理：

- 预置和访问 Fuyu-8B、Yi-34B-Chat 是平台发行/入口，不更改已有权重机制或作者论文日期；ERNIE 外部 Research 也不能由此补齐。
- ChatGLM2-6B-32K 加作 SFT 基座、混合语料入口和高级参数未披露新的混合比例/调度或受控训练结果；不是监督或训练系统增量。
- 多人标注列标注、审核、验收角色，未披露强制状态迁移、权限校验、审计或产物版本递交，不能认证治理实现；不与评价结果存储合成一个端到端成立的权限链。
- SDXL 的中文输入、`seed`、`cfg_scale` 与 style 等是声明的产品条件参数，不是新采样算法或复现保证；`trainType` 则仅显式标示基础模型元数据和版本发布用法，未提供模型兼容或血缘执行证明。

这些代表排除限该日产品公告及独立回执；有同期、确版的执行契约或可核对照改变上述结论才逐项重开。
