# Daily Research — 2023-11-23

**规范：** V3
**窗口：** 2023-11-22 ～ 2023-11-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T13:31:54+08:00

## 1. 结论

本窗证据区分三件事：共享参数不等于等执行深度，等样本数不等于等训练 token，缓存能连续服务不等于能读回被淘汰历史。表内二十一个新稿或首次技术公开（含新增的两项论文证据）、七项重要修订及一项实现正确性修复。Task Arithmetic 的双口径验收已整合 Ch30 并获独立写后复核；其余外部保留和独立核验位置见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 前／内／后三个 HTML 回放解压同 SHA-256；[窗内客户端载荷](https://web.archive.org/web/20231121210119id_/https://openai.com/research/_payload.js)与前后三份解压相同，独立核到 20 个 `publicationDate`，2023-10-03 至 2022-05-28、无本窗。[发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 11-21 是已有语音开放给免费用户 | 已检查 | 已闭恢复的 Research 索引和数据切片，不证明其他分页或目录外独立原帖无发布；产品日期的时区不影响技术贡献排除。 |
| SRC-ANTHROPIC | [近窗后 Research 原件](https://web.archive.org/web/20231123032642id_/https://www.anthropic.com/research) 顶部可见 10-24 至更早；[Claude 2.1](https://www.anthropic.com/news/claude-2-1) 原页日期和 UTC 元字段均属 11-21 | 受阻 | 原始 Research 查询 11-19～23 只恢复上述窗后快照；缺本窗快照、相邻成对索引或可核技术首发。 |
| SRC-GOOGLE-AI | [11 月 Google 博客](https://research.google/blog/2023/11/) 的 11-22 云/气候稿按阶段排除；[近窗 Google 论文实际载荷](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json) 中 2023 年 522 条、标题主题试筛 68 条；[当窗 DeepMind 博客](https://web.archive.org/web/20231122132331id_/https://deepmind.google/discover/blog/) 首屏到 Lyria 等相邻发布 | 受阻 | 论文目录结构只给年份，DeepMind 博客不是研究出版全集；恢复需要可按日检索官方元数据或具体论文首发原件。 |
| SRC-META-AI | [当窗研究首页](https://web.archive.org/web/20231122005240id_/https://ai.meta.com/research/) 为精选导航；[近窗博客](https://web.archive.org/web/20231126113541id_/https://ai.meta.com/blog/) 有分页，Emu Video/Edit 为 11-16；[旧域 FAIR 当窗首页](https://web.archive.org/web/20231122103724id_/https://research.facebook.com/) 独立回放仅有六张旧精选卡 | 受阻 | 两主机各闭已读切片；旧域 `/publications/`、`/blog/` 精确 CDX 无项，现域目录/第 2 页未恢复。需同期可枚举列表、分页或有日期的具名原件，不把空索引等同无发布。 |
| SRC-QWEN | [Qwen 系列](https://github.com/QwenLM/Qwen#news-and-updates) 和 [Qwen-Audio](https://github.com/QwenLM/Qwen-Audio#news-and-updates) 公告切片；Qwen、Qwen-VL、Qwen-Audio 三仓主支在 UTC 11-21T16:00:00～11-22T15:59:59 的 API 均返回可解析的空数组 | 受阻 | 可结束三仓主支切片；公告/Research 日级全集没有，只有带本窗日期的技术原件或同期完整栏目可重开。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 主支当窗](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-21T16:00:00Z&until=2023-11-22T15:59:59Z&per_page=100) 只有 `3f8ce219`；差分仅 README 新加 citation 段 | 受阻 | 仓库切片可关闭、不计候选；机构历史研究入口仍缺同期档案或具名技术原件。 |
| SRC-MOONSHOT | [Kimi 平台更新](https://platform.kimi.com/blog/posts/changelog) 的可读年段晚于本窗；[机构站](https://www.moonshot.cn/about) 及平台博客定点历史 CDX 无本窗原件 | 受阻 | 需要 2023-11-22 长上下文、模型或 Agent 日级技术原件／历史发布列表；当前更新页不证明当年无发布。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持此前暂停 | 受阻 | 不是取证失败，不恢复。 |
| SRC-ZAI | [ChatGLM3 主支当窗](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-11-21T16:00:00Z&until=2023-11-22T15:59:59Z&per_page=100) 四条、两次合并；#411 固定长度修复纳入，#407 按示例边界排除 | 受阻 | 主支切片完成；[研究目录](https://www.zhipuai.cn/zh/research) 历史精确索引无本窗档案，有日级学术正文或同期目录再重开。 |
| SRC-BYTEDANCE-SEED | [实际 JSON](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加 `x-tt-locale: US` 得 11 条；按 `ArticleMeta.PublishDate` 筛北京时间 11-22 无匹配 | 受阻 | 总数 12、明细 11、无下一页；只有可核差额或同期发布原件才重开，不以飞书发布证明 Seed 研究。 |
| SRC-BAIDU-ERNIE | [千帆 11 月原表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 11-24 两组后直接为 11-21；[PaddlePaddle/ERNIE 主支当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-11-21T16:00:00Z&until=2023-11-22T15:59:59Z&per_page=100) 是实际空数组 | 受阻 | 平台表和主支非文心研究全集，技术博客 CDX 无原档；带日级出版史的官方技术原件或同期目录才重开。 |
| SRC-XIAOMI-MIMO | [小米官方发布历程](https://www.mi.com/global/about/) 和 [MiMo 原项目](https://github.com/XiaomiMiMo/MiMo) | 不适用 | 指定研究线始于 2025；不由此判断 2023 年小米其他研究。 |
| SRC-MINIMAX | [中文技术博客](https://www.minimaxi.com/blog) 可见页止于明显晚于本窗的条目，精确历史 CDX 无原档；[Speech-01 回顾](https://www.minimax.io/news/served-over-2000-enterprise) 只给 2023 年 11 月的服务时间范围 | 受阻 | 需要具名同期语音、语言或 Agent 技术原件的日级发布时间及正文；不把 2024 年产品说明当 2023-11-22 首发。 |
| SRC-ARXIV | [早窗 CS 原榜](https://web.archive.org/web/20231122053812id_/https://arxiv.org/list/cs/new)与[近右界原榜](https://web.archive.org/web/20231122152401id_/https://arxiv.org/list/cs/new)独立复算同 593 位和 ID 序，三段为 #1–320/#321–364/#365–593；十二类主题双轮筛选，按需补 cs.SD 的 #181 | 已检查 | 593 不是题摘或候选数；[发现](../_sources/daily-20231123/DISCOVERY.md#二轮原榜主题停止点)、[独立抽核](../_sources/daily-20231123/CALIBRATION.md#当窗来源与主题抽样)与[相邻版复核](../_sources/daily-20231123/REVISIONS.md#独立复核其余相邻版与高信号排除)分别标明实核范围。 |
| 表外：[Stability AI](https://stability.ai/research/stable-video-diffusion-scaling-latent-video-diffusion-models-to-large-datasets) | 技术报告页两处日期元数据 `2023-11-21T18:00:00+0000` 为 BJT 11-22 02:00；与首批权重归同一 SVD 家族，核官方 PDF | 已检查 | 前一北京时间日是产品公告，后来的 arXiv 记录也是同家族。不能把三种记录当三篇候选。 |
| 表外：[飞书](https://www.feishu.cn/content/wechat_post_6515) | 原演讲明确记 2023-11-22 发布智能伙伴，披露底层模型选择、敏感信息防护和员工权限边界 | 已检查 | 只支持发布与产品契约，不保证防越权、发布首日已普遍可用或任何模型供应商当日开放新基座。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MagicDance v1：当窗论文证据](https://arxiv.org/html/2311.12052v1) | 2023-11-22 | 正式跨数据集对照显示目标域适配均值与个体可反向，不重计先前项目展示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限离线评价，不采身份模仿流程、部署建议或授权结论。 |
| [FlashOcc](https://arxiv.org/html/2311.12058v1) | 2023-11-22 | 将三维占用的高度维后移到输出重排，具体测证中间张量成本和精度取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一设备与占用子路基准，不推出全链性能或安全。 |
| [Concept Sliders](https://arxiv.org/html/2311.12092v1) | 2023-11-22 | 从静态适配权重到可调权重方向，区分目标强度与非目标编辑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限属性与编辑强度，对任意组合不能保证独立改变。 |
| [On-Device LLM Personalization](https://arxiv.org/pdf/2311.12275v1) | 2023-11-22 | 用户标注稀疏与有限保留空间下，在线采样决策改变适配输入的生命周期；2 + 2 + 2 = 6 | 标准完成 | 仅报告：A10 上模拟的输入与样本缓冲，不是手机实测或隐私性质。 |
| [ViLaM](https://arxiv.org/pdf/2311.12327v1) | 2023-11-22 | 图像指称的双向一致性改变区域定位的训练闭环；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采一般视觉指称的局部拆分，不外推其它领域。 |
| [Contextualised QA: Memorisation or Generalisation](https://arxiv.org/html/2311.12337) | 2023-11-22 | 将答案–输入重合切片与训练数据干预比较相连；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同预训练语料不可见，不能推广为通用污染检测器。 |
| [Low-precision Minifloats and Integers on FPGAs](https://arxiv.org/html/2311.12359v1) | 2023-11-22 | 在真实算子实现成本约束下检查同位宽质量的相反排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：FPGA/Vision 局部证据，非 GPU LLM 平台规则。 |
| [The Obscure Limitation of Modular Multilingual Language Models](https://arxiv.org/abs/2311.12375) | 2023-11-22 | 将路由错误加入 oracle 语言 ID 的模块评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：24 语种同模型系统评估，不扩为全语言失效。 |
| [Looped Transformers](https://arxiv.org/html/2311.12424v1) | 2023-11-22 | 共享权重迭代替代单向异参堆层，参数与有效计算预算不再绑定；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#fixed-point-refinement-是-recurrence-的条件分支) 已覆盖逐轮成本、训练圈数外推风险及回退。 |
| [HierSpeech++](https://arxiv.org/html/2311.12454v1) | 2023-11-22 | 语音内容、声学韵律及合成/上采样分工形成不同推理分解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采良性分工与重建指标边界，未确认端到端推理对照。 |
| [Oasis](https://arxiv.org/pdf/2311.12537v1) | 2023-11-22 | 对照负样本导向的过滤与偏置明显的正例过滤，分开可用语料规模和代理质量；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 已分保留分布、质量代理与最终训练消费者。 |
| [ShareGPT4V](https://arxiv.org/html/2311.12793v1) | 2023-11-22 | 以同图、同样本量替换监督文本并分阶段消融，说明瓶颈不仅是图片数；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 已用同素材换描述的对照区分监督、数量与实际训练收益。 |
| [Stable Video Diffusion](https://stability.ai/s/stable_video_diffusion.pdf) | 2023-11-22 | 分拆静态图像先验、大规模视频预训练与高质量视频微调；在给定样本规模时对比筛选，并观察增量微调后是否保留。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 已要求以消费者试训和目标模型验收核对筛选收益；同条件续训个案仅留日报。 |
| [SemPrompt](https://arxiv.org/pdf/2311.12048v1) | 2023-11-22 | 允许共享 prompt 与任务特定 prompt 随语义漂移共存，回归分数与遗忘可能反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结视觉骨干的连续分类实验，不外推服务路由或语言指令。 |
| [ReVisE](https://arxiv.org/pdf/2311.12391v1) | 2023-11-22 | 用上轮解释刷新视觉读取，分别测第一次答错的样本和利用解释再训练的路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理/人工参照的解释质量边界，未验内部忠实。 |
| [SelfOcc](https://arxiv.org/pdf/2311.12754v1) | 2023-11-22 | 将时序视图训练信号与三维占用监督分开，并验证深度、占用目标有冲突；2 + 1 + 2 = 5 | 标准完成 | 仅报告：公开数据的视觉几何代理，不用于运动/物理安全。 |
| [Audio-visual KDA](https://arxiv.org/pdf/2311.12268v1) | 2023-11-22 | 固定任务类别集合时，比较同一底座的类别名换多描述与另加分布损失，分别验已见与未见类；2 + 1 + 2 = 5 | 标准完成 | 仅报告：零样本分类的受限对照，未证通用音视频表征。 |
| [FreeKD](https://arxiv.org/html/2311.12079v1) | 2023-11-22 | 空间蒸馏之外，用教师侧频带选择约束学生模仿，并区分教师一致率与外部标注；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照限视觉密集预测和教师掩码一致率。 |
| [Pyramid Discrete Diffusion](https://arxiv.org/pdf/2311.12085v1) | 2023-11-22 | 粗全局状态配细尺度子体积 diffusion，资源与不同保真代理须分别计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成占用场景，未验证原始物理过程或服务资源。 |
| [NeuroPrompts](https://arxiv.org/html/2311.12229v1) | 2023-11-22 | 将生成前的模型代理优化与明确的文字约束分开，并做逐项去除对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同图像消费者和两个代理，不证明对应真实用户意图。 |
| [In-Context Learning Functions with Varying Number of Minima](https://arxiv.org/pdf/2311.12538v1) | 2023-11-22 | 在构造函数分布内分别改变示例数和目标极小点数，暴露局部泛化与收敛声明的边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控合成函数任务，不是通用 ICL 难度定律。 |
| [ChatGLM3 #411：P-tuning 恢复长度](https://github.com/zai-org/ChatGLM3/pull/411) | 2023-11-22 | 实现纠错：可按训练实际 prefix 长度实例化加载器，而非写死默认值；3 + 1 + 1 = 5 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 已把训练产物和实际恢复成功分开；仅为例证。 |
| [Task Arithmetic in the Tangent Space v3](https://arxiv.org/pdf/2305.12827v3) | 2023-11-22 | 重要修订：新增 ConvNeXt 与闭词表 ViT 对照，单任务归一分与绝对分可反向；不重复评分 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 共同读出](../../../../books/part-04-training-system/30-lora.md#组合需要共同读出与完整增量坐标) 落双口径验收及绝对分不过线时回退，已独立写后复核。 |
| [BM-DETR v2](https://arxiv.org/pdf/2306.02728v2) | 2023-11-22 | 重要修订：新增细粒度对齐及组件消融，另有负查询的联合帧分数诊断与跨数据集反侧；不重复评分 | 深入完成 | 仅报告：分开模块消融、分数诊断和榜单反侧，不认证校准或普适涨分。 |
| [Efficient Streaming Language Models with Attention Sinks v2](https://arxiv.org/pdf/2309.17453v2) | 2023-11-22 | 重要修订：新增相同窗口内外的距离对照与等容量提示保留反例；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题) 已分连续计算和精确读回，本版保留为实证。 |
| [Unveiling the Pitfalls of Knowledge Editing v2](https://arxiv.org/pdf/2310.02129v2) | 2023-11-22 | 重要修订：真实新增显式冲突分数，与旧隐式评估并列出现明显背离；不重复评分 | 深入完成 | 仅报告：提示级概率比较，不认证所有事实依赖或防御安全。 |
| [Approximating Two-Layer Feedforward Networks v3](https://arxiv.org/pdf/2310.10837v3) | 2023-11-22 | 重要修订：新增混精 Triton 实现和新配置的前反向测量；不重复评分 | 深入完成 | 仅报告：路径/配置同时变化的单层实测，不推模型/服务净收益。 |
| [Personas as a Way to Model Truthfulness v3](https://arxiv.org/pdf/2310.18168v3) | 2023-11-22 | 重要修订：同一 20 次随机重复新增 accuracy 口径及答后探针；不重复评分 | 深入完成 | 仅报告：辨析探针口径；不用于操控输出或判定事实。 |
| [Optical Comb-Based Monolithic Photonic-Electronic Linear-Algebra Accelerators v2](https://arxiv.org/pdf/2311.11224v2) | 2023-11-22 | 重要修订：给引述倍率明确新增未来 256 通道光梳假设；不重复评分 | 深入完成 | 仅报告：算子模型、跨精度和估算对照，不是新硅片、同精度基准或 LLM 测量。 |

## 4. 证据与知识整合

### [MagicDance v1：当窗论文证据](https://arxiv.org/html/2311.12052v1)

原榜 New #9。早期项目页已展示同家族机制，本窗只计当时可定位的正式论文评价，不取旧演示或复述身份模仿流程。v1 Table 2 在 Everybody Dance Now 的五个受测对象上，对比直接迁移与目标域再微调：平均 FID 28.64→26.24、PSNR 29.63→30.61，但第二个受测对象 FID 22.21→22.61 与 PSNR 30.13→28.40 同时反退。增加目标域训练本就不是原预算；这些图像指标、有限对象和 Table 3 的同研究消融不认证任意对象、授权或真实部署。同版正式评价若出现可证明的更早公开原件，只重开本家族的日期与去重。

### [FlashOcc](https://arxiv.org/html/2311.12058v1)

原榜 New #11。v1 §§3–4 在 2D 鸟瞰特征上做中间计算，最后把通道重排为高度维，而非始终维护 3D 体素特征。表 6 单 RTX 3090/TensorRT FP16，不带时序的 BEVDetOcc→M1 中，BEV encoder+occupancy 子路 7.5→3.1 ms、398→124 MiB；图像编码与视图变换在 `Others`，不从子路直接推整链。表 5 的带时序精度是另一口径：BEVDetOcc→M2 为 36.1→37.8 mIoU，UniOcc→M5 为 39.2→39.0。不能把 M1 子路开销与 M2 精度写成同配置测量，也不认证道路、真机或闭环安全。

### [Concept Sliders](https://arxiv.org/html/2311.12092v1)

v1 §4–5 把方向强度留给推理调用，而非每档重训。表 1 只有一档正向强度，年龄编辑的 CLIP Δ/LPIPS 分别为 3.93/0.06，对 Prompt2Prompt 的 1.10/0.15；但组合时 LPIPS 为 0.13，且 rusty 概念的 Δ 并不略胜基线。指标不是人工对属性完全独立的认证；强度范围、非目标保持与多方向的干扰需分别验收。作者仓 10 月已有同机制的文件历史，当时仓是否向公众可见未证；本窗可核原榜 v1 及当窗公开 issue，不把论文当作代码初发。

### [On-Device LLM Personalization](https://arxiv.org/pdf/2311.12275v1)

v1 §4 比较 Random/FIFO/K-Center，报告同样使用合成数据过程，让选择策略较易归因。以正文所报 Llama-3B、单张 150 W A10、90% 留出、10% 随机拆分模拟输入流和 LoRA 为限。表 2 的 2816 KB 是 128 bins 的样本缓冲，不是训练峰值显存；Alpaca 的 ROUGE-1 为 0.3736 对随机的 0.2457，并非真实用户偏好。表 3 的 MedDialog 同名缓冲档数值与表 2 不同，调缓冲又连动学习率；图 3 每条扩写超过六条后所测收益不增而每轮训练时间仍涨。只报告模拟取样与合成预算，不当成端侧长时间运行或无外部数据通信的保证。

### [ViLaM](https://arxiv.org/pdf/2311.12327v1)

v1 §4.5 Table 3 的通用 RefCOCO 合并消融：从只开启位置表示，到再加入循环训练，val/testA/testB 79.95/79.24/80.99→85.59/87.54/82.60；91 以上的部分结果出现在还加入数据增强的行，不能把全部增量归循环，也不能将训练的指称闭合当作独立环境真值。只采用一般视觉定位的增量，所涉临床验证不属于本阶段。

### [Contextualised QA: Memorisation or Generalisation](https://arxiv.org/html/2311.12337)

v1 §2.3/Table 2 以输入（含上下文）与答案嵌入相似度、最近训练样本及词重合作筛选；例如 DROP 可比切片是 652/3277，ROPES 为 197/1688。把短数字带来的相似度偏差处理掉不等无污染。Table 5 对 BART/UQA 三种独立种子，低重合切片中 DROP F1 41.7→45.5（相对 9.0%），ROPES 41.9→52.6（相对 25.7%），多选精确匹配与阅读题 F1 不拼平均；DROP-CS 的同向结果不显著。只说明新数值任务监督可超出可观测训练近邻，不排除预训练记忆、检索器漏召回或测试制备选择效应。

### [Low-precision Minifloats and Integers on FPGAs](https://arxiv.org/html/2311.12359v1)

v1 §6 Fig.3–4 的两条横轴不能混：按点积权重/激活位宽乘积，ViT-B-32 有 70.58%（minifloat）对 67.16%（整数）的配置；按实现的 LUT 数约束，紧预算下较简单的整数 MAC 常在前沿。位宽乘积既不等模型总存储量也不是端到端时延；精确代价只适用于 FPGA MAC 与 ResNet/MobileNet/ViT 视觉负载，不宣称 GPU 或 LLM 有同一排序。

### [The Obscure Limitation of Modular Multilingual Language Models](https://arxiv.org/abs/2311.12375)

从[精确 v1 PDF](https://arxiv.org/pdf/2311.12375v1)恢复正文。§3–4 用 MASSIVE 的 24 个语种，按 CommonCrawl 体量三分层，测意图分类；同一 MAD-X/mBERT 的已知语言 oracle 为 81.27%，接 FastText 后 74.90%，接 CLD3 后 73.47%，低资源段是 79.46/72.46/72.89%。Table 1 单独的 LID 正确率不等最终任务正确率，直接微调的 XLM-R 还更换了基座，不能把整段差异都归路由。保留端到端识别开销和标签一致性需求，不推语码混合或其它域中的效果已经受测。

### [Looped Transformers](https://arxiv.org/html/2311.12424v1)

v1 Fig.4 在合成线性回归区分训练前向循环上限与截断反传长度。有效深度相当于普通 12 层的较短循环 `b=12` 不足以追平非共享基线；所选受测配置为 `b=20,T=15`，`T` 是截断反传窗，不是推理圈数上限。训练范围太短、测试继续迭代时可发散；Fig.5 把输入尺度放大三倍也有反侧。Appendix F 的离一 OpenML 二分类：同 256 embedding、8 heads，但共享单层最多 30 圈对不共享 12 层；abalone 0.626→0.662，pollen 0.532→0.510，不是等计算或自然语言推理证据。[Ch17](../../../../books/part-02-model/17-transformer-layer.md#fixed-point-refinement-是-recurrence-的条件分支)已覆盖共享权重但各轮仍有成本、训练圈数外推可退步及回退条件，个案只留日报。

### [HierSpeech++](https://arxiv.org/html/2311.12454v1)

仅保留良性语音内容与声学重建解耦、上采样另计。v1 §V Table III 的同 LT-460 重建比较，PESQ-wb 可从 2.07 变为 2.04，音高误差也可从 23.56 变为 24.26，故结构增加不是所有重建指标单调改善；重建也不是 TTS 听评、ASR 错误率或输出身份一致性的证据。作者单独描述上采样与另一模型的计时，不能把倍率填为全管线延迟；不存模仿流程、指令、样例或部署细节。

### [Oasis](https://arxiv.org/pdf/2311.12537v1)

v1 §4.2–4.3 Table 1 在中文语料构建对照，人工各数据状态检查 50 样本；负例导向过滤为约 370 GB、人工“高质量”90%，Wiki-vs-CC 过滤同为 90%、约 50 GB 是按过滤比例估计，不是等输出规模的实测或训练结果。词型多样性、困惑度和人工质量并不都同向。有限内存下选择去重设置可作为工程记录，但无同硬件或同训练预算的归因，不把工具整合写成通用的新算法。

### [ShareGPT4V](https://arxiv.org/html/2311.12793v1)

v1 §5.4 表 4 拆 pretraining/SFT，两阶段均使用的 MMB 为 68.8，对均不用的 64.3；表 5 固定 558K 图像和训练策略换描述，ShareGPT4V-PT 对 BLIP 为 MMBench 68.3 对 66.2、SEED 68.9 对 66.9。表 5 MME ShareGPT4V-PT 是 1539.8，正文写 1549.8，紧接的相对差也不与所有表项一致，保留冲突不采用 MME 增量。方法不推出等训练 token、通用标注质量或任意 captioner 收益。早项目版已有两阶段设计和总体展示，[日期回查](../_sources/daily-20231123/DISCOVERY.md#sharegpt4vconcept-sliders-时间定点)支持本窗论文的具体同图比较证据，不将整个项目、数据上传及当日权重各算一次。

[Ch27 的质量筛选](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)已有 VideoCC 的同素材、同抽样、换描述对照，同时要求核验标签来源、教师和下游训练成本，覆盖本案的取舍。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)只承接表示生产者及读出，不重复写数据选择。MME 保持隔离，直至有原始表项或官方勘误。

### [Stable Video Diffusion](https://stability.ai/s/stable_video_diffusion.pdf)

作者报告 §3/Table 1 区分 577M 原始片段与 152M 筛选片段，不把过滤率称作等量训练的对照。Fig.4(c) 在两组均为 50M 片段时比较筛选；Fig.4(e) 将这两个 checkpoint 与图像初始化一起，以相同 250K 高质量片段微调 50K 步。10K 和 50K 两点各自以图像初始支路为相对 Elo 基线，筛过的预训练起点两次高于未筛起点；不是跨检查点的绝对 Elo 时间曲线。Appendix E.1 用随机呈现顺序的同提示人评配对和重排 Elo，不能把偏好等同运动真实性或把增益单归一个阈值。标签、光流、筛选试训、两阶段训练皆另有成本。报告/权重时钟和独立复核位置见[发现记录](../_sources/daily-20231123/DISCOVERY.md)。

[Ch27 的质量筛选](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)已经区分代理质量、消费者试训和目标模型验收。本文把两种预训练起点放进同一后续阶段、在匹配终点成对比较，是该原则的具体例子；不将它当成独立的通用缺口，也不把等片段数写成等 FLOPs。

### [SemPrompt](https://arxiv.org/pdf/2311.12048v1)

v1 §4–5 先按任务特征分配或创建 prompt，再细化分组；面对难度不同的偏移，不强制所有任务共享或每任务独立。表 1 中弱偏移 ImageNet-R 平均只用 1 个组，末次准确率 69.45，低于通用 LAE 的 70.11；强偏移 VTAB-19T 平均 18 组，末次准确率 32.39 对 S-Prompts 30.83，但遗忘 4.30 对 4.01（低为优）。任务流和顺序受构造，骨干固定且 prompt 容量自变，不能称同参数预算严格收益或所有指标领先。

### [ReVisE](https://arxiv.org/pdf/2311.12391v1)

v1 §3–4 用上轮解释作为下一轮视觉查询的输入，刷新在图像上取何种证据。表 2 是初始 BLIPv2 误判的切片，在 VQA-X 上 CIDEr 从 51.7 到 62.6、G-Eval 从 2.98 到 4.24；在 AOK-VQA，BERTScore 86.36→85.86 与 G-Eval 4.46→4.82 反向。表 3 则是实际另作的 32-shot 自训练，不能混为同一个运行时对照。新增多轮读图与生成成本，原误判切片下的相似度和可视解释不是先验可判断样本、过程忠实或通用性能保证。

### [SelfOcc](https://arxiv.org/pdf/2311.12754v1)

v1 §3 利用相邻相机帧重建来约束 SDF 表征而不要求 3D 占用标签；语义另用现成分割器伪标签，不能称不依赖其它模型监督。§4.4 表 5/6 消融为原训练轮数的一半，nuScenes 表 6 不用语义监督；只当前帧对更重相邻帧的端点，几何 Occ IoU 39.67→42.48，但输入视图深度 AbsRel 0.312→0.392，较中等权重的新视角深度也不是同方向收益。只证观察协议下可替换的几何训练信号，不能把相机 mask 内的代理指标作闭环或现实安全证据。

### [Audio-visual KDA](https://arxiv.org/pdf/2311.12268v1)

v1 §3、§4.3 Table 3 把仅用动作名称和额外文本描述分开，再分别加分布对齐和 margin；UCF-GZSL 从基线到仅加描述，已见/未见类调和均分 20.88→35.64，再加对齐为 40.01，两损失均用 41.10。后一步已见类准确率 83.98 仍低于仅加描述的 85.14；ActivityNet 的仅未见类 ZSL 指标在加对齐一步由 13.58→13.50。这里分辨的是固定标签空间中语义监督替换和 seen/unseen 平衡，不把类名可见等同见过类内样本；描述生成、编码和损失另计，未隔离同字数人写描述和通用场景迁移。

### [FreeKD](https://arxiv.org/html/2311.12079v1)

v1 §3.2 用教师侧频域选择约束学生模仿，而非直接匹配所有空间或频带响应。表 7 在 COCO 的 RepPoints-R50 学生固定教师下，无选择全频 41.3 AP 低于仅高频 41.8；有选择的两者是 42.4/42.3。表 6 的 SAM ViT-H→ViT-Tiny，在 SA-1B 20K 步且同位置蒸馏，普通 MSE 42.42、FreeKD 44.63 是与教师掩码的一致度，不是人工真值。教师侧训练、频域映射和关系损失均需计费；没有测等总训练费用或部署收益。

### [Pyramid Discrete Diffusion](https://arxiv.org/pdf/2311.12085v1)

v1 §3–4 用低分辨率语义场景承接全局条件，再在细尺度对较小三维子体积去噪和融合。CarlaSC 32,400 扫描、十类；表 2 同粗场景条件，分割网络的体素 mIoU 52.52→55.75，与冻结特征的 F3D 0.359→0.342 是不同代理。表 4 把各级统一上采样到最终尺寸：s2→s4 mIoU 43.7→68.0，但 F3D 0.29→0.32、MMD 0.18→0.23 反向。图 4 宣传的最多约 100× 是初级训练对全尺寸 DD，不是全金字塔、推理或线上收益；还要为后续细化训练与融合付费，不能将分割代理替真实物理场景。

### [NeuroPrompts](https://arxiv.org/html/2311.12229v1)

v1 §2–3 用同图像生成器消费经训练或符号约束改写后的文本。非训练集的 100K DiffusionDB prompt 测试中，Table 1 的美学代理为纯 SFT 6.02、无约束的优化模型 6.22、全模型 6.27，实验证明的受限增量与模型打分相关。另一个 60% 是 PickScore 模型预计偏好，并非新的人工盲评；PickScore 同时用于训练评估链，不能独立认证原始语义或人类偏好。额外提示长度、文本解码与训练费用不计为同成本。历史 8 月仓库条目只是带标题的预告，未包含本次论文及表项，不把它误作正文首发。

### [In-Context Learning Functions with Varying Number of Minima](https://arxiv.org/pdf/2311.12538v1)

v1 Eq.6/8 使用极小点最短间距设置局部函数尺度，故增加点数不等于只改变复杂度而固定峰宽；§4 以随机初始化的 GPT-2 式模型对单一 100 中间维 2NN，比较 8/16/32 shots 和 1–4 极小点。Table A.4 在 Standard/32 shots 下 1→4 时 MSE 0.0002→0.0809；Table A.2 的四极小点 Tiny 切片比 2NN 反退。训练曲线的收敛速度没有同模型参数、同 FLOPs 或端到端推理时延对照。只采用这组构造上的反侧，不把更多极小点推广成实际语言任务定律。v2 是另一次公告，不前移到本窗。

### [ChatGLM3 #411：P-tuning 恢复长度](https://github.com/zai-org/ChatGLM3/pull/411)

GitHub 主支合并时间 `2023-11-22T12:27:31Z`。[第一父 d6aa4ef](https://github.com/zai-org/ChatGLM3/blob/d6aa4ef2bbc0e4443d752c6f90c25ed7190eaea6/finetune_demo/inference.py#L19-L28) 与[合并确版 28a5851](https://github.com/zai-org/ChatGLM3/blob/28a5851a532f6414deebf1f923bdd6bffff06e4b/finetune_demo/inference.py#L19-L28) 的静态检查均定位第 21 行：从 `pre_seq_len=128` 变为 `pre_seq_len=args.pt_pre_seq_len`，命令行默认仍为 128。训练确版用自己的长度设置配置；[同期模型确版](https://huggingface.co/zai-org/chatglm3-6b/blob/e46a14881eae613281abbd266ee918e93a56018f/modeling_chatglm.py#L74)两种 PrefixEncoder 入口均用该值建 embedding 行数，故非 128 的状态与旧实例尺寸可失配。修复允许调用方匹配，不会从文件推导长度，不验证权重完整性、其他恢复入口或新版自动兼容；未加载权重、未执行模型。

### [Task Arithmetic in the Tangent Space v3](https://arxiv.org/pdf/2305.12827v3)

父 v2 已有相对单任务性能的归一口径和事后线性化可能降低绝对分的证据；v3 新增的是跨架构、不同读出的检验。Table 4 八任务 ConvNeXt 由非线性到线性化，绝对分 79.1→81.1、归一分 83.6→85.7。Table 5 闭词表 ViT-B/16 独立训练各任务的随机新头、合并时冻头，从非线性微调换到线性微调（不是事后线性化），绝对分 54.9→41.8，归一分却 52.2→66.1。分母是相应方案的独立单任务准确率，不是共同标尺；合并后的绝对分与相对各自单任务的保留率须并报。T5-Base 只测两个任务在局部参数邻域的解耦误差，不是全任务融合质量或成本。见[实质版差与独立写前复核](../_sources/daily-20231123/REVISIONS.md#独立复核六项重要替换)。

### [BM-DETR v2](https://arxiv.org/pdf/2306.02728v2)

#466 原版已有从同视频找背景负查询、可学习区间、时移和 Charades-CD OOD；v2 §3.3.3 新增视频与文字已编码表征分别池化后计算细粒度对齐。[表 7 组件消融](https://arxiv.org/html/2306.02728v2#S4.T7)对比四个可选组件均未启用与仅启用 FS，`R@1, IoU=0.5/0.7` 为 51.43/28.87→53.76/32.13；不是把全部训练损失关掉（损失另见表 8）。[表 9](https://arxiv.org/html/2306.02728v2#S4.T9) 是 Charades-STA 无／有负查询时，真值段内／外的平均联合帧分数 0.42/0.20→0.56/0.13；不归因于单独的 FS，也不是置信度校准。

跨数据集反侧在 [表 5，ActivityNet-Captions 验证集](https://arxiv.org/html/2306.02728v2#S4.T5)：同 C3D 特征下 `R@1, IoU=0.7`，BM-DETR 30.88 低于 G2L 33.35。TACoS 表 3 只列 0.3/0.5 阈值，是另一对照。不重报旧 OOD 或把外部原论文的训练时延相除。见[#466 独立定点回执](../_sources/daily-20231123/CALIBRATION.md#466-确版表证定点回执)。

### [Efficient Streaming Language Models with Attention Sinks v2](https://arxiv.org/pdf/2309.17453v2)

v1 机制是保留开头少量 token 和邻窗，v2 的新结论来自任务反侧，不重报机制。Table 7 对 Llama-2-7B-32K-Instruct 的合成 StreamEval 100 个样本、每个 100 个 query，4+2044 的 460/1840/2300 token 距离分别 85.80/75.30/0.00%；4+4092 在 2300 距离为 61.60%，不能由缓存内可见推满分。Table 8 的 Llama2-7B-chat 固定 3500 总预算，NarrativeQA 截断 1750+1750 为 18.7，4+3496 为 11.6，同样留 1750+1750 时接近至 18.2。两基座、不同协议绝不合并。[Ch22](../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题)已区分计算连续性、可访问历史与任务有效读出；本版只保留为实证。

### [Unveiling the Pitfalls of Knowledge Editing v2](https://arxiv.org/pdf/2310.02129v2)

定点比 v1→v2 的 Table 1：原版已有反向/组合与旧事实概率下降，v2 把显式偏好与隐式测量分列。GPT2-XL/ROME 在反向组 65.92 vs 0.00、组合组 71.70 vs 38.70；不同提问形态不是相同可靠性指标。PDF 页渲染核对列归属，见[版本复查](../_sources/daily-20231123/REVISIONS.md)，只保留局部行为回归，不把在显式问句把新事实排前等同旧路径已经消失或安全防线。

### [Approximating Two-Layer Feedforward Networks v3](https://arxiv.org/pdf/2310.10837v3)

v3 §4 Fig.2 与 A.5/B.1 定点增加混合精度 Triton 和新的按模型宽度、专家组宽及专家数的实测。RTX 3090、PyTorch 2.1/CUDA 12，约 32,768 token 的单层前反向不是部署前向。v2 使用 CUDA 11/PyTorch 2.0.1、自写 CUDA 且 Fig.2 横轴为专家数量，不是同条件 kernel A/B；不能说新版带来某个端到端倍率或与同等稀疏模型质量持平。仅补版本、支持范围与性能验证边界，见[版本复查](../_sources/daily-20231123/REVISIONS.md)。

### [Personas as a Way to Model Truthfulness v3](https://arxiv.org/pdf/2310.18168v3)

原榜 #533，精确 v2→v3。v2 §3.1 的答前逐层加权 F1 已用 20 次随机重复；v3 附录 B 图 8 在同一 20 次重复上新增 accuracy 口径，图 9 新增生成中与答后探针，同输入位置作对照。答后最后位置略强依赖不同的信息集合，不是同信息条件下的新模型提升，也不代表答前即可判真。v2 图 8 的合成算术实验移到 v3 图 10，不能把重编号当新实验。仅保留防御性评估：报告探针位置、指标和实际可用信息，不提供影响真伪输出的流程，也不把相关性解释成模型内的因果事实状态。

### [Optical Comb-Based Monolithic Photonic-Electronic Linear-Algebra Accelerators v2](https://arxiv.org/pdf/2311.11224v2)

#583 同期是替换。v1 与 v2 的 Table II 都标性能估算，v2 §VII 明确高端点必须等待未来光梳扩展至 `d=256`，不是将模拟表改成硬件测量。两者同向量维数但 4-bit 模拟光电对 8-bit TPUv4；2.14/0.17 TMAC/s/mm²、27.9/1141.9 fJ/MAC 属表中不同平台估算，TPUv4 busy power 还借 TPUv1 idle:busy 比率，不能作同精度/同测法倍数。仅采把扩展假设与估算口径显式化的限制，不采用端到端 Attention 延迟、已制成芯片或实际 LLM 的结论。见[精确父子差分](../_sources/daily-20231123/REVISIONS.md)。

## 5. 缺口与下一步

- **本窗无待执行的已知复核项。** 共同发现和采纳范围在 §6；#317 等只作非操作性范围排除，不用作 Books 证据。
- **#191 定点排除：** [PhayaThaiBERT v1](https://arxiv.org/pdf/2311.12475v1) 表 5 的 OOV 下降直接说明词表覆盖变化；表 6 Wongnai 在两口径分别为 +0.16 / −0.52（后者 macro-F1）。同时扩大词表、训练语料并继续预训练，缺固定训练预算下单独换 tokenizer 的对照；不把覆盖率或整体模型改善归成新通用机制。
- **本窗终态保留项：** 机构可读索引、载荷和提交已按 [实际停止点](../_sources/daily-20231123/DISCOVERY.md#机构原件与日窗停止点)处理；§2 各未闭部分仅按具名历史目录、载荷或技术正文定点重开，Seed 差额只在有第 12 条身份／日期或可复算计数解释时重开。缺档不用于正面证据、Books 或无遗漏断言；飞书按产品公告排除。SVD、ShareGPT4V 已核的当窗原件有效，只有能改变归属的更早公开全文或影响具体评估的勘误才重开，不把后发版本挪入本窗。

## 6. 复核

复核者：Ampere（非作者来源、新稿、实际增量、写后与整日复核），主会话非作者复核（相邻版及最终验收汇总）

结论：通过

- 核两份同期原榜的三分区、编号及时间，逐项复核 §3/4 共 29 项（21 个新稿或首次技术公开、7 个重要替换、1 个实现修复）；另核同日机构切片、技术路线与去重原因分层样本。具体范围见 [来源、新稿和增量回执](../_sources/daily-20231123/CALIBRATION.md)、[六项重要替换](../_sources/daily-20231123/REVISIONS.md#独立复核六项重要替换)和[八个后批相邻版/高信号项](../_sources/daily-20231123/REVISIONS.md#独立复核其余相邻版与高信号排除)。未逐篇重审明确低相关榜位，也不推断未恢复机构分页无发布。
- 补入 #9/#11 的确版对照，#191 仅能表明词表覆盖变化故排除；#466 修正数据集、表号并区分单独组件消融与联合打分诊断，实际稿已[复核通过](../_sources/daily-20231123/CALIBRATION.md#466-修订回看与日级签收交接)。已恢复的 OpenAI 与旧 FAIR 目录切片和不可恢复范围分列。
- 复核 Ch30 实际落稿和相邻段，#461 双口径规则为唯一 Books 实写并[独立写后通过](../_sources/daily-20231123/CALIBRATION.md#ch30-写后复核task-arithmetic-461)。其余已有覆盖或仅报告。可判定结构另经 `scripts/validate_research.py` 验证；§5 的外部保留项未用于正面证据、Books 或无遗漏判断。
