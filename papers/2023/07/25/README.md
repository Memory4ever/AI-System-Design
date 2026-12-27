# Daily Research — 2023-07-25

**规范：** V3
**窗口：** 2023-07-24 ～ 2023-07-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T14:31:57+08:00

## 1. 结论

已读同期 CS 433 条、eess/stat 各 73 条的公告，合并为 483 条发现记录。本窗验收 24 个材料家族：21 个首发、3 个重要修订；[首批五项](../_sources/daily-20230725/FIRST_BATCH_INDEPENDENT.md)与[后批 19 项](../_sources/daily-20230725/FOLLOW_ON_INDEPENDENT.md)均已有非作者必要证据回执。Chrion 的 Ch49 单段已整合并通过[独立写后复核](../_sources/daily-20230725/BOOKS_POST_INDEPENDENT.md)。机构历史索引的缺失和 CodeGeeX2 日期冲突已隔离，不作零命中或完整覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,487 项，本窗 0；[两份 Research 回放](../_sources/daily-20230725/DISCOVERY.md#机构实际读回)同为旧策展头部 | 受阻 | 需要本窗可裁 Research 列表或具名作者全文，不把 RSS 当全部研究 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现行页，旧 Research/News 精确 CDX 空；实核 Claude 2 07-11 和 07-26 的具名邻界均不在窗 | 受阻 | 缺同期 Research 目录或具名原件，不能写无命中 |
| SRC-GOOGLE-AI | [Google Research 七月](https://research.google/blog/2023/07/)07-23 ICML 汇总与 07-26 两侧；DeepMind 实读同期附近官方博客，Pubs 存档仅有窗外指针 | 受阻 | 缺可裁 Google Pubs 页或本窗新技术正文；会期及汇总不代首发 |
| SRC-META-AI | [当窗 FAIR 06:34Z 原页](https://web.archive.org/web/20230724063419id_/https://ai.meta.com/research/)为无日期的六条精选卡，窗后 19:46Z 同序；Newsroom 日期接口空 | 受阻 | 缺 FAIR 日级目录或具名同窗研究正文 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/blog/)和[原仓](https://github.com/QwenLM/Qwen)记录 7B/Chat 的 08-03 边界；同期精确 CDX 空 | 受阻 | 缺早期机构技术目录，不把开源发布日当全部历史 |
| SRC-DEEPSEEK | [主站](https://www.deepseek.com/)和 [Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)为当前可读材料；同期 CDX 空，仓 API 403 | 受阻 | 缺实证的 07-24 旧技术索引或具名原件 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)与 [MoonshotAI 仓目录](https://github.com/orgs/MoonshotAI/repositories)现行可读，未恢复当窗历史目录 | 受阻 | 缺旧发布日级页或具名原件；不从现存仓外推 |
| SRC-TENCENT-HUNYUAN | 受阻：用户暂停，未查任何入口 | 受阻 | 不另找替代入口 |
| SRC-ZAI | [Research 与 CodeGeeX2 具名版本](../_sources/daily-20230725/DISCOVERY.md#机构实际读回)实核。回填标签 07-24 与完整内容的 UTC+8 日期 07-25 冲突；早 HF 记录只是许可占位 | 受阻 | 缺同期目录，或精确在窗内的实质公告/制品以重开此项 |
| SRC-BYTEDANCE-SEED | [官方年回填](../_sources/daily-20230725/DISCOVERY.md#机构实际读回)同年论文 11、博客 0，无下一页；仅此回填索引本窗 0 | 受阻 | 缺 2023 同期原目录或具名作者正文，年回填非历史搜全 |
| SRC-BAIDU-ERNIE | 实读[博客现行页](https://ernie.baidu.com/blog/zh/)；[develop 当窗附近筛选](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-23&until=2023-07-26)回显无提交 | 受阻 | 缺同期 ERNIE 发布记录或具名作者稿，不由单分支推全机构 |
| SRC-XIAOMI-MIMO | [团队初代报告](https://arxiv.org/abs/2505.07608)与[公司发行披露](https://xiaomi.gcs-web.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)给出 2025-04/05 边界 | 不适用 | 只限注册 MiMo 产品线，不代表其他小米研究 |
| SRC-MINIMAX | [中、英、Agent Tech 与仓入口](../_sources/daily-20230725/DISCOVERY.md#机构实际读回)实际读回，旧博客路由精确 CDX 空 | 受阻 | 缺本窗技术历史目录或具名原稿 |
| SRC-ARXIV | [同期三份原榜](../_sources/daily-20230725/DISCOVERY.md#官方公告)读到末项，完成注册主题查漏、必要题摘及[定点替换版差](../_sources/daily-20230725/DISCOVERY.md#后批版差与停点) | 已检查 | 只限三份公告和约定主题；候选证据已分批独核，来源范围、停点与排除仍待日级独立验收 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UP-DP](https://arxiv.org/abs/2307.11227v1) | 2023-07-24 | 先用冻结图文模型的联合表示重选标注池，把表示选择与下游 probe 分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#post-training-data-selection-是当前-policy-的在线控制环)已有标注候选覆盖选择、原池/选后池/独立留出分验；仍保留该日独立探针反侧 |
| [Chrion](https://arxiv.org/abs/2307.11339v1) | 2023-07-24 | 改变 ONNX 推理图算子的 CPU/GPU 落点，把延迟优先与显存优先作为不同目标；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置)单段，[独立 POST 通过](../_sources/daily-20230725/BOOKS_POST_INDEPENDENT.md) |
| [Moment Probing](https://arxiv.org/abs/2307.11342v1) | 2023-07-24 | 用特征矩而非只用首阶池化或 CLS，分开比较读出和同时调主干两种分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留固定主干的历史读出对照，不把这些架构和数据集结果写成普遍规则 |
| [What can a Single Attention Layer Learn?](https://arxiv.org/abs/2307.11353v1) | 2023-07-24 | 固定随机 Q/K、学习 value 侧，约束单层的可学习函数类及带偏随机特征的影响；2 + 1 + 3 = 6 | 标准完成 | 仅报告：是特定随机 ReLU 构造的函数类结论，不是普通 softmax 自注意力的性能或表达契约 |
| [Subject-Diffusion](https://arxiv.org/abs/2307.11410v1) | 2023-07-24 | 在训练阶段学粗位置和细参考条件的分工，推理时不为每个参考重做微调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留一次训练和单/双对象反侧；不重复写通用条件分工，不扩展到身份使用 |
| [Diffusion Sampling with Momentum](https://arxiv.org/abs/2307.11118v1) | 2023-07-24 | 分开少步高阶积分的稳定区和收敛阶，用阻尼扩大稳定区但保留质量反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有用范围依赖 solver、引导强度与步数，历史对照不替现行验收 |
| [DPM-OT](https://arxiv.org/abs/2307.11308v1) | 2023-07-24 | 用需驻留样本的半离散传输跳过部分逆扩散步骤，换取较少 NFE；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限无条件生成和额外制备/存储开销，不作为默认 sampler |
| [GIST](https://arxiv.org/abs/2307.11315v1) | 2023-07-24 | 先制备类别文本候选，再按图匹配而不是整类共用一个标签描述，把弱监督配对与现成分类原型分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对和标注授权、费用独立；不采专业领域结果 |
| [How to Tidy Up a Table](https://arxiv.org/abs/2307.11319v1) | 2023-07-24 | 把语言给出的物体关系与视觉评价给出的落点偏好拆开，在仅检测碰撞之外给出下一层控制信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟器内的偏好代理与质性反例，不外推真实控制 |
| [Count-MORL](https://arxiv.org/abs/2307.11352v1) | 2023-07-24 | 用离线状态—动作的覆盖计数给学习动态模型的 rollout 加保守约束，替代只用模型分歧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表格假设与连续近似计数分开，非真实世界风险保证 |
| [Batching for Green AI](https://arxiv.org/abs/2307.11434v1) | 2023-07-24 | 同到达率比较每图 GPU 能耗与最坏响应，具体架构反例改变批量规则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测为固定批次和图像模拟请求，不迁移成连续解码的阈值 |
| [Strip-MLP](https://arxiv.org/abs/2307.11458v1) | 2023-07-24 | 将下采样后的跨位置混合从单行列推进到组内/跨组条带，区分感受范围和实际吞吐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像固定网格的消融不推一般 token mixer |
| [Temporally Rescaled Error](https://arxiv.org/abs/2307.11462v1) | 2023-07-24 | 区分位置损失与历史跨度的隐含权重，保更远依赖准确率与更慢优化的边界；2 + 1 + 3 = 6 | 标准完成 | 仅报告：线性泛函定理不能直代任意长序列模型 |
| [KD³](https://arxiv.org/abs/2307.11469v1) | 2023-07-24 | 无原训练集时把替代池的选择偏差与师生特征/分类头的对齐分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：使用公开替代数据和教师，非无数据、隐私或任意 OOD 保证 |
| [Model-Splitting Allowed Federated Edge Learning](https://arxiv.org/abs/2307.11532v1) | 2023-07-24 | 同时选择客户端切层与参数服务器计算配额，检查同步轮次中哪侧成为慢端；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知链路与小分类负载，不代表真实边端净收益 |
| [ETRIS](https://arxiv.org/abs/2307.11545v1) | 2023-07-24 | 视觉与语言冻结骨干之间插入跨模态适配分支，区分适配器参数和密集预测解码器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 mask 性能和可训参数变化，不直接代表显存或延迟 |
| [R-FAST](https://arxiv.org/abs/2307.11617v1) | 2023-07-24 | 将去中心异步参数更新与可补记遗漏贡献的梯度追踪分开，改变慢节点环境的比较口径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定通信假设与单机多 GPU 仿真，不写为广域容错 |
| [OMIGA](https://arxiv.org/abs/2307.11620v1) | 2023-07-24 | 在联合行为因子分解与值混合约束下，把全局离线约束写进本地值学习，区分任意本地惩罚与等价分解；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限离线协作、值函数分解与一般模拟控制实测，不转用到 LLM Agent |
| [CLIP with Visual Descriptions](https://arxiv.org/abs/2307.11661v1) | 2023-07-24 | 把类别的视觉文本原型池与少样本可学的原型组合分开，旧类上学的组合在新类另验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留旧类/新类异向与原型制备成本，不写成生成描述普遍可信 |
| [Minibatching and Curvature-Aware Optimization](https://arxiv.org/abs/2307.11684v1) | 2023-07-24 | 以 optimizer×batch 联合设计读典型峰值、失败尾部和达到峰值的时间，不把单项冠军当总体更好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小分类任务的选点与裁剪敏感结果，不签最优 batch |
| [SGD with Sliced-Wasserstein Loss](https://arxiv.org/abs/2307.11714v1) | 2023-07-24 | 对非光滑生成模型损失把插值轨迹的有限时间近似和长程临界集合分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定步长族取极限与附加噪声/投影条件，不推训练最优 |
| [多说话人 WER 修订](https://arxiv.org/abs/2211.16112v2) | 2023-07-24 | 重要修订：v2 修正 MIMO WER 在 Fig.1c 的玩具例计数，补 SURT 的输出适用性；不重复评分 | 深入完成 | 仅报告：修的是例子和比较对象，不改评测系统的度量合同 |
| [SPD 动量/自然梯度修订](https://arxiv.org/abs/2302.09738v5) | 2023-07-24 | 重要修订：v5 加 Lion 和新的视觉模型对照，同时调整可比基线条件；不重复评分 | 深入完成 | 仅报告：对照加强，不是无逆矩阵更新新首发或低精度效率结论 |
| [BDIA-DDIM 修订](https://arxiv.org/abs/2307.10829v2) | 2023-07-24 | 重要修订：v2 把原 v1 特例作为正文默认式，并改变 EDM 对照结果；不重复评分 | 深入完成 | 仅报告：保留公式适用域和新旧实验口径；不以数值求逆等同源图像或质量 |

## 4. 证据与知识整合

### [UP-DP](https://arxiv.org/abs/2307.11227v1)

[v1 §3.1–3.2、§4、Table 1](https://arxiv.org/pdf/2307.11227v1#page=8) 在冻结 BLIP-2 上学习提示和选池，再取各簇的代表交标注；以同标注预算监督训练另一个冻结 CLIP 视觉编码器上的线性头。USL-I/USL-M 对照选择表示，USL-M/UP-DP 共用联合表示而改代表选法。EuroSAT 受益但 Caltech101 混合，不能用总均值盖过反侧；最下一行 BLIP-2 zero-shot 不是 CLIP probe 控制组。选池不读标签不等下游无监督，也不省掉表示、选池和人工标注的成本。[Ch27 近邻段落对读](../_sources/daily-20230725/BOOKS_PRE_PROPOSAL.md#不改-up-dp)后仅保留为有限的独立下游反证。

### [Chrion](https://arxiv.org/abs/2307.11339v1)

[v1 §3 Eq.2、§§6.2–6.4、Tables 6–7、Fig.10](https://arxiv.org/pdf/2307.11339v1#page=10) 把跨 PCIe 的传输计入后继算子的可开始时间，并跟踪前驱就绪。§5 是实现，不是实测。Table 6 的基准 LSTM（12 层、batch 8、I/O 64、序列 96）在纯 GPU 为 59.3 ms / 1643 MB，纯 CPU 为 70.6 ms；延迟优先为 52.0 ms / 948.1 MB，显存优先为 58.4 ms / 629.0 MB，两端收益来自不同计划。Table 6 中 batch 16 或 I/O 128 的延迟优先反而比纯 GPU 慢。Fig.10 单独扫放置偏好，基准超过其测试拐点后会慢于纯 GPU。§6.4 Table 7 是另一组多模型负载：延迟优先的 SLO 违约率 1.2% 对纯 GPU 的 3.4%，显存优先换入换出归零却有 4.2% 违约，不能移用到单图实验或外推到 LLM 服务。

[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置) 已有依赖边、传输和静态放置；[独立 PRE](../_sources/daily-20230725/BOOKS_PRE_INDEPENDENT.md)后唯一落盘段只补按加权代价搜索候选、在实测满足单图延迟上限的候选中选显存工作点，明确不是全局约束最优。位置为 Tessera 后、HeteroLLM 前，`SF-2023-ARXIV-2307-11339`；[独立 POST](../_sources/daily-20230725/BOOKS_POST_INDEPENDENT.md)已实读新增段及直接两侧，确认全费用和单图/多请求边界保留。

### [Moment Probing](https://arxiv.org/abs/2307.11342v1)

[v1 §3、Tables 2/4](https://arxiv.org/pdf/2307.11342v1#page=8) 在冻结视觉主干上比较一阶和近似二阶读出。Table 4(a) 的原始 GCP 单用不胜 CLS，CLS+GAP 比 CLS 还低；作者的 MHC3 二阶近似与 CLS 结合较有用，不是堆更多统计量就提升。表中的参数量也随读出变化。MP+ 另训主干上的 PSRP 适配参数，不能拿其 Table 2 结果归因于 probe 单改；少量矩也不复原完整特征分布。

### [What can a Single Attention Layer Learn?](https://arxiv.org/abs/2307.11353v1)

[v1 §§2–4、Theorems 2–3](https://arxiv.org/pdf/2307.11353v1#page=4) 用单位范数输入、固定随机 Q/K、ReLU 打分、对 keys 的均值聚合及可训 value 侧的标量输出，把该层变成受限随机特征读出。Theorem 2 控制满足目标函数复杂度条件时的有限 head/sample 超额风险，头与样本均需付费；Theorem 3 在对应假设下另分析偏置随机特征，不是任意偏置都会提高泛化。结论不覆盖普通 softmax、自学习 Q/K 或任意层堆叠。

### [Subject-Diffusion](https://arxiv.org/abs/2307.11410v1)

[v1 §§3–5、Table 3(a)/(d)](https://arxiv.org/pdf/2307.11410v1#page=12) 将粗空间位置与细参考表示分开，用自动标注和统一训练换不逐件微调，每个普通对象仍需参考。加框坐标条件在双对象的 DINO/CLIP-I 从 0.464/0.687 到 0.506/0.696，单对象从 0.732/0.810 到 0.711/0.787；这里是条件消融，不是单/双对象训练比例消融，CLIP-I 双体差取原表的 0.009 而非正文印作 0.09。分对象数和度量判读，不因双体净增就推任意多物体或单体保真；不采用身份冒用或规避流程。

### [Diffusion Sampling with Momentum](https://arxiv.org/abs/2307.11118v1)

[v1 §§3–5、Figs.7–12](https://arxiv.org/pdf/2307.11118v1#page=8) 用重球动量及保较高收敛阶的广义分支调整多步 solver 的稳定性，而非重训去噪器。Fig.7/8 的极值幅度是固定 seeds/prompts 的 160 张样本代理，跟 Fig.9/10 的 FID 人口不同。DiT-XL 上少于十步时广义分支能优于 PLMS4，但较强阻尼的 HB 0.8 反而可能恶化 FID；更低幅度也不自动等更好图像。稳定区来自指定数值分析模型，不证明任意生成 ODE 轨迹或少步端到端加速。

### [DPM-OT](https://arxiv.org/abs/2307.11308v1)

[v1 §§3–4、Tables 1–3、Limitations](https://arxiv.org/pdf/2307.11308v1#page=5) 用半离散 OT 将先验噪声直接映射到由加噪训练样本支持的中间状态，再用预训 NCSNv2 完成后半段。表的 NFE 是网络调用数，作者在 CIFAR-10、CelebA、FFHQ 的无条件实验报告少调用下仍有可用 FID；模式混合另用基于分类器的代理及视觉抽样，不能当真实模式标签。样本持久化、映射制备和取回费用不在 NFE 中，且本文没测条件生成，不能把少调用写成通用端到端净速。

### [GIST](https://arxiv.org/abs/2307.11315v1)

[v1 §3、Fig.2、§4 Tables 2–4](https://arxiv.org/pdf/2307.11315v1#page=6) 用类别约束保留称谓，再以冻结图文表示替各训练图选候选句，供第二阶段图文对比微调；与只给类别文本原型加属性不同。Flowers-102 五样本 top-1 为 97.88 对纯模板对比训练 FLYP 的 97.80，单样本 CaFo 的 86.50 高于 GIST 的 85.63。几样本用三组训练样本，full-shot 用测试重抽样，方差口径不同。描述生成/核查、配对和重训都收费；受类标签约束的匹配不是免费的人工图注或保真证明。

### [How to Tidy Up a Table](https://arxiv.org/abs/2307.11319v1)

[v1 §§II–III、Fig.4、Fig.7–9](https://arxiv.org/pdf/2307.11319v1#page=4) 用语言提出关系，再用图像评分给出可行候选的偏好：以人工收拾好的初始布局和模拟随机游走的先后作为弱排序标签。比较直接语言提出绝对坐标、语言加碰撞检测、语言加视觉评分，简单杯子例第一基线也有效，复杂例中仅碰撞通过仍可能布局不整齐。训练标签有种子布局和“先前更整齐”的假设，碰撞/评分/搜索分别付费；PyBullet 可指定对象和坐标，质性例不证真人偏好或真实机器人的执行可靠性。

### [Count-MORL](https://arxiv.org/abs/2307.11352v1)

[v1 §§3–5、Tables 1–2](https://arxiv.org/pdf/2307.11352v1#page=9) 把离线覆盖程度用作模型想象轨迹的保守信号。表格模型的状态—动作访问计数与连续实验中 learned hash 的近似桶计数分开，理论误差界不直接保证近似桶。D4RL 以最后五次迭代的归一分数在五个 seeds 上汇总，Hopper/Walker2d 的 Random 数据上 MOReL 更好，部分既有结果转引且 rollout 长度与惩罚另调。表示学习、计数和搜索都付费，不把模拟成绩当安全部署或已消除 OOD 偏差。

### [Batching for Green AI](https://arxiv.org/abs/2307.11434v1)

[v1 §§II–IV、Fig.2](https://arxiv.org/pdf/2307.11434v1#page=4) 单 GTX 1080、五个预训视觉分类模型，固定频率模拟到达，比较凑满批次和设备一空闲就提交现有队列。Fig.2 的横轴是每图 GPU 焦耳、纵轴是最慢端到端响应，不是吞吐或 p99。DenseNet 在其配置偏小批，ShuffleNetV2 每图能耗大致不变；低到达时凑批等待，高到达时也可能因服务能力不足而积压。总请求数相同使低频测试墙钟更长、包含更多待机功耗，只同频率比；整机能耗和生成服务不在测量范围。

### [Strip-MLP](https://arxiv.org/abs/2307.11458v1)

[v1 §§3–4、Tables 5/6/8](https://arxiv.org/pdf/2307.11458v1#page=7) 以跨条带交换和行列级联扩大低分辨率网格内的交互。Table 8 的同基体级联比并行在 Caltech101 为 92.09 对 91.61，同时算量从 6.65G 到 6.83G；Table 6 加宽到 5 没优于 3。单 V100 上 Table 5 的 Strip-MLP-B 和 Wave-MLP-B 均 83.6%，前者 FLOPs 更少却 300 对 341 img/s。布局移动、硬件核支持和并行度不因少 FLOPs 消失。

### [Temporally Rescaled Error](https://arxiv.org/abs/2307.11462v1)

[v1 §§3–4、Theorems 3.2/3.3、Figs.2–5](https://arxiv.org/pdf/2307.11462v1#page=6) 在连续、线性、时不变、因果、正规泛函的构造下，有限时间平均使短滞后记忆误差累积更多；仅正权重不自动消除这个偏置，重权可缓解。归一对照的复制任务中，较强加权可提高远距成功率，也使 S4 初期较慢；LCSTS 的 Table 3 是训练 ROUGE-1，不是测试泛化。要另按滞后切片和训练预算检查，不由权重更大推出一般模型更有记忆。

### [KD³](https://arxiv.org/abs/2307.11469v1)

[v1 §3、§4 Tables 1–2](https://arxiv.org/pdf/2307.11469v1#page=6) 冻结教师，用师生响应动态选择替代样本，并单列分类头共享、特征及分布扰动对齐。用 ImageNet 下采样充当多种原训练集的替代池；CIFAR-10 的 ResNet34→18 得 95.21，最高替代数据基线 94.84、原数据 student 95.20，是特定池和两种不同权限，不能合成净收益。多个操作同变，消融支持局部贡献而非唯一原因；蒸馏耗老师前向、外部数据和学生训练，不签教师知识无损或真实 OOD。

### [Model-Splitting Allowed Federated Edge Learning](https://arxiv.org/abs/2307.11532v1)

[v1 §§IV–VI、Figs.7–12](https://arxiv.org/pdf/2307.11532v1#page=10) 同步轮次由最慢客户端限制，将激活和反传通信、客户端本地算、服务器尾段计算同时建模，允许各客户端不同切层。59 层 EfficientNetV2/MNIST、异质客户端参数；Fig.7 的示例在较浅切点由中间张量传输主导，较深点由本地算主导，另实验再共同分服务器预算。查找借回归近似，原离散问题不保证全局最优；没有验证在未知链路、非 IID 人口或端边硬件上总收益。

### [ETRIS](https://arxiv.org/abs/2307.11545v1)

[v1 §3、Tables 1–3/6](https://arxiv.org/pdf/2307.11545v1#page=6) 把交互移入冻结图像和文本骨干之间的可训 Bridger，并将空间缩放/回写和分层解码分开。Table 1 的 CLIP ResNet-101 在 RefCOCO+ testB 为 52.79，低于 CRIS 53.68；其余格局部改善。Table 1 的 1.94M 是可训骨干相关参数，不是总参数；Table 3 将解码器算出，特征保存和密集解码仍付费。仅对相关分割协议，不外推任意 VLM 表示或端到端运行收益。

### [R-FAST](https://arxiv.org/abs/2307.11617v1)

[v1 §§III–VI、Theorems 1–2、Table 1](https://arxiv.org/pdf/2307.11617v1#page=12) 在共享根等图条件和有界的异步激活/延迟假设下，用梯度追踪和邻居累计量保留漏接消息的影响；这里的鲁棒不是节点失信或无界断连。八 RTX 2080 Ti 单机、ResNet50、随机 500 类 ImageNet 子集、batch 32/进程、90 epochs。加一张模拟慢卡后，R-FAST 703→712 分钟、准确率 79.12→79.11，Ring-AllReduce 1341→2250 分钟但为 79.43；不是相同质量阈值的倍数。同步/异步基线拓扑不同，测试丢包为模拟，不能代真实网络、多租户或大模型收敛。

### [OMIGA](https://arxiv.org/abs/2307.11620v1)

[v1 §§4–5、Table 1/Fig.1](https://arxiv.org/pdf/2307.11620v1#page=8) 以联合行为的因子分解和带权值混合，把全局分布约束转为相应的局部值正则，只从数据内学习。局部正则不是忽略其他代理：混合权重仍把各局部值连接到全局。一般模拟控制的 Table 1 用五个 seeds；Hopper expert 的波动大，Ant medium-replay 中 ICQ 数值更高，不能只引优胜格。训练数据的共同覆盖和结构假设、训练额外值网络与独立测试均不可省；不采游戏操作或实物控制结论。

### [CLIP with Visual Descriptions](https://arxiv.org/abs/2307.11661v1)

[v1 §3.2–3.3、§4、Tables 1–3](https://arxiv.org/pdf/2307.11661v1#page=7) 将冻结 CLIP 的类别文本由单模板换为视觉描述集合；zero-shot 对描述平均，另一路用 base 类的 16-shot 监督训练轻量合成权重，在无重叠类集合上评价。Table 3 中注意版本平均 base/new 为 82.12/74.20，CUB 的新类 71.3 不及 CoCoOP 74.1，不能用平均调和分反签各域迁移。类名、描述制备、编码与少样本训练都付费；比较也不代表语言模型接入了真实检索，描述准确性须另验。

### [Minibatching and Curvature-Aware Optimization](https://arxiv.org/abs/2307.11684v1)

[v1 §§4–6、Tables 1–3](https://arxiv.org/pdf/2307.11684v1#page=6) ResNet18 从头训 CIFAR-10，一次一张 V100、最多 100 epochs，比较 SGD、L-BFGS 和 FR 非线性共轭梯度。随机从各自超参笛卡尔积取配置，响应是每次训练的峰值测试准确率，非事先选定同一时间/质量。主 ANOVA 去掉近随机的 10–15% 异常结果（FR batch 5000 尤多），附录有未裁版本；Table 3 中 batch 100 的 L-BFGS 中位到自身峰值时间约为 SGD 1.7×，不是同等质量下加速。保留失败尾部和超参/重启成本，不认普适最优 batch。

### [SGD with Sliced-Wasserstein Loss](https://arxiv.org/abs/2307.11714v1)

[v1 §§3–5、Theorems 1–2](https://arxiv.org/pdf/2307.11714v1#page=9) Theorem 1 在网络、输入/目标测度和随机抽样正则假设下，固定步长的轨迹族随步长趋零，插值在有限时间趋近一组微分包含解；不是固定非零步长时每条轨迹收敛。Theorem 2 另加投影、绝对连续扰动及更严格的输入/映射条件，才对长程接近广义临界集合下结论；临界点不等全局解，也不证明一般连续输入或实际生成质量。

### [BDIA-DDIM 修订](https://arxiv.org/abs/2307.10829v2)

[v1 §3.3、§4.1](https://arxiv.org/pdf/2307.10829v1#page=6) 已有一般权重的两状态更新及其在权重为 1 时的时间对称说明；[v2 Definition 1、Eq.26/28、Lemma 1、§5.1 和 App.A](https://arxiv.org/pdf/2307.10829v2#page=7) 将该特例提升为正文默认，带权式留在附录。所谓精确是固定状态、网格及模型输出语义下的离散反向更新，仍受浮点误差，不是对连续轨迹或原像素的保证。CIFAR-10 NFE 35 的 EDM 对照 v1 为 1.85/1.82，v2 为 1.85/1.79；v1 §4.1 明说权重选择，v2 §5.1 未同样注明，不能把两版差值唯一归因。较早的 [改进采样同线稿](https://arxiv.org/abs/2304.11328v1) 与 [07-21 v1 公告](../22/README.md)分开，不由重叠备注推断作者关系或独立首发。

### [多说话人 WER 修订](https://arxiv.org/abs/2211.16112v2)

[v1 原图](https://arxiv.org/pdf/2211.16112v1#page=3)和 [v2 Fig.1c/Table 1](https://arxiv.org/pdf/2211.16112v2#page=3)均实际渲染。该五词示意在标注时序有误时，MIMO 的印刷计数从 1/5 更正为 2/5；asclite 0/5、ORC 与 cpWER 4/5 都没改，v2 另加 SURT 到输出适用性枚举。保留说话人归属、同一句换输出通道和时间错标的独立评价语义；这是更正一个评价反例，不把五词比例当真实 ASR 错率或性能数据。

### [SPD 动量/自然梯度修订](https://arxiv.org/abs/2302.09738v5)

[v4 §5、Tables 3–4](https://arxiv.org/pdf/2302.09738v4#page=9)已有分解预条件器与局部坐标更新；[v5 §5.2、Tables 3–4](https://arxiv.org/pdf/2302.09738v5#page=10)新增 Lion、新模型和各基线不同的正则/初始步长选取。v5 CIFAR-100 的 RegNetX-1.6GF 中作者 21.89% test error 低于 Lion 25.53% 但高于 SGD 21.629%；TinyImageNet-200 相同模型也有 SGD 34.38 优于作者 34.85 的反侧。120 epochs、batch 128、末十次迭代平均，非同墙钟选出最佳；更新不显式求逆也不能免去矩阵乘与调参费用，不能由准确率验证低精度效率。

## 5. 缺口与下一步

- **本窗终态保留项，来源：** §2 列出 11 个机构来源各自缺失的可裁历史目录或具名原件；实际读回与具体恢复入口见 [机构记录](../_sources/daily-20230725/DISCOVERY.md#机构实际读回)。只有取得能落在北京时间 07-24 的作者技术正文，或可独立裁窗的同期官方发布目录，才定点重开相应来源。空索引、后续回填和精选页不用于正面证据、Books 或无遗漏判断。
- **本窗终态保留项，CodeGeeX2 日期：** 旧 README 标 07-24；最早已见的实质模型仓提交为北京时间 07-25 00:16:50，GitHub 初始实质提交为 07-25 02:12:53，更早是许可占位。仅当取得能够证明 07-24 窗内已公开实质技术内容的作者公告或原始制品，才重开此项；不扩展本窗，也不用于本窗正面证据、Books 或无遗漏判断。
- SRC-TENCENT-HUNYUAN 保持暂停，仅用户授权后才恢复；不使用 Catchup 或替代入口。

## 6. 复核

复核者：主协调者（非报告作者）。

结论：通过

首批五项与后批十九项均核确版必要证据；Chrion 另核实际一段及邻接逻辑。从原榜复算窗前 678 与 CS 当窗 433 两份同指纹，eess/stat 各 73、三榜并集 483；OpenAI RSS 1,487 本窗零条仅限新闻，实际回读窗前后 Research 策展页和 FAIR 同期精选卡，不以此作历史覆盖。代表性排除按范围／证据抽查 CS #4/#13/#57/#134/#182 与 stat #5/#7/#18/#31；重要修订或早源查 #66/#143/#168/#190/#206/#326/#329/#402/#414/#428/#429、eess #52/#54，核具体边界及 CodeGeeX2 原件冲突。没有把其余宽榜或别日重新变成全文队列。结构校验通过。
