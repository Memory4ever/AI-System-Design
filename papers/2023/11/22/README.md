# Daily Research — 2023-11-22

**规范：** V3
**窗口：** 2023-11-21 ～ 2023-11-21
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:38:22+08:00

## 1. 结论

这批材料暴露了三个容易混账的设计问题：稀疏激活不等同于端到端加速；异构 GPU 不应仅按显存或单卡性能拼成拓扑；冻结基座量化并不要求把初始化重构误差都留给后续训练。现表有 27 个新稿家族、16 项重要修订和 Claude 2.1 一项版本发布，不把 FinanceBench 或 RoboEval 当作整家族首发。Ch56、Ch30 各有一处书稿增量已通过独立写后复核；日报尚待剩余具名主题、落稿和整日复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [11-21 发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 与 [9 月语音原始发布](https://openai.com/index/chatgpt-can-now-see-hear-and-speak/) 对照，只是既有语音扩大可用范围；[同期 Research 载荷](https://web.archive.org/web/20231121002357id_/https://openai.com/research/_payload.js) 实解析 20 项，2022-05-28 至 2023-10-03，无当窗。 | 受阻 | 只闭产品切片与第 1 页，载荷总计 166 条；第 2 页路径式与 `?page=2` 同期 exact CDX 均为空，其他分页不计零。 |
| SRC-ANTHROPIC | [Claude 2.1 公告](https://www.anthropic.com/news/claude-2-1) 与 [模型卡增补](https://assets.claude.com/5c49cc247484cecf107c699baf29250302e5da70.pdf) 已独立核版本和日期边界；Research 原址的 11-20～22 exact CDX 未取到 200。 | 受阻 | 具名版本处置已闭，缺同期可枚举 Research 目录或带日技术原件，不能从档案空推断无其他发布。 |
| SRC-GOOGLE-AI | [当月博客](https://research.google/blog/2023/11/) 11-21 的 Project Guideline 是设备视觉引导项目，未提供本项目基础模型新增机制。[同月论文 JSON](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json) 实析 15,115 条、当年 522 条、主题题名命中 72 条，无逐日字段；DeepMind 本窗入口查询无可枚举原件。 | 受阻 | 仅当前博客条目与同月年度索引切片；需要带公开日期的同期论文原件或真实日级目录，72 条不是当窗数。 |
| SRC-META-AI | 一般历史检索不代机器可枚举目录；[同期旧域 FAIR 首页](https://web.archive.org/web/20231121081025id_/https://research.facebook.com/) 实读六个旧精选卡（含 LLaMA、Presto、BoTorch），现域相邻快照折北京时间为 11-22。 | 受阻 | 仅闭旧域当窗首页；需研究目录分页、历史载荷或本窗具名正文，不从精选列表推出无发布。 |
| SRC-QWEN | [官方历史模型发布表](https://github.com/QwenLM/Qwen#news-and-updates)未列当日发布；Qwen/Qwen-VL/Qwen-Audio 主支当窗返回真实空数组，详见[来源回执](../_sources/daily-20231122/DISCOVERY.md#当窗机构目录与仓库续查)。 | 受阻 | 只闭三仓和公告表；缺同期正式研究目录或具名技术原件。 |
| SRC-DEEPSEEK | [Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 与 [LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 主支在当窗 API 实返空数组。 | 受阻 | 只闭两仓主支切片；仍需核同期研究档或具名官方技术原件，不以提交代公开。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 和 [机构历程](https://www.moonshot.cn/about) 两址在 11-20～22 exact CDX 无 200；现代档案不覆此早窗。 | 受阻 | 缺本窗长上下文、模型或 Agent 的官方技术原件，不将索引空作无发布。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持此前暂停 | 受阻 | 授权边界而非访问故障，本任务不恢复、不据此声明覆盖；仅用户解除暂停后重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 同期 exact CDX 无 200，[ChatGLM3](https://github.com/zai-org/ChatGLM3) 主支当窗 API 实返空数组。 | 受阻 | 只闭主支切片；需要可核的本窗智谱技术正文或历史日期目录。 |
| SRC-BYTEDANCE-SEED | [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加 `x-tt-locale: US` 实回 11 条，最近日期夹于 10-20 与 11-18，无当窗项。 | 受阻 | 年度计数 12 而明细 11，不把差额记零；需第 12 条身份、带日正文或可复算解释。 |
| SRC-BAIDU-ERNIE | [千帆 11 月官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)定点核 11-21 预置服务、多人评分及压缩支持；`PaddlePaddle/ERNIE develop` 当窗 API 空数组；旧技术博客 exact CDX 无档。 | 受阻 | 产品条目未披露可采的新训练、评价或量化比较证据；主支及单个目录不等机构全量，需同期技术博客或带日原件。 |
| SRC-XIAOMI-MIMO | [小米官方发布历程](https://www.mi.com/global/about/) 和 [MiMo 原始项目](https://github.com/XiaomiMiMo/MiMo) | 不适用 | MiMo 研究线首发在 2025，不是当时小米全部研究。 |
| SRC-MINIMAX | 两个[历史中文入口](https://www.minimaxi.com/blog)与[英文入口](https://www.minimax.io/blog) 11-20～22 exact CDX 未取到原件；[官方语音回顾](https://www.minimax.io/news/served-over-2000-enterprise)只给 2023 年 11 月口径。 | 受阻 | 非日级证据；需具名语音、模型或 Agent 同窗官方正文。 |
| SRC-ARXIV | [同期 CS 原始新榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new) 完整 1045 位（#1–588 新稿、#589–674 交叉、#675–1045 修订），完成首轮主题标题提取并读首批题摘，见 [发现记录](../_sources/daily-20231122/DISCOVERY.md) | 未完成 | 余下高信号题摘、替换差异、同批分类主题补检及独立准入尚未关闭。 |
| SRC-OPENREVIEW | 仅由 New #421 触发：同题 [FIIG 论坛](https://openreview.net/forum?id=qo17ZiVnH2) 要求验证，公开 notes API v1/v2 均返回 403；[当前 PDF](https://openreview.net/pdf?id=qo17ZiVnH2#page=5) 的所涉对照与 arXiv v1 一致 | 受阻 | 当前可读 PDF 不证明其历史公开时间；确址 CDX 无可用档，按 §5 指定的 note 公开时点和对应正文重开。 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/blog/orca-2-teaching-small-language-models-how-to-reason/) | Orca 2 原页 `2023-11-20T18:04:33-08:00` 为 BJT 11-21；与 arXiv 新榜 #163 同核心、同窗，只计一个家族 | 已检查 | 不用官网、arXiv 榜和权重排序推断全球逐字首发。 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-video-diffusion-open-ai-video-model) | 定点区分 SVD 公告、技术正文和 [SVD-XT 权重提交](https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid-xt/commits/main) | 已检查 | 公告元数据折合 BJT 11-21，但技术发布页与已知初始权重均折合 11-22；本窗只保留公告边界，不将后窗机制归入本窗。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Memory Augmented Language Models through Mixture of Word Experts](https://arxiv.org/abs/2311.10768v1) | 2023-11-21 | 以知识词表固定寻址，稀疏参数充当闭卷知识读口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：T5 闭卷专家对照，未隔离路由设计本身，不采用通用推理收益。 |
| [Exponentially Faster Language Modelling](https://arxiv.org/abs/2311.10770v1) | 2023-11-21 | 将既有树形条件 FFN 集成到 BERT 并对照执行路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：集成和子层实验，不是算法首发或生产加速。 |
| [ProAgent](https://arxiv.org/abs/2311.10751v1) | 2023-11-21 | 工作流工件与运行期 Data/Control 决策分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限案例证明可运行，不修改控制和提交的长期约束。 |
| [A Language Agent for Autonomous Driving](https://arxiv.org/abs/2311.10813v1) | 2023-11-21 | 感知工具与记忆作为可替换输入契约，轨迹生成与后处理分别对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线 ablation 不修改真实控制的验收边界。 |
| [HexGen](https://arxiv.org/abs/2311.11514v1) | 2023-11-21 | 同一异构 GPU 池上允许各 PP 阶段选不同层数、TP 度和 GPU 型号，改变布局可行性；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)，逐卡预算和阶段间不对称；组内仍同型号、等分张量。 |
| [LQ-LoRA](https://arxiv.org/abs/2311.12023v1) | 2023-11-21 | 量化与低秩联合初始化，使可训练 adapter 在训练前即承担受量化预算约束的近似残差；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#量化误差反向精度与动态噪声分别出账)，逐矩阵分档搜索与成品存储、显存的分账。 |
| [MUVO](https://arxiv.org/abs/2311.11762v1) | 2023-11-21 | 利用共享状态预测多传感器观测与三维占用，并用冻结/解冻探针隔离可读性；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 已分开训练信号、冻结读出、下游使用与干预。 |
| [Orca 2: Teaching Small Language Models How to Reason](https://arxiv.org/abs/2311.11045v1) | 2023-11-21 | 教师按学生任务策略生成监督，训练学生时隐藏教师的策略指令；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#context-distillation把可逆-prompt-行为迁移进权重) 已区分教师离线另造整条示范与同前缀蒸馏，不混淆二者的技术证据。 |
| [What's left can't be right](https://arxiv.org/html/2311.11477v1) | 2023-11-21 | 将关系反转对作为 batch 内 hard negatives，测试规模与局部关系可辨识性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限左右关系的局部证据，不外推到其他关系。 |
| [Text Sanitization](https://arxiv.org/html/2311.10785v1) | 2023-11-21 | 同一检测器下，分别验收敏感项覆盖率与脱敏后问答效用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：防御性评价，仅限对话切片，不构成抗重识别保证。 |
| [DOKE: Knowledge Plugins](https://arxiv.org/html/2311.10779v1) | 2023-11-21 | 同一域知识注入的收益可随候选采样反向；外部信号验收须绑定候选分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线、固定大小候选集上的排序反例，不认证在线推荐或等预算收益。 |
| [LLM API Regression](https://arxiv.org/html/2311.11123v1) | 2023-11-21 | 同一提示升级在不同数据切片可反向，版本验收不能靠单个聚合分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个毒性分类切片，不归因未披露的服务端变动。 |
| [SEDM-G++](https://arxiv.org/html/2311.11164v1) | 2023-11-21 | 判别器引导并不能替代逐步误差修正，增量依赖 solver；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定图像分布、步数与随机种子条件，不采纳通用效率主张。 |
| [MoVideo](https://arxiv.org/html/2311.11325v1) | 2023-11-21 | 几何条件和解码对齐可分别消融，感知指标与像素保真形成反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同数据对照，不推在线成本或真实运动约束。 |
| [DeqIR](https://arxiv.org/pdf/2311.11600v1) | 2023-11-21 | 将去噪时序依赖转为联合状态求解，以并行宽度和 solver 预算交换串行深度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：复原的联合求解证据，不把 DEQ 用于扩散视为首创或多卡提速实测。 |
| [TaCo](https://arxiv.org/html/2311.10797v1) | 2023-11-21 | 与译文指令调优对照，把翻译桥接本身纳入监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：译制题、两语言对照及模型裁判，未证明本地语言题效。 |
| [TPTU-v2](https://arxiv.org/html/2311.11315v1) | 2023-11-21 | 工具召回与演示选择分别验收，扩大候选集合可反向损害执行结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具选择和任务执行评分，不论安全系统的操作。 |
| [Adapt in Contexts](https://arxiv.org/html/2311.11551v1) | 2023-11-21 | 目标域无标签时用近邻文本承载域信号，和有标签源任务信号联合训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两个域适配任务的有界对照，不采用“检索总优于随机”。 |
| [CORE-MM](https://arxiv.org/pdf/2311.11567v1) | 2023-11-21 | 开放答题把最终答案与可判分的外显步骤分开，避免将选项正确等同于证据充分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工参考加模型裁判评分，不保证忠实推理。 |
| [LION](https://arxiv.org/pdf/2311.11860v1) | 2023-11-21 | 全图任务与区域定位分阶段训练，在同文对比中补充路由的双侧影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部任务和训练日程对照，未分离全部资源成本。 |
| [VLM-Eval](https://arxiv.org/pdf/2311.11865v1) | 2023-11-21 | 对视频问答和描述逐评分维度用人评分校验模型裁判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：校准所测裁判，不替代人评，不把同名 Video-LLaVA 当同家族。 |
| [How To Train Your (Compressed) Large Language Model v2](https://arxiv.org/html/2305.14864v2) | 2023-11-21 | 重要修订，补充同尺寸从头训练及两种 token 预算的基准，约束旧有压缩结论；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度) 已把 parent lineage、token budget 和可执行粒度分账。 |
| [Data Selection via Importance Resampling v3](https://arxiv.org/html/2302.03169v3) | 2023-11-21 | 重要修订，更新训练前 proxy 与下游 F1 的关系，补充数据筛选成本；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 已分筛选代理与独立下游验收。 |
| [Emergent Inabilities v2](https://arxiv.org/html/2305.14681v2) | 2023-11-21 | 重要修订，扩充训练轨迹反例及尺寸与训练进展的联合证据；不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推) 已分通用 loss、任务准确率和留出尺度验收。 |
| [Landmark Attention v2](https://arxiv.org/html/2305.16300v2) | 2023-11-21 | 重要修订，增加 FlashAttention/Triton 下的块大小与检索数计时对照；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的稀疏读取](../../../../books/part-02-model/22-long-context.md)已区分共享选择改变支集与 kernel 复用；早期计时只留日报。 |
| [Multi Time Scale World Models v2](https://arxiv.org/html/2310.18534v2) | 2023-11-21 | 重要修订，仿射观测的单观测 Gaussian 更新推导补回偏置的减项；不重复评分 | 深入完成 | 仅报告：修正文内公式，不增添世界模型性能或适用域。 |
| [UFOGen v2](https://arxiv.org/html/2311.09257v2) | 2023-11-21 | 重要修订，单步生成训练的文字条件由当前带噪样本更正为预测干净样本，与原公式一致；不重复评分 | 深入完成 | 仅报告：清除原文实现歧义，未引入新采样、实验或部署证据。 |
| [Claude 2.1 公告与模型卡增补](https://www.anthropic.com/news/claude-2-1) | 2023-11-21 | 区分底座训练长度、产品接受长度和文档有效召回三条约束；2 + 2 + 2 = 6 | 深入完成 | 仅报告：发布约束变化定点加深，产品档位和内部评价不等于公开架构。 |
| [SoRA](https://arxiv.org/html/2311.11696v1) | 2023-11-21 | 同初始 rank 下以稀疏门控选择可交付的低秩方向，给出质量与最终参数的局部对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算)已区分训练预算和最终 rank；不从参数减少推算训练成本。 |
| [DocPedia](https://arxiv.org/html/2311.11810v1) | 2023-11-21 | 比较频域表示下同输出 token 与同输入分辨率时的取舍；2 + 2 + 1 = 5 | 标准完成 | 仅报告：文档及场景文字的局部控制轴，不认证视觉输入泛化或性能。 |
| [System 2 Attention](https://arxiv.org/html/2311.11829v1) | 2023-11-21 | 先改写可见上下文再生成，比仅添加提示改变了答案阶段的有效输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两次生成的受限对照，不改注意力计算或扩展服务保障。 |
| [oneDNN Graph Compiler v2](https://arxiv.org/pdf/2301.01333v2#page=10) | 2023-11-21 | 重要修订：由 MLP/MHA 子图比较补到同 IPEX 框架中的整模型比较；不重复评分 | 深入完成 | 仅报告：旧编译设计不重计，CPU 静态模型实验不是 LLM 生成服务对照。 |
| [Energy-Based Diffusion v4](https://arxiv.org/src/2302.11552v4) | 2023-11-21 | 重要修订：更正高斯乘积的终点协方差和能量梯度方向；不重复评分 | 深入完成 | 仅报告：公式正确性，不视为采样器首发或性能变化。 |
| [TokenFlow v3](https://arxiv.org/html/2307.10373v3) | 2023-11-21 | 重要修订：加人类偏好与重建证据，识别 warp 指标和感知偏好的分歧；不重复评分 | 深入完成 | 仅报告：评价差额，不重收既有视频编辑机制。 |
| [SAM-CLIP v2](https://arxiv.org/html/2310.15308v2) | 2023-11-21 | 重要修订：增加组合双头的零样本分割对照并暴露分辨率混杂；不重复评分 | 深入完成 | 仅报告：头组合与输入尺寸没有独立消融，不能当合并能力定论。 |
| [Tulu 2 v2](https://arxiv.org/src/2311.10702v2) | 2023-11-21 | 重要修订：纠正 Zephyr-Beta 基线的分数和输出长度；不重复评分 | 深入完成 | 仅报告：核准比较口径，不将修数归因给 Tulu 训练改动。 |
| [Diffusion BC v3](https://arxiv.org/src/2302.13335v3) | 2023-11-21 | 重要修订：在相同示范比例下显示基线排序变化，补跨任务归一化消融；不重复评分 | 深入完成 | 仅报告：离线示范集与模拟任务对照，不支持通用控制收益。 |
| [PDP v3](https://arxiv.org/src/2305.11203v3) | 2023-11-21 | 重要修订：纠正用低幅值集合算软裁剪阈值的伪代码；不重复评分 | 深入完成 | 仅报告：澄清确版公式，不推定某实现或性能已纠正。 |
| [VL Adaptation Robustness v3](https://arxiv.org/src/2306.02080v3) | 2023-11-21 | 重要修订：区分两类输入单独和共同分布偏移的下降，给不同模型的反侧结果；不重复评分 | 深入完成 | 仅报告：限定所测视觉语言模型与任务，不外推临床有效性。 |
| [Text-to-SQL Benchmark v4](https://arxiv.org/src/2308.15363v4) | 2023-11-21 | 重要修订：加入新模型并比较同一模型的输入表示；不重复评分 | 深入完成 | 仅报告：离线模型与提示搭配，不支持产品可靠性或线上操作。 |
| [Multiple-choice Calibration v2](https://arxiv.org/src/2310.11732v2) | 2023-11-21 | 重要修订：将偏好训练中的格式与答案监督分开测试；不重复评分 | 深入完成 | 仅报告：局部协议对照，不当作通用校准方案。 |
| [Token-level LoRA v1](https://arxiv.org/html/2311.10847v1#S4) | 2023-11-21 | 控制 adapter 池并改变在线重加权间隔，显示收益不随刷新频率单调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小样本准确率，无同条件推理成本。 |
| [MultiLoRA v1](https://arxiv.org/pdf/2311.11501v1#page=6) | 2023-11-21 | 同基座和可训练参数比例比较单分支与多分支同时拟合任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对证据不足以分离初始化与布局。 |
| [PCB v1](https://arxiv.org/pdf/2311.11178v1#page=5) | 2023-11-21 | 在同标注配额下用预测类别补采样覆盖，保留改进仍输随机的实例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定视觉任务与已有标签集合，不泛化到采样成本。 |

## 4. 证据与知识整合

### [Memory Augmented Language Models through Mixture of Word Experts](https://arxiv.org/abs/2311.10768v1)

§2.2–2.4/3.2：与 tokenizer 分开的知识富集词表提供固定路由；专家容量按词频分组，四个 MoWE 层共享稀疏参数。T5.1.1 主配置每层 32K 专家，C4 span masking，预训练约万亿 token（64 TPU v3，batch 2048，输入 512/目标 114）。表 2 的 2B MoWE 对 2B Top2 在 TriviaQA 为 29.8 对 26.5，但专家数、宽度、共享及路由均不同，不能归因为单一规则。表 3 同时在微调和推理禁用知识词尾部专家，TriviaQA EM 35.1 降至 25.6；是依赖证据，不是推理-only 消融或单专家独占事实知识。无检索输入的闭卷准确率也不能估计服务吞吐与专家驻留开销。

### [Exponentially Faster Language Modelling](https://arxiv.org/abs/2311.10770v1)

§2–3 以树路径替代密集 FFN 扫描；每层每个输入只访问 12/4095 个 FFN 单元，约 0.293%，取分数和表 1，不采用 §1 两版都保留的 0.03%；相对 BERT-base 的 3072 单元是约 0.391%。不能据此推算含 Attention 的模型计算或时延。表 2 和 §3.3：RTX A6000、CUDA 11.7/PyTorch 2.0.1，128×128 个 token、hidden 768 和 1000 次前向测的是 FFN 子层；比相同例程的 BMM 快约 40 倍不能替代融合密集基线，对后者为 3.15 倍。Intel i7-6700HQ/MKL 的 78 倍属于 CPU 子层对照；GPU 精度、线上并发和 SLO 未从该实验建立。树形算法有 [8 月先稿](https://arxiv.org/abs/2308.14711)；依 [独立校准](../_sources/daily-20231122/CALIBRATION.md)，v2 改名 UltraFastBERT、更新链接与排版，关键方法和评价没有可见实质变化，不另列事件。

### [ProAgent](https://arxiv.org/abs/2311.10751v1)

§2.4/3 是解释器顺序执行、GPT-4/n8n 构造的单个业务案例（数据处理与条件分支），证明有可执行对象，未提供对照组、失败恢复或可靠性数据。[11-14 的工件 PR](https://github.com/OpenBMB/ProAgent/pull/1) 早于当前论文事件；v2 当窗之外才提交且主要可见机构信息变化。报告只保留受限案例，不写 Ch81。

### [A Language Agent for Autonomous Driving](https://arxiv.org/abs/2311.10813v1)

§4 表 2/3 是感知组合与 LLM 换件，表 5 消融在 10% 数据下去除其一时关闭自反思。只支持该开环 nuScenes 设置：例如完整输入组中加入后处理，表 5 平均碰撞代理 0.35%→0.23%，平均 L2 反从 0.79→0.80m。去工具同时增加输入体量，不能将差值全归给模块身份。未验证真实闭环、真实碰撞率或物理部署安全。v2 可见项目链接和联系字段修改，没有可见关键评价增量。

### [HexGen](https://arxiv.org/abs/2311.11514v1)

§3–5 把算力、带宽与逐卡内存写进静态布局搜索：不同 PP stage 可以选择不同层数、TP 度和 GPU 型号，但同一 TP 组仍用同型号卡、等分张量；激活经阶段 leader 交接。图 1 在同一全价 FluidStack 异构池保留同一副本分配搜索方法，只允许或禁止不对称并行，最终布局不必相同。所测 Llama-2-70B、Poisson 0.125–10 rps、LMSYS prompt 与 32/64/128 输出 token 中，作者报告最高约两倍可承载峰值请求率；跨区链路为 40–150 ms、0.3–1.0 Gbps。输入长度分布与精度未据该节给出，不代入。Petals 的弹性目标、TGI 的 batching、以及同价 AWS 对照的 GPU/拓扑都不同，不能拼倍率；v1 未采用先进动态 batching。[Ch56 低带宽拓扑](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps) 补入异构池上布局放宽的前提和 SLO 复验，已[独立写后核对](../_sources/daily-20231122/BOOKS-REVIEW.md#ch56-hexgen)。

HexGen 这个对照优化的是可用资源池上的静态布局与请求分配，不引入外部资源撤回，也未测运行状态能在最后哪个完整步迁移。它与 Ch56 抢占小节的状态恢复约束是两件事，不以同池峰值流量为迁移证据。

### [LQ-LoRA](https://arxiv.org/abs/2311.12023v1)

§3 以迭代残差分解使固定量化分量与可更新低秩分量共同重构原矩阵；ILP 逐矩阵选配置，约束计量化分量及 scale 而不计 adapter。RoBERTa-Large 表 2 同名 2.75-bit 配额下，QLoRA+ILP 与 LQ-LoRA 的 GLUE 为 80.7 与 87.1，Fisher 版为 86.4。前两个分支都用 ILP，这一差值不是有无混合分配的消融，Fisher 加权在此也未单调改善。另一个 LLaMA-2-70B 压缩实验有额外 C4/WikiText 校准训练并在训练后将 adapter NF8 化，名义 2.75、计入低秩为 2.85 bit；不能当训练峰值或在线吞吐。[Ch30 的量化误差分账](../../../../books/part-04-training-system/30-lora.md#量化误差反向精度与动态噪声分别出账) 补入逐矩阵混合搜索的量化预算与成品实际格式验收，已[独立写后核对](../_sources/daily-20231122/BOOKS-REVIEW.md#ch30-lq-lora)。

### [MUVO](https://arxiv.org/abs/2311.11762v1)

§3–5 将摄像头与 LiDAR 融合到 action-conditioned 状态，再平行预测传感器观测及体素占用；CARLA 四城四天气、300,000 帧训练，用改变路线与改变条件的切片对照。占用监督源是仿真深度与点云体素化，不是纯无标签几何真值；图 5 冻结预训练表示时只训练 voxel decoder 可以读出部分几何，但整体弱于可更新和从头训练，后期某些指标排序还会反转。图 6 只见辅助占用任务下的点云 Chamfer/图像 PSNR 局部收益。没有下游控制、实际闭环安全或持久世界状态证据。[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 已有冻结读出、训练信号、时间承载路径与下游干预分别验收的论证；本案是另一组传感观测实例，不改变既有取舍，保留受限证据，不平行新增章节。

### [Orca 2: Teaching Small Language Models How to Reason](https://arxiv.org/abs/2311.11045v1)

§3–4 把“用哪种策略生成教师答案”和“学生训练时拿到什么输入”拆开。人为分组后向教师指定任务策略，学生只见通用系统说明及目标结果；并非运行显式搜索器或评价器选策略。LLaMA-2 7B/13B 的渐进式训练混合 FLAN、Orca 1 与约 817K 新样本，部分数学评测与训练属同域。§6.7/Fig.12 在 5,000 条任务专门生成例子的故事排序上比较教师提示和学生 checkpoint，剔除 FLAN 中的测试实例；未将新增数据与移除策略提示做完全同预算的析因，因此只能支持受限学生蒸馏分支，不得把总体提升全归给 prompt erasing 或外推尺度替代。[Ch29](../../../../books/part-04-training-system/29-sft.md#context-distillation把可逆-prompt-行为迁移进权重) 已分出这类离线整解标注与在同一 student prefix 上对齐词表分布的设计。微软正文、权重与 arXiv 去重；[v2](https://arxiv.org/abs/2311.11045v2) 11-21 19:43:31Z 提交，已过本窗边界；精确源码差分只触及作者拼写、权重链接及摘要/引言表达，方法和实验输入文件未改变。

### [What's left can't be right](https://arxiv.org/html/2311.11477v1)

§4–5 控制对象语义、用交换位置得到配对训练样本，在同 minibatch 给两个不同的正确搭配。表 4 在 Visual Genome 自然图像左右切片上是 0.57/0.56，原 CLIP 为 0.49/0.49，普通 CLIP-FT 为 0.50/0.50；这是二选一排序而非自主解释几何。切片从评估集取名词词表以生成合成对象，不能宣称对完全未见类别迁移；自动场景图标签歧义、合成文本/图像不匹配，且其他方向没有获得相同分离。证据支持验收时单列关系/配对覆盖，不支持“规模永远学不到空间关系”。

### [Text Sanitization](https://arxiv.org/html/2311.10785v1)

Evaluation 表 2 在 ABCD 对话上保持同一检测器与所测敏感项召回（均为 0.98），比较只遮盖与保留可用语义的替代呈现。50 条抽样对话的问答一致率 0.57→0.82；标签来自未脱敏回答且实验有受控映射，不能将结果当无映射条件下的用户正确率。情感一致率 0.997→0.993，主题距离略升；作者亦指出额外计算与数字关系不保真。这里只采纳防御评价边界：覆盖标注敏感项不等于抗重识别、不可逆或可开放原对话。

### [DOKE: Knowledge Plugins](https://arxiv.org/html/2311.10779v1)

原榜 New #43。v1 §§4–5 不改 LLM 权重，把外部协同过滤（CF）信号作为重排条件，而非让 LLM 从全库直接召回。数据按用户交互时间切分，留末次测试、倒数第二次验证；每个测试事件将一个真项分别与 19 个随机负项或 19 个按点击频次选出的难负项一起排序。[表 4](https://arxiv.org/html/2311.10779v1#S5.T4) 的 ML1M 随机候选上，同 ChatGPT 的 NDCG@1 为原模型 0.275、加全局 item-to-item CF 0.220、加历史相关 item-to-item CF 0.315；[附录表 7](https://arxiv.org/html/2311.10779v1#A1.T7) 换成流行度候选，前两者变为 0.060 / 0.070，历史相关支路为 0.160。保留「同种外部知识的增益可随候选采样反向」，不把采样候选当真实曝光日志，不把召回或外部 CF 数据和提示 token 写成免费，也不外推到任意用户或在线指标。日期按原榜，后发代码不另计，见[定点记录](../_sources/daily-20231122/DISCOVERY.md#具名第二批作者处置)。

### [LLM API Regression](https://arxiv.org/html/2311.11123v1)

§3.1–3.2 表 2 固定同一数据集的样本和模板 P1、温度 0，`text-davinci-002→003` 在 Civil Comments 的准确率 0.803→0.862，在 GitHub Discussion 为 0.839→0.655；模板 P2–P4 也在两数据集间反向。覆盖一次接口版本更替的切片证据，不隔离底座、对齐或 API 策略。§4.3 的温度 0.7、每查询 20 次是另一个波动性测试，不能当表 2 的误差条；例证支持固定样本、提示和版本并分别验收关键切片，不支持估计所有下游任务的退化概率。

### [SEDM-G++](https://arxiv.org/html/2311.11164v1)

§4–5 同一判别器引导方案上叠加 epsilon scaling，检查迭代预测偏差和求解器交互；这是局部推理改动，不声称消除训练和推理的分布差。表 2 为无条件 CIFAR-10、FID-50k、35 次网络评估：原 EDM-G++ 1.77 与本文 1.73 的种子策略不同，作者重测基线为 1.75。同文消融中 Heun 的附加改善小于 Euler；固定网络调用次数仍不等于固定算力/墙钟，尤其还有判别器，范围只到这组采样配置和 FID。

### [MoVideo](https://arxiv.org/html/2311.11325v1)

§3–4 把深度、光流和遮挡作为显式条件，再用光流对齐解码。表 4 的 DAVIS 图生视频，作者同设置重训 Gen1，FVD 973.71→335.53 是整套系统差值，不能归给单一条件。图 8 去 warped video 或遮挡分别给外观和重影反例，仅为定性；表 5 固定预训练图像编码器的 DAVIS 重建对照，普通 3D→光流解码 LPIPS 0.087→0.079、FVD 379.73→335.53，但 PSNR 29.99→29.88。训练与推理都增入几何分支；端到端延迟与额外显存 Not Disclosed，不把重建消融直接当开放域生成或在线效率证据。日期采用本窗 CS 原榜的论文，未用项目页面当前状态推定更早的工件公开。

### [DeqIR](https://arxiv.org/pdf/2311.11600v1)

§4 Eq.8–9 将一张图的多个去噪状态联立，且复原映射依赖已知或近似的退化算子。它是在既有 DEQ-DDIM 的思路上加入退化观测，并非第一个扩散固定点模型。§5.6 图 8 的 ImageNet 各向异性去模糊显示更多时间点可降 LPIPS，但状态占用和收敛成本增加。§5.9 表 4 用 TITAN RTX、256×256 图像与各方法公开实现，DeqIR-10 为 12.11s/38.58dB、DDNM 12.67s/38.40dB，DDRM 5.26s/37.69dB，而 DeqIR-20 为 21.19s/39.47dB。可跨时间步并行不保证低延时；精度、batch、并发和多卡实测 Not Disclosed，不能将对照讲成同质量吞吐增益。

### [TaCo](https://arxiv.org/html/2311.10797v1)

§IV–VIII 将英语中间回答和目标语言回答都置入 Guanaco-33B 的监督轨迹。表 V 对相同 Alpaca/Dolly 来源、同 LoRA 超参的直接译文调优，在翻译版 Vicuna Benchmark 上，GPT-4 单答评分尼泊尔语 3.93→8.81，波斯语 4.65→8.39。双语轨迹更长，2048 token 限制导致本地语尾部截断，作者缩短输出；同超参不能当同训练 token/同生成预算。梵语数学仅 3.33 且无对应单阶段对照；测试不是原生撰题，没有同条件人评，不外推到所有低资源语言。

### [TPTU-v2](https://arxiv.org/html/2311.11315v1)

§2–3 将候选工具的召回和演示的选择拆为两步。表 2 的匿名 45 工具/100 问题场景，固定微调后端加演示选择，执行准确率 80.00%→96.67%；候选顺序、提示开销、训练/测试相似性未由全析因隔离。表 3 的 ToolBench 抽样场景没有测演示选择，基座加检索的准确率反从 76.67%→53.3%，工具召回只到 76.9%；这表明局部工具不足会成为系统失败源，并不证明专用演示能跨域修复。只报告非操作性的工具选择证据。

### [Adapt in Contexts](https://arxiv.org/html/2311.11551v1)

§3 将有标签源任务与无标签目标文本同时用于适配，标签仍来自源域，没有把目标近邻当标签。§4 表 2，Amazon Reviews 选 6 个迁移方向，LLaMA-LoRA 的 No-ICL、随机目标上下文、只任务目标、联合 DAICL 分别为 72.01/62.43/72.75/74.13；联合方案在 BK→E 反低于只任务目标（70.38 对 71.78）。表 3 另比较先适配预训练再监督，日程和任务编码输入同时不同，不能隔离逐 token 因果。ChatGPT 仅推理的标注源示例检索是另一个设置，也没有优于随机；仅保留目标域上下文不是无条件正增益。

### [CORE-MM](https://arxiv.org/pdf/2311.11567v1)

§3–4 的 279 题采用人工参考答案和步骤；模型裁判看输出，答对满分、步骤可加部分分。图 4 展示对一个开放答案，供给参考推理上下文使同一回答从 0 判为 1；并非模型多做一步，也不是防猜测效果。表 2 同协议切换 CoT 提示，GPT-4V 70.72→74.44、LLaVA-1.5 32.62→32.60。该评分有助区分最终答错和局部内容合理，但没有控制相同答案下凭幸运猜中、遗漏合理异解或表述与内部推理不一致。

### [LION](https://arxiv.org/pdf/2311.11860v1)

§3、§4.3 表 3 将全图任务和区域任务从单阶段拆开，区域平均 REC 3.78→54.46；再加路由，REC 54.46→54.98，held-out 综合 61.91→62.16，held-in 88.07→87.67。REC 按框重叠 IoU≥0.5 判中；全图综合跨任务不可当同一指标。图 5 只在第二阶段使用定位数据考查聚合器。单阶段没有等同的先期 grounding，故大差距不能只归为路由或只归混训冲突；支持在共享模型中分测整图和定位。

### [VLM-Eval](https://arxiv.org/pdf/2311.11865v1)

§3、§4.5 图 4 对 caption 的 precision/coverage 和 QA 的 correctness/match score 分别抽 200 份人评分反馈；混淆矩阵显示有一致也有偏差，match score 的证据为分档平均人分单调，不能推到单条一致。检索和动作类别另用基于文本相似的评价，没被这 200 份验证。只采用人机校准协议，不采纳驾驶部署主张。该文的 Shuailin Li 等单线性投影 baseline 和 [Bin Lin 等的 Video-LLaVA](https://arxiv.org/abs/2311.10122v1) 是不同作者与原件，不凭同名合并。

### [How To Train Your (Compressed) Large Language Model v2](https://arxiv.org/html/2305.14864v2)

同期 #821 是 Replacement。v1 已有截断初始化及无教师续训，且 v1 §4.1 从头训练的是待截断的全尺寸底座。v2 §6/Fig.5–6 增列 180M/610M 同尺寸小模型从头训练，分别以 20B 追加 token 和原预训练上限对照。大模型已备且增量给 20B 时，压缩支路优于同尺寸从头；将从头支路拉到原预训练规模则超过这条压缩支路的困惑度与零样本任务成绩。没有证明以完全相同总生命周期预算仍有这个排序。表 4 的 300M/1.1B 是两组不同 A100 数量，蒸馏墙钟只作组内比较，不冒充图 5 的从头训练收费。[Ch28 的压缩基线](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)已把 parent lineage、增量 token 与目标硬件 Gate 分开；本案是两个预算下胜负翻转的复核样例，不需新增机制。

### [Data Selection via Importance Resampling v3](https://arxiv.org/html/2302.03169v3)

v3 §4 在单个 96 核 CPU 节点上，从已解压 Pile 取 100M 文档约 4.5h，其中估权约 4.36h，解压和改用其他特征都不自动继承成本。v2 到 v3，相关数值与报告口径变化；v3 §6 图 3 是八种选择法在八个续训任务上的平均 F1 与相对随机选样的降 KL 的 Pearson 0.82，不应借 v2 的 0.89，也不把八个选择法的平均关系解作逐任务保证。选样用未标注任务训练输入做代理目标，部分专家语料是公开版本的近似。[Ch27](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)已分筛选代理与独立下游验收；本案数字仅绑定该代理和载荷，精确父版本见[定点核查](../_sources/daily-20231122/REVISIONS.md)。

### [Emergent Inabilities v2](https://arxiv.org/html/2305.14681v2)

v1 两个主反例，v2 改为八个 Pythia 尺寸（70M–12B）、8 个检查点（4B–300B 曝光 token）和预选的 Inverse Scaling Prize/TruthfulQA 多选任务。§3 的最小二乘对每个任务拟合标准化后的 log(参数)、log(tokens) 及交互；TruthfulQA-MC2 三项负向，另有四项趋势清晰，而 Redefine、Repetitive Algebra、Resisting Correction 仅是最大一个或两个模型的局部可能反例，不把 8 项都写成同强度统计发现。未随机抽一般任务，checkpoint 同轨迹不当独立实验，不能估计普遍退化频率。[Ch7 的联合外推](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推)已有验证 loss/正确选项 loss/实际任务准确率和范围分别验收，此次保留历史反例的证据层级。

### [Landmark Attention v2](https://arxiv.org/html/2305.16300v2)

[v1 §3.3](https://arxiv.org/html/2305.16300v1#S3.SS3)已提 FlashAttention 块对齐，但采用高层实现，把优化留待未来；附录 G 另已公开跨 token 共享所选历史块、地标驻留 GPU 与约 32K 的 CPU offload/passkey。v2 附录 F 将同一 chunk 共用历史块接入 FlashAttention/Triton，给出 LLaMA-7B 微调长度在该实现中由 512 到 2048 的可行性说明。新增图 7 改块长与 top-k，计处理 4,870 个非 landmark token 的耗时：固定 top-k 时，更长历史块减少地标计分，却可挤缩当前 chunk、增加串行 chunk 数；GPU、精度、服务并发未披露，不能当作通用吞吐或质量证据。[Ch22](../../../../books/part-02-model/22-long-context.md)已说明共享选择会改变实际可读集合，必须独立验质量与费用；此次仅留早期有界对照，不新增书稿或将结果归因给 dense FlashAttention 自身。

### [Multi Time Scale World Models v2](https://arxiv.org/html/2310.18534v2)

当窗 #975 为修订。精确 v1/v2 的 `neurips_2023.tex` 主体不变；在 v2 Appendix B.1 的 Case 1，仿射观测为 `r=H l+b+ε`，后验信息向量的观测项从误写的 `HᵀLr` 更正为 `HᵀL(r-b)`。后验精度仍为先验精度加 `HᵀLH`；当 `b=0` 写法相同，更正只影响带偏置的单观测推导。B.1 的观测集合主公式仍取零偏置；没有新模型、新训练或新消融的依据。[定点独立校准](../_sources/daily-20231122/CALIBRATION.md#新增版本与来源定点校准) 已核该推导和仅报告判断。

### [UFOGen v2](https://arxiv.org/html/2311.09257v2)

当窗 #1029 为修订。v1 §4.1 的公式已按预测的干净样本 `x_0=G(x_t,t)` 向前加噪到 `x_{t-1}`；紧随的一句话却写成条件 `x_t`。精确 v2 把该句改回 `x_0`，使原生成器公式、后续的共同正向加噪分布解释与文字一致；不同于前文的双条件反向后验。训练目标、比较表的内容与控制信号不变；把 Plug-in 改称 adapter 不等于新增部件。[定点独立校准](../_sources/daily-20231122/CALIBRATION.md#新增版本与来源定点校准) 已核条件修正，不视为首发或新增质量证据。

### [Claude 2.1 公告与模型卡增补](https://www.anthropic.com/news/claude-2-1)

[模型卡 PDF](https://assets.claude.com/5c49cc247484cecf107c699baf29250302e5da70.pdf) 原文 §4.2/Fig.8 的 1000 文档逐位置语言模型 loss 与增补 pp.15–16 的长文召回不是一个指标。增补明确并非新底座：2.0 训练 200K、初始产品 100K，2.1 开放完整 200K 并增强使用能力。约 30% 较少的错答和 3–4 倍更低的误判支持率只来自早期内部评估；硬件、精度、batch、并发、时延分布及可复核完整样本未披露。保留处理长度与召回/忠实度分测，不把 beta tool use 描述成已证明安全执行链。公告网页显示 Nov 21，`article:published_time` 与 JSON-LD 同为 `2023-11-21T00:00:00.000Z`，不把这类午夜字段作实际时刻。

### [SoRA](https://arxiv.org/html/2311.11696v1)

v1 §3.1 用稀疏门控训练 rank 坐标，训练后去掉零门所对应的成对方向。表 1–2 同初始 rank 8，LoRA 与 SoRA 各为 1.33M、0.91M 的论文计数，GLUE 均分 88.38、89.36，MNLI 两项仍轻微反退。最终支路大小不等实际峰值或总训练开销。11 月 8 日固定仓树已有作为实现入口的代码，README 还没有有效论文链接或该表；同期榜只据 v1 接受能复核的对照，不宣称代码或门控设计的首发时刻。不增加现有 Ch30 的取舍。

### [DocPedia](https://arxiv.org/html/2311.11810v1)

v1 §3 将视觉编码器输入换为频域；§5.3 表 4 在同 1,600 输出 token 中，RGB 1280 的 DocVQA/TextVQA 是 29.54/48.80，DCT 2560 为 47.08/60.18。但若同为 1280 输入，DCT 输出只有 400 token，分别降到 21.09/45.05。控制了一个轴就没有同时控制另一轴，预处理、编码 FLOPs 与成品内存还需要独立测量；只保来源于两类文字任务的分辨率/token 交叉比较。

### [System 2 Attention](https://arxiv.org/html/2311.11829v1)

v1 §§2.2、3.2、6 先从原 prompt 另生成去干扰版本，第二次生成使用改写后的输入，未改写 Transformer 的注意力算子。修改后的 TriviaQA 上，同 Llama-2-70B-chat 的原输入、改写、无干扰参考给出 62.8%、80.3%、82.0%；把原上下文再拼入改写版时变成 74.5%，只加去偏提示是 71.7%。两次生成不等单次等预算，改写也会丢失或编入事实；造问时有显式干扰，不作为一般长文可靠性或普遍速度证据。

### [oneDNN Graph Compiler v2](https://arxiv.org/pdf/2301.01333v2#page=10)

[v1](https://arxiv.org/pdf/2301.01333v1) 的 MLP/MHA 子图对照不回答整模型收益；v2 §VII/Fig. 9 在同 IPEX CPU 框架比较子图 offload 与 oneDNN 基础算子加后融合，BERT-Large/DLRM 的作者平均吞吐比为 1.12×/1.15×。INT8 的 128/32 batch 分别是两个模型，组内比分别 1.18×/1.21×，并非同负载连乘。旧厂商已经介绍其他 CPU 图融合结果，不复计机制；图 8 的 TVM 子图没有参加图 9 整模型对照。未测生成式解码或在线服务 SLO。

### [Energy-Based Diffusion v4](https://arxiv.org/src/2302.11552v4)

[v3](https://arxiv.org/src/2302.11552v3) 与 v4 的 `text/method.tex` 表明，两同维标准正态密度的乘积归一后对应协方差 `I/2`，而不是 v3 所写 `I`。这里相乘的是密度，不是随机变量相加。另将能量势 `f` 对应的对数密度梯度改为 `−∇f`，使符号与能量定义一致。只收两处数学纠错，不把配套文字变化当作新采样器、重新训练或新版质量实测。

### [TokenFlow v3](https://arxiv.org/html/2307.10373v3)

[v2 正文](https://arxiv.org/src/2307.10373v2)已有关键帧和传播机制，v3 §5.2 添加偏好及比较方法。以同表的 Rerender-a-Video 作对照，warp-error `1.8` 优于 TokenFlow 的 `3.0`（均为 `×10^-3`），但配对偏好中 71% 选 TokenFlow。§5.3 关闭编辑后的 PSNR/LPIPS 比较 25.32/0.14 对 25.74/0.13 是另外的重建任务，不作有文本指令的视频编辑质量。保留不同评价轴的反证，不声称同条件下全面胜出。

### [SAM-CLIP v2](https://arxiv.org/html/2310.15308v2)

[v1](https://arxiv.org/src/2310.15308v1)已有结合视觉预训练目标的机制；v2 §4.4/Table 5 才列 Pascal VOC 零样本分割，CLIP 单头 448px 为 60.6 mIoU，双头 1024px 为 66.0。没有同分辨率双头消融，差额不可独归双头。ImageNet/Places365 的 top-1 对照属另一分类协议，不可补为分割证据；双头额外读取与分辨率增加也不能免除运行费用复核。

### [Tulu 2 v2](https://arxiv.org/src/2311.10702v2)

与 [exact v1](https://arxiv.org/src/2311.10702v1) 直接比较两张源表，Zephyr-Beta 7B 的 GSM8K `14.5→28.0`、BBH `48.1→44.9`、AlpacaEval `85.8→86.3`；MT-Bench `7.35` 不动，平均输出长度却 `2333→2721`，Tulu 自己的行未变。一项升一项降，且源件未证重跑、解码差异或修订原因；只更正相应 baseline，不从表变化推 Tulu 训练升级或等输出长度比较。

### [Diffusion BC v3](https://arxiv.org/src/2302.13335v3)

[v2](https://arxiv.org/src/2302.13335v2) 本有单 Maze 归一化消融。v3 `table/maze_dataset_size.tex` 随示范数据份额改变比较：25% 时 DBC 71.2%、Diffusion Policy 72.7%，75% 时变为 93.1% 与 88.4%。新六任务消融在 Maze 上提高 0.7 个百分点，在 AntReach 上反降 0.9 个百分点；两个幅度均小于该组任一设置跨三种子标准差。只支持这批模拟条件的版本增量，不将两版 Maze 数字直接相减或推广到实物闭环。

### [PDP v3](https://arxiv.org/src/2305.11203v3)

与 [v2](https://arxiv.org/src/2305.11203v2) 对齐 `sections/ablation.tex` 的低幅值集合和后续阈值：v2 从负幅值直接取 TopK 的返回值，v3 改用正幅值 BottomK。即使索引相同，以幅值 1、2、3、4 分成两半时旧阈值为 1，新阈值为 2.5；后续 soft mask 不一定相同。QQP 表中 BERT-base、目标稀疏率 90% 的 acc/F1 另有小更正，没有证据将其归给这一伪代码，也没有验证实际实现先前采用旧式。

### [VL Adaptation Robustness v3](https://arxiv.org/src/2306.02080v3)

[v2 的既有表](https://arxiv.org/src/2306.02080v2) 已给 CLIP-BART/VQAv2 的 full 与 multiple adapters 对照。v3 `sections/5-Analysis.tex` 真正新增的是 `fig:corr-both`：固定 CLIP-BART 或 CLIP-T5，比较 full 和 single adapter，所选图文联合分布偏移可比单类偏移降得更多。附加自然域比较中全量更新在 CLIP-BART 较弱，在 CLIP-T5 却居第二。训练方式与评估条件不能折叠成一个“更稳”的排序，原件不证明任意偏移可相加或临床有效。

### [Text-to-SQL Benchmark v4](https://arxiv.org/src/2308.15363v4)

[v3](https://arxiv.org/src/2308.15363v3) 的 Vicuna-33B 在 Spider-dev 同样输入表示的 EX 43.7% 没变。v4 `tab:0shot_spider_ss` 加入 CodeLLaMA-34B，同一表示下达 68.5%，改为自然语言表示只有 40.3%。模型之间并未控制训练数据。附录新增的费率估算与 few-shot 结果也不是同负载测得的 SQL 服务延迟；只采用问法表示与模型之间可能有交互的离线证据。

### [Multiple-choice Calibration v2](https://arxiv.org/src/2310.11732v2)

[v1](https://arxiv.org/src/2310.11732v1) 已讨论格式和选项标记、零/少样本与 SFT 消融。v2 新增 `4-analysis.tex` 的 DPO 对比和 `table:synthetic-alignment`：Llama-1 7B 合成选择题，base 70.3%，SFT-Format 63.47%，DPO-Format 95.82%，DPO-Choice 100%。同版 MMLU 验证指向 DPO-Format 较能保持校准、DPO-Choice 更过度自信。合成准确率不是 MMLU 的 ECE，不用它概括开放式生成或 DPO 的总体稳定性。

### [Token-level LoRA v1](https://arxiv.org/html/2311.10847v1#S4)

§3.2 和 Table 1 在 Llama-2-7B 的四个 adapter 上以当前上下文重新赋权，比较每 1、2、3、4 token 更新，四任务均分是 36.7、48.3、38.3、36.6；两 token 档的 GSM8K/SQuAD 是 6.67/60.0，仍低于专用分支的 26.7/80.0。专用模型不是同池固定混合对照；抽题、只看首条完整回答和人工二元判断不能确定通用排序。刷新、执行和缓存的实际开销没有同条件测量，不从较少刷新推出净低延迟。

### [MultiLoRA v1](https://arxiv.org/pdf/2311.11501v1#page=6)

§3 的并行低秩分支不是运行时逐 token 路由。§4.2 Table 2 同 LLaMA-13B、同数据混合、表中可训练参数占比同为 2.9%，基线 rank 96 换成三个 rank 32，平均 77.2→78.5、MMLU 49.7→52.6，但 BoolQ 和 RTE 小幅退步。Table 1 的单任务也不保持一律优势。测试取各自总体最佳 checkpoint，MMLU 5-shot、SuperGLUE zero-shot；分支和初始化共同变化，不能从等参数比例推出等训练时间、因果分配或推理净省。

### [PCB v1](https://arxiv.org/pdf/2311.11178v1#page=5)

§4 用 CLIP ViT-B/32，八轮每轮选择与类别数相同的标注量，三次试验；Table 1 的七任务平均，Random 为 70.54，Coreset 为 65.53，加入 PCB(AS) 后为 70.17，虽有改善仍未超过随机；BADGE 则从 72.43 到 74.36。抽样时类别来自模型预测，类别覆盖统计才看标注真值；AS 额外使用类别描述，不能把增益全归于平衡。只建议同预算比较时保留随机对照与覆盖统计，不推广为任何任务的省标注规则。

## 5. 缺口与下一步

- 第二批 11 个入选与 #137 会议重复已[独立核](../_sources/daily-20231122/CALIBRATION.md#非作者复核十一项-new-与会议重复)，六具名修订及 Claude 2.1 均有局部回执，不重复审阅。本批作者[定点决定](../_sources/daily-20231122/DISCOVERY.md#具名第二批作者处置)：#43 入表；#32 是同量表的一致性，不是抗锚定或目标人群的效度；#274 有定位量化，但不量化自然语言伪概念，按领域内局部对照排除。交非作者回看 #43 实际落稿、两项排除和 #421 隔离条件，不将先前首筛回执当终核。
- **#421 外部保留：** [arXiv v1](https://arxiv.org/html/2311.11598v1) 上榜只证明 11-21 的 arXiv 事件。[当前 OpenReview PDF](https://openreview.net/pdf?id=qo17ZiVnH2#page=5) 已含同核心对照，但不能据此确认论坛当时已经公开；后发 ACL 版本也不能补早公开。只在取得可核的原 note 首次公开时间（含其公开可见性）与那时的对应正文，或能证明 arXiv v1 在本窗首次公开了具体实质差额的具名原件后，重开本家族；不进入候选，不用于 Books 或覆盖保证。
- [后批五个 New 的独立回执](../_sources/daily-20231122/CALIBRATION.md#新增-new-的必要证据与早期披露)和两批[相邻版对照](../_sources/daily-20231122/CALIBRATION.md#七条相邻版本的追加对照)已同步，待核实际稿；#798、#905 没有新的实质评测，见回执。#560 FinanceBench 已有窗前作者结果，#228 RoboEval 已有窗前演示及同题正文线索，两者不作首发。这里只保留能对齐具体表图的同期公开版本及原件差额，不依标题或索引日搬移候选。余下具名 New/Cross 按[主题清单](../_sources/daily-20231122/DISCOVERY.md#arxiv-原榜主题切片已查范围与剩余具名判断)继续，不重扫 1,045 全榜。
- 机构以 §2 的历史入口继续，真实不可恢复时写具体载荷及替代证据。第三方搜索/当前首页不能确证当日无原件。混元按用户要求继续暂停。
- #81/#376/#227 的确版实验已二次对数并补 §3–4，留下刷新粒度、参数比例、标注数量三种不同的配对。下一批是 #458/#148 与编译、生成、数学的具名阈值，以及完整落稿复核。
- Ch56 和 Ch30 已分别落实阶段间不对称与量化预算分账，两段均通过[实际写后复核](../_sources/daily-20231122/BOOKS-REVIEW.md)。余下主题与代表排除交独立核；书稿复核不代替 §6。

## 6. 复核

[独立首批校准](../_sources/daily-20231122/CALIBRATION.md) 已处理 9 个拟入或待定案和 4 个代表/风险排除；[定点补核](../_sources/daily-20231122/CALIBRATION.md#新增版本与来源定点校准) 完成 #975、#1029 正确性及 SVD、百度代表排除。未覆盖其他待办、所有来源与候选，待独立终核；作者未签署。
