# 2025-04-18 机构来源切片 B

作者：主线程 Codex。北京 2025-04-17，UTC `[2025-04-16T16:00Z, 2025-04-17T16:00Z)`。本文是实际来源及作者判断，不是日级独立验收。

## Meta FAIR：合发公告和子项分开

从 [官方五项公告](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)找到精确 slug。Availability 只作定位；实取[官网 04-17 16:39:13Z 原样回放](https://web.archive.org/web/20250417163913id_/https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)，gzip 解包 187,060 B，SHA-256 `0e1dc1940450f1af933537a97e6316c00ef207010c994ab536a99ef72df75836`。实际可见五项说明，包括 Perception Encoder、Perception LM、Locate 3D、BLT 模型权重和 Collaborative Reasoner；页面标 `April 17, 2025` 无时区，真正存档已是北京时间 04-18 00:39:13。[AI at Meta 同五项官方传播](https://www.linkedin.com/posts/aiatmeta_from-object-localization-to-3d-spatial-activity-7318673372731559936-BDNi)原始 JSON-LD `datePublished=2025-04-17T16:35:06.414Z`，同样在右界之后（只比较同一发布族，不继承次日覆盖）。这不是能断言官网在右界前从未可见的证据；仅公告的无时区日字段在此有实际窗边冲突，不把五条并发为本窗论文。

- **PE / PLM：** [PE 官方研发页](https://ai.meta.com/research/publications/perception-encoder-the-best-visual-embeddings-are-not-at-the-output-of-the-network/)和 [PLM 官方研发页](https://ai.meta.com/research/publications/perceptionlm-open-access-data-and-models-for-detailed-visual-understanding/)分别有实际摘要、发布日级卡与可下载入口。PE 是中间层表征与任务适配，不是 PLM 的视频数据收集；位置是同族 [2504.13181](https://arxiv.org/abs/2504.13181v1) 和 [2504.13180](https://arxiv.org/abs/2504.13180v1) 各自工件。同窗公告可见性不等具体 PDF 首现，各需在 16:00Z 前的具名正文实页或明确发布字段才能进本窗；不取更晚修订的标签数值反向灌入。
- **Locate 3D：** [技术页](https://ai.meta.com/research/publications/locate-3d-real-world-object-localization-via-self-supervised-learning-in-3d/)和 [项目说明](https://locate3d.atmeta.com/)披露传感点云、二维特征投到三维、掩码式表征学习、语言条件框／掩码。列表卡较早显示 04-16，官方详情 04-17，后来 [arXiv v1](https://arxiv.org/abs/2504.14151v1)有独立公告。只在取得落本窗官方同工件时重开；不据任一日级卡推整个系统在真实环境执行可靠。
- **BLT / Coral：** BLT [早期正文](https://arxiv.org/abs/2412.09871v1)与本次发布的 [模型权重](https://huggingface.co/facebook/blt-7b)分开，本窗不重计旧机制，只在有权重实际按版本发布时标时重判；不能把卡片路径的 7B 名和公告 8B 用于倒推发布时间。Collaborative Reasoner 的 [研究页](https://ai.meta.com/research/publications/collaborative-reasoner-self-improving-social-agents-with-synthetic-conversations/)实读项目目的，作者 [代码 README](https://github.com/facebookresearch/collaborative-reasoner/blob/main/README.md#updates)也写日级 04-17 初版，但未给可判窗的公开时间。各自需可定本窗的具名原件或发布，不把五项联发时点当各工件部署。

### 合发正文的贡献筛选

回读[当期实档](https://web.archive.org/web/20250417163913id_/https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)与[官网同一正文](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)的五个实际段落。它**不是纯公告标题**：Locate 3D 说明二维特征升到点云、3D-JEPA 编码及语言条件框／掩码的职责；只支持目标定位机制线索，不能把宣传示例当导航、抓取或完整闭环证据。Collaborative Reasoner 说明双角色多轮提出／改变意见并求共识、自协作合成训练轨迹，以及 Matrix 承载推理数据生产；共识不是独立正确性，公告也不隔离额外推理量、训练成本或角色重合的影响。两段均有项目主线增量线索，不能按产品重发或单列型号作贡献排除。PE/PLM 的模型和数据线索分别保留，BLT 只分辨旧机制和新权重事件；合发本身没有可与这五个对象叠计的第六项独立机制。

**本窗处置（复核修正）：** [Report 合同 §3](../../../../../docs/REPORT_CONTRACTS.md#3-候选与判断)明定只标日则用官方公开日期。官网正文与同一原样回放均标 04-17，采用该日，不要求同一时分。右界之后的抓档只证明至迟可见，视频字段只属于视频对象，并非同一正文的反向首发证据；因此更正本文件开头把这种差异当正文日期冲突的旧判断。官文作为单次技术披露按 2+2+1=5 纳入、标准审阅、仅报告。各子对象仍各等对应 PDF、代码或权重的可定日公开记录，不用合发推逐件可下载，不改已有归属，不采用公告聚合数字或进入 Books。

## Seed：实际目录及 UI-TARS-1.5

核相邻日期共用的同一公开 [目录接口](https://seed.bytedance.com/api/get_article_list_v2)原始响应，按 `publish_year=2025`、`order_desc=true`、`count=20` 与公开前端语言 `US`。论文三个 token 页 `0/20/40` 得 18/20/19 条，跨本窗的具体带英文卡先是 04-22 Prompting Depth Anything、后是 04-15 Seedream 3.0；博客 `0/20` 得 15/18 条，本窗 04-17 唯一具名英文研究卡 UI-TARS-1.5，紧邻 04-16 Seedream 和 04-22 下一张目录卡。日级字段按北京时间解释卡片，不冒充权重时标。

[当日 Seed 官方稿](https://seed.bytedance.com/en/blog/%E5%AD%97%E8%8A%82-seed-%E6%99%BA%E8%83%BD%E4%BD%93%E6%A8%A1%E5%9E%8B-ui-tars-1-5-%E5%BC%80%E6%BA%90-%E5%A4%9A%E9%A1%B9-benchmark-%E5%8F%96%E5%BE%97-sota-%E8%A1%A8%E7%8E%B0)具名 1.5，读动作 grounding 与任务成功的不同对照、按任务交互步数上限、电路外游戏示例的评价限定；独立 [模型卡固定版本](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B/blob/418fc436232f34f44e3c14410a318a2aaffd044d/README.md)与 [HF 公开 commit 列表](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B/commits/main)有 04-16T09:40:51Z 初始与 13:21:51Z 固定卡记录，但托管 Git 写入不证明当时由私转公，也不改变 04-17 公告的事件身份。引用的是 [初代 2501.12326](https://arxiv.org/abs/2501.12326)，并非新版 RL 分解原文；宣传图及模型卡不能隔离奖励设计、采样与额外交互预算，也不证明任意工具许可。**建议按贡献排除新品公告**：不把更大 step 上限下的所测表现当新机制或等预算反例，不称它“没有发布”；权重资产或机制层若取得同期明确可核差额，仅重开该工件。未部署运行。

## 其他每日入口的局部覆盖

- **Qwen：** 官 [Blog p2](https://qwenlm.github.io/blog/page/2/) 的尾卡 Qwen3 04-29 与 [p3](https://qwenlm.github.io/blog/page/3/) 的首卡 QVQ-Max 03-28 夹窗；现 Blog 有重定向提示但历史卡实际可读，非全账号覆盖。
- **DeepSeek：** [API 变更日志](https://api-docs.deepseek.com/updates/#date-2025-03-24)的 V3-0324 和 R1-0528 夹窗，不能证明新论文、模型资产或系统仓都无变化。具名 DeepSeek-V3 和 DeepGEMM 原入口同一 API 已限流，不重复请求；只依据可核时标的当期官方原件或恢复许可定点重开。
- **Moonshot：** [平台日志](https://platform.kimi.com/blog/posts/changelog)明确 04-07／05-06 两条近邻；范围是平台，不代 Mooncake、Kimi K1.5 与 Kimi-VL 的历史仓。共享 API 限流，不重复请求；需要具名本窗官发或可读原仓的公开发布记录。
- **Z.ai：** [旧 Research](https://www.zhipuai.cn/zh/research)实际打开当前研究目录，[GLM-4 官方 README](https://github.com/zai-org/GLM-4)明标近邻 04-14 的模型，不确认当前窗旧目录。该档及具名仓访问未恢复；恢复需要 04-17 本窗的实际历史卡或官方正文／发布记录，非当前产品页。
- **ERNIE：** [旧技术博客](https://ernie.baidu.com/blog/zh/)实到现产品导航，[3 月 16 日 4.5/X1](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)和 [4 月 25 日二代发布](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda)两篇可定位近窗外侧，不代表此日技术目录。旧技术目录、具名仓限制按当期原件重开。
- **MiMo：** [当代 Research](https://mimo.xiaomi.com/)并非老档，[首代模型仓](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)创建于北京 04-30、[小米 Q1 官方业绩公告 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明载首款开源推理模型在 4 月推出。不适用仅限当时尚未发布此模型线，非其它小米研究。
- **MiniMax：** [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)实际为现目录，[04-02 Speech-02](https://www.minimax.io/news/speech-02-series)和 [04-14 MCP 发布](https://www.minimax.io/news/minimax-mcp)作为近邻具名旧材料；旧 Agent 技术目录、MiniMax-01 具名仓无本窗可定日记录。仅在存在真实本窗官方原件或访问恢复时重开，不把两件已核材料代整库。
- **混元：** 用户保持暂停，不读取、不替代；须用户恢复后才重开。
