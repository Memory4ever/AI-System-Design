# Daily Research — 2023-03-23

**规范：** V3
**窗口：** 2023-03-22 ～ 2023-03-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:42:04+08:00

## 1. 结论

本窗纳入 19 个唯一家族：13 个 v1 公告完成标准审阅，6 个重要修订完成受影响内容的深入审阅，日级独立复核通过。590 是原榜条目数，不是逐篇审阅数。

三条值得对照的接口：可以让模型通过文本调用已有视觉能力，也可以把视觉表示注入冻结的语言主干；二者的感知保真、训练成本和端到端评价不能混算。合成数据同时生成标签，仍要用真实任务分开测标签噪声和域偏移。量化则要区分 PTQ 重构块变大与 QAT 训练步减少开销，不能混成一种低比特加速。

DeBERTaV3 的共享读与梯度写权已窄整合至 Ch28，实际改动经独立写后复核；其余处置见 §3、§4。机构目录限制不用于正面证据或覆盖保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research 原页](https://web.archive.org/web/20230322150954/https://openai.com/research)可见专题；[官方 RSS](https://openai.com/news/rss.xml) 1492 项以有效 pubDate 裁窗为 0 | 已检查 | RSS 与专题仅代表可见范围 |
| SRC-ANTHROPIC | [Research 近邻原件](https://web.archive.org/web/20230322211146id_/https://www.anthropic.com/research)捕获落北京 03-23；具名 [Claude](https://www.anthropic.com/news/introducing-claude)原发 03-14 | 受阻 | 不把边界快照当同期完整日期目录 |
| SRC-GOOGLE-AI | [Google 同月 Blog](https://research.google/blog/2023/03)的可见月份日标无 03-22；当窗 [Pubs 原件](https://web.archive.org/web/20230322153631id_/https://research.google/pubs/)与目录载荷实取，2023 年标签 128 条，仅相关主题去重；[DeepMind 近邻 Research](https://web.archive.org/web/20230319201853id_/https://www.deepmind.com/research) | 受阻 | Pubs 无日级字段；DeepMind 无可核的同期完整出版日期目录 |
| SRC-META-AI | Newsroom 同窗 API 空数组；[FAIR 最近题录](https://web.archive.org/web/20230323044146id_/https://ai.facebook.com/research/)在北京次日，见[记录](../_sources/daily-20230323/DISCOVERY.md#机构源可见切片及恢复限制) | 受阻 | 公共新闻不替 FAIR 论文源 |
| SRC-QWEN | [通义千问原始发布](https://home.alibabagroup.com/en-US/document-1582482069362049024) 2023-04-11，限定具名产品路线 | 不适用 | 不外推阿里其他团队 |
| SRC-DEEPSEEK | [官网精确入口可用性](https://archive.org/wayback/available?url=www.deepseek.com%2F&timestamp=20230322080000)未回同期目录 | 受阻 | 后建仓不证明更早官网不存在 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)组织于 2023 年 4 月成立 | 不适用 | 仅 Moonshot/Kimi 路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未访问入口或索引 | 受阻 | 仅用户解除暂停才重开 |
| SRC-ZAI | [ChatGLM-6B 主支图](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-21T16:00:00Z&until=2023-03-22T15:59:59Z&per_page=100) 4 条；核流式演示改动，仅接入既有 API | 受阻 | 主支和现页不能恢复同期 Research 目录 |
| SRC-BYTEDANCE-SEED | [2023 官方年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类各一页 0，均无下一页 | 已检查 | 当前入口可见回填，不外推其他语言、地区、历史或其他团队 |
| SRC-BAIDU-ERNIE | [旧 ERNIE 仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-21T16:00:00Z&until=2023-03-22T15:59:59Z&per_page=100)当窗图节点 0；技术博客近邻缓存为 2025 年 | 受阻 | 缺同期文心技术目录或具名原发 |
| SRC-XIAOMI-MIMO | [MiMo 官仓](https://github.com/XiaomiMiMo/MiMo)为 2025 年项目路线 | 不适用 | 不外推小米其他研究 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)精确地址的可用近邻均为 2026 | 受阻 | 缺同期可日期化的研究目录 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20230322013104id_/https://arxiv.org/list/cs/new)页头明确 announced Wed, 22 Mar 23；New 1–316/Cross 317–375/Replace 376–590，同页全部段，主题有界去重 | 已检查 | 不宣称全学科覆盖；精确版、排除和修订见[发现记录](../_sources/daily-20230323/DISCOVERY.md) |
| 补检：[DataCite](https://api.datacite.org/dois) | 窗内 arxiv.content 登记 1–3 页，共 749 个唯一 DOI；按主题同原榜比对 | 已检查 | 只补 v1 日期与发现，不能代替 Replace |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MM-REACT v1](https://arxiv.org/pdf/2303.11381v1) | 2023-03-22 | 将视觉专家产出经文件和坐标的文本契约传给既有 LLM；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Text2Tex v1](https://arxiv.org/pdf/2303.11396v1) | 2023-03-22 | 表面 texel 状态决定逐视图的生成与更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [eP-ALM v1](https://arxiv.org/pdf/2303.11403v1) | 2023-03-22 | 单一共享映射注入不同深度的感知摘要，主干冻结；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LayoutDiffusion v1](https://arxiv.org/pdf/2303.11589v1) | 2023-03-22 | 离散布局噪声核同时尊重 token 合法类型和坐标近邻；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DiffuMask v1](https://arxiv.org/pdf/2303.11681v1) | 2023-03-22 | 从合成过程读出伪掩码，定量分离标签噪声和域偏移；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Multi-modal Prompting v1](https://arxiv.org/pdf/2303.11732v1) | 2023-03-22 | 分离类别无关时序提案与描述驱动的低样本分类；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PTQ 模块震荡 v1](https://arxiv.org/pdf/2303.11906v1) | 2023-03-22 | 用相邻模块容量差选择局部联合重构，而非所有块独立；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CompoDiff v1](https://arxiv.org/pdf/2303.11916v1) | 2023-03-22 | 复合查询学习后仍在固定 CLIP 目标空间做近邻检索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [查询侧适配和索引边界](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容) |
| [3D-CLFusion v1](https://arxiv.org/pdf/2303.11938v1) | 2023-03-22 | 将在线 per-prompt 优化移到视角一致潜码先验训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ViC-MAE v1](https://arxiv.org/pdf/2303.12001v1) | 2023-03-22 | 从重建局部特征池化出跨帧对比表示，实测目标选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [T-Dex v1](https://arxiv.org/pdf/2303.12076v1) | 2023-03-22 | 将触觉预训练与少量演示上的非参数策略分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-WORLD-MODELS` [独立触觉与直接策略分支](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉不可观测的接触状态需要独立-sensor-provenance) |
| [InDI v1](https://arxiv.org/pdf/2303.11435v1) | 2023-03-22 | 从退化观测而非纯噪声启动，学习配对数据上的短步逆过程；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [恢复目标身份](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#恢复与编辑先要区分目标身份) |
| [Universal Smoothed Score Functions v1](https://arxiv.org/pdf/2303.11669v1) | 2023-03-22 | 等方差独立通道下 score 的结构与条件数边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DeBERTaV3 v3](https://arxiv.org/pdf/2111.09543v3) | 2023-03-22 | 重要修订，相对 [v2](https://arxiv.org/pdf/2111.09543v2)加入 ELECTRA 受控对照，不重复评分 | 深入完成 | 整合 `TRAIN-PRETRAINING` [目标扩展与训练计算路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径) |
| [SAQ v5](https://arxiv.org/pdf/2111.12273v5) | 2023-03-22 | 重要修订，相对 [v4](https://arxiv.org/pdf/2111.12273v4)新增近似梯度复用及训练吞吐对照，不重复评分 | 深入完成 | 仅报告 |
| [Denoised MDPs v5](https://arxiv.org/pdf/2206.15477v5) | 2023-03-22 | 重要修订，纠正 [v4](https://arxiv.org/pdf/2206.15477v4)对比较分支和实验归因的文字，不重复评分 | 深入完成 | 仅报告 |
| [PromptCap v2](https://arxiv.org/pdf/2211.09699v2) | 2023-03-22 | 重要修订，相对 [v1](https://arxiv.org/pdf/2211.09699v1)新增固定 caption 的读者对照，暴露任务依赖，不重复评分 | 深入完成 | 仅报告 |
| [PRedItOR v2](https://arxiv.org/pdf/2302.07979v2) | 2023-03-22 | 重要修订，相对 [v1](https://arxiv.org/pdf/2302.07979v1)量化编辑与保真冲突，不重复评分 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [编辑目标与保持边界](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#恢复与编辑先要区分目标身份) |
| [Vid2Seq v2](https://arxiv.org/pdf/2302.14115v2) | 2023-03-22 | 重要修订，相对 [v1](https://arxiv.org/pdf/2302.14115v1)补同参数量的 clip captioning 预训练对照，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [MM-REACT v1](https://arxiv.org/pdf/2303.11381v1)

§3/Fig.2 用结构化到文本里的文件身份和空间坐标，将视觉专家的输出作为后续 LLM 输入；不是直接把像素送进 ChatGPT。§4.1–4.6 用视觉问答和空间理解等案例比较可做任务，并明确无可系统估准确率的标注基准、专家漏覆盖/错输出和当时 4096-token 上下文限制。不把与 PaLM-E 的示例并列当等预算或胜率对照。仅报告早期视觉工具组合及案例边界。

### [Text2Tex v1](https://arxiv.org/pdf/2303.11396v1)

§3.3–3.4/Figs.3–4 在已知网格上将视图像素回投到共享表面，`new/update/keep/ignore` 决定采用生成、轻量重绘还是保留；按待更新区域选视角。Objaverse 的 Table 4 依次加 inpaint、update，生成阶段 FID 39.88→38.19→37.09；Table 5 增加视角继续改善对应指标，同时付重复渲染和去噪。ShapeNet 车类与用户偏好是独立协议，不证明任意网格一致。仅报告纹理处理这一特化取舍，不把纹理写回视作世界状态。

### [eP-ALM v1](https://arxiv.org/pdf/2303.11403v1)

§3–4/Fig.2 复用投影，把视觉编码器最后六个层的 CLS 替换式注入 OPT 若干层，不随层叠加历史 token；加一个 soft-prompt token 的报告配置冻住感知和语言主干。Table 7 在 VQA 比较多层与末层；Table 8 的 43.6 是 OPT-6.7B/ViT-L、32 epoch、约 4M 参数的作者结果，同表 8 epoch 为 42.5。视频与普通音频采用其他编码器/任务，不是同一模型全部能力复现。只冻结训练参数不免感知前向和语言层注入；未给出完整服务延迟，留为报告。

### [LayoutDiffusion v1](https://arxiv.org/pdf/2303.11589v1)

§4 将坐标和类别的扰动限制在各自块；坐标保局部近邻，吸收状态按分段时间表才进入。§4.3 用固定已知 token 实现类型条件生成与精修，不为每种约束另重训。RICO 无条件消融（§5.4/Table 2）中默认核对比吸收型坐标变体改善 FID（2.490 对 3.672），但 mIoU 反向（0.620 对 0.636）；重叠和对齐另以真实布局为参照。Table 3 的同数据步数对照不是设备延迟，也不能推出所有离散状态均适合这一核。布局特有结构作报告示例。

### [DiffuMask v1](https://arxiv.org/pdf/2303.11681v1)

§3.2–3.3/Fig.4 从文本交叉注意力的词区域出发，用邻域亲和、阈值与 CRF 得掩码并筛低质量样本。Table 1 的纯合成 Swin-B 在 VOC12 val 为 70.6 mIoU；Table 7 用同分割器的合成图/外部伪标签对照，将域偏移与掩码精度区别开，外部 Mask2Former 伪标签不等人工真值。筛掉多数生成图、类间差异和真实数据补调都需计入成本，不能称端到端无监督或替代真实标注。仅报告该合成标签协议。

### [Multi-modal Prompting v1](https://arxiv.org/pdf/2303.11732v1)

§3 的低样本动作定位用光流补外观缺少的运动信息，再对未知类提案和分类分别评价；§4.2 提供设置，§4.3/Table 4 是三模态对齐消融。THUMOS14 75:25 零样本切分、I3D RGB 路线从 RGB–text 到加 flow，真值类辅助的 oracle mAP 40.4→48.9，最终 mAP 30.1→39.2；这个 oracle 不是部署分类器，Table 7 的端到端训练在该设置反而退。留在有限视频基准，不主张任意 VLM 或运行时收益。

### [PTQ 模块震荡 v1](https://arxiv.org/pdf/2303.11906v1)

§3 的模块同构等假设不能直接套到所有 Transformer；关键可核增量是按相邻敏感变化挑小集合共同校准，非取消原 PTQ。ImageNet Table 2 的 Top-1 基线 50.83、单加 MRECG 51.91、单扩大校准 batch 51.57、一起 52.25；把模块效应与增校准预算分开。Table 1 的位宽固定对照及 Appendix Table 3 的搜索额外成本只限作者的 CNN 实验。仅报告证据，不推出生产推理提速。

### [CompoDiff v1](https://arxiv.org/pdf/2303.11916v1)

§3 是三元组制备；§4.1–4.2/Fig.3 先用图文对训练 CLIP 文本到图像向量，再以参考图/文本/掩码条件去噪到目标向量，图库仍用原 CLIP 编码。FashionIQ/CIRR 的 Tables 3–4 按 Recall@K 比较；CIRR 同一新增合成库训练的 CLIP4Cir 与作者 CLIP-only 模型 R@1 为 12.82 和 18.24。另一个训练体系的 Pic2Word 为 23.90，作者另加 T5-XL 是 19.37；比较不能用来证明统一第一或单独归因于去噪。§5.2 的负文本/掩码主要靠展示。18M 三元组合成、query 多步去噪需付账。Ch76 已有查询改动而冻结目标塔/索引、仍验旧向量召回与线上开销的论证；这里是图像任务的特殊条件生成实例。

### [3D-CLFusion v1](https://arxiv.org/pdf/2303.11938v1)

§3.2–3.4 在既定类别的 latent-NeRF 上，让同一潜码的多视角渲染在扩散先验映回相容状态。§4.4/Table 1 在单 RTX 3090、FFHQ 预训的 StyleNeRF/EG3D、64 条文本的正面渲染 CLIP 分上报告 18.4s 对 55.5s（每提示迭代 200 次的局部优化），后者 CLIP 分仍较高；clip2latent 是 18.1s。精度、并发等未披露，token SLO 不适用。不能取摘要的相对 DreamFusion 百倍数字当匹配实验；这项只支持把部分成本移到预训且限定类别的设计分支。

### [ViC-MAE v1](https://arxiv.org/pdf/2303.12001v1)

§3.3 保留局部掩码重建，池化后让同视频较远帧在全局表征上接近；不假定任何同视频帧皆同一事件。ImageNet-1K 线性评估 Table 2 的 MAE+VicReg 为 63.86，ViC-MAE 67.66；Table 4–5 要求比帧间隔和池化，Table 1 跨预训练数据的绝对 1.58pp 不单独归因于目标。在作者用 ViT-B/16 的任务上兼顾图片迁移与视频，但不推出跨数据相同收益。仅报告迁移试验。

### [T-Dex v1](https://arxiv.org/pdf/2303.12076v1)

§III–V 在单装置 2.5h 无标签操作上用 BYOL 预训练触觉，少量演示再做视觉/触觉近邻策略。Table I 五种操作平均成功率 76%，同设备的仅任务演示触觉路线 NN-Task 48%，仅图像 22%；触觉单模态在首次接触定位上仍有明显失败，Fig.7 的预训时长曲线随任务变。样本/设备/经验检索条件不支撑跨本体或安全保证。Ch25 已明确真实触觉是独立测量，低延迟可直接交给策略，不应强行转成视觉预测。

### [InDI v1](https://arxiv.org/pdf/2303.11435v1)

§4–6 对低/高清配对样本插值构造短步回归，从已退化观测起步，省去假设封闭退化公式但保留对目标配对的依赖。Table 1 GoPro 作者结果 FID 3.55、PSNR 31.49，NAFNet 对应 17.87 和 33.71；Fig.9 不同采样步数改变感知/失真前沿，并无同时最优。多步去噪要付推理成本，不能称真实细节恢复。现有 Ch24 已区分配对恢复、生成先验及不可观测内容，本文补案例而不改书。

### [Universal Smoothed Score Functions v1](https://arxiv.org/pdf/2303.11669v1)

§3 Props.1–2 在独立同方差 Gaussian 通道推得：通道均值承载学习项，各通道保留解析残差；同有效方差的一族共享去噪估计的形式，而不是共享采样效率。§4 的谱/条件数分析以高斯目标为界。§5 CIFAR-10 32px 的最好 FID 14.15 实际为单通道 `(0.25, 1)`，多通道没有普遍质量优势；50k 样本来自 125 条链，不能等同无相关的独立抽样吞吐。仅报告该条件明确的理论与有限对照。

### [DeBERTaV3 v3](https://arxiv.org/pdf/2111.09543v3)

§3.3：在替换 token 的两目标预训练中，判别器读取生成器表的 stop-gradient 值加独立残差，判别器损失不回写生成器表；不是拆成两份完全不共享的表。参数化在 v2 已有；v3 的增量是 [A.3 同配方对照](https://arxiv.org/html/2111.09543v3#A1.T13)（PDF Table 9；ELECTRA 判别器 12 层、生成器 6 层、同隐藏宽度，Wiki+BookCorpus、2k batch/125k 步）：ES→GDES 的 MNLI-m 87.9→88.3、SQuAD v2 F1/EM 85.0/82.3→85.9/83.1；NES 对照亦保留。只说明此 RTD 配方，不是通用 decoder 训练收益或壁钟加速。Ch28 在 METRO-T0 的监督位置后、词表投影前补一段，保留完全绑定和独立分表两个对照；[实际书稿写后复核](../_sources/daily-20230323/DEBERTAV3_POST_INDEPENDENT.md)已通过。

### [SAQ v5](https://arxiv.org/pdf/2111.12273v5)

§4/Alg.1 新增复用慢变的正交梯度方向，只周期性求扰动梯度，中间用当前普通梯度和上次方向近似；这是 QAT 优化开销，不是 PTQ/推理内核。Table 6 在同一 ImageNet、4-bit ResNet-34、4×V100、batch 512 比较：完整 SAQ 841 images/s、75.1 Top-1；复用版 1454、75.0；SGD 1632、74.4。训练精度/重复测量不完整，不认定普遍 1.7× 或生产加速。报告保留该具体每步计算与近似质量的取舍。

### [Denoised MDPs v5](https://arxiv.org/pdf/2206.15477v5)

B.5/Fig.15 顶行将旧版泛称的 2c 精确为无 y→z prior 直接输入的改型；所有主文实验用 2b，而不是用全 2c。原作者在同模型学习协议的 Cheetah Run 对照中观察 2b 通常略好、改型耗时更长，B.2 的复杂度解释仍是假说。这个修订改正归因，不新增策略结果，也不使 reward-irrelevant 因素可以普遍舍弃；仅报告版本边界。

### [PromptCap v2](https://arxiv.org/pdf/2211.09699v2)

[§5.3.2/Table 4](https://arxiv.org/html/2211.09699v2#S5.T4) 固定 PromptCap，对照 Flan-T5-XXL 11B 与 GPT-3 175B 读者。前者和后者依次为 OK-VQA 42.0/60.4、A-OKVQA dev 41.5/56.3、VQAv2 70.9/74.1，同图描述下知识型任务的读者差额更大。前者受输入长度限制只用 16 个示例，模型家族、规模与上下文预算共变，不把差额独归读者规模或知识。v1 已有 PromptCap/OFA 与 WebQA oracle，对这些旧证据不重复归档。局部协议的读者敏感度留报告，不引入一般跨模型性能定律。

### [PRedItOR v2](https://arxiv.org/pdf/2302.07979v2)

Appendix F/Table 2 新增 4 类 20 底图各 5 条指令，比较基线和不同概念/结构强度的 CLIP 与像素代理，保留编辑条件与输入像素相似度两条轴。有限自选图和手写指令、默认基线设置、指标容易偏向未改图，不能把 100 条输出称普适人类偏好或真实保真。Ch24 已把生成编辑与有真值的恢复分开，保留输入/未改区域可核边界，不需改写。

### [Vid2Seq v2](https://arxiv.org/pdf/2302.14115v2)

[§4/Table 8](https://arxiv.org/html/2302.14115v2#S4.T8)在 v1 已列 YT-Temporal-1B 一组的基础上，补齐无额外视频预训练与 HowTo100M 两组。同为 314M，三组 CIDEr 在 MSR-VTT test 为 57.2/61.5/64.6、MSVD test 为 120.3/140.6/146.2；另将 MV-GPT 的涉变指标用同工具复算。参数规模相同不能消除语料组成、规模和训练预算差异；这张表只筛查短视频 clip captioning 迁移，不直接支持 dense temporal grounding 或时间 token 的因果结论。旧机制和 03-17 博文不重算本窗首发，新增的预训练敏感度对照仅用于报告。

## 5. 缺口与下一步

本窗终态保留项（仅隔离来源限制，不用于正面证据、Books 或无遗漏判断）：

- [Microsoft Research Sparks 题录](https://www.microsoft.com/en-us/research/wp-json/wp/v2/msr-research-item/928674?_fields=id,date,date_gmt,modified_gmt,link)的 `date_gmt` 为 2023-03-22 13:30:25Z（北京 03-22），是同核心正文可能更早公开的线索。今页和[最近同期回放](https://web.archive.org/web/20230325040926id_/https://www.microsoft.com/en-us/research/publication/sparks-of-artificial-general-intelligence-early-experiments-with-gpt-4/)只见 arXiv 链接，不能回证题录日已带可公开阅读正文。arXiv v1 的提交及公告另属北京 03-23；仅取得在 03-22 可访问的同核心作者正文、第一方发布/附件或同期捕获后重开本日报该家族，不据题录身份添加候选。
- Google：同窗 Pubs 载荷只有年份，DeepMind 仅有近邻切片；取得同窗带原始日标的目录或具名精确版本的第一方日证据，重开 `SRC-GOOGLE-AI` 对应条目。
- Anthropic、Meta、DeepSeek、Z.ai、ERNIE、MiniMax：原日期边界、具名入口、已取切片与停止条件在[发现记录](../_sources/daily-20230323/DISCOVERY.md#机构源可见切片及恢复限制)。接受同期可读的官方题录及日期字段，或具名作者/机构的精确首发与可定位日；仅重开对应来源或事件。
- Hunyuan 由用户暂停，未启动；仅用户明确解除暂停时复查该源。

## 6. 复核

复核者：Zeno（非 03-23 日报和 Books 段落作者）

结论：通过

[整日独立回执](../_sources/daily-20230323/FINAL_INDEPENDENT.md)确认窗口、19 个家族的同版证据及 Books 处置、重要排除与来源隔离。复用[首批准入](../_sources/daily-20230323/ADMISSION_INDEPENDENT.md)、[前八项](../_sources/daily-20230323/EVIDENCE_1_INDEPENDENT.md)和[后九项及影响性排除](../_sources/daily-20230323/EVIDENCE_2_INDEPENDENT.md)；读回了 #467 和 #528 两个重开项。DeBERTaV3 的[写前](../_sources/daily-20230323/DEBERTAV3_PRE_INDEPENDENT.md)和[写后](../_sources/daily-20230323/DEBERTAV3_POST_INDEPENDENT.md)均通过。V3、范围内差异和本地链接检查通过，不代替语义复核。
