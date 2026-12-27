# Daily Research — 2023-03-14

**规范：** V3
**窗口：** 2023-03-13 ～ 2023-03-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:30:48+08:00

## 1. 结论

本窗找回 arXiv 实际 03-13 发布批，按主题筛查并独立验收 19 个家族：14 个 arXiv 首版、Alpaca 工件首发、4 个重要修订。GPU FaaS 体现权重驻留与排队的取舍；多模态实验区分训练监督、可见输入与读出；PTQ4DM 的新计时和校准反侧都受工作点限制。Alpaca 的首发不含模型权重和稳定微调代码。Books 已在 Ch24 整合一处校准输入与采样成本的边界，独立写后通过，另有两个已有覆盖判断。历史目录与具名公开证据缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 条按 UTC 半开窗口查完，0 条；近邻 Research 回放定点 | 已检查 | RSS 是可见切片，不是完整历史 Research |
| SRC-ANTHROPIC | [Research 近邻回放](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research)和 Claude 原发 03-14 界定具名结果 | 受阻 | 无同窗可读完整 Research/News 题录 |
| SRC-GOOGLE-AI | [Pubs 同窗壳](https://web.archive.org/web/20230312194614id_/https://research.google/pubs/)可读但精确 JSON 回放 404；[作者 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-12T16%3A00%3A00Z&published-max=2023-03-13T16%3A00%3A00Z&max-results=50)裁同窗实返 0、无下一页；DeepMind 近邻 Blog 首组仍为 2022-12 | 受阻 | Atom 只关掉该 Blog 切片；仍需同期可读 Pubs JSON、DeepMind 题录或具名原稿加日期 |
| SRC-META-AI | 官方 Newsroom 窗内唯一 Open Loop 政策项目，读核心说明后排除；[FAIR 旧 Publications](https://web.archive.org/web/20230315054853id_/https://research.facebook.com/publications/)近邻原件在窗外、精确窗 CDX 空 | 受阻 | Newsroom 与窗外目录均不替 FAIR 同窗论文列表 |
| SRC-QWEN | [通义千问官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)署 2023-04-11 | 不适用 | 不涵盖阿里其它研究 |
| SRC-DEEPSEEK | [现名 GitHub 组织](https://api.github.com/orgs/deepseek-ai)仅限 2023-10 之后的该入口；官网最邻近捕获只见 JS/Cookies 中间页 | 受阻 | 缺同期可读官网原题录，不能根据仓创建日判断官网存在情况 |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2) Moonshot 成立于 2023 年 4 月 | 不适用 | 不外推作者在此前机构的工作 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问或查询 | 受阻 | 仅用户解除暂停后才定点恢复 |
| SRC-ZAI | 现研究入口与 ChatGLM-6B 精确 README 和公开 12Z、15Z 事件流；HF 项目注册晚于本窗 | 受阻 | GitHub 具名工件缺可锁公开时间的原件；现页非历史题录 |
| SRC-BYTEDANCE-SEED | [当年官方接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类各 0、没有下一页；英中文现行页仅核入口 | 已检查 | 仅当前接口回填，不外推其他语言、地区或完整历史 |
| SRC-BAIDU-ERNIE | [精确窗仓提交查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-12T16%3A00%3A00Z&until=2023-03-13T15%3A59%3A59Z&per_page=100) HTTP 200 0 条 | 受阻 | 缺可读同期 Blog 或具名发布；仓不代公告 |
| SRC-XIAOMI-MIMO | [MiMo 项目入口](https://github.com/XiaomiMiMo/MiMo)定位至 2025 年路线 | 不适用 | 不外推小米其他研究 |
| SRC-MINIMAX | 英中文现行目录及现名组织元数据只支持具名入口限制 | 受阻 | 没有 2023-03-13 同期题录或可定位原稿 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20230313010349id_/https://arxiv.org/list/cs/new) `announced Mon, 13 Mar 23`，同页 New 208、Cross 59、Replace 166；按主题缩小发现队列并核精确版本 | 已检查 | 433 个条目、433 个去版本唯一 ID，是宽榜索引而非逐项审阅数；具体题摘/修订样本见[发现记录](../_sources/daily-20230314/DISCOVERY.md) |
| SRC-STANFORD-CRFM | [Stanford Alpaca 原发窗内回放](https://web.archive.org/web/20230313150221id_/https://crfm.stanford.edu/2023/03/13/alpaca.html)两份实物 `15:02:21Z`、`15:40:10Z`，作者署日 03-13；具名仓 15Z 公开事件补核工件 | 已检查 | 捕获与 Watch 只证原文/仓已可见，不是精确首次发布时间 |
| 补检：[DataCite](https://api.datacite.org/dois) | arXiv 机构当窗注册查询 3 页 300/300/35，到末页；原榜、精确版优先 | 已检查 | 不用作出版时刻、修订或撤回的替代证据 |

## 3. 候选与判断

Alpaca 已通过独立单项复核；另十四首版和四项修订经[首批准入](../_sources/daily-20230314/ADMISSION_COORDINATOR.md)后按限定证据整理，准入不代表证据终审。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Stanford Alpaca 首发](https://web.archive.org/web/20230313150221id_/https://crfm.stanford.edu/2023/03/13/alpaca.html) | 2023-03-13 | 用公开合成示范和固定小基座的 SFT 配方降低这条训练路径的取证门槛；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工件与受限实验增量，不新增已有示范质量和硬蒸馏机制 |
| [GPU-enabled FaaS v1](https://arxiv.org/html/2303.05601v1) | 2023-03-13 | 以权重驻留和预期排队选择 GPU，并用有界乱序换命中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CNN 函数冷加载对照，不增写 LLM 调度策略 |
| [Efficient RTRL v1](https://arxiv.org/html/2303.05641v1) | 2023-03-13 | 固定参数稀疏与活动稀疏分开约束在线梯度状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：事件 RNN 的分析和合成任务 |
| [Tag2Text v1](https://arxiv.org/html/2303.05657v1) | 2023-03-13 | 从图文配对挖标签，再以图像端标签指导生成和读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定词表弱监督的受限对照 |
| [Text-aware Attention Pooling v1](https://arxiv.org/html/2303.05681v1) | 2023-03-13 | 从预聚合变成每个图文式检索对的声音帧条件聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：音频排序对照，不改变离线候选与在线重排分工 |
| [Neural Graphics Accelerator v1](https://arxiv.org/html/2303.05735v1) | 2023-03-13 | 依存储访问与 MLP 计算分别配置加速单元，再融合周边核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：神经图形的模拟及 GPU 基线 |
| [Decomposed Diffusion Sampling v1](https://arxiv.org/html/2303.05754v1) | 2023-03-13 | 含已知观测算子的条件去噪，可将一致性解和生成先验分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：线性逆问题接口，不采用领域效果 |
| [GameFormer v1](https://arxiv.org/html/2303.05760v1) | 2023-03-13 | 解码各方候选时读上层的预测未来，而非仅看历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限开环及仿真证据 |
| [CLIP OOD v1](https://arxiv.org/html/2303.05828v1) | 2023-03-13 | 把固定特征、参考图库与标签权限拆为比较条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：正常视觉分布偏移，不当校准或安全保证 |
| [OADP v1](https://arxiv.org/html/2303.05892v1) | 2023-03-13 | proposal 的局部上下文与多粒度蒸馏不共一个损失接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：开放词表检测的实现及局部反侧 |
| [GECCO v1](https://arxiv.org/html/2303.05916v1) | 2023-03-13 | 按当前点状态投影并读取局部图像特征，取代固定全图条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相机已知时的点云证据 |
| [Latent Modality Structures v1](https://arxiv.org/html/2303.05952v1) | 2023-03-13 | 目标信息不对称时，强迫模态表示完全相同会损失可预测信息；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [均值间隔与配对关系](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#均值间隔与配对关系必须分验)，确版下界留日报 |
| [Communication-Critical Planning v1](https://arxiv.org/html/2303.06080v1) | 2023-03-13 | 在共享字典里传候选相关的成本与不确定性而非稠密感知；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控协同仿真及通信载荷估计 |
| [Exphormer v1](https://arxiv.org/html/2303.06147v1) | 2023-03-13 | 图注意力把原邻域、低度扩展边和全局节点分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图任务与边复杂度，不转成文本推理主张 |
| [UnFuSeD v1](https://arxiv.org/html/2303.05668v1) | 2023-03-13 | 先用目标域无标签聚类教随机初始学生，再用真标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：音频迁移和冻结读出切片 |
| [ReAct v3](https://arxiv.org/html/2210.03629v3) | 2023-03-13 | 重要修订：新模型、限定搜索及人类编辑示例；不重复评分 | 深入完成 | 仅报告：已有闭环之外只新增有限评测人口 |
| [CAV-MAE v3](https://arxiv.org/html/2210.07839v3) | 2023-03-13 | 重要修订：补视觉偏重动作数据下的目标和初始化对照；不重复评分 | 深入完成 | 仅报告：新增数据与标签权限的边界 |
| [APE v2](https://arxiv.org/html/2211.01910v2) | 2023-03-13 | 重要修订：新增筛选后的指令诱导任务和推理提示对照；不重复评分 | 深入完成 | 已有覆盖 `AGENT-PROMPT` [自动 Prompt 优化](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声) |
| [PTQ4DM v2](https://arxiv.org/html/2211.15736v2) | 2023-03-13 | 重要修订：增加 timestep 分布敏感性及 GPU 计时；不重复评分 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [一次求值与整轨迹分账](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)，[写后通过](../_sources/daily-20230314/PTQ4DM_POST_INDEPENDENT.md) |

## 4. 证据与知识整合

### [Stanford Alpaca 首发](https://web.archive.org/web/20230313150221id_/https://crfm.stanford.edu/2023/03/13/alpaca.html)

核心是已有 Self-Instruct 路线下的可追溯工件和配方：175 条人工种子，`text-davinci-003` 生成 52K 示范，再为 LLaMA 7B 做监督微调。[首发 `f134962` README](https://raw.githubusercontent.com/tatsu-lab/stanford_alpaca/f13496211289def0ff88ae673389ae14a818b4b3/README.md)将每次请求生成 20 条、每指令留 1 实例、取消分类/非分类分路与教师、提示和采样设置一并变化；这不是分离各因素的效率对照。首发开放数据、生成部分与训练配方，不含权重和稳定微调代码。作者的单次配方为 FSDP/混合精度、8 张 80GB A100、3 小时；它不包含教师生成失败、审校或独立验收的全费用。评测是 5 位作者使用 Self-Instruct 单轮任务做盲成对比较，Alpaca 与 `text-davinci-003` 胜数 90 / 89，不是统计等价或生产能力证据；后来公开互动 demo 已撤下，不将历史 demo 当作稳定可用的发布资产。

不写 Books：`TRAIN-SFT` 的[示范合同](../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么)和[合成示范质量段](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)已区分教师目标、消费者与审校责任，本次局部发布没有证据改变该解释。范围见 [Alpaca 非作者回执](../_sources/daily-20230314/ALPACA_INDEPENDENT.md)。

### [GPU-enabled FaaS v1](https://arxiv.org/html/2303.05601v1)

§IV 的局部性感知调度将命中与预计排队一起考虑，允许空 GPU 的 miss 胜过排队更久的 hit；乱序派发允许后来命中者先行，超过跳过次数后不再按命中优先。§V 用 OpenFaaS、12 张 RTX 2080、固定 batch 32 的 CNN 和归一化 Azure 到达轨迹，工作集 35 时 LALB 比纯负载均衡少 65.21% cache miss，加乱序少 81.15%，两者是对同一基线的相对改善。Fig. 7 的跳过次数并非硬 deadline；GPU/权重占用、搬运、排队及分租户尾部要另计，不推出长上下文 LLM 的 TTFT/TPOT。

### [Efficient RTRL v1](https://arxiv.org/html/2303.05641v1)

§§3–5 / Table 1：RTRL 不留全部历史激活，但每步维护隐藏状态对参数的影响矩阵；固定参数掩码缩列，活动及导数为零的传播减少单步更新。在同一稀疏网络下利用确切零项与截断非零梯度不同。§6 是 EGRU 16 隐藏单元、17 步的合成分类、5 次重复，联合稀疏的 compute-adjusted iterations 不含访存或稀疏内核费用。故不报告 GPU 墙时、真实线上学习规模或可替代普遍 BPTT。

### [Tag2Text v1](https://arxiv.org/html/2303.05657v1)

§3 用依存解析从配对 caption 获取对象、场景、属性和动作，频次筛后有人筛成 3,429 项词表；训练用文本提取的标签，推理由图像头预测，不用测试 caption 代标签。Table 4 同为 4M、未在 COCO 微调的 Tagging 到 Tag2Text，OpenImages-ZS mAP 53.34→55.07；Table 6 在 4M 的 ViT 配置上检索并非胜过复现的 BLIP，而 Swin 是另一骨干。解析、人工词库、图像预测和额外引导都计费；不称完全无标签或无限词表。

### [Text-aware Attention Pooling v1](https://arxiv.org/html/2303.05681v1)

§3 改成文字条件的音频帧池化；先验矩阵修订是另一个训练损失，不把两者合报。Table 1 AudioCaps 的同主干 Text→Audio R@1，MeanMax `33.9 ± 0.4`，TAP `36.1 ± 0.2`，§4.3 报 3 次训练种子；Table 2 在同一 TAP 下将 NT-Xent 换为 PMR 后比较，勿与表 1 的重复人口混用。每个 query–audio 对还需读帧，一份固定向量不能完成该打分，召回与重排成本分开。仅用文字与汇总表，未取得样本音轨。

### [Neural Graphics Accelerator v1](https://arxiv.org/html/2303.05735v1)

§IV 按编码方式实测 GPU 基线中 encoding 与 MLP 的合并耗时份额（多分辨率 hash grid 约 72.37%，低分辨率 dense grid 约 59.96%）。§§V–VI 的专用编码/MLP 与 Vulkan 前后处理融合是两处分工，RTL 用 45nm 库综合并估算缩放，不是实物芯片测试。只保留图形流水线拆瓶颈：估算面积/能耗、GPU 上测得的非核心核融合和模拟应用倍率分账，不把 58.36 倍最大点当成部署、训练或 LLM 结果。

### [Decomposed Diffusion Sampling v1](https://arxiv.org/html/2303.05754v1)

§3 将干净样本估计上的观测一致性更新与 sampler 的噪声更新分开。Lemma 1/Theorem 1 的凸显条件不是“扩散都能加 CG”：已知线性测量，一致性更新由干净估计初始化，理论把干净流形设为相关 Krylov 子空间，且迭代步数受阶数约束。附录 B 将一致性迭代数与去噪步数分别配置；能少算梯度不等观测算子、每步求解和残差检查免费。实验只涉及特定成像逆问题，不采用领域指标，也不承诺非线性算子、偏离子空间或一般生成下的准确性。

### [GameFormer v1](https://arxiv.org/html/2303.05760v1)

§3.3 的第二层及以后读取上一层各主体未来候选，预测与规划因此能在层间互相约束。Table 5 在同一开放环消融中，去掉未来输入的 planning ADE 是 0.9210，完整模型 0.8329；去交互损失项改变的还包括碰撞代理。Table 4 是带额外 refinement 的模拟闭环对照，完整模型在部分平顺指标不胜同样 refinement 的 DIPP。更多层、候选与修正均计费，不把模拟、预测误差或局部碰撞读数作物理安全证明。

### [CLIP OOD v1](https://arxiv.org/html/2303.05828v1)

§3.1 Eq. (1) 取与无标签 ID 训练图库的最大余弦相似度，不需 ID 类名，但仍需 ID 参照；Mahalanobis 路径还需类别标签和协方差估计。[Table 3](https://arxiv.org/html/2303.05828v1#S3.T3) 的 LAION-2B 预训 ViT-G/14 单近邻（1-NN）在 CIFAR100→Places365 得 91.6 AUROC，MTL 的 92.6 是表中从文献 [56] 取得的跨训练方案对照，不是同训练预算的消融。图库访问、更新和分人口阈值验收仍需预算；只审正常数据，未采用后版 PLP 或攻击试验，也不从 AUROC 推出部署误放率。

### [OADP v1](https://arxiv.org/html/2303.05892v1)

§4 的对象分支按 proposal 大小改变取样上下文，图像和块分支用不同粒度的教师目标。§5.4 Table 4 对复现 ViLD-ensemble 的消融中，三支全开新类 mAP 16.21 对基线 13.32，但全类 28.85 低于仅对象分支的 30.63；复现基线不代原 ViLD 结果。训练类先验、教师特征、上下文裁剪和伪标签都影响费用与范围，不从 novel 超过推出常见类或开放世界整体收益。

### [GECCO v1](https://arxiv.org/html/2303.05916v1)

§3.2 把当前 noisy point 按已知相机投影到图像特征图，每步取局部条件；不是预存一个给所有点通用的向量。§4.4 Table 5 的 OccNet/1,024 点、128 次 SDE 去噪、无 ICP 对照，global→projective 的 L1-CD 为 0.302→0.283；8 次的 projective 反到 0.615。Table 6 在 A100 40GB、2,048 点、batch 64，是另一人口。处理投影、逐步取样及可见性失配的代价都在，不推随意相机、遮挡或更少步仍保几何。

### [Latent Modality Structures v1](https://arxiv.org/html/2303.05952v1)

§3.2 Theorem 3.1 的假设是成对表示完全相同，任务目标与两输入的互信息差不为零时，最优交叉熵相对联合原输入存在由该差给出的下界；它不是任意嵌入均值距离与分类错误率的关系。§§4–5 的三类正则及 Tables 1–4 分不同骨干、两塔/融合消费者和不同任务协议，不能由局部零样本提升归因全部正则，或由有限对比损失断言已经达到理论条件。Ch23 已明确分均值距离、配对与实际读出，并检验强对齐伤害私有信号；这里保精确假设，未为同一设计判断加书段。

### [Communication-Critical Planning v1](https://arxiv.org/html/2303.06080v1)

§III–IV 的协同分支在共享轨迹字典与相对位姿下传候选路径上的成本/不确定性，而非整张感知图。Table II 在 CoBEV-Sim 的 top-1 同列中，1 方到 15 方模拟碰撞率为 41.5%→30.0%，42.7% 是随机基线；另一情景从 2 方到 4 方反升，不能以更多方当单调收益。§IV-D 的 2,400 浮点数是共享字典的载荷示例，不含通信协议时延、定位误差、字典同步或丢包，不能做真车或安全保证。

### [Exphormer v1](https://arxiv.org/html/2303.06147v1)

§3.2 的边由图原邻居、固定度扩展边及少量虚拟全局节点组成；近线性边数须原图稀疏、额外度量与虚点数受限，非任意稠密图或多层路由都同复杂度。Table 5 的 PascalVOC-SP 中，去虚点的 0.3966 高于完整的 0.3788，而同表 CIFAR10 图任务表现不同。局部关系、全局传播及真实稀疏算子的物化分别计算，不把图上的可达性或表读数当作文本 LLM 墙时证据。

### [UnFuSeD v1](https://arxiv.org/html/2303.05668v1)

§3 先做源自监督预训，从目标域无标签音频产生聚类分配，蒸馏给随机初始化学生，然后仍用真标签训练下游读出。Table 1 的 LAPE 冻结线性评价平均值，DECAR-v2 75.8、UnFuSeD 81.6；US8K 的 BYOL-A 79.1 与 UnFuSeD 83.2，前者取原论文，不能把所有跨配置差额归第二阶段。目标池取得、教师前向、聚类与学生再训练需另计，目标域不一致时不声称优于直接微调。

### [ReAct v3](https://arxiv.org/html/2210.03629v3)

只取 v2→v3 的 [Appendix A](https://arxiv.org/html/2210.03629v3#A1)新增对照：Table 5 的 500 道 HotpotQA 验证题上 PaLM-540B / GPT-3 exact match 为 29.4 / 30.8；使用按 PaLM 选的提示，在另一个 134 项未见 ALFWorld 模拟集得 70.9% / 78.4% 成功率。较新网页检索和一次人编辑的轨迹只说明返回材料和编辑改变本次路径，不证明材料必真、不同模型统一排序或普适人工纠错收益。不重报初版机制，现有规划与反思章对外部观察的权限没有被改写。

### [CAV-MAE v3](https://arxiv.org/html/2210.07839v3)

只取 [Appendix C 的新增视觉偏重对照](https://arxiv.org/html/2210.07839v3#A3)：Kinetics-Sounds 同训练/验证协议内，CAV、AV-MAE、CAV-MAE 的 top-1 为 86.2、88.0、88.9。Table 6 改为 K400 训练并拆 K400 全标签与 32 类标签受限评测；没有域外预训练的 CAV-MAE 是 70.6 / 83.3，额外 ImageNet SSL 初始化与叠加 AudioSet SSL 是不同设置，且下游仍有监督。不把它当 v2 已有双向检索结果，也不以新动作数据承诺所有声画比例；只读表和方法，未取音视频。

### [APE v2](https://arxiv.org/html/2211.01910v2)

新增 [§§4.2–4.3](https://arxiv.org/html/2211.01910v2#S4.SS2)及 [Appendix C](https://arxiv.org/html/2211.01910v2#A3) 的任务与迁移反侧：BBII 保留可适用同一人写指令的 21 项，用 InstructGPT 提议、打分和测试，Table 6 为 17 项匹配或超过默认人写提示而非全部。另用已提示且答对的推理轨迹搜索前缀，在该 InstructGPT 上 MultiArith 78.7→82.0、GSM8K 40.7→43.0。候选生成、筛轨迹与逐候选执行都是额外预算；同模型或选定数据人口下的增益不等跨模型、跨任务或零成本。Ch74 现有章节已要求区分搜索、选择和独立任务验收，故不重写原候选机制。

### [PTQ4DM v2](https://arxiv.org/html/2211.15736v2)

只审 [§§6.1–6.2](https://arxiv.org/html/2211.15736v2#S6) 的新增证据：Table 6 变 timestep 抽样分布、均值与尺度，多种配置的 IS/FID/sFID 并不共同最优；例如原浮点 FID 21.63，所列一项偏低步均值的正态校准为 23.96，不能报同质或某分布普适。Table 7 是 RTX A6000 按模型/分辨率拆开的 FP32→INT8 网络计时：CIFAR 32×32 batch 16 为 23.15→14.13 ms，ImageNet 64×64 batch 16 为 64.42→28.16 ms，不合成固定倍率，也不从这张表补出包含采样/解码的服务时延。NPU 推测未实测；这里不认 v1 首次披露的机制为新闻。已在 Ch24 [一次求值与整轨迹分账](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)的开头与阶段专家之前补校准样本、质量及完整成本的三个边界，不展开 Ch49 的量化算术。见[独立写前](../_sources/daily-20230314/PTQ4DM_PRE_INDEPENDENT.md)及[实际写后](../_sources/daily-20230314/PTQ4DM_POST_INDEPENDENT.md)。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏判断；原始入口与样本见[发现记录](../_sources/daily-20230314/DISCOVERY.md)）：

- [ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B) 本窗有作者/提交时间但无已绑定同版内容的窗内公开原件；[HF 项目](https://huggingface.co/api/models/THUDM/chatglm-6b/revision/main)仅 `createdAt` 03-13 16:28:04 UTC，已越过北京时间窗口，亦不是精确公开时刻。需可校的官方首发、同期公开归档或有日期的公开主支事件加确切工件；只重开对应事件，不把 Git 时间写成公开日期。
- [Google Pubs](https://research.google/pubs/) 已找回含内容索引名字的同期目录壳、精确索引正文重放 404；取得 hash 对应题录，或具名原稿、相同版本与当窗日期后定点重开 `SRC-GOOGLE-AI`，不能由 DeepMind Blog 目录替代。其他 Research/Blog 历史目录缺口（Anthropic、Meta FAIR、DeepSeek、Z.ai、ERNIE、MiniMax）仅接受同期带发布日期的第一方题录、原发技术稿或支持具名版本/日期的可复查官方证据，不因仓元数据、空当前目录或晚近捕获移除来源保留。
- Hunyuan 在用户解除暂停前不访问。

## 6. 复核

复核者：本对话协调者（非本日报及 Ch24 段落作者）

结论：通过

[整日独立回执](../_sources/daily-20230314/FINAL_INDEPENDENT.md)核 19 项实际证据、当窗 433 个唯一 ID、受影响的排除和分层样本，读回近邻及碰撞率对照配置和 Ch24 实际改动。保留 [Alpaca 单项](../_sources/daily-20230314/ALPACA_INDEPENDENT.md)、[首批准入](../_sources/daily-20230314/ADMISSION_COORDINATOR.md)、[Ch24 写前](../_sources/daily-20230314/PTQ4DM_PRE_INDEPENDENT.md)与[写后通过](../_sources/daily-20230314/PTQ4DM_POST_INDEPENDENT.md)回执。V3 格式与一致性校验通过，不代上述语义复核。
