# Daily Research — 2023-03-24

**规范：** V3
**窗口：** 2023-03-23 ～ 2023-03-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:28:28+08:00

## 1. 结论

同期原榜和 v1 登记补检已恢复，27 个家族通过独立复核（23 项 arXiv v1 公告、4 项重要修订；504 个原榜条目与 713 个有界登记 DOI 不计入此数）。跨模态匹配区分全局分数与局部消费者，长生成和规划按实际依赖与对照分账。四项修订厘清 GPTQ 评价/计时、SparseGPT 离线近似对照、加权 ELBO 的 cosine 密度与有限端点，以及 EVA-02 的初始化记录。ELBO 的区间和端点机制已由 03-04 落入 Ch24 并经独立写后复核，本日无新增 Books 写入；外部限制隔离见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 项裁窗，具名命中 plugins；[官方社区公告原件](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)实际发于北京次日，[Research 近邻](https://web.archive.org/web/20230323191112id_/https://openai.com/research)也在次日 | 受阻 | 社区消息的归属已定；博客首上线、首批产品访问和配套检索插件源码首公开仍不能定日 |
| SRC-ANTHROPIC | [同窗 Research 回放](https://web.archive.org/web/20230323012139id_/https://www.anthropic.com/research)实际取回可见题录；Claude 03-14 窗外 | 受阻 | 可见题录非完整带发布日目录 |
| SRC-GOOGLE-AI | 当窗旧 Blog Atom 0；[Pubs 同窗原件](https://web.archive.org/web/20230323021859id_/https://research.google/pubs/)指向以年份标识的题录；DeepMind 现 Research 与旧 Blog 近邻不足 | 受阻 | 需同期日级目录或具名作者正文首发日，不以现行 Blog 日标作全球首发证 |
| SRC-META-AI | [Newsroom 窗内](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-22T16:00:00&before=2023-03-23T15:59:59&per_page=100&_fields=link,date_gmt,title) 两条为网络费与 WhatsApp 桌面，均非主线研究；FAIR 原目录仍未能日级核对 | 受阻 | Newsroom 不替研究目录 |
| SRC-QWEN | [通义千问具名发布](https://home.alibabagroup.com/en-US/document-1582482069362049024) 2023-04-11 | 不适用 | 仅此研究源产品路线 |
| SRC-DEEPSEEK | [域名回放定位](https://archive.org/wayback/available?url=www.deepseek.com%2F&timestamp=20230323080000)只给 2023-02-01 早邻中间页线索；此窗实际重放 TLS 失败 | 受阻 | 现名仓不能代替同期官网 Research |
| SRC-MOONSHOT | [发行人原始披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)标 Moonshot 2023 年 4 月成立 | 不适用 | 仅 Kimi/Moonshot，不外推其他机构 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅由用户解除暂停重开 |
| SRC-ZAI | Research 精确 URL 近邻只有 2026 年；当窗 [ChatGLM-6B 主支](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-03-22T16:00:00Z&until=2023-03-23T15:59:59Z&per_page=100) 原路径及规范仓路径复取均为 HTTP 403 限额 | 受阻 | 限额不等 0，需可用的同期技术目录或带公开日期的具名原件 |
| SRC-BYTEDANCE-SEED | [2023 官方回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的 `x-tt-locale` US/CN × 类 1–4 为 11/0/0/0 与 0/0/0/0，均成功且无下一页；按北京窗无标签 | 已检查 | 限地区可见回填，不代历史或研究首发日期 |
| SRC-BAIDU-ERNIE | [旧仓精确窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-22T16:00:00Z&until=2023-03-23T15:59:59Z&per_page=100) 两取均 HTTP 403 限额，技术 Blog 最邻近在 2025 年 | 受阻 | 缺同期可定位的技术目录，不把限额填成零 |
| SRC-XIAOMI-MIMO | [MiMo 官仓](https://github.com/XiaomiMiMo/MiMo)为 2025 年具名项目路线 | 不适用 | 不外推当时小米其他工作 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)官方入口存档近邻均在 2026 | 受阻 | 缺同期原始目录或具名原件 |
| SRC-ARXIV | [原始公告](https://web.archive.org/web/20230323010013id_/https://arxiv.org/list/cs/new)正文 Thu 23 Mar，New 1–290/Cross 291–325/Replace 326–504；有界主题初筛见[发现记录](../_sources/daily-20230324/DISCOVERY.md)，[23 项首发独立准入](../_sources/daily-20230324/ADMISSION_COORDINATOR.md) | 已检查 | 不作列表逐项深审；具名作者早稿与补充工件保留见 §5 |
| 补检：[DataCite](https://api.datacite.org/dois) | 从 `03-22T16:00:00Z` 到 `03-23T15:59:59Z` 的 arXiv 登记实际三页 713 个唯一 DOI，按主题与原榜交叉 | 检索受限 | 最后一秒小数尾段另查超时；仅补 v1，不能代同期 Replace 或历史全文 |

## 3. 候选与判断

首发拟入选与分层样本见[发现记录](../_sources/daily-20230324/DISCOVERY.md)和[非作者准入](../_sources/daily-20230324/ADMISSION_COORDINATOR.md)。首发指 arXiv v1 公告事件，早期未证实的正文独立保留。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MV-MR: multi-views and multi-representations for self-supervised learning and knowledge distillation](https://arxiv.org/abs/2303.12130v1) | 2023-03-23 | 非学习锚与跨表示距离相关替代同宽表示逐维匹配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：额外锚的选择与训练收益只经所列迁移协议 |
| [Efficient Feature Distillation for Zero-shot Detection](https://arxiv.org/abs/2303.12145v1) | 2023-03-23 | 冻结全局教师迁到候选区时，独立校正候选人口与特征域；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [Text2Motion](https://arxiv.org/abs/2303.12153v1) | 2023-03-23 | 将语言候选、低层序列可行性和任务停止谓词分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 动作提交](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从动作建议到有状态的安全提交) |
| [MAGVLT](https://arxiv.org/abs/2303.12208v1) | 2023-03-23 | 把图文联合条件交给多轮并行遮盖预测，而非固定单向生成次序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 并行生成边界](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Locally Conditioned Diffusion](https://arxiv.org/abs/2303.12218v1) | 2023-03-23 | 用空间框给局部扩散分数分配文本，再把多视角反馈写入 3D 表示；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 布局串扰](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从参考抽出风格或布局仍要检查内容串扰) |
| [SALAD](https://arxiv.org/abs/2303.12236v1) | 2023-03-23 | 分离部件空间变量和形状潜变量，允许两段条件更新；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态) |
| [Self-supervised Meta-Prompt Learning with Meta-Gradient Regularization for Few-shot Generalization](https://arxiv.org/abs/2303.12314v1) | 2023-03-23 | 用自监督构造任务和梯度正则改善少样本 prompt 初始化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定元任务和预算的条件性实验，非软提示的通用替代 |
| [NUWA-XL](https://arxiv.org/abs/2303.12346v1) | 2023-03-23 | 先求全局关键帧，再按区间递归补间，拆分生成依赖和并行预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 并行生成边界](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Weakly Supervised Video Representation Learning with Unaligned Text for Sequential Videos](https://arxiv.org/abs/2303.12370v1) | 2023-03-23 | 联合训练视频—段落与没有时间标注的顺序帧—句目标；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 全局与局部读口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [Kernel Launcher](https://arxiv.org/abs/2303.12374v1) | 2023-03-23 | 记录调用、离线搜索、带条件结果与即时编译分成可检查接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 回放与调用边界](../../../../books/part-05-inference-system/49-tensorrt-llm.md#回放摊薄搜索费用但不能扩大原调用的证明范围) |
| [EDGI: Equivariant Diffusion for Planning with Embodied Agents](https://arxiv.org/abs/2303.12410v1) | 2023-03-23 | 把三种已知对称交给轨迹预测，条件只保留问题实际具有的对称；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成旋转迁移不能变成标准设置或实际控制保证 |
| [CLIP²: Contrastive Language-Image-Point Pretraining from Real-World Point Cloud Data](https://arxiv.org/abs/2303.12417v1) | 2023-03-23 | 以图像实例和对应点云作跨模态桥，用三元组取代无对应的纯文本标签；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 全局匹配与读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [BiCro: Noisy Correspondence Rectification for Multi-modality Data via Bi-directional Cross-modal Similarity Consistency](https://arxiv.org/abs/2303.12419v1) | 2023-03-23 | 从可信邻居的双向相似估软对应，而不强留全部标错的二元正样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：双向一致仍不能独立认证真实配对，增量限于此训练对照 |
| [Is BERT Blind? Exploring the Effect of Vision-and-Language Pretraining on Visual Language Understanding](https://arxiv.org/abs/2303.12513v1) | 2023-03-23 | 把纯文字形式的隐式视觉 probe 与非视觉任务分开计分；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [MEGA: Multilingual Evaluation of Generative AI](https://arxiv.org/abs/2303.12528v1) | 2023-03-23 | 在逐语言各任务中分开同语提示、跨语提示与翻译路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 多语评价](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多语与风格评价要区分内容保持形式控制和迁移增益) |
| [Q-HyViT: Post-Training Quantization for Hybrid Vision Transformer with Bridge Block Reconstruction](https://arxiv.org/abs/2303.12557v1) | 2023-03-23 | 把卷积和 attention 的接口块作为 PTQ 重构单位并区分量化粒度；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 离线重建](../../../../books/part-05-inference-system/49-tensorrt-llm.md#离线权重重建是量化的一条条件分支) |
| [Correlational Image Modeling for Self-Supervised Visual Pre-Training](https://arxiv.org/abs/2303.12670v1) | 2023-03-23 | 直接学局部与全图的相关性预测目标，不要求复原像素；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 全局匹配与读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [Pix2Video: Video Editing using Image Diffusion](https://arxiv.org/abs/2303.12688v1) | 2023-03-23 | 编辑的跨帧读口与当前 latent 的反向纠偏分工，不重训视频模型；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态) |
| [Sparks of Artificial General Intelligence: Early experiments with GPT-4](https://arxiv.org/abs/2303.12712v1) | 2023-03-23 | 同一题随开发版本变化和可见反例，限定探索评估对模型归因的权限；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Enabling Calibration in the Zero-Shot Inference of Large Vision-Language Models](https://arxiv.org/abs/2303.12748v1) | 2023-03-23 | 用一个辅助人口拟合模型温度、分别评估跨提示和跨任务复用；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Can we trust the evaluation on ChatGPT?](https://arxiv.org/abs/2303.12767v1) | 2023-03-23 | 用同提示比较闭源 ChatGPT 实例的时间差，将成绩漂移与训练暴露分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 污染证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [FeatureNeRF: Learning Generalizable NeRFs by Distilling Foundation Models](https://arxiv.org/abs/2303.12786v1) | 2023-03-23 | 将冻结的二维教师特征作为 3D 场可重投影语义的监督；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 全局匹配与读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [Instruct-NeRF2NeRF: Editing 3D Scenes with Instructions](https://arxiv.org/abs/2303.12789v1) | 2023-03-23 | 局部改监督视图，再由同一 3D 状态优化调和视图冲突；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态) |
| [GPTQ v2](https://arxiv.org/abs/2210.17323v2) | 2023-03-23 | 重要修订，不重复评分；绑定困惑度协议、分组配置及版本化计时 | 深入完成 | 仅报告：局部复测与口径修订，不新增通用量化机制 |
| [SparseGPT v3](https://arxiv.org/abs/2301.00774v3) | 2023-03-23 | 重要修订，不重复评分；固定 mask/Hessian 对照逐列近似与精确重构，增加分层 2:4 测试 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 两种稀疏性](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel) |
| [Understanding Diffusion Objectives as the ELBO with Simple Data Augmentation v2](https://arxiv.org/abs/2303.00848v2) | 2023-03-23 | 重要修订，不重复评分；纠正 cosine 的 log-SNR 密度、明确旧式已有的有限边界点质量 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 有限区间与点质量](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写)；cosine 版本系数仅报告 |
| [EVA-02 v2](https://arxiv.org/abs/2303.11331v2) | 2023-03-23 | 重要修订，不重复评分；将消融行的初始化由宽泛 JAX 标签明确为 Xavier normal，补足权重范围说明 | 深入完成 | 仅报告：确版配置澄清不增加 Ch17 [初始化传播约束](../../../../books/part-02-model/17-transformer-layer.md#不计算归一化也要控制信号与导数的深度传播)的长期论点 |

## 4. 证据与知识整合

前三项 Replace 的确版证据已有[非作者回执](../_sources/daily-20230324/REVISION_INDEPENDENT.md)；EVA-02 由终审提出重开，其确版差额见下。首发以下为作者对原件的审阅，不代独立证据复核。未改书。

### [MV-MR: multi-views and multi-representations for self-supervised learning and knowledge distillation](https://arxiv.org/abs/2303.12130v1)

[#16 v1 §4–5、表 1/3/5](https://arxiv.org/pdf/2303.12130v1#page=6)：不同维宽的表示先形成样本间距离，再比较距离相关，不必逐维对齐；与常量失去相关的惩罚仍依赖方差约束和多增强，非学习特征只是锚。ImageNet-1k 的 ResNet-50 线性读出 Top-1 为 74.5 对 VICReg 73.2，但 10% 标签微调两者同为 79.4，VOC07 线性迁移 87.1 低于 OBoW 89.3。表 5 的同 100 epoch STL-10 配方只支持组合在该训练人口较稳；不能把手工锚、CLIP 教师蒸馏和自监督成本合账，也不是通用无塌陷定理。不在 Books 推广具体锚或配方。

### [Efficient Feature Distillation for Zero-shot Detection](https://arxiv.org/abs/2303.12145v1)

[#21 v1 §3、表 1/2/6](https://arxiv.org/pdf/2303.12145v1#page=7)：RPN 的 base 类偏差先在选择区域时处理，再通过重归一化桥接普通候选区特征与 CLIP 教师，回归是另一路。表 6 受测 novel AP50 从 adapted RPN 的 24.6 到校正后 30.4，但 base 从 56.9 退到 55.7；这个反侧不能用 COCO、LVIS 间训练时长比替代。冻结教师不消除检测训练，匹配骨干也不自动匹配训练协议。Ch23 局部消费者段已有全局表征交给区域读者时必须验候选覆盖和局部读数的分账，保留本实验的具体校正结果即可。

### [Text2Motion](https://arxiv.org/abs/2303.12153v1)

[#25 v1 §IV–V、图 4/6](https://arxiv.org/pdf/2303.12153v1#page=7)：语言模型提出技能方向，低层 Q/状态预测检查技能串的几何可行性，终止另外比较目标谓词，不能因一个动作可行而提交整串。六个工位任务各十个几何 seed，复杂偏观测两项中该方法约 40–60%，层次基线 10% 和 0%；简单两项层次基线略强，任务 3 均 100%。有限技能集、学习的可行性和重新搜索均是成本与失败条件。Ch26 已区分动作建议、状态检查与实际提交；这些结果不认证实际动作安全或任意工位可达。

### [MAGVLT](https://arxiv.org/abs/2303.12208v1)

[#37 v1 §3.2、表 1/3](https://arxiv.org/pdf/2303.12208v1#page=6)：每轮并行预测被遮盖的图/文 token，再按置信度更新 mask，多轮状态依赖没有消失；因此可换条件方向和填充位置。COCO 30k captions 的作者 zero-shot T2I，报告同为 447M 的 AR 对照 FID 16.93，MAGVLT 12.08，相对推断速度 8.12×；反向 I2T 的相对倍率仅 1.56×，图像输出固定 256 token，文本通常少于 32 token，采用 12 步迭代。混合训练和解码协议不同，计时表的平台、推断精度、batch/并发和 SLO 未披露（训练的 128 V100 不充当推断硬件）。Ch24 已要求按一次预测的工作与完整迭代轨迹验收，不因此把双向模型当一次生成器。

### [Locally Conditioned Diffusion](https://arxiv.org/abs/2303.12218v1)

[#40 v1 §3–4、表 1](https://arxiv.org/pdf/2303.12218v1#page=8)：按投影空间框把局部分数路由到文本条件，用 SDS 跨视角更新共享 3D 场景；按对象选相机以避免中心视角总丢偏心目标。该组合场景的 B/16 CLIP 读数 31.5 对 54.3，L/14 为 28.53 对 29.8，收益对读者敏感。布局条件、相机和多次优化都计费；CLIP 分不是三维几何真值，重叠/遮挡也不保证无冲突。Ch24 已把布局命中、内容串扰与最终生成分别验收，不另写实验特例。

### [SALAD](https://arxiv.org/abs/2303.12236v1)

[#46 v1 §3、表 2](https://arxiv.org/pdf/2303.12236v1#page=8)：第一段扩散产生部件外在结构，第二段在结构上采样部件形状潜变量，局部控制选择不同更新支持而非整物重采样。椅子 FPD 16.75 对 Neural Wavelet 18.78，但同表 reverse-MMD CD 12.10 对 11.87 不占优。按椅子/飞机训练的部件先验和两阶段推断不能外推到任意交界处无损或任意新类别。Ch24 局部编辑已要求分别核对应与允许写入的状态；该方案只是一个实现实例。

### [NUWA-XL](https://arxiv.org/abs/2303.12346v1)

[#103 v1 §3、表 1](https://arxiv.org/pdf/2303.12346v1#page=7)：全局扩散产生关键帧；区间在每层可并行补齐，相邻递归层仍需等待。FlintstonesHD 作者实验中 128 分辨率/1024 帧，作者加文本条件的 FDM 453 秒对 26 秒，FID 43.24 对 35.79；本法自身提到 256 分辨率需要 51 秒，FVD-B 642.87 也不优于 128 的 572.86。论文的 3376 帧长跨度并非密集同步处理。没有相同服务并发和延迟目标，不把作者的时长比迁到线上，也不能把更长输出当一致性证据；Ch24 已保留跨步依赖和完整生成计费。

### [Self-supervised Meta-Prompt Learning with Meta-Gradient Regularization for Few-shot Generalization](https://arxiv.org/abs/2303.12314v1)

[#88 v1 §3–5、表 3](https://arxiv.org/pdf/2303.12314v1#page=8)：先构造自监督提示任务、按课程训练，再约束少样本梯度方向；不是只在部署样本上学习软提示。12 个 few-shot 数据集/6 个域的平均准确率为 69.7/88.0；无元梯度正则为 67.9/86.1，无课程为 68.3/87.0，无任务增广为 67.0/85.3。作者主实验重跑五个 seed，但不能把所有差额都归给单一梯度机制，元任务生成与训练是新增成本。仅报告在已测初始化和域上的改配方证据。

### [Weakly Supervised Video Representation Learning with Unaligned Text for Sequential Videos](https://arxiv.org/abs/2303.12370v1)

[#116 v1 §3、表 1–4](https://arxiv.org/pdf/2303.12370v1#page=6)：先比较全视频和段落，再用段落顺序为帧—句的局部对比产生弱配对。相对同 CLIP＋时间编码＋MLP 分支，受测 CSV、Diving-SV、COIN-SV 的 AUC 读数由 74.82/81.47/50.13 变为 79.80/85.19/52.56；表 2 含另一套监督协议，不和表 1 合并。要另付采样及多粒度训练；重复、跳过或可互换步骤会打破按次序找对应的假设，片级 AUC 不验单个步骤。Ch23 的全局分与局部消费者已有这一验证责任分离。

### [Kernel Launcher](https://arxiv.org/abs/2303.12374v1)

[#118 v1 §4.1–4.4](https://arxiv.org/pdf/2303.12374v1#page=7)：C++ launcher 定义可行配置和输入约束；先捕获调用送给外部 Kernel Tuner 搜索，输出按 kernel、GPU 和 problem size 绑定的 wisdom，再由 NVRTC 编译并复用。无完全匹配时按同 GPU、同架构、仅尺寸近邻逐级选旧记录，空或缺文件才回默认；近邻是启发式，不能保证最优，换精度或编译约束应重验而非声称文件强制匹配精度。原设置使用 CUDA 11.7、515.65.01 driver 和 Kernel Tuner 0.4.3；只取 CUDA 合同，不拿领域负载作 LLM 结果。Ch49 回放段已要求保留输入、编译和数值身份，以及记录、调参、编译和目标应用回归成本。

### [EDGI: Equivariant Diffusion for Planning with Embodied Agents](https://arxiv.org/abs/2303.12410v1)

[#135 v1 §3–4、表 1](https://arxiv.org/pdf/2303.12410v1#page=7)：空间刚性变换、时移和对象重排的等变结构作用于轨迹去噪，目标条件可打破它。普通方块操作的 conditional 设置下，Diffuser 52.3±3.5、EDGI 45.8±4.3；在 SO(3) 旋转外推切片是 17.7±2.3 对 37.9±5.8。单位为各设置 100 episodes 的归一累计奖励均值与标准误；不能把外推收益说成标准设置普优，更不能把所选表示、仿真和采样开销推广到不对称真实工位。仅报告有已知对称群时的有限迁移证据。

### [CLIP²: Contrastive Language-Image-Point Pretraining from Real-World Point Cloud Data](https://arxiv.org/abs/2303.12417v1)

[#137 v1 §3、表 1–2/6–7](https://arxiv.org/pdf/2303.12417v1#page=7)：图像实例和投影对应提供 text—image—point proxy，冻结词汇不等不需要空间注册或实例质量。SUN RGB-D 同训练代理的 Clip2Point 为 56.9、CLIP² 非 ensemble 为 61.3，但列级还有下降，例如该表第三类别 87.6 对 75.5。ScanObjectNN 的 39.1 对 23.3 是另一套对象级 zero-shot，不合并；表 7 三方损失和换表示的对照也分开。需要点云、图像配准和 proxy 采集，不能从标签准确率认证几何位置；Ch23 已要求按真实空间与下游粒度验对齐。

### [BiCro: Noisy Correspondence Rectification for Multi-modality Data via Bi-directional Cross-modal Similarity Consistency](https://arxiv.org/abs/2303.12419v1)

[#139 v1 §3、表 1](https://arxiv.org/pdf/2303.12419v1#page=7)：用损失混合模型提议可信配对，再从双模态近邻相似推软标签，同错邻居仍可相互确认。Flickr30K 加 60% 随机错配时，DECL 对 BiCro 的双向 R@1 分别 65.2→68.3、46.8→51.9，图到文 R@10 却为 94.0→93.8；论文沿用 SGRAF 体系与相近训练设置但随机错配不是网页系统噪声。另有构建可信池和双向近邻成本，保留该检验结果，不把 soft label 写成独立核验来源。

### [Is BERT Blind? Exploring the Effect of Vision-and-Language Pretraining on Visual Language Understanding](https://arxiv.org/abs/2303.12513v1)

[#173 v1 §4–5、表 1](https://arxiv.org/pdf/2303.12513v1#page=8)：纯文字 probe 拆成具体性、颜色/形状关联、非视觉知识与熟练度。具体性三种相关系数 FLAVA 为 .608/.665/.449，对 BERT-base .414/.416/.283；非视觉事实 R@1 却 .020 对 .198。有 MLM 的模型读概率，无该头则用相似度，且预训练、词表、架构也不同；不能以这组分数因果归给视觉预训练。Ch66 已要求把读出头/提示与被评对象一起冻结，避免把代理读口的差异解释成通用能力。

### [MEGA: Multilingual Evaluation of Generative AI](https://arxiv.org/abs/2303.12528v1)

[#176 v1 §2、图 15–16](https://arxiv.org/pdf/2303.12528v1#page=12)：同语和跨语 in-context 示例与 translate-test 是三条不同预算和信息路径；分类以生成的 verbalized label 精确匹配，问答则用各自评分人口。XNLI 的 15 个语言切片上 TULRv6 全高于 DV003 和 BLOOMZ；BLOOMZ 在 ar/vi/hi 又可超过不经翻译的次佳 DV003 策略，低于 translate-test。翻译额外付成本且可能改题意，监督专用模型不是同训练数据/目标的对照，不能宣称哪个模型普遍更会多语。Ch66 已有逐语言、形式匹配和内容能力分报合同。

### [Q-HyViT: Post-Training Quantization for Hybrid Vision Transformer with Bridge Block Reconstruction](https://arxiv.org/abs/2303.12557v1)

[#185 v1 §5–6、表 1](https://arxiv.org/pdf/2303.12557v1#page=8)：在混合 ViT 的卷积与 attention 交接块做局部重构，解决部分激活分布及零点不匹配。1.3M MobileViTv1-xxs 的 ImageNet Top-1 为 68.45，对 FP32 68.91、所列 PTQ4ViT 42.23；部分对照不是全量化，softmax/LN 有浮点保留，不能称全 INT8 等价。重构、校准数据和目标 kernel 都需另外验，论文此表不是 LLM 硬件速度。Ch49 现有离线重建段要求绑定模型/层的误差与量化可执行区，足以承载以上取舍。

### [Correlational Image Modeling for Self-Supervised Visual Pre-Training](https://arxiv.org/abs/2303.12670v1)

[#221 v1 §3、表 1](https://arxiv.org/pdf/2303.12670v1#page=5)：裁块经在线路，整图经慢更新教师，交互预测全图与局部相关图，不将像素重放当语义目标。ImageNet-200、ViT-B/16 的作者选择实验中，小固定比例 .16 为 87.57，宽区间随机裁剪 89.48，窄小随机为 87.25；裁剪支持本身显著影响收益。附加 teacher 和局部—全图计算不是免费，有限代理不足以证明像素信息长期无用。Ch23 已覆盖训练匹配目标须按读者和粒度另验。

### [Pix2Video: Video Editing using Image Diffusion](https://arxiv.org/abs/2303.12688v1)

[#226 v1 §3、表 1–2](https://arxiv.org/pdf/2303.12688v1#page=7)：先用深度条件编辑锚帧，借 attention 特征给其他帧条件，再在采样步内反向调整当前 latent；未针对视频微调并不等一次只读生成。作者表 2 去掉 latent update 的 CLIP-Text .2893/Pixel-MSE 371.18，完整方法 .2891/228.62；atlas 对照分别 .2684/44.62，两轴不一起改善。相机/大运动破坏对应，逐帧去噪和反向仍付费，表 1 的微调准备时间不能代端到端。Ch24 已分开匹配、可写状态和非目标验收。

### [Sparks of Artificial General Intelligence: Early experiments with GPT-4](https://arxiv.org/abs/2303.12712v1)

[#239 v1 §1.1、图 1.3](https://arxiv.org/html/2303.12712v1#S1.F3)：作者在约一个月内对还在更新的开发版本三次给相同的绘图任务，报告输出随版本改变；§1.1 则用不同形式的同一简单数学证明提问作定性探测，且正文记录基础算术也可失误。这里只采用有限的版本测量警告：由作者挑任务、无重复统计和训练血缘，不能识别因果内部机制或评整个 GPT-4 人口。开发实例不是后来的商业端点，故 Ch66 已有的版本/提示/任务绑定足够。arXiv 公告事件已确定；Microsoft 早题录不作同正文公开证，见 §5。

### [Enabling Calibration in the Zero-Shot Inference of Large Vision-Language Models](https://arxiv.org/abs/2303.12748v1)

[#266 v1 §3、表 1、图 2](https://arxiv.org/pdf/2303.12748v1#page=4)：每个架构和预训练配置只在带标签辅助 ImageNet-1k 上，以通用提示拟合一个温度，目标集不用于拟合，仍非不需任何标签。ViT-H/14 LAION-2B 跨三目标集及多提示的平均 ECE，原样 3.67%、辅助温度 2.47%、各目标监督温度 0.88%；温度跨模型更换仍须重拟合。平均标定不是排序质量、稀有人口或实际放行风险。Ch66 已拆概率校准人口、域迁移和阈值，数值仅说明局部复用条件。

### [Can we trust the evaluation on ChatGPT?](https://arxiv.org/abs/2303.12767v1)

[#275 v1 §方法、表 1–2](https://arxiv.org/pdf/2303.12767v1#page=9)：复用既有 zero-shot 设问和两个立场任务，Jan 30 ChatGPT、Feb 13 ChatGPT Plus 在 SemEval 2016 HC 的 micro/macro-F1 从 87.83/86.90 到 82.90/81.87，而 P-Stance 对应三类并非统一退步。日期、产品版本和可能训练变化没有冻结；行为成绩变动只是调查线索，并无私有数据血缘或相同模型权重可对照，不能判某条训练集成员。Ch66 已明确直接暴露证明与当前行为 probe 的差别，不把猜测写进 Books。

### [FeatureNeRF: Learning Generalizable NeRFs by Distilling Foundation Models](https://arxiv.org/abs/2303.12786v1)

[#284 v1 §3–4、表 1–2](https://arxiv.org/pdf/2303.12786v1#page=7)：用冻结 DINO/扩散教师的输出对射线渲染特征作监督，目标是让相同 feature field 可被多视角读。跨实例椅类 3D 部件 mIoU 为 73.85（DINO 蒸馏）对普通 NeRF feature 65.23，换扩散教师变为 63.65；novel-view 2D 椅类同样 81.93/80.73/73.45。教师、视角、标定与类别支持是条件；多模态标签迁移不是场景动力学或真几何保证。Ch23 的预测目标和真实消费者已有按任务/坐标分开的验证责任。

### [Instruct-NeRF2NeRF: Editing 3D Scenes with Instructions](https://arxiv.org/abs/2303.12789v1)

[#287 v1 §3–4、表 1](https://arxiv.org/pdf/2303.12789v1#page=8)：逐步以当前 3D 场渲染的一张视图交给 2D 编辑器，替换一个训练目标，场继续优化以调和各视角；不是一次独立编辑后结束。Per-frame IP2P、一次更新、迭代法的文字方向得分为 .1603/.1157/.1600，对应跨帧方向一致性 .8185/.8823/.9191。迭代法的一致性升高但文字分不超逐帧；视图生成和优化都占成本，CLIP 空间相似不能认证几何、未编辑区域或真实时序。Ch24 已区分状态更新允许范围与相应验收。

### [GPTQ v2](https://arxiv.org/abs/2210.17323v2)

原榜 Replace #397。对照 v1 §5/表 2–5：PTB 和 C4 已被测试，v2 的新增不是数据集覆盖。v2 §5 表 5–6、附录 A.2–A.3 给出可复算口径：模型原 tokenizer、验证文本双换行拼接、互不重叠的 2048 token 段计算 PPL；zero-shot harness 单样本，无 padding。OPT-175B FP16 的 PTB 从 10.33 改至 12.01、C4 9.56 改至 10.13，WikiText-2 仍 8.34，另加 `g128` 配置。FP16 基线也变动，不能把新数归因于量化；C4 取本数据集训练切片校准，非完全零样本。

表 6 的 3-bit weight-only 保留嵌入和输出层精度，batch 1 生成 128 tokens；A100 80GB 为 5 卡 FP16 对单卡 3-bit，旧/新版本各为 230/121 和 230/71 ms/token。A6000 48GB 是 8 对 2 卡，旧/新 589/132 和 589/130。连续层分配在该设置下至 8 卡通信低于 5%，主要测矩阵向量路径；输入长度未在计时设置同处给出。表值不支持同卡、真实并发、TTFT、SLO 或大 batch 的速度保证。现有 Ch49 已把校准人口、真实部署与离线质量分开；此处只记录历史评价口径与结果变化，不要求书稿再列数。

### [SparseGPT v3](https://arxiv.org/abs/2301.00774v3)

原榜 Replace #435。重要变化是 v3 §5 图 7：OPT-2.7B、前半模型、50% 稀疏、同 mask/Hessian，逐列 partial update 比逐行精确重构的平方误差平均约高 20%，早层 attention 输出投影是明显例外，部分后段 FC2 约高 10%。所测是层输出重构代理，不是困惑度差或真实稀疏运行收益。v3 Appendix A.1 图 11 在 OPT-175B/BLOOM-176B 对约 2/3 层用 2:4，改变保留哪一段/哪类层可改变质量；保留最后三分之一比保留较早段更好，不推出所有模型后段必须 dense。v2 已有半结构化稀疏加 4-bit 比较，不算 v3 新增。Ch49 现有段落已解释同一列顺序为何能复用逆矩阵更新、冻结权重为何不能回头优化，及 N:M 约束不等于运行端加速；新数是边界实例，不另写重复机制。

### [Understanding Diffusion Objectives as the ELBO with Simple Data Augmentation v2](https://arxiv.org/abs/2303.00848v2)

原榜 Replace #460。v2 Appendix A.4 把 cosine 日程在 log-SNR `λ` 上的密度从 `sech(λ)/π` 改成 `sech(λ/2)/(2π)`，与旧稿 Appendix I 的 CDF 导数相容；A.4 其后比值的常数仍有笔误，不照录为实现。另据 v2 §3.4–3.6 式 10–11，非负、非增且绝对连续的 `w` 满足 `w(λmin)>0` 时，归一测度在区间内的密度是 `-w′(λ)/w(λmin)`，右端点原子是 `w(λmax)/w(λmin)`，总质量是 1。v2 文字端点值少写归一分母；这里从式 10–11 求相对质量，不把它当所有训练配方的额外采样指令。端点机制由 v1 Eq.10 已可推出；[03-04 的实际写后回执](../_sources/daily-20230304/ELBO_POST_INDEPENDENT.md)核定 Ch24 已准确保留有限区间、端点原子及常数权反例，且未将目标增广混为训练抽样。v2 的系数和排版纠错只记本日报，不改变该已写机制，不推断训练或采样变快。

### [EVA-02 v2](https://arxiv.org/abs/2303.11331v2)

原榜 Replace #493。[v1 §2.1/表 2](https://arxiv.org/pdf/2303.11331v1#page=2)把 SwiGLU 对照 83.9→85.0（+1.1 点）的初始化标为 JAX；[v2 表 2](https://arxiv.org/pdf/2303.11331v2#page=2)定义 `xnorm` 为 Xavier normal，[Appendix A.1](https://arxiv.org/pdf/2303.11331v2#page=10)进一步明确 TrV 的 MHSA/FFN 权重说明。同一 86M 配置下的 TrV 85.6 和这些消融数值均未变化；新版澄清的是复现实验应记录的初始化选择，不能证明训练配方、checkpoint 或结果换过，不照搬印刷标准差式、也没有核到可精确复现的工件。Table 18 不是新增。Ch17 已要求把初始化、残差/归一化及传播联合验证，只报告版本差额。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- 本窗保留：Min-SNR v2 只新增实现链接而非训练方法；[旧 tag](https://github.com/TiankaiHang/Min-SNR-Diffusion-Training/releases/tag/v0.0.0) 只有窗前权重、源码包没有训练实现。[恢复记录](../_sources/daily-20230324/DISCOVERY.md#replace-精确版定点校准)中的晚邻回放和论文链接不能确认代码首公开日；只在得到带日期的同版训练代码、可读的日期化归档或作者发布原件时重开该工件，不把它计入本窗候选、Books 或覆盖。
- Microsoft Sparks 的题录有较早日期字段，但最近同期可读页面只链后来公告的 arXiv v1，当前不把题录日认作同核心正文已公开。分别保留 arXiv 已证 03-23 与早期作者正文待核；只有取得同期可读原文/附件或第一方具名公告才定点更改首发归属，不移动 arXiv 事件。
- OpenAI plugins：官方社区公告 `2023-03-23T17:26:51.103Z` 已排到北京 03-24，由相应窗口处理，本站不重列。博客旧址的窗内 CDX 空、窗后实际回放和社区帖都不能反推博客首次可读或首批访问，本窗保留这两种日期及配套代码首公开疑问。只在取得足以定北京日期的博客发布原件、产品变更/实际访问或代码首公开原件后定点重开，不用于本窗候选或 Books。
- 机构保留：§2 的 Anthropic、Google（Pubs/DeepMind）、Meta FAIR、DeepSeek、MiniMax 需要同期可读日级索引或足以定具体事件的作者正文/公告；Zai、ERNIE 的已指名仓限额复取仍失败，需同窗默认支结果且有公开日期的相关原 PR/release 或同期技术目录，仅重开对应家族。Hunyuan 仅由用户解除暂停后重开。另 DataCite `15:59:59.001Z`–`.999Z` 两次未获原响应，须可用窄窗登记响应才填这一辅助尾段；不改变直接原榜公告和 713 DOI 的有界陈述。以上缺口不作零结果、覆盖保证或 Books 证据。

## 6. 复核

复核者：本对话协调者（非该日报作者）。

结论：通过

[独立整日回执](../_sources/daily-20230324/FINAL_INDEPENDENT.md)核对同期原榜与有界登记、23 项首发及 4 项重要修订的确版证据、影响性排除和机构分层边界、各候选 Books 处置。终审重开 EVA-02 后已实际读回；加权 ELBO 复用 03-04 独立写后，不算本日新改。V3 格式与一致性校验、变更检查通过；机器校验不代语义复核。
