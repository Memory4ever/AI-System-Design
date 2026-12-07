# Daily Research — 2024-02-10

**规范：** V3
**窗口：** 2024-02-09 ～ 2024-02-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T20:05:17+08:00

## 1. 结论

本窗 arXiv CS 官榜 642 个唯一原始榜条，不是候选数。本窗 37 个家族完成独立确版证据与 Books 判断，19 项标准、18 项深入审阅。两处世界模型内容分别补清预测状态怎样介入梯度、同一观察内并行预测怎样提交状态；偏好优化补清单样本 KL 梯度与对参数化采样分布取全梯度的区别。三处 Books 改动[已独立写后复核](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md)；其余结果不改书。机构目录及 Gemini 同版文件的未决证据按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,441 条有效日期，北京 02-09 为 0；补检论坛与社区线索 | 已检查 | RSS 口径；神经科学论坛与社区帖不作技术公开证据 |
| SRC-ANTHROPIC | 当窗 [Research 32 个日期卡](https://web.archive.org/web/20240209052741id_/https://www.anthropic.com/research)和 [News 63 个](https://web.archive.org/web/20240208221243id_/https://www.anthropic.com/news)，末界后快照复核；所见无当窗卡、无下一页 | 已检查 | 仅同期所见公开目录 |
| SRC-GOOGLE-AI | [Research 二月档](https://research.google/blog/2024/02/) 02-13/02-06 邻接；Pubs 两档各 15 链，唯一新增链接有 2023 工作坊前稿；[DeepMind 选集](https://deepmind.google/research/publications/page/6/)的 MC-ViT 卡指向同一 arXiv 家族 | 受阻 | Pubs 缺日级目录；MC-ViT 卡不另计，Gemini 缺精确文件公开凭证，见 §5 |
| SRC-META-AI | [Engineering 二月档](https://engineering.fb.com/2024/02/) 02-07/02-12 邻接；[FAIR 当前论文索引第 19 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=19)可见排序 02-12→01-30，无 02-09 日期卡，另有 02-05 近档；[SpiRit-LM v1](https://arxiv.org/abs/2402.05755v1)当窗榜 #290 仅纳入论文，10 月权重不重报 | 受阻 | Audiobox 02-09 为截止；显示的索引切片与 #290 具名正例都不能替代 FAIR 当窗原目录 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 44 个有效日期，窗内 0；Qwen main 与 Qwen-VL master 日期包络均无提交、无下一页 | 已检查 | 指定分支与 RSS，不外推其它仓或历史自托管文件 |
| SRC-DEEPSEEK | DeepSeek-LLM / MoE 的官方 main 日期包络均无提交、无下一页；精确主页 CDX 02-04–16 无同期快照 | 受阻 | 具名仓不代机构历史技术清单 |
| SRC-MOONSHOT | [同期 Kimi 产品近档](https://web.archive.org/web/20240214200505id_/https://kimi.moonshot.cn/)仅前端产品页；[平台官方回溯](https://platform.kimi.com/blog/posts/kimi-latest)将 moonshot-v1 公测定为 01-31，现存 changelog 最早为 04-30 | 受阻 | 无本窗技术目录；公测不在本窗，后续日志不代当时完整档案 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问来源或不可拆分材料 | 受阻 | 仅用户明确恢复时重开 |
| SRC-ZAI | ChatGLM3 main 日期包络无提交、无下一页；Research 精确 CDX 02-04–16 无同期原件；[官方发布说明](https://docs.z.ai/release-notes/new-released)所列最早 2025-09-30 | 受阻 | 需同窗研究目录、其它受影响分支的可定日合入或具名稿 |
| SRC-BYTEDANCE-SEED | [官方论文/博客接口双 locale](../_sources/daily-20240210/DISCOVERY.md#机构切片补核)均到协议末页，实返中本窗 0 | 受阻 | 实体数与声明数不符，不作零发布；需当窗未返项目、官方日级清单或具名稿 |
| SRC-BAIDU-ERNIE | [02-08 历史产品页](https://web.archive.org/web/20240208125742id_/https://yiyan.baidu.com/)无技术列表，ERNIE develop 日期包络无提交且无续页；[技术博客入口](https://ernie.baidu.com/blog/zh/)无本窗历史分页 | 受阻 | 产品页、分支和后建的研究目录不代 2024 当窗官方技术目录 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 申报材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)称 2025 年 4 月发布首个开源推理模型 MiMo | 不适用 | 仅指定技术线 |
| SRC-MINIMAX | 旧域首页精确 CDX 02-04–16 无 HTTP 200；[中](https://www.minimax.cn/blog)／[英](https://www.minimax.io/blog)技术博客及 [Agent 入口](https://code.minimax.io/docs/techblog)未提供 2024-02 当窗档，具名官方活动记录落在窗外 | 受阻 | 需本窗可定日官方技术目录、历史接口或具名原件 |
| SRC-ARXIV | [全 CS 官网回放](https://web.archive.org/web/20240209050810id_/https://arxiv.org/list/cs/new)含 369 New、55 Cross、218 Replace；对注册范围作[主题筛选、确版及具名差分](../_sources/daily-20240210/DISCOVERY.md#第二批主题补核)，补充具体准入另有回执 | 已检查 | 表指作者在合同主题范围的检查，不是 642 项逐一审阅、arXiv 全学科覆盖或独立日级通过；不用 Catchup |
| SRC-OPENREVIEW | 机构页新增卡触发具名比对：作者读到[旧工作坊稿](https://openreview.net/pdf?id=yx26gFIzY7#page=1)；独立者在[出版者所链 2023 arXiv v1](https://arxiv.org/abs/2310.08056v1)核先前已有比例约束、伪标签与嵌入交替 | 已检查 | 独审 OpenReview 请求只返回验证页，未绕过；现有旧确版足以核本稿去重边界，不扩至会务全池或断言后续版本无变化 |

## 3. 候选与判断

首批与补项均已按证据范围独立核过；重要修订只审其变化，不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LV-Eval v1](https://arxiv.org/abs/2402.05136v1) | 2024-02-09 | 以混淆事实、改写与评分门槛区分长度和有效信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 已把干扰、位置与多证据分开；本例的词数档及字面评分阈值不推广到通用上下文质量 |
| [Do Transformer World Models Give Better Policy Gradients? v1](https://arxiv.org/abs/2402.05290v1) | 2024-02-09 | 改世界模型的条件依赖以去掉策略梯度的状态间迂回路径；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25 Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) 的动作历史梯度路径，[POST 通过](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md) |
| [Everybody Prune Now v1](https://arxiv.org/abs/2402.05406v1) | 2024-02-09 | 子网前向扰动与回归估计决定结构删除；3 + 2 + 2 = 7 | 深入完成 | 仅报告：本稿保留推理显存预算下的剪枝成本案例；单卡速度与依赖恢复训练的结果不足以改 Ch28 的恢复或 Ch49 的执行选择 |
| [Improving Token-Based World Models with Parallel Observation Prediction v1](https://arxiv.org/abs/2402.05643v1) | 2024-02-09 | 同一观察内并行预测，分开临时预测槽与可推进历史；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25 Planning](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout) 的观察内并行与递推提交，[POST 通过](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md) |
| [Generalized Preference Optimization v1](https://arxiv.org/abs/2402.05749v1) | 2024-02-09 | 凸偏好损失的尾部与局部正则不等在线 KL；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DPO`，[Ch34 KL-constrained 最优策略](../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略)的正曲率与 on-policy 样本梯度期望，[POST 通过](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md) |
| [Efficient Stagewise Pretraining via Progressive Subnetworks v1](https://arxiv.org/abs/2402.05913v1) | 2024-02-09 | 保留完整模型，逐阶段拉长随机子路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两族实验支持有限训练排程，未建立广泛优于 stacking 或按 FLOPs 换墙钟的决策 |
| [FaaSwap v1 → v2](https://arxiv.org/html/2306.03622v2#S7.SS2) | 2024-02-09 | 新增保活/换入对照，区分可运行与达标；重要修订，不重复评分 | 深入完成 | 仅报告：Ch56 已分开容量、重启与 SLO；这次只新增单节点下的历史对照，不改 LLM 排程边界 |
| [NFA 与经验 NTK v1](https://arxiv.org/html/2402.05271v1#S2.SS3) | 2024-02-09 | 中心化权重统计区分初始化对齐与局部特征学习；3 + 1 + 3 = 7 | 深入完成 | 仅报告：Ch4 区分局部训练核与特征学习；此次测量依赖小模型、初始化和局部时间，不能据代理确定优化器设置 |
| [In-Context Autoregressive Learning v1](https://arxiv.org/html/2402.05787v1#S3) | 2024-02-09 | 分离无噪 AR 识别与预测，区分增广与位置几何；3 + 1 + 3 = 7 | 深入完成 | 仅报告：Ch4 的上下文适应不能被一个特设线性模型的零损替代；保留有限理论例证 |
| [NeuralMatrix v2 → v3](https://arxiv.org/html/2305.14405v3#S3.SS2) | 2024-02-09 | 分段偏移与非均匀宽度、逼近质量与存储；重要修订，不重复评分 | 深入完成 | 仅报告：Ch49 的分段近似/执行成本已有约束；异频且不配平的版本不改硬件结论 |
| [Lag-Llama v2 → v3](https://arxiv.org/html/2310.08278v3#S6) | 2024-02-09 | 扩展迁移测试，区分零样本与等可用历史的微调；重要修订，不重复评分 | 深入完成 | 仅报告：有限通用单变量时序，不改变 Ch7 的普适预算判断，不采行业预测 |
| [Headless-AD v1 → v2](https://arxiv.org/html/2312.13327v2#S4) | 2024-02-09 | 普通模拟中的可变动作空间、提示/目标对照；重要修订，不重复评分 | 深入完成 | 仅报告：Ch79 已分可用动作信息、合法性和探索代价；不扩为真实执行接口 |
| [RoSA v4 → v5](https://arxiv.org/html/2401.04679v5#S5.T2) | 2024-02-09 | 冻结 4-bit 底座后适配比较与稀疏热点实现；重要修订，不重复评分 | 深入完成 | 仅报告：Ch30 的底座精度、适配与运行代价分开；合成热点结果不改训练全链判断 |
| [UALA v1 → v2](https://arxiv.org/html/2401.14016v2#S4.T2) | 2024-02-09 | 普通 QA 的 EM/调用数更正；重要修订，不重复评分 | 深入完成 | 仅报告：Ch78 已区分调用计数、成功率和费用；版本纠错没有新工具控制机制 |
| [SPHINX-X v1](https://arxiv.org/abs/2402.05935v1) | 2024-02-09 | 仅论文：全 padding 占位与冻结视觉分支的一阶段训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的视觉载荷与下游容量分账，不从家族综合任务归因某个机制或重报旧制品 |
| [ApiQ v1](https://arxiv.org/abs/2402.05147v1) | 2024-02-09 | 逐层把低比特权重与低秩初始化绑定到激活误差；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch30 的低位底座/适配分账保留此初始化代价，不由单模型收益更新通用选择 |
| [Learning Complexity Data Pruning v1](https://arxiv.org/abs/2402.05356v1) | 2024-02-09 | 用固定骨干多容量子网置信替代训练式数据评分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的子集评分及有效训练量仍须分验，不把有限排序当通用样本难度 |
| [Noise Contrastive Alignment v1](https://arxiv.org/abs/2402.05369v1) | 2024-02-09 | 显式 reward 与 pair 次序、组内相对归一与单回复对比分开；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch34 当前目标无固定 reward 标尺约束；本次代理评分/换候选数不替偏好目标决策 |
| [IR-QLoRA v1](https://arxiv.org/abs/2402.05445v1) | 2024-02-09 | 分开冻结权重量化校准与适配支路表示增强；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 分清底座数值与 adapter 表达，不以受测配置授信息无损或部署净省 |
| [RepQuant v1](https://arxiv.org/abs/2402.05628v1) | 2024-02-09 | 校准细粒度尺度经重参数化迁到更可执行形式；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch49 保留校准精度与 kernel 消费的分责；没有实测同后端全链，暂不迁入正文 |
| [Temperature and MCQA v1](https://arxiv.org/abs/2402.05201v1) | 2024-02-09 | 采样温度对答对率和文本多样性的具名反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch20 已分别评估输出分布与任务正确性；限定 MCQ 不改变采样默认 |
| [Divide-and-Conquer Prompting v1](https://arxiv.org/abs/2402.05359v1) | 2024-02-09 | 固定深度单次表达上界与外部分治程序的可计算性分离；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch79 已负责受约束分解、边界与合并；条件性复杂度补证不代总开销 |
| [LEAP v1](https://arxiv.org/abs/2402.05403v1) | 2024-02-09 | 用有答案的示例做离线误差归纳，附加规则供测试推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80 已分反馈来源和有效修订；任务内先算规则与测试时反思不共用结论 |
| [NoisyICL v1](https://arxiv.org/abs/2402.05515v1) | 2024-02-09 | 固定底座权重扰动作为数据集相关 ICL 精度和校准消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 评估契约已拆精度/校准及验证调参；小模型结果不定线上策略 |
| [Algorithmic Learning Limits v1](https://arxiv.org/abs/2402.05785v1) | 2024-02-09 | 会各子算法不等于低样本重组；训练表与受限前馈结果分别读；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch8 已区分组合泛化与任务分布；报告保存合成对照，不一般化为 LLM 下界 |
| [Reverse Curriculum RL (R3) v1](https://arxiv.org/abs/2402.05808v1) | 2024-02-09 | 用示范中间状态移动续写起点，结果监督不等逐步标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 已区分轨迹曝光、结果反馈和 step credit；限定数学任务留报告 |
| [Rethinking LLM Editing v1](https://arxiv.org/abs/2402.05827v1) | 2024-02-09 | 授权事实修订后，区分直接检索式检查和普通等义改写回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已要求跨输入形态验独立回归；普通改写指标不证明持久修复或总体安全 |
| [InCoRo v1](https://arxiv.org/abs/2402.05188v1) | 2024-02-09 | 普通物品任务中带观察反馈的闭环与一次方案对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已区分感知反馈与执行可靠性；受控结果不改部署或权限判断 |
| [UADF v1](https://arxiv.org/abs/2402.05457v1) | 2024-02-09 | 普通语音识别后校正保留声学解码信号，在置信低的步重新加权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已保留声学与文本证据接口；受限 WER 不支持换掉原识别路径 |
| [QA-ViT v1](https://arxiv.org/abs/2402.05472v1) | 2024-02-09 | 将问句条件提前到视觉层，换细节敏感性并改变同图复用边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已区分查询无关图像表示与条件读出；无同图多问系统实测 |
| [SpiRit-LM v1（仅论文）](https://arxiv.org/abs/2402.05755v1) | 2024-02-09 | 词级交织语音与文本，区分语义表示和额外声学信息的覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分音频单元容量与对齐；有限理解指标不证明可部署或替代级联 |
| [MC-ViT v1](https://arxiv.org/abs/2402.05861v1) | 2024-02-09 | 视频段内完整处理、旧段视觉表示归并，折衷长视频计算和细节；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch23 的视频压缩已分保留义务和跨段读出；不把视频近似转成文本 KV 规则 |
| [CREMA v1](https://arxiv.org/abs/2402.05889v1) | 2024-02-09 | 多模态分路编码与少量查询表征融合，分开模型预算和派生模态成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已要求查各模态来源和消费边界；不同预算的三点不批准默认加模态 |
| [Mamba-ND v1](https://arxiv.org/abs/2402.05892v1) | 2024-02-09 | 按层改变空间/时间轴和扫描方向，保留组内比较及训练吞吐反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 已有多向输入重排与训练并行边界；此有限设计不作通用最佳顺序 |
| [Interactive Agent Foundation Model v1（模拟聚合）](https://arxiv.org/abs/2402.05929v1) | 2024-02-09 | 普通模拟任务中对比预训练初始条件与从头训练，仅取聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已分预训练迁移与闭环任务证据；两项聚合不能授权真机 |
| [RLNet v1（限定自然扰动聚合）](https://arxiv.org/abs/2402.05521v1) | 2024-02-09 | 固定非线性计数对比干净与自然损坏性能，隔离端到端协议账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch72 分非线性代价、通信与信任假设；分类指标和算子计数不能给密码学或服务保证 |
| [MATRIX v1（限定人评聚合）](https://arxiv.org/abs/2402.05699v1) | 2024-02-09 | 离线数据制备与模型运行分开，独立匿名人评与普通能力分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 已分生成、监督、独立评估；选择性人评不认证部署安全或确立新数据机制 |

## 4. 证据与知识整合

首批与补充证据均使用具名确版，不是运行复现。三段 Books 的[实际位置](../_sources/daily-20240210/BOOKS_SAVE.md)和[独立 POST](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md)已核，不替补充正文或日级验收。

### [LV-Eval v1](https://arxiv.org/abs/2402.05136v1)

N20。[§3.2–3.3](https://arxiv.org/html/2402.05136v1#S3.SS2)的相似但冲突事实测试分辨证据，问题、内容和答案一起改写减少记忆/常识短路，关键词召回达门槛后才计答案 F1，避免格式词抬分；三者不等价。11 个中英 QA 数据集、16k–256k 五档是英文词数/中文字符数（含论文规定的标点），不是各模型 tokenizer 的输入 token 容量。§4.1 使用 greedy，窗口不足便截掉上下文中部并拼首尾，长档不能解释为模型实读全量。

[表 4](https://arxiv.org/html/2402.05136v1#S4.T4)在 hotpotwikiqa-mixup 上，ChatGLM3-6B-32k 的无上下文得分由 12.24 降到改写后的 4.96，带改写上下文的 16k 得 16.98；只能表明测试对原有先验及改写敏感，不能隔离预训练数据泄漏。§4.3 的混淆事实在 multifieldqa 影响较大、hotpotwikiqa 没同程度下降；[表 5](https://arxiv.org/html/2402.05136v1#Sx1.T5)同一输出在 cmrc-mixup 128k 从原 F1 31.76 到关键词＋过滤评分 14.16，不是模型本身退步。人工改写、答案标记与推理都付费；关键词规则还需用可接受的释义查误判，不替部署容量或真实多证据推理。

### [Do Transformer World Models Give Better Policy Gradients? v1](https://arxiv.org/abs/2402.05290v1)

N82。[§3–4](https://arxiv.org/html/2402.05290v1#S3)中，历史状态模型即便用 self-attention，每次预测也可能吃到上一步自产状态，梯度沿外部递推连乘。AWM 由初态和截至当前的动作历史预测后态，不把已经预测的中间状态接回模型作动态输入；策略仍逐步读取状态决定动作。不能把预测器的依赖变化说成整个闭环被并行化。[§4.2 推论 2.2](https://arxiv.org/html/2402.05290v1#S4.SS2)的指定 attention AWM、确定性设定给最坏情形的梯度范数上界 `O(H³)`；证明主路径对 policy input 停梯度（App. F.1 另做消融），并有 reward/policy 正则性条件。范数上界不是无偏性，也不说明相比 simulator 的梯度方向总更准。

[§5 图 4/5](https://arxiv.org/html/2402.05290v1#S5.F5)分开了双摆的回报形状诊断与八个低维 Myriad 模拟任务的策略训练；后者 10 seeds、95% CI 的 IQM，对作者所测的 HWM、Markov 和普通 RNN 路径在长 horizon 有优势。App. F.2 的 LSTM AWM 也能较好工作，不能只归因于 Transformer。拟合和验证动作历史覆盖、长序列前向/反传、真实交互和超参搜索仍有成本。离开支持域时，保留短展开或已校准的真实环境核验，不把更易优化的学得目标当真实回报或控制安全。

已整合到 [Ch25 Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) 的 MPC/actor 分工之后、WATO 之前，只收入预测条件改变策略梯度计算图的取舍；[独立 POST 通过](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md)。

### [Everybody Prune Now v1](https://arxiv.org/abs/2402.05406v1)

N142。[§3.1–3.3](https://arxiv.org/html/2402.05406v1#S3)给只能放下母模型前向的情形一条备用路径：按廉价先验缩小候选头及 FFN 维度，构造并前向评估一批删减子网，以欠定回归近似模块贡献，再逐轮删除结构并重估。不是精确模块贡献或最优掩码；拟合回归本身用 Adam，而剪枝无需对母模型反传。§4 的 LoRA/蒸馏或小模型全量恢复训练另付费，不属于 forward-only 工作流。

[表 2](https://arxiv.org/html/2402.05406v1#S4.T2)单 A6000 48GB，LLaMA-2-7B 到约 3B、50% 稀疏的受测配置，Bonsai 恢复后 WikiText-2 PPL 8.89、相对原 7B 端到端速度 1.58×。Wanda 2:4 未恢复 10.52/1.14×，恢复后 8.34/0.75×：表注指出后者的 LoRA 不能直接并回而保持 2:4，不互签精度和执行路径。该表未给可移植的精度、并发、输入输出长度或 SLO 合同。不同扰动数量的[表 5](https://arxiv.org/html/2402.05406v1#S7.T5)在所测配置从 50 次失败，到 200 次 PPL 61.63、1000 次 22.09（不含恢复）；[表 6](https://arxiv.org/html/2402.05406v1#S7.T6)另测恢复 19.47→10.39→8.89，不把两表连成同一曲线。要计全部子网前向、拟合和下游恢复；有反传显存或搜索负担过大时应保留原剪枝路径。Ch28 的剪后恢复和 Ch49 的逻辑稀疏/执行身份在书中已有独立边界，此处留历史对照。

### [Improving Token-Based World Models with Parallel Observation Prediction v1](https://arxiv.org/abs/2402.05643v1)

N248。[§2.2–2.4 图 4–6](https://arxiv.org/html/2402.05643v1#S2.SS3)把 RetNet 的历史状态和一组专用预测槽一起用于同一观察的并行输出。预测槽不写入 recurrent state；为下一环境步推进状态的，是实际选取/生成的观察 token 与对应动作，不是这些槽自身。作者计数是从逐观察 token 串行的 `HK` 到预测与更新交替的 `2H` 次调用，而非总 FLOPs 与 `K` 无关；并行槽也不证明保留逐 token 自回归的同一联合分布。

[图 1](https://arxiv.org/html/2402.05643v1#S0.F1)的 15.4× 是 REM 对 IRIS 的 imagination 阶段，时间在 RTX 4090，作者多数其他实验用 V100；REM/IRIS 分别用 64/16 个 observation tokens，不是等 tokenizer 的算子对照。[§3.2 图 9–10](https://arxiv.org/html/2402.05643v1#S3.SS2)在按差异挑出的 8 个模拟游戏子集（各 5 seeds）另有去 POP 消融：想象/actor-critic 阶段变短，但 world-model 训练因额外预测槽而变长。只采聚合，不取操作示例；训练全账含 tokenizer、状态更新、真实模拟交互与策略更新，不将该速度换成全轮训练、真实控制或生产延迟。

已整合到 [Ch25 Planning](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout) 的 DreamFormer 与对象 slots 之间，保观察内并行、递推提交和两类时间账；[独立 POST 通过](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md)。

### [Generalized Preference Optimization v1](https://arxiv.org/abs/2402.05749v1)

N289。[§2–4](https://arxiv.org/html/2402.05749v1#S2)用同 prompt 的 reference-relative 回答 log-ratio 差与凸损失统一 DPO 的 logistic、IPO 的 square、SLiC 的 hinge；hinge 过阈值停止施加梯度、logistic 的压力渐减。光滑且零点斜率为负的损失在 margin 近零才用二阶近似，且须零点正曲率才有非零局部平方项；非光滑及远离参考时不照搬。pair margin 不等单回答 log-ratio。[§4.2 式 8/图 4](https://arxiv.org/html/2402.05749v1#S4.SS2)中，离线罚项按固定分布 `μ` 取平均；在参考支持与可微条件成立时，KL 梯度等于按当前策略采样后对逐样本平方项的梯度取期望，不是对随参数移动的采样分布下平方损失期望取全梯度。三峰高斯反例虽共享全局零点，离线曲线仍可有异地局部极小。

[§4.3/§5、App. A.3](https://arxiv.org/html/2402.05749v1#S5)在 700M T5X 摘要上，离参考近或离线平方罚项较低时两曲线较一致；小 `beta`、偏离较大时对应更弱。2,000 条摘要由 PaLM-2 两两评判，最高区域大多在 `beta=0.1–1`，不是人评或普遍最优；§5 的 sweep 明示末 checkpoint 20k 步，附录的通用训练说明为 200k，不合并成同一运行时预算。应付出不同损失的选参、离线覆盖检查和当前策略样本上的 drift/质量监测，不用同一数字的 `beta` 或较低训练 loss 替 KL 验收。

已整合到 [Ch34 KL-constrained 最优策略](../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略) 的受限策略族反例之后、Bradley–Terry 前，补的是共同全局参考点也不保证梯度路径一致；[独立 POST 通过](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md)。

### [Efficient Stagewise Pretraining via Progressive Subnetworks v1](https://arxiv.org/abs/2402.05913v1)

N355。[§2/4](https://arxiv.org/html/2402.05913v1#S2)训练期始终保留完整残差模型，每步只选择一个有序子路径（未选层旁路），逐阶段增加长度；完整模型可在阶段中评价，但该次旁路层不获当前步更新，不等同新加层的 stacking 或推理时减深。[表 1](https://arxiv.org/html/2402.05913v1#S4.T1)的 BERT-Base 675k 等步、同峰 LR 对照，基线/6-8-10-12 RaPTr 的相对 FLOPs 1.33/1.00、验证 loss 1.76/1.75；约四分之一节省，不是减少 75%。表 2 等 FLOPs 的 BERT-Large 62.5k 档 stacking 1.78 胜 RaPTr 1.80，较长档 1.41 并列；配方有反侧。UL2-1.6B [表 3](https://arxiv.org/html/2402.05913v1#S4.T3)明确把开始 30k 全模训练和末期少 30k 配平，不能将该方案的收益归于纯子路径；[附录 C](https://arxiv.org/html/2402.05913v1#A3.T8)的阶段 step/s 不等整个训练的墙钟。全部参数仍需保存，活动层曝光与常驻优化器/硬件效率应另验。

### [FaaSwap v1 → v2](https://arxiv.org/html/2306.03622v2#S7.SS2)

R485。只收 [v1 §7.2](https://arxiv.org/html/2306.03622v1#S7.SS2)到 [v2 图 8](https://arxiv.org/html/2306.03622v2#S7.F8)的三路新增对照；不重报 v1 已有的 remoting、model swapping、排程。单节点 48 vCPU/384 GB、4×32 GB V100，生产 trace 子集每函数 5–30 次/分钟，八种模型轮配；§7 默认按每函数 p98 与 CV 80 ms、Bert-qa 200 ms 比较，初始 warm-up 不消除闲置后回收造成的再次冷启。160 个目标函数时，Native 最多可运行 72、移植保活的 INFless-KA 可运行 112（其中达标数对应整组目标为 7/160），作者报告 FaaSwap 160/160 达标。支持数和 SLO 达标数不互代；并非完整 INFless 的 early-binding/动态资源分配运行，且无把各个 FaaSwap 机制逐一开关的该组三路因果结论。显存回收、后续 cold-start、权重传输和每个函数尾延迟需分账，不外推到连续 LLM 解码、KV 生命周期或现行线上 SLO。

### [NFA 与经验 NTK v1](https://arxiv.org/html/2402.05271v1#S2.SS3)

C382。[§2.2–3.2](https://arxiv.org/html/2402.05271v1#S3)比较权重 Gram 与由层内 pre-activation tangent kernel（PTK，层级经验 NTK 的相关因子）加权的梯度外积；对权重先扣初值，使初始大权重不直接支配比较。初始化附近两份中心化矩阵从二阶时间项起步，标签与输入结构可主导是否对齐，不等「整个 NTK 随权重一起变」。全连接、梯度下降的起点推导与 MSE 零初始输出的具体化分开；单隐层二次激活的精确高维预测依赖自由独立、self-averaging 等条件。[图 3](https://arxiv.org/html/2402.05271v1#S3.F3)为反向控制数据的四个种子，不把两隐层 ReLU 的近似或后程 PTK 漂移补成定理。

[§4.2/图 5](https://arxiv.org/html/2402.05271v1#S4.F5)高初始化时，标准训练的首层权重 Gram 接近单位阵，而按层限制更新速度能让它更接近合成任务的真梯度外积方向；改变层速度不等改善独立通用泛化。要计初始权重快照、层级梯度/核统计、速度配置及任务验证，不据中心化相关提高写默认 optimizer。日期链见[补充独立准入](../_sources/daily-20240210/INDEPENDENT_SUPPLEMENT.md#cross两个精确-v1)。

### [In-Context Autoregressive Learning v1](https://arxiv.org/html/2402.05787v1#S3)

C414。[§§3–5](https://arxiv.org/html/2402.05787v1#S4)的无噪 AR(1)序列把从上下文识别转移与应用转移作下一预测分开。增广 token 给当前与上一时刻值；在可交换正交矩阵、特定初始化、对角子块和单层线性 attention 下，最优前向可实现一次内目标梯度步，不是推理时改模型权重。非增广后改用对角多头、倒数第二个输出位置、无 residual 且目标遮蔽，刻画特殊位置编码和跨头正交的零人口损失解，不能混用前一证明。

[§6 图 5–7](https://arxiv.org/html/2402.05787v1#S6)的非交换正交、维度 5 与最长 50 的合成数据，1–6 层的 early-layer MSE 可接近调速的内目标 GD，深一些并未跟上后者；不改输入时增加头数也不保证明显变好，输入复制后的改善另列。同形状留出不是 OOD，增广、外层训练、选参和验证仍计费；只保特殊架构的可解释对照，不移植到通用 softmax 模型。日期同[补充回执](../_sources/daily-20240210/INDEPENDENT_SUPPLEMENT.md#cross两个精确-v1)。

### [NeuralMatrix v2 → v3](https://arxiv.org/html/2305.14405v3#S3.SS2)

R480。对读 [v2 §3.2](https://arxiv.org/html/2305.14405v2#S3.SS2)与 v3：旧版已有固定粒度分段逼近和 GEMM 映射；v3 垂直方向用近似残差修正段输出偏移，横向让曲率较大的区间使用更细分段，把额外斜率/偏置参数预算移到敏感区间。采用 [v3 §5.3 图 7](https://arxiv.org/html/2305.14405v3#S5.SS3)的近似质量对照，另交代存储口径：[v2 表 1](https://arxiv.org/html/2305.14405v2#S3.T1)的 FP16 行已列 ResNet-50 114 KB、BERT-base 49.2 KB；[v3 表 2](https://arxiv.org/html/2305.14405v3#S5.T2)将同样的额外参数数值标为 FP32。不能把数字本身当作 v3 新压缩、等精度节省或全网体积。

[v2 表 2](https://arxiv.org/html/2305.14405v2#S5.T2) 与 [v3 表 1](https://arxiv.org/html/2305.14405v3#S5.T1)虽写同型号 FPGA，列明频率分别 1 GHz 和 200 MHz；模型与精度范围也不可随编号补齐。分段查索引、校准或微调、额外参数读取和真实执行均收费，不以跨版吞吐/功耗值归因算法，更不迁到 GPU 或所有非线性算子。

### [Lag-Llama v2 → v3](https://arxiv.org/html/2310.08278v3#S6)

R539。[v2 表 1](https://arxiv.org/html/2310.08278v2#S5.T1)只在两个未见集作 zero-shot、有独立的扩量实验。v3 [表 1、2 与 §6](https://arxiv.org/html/2310.08278v3#S5.T1)分开七个未见集的零样本与单集微调：以 CRPS 排序均值 6.714→2.786，是 v3 内能否适配的比较，不是跨版本性能提升或总体绝对 CRPS。少历史一表使用各训练集末 20/40/60/80% 做微调（非推理时 few-shot 提示），同可用历史的监督基线从头训练，不配平上游跨域预训练与调参成本。

迁移的可用历史、目标域失配和预训练/验证分账才是差额。没有适配资料时保留零样本与成熟监督基线的各自适用条件；不采行业预测、不据名次推出普遍领先或等资源。

### [Headless-AD v1 → v2](https://arxiv.org/html/2312.13327v2#S4)

R570。[v1 两张 bandit 图](https://arxiv.org/html/2312.13327v1)已有可变动作集合与后悔值，只收 v2 [§4–5 图 6–9](https://arxiv.org/html/2312.13327v2#S4)新增的普通模拟聚合。动作集合提示消融显示短回合缺显式信息时结果更弱，多回合普通导航可从上下文获得信息，不能推广为所有情况都可省提示。替代目标对照在 bandit 的最终后悔值可近似，但尝试动作更少；导航成绩可退至随机水平。论文的 MSE 变体也改变了读取动作的方式，不是纯训练目标因果对照。

[App. G 表 1](https://arxiv.org/html/2312.13327v2#A7.T1)A100 普通网格 27h/19h 为含评价的时长，Headless-AD 的评价集合更多，不当等预算训练加速或相同尾延迟。动作集合定义、提示开销、探索分布和独立模拟回归仍需分验，不采实物动作或伤害步骤。

### [RoSA v4 → v5](https://arxiv.org/html/2401.04679v5#S5.T2)

R583。[v4](https://arxiv.org/html/2401.04679v4#S5)已存在低秩加稀疏、Sputnik SDDMM 及超参择优。v5 [表 2](https://arxiv.org/html/2401.04679v5#S5.T2)新增 LLaMA2-7B 冻结 4-bit 双重量化底座、单 epoch 的 QLoRA/QSpA/QRoSA。比如 `r=32` 参照预算组 QRoSA* 表列显存 11.1 GB 对 QLoRA 13.0 GB，SQL 88.3 却低于 89.0；QRoSA* 是拆分择优，不能同一配置签所有任务。v4 表 2 是 mask 估计，不与 v5 同号作前后差。

[App. A.1 图 6](https://arxiv.org/html/2401.04679v5#A1.F6)利用空行列较多的 mask 收窄 SDDMM 工作，在抽取 mask、随机 FP32 操作数、固定 `K=512` 的合成热点对比 Sputnik 得几何均值 1.36×；不能当 4-bit 训练全程、更不能当线上推理速度。布局制备和维护、CSR 更新、量化、适配和完整回归均计价。

### [UALA v1 → v2](https://arxiv.org/html/2401.14016v2#S4.T2)

R596。对读 [v1 表 2](https://arxiv.org/html/2401.14016v1#S4.T2) 与 [v2 表 2](https://arxiv.org/html/2401.14016v2#S4.T2)，仅采用普通问答测量更正。LLaMA2-70B 的 UALA-M，HotpotQA EM/调用由 36.4/1302 改为 38.4/925，但 StrategyQA 从 66.4/492 改为 66.1/572；带 Backoff 的对应两组为 40.4/1302→40.2/925、72.2/492→71.8/572。表 3 和附录表 12/13 对应多次推断的更正，不挪给单次推断；校准标签/文字整理不能当新的实测。

只证现值和比较方向发生变化，无充分说明把它归为一次新受控实验。EM 和总工具调用分开，仍缺在同 token、等待和全链预算下的净影响；不重收旧决策机制或用历史改表改写现代工具可靠性。

### [SPHINX-X v1](https://arxiv.org/abs/2402.05935v1)

N368，仅[当窗论文 §3.2/图 3](https://arxiv.org/html/2402.05935v1#S3.SS2)：去两个视觉分支（CLIP-ViT、Q-former），保 DINOv2 与 CLIP-ConvNeXt；完全由 padding 填成的子图不用跑视觉编码，用可学习占位交给后续，而非对任意无信息区域删 token 或零计算。单阶段多模态对话训练更新 LLM 与投影，两支视觉编码器仍冻。§3.4/§4 同时变更底座、语料、视图和训练，家族表不能隔离 skip、删编码器或阶段收益；缺其中任何一轴的配平墙钟，视觉分流、数据整备和训练仍付费。[Tiny / MoE 的更早固定对象](../_sources/daily-20240210/INDEPENDENT_SUPPLEMENT.md#仅条件sphinx-x-与安全边界)照旧，不将机制上线或模型首发改为本窗。

### [ApiQ v1](https://arxiv.org/abs/2402.05147v1)

N27。[v1 §4](https://arxiv.org/html/2402.05147v1#S4)的层级校准以已量化上游产生的输入配对原全精度层输出，共同优化低位量化和低秩起点，再训练适配分支；与只拟合权重之差不同，不能保证激活无损。[表 2](https://arxiv.org/html/2402.05147v1#S5.T2)在 LLaMA-2-7B 的 2-bit 比较中，LoftQ/ApiQ 为 WikiText-2 PPL 7.85/7.46、GSM8K 20.9/26.0；回到 4-bit，同模型 PPL 5.24/5.28，优势不单调或全指标成立。表 6 的 7B 校准耗时 6h，和图 2 的 A100 80GB、rank 64、batch 1、序列 2048 下的微调显存比较不是同一步；必须计校准、后训和部署路径，不把低比特等同实际加速或同设备必能放下。

### [Learning Complexity Data Pruning v1](https://arxiv.org/abs/2402.05356v1)

N118。[§3 和表 1](https://arxiv.org/html/2402.05356v1#S4.T1)以同预训练模型不同深度子网的平均置信估计价值，再从较易组中留多样性，和不做参数更新的其它排序对照；子网置信不是题目真实难度。图像切片的 LC 评分耗时 0.22 分钟，Forgetting 15.38 分钟，不能放到 LLM 端计时。[表 3](https://arxiv.org/html/2402.05356v1#S5.T3)用 UltraChat、Qwen-1.8B、各训练 1 epoch，10% easy 子集 PPL 4.94，对 10% 随机 5.07、全量 5.41；三者不是等训练 token/更新次数，直接评分亦是模型评价。前向评分、选择、多样性计算与完整训练各付费，换数据/骨干需重新验证，不从这次给出保留比例。

### [Noise Contrastive Alignment v1](https://arxiv.org/abs/2402.05369v1)

N122。[§§3–4 / 表 1](https://arxiv.org/html/2402.05369v1#S2.T1)中，InfoNCA 在同 prompt 候选内按奖励加权归一，pair 隐式偏好极限接回 DPO；NCA 用正样本和参考/噪声对比项拟合每条回复的权重，能对绝对数据似然施加不同约束。这不把显示的评分值等同真实 reward 或严格保留参考概率。约 64k UltraFeedback 指令、每题四回答由 GPT-4 给 0–10 分；改变标尺、题目内候选分布或 reference 都影响可比性。

[表 2](https://arxiv.org/html/2402.05369v1#S4.T2)的 Zephyr-7b-sft 同源组内，InfoNCA-reward/NCA-reward 的 MT-Bench 为 7.63/7.52，AlpacaEval 92.35/90.31，MMLU 59.38/59.22；同表 Zephyr-7b-beta 的 MMLU 61.44，但训练资料及配置不拿来配平。§5 的 reward–KL 以约 2k 留出指令的 token KL 与两个 GPT-4 代理评审量验，不是人评或同选择分数的 reward 真实性。标注、额外候选和网格选参、训练及独立漂移回归都需计费；不外推单一赢家。

### [IR-QLoRA v1](https://arxiv.org/abs/2402.05445v1)

N159。[§3.2–3.3](https://arxiv.org/html/2402.05445v1#S3.SS2)先以权重统计校准量化（ICQ），再用有小量可学习缩放的旁路在低秩适配的输入/输出之间保表示（IEC）；不是 N27 的联合初始化。[表 4](https://arxiv.org/html/2402.05445v1#S4.T4)同 4-bit LLaMA-7B 切片 MMLU 均值 vanilla 38.4、ICQ 40.3、IEC 40.2、二者 40.8；Other 子项组合 45.5 低于 ICQ 单用 46.7，不是各维统一加法。表 5 的 7B 参数容量和微调为 2.34→2.39 GB、15.33→15.40 h，容量字段不是训练 GPU 峰值或线上驻留。校准、参数和推理 kernel/量化布局另验；不等价无损或净省。

### [RepQuant v1](https://arxiv.org/abs/2402.05628v1)

N241。[§III-C/图 6–7](https://arxiv.org/html/2402.05628v1#S3.SS3)先用按通道的 LayerNorm 激活范围，再把尺度/偏移折入 norm affine 与下游投影以使执行用层级量化；Softmax 用 log√2 表示，反量化按奇偶与调整后的 scale 交给 log2 形式。变换依赖该算子和相邻参数可配套，整数 clip、舍入及累积误差不自动等价。

[表 VII–VIII](https://arxiv.org/html/2402.05628v1#S4.T7)的 W4/A4 LLaMA-13B，LayerNorm 直接按层、按通道、重新参数化的平均准确率是 32.61/52.38/51.93（全精度 65.99），表里效率勾不是实测延迟。表 VIII 则显示此评测下 Softmax 细粒度与迁移后均 51.93。表 X 的 GPU 秒数是校准优化开销，不是端到端；保原精度路径和量化回归，需真实 kernel、shape、硬件及调度账才能判部署。

### [Temperature and MCQA v1](https://arxiv.org/abs/2402.05201v1)

N45。[§2.4、§3.1](https://arxiv.org/html/2402.05201v1#S3.SS1)在 GPT-3.5/1,000 道抽样选择题上测试 0–1 的 11 档，五类 system prompt 的 Kruskal–Wallis 检验均未拒绝零假设（CoT p=0.406）；四模型对照只使用较小的 100 题卷，其中两个 Llama 2 设置未显著高于随机猜测，不能由低基线稳定性排除温度效应。图 4 的同类小卷在 GPT-3.5 的 1.2 开始明显下降，图 5–6 则显示更高温度降低文本相似度。假设检验不是配对等效检验，不能跨 API 实现、任务或采样配置给默认值；保重采样、版本固定和准确率/多样性两套评估成本。

### [Divide-and-Conquer Prompting v1](https://arxiv.org/abs/2402.05359v1)

N120。[§3–4](https://arxiv.org/html/2402.05359v1#S4)把拆、局部求解与合并显式分开，保留分支依赖和合并状态。对指定指针编码的 2-BSI，若 TC0≠NC1，固定深度对数精度 Transformer 单次直接求解的表达边界与外部递归、同一固定模型多次调用的构造不同；不是不带精度/程序条件的 Transformer 下界，也不保证实际模型会构造正确拆分。

[§5.1/图 3–4](https://arxiv.org/html/2402.05359v1#S5.SS1)独立测试 200 对五位整数，严格全位匹配与编辑距离分报；两 API 模型上 DaC 准确率均超过 40%，IO、CoT 和 CoT-SC 接近零；另列去掉阶段解耦的对照，不把理论用例当实测训练或生产收益。并行子调用可缩短关键路径，不抹除多层递归、全部子调用和合并；非等调用、非同吞吐，错误拆分仍需外部核验，普通乘法当然可退到确定程序。

### [LEAP v1](https://arxiv.org/abs/2402.05403v1)

N141。[§3/表 1](https://arxiv.org/html/2402.05403v1#S3.T1)由少量已知答案的示例归纳规则，再与示例一并放进普通推理上下文；同任务 few-shot CoT 对照中 GPT-4 的 HotpotQA 36.35→39.65（high-level）、DROP 72.05→79.55（low-level），Gemini Pro 的 HotpotQA 28.25→25.50（high-level）反向。各示例需前置采样 15 个输出再做比较与归纳，测试仍读更长提示；同例数不等于同 token/调用预算，也没将收益与任意等长附加文字完全隔离。仅普通任务级证据。

### [NoisyICL v1](https://arxiv.org/abs/2402.05515v1)

N184。[§3 的实验设置/表 1](https://arxiv.org/html/2402.05515v1#S1.T1)按模型/数据在验证集选扰动强度，分别量 GPT-J、GPT-2 在 12 个分类集上的表现，主表 4 个示例、每 query 两次、每项实验重复十次。GPT-J 测试均值 accuracy 52.22→56.41、ECE1 25.85→20.36（百分数），SST2 accuracy 79.15→78.82 且个别项 macro-F1 下降。尺度搜索、随机重复和模型版本漂移测试增加成本；不能把单数据峰值或标签边际更平视为普遍更可靠。

### [Algorithmic Learning Limits v1](https://arxiv.org/abs/2402.05785v1)

N301。[§4 表 2–3](https://arxiv.org/html/2402.05785v1#S4.T2)合成 PEN 对 LLaMA 150M 直接测同分布测试样本准确率：四子任务 1.00/1.00/0.99/0.91 时，100k PEN 的联合任务仍为 0.00；500k PEN 加同组子任务到 0.93，而只训练 750k PEN 到 0.98，联合在同 750k PEN 是 0.95。这里明确报告样本分账与训练至收敛，不是完全配平的组合增益。辅助损失等额外监督也不能按无标签重组计。

[§5](https://arxiv.org/html/2402.05785v1#S5)在指定前馈模型、概念类和快速记忆假设下给数据低效和模型大小取舍；不是对 Transformer、所有优化器、OOD/真实任务的统一结论。该实验须购买子任务/复合训练样本和重复训练，并直接验组合任务，而不是以子项熟练度代复合评估。

### [Reverse Curriculum RL (R3) v1](https://arxiv.org/abs/2402.05808v1)

N312。[§3](https://arxiv.org/html/2402.05808v1#S3)从有正确路径的示范前缀起步、模型自行生成余下部分，训练起点逐步后退到无该前缀；用 outcome 及轨迹难度相关的部分奖励，不给每一步独立正确标签。[表 2](https://arxiv.org/html/2402.05808v1#S3.T2)在 Llama2-Base 7B 的 GSM8K 测试，SFT 41.55、RL 44.67、只分阶段的 Staged RL 47.69、R3 50.49；[表 4](https://arxiv.org/html/2402.05808v1#S5.T4)移除部分奖励为 44.6。训练用带推理路径的示范、RL 各组先 SFT、数学 RL 50 epochs 报最佳；阶段数和生成长度改变实际 rollout 账，不凭 epoch 对齐推 FLOPs 或上线泛化。

### [Rethinking LLM Editing v1](https://arxiv.org/abs/2402.05827v1)

N319。[表 1](https://arxiv.org/html/2402.05827v1#S3.T1)只取 Llama-7B/CounterFact 同一已修改事实的直问和普通改写准确率，例如 ROME 99.9→74.7，MEMIT 99.9→78.2，IKE 99.7→98.0。直问近饱和并不能证明跨表述成功，且方法用不同记忆载体，不能拿准确率直接选部署或宣称其他事实不受影响。独立改写、语义保真核对和未修改事实复测均计成本；不收案例或复现步骤。

### [InCoRo v1](https://arxiv.org/abs/2402.05188v1)

N42。仅普通物品任务聚合。[§3.3/表 1](https://arxiv.org/html/2402.05188v1#S3.T1)静态两设备的一次方案基线／闭环成功率分别 20%／92.6% 和 16%／78.3%；[表 3](https://arxiv.org/html/2402.05188v1#S3.T3)第一设备的动态切片完整方案 83.2%，去掉一个观测分支为 50.4%、去另一分支是 82.4%，不能把收益定给每个组件或把静态成功率当动态成功率。额外观测及推理付费；成功率不涵盖时延或全部失败，不收操作实施、执行配置或权限外推。

### [UADF v1](https://arxiv.org/abs/2402.05457v1)

N164。[§3.3/表 1–2](https://arxiv.org/html/2402.05457v1#S5.T1)对输出步保留声学 ASR 后验，与 N-best 文字纠错分布晚融合；ATIS/WSJ 纯 GER WER 为 1.61/2.83%，静态晚融合 1.36/2.55%，UADF 1.24/2.47%。表 2 最弱 ASR 设定下静态 1.51% 而 UADF 1.52%，不是各上下游强度均有净益。保留声学分支、分布校准和逐步融合要计算和校验，不能用 WER 当延迟或置信可校准的单独证明。

### [QA-ViT v1](https://arxiv.org/abs/2402.05472v1)

N169。[§3/表 3](https://arxiv.org/html/2402.05472v1#S5.T3)将编码后的问句注入冻结视觉主干的较晚层，使不同问题读取不同视觉表征。VQA v2/VQA T 的固定无问句基线 70.0/44.7，晚融合 Enc. 72.0/48.7，早融合 67.9/41.7；全层 69.5/45.9，说明不是越早、越多越好。同图多问可以尝试共用问句注入前的计算，注入后不能直接假定共用；问句编码、重复视觉后段及缓存须另测，单问准确率不代表服务延迟。

### [SpiRit-LM v1（仅论文）](https://arxiv.org/abs/2402.05755v1)

N290，仅 v1 论文。[§3/表 5](https://arxiv.org/html/2402.05755v1#S3.T5)把有词级对应的普通语音单元与文本交织做继续训练；语义单元与额外韵律信息是不同负担。100k step 变体对照，Topic-StoryCloze T→S / S→T Base 72.7/88.6，去交织 57.5/71.9；MMLU Base 36.9，Text Only 40.1，不能以跨模态提升遮盖纯文本差额。音文对齐、额外音频 token 和继续训练需预算；理解题不等于自然使用质量或同期可获取权重，只取普通语义聚合。

### [MC-ViT v1](https://arxiv.org/abs/2402.05861v1)

N330。[§3 图 2](https://arxiv.org/html/2402.05861v1#S1.F2)当前视频段保较多细节，较早片段先选择/聚成少量中间向量再供后段读；传递的是视频表示而非对已生成文本的无损 KV 重排。历史范围、每段保留量及归并算法决定可恢复细节和预算。

[§4 图 4–5](https://arxiv.org/html/2402.05861v1#S4.F4)图 4 各模型均以 64 帧训练，按测试帧量展开，作者报相对全时空注意力约一数量级的内存占用及 FLOPs 差；图 5 Diving48 的 k-means/coreset 每段保留 128 表示（相对 MA-ViT 16 倍压缩），同图另列随机保留和无历史对照，不能将收益全归聚类，或据曲线推生产延迟。长视频微调、聚合、状态读取和丢细节的任务回归仍计费。

### [CREMA v1](https://arxiv.org/abs/2402.05889v1)

N346。[§3.2/表 5](https://arxiv.org/html/2402.05889v1#S4.T5)用分模态编码、查询瓶颈及自门控聚合，而非把全部模态查询直接串联。NeXT-QA 视频单模态 71.6/1.30K GFLOPs，自门控 73.0/1.46K，串联 73.5/6.14K；表中另报 SQA3D 分数，但 GFLOPs 列按 NeXT-QA 口径，不能套到两个数据集。深度、光流等派生模态需要感知模型或离线预计算，额外数据读取及实际 wall time 不由可训练参数量和表中 FLOPs 替代。

### [Mamba-ND v1](https://arxiv.org/abs/2402.05892v1)

N348。[§4.3/表 4](https://arxiv.org/html/2402.05892v1#S5.T4)变的是原 grid 展开/还原及逐层扫描方向，不是物理时间反演、状态迁移或同权重即插即用。交替方向的 block-level 控制 IN1K/HMDB-51 79.4/59.0，1D-SSM 76.4/34.9；实现还须查参数和布局，[表 2](https://arxiv.org/html/2402.05892v1#S5.T2)Mamba-2D→3D 不等容量（24M→36M），A100 训练 12→17GB、39.2→19.6 samples/s，同时准确率 51.2→59.0。逐轴 reorder、局部邻接和训练并行不可由线性单次 scan 推最优。

### [Interactive Agent Foundation Model v1（模拟聚合）](https://arxiv.org/abs/2402.05929v1)

N363。只取[表 1](https://arxiv.org/html/2402.05929v1#S6.T1)的普通 CALVIN、Language Table 模拟聚合。从头／预训练后，CALVIN 1-step 20.6／64.8、2-step 0.8／29.0、平均成功链长 0.214／1.127；Language Table 成功率 40.0／42.0，不能互借效应。预训练是多来源、多条件的联合变化，不能分离单一因果；§6.1 作者报整体使用 12×16 张 V100 共 175 小时（wall time），不是下游推理或单任务开销。只记录聚合，不取其他任务、运行配置、策略或真实能力结论。

### [RLNet v1（限定自然扰动聚合）](https://arxiv.org/abs/2402.05521v1)

N186。只取[§3.1/表 1](https://arxiv.org/html/2402.05521v1#S3.T1)干净图像、自然损坏以及非线性计数。CIFAR-100 / ResNet18 的 50k 计数下 RLNet／SeNet 的干净准确率 74.87／74.51%，自然损坏均值 60.72／48.71%；RLNet 全非线性参照是 557k、78.68／63.31%。所以部分保留不是对每项都无损。同计数可比较这些任务指标，但计数比不是实际通信、延迟或密码学保证；特定协议、批量、网络与实际实现另核。不采用其余评价列或复现实验信息。

### [MATRIX v1（限定人评聚合）](https://arxiv.org/abs/2402.05699v1)

N268。只取[图 6／§5.3](https://arxiv.org/html/2402.05699v1#S5.F6)与[附录 D](https://arxiv.org/html/2402.05699v1#A4)的匿名配对人评聚合：100 道抽样问题、35 位非作者志愿者，13B/30B 合计 1,750 份评分（不是 1,750 个不同问题）；图中受测微调模型在人评偏好上优于对照 GPT-4，不外推开放人口、失效率或真实安全。另看[表 4](https://arxiv.org/html/2402.05699v1#S5.T4.fig2)，30B Vanilla→微调 Vicuna 8.37→8.49，MT-Bench 6.99→6.99。离线制备训练数据与在线执行额外模型调用是不同方案；离线生成、训练、人工核验均付费，没证明配平总预算或组件独立收益。不采用生成步骤、风险样例或可执行流程。

## 5. 缺口与下一步

- **首批通过必要证据及三段 POST。** [首批独立证据](../_sources/daily-20240210/INDEPENDENT_EVIDENCE_FIRST.md)与 [Books POST](../_sources/daily-20240210/INDEPENDENT_BOOKS_POST.md)已投影 §3–4；释放 Ch25、Ch34 写入权，不代替 §6。
- **两次独立补充证据已关闭。** [New A](../_sources/daily-20240210/INDEPENDENT_EVIDENCE_NEW_A.md) 12 项、[New B](../_sources/daily-20240210/INDEPENDENT_EVIDENCE_NEW_B.md) 18 项；N312 表 4 已补精确锚点，R480 已区分旧表 FP16 与新表 FP32 的相同数值及异频边界。合首批 7 项共 37 项；没有已准入但尚未作者审阅或尚无独立确版证据的候选。
- **本窗终态保留：机构目录。** [逐源恢复点](../_sources/daily-20240210/DISCOVERY.md#日级来源与排除停止)：Google Pubs 同期分页、FAIR 历史清单、DeepSeek／Moonshot／智谱／百度／MiniMax 同期技术档和 Seed 未返实体。仅在可取得本窗第一方可定日索引、同期归档、具名原件或 Seed 缺页时重开受影响项。这些缺口不算零发布，不作候选、Books 或完备性依据。
- **本窗终态保留：Gemini 具体文件。** 02-08 产品公告不等于 PDF 同版公开，后档内页生成戳不足以归本窗。只在取得同一文件 generation 的当窗公开凭证、同期作者版本日志或能限定本窗可见的归档时重开；不重报、不改变既有候选日期。上述终态保留不用于正面证据、Books 或无遗漏断言。
- **范围限制：** 混元继续暂停，非已覆盖；只由用户明确恢复后重开。

## 6. 复核

复核者：本对话主协调者（非本日报作者）。

结论：通过

核原榜三栏 369/55/218、末项 #642；37 个 §3 链接和 §4 确版证据逐项对齐，复用 §5 的三组独立证据并核三段 Books 的实际位置。按[原榜分层与来源停止记录](../_sources/daily-20240210/DISCOVERY.md#日级来源与排除停止)抽核普通排除 #9/#101/#156/#286；定点核 #127 表 5/6 的反向消融及未配平搜索成本、#368 的早工件和论文边界、#494/#546/#569/#632/#638 的受影响内容，不把抽核当成全部附件审计。补核 FAIR 实际显示的日期界与 OpenReview 具名触发；把源档案缺口及 Gemini 文件与正面证据分开。结构校验不代本次语义复核。
