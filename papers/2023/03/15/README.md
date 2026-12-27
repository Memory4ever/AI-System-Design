# Daily Research — 2023-03-15

**规范：** V3
**窗口：** 2023-03-14 ～ 2023-03-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:49:43+08:00

## 1. 结论

实际原榜 1,004 条及 1,004 个唯一 ID，审阅 23 个家族：17 个首版、ChatGLM-6B 工件及 5 项评价差额。Ch36 整合了 OCCL 已开始通信的暂停与恢复条件，并通过独立写后；ChatGLM 的端侧显存只取原 README 的少轮对话，五个差额不重复报告已公开机制或改书。GPT-4/Claude 不回填本窗，同期资料仍有限。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同期首页](https://web.archive.org/web/20230314085744id_/https://openai.com/research)实际 20 项，日期由 2023-01-11 降到 2021-12-16；[官方 RSS](https://openai.com/news/rss.xml) 1,492 项裁出 7 项，五个用例按原文关闭，GPT-4 页、PDF 与账号证据均越右界 | 受阻 | 仅恢复窗中一张首页，不覆盖捕获至右界的 Research 目录变化；RSS 不替历史全量 |
| SRC-ANTHROPIC | [Research 近邻](https://web.archive.org/web/20230315041757id_/https://www.anthropic.com/research)在窗外；Claude 原文是产品接入，官方帖子也越窗 | 受阻 | 本窗历史 Research 题录未恢复 |
| SRC-GOOGLE-AI | [作者 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-13T16%3A00%3A00Z&published-max=2023-03-14T16%3A00%3A00Z&max-results=50) 0、无 next；另核 PaLM API 定向私测，Pubs 窗外壳确名载荷 404，DeepMind 最近目录在窗外 | 受阻 | Blog 不代 Pubs/DeepMind，缺同期原始目录 |
| SRC-META-AI | Newsroom 窗内一项组织公告，排除；[FAIR 最邻原目录](https://web.archive.org/web/20230315054853id_/https://research.facebook.com/publications/)在窗外，精确窗 CDX 空 | 受阻 | 缺同期 FAIR 原始题录 |
| SRC-QWEN | [具名通义千问发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 04-11 | 不适用 | 不涵盖阿里其他研究 |
| SRC-DEEPSEEK | [最近原域存档](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)只见 JS 中间页 | 受阻 | 需同期官网题录或具名原发 |
| SRC-MOONSHOT | [发行披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)载 2023 年 4 月成立 | 不适用 | 限该机构 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅解除暂停后恢复 |
| SRC-ZAI | [官方时间线](https://university.chatglm.cn/blog)与 [ChatGLM-6B 同期仓](https://web.archive.org/web/20230314092105id_/https://github.com/THUDM/ChatGLM-6B)确证具名工件；Research 最邻在 2026 | 受阻 | 工件已核，历史 Research 目录仍缺 |
| SRC-BYTEDANCE-SEED | [当年接口查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类皆 0、无 next | 已检查 | 仅现行接口的历史回填 |
| SRC-BAIDU-ERNIE | [Blog 近邻](https://archive.org/wayback/available?url=ernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20230314080000)到 2025，精确仓 API rate limit | 受阻 | 限额不计零；需同期 Blog/仓公告 |
| SRC-XIAOMI-MIMO | [具名发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首款 MiMo 公开到 2025 | 不适用 | 不覆盖小米其他研究 |
| SRC-MINIMAX | [英 Blog](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230314080000)、中文及 Agent Blog 最近捕获均在 2026 | 受阻 | 缺同期题录或具名技术原件 |
| SRC-ARXIV | [实际榜头](https://web.archive.org/web/20230314004754id_/https://arxiv.org/list/cs/new) Tue 14 Mar，New 557、Cross 71、Replace 376；DataCite 恢复短页后 4×300、1,200 唯一 | 已检查 | 榜和登记只用于限界、筛选，不称全学科或逐项审阅 |

具体入口、早稿、短页及排除见[发现记录](../_sources/daily-20230315/DISCOVERY.md)。

## 3. 候选与判断

已过准入的 23 项见[独立回执](../_sources/daily-20230315/ADMISSION_COORDINATOR.md)；修订与早稿差额只计本窗新增的证据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LLM-GROP v1](https://arxiv.org/html/2303.06247v1) | 2023-03-14 | 语言提出关系，几何和任务规划分开判可行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：桌面物品与作者评价 |
| [OCCL v1](https://arxiv.org/html/2303.06324v1) | 2023-03-14 | 给已开始的通信操作增加可保存和恢复的进度边界；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 并行策略怎样消费通信原语](../../../../books/part-04-training-system/36-distributed-training.md#并行策略怎样消费通信原语)，独立写后通过 |
| [Grounded Video v1](https://arxiv.org/html/2303.06378v1) | 2023-03-14 | 同一未裁视频用两个方向的事件监督，另验匹配成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视频段级评估 |
| [Regularized VQ v1](https://arxiv.org/html/2303.06424v1) | 2023-03-14 | 分开码本使用率和赋码随机性，测重建与抽样代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既定码本及生成协议 |
| [ZeroNLG v1](https://arxiv.org/html/2303.06458v1) | 2023-03-14 | 用现有对齐及语种重构把目标配对样本与生成读口分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定语种和数据支持 |
| [Sequential Training KD v1](https://arxiv.org/html/2303.06480v1) | 2023-03-14 | 跨已经运行的训练轮次复用教师，部分时段支付蒸馏费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CIFAR 上的共享教师行程 |
| [VLOSS v1](https://arxiv.org/html/2303.06547v1) | 2023-03-14 | 根据标注粒度切换可获得的监督，而非默认为全负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开放分割组合实验 |
| [GRAM v1](https://arxiv.org/html/2303.06571v1) | 2023-03-14 | 冻结主干时初始化与梯度适配分别可学；2 + 1 + 2 = 5 | 标准完成 | 仅报告：少样本视觉提示的局部对照 |
| [LLM4CS v1](https://arxiv.org/html/2303.06573v1) | 2023-03-14 | 将多改写和假设回答聚合成检索输入，不让提议成为证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CAsT 检索评测 |
| [CLIP4VLA v1](https://arxiv.org/html/2303.06591v1) | 2023-03-14 | 音频类型条件区分训练读口，单审模态内/间目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：声画检索对照 |
| [ZSCL v1](https://arxiv.org/html/2303.06628v1) | 2023-03-14 | 参考集蒸馏与跨轮权重组合分担旧能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训模型持续适配的任务切片 |
| [DDFM v1](https://arxiv.org/html/2303.06840v1) | 2023-03-14 | 预训生成先验与每步观测一致性分别实现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限融合目标，不采用领域效果 |
| [Min-Reg Scheduling v1](https://arxiv.org/html/2303.06855v1) | 2023-03-14 | 以可解的峰值寄存器压力下界校准启发式调度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：编译调度图的压力指标 |
| [TWM v1](https://arxiv.org/html/2303.07109v1) | 2023-03-14 | 真实交互和联合生成状态/奖赏的想象样本分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定游戏环境、训练和时间预算边界 |
| [VLM Sparse MoE v1](https://arxiv.org/html/2303.07226v1) | 2023-03-14 | 视觉、文本 FFN 放置扩展的收益随实际消费者变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 VLM 配置的放置消融 |
| [SuccessVQA v1](https://arxiv.org/html/2303.07280v1) | 2023-03-14 | 按自然语言目标读视觉过程作评价，验证与执行分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价端视觉证据，不推真实安全 |
| [Concept Erasure v1](https://arxiv.org/html/2303.07345v1) | 2023-03-14 | 把有限条件抑制写入模型权重，分别验目标和旁侧影响；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限普通风格类的编辑约束和安全反侧 |
| [ChatGLM-6B 首发](https://raw.githubusercontent.com/THUDM/ChatGLM-6B/4f4d3e5df0677a1eb152bd8bc4129c5befa35225/README.md) | 2023-03-14 | 具名公开同模型的 FP16/8-bit/4-bit 单卡工作点及使用边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：发布工件与少轮配置，不新增通用显存公式 |
| [FlexGen HELM 评价差额](https://arxiv.org/html/2303.06865v1#S6.T6) | 2023-03-14 | 重要修订：早稿之后新增端到端评测时间组成；不重复评分 | 深入完成 | 仅报告：离线任务套件而非服务 SLO |
| [ILM-VP v3](https://arxiv.org/html/2211.11635v3) | 2023-03-14 | 重要修订：增加自然偏移分类和同卡计时；不重复评分 | 深入完成 | 仅报告：额外转换收益与耗时反侧 |
| [SinFusion v2](https://arxiv.org/html/2211.11743v2) | 2023-03-14 | 重要修订：扩充训练帧数量、起点和速度/间隔的评价边界；不重复评分 | 深入完成 | 仅报告：单视频预测设置 |
| [Adaptive MT v2](https://arxiv.org/html/2301.13294v2) | 2023-03-14 | 重要修订：新增固定任务的有无翻译记忆基线；不重复评分 | 深入完成 | 仅报告：语种和 TM 工作点 |
| [Prismer v2](https://arxiv.org/html/2303.02506v2) | 2023-03-14 | 重要修订：改正 SimVLM-Huge 参数与估算计算比较；不重复评分 | 深入完成 | 仅报告：变更的是估算口径，没有新实测训练 |

## 4. 证据与知识整合

### [LLM-GROP v1](https://arxiv.org/html/2303.06247v1)

§III 让 LLM 先提出符号空间关系，几何样本及任务运动规划在本地约束下评估可行与成本；不执行模型给出的任意动作。§IV Fig. 4 分报人评接受度和执行时间，Table I 的 8 个桌面任务限 3–5 个普通物品；GROP 缺语义关系，LLM+task planner 基线又没有同样的站位选择，不从综合胜出分离各模块因果。关系生成、几何搜索和实际执行均计费；只讨论普通受控验证，不推真实场景的安全或通用操作。

### [OCCL v1](https://arxiv.org/html/2303.06324v1)

§§2.3、3.1 的通信运行时在可恢复边界保存 chunk、primitive 与 slice 位置，由同一操作沿用持久 connector 上的已提交状态，仍要满足参与方匹配、缓冲区独占和调度进度；局部让出不取消上层依赖。§5.2/Fig. 7 在 3090 平台对 NCCL 2.12.12 的小缓冲对照中，核心执行较快但端到端慢约 4 μs；主机提交、维护常驻执行和状态恢复成本仍要算。没有验证异构框架或任意拓扑/调用序列；未复现失败场景。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md#并行策略怎样消费通信原语)在本地发起顺序之后、FlowMoE 的未开工重排之前补入一个机制段；只写进度、匹配、完成与回退条件，不采历史性能数字，也不改训练 checkpoint 的责任。

### [Grounded Video v1](https://arxiv.org/html/2303.06378v1)

§3 的文本到事件定位和事件到描述共享候选，但语义匹配与时间边界仍各验。Table 7 的完整模型 localization Avg mAP 22.28、去文本到事件分支 18.83；Table 8 的 contrastive cost 使 IoU0.5 从 58.30 到 60.67，但 METEOR 8.70 到 8.50。Table 3 注明是否在推断获真边界；不把两种测试权限混用。时序标注、视频特征和候选读出都有额外成本，只核表和文字。

### [Regularized VQ v1](https://arxiv.org/html/2303.06424v1)

§3 以先验正则改变 token 使用，随机遮罩只在训练时混合随机赋码和确定赋码，以缓解下游生成采样与重建训练的差异。§4 Table 2 在 ADE20K 同链条中加 MaskReg 后生成 FID 36.57→35.03，但重建 PSNR 18.98→18.56；后续对比损失另计。不能用更多码被使用来证明无损、质量各项同向或部署解码加速，码本训练和运行期 prior 的成本分开。

### [ZeroNLG v1](https://arxiv.org/html/2303.06458v1)

§III–IV 复用跨模态、跨语言对齐，再以语种条件文本重构训练生成器；不需目标下游图文配对不等上游无配对。Table I 明列英语语料、跨语种和评测来源；Table V 移除重构的数据扰动使英语视频 B-4 8.7→1.5，却不保证每个语种所有指标同向。没有人标的德语/法语视频任务只作定性，不补数值。上游对齐、语种重构及推断各计费用。

### [Sequential Training KD v1](https://arxiv.org/html/2303.06480v1)

§§2–4 在 CIFAR-100/ResNet-56、200 epochs 的重复训练中复用既有教师。Table 6 目标准确率 70% 时每步用 5 教师到达用 55 epoch，抽 1 教师用 72；Table 7 用固定 20 epoch 分布蒸馏，交错式 70.8% 仍不及全程 72.5%。教师前向、轨迹保存和选择不是免费，epoch 不等真实墙时。只保同类反复训练中蒸馏频率与教师预算的取舍，不外推大型模型。

### [VLOSS v1](https://arxiv.org/html/2303.06547v1)

§3 的 switchable training 以可见标注切换 token/损失的监督责任，像素、框与图文不共一个完整负例库。Table 4 的 mixing、预训后迁移、STT 报 PQ-all 分别为 10.225、13.914、15.371，是作者同开放分割协议下三种路线，不是只改一个 loss 的介入；总体数据量及预训骨干仍影响外部基线。多源标签处理、路由和各子集回归计费，不外推无标注通用分割。

### [GRAM v1](https://arxiv.org/html/2303.06571v1)

§3 把任务化元提示初始化与少样本梯度调制拆开，学习的是冻结表示上的 prompt 和更新规则，不是低秩权重更新。Table 4 的 11 数据集平均，UNIGRAM 的新/基类 H 为 78.07，关闭梯度调制为 76.31；移除模拟偏移、预训或簇构造也是不同干预。上游元训练任务和提示/调参开销仍需计入；不把这组少样本拆分当无条件跨域改善。

### [LLM4CS v1](https://arxiv.org/html/2303.06573v1)

§2.2–2.4 的多条改写、假设回答及其聚合只服务候选检索，假设文本不得直接当检索文档或答案证据。Table 3 CAsT-19 上平均聚合的 RAR 为 0.506 NDCG@3，改用自一致聚合为 0.461；另一个提示/聚合组合可能更适合不同人口。多次生成、合并与检索均计费，未报告端到端问答正确性，不从局部排序指标推事实可靠。

### [CLIP4VLA v1](https://arxiv.org/html/2303.06591v1)

模型结构使共享音频编码器可接收音频类型标记，模态内/间对比是另两种训练目标。Table 5 在同一逐步加入配置下，音频类型 token 使 VATEX R@1 9.3→9.9，但 MedianR 26.0→29.0 反退；不能把语音或环境类型标签说成网络已分解声源。采集标签、多目标适配、融合与各读口成本都需重测，仅读文章和汇总表。

### [ZSCL v1](https://arxiv.org/html/2303.06628v1)

§3 在独立参考集上蒸馏旧表示，另在权重空间对跨阶段参数作组合。Table 2 同 ViT-B/16、224 像素人口从普通持续学习到仅加蒸馏，Transfer 44.6→58.9、Last 77.3→83.8；完整路线 Transfer 68.1 仍低于零样本 CLIP 的 69.4。不得把最后任务得分、无任务标签参考集、预训练免费用混为一谈；样本收集、冻结教师前向和权重/任务回归仍计费。

### [DDFM v1](https://arxiv.org/html/2303.06840v1)

§3 的后验近似把预训无条件 DDPM 的图像先验，与根据已有观测做一致性修正的 EM 分工；重用的是先验，不是已知真值或对任意融合算子的精确逆。§4.3 / Table 2 有仅保一致性迭代且匹配迭代预算的对照，以及移除正则的分量对照；迭代次数不同于每次实际成本，不转引领域测试的人口或数值。先验采样、额外似然求解及保真检查都计费，不据此承诺任意模态、医疗、热成像部署或外场成像效果。

### [Min-Reg Scheduling v1](https://arxiv.org/html/2303.06855v1)

§§III–IV 以约束求解校准可解实例的峰值活跃值压力，再比较启发式改动。§IV-B 本组 1,686 个图，总体启发式对最优的平均比在该聚类对照 1.205→1.149，离群数 138→63，但 83 个实例聚类反而更坏。被优化的是调度图的寄存器活跃代理，不含真实 spill 吞吐、occupancy、算子物化或编译时间；不外推 GPU 墙时。

### [TWM v1](https://arxiv.org/html/2303.07109v1)

§§2–3 的 Transformer-XL 按状态、动作、奖励的条件关系做世界模型，让策略消耗想象轨迹，而真实游戏环境回报独立评价。Table 1 的 Atari 100k 是 5 次运行及各运行最终 100 局平均；附录 Table 3 一张 P100 的训练加评价约 23.3 小时，SPR 的 4.6 小时带增强且引自他文，是跨训练流程比较。相同环境交互数不等计算、真实部署或可控物理系统相同。

### [VLM Sparse MoE v1](https://arxiv.org/html/2303.07226v1)

§§3–4 在视觉/语言 FFN 处分别放稀疏专家，实际路由与可见输入决定活动计算，参数规模不直接给定服务 FLOPs。Table 3 小规格 32 专家消融中，只加视觉 MoE 的 ImageNet 69.2，高于两边都加的 69.0；双边的 Flickr30k Text Retrieval R@1 则为 84.7，高于只加视觉的 82.9。共享骨干、活动计算、训练稳定性与实际负载需分别核，不把双边均值变好当所有消费者或所有路由产物都净赚。

### [SuccessVQA v1](https://arxiv.org/html/2303.07280v1)

§3 把目标语言与视频读出组成 episode 成功判定，只产生评价标签。Table 2 的未见任务中微调 Flamingo 3B 达 59.3% balanced accuracy，专用 detector 49.9%；未见行为一栏微调器 85.0%、略低于专用 85.4%。Table 5 的不同视角是另一个评估协议；主观标签分歧、训练权限和服务级失败风险不共一指标，不从判定器推出动作控制或现实安全。

### [Concept Erasure v1](https://arxiv.org/html/2303.07345v1)

模型级防护改变学生权重，使目标条件对模型输出的影响减弱，而非运行时拦截文本或删除训练数据。仅采用普通风格的 §5.1 人评与旁侧比较：13 位参与者用 1–5 级相似度同时评价目标与其他风格，真作品的相似度也受人评不确定性影响。编辑训练、独立旁侧/旧功能回归与部署防护要分开；不保证永久消失或任意输入都不出现，也不读其它高风险例子或复述操作步骤。

### [ChatGLM-6B 首发](https://raw.githubusercontent.com/THUDM/ChatGLM-6B/4f4d3e5df0677a1eb152bd8bc4129c5befa35225/README.md)

只采用初发确版 README 的明确公开接口与 6.2B 小模型例：默认 FP16 约 13 GB，8-bit / 4-bit 在 2–3 轮对话后约 10 / 6 GB，作者明确轮次增加时占用还会上升；未披露同口径输入输出长度、并发和分项吞吐。论文式规模价值、精度损失、相对位置编码与运行时分开验，不复现、不把 GPU 显存当静态权重占盘。仓同期快照和发行人日期支持公开工件，HF 注册不当精确发布时刻；这只支持具体首发配置，未新增 Books 机制。

### [FlexGen HELM 评价差额](https://arxiv.org/html/2303.06865v1#S6.T6)

2 月[同仓原 PDF](https://raw.githubusercontent.com/FMInference/FlexGen/f69a645fbb2768bc9f529fc4f85b2624f0e6c485/docs/paper.pdf)已有异构 offload 及低位路线，不当 03-14 首发。只吸收当窗 v1 §6 / Table 6 的 OPT-30B HELM 7 个子场景、含数据下载、初始化、生成、指标计算；例如 XSum 在输入 1,984、输出 64、1,568 条配置报 902 分钟，MMLU abstract algebra 是输入 512、输出 1、864 条的 31 分钟。不是同等生成工作量的性能比，不能用离线周转给交互式吞吐或并发 SLO 背书。

### [ILM-VP v3](https://arxiv.org/html/2211.11635v3)

只吸收新增 §6 Table 2 的同协议自然偏移试验和 Appendix Table A2：ImageNet-R 67.5→68.6、Sketch 38.5→39.7，是 VP+TP 对 VP+TP+LM 的分类值，不是任意漂移；Flowers102 的 V100/ResNet18 下 ILM-VP 20 分钟、FLM-VP 14、线性探针 15、全微调 33。参数更新少不等训练时间最低；标签映射、额外迭代和模型依赖应另计，不重报旧版本的提示机制。

### [SinFusion v2](https://arxiv.org/html/2211.11743v2)

限 §7.1 / Figs. 7–8 的预测协议：同一视频切出有限训练帧，从其余帧抽 100 个起点，训练帧数量的工作点各用 5 个起始位置重复；速度与预测跨度另作切片，并与复制上一帧的静态基线比较。随机起点是同视频内部变动，不是五个独立视频或 OOD 测试；更远跨度的 PSNR 与视频生成质量分开，单视频适配和反复预测成本都仍存在。未取视频。

### [Adaptive MT v2](https://arxiv.org/html/2301.13294v2)

限 §5 Table 3 新增 ModernMT 有无 translation memory 及零样本基线。EN-AR 同组 ModernMT no-TM / TM 为 47.17 / 50.33 spBLEU；EN-ES 为 57.09 / 59.22，检索支持和评价语种分别报。匹配阈值、历史引用及译文指标会影响对比；不把 TM 的一处增益归成更大模型或较低服务代价，不重报旧 fuzzy-example 提示机制。

### [Prismer v2](https://arxiv.org/html/2303.02506v2)

确版 Table 3 的可见 NoCaps 行逐行对比没有变，不作新实证。[Appendix Table 7](https://arxiv.org/html/2303.02506v2#A2.T7)的 SimVLM-Huge 参数由 v1 的 630M 更正为 1.4B；同列 1.8B 图文对未变，作者的估算由 30.2 改为 66.9 PFlops-days。纠正的是比较对象的规模与估算分母，不是重复运行原训练，也不是全生命周期成本；旧专家融合机制或原表结论不重报。

## 5. 缺口与下一步

- 本窗终态保留项（不用于正面证据、Books 或无遗漏判断）：OpenAI Research 仅见 08:57:44Z 首页及异时载荷，不能代表到右界的完整目录，待更晚同窗官方题录或可定日的具名技术原件才定点重开。Anthropic Research、Google Pubs/DeepMind、Meta FAIR、DeepSeek 官网、Z.ai Research、ERNIE Blog 及 MiniMax 历史同期目录未恢复；仅以 §2 对应的同期带日题录、可校日期的具名官方原文或同版工件定点重开。腾讯混元仅用户解除暂停后恢复。
- [GPT-4 公告页 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2Fgpt-4&from=20230313160000&to=20230314155959&output=json&filter=statuscode%3A200)及[技术 PDF CDN CDX](https://web.archive.org/cdx/search/cdx?url=cdn.openai.com%2Fpapers%2Fgpt-4.pdf&from=20230313160000&to=20230314155959&output=json&filter=statuscode%3A200)当窗均实际 HTTP 200 空；两份近邻原件分别 UTC 16:54:32、16:56:32，官方账号的具名帖 17:00:33.996，均为北京时间 03-15。空 CDX 与晚回放不能反证一切更早可见；只有同一资产窗内第一方实物或等效日级证据才重开，不从 arXiv v1 回填这个窗口。Claude 仍是产品接入，不凭 CMS 日期加选。

## 6. 复核

复核者：主线程（非日报与 Ch36 新增段作者）

结论：通过

[独立准入](../_sources/daily-20230315/ADMISSION_COORDINATOR.md)及[日级终审](../_sources/daily-20230315/FINAL_INDEPENDENT.md)实际核对 23 个家族、重要修订、撤重归属、分层排除和 Books；Prismer NoCaps 表行不变，限 Table 7 的估算更正。[OCCL 写前](../_sources/daily-20230315/OCCL_PRE_INDEPENDENT.md)和[实际写后](../_sources/daily-20230315/OCCL_POST_INDEPENDENT.md)均通过。OpenAI 原首屏的追补只限定目录范围，不改变准入。V3 格式与链接校验通过，不替代语义复核。
