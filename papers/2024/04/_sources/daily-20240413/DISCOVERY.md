# 2024-04-13 Daily：原始发现与筛选

目标窗：北京时间 2024-04-12 自然日。检查于 2026-12-03 +08:00；从本日官方公告及发布入口独立重建。相邻日报仅定点核对 RecurrentGemma 已有归属；不移动旧候选。未运行 Weekly、当日报或 Catchup；未恢复暂停来源或替代入口。

## arXiv 公告边界

[官方 CS 新公布列表历史回放](https://web.archive.org/web/20240412193638id_/https://arxiv.org/list/cs/new)，三个标题均写 `Fri, 12 Apr 24`；New / Cross-lists / Replacements 原始行数 334 / 54 / 233，到 Replacements 末行；HTML SHA-256 `e8b9c7223a13d406ae7d752dcf543d93143a0a08de572e71d043c8921cbd1fc1`。日期依据为公告批次，且与[日程](https://info.arxiv.org/help/availability.html)及[历史规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)相容：周四 20:00 EDT 对应北京时间周五，周五捕获不等公开时刻；个别提交早于常规待发批次（如 ExeGPT）也不按提交字段提前归档。

以 New/Cross-list 中 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 为入口，检索 language model/foundation/Transformer/LLM、attention/cache/quantization/parallel/kernel/latency、training/continual/optimization、prompt/Agent/retrieval/verification、diffusion/vision-language/world model/robotics 等主题及变体；额外浏览本窗公告内与 checkpoint、软硬件资源、视觉/时间对齐、执行结果及归纳泛化有关、未命中常用词的题名，补到 LLoCO、PEAVS、Post-Hoc Reversal 等。先按 arXiv ID 合并身份；对相关或含糊项取完整公告题摘和必要方法/比较。Replacement 同主题浏览；对确有证据增删、纠错或机制变化信号的条目核公告对应精确版本，只有澄清差异时比较前版。宽榜行数不等项目命中或已审全文数。另从参与论文首页、作者站及出版页定点核更早正文或合并同家族；不扩大到会议全量。

## 每日机构原始入口及止点

共享的是机构原始页面，不是相邻报告结论。按 `April 12, 2024`、`2024-04-12` 与中文同日表述，结合模型、训练、推理、多模态、Agent 主题对官方域定点补检。新闻/论坛发言/目录收录不替代正文或发布日期。

| 来源 ID | 本窗原件与停止位置 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml)，检查 `item/pubDate` 转 +08:00 后 04-01～04-21，04-05 Klarna 与 04-14 OpenAI Japan 相邻。当日社区的 mid-training 讨论回指 [04-04 原文](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program/)，不是同日新证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment 档](https://www.anthropic.com/news?subjects=alignment) 4 月附近及目标日官方域定点；未发现具名本窗模型、Agent 或系统正文。 |
| SRC-GOOGLE-AI | [Google Research 2024 四月档](https://research.google/blog/2024/04/) 到 04-30，[DeepMind p8](https://deepmind.google/blog/page/8/) / [p9](https://deepmind.google/blog/page/9/) 页内四月旧段；[04-12 双麦音频分离](https://research.google/blog/contrastive-neural-audio-separation/) 明确连接 BASNet/GSENet 论文，讨论已知几何和局部声源抑制，无音频 foundation representation、生成、LM 或通用资源边界证据，不入候选；RecurrentGemma 见下。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [Blog p8](https://ai.meta.com/blog/?page=8) 历史段，目标日位于 04-11 OpenEQA 和 04-15 周边条目之间，定点补检未恢复合窗技术正文。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 历史段核 [04-02 Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/) 至 04-16 后续批次，官方日期定点无新增原件。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新说明](https://api-docs.deepseek.com/updates/)旧端及 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL) / [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)锚点；目标日无具名原件，未恢复日级档。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见旧端、[官方仓库组织](https://github.com/MoonshotAI)及日期定点未恢复日级技术档。 |
| SRC-TENCENT-HUNYUAN | 本批暂停；未查询或从其他入口替代。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4)／[CogView3](https://arxiv.org/abs/2403.05121)锚点；目标日定点未恢复日级档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及 2024 官方 [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) / [博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)；论文 token 0/20/40 实返 19/18/10（`total=52`），博客 token 0/20 实返 2/0（`total=31`）。末页 `has_more=false`、next token 空。49 条实返按 `ArticleMeta.PublishDate` 毫秒转 +08:00，无 04-12；计数不一致限制完备性。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE) 可见旧端、[季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)及目标日补检，未恢复日级档；不以季度口径填空。 |
| SRC-XIAOMI-MIMO | [官方仓](https://github.com/XiaomiMiMo/MiMo)及[首报告](https://arxiv.org/abs/2505.07608)界定系列晚于窗口；不适用，到首始年份即停。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)和 [04-17 abab6.5](https://www.minimax.io/news/abab65-series)原帖作日期锚点，目标日未恢复日级技术档。 |
| 表外：Lil'Log | [04-12 视频扩散综述](https://lilianweng.github.io/posts/2024-04-12-diffusion-video/)的 parameterization、3D U-Net/DiT 和适配脉络主要解释已发表实验；无独立新机制或对照，停止于文章引用链身份核对。 |

## 具名去重及实质版本核对

- **RecurrentGemma**：[04-09 Google 发布](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/)已有单 TPUv5e 和固定 2k prompt 吞吐图；[4 月 9 日作者 PDF](https://storage.googleapis.com/deepmind-media/gemma/recurrentgemma-report.pdf)正文及 [04-10 日报](../../10/README.md)已有作者报告证据。对照本榜 [v1](https://arxiv.org/pdf/2404.07839v1) §2–4.3，两稿均有模型结构、2T 对 3T 训练、固定状态/局部窗口和相同吞吐评测解释；Table 2 的作者平均 44.9→45.0 未改变质量或设计判断，本日不重计开源、架构或同一实验。
- **ExeGPT**：即使 [v1 事件页](https://arxiv.org/abs/2404.07947v1)记录 03-15 提交，官方公告是本窗，未发现更早公开技术全文；[ASPLOS 正式版](https://doi.org/10.1145/3620665.3640383)不另计。
- **Grokking**：[2310.06110v3](https://arxiv.org/abs/2310.06110v3) 版本说明明确新增高阶 Hermite、多 index 实验并删除该版 DMFT 分析，是真实的证据边界变化，深入审阅；不重给家族得分，不把新版删除的论证当本日证据。
- **StateFlow** [v3](https://arxiv.org/html/2403.11322v3) 对 [v2](https://arxiv.org/html/2403.11322v2)定点复核核心状态流、SQL 与 ALFWorld 方法/表图未显示新的调度判断。**Source-Aware Training** [v2](https://arxiv.org/html/2404.01019v2) 对 [v1](https://arxiv.org/html/2404.01019v1)定点检查合成 BioCite 与 OOD/doc-ID 对照，不把不变的归因证据重记。**Set-Encoder** [v2](https://arxiv.org/html/2404.06912v2) 与 [v1](https://arxiv.org/html/2404.06912v1)的方法与 listwise 排列评价仍是同一设计，未识别改变核心结论的改动。
- **Sheared LLaMA** [v2](https://arxiv.org/abs/2310.06694v2) 评论提示代码/模型；[作者仓](https://github.com/princeton-nlp/LLM-Shearing)保存更早资产，不把同一剪枝和动态数据 loading 重计。Depth [2310.19956v2](https://arxiv.org/abs/2310.19956v2)、Distilled Self-Critique [2312.01957v3](https://arxiv.org/abs/2312.01957v3)、Supervised ICL [2312.15918v2](https://arxiv.org/abs/2312.15918v2) 具名版本说明属接收信息，无明确新的反证或机制披露；其余主题相关 Replacement 筛至日期/范围/重要变化信号，不逐个追历史版本。

## 代表性排除

| 身份 | 完整题摘、核心说明或标题止点；排除理由 |
| --- | --- |
| [2404.07214](https://arxiv.org/abs/2404.07214v1)、[2404.07503](https://arxiv.org/abs/2404.07503v1)、[2404.07771](https://arxiv.org/abs/2404.07771v1) | 综述对已有 VLM、合成数据、扩散结果分类或回顾；未新增控制变量、失效证据或系统机制。 |
| [2404.07220](https://arxiv.org/html/2404.07220v1)、[2404.07221](https://arxiv.org/abs/2404.07221v1)、[2404.07610](https://arxiv.org/html/2404.07610v1) | 既有 sparse/dense 查询混配、金融 QA 文档域内试验、视频 caption 记忆检索应用；前两项未隔离足以修正检索机制的差额，后项和真值 caption 的理想上界不能证明检索产物是原视频证据，主要是既有检索路线在 caption 协议上的任务增益。 |
| [2404.07439](https://arxiv.org/html/2404.07439v1)、[2404.07584](https://arxiv.org/abs/2404.07584v1)、[2404.07498](https://arxiv.org/html/2404.07498v1) | Dendron 复用传统行为树的成功／失败／运行接口，个案没有隔离相对既有显式状态机或 guard 的新增可靠性；UltraEval 组合模型、数据、指标与 HTTP；Sequence Salience 提供聚合/交互工具案例但未验证热度为因果或改变归因设计。 |
| [2404.07353](https://arxiv.org/html/2404.07353v1)、[2404.07824](https://arxiv.org/html/2404.07824v1)、[2404.07917](https://arxiv.org/html/2404.07917v1)、[2404.07940](https://arxiv.org/html/2404.07940v1) | ARC 的 400 项训练题按人工恢复规则生成样本，没由此验证未见规则泛化；后三项提供日语图文、工程文档和代码解释的有用任务切片，但现有对比不独立识别训练、格式或 judge 相同条件下的机制。它们不是通用系统的新结果，也不按榜单模型数自动准入。 |
| [2404.07518](https://arxiv.org/html/2404.07518v1)、[2404.07448](https://arxiv.org/html/2404.07448v1)、[2404.07471](https://arxiv.org/html/2404.07471v1) | 视觉分类 replay/adapter 路由的优势主要依 CIFAR 拆分；open-vocabulary segmentation 的小骨干与微调组合只验证分割路径；结构感知 AST 辅助损失在局部代码任务提升，证据未显示独立于 AST/corpus 的基础训练选择。 |
| [2404.07377](https://arxiv.org/html/2404.07377v1)、[2404.07735](https://arxiv.org/html/2404.07735v1)、[2404.07950](https://arxiv.org/html/2404.07950v1) | 双散度空间生成的实验问题是少样本多变量科学时序；机器人换视角生成和 3D Gaussian 控制表示有局部数据/仿真结果，但前者离线换视角/关节误差并非闭环模仿泛化，后者未拆出通用状态接口或真实执行代价的边界。 |
| 2404.07234、2404.07242、2404.07878、2404.07921；2404.07376、2404.07613、2404.07738、2404.07943 | 攻击/越界方向只保公告身份，未开原始方法、未记录操作性内容；后四项为临床、科学发现流程或科学计算领域应用，不用主线可复用一词绕过范围。 |
| Google 双麦分离、Lil’Log 视频扩散综述 | 分别为专门 DSP/语音输入任务的旧论文解读、已发表方法的综述，不误归为新基础模型或扩散机制。 |

筛选结论仅及本次有界主题和已核对的发布入口。候选精确版本、证据位置及 Books 决定见[本日报](../../13/README.md)；必要外部历史归档缺口只在日报 §5 列恢复合同。
