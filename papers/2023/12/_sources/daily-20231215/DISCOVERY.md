# 2023-12-15 Daily：首批准入交接

来源窗北京时间 2023-12-14；UTC [2023-12-13T16:00:00Z, 2023-12-14T16:00:00Z)。2026-12-09 22:26 +08:00 检查。没有使用 Catchup、没有访问暂停来源。

[当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231214&to=20231214&filter=statuscode:200&output=json)的 [05:02:40Z](https://web.archive.org/web/20231214050240id_/https://arxiv.org/list/cs/new)、[06:21:54Z](https://web.archive.org/web/20231214062154id_/https://arxiv.org/list/cs/new)与[右界前 15:47:41Z](https://web.archive.org/web/20231214154741id_/https://arxiv.org/list/cs/new)实际均 HTTP 200；早段 1,222,208 B、SHA-256 `950731202579694b0a93acae28dd0a34d4879023d01a88c2b5c84afa683f493b`，中/晚两份 1,222,146 B、同 SHA-256 `34f19fbfbd8447c3c82c9929810c7b4ded8009a45726be4292c68f9d5559361a`；都显示 Thu, 14 Dec 23，339 New / 60 Cross / 208 Replace。以原榜定日，参考 [同期 ET 公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)核北京时间换日，不把名单日换成本地提交日。只按约定 12 个 CS 分类搜语言/优化、推理与 GPU、立体表示/多模态、分布式执行/agent 主题；607 是整榜栏目位，不是已审家族数。

| 首批完整题摘 / 原始正文 | 拟准入及关键证据边界 |
| --- | --- |
| N3 [Alignment with Elastic Reset](https://arxiv.org/abs/2312.07551v1) | 拟 2+2+3=7，Ch31。与显式 KL 惩罚不同，从在线权重/指数移动平均/原始权重三个时钟做重置以控制 reward 与语言能力漂移的取舍；区分 benchmark、步数配平与真实 RLHF 稳定性。 |
| N91 [Tell, don't show](https://arxiv.org/abs/2312.07779v1) | 拟 2+2+3=7，Ch4。控制声明性信息和过程样本冲突，检验声明逻辑后果的小概率转移；定点核排除词匹配的实验和绝对效应、规模反侧。不是天气领域研究，也不推出模型可靠遵循冲突的知识。 |
| N152 [Modality Plug-and-Play](https://arxiv.org/abs/2312.07886v1) | 拟 2+2+2=6，Ch23。资源受限时不在所有模态都经过输入层的固定通路上做弹性切换，用可调的后部 block 接口来少算不用的感知流；核 runtime adaptation 训练成本和 nuScenes-QA 评价，不授真实闭环控制收益。 |
| N181 [CBQ](https://arxiv.org/abs/2312.07950v1) | 拟 2+2+2=6，Ch49。逐块独立 PTQ 误差传播，以交叠的跨块重构和 outlier 预处理调精度；核分量消融、校准预算及 W4A4 等真实执行，不凭量化表示断言提速。 |
| N197 [SwitchHead](https://arxiv.org/abs/2312.07987v1) | 拟 3+2+3=8，Ch15。MoE 放在 value/output 投影使 routing 不必增加同量的注意力矩阵；核参数匹配、质量、wall clock、长度和硬件；保留 surviving heads 对序列长度的计算项，不把少矩阵说成线性 attention。 |
| N279 [Chat-3D v2](https://arxiv.org/abs/2312.08168v1) | 拟 2+2+2=6，Ch23。多物体对话需要稳定指代，显式对象 ID 将属性与几何关系映射为两个表示；核对象跟踪是否假定、错误观测下对应关系和不同评价，不能直接当持续 world state。v2 是项目名，arXiv 精确版本是 v1，比较较早项目是否已有命题。 |
| N332 [Distributed Inference and Fine-tuning over the Internet](https://arxiv.org/abs/2312.08361v1) | 拟 3+2+2=7，Ch52；候选增量限于设备掉线时的恢复、异构设备动态分配和可复查的人群/网络对照；[早期 Petals 2209.01188](https://arxiv.org/abs/2209.01188)已提出互联网分享计算，不在此重计框架基元。核实际新机制、网络工作点和相对 offload 的比较，不用此案替数据中心 collective。 |
| SRC-OPENAI [Weak-to-strong generalization](https://openai.com/index/weak-to-strong-generalization/) | [官方 RSS](https://openai.com/news/rss.xml)发布时间换算为 BJT 12-14 08:00，与发布页的 12-14 一致。拟 3+2+3=8，Ch31/Ch66 待定唯一 owner。弱标签监督强模型时能否恢复超过弱教师的能力是可测试问题；核可测任务、强监督上界、共识/置信目标与对照，不外推到超人安全保证或脱离人类标签。后续 arXiv 不是本窗唯一时钟。 |
| SRC-OPENAI [Practices for Governing Agentic AI Systems](https://openai.com/index/practices-for-governing-agentic-ai-systems/) | 官方 RSS 换算 BJT 12-14 16:00。同日 whitepaper 拟核 Ch84，2+2+2=6：以 lifecycle 不同责任方的约束为验收问题，而非仅增加一个模型安全分数；精读是否确有可区分的开发/部署/运行责任机制。政策建议不等实现或风险已验证。 |
| SRC-GOOGLE-AI [FunSearch 正式论文](https://www.nature.com/articles/s41586-023-06924-6)／[作者发布](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/) | 发行方和作者均记 12-14，暂按日期字段。边界候选 2+2+3=7，Ch79：仅核领域可替换的执行反馈如何处置生成的程序、并行异质候选和评价预算，以及改换评价器后有什么成立条件。cap-set 等数学成果及科学应用路线仍暂停，不借此进入 Books。独立校准若判断机制不可与领域结果分离，则按范围排除。 |

代表排除 / 未定：

- N116 [Stable Rivers](https://arxiv.org/abs/2312.07833v1)用了现成 Stable Diffusion 和条件图去测河流地貌表现，完整题摘的实质变化是地学场景表现和偏差；属暂缓范围。N7 [PaperQA](https://arxiv.org/abs/2312.07559v1)读完题摘：科学全文 QA / LitQA 的应用与专门评价有价值，但尚未给出可独立归因于新检索/runtime 机制的增量；保持科学应用暂停，若出现确切可迁移的机制和控制才重开。
- [Imagen 2 技术公告](https://cloud.google.com/blog/products/ai-machine-learning/imagen-2-on-vertex-ai-is-now-generally-available?hl=en)的原始 `published_time=2023-12-13T15:00:02-0800`，即北京 12-14 07:00:02；日期已闭合。官方正文是 allowlist 的服务模式、平台功能和产品示例；未披露可核的改进架构、训练设置和对照。先记录发布约束，不把有产品功能认成研究增量；另核 Google 的公开 watermark 契约是否实质改变。
- R88 [DPO](https://arxiv.org/abs/2305.18290)、R196 [ReST-EM](https://arxiv.org/abs/2312.06585)是修订信号，不按首次公开重复入选，也不只凭版本号排除。保留 Replace 栏作为精确子版/关键变化待核点，不拿 DOI 初建判修订日。附加的新评估/安全项只核防御性判断，不复现攻击。

恢复点：等待独立首批准入校准，同时继续机构历史档、需要深核的修订事件、按需触发的实际批次与当窗其它主题。此文件不是正式验收，作者未写 §6。

## 机构日期定点补核

- **OpenAI 日期校正**：上表是首批现行 RSS 时钟。新增的[同期正文复取与恢复点](OPENAI_TIME_CHECK.md)已覆盖两条待审归属：仅凭该 RSS 不继续作为正式候选；已证可见载荷归 BJT 12-15，前窗若获同核心同期原件再定点重开。

- [Seed 2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实查论文与博客，分别请求 `x-tt-locale: US`/`CN`，正文年份 2023、页 0、size 20、正/倒序各一遍，均 HTTP 200、`has_more=false`；US 论文实返 11/12，CN 论文声明 12 但无实体，博客 US/CN 各 `total=0` 且无实体（仅该接口，不证历史技术发布全集）。US 两个最近名字/字段是 Vista-LLaMA（ID 52，`PublishDate=1702310400000`，目录归北京 12-12）与 PixelLM（ID 51，北京 12-04）。缺失的一条 US 和 CN 未返实体均保留缺口，只在取到带身份、时间的可见实体或具名同期原件时按日重开。
- [千帆 2023 年 12 月平台变更日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)查看 12-08、12-13、12-15 的日期边界：未列北京 12-14 的独立项目变化，不迁入 12-13 安全字段或 12-15 的介绍视频。这只约束平台日志，不补齐 ERNIE 研究档。
