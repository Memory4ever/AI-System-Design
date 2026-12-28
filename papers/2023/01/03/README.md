# Daily Research — 2023-01-03

**规范：** V3
**窗口：** 2023-01-02 ～ 2023-01-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:45:38+08:00

## 1. 结论

同一模型在两套视频检索任务上，打乱帧顺序后平均召回分别下降 22.8 和 0.8 个点。只看总分，难以分辨模型用了时间顺序，还是靠静态物体完成了任务。重排实验也需明确对照：BagFormer 快过全交互，没快过全局向量。

公告宽表 516 条，按主题及标题补检后审完 10 个家族（重要修订 1、标准 9）。本次增量限于局部对照或有前提的解释，均仅报告，未改 Books。上下文长度探针已有窗前公开稿，归属依据和机构限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [发现与筛选](../_sources/daily-20230103/DISCOVERY.md)：1–516 完整公告，十二类主题和标题补查 | 已检查 | 限清单主题 |
| SRC-OPENREVIEW | [早稿与公开讨论](../_sources/daily-20230103/DISCOVERY.md)：#5、131、160、320；另核 #274 的 ARR 论坛公开字段和原稿，见 §5 | 已检查 | 仅用于辨别早稿与增量 |
| 表外：[SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4314839) | #142 的 Posted 日期 | 已检查 | 仅作早稿归属 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Hungry Hungry Hippos: Towards Language Modeling with State Space Models](https://arxiv.org/pdf/2212.14052v1) | 2023-01-02 | 重要修订：混合状态模型从小规模验证扩大到 1.3B，需分开判断质量与生成成本；不重复评分 | 深入完成 | 仅报告：扩展了验证规模，未隔离架构收益 |
| [Local Learning on Transformers via Feature Reconstruction](https://arxiv.org/pdf/2212.14215v1) | 2023-01-02 | 切断跨模块反传后，重建模块输入可降低局部解码开销，但拆分更细会损害分类；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部目标改变，不是等价省存储 |
| [BagFormer: Better Cross-Modal Retrieval via bag-wise interaction](https://arxiv.org/pdf/2212.14322v1) | 2023-01-02 | 双塔文本按词袋聚合后再与图块匹配，需分别核验检索方向和重排成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：中文图文重排限定 |
| [HiTeA: Hierarchical Temporal-Aware Video-Language Pre-training](https://arxiv.org/pdf/2212.14546v1) | 2023-01-02 | 分开检验视频任务增益与对帧顺序的敏感性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合扰动不能单独给数据集定性 |
| [MAUVE Scores for Generative Models: Theory and Practice](https://arxiv.org/pdf/2212.14578v1) | 2023-01-02 | 量化、近邻、分类器与高斯估计的整体排序接近，但不一定选出一样的采样参数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定生成集上的估计器差异 |
| [Exploring Transformer Backbones for Image Diffusion Models](https://arxiv.org/pdf/2212.14678v1) | 2023-01-02 | 潜扩散去噪器能否直接用 Transformer 处理图块与类别条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：类条件实验未验证文本融合 |
| [Dream3D: Zero-Shot Text-to-3D Synthesis Using 3D Shape Prior and Text-to-Image Diffusion Models](https://arxiv.org/pdf/2212.14704v1) | 2023-01-02 | 仅靠渲染相似度约束几何不足，可先初始化形状再优化完整提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：先验依赖形状库且评价与指导相关 |
| [Batchless Normalization: How to Normalize Activations with just one Instance in Memory](https://arxiv.org/pdf/2212.14729v1) | 2023-01-02 | 把归一化统计量改成可训练参数，使小批量不再依赖同批样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：与逐 token 归一化的基线不同 |
| [On the Interpretability of Attention Networks](https://arxiv.org/pdf/2212.14776v1) | 2023-01-02 | 预测对不代表定位对，可用已知前景位置分开测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：前景可标注的选择性依赖任务 |
| [An Analysis of Attention via the Lens of Exchangeability and Latent Variable Models](https://arxiv.org/pdf/2212.14852v1) | 2023-01-02 | 用条件均值解释注意力读出时需要明确归一化与收敛条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特殊统计模型的极限解释 |

## 4. 证据与知识整合

### [Hungry Hungry Hippos: Towards Language Modeling with State Space Models](https://arxiv.org/pdf/2212.14052v1)

[ICLR 早稿](https://openreview.net/references/pdf?id=dwq94EHFo) §3–5 已用移位状态保存较早的 key，结合当前 value 与对角状态，再以 query 读出；块内 FFT 和跨块状态传递也已出现。早稿的 1.3B 行是 GPT-Neo 对照。本窗 arXiv v1 §5.1、附录 E.4 增加混合 H3 1.3B，在 Pile 上训练 400B tokens，批量 512、长度 2048。表 4 同 GPT-2 tokenizer 下，Pile PPL 为 6.0，对照公开 GPT-Neo 1.3B 为 6.2；但表 6 三样本 SuperGLUE 按备选项 logit 排序，CB、BoolQ 均落后。共享语料名不保证训练预算与优化相同，不能把差距全归于状态结构。

表 7 的生成吞吐只测 125M、A100、批量 4、生成长度 1024，不能移植到 1.3B。显式注意力层仍要维护历史；[MODEL-LONG-CONTEXT](../../../../books/part-02-model/22-long-context.md) 已区分混合模型的两种状态成本。本次增量不改变如何分配显式层，也没有实测大模型服务边界，不改书。

### [Local Learning on Transformers via Feature Reconstruction](https://arxiv.org/pdf/2212.14215v1)

v1 §3、§4.2–4.3：训练时各模块加局部对比和重建目标，推理去掉辅助头。表 2 的 ImageNet 预训练 Swin-Tiny 微调 50 轮、224² 输入、batch 140，四张 TITAN RTX 或三张 Quadro RTX 8000，按 PyTorch 峰值分配量计。四段反卷积解码下，用特征替代整图重建，InfoPro 的 9204 MB 降至 8086 MB；CIFAR-100 top-1 为 79.93% 与 80.08%，都低于端到端的 88.99%。改用线性解码时两种重建的内存几乎相同，表 4 还显示对比损失本身有贡献。不能把拆段的全部收益算给重建目标，或当成保持原梯度的激活重算。精度格式及各行硬件对应关系 Not Disclosed，非在线服务。

### [BagFormer: Better Cross-Modal Retrieval via bag-wise interaction](https://arxiv.org/pdf/2212.14322v1)

v1 §3 式 5 在编码后把相关 token 向量相加，每个图块选相似度最大的袋再取均值。表 2，MUGE 微调后图搜文 R@1 从保留后交互但去掉聚袋的 11.34 升至 41.23，反向仅从 47.20 到 52.41；表 3 后聚袋相对前聚袋的优势也更小。§4.5、表 4 在 T4-16G 上给每条查询重排 64 项，袋交互 40.57 ms，比全交互 840.80 ms 快，但没有快过只比全局向量的 40.41 ms。27.03/1.26 约 21.45，与正文的吞吐倍数不符。序列长度、精度、并发、batch 和 SLO 为 Not Disclosed。候选召回和多向量索引成本未计，不据此决定线上检索拓扑。

### [HiTeA: Hierarchical Temporal-Aware Video-Language Pre-training](https://arxiv.org/pdf/2212.14546v1)

v1 图 2、表 4：完整与截短视频两种视图分别提供时刻对齐和跨时段关系监督；同时加两项目标后 SSv2 Template 检索平均召回由 93.5 到 95.2。更重要的是表 7–8：同一模型推理时打乱帧，SSv2 Template 平均召回从 95.2 降至 72.4，ActivityNet Caption 仅从 67.6 到 66.8；NExT-QA Hard 准确率由 47.1 到 45.6，表 8 的差值栏写 0.5，与两列相减不一致。扰动额外需要一次推理，测的是模型和样本组合对次序的依赖；小变化也可能是模型没学会使用顺序，并不证明任务不需要时序，更不能推出因果推理。

### [MAUVE Scores for Generative Models: Theory and Practice](https://arxiv.org/pdf/2212.14578v1)

v1 第 6 页 Previous Papers 区分了早期面积指标与统计误差理论；这里审的是本稿新增三种估计与并排实验。§4、§7.3、图 9 附近及表 8 比较真实和生成文本分布相对混合分布的双向偏差。GPT-2 网页文本实验中，不同估计与默认向量量化的秩相关高，但近邻和分类器未分辨核采样 p=0.90 与 0.95 的偏好。高斯近似对 PCA 维数敏感；量化平滑即使不改排序也会改绝对值。保留表示、样本和估计配置再比较局部排序，不能据此把某个 p 设成通用最优，或把分布接近当作单条答案正确。

### [Exploring Transformer Backbones for Image Diffusion Models](https://arxiv.org/pdf/2212.14678v1)

v1 §3–5、表 1–2：冻结 VQGAN，将潜变量分块，加位置与时间信息并拼入类别 token。ImageNet 两个自训 LDM-8 各 150 GPU 日，以 5 万张生成图算 FID。310M Transformer 不使用／使用无分类器引导时分别为 20.6/14.1，395M UNet 为 19.1/13.1。说明在该预算下可以替换骨干，未得到等价精度或更低运行成本的证据；表中引用的更长训练结果不能直接横比。标签 token 不等于长文本，未据此改变图文条件交互的通用选择。

### [Dream3D: Zero-Shot Text-to-3D Synthesis Using 3D Shape Prior and Text-to-Image Diffusion Models](https://arxiv.org/pdf/2212.14704v1)

v1 §3、§4.3、图 6 与表 1：先由渲染风格图像得到形状，初始化辐射场并添加形状保留损失；基于完整提示优化时，去掉保留损失的长椅样例出现变形。同提示去掉首阶段，ViT-B/32 的 CLIP R-Precision 从 85.29 降至 75.47。优化和评价都依赖 CLIP 家族，未独立测几何正确性；图 6 也不是多样本消融。额外生成、风格适配和每个场景的优化均有成本，§5 指出形状生成器可能覆盖不了提示。只支持这种初始化路径的可行性。

### [Batchless Normalization: How to Normalize Activations with just one Instance in Memory](https://arxiv.org/pdf/2212.14729v1)

v1 §2、§3.1、表 1 与 §4 以额外高斯负对数似然学习均值和尺度。二维三类螺旋点实验固定 AMSGrad 学习率 0.01，100 次均值下单样本时比不归一化的验证损失低；增大批量后 batch renormalization 追近。代价是初始化和额外参数优化，简单任务未给大模型峰值显存或梯度等价性。原本不跨样本取统计量的 LayerNorm 不受同一约束。

### [On the Interpretability of Attention Networks](https://arxiv.org/pdf/2212.14776v1)

v1 §3–6、表 2 把 CIFAR-SDC 拼图的分类与最高权重是否落在真正前景（FT）拆开。零层加权时 softmax 准确率 95.04%、FT 79.77%，Sparsemax 为 95.8%、91.43%；换到第六层，Sparsemax 的 FT 反低于 softmax。评价需要额外位置真值，稀疏并不保证解释忠实；这里并未直接验证语言模型每一头的因果作用。[PMLR 卷页](https://proceedings.mlr.press/v189/pandey23a.html)列 2023，[卷仓历史](https://github.com/mlresearch/v189/commits/gh-pages/)可追溯至 2023 年 4 月，会议年份本身不是更早正文证据。

### [An Analysis of Attention via the Lens of Exchangeability and Latent Variable Models](https://arxiv.org/pdf/2212.14852v1)

v1 §4.1–4.2、命题 4.1–4.2 与图 5：在单位球面，点积指数和径向基核只差公共因子，归一化读出可以联系到核条件密度的均值。前一命题对同一样本内独立同分布的 token 讨论条件均值嵌入，后一命题要求条件密度估计一致收敛才得到随长度趋于无穷的比例极限。用此解释潜变量推断还依赖论文的生成模型，不能从加过位置编码直接推出任意因果序列满足这些前提。序列变长仍增加读出成本；不是有限上下文误差或服务收益保证。

## 5. 缺口与下一步

本窗无待执行事项。

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外早稿（#274）：[ARR 2022 年 10 月第 84 号投稿的论坛存档](https://web.archive.org/web/20250216141342id_/https://openreview.net/forum?id=jAV54R6Vbx)中，`forumNote.id=jAV54R6Vbx`，`readers=["everyone"]`，[公开字段 odate](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public.md) 为 `1665948217881`，对应北京时间 2022-10-17。该投稿在本窗前已可公开读取。存档另有 2023-05-06 的修改记录，公开日不能证明每一版的逐字内容。

存档指向的[匿名稿](https://openreview.net/pdf/93df5fd72b34c63d79a30fab0768a2371f9c8f32.pdf)与 [2212.14815v1](https://arxiv.org/pdf/2212.14815v1) 同题。两稿式 (6) 均用增加一个上下文词元前后的 KL 散度差衡量预测变化，§3 均在 English LinES 的 8 篇文档上比较三个模型。未见本窗新增实质修订，不重复计入候选或 Books。若补原窗口，先核是否存在早于该论坛记录的公开正文。

窗外线索：早于本窗的 ICLR 投稿、SSRN 稿见发现记录，不在此补审；未确认精确首日的先核日期再回原窗。

## 6. 复核

复核者：主协调者（独立于 jan_a）

结论：通过

核三栏标题与主题筛选、全部 10 项的证据判断、版本与仅报告边界。定点回读 H3 规模对照、BagFormer 表 4 和 HiTeA 表 7–8，保留原表算术不一致；核撤回 #386/490、恢复 #413、算量更正 #477、早稿与 #274 的保留理由。抽查 #1、50、131、160、248、262 等，未重审全部宽线索，无写书项。 V3 单份校验通过。

补核（2026-12-27T22:37:53+08:00）：early_audit 复算 #274 的论坛公开日，并对照两稿式 (6)、语料与模型。原先保留的可见性疑点已解除，10 项候选与 Books 处置不变。独立复核和 V3 校验通过。
