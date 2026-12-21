# 2023-10-07 Daily：发现与日期核验

本日唯一窗口为北京时间 2023-10-06，UTC 半开窗 `[2023-10-05 16:00, 2023-10-06 16:00)`。报告作者仅拥有本日日报及同日来源文件，不写共享 Books、索引和 Learning State。其他日期仅为同一家族去重或定位。

## arXiv 发现与日期

- [cs/new 原榜回放](https://web.archive.org/web/20231007141030id_/https://arxiv.org/list/cs/new)：1,136,264 bytes，SHA-256 `644fbe9d955581a53efb6258da16677205cecdc1ad7364c6946bef965613cfb1`，读到 HTML 尾。原站标题把征集时段 10-04 至 10-05 与公布 10-06 分开，三段公布标签均为 Fri, 6 Oct 23。New #1–309、Cross #310–352、Replacement #353–580。归档实际抓取 10-07 14:10:30 UTC，绝非候选发布日期。此为完整原榜回放，不是按现代提交时刻重建的虚拟公告档。未使用 Catchup。
- [同期官方排期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：周四 20:00 美国东部时间在北京时间为周五 08:00（EDT），用于核对名义发布，不是某篇的实测秒。官方 v1 确版身份和 Fri New 正榜才是归属主证据。DOI 登记是同窗旁证，不是独立的公开稿首发证明；尤其 EcoAssistant 的提交时间较早，不能用时间上下界推为 10-06。
- 主题实扫：原榜从 New 到 Cross/Replacement 搜 language/foundation/large models、Transformers、attention、上下文、retrieval、agent、multimodal、diffusion、GPU、accelerator、compiler、quantization、pruning、distillation、memory、robot manipulation，并用不含这些词的边缘标题和主题类别补看。首批只保训练 CP、动态检索、程序示例优化、良性查询代理、语言模型内部记忆、扩散量化、词表迁移。安全敏感的来源停止在识别主题或防御结论层，不搜攻击机制。不得把全榜 580 当作有效候选或逐篇深读数。

| 家族 | Fri New / 确版 | 同日 DOI 注册 UTC（不等公告时刻） |
| --- | --- | --- |
| 2310.03294 LightSeq | [v1](https://arxiv.org/abs/2310.03294v1) | [01:32:13](https://api.datacite.org/dois/10.48550/arXiv.2310.03294)；现 DOI 标题为 DistFlashAttn，同 ID |
| 2310.03214 FreshLLMs | [v1](https://arxiv.org/abs/2310.03214v1) | [01:24:17](https://api.datacite.org/dois/10.48550/arXiv.2310.03214) |
| 2310.03714 DSPy | [v1](https://arxiv.org/abs/2310.03714v1) | [02:15:32](https://api.datacite.org/dois/10.48550/arXiv.2310.03714) |
| 2310.03046 EcoAssistant | [v1](https://arxiv.org/abs/2310.03046v1) | [01:08:35](https://api.datacite.org/dois/10.48550/arXiv.2310.03046) |
| 2310.03052 Memoria | [v1](https://arxiv.org/abs/2310.03052v1) | [01:09:02](https://api.datacite.org/dois/10.48550/arXiv.2310.03052)；当前标题异于 v1，同 ID |
| 2310.03270 EfficientDM | [v1](https://arxiv.org/abs/2310.03270v1) | [01:29:29](https://api.datacite.org/dois/10.48550/arXiv.2310.03270) |
| 2310.03477 Tik-to-Tok | [v1](https://arxiv.org/abs/2310.03477v1) | [01:50:13](https://api.datacite.org/dois/10.48550/arXiv.2310.03477) |
| 2310.03739 AlignProp（保留） | #305，[v1](https://arxiv.org/abs/2310.03739v1) | [02:18:19](https://api.datacite.org/dois/10.48550/arXiv.2310.03739) |
| 2310.03094 MoT | #23，[v1](https://arxiv.org/abs/2310.03094v1) | [01:13:31](https://api.datacite.org/dois/10.48550/arXiv.2310.03094) |
| 2310.03184 Groundedness and Human Preference | #63，[v1](https://arxiv.org/abs/2310.03184v1) | [01:20:57](https://api.datacite.org/dois/10.48550/arXiv.2310.03184) |
| 2310.03328 Adapt-Retrieve-Revise | #133，[v1](https://arxiv.org/abs/2310.03328v1) | [01:35:47](https://api.datacite.org/dois/10.48550/arXiv.2310.03328) |
| 2310.03337 Denoising Diffusion Step-aware Models | #139，[v1](https://arxiv.org/abs/2310.03337v1) | [01:36:33](https://api.datacite.org/dois/10.48550/arXiv.2310.03337) |
| 2310.03686 DecoderLens | #283，[v1](https://arxiv.org/abs/2310.03686v1) | [02:12:53](https://api.datacite.org/dois/10.48550/arXiv.2310.03686)，[大学库](https://research.rug.nl/en/publications/decoderlens-layerwise-interpretation-of-encoder-decoder-transform/)明确只标 10-05 Submitted |
| 2310.03731 MathCoder | #301，[v1](https://arxiv.org/abs/2310.03731v1) | [02:17:29](https://api.datacite.org/dois/10.48550/arXiv.2310.03731)；[具名旧 README 提交](https://github.com/mathllm/MathCoder/commit/6a291cd5048d001b2c925a9afbee070cf68a63da) 03:13:06Z，链接这份 arXiv；不把 Git 时钟当公开时刻 |

另四条直接以原榜和对应 v1 身份为主证据：#17 `2310.03084`、#45 `2310.03150`、#75 `2310.03211`、#302 `2310.03734`。没有为这四条推断注册秒。MathCoder 当前 README 的 10-05 日期句只指向同一个 arXiv，不是独立早稿；最初 README 确版入口已实读。

## 同族与版本

- OpenReview 官方 API 的具名公开题录核对：[LightSeq](https://api2.openreview.net/notes?id=kC5i5X9xrn)、[FreshLLMs](https://api2.openreview.net/notes?id=q38SZkUmUh)、[DSPy](https://api2.openreview.net/notes?id=sY5N0zY5Od)、[EcoAssistant](https://api2.openreview.net/notes?id=vxZW1aROZA)、[EfficientDM](https://api2.openreview.net/notes?id=UmMa3UNDAz)、[AlignProp](https://api2.openreview.net/notes?id=Vaf4sIrRUC)。返回的 2023-10-14 可公开 ICLR 题录是窗后记录，不是当窗归属，也不否定 arXiv v1 的当期公告。DSPy 还核 [DSP 早期论文](https://arxiv.org/abs/2212.14024)关系：相似项目/组件不能直接替代本次编译、bootstrap 和评测的确版证据。
- AlignProp：[@arXiv v5](https://arxiv.org/abs/2310.03739)全页标撤回，历史 v3–v5 撤回，v1 文本可读且有较新版本撤回提示。v1 §4.2 对全链反传和随机截短的对照只作保留，不提供通用估计量正确、视觉质量或 Books 证据。恢复仅限报告 §5 明示条件。
- EfficientDM：[arXiv 版本史](https://arxiv.org/abs/2310.03270v1)仅 v2 标撤回，v3/v4 存在，v4 注 ICLR 2024 接收。2023-10-07 上传 v2 本身也在本日报来源窗外；只报告当窗首发 v1，不能称 v1 已撤回或只用 v4 回投。

## 机构与限窗证据

- [按目标日查最近回放](https://archive.org/wayback/available?timestamp=20231006120000&url=https%3A%2F%2Fopenai.com%2Fresearch%2F)是定位入口，不是日级覆盖证明。OpenAI Research 的 10-10 回放原体 Brotli 解码后读到 Research index、DALL·E 3 system card、GPT-4V system card 的邻卡；未恢复可跨本窗核对的分页历史。RSS 通过 XML 解析 UTC 时间，1,481 项中本窗无条目，前后两项为 10-03 07Z 与 10-11 07Z。
- Anthropic 10-01 实件解 gzip 后为当时研究页，包含旧 Circuits 入口，无法覆盖 10-06。FAIR 10-04 实件标题 Research - AI at Meta，内容为主题与旧选题而非跨窗全量列表。Google Pubs 10-01 实件为旧 Publications 主题页；DeepMind p9 有 10-07 两项图随机特征标题、10-05 两条、无 10-06 行。Google 10 月博客以第 1 页最后 10-09、第 2 页首 10-04 锁定日界，不混用当前站点首页。各链接见报告 §2。
- DeepSeek 11-07 实件是 Coder 项目、链接当时的 technical report，日期晚于窗；同项目官方 GitHub 元数据也晚于窗。Moonshot、Seed、ERNIE、MiniMax 的现页已取，最近历史回放指针晚至 2025/2026，不能证明 2023 所有发布。Z.ai 该路径目标日 API 无快照；ChatGLM2、Qwen、ERNIE 具名仓默认分支均用本窗 UTC 边界返回空数组（未扩成组织或其他分支结论）。MiMo 只按该正式研究源的 2025 原仓/首模型，不覆盖小米其它项目或历史。

## 当窗修订的实质差额

| 原榜 Replacement | exact 版本差 | 处置边界 |
| --- | --- | --- |
| #431 `2303.15375` | [v3](https://arxiv.org/pdf/2303.15375v3) → [v4](https://arxiv.org/pdf/2303.15375v4)；v3 无 Caption，v4 §6/Figs. 10、13 及反侧正文 | 新增异构主存配比反馈，不算首次发布，也不推 GPU/LLM |
| #433 `2304.00195` | [v2](https://arxiv.org/pdf/2304.00195v2) §4.1 Fig. 2a/脚注 → [v3](https://arxiv.org/pdf/2304.00195v3) §4.1 Fig. 4a | 显式运行非对称 CoRelNet 对照，区分架构和非对称关系；重复机制不报 |
| #438 `2304.05128` | [v1](https://arxiv.org/pdf/2304.05128v1) → [v2](https://arxiv.org/pdf/2304.05128v2) §5.2.2/Table 3 | 封闭良性任务新增禁用单测执行的反馈对照，不能作攻击或替代外验的证据 |
| #451 `2305.13673` | [v1](https://arxiv.org/pdf/2305.13673v1) → [v2](https://arxiv.org/pdf/2305.13673v2) 重点比较生成、probe、§6.2 与附录 B | 两版核心 CFG 数据与 probe 已在；扩展示意/分布诊断不改变本日的项目选型，未按新架构收录 |
| #459 `2305.17455` | [v1](https://arxiv.org/pdf/2305.17455v1) → [v2](https://arxiv.org/pdf/2305.17455v2) §4.6/Table 6/C.12 | 新 BLIP2 确版，不重复 BLIP、CLIP、NoCaps 或 VQA 等前版证据 |
| #469 `2306.07629` | [v1](https://arxiv.org/pdf/2306.07629v1) §§4–5/A → [v2](https://arxiv.org/pdf/2306.07629v2) §§4–5、Tables A.5–A.7 | 只收新增底模/有效位数对照和反例，不重收原稠密/稀疏机制 |
| #492 `2308.00436` | [v2](https://arxiv.org/pdf/2308.00436v2) → [v3](https://arxiv.org/pdf/2308.00436v3) §4/Table 1 与 §5 | 新拆 GPT-4/GPT-3.5 的生成与检查角色，原 GPT-3.5 自查机制不重收 |
| #539 `2309.17167` | [v1](https://arxiv.org/pdf/2309.17167v1) → [v2](https://arxiv.org/pdf/2309.17167v2) PDFKit 全文文本差仅元数据版本头和表内 `7v → 7b` | 未发现改变机制或结果的证据，不列；没主张逐图像素一致 |
| #547 `2310.00035` | [v1](https://arxiv.org/pdf/2310.00035v1) → [v2](https://arxiv.org/pdf/2310.00035v2) PDFKit 全文文本差仅版本头与标题 | 不重复收录；未核逐图像素 |
| #550 `2310.00704` | [v1](https://arxiv.org/pdf/2310.00704v1) → [v2](https://arxiv.org/pdf/2310.00704v2) 对照主文的多任务训练/新增任务、Fig. 2、Tables 3–4 与多尺度解码 | 两版已有 7 训练任务、4 适配任务与原架构，未发现改变报告主题的新增决策。v3 的上传时钟不是本次公告的正文确版 |
| #560 `2310.01889` | [v1](https://arxiv.org/pdf/2310.01889v1) → [v2](https://arxiv.org/pdf/2310.01889v2) §3 Table 2 | 100→12.5 GB/s 改变理想重叠门槛；首发留 [10-05](../../05/README.md)，不改旧日期 |

## 有界筛选及验收续点

- New：#17/45/57/74/75/113/118/120/125/135/156/172/271/285/293/302 对题名和可用原榜摘要补看。未纳入的具体边界：#74 的教学辅导、#285 的编辑交互是用户应用窄任务；#118/#125/#293 以固定提示与具体任务流水线为主，不从汇总增益推通用策略；#135 依赖无偏验证人口，不从命名或小范围证据推出跨域默认；#156/#172 只作中文问答评估与防御审核线索，不展开测试攻击或抽取 unsafe 样本；#271 分类未见可比系统对照。#57 只作良性程序测试目标线索，不扩大到开放执行。#113/#120 初筛分别按有限 NLI 校准、合成视觉训练样本与教师选择排除，改判见下。其余高信号项见报告正文。
- Cross：实读 #310–352 的 43 个题名/分类；领域生物/医疗、非本项目控制/抽样/统计等未当系统候选；涉及安全限制的匹配只在识别主题后停止。原榜全量供查漏，没有声称逐条深审。
- 机构外部缺口只按报告 §2 的具名同期材料或目录重开。作者未写 Books、索引或 Learning State。继续时先看报告 §6：不以形式校验或作者进度代替独立 Evidence/Books/Historical Coverage 复核；Ch37 若有实际写入，需独立核保存后的完整段及直接两侧。

### #113 与 #120 定点改判

实际再读 [Fri, 6 Oct 23 New 原榜](https://web.archive.org/web/20231007141030id_/https://arxiv.org/list/cs/new)：`item113=/abs/2310.03283`、`item120=/abs/2310.03295`。两项当前官方 arXiv 历史均只有 v1；提交分别是 10-05 `03:20:41Z` 和 `03:51:21Z`，公告以 Fri New 为准，均归北京时间 10-06；DataCite 为 `arxiv.content/findable`，登记分别为 [10-06 01:30:54Z](https://api.datacite.org/dois/10.48550/arxiv.2310.03283) 和 [10-06 01:32:32Z](https://api.datacite.org/dois/10.48550/arxiv.2310.03295)，只作一致性旁证。#120 的具名 [ICLR note `d1MbVCsPuj`](https://openreview.net/forum?id=d1MbVCsPuj)在官方标题搜索中给 `odate=1697213872796`（北京 10-14），当前是会议撤回 note；它不是本窗 arXiv v1 的撤回或早发依据，不采用会议附件或后刊来填 v1。

- **#113 `2310.03283v1`，入选 6，仅报告。** [确版](https://arxiv.org/html/2310.03283v1)完整题摘、Definitions 1–2、DwD 特征与实验设置、Tables 1–2、Fig. 2 说明。设计 2：同一门对合成可答性与固定 argmax 成败用不同真值，纠正只报普通 accuracy；范围 2：连起决策门、模型选择和拒答评估；持久 2：持出歧义种类与错答漏拦是可复用的独立检查。反例：NQ 并非“换构造也懂不确定”；Table 2 报 `P(放行｜argmax 正确)` 与 `P(拒答｜argmax 错误)`，HellaSwag 的 GPT-3.5-turbo `0.954/0.054` 不能用其高答对放行率掩盖漏拦。RRR 按原文是 `P(argmax 错误｜放行) / P(argmax 正确｜拒答)`；例如 HellaSwag 随机门也是 0.212，`RRR<1` 不是门有效性的独立证据。按表中具名单元，不采摘要汇总数字或 Fig. 2 以外的人口外推；未跑代码。实读 Ch66 约 392–397 行，已有显式效用、risk/coverage、fallback 与强答四格；该模型与合成设置不改长期规则。
- **#120 `2310.03295v1`，入选 5，仅限 CCLoM 分支。** [确版](https://arxiv.org/html/2310.03295v1)§§3.2、4、5.3–5.4，Eqs. 5–8、Tables 2–4。普通 CLoM 分类头、CNN 教师多样性与熟化比较仍不作为入选贡献；但 v1 §5.3/Table 3 已有 CLIP ResNet-50 图像塔，不是后刊 CoCa 结果。设计 2：去掉源头标签需对齐的分类头约束，目标标签继续规定正负对；范围 1：只支撑图像合成模块及小分类消费者；持久 2：区分可复用特征、目标标签与训练数据是否还必须可读。相同每类合成图片数不等于相同训练算力；在 ImageNette IPC=10 已可见 CLIP 不胜 ResNet-18，通用替换或图文蒸馏没有证据。实读 Ch27 合成数据近邻：类别与特征先验已分责，真实读出和下游回归单验；本局部实证仅报告，不提 Books 写入。未核运行或后刊。两项均待新增部分的非作者复核；不重审其余 24 项。
