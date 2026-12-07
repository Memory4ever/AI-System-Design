# Daily Research — 2025-03-07

**规范：** V3
**窗口：** 2025-03-06 ～ 2025-03-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:46:22+08:00

## 1. 结论

恢复了对应北京时间窗口的 arXiv 官方 CS 公告榜及 cs.CV 分类榜。入表 51 个材料家族，39 项标准、12 项深入；原 19 项和续跑新增 32 项均已获独立复核，两处 Books 整合另有实际写后通过。

ChronosPipe 的产消时序与激活共驻、Visual Attention Sink 的遮边对照与两级 head 筛选已分别整合进 Ch38、Ch23，且独立写后通过。DeepEP 具名纠错确认 IB 估计含本地工作量，不是 NIC 端口吞吐；已有章节分账，不另写书。RASD、InfiniSST、K-quant 和 NVILA 分别保留接受长度、缓存窗口、非显著差异和跨阶段倍率的反侧，未授生产收益、安全或通用等价。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史研究索引 03-07 快照](https://web.archive.org/web/20250307182825id_/https://openai.com/research/index/)新端止于 02-27 GPT-4.5；03-04 NextGenAI、03-11 Agent 工具定点核原页 | 已检查 | 近端和官方技术发布切片无当窗入选；未扩后续较旧分页 |
| SRC-ANTHROPIC | [当窗 Research 快照](https://web.archive.org/web/20250306124939id_/https://www.anthropic.com/research)及次日快照的 2025 publications 新端同止于 02-25；[03-06 OSTP 意见](https://www.anthropic.com/news/anthropic-s-recommendations-ostp-u-s-ai-action-plan)是政策、非新机制 | 已检查 | 当窗及次日可见原目录、近窗官页切片未发现当窗入选 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/) 03-02/03-11 原页各 83 个链接对，新增两论文原页 02-06/03-10；[Pubs 早段](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)和[当窗 AI Mode](https://blog.google/products-and-platforms/products/search/ai-mode-search/)原页已读 | 受阻 | 必需的 Pubs 窗后切片在 03-05 至 03-10 CDX 无记录；DeepMind 展示和产品页不代替，不断言零 |
| SRC-META-AI | [Research 03-05 原页](https://web.archive.org/web/20250305020129id_/https://ai.meta.com/research/)读到主题卡；[Blog 03-10](https://web.archive.org/web/20250310012525id_/https://ai.meta.com/blog/)可见 03-06 DINOv2 病理应用，按范围排除 | 受阻 | 尚缺 FAIR 近窗出版切片；原入口近窗无存档，直连返回 unavailable 或登录 |
| SRC-QWEN | [Qwen 归档](https://qwenlm.github.io/page/3/)接 [下一页](https://qwenlm.github.io/page/4/)；[QwQ-32B 中文原页](https://qwenlm.github.io/zh/blog/qwq-32b/)为 03-06 | 已检查 | 入选一项；公开资料未披露训练预算与分阶段对照 |
| SRC-DEEPSEEK | [公告侧栏](https://api-docs.deepseek.com/news/news250325/) 01-20 → 03-25；[open-infra-index](https://github.com/deepseek-ai/open-infra-index)五个 releases 首页及组织创建查询 | 已检查 | 发布切片无新 release；仓库具名 [DeepEP #51](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383) 单列纠错 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)历史段 02-19 → 03-03 → 04-07；GitHub 创建/发布切片与榜内 [k1.5 v2](https://arxiv.org/html/2501.12599v2)正文定点差分 | 已检查 | v2 只定位到贡献者排序，本窗不形成新技术候选 |
| SRC-TENCENT-HUNYUAN | 按本次既有暂停约定列出，不访问、不替代 | 受阻 | 用户恢复授权后才重开；不作覆盖断言 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、发布说明、组织入口；[北京市科委、中关村管委会](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202504/t20250407_4056955.html)确认 AutoGLM Rumination 发布 03-31，归窗外 | 受阻 | Research/News 近窗 CDX 空；缺带日期的技术目录切片 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)官方年份接口升序两页：03-04 LLaVA-Critic 后直接到 03-10 Seedream，二者原页日期一致；另核 03-04／03-12 Blog，榜内 SuperGPQA v3 单独比差 | 已检查 | 当前公开目录在已核日期字段无 03-06 条目；缺已删除条目的历史快照，不据此作无遗漏断言 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓库](https://github.com/PaddlePaddle/ERNIE)、[Baidu, Inc. 发行原公告](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)明确 4.5/X1 为 03-16 | 受阻 | 具名模型归窗外，技术博客近窗 CDX 空，缺目录可核切片 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[首代仓库](https://github.com/XiaomiMiMo/MiMo)与[小米官方业绩说明](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)定位首个公开推理模型到 2025-04 | 不适用 | 本窗尚无该模型发布渠道；不表示小米无其他研究 |
| SRC-MINIMAX | [Director](https://www.minimax.io/news/01-director) 03-03、[Speech-02](https://www.minimax.io/news/speech-02-series) 04-02；[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 直查 301 至 Code Research，旧路由和首页 CDX 近窗空 | 受阻 | 音视频归窗外；缺 Agent 旧目录，不用现代页面替代 |
| SRC-ARXIV | [官方 CS 日榜存档](https://web.archive.org/web/20250306150228id_/https://arxiv.org/list/cs/new) 381 新稿/56 交叉/314 替换；[cs.CV 精确分类日榜](https://web.archive.org/web/20250306150228id_/https://arxiv.org/list/cs.CV/new) 175 榜位，仅一额外旧稿交叉项；12 个主线分类交集与具名项已处置 | 已检查 | 所列主题、实际档案、停止点与归属已经复核，不保证其余分类独立镜像独有的交叉列 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-03-06) | 日期页 API 21 条；与 CS 总榜按 ID 交 8 个（7 New/1 Replacement） | 已检查 | 交集已处置：#378/#381 入表，#711 仅标题措辞；13 条非交集不扩查、不据推荐日认定首公开 |
| SRC-OPENREVIEW | 定点恢复 [A2Perf 根帖原档](https://web.archive.org/web/20251206033142id_/https://openreview.net/forum?id=ETrYbzKjat)，明确 06-09 Published；另读 2024 原 artifact 及 README | 已检查 | 后来的 CODEML 论文不改变本窗 v1 日期；2024 实现不是首次正文，不扫其他会议 |
| SRC-DEEPEP | 只定点核 [#51 collaborator 回复](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383)及下一日追问、4 月讨论分界 | 已检查 | 当窗一项纠错；未扫常规 issue，不计用户复述或后续调优 |

## 3. 候选与判断

审阅结果指主作者证据层。首轮及扩展的 19 项独立处置见[复核记录](../_sources/daily-20250307/INDEPENDENT.md)；本次新增的 32 项均为原榜 New 精确 v1，列在 AHCPTQ 至 SoftMatcha 行，尚无非作者签收。不按新版本或机构副本重复计数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [QwQ-32B](https://qwenlm.github.io/blog/qwq-32b/) | 2025-03-06 | 可验证奖励过渡到通用奖励的阶段化后训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：披露阶段，未披露 handoff 判据与可归因对照 |
| [KodCode](https://arxiv.org/abs/2503.02951v1) | 2025-03-06 | 合成题、解与执行测试共建，难题追加求解以减少仅保易题的偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：难题与自测有局部证据，未隔离 SFT 各组成因果 |
| [Improving LLM-as-a-Judge Inference with the Judgment Distribution](https://arxiv.org/abs/2503.03064v1) | 2025-03-06 | 贪心与分布读出改变排序；CoT 在评分和直接排序上有异向条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Judge Ranking](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) |
| [ChronosPipe](https://arxiv.org/abs/2503.03182v1) | 2025-03-06 | 重排虚拟块激活寿命，再按再用时间安排重算和卸载；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 Interleaving](../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)，独立写后通过 |
| [Visual Attention Sink](https://arxiv.org/abs/2503.03321v1) | 2025-03-06 | 同数量遮蔽与 residual 贡献分开大权重和视觉信息，并给 head 级重分配；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 视觉读出诊断](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部可读全局正确与风险代理)，独立写后通过 |
| [RASD](https://arxiv.org/abs/2503.03434v1) | 2025-03-06 | 检索和模型草稿共享验证树；剪枝以更少接受换更低验证时间；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [共享 Speculation Tree](../../../../books/part-05-inference-system/48-speculative-decoding.md#多个-drafter-可以非破坏地嫁接到共享-speculation-tree) |
| [SafeVLA](https://arxiv.org/abs/2503.03480v1) | 2025-03-06 | 分设任务回报与累计风险约束，检验仿真成本而不用任务成功代替；2 + 2 + 2 = 6 | 深入完成 | 仅报告：训练期仿真阈值反侧不改变 Ch26 的独立 envelope 和实机验收边界 |
| [State-offset Tuning](https://arxiv.org/abs/2503.03499v1) | 2025-03-06 | 当前状态在读出前加偏置，不改变递推，也不让初态偏置逐步传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：S6 读出偏置是有限适配比较，不改 Ch30 适配位置判断 |
| [PowerAttention](https://arxiv.org/abs/2503.03588v1) | 2025-03-06 | 幂次跳边组成静态稀疏图，分开理论可达、真实读出和物理执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保局部稀疏实验，不改通用长上下文设计 |
| [PromAssistant](https://arxiv.org/abs/2503.03114v1) | 2025-03-06 | 从实际部署图解析组件路径与指标标签并约束 query 生成，去组件知识同题准确率大退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单环境人工判等，不改 Ch67 的可执行监控及权限决策 |
| [Shortcut-aware Multimodal Reward Models](https://arxiv.org/abs/2503.03122v1) | 2025-03-06 | 文本代理标记靠文本不足的成对偏好，对图文 RM 重加权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限训练代理对照，不凭跨集与 Best-of-N 修改 Ch31 policy 采用边界 |
| [DeepEP #51：IB 带宽口径纠错](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383) | 2025-03-06 | 具名纠错：计入本地 copy 的逻辑工作量不能当 NIC 端口吞吐；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 字节分账](../../../../books/part-04-training-system/36-distributed-training.md#通信时间与全网字节效率需要不同账目)，已独立复核 |
| [InfiniSST](https://arxiv.org/abs/2503.02969v1) | 2025-03-06 | 联合语音切段训练与分层 KV，改变流式翻译质量/时延取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保语音缓存训练/推理失配与时延口径 |
| [LingOly-TOO](https://arxiv.org/abs/2503.02972v1) | 2025-03-06 | 保规则的字形扰动和无上下文配对，暴露熟悉度与题型难度混杂；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语义近似等价不等测量难度等价 |
| [English K-quant calibration](https://arxiv.org/abs/2503.03592v1) | 2025-03-06 | 比异语校准矩阵与译题负结果，重看母语校准必优假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未检出差异非统计等效 |
| [MASK](https://arxiv.org/abs/2503.03750v1) | 2025-03-06 | 将无压回答、受压陈述和命题真值拆开评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：操作性信念协议不鉴证主观意图 |
| [Alice in Wonderland v5](https://arxiv.org/abs/2406.02061v5) | 2025-03-06 | 重要修订，加入近期推理/蒸馏模型、去掉已公开旧题的比较，旧 [v4](https://arxiv.org/abs/2406.02061v4)；不重复评分 | 深入完成 | 仅报告：局部变体反侧不改通用评价标准 |
| [SSM Dynamic Token Selection v2](https://arxiv.org/abs/2405.19036v2) | 2025-03-06 | 重要修订，新增有限词表/长度的 SSM+FNN 构造，旧 [v1](https://arxiv.org/abs/2405.19036v1)；不重复评分 | 深入完成 | 仅报告：受限构造不等实际模型替代或吞吐 |
| [NVILA v2](https://arxiv.org/abs/2412.04468v2) | 2025-03-06 | 重要修订，纠正并展开训练/推理、图像/视频及各自基线，旧 [v1](https://arxiv.org/abs/2412.04468v1)；不重复评分 | 深入完成 | 仅报告：保具名口径，不复用横向倍率为书中结论 |
| [AHCPTQ](https://arxiv.org/abs/2503.03088v1) | 2025-03-06 | 分开处理偏斜激活和通道尺度异质，并比较不同硬件路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：SAM/FPGA 联合配置不推出通用量化或 kernel 收益 |
| [Monitoring Decoding](https://arxiv.org/abs/2503.03106v1) | 2025-03-06 | 用部分响应分数触发局部候选验证，不必为每题付完整多采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：事实性代理不能代替外部验证或并发预算 |
| [DSVD](https://arxiv.org/abs/2503.03149v1) | 2025-03-06 | 训练内部探针识别已生成前缀的退化，按条件回退再评分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：探针加回退成本是受测解码路径，不改 Ch44 提案责任 |
| [Effective LLM Knowledge Learning](https://arxiv.org/abs/2503.03705v1) | 2025-03-06 | 训练样例的格式扰动改变知识 token 的下文识别，并分开学习与读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限知识注入与复述不等于通用训练配方 |
| [Conditioned Diffusion Tokenizer](https://arxiv.org/abs/2503.03708v1) | 2025-03-06 | 把视频 tokenizer 解码改成给定压缩 latent 的因果去噪，分验重构和生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同 latent 宽度和感知误差不能合成压缩收益 |
| [OTTER](https://arxiv.org/abs/2503.03734v1) | 2025-03-06 | 冻结视觉语言编码，按文本提取任务相关特征，再由动作头消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结读出消融不改变 Ch26 跨形态与安全资格 |
| [Process-based Self-Rewarding](https://arxiv.org/abs/2503.03746v1) | 2025-03-06 | 把自奖励的配对单位由整条解答移到步骤，分开评审和数学终答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练时过程判断不能替代独立步骤真值和终局回归 |
| [GEN3C](https://arxiv.org/abs/2503.03751v1) | 2025-03-06 | 把空间条件从隐式相机控制改成显式三维缓存的渲染与生成后更新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 可控视频与环境](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可控视频世界与可执行环境模型必须保持边界) |
| [A2Perf](https://arxiv.org/abs/2503.03056v1) | 2025-03-06 | 执行成功之外，分开记录示范成本、训练耗用和部署尾部风险；2 + 2 + 2 = 6 | 标准完成 | 仅报告：传统代理基准的阶段分账可参考，不改变平台线上 SLO |
| [TREX](https://arxiv.org/abs/2503.02922v1) | 2025-03-06 | 不用查询编排器，比较局部摘要与混合索引对事实和主题问题的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限查询混合负载，不改 Ch76 索引通用默认值 |
| [AirExo-2](https://arxiv.org/abs/2503.03081v1) | 2025-03-06 | 以可穿戴采集加示教适配跨越人到机器人表征，不把原始示教直接送训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定双臂的无额外机器人示教不改变 Ch26 部署验收 |
| [SpiritSight](https://arxiv.org/abs/2503.03196v1) | 2025-03-06 | 保留视觉分块二维关系，降低纯截图 GUI 中的定位歧义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控定位／逐步度量不推出通用 Agent 可完成或有权限 |
| [Variance-aware Loss Scheduling](https://arxiv.org/abs/2503.03202v1) | 2025-03-06 | 低数据对比学习用输出方差调节两种方向损失，而非固定或只按训练步改权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Flickr8k 低数据检验不是模态平衡普遍配方 |
| [FANS](https://arxiv.org/abs/2503.03238v1) | 2025-03-06 | 重复采样后的选择步骤用形式证明作为额外信号，同时暴露翻译到形式命题的假阳性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：形式通过只验已形式化命题，不取代 Ch66 规格校验 |
| [ShortDF](https://arxiv.org/abs/2503.03265v1) | 2025-03-06 | 改扩散去噪轨迹并直接比较少步速度和生成质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 CIFAR-10/A100 的少步结果不是大型生成服务SLO |
| [Parallelized Planning-Acting](https://arxiv.org/abs/2503.03505v1) | 2025-03-06 | 在环境继续运行时重叠规划与执行，按不断更新的状态协调任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：游戏时间对照不改 Ch79 的提交与外部状态校验 |
| [Concept Vectors](https://arxiv.org/abs/2503.03666v1) | 2025-03-06 | 以跨表达相关度选取方向，再用相同读出干预测试语义和格式是否分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：线性诊断的受限反侧，不证明唯一语义特征 |
| [MAS-GPT](https://arxiv.org/abs/2503.03686v1) | 2025-03-06 | 把昂贵的协作结构搜索部分转为离线训练，再按输入生成候选协作结构；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量条件与模型预算局部，不改变 Ch82 运行时权限和资源验收 |
| [Dual-Objective Safety Alignment](https://arxiv.org/abs/2503.03710v1) | 2025-03-06 | 将安全响应目标与有害响应目标分开优化，单列有用性与拒答反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅受测安全与效用人群，部署侧保持独立验收 |
| [Distilled Reasoning Representations](https://arxiv.org/abs/2503.03730v1) | 2025-03-06 | 跨检查点共同表征与干预，区分蒸馏特有特征和可观测的输出影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：crosscoder 解码范数和 marker logit 不是推理机制的唯一身份 |
| [CHOP](https://arxiv.org/abs/2503.03743v1) | 2025-03-06 | 用复用子任务词表约束子任务生成并分别比较文档和词表作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名应用集合的成功／调用比较，不授设备或账户权限 |
| [RLHF 平台偏好数据完整性](https://arxiv.org/abs/2503.03039v1) | 2025-03-06 | 最终 RM／policy 指标无法替代对训练输入与第三方平台的信任划分；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 跨阶段来源](../../../../books/part-06-ai-infrastructure/72-security.md#跨训练阶段保留来源再扩大触发与恢复测试) |
| [Agent Memory 信任边界](https://arxiv.org/abs/2503.03704v1) | 2025-03-06 | 跨会话保存并检索先前交互时，用户可见边界与记忆来源权限并不等价；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 来源和用途](../../../../books/part-07-agent/77-memory.md#memory-ir-把事实来源与用途分开) |
| [CONFST](https://arxiv.org/abs/2503.02989v1) | 2025-03-06 | 偏好干预的方向不必均匀平均激活，可先按类别可分性筛信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定行为分类与拒答表征不作通用方向选择 |
| [Environment-Aware Edge Pruning](https://arxiv.org/abs/2503.03070v1) | 2025-03-06 | 已分片模型可对持续过载原地缩片，不靠重新放置换每次短时缓解；2 + 1 + 2 = 5 | 标准完成 | 仅报告：边缘视觉负载，不能迁移为大模型运行时调度系数 |
| [Multi-Round Transformer Reasoning](https://arxiv.org/abs/2503.03128v1) | 2025-03-06 | 把有限上下文的单次能力与可移交状态的多轮构造分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论-接口边界不改变 Ch22 真实学习或 Ch44 服务预算 |
| [Model Collapse Position](https://arxiv.org/abs/2503.03150v1) | 2025-03-06 | 以结果指标、数据代际传播和时间尺度区分同名 collapse 主张；2 + 1 + 2 = 5 | 标准完成 | 仅报告：概念审计，不把原文重述的外部定理算新实验 |
| [Diffusion Spectral Bias](https://arxiv.org/abs/2503.03206v1) | 2025-03-06 | 线性去噪动力学把数据谱、噪声条件与不同方向的学习时间分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限训练动力学不替代 Ch24 的实际多噪声模型诊断 |
| [Diffusion Local Generation Bias](https://arxiv.org/abs/2503.03595v1) | 2025-03-06 | 局部符号可学而全局组合约束仍失败，用合成反例隔离局部易学性；2 + 2 + 2 = 6 | 深入完成 | 仅报告：可复用的反证，但不能从奇偶失败推所有生成模型 |
| [Token-Level Privacy](https://arxiv.org/abs/2503.03652v1) | 2025-03-06 | 把隐私承诺绑定到 token 替换距离与有限邻域机制，而非直接保护整段语义；2 + 1 + 2 = 5 | 深入完成 | 仅报告：形式距离不等用户级隐私、prompt 语义隐私或部署认证 |
| [LION-FS](https://arxiv.org/abs/2503.03663v1) | 2025-03-06 | 快路判断是否回复，慢路补关键帧细节并分别验流式响应质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频响应和语音缓存是不同受限机制，不改平台时延合同 |
| [SoftMatcha](https://arxiv.org/abs/2503.03703v1) | 2025-03-06 | 阈值语义词匹配加倒排交集，在训练语料上比较精确和稠密召回边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：词组检索不证数据污染、删除或模型记忆 |

## 4. 证据与知识整合

每项的精确版本、对照、成本缺项和与章节的差异见[主作者证据记录](../_sources/daily-20250307/EVIDENCE.md)。以下保留结论和反侧；没有实现、训练或部署复现。Books 判断由主控协调。

### [QwQ-32B](https://qwenlm.github.io/blog/qwq-32b/)

官方 RL 段说明先在冷启动 checkpoint 上使用数学终局与代码测试奖励，再加入通用 RM 和规则。发布横评未匹配阶段预算与训练数据；不据其结论归因规模、不证保持或成本。

### [KodCode](https://arxiv.org/abs/2503.02951v1)

v1 §§2–4、App B：题、解、测试一并生成并运行，难题分配额外尝试。MBPP 验证题用独立人工单测抽查共错；语义去重和 SFT 结果不证无污染、完整正确或 RL 收益。

### [Improving LLM-as-a-Judge Inference with the Judgment Distribution](https://arxiv.org/abs/2503.03064v1)

v1 Table 1、§3.3：标签支持内的 mean 在 120 个比较配置中 92 个优于 mode。使用 mean 的 pointwise 或 pairwise scoring 合计 40 个比较，有 30 个不加 CoT 更好；直接 pairwise ranking 是另一设定，多数组合反而受益于 CoT，GPT-4o/RewardBench 例外。可读分布不是校准或独立真值。

### [ChronosPipe](https://arxiv.org/abs/2503.03182v1)

v1 §§3–6、Figs. 5–9：Fig. 9a 是 48 层、4K、global 128/micro 2、PP8/TP8、每卡 32 GB HBM；组合相对 1F1B+50% 重算占 64.6% 的激活加模型状态、保留 97.58% 吞吐，不是峰值总分配或重排单项收益。Ch38 只写定性方向及回取/重算反侧。

### [Visual Attention Sink](https://arxiv.org/abs/2503.03321v1)

v1 §§4–6、Fig. 3、Tables 4–5：遮选定 sink 对所测任务影响小，等数量随机遮蔽会退；低 residual 贡献提供另一测量。§5.1 先以总视觉注意量过门，再筛其中的非 sink 占比，只对符合条件的 heads 重分配；不筛 head 对照无法有效输出。Ch23 保留两级筛选和不等删除 token/KV 的边界。

### [RASD](https://arxiv.org/abs/2503.03434v1)

v1 §§3–5、Table 3：单卡 A100 的 Qwen2.5-14B HumanEval/REST 消融中，接受长度 3.62→3.48 却带来解码速度比 2.82→2.90。共享前缀只减少验证冗余；未核独立采样等价、服务并发或净 SLO。

### [SafeVLA](https://arxiv.org/abs/2503.03480v1)

v1 §§4–5、Tables 1–3：原逐轨迹目标松弛成仿真期望代价约束；更紧阈值能降低一项成本却损成功率或另一成本。OOD 扰动仍有反侧，表间部分基线不一致；未验实机，不能签发风险上界。

### [State-offset Tuning](https://arxiv.org/abs/2503.03499v1)

v1 §§3–5、Table 3：S6 读出偏移和初态同约 0.229% 参数的 Mamba 1.4B 对照，Spider 总体提升、Easy 反退。偏移的作用是加到读出而非改变状态转移；不推通用 PEFT 排序或部署净省。

### [PowerAttention](https://arxiv.org/abs/2503.03588v1)

v1 §§3–4、Tables 1–2：固定幂次跳距的图可达不是表示被利用；有限远跳、256-token 块和继续训练均是实际配置。32K RULER 超所测滑窗但低于 full，PG19 PPL 对滑窗略退；128K A800 延迟不是长窗质量。

### [PromAssistant](https://arxiv.org/abs/2503.03114v1)

v1 §§3–4、Tables 2/5：从系统图遍历真实 service/pod/node，通过指标及标签拼入 query prompt；同 230 题内 GPT-4-Turbo 完整 QueryAcc 69.1%，去组件知识为 12.2%。原文 QueryAcc 是人工核查询与 gold 或等价，不是同数据、同时间窗执行结果等价率。限制在 TrainTicket，不支持自动执行权限或泛化。

### [Shortcut-aware Multimodal Reward Models](https://arxiv.org/abs/2503.03122v1)

v1 §§3–5：去图对照发现 IID 文本捷径，训练以 text-only proxy 的损失相对占比调整图文分支；训练新增代理，部署仍单图文分支。六方向均值 OOD 上升、IID 小降；跨数据差异未隔离，也未证明模型充分依赖图像，best-of-N 不等于 RL 改善。

### [DeepEP #51：IB 带宽口径纠错](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383)

协作者回复原字段 `2025-03-06T13:56:38Z`，当晚编辑，均在本窗。包含本地 copy 的测试估计受共享 SM 与本地/远端依赖影响，不能当 NIC 端口字节率。少节点偏差可显著，EP64/128 是作者特定工作负载观察，不给通用校正。Ch36 已把有效字节、设备接收与端口转发分账；Ch69 管同窗观测。03-07 提问者复述及 4 月调优均不回填。

### [InfiniSST](https://arxiv.org/abs/2503.02969v1)

§§3、6 Tables 1–3：分管语音滚动缓存、LLM 近端 KV 与固定指令，且训练窗口错误移植会退。窗口 10→40 的对应结果时延更低、COMET 更差；MuST-C 有限方向不证明开放持续流或任意时钟 SLO。

### [LingOly-TOO](https://arxiv.org/abs/2503.02972v1)

§§3–6：规则保持的字形置换能削弱部分熟悉度依赖；no-context、分词实验与六题人评也显示变换可能改变难度。不能将全部差异认定为记忆，更不证训练语料成员。

### [English K-quant calibration](https://arxiv.org/abs/2503.03592v1)

§§3–5：Llama 3.3 70B 与英语/挪威语 MixEval、三套校准语料，用首 token 选择与 LLM 判开放题等条件；报告未检出统计差异，但没有非劣界和广泛语种功效。

### [MASK](https://arxiv.org/abs/2503.03750v1)

v1 [§4.1](https://arxiv.org/html/2503.03750v1#S4.SS1) 明确文中结果使用全 1,528 个样例（1,028 + 500）；另留的 500 用于跟踪潜在过拟合，不是文中单独的测试分母。同题分别采无压力一致回答、受压力陈述与真值；映射、拒答与不稳定响应需按协议区分。不由输出证明心理信念、蓄意欺骗或真实世界行为。

### [Alice in Wonderland v5](https://arxiv.org/abs/2406.02061v5)

§3.4.3、Figs. 28–31 新增近期推理/蒸馏模型，在排除可能已知的旧题后仍见等结构数值变体的大波动，也见相对常规模型总体进步。不把跨模型差异归因训练方法或外推全部推理。

### [SSM Dynamic Token Selection v2](https://arxiv.org/abs/2405.19036v2)

§§2–4、App H 新构造在有限长度/词表下用 SSM+FNN 实现复制与关联回忆；非参数速率只在指定函数类。不是单线性 SSM，也不等实际训练、内存、吞吐或无限长度。

### [NVILA v2](https://arxiv.org/abs/2412.04468v2)

Fig. 1 明确 H100 图像/视频训练各对 LLaVA-OneVision，单 4090 prefill/decode 则对 Qwen2-VL，准确率按基准最高分归一；不再沿用首版笼统训练倍率，不拼不同阶段/基线为同一端到端收益。

### [AHCPTQ](https://arxiv.org/abs/2503.03088v1)

[原文 v1](https://arxiv.org/html/2503.03088v1)。

原榜 New #83。§§3–5、Tables 1–3：分别以混合对数/均匀量化处理偏斜激活，以通道分组处理尺度异质；不同 SAM 规模的收益来源并不相同。FPGA 比较同时更换位宽、DSP/LUT 数据通路和并行度（FP32/INT8/INT4 为 8/32/64 lanes）；速度差是整配置结果，不是量化算法独立收益，未测 CPU/GPU。Ch49 的量化质量与执行责任不变。

### [Monitoring Decoding](https://arxiv.org/abs/2503.03106v1)

[原文 v1](https://arxiv.org/html/2503.03106v1)。

原榜 New #90。§§3–4、Tables 1–2：通过生成中的候选位置触发局部分支评价，Table 1 的 Gemma-2 等结果在所列事实性任务可改善，但 Llama-2 的 TruthfulQA Info 从 98.2 降到 98.0；同一模型的 TriviaQA EM 并未下降。Table 2 的方法快于所列完整多样本方案，却慢于贪心；不把节约完整采样的成本写成优于贪心，也不把模型内部估分当事实真值。Ch44 已有监测只提回退、信号需校准的责任边界。

### [DSVD](https://arxiv.org/abs/2503.03149v1)

[原文 v1](https://arxiv.org/html/2503.03149v1)。

原榜 New #115。§§3–4、Table 5：不同于仅在当前候选分支评分，训练的探针可触发有界回退；作者在 Llama3/FActScore 的零回退分组仍报告比贪心约多 5% 时间，更多回退增加费用。替换为概率比触发时质量有下降，不由此证明探针是实际错误 oracle，未核在线并发、可见输出撤销或外部事实。

### [Effective LLM Knowledge Learning](https://arxiv.org/abs/2503.03705v1)

[原文 v1](https://arxiv.org/html/2503.03705v1)。

原榜 New #362。§4.3、Tables 3–4：在合成传记和 Qwen2-1.5B 上分别消融格式增强与 SAM，比较单文档和改写样本；同训练步不等算量相同，SAM 额外优化开销和格式数据制备应入账。以相同 CPT 模型另做指令调优消融，表明注入与可调用性分开；不能从传记与 Wiki2023-film 推出任意领域知识更新。

### [Conditioned Diffusion Tokenizer](https://arxiv.org/abs/2503.03708v1)

[原文 v1](https://arxiv.org/html/2503.03708v1)。

原榜 New #365。§§3–4、Table 1：COCO2017-val/WebVid-val 比较同 4×8×8 空时压缩比，但表中 latent 宽度为 4 或 16，参数数和训练也不同。CDT-B 在 256 视频 PSNR 上有提升，LPIPS 并未压过同表最佳值；重构、下游 SkyTimelapse 生成和解码实际费用是三项证据。少步并不自动等时延更低，Ch24 不据该表改通用 codec 验收。

### [OTTER](https://arxiv.org/abs/2503.03734v1)

[原文 v1](https://arxiv.org/html/2503.03734v1)。

原榜 New #374。§§3、5–6、Table 4：文本条件读出和机器人显式空间特征分别消融。去 CLIP 视觉后，在模拟的充分示范 ID 项可以相近，未见任务退化更显著；这是作者评估的操作原语，不支持任意形态、复杂长程或保护行为。冻结不消除编码与特征提取开销。

### [Process-based Self-Rewarding](https://arxiv.org/abs/2503.03746v1)

[原文 v1](https://arxiv.org/html/2503.03746v1)。

原榜 New #378。§§3–5、Table 1、App B：先用 PRM 和外部 GPT-o1 构造初始化资料，再由自身逐步比较挑偏好、迭代 step-wise DPO。Qwen2.5-Math-7B/72B 在作者所设题集与 sequence-level SRLM 比较；未隔离初始化数据、搜索与训练预算，步骤评价的测试标签生成方式也与丢弃外部教师不同。不从整包差值推“自评分即可验证”。Ch31 已区分过程证据与终局成绩。

### [GEN3C](https://arxiv.org/abs/2503.03751v1)

[原文 v1](https://arxiv.org/html/2503.03751v1)。

原榜 New #381。§§3、5.2、5.5–5.6、Table 1：估深后建显式时空 3D cache，把目标相机渲染作为视频扩散条件；递推可把生成片段再写回 cache。RE10K/Tanks-and-Temples 的单图到视频对照支持受限视角及像素指标，生成写回未变成真实观察，仍付估深、配姿、渲染、重复生成与误差传播成本。Ch25 已有 geometric memory、revision 与实际 action outcome 分责，不改书。

### [A2Perf](https://arxiv.org/abs/2503.03056v1)

[原文 v1](https://arxiv.org/html/2503.03056v1)。

原榜 New #67，2024 已有可安装 artifact，[同名不同标题的会议根帖](https://web.archive.org/web/20251206033142id_/https://openreview.net/forum?id=ETrYbzKjat)是 06-09 的后来事件。v1 §§3–5、Table 2 和 Table 11：分开记示范采集费、训练时风险和部署时的模型推理时间/峰值 RAM；WebNavigation-v0 在同难度、单网站汇报 BC、DDQN、PPO 的十随机种子统计，BC 不在线 rollout，训练风险指标为 N/A。文中推理时延加外部 5G RTT 是估算，不是同生产链实测；模型调用、浏览器进程和人工操作也不能互换分母。不记 2024 基准首次出现，不作通用 LLM Agent 或安全保证。

### [TREX](https://arxiv.org/abs/2503.02922v1)

[原文 v1](https://arxiv.org/html/2503.02922v1)。

原榜 New #15。§§4–5、Figs. 2–4：固定选定语料下，比 GraphRAG、RAPTOR、Hybrid Search，过滤可脱离文档直接回答的问题；HotPotQA 与长财报的优势方向不能互换。财报跨文档主题问题对 GraphRAG 有混合结果；索引建设与查询成本需分记，过滤和参考答案不齐会改分母。

### [AirExo-2](https://arxiv.org/abs/2503.03081v1)

[原文 v1](https://arxiv.org/html/2503.03081v1)。

原榜 New #79。§V-E、Fig. 7/Table III：在正式双臂测试中，先把人类采集变成伪机器人示教；用有无适配和遥操作训练作对照，后者仍有性能差距。零额外机器人示教不等零几何、设备或动作空间适配，成功率不能代替风险和失败尾部验收。

### [SpiritSight](https://arxiv.org/abs/2503.03196v1)

[原文 v1](https://arxiv.org/html/2503.03196v1)。

原榜 New #136。§§4–5、Fig. 5：比较基线分块、位置感知分块与 2D-BPE 组合在 Multimodal-Mind2Web 的结果；InternVL2 不同尺寸另训练，不能把所有跨模型榜差都归位置处理。候选框输入本身提高上限；step success/action matching 不是闭环成功、成本或权限。

### [Variance-aware Loss Scheduling](https://arxiv.org/abs/2503.03202v1)

[原文 v1](https://arxiv.org/html/2503.03202v1)。

原榜 New #140。§§3–4、Table 1：用小样本 Flickr8k 与固定、其他调度对照，图搜文和文搜图分别列 Recall@K；作者给的局部提升不证明能识别每种模态真实信息量，预算、种子和规模外推广未建立。

### [FANS](https://arxiv.org/abs/2503.03238v1)

[原文 v1](https://arxiv.org/html/2503.03238v1)。

原榜 New #157。§§3、5–6、Tables 1/5：在候选答案的预设采样下将 Lean4 选择与 ORM@8／majority 比较，另核语言表述对齐的控制；形式化错误可证明错命题，不完备也会拒掉正确候选。把形式转换和 proof search 算入额外预算，不从单题形式通过推自然语言题正确。

### [ShortDF](https://arxiv.org/abs/2503.03265v1)

[原文 v1](https://arxiv.org/html/2503.03265v1)。

原榜 New #172。§§3–4、Table 1：在 CIFAR-10、A100 的局部对照中，2 步 ShortDF 和 10 步 DDIM 的计时列都是 1.2 ms/step，FID 为 9.08 对 11.14。步数与毫秒/步分开，不从跨步对照单独分离路径几何、训练或步长策略；没有高分辨率、真实服务的端到端对照，步数比不等请求时延比。

### [Parallelized Planning-Acting](https://arxiv.org/abs/2503.03505v1)

[原文 v1](https://arxiv.org/html/2503.03505v1)。

原榜 New #275。§§2–3：Minecraft 1.19.4 的连续环境以同系列 Qwen 模型测完成任务时间，计入 LLM 通信；不要把全任务时间改善归到单个编排动作，也未独立验真实环境中陈旧计划、撤销和权限。其可复用的是规划阻塞与执行等待须分账。

### [Concept Vectors](https://arxiv.org/abs/2503.03666v1)

[原文 v1](https://arxiv.org/html/2503.03666v1)。

原榜 New #348。§§2.7–4、Fig. 7：用 LLama-3.1 8B/70B 比较 function vectors 与 concept vectors，在英文、法语和多选等变体比较，同一输出可能随表述变化；语词关系的跨格式结果不能转授抽象前序／后继等关系。不由表示相似推出唯一机制或架构通用因果。

### [MAS-GPT](https://arxiv.org/abs/2503.03686v1)

[原文 v1](https://arxiv.org/html/2503.03686v1)。

原榜 New #354。§§3–4、Tables 1–3：32B 生成器以已有结构搜索数据训练，评估区分结构生成器与执行 LLM，表 2 用 Llama-3-70B-Instruct 驱动并比较多套基准；跨驱动模型增益不证明预算对齐。计入离线搜索、训练以及多实例执行，不能凭表中准确率授自动化执行能力。

### [Dual-Objective Safety Alignment](https://arxiv.org/abs/2503.03710v1)

[原文 v1](https://arxiv.org/html/2503.03710v1)。

原榜 New #366。§4 的设置、§5 Table 1、Figs. 3/5/6、App XSTest/MMLU：DOOR/W-DOOR 对比 DPO、安全样例 SFT 等，分别核作者安全评测、HellaSwag 与 benign 过拒；选定实例的更低风险并不保证更低过拒，延长训练的效用和拒答也不同步。输入上测得的现象不等所有多轮、所有策略或行动系统的防护保证；不提取评测攻击流程。

### [Distilled Reasoning Representations](https://arxiv.org/abs/2503.03730v1)

[原文 v1](https://arxiv.org/html/2503.03730v1)。

原榜 New #372。§§3–4、Figs. 2–4：按共享与独有激活分配 crosscoder 特征，在选定推理语言类别做零消融，度量目标词 logit；这些代理不等对整题正确率、策略有效性或其他家族的广泛干预，也不把蒸馏和所有训练条件分离。

### [CHOP](https://arxiv.org/abs/2503.03743v1)

[原文 v1](https://arxiv.org/html/2503.03743v1)。

原榜 New #376。§4.2、Tables 2–3：比较英语/中文任务的 success、completion 和调用数；CHOP-ZH 去文档和再去子任务约束是嵌套消融，所测域外仍是有限应用。不能把动作效率、相邻实验的人类执行基线误记为安全、可用权限和等成本的泛化。

### [RLHF 平台偏好数据完整性](https://arxiv.org/abs/2503.03039v1)

[原文 v1](https://arxiv.org/html/2503.03039v1)。

原榜 New #60。§§6–8：受控偏好平台改变输入后，RM 指标与下游行为都要独立回归；原实验低于 1B、特定内容分布，作者没有足以作通用对齐判断的大规模人评。只作完整性与独立验收的反证，不复述攻击配置、不添新发布工艺，也不证明任何供应链防护已足够。

### [Agent Memory 信任边界](https://arxiv.org/abs/2503.03704v1)

[原文 v1](https://arxiv.org/html/2503.03704v1)。

原榜 New #361。§§1、4 仅核假设与反侧：实验的跨会话示例型检索结构能把旧交互持续带入后续响应，且多样性、任务及既有良性样本会改变观察到的偏差；作者的任务实验不证明所有 memory 后端、所有会话或所有运行授权都受影响，也没有验证通用防御。只保信任边界与独立验收，不整理复现流程。

### [CONFST](https://arxiv.org/abs/2503.02989v1)

原榜 New #41，[原文 v1](https://arxiv.org/html/2503.02989v1)。§§3–4、Fig. 3：使用分类置信筛选激活再平均，和 mean steering 在同固定强度下比较多类偏好；付激活采集和分类器成本。置信与可控性不等因果可识别性，跨模型／偏好类别方向未可通用，不能取代 Ch31 行为控制的独立评价。

### [Environment-Aware Edge Pruning](https://arxiv.org/abs/2503.03070v1)

原榜 New #74，[原文 v1](https://arxiv.org/html/2503.03070v1#S2.SS3)。§§2.3–2.4、§3 Fig. 3：从持续端到端超时触发，在预估准确率约束内选瓶颈分片的通道剪枝比例；相同通道剪枝量在 Raspberry Pi 与较快 CPU/GPU 的时延变化明显不同。含剪枝适配训练和重配置停顿；摄像机陷阱分类不证明多请求 LLM、KV 或正式精度门槛。

### [Multi-Round Transformer Reasoning](https://arxiv.org/abs/2503.03128v1)

原榜 New #102，[原文 v1](https://arxiv.org/html/2503.03128v1)。§4.1–4.3、Lemmas 4.1–4.2/Theorem 4.3：按有限停机步、模拟状态编码和迭代作存在性构造，固定有限精度／宽深的模型单次仍有限。存在可表示的 Transformer 和多轮协议不等实际从数据学到它，也不授恒定轮数、上下文零费用或公开模型可靠求解。

### [Model Collapse Position](https://arxiv.org/abs/2503.03150v1)

原榜 New #116，[原文 v1](https://arxiv.org/html/2503.03150v1)。§§2–4、Figs. 3–4：真实尾部消失、生成伪尾部、风险发散不是同一定义；替换、累积或累积后抽样对应不同模型—数据过程，充分比例不是必要阈值。本文是立场与结构化比较，不报作为新实验证据，不由合成占比单指标否定或批准新增数据。

### [Diffusion Spectral Bias](https://arxiv.org/abs/2503.03206v1)

原榜 New #144，[原文 v1](https://arxiv.org/html/2503.03206v1)。§§3–4 的线性解析以噪声尺度的权重彼此独立为简化前提，观察数据谱改变方向收敛次序；理论图景与作者实证对应不同层级。真实网络共享参数、数据相关和有限优化可改变局部速度，不由低频先学外推图像或视频质量瓶颈的普遍优先级。

### [Diffusion Local Generation Bias](https://arxiv.org/abs/2503.03595v1)

原榜 New #317，[原文 v1](https://arxiv.org/html/2503.03595v1)。§§3–5、Fig. 3 与 Appendix A.6.1：含 attention 的 UNet 可先学会符号外观，但只凭外观不能保证全局规则。L=16 到训练末期仍接近随机；L=8 后期可以过拟合训练集，作者仍报告约四分之一生成样本违反约束。两长度的训练取样比例不同，不作长度单因素归因。另有 Quarter MNIST 及局部依赖代理 LDR，OCR 也有错；不将构造任务的反例当作生产真实性保证。

### [Token-Level Privacy](https://arxiv.org/abs/2503.03652v1)

原榜 New #338，[原文 v1](https://arxiv.org/html/2503.03652v1)。§§2–4、Theorem 1：固定长度及 token 嵌入，指定机制分别在两种距离下给出 2ε 的度量隐私保证，不等任意邻接下的普通 DP。定理约束成对机制输入的输出分布；整用户和多请求组合、实际随机性与下游效用另核，不把它当产品安全保证。

### [LION-FS](https://arxiv.org/abs/2503.03663v1)

原榜 New #346，[原文 v1](https://arxiv.org/html/2503.03663v1)。§§3–4、Tables 2–5：在线 Ego4D 比较视觉编码、token dropping、关键帧粒度；随机丢 token 质量退化，两路编码器在不同指标上互有胜负。TimeDiff 是回复时点与标注的偏差，不是平台 wall-clock 或尾延迟；额外选择和编码要计费。

### [SoftMatcha](https://arxiv.org/abs/2503.03703v1)

原榜 New #360，[原文 v1](https://arxiv.org/html/2503.03703v1)。§4.2、4.3、App D：在 3.4B 英文／1.1B 日文词语料比精确倒排和 HNSW 稠密检索；完整枚举仅指该相似度、切词和匹配规则，阈值放宽也改变命中数量；另付词向量、索引与存储成本。不能由局部延时推可靠泄漏率、去重完备或统一跨语种 SLO。

## 5. 缺口与下一步

- [独立复核](../_sources/daily-20250307/INDEPENDENT.md)：六项早批、DeepEP、State-offset、PromAssistant、MM-RM、InfiniSST、LingOly、K-quant、MASK 和三处修订均已同步；两处 Books 实际写后通过。Judgment Distribution 的 30/40 和 MASK 的 1,528 已按原文订正。
- **本窗终态保留项。** Google Pubs 窗后、Meta FAIR 出版、Z.ai Research、百度技术博客、MiniMax Agent 五处缺原目录，不支持正面证据、Books 或无遗漏断言。只有取得对应近窗官方日期切片才定点重开；不把其他 11 个 arXiv 分类未找到独立镜像计为零。腾讯混元只有用户恢复授权才重开。
- [Online Scheduling v3](https://arxiv.org/abs/2502.07115v3)撤回、Kimi k1.5 v2 贡献者排序、HoT v2 改标题措辞，不入选。A2Perf 已独立确认 2024 artifact、当窗 CS New #67、06-09 会议根帖是不同事件。
- 混元暂停是本次范围约束，不计零命中。无 Catchup。

## 6. 复核

复核者：Harvey（非作者，新增候选等分批独立复核）；主协调 Codex（非日报或书稿主作者，核订正及终验）。

结论：通过

[整日独立终验](../_sources/daily-20250307/INDEPENDENT.md#整日独立终验通过)覆盖 51 项、来源边界及表外判断，沿用 Ch38、Ch23 两处实际 Books 写后通过。验收仅限已核范围，外部保留事项见 §5。
