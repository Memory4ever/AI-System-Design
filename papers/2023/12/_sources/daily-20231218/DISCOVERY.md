# 2023-12-18｜来源停点与代表排除

来源窗北京时间 2023-12-17（UTC `[2023-12-16T16:00:00Z,2023-12-17T16:00:00Z)`）。按本日报告入口重读适用合同；不继承 12-15 批次条目为本日候选。

- [CDX exact](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231217&to=20231217&output=json&filter=statuscode%3A200) 返回 123 项档案索引；从日内约 05:00 和近 UTC 16:00 右界各回放三份，六份成功。代表[早档](https://web.archive.org/web/20231217050242id_/https://arxiv.org/list/cs/new) SHA-256 `1cc9d5ee8ed7ff8f8f7d97aca99c0a6ecef256fd7fdbaea6f34cbbc7a5b2258d`；[晚档](https://web.archive.org/web/20231217154754id_/https://arxiv.org/list/cs/new) SHA-256 `1cc9d5ee8ed7ff8f8f7d97aca99c0a6ecef256fd7fdbaea6f34cbbc7a5b2258d`。逐条编号、日期、栏目和 ID 全同 12-15 Fri 批次，1–708 单页（403 New / 52 Cross / 253 Replace），不是对本窗宽榜做重复筛选。下一批 [Mon 12-18 早档](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new) 独立示出 591 条新身份/事件；只取边界不复用下日候选。
- [当期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 与实榜一致：本窗没有常规公告，[DataCite 同 UTC 日期登记快检](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-17%20TO%202023-12-17%5D&page%5Bsize%5D=1000) 一次返回 `total=0, totalPages=0, data=[]`。用相同查询 12-15 的 [Zebra](https://api.datacite.org/dois/10.48550/arxiv.2312.08618) 阳性校对，12-15 查询返回 883，Zebra 02:25:54Z；登记检索不保证同期修订、异常公告或架外第一公开。
- 机构源正查补证：OpenAI RSS 为 1,450 项的可见量，本窗按时间 0，只证明该 RSS。Anthropic Research exact CDX 12-15～18 返回空集。Meta、Qwen Blog、DeepSeek、Kimi、智谱、Seed、百度、MiniMax exact 请求在同窄范围遇 TLS、请求超时；各当前/备用官方入口的结果合见正文。未恢复暂停的混元。
- Qwen/Qwen-VL、DeepSeek-LLM、PaddlePaddle/ERNIE、Seed /.github 的单分支 GitHub API 检索 12-15 16Z～12-17 15:59:59Z 返回空数组（覆盖本窗，非 release 或整机构公开时钟）；智谱为阳性：[CogVLM](https://github.com/zai-org/CogVLM)、[ChatGLM3](https://github.com/zai-org/ChatGLM3)实有目标段活动，但事件性质单独核。
- 智谱代表排除：[CogVLM 46e268a](https://github.com/zai-org/CogVLM/commit/46e268a) 与 [ChatGLM3 5083324](https://github.com/zai-org/ChatGLM3/commit/5083324) 的 API 主线提交时间分别为 12-17 06:50:09Z 与 14:19:05Z，消息为 web UI 复合演示和更新 demo；团队 [Release](https://github.com/zai-org/CogVLM/blob/main/README.md#release) 给 Streamlit 新 UI 当地日 12-18。提交与公开日期不能互换；未见本日公告或影响模型/执行保证的技术差额，不重复候选。
- NeurIPS 实际触发：[会议日程](https://neurips.cc/Conferences/2023/Dates)认定 workshop 在 12-15/16 CT，转换本窗为 12-16 10:00～12-17 10:00 CT。定向发现 [SSL Theory/Practice](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop%2FSSLTheoryPractice23)、[Robot Learning](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop%2FRobotLearning) 与 [FL/Foundation Model](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop%2FFederated_Learning) 的相关批次；会议展示不等稿件这一天才公开。不开展其他学科或全部投稿。继续取得组原始正文公开的可枚举时间；当前不是零。

### 有界补查及首批送审

- 复查 [SSL 主办方](https://sslneurips23.github.io/pages/accepted-paper.html)、[Robot 主办方](https://www.robot-learning.ml/2023/#accepted), [FL@FM 主办方](https://federated-learning.org/fl@fm-neurips-2023/) 的议程及接受目录，按局部/长上下文、机器人预训练、联邦 PEFT 选代表性标题，不按工作坊数全扫。三组 OpenReview `/-/Submission` 与 `/-/Blind_Submission` 共六个 API 查询均 HTTP 403，停止，不绕限。正式显示日期是会议展示和名单，不证明首次正文。具名对应 [Ring Attention](https://arxiv.org/abs/2310.01889v1) 的 blockwise ring、[LoHoRavens](https://arxiv.org/abs/2310.12020v1) 的 long-horizon 基准、[Robot Fine-Tuning Made Easy](https://arxiv.org/abs/2310.15145v1) 的预训练奖励与策略、[Profit](https://arxiv.org/abs/2310.04627v1) 和 [SLoRA](https://arxiv.org/abs/2308.06522v1) 的联邦个性化/初始化均有明显早于本窗的作者原稿；不重算机制。未定名的覆盖缺口不作待发表候选，只在取得日期化排期载荷/带正文的可追踪新版本时重开相关组。
- [千帆十二月目录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实见 12-15 的平台/场景介绍视频、下一条 12-20 的 prompt token 计费；本窗落在中间，技术博客档仍缺，产品表只负责它自己的列项。
- Seed API 另核真实 `ArticleSubContentEn.Title` 与 `ArticleMeta.PublishDate`：可见最近为 Vista-LLaMA（12-12 BJT）、PixelLM（12-04）、Diffusion Glancing Transformer（11-29）、MagicAnimate（11-27）、Make Pixels Dance（11-18）。Vista 条目只链接 arXiv, 目录日期不取代原稿公开。其余可见行也均早于本窗；声明 12 实返 11、终端 token 为空，差一实体保留。

请非作者复核本日日期、实际负结果边界、申请排除和外部保留项；首批没有提出正面候选，并非全项目零命中。作者未签最终 §6。

### 独立复核补充

- 独立重放上列两份窗内 CS 正文，均 1,424,055 bytes、SHA 与原记录一致。翌日 591 条分为 324 New、63 Cross、204 Replace，不是 591 条独立新稿。另以 `doi:10.48550/arxiv.2312.* AND registered:[2023-12-16T16:00:00Z TO 2023-12-17T16:00:00Z}` 拿到 0，后一等长区间拿到 779，只核字段/时钟与边界。
- 两个智谱原补丁实际只修改组合 demo、工具/对话演示页面与依赖，不改变模型或边界授权。原 patch Date 是作者提交时钟，不补为公开日期。
- 三个会议专题的主办方均有可见议程或接受列表。其中 SSL [Recycle-and-Distill](https://sslneurips23.github.io/paper_pdfs/paper_30.pdf)与[先前 arXiv](https://arxiv.org/abs/2305.11685v1)的共享注意力与遮挡蒸馏为同一主张，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.11685)于 2023-05-22 登记，且早有 [Interspeech 正式正文](https://www.isca-archive.org/interspeech_2023/jang23_interspeech.html)。FL [FederatedGPT 论坛](https://openreview.net/forum?id=TaDiklyVps)独立读取触发访问验证，不绕过；能核[作者 arXiv v1](https://arxiv.org/abs/2305.05644v1)的 FedIT 与原论文同核心，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.05644)登记于 2023-05-10。两个具名稿件都非本窗首发；现有信息不能证明现场发布了需要另审的重要版本。原五项的 DOI 登记实见 Ring 10-04、LoHo 10-19、Robot Fine-Tuning 10-24、Profit 10-10、SLoRA 08-15，皆早于本窗而非把提交日当公开日。

