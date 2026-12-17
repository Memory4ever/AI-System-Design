# 2023-12-05 Daily：首批准入

来源 2023-12-04 BJT，UTC `[2023-12-03T16:00Z, 2023-12-04T16:00Z)`；2026-12-09 22:25–22:27 +08:00。只做当窗，不用 Catchup，不恢复混元。

## 原榜与范围

[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231204&to=20231204&output=json&filter=statuscode:200) 后实取 [05:02:33Z](https://web.archive.org/web/20231204050233id_/https://arxiv.org/list/cs/new) 和 [15:47:41Z](https://web.archive.org/web/20231204154741id_/https://arxiv.org/list/cs/new)，HTTP 200，1244598/1244659 bytes，SHA-256 依次为 `64a5871281e7bbac6201173405b20f5f57f3021ba1ff5bfd716c870a6da2949b`、`3d24cbbceb1796776ca4bcb4121595238ab79d74a71d2a240528c4232128e5cb`。三栏均是 Mon, 4 Dec 23、编号与 ID 序列一致，New 353（#1–353）、Cross 57（#354–410）、Replace 203（#411–613）。以 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 对应主题扫至 #613，初轮词包括 language model/LLM、multimodal/vision-language、GPU/CUDA、retrieval/embedding、parallel/scheduling、transformer/diffusion、world model/robot policy；机读标题仅为查漏，已读下表完整题摘。不是整个榜逐项深审，也未完成宽关键词遗漏的语义复查。

用 [同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 可复算 Sun 20:00 EST → 12-04 01:00Z → 09:00 BJT 作为当日名义批次；实际公告归属用原榜。[LinguaLinked](https://api.datacite.org/dois/10.48550/arxiv.2312.00388) 及 [SeaLLMs](https://api.datacite.org/dois/10.48550/arxiv.2312.00738) 登记方 `arxiv.content`、`findable`，registered 分别是 `2023-12-04T02:28:07.000Z` / `02:36:29.000Z`，v1 提交为 12-01 07:19:42Z / 17:17:56Z，均早于 Friday 14:00 EST 截止，组合全在窗内。[AMED](https://api.datacite.org/dois/10.48550/arxiv.2312.00094) 同字段 registered 为 `2023-12-04T02:21:01.000Z`，但 v1 提交为 11-30 13:07:19Z，最早名义批次为 12-01 BJT；组合跨日，使用本窗 New #69 原件确定该 arXiv 事件，不把 11-30 提交日当公告。

## 拟准入和待核选择

| 据同期 New 栏 | 原约束 → 实质增量 → 待核判断 |
| --- | --- |
| #20 [STIP](https://arxiv.org/abs/2312.00025v1) | 端侧隐私保护会转移昂贵计算 → 三方保护模型与输入，端侧只保有限操作 → 核威胁模型、信任假设和全链通信，不把协议名当安全认证。 |
| #50 [StableKeypoints](https://arxiv.org/abs/2312.00065v1) | 无监督地标依赖配对或几何先验 → 用扩散交叉注意力在已预训练生成器中定位紧区域 → 核哪些表征可作关键点监督、优化成本和对齐依赖。 |
| #58 [HiFi Tuner](https://arxiv.org/abs/2312.00079v1) | 个性化少样本需要身份/构图权衡 → 每步主体条件与 reference inversion 分担保真 → 核同参数预算下哪个约束改变漂移，不外推身份真值。 |
| #59 [SPEC](https://arxiv.org/abs/2312.00081v1) | 单改文本难测试模型是否读取视觉属性 → 固定场景并干预图像单一属性 → 视觉与文本两侧是否都需受控扰动；核合成伪迹及外部验证。 |
| #60 [BAM-DETR](https://arxiv.org/abs/2312.00083v1) | 区间中心不明确导致时间定位不稳 → 任一内部 anchor 加相对边界估计、双支路解码 → 核替代参数化是否降低边界错误而非仅换打分。 |
| #69 [AMED-Solver](https://arxiv.org/abs/2312.00094v1) | 极少 NFE 下局部数值近似误差主导 → 学长步平均方向而不是只提高阶数 → 核轨迹近似假设、教师成本和匹配 NFE 的质量。 |
| #87 [10k Words](https://arxiv.org/abs/2312.00115v1) | 段落检索默认查询细节丰富 → 匹配视频的多信息粒度描述与分层对比目标 → 按短中长描述验证哪些检索改进可迁移。 |
| #118 [DREAM](https://arxiv.org/abs/2312.00210v1) | 扩散训练看真噪声路径而采样消费自身估计 → 将预测偏差加回训练并可调感知/失真 → 拆分收敛速度、NFE 与恢复保真。 |
| #197 [LinguaLinked](https://arxiv.org/abs/2312.00388v1) | 单手机装不下模型 → 依异构容量分段、结构化送活化并运行时重平衡 → 核可信设备网络的真实延时及对照，不当隐私证明。 |
| #204 [CoLLiE](https://arxiv.org/abs/2312.00407v1) | 并行、PEFT、优化器对资源有交互 → 同库对照分析显存和吞吐 → 核是否建立可比的选择边界而非功能罗列。 |
| #209 [Super Images PRVR](https://arxiv.org/abs/2312.00414v1) | 高成本视觉编码器逐帧运行不可承受 → 帧并为网格加查询注意力 → 核实际编码预算与时序、空间分辨率损失。 |
| #275 [Merlin](https://arxiv.org/abs/2312.00589v1) | 单帧问答不监督未来 → 轨迹目标预训练，指令阶段先预测再推断 → 核预测轨迹是否贡献因果以外的独立诊断，不能当 world state 真值。 |
| #297 [SPOT](https://arxiv.org/abs/2312.00648v1) | slot 解码器可能绕过对象分解 → 用自身注意力监督编码和打乱 patch 顺序 → 核应用时可变性、slot 使用和重建指标是否分开控制。 |
| #319 [GIFT](https://arxiv.org/abs/2312.00700v1) | PEFT 参数通常独立优化 → 基座权重经超网络产生适配参数 → 在相同适配位置/参数预算区分可学习生成与普通低秩更新。 |
| #333 [SeaLLMs](https://arxiv.org/abs/2312.00738v1) | 低资源语言分词碎片化及稀缺监督 → 扩词表、继续训练和定向对齐 → 核 token 费用与语言能力能否分别归因，不因地区覆盖或单榜获胜准入。 |
| #348 [VideoBooth](https://arxiv.org/abs/2312.00777v1) | 文本不能完整指定实例外观 → 粗细图像条件注入与跨帧传播职责分离 → 比较无逐样本优化的条件强度及跨帧漂移。 |
| #351 [ViP-LLaVA](https://arxiv.org/abs/2312.00784v1) | 显式坐标序列或区域编码提高接入成本 → RGB 上视觉标记即可作为 region prompt → 核标记形式和区域模式泛化，不据新 benchmark 声称免训练迁移。 |

## 代表排除和明确待查

- #309 [Efficiency Spectrum](https://arxiv.org/abs/2312.00678v1) 题摘是贯穿 scaling 到 serving 的综述和资料库，无新对照或会改变系统取舍的统一命题。#167 [Agent-OM](https://arxiv.org/abs/2312.00326v1) 题摘是本体匹配任务中的 prompt 工具与两个已有职责模块；局部收益不显示新的可靠执行机制。#83 [2312.00111](https://arxiv.org/abs/2312.00111v1) 是晶体材料表征，按项目阶段暂缓。#79 [2312.00104](https://arxiv.org/abs/2312.00104v1) 暂仅记电影制作检索应用，待对相关输运/检索机制做一次完整摘要定点核，题名不足以最终关闭。
- #22 `2312.00027`、#192 `2312.00374` 与 Replace #593 `2311.16119` 是风险提醒，不提取可执行攻击、复现或规避内容。#41 `2312.00050` 和 #145 `2312.00273` 仅定点判聚合防御增量，待回执；不因安全标签直接排除或当已证防御。
- Replace 分别查 #473 [RAFT](https://arxiv.org/abs/2304.06767)、#537 [QuantEase](https://arxiv.org/abs/2309.01885)、#540 [Beta Diffusion](https://arxiv.org/abs/2309.07867)、#562 [Llemma](https://arxiv.org/abs/2310.10631)、#563 [In-context Pretraining](https://arxiv.org/abs/2310.10638)、#573 [LLM Runtime Dissection](https://arxiv.org/abs/2311.03687)。先核确版与相关变更，不把三栏内 Replace 当首次事件，不为版本号直接评分。
- [Meta AI Alliance](https://ai.meta.com/blog/ai-alliance/) 官方标签 12-04，内容是联盟与拟议工作，不是已发布评测标准或一项被验证的系统机制；决定不依赖其确切时区。[Google Research 2023-12](https://www.research.google/blog/2023/12/) 中 [量子算法](https://research.google/blog/a-new-quantum-algorithm-for-classical-mechanics-with-an-exponential-speedup/) 及 [Privacy Sandbox 报告机制](https://research.google/blog/summary-report-optimization-in-the-privacy-sandbox-attribution-reporting-api/) 不面向本项目模型系统。[DeepMind Small Batch DRL](https://deepmind.google/research/publications/82494/) 标签 12-04，有反例价值，需确认 OpenReview/原版首次公开与实际实验适用面；不以 NeurIPS 标签定日。
- 机构初筛为 OpenAI/Anthropic/DeepMind/Google/Meta 的官方域加 `"December 4, 2023"`，以及 Qwen/DeepSeek/Moonshot/Z.ai/Seed/ERNIE/MiMo/MiniMax 官方域加 `"2023-12-04"` 和模型/训练/推理主题。实际来源停止点与缺口见日报 §2/§5；未到历史原件的不能作无发布。

## New/Cross 同义主题补扫与新增准入提议

在实际右缘原榜止于 New #353、Cross #410，按低资源、快速读出、分词/稀疏/压缩、检索时效、视觉蒸馏、语音与 Agent 等标题线索补看主题，命中再读拟入及下列代表项完整榜载摘要。不把 #410 之前所有领域作为全文队列。新增提议先待独立准入，不改变已列候选日期。

| 原榜 | 最窄的新增命题与待核 |
| --- | --- |
| #45 [LEAP](https://arxiv.org/abs/2312.00055v1) | 行为标注只说做了什么 → 由观察对齐制备有前后条件和流程的动作程序作为辅助监督 → 核动作识别/预判是否对程序结构给出独立控制，不把程序解释写成已经执行。 |
| #187 [DPLNet](https://arxiv.org/abs/2312.00360v1) | 双模态完全微调昂贵 → 冻结 RGB 主干，分阶段注入融合提示并用轻量适配读出 → 核参数分母是否含 decoder、两种注入各自的对照和缺传感器反侧。 |
| #188 [Dancing with Images](https://arxiv.org/abs/2312.00362v1) | 视频数据蒸馏的帧数不必然传达动态 → 分开静态图像记忆与可学习动态记忆 → 核匹配存储预算下动态通道和静态捷径。 |
| #190 [Event-driven Real-time Retrieval](https://arxiv.org/abs/2312.00372v1) | 静态向量掩盖突发查询 → 以当前事件作为独立检索条件，配多任务监督 → 核同索引、同召回预算、时效切片和线上 A/B 的信号；不把查询变化或新闻热度当延迟收益。 |
| #307 [LightCLIP](https://arxiv.org/abs/2312.00674v1) | 小编码器难消费细粒度对齐监督 → 分开全局负例软化、patch/词局部匹配和短文本编码器辅助目标 → 核单项消融与实际推理开销，不用完整配方作单因素因果。 |
| #334 [Adversarial Score Distillation](https://arxiv.org/abs/2312.00739v1) | 蒸馏在两端 CFG 强度可能失真 → 把冻结的判别路径换成可优化目标 → 核 2D/3D 与编辑上的受控强度、额外优化成本和失败反侧；不推普适质量。 |
| #346 [PK-NCLI](https://arxiv.org/abs/2312.00774v1) | 多来源上下文拼接扰动个性/事实 → 学习 persona、历史和背景知识间相关性 → 核同模型/同人口中知识 grounding 与 persona 反侧是否支持独立选择机制。 |

代表排除：#79 读完整摘要后，是电影元数据系统整合现有语义标注与需求融合，不用领域数据和生产协作效率冒充通用检索机制；#56 的 masked 轨迹预训和大规模 check-in 任务目前只支持该地理人口，定位技术差额限其空间词表，未见通用动态状态/受控读取的直接证据；#185 不由任务结果证明模型有显式内部知识图；#216 特定驾驶指令组合不证明闭环行动/真实环境资格；#337 游戏任务/评测不足以证明新可靠执行机制。#375 [arXiv v1](https://arxiv.org/abs/2312.00174v1) 虽有低资源压缩对照，原榜评论及[作者机构书目](https://www.thi.de/forschung/beyond-validation-ai/team/prof-dr-munir-georges/) 都指同名工作已在 2023-09-20～22 ITG 报告/出版（[出版 DOI](https://doi.org/10.30420/456164029)）；不把后上榜当首公开。只有恢复可比父版正文且发现实际新增机制/证据才定点重开该修订；不把会议日精确化作初稿日。

## 同族定点补证与确版身份

- #20 STIP：[投档后公开的 IACR 条目重放 11-17 01:56:39Z](https://web.archive.org/web/20231117015639id_/https://eprint.iacr.org/2023/1763) HTTP 200，实为 `Secure Transformer Inference`；[官方 PDF 11-17 01:57:31Z 实际重放](https://web.archive.org/web/20231117015731id_/https://eprint.iacr.org/2023/1763.pdf) 也是 200，185,505 bytes、SHA-256 `bb2dd8358fabf46ca324d25b4a9b47b599a65886582fb4a5dbf6f507e5e2d310`。与 [arXiv v1](https://arxiv.org/pdf/2312.00025v1)（208,726 bytes，`be5c6f0f031fb2d83c5d7d2c775c04241af5ae8ed130755b9f3b207e8224ca5c`）分别抽取四页文本，去 arXiv 版本戳、统一空白及分词后 1,563 个词项完全同序。确认本窗前已有同稿正文；11-17 是可验证的公开最晚界，不把 11-15 received 说成首公开。今 [IACR 原页](https://eprint.iacr.org/2023/1763) 带 2024-10-28 撤回标记，不据此说 arXiv v1 也撤回。arXiv 本窗公告无新增实质正文，不列候选、不取安全性正面证据。待验收者只抽核这条同族排除，不重审协议。
- 七个新题的精确 v1 HTML 均实取 200，并核版本页头。#187 与 #190 的 v2 分别在 12-04 `04:38:17Z` 和 `11:42:35Z` **提交**，此处仍只用 12-04 BJT 原榜 New 的 v1；不以提交窗代新版公开窗。#45 原文的 11-17 排名是早期工作信号，不是论文全文的日期；[当前榜入口](https://epic-kitchens.github.io/2023) HTTP 200，未作该日全文快照证据。#188 [2024 CVPR 发表件](https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_Dancing_with_Still_Images_Video_Distillation_via_Static-Dynamic_Disentanglement_CVPR_2024_paper.pdf) 属同族后件，不用后版填 v1。#346 的 [IEEE DOI 元数据](https://api.crossref.org/works/10.1109/ICDMW60847.2023.00196) 是同作者同标题，会议/`published` 均 2023-12-04、Crossref `created` 2024-02-06、`published-online` 无值；合并身份，不虚构 IEEE 首个公开时刻，保本窗 arXiv 事件。#375 的 DOI 解析到 TIB 动态挑战页而非出版全文；已有作者书目和 arXiv 自述可证前窗会稿线索，暂无能证明本窗有实质版差的同版原件。
