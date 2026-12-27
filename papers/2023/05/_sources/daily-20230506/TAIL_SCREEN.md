# 2023-05-06：当期项目实体与重点尾批

日期仅为北京前窗 2023-05-05。用于独立复核的作者材料，不是通过回执。

## 三项项目日期补证

- **MPT-7B。** 实读 MosaicML [2023-05-05T13:16:07Z 原帖实体](https://web.archive.org/web/20230505131607id_/https://www.mosaicml.com/blog/mpt-7b)及其迁移 [Databricks 原文](https://www.databricks.com/blog/mpt-7b) `datePublished=2023-05-05T11:57:41+0000`。另实读 [Hugging Face 原模型卡 15:53:38Z 回放](https://web.archive.org/web/20230505155338id_/https://huggingface.co/mosaicml/mpt-7b-storywriter)的 `Model Date` 与 StoryWriter 说明，当时是 05-05 23:53:38 BJT、距窗止约 6 分钟。当前官方 repo API 和原 README 401，不借重上传者代原版本；当期实体已满足模型卡验证。原作者模型卡证据独立于网页迁移抓取，但它引用同源博客试验，不是另一组实测。保留约 68k prompt 续写演示、65k 微调、84k 自报最大测试的区别。
- **ChatGLM-6B #851。** 实读 [公开 PR 事件](https://github.com/zai-org/ChatGLM-6B/pull/851#event-9178053098)，内嵌 `state=MERGED` 与 `mergedTime=2023-05-05T15:23:25Z`、事件元素 `datetime` 相符，BJT 为 05-05 23:23:25；不再仅依赖 Git committer。合并 [467ce73](https://github.com/zai-org/ChatGLM-6B/commit/467ce73f4cbce8c454f9f403170346fd7ad8f37d)本日的普通 demo 历史预算修订仅证明两处消费同一个截断后的 turn 列表，不能承认最大 token、显存降幅或已部署修复。拟独立校准后仅报告，不尝试复现错误。
- **Shap-E。** [历史 CS New](https://web.archive.org/web/20230505004757id_/https://arxiv.org/list/cs/new)及[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.02463)相符：v1 提交 `2023-05-03T23:59:13Z`，公告下界 `05-05T00:00:00Z`，findable/arxiv.content 登记 `05-05T00:52:29.000Z`。实读 [05-05 04:34:41Z 官方仓回放](https://web.archive.org/web/20230505043441id_/https://github.com/openai/shap-e)，README 直接指向该论文并说明是代码/模型 release；[仓 #1](https://github.com/openai/shap-e/issues/1)的公开事件 `createdAt=2023-05-05T02:04:59Z` 是更早的当窗公开上界。Git 初始对象 [0f875ac](https://github.com/openai/shap-e/commit/0f875ac43e1d2095b7a0dd108f462cc0b40b6c2b)是 `05-04T00:20:42Z`，证明 Git 对象时间而非当时仓可见，不能把已证 v1 日期改到 05-04。以同一论文/代码来源家族检查，不拆成两项机制；更早对外单独上线时间若得到证据再局部核。只采用普通 3D 表示。原件缓存目录 `/tmp/asd-may01-10/0505`。

## 窄证据与 Books 对照，待独核

- [Ch22 的位置有效性与长段继续训练](../../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已经分开原长域适配、可表示距离、长文任务及服务成本，有分段位置方案的相对比较。MPT 的新历史实例依然只有已微调检查点的续写与最大长度展示，不足以增补规律；作者建议仅报告（不另写 ALiBi、FlashAttention 或 Chapter 22）。
- [Shap-E v1 §4–5](https://arxiv.org/pdf/2305.02463v1#page=7)先编码单个普通三维资产到隐函数参数，同一表示可解为 radiance field 或带色表面，再在编码空间训练条件扩散。作者用自己的同数据、同基础模型 Point-E 比较，评估度量方向不同，图像条件下还有共同失败；换成可渲染表示不是自动改对输入的匹配，不把编码器适配和渲染成本排除在使用预算外。拟维持 6 分与仅报告，独立核证前不写 Books。
- [BranchNorm v1 §3.2、WMT17 Table 1](https://arxiv.org/pdf/2305.02790v1#page=4)将 Post-Norm 变换支路系数从近零逐渐升到 1；这是显式随 step 调度，不是改变 Keel 的 carry 或增加 ResiDual 的累积状态。作者 Table 1 的 50L-50L 重实现 DeepNorm/BranchNorm 29.7/30.7 BLEU，适用受测翻译任务；初期链式讨论不是任意架构或深度的严格保证。与 [Ch17 的既有 carry、双路和方差正则](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)实读相比，若通过独核，拟在所有者 `MODEL-TRANSFORMER-LAYER` 的可控 Post-Norm 同节添加“固定比例可随训练时序变成显式 schedule”限定示例，不创建重复小节，不覆盖已落 05-02 ResiDual。尚未获准入/证据或写前批准，等主协调书 owner 指派；没有写 Books。

## 重点 Replace 五组

- **MiniDisc** [v1 AutoDisc](https://arxiv.org/pdf/2205.14570v1) §§2、3.3/Table 4 已有教师助理尺寸/效果 proxy、共享候选优化与候选采样成本；[v2 MiniDisc](https://arxiv.org/pdf/2205.14570v2) Tables 4–5 的新增成对因素表细分固定目标下的 λ 对照及 sandwich、重写命名和相对训练费。v2 的 `4×`/`20×` 是相对作者常规方案的 GPU 工时口径，其中部分基线估计，不是全候选重测或推理加速。当前不重复采纳已有机制；若需要用 v2 独有消融来改写预设选择超参的结论，再独核具体差。
- **DataComp** [v1](https://arxiv.org/pdf/2304.14108v1) 与[当窗 v2](https://arxiv.org/pdf/2304.14108v2)均 80 页，主文 Table 1 的 79.2% ImageNet 零样本和 Table 3 固定算力筛选比较已在 v1。v2 有采集/过滤说明和附录呈现的实际增写，不说只是排版；未见改变本项目采用命题的新的固定预算对照，不重收。
- **SeqDiffuSeq** [v2](https://arxiv.org/pdf/2212.10325v2)→[v3](https://arxiv.org/pdf/2212.10325v3)的 19 页可抽取文本差为版本戳；原序列扩散训练、指标和失败域未新增，无重要修订。
- **DiffFit** [v4](https://arxiv.org/pdf/2304.06648v4)→[v5](https://arxiv.org/pdf/2304.06648v5)各 30 页，可抽取正文差为版本戳。v4 的 DreamBooth/Alpaca 示例已经出现，本窗 v5 不重复采用。
- **KB-BINDER** [v1](https://arxiv.org/pdf/2305.01750v1)→[v2](https://arxiv.org/pdf/2305.01750v2)各 12 页，主要变化在承诺公开变成附作者仓、邮箱、版本戳，逻辑生成与词项绑定实验不变。没有新的接口语义或对照证据；只保留前窗首发受核，今窗不重复收录。

## 05-05 公告尾批：两拟入选、三拟排除

以下五篇均读取 [当日 00:47:57Z CS New](https://web.archive.org/web/20230505004757id_/https://arxiv.org/list/cs/new) 的完整题名和摘要，再定点看 exact v1。建议如下，不是独立准入或证据回执。

| 版本 | 作者建议 | 决定准入的实际对照 |
| --- | --- | --- |
| [Using Language Models on Low-end Hardware v1](https://arxiv.org/pdf/2305.02350v1#page=3) | 拟纳入；6 分，暂仅报告 | 文本分类中是否冻结编码器不能只看显存能否容纳。§3、Tables 1–2 对同一编码器的固定特征与全量微调逐任务比较，同时实测桌面 GPU 显存：例如 RoBERTa 的 20NEWS 对照近似（85.81 对 85.59），在 TREC-6 下降明显（78.53 对 96.67）。显存节省不是通用常数；非生成模型，并非 LoRA/QLoRA，也没有终端部署实证。 |
| [Controllable Visual-Tactile Synthesis v1](https://arxiv.org/pdf/2305.03051v1#page=6) | 拟纳入；6 分，暂仅报告 | 原先一张草图只出视觉图；§4.3 共享全局 U-Net 编码、分支各自保留视觉或触觉细部；§5/Table 2 分开两种损失，去重建项时触觉 LPIPS 0.676→1.035，视觉 0.070→0.084，代价不呈模态对称。Table 1 的跨方法比较另列，不能将其归因于共享架构单因子；§6 记录复杂图样与平面设备限制，不等价于通用触觉或 3D 生成。 |
| [AutoML-GPT v1](https://arxiv.org/pdf/2305.02499v1#page=8) | 排除 | Figs. 4–7 区分模型预测的训练轨迹与按建议超参实际训练；Fig. 7 有单个实际终点，本项并非完全没有实跑。没有足够匹配的相同数据、模型、搜索预算或普通调参基线使人能把预估日志用作可靠的实验替代或选择新流水线。 |
| [Explainable Reinforcement Learning via a Causal World Model v1](https://arxiv.org/pdf/2305.02749v1#page=7) | 排除 | 只核普通控制模拟的作者学习曲线：稀疏世界模型与稠密模型在受控玩具任务收益接近，但没有能校准本项目因果解释的外部干预证据；不把结构假设和回报相近当作部署解释或通用因果识别。 |
| [Panda LLM v1](https://arxiv.org/pdf/2305.03025v1#page=5) | 排除 | Table 4 同一 Panda 的基础、3k/6k/9k checkpoint 有有用的三套中文选择题结果（如 C3-d 43.02、39.05、47.14、47.30），但训练步数变化不单独识别中文比例、数据质量或单项配方贡献；当前不把普通模型发布和受限题分再收为数据选型规律。 |

## Google Publications 定点恢复

- [当期 Publications 控制页实体](https://web.archive.org/web/20230504213235id_/https://research.google/pubs/)在 05-05 05:32:35 BJT，内附 `publicationsJsonPath` 指向版本化 JSON。[载荷当窗精确 CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fresearch.google%2Fstatic%2Fdata%2Fpublications-6b671891ce3aae542da0d6bc830ef30afd77fc7b79637d1e7c01a73e6bacfbf3.json&from=20230504160000&to=20230505155959&matchType=exact&output=json)为空；同 URL [实际回放](https://web.archive.org/web/20230508151503id_/https://research.google/static/data/publications-6b671891ce3aae542da0d6bc830ef30afd77fc7b79637d1e7c01a73e6bacfbf3.json)是 05-08T15:15:03Z。解压后 SHA-256 和控制页所指文件名相同，只有年份筛选：15,081 条中 178 条 2023，其中 176 标 `is_google`；无日字段且 BibTeX 无 month。与[上一文件实体](https://web.archive.org/web/20230503190645id_/https://research.google/static/data/publications-f5a16c70a12efcb4fe21934d9791631f58d6603a2f6e8441a06861fddf3cf601.json)比对仅用于日期差分：论文 `pk` 集合不变，2023 记录一项变动限标签，不能断言今天没有新增可公开正文。解析止于身份和日期字段，不扩成跨年题摘工作。原件缓存 `/tmp/asd-may01-10/0505/google-publications-replay.json.gz`；仍仅接受新日级记录或具名官方原文来重开。

## Meta Research 前台切片

- 同一机构替代入口 `research.facebook.com` 精确 CDX 窗为 `20230504160000` 至 `20230505155959` UTC。实读 05-05 [03:21:28Z 首页](https://web.archive.org/web/20230505032128id_/https://research.facebook.com/)、[07:16:05Z Publications](https://web.archive.org/web/20230505071605id_/https://research.facebook.com/publications/)、[07:18:04Z Blog](https://web.archive.org/web/20230505071804id_/https://research.facebook.com/blog/)；三条实际 Memento 日期分别匹配。首页 6 个论文入口、3 则消息（可见日期 04-13 至 04-17）；Blog实得编辑推荐与专题组件而非按日全量。论文 `All Publications` 首屏 10 条，显示标签为 06-18 至 08-06，已晚于截图日，不能用作当时首公开时间。
- 首屏真实 `Load More` 的 [导航目标](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fresearch.facebook.com%2Fpublications%2Fpage%2F1%2F%3Fs&from=20230504160000&to=20230505155959&matchType=exact&output=json)及客户端公开分页地址 `/mcresearch/async/publicationsloadmore/` 在本窗精确 CDX 均为空。只查模型／训练、视觉生成、语言、系统的实际主题入口 `facebook-ai-research`、`machine-learning`、`natural-language-processing-and-speech`、`systems-infrastructure`、`computer-vision`，当窗精确 CDX 均为空。无可靠日归属，不扩扫相关领域或读范围外实体；若得该窗口精确后续页、一次定日索引或具名原件，只重开 SRC-META-AI。原件三份在 `/tmp/asd-may01-10/0505/meta-*.raw`。
