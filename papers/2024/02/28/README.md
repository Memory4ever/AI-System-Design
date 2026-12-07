# Daily Research — 2024-02-28

**规范：** V3
**窗口：** 2024-02-27 ～ 2024-02-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:51:04+08:00

## 1. 结论

作者审阅并投影 46 个家族：33 个技术首版、12 个重要修订（含一个新 arXiv ID 的同家族后稿）、1 个公开工程纠错。大规模训练要分每步效率与跨故障持续取得进展；投机推理要分草稿选择、目标验证和队列驻留。CEPE 的长窗吞吐不是历史读取免费的证据；PLoRA 的单阶段秩和累计秩也不同。两条修订分别纠正 RLOO 的样本排除索引，以及敏感函数定理的宽度适用域。Ch28 实写块谱条件一段，Ch30 的 fold/reset 与 Ch33 的同题 LOO 属已有覆盖；日级复核由非作者完成。历史源缺口见 §5，不从目录空白推本窗无文。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,444 个可解析时间、窗内 0；Research [左](https://web.archive.org/web/20240224095556id_/https://openai.com/research/)与[右](https://web.archive.org/web/20240229042639id_/https://openai.com/research/)、Blog [左](https://web.archive.org/web/20240226050408id_/https://openai.com/blog/)与[右](https://web.archive.org/web/20240229042813id_/https://openai.com/blog/)各自的 21 条路径集合不变 | 已检查 | 仅限 feed 与两个历史入口可见切片，不断言窗内其他内容为零 |
| SRC-ANTHROPIC | [News 窗后 02-29](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news) 64 条子路径；官方 [2 月选举文章](https://www.anthropic.com/news/preparing-for-global-elections-in-2024)标 02-16；Research 同路径 UTC 02-24～03-01 CDX 无 200 | 受阻 | 足以排具名旧文，不是同期 Research/News 全目录 |
| SRC-GOOGLE-AI | [DeepMind Publications p6](https://deepmind.google/research/publications/page/6/)实际跨过 02-27、02-26 到 02-25；[Google Research 二月 Blog](https://research.google/blog/2024/02/)最晚 02-22。Genie 在 02-26 原榜、Set Learning 2023 已有同版，不移动 | 受阻 | 完整同期目录未恢复；日期级机构卡不代替同期正文，见[定点处置](../_sources/daily-20240228/DISCOVERY.md#date-holds) |
| SRC-META-AI | Research、Blog 原路径 CDX UTC 02-24～03-01 无 200；现 Publications 只返不可用提示；[MCAS 说明页](https://ai.meta.com/datasets/mcas-dataset/)标 02-27，实读数据配置和下载入口 | 受阻 | 不是模型机制或实测增量，不能把说明页日期当新数据版本；缺同期研究目录 |
| SRC-QWEN | [团队博客 RSS](https://qwenlm.github.io/blog/index.xml) 44 个时间，实际左右最近条目分别 02-04、03-28，窗内 0 | 已检查 | 只覆盖官方 blog，用户 issue 不等模型发布 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/news/)与[更新归档](https://api-docs.deepseek.com/updates/)未到本窗，CDX 旧首页无 200；具名 Coder、LLM、MoE 默认分支在本次 UTC 窗均空数组 | 受阻 | 无该时段完整官方研究目录；不由代码查询推机构零发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)现站 26 个日期，最早 2024-05-29；[旧域根窗后 02-28](https://web.archive.org/web/20240228152842id_/https://www.moonshot.cn/) 1,369 bytes，实取主站基础壳无研究条目 | 受阻 | 缺同期 Kimi 长上下文目录或具名原件 |
| SRC-TENCENT-HUNYUAN | 暂停，未访问页面/仓库或不可拆分材料 | 受阻 | 仅用户明确恢复才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)旧路径 CDX 无 200；默认分支具名变更触发 [ChatGLM3 #885](https://github.com/zai-org/ChatGLM3/pull/885)，以公开合并与代码差为证 | 受阻 | 仅支持具体纠错；缺完整同期研究列表 |
| SRC-BYTEDANCE-SEED | [官方年度接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)论文/博客各 0→20→40 到终页、实返 0/2，声明 52/43；具名 MegaScale 以原榜去重 | 受阻 | 实体/计数不符，不作为整源零命中 |
| SRC-BAIDU-ERNIE | [旧文心一言窗内原页](https://web.archive.org/web/20240227064958id_/https://yiyan.baidu.com/)实取 899 bytes、无研究链接；PaddlePaddle/ERNIE 本窗默认分支查询实返空数组 | 受阻 | 缺同期技术报告/研究目录 |
| SRC-XIAOMI-MIMO | [MiMo 官方](https://mimo.xiaomi.com/)属于后来发布线；小米 [2025 Q1 发行人公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记 2025 年 4 月首开 MiMo 推理模型 | 不适用 | 限于该指定项目，不外推整个小米历史 |
| SRC-MINIMAX | [官方英文 Blog](https://www.minimax.io/blog)的 `time` 18 项最早 2025-10-27，中文站重定向到 [minimax.cn](https://www.minimax.cn/blog)最早可见 2025-01-15；旧 API 原路径 CDX 02-24～03-01 无 200 | 受阻 | 缺带日期的 ABAB 发布/论文或历史目录 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20240227052942id_/https://arxiv.org/list/cs/new)明确 02-27 公告，头尾均 1–1206；611 New、76 Cross、519 Replace。按注册表主题命中读题摘；具名 Replace 对精确旧/新稿，两个 Cross 另核 v1 日期上下界 | 已检查 | [筛选、原件和停止点](../_sources/daily-20240228/DISCOVERY.md#screen-more)，不声称整个 CS 排名均逐项审阅 |
| SRC-USENIX | [MegaScale NSDI’24 论文页](https://www.usenix.org/conference/nsdi24/presentation/jiang-ziheng)同一作者/技术报告的后来正式发表，只定点核身份，不替代 arXiv v1 机制与日期 | 已检查 | 不扩扫会议论文 |
| SRC-OPENREVIEW | 只取 DeepMind 具名 [pairwise density 稿](https://openreview.net/forum?id=YH3oERVYjF)、[generative classifiers 稿](https://openreview.net/forum?id=rmg0qMKYRQ)，论坛均到验证拦截停止 | 受阻 | 不重试或绕过，等待精确公开日期/版本；会议版或现卡片不补窗 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PCA-Bench 后稿](https://arxiv.org/html/2402.15527v1) | 2024-02-27 | 重要修订：拆开三层错误并新实测自动判分与人评一致性；同家族，不重复评分 | 深入完成 | 仅报告：新对照限于样本，既有三层框架不是本窗首发，不批准实际决策 |
| [MegaScale v1](https://arxiv.org/html/2402.15627v1) | 2024-02-27 | 训练系统的组合 MFU 与大规模持续运行的故障处理需分证；3+3+2=8 | 深入完成 | 仅报告：Ch36 同步放大和恢复、Ch35 持久提交仍为主线，厂商组合不重写固定生产阈值 |
| [Minions v1](https://arxiv.org/html/2402.15678v1) | 2024-02-27 | 投票选择单条草稿、调整验证长度，并用待验池控制生产侧驻留；2+2+3=7 | 深入完成 | 仅报告：未证明组合 proposal 的随机采样分布；不开新验证合同 |
| [Sparse MeZO v1](https://arxiv.org/html/2402.15751v1) | 2024-02-27 | 基于权重的扰动 mask 不能仅凭 RNG seed 复现，运行时需另处理重构；2+2+2=6 | 标准完成 | 仅报告：保留一次 forward-only 的估计器与具体 mask/执行成本分账 |
| [HD-Eval v1](https://arxiv.org/html/2402.15754v1) | 2024-02-27 | 学人评的 criteria aggregator 决定继续剖分什么，不等于逐子项同权；2+1+2=5 | 标准完成 | 仅报告：相关性、标签人口和偏差需独立回归，不能让归因批准评判权限 |
| [Chimera v1](https://arxiv.org/html/2402.15758v1) | 2024-02-27 | 用短程 encoder 与既有 target hidden 并保留残差多步预测，减少重算；2+2+2=6 | 标准完成 | 仅报告：局部 drafter 与缓存布局，不改 target 验证合同 |
| [Conditional Mixture of LoRA v1](https://arxiv.org/html/2402.15896v1) | 2024-02-27 | 路由的对象可细化到 A/B 因子，而不是固定完整 adapter；2+1+2=5 | 标准完成 | 仅报告：实验受实例路由、任务与容量配置影响，不据此改默认部署路径 |
| [Generalization or Memorization v1](https://arxiv.org/html/2402.15938v1) | 2024-02-27 | 黑盒多样本输出集中度能补泄漏筛查，但检测与扣除效果应分验；2+2+2=6 | 标准完成 | 仅报告：分布 proxy 不替模型训练谱系或污染判决 |
| [Likelihood-based Mitigation v1](https://arxiv.org/html/2402.15987v1) | 2024-02-27 | judge 偏好高似然候选可用人评分差诊断，降低该偏差不保证各准则相关性都升；2+1+2=5 | 标准完成 | 仅报告：保人评独立锚，不能用 evaluator likelihood 当真值 |
| [Value-based Calibration v1](https://arxiv.org/html/2402.16030v1) | 2024-02-27 | 把奖励模型分差的尺度显式加入 policy 偏好目标，和只学排序分开；2+2+2=6 | 标准完成 | 仅报告：依赖 reward 标尺与采样，非普遍优于纯偏好目标 |
| [PeriodicLoRA v1](https://arxiv.org/html/2402.16141v1) | 2024-02-27 | 周期 fold/reset 路线在 SFT 中给出相同 rank 的正反对照与重置失稳；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 从因子梯度回到有效权重更新](../../../../books/part-04-training-system/30-lora.md#从因子梯度回到有效权重更新) L555/L559，不改书 |
| [Data-free Joint Rank-k Approximation v1](https://arxiv.org/html/2402.16319v1) | 2024-02-27 | 多个共输入投影可共用低秩输入基，固定 rank 与固定参数率的比较不相同；2+1+2=5 | 标准完成 | 仅报告：权重近似与任务验证，未证 kernel、运行时显存或延迟 |
| [Integrated Data Processing Framework v1](https://arxiv.org/html/2402.16358v1) | 2024-02-27 | 清洗质量不只靠 judge，用同预训练配方复测精炼/原始数据；1+2+2=5 | 标准完成 | 仅报告：组合数据处理验证，不据此替换数据政策或算子 |
| [LLM Inference Unveiled / LLM-Viewer v1](https://arxiv.org/html/2402.16363v1) | 2024-02-27 | 把逐层流量、算力和不同请求形状放在同一估算工具，定位需实测的瓶颈翻转；2+2+1=5 | 标准完成 | 仅报告：模型下界/预测，不替设备观测、实测误差和 SLO |
| [RetrievalQA v1](https://arxiv.org/html/2402.16457v1) | 2024-02-27 | 需要外部信息的短回答域拆开测检索决策、答案匹配及阈值敏感性；2+2+2=6 | 标准完成 | 仅报告：阈值/提示增量限该短问答人口，不改生产路由 |
| [CEPE v1](https://arxiv.org/html/2402.16617v1) | 2024-02-27 | 独立块编码、冻结基础 decoder 与外部材料读口分离，换得历史驻留与计算折中；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 状态身份与复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#先固定状态身份再扩大复用范围) L243 是状态工件合同；CEPE 分块和实验留报告 |
| [Why Transformers Need Adam v1](https://arxiv.org/html/2402.16788v1) | 2024-02-27 | 全局谱无法识别块尺度如何限制单一学习率；3+2+3=8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 AdamW 与优化器状态](../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流) L505，已落盘、待非作者写后 |
| [ChatGLM3 #885](https://github.com/zai-org/ChatGLM3/pull/885) | 2024-02-27 | 工具调用示例纠正观察结束后角色残留；2+1+2=5 | 深入完成 | 仅报告：特定 CLI 纠错，不推断框架层修复或安全保证 |
| [Nonlinear Transformer ICL v1](https://arxiv.org/html/2402.15607v1) | 2024-02-27 | 匹配相关模式在上下文中的占比可改变达到误差界所需的样本数；2+1+3=6 | 标准完成 | 仅报告：构造的二分类任务，不把充分条件外推普通自然文本。 |
| [InfoAC v1](https://arxiv.org/html/2402.15637v1) | 2024-02-27 | 因果示例的排序敏感可用跨位置表征训练局部改善，稳定不等正确率涨；2+1+2=5 | 标准完成 | 仅报告：不修改 causal mask 或默认示例排序。 |
| [Hal-Eval v1](https://arxiv.org/html/2402.15721v1) | 2024-02-27 | 事件级幻觉和 yes/no 倾向分开，合成注释与生成判断须分验；2+1+2=5 | 标准完成 | 仅报告：是局部评价切片，不批准外部视觉真值。 |
| [LearnAct v1](https://arxiv.org/html/2402.15809v1) | 2024-02-27 | 训练失败反馈可改离线动作库，不必睁眼重放固定工具链；2+2+2=6 | 标准完成 | 仅报告：局限模拟动作库，对工具授权和副作用不迁移。 |
| [LLMs with Chain-of-Thought Are Non-Causal Reasoners v1](https://arxiv.org/html/2402.16048v1) | 2024-02-27 | 终局答对和可见推理步骤正确并非一起成立；2+1+3=6 | 标准完成 | 仅报告：保具体对照，不采用标题式全称判断。 |
| [ToolDEER v1](https://arxiv.org/html/2402.16696v1) | 2024-02-27 | 把是否搜索工具、是否调用工具分成可独立失败的决策；2+2+2=6 | 标准完成 | 仅报告：数据/评价分支不取代 Ch78 的可信执行器。 |
| [SelectIT v1](https://arxiv.org/html/2402.16705v1) | 2024-02-27 | 自评分对近义评分提示的离散度是选择信号，不能把高自信当高质；2+1+2=5 | 标准完成 | 仅报告：评分者/提示/教师同源性须另查。 |
| [Quantization Strategies v1](https://arxiv.org/html/2402.16775v1) | 2024-02-27 | 极低比特可先损坏遵循/生成，不能只看知识题或名义显存；2+2+2=6 | 标准完成 | 仅报告：Qwen-Chat 机器与协议的对照，不设 bit 阈值通则。 |
| [Set the Clock v1](https://arxiv.org/html/2402.16797v1) | 2024-02-27 | 时间对齐要同时区分目标年份准确率、衰减和任意时点正确；2+1+2=5 | 标准完成 | 仅报告：带年份问题的局部对照，不据此判训练截止日。 |
| [Parallel Low-Rank Adapters / LTE v1](https://arxiv.org/html/2402.16828v1) | 2024-02-27 | 并行独立低秩头可分散更新方向，不能用周期 fold 推断同质量训练预算；2+2+2=6 | 标准完成 | 仅报告：从头训练的并行分支；不重复写 Ch30 已有阶段合并。 |
| [GISTEmbed v1](https://arxiv.org/html/2402.16829v1) | 2024-02-27 | in-batch 负例可用 guide 相对正例阈值屏蔽，但跨任务效果不一致；2+1+2=5 | 标准完成 | 仅报告：训练对比目标，不更改索引/在线召回默认走法。 |
| [Mysterious Projections v1](https://arxiv.org/html/2402.16832v1) | 2024-02-27 | 多模态任务表现提高不必伴后投影表征的独立 probe 改善；2+2+2=6 | 标准完成 | 仅报告：把表现、投影可读性与下游路由分验。 |
| [Latent Multi-Hop Reasoning v1](https://arxiv.org/html/2402.16837v1) | 2024-02-27 | 实体 recall 与使用该实体完成下一跳是两个证据，不以终局准确率替路径；2+1+2=5 | 标准完成 | 仅报告：干预代理不等完整推理链。 |
| [Asymmetry in Low-Rank Adapters v1](https://arxiv.org/html/2402.16842v1) | 2024-02-27 | 同 rank 与同可训练参数预算不是同比较，固定 A 与固定 B 反侧可分；2+1+2=5 | 标准完成 | 仅报告：局部预测/泛化假设与实验补充，不预设冻结 A 总占优。 |
| [LLM-to-SLM v1](https://arxiv.org/html/2402.16844v1) | 2024-02-27 | 把大模型用于输入表征、小模型真正生成，区别投机的 target 提交；2+2+2=6 | 标准完成 | 仅报告：不同目标输出路径不能按 lossless 路径换算。 |
| [Minimax Score-based Diffusion v1](https://arxiv.org/html/2402.15602v1) | 2024-02-27 | 非参数扩散的接近 minimax 结果可去掉密度统一下界，但保光滑与早停条件；2+1+3=6 | 标准完成 | 仅报告：非参数极限定理不是现成神经网络采样保证。 |
| [SKILL v1](https://arxiv.org/html/2402.16830v1) | 2024-02-27 | 教师层先按表征相似性分组再蒸馏，不能由整体语音均分覆盖部分任务退化；2+1+2=5 | 标准完成 | 仅报告：局部蒸馏单位及反侧，不设全模态通用分组。 |
| [Mobile-Env v3](https://arxiv.org/html/2305.08144v3) | 2024-02-27 | 重要修订：加入图像输入、标记辅助以及失败结果的评估，不重复评分 | 深入完成 | 仅报告：GUI grounding 的有限压力测试，不迁移到生产动作 |
| [Galvatron-BMW v2](https://arxiv.org/html/2307.02031v2) | 2024-02-27 | 重要修订：新增更大 GPT 模型与分割目标的实测反侧，不重复评分 | 深入完成 | 仅报告：只支持规划、layout 与模型规模的交互，最佳各配置不是同 batch |
| [WebAgent v4](https://arxiv.org/html/2307.12856v4) | 2024-02-27 | 重要修订：同一地图任务新增 generalist 模型替换对照，不重复评分 | 深入完成 | 仅报告：规划/程序模块边界不变，新证据限这个测试域 |
| [Transformer-VQ v2](https://arxiv.org/html/2309.16354v2) | 2024-02-27 | 重要修订：新增码本代价和 TPU 上分形状的吞吐反例，不重复评分 | 深入完成 | 仅报告：模型训练的近似长史，不改在线 KV 精确读回合同 |
| [SADMoE v2](https://arxiv.org/html/2310.04361v2) | 2024-02-27 | 重要修订：将 dense→MoE 转换延至独立投影层，新增视域和消融，不重复评分 | 深入完成 | 仅报告：按 FLOPs/质量提出候选，缺 kernel/通信墙钟 |
| [Function Vectors v2](https://arxiv.org/html/2310.15213v2) | 2024-02-27 | 重要修订：新增循环子任务和互逆功能干预，检验固定 embedding offset 的解释，不重复评分 | 深入完成 | 仅报告：激活干预的人口与层限制，不认定全局同一功能电路 |
| [Out-of-preference Policy Optimization v2](https://arxiv.org/html/2312.10584v2) | 2024-02-27 | 重要修订：分解 reward 误差并新增异表征 contextual bandit 检查，不重复评分 | 深入完成 | 仅报告：受限误差分解，不从 bandit 必然推出真实 RLHF 改善 |
| [MoE-Mamba v2](https://arxiv.org/html/2401.04081v2) | 2024-02-27 | 重要修订：新增串并联、专家数和层内投影替换的反例，不重复评分 | 深入完成 | 仅报告：小规模语言建模取舍，不指定通用 Mamba/MoE 比例 |
| [Why are Sensitive Functions Hard for Transformers? v2](https://arxiv.org/html/2402.09963v2) | 2024-02-27 | 重要修订：§5 定理 6 将 `d≥12L` 收紧为 `d>12L`，剔除等号端点，不重复评分 | 深入完成 | 仅报告：限于该定理的适用域，不当作 Transformer 的普适宽度阈值 |
| [Back to Basics / RLOO v2](https://arxiv.org/html/2402.14740v2) | 2024-02-27 | 重要修订：内层基线由固定排除第 `k` 条改为逐项排除当前第 `i` 条，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 Group-relative Gradient](../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值) L1276；不改书 |
| [AgentOhana v2](https://arxiv.org/html/2402.15506v2) | 2024-02-27 | 重要修订：增 ToolEval 三类泛化任务，明确实时执行和打分器身份，不重复评分 | 深入完成 | 仅报告：保轨迹数据合同，不宣称实时工具评测无噪或可授权 |

## 4. 证据与知识整合

### [PCA-Bench 后稿](https://arxiv.org/html/2402.15527v1)

#12。发布页明示替代同家族 [2310.02071v1](https://arxiv.org/html/2310.02071v1#S3)，旧稿已把感知、认知、动作分评；不能用新的 arXiv ID 重报首发。只取 [新稿 §2.5、§4.1 表 3](https://arxiv.org/html/2402.15527v1#S4.T3)：另做合成监督、并对均衡抽样的 300 个模型输出与 3 名专家的多数评分比对。GPT-4 的三组 Cohen κ 是 .71/.82/.94，Qwen1.5-72B 是 .30/.49/.60；kappa 不是识别真实物理状态的概率，动作标签一致也不证明硬件执行安全。可复查的是该评价人群与评判器差额，不取控制或部署方法。

### [MegaScale v1](https://arxiv.org/html/2402.15627v1)

#48。[§§3、5](https://arxiv.org/html/2402.15627v1#S5)把模型/优化器、3D overlap、算子和数据路径一起改；诊断另把 CUDA 事件和逻辑 rank 依赖放到同一时间线，区分成片超时的观察者与阻塞源，目标是排查而非自动定责。[表 2/3](https://arxiv.org/html/2402.15627v1#S6.T2)同 175B、A100、全局 batch 6144、12,288 GPU 的 MFU 55.2% 对 Megatron-LM 41.2%，步耗时 6.34s 对 8.57s；256 GPU 的 T3 是累积配方，最后一行还同时换 LAMB 与 batch ×3，不分摊为单因素因果。§4.4 的 GPU→host 与后台→HDFS 是两个完成时钟，恢复还要共享分片读/广播；不把 host 刷完记作持久、不把 MFU 或估算训练天数当故障全费后的已实测完工。短期计时、收敛质量和故障期有效进展须分别验。

### [Minions v1](https://arxiv.org/html/2402.15678v1)

#75。[§§2.1、3.2–3.4](https://arxiv.org/html/2402.15678v1#S3.SS2)中多个草稿汇成带权树，逐层走权重最大分支，只选中一个 drafter 的序列；target 仍验并产生被拒处的纠正，已验接受率回填草稿权重。§2.1 描述经典接受与残差抽样；投票选中单个 drafter 后的实际 proposal law 不能直接等同该 drafter 的条件分布，未用本文证据签随机等价。等待池到 target batch 尺寸会控速以压驻留；长度选择另计验证费。[§5 图 8/9、10/11、14](https://arxiv.org/html/2402.15678v1#S5.SS1)采用 4×A100 80GB/NVLink、FP16，Llama2-70B-chat 用 TP4、OPT-13B 用 TP2，输出最多 128；按输出长度归一的请求延迟及吞吐不同于 TTFT 或同 SLO 下 goodput。vLLM 财务集合图中 70B 最大归一延迟比 3.81×、正文均值 3.10×，均是组合系统；F10 与 F11 才分别查询消融或投票/单草稿对照。§5.6 的至多 2.37% 仅三项控制开销，多个 draft 前向、KV 驻留、队列与训练仍计费。

### [Sparse MeZO v1](https://arxiv.org/html/2402.15751v1)

#111。[§3.4](https://arxiv.org/html/2402.15751v1#S3.SS4)指出即便 seed 可重放扰动，按权重幅度决定的 mask 可随扰动改变；不能每遍在变动权重上随意重算并当原 mask。作者的执行路径与直接保 mask 分开评。[表 2](https://arxiv.org/html/2402.15751v1#S4.T2)同 LLaMA-7B、B1、五项 SuperGLUE，朴素 sparse 28.3 GB，改实现 14.6，与 MeZO 同值。前向扰动次数、mask 约束和质量回归仍付费，不能把规模或单项 RTE 加速外推到全参/全部任务。

### [HD-Eval v1](https://arxiv.org/html/2402.15754v1)

#112。[§2.2–2.4、表 4](https://arxiv.org/html/2402.15754v1#S3.T4)先逐级生成 rubric，再用拟合人评的代理聚合器以置换重要性选择下一层。50% 数据设定 SummEval Pearson 0.617，相比去 aggregator 0.555；SFHOT Spearman 0.432 对 0.313，不能将各域各准则混成统计显著。细化会多付 judge 调用和人评需求，置换只反映拟合下的重要性，相关 criteria 与人类未覆盖的要求不自动消失。

### [Chimera v1](https://arxiv.org/html/2402.15758v1)

#116。[§3.2](https://arxiv.org/html/2402.15758v1#S3.SS2)短程 trigram encoder 与从 target 取得的历史表示共同喂给小 draft/residual heads，target 仍核。[表 2、§4.4](https://arxiv.org/html/2402.15758v1#S4.T2)A800 80GB、MT-Bench、Vicuna-7B greedy 相对目标 AR 2.73×、接受长度 3.30；另跑 typical，两者不混。缓存消融报告不同组的加速口径，不从最大值外推端到端；训练、target 特征接口/缓存与实际读取都收费，服务器 batch/SLO 未作同口径证明。

### [Conditional Mixture of LoRA v1](https://arxiv.org/html/2402.15896v1)

#175。[§4.1、图 3](https://arxiv.org/html/2402.15896v1#S4.SS1)先按实例级表达选 A/B 的基础因子，再让 B 的条件选择读 A；不是对完整 adapter 整包路由。[表 2](https://arxiv.org/html/2402.15896v1#S6.T2)32 factors、rank 4 的 MMAvg 随机/实例/任务路由为 49.12/63.30/61.75；不能把 T2 的路由差全记为条件组合，也不是运行时净开销或泛化保证。因子池、路由入口和任务协议须同验。

### [Generalization or Memorization v1](https://arxiv.org/html/2402.15938v1)

#194。[§3.1–3.3、§4.1–4.3](https://arxiv.org/html/2402.15938v1#S3.SS2)读取多次采样文本的 edit-distance 分布，把集中度用于疑似污染检测，另做评价修正。模拟对照故意改变污染度和变体，仍主要是代码/逻辑任务。多采样、归一、阈值和真实标注成本另计；重复正确输出或自然低熵也可集中，不能由代理回推某闭源模型训练过一条样本。

### [Likelihood-based Mitigation v1](https://arxiv.org/html/2402.15987v1)

#220。[§2、表 1](https://arxiv.org/html/2402.15987v1#S3.T1)统一人评分与 judge 分值范围后看残差和文本似然的关系，以示例缓解偏差。D2T 内容相关性在 L-13B 的 bias 0.28→0.15，同格 Spearman 0.25→0.23；两种指标反序。额外人评分、似然与 few-shot 消耗不隐去，不许把相关性变成单例事实证明。

### [Value-based Calibration v1](https://arxiv.org/html/2402.16030v1)

#250。[§4.1](https://arxiv.org/html/2402.16030v1#S4.SS1)将一对回答的 policy 校正量与 reward-model 分差绑定，reward 尺度用同 prompt 下参考模型采样估计；这改变目标，不是仅重排标签。[人评表 4](https://arxiv.org/html/2402.16030v1#S5.T4)HH 对 DPO 胜/平/负 37.5/32.0/30.5，TL;DR 45.5/26.0/28.5，不与 GPT-4 judge 混。训练 reward model、采样估尺度、独立人评和 OOD 稳定性另计，不能把估计奖励称真实效用。

### [PeriodicLoRA v1](https://arxiv.org/html/2402.16141v1)

#306。[§3.2、表 1](https://arxiv.org/html/2402.16141v1#S4.T1)每阶段 B 零/A 随机起步、局部训练，合并更新再读新基座；同 Llama 7B、rank 8、20.0M trainable，GSM8K 是 24.0 对普通 LoRA 20.6，而 ARC-c 37.5 低于 37.8（同表全参 GSM8K 28.0），不普遍优胜。[§5.2](https://arxiv.org/html/2402.16141v1#S5.SS2)中零 momentum 的 rank 8 路径出现重置后不稳；不把文中 momentum 文字补成已证保持权重函数。[ReLoRA](https://arxiv.org/html/2307.05695v1)先有周期合并/重启，首版仅支持 SFT 局部识别；现 Ch30 L555/L559 已解释状态、费用、轨迹与保持权重的另外分支。

### [Data-free Joint Rank-k Approximation v1](https://arxiv.org/html/2402.16319v1)

#386。仅取安全无关的权重压缩证据。[§4.1、图 3、§5.2](https://arxiv.org/html/2402.16319v1#S5.SS2)把共享输入轴的两矩阵堆叠后做 SVD，共用一个输入子空间；固定逐头 rank 与固定总参数压缩率结果不同，同压缩率时整层 Q/K 的某些小比例点还是分开更好。[表 1](https://arxiv.org/html/2402.16319v1#S4.T1)原始 68.59 均值与不同 0% 重整基线 63.25/61.36 不可混作同分母；不把相对保留比当可部署质量或 kernel 加速。分解、额外算子和持出回归计入成本。

### [Integrated Data Processing Framework v1](https://arxiv.org/html/2402.16358v1)

#405。[§4.2 表 2](https://arxiv.org/html/2402.16358v1#S4.T2)原始与精炼 CommonCrawl 分别从头训 110M GPT-2，RTX 3090、FP16 mixed precision、12B tokens、上下文 1024；WikiText PPL 97.32→81.98，LAMBADA 134.04→122.43。对照支持这一组处理的整体差额，不识别任一模板为唯一因果；同 token 不等数据处理/检索成本相同，也不等大模型规模可泛化。作者的 judge 数据对比是独立代理，不能代实际训练。

### [LLM Inference Unveiled / LLM-Viewer v1](https://arxiv.org/html/2402.16363v1)

#408。[§2.3–2.4、表 1](https://arxiv.org/html/2402.16363v1#S2.T1)用静态图和输入/生成长度、batch 与设备峰值推逐层 OP/byte、驻留与瓶颈。A6000 FP16 的 Llama-2 7B 示例是工具的模型输出；[§3.1 图 7/8](https://arxiv.org/html/2402.16363v1#S3.F7)用于比较 Llama-2 13B 的量化、batch/长度变化时理想的瓶颈翻转，不是该精确版本给出对应外部观测误差表。未发现同配置设备拟合误差或误差分布；需要实测实际流量、kernel、解包和多任务延迟后再决定工作点，不把 roofline 的最乐观限速当实测速度。

### [RetrievalQA v1](https://arxiv.org/html/2402.16457v1)

#451。[§3、表 2](https://arxiv.org/html/2402.16457v1#S3.T2)1,271 个短问偏新事实/长尾，Self-RAG 7B 阈值 .25/.50/.75 对应检索 100/23/0 与匹配 31.9/10.6/6.0；不是跨负载固定阈值。[§4、表 3](https://arxiv.org/html/2402.16457v1#S4.T3)日期和示范同时用，平均匹配 31.1 对两者都无 24.8，增加检索成本；GPT-4 仅 250 子样本。短答匹配不等证据忠实，题的必要检索人口也不能当全流量。

### [CEPE v1](https://arxiv.org/html/2402.16617v1)

#512。[§2.1、图 2](https://arxiv.org/html/2402.16617v1#S1.F2)独立小型双向 encoder 按块并行写出终层逐 token 表示，基础 decoder 冻结，在每层加入训练过的 cross-attention；局部输入仍维护 decoder self-KV。分块解除 encoder 内的全历史互相注意，不使测得 cross-attention 读取变长历史免费。[§3 表 1](https://arxiv.org/html/2402.16617v1#S2.T1)Llama-2 7B 系配，decoder 留 4K，外部块为 256；131,072 token 对 YaRN-128K 是 9.90× token/s、38.6 对 235.6 GB，而 4K 提速 1.31× 仍由 19.2 增至 19.8 GB。训练语料/预算不统一，[表 4](https://arxiv.org/html/2402.16617v1#S4.T4)某些长任务加更多外部证据仍退步；编码、投影、多层读取与回归都付费。Ch45 L243 已承载材料末层表示与原生逐层 KV 的区别，不泛写重复机制。

### [Why Transformers Need Adam v1](https://arxiv.org/html/2402.16788v1)

#578。[§2.4](https://arxiv.org/html/2402.16788v1#S2.SS4)对无注意力四层 MNIST MLP 的层输出刻意重缩放，扩大 block heterogeneity 时 Adam/SGD 差距也可出现。§3.2 固定全谱只重分块的二次实验是另一证据；[§3.3](https://arxiv.org/html/2402.16788v1#S3.SS3)命题 1 给共享步长下界，定理 1 在正定块对角二次型、各块步长可选合适时依赖最坏块内条件数，定理 2 的 Adam 依赖假设 1、β1=0、特殊 β2=1。它不是 AdamW 的真实梯度平方等于 Hessian、attention 唯一因果或一定优于调好的 SGD。Ch28 只整合受限尺度机制与验证边界。

### [ChatGLM3 #885](https://github.com/zai-org/ChatGLM3/pull/885)

公开 PR 创建于 UTC 02-27T10:51:10、合并 12:02:18；[固定差分](https://github.com/zai-org/ChatGLM3/commit/39fa4520823e70236e9cc71a5ce3419fc0aeffa2)只在演示 CLI 的普通响应分支将角色恢复为 user，字典工具调用响应仍走 observation。本例是消息角色生命周期纠错，不是模型新架构、权限绕过或实际执行验证。角色转换、失败和拒绝的回归仍须由运行层独立验证；Ch78 已有 intent、授权、observation 与状态的分工，这个补丁不单独改章。

### [Nonlinear Transformer ICL v1](https://arxiv.org/html/2402.15607v1)

#41。[§3.2–3.3、图 3/4](https://arxiv.org/html/2402.15607v1#S5.F3)的首版训练任务须覆盖每类相关模式与标签；单层注意力/MLP 构造令模型选择与 query 同相关模式的示例。受控分类中降低测试匹配频率会需要更长上下文；高匹配频率时相对其他分类器的优势不显著。有限条件与合成试验不导出一般 vLLM/自然文本上下文长短或真实数据构成。

### [InfoAC v1](https://arxiv.org/html/2402.15637v1)

#54。[§3.3、表 2](https://arxiv.org/html/2402.15637v1#S3.T2)仅调 Q/V，用位于末端能见更多示例的同一 item 作对比目标，并做答案一致性训练；推理仍为 causal。LLaMA-7B RTE 对比 IA→InfoAC，全部排列正确 .448→.522，多数投票 .669→.653；排序稳定不能用单一准确率代替。额外排列、适配及新示例池验证计费。

### [Hal-Eval v1](https://arxiv.org/html/2402.15721v1)

#95。[§3–4](https://arxiv.org/html/2402.15721v1#S4)分别构造域内和域外 5,000 个图像标注，增加虚构事件类别；判别 yes-bias 与自由生成另有协议。手工各抽 100，作者报告 98%/97% 审核通过，不能把抽样当全部真值或认为标签生成对类别中立；需要评价员、构造难度和真实图像的独立回归。

### [LearnAct v1](https://arxiv.org/html/2402.15809v1)

#137。[§4–5](https://arxiv.org/html/2402.15809v1#S5)将训练失败的反馈用来重写可复用动作，再在同任务类型的新测试实例消费已学库；不是评估时赋予模型新工具权限。ALFWorld/规划模拟与重实现基线支持减少局部搜索或重用动作，不是开放站点成功率；候选执行、失败轨迹、测试与可信验证器均应付费。

### [LLMs with Chain-of-Thought Are Non-Causal Reasoners v1](https://arxiv.org/html/2402.16048v1)

#262。[§3–4 与图 2](https://arxiv.org/html/2402.16048v1#S4)在合成算术、文字/逻辑任务分开标答和推理，简单加法某些直接提示的准确率高于 CoT；有限条件下步骤错误和终局正确可以并存。提示、任务难度、逻辑规则编码和模型版本都改变结果，受限结构归因不证明所有 CoT 非因果或所有直接回答更好。

### [ToolDEER v1](https://arxiv.org/html/2402.16696v1)

#543。[§3、表 1/3](https://arxiv.org/html/2402.16696v1#S4.T3)训练 explicit no-search/no-call 等分支；自有测试、ToolBench 与 ToolCorpus 分开。ToolDEER-13B 的自有 PDC 89.2，ToolBench 87.0，ToolCorpus 90.5；GPT-4 66 示例对照 89.0/85.9/84.2，协议、模型训练与成本不同，且 ToolCorpus 的 GPT-4 PCall 97.9 高于 97.3。判对无工具分支不证明调用可授权、幂等或真正完成。

### [SelectIT v1](https://arxiv.org/html/2402.16705v1)

#547。[§3.2、表 1](https://arxiv.org/html/2402.16705v1#S4.T1)使用多个等义评分提示的均值和离散度，联合 token 与模型层面的评分选 SFT 样本；Llama-2-7B 表中全部组合均值 47.7，正文报告相对该组基线 +2.5，不等各任务等幅、跨规模一致或评分真实校准。所有评样、多模型、适配和持出回归计入成本。

### [Quantization Strategies v1](https://arxiv.org/html/2402.16775v1)

#573。[§§4–5、图 5](https://arxiv.org/html/2402.16775v1#S5)按 Qwen-Chat 模型、GPTQ/AWQ/其他具名格式分列能力、指令跟随和效率；作者观察 GPTQ 2-bit 可能输出不连贯，4-bit 在多数所测项目近似保留但非全无退化。原结果和可能的训练集污染使任务准确率有限；吞吐受实际 kernel/硬件、batch 和长度影响，不由精度口号推出。

### [Set the Clock v1](https://arxiv.org/html/2402.16797v1)

#582。[§2–4、表 3](https://arxiv.org/html/2402.16797v1#S4.T3)按随时间变化的问答切片指定要学习的年份。LLaMA2-13B 的 2022 目标上全数据 19.8/30.9/44.9，按 model-correctness 选样 20.5/31.8/45.5，三个量是不同目标分母；随机选择不复现该收益。不能从 leaderboard 推模型按用户世界时间更新，额外数据构造、选样、再训与跨年退化需另验。

### [Parallel Low-Rank Adapters / LTE v1](https://arxiv.org/html/2402.16828v1)

#597。[§3.3、图 6、§4.5](https://arxiv.org/html/2402.16828v1#S4.SS5)多个 worker 从当前共同基座出发、独立样本和局部优化器，周期收拢各低秩增量；单头连续重启不能恢复从头训练表现。ImageNet-1K ViT-S 达同 68% top-1 需多 40% 样本，作者的集群成本分析为假设。独立更新非同一步精确 DDP；合并、初始化、数据、全程成本与泛化需计。

### [GISTEmbed v1](https://arxiv.org/html/2402.16829v1)

#598。[§3.1、§5.1、表 5](https://arxiv.org/html/2402.16829v1#S5.T5)guide 给当前 query–positive 定相对门槛，屏蔽可能相关的批内负例；学生的相似度仍用于 loss。作者报告小底座总体语义相似性改善，但 bge-base clustering 等有反例，部分检索任务也退步。新增 guide 双编码/相似度与训练回归成本；不能把指导模型判断直接变成检索真值。

### [Mysterious Projections v1](https://arxiv.org/html/2402.16832v1)

#599。[§§2–3、表 2](https://arxiv.org/html/2402.16832v1#S3.T2)同 LLaVA-1.5 比较原模型、只调图文 projector 和端到端微调；在只调 projector 的一些设置，领域分类提升而独立 MLP 读投影后表征下降。探针可读性和模型完整任务不同，不证明投影绝无信息或因果归因一定在 LLM；probe 架构和 held-out 切片另付费。

### [Latent Multi-Hop Reasoning v1](https://arxiv.org/html/2402.16837v1)

#602。[§§5–7](https://arxiv.org/html/2402.16837v1#S7)分别估首跳内部实体 recall、以及分数升高时下一跳一致性。LLaMA-2 7B 两者同改善的峰值为实体替换 0.46、关系替换 0.38；与 0.25 随机基准对应的是作者判据，不是任务正确率或轨迹级因果。§9 明列只读首 token、有单层与 logit lens 限制，其他路径未排除。

### [Asymmetry in Low-Rank Adapters v1](https://arxiv.org/html/2402.16842v1)

#605。[§4 与表 1/5](https://arxiv.org/html/2402.16842v1#S4.T1)固定随机 A 只调 B，同 rank 8 的 GLUE 均值 87.4、LoRA 87.2；匹配 0.8% trainable 时单调 B 的 rank 16 得 87.5。这里效果量小、各任务不全同向；PACS OOD 中普通 LoRA 75.58 高于同预算只调 B 的 73.76。LoRA-FA 已有冻结 A 机制，本稿是有假设的解释与反侧，不推出激活成本和任意任务选择。

### [LLM-to-SLM v1](https://arxiv.org/html/2402.16844v1)

#607。[§3.2、§4.4、附 D](https://arxiv.org/html/2402.16844v1#S4.SS4)大 encoder 冻结，末层 prompt 表示经小 projector 送小生成器；无需大模型逐 token 验证，输出由小模型决定，因此不等目标分布。T5 Large→Small 的受限翻译对照约 4×以上但有质量代价；固定生成 100 token 的正文曲线不能代短输出/长 prompt，附 D 的变化窗用固定 prompt 100。预计算表示、模型常驻、两路输入以及端到端时间都计。

### [Minimax Score-based Diffusion v1](https://arxiv.org/html/2402.15602v1)

#618 Cross。[§3.2–3.4](https://arxiv.org/html/2402.15602v1#S3.SS4)在次高斯条件做核 score 估计，进一步取 Sobolev β≤2、按样本数和维度选停止时刻时得到近 minimax 总变差速率；去掉的是先前密度下界，不是所有假设或维度影响。有限网路、训练计算、离散 solver 和具体模型质量不由该速率保证。日期为发现账的 arXiv v1 联合约束。

### [SKILL v1](https://arxiv.org/html/2402.16830v1)

#687 Cross。[§3、表 2/3](https://arxiv.org/html/2402.16830v1#S5.T2)用层相似性分组和组均值作蒸馏目标，配结构剪枝；SKWavLM 与 DPWavLM 约同 23.5M，PR PER 6.90 对 7.99、ASR WER 10.03 对 10.06，而 SID 74.67 对 80.82。只在 SUPERB 子任务解释，聚类/teacher 计算、训练及实际部署延迟另算。日期见发现账 arXiv v1 联合约束。

### [Mobile-Env v3](https://arxiv.org/html/2305.08144v3)

#798。[v2 PDF](https://arxiv.org/pdf/2305.08144v2)已给手机界面环境、WikiHow 及文本 LLM 主表 2/消融表 3；只取 [v3 §4.6、表 4](https://arxiv.org/html/2305.08144v3#S4.T4)新图像输入对照。预算限 40 道 WikiHow，以截图在两示范下加元素标记，报告奖励 0.90 对 0.33、成功率 10% 对 3%；这些不是全部图像/文本成绩的同条件排序，原文另有屏幕干扰的失败。标注、检测、UI 动态与失败处理仍收费，不能据此把图像 grounding 变成真实动作权限。

### [Galvatron-BMW v2](https://arxiv.org/html/2307.02031v2)

#834。比较 [v1](https://arxiv.org/html/2307.02031v1)→[v2 §VII-E/F 与表 VI](https://arxiv.org/html/2307.02031v2#S7.T6)；新增 80GB GPU 的 GPT3-15B/39B/65B。65B 上 BMW 与 Galvatron-Base 同为 13.97 samples/s、batch 288；15B 同列 61.42 / 57.33，但 batch 2560 / 512；不能组成同 batch 加速。表 V 某些形状 bi-objective 与 time-only 相等，某些超出；测量、估计、搜索和切分状态仍须按目标机器验证。

### [WebAgent v4](https://arxiv.org/html/2307.12856v4)

#845。[v3](https://arxiv.org/html/2307.12856v3)→[v4 附录 K、图 9](https://arxiv.org/html/2307.12856v4#A11.F9)新增同 20 条地图指令的模块替换：540B 与 GPT-3.5-Turbo 都是 80% 成功、93.8% 得分，62B 为 60% 与 86.3%，8B 不能有效生成程序。不是不同网站全面相等、调用成本等价或实际部署权限；不把 v3 已有的 HTML 长文/规划分工重复认作新增。

### [Transformer-VQ v2](https://arxiv.org/html/2309.16354v2)

#901。[v1](https://arxiv.org/html/2309.16354v1)→[v2 §5.1、附录 B 表 6/7](https://arxiv.org/html/2309.16354v2#A2.T6)新增 codebook size、compressive cache 消融与实测吞吐。8 TPU v3 cores 的 serial update SHGA 2048 为 0.962×，32,768 为 12.631×；131,072 该两路都 OOM；matmul update 是另一条实现，不拼最优。码本误差、训练与状态成本不能遗漏，Enwik8 BPB 不证明任意形式精确回读或服务净速。

### [SADMoE v2](https://arxiv.org/html/2310.04361v2)

#915。[v1](https://arxiv.org/html/2310.04361v1)→[v2 §3.5、图 4/7/8](https://arxiv.org/html/2310.04361v2#S3.SS5)扩展到 attention 中 standalone dense projections，并补 ViT-B ImageNet-1K 与组件消融。按原模型激活分配并改变每 token 所用专家数；FLOPs 同质量曲线可用于比较但未闭运行时 dispatch、batch 形状与延迟，不能把 FLOPs 省下量当训练/推理墙钟同比。

### [Function Vectors v2](https://arxiv.org/html/2310.15213v2)

#945。[v1](https://arxiv.org/html/2310.15213v1)→[v2 附录 L、图 27–29](https://arxiv.org/html/2310.15213v2#A12)增加 next/previous-item 的循环子集和非循环对照；同一功能可对不同词输出相反方向，不支持单个词嵌入偏移作为充分解释。头筛选、干预位置、模板、提取集及行为评测另验；新增尝试不保证开箱可移植或模型存在唯一因果线路。

### [Out-of-preference Policy Optimization v2](https://arxiv.org/html/2312.10584v2)

#1016。[v1](https://arxiv.org/html/2312.10584v1)→[v2 §2.1、§3 图 2/3/5/8](https://arxiv.org/html/2312.10584v2#S2.SS1)把有限偏好样本、奖励预测和 policy 期望估计拆开；同 reward/policy 表征与失配分验，另用线性和神经 contextual bandit 看偏好之外的备选动作。不能把模拟 oracle reward 代真实人类偏好、把额外动作无偿或把数条 bandit 曲线变成 DPO 一定较差。

### [MoE-Mamba v2](https://arxiv.org/html/2401.04081v2)

#1040。[v1](https://arxiv.org/html/2401.04081v1)→[v2 §3.3–3.4、表 3](https://arxiv.org/html/2401.04081v2#S4.T3)补并联版本及在哪个 Mamba 投影上做 MoE 的对照。1B tokens 的表 3 指标为 log perplexity，普通 3.72、外置 MoE-Mamba 3.67、所有层换 output projection 为 4.05；不能把逐层替换默认更好。活跃参数、FLOPs、训练通信和专家分布不是同一分母，保原 SSM/外置 MoE 作为可比基线，不外推大规模 serving。

### [Why are Sensitive Functions Hard for Transformers? v2](https://arxiv.org/html/2402.09963v2)

#1126。逐式对读 [v1 §5 定理 6](https://arxiv.org/html/2402.09963v1#theorem6)→[v2 §5 定理 6](https://arxiv.org/html/2402.09963v2#theorem6)：宽度条件从 `d≥12L` 改为 `d>12L`。式 (16) 的损失下界、输出值域 `[-1,1]` 的前提，以及 Boolean 输出时可去掉分母因子 2 的说明均保留。v2 定理陈述不再覆盖 `d=12L`，但这不是等号处的反例，也不是任意 Transformer 的必要宽度范围。仅报告这一有限纠错，不重报旧定理或实验。

### [Back to Basics / RLOO v2](https://arxiv.org/html/2402.14740v2)

#1190。逐式对读 [v1 §2.3](https://arxiv.org/html/2402.14740v1#S2.Ex1)→[v2 §2.3](https://arxiv.org/html/2402.14740v2#S2.Ex1)：外层都遍历同一 prompt 的 `k` 条 i.i.d. 样本；内层均除以 `k−1`，v1 公式却固定 `j≠k`，对 `i≠k` 会把当前回答的奖励计进自身基线。v2 改为 `j≠i`，每条回答只用同题其余回答的奖励，和 v1 已有的文字意图一致。这是估计器定义纠错，不是 RLOO 首发；不由论文公式断言实际训练曾用错索引，或已有结果因本次修订重跑。Ch33 L1276 已明确同题基线排除当前回答，无需改书。

### [AgentOhana v2](https://arxiv.org/html/2402.15506v2)

#1206。保 [02-26 的 v1 原记录](../27/README.md)，只审 [v2 §3.2、§3.5 表 4](https://arxiv.org/html/2402.15506v2#S3.T4)。ToolEval 由 GPT-3.5-16k 换 GPT-4-0125-preview 作评判，并单列三种未见情形；xLAM-v0.1 0.5077/0.5650/0.5200，对 GPT-4-0125-preview 被评基线 0.5462/0.5450/0.5050，两胜一负。工具可用性和时点会造成不一致；比较不能把 judge 与被评模型混起来，新增 T4 不等 dataloader 单因素收益。

## 5. 缺口与下一步

- **本窗终态保留项：** 以下外部限制不用于正面证据、Books 或无遗漏断言；仅在具体恢复条件满足时重开对应项。
- **外部材料：** Anthropic/Google/Meta/DeepSeek/Moonshot/Z.ai/Seed/文心/MiniMax 的同期完整目录无法恢复。仅凭同期目录、缺失 Seed 实体或具名第一方原件重开；不由现站、CDX 或 commit 空响应断言不存在。本批不恢复混元。
- **具名隔离：** Google 邻界的 pairwise density、Frozen Features、Generative Classifiers 缺可落在北京时间 02-27 的独立公开正文或真正窗内实验差，不能作为正面证据；[精确恢复条件](../_sources/daily-20240228/DISCOVERY.md#date-holds)已列，遇验证不重试。MCAS 没有可分离的本窗技术差额，不进入候选；Set Learning 和 Genie 不回填。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

重算同期原榜头尾 1–1,206 及三段公告日，复核主题筛选停止范围、两个 Cross 的同日上下界和原始登记字段，并核所列机构实取范围及隔离条件。逐项核 46 个家族的确版必要证据、公开身份及 Books 决定，重要修订对照原版：例如 #834 不将不同 batch 合成速度比，#901 保留短窗负向和最长窗 OOM，#1126、#1190 将原先被排除的定理边界和 RLOO 索引纠错补回。分层抽核 #4/#307、#15/#655、#898/#982/#994/#1105/#1129/#1158/#1190 及原榜上有安全信号的排除边界；未检查无关条目的全文、复现或所有版本。Ch28 PRE 与实际正文两侧写后通过，保留区块步长前提，也核 Ch30 已有 fold/reset 和 Ch33 已有同题排除当前回答，不重写。V3 结构及一致性校验通过，不替代以上语义检查；所保留的历史来源限制见 §5。
