# 发现与恢复记录 — 2025-01-10 Daily

目标窗 `2025-01-09 00:00+08:00`（含）至 `2025-01-10 00:00+08:00`（不含）。2026-12-02 10:11～10:31 +08:00 作者检查；独立终验另记。范围：每日来源的基础模型、语言/多模态生成与表示、预训练/后训练、训练推理运行时、评估、RAG/Agent；不扫每周组，不把普通领域应用、一般 HPC 或 AI for Science 纳入。用户停查的腾讯混元整源和指定 Google/OpenReview 项不访问、不切镜像或按别名恢复。

## arXiv：有界恢复，而非读取整月或换归属日

- [官方 catchup](https://arxiv.org/catchup?subject=cs.CL&date=2025-01-09&include_abs=True) 使用表单真实参数，返回 `Invalid date: 2025-01-09. Catchup only allowed for past 90 days`。现代日 RSS 不充当历史日公告。主题查询尝试 [arXiv export API](https://export.arxiv.org/api/query)：`submittedDate:[202501071900 TO 202501081900] AND (cat:cs.CL OR cat:cs.LG OR cat:cs.DC OR cat:cs.AI) AND (all:transformer OR all:"language model" OR all:agent OR all:multimodal OR all:gpu OR all:inference)`，`start=0,max_results=100` HTTP 403；不当零结果，用以下当期原始分类列表和登记元数据恢复。提交筛选本身不证公告。
- [DataCite 批页](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2501.%2A%20AND%20registered%3A%5B2025-01-09T00%3A00%3A00Z%20TO%202025-01-09T16%3A00%3A00Z%5D&page%5Bsize%5D=1000&sort=registered)，`meta.total=695`，695 个不同 DOI、无 `next`，ID `2501.04006`～`2501.04700` 连续，`registered` 极值 `02:30:54Z`～`02:48:24Z`，全部在 01-09。它只提供可能的首发与查缺种子；不是本窗全部 arXiv 发表数。按本合同 12 类过滤后共 224 个跨类去重元数据行；从题名和语义只定位主题相关项，不逐篇审这 224 行，也不按元数据当前标题/摘要代替历史 v1。
- [同期 arXiv 公告说明（固定提交）](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 给出星期三美东 20:00 的公告时点、最终 ID 不能预提前发号及 moderation 可能延迟；01-08 非所列 2025 假日。EST `UTC−05:00` 下，01-07 19:00Z 后至 01-08 19:00Z 前提交的通常最早是 01-09 01:00Z（09:00 BJT）。[DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：`registered` 是全局 handle findable 登记而非创建草稿。每项 v1 取 arXiv 提交原文并与精确 DOI 中 `arxiv.content`、`findable`、唯一 `Submitted/v1` 和 `registered` 交叉核对；所用上下界如均落同一 BJT 日期才确认。`Updated`、`Available=2025-01`、月 ID 或当前版本不当首次日期，也不当精确公告分钟。未恢复直接历史 new/replacement 邮件；只对主题所见版本信号定点核，不声明未遗漏更早 DOI 或替换件。
- 主题补检：官方 [CL](https://arxiv.org/list/cs.CL/2025-01?show=2000)、[LG](https://arxiv.org/list/cs.LG/2025-01?show=2000)、[DC](https://arxiv.org/list/cs.DC/2025-01?show=2000)、[AI](https://arxiv.org/list/cs.AI/2025-01?show=2000)、[CV](https://arxiv.org/list/cs.CV/2025-01?show=2000)、[RO](https://arxiv.org/list/cs.RO/2025-01?show=2000)、[AR](https://arxiv.org/list/cs.AR/2025-01?show=2000)、[PL](https://arxiv.org/list/cs.PL/2025-01?show=2000)、[OS](https://arxiv.org/list/cs.OS/2025-01?show=2000)、[PF](https://arxiv.org/list/cs.PF/2025-01?show=2000)、[IR](https://arxiv.org/list/cs.IR/2025-01?show=2000)、[MA](https://arxiv.org/list/cs.MA/2025-01?show=2000) 均请求 `skip=0,show=2000`，只看 arXiv ID `04006`～`04700` 段相关标题（如 `04266` 在 DC，`04519` 在 CL），不翻此段后的分页。主题词及等价讨论覆盖基础语言/视觉语言/全模态、attention/生成/推理、微调/数据/强化监督、quantization/sharding/partition/cache/GPU/runtime、检索/记忆、工具/GUI/规划、多模态生成/World Model/VLA；语义补看不直书大模型的概念条目（如 CURing、FuSe、Grokking、Statistical Uncertainty）。月目仅是身份采样，跨列按 ID 归一，不作发生日证据。
- [HF Daily Papers 01-09](https://huggingface.co/papers?date=2025-01-09) 只到当页底、不扩扫其周/月。rStar-Math、Meta-CoT、URSA、InfiGUIAgent 在已见范围，HF 的 `Published` 或 `Submitted by` 都不当 arXiv 公告日期。Search-o1、GeAR 核 v1 日期后另外留痕。

精确 DOI 入口为 `https://api.datacite.org/dois/10.48550/arxiv.<arXiv ID>`；候选原文为 `https://arxiv.org/abs/<arXiv ID>v1` 与各证据锚点。除另注外，开始于 `2025-01-09T01:00:00Z`，表内两个时间分别是 `2025-01-08` v1 提交 UTC、`2025-01-09` DOI 登记 UTC，后者来自单 DOI `registered`（登记的 `.000Z` 保留）：

| ID | Submitted/v1 UTC | registered UTC | 初筛理由或已知风险 |
| --- | --- | --- | --- |
| 2501.04144 | **01-07** 21:14:11Z | 02:34:19.000Z | 对显式动物部件约束，连续部件采样和视觉一致性，与固定 Embedding 匹配底座对照。 |
| 2501.04155 | **01-07** 21:55:56Z | 02:34:36.000Z | 通用图像库缺指定技能，按视觉子群定向造文本再去重/离群过滤；核同教师/同量消融。 |
| 2501.04167 | **01-07** 22:29:08Z | 02:34:53.000Z | reasoning SFT 单用会退，只有组合才在所测个性化任务进；报告代理评价限制。 |
| 2501.04169 | **01-07** 22:33:47Z | 02:34:57.000Z | 人体示范到机器人动作须约束物体轨迹，不只是匹配关节；核任务成功的独立分母。 |
| 2501.04173 | **01-07** 22:53:56Z | 02:35:02.000Z | 多跳源选择用图传播替部分 token 级交互，限定 WebQA 与特征。 |
| 2501.04211 | 01:11:17Z | 02:35:59.000Z | 以 activation/weight 保留真实行列做压缩，而非任意潜基底；需确认 v1 的形状、重构与性能比较。 |
| 2501.04234 | 02:17:34Z | 02:36:33.000Z | 聚合均值遮蔽任务权重和排名不确定性；以 bootstrap/分层模型作 VTAB 的诊断。 |
| 2501.04266 | 04:19:57Z | 02:37:21.000Z | Frontier 三级拓扑使统一 ZeRO++ 切分不合适；按状态分别定域。 |
| 2501.04268 | 04:30:45Z | 02:37:24.000Z | 以视频补编程示范的 VLA/action 接口；执行限原子技能与 API。 |
| 2501.04286 | 05:24:11Z | 02:37:51.000Z | decoder-only 注意力/FFN LR 的稳定边界不是单阈值；验证尺度与重复条件。 |
| 2501.04287 | 05:25:14Z | 02:37:53.000Z | 末层反传/前层零阶，区分训练内存与纯 ZO 的慢优化，小网络对照。 |
| 2501.04299 | 06:07:33Z | 02:38:11.000Z | VAR 在受限位宽/尺寸下的 TC0 上界；须区分邻文 04377 的条件时间复杂度。 |
| 2501.04304 | 06:30:31Z | 02:38:18.000Z | 扩散量化的激活离群与跨注意力文字对齐分开。 |
| 2501.04315 | 07:13:52Z | 02:38:35.000Z | 不是新 `alpha/sqrt(r)`；只核 pruned 模型 rank 与恢复的局部补充证据。 |
| 2501.04322 | 07:42:54Z | 02:38:45.000Z | 让视觉 encoder/FFN 随压缩训练保留文本通路，而非扩大全模型。 |
| 2501.04323 | 07:47:43Z | 02:38:47.000Z | 模型 IP、数据保护和成本分责审计；只写防御边界。v2 提交 01-09 02:33:04Z 不是 v2 在 01-09 BJT 公告。 |
| 2501.04325 | 07:52:12Z | 02:38:50.000Z | 时间 adapter 需按实际遮蔽训练，否则追求帧间一致会漏掉参考图语义。 |
| 2501.04336 | 08:15:29Z | 02:39:06.000Z | 以手物交互和区域/环境锚点对长视频证据编址，避免把图称真实世界状态。 |
| 2501.04377 | 09:34:15Z | 02:40:11.000Z | VAR 注意力输入幅度与可近似时间复杂度有条件门槛，非实测速率。 |
| 2501.04393 | 10:10:29Z | 02:40:36.000Z | 不改权重时用采样验证筛选自然语言经验更新；不把 held-out 迁移当无条件。 |
| 2501.04443 | 11:52:43Z | 02:41:50.000Z | 重新限定 LocalSGD/SCAFFOLD 相对 minibatch 的适用假设；须核更早正文。 |
| 2501.04473 | 12:54:05Z | 02:42:38.000Z | 低资源 QE：用人类同尺检验通用 LLM judge 能否替代专用 encoder；评分缺失与按语种训练会翻转局部结果。 |
| 2501.04519 | 14:12:57Z | 02:43:47.000Z | 代码执行筛步、终局反馈导训练树偏好、分轮更新 policy/PPM；[作者 GitHub](https://github.com/microsoft/rStar/tree/rStar-math)另记录 `01/09/2025` paper release，代码日后。 |
| 2501.04561 | 15:18:09Z | 02:44:50.000Z | 分开跨模态对齐与轻 decoder、语音偏好训练；历版标题不同，v2 提交当天不等公告。 |
| 2501.04568 | 15:32:12Z | 02:45:01.000Z | 用自描述与预训练 grounding 的反馈作 alignment，对所谓无监督保留外部来源。 |
| 2501.04575 | 15:45:21Z | 02:45:11.000Z | GUI 的 grounding 与期望/实际反思机制分阶段 SFT，是否增长闭环成功须核实验。 |
| 2501.04641 | 17:47:06Z | 02:46:54.000Z | 近最优对比目标是否保留下游所需信息，作者给近似充分性与生成模型假设。 |
| 2501.04652 | 18:05:30Z | 02:47:10.000Z | 用单一指令检索 encoder 替多域独立部署，有未见任务迁移证据需要核定。 |
| 2501.04661 | 18:15:10Z | 02:47:25.000Z | 用构式相似/不似样本测语义泛化；不把低相似证明无污染。 |
| 2501.04662 | 18:15:47Z | 02:47:26.000Z | Arabic/English 平行实体实验定位词义多义性与语种共享字符下的分词混杂。 |
| 2501.04670 | 18:30:53Z | 02:47:38.000Z | 细粒度视觉对应性压力，单独测 object-level discrimination 不等整体 VQA。 |
| 2501.04682 | 18:42:48Z | 02:47:56.000Z | 区分可见 CoT 与为选择它的搜索轨迹；原型诊断与训练路线不等完整配方验证。 |
| 2501.04686 | 18:49:41Z | 02:48:02.000Z | URSA v1 让图像误读与逻辑步骤错分别有 process supervision；与后续重命名及版本分离。 |
| 2501.04689 | 18:52:03Z | 02:48:07.000Z | 可编辑 sparse point diffusion 与 mesh regression 分责；精确 v1 为同家族证据，候选记当日技术产物正式开放。 |
| 2501.04693 | 18:57:33Z | 02:48:13.000Z | 语言 + 对比监督把稀缺感官接入 VLA；同核心技术原文有 2024 文件及 workshop 线索。留日归属缺口，不入候选。 |
| 2501.04694 | 18:58:15Z | 02:48:14.000Z | 语义 feature tree 的深/宽控制合成代码复杂度与多样性。 |
| 2501.04695 | 18:58:22Z | 02:48:16.000Z | 旧相关性尺用作在线选片，再把固定 top-k 换至多 k；仅所测模态 RAG。 |
| 2501.04697 | 18:58:48Z | 02:48:19.000Z | 所拟采用的机制与 GPT2 负对照在旧 ICLR 匿名稿已出现，不按 v1 视为当日新机制，留日期归属缺口。 |
| 2501.04698 | 18:59:01Z | 02:48:21.000Z | 多概念视频条件应分离身份表示和注入路径，不需逐例微调。 |
| 2501.04699 | 18:59:35Z | 02:48:22.000Z | AR 同一视觉 token 接口覆盖多种编辑条件；跨范式比较需保留数据与控制条件。 |

## 处置、缺口与负例

- [DispFormer v1](https://arxiv.org/abs/2501.04366v1)（地球物理反演及深度先验）、[LLM4SR](https://arxiv.org/abs/2501.04306v1)（科学应用综述）属暂缓范围；[A Survey on LLMs v1](https://arxiv.org/abs/2501.04040v1) 完整摘要没有超出既有机制综述的可复查增量。[Developing a Modular Compiler](https://arxiv.org/abs/2501.04503v1) 标题/主题是 C 子集编译器，不因 cs.DC/CL/PL/PF 分类交叉自动进入大模型编译。一般 HPC 的 [Recorder](https://arxiv.org/abs/2501.04654v1) 把跨进程重复 I/O trace 压缩，已读题摘未见模型训练/恢复状态或数据管线验证，不由可类比性入选；[NPTP](https://arxiv.org/abs/2501.04489v1) 的交换对象是 IoT 卷积图像 tile halo，不是大模型执行/分片通信。
- [AICat](https://arxiv.org/abs/2501.04014v1) 增 DCAT 的法规目录描述，所提的主要增量是专用报告 schema，没有资产物理版本、运行时兼容或验证改变可采用；不以法规理由推政策结论。[Do LLMs Exhibit Multimodal Feature Transfer?](https://arxiv.org/abs/2501.04138v1) 查全文 §3/6，方式之一主要跨 GPT-4o/Turbo 未披露配平，任务集中在隐蔽沟通打分，不能将结果新增解读为跨模态训练迁移机制。[BiasGuard](https://arxiv.org/abs/2501.04142v1) 实验是表格领域的 CTGAN 合成加部署后分类输出，未建立大模型推断/监督的设计约束。[IOLBENCH](https://arxiv.org/abs/2501.04249v1) 原摘要只给 olimp 题集和题类比较，未披露分辨更通用推理机制的受控因素；同日已采用针对相似／非典型句式的诊断，前者不因另一榜单独再入。
- [Agent Laboratory v1](https://arxiv.org/abs/2501.04227v1) 的当窗 arXiv 公告可定位（`Submitted/v1=01-08T01:58:42Z`，`registered=01-09T02:36:23.000Z`）；§3–5 旨在科学发现应用路线，阶段工作流、人类参与和自动写稿的结果集中其科学任务，未隔离一项可移植的 workflow 机制或可靠性边界。不能按论文数量、替代人工成本或 review-LLM 评分收录；遵守 AI for Science 暂缓，不扩扫其余实验和应用。[FrontierNet](https://arxiv.org/abs/2501.04597v1) 是 RGB+深度先验的专用几何探索器，其运行仍有显式 3D anchoring 和传统路径规划，不把普通机器人算法当作通用 VLA 或可更新环境模型。[IPTalker](https://arxiv.org/abs/2501.04586v1) 只对可见 talking-head 局部重绘的 alignment/warp/inpainting 级联，在任务内保纹理的结果不传成通用模态绑定。[GE-Adapter](https://arxiv.org/abs/2501.04606v1) §3–4 看到 temporal consistency、filter、shared tokens 的编辑器组合，以所选编辑类别的平均质量和部件开关为主；未建立优于已纳入的按遮挡输入改变学习目标的单独适用边界。明确排除后不为它们追加首次日期请求。
- 下列五项已读精确 v1 摘要、单 DOI `arxiv.content/findable` 与同期公告规则；区间仍跨北京时间日期，保留但不入候选。时刻是下界和登记上界，不是实际公告时间：

| 标识 | v1/DOI 联合界 (UTC) | 未解决的当窗贡献与恢复条件 |
| --- | --- | --- |
| [2501.04012v1](https://arxiv.org/abs/2501.04012v1) | 2024-12-19 01:00 ～ 2025-01-09 02:31:02.000 | 视频近似 cache 的稀疏存储与 object/background 解耦；[作者目录](https://desensunubw.github.io/desen.sun.github.io/) 无有界日，需当期官方公告或带时间的原件。 |
| [2501.04038v1](https://arxiv.org/abs/2501.04038v1) | 2025-01-06 01:00 ～ 01-09 02:31:42.000 | 将压缩音视频与 N-best 合成二次校纠输入；等可定位 v1 的官方公告或作者公开原件。 |
| [2501.04052v1](https://arxiv.org/abs/2501.04052v1) | 2025-01-08 01:00 ～ 01-09 02:32:03.000 | 重用低位宽 FP 负零码点，不是后来 v3 的 NVFP4 格式；当前 Cornell 目录只给后版本，需目标 v1 公告或原作者同时期披露。 |
| [2501.04070v1](https://arxiv.org/abs/2501.04070v1) | 2025-01-08 01:00 ～ 01-09 02:32:30.000 | many-shot 优势重权；v2 01-09Z 提交或元数据更新均不定 v1 公告日，需原公告和可比较版本。 |
| [2501.04150v1](https://arxiv.org/abs/2501.04150v1) | 2025-01-07 01:00 ～ 01-09 02:34:29.000 | 大小 MLLM 有条件的视觉能力反侧；需确定同一 v1 日期的原始公告。 |

- `2501.04693` FuSe：当前[作者项目页](https://fuse-model.github.io/)及[同核心 PDF](https://fuse-model.github.io/static/FuSe.pdf)；[GitHub 项目历史](https://api.github.com/repos/fuse-model/fuse-model.github.io/commits?path=static%2FFuSe.pdf)显示 `dbfe456fa6c79d0549f7f7ab51d5f47237ffaa0a` `2024-11-09T00:17:37Z` 添加 PDF；旧 Actions/Pages deploy 查询没有可核同一部署，作者 CV 也只是活动线索。无法把 commit 当公开，也不能忽略具体同核心早稿。[精确 v1](https://arxiv.org/html/2501.04693v1) §III–V／Figs. 5,7 保留对照：相对只调视觉，在购物袋遮挡任务增量更大，台面/按钮仍有便宜视觉基线，末端历史只 0.4s；不进入本日报正面证据或 Books。重开需取得当时对外部署记录、早期公开档案或能确定时点的原始发布。
- `2501.04697` Grokking：已读 [匿名旧版](https://openreview.net/notes/edits/attachment?id=zmEkJpBEQh&name=pdf) p1–2／App. G p19，`NLM→logit scaling→Softmax Collapse`、StableMax/⊥Grad 及 GPT2-Small 的 loss/attention 替换退化与 [arXiv v1](https://arxiv.org/html/2501.04697v1) §3／App. G 同核心，甚至 WikiText-103 正文与 WikiText2 图注的口径不一致也已出现。max-shift防溢出不保证保存尾项；正确类概率被舍到 1 会丢其 `p_y−1`，并不证明所有梯度总为零。该材料的拟采用点不能按新修订进本日；[根论坛](https://openreview.net/forum?id=TvfkSyHZRA) challenge，API HTTP 403，需老稿首次可公开访问的 `pdate` 或带时原件后再归档，书稿不据此改动。
- 窗外：[Search-o1 v1](https://arxiv.org/abs/2501.05366v1) `Submitted/v1=01-09T16:48:17Z`、`registered=01-10T02:49:14.000Z`，共同界 BJT 01-10；[GeAR v1](https://arxiv.org/abs/2501.02772v1) `Submitted/v1=01-06T05:29:00Z`、`registered=01-07T03:39:29.000Z`，共同界 BJT 01-07；[Transformer² v1](https://arxiv.org/abs/2501.06252v1) 最早 01-10 01:00Z、`registered=01-14T03:27:48.000Z`，全部不在本窗，范围跨日不强行赋同一天。发现日和推荐日不改真实归属。
- 首批独立 PRE：`/root` 打开 `04266/04519/04682` exact v1 与三个 DOI，校准日期/准入/评分 7/8/6；抽 `04366`、`04040` 明确排除及 `04052` 版本/日期陷阱。三项不得重复做相同 PRE；后续实际证据/Books 和其他题摘未获该批覆盖。

## 机构目录与定点触发

- Seed：公开目录 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=50&page_token=0)及 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=50&page_token=0)，header `x-tt-locale: US`，均返回 `StatusCode=0`、公开页 19/17 个，`next_page_token=20`。按 `ArticleMeta.PublishDate` 毫秒 epoch 转 BJT；升序论文首项为 `2025-01-13T16:00:00Z`（01-14），Blog 首项征稿 `01-05T16:00:00Z`（01-06）、下一语音发布 `01-19T16:00:00Z`（01-20）。读到首个越窗项后停止；不用后来的 `UpdateTime`，不从征稿倒扩会议。
- Meta：[官方论文 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent)直取 HTTP 200，结果段从 2025-02-06 降到 01-04。百度[千帆变更日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)直取 HTTP 200 逐行读 01-09 发布；四行是兼容/操作或既有模板，不增加方法级证据，日表保留此正命中和排除。
- MiniMax 只到最近三条官方产品/模型日期，Google Research 单站和 Z.ai 无日粒度相邻完整历史页；未用搜索排名替原始目录。腾讯混元及指定 Google/OpenReview 记录仍保持用户停查，不涉及任何额外入口。
- 仅按需检查三个精确 OpenReview 路由：`04234` [作者页](https://rlongjohn.github.io/research.html)的 2024 Workshop 记录链接现 arXiv，[会议征集说明](https://sites.google.com/berkeley.edu/bb-stat/call-for-papers)表明没有 archival proceedings，定点会议组搜索未给更早全文；`04443` 由 PMLR 链至 `DCt4v3Siky` 的论坛触发 challenge，正式论文在 5 月；`04697` 旧稿结果见上。没有把同属于某会议当作本日触发全部会议发布。
- SPAR3D 同家族正式 release [公告](https://stability.ai/news-updates/stable-point-aware-3d)中的 itemprop `datePublished=2025-01-08T19:43:40+0000`，同日 BJT 有 code/weights/API；[技术简述页](https://stability.ai/research/spar3d-stable-point-aware-reconstruction-of-3d-objects-from-single-images) `datePublished=2025-01-08T08:21:00+0000`、`dateModified=2025-12-11T21:58:24+0000`，不拿回改后的链接证明 Jan 8 原文逐字或完整技术正文初公开。NVIDIA CES Jan 6 预告亦不同。未扫描 Stability 其余产品。

当窗独立终验和 Ch23/Ch39 写后复核已完成，见日报 §6。日期及目录保留不纳入已验候选，仅按日报 §5 指定原件定点重开。
