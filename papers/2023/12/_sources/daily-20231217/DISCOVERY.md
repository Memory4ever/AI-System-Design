# 2023-12-17｜来源停点与代表排除

来源窗北京时间 2023-12-16（UTC `[2023-12-15T16:00:00Z,2023-12-16T16:00:00Z)`）。按本日报告入口重读适用合同；不继承 12-15 批次条目为本日候选。

- [CDX exact](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231216&to=20231216&output=json&filter=statuscode%3A200) 返回 141 项档案索引；从日内约 05:00 和近 UTC 16:00 右界各回放三份，六份成功。代表[早档](https://web.archive.org/web/20231216050321id_/https://arxiv.org/list/cs/new) SHA-256 `30e7a48cb5665ac8be7845feca9a7b06e104315c0f28c4edd2fc7ba1726ca9d2`；[晚档](https://web.archive.org/web/20231216154821id_/https://arxiv.org/list/cs/new) SHA-256 `a8e79b1d9c32b53c9e812eb89992acae2a00854c33511da8d2921c47ee1bf391`。逐条编号、日期、栏目和 ID 全同 12-15 Fri 批次，1–708 单页（403 New / 52 Cross / 253 Replace），不是对本窗宽榜做重复筛选。下一批 [Mon 12-18 早档](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new) 独立示出 591 条新身份/事件；只取边界不复用下日候选。
- [当期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 与实榜一致：本窗没有常规公告，[DataCite 同 UTC 日期登记快检](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-16%20TO%202023-12-16%5D&page%5Bsize%5D=1000) 一次返回 `total=0, totalPages=0, data=[]`。用相同查询 12-15 的 [Zebra](https://api.datacite.org/dois/10.48550/arxiv.2312.08618) 阳性校对，12-15 查询返回 883，Zebra 02:25:54Z；登记检索不保证同期修订、异常公告或架外第一公开。
- 机构源正查补证：OpenAI RSS 为 1,450 项的可见量，本窗按时间 0，只证明该 RSS。Anthropic Research exact CDX 12-15～18 返回空集。Meta、Qwen Blog、DeepSeek、Kimi、智谱、Seed、百度、MiniMax exact 请求在同窄范围遇 TLS、请求超时；各当前/备用官方入口的结果合见正文。未恢复暂停的混元。
- Qwen/Qwen-VL、DeepSeek-LLM、PaddlePaddle/ERNIE、Seed /.github 的单分支 GitHub API 检索 12-15 16Z～12-17 15:59:59Z 返回空数组（覆盖本窗，非 release 或整机构公开时钟）；智谱为阳性：[CogVLM](https://github.com/zai-org/CogVLM)、[ChatGLM3](https://github.com/zai-org/ChatGLM3)实有目标段活动，但事件性质单独核。
- 智谱代表排除：[首次 VQA 工件](https://huggingface.co/zai-org/cogagent-vqa-hf/commit/a2c2a1ed81cfb511db0f56b12c9d76a484fe63dd)提交为 12-16 09:40:39Z；目录创建 08:11:54Z 不单证可见。团队 [25c2f1e 原差分](https://github.com/zai-org/CogVLM/commit/25c2f1e.patch) 的 README 当日新增 VQA 权重链接、模型 loader 只扩别名。可核承载对象与发布线索，VQA 单轮行为和 GUI 对照在先前论文中已经存在；静态没有新训练/评价或可靠性证明。候选门槛未过，不重计 12-15 论文家族。
- NeurIPS 实际触发：[会议日程](https://neurips.cc/Conferences/2023/Dates)认定 workshop 在 12-15/16 CT，转换本窗为 12-15 10:00～12-16 10:00 CT。定向发现 [SSL Theory/Practice](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop%2FSSLTheoryPractice23)、[Robot Learning](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop%2FRobotLearning) 与 [FL/Foundation Model](https://openreview.net/group?id=NeurIPS.cc%2F2023%2FWorkshop%2FFederated_Learning) 的相关批次；会议展示不等稿件这一天才公开。不开展其他学科或全部投稿。继续取得组原始正文公开的可枚举时间；当前不是零。

### 有界补查及首批送审

- 复查 [SSL 主办方](https://sslneurips23.github.io/pages/accepted-paper.html)、[Robot 主办方](https://www.robot-learning.ml/2023/#accepted), [FL@FM 主办方](https://federated-learning.org/fl@fm-neurips-2023/) 的议程及接受目录，按局部/长上下文、机器人预训练、联邦 PEFT 选代表性标题，不按工作坊数全扫。三组 OpenReview `/-/Submission` 与 `/-/Blind_Submission` 共六个 API 查询均 HTTP 403，停止，不绕限。正式显示日期是会议展示和名单，不证明首次正文。具名对应 [Ring Attention](https://arxiv.org/abs/2310.01889v1) 的 blockwise ring、[LoHoRavens](https://arxiv.org/abs/2310.12020v1) 的 long-horizon 基准、[Robot Fine-Tuning Made Easy](https://arxiv.org/abs/2310.15145v1) 的预训练奖励与策略、[Profit](https://arxiv.org/abs/2310.04627v1) 和 [SLoRA](https://arxiv.org/abs/2308.06522v1) 的联邦个性化/初始化均有明显早于本窗的作者原稿；不重算机制。未定名的覆盖缺口不作待发表候选，只在取得日期化排期载荷/带正文的可追踪新版本时重开相关组。
- [千帆十二月目录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实见 12-15 的平台/场景介绍视频、下一条 12-20 的 prompt token 计费；本窗落在中间，技术博客档仍缺，产品表只负责它自己的列项。
- Seed API 另核真实 `ArticleSubContentEn.Title` 与 `ArticleMeta.PublishDate`：可见最近为 Vista-LLaMA（12-12 BJT）、PixelLM（12-04）、Diffusion Glancing Transformer（11-29）、MagicAnimate（11-27）、Make Pixels Dance（11-18）。Vista 条目只链接 arXiv, 目录日期不取代原稿公开。其余可见行也均早于本窗；声明 12 实返 11、终端 token 为空，差一实体保留。

请非作者复核本日日期、实际负结果边界、申请排除和外部保留项；首批没有提出正面候选，并非全项目零命中。作者未签最终 §6。

### 复核后精确切分会议场次

本窗在 New Orleans（CST/UTC−6）始于 12-15 10:00，右端严格排除 12-16 10:00。上文列举的放映日与已见旧稿用于识别，凡实际场次在右界之后的稿，不作为本窗触发范围。

| 具体场次 | 本窗纳入边界及公开证据 |
| --- | --- |
| [SSL Theory and Practice](https://sslneurips23.github.io/pages/schedule.html) 12-16 09:00–10:00 CT | 开场、Yuki Asano 邀请报告、Diane Larlus 09:45–10:15 报告仅前 15 分钟在窗；午后 oral/poster 不纳。本段未见带独立发布日的新增原稿。 |
| [Robot Learning](https://www.robot-learning.ml/2023/#schedule) 12-16 08:15–10:00 CT | 开场和 Masha Itkina、Jesse Thomason、Dhruv Batra/Arjun Majumdar、Deepak Pathak 的 keynote；10:00 第一 poster/demos 开始出窗，不以 LoHoRavens 等 poster 为本窗披露。邀请报告的实际录像时间不换算成稿件首发。 |
| [FL@FM](https://federated-learning.org/fl@fm-neurips-2023/#workshop-program) 12-16 08:25–10:00 CT | 开场、08:30–09:10 四篇 oral、接着 Cho-Jui Hsieh / Zheng Xu 两场邀请报告。实际 oral 中，[FedTPG](https://arxiv.org/abs/2310.06123v1)已有十月作者稿，[HePCo](https://arxiv.org/abs/2306.09970v1)已有六月机制（[合作者出版页](https://faculty.cc.gatech.edu/~zk15/publications/)确认 workshop 别名），[FOCUS](https://arxiv.org/abs/2207.10265v1)已有 2022 年首稿。剩余一项仅标联邦隐私攻击方向，不采用操作性材料，不因此宣称没有防御价值；若得到已有材料未覆盖、能安全使用的聚合防御证据才定点重开。原计划中的 Profit/SLoRA 在 14:20 段，不作为本窗场次证据。 |
| [ML for Systems](https://mlforsystems.org/neurips2023/schedule.html) 12-16 09:00–10:00 CT | 开场、Bill Dally 09:05 报告与 09:55 休息在窗；10:00 下场出窗。ZeRO++ 11:20 非窗内展示，且[六月原稿](https://arxiv.org/abs/2306.10209v1)已有基本通信方法。未发现本段可日期化新增论文。 |
| [Foundation Models for Decision Making](https://sites.google.com/view/fmdm-neurips23/home) 12-15 | [议程](https://sites.google.com/view/fmdm-neurips23/schedule)明确 CST，本窗只纳从 10:00 起的部分；09:30 Generative Agents 不在窗（其[四月原稿](https://arxiv.org/abs/2304.03442v1)另有早期身份）。11:00 oral 的 [UVD 十月稿](https://arxiv.org/abs/2310.08581v1)与 11:50 [MLAgentBench workshop](https://openreview.net/pdf?id=kXlTY0BmK3)的[十月作者稿](https://arxiv.org/abs/2310.03302v1)均早于本次展示；同一核心不重计，不把整个 FMDM 名单送深审。 |
| [1 LLM + 1 GPU + 1 Day](https://llm-efficiency-challenge.github.io/dates.html) 12-15 13:30–16:30 CT | [主办合作者日程](https://www.microsoft.com/en-us/research/event/neurips-2023/sessions/)对应 BJT 12-16 03:30–06:30。规则/获奖公告/队伍工作各自有源，详见下段。 |

[竞赛原规则](https://llm-efficiency-challenge.github.io/challenge.html)确为两轨单卡 24h、基座许可/开放数据边界、HELM 子集加保密题、几何平均与优胜模型复跑。对 [获奖榜](https://llm-efficiency-challenge.github.io/leaderboard.html)两个硬件轨各取一份具名原件：

- A100 Percent-BFD 的 [main Atom](https://github.com/Percent-BFD/neurips_submission/commits/main.atom)最后旧 revision 11-23 08:51:28Z，[同版 README](https://raw.githubusercontent.com/Percent-BFD/neurips_submission/67df41d5d175fc5ebfbd399720c5ee7fcf3ba6c1/README.md)披露 Qwen14B LoRA 两个入口、LLaMA-Factory 基础与训练容器。没有同基座/同预算消融将胜因归到 LoRA 变化，也未找到会场才披露的新版；仓 revision 不是公开时钟。
- 4090 Upaya 的 [main Atom](https://github.com/Upaya07/NeurIPS-llm-efficiency-challenge/commits/main.atom)会前最后可识别 revision 12-06 20:51Z；[同版 README](https://raw.githubusercontent.com/Upaya07/NeurIPS-llm-efficiency-challenge/f37e2c42bedeec164e734975a75b33272b6c1dd3/README.md)已经承载 Mistral-7B QLoRA、反向选任务、分项分数和最低验证损失选点；其提交日不证明当时可见。主办方 [83966 回放](https://neurips.cc/virtual/2023/83966)实取及 [非作者差额](EVIDENCE_RECHECK.md)：旧图最低点约 2k global steps，现场新增约 16h 这一墙钟坐标，不等 24h 总预算，未补新机制或配平对照，作为代表排除；不再列为正文不可得。[Birbal 深入报告](https://arxiv.org/abs/2403.02247v1)另属 2024 年，不能倒填；两轨榜也不是硬件对照。

**A100 轨追加采用**：非作者据官方 [赛程](https://neurips.cc/virtual/2023/competition/66594)定点恢复 Ao Liu 演讲编号 83962 对应的[官方幻灯](https://neurips.cc/media/neurips-2023/Slides/83962.pdf)。复读其第 3–5、8 页，基座质量/每样本时间曲线与 V2 数据变体约 30h 反例不在上面的早期 README，按报告事件补当窗候选；使用边界及评估拆分写入正文。会前代码/权重和来年论文不改归属。

**智谱裁剪与其它校正**：初始 GitHub API 查询多一天，将返回的 committer UTC 精确二次过滤 `[2023-12-15T16:00Z,2023-12-16T16:00Z)` 后，CogVLM 为 6 条：e4bd332/c8913e6 README、93a8e4c 模板、20bfa83/aa367d0 merge、25c2f1e VQA alias 与链接。ChatGLM3 两条均 12-17 14:19Z，裁后为 0。实质工件只有此前已核 VQA，非新机制；用已保存的查询返回裁剪，不把今日 API 403 当负结果。[OpenAI 近档](https://web.archive.org/web/20231217114420id_/https://openai.com/research)由非作者恢复到 200，但不可枚举研究稿；[Qwen p9](https://qwenlm.github.io/page/9/)也由非作者实取并在 §2 纳为限域证据。未触碰 12-18。

