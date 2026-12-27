# Daily Research — 2023-07-29

**规范：** V3
**窗口：** 2023-07-28 ～ 2023-07-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T14:26:22+08:00

## 1. 结论

已复算北京时间 07-28 的 CS/eess/stat 同期 `/new` 三榜，并补回 DeepMind/Google 官文中的 RT-2。10 个唯一家族（9 个新贡献、1 个重要修订）已通过整日独立复核；实际覆盖与外部保留见 §5–6。RT-2 在受控未见场景的改进是语义迁移证据，不等于开放环境或部署安全。Books 的 Skill-it! 单段已写 Ch27 并通过独立 POST；RT-2 的动作表示与评测边界在 Ch26 已有覆盖，不再写。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)按 UTC 查目标窗为 0，邻近 07-26 和 08-01 07:00Z；独立旧 Research 同期 CDX 无返回 | 受阻 | RSS 不代同期 Research，需作者当窗原件或历史目录 |
| SRC-ANTHROPIC | [Alignment 作者索引](https://alignment.anthropic.com/)实读 07-18 两篇及后邻 08-08；旧 Research 精确窗 CDX 空 | 受阻 | 子目录不代 Research；同期目录或具名当窗原件可重开 |
| SRC-GOOGLE-AI | [Google Research 七月页面](https://research.google/blog/2023/07/)9 项、试第二页同正文；另核 [DeepMind 技术官文](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)初发元字段 07-28 00:00Z 和 [Google 官文](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model/) 09:00Z，同窗 RT-2 已收一次 | 受阻 | 两篇已检查；同期机构研究目录仍不可枚举，不据此断言无遗漏。见[具名回执](../_sources/daily-20230729/RT2_AUTHOR.md) |
| SRC-META-AI | [Newsroom UTC 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-27T16:00:00&before=2023-07-28T16:00:00&per_page=100&_fields=link,date_gmt,title)空；早期 Llama 2 FAIR 原件在窗外；旧 FAIR 目录精确窗 CDX 空 | 受阻 | 不以空新闻代 FAIR；同期 FAIR 书目或具名当窗原件可重开 |
| SRC-QWEN | 精确窗 CDX 空；作者回顾的 Qwen-7B 首次开放是后续 | 受阻 | 后续里程碑不界定早期产品研究；同期目录或具名原件可重开 |
| SRC-DEEPSEEK | 精确窗 CDX 空；DeepSeek-LLM 作者仓是后续发行线 | 受阻 | 当窗具名作者原件或同期目录可重开 |
| SRC-MOONSHOT | 精确窗 CDX 空；Kimi 现行 Blog 可读但无当窗可枚举档 | 受阻 | 当窗具名作者原件或同期目录可重开 |
| SRC-TENCENT-HUNYUAN | 依用户指令暂停，未访问 | 受阻 | 只在用户解除暂停后重开 |
| SRC-ZAI | ChatGLM2 主线实回一项，北京 07-27 19:42:47，窗外且无下一页 | 受阻 | 单仓不代研究目录；具名同窗官方原件、release 或同期目录可重开 |
| SRC-BYTEDANCE-SEED | 作者英语 2023 论文与博客 API 分别 11/0 条，均末页，无目标窗内容 | 受阻 | 回填末端不证明历史全量；具名作者稿或同期可枚举档可重开 |
| SRC-BAIDU-ERNIE | 技术博客精确窗 CDX 空；ERNIE `develop` 实回空且无下一页 | 受阻 | 单分支不代研究目录；具名同窗原件、release 或同期目录可重开 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开放 MiMo 推理模型为 2025 年 4 月 | 不适用 | 仅注册 MiMo 线，不代小米所有研究 |
| SRC-MINIMAX | 当前 Blog 可读，精确窗 CDX 空；历史公司披露仅列月份的产品信息 | 受阻 | 具名同窗作者技术原件或同期可枚举研究目录可重开 |
| SRC-ARXIV | [三份官方原榜](../_sources/daily-20230729/DISCOVERY.md#原始榜和实际筛选范围)：CS 273/48/169、eess 31/24/13、stat 10/8/19；DataCite 721 单页，主题集仅一项额外且范围排除；[本日主题与精确修订](../_sources/daily-20230729/FOLLOW_ON.md)按家族计 | 已检查 | 限恢复的实际榜、主题投影和具名线索；不主张逐槽全文覆盖 |

机构入口、实际末页和定点重开条件详见[机构来源停止点](../_sources/daily-20230729/SOURCE_STOPS.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Skill-it! v1](https://arxiv.org/pdf/2307.14430v1) | 2023-07-28 | 将目标验证损失与技能关系结合，为其他数据池重新分配训练预算；2 + 2 + 2 = 6 | 深入完成 | 整合：[Ch27](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子) `TRAIN-DATA` 单段，独立 POST 通过 |
| [Pre-training ViTs with Very Limited Synthesized Images v1](https://arxiv.org/pdf/2307.14710v1) | 2023-07-28 | 分开每类原型数及训练增强，检验资源受限预训练的真实边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定几何合成先验和下游微调，不保证通用视觉效果 |
| [PanGu-Coder2 v1](https://arxiv.org/pdf/2307.14936v1) | 2023-07-28 | 用整组响应的排序反馈调普通代码模型，需分开测试口径与混杂；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定训练组合和普通代码基准，不定部署安全或排序纯增益 |
| [Incrementally-Computable Neural Networks v1](https://arxiv.org/pdf/2307.14988v1) | 2023-07-28 | 用离散中间状态决定编辑后何处重算，而不是只降低单次前向的权重精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受训中间码与 Ch45 的精确缓存修复不是同一路径，本次无运行证据替代现有合同 |
| [TEDi v1](https://arxiv.org/pdf/2307.15042v1) | 2023-07-28 | 把噪声进度分摊到不同帧，滚动缓冲分开提交与延续；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆) `MULTIMODAL-GENERATIVE-PARADIGMS` 的滚动去噪、提交及有限上下文边界 |
| [RaPSG v1](https://arxiv.org/pdf/2307.14750v1) | 2023-07-28 | 把检索局部区域描述、组织伪句和训练图像描述器分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标标注与外部标注的受限比较 |
| [SuperCLUE v1](https://arxiv.org/pdf/2307.15020v1) | 2023-07-28 | 只收早榜之外的同题干格式对照及 CArena 拟合，不重记榜首发；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模型群的拟合相关而非样本外验证 |
| [Regularized Mask Tuning v1](https://arxiv.org/pdf/2307.15049v1) | 2023-07-28 | 冻结主干、训练正则化的离散参数选择并报告不同粒度反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结 CLIP 的对照，不推部署成本或跨域保真 |
| [In-Context RALM v2](https://arxiv.org/pdf/2302.00083v2) | 2023-07-28 | 重要修订：v2 增加冻结模型加检索上下文的开放问答对照；不重复评分 | 深入完成 | 仅报告：新增比较不改变原检索机制 |
| [RT-2 技术披露（Google DeepMind）](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/) | 2023-07-28 | 用预训练 VLM 的 token 接口承载离散动作，将网页视觉语言任务与机器人示教共同微调；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy) `MULTIMODAL-EMBODIED-VLA`，不重复写 |

## 4. 证据与知识整合

### [Skill-it! v1](https://arxiv.org/pdf/2307.14430v1)

CS New #32。§3.3/Algorithm 1 用目标验证损失与技能关系重设采样。§4.3/Fig. 7 的 RedPajama 3B 模型续训另采用 `T = 1` 静态图配比：追加 1B token 的评价高于按源均匀采样追加 3B 的点，不证明周期调整有效，也不是同墙钟比较。技能图、任务切片、试训和验证开销仍是条件。

Books：已整合到 [Ch27「一个三域配比小例子」](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子)的 `SF-2023-ARXIV-2307-14430` 段，接在抽样单位与 loss 分母之后、Data Mixing Laws 外推之前。[独立 POST](../_sources/daily-20230729/BOOKS_POST_INDEPENDENT.md)实读新增段和完整两邻通过。

### [Pre-training ViTs with Very Limited Synthesized Images v1](https://arxiv.org/pdf/2307.14710v1)

CS New #137。§§3–4 用公式形状做有限类别原型，把实例变异更多交给增强，不是说训练只看一次每个样本。Table 2 21k 类、ViT-T 的 2D-OFDB 与完整 ImageNet-21k，后于 ImageNet-1k 微调为 73.8 对 74.1；ViT-B 相反，82.2 对 81.8。ViT-B 的 1088/3657 GPUh 同为 300k 步、batch 却为 1024/8192；不同图像来源、架构、批量和类别重合不能混成样本量的纯因果。

### [PanGu-Coder2 v1](https://arxiv.org/pdf/2307.14936v1)

CS New #225。§3 的排序反馈用测试/教师信息给多个普通代码回答排序，训练时不只回归一个绝对分。HumanEval Table 2 在 n=200 的采样设置中报 pass@1 61.64，Table 3 贪心为 62.20，摘要的 62.20 不可挪到采样比较。模型、数据、有无反馈并非总被逐一隔离，不把通过率当安全、健壮性或排序目标的普适增益。

### [Incrementally-Computable Neural Networks v1](https://arxiv.org/pdf/2307.14988v1)

CS New #239／stat 全页 #18 同家族。§3 用向量量化令一些编辑后中间码保持不变，再复用对应计算；不能把变化局部性假定为任意文本编辑或层都成立。Table 1 IMDB accuracy：OPT-125M 94.4，VQ-OPT h=2/h=4 为 90.3/91.6；Table 2 的 500 个 Wiki 编辑切片倍率是算术操作量比，未验 kernel 墙钟或全链缓存管理成本。

Books：Ch45 已将受编辑影响的重算、优先级与精度分开。受训离散码配分类和编辑算术代理只能作为另一路径留在报告，不改精确缓存修复的合同。

### [TEDi v1](https://arxiv.org/pdf/2307.15042v1)

CS New #260。§3/Fig. 3 将相邻动作帧置于不同噪声进度，出队端成熟后提交，新噪声进尾端继续滚动。Table 1 的人感知选择为 55 名受访者；本法、MDM、ACRNN、MVAE 的多样性票为 34/12/8/1，质量 33/17/5，不含 MVAE。§5 明确从纯噪声到干净帧仍要完成去噪链；不从序列可连续延长推出任意长度一致性、部署实时、声音/视频表现或物理动作可执行性。

Books：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆)已分开跨帧去噪时钟、成熟端提交、尾端补噪声，并保留有限窗口的长程边界，无须再写同一机制。

### [RaPSG v1](https://arxiv.org/pdf/2307.14750v1)

CS New #156。§III 从相关图像的区域描述组织伪句，再用伪句训练描述器；Visual Genome 提供外部区域描述，不是全程没有人工标注。Table VIII 为半监督 MSCOCO：先用 99% 无目标 caption 的图像训练，再用 1% 有标注图像微调，取三次不同标注抽样的均值。CIDEr 93.4（DIFNet+RaPSG）对 84.5（P3）是跨方法比较；同家族 DIFNet 从 81.3 到 93.4 也只说明整个组合的收益，不能单归因于检索或并入 Table I 的 zero-shot。

### [SuperCLUE v1](https://arxiv.org/pdf/2307.15020v1)

CS New #251。07-25 官方榜和 07-14 Open 子仓已在窗前；只收[上述早源未见的对照](../_sources/daily-20230729/FOLLOW_ON.md#后批拟纳入)。Fig. 3 演示把同一个开放题干转为封闭题；Table 4 同一模型群上，拟合后的 CLOSE+OPEN MULTIPLE 与 CArena 的 Pearson 为 0.9397，CLOSE 单独为 0.7950。仅报告题型对照及其拟合限制，不把拟合值当样本外准确率或 GPT-4 裁判普适证据。

### [Regularized Mask Tuning v1](https://arxiv.org/pdf/2307.15049v1)

CS New #263。§3 不做主干权重的常规全量更新，而学习有梯度正则的离散参数选择。Table 4 在 11 数据集的 16-shot 设置中，R-AMT/R-PMT 的均值均 83.96，`Storage Space` 分别为 6.7M/19M（保留原表单位）；DTD 为 58.47/60.30，并非各任务都持平。Appendix D 说明 R-AMT 的二值 mask 按每元素 1 bit、8 bits 打包成一字节。表列是存储占用，不是可训练参数量、训练状态大小或运行时开销。

### [In-Context RALM v2](https://arxiv.org/pdf/2302.00083v2)

CS Replace #387。[v1](https://arxiv.org/pdf/2302.00083v1) §3/Formulation 和 Fig. 5 已用检索文本作冻结 LM 前缀并改变 stride 比较困惑度；其讨论提到问答，未在 Natural Questions/TriviaQA 做这项对照。v2 §7/App. C 在 closed-book 原提示上加检索文档，同尺寸模型读不同上下文；Fig. 8 是开发集的 0–4 文档敏感性，部分设置一份已获大半增益，不说明越多越好。Table 4 是测试集零样本 EM，open 固定 DPR top-2：LLaMA-7B 在 Natural Questions 的 closed/open EM 为 10.3/28.0、TriviaQA 为 47.5/56.0。仅报告新问答测试，不与困惑度或 reranker 对照合并，不从该配置推广任意检索器、领域或成本。

### [RT-2 技术披露（Google DeepMind）](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)

收北京 07-28 的官文披露，不收窗外 arXiv 事件。RT-1 已给出离散动作和机器人示教；RT-2 将离散动作写成 VLM 可输出的 token 序列，在网页视觉语言任务和带动作的机器人示教上共同微调。两官文报告超过 6,000 次机器人试验；已见任务表现与 RT-1 大致相当，所测未见物体、背景或环境的汇总成功率从 32% 到 62%。这一差额不隔离动作编码、骨干预训练和共同微调各自的作用，不证明不需要机器人示教、跨本体泛化、部署实时或安全。[具名回执](../_sources/daily-20230729/RT2_AUTHOR.md)区分官文元日期、v1 提交和窗外 08-01 官方榜的实际第 34 项。

Books：[Ch26 的 VLA policy](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy)已经覆盖视觉语言动作共训与离散动作接口，[Evaluation ladder](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#evaluation-ladder)要求按训练支持、试验人口和闭环证据分开验收。这次官文补的是实际历史对照，不改章。

## 5. 缺口与下一步

本窗终态保留项如下，不用于正面证据、Books 或无遗漏断言：

- §2 的机构目录缺口见[各来源实取范围与恢复条件](../_sources/daily-20230729/SOURCE_STOPS.md)。可读的博客、回填 API、代码分支及已取具名原件不替代同期技术目录；只在取得可按北京 07-28 裁日的同期官方索引或有日期的具名作者原件时，定点重开对应来源。已核的 RT-2 官文不在缺口内。
- `SRC-TENCENT-HUNYUAN` 按指令暂停，未访问；仅在用户明确解除暂停后重开该来源。

## 6. 复核

复核者：主线程，非报告及对应书稿作者。
结论：通过

[整日独立回执](../_sources/daily-20230729/DAY_INDEPENDENT.md)复算三份官方原榜及副榜去重，回读 10 个家族、RT-2 窗内官文与窗外 arXiv 的区分、具名修订排除和分层抽检，并核各来源实际停点、Books 处置和 Skill-it! 实写段的独立 POST。保留 §5 的外部缺口，不以抽检或校验器代全量审阅。单篇 V3 结构与一致性校验通过。
