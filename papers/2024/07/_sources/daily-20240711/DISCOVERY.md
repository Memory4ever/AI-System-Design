# 2024-07-11 来源与筛选记录

窗口：北京时间 2024-07-10 自然日；历史补跑检查于 2026-12-03（UTC+08:00）。本记录只服务于 [07-11 日报](../../11/README.md)；不把其他日期的榜单当成当前候选池。

## arXiv 日期与停止范围

[Wayback 原始日榜](https://web.archive.org/web/20240710023045id_/https://arxiv.org/list/cs/new) 页面实际标题为 Wednesday, 10 July 2024，New 395/395、Cross 50/50、Replacement 263/263，均为当期目录而非项目候选数。快照 02:30 UTC 是抓取时刻，而非每篇的发布时间。美国 EDT 7 月 9 日日程晚间的公告落在北京时间 7 月 10 日，榜单 7 月 10 日北京上午已可见；精确版本以 entry、作者和官方 abstract 前后一致确认。首发只使用 New 条目中本次纳入的 exact v1，修订以 Replacement 段和 arXiv submission history 共同确认当版，不取以后版本。当前摘要页的更名、发表注、重叠注和版本史仅作信号；未发现令正文失效的撤回。Metron 后来改名 Etalon，不把后版标题和证据倒灌。

使用 `cs.CL/LG/DC/AI` 查 foundation/LLM、pretraining、data choice、dedup、alignment、MoE、sequence/long context、attention、decoding、LLM serving、GPU/activation/parallel、planning/Agent；并用 `cs.CV/RO` 查 VLM/视频生成/表征，`cs.AR/PL/OS/PF` 查 accelerator、graph、compiler、资源放置与 performance，`cs.IR/MA` 查 retrieval、memory、coordination。先围绕这些同义词取 related title，再看完整题摘和相关分类中标题不明显的补检项，关心候选贡献与修订信号；在同一页三段结束停止。单一 arXiv ID 去重，既不自动凭关键词准入，也不要求把宽目录每行转成审阅任务。会议另按触发查阅。确有更早作者正文、年份不合或纠错信号时定点查相应来源；不会为了排除假想早稿逐站重复。

### 代表性排除与边界

| 材料 | 层次 | 原因／停止依据 |
| --- | --- | --- |
| [MoE Survey](https://arxiv.org/abs/2407.06204v1) | 主题相关，题摘 | 分类与回顾已有体系，题摘无独立机制或足以推翻现有选择的证据。 |
| [ORAN-Bench-13K](https://arxiv.org/abs/2407.06245v1) | 主题相关，题摘 | O-RAN 首要评价领域知识与专门问答，未把一个更广的 LLM 评价混杂因素隔离开。 |
| [Distributed Sparse Classification](https://arxiv.org/abs/2407.06346v1) | 系统边界，题摘 | 特定稀疏分类估计量减少通信，不涉及大模型并行状态或集合通信设计。 |
| [Batched OMP](https://arxiv.org/abs/2407.06434v1) | 系统边界，题摘 | CPU/GPU 加速的是 orthogonal matching pursuit 任务，不是大模型常用 kernel 的设计证据。 |
| [SideSeeing](https://arxiv.org/abs/2407.06464v1) | 多模态应用边界，题摘 | 新数据和工具是人行道设施评估；非基础模型的模态学习或融合研究。 |
| [InsightBench](https://arxiv.org/abs/2407.06423v1) | Agent 评价，题摘/§2–4 | 植入洞察得分用于特定分析 Agent；无独立环境状态或真实业务干预成功测量，不用实验数据配置推通用阶段可靠性。 |
| [Privacy Gaps](https://arxiv.org/abs/2407.06443v1) | 安全信号 | 记为偏好数据有独立隐私风险的信号；本次不采用攻击方法或推断效力，安全评估仍要求独立授权和结果范围。 |
| [Secure Code Generation](https://arxiv.org/abs/2407.07064v1) | 安全相邻，题摘 | 既有 prompt 技法在一个代码安全测试集合上的试验，不新设执行/验证边界；不收具体漏洞示例或操作步骤。 |
| [PDE Pretraining](https://arxiv.org/abs/2407.06209v1) | 范围先行 | 领域科学方程模型，AI for Science 暂缓。 |
| [AutoChunk v3](https://arxiv.org/html/2401.10652v3)／[R³M v2](https://arxiv.org/html/2406.15568v2) | 当窗修订，精确正文及表格 | 对直接前版的规范化方法和结果段比较未见会改变采用结论的更动。 |
| [CAGRA v2](https://arxiv.org/html/2308.15136v2)／[Robust Prompt Optimization v4](https://arxiv.org/html/2401.17263v4)／[Residual Stream Analysis v3](https://arxiv.org/html/2406.03230v3) | 修订/安全信号，关键方法和表格 | CAGRA 变化表格是引用序号，不是 recall/吞吐改值；RPO 文字更新未更换防御试验或表；Residual Stream v2→v3 关键科学段和表未变。均不以版本升格安全结论。 |
| [FunAudioLLM v2](https://arxiv.org/html/2407.04051v2)／[CosyVoice v2](https://arxiv.org/html/2407.05407v2) | 当窗修订与同族交叠 | 分别与 v1 的主要正文、表格比对未见新的音频机制；CosyVoice 官方摘要页指出两文实质内容重叠，不将两个新版本当两个新机制。 |
| [Cost-Effective Proxy Reward Model v2](https://arxiv.org/html/2407.02119v2)／[System 2→1 v2](https://arxiv.org/html/2407.06023v2) | 当窗修订，关键方法/对照 | 前者变动集中于相关工作说明，无新试验；后者 §作用机制和表中的受测量不因书写及说明调整而变，不重复原始蒸馏机制。 |
| [Probabilistically-Sound Beam Search v2](https://arxiv.org/html/2402.15020v2) | 当窗修订，范围判断 | Eq. 5 修正条件下标，Eq. 6 将旧的文本 mask 译述显式化；并非对生成主线新结论的纠正，且含暂缓方向。未采用科学应用或相关实验。 |

不通过其他入口重启暂停的混元材料和指定暂停 OpenReview 材料；不在原始记录重存相应全文。SoftDedup 与 IoA 的普通 Tencent 署名按其独立数据、受测模型和 Agent 框架核验，不当作混元材料替代。

## USENIX 触发

[OSDI '24 Technical Sessions](https://www.usenix.org/conference/osdi24/technical-sessions) 与 [ATC '24 Technical Sessions](https://www.usenix.org/conference/atc24/technical-sessions) 明列论文和完整论文集从 07-10 向所有人开放；相关论文单页 `article:published_time` 为 `2024-07-09T22:00:00-07:00`，即 07-10 北京自然日。这一事实属于正式 proceedings，不依 PDF 生成时间、排会时间或 Git 的私有构建日期。只查 LLM Serving/ML Scheduling/ML Inference/ML-System Co-Design 的架构、训练、推理和编译邻近议题，读取站内目标正文及 [勘误一](https://files.usenix.org/s3fs-public/atc24_errata.pdf)与[勘误二](https://files.usenix.org/s3fs-public/atc24_errata_2_091724.pdf)，两勘误对应非本次候选。

- 六份正式稿分别以单页元数据核对（均为上述时间）：[PUZZLE](https://www.usenix.org/conference/atc24/presentation/lei)、[dLoRA](https://www.usenix.org/conference/osdi24/presentation/wu-bingyang)、[MagPy](https://www.usenix.org/conference/atc24/presentation/zhang-chen)、[MonoNN](https://www.usenix.org/conference/osdi24/presentation/zhuang)、[USHER](https://www.usenix.org/conference/osdi24/presentation/shubha)、[Pecan](https://www.usenix.org/conference/atc24/presentation/graur)。[PUZZLE](https://github.com/kinman0224/PUZZLE-AE) 和 [dLoRA](https://github.com/LLMServe/dLoRA-artifact) 仓库是 artifact；[Pecan 六月记录](https://zenodo.org/records/11477795)是 AE 文件；都不将工件或提交日期本身当正式正文已公开，也不主张已复现。
- 针对早已公开的对象，核同题、核心机制和已报告结果：[ServerlessLLM](https://arxiv.org/abs/2401.14351v1)、[InfiniGen](https://arxiv.org/abs/2406.19707v1)、[Llumnix](https://arxiv.org/abs/2406.03243v1)、[Parrot](https://arxiv.org/abs/2405.19888v1)、[VTC](https://arxiv.org/abs/2401.00588v2)、[CachedAttention](https://arxiv.org/abs/2403.19708v1)、[Quant-LLM/FP6-LLM](https://arxiv.org/abs/2401.14112v2)；没有把相同机制重新归 07-10。
- [OPER 的推荐模型专用切片](https://www.usenix.org/conference/atc24/technical-sessions)以 DLRM embedding 表和推荐负载为主，不移作 LLM 参数并行证据。[StreamBox](https://www.usenix.org/conference/atc24/presentation/wu-hao)和 [μ-Serve](https://www.usenix.org/conference/atc24/presentation/qiu)的题摘与设置属一般固定任务推理的运行时／功耗优化，未将单次前向、GPU 流共置的对照转成自回归推理证据。同场通用网络、文件系统、数据库、安全和非相关 ML 应用未作逐项审核。

## 机构证据与缺口

- OpenAI RSS 共 1435 条现有记录，逐项取 pubDate（不是把 archive 抓取时间当发布时间）。07-10 GMT 06:30 的单一结果为范围外合作公告；不读暂缓实验方法。Anthropic 以 [2024 年相邻 News 行](https://www.anthropic.com/news?subjects=alignment)为停止边界，Prompt Evaluation 原标 07-09，没有相反日界证据。
- [Kimi changelog](https://platform.kimi.com/blog/posts/changelog)的 07-01、07-10、07-31 形成边界。07-10 只确认 Context Caching 从 Tier5 扩到 Tier3–5。三篇正文 [成本案例](https://platform.kimi.com/blog/posts/how-to-save-90-percent-with-context-caching)、[实践二](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching-2)、[实践三](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching-3)日期分别是 07-01、07-02、07-08，不能用 changelog 的合并日期重复收录，更不能把某应用的最大节费当平台性能。
- [Seed 论文英目录 2024、游标 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true)返回三个 `PublishDate=1720540800000`（日期级 07-10 机构目录字段，不补造公开时刻）。[IDA-VLM](https://arxiv.org/abs/2407.07577v1)和[LLaVA-NeXT-Interleave](https://arxiv.org/abs/2407.07895v1)对照[次日榜单](https://web.archive.org/web/20240711025604id_/https://arxiv.org/list/cs/new)的 New 项；LLaVA 家族最迟[作者 06-16 技术博客](https://llava-vl.github.io/blog/2024-06-16-llava-next-interleave/)即已有核心工作。IDA-VLM 的官方目录只链论文，不当成 07-10 完整正文。
- [Seed-ASR](https://arxiv.org/abs/2407.04675) 的 arXiv v1 提交 `2024-07-05T17:38:03Z`；官方 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2407.04675) 登记方 `arxiv.content`，`findable`，`registered=2024-07-08T03:07:30.000Z`。最低界 EDT 周日晚的公告排期与登记上界都在 07-08 北京；v2 则 07-10 提交、07-11 更新，不将机构目录的同族链接和视频附件误当新论文公开日。
- [百度千帆 July 历史条目](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)可读，07-10 是 ERNIE-Lite-AppBuilder-8K-0614 SDK 调用说明与批预测参数文档更新；不是当天新模型或训练/推理机制发布。
- [Meta 当天目录](https://engineering.fb.com/2024/07/10/)两篇 [广告尾部利用率](https://engineering.fb.com/2024/07/10/production-engineering/tail-utilization-ads-inference-meta/) 与[预测鲁棒性](https://engineering.fb.com/2024/07/10/data-infrastructure/machine-learning-ml-prediction-robustness-meta/)各有真实领域运维意义，未把被测广告服务器/通用预测运维直接认作当前基座模型或 LLM system 证据。Google 月博客确切邻界 07-09/07-18，Qwen RSS 2024 邻界 06-07/08-08，DeepSeek changelog 邻界 06-28/07-24，各限其入口实际覆盖。
- 当日档案受限的 Google Research/Pubs、FAIR Research、Z.ai Research、Seed、旧 ERNIE 与 MiniMax 的精确重开条件见报告 §5。此处不宣称对这些源取得完整零命中。
