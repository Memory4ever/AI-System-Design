# 2023-03-24 Daily：整日独立复核

复核者：本对话协调者（非该日报作者；不把 03-04 已有 Ch24 写后复核冒充 03-24 新写入）。

结论：通过。23 项首发和 4 项实质修订均经本轮或既有独立回执验收，其中 EVA-02 v2 经纠错补入并实际读回。

- 日期与来源：实际取得并比对 [CS 原公告](https://web.archive.org/web/20230323010013id_/https://arxiv.org/list/cs/new)，页头 Thu 23 Mar；SHA-256 `fd5cc9b532dbb9316a2857000395c3edde1292107d1944eb15806d09f52092ae`，New 1–290、Cross 291–325、Replace 326–504，批内题名和位置与首发及替换回执对应。复用[首发准入](ADMISSION_COORDINATOR.md)；日期不因抓取或后来刊发移动。DataCite 713 是辅助登记有界取样，不是 504 的交集数或逐项候选，精确窗小数尾段响应未恢复也不损原榜的直接证据。核过机构切片、[官方插件公告](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)与作者放行条件；公告为北京时间下一日，今日不采用 RSS 当地午夜代首次在线。Sparks 只用稳定的 arXiv 事件及非操作性版本评价，不以微软题录字段冒充可读全文。
- 逐项读确版的核心机制及下面的评价条件/反侧，复用已通过日期，不重拉全部作者附件或比较所有版本。Books 已有覆盖按实际 Ch23 区域/全局表征、Ch24 采样依赖与局部写状态、Ch26 动作建议与安全提交、Ch49 可执行精度/回放、Ch66 评估对象与评价人口核对；未发现为本日报需要新写的章段。

| 当前候选 | 独立核过的证据、不得扩大之处 |
| --- | --- |
| [MV-MR](https://arxiv.org/pdf/2303.12130v1#page=6) | Tables1/3/5：先在各座标系内部得到样本间距离再匹配；74.5 对 73.2 是线性读出，10% 有标微调同为 79.4，VOC07 有反侧。非学习锚与教师成本分开。 |
| [Efficient Feature Distillation](https://arxiv.org/pdf/2303.12145v1#page=7) | Table6：纠正区域选择后 novel 24.6→30.4，base 56.9→55.7；不以骨干或类别个数相同便同训练配方。 |
| [Text2Motion](https://arxiv.org/pdf/2303.12153v1#page=7) | Fig.4/6：语言提出、低层可行性和目标判断是三个验收点；六个 TableEnv 条件各十种布置，简单任务并未普赢，不认证物理场地。 |
| [MAGVLT](https://arxiv.org/pdf/2303.12208v1#page=6) | 447M 的 16.93/12.08 FID 与 8.12 倍是受测 T2I 单配置；I2T 不同，输出/迭代/工作数分开，未披露同口径线上负载或推断硬件。 |
| [Locally Conditioned Diffusion](https://arxiv.org/pdf/2303.12218v1#page=8) | 目标区域按投影分配文本条件，再对共享 3D 变量施加监督；Table1 的 B/16 31.5→54.3 与 L/14 28.53→29.8 属不同评价器，非几何真值。 |
| [SALAD](https://arxiv.org/pdf/2303.12236v1#page=8) | Table2：部件空间与内在样式在两段生成；椅类 FPD 有益而 reverse-MMD CD 不占优，不称各视角无损。 |
| [SUPMER](https://arxiv.org/pdf/2303.12314v1#page=8) | Table3 69.7/88.0 与各去组件对照不是单因素定律，五个种子对应作者 few-shot 域，额外任务构造仍有成本。 |
| [NUWA-XL](https://arxiv.org/pdf/2303.12346v1#page=7) | Table1 在 FlintstonesHD 128/1024 帧的定制文本条件比较为 453/26 秒，不等服务性能；256 分辨率的费用及 FVD 反侧、层间依赖不丢。 |
| [Unaligned Text for Sequential Videos](https://arxiv.org/pdf/2303.12370v1#page=6) | Table1 的同骨干三数据集提升含时间顺序假设；Table2 下游任务的不同监督协议不合并；不能用 AUC 认证每一句与画面都匹配。 |
| [Kernel Launcher](https://arxiv.org/pdf/2303.12374v1#page=7) | §4.4 的公开选择口径为同 GPU→同架构→尺寸近邻→空/缺文件默认，非强制等 dtype 全合同或默认直接跑最快；受测环境的 NVRTC/CUDA/驱动分清。 |
| [EDGI](https://arxiv.org/pdf/2303.12410v1#page=7) | Table1 旋转外推与常规 conditional 任务反向，100 episodes 的环境归一回报非实机保证。 |
| [CLIP²](https://arxiv.org/pdf/2303.12417v1#page=7) | Table1 非 ensemble 61.3 对同 TP 的 56.9，另有类别反退；Table6 ScanObjectNN zero-shot 是独立对象测试，不能替场景配准或直接空间真值。 |
| [BiCro](https://arxiv.org/pdf/2303.12419v1#page=7) | Table1 Flickr30K 60% 随机错配下双向 R@1 上升，但 I2T R@10 94.0→93.8；合成错配人口不代表网络数据脏配，软监督不自证正确。 |
| [Is BERT Blind?](https://arxiv.org/pdf/2303.12513v1#page=8) | Table1 具体性/非视觉事实的方向可相反，MLM 与相似度读头、底模数据和架构共变，不能归因于有没有视觉预训练。 |
| [MEGA](https://arxiv.org/pdf/2303.12528v1#page=12) | Fig.15 读到 XNLI 逐语 TULRv6 的结果，ar/vi/hi 对无翻译次优 DV003 的反例成立；不同监督系统及翻译语义/成本不能抹平。 |
| [Q-HyViT](https://arxiv.org/pdf/2303.12557v1#page=8) | Table1 的受测 1.3M 模型 68.45/68.91/42.23；部分浮点不算 fully quantized，桥接重构不授其他 GPU/LLM 时延。 |
| [CIM](https://arxiv.org/pdf/2303.12670v1#page=5) | Table1 的裁剪策略收益不同，89.48 等仅适用所列期望匹配与教师预算，未从对照推出像素监督皆无用。 |
| [Pix2Video](https://arxiv.org/pdf/2303.12688v1#page=7) | Table2 的 latent 更新稿图文分 0.2893→0.2891、Pixel-MSE 371.18→228.62；不能混合这些轴，也不从固定生成先验推出零额外前/反向成本。 |
| [Sparks](https://arxiv.org/html/2303.12712v1#S1.F3) | 只核同一绘图任务和稿中按开发版本分开的输出对照，未扩读或取操作性内容；没有制造内部因果、独立统计或模型谱系。 |
| [VLM Temperature Calibration](https://arxiv.org/pdf/2303.12748v1#page=4) | Table1 的 ViT-H/14、LAION-2B 3.67/2.47/0.88 分别是无校准、ImageNet 辅助温度和目标标签拟合；不能称完全无标签或同放行策略。 |
| [Can We Trust ChatGPT Evaluation?](https://arxiv.org/pdf/2303.12767v1#page=9) | Tables1/2 同提示、不同时间产品的差异是行为漂移警告；不是权重冻结的实验，更不提供私有训练数据血缘或因果。 |
| [FeatureNeRF](https://arxiv.org/pdf/2303.12786v1#page=7) | Tables1/2 的不同教师替换导致椅部件指标变号，测可读语义与渲染；不称扩散或 CLIP 教师普遍优越。 |
| [Instruct-NeRF2NeRF](https://arxiv.org/pdf/2303.12789v1#page=8) | Table1 同一场的视图优化可增加跨帧读数 0.9191 而文字方向不超逐帧；保留未编辑区域、视角遮挡和反复优化的费用。 |
| [GPTQ v2](https://arxiv.org/pdf/2210.17323v2#page=13)、[SparseGPT v3](https://arxiv.org/pdf/2301.00774v3#page=8)、[加权 ELBO v2](https://arxiv.org/pdf/2303.00848v2#page=7) | 复用[三项独立确版](REVISION_INDEPENDENT.md)，读回新旧指标与有限条件。Ch24 实际 `SF-2023-ARXIV-2303-00848` 段确写归一连续项、端点原子、常数权反例以及权重/抽样分责，[03-04 写后](../daily-20230304/ELBO_POST_INDEPENDENT.md)通过；本日分开更正 `sech(λ/2)/(2π)`，未重写本机制。 |

排除层抽检：VideoFusion 新稿 §4.5 对照不变；UPRISE 题意反转脚注移位不算新损失；Min-SNR v2 增仓链接非方法，早 tag 无训练实现，资料首公开保留；SVDiff 两版的 LoRA 对照和 delta 大小的实质已在；Anthropic 同期索引与 Google/Meta 新闻不得补成全量。原始宽表不作 504 条全文确认。**新影响性差额** [EVA-02 v1 Table2/§2.1](https://arxiv.org/pdf/2303.11331v1#page=3) 与 [v2](https://arxiv.org/pdf/2303.11331v2#page=3) 的表和 +1.1 数值不变但将 JAX 初始化改明 `xnorm`（Xavier normal）；[v2 Appendix A.1](https://arxiv.org/pdf/2303.11331v2#page=10)还明确该选择用于 TrV 的 MHSA/FFN。按版本可复现性纳入，只记披露变化，不断言原实现或实际实验改变，不复制标准差印式。Ch17 初始化已涵盖，一并确认仅报告。

修后读回：[03-24 实际正文](../../24/README.md)中已用四替换和 27 家族计数，EVA-02 表及正文仅采初始化披露、保持 83.9→85.0 与整体 85.6 的口径，清楚不声称重训、不同权重或完整工件复现；不写 Books。§5 的机构目录、已另归日的 OpenAI 社区公告、具名未确日期及辅助登记尾段互不代证，不阻塞其他材料；仅需作者以独立签字回填最终状态并重跑 V3 校验。
