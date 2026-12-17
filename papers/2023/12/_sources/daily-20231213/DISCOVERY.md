# 2023-12-13 Daily：首批准入交接

本日来源窗是北京时间 2023-12-12；UTC [2023-12-11T16:00:00Z, 2023-12-12T16:00:00Z)。2026-12-09 22:21 +08:00 首批检查。无 Catchup、无暂停来源访问。

[当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231212&to=20231212&filter=statuscode:200&output=json)定位 [05:11:04Z](https://web.archive.org/web/20231212051104id_/https://arxiv.org/list/cs/new)、[06:08:48Z](https://web.archive.org/web/20231212060848id_/https://arxiv.org/list/cs/new)和[右界前 15:51:55Z](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new)。实际均 HTTP 200，前两份 2,276,536 B，SHA-256 `383cd2e8c5af8c72526972c014b63e5a5c5ee57f5deef4a14f3425ef2159842c`；后者 2,276,546 B，SHA-256 `b388d288fa86a51f75a1d04fc0efbc28e4fd8e0dc3ee1aaf6d74e9c158364f83`。早/晚两榜解析所得栏目、栏目内顺序、ID、题名、题摘、分类逐条一致：Tue, 12 Dec 23，670 New / 68 Cross / 401 Replacements。页栏数不是待审论文数。该日标签与 [2023 官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)普通美东周一 20:00 的 BJT 换日相符；公开日以实际原榜，非提交日。

限定 12 个注册表 CS 分类和语言/基础模型、学习/优化、GPU/端侧量化、分布式训练、长上下文、生成/多模态、工具 Agent 和 World Model 主题切片；跨三栏标题补检后才读下列完整题摘。标准/深入只在校准后做，不视其余标题、Cross 和 Replace 为逐篇已完成。

| 首批原始题摘/正文 | 拟准入和待核边界 |
| --- | --- |
| N8 [StableQ](https://arxiv.org/abs/2312.05272v1) | 拟 2+1+2=5，Ch49。缺原数据时 PTQ 不宜拿无关生成样本代校准；用生成样本过滤与少样本 token 反演构造校准输入，核有限评估的分布距离和生成成本，不外推视觉分类到所有模型。 |
| N49 [Apparate](https://arxiv.org/abs/2312.05385v1) | 拟 3+2+2=7，Ch56。动态负载下 batch 与精度门槛互相牵制，用早退路径的持续反馈适配已挂分支。区分用户时延与后端实际完成工作，核准确度、吞吐和尾部，避免把 median 当 SLO。 |
| N119 [Pensieve](https://arxiv.org/abs/2312.05516v1) | 拟 3+2+2=7，Ch45。跨轮缓存历史使新请求不再重算全历史，多层 GPU/CPU 保存与块化多 query attention 共同分担拷贝和计算。核跨轮间隔、淘汰/搬移、同 vLLM 基线和增量计算边界。 |
| N192 [Batched LoRA / FLoRA](https://arxiv.org/abs/2312.05677v1) | 拟 2+2+2=6，Ch30。每请求 adapter 异构导致逐 adapter 串行分组；以逐样本权重承载联合 minibatch。核作者的精度和运行时证据，不能从按样本表达性推出大并发吞吐。 |
| N197 [Agile-Quant](https://arxiv.org/abs/2312.05693v1) | 拟 2+2+2=6，Ch49。权重低比特并不等于边缘 CPU 上低位激活有效执行；将 outlier 约束、token pruning 和 SIMD 低位执行结合，核质量损失、设备指令和端到端成本分母。 |
| N267 [ASVD](https://arxiv.org/abs/2312.05821v1) | 拟 2+1+2=5，Ch49。普通权重近似未利用激活分布，做 activation-aware 分解和逐层校准，核 outlier/秩选择、压缩率及实际代价，不把参数少当作解码必然更快。 |
| N319 [Fine-Tuning or Retrieval?](https://arxiv.org/abs/2312.05934v1) | 拟 2+2+3=7，Ch76。检索/参数化知识更新不只是经验选边，区分已见与新知识的作者对照给出部署选择条件。核检索上下文权限、事实变体曝光与相关评估协议，不笼统写所有 RAG 更好。 |
| N392 [Vary](https://arxiv.org/abs/2312.06109v1) | 拟 2+2+2=6，Ch23。单一 CLIP 视觉表示面对文本密集文档时存在粒度边界；训练并补入细粒度视觉表征，与原有表示保留比较。核 OCR/DocVQA 与一般视觉任务的分母，不把视觉 vocabulary 与离散文本 tokenizer 等同。 |
| N599 [Functional GD in Context](https://arxiv.org/abs/2312.06528v1) | 拟 3+1+3=7，Ch4。把线性 ICL/GD 玩具对应推进到非线性构造与任务匹配，核可实现性、训练是否学到相关解和外推边界，不声称所有 LLM 作同一算法。 |
| N632 [ReST-EM](https://arxiv.org/abs/2312.06585v1) | 拟 2+2+3=7，Ch29/Ch31 待定唯一 owner。用可核二元结果筛自产解再监督微调；核轮次、采样与同训练预算对照，保留 verifier 有效性、反馈稀缺和迁移限制。 |
| N669 [W.A.L.T](https://arxiv.org/abs/2312.06662v1) | 拟 2+2+3=7，Ch24。图像/视频联合训练受时间帧和显存耦合，因果 encoder 统一 latent、窗口注意力拆时空；核质量、生成时长、条件和级联成本，不把帧连贯作 action-conditioned world model。 |
| 表外 [Microsoft Phi-2 技术披露](https://www.microsoft.com/en-us/research/blog/phi-2-the-surprising-power-of-small-language-models/) | 作者页标 12-12，早期 Ignite 提及和此处技术披露分开；拟 2+2+2=6，Ch28。小模型训练有数据混合与从 1.3B 扩容起点，组合实验给参数规模以外的取舍；重点核稿件是否支持分别归因、去污染和公开评测协议，不仅记模型排名。 |

代表排除/未定：N11 [PAIR](https://arxiv.org/abs/2312.05276v1)完整题摘所列部署与教师蒸馏都围绕营销 KG 和受众定向，未证通用训练/推理/Agent 新边界。C13 [材料结构发现](https://arxiv.org/abs/2312.05472v1)题名明确是暂缓的科学应用，不以扩散模型核心方法自动纳入。N608 [LLM360](https://arxiv.org/abs/2312.06550v1)技术报告 arXiv 榜属 12-12，但作者[技术发布博客](https://www.llm360.ai/news/introducing-llm360-fully-transparent-open-source-llms.html)原页标 12-11，已公开中间权重、每步数据顺序的主要交付命题。本日暂不把同一披露重复计为新贡献；如精确技报与早期博客/PDF 有可核的新对照或此前无正文，要在该家族下区分论文与 release；不能只凭较早博客标题认定同版正文已公开。官方发布线索回接 12-12 报告的 12-11 窗。

恢复点：待非作者校准首批；并行完成每日机构档、按需触发、Cross/Replace 的重要修订与尚未充分读完的当日主题项。只说明已恢复 arXiv 批次与初筛边界，不称已完成任何完整日级 gate。

## 机构日期定点补核

- [Seed 2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实查论文与博客，分别请求 `x-tt-locale: US`/`CN`，正文年份 2023、页 0、size 20、正/倒序各一遍，均 HTTP 200、`has_more=false`；US 论文实返 11/12，CN 论文声明 12 但无实体，博客 US/CN 各 `total=0` 且无实体（仅该接口，不证历史技术发布全集）。US 两个最近名字/字段是 Vista-LLaMA（ID 52，`PublishDate=1702310400000`，目录归北京 12-12）与 PixelLM（ID 51，北京 12-04）。缺失的一条 US 和 CN 未返实体均保留缺口，只在取到带身份、时间的可见实体或具名同期原件时按日重开。
- [Vista-LLaMA v1](https://arxiv.org/abs/2312.08870v1)唯一 v1 提交为 12-12 09:47:59Z，[DataCite 同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.08870) arxiv.content、findable 登记为 12-15 02:32:12Z，组合区间跨日。[真实 12-15 New 榜 N219](https://web.archive.org/web/20231215060316id_/https://arxiv.org/list/cs/new)确认当时 arXiv 公告批次；当前 Seed 目录的日期字段恰与提交日期同日，[团队项目页](https://jinxxian.github.io/Vista-LLaMA/)未提供可界定 12-12 正文的一方首发时间。不能据目录标签把全文算入本窗。只在取得 12-12 同核心原稿/项目页的同期可访问快照、带日期的 release 或可界定历史公开性的动态源时重开本窗；arXiv 12-15 线索转交其日期作者。
- [千帆 2023 年 12 月平台变更日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)查看 12-08、12-13、12-15 的日期边界：未列北京 12-12 的独立项目变化，不迁入 12-13 安全字段或 12-15 的介绍视频。这只约束平台日志，不补齐 ERNIE 研究档。
## LLM360 正文同一性定点复算

[作者现存 PDF](https://www.llm360.ai/reports/LLM360-Towards-Fully-Transparent-Open-Source-LLMs.pdf)与 [arXiv v1](https://arxiv.org/pdf/2312.06550v1)均实取 15 页、哈希与非作者一致；归一化字母与数字后，除第 1/3 页外其余 13 页词序相同，两页相似度约 0.984/0.991，未见两份现存 PDF 有不同实验。生成元数据分别 12-19 19:46:32Z 与 12-12 02:50:12Z，只说明当前站点文件不证明 12-11 同版可见；不证明 12-11 没有早稿，也不当公众时钟。站点早 PDF exact CDX 未捕获。[作者现行 12-11 博客](https://www.llm360.ai/news/introducing-llm360-fully-transparent-open-source-llms.html)已披露中间权重和对应数据序列，不因 12-12 上架再计。仅将 [v1 §5](https://arxiv.org/html/2312.06550v1#S5) 中博客核心未见的失稳对照送再校准：把发生问题的数据块移到训练末段仍复见 NaN，削弱「全由训练时段导致」，不排除精度、随机状态等混杂，更不是数据单因果。若取得早期同核心正文或同实验作者记录，仅重开此家族；尚非正式候选。

正式合作普发的新增时钟：[合作方原文](https://www.cerebras.ai/press-release/cerebras-petuum-and-mbzuai-announce-new-open-source-crystalcoder-and-llm360-methodology-to-accelerate-development-of-transparent-and-responsible-ai-models)对照[同稿落地](https://markets.financialcontent.com/stocks/article/bizwire-2023-12-11-cerebras-petuum-and-mbzuai-announce-new-open-source-crystalcoder-and-llm360-methodology-to-accelerate-development-of-transparent-and-responsible-ai-models)，后者 HTTP 200，机器字段 `2023-12-11T16:00:00.000Z` 与可见 `11:00 AM EST` 一致，即本窗左界。它确证具名 CrystalCoder 及开放训练工件的同期机构披露，不替精确 v1，也不证明作者博客/制品的全球首见时间。新闻稿未含 Amber 迁移数据块的 NaN 对照，不用它否决具体论文证据；公开性、技术增量仍按同一家族一次处置。
